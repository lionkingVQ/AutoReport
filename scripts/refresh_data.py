#!/usr/bin/env python3
"""Refresh data — MỘT lệnh kéo mọi nguồn định kỳ lên ngày mới nhất + báo độ phủ.

WHY this exists: trước đây quy trình pull là "nhớ 8 lệnh rồi chạy tay từng cái", nên hay
sót nguồn, và nguồn sót thì im lặng — file gộp vẫn có dữ liệu cũ, phân tích đọc ra số 0
mà không ai biết (sự cố 05/08/2026: ASA/Meta/TikTok trong paid_ads_all_cleaned.csv chỉ tới
tháng 3 trong khi nguồn thật đã tới 04/08). Script này biến quy trình đó thành một lệnh có
kiểm tra: chạy → in bảng độ phủ → nói rõ nguồn nào tươi, nguồn nào tụt, nguồn nào bị chặn
và cần ai làm gì.

KHÔNG tự làm 3 việc tốn tiền / cần người:
  - GA4/BigQuery: quét theo byte, phải duyệt trước → chỉ nhắc, không chạy (xem CLAUDE.md).
  - Play Console UI-export: HỎNG từ 05/08/2026, đã chốt không dựng lại (registry §3a) → chỉ nhắc rằng keyword/crosstab/benchmark theo market không còn nguồn.
  - Power BI: mở browser, chạy lâu → chỉ chạy khi có --include powerbi.

CLI:
  python scripts/refresh_data.py --check            # chỉ soi độ phủ, KHÔNG kéo gì
  python scripts/refresh_data.py                    # kéo nhóm nhanh (paid ads + ASO iOS + FX + review)
  python scripts/refresh_data.py --include all      # kèm cả Power BI (chậm, mở browser)
  python scripts/refresh_data.py --include paid_ads,fx
  python scripts/refresh_data.py --end 2026-07-31   # chốt tới ngày cụ thể thay vì hôm nay
  python scripts/refresh_data.py --dry-run          # in kế hoạch (làn nào chạy gì) rồi thoát, KHÔNG kéo gì
  python scripts/refresh_data.py --jobs 1           # chạy lần lượt như bản cũ (mặc định: song song theo làn)

CÁC NGUỒN CHẠY SONG SONG, không lần lượt. Mỗi nền tảng một LÀN (Meta, TikTok, ASA, Google Ads, ASO iOS,
ASO Android, review, FX, Power BI): các làn chạy đồng thời, còn trong một làn thì vẫn nối đuôi nhau (spine
rồi extras của cùng kênh). Bước GỘP paid ads đợi cả bốn kênh kéo xong VÀ bước Tỷ giá (nó đọc tệp tỷ giá), rồi chạy
đúng MỘT lần. Đo 06/11/2026: chạy lần lượt ba sản phẩm mất 70 phút. Bộ lập lịch: `scripts/lane_runner.py`.
Nhiều SẢN PHẨM cùng lúc: `python scripts/for_each_product.py --products active --jobs 3 -- python scripts/refresh_data.py`
(`--jobs` ≤ 4 vì mỗi sản phẩm đã tự song song theo làn).

MỖI SẢN PHẨM CHỈ MỘT LƯỢT KÉO tại một thời điểm: chạy lần hai cho CÙNG sản phẩm khi lượt trước còn sống bị từ chối (mã 2,
nêu pid) thay vì chồng lên nhau ghi cùng một tệp. Khoá của hệ điều hành (`tmp/locks/`, gitignore) — lượt trước chết là khoá
tự nhả. Bị Ctrl-C/SIGTERM giữa chừng thì mọi tiến trình con đang chạy bị giết, không để mồ côi. `--check`/`--dry-run` không khoá.
`--skip` in rõ bước nào bị bỏ (và cảnh báo khi chuỗi không khớp gì): nhãn thật là `Meta — placement + engagement` và
`TikTok — placement/geo/platform`, nên chỉ `placement` trơn bỏ CẢ HAI.
"""
from __future__ import annotations

import argparse
import calendar
import csv
import glob
import json
import os
import re
import time
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from registry import project_code, project_field  # noqa: E402
from product import file_prefix, focus, paid_spine_read_path, raw_dir  # noqa: E402
from lane_runner import build_steps, os_lock, run_subprocess_step, schedule  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()
FP = file_prefix(PROJECT)

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
RAW = raw_dir(code=PROJECT)
#: Họ dữ liệu scope=global nằm ở GỐC repo, không trong cây sản phẩm — dò độ phủ của chúng
#: bằng RAW (cây sản phẩm) sẽ luôn ra "CHƯA CÓ FILE" dù dữ liệu đang nằm sẵn trên đĩa.
RAW_MARKET_TRENDS = raw_dir("Market Trends", code=PROJECT)
#: FX (scope=global) và Market Metrics (scope=vertical) cũng ở gốc repo — dò bằng RAW là
#: báo "CHƯA CÓ FILE" cho dữ liệu đang nằm sẵn trên đĩa (đã mắc: 2 hạng mục báo oan).
RAW_FX = raw_dir("FX", code=PROJECT)
RAW_MARKET_METRICS = raw_dir("Market Metrics", code=PROJECT)
#: File gộp paid ads mang MÃ SẢN PHẨM trong tên (product.paid_spine_name) — dò bằng tên cũ
#: không mã là báo oan 3 hạng mục.
PAID_CLEANED = raw_dir("UA", "Paid Ads", "Cleaned", code=PROJECT)
RAW_SOCIAL_TRENDS = raw_dir("Social Data", "google_trends", code=PROJECT).parent
PY = sys.executable

# Nguồn nào tụt quá số ngày này so với hôm nay → coi là TỤT (mỗi nền tảng có độ trễ riêng).
LAG_BUDGET = {
    "paid_ads": 2,     # API quảng cáo cập nhật gần như realtime
    "aso_ios": 4,      # Apple trễ 2–4 ngày
    "fx": 2,
    "reviews": 3,
    "aso_android": 10,  # bulk export của Google trễ ~1 tuần, có lúc đứt
    "busmetrics": 40,   # nhịp THÁNG — tháng đóng gần nhất
    "pkg_mix": 40,      # nhịp THÁNG
    "sensortower": 21,  # dữ liệu đối thủ, kéo theo đợt chứ không hằng ngày
    "apptweak": 21,     # keyword ranking/volume ngành — cũng kéo theo đợt
    "market_trends": 2,  # nguồn xu hướng cập nhật realtime; bảng ảnh chụp KHÔNG lấp lại được
                         # ngày đã mất, nên trễ 2 ngày là phải kêu
}


# ─────────────────────────── đo độ phủ (đọc đĩa, không gọi mạng) ───────────────────────────

def _max_date_in_csv(path: str, cols: tuple[str, ...] = ("date", "Date")) -> date | None:
    try:
        with open(path, "r", encoding="utf-8-sig", errors="replace", newline="") as fh:
            reader = csv.DictReader(fh)
            if not reader.fieldnames:
                return None
            col = next((c for c in cols if c in reader.fieldnames), None)
            if col is None:
                return None
            best = None
            for row in reader:
                raw = (row.get(col) or "")[:10]
                if len(raw) == 10 and raw[:2] == "20":
                    try:
                        parsed = datetime.strptime(raw, "%Y-%m-%d").date()
                    except ValueError:
                        continue
                    if best is None or parsed > best:
                        best = parsed
            return best
    except OSError:
        return None


def _max_over(patterns: list[str], cols: tuple[str, ...] = ("date", "Date"),
              base: Path | None = None) -> tuple[date | None, str]:
    """`base` = gốc để ghép mẫu; mặc định là cây Raw Data của sản phẩm.

    Họ dữ liệu scope=global (xu hướng thị trường) sống ở gốc repo nên phải truyền gốc riêng —
    dò bằng cây sản phẩm sẽ báo "CHƯA CÓ FILE" cho dữ liệu đang có sẵn.
    """
    root = base or RAW
    best, where = None, ""
    for pattern in patterns:
        for path in glob.glob(str(root / pattern), recursive=True):
            found = _max_date_in_csv(path, cols)
            if found and (best is None or found > best):
                best, where = found, os.path.relpath(path, root)
    return best, where


BM_COVERAGE_MANIFEST = RAW / "Business Metrics" / "_pull_coverage.json"
COVERAGE_NOTES: list[str] = []


def _months_in_csv(path: str) -> set[str]:
    """Mọi tháng (YYYY-MM) xuất hiện trong cột Date của một file."""
    out: set[str] = set()
    try:
        with open(path, "r", encoding="utf-8-sig", errors="replace", newline="") as fh:
            reader = csv.DictReader(fh)
            if not reader.fieldnames:
                return out
            col = next((c for c in ("date", "Date") if c in reader.fieldnames), None)
            if col is None:
                return out
            for row in reader:
                raw = (row.get(col) or "")[:7]
                if len(raw) == 7 and raw[:2] == "20" and raw[4] == "-":
                    out.add(raw)
    except OSError:
        return out
    return out


def _bm_month_flags() -> dict[str, bool]:
    """Sổ độ phủ tháng do powerbi_pull.py ghi lúc kéo: tháng nào trọn, tháng nào cụt."""
    try:
        book = json.loads(BM_COVERAGE_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return {
        month: bool(entry.get("complete"))
        for month, entry in book.items()
        if isinstance(entry, dict) and "complete" in entry
    }


def _max_from_busmetrics() -> tuple[date | None, str]:
    """BusMetrics nhịp THÁNG: mỗi dòng ghi ngày mùng 1 → lấy cuối tháng đó làm mốc phủ.

    Dòng tháng KHÔNG mang thông tin nó gồm bao nhiêu ngày, nên một tháng kéo giữa tháng
    (BI mới có tới ngày 20) trông y hệt một tháng đủ 30 ngày và mọi so sánh kỳ sau đó lệch
    im lặng (sự cố 05/08/2026: T6/2026 chỉ có 01–20/06 mà không ai biết). Vì vậy mốc phủ ở
    đây bỏ qua các tháng mà sổ `_pull_coverage.json` đã đánh dấu CỤT — thay vì tin tên tháng.
    """
    flags = _bm_month_flags()
    months: dict[str, str] = {}
    for path in glob.glob(str(RAW / f"Business Metrics/**/{FP}busMetrics_*_Q*_*.csv"), recursive=True):
        # File quý chứa NHIỀU tháng → phải lấy hết, không chỉ tháng lớn nhất, vì tháng lớn
        # nhất có thể là tháng đang chạy (cụt) và tháng cần dùng nằm ngay dưới nó.
        for key in _months_in_csv(path):
            months.setdefault(key, os.path.relpath(path, RAW))
    if not months:
        return None, ""
    dropped = [m for m in sorted(months, reverse=True) if flags.get(m) is False]
    usable = sorted((m for m in months if flags.get(m) is not False), reverse=True)
    if dropped:
        COVERAGE_NOTES.append(
            "busmetrics: bỏ qua tháng CỤT " + ", ".join(dropped)
            + " (kéo trước khi tháng đóng — kéo lại trước khi dùng cho PoP/YoY)"
        )
    if not usable:
        return None, ""
    newest = usable[0]
    if newest not in flags:
        COVERAGE_NOTES.append(
            f"busmetrics: tháng {newest} chưa có trong sổ độ phủ → chưa chứng minh được là trọn tháng"
        )
    year, month = int(newest[:4]), int(newest[5:7])
    nxt = date(year + 1, 1, 1) if month == 12 else date(year, month + 1, 1)
    return nxt - timedelta(days=1), months[newest]


def _max_from_pkg_mix() -> tuple[date | None, str]:
    """Mốc cuối của cơ cấu gói — đọc CẢ bản CSV hạt NGÀY lẫn bản xlsx hạt THÁNG.

    Trước 15/09/2026 hàm này chỉ quét `*.xlsx`, tức bản xuất giao diện đã bị hạ xuống
    làm đường lui (registry §1c). Đường chuẩn `powerbi_api_pkgmix.py` ghi CSV hạt
    NGÀY × SKU, nên cổng nhìn không thấy và báo `pkg_mix` đứng ở tháng của file xlsx
    cuối cùng — đo hôm đó: cổng in 2026-05-31 cho MA và "CHƯA CÓ FILE" cho 12 sản phẩm
    khác, trong khi CSV vừa kéo đã phủ tới 2026-08-31 ở cả 13 sản phẩm. Báo động giả
    kiểu này đắt đúng bằng báo động thiếu: nó đẻ ra "Data Gap" cho dữ liệu đang nằm sẵn.
    """
    best, where = None, ""

    for path in sorted(glob.glob(str(RAW / "Business Metrics/Sales Package Structure/**/*.csv"), recursive=True)):
        try:
            with open(path, encoding="utf-8-sig", newline="") as fh:
                reader = csv.DictReader(fh)
                if not reader.fieldnames:
                    continue
                col = next((c for c in reader.fieldnames if c.strip().lower() in ("date", "ngay")), None)
                if not col:
                    continue
                for row in reader:
                    raw = (row.get(col) or "").strip()[:10]
                    try:
                        end = date.fromisoformat(raw)
                    except ValueError:
                        continue
                    if best is None or end > best:
                        best, where = end, os.path.relpath(path, RAW)
        except OSError:
            continue

    for path in sorted(glob.glob(str(RAW / "Business Metrics/Sales Package Structure/**/*.xlsx"), recursive=True)):
        found = re.search(r"(\d{4})-(\d{2})", Path(path).stem)
        if not found:
            continue
        year, month = int(found.group(1)), int(found.group(2))
        nxt = date(year + 1, 1, 1) if month == 12 else date(year, month + 1, 1)
        end = nxt - timedelta(days=1)
        if best is None or end > best:
            best, where = end, os.path.relpath(path, RAW)
    return best, where


def _max_from_apptweak() -> tuple[date | None, str]:
    """AppTweak: cửa sổ ngày nằm trong TÊN file (`..._<start>_<end>.csv`), không có cột date.

    Bản xuất theo cụm chỉ số nên mỗi file một schema — đọc cột `date` sẽ ra rỗng và báo oan
    "CHƯA CÓ FILE" cho nhánh vẫn đang được kéo. Lấy mốc `end` lớn nhất trong tên file.
    """
    best, where = None, ""
    for path in glob.glob(str(RAW_MARKET_METRICS / "**/AppTweak/*.csv"), recursive=True):
        found = re.findall(r"(\d{4}-\d{2}-\d{2})", Path(path).stem)
        if not found:
            continue
        try:
            end = date.fromisoformat(found[-1])
        except ValueError:
            continue
        if best is None or end > best:
            best, where = end, os.path.relpath(path, RAW_MARKET_METRICS)
    return best, where


#: Chỉ nhận file TOÀN DỰ ÁN: ngay sau mã sản phẩm phải là NGÀY, tức `..._<MÃ>_<từ>_<đến>.csv`.
#: Cùng khuôn regex mà scripts/clean_paid_ads.py:156 dùng để chọn file — cố ý dùng lại.
GA_FULL_RANGE = re.compile(r"_(\d{4}-\d{2}-\d{2})_(\d{4}-\d{2}-\d{2})$")


def _max_from_google_ads(family: str) -> tuple[date | None, str]:
    """Mốc phủ Google Ads — CHỈ tính file toàn dự án, bỏ lát cắt theo thị trường.

    VÌ SAO: glob trần (chỉ có dấu sao sau `_daily_`) nuốt cả lát một nước — dạng
    `..._<MÃ>_JP_<từ>_<đến>` — mà lát đó có ngày cuối MỚI HƠN bản toàn dự án
    (đo 26/08/2026: lát JP tới 08-11 vs toàn dự án 08-08) nên mốc phủ bị khai khống. Đây đúng
    hạng bug đã gây sự cố 17/08/2026 ở bộ gộp
    (chi tiêu Google Ads tụt 1,9 tỷ → 31,7 triệu vì chọn nhầm lát JP) và đã được vá ở
    clean_paid_ads.py nhưng bỏ sót ở cổng đo này. Loại luôn file KHÔNG mang mã sản phẩm
    (bản trước đợt tách app — có thể lẫn số của app khác).
    """
    best, where = None, ""
    pattern = f"UA/Paid Ads/Google Ads/google_ads_{family}_daily_*_{PROJECT}_*.csv"
    for path in glob.glob(str(RAW / pattern)):
        stem = Path(path).stem
        tail = stem.split(f"_{PROJECT}_", 1)
        if len(tail) != 2 or not GA_FULL_RANGE.fullmatch(f"_{tail[1]}"):
            continue
        found = _max_date_in_csv(path, ("segments.date", "camp_date"))
        if found and (best is None or found > best):
            best, where = found, os.path.relpath(path, RAW)
    return best, where


COVERAGE = {
    # Hai nhánh Google Ads lệch nhịp nhau (đo 26/08/2026: campaign tới 08-24, geo tới 07-31 ở
    # 11/12 sản phẩm) nên đo RIÊNG. Gộp một dòng là hoặc che nhánh tụt, hoặc báo tụt oan cả hai.
    "paid_ads — Google Ads campaign": ("paid_ads", lambda: _max_from_google_ads("campaign")),
    "paid_ads — Google Ads geo":      ("paid_ads", lambda: _max_from_google_ads("geo")),
    "paid_ads — Meta":       ("paid_ads", lambda: _max_over([paid_spine_read_path("fb", PROJECT).name], base=PAID_CLEANED)),
    "paid_ads — TikTok":     ("paid_ads", lambda: _max_over([paid_spine_read_path("tiktok", PROJECT).name], base=PAID_CLEANED)),
    "paid_ads — ASA":        ("paid_ads", lambda: _max_over(["UA/Paid Ads/Cleaned/asa_campaign_daily_usd_*.csv"])),
    "paid_ads — file gộp":   ("paid_ads", lambda: _max_over([paid_spine_read_path("all", PROJECT).name], base=PAID_CLEANED)),
    "aso_ios (App Store)":   ("aso_ios", lambda: _max_over(["UA/ASO/App Store Connect/*/*_api_*.csv"])),
    "aso_android (GCS)":     ("aso_android", lambda: _max_over(["UA/ASO/Play Console/GCS/*.csv"])),
    "reviews Google Play":   ("reviews", lambda: _max_over(["UA/ASO/Reviews/play_reviews_*.csv"])),
    "fx USD/VND":            ("fx", lambda: _max_over(["usdvnd_daily.csv"], base=RAW_FX)),
    "busmetrics (tháng)":    ("busmetrics", _max_from_busmetrics),
    "pkg_mix (tháng)":       ("pkg_mix", _max_from_pkg_mix),
    # Hai nguồn dưới đây trước 07/08/2026 KHÔNG được đo: R4 route chúng vào Extractor nhưng
    # không cổng nào soi output ⇒ "đã chuẩn hoá quy trình" mà vẫn có vùng mù. sensortower đã
    # từng bị ghi đè 117.459 → 4.722 dòng (process-incidents #10) mà không cổng nào kêu.
    "sensortower (đối thủ)": ("sensortower", lambda: _max_over(["**/st_metrics_daily_*.csv"], base=RAW_MARKET_METRICS)),
    # AppTweak = nguồn keyword ranking/volume. Trước 23/08/2026 KHÔNG được đo, và bảng "nguồn
    # chưa có công cụ" của Extractor còn ghi nhầm là "upload tay" → có lúc đi kéo lại bằng tay
    # thứ đang chảy tự động. Đo ở đây để cái nhầm đó không quay lại.
    "apptweak (keyword ngành)": ("apptweak", _max_from_apptweak),
    # Nhóm xu hướng thị trường (bộ market-trends). Bảng ảnh chụp của Google/YouTube/TikTok KHÔNG có
    # kho lưu trữ — ngày nào không chạy là mất vĩnh viễn, nên đây là nhóm cần soi độ phủ nhất.
    "market_trends — tin báo":    ("market_trends", lambda: _max_over(["news/news_*.csv"], ("date_utc",), base=RAW_MARKET_TRENDS)),
    "market_trends — bách khoa":  ("market_trends", lambda: _max_over(["wikipedia/wiki_top_*.csv"], ("date_utc",), base=RAW_MARKET_TRENDS)),
    "market_trends — video":      ("market_trends", lambda: _max_over(["youtube/youtube_trending_*.csv"], ("date_utc",), base=RAW_MARKET_TRENDS)),
    "market_trends — cộng đồng":  ("market_trends", lambda: _max_over(["reddit/reddit_trending_*.csv"], ("date_utc",), base=RAW_MARKET_TRENDS)),
    "market_trends — bảng nền tảng": ("market_trends", lambda: _max_over(["google_trends/gt_trending_now.csv", "x_trends/x_trends_daily.csv"], ("date_utc",), base=RAW_SOCIAL_TRENDS)),
}

# Nguồn cần người / cần duyệt — script KHÔNG tự chạy, chỉ nhắc.
MANUAL_NOTES = [
    ("aso_android — bản đầy đủ (keyword theo market, crosstab, benchmark CR ngành)",
     "KHÔNG còn nguồn từ kỳ 2026-08: đường giao diện Play Console hỏng từ 05/08/2026 và đã chốt không dựng lại (registry §3a) — khai khuyết kèm độ phủ, đừng bắt ai đăng nhập lại"),
    ("GA4 / BigQuery (funnel, retention, chất lượng user)",
     "tốn tiền theo byte, phải được duyệt: python scripts/bq_extract.py --period YYYY-MM --dry-run trước"),
    ("Refund/voided purchases Android",
     "Google chỉ giữ 30 NGÀY — không kéo hàng tháng là mất vĩnh viễn (chưa có script land)"),
    ("Đánh giá App Store (iOS)",
     "chưa nằm trong nhóm kéo tự động — chạy: python scripts/asc_reviews_export.py --from YYYY-MM-DD --to YYYY-MM-DD"),
]


# ─────────────────────────────────── các bước kéo ───────────────────────────────────

def steps_for(end: str, groups: set[str]) -> list[tuple[str, str, list[str]]]:
    """(group, nhãn, argv) — chạy theo đúng thứ tự này; bước gộp phải chạy SAU các bước pull."""
    project = project_code()
    plan: list[tuple[str, str, list[str]]] = []

    if "fx" in groups:
        plan.append(("fx", "Tỷ giá USD/VND",
                     [PY, "scripts/fx_rate.py", "--from", "2026-01-01", "--to", end]))
    if "paid_ads" in groups:
        plan += [
            ("paid_ads", "Google Ads (mọi cấp)",
             [PY, "scripts/google_ads_pull.py", "--preset", "all",
              "--start", "2025-01-01", "--end", end, "--project", project]),
            ("paid_ads", "Meta — spine",
             [PY, "scripts/meta_ads_pull.py", "--end", end]),
            ("paid_ads", "Meta — placement + engagement",
             [PY, "scripts/meta_ads_pull.py", "--extras", "placement,engagement",
              "--start", "2026-04-01", "--end", end]),
            ("paid_ads", "TikTok — spine",
             [PY, "scripts/tiktok_ads_pull.py", "--start", "2026-04-01", "--end", end]),
            ("paid_ads", "TikTok — placement/geo/platform",
             [PY, "scripts/tiktok_ads_pull.py", "--extras", "placement,geo,platform",
              "--start", "2026-04-01", "--end", end]),
            ("paid_ads", "ASA — campaign daily",
             [PY, "scripts/asa_pull.py", "--campaign-daily",
              "--start", "2025-01-01", "--end", end, "--project", project]),
            ("paid_ads", "ASA — adgroup daily",
             [PY, "scripts/asa_pull.py", "--adgroup-daily",
              "--start", "2025-06-01", "--end", end, "--project", project]),
            ("paid_ads", "ASA — keyword tháng",
             [PY, "scripts/asa_pull.py", "--period", end[:7]]),
            ("paid_ads", "GỘP 4 kênh → paid_ads_all_cleaned.csv",
             [PY, "scripts/clean_paid_ads.py"]),
        ]
    # ASO: luôn phủ THÁNG TRƯỚC + tháng hiện tại. Chỉ lấy tháng hiện tại thì đầu tháng
    # window co còn 1 ngày, và ngày cuối tháng trước (nền tảng trả muộn) không bao giờ được bù.
    prev_month = _prev_month(end)
    if "aso_ios" in groups:
        plan.append(("aso_ios", "ASO iOS (App Store Connect)",
                     [PY, "scripts/asc_pull.py", "--access", "ongoing",
                      "--start", f"{prev_month}-01", "--end", end]))
    if "aso_android" in groups:
        # `--include` PHẢI khai tường minh CẢ HAI HỌ. Mặc định của `play_gcs_pull.py` là `store`,
        # nên trước 07/09/2026 nhịp refresh không bao giờ chạm họ `installs` — tức LƯỢT CÀI
        # Android, cái xương sống của toàn bộ báo cáo UA, đứng im ở lần kéo tay gần nhất trong khi
        # bảng độ phủ vẫn xanh (bảng đó soi họ `store`). Đo 07/09/2026: file lượt cài dừng ở
        # 2026-08-16 còn bucket đã có tới 2026-08-21 — hụt 5 ngày, và tháng 8 đọc ra "giảm 44,6%".
        plan.append(("aso_android", "ASO Android (bulk export GCS)",
                     [PY, "scripts/play_gcs_pull.py", "--period", f"{prev_month}:{end[:7]}",
                      "--include", "store,installs"]))
    if "reviews" in groups:
        plan.append(("reviews", "Đánh giá Google Play",
                     [PY, "scripts/play_reviews_export.py", "--to", end]))
    if "powerbi" in groups:
        plan += [
            # Đường endpoint (powerbi_api_pull.py): không mở browser, hạt NGÀY, tự land +
            # tự đối chiếu từng tháng với tổng cấp dự án. Đường giao diện (powerbi_pull.py)
            # vẫn còn cho việc đối chiếu với bản team xuất tay — không gọi trong nhịp tự động.
            # Cửa sổ chạy tới NGÀY CHỐT, không dừng ở cuối tháng đã đóng: puller ghi theo lối
            # gộp (upsert theo Date) nên mở rộng cửa sổ là an toàn, và nó chữa lỗi thứ hai —
            # tháng ĐANG CHẠY trước đây đóng băng vĩnh viễn ở lần kéo tay gần nhất vì nhịp tự
            # động không bao giờ chạm tới. Sổ độ phủ tự đánh `complete:false` cho tháng chưa
            # đóng nên vẫn không ai nhầm tháng cụt là tháng đủ.
            ("powerbi", "Doanh thu BusMetrics theo ngày (tháng đã đóng + tháng đang chạy)",
             [PY, "scripts/powerbi_api_pull.py",
              "--start", f"{_closed_month(end)}-01", "--end", end]),
            # Bảng phẳng ở trên cắt theo Country × Platform nên MẤT ME Tool/Lương NS và lặp
            # Booking/Branding. Thẻ tổng (không lọc market/platform) là nơi duy nhất có đủ 8
            # thành phần ME → phải kéo cùng lượt, nếu không lại kết luận "BI không có" (sự cố #12).
            ("powerbi", "Thành phần ME ở mức tổng (Booking/Branding/Tool/Lương NS/Thuế)",
             [PY, "scripts/powerbi_me_totals.py", "--months", _closed_month(end)]),
            # Cơ cấu gói cũng đi đường endpoint: hạt NGÀY × SKU, phủ MỌI thị trường (bản
            # xuất giao diện chỉ có 5 thị trường lõi nên hụt ~5% doanh thu mà không báo).
            ("powerbi", "Cơ cấu gói bán theo ngày × SKU",
             [PY, "scripts/powerbi_api_pkgmix.py",
              "--start", f"{_closed_month(end)}-01", "--end", _month_end(_closed_month(end))]),
        ]
    return plan


def _prev_month(end: str) -> str:
    first = date(int(end[:4]), int(end[5:7]), 1)
    prev = first - timedelta(days=1)
    return f"{prev.year}-{prev.month:02d}"


def _month_end(month: str) -> str:
    """Ngày cuối của tháng `YYYY-MM`, trả về dạng `YYYY-MM-DD`.

    Bước cơ cấu gói (`powerbi_api_pkgmix.py`) chốt cửa sổ ở cuối THÁNG ĐÃ ĐÓNG, không chốt ở
    ngày hôm nay như hai bước BusMetrics kề trên: trang "IAP & Transfer" chốt sổ theo tháng
    nên kéo lấn sang tháng đang chạy là ghép nửa tháng vào một cột mang tên cả tháng.
    """
    year, mon = int(month[:4]), int(month[5:7])
    last = calendar.monthrange(year, mon)[1]
    return f"{year}-{mon:02d}-{last:02d}"


def _closed_month(end: str) -> str:
    """Tháng đã đóng gần nhất tính từ `end`."""
    year, month = int(end[:4]), int(end[5:7])
    first = date(year, month, 1)
    if date.fromisoformat(end) >= first + timedelta(days=27) and date.fromisoformat(end).day >= 28:
        return f"{year}-{month:02d}"
    prev = first - timedelta(days=1)
    return f"{prev.year}-{prev.month:02d}"


FAST_GROUPS = ["fx", "paid_ads", "aso_ios", "aso_android", "reviews"]
ALL_GROUPS = FAST_GROUPS + ["powerbi"]

#: Trần số bước chạy đồng thời khi người chạy không chỉ định `--jobs`. Các làn là nền tảng khác nhau
#: (hạn mức riêng) nên song song giữa làn không tranh nhau; trần chỉ để không mở quá nhiều tiến trình.
MAX_AUTO_JOBS = 8


def lane_of(group: str, argv: list[str]) -> str:
    """Làn của một bước (xem scripts/lane_runner.py): cùng làn = lần lượt, khác làn = song song.

    Trong `paid_ads` MỖI KÊNH MỘT LÀN (google_ads · meta_ads · tiktok_ads · asa): spine rồi extras của cùng
    một kênh vẫn nối đuôi nhau vì chung công cụ, chung hạn mức nền tảng và chung sổ độ phủ. Nhóm khác thì
    một nhóm một làn. Bước GỘP có làn riêng và đợi mọi bước kéo (xem `after_of`)."""
    script = Path(str(argv[1])).stem if len(argv) > 1 else group
    if script == "clean_paid_ads":
        return "merge"
    if group == "paid_ads":
        return script[: -len("_pull")] if script.endswith("_pull") else script
    return group


#: Nhóm có tệp mà bước GỘP ĐỌC nhưng không phải nhóm của nó: `clean_paid_ads.py` quy đổi chi tiêu USD (ASA…) sang VND
#: bằng `Raw Data/FX/usdvnd_daily.csv` do bước Tỷ giá ghi. Gộp chạy khi Tỷ giá chưa xong = đọc tệp cũ/ghi dở.
MERGE_ALSO_WAITS_FOR = ("fx",)


def after_of(idx: int, entry: tuple, plan: list) -> list[int]:
    """Bước GỘP phải đợi MỌI bước kéo cùng nhóm VÀ bước Tỷ giá kết thúc (kể cả kết thúc lỗi — hành vi cũ: GỘP vẫn chạy)."""
    group, _label, argv = entry
    if lane_of(group, argv) == "merge":
        return [j for j, (g, _l, _a) in enumerate(plan) if j != idx and (g == group or g in MERGE_ALSO_WAITS_FOR)]
    return []


def effective_jobs(requested: int, n_lanes: int) -> int:
    """Số bước THỰC SỰ chạy cùng lúc. `requested` = 0 → tự chọn theo số làn (trần MAX_AUTO_JOBS). Không bao giờ vượt số
    làn: các bước cùng làn chạy lần lượt nên thêm slot cũng không có việc để làm — số in ở tiêu đề phải phản ánh đúng
    điều đó, không phải con số người dùng gõ."""
    lanes = max(n_lanes, 1)
    auto = min(lanes, MAX_AUTO_JOBS)
    return min(requested if requested > 0 else auto, lanes)


def _norm(text: str) -> str:
    """Chuẩn hoá nhãn để khớp `--skip`: không phân biệt hoa/thường, gạch ngang dài `—` = `-`, khoảng trắng gộp một."""
    return " ".join(text.lower().replace("—", "-").replace("–", "-").split())


#: Thư mục tệp khoá. `tmp/` ở gốc repo đã nằm trong .gitignore (và `*.lock` cũng bị ignore) nên không bao giờ vào git.
LOCK_DIR = ROOT / "tmp" / "locks"


def _run_lock_path(product: str) -> Path:
    """Tệp khoá 'mỗi sản phẩm MỘT lượt kéo tại một thời điểm'. Nằm trong thư mục của REPO, không phải thư mục tạm hệ
    thống: các phiên khác nhau có thể có TMPDIR khác nhau (khoá lệch chỗ = không khoá gì), còn thư mục repo thì mọi
    phiên của cùng một bản checkout đều thấy. Thư mục chưa có thì os_lock báo 'unavailable' → tạo ở `main()` trước khi khoá."""
    return LOCK_DIR / f"refresh_data-{product}.lock"


# ───────────────────────────────────── in báo cáo ─────────────────────────────────────

def print_coverage(today: date) -> list[str]:
    print("=" * 72)
    print(f"ĐỘ PHỦ DATA — mốc so sánh: {today}")
    print("=" * 72)
    behind = []
    for label, (group, probe) in COVERAGE.items():
        found, where = probe()
        budget = LAG_BUDGET.get(group, 7)
        if found is None:
            print(f"  {label:30s} — CHƯA CÓ FILE")
            behind.append(label)
            continue
        lag = (today - found).days
        mark = "TỤT" if lag > budget else "ok"
        print(f"  {label:30s} tới {found}  (trễ {lag:>3}d / cho phép {budget:>2}d)  [{mark}]")
        if lag > budget:
            behind.append(label)
    for note in COVERAGE_NOTES:
        print(f"  ↳ {note}")
    if behind:
        print(f"\n  ⚠️  {len(behind)} hạng mục tụt: {', '.join(behind)}")
    else:
        print("\n  ✅ Mọi hạng mục trong hạn.")
    return behind


def print_manual_notes() -> None:
    print("\n" + "-" * 72)
    print("KHÔNG tự kéo được — cần người hoặc cần duyệt:")
    for what, how in MANUAL_NOTES:
        print(f"  • {what}\n      → {how}")


def selftest() -> int:
    """Soi cách gán làn trên kế hoạch THẬT (không kéo gì, không cần mạng). Chạy kèm `--product <MÃ>`."""
    import threading

    ok = total = 0

    def check(label: str, cond: bool, detail: str = "") -> None:
        nonlocal ok, total
        total += 1
        if cond:
            ok += 1
        else:
            print(f"  ✗ {label} {detail}")

    plan = steps_for("2026-03-31", set(ALL_GROUPS))
    steps = build_steps(plan, lane_of, after_of)
    paid = [s for s in steps if s.group == "paid_ads" and s.lane != "merge"]
    merge = [s for s in steps if s.lane == "merge"]
    fx = [s for s in steps if s.group == "fx"]

    # 1. mỗi kênh paid ads một làn riêng; spine + extras của CÙNG kênh chung làn (không đè nhau)
    check("bốn kênh paid ads nằm ở bốn làn khác nhau", len({s.lane for s in paid}) == 4, f"({sorted({s.lane for s in paid})})")
    for kenh in ("Meta", "TikTok", "ASA"):
        lanes = {s.lane for s in steps if s.label.startswith(kenh)}
        check(f"mọi bước {kenh} cùng một làn", len(lanes) == 1, f"({lanes})")
    # 2. đúng MỘT bước GỘP, đợi mọi bước kéo paid ads VÀ bước Tỷ giá (nó đọc tệp tỷ giá), và không bước nào đợi nó
    check("có đúng một bước GỘP", len(merge) == 1)
    check("có bước Tỷ giá trong kế hoạch", len(fx) == 1)
    if merge:
        check("GỘP đợi mọi bước kéo paid ads + bước Tỷ giá", set(merge[0].after) == {s.idx for s in paid} | {s.idx for s in fx},
              f"({merge[0].after})")
        check("không bước nào đợi GỘP", all(merge[0].idx not in s.after for s in steps))
    # 3. chỉ bước GỘP có phụ thuộc: mọi bước kéo (kể cả Tỷ giá) không bị buộc đợi ai
    check("ngoài GỘP không bước nào có phụ thuộc", all(not s.after for s in steps if s.lane != "merge"))
    # 4. mọi bước Power BI chung một làn; mỗi nhóm nguồn còn lại một làn riêng
    check("ba bước Power BI chung làn", len({s.lane for s in steps if s.group == "powerbi"}) == 1)
    others = [s for s in steps if s.group not in ("paid_ads", "powerbi")]
    check("fx · aso_ios · aso_android · reviews mỗi nhóm một làn riêng", len({s.lane for s in others}) == len(others))
    # 5. --skip một bước extras: GỘP vẫn đợi đúng các bước CÒN LẠI (không đợi bước đã bỏ)
    kept = [e for e in plan if "placement" not in e[1]]
    steps2 = build_steps(kept, lane_of, after_of)
    m2 = [s for s in steps2 if s.lane == "merge"][0]
    check("--skip: GỘP chỉ đợi bước còn lại (paid ads + Tỷ giá)",
          set(m2.after) == {s.idx for s in steps2 if (s.group == "paid_ads" and s.lane != "merge") or s.group == "fx"})

    # 6. lập lịch trên kế hoạch THẬT bằng runner giả: song song thật + GỘP chạy sau cùng nhóm
    mark: dict = {}
    lock = threading.Lock()

    def fake(st) -> tuple:
        with lock:
            mark[st.idx] = [time.monotonic(), None]
        time.sleep(0.08)
        with lock:
            mark[st.idx][1] = time.monotonic()
        return 0, "ok"

    t0 = time.monotonic()
    schedule(steps, fake, jobs=MAX_AUTO_JOBS)
    wall = time.monotonic() - t0
    check("kế hoạch thật chạy song song (nhanh hơn cộng tuần tự)", wall < 0.08 * len(steps) * 0.6,
          f"(wall={wall:.2f}s vs tuần tự ≥ {0.08 * len(steps):.2f}s)")
    if merge:
        check("GỘP bắt đầu sau bước kéo paid ads muộn nhất VÀ sau Tỷ giá",
              mark[merge[0].idx][0] >= max(mark[s.idx][1] for s in paid + fx) - 1e-3)

    # 7. số đồng thời THỰC TẾ: 0 = tự chọn (trần MAX_AUTO_JOBS), không bao giờ vượt số làn
    check("effective_jobs: tự chọn có trần, không vượt số làn",
          effective_jobs(0, 10) == MAX_AUTO_JOBS and effective_jobs(0, 2) == 2 and effective_jobs(3, 10) == 3
          and effective_jobs(50, 10) == 10 and effective_jobs(1, 10) == 1 and effective_jobs(0, 0) == 1,
          f"({[effective_jobs(a, b) for a, b in ((0, 10), (0, 2), (3, 10), (50, 10), (1, 10), (0, 0))]})")

    # 8. nhãn --skip: Meta và TikTok có placement RIÊNG; 'placement' trơn trúng CẢ HAI
    labels = [e[1] for e in plan]
    only_meta = [lbl for lbl in labels if _norm("Meta — placement") in _norm(lbl)]
    both = [lbl for lbl in labels if _norm("placement") in _norm(lbl)]
    check("--skip 'Meta — placement' chỉ trúng bước extras của Meta",
          len(only_meta) == 1 and only_meta[0].startswith("Meta"), f"({only_meta})")
    check("--skip 'placement' trơn trúng CẢ Meta lẫn TikTok (đó là bẫy cần cảnh báo)",
          len(both) == 2 and any(lbl.startswith("TikTok") for lbl in both), f"({both})")
    check("--skip chấp nhận gạch ngang thường + không phân biệt hoa/thường",
          _norm("meta - PLACEMENT") in _norm("Meta — placement + engagement"))

    # 9. khoá 'một lượt kéo mỗi sản phẩm' nối đúng vào main(): lượt hai bị từ chối (mã 2, nêu pid), chủ khoá chết thì
    #    lượt sau chạy được. `_execute` bị thay bằng bản giả — KHÔNG kéo gì thật.
    import io
    import subprocess
    import tempfile
    from contextlib import redirect_stderr, redirect_stdout

    calls: list = []
    saved = {k: globals()[k] for k in ("LOCK_DIR", "_execute")}
    saved_argv = sys.argv
    with tempfile.TemporaryDirectory() as tmp:
        globals()["LOCK_DIR"] = Path(tmp)
        globals()["_execute"] = lambda steps_, jobs_, today_: calls.append(1) or 0
        holder_src = ("import sys, time\nfrom pathlib import Path\nsys.path.insert(0, sys.argv[1])\n"
                      "from lane_runner import os_lock\nwith os_lock(Path(sys.argv[2])) as r:\n"
                      "    print(r.state, flush=True)\n    time.sleep(60)\n")
        holder = subprocess.Popen([sys.executable, "-c", holder_src, str(Path(__file__).resolve().parent),
                                   str(_run_lock_path(PROJECT))], stdout=subprocess.PIPE, text=True)
        try:
            first = (holder.stdout.readline() or "").strip()
            sys.argv = ["refresh_data.py", "--product", PROJECT, "--include", "fx"]
            err = io.StringIO()
            with redirect_stdout(io.StringIO()), redirect_stderr(err):
                rc_busy = main()
            calls_while_busy = len(calls)
            holder.kill()
            holder.wait(timeout=10)
            with redirect_stdout(io.StringIO()):
                rc_free = main()
        finally:
            sys.argv = saved_argv
            globals().update(saved)
            if holder.poll() is None:
                holder.kill()
                holder.wait(timeout=10)
        check("lượt hai cho CÙNG sản phẩm bị từ chối: mã 2, nêu pid, KHÔNG chạy bước nào",
              first == "held" and rc_busy == 2 and f"pid {holder.pid}" in err.getvalue() and calls_while_busy == 0,
              f"(first={first}, rc={rc_busy}, err={err.getvalue()[:80]!r}, calls={calls_while_busy})")
        check("chủ khoá bị giết → lượt sau chạy được ngay (khoá không mồ côi)", rc_free == 0 and calls == [1], f"(rc={rc_free}, calls={calls})")

    print(f"refresh_data selftest: {ok}/{total} ca đạt")
    return 0 if ok == total else 1


def _execute(steps: list, jobs: int, today: date) -> int:
    """Chạy kế hoạch THẬT (song song theo làn) rồi in kết quả + độ phủ. Trả mã thoát."""
    # Truyền mã sản phẩm xuống lệnh con qua BIẾN MÔI TRƯỜNG (mẫu: for_each_product.py).
    # VÌ SAO: argv của các bước KHÔNG mang `--product`, mà 15/16 script con gọi focus() ngay
    # lúc import; đang bật strict_product_scope nên thiếu mã là chết trước cả argparse
    # (ProductAmbiguous) → `refresh_data.py --product <MÃ> --include all` in đúng bảng độ phủ
    # rồi báo "✗ THẤT BẠI" cả 16 bước. PYTHONIOENCODING vì con in tiếng Việt qua pipe
    # trên Windows.
    env = dict(os.environ)
    env["PROJECT_CODE"] = PROJECT
    env.setdefault("PYTHONIOENCODING", "utf-8")
    finished = {"n": 0}

    def on_start(st) -> None:
        print(f"▶ {st.label}   [làn {st.lane}]", flush=True)

    def on_done(res) -> None:
        # Chỉ in từ luồng chính (lane_runner gọi callback ở đó) nên các dòng không xen kẽ nhau.
        finished["n"] += 1
        took = f"{res.took:,.0f}s"   # in thời gian từng bước để biết bước nào làm cả lượt chậm
        head = f"   [{finished['n']}/{len(steps)}]"
        if res.rc == 0:
            print(f"{head} ✓ {res.step.label} ({took})", flush=True)
        else:
            print(f"{head} ✗ {res.step.label} THẤT BẠI ({took}): {res.tail[:200]}", flush=True)

    t_wall = time.time()
    results = schedule(steps, lambda st: run_subprocess_step(st.argv, ROOT, env), jobs, on_start, on_done)
    wall = time.time() - t_wall
    summed = sum(r.took for r in results)

    # Bước GỘP chạy kể cả khi có kênh lỗi (hành vi cũ) — nên phải nói rõ file gộp đang thiếu kênh nào.
    by_idx = {r.step.idx: r for r in results}
    for r in results:
        if r.step.lane == "merge":
            bad = [by_idx[a].step.label for a in r.step.after if by_idx[a].rc != 0]
            if bad:
                print(f"\n⚠️  {r.step.label} chạy khi {len(bad)} bước kéo LỖI ({'; '.join(bad)}) — "
                      "file gộp thiếu số của các bước đó, ĐỪNG dùng cho báo cáo trước khi kéo lại.")

    failed = [(r.step.label, list(r.step.argv)) for r in results if r.rc != 0]
    print("\n" + "=" * 72)
    print(f"KẾT QUẢ: {len(results) - len(failed)}/{len(results)} bước xong")
    speed = f" → nhanh gấp {summed / wall:.1f}×" if wall > 0 and jobs > 1 and summed > wall else ""
    print(f"THỜI GIAN: {wall:,.0f}s thực · {summed:,.0f}s nếu chạy lần lượt{speed}")
    if failed:
        print(f"\n  {len(failed)} bước thất bại — chạy lại tay để xem lỗi đầy đủ:")
        for label, argv in failed:
            print(f"    • {label}\n        {' '.join(argv[1:])}")
    print("=" * 72 + "\n")

    behind = print_coverage(today)
    print_manual_notes()
    return 1 if (failed or behind) else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Refresh mọi nguồn data định kỳ + báo độ phủ.")
    ap.add_argument("--product", help="mã sản phẩm (BẮT BUỘC — strict_product_scope đang bật nên thiếu mã là báo lỗi, kể cả khi chỉ xin --help; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--check", action="store_true", help="Chỉ soi độ phủ, KHÔNG kéo gì.")
    ap.add_argument("--include", default=",".join(FAST_GROUPS),
                    help=f"Comma list trong [{', '.join(ALL_GROUPS)}] hoặc 'all'. Mặc định: nhóm nhanh (bỏ powerbi).")
    ap.add_argument("--end", default=date.today().isoformat(), help="Ngày chốt (YYYY-MM-DD). Mặc định hôm nay.")
    ap.add_argument("--skip", default="",
                    help="Bỏ các bước có nhãn chứa chuỗi này (phân tách bằng dấu phẩy; không phân biệt hoa/thường, `-` = `—`), "
                         "vd 'Meta — placement'. Bước placement + engagement của Meta mất ~24 phút/sản phẩm (đo 28/09/2026) "
                         "mà báo cáo kinh doanh tuần không đọc tới. CẨN THẬN: chỉ 'placement' khớp CẢ Meta lẫn TikTok "
                         "('TikTok — placement/geo/platform') — chỉ bỏ Meta thì ghi 'Meta — placement'. Bước bị bỏ được in ra.")
    ap.add_argument("--jobs", type=int, default=0,
                    help=f"Số bước chạy ĐỒNG THỜI. Mặc định 0 = tự chọn theo số làn nền tảng (tối đa {MAX_AUTO_JOBS}). "
                         "1 = chạy lần lượt như bản cũ. Số âm bị từ chối. Không bao giờ vượt số làn.")
    ap.add_argument("--dry-run", action="store_true",
                    help="In kế hoạch (làn nào chạy gì, bước nào đợi bước nào) rồi thoát, KHÔNG kéo gì.")
    ap.add_argument("--selftest", action="store_true",
                    help="Soi cách gán làn trên kế hoạch thật (không kéo gì). Cần kèm --product <MÃ>.")
    args = ap.parse_args()
    if args.jobs < 0:
        ap.error(f"--jobs không được âm (nhận {args.jobs}): 0 = tự chọn theo số làn, 1 = lần lượt, N = tối đa N bước cùng lúc")
    if args.selftest:
        return selftest()

    try:
        today = date.fromisoformat(args.end)
    except ValueError:
        print(f"Lỗi: --end không phải YYYY-MM-DD: {args.end}")
        return 1

    if args.check:
        behind = print_coverage(today)
        print_manual_notes()
        return 1 if behind else 0

    raw = args.include.strip().lower()
    groups = set(ALL_GROUPS) if raw == "all" else {g.strip() for g in raw.split(",") if g.strip()}
    unknown = groups - set(ALL_GROUPS)
    if unknown:
        print(f"Lỗi: --include không nhận diện {sorted(unknown)}. Hợp lệ: {', '.join(ALL_GROUPS)}, all")
        return 1

    plan = steps_for(args.end, groups)
    skips = [x.strip() for x in args.skip.split(",") if x.strip()]
    all_labels = [st[1] for st in plan]
    dropped: list[str] = []
    if skips:
        dropped = [lbl for lbl in all_labels if any(_norm(k) in _norm(lbl) for k in skips)]
        plan = [st for st in plan if st[1] not in dropped]
    steps = build_steps(plan, lane_of, after_of)
    lanes = list(dict.fromkeys(s.lane for s in steps))
    jobs = effective_jobs(args.jobs, len(lanes))
    print("=" * 72)
    print(f"REFRESH DATA — {len(plan)} bước · {len(lanes)} làn · chạy cùng lúc tối đa {jobs} · chốt tới {args.end}")
    print("=" * 72)
    if skips:
        # Bỏ im lặng = dữ liệu tụt mà không ai biết (reviewer 08/11/2026: `--skip placement` xoá luôn cả bước TikTok).
        for k in skips:
            if not any(_norm(k) in _norm(lbl) for lbl in all_labels):
                print(f"⚠️  --skip '{k}' KHÔNG khớp bước nào — không bỏ gì theo chuỗi này (nhãn gõ sai? `--dry-run` để xem nhãn).")
        if dropped:
            print(f"↳ bỏ {len(dropped)} bước theo --skip (số liệu của chúng sẽ KHÔNG được làm mới): " + "; ".join(dropped))

    if args.dry_run:
        for lane in lanes:
            chain = [s for s in steps if s.lane == lane]
            wait_for = sorted({a + 1 for s in chain for a in s.after})
            tag = f"  (đợi bước {', '.join(map(str, wait_for))})" if wait_for else ""
            print(f"  làn {lane}{tag}")
            for s in chain:
                print(f"      [{s.idx + 1}] {s.label}")
        print("\nDRY-RUN: chưa kéo gì. Bỏ --dry-run để chạy.")
        return 0

    # Mỗi sản phẩm CHỈ MỘT lượt kéo tại một thời điểm. Hai lượt chồng nhau cho cùng sản phẩm cùng ghi một tệp spine /
    # sổ độ phủ / tệp tỷ giá; bản trước không có gì chặn, và lượt thứ hai khởi động trong lúc lượt đầu bị ngắt còn để lại
    # tiến trình mồ côi thì đè lên chúng. Khoá của hệ điều hành → lượt trước chết (kể cả SIGKILL) là khoá tự nhả.
    # `--dry-run` / `--check` / `--selftest` đã thoát ở trên: chúng chỉ đọc nên không cần khoá.
    try:
        LOCK_DIR.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass                                    # os_lock sẽ báo 'unavailable' → chạy tiếp không khoá, có cảnh báo
    with os_lock(_run_lock_path(PROJECT), timeout_s=0) as lock:
        if lock.busy:
            who = f"pid {lock.owner_pid}" if lock.owner_pid else "một tiến trình khác"
            print(f"⛔ refresh_data đang chạy cho sản phẩm {PROJECT} ({who}). Chạy chồng lên sẽ cùng ghi một tệp dữ liệu và "
                  "sổ độ phủ — đợi lượt đó xong rồi chạy lại. Chỉ muốn xem độ phủ: thêm --check.", file=sys.stderr)
            return 2
        if lock.state == "unavailable":
            print("⚠️  không tạo được khoá 'một lượt kéo mỗi sản phẩm' (thư mục tmp/ chỉ đọc?) — chạy tiếp KHÔNG khoá.",
                  file=sys.stderr)
        return _execute(steps, jobs, today)


if __name__ == "__main__":
    sys.exit(main())
