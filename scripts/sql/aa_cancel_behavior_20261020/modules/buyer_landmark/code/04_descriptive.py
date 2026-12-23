"""04_descriptive.py -- timing ladder, Kaplan-Meier tables, 'paid and never used', early cancellers' later usage, buyers without user link.
Run: python -X utf8 modules/buyer_landmark/code/04_descriptive.py   Outputs: km_tables.csv, timing_ladder.csv, never_used.csv, early_cancel_usage.csv, nolink_summary.csv, descriptive_log.txt
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys, warnings
warnings.simplefilter("ignore")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np, pandas as pd
from lifelines import KaplanMeierFitter
from lifelines.statistics import multivariate_logrank_test, logrank_test
import lm_lib as ll, lm_features as lf

pd.set_option("display.width", 250); pd.set_option("display.max_columns", 50); pd.set_option("display.max_rows", 300)
F = lf.load()
log = []
def P(s=""):
    print(s); log.append(str(s))

# --------------------------------------------------------------------- timing ladder (events by time bin, with at-risk)
bins = [(0, 0.1, "0-6 min"), (0.1, 1, "6-60 min"), (1, 6, "1-6 h"), (6, 24, "6-24 h"), (24, 72, "1-3 d"), (72, 168, "3-7 d"), (168, 336, "7-14 d"), (336, 720, "14-30 d")]
rows = []
for grp, G in [("all", F)] + [(g, F[F.plan_grp == g]) for g in ["monthly", "yearly", "yearly_offer"]]:
    for lo, hi, name in bins:
        at = G[(G.off_h.isna() | (G.off_h > lo)) & (G.fu_h > lo)]
        ev = at[(at.off_h > lo) & (at.off_h <= hi)]
        # censored inside the bin (followed < hi) are counted in at-risk; hazard uses person-time
        pt = np.clip(np.minimum(np.where(at.event == 1, at.off_h, at.fu_h), hi) - lo, 0, None).sum()
        rows.append(dict(plan=grp, bin=name, lo_h=lo, hi_h=hi, at_risk_start=len(at), events=len(ev), person_hours=round(float(pt), 1), hazard_per_100_buyer_days=round(100 * 24 * len(ev) / pt, 3) if pt > 0 else np.nan))
T = pd.DataFrame(rows)
T.to_csv(ll.OUT / "timing_ladder.csv", index=False)
P("== timing ladder (all plans)")
P(T[T.plan == "all"].to_string(index=False))
P("share of all index-period turn-offs: " + ", ".join(f"{b[2]}: {int(T[(T.plan=='all')&(T.bin==b[2])].events.iloc[0])}" for b in bins))

# --------------------------------------------------------------------- KM cumulative off
def km_rows(df, seg, level, times=(1, 6, 24, 72, 168, 336, 504, 720), t0=0.0):
    d = df[df.fu_h > t0].copy()
    tt = np.where(d.event == 1, d.off_h, d.fu_h)
    tt = np.minimum(tt, ll.CAP_H) - t0
    ev = ((d.event == 1) & (d.off_h <= ll.CAP_H)).astype(int)
    m = KaplanMeierFitter().fit(tt, ev)
    out = []
    ci = m.confidence_interval_
    for t in times:
        tr = t - t0
        if tr <= 0:
            continue
        nar = int((tt >= tr).sum())
        if nar < 5:
            continue
        s = float(m.predict(tr))
        lo = float(1 - ci.iloc[:, 1].asof(tr)); hi = float(1 - ci.iloc[:, 0].asof(tr))
        out.append(dict(segment=seg, level=level, t_h_from_landmark=tr, landmark_h=t0, n_total=len(d), n_at_risk=nar, cum_off=1 - s, ci_lo=lo, ci_hi=hi))
    return out

km = []
km += km_rows(F, "all", "all")
for g in ["monthly", "yearly", "yearly_offer"]:
    km += km_rows(F[F.plan_grp == g], "plan_grp", g)
for g, d in F.groupby("gate_grp"):
    if len(d) >= 15:
        km += km_rows(d, "gate_grp", g)
for g, d in F.groupby("hrs_inst_bucket"):
    km += km_rows(d, "hrs_inst_bucket", str(g))
for g, d in F.groupby(F.pre24_pw_views >= 3):
    km += km_rows(d, "pre24_pw_ge3", str(bool(g)))
for g, d in F.groupby("storefront_grp"):
    km += km_rows(d, "storefront_grp", g)
# landmark 24h: used after paying
S24 = ll.landmark_tte(F, 24)
S24["used24_color"] = S24.post24h_color_any_bin
S24["launch24"] = S24.post24h_launch_bin
S24["min_q"] = pd.qcut(S24.post24h_col_min.rank(method="first"), 3, labels=["low", "mid", "high"])
for seg, col in [("L24_color_after_paying", "used24_color"), ("L24_reopened_app", "launch24"), ("L24_col_min_tertile", "min_q")]:
    for g, d in S24.groupby(col):
        tt = d.dur.values
        ev = d.ev.values
        m = KaplanMeierFitter().fit(tt, ev)
        ci = m.confidence_interval_
        for t in (24, 144, 312, 696):   # hours after the 24h landmark: 1 d, 6 d, 13 d, 29 d  -> absolute 48h, 7d, 14d, 30d
            if (tt >= t).sum() < 5:
                continue
            km.append(dict(segment=seg, level=str(g), t_h_from_landmark=t, landmark_h=24, n_total=len(d), n_at_risk=int((tt >= t).sum()), cum_off=1 - float(m.predict(t)),
                           ci_lo=float(1 - ci.iloc[:, 1].asof(t)), ci_hi=float(1 - ci.iloc[:, 0].asof(t))))
KM = pd.DataFrame(km)
KM.to_csv(ll.OUT / "km_tables.csv", index=False)
P("\n== KM cumulative off, selected")
P(KM[KM.segment.isin(["all", "plan_grp"])].round(3).to_string(index=False))

# log-rank tests
lr = []
for seg, col in [("plan_grp", "plan_grp"), ("gate_grp", "gate_grp"), ("hrs_inst_bucket", "hrs_inst_bucket"), ("storefront_grp", "storefront_grp")]:
    d = F[F[col].notna()].copy()
    d["t"] = np.minimum(np.where(d.event == 1, d.off_h, d.fu_h), ll.CAP_H)
    d["e"] = ((d.event == 1) & (d.off_h <= ll.CAP_H)).astype(int)
    r = multivariate_logrank_test(d.t, d[col].astype(str), d.e)
    lr.append((seg, "T0", r.test_statistic, r.p_value))
for seg, col in [("L24_color_after_paying", "used24_color"), ("L24_reopened_app", "launch24")]:
    r = multivariate_logrank_test(S24.dur, S24[col], S24.ev)
    lr.append((seg, "24h landmark", r.test_statistic, r.p_value))
P("\nlog-rank: " + "; ".join(f"{a} ({b}): chi2={c:.2f}, p={p:.3g}" for a, b, c, p in lr))
pd.DataFrame(lr, columns=["segment", "clock", "chi2", "p"]).to_csv(ll.OUT / "logrank_tests.csv", index=False)

# --------------------------------------------------------------------- paid and never used
nu = []
for L_, w in [(24, "post24h_"), (168, "post7d_")]:
    for tier, col in [("any event", "n_any"), ("user-driven event", "n_active"), ("colouring started", "color_any"), ("app (re)opened", "n_launch")]:
        none = F[F[w + col] == 0]
        # landmark-safe outcome: turn-off AFTER the landmark L_, censored at 30 d, among those still ON at L_
        sub = ll.landmark_tte(none, L_)
        allsub = ll.landmark_tte(F, L_)
        m_all = KaplanMeierFitter().fit(allsub.dur, allsub.ev)
        horizon = 336 - L_ if L_ == 24 else 336 - L_
        nu.append(dict(window=f"(60s,{L_}h]", tier=tier, n_none=len(none), share_none=round(len(none) / len(F), 4), turned_off_ever=int(none.event.sum()), off_before_landmark=int((none.off_h <= L_).sum()),
                       n_on_at_landmark=len(sub), off_after_landmark=int(sub.ev.sum()),
                       off_rate_after_landmark=round(sub.ev.sum() / max(len(sub), 1), 3) if len(sub) else np.nan,
                       all_buyers_off_rate_after_landmark=round(allsub.ev.sum() / len(allsub), 3),
                       share_of_all_turnoffs=round(int(none.event.sum()) / int(F.event.sum()), 3)))
NU = pd.DataFrame(nu)
NU.to_csv(ll.OUT / "never_used.csv", index=False)
P("\n== paid and never used")
P(NU.to_string(index=False))
# plan mix and gate of never-used (colour, 24h)
nz = F[F.post24h_color_any == 0]
P("never-colour-24h by plan: " + str(nz.plan_grp.value_counts().to_dict()) + "; by gate: " + str(nz.gate_grp.value_counts().to_dict()) + "; in_app_buy: " + str(nz.in_app_buy.value_counts().to_dict()))
P("never-colour-24h: has_ga=" + str(nz.has_ga.value_counts().to_dict()) + "; hrs_inst median=" + str(round(nz.hrs_inst.median(), 1)))

# --------------------------------------------------------------------- early cancellers: usage after buying and after the turn-off (post-hoc, descriptive only)
F["col_min_1h_7d"] = (F.post7d_col_min - F.post1h_col_min).clip(lower=0)
F["active_1h_7d"] = (F.post7d_n_active - F.post1h_n_active).clip(lower=0)
F["launch_1h_7d"] = (F.post7d_n_launch - F.post1h_n_launch).clip(lower=0)
F["col_min_1h_24h"] = (F.post24h_col_min - F.post1h_col_min).clip(lower=0)
grp = np.where(F.off_h <= 1, "off<=1h", np.where(F.off_h <= 24, "off 1-24h", np.where(F.off_h.notna(), "off >24h (any time later)", "still ON")))
F["grp"] = grp
rows = []
for g, d in F.groupby("grp"):
    d7 = d[d.fu_h >= 168]  # usage window (1h,7d] needs follow-up (GA4 usage window itself is fine) -> restrict to equal observation for fairness
    rows.append(dict(group=g, n=len(d), n_fu7d=len(d7),
                     col_min_first_1h_median=round(d.post1h_col_min.median(), 1), col_min_1h_24h_median=round(d.col_min_1h_24h.median(), 1),
                     col_min_1h_7d_median=round(d.col_min_1h_7d.median(), 1) if "col_min_1h_7d" in d else np.nan,
                     share_active_1h_7d=round((d.active_1h_7d > 0).mean(), 3), share_colour_1h_7d=round((d.col_min_1h_7d > 0).mean(), 3),
                     share_reopen_1h_7d=round((d.launch_1h_7d > 0).mean(), 3)))
EC = pd.DataFrame(rows)
EC.to_csv(ll.OUT / "early_cancel_usage.csv", index=False)
P("\n== usage by turn-off group (post-hoc descriptive; groups defined by the outcome -> NOT a predictor analysis)")
P(EC.to_string(index=False))

# activity around the turn-off itself (24 h before vs 24 h after), from GA4 (GA coverage ok)
import featurekit as fk
con = fk.connect()
c = F[F.event == 1][["otx", "uid", "T0", "off_time_idx"]].copy()
c["uid"] = c.uid.astype(int)
con.register("cc", c)
a = con.execute("""SELECT c.otx, g.ts, g.event_name, epoch(g.ts)-epoch(c.off_time_idx) AS ds FROM ga_clean g JOIN cc c ON c.uid=g.uid
                   WHERE g.ts BETWEEN c.off_time_idx - INTERVAL 24 HOUR AND c.off_time_idx + INTERVAL 24 HOUR""").df()
act = a[~a.event_name.isin(["screen_view", "user_engagement", "session_start", "first_open", "app_update", "os_update"]) & (a.event_name != "noti_permission")]
act = act[~act.event_name.isin(["home_banner_view", "home_scr_view", "community_post_impression", "community_post_view", "splash_scr_view", "paywall_scr_view", "paywall_exit_click",
                                "paywall_intro_offer_shown", "popup_view", "picture_gift_impression", "color_peek_floating_view"])]
pre = act[act.ds < -60].groupby("otx").size().reindex(c.otx).fillna(0)
post = act[act.ds > 60].groupby("otx").size().reindex(c.otx).fillna(0)
c["pre24_events"] = pre.values; c["post24_events"] = post.values
c["off_h"] = (c.off_time_idx - c.T0).dt.total_seconds() / 3600
c["bucket"] = pd.cut(c.off_h, [0, 1, 24, 168, 1e5], labels=["<=1h", "1-24h", "1-7d", ">7d"])
rows = []
for b, d in c.groupby("bucket"):
    rows.append(dict(off_bucket=str(b), n=len(d), median_user_events_24h_before=d.pre24_events.median(), median_user_events_24h_after=d.post24_events.median(),
                     share_active_24h_before=round((d.pre24_events > 0).mean(), 3), share_active_24h_after=round((d.post24_events > 0).mean(), 3)))
AR = pd.DataFrame(rows)
AR.to_csv(ll.OUT / "activity_around_turnoff.csv", index=False)
P("\n== user-driven events in the 24 h before vs after the turn-off (GA4, +-60 s excluded)")
P(AR.to_string(index=False))

# --------------------------------------------------------------------- buyers without a user link
nl = pd.read_parquet(ll.OUT / "base_nolink.parquet")
nlw = nl[nl.new_in_window == True].copy()
nlw["off"] = nlw.off_h.notna().astype(int)
rows = []
for g, d in nlw.groupby("plan_first"):
    rows.append(dict(plan=g, n=len(d), turned_off=int(d.off.sum()), median_hours_since_purchase=round(float(d.obs_idx_h.median()), 1), min_h=round(float(d.obs_idx_h.min()), 1),
                     max_h=round(float(d.obs_idx_h.max()), 1), off_hours=";".join(f"{x:.1f}" for x in d.off_h.dropna())))
NL = pd.DataFrame(rows)
NL.to_csv(ll.OUT / "nolink_summary.csv", index=False)
P("\n== buyers without user link (new in window)")
P(NL.to_string(index=False))
# comparison with linked yearly_offer buyers in the same purchase period
per = (nlw.T0.min(), nlw.T0.max())
cmp = F[(F.plan_first == "yearly_offer") & (F.T0 >= per[0])]
P(f"no-link period {per[0]}..{per[1]}; linked yearly_offer buyers in the same period: n={len(cmp)}, turned off={int(cmp.event.sum())} ({cmp.event.mean():.3f}); no-link yearly_offer: n={int((nlw.plan_first=='yearly_offer').sum())}, off={int(nlw[nlw.plan_first=='yearly_offer'].off.sum())}")
P("no-link hours since purchase (all): median %.1f" % nlw.obs_idx_h.median())
(ll.OUT / "descriptive_log.txt").write_text("\n".join(log), encoding="utf-8")
