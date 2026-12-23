"""classify — AUTO / T1 / T2 / T3 / MANUAL / CẤM (§5 của plan) + trạng thái đầu của action. Chủ: decide.

Hợp đồng: contract.md §4.9. Thuần. Lớp tính theo VƯỢT CHI LUỸ KẾ SAU hành động (không theo hành động lẻ).
Lớp cuối = max_class(lớp theo luật §5, lớp theo tCPA/KPI, lớp theo vượt chi, lớp theo sản phẩm không chất lượng
cấp camp (control.no_campaign_quality_policy), iOS → tối thiểu T1, lần chạm đầu camp → T1, đổi ngược chiều
trong 28 ngày → T1). tCPA > 1,2 × KPI, đòn bẩy ngoài allowed_levers, camp không khai → FORBIDDEN.

Trần cứng (bước ngân sách/tCPA, tCPA ≤ k × KPI) là hằng số của writer — đọc thẳng từ module writer
(`hard_caps()`), không lặp lại số ở đây; đọc lỗi → CẤM. Mọi ngưỡng khác đọc từ PolicyBundle.

SPEC v3 (LuongTD cấp quyền 11/11/2026 — tạo / tạm dừng / bật lại, KHÔNG BAO GIỜ xoá; ngân sách v3), §A.8 + §B:
- `control` là bản HIỆU LỰC (config.effective_control, I19): camp máy tạo đã nằm trong `campaigns` (registered=True).
- Tạo (campaign_clone / ad_group_create, không chi tiền): trong khuôn (ô opt-in, trong trần policy) → AUTO + VETO
  `structure.veto_minutes_create`; ô chưa opt-in hoặc vượt trần policy (còn trong trần writer) → T1; thiếu đòn bẩy /
  vượt trần writer / policy tắt đổi khung → CẤM.
- Tạm dừng (camp / ad group / ad) → AUTO, trừ "cái cuối cùng" (camp ENABLED cuối của ô, ad group ENABLED cuối của
  camp, ad group cuối mang chủ đề cốt lõi, STRUCT_OVERLAP_PAUSE trên ad group do người tạo) → T1; không đọc được cây
  live (`tree`) để loại trừ → T1. Bật → như tăng ngân sách với `evidence.delta_spend_day` (I3); luật đổi khung / test
  thiếu số → CẤM (không bao giờ coi là 0). R3_REENABLE giữ T1. Bật lại thực thể test đã đóng / người đã dừng → CẤM.
- Ngân sách v3: R5_BUDGET_TRIM, R4_BUDGET_DOWN → AUTO (cắt > auto_caps.budget_down_pct so với chi thực → T1);
  R4_SCALE_PROPOSE → T1; R4_SCALE_BUDGET có evidence.precedent_block hoặc evidence.cum28_x > × 1,5 → T1, > × 2,0 → CẤM;
  +≤ scale_v3.quality_missing_max_step_pct khi chất lượng MẤT DỮ LIỆU không bị nâng T1 vì chất lượng (§B.3.3).
"""
from __future__ import annotations

import functools
import sys
from datetime import date, datetime, time as dtime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402

A = T.ActionClass
F = T.Field
R = T.RuleId
_TOL = 1e-6
BRAKE_RULES = frozenset({R.R1_BRAKE, R.INTEGRITY_BRAKE})
PRESSURE_RULES = frozenset({R.R6_PRESSURE, R.R6_PULL_TO_CAP, R.R6_SLACK})
REALLOC_RULES = frozenset({R.R8_REALLOC_CUT, R.R8_REALLOC_ADD})
# SPEC v3 §A.5.3-e: R3_PAUSE (tạm dừng = AUTO trừ "cái cuối cùng") và R5_BUDGET_TRIM (cắt phần ngân sách không tiêu —
# không đổi chi) rời tập luôn-T1.
ALWAYS_T1_RULES = frozenset({R.R2_QUALITY_CUT})
STATUS_FIELDS = frozenset({F.STATUS}) | T.ENTITY_STATUS_FIELDS          # tạm dừng / bật camp, ad group, ad
MONEY_FIELDS = frozenset({F.DAILY_BUDGET, F.TARGET_CPA})
STRUCT_RULES = T.STRUCT_RULES
QUALITY_MISSING_STATES = frozenset({T.QualityState.DATA_MISSING})     # "MẤT DỮ LIỆU" (§B.3.3, §I.2 mục 5)


@functools.lru_cache(maxsize=1)
def hard_caps() -> dict[str, float]:
    """Trần cứng của writer: {'budget_step', 'tcpa_step', 'tcpa_kpi_ratio'} (tỉ lệ). Đọc lỗi → ConfigError."""
    try:
        import google_ads_update as W  # writer — chỉ đọc hằng số, không gọi hàm ghi nào
        return {"budget_step": float(W.MAX_BUDGET_STEP), "tcpa_step": float(W.MAX_TCPA_STEP),
                "tcpa_kpi_ratio": float(W.MAX_TCPA_KPI_RATIO)}
    except Exception as e:  # noqa: BLE001
        raise T.ConfigError(f"Không đọc được trần cứng của writer: {type(e).__name__}: {e}") from e


@functools.lru_cache(maxsize=1)
def struct_hard_caps() -> dict[str, Any]:
    """Trần cứng ĐỔI KHUNG của writer (§A.5.1, §A.9): {"campaigns": {"1d","7d","30d"}, "ad_groups": {…},
    "per_campaign": MAX_AD_GROUPS_PER_CAMPAIGN, "per_clone": MAX_AD_GROUPS_PER_CLONE}. Hằng số writer — không lặp số ở
    đây; đọc lỗi → ConfigError (lệnh tạo bị CẤM: đọc lỗi = từ chối)."""
    try:
        import google_ads_update as W  # writer — chỉ đọc hằng số
        return {"campaigns": {k: int(v) for k, v in dict(W.MAX_NEW_CAMPAIGNS).items()},
                "ad_groups": {k: int(v) for k, v in dict(W.MAX_NEW_AD_GROUPS).items()},
                "per_campaign": int(W.MAX_AD_GROUPS_PER_CAMPAIGN), "per_clone": int(W.MAX_AD_GROUPS_PER_CLONE)}
    except Exception as e:  # noqa: BLE001
        raise T.ConfigError(f"Không đọc được trần đổi khung của writer: {type(e).__name__}: {e}") from e


STRUCT_WINDOWS = {"1d": 1, "7d": 7, "30d": 30}


def struct_created_lines(ledger: Optional[T.LedgerState]) -> list[dict[str, Any]]:
    """Dòng STRUCT_CREATED (dạng dòng sổ) từ LedgerState (phần sổ đã kiểm chuỗi) — đầu vào của autopilot_core.structops."""
    out = []
    for r in (getattr(ledger, "struct_created", None) or []):
        if isinstance(r, Mapping):
            out.append({"event": T.LedgerEvent.STRUCT_CREATED.value, "ts": r.get("_ts"),
                        "detail": {k: v for k, v in r.items() if not str(k).startswith("_")}})
    return out


def create_counts(field_: T.Field, spec: Mapping[str, Any]) -> dict[str, int]:
    """Số thực thể MỘT lệnh tạo sinh ra: {"campaigns", "ad_groups"} (ad group trong camp nhân bản tính vào ad_groups)."""
    n_ag = len([x for x in (spec.get("ad_groups") or []) if isinstance(x, Mapping)])
    if T.Field(field_) is F.CAMPAIGN_CLONE:
        return {"campaigns": 1, "ad_groups": n_ag}
    return {"campaigns": 0, "ad_groups": max(1, n_ag)}


def struct_counts(ledger: Optional[T.LedgerState], as_of: date) -> dict[str, dict[str, int]]:
    """Số camp / ad group máy đã tạo (STRUCT_CREATED) trong cửa sổ 1d / 7d / 30d tính tới hết ngày `as_of` (UTC)."""
    from autopilot_core import structops as S
    lines = struct_created_lines(ledger)
    until = datetime.combine(as_of, dtime(23, 59, 59), tzinfo=timezone.utc)
    out: dict[str, dict[str, int]] = {"campaigns": {}, "ad_groups": {}}
    for w, days in STRUCT_WINDOWS.items():
        since = datetime.combine(as_of - timedelta(days=days - 1), dtime(0, 0), tzinfo=timezone.utc)
        out["campaigns"][w] = S.count_created(lines, kind="campaign", since=since, until=until)
        out["ad_groups"][w] = S.count_created(lines, kind="ad_group", since=since, until=until)
    return out


def create_cap_verdict(field_: T.Field, spec: Mapping[str, Any], ledger: Optional[T.LedgerState], as_of: date,
                       policy: T.PolicyBundle) -> tuple[Optional[str], Optional[str]]:
    """(lý do vượt trần WRITER → CẤM, lý do vượt trần POLICY → T1) cho MỘT lệnh tạo; None = trong trần. Trần policy
    (`structure.caps`) chỉ siết hơn writer. Đọc lỗi → ConfigError (người gọi: CẤM / BLOCK)."""
    hard = struct_hard_caps()
    pol = policy.get("structure.caps")
    if not isinstance(pol, Mapping):
        raise T.ConfigError("Chính sách thiếu khối `structure.caps` (config/uac_autopilot.json).")
    add = create_counts(field_, spec)
    have = struct_counts(ledger, as_of)
    hard_why = soft_why = None
    for kind, label in (("campaigns", "camp"), ("ad_groups", "ad group")):
        if not add[kind]:
            continue
        for w in STRUCT_WINDOWS:
            n = have[kind][w] + add[kind]
            hcap = int(hard[kind][w])
            pcap = int((pol.get(kind) or {}).get(w, hcap))
            if n > hcap and hard_why is None:
                hard_why = f"vượt trần writer {label} mới {w}: {n} > {hcap}"
            elif n > pcap and soft_why is None:
                soft_why = f"vượt trần policy {label} mới {w}: {n} > {pcap}"
    if T.Field(field_) is F.CAMPAIGN_CLONE:
        n = add["ad_groups"]
        if n > int(hard["per_clone"]) and hard_why is None:
            hard_why = f"camp nhân bản có {n} ad group > trần writer {hard['per_clone']}"
        elif n > int(pol.get("per_clone_ad_groups", hard["per_clone"])) and soft_why is None:
            soft_why = f"camp nhân bản có {n} ad group > trần policy {pol.get('per_clone_ad_groups')}"
    return hard_why, soft_why


def _P(policy: T.PolicyBundle, dotted: str) -> Any:
    v = policy.get(dotted)
    if v is None:
        raise T.ConfigError(f"Chính sách thiếu khoá `{dotted}` (config/uac_autopilot.json).")
    return v


def _f(x: Any) -> Optional[float]:
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _d(x: Any) -> Optional[date]:
    if isinstance(x, datetime):
        return x.date()
    if isinstance(x, date):
        return x
    try:
        return datetime.fromisoformat(str(x)).date()
    except (TypeError, ValueError):
        try:
            return date.fromisoformat(str(x)[:10])
        except (TypeError, ValueError):
            return None


def k_envelope(cell: Optional[T.CellMetrics]) -> Optional[float]:
    """Phong bì tháng của máy theo phanh LTV/CAC = kế hoạch × min(1, k) (value_guard; §B.3.4) khi k siết thật (< kế
    hoạch); không áp k → None."""
    if cell is None:
        return None
    mb, eff = _f(cell.monthly_budget), _f(getattr(cell, "monthly_budget_eff", None))
    if mb is None or eff is None or eff <= 0 or eff >= mb - _TOL:
        return None
    return eff


def overspend_after(proposal: T.Proposal, cell: T.CellMetrics, *, base: Optional[float] = None) -> Optional[float]:
    """% vượt chi luỹ kế tháng của ô SAU hành động (dự phóng tháng ÷ trần − 1, đơn vị %); None nếu ô không hợp lệ.
    `base` = trần dùng làm mẫu số (mặc định kế hoạch tháng gốc; money F1: phong bì k cho lệnh bật / gia hạn).

    Δchi/ngày: evidence['delta_spend_day'] (policy tính cho tCPA theo ε) → với ngân sách: sau − trước → tắt camp:
    −chi TB 7 ngày → còn lại 0. Nhân số ngày còn lại của tháng rồi cộng vào dự phóng tháng của ô.

    SPEC v3 (I3): lệnh của luật đổi khung / test (STRUCT_RULES) và đòn cấu trúc (bật ad group / ad, hạn camp) KHÔNG
    lùi về chi TB 7 ngày hay 0 khi thiếu `delta_spend_day` → None (người gọi: lệnh tăng → CẤM). Lệnh tạo: Δ = 0 (tạo
    ở trạng thái không chi tiền)."""
    if cell is None or not cell.valid or not _f(cell.monthly_budget) or cell.projected_month_spend is None:
        return None
    ev = proposal.evidence or {}
    delta = _f(ev.get("delta_spend_day"))
    if delta is None and proposal.field in T.CREATE_FIELDS:
        delta = 0.0
    elif delta is None and (proposal.rule_id in STRUCT_RULES or proposal.field in T.STRUCT_FIELDS):
        return None
    elif delta is not None and (proposal.rule_id in STRUCT_RULES or proposal.field in T.STRUCT_FIELDS):
        # money F3: bật camp test — phần giữ chỗ đã nằm trong dự phóng ô thì không cộng lần hai (Δ vẫn = ngân sách live);
        # gia hạn camp test (T_EXTEND) — chi của camp test đang chạy đã nằm trong dự phóng ô (vòng chốt)
        delta = max(0.0, delta - T.test_reserve_offset(proposal, cell) - T.extend_offset(proposal, cell))
    if delta is None:
        if proposal.field is F.DAILY_BUDGET:
            b, a = _f(proposal.before), _f(proposal.after)
            delta = (a - b) if a is not None and b is not None else None
        elif proposal.field is F.STATUS:
            spend = _f(ev.get("spend_avg7")) or 0.0
            delta = -spend if str(proposal.after).upper() == "PAUSED" else spend
        else:
            delta = 0.0
    if delta is None:
        return None
    remaining = max(0, int(cell.days_in_month) - int(cell.days_elapsed))
    proj = float(cell.projected_month_spend) + delta * remaining
    den = float(base) if base is not None and base > 0 else float(cell.monthly_budget)
    return round((proj / den - 1.0) * 100.0, 4)


def _platform(proposal: T.Proposal, ctx: T.ProductCtx, control: T.ControlFile) -> Optional[T.Platform]:
    c = control.cells.get(proposal.cell or "")
    if c is not None:
        return c.platform
    return ctx.app_ids.get(proposal.app_id)


def _quality(proposal: T.Proposal, quality: Mapping[str, T.QualityVerdict]) -> Optional[T.QualityVerdict]:
    v = quality.get(proposal.campaign_id)
    if v is not None and v.state is not T.QualityState.NOT_MEASURED and v.level is not T.QualityLevel.CELL:
        return v
    cv = quality.get(f"cell:{proposal.cell}") if proposal.cell else None
    return cv if cv is not None else v


def _campaign_quality_level(proposal: T.Proposal, ctx: T.ProductCtx,
                            quality: Mapping[str, T.QualityVerdict]) -> T.QualityLevel:
    v = quality.get(proposal.campaign_id)
    if v is not None and v.level is T.QualityLevel.CAMPAIGN and v.state is not T.QualityState.NOT_MEASURED:
        return T.QualityLevel.CAMPAIGN
    if ctx.quality_level is T.QualityLevel.CAMPAIGN and v is None:
        return T.QualityLevel.CAMPAIGN
    return T.QualityLevel.CELL if ctx.quality_level is not T.QualityLevel.NONE else T.QualityLevel.NONE


def _bot_changes(ledger: T.LedgerState, cid: str, field_: F, as_of: date, days: int) -> list[T.ChangeRecord]:
    out = []
    for c in ledger.changes:
        if c.campaign_id != cid or c.actor_kind != "bot" or T.Field(c.field) is not field_:
            continue
        d = _d(c.ts)
        if d is not None and 0 <= (as_of - d).days <= days:
            out.append(c)
    return sorted(out, key=lambda c: str(c.ts))


def _touched(ledger: T.LedgerState, cid: str) -> bool:
    done = T.APPLIED_STATES | {T.ActionState.ROLLED_BACK, T.ActionState.REVERTED_BY_HUMAN}
    if any(a.proposal.campaign_id == cid and a.state in done for a in ledger.actions.values()):
        return True
    return any(c.campaign_id == cid and c.actor_kind == "bot" for c in ledger.changes)


# ----------------------------------------------------------------------------- đổi khung (SPEC v3 §A.8)
def struct_enable_delta(field_: "T.Field | str", *, camp_budget: Any, camp_status: Any = None,
                        camp_spend_avg7: Any = None) -> Optional[float]:
    """`evidence.delta_spend_day` của lệnh BẬT thực thể máy tạo (I3, §A.8) — luật đổi khung (structure / testing_uac)
    gọi hàm này khi dựng đề xuất: bật camp = ngân sách ngày LIVE của camp; bật ad group / ad trong camp ĐANG CHẠY =
    max(0, ngân sách ngày camp − chi TB 7 ngày camp); camp chứa đang tạm dừng → 0 (bật camp mới là lệnh riêng). Thiếu
    số để tính → None (classify: CẤM — không bao giờ coi là 0)."""
    f = T.Field(field_)
    b = _f(camp_budget)
    if f is F.STATUS:
        return b if b is not None and b > 0 else None
    if f not in T.ENTITY_STATUS_FIELDS:
        return None
    st = str(camp_status or "").strip().upper()
    if not st:
        return None
    if st != "ENABLED":
        return 0.0
    s = _f(camp_spend_avg7)
    if b is None or b <= 0 or s is None or s < 0:
        return None
    return max(0.0, b - s)


def spec_of(p: T.Proposal) -> dict[str, Any]:
    """Spec JSON của lệnh tạo (after.spec — hợp đồng sổ I5); không phải lệnh tạo / sai dạng → {}."""
    af = p.after if isinstance(p.after, Mapping) else {}
    sp = af.get("spec")
    return dict(sp) if isinstance(sp, Mapping) else {}


def entity_of(p: T.Proposal) -> tuple[Optional[str], Optional[str]]:
    """(ad_group_id, ad_id) đích của lệnh trạng thái ad group / ad (thực thể nằm trong giá trị — hợp đồng I5)."""
    for v in (p.after, p.before):
        if isinstance(v, Mapping) and v.get("ad_group_id"):
            return str(v.get("ad_group_id")), (str(v.get("ad_id")) if v.get("ad_id") else None)
    return None, None


def _status_val(v: Any) -> str:
    if isinstance(v, Mapping):
        v = v.get("status")
    return str(v or "").strip().upper()


def _same_entity(c: T.ChangeRecord, p: T.Proposal) -> bool:
    """ChangeRecord trên ĐÚNG thực thể của đề xuất (camp; ad group / ad nằm trong giá trị)."""
    if str(c.campaign_id) != str(p.campaign_id):
        return False
    try:
        if T.Field(c.field) is not T.Field(p.field):
            return False
    except ValueError:
        return False
    if p.field in T.ENTITY_STATUS_FIELDS:
        ag, ad = entity_of(p)
        cv = c.after if isinstance(c.after, Mapping) else (c.before if isinstance(c.before, Mapping) else {})
        return str(cv.get("ad_group_id") or "") == str(ag or "") and (
            p.field is not F.AD_STATUS or str(cv.get("ad_id") or "") == str(ad or ""))
    return True


def human_paused(ledger: Optional[T.LedgerState], p: T.Proposal) -> bool:
    """Lần đổi trạng thái gần nhất của đúng thực thể này là NGƯỜI tạm dừng (I12: không bao giờ tự bật lại)."""
    last = None
    for c in sorted((getattr(ledger, "changes", None) or []), key=lambda c: str(c.ts)):
        if _same_entity(c, p):
            last = c
    return last is not None and str(last.actor_kind).lower() != "bot" and _status_val(last.after) == "PAUSED"


def test_closed(ledger: Optional[T.LedgerState], p: T.Proposal, decl: Optional[T.ManagedCampaign]) -> bool:
    """Thực thể test đã có lệnh TẠM DỪNG thành công của máy (I21: không bật lại camp / ad group test đã đóng)."""
    is_test_camp = decl is not None and decl.registered and decl.purpose == "test"
    ag, _ad = entity_of(p)
    is_test_ag = False
    if decl is not None and ag:
        d_ag = decl.ad_group(ag)
        rec = next((r for r in (getattr(ledger, "struct_created", None) or [])
                    if ag in [str(x) for x in (r.get("ad_group_ids") or [])]), None)
        is_test_ag = bool(rec and rec.get("purpose") == "test") or bool(d_ag and d_ag.registered and is_test_camp)
    if p.field is F.STATUS and not is_test_camp:
        return False
    if p.field in T.ENTITY_STATUS_FIELDS and not (is_test_ag or is_test_camp):
        return False
    for c in (getattr(ledger, "changes", None) or []):
        if str(c.actor_kind).lower() == "bot" and _same_entity(c, p) and _status_val(c.after) == "PAUSED":
            return True
    return False


def _core_theme_names(control: T.ControlFile) -> Optional[set[str]]:
    core = getattr(control, "product_core", None)
    if core is None:
        return None
    return {str(getattr(th, "name", "")) for th in (getattr(core, "themes", None) or []) if getattr(th, "name", "")}


def pause_t1_reasons(p: T.Proposal, control: T.ControlFile, tree: Optional[T.LiveTree]) -> list[str]:
    """Ngoại lệ T1 của dòng tạm dừng (§A.8, UAC): camp ENABLED cuối cùng của ô · ad group ENABLED cuối cùng của camp ·
    ad group cuối cùng mang chủ đề cốt lõi trong camp · ad cuối cùng đang chạy của camp · STRUCT_OVERLAP_PAUSE trên ad
    group do NGƯỜI tạo. Không đọc được cây live để loại trừ → một lý do T1 (chiều an toàn: hỏi người, không chặn)."""
    out: list[str] = []
    cid = str(p.campaign_id)
    if tree is None or cid not in (tree.campaigns or {}):
        return [f"không đọc được cây live của camp {cid} — không loại trừ được 'cái cuối cùng' nên cần người duyệt"]
    if p.field is F.STATUS:
        mates = [c for c, mc in (control.campaigns or {}).items() if mc.cell == p.cell and c != cid]
        enabled = [c for c in mates if str(getattr(tree.campaigns.get(c), "status", "") or "").upper() == "ENABLED"]
        if not enabled:
            out.append(f"dừng camp ENABLED cuối cùng của ô {p.cell}")
        return out
    camp = tree.campaigns[cid]
    ag, ad = entity_of(p)
    if not ag:
        return ["lệnh trạng thái ad group / ad không ghi ad group đích"]
    if p.field is F.AD_GROUP_STATUS:
        others = [g for a, g in camp.ad_groups.items() if a != ag and str(g.status).upper() == "ENABLED"]
        if not others:
            out.append(f"dừng ad group ENABLED cuối cùng của camp {cid}")
        core = _core_theme_names(control)
        node = camp.ad_groups.get(ag)
        decl = (control.campaigns or {}).get(cid)
        d_ag = decl.ad_group(ag) if decl is not None else None
        kc = set(node.key_content if node is not None else ()) | set(d_ag.key_content if d_ag is not None else ())
        if d_ag is not None and d_ag.mixed and core:
            kc |= core
        if core is None and kc:
            out.append("không đọc được chủ đề cốt lõi (product_core) — không loại trừ được ad group cốt lõi cuối")
        for th in sorted(kc & (core or set())):
            if not any(th in set(g.key_content) for g in others):
                out.append(f"dừng ad group ENABLED cuối cùng mang chủ đề cốt lõi '{th}' trong camp {cid}")
        if p.rule_id is R.STRUCT_OVERLAP_PAUSE and not (d_ag is not None and d_ag.registered):
            out.append("STRUCT_OVERLAP_PAUSE trên ad group do người tạo")
        return out
    # AD_STATUS: ad cuối cùng đang chạy của camp
    live_ads = [x for g in camp.ad_groups.values() if str(g.status).upper() == "ENABLED" for x in g.ads
                if str(x.status).upper() == "ENABLED" and str(x.ad_id) != str(ad or "")]
    if not live_ads:
        out.append(f"dừng ad ENABLED cuối cùng của camp {cid}")
    return out


def create_scope(p: T.Proposal, control: T.ControlFile, policy: T.PolicyBundle
                 ) -> tuple[Optional[str], Optional[str]]:
    """(lý do CẤM, lý do T1) theo khuôn khai báo của một lệnh tạo (§A.8): policy `structure.enabled`; opt-in của ô
    (`structure.allow_create` + `create_campaign` cho camp chuyên đề; `allow_test` cho test). (None, None) = trong
    khuôn."""
    f = T.Field(p.field)
    if policy.get("structure.enabled") is not True:
        return "policy structure.enabled ≠ true — máy không tạo (việc tay)", None
    spec = spec_of(p)
    purpose = str(spec.get("purpose") or "")
    if purpose in ("test", "merge"):          # test theo yêu cầu (+ ad group gộp của test thắng) — ô cha opt-in test
        cell = control.cells.get(p.cell or "")
        if cell is None:
            return f"ô cha {p.cell} không có trong control", None
        if not cell.structure.allow_test:
            return None, f"ô {p.cell} chưa opt-in test (structure.allow_test) — cần DUYET"
        return None, None
    if f is F.CAMPAIGN_CLONE:
        tgt = control.cells.get(str(spec.get("cell") or ""))
        if tgt is None:
            return f"ô đích {spec.get('cell')!r} của camp nhân bản không có trong control", None
        if not (tgt.structure.allow_create and tgt.structure.create_campaign):
            return None, f"ô {tgt.cell} chưa opt-in tạo camp (structure.allow_create + create_campaign) — cần DUYET"
        return None, None
    decl = (control.campaigns or {}).get(str(p.campaign_id))
    cell = control.cells.get(decl.cell) if decl is not None else None
    if cell is None:
        return f"camp chứa {p.campaign_id} không gắn ô hợp lệ", None
    if not cell.structure.allow_create:
        return None, f"ô {cell.cell} chưa opt-in tạo ad group (structure.allow_create) — cần DUYET"
    return None, None


def classify(proposal: T.Proposal, *, ctx: T.ProductCtx, control: T.ControlFile, policy: T.PolicyBundle,
             cells: Mapping[str, T.CellMetrics], quality: Mapping[str, T.QualityVerdict], ledger: T.LedgerState,
             as_of: date, integrity: Optional[T.IntegrityResult] = None,
             tree: Optional[T.LiveTree] = None) -> T.Classification:
    """Phân lớp một đề xuất (veto_minutes = auto_caps.veto_minutes cho AUTO tăng; structure.veto_minutes_create cho
    AUTO tạo). `integrity` (tuỳ chọn): pha dựng lại nền sau khi đổi conversion_action (conv_action_rebuild) → tăng / ép
    giá tối thiểu T2 (plan §3.1). `control` nên là bản hiệu lực (config.effective_control). `tree` (tuỳ chọn, facts
    `with_tree=True`): cây live để nhận "cái cuối cùng" khi tạm dừng — thiếu → tạm dừng ở T1."""
    p = proposal
    classes: list[A] = []
    reasons: list[str] = []

    def need(cls: A, why: str) -> None:
        classes.append(cls)
        reasons.append(f"{cls.value}: {why}")

    def done(over: Optional[float] = None) -> T.Classification:
        final = T.max_class(*classes) if classes else A.AUTO
        veto = None
        if final is A.AUTO and p.direction is T.Direction.UP:
            veto = int(_P(policy, "auto_caps.veto_minutes"))
        elif final is A.AUTO and p.field in T.CREATE_FIELDS:
            veto = int(_P(policy, "structure.veto_minutes_create"))
        if final is A.AUTO and not reasons:
            reasons.append("AUTO: trong mọi trần AUTO")
        return T.Classification(action_class=final, reasons=reasons, overspend_pct_after=over, veto_minutes=veto)

    try:
        caps = hard_caps()
    except T.ConfigError as e:
        need(A.FORBIDDEN, str(e))
        return done()
    if p.product != control.product or p.product != ctx.code:
        need(A.FORBIDDEN, f"đề xuất của sản phẩm {p.product} không thuộc phiên {ctx.code}")
        return done()
    cellm = cells.get(p.cell) if p.cell else None
    t = policy.get("tiers") or {}
    ac = policy.get("auto_caps") or {}

    # ---- đề xuất không ghi (MANUAL / phong bì / ratchet)
    if p.field is None:
        if p.rule_id in T.MANUAL_RULES:
            need(A.MANUAL, "đề xuất cho người làm trên UI" +
                 (" (thử mục tiêu chất lượng cần T2 quyết)" if p.rule_id is R.R9_QUALITY_GOAL else ""))
        elif p.rule_id is R.ENVELOPE_EXPAND:
            pct = _f((p.evidence or {}).get("expand_pct"))
            lim = float(_P(policy, "envelope_expand.t2_max_pct"))
            if pct is None:
                need(A.T3, "không đọc được % mở rộng phong bì")
            else:
                need(A.T2 if pct <= lim + _TOL else A.T3, f"mở rộng phong bì +{pct:g}% (T2 tới +{lim:g}%)")
        elif p.rule_id is R.RATCHET:
            need(A.T3, "ratchet KPI tháng sau")
        elif p.rule_id is R.KPI_REVIEW:
            from uac_autopilot import kpi_feasibility as KF
            cls, why = KF.review_tier(p.evidence or {}, policy)
            need(cls, why + " — máy không bao giờ tự nâng KPI")
        elif p.rule_id in STRUCT_RULES:
            # luật đổi khung / test không ghi được (thiếu media, dưới 50 × tCPA, chưa opt-in…) → việc tay kèm số
            need(A.MANUAL, f"luật {p.rule_id.value}: việc tay — " + (p.manual_text or "máy không tạo / đổi khung"))
        else:
            need(A.FORBIDDEN, f"luật {p.rule_id.value} không có trường ghi")
        return done()
    if p.rule_id in T.MANUAL_RULES:
        need(A.FORBIDDEN, "luật MANUAL không được mang trường ghi")
        return done()

    # ---- phạm vi: camp khai trong control (bản hiệu lực: kể cả camp máy tạo đăng ký qua STRUCT_CREATED), bộ ba khớp,
    # đòn bẩy cho phép, tiền tệ
    decl = control.campaigns.get(p.campaign_id)
    if decl is None:
        why = f"camp {p.campaign_id} không khai trong control (ngoài danh sách cho phép)"
        if str(p.campaign_id) in set(getattr(control, "unmanaged_assign", None) or {}):
            why += " — camp ở unmanaged_assign chỉ tính tải, máy không ghi"
        need(A.FORBIDDEN, why)
        return done()
    if (decl.customer_id, decl.app_id) != (p.customer_id, p.app_id):
        need(A.FORBIDDEN, "bộ ba tài khoản-camp-app không khớp control")
        return done()
    if p.customer_id not in ctx.accounts or p.app_id not in ctx.app_ids:
        need(A.FORBIDDEN, "tài khoản hoặc app không thuộc sản phẩm")
        return done()
    if p.field.value not in [F(x).value for x in decl.allowed_levers]:
        need(A.FORBIDDEN, f"đòn bẩy {p.field.value} ngoài allowed_levers của camp")
        return done()
    if p.currency != control.currency:
        need(A.FORBIDDEN, f"tiền tệ {p.currency} lệch control {control.currency}")
        return done()

    # ---- thay chữ quảng cáo (SPEC v2 §E): lớp theo policy text_swap.class; AUTO = cửa sổ VETO như lệnh tăng
    if p.field is F.TEXT_ASSETS:
        if not list(decl.text_languages or []):
            need(A.FORBIDDEN, "camp chưa khai text_languages — không ghi chữ")
            return done()
        if p.rule_id in T.ROLLBACK_RULES:
            need(A.AUTO, "hoàn chữ về danh sách cũ (chiều an toàn)")
            return done()
        if p.rule_id is not R.TEXT_SWAP:
            need(A.FORBIDDEN, f"luật {p.rule_id.value} không được ghi chữ")
            return done()
        try:
            tc = str(_P(policy, "text_swap.class")).upper()
        except T.ConfigError as e:
            need(A.FORBIDDEN, str(e))
            return done()
        need(A(tc) if tc in ("AUTO", "T1", "T2", "T3") else A.T1, f"thay một dòng chữ (text_swap.class = {tc})")
        if not _touched(ledger, p.campaign_id):
            need(A.T1, "lần đầu chạm vào camp mới khai")
        if f"{p.campaign_id}|{p.field.value}" in ledger.human_owned:
            need(A.T1, "mở lại đòn chữ HUMAN_OWNED")
        final = T.max_class(*classes)
        veto = int(_P(policy, "auto_caps.veto_minutes")) if final is A.AUTO else None
        return T.Classification(action_class=final, reasons=reasons, overspend_pct_after=None, veto_minutes=veto)

    # ---- trần cứng (writer từ chối kể cả khi đã duyệt). KPI của trần cứng + dải bậc = KPI CONTROL (writer tự đọc
    # control) — kpi_override đã DUYET chỉ đổi mục tiêu của engine, không nới trần nào
    kpi = _f(cellm.kpi_cpi) if cellm is not None and cellm.valid else None
    if kpi and cellm is not None and _f(getattr(cellm, "kpi_control", None)):
        kpi = min(kpi, float(cellm.kpi_control))
    up0 = p.direction is T.Direction.UP
    if p.field in T.STRUCT_FIELDS:
        # hợp đồng sổ lệnh cấu trúc (I5, types.validate_struct_values) — sai dạng = không ghi
        errs = T.validate_struct_values(p.field, p.before, p.after, campaign_id=str(p.campaign_id))
        if errs:
            need(A.FORBIDDEN, "lệnh cấu trúc sai hợp đồng: " + "; ".join(errs[:3]))
            return done()
    if p.field in STATUS_FIELDS:
        if _status_val(p.after) not in T.STATUS_VALUES:
            need(A.FORBIDDEN, f"trạng thái {p.after} không được phép (chỉ ENABLED/PAUSED — không bao giờ xoá)")
            return done()
        if up0 and test_closed(ledger, p, decl):
            need(A.FORBIDDEN, "thực thể test đã đóng (máy đã tạm dừng) — không bật lại (I21; TEST mới tạo thực thể mới)")
            return done()
        if up0 and human_paused(ledger, p):
            need(A.FORBIDDEN, "người đã tạm dừng thực thể này — máy không bao giờ tự bật lại (I12)")
            return done()
    elif p.field is F.DAILY_BUDGET and up0 and decl.registered and decl.purpose == "test":
        need(A.FORBIDDEN, "camp test chỉ được giảm ngân sách (I21: khoá đòn bẩy tăng)")
        return done()
    if p.field in T.CREATE_FIELDS:
        forb, soft = create_scope(p, control, policy)
        if forb:
            need(A.FORBIDDEN, forb)
            return done()
        try:
            hard_why, soft_cap = create_cap_verdict(p.field, spec_of(p), ledger, as_of, policy)
        except (T.ConfigError, ValueError) as e:
            need(A.FORBIDDEN, f"không kiểm được trần số lượng tạo: {e}")
            return done()
        if hard_why:
            need(A.FORBIDDEN, hard_why)
            return done()
        if soft:
            need(A.T1, soft)
        if soft_cap:
            need(A.T1, soft_cap + " (còn trong trần writer)")
    elif p.field in STATUS_FIELDS or p.field is F.END_DATE:
        pass
    else:
        b, a = _f(p.before), _f(p.after)
        if b is None or a is None or b <= 0 or a <= 0:
            need(A.FORBIDDEN, "giá trị trước/sau không hợp lệ")
            return done()
        cap = caps["tcpa_step"] if p.field is F.TARGET_CPA else caps["budget_step"]
        step = abs(a / b - 1.0)
        if step > cap + _TOL:
            need(A.FORBIDDEN, f"bước {step * 100:.1f}% vượt trần cứng {cap * 100:.0f}%")
            return done()
        if p.field is F.TARGET_CPA:
            if not kpi:
                need(A.FORBIDDEN, "thiếu KPI tháng của ô — không kiểm được trần tCPA")
                return done()
            if a > caps["tcpa_kpi_ratio"] * kpi + _TOL:
                need(A.FORBIDDEN, f"tCPA {a:g} > {caps['tcpa_kpi_ratio']:g} × KPI ({kpi:g})")
                return done()
    if cellm is None or not cellm.valid:
        if p.rule_id in BRAKE_RULES:
            need(A.T1, "ô không hợp lệ — phanh cần người duyệt")
        else:
            need(A.FORBIDDEN, "ô không hợp lệ (thiếu kế hoạch tháng) — chỉ báo cáo")
            return done()

    up = p.direction is T.Direction.UP
    is_rb = p.rule_id in T.ROLLBACK_RULES
    safety = p.rule_id in BRAKE_RULES or (is_rb and not up)

    # ---- trần luỹ kế 28 ngày (mốc = giá trị trước lần đổi đầu tiên của bot trong cửa sổ)
    if p.field in MONEY_FIELDS and not safety:
        win = int(_P(policy, "anti_oscillation.reverse_window_days"))
        hist = _bot_changes(ledger, p.campaign_id, p.field, as_of, win)
        anchor = _f(hist[0].before) if hist and _f(hist[0].before) else _f(p.before)
        a = float(p.after)
        if anchor:
            if p.field is F.TARGET_CPA:
                dev = abs(a / anchor - 1.0) * 100.0
                if dev > float(ac["cum28_tcpa_total_pct"]) + _TOL:
                    need(A.FORBIDDEN, f"tCPA lệch {dev:.1f}% so với mốc 28 ngày (trần tổng {ac['cum28_tcpa_total_pct']}%)")
                    return done()
                if dev > float(ac["cum28_tcpa_auto_pct"]) + _TOL:
                    need(A.T1, f"tCPA lệch {dev:.1f}% so với mốc 28 ngày (trần AUTO {ac['cum28_tcpa_auto_pct']}%)")
            elif up:
                ratio = a / anchor
                if ratio > float(ac["cum28_budget_total_x"]) + _TOL:
                    need(A.FORBIDDEN, f"ngân sách ×{ratio:.2f} so với mốc 28 ngày (trần tổng ×{ac['cum28_budget_total_x']})")
                    return done()
                if ratio > float(ac["cum28_budget_auto_x"]) + _TOL:
                    need(A.T1, f"ngân sách ×{ratio:.2f} so với mốc 28 ngày (trần AUTO ×{ac['cum28_budget_auto_x']})")

    # ---- lớp theo luật §5
    ev = p.evidence or {}
    step_abs = abs(p.step_pct) if p.step_pct is not None else None
    if ev.get("floor_verdict") == "ALLOW_T1":
        need(A.T1, "lệnh giảm làm volume ô rơi dưới sàn — chỉ chạy vì CPI vượt trần chống đốt tiền, cần người duyệt")
    if p.field in T.CREATE_FIELDS:
        # tạo ở trạng thái KHÔNG chi tiền (I3); bật là lệnh riêng chiều tăng. Ngoài khuôn / vượt trần policy đã nâng T1
        need(A.AUTO, "tạo thực thể ở trạng thái không chi tiền, trong khuôn khai báo (cửa sổ VETO)")
    elif p.field in STATUS_FIELDS or p.field is F.END_DATE:
        if not up:
            if p.field is F.END_DATE:
                need(A.AUTO, "rút ngắn hạn camp phía nền tảng (chiều giảm)")
            else:
                t1 = pause_t1_reasons(p, control, tree)
                for why in t1:
                    need(A.T1, why)
                if not t1:
                    need(A.AUTO, "tạm dừng (chiều giảm, giữ lịch sử — không bao giờ xoá)")
        elif p.rule_id is R.R3_REENABLE:
            need(A.T1, "bật lại camp do R3_PAUSE dừng")
        elif p.rule_id in STRUCT_RULES:
            need(A.AUTO, "bật / gia hạn thực thể máy tạo — phân lớp như lệnh tăng ngân sách (I3)")
        elif not is_rb:
            need(A.T1, f"bật camp / ad group / ad (luật {p.rule_id.value})")
    elif p.rule_id in BRAKE_RULES:
        need(A.AUTO, "phanh")
    elif is_rb and not up:
        need(A.AUTO, "hoàn chiều giảm giá trị cũ của chính bot")
    elif p.rule_id in REALLOC_RULES:
        need(A.AUTO, "dời ngân sách trong ô (tổng không đổi)")
    elif p.rule_id in ALWAYS_T1_RULES:
        need(A.T1, f"luật {p.rule_id.value} luôn cần người duyệt")
    elif p.field is F.DAILY_BUDGET:
        if not up:
            # R5_BUDGET_TRIM (cắt phần ngân sách không tiêu) và R4_BUDGET_DOWN (giảm đối xứng, §B.3.8) đi nhánh này:
            # AUTO khi cắt ≤ auto_caps.budget_down_pct so với CHI THỰC, hơn → T1
            spend = _f(ev.get("spend_avg7"))
            cut = (1.0 - float(p.after) / spend) * 100.0 if spend else step_abs or 0.0
            cut = max(cut, 0.0)
            lim = float(ac["budget_down_pct"])
            what = {R.R5_BUDGET_TRIM: "cắt phần ngân sách không tiêu", R.R4_BUDGET_DOWN: "giảm ngân sách đối xứng"}.get(
                p.rule_id, "giảm ngân sách")
            need(A.AUTO if cut <= lim + _TOL else A.T1, f"{what} {cut:.1f}% so với chi thực (AUTO ≤ {lim:g}%)")
        else:
            lim = float(ac["budget_up_pct"])
            need(A.AUTO if (step_abs or 0.0) <= lim + _TOL else A.T1,
                 f"tăng ngân sách {step_abs or 0:.1f}% (AUTO ≤ {lim:g}%)")
            if p.rule_id is R.R4_SCALE_BEYOND:
                need(A.T2, "SCALE-BEYOND: dự phóng tháng vượt phong bì")
            if p.rule_id is R.R4_SCALE_PROPOSE:
                need(A.T1, "bước ngân sách quá thang +30% — đề xuất cho PIC ô duyệt (§B.3.5)")
            if p.rule_id is R.R4_SCALE_BUDGET:
                if ev.get("precedent_block"):
                    need(A.T1, "cổng tiền lệ CPI biên: CPI biên dự kiến vượt KPI — không tự tăng (§B.3.2b)")
                cx = _f(ev.get("cum28_x"))
                if cx is not None:
                    if cx > float(ac["cum28_budget_total_x"]) + _TOL:
                        need(A.FORBIDDEN, f"luỹ kế 28 ngày ×{cx:.2f} so với ngân sách thấp nhất 28 ngày "
                                          f"(trần tổng ×{ac['cum28_budget_total_x']})")
                        return done()
                    if cx > float(ac["cum28_budget_auto_x"]) + _TOL:
                        need(A.T1, f"luỹ kế 28 ngày ×{cx:.2f} so với ngân sách thấp nhất 28 ngày "
                                   f"(trần AUTO ×{ac['cum28_budget_auto_x']})")
    elif p.field is F.TARGET_CPA:
        if not up:
            if p.rule_id is R.R6_PRESSURE:
                tc = str(ev.get("tier_class") or "T1").upper()
                tstep = abs(_f(ev.get("tier_step_pct")) or 0.0)
                cls = A(tc) if tc in A.__members__ else A.T1
                if step_abs is None or step_abs > tstep + _TOL:
                    cls = T.max_class(cls, A.T1)
                need(cls, f"ép tCPA theo bậc {tc} ({step_abs or 0:.2f}%)")
            elif p.rule_id in (R.R6_SLACK, R.R6_PULL_TO_CAP) or not p.rule_id.value.startswith("R3"):
                auto_lim = float(_P(policy, "pressure.slack_auto_max_pct"))
                need(A.AUTO if (step_abs or 0.0) <= auto_lim + _TOL else A.T1,
                     f"hạ tCPA {step_abs or 0:.1f}% (AUTO ≤ {auto_lim:g}%)")
            else:
                lim = abs(float(_P(policy, "repair.tcpa_step_pct")))
                need(A.AUTO if (step_abs or 0.0) <= lim + _TOL else A.T1, f"sửa tCPA −{step_abs or 0:.1f}%")
        else:
            lim = float(ac["tcpa_up_pct"])
            need(A.AUTO if (step_abs or 0.0) <= lim + _TOL else A.T1, f"tăng tCPA {step_abs or 0:.1f}% (AUTO ≤ {lim:g}%)")
        # dải tCPA/KPI — chỉ lệnh TĂNG: AUTO chỉ khi tCPA mới ≤ trần AUTO (không bao giờ AUTO tới KPI). Lệnh GIẢM tCPA
        # đi về phía an toàn → bậc theo ĐỘ LỚN BƯỚC ở trên (P5, rep_39 §6: KPI đặt quá thấp từng đẩy một lệnh giảm
        # −13% lên T3 chỉ vì tCPA/KPI tuyệt đối còn cao); trần cứng ≤ 1,2 × KPI vẫn kiểm ở trên
        a = float(p.after)
        auto_cap = float(_P(policy, "value.auto_tcpa_cap_x_kpi"))
        r = a / kpi
        if up and r > auto_cap + _TOL:
            if r <= float(t["t1_tcpa_max_x_kpi"]) + _TOL:
                need(A.T1, f"tCPA {r:.3f} × KPI trong ({auto_cap:g}; {t['t1_tcpa_max_x_kpi']}]")
            elif r <= float(t["t2_tcpa_max_x_kpi"]) + _TOL:
                need(A.T2, f"tCPA {r:.3f} × KPI trong ({t['t1_tcpa_max_x_kpi']}; {t['t2_tcpa_max_x_kpi']}]")
            elif r <= float(t["t3_tcpa_max_x_kpi"]) + _TOL:
                need(A.T3, f"tCPA {r:.3f} × KPI trong ({t['t2_tcpa_max_x_kpi']}; {t['t3_tcpa_max_x_kpi']}]")
            else:
                need(A.FORBIDDEN, f"tCPA {r:.3f} × KPI vượt trần T3")
                return done()

    # ---- vượt chi luỹ kế tháng SAU hành động (chỉ hành động làm tăng chi)
    if up and (p.rule_id in STRUCT_RULES or p.field in T.STRUCT_FIELDS) and _f(ev.get("delta_spend_day")) is None:
        need(A.FORBIDDEN, "thiếu số chi tăng (evidence.delta_spend_day) — không bật / gia hạn (I3: không bao giờ coi "
                          "là 0)")
        return done()
    over = overspend_after(p, cellm) if cellm is not None else None
    if up:
        if over is None:
            need(A.T1, "không tính được dự phóng tháng sau hành động")
        elif over > _TOL:
            if over <= float(t["t2_overspend_max_pct"]) + _TOL:
                need(A.T2, f"vượt chi tháng {over:.1f}% sau hành động")
            elif over <= float(t["t3_overspend_max_pct"]) + _TOL:
                need(A.T3, f"vượt chi tháng {over:.1f}% sau hành động")
            else:
                need(A.FORBIDDEN, f"vượt chi tháng {over:.1f}% — quá trần T3")
                return done(over)
        # money F1: lệnh bật / gia hạn thực thể máy tạo / test và R4_SCALE_PROPOSE cũng phải trong phong bì LTV/CAC
        # (kế hoạch × min(1, k)) như R4 — vượt → T2 (như R4_SCALE_BEYOND), không tự chạy
        kenv = k_envelope(cellm)
        if kenv is not None and p.field not in T.CREATE_FIELDS and (
                p.rule_id in STRUCT_RULES or p.field in T.STRUCT_FIELDS or p.rule_id is R.R4_SCALE_PROPOSE):
            over_k = overspend_after(p, cellm, base=kenv)
            if over_k is not None and over_k > _TOL:
                need(A.T2, f"vượt phong bì LTV/CAC (kế hoạch × k = {kenv:,.0f}) {over_k:.1f}% sau hành động")

    # ---- điều kiện AUTO cho lệnh tăng: Android, XANH; nền tảng iOS chỉ đề xuất
    plat = _platform(p, ctx, control)
    elig = policy.get("eligibility") or {}
    auto_plats = [str(x).lower() for x in elig.get("auto_platforms") or []]
    if plat is T.Platform.IOS:
        need(A.T1, "iOS chỉ đề xuất")
    elif plat is None or plat.value not in auto_plats:
        need(A.T1, "nền tảng ngoài danh sách AUTO")
    v = _quality(p, quality)
    qlevel = _campaign_quality_level(p, ctx, quality)
    is_pressure = p.rule_id in PRESSURE_RULES or (p.field is F.TARGET_CPA and not up and not safety)
    if (up and not is_rb) or is_pressure:
        if qlevel is not T.QualityLevel.CAMPAIGN:
            pol = str(control.no_campaign_quality_policy or "T1").upper()
            if pol == "BLOCK":
                need(A.FORBIDDEN, "sản phẩm chưa có chất lượng cấp camp — chính sách BLOCK lệnh tăng/ép")
                return done(over)
            need(A(pol) if pol in ("T1", "T2", "T3") else A.T1,
                 "sản phẩm chưa có chất lượng cấp camp (no_campaign_quality_policy)")
        if up and (v is None or v.state is not T.QualityState.GREEN):
            miss_max = _f(policy.get("scale_v3.quality_missing_max_step_pct"))
            if (p.rule_id is R.R4_SCALE_BUDGET and (v is None or v.state in QUALITY_MISSING_STATES)
                    and miss_max is not None and miss_max > 0 and (step_abs or 0.0) <= miss_max + _TOL):
                reasons.append(f"AUTO: tăng ≤ {miss_max:g}% khi chất lượng MẤT DỮ LIỆU (§B.3.3; +20% vẫn đòi XANH)")
            elif p.rule_id in STRUCT_RULES and (v is None or v.state in QUALITY_MISSING_STATES):
                # thực thể máy tạo chưa từng chạy thì chưa có chất lượng riêng (§A.8: bật = theo phong bì); chất lượng
                # VÀNG / ĐỎ đo được (camp chứa) vẫn nâng T1
                reasons.append("AUTO: bật thực thể máy tạo chưa có số chất lượng riêng — phân lớp theo phong bì (§A.8)")
            else:
                need(A.T1, "lệnh tăng khi chất lượng chưa XANH")
    elif up and is_rb:
        need(A.T1, "hoàn làm tăng chi — phân lớp như lệnh tăng")
    # nền CPI đang dựng lại sau khi đổi conversion_action: MỌI lệnh làm tăng chi (kể cả hoàn làm tăng chi) và ép giá
    # cần Leader (T2) — plan §3.1
    if (up or is_pressure) and integrity is not None and getattr(integrity, "conv_action_rebuild", False):
        on = getattr(integrity, "conv_action_changed_on", None)
        need(A.T2, "nền CPI đang dựng lại sau khi đổi conversion_action"
             + (f" ngày {on:%d/%m}" if on else "") + " — tăng / ép giá cần Leader duyệt")

    # ---- lần chạm đầu, HUMAN_OWNED, đổi ngược chiều trong 28 ngày
    # camp máy tạo (đăng ký qua STRUCT_CREATED) và lệnh đổi khung không tính "lần đầu chạm": lần tạo là lần chạm,
    # lệnh tạo / trạng thái thực thể con không đổi tiền của camp nguồn / camp chứa
    if p.rule_id not in BRAKE_RULES and not _touched(ledger, p.campaign_id) \
            and not (decl.registered or p.field in T.STRUCT_FIELDS):
        need(A.T1, "lần đầu chạm vào camp mới khai")
    if f"{p.campaign_id}|{p.field.value}" in ledger.human_owned:
        need(A.T1, "mở lại đòn bẩy HUMAN_OWNED")
    # SPEC v3 §B.3.7–8: R5_BUDGET_TRIM (cắt phần ngân sách không tiêu) và R4_BUDGET_DOWN (giảm đối xứng) là AUTO kể
    # cả sau một bước tăng của bot — chiều giảm, nhịp 3 / 7 ngày do policy kiểm (bàn giao U4 → Z)
    if not safety and p.field in MONEY_FIELDS and p.rule_id not in (R.R5_BUDGET_TRIM, R.R4_BUDGET_DOWN):
        win = int(_P(policy, "anti_oscillation.reverse_window_days"))
        for c in reversed(_bot_changes(ledger, p.campaign_id, p.field, as_of, win)):
            d = T.direction_of(c.field, c.before, c.after)
            if d is not T.Direction.NONE and p.direction is not T.Direction.NONE and d is not p.direction:
                need(A.T1, f"đổi ngược chiều lần đổi {c.action_id or c.rule_id} trong {win} ngày")
                break
    if p.rule_id is R.MANUAL_ORDER and classes and T.max_class(*classes) is not A.AUTO:
        reasons.append("lệnh tay của người vượt AUTO")
    return done(over)


def initial_state(classification: T.Classification, mode: T.Mode, guards: T.GuardSummary, *,
                  is_increase: bool, rule_id: Optional[T.RuleId] = None) -> T.ActionState:
    """FORBIDDEN → FORBIDDEN · MANUAL → MANUAL_OPEN · SHADOW/OFF → SHADOW_ONLY · guard BLOCK → BLOCKED ·
    APPROVE: mọi lớp ghi → PENDING_APPROVAL (trừ ngoại lệ phanh/hoàn chiều giảm lớp AUTO → APPROVED) ·
    AUTO mode: AUTO tăng → PENDING_VETO, AUTO giảm → APPROVED, T1–T3 → PENDING_APPROVAL.
    FORBIDDEN/MANUAL đứng trước SHADOW để báo cáo (kể cả replay ở SHADOW) xếp đúng ngăn CẤM/MANUAL.
    `rule_id` (tuỳ chọn) để nhận ra ngoại lệ phanh/hoàn ở chế độ APPROVE; thiếu → coi như không phải ngoại lệ."""
    c = classification.action_class
    if c is A.FORBIDDEN:
        return T.ActionState.FORBIDDEN
    if c is A.MANUAL:
        return T.ActionState.MANUAL_OPEN
    m = T.Mode.parse(mode)
    if m in (T.Mode.OFF, T.Mode.SHADOW):
        return T.ActionState.SHADOW_ONLY
    if guards is not None and guards.blocked:
        return T.ActionState.BLOCKED
    # ngoại lệ chiều an toàn — cùng tập với guards.SAFETY_RULES (phanh + cắt nhịp) + hoàn; executor/G02 khớp
    exception = (rule_id is not None and not is_increase
                 and (T.RuleId(rule_id) in BRAKE_RULES | {T.RuleId.PACING_CUT}
                      or T.RuleId(rule_id) in T.ROLLBACK_RULES))
    if m is T.Mode.APPROVE:
        return T.ActionState.APPROVED if (c is A.AUTO and exception) else T.ActionState.PENDING_APPROVAL
    if c is A.AUTO:
        return T.ActionState.PENDING_VETO if is_increase else T.ActionState.APPROVED
    return T.ActionState.PENDING_APPROVAL


def required_tier(verb: T.ApprovalVerb, action: Optional[T.Action]) -> T.ActionClass:
    """Tier tối thiểu để một lệnh email có hiệu lực (DUYET/HOAN theo lớp action; TIEPTUC T2; KICHHOAT T3).
    DUNG: mọi người trong domain (AUTO). Không có action / action MANUAL-CẤM → FORBIDDEN (không ai duyệt được)."""
    v = T.ApprovalVerb(verb)
    if v in T.VERB_MIN_TIER:
        return T.VERB_MIN_TIER[v]
    if v is T.ApprovalVerb.DUNG:
        return A.AUTO
    if action is None:
        return A.FORBIDDEN
    c = action.classification.action_class
    if c in (A.MANUAL, A.FORBIDDEN):
        return A.FORBIDDEN
    if v is T.ApprovalVerb.VETO:
        return A.T1
    return c if c in (A.T1, A.T2, A.T3) else A.T1
