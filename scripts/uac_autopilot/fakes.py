"""Đồ giả cho MỌI selftest của UAC Autopilot — không mạng, không chạm cây dữ liệu thật.

Ba thứ:
1. `fake_root(...)`  — dựng một GỐC REPO GIẢ trong thư mục tạm (config/projects.json chỉ có sản
   phẩm giả ZZ + YY, data_scopes, policy mẫu, control file, khoá runner giả, approvers giả) rồi
   bật nó qua biến môi trường CLAUDE_PROJECT_DIR (registry.repo_root() đọc biến này) và xoá bộ
   nhớ đệm của registry/product. Ra khỏi khối `with` thì trả lại môi trường cũ.
2. `FakeGoogleAdsClient` — Google Ads giả, cùng giao thức `types.GoogleAdsClient`. `transport`
   cùng chữ ký với `google_ads_update.requests_transport` nên executor gọi THẲNG writer
   (`google_ads_update.execute(..., transport=client.transport, sleep=client.sleep, creds=client.creds)`)
   — mọi guard cấp writer vẫn chạy. Lệnh ghi thật chỉ đổi trạng thái trong bộ nhớ.
3. `FakeMailbox` — hộp thư giả (thư trả lời có header xác thực giả) cho approvals.

Dữ liệu kịch bản (`make_scenario`) ghi CSV đúng tên file + tên cột của `google_ads_pull.py`
(`--by-app`) vào cây sản phẩm giả, để facts.py đọc như đọc dữ liệu thật.

Giá trị ở đây là GIẢ có chủ ý (tài khoản 111…, app com.example.*, tiền tệ XYZ, thị trường M1/M2,
handle Zz*) — không phải giá trị của sản phẩm thật nào.
"""
from __future__ import annotations

import contextlib
import csv
import json
import math
import os
import random
import re
import shutil
import socket
import sys
import tempfile
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Mapping, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402

REAL_ROOT = _SCRIPTS.parent            # gốc repo thật — CHỈ để chép file cấu hình chung (không theo sản phẩm)
MICROS = 1_000_000

FAKE_CODE = "ZZ"
FAKE_OTHER_CODE = "YY"                 # sản phẩm giả thứ hai dùng chung tài khoản (phép thử "mượn số")
FAKE_ACCOUNT = "1110000001"
FAKE_ACCOUNT_OTHER = "2220000001"      # tài khoản đăng nhập trực tiếp của YY
FAKE_APP = "com.example.zz"
FAKE_APP_IOS = "900000001"
FAKE_OTHER_APP = "com.example.yy"
FAKE_CURRENCY = "XYZ"
FAKE_TZ = "Etc/GMT-7"
FAKE_DOMAIN = "example.test"
FAKE_BOT = f"uac-bot@{FAKE_DOMAIN}"
FAKE_HUMAN = f"pic@{FAKE_DOMAIN}"
FAKE_MAILBOX = "zz-bot"
FAKE_AS_OF = date(2026, 11, 6)
CELL_M1 = "M1|android|install"
CELL_M2 = "M2|android|install"
INSTALL_GOAL = "OPTIMIZE_INSTALLS_TARGET_INSTALL_COST"
INSTALL_ACTION = "customers/1110000001/conversionActions/7001"
INAPP_ACTION = "customers/1110000001/conversionActions/7002"

# --------------------------------------------------------------------------- policy mẫu
# Bộ khoá CHUẨN của config/uac_autopilot.json. Số = số của plan (v0, hiệu chỉnh ở shadow).
# config/uac_autopilot.json thật phải có ĐÚNG bộ khoá này (+ luật làm tròn theo tiền tệ thật).
SAMPLE_POLICY: dict[str, Any] = {
    "_doc": "Chính sách engine UAC Autopilot (mẫu selftest). Khối sản phẩm chỉ được SIẾT.",
    "schema_version": 1,
    "global": {
        "kill_switch": False,
        "runner_host": "FAKE-RUNNER",
        "runner_user": "uacrunner",
        "schedule_tz": "Etc/GMT-7",
        "api_ops_daily_budget": 500,
        "api_ops_reserved_safety": 100,
        "dead_man_days": 7,
        "no_auto_increase_weekdays": ["FRI", "SAT", "SUN"],
        "no_auto_increase_last_days_of_month": 2,
        "increase_window": ["10:00", "17:00"],
        "holidays": [],
        "freeze_windows": [],
        "season_window_days": 14,
        "freeze_calendar_kinds": ["ngay_le", "tuyen_sinh"],
        "freeze_calendar_shared_kinds": ["ngay_le"],
        "automation_client_types": ["RECOMMENDATIONS", "RECOMMENDATIONS_SUBSCRIPTION", "AUTOMATED_RULE",
                                    "SCRIPTS", "INTERNAL_TOOL"],
        "human_client_types": ["GOOGLE_ADS_WEB_CLIENT", "GOOGLE_ADS_MOBILE_APP", "GOOGLE_ADS_EDITOR"],
        "reconcile_executed_grace_hours": 24,
        "quality": {"cadence": "weekly", "weekly_run": {"dow": "THU", "time": "13:45"}},
    },
    "_default": {
        "windows": {"settle_lag_days": 2, "settle_lag_days_ios": 4, "cpi_short_days": 7, "cpi_long_days": 14,
                    "cpi_ref_days": 28, "facts_days": 60},
        "integrity": {"min_daily_coverage": 0.98, "install_action_min_share": 0.98,
                      "ga4_ratio_bands": {"first_open": [0.85, 1.05], "play_download": [0.75, 1.00]},
                      "ga4_ratio_mode": "correlational", "ga4_ratio_collapse_x": 0.5,
                      "ga4_table_min_ratio_7d": 0.85, "conv_action_change_freeze_days": 14,
                      "zero_conv_brake_x_spend7": 0.5, "zero_conv_brake_x_tcpa": 10,
                      "cell_user_ads_gap_max": 0.05},
        "metrics": {"ci_z80": 1.28, "binding_b_min": 0.92, "slack_b_max": 0.87, "u7_budget_limited": 0.90,
                    "eps_prior": 2.0, "mcpi_min_z": 2.0, "phi_floor": 1.0},
        "regime": {"scale_below_b": 0.85, "cpi_down_from_b": 0.95, "hysteresis": 0.03,
                   "envelope_front_load_x": 1.10},
        "diagnose": {"d04_cpi7_lo80_x_kpi": 1.15, "d04_cpi14_x_kpi": 1.10, "d05_cpi7_x_tcpa": 1.15,
                     "d06_tcpa_gap": 0.20, "d08_min_spend_x_tcpa": 1.0, "d10_onboarding_x_median": 0.5,
                     "d11_ipm_drop": -0.20, "d11_cpm_band": 0.10, "d12_ipm_x_median": 0.5,
                     "d12_min_impr": 20000, "d12_min_installs": 30, "d12_dead_slot_share": 0.10,
                     "d13_offgeo_spend_share": 0.05, "d13_country_cpi_x_kpi": 1.3, "d14_network_shift_pp": 15,
                     "d15_budget_x_tcpa": 50, "d17_pace_max": 0.95, "d17_cpi_month_x_kpi": 0.90,
                     "d18_learning_days": 14},
        "brake": {"x_budget": 0.5, "x_spend7": 0.5, "floor_x_tcpa": 10, "restore_ok_days": 2,
                  "restore_cpi_x_pre": 1.2, "restore_cvr_drop_max": 0.20},
        "quality_rules": {"red_rollback_days": 7, "red_persist_weeks_for_cut": 2, "red_cut_pct": -20},
        "repair": {"min_conv7": 30, "u7_target_bound": 0.80, "tcpa_step_pct": -10, "budget_step_pct": -20,
                   "pause_cpi14_x_kpi": 1.5, "pause_days": 14, "pause_min_spend14_x_kpi": 10},
        "scale": {"cpi7_max_x_kpi": 0.85, "cpi14_max_x_kpi": 0.90, "cpi7_hi80_max_x_kpi": 1.00,
                  "mcpi_max_x_kpi": 1.00, "budget_step_pct": 20, "step_spacing_days": 7, "cum_max_pct": 50,
                  "cum_window_days": 21, "saturation_cpi_rise_pct": 15, "saturation_pause_days": 28},
        "bid_scale": {"cpi7_max_x_kpi": 0.80, "tcpa_step_pct": 10, "tcpa_new_max_x_kpi": 0.90,
                      "budget_over_spend_trim_x": 1.5},
        "volume": {"tcpa_step_pct": 5, "budget_step_pct_min": 10, "budget_step_pct_max": 20},
        "pressure": {
            "tiers": [{"min_ipd": 300, "step_pct": -5.0, "cadence_days": 7, "class": "AUTO"},
                      {"min_ipd": 50, "step_pct": -7.5, "cadence_days": 14, "class": "AUTO"},
                      {"min_ipd": 15, "step_pct": -10.0, "cadence_days": 21, "class": "T1"}],
            "slack_target_x_cpi14": 1.05, "slack_auto_max_pct": 10, "slack_t1_max_pct": 15,
            "pace_min": 1.00, "pace_min_if_cheap": 0.95, "cheap_cpi_x_kpi": 0.80,
            "display_yt_share_max_pp": 8, "search_cvr_drop_max": 0.10,
            "floor_x_kpi": 0.5, "floor_x_pre_autopilot_cpi": 0.8,
            "verdict": {"keep_eps_max": 2.0, "marginal_eps_max": 3.5, "cpr3_worse_max": 0.10,
                        "ladder_min_net_volume": 0.85, "floor_memory_days": 28, "stop_after_bad_verdicts": 2,
                        "stop_days": 28}},
        "realloc": {"share_pct": 10, "cpi_ratio_max": 0.80},
        "value": {"auto_tcpa_cap_x_kpi": 0.90},
        "envelope_expand": {"cpi14_hi80_max_x_kpi": 0.85, "green_periods": 2, "t2_max_pct": 20},
        "ratchet": {"cpi_month_max_x_kpi": 0.85, "spend_min_share": 0.95, "kpi_next_x_cpi": 1.05,
                    "max_cut_per_quarter_pct": 10},
        "anti_oscillation": {"reverse_window_days": 28, "max_tcpa_changes_14d": 2, "r5_r6_spacing_days": 21,
                             "avoid_reverted_band_pct": 3, "avoid_reverted_days": 28},
        "auto_caps": {"budget_down_pct": 20, "budget_up_pct": 20, "tcpa_up_pct": 10,
                      "cum28_tcpa_auto_pct": 15, "cum28_tcpa_total_pct": 25,
                      "cum28_budget_auto_x": 1.5, "cum28_budget_total_x": 2.0, "veto_minutes": 120},
        "tiers": {"t1_tcpa_max_x_kpi": 1.00, "t2_tcpa_max_x_kpi": 1.10, "t3_tcpa_max_x_kpi": 1.20,
                  "t2_overspend_max_pct": 20, "t3_overspend_max_pct": 30},
        "cooldown_days": {"tcpa": 7, "tcpa_min_conv_since": 100, "tcpa_low_volume": 14, "low_volume_ipd": 15,
                          "budget": 7, "after_rollback": 14, "human_lever": 14, "human_other_lever": 3,
                          "human_asset_tcpa": 3},
        "caps": {"per_campaign_day": 1, "per_product_day": 5, "per_account_day": 10, "stagger_share_3d": 0.40,
                 "rule_disable_human_reverts_30d": 2},
        "sanity": {"tcpa_x_cpi28": [0.3, 3.0], "budget_x_spend_avg": [0.2, 5.0]},
        "rounding": {"XYZ": {"target_cpa": [[5.0, 0.01], [None, 0.1]],
                             "daily_budget": [[1000.0, 1.0], [None, 10.0]]}},
        "eligibility": {"auto_platforms": ["android"], "bidding": ["TARGET_CPA"], "goal_types": [INSTALL_GOAL],
                        "allowed_statuses": ["ENABLED"],
                        "blocked_primary_status": ["NOT_ELIGIBLE", "REMOVED", "ENDED"]},
        "quality": {"min_n_state": 500, "pool_min_n": 1600, "pool_max_days": 14, "baseline_weeks": 8,
                    "attach_rate_min": 0.85,
                    "r1": {"amber": {"z": -2.0, "rel": -0.10, "abs_pp": 1.5}, "red": {"z": -3.0, "rel": -0.20}},
                    "r3": {"amber": {"z": -2.0, "rel": -0.15, "abs_pp": 1.0}, "red": {"z": -3.0, "rel": -0.25}},
                    "aux_drop_amber": -0.25, "organic_z": -1.5, "organic_share_of_drop": 0.5,
                    "release_share": 0.5, "target_false_alarm": 0.05, "cusum": {"k": 0.5, "h": 4.0},
                    "week_staleness_days": 5},
        "watch": {"budget_up_eval_days": [3, 7], "mcpi_full_revert_x_kpi": 1.2, "mcpi_half_revert_x_kpi": 1.0,
                  "pace_overspend_x": 1.15, "red_after_change_days": 7},
        # mẫu selftest để TẮT (file thật bật) — phép thử tự kích hoạt tự bật; mọi phép thử cũ giữ đường thư KICHHOAT
        "activation": {"auto_by_holder": False},
        "approval": {"ttl_hours": 24, "poll_minutes": 30, "reject_suppress_days": 7, "max_commands_per_mail": 5,
                     "require_dkim": True, "require_spf": True, "renotify_days": 3,
                     "company_domains": [FAKE_DOMAIN],
                     "nl": {"enabled": True, "model": "fake-model", "timeout_s": 60, "max_chars": 2000,
                            "max_llm_calls_per_poll": 20, "max_items_per_mail": 10, "confirm_ttl_hours": 24,
                            "require_consensus_for_increase": True, "allow_amend": True, "min_confidence": 0.8,
                            "max_seconds_per_poll": 300, "rules": True}},
        "feasibility": {"min_days": 14, "at_risk_min_days": 7, "min_tighten_steps": 2, "gap_tol": 0.05,
                        "window_days": 14, "lookback_days": 28, "ladder_min_net_volume": 0.85,
                        "net_volume_window_days": 7, "z80": 1.2816, "phi": 1.0, "curve_min_points": 3,
                        "curve_min_spread": 1.1, "curve_settle_days": 1, "curve_min_segment_days": 3,
                        "prior_epsilon": 0.5, "volume_floor_x_baseline": 0.5, "hard_max_cpi_x_kpi": 2.0,
                        "kpi_up_max_pct": 30, "kpi_override_max_x": 1.3, "review_after_infeasible_days": 7,
                        "underdelivery_pace_max": 0.85, "underdelivery_min_days": 10, "baseline_days": 28,
                        "baseline_lookback_days": 60, "blocked_lookback_days": 7, "collapse_x_baseline": 0.5,
                        "collapse_zero_spend_days": 3, "review_t2_max_kpi_up_pct": 15},
        "value_guard": {"window_days": 28, "settle_lag_days": 3, "band_min": 0.10, "band_cv_mult": 1.0, "gain": 0.5,
                        "elasticity_prior": 0.24, "step_max_pct": 15, "k_min": 0.70, "k_max": 1.20,
                        "infeasible_ratio": 0.6, "infeasible_weeks": 4, "stale_max_days": 7,
                        "min_spend_x_plan": 0.6, "cadence_days": 7},
        "text_swap": {"enabled": True, "class": "AUTO",
                      "plan_weekdays": ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"], "low_label_days": 14,
                      "impr_share_x_equal": 0.5, "share_days": 28, "min_conv_28d": 100, "human_quiet_days": 14,
                      "max_swaps_per_ad_days": 14, "max_swaps_per_campaign_28d_share": 0.2, "max_slots_per_run": 1,
                      "candidates_per_slot": 3, "watch_hours": [24, 72], "eval_days": 14,
                      "eval_min_impr_share_x_pred": 0.5, "eval_cpi_worse_max_pct": 20, "data_max_age_days": 3,
                      "caps_max_share": 0.5, "llm": {"model": "fake-model", "timeout_s": 120}},
        # SPEC v3 (LuongTD 11/11/2026): ngân sách v3 §B.3.9, đổi khung §C.4.3, test key content §D.10
        "scale_v3": {"hit_ratio": 0.95, "hit_days_min": 4, "hit_days_strong": 6, "min_data_days": 5,
                     "hit_days_min_post_change": 3, "use_budget_constrained": True, "constrained_min_hit_days": 2,
                     "u7_min": 0.90, "cpi7_lt_target": True, "cpi7_max_x_kpi": 1.00, "cpi14_max_x_kpi": 1.00,
                     "strong_cpi7_hi80_max_x_kpi": 1.00, "strong_cpi14_max_x_kpi": 0.90, "step_pct": 10,
                     "strong_step_pct": 20, "min_step_pct": 5, "quality_missing_max_step_pct": 10,
                     "spacing_days_after_10": 3, "spacing_days_after_20": 7, "ladder_gap_days": 7, "ladder_max_pct": 30,
                     "ladder_hold_days": 7, "eval_window_days": 14, "anchor_floor_days": 28, "min_spend_response": 0.30,
                     "response_window_days": 3, "response_block_days": 14, "marginal_cpi_max_x_kpi": 1.00,
                     "precedent_min_events": 3, "precedent_window_days": 365, "revert_rise_floor_pct": 5,
                     "revert_rise_cap_pct": 15, "propose_step_pct": 30, "propose_cpi7_hi80_max_x_kpi": 0.90,
                     "trim_after_days": 14, "trim_budget_x_spend": 1.5, "trim_to_x_spend": 1.25,
                     "saturation_seed_from_history": True, "saturation_seed_window_days": 90,
                     "precedent_portfolio_x": 1.61},
        "scale_v3_down": {"cpi7_over_x_target": 1.10, "cpi14_over_x_kpi": 1.00, "step_pct": -10, "strong_step_pct": -20},
        "structure": {"enabled": True,
                      "caps": {"campaigns": {"1d": 1, "7d": 2, "30d": 4}, "ad_groups": {"1d": 2, "7d": 6, "30d": 20},
                               "per_campaign_ad_groups": 30, "per_clone_ad_groups": 3, "status_writes_1d": 10},
                      "new_thing_eval_days": 21, "burn_in_days": 7,
                      "new_thing_kill": {"zero_conv_spend_x_tcpa": 10, "early_lo80_x_kpi": 1.5,
                                         "early_min_matured_days": 7},
                      "loser_lo80_x_kpi": 1.2, "disapproved_retry_max_30d": 2, "regen_max_generations": 3,
                      "regen_relock_days": 90, "overlap_pause_after_conversions": 100, "veto_minutes_create": 120},
        "testing": {"enabled": True, "max_share_month": 0.20, "default_days": 21, "min_days": 21, "max_days": 28,
                    "extend_once": True, "extend_max_days": 14, "extend_step_days": 7, "delta_target": 0.20,
                    "win_margin_x_kpi": 1.20, "kill_cpi_x_kpi": 1.5, "kill_min_matured_days": 7,
                    "zero_conv_spend_x_tcpa": 10, "burn_in_days": 7, "data_lag_days": 3, "camp_min_budget_x_tcpa": 50,
                    "adgroup_share_prior": 0.05, "adgroup_min_share_x_equal": 0.5, "volume_min_ratio": 0.5,
                    "volume_min_scored_days": 7, "cannibal_min_incr_ratio": 0.5, "require_media": True,
                    "win_keep_until_decision": True, "merge_fallback_after_days": 42, "max_open_per_cell": 1,
                    "max_open_per_product": 2, "warn_mde_max": 0.50, "confirm_ttl_hours": 72,
                    "core_protect_cpi7_x_kpi": 1.15},
    },
}

# --------------------------------------------------------------------------- khai báo giả
def sample_projects() -> dict[str, Any]:
    return {
        "_doc": "registry GIẢ cho selftest UAC Autopilot",
        "focus_project": FAKE_CODE,
        "default_project": FAKE_CODE,
        "strict_product_scope": True,
        "env_overrides": {"project": "PROJECT_CODE"},
        "projects": {
            FAKE_CODE: {
                "name": "Synthetic ZZ", "active": True, "tier": "test",
                "google_ads_customer_id": FAKE_ACCOUNT, "google_ads_accounts": [FAKE_ACCOUNT],
                "play_package": FAKE_APP, "asc_app_id": FAKE_APP_IOS,
                "google_uac_autopilot": True, "uac_autopilot_mailbox": FAKE_MAILBOX,
                "markets": ["M1", "M2"], "taxonomy": {"language": "xx"},
            },
            FAKE_OTHER_CODE: {
                "name": "Synthetic YY", "active": True, "tier": "test",
                "google_ads_customer_id": FAKE_ACCOUNT, "google_ads_accounts": [FAKE_ACCOUNT],
                "play_package": FAKE_OTHER_APP, "markets": ["M1"], "taxonomy": {"language": "xx"},
            },
        },
    }


FAKE_CORE_THEME = "lexicon"            # chủ đề cốt lõi GIẢ của ZZ (product_core)
FAKE_CORE_TERM = "glossary"            # thuật ngữ giả (en) mang chủ đề
FAKE_FORBIDDEN = "forbiddenword"       # chữ cấm giả (scope uac_text)


def sample_product_core(code: str = FAKE_CODE, *, status: str = "FINAL") -> dict[str, Any]:
    """product_core GIẢ (SPEC v2 §A): một keyword bảo vệ ở M1, chủ đề 'lexicon' (≥ 1 headline + ≥ 1 description mỗi
    camp), một chữ cấm. Từ vựng là token giả — không phải đặc tính của sản phẩm thật nào."""
    return {
        "product": code, "schema_version": 1, "status": status, "_sources": ["fakes.sample_product_core"],
        "protected_keywords": [
            {"id": "lexicon-m1", "pattern": "zed glossary", "match": "contains", "markets": ["M1"],
             "theme": FAKE_CORE_THEME, "never": ["pause", "negative"], "min_enabled_per_market": 1,
             "bid_floor": {"x_cpt28": 1.0, "min_usd": None}, "max_spend_share_cell": 0.35,
             "escalate_cpi_x_kpi": 2.0}],
        "core_themes": [
            {"name": FAKE_CORE_THEME, "terms": {"en": [FAKE_CORE_TERM, "wordbook"], "vi": ["sổ từ"]},
             "uac": {"min_text_assets": {"HEADLINE": 1, "DESCRIPTION": 1}, "per": "campaign"},
             "asa": {"min_enabled_keywords_per_market": 1}}],
        "forbidden_terms": [{"pattern": rf"\b{FAKE_FORBIDDEN}\b", "scope": ["uac_text", "asa_harvest"],
                             "why": "brand safety (giả)"}],
    }


FAKE_KC_THEME = "quiz"                 # key content GIẢ (content theme product_core v2) — token giả
FAKE_KC_THEME2 = "glyph"
CELL_M1_KC = f"M1|android|install_{FAKE_KC_THEME}"   # ô thematic giả (control v2)


def sample_product_core_v2(code: str = FAKE_CODE, *, status: str = "FINAL") -> dict[str, Any]:
    """product_core v2 GIẢ (SPEC v3 §C.1): sample_product_core + hai content theme (quiz, glyph) + seeds. Token giả."""
    c = sample_product_core(code, status=status)
    c["schema_version"] = 2
    c["protected_keywords"][0]["seeds"] = {"M1": ["zed glossary pro"]}
    c["content_themes"] = [
        {"name": FAKE_KC_THEME, "label": "Luyện đề giả", "terms": {"*": [FAKE_KC_THEME], "vi": [FAKE_KC_THEME,
                                                                                              "luyện đề"]},
         "compatible_with": [FAKE_CORE_THEME], "number_whitelist": ["Q1"],
         "uac": {"min_text_assets_per_ad_group": {"HEADLINE": 1, "DESCRIPTION": 1}}},
        {"name": FAKE_KC_THEME2, "label": "Chữ viết giả", "terms": {"*": [FAKE_KC_THEME2]}}]
    c["content_theme_rules"] = {"exclusive_default": True, "core_terms_allowed_in_content_lines": True}
    return c


def sample_control_v2(code: str = FAKE_CODE, *, mode: str = "SHADOW", month: str = "2026-11") -> dict[str, Any]:
    """Control v2 GIẢ (SPEC v3 §C.2): sample_control + ô thematic M1|android|install_quiz (cha M1), opt-in đổi khung ở
    M1, camp 501 khai ad group (key content / mixed) + ad_group_plan + đòn cấu trúc, `ignore`, `unmanaged_assign`
    (509 → M1), khối structure.create. Dùng với sample_product_core_v2."""
    c = sample_control(code, mode=mode, month=month)
    c["schema_version"] = 2
    c["cells"][0]["structure"] = {"allow_create": True, "allow_test": True}
    c["cells"].append({"cell": CELL_M1_KC, "market": "M1", "platform": "android", "objective": "install",
                       "role": "thematic", "segment": FAKE_KC_THEME, "segment_kind": "key_content",
                       "parent_cell": CELL_M1, "key_content": [FAKE_KC_THEME],
                       "cpi_definition": "google_install_conversions", "multi_country": False, "countries": ["M1"],
                       "plan": [{"month": month, "kpi_cpi": 10.0, "monthly_budget": 15000.0}],
                       "end_after": "2026-12-06", "on_end": "pause", "owner_handle": "ZzLead1",
                       "structure": {"allow_create": True, "allow_test": False, "create_campaign": True,
                                     "max_new_campaigns_month": 1}})
    k501 = c["campaigns"][0]
    k501["allowed_levers"] = ["daily_budget", "target_cpa", "status", "ad_group_status", "ad_status",
                              "ad_group_create", "campaign_clone"]
    k501["text_languages"] = ["en"]
    k501["ad_groups"] = [{"ad_group_id": "7011", "name_hint": "EN quiz", "key_content": [FAKE_KC_THEME],
                          "language": "en"},
                         {"ad_group_id": "7012", "name_hint": "EN best", "mixed": True, "language": "en"}]
    k501["ad_group_plan"] = [{"key_content": [FAKE_KC_THEME2], "language": "en"}]
    c["ignore"] = ["508"]
    c["unmanaged_assign"] = {"509": CELL_M1}
    c["structure"] = {"create": {"start_tcpa_x_kpi": 0.9, "status_on_create": "PAUSED", "min_budget_x_tcpa": 50}}
    return c


def struct_created_record(*, campaign_id: str, kind: str = "campaign_clone", purpose: str = "thematic",
                          cell: str = CELL_M1_KC, key_content: Iterable[str] = (FAKE_KC_THEME,),
                          language: Optional[str] = "en", ad_group_ids: Iterable[str] = (),
                          ad_ids: Iterable[str] = (), test_id: Optional[str] = None, generation: int = 1,
                          daily_budget: Optional[float] = 500.0, end_date: Optional[str] = "2026-12-06",
                          action_id: str = "GA-ZZ-20261106-01", account: str = FAKE_ACCOUNT, app_id: str = FAKE_APP,
                          source_campaign_id: Optional[str] = "501", parent: Optional[str] = None,
                          allowed_levers: Iterable[str] = ()) -> dict[str, Any]:
    """`detail` hợp lệ của một dòng STRUCT_CREATED (đủ structops.STRUCT_CREATED_FIELDS) — intent_key / tên tính bằng
    lõi, tên khớp hợp đồng (camp: [AP] / [TEST] …_ap<intent8>; ad group: <kc>_<lang>_ap<intent8>)."""
    from autopilot_core import structops as S
    kc = list(key_content)
    intent = {"product": FAKE_CODE, "network": "GG", "kind": kind, "parent": parent or source_campaign_id or campaign_id,
              "purpose": purpose, "key_content": kc, "language": language, "market": cell.split("|")[0],
              "test_id": test_id, "generation": generation}
    ik = S.intent_key(intent)
    if kind == "ad_group_create":
        name = S.machine_name([kc[0] if kc else "mixed", language or "xx"], ik[:8], prefix="")
    else:
        name = S.machine_name([cell.split("|")[0], FAKE_CODE, "AND", kc[0] if kc else "core"], ik[:8],
                              prefix="[TEST] " if purpose == "test" else "[AP] ")
    return {"action_id": action_id, "intent_key": ik, "network": "GG", "kind": kind, "account": account,
            "campaign_id": str(campaign_id), "ad_group_ids": [str(x) for x in ad_group_ids],
            "ad_ids": [str(x) for x in ad_ids], "keyword_ids": [], "resource_names": [],
            "source_campaign_id": source_campaign_id, "cell": cell, "purpose": purpose, "test_id": test_id,
            "key_content": kc, "language": language, "name": name, "created_status": "PAUSED",
            "daily_budget": daily_budget if kind != "ad_group_create" else None,
            "end_date": end_date if kind != "ad_group_create" else None, "app_id": app_id, "tree_sha256": None,
            "generation": generation, "allowed_levers": list(allowed_levers)}


def sample_portfolio() -> dict[str, Any]:
    """config/asa_portfolio.json GIẢ: brand chủ ZZ/YY, một đối thủ — product_core tự trừ tên này."""
    return {"owner_brand_aliases": {FAKE_CODE: r"zeebrand", FAKE_OTHER_CODE: r"whybrand"},
            "sibling_brand_aliases": {}, "rival_brand_terms": r"rivalapp"}


def sample_control(code: str = FAKE_CODE, *, mode: str = "SHADOW", month: str = "2026-11") -> dict[str, Any]:
    """Control file giả: 2 ô, 3 camp được quản (501, 502 ở M1; 503 ở M2). 509 là camp người quản."""
    def camp(cid, cell, levers=("daily_budget", "target_cpa", "status"), cmode=None):
        return {"campaign_id": cid, "customer_id": FAKE_ACCOUNT, "app_id": FAKE_APP, "cell": cell,
                "allowed_levers": list(levers), "mode": cmode or mode, "owner_handle": "ZzLead1",
                "name_hint": f"{code}_M_and_{cid}", "replaces": [],
                "pre_autopilot": {"cpi28": 9.0, "tcpa": 9.5, "budget": 1500.0}}
    return {
        "_doc": "control GIẢ cho selftest",
        "schema_version": 1,
        "product": code, "mode": mode, "currency": FAKE_CURRENCY, "time_zone": FAKE_TZ,
        "accounts": [{"customer_id": FAKE_ACCOUNT}],
        "cells": [
            {"cell": CELL_M1, "market": "M1", "platform": "android", "objective": "install",
             "cpi_definition": "google_install_conversions", "multi_country": False, "countries": ["M1"],
             "plan": [{"month": month, "kpi_cpi": 10.0, "monthly_budget": 60000.0}],
             "tcpa_floor": None, "pre_autopilot_cpi": 9.0, "owner_handle": "ZzLead1"},
            {"cell": CELL_M2, "market": "M2", "platform": "android", "objective": "install",
             "cpi_definition": "google_install_conversions", "multi_country": False, "countries": ["M2"],
             "plan": [{"month": month, "kpi_cpi": 10.0, "monthly_budget": 15000.0}],
             "tcpa_floor": None, "pre_autopilot_cpi": 12.0, "owner_handle": "ZzLead1"},
        ],
        "campaigns": [camp("501", CELL_M1), camp("502", CELL_M1),
                      camp("503", CELL_M2, levers=("daily_budget", "status"))],
        "approver_tiers": {"T1": ["ZzLead1"], "T2": ["ZzLead2"], "T3": ["ZzOwner"]},
        "recipients": {"to": ["ZzLead1"], "cc": ["ZzLead2"], "t3_cc": ["ZzOwner"]},
        "no_campaign_quality_policy": "T1",
        "blackouts": [],
        "season_events": ["Kỳ thi giả M2"],
        "activation": {"control_sha": "", "policy_sha": "", "engine_sha": "", "approvers_sha": "",
                       "requested_by": None, "requested_at": None, "note": ""},
    }


def sample_approvers() -> dict[str, Any]:
    return {
        "allowed_domains": [FAKE_DOMAIN],
        "approvers": {
            "ZzLead1": {"emails": [f"lead1@{FAKE_DOMAIN}"], "max_tier": "T1", "products": [FAKE_CODE]},
            "ZzLead2": {"emails": [f"lead2@{FAKE_DOMAIN}"], "max_tier": "T2", "products": ["ALL"]},
            "ZzOwner": {"emails": [f"owner@{FAKE_DOMAIN}"], "max_tier": "T3", "products": ["ALL"]},
        },
    }


def sample_seasonal() -> dict[str, Any]:
    return {"_doc": "lịch GIẢ", "version": "fake", "markets": {
        "M1": [{"loai_moc": "ngay_le", "ten_moc": "Lễ giả M1", "ngay_bat_dau": "2026-12-24",
                "ngay_ket_thuc": "2026-12-26", "trang_thai": "đã công bố", "nguon_url": "", "cau_nguyen_van": ""}],
        "M2": [{"loai_moc": "tuyen_sinh", "ten_moc": "Kỳ thi giả M2", "ngay_bat_dau": "2026-11-20",
                "ngay_ket_thuc": "2026-11-20", "trang_thai": "đã công bố", "nguon_url": "", "cau_nguyen_van": ""}],
    }}


FAKE_SECRET_KEYS = {name: (f"fake-{name}-key-".encode() * 4)[:32] for name in T.SECRET_KEY_NAMES}


# --------------------------------------------------------------------------- gốc repo giả
@dataclass
class FakeRoot:
    root: Path
    codes: tuple[str, ...]

    def product_dir(self, code: str = FAKE_CODE) -> Path:
        return self.root / "products" / code

    def gads_dir(self, code: str = FAKE_CODE) -> Path:
        return self.product_dir(code) / "Raw Data" / "UA" / "Paid Ads" / "Google Ads"

    def control_path(self, code: str = FAKE_CODE) -> Path:
        return self.product_dir(code) / "product-info" / T.CONTROL_SUBDIR / T.CONTROL_FILE_NAME

    def policy_path(self) -> Path:
        return self.root / "config" / T.POLICY_FILE_NAME

    def secrets_dir(self) -> Path:
        return self.root.joinpath(*T.SECRETS_PARTS)

    def write_control(self, data: dict[str, Any], code: str = FAKE_CODE) -> Path:
        p = self.control_path(code)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        return p

    def core_path(self, code: str = FAKE_CODE) -> Path:
        return self.root / "products" / code / "product-info" / T.CONTROL_SUBDIR / "product_core.json"

    def write_core(self, data: "dict[str, Any] | str | None", code: str = FAKE_CODE) -> Path:
        """Ghi (dict/chuỗi thô) hoặc XOÁ (None) product_core của sản phẩm giả."""
        p = self.core_path(code)
        if data is None:
            p.unlink(missing_ok=True)
            return p
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(data if isinstance(data, str) else json.dumps(data, ensure_ascii=False, indent=1),
                     encoding="utf-8")
        return p

    def write_policy(self, data: dict[str, Any]) -> Path:
        p = self.policy_path()
        p.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        return p

    def core_settings_path(self) -> Path:
        return self.root / "config" / "autopilot_core.json"

    def write_core_settings(self, data: "dict[str, Any] | str | None") -> Path:
        """Ghi (dict/chuỗi thô) hoặc XOÁ (None) config/autopilot_core.json của gốc giả (runner chung, công tắc dừng,
        approval_people). Mặc định gốc giả KHÔNG có file này (engine giữ khai báo riêng, mã băm như cũ)."""
        p = self.core_settings_path()
        if data is None:
            p.unlink(missing_ok=True)
            return p
        p.write_text(data if isinstance(data, str) else json.dumps(data, ensure_ascii=False, indent=1),
                     encoding="utf-8")
        return p


def sample_core_settings(*, super_approvers: Iterable[str] = ("ZzBoss",), always_cc: Iterable[str] = ("ZzBoss",),
                         host: str = "FAKE-RUNNER", user: str = "uacrunner") -> dict[str, Any]:
    """config/autopilot_core.json GIẢ: runner giả + khối approval_people (handle giả — không phải người thật)."""
    return {"kill_switch": False, "kill_networks": [],
            "runner": {"host": host, "user": user, "worktree": "", "secrets_root": "", "schedule_tz": ""},
            "approval_people": {"super_approvers": list(super_approvers), "always_cc": list(always_cc)}}


def _copy_generic_config(dst: Path) -> None:
    """Chép các file cấu hình KHÔNG theo sản phẩm từ repo thật (product.py cần data_scopes + taxonomy)."""
    for name in ("data_scopes.json", "taxonomy.json", "ga4_event_classes.json", "brand_safety_lexicon.json"):
        src = REAL_ROOT / "config" / name
        if src.exists():
            shutil.copyfile(src, dst / name)


def build_fake_root(base: Optional[Path] = None, *, control_mode: str = "SHADOW", month: str = "2026-11",
                    policy: Optional[dict[str, Any]] = None, control: Optional[dict[str, Any]] = None,
                    with_secrets: bool = True, with_approvers: bool = True, with_core: bool = True,
                    core_settings: Optional[dict[str, Any]] = None,
                    approvers: Optional[dict[str, Any]] = None) -> FakeRoot:
    """Dựng cây gốc giả. Gốc giả CHỨA (đủ để registry.py + product.py + writer chạy):
      config/projects.json        — chỉ ZZ, YY (strict_product_scope: true)
      config/data_scopes.json     — chép từ repo thật (cờ migrated, họ dữ liệu, kb dùng chung)
      config/taxonomy.json        — chép từ repo thật
      config/ga4_event_classes.json — chép từ repo thật (luật active-day dùng chung)
      config/uac_autopilot.json   — SAMPLE_POLICY (hoặc `policy`)
      config/seasonal_calendar.json — lịch giả M1/M2
      products/ZZ/product-info/ua-campaign-specs/google_uac_control.json
      products/ZZ/product-info/ua-campaign-specs/product_core.json — sample_product_core (with_core=False: không có)
      config/asa_portfolio.json   — sample_portfolio (brand giả để product_core tự trừ)
      products/ZZ|YY/{Raw Data,Audited,Reports,knowledge-base,product-info}/
      Portfolio/Audited/
      .secrets/uac-autopilot/{ledger,approval,permit,account}-hmac.key + approvers.json (`approvers` thay sample)
      config/autopilot_core.json  — CHỈ khi truyền `core_settings` (vd sample_core_settings(): approval_people)
    """
    root = Path(base) if base else Path(tempfile.mkdtemp(prefix="uac_fake_root_"))
    root.mkdir(parents=True, exist_ok=True)
    cfg = root / "config"
    cfg.mkdir(exist_ok=True)
    _copy_generic_config(cfg)
    (cfg / "projects.json").write_text(json.dumps(sample_projects(), ensure_ascii=False, indent=1), encoding="utf-8")
    (cfg / T.POLICY_FILE_NAME).write_text(json.dumps(policy or SAMPLE_POLICY, ensure_ascii=False, indent=1),
                                         encoding="utf-8")
    (cfg / "seasonal_calendar.json").write_text(json.dumps(sample_seasonal(), ensure_ascii=False, indent=1),
                                               encoding="utf-8")
    codes = (FAKE_CODE, FAKE_OTHER_CODE)
    for code in codes:
        for area in ("Raw Data", "Audited", "Reports", "knowledge-base", "product-info", "Finalized"):
            (root / "products" / code / area).mkdir(parents=True, exist_ok=True)
    (root / "Portfolio" / "Audited").mkdir(parents=True, exist_ok=True)
    fr = FakeRoot(root=root, codes=codes)
    fr.write_control(control or sample_control(FAKE_CODE, mode=control_mode, month=month))
    (cfg / "asa_portfolio.json").write_text(json.dumps(sample_portfolio(), ensure_ascii=False, indent=1),
                                            encoding="utf-8")
    if with_core:
        fr.write_core(sample_product_core(FAKE_CODE))
    if core_settings is not None:
        fr.write_core_settings(core_settings)
    if with_secrets:
        sd = fr.secrets_dir()
        sd.mkdir(parents=True, exist_ok=True)
        for name, key in FAKE_SECRET_KEYS.items():
            (sd / f"{name}-hmac.key").write_text(key.hex(), encoding="utf-8")
        if with_approvers:
            (sd / T.APPROVERS_FILE).write_text(json.dumps(approvers or sample_approvers(), ensure_ascii=False,
                                                          indent=1), encoding="utf-8")
    return fr


def _clear_scope_caches() -> None:
    try:
        import registry as _reg
        _reg._load.cache_clear()
    except Exception:
        pass
    try:
        import product as _prod
        _prod._reset_caches()
    except Exception:
        pass


@contextlib.contextmanager
def activate_root(fr: FakeRoot, *, project_env: Optional[str] = None) -> Iterator[FakeRoot]:
    """Bật gốc giả cho registry/product (CLAUDE_PROJECT_DIR), xoá bộ nhớ đệm; trả lại khi thoát.

    `project_env` đặt PROJECT_CODE (chỉ cần cho code chốt sản phẩm lúc import, vd scripts/loops/core.py).
    sys.argv bị thu về [argv0] trong khối để cờ `--product` của lệnh selftest không lọt vào registry."""
    keys = ("CLAUDE_PROJECT_DIR", "PROJECT_CODE")
    saved = {k: os.environ.get(k) for k in keys}
    saved_argv = list(sys.argv)
    os.environ["CLAUDE_PROJECT_DIR"] = str(fr.root)
    if project_env:
        os.environ["PROJECT_CODE"] = project_env
    else:
        os.environ.pop("PROJECT_CODE", None)
    sys.argv = sys.argv[:1]
    _clear_scope_caches()
    try:
        yield fr
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        sys.argv = saved_argv
        _clear_scope_caches()


@contextlib.contextmanager
def fake_root(base: Optional[Path] = None, *, project_env: Optional[str] = None, **kw: Any) -> Iterator[FakeRoot]:
    """build_fake_root + activate_root trong một khối. `base=None` → thư mục tạm, tự xoá khi thoát."""
    tmp = None
    if base is None:
        tmp = tempfile.mkdtemp(prefix="uac_fake_root_")
        base = Path(tmp)
    fr = build_fake_root(base, **kw)
    try:
        with activate_root(fr, project_env=project_env):
            yield fr
    finally:
        if tmp:
            shutil.rmtree(tmp, ignore_errors=True)


@contextlib.contextmanager
def no_network() -> Iterator[None]:
    """Mọi kết nối socket trong khối đều ném lỗi — bảo đảm selftest chạy offline."""
    orig = socket.socket.connect

    def _deny(self, *a, **k):  # noqa: ANN001
        raise OSError("selftest UAC Autopilot: không được dùng mạng")

    socket.socket.connect = _deny  # type: ignore[assignment]
    try:
        yield
    finally:
        socket.socket.connect = orig  # type: ignore[assignment]


# --------------------------------------------------------------------------- kịch bản dữ liệu
@dataclass
class CampaignSpec:
    campaign_id: str
    name: str
    app_id: str = FAKE_APP
    cell: Optional[str] = CELL_M1
    installs_per_day: float = 100.0
    cpi: float = 9.0
    tcpa: Optional[float] = 9.5
    budget: float = 1500.0
    status: str = "ENABLED"
    bidding: str = "TARGET_CPA"
    goal: str = INSTALL_GOAL
    learning: bool = False
    shared_budget: bool = False
    labels: list[str] = field(default_factory=list)
    install_share: float = 0.995
    zero_conv_last_days: int = 0            # n ngày cuối: chi mà 0 conversion (D08)
    network_mix: dict[str, float] = field(default_factory=lambda: {"SEARCH": 0.45, "YOUTUBE": 0.25,
                                                                     "CONTENT": 0.30})

    @property
    def product_of_app(self) -> str:
        return FAKE_CODE if self.app_id in (FAKE_APP, FAKE_APP_IOS) else FAKE_OTHER_CODE


def default_campaign_specs() -> list[CampaignSpec]:
    """501 binding ổn · 502 rẻ bị giới hạn ngân sách (ứng viên scale) · 503 CPI vượt KPI (sửa) ·
    509 camp người quản cùng app (không khai control) · 601 app của sản phẩm khác (phải bị lọc)."""
    return [
        CampaignSpec("501", f"{FAKE_CODE}_M1_and_501", installs_per_day=120, cpi=9.0, tcpa=9.5, budget=1500.0),
        CampaignSpec("502", f"{FAKE_CODE}_M1_and_502", installs_per_day=40, cpi=6.0, tcpa=9.0, budget=250.0),
        CampaignSpec("503", f"{FAKE_CODE}_M2_and_503", cell=CELL_M2, installs_per_day=20, cpi=14.0, tcpa=12.0,
                     budget=400.0),
        CampaignSpec("509", f"{FAKE_CODE}_M1_and_509_manual", cell=None, installs_per_day=30, cpi=8.0, tcpa=8.0,
                     budget=300.0),
        CampaignSpec("601", f"{FAKE_OTHER_CODE}_M1_and_601", app_id=FAKE_OTHER_APP, cell=None,
                     installs_per_day=50, cpi=5.0, tcpa=5.0, budget=300.0),
    ]


@dataclass
class Scenario:
    root: FakeRoot
    code: str
    account: str
    start: date
    end: date                               # dữ liệu tới D-1
    as_of: date
    specs: list[CampaignSpec]
    files: dict[str, list[Path]] = field(default_factory=dict)


def _write_csv(path: Path, rows: list[dict[str, Any]], header: Optional[list[str]] = None) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    keys = list(header or [])
    for r in rows:
        for k in r:
            if k not in keys:
                keys.append(k)
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    return path


def _daterange(start: date, end: date) -> Iterator[date]:
    d = start
    while d <= end:
        yield d
        d += timedelta(days=1)


def _poissonish(rng: random.Random, lam: float) -> int:
    if lam <= 0:
        return 0
    return max(0, int(round(rng.gauss(lam, math.sqrt(lam)))))


def _app_cols(spec: CampaignSpec) -> dict[str, str]:
    return {"app_id": spec.app_id, "app_store": "GOOGLE_APP_STORE", "product": spec.product_of_app}


# Tên cột đúng như google_ads_pull.py ghi (flatten + _camel_key, tiền đã chia 1.000.000).
CAMPAIGN_DAILY_HEADER = ["camp_country", "camp_project", "camp_platform", "camp_date", "campaign.resourceName",
                         "campaign.status", "campaign.advertisingChannelType", "campaign.name", "campaign.id",
                         "metrics.clicks", "metrics.conversionsValue", "metrics.conversions", "metrics.costMicros",
                         "metrics.ctr", "metrics.averageCpc", "metrics.impressions", "segments.date"]
SETTINGS_HEADER = ["snapshot_date", "campaign.resourceName", "campaign.id", "campaign.name", "campaign.status",
                   "campaign.servingStatus", "campaign.primaryStatus", "campaign.primaryStatusReasons",
                   "campaign.biddingStrategyType", "campaign.biddingStrategySystemStatus",
                   "campaign.targetCpa.targetCpaMicros", "campaign.maximizeConversions.targetCpaMicros",
                   "campaign.labels", "campaign.startDateTime", "campaign.endDateTime",
                   "campaign.advertisingChannelType", "campaign.advertisingChannelSubType",
                   "campaign.appCampaignSetting.appId", "campaign.appCampaignSetting.appStore",
                   "campaign.appCampaignSetting.biddingStrategyGoalType",
                   "campaign.selectiveOptimization.conversionActions", "campaignBudget.amountMicros",
                   "campaignBudget.explicitlyShared", "campaignBudget.resourceName", "customer.currencyCode",
                   "customer.timeZone", "label_names", "conversion_action_names", "conversion_action_categories",
                   "geo_targets", "geo_countries", "geo_targets_non_country", "geo_targets_negative", "languages",
                   "languages_negative"]
CONV_ACTION_HEADER = ["campaign.resourceName", "campaign.id", "campaign.name", "campaign.advertisingChannelType",
                      "segments.conversionAction", "segments.conversionActionName",
                      "segments.conversionActionCategory", "segments.adNetworkType", "metrics.conversions",
                      "metrics.allConversions", "metrics.conversionsValue", "metrics.allConversionsValue",
                      "metrics.viewThroughConversions", "segments.date"]
CHANGE_HEADER = ["change_date_time", "change_resource_type", "resource_change_operation", "client_type",
                 "user_email", "campaign.id", "campaign.name", "change_resource_name", "ad_group", "asset",
                 "changed_fields", "old_tcpa", "new_tcpa", "old_budget", "new_budget", "old_resource",
                 "new_resource", "change_event"]


def gads_file(fr: FakeRoot, preset: str, rng: str, code: str = FAKE_CODE, account: str = FAKE_ACCOUNT) -> Path:
    """Đúng khuôn tên của google_ads_pull.by_app_output_path: google_ads_<preset>_<account>_<MÃ>_<rng>.csv."""
    return fr.gads_dir(code) / f"google_ads_{preset}_{account}_{code}_{rng}.csv"


def fake_asset_id(campaign_id: str, field_type: str, text: str) -> str:
    """Mã asset GIẢ tất định theo (camp, loại, chữ) — cùng chữ trong cùng camp = cùng asset (như Google khử trùng)."""
    import hashlib
    h = hashlib.sha256(f"{campaign_id}|{field_type}|{text.casefold()}".encode("utf-8")).hexdigest()
    return str(80_000_000 + int(h[:8], 16) % 9_000_000)


def write_text_scenario(fr: FakeRoot, client: "FakeGoogleAdsClient", *, snap: date, perf_start: date, perf_end: date,
                        impressions: Optional[Callable[[str, str, int, str, date], float]] = None,
                        labels: Optional[Callable[[str, str, int, str, date], str]] = None,
                        code: str = FAKE_CODE, account: str = FAKE_ACCOUNT) -> None:
    """Dữ liệu đòn thay chữ (SPEC v2 §E) từ trạng thái ad của client giả: bản chụp `ad_text` (ngày `snap`, cột
    google_ads_pull.AD_TEXT_COLUMNS), `asset_content` (asset.id ↔ chữ) và `asset_performance` theo ngày × ad × asset
    (resourceName adGroupAdAssetViews/<ag>~<ad>~<asset>~<loại>). `impressions(ad, loại, vị trí, chữ, ngày)` /
    `labels(...)` cấy số; mặc định 100/ngày, nhãn GOOD."""
    imp = impressions or (lambda ad, ft, i, t, d: 100.0)
    lab = labels or (lambda ad, ft, i, t, d: "GOOD")
    at_rows, content, perf = [], {}, []
    for ad_id, d in sorted(client.ads.items()):
        for ft, key in (("HEADLINE", "headlines"), ("DESCRIPTION", "descriptions")):
            for i, t in enumerate(d[key]):
                aid = fake_asset_id(d["campaign"], ft, t)
                at_rows.append({"campaign.id": d["campaign"], "ad_group.id": d["ad_group"], "ad.id": ad_id,
                                "ad.status": d["status"], "ad.approval_status": "APPROVED",
                                "ad.review_status": d["review"], "field_type": ft, "position": i, "text": t,
                                "approval_status": d["line_status"].get(t, "APPROVED"), "review_status": "REVIEWED",
                                "performance_label": d["labels"].get(t, lab(ad_id, ft, i, t, snap)),
                                "app_id": FAKE_APP, "product": code})
                content[(d["campaign"], ft, aid)] = {"asset.id": aid, "asset.type": "TEXT", "asset.textAsset.text": t,
                                                     "campaign.id": d["campaign"], "field_type": ft,
                                                     "approval_status": d["line_status"].get(t, "APPROVED"),
                                                     "enabled": True, "ad_ids": ad_id, "app_id": FAKE_APP,
                                                     "product": code}
                for day in _daterange(perf_start, perf_end):
                    perf.append({"campaign.id": d["campaign"], "segments.date": day.isoformat(), "asset.id": aid,
                                 "asset.type": "TEXT",
                                 "adGroupAdAssetView.resourceName": (f"customers/{account}/adGroupAdAssetViews/"
                                                                     f"{d['ad_group']}~{ad_id}~{aid}~{ft}"),
                                 "adGroupAdAssetView.fieldType": ft,
                                 "adGroupAdAssetView.performanceLabel": lab(ad_id, ft, i, t, day),
                                 "metrics.impressions": imp(ad_id, ft, i, t, day), "metrics.clicks": 1,
                                 "metrics.costMicros": 1.0, "metrics.conversions": 1.0, "app_id": FAKE_APP,
                                 "product": code})
    _write_csv(gads_file(fr, "ad_text", snap.isoformat(), code, account), at_rows)
    _write_csv(gads_file(fr, "asset_content", snap.isoformat(), code, account), list(content.values()))
    _write_csv(gads_file(fr, "asset_performance", f"{perf_start.isoformat()}_{perf_end.isoformat()}", code, account),
               perf)


AD_GROUPS_HEADER = ["campaign.id", "campaign.name", "campaign.status", "adGroup.id", "adGroup.name", "adGroup.status",
                    "adGroup.type", "app_id", "app_store", "product"]
AD_MEDIA_HEADER = ["campaign.id", "ad_group.id", "ad.id", "ad.status", "ad.approval_status", "ad.ad_strength",
                   "images", "youtube_videos", "headlines_json", "descriptions_json", "app_id", "app_store", "product"]


def _apps_of(code: str) -> set[str]:
    return {FAKE_APP, FAKE_APP_IOS} if code == FAKE_CODE else {FAKE_OTHER_APP}


def write_tree_snapshot(fr: FakeRoot, client: "FakeGoogleAdsClient", snap: date, *, code: str = FAKE_CODE,
                        account: str = FAKE_ACCOUNT, with_settings: bool = False) -> dict[str, Path]:
    """Bản chụp cây (SPEC v3 §A.5.3-h) từ trạng thái client giả, đúng khuôn google_ads_pull `--by-app`:
    `ad_groups` (cột flatten của preset) và `ad_group_ad_media` (AD_MEDIA_COLUMNS), chỉ camp có app của `code`.
    with_settings=True: ghi thêm ảnh chụp campaign_settings cùng ngày (camp máy tạo có tên / hạn / ngân sách)."""
    apps = _apps_of(code)
    ag_rows, md_rows, st_rows = [], [], []
    for agid, g in sorted(client.ad_groups.items()):
        c = client.camps.get(g["campaign"]) or {}
        if c.get("app") not in apps or g["status"] == _RMD:
            continue
        ag_rows.append({"campaign.id": g["campaign"], "campaign.name": c.get("name", ""),
                        "campaign.status": c.get("status", ""), "adGroup.id": agid, "adGroup.name": g["name"],
                        "adGroup.status": g["status"], "adGroup.type": g.get("type") or "", "app_id": c.get("app"),
                        "app_store": c.get("store") or "GOOGLE_APP_STORE", "product": code})
    for ad_id, d in sorted(client.ads.items()):
        c = client.camps.get(d["campaign"]) or {}
        if c.get("app") not in apps or d["status"] == _RMD:
            continue
        md_rows.append({"campaign.id": d["campaign"], "ad_group.id": d["ad_group"], "ad.id": ad_id,
                        "ad.status": d["status"], "ad.approval_status": d.get("approval", "APPROVED"),
                        "ad.ad_strength": d.get("ad_strength", ""), "images": "|".join(d.get("images") or []),
                        "youtube_videos": "|".join(d.get("videos") or []),
                        "headlines_json": json.dumps(list(d.get("headlines") or []), ensure_ascii=False),
                        "descriptions_json": json.dumps(list(d.get("descriptions") or []), ensure_ascii=False),
                        "app_id": c.get("app"), "app_store": c.get("store") or "GOOGLE_APP_STORE", "product": code})
    out = {"ad_groups": _write_csv(gads_file(fr, "ad_groups", snap.isoformat(), code, account), ag_rows,
                                   AD_GROUPS_HEADER),
           "ad_group_ad_media": _write_csv(gads_file(fr, "ad_group_ad_media", snap.isoformat(), code, account),
                                           md_rows, AD_MEDIA_HEADER)}
    if with_settings:
        for cid, c in sorted(client.camps.items()):
            if c.get("app") not in apps:
                continue
            st_rows.append({"snapshot_date": snap.isoformat(), "campaign.resourceName":
                            f"customers/{c['account']}/campaigns/{cid}", "campaign.id": cid, "campaign.name": c["name"],
                            "campaign.status": c["status"], "campaign.biddingStrategyType": c["bidding"],
                            "campaign.targetCpa.targetCpaMicros": (c["tcpa"] / MICROS) if c["tcpa"] else "",
                            "campaign.endDateTime": (f"{c['end_date']} 23:59:59" if c.get("end_date")
                                                     else "2037-12-30 23:59:59"),
                            "campaign.advertisingChannelSubType": c.get("sub_type") or "APP_CAMPAIGN",
                            "campaign.appCampaignSetting.appId": c["app"],
                            "campaign.appCampaignSetting.biddingStrategyGoalType": c["goal"],
                            "campaignBudget.amountMicros": c["budget"] / MICROS,
                            "campaignBudget.explicitlyShared": c["shared"], "customer.currencyCode": client.currency,
                            "customer.timeZone": client.time_zone, "app_id": c["app"], "product": code})
        out["campaign_settings"] = _write_csv(gads_file(fr, "campaign_settings", snap.isoformat(), code, account),
                                              st_rows, SETTINGS_HEADER)
    return out


def make_scenario(fr: FakeRoot, *, code: str = FAKE_CODE, as_of: date = FAKE_AS_OF, days: int = 60,
                  specs: Optional[list[CampaignSpec]] = None, seed: int = 7,
                  settings_days: int = 14, human_edit: bool = True, with_ga4: bool = True,
                  with_productperf: bool = True, ga4_n_from_installs: bool = True) -> Scenario:
    """Ghi bộ CSV đủ cho một lượt chạy: campaign_daily, campaign_network_daily, campaign_conv_action_daily,
    campaign_settings (mỗi ngày một file), change_events, _pull_coverage.json, (tuỳ chọn) uac_quality GA4
    và productPerf. Tất định theo `seed`. `ga4_n_from_installs` (mặc định): n GA4 = 97% install Google cùng ngày;
    False = n danh nghĩa không đổi (kịch bản tự cấy hiệu ứng lên n, vd selftest loops)."""
    rng = random.Random(seed)
    specs = specs if specs is not None else default_campaign_specs()
    end = as_of - timedelta(days=1)
    start = end - timedelta(days=days - 1)
    sc = Scenario(root=fr, code=code, account=FAKE_ACCOUNT, start=start, end=end, as_of=as_of, specs=specs)
    daily, network, conv = [], [], []
    inst_by: dict[tuple[date, str], int] = {}
    for d in _daterange(start, end):
        for s in specs:
            zero = s.zero_conv_last_days and (end - d).days < s.zero_conv_last_days
            inst = 0 if zero else _poissonish(rng, s.installs_per_day)
            inst_by[(d, s.campaign_id)] = inst
            cost = round(min(s.budget * 1.02, max(inst, 1) * s.cpi * rng.uniform(0.95, 1.05)), 2) if s.status == "ENABLED" else 0.0
            if zero:
                cost = round(s.budget * 0.6, 2)
            conv_total = round(inst / s.install_share, 2) if inst else 0.0
            impr = int(inst * 120 + rng.randint(0, 500))
            clicks = int(impr * 0.03)
            base = {"camp_country": "", "camp_project": code, "camp_platform": "", "camp_date": "",
                    "campaign.resourceName": f"customers/{FAKE_ACCOUNT}/campaigns/{s.campaign_id}",
                    "campaign.status": s.status, "campaign.advertisingChannelType": "MULTI_CHANNEL",
                    "campaign.name": s.name, "campaign.id": s.campaign_id}
            daily.append({**base, "metrics.clicks": clicks, "metrics.conversionsValue": 0,
                          "metrics.conversions": conv_total, "metrics.costMicros": cost,
                          "metrics.ctr": round(clicks / impr, 4) if impr else 0,
                          "metrics.averageCpc": round(cost / clicks, 2) if clicks else 0,
                          "metrics.impressions": impr, "segments.date": d.isoformat(), **_app_cols(s)})
            for net, share in s.network_mix.items():
                network.append({**base, "metrics.clicks": int(clicks * share), "metrics.conversionsValue": 0,
                                "metrics.conversions": round(conv_total * share, 2),
                                "metrics.costMicros": round(cost * share, 2), "metrics.ctr": 0,
                                "metrics.averageCpc": 0, "metrics.impressions": int(impr * share),
                                "segments.adNetworkType": net, "segments.date": d.isoformat(), **_app_cols(s)})
            other = round(conv_total - inst, 2)
            cbase = {"campaign.resourceName": base["campaign.resourceName"], "campaign.id": s.campaign_id,
                     "campaign.name": s.name, "campaign.advertisingChannelType": "MULTI_CHANNEL"}
            conv.append({**cbase, "segments.conversionAction": INSTALL_ACTION,
                         "segments.conversionActionName": "Android installs (all)",
                         "segments.conversionActionCategory": "DOWNLOAD", "segments.adNetworkType": "SEARCH",
                         "metrics.conversions": float(inst), "metrics.allConversions": float(inst),
                         "metrics.conversionsValue": 0, "metrics.allConversionsValue": 0,
                         "metrics.viewThroughConversions": 0, "segments.date": d.isoformat(), **_app_cols(s)})
            if other > 0:
                conv.append({**cbase, "segments.conversionAction": INAPP_ACTION,
                             "segments.conversionActionName": "d1_return",
                             "segments.conversionActionCategory": "DEFAULT", "segments.adNetworkType": "SEARCH",
                             "metrics.conversions": other, "metrics.allConversions": round(inst * 0.3, 2),
                             "metrics.conversionsValue": 0, "metrics.allConversionsValue": 0,
                             "metrics.viewThroughConversions": 0, "segments.date": d.isoformat(), **_app_cols(s)})
    r = f"{start.isoformat()}_{end.isoformat()}"
    sc.files["campaign_daily"] = [_write_csv(gads_file(fr, "campaign_daily", r, code), daily, CAMPAIGN_DAILY_HEADER)]
    sc.files["campaign_network_daily"] = [_write_csv(gads_file(fr, "campaign_network_daily", r, code), network,
                                                     CAMPAIGN_DAILY_HEADER + ["segments.adNetworkType"])]
    sc.files["campaign_conv_action_daily"] = [_write_csv(gads_file(fr, "campaign_conv_action_daily", r, code),
                                                         conv, CONV_ACTION_HEADER)]
    sc.files["campaign_settings"] = []
    for i in range(settings_days):
        snap = as_of - timedelta(days=i)
        rows = [settings_row(s, snap) for s in specs]
        sc.files["campaign_settings"].append(_write_csv(gads_file(fr, "campaign_settings", snap.isoformat(), code),
                                                        rows, SETTINGS_HEADER))
    # cấu hình conversion_action (bản chụp `--by-app` của chính ngày as_of — cổng CONV_ACTION_HASH đòi bản hôm nay)
    sc.files["conversion_action"] = [_write_csv(gads_file(fr, "conversion_action", as_of.isoformat(), code),
                                                conversion_action_rows(), CONV_CONFIG_HEADER)]
    changes = []
    if human_edit:
        s = next((x for x in specs if x.campaign_id == "503"), specs[0])
        ts = datetime.combine(as_of - timedelta(days=5), datetime.min.time()).replace(hour=9)
        changes.append(change_row(s, ts, "CAMPAIGN_BUDGET", client_type="GOOGLE_ADS_WEB_CLIENT",
                                  user=FAKE_HUMAN, old_budget=s.budget * 0.8, new_budget=s.budget))
    ch_start = as_of - timedelta(days=29)
    sc.files["change_events"] = [_write_csv(gads_file(fr, "change_events", f"{ch_start}_{as_of}", code), changes,
                                            CHANGE_HEADER)]
    write_coverage(fr, code, start, end, as_of)
    if with_ga4:
        sc.files["uac_quality"] = [write_quality_rows(fr, code, specs, start, end, seed=seed,
                                                      installs=inst_by if ga4_n_from_installs else None)]
    if with_productperf:
        sc.files["productPerf"] = [write_productperf(fr, code, start, end, seed=seed)]
    return sc


CONV_CONFIG_HEADER = ["conversionAction.id", "conversionAction.name", "conversionAction.category",
                      "conversionAction.type", "conversionAction.status", "conversionAction.countingType",
                      "conversionAction.clickThroughLookbackWindowDays", "conversionAction.includeInConversionsMetric",
                      "conversionAction.primaryForGoal", "conversionAction.appId", "conversionAction.resourceName",
                      "app_id", "product"]


def conversion_action_row(res: str, *, category: str, status: str = "ENABLED", typ: str = "FIREBASE_ANDROID_CUSTOM",
                          counting: str = "ONE_PER_CLICK", include: str = "True", primary: str = "True",
                          name: str = "x", app: str = FAKE_APP, code: str = FAKE_CODE) -> dict[str, Any]:
    """Một dòng preset conversion_action (`--by-app`) đúng khuôn google_ads_pull."""
    return {"conversionAction.id": res.rsplit("/", 1)[-1], "conversionAction.name": name,
            "conversionAction.category": category, "conversionAction.type": typ, "conversionAction.status": status,
            "conversionAction.countingType": counting, "conversionAction.clickThroughLookbackWindowDays": 30,
            "conversionAction.includeInConversionsMetric": include, "conversionAction.primaryForGoal": primary,
            "conversionAction.appId": app, "conversionAction.resourceName": res, "app_id": app, "product": code}


def conversion_action_rows() -> list[dict[str, Any]]:
    """Cấu hình mặc định: action install (DOWNLOAD, được chọn) + một sự kiện in-app (DEFAULT, không được chọn)."""
    return [conversion_action_row(INSTALL_ACTION, category="DOWNLOAD", typ="GOOGLE_PLAY_DOWNLOAD",
                                  name="Android installs (all)"),
            conversion_action_row(INAPP_ACTION, category="DEFAULT", counting="MANY_PER_CLICK", name="d1_return")]


def settings_row(s: CampaignSpec, snap: date) -> dict[str, Any]:
    return {
        "snapshot_date": snap.isoformat(),
        "campaign.resourceName": f"customers/{FAKE_ACCOUNT}/campaigns/{s.campaign_id}",
        "campaign.id": s.campaign_id, "campaign.name": s.name, "campaign.status": s.status,
        "campaign.servingStatus": "SERVING", "campaign.primaryStatus": "LEARNING" if s.learning else "ELIGIBLE",
        "campaign.primaryStatusReasons": "BIDDING_STRATEGY_LEARNING" if s.learning else "",
        "campaign.biddingStrategyType": s.bidding,
        "campaign.biddingStrategySystemStatus": "LEARNING_NEW" if s.learning else "ENABLED",
        "campaign.targetCpa.targetCpaMicros": s.tcpa if s.tcpa is not None else "",
        "campaign.maximizeConversions.targetCpaMicros": "",
        "campaign.labels": "|".join(f"customers/{FAKE_ACCOUNT}/labels/{i}" for i, _ in enumerate(s.labels)),
        "campaign.startDateTime": "2026-01-01 00:00:00", "campaign.endDateTime": "2037-12-30 23:59:59",
        "campaign.advertisingChannelType": "MULTI_CHANNEL", "campaign.advertisingChannelSubType": "APP_CAMPAIGN",
        "campaign.appCampaignSetting.appId": s.app_id, "campaign.appCampaignSetting.appStore": "GOOGLE_APP_STORE",
        "campaign.appCampaignSetting.biddingStrategyGoalType": s.goal,
        "campaign.selectiveOptimization.conversionActions": INSTALL_ACTION,
        "campaignBudget.amountMicros": s.budget, "campaignBudget.explicitlyShared": s.shared_budget,
        "campaignBudget.resourceName": f"customers/{FAKE_ACCOUNT}/campaignBudgets/{s.campaign_id}9",
        "customer.currencyCode": FAKE_CURRENCY, "customer.timeZone": FAKE_TZ,
        "label_names": "|".join(s.labels), "conversion_action_names": "Android installs (all)",
        "conversion_action_categories": "DOWNLOAD", "geo_targets": "", "geo_countries": "",
        "geo_targets_non_country": "", "geo_targets_negative": "", "languages": "", "languages_negative": "",
        **_app_cols(s),
    }


def change_row(s: CampaignSpec, ts: datetime, resource_type: str, *, client_type: str, user: str,
               old_tcpa: Any = "", new_tcpa: Any = "", old_budget: Any = "", new_budget: Any = "",
               operation: str = "UPDATE", changed_fields: str = "") -> dict[str, Any]:
    """Một dòng change_events đúng khuôn google_ads_pull.build_change_row (+ cột --by-app)."""
    return {
        "change_date_time": ts.strftime("%Y-%m-%d %H:%M:%S.000000"), "change_resource_type": resource_type,
        "resource_change_operation": operation, "client_type": client_type, "user_email": user,
        "campaign.id": s.campaign_id, "campaign.name": s.name,
        "change_resource_name": f"customers/{FAKE_ACCOUNT}/campaigns/{s.campaign_id}", "ad_group": "", "asset": "",
        "changed_fields": changed_fields or ("amount_micros" if resource_type == "CAMPAIGN_BUDGET"
                                             else "target_cpa.target_cpa_micros"),
        "old_tcpa": old_tcpa, "new_tcpa": new_tcpa, "old_budget": old_budget, "new_budget": new_budget,
        "old_resource": "{}", "new_resource": "{}",
        "change_event": f"customers/{FAKE_ACCOUNT}/changeEvents/{int(ts.timestamp())}~{s.campaign_id}",
        **_app_cols(s),
    }


def write_coverage(fr: FakeRoot, code: str, start: date, end: date, as_of: date, *, complete: bool = True,
                   truncated: Iterable[str] = ()) -> Path:
    """`_pull_coverage.json` đúng khuôn paid_coverage.write_ledger: {MÃ: {kênh: báo cáo}}."""
    p = fr.product_dir(code) / "Raw Data" / "UA" / "Paid Ads" / "_pull_coverage.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    win = {"start": start.isoformat(), "end": end.isoformat()}
    rep = {"window": win, "checked_at": f"{as_of.isoformat()}T09:30:00", "status": "OK" if complete else "THIẾU",
           "complete": complete, "reportable": complete, "gap_pct": "0.00" if complete else "5.00"}
    trunc = list(truncated)
    body = {"_doc": "sổ độ phủ GIẢ", code: {
        "google_ads:campaign_daily": {"channel": "google_ads:campaign_daily", "project": code, **rep},
        "google_ads:campaign_conv_action_daily": {"channel": "google_ads:campaign_conv_action_daily",
                                                  "project": code, **rep},
        f"google_ads:change_events@{FAKE_ACCOUNT}": {
            "channel": f"google_ads:change_events@{FAKE_ACCOUNT}", "project": code, "account": FAKE_ACCOUNT,
            "window": {"start": (as_of - timedelta(days=29)).isoformat(), "end": as_of.isoformat()},
            "checked_at": f"{as_of.isoformat()}T09:30:00", "status": "CẮT CỤT" if trunc else "OK",
            "complete": not trunc, "truncated": trunc, "rows": 1, "resource_types": "ALL"},
    }}
    p.write_text(json.dumps(body, ensure_ascii=False, indent=1), encoding="utf-8")
    return p


def write_quality_rows(fr: FakeRoot, code: str, specs: list[CampaignSpec], start: date, end: date, *,
                       seed: int = 7, r1: float = 0.30, r3: float = 0.18,
                       shock: Optional[dict[str, float]] = None,
                       installs: Optional[Mapping[tuple[date, str], int]] = None) -> Path:
    """Cohort GA4 giả (cột = types.QUALITY_COLUMNS). `shock` = {campaign_id: hệ số nhân r1/r3 ở 7 ngày cuối}.
    `installs` = {(ngày, camp): install Google} của kịch bản → n = 97% install CÙNG ngày (tỉ lệ GA4/Google theo tuần
    nằm trong dải như dữ liệu thật); thiếu → n = 97% install/ngày danh nghĩa."""
    rng = random.Random(seed + 1)
    rows = []
    for d in _daterange(start, end):
        shocked = shock and (end - d).days < 7
        for s in specs:
            if s.product_of_app != code:
                continue
            key = (d, s.campaign_id)
            n = max(1, int(round(installs[key] * 0.97))) if installs and key in installs \
                else max(1, int(s.installs_per_day * 0.97))
            f = (shock or {}).get(s.campaign_id, 1.0) if shocked else 1.0
            rows.append(_quality_row(d, "uac", s.campaign_id, n, r1 * f, r3 * f, rng))
        rows.append(_quality_row(d, "organic_play", "", 400, r1 * 1.1, r3 * 1.1, rng))
    p = fr.product_dir(code) / "Raw Data" / "GA4" / "uac_quality" / f"{code}_uac_quality_{start}_{end}.csv"
    return _write_csv(p, rows, list(T.QUALITY_COLUMNS))


def _quality_row(d: date, group: str, cid: str, n: int, r1: float, r3: float, rng: random.Random) -> dict[str, Any]:
    def binom(p):
        return max(0, min(n, int(round(rng.gauss(n * p, math.sqrt(max(n * p * (1 - p), 1e-9)))))))
    return {"cohort_date": d.isoformat(), "traffic_group": group, "campaign_id": cid, "ad_group": "",
            "country": "M1", "platform": "ANDROID", "app_version": "1.0.0", "n": n,
            "r1_users": binom(r1), "r3_users": binom(r3), "r7_users": binom(r3 * 0.7),
            "onboarding_users": binom(0.6), "bounce_users": binom(0.1), "app_remove_d0_users": binom(0.05),
            "d0_active_events_median": 14, "d0_engagement_ms_median": 180000, "d0_sessions_median": 2,
            "active_rule": "fake0001", "extracted_at": "2026-11-06T13:20:00"}


def write_busmetrics(fr: FakeRoot, market: str, start: date, end: date, *, re_day: float, me_day: float,
                     code: str = FAKE_CODE, platforms: Iterable[str] = ("Adr", "iOS"),
                     skip: Iterable[date] = ()) -> list[Path]:
    """BusMetrics GIẢ hạt NGÀY (file quý, cột nguyên văn nguồn) cho phanh giá trị LTV/CAC: mỗi nền tảng Re = re_day,
    ME tổng = me_day mỗi ngày (LTV/CAC thị trường = re_day ÷ me_day). `skip` = ngày vắng dòng (thủng ngày)."""
    import product as _P
    base = _P.raw_dir("Business Metrics", code=code)
    miss = set(skip)
    out: list[Path] = []
    for plat in platforms:
        by_file: dict[Path, list[dict[str, Any]]] = {}
        for d in _daterange(start, end):
            if d in miss:
                continue
            q = (d.month - 1) // 3 + 1
            p = base / str(d.year) / f"{code}_busMetrics_{market}_{plat}_Q{q}_{d.year}.csv"
            # không có cột `User Ads`: cổng CELL_USER_ADS của sản phẩm không GA4 đọc cùng file — để trống = "không có"
            by_file.setdefault(p, []).append({"Date": d.isoformat(), "Re": re_day, "Admob": 0, "ME tổng": me_day})
        for p, rows in by_file.items():
            out.append(_write_csv(p, rows, ["Date", "Re", "Admob", "ME tổng"]))
    return out


def write_productperf(fr: FakeRoot, code: str, start: date, end: date, *, seed: int = 7) -> Path:
    """productPerf ngày giả (cột nguồn giữ nguyên tên: `R1 Rate1`, `R7 Rate1`, `New User1`, …)."""
    rng = random.Random(seed + 2)
    rows = []
    for d in _daterange(start, end):
        for mkt in ("M1", "M2"):
            rows.append({"Date": d.isoformat(), "Market": mkt, "Platform": "Android",
                         "R1 Rate1": round(0.30 + rng.uniform(-0.01, 0.01), 4),
                         "R7 Rate1": round(0.12 + rng.uniform(-0.01, 0.01), 4),
                         "New User1": 300 + rng.randint(-20, 20), "Onboarding CR1": 0.6})
    p = (fr.product_dir(code) / "Raw Data" / "Product Performance Metrics" / str(end.year)
         / f"{code}_productPerf_daily_{end.year}.csv")
    return _write_csv(p, rows)


# --------------------------------------------------------------------------- Google Ads giả
FAKE_CREDS = {"developer_token": "dev", "client_id": "cid", "client_secret": "sec", "refresh_token": "rt",
              "login_customer_id": "9990000000", "api_version": "v24"}


class _ScriptedTimeout(Exception):
    pass


def _transport_timeout(msg: str) -> Exception:
    """Ném đúng lớp TransportTimeout của writer (để writer xử lý như mất kết nối thật)."""
    try:
        import google_ads_update as _gau
        return _gau.TransportTimeout(msg)
    except Exception:  # noqa: BLE001
        return _ScriptedTimeout(msg)


class RemoveReachedClient(AssertionError):
    """Một operation xoá tới được client giả — KHÔNG BAO GIỜ được xảy ra (SPEC v3 I1: máy không bao giờ xoá)."""


class _FakeApiError(Exception):
    """Lỗi Google giả của một lệnh nhiều operation (HTTP 400 + payload lỗi) — cả lệnh không được áp."""

    def __init__(self, payload: dict[str, Any]):
        super().__init__(json.dumps(payload, ensure_ascii=False))
        self.payload = payload


_RM = "re" + "move"                    # khoá operation xoá (ghép chuỗi — file ngoài writer không viết liền mẫu payload)
_RMD = _RM.upper() + "D"               # trạng thái đã xoá


def _seg_verb(url: str) -> tuple[str, str]:
    """(đoạn tài nguyên, động từ) của đường gọi REST: '…/customers/1/xyz:abc' → ('xyz', 'abc')."""
    last = url.rsplit("/", 1)[-1]
    seg, _, verb = last.partition(":")
    return seg, verb


class FakeGoogleAdsClient:
    """Google Ads giả (giao thức types.GoogleAdsClient).

    Trạng thái camp theo micros như writer. `script[kind]` là hàng đợi hành vi cho lượt gọi kế tiếp
    của loại đó ("search" | "validate" | "real"): "429", "500", "400", "timeout", "timeout_after_apply"
    (= "timeout_after_commit": Google đã tạo rồi mới mất kết nối), "timeout_other", "html200", "boom",
    "resource_limit" (lệnh tạo bị RESOURCE_LIMIT). `drift(camp)` chạy sau mỗi lần ghi thật (giả lập đọc lại lệch).
    Mỗi lần ghi thật sinh một change_event với client_type GOOGLE_ADS_API, user = bot_identity.

    SPEC v3 (đổi khung, không bao giờ xoá): hiểu `GoogleAdsService.Mutate` nhiều loại operation với id tạm (ngân
    sách → camp → criterion → ad group → ad, cha trước con; mỗi tài nguyên tạo ra sinh MỘT change_event CREATE có
    `change_resource_name`), `AdGroupService.MutateAdGroups` / `AdGroupAdService.MutateAdGroupAds` (đổi status),
    cập nhật `endDateTime` của camp, và truy vấn đọc cây (camp theo tên, ad group, ad + ảnh / video, criterion
    camp, criterion ad group, asset). Trùng tên camp / ad group → 400 DUPLICATE_*_NAME. Bất kỳ khoá operation xoá
    hay trạng thái xoá nào tới client → ném RemoveReachedClient (selftest khẳng định không bao giờ xảy ra).
    Kịch bản: `add_ad_group`, `add_media_ad` (asset của app khác cùng tài khoản), `disapprove_ad`,
    `human_pause_ad_group`, `add_ad_group_criterion` (audience → ADGROUP_HAS_CRITERIA), `disapprove_created_ads`.
    """

    def __init__(self, campaigns: Optional[dict[str, dict[str, Any]]] = None, *, account: str = FAKE_ACCOUNT,
                 currency: str = FAKE_CURRENCY, time_zone: str = FAKE_TZ, bot_identity: str = FAKE_BOT,
                 creds: Optional[dict[str, Any]] = None, clock: Optional[Callable[[], datetime]] = None):
        self.account = account
        self.currency = currency
        self.time_zone = time_zone
        self.bot_identity = bot_identity
        self.creds = dict(creds or FAKE_CREDS)
        self.camps: dict[str, dict[str, Any]] = campaigns if campaigns is not None else {}
        self.script: dict[str, list[str]] = {"search": [], "validate": [], "real": []}
        self.drift: Optional[Callable[[dict[str, Any]], None]] = None
        self.calls: list[dict[str, Any]] = []
        self.slept: list[float] = []
        self.events: list[dict[str, Any]] = []
        self.clock = clock or (lambda: datetime.now(timezone.utc))
        # tài khoản đăng nhập trực tiếp: Google trả 403 USER_PERMISSION_DENIED khi lời gọi mang header MCC
        self.direct_accounts: set[str] = set()
        # ad App (đòn thay chữ, SPEC v2 §E): {ad_id: {campaign, ad_group, status, review, headlines, descriptions,
        # line_status {khoá chữ: approval}, labels {khoá chữ: nhãn}}}. Kịch bản: `disapprove_new` (dòng máy thêm bị
        # Google từ chối), `review_in_progress` (ad đang duyệt), `human_edit_ad(...)` (người sửa chữ trên giao diện)
        self.ads: dict[str, dict[str, Any]] = {}
        self.disapprove_new = False
        # SPEC v3 — cây đổi khung: ad group {id: {campaign, name, status, type}}, criterion camp {cid: [..]},
        # criterion ad group (audience) {ag: [..]}, asset {resource name: {type}}; id thật cấp tăng dần
        self.ad_groups: dict[str, dict[str, Any]] = {}
        self.criteria: dict[str, list[dict[str, Any]]] = {}
        self.ad_group_criteria: dict[str, list[dict[str, Any]]] = {}
        self.assets: dict[str, dict[str, Any]] = {}
        self.disapprove_created_ads = False
        self.max_ad_groups_per_campaign = 100   # Google: 100 ad group / App campaign (kể cả PAUSED)
        self._next_id = {"campaigns": 70000, "campaignBudgets": 71000, "campaignCriteria": 72000,
                         "adGroups": 80000, "ads": 90000}
        for cid in list(self.camps):
            self.criteria.setdefault(cid, [{"type": "LOCATION", "geo": "geoTargetConstants/9000001"},
                                           {"type": "LANGUAGE", "language": "languageConstants/1000"}])

    # ---- dựng
    @staticmethod
    def camp_state(*, name: str = "ZZ_test", status: str = "ENABLED", bidding: str = "TARGET_CPA",
                   portfolio: str = "", tcpa: float = 10.0, app: str = FAKE_APP, goal: str = INSTALL_GOAL,
                   budget: float = 1000.0, budget_res: Optional[str] = None, shared: bool = False,
                   refs: Optional[int] = 1, account: str = FAKE_ACCOUNT, cid: str = "0",
                   sub_type: str = "APP_CAMPAIGN", store: str = "GOOGLE_APP_STORE",
                   conversion_actions: Optional[list[str]] = None, end_date: Optional[str] = None) -> dict[str, Any]:
        return {"name": name, "status": status, "bidding": bidding, "portfolio": portfolio,
                "tcpa": int(round(tcpa * MICROS)) if tcpa else 0, "app": app, "goal": goal,
                "budget": int(round(budget * MICROS)),
                "budget_res": budget_res or f"customers/{account}/campaignBudgets/{cid}9",
                "shared": shared, "refs": refs, "account": account, "sub_type": sub_type, "store": store,
                "conversion_actions": list(conversion_actions if conversion_actions is not None
                                           else [INSTALL_ACTION]), "end_date": end_date}

    @classmethod
    def from_specs(cls, specs: Iterable[CampaignSpec], **kw: Any) -> "FakeGoogleAdsClient":
        camps = {s.campaign_id: cls.camp_state(name=s.name, status=s.status, bidding=s.bidding,
                                               tcpa=s.tcpa or 0.0, app=s.app_id, goal=s.goal, budget=s.budget,
                                               shared=s.shared_budget, refs=2 if s.shared_budget else 1,
                                               cid=s.campaign_id)
                 for s in specs}
        return cls(camps, **kw)

    # ---- giao thức
    def sleep(self, seconds: float) -> None:
        self.slept.append(seconds)

    def read_campaign(self, account: str, campaign_id: str) -> dict[str, Any]:
        """Đúng dict của google_ads_update.read_campaign (đi qua chính hàm của writer)."""
        import google_ads_update as gau
        api = gau.Api(self.creds, account, set(self.direct_accounts), transport=self.transport, sleep=self.sleep)
        return gau.read_campaign(api, campaign_id)

    def read_ad(self, account: str, ad_id: str) -> dict[str, Any]:
        """Đúng dict của google_ads_update.read_ad (đi qua chính hàm của writer)."""
        import google_ads_update as gau
        api = gau.Api(self.creds, account, set(self.direct_accounts), transport=self.transport, sleep=self.sleep)
        return gau.read_ad(api, ad_id)

    def add_ad(self, ad_id: str, campaign_id: str, headlines: list[str], descriptions: list[str], *,
               ad_group: str = "701", status: str = "ENABLED", review: str = "REVIEWED",
               images: Iterable[str] = (), videos: Iterable[str] = (), approval: str = "APPROVED",
               ad_strength: str = "GOOD") -> dict[str, Any]:
        self.ads[str(ad_id)] = {"campaign": str(campaign_id), "ad_group": ad_group, "status": status,
                                "review": review, "headlines": list(headlines), "descriptions": list(descriptions),
                                "line_status": {}, "labels": {}, "images": list(images), "videos": list(videos),
                                "approval": approval, "ad_strength": ad_strength}
        if str(ad_group) not in self.ad_groups:
            self.ad_groups[str(ad_group)] = {"campaign": str(campaign_id), "name": f"ag_{ad_group}",
                                             "status": "ENABLED", "type": ""}
        for r in list(images):
            self.assets.setdefault(str(r), {"type": "IMAGE"})
        for r in list(videos):
            self.assets.setdefault(str(r), {"type": "YOUTUBE_VIDEO"})
        return self.ads[str(ad_id)]

    # ---- kịch bản đổi khung (SPEC v3)
    def add_ad_group(self, ad_group_id: str, campaign_id: str, *, name: Optional[str] = None,
                     status: str = "ENABLED", type_: str = "") -> dict[str, Any]:
        self.ad_groups[str(ad_group_id)] = {"campaign": str(campaign_id), "name": name or f"ag_{ad_group_id}",
                                            "status": status, "type": type_}
        return self.ad_groups[str(ad_group_id)]

    def add_media_ad(self, ad_id: str, campaign_id: str, ad_group_id: str, *, images: Iterable[str] = (),
                     videos: Iterable[str] = (), headlines: Optional[list[str]] = None,
                     descriptions: Optional[list[str]] = None, status: str = "ENABLED",
                     approval: str = "APPROVED") -> dict[str, Any]:
        """Ad App có ảnh / video (resource name). Đặt vào camp của app KHÁC = kịch bản 'asset của sản phẩm khác'."""
        return self.add_ad(ad_id, campaign_id, headlines or ["h1", "h2"], descriptions or ["d1"],
                           ad_group=str(ad_group_id), status=status, images=images, videos=videos, approval=approval)

    def disapprove_ad(self, ad_id: str) -> None:
        self.ads[str(ad_id)]["approval"] = "DISAPPROVED"

    def add_criterion(self, campaign_id: str, crit: dict[str, Any]) -> None:
        self.criteria.setdefault(str(campaign_id), []).append(dict(crit))

    def add_ad_group_criterion(self, ad_group_id: str, crit: Optional[dict[str, Any]] = None) -> None:
        """Criterion cấp ad group (vd audience) — nguồn có tín hiệu audience thì writer trả ADGROUP_HAS_CRITERIA."""
        self.ad_group_criteria.setdefault(str(ad_group_id), []).append(dict(crit or {"type": "USER_INTEREST"}))

    def human_pause_ad_group(self, ad_group_id: str, *, user: str = FAKE_HUMAN, at: Optional[datetime] = None) -> None:
        """Người tạm dừng ad group trên giao diện: đổi live + change_event AD_GROUP của người."""
        ag = self.ad_groups[str(ad_group_id)]
        ag["status"] = "PAUSED"
        self._event(ag["campaign"], "AD_GROUP", f"customers/{self._acct_of(ag['campaign'])}/adGroups/{ad_group_id}",
                    "UPDATE", actor=user, client_type="GOOGLE_ADS_WEB_CLIENT", changed="status", at=at)

    def ad_group_status(self, ad_group_id: str) -> str:
        return self.ad_groups[str(ad_group_id)]["status"]

    def ad_status(self, ad_id: str) -> str:
        return self.ads[str(ad_id)]["status"]

    def find_campaign(self, name: str) -> Optional[str]:
        return next((cid for cid, c in self.camps.items() if c["name"] == name and c["status"] != _RMD), None)

    def find_ad_group(self, campaign_id: str, name: str) -> Optional[str]:
        return next((a for a, g in self.ad_groups.items()
                     if g["campaign"] == str(campaign_id) and g["name"] == name and g["status"] != _RMD), None)

    def create_events(self) -> list[dict[str, Any]]:
        return [e for e in self.events if e.get("resource_change_operation") == "CREATE"]

    def _acct_of(self, cid: str) -> str:
        return str((self.camps.get(str(cid)) or {}).get("account") or self.account)

    def _event(self, cid: str, rtype: str, res: str, op: str, *, actor: Optional[str] = None,
               client_type: str = "GOOGLE_ADS_API", changed: str = "", at: Optional[datetime] = None) -> None:
        c = self.camps.get(str(cid)) or {}
        ts = (at or self.clock()).astimezone(timezone.utc)
        acct = c.get("account", self.account)
        self.events.append({"change_date_time": ts.strftime("%Y-%m-%d %H:%M:%S.000000"),
                            "resource_change_operation": op, "client_type": client_type,
                            "user_email": actor or self.bot_identity, "campaign.id": str(cid),
                            "campaign.name": c.get("name", ""), "ad_group": "", "asset": "",
                            "old_tcpa": "", "new_tcpa": "", "old_budget": "", "new_budget": "",
                            "old_resource": "{}", "new_resource": "{}", "change_resource_type": rtype,
                            "change_resource_name": res, "changed_fields": changed,
                            "change_event": f"customers/{acct}/changeEvents/{len(self.events) + 1}~{cid}"})

    def human_edit_ad(self, ad_id: str, field_type: str, texts: list[str], *, user: str = FAKE_HUMAN,
                      at: Optional[datetime] = None) -> None:
        """Người sửa chữ của ad trên giao diện: đổi live + change_event AD của người."""
        d = self.ads[str(ad_id)]
        d["headlines" if field_type == "HEADLINE" else "descriptions"] = list(texts)
        self._ad_event(d, str(ad_id), actor=user, client_type="GOOGLE_ADS_WEB_CLIENT", at=at)

    def _ad_event(self, d: dict[str, Any], ad_id: str, *, actor: str, client_type: str,
                  at: Optional[datetime] = None) -> None:
        c = self.camps.get(d["campaign"]) or {}
        ts = (at or self.clock()).astimezone(timezone.utc)
        acct = c.get("account", self.account)
        self.events.append({"change_date_time": ts.strftime("%Y-%m-%d %H:%M:%S.000000"),
                            "resource_change_operation": "UPDATE", "client_type": client_type, "user_email": actor,
                            "campaign.id": d["campaign"], "campaign.name": c.get("name", ""),
                            "ad_group": f"customers/{acct}/adGroups/{d['ad_group']}", "asset": "",
                            "old_tcpa": "", "new_tcpa": "", "old_budget": "", "new_budget": "",
                            "old_resource": "{}", "new_resource": "{}", "change_resource_type": "AD",
                            "change_resource_name": f"customers/{acct}/ads/{ad_id}",
                            "changed_fields": "app_ad.headlines,app_ad.descriptions",
                            "change_event": f"customers/{acct}/changeEvents/{len(self.events) + 1}~{d['campaign']}"})

    def _ad_row(self, ad_id: str) -> dict[str, Any]:
        d = self.ads[ad_id]
        c = self.camps.get(d["campaign"]) or {}

        def items(lst: list[str]) -> list[dict[str, Any]]:
            return [{"text": t, "policySummaryInfo": {"approvalStatus": d["line_status"].get(t, "APPROVED")}}
                    for t in lst]
        return {"customer": {"currencyCode": self.currency},
                "campaign": {"id": d["campaign"], "appCampaignSetting": {"appId": c.get("app", FAKE_APP)}},
                "adGroup": {"id": d["ad_group"]},
                "adGroupAd": {"status": d["status"], "policySummary": {"approvalStatus": "APPROVED",
                                                                       "reviewStatus": d["review"]},
                              "ad": {"id": ad_id, "appAd": {"headlines": items(d["headlines"]),
                                                            "descriptions": items(d["descriptions"])}}}}

    def read_change_events(self, account: str, campaign_id: Optional[str], since: datetime) -> list[dict[str, Any]]:
        out = []
        for e in self.events:
            if campaign_id and str(e.get("campaign.id")) != str(campaign_id):
                continue
            ts = datetime.strptime(e["change_date_time"][:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
            if ts >= since.astimezone(timezone.utc):
                out.append(dict(e))
        return out

    def read_campaign_labels(self, account: str, campaign_id: str) -> list[str]:
        """Nhãn LIVE của camp (`camps[cid]["labels"]`, mặc định không nhãn). script["labels"] = "boom" → lỗi đọc."""
        beh = self.script.get("labels") or []
        if beh and beh.pop(0) == "boom":
            raise RuntimeError("giả lập lỗi đọc nhãn")
        camp = self.camps.get(str(campaign_id))
        if camp is None:
            raise KeyError(f"không có camp {campaign_id}")
        return list(camp.get("labels") or [])

    def transport(self, url: str, *, headers: Optional[dict] = None, json_body: Optional[dict] = None,
                  data: Optional[dict] = None, timeout: float = 60) -> tuple[int, str, dict]:
        if "oauth2" in url:
            # script["oauth"] = ["invalid_grant"] → refresh token chết (U4 kiểm sức khoẻ chìa)
            ob = self.script.get("oauth") or []
            if ob and ob.pop(0) == "invalid_grant":
                return 400, '{"error": "invalid_grant", "error_description": "Token has been expired or revoked."}', {}
            return 200, '{"access_token": "tok"}', {}
        if "searchStream" in url:
            kind = "search"
        else:
            kind = "validate" if (json_body or {}).get("validateOnly") else "real"
            self._assert_no_remove(json_body)
        self.calls.append({"kind": kind, "url": url, "headers": dict(headers or {}), "body": json_body})
        m_acct = re.search(r"/customers/(\d+)", url)
        if m_acct and m_acct.group(1) in self.direct_accounts and "login-customer-id" in (headers or {}):
            return 403, '{"error": {"code": 403, "status": "PERMISSION_DENIED", "details": ' \
                        '[{"errors": [{"errorCode": {"authorizationError": "USER_PERMISSION_DENIED"}}]}]}}', {}
        beh = self.script[kind].pop(0) if self.script[kind] else None
        if beh == "401":
            return 401, '{"error": {"code": 401, "status": "UNAUTHENTICATED"}}', {}
        if beh == "429":
            return 429, '{"error": {"status": "RESOURCE_EXHAUSTED"}}', {}
        if beh == "500":
            return 500, "backend error", {}
        if beh == "400":
            return 400, '{"error": {"status": "INVALID_ARGUMENT"}}', {}
        if beh == "timeout":
            raise _transport_timeout("giả lập quá giờ")
        if beh in ("timeout_after_apply", "timeout_after_commit"):
            self._apply(url, json_body or {})
            raise _transport_timeout("giả lập quá giờ sau khi Google đã nhận")
        if beh == "resource_limit":
            return 400, json.dumps({"error": {"code": 400, "status": "INVALID_ARGUMENT", "details": [{"errors": [
                {"errorCode": {"resourceCountLimitExceededError": "RESOURCE_LIMIT"},
                 "message": "giả lập: vượt trần số tài nguyên"}]}]}}), {}
        if beh == "timeout_other":
            for c in self.camps.values():
                c["tcpa"] += 123 * MICROS
            raise _transport_timeout("giả lập quá giờ")
        if beh == "html200":
            self._apply(url, json_body or {})
            return 200, "<html>proxy</html>", {}
        if beh == "boom":
            raise RuntimeError("lỗi lạ giả lập")
        if kind == "search":
            return 200, json.dumps([{"results": self._search((json_body or {}).get("query", ""))}]), \
                {"request-id": "rid-search"}
        seg, verb = _seg_verb(url)
        if seg == "googleAds" and verb == "mutate":
            status, payload = self._batch(json_body or {}, commit=(kind == "real"))
            if status != 200:
                return status, json.dumps(payload), {}
            return 200, json.dumps(payload if kind == "real" else {}), \
                {"request-id": f"rid-{kind}-{len(self.calls)}"}
        if kind == "validate":
            err = self._check_status_op(url, json_body or {})
            if err:
                return 400, json.dumps(err), {}
            return 200, "{}", {"request-id": "rid-validate"}
        err = self._check_status_op(url, json_body or {})
        if err:
            return 400, json.dumps(err), {}
        self._apply(url, json_body or {})
        res = (json_body or {}).get("operations", [{}])[0].get("update", {}).get("resourceName", "")
        return 200, json.dumps({"results": [{"resourceName": res}]}), {"request-id": f"rid-real-{len(self.calls)}"}

    # ---- đổi khung (SPEC v3): không bao giờ xoá, lệnh tạo nhiều operation với id tạm
    def _assert_no_remove(self, body: Any) -> None:
        def walk(o: Any) -> None:
            if isinstance(o, Mapping):
                for k, v in o.items():
                    if str(k).lower() == _RM:
                        raise RemoveReachedClient("REMOVE reached client — operation xoá tới client giả")
                    if str(k) == "status" and str(v).upper() == _RMD:
                        raise RemoveReachedClient("REMOVE reached client — trạng thái xoá tới client giả")
                    walk(v)
            elif isinstance(o, list):
                for x in o:
                    walk(x)
        walk(body)

    @staticmethod
    def _err(code_key: str, code_val: str, msg: str) -> dict[str, Any]:
        return {"error": {"code": 400, "status": "INVALID_ARGUMENT",
                          "details": [{"errors": [{"errorCode": {code_key: code_val}, "message": msg}]}]}}

    def _check_status_op(self, url: str, body: Mapping[str, Any]) -> Optional[dict[str, Any]]:
        """Lệnh đổi trạng thái ad group / ad: tài nguyên phải tồn tại (giả lập lỗi Google khi id sai)."""
        seg, _verb = _seg_verb(url)
        upd = ((body.get("operations") or [{}])[0] or {}).get("update") or {}
        rid = str(upd.get("resourceName") or "").rsplit("/", 1)[-1]
        if seg == "adGroups" and rid not in self.ad_groups:
            return self._err("adGroupError", "AD_GROUP_NOT_FOUND", f"không có ad group {rid}")
        if seg == "adGroupAds" and rid.split("~")[-1] not in self.ads:
            return self._err("adGroupAdError", "AD_NOT_FOUND", f"không có ad {rid}")
        return None

    def _new_id(self, kind: str) -> str:
        self._next_id[kind] += 1
        return str(self._next_id[kind])

    def _batch(self, body: Mapping[str, Any], *, commit: bool) -> tuple[int, dict[str, Any]]:
        """GoogleAdsService.Mutate giả: chạy toàn bộ operation trên BẢN SAO trạng thái (nguyên tử — lỗi thì không gì
        được áp); commit=True mới ghi vào trạng thái thật + sinh change_event CREATE cho từng tài nguyên."""
        import copy as _copy
        snap = (_copy.deepcopy(self.camps), _copy.deepcopy(self.ad_groups), _copy.deepcopy(self.ads),
                _copy.deepcopy(self.criteria), dict(self._next_id), len(self.events))
        temp: dict[str, str] = {}
        responses: list[dict[str, Any]] = []
        budgets: dict[str, int] = {}
        try:
            for item in body.get("mutateOperations") or []:
                if not isinstance(item, Mapping) or len(item) != 1:
                    raise _FakeApiError(self._err("mutateError", "INVALID_OPERATION", "operation sai dạng"))
                (okey, op), = item.items()
                create = (op or {}).get("create")
                if not isinstance(create, Mapping):
                    raise _FakeApiError(self._err("mutateError", "UNSUPPORTED", f"{okey}: chỉ hỗ trợ create"))
                kind = okey[:-len("Operation")] if okey.endswith("Operation") else okey
                responses.append(self._create(kind, dict(create), temp, budgets))
        except _FakeApiError as e:
            (self.camps, self.ad_groups, self.ads, self.criteria, self._next_id), n_ev = snap[:5], snap[5]
            del self.events[n_ev:]
            return 400, e.payload
        if not commit:
            (self.camps, self.ad_groups, self.ads, self.criteria, self._next_id), n_ev = snap[:5], snap[5]
            del self.events[n_ev:]
            return 200, {}
        if self.drift:
            for r in responses:
                cid = str(next(iter(r.values()))["resourceName"]).rsplit("/", 1)[-1]
                if cid in self.camps:
                    self.drift(self.camps[cid])
        return 200, {"mutateOperationResponses": responses}

    def _resolve(self, ref: Any, temp: Mapping[str, str]) -> str:
        r = str(ref or "")
        if r in temp:
            return temp[r]
        if re.search(r"/-\d+$", r):
            raise _FakeApiError(self._err("mutateError", "RESOURCE_NOT_FOUND", f"id tạm chưa tạo: {r}"))
        return r

    def _create(self, kind: str, c: dict[str, Any], temp: dict[str, str], budgets: dict[str, int]) -> dict[str, Any]:
        acct = self.account
        res_tmp = str(c.get("resourceName") or "")
        if kind == "campaignBudget":
            bid = self._new_id("campaignBudgets")
            real = f"customers/{acct}/campaignBudgets/{bid}"
            budgets[real] = int(c.get("amountMicros") or 0)
            if res_tmp:
                temp[res_tmp] = real
            return {"campaignBudgetResult": {"resourceName": real}}
        if kind == "campaign":
            name = str(c.get("name") or "")
            if self.find_campaign(name):
                raise _FakeApiError(self._err("campaignError", "DUPLICATE_CAMPAIGN_NAME", f"trùng tên camp {name}"))
            bud = self._resolve(c.get("campaignBudget"), temp)
            if bud not in budgets:
                raise _FakeApiError(self._err("campaignError", "INVALID_BUDGET", "camp mới phải dùng ngân sách mới"))
            cid = self._new_id("campaigns")
            app = (c.get("appCampaignSetting") or {})
            tcpa = int(((c.get("targetCpa") or {}).get("targetCpaMicros")) or 0)
            end = str(c.get("endDateTime") or "")[:10] or None
            self.camps[cid] = {"name": name, "status": str(c.get("status") or "PAUSED").upper(),
                               "bidding": "TARGET_CPA" if tcpa else str(c.get("biddingStrategyType") or ""),
                               "portfolio": "", "tcpa": tcpa, "app": str(app.get("appId") or ""),
                               "goal": str(app.get("biddingStrategyGoalType") or ""), "budget": budgets[bud],
                               "budget_res": bud, "shared": False, "refs": 1, "account": acct,
                               "sub_type": str(c.get("advertisingChannelSubType") or ""),
                               "store": str(app.get("appStore") or ""),
                               "conversion_actions": [str(x) for x in ((c.get("selectiveOptimization") or {})
                                                                       .get("conversionActions") or [])],
                               "end_date": end}
            self.criteria[cid] = []
            real = f"customers/{acct}/campaigns/{cid}"
            if res_tmp:
                temp[res_tmp] = real
            self._event(cid, "CAMPAIGN_BUDGET", bud, "CREATE", changed="amount_micros")
            self._event(cid, "CAMPAIGN", real, "CREATE", changed="name,status")
            return {"campaignResult": {"resourceName": real}}
        if kind == "campaignCriterion":
            camp = self._resolve(c.get("campaign"), temp)
            cid = camp.rsplit("/", 1)[-1]
            if cid not in self.camps:
                raise _FakeApiError(self._err("criterionError", "CAMPAIGN_NOT_FOUND", f"không có camp {cid}"))
            crit_id = self._new_id("campaignCriteria")
            if c.get("location"):
                crit = {"type": "LOCATION", "geo": str((c["location"] or {}).get("geoTargetConstant") or "")}
            elif c.get("language"):
                crit = {"type": "LANGUAGE", "language": str((c["language"] or {}).get("languageConstant") or "")}
            else:
                raise _FakeApiError(self._err("criterionError", "UNSUPPORTED", "chỉ LOCATION / LANGUAGE"))
            crit["negative"] = bool(c.get("negative"))
            crit["id"] = crit_id
            self.criteria.setdefault(cid, []).append(crit)
            real = f"customers/{acct}/campaignCriteria/{cid}~{crit_id}"
            self._event(cid, "CAMPAIGN_CRITERION", real, "CREATE", changed="criterion")
            return {"campaignCriterionResult": {"resourceName": real}}
        if kind == "adGroup":
            camp = self._resolve(c.get("campaign"), temp)
            cid = camp.rsplit("/", 1)[-1]
            if cid not in self.camps:
                raise _FakeApiError(self._err("adGroupError", "CAMPAIGN_NOT_FOUND", f"không có camp {cid}"))
            name = str(c.get("name") or "")
            if self.find_ad_group(cid, name):
                raise _FakeApiError(self._err("adGroupError", "DUPLICATE_ADGROUP_NAME", f"trùng tên ad group {name}"))
            live = [a for a, g in self.ad_groups.items() if g["campaign"] == cid and g["status"] != _RMD]
            if len(live) >= self.max_ad_groups_per_campaign:
                raise _FakeApiError(self._err("resourceCountLimitExceededError", "RESOURCE_LIMIT",
                                              "vượt trần ad group / camp"))
            agid = self._new_id("adGroups")
            self.ad_groups[agid] = {"campaign": cid, "name": name, "status": str(c.get("status") or "ENABLED").upper(),
                                    "type": str(c.get("type") or "")}
            real = f"customers/{acct}/adGroups/{agid}"
            if res_tmp:
                temp[res_tmp] = real
            self._event(cid, "AD_GROUP", real, "CREATE", changed="name,status")
            return {"adGroupResult": {"resourceName": real}}
        if kind == "adGroupAd":
            ag_ref = self._resolve(c.get("adGroup"), temp)
            agid = ag_ref.rsplit("/", 1)[-1]
            ag = self.ad_groups.get(agid)
            if ag is None:
                raise _FakeApiError(self._err("adGroupAdError", "AD_GROUP_NOT_FOUND", f"không có ad group {agid}"))
            app_ad = ((c.get("ad") or {}).get("appAd") or {})
            ad_id = self._new_id("ads")
            self.ads[ad_id] = {"campaign": ag["campaign"], "ad_group": agid,
                               "status": str(c.get("status") or "ENABLED").upper(), "review": "REVIEW_IN_PROGRESS",
                               "headlines": [str((x or {}).get("text") or "") for x in app_ad.get("headlines") or []],
                               "descriptions": [str((x or {}).get("text") or "")
                                                for x in app_ad.get("descriptions") or []],
                               "line_status": {}, "labels": {},
                               "images": [str((x or {}).get("asset") or "") for x in app_ad.get("images") or []],
                               "videos": [str((x or {}).get("asset") or "") for x in app_ad.get("youtubeVideos") or []],
                               "approval": "DISAPPROVED" if self.disapprove_created_ads else "APPROVED",
                               "ad_strength": "PENDING"}
            real = f"customers/{self._acct_of(ag['campaign'])}/adGroupAds/{agid}~{ad_id}"
            self._event(ag["campaign"], "AD_GROUP_AD", real, "CREATE", changed="ad")
            return {"adGroupAdResult": {"resourceName": real}}
        raise _FakeApiError(self._err("mutateError", "UNSUPPORTED", f"loại operation {kind} không hỗ trợ"))

    # ---- tiện cho selftest
    def kinds(self) -> list[str]:
        return [c["kind"] for c in self.calls]

    def real_writes(self) -> list[dict[str, Any]]:
        return [c for c in self.calls if c["kind"] == "real"]

    def validations(self) -> list[dict[str, Any]]:
        return [c for c in self.calls if c["kind"] == "validate"]

    def value(self, campaign_id: str, field_: str) -> Any:
        """Giá trị hiện tại theo ĐƠN VỊ TIỀN (không micros) / trạng thái."""
        c = self.camps[campaign_id]
        f = T.Field(field_)
        if f is T.Field.STATUS:
            return c["status"]
        if f is T.Field.END_DATE:
            return c.get("end_date")
        return (c["tcpa"] if f is T.Field.TARGET_CPA else c["budget"]) / MICROS

    def human_edit(self, campaign_id: str, field_: str, value: Any, *, user: str = FAKE_HUMAN,
                   client_type: str = "GOOGLE_ADS_WEB_CLIENT", at: Optional[datetime] = None) -> None:
        """Giả lập người sửa trên giao diện (đổi live + sinh change_event của người)."""
        self._set(campaign_id, T.Field(field_), value, actor=user, client_type=client_type, at=at)

    # ---- nội bộ
    def _row(self, cid: str) -> dict[str, Any]:
        c = self.camps[cid]
        camp = {"id": cid, "name": c["name"], "status": c["status"], "biddingStrategyType": c["bidding"],
                "appCampaignSetting": {"appId": c["app"], "biddingStrategyGoalType": c["goal"],
                                       "appStore": c.get("store") or "GOOGLE_APP_STORE"},
                "campaignBudget": c["budget_res"], "resourceName": f"customers/{c['account']}/campaigns/{cid}",
                "advertisingChannelType": "MULTI_CHANNEL",
                "advertisingChannelSubType": c.get("sub_type") or "APP_CAMPAIGN",
                "selectiveOptimization": {"conversionActions": list(c.get("conversion_actions") or [])}}
        if c.get("end_date"):
            camp["endDateTime"] = f"{c['end_date']} 23:59:59"
        if c["tcpa"]:
            camp["targetCpa"] = {"targetCpaMicros": str(c["tcpa"])}
        if c["portfolio"]:
            camp["biddingStrategy"] = c["portfolio"]
        bud = {"resourceName": c["budget_res"], "amountMicros": str(c["budget"]), "explicitlyShared": c["shared"]}
        if c["refs"] is not None:
            bud["referenceCount"] = str(c["refs"])
        return {"customer": {"currencyCode": self.currency, "timeZone": self.time_zone}, "campaign": camp,
                "campaignBudget": bud}

    def _ag_row(self, agid: str) -> dict[str, Any]:
        g = self.ad_groups[agid]
        acct = self._acct_of(g["campaign"])
        return {"campaign": {"id": g["campaign"], "name": (self.camps.get(g["campaign"]) or {}).get("name", ""),
                             "status": (self.camps.get(g["campaign"]) or {}).get("status", ""),
                             "appCampaignSetting": {"appId": (self.camps.get(g["campaign"]) or {}).get("app", "")}},
                "adGroup": {"id": agid, "name": g["name"], "status": g["status"], "type": g.get("type") or "",
                            "resourceName": f"customers/{acct}/adGroups/{agid}",
                            "campaign": f"customers/{acct}/campaigns/{g['campaign']}"}}

    def _media_row(self, ad_id: str) -> dict[str, Any]:
        d = self.ads[ad_id]
        c = self.camps.get(d["campaign"]) or {}
        acct = c.get("account", self.account)
        return {"campaign": {"id": d["campaign"], "appCampaignSetting": {"appId": c.get("app", "")}},
                "adGroup": {"id": d["ad_group"], "status": (self.ad_groups.get(d["ad_group"]) or {}).get("status", "")},
                "adGroupAd": {"status": d["status"], "adStrength": d.get("ad_strength", ""),
                              "resourceName": f"customers/{acct}/adGroupAds/{d['ad_group']}~{ad_id}",
                              "policySummary": {"approvalStatus": d.get("approval", "APPROVED"),
                                                "reviewStatus": d.get("review", "REVIEWED")},
                              "ad": {"id": ad_id, "appAd": {
                                  "headlines": [{"text": t} for t in d.get("headlines") or []],
                                  "descriptions": [{"text": t} for t in d.get("descriptions") or []],
                                  "images": [{"asset": a} for a in d.get("images") or []],
                                  "youtubeVideos": [{"asset": a} for a in d.get("videos") or []]}}}}

    @staticmethod
    def _q_eq(query: str, field_: str) -> Optional[str]:
        """Giá trị so bằng trong WHERE: tên → chuỗi trong nháy đơn; id → chữ số."""
        pat = r"\s*=\s*'([^']*)'" if field_.endswith(".name") else r"\s*=\s*(\d+)"
        m = re.search(rf"(?<![\w.]){re.escape(field_)}{pat}", query)
        return m.group(1) if m else None

    def _search_tree(self, query: str) -> Optional[list[dict[str, Any]]]:
        """Truy vấn đọc cây của lệnh đổi khung (FROM ad_group / ad_group_ad / campaign_criterion / ad_group_criterion /
        asset / campaign theo tên). None = không phải truy vấn cây (đi nhánh cũ)."""
        fm = re.search(r"\bFROM\s+([a-z_]+)", query)
        src = fm.group(1) if fm else ""
        cid = self._q_eq(query, "campaign.id")
        agid = self._q_eq(query, "ad_group.id")
        if src == "ad_group":
            name = self._q_eq(query, "ad_group.name")
            return [self._ag_row(a) for a, g in sorted(self.ad_groups.items())
                    if g["status"] != _RMD and (cid is None or g["campaign"] == cid) and (agid is None or a == agid)
                    and (name is None or g["name"] == name)]
        if src == "ad_group_ad" and not re.search(r"ad_group_ad\.ad\.id\s*=", query):
            return [self._media_row(a) for a, d in sorted(self.ads.items())
                    if d["status"] != _RMD and (cid is None or d["campaign"] == cid)
                    and (agid is None or d["ad_group"] == agid)]
        if src == "campaign_criterion":
            out = []
            for c2, crits in sorted(self.criteria.items()):
                if cid is not None and c2 != cid:
                    continue
                for cr in crits:
                    row: dict[str, Any] = {"type": cr["type"], "negative": bool(cr.get("negative")),
                                           "criterionId": str(cr.get("id") or "")}
                    if cr["type"] == "LOCATION":
                        row["location"] = {"geoTargetConstant": cr.get("geo")}
                    elif cr["type"] == "LANGUAGE":
                        row["language"] = {"languageConstant": cr.get("language")}
                    out.append({"campaign": {"id": c2}, "campaignCriterion": row})
            return out
        if src == "ad_group_criterion":
            out = []
            for a, crits in sorted(self.ad_group_criteria.items()):
                g = self.ad_groups.get(a) or {}
                if (agid is not None and a != agid) or (cid is not None and g.get("campaign") != cid):
                    continue
                for cr in crits:
                    out.append({"campaign": {"id": g.get("campaign", "")}, "adGroup": {"id": a},
                                "adGroupCriterion": {"type": cr.get("type"), "negative": bool(cr.get("negative"))}})
            return out
        if src == "asset":
            names = set(re.findall(r"customers/\d+/assets/\d+", query))
            return [{"asset": {"resourceName": r, "id": r.rsplit("/", 1)[-1], "type": a.get("type", "")}}
                    for r, a in sorted(self.assets.items()) if not names or r in names]
        name = self._q_eq(query, "campaign.name") if src == "campaign" else None
        if name is not None:
            return [self._row(c2) for c2, c in sorted(self.camps.items()) if c["name"] == name and c["status"] != _RMD]
        return None

    def _search(self, query: str) -> list[dict[str, Any]]:
        am = re.search(r"ad_group_ad\.ad\.id\s*=\s*(\d+)", query)
        if am:
            return [self._ad_row(am.group(1))] if am.group(1) in self.ads else []
        tree = self._search_tree(query)
        if tree is not None:
            return tree
        m = re.search(r"campaign\.id\s*=\s*(\d+)", query)
        if "change_event" in query:
            rows = [e for e in self.events if not m or str(e.get("campaign.id")) == m.group(1)]
            return [{"changeEvent": {"changeDateTime": e["change_date_time"],
                                     "changeResourceType": e["change_resource_type"],
                                     "clientType": e["client_type"], "userEmail": e["user_email"],
                                     "changedFields": e["changed_fields"]},
                     "campaign": {"id": e["campaign.id"]}} for e in rows]
        if m:
            return [self._row(m.group(1))] if m.group(1) in self.camps else []
        return [self._row(cid) for cid in self.camps]

    def _apply(self, url: str, body: dict[str, Any]) -> None:
        seg, verb = _seg_verb(url)
        if seg == "googleAds" and verb == "mutate":
            status, payload = self._batch(body, commit=True)
            if status != 200:
                raise ValueError(f"giả lập Google từ chối lệnh nhiều operation: {payload}")
            return
        op = (body.get("operations") or [{}])[0]
        upd = op.get("update", {})
        if seg in ("adGroups", "adGroupAds"):
            # AdGroupService.MutateAdGroups / AdGroupAdService.MutateAdGroupAds: chỉ đổi status (ENABLED / PAUSED)
            rid = str(upd.get("resourceName", "")).rsplit("/", 1)[-1]
            st = str(upd.get("status") or "").upper()
            if st not in ("ENABLED", "PAUSED"):
                raise ValueError(f"giả lập: trạng thái {st!r} không hỗ trợ")
            if seg == "adGroups":
                ag = self.ad_groups[rid]
                ag["status"] = st
                self._event(ag["campaign"], "AD_GROUP", f"customers/{self._acct_of(ag['campaign'])}/adGroups/{rid}",
                            "UPDATE", changed="status")
            else:
                agid, ad_id = rid.split("~", 1)
                d = self.ads[ad_id]
                d["status"] = st
                self._event(d["campaign"], "AD_GROUP_AD",
                            f"customers/{self._acct_of(d['campaign'])}/adGroupAds/{agid}~{ad_id}", "UPDATE",
                            changed="status")
            return
        if seg == "ads":
            # AdService: thay TRỌN danh sách một loại dòng (updateMask appAd.headlines|appAd.descriptions); kiểm như
            # Google: đúng 5 dòng, không trùng, độ rộng; sinh change_event AD của bot
            ad_id = str(upd.get("resourceName", "")).rsplit("/", 1)[-1]
            d = self.ads.get(ad_id)
            mask = str(op.get("updateMask") or "")
            key = mask.split(".", 1)[1] if "." in mask else ""
            texts = [str(x.get("text") or "") for x in ((upd.get("appAd") or {}).get(key) or [])]
            if d is None or key not in ("headlines", "descriptions") or len(texts) != 5 \
                    or len({t.casefold() for t in texts}) != 5:
                raise ValueError(f"giả lập Google từ chối lệnh sửa ad {ad_id}")
            old = set(d[key])
            d[key] = texts
            if self.disapprove_new:
                for t in texts:
                    if t not in old:
                        d["line_status"][t] = "DISAPPROVED"
            self._ad_event(d, ad_id, actor=self.bot_identity, client_type="GOOGLE_ADS_API")
            if self.drift:
                self.drift(d)
            return
        if "campaignBudgets" in url:
            for cid, c in self.camps.items():
                if c["budget_res"] == upd.get("resourceName"):
                    self._set(cid, T.Field.DAILY_BUDGET, int(upd["amountMicros"]) / MICROS, actor=self.bot_identity,
                              client_type="GOOGLE_ADS_API")
                    if self.drift:
                        self.drift(c)
            return
        cid = str(upd.get("resourceName", "")).rsplit("/", 1)[-1]
        if cid not in self.camps:
            return
        if "targetCpa" in upd:
            self._set(cid, T.Field.TARGET_CPA, int(upd["targetCpa"]["targetCpaMicros"]) / MICROS,
                      actor=self.bot_identity, client_type="GOOGLE_ADS_API")
        if "status" in upd:
            self._set(cid, T.Field.STATUS, upd["status"], actor=self.bot_identity, client_type="GOOGLE_ADS_API")
        if "endDateTime" in upd:
            self.camps[cid]["end_date"] = str(upd["endDateTime"] or "")[:10] or None
            self._event(cid, "CAMPAIGN", f"customers/{self.camps[cid]['account']}/campaigns/{cid}", "UPDATE",
                        changed="end_date_time")
        if self.drift:
            self.drift(self.camps[cid])

    def _set(self, cid: str, f: T.Field, value: Any, *, actor: str, client_type: str,
             at: Optional[datetime] = None) -> None:
        c = self.camps[cid]
        ts = (at or self.clock()).astimezone(timezone.utc)
        row = {"change_date_time": ts.strftime("%Y-%m-%d %H:%M:%S.000000"), "resource_change_operation": "UPDATE",
               "client_type": client_type, "user_email": actor, "campaign.id": cid, "campaign.name": c["name"],
               "ad_group": "", "asset": "", "old_tcpa": "", "new_tcpa": "", "old_budget": "", "new_budget": "",
               "old_resource": "{}", "new_resource": "{}",
               "change_event": f"customers/{c['account']}/changeEvents/{len(self.events) + 1}~{cid}"}
        if f is T.Field.DAILY_BUDGET:
            old = c["budget"] / MICROS
            c["budget"] = int(round(float(value) * MICROS))
            row.update(change_resource_type="CAMPAIGN_BUDGET", change_resource_name=c["budget_res"],
                       changed_fields="amount_micros", old_budget=old, new_budget=float(value))
        elif f is T.Field.TARGET_CPA:
            old = c["tcpa"] / MICROS
            c["tcpa"] = int(round(float(value) * MICROS))
            row.update(change_resource_type="CAMPAIGN", changed_fields="target_cpa.target_cpa_micros",
                       change_resource_name=f"customers/{c['account']}/campaigns/{cid}", old_tcpa=old,
                       new_tcpa=float(value))
        else:
            c["status"] = str(value).upper()
            row.update(change_resource_type="CAMPAIGN", changed_fields="status",
                       change_resource_name=f"customers/{c['account']}/campaigns/{cid}")
        self.events.append(row)


# --------------------------------------------------------------------------- hộp thư giả
AUTH_PASS = "mx.google.com; dkim=pass header.i=@{d}; spf=pass smtp.mailfrom={d}; dmarc=pass header.from={d}"


class FakeMailbox:
    """Hộp thư bot giả (giao thức types.MailClient). Không gửi gì ra ngoài: `send` chỉ lưu lại.

    Cùng hành vi điểm gửi với run.GmailMailClient: `always_cc` (email) được Cc vào MỌI thư trừ `private=True`;
    `address()` = địa chỉ thật của hộp thư bot (mặc định FAKE_BOT); `fail` (chuỗi) → mọi lời gọi ném T.MailboxError
    (giả lập token hết hạn / hộp thư chưa gắn)."""

    def __init__(self, *, rewrite_msgid: bool = False, readback: bool = True, always_cc: Iterable[str] = (),
                 address: str = FAKE_BOT, fail: str = "") -> None:
        self.inbox: dict[str, T.InboundMail] = {}
        self.sent: list[dict[str, Any]] = []
        self._n = 0
        # Gmail có thể THAY Message-ID tự đặt khi gửi (chưa kiểm) → rewrite_msgid=True giả lập: message_id_of trả id
        # mới; readback=False giả lập đọc lại lỗi (engine lùi về id tự đặt trong thư)
        self.rewrite_msgid = rewrite_msgid
        self.readback = readback
        self._msgids: dict[str, str] = {}
        self.always_cc = [str(x) for x in always_cc or [] if str(x).strip()]
        self.addr = address
        self.fail = fail

    def _check(self) -> None:
        if self.fail:
            raise T.MailboxError(f"Hộp thư bot (giả): {self.fail}", origin="SystemExit")

    def address(self) -> str:
        self._check()
        return self.addr

    def list_messages(self, query: str, since: Optional[datetime] = None) -> list[str]:
        self._check()
        return [mid for mid, m in self.inbox.items() if since is None or m.received_at >= since]

    def get_message(self, message_id: str) -> T.InboundMail:
        self._check()
        return self.inbox[message_id]

    def send(self, msg: Any, *, thread_id: Optional[str] = None, private: bool = False) -> dict[str, Any]:
        self._check()
        if not private and self.always_cc:
            from autopilot_core import people as _people
            _people.add_cc(msg, self.always_cc)
        self._n += 1
        rec = {"id": f"sent-{self._n}", "threadId": thread_id or f"thread-{self._n}", "msg": msg, "private": private}
        try:
            built = msg["Message-ID"] if hasattr(msg, "get") else None
        except Exception:  # noqa: BLE001
            built = None
        rec["message_id"] = (f"<gmail-rewritten-{self._n}@mail.example.test>" if self.rewrite_msgid
                             else str(built or f"<sent-{self._n}@mail.example.test>"))
        self._msgids[rec["id"]] = rec["message_id"]
        self.sent.append(rec)
        return {"id": rec["id"], "threadId": rec["threadId"]}

    def message_id_of(self, sent_id: str) -> str:
        """Đọc lại Message-ID của thư đã gửi (giống GmailMailClient.message_id_of)."""
        if not self.readback:
            raise RuntimeError("đọc lại Message-ID lỗi (giả)")
        return self._msgids.get(sent_id, "")

    def sent_message_id(self, k: int = -1) -> str:
        """Message-ID của thư thứ k đã gửi (để thư trả lời giả đặt In-Reply-To)."""
        return str(self.sent[k].get("message_id") or "")

    def add_reply(self, *, from_addr: str, text: str, thread_id: str, subject: str = "Re: [UAC-DUYET]",
                  html: str = "", received_at: Optional[datetime] = None, dkim: str = "pass", spf: str = "pass",
                  domain: Optional[str] = None, extra_headers: Iterable[tuple[str, str]] = (),
                  in_reply_to: Optional[str] = None, references: Optional[str] = None) -> T.InboundMail:
        self._n += 1
        d = domain or from_addr.rsplit("@", 1)[-1]
        auth = AUTH_PASS.format(d=d).replace("dkim=pass", f"dkim={dkim}").replace("spf=pass", f"spf={spf}")
        mid = f"msg-{self._n}"
        headers = [("From", from_addr), ("Subject", subject), ("Message-ID", f"<{mid}@{d}>"),
                   ("Authentication-Results", auth),
                   ("DKIM-Signature", f"v=1; a=rsa-sha256; d={d}; s=s1; b=fake")] + list(extra_headers)
        if in_reply_to:
            headers.append(("In-Reply-To", in_reply_to))
        if references or in_reply_to:
            headers.append(("References", references or in_reply_to))
        m = T.InboundMail(message_id=mid, thread_id=thread_id,
                          received_at=received_at or datetime.now(timezone.utc), from_addr=from_addr,
                          subject=subject, text=text, html=html, headers=headers)
        self.inbox[mid] = m
        return m


__all__ = [
    "SAMPLE_POLICY", "sample_projects", "sample_control", "sample_approvers", "sample_seasonal", "FAKE_SECRET_KEYS",
    "sample_core_settings",
    "FakeRoot", "build_fake_root", "activate_root", "fake_root", "no_network",
    "CampaignSpec", "default_campaign_specs", "Scenario", "make_scenario", "settings_row", "change_row",
    "write_coverage", "write_quality_rows", "write_productperf", "gads_file",
    "FakeGoogleAdsClient", "FakeMailbox", "FAKE_CREDS",
    "FAKE_CODE", "FAKE_OTHER_CODE", "FAKE_ACCOUNT", "FAKE_APP", "FAKE_APP_IOS", "FAKE_OTHER_APP", "FAKE_CURRENCY",
    "FAKE_TZ", "FAKE_DOMAIN", "FAKE_BOT", "FAKE_HUMAN", "FAKE_MAILBOX", "FAKE_AS_OF", "CELL_M1", "CELL_M2",
    "INSTALL_GOAL", "INSTALL_ACTION", "INAPP_ACTION",
]
