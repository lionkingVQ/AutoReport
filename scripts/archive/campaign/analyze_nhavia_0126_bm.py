"""Pull BM data for Nhả vía 0126 campaign (21-31/01/2026) + compare with JLPT Flex T8/2025 (same context)."""
import csv
import sys
from pathlib import Path
from collections import defaultdict
from datetime import datetime, date, timedelta

sys.stdout.reconfigure(encoding="utf-8")

BM_2025 = Path("d:/eUp/Mazii/mazii-strategy/Raw Data/Business Metrics/2025")
BM_2026 = Path("d:/eUp/Mazii/mazii-strategy/Raw Data/Business Metrics/2026")
OUT = Path("C:/Users/Admin/.claude/projects/d--eUp-Mazii/extract/bm_nhavia_0126_analysis.md")

MARKETS = ["VN", "JP", "ID", "TW"]
PLATFORMS = ["iOS", "Adr", "Web"]

# Window definitions
PHASES = {
    "phase1_teasing": (date(2026, 1, 21), date(2026, 1, 24)),
    "phase2_booming": (date(2026, 1, 25), date(2026, 1, 26)),
    "phase3_sustain": (date(2026, 1, 27), date(2026, 1, 31)),
    "campaign_total": (date(2026, 1, 21), date(2026, 1, 31)),
    # Pre-camp: trước Better Me Campaign (đã chạy 5-20/01) — chọn 22-31/12/2025 = baseline sạch
    "pre_campaign_clean": (date(2025, 12, 22), date(2026, 1, 1)),
    # JLPT Flex T8/2025 — same context comparison
    "jlpt_flex_t8": (date(2025, 8, 20), date(2025, 8, 30)),
    "jlpt_flex_pre": (date(2025, 8, 8), date(2025, 8, 18)),
}


def parse_date(s):
    s = (s or "").strip()
    if not s: return None
    s = s.split()[0]
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y"):
        try: return datetime.strptime(s, fmt).date()
        except ValueError: continue
    return None


def to_float(s):
    if s is None or s == "": return 0.0
    try: return float(str(s).replace(",", ""))
    except ValueError: return 0.0


def load_market_platform(market: str, platform: str, year: int):
    if year == 2025:
        path = BM_2025 / f"MA_busMetrics_{market}_{platform}_2025.csv"
    else:
        path = BM_2026 / f"MA_busMetrics_{market}_{platform}_Q1_2026.csv"
    if not path.exists(): return []
    rows = []
    with path.open(encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for r in reader:
            d = parse_date(r.get("Date"))
            if d is None: continue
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


def filter_window(rows, start, end):
    return [r for r in rows if start <= r["date"] <= end]


def aggregate(rows):
    if not rows: return None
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
    agg["transfer"] = agg["iap"] + agg["mobile"]
    agg["re_no_admob"] = agg["re"] - agg["admob"]
    agg["arppu"] = (agg["re"] - agg["admob"]) / agg["orders"] if agg["orders"] > 0 else 0
    agg["cr_nu"] = agg["orders"] / agg["new_user"] if agg["new_user"] > 0 else 0
    agg["cr_total"] = agg["orders"] / agg["user_total"] if agg["user_total"] > 0 else 0
    agg["me_re_noadmob"] = agg["me_total"] / (agg["re"] - agg["admob"]) if (agg["re"] - agg["admob"]) > 0 else 0
    agg["cpi_ads"] = agg["me_ads_install"] / agg["user_ads"] if agg["user_ads"] > 0 else 0
    agg["org_pct"] = agg["user_org"] / agg["user_total"] if agg["user_total"] > 0 else 0
    return agg


# Load
data = {}
for m in MARKETS:
    data[m] = {}
    for p in PLATFORMS:
        data[m][p] = {2025: load_market_platform(m, p, 2025), 2026: load_market_platform(m, p, 2026)}


def market_total_year(market, year, start, end):
    rows = []
    for p in PLATFORMS:
        rows.extend(filter_window(data[market][p][year], start, end))
    return aggregate(rows) if rows else None


def market_platform(market, platform, year, start, end):
    rows = filter_window(data[market][platform][year], start, end)
    return aggregate(rows) if rows else None


def fmt_int(n):
    if n is None or n == 0: return "-"
    return f"{n:,.0f}"


def fmt_pct(n):
    if n is None: return "-"
    return f"{n*100:.2f}%"


def fmt_vnd(n):
    if n is None or n == 0: return "-"
    if n >= 1e9: return f"{n/1e9:.2f}B"
    if n >= 1e6: return f"{n/1e6:.1f}M"
    return f"{n/1e3:.0f}K"


def fmt_diff(curr, prev):
    if prev is None or prev == 0: return "n/a"
    diff = (curr - prev) / prev
    sign = "+" if diff >= 0 else ""
    return f"{sign}{diff*100:.1f}%"


lines = []
lines.append("# Campaign Nhả Vía Đỗ Đạt 0126 — Business Metrics Analysis")
lines.append("")
lines.append("## Method & Definitions")
lines.append("")
lines.append("- **Data source:** `Raw Data/Business Metrics/{2025,2026}/MA_busMetrics_{Market}_{Platform}_*.csv`")
lines.append("- **Window definitions:**")
lines.append("  - **Phase 1 Teasing:** 21-24/01/2026 (4 ngày)")
lines.append("  - **Phase 2 Booming:** 25-26/01/2026 (2 ngày — sale + công bố điểm)")
lines.append("  - **Phase 3 Sustain:** 27-31/01/2026 (5 ngày)")
lines.append("  - **Campaign total:** 21-31/01/2026 (11 ngày)")
lines.append("  - **Pre-campaign baseline:** 22/12/2025-01/01/2026 (11 ngày — trước Better Me Campaign 05-20/01)")
lines.append("  - **Same-context comparison:** JLPT Flex T8/2025 (20-30/08/2025) — cùng context post-JLPT exam result")
lines.append("- **Re scope (MKT default):** `Transfer = IAP + Mobile` (loại Admob, loại Web)")
lines.append("")
lines.append("> ⚠️ **Lưu ý:** Pre-camp 11-20/01 trùng với Better Me Campaign (05-20/01) → dùng pre-camp 22/12-01/01 (clean baseline trước Better Me)")
lines.append("")

# Section 1: Cross-market campaign window summary
lines.append("## 1. Cross-market summary — Campaign Nhả vía window (21-31/01/2026)")
lines.append("")
lines.append("| Market | User Total | NU | RU (re-install) | User Ads | Org% | Số đơn | Re Total | Transfer (MKT) | Admob | ARPPU | CR_NU | ME Tổng |")
lines.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for m in MARKETS:
    a = market_total_year(m, 2026, *PHASES["campaign_total"])
    if not a:
        lines.append(f"| {m} | — | — | — | — | — | — | — | — | — | — | — | — |")
        continue
    lines.append(f"| {m} | {fmt_int(a['user_total'])} | {fmt_int(a['new_user'])} | {fmt_int(a['returning_user'])} | {fmt_int(a['user_ads'])} | {fmt_pct(a['org_pct'])} | {fmt_int(a['orders'])} | {fmt_vnd(a['re'])} | {fmt_vnd(a['transfer'])} | {fmt_vnd(a['admob'])} | {fmt_int(a['arppu'])} | {fmt_pct(a['cr_nu'])} | {fmt_vnd(a['me_total'])} |")

# Section 2: SAME-CONTEXT comparison vs JLPT Flex T8/2025
lines.append("")
lines.append("## 2. SAME-CONTEXT comparison — Nhả vía 0126 vs JLPT Flex T8/2025")
lines.append("")
lines.append("> Cả 2 campaign cùng context: trigger event = ngày công bố điểm JLPT. JLPT Flex 0825 = post-T7 exam (3 tháng đến T12 thi tiếp). Nhả vía 0126 = post-T12 exam (5 tháng đến T7 thi tiếp).")
lines.append("")
for m in MARKETS:
    curr = market_total_year(m, 2026, *PHASES["campaign_total"])
    flex = market_total_year(m, 2025, *PHASES["jlpt_flex_t8"])
    if not curr: continue
    lines.append(f"### {m}")
    lines.append("")
    lines.append("| Metric | Nhả vía 21-31/01/2026 | JLPT Flex 20-30/08/2025 | Δ% |")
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
        fv = flex.get(key, 0) if flex else None
        cv_s = fmtf(cv)
        fv_s = fmtf(fv) if fv is not None else "-"
        delta = fmt_diff(cv, fv) if fv else "n/a"
        lines.append(f"| {name} | {cv_s} | {fv_s} | {delta} |")
    lines.append("")

# Section 3: Pre-campaign baseline (clean, 22/12-01/01)
lines.append("")
lines.append("## 3. Pre-campaign baseline (22/12/2025 - 01/01/2026 — trước Better Me Campaign)")
lines.append("")
for m in MARKETS:
    curr = market_total_year(m, 2026, *PHASES["campaign_total"])
    pre_2025 = market_total_year(m, 2025, date(2025, 12, 22), date(2025, 12, 31))
    pre_2026 = market_total_year(m, 2026, date(2026, 1, 1), date(2026, 1, 1))
    # Combine pre-camp from 2025 + 2026
    if pre_2025 and pre_2026:
        pre = {k: pre_2025.get(k, 0) + pre_2026.get(k, 0) for k in pre_2025}
        # Recompute derived
        pre["transfer"] = pre["iap"] + pre["mobile"]
        pre["arppu"] = (pre["re"] - pre["admob"]) / pre["orders"] if pre["orders"] > 0 else 0
        pre["cr_nu"] = pre["orders"] / pre["new_user"] if pre["new_user"] > 0 else 0
        pre["org_pct"] = pre["user_org"] / pre["user_total"] if pre["user_total"] > 0 else 0
    elif pre_2025:
        pre = pre_2025
    elif pre_2026:
        pre = pre_2026
    else:
        pre = None
    if not curr: continue
    lines.append(f"### {m}")
    lines.append("")
    lines.append("| Metric | Nhả vía 21-31/01 | Pre-camp 22/12-01/01 | Δ% |")
    lines.append("|---|---|---|---|")
    for name, key, fmtf in [
        ("User Total", "user_total", fmt_int),
        ("New User", "new_user", fmt_int),
        ("Số đơn", "orders", fmt_int),
        ("Re Total", "re", fmt_vnd),
        ("Transfer (MKT)", "transfer", fmt_vnd),
        ("ARPPU", "arppu", fmt_int),
        ("CR_NU", "cr_nu", fmt_pct),
    ]:
        cv = curr.get(key, 0)
        pv = pre.get(key, 0) if pre else None
        cv_s = fmtf(cv)
        pv_s = fmtf(pv) if pv is not None else "-"
        delta = fmt_diff(cv, pv) if pv else "n/a"
        lines.append(f"| {name} | {cv_s} | {pv_s} | {delta} |")
    lines.append("")

# Section 4: Phase breakdown
lines.append("")
lines.append("## 4. Phase breakdown per market (campaign internal)")
lines.append("")
for m in MARKETS:
    p1 = market_total_year(m, 2026, *PHASES["phase1_teasing"])
    p2 = market_total_year(m, 2026, *PHASES["phase2_booming"])
    p3 = market_total_year(m, 2026, *PHASES["phase3_sustain"])
    if not (p1 and p2 and p3): continue
    lines.append(f"### {m}")
    lines.append("")
    lines.append("| Metric | Phase 1 (21-24/01, 4d) | Phase 2 (25-26/01, 2d) | Phase 3 (27-31/01, 5d) |")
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
    ]:
        def cell(p, days):
            if not p: return "-"
            v = p.get(key, 0)
            if key in ("arppu", "cr_nu", "cpi_ads"):
                return fmtf(v)
            per_day = v / days if days else 0
            return f"{fmtf(v)} ({fmtf(per_day)}/d)"
        lines.append(f"| {name} | {cell(p1, 4)} | {cell(p2, 2)} | {cell(p3, 5)} |")
    lines.append("")

# Section 5: Daily breakdown 4 markets
for mk in MARKETS:
    lines.append("")
    lines.append(f"## Daily breakdown — {mk}")
    lines.append("")
    lines.append("| Date | Phase | User Total | NU | RU | Số đơn | Transfer (MKT) | ARPPU |")
    lines.append("|---|---|---|---|---|---|---|---|")
    def phase_label(d):
        if PHASES["phase1_teasing"][0] <= d <= PHASES["phase1_teasing"][1]: return "P1"
        if PHASES["phase2_booming"][0] <= d <= PHASES["phase2_booming"][1]: return "P2"
        if PHASES["phase3_sustain"][0] <= d <= PHASES["phase3_sustain"][1]: return "P3"
        return "-"
    for offset in range(11):
        d = date(2026, 1, 21) + timedelta(days=offset)
        rows = []
        for p in PLATFORMS:
            rows.extend([r for r in data[mk][p][2026] if r["date"] == d])
        a = aggregate(rows)
        if not a: continue
        is_sale = d in [date(2026, 1, 21), date(2026, 1, 22), date(2026, 1, 26), date(2026, 1, 27)]
        sale = " 🔥SALE" if is_sale else ""
        lines.append(f"| {d}{sale} | {phase_label(d)} | {fmt_int(a['user_total'])} | {fmt_int(a['new_user'])} | {fmt_int(a['returning_user'])} | {fmt_int(a['orders'])} | {fmt_vnd(a['transfer'])} | {fmt_int(a['arppu'])} |")

# Section 6: Sale day spotlight
lines.append("")
lines.append("## Sale day spotlight (21-22/1 sale 1 + Honya, 26-27/1 sale biết điểm)")
lines.append("")
lines.append("| Date | VN orders | VN Transfer | JP orders | JP Transfer | ID orders | TW orders | Notes |")
lines.append("|---|---|---|---|---|---|---|---|")
sale_dates = [
    (date(2026, 1, 21), "Sale day 1 + Honya collab"),
    (date(2026, 1, 22), "Sale day 2 + Honya collab"),
    (date(2026, 1, 25), "JP biết điểm 22h"),
    (date(2026, 1, 26), "VN biết điểm 8h + Sale biết điểm"),
    (date(2026, 1, 27), "Sale biết điểm day 2"),
    (date(2026, 1, 28), "Post-sale momentum check"),
    (date(2026, 1, 30), "Post-sale momentum check"),
]
for d, note in sale_dates:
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
    lines.append(f"| {d} | {cells[0][0]} | {cells[0][1]} | {cells[1][0]} | {cells[1][1]} | {cells[2][0]} | {cells[3][0]} | {note} |")

# Section 7: Auto observations
lines.append("")
lines.append("## Auto-derived observations")
lines.append("")
for mk in MARKETS:
    rows_jan = []
    for p in PLATFORMS:
        rows_jan.extend(filter_window(data[mk][p][2026], date(2026, 1, 1), date(2026, 1, 31)))
    if not rows_jan: continue
    by_date = defaultdict(lambda: {"orders": 0, "transfer": 0, "user_total": 0})
    for r in rows_jan:
        by_date[r["date"]]["orders"] += r["orders"]
        by_date[r["date"]]["transfer"] += r["iap"] + r["mobile"]
        by_date[r["date"]]["user_total"] += r["user_total"]
    sorted_dates = sorted(by_date.keys())
    orders_list = [by_date[d]["orders"] for d in sorted_dates]
    if orders_list:
        median_orders = sorted(orders_list)[len(orders_list)//2]
        max_orders_day = max(by_date.items(), key=lambda x: x[1]["orders"])
        max_transfer_day = max(by_date.items(), key=lambda x: x[1]["transfer"])
        lines.append(f"- **{mk}**: peak orders day = {max_orders_day[0]} ({max_orders_day[1]['orders']:.0f} đơn); peak transfer day = {max_transfer_day[0]} ({fmt_vnd(max_transfer_day[1]['transfer'])}); median daily orders T1 = {median_orders:.0f}")

OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"Written {OUT} ({OUT.stat().st_size:,} bytes)")
