"""lm_features.py -- derives analysis columns from features.parquet and defines the feature registry (module buyer_landmark)."""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import warnings
warnings.simplefilter("ignore")
import numpy as np
import pandas as pd
from lm_lib import OUT

POST_TAGS = {1: "post1h_", 24: "post24h_", 72: "post72h_"}
DB_TAGS = {1: "db1h", 24: "db24h", 72: "db72h"}


def load():
    F = pd.read_parquet(OUT / "features.parquet").copy()
    F["gate_grp"] = F.gate_grp.where(F.gate_src != "remove_ads", "app_level")
    ia = F.in_app_buy == 1
    # ---- pre-purchase block --------------------------------------------------------------------------------------
    F["log_hrs_inst"] = np.log1p(F.hrs_inst.clip(lower=0))
    F["hrs_ge7d"] = (F.hrs_inst >= 168).astype(float)
    F["hrs_lt1h"] = (F.hrs_inst < 1).astype(float)
    F["hrs_ge7d_vs_lt1h"] = np.where(F.hrs_inst >= 168, 1.0, np.where(F.hrs_inst < 1, 0.0, np.nan))
    F["offer_vs_monthly"] = np.where(F.plan_first == "yearly_offer", 1.0, np.where(F.plan_first.isin(["monthly", "weekly"]), 0.0, np.nan))
    F["is_yearly_reg"] = (F.plan_first == "yearly").astype(float)
    F["obd_skip_any"] = np.where(F.obd_skips.notna(), (F.obd_skips > 0).astype(float), np.nan)
    F["log_obd_clicks"] = np.log1p(F.obd_clicks)
    F["pre24_pw_ge3"] = (F.pre24_pw_views >= 3).astype(float)
    F["log_pre24_pw_views"] = np.log1p(F.pre24_pw_views)
    F["log_pre7d_pw_views"] = np.log1p(F.pre7d_pw_views)
    F["log_preall_pw_views"] = np.log1p(F.preall_pw_views)
    F["pre24_pw_src_n_"] = F.pre24_pw_src_n
    F["log_pre24_intro_shown"] = np.log1p(F.pre24_intro_shown)
    F["log_pre24_pw_exit"] = np.log1p(F.pre24_pw_exit)
    F["log_pre24_pkg_click"] = np.log1p(F.pre24_pkg_click)
    F["log_t_first_pw_7d_h"] = np.log1p(F.t_first_pw_7d_h)
    F["pw_first_onb"] = np.where(F.pw_first_src.notna(), (F.pw_first_src == "onboarding").astype(float), np.nan)
    F["gate_onboarding"] = np.where(ia, (F.gate_grp == "onboarding").astype(float), np.nan)
    F["gate_content"] = np.where(ia, (F.gate_grp == "content_gate").astype(float), np.nan)
    F["gate_app_level"] = np.where(ia, (F.gate_grp == "app_level").astype(float), np.nan)
    F["gate_intro_surface"] = np.where(ia, (F.gate_grp == "intro_surface").astype(float), np.nan)
    F["gate_type_intro"] = np.where(F.pay_event == 1, (F.gate_type == "intro_offer").astype(float), np.nan)
    for w in ("pre24_", "pre7d_"):
        F["log_" + w + "col_min"] = np.log1p(F[w + "col_min"])
        F["log_" + w + "pics"] = np.log1p(F[w + "pics"])
        F["log_" + w + "col_sess"] = np.log1p(F[w + "col_sess"])
        F["log_" + w + "prem_sess"] = np.log1p(F[w + "prem_sess"])
        F["log_" + w + "n_active"] = np.log1p(F[w + "n_active"])
        F[w + "any_color"] = np.where(F[w + "color_any"].notna(), (F[w + "color_any"] > 0).astype(float), np.nan)
    F["log_pre7d_col_done"] = np.log1p(F.pre7d_col_done)
    F["log_pre7d_n_ga_sess"] = np.log1p(F.pre7d_n_ga_sess)
    F["appv_215"] = np.where(F.app_ver.notna(), (F.app_ver == "2.1.5").astype(float), np.nan)
    F["tablet"] = F.tablet
    F["has_email"] = F.has_email.astype(float)
    F["resub_f"] = F.resub.astype(float)
    F["us_f"] = F.us.astype(float)
    F["is_offer_f"] = F.is_offer.astype(float)
    F["weekend_utc_f"] = F.weekend_utc.astype(float)
    F["reinstall_f"] = F.reinstall_hint.astype(float)
    F["acct_ev_pre_f"] = F.acct_ev_pre.astype(float)
    F["noti_allow_last"] = F.noti_allow_last
    # ---- post block ---------------------------------------------------------------------------------------------------
    for L, t in POST_TAGS.items():
        F[t + "color_any_bin"] = (F[t + "color_any"] > 0).astype(float)
        F[t + "active_bin"] = (F[t + "n_active"] > 0).astype(float)
        F[t + "any_bin"] = (F[t + "n_any"] > 0).astype(float)
        F[t + "launch_bin"] = (F[t + "n_launch"] > 0).astype(float)
        F[t + "pw_any"] = (F[t + "pw_views"] > 0).astype(float)
        F[t + "free_seen_any"] = (F[t + "free_seen"] > 0).astype(float)
        for c in ("col_min", "n_active", "pics", "col_sess", "prem_sess", "free_sess", "n_ga_sess", "n_launch", "comm_act", "cn_click"):
            F["log_" + t + c] = np.log1p(F[t + c])
        F[t + "prem_share"] = np.where(F[t + "col_sess"] > 0, F[t + "prem_sess"] / F[t + "col_sess"].where(F[t + "col_sess"] > 0), np.nan)
        d = DB_TAGS[L]
        F["log_" + d + "_prem"] = np.log1p(F[d + "_prem"])
        F["log_" + d + "_free"] = np.log1p(F[d + "_free"])
    F["t_split"] = np.where(F.T0 < pd.Timestamp("2026-09-15"), "before_15sep", "from_15sep")
    F["plan_grp"] = F.plan_first.replace({"weekly": "monthly"})
    return F.copy()


# (column, label, kind) -- kind: bin (OR) | num (OR per SD of an already log-transformed or raw numeric column)
PRE_FEATURES = [
    ("hrs_ge7d", "Purchase >=7 d after account creation (vs <7 d)", "bin"),
    ("hrs_lt1h", "Purchase <1 h after account creation", "bin"),
    ("log_hrs_inst", "log(1+hours account creation to purchase)", "num"),
    ("first_session_buy", "Purchase in first GA4 session", "bin"),
    ("obd_done", "Onboarding completed before purchase (installs in coverage)", "bin"),
    ("obd_skip_any", "Skipped >=1 onboarding step (installs in coverage)", "bin"),
    ("log_obd_clicks", "log(1+onboarding clicks)", "num"),
    ("obd_themes_n", "Number of themes chosen in onboarding", "num"),
    ("noti_allow_first", "Notifications allowed at first prompt", "bin"),
    ("noti_allow_last", "Notifications allowed (latest state before purchase)", "bin"),
    ("log_pre24_pw_views", "log(1+paywall_scr_view in 24 h before purchase)", "num"),
    ("pre24_pw_ge3", ">=3 paywall_scr_view in 24 h before purchase", "bin"),
    ("log_pre7d_pw_views", "log(1+paywall_scr_view in 7 d before purchase)", "num"),
    ("log_preall_pw_views", "log(1+paywall_scr_view since install)", "num"),
    ("pre24_pw_src_n_", "Distinct paywall sources in 24 h before purchase", "num"),
    ("log_pre24_intro_shown", "log(1+paywall_intro_offer_shown 24 h)", "num"),
    ("log_pre24_pw_exit", "log(1+paywall_exit_click 24 h)", "num"),
    ("log_pre24_pkg_click", "log(1+paywall_package_click 24 h)", "num"),
    ("log_t_first_pw_7d_h", "log(1+hours first paywall view (7 d window) to purchase)", "num"),
    ("pw_first_onb", "First paywall seen = onboarding (installs in coverage)", "bin"),
    ("gate_onboarding", "Purchase gate = onboarding paywall", "bin"),
    ("gate_content", "Purchase gate = content gate (premium_pic/palette/collection/blank_canvas/demo_brush/after_fm_session)", "bin"),
    ("gate_app_level", "Purchase gate = app_launch/app_bar/home_banner", "bin"),
    ("gate_intro_surface", "Purchase gate = intro_floating_button/intro_offer_paywall", "bin"),
    ("gate_type_intro", "paywall_payment_complete with p_type=intro_offer", "bin"),
    ("log_pre24_col_min", "log(1+colouring minutes in 24 h before purchase)", "num"),
    ("log_pre24_pics", "log(1+pictures started in 24 h before purchase)", "num"),
    ("log_pre24_col_sess", "log(1+colouring sessions in 24 h before purchase)", "num"),
    ("log_pre24_prem_sess", "log(1+premium-picture sessions in 24 h before purchase)", "num"),
    ("pre24_any_color", "Any colouring in 24 h before purchase", "bin"),
    ("log_pre7d_col_min", "log(1+colouring minutes in 7 d before purchase)", "num"),
    ("log_pre7d_pics", "log(1+pictures started in 7 d before purchase)", "num"),
    ("log_pre7d_col_sess", "log(1+colouring sessions in 7 d before purchase)", "num"),
    ("log_pre7d_col_done", "log(1+completed sessions in 7 d before purchase)", "num"),
    ("log_pre7d_n_ga_sess", "log(1+GA4 sessions in 7 d before purchase)", "num"),
    ("pre7d_any_color", "Any colouring in 7 d before purchase", "bin"),
    ("tablet", "Tablet (dev_cat=tablet)", "bin"),
    ("os_major", "iOS major version", "num"),
    ("appv_215", "App version 2.1.5 (vs older)", "bin"),
    ("us_f", "Storefront USA", "bin"),
    ("has_email", "Has email (DB snapshot 05/10, may postdate purchase)", "bin"),
    ("acct_ev_pre_f", "Any signin/signup event before purchase", "bin"),
    ("reinstall_f", "Reinstall hint (first_open>1 / several device rows / first_open_time gap)", "bin"),
    ("resub_f", "Resubscribe (RESUBSCRIBE kind)", "bin"),
    ("is_offer_f", "Plan yearly_offer (vs all other plans)", "bin"),
    ("is_yearly_reg", "Plan yearly (regular price)", "bin"),
    ("offer_vs_monthly", "yearly_offer vs monthly (yearly regular excluded)", "bin"),
    ("hrs_ge7d_vs_lt1h", "Purchase >=7 d vs <1 h after account creation (middle buckets excluded)", "bin"),
    ("weekend_utc_f", "Weekend purchase (UTC)", "bin"),
    ("local_night", "Purchase 22:00-06:00 local (storefront-offset proxy)", "bin"),
    ("local_weekend", "Weekend purchase local (proxy)", "bin"),
]
CAT_FEATURES = ["gate_grp", "hrs_inst_bucket", "storefront_grp", "appv_grp", "hour_block_utc", "plan_first"]


def post_features(L):
    t = POST_TAGS[L]
    d = DB_TAGS[L]
    return [
        (t + "color_any_bin", f"Any colouring after paying (60 s-{L} h)", "bin"),
        (t + "active_bin", f"Any user-driven event after paying (60 s-{L} h)", "bin"),
        (t + "launch_bin", f"App re-opened (splash/session_start) in 60 s-{L} h", "bin"),
        (t + "pw_any", f"Saw paywall_scr_view after paying (60 s-{L} h)", "bin"),
        (t + "free_seen_any", f"App still tags user_type=free after paying (60 s-{L} h)", "bin"),
        ("log_" + t + "col_min", f"log(1+colouring minutes 60 s-{L} h after purchase)", "num"),
        ("log_" + t + "n_active", f"log(1+user-driven events 60 s-{L} h)", "num"),
        ("log_" + t + "pics", f"log(1+pictures started 60 s-{L} h)", "num"),
        ("log_" + t + "col_sess", f"log(1+colouring sessions 60 s-{L} h)", "num"),
        ("log_" + t + "prem_sess", f"log(1+premium-picture sessions 60 s-{L} h)", "num"),
        ("log_" + t + "free_sess", f"log(1+free-picture sessions 60 s-{L} h)", "num"),
        (t + "prem_share", f"Share of premium-picture sessions among colouring sessions 60 s-{L} h", "num"),
        ("log_" + t + "n_ga_sess", f"log(1+GA4 sessions 60 s-{L} h)", "num"),
        ("log_" + t + "n_launch", f"log(1+app opens 60 s-{L} h)", "num"),
        ("log_" + t + "comm_act", f"log(1+community actions 60 s-{L} h)", "num"),
        ("log_" + t + "cn_click", f"log(1+color_number_click 60 s-{L} h)", "num"),
        ("log_" + d + "_prem", f"[DB] log(1+premium pictures started 60 s-{L} h)", "num"),
        ("log_" + d + "_free", f"[DB] log(1+free pictures started 60 s-{L} h)", "num"),
    ]
