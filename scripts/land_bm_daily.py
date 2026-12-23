"""
land_bm_daily.py — Land export BusMetrics DAILY (1 file / market × platform) vào Raw Data/.

Bối cảnh: Power BI có 2 kiểu export BusMetrics
  - v2 monthly, 1 file gộp mọi nước × platform  → `parse_busmetrics_v2.py`
  - v1 daily,  1 file / (market × platform)     → **script này**

Export v1 daily có 32 cột (đủ ME breakdown: Ads Install / Ads Non-Install / Booking /
Branding / Tool / Lương NS / Thuế) + 2 dòng rác cuối (1 dòng trống + 1 dòng caption filter).

Script làm:
  1. Nhận diện market × platform từ TÊN FILE, rồi **verify lại bằng caption filter** trong file
     (`country_name là …` / `Platform là …`). Lệch → ABORT, không land nhầm.
  2. Bỏ dòng rác, ép kiểu số, sort theo Date.
  3. Ghi ra đúng convention `extract_bm_period.find_bm_files()` đọc được:
       - Năm phủ TRỌN VẸN  → `{CODE}_busMetrics_{M}_{P}_{year}.csv`      (full-year, vd 2025)
       - Năm phủ MỘT PHẦN → `{CODE}_busMetrics_{M}_{P}_Q{q}_{year}.csv`  (từng quý chạm tới)
  4. File đích cũ (nếu có) → chuyển sang `_archive/{stamp}/` TRƯỚC khi ghi (không xoá).
     Quan trọng: file quý cũ có thể là granularity THÁNG — nếu chỉ upsert theo Date sẽ
     đếm trùng (dòng tháng 05-01 + các dòng ngày 05-xx cùng tồn tại). Nên thay CẢ file quý
     mà data mới phủ trọn, và cảnh báo nếu data mới KHÔNG phủ trọn quý đó.
  5. File xlsx nguồn → chuyển vào `_source/{stamp}/` (repo gốc sạch, vẫn giữ bản thô).

Cách dùng:
    python scripts/land_bm_daily.py --dry-run            # xem trước, không ghi gì
    python scripts/land_bm_daily.py                      # quét gốc repo, land tất cả
    python scripts/land_bm_daily.py --input "JP iOS.xlsx" "VN Adr.xlsx"
    python scripts/land_bm_daily.py --keep-source        # không dời xlsx khỏi gốc

PRODUCT-AGNOSTIC: mã dự án + danh sách thị trường đọc từ `config/` qua `scripts/registry.py`.
"""

import argparse
import shutil
import sys
import unicodedata
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from registry import markets, normalize_market, project_code  # noqa: E402
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

BM_DIR = raw_dir("Business Metrics", code=PROJECT)

# Tên platform trong file BM ↔ cách Power BI ghi trong caption filter
PLATFORM_ALIASES = {
    "Adr": {"file": ("adr", "android"), "caption": "android"},
    "iOS": {"file": ("ios",), "caption": "ios"},
    "Web": {"file": ("web",), "caption": "web"},
}

BM_COLUMNS = [
    "Date", "Re", "IAP", "Admob", "Mobile", "Web", "Số đơn", "ARPU", "ARPPU",
    "%CR_Tổng", "%CR_NU", "%CR_FO", "FO", "User tổng", "New User Tổng",
    "Returning User", "User Ads", "User Organic", "ME tổng", "CPI tổng",
    "CPI Ads", "ME Ads Install", "ME Ads Non-Install", "ME Booking",
    "ME Branding", "ME Tool", "Lương NS", "Thuế", "Me/Re", "CAC",
    "LTV/CAC", "LTV/CAC NoAdmob",
]


def detect_from_filename(path: Path) -> tuple[str | None, str | None]:
    """`JP iOS.xlsx` → ('JP', 'iOS'). Trả (None, None) nếu không nhận ra."""
    stem = path.stem.strip()
    tokens = stem.replace("_", " ").replace("-", " ").split()
    plat = None
    for tok in tokens:
        for code, spec in PLATFORM_ALIASES.items():
            if tok.lower() in spec["file"]:
                plat = code
                break
        if plat:
            break
    if not plat:
        return None, None
    rest = " ".join(t for t in tokens if t.lower() not in
                    {a for s in PLATFORM_ALIASES.values() for a in s["file"]})
    mk = normalize_market(rest) if rest else None
    if mk is None:
        for m in markets(include_buckets=True):
            if m["code"].lower() == rest.lower():
                mk = m["code"]
                break
    return mk, plat


def read_export(path: Path) -> tuple[pd.DataFrame, str]:
    """Đọc sheet Export → (df sạch chỉ dòng có Date, caption filter)."""
    xl = pd.ExcelFile(path)
    sheet = "Export" if "Export" in xl.sheet_names else xl.sheet_names[0]
    df = pd.read_excel(path, sheet_name=sheet)
    if "Date" not in df.columns:
        raise ValueError(f"{path.name}: không thấy cột 'Date' (sheet {sheet})")

    caption = ""
    for raw in df["Date"].tolist():
        val = str(raw)
        if "lọc" in val or "filter" in val.lower():
            caption = val
            break

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"]).sort_values("Date").reset_index(drop=True)
    return df, caption


def verify_scope(caption: str, market_code: str, platform: str) -> list[str]:
    """Đối chiếu caption filter với market/platform suy từ tên file. Trả list lỗi."""
    errs = []
    if not caption:
        return ["không đọc được caption filter → KHÔNG verify được scope"]
    # Power BI xuất tiếng Việt dạng NFD (a + dấu rời) → so chuỗi thô sẽ trượt hết
    low = unicodedata.normalize("NFC", caption).lower()

    names = []
    for m in markets(include_buckets=True):
        if m["code"] == market_code:
            names = [m.get("powerbi_name"), m.get("name_en"), m.get("name_vi"), m["code"]]
            names += m.get("aliases", []) or []
            break
    names = [n for n in names if n]
    if names and not any(str(n).lower() in low for n in names):
        errs.append(f"caption không nhắc thị trường {market_code} ({'/'.join(map(str, names[:3]))})")

    want = PLATFORM_ALIASES[platform]["caption"]
    others = [s["caption"] for p, s in PLATFORM_ALIASES.items() if p != platform]
    # Power BI ghi 2 kiểu: "Platform là Android" hoặc "Platform không phải là (Trống), Web, hoặc iOS"
    positive = f"là {want}" in low or f"is {want}" in low
    negative = ("không phải" in low or "is not" in low) and all(o in low for o in others) and want not in low
    if not (positive or negative):
        errs.append(f"caption không xác nhận platform {platform}")
    return errs


def year_is_full(df_year: pd.DataFrame, year: int) -> bool:
    """Data phủ trọn năm chưa (đủ ngày đầu và ngày cuối năm)."""
    lo, hi = df_year["Date"].min(), df_year["Date"].max()
    return lo <= pd.Timestamp(year, 1, 1) and hi >= pd.Timestamp(year, 12, 31)


def quarter_span(year: int, q: int) -> tuple[pd.Timestamp, pd.Timestamp]:
    start = pd.Timestamp(year, 3 * q - 2, 1)
    end = (pd.Timestamp(year + (1 if q == 4 else 0), 1 if q == 4 else 3 * q + 1, 1)
           - pd.Timedelta(days=1))
    return start, end


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--input", nargs="*", help="File xlsx cụ thể (mặc định: quét gốc repo)")
    ap.add_argument("--stamp", default=pd.Timestamp.today().strftime("%Y%m%d"),
                    help="Nhãn thư mục _archive/_source (mặc định: hôm nay)")
    ap.add_argument("--keep-source", action="store_true", help="Không dời xlsx nguồn khỏi gốc")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    code = project_code()

    if args.input:
        candidates = [Path(p) for p in args.input]
    else:
        candidates = []
        for p in sorted(Path(".").glob("*.xlsx")):
            mk, plat = detect_from_filename(p)
            if mk and plat:
                candidates.append(p)

    if not candidates:
        print("Không tìm thấy file BusMetrics daily nào ở gốc repo.")
        return 1

    archive_dir = BM_DIR / "_archive" / args.stamp
    source_dir = BM_DIR / "_source" / args.stamp

    planned: list[tuple[Path, pd.DataFrame, str]] = []  # (dest, df, note)
    to_archive: list[Path] = []
    sources_ok: list[Path] = []
    hard_errors = 0

    for path in candidates:
        if not path.exists():
            print(f"[LỖI] không thấy {path}")
            hard_errors += 1
            continue
        mk, plat = detect_from_filename(path)
        if not (mk and plat):
            print(f"[BỎ QUA] {path.name}: không suy được thị trường/nền tảng từ tên file")
            continue

        df, caption = read_export(path)
        errs = verify_scope(caption, mk, plat)
        if errs:
            print(f"[LỖI] {path.name} ({mk} {plat}): " + " | ".join(errs))
            hard_errors += 1
            continue

        missing = [c for c in BM_COLUMNS if c not in df.columns]
        extra = [c for c in df.columns if c not in BM_COLUMNS]
        df = df.reindex(columns=BM_COLUMNS + extra)

        print(f"\n{path.name} → {mk} {plat} | {len(df)} ngày | "
              f"{df['Date'].min():%Y-%m-%d} → {df['Date'].max():%Y-%m-%d}"
              + (f" | thiếu cột: {missing}" if missing else ""))

        for year, dy in df.groupby(df["Date"].dt.year):
            year = int(year)
            ydir = BM_DIR / str(year)
            if year_is_full(dy, year):
                dest = ydir / f"{code}_busMetrics_{mk}_{plat}_{year}.csv"
                planned.append((dest, dy, f"full-year {year} ({len(dy)} ngày)"))
                for old in (dest, ydir / f"{dest.stem}.xlsx"):
                    if old.exists():
                        to_archive.append(old)
                # file quý cùng năm trở thành thừa → gom vào archive để tránh đếm trùng
                for q in (1, 2, 3, 4):
                    for ext in (".csv", ".xlsx"):
                        old = ydir / f"{code}_busMetrics_{mk}_{plat}_Q{q}_{year}{ext}"
                        if old.exists():
                            to_archive.append(old)
            else:
                for q in (1, 2, 3, 4):
                    qs, qe = quarter_span(year, q)
                    dq = dy[(dy["Date"] >= qs) & (dy["Date"] <= qe)]
                    if dq.empty:
                        continue
                    dest = ydir / f"{code}_busMetrics_{mk}_{plat}_Q{q}_{year}.csv"
                    covers_full_q = dq["Date"].min() <= qs and dq["Date"].max() >= qe
                    note = (f"Q{q}/{year} ({len(dq)} ngày)"
                            + ("" if covers_full_q
                               else f" — PHỦ MỘT PHẦN tới {dq['Date'].max():%d/%m}"))
                    planned.append((dest, dq, note))
                    for ext in (".csv", ".xlsx"):
                        old = ydir / f"{dest.stem}{ext}"
                        if old.exists():
                            to_archive.append(old)
        sources_ok.append(path)

    if hard_errors:
        print(f"\n[DỪNG] {hard_errors} file không qua kiểm tra scope — không ghi gì.")
        return 2

    print("\n=== SẼ GHI ===")
    for dest, dy, note in planned:
        print(f"  {dest}  ← {note}")
    if to_archive:
        print("\n=== SẼ CHUYỂN VÀO _archive (không xoá) ===")
        for p in sorted(set(map(str, to_archive))):
            print(f"  {p}")
    if not args.keep_source:
        print("\n=== XLSX NGUỒN SẼ CHUYỂN VÀO ===")
        print(f"  {source_dir}/  ({len(sources_ok)} file)")

    if args.dry_run:
        print("\n(dry-run — chưa ghi gì)")
        return 0

    archive_dir.mkdir(parents=True, exist_ok=True)
    for p in sorted(set(map(str, to_archive))):
        src = Path(p)
        if src.exists():
            shutil.move(str(src), str(archive_dir / src.name))

    for dest, dy, _ in planned:
        dest.parent.mkdir(parents=True, exist_ok=True)
        out = dy.copy()
        out["Date"] = out["Date"].dt.strftime("%Y-%m-%d")
        out.to_csv(dest, index=False, encoding="utf-8")

    if not args.keep_source:
        source_dir.mkdir(parents=True, exist_ok=True)
        for p in sources_ok:
            shutil.move(str(p), str(source_dir / p.name))

    print(f"\nXong: {len(planned)} file ghi vào Raw Data/Business Metrics/, "
          f"{len(set(map(str, to_archive)))} file cũ vào _archive/{args.stamp}/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
