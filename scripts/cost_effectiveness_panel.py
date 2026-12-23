"""
cost_effectiveness_panel.py — Dựng PANEL chi phí ↔ hiệu quả từ BusMetrics + Paid Ads.

Trả lời nhóm câu hỏi "đầu tư vào đâu đang hiệu quả": scale quảng cáo lên thì doanh thu,
CR, CPI đi đâu; Booking/Branding có kéo được gì không.

Đầu ra (mặc định `Reports/Visual/data/cost-effectiveness/`):
  market_monthly.csv          — thị trường × tháng (đã gộp nền tảng, đã khử lặp Booking/Branding)
  market_platform_monthly.csv — thị trường × nền tảng × tháng
  market_weekly.csv           — thị trường × tuần (ISO) — dùng cho phân tích scale theo tuần
  channel_market_monthly.csv  — kênh × thị trường × tháng (từ paid ads spine)
  channel_market_weekly.csv   — kênh × thị trường × tuần
  reconcile.csv               — đối chiếu BM (nguồn tiền) vs kênh (nguồn self-report)
  summary.json                — độ phủ + cảnh báo

QUY ƯỚC BẮT BUỘC (sai là lệch số, không phải chuyện phong cách):
  * Transfer = IAP + Purchase Mobile — gộp 1 nguồn (knowledge-base/data-notes/metric-definitions.md §5)
  * ME Booking / ME Branding có HAI đường vào, phải CHỌN NGUỒN chứ không cộng:
      (a) khuôn CŨ — số nằm ngay trong file thị trường × nền tảng và LẶP NGUYÊN GIÁ trên mọi
          nền tảng của cùng thị trường → gộp thị trường lấy MỘT LẦN (max theo ngày);
      (b) khuôn MỚI (bản kéo qua endpoint, `parse_busmetrics_v2.py`) — hai khoản này bị tách
          hẳn sang `{PROJECT}_busMetrics_Overhead_{năm}.csv` theo (Date × Thị trường), cột trong
          file nền tảng cố ý để TRỐNG.
    Quyết định theo TỪNG (thị trường, kỳ): kỳ nào có dòng trong file Overhead thì lấy
    Overhead, không thì lùi về (a). CỘNG hai đường là đội đôi; chỉ đọc (a) là mất sạch chi
    phí chung (đo trên đĩa: 584.835.614 đồng của riêng năm 2025 biến mất mà panel không lỗi).
  * ME Tool / Lương NS = 0 ở cấp thị trường (chỉ có ở cấp công ty). File Overhead có ghi
    chúng (dồn vào một thị trường) nhưng panel KHÔNG rải xuống thị trường — số được khai ở
    `summary.json` → `overhead_company_level` để không biến mất im lặng.
  * Bảng thị trường × NỀN TẢNG để Booking/Branding = 0 và ME MKT là ads-only: khoản này
    không quy được về nền tảng, rải xuống ba nền tảng là tái tạo đúng lỗi ×3.
  * CR = Số đơn / User tổng · ARPPU = Transfer / Số đơn · Transfer = User × CR × ARPPU (khớp tuyệt đối).

Cách dùng:
    python scripts/cost_effectiveness_panel.py
    python scripts/cost_effectiveness_panel.py --start 2025-01-01 --end 2026-08-08
    python scripts/cost_effectiveness_panel.py --outdir <thư mục khác>

PRODUCT-AGNOSTIC: mã dự án + thị trường đọc từ `config/` qua `scripts/registry.py`.
"""

import argparse
import json
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from registry import market_codes, platform_codes, project_code  # noqa: E402
from product import file_prefix, focus, paid_spine_read_path, raw_dir  # noqa: E402
from lib.overhead import (  # noqa: E402
    MARKET_COL,
    MARKET_LEVEL_COLS,
    OVERHEAD_COLS,
    load_overhead_years,
    unmapped_markets,
)


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

BM_DIR = raw_dir("Business Metrics", code=PROJECT)
# Tên file gộp paid ads MANG MÃ SẢN PHẨM (`paid_ads_{PROJECT}_all_cleaned.csv`) — tên cũ không có
# mã đã bị bỏ. Gõ cứng tên cũ khiến panel GÃY ngay ở `load_channels`, tức không xuất nổi file
# nào; đi qua `paid_spine_read_path` để dùng tên mới và vẫn đọc được tên cũ trong kỳ chuyển tiếp.
PAID_SPINE = paid_spine_read_path("all", code=PROJECT)
# Nguồn duy nhất: scripts/registry.py. View "read" = ĐỌC DỮ LIỆU nên có cả rổ 'NA' (dòng
# nguồn không gắn nền tảng). Bản gõ cứng cũ ["iOS","Adr","Web"] bỏ rơi rổ đó, tức panel chi
# phí ↔ hiệu quả thiếu đúng phần doanh thu nằm trong file `_NA_` (đo 26/08/2026: 1.849.610
# VND trên toàn kho; riêng lát TS Q3/2026 là 14,2% doanh thu sản phẩm).
PLATFORMS = platform_codes(view="read")
# Nền tảng NGƯỜI ĐỌC trông đợi phải có. Vắng một trong số này = thiếu thật, phải kể vào
# `bm_missing`; vắng rổ ngoài danh sách này là chuyện thường, kể vào chỉ làm loãng tín hiệu.
EXPECTED_PLATFORMS = set(platform_codes(view="display"))

# Cột cộng được khi gộp nền tảng
SUM_COLS = ["IAP", "Mobile", "Admob", "Web", "Re", "Số đơn", "FO", "User tổng",
            "New User Tổng", "Returning User", "User Ads", "User Organic",
            "ME Ads Install", "ME Ads Non-Install", "Thuế"]
# Cột LẶP trên mọi nền tảng → lấy một lần
ONCE_COLS = ["ME Booking", "ME Branding"]


def load_bm_daily(code: str, market: str, platform: str) -> pd.DataFrame | None:
    """Gom mọi file BM của (market, platform) — full-year + theo quý — thành 1 chuỗi ngày."""
    paths = []
    for ydir in sorted(BM_DIR.glob("[0-9][0-9][0-9][0-9]")):
        year = ydir.name
        full = ydir / f"{code}_busMetrics_{market}_{platform}_{year}.csv"
        if full.exists():
            paths.append(full)
            continue
        for q in (1, 2, 3, 4):
            p = ydir / f"{code}_busMetrics_{market}_{platform}_Q{q}_{year}.csv"
            if p.exists():
                paths.append(p)
    if not paths:
        return None
    df = pd.concat([pd.read_csv(p) for p in paths], ignore_index=True)
    # BẪY: file cũ ghi "2026-01-01 00:00:00", file mới ghi "2026-04-01". pandas suy 1 format
    # từ dòng đầu rồi ép cả cột → dòng khác format thành NaT và BIẾN MẤT KHÔNG BÁO LỖI.
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce", format="mixed")
    df = df.dropna(subset=["Date"]).drop_duplicates(subset=["Date"], keep="last")
    for c in SUM_COLS:
        # export cũ (27 cột) thiếu FO/ME Tool/Lương NS → coi như 0, đừng để vỡ panel
        df[c] = (pd.to_numeric(df[c], errors="coerce").fillna(0.0)
                 if c in df.columns else 0.0)
    for c in ONCE_COLS:
        # KHÔNG fillna(0) ở đây: khuôn mới cố ý để hai cột này TRỐNG (số đã dời sang file
        # Overhead). `0` và `rỗng` phải phân biệt được, nếu không thì bước chọn nguồn ở
        # `aggregate` không biết kỳ nào đã đo ở tầng nền tảng, kỳ nào chưa.
        df[c] = pd.to_numeric(df[c], errors="coerce") if c in df.columns else pd.NA
    df["market"] = market
    df["platform"] = platform
    # Số ngày thực trong dòng: 1 nếu daily, số ngày của tháng nếu dòng là mốc tháng
    df = df.sort_values("Date").reset_index(drop=True)
    return df


def tag_granularity(df: pd.DataFrame) -> pd.DataFrame:
    """Gắn cờ dòng theo NGÀY hay theo THÁNG (export cũ 1 dòng = mùng 1)."""
    g = df.groupby(df["Date"].dt.to_period("M"))["Date"].transform("size")
    df["is_daily"] = g > 3
    return df


def _safe_div(num: pd.Series, den: pd.Series) -> pd.Series:
    return (num / den.replace(0, pd.NA)).replace([float("inf"), float("-inf")], pd.NA)


def add_metrics(d: pd.DataFrame) -> pd.DataFrame:
    d = d.copy()
    d["Transfer"] = d["IAP"] + d["Mobile"]
    d["ME Ads"] = d["ME Ads Install"] + d["ME Ads Non-Install"]
    d["ME MKT"] = d["ME Ads"] + d["ME Booking"] + d["ME Branding"]
    d["Net"] = d["Transfer"] - d["ME MKT"]
    d["Me/Re"] = _safe_div(d["ME MKT"], d["Transfer"])
    d["CR"] = _safe_div(d["Số đơn"], d["User tổng"])
    d["ARPPU"] = _safe_div(d["Transfer"], d["Số đơn"])
    d["Transfer/User"] = _safe_div(d["Transfer"], d["User tổng"])
    d["CPI Ads"] = _safe_div(d["ME Ads Install"], d["User Ads"])
    d["ROI Ads"] = _safe_div(d["Transfer"], d["ME Ads"])
    d["ROI MKT"] = _safe_div(d["Transfer"], d["ME MKT"])
    d["Organic share"] = _safe_div(d["User Organic"], d["User tổng"])
    return d


def aggregate(frames: list[pd.DataFrame], freq: str, by_platform: bool,
              overhead: pd.DataFrame | None = None,
              source_log: dict | None = None) -> pd.DataFrame:
    """Gộp theo kỳ. Booking/Branding lấy MỘT LẦN cho mỗi (thị trường, ngày).

    `overhead`: bảng chi phí chung cấp thị trường (Date × Thị trường). Với mỗi
    (thị trường, kỳ) có dòng trong bảng đó → LẤY Overhead; không có → lùi về đường cũ
    (max-dedup trong file thị trường). Không bao giờ cộng cả hai.
    `source_log`: nhận bản ghi {thị trường: {nguồn: [kỳ…]}} để `summary.json` nói ra
    từng (thị trường, kỳ) lấy số ở đâu.
    """
    all_df = pd.concat(frames, ignore_index=True)
    all_df["period"] = all_df["Date"].dt.to_period(freq).dt.start_time

    if by_platform:
        keys = ["market", "platform", "period"]
        out = all_df.groupby(keys, as_index=False)[SUM_COLS].sum()
        # Chi phí chung KHÔNG quy được về nền tảng. Rải xuống ba nền tảng là tái tạo đúng
        # lỗi ×3; giữ 0 để ME MKT ở bảng này đọc là ads-only (đã ghi trong docstring).
        # Đã kiểm: bước `reconcile` chỉ lấy `ME Ads Install` + `User Ads` từ bảng này.
        for c in ONCE_COLS:
            out[c] = 0.0
    else:
        keys = ["market", "period"]
        vol = all_df.groupby(keys, as_index=False)[SUM_COLS].sum()
        # Đường cũ — khử lặp: mỗi (market, Date) chỉ lấy 1 giá trị Booking/Branding.
        # `min_count=1` giữ NaN khi cả kỳ không có số nào: NaN = "chưa đo ở tầng này",
        # khác hẳn 0 = "đo được bằng 0".
        legacy = (all_df.groupby(["market", "Date", "period"], as_index=False)[ONCE_COLS].max()
                        .groupby(keys, as_index=False)[ONCE_COLS]
                        .agg(lambda s: s.sum(min_count=1)))
        out = vol.merge(legacy, on=keys, how="left")
        out = _choose_overhead_source(out, overhead, freq, source_log)

    cov = all_df.groupby(keys, as_index=False).agg(
        n_rows=("Date", "size"), daily_rows=("is_daily", "sum"),
        first_day=("Date", "min"), last_day=("Date", "max"))
    out = out.merge(cov, on=keys, how="left")
    return add_metrics(out)


def _choose_overhead_source(out: pd.DataFrame, overhead: pd.DataFrame | None, freq: str,
                            source_log: dict | None) -> pd.DataFrame:
    """CHỌN NGUỒN cho Booking/Branding theo từng (thị trường, kỳ) — không bao giờ cộng."""
    ov_by_key = {}
    if overhead is not None and not overhead.empty:
        o = overhead.copy()
        o["period"] = o["Date"].dt.to_period(freq).dt.start_time
        g = o.groupby([MARKET_COL, "period"], as_index=False)[MARKET_LEVEL_COLS].sum(min_count=1)
        for _, r in g.iterrows():
            ov_by_key[(r[MARKET_COL], r["period"])] = {c: r[c] for c in MARKET_LEVEL_COLS}

    picked = {c: [] for c in ONCE_COLS}
    for _, row in out.iterrows():
        key = (row["market"], row["period"])
        hit = ov_by_key.get(key)
        if hit is not None:
            src = "file Overhead"
            vals = {c: hit.get(c) for c in ONCE_COLS}
        else:
            legacy_any = any(pd.notna(row.get(c)) for c in ONCE_COLS)
            src = "file thị trường (khuôn cũ)" if legacy_any else "không có số"
            vals = {c: row.get(c) for c in ONCE_COLS}
        for c in ONCE_COLS:
            v = vals.get(c)
            picked[c].append(0.0 if v is None or pd.isna(v) else float(v))
        if source_log is not None:
            per = source_log.setdefault(str(row["market"]), {}).setdefault(src, [])
            per.append(pd.Timestamp(row["period"]).strftime("%Y-%m"))
    for c in ONCE_COLS:
        out[c] = picked[c]
    return out


def load_channels(start, end) -> pd.DataFrame:
    if not PAID_SPINE.exists():
        # Nói ra bằng tên file và việc cần làm. Trước đây chỗ này ném traceback
        # `FileNotFoundError` giữa lúc chạy, và vì `load_channels` chạy TRƯỚC mọi `to_csv`
        # nên panel không xuất nổi file nào — người dùng chỉ thấy vết lỗi Python.
        raise SystemExit(
            f"Chưa có file gộp paid ads: {PAID_SPINE.name}\n"
            f"  ({PAID_SPINE})\n"
            "  → kéo paid ads cho sản phẩm này rồi chạy `python scripts/clean_paid_ads.py` "
            "để dựng lại file gộp."
        )
    p = pd.read_csv(PAID_SPINE, low_memory=False)
    p["date"] = pd.to_datetime(p["date"], errors="coerce")
    p = p.dropna(subset=["date"])
    p = p[(p["date"] >= start) & (p["date"] <= end)]
    for c in ["spend", "impression", "click", "conversion"]:
        p[c] = pd.to_numeric(p[c], errors="coerce").fillna(0.0)
    return p


def channel_panel(p: pd.DataFrame, freq: str) -> pd.DataFrame:
    p = p.copy()
    p["period"] = p["date"].dt.to_period(freq).dt.start_time
    inst = p[p["type"] == "install"]
    g = inst.groupby(["channel", "market", "period"], as_index=False).agg(
        spend=("spend", "sum"), impression=("impression", "sum"),
        click=("click", "sum"), install=("conversion", "sum"), days=("date", "nunique"))
    non = (p[p["type"] == "non_install"].groupby(["channel", "market", "period"], as_index=False)
             .agg(spend_non_install=("spend", "sum")))
    g = g.merge(non, on=["channel", "market", "period"], how="outer").fillna(0.0)
    g["CPI"] = _safe_div(g["spend"], g["install"])
    g["CTR"] = _safe_div(g["click"], g["impression"])
    g["CVR"] = _safe_div(g["install"], g["click"])
    g["CPM"] = _safe_div(g["spend"], g["impression"]) * 1000
    return g


def me_totals_reconcile(code: str, mp: pd.DataFrame, overhead: pd.DataFrame | None,
                        start: pd.Timestamp, end: pd.Timestamp,
                        tolerance_pct: float = 0.5) -> dict:
    """CỔNG KHOÁ SỔ: Σ(ME quảng cáo theo nền tảng) + Σ(chi phí chung) so với file MeTotals.

    Vì sao rẻ mà đáng: hai đường đọc (file nền tảng và file Overhead) là hai nửa của CÙNG một
    khoản tiền. Nếu một nửa rơi mất — đúng cái đã xảy ra — phép cộng này lệch ngay, trong khi
    mọi bảng khác vẫn ra số đẹp. Đã đo cho một sản phẩm năm 2025: 3.610.526.131 + 584.835.614
    = 4.195.361.745 = ME tổng trong `{PROJECT}_busMetrics_MeTotals_2025.csv`, khớp TỪNG ĐỒNG.

    Chỉ đối chiếu những THÁNG có ở CẢ HAI vế và nằm TRỌN trong cửa sổ. MeTotals là nhịp
    tháng và thường về chậm hơn file thị trường một kỳ (đo: MeTotals của một năm dừng ở T7
    trong khi file quý đã có tới 15/08) — so cả năm là cộng thêm một tháng chỉ có ở một vế
    rồi báo "lệch 6,96%", đúng kiểu cảnh báo dạy người ta bỏ qua cảnh báo.
    """
    out: dict = {}
    ads_cols = ["ME Ads Install", "ME Ads Non-Install", "Thuế"]
    for year in range(start.year, end.year + 1):
        path = BM_DIR / str(year) / f"{file_prefix(code)}busMetrics_MeTotals_{year}.csv"
        if not path.exists():
            out[str(year)] = {"skip": f"chưa có {path.name}"}
            continue
        mt = pd.read_csv(path)
        mt["Date"] = pd.to_datetime(mt["Date"], errors="coerce", format="mixed")
        mt = mt.dropna(subset=["Date"])
        mt = mt[mt["Date"].dt.year == year]
        mt_months = set(mt["Date"].dt.to_period("M"))
        panel_months = set(pd.to_datetime(mp["period"]).dt.to_period("M"))
        # So theo NGÀY, không theo mốc giây: `end` là 00:00 của ngày cuối, còn `end_time` của
        # một tháng là 23:59:59.999 — so thẳng thì tháng cuối kỳ luôn bị loại oan dù dữ liệu
        # của nó đã đủ (đo: cửa sổ tới 31/12 mà tháng 12 vẫn rơi ra ngoài).
        months = sorted(m for m in (mt_months & panel_months)
                        if m.start_time >= start and m.end_time.normalize() <= end)
        if not months:
            out[str(year)] = {"skip": "không có tháng nào đủ ở cả hai vế trong cửa sổ"}
            continue
        me_totals = float(pd.to_numeric(
            mt.loc[mt["Date"].dt.to_period("M").isin(months), "ME tổng"], errors="coerce").sum())
        sel = mp[pd.to_datetime(mp["period"]).dt.to_period("M").isin(months)]
        ads = float(sum(sel[c].sum() for c in ads_cols if c in sel.columns))
        ov = 0.0
        if overhead is not None and not overhead.empty:
            o = overhead[overhead["Date"].dt.to_period("M").isin(months)]
            ov = float(sum(pd.to_numeric(o[c], errors="coerce").sum() for c in OVERHEAD_COLS))
        total = ads + ov
        diff_pct = ((total - me_totals) / me_totals * 100) if me_totals else float("nan")
        out[str(year)] = {
            "months": [str(m) for m in months],
            "per_platform_ads": ads,
            "overhead": ov,
            "sum": total,
            "me_totals": me_totals,
            "diff_pct": diff_pct,
            "over_tolerance": bool(abs(diff_pct) > tolerance_pct),
        }
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--start", default="2025-01-01")
    ap.add_argument("--end", default="2026-08-08")
    ap.add_argument("--outdir", default="Reports/Visual/data/cost-effectiveness")
    args = ap.parse_args()

    code = project_code()
    start, end = pd.Timestamp(args.start), pd.Timestamp(args.end)
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    markets = [m for m in market_codes(include_buckets=True) if m != "Total"]

    frames, coverage, missing = [], [], []
    for m in markets:
        for p in PLATFORMS:
            d = load_bm_daily(code, m, p)
            if d is None:
                if p in EXPECTED_PLATFORMS:
                    missing.append(f"{m} {p}")
                continue
            d = d[(d["Date"] >= start) & (d["Date"] <= end)]
            if d.empty:
                if p in EXPECTED_PLATFORMS:
                    missing.append(f"{m} {p} (rỗng trong kỳ)")
                continue
            d = tag_granularity(d)
            frames.append(d)
            coverage.append({
                "market": m, "platform": p, "rows": int(len(d)),
                "daily_rows": int(d["is_daily"].sum()),
                "first": str(d["Date"].min().date()), "last": str(d["Date"].max().date()),
                "daily_until": (str(d[d["is_daily"]]["Date"].max().date())
                                if d["is_daily"].any() else None),
            })

    off_display = [f"{c['market']} {c['platform']} ({c['rows']} dòng)"
                   for c in coverage if c["platform"] not in EXPECTED_PLATFORMS]

    if not frames:
        print("Không đọc được file BusMetrics nào.")
        return 1

    # Chi phí chung cấp thị trường — nguồn thứ hai của Booking/Branding.
    years = sorted({int(y) for y in range(start.year, end.year + 1)})
    overhead, ov_warns = load_overhead_years(code, years)
    ov_notes = list(ov_warns)
    if overhead is not None:
        # CẮT ĐÚNG CỬA SỔ trước khi gộp. File BM đã bị cắt ở vòng nạp; để nguyên file
        # Overhead thì tháng CỤT ở cuối kỳ hút cả phần ngoài cửa sổ vào ô tháng đó — đo
        # được 6.571.722 đồng của tháng 8 lọt vào một lát dừng ở 08/08.
        overhead = overhead[(overhead["Date"] >= start) & (overhead["Date"] <= end)]

    # Thị trường có trong Overhead mà KHÔNG có trong registry: KHÔNG có bảng nào để cộng
    # vào. Bỏ im lặng đúng bằng lớp lỗi đang sửa → khai số vào summary.json.
    ov_unmapped = unmapped_markets(overhead, markets)
    ov_company = {}
    if overhead is not None and not overhead.empty:
        # ME Tool / Lương NS chỉ có ở cấp CÔNG TY (nguồn dồn hết vào một thị trường) — không
        # rải xuống thị trường, nhưng phải khai ra để tiền không biến mất khỏi mọi bảng.
        for c in OVERHEAD_COLS:
            if c in MARKET_LEVEL_COLS:
                continue
            s = pd.to_numeric(overhead[c], errors="coerce")
            ov_company[c] = float(s.sum()) if s.notna().any() else None

    ov_source: dict = {}
    mm = aggregate(frames, "M", by_platform=False, overhead=overhead, source_log=ov_source)
    mp = aggregate(frames, "M", by_platform=True)
    mw = aggregate([f[f["is_daily"]] for f in frames if f["is_daily"].any()], "W-MON",
                   by_platform=False, overhead=overhead)

    ch = load_channels(start, end)
    cm = channel_panel(ch, "M")
    cw = channel_panel(ch, "W-MON")

    # Đối chiếu: tiền quảng cáo cài đặt trong sổ (BM) vs kênh tự báo
    bm_side = mp.groupby(["market", "period"], as_index=False)[
        ["ME Ads Install", "User Ads"]].sum()
    ch_side = cm.groupby(["market", "period"], as_index=False)[["spend", "install"]].sum()
    rec = bm_side.merge(ch_side, on=["market", "period"], how="outer").fillna(0.0)
    rec["spend_ratio"] = _safe_div(rec["spend"], rec["ME Ads Install"])
    rec["install_ratio"] = _safe_div(rec["install"], rec["User Ads"])

    for name, df in [("market_monthly", mm), ("market_platform_monthly", mp),
                     ("market_weekly", mw), ("channel_market_monthly", cm),
                     ("channel_market_weekly", cw), ("reconcile", rec)]:
        df.to_csv(outdir / f"{name}.csv", index=False, encoding="utf-8")

    reconcile_me = me_totals_reconcile(code, mp, overhead, start, end)

    # Chi phí chung có trong file nhưng KHÔNG đáp xuống bảng nào (thị trường đã khai nhưng
    # không có dòng BusMetrics trong kỳ đó) — cùng loại "tiền biến mất im lặng" đang sửa,
    # nên đo và khai ra thay vì tin là 0.
    ov_unassigned = {}
    if overhead is not None and not overhead.empty:
        win = overhead[(overhead["Date"] >= start) & (overhead["Date"] <= end)
                       & (overhead[MARKET_COL].isin(markets))]
        for c in MARKET_LEVEL_COLS:
            have = float(pd.to_numeric(win[c], errors="coerce").sum())
            landed = float(mm[c].sum())
            if abs(have - landed) > 0.5:
                ov_unassigned[c] = {"trong_file": have, "vào_bảng": landed,
                                    "chênh": have - landed}

    summary = {
        "generated_for": f"{start.date()} → {end.date()}",
        "project": code,
        "bm_coverage": coverage,
        "bm_missing": missing,
        # Ô ngoài danh sách nền tảng trình bày mà panel ĐÃ đọc — khai ra để tiền không xuất
        # hiện trong tổng mà không ai biết nó từ đâu tới (rổ 'NA' = dòng nguồn không gắn
        # nền tảng, không quy được về iOS/Adr/Web).
        "bm_off_display": off_display,
        "paid_spine": str(PAID_SPINE),
        "paid_spine_last_day": str(ch["date"].max().date()),
        "channels": sorted(ch["channel"].unique().tolist()),
        "overhead_source": {m: {s: sorted(ps) for s, ps in d.items()}
                            for m, d in sorted(ov_source.items())},
        "overhead_company_level": ov_company,
        "overhead_unmapped": ov_unmapped,
        "overhead_unassigned": ov_unassigned,
        "overhead_notes": ov_notes,
        "me_reconcile": reconcile_me,
        "outdir": str(outdir),
    }
    (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2),
                                         encoding="utf-8")

    print(f"Panel ghi vào {outdir}/")
    print(f"  thị trường × tháng: {len(mm)} dòng | × nền tảng: {len(mp)} | × tuần: {len(mw)}")
    print(f"  kênh × thị trường × tháng: {len(cm)} | × tuần: {len(cw)}")
    print(f"  paid ads phủ tới: {summary['paid_spine_last_day']}")
    for col in MARKET_LEVEL_COLS:
        print(f"  Σ {col} (thị trường × tháng): {mm[col].sum():,.0f}")
    for y, r in sorted(reconcile_me.items()):
        if r.get("skip"):
            print(f"  khoá sổ ME {y}: bỏ qua — {r['skip']}")
        else:
            flag = "LỆCH" if r["over_tolerance"] else "khớp"
            print(f"  khoá sổ ME {y} ({len(r['months'])} tháng {r['months'][0]}→"
                  f"{r['months'][-1]}): {r['sum']:,.0f} vs MeTotals {r['me_totals']:,.0f} "
                  f"→ {flag} ({r['diff_pct']:+.3f}%)")
    if ov_unmapped:
        print(f"  chi phí chung của thị trường chưa khai (KHÔNG vào bảng nào): "
              f"{', '.join(ov_unmapped)}")
    for c, v in ov_unassigned.items():
        print(f"  ⚠️  {c}: {v['chênh']:,.0f} trong file Overhead không đáp xuống bảng nào "
              f"(thị trường đã khai nhưng không có dòng BusMetrics trong kỳ)")
    for n in ov_notes:
        print(f"  LƯU Ý: {n}")
    if off_display:
        print(f"  đã đọc thêm rổ ngoài {'/'.join(sorted(EXPECTED_PLATFORMS))}: "
              f"{', '.join(off_display)} — số ĐÃ vào bảng thị trường × tháng")
    if missing:
        print(f"  thiếu BM: {', '.join(missing)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
