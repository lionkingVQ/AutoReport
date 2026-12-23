#!/usr/bin/env python3
"""Pull báo cáo TÀI CHÍNH Google Play (earnings) từ GCS về Raw Data/ — doanh thu theo NƯỚC NGƯỜI MUA.

WHY this exists: bảng Business Metrics lấy từ Power BI chỉ cắt được theo các mã thị trường
đã khai trong config/markets.json. Sản phẩm bán ở hàng trăm nước, nên mọi nước chưa có mã
bị dồn vào "Other" và biến mất khỏi mọi báo cáo theo thị trường. Google đổ sẵn báo cáo tài
chính ra chính GCS bucket của nhà phát hành, trong đó MỖI GIAO DỊCH có cột `Buyer Country`
— đây là đường duy nhất đọc được doanh thu Android của một nước chưa có mã thị trường.

Đọc số thế nào (đọc trước khi cộng):
  * Một giao dịch sinh NHIỀU dòng: `Charge` (tiền người mua trả), `Google fee` (phí, số âm),
    `Tax` , `Refund`. Cộng tất cả `Amount (Merchant Currency)` ra doanh thu RÒNG; chỉ cộng
    dòng `Charge` ra doanh thu GỘP. Đừng trộn hai cách trong cùng một bảng.
  * `Buyer Country` là nước của phương thức thanh toán, không phải nơi người đó đang sống.
  * Bucket của một nhà phát hành chứa MỌI app của nhà đó → luôn lọc theo `Package ID`.
  * Tháng đang chạy chưa có file; Google chốt file sau khi tháng đóng.

Output: Raw Data/Business Metrics/Play Earnings/PlayEarnings_Transactions_<YYYY-MM>.csv
        Raw Data/Business Metrics/Play Earnings/PlayEarnings_byBuyerCountry_<YYYY-MM>.csv

Product-agnostic: bucket đọc từ config/projects.json (`gcs_bucket`) qua registry, rớt về
.mcp.json; package đọc từ `play_package`. Không hardcode định danh app.

CLI:
  python scripts/play_earnings_pull.py --product AA --period 2025-10:2026-08
  python scripts/play_earnings_pull.py --product AA --period 2026-08 --list
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
import zipfile
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from registry import project_field  # noqa: E402
from product import focus, raw_dir  # noqa: E402

PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = raw_dir("Business Metrics", "Play Earnings", code=PROJECT)

PREFIX = "earnings/"
AMOUNT_COL = "Amount (Merchant Currency)"


class PlayEarningsAbort(RuntimeError):
    """Lỗi dừng có thông điệp đọc được cho người vận hành."""


def load_gcs_cfg() -> tuple[str, Path]:
    """Bucket + service account của SẢN PHẨM đang xét (cùng nguồn với play_gcs_pull.py)."""
    mcp_path = ROOT / ".mcp.json"
    if not mcp_path.exists():
        raise PlayEarningsAbort(f"Không tìm thấy {mcp_path} — không biết kho nào để đọc.")
    env = (json.loads(mcp_path.read_text(encoding="utf-8"))
           .get("mcpServers", {}).get("play-console", {}).get("env", {}))
    bucket = env.get("GCS_BUCKET_NAME", "").strip()
    sa_rel = env.get("GOOGLE_SERVICE_ACCOUNT_KEY", "").strip()
    try:
        product_bucket = (project_field("gcs_bucket") or "").strip()
    except Exception:
        product_bucket = ""
    if product_bucket:
        bucket = product_bucket
    if not bucket:
        raise PlayEarningsAbort(
            "Chưa biết đọc kho nào: sản phẩm chưa khai `gcs_bucket` trong config/projects.json "
            "và .mcp.json cũng thiếu GCS_BUCKET_NAME.")
    if not sa_rel:
        raise PlayEarningsAbort("Thiếu GOOGLE_SERVICE_ACCOUNT_KEY trong .mcp.json (server play-console).")
    sa_path = ROOT / sa_rel
    if not sa_path.exists():
        raise PlayEarningsAbort(f"Không tìm thấy service account {sa_path} — xin file từ owner, đặt vào config/.")
    return bucket, sa_path


def parse_period(raw: str) -> list[str]:
    """'2026-07' | '2025-10:2026-08' | '2026-Q3' -> ['202510', ...]"""
    raw = raw.strip()

    def one(token: str) -> str:
        token = token.strip()
        if "-Q" in token.upper():
            year, q = token.upper().split("-Q")
            return f"{int(year):04d}{(int(q) - 1) * 3 + 1:02d}"
        year, month = token.split("-")
        return f"{int(year):04d}{int(month):02d}"

    def span(a: str, b: str) -> list[str]:
        out, cur = [], a
        while cur <= b:
            out.append(cur)
            y, m = int(cur[:4]), int(cur[4:])
            y, m = (y + 1, 1) if m == 12 else (y, m + 1)
            cur = f"{y:04d}{m:02d}"
        return out

    if ":" in raw:
        start, end = (p for p in raw.split(":", 1))
        return span(one(start), one(end))
    if "-Q" in raw.upper():
        start = one(raw)
        y, m = int(start[:4]), int(start[4:])
        end_m = m + 2
        return span(start, f"{y:04d}{end_m:02d}")
    return [one(raw)]


def to_float(value: str) -> float:
    try:
        return float(str(value).replace(",", "").strip() or 0)
    except ValueError:
        return 0.0


def main() -> int:
    ap = argparse.ArgumentParser(description="Pull Play Console earnings (GCS) -> Raw Data/.")
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem "
                                      "config/projects.json). Tương đương PROJECT_CODE.")
    ap.add_argument("--period", required=True, help="YYYY-MM | YYYY-MM:YYYY-MM | YYYY-Qn")
    ap.add_argument("--out", default=str(OUT_DIR), help="Thư mục đích.")
    ap.add_argument("--list", action="store_true", help="Chỉ liệt kê file khả dụng, không tải.")
    args = ap.parse_args()

    try:
        from google.cloud import storage
        from google.oauth2 import service_account
    except ImportError:
        raise PlayEarningsAbort("Thiếu google-cloud-storage — chạy `python setup.py`.")

    package = (project_field("play_package") or "").strip()
    if not package:
        raise PlayEarningsAbort(
            f"{PROJECT}: chưa khai `play_package` trong config/projects.json — không lọc được app.")

    bucket_name, sa_path = load_gcs_cfg()
    months = parse_period(args.period)

    cred = service_account.Credentials.from_service_account_file(
        str(sa_path), scopes=["https://www.googleapis.com/auth/devstorage.read_only"])
    client = storage.Client(credentials=cred, project=cred.project_id)
    bucket = client.bucket(bucket_name)

    # Tên blob mang mã merchant + số thứ tự (earnings_202608_17001033-11.zip) nên KHÔNG
    # dựng được từ template — phải liệt kê rồi khớp theo tiền tố tháng.
    by_month: dict[str, list] = defaultdict(list)
    for blob in client.list_blobs(bucket, prefix=PREFIX):
        stem = blob.name[len(PREFIX):]
        if not stem.startswith("earnings_"):
            continue
        month = stem.split("_")[1][:6]
        by_month[month].append(blob)

    if args.list:
        print(f"Kho {bucket_name} | app {package}")
        for month in months:
            hits = by_month.get(month, [])
            if hits:
                for blob in hits:
                    blob.reload()
                    print(f"  ✓ {blob.name} | cập nhật {blob.updated:%Y-%m-%d %H:%M} | {blob.size} B")
            else:
                print(f"  – earnings_{month}_*.zip | CHƯA CÓ trên kho")
        return 0

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    written, missing = [], []
    for month in months:
        blobs = by_month.get(month, [])
        if not blobs:
            missing.append(f"earnings_{month}")
            continue
        rows: list[dict] = []
        header: list[str] = []
        for blob in blobs:
            archive = zipfile.ZipFile(io.BytesIO(blob.download_as_bytes()))
            for name in archive.namelist():
                if not name.lower().endswith(".csv"):
                    continue
                text = archive.read(name).decode("utf-8-sig", errors="replace")
                reader = csv.DictReader(io.StringIO(text))
                header = reader.fieldnames or header
                for row in reader:
                    if (row.get("Package ID") or "").strip() == package:
                        rows.append(row)
        if not rows:
            missing.append(f"earnings_{month} (không có dòng nào của {package})")
            continue

        token = f"{month[:4]}-{month[4:]}"
        tx_path = out_dir / f"PlayEarnings_Transactions_{token}.csv"
        with tx_path.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=header)
            writer.writeheader()
            writer.writerows(rows)

        # Bảng gộp theo nước: tách GỘP (chỉ dòng Charge) khỏi RÒNG (mọi dòng) để không ai
        # phải đoán con số trong tay mình là trước hay sau phí.
        agg: dict[str, dict] = defaultdict(
            lambda: {"gross_charge": 0.0, "net_all": 0.0, "fee": 0.0, "refund": 0.0,
                     "n_charge": 0, "n_refund": 0})
        for row in rows:
            country = (row.get("Buyer Country") or "").strip().upper() or "??"
            kind = (row.get("Transaction Type") or "").strip().lower()
            amount = to_float(row.get(AMOUNT_COL, "0"))
            bucket_row = agg[country]
            bucket_row["net_all"] += amount
            if kind == "charge":
                bucket_row["gross_charge"] += amount
                bucket_row["n_charge"] += 1
            elif "fee" in kind:
                bucket_row["fee"] += amount
            elif "refund" in kind or "chargeback" in kind:
                bucket_row["refund"] += amount
                bucket_row["n_refund"] += 1

        currency = (rows[0].get("Merchant Currency") or "").strip()
        sum_path = out_dir / f"PlayEarnings_byBuyerCountry_{token}.csv"
        with sum_path.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.writer(fh)
            writer.writerow(["month", "package", "buyer_country", "merchant_currency",
                             "gross_charge", "google_fee", "refund", "net_all",
                             "n_charge", "n_refund"])
            for country, value in sorted(agg.items(), key=lambda kv: -kv[1]["gross_charge"]):
                writer.writerow([token, package, country, currency,
                                 round(value["gross_charge"], 4), round(value["fee"], 4),
                                 round(value["refund"], 4), round(value["net_all"], 4),
                                 value["n_charge"], value["n_refund"]])

        total = sum(v["gross_charge"] for v in agg.values())
        written.append((token, len(rows), len(agg), total, currency))

    if not written:
        print(f"Lỗi: không tải được tháng nào. Kho chưa có: {', '.join(missing) or '(không rõ)'}")
        return 1

    print(f"✓ Đã ghi {len(written) * 2} file vào {out_dir.relative_to(ROOT)}:")
    for token, n_rows, n_countries, total, currency in written:
        print(f"   - {token}: {n_rows} dòng giao dịch, {n_countries} nước, "
              f"gộp {total:,.2f} {currency}")
    if missing:
        print(f"⚠️  Kho chưa có {len(missing)} tháng: {', '.join(missing)}")
    print("\nĐọc số: `gross_charge` là tiền người mua trả (trước phí Google); `net_all` đã trừ "
          "phí và hoàn tiền. Đừng trộn hai cột trong cùng một bảng.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except PlayEarningsAbort as exc:
        print(f"Lỗi: {exc}")
        raise SystemExit(1)
