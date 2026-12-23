"""config — gộp policy + control + kích hoạt thành model.Bundle cho một sản phẩm.

- load_policy(code): gộp sâu policy["_default"] với khối policy[code] (nếu có) + "global".
  Khối sản phẩm CHỈ ĐƯỢC SIẾT (trần nhỏ hơn, bước nhỏ hơn, ngưỡng chặt hơn); nới hoặc khoá lạ → ConfigError.
  Truyền `tuned` (memory.tuned) → áp sau khi gộp, KẸP trong dải policy.tuning (không bao giờ ra ngoài dải).
- load_control(code): control file 2 con số (KPI CPI + ngân sách tháng) + phạm vi; thiếu/sai → ConfigError.
  v2 (SPEC v3 §C.3, check_control_v2): `campaigns[]` khai loại / mixed / ad_groups[].type_override, `type_inference`,
  khối `structure` (opt-in theo thị trường, khuôn 5 nhóm, allow_test). Đọc qua campaign_decls / structure_markets /
  template_for / competitor_markets / allow_test; ADVANTAGE đối chiếu keyword bảo vệ (check_control_core, load_bundle).
- load_bundle(code, now, ledger_state): định danh qua registry; mode OFF khi bị dừng, LIVE khi mã KHOÁ (control +
  approvers — activation.LOCK_KEYS, D5 14/11/2026) khớp dòng ACTIVATE, còn lại SHADOW (ledger_state None → tối đa SHADOW).
  Mã policy + engine vẫn tính và ghi sổ (KIỂM TOÁN) nhưng KHÔNG thuộc khoá: code/policy mới kéo về là chạy ngay lượt
  kế (run.py ghi ENGINE_UPDATE / POLICY_UPDATE + tự kiểm SELFCHECK). Danh tính máy KHÔNG vào mã băm nào (D3).
  Tiêm vào policy.global (sau khi băm, không đổi mã): `bot_user_ids` HIỆU LỰC (policy ∪ cache /me chìa ghi máy này ∪
  bot máy giữ khoá trước — dòng IMPORT của sổ), `handover` (bàn giao sổ, handover.import_info), `org_write_cap` +
  `max_writes_per_org_day` / `api_quota_reserve_for_safety` đã CHIA theo số máy đang giữ khoá ASA cùng org (D7).
- engine_paths(): file mã engine được băm (mã KIỂM TOÁN — đổi code KHÔNG còn bắt KICHHOAT lại, D5).
- write_path_state(code) (G05, D5): file "đường ghi" đang sửa dở / chưa theo dõi (mã engine + writer + cấu hình
  autopilot + control/core của sản phẩm) → lượt đó CHỈ lệnh giảm/phanh/DUNG; docs/dữ liệu/báo cáo không tính.
- product_core (products/<MÃ>/product-info/ua-campaign-specs/product_core.json, autopilot_core.product_core): nạp vào
  Bundle.core và BĂM CHUNG với control (mã băm "control" = sha256(control ‖ product_core)) — sửa đặc tính cốt lõi =
  về SHADOW, KICHHOAT lại. Thiếu/sai file → KHÔNG ConfigError (báo cáo SHADOW vẫn chạy): Bundle.core = None,
  core_reason nêu lý do, mode tối đa SHADOW; guard G31 chặn mọi lệnh gỡ/giảm từ khoá.
- Mã băm "control" còn gồm khai báo phân loại camp (classification_sha: campaign_taxonomy của sản phẩm + brand_tokens)
  và alias brand (brand_filter_sha); control.campaign_types (người sửa loại camp theo id) nằm sẵn trong file control.
- Người duyệt / người nhận TOÀN CỤC (khối approval_people của config/autopilot_core.json, autopilot_core.people):
  super_approvers gộp vào control.approvers.owner lúc nạp control (bậc cao nhất — duyệt được mọi mục LEADER/OWNER, kể
  cả KICHHOAT và nâng KPI) và thuộc mã KHOÁ "approvers" (activation.approvers_lock: bậc người duyệt hiệu lực +
  super_approvers + QUYỀN theo người của danh bạ cục bộ — KHÔNG email, KHÔNG always_cc). Cả khối vẫn ghép vào mã
  "policy" (kiểm toán: đổi always_cc áp ngay, không về SHADOW). Handle trong control (approvers, report_recipients,
  recipients {to, cc}) sai dạng → ConfigError (không âm thầm rơi người nhận).

Không mã sản phẩm, orgId, adamId, KPI, tên người nào nằm trong file này."""
from __future__ import annotations

import copy
import json
import os
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import paths  # noqa: E402

_PKG = Path(__file__).resolve().parent

# ----------------------------------------------------------------------------------------------- luật "chỉ siết"
# Chế độ so sánh giá trị khối sản phẩm (new) với _default (old):
#   le      new ≤ old               ge      new ≥ old
#   abs_le  cùng dấu và |new| ≤ |old| (bước)
#   true    bool: không được tắt khi mặc định bật
#   range_in  [lo, hi] mới nằm trong [lo, hi] cũ (dải tuning, khung giờ)
#   subset  danh sách mới ⊂ danh sách cũ
#   off_ok  bool: chỉ được TẮT (False) hoặc giữ nguyên
#   eq      không được đổi (mặc định cho mọi khoá chưa khai — fail-closed)
TIGHTEN: dict[str, str] = {
    "budget.auto_ceiling_pct": "le", "budget.leader_ceiling_pct": "le", "budget.owner_ceiling_pct": "le",
    "budget.self_overspend_requires.marginal_cpi_max_x_kpi": "le",
    "budget.self_overspend_requires.month_cpi_after_max_x_kpi": "le",
    "budget.self_overspend_requires.quality_not": "superset",
    "budget.cpi_buffer_x_kpi": "le", "budget.pacing_cut_over_pct": "le", "budget.pacing_push_under_pct": "le",
    "budget.approval_ttl_hours": "le",
    "allocation.min_installs_cell_for_marginal": "ge",
    "allocation.cell_kpi_floor_x_kpi": "le", "allocation.cell_kpi_cap_x_kpi": "le",
    "integrity.require_coverage_ok": "true", "integrity.snapshot_max_age_days": "le",
    "integrity.change_history_max_lag_days": "le",
    "integrity.user_ads_max_gap": "le",
    "quality.schedule.cohort_mature_days": "ge", "quality.schedule.gate_due_days": "le",
    "quality.min_new_users": "ge", "quality.amber.rel": "ge", "quality.amber.abs_pp": "le", "quality.amber.z": "ge",
    "quality.red.rel": "ge", "quality.red.z": "ge", "quality.red_reverts_ups_days": "ge",
    "rules.R1_brake.spend_x_kpi_cell": "le", "rules.R1_brake.min_taps": "le",
    "rules.R1_brake.campaign_zero_install_budget_x_kpi": "le",
    "rules.R3_repair.cpi_x_kpi_cell": "le", "rules.R3_repair.hard_cpi_x_kpi_cell": "le",
    "rules.R3_repair.step": "abs_le", "rules.R3_repair.hard_step": "abs_le",
    "rules.R4_headroom.min_bid_over_cpt": "le",
    "rules.R5_scale.share_max": "le", "rules.R5_scale.cpi7_x_kpi_cell": "le", "rules.R5_scale.bid_step": "abs_le",
    "rules.R5_scale.budget_step": "abs_le", "rules.R5_scale.budget_capped_days": "ge",
    "rules.R5_scale.cell_cpi_x_kpi": "le", "rules.R5_scale.post_check_days": "le",
    "rules.R5_scale.revert_full_marginal_x_kpi": "le", "rules.R5_scale.revert_half_marginal_x_kpi": "le",
    "rules.R6_squeeze.step": "abs_le", "rules.R6_squeeze.every_days": "ge",
    "rules.R6_squeeze.min_installs_14d": "ge",
    "rules.R7_pacing.cut_step": "eq",
    "rules.oscillation.no_reverse_days": "ge", "rules.oscillation.max_bid_changes_14d": "le",
    "rules.oscillation.avoid_reverted_level_days": "ge",
    "structure.experiment_budget_pct": "le", "structure.new_thing_eval_days": "le",
    "structure.new_thing_kill.spend_x_kpi": "le", "structure.new_thing_kill.cpi_x_kpi": "le",
    "structure.harvest.min_installs_28d": "ge", "structure.harvest.cpi_x_kpi_target": "le",
    "structure.harvest.max_per_day": "le", "structure.harvest.max_new_adgroups_per_day": "le",
    "structure.harvest.start_bid_x_cpt": "le", "structure.harvest.start_bid_max_x_bidcap": "le",
    "structure.negative.max_per_day": "le",
    "structure.match_type.max_per_day": "le", "structure.search_match.max_per_day": "le",
    "structure.new_campaign.max_per_week": "le", "structure.new_campaign.start_daily_budget_pct_month": "le",
    "structure.pause_loser.max_per_day": "le", "structure.cpp.max_per_day": "le",
    "structure.audience.max_per_week": "le", "structure.reenable_after_days": "ge",
    "rate.max_changes_per_entity_day": "le", "rate.max_numeric_per_product_day": "le",
    "magnitude.bid_min_x_cpt28": "ge", "magnitude.bid_max_x_cpt28": "le",
    "magnitude.budget_min_x_avg": "ge", "magnitude.budget_max_x_avg": "le",
    "watch.min_installs": "ge", "watch.keep_max_cpi_delta": "le", "watch.revert_min_cpi_delta": "le",
    "schedule.up_hours_local": "range_in", "schedule.up_weekdays": "subset",
    "schedule.seasonal_freeze_blocks_up": "true",
    "structure.pause_loser.max_cell_spend_share_28d": "le",
    # KPI không khả thi (feasible.py). "Siết" = KHÔNG nới an toàn tiền: thị trường INFEASIBLE / dưới sàn là lúc máy
    # NGỪNG sửa CPI (giữ ở sàn), nên khối sản phẩm chỉ được làm kết luận "không khả thi" KHÓ hơn (min_days,
    # min_tighten_steps, gap_tol lớn hơn), chống đốt tiền NHẠY hơn (hard_max nhỏ hơn, burn_vs_market nhỏ hơn) và
    # không được nâng sàn volume (sàn riêng thị trường khai ở control.feasibility.min_installs_per_day — có người
    # khai, băm vào control). Tham số thống kê + cửa sổ + điều kiện volume ròng: không đổi theo sản phẩm (eq).
    "feasibility.enabled": "true",
    "feasibility.min_days": "ge", "feasibility.at_risk_min_days": "le", "feasibility.min_tighten_steps": "ge",
    "feasibility.gap_tol": "ge", "feasibility.ladder_min_net_volume": "eq",
    "feasibility.window_days": "eq", "feasibility.lookback_days": "eq", "feasibility.net_volume_window_days": "eq",
    "feasibility.z80": "eq", "feasibility.phi": "eq", "feasibility.curve_min_points": "eq",
    "feasibility.curve_min_spread": "eq", "feasibility.curve_settle_days": "eq",
    "feasibility.curve_min_segment_days": "eq", "feasibility.prior_epsilon": "eq",
    "feasibility.volume_floor_x_baseline": "eq", "feasibility.baseline_lookback_days": "eq",
    "feasibility.baseline_peak_cap_x": "le",
    "feasibility.hard_max_cpi_x_kpi": "le", "feasibility.burn_vs_market_cpi_x": "le",
    "feasibility.kpi_up_max_pct": "le", "feasibility.kpi_override_max_x": "le",
    "feasibility.kpi_down_margin": "ge", "feasibility.kpi_down_max_pct": "le", "feasibility.kpi_down_min_pace": "ge",
    "feasibility.review_after_infeasible_days": "le", "feasibility.review_ttl_days": "le",
    "feasibility.review_renotify_days": "le",
    "feasibility.underdelivery_pace_max": "ge", "feasibility.underdelivery_min_days": "le",
    "feasibility.collapse_volume_x_baseline": "ge", "feasibility.collapse_zero_spend_days": "le",
    "feasibility.collapse_min_share": "le",
    # LTV/CAC cấp thị trường (valueguard.py · lõi autopilot_core.value.TIGHTEN_DIRECTION — selftest đối chiếu hai
    # bảng). "Siết" = nới chi ít hơn (k_max nhỏ, bước nhỏ, vùng chết rộng) + giữ chi chắc hơn (k_min / sàn chi lớn,
    # ngừng cắt sớm hơn khi KPI Me/Re không khả thi); định nghĩa đo (cửa sổ, độ co giãn) không đổi theo sản phẩm.
    "value_guard.window_days": "eq", "value_guard.settle_lag_days": "ge", "value_guard.band_min": "ge",
    "value_guard.band_cv_mult": "ge", "value_guard.gain": "le", "value_guard.elasticity_prior": "eq",
    "value_guard.step_max_pct": "le", "value_guard.k_min": "ge", "value_guard.k_max": "le",
    "value_guard.infeasible_ratio": "ge", "value_guard.infeasible_weeks": "le", "value_guard.stale_max_days": "le",
    "value_guard.min_spend_x_plan": "ge",
    # Trả lời ngôn ngữ tự nhiên (nlmail.py · autopilot_core.nl_intent). "Siết" = máy tự hiểu ÍT hơn / hỏi lại NHIỀU
    # hơn: được TẮT (off_ok), không được bỏ đòi đồng thuận khi tăng chi (true); trần ký tự / lượt gọi / số mục / hạn
    # xác nhận / hạn trả lời chỉ được nhỏ hơn; model ghim chung (eq — đổi model = đổi policy _default).
    "approval.nl.enabled": "off_ok", "approval.nl.model": "eq", "approval.nl.timeout_s": "le",
    "approval.nl.max_chars": "le", "approval.nl.max_llm_calls_per_poll": "le", "approval.nl.max_items_per_mail": "le",
    "approval.nl.confirm_ttl_hours": "le", "approval.nl.require_consensus_for_increase": "true",
    "approval.nl.allow_amend": "off_ok", "approval.nl.reply_ttl_hours": "le",
    # DESIGN v5 (N-a…N-e): độ tin LLM tối thiểu cho ý tăng chi chỉ được NÂNG; trần giây gọi LLM mỗi lượt chỉ được HẠ;
    # luật cụm từ tất định chỉ được TẮT (tắt = mọi câu qua LLM + đồng thuận / hỏi lại)
    "approval.nl.min_confidence": "ge", "approval.nl.max_seconds_per_poll": "le", "approval.nl.rules": "off_ok",
    # SPEC v3 §B.4 — nhánh ngân sách R5 (lõi autopilot_core.budget_ladder). "Siết" = khó được tăng hơn / tăng ít hơn /
    # hoàn sớm hơn: ngưỡng "hết ngân sách" và số ngày chờ chỉ được lớn hơn; bước, thang, trần luỹ kế, ngưỡng hoàn, CPI
    # biên, số lần đo cần cho cổng tiền lệ, bước đề xuất, share Brand chỉ được nhỏ hơn; chế độ tháng chỉ được bớt.
    "rules.R5_scale.budget_hit_ratio": "ge", "rules.R5_scale.budget_hit_days_min": "ge",
    "rules.R5_scale.budget_hit_days_strong": "ge", "rules.R5_scale.budget_min_data_days": "ge",
    "rules.R5_scale.budget_hit_days_min_post_change": "ge",
    "rules.R5_scale.budget_step_small": "abs_le", "rules.R5_scale.budget_step_strong": "abs_le",
    "rules.R5_scale.budget_spacing_small_days": "ge", "rules.R5_scale.budget_spacing_strong_days": "ge",
    "rules.R5_scale.budget_ladder_max": "le", "rules.R5_scale.budget_ladder_hold_days": "ge",
    "rules.R5_scale.budget_anchor_floor_days": "ge",
    "rules.R5_scale.budget_cum28_auto_x": "le", "rules.R5_scale.budget_cum28_approve_x": "le",
    "rules.R5_scale.budget_min_spend_response": "ge",
    "rules.R5_scale.budget_revert_rise_floor": "le", "rules.R5_scale.budget_revert_rise_cap": "le",
    "rules.R5_scale.budget_marginal_cpi_max_x_kpi": "le", "rules.R5_scale.budget_precedent_min_events": "le",
    "rules.R5_scale.budget_propose_step": "le", "rules.R5_scale.brand_max_impr_share": "le",
    "rules.R5_scale.allow_modes": "subset", "rules.R5_scale.quality_missing_max_step": "le",
    # SPEC v3 §C.4.3 — đổi khung (S5 dựng khuôn, S10 tách, S11 negative chéo, S12 khử trùng). "Siết" = ít thứ mới hơn /
    # chờ lâu hơn: hạn mức chỉ được nhỏ hơn; số hạt giống tối thiểu, số ngày chờ / khoá chỉ được lớn hơn; tắt được.
    "structure.enabled": "off_ok",
    "structure.template.min_seeds.BRAND": "ge", "structure.template.min_seeds.ADVANTAGE": "ge",
    "structure.template.min_seeds.CATEGORY": "ge", "structure.template.min_seeds.COMPETITOR": "ge",
    "structure.template.discovery_broad_max": "le", "structure.template.competitor_auto_min_installs": "ge",
    "structure.split.settle_days": "ge", "structure.split.max_campaigns_week": "le",
    "structure.split.max_per_market_week": "le", "structure.split.max_keywords_day": "le",
    "structure.cross_negative.max_per_day": "le", "structure.cross_negative.unblock_after_days": "ge",
    "structure.dedupe.max_per_day": "le", "structure.dedupe.keep_min_impr_days": "ge",
    "structure.audience.enabled": "off_ok",
    "structure.regen_max_generations": "le", "structure.regen_relock_days": "ge",
    # Suy loại camp theo CẤU TRÚC snapshot (facts.infer_ctype_structural). "Siết" = phân loại ÍT hơn (camp ở lại UNKNOWN
    # = máy không đụng): được TẮT, snapshot phải mới hơn, cần nhiều từ khoá hơn, ngưỡng tỉ phần cao hơn, ngưỡng "lẫn
    # brand chủ" thấp hơn (nhiều camp rơi về UNKNOWN hơn).
    "classification.structural.enabled": "off_ok", "classification.structural.snapshot_max_age_days": "le",
    "classification.structural.min_keywords": "ge", "classification.structural.brand_min_share": "ge",
    "classification.structural.owner_mix_max_share": "le", "classification.structural.competitor_min_share": "ge",
    "classification.structural.discovery_min_share": "ge", "classification.structural.generic_min_share": "ge",
}
# SPEC v3 §D.10 — khoá `_default.testing` (= autopilot_core.testing.ASA_DEFAULTS); chiều siết lấy từ lõi testing.TIGHTEN
# để hai engine không trôi (selftest data đối chiếu). Riêng `asa_exact_only`: khối sản phẩm KHÔNG được tắt (mở ad group
# Broad cho test là nới — chỉ đổi ở _default bằng commit, sau khi chủ sở hữu duyệt ngoại lệ N5, SPEC §I.1 mục 5).
_TESTING_MODE = {"up": "ge", "down": "le", "true_only": "true", "true_to_false": "off_ok"}


def _testing_tighten() -> dict[str, str]:
    from autopilot_core import testing as TS
    out = {f"testing.{k}": _TESTING_MODE[m] for k, m in TS.TIGHTEN.items() if k in TS.ASA_DEFAULTS}
    out["testing.asa_exact_only"] = "true"
    return out


TIGHTEN.update(_testing_tighten())
TIGHTEN_RULES = TIGHTEN    # tên dùng trong SPEC v2 (đăng ký chiều siết của mọi khoá mới)
# Tiền tố → chế độ (cho nhóm khoá đồng dạng)
TIGHTEN_PREFIX: dict[str, str] = {"cooldown_days.": "ge", "human_freeze_days.": "ge", "tuning.": "range_in"}


def _mode_for(path: str) -> str:
    if path in TIGHTEN:
        return TIGHTEN[path]
    for pre, mode in TIGHTEN_PREFIX.items():
        if path.startswith(pre):
            return mode
    return "eq"


def _num(x: Any) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def _tight_ok(mode: str, new: Any, old: Any) -> bool:
    if mode == "eq":
        return new == old
    if mode == "true":
        return isinstance(new, bool) and (new or not old)
    if mode == "off_ok":
        return isinstance(new, bool) and (new is False or new == old)
    if mode in ("le", "ge"):
        if not (_num(new) and _num(old)):
            return False
        return new <= old if mode == "le" else new >= old
    if mode == "abs_le":
        if not (_num(new) and _num(old)):
            return False
        return (new == 0 or (new > 0) == (old > 0)) and abs(new) <= abs(old)
    if mode == "range_in":
        if not (isinstance(new, list) and isinstance(old, list) and len(new) == 2 and len(old) == 2
                and all(_num(x) for x in new + old)):
            return False
        return old[0] <= new[0] <= new[1] <= old[1]
    if mode == "subset":
        return isinstance(new, list) and isinstance(old, list) and set(new) <= set(old)
    if mode == "superset":
        return isinstance(new, list) and isinstance(old, list) and set(new) >= set(old)
    return False


def _validate_tighten(block: Any, default: Any, prefix: str, errors: list[str]) -> None:
    if not isinstance(block, dict):
        errors.append(f"{prefix or '<khối>'}: phải là object")
        return
    for k, v in block.items():
        if str(k).startswith("_"):
            continue                                       # chú thích (_doc, _note)
        path = f"{prefix}.{k}" if prefix else str(k)
        if not isinstance(default, dict) or k not in default:
            errors.append(f"{path}: khoá không có trong _default (khối sản phẩm chỉ được siết khoá có sẵn)")
            continue
        old = default[k]
        if isinstance(old, dict) and not path.startswith("tuning.") and path != "tuning":
            _validate_tighten(v, old, path, errors)
            continue
        if path == "tuning":
            _validate_tighten(v, old, path, errors)
            continue
        if path.startswith("tuning.") and isinstance(old, dict):          # tuning.rule_disable
            for kk, vv in (v or {}).items():
                o2 = old.get(kk)
                mode2 = {"min_n": "ge", "revert_rate": "le", "days": "ge"}.get(kk, "eq")
                if kk not in old or not _tight_ok(mode2, vv, o2):
                    errors.append(f"{path}.{kk}: {vv!r} nới so với mặc định {o2!r}")
            continue
        mode = _mode_for(path)
        if not _tight_ok(mode, v, old):
            errors.append(f"{path}: {v!r} không siết so với mặc định {old!r} (luật '{mode}')")


def _deep_merge(base: dict, over: dict) -> dict:
    out = copy.deepcopy(base)
    for k, v in (over or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def _get(d: dict, dotted: str) -> Any:
    cur: Any = d
    for part in dotted.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return None
        cur = cur[part]
    return cur


def _set(d: dict, dotted: str, value: Any) -> None:
    parts = dotted.split(".")
    cur = d
    for part in parts[:-1]:
        if not isinstance(cur.get(part), dict):
            return                                         # không tạo khoá mới
        cur = cur[part]
    if parts[-1] in cur:
        cur[parts[-1]] = value


def apply_tuned(policy: dict, tuned: Optional[dict]) -> dict:
    """Áp tham số tự chỉnh (memory.tuned) — CHỈ khoá có dải trong policy.tuning, kẹp trong [min, max]."""
    out = copy.deepcopy(policy)
    bands = out.get("tuning") or {}
    for path, val in (tuned or {}).items():
        band = bands.get(path)
        if not (isinstance(band, list) and len(band) == 2 and _num(val)):
            continue
        lo, hi = min(band), max(band)
        v = min(hi, max(lo, float(val)))
        cur = _get(out, path)
        if isinstance(cur, int) and not isinstance(cur, bool):
            v = int(round(v))
        _set(out, path, v)
    return out


def _read_json(path: Path, what: str) -> dict:
    if not path.exists():
        raise M.ConfigError(f"Thiếu {what}: {path}")
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as e:  # noqa: BLE001
        raise M.ConfigError(f"Không đọc được {what} {path}: {e}") from e


def load_policy(code: str, *, tuned: Optional[dict] = None) -> dict:
    """Policy đã gộp cho sản phẩm `code`: _default ⊕ khối [code] (chỉ siết) + "global". Lỗi → ConfigError."""
    raw = _read_json(paths.policy_path(), "policy ASA Autopilot")
    if not isinstance(raw.get("_default"), dict) or not isinstance(raw.get("global"), dict):
        raise M.ConfigError("policy thiếu khối _default hoặc global")
    merged = copy.deepcopy(raw["_default"])
    block = raw.get(code)
    if block is not None:
        errors: list[str] = []
        _validate_tighten(block, raw["_default"], "", errors)
        if errors:
            raise M.ConfigError(f"Khối policy '{code}' nới so với _default: " + "; ".join(errors[:8]))
        merged = _deep_merge(merged, block)
    merged["global"] = overlay_core_global(copy.deepcopy(raw["global"]))
    if tuned:
        merged = apply_tuned(merged, tuned)
    return merged


CORE_NETWORK = "ASA"   # mã network của engine này trong scripts/autopilot_core/networks.py


def overlay_core_global(g: dict) -> dict:
    """Phủ khối global bằng cấu hình CHUNG config/autopilot_core.json (nếu có): kill_switch = kill_switch riêng OR công
    tắc chung (kill_switch / kill_networks có ASA). File chung hỏng → đang dừng (fail-closed).
    KHÔNG còn danh tính runner (D3, 14/11/2026): mọi máy chạy được, quyền chạy = máy GIỮ khoá (ASA, MÃ) trong sổ khoá
    chung (autopilot_core.claims) — khối `runner` (nếu policy còn sót) bị bỏ khi có file chung. Không có file chung
    (gốc giả của selftest cũ) → giữ nguyên."""
    from autopilot_core import settings as CS
    s = CS.load(paths.repo_root())
    if s is None or not isinstance(g, dict):
        return g
    g.pop("runner", None)
    killed, why = s.killed(CORE_NETWORK)
    if killed:
        g["kill_switch"] = True
        g["kill_reason_core"] = why
    return g


# ----------------------------------------------------------------------------------------------- control
def _valid_tz(tz: str) -> bool:
    try:
        from zoneinfo import ZoneInfo
        ZoneInfo(tz)
        return True
    except Exception:  # noqa: BLE001
        return tz.upper() == "UTC"


def resolve_budget(control: dict, month: str) -> float:
    """Ngân sách tháng `month` ("YYYY-MM"): số, hoặc dict {"YYYY-MM": x, "default": y}."""
    b = control.get("budget_month")
    if isinstance(b, dict):
        v = b.get(month, b.get("default"))
    else:
        v = b
    if not _num(v) or float(v) <= 0:
        raise M.ConfigError(f"budget_month cho {month} phải là số > 0 (đang là {v!r})")
    return float(v)


def approval_people() -> Optional[dict]:
    """Khối approval_people dạng chuẩn {super_approvers, always_cc} của config/autopilot_core.json ở gốc hiện hành
    (autopilot_core.settings.approval_people). None = chưa có file chung (gốc giả của selftest: như trước 11/11/2026);
    file hỏng → khối rỗng (mọi network đã dừng vì file hỏng — fail-closed)."""
    from autopilot_core import settings as CS
    return CS.approval_people(paths.repo_root())


RECIPIENT_KEYS = ("to", "cc")                  # control.recipients của ASA (không có t3_cc như UAC)
APPROVER_KEYS = ("leader", "owner")


def _check_handles(v: Any, where: str) -> None:
    """Danh sách handle hợp lệ (autopilot_core.people.HANDLE_RE). Chuỗi đơn / sai dạng → ConfigError: engine duyệt
    `set(...)` trên danh sách — một chuỗi đơn thành tập ký tự, một handle gõ sai thành người nhận/duyệt không tồn tại."""
    from autopilot_core import people as PEOPLE
    if not isinstance(v, list):
        raise M.ConfigError(f"{where} phải là danh sách handle (đang là {v!r})")
    bad = [h for h in v if not (isinstance(h, str) and PEOPLE.HANDLE_RE.match(h))]
    if bad:
        raise M.ConfigError(f"{where}: handle sai dạng {bad[:5]!r} (chữ cái đầu, 2–40 ký tự: chữ, số, . _ -)")


def _check_people_blocks(c: dict) -> None:
    """approvers {leader, owner} · report_recipients [..] · recipients {to (≥1), cc} — chỉ handle; khoá '_…' bỏ qua."""
    if "approvers" in c and c["approvers"] is not None:
        ap = c["approvers"]
        if not isinstance(ap, dict):
            raise M.ConfigError("control.approvers phải là {\"leader\": [handle], \"owner\": [handle]}")
        for k, v in ap.items():
            if str(k).startswith("_"):
                continue
            if k not in APPROVER_KEYS:
                raise M.ConfigError(f"control.approvers: khoá lạ {k!r} (chỉ nhận {', '.join(APPROVER_KEYS)})")
            _check_handles(v, f"control.approvers.{k}")
    if "report_recipients" in c and c["report_recipients"] is not None:
        _check_handles(c["report_recipients"], "control.report_recipients")
    if "recipients" in c and c["recipients"] is not None:
        rec = c["recipients"]
        if not isinstance(rec, dict):
            raise M.ConfigError("control.recipients phải là {\"to\": [handle], \"cc\": [handle]}")
        for k, v in rec.items():
            if str(k).startswith("_"):
                continue
            if k not in RECIPIENT_KEYS:
                raise M.ConfigError(f"control.recipients: khoá lạ {k!r} (chỉ nhận {', '.join(RECIPIENT_KEYS)})")
            _check_handles(v, f"control.recipients.{k}")
        if not rec.get("to"):
            raise M.ConfigError("control.recipients.to phải có ít nhất một handle (thư không rơi về địa chỉ giả)")


def load_control(code: str) -> dict:
    """Đọc + kiểm control file của sản phẩm. Thiếu/sai → ConfigError (không lùi về sản phẩm khác).
    `approvers` trả về là bản HIỆU LỰC: + super_approvers của khối approval_people (vào `owner`)."""
    p = paths.control_path(code)
    c = _read_json(p, f"control file của {code}")
    if str(c.get("product") or "") != code:
        raise M.ConfigError(f"control.product = {c.get('product')!r} không khớp mã {code} ({p})")
    kpi = c.get("kpi_cpi")
    if not _num(kpi) or float(kpi) <= 0:
        raise M.ConfigError(f"control.kpi_cpi phải là số > 0 ({p})")
    for mkt, v in (c.get("kpi_cpi_by_market") or {}).items():
        if not _num(v) or float(v) <= 0:
            raise M.ConfigError(f"control.kpi_cpi_by_market[{mkt}] phải là số > 0")
    b = c.get("budget_month")
    if isinstance(b, dict):
        if not b:
            raise M.ConfigError("control.budget_month rỗng")
        for k, v in b.items():
            if not _num(v) or float(v) <= 0:
                raise M.ConfigError(f"control.budget_month[{k}] phải là số > 0")
    elif not _num(b) or float(b) <= 0:
        raise M.ConfigError("control.budget_month phải là số > 0 hoặc dict tháng/default")
    if str(c.get("currency") or "") != "USD":
        raise M.ConfigError(f"control.currency phải là USD (đang là {c.get('currency')!r})")
    tz = c.get("org_timezone")
    if not tz or not isinstance(tz, str) or not _valid_tz(tz):
        raise M.ConfigError(f"control.org_timezone thiếu hoặc không hợp lệ ({tz!r})")
    fz = c.get("feasibility")
    if fz is not None:
        if not isinstance(fz, dict):
            raise M.ConfigError("control.feasibility phải là object")
        mip = fz.get("min_installs_per_day")
        if mip is not None and not isinstance(mip, dict):
            raise M.ConfigError("control.feasibility.min_installs_per_day phải là {thị trường: số > 0}")
        for mkt, v in (mip or {}).items():
            if not _num(v) or float(v) <= 0:
                raise M.ConfigError(f"control.feasibility.min_installs_per_day[{mkt}] phải là số > 0")
    if "approval_nl" in c:
        an = c["approval_nl"]
        if not isinstance(an, dict) or not isinstance(an.get("enabled"), bool):
            raise M.ConfigError("control.approval_nl phải là {\"enabled\": true|false}")
    if "campaign_types" in c:
        # người sửa loại camp theo campaign id (thắng máy tạo + tên + suy cấu trúc, chỉ thua campaigns[] —
        # facts._classify_camps; lệch loại với campaigns[] → _check_types_agree); băm cùng control
        from asa_autopilot import facts as F
        ct = c["campaign_types"]
        if not isinstance(ct, dict):
            raise M.ConfigError("control.campaign_types phải là {\"<campaign_id>\": " + "|".join(F.CONTROL_CTYPES) + "}")
        for k, v in ct.items():
            if str(k).startswith("_"):
                continue                                   # chú thích
            if not re.fullmatch(r"\d+", str(k).strip()):
                raise M.ConfigError(f"control.campaign_types: khoá {k!r} phải là campaign id (chữ số)")
            if str(v or "").strip().upper() not in F.CONTROL_CTYPES:
                adv = (" (ADVANTAGE chỉ khai ở control.campaigns[] kèm `market` — đối chiếu keyword bảo vệ)"
                       if str(v or "").strip().upper() == M.CampaignType.ADVANTAGE.value else "")
                raise M.ConfigError(f"control.campaign_types[{k}] = {v!r} — chỉ nhận {', '.join(F.CONTROL_CTYPES)}"
                                    + adv)
    if "value_guard" in c:
        # LTV/CAC (SPEC v2 §C): khối khai sai → ConfigError (không đoán mục tiêu, không âm thầm dùng 1/Me/Re)
        from asa_autopilot import valueguard as VG
        if not isinstance(c["value_guard"], dict):
            raise M.ConfigError("control.value_guard phải là object")
        VG.check_control(c["value_guard"])
    check_control_v2(c, code)
    _check_types_agree(c)
    _check_people_blocks(c)
    ppl = approval_people()
    if ppl and ppl.get("super_approvers"):
        # người duyệt TOÀN CỤC = bậc cao nhất của ASA (owner ⊇ leader ở guards._approval / feasible._approver_ok /
        # thư cấp mã KICHHOAT). super_approvers thuộc mã KHOÁ approvers (load_bundle) — đổi = về SHADOW tới KICHHOAT.
        from autopilot_core import people as PEOPLE
        c["approvers"] = PEOPLE.merge_asa_approvers(c.get("approvers"), ppl)
    return c


# ----------------------------------------------------------------------------------------------- control v2 (SPEC v3 §C.3)
TYPE_INFERENCE = ("declared_then_name", "declared_only")
TEMPLATE_VALUES = ("required", "optional", "off")
# Khuôn mặc định khi control không khai `structure.template_default` (SPEC v3 §C.3) — không riêng sản phẩm nào
TEMPLATE_DEFAULT = {"BRAND": "required", "COMPETITOR": "optional", "CATEGORY": "required", "ADVANTAGE": "required",
                    "DISCOVERY": "required"}
MARKET_FLAGS = ("allow_create", "allow_split", "allow_cross_negative")
_ID_RE = re.compile(r"^\d{1,20}$")
_KC_RE = re.compile(r"^[a-z][a-z_]{1,15}$")


def _declared_type(v: Any, where: str, *, nullable: bool = False) -> Optional[str]:
    if v is None and nullable:
        return None
    s = str(v).strip().upper() if isinstance(v, str) else None
    if s not in M.DECLARED_CTYPE:
        raise M.ConfigError(f"{where} = {v!r} — phải là một trong {', '.join(M.DECLARED_CTYPE)}"
                            + (" hoặc null" if nullable else ""))
    return s


def _flag(v: Any, where: str) -> bool:
    if not isinstance(v, bool):
        raise M.ConfigError(f"{where} phải là true / false (đang là {v!r})")
    return v


def _key_content(v: Any, where: str) -> Optional[str]:
    if v is None:
        return None
    if not isinstance(v, str) or not _KC_RE.match(v):
        raise M.ConfigError(f"{where} = {v!r} — tên chủ đề dạng ^[a-z][a-z_]{{1,15}}$ hoặc null")
    return v


def managed_markets(code: str, control: dict) -> list[str]:
    """Thị trường được quản: control.scope.markets; rỗng → markets của sản phẩm trong registry (cùng luật G07)."""
    ms = [str(m) for m in ((control.get("scope") or {}).get("markets") or []) if str(m)]
    if ms:
        return ms
    try:
        return [str(m) for m in (_registry().project(code).get("markets") or []) if str(m)]
    except Exception as e:  # noqa: BLE001 — đọc lỗi = không xác định được phạm vi → ConfigError (không đoán)
        raise M.ConfigError(f"không xác định được thị trường được quản của {code}: {e}") from e


def check_control_v2(c: dict, code: str) -> None:
    """Kiểm các khối v2 (SPEC v3 §C.3) — thiếu khối = như v1; khai sai giá trị → ConfigError (không đoán). Khoá lạ
    trong mỗi mục campaigns / ad_groups / structure được bỏ qua (chú thích như name_hint, _why…); mọi mặc định của khoá
    vắng mặt đều là phía an toàn (không opt-in, không dựng, loại UNKNOWN)."""
    if "type_inference" in c and c["type_inference"] not in TYPE_INFERENCE:
        raise M.ConfigError(f"control.type_inference = {c['type_inference']!r} — phải là một trong "
                            f"{', '.join(TYPE_INFERENCE)}")
    camps = c.get("campaigns")
    if camps is not None:
        if not isinstance(camps, list):
            raise M.ConfigError("control.campaigns phải là danh sách")
        seen_c: set[str] = set()
        seen_ag: set[str] = set()
        for i, e in enumerate(camps):
            w = f"control.campaigns[{i}]"
            if not isinstance(e, dict):
                raise M.ConfigError(f"{w} phải là object")
            cid = str(e.get("campaign_id") or "")
            if not _ID_RE.match(cid):
                raise M.ConfigError(f"{w}.campaign_id = {e.get('campaign_id')!r} — phải là id số")
            if cid in seen_c:
                raise M.ConfigError(f"{w}: campaign_id {cid} khai hai lần")
            seen_c.add(cid)
            ct = _declared_type(e.get("type"), f"{w}.type")
            if "market" in e and e["market"] is not None and (not isinstance(e["market"], str) or not e["market"]):
                raise M.ConfigError(f"{w}.market phải là mã thị trường (chuỗi) hoặc bỏ trống")
            if "mixed" in e:
                _flag(e["mixed"], f"{w}.mixed")
            _key_content(e.get("key_content"), f"{w}.key_content")
            ags = e.get("ad_groups")
            if ags is not None and not isinstance(ags, list):
                raise M.ConfigError(f"{w}.ad_groups phải là danh sách")
            adv = ct == "ADVANTAGE"
            for j, ag in enumerate(ags or []):
                wj = f"{w}.ad_groups[{j}]"
                if not isinstance(ag, dict):
                    raise M.ConfigError(f"{wj} phải là object")
                agid = str(ag.get("ad_group_id") or "")
                if not _ID_RE.match(agid):
                    raise M.ConfigError(f"{wj}.ad_group_id = {ag.get('ad_group_id')!r} — phải là id số")
                if agid in seen_ag:
                    raise M.ConfigError(f"{wj}: ad_group_id {agid} khai hai lần")
                seen_ag.add(agid)
                adv = (_declared_type(ag.get("type_override"), f"{wj}.type_override", nullable=True)
                       == "ADVANTAGE") or adv
                if "mixed" in ag:
                    _flag(ag["mixed"], f"{wj}.mixed")
                _key_content(ag.get("key_content"), f"{wj}.key_content")
            if adv and not e.get("market"):
                raise M.ConfigError(f"{w}: khai ADVANTAGE (camp hoặc ad group) phải kèm `market` — để đối chiếu với "
                                    "keyword bảo vệ của product_core theo thị trường")
    st = c.get("structure")
    if st is None:
        return
    if not isinstance(st, dict):
        raise M.ConfigError("control.structure phải là object")
    mk = st.get("markets")
    if mk is not None:
        if not isinstance(mk, dict):
            raise M.ConfigError("control.structure.markets phải là {thị trường: {allow_create, …}}")
        real = [m for m in mk if not str(m).startswith("_")]
        if real:
            allowed = set(managed_markets(code, c))
            bad = sorted(m for m in real if m not in allowed)
            if bad:
                raise M.ConfigError(f"control.structure.markets có thị trường ngoài phạm vi quản (scope.markets / "
                                    f"markets của sản phẩm): {bad}")
        for m in real:
            v = mk[m]
            if not isinstance(v, dict):
                raise M.ConfigError(f"control.structure.markets.{m} phải là object")
            for f in MARKET_FLAGS:
                if f in v:
                    _flag(v[f], f"control.structure.markets.{m}.{f}")
    td = st.get("template_default")
    if td is not None:
        _check_template(td, "control.structure.template_default")
    tb = st.get("template_by_market")
    if tb is not None:
        if not isinstance(tb, dict):
            raise M.ConfigError("control.structure.template_by_market phải là {thị trường: {loại: giá trị}}")
        for m, t in tb.items():
            if not str(m).startswith("_"):
                _check_template(t, f"control.structure.template_by_market.{m}")
    cm = st.get("competitor_markets")
    if cm is not None and cm != "auto" and not (isinstance(cm, list) and all(isinstance(x, str) and x for x in cm)):
        raise M.ConfigError("control.structure.competitor_markets phải là \"auto\" hoặc danh sách mã thị trường")
    for f in ("allow_test", "rebuild_after_human_pause"):
        if f in st:
            _flag(st[f], f"control.structure.{f}")


def _check_types_agree(c: dict) -> None:
    """Một camp khai loại ở CẢ control.campaigns[] (SPEC v3 §C.3) lẫn control.campaign_types (người sửa theo id) mà
    hai nơi lệch loại → ConfigError (không đoán nơi nào đúng). Cùng loại thì hợp lệ — campaigns[] thắng (mang thêm
    market / mixed / key_content). Gọi sau khi cả hai khối đã qua kiểm dạng."""
    ct = c.get("campaign_types")
    if not isinstance(ct, dict) or not c.get("campaigns"):
        return
    over = {str(k).strip(): str(v or "").strip().upper() for k, v in ct.items() if not str(k).startswith("_")}
    for cid, d in campaign_decls(c).items():
        t = over.get(cid)
        if t is not None and t != d["ctype"].value:
            raise M.ConfigError(f"camp {cid} khai loại hai nơi lệch nhau: control.campaigns[].type = {d['type']} "
                                f"({d['ctype'].value}) nhưng control.campaign_types = {t} — giữ một nơi hoặc sửa cho khớp")


def _check_template(t: Any, where: str) -> None:
    if not isinstance(t, dict):
        raise M.ConfigError(f"{where} phải là {{loại: required|optional|off}}")
    for k, v in t.items():
        if str(k).startswith("_"):
            continue
        _declared_type(k, f"{where} (khoá loại)")
        if v not in TEMPLATE_VALUES:
            raise M.ConfigError(f"{where}.{k} = {v!r} — phải là một trong {', '.join(TEMPLATE_VALUES)}")


def campaign_decls(control: dict) -> dict[str, dict]:
    """campaign_id → khai báo đã chuẩn hoá: {ctype: CampaignType, type: tên khai, market, mixed, key_content,
    ad_groups: {ad_group_id: {type_override: CampaignType|None, key_content, mixed}}}. Control phải đã qua load_control."""
    out: dict[str, dict] = {}
    for e in control.get("campaigns") or []:
        t = str(e["type"]).upper()
        ags: dict[str, dict] = {}
        for ag in e.get("ad_groups") or []:
            to = ag.get("type_override")
            ags[str(ag["ad_group_id"])] = {"type_override": M.DECLARED_CTYPE[str(to).upper()] if to else None,
                                           "key_content": ag.get("key_content"), "mixed": bool(ag.get("mixed", False))}
        out[str(e["campaign_id"])] = {"ctype": M.DECLARED_CTYPE[t], "type": t, "market": e.get("market") or None,
                                      "mixed": bool(e.get("mixed", False)), "key_content": e.get("key_content"),
                                      "ad_groups": ags}
    return out


def type_inference(control: dict) -> str:
    return str(control.get("type_inference") or TYPE_INFERENCE[0])


def structure_markets(control: dict) -> dict[str, dict[str, bool]]:
    """Opt-in theo thị trường của dựng khuôn / tách / negative chéo. Không có khối `structure` → {} (không opt-in: không
    dựng khuôn, S1/S2/S6 như cũ — SPEC v3 §C.5). Có `structure` mà thiếu `markets` → mặc định new_campaign_markets
    (rỗng = scope.markets) với allow_create true, các cờ khác false (tương thích S5 cũ). Cờ vắng mặt = false."""
    st = control.get("structure")
    if not isinstance(st, dict):
        return {}
    mk = st.get("markets")
    if mk is None:
        base = list(control.get("new_campaign_markets") or (control.get("scope") or {}).get("markets") or [])
        return {str(m): {"allow_create": True, "allow_split": False, "allow_cross_negative": False} for m in base}
    return {str(m): {f: bool((v or {}).get(f, False)) for f in MARKET_FLAGS}
            for m, v in mk.items() if not str(m).startswith("_")}


def template_for(control: dict, market: str) -> dict[str, str]:
    """Khuôn 5 nhóm của một thị trường: TEMPLATE_DEFAULT ⊕ structure.template_default ⊕ template_by_market[market]."""
    st = control.get("structure") if isinstance(control.get("structure"), dict) else {}
    out = dict(TEMPLATE_DEFAULT)
    for blk in (st.get("template_default") or {}, (st.get("template_by_market") or {}).get(market) or {}):
        out.update({str(k).upper(): v for k, v in blk.items() if not str(k).startswith("_")})
    return out


def competitor_markets(control: dict) -> Any:
    """"auto" (mặc định) hoặc danh sách thị trường khai."""
    st = control.get("structure") if isinstance(control.get("structure"), dict) else {}
    v = st.get("competitor_markets", "auto")
    return "auto" if v == "auto" else [str(x) for x in v]


def allow_test(control: dict) -> bool:
    """Control opt-in nhận yêu cầu TEST (structure.allow_test, mặc định false)."""
    st = control.get("structure") if isinstance(control.get("structure"), dict) else {}
    return st.get("allow_test") is True


def check_control_core(control: dict, core: Any) -> None:
    """Khai ADVANTAGE (camp hoặc ad group) ở thị trường mà product_core không có luật bảo vệ nào → ConfigError (SPEC v3
    §C.3). Gọi khi product_core nạp được; thiếu core thì engine đã tối đa SHADOW (core_reason nêu lý do)."""
    if core is None:
        return
    rule_markets: set[str] = set()
    for r in getattr(core, "rules", None) or []:
        rule_markets |= {str(m).upper() for m in (getattr(r, "markets", None) or ())}
    for cid, d in campaign_decls(control).items():
        adv = d["ctype"] == M.CampaignType.ADVANTAGE or any(
            ag["type_override"] == M.CampaignType.ADVANTAGE for ag in d["ad_groups"].values())
        if adv and str(d["market"] or "").upper() not in rule_markets:
            raise M.ConfigError(f"control.campaigns: camp {cid} khai ADVANTAGE ở thị trường {d['market']} nhưng "
                                "product_core không có keyword bảo vệ (protected_keywords) nào cho thị trường đó")


def org_timezone_verified(control: dict) -> tuple[bool, str]:
    """A3 — múi giờ org đã đối chiếu với Apple chưa: control.org_timezone_evidence = {timezone, source, checked_at}
    với timezone == org_timezone. Chưa có / lệch → (False, lý do): engine không vào LIVE (không ghi)."""
    tz = str(control.get("org_timezone") or "")
    ev = control.get("org_timezone_evidence")
    if not isinstance(ev, dict):
        return False, "control.org_timezone_evidence chưa có (chưa đối chiếu múi giờ org với Apple Ads /acls)"
    if str(ev.get("timezone") or "") != tz:
        return False, (f"control.org_timezone_evidence.timezone = {ev.get('timezone')!r} khác org_timezone {tz!r} — "
                       "đối chiếu lại /acls")
    if not str(ev.get("source") or "").strip() or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(ev.get("checked_at") or "")):
        return False, "control.org_timezone_evidence thiếu source / checked_at (YYYY-MM-DD)"
    return True, f"đã đối chiếu {ev.get('checked_at')} ({ev.get('source')})"


# ----------------------------------------------------------------------------------------------- engine
def engine_paths() -> list[Path]:
    """Mọi .py của gói (trừ _selftests, fakes*, fake_*) + writer + hook chặn ghi, sắp xếp."""
    out: list[Path] = []
    for p in _PKG.rglob("*.py"):
        rel = p.relative_to(_PKG).parts
        if "_selftests" in rel or "__pycache__" in rel:
            continue
        if p.name.startswith("fakes") or p.name.startswith("fake_"):
            continue
        out.append(p)
    # Lõi dùng chung (scripts/autopilot_core/, dời từ core/ 09/11/2026): sửa lõi = đổi mã băm engine
    for p in (_SCRIPTS / "autopilot_core").glob("*.py"):
        if "selftest" not in p.name:
            out.append(p)
    # writer + hook chặn ghi; send_email.py = xác minh người gửi (auth_headers), ràng buộc luồng (_header, Message-ID
    # thư bot), chặn thư thường trả lời vào luồng bot — đường lệnh qua email của ASA đi qua nó (bất biến 4, như UAC);
    # lib/overhead.py = chi phí chung theo thị trường mà autopilot_core.value đọc khi cost_basis cần → đổi k_m
    for extra in ("asa_update.py", "asa_write_guard.py", "send_email.py", "lib/overhead.py"):
        out.append(_SCRIPTS / extra)
    if (_SCRIPTS / "mail_imap.py").exists():     # hộp thư bot nội bộ (IMAP/SMTP) — đường nhận lệnh + gửi thư (imapbox.py)
        out.append(_SCRIPTS / "mail_imap.py")
    return sorted(set(out), key=lambda x: str(x).lower())


def _registry():
    import registry
    return registry


class _NoLedger:
    """Chưa đọc sổ: không có dòng KILL nào (sổ chỉ quyết LIVE; thiếu sổ thì tối đa SHADOW)."""
    killed = False
    kill_reason = ""


def _local_date(now: datetime, tz: str) -> date:
    if now.tzinfo is None:
        now = now.replace(tzinfo=timezone.utc)
    try:
        from zoneinfo import ZoneInfo
        return now.astimezone(ZoneInfo(tz)).date()
    except Exception:  # noqa: BLE001
        return now.astimezone(timezone.utc).date()


def product_ids(code: str) -> tuple[str, str]:
    """(org_id, adam_id) qua registry; sản phẩm chưa bật asa_autopilot hoặc thiếu ID → ConfigError."""
    reg = _registry()
    try:
        proj = reg.project(code)
    except Exception as e:  # noqa: BLE001
        raise M.ConfigError(f"Mã {code} chưa khai trong config/projects.json: {e}") from e
    if proj.get("asa_autopilot") is not True:
        raise M.ConfigError(f"projects.{code}.asa_autopilot chưa bật (true) — sản phẩm không chạy ASA Autopilot")
    try:
        org = reg.project_field("asa_org_id", code)
        adam = reg.project_field("asa_adam_id", code)
    except Exception as e:  # noqa: BLE001
        raise M.ConfigError(str(e)) from e
    return str(org), str(adam)


def mailbox_conflict(code: str) -> Optional[str]:
    """THÔNG TIN (D6, 14/11/2026): engine UAC + ASA của sản phẩm khai hai hộp thư khác nhau trong config/projects.json
    (autopilot_core.networks.mailbox_conflict). KHÔNG còn hạ SHADOW — mỗi máy tự chọn hộp thư (R5), run.py chỉ in vào
    preflight / báo cáo. Không đọc được khai báo sản phẩm → chuỗi lý do (để preflight nêu)."""
    from autopilot_core import networks as NET
    try:
        proj = _registry().project(code)
    except Exception as e:  # noqa: BLE001
        return f"không đọc được khai báo hộp thư của {code}: {e}"
    return NET.mailbox_conflict(proj)


# ----------------------------------------------------------------------------------------------- người duyệt (khoá D5)
def _approvers_limits() -> Optional[dict]:
    """QUYỀN theo người của danh bạ cục bộ (.secrets/asa-autopilot/approvers.json: tier / products), đã bỏ email
    (activation.authority_limits). Không có file → None. File không đọc được → dấu riêng theo sha256 file (đổi file vẫn
    đổi mã khoá — fail-closed, không băm khối hỏng như khối tốt)."""
    from autopilot_core import activation as CA
    p = paths.secrets_dir() / M.APPROVERS_FILE
    if not p.is_file():
        return None
    try:
        raw = json.loads(p.read_text(encoding="utf-8-sig"))
    except Exception:  # noqa: BLE001
        try:
            return {"unreadable-directory": {"sha256": CA.file_hash(p)}}
        except OSError:
            return {"unreadable-directory": {"sha256": "unreadable"}}
    if not isinstance(raw, dict):
        return {"unreadable-directory": {"sha256": CA.file_hash(p)}}
    return CA.authority_limits(raw) or None


def approvers_lock(control: dict, people: Optional[dict] = None, *, product: Optional[str] = None) -> str:
    """Mã KHOÁ người duyệt của ASA (D5): bậc hiệu lực control.approvers {leader, owner} (đã gộp super_approvers) +
    approval_people.super_approvers + quyền theo người của danh bạ cục bộ — chỉ người duyệt được `product` (MAIL-
    ACTIVATION-5: sửa người duyệt sản phẩm khác không làm lệch khoá sản phẩm này). KHÔNG gồm email, always_cc, danh
    tính máy. `control` = kết quả load_control; `people` None → approval_people() của gốc hiện hành. Dữ liệu sai →
    ConfigError."""
    from autopilot_core import activation as CA
    ppl = approval_people() if people is None else people
    code = product or control.get("product") or None
    try:
        return CA.approvers_lock(control.get("approvers") or {}, list((ppl or {}).get("super_approvers") or []),
                                 limits=_approvers_limits(), product=(str(code).strip().upper() if code else None))
    except ValueError as e:
        raise M.ConfigError(f"không băm được người duyệt: {e}") from e


# ----------------------------------------------------------------------------------------------- bot của máy (D7)
BOT_IDS_CACHE_REL = (".autopilot-runtime", "asa", "bot_user_ids.json")   # gitignore — cache /me của chìa ghi máy này


def bot_ids_cache_path() -> Path:
    return Path(paths.repo_root()).joinpath(*BOT_IDS_CACHE_REL)


def cached_bot_user_ids(org_id: Any) -> list[str]:
    """userId Apple Ads của chìa ghi MÁY NÀY cho org (cache do run.py/writer ghi sau GET /me). Thiếu / hỏng → []."""
    from asa_autopilot import handover as HO
    try:
        raw = json.loads(bot_ids_cache_path().read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return []
    ent = raw.get(str(org_id)) if isinstance(raw, dict) else None
    return HO.clean_user_ids(ent.get("user_ids")) if isinstance(ent, dict) else []


def record_bot_user_ids(org_id: Any, user_ids: Any, *, source: str = "/me", now: Optional[datetime] = None) -> Path:
    """Ghi cache userId bot của chìa ghi máy này cho org (KHÔNG ghi control — không đổi mã khoá). userId phải là chuỗi
    số; rỗng / sai → ValueError. Chỉ ghi userId + nguồn + giờ, không ghi gì của chìa."""
    from asa_autopilot import handover as HO
    ids = HO.clean_user_ids(list(user_ids or []))
    if not ids or not re.fullmatch(r"\d{1,20}", str(org_id)):
        raise ValueError("org_id / user_ids phải là chuỗi số khác rỗng")
    p = bot_ids_cache_path()
    try:
        raw = json.loads(p.read_text(encoding="utf-8"))
        raw = raw if isinstance(raw, dict) else {}
    except Exception:  # noqa: BLE001
        raw = {}
    t = (now or datetime.now(timezone.utc)).astimezone(timezone.utc).isoformat(timespec="seconds")
    raw[str(org_id)] = {"user_ids": ids, "source": str(source)[:80], "at": t}
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(json.dumps(raw, ensure_ascii=False, sort_keys=True, indent=1) + "\n", encoding="utf-8")
    os.replace(tmp, p)
    return p


def _inject_bot_ids(policy: dict, control: dict, org: str, info: dict) -> None:
    from asa_autopilot import handover as HO
    g = policy.setdefault("global", {})
    base = HO.clean_user_ids(g.get("bot_user_ids") or [])
    own = HO.clean_user_ids(base + cached_bot_user_ids(org) + [str(x) for x in (control.get("bot_user_ids") or [])])
    former = HO.clean_user_ids(info.get("former_bot_user_ids"))
    g["bot_user_ids"] = sorted(set(own) | set(former))
    g["handover"] = {"imported": bool(info.get("imported")), "at": info.get("at"), "own_bot_user_ids": own,
                     "former_bot_user_ids": former, "sources": list(info.get("sources") or []),
                     "revoked_issues": list(info.get("revoked_issues") or [])}


def _inject_org_cap(policy: dict, org: str, org_holders: Any) -> None:
    from asa_autopilot import account_state as AS
    g = policy.setdefault("global", {})
    cap, reserve = g.get("max_writes_per_org_day"), g.get("api_quota_reserve_for_safety")
    if not _num(cap) or not _num(reserve):
        return                                         # thiếu khoá: guard G16 tự báo "policy thiếu" (đọc lỗi = từ chối)
    info = AS.org_cap(org, cap=cap, reserve=reserve, holders=org_holders)
    g["max_writes_per_org_day"] = info["effective"]
    g["api_quota_reserve_for_safety"] = info["reserve_effective"]
    g["org_write_cap"] = info


# ----------------------------------------------------------------------------------------------- G05: đường ghi (D5)
# File mà máy NẠP khi ghi thật: sửa dở / chưa theo dõi = mã đang chạy không ứng với một commit → lượt đó chỉ
# giảm/phanh/DUNG. docs, dữ liệu kéo về, báo cáo, knowledge-base, .claude/ KHÔNG làm "bẩn".
WRITE_PATH_PREFIXES = ("scripts/uac_autopilot/", "scripts/asa_autopilot/", "scripts/autopilot_core/")
WRITE_PATH_FILES = ("scripts/google_ads_update.py", "scripts/google_ads_creds.py", "scripts/asa_update.py",
                    "scripts/send_email.py", "scripts/mail_imap.py", "scripts/lib/overhead.py", "config/projects.json")
_AUTOPILOT_CONFIG_RE = re.compile(r"^config/[^/]*autopilot[^/]*\.json$")


def _core_path(code: str) -> Optional[Path]:
    try:
        from autopilot_core import product_core as PC
        return Path(PC.core_path(code, root=paths.repo_root()))
    except Exception:  # noqa: BLE001
        return None


def write_paths_for(code: str) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """(tiền tố, file đúng tên) của tập "đường ghi" cho sản phẩm `code` (tương đối gốc repo, dấu /): mã engine UAC +
    ASA + lõi, writer + chìa Google (mã), send_email, overhead, config/*autopilot*.json, projects.json, control +
    product_core của sản phẩm (cả hai thuộc mã khoá control)."""
    root = Path(paths.repo_root()).resolve()
    own: list[str] = list(WRITE_PATH_FILES)
    for p in (paths.control_path(code), _core_path(code)):
        if p is None:
            continue
        try:
            own.append(Path(p).resolve().relative_to(root).as_posix())
        except (ValueError, OSError):
            continue
    return WRITE_PATH_PREFIXES, tuple(own)


def is_write_path(rel: str, code: str) -> bool:
    r = str(rel or "").replace("\\", "/").lstrip("/").strip('"')
    if "/__pycache__/" in f"/{r}" or r.endswith(".pyc"):
        return False
    from autopilot_core.runner import is_os_junk   # rác Finder (.DS_Store, ._*) — không phải code (máy Mac)
    if is_os_junk(r):
        return False
    pre, files = write_paths_for(code)
    return r.startswith(pre) or r in files or bool(_AUTOPILOT_CONFIG_RE.match(r))


def write_path_state(code: str, *, repo: Optional[Path] = None, dirty: Optional[list[str]] = None) -> dict:
    """G05 (D5): {"ok": bool, "dirty": [file đường ghi sửa dở / chưa theo dõi], "error": str}. `dirty` tiêm được
    (selftest); không thì `git status` của repo (autopilot_core.runner.dirty_paths). Đọc git lỗi → ok False + error
    (fail-closed: lượt đó chỉ giảm/phanh/DUNG — không bao giờ chặn phanh)."""
    if dirty is None:
        from autopilot_core import runner as CR
        dirty = CR.dirty_paths(Path(repo or paths.repo_root()))
    if dirty is None:
        return {"ok": False, "dirty": [], "error": "không đọc được git status — không chứng minh được mã đang chạy "
                                                   "ứng với một commit"}
    bad = sorted({str(p).replace("\\", "/") for p in dirty if is_write_path(p, code)})
    return {"ok": not bad, "dirty": bad, "error": ""}


def load_bundle(code: str, *, now: datetime, ledger_state: Any = None, ledger_lines: Optional[list] = None,
                org_holders: Any = None) -> M.Bundle:
    """Bundle của sản phẩm. `ledger_lines` = dòng sổ (đã kiểm chuỗi) để đọc dòng IMPORT (bàn giao — bot máy cũ); None
    mà có ledger_state → đọc dòng IMPORT ở paths.ledger_dir(code). `org_holders` = số máy / tập machine_id / hàm trả tập
    đang giữ khoá ASA trên các sản phẩm cùng org (D7); None → autopilot_core.claims.active_holders (ref đã fetch)."""
    org, adam = product_ids(code)
    tuned = None
    if ledger_state is not None:
        mem = getattr(ledger_state, "memory", None) or {}
        tuned = mem.get("tuned") if isinstance(mem, dict) else None
    policy = load_policy(code, tuned=tuned)
    control = load_control(code)
    tz = control.get("org_timezone") or policy["global"].get("org_timezone_default") or "UTC"
    month = _local_date(now, tz).strftime("%Y-%m")
    budget = resolve_budget(control, month)

    from asa_autopilot.core import activation, kill   # import trễ: lõi dựng song song
    ppl = approval_people()
    # D3: danh tính máy KHÔNG vào mã băm nào. policy_extra chỉ còn approval_people (KIỂM TOÁN — mã policy không thuộc
    # khoá: đổi always_cc / super_approvers ghi POLICY_UPDATE; super_approvers còn nằm trong mã KHOÁ approvers dưới đây).
    extra: dict = {"approval_people": ppl} if ppl and any(ppl.get(k) for k in ppl) else {}
    lock = approvers_lock(control, ppl, product=code)
    try:
        hashes = activation.compute_hashes(control_path=paths.control_path(code), policy_path=paths.policy_path(),
                                           engine_paths=engine_paths(), approvers_path=None,
                                           policy_extra=extra or None, approvers_lock=lock)
    except (FileNotFoundError, ValueError) as e:
        raise M.ConfigError(f"Không băm được control/policy/engine: {e}") from e
    core, core_reason, core_status, core_sha = load_core(code)
    check_control_core(control, core)
    # product_core băm CHUNG với control: đặc tính cốt lõi là khai báo riêng sản phẩm như KPI/ngân sách (bất biến 4).
    # Cùng lý do: băm CHUNG các khoá config/asa_portfolio.json mà bộ trừ tên đối thủ/app anh em của product_core đọc
    # (đồng bộ UAC config.control_sha) — xoá file hay bỏ một tên đối thủ đổi điều G31 bảo vệ → về SHADOW.
    hashes = dict(hashes)
    # + khai báo PHÂN LOẠI camp (taxonomy tên của sản phẩm + brand_tokens) — đổi chúng đổi loại camp → đổi luật được
    # chạy, nên cũng về SHADOW (trước 11/11/2026 không nằm trong mã băm nào)
    hashes["control"] = combine_control_hash(hashes["control"], core_sha, brand_filter_sha(), classification_sha(code))
    try:
        killed, _reason = kill.is_killed(policy=policy, state=ledger_state if ledger_state is not None else _NoLedger(),
                                         kill_file=paths.kill_file(code))
    except Exception:  # noqa: BLE001 — đọc lỗi = coi như dừng
        killed = True
    activated = False
    if ledger_state is not None:
        try:
            # D5: chỉ mã KHOÁ (control + approvers) — code/policy mới áp ngay, KILL sau ACTIVATE vẫn thắng
            activated = bool(activation.is_lock_activated(ledger_state, hashes))
        except Exception:  # noqa: BLE001
            activated = False
    # bàn giao (D4) + bot hiệu lực (D7) + trần org chia theo số máy (D7) — tiêm SAU khi băm (không đổi mã)
    from asa_autopilot import handover as HO
    if ledger_lines is not None:
        info = HO.import_info(ledger_lines)
    elif ledger_state is not None:
        info = HO.import_info_from_dir(paths.ledger_dir(code))
    else:
        info = HO.import_info([])
    _inject_bot_ids(policy, control, org, info)
    _inject_org_cap(policy, org, org_holders)
    tz_ok, _tz_why = org_timezone_verified(control)
    # A3: múi giờ org chưa đối chiếu với Apple → không bao giờ LIVE (mọi mốc ngày/tháng của trần + nhịp chi dựa vào nó)
    # D6: hai hộp thư UAC/ASA khác nhau KHÔNG còn hạ SHADOW (mailbox_conflict chỉ là thông tin cho preflight/báo cáo).
    # product_core thiếu/sai → không bao giờ LIVE (SPEC v2 §A): guard gỡ/giảm từ khoá không có căn cứ bảo vệ
    core_ok = core is not None
    mode = M.Mode.OFF if killed else (M.Mode.LIVE if (activated and tz_ok and core_ok) else M.Mode.SHADOW)
    return M.Bundle(product=code, policy=policy, control=control, hashes=hashes, activated=activated, mode=mode,
                    org_id=org, adam_id=adam, currency=str(control["currency"]), timezone=tz,
                    kpi_cpi=float(control["kpi_cpi"]), budget_month=budget, timezone_verified=tz_ok,
                    core=core, core_reason=core_reason, core_status=core_status)


LOCK_KEYS = ("control", "approvers")      # = autopilot_core.activation.LOCK_KEYS (selftest đối chiếu)


def lock_hashes(bundle: Any) -> dict:
    """Phần KHOÁ của bundle.hashes — phạm vi mã KICHHOAT + so khớp dòng ACTIVATE (run.command_needs/_scope_current)."""
    from autopilot_core import activation as CA
    return CA.lock_hashes(getattr(bundle, "hashes", None) or {})


def lock_matches(recorded: Any, bundle: Any) -> bool:
    """Mã KHOÁ của dòng ACTIVATE / phạm vi mã đã cấp khớp mã khoá hiện hành của bundle."""
    from autopilot_core import activation as CA
    return CA.lock_matches(recorded or {}, getattr(bundle, "hashes", None) or {})


CORE_MISSING_SHA = "missing"


def combine_control_hash(control_sha: str, core_sha: Optional[str], brand_sha: Optional[str] = None,
                         class_sha: Optional[str] = None) -> str:
    """Mã băm "control" hiệu lực = sha256(control ‖ product_core [‖ bộ trừ tên brand] [‖ khai báo phân loại camp]).
    File core thiếu → "missing" (vẫn băm, để thêm file sau cũng đổi mã băm). `brand_sha` (brand_filter_sha) /
    `class_sha` (classification_sha) None → bỏ phần đó (cách băm cũ)."""
    import hashlib
    s = "%s|product_core:%s" % (control_sha, core_sha or CORE_MISSING_SHA)
    if brand_sha is not None:
        s += "|brand_filter:%s" % brand_sha
    if class_sha is not None:
        s += "|classification:%s" % class_sha
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def classification_sha(code: str) -> str:
    """sha256 khai báo PHÂN LOẠI camp mà engine đọc cho sản phẩm `code` (gốc hiện hành; gốc giả khi selftest):
    campaign_taxonomy HIỆU LỰC của config/paid_ads_engines.json (khối mã, không có → _default — đúng facts.taxonomy_for)
    + brand_tokens của MỌI mã trong config/projects.json (diagnose.load_brands: token của mã là brand chủ, của mã khác là
    app anh em — suy cấu trúc đọc cả hai). Alias brand ở config/asa_portfolio.json đã nằm trong brand_filter_sha.
    Khoá khác của hai file đổi KHÔNG làm đổi mã băm. Thiếu file → "missing"; hỏng → "invalid" (vẫn băm, fail-closed)."""
    import hashlib
    try:
        p = Path(paths.repo_root()) / "config" / "paid_ads_engines.json"
        raw = json.loads(p.read_text(encoding="utf-8-sig"))
        tax = (raw.get("campaign_taxonomy") or {}) if isinstance(raw, dict) else None
        if not isinstance(tax, dict):
            return "invalid"
        block = tax.get(code) or tax.get("_default") or []
    except FileNotFoundError:
        block = "missing"
    except Exception:  # noqa: BLE001
        return "invalid"
    try:
        reg = _registry()
        tokens = {c: reg.project_field_or_none("brand_tokens", c) for c in sorted(reg.project_codes())}
    except Exception:  # noqa: BLE001
        return "invalid"
    body = json.dumps({"campaign_taxonomy": block, "brand_tokens": tokens}, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"))
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


# Khoá của config/asa_portfolio.json mà autopilot_core.product_core.BrandFilter đọc (tên đối thủ, app anh em, brand
# chủ) — cùng bộ khoá với uac_autopilot.config.BRAND_FILTER_KEYS.
BRAND_FILTER_KEYS = ("rival_brand_terms", "sibling_brand_aliases", "owner_brand_aliases")


def brand_filter_sha() -> str:
    """sha256 các khoá BRAND_FILTER_KEYS của config/asa_portfolio.json ở gốc hiện hành (gốc giả khi selftest);
    thiếu file → "missing", hỏng/không phải object → "invalid". Khoá khác của file đổi KHÔNG làm đổi mã băm."""
    try:
        p = Path(paths.repo_root()) / "config" / "asa_portfolio.json"
        raw = json.loads(p.read_text(encoding="utf-8-sig"))
        if not isinstance(raw, dict):
            return "invalid"
        body = json.dumps({k: raw.get(k) for k in BRAND_FILTER_KEYS}, ensure_ascii=False, sort_keys=True,
                          separators=(",", ":"))
        import hashlib
        return hashlib.sha256(body.encode("utf-8")).hexdigest()
    except FileNotFoundError:
        return "missing"
    except Exception:  # noqa: BLE001
        return "invalid"


def brand_filter_error(core: Any) -> str:
    """Lý do bộ trừ tên đối thủ/app anh em của product_core không dùng được ('' = dùng được). Thiếu
    config/asa_portfolio.json thì product_core vẫn nạp (chỉ cảnh báo) nhưng bộ trừ RỖNG → keyword mang tên đối thủ/app
    anh em/brand chủ bị đếm vào độ phủ cốt lõi, G31 âm thầm nới (phản biện v2 A, đồng bộ UAC copy_gate.build_context)."""
    bf = getattr(core, "brands", None)
    if bf is None or not list(getattr(bf, "exclude", None) or []):
        return ("danh sách tên đối thủ/app anh em (config/asa_portfolio.json) thiếu hoặc trống — không trừ được tên "
                "đối thủ khỏi độ phủ keyword cốt lõi")
    errs = list(getattr(bf, "errors", None) or [])
    if errs:
        return "danh sách tên đối thủ/app anh em đọc lỗi: " + "; ".join(errs)[:200]
    return ""


def load_core(code: str) -> tuple[Any, str, Optional[str], str]:
    """(ProductCore | None, lý do không dùng được, status, sha256 nội dung đã chuẩn hoá xuống dòng).

    Không bao giờ ném: thiếu/hỏng/sai nội dung → (None, lý do, status, sha) — engine chạy SHADOW + nêu lý do."""
    from autopilot_core import activation, product_core as PC
    root = paths.repo_root()
    try:
        res = PC.load(code, root=root)
    except Exception as e:  # noqa: BLE001 — load() không ném; phòng hờ: đọc lỗi = không dùng được
        return None, f"đặc tính cốt lõi sản phẩm không nạp được: {type(e).__name__}: {e}"[:400], None, CORE_MISSING_SHA
    try:
        sha = activation.file_hash(res.path) if Path(res.path).is_file() else CORE_MISSING_SHA
    except OSError:
        sha = CORE_MISSING_SHA
    if not res.ok or res.core is None:
        return None, res.reason or "đặc tính cốt lõi sản phẩm không dùng được", res.status, sha
    bf_err = brand_filter_error(res.core)
    if bf_err:
        # fail-closed (đồng bộ UAC copy_gate.build_context): core không dùng được → SHADOW + G31 chặn gỡ/giảm từ khoá
        return None, f"đặc tính cốt lõi sản phẩm không dùng được: {bf_err}", res.status, sha
    return res.core, "", res.status, sha
