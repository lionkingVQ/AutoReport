#!/usr/bin/env python3
"""Kéo Business Metrics theo ĐỦ MỌI QUỐC GIA (không giới hạn mã thị trường đã khai).

WHY this exists: `powerbi_api_pull.py` cắt số theo danh sách mã trong `config/markets.json`,
nên mọi nước chưa có mã bị dồn vào "Other" và biến mất khỏi báo cáo theo thị trường. Với
sản phẩm bán ở hàng trăm nước, phần "Other" có thể lớn hơn phần đã khai. Một sản phẩm
trong danh mục đo tháng 08/2026: 182 nước có doanh thu, 9 nước đã khai chiếm 84,1%, phần
còn lại rải ra 173 nước. Muốn xét thị trường tiềm năng thì phải nhìn được cả 173 nước đó.

Chiều `dim_country.country_name` của model Power BI KHÔNG bị giới hạn bởi registry — nó trả
đúng tên nước của mọi giao dịch. Script này lấy thẳng chiều đó, giữ nguyên văn tên nước
Power BI phát ra, và KHÔNG ánh xạ về mã thị trường (ánh xạ là việc của lớp phân tích, làm ở
đây sẽ lại cắt mất phần chưa có mã — đúng cái lỗi script này sinh ra để tránh).

Đọc số thế nào:
  * Hạt: NGÀY × QUỐC GIA. KHÔNG tách platform — model phát chi phí chung giống nhau cho mọi
    platform nên cộng 3 platform là nhân ba (xem ghi chú MEASURES_OVERHEAD trong powerbi_api).
  * Chỉ lấy nhóm đo CỘNG ĐƯỢC. Các tỉ số (ARPU, CPI, Me/Re…) tính lại ở lớp phân tích từ
    thành phần, không kéo trực tiếp.
  * `User Ads` / `User Organic` ở đây là số của chính Power BI, không phải ước lượng.

Output: Raw Data/Business Metrics/By Country/<MÃ>_busMetrics_byCountry_daily_<YYYY-MM>.csv

Product-agnostic: tên dự án trên Power BI + đường dẫn dữ liệu đọc lúc chạy qua
`scripts/registry.py` + `scripts/product.py`.

CLI:
  python scripts/powerbi_country_pull.py --product AA --start 2025-10-01 --end 2026-09-20
  python scripts/powerbi_country_pull.py --product AA --start 2026-08-01 --end 2026-08-31 --dry-run
"""
from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import powerbi_api as pb  # noqa: E402
from product import focus, raw_dir  # noqa: E402

PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = raw_dir("Business Metrics", "By Country", code=PROJECT)

MEASURES = [
    "Total rev", "IAP", "Admob", "Transfer", "Purchase Mobile", "Purchase Web",
    "Number transaction", "Total User", "New User Tổng", "Returning User",
    "User Ads", "User Organic", "ME Ads Install", "ME Ads Non-Install", "FO",
]
COLUMNS = ["Date", "Country"] + MEASURES
# Bản tách platform (--by-platform): CHỈ nhóm đo cộng được theo platform. Chi phí quảng cáo/FO bị
# model phát giống nhau cho mọi platform nên KHÔNG kéo ở đây (cộng 3 platform là nhân ba).
PLATFORM_MEASURES = ["Total rev", "IAP", "Admob", "Transfer", "Number transaction", "Total User"]
PLATFORM_COLUMNS = ["Date", "Country", "Platform"] + PLATFORM_MEASURES


def month_spans(start: str, end: str) -> list[tuple[str, str, str]]:
    """[(token, first_day, last_day)] — cắt theo tháng để mỗi lượt gọi không quá to."""
    d0 = date.fromisoformat(start)
    d1 = date.fromisoformat(end)
    out, cur = [], d0.replace(day=1)
    while cur <= d1:
        nxt = (cur.replace(day=28) + timedelta(days=4)).replace(day=1)
        lo = max(cur, d0)
        hi = min(nxt - timedelta(days=1), d1)
        out.append((f"{cur:%Y-%m}", lo.isoformat(), hi.isoformat()))
        cur = nxt
    return out


def run_by_platform(args, project_name: str, out_dir: Path) -> int:
    """Hạt NGÀY × QUỐC GIA × PLATFORM. Tên platform giữ nguyên văn Power BI phát ra."""
    written = []
    for token, lo, hi in month_spans(args.start, args.end):
        records = pb.query_busmetrics(PLATFORM_MEASURES, lo, hi, project=project_name,
                                      by_date=True, by_country=True, by_platform=True)
        rows: dict[tuple[str, str, str], dict] = defaultdict(lambda: defaultdict(float))
        for rec in records:
            day = str(rec.get("dim_date.Date") or "")[:10]
            country = (rec.get("dim_country.country_name") or "").strip()
            platform = next((str(v).strip() for k, v in rec.items()
                             if k.startswith("dim_platform") and v), "")
            if not day or not country or not platform:
                continue
            slot = rows[(day, country, platform)]
            for name in PLATFORM_MEASURES:
                slot[name] += pb.measure(rec, name) or 0.0
        revenue = sum(v["Total rev"] for v in rows.values())
        platforms = sorted({p for _, _, p in rows})
        if args.dry_run:
            print(f"  {token}: {len(rows)} dòng, platform={platforms}, Total rev {revenue:,.0f}")
            continue
        dest = out_dir / f"{PROJECT}_busMetrics_byCountryPlatform_daily_{token}.csv"
        with dest.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.writer(fh)
            writer.writerow(PLATFORM_COLUMNS)
            for (day, country, platform) in sorted(rows):
                slot = rows[(day, country, platform)]
                writer.writerow([day, country, platform] + [round(slot[n], 4) for n in PLATFORM_MEASURES])
        written.append((token, len(rows), platforms, revenue))
    if args.dry_run:
        return 0
    if not written:
        print("Lỗi: không có tháng nào trả về dữ liệu.")
        return 1
    print(f"✓ Đã ghi {len(written)} file vào {out_dir.relative_to(ROOT)}:")
    for token, n_rows, platforms, revenue in written:
        print(f"   - {token}: {n_rows} dòng, platform={platforms}, Total rev {revenue:,.0f}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (hoặc biến môi trường PROJECT_CODE)")
    ap.add_argument("--start", required=True, help="ngày đầu (YYYY-MM-DD)")
    ap.add_argument("--end", required=True, help="ngày cuối, TÍNH CẢ ngày này (YYYY-MM-DD)")
    ap.add_argument("--out", default=str(OUT_DIR), help="Thư mục đích.")
    ap.add_argument("--dry-run", action="store_true", help="chỉ đếm, không ghi file")
    ap.add_argument("--by-platform", action="store_true",
                    help="Tách thêm platform (iOS/Android) cho nhóm đo doanh thu + đơn + user; "
                         "ghi file riêng *_byCountryPlatform_daily_<YYYY-MM>.csv, KHÔNG đụng file theo nước.")
    args = ap.parse_args()

    project_name = pb.powerbi_name_of(PROJECT)
    out_dir = Path(args.out)
    if not args.dry_run:
        out_dir.mkdir(parents=True, exist_ok=True)

    written = []
    if args.by_platform:
        return run_by_platform(args, project_name, out_dir)
    for token, lo, hi in month_spans(args.start, args.end):
        records = pb.query_busmetrics(MEASURES, lo, hi, project=project_name,
                                      by_date=True, by_country=True, by_platform=False)
        rows: dict[tuple[str, str], dict] = defaultdict(lambda: defaultdict(float))
        for rec in records:
            day = str(rec.get("dim_date.Date") or "")[:10]
            country = (rec.get("dim_country.country_name") or "").strip()
            if not day or not country:
                continue
            slot = rows[(day, country)]
            for name in MEASURES:
                slot[name] += pb.measure(rec, name) or 0.0

        countries = {c for _, c in rows}
        revenue = sum(v["Total rev"] for v in rows.values())
        if args.dry_run:
            print(f"  {token}: {len(rows)} dòng, {len(countries)} nước, "
                  f"Total rev {revenue:,.0f}")
            continue

        dest = out_dir / f"{PROJECT}_busMetrics_byCountry_daily_{token}.csv"
        with dest.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.writer(fh)
            writer.writerow(COLUMNS)
            for (day, country) in sorted(rows):
                slot = rows[(day, country)]
                writer.writerow([day, country] + [round(slot[n], 4) for n in MEASURES])
        written.append((token, len(rows), len(countries), revenue))

    if args.dry_run:
        return 0
    if not written:
        print("Lỗi: không có tháng nào trả về dữ liệu.")
        return 1

    print(f"✓ Đã ghi {len(written)} file vào {out_dir.relative_to(ROOT)}:")
    for token, n_rows, n_countries, revenue in written:
        print(f"   - {token}: {n_rows} dòng, {n_countries} nước, Total rev {revenue:,.0f}")
    print("\nHạt dữ liệu: NGÀY × QUỐC GIA, KHÔNG tách platform. Tên nước giữ nguyên văn "
          "Power BI phát ra, chưa ánh xạ về mã thị trường.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
