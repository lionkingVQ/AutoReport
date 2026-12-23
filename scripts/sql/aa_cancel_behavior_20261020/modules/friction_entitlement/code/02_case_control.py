"""02_case_control.py — matched case/control tests (families ENT_PERIOD, ENT_7D, TECH_PERIOD, MOMENT, TECH_STATE, MULTIDEV) + replication grid.
Writes tmp/ledger_cc.csv (rows without q; q computed in 99_merge_ledger.py) and tables/cc_*.csv.
Run: python -X utf8 -I 02_case_control.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import *  # noqa
import warnings
warnings.filterwarnings("ignore")

mem = pd.read_parquet(TMP / "mem.parquet")
FE = {k: pd.read_parquet(TMP / f"feat_{k}.parquet") for k in ["period", "period_clip", "w60m", "w24h", "w7d"]}
last = pd.read_parquet(TMP / "feat_last.parquet")
L = Ledger(TMP / "ledger_cc.csv")


def member_frame(win):
    f = FE[win]
    d = mem.merge(f, on="anchor_id", how="left")
    d = d[d.valid == True].copy()  # noqa: E712
    return d


def keep_strata(d):
    """strata with a valid case and >=1 valid control"""
    cnt = d.groupby("case_id").role.agg(lambda s: ((s == "case").sum(), (s == "control").sum()))
    ok = [k for k, (a, b) in cnt.items() if a == 1 and b >= 1]
    return d[d.case_id.isin(ok)].copy()


SUBSETS = {
    "all": lambda d: d,
    "time_before15sep": lambda d: d[d.time_split == "before15sep"],
    "time_after15sep": lambda d: d[d.time_split == "after15sep"],
    "plan_short(monthly+weekly)": lambda d: d[d.plan_group == "short"],
    "plan_year(yearly+offer)": lambda d: d[d.plan_group == "year"],
    "period_first": lambda d: d[d.period_type == "first"],
    "period_later": lambda d: d[d.period_type == "later"],
    "no_heavy5pct": lambda d: d[~d.heavy],
    "tol1_controls_only": lambda d: d[(d.role == "case") | (d.tol_mult == 1)],
    "with_ga_any": lambda d: d[d.has_ga_any],
    "case_elapsed>=24h": lambda d: d[d.case_elapsed_h >= 24],
    "excl_22-23sep": lambda d: d[~d.sep2223],
}


def run_binary(d, x, family, feature, window, primary=0, pop="P1 case-control", extra_note="", activity_col="n_events", subset_name="all", tid=None, ledger=None, test_adj=True):
    """exposure x already in d (0/1). Runs exact conditional OR, activity-adjusted OR, MH cross-check, logs to ledger."""
    ledger = ledger or L
    d = keep_strata(d)
    if d.case_id.nunique() == 0:
        ledger.add(family, pop, feature, window, 0, 0, np.nan, np.nan, np.nan, np.nan, np.nan, np.nan, "na", primary, f"subset={subset_name}; no valid strata {extra_note}", tid)
        return None
    r = exact_cond_or(d, x)
    adj = dict(or_adj=np.nan, lo_adj=np.nan, hi_adj=np.nan, p_adj=np.nan)
    mh = (np.nan,) * 4
    if test_adj and r["n_inform"] >= 8 and activity_col in d.columns:
        d = d.assign(_act=np.log1p(d[activity_col].astype(float)))
        adj = cond_logit_adj(d, x, ["_act"])
    if r["n_inform"] >= 1:
        mh = mh_or(d, x)
    note = (f"exact conditional OR (binary any>0); informative strata={r['n_inform']} of {r['n_strata']}; exposed cases={int(round(r['case_share'] * r['n_case']))}; "
            f"activity-adj OR={fmt(adj['or_adj'], 2)} [{fmt(adj['lo_adj'], 2)},{fmt(adj['hi_adj'], 2)}] p={fmt(adj['p_adj'], 3)}; MH OR={fmt(mh[0], 2)} [{fmt(mh[1], 2)},{fmt(mh[2], 2)}]; "
            f"subset={subset_name}{'; ' + extra_note if extra_note else ''}")
    tid = ledger.add(family, pop, feature, window, r["n_case"], r["n_ctrl"], r["case_share"], r["ctrl_share"], r["or"], r["lo"], r["hi"], r["p"], direction_of(r["or"]), primary, note, tid)
    r.update(adj)
    r["tid"] = tid
    r["mh"] = mh
    return r


# ---------------------------------------------------------------------------------------------------- spec lists
ANY = lambda col: (lambda d: (d[col] > 0).astype(int))   # noqa

SPECS = []   # (family, window, feature_label, column, primary_id or 0)


def spec(family, window, label, col, primary=0, fn=None):
    SPECS.append(dict(family=family, window=window, feature=label, col=col, primary=primary, fn=fn))


# ENT_PERIOD: period-to-date window
for lab, col, prim in [("free_state_any", "free_n", "H2"), ("paywall_view_any", "pw_n", "H3"), ("paywall_lock_any", "pw_lock_n", 0), ("paywall_unprompted_any", "pw_unp_n", 0),
                       ("premium_click_any", "prem_click_n", 0), ("intro_exposure_any", "intro_n", 0), ("purchase_event_in_paid_period_any", "purch_n", 0),
                       ("first_open_any (reinstall/new device)", "firstopen_n", 0)]:
    spec("ENT_PERIOD", "period", lab, col, prim)
spec("ENT_PERIOD", "period", "multi_pseudo_in_period (>=2 pseudo-ids with events)", "n_pseudo", 0, fn=lambda d: (d.n_pseudo >= 2).astype(int))
# ENT_7D
for lab, col in [("free_state_any", "free_n"), ("paywall_view_any", "pw_n"), ("paywall_lock_any", "pw_lock_n"), ("paywall_unprompted_any", "pw_unp_n"),
                 ("premium_click_any", "prem_click_n"), ("intro_exposure_any", "intro_n"), ("purchase_event_in_paid_period_any", "purch_n"), ("first_open_any (reinstall/new device)", "firstopen_n")]:
    spec("ENT_7D", "w7d", lab, col)
# TECH_PERIOD
for lab, col, prim in [("exception_any (app_exception)", "exc_n", "H4"), ("update_any (app_update or os_update)", "upd_n", "H5"), ("app_update_any", "appupd_n", 0), ("os_update_any", "osupd_n", 0),
                       ("notification_open_any", "notif_open_n", 0), ("notification_foreground_any", "notif_fg_n", 0)]:
    spec("TECH_PERIOD", "period", lab, col, prim)
# MOMENT
spec("MOMENT", "w60m", "settings_any (setting_* events or settings/account screens)", "settings_n", "H1")
spec("MOMENT", "w60m", "subscriptionManager_screen_any", "submgr_n", 0)
spec("MOMENT", "w60m", "any_app_event (app open in the hour before)", "n_events", 0)
for win in ("w24h", "w7d"):
    spec("MOMENT", win, "settings_any (setting_* events or settings/account screens)", "settings_n", 0)
    spec("MOMENT", win, "subscriptionManager_screen_any", "submgr_n", 0)
    spec("MOMENT", win, "setting_delete_click_any", "delete_n", 0)
    spec("MOMENT", win, "setting_logout_click_any", "logout_n", 0)
    spec("MOMENT", win, "any_app_event", "n_events", 0)

results = {}
for sp in SPECS:
    d = member_frame(sp["window"])
    fn = sp["fn"] or ANY(sp["col"])
    d["x"] = fn(d)
    pr = sp["primary"]
    r = run_binary(d, "x", sp["family"], sp["feature"], sp["window"], primary=1 if pr else 0, extra_note=(f"primary {pr}" if pr else "exploratory"), activity_col="n_events")
    results[(sp["family"], sp["window"], sp["feature"])] = (sp, r)
    if r:
        print(f"{sp['family']:12s} {sp['window']:7s} {sp['feature'][:50]:50s} cases={r['n_case']:3d} ctrl={r['n_ctrl']:4d} case%={r['case_share']*100:5.1f} ctrl%={r['ctrl_share']*100:5.1f} OR={fmt(r['or'],2)} [{fmt(r['lo'],2)},{fmt(r['hi'],2)}] p={fmt(r['p'],3)} inf={r['n_inform']} {'<<' + str(pr) if pr else ''}")

# ---------------------------------------------------------------------------------------------------- TECH_STATE
lm = mem.merge(last, on="anchor_id", how="left")
for cap in (720.0, 168.0):
    d = lm[(lm.last_age_h <= cap) & lm.last_app_ver.isin(["2.1.4", "2.1.5"])].copy()
    d["x"] = (d.last_app_ver == "2.1.4").astype(int)
    d["n_events"] = d.n_events_before
    lab = "app_ver_2.1.4_vs_2.1.5_at_last_event"
    r = run_binary(d, "x", "TECH_STATE", lab, f"last event <= {int(cap)} h before anchor", primary=1 if cap == 720.0 else 0, extra_note=("primary H6" if cap == 720.0 else "exploratory cap 7d"), activity_col="n_events")
    if r:
        print(f"TECH_STATE {lab} cap={cap}: cases={r['n_case']} ctrl={r['n_ctrl']} case%={r['case_share']*100:.1f} ctrl%={r['ctrl_share']*100:.1f} OR={fmt(r['or'],2)} [{fmt(r['lo'],2)},{fmt(r['hi'],2)}] p={fmt(r['p'],3)} inf={r['n_inform']}")
    if cap == 720.0:
        results[("TECH_STATE", "last", lab)] = (dict(family="TECH_STATE", window="last", feature=lab, primary="H6"), r)
# OS and device class (exploratory)
d = lm[(lm.last_age_h <= 720.0) & lm.last_os_ver.notna()].copy()
d["n_events"] = d.n_events_before
d["os_major"] = d.last_os_ver.str.extract(r"iOS (\d+)")[0].astype(float)
for lab, fn in [("os_ios27_vs_other", lambda z: (z.os_major >= 27).astype(int)), ("os_ios18_or_older_vs_other", lambda z: (z.os_major <= 18).astype(int)),
                ("device_iphone_vs_ipad", lambda z: (z.last_dev_cat == "mobile").astype(int))]:
    dd = d.copy()
    dd["x"] = fn(dd)
    r = run_binary(dd, "x", "TECH_STATE", lab, "last event <= 720 h before anchor", 0, "exploratory", activity_col="n_events")
    if r:
        print(f"TECH_STATE {lab}: cases={r['n_case']} ctrl={r['n_ctrl']} case%={r['case_share']*100:.1f} ctrl%={r['ctrl_share']*100:.1f} OR={fmt(r['or'],2)} [{fmt(r['lo'],2)},{fmt(r['hi'],2)}] p={fmt(r['p'],3)} inf={r['n_inform']}")

# ---------------------------------------------------------------------------------------------------- MULTIDEV
d0 = lm.copy()
d0["n_events"] = d0.n_events_before
for lab, fn in [("pseudo_ids_before_anchor>=2", lambda z: (z.n_pseudo_before >= 2).astype(int)), ("device_models_before_anchor>=2", lambda z: (z.n_models_before >= 2).astype(int)),
                ("device_rows_created_before_anchor>=2", lambda z: (z.n_dev_rows_before >= 2).astype(int))]:
    dd = d0.copy()
    dd["x"] = fn(dd)
    r = run_binary(dd, "x", "MULTIDEV", lab, "21/08 to anchor (GA4) / lifetime (device table)", 0, "exploratory", activity_col="n_events")
    if r:
        print(f"MULTIDEV {lab}: cases={r['n_case']} ctrl={r['n_ctrl']} case%={r['case_share']*100:.1f} ctrl%={r['ctrl_share']*100:.1f} OR={fmt(r['or'],2)} [{fmt(r['lo'],2)},{fmt(r['hi'],2)}] p={fmt(r['p'],3)} inf={r['n_inform']}")

# ---------------------------------------------------------------------------------------------------- replication grid (primary tests + any test with nominal p<0.10)
repl_rows = []
cand = []
for key, (sp, r) in results.items():
    if r is None:
        continue
    if sp.get("primary") or (r["p"] == r["p"] and r["p"] < 0.10):
        cand.append((key, sp, r))
print("replication candidates:", len(cand))
for key, sp, r in cand:
    fam, win, feat = key
    for sname, sfn in SUBSETS.items():
        if sname == "all":
            continue
        if fam == "TECH_STATE" and win == "last":
            dd = lm[(lm.last_age_h <= 720.0) & lm.last_app_ver.isin(["2.1.4", "2.1.5"])].copy()
            dd["x"] = (dd.last_app_ver == "2.1.4").astype(int)
            dd["n_events"] = dd.n_events_before
        elif fam == "TECH_STATE" or fam == "MULTIDEV":
            continue
        else:
            dd = member_frame(win)
            fn = sp["fn"] or ANY(sp["col"])
            dd["x"] = fn(dd)
        dd = sfn(dd)
        rr = run_binary(dd, "x", "REPL_" + fam, feat, win, 0, f"replication of {r['tid']}", subset_name=sname, test_adj=False)
        if rr:
            repl_rows.append(dict(base_test=r["tid"], family=fam, window=win, feature=feat, subset=sname, n_case=rr["n_case"], n_ctrl=rr["n_ctrl"], n_inform=rr["n_inform"],
                                  case_share=rr["case_share"], ctrl_share=rr["ctrl_share"], OR=rr["or"], lo=rr["lo"], hi=rr["hi"], p=rr["p"]))
    # window-clip variant for period windows
    if win == "period":
        dd = member_frame("period_clip")
        fn = sp["fn"] or ANY(sp["col"])
        dd["x"] = fn(dd)
        rr = run_binary(dd, "x", "REPL_" + fam, feat, "period_clip", 0, f"replication of {r['tid']} (window clipped at 21/08, more strata)", subset_name="clip_at_coverage_start", test_adj=False)
        if rr:
            repl_rows.append(dict(base_test=r["tid"], family=fam, window="period_clip", feature=feat, subset="clip_at_coverage_start", n_case=rr["n_case"], n_ctrl=rr["n_ctrl"], n_inform=rr["n_inform"],
                                  case_share=rr["case_share"], ctrl_share=rr["ctrl_share"], OR=rr["or"], lo=rr["lo"], hi=rr["hi"], p=rr["p"]))
        # active-only (>=1 session in the window)
        d2 = member_frame("period")
        d2["x"] = (sp["fn"] or ANY(sp["col"]))(d2)
        d2 = d2[d2.n_sessions > 0]
        rr = run_binary(d2, "x", "REPL_" + fam, feat, win, 0, f"replication of {r['tid']} (members with >=1 session in window)", subset_name="active_members_only", test_adj=False)
        if rr:
            repl_rows.append(dict(base_test=r["tid"], family=fam, window=win, feature=feat, subset="active_members_only", n_case=rr["n_case"], n_ctrl=rr["n_ctrl"], n_inform=rr["n_inform"],
                                  case_share=rr["case_share"], ctrl_share=rr["ctrl_share"], OR=rr["or"], lo=rr["lo"], hi=rr["hi"], p=rr["p"]))

rep = pd.DataFrame(repl_rows)
rep.to_csv(TAB / "cc_replications.csv", index=False)
L.save()
print("ledger rows:", len(L.rows), "replication rows:", len(rep))
