#!/usr/bin/env python3
"""powerbi_api_pkgmix.py — Kéo CƠ CẤU GÓI BÁN theo NGÀY, qua endpoint Power BI.

Nguồn là trang "IAP & Transfer" của report BusMetrics (section `d505190fbfe381b19d68`).
Các ô trên trang đó đọc từ bảng `total_revenue` (một dòng = một đơn) và bộ đo
`measure_iap&sub` — cùng một endpoint `/explore/querydata` mà `powerbi_api_pull.py`
đang dùng, nên không cần mở trình duyệt.

Khác `powerbi_sales_pkg_mix.py` (lái giao diện rồi bấm Export) ở ba điểm:
  * Hạt NGÀY thay vì tháng, và cắt tới tận **SKU** chứ không chỉ nhóm thời hạn gói.
  * Phủ MỌI thị trường. Bản xuất giao diện chỉ lấy 5 thị trường lõi nên bỏ sót phần
    còn lại — đo T5/2026 của một sản phẩm: 880.226.698 đ trên 5 nước so với
    932.234.223 đ toàn cầu, tức thiếu 5,6% doanh thu mà bảng không hề báo.
  * Có đối chiếu bắt buộc từng tháng với tổng cấp dự án của chính Power BI.

HAI CÁI BẪY của nguồn này — sai một trong hai là số lệch mà không có cảnh báo:
  1. **Tiền tệ.** Không lọc `dim_currency` thì mọi số ra USD (đo: 33.675,80 so với
     881.770.059,67). Script LUÔN ép `Currency = VND`.
  2. **Tên đo hứa ít hơn thứ nó đo.** `IAP Revenue` của trang này = IAP **+ Transfer**
     (đối chiếu T7/2026: 404.119.361,54 + 477.650.698,13 = 881.770.059,67). Muốn tổng
     doanh thu gồm cả Admob thì đọc cột `TotalRevenue`. Giữ nguyên tên gốc của nguồn
     để còn đối chiếu ngược với BI — đừng dịch, đừng đổi.

GHI LÀ GỘP, KHÔNG GHI ĐÈ (vá 28/10/2026, process-incidents #15). File đích phủ cả NĂM, còn một lượt
kéo chỉ phủ đúng `--start..--end` — nên chỉ phần TRONG cửa sổ được thay, mọi dòng có `Date` ngoài cửa
sổ giữ nguyên (`pbi.merge_keep_outside`). Trước bản vá, lệnh kéo MỘT tháng (đúng thứ `refresh_data.py
--include powerbi` làm mỗi nhịp) để file năm chỉ còn tháng đó. Cổng CO FILE (`pbi.note_shrink`): file
mới ít ngày hơn bản cũ thì lệnh BÁO ĐỎ và thoát mã 1; bản cũ nằm trong `Business Metrics/_archive/`.

Cách dùng:
    python scripts/powerbi_api_pkgmix.py --product MA --start 2025-06-01 --end 2026-08-15
    python scripts/powerbi_api_pkgmix.py --product MA --start 2026-08-01 --end 2026-08-15 --dry-run
    python scripts/powerbi_api_pkgmix.py --product MA --start 2025-06-01 --end 2026-08-15 --verify
    python scripts/powerbi_api_pkgmix.py --selftest        # offline: cây giả + Power BI giả, không chạm dữ liệu thật
    python scripts/for_each_product.py --products active -- \
        python scripts/powerbi_api_pkgmix.py --start 2025-06-01 --end 2026-08-15

PRODUCT-AGNOSTIC: mã sản phẩm, tên trên Power BI, danh sách thị trường và đường dẫn dữ
liệu đều đọc lúc chạy từ `config/` qua `scripts/registry.py` + `scripts/product.py`.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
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
from registry import market_codes, normalize_market  # noqa: E402

BUCKET = "Other"
PLATFORM_NA = "NA"
#: Cột `Platform` giữ NGUYÊN nhãn của nguồn (`Android` / `iOS` / `Web`) — KHÔNG đổi sang mã
#: `Adr` như trong TÊN FILE của BusMetrics. Hai chỗ này là hai quy ước khác nhau: tên file
#: dùng mã, còn cột trong sổ gói dùng nhãn, và `ua_weekly/build_bus.py` ghép sổ gói vào lát
#: BusMetrics bằng chính nhãn đó (`platform_label("Adr") == "Android"`). Ghi `Adr` vào cột này
#: thì mọi ô của sổ gói trượt khỏi lát tương ứng và chiều `Pack mix` khoá sạch — đã đo: 109
#: ô trượt trên 13 sản phẩm.

# Chiều cắt: SKU là hạt mịn nhất. `sub_duration1` / `sub_type` GẦN như suy được từ SKU nhưng
# KHÔNG tuyệt đối — đo toàn kỳ 15 tháng của một sản phẩm: 473 SKU, trong đó 1 SKU rơi vào hai
# nhóm thời hạn khác nhau (cùng mã bán nhưng đổi gói giữa chừng). Vì vậy cả ba cùng nằm trong
# khoá gom, không suy một cái từ cái kia — suy là gộp nhầm hai gói thành một.
DIMS = [
    ("d", "dim_date", "Date"),
    ("c", "dim_country", "country_name"),
    ("p", "dim_platform", "Platform"),
    ("t", "total_revenue", "sku"),
    ("t", "total_revenue", "sub_duration1"),
    ("t", "total_revenue", "sub_type"),
]
# Tên đo GIỮ NGUYÊN VĂN của Power BI — dịch đi là mất đường đối chiếu ngược với BI.
# Cả bảy đều CỘNG ĐƯỢC qua (ngày × nước × nền tảng × SKU): đã đo khớp tổng gộp từng chỉ số.
# CỐ Ý KHÔNG lấy `TotalRevenue`: nó gồm cả Admob, mà Admob không có SKU — kéo vào đây là
# thêm 10.598 dòng rỗng gói (16,4% số dòng) mang 32,8% giá trị, và chép lại lần thứ hai
# khoản doanh thu mà BusMetrics đã giữ. Cần tổng doanh thu thì đọc `Re` bên BusMetrics.
MEASURES = ["IAP Revenue", "Order number", "Renew Rev",
            "Refund Rev", "Number Refund", "Freetrial", "Renew User"]
CURRENCY_FILTER = [("cu", "dim_currency", "Currency", "VND")]

COLUMNS = ["Date", "Market", "Platform", "SKU", "SubDuration", "SubType"] + MEASURES

# File cũ do đường giao diện sinh: {mã}_salesPkgMix_byMarketPlatform_<nhãn kỳ>.csv
LEGACY_RX = re.compile(r"salesPkgMix_byMarketPlatform_(\d{4}-\d{2})(?:_(\d{4}-\d{2}))?\.csv$")


def month_starts(start: date, end: date):
    cur = date(start.year, start.month, 1)
    while cur <= end:
        last = date(cur.year + (cur.month == 12), cur.month % 12 + 1, 1) - timedelta(days=1)
        yield max(cur, start), min(last, end), cur
        cur = last + timedelta(days=1)


def month_end_of(day: date) -> date:
    return date(day.year + (day.month == 12), day.month % 12 + 1, 1) - timedelta(days=1)


def bucket_of(country: str | None, core: set[str]) -> str:
    if not country:
        return BUCKET
    code = normalize_market(str(country))
    return code if code in core else BUCKET


def blank(value: float):
    """0 ở đây nghĩa là 'không có dòng nào', không phải 'đo được bằng 0'."""
    return value if value else None


def archive(path: Path, stamp: str) -> None:
    dest = path.parents[2] / "_archive" / stamp / "Sales Package Structure" / path.parent.name
    dest.mkdir(parents=True, exist_ok=True)
    shutil.move(str(path), str(dest / path.name))


def write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS)
        writer.writeheader()
        for row in rows:
            writer.writerow({c: ("" if row.get(c) is None else row.get(c)) for c in COLUMNS})


def _legacy_inside(path: Path, start: date, end: date) -> bool:
    """File cũ có nhãn kỳ nằm TRỌN trong khoảng vừa kéo → bản mới đã phủ, đem cất đi."""
    m = LEGACY_RX.search(path.name)
    if not m:
        return False
    first = date(int(m.group(1)[:4]), int(m.group(1)[5:7]), 1)
    last_label = m.group(2) or m.group(1)
    last = month_end_of(date(int(last_label[:4]), int(last_label[5:7]), 1))
    return start <= first and last <= end


def pull(code: str, start: date, end: date, *, dry_run: bool = False) -> dict:
    name = pbi.powerbi_name_of(code)
    core = set(market_codes())
    prefix = file_prefix(code)
    root = raw_dir("Business Metrics", "Sales Package Structure", code=code)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")

    daily: dict[tuple, dict] = defaultdict(lambda: defaultdict(float))
    bi_month_total: dict[str, float] = {}
    months = list(month_starts(start, end))

    print(f"[{code}] {name} — cơ cấu gói {start} .. {end}  ({len(months)} tháng)")
    for chunk_start, chunk_end, month_first in months:
        tag = month_first.strftime("%Y-%m")
        began = time.time()
        rows = pbi.run_query(pbi.build_semantic_query(
            DIMS, [("i", "measure_iap&sub", m) for m in MEASURES],
            chunk_start.isoformat(), chunk_end.isoformat(),
            project=name, filters=CURRENCY_FILTER))
        for record in rows:
            day = record.get("dim_date.Date")
            if not day:
                continue
            key = (bucket_of(record.get("dim_country.country_name"), core),
                   record.get("dim_platform.Platform") or PLATFORM_NA,
                   day,
                   record.get("total_revenue.sku"),
                   record.get("total_revenue.sub_duration1"),
                   record.get("total_revenue.sub_type"))
            slot = daily[key]
            for measure_name in MEASURES:
                slot[measure_name] += pbi.measure_of(record, "measure_iap&sub", measure_name)

        total = pbi.run_query(pbi.build_semantic_query(
            [], [("i", "measure_iap&sub", "IAP Revenue")],
            chunk_start.isoformat(), chunk_end.isoformat(),
            project=name, filters=CURRENCY_FILTER))
        bi_month_total[tag] = pbi.measure_of(total[0], "measure_iap&sub", "IAP Revenue") if total else 0.0
        print(f"   {tag}: {len(rows):>6} dòng  ({time.time() - began:.1f}s)")

    gathered: dict[str, float] = defaultdict(float)
    for (_, _, day, *_), slot in daily.items():
        gathered[day[:7]] += slot["IAP Revenue"]
    mismatches = [(tag, exp, gathered.get(tag, 0.0))
                  for tag, exp in bi_month_total.items()
                  if abs(gathered.get(tag, 0.0) - exp) > max(1.0, abs(exp) * 1e-9)]

    files: dict[Path, list[dict]] = defaultdict(list)
    for (market, platform, day, sku, duration, sub_type), slot in daily.items():
        year = int(day[:4])
        row = {"Date": day, "Market": market, "Platform": platform, "SKU": sku,
               "SubDuration": duration, "SubType": sub_type}
        row.update({m: blank(slot[m]) for m in MEASURES})
        files[root / str(year) / f"{prefix}salesPkgMix_daily_{year}.csv"].append(row)

    legacy = [p for p in root.glob("*/*.csv") if _legacy_inside(p, start, end)]
    summary = {"code": code, "months": len(months), "rows": sum(len(v) for v in files.values()),
               "files": len(files), "mismatches": mismatches,
               "revenue": sum(bi_month_total.values()),
               "legacy": [str(p.relative_to(root)) for p in legacy],
               "skus": len({k[3] for k in daily}),
               "shrunk": [], "kept": {}}

    # GỘP theo cửa sổ: dòng có `Date` ngoài `--start..--end` của file cũ GIỮ NGUYÊN, chỉ phần trong
    # cửa sổ được thay (process-incidents #15). Phải tính TRƯỚC khi cất file cũ — `archive()` là
    # `shutil.move` — và TRƯỚC nhánh --dry-run, để dry-run in đúng thứ sẽ được ghi kể cả cảnh báo
    # co file.
    lo, hi = start.isoformat(), end.isoformat()
    sort_key = lambda r: (r["Date"], r["Market"], r["Platform"], r["SKU"] or "")  # noqa: E731
    merged_files: dict[Path, list[dict]] = {}
    for target, rows in sorted(files.items()):
        merged, old_days = pbi.merge_keep_outside(target, rows, sort_key, lo, hi)
        pbi.note_shrink(summary, root, target, merged, old_days)
        summary["kept"][str(target.relative_to(root))] = len(merged) - len(rows)
        merged_files[target] = merged
    if dry_run:
        print(f"   [DRY-RUN] sẽ ghi {len(files)} file: {summary['rows']} dòng trong cửa sổ "
              f"+ {sum(summary['kept'].values())} dòng giữ nguyên ngoài cửa sổ")
        return summary

    for path in legacy:
        archive(path, stamp)
    for target, merged in sorted(merged_files.items()):
        if target.exists():
            archive(target, stamp)
        write_csv(target, merged)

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
        coverage[tag] = {"pulled_at": today.isoformat(), "month_end": m_end.isoformat(),
                         "covered_to": chunk_end.isoformat(),
                         "complete": chunk_end >= m_end and m_end < today,
                         "source": "powerbi_api_pkgmix.py (endpoint, hạt NGÀY × SKU, VND)"}
    coverage.setdefault(
        "_readme",
        "Sổ độ phủ cơ cấu gói. `covered_to` là ngày cuối THỰC SỰ đã kéo; `complete` chỉ true "
        "khi phủ trọn tháng VÀ tháng đó đã kết thúc. Mọi số trong file là VND.")
    coverage_path.write_text(json.dumps(coverage, ensure_ascii=False, indent=2), encoding="utf-8")
    return summary


def verify(code: str, start: date, end: date) -> dict:
    name = pbi.powerbi_name_of(code)
    prefix = file_prefix(code)
    root = raw_dir("Business Metrics", "Sales Package Structure", code=code)
    on_disk: dict[str, float] = defaultdict(float)
    seen = 0
    for year in range(start.year, end.year + 1):
        path = root / str(year) / f"{prefix}salesPkgMix_daily_{year}.csv"
        if not path.exists():
            continue
        seen += 1
        with path.open(encoding="utf-8-sig") as fh:
            for row in csv.DictReader(fh):
                try:
                    stamp = date.fromisoformat((row.get("Date") or "")[:10])
                except ValueError:
                    continue
                if start <= stamp <= end:
                    try:
                        on_disk[row["Date"][:7]] += float(row.get("IAP Revenue") or 0)
                    except ValueError:
                        pass
    rows = []
    for chunk_start, chunk_end, month_first in month_starts(start, end):
        total = pbi.run_query(pbi.build_semantic_query(
            [], [("i", "measure_iap&sub", "IAP Revenue")],
            chunk_start.isoformat(), chunk_end.isoformat(),
            project=name, filters=CURRENCY_FILTER))
        expected = pbi.measure_of(total[0], "measure_iap&sub", "IAP Revenue") if total else 0.0
        tag = month_first.strftime("%Y-%m")
        rows.append((tag, expected, on_disk.get(tag, 0.0), on_disk.get(tag, 0.0) - expected))
    return {"code": code, "rows": rows, "files": seen}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--product", help="mã sản phẩm (hoặc biến môi trường PROJECT_CODE)")
    parser.add_argument("--start", help="ngày đầu (YYYY-MM-DD) — bắt buộc trừ khi --selftest")
    parser.add_argument("--end", help="ngày cuối, TÍNH CẢ ngày này (YYYY-MM-DD) — bắt buộc trừ khi --selftest")
    parser.add_argument("--dry-run", action="store_true", help="chỉ đếm, không ghi file")
    parser.add_argument("--verify", action="store_true",
                        help="không kéo — chỉ đối chiếu số đã có trên đĩa với Power BI")
    parser.add_argument("--selftest", action="store_true",
                        help="chạy offline trên cây giả + Power BI giả: chứng minh kéo cửa sổ hẹp "
                             "không làm mất tháng ngoài cửa sổ; không mạng, không chạm dữ liệu thật")
    args = parser.parse_args()

    if args.selftest:
        return _selftest()
    if not (args.start and args.end):
        parser.error("--start và --end là bắt buộc (trừ khi --selftest)")

    code = focus()
    start = date.fromisoformat(args.start)
    end = date.fromisoformat(args.end)
    if end < start:
        parser.error("--end phải >= --start")

    if args.verify:
        result = verify(code, start, end)
        bad = 0
        print(f"[{code}] đối chiếu {result['files']} file trên đĩa vs Power BI")
        print(f"   {'kỳ':<9}{'Power BI':>20}{'trên đĩa':>20}{'lệch':>16}")
        for tag, expected, got, delta in result["rows"]:
            mark = "" if abs(delta) <= max(1.0, abs(expected) * 1e-6) else "  <<<"
            bad += 1 if mark else 0
            print(f"   {tag:<9}{expected:>20,.0f}{got:>20,.0f}{delta:>16,.0f}{mark}")
        print(f"   {'KHỚP' if not bad else f'LỆCH {bad} kỳ'}")
        return 1 if bad else 0

    summary = pull(code, start, end, dry_run=args.dry_run)
    print(f"   IAP+Transfer toàn kỳ (Power BI): {summary['revenue']:,.0f} đ | {summary['skus']} SKU")
    if summary["mismatches"]:
        print("   [ĐỎ] tổng gom được KHÔNG khớp tổng cấp dự án:")
        for tag, expected, got in summary["mismatches"]:
            print(f"        {tag}: Power BI {expected:,.2f} vs gom {got:,.2f}")
    else:
        print(f"   [OK] {summary['months']}/{summary['months']} tháng khớp tổng cấp dự án")
    if summary["legacy"] and not args.dry_run:
        print(f"   Đã cất {len(summary['legacy'])} file cũ của đường giao diện (kỳ đã được phủ lại)")
    if summary["shrunk"]:
        when = "sẽ CO LẠI" if args.dry_run else "CO LẠI sau khi ghi"
        tail = "" if args.dry_run else ", bản lùi nằm trong Business Metrics/_archive/"
        print(f"   [ĐỎ] {len(summary['shrunk'])} file {when} — số ngày ít hơn bản cũ{tail}:")
        for name, before, after in summary["shrunk"][:6]:
            print(f"        {name}: {before} → {after} ngày")
    if not args.dry_run:
        kept = sum(summary["kept"].values())
        print(f"   Đã ghi {summary['files']} file: {summary['rows']} dòng mới trong cửa sổ "
              f"+ {kept} dòng giữ nguyên ngoài cửa sổ")
    return 1 if (summary["mismatches"] or summary["shrunk"]) else 0


# --------------------------------------------------------------------------- selftest
def _selftest() -> int:
    """Offline: cây giả trong thư mục tạm + Power BI giả. Chứng minh cửa sổ hẹp KHÔNG làm mất tháng
    ngoài cửa sổ (đúng lỗi process-incidents #15) và cổng co file kêu đúng lúc.

    Không mạng, không đọc config sản phẩm, không chạm một byte dữ liệu thật: mọi tên chạm ra ngoài
    (`raw_dir`, `file_prefix`, `market_codes`, `normalize_market`, và lớp gọi `pbi.*`) bị thay bằng
    bản giả trong phạm vi hàm này rồi khôi phục.
    """
    import contextlib
    import hashlib
    import io
    import tempfile

    state = {"val": 1.0, "max_days": None}
    fake_prefix = "ZZ_"      # mã sản phẩm GIẢ — tên file dựng từ biến này, không gõ cứng `{mã}_salesPkg…`
    per_day = 2 * 2          # 2 nước × 2 SKU, một nền tảng
    fails: list[str] = []

    def check(ok: bool, label: str) -> None:
        print(f"   [{'OK  ' if ok else 'FAIL'}] {label}")
        if not ok:
            fails.append(label)

    def window_days(lo: str, hi: str) -> list[str]:
        a, b = date.fromisoformat(lo), date.fromisoformat(hi)
        days = [(a + timedelta(days=i)).isoformat() for i in range((b - a).days + 1)]
        return days[:state["max_days"]] if state["max_days"] else days

    def fake_query(dims, measures, lo, hi, **_kw):
        return {"dims": list(dims), "lo": lo, "hi": hi}

    def fake_run(body, report=None):
        days = window_days(body["lo"], body["hi"])
        if not body["dims"]:                                     # tổng cấp dự án của tháng
            return [{"measure_iap&sub.IAP Revenue": len(days) * per_day * state["val"]}]
        out = []
        for day in days:
            for country in ("Japan", "Vietnam"):
                for sku in ("sku_a", "sku_b"):
                    rec = {"dim_date.Date": day, "dim_country.country_name": country,
                           "dim_platform.Platform": "iOS", "total_revenue.sku": sku,
                           "total_revenue.sub_duration1": "1M", "total_revenue.sub_type": "Standard"}
                    rec.update({f"measure_iap&sub.{m}": state["val"] for m in MEASURES})
                    out.append(rec)
        return out

    def read_rows(path: Path) -> list[dict]:
        with path.open(encoding="utf-8-sig", newline="") as fh:
            return list(csv.DictReader(fh))

    def months_of(rows: list[dict]) -> dict:
        out: dict[str, int] = defaultdict(int)
        for r in rows:
            out[r["Date"][:7]] += 1
        return dict(sorted(out.items()))

    saved = {name: globals()[name] for name in ("raw_dir", "file_prefix", "market_codes", "normalize_market")}
    saved_pbi = {name: getattr(pbi, name) for name in ("powerbi_name_of", "build_semantic_query", "run_query")}
    try:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            globals().update(
                raw_dir=lambda family="", *parts, code=None, ensure=False: base.joinpath(family, *parts),
                file_prefix=lambda code=None: fake_prefix,
                market_codes=lambda *a, **k: ["JP", "VN"],
                normalize_market=lambda name: {"Japan": "JP", "Vietnam": "VN"}.get(name, name))
            pbi.powerbi_name_of = lambda code: "ZZ"
            pbi.build_semantic_query = fake_query
            pbi.run_query = fake_run
            target = (base / "Business Metrics" / "Sales Package Structure" / "2026"
                      / f"{fake_prefix}salesPkgMix_daily_2026.csv")

            def run(start: str, end: str, **kw) -> tuple[dict, str]:
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    summary = pull("ZZ", date.fromisoformat(start), date.fromisoformat(end), **kw)
                return summary, buf.getvalue()

            print("selftest powerbi_api_pkgmix — cây giả, Power BI giả")
            # 1) nền: nửa đầu năm (01–06)
            state["val"] = 1.0
            run("2026-01-01", "2026-06-30")
            base_rows = read_rows(target)
            base_lines = {m: [tuple(r.values()) for r in base_rows if r["Date"][:7] == m] for m in months_of(base_rows)}
            check(sorted(months_of(base_rows)) == [f"2026-0{m}" for m in range(1, 7)],
                  "nền: file có đủ 6 tháng 01–06")

            # 2) cửa sổ MỘT tháng (đúng cách refresh_data --include powerbi gọi) — các tháng khác không được mất
            state["val"] = 2.0
            summary, _ = run("2026-07-01", "2026-07-31")
            rows = read_rows(target)
            m = months_of(rows)
            check(sorted(m) == [f"2026-0{i}" for i in range(1, 8)],
                  "cửa sổ 07/2026: file có 7 tháng 01–07 (tháng ngoài cửa sổ KHÔNG mất)")
            check(all([tuple(r.values()) for r in rows if r["Date"][:7] == mm] == base_lines[mm] for mm in base_lines),
                  "cửa sổ 07/2026: dòng 01–06 giữ nguyên từng ô so với trước khi kéo")
            check(all(float(r["IAP Revenue"]) == 2.0 for r in rows if r["Date"][:7] == "2026-07"),
                  "cửa sổ 07/2026: dòng tháng 07 là dòng MỚI")
            check(summary["shrunk"] == [], "cửa sổ 07/2026: cổng co file im lặng khi file không co")

            # 3) kéo lại MỘT tháng giữa file — chỉ tháng đó bị thay
            state["val"] = 3.0
            run("2026-03-01", "2026-03-31")
            rows = read_rows(target)
            check(months_of(rows) == m, "kéo lại 03/2026: số dòng từng tháng không đổi")
            check(all(float(r["IAP Revenue"]) == (3.0 if r["Date"][:7] == "2026-03" else
                                                  2.0 if r["Date"][:7] == "2026-07" else 1.0) for r in rows),
                  "kéo lại 03/2026: chỉ tháng 03 mang giá trị mới, các tháng khác nguyên")

            # 4) cửa sổ lệch giữa tháng — ngày ngoài cửa sổ của CÙNG tháng cũng giữ nguyên
            state["val"] = 4.0
            run("2026-05-10", "2026-05-20")
            rows = read_rows(target)
            may = {r["Date"]: float(r["IAP Revenue"]) for r in rows if r["Date"][:7] == "2026-05"}
            check(len(may) == 31 and all(v == (4.0 if "2026-05-10" <= d <= "2026-05-20" else 1.0)
                                         for d, v in may.items()),
                  "cửa sổ 10–20/05: tháng 05 vẫn đủ 31 ngày, chỉ 11 ngày trong cửa sổ được thay")

            # 5) dry-run: không ghi một byte, nhưng in số dòng giữ lại
            digest = hashlib.sha256(target.read_bytes()).hexdigest()
            state["val"] = 5.0
            summary, text = run("2026-07-01", "2026-07-31", dry_run=True)
            check(hashlib.sha256(target.read_bytes()).hexdigest() == digest, "dry-run: file không đổi một byte")
            check("giữ nguyên ngoài cửa sổ" in text and sum(summary["kept"].values()) > 0,
                  "dry-run: báo số dòng giữ nguyên ngoài cửa sổ")

            # 6) cổng co file: Power BI trả ÍT NGÀY hơn bản cũ trong cùng cửa sổ → phải đỏ
            state["val"], state["max_days"] = 6.0, 5
            summary, _ = run("2026-07-01", "2026-07-31")
            state["max_days"] = None
            check(len(summary["shrunk"]) == 1 and summary["shrunk"][0][1] > summary["shrunk"][0][2],
                  "cổng co file: Power BI trả 5 ngày thay cho 31 → file đánh dấu CO LẠI")
            archived = list((base / "Business Metrics" / "_archive").glob("*/Sales Package Structure/2026/*.csv"))
            check(len(archived) >= 1, "bản cũ được cất vào Business Metrics/_archive/ trước khi ghi")
    finally:
        globals().update(saved)
        for name, fn in saved_pbi.items():
            setattr(pbi, name, fn)
    print(f"   {'TẤT CẢ ĐẠT' if not fails else f'{len(fails)} ca RỚT'}")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
