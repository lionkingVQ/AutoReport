"""config — gộp sâu chính sách, đọc control file, mã băm kích hoạt (khoá + kiểm toán), quyền chạy theo sổ khoá.
Chủ: config-ledger.

Hợp đồng: contract.md §4.1 (+ §3 schema config/uac_autopilot.json, control file, approvers.json).
- `config/uac_autopilot.json`: `global` đọc riêng; `_default` + khối `<MÃ>` gộp SÂU, khối sản phẩm chỉ
  được SIẾT (TIGHTEN_RULES); khoá lạ / nới → ConfigError. KHÔNG dùng product.product_config (gộp nông).
- Control file: product_info_dir("ua-campaign-specs", code=code) / "google_uac_control.json".
- Thiếu khai báo → ConfigError tiếng Việt, KHÔNG lùi về sản phẩm khác.

Luật chiều siết (TIGHTEN_RULES) nằm TRONG MÃ, không trong file cấu hình. "Siết" = máy tự làm ít hơn / nhỏ hơn /
thận trọng hơn với lệnh tăng chi.

Kích hoạt (D5 · R6 — 14/11/2026): 4 mã vẫn tính + ghi sổ (_HASH_KEYS) nhưng chỉ LOCK_KEYS = (control_sha,
approvers_sha) là KHOÁ: ACTIVE ⇔ dòng CONTROL_ACTIVATE cuối của sổ khớp mã khoá tính lúc chạy. engine_sha / policy_sha
là mã KIỂM TOÁN (AUDIT_KEYS) — code/policy mới áp ngay lượt kế, engine ghi ENGINE_UPDATE / POLICY_UPDATE
(activation_drift). Khối `activation` trong control KHÔNG còn bắt buộc (khai thì chỉ kiểm định dạng, không xét).
approvers_sha = autopilot_core.activation.approvers_lock(bậc hiệu lực + super_approvers + quyền theo người của danh bạ
máy) — KHÔNG gồm email, KHÔNG gồm always_cc, KHÔNG gồm danh tính máy.

Quyền chạy (D3): không còn runner cố định. `holds_claim(code)` / `is_runner(policy)` = máy này đang GIỮ khoá
(GG, sản phẩm) còn hạn trong sổ khoá chung (autopilot_core.claims). Máy không giữ khoá = chế độ báo cáo.

Ô INVALID (cpi_definition khác `google_install_conversions`, thiếu plan tháng) KHÔNG làm hỏng cả control
file — chỉ ô đó về chế độ báo cáo: xem `cell_invalid_reasons`. `validate_control` chỉ bắt lỗi cấu trúc.
"""
from __future__ import annotations

import copy
import hashlib
import json
import math
import os
import re
import secrets as _secrets
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from autopilot_core import activation as _ACT  # noqa: E402 — khoá ↔ kiểm toán kích hoạt (D5), không mạng
from autopilot_core import people as _PEOPLE  # noqa: E402 — người duyệt + Cc toàn cục dùng chung (không mạng)
from autopilot_core import structops as _CORE_STRUCT  # noqa: E402 — lõi đổi khung (SPEC v3 §A.7)
from autopilot_core import testing as _CORE_TESTING  # noqa: E402 — lõi test key content (SPEC v3 §D.1)
from autopilot_core import value as _CORE_VALUE  # noqa: E402 — lõi LTV/CAC dùng chung (không import engine)
from uac_autopilot import types as T  # noqa: E402

PKG_DIR = Path(__file__).resolve().parent
CODE_ROOT = _SCRIPTS.parent                         # gốc repo THEO VỊ TRÍ MÃ (không theo CLAUDE_PROJECT_DIR)
INSTALL_CPI_DEFINITION = "google_install_conversions"
HOLD_LABEL = "claude-hold"
RELEASE_LABEL = "claude-release"
SEASONAL_FILE = "seasonal_calendar.json"
# Mốc lịch kéo dài hơn mức này là ghi chú khung (vd "cửa đăng ký … chênh nhau sáu tuần", 2026-10 → 2027-12),
# không phải sự kiện có ngày — đóng băng theo nó là chặn tăng cả năm. Hằng số kỹ thuật của engine, không theo sản phẩm.
SEASON_MAX_EVENT_DAYS = 31
_SEASON_PUBLISHED = "đã công bố"
_CURRENCY_RE = re.compile(r"^[A-Z]{3}$")
_HHMM_RE = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")
_WEEKDAYS = ("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN")
# Nhịp kiểm chất lượng user (LuongTD chốt 07/11/2026: 1 lần/tuần, không trích GA4 hằng ngày). Chỉ nhận "weekly".
QUALITY_CADENCES = ("weekly",)
# Tuần cohort T2–CN chín R3 khi có bảng event CN + 3; bảng GA4 về trong ngày hôm sau → sớm nhất CN + 4 (thứ Năm).
QUALITY_WEEK_READY_DAYS = 4
QUALITY_WEEK_STALENESS_MAX = 11      # tuần cũ nhất cổng còn nhận: chậm tối đa một tuần so với tuần sẵn sàng
QUALITY_GA4_READY_HHMM = T.QUALITY_GA4_READY_HHMM   # ngày sẵn sàng (CN + 4): bảng CN + 3 chỉ chắc về từ giờ này
DAILY_FIRST_RUN_HHMM = "10:00"      # = lượt MAIN của run.SCHEDULE — lượt QUALITY sau giờ này thì cổng chưa được đòi
                                     # tuần đó NGAY trong ngày chạy (lượt 10:00/12:00 hôm ấy chưa có số)
_QUALITY_POLICIES = ("T1", "T2", "T3", "BLOCK")
_TIER_KEYS = ("T1", "T2", "T3")
_RECIPIENT_KEYS = ("to", "cc", "t3_cc")
_LANG_RE = re.compile(r"^[a-z]{2,3}(-[a-z0-9]{2,8})?$")     # mã ngôn ngữ chữ (text_languages): vi · en · zh-hant
_HASH_KEYS = ("control_sha", "policy_sha", "engine_sha", "approvers_sha")   # ghi sổ / kiểm toán (đủ 4 mã)
LOCK_KEYS = _ACT.UAC_LOCK_KEYS      # ("control_sha", "approvers_sha") — KHOÁ kích hoạt (D5)
AUDIT_KEYS = _ACT.UAC_AUDIT_KEYS    # ("policy_sha", "engine_sha") — kiểm toán, đổi thì áp ngay
_MIN_KEY_BYTES = 16
# Khoá danh tính runner cũ (trước 14/11/2026) — file cũ còn khai thì BỎ khi nạp (không băm, không bắt buộc, không lỗi).
LEGACY_RUNNER_KEYS = ("runner_host", "runner_user")

REQUIRED_GLOBAL_KEYS = (
    "kill_switch", "schedule_tz", "api_ops_daily_budget", "api_ops_reserved_safety",
    "dead_man_days", "no_auto_increase_weekdays", "no_auto_increase_last_days_of_month", "increase_window",
    "holidays", "freeze_windows", "season_window_days", "freeze_calendar_kinds", "automation_client_types",
    "human_client_types", "reconcile_executed_grace_hours", "quality",
)
REQUIRED_SECTIONS = (
    "windows", "integrity", "metrics", "regime", "diagnose", "brake", "quality_rules", "repair", "scale",
    "bid_scale", "volume", "pressure", "realloc", "value", "envelope_expand", "ratchet", "anti_oscillation",
    "auto_caps", "tiers", "cooldown_days", "caps", "sanity", "rounding", "eligibility", "quality", "watch",
    "approval", "feasibility", "value_guard", "text_swap",
    # SPEC v3 (LuongTD 11/11/2026): ngân sách v3 (§B.3.9), đổi khung (§C.4.3), test key content (§D.10)
    "scale_v3", "scale_v3_down", "structure", "testing",
)
# Chiều siết của khối `testing` lấy từ lõi (autopilot_core.testing.TIGHTEN — MỘT nguồn cho cả hai engine).
_TESTING_RULE_KIND = {"up": "ge", "down": "le", "true_only": "true_only", "true_to_false": "false_only"}

# Đường dẫn chấm → chiều siết hợp lệ của khối sản phẩm so với `_default`:
# "le" (giá trị sản phẩm ≤ mặc định) · "ge" · "subset" (danh sách con) · "superset" (danh sách chứa mặc định)
# · "inside" (khoảng [lo, hi] nằm trong khoảng mặc định) · "eq" · "true_only" · "false_only".
# "*" khớp một đoạn bất kỳ (vd mã tiền tệ). Khoá nào không có ở đây mà khối sản phẩm khai → ConfigError.
TIGHTEN_RULES: dict[str, str] = {
    # windows — độ trễ chín dài hơn = thận trọng hơn; độ dài cửa sổ CPI là định nghĩa đo → giữ nguyên
    "windows.settle_lag_days": "ge", "windows.settle_lag_days_ios": "ge", "windows.cpi_short_days": "eq",
    "windows.cpi_long_days": "eq", "windows.cpi_ref_days": "eq", "windows.facts_days": "ge",
    # integrity — cổng khó qua hơn
    "integrity.min_daily_coverage": "ge", "integrity.install_action_min_share": "ge",
    "integrity.ga4_ratio_bands.*": "inside", "integrity.ga4_table_min_ratio_7d": "ge",
    # GA4_RATIO (LuongTD 12/11/2026): sản phẩm chỉ được correlational → absolute (chặt hơn); ngưỡng sụt cao hơn = dễ trượt
    "integrity.ga4_ratio_mode": "mode_ge", "integrity.ga4_ratio_collapse_x": "ge",
    "integrity.conv_action_change_freeze_days": "ge", "integrity.zero_conv_brake_x_spend7": "le",
    "integrity.zero_conv_brake_x_tcpa": "le", "integrity.cell_user_ads_gap_max": "le",
    # metrics — định nghĩa đo giữ nguyên; prior ε cao hơn = mCPI ước lượng cao hơn = khó tăng hơn
    "metrics.ci_z80": "eq", "metrics.binding_b_min": "eq", "metrics.slack_b_max": "eq",
    "metrics.u7_budget_limited": "eq", "metrics.eps_prior": "ge", "metrics.mcpi_min_z": "ge",
    "metrics.phi_floor": "ge",
    # regime — vào SCALE khó hơn, dải trễ rộng hơn, dồn đầu tháng ít hơn
    "regime.scale_below_b": "le", "regime.cpi_down_from_b": "eq", "regime.hysteresis": "ge",
    "regime.envelope_front_load_x": "le",
    # diagnose — ngưỡng cờ là định nghĩa chẩn đoán → giữ nguyên
    "diagnose.*": "eq",
    # brake — phanh sớm hơn, mở phanh khó hơn
    "brake.x_budget": "le", "brake.x_spend7": "le", "brake.floor_x_tcpa": "le", "brake.restore_ok_days": "ge",
    "brake.restore_cpi_x_pre": "le", "brake.restore_cvr_drop_max": "le",
    # quality_rules — hoàn/cắt sớm hơn, cắt sâu hơn
    "quality_rules.red_rollback_days": "ge", "quality_rules.red_persist_weeks_for_cut": "le",
    "quality_rules.red_cut_pct": "le",
    # repair — bước sửa là thiết kế luật → giữ nguyên; dừng camp sớm hơn
    "repair.min_conv7": "eq", "repair.u7_target_bound": "eq", "repair.tcpa_step_pct": "eq",
    "repair.budget_step_pct": "eq", "repair.pause_cpi14_x_kpi": "le", "repair.pause_days": "ge",
    "repair.pause_min_spend14_x_kpi": "le",
    # scale — điều kiện scale khó hơn, bước nhỏ hơn, giãn cách dài hơn
    "scale.cpi7_max_x_kpi": "le", "scale.cpi14_max_x_kpi": "le", "scale.cpi7_hi80_max_x_kpi": "le",
    "scale.mcpi_max_x_kpi": "le", "scale.budget_step_pct": "le", "scale.step_spacing_days": "ge",
    "scale.cum_max_pct": "le", "scale.cum_window_days": "ge", "scale.saturation_cpi_rise_pct": "le",
    "scale.saturation_pause_days": "ge",
    "bid_scale.cpi7_max_x_kpi": "le", "bid_scale.tcpa_step_pct": "le", "bid_scale.tcpa_new_max_x_kpi": "le",
    "bid_scale.budget_over_spend_trim_x": "le",
    "volume.tcpa_step_pct": "le", "volume.budget_step_pct_min": "le", "volume.budget_step_pct_max": "le",
    # pressure — ít AUTO hơn, sàn cao hơn, phán quyết khắt khe hơn
    "pressure.tiers": "eq", "pressure.slack_target_x_cpi14": "eq", "pressure.slack_auto_max_pct": "le",
    "pressure.slack_t1_max_pct": "le", "pressure.pace_min": "ge", "pressure.pace_min_if_cheap": "ge",
    "pressure.cheap_cpi_x_kpi": "le", "pressure.display_yt_share_max_pp": "le",
    "pressure.search_cvr_drop_max": "le", "pressure.floor_x_kpi": "ge", "pressure.floor_x_pre_autopilot_cpi": "ge",
    "pressure.verdict.keep_eps_max": "le", "pressure.verdict.marginal_eps_max": "le",
    "pressure.verdict.cpr3_worse_max": "le", "pressure.verdict.ladder_min_net_volume": "ge",
    "pressure.verdict.floor_memory_days": "ge", "pressure.verdict.stop_after_bad_verdicts": "le",
    "pressure.verdict.stop_days": "ge",
    "realloc.share_pct": "le", "realloc.cpi_ratio_max": "le",
    "value.auto_tcpa_cap_x_kpi": "le",
    "envelope_expand.cpi14_hi80_max_x_kpi": "le", "envelope_expand.green_periods": "ge",
    "envelope_expand.t2_max_pct": "le",
    "ratchet.cpi_month_max_x_kpi": "le", "ratchet.spend_min_share": "ge", "ratchet.kpi_next_x_cpi": "eq",
    "ratchet.max_cut_per_quarter_pct": "le",
    # anti_oscillation — cửa sổ dài hơn, ít lần đổi hơn
    "anti_oscillation.reverse_window_days": "ge", "anti_oscillation.max_tcpa_changes_14d": "le",
    "anti_oscillation.r5_r6_spacing_days": "ge", "anti_oscillation.avoid_reverted_band_pct": "ge",
    "anti_oscillation.avoid_reverted_days": "ge",
    # auto_caps / tiers — trần AUTO và trần từng tier nhỏ hơn, cửa sổ VETO dài hơn
    "auto_caps.budget_down_pct": "le", "auto_caps.budget_up_pct": "le", "auto_caps.tcpa_up_pct": "le",
    "auto_caps.cum28_tcpa_auto_pct": "le", "auto_caps.cum28_tcpa_total_pct": "le",
    "auto_caps.cum28_budget_auto_x": "le", "auto_caps.cum28_budget_total_x": "le", "auto_caps.veto_minutes": "ge",
    "tiers.t1_tcpa_max_x_kpi": "le", "tiers.t2_tcpa_max_x_kpi": "le", "tiers.t3_tcpa_max_x_kpi": "le",
    "tiers.t2_overspend_max_pct": "le", "tiers.t3_overspend_max_pct": "le",
    "cooldown_days.*": "ge",
    "caps.per_campaign_day": "le", "caps.per_product_day": "le", "caps.per_account_day": "le",
    "caps.stagger_share_3d": "le", "caps.rule_disable_human_reverts_30d": "le",
    "sanity.tcpa_x_cpi28": "inside", "sanity.budget_x_spend_avg": "inside",
    "rounding.*.*": "eq",
    "eligibility.auto_platforms": "subset", "eligibility.bidding": "subset", "eligibility.goal_types": "subset",
    "eligibility.allowed_statuses": "subset", "eligibility.blocked_primary_status": "superset",
    # quality — nhạy hơn (z/rel gần 0 hơn), mẫu lớn hơn
    "quality.min_n_state": "ge", "quality.pool_min_n": "ge", "quality.pool_max_days": "eq",
    "quality.baseline_weeks": "eq", "quality.attach_rate_min": "ge",
    "quality.r1.*.z": "ge", "quality.r1.*.rel": "ge", "quality.r1.*.abs_pp": "le",
    "quality.r3.*.z": "ge", "quality.r3.*.rel": "ge", "quality.r3.*.abs_pp": "le",
    # tuần cohort bắt buộc có mặt từ CN + week_staleness_days: nhỏ hơn = đòi số tươi hơn = chặt hơn; sản phẩm KHÔNG
    # được làm chậm nhịp (nhịp chạy + giờ chạy là `global.quality`, không theo sản phẩm)
    "quality.week_staleness_days": "le",
    "quality.aux_drop_amber": "ge", "quality.organic_z": "eq", "quality.organic_share_of_drop": "eq",
    "quality.release_share": "eq", "quality.target_false_alarm": "eq", "quality.cusum.k": "eq",
    "quality.cusum.h": "le",
    # watch — hoàn sớm hơn
    "watch.budget_up_eval_days": "eq", "watch.mcpi_full_revert_x_kpi": "le", "watch.mcpi_half_revert_x_kpi": "le",
    "watch.pace_overspend_x": "le", "watch.red_after_change_days": "ge",
    # approval — mã ngắn hạn hơn, ít lệnh/thư hơn, xác thực thư chỉ được bật
    "approval.ttl_hours": "le", "approval.poll_minutes": "eq", "approval.reject_suppress_days": "ge",
    "approval.max_commands_per_mail": "le", "approval.require_dkim": "true_only", "approval.require_spf": "true_only",
    # thư DUYET trùng nội dung chỉ gửi lại sau N ngày (nhắc) — định nghĩa nhịp thư, giữ nguyên
    "approval.renotify_days": "eq",
    # domain công ty của danh bạ hợp nhất trên máy không có approvers.json (MUST-1) — định nghĩa chung, giữ nguyên
    "approval.company_domains": "eq",
    # approval.nl (hiểu thư trả lời ngôn ngữ tự nhiên, SPEC v2 §D, rep_36) — sản phẩm chỉ được TẮT / bớt lượt gọi /
    # rút hạn xác nhận / bắt buộc đồng thuận; model + giờ chờ là định nghĩa của bộ phân loại → giữ nguyên
    "approval.nl.enabled": "false_only", "approval.nl.model": "eq", "approval.nl.timeout_s": "eq",
    "approval.nl.max_chars": "le", "approval.nl.max_llm_calls_per_poll": "le", "approval.nl.max_items_per_mail": "le",
    "approval.nl.confirm_ttl_hours": "le", "approval.nl.require_consensus_for_increase": "true_only",
    "approval.nl.allow_amend": "false_only",
    # DESIGN v5 (N-a…N-e): độ tin LLM tối thiểu cho ý tăng chi chỉ được NÂNG; trần giây gọi LLM mỗi lượt chỉ được HẠ;
    # luật cụm từ tất định chỉ được TẮT (tắt = mọi câu qua LLM + đồng thuận / hỏi lại)
    "approval.nl.min_confidence": "ge", "approval.nl.max_seconds_per_poll": "le", "approval.nl.rules": "false_only",
    # tự kích hoạt bởi máy giữ khoá (owner decision 16/11/2026): khối sản phẩm chỉ được TẮT (về đường thư KICHHOAT), không bật
    "activation.auto_by_holder": "false_only",
    # feasibility (KPI không khả thi, rep_39 §6) — kết luận "không khả thi" khó hơn = ít báo nhầm; sàn volume cao hơn
    # = giữ volume nhiều hơn; trần chống đốt tiền thấp hơn = dừng sớm hơn; nâng KPI ít hơn; định nghĩa đo giữ nguyên
    "feasibility.min_days": "ge", "feasibility.at_risk_min_days": "eq", "feasibility.min_tighten_steps": "ge",
    "feasibility.gap_tol": "ge", "feasibility.window_days": "eq", "feasibility.lookback_days": "eq",
    "feasibility.ladder_min_net_volume": "eq", "feasibility.net_volume_window_days": "eq", "feasibility.z80": "eq",
    "feasibility.phi": "ge", "feasibility.curve_min_points": "ge", "feasibility.curve_min_spread": "ge",
    "feasibility.curve_settle_days": "ge", "feasibility.curve_min_segment_days": "ge",
    "feasibility.prior_epsilon": "eq", "feasibility.volume_floor_x_baseline": "ge",
    "feasibility.hard_max_cpi_x_kpi": "le", "feasibility.kpi_up_max_pct": "le",
    "feasibility.kpi_override_max_x": "le", "feasibility.review_after_infeasible_days": "ge",
    "feasibility.underdelivery_pace_max": "eq", "feasibility.underdelivery_min_days": "ge",
    "feasibility.baseline_days": "eq", "feasibility.baseline_lookback_days": "eq",
    "feasibility.blocked_lookback_days": "eq", "feasibility.collapse_x_baseline": "ge",
    "feasibility.collapse_zero_spend_days": "le", "feasibility.review_t2_max_kpi_up_pct": "le",
    # value_guard (LTV/CAC cấp thị trường, SPEC v2 §C, rep_37) — chiều siết lấy từ lõi (autopilot_core.value
    # .TIGHTEN_DIRECTION, một nguồn cho cả hai engine): k_min lớn hơn / k_max nhỏ hơn / bước nhỏ hơn / vùng chết rộng
    # hơn = máy ít đổi trần chi hơn; cửa sổ + độ co giãn + nhịp tuần là định nghĩa đo → giữ nguyên
    **{f"value_guard.{k}": v for k, v in _CORE_VALUE.TIGHTEN_DIRECTION.items()},
    "value_guard.cadence_days": "eq",
    # text_swap (máy tự thay chữ, SPEC v2 §E, rep_35 §6) — sản phẩm chỉ được TẮT / nâng lớp duyệt / thay ít hơn,
    # thưa hơn / chấm lâu hơn / hoàn dễ hơn; định nghĩa đo (cửa sổ share, mốc theo dõi, số ứng viên, model) giữ nguyên
    "text_swap.enabled": "false_only", "text_swap.class": "tier_ge", "text_swap.plan_weekdays": "subset",
    "text_swap.low_label_days": "ge", "text_swap.impr_share_x_equal": "le", "text_swap.share_days": "eq",
    "text_swap.min_conv_28d": "ge", "text_swap.human_quiet_days": "ge", "text_swap.max_swaps_per_ad_days": "ge",
    "text_swap.max_swaps_per_campaign_28d_share": "le", "text_swap.max_slots_per_run": "le",
    "text_swap.candidates_per_slot": "eq", "text_swap.watch_hours": "eq", "text_swap.eval_days": "ge",
    "text_swap.eval_min_impr_share_x_pred": "ge", "text_swap.eval_cpi_worse_max_pct": "le",
    "text_swap.data_max_age_days": "le", "text_swap.caps_max_share": "le", "text_swap.llm.*": "eq",
    # scale_v3 (ngân sách v3, SPEC v3 §B.3.9 — thay R4 cũ). TĂNG = siết: điều kiện "hết ngân sách" khó đạt hơn, chờ lâu
    # hơn giữa các bước, mốc thang xét xa hơn, đòi phản ứng chi mạnh hơn, xét tiền lệ dài hơn; GIẢM = siết: bước / trần
    # thang nhỏ hơn, ngưỡng CPI khắt khe hơn, đòi ít lần đo hơn mới chặn AUTO, hoàn thang sớm hơn. Định nghĩa cửa sổ đo
    # (eval_window_days, response_window_days) giữ nguyên. trim_*: chiều CẮT ngân sách không tiêu SỚM hơn (≤).
    "scale_v3.hit_ratio": "ge", "scale_v3.hit_days_min": "ge", "scale_v3.hit_days_strong": "ge",
    "scale_v3.min_data_days": "ge", "scale_v3.hit_days_min_post_change": "ge",
    "scale_v3.use_budget_constrained": "false_only", "scale_v3.constrained_min_hit_days": "ge",
    "scale_v3.u7_min": "ge", "scale_v3.cpi7_lt_target": "true_only", "scale_v3.cpi7_max_x_kpi": "le",
    "scale_v3.cpi14_max_x_kpi": "le", "scale_v3.strong_cpi7_hi80_max_x_kpi": "le",
    "scale_v3.strong_cpi14_max_x_kpi": "le", "scale_v3.step_pct": "le", "scale_v3.strong_step_pct": "le",
    "scale_v3.min_step_pct": "ge", "scale_v3.quality_missing_max_step_pct": "le",
    "scale_v3.spacing_days_after_10": "ge", "scale_v3.spacing_days_after_20": "ge", "scale_v3.ladder_gap_days": "ge",
    "scale_v3.ladder_max_pct": "le", "scale_v3.ladder_hold_days": "ge", "scale_v3.eval_window_days": "eq",
    "scale_v3.anchor_floor_days": "ge", "scale_v3.min_spend_response": "ge", "scale_v3.response_window_days": "eq",
    "scale_v3.response_block_days": "ge", "scale_v3.marginal_cpi_max_x_kpi": "le",
    "scale_v3.precedent_min_events": "le", "scale_v3.precedent_window_days": "ge",
    "scale_v3.revert_rise_floor_pct": "le", "scale_v3.revert_rise_cap_pct": "le", "scale_v3.propose_step_pct": "le",
    "scale_v3.propose_cpi7_hi80_max_x_kpi": "le", "scale_v3.trim_after_days": "le",
    "scale_v3.trim_budget_x_spend": "le", "scale_v3.trim_to_x_spend": "le",
    "scale_v3.saturation_seed_from_history": "true_only", "scale_v3.saturation_seed_window_days": "ge",
    # hệ số danh mục chỉ để IN CPI biên ước (camp chưa đủ tiền lệ) — không phải cổng (SPEC v3 §Z U2) → không đổi ở control
    "scale_v3.precedent_portfolio_x": "eq",
    # scale_v3_down (R4_BUDGET_DOWN) — cắt SỚM hơn (ngưỡng ≤); độ lớn bước là thiết kế luật → giữ nguyên (như repair)
    "scale_v3_down.cpi7_over_x_target": "le", "scale_v3_down.cpi14_over_x_kpi": "le",
    "scale_v3_down.step_pct": "eq", "scale_v3_down.strong_step_pct": "eq",
    # structure (đổi khung, SPEC v3 §C.4.3) — sản phẩm chỉ được TẮT / tạo ít hơn / chờ lâu hơn / khoá tạo lại lâu hơn /
    # dừng thực thể thua sớm hơn (ngưỡng ≤). Trần ngoài là hằng số writer (§A.9).
    "structure.enabled": "false_only", "structure.caps.campaigns.*": "le", "structure.caps.ad_groups.*": "le",
    "structure.caps.per_campaign_ad_groups": "le", "structure.caps.per_clone_ad_groups": "le",
    "structure.caps.status_writes_1d": "le", "structure.new_thing_eval_days": "ge", "structure.burn_in_days": "ge",
    "structure.new_thing_kill.zero_conv_spend_x_tcpa": "le", "structure.new_thing_kill.early_lo80_x_kpi": "le",
    "structure.new_thing_kill.early_min_matured_days": "ge", "structure.loser_lo80_x_kpi": "le",
    "structure.disapproved_retry_max_30d": "le", "structure.regen_max_generations": "le",
    "structure.regen_relock_days": "ge", "structure.overlap_pause_after_conversions": "ge",
    "structure.veto_minutes_create": "ge",
    # testing (test key content, SPEC v3 §D.10) — chiều lấy từ lõi
    **{f"testing.{k}": _TESTING_RULE_KIND[v] for k, v in _CORE_TESTING.TIGHTEN.items()
       if k in _CORE_TESTING.DEFAULTS},
}
# Mặc định khối `structure.create` của control (§C.2) — khối khai trong control chỉ được SIẾT so với số này (kiểm ở
# validate_control). Không khai → dùng nguyên số này (máy vẫn chỉ tạo khi ô opt-in `structure.allow_create`).
STRUCTURE_CREATE_DEFAULTS: dict[str, Any] = {
    "start_tcpa_x_kpi": 0.9, "status_on_create": "PAUSED", "min_budget_x_tcpa": 50,
    "ad_group": {"media_source": "reuse_same_key_content_same_market", "allow_text_only": False,
                 "text_target": {"HEADLINE": 5, "DESCRIPTION": 5}, "text_min": {"HEADLINE": 3, "DESCRIPTION": 2}},
}
MEDIA_SOURCES = ("reuse_same_key_content_same_market", "reuse_same_key_content_any_market")
START_TCPA_X_KPI_MAX = 0.90
MIN_BUDGET_X_TCPA_FLOOR = 50            # Google: ngân sách App campaign tối ưu cài đặt ≥ 50 × giá thầu (§C.4.1 mục 3)
TEXT_MIN_FLOOR = {"HEADLINE": 3, "DESCRIPTION": 2}
TEXT_TARGET_MAX = {"HEADLINE": 5, "DESCRIPTION": 5}
STRUCT_MAX_NEW_CAMPAIGNS_MONTH = 8      # = trần 30 ngày của writer (MAX_NEW_CAMPAIGNS["30d"]); policy siết thấp hơn
# Đòn của camp máy tạo (§A.5.3-b): purpose ≠ test / purpose = test. daily_budget của camp test chỉ chiều GIẢM và
# status = ENABLED chỉ lần đầu (I21 — writer chặn `TEST_FROZEN`).
REGISTERED_LEVERS = ("daily_budget", "status", "ad_group_status", "ad_status", "ad_group_create")
REGISTERED_TEST_LEVERS = ("status", "daily_budget", "end_date", "ad_group_status", "ad_status")
UAC_NETWORK = "GG"
_RULE_KINDS = frozenset({"le", "ge", "subset", "superset", "inside", "eq", "true_only", "false_only", "tier_ge",
                         "mode_ge"})
_TIER_ORDER = ("AUTO", "T1", "T2", "T3")
# "mode_ge": khoá chế độ có thứ tự lỏng → chặt; khối sản phẩm chỉ được giữ hoặc đi về phía chặt
_MODE_ORDER: dict[str, tuple[str, ...]] = {"integrity.ga4_ratio_mode": T.GA4_RATIO_MODES}


# =============================================================================== tiện ích chung
def _err(msg: str) -> T.ConfigError:
    return T.ConfigError(msg)


def _registry():
    import registry  # noqa: WPS433 — nạp trễ: gốc giả của selftest đặt biến môi trường trước
    return registry


def _product():
    import product  # noqa: WPS433
    return product


def _check_code(code: str) -> str:
    """Mã sản phẩm phải đúng dạng VÀ đã khai trong config/projects.json — không lùi về sản phẩm khác."""
    reg = _registry()
    norm = reg.product_code_shape(code) if code else None
    if not norm:
        raise _err(f"Mã sản phẩm '{code}' sai dạng (2–8 chữ HOA/số). Truyền --product <MÃ> tường minh.")
    try:
        reg.project(norm)
    except Exception as e:  # noqa: BLE001
        raise _err(f"Mã sản phẩm '{norm}' chưa khai trong config/projects.json: {e}") from e
    return norm


def _read_json(path: Path, what: str) -> Any:
    if not path.exists():
        raise _err(f"Thiếu {what}: {path}")
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as e:  # noqa: BLE001
        raise _err(f"Không đọc được {what} ({path}): {e}") from e


def _is_num(x: Any) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def _acct(x: Any) -> str:
    return str(x or "").replace("-", "").strip()


def deep_merge(base: Mapping[str, Any], over: Mapping[str, Any]) -> dict[str, Any]:
    """Gộp SÂU: dict gộp đệ quy, mọi kiểu khác (số, chuỗi, danh sách) bị thay nguyên."""
    out = copy.deepcopy(dict(base))
    for k, v in over.items():
        if isinstance(v, Mapping) and isinstance(out.get(k), Mapping):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def _strip_private(obj: Any) -> Any:
    """Bỏ mọi khoá bắt đầu bằng '_' (chú thích) ở mọi tầng."""
    if isinstance(obj, Mapping):
        return {k: _strip_private(v) for k, v in obj.items() if not str(k).startswith("_")}
    if isinstance(obj, list):
        return [_strip_private(x) for x in obj]
    return obj


# =============================================================================== chính sách
def rule_for(dotted: str) -> Optional[str]:
    """Luật siết cho đường dẫn chấm (khớp chính xác trước, rồi khớp mẫu có '*')."""
    if dotted in TIGHTEN_RULES:
        return TIGHTEN_RULES[dotted]
    parts = dotted.split(".")
    for pat, rule in TIGHTEN_RULES.items():
        pp = pat.split(".")
        if len(pp) == len(parts) and all(a == "*" or a == b for a, b in zip(pp, parts)):
            return rule
    return None


def _canon_set(xs: Iterable[Any]) -> set[str]:
    return {T.canonical_json(x) for x in xs}


def _check_rule(rule: str, dotted: str, default: Any, value: Any) -> Optional[str]:
    """None = siết hợp lệ; chuỗi = lý do từ chối."""
    if rule in ("le", "ge"):
        if not (_is_num(default) and _is_num(value)):
            return f"`{dotted}` phải là số như mặc định"
        if rule == "le" and value > default:
            return f"`{dotted}` = {value} nới so với mặc định {default} (chỉ được ≤)"
        if rule == "ge" and value < default:
            return f"`{dotted}` = {value} nới so với mặc định {default} (chỉ được ≥)"
        return None
    if rule == "eq":
        if T.canonical_json(value) != T.canonical_json(default):
            return f"`{dotted}` là định nghĩa đo/luật — khối sản phẩm không được đổi (mặc định {T.canonical_json(default)})"
        return None
    if rule in ("subset", "superset"):
        if not (isinstance(value, list) and isinstance(default, list)):
            return f"`{dotted}` phải là danh sách như mặc định"
        v, d = _canon_set(value), _canon_set(default)
        if rule == "subset" and not v <= d:
            return f"`{dotted}` thêm giá trị ngoài mặc định ({sorted(v - d)}) — chỉ được bớt"
        if rule == "superset" and not v >= d:
            return f"`{dotted}` bỏ giá trị của mặc định ({sorted(d - v)}) — chỉ được thêm"
        return None
    if rule == "inside":
        ok = (isinstance(value, list) and isinstance(default, list) and len(value) == 2 and len(default) == 2
              and all(_is_num(x) for x in value + default))
        if not ok:
            return f"`{dotted}` phải là khoảng [thấp, cao] như mặc định"
        if not (value[0] <= value[1] and value[0] >= default[0] and value[1] <= default[1]):
            return f"`{dotted}` = {value} không nằm trong khoảng mặc định {default}"
        return None
    if rule == "true_only":
        return None if value is True else f"`{dotted}` chỉ được đặt true"
    if rule == "false_only":
        return None if value is False else f"`{dotted}` chỉ được đặt false"
    if rule == "tier_ge":
        if value not in _TIER_ORDER or default not in _TIER_ORDER:
            return f"`{dotted}` phải là một trong {list(_TIER_ORDER)}"
        if _TIER_ORDER.index(value) < _TIER_ORDER.index(default):
            return f"`{dotted}` = {value} hạ lớp duyệt so với mặc định {default} (chỉ được nâng)"
        return None
    if rule == "mode_ge":
        order = _MODE_ORDER.get(dotted, ())
        if value not in order or default not in order:
            return f"`{dotted}` phải là một trong {list(order)}"
        if order.index(value) < order.index(default):
            return f"`{dotted}` = {value} nới so với mặc định {default} (chỉ được siết theo {' → '.join(order)})"
        return None
    return f"`{dotted}` có luật siết lạ '{rule}'"


def _tighten_errors(code: str, default: Any, block: Any, prefix: str = "") -> list[str]:
    errs: list[str] = []
    if not isinstance(block, Mapping):
        return [f"khối `{code}` phải là object"]
    for k, v in block.items():
        if str(k).startswith("_"):
            continue
        dotted = f"{prefix}{k}"
        if not isinstance(default, Mapping) or k not in default:
            errs.append(f"[{code}] khoá `{dotted}` không có trong `_default` — khối sản phẩm không được thêm khoá")
            continue
        d = default[k]
        rule = rule_for(dotted)
        if rule is not None:
            why = _check_rule(rule, dotted, d, v)
            if why:
                errs.append(f"[{code}] {why}")
        elif isinstance(v, Mapping) and isinstance(d, Mapping):
            errs.extend(_tighten_errors(code, d, v, dotted + "."))
        else:
            errs.append(f"[{code}] `{dotted}` chưa khai chiều siết trong config.TIGHTEN_RULES — không được ghi đè")
    return errs


def _rounding_errors(rounding: Any, where: str) -> list[str]:
    errs: list[str] = []
    if not isinstance(rounding, Mapping) or not rounding:
        return [f"{where}: `rounding` phải là object theo mã tiền tệ"]
    for cur, spec in rounding.items():
        if str(cur).startswith("_"):
            continue
        if not _CURRENCY_RE.match(str(cur)):
            errs.append(f"{where}: mã tiền tệ `{cur}` sai dạng ISO 4217")
            continue
        if not isinstance(spec, Mapping):
            errs.append(f"{where}: rounding.{cur} phải là object")
            continue
        for fld in (T.Field.TARGET_CPA.value, T.Field.DAILY_BUDGET.value):
            steps = spec.get(fld)
            if not isinstance(steps, list) or not steps:
                errs.append(f"{where}: thiếu rounding.{cur}.{fld}")
                continue
            prev = None
            for i, st in enumerate(steps):
                if not (isinstance(st, list) and len(st) == 2 and (st[0] is None or _is_num(st[0]))
                        and _is_num(st[1]) and st[1] > 0):
                    errs.append(f"{where}: rounding.{cur}.{fld}[{i}] phải là [ngưỡng_trên|null, bước>0]")
                    break
                if st[0] is None and i != len(steps) - 1:
                    errs.append(f"{where}: rounding.{cur}.{fld}: ngưỡng null chỉ được ở bậc cuối")
                    break
                if st[0] is not None and prev is not None and st[0] <= prev:
                    errs.append(f"{where}: rounding.{cur}.{fld}: ngưỡng phải tăng dần")
                    break
                prev = st[0] if st[0] is not None else prev
            else:
                if steps[-1][0] is not None:
                    errs.append(f"{where}: rounding.{cur}.{fld}: bậc cuối phải có ngưỡng null (mọi giá trị)")
    return errs


def _global_errors(g: Any) -> list[str]:
    if not isinstance(g, Mapping):
        return ["`global` phải là object"]
    errs = [f"global thiếu khoá `{k}`" for k in REQUIRED_GLOBAL_KEYS if k not in g]
    if errs:
        return errs
    if not isinstance(g["kill_switch"], bool):
        errs.append("global.kill_switch phải là true/false")
    if not isinstance(g["schedule_tz"], str) or not g["schedule_tz"].strip():
        errs.append("global.schedule_tz phải là chuỗi khác rỗng")
    if isinstance(g.get("schedule_tz"), str):
        try:
            _zone(g["schedule_tz"])
        except T.ConfigError as e:
            errs.append(str(e))
    for k in ("api_ops_daily_budget", "api_ops_reserved_safety", "dead_man_days",
              "no_auto_increase_last_days_of_month", "season_window_days"):
        if not (isinstance(g[k], int) and not isinstance(g[k], bool) and g[k] >= 0):
            errs.append(f"global.{k} phải là số nguyên ≥ 0")
    if _is_num(g["api_ops_daily_budget"]) and _is_num(g["api_ops_reserved_safety"]) \
            and g["api_ops_reserved_safety"] > g["api_ops_daily_budget"]:
        errs.append("global.api_ops_reserved_safety lớn hơn api_ops_daily_budget")
    if not (_is_num(g["reconcile_executed_grace_hours"]) and g["reconcile_executed_grace_hours"] > 0):
        errs.append("global.reconcile_executed_grace_hours phải là số > 0")
    wd = g["no_auto_increase_weekdays"]
    if not (isinstance(wd, list) and all(x in _WEEKDAYS for x in wd)):
        errs.append(f"global.no_auto_increase_weekdays chỉ nhận {list(_WEEKDAYS)}")
    iw = g["increase_window"]
    if not (isinstance(iw, list) and len(iw) == 2 and all(isinstance(x, str) and _HHMM_RE.match(x) for x in iw)
            and iw[0] < iw[1]):
        errs.append("global.increase_window phải là [\"HH:MM\", \"HH:MM\"] tăng dần")
    if not isinstance(g["holidays"], list):
        errs.append("global.holidays phải là danh sách ngày YYYY-MM-DD")
    else:
        for x in g["holidays"]:
            try:
                date.fromisoformat(str(x))
            except ValueError:
                errs.append(f"global.holidays: `{x}` không phải ngày YYYY-MM-DD")
    errs.extend(_window_list_errors(g["freeze_windows"], "global.freeze_windows"))
    for k in ("freeze_calendar_kinds", "automation_client_types", "human_client_types"):
        if not (isinstance(g[k], list) and all(isinstance(x, str) and x for x in g[k])):
            errs.append(f"global.{k} phải là danh sách chuỗi")
    sk = g.get("freeze_calendar_shared_kinds", [])
    if not (isinstance(sk, list) and all(isinstance(x, str) and x for x in sk)):
        errs.append("global.freeze_calendar_shared_kinds phải là danh sách chuỗi")
    errs.extend(_quality_global_errors(g["quality"]))
    return errs


def quality_run_offset(dow: str) -> int:
    """Số ngày từ CN của tuần cohort tới ngày chạy lượt QUALITY (MON → 1 … SUN → 7)."""
    return _WEEKDAYS.index(dow) + 1


def _quality_global_errors(q: Any) -> list[str]:
    """global.quality = {cadence: "weekly", weekly_run: {dow, time}} — lượt kéo GA4 chất lượng mỗi tuần."""
    if not isinstance(q, Mapping):
        return ["global.quality phải là object {cadence, weekly_run}"]
    errs: list[str] = []
    if q.get("cadence") not in QUALITY_CADENCES:
        errs.append(f"global.quality.cadence chỉ nhận {list(QUALITY_CADENCES)} (LuongTD chốt 07/11/2026)")
    wr = q.get("weekly_run")
    if not isinstance(wr, Mapping):
        return errs + ["global.quality.weekly_run phải là object {dow, time}"]
    if wr.get("dow") not in _WEEKDAYS:
        errs.append(f"global.quality.weekly_run.dow chỉ nhận {list(_WEEKDAYS)}")
    elif quality_run_offset(wr["dow"]) < QUALITY_WEEK_READY_DAYS:
        errs.append(f"global.quality.weekly_run.dow = {wr['dow']} quá sớm: tuần cohort chỉ chín R3 từ CN + "
                    f"{QUALITY_WEEK_READY_DAYS} (thứ Năm)")
    if not (isinstance(wr.get("time"), str) and _HHMM_RE.match(wr["time"])):
        errs.append("global.quality.weekly_run.time phải là \"HH:MM\"")
    elif wr.get("dow") in _WEEKDAYS and quality_run_offset(wr["dow"]) == QUALITY_WEEK_READY_DAYS \
            and wr["time"] < QUALITY_GA4_READY_HHMM:
        # chạy sớm hơn thì bảng event CN + 3 chưa về: R3 của cohort CN trống/0 mà tuần vẫn bị coi là đã kéo
        errs.append(f"global.quality.weekly_run.time = {wr['time']} quá sớm cho {wr['dow']}: bảng GA4 CN + 3 chỉ chắc "
                    f"về từ {QUALITY_GA4_READY_HHMM}")
    return errs


def _quality_staleness_errors(g: Any, staleness: Any, where: str) -> list[str]:
    """quality.week_staleness_days: số nguyên trong [max(4, ngày chạy QUALITY (+1 nếu chạy sau 10:00)), 11] — tuần phải
    được kéo trước khi cổng đòi (kể cả lượt 10:00 của chính ngày chạy), và cổng không nhận tuần cũ hơn một tuần so với
    tuần đã sẵn sàng."""
    if not (isinstance(staleness, int) and not isinstance(staleness, bool)):
        return [f"{where}: quality.week_staleness_days phải là số nguyên"]
    lo = QUALITY_WEEK_READY_DAYS
    wr = ((g or {}).get("quality") or {}).get("weekly_run") if isinstance(g, Mapping) else None
    if isinstance(wr, Mapping) and wr.get("dow") in _WEEKDAYS:
        late = isinstance(wr.get("time"), str) and wr["time"] > DAILY_FIRST_RUN_HHMM
        lo = max(lo, quality_run_offset(wr["dow"]) + (1 if late else 0))
    if not lo <= staleness <= QUALITY_WEEK_STALENESS_MAX:
        return [f"{where}: quality.week_staleness_days = {staleness} ngoài [{lo}, {QUALITY_WEEK_STALENESS_MAX}] "
                "(không đòi tuần trước ngày lượt QUALITY kéo nó; không nhận tuần trễ hơn một tuần)"]
    return []


def _window_list_errors(items: Any, where: str) -> list[str]:
    if not isinstance(items, list):
        return [f"{where} phải là danh sách {{from, to, why, scope}}"]
    errs: list[str] = []
    for i, w in enumerate(items):
        if not isinstance(w, Mapping):
            errs.append(f"{where}[{i}] phải là object")
            continue
        try:
            a, b = date.fromisoformat(str(w.get("from"))), date.fromisoformat(str(w.get("to")))
            if a > b:
                errs.append(f"{where}[{i}]: from sau to")
        except ValueError:
            errs.append(f"{where}[{i}]: from/to phải là YYYY-MM-DD")
        if not str(w.get("why") or "").strip():
            errs.append(f"{where}[{i}]: thiếu lý do `why`")
    return errs


def validate_policy(raw: Mapping[str, Any]) -> list[str]:
    """Lỗi cấu trúc + lỗi nới (khối sản phẩm không siết). Rỗng = hợp lệ."""
    if not isinstance(raw, Mapping):
        return ["config/uac_autopilot.json phải là object"]
    errs: list[str] = []
    if raw.get("schema_version") != T.SCHEMA_VERSION:
        errs.append(f"schema_version phải là {T.SCHEMA_VERSION}")
    errs.extend(_global_errors(raw.get("global")))
    default = raw.get("_default")
    if not isinstance(default, Mapping):
        return errs + ["thiếu khối `_default`"]
    errs.extend(f"_default thiếu nhóm `{s}`" for s in REQUIRED_SECTIONS if not isinstance(default.get(s), Mapping))
    errs.extend(_rounding_errors(default.get("rounding"), "_default"))
    if isinstance(default.get("quality"), Mapping):
        errs.extend(_quality_staleness_errors(raw.get("global"), default["quality"].get("week_staleness_days"),
                                              "_default"))
    if isinstance(default.get("value_guard"), Mapping):
        errs.extend(f"_default.{e}" for e in _value_guard_policy_errors(default["value_guard"]))
    if isinstance(default.get("integrity"), Mapping):
        errs.extend(f"_default.{e}" for e in _ga4_ratio_policy_errors(default["integrity"]))
    reg = None
    for key, block in raw.items():
        if key in ("schema_version", "global", "_default") or str(key).startswith("_"):
            continue
        if reg is None:
            reg = _registry()
        if not reg.product_code_shape(key) or reg.product_code_shape(key) != key:
            errs.append(f"khoá gốc lạ `{key}` — chỉ nhận schema_version, global, _default và mã sản phẩm")
            continue
        if isinstance(block, Mapping) and "global" in block:
            errs.append(f"[{key}] không được khai `global` theo sản phẩm")
            continue
        errs.extend(_tighten_errors(key, default, block))
        q_blk = block.get("quality") if isinstance(block, Mapping) else None
        if isinstance(q_blk, Mapping) and "week_staleness_days" in q_blk:
            errs.extend(_quality_staleness_errors(raw.get("global"), q_blk["week_staleness_days"], f"[{key}]"))
        i_blk = block.get("integrity") if isinstance(block, Mapping) else None
        if isinstance(i_blk, Mapping):
            errs.extend(f"[{key}] {e}" for e in _ga4_ratio_policy_errors(i_blk))
    return errs


def _ga4_ratio_policy_errors(blk: Mapping[str, Any]) -> list[str]:
    """Khoá GA4_RATIO của nhóm `integrity` (LuongTD 12/11/2026 — số chất lượng theo nguồn chỉ dùng tương quan):
    ga4_ratio_mode ∈ types.GA4_RATIO_MODES; ga4_ratio_collapse_x là số trong (0, 1] (> 1 = trượt cả khi tỉ lệ ổn định).
    Chỉ kiểm khoá có mặt — thiếu ga4_ratio_mode thì engine dùng luật chặt (types.GA4_RATIO_MODE_FALLBACK)."""
    errs: list[str] = []
    if "ga4_ratio_mode" in blk and blk["ga4_ratio_mode"] not in T.GA4_RATIO_MODES:
        errs.append(f"integrity.ga4_ratio_mode phải thuộc {list(T.GA4_RATIO_MODES)} (đang: {blk['ga4_ratio_mode']!r})")
    if "ga4_ratio_collapse_x" in blk:
        x = blk["ga4_ratio_collapse_x"]
        if not (_is_num(x) and 0 < float(x) <= 1):
            errs.append(f"integrity.ga4_ratio_collapse_x phải là số trong (0, 1] (đang: {x!r})")
    return errs


def _value_guard_policy_errors(blk: Mapping[str, Any]) -> list[str]:
    """Khối `value_guard` của policy: đủ khoá lõi (autopilot_core.value.POLICY_KEYS, miền hợp lệ) + nhịp tuần."""
    errs = list(_CORE_VALUE.validate_policy(blk))
    cd = blk.get("cadence_days")
    if not (_is_num(cd) and float(cd) >= 1 and float(cd) == int(cd)):
        errs.append(f"value_guard.cadence_days phải là số nguyên ≥ 1 (đang: {cd!r})")
    return errs


def load_policy_raw() -> dict[str, Any]:
    """Đọc nguyên văn config/uac_autopilot.json (repo_root của registry). Thiếu → ConfigError."""
    path = _registry().repo_root() / "config" / T.POLICY_FILE_NAME
    raw = _read_json(path, f"config/{T.POLICY_FILE_NAME}")
    if not isinstance(raw, dict):
        raise _err(f"config/{T.POLICY_FILE_NAME} phải là object")
    _drop_legacy_runner(raw)
    _overlay_core_people(raw)
    return raw


CORE_NETWORK = "GG"   # mã network của engine này trong scripts/autopilot_core/networks.py


def _core_settings():
    from autopilot_core import settings as CS
    return CS.load(_registry().repo_root())


def _drop_legacy_runner(raw: dict[str, Any]) -> None:
    """D3: bỏ runner_host / runner_user nếu file (cũ / fixture) còn khai — danh tính máy KHÔNG vào mã băm nào và
    không còn là điều kiện chạy (quyền chạy = giữ khoá sản phẩm trong sổ khoá chung)."""
    g = raw.get("global")
    if isinstance(g, dict):
        for k in LEGACY_RUNNER_KEYS:
            g.pop(k, None)


def _overlay_core_people(raw: dict[str, Any]) -> None:
    """Khối `approval_people` của config/autopilot_core.json (người duyệt toàn cục + người luôn được Cc, dạng chuẩn
    people.normalized) → global.approval_people. Nằm trong policy_sha — nay là mã KIỂM TOÁN (D5): đổi khối này KHÔNG
    đưa sản phẩm về SHADOW; người duyệt toàn cục vẫn bị KHOÁ qua approvers_sha (super_approvers gộp vào T3 + băm
    riêng trong approvers_lock). File chung hỏng → khối rỗng (không ai duyệt toàn cục). Không có file chung (gốc giả của
    selftest) → giữ nguyên."""
    s = _core_settings()
    g = raw.get("global")
    if s is None or not isinstance(g, dict):
        return
    g["approval_people"] = ({k: list(v) for k, v in s.approval_people.items()} if s.ok else _PEOPLE.empty())


_overlay_core_runner = _overlay_core_people     # tên cũ (selftest/mã ngoài gói còn gọi) — không còn ghi runner


def _core_people() -> Optional[dict[str, list[str]]]:
    """Khối approval_people của config/autopilot_core.json (dạng chuẩn); None = không có file chung (gốc giả)."""
    from autopilot_core import settings as CS
    return CS.approval_people(_registry().repo_root())


def approval_people(policy: Optional[T.PolicyBundle]) -> dict[str, list[str]]:
    """Khối approval_people của policy đã nạp (global.approval_people; băm trong policy_sha — mã kiểm toán) — nguồn
    duy nhất engine dùng lúc chạy cho always_cc. Không có file chung / khối hỏng → khối rỗng (không Cc ai thêm, không
    ai duyệt toàn cục)."""
    blk = ((policy.global_ if policy is not None else None) or {}).get("approval_people")
    try:
        return _PEOPLE.normalized(blk)
    except ValueError:
        return _PEOPLE.empty()


def _overlay_core_kill(bundle: T.PolicyBundle) -> None:
    """Công tắc dừng CHUNG (kill_switch / kill_networks có GG) → global.kill_switch = True SAU khi đã băm policy: dừng
    khẩn không đổi mã băm (bỏ dừng không bắt KICHHOAT lại). Đọc lỗi file chung = dừng."""
    s = _core_settings()
    if s is None:
        return
    killed, why = s.killed(CORE_NETWORK)
    if killed:
        bundle.global_["kill_switch"] = True
        bundle.global_["kill_reason_core"] = why


def load_policy(code: str) -> T.PolicyBundle:
    """PolicyBundle(global_, params = deep_merge(_default, khối <MÃ>), sha). Lỗi → ConfigError."""
    code = _check_code(code)
    raw = load_policy_raw()
    errs = validate_policy(raw)
    if errs:
        raise _err("config/uac_autopilot.json không hợp lệ:\n  - " + "\n  - ".join(errs))
    params = deep_merge(_strip_private(raw["_default"]), _strip_private(raw.get(code) or {}))
    bundle = T.PolicyBundle(product=code, global_=_strip_private(raw["global"]), params=params, sha="")
    bundle.sha = policy_sha(bundle)
    _overlay_core_kill(bundle)
    return bundle


def policy_sha(bundle: T.PolicyBundle) -> str:
    """sha256(canonical_json({'global': …, 'params': …})) — chỉ phần hiệu lực của sản phẩm."""
    return T.sha256_hex(T.canonical_json({"global": bundle.global_, "params": bundle.params}))


def rounding_steps(policy: T.PolicyBundle, currency: str, field_: T.Field) -> list[tuple[Optional[float], float]]:
    """[(ngưỡng_trên | None, bước làm tròn)] theo tiền tệ live. Tiền tệ không khai → ConfigError (G26 từ chối).

    Bậc áp cho giá trị v = bậc đầu tiên có ngưỡng None hoặc v < ngưỡng."""
    f = T.Field(field_)
    if f is T.Field.STATUS:
        raise _err("Trường status không có luật làm tròn")
    cur = str(currency or "").strip().upper()
    steps = policy.get(f"rounding.{cur}.{f.value}") if cur else None
    if not steps:
        raise _err(f"Chưa khai luật làm tròn cho tiền tệ `{cur or '?'}` / {f.value} trong config/uac_autopilot.json "
                   "→ rounding — không làm tròn được nên không ghi")
    errs = _rounding_errors({cur: policy.get(f"rounding.{cur}")}, "policy")
    if errs:
        raise _err("; ".join(errs))
    return [(None if a is None else float(a), float(b)) for a, b in steps]


# =============================================================================== quyền chạy = giữ khoá (D3)
def _claims_root() -> Path:
    """Gốc repo của sổ khoá + machine.json: registry.repo_root() (gốc giả của selftest → không có machine.json → không
    giữ khoá nào; không bao giờ đọc sổ khoá / máy thật khi chạy thử)."""
    return Path(_registry().repo_root())


def claim_hold(code: str, *, fetch: bool = False, holds: Optional[Any] = None,
               max_age_s: Optional[float] = None) -> Any:
    """autopilot_core.claims.holds(CORE_NETWORK, code) → HoldResult(ok, reason, claim, offline). fetch=False (mặc định):
    đọc ref đã fetch (nhanh, không mạng — writer/guard); đầu lượt MAIN gọi fetch=True một lần. `max_age_s` (SAFETY-4 —
    writer): fetch=False nhưng lần fetch được cuối cũ hơn ngần này giây → lõi fetch lại một lần (lỗi mạng → bản đã
    lưu). `holds` tiêm được (selftest). Mọi lỗi → HoldResult(ok=False) (fail-closed: không giữ khoá = chế độ báo cáo)."""
    try:
        from autopilot_core import claims as _CL   # noqa: WPS433 — import lười (git CLI)
        fn = holds if holds is not None else _CL.holds
        if holds is None:
            kw: dict[str, Any] = {"max_age_s": float(max_age_s)} if max_age_s is not None else {}
            return fn(CORE_NETWORK, _check_code(code), fetch=fetch, root=_claims_root(), **kw)
        return fn(CORE_NETWORK, _check_code(code), fetch=fetch)
    except Exception as e:  # noqa: BLE001
        try:
            from autopilot_core.claims import HoldResult   # noqa: WPS433
            return HoldResult(False, f"không đọc được sổ khoá ({type(e).__name__}: {e}) — không giữ khoá")
        except Exception:  # noqa: BLE001
            return None


def holds_claim(code: str, *, fetch: bool = False, holds: Optional[Any] = None,
                max_age_s: Optional[float] = None) -> bool:
    """Máy này đang GIỮ khoá (GG, sản phẩm) còn hạn — THAY điều kiện runner cố định (D3). Lỗi → False."""
    r = claim_hold(code, fetch=fetch, holds=holds, max_age_s=max_age_s)
    return bool(r is not None and getattr(r, "ok", False))


def is_runner(policy: T.PolicyBundle, *, fetch: bool = False) -> bool:
    """TÊN CŨ giữ cho người gọi chưa chuyển (run.open_session, executor.live_client): = holds_claim(policy.product).
    Không còn so host/user (config/autopilot_core.json không còn runner.host/user)."""
    code = getattr(policy, "product", None)
    if not code:
        return False
    return holds_claim(str(code), fetch=fetch)


# =============================================================================== trần cấp tài khoản chia theo máy (D7)
def _project_accounts(meta: Any) -> list[str]:
    """Tài khoản Google Ads của một mục config/projects.json (google_ads_customer_id + google_ads_accounts), dạng 10 số."""
    if not isinstance(meta, Mapping):
        return []
    out: list[str] = []
    for a in [meta.get("google_ads_customer_id")] + list(meta.get("google_ads_accounts") or []):
        a = _acct(a)
        if a and T.CUSTOMER_ID_RE.match(a) and a not in out:
            out.append(a)
    return out


def account_products(accounts: Iterable[str], *, projects: Optional[Mapping[str, Any]] = None) -> dict[str, list[str]]:
    """{customer_id: [mã sản phẩm khai CÙNG tài khoản trong config/projects.json]} (gồm cả sản phẩm đang xét).
    `projects` tiêm được (selftest) — mặc định đọc registry."""
    if projects is None:
        projects = (_registry()._load("projects.json").get("projects") or {})
    want = [_acct(a) for a in accounts or [] if _acct(a)]
    out: dict[str, list[str]] = {a: [] for a in want}
    for code, meta in sorted((projects or {}).items()):
        for a in _project_accounts(meta):
            if a in out and str(code) not in out[a]:
                out[a].append(str(code))
    return out


def _active_gg_claims(*, claims: Optional[Iterable[Mapping[str, Any]]] = None, fetch: bool = False) -> list[dict]:
    """Khoá GG ACTIVE còn hạn trong sổ khoá chung (claims.status — đọc ref đã fetch). Đọc lỗi → []."""
    if claims is None:
        try:
            from autopilot_core import claims as _CL   # noqa: WPS433
            st = _CL.status(CORE_NETWORK, None, fetch=fetch, root=_claims_root())
            claims = st.claims if st.ok else []
        except Exception:  # noqa: BLE001
            claims = []
    out = []
    now_utc = datetime.now(timezone.utc)
    for c in claims or []:
        if not isinstance(c, Mapping):
            continue
        if str(c.get("network") or CORE_NETWORK).upper() != CORE_NETWORK:
            continue
        prod = str(c.get("product") or "").upper()
        mid = str(((c.get("holder") or {}) if isinstance(c.get("holder"), Mapping) else {}).get("machine_id") or "")
        if c.get("status") in ("CORRUPT", "UNREADABLE"):
            # GIT-CLAIMS-2 (như claims.active_holders): khoá không đọc được / hỏng mà KHÔNG chắc đã quá hạn = MỘT máy
            # không rõ (chiều an toàn: trần cấp tài khoản chia nhỏ hơn), không bỏ qua
            lu = _parse_iso_utc(c.get("lease_until"))
            if lu is None or lu > now_utc:
                out.append({"product": prod, "machine_id": mid or f"?{CORE_NETWORK}/{prod}"})
            continue
        if c.get("status") != "ACTIVE" or c.get("_expired"):
            continue
        if mid:
            out.append({"product": prod, "machine_id": mid})
    return out


def _parse_iso_utc(s: Any) -> Optional[datetime]:
    """'…Z' / ISO có múi → datetime UTC; sai / thiếu → None."""
    if not isinstance(s, str) or not s.strip():
        return None
    try:
        d = datetime.fromisoformat(s.strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    return d.replace(tzinfo=timezone.utc) if d.tzinfo is None else d.astimezone(timezone.utc)


def account_holders(code: str, accounts: Optional[Iterable[str]] = None, *,
                    projects: Optional[Mapping[str, Any]] = None,
                    claims: Optional[Iterable[Mapping[str, Any]]] = None, fetch: bool = False) -> dict[str, int]:
    """D7: {customer_id: số MÁY khác nhau đang giữ khoá GG ACTIVE còn hạn trên các sản phẩm dùng chung tài khoản đó}
    (≥ 1 — máy này tính là một dù sổ khoá chưa đọc được). Run.py gắn vào gctx.account_holders → G16 chia
    caps.per_account_day. `claims` (danh sách file khoá kiểu claims.status) / `projects` tiêm được cho selftest."""
    accts = list(accounts) if accounts is not None else list(product_ctx(code).accounts)
    by_acct = account_products(accts, projects=projects)
    active = _active_gg_claims(claims=claims, fetch=fetch)
    out: dict[str, int] = {}
    for a, prods in by_acct.items():
        want = {p.upper() for p in prods} | {str(code).upper()}
        out[a] = max(1, len({c["machine_id"] for c in active if c["product"] in want}))
    return out


def api_holders(*, claims: Optional[Iterable[Mapping[str, Any]]] = None, fetch: bool = False) -> int:
    """D7: số MÁY khác nhau đang giữ khoá GG ACTIVE còn hạn (mọi sản phẩm) — quota API (G24) là quota dùng chung của
    developer token, nên chia cho mọi máy chạy UAC. ≥ 1."""
    return max(1, len({c["machine_id"] for c in _active_gg_claims(claims=claims, fetch=fetch)}))


def shared_cap(cap: Any, holders: Any) -> int:
    """Trần hiệu lực của MỘT máy khi trần cấp tài khoản/quota dùng chung `holders` máy: max(1, floor(trần / số máy))."""
    try:
        n = max(1, int(holders or 1))
    except (TypeError, ValueError):
        n = 1
    return max(1, int(math.floor(float(cap) / n + 1e-9)))


def control_month(control: T.ControlFile, now: datetime) -> str:
    """Tháng (YYYY-MM) của `now` theo múi giờ tài khoản khai trong control. Thiếu múi giờ → ConfigError."""
    tz = getattr(control, "time_zone", None)
    if not tz:
        raise _err(f"[{control.product}] control file chưa khai time_zone — không xác định được tháng của KPI")
    return now.astimezone(_zone(str(tz))).strftime("%Y-%m")


def control_write_terms(control: T.ControlFile, *, customer_id: str, campaign_id: str, field: "T.Field | str",
                        month: str, ledger_lines: Optional[Iterable[Mapping[str, Any]]] = None) -> dict[str, Any]:
    """Điều kiện của control file cho MỘT lệnh ghi (dùng chung cho writer, executor và `run.py manual-confirm`):
    camp phải có trong danh sách camp được quản (đúng tài khoản), trường phải nằm trong allowed_levers; tCPA thì
    kèm KPI tháng của ô. Trả {"ok": bool, "why": str, "kpi": float|None, "registered": bool, "purpose", "test_id",
    "struct_record"} — không ném lỗi vì dữ liệu control.

    `ledger_lines` (SPEC v3 I19): dòng sổ máy ĐÃ kiểm HMAC → tra trên bản `effective_control` (camp máy tạo nhận qua
    STRUCT_CREATED có đòn theo purpose). Lệnh tạo ra camp đó đã qua opt-in / duyệt lúc tạo nên không đòi opt-in lần
    nữa. Lệnh TẠO đòi đòn `campaign_clone` / `ad_group_create` trên camp nguồn / camp chứa (campaign_id của lệnh).
    Camp chỉ có quyền nhờ STRUCT_CREATED → kết quả mang `registered=True` + `struct_record` để writer kiểm thêm I20
    (tên khớp MACHINE_CAMPAIGN_NAME_RE + ap<intent8>, app_id live) và I21 (camp test)."""
    f = T.Field(field)
    if ledger_lines is not None and not getattr(control, "effective", False):
        try:
            control = effective_control(control, ledger_lines)
        except Exception as e:  # noqa: BLE001 — đọc lỗi = từ chối
            return {"ok": False, "why": f"không dựng được bản control hiệu lực từ sổ: {e}", "kpi": None,
                    "registered": False, "purpose": None, "test_id": None, "struct_record": None}
    camp = (control.campaigns or {}).get(str(campaign_id or "").strip())

    def res(ok: bool, why: str = "", kpi: Optional[float] = None) -> dict[str, Any]:
        return {"ok": ok, "why": why, "kpi": kpi, "registered": bool(camp is not None and camp.registered),
                "purpose": getattr(camp, "purpose", None), "test_id": getattr(camp, "test_id", None),
                "struct_record": copy.deepcopy(getattr(camp, "struct_record", None))}
    if camp is None:
        why = f"camp {campaign_id} không có trong danh sách camp được quản của control file"
        if str(campaign_id or "").strip() in set(getattr(control, "unmanaged_assign", None) or {}):
            why += " (camp khai ở unmanaged_assign: chỉ tính tải, máy không ghi)"
        return res(False, why)
    if str(camp.customer_id or "").replace("-", "").strip() != str(customer_id or "").replace("-", "").strip():
        return res(False, f"camp {campaign_id} thuộc tài khoản khác trong control file")
    levers = {T.Field(x).value for x in (camp.allowed_levers or [])}
    if f.value not in levers:
        return res(False, f"đòn bẩy {f.value} không được phép trên camp {campaign_id}")
    if f is T.Field.TEXT_ASSETS and not list(getattr(camp, "text_languages", None) or []):
        return res(False, f"camp {campaign_id} chưa khai text_languages — không ghi chữ")
    if f is T.Field.END_DATE and not (camp.registered and camp.purpose in ("test", "thematic")):
        return res(False, f"đòn end_date chỉ có ở camp máy tạo purpose test / thematic (camp {campaign_id})")
    if f is not T.Field.TARGET_CPA:
        return res(True)
    cell = (control.cells or {}).get(camp.cell or "")
    plan = cell.month_plan(month) if cell else None
    try:
        kpi = float(plan.kpi_cpi) if plan is not None and plan.kpi_cpi is not None else None
    except (TypeError, ValueError):
        kpi = None
    if kpi is None or not (kpi == kpi and kpi not in (float("inf"), float("-inf"))) or kpi <= 0:
        return res(False, f"ô {camp.cell} chưa khai KPI tháng {month} — không ghi tCPA")
    return res(True, "", kpi)


# =============================================================================== bản control HIỆU LỰC (I19)
def _struct_records(ledger_state: Any) -> list[tuple[dict[str, Any], Optional[str]]]:
    """(bản ghi STRUCT_CREATED, ts) từ LedgerState (phần sổ đã kiểm chuỗi) hoặc danh sách dòng sổ đã kiểm HMAC."""
    if ledger_state is None:
        return []
    if isinstance(ledger_state, T.LedgerState):
        return [(dict(r), r.get("_ts")) for r in (ledger_state.struct_created or []) if isinstance(r, Mapping)]
    out: list[tuple[dict[str, Any], Optional[str]]] = []
    for ln in ledger_state:
        if not isinstance(ln, Mapping) or str(ln.get("event") or "") != T.LedgerEvent.STRUCT_CREATED.value:
            continue
        d = ln.get("detail")
        if isinstance(d, Mapping):
            out.append((dict(d), ln.get("ts")))
    return out


def registered_levers(purpose: Optional[str], rec_levers: Iterable[Any], *, cell_has_kpi: bool) -> list[T.Field]:
    """Đòn của camp máy tạo theo purpose (§A.5.3-b) ∩ allowed_levers ghi trong STRUCT_CREATED (khi có) — chỉ siết."""
    if purpose == "test":
        base = list(REGISTERED_TEST_LEVERS)
    else:
        base = list(REGISTERED_LEVERS) + (["end_date"] if purpose == "thematic" else []) + \
               (["target_cpa"] if cell_has_kpi else [])
    rec = {str(x) for x in rec_levers or ()}
    keep = [x for x in base if not rec or x in rec]
    return [T.Field(x) for x in keep]


def effective_control(control: T.ControlFile, ledger_state: Any = None) -> T.ControlFile:
    """Điểm DUY NHẤT biến STRUCT_CREATED thành camp được quản (SPEC v3 I19, §A.5.3-b).

    Mỗi bản ghi STRUCT_CREATED hợp lệ — đúng hợp đồng (structops.validate_struct_record), network GG, lệnh nhân bản
    camp, tài khoản thuộc control, app_id trùng app của một camp control cùng tài khoản + cùng nền tảng với ô, ô ghi
    trong bản ghi còn trong control, camp không bị `ignore` / `unmanaged_assign` / khai tay — thành
    ManagedCampaign(registered=True, cell, purpose, test_id, levers theo purpose, KPI = KPI tháng của ô). Lệnh tạo ad
    group trong camp được quản → ad group đó vào `ad_groups` của camp chứa (registered=True, key_content của bản ghi).
    Bản ghi bị bỏ → `effective_warnings`. `control.sha` GIỮ NGUYÊN mã băm của file. `ledger_state` = LedgerState
    (phần sổ đã kiểm chuỗi HMAC) hoặc danh sách dòng sổ đã kiểm HMAC; None → bản sao control đánh dấu hiệu lực."""
    import dataclasses as _dc
    camps = {cid: _dc.replace(mc, ad_groups=tuple(mc.ad_groups), allowed_levers=list(mc.allowed_levers or []),
                              text_languages=list(mc.text_languages or []))
             for cid, mc in (control.campaigns or {}).items()}     # bản sao: sửa bản hiệu lực không đụng control gốc
    ignore = {str(x) for x in (getattr(control, "ignore", None) or [])}
    unmanaged = {str(k) for k in (getattr(control, "unmanaged_assign", None) or {})}
    accounts = {_acct(a) for a in control.accounts or []}
    warns: list[str] = []
    registered: list[str] = []
    recs = _struct_records(ledger_state)
    latest: dict[str, tuple[dict[str, Any], Optional[str]]] = {}
    ag_recs: list[dict[str, Any]] = []
    for rec, ts in recs:
        errs = _CORE_STRUCT.validate_struct_record(rec)
        tag = f"STRUCT_CREATED {rec.get('action_id') or '?'}"
        if errs:
            warns.append(f"{tag}: bỏ — sai hợp đồng ({'; '.join(errs[:3])})")
            continue
        if rec.get("network") != UAC_NETWORK:
            continue                                       # bản ghi của network khác không thuộc engine này
        if rec.get("kind") == "ad_group_create":
            ag_recs.append(rec)
            continue
        if rec.get("kind") != "campaign_clone":
            warns.append(f"{tag}: bỏ — UAC chỉ nhận camp tạo bằng nhân bản (kind {rec.get('kind')})")
            continue
        latest[str(rec["campaign_id"])] = (rec, ts)
    for cid, (rec, _ts) in sorted(latest.items()):
        tag = f"camp máy tạo {cid}"
        acct = _acct(rec.get("account"))
        cell = control.cells.get(str(rec.get("cell") or ""))
        if cid in camps:
            continue                                       # control khai tay thắng (đăng ký không đè)
        if cid in ignore or cid in unmanaged:
            warns.append(f"{tag}: control khai ở ignore / unmanaged_assign — không nhận")
            continue
        if acct not in accounts:
            warns.append(f"{tag}: tài khoản {acct} không thuộc control — không nhận")
            continue
        if cell is None:
            warns.append(f"{tag}: ô {rec.get('cell')!r} không còn trong control — không nhận")
            continue
        app = str(rec.get("app_id") or "")
        same_app = [mc for mc in (control.campaigns or {}).values()
                    if _acct(mc.customer_id) == acct and str(mc.app_id) == app
                    and control.cells.get(mc.cell) is not None and control.cells[mc.cell].platform == cell.platform]
        if not same_app:
            warns.append(f"{tag}: app {app} không trùng app của camp control nào cùng tài khoản + nền tảng ô — "
                         "không nhận")
            continue
        kc = tuple(str(x) for x in rec.get("key_content") or ())
        lang = str(rec["language"]).strip().lower() if rec.get("language") else None
        ags = tuple(T.AdGroupDecl(ad_group_id=str(a), name_hint=None, key_content=kc, mixed=False, language=lang,
                                  registered=True) for a in rec.get("ad_group_ids") or [] if kc)
        camps[cid] = T.ManagedCampaign(
            campaign_id=cid, customer_id=acct, app_id=app, cell=cell.cell,
            allowed_levers=registered_levers(rec.get("purpose"), rec.get("allowed_levers") or (),
                                             cell_has_kpi=bool(cell.plan)),
            text_languages=[], mode=control.mode, owner_handle=cell.owner_handle,
            name_hint=str(rec.get("name") or "") or None, replaces=[], pre_autopilot={}, ad_groups=ags,
            ad_group_plan=(), unlisted_ad_groups="report_only", registered=True, purpose=rec.get("purpose"),
            test_id=rec.get("test_id") or None, struct_record=copy.deepcopy(rec))
        registered.append(cid)
    for rec in ag_recs:                                    # ad group máy tạo trong camp được quản
        cont = str(rec.get("campaign_id") or "")
        mc = camps.get(cont)
        if mc is None or _acct(rec.get("account")) != _acct(mc.customer_id) or str(rec.get("app_id")) != mc.app_id:
            warns.append(f"ad group máy tạo {rec.get('ad_group_ids')}: camp chứa {cont} không được quản / lệch "
                         "tài khoản hoặc app — chỉ báo cáo")
            continue
        kc = tuple(str(x) for x in rec.get("key_content") or ())
        lang = str(rec["language"]).strip().lower() if rec.get("language") else None
        have = {ag.ad_group_id for ag in mc.ad_groups}
        add = tuple(T.AdGroupDecl(ad_group_id=str(a), name_hint=str(rec.get("name") or "") or None, key_content=kc,
                                  mixed=False, language=lang, registered=True)
                    for a in rec.get("ad_group_ids") or [] if kc and str(a) not in have)
        if add:
            camps[cont] = _dc.replace(mc, ad_groups=tuple(mc.ad_groups) + add)
    return _dc.replace(control, campaigns=camps, effective=True, registered_ids=sorted(registered),
                       effective_warnings=warns)


def structure_create(control: T.ControlFile) -> dict[str, Any]:
    """Khối `structure.create` hiệu lực của control (mặc định §C.2 + phần control khai — đã kiểm chỉ siết)."""
    blk = (getattr(control, "structure", None) or {}).get("create")
    return deep_merge(STRUCTURE_CREATE_DEFAULTS, blk if isinstance(blk, Mapping) else {})


# =============================================================================== định danh sản phẩm
def product_ctx(code: str) -> T.ProductCtx:
    """Định danh từ registry: tài khoản (google_ads_customer_id + google_ads_accounts), app_id → nền tảng
    (play_package→android, asc_app_id→ios), direct_accounts (google_ads_direct_access), cờ
    google_uac_autopilot, hộp thư HIỆU LỰC (mailbox_label — D6: .autopilot-runtime/machine.json → lùi về
    `uac_autopilot_mailbox` của projects.json; cả GỬI lẫn ĐỌC lệnh), mức chất lượng (ga4_dataset → CAMPAIGN; có
    productPerf → CELL)."""
    code = _check_code(code)
    p = _registry().project(code)
    accounts: list[str] = []
    for a in [p.get("google_ads_customer_id")] + list(p.get("google_ads_accounts") or []):
        a = _acct(a)
        if a and a not in accounts:
            accounts.append(a)
    bad = [a for a in accounts if not T.CUSTOMER_ID_RE.match(a)]
    if bad:
        raise _err(f"[{code}] tài khoản Google Ads sai dạng 10 số trong config/projects.json: {bad}")
    app_ids: dict[str, T.Platform] = {}
    if p.get("play_package"):
        app_ids[str(p["play_package"])] = T.Platform.ANDROID
    if p.get("asc_app_id"):
        app_ids[str(p["asc_app_id"])] = T.Platform.IOS
    direct = set(accounts) if p.get("google_ads_direct_access") else set()
    ga4 = p.get("ga4_dataset") or None
    level = T.QualityLevel.NONE
    if ga4:
        level = T.QualityLevel.CAMPAIGN
    else:
        try:
            pp = _product().raw_dir("Product Performance Metrics", code=code)
            if pp.exists() and any(pp.rglob("*productPerf*.csv")):
                level = T.QualityLevel.CELL
        except Exception:  # noqa: BLE001 — không đọc được = không có nguồn cấp ô
            level = T.QualityLevel.NONE
    return T.ProductCtx(
        code=code, name=str(p.get("name") or code), accounts=accounts, app_ids=app_ids, direct_accounts=direct,
        autopilot_enabled=bool(p.get("google_uac_autopilot")), mailbox_account=mailbox_label(code, project=p),
        quality_level=level, ga4_dataset=ga4, markets=[str(m) for m in (p.get("markets") or [])])


def mailbox_info(code: str, *, project: Optional[Mapping[str, Any]] = None,
                 machine: Optional[Mapping[str, Any]] = None) -> dict[str, str]:
    """D6: hộp thư hiệu lực của UAC cho `code` trên MÁY NÀY (autopilot_core.networks.effective_mailbox_info, network GG):
    {label, source machine|projects|"", machine_label, project_label, address, warning}. machine.json đọc ở
    registry.repo_root() (gốc giả của selftest → không có → lùi về projects.json). Module lõi lỗi → projects.json."""
    p = project if project is not None else _registry().project(_check_code(code))
    try:
        from autopilot_core import networks as _NET   # noqa: WPS433
        return dict(_NET.effective_mailbox_info(code, CORE_NETWORK, project=p, machine=machine,
                                                root=_claims_root()))
    except Exception as e:  # noqa: BLE001
        lab = str((p or {}).get("uac_autopilot_mailbox") or "").strip()
        return {"label": lab, "source": "projects" if lab else "", "machine_label": "", "project_label": lab,
                "address": "", "warning": f"không đọc được hộp thư của máy ({type(e).__name__}) — dùng projects.json"}


def mailbox_label(code: str, *, project: Optional[Mapping[str, Any]] = None,
                  machine: Optional[Mapping[str, Any]] = None) -> Optional[str]:
    """Nhãn hộp thư hiệu lực (mailbox_info) hoặc None khi chưa có hộp nào."""
    return mailbox_info(code, project=project, machine=machine).get("label") or None


# =============================================================================== control file
def control_path(code: str) -> Path:
    """products/<MÃ>/product-info/ua-campaign-specs/google_uac_control.json (qua product.product_info_dir)."""
    code = _check_code(code)
    try:
        return _product().product_info_dir(T.CONTROL_SUBDIR, code=code) / T.CONTROL_FILE_NAME
    except Exception as e:  # noqa: BLE001
        raise _err(f"[{code}] không phân giải được đường dẫn control file: {e}") from e


def load_control_raw(code: str) -> dict[str, Any]:
    path = control_path(code)
    if not path.exists():
        raise _err(f"[{code}] chưa có control file {T.CONTROL_SUBDIR}/{T.CONTROL_FILE_NAME} trong product-info "
                   f"({path}). Không có control → sản phẩm chỉ ở chế độ báo cáo, không quản camp nào.")
    raw = _read_json(path, "control file")
    if not isinstance(raw, dict):
        raise _err(f"[{code}] control file phải là object")
    return raw


def _handle_errs(xs: Any, where: str, *, allow_none: bool = False) -> list[str]:
    if xs is None and allow_none:
        return []
    if isinstance(xs, str):
        xs = [xs]
    if not isinstance(xs, list):
        return [f"{where} phải là danh sách handle"]
    return [f"{where}: handle `{h}` sai dạng" for h in xs if not (isinstance(h, str) and T.HANDLE_RE.match(h))]


_CELL_STRUCT_KEYS = ("allow_create", "allow_test", "create_campaign", "max_new_campaigns_month")
_TEXT_TYPES = ("HEADLINE", "DESCRIPTION")


def _theme_names(core: Any) -> Optional[set[str]]:
    """Tên chủ đề (cốt lõi ∪ key content) của product_core đã nạp được; None = không có product_core dùng được."""
    if core is None:
        return None
    if hasattr(core, "ok") and not getattr(core, "ok"):
        return None
    pc = getattr(core, "core", None) if hasattr(core, "ok") else core
    if pc is None:
        return None
    return ({str(getattr(th, "name", "")) for th in getattr(pc, "themes", None) or []}
            | {str(getattr(th, "name", "")) for th in getattr(pc, "content_themes", None) or []}) - {""}


def _kc_errors(kc: Any, where: str, names: Optional[set[str]], *, required: bool) -> list[str]:
    if kc is None:
        return [f"{where}: key_content bắt buộc (danh sách tên chủ đề product_core)"] if required else []
    if not (isinstance(kc, list) and all(isinstance(x, str) and T.SEGMENT_RE.match(x) for x in kc)):
        return [f"{where}: key_content phải là danh sách tên chủ đề dạng ^[a-z][a-z_]{{1,15}}$"]
    if required and not kc:
        return [f"{where}: key_content không được rỗng"]
    out = []
    if len(set(kc)) != len(kc):
        out.append(f"{where}: key_content có tên trùng")
    if names is not None:
        unknown = sorted(set(kc) - names)
        if unknown:
            out.append(f"{where}: key_content {unknown} chưa khai trong product_core (core_themes ∪ content_themes)")
    return out


def _cell_v2_errors(cells: Mapping[str, Mapping[str, Any]], names: Optional[set[str]]) -> list[str]:
    """§C.2 danh sách kiểm 1–4, 6 cho ô: role / segment_kind tập đóng; thematic có segment + parent_cell (ô core cùng
    thị trường + nền tảng) + key_content; mỗi (thị trường, nền tảng) có ≥ 1 ô core; on_end chỉ pause; structure."""
    errs: list[str] = []
    pairs: set[tuple[str, str]] = set()
    core_pairs: set[tuple[str, str]] = set()
    for cid, c in cells.items():
        mk, plat, _obj = cid.split("|")
        where = f"ô `{cid}`"
        pairs.add((mk, plat))
        role = c.get("role", "core")
        if role not in T.CELL_ROLES:
            errs.append(f"{where}: role {role!r} chỉ nhận {list(T.CELL_ROLES)} (test sống trên sổ, không phải ô)")
        elif role == "core":
            core_pairs.add((mk, plat))
        seg, kind = c.get("segment"), c.get("segment_kind")
        if seg is not None and not (isinstance(seg, str) and T.SEGMENT_RE.match(seg)):
            errs.append(f"{where}: segment {seg!r} phải khớp ^[a-z][a-z_]{{1,15}}$")
        if kind is not None and kind not in T.SEGMENT_KINDS:
            errs.append(f"{where}: segment_kind {kind!r} chỉ nhận {list(T.SEGMENT_KINDS)}")
        if seg and kind is None:
            errs.append(f"{where}: có segment thì phải khai segment_kind")
        if kind is not None and not seg:
            errs.append(f"{where}: segment_kind không có segment")
        parent = c.get("parent_cell")
        if role == "thematic":
            if not seg:
                errs.append(f"{where}: ô thematic phải có segment")
            if not parent:
                errs.append(f"{where}: ô thematic phải có parent_cell")
            elif parent not in cells:
                errs.append(f"{where}: parent_cell {parent!r} chưa khai trong `cells`")
            else:
                pmk, pplat, _ = str(parent).split("|")
                if (pmk, pplat) != (mk, plat):
                    errs.append(f"{where}: parent_cell {parent} khác thị trường / nền tảng")
                if cells[parent].get("role", "core") != "core":
                    errs.append(f"{where}: parent_cell {parent} phải là ô core")
            errs.extend(_kc_errors(c.get("key_content"), where, names, required=True))
        else:
            if parent is not None:
                errs.append(f"{where}: chỉ ô thematic có parent_cell")
            errs.extend(_kc_errors(c.get("key_content"), where, names, required=False))
        ea = c.get("end_after")
        if ea is not None:
            try:
                date.fromisoformat(str(ea))
                if len(str(ea)) != 10:
                    raise ValueError
            except ValueError:
                errs.append(f"{where}: end_after phải là YYYY-MM-DD")
        if c.get("on_end", "pause") not in T.ON_END_VALUES:
            errs.append(f"{where}: on_end chỉ nhận \"pause\" — máy không bao giờ xoá (đang {c.get('on_end')!r})")
        st = c.get("structure")
        if st is not None:
            if not isinstance(st, Mapping):
                errs.append(f"{where}: structure phải là object")
                continue
            extra = sorted(k for k in st if not str(k).startswith("_") and k not in _CELL_STRUCT_KEYS)
            if extra:
                errs.append(f"{where}: structure có khoá lạ {extra}")
            for k in ("allow_create", "allow_test", "create_campaign"):
                if k in st and not isinstance(st[k], bool):
                    errs.append(f"{where}: structure.{k} phải là true/false")
            if st.get("create_campaign") is True and role != "thematic":
                errs.append(f"{where}: structure.create_campaign chỉ dùng cho ô thematic")
            mx = st.get("max_new_campaigns_month", 0)
            if not (isinstance(mx, int) and not isinstance(mx, bool) and 0 <= mx <= STRUCT_MAX_NEW_CAMPAIGNS_MONTH):
                errs.append(f"{where}: structure.max_new_campaigns_month phải là số nguyên 0–"
                            f"{STRUCT_MAX_NEW_CAMPAIGNS_MONTH} (≤ trần writer; policy còn siết thấp hơn)")
    for mk, plat in sorted(pairs - core_pairs):
        errs.append(f"thị trường {mk} / {plat}: phải có ít nhất một ô role core")
    return errs


def _camp_v2_errors(k: Mapping[str, Any], where: str, text_langs: list[Any], names: Optional[set[str]],
                    seen_ag: dict[str, str], cid: str) -> list[str]:
    """§C.2 danh sách kiểm 5: ad_groups[] (key_content XOR mixed, language ∈ text_languages, id số không trùng),
    ad_group_plan, unlisted_ad_groups."""
    errs: list[str] = []
    langs = {str(x).strip().lower() for x in text_langs if isinstance(x, str)}
    ags = k.get("ad_groups")
    if ags is not None:
        if not isinstance(ags, list):
            return [f"{where}: ad_groups phải là danh sách"]
        for i, ag in enumerate(ags):
            w = f"{where} ad_groups[{i}]"
            if not isinstance(ag, Mapping):
                errs.append(f"{w}: phải là object")
                continue
            agid = str(ag.get("ad_group_id") or "")
            if not T.CAMPAIGN_ID_RE.match(agid):
                errs.append(f"{w}: ad_group_id phải toàn chữ số")
            elif agid in seen_ag:
                errs.append(f"{w}: ad_group_id {agid} khai trùng (đã có ở camp {seen_ag[agid]})")
            else:
                seen_ag[agid] = cid
            has_kc, mixed = ag.get("key_content") is not None, ag.get("mixed")
            if mixed not in (None, True, False):
                errs.append(f"{w}: mixed phải là true/false")
            if has_kc == (mixed is True):
                errs.append(f"{w}: phải có ĐÚNG MỘT trong key_content / mixed: true")
            if has_kc:
                errs.extend(_kc_errors(ag.get("key_content"), w, names, required=True))
            lang = ag.get("language")
            if not (isinstance(lang, str) and lang.strip().lower() in langs):
                errs.append(f"{w}: language {lang!r} phải thuộc text_languages của camp {sorted(langs)}")
            nh = ag.get("name_hint")
            if nh is not None and not isinstance(nh, str):
                errs.append(f"{w}: name_hint phải là chuỗi")
    plan = k.get("ad_group_plan")
    if plan is not None:
        if not isinstance(plan, list):
            errs.append(f"{where}: ad_group_plan phải là danh sách {{key_content, language}}")
        else:
            seen_p: set[tuple] = set()
            for i, p in enumerate(plan):
                w = f"{where} ad_group_plan[{i}]"
                if not isinstance(p, Mapping):
                    errs.append(f"{w}: phải là object")
                    continue
                errs.extend(_kc_errors(p.get("key_content"), w, names, required=True))
                lang = p.get("language")
                if not (isinstance(lang, str) and lang.strip().lower() in langs):
                    errs.append(f"{w}: language {lang!r} phải thuộc text_languages của camp {sorted(langs)}")
                key = (tuple(sorted(p.get("key_content") or [])) if isinstance(p.get("key_content"), list) else (),
                       str(lang or "").lower())
                if key in seen_p:
                    errs.append(f"{w}: trùng mục trước")
                seen_p.add(key)
    ul = k.get("unlisted_ad_groups", "report_only")
    if ul != "report_only":
        errs.append(f"{where}: unlisted_ad_groups chỉ nhận \"report_only\"")
    return errs


def _root_v2_errors(raw: Mapping[str, Any], camp_ids: set[str], cell_ids: set[str]) -> list[str]:
    """§C.2 danh sách kiểm 7–9: ignore / unmanaged_assign / campaigns rời nhau, ô đích tồn tại; structure.create
    (status_on_create = PAUSED, min_budget_x_tcpa ≥ 50, 3 + 2 ≤ text_min ≤ text_target ≤ 5 + 5, …)."""
    errs: list[str] = []
    ign = raw.get("ignore", [])
    ign_ids: set[str] = set()
    if not (isinstance(ign, list) and all(T.CAMPAIGN_ID_RE.match(str(x)) for x in ign)):
        errs.append("`ignore` phải là danh sách campaign_id")
    else:
        ign_ids = {str(x) for x in ign}
    ua = raw.get("unmanaged_assign", {})
    ua_ids: set[str] = set()
    if not isinstance(ua, Mapping):
        errs.append("`unmanaged_assign` phải là object {campaign_id: ô}")
    else:
        for c, cell in ua.items():
            if str(c).startswith("_"):
                continue
            if not T.CAMPAIGN_ID_RE.match(str(c)):
                errs.append(f"unmanaged_assign: campaign_id `{c}` sai dạng")
                continue
            ua_ids.add(str(c))
            if cell not in cell_ids:
                errs.append(f"unmanaged_assign: camp {c} gán vào ô {cell!r} chưa khai trong `cells`")
    for a, b, an, bn in ((ign_ids, ua_ids, "ignore", "unmanaged_assign"), (ign_ids, camp_ids, "ignore", "campaigns"),
                         (ua_ids, camp_ids, "unmanaged_assign", "campaigns")):
        both = sorted(a & b)
        if both:
            errs.append(f"camp {both} vừa ở `{an}` vừa ở `{bn}` — ba tập phải rời nhau")
    st = raw.get("structure")
    if st is None:
        return errs
    if not isinstance(st, Mapping):
        return errs + ["`structure` phải là object {create}"]
    extra = sorted(k for k in st if not str(k).startswith("_") and k != "create")
    if extra:
        errs.append(f"structure có khoá lạ {extra}")
    cr = st.get("create")
    if cr is None:
        return errs
    if not isinstance(cr, Mapping):
        return errs + ["structure.create phải là object"]
    d = STRUCTURE_CREATE_DEFAULTS
    extra = sorted(k for k in cr if not str(k).startswith("_") and k not in d)
    if extra:
        errs.append(f"structure.create có khoá lạ {extra}")
    stx = cr.get("start_tcpa_x_kpi", d["start_tcpa_x_kpi"])
    if not (_is_num(stx) and 0 < stx <= START_TCPA_X_KPI_MAX):
        errs.append(f"structure.create.start_tcpa_x_kpi phải trong (0; {START_TCPA_X_KPI_MAX}]")
    if cr.get("status_on_create", "PAUSED") != "PAUSED":
        errs.append("structure.create.status_on_create chỉ nhận \"PAUSED\" (tạo luôn ở trạng thái không chi tiền)")
    mb = cr.get("min_budget_x_tcpa", d["min_budget_x_tcpa"])
    if not (_is_num(mb) and mb >= MIN_BUDGET_X_TCPA_FLOOR):
        errs.append(f"structure.create.min_budget_x_tcpa phải ≥ {MIN_BUDGET_X_TCPA_FLOOR} (mức Google khuyên)")
    ag = cr.get("ad_group", {})
    if not isinstance(ag, Mapping):
        return errs + ["structure.create.ad_group phải là object"]
    extra = sorted(k for k in ag if not str(k).startswith("_") and k not in d["ad_group"])
    if extra:
        errs.append(f"structure.create.ad_group có khoá lạ {extra}")
    if ag.get("media_source", d["ad_group"]["media_source"]) not in MEDIA_SOURCES:
        errs.append(f"structure.create.ad_group.media_source chỉ nhận {list(MEDIA_SOURCES)}")
    if not isinstance(ag.get("allow_text_only", False), bool):
        errs.append("structure.create.ad_group.allow_text_only phải là true/false")
    tt = ag.get("text_target", d["ad_group"]["text_target"])
    tm = ag.get("text_min", d["ad_group"]["text_min"])
    for name, blk in (("text_target", tt), ("text_min", tm)):
        if not (isinstance(blk, Mapping) and set(k for k in blk if not str(k).startswith("_")) == set(_TEXT_TYPES)
                and all(isinstance(blk[x], int) and not isinstance(blk[x], bool) for x in _TEXT_TYPES)):
            errs.append(f"structure.create.ad_group.{name} phải là {{HEADLINE: số nguyên, DESCRIPTION: số nguyên}}")
            return errs
    for x in _TEXT_TYPES:
        if not (TEXT_MIN_FLOOR[x] <= tm[x] <= tt[x] <= TEXT_TARGET_MAX[x]):
            errs.append(f"structure.create.ad_group: phải có {TEXT_MIN_FLOOR[x]} ≤ text_min.{x} ≤ text_target.{x} ≤ "
                        f"{TEXT_TARGET_MAX[x]}")
    return errs


def validate_control(raw: Mapping[str, Any], ctx: T.ProductCtx, core: Any = None) -> list[str]:
    """Lỗi CẤU TRÚC của control: camp có customer_id ∈ ctx.accounts, app_id ∈ ctx.app_ids, ô có khai, handle
    hợp lệ, levers ⊂ Field, product == ctx.code, tháng KPI hợp lệ. cpi_definition lạ / thiếu plan tháng
    hiện tại KHÔNG phải lỗi cấu trúc — ô đó INVALID (xem cell_invalid_reasons).

    Control v2 (SPEC v3 §C.2): role / segment / segment_kind / parent_cell / key_content / end_after / on_end /
    structure của ô; ad_groups / ad_group_plan / unlisted_ad_groups của camp; khoá gốc ignore / unmanaged_assign /
    structure. `core` = ProductCore đã nạp được → tên key content phải có trong product_core; không có product_core →
    bỏ phép đó (sản phẩm đã tối đa SHADOW vì core_reason — ConfigError mềm như v2)."""
    if not isinstance(raw, Mapping):
        return ["control phải là object"]
    errs: list[str] = []
    if not ctx.autopilot_enabled:
        errs.append(f"[{ctx.code}] chưa bật `google_uac_autopilot` trong config/projects.json")
    sv = raw.get("schema_version")
    if isinstance(sv, bool) or sv not in T.CONTROL_SCHEMA_VERSIONS:
        errs.append(f"schema_version phải là một trong {list(T.CONTROL_SCHEMA_VERSIONS)}")
    if raw.get("product") != ctx.code:
        errs.append(f"`product` = {raw.get('product')!r} khác sản phẩm đang xét {ctx.code}")
    try:
        T.Mode.parse(raw.get("mode"))
    except Exception:  # noqa: BLE001
        errs.append(f"`mode` = {raw.get('mode')!r} không hợp lệ (OFF|SHADOW|APPROVE|AUTO)")
    if not (isinstance(raw.get("currency"), str) and _CURRENCY_RE.match(raw["currency"])):
        errs.append("`currency` phải là mã ISO 4217 3 chữ HOA")
    if raw.get("time_zone") is not None:
        try:
            _zone(str(raw["time_zone"]))
        except T.ConfigError as e:
            errs.append(str(e))
    else:
        try:
            write_mode = T.Mode.parse(raw.get("mode")) in (T.Mode.APPROVE, T.Mode.AUTO)
        except Exception:  # noqa: BLE001 — mode sai đã báo ở trên
            write_mode = False
        if write_mode:
            errs.append("`time_zone` bắt buộc khi mode là APPROVE/AUTO (múi giờ tài khoản Google Ads — ngày dữ liệu, "
                        "bộ đếm/ngày và tháng kế hoạch đều theo múi này)")
    accounts = raw.get("accounts")
    acc_set: set[str] = set()
    if not (isinstance(accounts, list) and accounts):
        errs.append("`accounts` phải là danh sách {customer_id}")
    else:
        for a in accounts:
            cid = _acct(a.get("customer_id") if isinstance(a, Mapping) else a)
            if not T.CUSTOMER_ID_RE.match(cid):
                errs.append(f"accounts: customer_id `{cid}` sai dạng 10 số")
            elif cid not in ctx.accounts:
                errs.append(f"accounts: tài khoản {cid} không thuộc {ctx.code} trong config/projects.json")
            acc_set.add(cid)
    cells = raw.get("cells")
    cell_platform: dict[str, str] = {}
    cell_v2: dict[str, Mapping[str, Any]] = {}
    if not (isinstance(cells, list) and cells):
        errs.append("`cells` phải là danh sách ô")
        cells = []
    for i, c in enumerate(cells):
        if not isinstance(c, Mapping):
            errs.append(f"cells[{i}] phải là object")
            continue
        cid = str(c.get("cell") or "")
        if not T.CELL_ID_RE.match(cid):
            errs.append(f"cells[{i}]: id ô `{cid}` sai dạng <thị trường>|<android|ios>|<mục tiêu>")
            continue
        if cid in cell_platform:
            errs.append(f"cells: ô `{cid}` khai trùng")
        mk, plat, obj = cid.split("|")
        if c.get("platform") != plat:
            errs.append(f"ô `{cid}`: platform {c.get('platform')!r} khác phần nền tảng trong id")
        if str(c.get("market") or "") != mk:
            errs.append(f"ô `{cid}`: market {c.get('market')!r} khác phần thị trường trong id")
        seg = c.get("segment")
        objective = str(c.get("objective") or "install")
        if obj != objective + ("_" + str(seg) if seg else ""):
            errs.append(f"ô `{cid}`: objective {c.get('objective')!r}"
                        + (f" + segment {seg!r}" if seg else "") + " khác phần mục tiêu trong id")
        cell_platform[cid] = plat
        cell_v2[cid] = c
        if not isinstance(c.get("countries", []), list):
            errs.append(f"ô `{cid}`: countries phải là danh sách")
        for k in ("tcpa_floor", "pre_autopilot_cpi", "min_installs_per_day"):
            if c.get(k) is not None and not (_is_num(c[k]) and c[k] > 0):
                errs.append(f"ô `{cid}`: {k} phải là số > 0 hoặc null")
        errs.extend(_handle_errs(c.get("owner_handle"), f"ô `{cid}` owner_handle", allow_none=True))
        plan = c.get("plan")
        if not isinstance(plan, list):
            errs.append(f"ô `{cid}`: plan phải là danh sách tháng")
            plan = []
        seen_m: set[str] = set()
        for pm in plan:
            if not isinstance(pm, Mapping) or not T.MONTH_RE.match(str(pm.get("month") or "")):
                errs.append(f"ô `{cid}`: plan có tháng sai dạng YYYY-MM")
                continue
            m = pm["month"]
            if m in seen_m:
                errs.append(f"ô `{cid}`: tháng {m} khai trùng")
            seen_m.add(m)
            for k in ("kpi_cpi", "monthly_budget"):
                if not (_is_num(pm.get(k)) and pm[k] > 0):
                    errs.append(f"ô `{cid}` tháng {m}: {k} phải là số > 0")
            if pm.get("daily_budget_ceiling") is not None and not (_is_num(pm["daily_budget_ceiling"])
                                                                   and pm["daily_budget_ceiling"] > 0):
                errs.append(f"ô `{cid}` tháng {m}: daily_budget_ceiling phải là số > 0 hoặc null")
            if not (_is_num(pm.get("seasonal_factor", 1.0)) and pm.get("seasonal_factor", 1.0) > 0):
                errs.append(f"ô `{cid}` tháng {m}: seasonal_factor phải là số > 0")
    names = _theme_names(core)
    errs.extend(_cell_v2_errors(cell_v2, names))
    camps = raw.get("campaigns")
    if not isinstance(camps, list):
        errs.append("`campaigns` phải là danh sách")
        camps = []
    seen_c: set[str] = set()
    seen_ag: dict[str, str] = {}
    levers_ok = {f.value for f in T.Field}
    for i, k in enumerate(camps):
        if not isinstance(k, Mapping):
            errs.append(f"campaigns[{i}] phải là object")
            continue
        cid = str(k.get("campaign_id") or "")
        where = f"camp {cid or f'#{i}'}"
        if not T.CAMPAIGN_ID_RE.match(cid):
            errs.append(f"{where}: campaign_id sai dạng (chỉ số)")
        if cid in seen_c:
            errs.append(f"{where}: khai trùng")
        seen_c.add(cid)
        acc = _acct(k.get("customer_id"))
        if acc not in ctx.accounts:
            errs.append(f"{where}: customer_id {acc} không thuộc {ctx.code} trong config/projects.json")
        elif acc_set and acc not in acc_set:
            errs.append(f"{where}: customer_id {acc} không có trong `accounts` của control")
        app = str(k.get("app_id") or "")
        if app not in ctx.app_ids:
            errs.append(f"{where}: app_id {app!r} không thuộc {ctx.code} (play_package/asc_app_id)")
        cell = k.get("cell")
        if cell not in cell_platform:
            errs.append(f"{where}: ô {cell!r} chưa khai trong `cells`")
        elif app in ctx.app_ids and ctx.app_ids[app].value != cell_platform[cell]:
            errs.append(f"{where}: app {app} là {ctx.app_ids[app].value} nhưng ô {cell} là {cell_platform[cell]}")
        lev = k.get("allowed_levers", list(T.DEFAULT_LEVERS))
        if not (isinstance(lev, list) and lev and all(x in levers_ok for x in lev)):
            errs.append(f"{where}: allowed_levers phải là danh sách con khác rỗng của {sorted(levers_ok)}")
        tl = k.get("text_languages", [])
        if not (isinstance(tl, list) and all(isinstance(x, str) and _LANG_RE.match(x) for x in tl)):
            errs.append(f"{where}: text_languages phải là danh sách mã ngôn ngữ (vd 'vi', 'en', 'zh-hant')")
        elif isinstance(lev, list) and T.Field.TEXT_ASSETS.value in lev and not tl:
            # đòn chữ OPT-IN: bật text_assets mà không khai ngôn ngữ máy được viết → control sai (không đoán theo
            # thị trường — một camp có thể chạy nhiều ngôn ngữ, rep_35 §3)
            errs.append(f"{where}: allowed_levers có text_assets nhưng text_languages rỗng")
        if isinstance(lev, list) and T.Field.END_DATE.value in lev:
            errs.append(f"{where}: đòn end_date chỉ có ở camp máy tạo purpose test / thematic (STRUCT_CREATED) — "
                        "control không được khai")
        errs.extend(_camp_v2_errors(k, where, tl if isinstance(tl, list) else [], names, seen_ag, cid))
        if k.get("mode") is not None:
            try:
                T.Mode.parse(k["mode"])
            except Exception:  # noqa: BLE001
                errs.append(f"{where}: mode {k['mode']!r} không hợp lệ")
        errs.extend(_handle_errs(k.get("owner_handle"), f"{where} owner_handle", allow_none=True))
        rep = k.get("replaces", [])
        if not (isinstance(rep, list) and all(T.CAMPAIGN_ID_RE.match(str(x)) for x in rep)):
            errs.append(f"{where}: replaces phải là danh sách campaign_id")
        pre = k.get("pre_autopilot", {})
        if not (isinstance(pre, Mapping) and all(v is None or _is_num(v) for v in pre.values())):
            errs.append(f"{where}: pre_autopilot phải là object số")
    errs.extend(_root_v2_errors(raw, seen_c, set(cell_platform)))
    tiers = raw.get("approver_tiers")
    if not isinstance(tiers, Mapping):
        errs.append("`approver_tiers` phải là object {T1,T2,T3}")
    else:
        for t, hs in tiers.items():
            if str(t).startswith("_"):
                continue
            if t not in _TIER_KEYS:
                errs.append(f"approver_tiers: tier lạ `{t}`")
            errs.extend(_handle_errs(hs, f"approver_tiers.{t}"))
    rec = raw.get("recipients", {})
    if not isinstance(rec, Mapping):
        errs.append("`recipients` phải là object")
    else:
        for r, hs in rec.items():
            if str(r).startswith("_"):
                continue
            if r not in _RECIPIENT_KEYS:
                errs.append(f"recipients: khoá lạ `{r}`")
            errs.extend(_handle_errs(hs, f"recipients.{r}"))
    if raw.get("no_campaign_quality_policy", "T1") not in _QUALITY_POLICIES:
        errs.append(f"no_campaign_quality_policy phải thuộc {list(_QUALITY_POLICIES)}")
    qs = raw.get("quality_sources")
    if qs is not None and not (isinstance(qs, list) and all(isinstance(x, str) for x in qs)):
        errs.append("quality_sources phải là null hoặc danh sách chuỗi")
    se = raw.get("season_events", [])
    if not (isinstance(se, list) and all(isinstance(x, str) and x.strip() for x in se)):
        errs.append("season_events phải là danh sách tên mốc (ten_moc) của config/seasonal_calendar.json")
    bl = raw.get("blackouts", [])
    errs.extend(_window_list_errors(bl, "blackouts"))
    if isinstance(bl, list):
        markets = {c.split("|")[0] for c in cell_platform}
        for i, w in enumerate(bl):
            sc = (w or {}).get("scope", "ALL") if isinstance(w, Mapping) else "ALL"
            if sc != "ALL" and sc not in cell_platform and sc not in markets:
                errs.append(f"blackouts[{i}]: scope `{sc}` không phải ALL / ô / thị trường đã khai")
    # Khối `activation` KHÔNG còn bắt buộc (D5 — kích hoạt chỉ theo dòng CONTROL_ACTIVATE của sổ); khai thì chỉ kiểm
    # định dạng để file cũ không thành lỗi im lặng
    act = raw.get("activation", {})
    if not isinstance(act, Mapping):
        errs.append("`activation` phải là object")
    else:
        for h in _HASH_KEYS:
            v = act.get(h, "")
            if v not in ("", None) and not (isinstance(v, str) and T.SHA256_RE.match(v)):
                errs.append(f"activation.{h} phải rỗng hoặc sha256 hex 64 ký tự")
    return errs


def load_control(code: str, ctx: Optional[T.ProductCtx] = None) -> T.ControlFile:
    """Đọc + kiểm + dựng ControlFile (sha = control_sha). Lỗi → ConfigError."""
    code = _check_code(code)
    if ctx is None:
        ctx = product_ctx(code)
    elif ctx.code != code:
        raise _err(f"ProductCtx của {ctx.code} không dùng được cho {code}")
    raw = load_control_raw(code)
    core = load_product_core(code)
    errs = validate_control(raw, ctx, core=core)
    if errs:
        raise _err(f"[{code}] control file không hợp lệ:\n  - " + "\n  - ".join(errs))
    return _build_control(raw, str(control_path(code)), core=core)


def load_product_core(code: str) -> Any:
    """products/<MÃ>/…/product_core.json qua autopilot_core.product_core.load — KHÔNG BAO GIỜ ném (fail-closed:
    LoadResult.ok=False + lý do → effective_mode tối đa SHADOW, guard ghi chữ từ chối). projects/asa_portfolio đọc ở
    gốc hiện hành (registry.repo_root(): gốc giả của selftest khi chạy thử)."""
    from autopilot_core import product_core as _pc   # noqa: WPS433 — lõi dùng chung, không import engine
    try:
        root: Optional[Path] = Path(_registry().repo_root())
    except Exception:  # noqa: BLE001
        root = None
    try:
        return _pc.load(code, root=root)
    except Exception as e:  # noqa: BLE001 — load() không ném; phòng thủ hai lớp
        return _pc.LoadResult(False, None, [f"nạp product_core lỗi: {type(e).__name__}: {e}"], [],
                              _pc.core_path(code, root), None)


def _build_control(raw: Mapping[str, Any], path: Optional[str], core: Any = None) -> T.ControlFile:
    mode = T.Mode.parse(raw["mode"])
    cells: dict[str, T.Cell] = {}
    for c in raw.get("cells") or []:
        plan = [T.PlanMonth(month=pm["month"], kpi_cpi=float(pm["kpi_cpi"]), monthly_budget=float(pm["monthly_budget"]),
                            daily_budget_ceiling=(None if pm.get("daily_budget_ceiling") is None
                                                  else float(pm["daily_budget_ceiling"])),
                            seasonal_factor=float(pm.get("seasonal_factor", 1.0)))
                for pm in c.get("plan") or []]
        cells[c["cell"]] = T.Cell(
            cell=c["cell"], market=str(c["market"]), platform=T.Platform(c["platform"]),
            objective=str(c.get("objective") or "install"),
            cpi_definition=str(c.get("cpi_definition") or ""), multi_country=bool(c.get("multi_country", False)),
            countries=[str(x) for x in c.get("countries") or []], plan=plan,
            tcpa_floor=None if c.get("tcpa_floor") is None else float(c["tcpa_floor"]),
            pre_autopilot_cpi=None if c.get("pre_autopilot_cpi") is None else float(c["pre_autopilot_cpi"]),
            owner_handle=c.get("owner_handle"),
            min_installs_per_day=(None if c.get("min_installs_per_day") is None
                                  else float(c["min_installs_per_day"])),
            role=str(c.get("role") or "core"), segment=c.get("segment") or None,
            segment_kind=c.get("segment_kind") or None, parent_cell=c.get("parent_cell") or None,
            key_content=tuple(str(x) for x in c.get("key_content") or ()),
            end_after=(str(c["end_after"]) if c.get("end_after") else None), on_end=str(c.get("on_end") or "pause"),
            structure=T.CellStructure(**{kk: (c.get("structure") or {})[kk] for kk in _CELL_STRUCT_KEYS
                                         if kk in (c.get("structure") or {})}))
    camps: dict[str, T.ManagedCampaign] = {}
    for k in raw.get("campaigns") or []:
        camps[str(k["campaign_id"])] = T.ManagedCampaign(
            campaign_id=str(k["campaign_id"]), customer_id=_acct(k["customer_id"]), app_id=str(k["app_id"]),
            cell=str(k["cell"]),
            allowed_levers=[T.Field(x) for x in k.get("allowed_levers", list(T.DEFAULT_LEVERS))],
            text_languages=[str(x).strip().lower() for x in k.get("text_languages") or []],
            mode=T.Mode.parse(k["mode"]) if k.get("mode") is not None else mode,
            owner_handle=k.get("owner_handle"), name_hint=k.get("name_hint"),
            replaces=[str(x) for x in k.get("replaces") or []],
            pre_autopilot={kk: float(v) for kk, v in (k.get("pre_autopilot") or {}).items() if v is not None},
            ad_groups=tuple(T.ad_group_decl_from_dict(ag) for ag in k.get("ad_groups") or []),
            ad_group_plan=tuple({"key_content": [str(x) for x in p.get("key_content") or []],
                                 "language": str(p.get("language") or "").strip().lower()}
                                for p in k.get("ad_group_plan") or []),
            unlisted_ad_groups=str(k.get("unlisted_ad_groups") or "report_only"))
    act = raw.get("activation") or {}
    ab = T.ActivationBlock(**{f: (act.get(f) or ("" if f in _HASH_KEYS else None))
                              for f in ("control_sha", "policy_sha", "engine_sha", "approvers_sha",
                                        "requested_by", "requested_at")},
                           note=str(act.get("note") or ""))
    tiers = {t: ([hs] if isinstance(hs, str) else list(hs)) for t, hs in (raw.get("approver_tiers") or {}).items()
             if not str(t).startswith("_")}
    # approver_tiers HIỆU LỰC = control + người duyệt toàn cục (approval_people.super_approvers của
    # config/autopilot_core.json) gộp vào T3 → G22, run._tier_ok, apply_command (TIEPTUC/KICHHOAT), thư kích hoạt và
    # approvers_sha đều thấy cùng một danh sách. control_sha vẫn băm control NGUYÊN VĂN; khối chung băm ở policy_sha.
    tiers = _PEOPLE.merge_uac_tiers(tiers, _core_people())
    rec = {r: ([hs] if isinstance(hs, str) else list(hs)) for r, hs in (raw.get("recipients") or {}).items()
           if not str(r).startswith("_")}
    return T.ControlFile(
        product=raw["product"], mode=mode, currency=str(raw["currency"]), time_zone=raw.get("time_zone"),
        accounts=[_acct(a.get("customer_id") if isinstance(a, Mapping) else a) for a in raw.get("accounts") or []],
        cells=cells, campaigns=camps, approver_tiers=tiers, recipients=rec,
        no_campaign_quality_policy=str(raw.get("no_campaign_quality_policy", "T1")),
        quality_sources=raw.get("quality_sources"), blackouts=[dict(w) for w in raw.get("blackouts") or []],
        season_events=[str(x).strip() for x in raw.get("season_events") or []],
        activation=ab, sha=control_sha(raw, core_sha=getattr(core, "sha256", None)), path=path,
        product_core=(core.core if core is not None and core.ok else None),
        core_sha=getattr(core, "sha256", None), core_status=getattr(core, "status", None),
        core_reason=("" if core is None or core.ok else (core.reason or "product_core không dùng được")),
        core_warnings=list(getattr(core, "warnings", None) or []),
        value_guard=(copy.deepcopy(dict(raw["value_guard"])) if isinstance(raw.get("value_guard"), Mapping)
                     else (None if raw.get("value_guard") is None else {"_invalid": raw.get("value_guard")})),
        value_guard_errors=_value_guard_control_errors(raw.get("value_guard")),
        approval_nl=(copy.deepcopy(dict(raw["approval_nl"])) if isinstance(raw.get("approval_nl"), Mapping) else None),
        copy_policy=(copy.deepcopy(dict(raw["copy_policy"])) if isinstance(raw.get("copy_policy"), Mapping) else None),
        ignore=[str(x) for x in raw.get("ignore") or []],
        unmanaged_assign={str(k): str(v) for k, v in (raw.get("unmanaged_assign") or {}).items()
                          if not str(k).startswith("_")},
        structure={"create": deep_merge(STRUCTURE_CREATE_DEFAULTS,
                                        _strip_private((raw.get("structure") or {}).get("create") or {}))})


def _value_guard_control_errors(vg: Any) -> list[str]:
    """Lỗi khối `value_guard` của control (autopilot_core.value.validate_cfg). KHÔNG ném: khối sai → tính năng bỏ,
    đường nới bị chặn (value_guard.assess_all), báo cáo vẫn ra — giống product_core thiếu/hỏng."""
    if vg is None:
        return []
    try:
        return [str(e) for e in _CORE_VALUE.validate_cfg(vg)]
    except Exception as e:  # noqa: BLE001 — phòng thủ: đọc lỗi = khối sai
        return [f"không kiểm được value_guard: {type(e).__name__}: {e}"]


def cell_invalid_reasons(control: T.ControlFile, cell: str, month: str) -> list[str]:
    """Lý do ô INVALID (chỉ báo cáo) cho tháng `month`; rỗng = ô hợp lệ."""
    c = control.cells.get(cell)
    if c is None:
        return [f"ô {cell} chưa khai trong control"]
    out = []
    if c.cpi_definition != INSTALL_CPI_DEFINITION:
        out.append(f"ô {cell}: cpi_definition = {c.cpi_definition!r}, engine chỉ hiểu {INSTALL_CPI_DEFINITION}")
    if c.month_plan(month) is None:
        out.append(f"ô {cell}: chưa khai plan (KPI + trần) cho tháng {month}")
    return out


def month_plan(control: T.ControlFile, cell: str, month: str) -> T.PlanMonth:
    """KPI + trần tháng của ô; thiếu tháng → ConfigError (ô INVALID → chỉ báo cáo)."""
    c = control.cells.get(cell)
    if c is None:
        raise _err(f"[{control.product}] ô {cell} chưa khai trong control file")
    pm = c.month_plan(month)
    if pm is None:
        raise _err(f"[{control.product}] ô {cell} chưa khai plan tháng {month} (KPI CPI + ngân sách tháng) → ô "
                   "chỉ ở chế độ báo cáo")
    return pm


# =============================================================================== mã băm kích hoạt (khoá + kiểm toán)
def control_sha(raw: Mapping[str, Any], core_sha: Optional[str] = None) -> str:
    """sha256(canonical_json(raw bỏ khoá 'activation' và mọi khoá bắt đầu bằng '_' ở mọi tầng))."""
    # `core_sha` (sha256 nội dung product_core.json, SPEC v2 §A) có thì băm CHUNG: sửa đặc tính cốt lõi = đổi
    # control_sha = về SHADOW tới khi KICHHOAT lại. Không có file → cách băm cũ (engine đã tự tối đa SHADOW).
    # Camp bật đòn thay chữ (`text_assets`, SPEC v2 §E): băm CHUNG bộ từ brand safety của bộ kiểm chữ
    # (config/brand_safety_lexicon.json) — sửa bộ từ = đổi luật chặn chữ = về SHADOW. Không camp nào bật → cách băm cũ.
    # Cùng điều kiện: băm CHUNG phần config/asa_portfolio.json mà bộ trừ tên đối thủ/app anh em dùng (phản biện v2 A —
    # xoá file hay bỏ một tên đối thủ đổi điều máy được ghi → phải về SHADOW, như bộ từ).
    body = {k: v for k, v in raw.items() if k != "activation"}
    text_on = _text_enabled_raw(raw)
    lex = _lexicon_sha() if text_on else None
    brands = _brand_filter_sha() if text_on else None
    if core_sha or lex:
        doc: dict[str, Any] = {"control": _strip_private(body)}
        if core_sha:
            doc["product_core_sha256"] = str(core_sha)
        if lex:
            doc["brand_safety_lexicon_sha256"] = lex
        if brands:
            doc["brand_filter_sha256"] = brands
        return T.sha256_hex(T.canonical_json(doc))
    return T.sha256_hex(T.canonical_json(_strip_private(body)))


_COPY_WRITE_LEVERS = frozenset({T.Field.TEXT_ASSETS.value, T.Field.AD_GROUP_CREATE.value,
                                T.Field.CAMPAIGN_CLONE.value})


def _text_enabled_raw(raw: Mapping[str, Any]) -> bool:
    """Control cho máy GHI chữ quảng cáo ở bất kỳ đường nào (AGN-INT-1): đòn `text_assets` (thay chữ), đòn tạo ad group
    / nhân bản camp (ad group mới kèm App ad — structure.compose_text + copy_gate, writer chạy copy_gate lần 3), hoặc ô
    bật `structure.allow_create` / `allow_test` (test mở thực thể mới kèm chữ). Khi đó bộ từ brand safety + danh sách
    tên đối thủ / app anh em băm chung vào control_sha — sửa hai file = đổi chữ máy được ghi = về SHADOW (bất biến 4)."""
    for c in raw.get("campaigns") or []:
        if isinstance(c, Mapping) and _COPY_WRITE_LEVERS & {str(x) for x in c.get("allowed_levers") or []}:
            return True
    cells = raw.get("cells") or []
    for cell in (cells.values() if isinstance(cells, Mapping) else cells):
        st = cell.get("structure") if isinstance(cell, Mapping) else None
        if isinstance(st, Mapping) and (st.get("allow_create") is True or st.get("allow_test") is True):
            return True
    return False


def _lexicon_sha() -> str:
    """sha256 bộ từ brand safety ở gốc hiện hành; thiếu/không đọc được → "missing" (vẫn đổi mã băm khi file hiện ra)."""
    try:
        p = Path(_registry().repo_root()) / "config" / "brand_safety_lexicon.json"
        return hashlib.sha256(p.read_bytes()).hexdigest()
    except Exception:  # noqa: BLE001
        return "missing"


BRAND_FILTER_KEYS = ("rival_brand_terms", "sibling_brand_aliases", "owner_brand_aliases")


def _brand_filter_sha() -> str:
    """sha256 các khoá của config/asa_portfolio.json mà product_core.BrandFilter đọc (tên đối thủ, app anh em, brand
    chủ) ở gốc hiện hành; thiếu/không đọc được → "missing". Khoá khác của file đổi KHÔNG làm đổi mã băm."""
    try:
        p = Path(_registry().repo_root()) / "config" / "asa_portfolio.json"
        raw = json.loads(p.read_text(encoding="utf-8-sig"))
        if not isinstance(raw, Mapping):
            return "invalid"
        return T.sha256_hex(T.canonical_json({k: raw.get(k) for k in BRAND_FILTER_KEYS}))
    except FileNotFoundError:
        return "missing"
    except Exception:  # noqa: BLE001
        return "invalid"


def engine_files() -> list[Path]:
    """Danh sách file mã tính vào engine_sha (đã sắp xếp)."""
    out = [p for p in PKG_DIR.rglob("*.py")
           if "_selftests" not in p.relative_to(PKG_DIR).parts and "__pycache__" not in p.parts
           and p.name != "fakes.py"]
    writer = CODE_ROOT / T.WRITER_SCRIPT_REL
    if not writer.exists():
        raise _err(f"Thiếu {T.WRITER_SCRIPT_REL} — không tính được engine_sha")
    out.append(writer)
    # Writer đọc chìa Google Ads qua scripts/google_ads_creds.py (hai lớp commit + local) → đổi cách ghép chìa = đổi writer
    creds = CODE_ROOT / "scripts" / "google_ads_creds.py"
    if not creds.exists():
        raise _err("Thiếu scripts/google_ads_creds.py — không tính được engine_sha")
    out.append(creds)
    # Bộ lọc dòng lệnh duyệt: approvals.parse_commands_detailed bỏ mọi dòng send_email.is_approval_line trả False
    # trước khi parse → đổi ngữ pháp ở đó = đổi engine (bất biến 4: về SHADOW)
    gate = CODE_ROOT / "scripts" / "send_email.py"
    if not gate.exists():
        raise _err("Thiếu scripts/send_email.py — không tính được engine_sha")
    out.append(gate)
    # Hộp thư bot nội bộ (IMAP/SMTP): autopilot_core.imapbox đọc / gửi qua scripts/mail_imap.py (kết nối, tìm, dựng thư gửi) →
    # đổi nó = đổi đường nhận lệnh + đường gửi thư của engine. Chưa có file (bản cũ) thì bỏ qua — chỉ tính khi có.
    mail_imap = CODE_ROOT / "scripts" / "mail_imap.py"
    if mail_imap.exists():
        out.append(mail_imap)
    # Lõi dùng chung với ASA Autopilot (scripts/autopilot_core/): sửa lõi = đổi engine_sha của cả hai engine
    out.extend(p for p in (CODE_ROOT / "scripts" / "autopilot_core").glob("*.py") if "selftest" not in p.name)
    # autopilot_core.value đọc chi phí chung theo thị trường qua lib/overhead.py (cost_basis ads_plus_market_overhead)
    # → đổi cách đọc/chia = đổi k_m và trần chi → phải về SHADOW
    oh = CODE_ROOT / "scripts" / "lib" / "overhead.py"
    if not oh.exists():
        raise _err("Thiếu scripts/lib/overhead.py — không tính được engine_sha")
    out.append(oh)
    return sorted(set(out), key=lambda p: p.resolve().as_posix())


def engine_sha(paths: Optional[Iterable[Path]] = None) -> str:
    """sha256 của danh sách (đường dẫn tương đối, sha256 nội dung) mọi *.py trong gói uac_autopilot
    (TRỪ _selftests/ và fakes.py) + scripts/google_ads_update.py + scripts/send_email.py (bộ lọc dòng lệnh duyệt)
    + scripts/autopilot_core/*.py. Tính theo vị trí MÃ (Path(__file__)),
    không theo repo_root() — gốc giả của selftest không đổi mã băm engine. Xuống dòng CRLF → LF trước khi
    băm (checkout Windows/Mac cho cùng mã băm)."""
    files = list(paths) if paths is not None else engine_files()
    items = []
    for p in sorted({Path(x).resolve() for x in files}, key=lambda q: q.as_posix()):
        try:
            rel = p.relative_to(CODE_ROOT.resolve()).as_posix()
        except ValueError:
            rel = p.name
        data = p.read_bytes().replace(b"\r\n", b"\n")
        items.append([rel, hashlib.sha256(data).hexdigest()])
    items.sort()
    return T.sha256_hex(T.canonical_json(items))


def authority_limits(directory: Optional[T.ApproversDirectory]) -> dict[str, Any]:
    """Phần QUYỀN của danh bạ người duyệt trên máy: {handle: {max_tier, products}} — KHÔNG email, KHÔNG allowed_domains
    (đổi địa chỉ ≠ đổi người duyệt; D5/D6). None → {}."""
    if directory is None:
        return {}
    origin = getattr(directory, "origin", None) or {}
    # người CHỈ có trong danh bạ chung (MUST-1): bậc suy từ control + super_approvers — đã nằm trong approvers_lock;
    # không băm lại (máy có / không có danh bạ cục bộ cho CÙNG mã khoá khi cùng quyền)
    return {str(h): {"max_tier": T.ActionClass(e.max_tier).value,
                     "products": sorted({str(x).upper() for x in e.products or []})}
            for h, e in sorted((directory.approvers or {}).items()) if origin.get(h) != "shared"}


def approvers_sha(control: T.ControlFile, directory: Optional[T.ApproversDirectory], *,
                  super_approvers: Optional[Iterable[str]] = None) -> str:
    """Mã KHOÁ người duyệt (D5) = autopilot_core.activation.approvers_lock(bậc HIỆU LỰC của control — đã gộp
    approval_people.super_approvers vào T3 lúc nạp —, super_approvers, quyền theo người của danh bạ máy
    (authority_limits)). KHÔNG gồm email / allowed_domains / always_cc / danh tính máy: cùng người + cùng quyền trên hai
    máy cho CÙNG mã (kích hoạt đi theo sản phẩm khi đổi máy — sổ nhập lại, D4). `super_approvers` None → đọc khối
    approval_people của config/autopilot_core.json (gốc giả của selftest: không có → [])."""
    sup = (list(super_approvers) if super_approvers is not None
           else list((_core_people() or {}).get("super_approvers") or []))
    # MAIL-ACTIVATION-5: product= → chỉ quyền của người duyệt được SẢN PHẨM NÀY vào mã (sửa người duyệt sản phẩm khác
    # trong danh bạ cục bộ không làm lệch khoá kích hoạt sản phẩm này)
    return _ACT.approvers_lock(control.approver_tiers, sup, limits=authority_limits(directory) or None,
                               product=getattr(control, "product", None) or None)


def computed_hashes(control: T.ControlFile, policy: T.PolicyBundle,
                    directory: Optional[T.ApproversDirectory]) -> dict[str, str]:
    """{'control_sha','policy_sha','engine_sha','approvers_sha'} — đủ 4 mã để GHI SỔ (kiểm toán); khoá chỉ LOCK_KEYS."""
    return {"control_sha": control.sha, "policy_sha": policy.sha or policy_sha(policy), "engine_sha": engine_sha(),
            "approvers_sha": approvers_sha(control, directory)}


def lock_hashes(hashes: Optional[Mapping[str, Any]]) -> dict[str, str]:
    """Phần KHOÁ (LOCK_KEYS) của một bộ mã — phạm vi mã KICHHOAT, so khớp đề nghị/kích hoạt."""
    h = dict(hashes or {})
    return {k: str(h.get(k) or "") for k in LOCK_KEYS}


def activation_drift(activation: Optional[T.Activation]) -> dict[str, tuple[str, str]]:
    """{mã KIỂM TOÁN: (lúc kích hoạt, nay)} đã đổi so với dòng CONTROL_ACTIVATE cuối (engine_sha / policy_sha) — chỉ để
    ghi ENGINE_UPDATE / POLICY_UPDATE + báo cáo; KHÔNG đổi trạng thái kích hoạt. Chưa kích hoạt → {}."""
    if activation is None or not activation.ledger:
        return {}
    return {k: (str(a or ""), str(b or "")) for k, (a, b) in
            _ACT.audit_drift(activation.ledger, activation.computed or {}, AUDIT_KEYS).items()}


def activation_status(control: T.ControlFile, policy: T.PolicyBundle, directory: Optional[T.ApproversDirectory],
                      ledger: T.LedgerState) -> T.Activation:
    """D5: ACTIVE ⇔ dòng CONTROL_ACTIVATE cuối của sổ khớp mã KHOÁ tính lúc chạy (LOCK_KEYS = control_sha +
    approvers_sha). engine_sha / policy_sha lệch KHÔNG đổi trạng thái (activation_drift — kiểm toán). Khối `activation`
    của control không còn bắt buộc: `declared` chỉ để hiển thị. Không có danh bạ người duyệt trên máy (không xác minh
    được người duyệt) hoặc chuỗi sổ hỏng → UNVERIFIABLE. Chưa có dòng CONTROL_ACTIVATE → NOT_ACTIVATED. Không cờ nào bỏ
    qua."""
    computed = computed_hashes(control, policy, directory)
    declared = {h: str(getattr(control.activation, h) or "") for h in _HASH_KEYS}
    led = dict(ledger.activation) if ledger.activation else None
    st = T.ActivationStatus
    if directory is None:
        return T.Activation(st.UNVERIFIABLE, computed, declared, led, mismatched=["approvers_directory"])
    if not ledger.chain_ok:
        return T.Activation(st.UNVERIFIABLE, computed, declared, led, mismatched=["ledger_chain"])
    if led is None:
        return T.Activation(st.NOT_ACTIVATED, computed, declared, None, mismatched=[])
    mism = _ACT.lock_mismatch(led, computed, LOCK_KEYS)
    status = st.HASH_MISMATCH if mism else st.ACTIVE
    return T.Activation(status, computed, declared, led, mismatched=list(mism),
                        activated_at=ledger.activated_at, activated_by=ledger.activated_by)


def kill_state(code: str, control: T.ControlFile, policy: T.PolicyBundle, ledger: T.LedgerState,
               labels: Optional[Mapping[str, list[str]]] = None) -> T.KillState:
    """G01 nguồn: global.kill_switch · control mode=OFF · KILL trong sổ (chưa RESUME) · nhãn claude-hold.

    `labels` = {campaign_id: [nhãn]} của CHÍNH các camp đang xét (người gọi truyền đúng camp mình hỏi);
    camp mang `claude-hold` → KillState(active, scope='campaign:<id>', source='label'). Gọi cấp sản phẩm thì để
    labels=None."""
    if policy.global_.get("kill_switch") is not False:
        return T.KillState(True, "ALL", None, "global", (policy.global_.get("kill_reason_core") or
                                                        "global.kill_switch trong config/uac_autopilot.json đang bật")
                           if policy.global_.get("kill_switch") is True else
                           "global.kill_switch không đọc được (đọc lỗi = dừng)", "global")
    if T.Mode.parse(control.mode) is T.Mode.OFF:
        return T.KillState(True, code, None, "control", "control file đặt mode = OFF", "control_off")
    if ledger.kill and ledger.kill.active:
        return ledger.kill
    for cid, labs in sorted((labels or {}).items()):
        if any(str(x).strip().lower() == HOLD_LABEL for x in labs or []):
            return T.KillState(True, f"campaign:{cid}", None, "label", f"camp {cid} mang nhãn {HOLD_LABEL}", "label")
    return T.KillState(False, "", None, None, "", "")


def effective_mode(control: T.ControlFile, activation: T.Activation, kill: T.KillState, *, is_runner: bool,
                   campaign_id: Optional[str] = None) -> T.Mode:
    """min(control.mode, camp.mode) ; chưa ACTIVE hoặc máy KHÔNG giữ khoá (GG, sản phẩm) → tối đa SHADOW ; kill → OFF.
    `is_runner` (tên tham số cũ) = máy giữ khoá sản phẩm (holds_claim) — không còn runner cố định (D3).
    Camp không khai trong control → OFF (vô hình với mọi đường ghi)."""
    if kill and kill.active:
        scope = str(kill.scope or "")
        if not scope.startswith("campaign:") or (campaign_id is not None and scope == f"campaign:{campaign_id}"):
            return T.Mode.OFF
    modes = [T.Mode.parse(control.mode)]
    if campaign_id is not None:
        camp = control.campaigns.get(str(campaign_id))
        if camp is None:
            return T.Mode.OFF
        modes.append(T.Mode.parse(camp.mode))
    cap = T.Mode.AUTO if (activation.status is T.ActivationStatus.ACTIVE and is_runner) else T.Mode.SHADOW
    if not getattr(control, "time_zone", None):
        cap = T.Mode.SHADOW     # thiếu múi giờ tài khoản: không có "ngày tài khoản" cho bộ đếm/guard → không ghi
    if getattr(control, "core_reason", ""):
        cap = T.Mode.SHADOW     # product_core thiếu/hỏng/sai (SPEC v2 §A): chỉ đề xuất, lý do ở báo cáo
    return T.mode_min(*modes, cap)


# =============================================================================== khoá HMAC của máy
def secrets_dir(ensure: bool = False) -> Path:
    """registry.repo_root() / .secrets / uac-autopilot."""
    p = _registry().repo_root().joinpath(*T.SECRETS_PARTS)
    if ensure:
        p.mkdir(parents=True, exist_ok=True)
    return p


def load_secret_key(name: str, *, create: bool = False) -> bytes:
    """Khoá HMAC `<name>-hmac.key` (hex) — name ∈ types.SECRET_KEY_NAMES. Thiếu + create=False → ConfigError.
    create=True: `install --yes` tự sinh trên MỌI máy (lần cài đầu, sau khi nhận khoá sản phẩm), quyền đọc hạn chế.
    Khoá là của MÁY (toàn vẹn sổ / phiếu / giấy phép), không phải quyền ghi quảng cáo; không bao giờ in nội dung."""
    if name not in T.SECRET_KEY_NAMES:
        raise _err(f"Tên khoá lạ `{name}` — chỉ nhận {list(T.SECRET_KEY_NAMES)}")
    path = secrets_dir() / f"{name}-hmac.key"
    if not path.exists():
        if not create:
            raise _err(f"Thiếu khoá `{name}` của máy — máy chưa cài UAC Autopilot (`install --yes` tự sinh); "
                       "tới lúc đó chỉ chạy chế độ báo cáo")
        secrets_dir(ensure=True)
        key = _secrets.token_bytes(32)
        fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(key.hex())
        return key
    try:
        key = bytes.fromhex(path.read_text(encoding="utf-8").strip())
    except ValueError as e:
        raise _err(f"Khoá `{name}` hỏng (không phải hex)") from e
    if len(key) < _MIN_KEY_BYTES:
        raise _err(f"Khoá `{name}` quá ngắn (< {_MIN_KEY_BYTES} byte)")
    return key


def load_approvers() -> Optional[T.ApproversDirectory]:
    """Danh bạ người duyệt trên máy (.secrets/uac-autopilot/approvers.json); không có → None (không xác minh được
    người duyệt → kích hoạt UNVERIFIABLE, chỉ báo cáo). Có mà hỏng → ConfigError."""
    path = secrets_dir() / T.APPROVERS_FILE
    if not path.exists():
        return None
    raw = _read_json(path, "danh bạ người duyệt của máy")
    errs: list[str] = []
    doms = raw.get("allowed_domains") if isinstance(raw, Mapping) else None
    if not (isinstance(doms, list) and doms and all(isinstance(d, str) and "." in d for d in doms)):
        errs.append("allowed_domains phải là danh sách domain")
    entries: dict[str, T.ApproverEntry] = {}
    appr = raw.get("approvers") if isinstance(raw, Mapping) else None
    if not isinstance(appr, Mapping):
        errs.append("approvers phải là object handle → {emails, max_tier, products}")
        appr = {}
    for h, e in appr.items():
        if not T.HANDLE_RE.match(str(h)):
            errs.append(f"handle `{h}` sai dạng")
            continue
        if not isinstance(e, Mapping):
            errs.append(f"{h}: phải là object")
            continue
        emails = e.get("emails")
        if not (isinstance(emails, list) and emails and all(isinstance(x, str) and "@" in x for x in emails)):
            errs.append(f"{h}: emails phải là danh sách địa chỉ")
        if e.get("max_tier") not in _TIER_KEYS:
            errs.append(f"{h}: max_tier phải thuộc {list(_TIER_KEYS)}")
        prods = e.get("products")
        if not (isinstance(prods, list) and prods and all(isinstance(x, str) for x in prods)):
            errs.append(f"{h}: products phải là danh sách mã sản phẩm hoặc [\"ALL\"]")
        if not errs:
            entries[str(h)] = T.ApproverEntry(handle=str(h), emails=[str(x).strip().lower() for x in emails],
                                              max_tier=T.ActionClass(e["max_tier"]), products=[str(x) for x in prods])
    if errs:
        raise _err("Danh bạ người duyệt của máy không hợp lệ:\n  - " + "\n  - ".join(errs))
    return T.ApproversDirectory(allowed_domains=[d.strip().lower() for d in doms], approvers=entries,
                                sha=T.sha256_hex(T.canonical_json(raw)), origin={h: "local" for h in entries})


def company_domains(policy: Optional[T.PolicyBundle]) -> list[str]:
    """Domain công ty (policy `approval.company_domains`) — allowed_domains của danh bạ hợp nhất khi máy KHÔNG có danh
    bạ cục bộ (máy mới). Không khai → [] (chỉ địa chỉ ghi tên trong danh bạ chung được nhận)."""
    raw = policy.get("approval.company_domains") if policy is not None else None
    if not isinstance(raw, list):
        return []
    return sorted({str(d).strip().lower().lstrip("@") for d in raw if isinstance(d, str) and "." in d})


def _control_best_tier(control: Optional[T.ControlFile], handle: str) -> Optional[T.ActionClass]:
    best: Optional[T.ActionClass] = None
    for tier, hs in ((control.approver_tiers or {}) if control is not None else {}).items():
        try:
            t = T.ActionClass(tier)
        except ValueError:
            continue
        if t in T.TIER_RANK and handle in (hs or []) and (best is None or T.TIER_RANK[t] > T.TIER_RANK[best]):
            best = t
    return best


def load_unified_approvers(code: str, control: Optional[T.ControlFile] = None, *,
                           policy: Optional[T.PolicyBundle] = None, local: Any = "load",
                           root: Optional[Path] = None) -> Optional[T.ApproversDirectory]:
    """Danh bạ HỢP NHẤT (MUST-1, 15/11/2026) cho MỌI việc của phiên — xác thực người gửi lệnh, người nhận thư, preflight.

    = danh bạ cục bộ `.secrets/uac-autopilot/approvers.json` (load_approvers; `local` tiêm được, "load" = đọc file)
      ∪ danh bạ chung config/autopilot_people.json (autopilot_core.people). Email của một handle = GỘP hai nguồn
      (cục bộ trước, bỏ trùng) — người có 2 địa chỉ ở file chung luôn có đủ 2 dù danh bạ cục bộ chỉ ghi 1.
    Bậc: người có trong danh bạ cục bộ giữ max_tier/products cục bộ (trần riêng của máy, như cũ); người CHỈ có ở file
    chung → bậc HIỆU LỰC trong control (approver_tiers đã gộp approval_people.super_approvers vào T3): super_approvers =
    T3 + ["ALL"], có bậc trong control = bậc đó + [MÃ], không có bậc = chỉ để nhận thư (products [] — không duyệt được).
    apply_command vẫn đòi thêm bậc trong control cho mọi lệnh trừ DUNG.
    allowed_domains = của danh bạ cục bộ; máy không có danh bạ cục bộ → policy approval.company_domains.
    Không có cả hai nguồn → None (như trước: kích hoạt UNVERIFIABLE, chỉ báo cáo). Danh bạ cục bộ hỏng → ConfigError."""
    loc = load_approvers() if isinstance(local, str) and local == "load" else local
    rt = Path(root) if root is not None else _claims_root()
    try:
        shared, _errs = _PEOPLE.load_shared_directory(rt)
    except Exception:  # noqa: BLE001 — file chung đọc lỗi: chỉ danh bạ cục bộ (preflight báo lỗi file chung)
        shared = {}
    try:
        merged = _PEOPLE.load_directory(rt, local_raw=(
            {"approvers": {h: {"emails": list(e.emails or [])} for h, e in (loc.approvers or {}).items()}}
            if loc is not None else None))
        merged_emails = dict(getattr(merged, "emails", {}) or {})
    except Exception:  # noqa: BLE001
        merged_emails = {}
    if loc is None and not shared:
        return None

    def _union(*lists: Iterable[str]) -> list[str]:
        out: list[str] = []
        for xs in lists:
            for e in xs or []:
                e = str(e or "").strip().lower()
                if e and e not in out:
                    out.append(e)
        return out

    sup = set((approval_people(policy) if policy is not None else (_core_people() or {})).get("super_approvers")
              or [])
    entries: dict[str, T.ApproverEntry] = {}
    origin: dict[str, str] = {}
    for h, e in ((loc.approvers or {}) if loc is not None else {}).items():
        entries[h] = T.ApproverEntry(handle=h, emails=_union(e.emails, merged_emails.get(h), shared.get(h)),
                                     max_tier=e.max_tier, products=list(e.products or []))
        origin[h] = "local"
    cc = str(code or "").strip().upper()
    for h, es in sorted(shared.items()):
        if h in entries or not es:
            continue
        if h in sup:
            tier, prods = T.ActionClass.T3, ["ALL"]
        else:
            ct = _control_best_tier(control, h)
            tier, prods = (ct, [cc]) if ct is not None else (T.ActionClass.T1, [])
        entries[h] = T.ApproverEntry(handle=h, emails=_union(es, merged_emails.get(h)), max_tier=tier,
                                     products=prods)
        origin[h] = "shared"
    doms = list(loc.allowed_domains) if loc is not None else company_domains(policy)
    sha = (loc.sha if loc is not None and not any(v == "shared" for v in origin.values()) else
           T.sha256_hex(T.canonical_json({"local": loc.sha if loc is not None else "",
                                          "shared": {h: entries[h].emails for h in sorted(entries)}})))
    return T.ApproversDirectory(allowed_domains=doms, approvers=entries, sha=sha, origin=origin)


# =============================================================================== lịch đóng băng
def _zone(name: str):
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo(name)
    except Exception as e:  # noqa: BLE001
        raise _err(f"Múi giờ `{name}` không hợp lệ (IANA, vd Etc/GMT-7)") from e


def freeze_windows(control: T.ControlFile, policy: T.PolicyBundle, start: date, end: date) -> list[T.FreezeWindow]:
    """global.freeze_windows + control.blackouts + config/seasonal_calendar.json (thị trường của các ô,
    loai_moc ∈ global.freeze_calendar_kinds, trang_thai 'đã công bố', ± global.season_window_days).
    Chỉ trả cửa sổ giao với [start, end]. global/blackout chặn MỌI lệnh (trừ khi khai `increase_only: true`);
    lịch mùa vụ chỉ chặn tăng + hoàn làm tăng chi."""
    out: list[T.FreezeWindow] = []

    def add(a: date, b: date, scope: str, why: str, inc_only: bool) -> None:
        if a <= end and b >= start:
            out.append(T.FreezeWindow(start=a, end=b, scope=scope, why=why, blocks_increase_only=inc_only))

    for src, items in (("global", policy.global_.get("freeze_windows") or []), ("blackout", control.blackouts or [])):
        for w in items:
            add(date.fromisoformat(str(w["from"])), date.fromisoformat(str(w["to"])), str(w.get("scope") or "ALL"),
                f"{'Đóng băng chung' if src == 'global' else 'Blackout của sản phẩm'}: {w.get('why', '')}".strip(),
                bool(w.get("increase_only", False)))
    kinds = set(policy.global_.get("freeze_calendar_kinds") or [])
    # Lịch theo THỊ TRƯỜNG không gắn ngành: chỉ loại mốc chung (vd ngày lễ) áp cho mọi sản phẩm; mốc riêng ngành
    # (kỳ thi…) chỉ tính khi control của sản phẩm khai đúng tên mốc trong `season_events` — không mượn lịch ngành khác
    shared = set(policy.global_.get("freeze_calendar_shared_kinds") or [])
    own = {str(x).strip() for x in (getattr(control, "season_events", None) or [])}
    pad = timedelta(days=int(policy.global_.get("season_window_days") or 0))
    markets = sorted({c.market for c in control.cells.values()})
    if kinds and markets:
        cal = _read_json(_registry().repo_root() / "config" / SEASONAL_FILE, f"config/{SEASONAL_FILE}")
        per_market = cal.get("markets") if isinstance(cal, Mapping) else None
        if not isinstance(per_market, Mapping):
            raise _err(f"config/{SEASONAL_FILE} thiếu khối `markets`")
        for mk in markets:
            for ev in per_market.get(mk) or []:
                if not isinstance(ev, Mapping) or ev.get("loai_moc") not in kinds:
                    continue
                if not str(ev.get("trang_thai") or "").startswith(_SEASON_PUBLISHED):
                    continue
                if ev.get("loai_moc") not in shared and str(ev.get("ten_moc") or "").strip() not in own:
                    continue
                try:
                    a = date.fromisoformat(str(ev["ngay_bat_dau"]))
                    b = date.fromisoformat(str(ev.get("ngay_ket_thuc") or ev["ngay_bat_dau"]))
                except (KeyError, ValueError):
                    # mốc ĐÃ CÔNG BỐ áp cho sản phẩm mà ngày đọc lỗi = đọc lỗi → từ chối (không âm thầm bỏ đóng băng)
                    raise _err(f"config/{SEASONAL_FILE}: mốc `{ev.get('ten_moc')}` ({mk}) có ngày không đọc được "
                               f"({ev.get('ngay_bat_dau')!r} → {ev.get('ngay_ket_thuc')!r})") from None
                if (b - a).days > SEASON_MAX_EVENT_DAYS:
                    continue        # dải nhiều tháng là GHI CHÚ khung lịch, không phải mốc có ngày → không đóng băng
                add(a - pad, b + pad, mk, f"Lịch mùa vụ {mk}: {ev.get('ten_moc', '')}".strip(), True)
    out.sort(key=lambda w: (w.start, w.end, w.scope, w.why))
    return out


__all__ = [n for n in dir() if not n.startswith("_") and n not in (
    "annotations", "copy", "hashlib", "json", "math", "os", "re", "sys", "date", "datetime", "timedelta",
    "Path", "Any", "Iterable", "Mapping", "Optional", "T")]
