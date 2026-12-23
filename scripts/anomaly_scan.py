"""Anomaly scan for BM daily metrics — detect institutional purchases / system spikes.

Usage:
    python scripts/anomaly_scan.py [--year 2025] [--metric User_Organic] [--threshold 5]

Output: list of anomaly days per market × platform, with suggested adjustment value.

Exit code: 0 = đã quét được ít nhất một ô (dù ra 0 hay ra nhiều bất thường);
           2 = KHÔNG quét được ô nào (sản phẩm chưa có nguồn) — đừng đọc là "sạch".

Why: YoY analysis can be distorted by single-day spikes (institutional purchases,
system anomalies). This script flags them before analysis so baselines can be cleaned.

CỬA SỔ QUÉT — vì sao phải đi qua bộ giải file dùng chung:
Bản trước khoá cứng `..._Q1_2026.csv` cho năm 2026, nên `--year 2026` chỉ đọc T1–T3 mà vẫn
in "Đã quét 22/22 ô có dữ liệu" — cổng chống-vùng-mù tự khai "đủ" trên lát bằng 1/3 năm.
Cửa sổ hẹp còn làm lệch MEDIAN nên sai theo HAI chiều: đo lại một ô TH/iOS, median Q1-only
= 4 → 3 "bất thường"; median cả năm = 7 → 0 (ba dòng đó là dương tính giả). Nay dùng thẳng
`find_bm_files` của extract_bm_period, giữ đúng hai bẫy đã đo:
  * file cả-năm THẮNG file quý (năm 2025 có ĐỒNG THỜI file cả-năm 365 dòng và 957 file quý
    → gom cả hai là cộng trùng nguyên năm, median vỡ);
  * mỗi quý resolve theo STEM, không glob (có cặp `.csv`/`.xlsx` cùng stem, số dòng khác
    nhau: một ô US·Adr·Q1·2026 là 90 dòng ở .csv và 92 dòng ở .xlsx → glob đọc hai lần).

Known examples:
- JP iOS 2025-03-04: User Organic 10,389 (48× median) = institutional bulk download
- US iOS 2025-03-31, 2025-12-31, ...: smaller spikes
"""
import argparse
import re
import sys

import pandas as pd

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
from registry import market_codes, asc_name_map, platform_codes  # noqa: E402
from product import focus, raw_dir  # noqa: E402
# Dùng LẠI bộ giải file của engine phân rã, không chép tay: hai bộ giải cùng cây file mà
# trôi khỏi nhau thì có ngày một bên đọc thiếu quý và bên kia vẫn báo "đủ".
from extract_bm_period import find_bm_files  # noqa: E402

# Giữ nguyên thứ tự cũ (view "anomaly").
MARKETS = market_codes(view="anomaly")
# Danh sách nền tảng lấy từ nguồn duy nhất (scripts/registry.py), view "read" = ĐỌC DỮ LIỆU.
# Bản gõ cứng cũ là ["iOS", "Adr"]: thiếu hẳn Web — mà Web là nền tảng CHIẾM PHẦN LỚN doanh
# thu ở vài thị trường (đo MJ·VN·Q4/2025: Web 336.394.954 trên tổng 441.576.738 = 76%), nên
# mọi spike bên Web chưa từng bị soi, và baseline "sạch" của YoY vẫn có thể còn nguyên đợt
# mua gom. View "read" còn quét cả rổ 'NA' (dòng nguồn không gắn nền tảng).
PLATFORMS = platform_codes(view="read")
# Qua bộ giải phạm vi sản phẩm (scripts/product.py). Bẫy cũ của engine này: không thấy
# file thì bỏ qua ô market × platform đó KHÔNG một dòng cảnh báo, nên đọc sai thư mục là
# mất cả nhánh dữ liệu mà bảng vẫn ra "0 bất thường" y như một baseline sạch. Nay main()
# đếm số ô quét được và tách hẳn "chưa có nguồn" (mã thoát 2) khỏi "có nguồn, sạch" (0).
PROJECT = focus()
BM_ROOT = raw_dir("Business Metrics", code=PROJECT)

# Metric column name mapping (must match BM columns exactly)
METRIC_COLS = {
    "User_Organic": "User Organic",
    "User_Ads": "User Ads",
    "User_Total": "User tổng",
    "NU": "New User Tổng",
    "RU": "Returning User",
}


def bm_paths(market: str, platform: str, year: int) -> list:
    """MỌI file BM của một ô thị trường × nền tảng trong năm (không còn khoá cứng theo năm)."""
    return find_bm_files(market, platform, year)


def _quarters(paths: list) -> list:
    """Số quý gộp được, đọc từ tên file. File cả-năm → rỗng (không phải lát quý)."""
    qs = []
    for p in paths:
        m = re.search(r"_Q([1-4])_", p.name)
        if m:
            qs.append(int(m.group(1)))
    return sorted(set(qs))


def load_bm(market: str, platform: str, year: int) -> tuple:
    """Gộp mọi lát của ô thành MỘT chuỗi ngày. Trả (df, thông tin độ phủ); thiếu file → (None, {})."""
    paths = bm_paths(market, platform, year)
    if not paths:
        return None, {}
    frames = []
    for p in paths:
        d = pd.read_excel(p) if p.suffix == ".xlsx" else pd.read_csv(p)
        frames.append(d)
    df = pd.concat(frames, ignore_index=True)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"]).sort_values("Date")
    # BusMetrics RESTATE kỳ gần: một ngày có thể xuất hiện ở hai lát. `keep="last"` chỉ đúng
    # KHI danh sách file đã sắp Q1→Q4, và find_bm_files trả đúng thứ tự đó.
    dup = int(len(df) - df["Date"].nunique())
    df = df.drop_duplicates(subset=["Date"], keep="last").reset_index(drop=True)
    qs = _quarters(paths)
    info = {
        "files": len(paths),
        "quarters": qs,
        # Tập quý THỦNG GIỮA (có Q2, thiếu Q3) — trước đây không có kiểm tra nào bắt ca này.
        "gap": bool(qs) and (max(qs) - min(qs) + 1) != len(qs),
        "first": df["Date"].min(),
        "last": df["Date"].max(),
        "dups": dup,
    }
    return df, info


def scan_market_metric(
    df: pd.DataFrame, metric_col: str, threshold: float = 5.0
) -> list[dict]:
    if metric_col not in df.columns:
        return []
    series = df[metric_col].dropna()
    if len(series) == 0:
        return []
    median = series.median()
    if median == 0:
        return []
    anomalies = df[df[metric_col] > threshold * median].copy()
    results = []
    for _, row in anomalies.iterrows():
        ratio = row[metric_col] / median
        suggested_adj = int(row[metric_col] - median)
        results.append({
            "date": row["Date"].strftime("%Y-%m-%d"),
            "value": int(row[metric_col]),
            "median": int(median),
            "ratio": round(ratio, 1),
            "suggested_adj": suggested_adj,
        })
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--year", type=int, default=2025, help="Year to scan (default 2025)")
    parser.add_argument("--metric", default="User_Organic", help="Metric to scan (User_Organic, User_Ads, NU, RU, User_Total)")
    parser.add_argument("--threshold", type=float, default=5.0, help="Median multiplier threshold (default 5×)")
    parser.add_argument("--platform", default="all",
                        help=f"{' | '.join(PLATFORMS)} | all (mặc định)")
    args = parser.parse_args()

    if args.metric not in METRIC_COLS:
        print(f"Unknown metric: {args.metric}. Options: {list(METRIC_COLS)}", file=sys.stderr)
        sys.exit(1)

    col = METRIC_COLS[args.metric]
    platforms = PLATFORMS if args.platform == "all" else [args.platform]

    print(f"Anomaly Scan — {args.metric} ({col}) | Year {args.year} | Threshold >{args.threshold}× median")
    print("=" * 80)
    print(f"{'Market':<6} {'Platform':<4} {'Date':<12} {'Value':>9} {'Median':>7} {'Ratio':>6} {'SuggestAdj':>10}")
    print("-" * 80)

    # Phân biệt ba tình huống vốn trước đây in ra GIỐNG HỆT nhau ("0 bất thường", rc=0):
    #   (a) không có file nào    → chưa có nguồn, KHÔNG kết luận được gì
    #   (b) có file, thiếu cột   → nguồn có nhưng không chứa chỉ số đang hỏi
    #   (c) có file, quét sạch   → kết luận thật: 0 bất thường
    total_anomalies = 0
    scanned, missing, no_metric, absent_bucket = [], [], [], []
    infos, gaps = [], []
    # Rổ ngoài danh sách TRÌNH BÀY ('NA' = dòng nguồn không gắn nền tảng) VẮNG là chuyện
    # thường — phần lớn sản phẩm không có file nào. Kể nó vào "thiếu file" là bơm 11 ô giả
    # vào đúng cái tín hiệu dùng để phát hiện thiếu thật (đo MA 2025: "33/44 ô", 11 ô kia
    # toàn là NA). Vắng thì bỏ khỏi mẫu số; CÓ file thì vẫn quét bình thường.
    expected = set(platform_codes(view="display"))
    for market in MARKETS:
        for platform in platforms:
            cell = f"{market}/{platform}"
            df, info = load_bm(market, platform, args.year)
            if df is None:
                (missing if platform in expected else absent_bucket).append(cell)
                continue
            if col not in df.columns:
                no_metric.append(cell)
                continue
            scanned.append(cell)
            infos.append(info)
            if info.get("gap"):
                gaps.append(f"{cell} (quý có: {','.join('Q'+str(q) for q in info['quarters'])})")
            for a in scan_market_metric(df, col, threshold=args.threshold):
                print(f"{market:<6} {platform:<4} {a['date']:<12} {a['value']:>9,} {a['median']:>7,} {a['ratio']:>5.1f}× {a['suggested_adj']:>10,}")
                total_anomalies += 1

    print("-" * 80)
    cells = len(MARKETS) * len(platforms) - len(absent_bucket)
    if not scanned:
        print(f"CHƯA CÓ NGUỒN — không quét được ô nào cho sản phẩm {PROJECT}, năm {args.year}.")
        print(f"  Đã tìm {len(MARKETS) * len(platforms)} ô ({len(MARKETS)} thị trường × "
              f"{len(platforms)} nền tảng) trong {BM_ROOT}")
        print(f"  Thiếu file: {len(missing)} ô"
              + (f" | có file nhưng không có cột '{col}': {len(no_metric)} ô" if no_metric else ""))
        print("  Đây KHÔNG phải kết luận '0 bất thường' — chưa có gì để quét, đừng dùng làm baseline sạch.")
        print(f"  -> gọi skill extractor {{source: 'busmetrics', project: '{PROJECT}'}} rồi chạy lại.")
        return 2

    print(f"Đã quét {len(scanned)}/{cells} ô có dữ liệu"
          + (f" | thiếu file: {len(missing)} ô" if missing else "")
          + (f" | không có cột '{col}': {len(no_metric)} ô" if no_metric else ""))
    # "22/22 ô" một mình KHÔNG nói được cửa sổ rộng bao nhiêu — đó là cách một cổng
    # chống-vùng-mù tự khai "đủ" trên lát bằng 1/3 năm. In khoảng ngày THỰC đã đọc.
    first = min(i["first"] for i in infos)
    last = max(i["last"] for i in infos)
    qsets = {tuple(i["quarters"]) for i in infos}
    if qsets == {()}:
        lat = "lát cả-năm"
    elif len(qsets) == 1:
        qs = next(iter(qsets))
        lat = f"{len(qs)} quý ({','.join('Q' + str(q) for q in qs)})"
    else:
        lat = f"lát không đồng nhất giữa các ô ({len(qsets)} kiểu)"
    print(f"  Cửa sổ thực đã đọc: {first.date()} → {last.date()} | {lat}"
          + (f" | ngày trùng đã khử: {sum(i['dups'] for i in infos)}"
             if any(i["dups"] for i in infos) else ""))
    if gaps:
        print(f"  ⚠️  THỦNG GIỮA — thiếu quý ở {len(gaps)} ô, median lệch: {', '.join(gaps)}")
    if missing:
        print(f"  Ô thiếu file (không kết luận được): {', '.join(missing)}")
    if no_metric:
        print(f"  Ô có file nhưng thiếu cột '{col}': {', '.join(no_metric)}")
    print(f"Total anomalies found: {total_anomalies}")

    if total_anomalies > 0:
        print()
        print("RECOMMENDATION:")
        print("1. Investigate each anomaly — check Apple Business Manager / VPP history for institutional dumps.")
        print("2. Before YoY analysis, subtract 'SuggestAdj' from the baseline year total for that market+platform.")
        print("3. Document adjustment in report header: 'T3/{baseline_year} clean (excluded institutional X on DATE)'.")
        print("4. Read `knowledge-base/data-notes/pre-analysis-checklist.md` Step 3 for full protocol.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
