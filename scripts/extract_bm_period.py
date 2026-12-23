"""
extract_bm_period.py — Extract aggregate Business Metrics cho 1 period (market × platform).

Output **TẤT CẢ 32 columns** của BM (không chọn subset) → loại bỏ risk bỏ sót ME columns
như đã xảy ra phiên 18/04/2026.

Tự động:
- Tìm đúng file BM theo market + platform + year (handle 2025 full-year vs 2026 Q1)
- Handle cross-year period (e.g., 2025-11:2026-02 → đọc 2 file, concat, filter)
- Prefer CSV từ `Raw Data/_csv/` mirror nếu có (faster, no openpyxl warnings); fallback xlsx
- Compute derived metrics: Me/Re, CPI Ads, ARPPU (sum-aggregate formula)
- Output: markdown table (default) hoặc CSV hoặc JSON

CHI PHÍ CHUNG CẤP THỊ TRƯỜNG — đọc kỹ trước khi cộng số:
`ME Booking` · `ME Branding` · `ME Tool` · `Lương NS` KHÔNG còn nằm trong file thị trường ×
nền tảng. Nguồn xuất chúng lặp nguyên giá trên cả ba nền tảng nên bộ kéo tách sang
`{PROJECT}_busMetrics_Overhead_{năm}.csv`; cột trong file nền tảng cố ý để TRỐNG. Vì vậy:
  * `ME tổng` theo nền tảng = phần quảng cáo (Ads Install + Ads Non-Install + Thuế);
  * ô chi phí chung ở bảng nền tảng in `— (cấp thị trường)`, KHÔNG in `0` (số 0 đọc thành
    "đo được bằng 0" — đúng lớp lỗi đã làm mọi báo cáo mất 20–38% chi phí mà không ai thấy);
  * `--with-overhead` (tự bật khi `--all-platforms`) in thêm khối chi phí chung của thị
    trường + `Me/Re combined` = (Σ ME tổng các nền tảng + Booking + Branding) / Σ Re.
    Cộng chi phí chung vào TỪNG nền tảng là nhân ba — tuyệt đối không làm.

Cách dùng:
    python scripts/extract_bm_period.py --market JP --platform iOS --period 2026-01:2026-02
    python scripts/extract_bm_period.py --market VN --platform Adr --period 2025-Q4
    python scripts/extract_bm_period.py --market JP --period 2026-01 --format csv
    python scripts/extract_bm_period.py --all-markets --all-platforms --period 2026-01:2026-02
    python scripts/extract_bm_period.py --market JP --all-platforms --period 2026-07  # + chi phí chung

Period formats: 2026-01 | 2026-Q1 | 2026 | 2025-11:2026-02 (range cross-year OK)
Markets: JP | VN | TW | ID | US | Other | Total
Platforms: đọc từ registry (`platform_codes`) — `--all-platforms` còn phân giải TỪ ĐĨA.

`--all-platforms` KHÔNG chạy theo hằng số: với mỗi thị trường, nó đọc tên file thật trong
`Business Metrics/{năm}/` rồi lấy đúng những nền tảng CÓ file. Vì sao (đo 26/08/2026): bộ
kéo Power BI ghi cả rổ `NA` (dòng nguồn không gắn nền tảng) nhưng danh sách gõ cứng chỉ có
iOS/Adr/Web, nên 1.849.610 VND trong 4 file `_NA_` không lệnh nào cộng vào — lát TS Q3/2026
ra 2.112.839 trong khi đĩa có 2.412.839. Phân giải từ đĩa vừa đọc được rổ đó, vừa tự nhận
nền tảng MỚI nguồn phát ra sau này, vừa hết 24 cảnh báo giả cho tổ hợp không tồn tại.
"""

import argparse
import os
import re
import sys
import warnings
from datetime import datetime
from pathlib import Path

warnings.filterwarnings("ignore")

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

import pandas as pd

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
from registry import (  # noqa: E402
    PLATFORM_UNASSIGNED,
    asc_name_map,
    market_codes,
    platform_codes,
)
from product import file_prefix, focus, raw_dir  # noqa: E402
from lib.overhead import (  # noqa: E402
    MARKET_LEVEL_COLS,
    OVERHEAD_COLS,
    load_overhead_years,
    overhead_totals,
    unmapped_markets,
)

# Đường dẫn + tiền tố tên file đi qua bộ giải phạm vi sản phẩm (scripts/product.py):
# gõ cứng "Raw Data/..." và "MA_" nghĩa là sản phẩm thứ hai sẽ đọc đúng file của sản
# phẩm thứ nhất mà không có cảnh báo nào.
PROJECT = focus()
BM_DIR = raw_dir("Business Metrics", code=PROJECT)
CSV_MIRROR = raw_dir("_csv", "Business Metrics", code=PROJECT)
FP = file_prefix(PROJECT)

# Giữ nguyên thứ tự cũ (view "bm_period") — đổi thứ tự là lệch cột mọi báo cáo so kỳ.
# View này CÓ nhóm gộp Other/Total, đúng như bản cũ.
MARKETS = market_codes(view="bm_period")
# Hai danh sách, hai nghĩa (nguồn duy nhất: scripts/registry.py — xem khối "nền tảng" ở đó):
#   PLATFORMS      = TRÌNH BÀY  → nhãn, thứ tự cột, phép kiểm "đã đủ cả ba nền tảng chưa".
#   PLATFORMS_READ = ĐỌC        → danh sách được phép mở file, gồm cả rổ chưa phân loại 'NA'.
# Gõ cứng lại ở đây là dựng lại đúng khoảng trống 1.849.610 VND vừa bịt.
PLATFORMS = platform_codes(view="display")
PLATFORMS_READ = platform_codes(view="read")
# Nhãn cho ô mà NGUỒN không tách theo nền tảng (nhóm 'Total'): một bảng đã gồm cả ba nền tảng.
ALL_PLATFORMS_LABEL = f"(cả {'/'.join(PLATFORMS)})"

# Tên file BM tách theo nền tảng: `{tiền tố}busMetrics_{thị trường}_{nền tảng}[_Q#]_{năm}`.
# Bắt hai token nên KHÔNG khớp `..._Overhead_{năm}` và `..._Total_{năm}` (một token) — đúng
# ý: hai file đó không mang nền tảng, và nhóm 'Total' đã có nhánh riêng ở find_bm_files.
_BM_STEM_RE = re.compile(
    r"^" + re.escape(FP) + r"busMetrics_(?P<market>[A-Za-z]+)_(?P<platform>[A-Za-z0-9]+)"
    r"(?:_Q(?P<quarter>[1-4]))?_(?P<year>\d{4})\.(?:csv|xlsx)$")

# Column order (match BM xlsx structure)
BM_COLUMNS = [
    "Date", "Re", "IAP", "Admob", "Mobile", "Web", "Số đơn", "ARPU", "ARPPU",
    "%CR_Tổng", "%CR_NU", "%CR_FO", "FO", "User tổng", "New User Tổng",
    "Returning User", "User Ads", "User Organic", "ME tổng", "CPI tổng",
    "CPI Ads", "ME Ads Install", "ME Ads Non-Install", "ME Booking",
    "ME Branding", "ME Tool", "Lương NS", "Thuế", "Me/Re", "CAC",
    "LTV/CAC", "LTV/CAC NoAdmob",
]

SUM_COLUMNS = [  # Columns to sum (volume metrics)
    "Re", "IAP", "Admob", "Mobile", "Web", "Số đơn", "FO", "User tổng",
    "New User Tổng", "Returning User", "User Ads", "User Organic",
    "ME tổng", "ME Ads Install", "ME Ads Non-Install", "ME Booking",
    "ME Branding", "ME Tool", "Lương NS", "Thuế",
]

# Derived metrics (computed from sums, KHÔNG average daily rates)
DERIVED_COLUMNS = ["Me/Re", "CPI tổng", "CPI Ads", "ARPU", "ARPPU", "%CR_Tổng"]


def parse_period(period_str: str) -> tuple[datetime, datetime]:
    """Parse period string → (start, end) inclusive. Reuse logic từ filter_data.py."""
    if ":" in period_str:
        parts = period_str.split(":")
        start = parse_period(parts[0])[0]
        end = parse_period(parts[1])[1]
        return start, end

    s = period_str.upper()
    if "Q" in s:
        year_part, q_part = s.split("-Q") if "-Q" in s else s.split("Q")
        year = int(year_part)
        q = int(q_part)
        starts = {1: 1, 2: 4, 3: 7, 4: 10}
        ends = {1: 3, 2: 6, 3: 9, 4: 12}
        start = datetime(year, starts[q], 1)
        em = ends[q]
        end = datetime(year + (1 if em == 12 else 0), 1 if em == 12 else em + 1, 1) - pd.Timedelta(days=1)
        return start, end

    if len(period_str) == 4:
        year = int(period_str)
        return datetime(year, 1, 1), datetime(year, 12, 31)

    parts = period_str.split("-")
    year, month = int(parts[0]), int(parts[1])
    start = datetime(year, month, 1)
    end = datetime(year + (1 if month == 12 else 0), 1 if month == 12 else month + 1, 1) - pd.Timedelta(days=1)
    return start, end


def _resolve_stem(stem: str, year: int) -> Path | None:
    """Trả path cho 1 stem (prefer CSV in-place → CSV mirror → xlsx)."""
    csv = BM_DIR / str(year) / f"{stem}.csv"
    if csv.exists():
        return csv
    csv_mirror = CSV_MIRROR / str(year) / f"{stem}.csv"
    if csv_mirror.exists():
        return csv_mirror
    xlsx = BM_DIR / str(year) / f"{stem}.xlsx"
    if xlsx.exists():
        return xlsx
    return None


def find_bm_files(market: str, platform: str, year: int, warns: list | None = None) -> list[Path]:
    """Tìm TẤT CẢ file BM cho market/platform/year (concat sau).

    - Nếu có file full-year `{mã}_busMetrics_{m}_{p}_{year}` → dùng riêng nó (2025).
      Ưu tiên này là BẮT BUỘC, không phải tối ưu: năm nào có CẢ file cả-năm LẪN file quý thì
      gom cả hai là cộng trùng nguyên năm (đo trên đĩa: 957 file quý năm 2025 nằm cạnh file
      cả-năm 365 dòng).
    - Ngược lại gom mọi file quý `_Q1.._Q4_{year}` tồn tại (2026 monthly export theo quý),
      theo thứ tự quý TĂNG DẦN — mỗi quý resolve theo STEM (một file cho mỗi stem) chứ không
      glob, vì có cặp `.csv`/`.xlsx` cùng stem với số dòng khác nhau.

    `warns` (tuỳ chọn): danh sách để ghi cảnh báo cho người gọi in ra.
    """
    full = _resolve_stem(f"{FP}busMetrics_{market}_{platform}_{year}", year)
    if full is not None:
        return [full]
    found = []
    for q in (1, 2, 3, 4):
        p = _resolve_stem(f"{FP}busMetrics_{market}_{platform}_Q{q}_{year}", year)
        if p is not None:
            found.append(p)
    if found:
        return found

    # 'Total' = tổng mọi thị trường. Nguồn KHÔNG tách nhóm này theo nền tảng — trên đĩa chỉ
    # có `{mã}_busMetrics_Total_{năm}`, không có `..._Total_{nền tảng}_{năm}` ở bất kỳ năm
    # nào — nên trước đây `--market Total` trả RỖNG cho mọi nền tảng mà chỉ báo "không tìm
    # thấy BM file". Dùng file gộp, nhưng phải NÓI RA rằng số là tổng cả ba nền tảng.
    if market == "Total":
        whole = _resolve_stem(f"{FP}busMetrics_Total_{year}", year)
        if whole is not None:
            found = [whole]  # file cả-năm thắng (cùng bẫy cộng trùng ở trên)
        else:
            for q in (1, 2, 3, 4):
                p = _resolve_stem(f"{FP}busMetrics_Total_Q{q}_{year}", year)
                if p is not None:
                    found.append(p)
        if found and warns is not None:
            warns.append(
                f"Total {platform} {year}: nguồn không tách nhóm Total theo nền tảng — số dưới "
                f"đây là TỔNG cả {'/'.join(PLATFORMS)}, không phải riêng {platform}"
            )
    return found


def platforms_on_disk(market: str, years: list[int]) -> tuple[list[str], list[str]]:
    """Những nền tảng THỰC SỰ có file cho một thị trường × các năm đang xét.

    Trả `(danh sách nền tảng, phần ngoài danh sách trình bày)`. Thứ tự: nền tảng trình bày
    trước (giữ nguyên thứ tự cột báo cáo), rồi tới phần còn lại theo bảng chữ cái.

    Vì sao đọc từ ĐĨA chứ không từ hằng số — cả ba lý do đều đo được:
      (a) không sinh cảnh báo giả: lát TS Q3/2026 trước đây in 24 dòng "không tìm thấy BM
          file … Web" cho 12 thị trường mà sản phẩm đó vốn không có Web;
      (b) rổ `NA` (dòng nguồn không gắn nền tảng) được ĐỌC — 300.000 VND của TS Q3/2026,
          1.849.610 VND trên toàn kho tính tới 26/08/2026;
      (c) nền tảng MỚI nguồn phát ra sau này tự vào, không phải sửa mã và không rơi lặng lẽ
          thêm một lần nữa.

    Trả RỖNG cho thị trường không có file tách nền tảng nào (ví dụ nhóm 'Total', nguồn chỉ
    phát một bảng gộp) — người gọi lùi về `PLATFORMS` để nhánh 'Total' và cảnh báo cũ giữ
    nguyên hành vi.
    """
    seen: set[str] = set()
    for year in years:
        for folder in (BM_DIR / str(year), CSV_MIRROR / str(year)):
            if not folder.exists():
                continue
            for path in folder.iterdir():
                m = _BM_STEM_RE.match(path.name)
                if m and m.group("market").upper() == market.upper() and int(m.group("year")) == year:
                    seen.add(m.group("platform"))
    known = [p for p in PLATFORMS_READ if p in seen]
    extra = sorted(seen - set(PLATFORMS_READ))   # nền tảng registry CHƯA biết — vẫn phải đọc
    ordered = known + extra
    off_display = [p for p in ordered if p not in PLATFORMS]
    return ordered, off_display


def load_bm(path: Path) -> pd.DataFrame:
    if path.suffix == ".csv":
        df = pd.read_csv(path, encoding="utf-8")
    else:
        df = pd.read_excel(path)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    return df


def extract_period(market: str, platform: str, start: datetime, end: datetime) -> tuple[dict, list[str]]:
    """Extract BM aggregated cho period. Return (result_dict, warnings_list)."""
    warns = []
    years = list(range(start.year, end.year + 1))
    dfs, used = [], []
    for y in years:
        paths = find_bm_files(market, platform, y, warns)
        if not paths:
            warns.append(f"Không tìm thấy BM file cho {market} {platform} {y}")
            continue
        for path in paths:
            dfs.append(load_bm(path))
            used.append(path)

    if not dfs:
        return {}, warns + [f"Không có data cho {market} {platform}"]

    # Nguồn có tách theo nền tảng cho ô này không? File nhóm 'Total' KHÔNG tách (tên file
    # không mang token nền tảng) — nếu vẫn dán nhãn iOS/Adr/Web thì ba cột ra ba bản GIỐNG
    # HỆT nhau và ai cộng ba cột đó lại là nhân ba đúng cái lỗi vừa gỡ.
    platform_split = all(f"_{platform}_" in p.name for p in used)

    df_all = pd.concat(dfs, ignore_index=True)
    mask = (df_all["Date"] >= start) & (df_all["Date"] <= end)
    df = df_all[mask].copy()

    if df.empty:
        return {}, warns + [f"Không có row nào trong period {start.date()} → {end.date()}"]

    days = (end - start).days + 1
    actual_days = df["Date"].nunique()

    result = {
        "_market": market,
        "_platform": platform if platform_split else ALL_PLATFORMS_LABEL,
        "_period_start": start.strftime("%Y-%m-%d"),
        "_period_end": end.strftime("%Y-%m-%d"),
        "_period_days": days,
        "_actual_days_with_data": actual_days,
    }

    for col in SUM_COLUMNS:
        if col not in df.columns:
            result[col] = None
        elif df[col].notna().sum() == 0:
            # Cột CÓ mặt nhưng TOÀN RỖNG ≠ "đo được bằng 0". `pandas.sum()` trên cột toàn NaN
            # trả 0.0, và chính số 0 đó làm `ME Booking`/`ME Branding` — nay là khoản CẤP THỊ
            # TRƯỜNG, cố ý để trống ở file nền tảng — đọc thành "chi phí chung bằng không".
            # Đo: JP·Adr·07/2026 in "ME Booking | 0" trong khi file Overhead ghi 17.170.804.
            result[col] = None
        else:
            result[col] = float(df[col].sum())

    # Derived metrics: compute từ sums (sum-aggregate formula — nhất quán với Quality Gate rule)
    re_val = result.get("Re") or 0
    admob = result.get("Admob") or 0
    orders = result.get("Số đơn") or 0
    users = result.get("User tổng") or 0
    me_tong = result.get("ME tổng") or 0
    me_ads_install = result.get("ME Ads Install") or 0
    user_ads = result.get("User Ads") or 0

    result["Me/Re"] = (me_tong / re_val) if re_val else None
    result["CPI tổng"] = (me_tong / users) if users else None
    result["CPI Ads"] = (me_ads_install / user_ads) if user_ads else None
    result["ARPU"] = (re_val / orders) if orders else None
    result["ARPPU"] = ((re_val - admob) / orders) if orders else None
    result["%CR_Tổng"] = (orders / users) if users else None

    # Daily avg for key metrics (để so sánh cross-period khác ngày)
    result["_Re_daily_avg"] = re_val / days if days else None
    result["_User_daily_avg"] = users / days if days else None
    result["_Số_đơn_daily_avg"] = orders / days if days else None
    result["_ME_daily_avg"] = me_tong / days if days else None

    return result, warns


def format_number(v, col: str) -> str:
    if v is None:
        # Ô rỗng của khoản chi phí chung phải NÓI RA nó được đo ở đâu, không chỉ "—":
        # người đọc bảng nền tảng cần biết tiền nằm ở khối cấp thị trường, chưa mất.
        return "— (cấp thị trường)" if col in OVERHEAD_COLS else "—"
    if col in {"Me/Re", "%CR_Tổng", "%CR_NU", "%CR_FO"}:
        return f"{v*100:.2f}%"
    if col in {"CPI tổng", "CPI Ads", "ARPU", "ARPPU", "CAC"}:
        return f"{v:,.0f}"
    if col.startswith("_") and "daily" in col:
        return f"{v:,.1f}"
    if isinstance(v, float) and v.is_integer():
        return f"{int(v):,}"
    if isinstance(v, (int, float)):
        return f"{v:,.0f}"
    return str(v)


def render_markdown(results: list[dict]) -> str:
    """Render thành bảng markdown side-by-side các period/market."""
    if not results:
        return "_No data_"

    # Columns to display (ordered)
    display_cols = [
        "Re", "IAP", "Admob", "Mobile", "Web",
        "Số đơn", "ARPU", "ARPPU", "%CR_Tổng",
        "FO", "User tổng", "New User Tổng", "Returning User", "User Ads", "User Organic",
        "ME tổng", "ME Ads Install", "ME Ads Non-Install", "ME Booking",
        "ME Branding", "ME Tool", "Lương NS", "Thuế",
        "Me/Re", "CPI tổng", "CPI Ads",
    ]

    headers = [f"{r['_market']} {r['_platform']} [{r['_period_start']}→{r['_period_end']}, {r['_period_days']}d]" for r in results]

    lines = ["| Metric | " + " | ".join(headers) + " |"]
    lines.append("|" + "---|" * (len(results) + 1))

    for col in display_cols:
        row = [col]
        for r in results:
            row.append(format_number(r.get(col), col))
        lines.append("| " + " | ".join(row) + " |")

    # Footer: daily avg + data coverage
    lines.append("| _Re daily avg_ | " + " | ".join(format_number(r.get("_Re_daily_avg"), "_Re_daily_avg") for r in results) + " |")
    lines.append("| _Actual days_ | " + " | ".join(str(r.get("_actual_days_with_data", "—")) for r in results) + " |")

    return "\n".join(lines)


def overhead_records(results: list[dict], start: datetime, end: datetime) -> tuple[list[dict], list[str]]:
    """Chi phí chung của từng thị trường trong kỳ + Me/Re combined.

    Một bản ghi cho mỗi THỊ TRƯỜNG (không phải mỗi nền tảng) — đó là toàn bộ lý do khối này
    tồn tại riêng. Hai luật cứng, bỏ luật nào cũng ra số sai mà không báo:

    1. `Me/Re combined` chỉ tính khi lát đang xét có ĐỦ cả ba nền tảng của thị trường. Dồn
       chi phí chung của cả thị trường lên một nền tảng rồi chia cho Re của riêng nền tảng
       đó ra số vô nghĩa (đo: JP 07/2026 ra 58,31% thay vì 24,71%).
    2. **CHỌN NGUỒN, không cộng hai nguồn.** File khuôn CŨ đã nhúng chi phí chung vào chính
       `ME tổng` của nó (đo JP·Adr·2025: ME tổng cũ 789.310.670 − mới 617.251.533 =
       172.059.137 = Booking 166.634.766 + Branding 5.424.371). Cộng thêm file Overhead vào
       những ô đó là đội đôi — trên đĩa còn đúng một ca như vậy (`{mã}_busMetrics_Total_{năm}`
       giữ khuôn cũ, Me/Re 22,66% của nó ĐÃ là số combined).
    """
    warns: list[str] = []
    years = list(range(start.year, end.year + 1))
    ov, ov_warns = load_overhead_years(PROJECT, years)
    warns.extend(ov_warns)
    if ov is None:
        return [], warns

    unmapped = unmapped_markets(ov, MARKETS)
    if unmapped:
        warns.append(
            "Chi phí chung có thị trường chưa khai trong registry (KHÔNG được cộng vào bảng "
            "nào): " + " · ".join(
                f"{m}: " + ", ".join(f"{k}={v:,.0f}" for k, v in vals.items() if v)
                for m, vals in unmapped.items())
        )

    recs = []
    for market in dict.fromkeys(r["_market"] for r in results):
        cells = [r for r in results if r["_market"] == market]
        # Nhóm 'Total' = mọi thị trường → cộng chi phí chung của TẤT CẢ thị trường.
        tot = overhead_totals(ov, market=None if market == "Total" else market,
                              start=start, end=end)
        me_platform = sum((c.get("ME tổng") or 0) for c in cells)
        re_sum = sum((c.get("Re") or 0) for c in cells)
        seen = [c["_platform"] for c in cells]
        # Ô 'Total' đã gộp cả ba nền tảng trong MỘT bảng ⇒ vẫn là độ phủ đầy đủ.
        full = set(seen) >= set(PLATFORMS) or ALL_PLATFORMS_LABEL in seen

        # Chi phí chung ĐÃ nằm trong ô thị trường (khuôn cũ) chưa? Khuôn cũ lặp nguyên giá
        # trên mọi nền tảng → khử lặp bằng MAX, tuyệt đối không sum (quy ước đã ghi sổ ở
        # .claude/rules/commands-cookbook.md).
        in_cell = {}
        for c in MARKET_LEVEL_COLS:
            vals = [cell.get(c) for cell in cells if cell.get(c) is not None]
            in_cell[c] = max(vals) if vals else None
        embedded = any(v is not None for v in in_cell.values())

        note = ""
        if embedded:
            source = "file thị trường (khuôn cũ — ME tổng đã gồm chi phí chung)"
            amounts = dict(in_cell)
            amounts.update({c: None for c in OVERHEAD_COLS if c not in amounts})
            if len(cells) > 1:
                # Nhiều ô nền tảng mà ô nào cũng nhúng chi phí chung ⇒ Σ ME tổng đã đếm khoản
                # đó len(cells) lần. Không có cách chữa từ đây; nói ra thay vì in số sạch sẽ.
                combined = None
                note = (f"{len(cells)} ô nền tảng đều nhúng chi phí chung ⇒ Σ ME tổng đếm "
                        f"khoản đó {len(cells)} lần — kéo lại BusMetrics khuôn mới trước khi dùng")
                warns.append(f"{market}: {note}")
            else:
                combined = (me_platform / re_sum) if re_sum else None
                note = "đã gồm trong Σ ME tổng, không cộng thêm"
        else:
            source = f"{FP}busMetrics_Overhead_{{năm}}.csv"
            amounts = dict(tot)
            ov_market = sum((tot.get(c) or 0) for c in MARKET_LEVEL_COLS)
            combined = ((me_platform + ov_market) / re_sum) if (re_sum and full) else None
            if not full:
                note = f"cần đủ {'/'.join(PLATFORMS)} — đang có {', '.join(seen)}"

        rec = {
            "_market": market,
            "_platform": "(chi phí chung cấp thị trường)",
            "_period_start": start.strftime("%Y-%m-%d"),
            "_period_end": end.strftime("%Y-%m-%d"),
            "_period_days": (end - start).days + 1,
            "_platforms_counted": ", ".join(seen),
            "_overhead_source": source,
            "_me_platform_sum": me_platform,
            "_re_sum": re_sum,
            "_me_re_ads_only": (me_platform / re_sum) if re_sum else None,
            "_me_re_combined": combined,
            "_me_re_combined_note": note,
        }
        rec.update(amounts)
        recs.append(rec)
    return recs, warns


def render_overhead_block(recs: list[dict]) -> str:
    if not recs:
        return ""
    headers = [f"{r['_market']} [{r['_period_start']}→{r['_period_end']}]" for r in recs]
    lines = [
        "",
        "### Chi phí chung cấp thị trường (không quy được về nền tảng)",
        "",
        "| Khoản | " + " | ".join(headers) + " |",
        "|" + "---|" * (len(recs) + 1),
    ]
    for col in OVERHEAD_COLS:
        lines.append("| " + col + " | " + " | ".join(
            (f"{r.get(col):,.0f}" if r.get(col) is not None else "—") for r in recs) + " |")
    lines.append("| Σ ME tổng (nền tảng đang xét) | " + " | ".join(
        f"{r['_me_platform_sum']:,.0f}" for r in recs) + " |")
    lines.append("| Σ Re (nền tảng đang xét) | " + " | ".join(
        f"{r['_re_sum']:,.0f}" for r in recs) + " |")
    lines.append("| Me/Re (Σ ME tổng / Σ Re) | " + " | ".join(
        (f"{r['_me_re_ads_only']*100:.2f}%" if r['_me_re_ads_only'] is not None else "—")
        for r in recs) + " |")
    lines.append("| Me/Re combined | " + " | ".join(
        (f"{r['_me_re_combined']*100:.2f}%" + (f" ({r['_me_re_combined_note']})"
                                               if r['_me_re_combined_note'] else "")
         if r['_me_re_combined'] is not None else f"— ({r['_me_re_combined_note']})")
        for r in recs) + " |")
    lines.append("| _Nguồn chi phí chung_ | " + " | ".join(
        r["_overhead_source"] for r in recs) + " |")
    lines.append("| _Nền tảng đã cộng_ | " + " | ".join(
        r["_platforms_counted"] for r in recs) + " |")
    lines += [
        "",
        "> `Me/Re combined` = (Σ ME tổng các nền tảng + ME Booking + ME Branding) / Σ Re. "
        "`ME Tool`/`Lương NS` chỉ có ở cấp công ty (nguồn dồn vào một thị trường) nên KHÔNG "
        "vào công thức này. Cộng chi phí chung vào từng nền tảng là nhân ba — đừng làm.",
    ]
    return "\n".join(lines)


def render_csv(results: list[dict]) -> str:
    if not results:
        return ""
    # Hợp NHẤT khoá của mọi bản ghi: bản ghi chi phí chung có khoá riêng
    # (`_me_re_combined`…) mà bản ghi nền tảng không có — lấy khoá của dòng đầu là mất chúng.
    cols = list(dict.fromkeys(k for r in results for k in r))
    import csv
    import io
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols)
    w.writeheader()
    for r in results:
        w.writerow({c: r.get(c, "") for c in cols})
    return buf.getvalue()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--market", help=f"Market ({'/'.join(MARKETS)}). Hoặc --all-markets.")
    ap.add_argument("--platform", help=f"Platform ({'/'.join(PLATFORMS_READ)}). "
                                       "Hoặc --all-platforms (phân giải từ đĩa).")
    ap.add_argument("--period", required=True, help="Period: 2026-01 | 2026-Q1 | 2026 | 2025-11:2026-02")
    ap.add_argument("--all-markets", action="store_true")
    ap.add_argument("--all-platforms", action="store_true")
    ap.add_argument("--with-overhead", action="store_true",
                    help="in thêm khối chi phí chung cấp thị trường + Me/Re combined "
                         "(tự bật khi --all-platforms)")
    ap.add_argument("--no-overhead", action="store_true",
                    help="tắt khối chi phí chung dù đang --all-platforms")
    ap.add_argument("--format", choices=["markdown", "csv", "json"], default="markdown")
    ap.add_argument("--out", help="Output file (default: stdout)")
    args = ap.parse_args()

    try:
        start, end = parse_period(args.period)
    except Exception as e:
        print(f"❌ Period parse error: {e}")
        sys.exit(1)

    markets = MARKETS[:-1] if args.all_markets else ([args.market] if args.market else None)
    platforms = None if args.all_platforms else ([args.platform] if args.platform else None)

    if not markets or not (args.all_platforms or platforms):
        print("❌ Cần --market + --platform, hoặc --all-markets, hoặc --all-platforms.")
        sys.exit(1)

    years = list(range(start.year, end.year + 1))
    all_results = []
    all_warns = []
    off_display: list[str] = []   # ô ngoài danh sách trình bày ĐÃ được cộng vào bảng
    seen_cells = set()
    for m in markets:
        if args.all_platforms:
            # PHÂN GIẢI TỪ ĐĨA, không từ hằng số — xem `platforms_on_disk`.
            cell_platforms, _off_disk = platforms_on_disk(m, years)
            if not cell_platforms:
                # Không có file tách nền tảng nào (nhóm 'Total', hoặc thị trường chưa kéo):
                # lùi về danh sách trình bày để nhánh 'Total' của find_bm_files và cảnh báo
                # "không tìm thấy BM file" giữ nguyên như trước.
                cell_platforms = PLATFORMS
        else:
            cell_platforms = platforms
        for p in cell_platforms:
            result, warns = extract_period(m, p, start, end)
            all_warns.extend(warns)
            if not result:
                continue
            # Ô nguồn KHÔNG tách theo nền tảng (nhóm 'Total') trả CÙNG một bảng cho cả ba
            # nền tảng. Giữ cả ba là in ba cột giống hệt nhau — mời người đọc cộng ×3.
            key = (result["_market"], result["_platform"])
            if key in seen_cells:
                continue
            seen_cells.add(key)
            all_results.append(result)
            if result["_platform"] not in PLATFORMS and result["_platform"] != ALL_PLATFORMS_LABEL:
                # Rổ ngoài danh sách trình bày vẫn được ĐỌC, nhưng phải NÓI RA: im lặng cộng
                # thêm một rổ lạ vào tổng cũng khó chịu đúng bằng im lặng bỏ nó đi. Chỉ báo
                # khi ô đó THẬT SỰ có số trong kỳ — file `_NA_` tồn tại ở năm khác mà báo
                # "đã cộng vào bảng" là nói sai (đo: MJ có file NA Q2/2026, lát Q3 không có gì).
                off_display.append(f"{m} {result['_platform']} (Re {result.get('Re') or 0:,.0f})")

    if off_display:
        all_warns.append(
            f"Đã cộng thêm ô ngoài danh sách trình bày ({'/'.join(PLATFORMS)}): "
            + " · ".join(off_display)
            + f" — '{PLATFORM_UNASSIGNED}' là dòng nguồn KHÔNG gắn nền tảng: tiền có thật "
              "nên phải đọc, nhưng không quy được về nền tảng nào")

    # Chi phí chung nằm ở tầng THỊ TRƯỜNG. Tự bật khi xem cả ba nền tảng — đó là lúc duy nhất
    # `Me/Re combined` tính được, và cũng là lúc người đọc dễ cộng nhầm nhất.
    want_overhead = (args.with_overhead or args.all_platforms) and not args.no_overhead
    ov_recs: list[dict] = []
    if want_overhead and all_results:
        ov_recs, ov_warns = overhead_records(all_results, start, end)
        all_warns.extend(ov_warns)

    if args.format == "markdown":
        out = render_markdown(all_results)
        if ov_recs:
            out += "\n" + render_overhead_block(ov_recs)
        elif any(r.get(c) is None for r in all_results for c in OVERHEAD_COLS):
            # Ô chi phí chung rỗng thì bảng PHẢI nói tiền nằm ở đâu — nếu không, "—" đọc
            # thành "không có khoản này" đúng như số 0 trước đây.
            out += ("\n\n> Chi phí chung (ME Booking/ME Branding/ME Tool/Lương NS) là khoản "
                    "CẤP THỊ TRƯỜNG, nằm ở file Overhead — "
                    + ("chưa có file Overhead cho kỳ này (xem cảnh báo ở stderr)."
                       if want_overhead else
                       "thêm `--with-overhead` để xem kèm `Me/Re combined`."))
    elif args.format == "csv":
        out = render_csv(all_results + ov_recs)
    else:
        import json
        out = json.dumps(all_results + ov_recs, indent=2, ensure_ascii=False, default=str)

    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(out, encoding="utf-8")
        print(f"✓ Wrote {args.out}")
    else:
        print(out)

    if all_warns:
        print("\n--- Warnings ---", file=sys.stderr)
        for w in all_warns:
            print(f"⚠️  {w}", file=sys.stderr)


if __name__ == "__main__":
    main()
