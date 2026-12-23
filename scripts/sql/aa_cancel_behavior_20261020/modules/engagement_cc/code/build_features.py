"""build_features.py — engagement_cc: anchor-level engagement features (strictly <= anchor_time).
Run:  python -X utf8 -I build_features.py      Output: ../feat.parquet, ../coverage_report.csv, ../feat_meta.json
Definitions: see ../plan.md section 2.  All times UTC.  Windows (t-g-L, t-g]  (g = lag).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys, json, math
import numpy as np, pandas as pd
from pathlib import Path
import featurekit as fk

OUT = paths.OUT / "engagement_cc"
OUT.mkdir(parents=True, exist_ok=True)
H = 3_600_000_000_000          # ns per hour
GA0 = np.datetime64(fk.GA_START, "ns").astype("int64")
DB0 = np.datetime64(pd.Timestamp("2026-07-16 00:00:00"), "ns").astype("int64")   # first day of normal DB action logging (gap 24/04-15/07)
DUR_CAP = 7200.0

con = fk.connect()

# ----------------------------------------------------------------------------- anchors (+ design columns)
A = con.execute("""
  select a.*, c.tol_mult, c.ctrl_period_source, c.ctrl_turned_off_later, s.opd as sub_opd, u.created_at as acct_created, u.country as country
  from anchors a
  left join controls c on c.case_id=a.case_id and c.ctrl_otx=a.otx and a.role='control'
  left join subs s on s.otx=a.otx
  left join user_dim u on u.uid=a.uid
  order by a.case_id, a.role desc, a.anchor_id""").df()
assert len(A) == 1499, len(A)
assert A.anchor_id.is_unique
A["t"] = A.anchor_time.astype("datetime64[ns]").astype("int64")
A["ps"] = A.period_start.astype("datetime64[ns]").astype("int64")
A["tenure_h"] = (A.anchor_time - A.sub_opd).dt.total_seconds() / 3600.0
A["acct_age_h"] = (A.anchor_time - A.acct_created).dt.total_seconds() / 3600.0
A["plan_family"] = np.where(A.plan.isin(["yearly", "yearly_offer"]), "yearly_family", A.plan)
A["case_time"] = A.groupby("case_id").anchor_time.transform("first")

# ----------------------------------------------------------------------------- GA4 events (iOS panel, debug removed)
ev = con.execute("""
  select uid, ts, event_name, p_ga_session_id as sess, try_cast(p_engagement_time_msec as double) as eng_ms,
         try_cast(p_duration_seconds as double) as dur, p_is_completed as comp
  from ga_clean where uid is not null and uid in (select distinct uid from anchors) order by uid, ts""").df()
ev["ts"] = ev.ts.astype("datetime64[ns]").astype("int64")
ev["is_eng"] = (ev.event_name == "user_engagement")
ev["is_scr"] = (ev.event_name == "screen_view")
ev["is_col"] = (ev.event_name == "color_fm_session_end")
ev["is_done"] = ev.is_col & ev.comp.isin(["true", "TRUE", "1", "True"])
ev["is_start"] = (ev.event_name == "session_start")
ev["eng_min"] = np.where(ev.is_eng, ev.eng_ms.fillna(0.0) / 60000.0, 0.0)
ev["col_min"] = np.where(ev.is_col, np.minimum(ev.dur.fillna(0.0), DUR_CAP) / 60.0, 0.0)
ev["sess_code"] = pd.factorize(ev.sess)[0]       # -1 for null
ev["day"] = (ev.ts // (24 * H)).astype("int64")
GAU = {}
for uid, g in ev.groupby("uid", sort=False):
    GAU[int(uid)] = dict(ts=g.ts.values, sess=g.sess_code.values, day=g.day.values, eng=g.eng_min.values, scr=g.is_scr.values, col=g.is_col.values,
                         done=g.is_done.values, colmin=g.col_min.values, start=g.is_start.values)
# any GA4 event at all (README variant, uses future info) / before anchor (past-only)
ga_first = ev.groupby("uid").ts.min().to_dict()
ga_any = set(ev.uid.astype(int).unique())
print("GA4 users with events (anchor users):", len(ga_any), "of", A.uid.nunique())

# ----------------------------------------------------------------------------- micro
mi = con.execute("""
  select coalesce(m.top_uid, um.uid) as uid, m.event_name, m.n, m.last_ts
  from ga_micro m left join user_map um on um.pseudo=m.pseudo
  where m.event_name in ('color_fm_tool_use','color_fm_action_undo_click')""").df()
mi = mi[mi.uid.notna()].copy()
mi["uid"] = mi.uid.astype(int)
mi["last"] = mi.last_ts.astype("datetime64[ns]").astype("int64")
mi = mi.sort_values(["uid", "last"])
MIU = {}
for uid, g in mi.groupby("uid", sort=False):
    MIU[int(uid)] = dict(last=g["last"].values, tool=np.where(g.event_name == "color_fm_tool_use", g.n, 0).astype(float), undo=np.where(g.event_name == "color_fm_action_undo_click", g.n, 0).astype(float))

# ----------------------------------------------------------------------------- DB actions
ac = con.execute("select uid, ts, status, picture_id from actions where uid in (select distinct uid from anchors) order by uid, ts").df()
ac["ts"] = ac.ts.astype("datetime64[ns]").astype("int64")
ac["pic"] = pd.factorize(ac.picture_id)[0]
ac["day"] = (ac.ts // (24 * H)).astype("int64")
DBU = {}
for uid, g in ac.groupby("uid", sort=False):
    DBU[int(uid)] = dict(ts=g.ts.values, st=(g.status.values == "started"), dn=(g.status.values == "completed"), pic=g.pic.values, day=g.day.values)
db_any = set(ac.uid.astype(int).unique())


def ga_win(U, lo, hi):
    """features of GA4 events with lo < ts <= hi (ns)"""
    if U is None:
        return dict(sess=0, days=0, eng=0.0, scr=0, col_n=0, col_done=0, col_min=0.0, col_dur_mean=np.nan, col_rate=np.nan, nev=0)
    ts = U["ts"]
    i0, i1 = np.searchsorted(ts, lo, side="right"), np.searchsorted(ts, hi, side="right")
    if i1 <= i0:
        return dict(sess=0, days=0, eng=0.0, scr=0, col_n=0, col_done=0, col_min=0.0, col_dur_mean=np.nan, col_rate=np.nan, nev=0)
    s = U["sess"][i0:i1]
    s = s[s >= 0]
    col_n = int(U["col"][i0:i1].sum())
    cm = float(U["colmin"][i0:i1].sum())
    done = int(U["done"][i0:i1].sum())
    return dict(sess=int(len(np.unique(s))), days=int(len(np.unique(U["day"][i0:i1]))), eng=float(U["eng"][i0:i1].sum()), scr=int(U["scr"][i0:i1].sum()),
                col_n=col_n, col_done=done, col_min=cm, col_dur_mean=(cm * 60.0 / col_n) if col_n else np.nan, col_rate=(done / col_n) if col_n else np.nan, nev=int(i1 - i0))


def micro_win(M, lo, hi, col_n):
    if M is None:
        tool = undo = 0.0
    else:
        i0, i1 = np.searchsorted(M["last"], lo, side="right"), np.searchsorted(M["last"], hi, side="right")
        tool, undo = float(M["tool"][i0:i1].sum()), float(M["undo"][i0:i1].sum())
    return dict(tool=tool, tool_per_col=(tool / col_n) if col_n else np.nan, undo_ratio=(undo / tool) if tool > 0 else np.nan)


def last_before(U, key, hi, lo_floor):
    """ts of the last event (flag array U[key] true, or any if key None) with lo_floor <= ts <= hi, else None"""
    if U is None:
        return None
    ts = U["ts"]
    i1 = np.searchsorted(ts, hi, side="right")
    if i1 == 0:
        return None
    if key is None:
        t_last = ts[i1 - 1]
        return t_last if t_last >= lo_floor else None
    idx = np.nonzero(U[key][:i1])[0]
    if len(idx) == 0:
        return None
    t_last = ts[idx[-1]]
    return t_last if t_last >= lo_floor else None


def db_win(D, lo, hi):
    if D is None:
        return dict(start=0, done=0, pics=0, days=0)
    ts = D["ts"]
    i0, i1 = np.searchsorted(ts, lo, side="right"), np.searchsorted(ts, hi, side="right")
    if i1 <= i0:
        return dict(start=0, done=0, pics=0, days=0)
    return dict(start=int(D["st"][i0:i1].sum()), done=int(D["dn"][i0:i1].sum()), pics=int(len(np.unique(D["pic"][i0:i1]))), days=int(len(np.unique(D["day"][i0:i1]))))


GA_WIN = {24: "w24", 72: "w72", 168: "w168", 336: "w336"}
DB_WIN = {24: "w24", 72: "w72", 168: "w168", 336: "w336", 720: "w720"}
LAGS = {0: "", 1: "_l1", 24: "_l24"}
GA_METRICS = ["sess", "days", "eng", "scr", "col_n", "col_done", "col_min", "col_dur_mean", "col_rate"]
rows = []
for r in A.itertuples(index=False):
    uid, t, ps = int(r.uid), int(r.t), int(r.ps)
    U, M, D = GAU.get(uid), MIU.get(uid), DBU.get(uid)
    out = dict(anchor_id=r.anchor_id)
    elapsed_h = (t - ps) / H
    # ---- GA4 windows
    for g, gs in LAGS.items():
        for L, ln in GA_WIN.items():
            ok = (t - (g + L) * H) >= GA0
            if not ok:
                continue
            w = ga_win(U, t - (g + L) * H, t - g * H)
            for k in GA_METRICS:
                out[f"g_{k}_{ln}{gs}"] = w[k]
            m = micro_win(M, t - (g + L) * H, t - g * H, w["col_n"])
            out[f"g_tool_{ln}{gs}"] = m["tool"]
            out[f"g_tool_per_col_{ln}{gs}"] = m["tool_per_col"]
            out[f"g_undo_ratio_{ln}{gs}"] = m["undo_ratio"]
            out[f"g_nev_{ln}{gs}"] = w["nev"]
    # ---- GA4 since period start (ps >= GA_START and elapsed >= 24h)
    if ps >= GA0 and elapsed_h >= 24:
        w = ga_win(U, ps, t)
        for k in GA_METRICS:
            out[f"g_{k}_ps"] = w[k]
        m = micro_win(M, ps, t, w["col_n"])
        out["g_tool_ps"], out["g_tool_per_col_ps"], out["g_undo_ratio_ps"] = m["tool"], m["tool_per_col"], m["undo_ratio"]
        out["g_cons_ps"] = w["days"] / max(1, math.ceil(elapsed_h / 24.0))
        out["g_rate_sess_ps"] = w["sess"] / max(elapsed_h / 24.0, 1.0)
    # ---- recency (capped at coverage start)
    cap_h = (t - GA0) / H
    for g, gs in LAGS.items():
        lt = last_before(U, None, t - g * H, GA0)
        out[f"g_hsl{gs}"] = cap_h if lt is None else (t - lt) / H
        out[f"g_hsl_cens{gs}"] = 1 if lt is None else 0
    for key, nm in (("col", "g_hsl_col"), ("start", "g_hsl_start")):
        lt = last_before(U, key, t, GA0)
        out[nm] = cap_h if lt is None else (t - lt) / H
        out[nm + "_cens"] = 1 if lt is None else 0
    # ---- trend & decay (need 14 d / 17 d coverage)
    if (t - 336 * H) >= GA0:
        s7 = ga_win(U, t - 168 * H, t)
        p7 = ga_win(U, t - 336 * H, t - 168 * H)
        out["g_trend_sess"] = math.log((s7["sess"] + 1.0) / (p7["sess"] + 1.0))
        out["g_trend_eng"] = math.log((s7["eng"] + 1.0) / (p7["eng"] + 1.0))
        out["g_trend_days"] = s7["days"] - p7["days"]
    if (t - 17 * 24 * H) >= GA0:
        s3 = ga_win(U, t - 72 * H, t)["sess"]
        bins = [ga_win(U, t - 72 * H - (k + 1) * 24 * H, t - 72 * H - k * 24 * H)["sess"] for k in range(14)]
        out["g_decay3"] = s3 / 3.0 - float(np.mean(bins))
        med = float(np.median(bins))
        out["g_decay3_med"] = (1.0 if (s3 / 3.0) < med else 0.0) if med > 0 else np.nan
    # ---- DB windows
    for g, gs in LAGS.items():
        for L, ln in DB_WIN.items():
            if (t - (g + L) * H) < DB0:
                continue
            w = db_win(D, t - (g + L) * H, t - g * H)
            for k, v in w.items():
                out[f"d_{k}_{ln}{gs}"] = v
    if ps >= DB0 and elapsed_h >= 24:
        w = db_win(D, ps, t)
        for k, v in w.items():
            out[f"d_{k}_ps"] = v
    cap_d = (t - DB0) / H
    for g, gs in LAGS.items():
        lt = last_before(D, None, t - g * H, DB0)
        out[f"d_hsl{gs}"] = cap_d if lt is None else (t - lt) / H
        out[f"d_hsl_cens{gs}"] = 1 if lt is None else 0
    # ---- user-level flags
    out["has_ga_before"] = int(U is not None and U["ts"][0] <= t)
    out["has_ga_cov_before"] = int(U is not None and np.searchsorted(U["ts"], GA0, side="left") < np.searchsorted(U["ts"], t, side="right"))
    out["has_ga_ever_any"] = int(uid in ga_any)           # README variant: uses events AFTER the anchor (future information)
    out["has_db_before"] = int(D is not None and D["ts"][0] <= t)
    rows.append(out)

F = pd.DataFrame(rows)
FA = A.drop(columns=["t", "ps"]).merge(F, on="anchor_id", how="left")
FA["role01"] = (FA.role == "case").astype(int)
FA.to_parquet(OUT / "feat.parquet", index=False)

# ----------------------------------------------------------------------------- coverage report (how many anchors dropped per feature window, by role)
cov = []
for c in [c for c in FA.columns if c.startswith(("g_", "d_")) and not c.endswith("_cens") and not c.startswith(("g_hsl", "d_hsl"))]:
    for role in ["case", "control"]:
        s = FA.loc[FA.role == role, c]
        cov.append(dict(feature=c, role=role, n=len(s), n_missing=int(s.isna().sum())))
cov = pd.DataFrame(cov).pivot(index="feature", columns="role", values=["n", "n_missing"])
cov.columns = [f"{a}_{b}" for a, b in cov.columns]
cov.reset_index().to_csv(OUT / "coverage_report.csv", index=False)
meta = dict(n_anchor=len(FA), n_case=int((FA.role == "case").sum()), n_control=int((FA.role == "control").sum()), ga_start=str(fk.GA_START), db_valid_from="2026-07-16", dur_cap_s=DUR_CAP,
            n_users_no_ga_ever_before_anchor=int((FA.has_ga_before == 0).sum()), n_users_no_ga_cov_before_anchor=int((FA.has_ga_cov_before == 0).sum()),
            n_cols=FA.shape[1])
(OUT / "feat_meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
print(meta)
