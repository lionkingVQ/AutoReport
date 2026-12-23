"""Pull BM data for Better Me campaign window + YoY/PoP comparison + daily breakdown."""
import csv
import sys
from pathlib import Path
from collections import defaultdict
from datetime import datetime, date, timedelta

sys.stdout.reconfigure(encoding="utf-8")

BM_2025 = Path("d:/eUp/Mazii/mazii-strategy/Raw Data/Business Metrics/2025")
BM_2026 = Path("d:/eUp/Mazii/mazii-strategy/Raw Data/Business Metrics/2026")
OUT = Path("C:/Users/Admin/.claude/projects/d--eUp-Mazii/extract/bm_better_me_analysis.md")

MARKETS = ["VN", "JP", "ID", "TW"]
PLATFORMS = ["iOS", "Adr", "Web"]

# Window definitions
PHASES = {
    "phase1_help": (date(2026, 1, 5), date(2026, 1, 11)),
    "phase2_better": (date(2026, 1, 12), date(2026, 1, 16)),
    "phase3_sustain": (date(2026, 1, 17), date(2026, 1, 20)),
    "campaign_total": (date(2026, 1, 5), date(2026, 1, 20)),
    "pre_campaign": (date(2025, 12, 16), date(2025, 12, 31)),  # 16 days, comparable length to campaign
    "yoy_campaign": (date(2025, 1, 5), date(2025, 1, 20)),
    "yoy_pre": (date(2024, 12, 16), date(2024, 12, 31)),  # only if 2024 data available
}


def parse_date(s):
    s = (s or "").strip()
    if not s:
        return None
    s = s.split()[0]
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    return None


def to_float(s):
    if s is None or s == "":
        return 0.0
    try:
        return float(str(s).replace(",", ""))
    except ValueError:
        return 0.0


def load_market_platform(market: str, platform: str, year: int):
    """Return list of dict rows. Auto-discover file."""
    if year == 2025:
        path = BM_2025 / f"MA_busMetrics_{market}_{platform}_2025.csv"
    else:
        # 2026 — we have Q1 files for ID/JP/TW/VN per platform
        path = BM_2026 / f"MA_busMetrics_{market}_{platform}_Q1_2026.csv"
    if not path.exists():
        return []
    rows = []
    with path.open(encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for r in reader:
            d = parse_date(r.get("Date"))
            if d is None:
                continue
            rows.append({
                "date": d,
                "re": to_float(r.get("Re")),
                "iap": to_float(r.get("IAP")),
                "admob": to_float(r.get("Admob")),
                "mobile": to_float(r.get("Mobile")),
                "web": to_float(r.get("Web")),
                "orders": to_float(r.get("Số đơn")),
                "user_total": to_float(r.get("User tổng")),
                "new_user": to_float(r.get("New User Tổng")),
                "returning_user": to_float(r.get("Returning User")),
                "user_ads": to_float(r.get("User Ads")),
                "user_org": to_float(r.get("User Organic")),
                "me_total": to_float(r.get("ME tổng")),
                "me_ads_install": to_float(r.get("ME Ads Install")),
                "cpi_ads": to_float(r.get("CPI Ads")),
                "cr_total": to_float(r.get("%CR_Tổng")),
            })
    return rows


def filter_window(rows, start: date, end: date):
    return [r for r in rows if start <= r["date"] <= end]


def aggregate(rows):
    """Sum over rows + derive metrics."""
    if not rows:
        return None
    agg = {
        "re": sum(r["re"] for r in rows),
        "iap": sum(r["iap"] for r in rows),
        "admob": sum(r["admob"] for r in rows),
        "mobile": sum(r["mobile"] for r in rows),
        "web": sum(r["web"] for r in rows),
        "orders": sum(r["orders"] for r in rows),
        "user_total": sum(r["user_total"] for r in rows),
        "new_user": sum(r["new_user"] for r in rows),
        "returning_user": sum(r["returning_user"] for r in rows),
        "user_ads": sum(r["user_ads"] for r in rows),
        "user_org": sum(r["user_org"] for r in rows),
        "me_total": sum(r["me_total"] for r in rows),
        "me_ads_install": sum(r["me_ads_install"] for r in rows),
        "n_days": len(rows),
    }
    # Derived
    agg["transfer"] = agg["iap"] + agg["mobile"]  # MKT scope: Re_MKT excludes Admob + Web
    agg["re_no_admob"] = agg["re"] - agg["admob"]
    agg["arppu"] = (agg["re"] - agg["admob"]) / agg["orders"] if agg["orders"] > 0 else 0
    agg["cr_nu"] = agg["orders"] / agg["new_user"] if agg["new_user"] > 0 else 0  # CR theo NU
    agg["cr_total"] = agg["orders"] / agg["user_total"] if agg["user_total"] > 0 else 0
    agg["me_re_noadmob"] = agg["me_total"] / (agg["re"] - agg["admob"]) if (agg["re"] - agg["admob"]) > 0 else 0
    agg["cpi_ads"] = agg["me_ads_install"] / agg["user_ads"] if agg["user_ads"] > 0 else 0
    agg["org_pct"] = agg["user_org"] / agg["user_total"] if agg["user_total"] > 0 else 0
    return agg


def fmt_int(n):
    if n is None or n == 0:
        return "-"
    return f"{n:,.0f}"


def fmt_pct(n):
    if n is None:
        return "-"
    return f"{n*100:.2f}%"


def fmt_vnd(n):
    if n is None or n == 0:
        return "-"
    if n >= 1e9:
        return f"{n/1e9:.2f}B"
    if n >= 1e6:
        return f"{n/1e6:.1f}M"
    return f"{n/1e3:.0f}K"


def fmt_diff(curr, prev):
    if prev is None or prev == 0:
        return "n/a"
    diff = (curr - prev) / prev
    sign = "+" if diff >= 0 else ""
    return f"{sign}{diff*100:.1f}%"


# ============ Load ALL data ============
data = {}  # data[market][platform][year] = list of dicts
for m in MARKETS:
    data[m] = {}
    for p in PLATFORMS:
        data[m][p] = {}
        data[m][p][2025] = load_market_platform(m, p, 2025)
        data[m][p][2026] = load_market_platform(m, p, 2026)

# Combine all platforms per market for given window
def market_total(market, year, start, end):
    """Aggregate all platforms (iOS + Adr + Web) for a market in window."""
    rows = []
    for p in PLATFORMS:
        rows.extend(filter_window(data[market][p][year], start, end))
    return aggregate(rows) if rows else None


# Per-platform aggregate
def market_platform(market, platform, year, start, end):
    rows = filter_window(data[market][platform][year], start, end)
    return aggregate(rows) if rows else None


# ============ Build report ============
lines = []
lines.append("# Campaign Better Me — Business Metrics Analysis (BM cross-market)")
lines.append("")
lines.append("## Method & Definitions")
lines.append("")
lines.append("- **Data source:** `Raw Data/Business Metrics/{2025,2026}/MA_busMetrics_{Market}_{Platform}_{Period}.csv` — daily granularity, 27-col schema per CLAUDE.md")
lines.append("- **Window definitions:**")
lines.append("  - **Phase 1 Help Me:** 05-11/01/2026 (7 days)")
lines.append("  - **Phase 2 Better Me:** 12-16/01/2026 (5 days)")
lines.append("  - **Phase 3 Sustain:** 17-20/01/2026 (4 days)")
lines.append("  - **Campaign total:** 05-20/01/2026 (16 days)")
lines.append("  - **Pre-campaign baseline:** 16-31/12/2025 (16 days, same length)")
lines.append("  - **YoY same-window:** 05-20/01/2025 (16 days)")
lines.append("- **Re scope (MKT default):** `Transfer = IAP + Mobile` (loại Admob — Product control; loại Web — separate platform)")
lines.append("- **Derived metrics:**")
lines.append("  - `ARPPU = (Re - Admob) / Số đơn`")
lines.append("  - `Me/Re_NoAdmob = ME tổng / (Re - Admob)`")
lines.append("  - `CR_NU = Số đơn / New User Tổng`")
lines.append("  - `CR_Total = Số đơn / User tổng`")
lines.append("  - `Org% = User Organic / User tổng`")
lines.append("- **Returning User:** RE-INSTALL events (per CLAUDE.md), KHÔNG phải DAU active.")
lines.append("- **All-platform aggregate:** sum iOS + Adr + Web per market.")
lines.append("")

# ============ Section 1: Cross-market campaign window summary ============
lines.append("## 1. Cross-market summary — Campaign window (05-20/01/2026)")
lines.append("")
lines.append("| Market | User Total | NU | RU (re-install) | User Ads | Org% | Số đơn | Re Total | Transfer (MKT) | Admob | ARPPU | CR_NU | ME Tổng | Me/Re NoAdmob | CPI Ads |")
lines.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for m in MARKETS:
    a = market_total(m, 2026, *PHASES["campaign_total"])
    if not a:
        lines.append(f"| {m} | — | — | — | — | — | — | — | — | — | — | — | — | — | — |")
        continue
    lines.append(f"| {m} | {fmt_int(a['user_total'])} | {fmt_int(a['new_user'])} | {fmt_int(a['returning_user'])} | {fmt_int(a['user_ads'])} | {fmt_pct(a['org_pct'])} | {fmt_int(a['orders'])} | {fmt_vnd(a['re'])} | {fmt_vnd(a['transfer'])} | {fmt_vnd(a['admob'])} | {fmt_int(a['arppu'])} | {fmt_pct(a['cr_nu'])} | {fmt_vnd(a['me_total'])} | {fmt_pct(a['me_re_noadmob'])} | {fmt_int(a['cpi_ads'])} |")

# ============ Section 2: Per-market YoY + PoP comparison ============
lines.append("")
lines.append("## 2. YoY (vs same window 2025) + PoP (vs pre-campaign 16-31/12/2025) per market")
lines.append("")
for m in MARKETS:
    curr = market_total(m, 2026, *PHASES["campaign_total"])
    pre = market_total(m, 2025, *PHASES["pre_campaign"])
    yoy = market_total(m, 2025, *PHASES["yoy_campaign"])
    if not curr:
        continue
    lines.append(f"### {m}")
    lines.append("")
    lines.append("| Metric | Campaign 05-20/01/2026 | vs Pre-campaign 16-31/12/2025 | vs YoY 05-20/01/2025 |")
    lines.append("|---|---|---|---|")
    metrics = [
        ("User Total", "user_total", fmt_int),
        ("New User", "new_user", fmt_int),
        ("Returning User (re-install)", "returning_user", fmt_int),
        ("User Ads", "user_ads", fmt_int),
        ("User Organic", "user_org", fmt_int),
        ("Org %", "org_pct", fmt_pct),
        ("Số đơn", "orders", fmt_int),
        ("Re Total", "re", fmt_vnd),
        ("Transfer (MKT)", "transfer", fmt_vnd),
        ("Admob", "admob", fmt_vnd),
        ("ARPPU", "arppu", fmt_int),
        ("CR_NU", "cr_nu", fmt_pct),
        ("ME Tổng", "me_total", fmt_vnd),
        ("Me/Re NoAdmob", "me_re_noadmob", fmt_pct),
        ("CPI Ads", "cpi_ads", fmt_int),
    ]
    for name, key, fmtf in metrics:
        cv = curr.get(key, 0)
        pv = pre.get(key, 0) if pre else None
        yv = yoy.get(key, 0) if yoy else None
        cv_s = fmtf(cv)
        pv_s = f"{fmtf(pv)} ({fmt_diff(cv, pv)})" if pv is not None else "-"
        yv_s = f"{fmtf(yv)} ({fmt_diff(cv, yv)})" if yv is not None else "-"
        lines.append(f"| {name} | {cv_s} | {pv_s} | {yv_s} |")
    lines.append("")

# ============ Section 3: Phase breakdown ============
lines.append("")
lines.append("## 3. Phase breakdown per market (campaign internal)")
lines.append("")
for m in MARKETS:
    p1 = market_total(m, 2026, *PHASES["phase1_help"])
    p2 = market_total(m, 2026, *PHASES["phase2_better"])
    p3 = market_total(m, 2026, *PHASES["phase3_sustain"])
    if not (p1 and p2 and p3):
        continue
    lines.append(f"### {m}")
    lines.append("")
    lines.append("| Metric | Phase 1 (05-11/01, 7d) | Phase 2 (12-16/01, 5d) | Phase 3 (17-20/01, 4d) |")
    lines.append("|---|---|---|---|")
    for name, key, fmtf in [
        ("User Total", "user_total", fmt_int),
        ("New User", "new_user", fmt_int),
        ("RU (re-install)", "returning_user", fmt_int),
        ("Số đơn", "orders", fmt_int),
        ("Transfer (MKT)", "transfer", fmt_vnd),
        ("ARPPU", "arppu", fmt_int),
        ("CR_NU", "cr_nu", fmt_pct),
        ("ME Ads Install", "me_ads_install", fmt_vnd),
        ("CPI Ads", "cpi_ads", fmt_int),
    ]:
        # daily-rate normalize (since phase lengths differ): show total + per-day
        def cell(p, days):
            if not p:
                return "-"
            v = p.get(key, 0)
            if key in ("arppu", "cr_nu", "cpi_ads"):  # ratio metrics, no per-day
                return fmtf(v)
            per_day = v / days if days else 0
            return f"{fmtf(v)} ({fmtf(per_day)}/d)"
        lines.append(f"| {name} | {cell(p1, 7)} | {cell(p2, 5)} | {cell(p3, 4)} |")
    lines.append("")

# ============ Section 4: VN cross-platform breakdown ============
lines.append("")
lines.append("## 4. VN cross-platform breakdown (campaign window 05-20/01/2026)")
lines.append("")
lines.append("> VN có 56% revenue từ Bank Transfer + 17% Web. Cross-platform breakdown để hiểu kênh nào driver chính.")
lines.append("")
lines.append("| Platform | User Total | Số đơn | Re Total | IAP | Mobile (bank) | Web | Admob | ARPPU | CR_NU |")
lines.append("|---|---|---|---|---|---|---|---|---|---|")
for plat in PLATFORMS:
    a = market_platform("VN", plat, 2026, *PHASES["campaign_total"])
    if not a:
        lines.append(f"| {plat} | - | - | - | - | - | - | - | - | - |")
        continue
    lines.append(f"| {plat} | {fmt_int(a['user_total'])} | {fmt_int(a['orders'])} | {fmt_vnd(a['re'])} | {fmt_vnd(a['iap'])} | {fmt_vnd(a['mobile'])} | {fmt_vnd(a['web'])} | {fmt_vnd(a['admob'])} | {fmt_int(a['arppu'])} | {fmt_pct(a['cr_nu'])} |")

# ============ Section 5: Daily breakdown for VN + JP (key markets) ============
lines.append("")
lines.append("## 5. Daily breakdown — VN (all platforms summed)")
lines.append("")
lines.append("| Date | Phase | User Total | NU | RU | Số đơn | Transfer (MKT) | ARPPU |")
lines.append("|---|---|---|---|---|---|---|---|")
def phase_label(d):
    if PHASES["phase1_help"][0] <= d <= PHASES["phase1_help"][1]:
        return "P1"
    if PHASES["phase2_better"][0] <= d <= PHASES["phase2_better"][1]:
        return "P2"
    if PHASES["phase3_sustain"][0] <= d <= PHASES["phase3_sustain"][1]:
        return "P3"
    return "-"

for offset in range(16):
    d = date(2026, 1, 5) + timedelta(days=offset)
    rows = []
    for p in PLATFORMS:
        rows.extend([r for r in data["VN"][p][2026] if r["date"] == d])
    a = aggregate(rows)
    if not a:
        continue
    lines.append(f"| {d} | {phase_label(d)} | {fmt_int(a['user_total'])} | {fmt_int(a['new_user'])} | {fmt_int(a['returning_user'])} | {fmt_int(a['orders'])} | {fmt_vnd(a['transfer'])} | {fmt_int(a['arppu'])} |")

lines.append("")
lines.append("## 6. Daily breakdown — JP (all platforms summed)")
lines.append("")
lines.append("| Date | Phase | User Total | NU | RU | Số đơn | Transfer (MKT) | ARPPU |")
lines.append("|---|---|---|---|---|---|---|---|")
for offset in range(16):
    d = date(2026, 1, 5) + timedelta(days=offset)
    rows = []
    for p in PLATFORMS:
        rows.extend([r for r in data["JP"][p][2026] if r["date"] == d])
    a = aggregate(rows)
    if not a:
        continue
    lines.append(f"| {d} | {phase_label(d)} | {fmt_int(a['user_total'])} | {fmt_int(a['new_user'])} | {fmt_int(a['returning_user'])} | {fmt_int(a['orders'])} | {fmt_vnd(a['transfer'])} | {fmt_int(a['arppu'])} |")

# Daily for ID + TW
for mk in ["ID", "TW"]:
    lines.append("")
    lines.append(f"## Daily breakdown — {mk} (all platforms summed)")
    lines.append("")
    lines.append("| Date | Phase | User Total | NU | RU | Số đơn | Transfer (MKT) | ARPPU |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for offset in range(16):
        d = date(2026, 1, 5) + timedelta(days=offset)
        rows = []
        for p in PLATFORMS:
            rows.extend([r for r in data[mk][p][2026] if r["date"] == d])
        a = aggregate(rows)
        if not a:
            continue
        lines.append(f"| {d} | {phase_label(d)} | {fmt_int(a['user_total'])} | {fmt_int(a['new_user'])} | {fmt_int(a['returning_user'])} | {fmt_int(a['orders'])} | {fmt_vnd(a['transfer'])} | {fmt_int(a['arppu'])} |")

# ============ Section 7: Sale impact verification ============
lines.append("")
lines.append("## 7. Sale day impact (per masterplan: sale 06-07/01 phase 1, sale 13-14/01 phase 2)")
lines.append("")
lines.append("> Verify ARPPU + orders pattern around sale days vs non-sale days.")
lines.append("")
lines.append("| Date | VN orders | VN Transfer | JP orders | JP Transfer | ID orders | TW orders |")
lines.append("|---|---|---|---|---|---|---|")
for offset in range(16):
    d = date(2026, 1, 5) + timedelta(days=offset)
    is_sale = d in [date(2026, 1, 6), date(2026, 1, 7), date(2026, 1, 13), date(2026, 1, 14)]
    sale_mark = " 🔥SALE" if is_sale else ""
    cells = []
    for mk in MARKETS:
        rows = []
        for p in PLATFORMS:
            rows.extend([r for r in data[mk][p][2026] if r["date"] == d])
        a = aggregate(rows)
        if a:
            cells.append((fmt_int(a['orders']), fmt_vnd(a['transfer'])))
        else:
            cells.append(("-", "-"))
    lines.append(f"| {d}{sale_mark} | {cells[0][0]} | {cells[0][1]} | {cells[1][0]} | {cells[1][1]} | {cells[2][0]} | {cells[3][0]} |")

# ============ Section 8: Anomalies + observations ============
lines.append("")
lines.append("## 8. Auto-derived observations")
lines.append("")
# Find spike days per market
for mk in MARKETS:
    rows_jan = []
    for p in PLATFORMS:
        rows_jan.extend(filter_window(data[mk][p][2026], date(2026, 1, 1), date(2026, 1, 31)))
    if not rows_jan:
        continue
    by_date = defaultdict(lambda: {"orders": 0, "transfer": 0, "user_total": 0})
    for r in rows_jan:
        by_date[r["date"]]["orders"] += r["orders"]
        by_date[r["date"]]["transfer"] += r["iap"] + r["mobile"]
        by_date[r["date"]]["user_total"] += r["user_total"]
    sorted_dates = sorted(by_date.keys())
    orders_list = [by_date[d]["orders"] for d in sorted_dates]
    transfer_list = [by_date[d]["transfer"] for d in sorted_dates]
    if orders_list:
        median_orders = sorted(orders_list)[len(orders_list)//2]
        max_orders_day = max(by_date.items(), key=lambda x: x[1]["orders"])
        max_transfer_day = max(by_date.items(), key=lambda x: x[1]["transfer"])
        lines.append(f"- **{mk}**: peak orders day = {max_orders_day[0]} ({max_orders_day[1]['orders']:.0f} đơn); peak transfer day = {max_transfer_day[0]} ({fmt_vnd(max_transfer_day[1]['transfer'])}); median daily orders Jan = {median_orders:.0f}")

OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"Written {OUT} ({OUT.stat().st_size:,} bytes)")
