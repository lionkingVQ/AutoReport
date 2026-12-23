"""run_analysis.py — engagement_cc: all case-vs-control tests (plan.md). Writes tests_ledger.csv and tables/*.csv.   python -X utf8 -I run_analysis.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys, math, json, time
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib_cc import *

t0 = time.time()
L = Ledger()
F = load_feat()
TB = OUT / "tables"
TB.mkdir(exist_ok=True)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 50); pd.set_option("display.max_rows", 400)

# ============================================================================================ populations / masks
common_rows = keep_strata(F[["case_id", "role01", "g_sess_w336", "anchor_id"]].dropna())
F["common"] = F.anchor_id.isin(common_rows.anchor_id)
P95_GA = F.g_sess_w336.quantile(0.95)
P95_DB = F.d_start_w720.quantile(0.95)
F["heavy_ga"] = (F.g_sess_w336 > P95_GA).astype(int)
F["heavy_db"] = (F.d_start_w720 > P95_DB).astype(int)
print("COMMON: cases", int(F[F.common].role01.sum()), "controls", int((1 - F[F.common].role01).sum()), "| P95 sessions14d", P95_GA, "P95 DB started30d", P95_DB)

MASKS = {
    "time_before_15sep": F.s_after15sep == 0, "time_from_15sep": F.s_after15sep == 1,
    "plan_monthly": F.s_plan_family == "monthly", "plan_yearly_family": F.s_plan_family == "yearly_family",
    "first_period": F.s_first == 1, "later_period": F.s_first == 0,
    "elapsed_lt24h": F.s_elapsed_lt24 == 1, "elapsed_ge24h": F.s_elapsed_lt24 == 0,
}
SPLITS = [("plan_family", "plan_yearly_family_vs_monthly"), ("s_first", "first_vs_later_period"), ("s_elapsed_lt24", "elapsed_lt24h_vs_ge24h"), ("s_after15sep", "from15sep_vs_before")]
F["g_plan_yearly"] = np.where(F.s_plan_family == "yearly_family", 1.0, np.where(F.s_plan_family == "monthly", 0.0, np.nan))

# ============================================================================================ F1 primary
PRIMARY = [("P1", "g_hsl", "na", "recency: hours since last GA4 event (capped at coverage start)"),
           ("P2", "g_sess_w336", "w336", "volume: GA4 sessions in 14 d"),
           ("P3", "g_eng_w336", "w336", "time in app: engaged minutes in 14 d"),
           ("P4", "g_col_done_w336", "w336", "depth: completed colouring sessions in 14 d"),
           ("P5", "g_trend_sess", "w336", "trend: ln((sessions last 7 d +1)/(previous 7 d +1))"),
           ("P6", "g_days_w336", "w336", "consistency: active days in 14 d"),
           ("P7", "d_start_w720", "w720", "DB volume: pictures started in 30 d")]
PRIM_RES = {}
for pid, feat, win, desc in PRIMARY:
    r = test_cont(L, F, feat, "F1_primary", win, "ALL_admissible", primary=1, feat_label=feat, extra=f"[{pid}] {desc}")
    PRIM_RES[pid] = r
    print(pid, feat, f"n_case={r['n_case']} n_ctrl={r['n_control']} OR/SD={r['OR']:.3f} [{r['lo']:.3f},{r['hi']:.3f}] p={r['p']:.4g} perm={r['p_perm']:.4g} MDE={r['mde']:.2f}")

# ============================================================================================ F2 / F3 / F4 exploratory single-feature tables
prim_feats = {f for _, f, _, _ in PRIMARY}
GA_BASES = ["sess", "days", "eng", "scr", "col_n", "col_done", "col_min", "col_dur_mean", "col_rate", "tool", "tool_per_col", "undo_ratio"]
WINS = ["w24", "w72", "w168", "w336", "ps"]
for base in GA_BASES:
    for w in WINS:
        feat = f"g_{base}_{w}"
        if feat in prim_feats or feat not in F.columns:
            continue
        extra = ""
        if base in ("col_dur_mean", "col_rate", "tool_per_col"):
            extra = "[among anchors with >=1 colouring session in window]"
        if base == "undo_ratio":
            extra = "[among anchors with >=1 tool use in window]"
        test_cont(L, F, feat, "F2_ga_features", w, "ALL_admissible", extra=extra)
for feat, win in [("g_hsl_col", "na"), ("g_hsl_start", "na"), ("g_trend_eng", "w336"), ("g_trend_days", "w336"), ("g_decay3", "w408"), ("g_cons_ps", "ps"), ("g_rate_sess_ps", "ps")]:
    test_cont(L, F, feat, "F2_ga_features", win, "ALL_admissible")
for base in ["start", "done", "pics", "days"]:
    for w in ["w24", "w72", "w168", "w336", "w720", "ps"]:
        feat = f"d_{base}_{w}"
        if feat in prim_feats or feat not in F.columns:
            continue
        test_cont(L, F, feat, "F3_db_features", w, "ALL_admissible")
test_cont(L, F, "d_hsl", "F3_db_features", "na", "ALL_admissible", extra="[recency from DB picture actions, capped at 16/07]")

# binary exposures (MH)
for w in ["w24", "w72", "w168", "w336"]:
    F[f"any_g_sess_{w}"] = np.where(F[f"g_sess_{w}"].isna(), np.nan, (F[f"g_sess_{w}"] > 0).astype(float))
    test_bin(L, F, f"any_g_sess_{w}", "F4_binary", w, "ALL_admissible", feat_label=f"any GA4 session in window ({w})")
for w in ["w24", "w72", "w168", "w336", "w720"]:
    F[f"any_d_start_{w}"] = np.where(F[f"d_start_{w}"].isna(), np.nan, (F[f"d_start_{w}"] > 0).astype(float))
    test_bin(L, F, f"any_d_start_{w}", "F4_binary", w, "ALL_admissible", feat_label=f"any DB picture started in window ({w})")
for nm, thr in [("rec_lt1h", 1), ("rec_lt6h", 6), ("rec_lt24h", 24), ("rec_lt72h", 72)]:
    F[nm] = (F.g_hsl < thr).astype(float)
    test_bin(L, F, nm, "F4_binary", "na", "ALL_admissible", feat_label=f"last GA4 event within {thr} h before anchor")
F["rec_gt7d"] = (F.g_hsl >= 168).astype(float)
test_bin(L, F, "rec_gt7d", "F4_binary", "na", "ALL_admissible", feat_label="last GA4 event >=7 d before anchor (incl. none in coverage)")
F["rec_none_cov"] = F.g_hsl_cens.astype(float)
test_bin(L, F, "rec_none_cov", "F4_binary", "na", "ALL_admissible", feat_label="no GA4 event at all between 21/08 and anchor")
F["db_rec_lt24h"] = (F.d_hsl < 24).astype(float)
test_bin(L, F, "db_rec_lt24h", "F4_binary", "na", "ALL_admissible", feat_label="last DB picture action within 24 h before anchor")
test_bin(L, F, "g_decay3_med", "F4_binary", "w408", "ALL_admissible", feat_label="sessions/day in last 3 d below the median daily rate of the previous 14 d [median>0 only]")
print("F1-F4 done", round(time.time() - t0, 1), "s;", len(L.rows), "rows")

# ============================================================================================ F5 dose-response
DOSE = [("g_hsl", False, "na"), ("g_sess_w336", True, "w336"), ("g_eng_w336", True, "w336"), ("g_col_done_w336", True, "w336"), ("g_days_w336", True, "w336"), ("d_start_w720", True, "w720")]
dose_rows, dose_trend = [], []
for feat, more, win in DOSE:
    rows, tr_ = dose_response(L, F, feat, more, "F5_dose_categories", "F5_dose_trend", win, "ALL_admissible")
    dose_rows += rows
    dose_trend.append(tr_)
pd.DataFrame(dose_rows).to_csv(TB / "dose_response_categories.csv", index=False)
pd.DataFrame(dose_trend).to_csv(TB / "dose_response_trend.csv", index=False)
# dose-response on COMMON as well (comparable population)
for feat, more, win in DOSE:
    dose_response(L, F, feat, more, "F5_dose_categories_common", "F5_dose_trend_common", win, "COMMON", mask=F.common)

# ============================================================================================ F8 joint model on COMMON
JOINT = [("g_hsl", "log1p", "recency"), ("g_sess_w336", "log1p", "volume"), ("g_eng_w336", "log1p", "volume"), ("g_days_w336", "log1p", "volume"),
         ("g_col_done_w336", "log1p", "depth"), ("g_trend_sess", "raw", "trend"), ("d_start_w720", "log1p", "volume")]
dC = keep_strata(F[F.common][["case_id", "role01", "anchor_id", "tenure_h", "acct_age_h"] + [c for c, _, _ in JOINT]].dropna(subset=[c for c, _, _ in JOINT]))
cols_kinds = [(c, k) for c, k, _ in JOINT]
Z, mu_j, sd_j = zmat(dC, cols_kinds)
y, sc = dC.role01.values, dC.case_id.values
fit_full = clogit_fit(Z, y, sc)
vif = vif_table(Z, sc)
names = [c for c, _, _ in JOINT]
dims = [dm for _, _, dm in JOINT]
jt = []
for i, nm in enumerate(names):
    b, se, p = fit_full["beta"][i], fit_full["se"][i], fit_full["p"][i]
    jt.append(dict(predictor=nm, dimension=dims[i], OR_per_SD=math.exp(b), lo=math.exp(b - 1.96 * se), hi=math.exp(b + 1.96 * se), p=p, vif_pooled=vif[i]["pooled"], vif_within=vif[i]["within"]))
    L.add("F8_model", "COMMON", f"joint_full:{nm}", "na", int(y.sum()), int((1 - y).sum()), np.nan, np.nan, math.exp(b), math.exp(b - 1.96 * se), math.exp(b + 1.96 * se), p, 0,
          f"joint conditional logit (7 predictors, z-scored on COMMON); dimension={dims[i]}; VIF pooled={vif[i]['pooled']:.2f}, within-stratum={vif[i]['within']:.2f}")
chi, plr = lr_test(fit_full["llf"], fit_full["ll0"], len(names))
L.add("F8_model", "COMMON", "joint_full:LR_vs_null", "na", int(y.sum()), int((1 - y).sum()), np.nan, np.nan, np.nan, np.nan, np.nan, plr, 1, f"[P8] LR chi2={chi:.2f} on {len(names)} df; llf={fit_full['llf']:.2f}, null={fit_full['ll0']:.2f}", direction="")
jt_df = pd.DataFrame(jt)
jt_df.to_csv(TB / "joint_model_full.csv", index=False)
print(jt_df.round(3).to_string())
print(f"joint LR chi2={chi:.2f} p={plr:.3g}")

# VIF rule: iteratively drop within-dimension the predictor with smaller |z| in univariable test when max(VIF pooled, within) > 5
uni_z = {}
for i, nm in enumerate(names):
    f1 = clogit_fit(Z[:, [i]], y, sc)
    uni_z[nm] = abs(f1["beta"][0] / f1["se"][0])
keep = list(range(len(names)))
log_drop = []
while True:
    vv = vif_table(Z[:, keep], sc)
    worst = [(max(v["pooled"], v["within"]), keep[j]) for j, v in enumerate(vv)]
    mx = max(worst)
    if mx[0] <= 5:
        break
    # candidates: predictors in the same dimension as one another with high VIF; drop the weakest univariable one among the dimension-peers having VIF>5
    cand = [k for (vf, k) in worst if vf > 5]
    # drop the candidate with smallest univariable |z|
    drop = min(cand, key=lambda k: uni_z[names[k]])
    log_drop.append((names[drop], round(mx[0], 2)))
    keep.remove(drop)
print("VIF-rule drops:", log_drop, "kept:", [names[k] for k in keep])
Zr = Z[:, keep]
fit_red = clogit_fit(Zr, y, sc)
vr = vif_table(Zr, sc)
red_names = [names[k] for k in keep]
red_dims = [dims[k] for k in keep]
red_rows = []
for i, nm in enumerate(red_names):
    b, se, p = fit_red["beta"][i], fit_red["se"][i], fit_red["p"][i]
    red_rows.append(dict(predictor=nm, dimension=red_dims[i], OR_per_SD=math.exp(b), lo=math.exp(b - 1.96 * se), hi=math.exp(b + 1.96 * se), p=p, vif_pooled=vr[i]["pooled"], vif_within=vr[i]["within"]))
    L.add("F8_model", "COMMON", f"joint_reduced:{nm}", "na", int(y.sum()), int((1 - y).sum()), np.nan, np.nan, math.exp(b), math.exp(b - 1.96 * se), math.exp(b + 1.96 * se), p, 0,
          f"reduced model after VIF rule (drops: {log_drop}); dimension={red_dims[i]}; VIF within={vr[i]['within']:.2f}")
pd.DataFrame(red_rows).to_csv(TB / "joint_model_reduced.csv", index=False)
chi_r, plr_r = lr_test(fit_red["llf"], fit_red["ll0"], len(red_names))
L.add("F8_model", "COMMON", "joint_reduced:LR_vs_null", "na", int(y.sum()), int((1 - y).sum()), np.nan, np.nan, np.nan, np.nan, np.nan, plr_r, 0, f"LR chi2={chi_r:.2f} on {len(red_names)} df", direction="")
print(pd.DataFrame(red_rows).round(3).to_string())

# dimension tests on the final (reduced) model: drop-one-dimension LR + dimension alone vs null
dim_rows = []
for dm in sorted(set(red_dims)):
    idx_in = [i for i, d_ in enumerate(red_dims) if d_ == dm]
    idx_out = [i for i in range(len(red_names)) if i not in idx_in]
    if idx_out:
        f_wo = clogit_fit(Zr[:, idx_out], y, sc)
        ll_wo = f_wo["llf"]
    else:
        ll_wo = fit_red["ll0"]
    chi_d, p_d = lr_test(fit_red["llf"], ll_wo, len(idx_in))
    f_alone = clogit_fit(Zr[:, idx_in], y, sc)
    chi_a, p_a = lr_test(f_alone["llf"], f_alone["ll0"], len(idx_in))
    dim_rows.append(dict(dimension=dm, predictors="+".join(red_names[i] for i in idx_in), df=len(idx_in), LR_drop_one_chi2=chi_d, p_drop_one=p_d, LR_alone_chi2=chi_a, p_alone=p_a))
dim_df = pd.DataFrame(dim_rows)
dim_df["q_drop_one"] = fk.bh_fdr(dim_df.p_drop_one.values)
dim_df["q_alone"] = fk.bh_fdr(dim_df.p_alone.values)
dim_df.to_csv(TB / "dimension_tests.csv", index=False)
for r in dim_rows:
    L.add("F8_dimension_tests", "COMMON", f"dim:{r['dimension']}|drop_one", "na", int(y.sum()), int((1 - y).sum()), np.nan, np.nan, np.nan, np.nan, np.nan, r["p_drop_one"], 1, f"[P8] LR chi2={r['LR_drop_one_chi2']:.2f} df={r['df']} predictors={r['predictors']} (reduced model)", direction="")
    L.add("F8_dimension_tests_alone", "COMMON", f"dim:{r['dimension']}|alone_vs_null", "na", int(y.sum()), int((1 - y).sum()), np.nan, np.nan, np.nan, np.nan, np.nan, r["p_alone"], 0, f"LR chi2={r['LR_alone_chi2']:.2f} df={r['df']} predictors={r['predictors']}", direction="")
print(dim_df.round(4).to_string())

# tenure / account-age adjusted model (8 predictors max): reduced + ln tenure
dT = dC.assign(ln_tenure=np.log1p(dC.tenure_h.clip(lower=0)), ln_acct=np.log1p(dC.acct_age_h.clip(lower=0)))
okT = dT.ln_tenure.notna() & dT.ln_acct.notna()
dT = keep_strata(dT[okT])
ZT, _, _ = zmat(dT, [(names[k], cols_kinds[k][1]) for k in keep] + [("ln_tenure", "raw")])
fT = clogit_fit(ZT, dT.role01.values, dT.case_id.values)
for i, nm in enumerate(red_names + ["ln_tenure(months since original purchase)"]):
    b, se, p = fT["beta"][i], fT["se"][i], fT["p"][i]
    L.add("F8_model", "COMMON_tenure_adjusted", f"joint_reduced+tenure:{nm}", "na", int(dT.role01.sum()), int((1 - dT.role01).sum()), np.nan, np.nan, math.exp(b), math.exp(b - 1.96 * se), math.exp(b + 1.96 * se), p, 0, "reduced model + ln(1+tenure hours since original purchase) [confounder check]")
print("tenure-adjusted:", [(n, round(math.exp(b), 3)) for n, b in zip(red_names + ["tenure"], fT["beta"])])

# ============================================================================================ F9 CV-AUC (COMMON)
auc_rows = []
cand = []
for base in ["sess", "days", "eng", "scr", "col_n", "col_done", "col_min", "tool"]:
    for w in ["w24", "w72", "w168", "w336"]:
        cand.append(f"g_{base}_{w}")
cand += ["g_hsl", "g_hsl_col", "g_hsl_start", "g_trend_sess", "g_trend_eng", "g_trend_days", "d_hsl"]
for base in ["start", "done", "pics", "days"]:
    for w in ["w24", "w72", "w168", "w336", "w720"]:
        cand.append(f"d_{base}_{w}")
dA = keep_strata(F[F.common][["case_id", "role01"] + cand].dropna(subset=cand))
yA, scA = dA.role01.values, dA.case_id.values
print("AUC population: strata", dA.case_id.nunique(), "anchors", len(dA))
for feat in cand:
    kind = tr_kind(feat)
    z = ((apply_tr(dA[feat], kind) - apply_tr(dA[feat], kind).mean()) / apply_tr(dA[feat], kind).std()).values[:, None]
    a, per, _ = cv_auc(dA, z, return_strata=True)
    lo, hi = boot_ci(per)
    auc_rows.append(dict(feature=feat, auc=a, lo=lo, hi=hi, n_strata=len(per)))
    L.add("F9_auc", "COMMON", f"cvAUC:{feat}", "na", int(yA.sum()), int((1 - yA).sum()), np.nan, np.nan, a, lo, hi, np.nan, 0,
          "within-stratum AUC of the conditional-logit score, 5-fold CV by case_id x3 repeats; effect=AUC (0.5 = no separation); CI=bootstrap over strata", direction="")
auc_df = pd.DataFrame(auc_rows).sort_values("auc", ascending=False)
# AUC is direction-free in the sense that the sign is learned in CV; also store the sign of the full-sample beta
auc_df.to_csv(TB / "auc_single_features.csv", index=False)
print(auc_df.head(12).round(3).to_string())

# multi-feature AUCs (same CV)
model_defs = {"joint_full(7)": names, "joint_reduced": red_names}
for dm in sorted(set(red_dims)):
    model_defs[f"dimension_only:{dm}"] = [red_names[i] for i, d_ in enumerate(red_dims) if d_ == dm]
auc_m = []
for nm, fl in model_defs.items():
    dd = keep_strata(F[F.common][["case_id", "role01"] + fl].dropna())
    kinds = [dict(cols_kinds)[f] for f in fl]
    Zm, _, _ = zmat(dd, list(zip(fl, kinds)))
    a, per, _ = cv_auc(dd, Zm, return_strata=True)
    lo, hi = boot_ci(per)
    auc_m.append(dict(model=nm, predictors="+".join(fl), auc=a, lo=lo, hi=hi, n_strata=len(per)))
    L.add("F9_auc", "COMMON", f"cvAUC_model:{nm}", "na", int(dd.role01.sum()), int((1 - dd.role01).sum()), np.nan, np.nan, a, lo, hi, np.nan, 0, f"predictors={'+'.join(fl)}; same CV as single features", direction="")
auc_m = pd.DataFrame(auc_m)
auc_m.to_csv(TB / "auc_models.csv", index=False)
print(auc_m.round(3).to_string())
print("F5-F9 done", round(time.time() - t0, 1), "s;", len(L.rows), "rows")

# ============================================================================================ F6 strata heterogeneity (interaction)
INT_RES = {}
for pid, feat, win, desc in PRIMARY:
    ref = (PRIM_RES[pid]["mu"], PRIM_RES[pid]["sd"])
    for gcol, gname in SPLITS:
        if gcol == "plan_family":
            m = F.s_plan_family.isin(["monthly", "yearly_family"])
            gc = "g_plan_yearly"
        else:
            m, gc = None, gcol
        r = interaction_test(L, F, feat, gc, "F6_strata_heterogeneity", win, "ALL_admissible", mask=m, ref=ref, extra=f"[{pid}] split={gname}")
        INT_RES[(pid, gname)] = r
        g0, g1 = r["g0"], r["g1"]
        print(f"{pid} {gname}: g0 OR={g0['OR']:.2f} (nc={g0['n_case']}), g1 OR={g1['OR']:.2f} (nc={g1['n_case']}), p_int={r['p_int']:.3f}")

# ============================================================================================ F7 sensitivity / replication runs for primary features
LAGSET = {"P1": ("g_hsl_l1", "g_hsl_l24"), "P2": ("g_sess_w336_l1", "g_sess_w336_l24"), "P3": ("g_eng_w336_l1", "g_eng_w336_l24"), "P4": ("g_col_done_w336_l1", "g_col_done_w336_l24"),
          "P6": ("g_days_w336_l1", "g_days_w336_l24"), "P7": ("d_start_w720_l1", "d_start_w720_l24")}
REPL = {}


def run_replications(pid, feat, win, ref, heavy_col, L, F, primary_tag="P"):
    out = {}
    subs = dict(MASKS)
    subs["leaveout_heaviest5pct"] = F[heavy_col] == 0
    subs["tol_mult1_controls_only"] = (F.role == "case") | (F.tol_mult == 1)
    subs["excl_yearly_purchase_row_controls"] = ~((F.role == "control") & (F.ctrl_period_source == "purchase_row"))
    subs["past_only_has_GA4_event_before_anchor"] = F.has_ga_before == 1
    subs["README_variant_has_GA4_event_14May_19Oct(uses_future)"] = F.has_ga_ever_any == 1
    subs["excl_22_23sep_thin_notification_days"] = F.s_thin_2223sep == 0
    for nm, m in subs.items():
        out[nm] = test_cont(L, F, feat, "F7_sensitivity", win, nm, mask=m.fillna(False), ref=ref, extra=f"[{pid}] sensitivity/replication axis; scaling fixed to pooled SD")
    return out


for pid, feat, win, desc in PRIMARY:
    ref = (PRIM_RES[pid]["mu"], PRIM_RES[pid]["sd"])
    heavy = "heavy_db" if feat.startswith("d_") else "heavy_ga"
    REPL[pid] = run_replications(pid, feat, win, ref, heavy, L, F)
    # lagged windows (exclude the final 1 h / 24 h before the anchor)
    for lg, lf in zip(("lag1h", "lag24h"), LAGSET.get(pid, (None, None))):
        if lf is None:
            continue
        REPL[pid][lg] = test_cont(L, F, lf, "F7_sensitivity", win, lg, extra=f"[{pid}] window shifted to end {lg.replace('lag', '')} before anchor", feat_label=lf)
    if pid == "P6":
        REPL[pid]["raw_scale_days"] = test_cont(L, F, feat, "F7_sensitivity", win, "raw_scale", tr="raw", extra=f"[{pid}] untransformed active days")
    if pid == "P1":      # recency twin from DB and from colouring sessions
        pass
print("F7 primary replications done", round(time.time() - t0, 1), "s;", len(L.rows), "rows")

# --- twin features GA vs DB on the same (COMMON) anchors
twin_pairs = [("g_hsl", "d_hsl"), ("g_sess_w336", "d_pics_w336"), ("g_col_done_w336", "d_done_w336"), ("g_days_w336", "d_days_w336"), ("g_sess_w168", "d_pics_w168"), ("g_sess_w72", "d_pics_w72"), ("g_sess_w24", "d_pics_w24")]
tw = []
for ga, db in twin_pairs:
    for nm in (ga, db):
        r = test_cont(L, F, nm, "F7_sensitivity", "twin", "COMMON", mask=F.common, extra="[twin GA4 vs DB feature on identical anchors]")
        tw.append(dict(pair=f"{ga} vs {db}", feature=nm, source="GA4" if nm.startswith("g_") else "DB", OR=r["OR"], lo=r["lo"], hi=r["hi"], p=r["p"], n_case=r["n_case"], n_control=r["n_control"]))
pd.DataFrame(tw).to_csv(TB / "twin_ga_vs_db.csv", index=False)

# ============================================================================================ save everything computed so far, replication matrix
led = L.save()
rep_rows = []
for pid, d_ in REPL.items():
    for ax, r in d_.items():
        if r is None:
            continue
        rep_rows.append(dict(pid=pid, axis=ax, n_case=r["n_case"], n_control=r["n_control"], OR=r["OR"], lo=r["lo"], hi=r["hi"], p=r["p"]))
pd.DataFrame(rep_rows).to_csv(TB / "replication_primary.csv", index=False)
F.to_parquet(OUT / "feat_enriched.parquet", index=False)
json.dump(dict(P95_GA=float(P95_GA), P95_DB=float(P95_DB), names=names, red_names=red_names, log_drop=log_drop,
               prim={k: {kk: (float(vv) if isinstance(vv, (int, float, np.floating, np.integer)) else vv) for kk, vv in v.items()} for k, v in PRIM_RES.items()}), open(OUT / "tables" / "run_state.json", "w"), default=str, indent=1)
print("saved ledger rows:", len(led), "elapsed", round(time.time() - t0, 1))
