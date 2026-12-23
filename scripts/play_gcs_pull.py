#!/usr/bin/env python3
"""Pull Play Console bulk statistics export từ GCS về Raw Data/ (fallback không cần login).

WHY this exists: đường chính lấy phễu store Android là UI-export (play_console_export.py)
nhưng nó cần phiên đăng nhập Play Console trên profile Brave — hết hạn thì chỉ người mở
được (2FA). Google đồng thời đổ sẵn cùng số liệu ra một GCS bucket mà service account đọc
được KHÔNG cần login. Số khớp tuyệt đối với UI-export (đối chiếu VN 01–15/07/2026: visitors
20.407 vs 20.407, acquisitions 3.942 vs 3.942 — 15/15 ngày không lệch 1 đơn vị).

ĐÁNH ĐỔI so với UI-export (đọc trước khi dựa vào file này):
  - Trễ hơn, và có thể ĐỨT hẳn nhiều ngày (Google-side). Luôn xem dòng "phủ tới" khi chạy.
  - KHÔNG có: keyword daily theo từng market (ở đây search term chỉ ở mức toàn cầu, top-5 +
    "Other"), crosstab country × traffic source, benchmark CR ngành (peer + phân vị 25/75).
  - MCP play-console (play_get_store_performance / play_get_installs_detail) đọc CHÍNH bucket
    này → cùng giới hạn ngày, không phải đường dự phòng độc lập.

Output: Raw Data/UA/ASO/Play Console/GCS/PlayGCS_{dataset}_Daily_{YYYY-MM}.csv (UTF-8, dấu
'.' là THẬP PHÂN — KHÔNG dùng parse_vn_number.py như bộ VN-locale của UI-export).

Báo cáo TÀI CHÍNH (`--include sales,earnings`): kho còn giữ `sales/salesreport_<YYYYMM>.zip`
(từng đơn: giá, thuế, nước người mua) và `earnings/earnings_<YYYYMM>_*.zip` (từng giao dịch đã
quy về tiền của nhà phát hành, gồm phí Google và hoàn tiền). Hai file này ở cấp TÀI KHOẢN nhà
phát hành → script chỉ giữ dòng của đúng package sản phẩm, bỏ cột địa chỉ người mua (thành phố,
bang, mã bưu chính — phân tích không cần) và ghi vào
Raw Data/Business Metrics/Play Sales/PlayGCS_{Sales|Earnings}_{YYYY-MM}.csv. Google chỉ phát
hành earnings sau khi tháng đóng sổ (tháng đang chạy chưa có là bình thường).

Product-agnostic: bucket + service account đọc từ .mcp.json (server play-console), package
đọc từ config/projects.json qua registry. Không hardcode định danh app.

CLI:
  python scripts/play_gcs_pull.py --period 2026-07
  python scripts/play_gcs_pull.py --period 2026-06:2026-07 --include store,installs
  python scripts/play_gcs_pull.py --period 2026-07 --list        # xem có gì trên bucket
  python scripts/play_gcs_pull.py --period 2025-09:2026-09 --include sales,earnings
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import os
import sys
import zipfile
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from registry import project_field  # noqa: E402
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = raw_dir("UA", "ASO", "Play Console", "GCS", code=PROJECT)

# dataset id -> (blob prefix, blob stem template, dimension, tên file output)
DATASETS = {
    "store": [
        ("stats/store_performance", "store_performance", "country", "StorePerf_byCountry"),
        ("stats/store_performance", "store_performance", "traffic_source", "StorePerf_byTrafficSource"),
        ("stats/store_performance", "total_store_performance", "country", "TotalStoreAcq_byCountry"),
        ("stats/store_performance", "total_store_performance", "traffic_source", "TotalStoreAcq_byTrafficSource"),
    ],
    "installs": [
        ("stats/installs", "installs", "country", "Installs_byCountry"),
        ("stats/installs", "installs", "overview", "Installs_Overview"),
    ],
}

# Báo cáo tài chính: file zip cấp TÀI KHOẢN (mọi app của nhà phát hành), tên không chứa package.
# dataset id -> (tiền tố blob theo tháng, nhãn file output)
ARCHIVE_DATASETS = {
    "sales": ("sales/salesreport_{month}", "Sales"),
    "earnings": ("earnings/earnings_{month}_", "Earnings"),
}
FIN_OUT_DIR = raw_dir("Business Metrics", "Play Sales", code=PROJECT)
# Địa chỉ người mua: phân tích không dùng tới → không mang vào repo.
BUYER_ADDRESS_COLS = {"City of Buyer", "State of Buyer", "Postal Code of Buyer",
                      "Buyer State", "Buyer Postal Code"}


def archive_rows(data: bytes, package: str) -> list[list[str]]:
    """Đọc mọi CSV trong một zip tài chính → header + dòng của đúng `package`, bỏ cột địa chỉ."""
    out: list[list[str]] = []
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        for member in zf.namelist():
            if not member.lower().endswith(".csv"):
                continue
            raw = zf.read(member)
            # Báo cáo tài chính là UTF-8; chỉ coi là UTF-16 khi có BOM. Thử UTF-16 trước như
            # decode_export sẽ "giải" được một file UTF-8 độ dài chẵn thành chữ Hán rác.
            text = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8-sig")
            rows = list(csv.reader(io.StringIO(text)))
            if not rows:
                continue
            # Cột package đổi tên theo thời gian: 'Product ID'/'Product id' (tới 2025) → 'Package ID'.
            # Ghi ra thống nhất 'Package ID' để đọc nhiều tháng không phải dò hai tên.
            header = ["Package ID" if h.strip().lower() in ("package id", "product id") else h
                      for h in rows[0]]
            pkg_col = next((i for i, h in enumerate(header) if h == "Package ID"), None)
            if pkg_col is None:
                raise PlayGcsAbort(f"{member}: không thấy cột 'Package ID'/'Product ID' — Google đổi khuôn báo cáo?")
            keep = [i for i, h in enumerate(header) if h.strip() not in BUYER_ADDRESS_COLS]
            if not out:
                out.append([header[i] for i in keep])
            elif [header[i] for i in keep] != out[0]:
                raise PlayGcsAbort(f"{member}: header khác file trước trong cùng zip — không gộp mù.")
            out.extend([r[i] if i < len(r) else "" for i in keep]
                       for r in rows[1:] if len(r) > pkg_col and r[pkg_col].strip() == package)
    return out


class PlayGcsAbort(RuntimeError):
    """Lỗi dừng có thông điệp đọc được cho người vận hành."""


def load_gcs_cfg() -> tuple[str, Path]:
    """Bucket của SẢN PHẨM đang xét (config/projects.json → `gcs_bucket`), rớt về
    GCS_BUCKET_NAME trong .mcp.json khi sản phẩm chưa khai.

    Mỗi tài khoản nhà phát hành có MỘT bucket riêng. Lấy thẳng bucket trong
    .mcp.json cho mọi sản phẩm nghĩa là app của nhà khác bị tra trong kho của nhà
    Mazii → script báo "CHƯA CÓ trên bucket" trong khi dữ liệu vẫn nằm đầy ở kho
    đúng. Sai kiểu này không crash nên rất dễ trôi vào báo cáo.
    """
    mcp_path = ROOT / ".mcp.json"
    if not mcp_path.exists():
        raise PlayGcsAbort(f"Không tìm thấy {mcp_path} — không biết bucket nào để đọc.")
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
        raise PlayGcsAbort(
            "Chưa biết đọc kho nào: sản phẩm chưa khai `gcs_bucket` trong config/projects.json "
            "và .mcp.json cũng thiếu GCS_BUCKET_NAME."
        )
    if not sa_rel:
        raise PlayGcsAbort("Thiếu GOOGLE_SERVICE_ACCOUNT_KEY trong .mcp.json (server play-console).")
    sa_path = ROOT / sa_rel
    if not sa_path.exists():
        raise PlayGcsAbort(f"Không tìm thấy service account {sa_path} — xin file từ owner, đặt vào config/.")
    return bucket, sa_path


def _user_credentials():
    """Quyền đọc kho bằng tài khoản người (config/play-gcs-oauth.json). None nếu chưa cấp."""
    cred_path = ROOT / "config" / "play-gcs-oauth.json"
    if not cred_path.exists():
        return None
    try:
        import json as _json

        from google.oauth2.credentials import Credentials
    except ImportError:
        return None
    saved = _json.loads(cred_path.read_text(encoding="utf-8"))
    return Credentials(
        None,
        refresh_token=saved["refresh_token"],
        client_id=saved["client_id"],
        client_secret=saved["client_secret"],
        token_uri="https://oauth2.googleapis.com/token",
        scopes=[saved.get("scope", "https://www.googleapis.com/auth/devstorage.read_only")],
    )


def parse_period(raw: str) -> list[str]:
    """'2026-07' | '2026-06:2026-07' | '2026-Q3' -> ['202607', ...]"""
    raw = raw.strip()
    if ":" in raw:
        start, end = (p.strip() for p in raw.split(":", 1))
    elif "-Q" in raw.upper():
        year_s, q_s = raw.upper().split("-Q", 1)
        year, q = int(year_s), int(q_s)
        if not 1 <= q <= 4:
            raise PlayGcsAbort(f"Quý không hợp lệ: {raw}")
        start, end = f"{year}-{3 * q - 2:02d}", f"{year}-{3 * q:02d}"
    else:
        start = end = raw
    try:
        sy, sm = (int(x) for x in start.split("-")[:2])
        ey, em = (int(x) for x in end.split("-")[:2])
    except ValueError as exc:
        raise PlayGcsAbort(f"Period không đọc được: {raw} (dùng YYYY-MM, YYYY-MM:YYYY-MM hoặc YYYY-Qn)") from exc
    months, y, m = [], sy, sm
    while (y, m) <= (ey, em):
        months.append(f"{y}{m:02d}")
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
        if len(months) > 60:
            raise PlayGcsAbort(f"Period quá rộng: {raw}")
    if not months:
        raise PlayGcsAbort(f"Period rỗng: {raw}")
    return months


def decode_export(data: bytes) -> str:
    """Play GCS export là UTF-16 (có BOM); vài file lại UTF-8 — thử lần lượt."""
    for enc in ("utf-16", "utf-8-sig", "utf-8"):
        try:
            text = data.decode(enc)
        except (UnicodeDecodeError, UnicodeError):
            continue
        if text and "\x00" not in text:
            return text
    raise PlayGcsAbort("Không decode được file export (không phải UTF-16 lẫn UTF-8).")


def date_span(rows: list[list[str]]) -> tuple[str, str, int]:
    dates = sorted({r[0] for r in rows[1:] if r and r[0] and r[0][:2] == "20"})
    if not dates:
        return "", "", 0
    return dates[0], dates[-1], len(dates)


def main() -> int:
    ap = argparse.ArgumentParser(description="Pull Play Console bulk export (GCS) -> Raw Data/.")
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--period", required=True, help="YYYY-MM | YYYY-MM:YYYY-MM | YYYY-Qn")
    ap.add_argument("--include", default="store",
                    help=f"Comma list trong [{', '.join([*DATASETS, *ARCHIVE_DATASETS])}] (mặc định: store)")
    ap.add_argument("--out", default=str(OUT_DIR), help="Thư mục đích.")
    ap.add_argument("--list", action="store_true", help="Chỉ liệt kê blob khả dụng, không tải.")
    args = ap.parse_args()

    try:
        bucket_name, sa_path = load_gcs_cfg()
    except PlayGcsAbort as exc:
        print(f"Lỗi: {exc}")
        return 1

    package = project_field("play_package")
    months = parse_period(args.period)
    wanted = [d.strip().lower() for d in args.include.split(",") if d.strip()]
    unknown = [d for d in wanted if d not in DATASETS and d not in ARCHIVE_DATASETS]
    if unknown:
        print(f"Lỗi: --include không nhận diện {unknown}. Hợp lệ: {', '.join([*DATASETS, *ARCHIVE_DATASETS])}")
        return 1
    archives = [d for d in wanted if d in ARCHIVE_DATASETS]
    wanted = [d for d in wanted if d in DATASETS]

    os.environ.setdefault("GOOGLE_APPLICATION_CREDENTIALS", str(sa_path))
    try:
        from google.cloud import storage
    except ImportError:
        print("Lỗi: thiếu google-cloud-storage. Chạy `python setup.py` để cài.")
        return 1

    # Kho báo cáo Play chỉ mở cho danh tính có quyền Play Console. Service account
    # phải được mời riêng từng nhà phát hành và Google đồng bộ chậm; tài khoản người
    # đang quản trị thì có quyền ngay. Thử service account trước (không cần ai đăng
    # nhập), tự chuyển sang quyền người khi bị từ chối — KHÔNG im lặng trả rỗng.
    client = storage.Client()
    try:
        next(client.list_blobs(bucket_name, max_results=1), None)
    except Exception as sa_err:
        user_cred = _user_credentials()
        if user_cred is None:
            print(f"Service account không đọc được bucket {bucket_name}: {sa_err}")
            print("Chưa có quyền người thay thế — chạy `python scripts/play_gcs_oauth.py` một lần.")
            return 1
        client = storage.Client(credentials=user_cred, project=user_cred.quota_project_id or "play-gcs")
        try:
            next(client.list_blobs(bucket_name, max_results=1), None)
        except Exception as user_err:
            print(f"Cả service account lẫn quyền người đều không đọc được {bucket_name}.")
            print(f"  service account: {sa_err}")
            print(f"  quyền người:     {user_err}")
            return 1
        print(f"[quyền] dùng quyền tài khoản người cho bucket {bucket_name} (service account bị từ chối).")
    bucket = client.bucket(bucket_name)
    out_dir = Path(args.out)

    if args.list:
        print(f"Bucket {bucket_name} | package {package}")
        for ds in wanted:
            for prefix, stem, dim, _label in DATASETS[ds]:
                for month in months:
                    blob = bucket.blob(f"{prefix}/{stem}_{package}_{month}_{dim}.csv")
                    if blob.exists():
                        blob.reload()
                        print(f"  ✓ {blob.name} | cập nhật {blob.updated:%Y-%m-%d %H:%M} | {blob.size} B")
                    else:
                        print(f"  – {blob.name} | CHƯA CÓ trên bucket")
        for ds in archives:
            tmpl, _label = ARCHIVE_DATASETS[ds]
            for month in months:
                found = list(client.list_blobs(bucket_name, prefix=tmpl.format(month=month)))
                for blob in found:
                    print(f"  ✓ {blob.name} | cập nhật {blob.updated:%Y-%m-%d %H:%M} | {blob.size} B")
                if not found:
                    print(f"  – {tmpl.format(month=month)}* | CHƯA CÓ trên bucket")
        return 0

    out_dir.mkdir(parents=True, exist_ok=True)
    written, missing = [], []
    for ds in archives:
        tmpl, label = ARCHIVE_DATASETS[ds]
        for month in months:
            found = sorted(b.name for b in client.list_blobs(bucket_name, prefix=tmpl.format(month=month))
                           if b.name.lower().endswith(".zip"))
            if not found:
                missing.append(f"{tmpl.format(month=month)}*.zip")
                continue
            rows: list[list[str]] = []
            for name in found:
                part = archive_rows(bucket.blob(name).download_as_bytes(), package)
                if part and rows and part[0] != rows[0]:
                    raise PlayGcsAbort(f"{name}: header khác file cùng tháng — không gộp mù.")
                rows = rows or part[:1]
                rows.extend(part[1:])
            if len(rows) <= 1:
                missing.append(f"{', '.join(found)} (0 dòng của {package})")
                continue
            FIN_OUT_DIR.mkdir(parents=True, exist_ok=True)
            dest = FIN_OUT_DIR / f"PlayGCS_{label}_{month[:4]}-{month[4:]}.csv"
            with dest.open("w", encoding="utf-8", newline="") as fh:
                csv.writer(fh).writerows(rows)
            written.append((dest, "", "", 0, len(rows) - 1))
    for ds in wanted:
        for prefix, stem, dim, label in DATASETS[ds]:
            for month in months:
                blob_name = f"{prefix}/{stem}_{package}_{month}_{dim}.csv"
                blob = bucket.blob(blob_name)
                if not blob.exists():
                    missing.append(blob_name)
                    continue
                rows = list(csv.reader(io.StringIO(decode_export(blob.download_as_bytes()))))
                if not rows:
                    missing.append(f"{blob_name} (rỗng)")
                    continue
                period_token = f"{month[:4]}-{month[4:]}"
                dest = out_dir / f"PlayGCS_{label}_Daily_{period_token}.csv"
                with dest.open("w", encoding="utf-8", newline="") as fh:
                    csv.writer(fh).writerows(rows)
                first, last, ndays = date_span(rows)
                written.append((dest, first, last, ndays, len(rows) - 1))

    if not written:
        print(f"Lỗi: không tải được file nào. Bucket chưa có: {', '.join(missing) or '(không rõ)'}")
        return 1

    print(f"✓ Đã ghi {len(written)} file:")
    for dest, first, last, ndays, nrows in written:
        span = f"{first} → {last} ({ndays} ngày)" if first else "(theo tháng của tên file)"
        print(f"   - {dest.relative_to(ROOT)}: {span}, {nrows} dòng")
    if missing:
        print(f"⚠️  Bucket chưa có {len(missing)} file: {', '.join(missing)}")

    latest = max((w[2] for w in written if w[2]), default="")
    if latest:
        today = date.today().isoformat()
        print(f"\nPhủ tới ngày {latest} (hôm nay {today}).")
        print("Bản export GCS của Google trễ và có thể đứt nhiều ngày. Cần ngày sát hiện tại,")
        print("keyword theo từng market, crosstab country × traffic source, hay benchmark CR ngành")
        print("→ phải đi đường UI-export (play_console_login.py rồi play_console_export.py).")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except PlayGcsAbort as exc:
        print(f"Lỗi: {exc}")
        raise SystemExit(1)
