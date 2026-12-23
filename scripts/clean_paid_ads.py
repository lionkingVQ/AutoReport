"""
Clean Paid Ads Data — Tiền xử lý file CSV mới từ các nền tảng quảng cáo.

Chức năng:
1. Loại bỏ rows zero-spend (campaigns không active)
2. Tính CTR (Click/Impression) và CR (Conversion/Click)
3. Chuẩn hóa cột, parse market_code từ campaign_name
4. Output: file cleaned sẵn sàng phân tích

NGUỒN CHUẨN mỗi kênh (không còn export tay — mọi kênh đều từ API pull):
    gg     ← Raw Data/UA/Paid Ads/Google Ads/google_ads_geo_daily_*_{PROJECT}_*.csv  (google_ads_pull.py)
    fb     ← Raw Data/UA/Paid Ads/Cleaned/paid_ads_fb_cleaned.csv              (meta_ads_pull.py)
    tiktok ← Raw Data/UA/Paid Ads/Cleaned/paid_ads_tiktok_cleaned.csv          (tiktok_ads_pull.py)
    asa    ← Raw Data/UA/Paid Ads/Cleaned/asa_campaign_daily_usd_{PROJECT}_*.csv     (asa_pull.py)
             GỘP MỌI bản kéo khớp mẫu rồi khử trùng theo date+campaignId (bản mới thắng
             bản cũ) — không bản kéo nào phủ hết kỳ, chọn một bản là bỏ sót âm thầm.
             USD → VND theo tỷ giá ngày trong Raw Data/FX/usdvnd_daily.csv (fx_rate.py)

{PROJECT} = mã dự án đang chạy, đọc lúc chạy từ config/projects.json (`default_project`);
ghi đè được bằng biến môi trường PROJECT_CODE, hoặc GOOGLE_ADS_PROJECT cho riêng script này.

QUYỀN GHI (quan trọng — sự cố 05/08/2026): fb/tiktok spine do CHÍNH script pull sở hữu.
Script này KHÔNG BAO GIỜ ghi lại 2 file đó (trước đây ghi đè từ export tay cũ → tụt data
tươi từ 04/08 về 31/03). Script này chỉ ghi:
    Raw Data/UA/Paid Ads/Cleaned/paid_ads_gg_cleaned.csv    (dẫn xuất, không có owner khác)
    Raw Data/UA/Paid Ads/Cleaned/paid_ads_all_cleaned.csv    (file gộp — filter_data.py đọc)
KHÔNG tạo lại paid_ads_asa_cleaned.csv (bản VND cũ string-match, đã archive `_archive_vnd/`).

Output: Raw Data/UA/Paid Ads/Cleaned/paid_ads_{gg,all}_cleaned.csv

Usage:
    python scripts/clean_paid_ads.py              # gộp cả 4 kênh
    python scripts/clean_paid_ads.py --file gg    # chỉ 1 kênh (không ghi file gộp)
    python scripts/clean_paid_ads.py --check      # chỉ in độ phủ từng kênh, không ghi gì
    python scripts/clean_paid_ads.py --strict-geo  # dừng nếu chi Google Ads không tra được
                                                  # mã vùng vượt 1% (xem --strict-geo PHẦN_TRĂM)
"""

import pandas as pd
import numpy as np
import json
import os
import sys
import argparse
import re
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from registry import market_codes, markets, project_code  # noqa: E402
from product import (  # noqa: E402
    focus,
    paid_spine_legacy_path,
    paid_spine_path,
    paid_spine_read_path,
    raw_dir,
)

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
PROJECT = focus()
INPUT_DIR = raw_dir("UA", "Paid Ads", code=PROJECT)
OUTPUT_DIR = INPUT_DIR / "Cleaned"
GOOGLE_ADS_DIR = INPUT_DIR / "Google Ads"
GOOGLE_API_PROJECT = os.environ.get("GOOGLE_ADS_PROJECT") or project_code()
# Tỷ giá khai scope=global trong config/data_scopes.json → ở lại gốc repo, dùng chung.
FX_PATH = raw_dir("FX", code=PROJECT) / "usdvnd_daily.csv"

# Spine do script pull sở hữu — đọc-chỉ, KHÔNG BAO GIỜ ghi lại từ đây.
SPINE_FILES = {
    "fb":     paid_spine_read_path("fb", PROJECT),
    "tiktok": paid_spine_read_path("tiktok", PROJECT),
}
SPINE_OWNER = {
    "fb":     "scripts/meta_ads_pull.py",
    "tiktok": "scripts/tiktok_ads_pull.py",
}
ASA_GLOB = f"asa_campaign_daily_usd_{GOOGLE_API_PROJECT}_*.csv"
# Khoá tự nhiên của ASA campaign-daily: mỗi campaign chỉ có ĐÚNG 1 dòng cho 1 ngày.
ASA_KEY_COLS = ("date", "campaignId")
CHANNELS = ["asa", "fb", "gg", "tiktok"]
# Chỉ 2 file này do script NÀY sở hữu; mọi file khác trong Cleaned/ là của script pull.
OWNED_OUTPUTS = {"gg", "all"}

# Kênh tụt quá số ngày này so với kênh mới nhất → cảnh báo TO khi gộp.
STALE_CHANNEL_DAYS = 7
# Kênh phủ dưới tỉ lệ này của khoảng chung → chỉ là LÁT CẮT, dù ngày cuối mới nhất.
NARROW_COVERAGE_RATIO = 0.5
REFRESH_HINT = {
    "google ads": ("python scripts/google_ads_pull.py --preset all --start 2025-01-01 "
                   f"--end <today> --project {GOOGLE_API_PROJECT}"),
    "facebook ads": "python scripts/meta_ads_pull.py --end <today>",
    "tiktok ads": "python scripts/tiktok_ads_pull.py --start 2026-04-01 --end <today>",
    "apple search ads": ("python scripts/asa_pull.py --campaign-daily --start 2025-01-01 "
                         f"--end <today> --project {GOOGLE_API_PROJECT}"),
}

# Chuẩn hóa tên cột chung cho tất cả platforms
COMMON_COLUMNS = [
    "date", "channel", "campaign_name", "adgroup_name", "ad_name",
    "country_code", "country_name", "platform", "type",
    "spend", "impression", "click", "conversion",
    "cpm", "cpc", "cpi", "ctr", "cr",
]

# Rổ thị trường: mã nào ĐỨNG RIÊNG = đúng danh sách khai trong config/markets.json
# (tier core & active), đọc lúc chạy — không gõ tay lần thứ hai.
# Bảng gõ cứng cũ ép "DE"/"FR" → Other kể cả sau khi hai thị trường đó lên core, dồn
# 731.273.378 đ của DE (phần lớn là Apple Search Ads, không liên quan Google) và 4.266.775 đ
# của FR vào rổ Other; CN thì không có dòng nào (đo 26/08/2026, toàn danh mục 12 sản phẩm).
# MY/NP/PH trước đây tự-ánh-xạ trong bảng gõ cứng dù CHƯA có bản ghi thị trường nào: nay theo
# registry nên về rổ Other (MY 8.078.259 đ toàn danh mục) — _assign_market in rõ số tiền mỗi
# lượt chạy; muốn chúng đứng riêng thì khai bản ghi trong config/markets.json.
MARKET_MAP = {code: code for code in market_codes()}
MARKET_MAP["GLOBAL"] = "GLOBAL"

# Bảng tra mã vùng Google Ads (geographicView.countryCriterionId) → (mã ISO alpha-2, tên nước).
GEO_TARGETS_PATH = BASE_DIR / "config" / "google_geo_targets.json"
# Thẻ tạm cho mã vùng chưa khai — xem _country_code_from_criterion.
UNKNOWN_GEO_PREFIX = "?crit:"
# Ngưỡng mặc định của --strict-geo: phần chi Google Ads không tra được mã vùng. Đặt 1% vì
# phần chưa tra được đo được hiện là 0,009% tổng chi (2 mã: 2736, 2900) — vượt 1% nghĩa là
# Google đổi bộ mã, không phải nhiễu lẻ.
STRICT_GEO_DEFAULT_PCT = 1.0
_strict_geo_pct: float | None = None  # đặt trong main() theo cờ --strict-geo


class StrictGeoError(RuntimeError):
    """--strict-geo chặn lượt chạy vì quá nhiều chi tiêu không tra được mã vùng."""


def _load_geo_targets() -> dict:
    """Đọc bảng tra mã vùng Google từ config/google_geo_targets.json.

    Vì sao đọc bảng TĨNH thay vì tính 2000 + số ISO-3166 lúc chạy: bảng đọc được và soát được
    bằng mắt, còn mã Google không khớp quy luật (đã gặp 2736 và 2900 trên đĩa) thì phải để cổng
    cảnh báo bắt, không được lặng lẽ suy ra một quốc gia không có thật.
    """
    if not GEO_TARGETS_PATH.exists():
        raise FileNotFoundError(
            f"Không thấy bảng mã vùng {GEO_TARGETS_PATH.relative_to(BASE_DIR).as_posix()}. "
            "File này PHẢI được commit — không có nó thì mọi chi tiêu Google Ads mất mã quốc gia."
        )
    table = json.loads(GEO_TARGETS_PATH.read_text(encoding="utf-8")).get("countries") or {}
    if not table:
        raise ValueError(
            f"{GEO_TARGETS_PATH.relative_to(BASE_DIR).as_posix()} thiếu khối 'countries'.")
    out = {}
    for crit, value in table.items():
        # Khuôn giá trị "<ISO alpha-2>|<tên tiếng Anh>" (khối _khuôn_giá_trị trong file giải
        # thích vì sao không tách thành hai trường). Sai khuôn thì báo lỗi ngay, đừng để một
        # dòng lạ lặng lẽ biến thành mã quốc gia rác trong dữ liệu sạch.
        code, sep, name = str(value).partition("|")
        if not sep or len(code) != 2 or not code.isupper():
            raise ValueError(
                f"{GEO_TARGETS_PATH.relative_to(BASE_DIR).as_posix()}: mã vùng {crit} khai sai "
                f"khuôn '<ISO alpha-2>|<tên>': {value!r}")
        out[str(crit)] = (code, name)
    return out


# Nguồn nước của Google Ads là criterion id, không phải mã ISO. Trước 26/08/2026 chỉ khai 5 mã
# (JP/VN/TW/ID/US) và mã lạ thì GIỮ NGUYÊN DẠNG SỐ trong cột country_code → 2.156.811.720 đ của
# 125 mã vùng ngồi trong rổ Other, mọi phép lọc theo thị trường trượt hết (KR 1.433.839.775 đ ·
# DE 316.428.298 đ · TH 138.279.925 đ · HK 114.193.517 đ · FR 19.764.657 đ).
GOOGLE_COUNTRY_CRITERION_MAP = _load_geo_targets()

# Tên nước: thị trường đã khai lấy tên từ registry (nguồn chuẩn), phần còn lại lấy từ bảng mã
# vùng Google. Bảng gõ cứng cũ chỉ có 5 nước nên cột country_name của 1.355/20.334 dòng MA rỗng.
COUNTRY_NAME_MAP = {code: name for code, name in GOOGLE_COUNTRY_CRITERION_MAP.values()}
COUNTRY_NAME_MAP.update({m["code"]: m["name_en"]
                         for m in markets(include_inactive=True) if m.get("name_en")})

GOOGLE_PLATFORM_MAP = {
    "and": "Android",
    "android": "Android",
    "adr": "Android",
    "ios": "iOS",
    "iphone": "iOS",
}


def _pick_col(df: pd.DataFrame, *names: str) -> str | None:
    """Return the first matching column, case-insensitive."""
    by_lower = {col.lower(): col for col in df.columns}
    for name in names:
        match = by_lower.get(name.lower())
        if match:
            return match
    return None


def _google_ads_api_files(preset: str) -> list[Path]:
    """MỌI file phủ-toàn-kỳ của preset — mỗi TÀI KHOẢN Google Ads một file.

    Bản kéo dưới MCC ghi một file cho mỗi tài khoản con; sản phẩm chạy ở hai tài khoản sẽ có hai
    file. Chỉ lấy một file là mất hẳn phần chi của tài khoản kia (sự cố 23/08/2026: HA/HJ/HKR/HC).
    """
    pattern = f"google_ads_{preset}_*_{GOOGLE_API_PROJECT}_*.csv"
    span_re = re.compile(
        rf"_{re.escape(GOOGLE_API_PROJECT)}_(\d{{4}}-\d{{2}}-\d{{2}})_(\d{{4}}-\d{{2}}-\d{{2}})$")
    best: dict[str, tuple] = {}
    scoped = []
    for path in GOOGLE_ADS_DIR.glob(pattern):
        m = span_re.search(path.stem)
        if not m:
            scoped.append(path)
            continue
        # Tài khoản khai cho sản phẩm nhưng không chạy campaign nào của nó → bản kéo là file RỖNG
        # (chỉ BOM + xuống dòng). Bỏ qua kèm dòng in, đừng để nó làm sập cả mẻ gộp.
        try:
            pd.read_csv(path, nrows=1)
        except pd.errors.EmptyDataError:
            print(f"    (bo qua file rong - tai khoan khong co du lieu cho {GOOGLE_API_PROJECT}: {path.name})")
            continue
        # mã tài khoản nằm giữa tên preset và mã sản phẩm
        acct = path.stem.split(f"_{GOOGLE_API_PROJECT}_")[0].rsplit("_", 1)[-1]
        span = (pd.Timestamp(m.group(2)) - pd.Timestamp(m.group(1))).days
        key = (span, m.group(2), path.stat().st_mtime)
        if acct not in best or key > best[acct][0]:
            best[acct] = (key, path)
    if not best:
        hint = (f" (bỏ qua {len(scoped)} file kéo theo thị trường riêng: "
                f"{', '.join(x.name for x in scoped[:3])})" if scoped else "")
        raise FileNotFoundError(
            f"No project-wide Google Ads API file found: {GOOGLE_ADS_DIR / pattern}{hint}")
    return [v[1] for v in sorted(best.values(), key=lambda v: -v[0][0])]


def _latest_google_ads_api_file(preset: str) -> Path:
    """Pick the freshest PROJECT-WIDE Google Ads API export for a given preset.

    Bẫy đã dính 17/08/2026: thư mục còn file kéo AD-HOC theo 1 thị trường
    (`..._{PROJECT}_JP_2026-07-23_2026-08-11.csv`). File đó có ngày cuối MỚI HƠN bản
    full-range nên cách chọn cũ (xếp theo ngày cuối) lấy nhầm nó → file gộp chỉ còn
    20 dòng JP, chi tiêu Google Ads tụt từ ~1,9 tỷ xuống 31,7 triệu mà không báo lỗi.
    Nay bắt buộc ngay sau mã dự án phải là NGÀY (loại file có hậu tố thị trường),
    và xếp theo ĐỘ DÀI PHỦ trước, rồi mới tới ngày cuối.
    """
    pattern = f"google_ads_{preset}_*_{GOOGLE_API_PROJECT}_*.csv"
    span_re = re.compile(
        rf"_{re.escape(GOOGLE_API_PROJECT)}_(\d{{4}}-\d{{2}}-\d{{2}})_(\d{{4}}-\d{{2}}-\d{{2}})$")

    scoped, files = [], []
    for path in GOOGLE_ADS_DIR.glob(pattern):
        m = span_re.search(path.stem)
        if m:
            files.append((path, m.group(1), m.group(2)))
        else:
            scoped.append(path)

    if not files:
        hint = (f" (bỏ qua {len(scoped)} file kéo theo thị trường riêng: "
                f"{', '.join(p.name for p in scoped[:3])})" if scoped else "")
        raise FileNotFoundError(
            f"No project-wide Google Ads API file found: {GOOGLE_ADS_DIR / pattern}{hint}")

    def sort_key(item):
        path, start, end = item
        span = (pd.Timestamp(end) - pd.Timestamp(start)).days
        return span, end, path.stat().st_mtime

    return max(files, key=sort_key)[0]


def _criterion_id(value) -> str:
    if pd.isna(value):
        return ""
    text = str(value).strip()
    match = re.fullmatch(r"(\d+)(?:\.0)?", text)
    return match.group(1) if match else text


def _country_code_from_criterion(value) -> str:
    """Mã vùng Google → mã quốc gia ISO alpha-2, tra bảng tĩnh config/google_geo_targets.json.

    Mã chưa khai KHÔNG còn được giữ nguyên dạng SỐ: cột country_code chứa '2410'/'2764' làm
    mọi phép lọc theo thị trường trượt hết mà không báo gì (2,16 tỷ đ ngồi sai chỗ hơn một
    năm). Nay trả về THẺ TẠM `?crit:<mã>`; bước phân bổ đổi thẻ thành rổ Other VÀ cộng số tiền
    của từng mã để in cảnh báo — giữ mã lại trong thẻ chính là để cảnh báo gọi được tên nó.
    """
    criterion_id = _criterion_id(value)
    if not criterion_id:
        return "Other"
    hit = GOOGLE_COUNTRY_CRITERION_MAP.get(criterion_id)
    return hit[0] if hit else UNKNOWN_GEO_PREFIX + criterion_id


def _normalize_google_platform(value) -> str:
    if pd.isna(value):
        return ""
    token = re.sub(r"[^A-Za-z]", "", str(value)).lower()
    return GOOGLE_PLATFORM_MAP.get(token, "")


def _parse_google_platform(campaign_name) -> str:
    if pd.isna(campaign_name):
        return ""
    for token in re.split(r"[_ ]+", str(campaign_name).strip()):
        platform = _normalize_google_platform(token)
        if platform:
            return platform
    return ""


def _safe_ratio(numerator, denominator, multiplier: float = 1.0):
    return np.where(denominator > 0, numerator / denominator * multiplier, np.nan)


def _report_unmapped_geo(spend_by_crit: dict, rows_by_crit: dict, total_spend: float) -> None:
    """In cảnh báo cho phần chi Google Ads không tra được mã vùng, và chặn nếu --strict-geo.

    Vì sao phải có: mã vùng lạ trước đây rơi vào rổ Other KHÔNG một dòng cảnh báo nào — chính
    sự im lặng đó để 2.156.811.720 đ ngồi sai thị trường suốt hơn một năm. Cảnh báo phải kèm
    SỐ TIỀN, vì "3 mã chưa khai" thì không ai ưu tiên, còn "57 triệu đ của Hàn Quốc" thì có.
    """
    if not spend_by_crit:
        return
    bad = sum(spend_by_crit.values())
    pct = (bad / total_spend * 100) if total_spend > 0 else 100.0
    print(f"    ⚠️  {len(spend_by_crit)} mã vùng Google chưa khai trong "
          f"config/google_geo_targets.json → chi tiêu dồn vào rổ Other: {bad:,.0f} đ "
          f"({pct:.3f}% chi Google Ads)")
    for crit, amount in sorted(spend_by_crit.items(), key=lambda kv: -kv[1]):
        print(f"        criterion {crit}: {rows_by_crit.get(crit, 0):,} dòng / {amount:,.0f} đ")
    print("        Khai thêm mã vào config/google_geo_targets.json rồi chạy lại (khối "
          "_mã_gặp_trên_đĩa_chưa_khai nói rõ mã nào CỐ Ý để trống và vì sao).")
    if _strict_geo_pct is not None and pct > _strict_geo_pct:
        raise StrictGeoError(
            f"chi tiêu không tra được mã vùng {pct:.3f}% > ngưỡng {_strict_geo_pct:g}% "
            f"({bad:,.0f} đ) — khai mã vào config/google_geo_targets.json rồi chạy lại")


def _assign_market(df: pd.DataFrame, label: str) -> pd.Series:
    """Gán rổ thị trường, và KHÔNG im lặng về phần rơi vào Other.

    Vì sao phải in: bảng thị trường vẫn hiện đủ tên nên rổ Other phồng lên không ai thấy bằng
    mắt — 2,16 tỷ đ (mã vùng Google chưa khai) cộng 731 triệu đ của DE (bị ép vào Other) sống
    hơn một năm mà không một dòng cảnh báo nào. Nay mỗi lượt chạy phải nói rõ tiền của nước nào
    đang nằm trong Other để người chạy quyết định: khai thị trường, hay chấp nhận.
    """
    market = df["country_code"].map(MARKET_MAP).fillna("Other")
    other = df.loc[market == "Other"]
    if len(other):
        by_code = (other.groupby(other["country_code"].fillna("").replace("", "(trống)"))
                   ["spend"].sum().sort_values(ascending=False))
        head = " · ".join(f"{code} {amount:,.0f} đ" for code, amount in by_code.head(8).items())
        tail = f" … +{len(by_code) - 8} nước nữa" if len(by_code) > 8 else ""
        print(f"    Rổ Other ({label}): {len(other):,} dòng / {other['spend'].sum():,.0f} đ "
              f"— nước chưa khai là thị trường core trong config/markets.json: {head}{tail}")
    return market


def _asa_files() -> list[Path]:
    """Mọi bản kéo ASA campaign-daily của dự án, xếp CŨ → MỚI theo khoảng ngày trong tên.

    Vì sao gộp thay vì chọn một file (đo 22/08/2026): cách cũ xếp theo NGÀY KẾT THÚC nên
    bản kéo 31 ngày (2026-07-20→08-19) thắng bản 585 ngày (2025-01-01→08-08) — nạp đúng
    273/4.894 dòng, bỏ sót 94,9% chi Apple Search Ads mà không một dòng cảnh báo nào.
    KHÔNG bản kéo nào phủ hết: bản dài thiếu 11 ngày cuối, bản ngắn thiếu 19 tháng đầu.
    Xếp cũ → mới để lúc khử trùng bản MỚI ghi đè bản cũ — Apple còn chốt lại số của vài
    ngày cuối (đã đo 27 khoá lệch giữa các bản kéo, bản mới luôn là bản đã chốt).
    """
    files = list(OUTPUT_DIR.glob(ASA_GLOB))
    if not files:
        raise FileNotFoundError(
            f"Không thấy ASA campaign daily: {OUTPUT_DIR / ASA_GLOB}. "
            f"Chạy `python scripts/asa_pull.py --campaign-daily --start <s> --end <e> --project {GOOGLE_API_PROJECT}`."
        )

    def sort_key(path: Path):
        match = re.search(r"_(\d{4}-\d{2}-\d{2})_(\d{4}-\d{2}-\d{2})$", path.stem)
        # Tên không mang khoảng ngày → không biết kéo lúc nào, cho ưu tiên thấp nhất.
        return (match.group(2) if match else "", match.group(1) if match else "", path.stat().st_mtime)

    return sorted(files, key=sort_key)


def _merge_asa_files(files: list[Path]) -> pd.DataFrame:
    """Gộp các bản kéo rồi khử trùng theo khoá tự nhiên; bản kéo mới thắng bản cũ."""
    frames = []
    for path in files:
        part = pd.read_csv(path, encoding="utf-8-sig")
        part["_src"] = path.name
        frames.append(part)
    raw = pd.concat(frames, ignore_index=True)
    rows_read = len(raw)

    key = [col for col in ASA_KEY_COLS if col in raw.columns]
    if len(key) < len(ASA_KEY_COLS):
        # Thiếu cột khoá → chỉ dám bỏ dòng trùng TUYỆT ĐỐI, và nói rõ ra thay vì đoán.
        key = [col for col in raw.columns if col != "_src"]
        print(f"    [!] Thiếu cột khoá {ASA_KEY_COLS} → khử trùng theo toàn bộ cột")

    metric_cols = [c for c in ("impressions", "taps", "installs", "spend") if c in raw.columns]
    restated = 0
    if metric_cols:
        restated = int((raw.groupby(key, dropna=False)[metric_cols].nunique().max(axis=1) > 1).sum())

    merged = raw.drop_duplicates(subset=key, keep="last").reset_index(drop=True)
    # Chứng minh không nhân đôi dòng: sau khử trùng, số dòng PHẢI bằng số khoá duy nhất.
    left = int(merged.duplicated(subset=key).sum())
    if left:
        raise ValueError(f"Khử trùng ASA hỏng: còn {left:,} dòng trùng khoá {'+'.join(key)}")

    print(f"  Gộp {len(files)} bản kéo ASA: {rows_read:,} dòng → {len(merged):,} khoá "
          f"{'+'.join(key)} duy nhất (bỏ {rows_read - len(merged):,} dòng trùng khoá; "
          f"{restated:,} khoá được bản kéo mới chốt lại số → lấy bản mới)")
    return merged


def _load_fx() -> pd.Series:
    """USD→VND theo ngày (forward-fill ngày thiếu; cache do fx_rate.py sinh)."""
    if not FX_PATH.exists():
        raise FileNotFoundError(
            f"Không thấy cache tỷ giá {FX_PATH}. Chạy `python scripts/fx_rate.py --from <s> --to <e>`."
        )
    fx = pd.read_csv(FX_PATH)
    fx["date"] = pd.to_datetime(fx["date"]).dt.date
    return fx.drop_duplicates("date").set_index("date")["rate"].sort_index()


def _apply_fx(dates: pd.Series, fx: pd.Series) -> tuple[pd.Series, int]:
    """Ghép tỷ giá theo ngày; ngày thiếu lấy tỷ giá gần nhất TRƯỚC đó (rồi sau đó)."""
    idx = pd.to_datetime(pd.Series(fx.index))
    lookup = pd.Series(fx.to_numpy(), index=idx).sort_index()
    wanted = pd.to_datetime(dates)
    matched = lookup.reindex(lookup.index.union(wanted.unique())).ffill().bfill()
    rates = wanted.map(matched)
    filled = int((~wanted.isin(idx)).sum())
    return rates, filled


def load_asa_api() -> pd.DataFrame:
    """ASA campaign-daily (USD) → COMMON_COLUMNS (VND, quy đổi theo tỷ giá ngày).

    Nạp HẾT bản kéo có trên đĩa rồi khử trùng — xem `_asa_files` để biết vì sao.
    """
    files = _asa_files()
    print(f"  Loading ASA API: {len(files)} bản kéo, cũ nhất {files[0].name} "
          f"→ mới nhất {files[-1].name}")
    raw = _merge_asa_files(files)
    raw["date"] = pd.to_datetime(raw["date"]).dt.date
    print(f"    Phủ {raw['date'].min()} → {raw['date'].max()} "
          f"({raw['date'].nunique():,} ngày có dữ liệu)")

    currencies = set(str(c).upper() for c in raw.get("currency", pd.Series(["USD"])).dropna().unique())
    if currencies - {"USD"}:
        raise ValueError(f"ASA file có đơn vị ngoài USD ({sorted(currencies)}) — bộ quy đổi chỉ xử lý USD.")

    rates, filled = _apply_fx(raw["date"], _load_fx())
    if filled:
        print(f"    Tỷ giá: {filled:,} dòng dùng tỷ giá ngày gần nhất (ngày đó chưa có trong cache FX)")

    df = pd.DataFrame({
        "date": raw["date"],
        "channel": "apple search ads",
        "campaign_name": raw["campaignName"],
        "adgroup_name": np.nan,
        "ad_name": np.nan,
        "country_code": raw["market"].astype(str).str.upper(),
        "platform": "iOS",
        "type": "install",
        "spend": raw["spend"].astype(float) * rates.to_numpy(),
        "impression": raw["impressions"].astype(float),
        "click": raw["taps"].astype(float),
        "conversion": raw["installs"].astype(float),
    })
    df["country_name"] = df["country_code"].map(COUNTRY_NAME_MAP).fillna(df["country_code"])
    return _finalize(df, "asa")


def load_spine(name: str) -> pd.DataFrame:
    """Đọc spine do script pull sở hữu (đã đúng schema chung). CHỈ ĐỌC."""
    filepath = SPINE_FILES[name]
    if not filepath.exists():
        raise FileNotFoundError(
            f"Không thấy spine {filepath.name}. Chạy `python {SPINE_OWNER[name]}` để pull trước."
        )
    print(f"  Loading spine {filepath.name} (chỉ đọc — owner: {SPINE_OWNER[name]})...")
    df = pd.read_csv(filepath)
    df["date"] = pd.to_datetime(df["date"]).dt.date
    return _finalize(df, name)


def _finalize(df: pd.DataFrame, name: str) -> pd.DataFrame:
    """Bỏ dòng zero-spend, tính lại tỉ lệ, map market, chuẩn hoá cột + sort."""
    before = len(df)
    df = df[df["spend"].fillna(0) > 0].copy()
    removed = before - len(df)
    if before:
        print(f"    Removed {removed:,} zero-spend rows ({removed / before * 100:.1f}%)")

    df["ctr"] = _safe_ratio(df["click"], df["impression"])
    df["cr"] = _safe_ratio(df["conversion"], df["click"])
    df["cpm"] = _safe_ratio(df["spend"], df["impression"], 1000.0)
    df["cpc"] = _safe_ratio(df["spend"], df["click"])
    df["cpi"] = _safe_ratio(df["spend"], df["conversion"])

    df["market"] = _assign_market(df, name)

    output_cols = COMMON_COLUMNS + ["market"]
    for col in output_cols:
        if col not in df.columns:
            df[col] = np.nan
    df = df[output_cols]
    df = df.sort_values(["date", "channel", "country_code", "campaign_name"]).reset_index(drop=True)
    print(f"    Output: {len(df):,} rows")
    return df


def _idstr(value) -> str:
    """Mã campaign về dạng chuỗi số thuần.

    pandas đọc cột id có ô trống thành float nên "22363417419" biến thành "22363417419.0";
    khớp hai bản kéo bằng chuỗi thô sẽ trượt hết (đo 23/08/2026: MA mất toàn bộ phân bổ địa lý).
    """
    if value is None:
        return ""
    text = str(value).strip()
    if text.endswith(".0"):
        text = text[:-2]
    return text


def _read_google_preset(preset: str, key_cols: list) -> pd.DataFrame:
    """Gộp mọi file của một preset (mỗi tài khoản một file) + khử trùng theo khoá đã cho."""
    paths = _google_ads_api_files(preset)
    print(f"  Google Ads {preset}: {len(paths)} file - "
          f"{', '.join(x.name for x in paths)}")
    frames = [pd.read_csv(path) for path in paths]
    df = pd.concat(frames, ignore_index=True) if len(frames) > 1 else frames[0]
    keys = [c for c in key_cols if c in df.columns]
    if keys:
        before = len(df)
        df = df.drop_duplicates(subset=keys, keep="first")
        if before != len(df):
            print(f"    khu trung {before - len(df)} dong lap giua cac ban keo")
    return df


def load_google_ads_api() -> pd.DataFrame:
    """Chi lấy từ bản campaign (đúng tổng), nước lấy từ bản địa lý (chỉ để chia tỉ trọng)."""
    camp = _read_google_preset("campaign_daily", ["segments.date", "campaign.id"])

    date_col = _pick_col(camp, "segments.date")
    campaign_col = _pick_col(camp, "campaign.name")
    camp_id_col = _pick_col(camp, "campaign.id")
    platform_col = _pick_col(camp, "camp_platform")
    store_col = _pick_col(camp, "app_store")
    appid_col = _pick_col(camp, "app_id")
    camp_country_col = _pick_col(camp, "camp_country")
    spend_col = _pick_col(camp, "metrics.costMicros", "metrics.cost_micros")
    impression_col = _pick_col(camp, "metrics.impressions")
    click_col = _pick_col(camp, "metrics.clicks")
    conversion_col = _pick_col(camp, "metrics.conversions")

    required = {
        "segments.date": date_col, "campaign.name": campaign_col,
        "metrics.costMicros": spend_col, "metrics.impressions": impression_col,
        "metrics.clicks": click_col, "metrics.conversions": conversion_col,
    }
    missing = [label for label, col in required.items() if not col]
    if missing:
        raise ValueError("campaign_daily thieu cot bat buoc: " + ", ".join(missing))

    # --- tỉ trọng nước: TÍNH THEO TỪNG FILE, mỗi file tự chọn khoá tốt nhất của nó
    w_by_id: dict = {}
    w_by_name: dict = {}
    try:
        geo_paths = _google_ads_api_files("geo_daily")
    except FileNotFoundError:
        geo_paths = []
        print("    (khong co ban dia ly - nuoc suy tu tien to ten campaign)")
    for path in geo_paths:
        g = pd.read_csv(path)
        g_date = _pick_col(g, "segments.date")
        g_crit = _pick_col(g, "geographicView.countryCriterionId",
                           "geographic_view.country_criterion_id")
        g_spend = _pick_col(g, "metrics.costMicros", "metrics.cost_micros")
        g_id = _pick_col(g, "campaign.id")
        g_name = _pick_col(g, "campaign.name")
        if not (g_date and g_crit and g_spend and (g_id or g_name)):
            print(f"    bo qua {path.name}: thieu cot de tinh ti trong")
            continue
        key_col, target = (g_id, w_by_id) if g_id else (g_name, w_by_name)
        gg = g[[g_date, key_col, g_crit, g_spend]].copy()
        gg.columns = ["d", "k", "crit", "sp"]
        gg["sp"] = pd.to_numeric(gg["sp"], errors="coerce").fillna(0.0)
        gg = gg[gg["sp"] > 0]
        gg["country"] = gg["crit"].map(_country_code_from_criterion)
        norm = _idstr if key_col == g_id else (lambda v: str(v))
        for (d, k), grp in gg.groupby(["d", "k"], sort=False):
            tot = float(grp["sp"].sum())
            if tot <= 0:
                continue
            key = (str(d)[:10], norm(k))
            if key in target:
                continue
            target[key] = [(c, float(v) / tot)
                           for c, v in grp.groupby("country")["sp"].sum().items()]
    print(f"    ti trong dia ly: {len(w_by_id)} campaign-ngay theo id, "
          f"{len(w_by_name)} theo ten campaign")

    parsed_platform = camp[campaign_col].map(_parse_google_platform).replace("", np.nan)
    store_plat = None
    if store_col:
        store_plat = camp[store_col].astype("string").str.upper().map(
            {"GOOGLE_APP_STORE": "Android", "APPLE_APP_STORE": "iOS"})
    if store_plat is None and appid_col:
        def _from_appid(v):
            t = str(v).strip()
            if t.isdigit():
                return "iOS"
            if "." in t:
                return "Android"
            return np.nan
        store_plat = camp[appid_col].map(_from_appid)
    declared = (camp[platform_col].map(_normalize_google_platform).replace("", np.nan)
                if platform_col else pd.Series(np.nan, index=camp.index))
    platform_series = declared
    if store_plat is not None:
        platform_series = store_plat.combine_first(platform_series)
    platform_series = platform_series.combine_first(parsed_platform)
    platform_series = platform_series.reset_index(drop=True)

    fallback_country = ((camp[camp_country_col].astype("string").str.upper().fillna(""))
                        if camp_country_col else pd.Series("", index=camp.index))
    fallback_country = fallback_country.reset_index(drop=True)
    camp = camp.reset_index(drop=True)

    rows = []
    n_alloc = n_fallback = 0
    # Chi tiêu của mã vùng chưa khai — cộng ĐÚNG số tiền đã phân bổ (không phải số trong bản
    # địa lý, bản đó chỉ dùng để chia tỉ trọng) để cảnh báo nói được con số người đọc kiểm được.
    unmapped_spend: dict[str, float] = {}
    unmapped_rows: dict[str, int] = {}
    for i in range(len(camp)):
        r = camp.iloc[i]
        d_raw = pd.to_datetime(r[date_col], errors="coerce")
        d = str(d_raw.date()) if pd.notna(d_raw) else ""
        cid = _idstr(r[camp_id_col]) if camp_id_col else ""
        spend = float(pd.to_numeric(r[spend_col], errors="coerce") or 0)
        impr = float(pd.to_numeric(r[impression_col], errors="coerce") or 0)
        clicks = float(pd.to_numeric(r[click_col], errors="coerce") or 0)
        conv = float(pd.to_numeric(r[conversion_col], errors="coerce") or 0)
        parts = w_by_id.get((d, cid)) or w_by_name.get((d, str(r[campaign_col])))
        if not parts:
            fb = fallback_country.iat[i] if i < len(fallback_country) else ""
            parts = [(fb or "Other", 1.0)]
            n_fallback += 1
        else:
            n_alloc += 1
        plat = platform_series.iat[i] if i < len(platform_series) else np.nan
        for country, share in parts:
            country = str(country)
            if country.startswith(UNKNOWN_GEO_PREFIX):
                crit = country[len(UNKNOWN_GEO_PREFIX):]
                unmapped_spend[crit] = unmapped_spend.get(crit, 0.0) + spend * share
                unmapped_rows[crit] = unmapped_rows.get(crit, 0) + 1
                country = "Other"
            rows.append({
                "date": d, "campaign_name": r[campaign_col], "country_code": country,
                "platform": plat, "spend": spend * share, "impression": impr * share,
                "click": clicks * share, "conversion": conv * share,
            })
    print(f"    phan bo theo dia ly {n_alloc} campaign-ngay - don ve nuoc cua ten campaign "
          f"{n_fallback} campaign-ngay")
    df = pd.DataFrame(rows)
    _report_unmapped_geo(unmapped_spend, unmapped_rows, float(df["spend"].sum()) if len(df) else 0.0)

    cleaned = pd.DataFrame({
        "date": pd.to_datetime(df["date"], errors="coerce").dt.date,
        "channel": "google ads",
        "campaign_name": df["campaign_name"],
        "adgroup_name": np.nan,
        "ad_name": np.nan,
        "country_code": df["country_code"],
        "platform": df["platform"].fillna("Android"),
        "type": "install",
        "spend": pd.to_numeric(df["spend"], errors="coerce").fillna(0.0),
        "impression": pd.to_numeric(df["impression"], errors="coerce").fillna(0.0),
        "click": pd.to_numeric(df["click"], errors="coerce").fillna(0.0),
        "conversion": pd.to_numeric(df["conversion"], errors="coerce").fillna(0.0),
    })
    cleaned["country_name"] = cleaned["country_code"].map(COUNTRY_NAME_MAP).fillna("")
    cleaned["market"] = _assign_market(cleaned, "google ads")

    before = len(cleaned)
    cleaned = cleaned[cleaned["date"].notna()].copy()
    invalid_dates = before - len(cleaned)
    if invalid_dates:
        print(f"    Removed {invalid_dates:,} rows with invalid date")

    before = len(cleaned)
    cleaned = cleaned[cleaned["spend"] > 0].copy()
    removed = before - len(cleaned)
    pct = removed / before * 100 if before else 0
    print(f"    Removed {removed:,} zero-spend rows ({pct:.1f}%)")

    dimensions = [
        "date", "channel", "campaign_name", "adgroup_name", "ad_name",
        "country_code", "country_name", "platform", "type", "market",
    ]
    cleaned = (
        cleaned.groupby(dimensions, dropna=False, as_index=False)
        .agg({
            "spend": "sum",
            "impression": "sum",
            "click": "sum",
            "conversion": "sum",
        })
    )

    cleaned["cpm"] = _safe_ratio(cleaned["spend"], cleaned["impression"], 1000)
    cleaned["cpc"] = _safe_ratio(cleaned["spend"], cleaned["click"])
    cleaned["cpi"] = _safe_ratio(cleaned["spend"], cleaned["conversion"])
    cleaned["ctr"] = _safe_ratio(cleaned["click"], cleaned["impression"])
    cleaned["cr"] = _safe_ratio(cleaned["conversion"], cleaned["click"])

    output_cols = COMMON_COLUMNS + ["market"]
    cleaned = cleaned[output_cols]
    cleaned = cleaned.sort_values(["date", "channel", "country_code", "campaign_name"]).reset_index(drop=True)

    print(f"    Output: {len(cleaned):,} rows")
    return cleaned


def load_and_clean(name: str) -> pd.DataFrame:
    """Route 1 kênh về đúng NGUỒN CHUẨN của nó (xem docstring đầu file)."""
    if name == "gg":
        return load_google_ads_api()
    if name == "asa":
        return load_asa_api()
    if name in SPINE_FILES:
        return load_spine(name)
    raise ValueError(f"Kênh không nhận diện: {name}. Hợp lệ: {', '.join(CHANNELS)}")


def print_summary(df: pd.DataFrame, name: str):
    """In summary stats sau khi clean."""
    print(f"\n  === {name.upper()} Summary ===")
    print(f"  Rows: {len(df):,}")
    print(f"  Date range: {df['date'].min()} -> {df['date'].max()}")
    print(f"  Markets: {sorted(df['market'].unique())}")
    print(f"  Total spend: {df['spend'].sum():,.0f} VND")
    print(f"  Total conversions: {df['conversion'].sum():,.0f}")

    # Metrics quality
    print(f"  CTR coverage: {df['ctr'].notna().sum()}/{len(df)} ({df['ctr'].notna().mean()*100:.1f}%)")
    print(f"  CR coverage:  {df['cr'].notna().sum()}/{len(df)} ({df['cr'].notna().mean()*100:.1f}%)")
    print(f"  CPI coverage: {df['cpi'].notna().sum()}/{len(df)} ({df['cpi'].notna().mean()*100:.1f}%)")


def coverage_gate(merged: pd.DataFrame) -> tuple[list[str], list, list]:
    """Cổng độ tươi: chấm theo DỮ LIỆU THỰC NẠP, không chỉ theo ngày cuối.

    Bẫy 1 (cũ): file gộp trông "tới 22/07" nhưng ASA/Meta chỉ tới 31/03, TikTok tới
    16/03 → phân tích đọc file gộp thấy 3 kênh này bằng 0 từ T4.
    Bẫy 2 (đo 22/08/2026): cổng đọc NGƯỢC tình hình — kênh chỉ nạp được 31/686 ngày lại
    đứng đầu bảng với "trễ 0d", còn 3 kênh đủ ngày bị gắn TỤT. Ngày cuối mới KHÔNG có
    nghĩa là dữ liệu đủ. Nay in kèm khoảng nạp được + số ngày có số + phần trăm phủ
    khoảng chung; kênh chỉ là LÁT CẮT bị gắn HẸP.

    Trả (dòng để in, danh sách kênh TỤT, danh sách kênh HẸP) — tách hàm để kiểm được cả
    hai nhánh mà không phải dựng lại dữ liệu trên đĩa.
    """
    # Sản phẩm chưa chạy kênh trả phí nào thì `merged` rỗng: groupby ra bảng rỗng, min/max
    # trả NaN (float) và phép trừ ngày chết bằng AttributeError — cả bước GỘP đổ theo, nên
    # sản phẩm đó không bao giờ có file gộp (đo 26/08/2026 với một app mới, chưa chạy ads).
    # Không có kênh nào thì không có gì để chấm: trả bảng trống, không phải lỗi.
    if merged.empty or "channel" not in merged.columns:
        return (["\n  Độ phủ từng kênh: (chưa có dòng paid ads nào — sản phẩm chưa chạy kênh trả phí)"], [], [])
    per_channel = merged.groupby("channel")["date"].agg(["min", "max", "count", "nunique"])
    if per_channel.empty:
        return (["\n  Độ phủ từng kênh: (chưa có dòng paid ads nào — sản phẩm chưa chạy kênh trả phí)"], [], [])
    newest = per_channel["max"].max()
    oldest = per_channel["min"].min()
    union_days = (newest - oldest).days + 1
    lines = [f"\n  Độ phủ từng kênh (khoảng chung {oldest} → {newest}, {union_days:,} ngày):"]
    stale, narrow = [], []
    for ch, row in per_channel.sort_values("max").iterrows():
        lag = (newest - row["max"]).days
        span = (row["max"] - row["min"]).days + 1
        cover = span / union_days if union_days else 0.0
        marks = []
        if lag > STALE_CHANNEL_DAYS:
            marks.append("TỤT")
            stale.append((ch, row["max"], lag))
        if cover < NARROW_COVERAGE_RATIO:
            marks.append("HẸP")
            narrow.append((ch, row["min"], row["max"], cover))
        mark = ("  ← " + " + ".join(marks)) if marks else ""
        lines.append(f"    {ch:20s} {row['min']} → {row['max']}  ({row['count']:,} dòng, "
                     f"{row['nunique']:,} ngày có số, phủ {cover * 100:.0f}% khoảng chung, "
                     f"trễ {lag}d){mark}")
    if stale:
        lines.append(f"\n  ⚠️  {len(stale)} kênh tụt >{STALE_CHANNEL_DAYS} ngày so với "
                     f"kênh mới nhất ({newest}).")
        lines.append("      File gộp sẽ cho chi tiêu = 0 ở khoảng ngày thiếu → refresh nguồn "
                     "trước khi phân tích:")
        for ch, mx, lag in stale:
            lines.append(f"        - {ch}: mới tới {mx} (trễ {lag}d) → "
                         f"{REFRESH_HINT.get(ch, 'xem scripts/README.md')}")
    if narrow:
        lines.append(f"\n  ⚠️  {len(narrow)} kênh chỉ phủ <{NARROW_COVERAGE_RATIO:.0%} "
                     "khoảng chung — số nạp được là LÁT CẮT, không phải cả kỳ:")
        for ch, mn, mx, cover in narrow:
            lines.append(f"        - {ch}: chỉ có {mn} → {mx} ({cover * 100:.0f}%). Ngoài lát "
                         f"cắt đó kênh ra 0 chi tiêu dù thực tế có chạy → "
                         f"{REFRESH_HINT.get(ch, 'xem scripts/README.md')}")
    return lines, stale, narrow


def main():
    parser = argparse.ArgumentParser(description="Gộp paid ads 4 kênh từ nguồn chuẩn (API pull)")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--file", choices=CHANNELS,
                        help="Chỉ xử lý 1 kênh (asa, fb, gg, tiktok) — không ghi file gộp")
    parser.add_argument("--check", action="store_true",
                        help="Chỉ in độ phủ từng kênh, KHÔNG ghi file nào")
    parser.add_argument("--strict-geo", nargs="?", type=float, const=STRICT_GEO_DEFAULT_PCT,
                        default=None, metavar="PHẦN_TRĂM",
                        help=("Dừng lượt chạy (không ghi file) nếu phần chi Google Ads không tra "
                              f"được mã vùng vượt ngưỡng — mặc định {STRICT_GEO_DEFAULT_PCT:g}%% "
                              "tổng chi kênh"))
    args = parser.parse_args()

    global _strict_geo_pct
    _strict_geo_pct = args.strict_geo

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    files_to_process = [args.file] if args.file else CHANNELS
    all_dfs = []

    print("=" * 60)
    print("PAID ADS — GỘP TỪ NGUỒN CHUẨN" + (" [CHECK, không ghi]" if args.check else ""))
    print("=" * 60)

    missing_channels = []
    for name in files_to_process:
        print(f"\n[{name.upper()}]")
        try:
            df = load_and_clean(name)
        except StrictGeoError as exc:
            # Cổng --strict-geo: dừng SẠCH, không ghi byte nào — khác hẳn nhánh "bỏ qua kênh"
            # dưới đây, vì ở đây dữ liệu CÓ nhưng đang gắn sai thị trường.
            print(f"\n  ✗ DỪNG (--strict-geo): {exc}")
            return 2
        except (FileNotFoundError, SystemExit) as exc:
            # Kênh chưa nối cho SẢN PHẨM NÀY (vd chỉ chạy Apple Search Ads + Google Ads).
            # Bỏ qua kênh, KHÔNG dừng cả lượt gộp — dừng ở đây thì sản phẩm không có file
            # gộp nào và mọi phân tích paid của nó đọc ra rỗng dù dữ liệu kênh khác có thật.
            missing_channels.append(name)
            print(f"  -> BỎ QUA kênh {name}: không có nguồn cho sản phẩm này ({str(exc)[:120]})")
            continue
        print_summary(df, name)

        # Chỉ ghi per-channel cho kênh script này SỞ HỮU. fb/tiktok spine là của
        # script pull → ghi lại = clobber data tươi (sự cố 05/08/2026).
        if args.check:
            pass
        elif name in OWNED_OUTPUTS:
            out_path = paid_spine_path(name, PROJECT)
            df.to_csv(out_path, index=False)
            print(f"  -> Saved: {out_path.relative_to(BASE_DIR)}")
        else:
            owner = SPINE_OWNER.get(name, "script pull của kênh")
            print(f"  -> KHÔNG ghi file per-channel (nguồn do {owner} sở hữu, chỉ đọc)")
        all_dfs.append(df)

    if missing_channels:
        print(f"\n(Đã bỏ qua {len(missing_channels)} kênh chưa nối cho sản phẩm này: "
              f"{', '.join(missing_channels)})")
    if not all_dfs:
        print("\nKhông kênh nào có dữ liệu cho sản phẩm này → không có gì để gộp.")
        return 1

    # Merge tất cả thành 1 file unified
    if len(all_dfs) > 1:
        print(f"\n{'=' * 60}")
        print("MERGING ALL CHANNELS")
        print("=" * 60)
        merged = pd.concat(all_dfs, ignore_index=True)
        merged = merged.sort_values(["date", "channel", "country_code"]).reset_index(drop=True)

        gate_out, stale, narrow = coverage_gate(merged)
        for line in gate_out:
            print(line)

        if args.check:
            print("\n  -> [CHECK] không ghi file gộp.")
            print(f"\n{'=' * 60}\nDONE\n{'=' * 60}")
            return 1 if (stale or narrow) else 0

        out_merged = paid_spine_path("all", PROJECT)
        merged.to_csv(out_merged, index=False)

        print(f"  Total rows: {len(merged):,}")
        print(f"  Date range: {merged['date'].min()} -> {merged['date'].max()}")
        print(f"  Channels: {sorted(merged['channel'].unique())}")
        print(f"  Markets: {sorted(merged['market'].unique())}")
        print(f"  Total spend: {merged['spend'].sum():,.0f} VND")
        print(f"  Total conversions: {merged['conversion'].sum():,.0f}")

        # Spend by channel
        print(f"\n  Spend by channel:")
        channel_spend = merged.groupby("channel")["spend"].sum().sort_values(ascending=False)
        for ch, sp in channel_spend.items():
            pct = sp / channel_spend.sum() * 100
            print(f"    {ch}: {sp:>18,.0f} VND ({pct:.1f}%)")

        # Spend by market
        print(f"\n  Spend by market:")
        market_spend = merged.groupby("market")["spend"].sum().sort_values(ascending=False)
        for mk, sp in market_spend.items():
            pct = sp / market_spend.sum() * 100
            print(f"    {mk}: {sp:>18,.0f} VND ({pct:.1f}%)")

        print(f"\n  -> Saved: {out_merged.relative_to(BASE_DIR)}")

    print(f"\n{'=' * 60}")
    print("DONE")
    print("=" * 60)
    return 0


if __name__ == "__main__":
    sys.exit(main())
