"""02_tests.py - runs every pre-specified and exploratory test of module content_features, logs all of them to tests_ledger.csv.
Run: python -X utf8 -I code/02_tests.py      (needs features.parquet from 01_build_features.py)
Ledger rows: main tests (family), adjusted-for-volume (family|adjvol), confounder-adjusted (family|adjconf, post-hoc candidates only), replications (family|rep).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys, json, math, time
sys.path.insert(0, str(Path(__file__).resolve().parent))
import stats_lib as sl
import featurekit as fk
import numpy as np
import pandas as pd
from pathlib import Path

OUT = paths.OUT / "content_features"
OUT.mkdir(parents=True, exist_ok=True)
A = pd.read_parquet(OUT / "features.parquet")
A["lten"] = np.log1p(A.tenure_d.clip(lower=0))
A["vol_ga7"] = np.log1p(A.ga_events7)
A["case_day"] = A.groupby("case_id").t.transform("max").dt.strftime("%Y-%m-%d")

POP = {"DB": A, "GA14": A[A.ga_ok14], "GA7": A[A.ga_ok7]}
VOL = {"DB": "vol_db", "GA14": "vol_ga", "GA7": "vol_ga7"}
VOLRAW = {"DB": "db_pics_touched30", "GA14": "ga_events14", "GA7": "ga_events7"}

R = []


def add(name, family, kind, tf, pop, window, primary=0, extra_adj=None, hist=False):
    R.append(dict(name=name, family=family, kind=kind, tf=tf, pop=pop, window=window, primary=primary, extra_adj=extra_adj or [], hist=hist))


H1, H2, CM, FU, PK, CS, H5, GF, CI = "H1_exhaustion", "H2_breadth_narrow", "content_mix", "feature_use", "perks", "community_social", "H5_favourite", "gifts_gems", "context_intensity"
# ---- H1 exhaustion (history since 16/07)
add("exh_top_share", H1, "num", "raw", "DB", "hist16jul-t", 1, hist=True)
add("exh_top_remaining_log", H1, "num", "raw", "DB", "hist16jul-t", hist=True)
add("exh_top2_share", H1, "num", "raw", "DB", "hist16jul-t", hist=True)
add("exh_lib_share", H1, "num", "raw", "DB", "hist16jul-t", hist=True)
add("new_prem_since_last", H1, "num", "log1p", "DB", "since last action", hist=True)
add("new_prem_uptake30", H1, "num", "raw", "DB", "30d")
add("new_prem_uptake30_n", H1, "num", "log1p", "DB", "30d")
# ---- H2 narrow use
add("ga_breadth14", H2, "num", "raw", "GA14", "GA14d", 1)
add("ga_breadth_passive14", H2, "num", "raw", "GA14", "GA14d")
add("ga_breadth7", H2, "num", "raw", "GA7", "GA7d")
add("ga_single_family14", H2, "bin", "raw", "GA14", "GA14d")
add("db_cat_top_share30", H2, "num", "raw", "DB", "DB30d", 1)
add("db_n_cats30", H2, "num", "log1p", "DB", "DB30d")
add("db_cat_entropy30", H2, "num", "raw", "DB", "DB30d")
add("db_cat_hhi30", H2, "num", "raw", "DB", "DB30d")
add("db_n_colls30", H2, "num", "log1p", "DB", "DB30d")
# ---- content mix
for nm in ["db_premium_share30", "db_new30_share", "db_new7_share", "db_old30_share", "db_age_med30", "db_repeat_share30", "db_complete_ratio30", "db_hard_share30",
           "db_easy_share30", "db_pos_share30", "db_neu_share30"]:
    add(nm, CM, "num", "raw", "DB", "DB30d")
for nm in ["fm_premium_share14", "fm_completed_share14", "fm_published_share14", "fm_music_share14", "fm_peek_active_share14", "fm_min_per_session14"]:
    add(nm, CM, "num", "raw", "GA14", "GA14d")
# ---- feature use (GA 14 d)
for nm in ["n_fm14", "fm_minutes14", "fm_completed14", "n_cbn14", "n_blank14", "n_peek14", "n_myzone14", "n_disc14", "n_banner_click14", "n_search14", "n_collection14",
           "n_music_play14", "n_ambient14", "micro_tool_use14", "micro_color_pick14", "micro_zoom14", "micro_undo14", "micro_peek14", "micro_cbn_cells14"]:
    add(nm, FU, "num", "log1p", "GA14", "GA14d")
for nm in ["u_mood_adopter_flag", "u_ambient_flag", "anyfam_free_mode14", "anyfam_color_by_number14", "anyfam_blank_canvas14", "anyfam_color_peek14", "anyfam_myzone14",
           "anyfam_discovery14", "anyfam_audio14"]:
    add(nm, FU, "bin", "raw", "GA14", "GA14d")
# ---- perks
add("perk_none_since_sub", PK, "bin", "raw", "DB", "since sub (>=16jul)->t", 1, hist=True)
add("perk_prem_n_since_sub", PK, "num", "log1p", "DB", "since sub (>=16jul)->t", hist=True)
for nm in ["perk_blank14", "perk_palette_edit14", "perk_ga_any14", "perk_ga_adv14"]:
    add(nm, PK, "bin", "raw", "GA14", "GA14d")
add("perk_ga_ntypes14", PK, "num", "raw", "GA14", "GA14d")
# ---- community / social
add("comm_active30", CS, "bin", "raw", "DB", "DB30d", 1)
for nm in ["comm_n30", "comm_posts30", "comm_likes_given30", "comm_comments30", "comm_follows30", "comm_pins30", "comm_followers_gained30", "comm_likes_received30", "comm_notifs30",
           "comm_posts_ever"]:
    add(nm, CS, "num", "log1p", "DB", "DB30d" if nm != "comm_posts_ever" else "ever<t")
for nm in ["comm_post_or_comment30", "comm_likes_given_any30", "comm_received_any30"]:
    add(nm, CS, "bin", "raw", "DB", "DB30d")
add("n_commact14", CS, "num", "log1p", "GA14", "GA14d")
add("n_comm_passive14", CS, "num", "log1p", "GA14", "GA14d")
add("anyfam_community14", CS, "bin", "raw", "GA14", "GA14d")
# ---- H5 favourite
add("fav_mismatch_top", H5, "bin", "raw", "DB", "hist16jul-t", 1, extra_adj=["fav_n_declared"], hist=True)
add("fav_share_in_declared", H5, "num", "raw", "DB", "hist16jul-t", 0, extra_adj=["fav_n_declared"], hist=True)
add("fav_mismatch_top30", H5, "bin", "raw", "DB", "DB30d", 0, extra_adj=["fav_n_declared"])
add("fav_share_in_declared30", H5, "num", "raw", "DB", "DB30d", 0, extra_adj=["fav_n_declared"])
# ---- gifts / gems
for nm in ["gift_granted14", "gift_acked14", "gift_editors14", "gift_onboarding14", "gift_weekly14"]:
    add(nm, GF, "num", "log1p", "DB", "DB14d")
add("gift_claim_rate14", GF, "num", "raw", "DB", "DB14d")
add("n_gift_impr14", GF, "num", "log1p", "GA14", "GA14d")
add("n_gift_click14", GF, "num", "log1p", "GA14", "GA14d")
add("gem_premium_grants30", GF, "num", "log1p", "DB", "DB30d")
# ---- context intensity (no volume adjustment)
for nm, tf, pop in [("db_pics_touched30", "log1p", "DB"), ("db_active_days30", "log1p", "DB"), ("db_gap_h30cap", "raw", "DB"), ("db_pics_completed30", "log1p", "DB"),
                    ("exh_n_hist", "log1p", "DB"), ("ga_events14", "log1p", "GA14"), ("ga_sessions14", "log1p", "GA14"), ("ga_days14", "raw", "GA14"),
                    ("ga_eng_min14", "log1p", "GA14"), ("ga_gap_h14", "raw", "GA14")]:
    add(nm, CI, "num", tf, pop, "DB30d" if pop == "DB" else "GA14d")
add("db_any_pic30", CI, "bin", "raw", "DB", "DB30d")
add("ga_active14", CI, "bin", "raw", "GA14", "GA14d")

PRIMARY_LABEL = {"exh_top_share": "P1", "ga_breadth14": "P2", "db_cat_top_share30": "P3", "perk_none_since_sub": "P4", "comm_active30": "P5", "fav_mismatch_top": "P6"}

rows = []
cnt = [0]


def log(res, entry, family, population, note="", primary=0, test_id=None):
    cnt[0] += 1
    tid = test_id or f"T{cnt[0]:03d}"
    rows.append(dict(test_id=tid, family=family, population=population, feature=entry["name"] if isinstance(entry, dict) else entry, window=entry["window"] if isinstance(entry, dict) else "",
                     n_case=res["n_case"], n_control=res["n_control"], case_value=res["case_value"], control_value=res["control_value"], effect=res["effect"], ci_lo=res["lo"], ci_hi=res["hi"],
                     p=res["p"], q_bh=np.nan, direction=sl.direction_of(res, entry["kind"] if isinstance(entry, dict) else "num"), primary=primary,
                     note=note))
    return tid


def fmt_note(res, entry, extra=""):
    parts = []
    if entry["kind"] == "num":
        parts.append(f"OR per 1 SD of {entry['tf']}({entry['name']})")
        if res["p_perm"] == res["p_perm"]:
            parts.append(f"p_perm={res['p_perm']:.4f}")
        if res["p_wilcoxon"] == res["p_wilcoxon"]:
            parts.append(f"p_wilcoxon={res['p_wilcoxon']:.4f}")
        if res["mean_diff"] == res["mean_diff"]:
            parts.append(f"mean_diff(transformed)={res['mean_diff']:.4g}")
    else:
        parts.append("MH OR exposed(>0) vs not")
        if res["n_inform"] == res["n_inform"]:
            parts.append(f"informative_strata={res['n_inform']}")
    if res["note"]:
        parts.append(res["note"].strip())
    if extra:
        parts.append(extra)
    return "; ".join(parts)


t0 = time.time()
main_ids = {}
# --------------------------------------------------------------- 1) main tests
for e in R:
    dfp = POP[e["pop"]]
    res = sl.analyse_retry(dfp, e["name"], e["kind"], e["tf"], seed=7)
    lab = PRIMARY_LABEL.get(e["name"], "")
    tid = log(res, e, e["family"], e["pop"], fmt_note(res, e, f"hypothesis {lab}" if lab else "exploratory"), primary=e["primary"])
    main_ids[e["name"]] = tid
print("main tests done", len(rows), round(time.time() - t0, 1), "s")

# --------------------------------------------------------------- 2) volume-adjusted for every non-context feature
for e in R:
    if e["family"] == CI:
        continue
    dfp = POP[e["pop"]]
    adj = [VOL[e["pop"]]] + e["extra_adj"]
    res = sl.analyse_retry(dfp, e["name"], e["kind"], e["tf"], adjust=adj, perm=False)
    lab = PRIMARY_LABEL.get(e["name"], "")
    pr = 1 if e["name"] == "ga_breadth14" else 0   # P2-adj is a pre-specified primary
    log(res, e, e["family"] + "|adjvol", e["pop"], f"adjusted for {','.join(adj)}; main={main_ids[e['name']]}" + (f"; hypothesis {lab}-adj" if lab else ""), primary=pr, test_id=main_ids[e["name"]] + "_adjvol")
print("adjvol done", len(rows), round(time.time() - t0, 1), "s")

# --------------------------------------------------------------- BH within family for main + adjvol so far
led = pd.DataFrame(rows)
for fam, g in led.groupby("family"):
    led.loc[g.index, "q_bh"] = fk.bh_fdr(g.p.values)
rows = led.to_dict("records")


def qmap():
    return {r["feature"]: r["q_bh"] for r in rows if r["test_id"] == main_ids.get(r["feature"])}


qm = qmap()
cand = [e for e in R if e["family"] != CI and (e["primary"] == 1 or (qm.get(e["name"], 1) == qm.get(e["name"], 1) and qm.get(e["name"], 1) < 0.10))]
print("replication candidates:", [e["name"] for e in cand])


# --------------------------------------------------------------- 3) replications + confounder models for candidates
def subsets(dfp, pop, hist, ga):
    S = {}
    S["R1:pre15sep"] = dfp[dfp.split_time == "pre15sep"]
    S["R1:post15sep"] = dfp[dfp.split_time == "post15sep"]
    S["R2:short_cycle(monthly+weekly)"] = dfp[dfp.plan.isin(["monthly", "weekly"])]
    S["R2:yearly_family"] = dfp[dfp.plan.isin(["yearly", "yearly_offer"])]
    S["R3:first_period"] = dfp[dfp.is_first_period]
    S["R3:later_period"] = dfp[~dfp.is_first_period]
    thr = dfp[VOLRAW[pop]].quantile(0.95)
    S["R4:drop_top5pct_volume"] = dfp[dfp[VOLRAW[pop]] < thr]
    S["R5:tol1_controls_only"] = dfp[(dfp.role == "case") | (dfp.tol_mult == 1)]
    early = dfp[(dfp.role == "case") & (dfp.anchor_elapsed_h < 24)].case_id.unique()
    S["R7:drop_cases_elapsed_lt24h"] = dfp[~dfp.case_id.isin(early)]
    d2223 = dfp[(dfp.role == "case") & (dfp.case_day.isin(["2026-09-22", "2026-09-23"]))].case_id.unique()
    S["R9:drop_22_23sep"] = dfp[~dfp.case_id.isin(d2223)]
    if hist:
        S["R6:acct_created_after_16jul"] = dfp[dfp.acct_new == 1]
    if ga:
        S["R8:drop_users_never_in_GA4"] = dfp[dfp.ga_never == 0]
    return S


for e in cand:
    dfp = POP[e["pop"]]
    ga = e["pop"] != "DB"
    S = subsets(dfp, e["pop"], e["hist"], ga)
    mid = main_ids[e["name"]]
    for sname, sd in S.items():
        res = sl.analyse_retry(sd, e["name"], e["kind"], e["tf"], seed=11, n_perm=2000)
        log(res, e, e["family"] + "|rep", f"{e['pop']}:{sname}", fmt_note(res, e, f"replication of {mid}"), primary=0, test_id=f"{mid}_{sname.split(':')[0]}{'' if sname.split(':')[0] not in ('R1','R2','R3') else '_' + sname.split(':')[1]}")
    # confounder-adjusted (device, US, tenure, volume)
    adj = [VOL[e["pop"]], "tablet", "country_us", "lten"] + e["extra_adj"]
    res = sl.analyse_retry(dfp, e["name"], e["kind"], e["tf"], adjust=adj, perm=False)
    log(res, e, e["family"] + "|adjconf", e["pop"], f"adjusted for {','.join(adj)}; main={mid}", primary=0, test_id=mid + "_adjconf")
print("replications done", len(rows), round(time.time() - t0, 1), "s")

led = pd.DataFrame(rows)
for fam, g in led.groupby("family"):
    led.loc[g.index, "q_bh"] = fk.bh_fdr(g.p.values)
# BH over the pre-specified primary set (main rows only) -> note
pm = led[(led.primary == 1) & (~led.family.str.contains(r"\|"))]
qp = dict(zip(pm.test_id, fk.bh_fdr(pm.p.values)))
led["note"] = [n + (f"; q_primary_set={qp[t]:.4f}" if t in qp else "") for n, t in zip(led.note, led.test_id)]
led = led[sl.LEDGER_COLS]
led.to_csv(OUT / "tests_ledger.csv", index=False, encoding="utf-8")
json.dump(main_ids, open(OUT / "main_test_ids.json", "w"), indent=1)
print("ledger rows", len(led), "main", int((~led.family.str.contains(r"\|")).sum()))
print(led[led.primary == 1][["test_id", "family", "feature", "n_case", "n_control", "case_value", "control_value", "effect", "ci_lo", "ci_hi", "p", "q_bh"]].round(4).to_string())
