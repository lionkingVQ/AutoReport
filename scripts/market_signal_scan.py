#!/usr/bin/env python3
"""Ma trận TÍN HIỆU THỊ TRƯỜNG theo quốc gia — nguyên liệu để xét thị trường tiềm năng.

WHY this exists: dữ liệu trả lời câu "nước nào đáng thử" nằm rải ở sáu nguồn với ba cách
gọi tên nước khác nhau (Power BI dùng TÊN, Play GCS dùng MÃ hoa, cửa hàng dùng mã thường),
và một nguồn còn có cả `GB` lẫn `UK` cho cùng một nước. Ghép tay mỗi lần là mỗi lần lệch.
Script này gộp một lần, chuẩn hoá về mã ISO-2, và ghi kèm sổ nguồn để mọi con số trong báo
cáo trỏ ngược được về file + cột đã sinh ra nó.

Ba luật đã cài sẵn, vì thiếu chúng thì bảng xếp hạng đo nhiễu chứ không đo cơ hội:
  1. TƯƠNG ĐỐI, không tuyệt đối. Mọi nước cùng lên cùng xuống theo nhịp chung của sản phẩm,
     nên xu hướng đọc trên TỈ TRỌNG toàn cầu (`share_*`) chứ không trên số tuyệt đối.
  2. TÁCH phần mua khỏi phần tự nhiên. `User Organic` lấy thẳng từ Power BI; phía Android
     còn trừ lượt cài từ quảng cáo ra khỏi tổng lượt cài.
  3. GHI MẪU SỐ. Mỗi tỉ lệ đi kèm mẫu số của chính nó; nước dưới sàn mẫu bị đánh dấu
     `mau_nho=1` thay vì bị xoá — xoá đi thì người đọc tưởng nước đó không tồn tại.

Output (ghi vào Audited/, KHÔNG đụng Raw Data/):
  Audited/research/signal_matrix_<MÃ>_<kỳ>.csv   — một dòng một quốc gia
  Audited/research/signal_sources_<MÃ>.csv       — mỗi cột trỏ về file + cột gốc

Product-agnostic: đường dẫn dữ liệu đọc lúc chạy qua `scripts/product.py`; không gõ cứng
mã sản phẩm, mã thị trường hay tên app.

CLI:
  python scripts/market_signal_scan.py --product AA --start 2025-10-01 --end 2026-09-20
  python scripts/market_signal_scan.py --product AA --start 2025-10-01 --end 2026-09-20 --top 40
"""
from __future__ import annotations

import argparse
import csv
import glob
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from product import audited_dir, focus, raw_dir  # noqa: E402
from registry import project_field  # noqa: E402

PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]

# Tên nước mà bảng ISO không tra được, hoặc nguồn viết theo lối riêng. Giữ ở đây thay vì
# sửa dữ liệu: dữ liệu thô là bất biến, và lần kéo sau nguồn vẫn viết y như cũ.
NAME_FIXES = {
    "south korea": "KR", "korea": "KR", "russia": "RU", "vietnam": "VN", "viet nam": "VN",
    "laos": "LA", "macau": "MO", "hong kong": "HK", "taiwan": "TW", "czechia": "CZ",
    "czech republic": "CZ", "turkey": "TR", "türkiye": "TR", "iran": "IR", "syria": "SY",
    "bolivia": "BO", "venezuela": "VE", "tanzania": "TZ", "moldova": "MD", "brunei": "BN",
    "cape verde": "CV", "ivory coast": "CI", "côte d’ivoire": "CI", "cote d'ivoire": "CI",
    "democratic republic of the congo": "CD", "dr congo": "CD", "congo - kinshasa": "CD",
    "congo - brazzaville": "CG", "republic of the congo": "CG", "swaziland": "SZ",
    "myanmar (burma)": "MM", "burma": "MM", "palestine": "PS", "kosovo": "XK",
    "united states": "US", "united kingdom": "GB", "uk": "GB", "usa": "US",
    "micronesia": "FM", "st. lucia": "LC", "saint lucia": "LC",  # agnostic-ok: mã ISO quốc gia
    "north macedonia": "MK", "macedonia": "MK",  # agnostic-ok: mã ISO quốc gia
    "cayman islands": "KY", "curaçao": "CW", "curacao": "CW",
    "réunion": "RE", "reunion": "RE", "st. kitts & nevis": "KN", "st. vincent & grenadines": "VC",
    "antigua & barbuda": "AG", "trinidad & tobago": "TT", "bosnia & herzegovina": "BA",
    "u.s. virgin islands": "VI", "british virgin islands": "VG", "åland islands": "AX",
    "caribbean netherlands": "BQ", "sint maarten": "SX", "turks & caicos islands": "TC",
    "wallis & futuna": "WF", "st. martin": "MF", "st. barthélemy": "BL",
    "são tomé & príncipe": "ST", "timor-leste": "TL", "east timor": "TL",
    "eswatini": "SZ", "myanmar": "MM", "unknown": "", "(not set)": "", "other": "",
}
# Mã nguồn dùng không đúng ISO (ví dụ `UK` thay cho `GB`, `ZZ` cho phần không xác định).
CODE_FIXES = {"UK": "GB", "EL": "GR", "ZZ": "", "XX": "", "": "", "OTHER": "", "??": ""}

_iso_cache: dict[str, str] = {}


def iso2(value: str) -> str:
    """Tên nước hoặc mã bất kỳ -> mã ISO-2 in hoa. Trả '' khi không xác định được."""
    raw = (value or "").strip()
    if not raw:
        return ""
    if raw in _iso_cache:
        return _iso_cache[raw]
    key = raw.upper()
    if len(raw) == 2 and raw.isalpha():
        out = CODE_FIXES.get(key, key)
        _iso_cache[raw] = out
        return out
    low = raw.lower()
    out = NAME_FIXES.get(low, None)
    if out is None:
        try:
            import pycountry
            out = pycountry.countries.lookup(raw).alpha_2
        except Exception:
            out = ""
    _iso_cache[raw] = out
    return out


def country_name(code: str) -> str:
    try:
        import pycountry
        rec = pycountry.countries.get(alpha_2=code)
        return rec.name if rec else code
    except Exception:
        return code


def own_app_tokens() -> list[str]:
    """Tên app của SẢN PHẨM đang xét, đọc lúc chạy — gõ cứng vào đây là khoá script vào một app."""
    tokens = [PROJECT.lower()]
    try:
        name = (project_field("name") or "").strip().lower()
        if name:
            tokens.append(name)
    except Exception:
        pass
    try:
        for token in (project_field("brand_tokens") or []):
            token = str(token).strip().lower()
            if token:
                tokens.append(token)
    except Exception:
        pass
    return sorted(set(t for t in tokens if t))


_OWN_TOKENS = own_app_tokens()


def is_own_app(label: str) -> bool:
    low = (label or "").strip().lower()
    return any(low.startswith(t) or f"({t})" in low for t in _OWN_TOKENS)


def num(value) -> float:
    try:
        return float(str(value).replace(",", "").strip() or 0)
    except (TypeError, ValueError):
        return 0.0


def in_range(day: str, start: str, end: str) -> bool:
    return bool(day) and start <= day[:10] <= end


def month_of(day: str) -> str:
    return day[:7]


def read_csv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


# ── Nguồn 1: Business Metrics theo quốc gia (Power BI) ──────────────────────
def load_business(start: str, end: str) -> tuple[dict, dict]:
    base = raw_dir("Business Metrics", "By Country", code=PROJECT)
    per_country: dict[str, dict] = defaultdict(lambda: defaultdict(float))
    per_month: dict[str, dict] = defaultdict(lambda: defaultdict(float))
    fields = ["Total rev", "IAP", "Admob", "Number transaction", "Total User",
              "New User Tổng", "Returning User", "User Ads", "User Organic",
              "ME Ads Install", "ME Ads Non-Install", "FO"]
    for path in sorted(base.glob(f"{PROJECT}_busMetrics_byCountry_daily_*.csv")):
        for row in read_csv(path):
            day = (row.get("Date") or "")[:10]
            if not in_range(day, start, end):
                continue
            code = iso2(row.get("Country", ""))
            if not code:
                continue
            for name in fields:
                value = num(row.get(name))
                per_country[code][name] += value
                per_month[(code, month_of(day))][name] += value
    return per_country, per_month


# ── Nguồn 2: lượt cài Android theo quốc gia (Play Console GCS) ──────────────
def load_installs(start: str, end: str) -> tuple[dict, dict]:
    base = raw_dir("UA", "ASO", "Play Console", "GCS", code=PROJECT)
    per_country: dict[str, dict] = defaultdict(lambda: defaultdict(float))
    per_month: dict[str, dict] = defaultdict(lambda: defaultdict(float))
    for path in sorted(base.glob("PlayGCS_Installs_byCountry_Daily_*.csv")):
        for row in read_csv(path):
            day = (row.get("Date") or "")[:10]
            if not in_range(day, start, end):
                continue
            code = iso2(row.get("Country", ""))
            if not code:
                continue
            for src, dst in (("Daily Device Installs", "adr_installs"),
                             ("Daily Device Uninstalls", "adr_uninstalls")):
                value = num(row.get(src))
                per_country[code][dst] += value
                per_month[(code, month_of(day))][dst] += value
            active = num(row.get("Active Device Installs"))
            per_country[code]["adr_active_max"] = max(per_country[code]["adr_active_max"], active)
    return per_country, per_month


# ── Nguồn 3: chi phí quảng cáo theo quốc gia (3 kênh đã gộp) ────────────────
def load_paid(start: str, end: str) -> tuple[dict, dict]:
    path = raw_dir("UA", "Paid Ads", "Cleaned", code=PROJECT) / f"paid_ads_{PROJECT}_all_cleaned.csv"
    per_country: dict[str, dict] = defaultdict(lambda: defaultdict(float))
    channels: dict[str, dict] = defaultdict(lambda: defaultdict(float))
    if not path.exists():
        return per_country, channels
    for row in read_csv(path):
        day = (row.get("date") or "")[:10]
        if not in_range(day, start, end):
            continue
        code = iso2(row.get("country_code") or row.get("country_name") or "")
        if not code:
            continue
        channel = (row.get("channel") or "").strip()
        kind = (row.get("type") or "").strip().lower()
        spend, conv = num(row.get("spend")), num(row.get("conversion"))
        impr, click = num(row.get("impression")), num(row.get("click"))
        per_country[code]["ads_spend"] += spend
        per_country[code]["ads_impression"] += impr
        per_country[code]["ads_click"] += click
        channels[(code, channel)]["spend"] += spend
        # CPI chỉ có nghĩa trên dòng LƯỢT CÀI. Chiến dịch mục tiêu khác (non_install) đếm
        # "conversion" là sự kiện khác — cộng chung rồi chia ra một con số không phải CPI.
        if kind == "install":
            per_country[code]["ads_conversion"] += conv
            per_country[code]["ads_spend_install"] += spend
            channels[(code, channel)]["conversion"] += conv
            channels[(code, channel)]["spend_install"] += spend
    return per_country, channels


# ── Nguồn 4: giữ chân theo quốc gia (GA4), tách nhóm từ quảng cáo ───────────
def load_retention() -> dict:
    base = raw_dir("GA4", "adhoc", code=PROJECT)
    out: dict[str, dict] = defaultdict(lambda: defaultdict(float))
    for path in sorted(base.glob("market_device_retention_*.csv")):
        for row in read_csv(path):
            code = iso2(row.get("country", ""))
            if not code:
                continue
            uac = "khong" not in (row.get("nhom") or "").strip().lower()
            tag = "uac" if uac else "org"
            out[code][f"{tag}_cohort"] += num(row.get("cohort"))
            out[code][f"{tag}_coh_d1"] += num(row.get("coh_d1"))
            out[code][f"{tag}_d1_users"] += num(row.get("d1_users"))
            out[code][f"{tag}_coh_d7"] += num(row.get("coh_d7"))
            out[code][f"{tag}_d7_users"] += num(row.get("d7_users"))
            out[code][f"{tag}_churn_d0"] += num(row.get("churn_d0_users"))
    return out


# ── Nguồn 5: uy tín cửa hàng iOS + khe hở từ khoá ───────────────────────────
def load_store() -> tuple[dict, dict]:
    listing = raw_dir("UA", "ASO", "Store Listing", code=PROJECT)
    ratings: dict[str, dict] = defaultdict(dict)
    for path in sorted(listing.glob("StoreListing_iOS_*.csv")):
        for row in read_csv(path):
            code = iso2(row.get("country", ""))
            app = (row.get("app_name") or "").strip()
            if not code or not app:
                continue
            slot = ratings[code]
            if is_own_app(app):
                slot["ios_rating"] = num(row.get("rating_avg"))
                slot["ios_rating_n"] = num(row.get("rating_count"))
            else:
                slot["rival_rating_sum"] = slot.get("rival_rating_sum", 0) + num(row.get("rating_avg"))
                slot["rival_rating_cnt"] = slot.get("rival_rating_cnt", 0) + 1
                slot["rival_rating_n"] = slot.get("rival_rating_n", 0) + num(row.get("rating_count"))

    grid = raw_dir("UA", "ASO", "Keyword Rank", code=PROJECT)
    kw: dict[str, dict] = defaultdict(lambda: defaultdict(float))
    rank_cols_cache: list[str] = []
    for path in sorted(grid.glob("KeywordRank_iOS_*head*.csv")):
        rows = read_csv(path)
        if not rows:
            continue
        rank_cols = [c for c in rows[0] if c.startswith("rank_")]
        rank_cols_cache = rank_cols
        own = next((c for c in rank_cols if is_own_app(c[len("rank_"):])), None)
        for row in rows:
            code = iso2(row.get("country", ""))
            if not code or (row.get("measured") or "") != "1":
                continue
            slot = kw[code]
            slot["kw_cells"] += 1
            if own and (row.get(own) or "").strip():
                slot["kw_present"] += 1
                slot["kw_rank_sum"] += num(row.get(own))
            rivals = [c for c in rank_cols if c != own]
            slot["kw_rival_top10"] += sum(
                1 for c in rivals if (row.get(c) or "").strip() and num(row.get(c)) <= 10)
            slot["kw_rival_slots"] += len(rivals)
    return ratings, dict(kw) if rank_cols_cache else {}


# ── Nguồn 6: doanh thu Android theo nước người mua (báo cáo tài chính Play) ──
def load_play_earnings(start: str, end: str) -> dict:
    base = raw_dir("Business Metrics", "Play Earnings", code=PROJECT)
    out: dict[str, dict] = defaultdict(lambda: defaultdict(float))
    for path in sorted(base.glob("PlayEarnings_byBuyerCountry_*.csv")):
        month = re.search(r"(\d{4}-\d{2})", path.name)
        if not month or not (start[:7] <= month.group(1) <= end[:7]):
            continue
        for row in read_csv(path):
            code = iso2(row.get("buyer_country", ""))
            if not code:
                continue
            out[code]["adr_gross_usd"] += num(row.get("gross_charge"))
            out[code]["adr_net_usd"] += num(row.get("net_all"))
            out[code]["adr_refund_usd"] += num(row.get("refund"))
            out[code]["adr_orders"] += num(row.get("n_charge"))
    return out


def load_industry() -> dict:
    """Cỡ ngành theo nước từ AppTweak Market Intelligence (dữ liệu DỌC NGÀNH, sống ở gốc repo).

    Đây là lượt tải của CẢ DANH MỤC (Lifestyle / Entertainment / Education), không phải riêng
    nhóm app tô màu — dùng để so tương quan giữa các nước, không đọc như quy mô ngành tô màu.
    """
    base = raw_dir("Market Metrics", code=PROJECT)   # dọc ngành: nằm ở gốc repo, không dưới products/
    out: dict[str, dict] = defaultdict(lambda: defaultdict(float))
    for path in base.glob("*/AppTweak/at_mi_market_share_*.csv"):
        for row in read_csv(path):
            code = iso2(row.get("country", ""))
            if not code:
                continue
            store = (row.get("store") or "").strip()
            key = f"cat_dl_{store}" if store else "cat_dl"
            out[code][key] += num(row.get("downloads"))
    return out


def load_store_cvr() -> dict:
    """Benchmark chuyển đổi của ngành theo nước (AppTweak category benchmarks)."""
    base = raw_dir("Market Metrics", code=PROJECT)
    acc: dict[str, list] = defaultdict(list)
    for path in base.glob("*/AppTweak/at_category_benchmarks_*.csv"):
        for row in read_csv(path):
            code = iso2(row.get("country", ""))
            value = num(row.get("impressions_to_units"))
            if code and value:
                acc[code].append(value)
    return {code: sum(values) / len(values) for code, values in acc.items() if values}


def write_monthly(out_dir: Path, token: str, biz_month: dict, inst_month: dict) -> Path:
    """Chuỗi THÁNG theo nước — nguyên liệu vẽ đường xu hướng, kèm tỉ trọng toàn cầu từng tháng.

    Có cả giá trị tuyệt đối lẫn tỉ trọng vì hai thứ kể hai câu chuyện khác nhau: khi cả sản
    phẩm cùng đi xuống, chỉ tỉ trọng mới cho biết nước nào đang khá lên so với phần còn lại.
    """
    months = sorted({m for _, m in biz_month} | {m for _, m in inst_month})
    totals = {m: {"Total rev": 0.0, "User Organic": 0.0, "Total User": 0.0, "adr_installs": 0.0}
              for m in months}
    for (code, month), values in biz_month.items():
        for key in ("Total rev", "User Organic", "Total User"):
            totals[month][key] += values.get(key, 0.0)
    for (code, month), values in inst_month.items():
        totals[month]["adr_installs"] += values.get("adr_installs", 0.0)

    dest = out_dir / f"monthly_by_country_{PROJECT}_{token}.csv"
    with dest.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["iso2", "country", "month", "re_vnd", "re_share_pct", "user_tong",
                         "user_organic", "org_share_pct", "adr_installs", "adr_install_share_pct"])
        codes = sorted({c for c, _ in biz_month} | {c for c, _ in inst_month})
        for code in codes:
            for month in months:
                b = biz_month.get((code, month), {})
                i = inst_month.get((code, month), {})
                if not b and not i:
                    continue
                tot = totals[month]
                writer.writerow([
                    code, country_name(code), month,
                    round(b.get("Total rev", 0.0)),
                    round(100 * b.get("Total rev", 0.0) / tot["Total rev"], 4) if tot["Total rev"] else "",
                    round(b.get("Total User", 0.0)),
                    round(b.get("User Organic", 0.0)),
                    round(100 * b.get("User Organic", 0.0) / tot["User Organic"], 4) if tot["User Organic"] else "",
                    round(i.get("adr_installs", 0.0)),
                    round(100 * i.get("adr_installs", 0.0) / tot["adr_installs"], 4) if tot["adr_installs"] else "",
                ])
    return dest


def write_shelf(out_dir: Path, token: str) -> Path | None:
    """Ai đang chiếm kệ hàng: top-10 app trả về cho một cụm từ BẢN NGỮ ở từng nước.

    Bảng 5 đối thủ do team chốt chỉ nhìn thấy đối thủ toàn cầu. Kết quả tìm kiếm thật của từng
    cửa hàng mới cho thấy đối thủ NỘI ĐỊA — thứ quyết định có chen được vào nước đó hay không.
    """
    base = raw_dir("Market Metrics", code=PROJECT)
    rows = []
    for path in sorted(base.glob("*/AppTweak/at_exact_searches_*.csv")):
        for row in read_csv(path):
            code = iso2(row.get("country", ""))
            name = (row.get("attributes.name") or "").strip()
            if not code or not name:
                continue
            rows.append({
                "iso2": code,
                "term": (row.get("term") or "").strip(),
                "language": (row.get("language") or "").strip(),
                "position": (row.get("attributes.chartPositions.appStore.position") or "").strip(),
                "app": name,
                "developer": (row.get("attributes.artistName") or "").strip(),
                "bundle": (row.get("attributes.platformAttributes.ios.bundleId") or "").strip(),
                "subtitle": (row.get("attributes.platformAttributes.ios.subtitle") or "").strip(),
                "rating": (row.get("attributes.userRating.value") or "").strip(),
                "rating_n": (row.get("attributes.userRating.ratingCount") or "").strip(),
                "la_san_pham_nha_minh": int(is_own_app(name)),
            })
    if not rows:
        return None
    dest = out_dir / f"shelf_by_country_{PROJECT}_{token}.csv"
    with dest.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return dest


def share_trend(per_month: dict, field: str, months: list[str]) -> dict[str, tuple]:
    """Tỉ trọng toàn cầu của mỗi nước ở nửa đầu và nửa sau kỳ.

    Đọc trên tỉ trọng chứ không trên số tuyệt đối: khi cả sản phẩm cùng lên hoặc cùng
    xuống, số tuyệt đối làm mọi nước trông giống nhau và bảng xếp hạng chỉ đo nhịp chung.
    """
    half = len(months) // 2 or 1
    early, late = set(months[:half]), set(months[half:])
    tot = {"early": 0.0, "late": 0.0}
    per: dict[str, dict] = defaultdict(lambda: {"early": 0.0, "late": 0.0})
    for (code, month), values in per_month.items():
        bucket = "early" if month in early else ("late" if month in late else None)
        if not bucket:
            continue
        value = values.get(field, 0.0)
        per[code][bucket] += value
        tot[bucket] += value
    out = {}
    for code, halves in per.items():
        s_early = halves["early"] / tot["early"] if tot["early"] else 0.0
        s_late = halves["late"] / tot["late"] if tot["late"] else 0.0
        out[code] = (s_early, s_late, s_late - s_early, halves["early"], halves["late"])
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (hoặc biến môi trường PROJECT_CODE)")
    ap.add_argument("--start", required=True, help="YYYY-MM-DD")
    ap.add_argument("--end", required=True, help="YYYY-MM-DD")
    ap.add_argument("--min-revenue", type=float, default=0.0,
                    help="bỏ nước có doanh thu kỳ dưới mức này (đơn vị nguồn)")
    ap.add_argument("--top", type=int, default=0, help="chỉ in N nước đầu bảng ra màn hình")
    args = ap.parse_args()

    start, end = args.start, args.end
    biz, biz_month = load_business(start, end)
    inst, inst_month = load_installs(start, end)
    paid, paid_channels = load_paid(start, end)
    ret = load_retention()
    ratings, kw = load_store()
    earn = load_play_earnings(start, end)
    industry = load_industry()
    industry_cvr = load_store_cvr()

    if not biz:
        print("Lỗi: chưa có Business Metrics theo quốc gia. Chạy trước:\n"
              f"  python scripts/powerbi_country_pull.py --product {PROJECT} "
              f"--start {start} --end {end}")
        return 1

    months = sorted({m for _, m in biz_month})
    rev_trend = share_trend(biz_month, "Total rev", months)
    org_trend = share_trend(biz_month, "User Organic", months)
    inst_months = sorted({m for _, m in inst_month})
    inst_trend = share_trend(inst_month, "adr_installs", inst_months) if inst_months else {}

    codes = set(biz) | set(inst) | set(earn)
    total_rev = sum(v["Total rev"] for v in biz.values()) or 1.0

    rows = []
    for code in sorted(codes):
        b, i, p = biz.get(code, {}), inst.get(code, {}), paid.get(code, {})
        r, s, k, e = ret.get(code, {}), ratings.get(code, {}), kw.get(code, {}), earn.get(code, {})
        ind = industry.get(code, {})

        revenue = b.get("Total rev", 0.0)
        users = b.get("Total User", 0.0)
        organic = b.get("User Organic", 0.0)
        ads_users = b.get("User Ads", 0.0)
        orders = b.get("Number transaction", 0.0)
        spend = p.get("ads_spend", 0.0)
        conv = p.get("ads_conversion", 0.0)

        adr_inst = i.get("adr_installs", 0.0)
        adr_org_inst = max(adr_inst - conv, 0.0) if adr_inst else 0.0

        org_cohort = r.get("org_coh_d1", 0.0)
        org_d1 = (r.get("org_d1_users", 0.0) / org_cohort) if org_cohort >= 1 else None
        org_cohort7 = r.get("org_coh_d7", 0.0)
        org_d7 = (r.get("org_d7_users", 0.0) / org_cohort7) if org_cohort7 >= 1 else None
        uac_cohort = r.get("uac_coh_d1", 0.0)
        uac_d1 = (r.get("uac_d1_users", 0.0) / uac_cohort) if uac_cohort >= 1 else None

        rival_rating = (s.get("rival_rating_sum", 0) / s["rival_rating_cnt"]) if s.get("rival_rating_cnt") else None
        kw_cells = k.get("kw_cells", 0)
        kw_presence = (k.get("kw_present", 0) / kw_cells) if kw_cells else None
        rival_grip = (k.get("kw_rival_top10", 0) / k["kw_rival_slots"]) if k.get("kw_rival_slots") else None

        rt = rev_trend.get(code, (0, 0, 0, 0, 0))
        ot = org_trend.get(code, (0, 0, 0, 0, 0))
        it = inst_trend.get(code, (0, 0, 0, 0, 0))

        small = int(revenue < max(args.min_revenue, 1) or users < 50)
        rows.append({
            "iso2": code,
            "country": country_name(code),
            "re_vnd": round(revenue),
            "re_share_pct": round(100 * revenue / total_rev, 4),
            "re_share_early_pct": round(100 * rt[0], 4),
            "re_share_late_pct": round(100 * rt[1], 4),
            "re_share_delta_pt": round(100 * rt[2], 4),
            "iap_vnd": round(b.get("IAP", 0.0)),
            "admob_vnd": round(b.get("Admob", 0.0)),
            "so_don": round(orders),
            "user_tong": round(users),
            "user_ads": round(ads_users),
            "user_organic": round(organic),
            "organic_share_pct": round(100 * organic / users, 2) if users else "",
            "org_share_early_pct": round(100 * ot[0], 4),
            "org_share_late_pct": round(100 * ot[1], 4),
            "org_share_delta_pt": round(100 * ot[2], 4),
            "arpu_vnd": round(revenue / users) if users else "",
            "arppu_vnd": round(revenue / orders) if orders else "",
            "cr_don_tren_user_pct": round(100 * orders / users, 3) if users else "",
            "me_ads_vnd": round(b.get("ME Ads Install", 0.0) + b.get("ME Ads Non-Install", 0.0)),
            "ads_spend_vnd": round(spend),
            "ads_conversion": round(conv),
            "ads_spend_install_vnd": round(p.get("ads_spend_install", 0.0)),
            "cpi_vnd": round(p.get("ads_spend_install", 0.0) / conv) if conv >= 10 else "",
            "ctr_pct": round(100 * p.get("ads_click", 0) / p["ads_impression"], 3) if p.get("ads_impression") else "",
            "adr_installs": round(adr_inst),
            "adr_uninstalls": round(i.get("adr_uninstalls", 0.0)) if i.get("adr_uninstalls") else "",
            "adr_uninstall_rate_pct": (round(100 * i.get("adr_uninstalls", 0) / adr_inst, 2)
                                       if adr_inst and i.get("adr_uninstalls") else ""),
            "adr_installs_organic_est": round(adr_org_inst),
            "adr_install_share_early_pct": round(100 * it[0], 4),
            "adr_install_share_late_pct": round(100 * it[1], 4),
            "adr_install_share_delta_pt": round(100 * it[2], 4),
            "adr_gross_usd": round(e.get("adr_gross_usd", 0.0), 2),
            "adr_orders": round(e.get("adr_orders", 0.0)),
            "ga4_org_cohort": round(org_cohort),
            "ga4_org_d1_pct": round(100 * org_d1, 2) if org_d1 is not None else "",
            "ga4_org_d7_pct": round(100 * org_d7, 2) if org_d7 is not None else "",
            "ga4_uac_cohort": round(uac_cohort),
            "ga4_uac_d1_pct": round(100 * uac_d1, 2) if uac_d1 is not None else "",
            "ios_rating": s.get("ios_rating", ""),
            "ios_rating_n": round(s.get("ios_rating_n", 0)) if s.get("ios_rating_n") else "",
            "rival_rating_avg": round(rival_rating, 2) if rival_rating is not None else "",
            "rival_rating_n": round(s.get("rival_rating_n", 0)) if s.get("rival_rating_n") else "",
            "cat_downloads_ios": round(ind.get("cat_dl_ios", 0.0)),
            "cat_downloads_android": round(ind.get("cat_dl_android", 0.0)),
            "industry_impr_to_units_pct": (round(100 * industry_cvr[code], 3)
                                           if code in industry_cvr else ""),
            "kw_cells": round(kw_cells),
            "kw_presence_pct": round(100 * kw_presence, 1) if kw_presence is not None else "",
            "kw_rank_median": round(k.get("kw_rank_sum", 0) / k["kw_present"], 1) if k.get("kw_present") else "",
            "rival_top10_grip_pct": round(100 * rival_grip, 1) if rival_grip is not None else "",
            "mau_nho": small,
        })

    rows.sort(key=lambda x: -x["re_vnd"])

    out_dir = audited_dir("research", code=PROJECT)
    out_dir.mkdir(parents=True, exist_ok=True)
    token = f"{start[:7]}_{end[:7]}"
    matrix_path = out_dir / f"signal_matrix_{PROJECT}_{token}.csv"
    with matrix_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    chan_path = out_dir / f"signal_channels_{PROJECT}_{token}.csv"
    with chan_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["iso2", "country", "channel", "spend_vnd", "spend_install_vnd",
                         "conversion_install", "cpi_vnd"])
        for (code, channel), value in sorted(paid_channels.items(), key=lambda kv: -kv[1]["spend"]):
            conv = value["conversion"]
            spend_i = value.get("spend_install", 0.0)
            writer.writerow([code, country_name(code), channel, round(value["spend"]),
                             round(spend_i), round(conv),
                             round(spend_i / conv) if conv >= 10 else ""])

    sources = [
        ("re_vnd · iap_vnd · admob_vnd · so_don · user_tong · user_ads · user_organic · me_ads_vnd",
         f"products/{PROJECT}/Raw Data/Business Metrics/By Country/{PROJECT}_busMetrics_byCountry_daily_*.csv",
         "Total rev · IAP · Admob · Number transaction · Total User · User Ads · User Organic · ME Ads *",
         "Power BI, hạt ngày × quốc gia, KHÔNG tách platform"),
        ("adr_installs · adr_uninstalls · adr_active",
         f"products/{PROJECT}/Raw Data/UA/ASO/Play Console/GCS/PlayGCS_Installs_byCountry_Daily_*.csv",
         "Daily Device Installs · Daily Device Uninstalls · Active Device Installs",
         "Play Console bulk export, chỉ Android"),
        ("ads_spend_vnd · ads_conversion · cpi_vnd · ctr_pct",
         f"products/{PROJECT}/Raw Data/UA/Paid Ads/Cleaned/paid_ads_{PROJECT}_all_cleaned.csv",
         "spend · conversion · impression · click",
         "3 kênh đã gộp; mã nước đã chuẩn hoá (nguồn có cả GB lẫn UK)"),
        ("ga4_org_d1_pct · ga4_org_d7_pct · ga4_uac_d1_pct",
         f"products/{PROJECT}/Raw Data/GA4/adhoc/market_device_retention_*.csv",
         "country · nhom · cohort · coh_d1 · d1_users · coh_d7 · d7_users",
         "org = nhóm KHÔNG phải UAC; kỳ của file, không phải kỳ báo cáo"),
        ("ios_rating · rival_rating_avg",
         f"products/{PROJECT}/Raw Data/UA/ASO/Store Listing/StoreListing_iOS_*.csv",
         "country · app_name · rating_avg · rating_count",
         "ảnh chụp một thời điểm, không phải chuỗi thời gian"),
        ("kw_presence_pct · kw_rank_median · rival_top10_grip_pct",
         f"products/{PROJECT}/Raw Data/UA/ASO/Keyword Rank/KeywordRank_iOS_*head*.csv",
         "country · keyword · measured · rank_*",
         "lưới nhiều từ khoá × nhiều nước; presence tính trên mọi ô measured=1"),
        ("cat_downloads_ios · cat_downloads_android · industry_impr_to_units_pct",
         "Raw Data/Market Metrics/<ngành>/<năm>/AppTweak/at_mi_market_share_*.csv · at_category_benchmarks_*.csv",
         "country · store · downloads · impressions_to_units",
         "lượt tải CẢ DANH MỤC (Lifestyle/Entertainment/Education), ước lượng của AppTweak — "
         "chỉ so tương quan giữa các nước, không trộn với số thật của sản phẩm"),
        ("shelf_by_country_*.csv (file riêng)",
         "Raw Data/Market Metrics/<ngành>/<năm>/AppTweak/at_exact_searches_*.csv",
         "country · term · attributes.name · artistName · userRating.*",
         "top-10 app trả về cho một cụm từ bản ngữ; đây là nơi thấy đối thủ NỘI ĐỊA"),
        ("adr_gross_usd · adr_net_usd · adr_orders",
         f"products/{PROJECT}/Raw Data/Business Metrics/Play Earnings/PlayEarnings_byBuyerCountry_*.csv",
         "buyer_country · gross_charge · net_all · n_charge",
         "USD, chỉ Android, theo nước của phương thức thanh toán"),
    ]
    src_path = out_dir / f"signal_sources_{PROJECT}.csv"
    with src_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["cot_trong_ma_tran", "file_nguon", "cot_nguon", "luu_y"])
        writer.writerows(sources)

    shelf_path = write_shelf(out_dir, token)
    monthly_path = write_monthly(out_dir, token, biz_month, inst_month)

    print(f"✓ {len(rows)} quốc gia × {len(rows[0])} cột → {matrix_path.relative_to(ROOT)}")
    print(f"✓ chuỗi tháng theo nước → {monthly_path.relative_to(ROOT)}")
    if shelf_path:
        print(f"✓ kệ hàng theo nước → {shelf_path.relative_to(ROOT)}")
    print(f"✓ kênh theo nước → {chan_path.relative_to(ROOT)}")
    print(f"✓ sổ nguồn → {src_path.relative_to(ROOT)}")
    print(f"   kỳ {start} → {end} | {len(months)} tháng | tổng Total rev {total_rev:,.0f}")

    if args.top:
        head = ["iso2", "re_share_pct", "re_share_delta_pt", "organic_share_pct",
                "org_share_delta_pt", "arpu_vnd", "ga4_org_d1_pct", "cpi_vnd",
                "kw_presence_pct", "mau_nho"]
        print("\n" + " ".join(f"{h:>18}" for h in head))
        for row in rows[:args.top]:
            print(" ".join(f"{str(row[h]):>18}" for h in head))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
