"""00_prep.py — build deduplicated event table (tmp/g.parquet) and member table (tmp/mem.parquet).
Run: python -X utf8 -I 00_prep.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import *  # noqa

con = fk.connect()
con.execute("SET memory_limit='5GB'")
con.execute(f"SET temp_directory='{(TMP / 'duck_tmp').as_posix()}'")
DEDUP_COLS = ("uid::bigint uid, pseudo, ts, event_name, u_user_type, p_user_type, p_paywall_source, p_type, p_ga_session_id, p_firebase_screen, p_firebase_previous_screen, p_fatal, "
              "app_ver, os_ver, dev_cat, dev_model, p_package, p_source, p_image_id, p_post_ID, p_collection_id, p_palette_id, p_engagement_time_msec, p_position, p_status, "
              "p_state, p_value, p_time_spent, p_popup_type, p_gift_kind, p_view_post_source, p_community_source, p_stroke_count, p_duration_seconds, p_reason_key, p_opt")
con.execute(f"""create table g0 as select distinct {DEDUP_COLS} from ga_clean where d >= '2026-08-21' and d <= '2026-10-19'""")
n0 = con.execute("select count(*) from ga_clean where d >= '2026-08-21' and d <= '2026-10-19'").fetchone()[0]
n1 = con.execute("select count(*) from g0").fetchone()[0]
print("ga_clean rows in coverage:", n0, "after exact-duplicate removal:", n1, "removed:", n0 - n1)

con.execute(f"""create table g as select *,
  (u_user_type='free')::int f_free,
  (u_user_type is not null)::int f_state,
  (event_name='paywall_scr_view')::int f_pw,
  (event_name='paywall_scr_view' and p_paywall_source in {q_in(LOCK_SOURCES)})::int f_pw_lock,
  (event_name='paywall_scr_view' and p_paywall_source in {q_in(UNPROMPTED_SOURCES)})::int f_pw_unp,
  (event_name in ('collection_premium_click','artist_premium_click','ugc_claim_premium_click'))::int f_prem_click,
  (event_name in ('paywall_intro_offer_shown','intro_offer_floating_click') or (event_name='paywall_scr_view' and p_type='intro_offer'))::int f_intro,
  (event_name in ('in_app_purchase','paywall_payment_complete'))::int f_purch,
  (event_name='app_exception')::int f_exc,
  (event_name in ('app_update','os_update'))::int f_upd,
  (event_name='app_update')::int f_appupd,
  (event_name='os_update')::int f_osupd,
  (event_name='first_open')::int f_firstopen,
  (event_name='notification_open')::int f_notif_open,
  (event_name='notification_foreground')::int f_notif_fg,
  (event_name in {q_in(SETTINGS_EVENTS)} or p_firebase_screen in {q_in(SETTINGS_SCREENS)})::int f_settings,
  (p_firebase_screen = 'subscriptionManager')::int f_submgr,
  (event_name in ('setting_delete_click','setting_delete_delete2_click'))::int f_delete,
  (event_name = 'setting_logout_click')::int f_logout,
  (event_name='session_start')::int f_sess_start,
  (event_name='color_fm_session_start')::int f_color_sess
  from g0""")
con.execute(f"copy g to '{(TMP / 'g.parquet').as_posix()}' (format parquet)")

# ------------------------------------------------------------------ member table
a = con.execute("select * from anchors").df()
c = con.execute("select case_id, ctrl_otx, tol_mult, ctrl_turned_off_later, ctrl_period_source from controls").df()
c = c.rename(columns={"ctrl_otx": "otx"})
a = a.merge(c, on=["case_id", "otx"], how="left")
a["own_elapsed_h"] = (a.anchor_time - a.period_start).dt.total_seconds() / 3600
chk = (a.own_elapsed_h - a.anchor_elapsed_h).abs()
print("anchor_elapsed_h equals anchor_time - period_start: max abs diff (h) =", round(chk.max(), 4), " rows with diff>0.01h:", int((chk > 0.01).sum()))
# case elapsed per stratum
ce = a[a.role == "case"].set_index("case_id").own_elapsed_h
a["case_elapsed_h"] = a.case_id.map(ce)
a["case_anchor_time"] = a.anchor_time
a["time_split"] = np.where(a.anchor_time < pd.Timestamp("2026-09-15"), "before15sep", "after15sep")
a["plan_group"] = np.where(a.plan.isin(["monthly", "weekly"]), "short", "year")
a["period_type"] = np.where(a.is_first_period, "first", "later")
a["sep2223"] = a.anchor_time.between(pd.Timestamp("2026-09-22"), pd.Timestamp("2026-09-24"))

# GA presence and heavy users
any_ga = con.execute("select distinct uid from ga_raw_u where uid is not null").df().uid.astype(int)
a["has_ga_any"] = a.uid.isin(any_ga)
tot = con.execute("select uid, count(*) n_ev_cov from g group by 1").df()
a = a.merge(tot, on="uid", how="left")
a["n_ev_cov"] = a.n_ev_cov.fillna(0)
uu = a.drop_duplicates("uid")
thr = uu[uu.n_ev_cov > 0].n_ev_cov.quantile(0.95)
a["heavy"] = a.n_ev_cov >= thr
print("heavy threshold (95th pct of events in coverage among users with events):", thr, " heavy users:", int(a[a.heavy].uid.nunique()), "of", a.uid.nunique())
a.to_parquet(TMP / "mem.parquet")
print("members:", len(a), a.role.value_counts().to_dict(), " has_ga_any share:", a.groupby("role").has_ga_any.mean().round(3).to_dict())
