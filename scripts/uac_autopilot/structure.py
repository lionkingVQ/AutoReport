"""structure — luật ĐỔI KHUNG của UAC Autopilot (SPEC v3 §A.5.3-l, §C.4.1). Chủ: gói U5.

LuongTD cấp quyền 11/11/2026: máy được TẠO camp (chỉ bằng NHÂN BẢN camp có sẵn của chính sản phẩm), ad group, ad và
TẠM DỪNG / BẬT LẠI; KHÔNG BAO GIỜ xoá ("gỡ" = tạm dừng, giữ lịch sử). Module này chỉ sinh `Proposal` tất định —
không dựng payload ghi, không có tên operation, không có đường REST (bất biến I2: payload chỉ dựng trong writer). Giá
trị before/after của lệnh tạo theo hợp đồng sổ I5 (`types.struct_create_values`): spec JSON là DỮ LIỆU.

Giao diện cố định (§H):
    plan(ctx)                   -> list[Proposal]   STRUCT_THEMATIC_CAMP / STRUCT_KEY_CONTENT (spec JSON + intent_key);
                                                    việc tay (thiếu media / thiếu tiền / thiếu chữ) = Proposal field=None
    watch(ctx)                  -> list[Proposal]   STRUCT_ENABLE / STRUCT_PAUSE_LOSER / STRUCT_DISAPPROVED_PAUSE /
                                                    STRUCT_OVERLAP_PAUSE
    rollback_for(action, ledger) -> Optional[Proposal]
        lệnh hoàn của MỘT lệnh cấu trúc = MỘT lệnh tạm dừng thực thể đỉnh (I12; autopilot_core.structops
        .rollback_target trên bản ghi STRUCT_CREATED của action); lệnh trạng thái ad group / ad, hạn camp → đảo giá trị.

`ctx` = `Ctx` (dataclass dưới đây) hoặc bất kỳ đối tượng có cùng thuộc tính (đọc kiểu duck); `ctx_from(sess, a)` dựng
từ phiên + phân tích của run.py. Bản control trong ctx PHẢI là bản hiệu lực (`config.effective_control`, I19).

Tất định: cùng ctx → cùng đề xuất. Không chứa mã sản phẩm, thị trường, ngôn ngữ hay thuật ngữ nào (đọc lúc chạy từ
control / product_core / policy). Đọc lỗi (thiếu cây live, thiếu kế hoạch tháng, thiếu tCPA nguồn, bộ kiểm chữ không
dựng được) = KHÔNG đề xuất tạo / bật (ghi chú hoặc việc tay); phanh / tạm dừng không bị chặn bởi thiếu số chữ.
"""
from __future__ import annotations

import calendar
import dataclasses
import math
import re
import statistics
import sys
from dataclasses import dataclass, field as dc_field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from autopilot_core import structops as S  # noqa: E402 — lõi dùng chung (không import engine)
from autopilot_core import testing as TS  # noqa: E402
from uac_autopilot import types as T  # noqa: E402

SKELETON = False    # U5 đã điền luật (selftest khung trong contract chỉ chạy khi cờ còn True)

R = T.RuleId
F = T.Field
A = T.ActionState
NETWORK = "GG"
# Trần writer (§A.9 — hằng số writer U1). Ở đây CHỈ để không đề xuất thứ chắc chắn bị writer chặn (policy siết hơn);
# writer vẫn là trần cứng duy nhất.
WRITER_MAX_NEW_CAMPAIGNS = {"1d": 1, "7d": 3, "30d": 8}
WRITER_MAX_NEW_AD_GROUPS = {"1d": 3, "7d": 10, "30d": 30}
WRITER_MAX_AD_GROUPS_PER_CAMPAIGN = 50
WRITER_MAX_AD_GROUPS_PER_CLONE = 5
WINDOW_DAYS = {"1d": 1, "7d": 7, "30d": 30}
LOSER_PURPOSES = ("thematic", "key_content", "merge")
# Máy tạo lại ad group key content (thế hệ + 1, qua generation_allowed) CHỈ sau khi chính máy dừng thế hệ trước vì thua
# hoặc bị Google từ chối. Dừng vì người HOAN / DUNG HOAN / chồng chéo / phanh khác → không tự tạo lại.
REGEN_AFTER = frozenset({T.RuleId.STRUCT_PAUSE_LOSER, T.RuleId.STRUCT_DISAPPROVED_PAUSE})
LIVE_STATES = frozenset({A.PROPOSED, A.PENDING_VETO, A.PENDING_APPROVAL, A.APPROVED, A.INTENT, A.UNKNOWN})
DISAPPROVED = ("DISAPPROVED", "AREA_OF_INTEREST_ONLY_DISAPPROVED")
PLAT_TAG = {"android": "AND", "ios": "IOS"}
_SLUG_RE = re.compile(r"[^a-z_]+")


# ============================================================================ ngữ cảnh
@dataclass
class Ctx:
    """Ngữ cảnh một lượt cho structure / testing_uac (run.py dựng một lần sau phân tích)."""
    code: str
    control: T.ControlFile                     # bản HIỆU LỰC (config.effective_control)
    policy: T.PolicyBundle
    ledger: T.LedgerState                      # phần sổ đã kiểm chuỗi HMAC
    now: datetime
    as_of: date
    product: Optional[T.ProductCtx] = None
    facts: Optional[T.FactsBundle] = None      # load_facts(with_tree=True) — cây live ở facts.tree
    metrics: dict[str, T.CampaignMetrics] = dc_field(default_factory=dict)
    cells: dict[str, T.CellMetrics] = dc_field(default_factory=dict)
    lines: Optional[list[dict[str, Any]]] = None   # dòng sổ đã kiểm HMAC (None → dựng lại từ LedgerState)
    generator: Any = None                      # copygen (None = lượt không sinh chữ → chữ chỉ dùng lại)
    quality: dict[str, Any] = dc_field(default_factory=dict)
    ad_text: dict[str, Any] = dc_field(default_factory=dict)   # facts.load_ad_text (nhãn LOW để không dùng lại dòng yếu)
    lexicon: Any = None                        # copy_gate.Lexicon (None → nạp config/brand_safety_lexicon.json)
    root: Optional[Path] = None                # gốc repo cho copy_gate (None = gốc đang bật)


def ctx_from(sess: Any, analysis: Any = None, *, generator: Any = None) -> Ctx:
    """Dựng Ctx từ run.Session (+ run.Analysis). Đọc kiểu duck — không import run.py."""
    a = analysis
    run = getattr(sess, "run", None)
    return Ctx(code=str(getattr(sess, "code", "")), control=sess.control, policy=sess.policy, ledger=sess.ledger,
               now=getattr(run, "now", None) or datetime.now(timezone.utc),
               as_of=getattr(run, "as_of", None) or datetime.now(timezone.utc).date(),
               product=getattr(sess, "ctx", None), facts=getattr(a, "bundle", None) if a is not None else None,
               metrics=dict(getattr(a, "metrics", None) or {}) if a is not None else {},
               cells=dict(getattr(a, "cells", None) or {}) if a is not None else {},
               lines=list(getattr(sess, "lines", None) or []),
               generator=generator if generator is not None else getattr(sess, "text_generator", None),
               quality=dict(getattr(a, "quality", None) or {}) if a is not None else {},
               ad_text=dict(getattr(a, "ad_text", None) or {}) if a is not None else {})


def _g(ctx: Any, name: str, default: Any = None) -> Any:
    v = getattr(ctx, name, default)
    return default if v is None else v


def pol(ctx: Any, key: str, default: Any) -> Any:
    """Khoá `structure.<key>` của policy (đã siết theo control). Thiếu → mặc định §C.4.3 (cùng số với
    config/uac_autopilot.json — config.validate_policy đòi đủ khoá nên nhánh mặc định chỉ để không sập)."""
    p = _g(ctx, "policy")
    v = p.get(f"structure.{key}") if p is not None else None
    return default if v is None else v


def _month(d: date) -> str:
    return f"{d.year:04d}-{d.month:02d}"


def _dim(d: date) -> int:
    return calendar.monthrange(d.year, d.month)[1]


def _num(v: Any) -> str:
    return TS._fmt(v)


def _ts(v: Any) -> Optional[datetime]:
    if isinstance(v, datetime):
        return v if v.tzinfo else v.replace(tzinfo=timezone.utc)
    try:
        d = datetime.fromisoformat(str(v or "").replace("Z", "+00:00"))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def _day(v: Any) -> Optional[date]:
    t = _ts(v)
    if t is not None:
        return t.date()
    try:
        return date.fromisoformat(str(v or "")[:10])
    except ValueError:
        return None


def slug(text: Any) -> str:
    """Phần tên chủ đề cho tên ad group (khớp `[a-z][a-z_]{0,15}` của MACHINE_AD_GROUP_NAME_RE)."""
    s = _SLUG_RE.sub("_", str(text or "").strip().lower()).strip("_")
    s = re.sub(r"_+", "_", s)[:16].rstrip("_")
    return s if s and s[0].isalpha() else "test"


# ============================================================================ sổ
def ledger_lines(ctx: Any) -> list[dict[str, Any]]:
    """Dòng sổ dùng cho structops (generation / generation_allowed / count_created). Có `ctx.lines` thì dùng; không
    thì dựng lại tối thiểu từ LedgerState: STRUCT_CREATED, dòng EXECUTED của action đã áp, dòng TEST_*."""
    lines = _g(ctx, "lines")
    if lines:
        return list(lines)
    st: T.LedgerState = ctx.ledger
    out: list[dict[str, Any]] = []
    for rec in st.struct_created or []:
        out.append({"event": "STRUCT_CREATED", "ts": rec.get("_ts"),
                    "detail": {k: v for k, v in rec.items() if not str(k).startswith("_")}})
    for a in (st.actions or {}).values():
        if a.state not in T.APPLIED_STATES:
            continue
        p = a.proposal
        out.append({"event": "EXECUTED", "ts": a.executed_at or a.created_at, "action_id": a.action_id,
                    "rule_id": p.rule_id.value, "campaign_id": p.campaign_id,
                    "field": p.field.value if p.field is not None else None, "before": p.before, "after": p.after,
                    "evidence": dict(p.evidence or {})})
    for ln in st.test_lines or []:
        out.append({"event": ln.get("event"), "ts": ln.get("ts"), "detail": dict(ln.get("detail") or {})})
    return out


def struct_records(ledger: T.LedgerState) -> list[dict[str, Any]]:
    """Bản ghi STRUCT_CREATED đúng hợp đồng (network GG), theo thứ tự sổ."""
    out = []
    for rec in ledger.struct_created or []:
        clean = {k: v for k, v in rec.items() if not str(k).startswith("_")}
        if rec.get("network") == NETWORK and not S.validate_struct_record(clean):
            out.append(dict(rec))
    return out


def record_of_action(ledger: T.LedgerState, action_id: str) -> Optional[dict[str, Any]]:
    for rec in reversed(struct_records(ledger)):
        if str(rec.get("action_id")) == str(action_id):
            return rec
    return None


def machine_entities(ledger: T.LedgerState) -> dict[str, dict[str, Any]]:
    """id thực thể DO MÁY tạo (camp của lệnh nhân bản, ad group / ad của mọi lệnh tạo) → bản ghi STRUCT_CREATED.
    Camp chứa của lệnh tạo ad group KHÔNG phải của máy."""
    out: dict[str, dict[str, Any]] = {}
    for rec in struct_records(ledger):
        if rec.get("kind") in S.CAMPAIGN_KINDS:
            out[str(rec.get("campaign_id"))] = rec
        for k in ("ad_group_ids", "ad_ids"):
            for x in rec.get(k) or []:
                out[str(x)] = rec
    return out


def enabled_machine_entities(ledger: T.LedgerState, tr: Optional[T.LiveTree]) -> list[dict[str, Any]]:
    """Thực thể MÁY tạo còn ENABLED theo cây live — cho cảnh báo P1 mỗi lượt khi sản phẩm đang KILL (I8, §A.10):
    [{kind, id, campaign_id, name, end_date (ngày nền tảng tự dừng, None với ad group), test_id}]. Không có cây → []
    (người gọi báo "không đọc được cây")."""
    out: list[dict[str, Any]] = []
    if tr is None:
        return out
    for rec in struct_records(ledger):
        c = tr.campaigns.get(str(rec.get("campaign_id")))
        if c is None:
            continue
        if rec.get("kind") in S.CAMPAIGN_KINDS:
            if c.status == "ENABLED":
                out.append({"kind": "campaign", "id": c.campaign_id, "campaign_id": c.campaign_id, "name": c.name,
                            "end_date": c.end_date or rec.get("end_date"), "test_id": rec.get("test_id")})
            continue
        for agid in rec.get("ad_group_ids") or []:
            g = c.ad_groups.get(str(agid))
            if g is not None and g.status == "ENABLED" and c.status == "ENABLED":
                out.append({"kind": "ad_group", "id": g.ad_group_id, "campaign_id": c.campaign_id, "name": g.name,
                            "end_date": None, "test_id": rec.get("test_id")})
    return out


def _live_actions(ledger: T.LedgerState, pred: Callable[[T.Action], bool]) -> list[T.Action]:
    return [a for a in (ledger.actions or {}).values() if a.state in LIVE_STATES and pred(a)]


def _applied(ledger: T.LedgerState, pred: Callable[[T.Action], bool]) -> list[T.Action]:
    return [a for a in (ledger.actions or {}).values() if a.state in T.APPLIED_STATES and pred(a)]


def _status_target(p: T.Proposal) -> tuple[Optional[str], Optional[str], str]:
    """(loại thực thể, id, trạng thái đích) của một lệnh trạng thái (camp / ad group / ad)."""
    if p.field is F.STATUS:
        return "campaign", str(p.campaign_id), str(p.after or "").upper()
    if p.field is F.AD_GROUP_STATUS and isinstance(p.after, Mapping):
        return "ad_group", str(p.after.get("ad_group_id")), str(p.after.get("status") or "").upper()
    if p.field is F.AD_STATUS and isinstance(p.after, Mapping):
        return "ad", str(p.after.get("ad_id")), str(p.after.get("status") or "").upper()
    return None, None, ""


def last_status(ledger: T.LedgerState, kind: str, entity_id: str, default: str) -> tuple[str, Optional[T.Action]]:
    """Trạng thái cuối máy đặt cho thực thể (theo lệnh đã áp trên sổ) + action đó; chưa có lệnh nào → mặc định."""
    best: Optional[T.Action] = None
    for a in _applied(ledger, lambda a: _status_target(a.proposal)[:2] == (kind, str(entity_id))):
        if best is None or str(a.executed_at or a.created_at) > str(best.executed_at or best.created_at):
            best = a
    return (_status_target(best.proposal)[2], best) if best is not None else (default, None)


def _human_touched(ledger: T.LedgerState, campaign_id: str, since: Optional[datetime]) -> bool:
    """Người (không phải bot) đổi trạng thái / ngân sách của camp sau `since` (G12 — không tự bật lại thực thể người
    đã đụng)."""
    for c in ledger.changes or []:
        if str(c.campaign_id) != str(campaign_id) or c.actor_kind == "bot":
            continue
        t = _ts(c.ts)
        if since is None or (t is not None and t >= since):
            return True
    t = _ts((ledger.human_ad_edits or {}).get(str(campaign_id)))
    return t is not None and (since is None or t >= since)


# ============================================================================ dữ kiện
def tree(ctx: Any) -> Optional[T.LiveTree]:
    fb = _g(ctx, "facts")
    return getattr(fb, "tree", None) if fb is not None else None


def camp_days(ctx: Any, campaign_id: str) -> list[T.CampaignDay]:
    fb = _g(ctx, "facts")
    if fb is None:
        return []
    return sorted((d for d in fb.days if str(d.campaign_id) == str(campaign_id)), key=lambda d: d.date)


def spend_window(ctx: Any, campaign_id: str, days: int, *, end: Optional[date] = None) -> float:
    end = end or ctx.as_of
    start = end - timedelta(days=days - 1)
    return sum(float(d.cost or 0.0) for d in camp_days(ctx, campaign_id) if start <= d.date <= end)


def ag_days(ctx: Any, ad_group_id: str) -> dict[date, dict[str, float]]:
    """Chi / chuyển đổi theo ngày của một ad group (cộng mọi network, nguồn adgroup_network_daily)."""
    fb = _g(ctx, "facts")
    out: dict[date, dict[str, float]] = {}
    if fb is None:
        return out
    for n in fb.network:
        if str(n.ad_group_id or "") != str(ad_group_id):
            continue
        r = out.setdefault(n.date, {"cost": 0.0, "conv": 0.0})
        r["cost"] += float(n.cost or 0.0)
        r["conv"] += float(n.installs if n.installs is not None else n.conversions or 0.0)
    return out


def settle_lag(ctx: Any, platform: Any) -> int:
    p = _g(ctx, "policy")
    ios = str(getattr(platform, "value", platform) or "").lower() == "ios"
    key = "windows.settle_lag_days_ios" if ios else "windows.settle_lag_days"
    v = p.get(key) if p is not None else None
    return int(v if v is not None else (4 if ios else 2))


def settings_row(ctx: Any, campaign_id: str) -> Mapping[str, Any]:
    fb = _g(ctx, "facts")
    return ((getattr(fb, "settings_latest", None) or {}).get(str(campaign_id)) or {}) if fb is not None else {}


def expect_source(ctx: Any, mc: T.ManagedCampaign) -> dict[str, Any]:
    """`expect_source` của spec (I5, I13): chỉ trường lấy được từ CSV campaign_settings; app_id luôn có (= app_id của
    camp trong control). Writer so với đọc live → CLONE_MISMATCH."""
    row = settings_row(ctx, mc.campaign_id)
    out: dict[str, Any] = {"app_id": str(mc.app_id)}
    for key, col in (("advertising_channel_sub_type", "campaign.advertisingChannelSubType"),
                     ("bidding_strategy_type", "campaign.biddingStrategyType"),
                     ("goal", "campaign.appCampaignSetting.biddingStrategyGoalType")):
        v = str(row.get(col) or "").strip()
        if v:
            out[key] = v
    conv = [x for x in re.split(r"[|,;\s]+", str(row.get("campaign.selectiveOptimization.conversionActions") or ""))
            if x.strip()]
    if conv:
        out["conversion_actions"] = conv
    return out


def camp_tcpa(ctx: Any, campaign_id: str) -> Optional[float]:
    tr = tree(ctx)
    c = tr.campaigns.get(str(campaign_id)) if tr is not None else None
    if c is not None and c.tcpa:
        return float(c.tcpa)
    m = (_g(ctx, "metrics", {}) or {}).get(str(campaign_id))
    return float(m.tcpa) if m is not None and m.tcpa else None


def camp_budget(ctx: Any, campaign_id: str) -> Optional[float]:
    tr = tree(ctx)
    c = tr.campaigns.get(str(campaign_id)) if tr is not None else None
    if c is not None and c.budget:
        return float(c.budget)
    m = (_g(ctx, "metrics", {}) or {}).get(str(campaign_id))
    return float(m.budget) if m is not None and m.budget else None


def _decl_kc(mc: T.ManagedCampaign, ad_group_id: str) -> Optional[T.AdGroupDecl]:
    return mc.ad_group(str(ad_group_id)) if mc is not None else None


def market_camps(control: T.ControlFile, market: str, platform: Any = None) -> list[T.ManagedCampaign]:
    out = []
    for mc in (control.campaigns or {}).values():
        cell = control.cells.get(mc.cell)
        if cell is None or cell.market != market:
            continue
        if platform is not None and str(getattr(cell.platform, "value", cell.platform)) != \
                str(getattr(platform, "value", platform)):
            continue
        out.append(mc)
    return sorted(out, key=lambda m: m.campaign_id)


def kc_ad_groups(ctx: Any, camps: Iterable[T.ManagedCampaign], ks: Iterable[str], lang: Optional[str] = None
                 ) -> list[tuple[T.ManagedCampaign, T.LiveAdGroup]]:
    """Ad group KHAI BÁO (control hoặc máy đăng ký — không bao giờ suy từ tên, §C.5) mang đúng tập key content `ks`
    (+ ngôn ngữ nếu cho), có trong cây live."""
    tr = tree(ctx)
    want = set(ks)
    out = []
    if tr is None:
        return out
    for mc in camps:
        c = tr.campaigns.get(mc.campaign_id)
        if c is None:
            continue
        for d in mc.ad_groups:
            if d.mixed or set(d.key_content) != want or (lang is not None and (d.language or "") != lang):
                continue
            g = c.ad_groups.get(d.ad_group_id)
            if g is not None:
                out.append((mc, g))
    return out


def media_for(ctx: Any, *, ks: Iterable[str], market: str, platform: Any, source: str) -> dict[str, list[str]]:
    """Ảnh / video tái dùng cho ad group mang K (I15 — chỉ asset của CHÍNH sản phẩm, đang gắn ad không bị từ chối của
    ad group khai cùng K). `source` = structure.create.ad_group.media_source."""
    control = ctx.control
    if source == "reuse_same_key_content_any_market":
        camps = [mc for mc in control.campaigns.values()
                 if control.cells.get(mc.cell) is not None
                 and str(getattr(control.cells[mc.cell].platform, "value", control.cells[mc.cell].platform))
                 == str(getattr(platform, "value", platform))]
    else:
        camps = market_camps(control, market, platform)
    imgs: list[str] = []
    vids: list[str] = []
    for _mc, g in kc_ad_groups(ctx, camps, ks):
        for ad in g.ads:
            if ad.status != "ENABLED" or ad.approval_status in DISAPPROVED:
                continue
            imgs += [x for x in ad.images if x not in imgs]
            vids += [x for x in ad.videos if x not in vids]
    return {"images": sorted(imgs), "videos": sorted(vids)}


def _low_keys(ctx: Any, campaign_id: str, ad_id: str) -> set[str]:
    """Khoá chữ (copy_gate.key) của dòng nhãn LOW trong ad (từ facts.load_ad_text) — không dùng lại dòng yếu."""
    from uac_autopilot import copy_gate as CG
    ad = (((_g(ctx, "ad_text", {}) or {}).get("campaigns") or {}).get(str(campaign_id)) or {}).get(str(ad_id)) or {}
    out = set()
    for ft in T.TEXT_FIELD_TYPES:
        for ln in (ad.get("lines") or {}).get(ft) or []:
            if str(ln.get("label") or "").upper() == "LOW":
                out.add(CG.key(ln.get("text")))
    return out


def reuse_text(ctx: Any, pairs: Iterable[tuple[T.ManagedCampaign, T.LiveAdGroup]]) -> dict[str, list[str]]:
    """Chữ dùng lại NGUYÊN VĂN (§C.4.1 mục 3): dòng của ad ENABLED, không bị từ chối, nhãn ≠ LOW, của ad group nguồn
    cùng K + ngôn ngữ. Khử trùng theo khoá chuẩn hoá, giữ thứ tự xuất hiện."""
    from uac_autopilot import copy_gate as CG
    out: dict[str, list[str]] = {"HEADLINE": [], "DESCRIPTION": []}
    seen: dict[str, set[str]] = {"HEADLINE": set(), "DESCRIPTION": set()}
    for mc, g in pairs:
        for ad in g.ads:
            if ad.status != "ENABLED" or ad.approval_status in DISAPPROVED:
                continue
            low = _low_keys(ctx, mc.campaign_id, ad.ad_id)
            for ft, lst in (("HEADLINE", ad.headlines), ("DESCRIPTION", ad.descriptions)):
                for t in lst:
                    k = CG.key(t)
                    if t and k not in seen[ft] and k not in low:
                        seen[ft].add(k)
                        out[ft].append(str(t))
    return out


# ============================================================================ chữ cho ad group mới
def compose_text(ctx: Any, *, k: Sequence[str], lang: str, reuse: Mapping[str, Sequence[str]],
                 target: Mapping[str, int], text_min: Mapping[str, int], ad_group_name: str,
                 terms: Any = None, generator: Any = None) -> tuple[Optional[dict[str, list[str]]], list[str],
                                                                    dict[str, Any]]:
    """Chữ cho MỘT ad group mới theo K (§C.4.1 mục 3, 6; §D.3 mục 7): dùng lại nguyên văn trước (mỗi dòng qua
    copy_gate.check_line), thiếu so với `target` thì copygen viết phần thiếu (gói có ad_group_name / key_content /
    required_terms / avoid_terms — chỉ là dữ liệu), mỗi ứng viên qua check_line, rồi new_ad_group_check trọn bộ (độ phủ K
    đủ ngay lúc tạo, sàn `text_min`). → ({"headlines", "descriptions"}, [], meta) hoặc (None, lý do, meta)."""
    from uac_autopilot import copy_gate as CG
    from uac_autopilot import copygen
    control = ctx.control
    lx = _g(ctx, "lexicon")
    root = _g(ctx, "root")
    meta: dict[str, Any] = {"reused": 0, "generated": 0, "rejected": 0}
    avoid = CG.avoid_terms(control, k, lang)
    req = CG.required_terms(control, k, lang, terms)
    if terms is not None:
        # thuật ngữ test nguyên văn (vd "AI Kaiwa") có thể chứa chữ của một content theme khác — không coi phần đó là
        # "chữ cần tránh" (copy_gate cũng không tính phần trúng thuật ngữ test là chủ đề ngoài K)
        low = [str(t).lower() for t in req]
        avoid = [a for a in avoid if not any(str(a).lower() in t for t in low)]
    picked: dict[str, list[str]] = {"HEADLINE": [], "DESCRIPTION": []}

    def ok_line(ft: str, line: str) -> list[str]:
        return CG.check_line(control, line, k=k, lang=lang, avoid=avoid, terms=terms, field_type=ft,
                             siblings=picked[ft], lexicon=lx, root=root)
    for ft in CG.TEXT_FIELDS:
        for line in reuse.get(ft) or []:
            if len(picked[ft]) >= int(target.get(ft, CG.TEXT_LIST_LEN)):
                break
            why = ok_line(ft, line)
            if any(w.startswith("GATE_SETUP") for w in why):
                return None, sorted(set(w for w in why if w.startswith("GATE_SETUP"))), meta
            if not why:
                picked[ft].append(CG.normalize(line))
                meta["reused"] += 1
    cp = getattr(control, "copy_policy", None) or {}
    for ft in CG.TEXT_FIELDS:
        need = int(target.get(ft, CG.TEXT_LIST_LEN)) - len(picked[ft])
        if need <= 0 or generator is None:
            continue
        packet = copygen.build_packet(code=ctx.code, field_type=ft, language=lang, max_width=CG.TEXT_MAX_WIDTH[ft],
                                      removed="", siblings=list(picked[ft]), anchors=req,
                                      number_whitelist=list(cp.get("number_whitelist") or []),
                                      n=min(10, 2 * need + 1), ad_group_name=ad_group_name, key_content=list(k),
                                      required_terms=req, avoid_terms=avoid)
        try:
            cands, gmeta = generator(packet)
        except Exception as e:  # noqa: BLE001 — bộ sinh hỏng: chỉ dùng chữ đã có
            cands, gmeta = None, {"error": f"{type(e).__name__}: {e}"[:200]}
        if cands is None:
            meta.setdefault("errors", []).append(str((gmeta or {}).get("error") or "bộ sinh không trả ứng viên"))
            continue
        for c in cands if isinstance(cands, list) else []:
            if len(picked[ft]) >= int(target.get(ft, CG.TEXT_LIST_LEN)):
                break
            if not isinstance(c, str) or ok_line(ft, c):
                meta["rejected"] += 1
                continue
            picked[ft].append(CG.normalize(c))
            meta["generated"] += 1
    errs = CG.new_ad_group_check(control, k=k, lang=lang, headlines=picked["HEADLINE"],
                                 descriptions=picked["DESCRIPTION"], terms=terms, avoid=avoid, text_min=text_min,
                                 lexicon=lx, root=root)
    if errs:
        return None, errs, meta
    return {"headlines": picked["HEADLINE"], "descriptions": picked["DESCRIPTION"]}, [], meta


# ============================================================================ đề xuất
def _cell_kpi(control: T.ControlFile, cell_id: Optional[str], month: str) -> tuple[Optional[float], Optional[float]]:
    cell = control.cells.get(str(cell_id or ""))
    pm = cell.month_plan(month) if cell is not None else None
    return (float(pm.kpi_cpi), float(pm.monthly_budget)) if pm is not None else (None, None)


def proposal(ctx: Any, *, mc: Optional[T.ManagedCampaign] = None, campaign_id: str, customer_id: str = "",
             app_id: str = "", cell: Optional[str], rule: T.RuleId, fld: Optional[T.Field], before: Any, after: Any,
             evidence: Mapping[str, Any], manual_text: str = "", review_days: Optional[int] = None,
             parent_id: Optional[str] = None, source: str = "structure", campaign_name: str = "") -> T.Proposal:
    """Một Proposal của luật đổi khung. field None = việc tay (MANUAL — thiếu media / tiền / chữ…)."""
    control = ctx.control
    d = T.direction_of(fld, before, after) if fld is not None else T.Direction.NONE
    if mc is not None:
        customer_id, app_id = customer_id or mc.customer_id, app_id or mc.app_id
        campaign_name = campaign_name or (mc.name_hint or "")
    if not campaign_name:
        tr = tree(ctx)
        c = tr.campaigns.get(str(campaign_id)) if tr is not None else None
        campaign_name = c.name if c is not None else ""
    return T.Proposal(product=ctx.code, customer_id=str(customer_id), campaign_id=str(campaign_id),
                      app_id=str(app_id), cell=cell, rule_id=rule, field=fld, before=before, after=after,
                      step_pct=None, direction=d, currency=control.currency, evidence=dict(evidence),
                      expectation=None, rollback_condition=None,
                      review_date=((ctx.as_of + timedelta(days=review_days)).isoformat() if review_days else None),
                      campaign_name=campaign_name, parent_id=parent_id, manual_text=manual_text,
                      is_increase=d is T.Direction.UP, source=source)


def manual(ctx: Any, *, rule: T.RuleId, mc: Optional[T.ManagedCampaign], campaign_id: str, cell: Optional[str],
           text: str, evidence: Mapping[str, Any]) -> T.Proposal:
    return proposal(ctx, mc=mc, campaign_id=campaign_id, cell=cell, rule=rule, fld=None, before=None, after=None,
                    evidence={**dict(evidence), "manual": True}, manual_text=text)


def _created_count(ctx: Any, kinds: Sequence[str], window: str) -> int:
    """Số thực thể tạo trong cửa sổ (STRUCT_CREATED) + lệnh tạo còn sống trên sổ (chưa thành bản ghi)."""
    lines = ledger_lines(ctx)
    since = ctx.now - timedelta(days=WINDOW_DAYS[window])
    n = 0
    for kind in kinds:
        n += S.count_created(lines, kind=kind, since=since, until=ctx.now + timedelta(seconds=1))
    flds = {F.CAMPAIGN_CLONE} if "campaign_clone" in kinds else {F.AD_GROUP_CREATE}
    n += len(_live_actions(ctx.ledger, lambda a: a.proposal.field in flds))
    return n


def caps_check(ctx: Any, *, campaigns: int = 0, ad_groups: int = 0,
               pending: Optional[Mapping[str, int]] = None) -> tuple[bool, bool, list[str]]:
    """(vượt trần POLICY, vượt trần WRITER, lý do) cho thêm `campaigns` camp + `ad_groups` ad group. Vượt policy mà
    còn trong writer → T1 (classify đọc evidence.over_policy_cap); vượt writer → không đề xuất. `pending` = số camp /
    ad group đã đề xuất tạo TRONG CÙNG lượt (chưa lên sổ) — cộng vào số đã có để các đề xuất của một lượt không
    cùng lọt trần."""
    caps = pol(ctx, "caps", {}) or {}
    over_p, over_w, why = False, False, []
    pend = dict(pending or {})
    for what, n, kinds, pcap, wcap in (
            ("camp", campaigns, ("campaign_clone", "campaign_create"), caps.get("campaigns") or {},
             WRITER_MAX_NEW_CAMPAIGNS),
            ("ad group", ad_groups, ("ad_group_create", "campaign_clone"), caps.get("ad_groups") or {},
             WRITER_MAX_NEW_AD_GROUPS)):
        if n <= 0:
            continue
        for w in ("1d", "7d", "30d"):
            have = _created_count(ctx, kinds, w) if what == "camp" else _ad_groups_created(ctx, w)
            have += int(pend.get("campaigns" if what == "camp" else "ad_groups", 0))
            if have + n > int(wcap[w]):
                over_w = True
                why.append(f"{what} mới {w}: {have} + {n} > trần writer {wcap[w]}")
            elif pcap.get(w) is not None and have + n > int(pcap[w]):
                over_p = True
                why.append(f"{what} mới {w}: {have} + {n} > trần policy {pcap[w]}")
    return over_p, over_w, why


def _ad_groups_created(ctx: Any, window: str) -> int:
    since = ctx.now - timedelta(days=WINDOW_DAYS[window])
    n = 0
    for rec in struct_records(ctx.ledger):
        t = _ts(rec.get("_ts"))
        if t is not None and since <= t <= ctx.now + timedelta(seconds=1):
            n += len(rec.get("ad_group_ids") or [])
    for a in _live_actions(ctx.ledger, lambda a: a.proposal.field in (F.AD_GROUP_CREATE, F.CAMPAIGN_CLONE)):
        spec = (a.proposal.after or {}).get("spec") if isinstance(a.proposal.after, Mapping) else None
        n += len((spec or {}).get("ad_groups") or []) if isinstance(spec, Mapping) else 1
    return n


def _name_taken(ctx: Any, name: str) -> bool:
    tr = tree(ctx)
    if tr is None:
        return False
    for c in tr.campaigns.values():
        if c.name == name or any(g.name == name for g in c.ad_groups.values()):
            return True
    return False


def _gen(ctx: Any, base: Mapping[str, Any]) -> tuple[int, bool, str]:
    """(thế hệ sẽ tạo, được phép?, lý do) — structops.generation_allowed với khoá policy regen_*."""
    lines = ledger_lines(ctx)
    n = S.generation(lines, base)
    if n == 0:
        return 1, True, "thế hệ 1"
    ok, why = S.generation_allowed(lines, base, now=ctx.now, max_generations=int(pol(ctx, "regen_max_generations", 3)),
                                   relock_days=int(pol(ctx, "regen_relock_days", 90)))
    return n + 1, ok, why


def _plat(cell: T.Cell) -> str:
    return PLAT_TAG.get(str(getattr(cell.platform, "value", cell.platform)).lower(), "APP")


def _create_cfg(ctx: Any) -> dict[str, Any]:
    from uac_autopilot import config as C
    return C.structure_create(ctx.control)


def _media_need(cfg: Mapping[str, Any], media: Mapping[str, Sequence[str]]) -> Optional[str]:
    ag = cfg.get("ad_group") or {}
    if ag.get("allow_text_only") is True:
        return None
    if not media.get("images") or not media.get("videos"):
        return (f"cần ≥ 1 ảnh + ≥ 1 video (có {len(media.get('images') or [])} ảnh, {len(media.get('videos') or [])} "
                "video)")
    return None


def _thematic_camp(ctx: Any, cell: T.Cell, month: str, cfg: Mapping[str, Any], notes: list[str],
                   pending: Optional[dict[str, int]] = None) -> list[T.Proposal]:
    control: T.ControlFile = ctx.control
    R_ = R.STRUCT_THEMATIC_CAMP
    if any(mc.cell == cell.cell for mc in control.campaigns.values()):
        return []                                         # ô đã có camp (khai tay hoặc máy đăng ký)
    if any(str(r.get("cell")) == cell.cell and r.get("kind") in S.CAMPAIGN_KINDS for r in struct_records(ctx.ledger)):
        return []                                         # máy đã tạo camp cho ô (dù đang không được nhận)
    if _live_actions(ctx.ledger, lambda a: a.proposal.rule_id is R_ and a.proposal.cell == cell.cell):
        return []
    parent = control.cells.get(str(cell.parent_cell or ""))
    if parent is None:
        notes.append(f"Ô {cell.cell}: không có ô cha — không nhân bản camp.")
        return []
    srcs = [mc for mc in control.campaigns.values() if mc.cell == parent.cell and not mc.registered
            and F.CAMPAIGN_CLONE in [F(x) for x in mc.allowed_levers or []]]
    if not srcs:
        notes.append(f"Ô {cell.cell}: không camp nào của ô cha {parent.cell} bật đòn `campaign_clone` — máy không tạo "
                     "camp (chỉ báo cáo).")
        return []
    src = sorted(srcs, key=lambda m: (-spend_window(ctx, m.campaign_id, 28), m.campaign_id))[0]
    tr = tree(ctx)
    if tr is None or src.campaign_id not in tr.campaigns:
        notes.append(f"Ô {cell.cell}: thiếu cây live của camp nguồn {src.campaign_id} — không tạo (đọc lỗi = từ chối).")
        return []
    kpi, monthly = _cell_kpi(control, cell.cell, month)
    ev: dict[str, Any] = {"cell": cell.cell, "source_campaign_id": src.campaign_id, "key_content": list(cell.key_content),
                          "opt_in": bool(cell.structure.allow_create)}
    if kpi is None or monthly is None:
        return [manual(ctx, rule=R_, mc=src, campaign_id=src.campaign_id, cell=cell.cell, evidence=ev,
                       text=f"Ô chuyên đề {cell.cell} chưa có kế hoạch tháng {month} (KPI + ngân sách) — người khai rồi "
                            "máy mới nhân bản camp.")]
    dim = _dim(ctx.as_of)
    daily = monthly / dim
    src_tcpa = camp_tcpa(ctx, src.campaign_id)
    if src_tcpa is None:
        return [manual(ctx, rule=R_, mc=src, campaign_id=src.campaign_id, cell=cell.cell, evidence=ev,
                       text=f"Ô chuyên đề {cell.cell}: không đọc được tCPA của camp nguồn {src.campaign_id} — máy không "
                            "nhân bản (không tự đặt giá thầu).")]
    tcpa = min(src_tcpa, float(cfg.get("start_tcpa_x_kpi", 0.9)) * kpi)
    need = float(cfg.get("min_budget_x_tcpa", 50)) * tcpa
    ev.update(daily_budget=round(daily, 2), target_cpa=round(tcpa, 2), min_daily=round(need, 2), kpi=kpi)
    if daily < need:
        return [manual(ctx, rule=R_, mc=src, campaign_id=src.campaign_id, cell=cell.cell, evidence=ev,
                       text=f"Ô chuyên đề {cell.cell}: cần ≥ {_num(need)} {control.currency}/ngày "
                            f"({_num(cfg.get('min_budget_x_tcpa', 50))} × tCPA {_num(tcpa)}), ô cho {_num(daily)}/ngày — "
                            "máy không tạo camp (Google khuyên ngân sách App campaign ≥ 50 × giá thầu).")]
    langs_by_k: list[tuple[str, str]] = []
    for k in cell.key_content:
        langs = sorted({d.language for d in src.ad_groups if not d.mixed and k in d.key_content and d.language})
        if not langs and src.text_languages:
            langs = [str(src.text_languages[0])]
        langs_by_k += [(k, lg) for lg in langs]
    per_clone = min(int((pol(ctx, "caps", {}) or {}).get("per_clone_ad_groups", WRITER_MAX_AD_GROUPS_PER_CLONE)),
                    WRITER_MAX_AD_GROUPS_PER_CLONE)
    if not langs_by_k:
        return [manual(ctx, rule=R_, mc=src, campaign_id=src.campaign_id, cell=cell.cell, evidence=ev,
                       text=f"Ô chuyên đề {cell.cell}: camp nguồn chưa khai ngôn ngữ chữ (text_languages / ad_groups[]."
                            "language) — máy không viết chữ.")]
    langs_by_k = langs_by_k[:per_clone]
    base = {"product": ctx.code, "network": NETWORK, "kind": "campaign_clone", "parent": src.campaign_id,
            "purpose": "thematic", "key_content": sorted(cell.key_content), "language": None, "market": cell.market,
            "test_id": None}
    gen, ok, why = _gen(ctx, base)
    if not ok:
        notes.append(f"Ô {cell.cell}: {why} — không tạo lại.")
        return []
    ik = S.intent_key({**base, "generation": gen})
    i8 = ik[:8]
    seg = cell.segment or slug(cell.key_content[0] if cell.key_content else "kc")
    name = S.machine_name([cell.market, ctx.code, _plat(cell), seg], i8, prefix="[AP] ")
    ag_cfg = cfg.get("ad_group") or {}
    target = dict(ag_cfg.get("text_target") or {"HEADLINE": 5, "DESCRIPTION": 5})
    tmin = dict(ag_cfg.get("text_min") or {"HEADLINE": 3, "DESCRIPTION": 2})
    ad_groups: list[dict[str, Any]] = []
    for k, lg in langs_by_k:
        ag_name = S.machine_name([slug(k), lg], i8, prefix="")
        media = media_for(ctx, ks=(k,), market=cell.market, platform=cell.platform,
                          source=str(ag_cfg.get("media_source") or "reuse_same_key_content_same_market"))
        miss = _media_need(cfg, media)
        if miss:
            return [manual(ctx, rule=R_, mc=src, campaign_id=src.campaign_id, cell=cell.cell,
                           evidence={**ev, "key_content": [k], "language": lg, "media": {x: len(v) for x, v in
                                                                                       media.items()}},
                           text=f"Brief media cho key content '{k}' ({lg}) ở {cell.market}: {miss} — máy không tạo camp "
                                "chuyên đề khi chưa có media (không tự sản xuất ảnh / video).")]
        text, errs, meta = compose_text(ctx, k=(k,), lang=lg, reuse=reuse_text(ctx, kc_ad_groups(ctx, [src], (k,), lg)),
                                        target=target, text_min=tmin, ad_group_name=ag_name,
                                        generator=_g(ctx, "generator"))
        if text is None:
            return [manual(ctx, rule=R_, mc=src, campaign_id=src.campaign_id, cell=cell.cell,
                           evidence={**ev, "key_content": [k], "language": lg, "text_errors": errs[:5], **meta},
                           text=f"Chữ cho key content '{k}' ({lg}) không đạt sàn {tmin} sau bộ kiểm chữ — máy không "
                                "tạo camp; việc tay: viết thêm dòng mang chủ đề.")]
        ad_groups.append({"name": ag_name, "key_content": [k], "language": lg,
                          "ad": {**text, "images": media["images"][:5], "youtube_videos": media["videos"][:5]}})
        for key in ("reused", "generated", "rejected"):
            ev[key] = int(ev.get(key, 0)) + int(meta.get(key, 0))
    over_p, over_w, why = caps_check(ctx, campaigns=1, ad_groups=len(ad_groups), pending=pending)
    month_cap = int(cell.structure.max_new_campaigns_month or 0)
    made_month = sum(1 for r in struct_records(ctx.ledger) if str(r.get("cell")) == cell.cell
                     and r.get("kind") in S.CAMPAIGN_KINDS and str(r.get("_ts") or "")[:7] == month)
    if month_cap and made_month >= month_cap:
        over_p, why = True, why + [f"ô đã tạo {made_month}/{month_cap} camp tháng {month}"]
    if over_w:
        notes.append(f"Ô {cell.cell}: vượt trần writer ({'; '.join(why)}) — không đề xuất tạo.")
        return []
    spec: dict[str, Any] = {"kind": "campaign_clone", "product": ctx.code, "customer_id": src.customer_id,
                            "source_campaign_id": src.campaign_id, "name": name, "cell": cell.cell,
                            "purpose": "thematic", "intent_key": ik, "expect_source": expect_source(ctx, src),
                            "daily_budget": round(daily, 2), "target_cpa": round(tcpa, 2), "criteria": "same_as_source",
                            "ad_groups": ad_groups}
    if cell.end_after:
        spec["end_date"] = str(cell.end_after)
    before, after = T.struct_create_values(F.CAMPAIGN_CLONE, spec=spec, intent_key=ik,
                                           parent_campaign_id=src.campaign_id)
    ev.update(intent_key=ik, generation=gen, name=name, name_exists=_name_taken(ctx, name), over_policy_cap=over_p,
              caps_why=why, ad_groups=len(ad_groups), end_date=spec.get("end_date"), purpose="thematic")
    if pending is not None:
        pending["campaigns"] = pending.get("campaigns", 0) + 1
        pending["ad_groups"] = pending.get("ad_groups", 0) + len(ad_groups)
    return [proposal(ctx, mc=src, campaign_id=src.campaign_id, cell=cell.cell, rule=R_, fld=F.CAMPAIGN_CLONE,
                     before=before, after=after, evidence=ev)]


def _thematic_covers(ctx: Any, cell: T.Cell, ks: Sequence[str]) -> bool:
    """Ô core có ô chuyên đề con (cùng thị trường) mang đủ K với camp ENABLED trong cây → nội dung K đã chạy ở camp
    chuyên đề; ad group K trong camp core là chồng chéo (STRUCT_OVERLAP_PAUSE sẽ dừng) — không tạo thêm."""
    tr = tree(ctx)
    if tr is None or cell.is_thematic:
        return False
    for mc in ctx.control.campaigns.values():
        c = ctx.control.cells.get(mc.cell)
        if c is None or not c.is_thematic or c.market != cell.market or str(c.parent_cell or "") != cell.cell:
            continue
        if set(ks) <= set(c.key_content) and mc.campaign_id in tr.campaigns \
                and tr.campaigns[mc.campaign_id].status == "ENABLED":
            return True
    return False


def _have_enabled(ctx: Any, mc: T.ManagedCampaign, ks: Sequence[str], lang: Optional[str]) -> bool:
    for _m, g in kc_ad_groups(ctx, [mc], ks, lang):
        if g.status == "ENABLED":
            return True
    return False


def _disapproved_retries(ctx: Any, base: Mapping[str, Any], days: int = 30) -> int:
    """Số lần STRUCT_DISAPPROVED_PAUSE đã áp trên ad group của các thế hệ ý định này trong `days` ngày."""
    gens = {}
    for rec in struct_records(ctx.ledger):
        g = rec.get("generation")
        if isinstance(g, int) and rec.get("intent_key") == S.intent_key({**base, "generation": g}):
            for x in rec.get("ad_group_ids") or []:
                gens[str(x)] = rec
    since = ctx.now - timedelta(days=days)
    n = 0
    for a in _applied(ctx.ledger, lambda a: a.proposal.rule_id is R.STRUCT_DISAPPROVED_PAUSE):
        kind, eid, _st = _status_target(a.proposal)
        t = _ts(a.executed_at)
        if kind == "ad_group" and eid in gens and (t is None or t >= since):
            n += 1
    return n


def _key_content_groups(ctx: Any, mc: T.ManagedCampaign, cfg: Mapping[str, Any], notes: list[str],
                        pending: Optional[dict[str, int]] = None) -> list[T.Proposal]:
    control: T.ControlFile = ctx.control
    R_ = R.STRUCT_KEY_CONTENT
    cell = control.cells.get(mc.cell)
    if cell is None or not mc.ad_group_plan:
        return []
    if F.AD_GROUP_CREATE not in [F(x) for x in mc.allowed_levers or []]:
        notes.append(f"Camp {mc.campaign_id} có ad_group_plan nhưng chưa bật đòn `ad_group_create` — máy không tạo "
                     "ad group (chỉ báo cáo).")
        return []
    tr = tree(ctx)
    camp = tr.campaigns.get(mc.campaign_id) if tr is not None else None
    if camp is None:
        notes.append(f"Camp {mc.campaign_id}: thiếu cây live (ad group) — không tạo ad group (đọc lỗi = từ chối).")
        return []
    if camp.status not in ("ENABLED", "PAUSED"):
        return []
    out: list[T.Proposal] = []
    ag_cfg = cfg.get("ad_group") or {}
    target = dict(ag_cfg.get("text_target") or {"HEADLINE": 5, "DESCRIPTION": 5})
    tmin = dict(ag_cfg.get("text_min") or {"HEADLINE": 3, "DESCRIPTION": 2})
    for item in mc.ad_group_plan:
        ks = tuple(sorted(str(x) for x in (item.get("key_content") or []) if str(x).strip()))
        lg = str(item.get("language") or "").strip().lower()
        if not ks or not lg:
            continue
        if _have_enabled(ctx, mc, ks, lg):
            continue
        base = {"product": ctx.code, "network": NETWORK, "kind": "ad_group_create", "parent": mc.campaign_id,
                "purpose": "key_content", "key_content": list(ks), "language": lg, "market": cell.market,
                "test_id": None}
        if _live_actions(ctx.ledger, lambda a, b=base: a.proposal.rule_id is R_
                         and str((a.proposal.evidence or {}).get("base_intent_key")) == S.intent_key({**b,
                                                                                                    "generation": 1})):
            continue
        # đã có ad group máy tạo (PAUSED chờ bật / chưa vào cây) cho ý định này → không tạo thêm
        recs = [r for r in struct_records(ctx.ledger) if str(r.get("campaign_id")) == mc.campaign_id
                and r.get("kind") == "ad_group_create" and isinstance(r.get("generation"), int)
                and r.get("intent_key") == S.intent_key({**base, "generation": r["generation"]})]
        # Thế hệ trước chỉ "hết" khi chính MÁY đã tạm dừng nó vì thua / bị từ chối (REGEN_AFTER). Còn PAUSED chờ bật,
        # đang chạy, chưa vào cây, người tạm dừng, hay người HOAN / máy dừng vì chồng chéo → coi như còn: không tạo lại.
        live_recs, blocked = [], []
        for r in recs:
            for agid in r.get("ad_group_ids") or []:
                g = camp.ad_groups.get(str(agid))
                st, act = last_status(ctx.ledger, "ad_group", str(agid), str(r.get("created_status") or "PAUSED"))
                machine_paused = act is not None and st == "PAUSED" and g is not None and g.status != "ENABLED"
                if not machine_paused:
                    live_recs.append(agid)
                elif act.proposal.rule_id not in REGEN_AFTER:
                    blocked.append((agid, act.proposal.rule_id.value))
        if live_recs:
            continue
        if blocked:
            notes.append(f"Camp {mc.campaign_id} key content {'+'.join(ks)} ({lg}): ad group máy tạo "
                         f"{', '.join(a for a, _r in blocked)} đã dừng bởi {', '.join(sorted({r for _a, r in blocked}))}"
                         " — không tạo lại (chỉ tạo lại sau khi thua / bị từ chối; người gửi yêu cầu mới nếu muốn).")
            continue
        if _thematic_covers(ctx, cell, ks):
            notes.append(f"Camp {mc.campaign_id} key content {'+'.join(ks)} ({lg}): {cell.market} đã có camp chuyên đề "
                         "cùng key content đang chạy — không tạo ad group trùng trong camp core (§C.4.1 mục 3).")
            continue
        ev: dict[str, Any] = {"cell": cell.cell, "key_content": list(ks), "language": lg,
                              "opt_in": bool(cell.structure.allow_create),
                              "base_intent_key": S.intent_key({**base, "generation": 1})}
        gen, ok, why = _gen(ctx, base)
        if not ok:
            notes.append(f"Camp {mc.campaign_id} key content {'+'.join(ks)} ({lg}): {why} — không tạo lại.")
            continue
        retry_max = int(pol(ctx, "disapproved_retry_max_30d", 2))
        if gen > 1 and _disapproved_retries(ctx, base) >= retry_max:
            out.append(manual(ctx, rule=R_, mc=mc, campaign_id=mc.campaign_id, cell=cell.cell, evidence=ev,
                              text=f"Ad group key content {'+'.join(ks)} ({lg}) của camp {mc.campaign_id} bị Google từ "
                                   f"chối {retry_max} lần trong 30 ngày — máy dừng tạo lại; việc tay: xem lý do từ chối."))
            continue
        ik = S.intent_key({**base, "generation": gen})
        ag_name = S.machine_name([slug(ks[0]), lg], ik[:8], prefix="")
        media = media_for(ctx, ks=ks, market=cell.market, platform=cell.platform,
                          source=str(ag_cfg.get("media_source") or "reuse_same_key_content_same_market"))
        miss = _media_need(cfg, media)
        if miss:
            out.append(manual(ctx, rule=R_, mc=mc, campaign_id=mc.campaign_id, cell=cell.cell,
                              evidence={**ev, "media": {x: len(v) for x, v in media.items()}},
                              text=f"Brief media cho key content '{'+'.join(ks)}' ({lg}) ở {cell.market}: {miss} — máy "
                                   "không tạo ad group chỉ chữ."))
            continue
        pairs = kc_ad_groups(ctx, market_camps(control, cell.market, cell.platform), ks, lg)
        text, errs, meta = compose_text(ctx, k=ks, lang=lg, reuse=reuse_text(ctx, pairs), target=target,
                                        text_min=tmin, ad_group_name=ag_name, generator=_g(ctx, "generator"))
        if text is None:
            out.append(manual(ctx, rule=R_, mc=mc, campaign_id=mc.campaign_id, cell=cell.cell,
                              evidence={**ev, "text_errors": errs[:5], **meta},
                              text=f"Chữ cho ad group key content '{'+'.join(ks)}' ({lg}) không đạt sàn {tmin} sau bộ "
                                   "kiểm chữ — máy không tạo; việc tay: viết thêm dòng mang chủ đề."))
            continue
        n_ag = len(camp.ad_groups)
        per_camp = int((pol(ctx, "caps", {}) or {}).get("per_campaign_ad_groups", 30))
        over_p, over_w, why = caps_check(ctx, ad_groups=1, pending=pending)
        if n_ag + 1 > WRITER_MAX_AD_GROUPS_PER_CAMPAIGN:
            over_w, why = True, why + [f"camp đã có {n_ag} ad group (trần writer {WRITER_MAX_AD_GROUPS_PER_CAMPAIGN})"]
        elif n_ag + 1 > per_camp:
            over_p, why = True, why + [f"camp đã có {n_ag} ad group (trần policy {per_camp})"]
        if over_w:
            notes.append(f"Camp {mc.campaign_id}: vượt trần writer ({'; '.join(why)}) — không đề xuất tạo ad group.")
            continue
        spec = {"kind": "ad_group_create", "product": ctx.code, "customer_id": mc.customer_id,
                "campaign_id": mc.campaign_id, "cell": cell.cell, "purpose": "key_content", "intent_key": ik,
                "expect_source": {"app_id": str(mc.app_id)},
                "ad_groups": [{"name": ag_name, "key_content": list(ks), "language": lg,
                               "ad": {**text, "images": media["images"][:5], "youtube_videos": media["videos"][:5]}}]}
        before, after = T.struct_create_values(F.AD_GROUP_CREATE, spec=spec, intent_key=ik,
                                               parent_campaign_id=mc.campaign_id)
        ev.update(intent_key=ik, generation=gen, name=ag_name, name_exists=_name_taken(ctx, ag_name),
                  over_policy_cap=over_p, caps_why=why, container_status=camp.status, purpose="key_content", **meta)
        if pending is not None:
            pending["ad_groups"] = pending.get("ad_groups", 0) + 1
        out.append(proposal(ctx, mc=mc, campaign_id=mc.campaign_id, cell=cell.cell, rule=R_, fld=F.AD_GROUP_CREATE,
                            before=before, after=after, evidence=ev))
    return out


def plan_result(ctx: Any) -> dict[str, Any]:
    """{"proposals": [...] (gồm việc tay field=None), "notes": [...]}. Thứ tự tất định (ô / camp theo id)."""
    notes: list[str] = []
    out: list[T.Proposal] = []
    if pol(ctx, "enabled", True) is not True:
        return {"proposals": [], "notes": ["Đổi khung: policy structure.enabled = false — máy không tạo gì."]}
    if ctx.control.core_reason or ctx.control.product_core is None:
        return {"proposals": [], "notes": [f"Đổi khung: đặc tính cốt lõi sản phẩm không dùng được "
                                           f"({ctx.control.core_reason or 'chưa nạp'}) — máy không tạo gì."]}
    if tree(ctx) is None:
        return {"proposals": [], "notes": ["Đổi khung: lượt này không có cây live (ad group / ad) — máy không tạo gì "
                                           "(đọc lỗi = từ chối)."]}
    cfg = _create_cfg(ctx)
    month = _month(ctx.as_of)
    pending: dict[str, int] = {"campaigns": 0, "ad_groups": 0}     # đề xuất tạo của chính lượt này (cộng vào trần)
    for cid in sorted(ctx.control.cells):
        cell = ctx.control.cells[cid]
        if cell.is_thematic and cell.structure.create_campaign:
            try:
                out += _thematic_camp(ctx, cell, month, cfg, notes, pending)
            except Exception as e:  # noqa: BLE001 — một ô lỗi không làm hỏng cả lượt (không tạo gì ở ô đó)
                notes.append(f"Ô {cid}: lỗi khi lập kế hoạch camp chuyên đề ({type(e).__name__}: {e}) — không tạo.")
    for cid in sorted(ctx.control.campaigns):
        mc = ctx.control.campaigns[cid]
        if mc.ad_group_plan:
            try:
                out += _key_content_groups(ctx, mc, cfg, notes, pending)
            except Exception as e:  # noqa: BLE001
                notes.append(f"Camp {cid}: lỗi khi lập kế hoạch ad group key content ({type(e).__name__}: {e}).")
    return {"proposals": out, "notes": notes}


def plan(ctx: Any) -> list[T.Proposal]:
    """Đề xuất TẠO (STRUCT_THEMATIC_CAMP, STRUCT_KEY_CONTENT) + việc tay (field=None) của lượt."""
    return list(plan_result(ctx)["proposals"])


# ============================================================================ theo dõi
def _ci_lo(cpi: float, n: float, phi: float) -> float:
    return TS.ci80(cpi, phi, n)[0]


def _phi(ctx: Any, campaign_id: Optional[str]) -> float:
    m = (_g(ctx, "metrics", {}) or {}).get(str(campaign_id or ""))
    p = _g(ctx, "policy")
    floor = float((p.get("metrics.phi_floor") if p is not None else None) or 1.0)
    return max(float(getattr(m, "phi", 0.0) or 0.0), floor, 1.0)


def entity_perf(ctx: Any, rec: Mapping[str, Any], *, entity: str, entity_id: str, platform: Any) -> dict[str, Any]:
    """Số của một thực thể máy tạo từ lúc tạo: chi / chuyển đổi tổng; trên ngày ĐÃ CHÍN sau burn-in: chi, chuyển đổi,
    số ngày chín. Camp: bảng camp × ngày; ad group: adgroup_network_daily."""
    t0 = _day(rec.get("_ts")) or ctx.as_of
    burn = int(pol(ctx, "burn_in_days", 7))
    lag = settle_lag(ctx, platform)
    matured_end = ctx.as_of - timedelta(days=lag)
    rows: list[tuple[date, float, float]] = []
    if entity == "campaign":
        rows = [(d.date, float(d.cost or 0.0), float(d.installs or 0.0)) for d in camp_days(ctx, entity_id)
                if d.date >= t0]
    else:
        rows = [(d, v["cost"], v["conv"]) for d, v in sorted(ag_days(ctx, entity_id).items()) if d >= t0]
    scored = [(d, c, n) for d, c, n in rows if d >= t0 + timedelta(days=burn) and d <= matured_end]
    return {"start": t0.isoformat(), "age_days": (ctx.as_of - t0).days, "spend": sum(c for _d, c, _n in rows),
            "conv": sum(n for _d, _c, n in rows), "spend_scored": sum(c for _d, c, _n in scored),
            "conv_scored": sum(n for _d, _c, n in scored), "matured_days": len({d for d, _c, _n in scored}),
            "has_rows": bool(rows)}


def loser_verdict(ctx: Any, perf: Mapping[str, Any], *, kpi: Optional[float], tcpa: Optional[float],
                  phi: float) -> tuple[Optional[str], dict[str, Any]]:
    """STRUCT_PAUSE_LOSER (§C.4.1 mục 5). (lý do thua | None, số). Bỏ burn-in; chỉ ngày đã chín. Không dùng điểm
    ước lượng — chỉ cận dưới CI80."""
    kill = pol(ctx, "new_thing_kill", {}) or {}
    nums: dict[str, Any] = dict(perf)
    ref = tcpa or kpi
    if ref and float(perf["conv"]) <= 0 and float(perf["spend"]) >= float(kill.get("zero_conv_spend_x_tcpa", 10)) * ref:
        return (f"0 chuyển đổi với chi {_num(perf['spend'])} ≥ {_num(kill.get('zero_conv_spend_x_tcpa', 10))} × tCPA "
                f"({_num(ref)})"), nums
    if not kpi:
        return None, nums
    n, s = float(perf["conv_scored"]), float(perf["spend_scored"])
    if n <= 0:
        return None, nums
    cpi = s / n
    lo = _ci_lo(cpi, n, phi)
    nums.update(cpi_scored=cpi, ci_lo=lo, kpi=kpi)
    burn = int(pol(ctx, "burn_in_days", 7))
    if int(perf["age_days"]) > burn and int(perf["matured_days"]) >= int(kill.get("early_min_matured_days", 7)) \
            and lo > float(kill.get("early_lo80_x_kpi", 1.5)) * kpi:
        return (f"thua sớm: cận dưới CI80 của CPI {_num(lo)} > {_num(kill.get('early_lo80_x_kpi', 1.5))} × KPI "
                f"({_num(kpi)}) trên {perf['matured_days']} ngày đã chín"), nums
    if int(perf["age_days"]) >= int(pol(ctx, "new_thing_eval_days", 21)) \
            and lo > float(pol(ctx, "loser_lo80_x_kpi", 1.2)) * kpi:
        return (f"tới ngày chấm: cận dưới CI80 của CPI {_num(lo)} > {_num(pol(ctx, 'loser_lo80_x_kpi', 1.2))} × KPI "
                f"({_num(kpi)})"), nums
    return None, nums


def _enabled_cell_camps(ctx: Any, cell_id: str) -> list[str]:
    tr = tree(ctx)
    return [cid for cid, mc in ctx.control.campaigns.items() if mc.cell == cell_id and tr is not None
            and cid in tr.campaigns and tr.campaigns[cid].status == "ENABLED"]


def _evidence_last(ctx: Any, camp: T.LiveCampaign, ag: Optional[T.LiveAdGroup], cell_id: Optional[str]
                   ) -> dict[str, Any]:
    """Cờ "cái cuối cùng" cho classify (§A.8 ngoại lệ T1): ad group ENABLED cuối của camp, ad group cuối mang chủ đề
    cốt lõi trong camp, camp ENABLED cuối của ô."""
    out: dict[str, Any] = {}
    core_names = {th.name for th in (getattr(ctx.control.product_core, "themes", None) or [])}
    if ag is not None:
        en = [g for g in camp.ad_groups.values() if g.status == "ENABLED"]
        out["last_enabled_ad_group"] = len(en) <= 1 and ag.status == "ENABLED"
        cores = set(ag.key_content) & core_names if ag.kc_source in ("declared", "registered", "mixed") else set()
        if cores:
            others = [g for g in en if g.ad_group_id != ag.ad_group_id and set(g.key_content) & cores
                      and g.kc_source in ("declared", "registered", "mixed")]
            out["last_core_ad_group"] = not others
    else:
        out["last_enabled_campaign_of_cell"] = _enabled_cell_camps(ctx, str(cell_id or "")) == [camp.campaign_id]
    return out


def _enable_props(ctx: Any, notes: list[str]) -> list[T.Proposal]:
    """STRUCT_ENABLE: thực thể máy tạo (purpose ≠ test — test do testing_uac bật) còn PAUSED từ lúc tạo, chưa từng bật,
    người chưa đụng. Camp: delta_spend_day = ngân sách ngày LIVE; ad group trong camp đang chạy: max(0, ngân sách camp −
    chi TB 7 ngày). Thiếu số → không ghi delta (classify: FORBIDDEN)."""
    tr = tree(ctx)
    out: list[T.Proposal] = []
    for rec in struct_records(ctx.ledger):
        if rec.get("purpose") in ("test", "merge"):
            continue                                      # test do testing_uac bật; ad group gộp chỉ bật qua T_MERGE
        t0 = _ts(rec.get("_ts"))
        if rec.get("kind") in S.CAMPAIGN_KINDS:
            cid = str(rec.get("campaign_id"))
            mc = ctx.control.campaigns.get(cid)
            c = tr.campaigns.get(cid)
            if mc is None or c is None or c.status != "PAUSED":
                continue
            st, act = last_status(ctx.ledger, "campaign", cid, "PAUSED")
            if act is not None or _human_touched(ctx.ledger, cid, t0):
                continue                                  # đã từng bật / máy đã dừng / người đụng → không tự bật
            if _live_actions(ctx.ledger, lambda a: _status_target(a.proposal)[:2] == ("campaign", cid)):
                continue
            ev: dict[str, Any] = {"entity": "campaign", "struct_action_id": rec.get("action_id"),
                                  "intent_key": rec.get("intent_key"), "purpose": rec.get("purpose"),
                                  "created_budget": rec.get("daily_budget")}
            if c.budget is not None:
                ev["delta_spend_day"] = float(c.budget)
            else:
                ev["delta_missing"] = "không đọc được ngân sách ngày live của camp"
            out.append(proposal(ctx, mc=mc, campaign_id=cid, cell=mc.cell, rule=R.STRUCT_ENABLE, fld=F.STATUS,
                                before="PAUSED", after="ENABLED", evidence=ev, review_days=7))
        elif rec.get("kind") == "ad_group_create":
            cid = str(rec.get("campaign_id"))
            mc = ctx.control.campaigns.get(cid)
            c = tr.campaigns.get(cid)
            if mc is None or c is None:
                continue
            for agid in rec.get("ad_group_ids") or []:
                g = c.ad_groups.get(str(agid))
                if g is None or g.status != "PAUSED":
                    continue
                st, act = last_status(ctx.ledger, "ad_group", str(agid), "PAUSED")
                if act is not None or _human_touched(ctx.ledger, cid, t0):
                    continue
                if _live_actions(ctx.ledger, lambda a, x=str(agid): _status_target(a.proposal)[:2] == ("ad_group", x)):
                    continue
                ev = {"entity": "ad_group", "ad_group_id": str(agid), "struct_action_id": rec.get("action_id"),
                      "intent_key": rec.get("intent_key"), "purpose": rec.get("purpose")}
                if c.status == "ENABLED":
                    m = (_g(ctx, "metrics", {}) or {}).get(cid)
                    bud = c.budget
                    if bud is not None and m is not None and m.spend_avg7 is not None:
                        ev["delta_spend_day"] = max(0.0, float(bud) - float(m.spend_avg7))
                    else:
                        ev["delta_missing"] = "thiếu ngân sách camp chứa hoặc chi TB 7 ngày"
                else:
                    ev["delta_spend_day"] = 0.0           # camp chứa đang dừng: bật ad group không làm chi tăng
                out.append(proposal(ctx, mc=mc, campaign_id=cid, cell=mc.cell, rule=R.STRUCT_ENABLE,
                                    fld=F.AD_GROUP_STATUS,
                                    before=T.entity_status_value(F.AD_GROUP_STATUS, ad_group_id=str(agid),
                                                                 status="PAUSED"),
                                    after=T.entity_status_value(F.AD_GROUP_STATUS, ad_group_id=str(agid),
                                                                status="ENABLED"), evidence=ev, review_days=7))
    return out


def _pause_ag(ctx: Any, mc: T.ManagedCampaign, camp: T.LiveCampaign, g: T.LiveAdGroup, rule: T.RuleId,
              ev: Mapping[str, Any]) -> T.Proposal:
    return proposal(ctx, mc=mc, campaign_id=mc.campaign_id, cell=mc.cell, rule=rule, fld=F.AD_GROUP_STATUS,
                    before=T.entity_status_value(F.AD_GROUP_STATUS, ad_group_id=g.ad_group_id, status=g.status),
                    after=T.entity_status_value(F.AD_GROUP_STATUS, ad_group_id=g.ad_group_id, status="PAUSED"),
                    evidence={**dict(ev), "ad_group_id": g.ad_group_id, "entity": "ad_group",
                              **_evidence_last(ctx, camp, g, mc.cell)})


def _disapproved_props(ctx: Any) -> list[T.Proposal]:
    """STRUCT_DISAPPROVED_PAUSE: ad bị Google từ chối và ad group không còn ad ENABLED nào được duyệt → tạm dừng ad
    group (an toàn — áp cả ad group chưa khai). Cần đòn `ad_group_status` của camp."""
    tr = tree(ctx)
    out = []
    for cid in sorted(ctx.control.campaigns):
        mc = ctx.control.campaigns[cid]
        c = tr.campaigns.get(cid)
        if c is None or F.AD_GROUP_STATUS not in [F(x) for x in mc.allowed_levers or []]:
            continue
        for agid in sorted(c.ad_groups):
            g = c.ad_groups[agid]
            if g.status != "ENABLED":
                continue
            bad = [ad for ad in g.ads if ad.status == "ENABLED" and ad.approval_status in DISAPPROVED]
            good = [ad for ad in g.ads if ad.status == "ENABLED" and ad.approval_status not in DISAPPROVED]
            if not bad or good:
                continue
            if _live_actions(ctx.ledger, lambda a, x=agid: _status_target(a.proposal)[:2] == ("ad_group", x)):
                continue
            mine = machine_entities(ctx.ledger).get(agid)
            out.append(_pause_ag(ctx, mc, c, g, R.STRUCT_DISAPPROVED_PAUSE, {
                "ad_ids": [ad.ad_id for ad in bad], "approval_status": bad[0].approval_status,
                "creator": "machine" if mine is not None else "human",
                "intent_key": (mine or {}).get("intent_key")}))
    return out


def _loser_props(ctx: Any, notes: list[str]) -> list[T.Proposal]:
    """STRUCT_PAUSE_LOSER chỉ cho thực thể MÁY tạo (purpose thematic / key_content / merge); ad group / camp người tạo
    kém → việc tay (MANUAL) trong báo cáo."""
    tr = tree(ctx)
    month = _month(ctx.as_of)
    out: list[T.Proposal] = []
    for rec in struct_records(ctx.ledger):
        if rec.get("purpose") not in LOSER_PURPOSES:
            continue
        cid = str(rec.get("campaign_id"))
        mc = ctx.control.campaigns.get(cid)
        c = tr.campaigns.get(cid)
        if mc is None or c is None:
            continue
        cell = ctx.control.cells.get(mc.cell)
        kpi, _mb = _cell_kpi(ctx.control, mc.cell, month)
        if rec.get("kind") in S.CAMPAIGN_KINDS:
            if c.status != "ENABLED":
                continue
            perf = entity_perf(ctx, rec, entity="campaign", entity_id=cid, platform=cell.platform if cell else None)
            why, nums = loser_verdict(ctx, perf, kpi=kpi, tcpa=camp_tcpa(ctx, cid), phi=_phi(ctx, cid))
            if why and not _live_actions(ctx.ledger, lambda a: _status_target(a.proposal)[:2] == ("campaign", cid)):
                out.append(proposal(ctx, mc=mc, campaign_id=cid, cell=mc.cell, rule=R.STRUCT_PAUSE_LOSER, fld=F.STATUS,
                                    before="ENABLED", after="PAUSED",
                                    evidence={"entity": "campaign", "why": why, "intent_key": rec.get("intent_key"),
                                              "creator": "machine", **nums,
                                              **_evidence_last(ctx, c, None, mc.cell)}))
            continue
        for agid in rec.get("ad_group_ids") or []:
            g = c.ad_groups.get(str(agid))
            if g is None or g.status != "ENABLED":
                continue
            perf = entity_perf(ctx, rec, entity="ad_group", entity_id=str(agid),
                               platform=cell.platform if cell else None)
            why, nums = loser_verdict(ctx, perf, kpi=kpi, tcpa=camp_tcpa(ctx, cid), phi=_phi(ctx, cid))
            if why and not _live_actions(ctx.ledger, lambda a, x=str(agid): _status_target(a.proposal)[:2]
                                         == ("ad_group", x)):
                out.append(_pause_ag(ctx, mc, c, g, R.STRUCT_PAUSE_LOSER, {"why": why,
                                                                          "intent_key": rec.get("intent_key"),
                                                                          "creator": "machine", **nums}))
    # ad group KHAI BÁO do người tạo mà kém → chỉ MANUAL (không tự dừng vì hiệu suất)
    mine = machine_entities(ctx.ledger)
    fb = _g(ctx, "facts")
    if fb is not None and any(n.ad_group_id for n in fb.network):
        for cid in sorted(ctx.control.campaigns):
            mc = ctx.control.campaigns[cid]
            c = tr.campaigns.get(cid)
            if c is None:
                continue
            kpi, _mb = _cell_kpi(ctx.control, mc.cell, month)
            cell = ctx.control.cells.get(mc.cell)
            for d in mc.ad_groups:
                g = c.ad_groups.get(d.ad_group_id)
                if g is None or g.status != "ENABLED" or d.ad_group_id in mine:
                    continue
                rec = {"_ts": (ctx.as_of - timedelta(days=28)).isoformat()}
                perf = entity_perf(ctx, rec, entity="ad_group", entity_id=d.ad_group_id,
                                   platform=cell.platform if cell else None)
                if not perf["has_rows"]:
                    continue
                perf["age_days"] = max(int(perf["age_days"]), int(pol(ctx, "new_thing_eval_days", 21)))
                why, nums = loser_verdict(ctx, perf, kpi=kpi, tcpa=camp_tcpa(ctx, cid), phi=_phi(ctx, cid))
                if why:
                    out.append(manual(ctx, rule=R.STRUCT_PAUSE_LOSER, mc=mc, campaign_id=cid, cell=mc.cell,
                                      evidence={"ad_group_id": d.ad_group_id, "creator": "human", "why": why, **nums},
                                      text=f"Ad group {d.ad_group_id} ({g.name}) do người tạo kém 28 ngày qua ({why}) — "
                                           "máy không tự dừng; người xem xét tạm dừng."))
    return out


def _overlap_props(ctx: Any) -> list[T.Proposal]:
    """STRUCT_OVERLAP_PAUSE (§C.4.1 mục 3): camp chuyên đề K (ô thematic) đã qua `overlap_pause_after_conversions`
    chuyển đổi kể từ khi tạo → tạm dừng ad group mang ĐÚNG K trong camp core cùng thị trường (ô cha). Ad group máy tạo
    → AUTO; do người tạo → T1 (evidence.creator)."""
    tr = tree(ctx)
    need = float(pol(ctx, "overlap_pause_after_conversions", 100))
    out: list[T.Proposal] = []
    mine = machine_entities(ctx.ledger)
    for cid in sorted(ctx.control.campaigns):
        mc = ctx.control.campaigns[cid]
        cell = ctx.control.cells.get(mc.cell)
        if cell is None or not cell.is_thematic or not cell.key_content:
            continue
        rec = mine.get(cid)
        start = _day((rec or {}).get("_ts")) or (ctx.as_of - timedelta(days=60))
        conv = sum(float(d.installs or 0.0) for d in camp_days(ctx, cid) if d.date >= start)
        if conv < need:
            continue
        ks = set(cell.key_content)
        parent = ctx.control.cells.get(str(cell.parent_cell or ""))
        if parent is None:
            continue
        for core_mc in [m for m in ctx.control.campaigns.values() if m.cell == parent.cell]:
            c = tr.campaigns.get(core_mc.campaign_id)
            if c is None or F.AD_GROUP_STATUS not in [F(x) for x in core_mc.allowed_levers or []]:
                continue
            for d in core_mc.ad_groups:
                g = c.ad_groups.get(d.ad_group_id)
                if g is None or g.status != "ENABLED" or d.mixed or set(d.key_content) != ks:
                    continue
                if (mine.get(d.ad_group_id) or {}).get("purpose") == "test":
                    continue                              # ad group test đang đóng băng (§D.5) — testing_uac quyết
                if _live_actions(ctx.ledger, lambda a, x=d.ad_group_id: _status_target(a.proposal)[:2]
                                 == ("ad_group", x)):
                    continue
                out.append(_pause_ag(ctx, core_mc, c, g, R.STRUCT_OVERLAP_PAUSE, {
                    "thematic_campaign_id": cid, "thematic_conversions": conv, "threshold": need,
                    "key_content": sorted(ks),
                    "creator": "machine" if d.ad_group_id in mine else "human"}))
    return out


def watch_result(ctx: Any) -> dict[str, Any]:
    notes: list[str] = []
    if tree(ctx) is None:
        return {"proposals": [], "notes": ["Đổi khung: không có cây live — không bật / dừng thực thể máy tạo lượt này."]}
    out: list[T.Proposal] = []
    for fn in (_disapproved_props, _overlap_props):
        try:
            out += fn(ctx)
        except Exception as e:  # noqa: BLE001
            notes.append(f"Đổi khung: lỗi {fn.__name__} ({type(e).__name__}: {e}).")
    for fn in (_loser_props, _enable_props):
        try:
            out += fn(ctx, notes)
        except Exception as e:  # noqa: BLE001
            notes.append(f"Đổi khung: lỗi {fn.__name__} ({type(e).__name__}: {e}).")
    # một thực thể chỉ MỘT lệnh mỗi lượt (phanh trước bật): bỏ đề xuất trùng đích, giữ cái đến trước
    seen: set[tuple[Optional[str], Optional[str]]] = set()
    uniq = []
    for p in out:
        key = _status_target(p)[:2] if p.field is not None else (None, None)
        if p.field is not None and key in seen:
            continue
        seen.add(key)
        uniq.append(p)
    return {"proposals": uniq, "notes": notes}


def watch(ctx: Any) -> list[T.Proposal]:
    """Bật / tạm dừng thực thể máy tạo (STRUCT_ENABLE, STRUCT_PAUSE_LOSER, STRUCT_DISAPPROVED_PAUSE,
    STRUCT_OVERLAP_PAUSE) + việc tay cho thực thể người tạo kém."""
    return list(watch_result(ctx)["proposals"])


# ============================================================================ hoàn
def rollback_for(action: T.Action, ledger: T.LedgerState) -> Optional[T.Proposal]:
    """Lệnh hoàn của MỘT lệnh cấu trúc (I12): lệnh tạo → MỘT lệnh tạm dừng thực thể đỉnh (camp với nhân bản, ad group
    với tạo ad group — structops.rollback_target trên STRUCT_CREATED của action); lệnh trạng thái ad group / ad → đảo
    trạng thái (khuôn hoàn cũ); hạn camp → về hạn cũ (đặt hạn lần đầu không hoàn được — trả None). Không có bản ghi /
    không phải lệnh cấu trúc → None (approvals báo không hoàn được).

    Luật của đề xuất = EMAIL_ROLLBACK; approvals._rollback_line đổi `rule_id` (STOP_ROLLBACK khi DUNG HOAN) và thêm
    evidence người hoàn — giữ đúng giao diện cố định §H `rollback_for(action, ledger)`."""
    p = action.proposal
    f = p.field
    rule_id = R.EMAIL_ROLLBACK
    ev: dict[str, Any] = {"rollback_of": action.action_id}
    if (p.evidence or {}).get("test_id"):
        ev["test_id"] = p.evidence["test_id"]

    def mk(campaign_id: str, customer_id: str, app_id: str, cell: Optional[str], fld: T.Field, before: Any,
           after: Any, extra: Mapping[str, Any]) -> T.Proposal:
        d = T.direction_of(fld, before, after)
        return T.Proposal(product=p.product, customer_id=str(customer_id), campaign_id=str(campaign_id),
                          app_id=str(app_id), cell=cell, rule_id=T.RuleId(rule_id), field=fld, before=before,
                          after=after, step_pct=None, direction=d, currency=p.currency, evidence={**ev, **dict(extra)},
                          expectation=None,
                          rollback_condition=T.RollbackCondition("Lệnh hoàn không tự hoàn lại.", []),
                          review_date=None, campaign_name=p.campaign_name, parent_id=action.action_id,
                          is_increase=d is T.Direction.UP, source="email")
    if f in T.CREATE_FIELDS:
        rec = record_of_action(ledger, action.action_id)
        if rec is None:
            return None
        tgt = S.rollback_target({k: v for k, v in rec.items() if not str(k).startswith("_")})
        kind, eid = str(tgt.get("kind")), str(tgt.get("id"))
        if kind == "campaign":
            st, _a = last_status(ledger, "campaign", eid, str(rec.get("created_status") or "PAUSED"))
            return mk(eid, rec.get("account"), rec.get("app_id"), rec.get("cell"), F.STATUS, st or "PAUSED", "PAUSED",
                      {"entity": "campaign", "intent_key": rec.get("intent_key")})
        st, _a = last_status(ledger, "ad_group", eid, str(rec.get("created_status") or "PAUSED"))
        return mk(str(rec.get("campaign_id")), rec.get("account"), rec.get("app_id"), rec.get("cell"),
                  F.AD_GROUP_STATUS,
                  T.entity_status_value(F.AD_GROUP_STATUS, ad_group_id=eid, status=st or "PAUSED"),
                  T.entity_status_value(F.AD_GROUP_STATUS, ad_group_id=eid, status="PAUSED"),
                  {"entity": "ad_group", "ad_group_id": eid, "intent_key": rec.get("intent_key")})
    if f in T.ENTITY_STATUS_FIELDS:
        if not isinstance(p.before, Mapping) or not isinstance(p.after, Mapping):
            return None
        return mk(p.campaign_id, p.customer_id, p.app_id, p.cell, f, dict(p.after), dict(p.before), {})
    if f is F.END_DATE:
        b = T.money_or_status(F.END_DATE, p.before)
        if b is None:
            return None
        return mk(p.campaign_id, p.customer_id, p.app_id, p.cell, F.END_DATE,
                  T.money_or_status(F.END_DATE, p.after), b, {})
    return None


__all__ = ["SKELETON", "Ctx", "ctx_from", "plan", "plan_result", "watch", "watch_result", "rollback_for",
           "compose_text", "struct_records", "machine_entities", "enabled_machine_entities", "ledger_lines",
           "last_status", "media_for",
           "reuse_text", "kc_ad_groups", "expect_source", "entity_perf", "loser_verdict", "caps_check", "slug"]
