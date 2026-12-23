#!/usr/bin/env python3
"""Promote a staged Play Console UI-export run into Raw Data CSVs.

The exporter (`play_console_export.py`) writes English-locale CSVs into a
staging dir. The analysis pipeline (`filter_data.py aso_android`,
`parse_vn_number.py`) expects the Vietnamese-locale schema that the legacy
manual exports use (VN headers, `.`=thousands / `,`=decimal, `"D thg M, YYYY"`
dates). This script converts a staged run into that schema and writes
gap-period files into `Raw Data/UA/ASO/Play Console/`.

It NEVER overwrites the existing `_2025_Q1-2026.csv` files (Raw Data is
immutable); it writes NEW files carrying a distinct period token.

What it can build from a standard run (country_total + country_by_source x3 +
keyword_{market}):
  Store/      Store_Total_{Daily,Total}            (all-countries trend + country breakdown)
  Crosstab/   Crosstab_{Search,Explore,Ads}_Total  (country x traffic source — the unique 2D data)
  TrafficType/{Search,Explore,Ads}_{Daily,Total}   (per-source daily + source breakdown)
  Keyword/    KW_{market}_{Daily,Total}            (per-market keyword)

NOT produced by a standard run (need exporter extension): per-market Store
Daily, UTM. These are reported as gaps, never faked.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = raw_dir("UA", "ASO", "Play Console", code=PROJECT)

MONTHS = {
    "Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6,
    "Jul": 7, "Aug": 8, "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12,
}

# EN -> VN country names (core markets + common ones). Unmapped names are kept
# as-is and counted, so nothing is silently dropped.
COUNTRY_VN = {
    "All countries / regions": "Tất cả quốc gia / khu vực",
    "Japan": "Nhật Bản",
    "Vietnam": "Việt Nam",
    "Taiwan": "Đài Loan",
    "Indonesia": "Indonesia",
    "United States": "Hoa Kỳ",
    "South Korea": "Hàn Quốc",
    "Thailand": "Thái Lan",
    "Hong Kong": "Hồng Kông",
    "Germany": "Đức",
    "France": "Pháp",
    "China": "Trung Quốc",
    "Canada": "Canada",
    "Australia": "Úc",
    "Netherlands": "Hà Lan",
    "United Kingdom": "Vương quốc Anh",
    "Malaysia": "Malaysia",
    "Singapore": "Singapore",
    "Philippines": "Philippines",
    "India": "Ấn Độ",
}

# staged source folder -> (TrafficType file token, VN source label)
SOURCES = {
    "country_by_source_store_search": ("Search", "Tìm kiếm trên Google Play"),
    "country_by_source_store_browse": ("Explore", "Khám phá trên Google Play"),
    "country_by_source_deeplink": ("Ads", "Quảng cáo và giới thiệu"),
}
SOURCE_ORDER = ["country_by_source_deeplink", "country_by_source_store_browse", "country_by_source_store_search"]

MARKET_VN = {"JP": "Nhật Bản", "VN": "Việt Nam", "TW": "Đài Loan", "ID": "Indonesia", "US": "Hoa Kỳ"}

# ---- exact VN headers (mirrors the legacy manual-export files) ----
H_STORE_DAILY = (
    "Date,"
    "Số lượng khách truy cập trang thông tin trên Cửa hàng Play: {sel},"
    "Số lượt thu nạp tại trang thông tin trên Cửa hàng Play: {sel},"
    "Tỷ lệ chuyển đổi khi người dùng truy cập trang thông tin trên cửa hàng Play: {sel},"
    "Tỷ lệ chuyển đổi khi người dùng truy cập trang thông tin trên cửa hàng Play: Tỷ lệ trung bình của các ứng dụng ngang hàng ({peer}),"
    "Tỷ lệ chuyển đổi khi người dùng truy cập trang thông tin trên cửa hàng Play: Phân vị thứ 25 ({peer}),"
    "Tỷ lệ chuyển đổi khi người dùng truy cập trang thông tin trên cửa hàng Play: Phân vị thứ 75 ({peer}),"
    "Ghi chú"
)
H_KW_DAILY = (
    "Date,"
    "Số lượng khách truy cập trang thông tin trên Cửa hàng Play: Tất cả các cụm từ tìm kiếm,"
    "Số lượt thu nạp tại trang thông tin trên Cửa hàng Play: Tất cả các cụm từ tìm kiếm,"
    "Tỷ lệ chuyển đổi khi người dùng truy cập trang thông tin trên cửa hàng Play: Tất cả các cụm từ tìm kiếm,"
    "Ghi chú"
)
H_UTM_DAILY = H_KW_DAILY.replace("Tất cả các cụm từ tìm kiếm", "Tất cả các nguồn UTM")
_TOTAL_TAIL = (
    "Số lượng khách truy cập trang thông tin trên Cửa hàng Play,"
    "Số lượng khách truy cập trang thông tin trên Cửa hàng Play so với kỳ trước,"
    "Số lượt thu nạp tại trang thông tin trên Cửa hàng Play,"
    "Số lượt thu nạp tại trang thông tin trên Cửa hàng Play so với kỳ trước,"
    "Tỷ lệ chuyển đổi khi người dùng truy cập trang thông tin trên cửa hàng Play,"
    "Tỷ lệ chuyển đổi khi người dùng truy cập trang thông tin trên cửa hàng Play so với kỳ trước"
)
_PEER_TAIL = (
    ",Tỷ lệ chuyển đổi trong 28 ngày của các ứng dụng ngang hàng: Sách và tài liệu tham khảo (Bách phân vị thứ 25),"
    "Tỷ lệ chuyển đổi trong 28 ngày của các ứng dụng ngang hàng: Sách và tài liệu tham khảo (Bách phân vị thứ 50),"
    "Tỷ lệ chuyển đổi trong 28 ngày của các ứng dụng ngang hàng: Sách và tài liệu tham khảo (Bách phân vị thứ 75)"
)
H_COUNTRY_TOTAL = "Quốc gia/khu vực," + _TOTAL_TAIL + _PEER_TAIL
H_SOURCE_TOTAL = "Nguồn lưu lượng," + _TOTAL_TAIL + _PEER_TAIL
H_KW_TOTAL = "Cụm từ tìm kiếm," + _TOTAL_TAIL
H_UTM_TOTAL = "Nguồn UTM," + _TOTAL_TAIL


def vn_num(s: str) -> str:
    """English-locale number/percent -> VN locale. '157,288'->'157.288', '28.66%'->'28,66%'."""
    s = (s or "").strip()
    if s in ("", "-"):
        return s
    return s.replace(",", "\x00").replace(".", ",").replace("\x00", ".")


def vn_date(s: str) -> str:
    """'May 20, 2026' -> '20 thg 5, 2026'."""
    s = (s or "").strip().strip('"')
    parts = s.replace(",", "").split()
    if len(parts) != 3 or parts[0][:3] not in MONTHS:
        raise ValueError(f"Không parse được ngày: {s!r}")
    mon = MONTHS[parts[0][:3]]
    day = int(parts[1])
    year = int(parts[2])
    return f"{day} thg {mon}, {year}"


def vn_country(name: str, unmapped: set) -> str:
    name = (name or "").strip()
    if name in COUNTRY_VN:
        return COUNTRY_VN[name]
    unmapped.add(name)
    return name


def kw_term(name: str) -> str:
    name = (name or "").strip()
    if name == "All search terms":
        return "Tất cả các cụm từ tìm kiếm"
    if name == "Other":
        return "Khác"
    return name


def utm_source_name(name: str) -> str:
    name = (name or "").strip()
    if name in ("All UTM sources", "All UTM source"):
        return "Tất cả các nguồn UTM"
    if name.lower() in ("(not set)", "unassigned utm source", "unassigned"):
        return "Chưa chỉ định nguồn UTM"
    return name


def read_csv(path: Path) -> tuple[list[str], list[list[str]]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    if not rows:
        raise ValueError(f"File rỗng: {path}")
    return rows[0], rows[1:]


def write_csv(path: Path, header: str, rows: list[list[str]], dry: bool) -> None:
    print(f"  {'[dry] ' if dry else ''}{path.relative_to(REPO_ROOT)}  ({len(rows)} dòng)")
    if dry:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(header.split(","))
        w.writerows(rows)


def conv_daily(srows: list[list[str]], with_peers: bool) -> tuple[list[list[str]], list[str]]:
    """Staged daily rows -> VN rows. Returns (rows, [date_first, date_last])."""
    out = []
    dates = []
    for r in srows:
        if not r or not r[0].strip():
            continue
        d = vn_date(r[0])
        dates.append(d)
        if with_peers:  # Date,vis,acq,cr,peer-median,p25,p75,Notes
            out.append([d, vn_num(r[1]), vn_num(r[2]), vn_num(r[3]), vn_num(r[4]), vn_num(r[5]), vn_num(r[6]), r[7] if len(r) > 7 else ""])
        else:  # Date,vis,acq,cr,Notes (Notes = last column, robust to extra peer cols)
            out.append([d, vn_num(r[1]), vn_num(r[2]), vn_num(r[3]), r[-1] if len(r) > 4 else ""])
    return out, [dates[0], dates[-1]] if dates else ["", ""]


def conv_total_breakdown(srows: list[list[str]], name_fn, unmapped: set, with_peers: bool) -> list[list[str]]:
    """Staged total rows (dim,vis,vis%,acq,acq%,cr,cr%[,p25,p50,p75]) -> VN rows."""
    out = []
    for r in srows:
        if not r or not r[0].strip():
            continue
        base = [name_fn(r[0])] + [vn_num(x) for x in r[1:7]]
        if with_peers and len(r) >= 10:
            base += [vn_num(r[7]), vn_num(r[8]), vn_num(r[9])]
        out.append(base)
    return out


def all_country_acq(rows: list[list[str]]) -> float:
    for r in rows:
        if r and r[0].strip() == "All countries / regions":
            try:
                return float(r[3].replace(",", ""))
            except (ValueError, IndexError):
                return 0.0
    return 0.0


def all_country_row(rows: list[list[str]]) -> list[str] | None:
    for r in rows:
        if r and r[0].strip() == "All countries / regions":
            return r
    return None


def process_core(run: Path, out: Path, tok: str, dry: bool, ctx: dict) -> None:
    """country_total (Store_Total) + country_by_source (Crosstab + TrafficType)."""
    written, unmapped, recon = ctx["written"], ctx["unmapped"], ctx["recon"]
    ct = run / "country_total"
    if (ct / "daily_performance.csv").exists():
        _, rows = read_csv(ct / "daily_performance.csv")
        drows, span = conv_daily(rows, with_peers=True)
        write_csv(out / "Store" / f"PPV+Install_Adr_Store_Total_Daily_{tok}.csv",
                  H_STORE_DAILY.format(sel="Tất cả quốc gia / khu vực", peer="Tất cả quốc gia / khu vực"), drows, dry)
        written.append("Store_Total_Daily")
        recon["daily_span"] = span
        recon["daily_acq_sum"] = round(sum(float(r[2].replace(".", "").replace(",", ".") or 0) for r in drows), 1)
    if (ct / "total_performance.csv").exists():
        _, rows = read_csv(ct / "total_performance.csv")
        trows = conv_total_breakdown(rows, lambda n: vn_country(n, unmapped), unmapped, with_peers=True)
        write_csv(out / "Store" / f"PPV+Install_Adr_Store_Total_Total_{tok}.csv", H_COUNTRY_TOTAL, trows, dry)
        written.append("Store_Total_Total")
        recon["country_total_all_acq"] = all_country_acq(rows)

    source_breakdown = []
    ctr_all = all_country_row(read_csv(ct / "total_performance.csv")[1]) if (ct / "total_performance.csv").exists() else None
    if ctr_all:
        source_breakdown.append(["Tất cả các nguồn lưu lượng"] + [vn_num(x) for x in ctr_all[1:7]] + [vn_num(ctr_all[7]), vn_num(ctr_all[8]), vn_num(ctr_all[9])])
    sources_sum_acq = 0.0
    saw_source = False
    for folder in SOURCE_ORDER:
        sdir = run / folder
        token, vn_label = SOURCES[folder]
        if (sdir / "daily_performance.csv").exists():
            _, rows = read_csv(sdir / "daily_performance.csv")
            drows, _ = conv_daily(rows, with_peers=True)
            write_csv(out / "TrafficType" / f"PPV+Install_Adr_{token}_Daily_{tok}.csv",
                      H_STORE_DAILY.format(sel=vn_label, peer="Tất cả các nguồn lưu lượng"), drows, dry)
            written.append(f"TrafficType_{token}_Daily")
        if (sdir / "total_performance.csv").exists():
            saw_source = True
            _, rows = read_csv(sdir / "total_performance.csv")
            xrows = conv_total_breakdown(rows, lambda n: vn_country(n, unmapped), unmapped, with_peers=True)
            write_csv(out / "Crosstab" / f"PPV+Install_Adr_Crosstab_{token}_byCountry_Total_{tok}.csv", H_COUNTRY_TOTAL, xrows, dry)
            written.append(f"Crosstab_{token}")
            arow = all_country_row(rows)
            if arow:
                sources_sum_acq += float(arow[3].replace(",", "") or 0)
                source_breakdown.append([vn_label] + [vn_num(x) for x in arow[1:7]] + [vn_num(arow[7]), vn_num(arow[8]), vn_num(arow[9])])
    if source_breakdown and saw_source:
        for token, _ in SOURCES.values():
            write_csv(out / "TrafficType" / f"PPV+Install_Adr_{token}_Total_{tok}.csv", H_SOURCE_TOTAL, source_breakdown, dry)
            written.append(f"TrafficType_{token}_Total")
        recon["sources_sum_all_acq"] = round(sources_sum_acq, 1)


def process_keyword(run: Path, out: Path, tok: str, dry: bool, ctx: dict) -> None:
    written, unmapped = ctx["written"], ctx["unmapped"]
    for mk in MARKET_VN:
        kdir = run / f"keyword_{mk.lower()}"
        if (kdir / "daily_performance.csv").exists():
            _, rows = read_csv(kdir / "daily_performance.csv")
            drows, _ = conv_daily(rows, with_peers=False)
            write_csv(out / "Keyword" / f"PPV+Install_Adr_KW_{mk}_Daily_{tok}.csv", H_KW_DAILY, drows, dry)
            written.append(f"KW_{mk}_Daily")
        if (kdir / "total_performance.csv").exists():
            _, rows = read_csv(kdir / "total_performance.csv")
            trows = conv_total_breakdown(rows, kw_term, unmapped, with_peers=False)
            write_csv(out / "Keyword" / f"PPV+Install_Adr_KW_{mk}_Total_{tok}.csv", H_KW_TOTAL, trows, dry)
            written.append(f"KW_{mk}_Total")


def process_store_permarket(run: Path, out: Path, tok: str, dry: bool, ctx: dict) -> None:
    written = ctx["written"]
    for mk in MARKET_VN:
        sdir = run / f"store_{mk.lower()}"
        if (sdir / "daily_performance.csv").exists():
            _, rows = read_csv(sdir / "daily_performance.csv")
            drows, _ = conv_daily(rows, with_peers=True)
            write_csv(out / "Store" / f"PPV+Install_Adr_Store_{mk}_Daily_{tok}.csv",
                      H_STORE_DAILY.format(sel=MARKET_VN[mk], peer=MARKET_VN[mk]), drows, dry)
            written.append(f"Store_{mk}_Daily")


def process_utm(run: Path, out: Path, tok: str, dry: bool, ctx: dict) -> None:
    """UTM all-source daily plus source breakdown period totals.

    Per-source DAILY is not obtainable from this UI flow (a single UTM source
    can't be isolated via filter), so only all-source daily is written here.
    """
    written = ctx["written"]
    utm = run / "utm_total"
    if (utm / "daily_performance.csv").exists():
        _, rows = read_csv(utm / "daily_performance.csv")
        drows, span = conv_daily(rows, with_peers=False)
        write_csv(out / "UTM" / f"PPV+Install_Adr_UTM_All_Daily_{tok}.csv", H_UTM_DAILY, drows, dry)
        written.append("UTM_All_Daily")
        ctx["recon"]["utm_daily_span"] = span
    if (utm / "total_performance.csv").exists():
        _, rows = read_csv(utm / "total_performance.csv")
        trows = conv_total_breakdown(rows, utm_source_name, ctx["unmapped"], with_peers=False)
        write_csv(out / "UTM" / f"PPV+Install_Adr_UTM_Breakdown_Total_{tok}.csv", H_UTM_TOTAL, trows, dry)
        written.append("UTM_Breakdown_Total")


def main() -> int:
    ap = argparse.ArgumentParser(description="Promote staged Play Console export(s) -> Raw Data VN CSVs.")
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--run-dir", required=True, nargs="+", type=Path, help="One or more staged exporter run dirs.")
    ap.add_argument("--period-token", required=True, help="File period token, e.g. 2026-04_2026-05.")
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Play Console Raw Data root.")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    runs = [d.resolve() for d in args.run_dir]
    for run in runs:
        if not run.is_dir():
            print(f"FAIL: run-dir không tồn tại: {run}", file=sys.stderr)
            return 2
    tok = args.period_token
    ctx = {"written": [], "unmapped": set(), "recon": {}}

    print(f"Runs: {', '.join(r.name for r in runs)}\nPeriod token: {tok}\n{'=== DRY RUN ===' if args.dry_run else ''}")
    for run in runs:
        process_core(run, args.out, tok, args.dry_run, ctx)
        process_keyword(run, args.out, tok, args.dry_run, ctx)
        process_store_permarket(run, args.out, tok, args.dry_run, ctx)
        process_utm(run, args.out, tok, args.dry_run, ctx)

    written, unmapped, recon = ctx["written"], ctx["unmapped"], ctx["recon"]
    if recon.get("country_total_all_acq"):
        a, b = recon.get("sources_sum_all_acq", 0), recon["country_total_all_acq"]
        recon["delta_pct"] = round((a - b) / b * 100, 2) if b else None

    # dynamic gaps
    gaps = []
    for mk in MARKET_VN:
        if f"KW_{mk}_Daily" not in written:
            gaps.append(f"Keyword {mk} Daily")
        if f"Store_{mk}_Daily" not in written:
            gaps.append(f"Store {mk} per-market Daily")
    if not any(w.startswith("UTM_") for w in written):
        gaps.append("UTM (mọi nguồn)")

    print("\n=== TÓM TẮT ===")
    print(f"Đã ghi ({len(written)}): {', '.join(written)}")
    print(f"Reconciliation: {json.dumps(recon, ensure_ascii=False)}")
    if unmapped:
        print(f"Country chưa map VN ({len(unmapped)}, giữ tên Anh): {', '.join(sorted(unmapped)[:15])}{' …' if len(unmapped) > 15 else ''}")
    print(f"Chưa lấp (gap): {', '.join(gaps) if gaps else 'không'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
