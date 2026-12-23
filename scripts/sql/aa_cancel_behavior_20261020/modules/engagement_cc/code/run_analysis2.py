"""run_analysis2.py — engagement_cc stage 2 (exploratory extensions decided after stage 1 showed that "last event" recency is contaminated by the session
right before the cancel; all additional tests are logged as exploratory). Appends to tests_ledger.csv.   python -X utf8 -I run_analysis2.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys, math, json, time
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib_cc import *
import featurekit as fk
t0 = time.time()
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 50); pd.set_option("display.max_rows", 400); pd.set_option("display.max_colwidth", 80)
TB = OUT / "tables"
L = Ledger()
old = pd.read_csv(OUT / "tests_ledger.csv")
L.rows = old.assign(q_bh=np.nan).to_dict("records")
F = pd.read_parquet(OUT / "feat_enriched.parquet")
state = json.load(open(TB / "run_state.json"))
names, red_names = state["names"], state["red_names"]

MASKS = {
    "time_before_15sep": F.s_after15sep == 0, "time_from_15sep": F.s_after15sep == 1,
    "plan_monthly": F.s_plan_family == "monthly", "plan_yearly_family": F.s_plan_family == "yearly_family",
    "first_period": F.s_first == 1, "later_period": F.s_first == 0,
    "elapsed_lt24h": F.s_elapsed_lt24 == 1, "elapsed_ge24h": F.s_elapsed_lt24 == 0,
}
F["s_plan"] = F.case_id.map(F[F.role == "case"].set_index("case_id").plan)
F["g_plan_yearly"] = np.where(F.s_plan_family == "yearly_family", 1.0, np.where(F.s_plan_family == "monthly", 0.0, np.nan))

# ============================================================================================ A. proximity of an app event to the cancel (F4, exploratory)
F["rec_lt01h"] = (F.g_hsl < 0.1).astype(float)
F["rec_lt05h"] = (F.g_hsl < 0.5).astype(float)
F["rec_lt1h"] = (F.g_hsl < 1).astype(float)
pops = dict(ALL=None, **{k: v for k, v in MASKS.items()}, plan_yearly_only=F.s_plan == "yearly", plan_yearly_offer_only=F.s_plan == "yearly_offer", plan_monthly_only=F.s_plan == "monthly")
prox = []
for feat, lab in [("rec_lt01h", "GA4 event within 6 min before anchor"), ("rec_lt05h", "GA4 event within 30 min before anchor"), ("rec_lt1h", "GA4 event within 1 h before anchor")]:
    for pn, m in pops.items():
        r = test_bin(L, F, feat, "F4_binary_proximity", "na", pn, mask=m, feat_label=lab, extra="[exploratory: session adjacent to the cancel]")
        if r:
            prox.append(dict(feature=lab, population=pn, n_case=r["n_case"], n_control=r["n_control"], case_share=r["case_share"], ctrl_share=r["ctrl_share"], OR=r["OR"], lo=r["lo"], hi=r["hi"], p=r["p"]))
pd.DataFrame(prox).to_csv(TB / "proximity_last_event.csv", index=False)
print(pd.DataFrame(prox)[pd.DataFrame(prox).feature.str.contains("1 h")].round(3).to_string())

# what was the last event in the hour before the anchor (descriptive, cases vs controls)
con = fk.connect()
con.register("AN", F[["anchor_id", "role", "uid", "anchor_time", "s_elapsed_lt24"]])
last = con.execute("""
  select a.anchor_id, a.role, a.s_elapsed_lt24, arg_max(e.event_name, e.ts) as last_ev, max(e.ts) as last_ts, any_value(a.anchor_time) as t
  from AN a join ga_clean e on e.uid=a.uid and e.ts<=a.anchor_time and e.ts>a.anchor_time - interval 1 hour
  group by a.anchor_id, a.role, a.s_elapsed_lt24""").df()
tab = last.groupby(["s_elapsed_lt24", "role", "last_ev"]).size().rename("n").reset_index().sort_values(["s_elapsed_lt24", "role", "n"], ascending=[True, True, False])
tab.to_csv(TB / "last_event_in_final_hour.csv", index=False)
# purchase events within 1 h before the anchor
pur = con.execute("""
  select a.anchor_id, a.role, a.s_elapsed_lt24, count(*) filter (where e.event_name in ('in_app_purchase','paywall_payment_complete')) as n_purchase_ev,
         count(*) filter (where e.event_name in ('setting_scr_view','setting_exit_click')) as n_setting_ev
  from AN a join ga_clean e on e.uid=a.uid and e.ts<=a.anchor_time and e.ts>a.anchor_time - interval 1 hour
  group by a.anchor_id, a.role, a.s_elapsed_lt24""").df()
pur_sum = pur.assign(has_purchase=(pur.n_purchase_ev > 0).astype(int), has_setting=(pur.n_setting_ev > 0).astype(int)).groupby(["s_elapsed_lt24", "role"])[["has_purchase", "has_setting"]].agg(["sum", "count"])
print(pur_sum)
pur_sum.to_csv(TB / "purchase_or_settings_event_in_final_hour.csv")
print(tab.groupby(["s_elapsed_lt24", "role"]).head(6).to_string())

# ============================================================================================ B. joint model variants (proximity-free recency, short windows, elapsed >= 24 h)
def run_joint(label, specs, mask=None, pop_label="COMMON"):
    cols = [c for c, _, _ in specs]; kinds = [k for _, k, _ in specs]; dims = [d for _, _, d in specs]
    m = F.common if mask is None else (F.common & mask)
    d = keep_strata(F[m][["case_id", "role01"] + cols].dropna())
    Z, mu, sd = zmat(d, list(zip(cols, kinds)))
    y, sc = d.role01.values, d.case_id.values
    fam = f"F8_{label}"
    full = clogit_fit(Z, y, sc)
    vif = vif_table(Z, sc)
    for i, c in enumerate(cols):
        b, se, p = full["beta"][i], full["se"][i], full["p"][i]
        L.add(fam, pop_label, f"full:{c}", "na", int(y.sum()), int((1 - y).sum()), np.nan, np.nan, math.exp(b), math.exp(b - 1.96 * se), math.exp(b + 1.96 * se), p, 0,
              f"{label}: full model dimension={dims[i]}; VIF pooled={vif[i]['pooled']:.1f} within={vif[i]['within']:.1f}")
    chi, plr = lr_test(full["llf"], full["ll0"], len(cols))
    L.add(fam, pop_label, "full:LR_vs_null", "na", int(y.sum()), int((1 - y).sum()), np.nan, np.nan, np.nan, np.nan, np.nan, plr, 0, f"{label}: LR chi2={chi:.2f} df={len(cols)}", direction="")
    uni = {}
    for i, c in enumerate(cols):
        f1 = clogit_fit(Z[:, [i]], y, sc)
        uni[c] = abs(f1["beta"][0] / f1["se"][0])
    keep = list(range(len(cols)))
    drops = []
    while True:
        vv = vif_table(Z[:, keep], sc)
        worst = [(max(v["pooled"], v["within"]), keep[j]) for j, v in enumerate(vv)]
        if max(worst)[0] <= 5:
            break
        cand = [k for (vf, k) in worst if vf > 5]
        drop = min(cand, key=lambda k: uni[cols[k]])
        drops.append((cols[drop], round(max(worst)[0], 1)))
        keep.remove(drop)
    Zr = Z[:, keep]
    red = clogit_fit(Zr, y, sc)
    rn = [cols[k] for k in keep]; rd = [dims[k] for k in keep]
    rows = []
    for i, c in enumerate(rn):
        b, se, p = red["beta"][i], red["se"][i], red["p"][i]
        rows.append(dict(model=label, predictor=c, dimension=rd[i], OR_per_SD=math.exp(b), lo=math.exp(b - 1.96 * se), hi=math.exp(b + 1.96 * se), p=p))
        L.add(fam, pop_label, f"reduced:{c}", "na", int(y.sum()), int((1 - y).sum()), np.nan, np.nan, math.exp(b), math.exp(b - 1.96 * se), math.exp(b + 1.96 * se), p, 0, f"{label}: reduced model after VIF rule (dropped {drops}); dimension={rd[i]}")
    dim_rows = []
    for dm in sorted(set(rd)):
        idx_in = [i for i, d_ in enumerate(rd) if d_ == dm]
        idx_out = [i for i in range(len(rn)) if i not in idx_in]
        ll_wo = clogit_fit(Zr[:, idx_out], y, sc)["llf"] if idx_out else red["ll0"]
        chi_d, p_d = lr_test(red["llf"], ll_wo, len(idx_in))
        fa = clogit_fit(Zr[:, idx_in], y, sc)
        chi_a, p_a = lr_test(fa["llf"], fa["ll0"], len(idx_in))
        dim_rows.append(dict(model=label, dimension=dm, predictors="+".join(rn[i] for i in idx_in), LR_drop_one_chi2=chi_d, p_drop_one=p_d, LR_alone_chi2=chi_a, p_alone=p_a))
        L.add(f"{fam}_dim", pop_label, f"dim:{dm}|drop_one", "na", int(y.sum()), int((1 - y).sum()), np.nan, np.nan, np.nan, np.nan, np.nan, p_d, 0, f"{label}: LR chi2={chi_d:.2f} df={len(idx_in)} predictors={'+'.join(rn[i] for i in idx_in)}", direction="")
    a, per, _ = cv_auc(d, Zr, return_strata=True)
    lo, hi = boot_ci(per)
    L.add("F9_auc", pop_label, f"cvAUC_model:{label}_reduced", "na", int(y.sum()), int((1 - y).sum()), np.nan, np.nan, a, lo, hi, np.nan, 0, f"predictors={'+'.join(rn)}", direction="")
    return dict(label=label, n_case=int(y.sum()), n_control=int((1 - y).sum()), LR=chi, p_LR=plr, drops=drops, reduced=rows, dims=dim_rows, auc=(a, lo, hi))


SPEC_BASE = [("g_hsl", "log1p", "recency"), ("g_sess_w336", "log1p", "volume"), ("g_eng_w336", "log1p", "volume"), ("g_days_w336", "log1p", "volume"), ("g_col_done_w336", "log1p", "depth"),
             ("g_trend_sess", "raw", "trend"), ("d_start_w720", "log1p", "volume")]
SPEC_LAG = [("g_hsl_l1", "log1p", "recency"), ("g_sess_w336_l1", "log1p", "volume"), ("g_eng_w336_l1", "log1p", "volume"), ("g_days_w336_l1", "log1p", "volume"), ("g_col_done_w336_l1", "log1p", "depth"),
            ("g_trend_sess", "raw", "trend"), ("d_start_w720_l1", "log1p", "volume")]
SPEC_72 = [("g_hsl_l1", "log1p", "recency"), ("g_sess_w72_l1", "log1p", "volume"), ("g_eng_w72_l1", "log1p", "volume"), ("g_days_w72_l1", "log1p", "volume"), ("g_col_done_w72_l1", "log1p", "depth"),
           ("g_trend_sess", "raw", "trend"), ("d_start_w72_l1", "log1p", "volume")]
JV = {}
JV["V2_lag1h"] = run_joint("V2_lag1h", SPEC_LAG)
JV["V3_72h_lag1h"] = run_joint("V3_72h_lag1h", SPEC_72)
JV["V4_base_ge24h"] = run_joint("V4_base_ge24h", SPEC_BASE, mask=MASKS["elapsed_ge24h"], pop_label="COMMON_elapsed_ge24h")
JV["V5_72h_lag1h_ge24h"] = run_joint("V5_72h_lag1h_ge24h", SPEC_72, mask=MASKS["elapsed_ge24h"], pop_label="COMMON_elapsed_ge24h")
jv_rows = []
for k, v in JV.items():
    print("\n==", k, f"n_case={v['n_case']} LR={v['LR']:.1f} p={v['p_LR']:.2g} drops={v['drops']} AUC={v['auc'][0]:.3f} [{v['auc'][1]:.3f},{v['auc'][2]:.3f}]")
    for r in v["reduced"]:
        print("   ", r["predictor"], r["dimension"], f"{r['OR_per_SD']:.2f} [{r['lo']:.2f},{r['hi']:.2f}] p={r['p']:.3g}")
    for r in v["dims"]:
        print("    dim", r["dimension"], f"drop-one chi2={r['LR_drop_one_chi2']:.1f} p={r['p_drop_one']:.3g}; alone p={r['p_alone']:.3g}")
    jv_rows += v["reduced"]
pd.DataFrame(jv_rows).to_csv(TB / "joint_variants_reduced.csv", index=False)
pd.DataFrame([r for v in JV.values() for r in v["dims"]]).to_csv(TB / "joint_variants_dimension_tests.csv", index=False)

# ============================================================================================ C. horizon models: how long ago was the usage? (non-overlapping windows)
def run_horizon(label, parts, mask=None, pop_label="ALL_admissible"):
    """parts: dict name -> pandas Series (non-overlapping window counts); all transformed ln(1+x) and z-scored on the analysis population"""
    H = pd.DataFrame(parts)
    d = F[["case_id", "role01"]].join(H)
    if mask is not None:
        d = d[mask.values]
    d = d.dropna()
    d = keep_strata(d)
    cols = list(parts.keys())
    Z, _, _ = zmat(d, [(c, "log1p") for c in cols])
    y, sc = d.role01.values, d.case_id.values
    full = clogit_fit(Z, y, sc)
    out = []
    chi0, p0 = lr_test(full["llf"], full["ll0"], len(cols))
    for i, c in enumerate(cols):
        b, se, p = full["beta"][i], full["se"][i], full["p"][i]
        idx_out = [j for j in range(len(cols)) if j != i]
        ll_wo = clogit_fit(Z[:, idx_out], y, sc)["llf"]
        chi, p_lr = lr_test(full["llf"], ll_wo, 1)
        f1 = clogit_fit(Z[:, [i]], y, sc)
        L.add("F8_horizon", pop_label, f"{label}:{c}", "na", int(y.sum()), int((1 - y).sum()), np.nan, np.nan, math.exp(b), math.exp(b - 1.96 * se), math.exp(b + 1.96 * se), p, 0,
              f"{label}: mutually adjusted OR per SD of ln(1+count in that horizon); drop-one LR chi2={chi:.2f} p={p_lr:.3g}; unadjusted OR={math.exp(f1['beta'][0]):.2f}")
        out.append(dict(model=label, horizon=c, OR_adj=math.exp(b), lo=math.exp(b - 1.96 * se), hi=math.exp(b + 1.96 * se), p=p, LR_drop_chi2=chi, p_drop=p_lr, OR_unadj=math.exp(f1["beta"][0]), n_case=int(y.sum())))
    L.add("F8_horizon", pop_label, f"{label}:omnibus", "na", int(y.sum()), int((1 - y).sum()), np.nan, np.nan, np.nan, np.nan, np.nan, p0, 0, f"{label}: LR chi2={chi0:.2f} df={len(cols)}", direction="")
    return out


hz = []
for lag, sfx in (("lag1h", "_l1"), ("nolag", "")):
    g = lambda base, w: F[f"g_{base}_{w}{sfx}"]
    dd = lambda base, w: F[f"d_{base}_{w}{sfx}"]
    hz += run_horizon(f"GA_col_n_{lag}", {"0-1d": g("col_n", "w24"), "1-3d": g("col_n", "w72") - g("col_n", "w24"), "3-14d": g("col_n", "w336") - g("col_n", "w72")}, mask=F.common)
    hz += run_horizon(f"GA_eng_min_{lag}", {"0-1d": g("eng", "w24"), "1-3d": g("eng", "w72") - g("eng", "w24"), "3-14d": g("eng", "w336") - g("eng", "w72")}, mask=F.common)
    hz += run_horizon(f"DB_pics_started_{lag}", {"0-1d": dd("start", "w24"), "1-3d": dd("start", "w72") - dd("start", "w24"), "3-14d": dd("start", "w336") - dd("start", "w72"), "14-30d": dd("start", "w720") - dd("start", "w336")})
hzdf = pd.DataFrame(hz)
hzdf.to_csv(TB / "horizon_models.csv", index=False)
print(hzdf.round(3).to_string())

# ============================================================================================ D. candidate (exploratory) headline features: replications + interactions
heavy_ga, heavy_db = "heavy_ga", "heavy_db"


def run_reps(pid, feat, win, ref, heavy, lagf=None, binary=False, tr=None):
    out = {}
    subs = dict(MASKS)
    subs["leaveout_heaviest5pct"] = F[heavy] == 0
    subs["tol_mult1_controls_only"] = (F.role == "case") | (F.tol_mult == 1)
    subs["excl_yearly_purchase_row_controls"] = ~((F.role == "control") & (F.ctrl_period_source == "purchase_row"))
    subs["past_only_has_GA4_event_before_anchor"] = F.has_ga_before == 1
    subs["excl_22_23sep_thin_notification_days"] = F.s_thin_2223sep == 0
    for nm, m in subs.items():
        if binary:
            out[nm] = test_bin(L, F, feat, "F7_sensitivity", win, nm, mask=m.fillna(False), extra=f"[{pid}] sensitivity/replication axis")
        else:
            out[nm] = test_cont(L, F, feat, "F7_sensitivity", win, nm, mask=m.fillna(False), ref=ref, tr=tr, extra=f"[{pid}] sensitivity/replication axis; scaling fixed to pooled SD")
    if lagf:
        for lg, lf in lagf.items():
            out[lg] = test_cont(L, F, lf, "F7_sensitivity", win, lg, tr=tr, extra=f"[{pid}] window shifted to end {lg.replace('lag', '')} before anchor", feat_label=lf)
    return out


CANDS = [("X1", "g_hsl_l1", "na", "recency excluding the final hour (hours since last GA4 event <= t-1h)", "heavy_ga", {"lag24h": "g_hsl_l24"}),
         ("X2", "g_hsl_col", "na", "hours since last colouring session end", "heavy_ga", None),
         ("X3", "g_col_n_w72", "w72", "colouring sessions in last 72 h", "heavy_ga", {"lag1h": "g_col_n_w72_l1", "lag24h": "g_col_n_w72_l24"}),
         ("X4", "g_eng_w72", "w72", "engaged minutes in last 72 h", "heavy_ga", {"lag1h": "g_eng_w72_l1", "lag24h": "g_eng_w72_l24"}),
         ("X5", "d_start_w72", "w72", "DB pictures started in last 72 h", "heavy_db", {"lag1h": "d_start_w72_l1", "lag24h": "d_start_w72_l24"}),
         ("X6", "g_decay3", "w408", "daily-rate decay: sessions/day last 3 d minus mean of previous 14 d", "heavy_ga", None)]
CAND_RES, CAND_REF = {}, {}
for pid, feat, win, desc, hv, lagf in CANDS:
    r0 = test_cont(L, F, feat, "F7_candidates_pooled", win, "ALL_admissible", extra=f"[{pid}] {desc} (exploratory candidate; pooled estimate repeated here with its replication runs)")
    CAND_REF[pid] = (r0["mu"], r0["sd"])
    CAND_RES[pid] = run_reps(pid, feat, win, CAND_REF[pid], hv, lagf)
    print(pid, feat, f"OR={r0['OR']:.3f} [{r0['lo']:.3f},{r0['hi']:.3f}] n_case={r0['n_case']}")
CAND_POOLED = {pid: test_cont(L, F, feat, "F7_candidates_pooled_check", win, "ALL_admissible", log=False, do_perm=False) for pid, feat, win, _, _, _ in CANDS}
# binary proximity candidate (X7)
x7 = run_reps("X7", "rec_lt1h", "na", None, "heavy_ga", None, binary=True)
X7_pooled = test_bin(L, F, "rec_lt1h", "F7_candidates_pooled", "na", "ALL_admissible", feat_label="GA4 event within 1 h before anchor", extra="[X7] proximity (exploratory)")

# interaction tests for candidates (heterogeneity)
INT = {}
for pid, feat, win, desc, hv, lagf in CANDS:
    for gcol, gname in [("g_plan_yearly", "plan_yearly_family_vs_monthly"), ("s_first", "first_vs_later_period"), ("s_elapsed_lt24", "elapsed_lt24h_vs_ge24h"), ("s_after15sep", "from15sep_vs_before")]:
        m = F.s_plan_family.isin(["monthly", "yearly_family"]) if gcol == "g_plan_yearly" else None
        INT[(pid, gname)] = interaction_test(L, F, feat, gcol, "F6_strata_heterogeneity", win, "ALL_admissible", mask=m, ref=CAND_REF[pid], extra=f"[{pid}] split={gname}")
# p_int for primaries (not logged again)
PRIM = [("P1", "g_hsl", "na"), ("P2", "g_sess_w336", "w336"), ("P3", "g_eng_w336", "w336"), ("P4", "g_col_done_w336", "w336"), ("P5", "g_trend_sess", "w336"), ("P6", "g_days_w336", "w336"), ("P7", "d_start_w720", "w720")]
for pid, feat, win in PRIM:
    ref = (state["prim"][pid]["mu"], state["prim"][pid]["sd"])
    for gcol, gname in [("g_plan_yearly", "plan_yearly_family_vs_monthly"), ("s_first", "first_vs_later_period"), ("s_elapsed_lt24", "elapsed_lt24h_vs_ge24h"), ("s_after15sep", "from15sep_vs_before")]:
        m = F.s_plan_family.isin(["monthly", "yearly_family"]) if gcol == "g_plan_yearly" else None
        INT[(pid, gname)] = interaction_test(L, F, feat, gcol, "F6_unlogged", win, "ALL_admissible", mask=m, ref=ref, log=False)
# X7 interactions (binary exposure x group via stratified MH is already in subgroup runs; heterogeneity by Breslow-Day not computed)

# ============================================================================================ E. replication matrix (rule in plan.md section 5)
prim_repl = pd.read_csv(TB / "replication_primary.csv")
REPL = {}
for pid, feat, win in PRIM:
    sub = prim_repl[prim_repl.pid == pid].set_index("axis")
    REPL[pid] = {ax: dict(OR=r.OR, lo=r.lo, hi=r.hi, p=r.p, n_case=r.n_case) for ax, r in sub.iterrows()}
POOLED = {pid: dict(OR=state["prim"][pid]["OR"], lo=state["prim"][pid]["lo"], hi=state["prim"][pid]["hi"], p=state["prim"][pid]["p"]) for pid, _, _ in PRIM}
for pid, feat, win, *_ in CANDS:
    REPL[pid] = {ax: (dict(OR=r["OR"], lo=r["lo"], hi=r["hi"], p=r["p"], n_case=r["n_case"]) if r else None) for ax, r in CAND_RES[pid].items()}
    POOLED[pid] = dict(OR=CAND_POOLED[pid]["OR"], lo=CAND_POOLED[pid]["lo"], hi=CAND_POOLED[pid]["hi"], p=CAND_POOLED[pid]["p"])
REPL["X7"] = {ax: (dict(OR=r["OR"], lo=r["lo"], hi=r["hi"], p=r["p"], n_case=r["n_case"]) if r else None) for ax, r in x7.items()}
POOLED["X7"] = dict(OR=X7_pooled["OR"], lo=X7_pooled["lo"], hi=X7_pooled["hi"], p=X7_pooled["p"])


def same_dir(r, pooled):
    return r is not None and r["OR"] == r["OR"] and (math.log(r["OR"]) * math.log(pooled["OR"]) > 0)


def excl1(r):
    return r is not None and r["OR"] == r["OR"] and (r["lo"] > 1 or r["hi"] < 1)


def evaluate(pid):
    R, P = REPL[pid], POOLED[pid]
    res = {}
    single = ["leaveout_heaviest5pct", "tol_mult1_controls_only", "elapsed_ge24h"]
    if R.get("lag1h") is not None:
        single.append("lag1h")
    for ax in single:
        r = R.get(ax)
        res[ax] = "replicates" if (same_dir(r, P) and excl1(r)) else ("same_direction_CI_includes_1" if same_dir(r, P) else ("not_tested" if r is None else "opposite_or_null"))
    halves = [("time_split", "time_before_15sep", "time_from_15sep", "from15sep_vs_before"), ("plan_split", "plan_monthly", "plan_yearly_family", "plan_yearly_family_vs_monthly"),
              ("first_vs_later", "later_period", "first_period", "first_vs_later_period")]
    for nm, a, b, key in halves:
        ra, rb = R.get(a), R.get(b)
        pint = INT.get((pid, key), {}).get("p_int", np.nan) if pid != "X7" else np.nan
        if ra is None or rb is None or ra["OR"] != ra["OR"] or rb["OR"] != rb["OR"]:
            res[nm] = "not_tested"
        elif same_dir(ra, P) and same_dir(rb, P) and (pint != pint or pint >= 0.10) and (excl1(ra) or excl1(rb)):
            res[nm] = "replicates"
        elif same_dir(ra, P) and same_dir(rb, P):
            res[nm] = "same_direction_but_heterogeneous_or_both_CI_include_1"
        else:
            res[nm] = "opposite_or_null"
    res["n_replicate"] = sum(1 for k, v in res.items() if v == "replicates")
    res["n_axes"] = len(single) + len(halves)
    return res


EV = {pid: evaluate(pid) for pid in REPL}
evdf = pd.DataFrame(EV).T
evdf.insert(0, "pooled_OR", [POOLED[p]["OR"] for p in evdf.index])
evdf.insert(1, "pooled_lo", [POOLED[p]["lo"] for p in evdf.index])
evdf.insert(2, "pooled_hi", [POOLED[p]["hi"] for p in evdf.index])
evdf.to_csv(TB / "replication_matrix.csv")
print(evdf.to_string())

# ============================================================================================ F. AUC supplement: elapsed >= 24 h only; descriptive table for the Leader
cand_auc = ["g_tool_w336", "g_eng_w336", "g_col_min_w336", "g_col_n_w72", "g_eng_w72", "d_start_w72", "d_pics_w72", "d_start_w720", "g_hsl_col", "g_hsl_l1"]
for sub_label, mask in (("COMMON_ge24h", F.common & (F.s_elapsed_lt24 == 0)),):
    dA = keep_strata(F[mask][["case_id", "role01"] + cand_auc].dropna())
    for feat in cand_auc:
        x = apply_tr(dA[feat], tr_kind(feat))
        z = ((x - x.mean()) / x.std()).values[:, None]
        a, per, _ = cv_auc(dA, z, return_strata=True)
        lo, hi = boot_ci(per)
        L.add("F9_auc", sub_label, f"cvAUC:{feat}", "na", int(dA.role01.sum()), int((1 - dA.role01).sum()), np.nan, np.nan, a, lo, hi, np.nan, 0, "elapsed>=24h anchors only; same CV as stage 1", direction="")
# AUC on COMMON for new candidate features (same population as stage 1)
dA = keep_strata(F[F.common][["case_id", "role01"] + cand_auc].dropna())
for feat in cand_auc:
    x = apply_tr(dA[feat], tr_kind(feat))
    z = ((x - x.mean()) / x.std()).values[:, None]
    a, per, _ = cv_auc(dA, z, return_strata=True)
    lo, hi = boot_ci(per)
    L.add("F9_auc", "COMMON", f"cvAUC:{feat}", "na", int(dA.role01.sum()), int((1 - dA.role01).sum()), np.nan, np.nan, a, lo, hi, np.nan, 0, "candidate features added in stage 2; same CV as stage 1", direction="")

desc_feats = [("g_sess_w336", "GA4 sessions 14 d"), ("g_eng_w336", "engaged minutes 14 d"), ("g_col_done_w336", "completed colouring sessions 14 d"), ("g_col_n_w72", "colouring sessions 72 h"),
              ("g_days_w336", "active days 14 d"), ("d_start_w720", "DB pictures started 30 d"), ("d_start_w72", "DB pictures started 72 h"), ("g_hsl", "hours since last GA4 event"), ("g_hsl_col", "hours since last colouring session"),
              ("g_hsl_l1", "hours since last GA4 event (<= t-1h)")]
drows = []
for pop_name, m in (("ALL_admissible", None), ("elapsed_ge24h", MASKS["elapsed_ge24h"]), ("elapsed_lt24h", MASKS["elapsed_lt24h"])):
    for feat, lab in desc_feats:
        d = F if m is None else F[m]
        d = keep_strata(d[["case_id", "role01", feat]].dropna())
        for role, nm in ((1, "case"), (0, "control")):
            v = d[d.role01 == role][feat]
            drows.append(dict(population=pop_name, feature=feat, label=lab, role=nm, n=len(v), mean=v.mean(), median=v.median(), q25=v.quantile(.25), q75=v.quantile(.75), share_zero=(v == 0).mean()))
pd.DataFrame(drows).to_csv(TB / "descriptives_case_vs_control.csv", index=False)

# ============================================================================================ G. design diagnostics: overlap of users across strata
cu = F[F.role == "control"].uid
cas = F[F.role == "case"].uid
diag = dict(n_control_anchors=int(len(cu)), n_distinct_control_users=int(cu.nunique()), n_case_users=int(cas.nunique()), case_users_also_control_somewhere=int(cas.isin(cu).sum()))
# connected components of strata linked by shared user
parent = {}
def find(a):
    while parent.setdefault(a, a) != a:
        parent[a] = parent[parent[a]]
        a = parent[a]
    return a
for uid, g in F.groupby("uid"):
    cs = g.case_id.unique()
    for c in cs[1:]:
        parent[find(c)] = find(cs[0])
comp = pd.Series({c: find(c) for c in F.case_id.unique()})
sizes = comp.value_counts()
diag.update(n_components=int(len(sizes)), largest_component_strata=int(sizes.iloc[0]), n_strata=int(F.case_id.nunique()))
json.dump(diag, open(TB / "design_diagnostics.json", "w"), indent=1)
print(diag)

led = L.save()
print("final ledger rows:", len(led), "elapsed", round(time.time() - t0, 1))
