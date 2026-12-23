#!/usr/bin/env python3
"""powerbi_api_pull.py — Kéo Business Metrics theo NGÀY cho một sản phẩm, qua endpoint Power BI.

Khác `powerbi_pull.py` (lái giao diện + bấm Export) ở ba điểm quan trọng:
  * Hạt dữ liệu do MÌNH khai, không do trang report đang mở quyết định → luôn là NGÀY,
    không còn cảnh một file lẫn cả dòng THÁNG (01/07) lẫn dòng NGÀY (02/07 trở đi) rồi
    ai cộng lên cũng nhân đôi (sự cố #11, #12).
  * Kéo cả danh mục trong vài phút thay vì vài giờ.
  * Có đối chiếu bắt buộc: tổng số đã ghi ra đĩa phải khớp tổng cấp dự án của chính Power BI,
    từng tháng một. Lệch là BÁO ĐỎ, không ghi lặng lẽ.

Ghi là GỘP (upsert) theo Date, không ghi đè trọn file: file đích phủ cả quý / cả năm nên một
lượt kéo hẹp chỉ được thay đúng phần trong `--start..--end`, phần ngoài khoảng giữ nguyên. Có
cổng riêng báo đỏ nếu file mới ít ngày hơn file cũ (xem `_merge_keep_outside`, `_note_shrink`).

Quy ước số liệu (giữ NGUYÊN như `parse_busmetrics_v2.py` để file cũ và file mới đọc chung được):
  * `ME tổng` của một platform = ME Ads Install + ME Ads Non-Install + Thuế — tức phần chi
    phí quy được về platform. Chi phí chung (Booking / Branding / Tool / Lương NS) KHÔNG
    nằm trong đó: Power BI phát cùng một giá trị cho cả ba platform nên cộng vào là nhân ba.
    Chi phí chung đi riêng ra `{mã}_busMetrics_Overhead_{năm}.csv` theo (ngày × thị trường).
  * Các tỉ số (ARPU, ARPPU, %CR_Tổng, CPI, Me/Re, CAC, LTV/CAC) tính lại từ thành phần cộng
    được, theo đúng công thức đã đối chiếu ngược với chính Power BI.

Cách dùng:
    python scripts/powerbi_api_pull.py --product MA --start 2025-06-01 --end 2026-08-15
    python scripts/powerbi_api_pull.py --product MA --start 2026-08-01 --end 2026-08-15 --dry-run
    python scripts/for_each_product.py --products active -- \
        python scripts/powerbi_api_pull.py --start 2025-06-01 --end 2026-08-15

PRODUCT-AGNOSTIC: mã sản phẩm, tên trên Power BI, danh sách thị trường và đường dẫn dữ liệu
đều đọc lúc chạy từ `config/` qua `scripts/registry.py` + `scripts/product.py`.
"""

from __future__ import annotations

import argparse
import csv
import json
import shutil
import sys
import time
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).resolve().parent))

import powerbi_api as pbi  # noqa: E402
from product import file_prefix, focus, raw_dir  # noqa: E402
from registry import (  # noqa: E402
    PLATFORM_UNASSIGNED,
    project,
    market_codes,
    normalize_market,
    platform_codes,
    platform_source_map,
)

BUCKET = "Other"          # gộp mọi thị trường ngoài nhóm core
# Nền tảng lấy từ NGUỒN DUY NHẤT (scripts/registry.py). Puller ghi tên file theo bảng này,
# reader đi tìm file theo cùng bảng đó — gõ cứng ở một trong hai bên là để chúng trôi khỏi
# nhau, đúng cách 1.849.610 VND trong 4 file `_NA_` đã nằm ngoài tầm mọi lệnh phân tích.
PLATFORM_NA = PLATFORM_UNASSIGNED   # dòng Power BI không gắn platform — giữ lại, không bỏ im lặng
PLATFORM_MAP = platform_source_map()

# Khớp CHÍNH XÁC schema file per-market đang có, + 2 cột đuôi (Transfer, FO) mà endpoint có
# sẵn còn bản xuất giao diện thì không. Đọc theo TÊN cột nên thêm đuôi không phá reader cũ.
COLUMNS = [
    "Date", "Re", "IAP", "Admob", "Mobile", "Web", "Số đơn", "ARPU", "ARPPU",
    "%CR_Tổng", "User tổng", "New User Tổng", "Returning User", "User Ads", "User Organic",
    "ME tổng", "CPI tổng", "CPI Ads", "ME Ads Install", "ME Ads Non-Install",
    "ME Booking", "ME Branding", "Thuế", "Me/Re", "Me/Re NoAdmob",
    "CAC", "LTV/CAC", "LTV/CAC NoAdmob", "Transfer", "FO",
]
OVERHEAD_COLUMNS = ["Date", "Thị trường", "ME Booking", "ME Branding", "ME Tool", "Lương NS"]

# Tên đo trong Power BI -> khoá nội bộ (đều là chỉ số CỘNG ĐƯỢC).
ADDITIVE = {
    "Total rev": "re", "IAP": "iap", "Admob": "admob", "Transfer": "transfer",
    "Purchase Mobile": "mobile", "Purchase Web": "web", "Number transaction": "orders",
    "Total User": "user_total", "New User Tổng": "new_user", "Returning User": "ret_user",
    "User Ads": "user_ads", "User Organic": "user_org",
    "ME Ads Install": "ads_install", "ME Ads Non-Install": "ads_noninstall",
    "Thue": "thue", "FO": "fo",
}
OVERHEAD = {"ME Booking": "booking", "ME Branding": "branding",
            "ME Tool": "tool", "Luong NS": "luong"}


# --------------------------------------------------------------------------- helpers
def month_starts(start: date, end: date):
    cur = date(start.year, start.month, 1)
    while cur <= end:
        last = (date(cur.year + (cur.month == 12), cur.month % 12 + 1, 1) - timedelta(days=1))
        yield max(cur, start), min(last, end), cur
        cur = last + timedelta(days=1)


def month_end_of(day: date) -> date:
    return date(day.year + (day.month == 12), day.month % 12 + 1, 1) - timedelta(days=1)


def bucket_of(country: str | None, core: set[str]) -> str:
    if not country:
        return BUCKET
    code = normalize_market(str(country))
    return code if code in core else BUCKET


def ratio(num: float, den: float):
    return (num / den) if den else None


def blank(value: float):
    """0 trong bản xuất Power BI nghĩa là 'không có dòng nào', không phải 'bằng không'."""
    return value if value else None


def build_row(day: str, agg: dict) -> dict:
    re_ = agg["re"]
    admob = agg["admob"]
    orders = agg["orders"]
    users = agg["user_total"]
    ads_install = agg["ads_install"]
    me_total = ads_install + agg["ads_noninstall"] + agg["thue"]
    re_noadmob = re_ - admob
    return {
        "Date": day,
        "Re": blank(re_), "IAP": blank(agg["iap"]), "Admob": blank(admob),
        "Mobile": blank(agg["mobile"]), "Web": blank(agg["web"]),
        "Số đơn": blank(orders),
        "ARPU": ratio(re_, orders), "ARPPU": ratio(re_noadmob, orders),
        "%CR_Tổng": ratio(orders, users),
        "User tổng": blank(users), "New User Tổng": blank(agg["new_user"]),
        "Returning User": blank(agg["ret_user"]),
        "User Ads": blank(agg["user_ads"]), "User Organic": blank(agg["user_org"]),
        "ME tổng": blank(me_total),
        "CPI tổng": ratio(me_total, users), "CPI Ads": ratio(ads_install, agg["user_ads"]),
        "ME Ads Install": blank(ads_install),
        "ME Ads Non-Install": blank(agg["ads_noninstall"]),
        "ME Booking": None,    # chi phí chung -> file Overhead riêng (xem docstring)
        "ME Branding": None,
        "Thuế": blank(agg["thue"]),
        "Me/Re": ratio(me_total, re_), "Me/Re NoAdmob": ratio(me_total, re_noadmob),
        "CAC": ratio(me_total, orders),
        "LTV/CAC": ratio(re_, me_total), "LTV/CAC NoAdmob": ratio(re_noadmob, me_total),
        "Transfer": blank(agg["transfer"]), "FO": blank(agg["fo"]),
    }


def archive(path: Path, stamp: str) -> Path | None:
    if not path.exists():
        return None
    dest = path.parents[1] / "_archive" / stamp / path.parent.name / path.name
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(path), str(dest))
    return dest


def _merge_keep_outside(target: Path, new_rows: list[dict], key, lo: str, hi: str
                        ) -> tuple[list[dict], set[str]]:
    """Gộp: giữ nguyên dòng NGOÀI khoảng vừa kéo, chỉ thay phần TRONG khoảng.

    VÌ SAO: một file đích phủ cả quý (per-market) hoặc cả năm (chi phí chung), còn một lượt
    kéo chỉ phủ đúng `--start..--end`. Ghi thẳng `new_rows` là xoá trắng phần ngoài khoảng —
    đo trên đĩa 26/08/2026: nhịp tự động kéo riêng tháng 7 sẽ thổi bay 6.032 dòng-ngày tháng 8
    khỏi 406 file quý, và 2.596/3.036 dòng (tháng 1→6 + tháng 8) của 12 file chi phí chung.
    Không cổng nào kêu vì `_pull_coverage.json` vẫn ghi tháng 7 là trọn.

    PHẢI gọi TRƯỚC `archive()`: `archive()` là `shutil.move` nên gọi sau là đọc vào hư không
    và vẫn mất trắng. So sánh chuỗi ISO (`lo <= day <= hi`) hợp lệ vì cột Date là YYYY-MM-DD.

    Trả về (dòng đã gộp, tập Date phân biệt của file CŨ) — số thứ hai để cổng co-file so lại.
    """
    old: list[dict] = []
    old_days: set[str] = set()
    if target.exists():
        with target.open(encoding="utf-8-sig") as fh:   # file cũ có thể mang BOM
            for row in csv.DictReader(fh):
                day = (row.get("Date") or "").strip()[:10]
                old_days.add(day)
                if not (lo <= day <= hi):
                    old.append(row)
    return sorted(old + new_rows, key=key), old_days


def _note_shrink(summary: dict, root: Path, target: Path,
                 merged: list[dict], old_days: set[str]) -> None:
    """Cổng CO FILE: số ngày trong file mới không được ít hơn file cũ.

    VÌ SAO cần cổng riêng: lớp lỗi "ghi đè mất phần ngoài khoảng" đã im lặng trọn vẹn —
    `_pull_coverage.json` chỉ ghi tháng vừa kéo, và `refresh_data.py --check` còn LOẠI tháng
    bị đánh `complete:false` nên mốc phủ trước/sau khi mất data giống nhau từng chữ.
    """
    new_days = {(r.get("Date") or "").strip()[:10] for r in merged}
    if len(new_days) < len(old_days):
        summary["shrunk"].append(
            (str(target.relative_to(root)), len(old_days), len(new_days)))


def write_csv(path: Path, columns: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=columns)
        writer.writeheader()
        for row in rows:
            writer.writerow({c: ("" if row.get(c) is None else row.get(c)) for c in columns})


# --------------------------------------------------------------------------- pull
def report_key_of(code: str) -> str:
    """Report Power BI của sản phẩm — `powerbi_report` trong config/projects.json.

    Không khai = dùng report chung của danh mục. Sản phẩm có report riêng (model riêng,
    tên bảng riêng) chỉ cần khai thêm một dòng ở registry + một khối ở
    config/powerbi_models.json; script này không biết mã sản phẩm nào cả.
    """
    return str((project(code) or {}).get("powerbi_report") or pbi.DEFAULT_REPORT)


def split_by_grain(names, grain: dict):
    """Tách đo theo HẠT. Đo khai `country` KHÔNG cắt được theo nền tảng: hỏi nó trong câu
    truy vấn có nền tảng thì model lặp nguyên giá trị trên từng dòng nền tảng và phép cộng
    nhân lên số lần bằng số nền tảng — số vẫn ra, không lỗi nào. Vì vậy chúng đi kèm câu
    truy vấn theo NƯỚC (cùng chỗ với chi phí chung)."""
    per_platform = {k: v for k, v in names.items() if grain.get(k) != "country"}
    per_country = {k: v for k, v in names.items() if grain.get(k) == "country"}
    return per_platform, per_country


def pull(code: str, start: date, end: date, *, dry_run: bool = False) -> dict:
    name = pbi.powerbi_name_of(code)
    rep = report_key_of(code)
    model = pbi.model_of(rep)
    plat_alias = model.get("platform_aliases") or {}
    plat_skip = set(model.get("exclude_platform") or [])
    additive_plat, additive_country = split_by_grain(ADDITIVE, model.get("grain") or {})
    extra_overhead = list(additive_country)      # cột đuôi của file chi phí chung
    core = set(market_codes())
    prefix = file_prefix(code)
    root = raw_dir("Business Metrics", code=code)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")

    daily: dict[tuple[str, str, str], dict] = defaultdict(lambda: defaultdict(float))
    overhead: dict[tuple[str, str], dict] = defaultdict(lambda: defaultdict(float))
    bi_month_total: dict[str, float] = {}
    bogus_total: list[tuple] = []   # dòng tổng giả mà lại mang số -> báo đỏ
    months: list[tuple[date, date, date]] = list(month_starts(start, end))

    print(f"[{code}] {name} — {start} .. {end}  ({len(months)} tháng)")
    for chunk_start, chunk_end, month_first in months:
        tag = month_first.strftime("%Y-%m")
        began = time.time()
        rows = pbi.query_busmetrics(list(additive_plat), chunk_start.isoformat(),
                                     chunk_end.isoformat(), project=name, report=rep)
        for record in rows:
            day = record.get("dim_date.Date")
            if not day:
                continue
            raw_plat = record.get("dim_platform.Platform")
            if raw_plat in plat_skip:
                # Dòng TỔNG GIẢ của model (vd `_All`) nằm lẫn với dòng chi tiết. Bỏ đi,
                # nhưng nếu nó mang số thì giả định đã gãy -> báo đỏ, đừng bỏ lặng lẽ.
                carried = sum(pbi.measure(record, bi) for bi in additive_plat)
                if carried:
                    bogus_total.append((day, str(raw_plat), carried))
                continue
            platform = PLATFORM_MAP.get(plat_alias.get(raw_plat, raw_plat), PLATFORM_NA)
            market = bucket_of(record.get("dim_country.country_name"), core)
            slot = daily[(market, platform, day)]
            for bi_name, key in additive_plat.items():
                slot[key] += pbi.measure(record, bi_name)

        ov_names = list(OVERHEAD) + list(additive_country)
        ov_rows = pbi.query_busmetrics(ov_names, chunk_start.isoformat(),
                                       chunk_end.isoformat(), project=name, by_platform=False,
                                       report=rep)
        for record in ov_rows:
            day = record.get("dim_date.Date")
            if not day:
                continue
            market = bucket_of(record.get("dim_country.country_name"), core)
            slot = overhead[(market, day)]
            for bi_name, key in OVERHEAD.items():
                slot[key] += pbi.measure(record, bi_name)
            for bi_name in additive_country:
                slot[bi_name] += pbi.measure(record, bi_name)

        total = pbi.query_busmetrics(["Total rev"], chunk_start.isoformat(), chunk_end.isoformat(),
                                     project=name, by_date=False, by_country=False,
                                     by_platform=False, report=rep)
        bi_month_total[tag] = pbi.measure(total[0], "Total rev") if total else 0.0
        print(f"   {tag}: {len(rows):>6} dòng chi tiết, {len(ov_rows):>4} dòng chi phí chung"
              f"  ({time.time() - began:.1f}s)")

    # ---- đối chiếu: tổng đã gom phải khớp tổng cấp dự án của Power BI, từng tháng
    gathered: dict[str, float] = defaultdict(float)
    for (_, _, day), slot in daily.items():
        gathered[day[:7]] += slot["re"]
    mismatches = []
    for tag, expected in bi_month_total.items():
        got = gathered.get(tag, 0.0)
        if abs(got - expected) > max(1.0, abs(expected) * 1e-9):
            mismatches.append((tag, expected, got))

    # ---- gom theo file đích
    # Quy ước có sẵn (land_bm_daily.py): năm phủ TRỌN VẸN -> một file cả năm; năm phủ MỘT
    # PHẦN -> file từng quý. Trộn hai kiểu cho cùng một năm là bẫy: reader ưu tiên file cả
    # năm nên file quý thành bản sao câm, còn ai gom bằng glob thì cộng đôi.
    full_year = {y for y in range(start.year, end.year + 1)
                 if start <= date(y, 1, 1) and end >= date(y, 12, 31)}
    files: dict[Path, list[dict]] = defaultdict(list)
    for (market, platform, day), slot in sorted(daily.items(),
                                                key=lambda kv: (kv[0][0], kv[0][1], kv[0][2])):
        year = int(day[:4])
        if year in full_year:
            stem = f"{prefix}busMetrics_{market}_{platform}_{year}"
        else:
            quarter = (int(day[5:7]) - 1) // 3 + 1
            stem = f"{prefix}busMetrics_{market}_{platform}_Q{quarter}_{year}"
        files[root / str(year) / f"{stem}.csv"].append(build_row(day, slot))

    ov_files: dict[Path, list[dict]] = defaultdict(list)
    for (market, day), slot in sorted(overhead.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        if not any(slot.values()):
            continue
        year = int(day[:4])
        target = root / str(year) / f"{prefix}busMetrics_Overhead_{year}.csv"
        ov_row = {"Date": day, "Thị trường": market,
                  "ME Booking": blank(slot["booking"]),
                  "ME Branding": blank(slot["branding"]),
                  "ME Tool": blank(slot["tool"]),
                  "Lương NS": blank(slot["luong"])}
        # Đo chỉ cắt được theo NƯỚC đi ra đây thành cột đuôi, thay vì lặp trên ba file nền
        # tảng. Reader đọc theo TÊN cột nên sản phẩm không có cột này vẫn đọc bình thường.
        for bi_name in extra_overhead:
            ov_row[bi_name] = blank(slot[bi_name])
        ov_files[target].append(ov_row)

    na_rows = sum(1 for (_, platform, _) in daily if platform == PLATFORM_NA)
    na_re = sum(slot["re"] for (_, platform, _), slot in daily.items() if platform == PLATFORM_NA)

    summary = {
        "code": code, "powerbi_name": name,
        "start": start.isoformat(), "end": end.isoformat(),
        "months": len(months), "rows": sum(len(v) for v in files.values()),
        "files": len(files) + len(ov_files),
        "re_total": sum(bi_month_total.values()),
        "mismatches": mismatches,
        "platform_na_rows": na_rows, "platform_na_re": na_re,
        "report": rep, "bogus_total_rows": bogus_total,
        "written": [], "shrunk": [],
    }
    # Dọn bản sao câm: năm phủ trọn thì file quý cũ của năm đó phải đi; năm phủ một phần mà
    # trên đĩa vẫn còn file cả năm thì file cả năm sẽ CHE mất số vừa ghi -> báo, không ghi lặng.
    stale: list[Path] = []
    shadowed: list[Path] = []
    for year in range(start.year, end.year + 1):
        year_dir = root / str(year)
        if not year_dir.exists():
            continue
        for market in list(market_codes()) + [BUCKET]:
            # View "read": dọn dẹp phải quét CẢ rổ chưa phân loại, không thì file `_NA_` cũ
            # nằm lại làm bản sao câm cạnh file vừa ghi.
            for platform in platform_codes(view="read"):
                whole = year_dir / f"{prefix}busMetrics_{market}_{platform}_{year}.csv"
                quarters = [year_dir / f"{prefix}busMetrics_{market}_{platform}_Q{q}_{year}.csv"
                            for q in (1, 2, 3, 4)]
                if year in full_year:
                    stale.extend(p for p in quarters if p.exists())
                elif whole.exists():
                    shadowed.append(whole)
    summary["stale"] = [str(p.relative_to(root)) for p in stale]
    summary["shadowed"] = [str(p.relative_to(root)) for p in shadowed]

    if dry_run:
        print(f"   [DRY-RUN] sẽ ghi {len(files)} file chi tiết + {len(ov_files)} file chi phí chung")
        return summary

    for path in stale:
        archive(path, stamp)

    # Khoá gộp: file per-market theo Date; file chi phí chung theo (Date, Thị trường).
    lo, hi = start.isoformat(), end.isoformat()
    for target, rows in sorted(files.items()):
        merged, old_days = _merge_keep_outside(
            target, rows, lambda r: (r.get("Date") or ""), lo, hi)
        _note_shrink(summary, root, target, merged, old_days)
        archive(target, stamp)
        write_csv(target, COLUMNS, merged)
        summary["written"].append(str(target.relative_to(root)))
    for target, rows in sorted(ov_files.items()):
        merged, old_days = _merge_keep_outside(
            target, rows,
            lambda r: ((r.get("Date") or ""), (r.get("Thị trường") or "")), lo, hi)
        _note_shrink(summary, root, target, merged, old_days)
        archive(target, stamp)
        write_csv(target, OVERHEAD_COLUMNS + extra_overhead, merged)
        summary["written"].append(str(target.relative_to(root)))

    # ---- sổ độ phủ: tháng chưa đóng trông y hệt tháng đủ nếu không ghi lại
    coverage_path = root / "_pull_coverage.json"
    coverage = {}
    if coverage_path.exists():
        try:
            coverage = json.loads(coverage_path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            coverage = {}
    today = date.today()
    for chunk_start, chunk_end, month_first in months:
        tag = month_first.strftime("%Y-%m")
        m_end = month_end_of(month_first)
        coverage[tag] = {
            "pulled_at": today.isoformat(),
            "month_end": m_end.isoformat(),
            "covered_to": chunk_end.isoformat(),
            "complete": chunk_end >= m_end and m_end < today,
            "source": "powerbi_api_pull.py (endpoint, hạt NGÀY)",
        }
    coverage.setdefault(
        "_readme",
        "Sổ chứng minh một tháng BusMetrics đã đóng hay chưa. `covered_to` là ngày cuối "
        "THỰC SỰ đã kéo; `complete` chỉ true khi phủ trọn tháng VÀ tháng đó đã kết thúc.")
    coverage_path.write_text(json.dumps(coverage, ensure_ascii=False, indent=2), encoding="utf-8")
    return summary


# --------------------------------------------------------------------------- verify
def _resolve_files(root: Path, prefix: str, market: str, platform: str, year: int) -> list[Path]:
    """Cùng thứ tự ưu tiên với `extract_bm_period.find_bm_files()`: có file trọn năm thì CHỈ dùng nó.

    Từ 26/08/2026 DANH SÁCH nền tảng cũng chung một nguồn (`registry.platform_codes`), nên
    hai bên không còn trôi khỏi nhau được — `_reader_platforms()` vẫn hỏi lại reader để cổng
    bắt được nếu có ai gõ cứng lại ở một trong hai phía.
    """
    full = root / str(year) / f"{prefix}busMetrics_{market}_{platform}_{year}.csv"
    if full.exists():
        return [full]
    return [p for q in (1, 2, 3, 4)
            if (p := root / str(year) / f"{prefix}busMetrics_{market}_{platform}_Q{q}_{year}.csv").exists()]


def _reader_platforms() -> tuple[list[str] | None, str]:
    """Danh sách nền tảng mà skill phân tích THỰC SỰ đọc — hỏi CHÍNH reader, không gõ lại.

    VÌ SAO: puller ghi cả nền tảng `NA` (dòng Power BI không gắn platform) nhưng
    `extract_bm_period` từng chỉ khai iOS/Adr/Web, nên số trong file `_NA_` không bao giờ
    được cộng vào báo cáo. Đo 26/08/2026: TS Q3/2026 reader thấy Re 2.112.839 trong khi đĩa có
    2.412.839 — thiếu 14,2% doanh thu của cả một sản phẩm, và `verify()` cũ vẫn in [OK] vì nó
    đối chiếu đĩa-CÓ-NA với Power BI. Gõ lại danh sách ở đây là dựng lại đúng cái lệch đó.

    LÙI VỀ REGISTRY khi không nạp được reader, thay vì trả None. Trả None nghĩa là coi MỌI
    file đều "reader nhìn thấy" → mục `blind` luôn rỗng → cổng tự tắt đúng lúc cần nhất. Đo
    26/08/2026: gọi `verify()` mà không chốt sản phẩm thì reader ném ProductAmbiguous ngay
    lúc import, và cổng in `blind = 0 file` trong khi trên đĩa đang có 4 file `_NA_`.
    Registry là cùng một nguồn reader dùng, nên đây là số đo thay thế đúng, không phải đoán.
    """
    try:
        import extract_bm_period as reader  # noqa: PLC0415 — nạp muộn: reader cần pandas
        # `PLATFORMS_READ` = danh sách reader được phép MỞ (có rổ chưa phân loại);
        # `PLATFORMS` = danh sách TRÌNH BÀY. Reader cũ chỉ có cái sau.
        return list(getattr(reader, "PLATFORMS_READ", reader.PLATFORMS)), ""
    except Exception as exc:                # noqa: BLE001 — thiếu reader không được làm gãy pull
        try:
            return platform_codes(view="read"), (
                f"không nạp được reader ({type(exc).__name__}: {exc}) — đo bằng registry, "
                "cùng nguồn reader dùng")
        except Exception as exc2:           # noqa: BLE001
            return None, f"{type(exc2).__name__}: {exc2}"


def _re_in_window(path: Path, start: date, end: date) -> float:
    total = 0.0
    with path.open(encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            day = (row.get("Date") or "").strip()[:10]
            try:
                stamp = date.fromisoformat(day)
            except ValueError:
                continue
            if start <= stamp <= end:
                try:
                    total += float(row.get("Re") or 0)
                except ValueError:
                    pass
    return total


def verify(code: str, start: date, end: date) -> dict:
    """Đối chiếu BA con số, từng tháng: Power BI · tổng trên đĩa · tổng mà READER thật sự thấy.

    Con số thứ ba là điểm khác biệt: đĩa có thể đủ mà lệnh phân tích vẫn ra thiếu, vì reader
    chỉ mở những nền tảng nó khai (xem `_reader_platforms()`). Đối chiếu hai số như trước thì
    khoảng trống đó nằm ngoài tầm cổng — in [OK] trong khi báo cáo ra số nhỏ hơn.
    """
    name = pbi.powerbi_name_of(code)
    rep = report_key_of(code)
    prefix = file_prefix(code)
    root = raw_dir("Business Metrics", code=code)
    markets = list(market_codes()) + [BUCKET]
    platforms = platform_codes(view="read")
    reader_platforms, reader_err = _reader_platforms()

    on_disk: dict[str, float] = defaultdict(float)
    reader_sees: dict[str, float] = defaultdict(float)
    blind: list[tuple[str, float]] = []     # file reader không bao giờ mở + Re trong kỳ
    seen_files: set[Path] = set()
    for year in range(start.year, end.year + 1):
        for market in markets:
            for platform in platforms:
                visible = reader_platforms is None or platform in reader_platforms
                for path in _resolve_files(root, prefix, market, platform, year):
                    if path in seen_files:
                        continue
                    seen_files.add(path)
                    with path.open(encoding="utf-8-sig") as fh:
                        for row in csv.DictReader(fh):
                            day = (row.get("Date") or "").strip()[:10]
                            try:
                                stamp = date.fromisoformat(day)
                            except ValueError:
                                continue
                            if start <= stamp <= end:
                                try:
                                    value = float(row.get("Re") or 0)
                                except ValueError:
                                    continue
                                on_disk[day[:7]] += value
                                if visible:
                                    reader_sees[day[:7]] += value
                    if not visible:
                        blind.append((str(path.relative_to(root)),
                                      _re_in_window(path, start, end)))

    rows = []
    for chunk_start, chunk_end, month_first in month_starts(start, end):
        tag = month_first.strftime("%Y-%m")
        total = pbi.query_busmetrics(["Total rev"], chunk_start.isoformat(), chunk_end.isoformat(),
                                     project=name, by_date=False, by_country=False,
                                     by_platform=False, report=rep)
        expected = pbi.measure(total[0], "Total rev") if total else 0.0
        got = on_disk.get(tag, 0.0)
        rows.append((tag, expected, got, reader_sees.get(tag, 0.0), got - expected))
    return {"code": code, "rows": rows, "files": len(seen_files),
            "blind": sorted(blind, key=lambda kv: -kv[1]), "reader_error": reader_err}


# --------------------------------------------------------------------------- cli
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--product", help="mã sản phẩm (hoặc biến môi trường PROJECT_CODE)")
    parser.add_argument("--start", required=True, help="ngày đầu (YYYY-MM-DD)")
    parser.add_argument("--end", required=True, help="ngày cuối, TÍNH CẢ ngày này (YYYY-MM-DD)")
    parser.add_argument("--dry-run", action="store_true", help="chỉ đếm, không ghi file")
    parser.add_argument("--verify", action="store_true",
                        help="không kéo — chỉ đối chiếu số ĐÃ có trên đĩa với Power BI")
    args = parser.parse_args()

    code = focus()  # đọc --product / PROJECT_CODE, báo lỗi rõ nếu không nêu
    start = date.fromisoformat(args.start)
    end = date.fromisoformat(args.end)
    if end < start:
        parser.error("--end phải >= --start")

    if args.verify:
        result = verify(code, start, end)
        bad = 0
        print(f"[{code}] đối chiếu {result['files']} file trên đĩa vs Power BI")
        if result.get("reader_error"):
            print(f"   [!] không nạp được reader để đo cột 'reader thấy': {result['reader_error']}")
        print(f"   {'kỳ':<9}{'Power BI':>20}{'trên đĩa':>20}{'reader thấy':>20}{'lệch':>18}")
        for tag, expected, got, seen, delta in result["rows"]:
            mark = "" if abs(delta) <= max(1.0, abs(expected) * 1e-6) else "  <<<"
            if mark:
                bad += 1
            print(f"   {tag:<9}{expected:>20,.0f}{got:>20,.0f}{seen:>20,.0f}{delta:>18,.0f}{mark}")
        print(f"   {'KHỚP' if not bad else f'LỆCH {bad} kỳ'}")
        # Đĩa đủ mà reader mù thì báo cáo vẫn ra số thiếu — phải đỏ, không được in [OK] rồi thôi.
        blind = [(name, value) for name, value in result.get("blind", []) if value]
        if blind:
            missed = sum(value for _n, value in blind)
            print(f"   [ĐỎ] {len(blind)} file nằm ngoài danh sách nền tảng của skill phân tích "
                  f"— {missed:,.0f} VND doanh thu không lệnh nào đọc:")
            for bname, value in blind[:8]:
                print(f"        {bname}  (Re {value:,.0f})")
        return 1 if (bad or blind) else 0

    summary = pull(code, start, end, dry_run=args.dry_run)
    print(f"   Re toàn kỳ (Power BI): {summary['re_total']:,.0f}")
    if summary["mismatches"]:
        print("   [ĐỎ] tổng gom được KHÔNG khớp tổng cấp dự án:")
        for tag, expected, got in summary["mismatches"]:
            print(f"        {tag}: Power BI {expected:,.2f} vs gom {got:,.2f}"
                  f"  lệch {got - expected:,.2f}")
    else:
        print(f"   [OK] {summary['months']}/{summary['months']} tháng khớp tổng cấp dự án")
    if summary.get("bogus_total_rows"):
        print(f"   [ĐỎ] {len(summary['bogus_total_rows'])} dòng TỔNG GIẢ của model lại mang số "
              f"— giả định `exclude_platform` trong config/powerbi_models.json đã gãy:")
        for day, plat, carried in summary["bogus_total_rows"][:6]:
            print(f"        {day} · {plat}: {carried:,.2f}")
    if summary["platform_na_re"]:
        print(f"   [!] {summary['platform_na_rows']} dòng không gắn platform "
              f"(Re {summary['platform_na_re']:,.0f}) — đã ghi ra file _{PLATFORM_NA}_")
    if summary.get("stale"):
        print(f"   Đã dọn {len(summary['stale'])} file quý cũ bị file cả năm thay thế")
    if summary.get("shadowed"):
        print(f"   [ĐỎ] {len(summary['shadowed'])} file CẢ NĂM còn trên đĩa sẽ CHE file quý vừa ghi "
              f"— kéo trọn năm đó, hoặc chuyển file cả năm vào _archive/:")
        for name in summary["shadowed"][:6]:
            print(f"        {name}")
    if summary.get("shrunk"):
        print(f"   [ĐỎ] {len(summary['shrunk'])} file CO LẠI sau khi ghi — số ngày ít hơn bản cũ, "
              f"bản lùi nằm trong _archive/:")
        for name, before, after in summary["shrunk"][:6]:
            print(f"        {name}: {before} → {after} ngày")
    if not args.dry_run:
        print(f"   Đã ghi {len(summary['written'])} file, {summary['rows']} dòng ngày")
    return 1 if (summary["mismatches"] or summary.get("shrunk")
                 or summary.get("bogus_total_rows")) else 0


if __name__ == "__main__":
    raise SystemExit(main())
