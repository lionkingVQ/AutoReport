"""Analyse Google Trends US 5y weekly data -> ../trends_us_coloring.csv (weekly, monthly, seasonal index, YoY, peaks, related queries) + printed summary."""
import csv, sys, pathlib, collections, statistics, datetime as dt
sys.stdout.reconfigure(encoding="utf-8")
VOICE = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice")
SRC = VOICE / "raw" / "google_trends_all"
inter = list(csv.DictReader((SRC / "gt_interest_over_time.csv").open(encoding="utf-8-sig", newline="")))
rel = list(csv.DictReader((SRC / "gt_related_queries.csv").open(encoding="utf-8-sig", newline="")))
pulled = inter[0]["pulled_at"]
src_note = "Google Trends keyless (US, 5y weekly) via scripts/google_trends_pull.py functions"
CAV = "Chỉ số tương đối 0-100; 3 lượt gọi quy thang bằng từ khoá mốc coloring app; từ khoá lượng thấp nhiễu; tuần cuối chưa đóng"

# series[(group, kw)] = {date: value}
series = collections.defaultdict(dict); partial = {}
for r in inter:
    d = dt.date.fromisoformat(r["period_start"]); v = float(r["value"])
    series[(r["call_group"], r["keyword"])][d] = v
    if r["is_partial"] == "1": partial[d] = 1
dates_all = sorted({d for s in series.values() for d in s})
last_full = max(d for d in dates_all if d not in partial)

# scale alignment: anchor = 'coloring app' present in all groups
def mean(xs): xs = list(xs); return sum(xs) / len(xs) if xs else 0.0
ref = series[("head", "coloring app")]
factor = {}
for g in ("head", "b1", "b2"):
    a = series[(g, "coloring app")]
    common = [d for d in ref if d in a and d not in partial]
    factor[g] = mean(ref[d] for d in common) / mean(a[d] for d in common) if mean(a[d] for d in common) else 1.0
print("scale factors vs head (anchor 'coloring app'):", {k: round(v, 3) for k, v in factor.items()})
kw_group = {}  # canonical: head group for head kws; else b1/b2
for (g, kw) in series:
    if kw == "coloring app" and g != "head": continue
    kw_group[kw] = g
rows = []
def add(**k):
    base = dict(record_type="", keyword="", call_group="", period="", value="", value_scaled_to_head="", unit="", detail="", source=src_note, tier="T2", confidence="", caveat=CAV, pulled_at=pulled)
    base.update(k); rows.append(base)

def reliability(kw, g):
    mx = max(series[(g, kw)].values()); mn_mean = mean(series[(g, kw)].values())
    if mn_mean < 3: return "Thấp"
    if mn_mean < 8: return "Trung bình"
    return "Cao"

canon = {}
for kw, g in kw_group.items():
    s = {d: v for d, v in series[(g, kw)].items()}
    canon[kw] = (g, s)
# weekly rows
for kw, (g, s) in canon.items():
    rel_c = reliability(kw, g)
    for d in sorted(s):
        add(record_type="weekly_value", keyword=kw, call_group=g, period=d.isoformat(), value=s[d], value_scaled_to_head=round(s[d] * factor[g], 2),
            unit="index_0_100_own_call", detail="partial_week" if d in partial else "", confidence=rel_c)

def monthly(s):
    m = collections.defaultdict(list)
    for d, v in s.items():
        if d in partial: continue
        m[(d.year, d.month)].append(v)
    return {k: mean(v) for k, v in m.items()}
summ = []
print(f"\n{'keyword':26} {'grp':5} {'mean5y':>7} {'rel':>8} {'peak_month(idx)':>16} {'low_month(idx)':>15} {'NovJan/rest':>11} {'YoY12m':>8} {'last90d_vs_PY':>13}")
for kw, (g, s) in canon.items():
    mm = monthly(s)
    f = factor[g]
    for (y, m), v in sorted(mm.items()):
        add(record_type="monthly_mean", keyword=kw, call_group=g, period=f"{y}-{m:02d}", value=round(v, 2), value_scaled_to_head=round(v * f, 2), unit="mean of weekly index", confidence=reliability(kw, g))
    # seasonal index per calendar month: full years 2022-2025
    idx = {m: [] for m in range(1, 13)}
    for y in (2022, 2023, 2024, 2025):
        yv = [mm[(y, m)] for m in range(1, 13) if (y, m) in mm]
        if len(yv) < 12: continue
        ym = mean(yv)
        if ym <= 0: continue
        for m in range(1, 13): idx[m].append(mm[(y, m)] / ym)
    sidx = {m: mean(v) for m, v in idx.items() if v}
    for m in range(1, 13):
        if m in sidx:
            add(record_type="seasonal_index_by_calendar_month", keyword=kw, call_group=g, period=f"M{m:02d}", value=round(sidx[m], 3), unit="month mean / year mean, avg of 2022-2025",
                detail=f"min={round(min(idx[m]), 3)} max={round(max(idx[m]), 3)} n_years={len(idx[m])}", confidence=reliability(kw, g))
    peak = max(sidx, key=sidx.get) if sidx else None; low = min(sidx, key=sidx.get) if sidx else None
    # holiday vs rest (Nov-Jan vs Feb-Oct) per season
    def season_ratio(y0):
        hol = [mm[k] for k in ((y0, 11), (y0, 12), (y0 + 1, 1)) if k in mm]
        rest = [v for k, v in mm.items() if k[0] * 12 + k[1] >= y0 * 12 + 2 and k[0] * 12 + k[1] <= (y0 + 1) * 12 + 10 and k not in ((y0, 11), (y0, 12), (y0 + 1, 1))]
        rest2 = [mm[k] for k in mm if (y0 - 1, 2) <= k <= (y0, 10)]
        base = mean(rest2)
        return mean(hol) / base if hol and base else None
    seas = {}
    for y0 in (2021, 2022, 2023, 2024, 2025):
        r_ = season_ratio(y0)
        if r_ is not None:
            seas[y0] = r_
            add(record_type="holiday_season_ratio", keyword=kw, call_group=g, period=f"Nov{y0}-Jan{y0+1}", value=round(r_, 3), unit="mean(Nov..Jan)/mean(Feb..Oct before)", confidence=reliability(kw, g))
    # YoY last 12 full months vs prior 12
    keys = sorted(mm)
    wk_count = collections.Counter((d.year, d.month) for d in s if d not in partial)
    last_key = max(k for k in keys if wk_count[k] >= 4)   # last month with >=4 full weeks
    def window_mean(end_key, n):
        e = end_key[0] * 12 + end_key[1]
        vals = [mm[k] for k in keys if e - n < k[0] * 12 + k[1] <= e and k in mm]
        return mean(vals) if len(vals) == n else None
    cur = window_mean(last_key, 12); prev = window_mean((last_key[0] - 1, last_key[1]), 12)
    yoy = (cur / prev - 1) * 100 if cur and prev else None
    if yoy is not None:
        add(record_type="yoy_12m", keyword=kw, call_group=g, period=f"{last_key[0]-1}-{last_key[1]:02d}..{last_key[0]}-{last_key[1]:02d} vs prior 12m", value=round(yoy, 1), unit="% change of mean index",
            detail=f"cur={round(cur,2)} prev={round(prev,2)}", confidence=reliability(kw, g))
    # last 90 days vs same weeks a year earlier (weekly points)
    w_last = [d for d in s if d not in partial and dt.date(2026, 7, 18) <= d <= dt.date(2026, 10, 17)]
    w_prev = [d for d in s if d not in partial and dt.date(2025, 7, 20) <= d <= dt.date(2025, 10, 19)]
    c90, p90 = mean(s[d] for d in w_last), mean(s[d] for d in w_prev)
    y90 = (c90 / p90 - 1) * 100 if p90 else None
    if y90 is not None:
        add(record_type="last90d_vs_prior_year_same_weeks", keyword=kw, call_group=g, period="2026-07-18..2026-10-17 vs 2025-07-20..2025-10-19", value=round(y90, 1), unit="% change of mean index",
            detail=f"cur={round(c90,2)} prev={round(p90,2)} n_cur={len(w_last)} n_prev={len(w_prev)}", confidence=reliability(kw, g))
    # first 52 weeks vs last 52 weeks (5y trend)
    ds = sorted(d for d in s if d not in partial)
    first, last = mean(s[d] for d in ds[:52]), mean(s[d] for d in ds[-52:])
    add(record_type="trend_first52w_vs_last52w", keyword=kw, call_group=g, period=f"{ds[0]}..{ds[51]} vs {ds[-52]}..{ds[-1]}", value=round((last / first - 1) * 100, 1) if first else "",
        unit="% change of mean index", detail=f"first={round(first,2)} last={round(last,2)}", confidence=reliability(kw, g))
    # holiday-2025 weekly peak
    hol = {d: v for d, v in s.items() if dt.date(2025, 11, 1) <= d <= dt.date(2026, 1, 31) and d not in partial}
    if hol:
        pk = max(hol, key=hol.get)
        add(record_type="peak_week_holiday_2025_26", keyword=kw, call_group=g, period=pk.isoformat(), value=hol[pk], unit="weekly index", detail=f"mean_in_period={round(mean(hol.values()),2)}", confidence=reliability(kw, g))
    print(f"{kw:26} {g:5} {mean(s.values()):7.1f} {reliability(kw, g):>8} "
          f"{('M%02d(%.2f)' % (peak, sidx[peak])) if peak else '-':>16} {('M%02d(%.2f)' % (low, sidx[low])) if low else '-':>15} "
          f"{(('%.2f' % seas[2025]) if 2025 in seas else '-'):>11} {(('%+.0f%%' % yoy) if yoy is not None else '-'):>8} {(('%+.0f%%' % y90) if y90 is not None else '-'):>13}")
# related queries
for r in rel:
    junk = len(r["related_query"]) > 80
    add(record_type="related_query_" + r["kind"], keyword=r["keyword"], call_group=r["call_group"], period=r["window"], value=r["value"],
        unit="top: relative interest 0-100; rising: % growth or 'Breakout'",
        detail=f"rank={r['rank']} | query={r['related_query'][:90]}{'...' if junk else ''} | formatted={r['formatted_value']}" + (" | QUALITY_FLAG=non-query text, ignore" if junk else ""),
        confidence=("Thấp" if junk else "Trung bình"), pulled_at=r["pulled_at"])
cols = list(rows[0].keys())
with (VOICE / "trends_us_coloring.csv").open("w", encoding="utf-8-sig", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(rows)
print("\nwrote", len(rows), "rows; weeks:", len({d for s in series.values() for d in s}), "last full week:", last_full)
# print seasonal index table for head terms
print("\nSeasonal index (avg 2022-2025; 1.00 = year mean)")
print(f"{'keyword':26} " + " ".join(f"M{m:02d}" for m in range(1, 13)))
for kw in canon:
    vals = {r["period"]: r["value"] for r in rows if r["record_type"] == "seasonal_index_by_calendar_month" and r["keyword"] == kw}
    print(f"{kw:26} " + " ".join(f"{float(vals.get('M%02d' % m, 0)):.2f}" for m in range(1, 13)))
print("\nRelated queries (rank<=8):")
for kw in canon:
    for kind in ("top", "rising"):
        items = [r for r in rel if r["keyword"] == kw and r["kind"] == kind][:8]
        if items: print(f"  {kw} [{kind}]: " + "; ".join(f"{i['related_query']}({i['formatted_value'] or i['value']})" for i in items))
