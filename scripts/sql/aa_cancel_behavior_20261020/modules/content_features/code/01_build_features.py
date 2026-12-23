"""01_build_features.py - module content_features. Builds one row per anchor (188 cases + 1,311 controls) with pre-anchor features.
Run: python -X utf8 -I code/01_build_features.py   (writes out/content_features/features.parquet and features_meta.json)
All windows end strictly before anchor_time (no leakage). UTC naive timestamps.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys, json, math
import featurekit as fk
import numpy as np
import pandas as pd
from pathlib import Path

OUT = paths.OUT / "content_features"
OUT.mkdir(parents=True, exist_ok=True)
HIST_START = pd.Timestamp("2026-07-16 00:00:00")   # first full day of the dense DB `actions` segment (first row 15/07 23:46; nothing 24/04-15/07)
DAY = pd.Timedelta(days=1)
CAT_MAP = {18: "cute", 21: "food", 22: "people", 2: "creatures", 4: "magic", 6: "landscapes", 19: "culture", 20: "lettering"}   # verified vs GA4 obd_theme_click (486/487 users)
DECL_CATS = set(CAT_MAP.values())

con = fk.connect()

# ----------------------------------------------------------------------------------------------- base anchor table
A = con.execute("""
select a.anchor_id, a.case_id, a.role, a.otx, a.uid, a.plan, a.is_first_period, a.period_no, a.period_start, a.period_end,
       a.anchor_time as t, a.anchor_elapsed_h, s.opd, s.storefront, s.offer_type
from anchors a join subs s on s.otx = a.otx order by a.case_id, a.role desc, a.anchor_id""").df()
ctl = con.execute("select case_id, ctrl_otx as otx, tol_mult from controls").df()
A = A.merge(ctl, on=["case_id", "otx"], how="left")
A.loc[A.role == "case", "tol_mult"] = 0
A["tol_mult"] = A.tol_mult.fillna(0).astype(int)
A["t"] = pd.to_datetime(A.t)
A["tenure_d"] = (A.t - pd.to_datetime(A.opd)).dt.total_seconds() / 86400
A["plan_grp"] = np.where(A.plan.isin(["yearly", "yearly_offer"]), "yearly_fam", A.plan)
A["first_grp"] = np.where(A.is_first_period, "first", "later")
A["split_time"] = np.where(A.t < pd.Timestamp("2026-09-15"), "pre15sep", "post15sep")
A["ga_ok14"] = (A.t - pd.Timedelta(days=14)) >= fk.GA_START
A["ga_ok7"] = (A.t - pd.Timedelta(days=7)) >= fk.GA_START
con.register("A_df", A.assign(t=A.t.astype("datetime64[us]"), period_start=pd.to_datetime(A.period_start).astype("datetime64[us]")))
con.execute("create or replace temp table A as select * from A_df")

ud = con.execute("select uid, country, created_at, favourite_category from user_dim").df()
ud["created_at"] = pd.to_datetime(ud.created_at)
A = A.merge(ud.rename(columns={"created_at": "acct_created"}), on="uid", how="left")
A["country_us"] = (A.country == "us").astype(float)
A["acct_age_d"] = (A.t - A.acct_created).dt.total_seconds() / 86400
A["acct_new"] = (A.acct_created >= HIST_START).astype(float)       # history since 16/07 fully observed

# ----------------------------------------------------------------------------------------------- DB actions features (pandas loop)
pic = con.execute("select picture_id, cats, is_premium, created_at, deleted_flg from pictures").df()
pic["created_at"] = pd.to_datetime(pic.created_at)
pic_ok = pic[(pic.deleted_flg == 0)]
pic_ok_nt = pic_ok[pic_ok.cats.ne("tutorial")]   # tutorial = onboarding pictures, not chosen content (amendment A1, decided on pooled distributions before any case/control test)
prem_by_cat = {c: np.sort(g.created_at.values.astype("datetime64[ns]")) for c, g in pic_ok_nt[pic_ok_nt.is_premium & pic_ok_nt.cats.notna()].groupby("cats")}
prem_all_sorted = np.sort(pic_ok_nt[pic_ok_nt.is_premium].created_at.values.astype("datetime64[ns]"))
prem_ids_by_cat = {c: set(g.picture_id) for c, g in pic_ok_nt[pic_ok_nt.is_premium & pic_ok_nt.cats.notna()].groupby("cats")}

act = con.execute("select uid, picture_id, status, ts, is_premium, difficulty, feeling, cats, colls, pic_created from actions").df()
act["ts"] = pd.to_datetime(act.ts)
act["pic_created"] = pd.to_datetime(act.pic_created)
act["difficulty"] = act.difficulty.str.lower()
act = act.merge(pic[["picture_id", "deleted_flg"]], on="picture_id", how="left")
act = act.sort_values(["uid", "ts"])
act_by_uid = {u: g.reset_index(drop=True) for u, g in act.groupby("uid")}
EMPTY = act.iloc[0:0]

gems = con.execute("select uid, type, amount, created_at from gems").df()
gems["created_at"] = pd.to_datetime(gems.created_at)
spend_by_uid = {u: g.created_at.values for u, g in gems[gems.type == "SPEND"].groupby("uid")}


def shannon(counts):
    p = np.asarray(counts, float)
    p = p[p > 0] / p.sum()
    return float(-(p * np.log(p)).sum())


def db_feats(a):
    u = act_by_uid.get(a.uid, EMPTY)
    t = a.t
    r = {}
    w = u[(u.ts >= t - 30 * DAY) & (u.ts < t)]
    hist = u[(u.ts >= HIST_START) & (u.ts < t)]
    r["db_rows30"] = len(w)
    pics = w.drop_duplicates("picture_id")
    n = len(pics)
    r["db_pics_touched30"] = n
    r["db_pics_started30"] = w[w.status == "started"].picture_id.nunique()
    r["db_pics_completed30"] = w[w.status == "completed"].picture_id.nunique()
    r["db_active_days30"] = w.ts.dt.normalize().nunique()
    # recency inside the dense segment: hours since last row (cap 720 h = 30 d; none in 30 d -> 720)
    prev = u[(u.ts < t) & (u.ts >= t - 30 * DAY)]
    r["db_gap_h30cap"] = float((t - prev.ts.max()).total_seconds() / 3600) if len(prev) else 720.0
    r["db_any_pic30"] = float(n > 0)
    for k in ["db_premium_share30", "db_n_cats30", "db_cat_entropy30", "db_cat_top_share30", "db_cat_hhi30", "db_n_colls30", "db_complete_ratio30",
              "db_hard_share30", "db_easy_share30", "db_pos_share30", "db_neu_share30", "db_age_med30", "db_new30_share", "db_new7_share", "db_old30_share", "db_repeat_share30"]:
        r[k] = np.nan
    pics_nt = pics[pics.cats.ne("tutorial")]
    n_nt = len(pics_nt)
    if n_nt >= 3:
        pics_c = pics_nt
        n = n_nt
        r["db_premium_share30"] = float(pics_c.is_premium.mean())
        cc = pics_c.cats.dropna().value_counts()
        if len(cc):
            r["db_n_cats30"] = float(len(cc))
            r["db_cat_entropy30"] = shannon(cc.values)
            r["db_cat_top_share30"] = float(cc.iloc[0] / cc.sum())
            r["db_cat_hhi30"] = float(((cc / cc.sum()) ** 2).sum())
        r["db_n_colls30"] = float(pics_c.colls.dropna().nunique())
        r["db_complete_ratio30"] = float(len(set(w[w.status == "completed"].picture_id) & set(pics_c.picture_id)) / n)
        r["db_hard_share30"] = float((pics_c.difficulty == "hard").mean())
        r["db_easy_share30"] = float((pics_c.difficulty == "easy").mean())
        r["db_pos_share30"] = float((pics_c.feeling == "positive").mean())
        r["db_neu_share30"] = float((pics_c.feeling == "neutral").mean())
    st = w[w.status == "started"]
    if len(st) >= 3:
        age = (st.ts - st.pic_created).dt.total_seconds() / 86400
        r["db_age_med30"] = float(age.median())
        r["db_new30_share"] = float((age <= 30).mean())
        r["db_new7_share"] = float((age <= 7).mean())
        r["db_old30_share"] = float((age > 30).mean())
        # repeat: a 'started' row whose picture had an earlier row by the same user (dense history from 16/07)
        uh = u[(u.ts >= HIST_START) & (u.ts < t)]
        first_ts = uh.groupby("picture_id").ts.min()
        rep = [(ts > first_ts.get(pid, ts)) for pid, ts in zip(st.picture_id, st.ts)]
        r["db_repeat_share30"] = float(np.mean(rep))
    # ---- exhaustion (history since 16/07)
    hp = hist.drop_duplicates("picture_id")
    r["exh_n_hist"] = len(hp)
    hp = hp[hp.cats.ne("tutorial")]
    for k in ["exh_top_share", "exh_top_remaining_log", "exh_top2_share", "exh_lib_share", "exh_top_denom"]:
        r[k] = np.nan
    prem_hist = hp[hp.is_premium & (hp.deleted_flg == 0)]
    r["exh_lib_share"] = float(len(prem_hist) / max(1, np.searchsorted(prem_all_sorted, np.datetime64(t.to_datetime64()), side="right"))) if len(hp) >= 3 else np.nan
    if len(hp) >= 3:
        cc = hp.cats.dropna().value_counts()
        if len(cc):
            lastt = hist.groupby("cats").ts.max()
            order = sorted(cc.index, key=lambda c: (-cc[c], -lastt.get(c, pd.Timestamp(0)).value))
            top = order[0]
            den = int(np.searchsorted(prem_by_cat.get(top, np.array([], dtype="datetime64[ns]")), np.datetime64(t.to_datetime64()), side="right"))
            num = int(((prem_hist.cats == top)).sum())
            if den > 0:
                r["exh_top_share"] = num / den
                r["exh_top_remaining_log"] = math.log1p(max(den - num, 0))
                r["exh_top_denom"] = den
            if len(order) >= 2:
                top2 = order[:2]
                den2 = sum(int(np.searchsorted(prem_by_cat.get(c, np.array([], dtype="datetime64[ns]")), np.datetime64(t.to_datetime64()), side="right")) for c in top2)
                num2 = int(prem_hist.cats.isin(top2).sum())
                if den2 > 0:
                    r["exh_top2_share"] = num2 / den2
    # ---- new premium supply since last action; uptake of releases in last 30 d
    last_a = hist.ts.max() if len(hist) else HIST_START
    new_since = int(((pic_ok.is_premium) & (pic_ok.created_at > last_a) & (pic_ok.created_at <= t)).sum())
    r["new_prem_since_last"] = new_since
    rel30 = pic_ok[pic_ok.is_premium & (pic_ok.created_at > t - 30 * DAY) & (pic_ok.created_at <= t)]
    r["new_prem_released30"] = len(rel30)
    r["new_prem_uptake30"] = float(pics.picture_id.isin(rel30.picture_id).sum() / max(1, len(rel30))) if len(rel30) else np.nan
    r["new_prem_uptake30_n"] = int(pics.picture_id.isin(rel30.picture_id).sum())
    # ---- favourite category vs actual (history since 16/07, declarable categories only)
    dec = []
    fc = a.favourite_category
    if isinstance(fc, str):
        try:
            dec = sorted({CAT_MAP[i] for i in json.loads(fc) if i in CAT_MAP})
        except Exception:
            dec = []
    r["fav_n_declared"] = len(dec)
    for k in ["fav_mismatch_top", "fav_share_in_declared", "fav_mismatch_top30", "fav_share_in_declared30"]:
        r[k] = np.nan
    hd = hp[hp.cats.isin(DECL_CATS)]
    if len(dec) >= 1 and len(hd) >= 3:
        cc = hd.cats.value_counts()
        lastt = hist.groupby("cats").ts.max()
        order = sorted(cc.index, key=lambda c: (-cc[c], -lastt.get(c, pd.Timestamp(0)).value))
        r["fav_share_in_declared"] = float(hd.cats.isin(dec).mean())
        if 1 <= len(dec) <= 5:
            r["fav_mismatch_top"] = float(order[0] not in dec)
    pd30 = pics[pics.cats.isin(DECL_CATS)]
    if len(dec) >= 1 and len(pd30) >= 3:
        cc = pd30.cats.value_counts()
        r["fav_share_in_declared30"] = float(pd30.cats.isin(dec).mean())
        if 1 <= len(dec) <= 5:
            r["fav_mismatch_top30"] = float(cc.index[0] not in dec)
    # ---- perks (DB): premium picture touched since subscription start (>= 16/07) ; AI gem spend since then
    ps = max(pd.Timestamp(a.opd), HIST_START)
    pw = u[(u.ts >= ps) & (u.ts < t)]
    prem_n = pw[pw.is_premium].picture_id.nunique()
    sp = spend_by_uid.get(a.uid)
    spend_n = int(((sp >= np.datetime64(ps)) & (sp < np.datetime64(t))).sum()) if sp is not None else 0
    r["perk_prem_n_since_sub"] = prem_n
    r["perk_spend_n_since_sub"] = spend_n
    r["perk_prem_any"] = float(prem_n > 0)
    r["perk_none_since_sub"] = float(prem_n == 0 and spend_n == 0)
    r["perk_window_h"] = (t - ps).total_seconds() / 3600
    return r


db = pd.DataFrame([db_feats(a) for a in A.itertuples(index=False)])
A = pd.concat([A.reset_index(drop=True), db], axis=1)
A["vol_db"] = np.log1p(A.db_pics_touched30)

# ----------------------------------------------------------------------------------------------- DB community / gifts (SQL)
def sql_counts(q, cols):
    return con.execute(q).df().set_index("anchor_id")[cols]

W30 = "a.t - interval 30 day"
comm = con.execute(f"""
select a.anchor_id,
  (select count(*) from posts p where p.uid = a.uid and p.created_at >= {W30} and p.created_at < a.t) as comm_posts30,
  (select count(*) from post_likes l where l.uid = a.uid and l.created_at >= {W30} and l.created_at < a.t) as comm_likes_given30,
  (select count(*) from comments c where c.uid = a.uid and c.created_at >= {W30} and c.created_at < a.t) as comm_comments30,
  (select count(*) from follows f where f.uid = a.uid and f.created_at >= {W30} and f.created_at < a.t) as comm_follows30,
  (select count(*) from follows f where f.following_id = a.uid and f.created_at >= {W30} and f.created_at < a.t) as comm_followers_gained30,
  (select count(*) from pins n where n.uid = a.uid and n.created_at >= {W30} and n.created_at < a.t) as comm_pins30,
  (select count(*) from notifs n where n.uid = a.uid and n.created_at >= {W30} and n.created_at < a.t) as comm_notifs30,
  (select count(*) from post_likes l join posts p on p.post_id = l.post_id where p.uid = a.uid and l.created_at >= {W30} and l.created_at < a.t) as comm_likes_received30,
  (select count(*) from posts p where p.uid = a.uid and p.created_at < a.t) as comm_posts_ever,
  (select count(*) from gifts g where g.uid = a.uid and g.granted_at >= a.t - interval 14 day and g.granted_at < a.t) as gift_granted14,
  (select count(*) from gifts g where g.uid = a.uid and g.granted_at >= a.t - interval 14 day and g.granted_at < a.t and g.acked_at is not null and g.acked_at < a.t) as gift_acked14,
  (select count(*) from gifts g where g.uid = a.uid and g.granted_at >= a.t - interval 14 day and g.granted_at < a.t and g.kind = 'editors_pick') as gift_editors14,
  (select count(*) from gifts g where g.uid = a.uid and g.granted_at >= a.t - interval 14 day and g.granted_at < a.t and g.kind = 'weekly') as gift_weekly14,
  (select count(*) from gifts g where g.uid = a.uid and g.granted_at >= a.t - interval 14 day and g.granted_at < a.t and g.kind = 'onboarding') as gift_onboarding14,
  (select count(*) from gems g where g.uid = a.uid and g.type = 'SPEND' and g.created_at < a.t) as gem_spend_before,
  (select count(*) from gems g where g.uid = a.uid and g.type = 'PREMIUM' and g.created_at >= {W30} and g.created_at < a.t) as gem_premium_grants30,
  (select count(*) from missions m where m.uid = a.uid and m.created_at < a.t) as missions_before
from A a""").df().set_index("anchor_id")
A = A.merge(comm, left_on="anchor_id", right_index=True, how="left")
A["comm_n30"] = A[["comm_posts30", "comm_likes_given30", "comm_comments30", "comm_follows30", "comm_pins30"]].sum(axis=1)
A["comm_active30"] = (A.comm_n30 > 0).astype(float)
A["comm_post_or_comment30"] = ((A.comm_posts30 + A.comm_comments30) > 0).astype(float)
A["comm_likes_given_any30"] = (A.comm_likes_given30 > 0).astype(float)
A["comm_received_any30"] = ((A.comm_likes_received30 + A.comm_followers_gained30) > 0).astype(float)
A["gift_claim_rate14"] = np.where(A.gift_granted14 > 0, A.gift_acked14 / A.gift_granted14.replace(0, np.nan), np.nan)

# ----------------------------------------------------------------------------------------------- GA4 (14 d and 7 d windows)
ev = con.execute("select distinct event_name from ga_clean").df()
ev["fam"] = ev.event_name.map(fk.family)
con.register("ev_fam_df", ev)
con.execute("create or replace temp table ev_fam as select * from ev_fam_df")

ACTIVE = {
    "fm": "e.event_name = 'color_fm_session_end'",
    "cbn": "e.event_name in ('color_number_click','color_number_complete')",
    "blank": "e.event_name = 'blank_canvas_first_stroke'",
    "peek": "e.event_name in ('color_peek_icon_click','color_peek_version_selected','color_peek_floating_palette_click')",
    "myzone": "(e.event_name like 'myzone_%click' or e.event_name in ('mypost_delete_click'))",
    "commact": "e.event_name in ('community_post_like','community_post_color','community_post_comment','community_post_pin','community_post_share','community_publish_click')",
    "disc": "e.event_name in ('home_collection_click','home_banner_click','search_click','collection_scr_view','artist_collection_pic_click','artist_collection_click','artist_collection_touchpoint_click','gallery_banner_click','search_result_pic_click','search_complete_click','search_trending_click')",
    "giftact": "e.event_name in ('picture_gift_click','popup_interaction')",
    "audio": "e.event_name in ('music_mood_play','ambient_sound_enabled')",
}
TRUE = "('true','TRUE','1')"
sel = ["a.anchor_id", "count(e.ts) as ga_events", "count(distinct e.p_ga_session_id) as ga_sessions", "count(distinct e.d) as ga_days",
       "coalesce(sum(case when e.event_name='user_engagement' then try_cast(e.p_engagement_time_msec as double) end),0)/60000.0 as ga_eng_min",
       "max(e.ts) as ga_last_ts"]
for k, cond in ACTIVE.items():
    sel.append(f"count(*) filter (where {cond}) as n_{k}")
sel += [
    f"count(*) filter (where e.event_name='color_fm_session_end' and e.p_is_completed in {TRUE}) as fm_completed",
    "count(*) filter (where e.event_name='color_fm_session_end' and e.p_image_type='premium') as fm_premium",
    "count(*) filter (where e.event_name='color_fm_session_end' and e.p_image_type='free') as fm_freepic",
    f"count(*) filter (where e.event_name='color_fm_session_end' and e.p_is_published in {TRUE}) as fm_published",
    f"count(*) filter (where e.event_name='color_fm_session_end' and e.p_music_mood_used in {TRUE}) as fm_music",
    f"count(*) filter (where e.event_name='color_fm_session_end' and e.p_active_color_peek in {TRUE}) as fm_peek_active",
    "coalesce(sum(least(try_cast(e.p_duration_seconds as double),7200)) filter (where e.event_name='color_fm_session_end'),0)/60.0 as fm_minutes",
    "count(*) filter (where e.event_name='color_fm_palette_edit') as n_palette_edit",
    "count(*) filter (where e.event_name in ('community_post_impression','community_post_view','community_scr_view','community_post_detail_view')) as n_comm_passive",
    "count(*) filter (where e.event_name='home_banner_click') as n_banner_click",
    "count(*) filter (where e.event_name in ('search_click','search_result_pic_click','search_complete_click','search_trending_click')) as n_search",
    "count(*) filter (where e.event_name in ('collection_scr_view','home_collection_click')) as n_collection",
    "count(*) filter (where e.event_name='picture_gift_click') as n_gift_click",
    "count(*) filter (where e.event_name='picture_gift_impression') as n_gift_impr",
    "count(*) filter (where e.event_name='popup_interaction') as n_popup_inter",
    "count(*) filter (where e.event_name='music_mood_play') as n_music_play",
    "count(*) filter (where e.event_name='ambient_sound_enabled') as n_ambient",
    "count(*) filter (where e.event_name in ('paywall_scr_view')) as n_paywall_view",
]
for fam in ["free_mode", "color_by_number", "blank_canvas", "color_peek", "myzone", "community", "discovery", "gifts_popups_notif", "audio"]:
    sel.append(f"max(case when f.fam = '{fam}' then 1 else 0 end) as anyfam_{fam}")


def ga_query(days):
    q = f"""select {', '.join(sel)}
    from A a left join ga_clean e on e.uid = a.uid and e.ts >= a.t - interval {days} day and e.ts < a.t
    left join ev_fam f on f.event_name = e.event_name
    where a.ga_ok{days} group by a.anchor_id"""
    return con.execute(q).df().set_index("anchor_id")


g14 = ga_query(14)
g14.columns = [c + "14" if not c.startswith("anyfam_") else c + "14" for c in g14.columns]
g7 = ga_query(7)[["ga_events", "n_fm", "n_cbn", "n_blank", "n_peek", "n_myzone", "n_commact", "n_disc", "n_giftact", "n_audio"]]
g7.columns = [c + "7" for c in g7.columns]
A = A.merge(g14, left_on="anchor_id", right_index=True, how="left").merge(g7, left_on="anchor_id", right_index=True, how="left")
ga_cols14 = list(g14.columns)
# breadth
act_names = list(ACTIVE.keys())
A["ga_breadth14"] = (A[[f"n_{k}14" for k in act_names]] > 0).sum(axis=1).where(A.ga_ok14)
A["ga_breadth7"] = (A[[f"n_{k}7" for k in act_names]] > 0).sum(axis=1).where(A.ga_ok7)
A["ga_breadth_passive14"] = A[[c for c in A.columns if c.startswith("anyfam_") and c.endswith("14")]].sum(axis=1).where(A.ga_ok14)
A["ga_single_family14"] = np.where(A.ga_ok14 & (A.ga_breadth14 >= 1), (A.ga_breadth14 == 1).astype(float), np.nan)
A["ga_active14"] = np.where(A.ga_ok14, (A.ga_events14 > 0).astype(float), np.nan)
A["vol_ga"] = np.log1p(A.ga_events14)
A["ga_gap_h14"] = ((A.t - pd.to_datetime(A.ga_last_ts14)).dt.total_seconds() / 3600).fillna(336.0).where(A.ga_ok14)
# shares among FM sessions (>=2 sessions)
for k in ["completed", "premium", "published", "music", "peek_active"]:
    A[f"fm_{k}_share14"] = np.where(A.n_fm14 >= 2, A[f"fm_{k}14"] / A.n_fm14.replace(0, np.nan), np.nan)
A["fm_min_per_session14"] = np.where(A.n_fm14 >= 1, A.fm_minutes14 / A.n_fm14.replace(0, np.nan), np.nan)
# GA perks
A["perk_blank14"] = np.where(A.ga_ok14, (A.n_blank14 > 0).astype(float), np.nan)
A["perk_palette_edit14"] = np.where(A.ga_ok14, (A.n_palette_edit14 > 0).astype(float), np.nan)
A["perk_ga_any14"] = np.where(A.ga_ok14, ((A.n_blank14 > 0) | (A.n_palette_edit14 > 0) | (A.fm_premium14 > 0)).astype(float), np.nan)
A["perk_ga_adv14"] = np.where(A.ga_ok14, ((A.n_blank14 > 0) | (A.n_palette_edit14 > 0)).astype(float), np.nan)
A["perk_ga_ntypes14"] = np.where(A.ga_ok14, (A.n_blank14 > 0).astype(int) + (A.n_palette_edit14 > 0).astype(int) + (A.fm_premium14 > 0).astype(int), np.nan)

# GA user properties (latest value at or before anchor, any time <anchor)
props = con.execute("""
select a.anchor_id,
  arg_max(e.u_mood_adopter, e.ts) filter (where e.u_mood_adopter is not null) as u_mood_adopter,
  arg_max(e.u_ambient_sound_enabled, e.ts) filter (where e.u_ambient_sound_enabled is not null) as u_ambient,
  arg_max(e.dev_cat, e.ts) filter (where e.dev_cat is not null) as dev_cat_last,
  arg_max(e.app_ver, e.ts) filter (where e.app_ver is not null) as app_ver_last
from A a left join ga_clean e on e.uid = a.uid and e.ts < a.t
where a.ga_ok14 group by a.anchor_id""").df().set_index("anchor_id")
A = A.merge(props, left_on="anchor_id", right_index=True, how="left")
A["u_mood_adopter_flag"] = np.where(A.ga_ok14, A.u_mood_adopter.astype(str).str.lower().isin(["true", "1", "yes"]).astype(float), np.nan)
A["u_ambient_flag"] = np.where(A.ga_ok14, A.u_ambient.astype(str).str.lower().isin(["on", "true", "1"]).astype(float), np.nan)

# GA micro tools (14 d)
con.execute("""create or replace temp view ga_micro_u as select m.*, coalesce(m.top_uid, mp.uid) as uid from ga_micro m left join user_map mp on mp.pseudo = m.pseudo""")
mic = con.execute("""
select a.anchor_id,
  coalesce(sum(m.n) filter (where m.event_name='color_fm_tool_use'),0) as micro_tool_use14,
  coalesce(sum(m.n) filter (where m.event_name='color_fm_color_pick'),0) as micro_color_pick14,
  coalesce(sum(m.n) filter (where m.event_name='color_fm_zoom'),0) as micro_zoom14,
  coalesce(sum(m.n) filter (where m.event_name in ('color_fm_action_undo_click','color_fm_action_redo_click')),0) as micro_undo14,
  coalesce(sum(m.n) filter (where m.event_name='color_number_cell_click'),0) as micro_cbn_cells14,
  coalesce(sum(m.n) filter (where m.event_name like 'color_peek_floating_%'),0) as micro_peek14
from A a left join ga_micro_u m on m.uid = a.uid and m.first_ts >= a.t - interval 14 day and m.first_ts < a.t
where a.ga_ok14 group by a.anchor_id""").df().set_index("anchor_id")
A = A.merge(mic, left_on="anchor_id", right_index=True, how="left")

# user has no GA4 event at all (any date)
ga_users = set(con.execute("select distinct uid from ga_clean where uid is not null").df().uid)
A["ga_never"] = (~A.uid.isin(ga_users)).astype(float)

# device / tablet flag (GA4 latest dev_cat else DB device model contains iPad)
dev = con.execute("select uid, device from device").df()
ipad_uids = set(dev[dev.device.astype(str).str.contains("iPad", case=False, na=False)].uid)
A["tablet"] = np.where(A.dev_cat_last.notna(), (A.dev_cat_last == "tablet").astype(float), A.uid.isin(ipad_uids).astype(float))

A = A.drop(columns=["favourite_category"])
A.to_parquet(OUT / "features.parquet", index=False)
meta = dict(n_rows=len(A), n_cases=int((A.role == "case").sum()), n_strata=int(A.case_id.nunique()),
            ga_ok14_cases=int(((A.role == "case") & A.ga_ok14).sum()), ga_ok7_cases=int(((A.role == "case") & A.ga_ok7).sum()),
            hist_start=str(HIST_START), cols=list(A.columns))
fk.save_json(meta, OUT / "features_meta.json")
print("rows", len(A), "cols", A.shape[1], "cases", meta["n_cases"], "ga_ok14 cases", meta["ga_ok14_cases"], "ga_ok7 cases", meta["ga_ok7_cases"])
