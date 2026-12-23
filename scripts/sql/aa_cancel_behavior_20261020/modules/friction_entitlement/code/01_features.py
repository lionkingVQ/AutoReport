"""01_features.py — window features for every case/control member (tmp/feat_*.parquet) + last-state features.
Run: python -X utf8 -I 01_features.py   (needs tmp/g.parquet and tmp/mem.parquet from 00_prep.py)
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import *  # noqa
import duckdb

con = duckdb.connect()
con.execute("SET memory_limit='4GB'")
con.execute(f"create view g as select * from read_parquet('{(TMP / 'g.parquet').as_posix()}')")
mem = pd.read_parquet(TMP / "mem.parquet")
dev = fk.connect().execute("select uid, created_at from device where uid is not null").df()

FLAGS = ["f_free", "f_state", "f_pw", "f_pw_lock", "f_pw_unp", "f_prem_click", "f_intro", "f_purch", "f_exc", "f_upd", "f_appupd", "f_osupd", "f_firstopen",
         "f_notif_open", "f_notif_fg", "f_settings", "f_submgr", "f_delete", "f_logout", "f_sess_start", "f_color_sess"]


def window_feats(w):
    """w: DataFrame(anchor_id, uid, w_start, w_end). Returns one row per anchor_id with sums of flags in [w_start, w_end)."""
    con.register("w_tab", w[["anchor_id", "uid", "w_start", "w_end"]])
    sums = ", ".join(f"coalesce(sum(g.{f}),0)::int {f[2:]}_n" for f in FLAGS)
    sql = f"""select w.anchor_id, count(g.ts)::int n_events, count(distinct g.p_ga_session_id)::int n_sessions, count(distinct g.pseudo)::int n_pseudo, {sums}
              from w_tab w left join g on g.uid = w.uid and g.ts >= w.w_start and g.ts < w.w_end group by w.anchor_id"""
    return con.execute(sql).df()


def hours(x):
    return pd.to_timedelta(x, unit="h")


def build(kind, L=None):
    m = mem.copy()
    if kind in ("period", "period_clip"):
        if kind == "period":
            Ws = m.case_elapsed_h - BUFFER_H
        else:
            Ws = np.minimum(m.case_elapsed_h - BUFFER_H, (m.case_anchor_time - GA_START).dt.total_seconds() / 3600)
        m["w_len_h"] = Ws
        m["w_start"] = m.anchor_time - hours(Ws)
        stratum_ok = (Ws >= 1.0) & (m.w_start >= GA_START - pd.Timedelta(seconds=1))
        member_ok = (m.role == "case") | (m.own_elapsed_h >= Ws + BUFFER_H)
        m["valid"] = stratum_ok & member_ok
    else:
        m["w_len_h"] = float(L)
        m["w_start"] = m.anchor_time - hours(float(L))
        m["valid"] = (m.own_elapsed_h >= float(L) + BUFFER_H) & (m.w_start >= GA_START - pd.Timedelta(seconds=1))
    m["w_end"] = m.anchor_time
    mm = m[m.valid].copy()
    f = window_feats(mm)
    out = m[["anchor_id", "w_len_h", "valid"]].merge(f, on="anchor_id", how="left")
    out.loc[~out.valid, [c for c in out.columns if c not in ("anchor_id", "w_len_h", "valid")]] = np.nan
    return out


for name, kw in {"period": dict(kind="period"), "period_clip": dict(kind="period_clip"), "w60m": dict(kind="fixed", L=1.0), "w24h": dict(kind="fixed", L=24.0), "w7d": dict(kind="fixed", L=168.0)}.items():
    r = build(**kw)
    r.to_parquet(TMP / f"feat_{name}.parquet")
    print(name, "valid members:", int(r.valid.sum()), "cases valid:", int(r.merge(mem[["anchor_id", "role"]], on="anchor_id").query("role=='case' and valid").shape[0]))

# ---------------------------------------------------------------- last-state features (last event before anchor, inside coverage)
m = mem[["anchor_id", "uid", "anchor_time"]].copy()
con.register("m_tab", m)
last = con.execute("""select m.anchor_id, max(g.ts) last_ts, arg_max(g.app_ver, g.ts) last_app_ver, arg_max(g.os_ver, g.ts) last_os_ver, arg_max(g.dev_cat, g.ts) last_dev_cat,
                      arg_max(g.dev_model, g.ts) last_dev_model, arg_max(g.u_user_type, g.ts) last_user_type,
                      count(distinct g.pseudo)::int n_pseudo_before, count(distinct g.dev_model)::int n_models_before, count(*)::int n_events_before
                      from m_tab m left join g on g.uid=m.uid and g.ts < m.anchor_time group by m.anchor_id""").df()
last = last.merge(m[["anchor_id", "anchor_time", "uid"]], on="anchor_id")
last["last_age_h"] = (last.anchor_time - last.last_ts).dt.total_seconds() / 3600
last["n_dev_rows_before"] = [int((dev[dev.uid == u].created_at < t).sum()) for u, t in zip(last.uid, last.anchor_time)]
last["n_dev_rows_total"] = [int((dev.uid == u).sum()) for u in last.uid]
last.drop(columns=["anchor_time", "uid"]).to_parquet(TMP / "feat_last.parquet")
print("last-state rows:", len(last), " with a last event:", int(last.last_ts.notna().sum()))
print(last.last_app_ver.value_counts(dropna=False).head(8).to_dict())
