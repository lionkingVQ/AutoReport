"""Family T: tenure and hazard at the period boundary (BP). Primary: T1, T2, T3."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rt_common import *  # noqa
import warnings
warnings.filterwarnings("ignore")

L = Ledger("T")
bp = pd.read_csv(TAB / "bp.csv", parse_dates=["pd", "exp", "opd", "off_strict"])
bp["cluster"] = bp.cluster.astype(str)
res = {}

mon = bp[bp.plan == "monthly"].copy()
wk = bp[bp.plan == "weekly"].copy()

# ---------------------------------------------------------------- descriptive hazard tables
def hazard_table(d, key, label):
    g = d.groupby(key).y.agg(["size", "sum"]).reset_index()
    g.columns = [label, "n_at_risk", "n_lapsed"]
    g["hazard"] = g.n_lapsed / g.n_at_risk
    ci = g.apply(lambda r: wilson(int(r.n_lapsed), int(r.n_at_risk)), axis=1)
    g["ci_lo"] = [c[0] for c in ci]
    g["ci_hi"] = [c[1] for c in ci]
    return g

bins = [-0.01, 0.05, 1.5, 2.5, 3.5, 5.5, 8.5, 14]
labels = ["0 (first period)", "1-2 (2nd period)", "2-3 (3rd)", "3-4 (4th)", "4-6 (5-6th)", "6-9 (7-9th)", "9+ (10th+)"]
for name, d in [("monthly", mon), ("weekly", wk)]:
    dd = d[d.resub_chain == 0].copy()
    dd["ten_bucket"] = pd.cut(dd.months_since_opd, bins=[-0.01, 0.05, 1.5, 2.5, 3.5, 5.5, 8.5, 20], labels=labels)
    t = hazard_table(dd, "ten_bucket", "tenure_months_since_opd")
    t.insert(0, "plan", name)
    t.to_csv(TAB / f"hazard_{name}_by_tenure_months.csv", index=False)
    print(name, "\n", t.to_string(index=False))
# monthly by life_idx
t = hazard_table(mon[mon.resub_chain == 0].assign(life=lambda x: x.life_idx.clip(upper=8).astype(int)), "life", "life_idx_capped_8")
t.to_csv(TAB / "hazard_monthly_by_life_idx.csv", index=False)
print(t.to_string(index=False))
# by plan x period type
t = hazard_table(bp, ["plan", "period_type"], "plan_period_type") if False else bp.groupby(["plan", "period_type"]).y.agg(["size", "sum"]).reset_index()
t["hazard"] = t["sum"] / t["size"]
ci = t.apply(lambda r: wilson(int(r["sum"]), int(r["size"])), axis=1)
t["ci_lo"] = [c[0] for c in ci]
t["ci_hi"] = [c[1] for c in ci]
t.to_csv(TAB / "lapse_by_plan_period_type.csv", index=False)
print(t.to_string(index=False))

# ---------------------------------------------------------------- T1 (primary): monthly first vs later boundary
m1 = mon[mon.period_type.isin(["first", "later"])].copy()
m1["first"] = (m1.period_type == "first").astype(int)
a = m1[m1["first"] == 1]
b = m1[m1["first"] == 0]
k1, n1, k0, n0 = int(a.y.sum()), len(a), int(b.y.sum()), len(b)
rd, rd_lo, rd_hi = risk_diff_newcombe(k1, n1, k0, n0)
rr, rr_lo, rr_hi = risk_ratio_ci(k1, n1, k0, n0)
lo = logit_cluster(m1, "y", ["first"], cluster="cluster")
r = lo[lo.term == "first"].iloc[0]
res["T1"] = dict(first_k=k1, first_n=n1, later_k=k0, later_n=n0, first_rate=k1 / n1, later_rate=k0 / n0, rd=rd, rd_lo=rd_lo, rd_hi=rd_hi, rr=rr, rr_lo=rr_lo, rr_hi=rr_hi,
                 OR=float(r.OR), OR_lo=float(r.lo), OR_hi=float(r.hi), p=float(r.p), fisher_p=fisher_p(k1, n1, k0, n0))
L.add("T1", "T", "monthly BP first vs later period", "lapse share first boundary vs later boundaries (risk difference)", "boundary", k1, k0, k1 / n1, k0 / n0, rd, rd_lo, rd_hi, float(r.p),
      "first higher" if rd > 0 else "first lower", 1, f"RR {rr:.2f} [{rr_lo:.2f},{rr_hi:.2f}]; OR {r.OR:.2f} [{r.lo:.2f},{r.hi:.2f}]; cluster-robust logit p; Newcombe CI; n_first={n1} n_later={n0}")
print("T1", res["T1"])

# ---------------------------------------------------------------- T2 (primary): monthly later periods, hazard vs tenure
m2 = mon[(mon.period_type == "later") & (mon.resub_chain == 0)].copy()
m2["log2_months"] = np.log2(m2.months_since_opd.clip(lower=0.5))
lo = logit_cluster(m2, "y", ["log2_months", "is_us_store"], cluster="cluster")
r = lo[lo.term == "log2_months"].iloc[0]
res["T2"] = dict(n=int(len(m2)), events=int(m2.y.sum()), OR=float(r.OR), lo=float(r.lo), hi=float(r.hi), p=float(r.p))
# group values: lapse share in the earlier half (< median tenure) vs later half
medt = m2.months_since_opd.median()
e_ = m2[m2.months_since_opd < medt]
l_ = m2[m2.months_since_opd >= medt]
L.add("T2", "T", "monthly later periods, no resub chain", "log2(months since opd), adjusted for US storefront", "boundary", int(m2.y.sum()), int((1 - m2.y).sum()), float(e_.y.mean()),
      float(l_.y.mean()), float(r.OR), float(r.lo), float(r.hi), float(r.p), "hazard falls with tenure" if r.OR < 1 else "hazard rises with tenure", 1,
      f"OR per doubling of tenure; case_value = lapse share tenure<{medt:.1f} m (n={len(e_)}), control_value = share tenure>={medt:.1f} m (n={len(l_)})")
print("T2", res["T2"], "median tenure", medt)

# T2 sensitivity: include resub_chain
m2b = mon[mon.period_type == "later"].copy()
m2b["log2_months"] = np.log2(m2b.months_since_opd.clip(lower=0.5))
lo = logit_cluster(m2b, "y", ["log2_months", "is_us_store"], cluster="cluster")
r = lo[lo.term == "log2_months"].iloc[0]
L.add("T2s1", "T", "monthly later periods incl. resub chain", "log2(months since opd), adj US", "boundary", int(m2b.y.sum()), int((1 - m2b.y).sum()), np.nan, np.nan, float(r.OR), float(r.lo), float(r.hi), float(r.p), "", 0, "sensitivity of T2")
# T2 alt: life_idx==2 vs >=3
m2c = m2.copy()
m2c["second"] = (m2c.life_idx == 2).astype(int)
k1, n1 = int(m2c[m2c.second == 1].y.sum()), int((m2c.second == 1).sum())
k0, n0 = int(m2c[m2c.second == 0].y.sum()), int((m2c.second == 0).sum())
rd, rd_lo, rd_hi = risk_diff_newcombe(k1, n1, k0, n0)
lo = logit_cluster(m2c, "y", ["second"], cluster="cluster")
r = lo[lo.term == "second"].iloc[0]
L.add("T3b", "T", "monthly later periods", "2nd boundary (life_idx 2) vs boundaries 3+ (risk difference)", "boundary", k1, k0, k1 / max(n1, 1), k0 / max(n0, 1), rd, rd_lo, rd_hi, float(r.p), "", 0,
      f"n2nd={n1}, n3plus={n0}; exploratory")
res["T_second_vs_rest"] = dict(k1=k1, n1=n1, k0=k0, n0=n0, rd=rd, lo=rd_lo, hi=rd_hi, p=float(r.p))

# ---------------------------------------------------------------- T3 (primary): long-tenure weekly vs monthly, per-30-day risk, cluster bootstrap
LT = 60.0
wl = wk[(wk.period_type == "later") & (wk.resub_chain == 0) & (wk.days_since_opd >= LT)].copy()
ml = mon[(mon.period_type == "later") & (mon.resub_chain == 0) & (mon.days_since_opd >= LT)].copy()

def per30_weekly(h):
    return 1 - (1 - h) ** (30.4375 / 7.0)

def cluster_arrays(d):
    g = d.groupby("cluster").y.agg(["size", "sum"])
    return g["size"].values.astype(float), g["sum"].values.astype(float)


def boot_rate(arr, rng):
    n, k = arr
    idx = rng.integers(0, len(n), size=len(n))
    return k[idx].sum() / n[idx].sum()


rng = np.random.default_rng(SEED)
hw, hm = wl.y.mean(), ml.y.mean()
aw, am = cluster_arrays(wl), cluster_arrays(ml)
diffs = np.array([per30_weekly(boot_rate(aw, rng)) - boot_rate(am, rng) for _ in range(3000)])
d_obs = per30_weekly(hw) - hm
ci_lo_, ci_hi_ = np.percentile(diffs, [2.5, 97.5])
p_boot = 2 * min((diffs <= 0).mean(), (diffs >= 0).mean())
p_boot = max(p_boot, 1 / 3001)
wlo, whi = wilson(int(wl.y.sum()), len(wl))
res["T3"] = dict(weekly_n=len(wl), weekly_k=int(wl.y.sum()), weekly_h=hw, weekly_h_ci=(wlo, whi), weekly_30d=per30_weekly(hw), weekly_30d_ci=(per30_weekly(wlo), per30_weekly(whi)),
                 monthly_n=len(ml), monthly_k=int(ml.y.sum()), monthly_h=hm, monthly_h_ci=wilson(int(ml.y.sum()), len(ml)), diff=d_obs, diff_lo=ci_lo_, diff_hi=ci_hi_, p=p_boot)
L.add("T3", "T", "long-tenure (>=60 d since opd) later periods: weekly vs monthly", "lapse risk per 30 days (weekly converted from per-boundary hazard)", "boundary", int(wl.y.sum()), int(ml.y.sum()),
      per30_weekly(hw), hm, d_obs, ci_lo_, ci_hi_, p_boot, "weekly lower" if d_obs < 0 else "weekly higher", 1,
      f"weekly {int(wl.y.sum())}/{len(wl)} periods (h={hw:.3f}, 30d-equivalent {per30_weekly(hw):.3f}); monthly {int(ml.y.sum())}/{len(ml)} (h={hm:.3f}); cluster bootstrap 3000 by user; effect = weekly30d - monthly")
print("T3", res["T3"])

# T3 sensitivity thresholds
for LT2 in (30.0, 120.0):
    wl2 = wk[(wk.period_type == "later") & (wk.resub_chain == 0) & (wk.days_since_opd >= LT2)]
    ml2 = mon[(mon.period_type == "later") & (mon.resub_chain == 0) & (mon.days_since_opd >= LT2)]
    rng = np.random.default_rng(SEED + int(LT2))
    a2w, a2m = cluster_arrays(wl2), cluster_arrays(ml2)
    dd = np.array([per30_weekly(boot_rate(a2w, rng)) - boot_rate(a2m, rng) for _ in range(2000)])
    dobs = per30_weekly(wl2.y.mean()) - ml2.y.mean()
    lo_, hi_ = np.percentile(dd, [2.5, 97.5])
    pb = max(2 * min((dd <= 0).mean(), (dd >= 0).mean()), 1 / 2001)
    L.add(f"T3s_{int(LT2)}", "T", f"later periods, tenure >= {int(LT2)} d: weekly vs monthly", "lapse risk per 30 days", "boundary", int(wl2.y.sum()), int(ml2.y.sum()), per30_weekly(wl2.y.mean()),
          ml2.y.mean(), dobs, lo_, hi_, pb, "", 0, f"sensitivity of T3: weekly {int(wl2.y.sum())}/{len(wl2)}, monthly {int(ml2.y.sum())}/{len(ml2)}")

# ---------------------------------------------------------------- T4 exploratory: weekly tenure trend (descriptive power only)
w4 = wk[(wk.period_type == "later") & (wk.resub_chain == 0)].copy()
w4["log2_months"] = np.log2(w4.months_since_opd.clip(lower=0.5))
lo = logit_cluster(w4, "y", ["log2_months"], cluster="cluster")
r = lo[lo.term == "log2_months"].iloc[0]
L.add("T4", "T", "weekly later periods", "log2(months since opd)", "boundary", int(w4.y.sum()), int((1 - w4.y).sum()), np.nan, np.nan, float(r.OR), float(r.lo), float(r.hi), float(r.p), "", 0,
      f"exploratory; only {int(w4.y.sum())} weekly lapses")
res["T4"] = dict(n=len(w4), events=int(w4.y.sum()), OR=float(r.OR), lo=float(r.lo), hi=float(r.hi), p=float(r.p))

# ---------------------------------------------------------------- T5 exploratory: first-boundary lapse by plan-price class (yearly cannot renew yet)
yr = bp[bp.plan == "yearly"]
res["yearly_bp"] = dict(n=len(yr), lapsed=int(yr.y.sum()), renewed=int((1 - yr.y).sum()), products=yr.product_id.value_counts().to_dict())

# ---------------------------------------------------------------- T6: monthly first-boundary lapse vs weekly later hazard per boundary (context)
fk.save_json(res, TAB / "T_results.json")
L.save()
print("done T")
