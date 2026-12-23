"""
filter_data.py — Tiền xử lý data lớn: filter theo period, xuất file nhỏ cho Claude phân tích.

Cách dùng:
    python scripts/filter_data.py <loại> <period> [--market XX] [--out path]

Loại data:
    paid_ads        — Raw Data/UA/Paid Ads/Cleaned/paid_ads_{mã dự án}_all_cleaned.csv
    market_metrics  — Raw Data/Market Metrics/*/Market Share/{mã dự án}_marketMetrics_*.csv
    app_reviews     — Raw Data/app_review_from_2025.csv
    aso_ios         — Raw Data/UA/ASO/App Store Connect/**/*.csv (--market bắt buộc)
    aso_android     — Raw Data/UA/ASO/Play Console/**/Daily*.csv

Period (linh hoạt):
    2025-03         — tháng 3/2025
    2025-Q1         — quý 1/2025 (tháng 1-3)
    2025-03:2025-06 — từ tháng 3 đến tháng 6/2025
    2025            — cả năm 2025

Tùy chọn:
    --market JP     — chỉ lấy thị trường JP
    --channel gg    — chỉ lấy channel (paid_ads only): gg/google, fb/meta/facebook, asa/apple, tiktok
    --type keyword  — chỉ lấy dimension (aso_android only): keyword, utm, traffictype, store
    --out path      — đường dẫn file output (mặc định: Raw Data/_filtered/)

Ví dụ:
    python scripts/filter_data.py paid_ads 2025-Q1
    python scripts/filter_data.py paid_ads 2025-03 --market JP --channel gg
    python scripts/filter_data.py market_metrics 2025-Q1 --market JP
    python scripts/filter_data.py app_reviews 2025-03
    python scripts/filter_data.py paid_ads 2025-03:2025-06 --market TW
    python scripts/filter_data.py aso_ios 2026-03 --market JP
    python scripts/filter_data.py aso_android 2026-03 --market JP --type keyword
    python scripts/filter_data.py aso_android 2026-Q1
"""

import argparse
import os
import re
import sys
import glob
import pandas as pd
from datetime import datetime

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
from registry import market_codes, asc_name_map  # noqa: E402
from product import file_prefix, focus, raw_dir  # noqa: E402

# ── Paths ──────────────────────────────────────────────────────────────────────
# Đi qua bộ giải phạm vi sản phẩm (scripts/product.py). Đây là CỔNG ĐỌC bắt buộc của mọi
# skill (CLAUDE.md §Common Commands) nên gõ cứng đường dẫn ở đây là chỗ nguy hiểm nhất:
# lọc cho sản phẩm B rồi đè lên file đã lọc của sản phẩm A, phân tích sau đó đọc số của
# sản phẩm khác mà vẫn tin là của mình.
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT = focus()
FP = file_prefix(PROJECT)
PAID_ADS_PATH = str(raw_dir("UA", "Paid Ads", "Cleaned", code=PROJECT) / f"paid_ads_{PROJECT}_all_cleaned.csv")
# Tên cũ (không có mã sản phẩm) — còn đọc được trong kỳ chuyển tiếp, xem §slot sản phẩm.
PAID_ADS_PATH_LEGACY = str(raw_dir("UA", "Paid Ads", "Cleaned", code=PROJECT) / "paid_ads_all_cleaned.csv")
# `Market Metrics` khai scope=vertical (dữ liệu dọc ngành/đối thủ) → ở lại gốc repo.
MARKET_METRICS_ROOT = str(raw_dir("Market Metrics", code=PROJECT))
APP_REVIEWS_PATH = str(raw_dir(code=PROJECT) / "app_review_from_2025.csv")
ASO_IOS_DIR = str(raw_dir("UA", "ASO", "App Store Connect", code=PROJECT))
ASO_ANDROID_DIR = str(raw_dir("UA", "ASO", "Play Console", code=PROJECT))
FILTERED_DIR = str(raw_dir("_filtered", code=PROJECT))

# ── Channel aliases ────────────────────────────────────────────────────────────
CHANNEL_MAP = {
    "gg": "google ads", "google": "google ads",
    "fb": "facebook ads", "meta": "facebook ads", "facebook": "facebook ads",
    "asa": "apple search ads", "apple": "apple search ads",
    "tiktok": "tiktok ads",
}

# ── ASO: iOS market mapping (French country names in App Store Connect export) ─
# Tên cột trong export App Store Connect (tiếng Pháp) — đọc registry, đảo chiều map.
IOS_MARKET_FR = {code: name for name, code in asc_name_map().items()}

# ── ASO: iOS metric name mapping (French → English) ───────────────────────────
IOS_METRIC_EN = {
    "Impressions": "Impression",
    "Nombre total de téléchargements": "Install",
    "Vues page produit": "PPV",
}

# ── ASO: Android dimension type aliases ────────────────────────────────────────
ANDROID_DIM_MAP = {
    "keyword": "Keyword", "kw": "Keyword",
    "utm": "UTM",
    "traffictype": "TrafficType", "traffic": "TrafficType",
    "store": "Store", "market": "Store",
}


def parse_period(period_str):
    """Parse period string → (start_date, end_date) inclusive."""
    # Range: 2025-03:2025-06
    if ":" in period_str:
        parts = period_str.split(":")
        start = parse_period(parts[0])[0]
        end = parse_period(parts[1])[1]
        return start, end

    # Quarter: 2025-Q1
    if "Q" in period_str.upper():
        year, q = period_str.upper().split("-Q") if "-Q" in period_str.upper() else period_str.upper().split("Q")
        year = int(year)
        q = int(q)
        quarter_starts = {1: 1, 2: 4, 3: 7, 4: 10}
        quarter_ends = {1: 3, 2: 6, 3: 9, 4: 12}
        start = datetime(year, quarter_starts[q], 1)
        end_month = quarter_ends[q]
        if end_month == 12:
            end = datetime(year + 1, 1, 1) - pd.Timedelta(days=1)
        else:
            end = datetime(year, end_month + 1, 1) - pd.Timedelta(days=1)
        return start, end

    # Year: 2025
    if len(period_str) == 4:
        year = int(period_str)
        return datetime(year, 1, 1), datetime(year, 12, 31)

    # Month: 2025-03
    parts = period_str.split("-")
    year, month = int(parts[0]), int(parts[1])
    start = datetime(year, month, 1)
    if month == 12:
        end = datetime(year + 1, 1, 1) - pd.Timedelta(days=1)
    else:
        end = datetime(year, month + 1, 1) - pd.Timedelta(days=1)
    return start, end


def filter_paid_ads(start, end, market=None, channel=None):
    """Filter file gộp paid ads của sản phẩm.

    Đọc tên MỚI (có mã sản phẩm) trước; chưa có thì lùi về tên cũ để không chết trong kỳ
    chuyển tiếp. Cả hai đều thiếu thì báo lỗi kèm CẢ HAI đường dẫn — im lặng trả rỗng ở
    cổng đọc bắt buộc là cách nhanh nhất sinh ra "Data Gap giả".
    """
    path = PAID_ADS_PATH if os.path.exists(PAID_ADS_PATH) else PAID_ADS_PATH_LEGACY
    if not os.path.exists(path):
        print(f"Không thấy file gộp paid ads. Đã tìm:\n  - {PAID_ADS_PATH}\n  - {PAID_ADS_PATH_LEGACY}\n"
              f"Chạy `python scripts/clean_paid_ads.py` để dựng lại.")
        sys.exit(1)
    print(f"Reading: {path}")
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"])
    total = len(df)

    mask = (df["date"] >= start) & (df["date"] <= end)
    if market:
        mask &= df["country_code"].str.upper() == market.upper()
    if channel:
        ch = CHANNEL_MAP.get(channel.lower(), channel.lower())
        mask &= df["channel"].str.lower() == ch

    return df[mask], total


def _read_tabsep(path):
    """Đọc CSV tab-sep của bản xuất market share.

    Ba dạng đã gặp trong cùng một thư mục: UTF-16 có BOM, UTF-16LE KHÔNG BOM, và UTF-8.
    Ghim cứng một encoding làm cả nhánh phân tích thị phần văng lỗi khi nguồn đổi (đã xảy
    ra thật: "UTF-16 stream does not start with BOM").

    Thứ tự thử có chủ ý: UTF-16 trước UTF-8, vì file UTF-16LE đọc bằng UTF-8 **không văng
    lỗi** mà trả về bảng rác (cột `U`, `Unnamed: 1`...) — sai mà không crash. Vì vậy phải
    kiểm cả tính hợp lệ của tiêu đề, không chỉ dựa vào việc đọc không lỗi.
    """
    last = None
    for enc in ("utf-16", "utf-16-le", "utf-8-sig", "utf-8"):
        try:
            df = pd.read_csv(path, sep="\t", encoding=enc)
        except (UnicodeError, UnicodeDecodeError) as exc:
            last = exc
            continue
        except Exception as exc:
            last = exc
            continue
        unnamed = sum(1 for c in df.columns if str(c).startswith("Unnamed"))
        if unnamed <= max(1, len(df.columns) // 4):
            return df
        last = RuntimeError(f"đọc bằng {enc} ra bảng rác ({unnamed}/{len(df.columns)} cột không tên)")
    raise RuntimeError(f"Không đọc được {os.path.basename(path)}: {last}")


def filter_market_metrics(start, end, market=None):
    """Filter file market share (tab-sep; UTF-16 hoặc UTF-8 tuỳ kỳ xuất).

    Quét MỌI năm dưới `Market Metrics/*/Market Share/` — bản cũ ghim cứng năm 2025 nên dữ
    liệu năm khác bị coi như "không có data". Tiền tố mã sản phẩm đọc từ registry.
    """
    pattern = os.path.join(MARKET_METRICS_ROOT, "*", "Market Share", f"{FP}marketMetrics_*.csv")
    files = sorted(glob.glob(pattern))
    if not files:
        print(f"No files found at: {pattern}")
        sys.exit(1)

    # If market specified, only read matching files
    if market:
        market_upper = market.upper()
        files = [f for f in files if f"_{market_upper}_" in os.path.basename(f).upper()]
        if not files:
            print(f"No files found for market: {market}")
            sys.exit(1)

    dfs = []
    total = 0
    for f in files:
        print(f"Reading: {os.path.basename(f)}")
        df = _read_tabsep(f)
        total += len(df)
        df["Date"] = pd.to_datetime(df["Date"])
        mask = (df["Date"] >= start) & (df["Date"] <= end)
        dfs.append(df[mask])

    return pd.concat(dfs, ignore_index=True), total


def filter_app_reviews(start, end, market=None):
    """Filter app_review_from_2025.csv (created_at = D/M/YYYY HH:MM:SS)."""
    print(f"Reading: {APP_REVIEWS_PATH}")
    df = pd.read_csv(APP_REVIEWS_PATH)
    df["created_at"] = pd.to_datetime(df["created_at"], format="%d/%m/%Y %H:%M:%S", dayfirst=True)
    total = len(df)

    mask = (df["created_at"] >= start) & (df["created_at"] <= end)
    if market:
        mask &= df["language"].str.lower() == market.lower()

    return df[mask], total


def parse_vn_date(date_str):
    """Parse Vietnamese date format '1 thg 1, 2025' → datetime."""
    m = re.match(r'(\d+)\s+thg\s+(\d+),\s*(\d{4})', str(date_str).strip().strip('"'))
    if m:
        return datetime(int(m.group(3)), int(m.group(2)), int(m.group(1)))
    return pd.NaT


def filter_aso_ios(start, end, market=None):
    """Filter App Store Connect CSVs. Requires --market.

    Reads all 12 iOS files (3 metrics × 4 sources), extracts the specified market's
    column, filters by date, and combines into one clean table:
    Date | Impression_StoreSearch | ... | PPV_Browse | ... | Install_WebReferrer
    """
    if not market:
        print("ERROR: --market bắt buộc cho aso_ios (ví dụ: --market JP)")
        print(f"  Hỗ trợ: {', '.join(IOS_MARKET_FR.keys())}")
        sys.exit(1)

    market_upper = market.upper()
    if market_upper not in IOS_MARKET_FR:
        print(f"ERROR: Market '{market}' không hỗ trợ. Chọn: {', '.join(IOS_MARKET_FR.keys())}")
        sys.exit(1)

    country_fr = IOS_MARKET_FR[market_upper]
    results = {}
    total = 0

    for metric_folder in ["Impression", "Install", "ProductPageView"]:
        folder_path = os.path.join(ASO_IOS_DIR, metric_folder)
        if not os.path.isdir(folder_path):
            continue

        for filepath in sorted(glob.glob(os.path.join(folder_path, "*.csv"))):
            fname = os.path.basename(filepath)
            print(f"  Reading: {metric_folder}/{fname}")

            # Parse source from filename: Impression_iOS_StoreSearch_2025_Q1-2026.csv → StoreSearch
            parts = fname.replace(".csv", "").split("_")
            source = parts[2]

            # Read CSV (skip 5 metadata rows)
            df = pd.read_csv(filepath, skiprows=5)
            total += len(df)

            df["Date"] = pd.to_datetime(df["Date"], format="%d/%m/%Y")
            mask = (df["Date"] >= start) & (df["Date"] <= end)
            df = df[mask]

            # Find this market's column
            country_cols = [c for c in df.columns if country_fr in c]
            if not country_cols:
                continue

            col = country_cols[0]
            metric_fr = col.split(" - ")[0].strip()
            metric_en = IOS_METRIC_EN.get(metric_fr, metric_fr)
            col_name = f"{metric_en}_{source}"

            results[col_name] = df[["Date", col]].rename(columns={col: col_name})

    if not results:
        print("Không tìm thấy data!")
        sys.exit(1)

    # Merge all DataFrames on Date
    combined = None
    for col_name, df in results.items():
        if combined is None:
            combined = df
        else:
            combined = combined.merge(df, on="Date", how="outer")

    combined = combined.sort_values("Date").reset_index(drop=True)
    return combined, total


def filter_aso_android(start, end, market=None, dim_type=None):
    """Filter Play Console Daily CSVs.

    Reads Daily files (skip Total — no time series), parses Vietnamese dates,
    standardizes column names, and combines with metadata (_Type, _Dimension).
    """
    # Determine which folders to scan
    if dim_type:
        dim_key = dim_type.lower()
        if dim_key not in ANDROID_DIM_MAP:
            print(f"ERROR: Type '{dim_type}' không hỗ trợ. Chọn: keyword, utm, traffictype, store")
            sys.exit(1)
        scan_folders = [ANDROID_DIM_MAP[dim_key]]
    else:
        scan_folders = ["Keyword", "UTM", "TrafficType", "Store"]

    results = []
    total = 0

    for folder_name in scan_folders:
        folder_path = os.path.join(ASO_ANDROID_DIR, folder_name)
        if not os.path.isdir(folder_path):
            continue

        # Only Daily files (Total files have no date column)
        files = sorted(glob.glob(os.path.join(folder_path, "*_Daily_*.csv")))

        # Filter by market if specified
        if market:
            market_upper = market.upper()
            files = [f for f in files if f"_{market_upper}_" in os.path.basename(f)]

        for filepath in files:
            fname = os.path.basename(filepath)
            print(f"  Reading: {folder_name}/{fname}")

            df = pd.read_csv(filepath, dtype=str)
            total += len(df)

            # Parse Vietnamese dates from first column
            date_col_name = df.columns[0]
            df["_date"] = df[date_col_name].apply(parse_vn_date)
            mask = (df["_date"] >= start) & (df["_date"] <= end)
            df = df[mask]

            if df.empty:
                continue

            # Standardize column names
            rename = {}
            for col in df.columns:
                if col in ("_date", date_col_name):
                    continue
                if "Số lượng khách truy cập" in col:
                    rename[col] = "Visitors"
                elif "Số lượt thu nạp" in col:
                    rename[col] = "Installs"
                elif "trung bình" in col and "Tỷ lệ" in col:
                    rename[col] = "CR_Peer_Avg"
                elif "Phân vị thứ 25" in col:
                    rename[col] = "CR_P25"
                elif "Phân vị thứ 75" in col:
                    rename[col] = "CR_P75"
                elif "Tỷ lệ chuyển đổi" in col:
                    rename[col] = "CR"
                elif col.startswith("Ghi ch"):
                    rename[col] = "Notes"

            df = df.rename(columns=rename)
            df[date_col_name] = df["_date"].dt.strftime("%Y-%m-%d")
            df = df.drop(columns=["_date"])
            if date_col_name != "Date":
                df = df.rename(columns={date_col_name: "Date"})

            # Extract dimension value from filename
            fname_base = fname.replace(".csv", "")
            if folder_name == "TrafficType":
                m = re.match(r'PPV\+Install_Adr_(.+?)_Daily_', fname_base)
            elif folder_name == "Keyword":
                m = re.match(r'PPV\+Install_Adr_KW_(.+?)_Daily_', fname_base)
            elif folder_name == "Store":
                m = re.match(r'PPV\+Install_Adr_Store_(.+?)_Daily_', fname_base)
            elif folder_name == "UTM":
                m = re.match(r'PPV\+Install_Adr_UTM_(.+?)_Daily_', fname_base)
            else:
                m = None
            dim_val = m.group(1) if m else "?"

            df["_Type"] = folder_name
            df["_Dimension"] = dim_val

            # Reorder columns
            front = ["Date", "_Type", "_Dimension"]
            rest = [c for c in df.columns if c not in front]
            df = df[front + rest]

            results.append(df)

    if not results:
        print("Không tìm thấy file phù hợp!")
        sys.exit(1)

    combined = pd.concat(results, ignore_index=True)
    combined = combined.sort_values(["_Type", "_Dimension", "Date"]).reset_index(drop=True)
    return combined, total


def make_output_path(data_type, period_str, market, channel, dim_type=None):
    """Generate output filename."""
    parts = [data_type, period_str.replace(":", "_to_")]
    if market:
        parts.append(market.upper())
    if channel:
        parts.append(channel.lower())
    if dim_type:
        parts.append(dim_type.lower())
    filename = "_".join(parts) + ".csv"
    return os.path.join(FILTERED_DIR, filename)


def main():
    parser = argparse.ArgumentParser(description="Filter data lớn theo period")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("data_type", choices=[
        "paid_ads", "market_metrics", "app_reviews", "aso_ios", "aso_android"
    ])
    parser.add_argument("period", help="2025-03, 2025-Q1, 2025-03:2025-06, 2025")
    parser.add_argument("--market", help="Filter theo market (JP, VN, TW, ID, US...)")
    parser.add_argument("--channel", help="Filter theo channel — paid_ads only (gg, fb, asa, tiktok)")
    parser.add_argument("--type", dest="dim_type", help="Filter theo dimension — aso_android only (keyword, utm, traffictype, store)")
    parser.add_argument("--out", help="Custom output path")
    args = parser.parse_args()

    start, end = parse_period(args.period)
    print(f"\n{'='*60}")
    print(f"  Filter: {args.data_type}")
    print(f"  Period: {start.strftime('%Y-%m-%d')} -> {end.strftime('%Y-%m-%d')}")
    if args.market:
        print(f"  Market: {args.market.upper()}")
    if args.channel:
        print(f"  Channel: {args.channel}")
    if args.dim_type:
        print(f"  Type:   {args.dim_type}")
    print(f"{'='*60}\n")

    # Filter
    if args.data_type == "paid_ads":
        filtered, total = filter_paid_ads(start, end, args.market, args.channel)
    elif args.data_type == "market_metrics":
        filtered, total = filter_market_metrics(start, end, args.market)
    elif args.data_type == "app_reviews":
        filtered, total = filter_app_reviews(start, end, args.market)
    elif args.data_type == "aso_ios":
        filtered, total = filter_aso_ios(start, end, args.market)
    elif args.data_type == "aso_android":
        filtered, total = filter_aso_android(start, end, args.market, args.dim_type)

    # Output
    if args.out:
        out_path = args.out
    else:
        os.makedirs(FILTERED_DIR, exist_ok=True)
        out_path = make_output_path(args.data_type, args.period, args.market, args.channel, args.dim_type)

    filtered.to_csv(out_path, index=False)
    size_kb = os.path.getsize(out_path) / 1024

    # Summary
    print(f"\n{'='*60}")
    print(f"  [OK] Output: {out_path}")
    print(f"  [OK] Rows:   {len(filtered):,} / {total:,} ({len(filtered)/total*100:.1f}%)")
    print(f"  [OK] Size:   {size_kb:.0f} KB")
    print(f"  [OK] Token uoc tinh: ~{int(size_kb * 0.25 * 1000):,} tokens")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
