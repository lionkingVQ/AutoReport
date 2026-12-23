"""02_features.py -- feature table for module buyer_landmark (one row per index-matched buyer, N=381).
Run:  python -X utf8 modules/buyer_landmark/code/02_features.py        Output: out/buyer_landmark/features.parquet, features_log.txt
Rules: pre-purchase windows use ts < T0 (strict); post windows use T0+60s < ts <= T0+L; GA4 coverage 2026-08-21..2026-10-19 (no event = zero inside coverage).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys
import featurekit as fk
import pandas as pd, numpy as np
from pathlib import Path

OUT = paths.OUT / "buyer_landmark"
OUT.mkdir(parents=True, exist_ok=True)
log = []
def L(s):
    print(s); log.append(str(s))

base = pd.read_parquet(OUT / "base.parquet")
B = base[base.idx_ok == 1].copy().reset_index(drop=True)
B["uid"] = B.uid.astype(int)
con = fk.connect()
con.register("bt", B[["uid"]].drop_duplicates())

cols = ["ts", "event_name", "uid", "pseudo", "dev_cat", "dev_model", "os_ver", "app_ver", "country", "u_user_type", "u_first_open_time", "p_paywall_source", "p_type",
        "p_package", "p_value", "p_image_type", "p_is_completed", "p_duration_seconds", "p_image_id", "p_ga_session_id", "p_ga_session_number", "p_start_time",
        "p_end_time", "p_purchased_with_intro", "p_has_intro_offer", "p_product_id", "p_intro_offer_type"]
ev = con.execute(f"SELECT {', '.join(cols)} FROM ga_clean WHERE uid IN (SELECT uid FROM bt)").df()
L(f"GA4 events for buyer uids: {len(ev)}; users {ev.uid.nunique()}")
themes = con.execute("SELECT uid, ts, p_themes FROM ga_extra_u WHERE event_name='obd_theme_click' AND uid IN (SELECT uid FROM bt)").df()

E = ev.merge(B[["otx", "uid", "T0", "acct_created"]], on="uid", how="inner")
E["dth"] = (E.ts - E.T0).dt.total_seconds() / 3600.0
fam_map = {n: fk.family(n) for n in E.event_name.unique()}
E["fam"] = E.event_name.map(fam_map)
PASSIVE = {"community_post_impression", "community_post_view", "home_banner_view", "home_scr_view", "color_peek_floating_view", "splash_scr_view", "noti_permission"}
E["is_active"] = (~E.fam.isin(["onboarding", "account", "monetization", "lifecycle", "gifts_popups_notif", "other"])) & (~E.event_name.isin(PASSIVE))
E["is_launch"] = E.event_name.isin(["splash_scr_view", "session_start", "first_open"])
E["is_color_start"] = E.event_name.isin(["color_fm_session_start", "color_number_click", "blank_canvas_first_stroke"])
E["st"] = pd.to_datetime(E.p_start_time, errors="coerce", utc=True).dt.tz_localize(None)
E["en"] = pd.to_datetime(E.p_end_time, errors="coerce", utc=True).dt.tz_localize(None)

POST_SKIP = 60.0 / 3600.0
idx = B.otx.values
T0s = B.set_index("otx").T0

def win(prefix, lo, hi, kind):
    """kind='pre': lo<=dth<hi (hi<=0); kind='post': lo<dth<=hi. Returns DataFrame indexed by otx."""
    if kind == "pre":
        w = E[(E.dth >= lo) & (E.dth < hi)]
    else:
        w = E[(E.dth > lo) & (E.dth <= hi)]
    g = w.groupby("otx")
    o = pd.DataFrame(index=idx)
    o[prefix + "n_any"] = g.size()
    o[prefix + "n_launch"] = w[w.is_launch].groupby("otx").size()
    o[prefix + "n_active"] = w[w.is_active].groupby("otx").size()
    o[prefix + "n_ga_sess"] = g.p_ga_session_id.nunique()
    o[prefix + "pw_views"] = w[w.event_name == "paywall_scr_view"].groupby("otx").size()
    o[prefix + "pw_src_n"] = w[(w.event_name == "paywall_scr_view") & w.p_paywall_source.notna()].groupby("otx").p_paywall_source.nunique()
    o[prefix + "intro_shown"] = w[w.event_name == "paywall_intro_offer_shown"].groupby("otx").size()
    o[prefix + "pw_exit"] = w[w.event_name == "paywall_exit_click"].groupby("otx").size()
    o[prefix + "pkg_click"] = w[w.event_name == "paywall_package_click"].groupby("otx").size()
    o[prefix + "upg_click"] = w[w.event_name == "paywall_upgrade_click"].groupby("otx").size()
    o[prefix + "starts"] = w[w.event_name == "color_fm_session_start"].groupby("otx").size()
    o[prefix + "pics"] = w[w.event_name == "color_fm_session_start"].groupby("otx").p_image_id.nunique()
    se = w[w.event_name == "color_fm_session_end"]
    o[prefix + "col_sess"] = se.groupby("otx").size()
    o[prefix + "col_done"] = se[se.p_is_completed.isin(["true", "TRUE", "1"])].groupby("otx").size()
    o[prefix + "prem_sess"] = se[se.p_image_type == "premium"].groupby("otx").size()
    o[prefix + "free_sess"] = se[se.p_image_type == "free"].groupby("otx").size()
    o[prefix + "cn_click"] = w[w.event_name == "color_number_click"].groupby("otx").size()
    o[prefix + "blank_n"] = w[w.event_name == "blank_canvas_first_stroke"].groupby("otx").size()
    o[prefix + "comm_act"] = w[w.event_name.isin(["community_post_like", "community_post_color", "community_publish_click", "community_post_comment", "community_post_pin"])].groupby("otx").size()
    o[prefix + "color_any"] = w[w.is_color_start].groupby("otx").size()
    o[prefix + "prem_seen"] = w[w.u_user_type == "premium"].groupby("otx").size()
    o[prefix + "free_seen"] = w[w.u_user_type == "free"].groupby("otx").size()
    # colouring minutes by overlap of [st,en] with the window (clipped) -- uses session_end rows whose interval overlaps, including those logged after the window end
    wl = T0s.reindex(idx) + pd.to_timedelta(lo, unit="h")
    wh = T0s.reindex(idx) + pd.to_timedelta(hi, unit="h")
    S = E[(E.event_name == "color_fm_session_end") & E.st.notna() & E.en.notna()][["otx", "st", "en"]].copy()
    S["wl"] = S.otx.map(wl); S["wh"] = S.otx.map(wh)
    S["ov"] = (np.minimum(S.en, S.wh) - np.maximum(S.st, S.wl)).dt.total_seconds().clip(lower=0) / 60.0
    S = S[S.ov > 0]
    if kind == "post":
        # landmark safety: the part of a session beyond the landmark is clipped; sessions logged after the landmark but overlapping it are allowed (behaviour before L)
        pass
    o[prefix + "col_min"] = S.groupby("otx").ov.sum()
    cnt_cols = [c for c in o.columns]
    o[cnt_cols] = o[cnt_cols].fillna(0)
    return o

feat = pd.DataFrame(index=idx)
# ------------------------------------------------------------------ pre-purchase windows
pre24 = win("pre24_", -24, 0, "pre")
pre72 = win("pre72_", -72, 0, "pre")
pre7 = win("pre7d_", -168, 0, "pre")
for df in (pre7,):
    ok7 = (B.T0 >= pd.Timestamp("2026-08-28")).values
    df.loc[~ok7, :] = np.nan
feat = pd.concat([feat, pre24, pre72, pre7], axis=1)
# since install (only accounts created inside coverage)
inst_ok = (B.acct_created >= fk.GA_START).values
Eall = E[E.dth < 0]
sinst = win("preall_", -1e5, 0, "pre")
sinst.loc[~inst_ok, :] = np.nan
feat = pd.concat([feat, sinst], axis=1)
feat["inst_in_cov"] = inst_ok.astype(int)
feat["ok7d"] = ok7.astype(int)

# ------------------------------------------------------------------ post windows
post1 = win("post1h_", POST_SKIP, 1.0, "post")
post24 = win("post24h_", POST_SKIP, 24.0, "post")
post72 = win("post72h_", POST_SKIP, 72.0, "post")
post7d = win("post7d_", POST_SKIP, 168.0, "post")
feat = pd.concat([feat, post1, post24, post72, post7d], axis=1)
# 30 seconds -> 24 h immediate (for early cancellers' behaviour after cancel see 03_descriptive)

# ------------------------------------------------------------------ first paywall view (7 d window or since install) and sequences
pw = E[(E.event_name == "paywall_scr_view") & (E.dth < 0)].sort_values("ts")
def first_pw_hours(window_h):
    w = pw[pw.dth >= -window_h]
    f = w.groupby("otx").dth.min()
    return (-f).reindex(idx)
feat["t_first_pw_7d_h"] = first_pw_hours(168)
feat.loc[~ok7, "t_first_pw_7d_h"] = np.nan
inst_pw = pw.groupby("otx").dth.min()
feat["t_first_pw_inst_h"] = (-inst_pw).reindex(idx)
feat.loc[~inst_ok, "t_first_pw_inst_h"] = np.nan
last_pw_src = pw.groupby("otx").p_paywall_source.last().reindex(idx)
first_pw_src = pw.groupby("otx").p_paywall_source.first().reindex(idx)
feat["pw_first_src"] = first_pw_src.values
feat["pw_last_src"] = last_pw_src.values
feat.loc[~inst_ok, "pw_first_src"] = np.nan   # first source only meaningful from install
seq = pw.groupby("otx").p_paywall_source.apply(lambda s: ">".join([str(x) for x in s.tolist()[-3:]])).reindex(idx)
feat["pw_seq_last3"] = seq.values

# ------------------------------------------------------------------ purchase gate (GA4 payment event within [-60 s, +1800 s] of T0)
pay = E[(E.event_name == "paywall_payment_complete") & (E.dth >= -60 / 3600) & (E.dth <= 0.5)].sort_values("dth")
pay1 = pay.groupby("otx").first().reindex(idx)
iap = E[(E.event_name == "in_app_purchase") & (E.dth >= -5 / 60) & (E.dth <= 0.5)].groupby("otx").size().reindex(idx).fillna(0)
feat["gate_src"] = pay1.p_paywall_source.values
feat["gate_type"] = pay1.p_type.values
feat["gate_pkg"] = pay1.p_package.values
feat["gate_session_no"] = pd.to_numeric(pay1.p_ga_session_number, errors="coerce").values
feat["pay_event"] = pay1.dth.notna().astype(int).values
feat["in_app_buy"] = ((pay1.dth.notna().values) | (iap.values > 0)).astype(int)
feat["first_session_buy"] = np.where(pay1.dth.notna().values, (feat.gate_session_no == 1).astype(float), np.nan)
src_grp = {"onboarding": "onboarding", "premium_pic": "content_gate", "premium_palette": "content_gate", "premium_collection": "content_gate", "blank_canvas": "content_gate",
           "demo_brush": "content_gate", "after_fm_session": "content_gate", "color_peek": "content_gate", "app_launch": "app_level", "app_bar": "app_level",
           "home_banner": "app_level", "intro_floating_button": "intro_surface", "intro_offer_paywall": "intro_surface"}
g = feat.gate_src.map(src_grp)
g = np.where(feat.in_app_buy == 0, "outside_app", np.where(g.isna(), "unknown_src", g))
feat["gate_grp"] = g

# ------------------------------------------------------------------ device / app version / os at T0 (last event before T0; else first after)
def asof(col):
    pre = E[E.dth < 0].sort_values("ts").groupby("otx")[col].last()
    post = E[E.dth >= 0].sort_values("ts").groupby("otx")[col].first()
    return pre.reindex(idx).fillna(post.reindex(idx))
feat["dev_cat"] = asof("dev_cat").values
feat["dev_model"] = asof("dev_model").values
feat["os_ver"] = asof("os_ver").values
feat["app_ver"] = asof("app_ver").values
feat["country_ga"] = asof("country").values
feat["u_fot_asof"] = asof("u_first_open_time").values
feat["tablet"] = (feat.dev_cat == "tablet").astype(float).where(feat.dev_cat.notna())
feat["ipad"] = feat.dev_model.fillna("").str.startswith("iPad").astype(float).where(feat.dev_model.notna())
feat["os_major"] = pd.to_numeric(feat.os_ver.fillna("").str.extract(r"iOS (\d+)")[0], errors="coerce")
fot = pd.to_datetime(pd.to_numeric(feat.u_fot_asof, errors="coerce"), unit="ms")
feat["fot_gap_h"] = ((fot.values - B.acct_created.values) / np.timedelta64(1, "h")).astype(float)
feat["n_first_open_pre"] = E[(E.event_name == "first_open") & (E.dth < 0)].groupby("otx").size().reindex(idx).fillna(0).values
feat["reinstall_hint"] = ((feat.fot_gap_h > 2) | (feat.n_first_open_pre > 1) | (B.n_device_rows.values > 1)).astype(int)

# ------------------------------------------------------------------ onboarding (installs inside coverage only)
ob = E[(E.fam == "onboarding") & (E.dth < 0)]
obd_done = ob[ob.event_name == "obd_complete_click"].groupby("otx").size().reindex(idx).fillna(0)
obd_skip = ob[ob.event_name.str.startswith("obd_") & ob.event_name.str.endswith("_skip")].groupby("otx").size().reindex(idx).fillna(0)
obd_click = ob[ob.event_name.str.startswith("obd_") & ob.event_name.str.endswith("_click") & (ob.event_name != "obd_complete_click")].groupby("otx").size().reindex(idx).fillna(0)
noti_all = E[(E.event_name == "noti_permission") & (E.dth < 0)].sort_values("ts")
noti_first = noti_all.groupby("otx").p_value.first().reindex(idx)
noti_last = noti_all.groupby("otx").p_value.last().reindex(idx)
th = themes.merge(B[["otx", "uid", "T0"]], on="uid")
th = th[th.ts < th.T0].sort_values("ts")
th["n_themes"] = th.p_themes.fillna("").apply(lambda s: len([x for x in s.split(",") if x]))
th_n = th.groupby("otx").n_themes.last().reindex(idx)
feat["obd_done"] = obd_done.where(inst_ok).values.clip(0, 1) if False else np.where(inst_ok, (obd_done.values > 0).astype(float), np.nan)
feat["obd_skips"] = np.where(inst_ok, obd_skip.values, np.nan)
feat["obd_clicks"] = np.where(inst_ok, obd_click.values, np.nan)
feat["obd_themes_n"] = np.where(inst_ok, th_n.values, np.nan)
feat["noti_first"] = np.where(inst_ok, noti_first.values, None)
feat["noti_last"] = np.where(inst_ok, noti_last.values, None)
feat["noti_allow_last"] = np.where(inst_ok & pd.notna(noti_last.values), (noti_last.values == "allow").astype(float), np.nan)
feat["noti_allow_first"] = np.where(inst_ok & pd.notna(noti_first.values), (noti_first.values == "allow").astype(float), np.nan)

# ------------------------------------------------------------------ account events before T0
acc = E[(E.fam == "account") & (E.dth < 0)].groupby("otx").size().reindex(idx).fillna(0)
feat["acct_ev_pre"] = (acc.values > 0).astype(int)

# ------------------------------------------------------------------ purchase time
tz = {"USA": -5, "CAN": -5, "MEX": -6, "BRA": -3, "GBR": 1, "IRL": 1, "NLD": 2, "FRA": 2, "DEU": 2, "HUN": 2, "ITA": 2, "ESP": 2, "POL": 2, "SWE": 2, "CHE": 2,
      "AUS": 10, "NZL": 13, "PHL": 8, "VNM": 7, "IDN": 7, "THA": 7, "MYS": 8, "SGP": 8, "JPN": 9, "KOR": 9, "IND": 5.5, "SAU": 3, "ARE": 4, "TUR": 3}
off = B.storefront.map(tz)
loc = B.T0 + pd.to_timedelta(off.fillna(0), unit="h")
feat["wd_utc"] = B.T0.dt.dayofweek.values
feat["hr_utc"] = B.T0.dt.hour.values
feat["local_hour"] = np.where(off.notna(), loc.dt.hour.values, np.nan)
feat["local_night"] = np.where(off.notna(), ((loc.dt.hour >= 22) | (loc.dt.hour < 6)).astype(float), np.nan)
feat["local_weekend"] = np.where(off.notna(), (loc.dt.dayofweek >= 5).astype(float), np.nan)
feat["weekend_utc"] = (B.T0.dt.dayofweek >= 5).astype(int).values

# ------------------------------------------------------------------ DB cross-check: pictures started (DB actions) in post windows
con.register("bt2", B[["uid", "otx", "T0"]])
dbp = con.execute("""SELECT t.otx, a.status, a.is_premium, a.picture_id, a.ts,
                     epoch(a.ts) - epoch(t.T0) AS ds FROM actions a JOIN bt2 t ON t.uid=a.uid WHERE a.ts > t.T0 - INTERVAL 14 DAY AND a.ts <= t.T0 + INTERVAL 8 DAY""").df()
def dbwin(lo_s, hi_s, name):
    w = dbp[(dbp.ds > lo_s) & (dbp.ds <= hi_s) & (dbp.status == "started")]
    feat[name + "_pics"] = w.groupby("otx").picture_id.nunique().reindex(idx).fillna(0).values
    feat[name + "_prem"] = w[w.is_premium == True].groupby("otx").picture_id.nunique().reindex(idx).fillna(0).values
    feat[name + "_free"] = w[w.is_premium == False].groupby("otx").picture_id.nunique().reindex(idx).fillna(0).values
dbwin(60, 3600, "db1h"); dbwin(60, 86400, "db24h"); dbwin(60, 259200, "db72h")
dbwin(-86400 * 7, 0, "dbpre7d"); dbwin(-86400, 0, "dbpre24")

# ------------------------------------------------------------------ assemble
feat.index.name = "otx"
F = B.merge(feat.reset_index(), on="otx", how="left")
F["hrs_inst"] = F.hours_acct_to_T0
F["hrs_inst_bucket"] = pd.cut(F.hrs_inst, [-1e9, 1, 24, 168, 1e9], labels=["<1h", "1-24h", "1-7d", ">=7d"], right=False)
F["storefront_grp"] = np.where(F.storefront == "USA", "USA", np.where(F.storefront.isin(["GBR", "CAN", "AUS", "NZL", "IRL"]), "other_english", "other"))
F["has_ga"] = (F.pre24_n_any + F.post24h_n_any + F.post7d_n_any + F.pre72_n_any > 0).astype(int)
F["hour_block_utc"] = pd.cut(F.hr_utc, [-1, 5, 11, 17, 23], labels=["00-05", "06-11", "12-17", "18-23"])
F["appv_grp"] = np.where(F.app_ver.isna(), "NA", np.where(F.app_ver.isin(["2.1.5"]), "2.1.5", np.where(F.app_ver.isin(["2.1.4"]), "2.1.4", "other")))
F["t_split"] = np.where(F.T0 < pd.Timestamp("2026-09-15"), "before_15sep", "from_15sep")
F.to_parquet(OUT / "features.parquet")
L(f"features.parquet rows={len(F)} cols={F.shape[1]}")
L("GA4 presence: has_ga=" + str(int(F.has_ga.sum())) + " in_app_buy=" + str(int(F.in_app_buy.sum())) + " pay_event=" + str(int(F.pay_event.sum())))
L("gate groups:\n" + F.gate_grp.value_counts().to_string())
L("gate_src:\n" + F.gate_src.fillna('NA').value_counts().to_string())
L("hrs bucket:\n" + F.hrs_inst_bucket.value_counts().sort_index().to_string())
L("dev_cat:\n" + F.dev_cat.fillna('NA').value_counts().to_string())
L("app_ver:\n" + F.app_ver.fillna('NA').value_counts().to_string())
L("reinstall_hint: " + str(int(F.reinstall_hint.sum())))
L("inst_in_cov: " + str(int(F.inst_in_cov.sum())) + "  ok7d: " + str(int(F.ok7d.sum())))
L("noti_first (inst in cov):\n" + F.noti_first.fillna('NA').value_counts().to_string())
(OUT / "features_log.txt").write_text("\n".join(log), encoding="utf-8")
