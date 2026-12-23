"""
parse_busmetrics_v2.py — Parse Business Metrics format MỚI (v2, monthly export) → per-market × per-platform CSV.

Format v2 (từ ~06/2026 trở đi):
  - 1 sheet "Export", granularity THÁNG (Month_Year = mùng 1 mỗi tháng)
  - Mỗi dòng = (Month_Year, Country, Platform) cho TẤT CẢ ~218 quốc gia × 3 platform
  - Lẫn các dòng tổng: Country=NaN / Platform=NaN / "Total" / dòng caption filter → BỎ
  - Cột ME gộp: chỉ có ME Tổng, ME Ads Install, ME Ads Non-Install, Thuế.
    Booking + Branding bị GỘP ẩn trong ME Tổng, và bị LẶP NGUYÊN GIÁ trên cả 3 platform
    (vd JP T4/2026 = 4.017.600 xuất hiện y hệt ở Android + iOS + Web).
    → Nếu sum 3 platform sẽ đếm overhead 3 lần. Script TÁCH overhead ra file riêng.

Script làm:
  1. Đọc sheet Export, drop aggregate/caption rows.
  2. Bucket country → danh sách thị trường của view `bm_parse` trong config/markets.json
     (phần còn lại gộp vào Other). KHÔNG gõ cứng: mở thêm thị trường là chỉ sửa khai báo.
  3. Tính overhead per (country, month) = residual (ME Tổng − AdsInstall − AdsNonInstall − Thuế),
     lấy 1 lần (giống nhau across platform) → cộng dồn theo market → file overhead riêng.
  4. Per-platform ME tổng = AdsInstall + AdsNonInstall + Thuế (ĐÃ loại overhead → không lặp 3 lần,
     khớp semantics file daily 2025/Q1).
  5. Tính derived: ARPU, ARPPU, %CR_Tổng, CPI tổng, CPI Ads, Me/Re, Me/Re NoAdmob,
     CAC (= ME tổng/Số đơn), LTV/CAC (= Re/ME tổng), LTV/CAC NoAdmob (= (Re−Admob)/ME tổng).
  6. UPSERT vào file quý {CODE}_busMetrics_{market}_{platform}_Q{q}_{year}.csv (theo Date) →
     extract_bm_period.py đọc được ngay (find_bm_file thử stem _Q{q}_{year}).
  7. Xuất overhead file {CODE}_busMetrics_Overhead_{year}.csv + in summary market-combined.

Cách dùng:
    python scripts/parse_busmetrics_v2.py --input BusmetricsT4T5.xlsx
    python scripts/parse_busmetrics_v2.py --input "Raw Data/Business Metrics/2026/<file>.xlsx" --dry-run

Lưu ý: Booking vs Branding KHÔNG tách được từ format v2 (gộp chung). Cột ME Booking/ME Branding
trong per-platform CSV để trống (NaN) — chờ map từ nguồn Booking riêng. Overhead file giữ tổng gộp.

CỔNG HẠT DỮ LIỆU (bắt buộc, chạy cả khi --dry-run): bộ này ghi hạt THÁNG, trong khi
scripts/powerbi_api_pull.py ghi hạt NGÀY vào CÙNG tên file. Trộn hai hạt vào nhau làm doanh thu
tháng phồng ~1,9x mà số dòng không đổi (đo thật: JP × iOS T7/2026 563.970.622 → 1.090.835.013),
và làm mất các cột endpoint mới thêm (Transfer, FO). Vì vậy trước khi ghi byte đầu tiên,
preflight_targets() soi mọi file đích; thấy dấu hiệu cây hạt NGÀY thì DỪNG SẠCH, không ghi gì.
"""

import argparse
import json
import re
import sys
import warnings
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
from registry import project_display_names, market_codes, asc_name_map, markets as _registry_markets  # noqa: E402
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

REPO_ROOT = Path(__file__).resolve().parents[1]
BM_DIR = raw_dir("Business Metrics", code=PROJECT)
PROJECTS_CONFIG_FILE = REPO_ROOT / "config" / "powerbi_projects.json"
# Mã dự án mặc định = sản phẩm đang chạy (không gõ cứng: file BM ghi ra mang mã này).
DEFAULT_PROJECT_CODE = PROJECT
BUSMETRICS_INPUT_PREFIX_RE = re.compile(r"^(?P<code>[A-Za-z0-9]+)_busMetrics_pbiauto_", re.I)

# Country (tên đầy đủ trong export v2) → market bucket
# Tên country trong export v2 → mã thị trường. Đọc registry (trường powerbi_name).
CORE_MARKETS = {
    m["powerbi_name"]: m["code"]
    for m in _registry_markets(view="bm_parse")
    if m.get("powerbi_name")
}
# Platform export → naming chuẩn project
PLATFORM_MAP = {"Android": "Adr", "iOS": "iOS", "Web": "Web"}

# Cột output (khớp chính xác schema file per-market hiện có) + 1 cột bổ sung Me/Re NoAdmob
OUTPUT_COLUMNS = [
    "Date", "Re", "IAP", "Admob", "Mobile", "Web", "Số đơn", "ARPU", "ARPPU",
    "%CR_Tổng", "User tổng", "New User Tổng", "Returning User", "User Ads", "User Organic",
    "ME tổng", "CPI tổng", "CPI Ads", "ME Ads Install", "ME Ads Non-Install",
    "ME Booking", "ME Branding", "Thuế", "Me/Re", "Me/Re NoAdmob",
    "CAC", "LTV/CAC", "LTV/CAC NoAdmob",
]

# Map cột source v2 → key nội bộ
SRC = {
    "month": "Month_Year", "country": "Country", "platform": "Platform",
    "re": "Re", "iap": "IAP", "mobile": "Purchase Mobile", "web": "Purchase Web",
    "admob": "Admob", "orders": "Số Đơn", "user_total": "User Tổng",
    "new_user": "New User Tổng", "ret_user": "Returning User",
    "user_ads": "User Ads", "user_org": "User Organic",
    "me_total": "ME Tổng", "ads_install": "ME Ads Install",
    "ads_noninstall": "ME Ads Non-Install", "thue": "Thuế",
}


def _n(v):
    """NaN → 0.0 (để cộng), giữ float."""
    return 0.0 if (v is None or pd.isna(v)) else float(v)


def find_export_header_row(path: Path) -> int:
    preview = pd.read_excel(path, sheet_name="Export", header=None, nrows=30)
    required = {SRC["month"], SRC["country"], SRC["platform"]}
    for idx, row in preview.iterrows():
        values = [str(v).strip() if pd.notna(v) else "" for v in row.tolist()]
        if values and values[0] == SRC["month"]:
            return int(idx)
        if required.issubset(set(values)):
            return int(idx)
    raise KeyError(f"Không tìm thấy header Export chứa {sorted(required)} trong {path}")


def load_export(path: Path) -> pd.DataFrame:
    header_row = find_export_header_row(path)
    df = pd.read_excel(path, sheet_name="Export", header=header_row)
    df = df.dropna(how="all").copy()
    df.columns = [str(c).strip() for c in df.columns]
    # Drop dòng caption (Month_Year không phải date), dòng Total, dòng aggregate (Country NaN | Platform NaN)
    df[SRC["month"]] = pd.to_datetime(df[SRC["month"]], errors="coerce")
    df = df[df[SRC["month"]].notna()].copy()
    df = df[df[SRC["country"]].notna() & df[SRC["platform"]].notna()].copy()
    df = df[df[SRC["country"]] != "Total"].copy()
    df["_market"] = df[SRC["country"]].map(lambda c: CORE_MARKETS.get(c, "Other"))
    df["_plat"] = df[SRC["platform"]].map(PLATFORM_MAP)
    return df


def country_overhead(rows: pd.DataFrame) -> float:
    """Overhead (Booking+Branding gộp) của 1 country trong 1 tháng.
    = residual ME, LẶP y hệt trên 3 platform → lấy max (đại diện, tránh đếm trùng)."""
    resid = rows.apply(
        lambda r: _n(r[SRC["me_total"]]) - _n(r[SRC["ads_install"]])
        - _n(r[SRC["ads_noninstall"]]) - _n(r[SRC["thue"]]),
        axis=1,
    )
    return float(max(resid.max(), 0.0))


def build_platform_row(month, sub_plat: pd.DataFrame) -> dict:
    """sub_plat = các dòng của 1 (market, platform, month). Aggregate + derive."""
    s = lambda key: sub_plat[SRC[key]].apply(_n).sum()
    re_ = s("re"); iap = s("iap"); admob = s("admob")
    mobile = s("mobile"); web = s("web"); orders = s("orders")
    user_total = s("user_total"); new_user = s("new_user"); ret_user = s("ret_user")
    user_ads = s("user_ads"); user_org = s("user_org")
    ads_install = s("ads_install"); ads_noninstall = s("ads_noninstall"); thue = s("thue")

    # ME tổng platform = ads-attributable (đã LOẠI overhead) → không lặp 3 lần
    me_total = ads_install + ads_noninstall + thue
    re_noadmob = re_ - admob

    def safe(num, den):
        return (num / den) if den else None

    return {
        "Date": pd.Timestamp(month),
        "Re": re_ or None, "IAP": iap or None, "Admob": admob or None,
        "Mobile": mobile or None, "Web": web or None,
        "Số đơn": orders or None,
        "ARPU": safe(re_, orders), "ARPPU": safe(re_noadmob, orders),
        "%CR_Tổng": safe(orders, user_total),
        "User tổng": user_total or None, "New User Tổng": new_user or None,
        "Returning User": ret_user or None,
        "User Ads": user_ads or None, "User Organic": user_org or None,
        "ME tổng": me_total or None,
        "CPI tổng": safe(me_total, user_total),
        "CPI Ads": safe(ads_install, user_ads),
        "ME Ads Install": ads_install or None,
        "ME Ads Non-Install": ads_noninstall or None,
        "ME Booking": None,    # chờ nguồn Booking riêng
        "ME Branding": None,   # chờ nguồn Branding riêng
        "Thuế": thue or None,
        "Me/Re": safe(me_total, re_),
        "Me/Re NoAdmob": safe(me_total, re_noadmob),
        "CAC": safe(me_total, orders),
        "LTV/CAC": safe(re_, me_total),
        "LTV/CAC NoAdmob": safe(re_noadmob, me_total),
    }


def quarter_of(month_ts: pd.Timestamp) -> int:
    return (month_ts.month - 1) // 3 + 1


def upsert_csv(path: Path, new_rows: pd.DataFrame):
    """Merge new_rows vào file CSV theo Date (drop trùng Date cũ, thay bằng mới)."""
    if path.exists():
        old = pd.read_csv(path)
        old["Date"] = pd.to_datetime(old["Date"], errors="coerce")
        new_dates = set(new_rows["Date"])
        old = old[~old["Date"].isin(new_dates)]
        merged = pd.concat([old, new_rows], ignore_index=True)
    else:
        merged = new_rows.copy()
    merged = merged.sort_values("Date").reset_index(drop=True)
    # giữ đúng thứ tự cột
    for c in OUTPUT_COLUMNS:
        if c not in merged.columns:
            merged[c] = None
    # Cột lạ (nguồn khác thêm sau: Transfer, FO…) đẩy về đuôi, KHÔNG cắt bỏ.
    # Trước 26/08/2026 dòng này là `merged = merged[OUTPUT_COLUMNS]`: file JP × iOS Q3/2026
    # trên đĩa có 30 cột, chạy qua đây tụt còn 28 — hai cột Transfer/FO bị xoá câm.
    # Đây là lưới an toàn lớp 2, độc lập với cổng preflight_targets().
    extra = [c for c in merged.columns if c not in OUTPUT_COLUMNS]
    merged = merged[OUTPUT_COLUMNS + extra]
    return merged


def _overhead_path(bm_dir: Path, output_code: str, year: int) -> Path:
    return bm_dir / str(year) / f"{output_code}_busMetrics_Overhead_{year}.csv"


def target_paths(out_files: dict, overhead_rows: list, bm_dir: Path, output_code: str):
    """Dựng danh sách file ĐÍCH y hệt hai vòng ghi ở main() — nhưng không ghi gì.

    Trả (per_plat, overhead): per_plat = {đường dẫn: set (năm, tháng) sắp ghi vào file đó},
    overhead = {đường dẫn file Overhead}.
    """
    per_plat: dict[Path, set] = {}
    for (market, plat), rows in out_files.items():
        for row in rows:
            d = pd.Timestamp(row["Date"])
            fname = f"{output_code}_busMetrics_{market}_{plat}_Q{quarter_of(d)}_{d.year}.csv"
            per_plat.setdefault(bm_dir / str(d.year) / fname, set()).add((d.year, d.month))
    overhead = {
        _overhead_path(bm_dir, output_code, pd.Timestamp(r["Date"]).year) for r in overhead_rows
    }
    return per_plat, overhead


def preflight_targets(out_files: dict, overhead_rows: list, bm_dir: Path, output_code: str) -> dict:
    """Soi MỌI file đích TRƯỚC vòng ghi; trả {đường dẫn: [lý do]} phải chặn.

    Vì sao phải đứng ngoài vòng ghi: main() ghi từng file một. Đặt cổng trong vòng lặp thì
    dừng ở file thứ N nghĩa là N-1 file trước đã hỏng rồi mới báo. Gom hết vi phạm rồi thoát
    MỘT LẦN.

    Ba dấu hiệu cây dữ liệu do scripts/powerbi_api_pull.py sinh (hạt NGÀY) — bộ này ghi hạt
    THÁNG nên trộn vào là hỏng câm:
      1. File per-platform có dòng Date thuộc tháng sắp ghi mà NGÀY ≠ 01. upsert_csv khoá theo
         Date nên dòng THÁNG (Date = mùng 1) chỉ hất đúng dòng ngày 01 rồi nằm im giữa dãy
         ngày: đo thật trên <MÃ>_busMetrics_JP_iOS_Q3_2026.csv, Re T7/2026 phồng
         563.970.622 → 1.090.835.013 = 1,93x, số dòng vẫn đúng 31 nên cổng đếm dòng/đếm ngày
         (extract_bm_period.py dùng Date.nunique()) đều lọt.
      2. Header có cột ngoài OUTPUT_COLUMNS (Transfer, FO…): ghi đè sẽ xoá cột đó.
      3. File Overhead có cột "Thị trường" (schema powerbi_api_pull: 4 khoản tách rời) thay vì
         "Market" (schema bộ này: residual gộp). Hai schema mang NGHĨA KHÁC NHAU nên KHÔNG
         được nhận cả hai rồi concat — làm vậy đẻ ra file nửa NaN và hỏng chuỗi chi phí chung.
    """
    problems: dict[Path, list[str]] = {}

    def flag(path: Path, reason: str) -> None:
        problems.setdefault(path, []).append(reason)

    per_plat, overhead = target_paths(out_files, overhead_rows, bm_dir, output_code)

    for fpath in sorted(per_plat):
        if not fpath.exists():
            continue
        try:
            old = pd.read_csv(fpath)
        # ValueError phủ cả ParserError và EmptyDataError (file 0 byte): file đích đọc không
        # được phải thành MỘT dòng lý do trong danh sách chặn, không phải traceback nửa đường.
        except (OSError, ValueError) as exc:
            flag(fpath, f"không đọc được file đích: {exc}")
            continue
        if "Date" in old.columns:
            dates = pd.to_datetime(old["Date"], errors="coerce").dropna()
            hit = sorted(
                {
                    f"{d.year}-{d.month:02d}"
                    for d in dates
                    if (d.year, d.month) in per_plat[fpath] and d.day != 1
                }
            )
            if hit:
                flag(fpath, f"đang ở hạt NGÀY ở đúng kỳ sắp ghi ({', '.join(hit)})")
        extra = [c for c in old.columns if c not in OUTPUT_COLUMNS]
        if extra:
            flag(fpath, f"có cột ngoài khuôn của bộ này ({', '.join(extra)}) — ghi đè là xoá mất")

    for opath in sorted(overhead):
        if not opath.exists():
            continue
        try:
            head = pd.read_csv(opath, nrows=0)
        except (OSError, ValueError) as exc:
            flag(opath, f"không đọc được file đích: {exc}")
            continue
        if "Market" not in head.columns:
            cols = ", ".join(map(str, head.columns))
            flag(opath, f"schema chi phí chung khác nghĩa (cột: {cols}) — bộ này cần cột Market")

    return problems


def abort_on_grain_conflict(problems, show: int = 8) -> None:
    """In thông điệp nghiệp vụ rồi thoát — KHÔNG ghi byte nào. Chạy cả ở --dry-run.

    `problems` = {đường dẫn: [lý do]}. Liệt kê `show` file đầu rồi tóm số còn lại: cây một sản
    phẩm có tới hơn 70 file đích, in hết là người đọc mất luôn đoạn nói phải làm gì.
    """
    if not problems:
        return
    print("⛔ DỪNG — không ghi file nào. Cây dữ liệu đích không cùng khuôn với bộ này.")
    print()
    print("   Cây BusMetrics hiện tại do scripts/powerbi_api_pull.py sinh, hạt NGÀY.")
    print("   Bộ này (bản xuất tay từ giao diện Power BI) chỉ có hạt THÁNG. Trộn dòng THÁNG vào")
    print("   cây NGÀY làm doanh thu tháng phồng ~1,9x mà số dòng KHÔNG đổi — không cổng đếm dòng")
    print("   nào phát hiện được, và các cột nguồn mới (Transfer, FO) bị xoá câm.")
    print()
    items = list(problems.items())
    print(f"   {len(items)} file đích vi phạm:")
    for fpath, reasons in items[:show]:
        try:
            shown = fpath.relative_to(REPO_ROOT)
        except ValueError:
            shown = fpath
        print(f"     - {shown}")
        for reason in reasons:
            print(f"         · {reason}")
    if len(items) > show:
        print(f"     … và {len(items) - show} file nữa cùng loại (chạy lại để xem đủ nếu cần).")
    print()
    print("   Cần cập nhật số thì kéo qua đường endpoint (cùng hạt NGÀY):")
    print("     python scripts/powerbi_api_pull.py --product <MÃ> --start YYYY-MM-DD --end YYYY-MM-DD")
    print("   Chỉ dùng bộ này khi cây đích còn hạt THÁNG (hoặc chưa có file), ví dụ khi dựng lại")
    print("   một kỳ cũ ở thư mục trống.")
    raise SystemExit(2)


def code_from_input_name(path: Path) -> str | None:
    match = BUSMETRICS_INPUT_PREFIX_RE.match(path.name)
    if not match:
        return None
    return match.group("code")


def normalize_project_code(code: str) -> str:
    value = (code or "").strip()
    if not re.fullmatch(r"[A-Za-z0-9]+", value):
        raise SystemExit(f"❌ Project code không hợp lệ: {code!r}. Chỉ dùng chữ/số để đặt prefix file.")
    return value


def load_project_codes() -> dict[str, str]:
    """Bảng tên-trên-báo-cáo-BI ↔ mã dự án — nguồn chuẩn là `config/projects.json`.

    `config/powerbi_projects.json` chỉ là lớp ghi đè tuỳ chọn (tên trên BI khác tên sản
    phẩm); không có file đó là bình thường. Trước 21/08/2026 hàm này chỉ đọc file ghi đè
    (3 mã) nên sản phẩm thứ tư không tra được mã và bị gắn mã của sản phẩm đầu tiên.
    """
    codes = project_display_names()
    if not PROJECTS_CONFIG_FILE.exists():
        return codes
    try:
        raw = json.loads(PROJECTS_CONFIG_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return codes
    override = raw.get("project_codes") if isinstance(raw, dict) else None
    if isinstance(override, dict):
        for name, code in override.items():
            name, code = str(name).strip(), str(code).strip()
            if name and code:
                codes[name] = code
    return codes


def resolve_project_code(input_path: Path, project: str | None, code: str | None) -> str:
    inferred = code_from_input_name(input_path)
    if inferred:
        return normalize_project_code(inferred)
    if code:
        return normalize_project_code(code)
    if project:
        project_codes = load_project_codes()
        if project not in project_codes:
            raise SystemExit(f"❌ Project {project!r} chưa có code; thêm vào config/powerbi_projects.json hoặc truyền --code.")
        return normalize_project_code(project_codes[project])
    return DEFAULT_PROJECT_CODE


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--input", required=True, help="File xlsx format v2 (sheet 'Export')")
    ap.add_argument("--project", help="Tên project hiển thị trên report; dùng để resolve CODE nếu input không có prefix.")
    ap.add_argument("--code", help="Prefix CODE output nếu input không có prefix (mặc định MA).")
    ap.add_argument("--dry-run", action="store_true", help="Chỉ in summary, không ghi file")
    args = ap.parse_args()

    raw_inp = Path(args.input)
    inp = raw_inp if raw_inp.is_absolute() else (REPO_ROOT / raw_inp)
    if not inp.exists():
        print(f"❌ Không tìm thấy file: {inp}")
        sys.exit(1)
    output_code = resolve_project_code(inp, args.project, args.code)

    df = load_export(inp)
    months = sorted(df[SRC["month"]].unique())
    # Danh sách thị trường lấy từ view `bm_parse` (config/markets.json), KHÔNG gõ cứng.
    # Trước 26/08/2026 dòng này là ["JP","VN","ID","TW","US","Other"]: sau khi khai báo mở
    # thêm 6 thị trường (KR, HK, TH, DE, CN, FR), CORE_MARKETS gán cho chúng mã riêng nhưng
    # vòng lặp dưới không lặp tới → 36/1081 dòng bốc hơi khỏi cả file per-market lẫn bảng gộp
    # (Re 73.060.899 VND, 2,57%), im lặng. Không nối `+ [BUCKET]`: registry.markets(view=...)
    # trả nguyên thứ tự view và đã chứa 'Other' ở cuối — nối thêm là lặp đôi rổ Other.
    markets = list(market_codes(view="bm_parse"))
    platforms = ["iOS", "Adr", "Web"]

    print(f"📂 Input: {inp.name}")
    print(f"   Output prefix: {output_code}")
    print(f"   Tháng: {[pd.Timestamp(m).strftime('%Y-%m') for m in months]}")
    print(f"   Rows (đã lọc aggregate): {len(df)} | Countries: {df[SRC['country']].nunique()}")
    print()

    # ---- Per-market × per-platform rows + overhead ----
    out_files = {}     # (market, platform) -> list[row dict]
    overhead_rows = []  # {Date, Market, ME Overhead (Booking+Branding gộp)}
    combined = []       # summary market-combined

    for market in markets:
        mdf = df[df["_market"] == market]
        for month in months:
            mmon = mdf[mdf[SRC["month"]] == month]
            if mmon.empty:
                continue
            # overhead: cộng dồn overhead từng country (lấy 1 lần/country)
            ovh = 0.0
            for _, crows in mmon.groupby(SRC["country"]):
                ovh += country_overhead(crows)
            overhead_rows.append({
                "Date": pd.Timestamp(month), "Market": market,
                "ME Overhead (Booking+Branding gộp)": round(ovh),
            })
            # per-platform rows
            sum_ads_me = 0.0; sum_re = 0.0; sum_orders = 0.0
            for plat in platforms:
                pdf = mmon[mmon["_plat"] == plat]
                if pdf.empty:
                    continue
                row = build_platform_row(month, pdf)
                out_files.setdefault((market, plat), []).append(row)
                sum_ads_me += _n(row["ME tổng"])
                sum_re += _n(row["Re"]); sum_orders += _n(row["Số đơn"])
            # combined market (gồm overhead → Me/Re đúng)
            me_full = sum_ads_me + ovh
            combined.append({
                "Market": market, "Month": pd.Timestamp(month).strftime("%Y-%m"),
                "Re": round(sum_re), "ME ads": round(sum_ads_me),
                "Overhead": round(ovh), "ME full": round(me_full),
                "Me/Re ads": (sum_ads_me / sum_re) if sum_re else None,
                "Me/Re full": (me_full / sum_re) if sum_re else None,
            })

    # ---- Summary ----
    print("=== Market-combined (3 platform) — Me/Re ads vs full (gồm overhead) ===")
    cdf = pd.DataFrame(combined)
    for _, r in cdf.iterrows():
        mr_a = f"{r['Me/Re ads']*100:.1f}%" if r["Me/Re ads"] is not None else "—"
        mr_f = f"{r['Me/Re full']*100:.1f}%" if r["Me/Re full"] is not None else "—"
        print(f"  {r['Market']:6} {r['Month']}: Re={r['Re']:>14,}  ME ads={r['ME ads']:>12,}  "
              f"Overhead={r['Overhead']:>11,}  Me/Re ads={mr_a:>6}  Me/Re full={mr_f:>6}")
    print()

    # ---- CỔNG PREFLIGHT: soi mọi file đích TRƯỚC mọi lượt ghi ----
    # Đặt ở đây (ngoài vòng ghi, và trước cả nhánh --dry-run) để: (a) không có file nào bị ghi
    # hỏng trước khi cổng lên tiếng; (b) chạy chế độ soi là biết ngay cây đích có xung đột hạt
    # dữ liệu hay không, không phải chờ tới lúc ghi thật.
    abort_on_grain_conflict(preflight_targets(out_files, overhead_rows, BM_DIR, output_code))

    if args.dry_run:
        print("🔎 --dry-run: KHÔNG ghi file.")
        return

    # ---- Write per-market × per-platform CSVs (upsert vào file quý) ----
    written = []
    for (market, plat), rows in sorted(out_files.items()):
        new_rows = pd.DataFrame(rows)
        # group theo quý+năm (1 file có thể chứa nhiều tháng cùng quý)
        new_rows["_yr"] = new_rows["Date"].dt.year
        new_rows["_q"] = new_rows["Date"].apply(quarter_of)
        for (yr, q), grp in new_rows.groupby(["_yr", "_q"]):
            grp = grp.drop(columns=["_yr", "_q"])
            fname = f"{output_code}_busMetrics_{market}_{plat}_Q{q}_{yr}.csv"
            fpath = BM_DIR / str(yr) / fname
            fpath.parent.mkdir(parents=True, exist_ok=True)
            merged = upsert_csv(fpath, grp)
            merged.to_csv(fpath, index=False, encoding="utf-8")
            written.append(fname)

    # ---- Overhead file (per market × month, 1 dòng — KHÔNG lặp platform) ----
    ovh_df = pd.DataFrame(overhead_rows).sort_values(["Date", "Market"])
    years = ovh_df["Date"].dt.year.unique()
    for yr in years:
        sub = ovh_df[ovh_df["Date"].dt.year == yr].copy()
        opath = _overhead_path(BM_DIR, output_code, yr)
        if opath.exists():
            old = pd.read_csv(opath)
            # Lưới an toàn lớp 2 (cổng preflight ở trên mới là lớp 1): thiếu cột Market nghĩa là
            # file này do powerbi_api_pull.py ghi (cột "Thị trường" + 4 khoản tách rời), khác
            # NGHĨA với cột residual gộp của bộ này. Không để traceback KeyError('Market') làm
            # người đọc tưởng lỗi vặt — và tuyệt đối không concat hai schema vào nhau.
            if "Market" not in old.columns:
                abort_on_grain_conflict({
                    opath: [
                        f"schema chi phí chung khác nghĩa (cột: {', '.join(map(str, old.columns))})"
                        " — bộ này cần cột Market"
                    ]
                })
            old["Date"] = pd.to_datetime(old["Date"], errors="coerce")
            key = set(zip(sub["Date"], sub["Market"]))
            old = old[~old.apply(lambda r: (r["Date"], r["Market"]) in key, axis=1)]
            sub = pd.concat([old, sub], ignore_index=True).sort_values(["Date", "Market"])
        sub.to_csv(opath, index=False, encoding="utf-8")
        written.append(opath.name)

    print(f"✓ Đã ghi {len(written)} file:")
    for f in written:
        print(f"   - {f}")
    print()
    print("⚠️  Lưu ý: ME Booking/ME Branding trong per-market CSV để trống (chờ nguồn Booking riêng).")
    print(f"    Overhead (Booking+Branding gộp) nằm ở {output_code}_busMetrics_Overhead_{{year}}.csv.")
    print("    Me/Re combined đúng = (Σ ME ads 3 platform + Overhead market) / Σ Re.")


if __name__ == "__main__":
    main()
