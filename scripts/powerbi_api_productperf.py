#!/usr/bin/env python3
"""powerbi_api_productperf.py — Kéo RETENTION + ENGAGEMENT + Onboarding CR theo NGÀY.

Nguồn là report **"Product Performance - New Ver"** (khai trong `powerbi_api.REPORTS`
dưới khoá `product_perf`) — một model KHÁC với model BusMetrics, đi qua cùng endpoint
`/explore/querydata`, không mở trình duyệt.

BA CÁI BẪY của nguồn này. Sai một trong ba là số vẫn ra, vẫn trông như tỉ lệ hợp lệ,
và không có cảnh báo nào:

  1. **Chiều nào cũng có một dòng tổng giả.** `dim_country` có `_All`, `dim_version` có
     `All`, `dim_platform` có `_All` — chúng nằm LẪN với các dòng chi tiết. Không lọc thì
     phép gộp nhân chồng lên nhau: đo một sản phẩm T7/2026, `New User` phồng từ 96.541 lên
     6.685.302 (gấp 69 lần) và R1 tụt từ 19,8% xuống 2,6%.
     ⇒ Script LUÔN ép `version = All`, và luôn chốt rõ chiều nước/nền tảng đang đứng ở đâu.

  2. **TỈ LỆ KHÔNG CỘNG ĐƯỢC.** R1/R7/R30, DAU/MAU, Onboarding CR là tỉ lệ; cộng tỉ lệ của
     Nhật với tỉ lệ của Việt Nam không ra tỉ lệ của "Nhật + Việt Nam". Vì vậy MỌI ô trong
     file này đều do chính Power BI tính ở ĐÚNG độ cắt được ghi trong dòng đó — kể cả rổ
     `Other` (lọc LOẠI TRỪ nhóm kéo lẻ, xem `MARKET_VIEW`) và dòng `Total`. **Đừng cộng các dòng lại với nhau**:
     chọn đúng một độ cắt rồi đọc, hoặc kéo thêm độ cắt mình cần.

  3. **`Web` là một giống khác, không phải "nền tảng thứ ba".** Đo cùng sản phẩm đó: Web có
     1.017.676 "người dùng mới" so với 96.541 của app, và R1 0,7% so với 19,8%. Gộp Web vào
     là kéo mọi tỉ lệ app xuống sàn. Vì vậy dòng nền tảng `App` ở đây = **Android + iOS**,
     ĐÚNG như trang report chốt, KHÔNG gồm Web. Web vẫn được ghi ra thành dòng riêng để
     không mất số, nhưng đọc chung với app là sai.

Neo đối chiếu: `All User1` của (Total, App) khớp TỪNG NGƯỜI với `User tổng` của BusMetrics
(đo T7/2026: cả hai đều 125.213) — dùng nó để bắt lệch giữa hai nguồn.
Ngược lại `New User1` ở đây KHÁC `New User Tổng` của BusMetrics (96.541 so với 77.485 cùng kỳ): hai
hệ đếm khác nhau, không phải lỗi — đừng "sửa" cho bằng nhau.

GHI LÀ GỘP, KHÔNG GHI ĐÈ (vá 28/10/2026, process-incidents #15) — cả hạt ngày lẫn `--monthly`. File
năm phủ cả NĂM, còn một lượt kéo chỉ phủ đúng `--start..--end`: chỉ phần TRONG cửa sổ được thay, dòng
có nhãn (`Date`, hoặc `Month` ở hạt tháng) ngoài cửa sổ giữ nguyên (`pbi.merge_keep_outside`). Trước
bản vá, kéo `--start 2026-09-20` để file ngày AA còn 1.611 dòng thay vì 14.480. Cổng CO FILE
(`pbi.note_shrink`): file mới ít nhãn hơn bản cũ thì lệnh BÁO ĐỎ và thoát mã 1; bản cũ được cất vào
`Business Metrics/_archive/<stamp>/Product Performance Metrics/<năm>/` (gitignore) trước khi ghi.
Hạt tháng: nhãn là MÙNG 1 nên cửa sổ giữa tháng vẫn THAY trọn nhãn của tháng đó (không để dòng trùng).

Cách dùng:
    python scripts/powerbi_api_productperf.py --product <MÃ> --start 2025-06-01 --end 2026-08-15
    python scripts/powerbi_api_productperf.py --product <MÃ> --start 2026-08-01 --end 2026-08-15 --dry-run
    python scripts/powerbi_api_productperf.py --product <MÃ> --start 2025-06-01 --end 2026-08-15 --verify
    python scripts/powerbi_api_productperf.py --selftest   # offline: cây giả + Power BI giả, không chạm dữ liệu thật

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
from registry import market, market_codes  # noqa: E402

REPORT = "product_perf"
# Họ dữ liệu ĐÃ KHAI sẵn trong config/data_scopes.json (scope=product) — dùng đúng tên đó,
# đặt tên mới là sinh một họ không ai khai và cổng phạm vi không canh được.
FAMILY = "Product Performance Metrics"
BUCKET = "Other"        # mọi nước ngoài NHÓM KÉO LẺ — tính bằng lọc LOẠI TRỪ, không cộng tay
TOTAL = "Total"         # mọi nước — lấy từ dòng `_All` của nguồn

# RỔ THỨ HAI, và nó là một SIÊU TẬP của `Other` — CẤM cộng chung với bất cứ dòng nào.
#
# VÌ SAO PHẢI CÓ. Rổ `Other` không phải một khái niệm chung: nó là "phần còn lại CỦA MỘT BỘ MÃ", nên
# mỗi bộ mã có một rổ khác nhau. Kho lát của trang danh mục có HAI bộ: sân UA đi theo 15 mã (view
# `product_perf`), sân Business đi theo 11 mã (view `core`). Hai rổ ấy lệch nhau đúng bốn nước.
#
# VÀ KHÔNG CÓ ĐƯỜNG CỘNG TỪ RỔ NÀY SANG RỔ KIA. Bốn chỉ số ở đây là TỈ LỆ; cộng `Other`(15 mã) với
# bốn nước lẻ để ra `Other`(11 mã) là đúng thứ vừa đo được là hỏng nặng — trên 13 sản phẩm kỳ
# 08/2026, cộng lát ngang thị trường rồi so với chính dòng tổng của nguồn cho `Retention D1` lệch
# tới **+316%** và `Retention D7` tới **+1.310%** (nguồn đếm NGƯỜI DUY NHẤT, phép cộng đếm lại
# người xuất hiện ở nhiều nước). Vì vậy rổ nào cần thì phải để CHÍNH nguồn tính rổ đó.
#
# ĐỌC FILE NÀY THÌ NHỚ: `{15 mã lõi + Other}` là một bộ ĐỦ VÀ KHÔNG GIAO NHAU; `{11 mã của core +
# OtherCore}` là một bộ ĐỦ VÀ KHÔNG GIAO NHAU KHÁC. Trộn hai bộ là đếm hai lần.
BUCKET_CORE = "OtherCore"
CORE_VIEW = "core"      # bộ mã mà rổ `OtherCore` bù vào — xem `MARKET_VIEW` ngay dưới
APP = "App"             # Android + iOS (KHÔNG có Web) — đúng như trang report chốt

# NHÓM KÉO LẺ KHÔNG PHẢI `core`, và đó là một điều khoản (13/09/2026).
#
# Bốn chỉ số Prod Usage (R1 · R7 · DAU/MAU · Session/AU) là TỈ LỆ, nên mỗi ô phải do chính Power BI
# tính ở ĐÚNG độ cắt. CỘNG TAY NGANG THỊ TRƯỜNG KHÔNG PHẢI LÀ MỘT XẤP XỈ — nó là một con số khác
# hẳn: đo trên 13 sản phẩm kỳ 08/2026, cộng lát rồi so với chính dòng tổng của nguồn cho
# `Retention D1` lệch **+2,5%..+316%** và `Retention D7` lệch **+5,7%..+1.310%** (`DAU/MAU` tới
# +30%, `Session/AU` trong 6%). Lý do: bốn chỉ số này đếm NGƯỜI DUY NHẤT, mà một người xuất hiện ở
# hai nước thì nguồn đếm MỘT còn phép cộng đếm HAI — và ở đuôi phân bố sai số ấy nhân lên hàng chục
# lần. Hệ quả cứng: **thị trường nào KHÔNG kéo lẻ thì node của nó trên trang không có số**, và không
# có đường nào suy ra được.
#
# Trang danh mục UA bổ theo 15 thị trường (kho lát `ov_slices.json` kỳ 2026-08), tức rộng hơn `core`
# đúng bốn mã IN·MM·MX·PH — cộng lại 5,71% lượt cài của kỳ, riêng IN 2,63% (lớn hơn TH 2,28%). Vì
# vậy phạm vi kéo đọc view `product_perf` của `config/markets.json`, KHÔNG đọc `core`.
#
# Sân Business thì bổ theo 11 mã của `core`, nên rổ `Other` của nó là một rổ KHÁC — và vì phép cộng
# ở trên bị cấm, rổ ấy cũng phải do chính nguồn tính: đó là dòng `OtherCore`. Hai rổ, hai bộ mã, và
# không bộ nào suy ra được từ bộ kia.
MARKET_VIEW = "product_perf"

# Nguồn viết nhãn nền tảng bằng CHỮ HOA; repo dùng dạng có hoa/thường. Đổi ở ĐÚNG một chỗ.
PLATFORM_LABEL = {"ANDROID": "Android", "IOS": "iOS", "WEB": "Web"}
APP_PLATFORMS = ["ANDROID", "IOS"]

# Tên đo GIỮ NGUYÊN VĂN của Power BI — kể cả đuôi "1" của model. Đổi tên cho đẹp là mất
# đường tra ngược: người sau không biết cột `R1` trong file ứng với đo nào trên BI.
RETENTION = ["R1 Rate1", "R7 Rate1", "R30 Rate1"]
ENGAGEMENT = ["New User1", "DAU1", "WAU1", "MAU1",
              "DAU/WAU1", "DAU/MAU1", "Duration/AU", "Session/AU1"]
FUNNEL = ["Onboarding CR1", "All User1"]
MEASURES = [("r", "measure_retention1", m) for m in RETENTION] \
    + [("u", "measure_user", m) for m in ENGAGEMENT] \
    + [("t", "measure_tq", m) for m in FUNNEL]
COLUMNS = ["Date", "Market", "Platform"] + RETENTION + ENGAGEMENT + FUNNEL

# Tỉ lệ — cột nào nằm đây thì cấm cộng, và cổng tự soi khoảng hợp lệ 0..1.
RATE_COLS = ["R1 Rate1", "R7 Rate1", "R30 Rate1", "DAU/WAU1", "DAU/MAU1", "Onboarding CR1"]

VERSION_ALL = ("v", "dim_version", "version", "All")


def month_starts(start: date, end: date):
    cur = date(start.year, start.month, 1)
    while cur <= end:
        last = date(cur.year + (cur.month == 12), cur.month % 12 + 1, 1) - timedelta(days=1)
        yield max(cur, start), min(last, end), cur
        cur = last + timedelta(days=1)


def month_end_of(day: date) -> date:
    return date(day.year + (day.month == 12), day.month % 12 + 1, 1) - timedelta(days=1)


def archive(path: Path, stamp: str, code: str) -> None:
    """Cất BẢN SAO file cũ trước khi ghi đè (process-incidents #15: bản trước chẳng cất gì).

    Chỗ cất là `Business Metrics/_archive/<stamp>/Product Performance Metrics/<năm>/` — thư mục
    gitignore sẵn của họ Business Metrics, cùng chỗ cơ cấu gói đang cất. KHÔNG cất cạnh file sống:
    bộ quét `**/*.csv` của họ này sẽ đọc luôn bản cất và đếm đôi.
    """
    dest = raw_dir("Business Metrics", code=code) / "_archive" / stamp / FAMILY / path.parent.name
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copy2(path, dest / path.name)


def _merge_windows(files: dict, root: Path, summary: dict, sort_key, lo: str, hi: str,
                   col: str) -> dict:
    """GỘP từng file năm với dòng của cửa sổ: dòng cũ ngoài `[lo, hi]` giữ nguyên, trong khoảng thì
    thay. Chỉ ĐỌC đĩa — nên chạy được cả ở --dry-run và in đúng thứ sẽ được ghi, kể cả cổng co file."""
    merged_files = {}
    for target, block in sorted(files.items()):
        merged, old_days = pbi.merge_keep_outside(target, block, sort_key, lo, hi, col=col)
        pbi.note_shrink(summary, root, target, merged, old_days, col=col)
        summary["kept"][str(target.relative_to(root))] = len(merged) - len(block)
        merged_files[target] = merged
    return merged_files


def _write_merged(merged_files: dict, columns: list[str], code: str) -> None:
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    for target, block in sorted(merged_files.items()):
        if target.exists():
            archive(target, stamp, code)
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=columns)
            writer.writeheader()
            for row in block:
                writer.writerow({c: ("" if row.get(c) is None else row.get(c)) for c in columns})


def core_countries() -> dict:
    """{tên nước trên Power BI: mã thị trường} cho NHÓM KÉO LẺ — xem `MARKET_VIEW`.

    Mã nào thiếu tên trên Power BI thì DỪNG SẠCH kèm tên nó. Bỏ im lặng là thị trường đó rơi
    vào rổ `Other` mà không ai biết: file vẫn đủ dòng, tổng vẫn khớp `Total`, và node của nó
    trên trang chỉ đơn giản là không có — đúng loại lỗi không ai thấy bằng mắt.
    """
    out, missing = {}, []
    for code in market_codes(MARKET_VIEW, include_inactive=True):
        rec = market(code)
        name = rec.get("powerbi_name") or rec.get("name_en")
        if name:
            out[name] = code
        else:
            missing.append(code)
    if missing:
        raise SystemExit(
            f"[thị trường] view `{MARKET_VIEW}` khai {missing} mà config/markets.json không có "
            f"`powerbi_name` lẫn `name_en` cho chúng — kéo tiếp là đẩy chúng vào rổ `Other` "
            f"trong im lặng")
    return out


def _row_month(month: str, mkt: str, plat: str, rec: dict) -> dict:
    """Một dòng hạt THÁNG. `Month` là mùng 1 của tháng — nhãn của KỲ, không phải một ngày đo."""
    row = {"Month": month, "Market": mkt, "Platform": plat}
    for entity, names in (("measure_retention1", RETENTION), ("measure_user", ENGAGEMENT),
                          ("measure_tq", FUNNEL)):
        for name in names:
            value = rec.get(f"{entity}.{name}")
            row[name] = None if value in (None, "") else float(value)
    return row


def _row(day: str, mkt: str, plat: str, rec: dict) -> dict:
    row = {"Date": day, "Market": mkt, "Platform": plat}
    for entity, names in (("measure_retention1", RETENTION), ("measure_user", ENGAGEMENT),
                          ("measure_tq", FUNNEL)):
        for name in names:
            value = rec.get(f"{entity}.{name}")
            row[name] = None if value in (None, "") else float(value)
    return row


def pull(code: str, start: date, end: date, *, dry_run: bool = False) -> dict:
    name = pbi.powerbi_name_of(code)
    core = core_countries()
    exclude = list(core) + ["_All"]
    # Bộ mã của rổ THỨ HAI — xem `BUCKET_CORE`. Tên nước lấy qua cùng một đường với nhóm kéo lẻ nên
    # hai rổ không thể khai lệch nhau một chuỗi.
    core_names = [n for n, m in core.items() if m in market_codes(CORE_VIEW)]
    exclude_core = core_names + ["_All"]
    prefix = file_prefix(code)
    root = raw_dir(FAMILY, code=code)
    months = list(month_starts(start, end))

    rows: list[dict] = []
    print(f"[{code}] {name} — retention/engagement {start} .. {end}  ({len(months)} tháng)")
    for chunk_start, chunk_end, month_first in months:
        began = time.time()
        lo, hi = chunk_start.isoformat(), chunk_end.isoformat()

        def q(dims, filters=None, not_filters=None):
            return pbi.run_query(pbi.build_semantic_query(
                dims, MEASURES, lo, hi, project=name,
                filters=[VERSION_ALL] + list(filters or []),
                not_filters=not_filters, report=REPORT))

        date_dim = ("d", "dim_date", "Date")
        country_dim = ("c", "dim_country", "country_name")
        plat_dim = ("p", "dim_platform", "platform")
        app_only = ("p", "dim_platform", "platform", APP_PLATFORMS)
        all_country = ("c", "dim_country", "country_name", "_All")
        not_core = [("c", "dim_country", "country_name", exclude)]
        not_core_view = [("c", "dim_country", "country_name", exclude_core)]

        # (1) thị trường lõi × từng nền tảng
        for rec in q([date_dim, country_dim, plat_dim]):
            mkt = core.get(rec.get("dim_country.country_name"))
            plat = PLATFORM_LABEL.get(rec.get("dim_platform.platform"))
            if mkt and plat and rec.get("dim_date.Date"):
                rows.append(_row(rec["dim_date.Date"], mkt, plat, rec))
        # (2) thị trường lõi × App
        for rec in q([date_dim, country_dim], filters=[app_only]):
            mkt = core.get(rec.get("dim_country.country_name"))
            if mkt and rec.get("dim_date.Date"):
                rows.append(_row(rec["dim_date.Date"], mkt, APP, rec))
        # (3) rổ Other × từng nền tảng
        for rec in q([date_dim, plat_dim], not_filters=not_core):
            plat = PLATFORM_LABEL.get(rec.get("dim_platform.platform"))
            if plat and rec.get("dim_date.Date"):
                rows.append(_row(rec["dim_date.Date"], BUCKET, plat, rec))
        # (4) rổ Other × App
        for rec in q([date_dim], filters=[app_only], not_filters=not_core):
            if rec.get("dim_date.Date"):
                rows.append(_row(rec["dim_date.Date"], BUCKET, APP, rec))
        # (4b) rổ OtherCore × từng nền tảng — SIÊU TẬP của (3), xem `BUCKET_CORE`
        for rec in q([date_dim, plat_dim], not_filters=not_core_view):
            plat = PLATFORM_LABEL.get(rec.get("dim_platform.platform"))
            if plat and rec.get("dim_date.Date"):
                rows.append(_row(rec["dim_date.Date"], BUCKET_CORE, plat, rec))
        # (4c) rổ OtherCore × App
        for rec in q([date_dim], filters=[app_only], not_filters=not_core_view):
            if rec.get("dim_date.Date"):
                rows.append(_row(rec["dim_date.Date"], BUCKET_CORE, APP, rec))
        # (5) Total × từng nền tảng
        for rec in q([date_dim, plat_dim], filters=[all_country]):
            plat = PLATFORM_LABEL.get(rec.get("dim_platform.platform"))
            if plat and rec.get("dim_date.Date"):
                rows.append(_row(rec["dim_date.Date"], TOTAL, plat, rec))
        # (6) Total × App
        for rec in q([date_dim], filters=[all_country, app_only]):
            if rec.get("dim_date.Date"):
                rows.append(_row(rec["dim_date.Date"], TOTAL, APP, rec))

        print(f"   {month_first:%Y-%m}: {len(rows):>7} dòng luỹ kế  ({time.time() - began:.1f}s)")

    # CỔNG TÊN NƯỚC: mã nào khai trong view mà KHÔNG kéo về lấy một dòng nào trong cả khoảng thì
    # gần như chắc chắn `powerbi_name` sai — và cái sai đó im lặng tuyệt đối, vì nguồn chỉ đơn giản
    # không khớp chuỗi nào rồi thả cả thị trường ấy vào rổ `Other`. File vẫn đủ dòng, `Total` vẫn
    # khớp, chỉ thiếu đúng một node trên trang. Chặn ở đây, kèm tên mã.
    # NHẮC chứ không CHẶN, vì một sản phẩm nhỏ có thể thật sự không có một người dùng nào ở một
    # thị trường: chặn ở đây là chặn nhầm. Mã nào vắng ở MỌI sản phẩm mới là tên sai — vòng chạy
    # cả danh mục đọc dòng nhắc này rồi kết luận.
    pulled = {r["Market"] for r in rows}
    silent = [m for m in core.values() if m not in pulled]
    if silent:
        print(f"   [nhắc] không có dòng nào cho {silent} — thị trường thật sự trống, hoặc "
              f"`powerbi_name` sai (mã sai thì thị trường đó rơi vào rổ `Other` trong im lặng)")

    # Cổng khoảng hợp lệ: tỉ lệ ngoài 0..1 là đo hỏng, không phải "thị trường tốt bất thường".
    out_of_range = defaultdict(int)
    for row in rows:
        for col in RATE_COLS:
            v = row.get(col)
            if v is not None and (v < 0 or v > 1):
                out_of_range[col] += 1

    files: dict[Path, list[dict]] = defaultdict(list)
    for row in rows:
        year = int(row["Date"][:4])
        files[root / str(year) / f"{prefix}productPerf_daily_{year}.csv"].append(row)

    summary = {"code": code, "months": len(months), "rows": len(rows), "files": len(files),
               "out_of_range": dict(out_of_range),
               "days": len({r["Date"] for r in rows}),
               "markets": sorted({r["Market"] for r in rows}),
               "platforms": sorted({r["Platform"] for r in rows}),
               "shrunk": [], "kept": {}}

    # GỘP theo cửa sổ (process-incidents #15): dòng cũ có `Date` ngoài `--start..--end` giữ nguyên.
    # Tính TRƯỚC nhánh --dry-run để dry-run in đúng thứ sẽ được ghi, kể cả cảnh báo co file.
    order = {m: i for i, m in enumerate(list(core.values()) + [BUCKET, BUCKET_CORE, TOTAL])}
    plat_order = {p: i for i, p in enumerate(["Android", "iOS", "Web", APP])}
    sort_key = lambda r: (r["Date"], order.get(r["Market"], 99),  # noqa: E731
                          plat_order.get(r["Platform"], 99))
    merged_files = _merge_windows(files, root, summary, sort_key,
                                  start.isoformat(), end.isoformat(), col="Date")
    if dry_run:
        print(f"   [DRY-RUN] sẽ ghi {len(files)} file: {len(rows)} dòng trong cửa sổ "
              f"+ {sum(summary['kept'].values())} dòng giữ nguyên ngoài cửa sổ")
        return summary

    _write_merged(merged_files, COLUMNS, code)

    # Sản phẩm KHÔNG CÓ trên report này (mã mới chưa nối) kéo về 0 dòng, nên vòng ghi file ở trên
    # không tạo thư mục nào — rồi sổ độ phủ ném `FileNotFoundError` và cả mẻ `--keep-going` mất
    # một sản phẩm vì một lý do KHÔNG PHẢI lỗi. Sổ vẫn phải ghi: "kéo rồi, không có dòng nào" là
    # một sự thật cần lưu, khác hẳn "chưa bao giờ kéo".
    root.mkdir(parents=True, exist_ok=True)
    coverage_path = root / "_pull_coverage.json"
    coverage = {}
    if coverage_path.exists():
        try:
            coverage = json.loads(coverage_path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            coverage = {}
    today = date.today()
    for chunk_start, chunk_end, month_first in months:
        m_end = month_end_of(month_first)
        coverage[month_first.strftime("%Y-%m")] = {
            "pulled_at": today.isoformat(), "month_end": m_end.isoformat(),
            "covered_to": chunk_end.isoformat(),
            "complete": chunk_end >= m_end and m_end < today,
            "source": "powerbi_api_productperf.py (endpoint product_perf, hạt NGÀY)"}
    coverage.setdefault(
        "_readme",
        "Sổ độ phủ retention/engagement. Mọi ô là tỉ lệ do Power BI tính ở ĐÚNG độ cắt ghi "
        "trong dòng — KHÔNG cộng các dòng lại. `Platform=App` = Android + iOS, không có Web.")
    coverage_path.write_text(json.dumps(coverage, ensure_ascii=False, indent=2), encoding="utf-8")
    return summary


def verify(code: str, start: date, end: date) -> dict:
    """Đọc lại số trên đĩa rồi hỏi Power BI đúng câu đó — so TỪNG NGÀY, không so tổng.

    So tổng là chỗ trốn được: một ngày sai dấu và một ngày sai ngược lại vẫn ra tổng đúng.
    """
    name = pbi.powerbi_name_of(code)
    prefix = file_prefix(code)
    root = raw_dir(FAMILY, code=code)
    on_disk: dict[str, dict] = {}
    for year in range(start.year, end.year + 1):
        path = root / str(year) / f"{prefix}productPerf_daily_{year}.csv"
        if not path.exists():
            continue
        with path.open(encoding="utf-8-sig") as fh:
            for row in csv.DictReader(fh):
                if row.get("Market") == TOTAL and row.get("Platform") == APP:
                    on_disk[row["Date"]] = row

    bad, checked = [], 0
    for chunk_start, chunk_end, _ in month_starts(start, end):
        live = pbi.run_query(pbi.build_semantic_query(
            [("d", "dim_date", "Date")], MEASURES, chunk_start.isoformat(), chunk_end.isoformat(),
            project=name,
            filters=[VERSION_ALL, ("c", "dim_country", "country_name", "_All"),
                     ("p", "dim_platform", "platform", APP_PLATFORMS)], report=REPORT))
        for rec in live:
            day = rec.get("dim_date.Date")
            if not day:
                continue
            checked += 1
            disk = on_disk.get(day)
            if disk is None:
                bad.append((day, "thiếu dòng trên đĩa", "", ""))
                continue
            for entity, names in (("measure_retention1", RETENTION), ("measure_user", ENGAGEMENT),
                                  ("measure_tq", FUNNEL)):
                for col in names:
                    want = rec.get(f"{entity}.{col}")
                    want = None if want in (None, "") else float(want)
                    got = disk.get(col)
                    got = None if not (got or "").strip() else float(got)
                    if want is None and got is None:
                        continue
                    if want is None or got is None or abs(want - got) > max(1e-9, abs(want) * 1e-9):
                        bad.append((day, col, want, got))
    return {"code": code, "checked": checked, "bad": bad, "days_on_disk": len(on_disk)}


def pull_monthly(code: str, start: date, end: date, *, dry_run: bool = False) -> dict:
    """Kéo CÙNG bộ chỉ số ấy ở hạt THÁNG — và đây là hạt DUY NHẤT đọc được cho một kỳ báo cáo.

    VÌ SAO PHẢI CÓ HẠT NÀY, đo được chứ không phải phòng xa. Bốn chỉ số Prod Usage là TỈ LỆ, và
    **mẫu số thật của chúng KHÔNG có trong file ngày**. Suy ngược phân số từ chính tỉ lệ cho thấy
    mẫu số của `R7 Rate1` ở một ô nhỏ là **2** trong khi `New User1` của ô ấy là **162** — nguồn
    đếm đoàn hệ theo một định nghĩa riêng mà nó không phơi ra cột nào. Hệ quả: KHÔNG có cách nào
    gộp các dòng ngày lại thành con số của một tháng, và cũng không có cách nào cộng Android với
    iOS. Đo trên một ô thật kỳ 08/2026: cộng hai nền tảng theo `New User1` cho `R7` ra 21,46%
    trong khi dòng `App` của chính nguồn ngày đó là 12,03% — lệch **+78%**, ở một ngày mà cả ba
    dòng đều đầy đủ và `New User1` cộng khớp TỪNG NGƯỜI (470 + 162 = 632).

    ⇒ Vì vậy mọi độ cắt mà trang cần đọc phải được CHÍNH nguồn tính sẵn ở hạt tháng: từng thị
    trường lẻ × {Android · iOS · App}, hai rổ `Other`, và dòng `Total`. Trang chỉ tra bảng, không
    cộng gì. Kỳ nào không trùng một tháng dương lịch thì chiều Prod Usage KHOÁ kèm lý do — thà
    khoá còn hơn in một con số không đối chiếu được với đâu.

    File ngày VẪN GIỮ: nó là nguồn cho đường xu hướng và cho mọi phép soi theo ngày; nó chỉ không
    dùng được để dựng con số của một kỳ.
    """
    name = pbi.powerbi_name_of(code)
    core = core_countries()
    exclude = list(core) + ["_All"]
    core_names = [n for n, m in core.items() if m in market_codes(CORE_VIEW)]
    exclude_core = core_names + ["_All"]
    prefix = file_prefix(code)
    root = raw_dir(FAMILY, code=code)
    months = list(month_starts(start, end))

    rows: list[dict] = []
    print(f"[{code}] {name} — retention/engagement hạt THÁNG {start} .. {end}  "
          f"({len(months)} tháng)")
    for chunk_start, chunk_end, month_first in months:
        began = time.time()
        lo, hi = chunk_start.isoformat(), chunk_end.isoformat()
        tag = month_first.isoformat()

        def q(dims, filters=None, not_filters=None):
            return pbi.run_query(pbi.build_semantic_query(
                dims, MEASURES, lo, hi, project=name,
                filters=[VERSION_ALL] + list(filters or []),
                not_filters=not_filters, report=REPORT))

        country_dim = ("c", "dim_country", "country_name")
        plat_dim = ("p", "dim_platform", "platform")
        app_only = ("p", "dim_platform", "platform", APP_PLATFORMS)
        all_country = ("c", "dim_country", "country_name", "_All")
        not_core = [("c", "dim_country", "country_name", exclude)]
        not_core_view = [("c", "dim_country", "country_name", exclude_core)]

        for rec in q([country_dim, plat_dim]):
            mkt = core.get(rec.get("dim_country.country_name"))
            plat = PLATFORM_LABEL.get(rec.get("dim_platform.platform"))
            if mkt and plat:
                rows.append(_row_month(tag, mkt, plat, rec))
        for rec in q([country_dim], filters=[app_only]):
            mkt = core.get(rec.get("dim_country.country_name"))
            if mkt:
                rows.append(_row_month(tag, mkt, APP, rec))
        for bucket, nf in ((BUCKET, not_core), (BUCKET_CORE, not_core_view)):
            for rec in q([plat_dim], not_filters=nf):
                plat = PLATFORM_LABEL.get(rec.get("dim_platform.platform"))
                if plat:
                    rows.append(_row_month(tag, bucket, plat, rec))
            for rec in q([], filters=[app_only], not_filters=nf):
                rows.append(_row_month(tag, bucket, APP, rec))
        for rec in q([plat_dim], filters=[all_country]):
            plat = PLATFORM_LABEL.get(rec.get("dim_platform.platform"))
            if plat:
                rows.append(_row_month(tag, TOTAL, plat, rec))
        for rec in q([], filters=[all_country, app_only]):
            rows.append(_row_month(tag, TOTAL, APP, rec))

        print(f"   {month_first:%Y-%m}: {len(rows):>6} dòng luỹ kế  ({time.time() - began:.1f}s)")

    out_of_range = defaultdict(int)
    for row in rows:
        for col in RATE_COLS:
            v = row.get(col)
            if v is not None and (v < 0 or v > 1):
                out_of_range[col] += 1

    files: dict[Path, list[dict]] = defaultdict(list)
    for row in rows:
        year = int(row["Month"][:4])
        files[root / str(year) / f"{prefix}productPerf_monthly_{year}.csv"].append(row)

    summary = {"code": code, "months": len(months), "rows": len(rows), "files": len(files),
               "out_of_range": dict(out_of_range),
               "days": len({r["Month"] for r in rows}),
               "markets": sorted({r["Market"] for r in rows}),
               "platforms": sorted({r["Platform"] for r in rows}),
               "shrunk": [], "kept": {}}

    # GỘP theo cửa sổ (process-incidents #15) — nhãn `Month` là MÙNG 1 của tháng nên khoảng thay
    # bắt đầu từ mùng 1 của THÁNG ĐẦU cửa sổ: cửa sổ giữa tháng vẫn THAY trọn nhãn tháng đó, không
    # để lại một dòng cũ trùng nhãn. Tháng nằm ngoài cửa sổ giữ nguyên.
    order = {m: i for i, m in enumerate(list(core.values()) + [BUCKET, BUCKET_CORE, TOTAL])}
    plat_order = {p: i for i, p in enumerate(["Android", "iOS", "Web", APP])}
    cols = ["Month", "Market", "Platform"] + RETENTION + ENGAGEMENT + FUNNEL
    sort_key = lambda r: (r["Month"], order.get(r["Market"], 99),  # noqa: E731
                          plat_order.get(r["Platform"], 99))
    merged_files = _merge_windows(files, root, summary, sort_key,
                                  date(start.year, start.month, 1).isoformat(), end.isoformat(),
                                  col="Month")
    if dry_run:
        print(f"   [DRY-RUN] sẽ ghi {len(files)} file: {len(rows)} dòng trong cửa sổ "
              f"+ {sum(summary['kept'].values())} dòng giữ nguyên ngoài cửa sổ")
        return summary

    _write_merged(merged_files, cols, code)
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--product", help="mã sản phẩm (hoặc biến môi trường PROJECT_CODE)")
    parser.add_argument("--start", help="ngày đầu (YYYY-MM-DD) — bắt buộc trừ khi --selftest")
    parser.add_argument("--end", help="ngày cuối, TÍNH CẢ ngày này (YYYY-MM-DD) — bắt buộc trừ khi --selftest")
    parser.add_argument("--dry-run", action="store_true", help="chỉ đếm, không ghi file")
    parser.add_argument("--monthly", action="store_true",
                        help="kéo hạt THÁNG (do nguồn tự tính) thay vì hạt ngày — hạt DUY NHẤT "
                             "đọc được cho một kỳ báo cáo, xem docstring của `pull_monthly`")
    parser.add_argument("--verify", action="store_true",
                        help="không kéo — đọc lại số trên đĩa và so từng ngày với Power BI")
    parser.add_argument("--selftest", action="store_true",
                        help="chạy offline trên cây giả + Power BI giả (cả hạt ngày lẫn tháng): chứng "
                             "minh kéo cửa sổ hẹp không làm mất dòng ngoài cửa sổ; không mạng, không "
                             "chạm dữ liệu thật")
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
        res = verify(code, start, end)
        print(f"[{code}] đối chiếu {res['checked']} ngày (Total × App) — "
              f"{res['days_on_disk']} ngày trên đĩa")
        if res["bad"]:
            print(f"   [ĐỎ] {len(res['bad'])} ô lệch:")
            for day, col, want, got in res["bad"][:8]:
                print(f"        {day} · {col}: Power BI {want} vs đĩa {got}")
            return 1
        print("   KHỚP")
        return 0

    summary = (pull_monthly if args.monthly else pull)(code, start, end, dry_run=args.dry_run)
    unit = "tháng" if args.monthly else "ngày"
    print(f"   {summary['days']} {unit} · thị trường {', '.join(summary['markets'])}")
    print(f"   nền tảng {', '.join(summary['platforms'])}")
    if summary["out_of_range"]:
        print("   [!] tỉ lệ nằm ngoài 0..100% (đo hỏng của nguồn, đừng dùng để phân tích):")
        for col, n in sorted(summary["out_of_range"].items()):
            print(f"        {col}: {n} ô")
    if summary["shrunk"]:
        when = "sẽ CO LẠI" if args.dry_run else "CO LẠI sau khi ghi"
        tail = "" if args.dry_run else f", bản lùi nằm trong Business Metrics/_archive/<stamp>/{FAMILY}/"
        print(f"   [ĐỎ] {len(summary['shrunk'])} file {when} — số {unit} ít hơn bản cũ{tail}:")
        for name, before, after in summary["shrunk"][:6]:
            print(f"        {name}: {before} → {after} {unit}")
    if not args.dry_run:
        kept = sum(summary["kept"].values())
        print(f"   Đã ghi {summary['files']} file: {summary['rows']} dòng mới trong cửa sổ "
              f"+ {kept} dòng giữ nguyên ngoài cửa sổ")
    return 1 if summary["shrunk"] else 0


# --------------------------------------------------------------------------- selftest
def _selftest() -> int:
    """Offline: cây giả trong thư mục tạm + Power BI giả, cả hạt NGÀY lẫn hạt THÁNG. Chứng minh cửa
    sổ hẹp KHÔNG làm mất dòng ngoài cửa sổ (đúng lỗi process-incidents #15) và cổng co file kêu đúng.

    Không mạng, không đọc config sản phẩm, không chạm một byte dữ liệu thật: mọi tên chạm ra ngoài
    (`raw_dir`, `file_prefix`, `market_codes`, `core_countries`, và lớp gọi `pbi.*`) bị thay bằng bản
    giả trong phạm vi hàm này rồi khôi phục.
    """
    import contextlib
    import hashlib
    import io
    import tempfile

    state = {"val": 0.1, "max_days": None, "drop": None}
    fake_prefix = "ZZ_"      # mã sản phẩm GIẢ — tên file dựng từ biến này, không gõ cứng `{mã}_…`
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
        if state["drop"] and body["lo"].startswith(state["drop"]):
            return []                                    # Power BI không trả gì cho tháng này
        ents = {d[1] for d in body["dims"]}
        days = window_days(body["lo"], body["hi"]) if "dim_date" in ents else [None]
        countries = ("Japan", "Vietnam") if "dim_country" in ents else (None,)
        plats = ("ANDROID", "IOS") if "dim_platform" in ents else (None,)
        out = []
        for day in days:
            for country in countries:
                for plat in plats:
                    rec = {}
                    if day:
                        rec["dim_date.Date"] = day
                    if country:
                        rec["dim_country.country_name"] = country
                    if plat:
                        rec["dim_platform.platform"] = plat
                    for entity, names in (("measure_retention1", RETENTION),
                                          ("measure_user", ENGAGEMENT), ("measure_tq", FUNNEL)):
                        rec.update({f"{entity}.{n}": state["val"] for n in names})
                    out.append(rec)
        return out

    def read_rows(path: Path) -> list[dict]:
        with path.open(encoding="utf-8-sig", newline="") as fh:
            return list(csv.DictReader(fh))

    def months_of(rows: list[dict], col: str) -> dict:
        out: dict[str, int] = defaultdict(int)
        for r in rows:
            out[r[col][:7]] += 1
        return dict(sorted(out.items()))

    saved = {n: globals()[n] for n in ("raw_dir", "file_prefix", "market_codes", "core_countries")}
    saved_pbi = {n: getattr(pbi, n) for n in ("powerbi_name_of", "build_semantic_query", "run_query")}
    try:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            globals().update(
                raw_dir=lambda family="", *parts, code=None, ensure=False: base.joinpath(family, *parts),
                file_prefix=lambda code=None: fake_prefix,
                market_codes=lambda *a, **k: ["JP", "VN"],
                core_countries=lambda: {"Japan": "JP", "Vietnam": "VN"})
            pbi.powerbi_name_of = lambda code: "ZZ"
            pbi.build_semantic_query = fake_query
            pbi.run_query = fake_run

            def run(fn, start: str, end: str, **kw) -> tuple[dict, str]:
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    summary = fn("ZZ", date.fromisoformat(start), date.fromisoformat(end), **kw)
                return summary, buf.getvalue()

            print("selftest powerbi_api_productperf — cây giả, Power BI giả")
            for tag, fn, col, name in (("ngày", pull, "Date", f"{fake_prefix}productPerf_daily_2026.csv"),
                                       ("tháng", pull_monthly, "Month", f"{fake_prefix}productPerf_monthly_2026.csv")):
                target = base / FAMILY / "2026" / name
                state.update(val=0.1, max_days=None, drop=None)

                # 1) nền: nửa đầu năm (01–06)
                run(fn, "2026-01-01", "2026-06-30")
                rows = read_rows(target)
                snapshot = {m: [tuple(r.values()) for r in rows if r[col][:7] == m] for m in months_of(rows, col)}
                check(len(snapshot) == 6, f"{tag}: nền có đủ 6 tháng 01–06")

                # 2) cửa sổ MỘT tháng — các tháng khác không được mất
                state["val"] = 0.2
                summary, _ = run(fn, "2026-07-01", "2026-07-31")
                rows = read_rows(target)
                check(len(months_of(rows, col)) == 7, f"{tag}: cửa sổ 07/2026 → file đủ 7 tháng (tháng ngoài cửa sổ KHÔNG mất)")
                check(all([tuple(r.values()) for r in rows if r[col][:7] == m] == snapshot[m] for m in snapshot),
                      f"{tag}: dòng 01–06 giữ nguyên từng ô so với trước khi kéo")
                check(all(float(r["R1 Rate1"]) == 0.2 for r in rows if r[col][:7] == "2026-07"),
                      f"{tag}: dòng tháng 07 là dòng MỚI")
                check(summary["shrunk"] == [], f"{tag}: cổng co file im lặng khi file không co")

                # 3) cửa sổ lệch giữa tháng 03
                state["val"] = 0.3
                before_counts = months_of(rows, col)
                run(fn, "2026-03-15", "2026-03-31")
                rows = read_rows(target)
                check(months_of(rows, col) == before_counts, f"{tag}: cửa sổ giữa tháng 03 → số dòng từng tháng không đổi")
                if col == "Date":
                    march = {r["Date"]: float(r["R1 Rate1"]) for r in rows if r["Date"][:7] == "2026-03"}
                    check(len(march) == 31 and all(v == (0.3 if d >= "2026-03-15" else 0.1) for d, v in march.items()),
                          "ngày: tháng 03 vẫn đủ 31 ngày, chỉ 17 ngày 15–31/03 được thay")
                else:
                    march = [float(r["R1 Rate1"]) for r in rows if r["Month"] == "2026-03-01"]
                    check(len(march) == 15 and set(march) == {0.3},
                          "tháng: nhãn 2026-03-01 được THAY trọn (15 dòng mới, không còn dòng cũ trùng nhãn)")

                # 4) dry-run: không ghi một byte, nhưng in số dòng giữ lại
                digest = hashlib.sha256(target.read_bytes()).hexdigest()
                state["val"] = 0.4
                summary, text = run(fn, "2026-07-01", "2026-07-31", dry_run=True)
                check(hashlib.sha256(target.read_bytes()).hexdigest() == digest, f"{tag}: dry-run không đổi một byte")
                check("giữ nguyên ngoài cửa sổ" in text and sum(summary["kept"].values()) > 0,
                      f"{tag}: dry-run báo số dòng giữ nguyên ngoài cửa sổ")

                # 5) cổng co file: Power BI trả ÍT nhãn hơn bản cũ trong cùng cửa sổ → phải đỏ
                state.update(val=0.6, max_days=5, drop="2026-07" if col == "Month" else None)
                summary, _ = run(fn, "2026-01-01", "2026-07-31")
                state.update(max_days=None, drop=None)
                check(len(summary["shrunk"]) == 1 and summary["shrunk"][0][1] > summary["shrunk"][0][2],
                      f"{tag}: cổng co file — Power BI trả ít nhãn hơn bản cũ → file đánh dấu CO LẠI")
                archived = list((base / "Business Metrics" / "_archive").glob(f"*/{FAMILY}/2026/{name}"))
                check(len(archived) >= 1, f"{tag}: bản cũ được cất vào Business Metrics/_archive/ trước khi ghi")
    finally:
        globals().update(saved)
        for n, fn in saved_pbi.items():
            setattr(pbi, n, fn)
    print(f"   {'TẤT CẢ ĐẠT' if not fails else f'{len(fails)} ca RỚT'}")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
