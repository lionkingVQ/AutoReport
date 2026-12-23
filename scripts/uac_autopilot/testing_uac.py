"""testing_uac — test KEY CONTENT theo yêu cầu cho UAC (SPEC v3 §D). Chủ: gói U5.

LuongTD 11/11/2026: "tách campaign ra và phân bổ tối đa 20% budget theo KPI để testing các key content mới khi được user
yêu cầu". Test sống trên SỔ MÁY (dòng TEST_* — detail theo autopilot_core.testing.RECORDS), không trong control: sửa
control đổi mã băm và đưa sản phẩm về SHADOW. Máy KHÔNG tự mở test chủ đề mới — chỉ khi người yêu cầu (dòng TEST, câu
tự nhiên đã xác nhận, lệnh tay `request-test`) VÀ xác nhận phiếu (`DUYET <mã test> <mã>`, scope HMAC loại "test" gắn
plan_sha256). Lõi tất định dùng chung: autopilot_core.testing (design / interim / judge / test_state). Truy vấn sổ:
ledger.test_records / open_tests / tests_for_commitment. Thực thể tạo bằng hợp đồng sổ I5 (structure.* dựng spec).

Giao diện cố định (§H):
    plan(ctx)                                      -> list[Proposal]   T_OPEN (+ cặp hạ ngân sách camp cha khi D01)
    watch(ctx)                                     -> list[Proposal]   STRUCT_ENABLE (test) / T_BRAKE / T_EXTEND /
                                                                       T_MERGE / T_CLOSE (+ việc tay T2)
    handle_command(cmd, sender, *, product, ledger, now, …) -> ApplyResult
        TEST / DUYET / HOAN / TUCHOI trên mã test (đuôi 9000–9999) → dòng sổ (TEST_REQUEST / TEST_PLAN / TEST_CONFIRM /
        TEST_ABORT + đề xuất tạm dừng thực thể test khi HOAN) — cùng dạng approvals.apply_command (chưa run_id + băm)
    frozen_entities(state)                         -> set[str]   camp / ad group test đang mở — luật số không đụng
    reserved_daily(cell_id, state, as_of)          -> float      phần phong bì ngày ô cha giữ chỗ cho camp test
    stop_all(state, now)                           -> list[Proposal]   DUNG HOAN: tạm dừng MỌI thực thể test đang mở

Thêm (run.py / gói Z nối): `review(ctx)` (đề xuất + dòng sổ TEST_OPEN / TEST_CHECK / TEST_RESULT / TEST_CLOSE /
TEST_ABORT + hàng báo cáo), `design_context(ctx, req)` (truyền vào handle_command(design=…) để lập phiếu ngay khi
đọc thư), `design_pending(ctx)` (lập phiếu cho TEST_REQUEST còn chờ), `issue_token`, `nl_test_ctx`, `report_rows`,
`mail_lines`. Không chứa mã sản phẩm, thị trường, chủ đề hay ngôn ngữ nào.
"""
from __future__ import annotations

import calendar
import dataclasses
import math
import statistics
import sys
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from autopilot_core import structops as S  # noqa: E402
from autopilot_core import testing as TS  # noqa: E402
from uac_autopilot import ledger as L  # noqa: E402
from uac_autopilot import structure as ST  # noqa: E402
from uac_autopilot import types as T  # noqa: E402

SKELETON = False    # U5 đã điền luật (selftest khung trong contract chỉ chạy khi cờ còn True)

R = T.RuleId
F = T.Field
NETWORK = "GG"
ACTION_PREFIX = "GA"
OPEN_STATES = ("CONFIRMED", "OPENING", "RUNNING", "EXTENDED", "JUDGED", "CLOSING")
RUN_STATES = ("OPENING", "RUNNING", "EXTENDED", "JUDGED", "CLOSING")
PRE_OPEN = ("REQUESTED", "PLANNED", "CONFIRMED")
K_QUOTED = "_test"            # K của chữ test khi chủ đề là chuỗi nguyên văn (chưa khai) — copy_gate dùng thuật ngữ truyền thẳng
HOAN_TTL_EXTRA_DAYS = 7
EXTEND_LEAD_DAYS = 2          # camp test thắng: gia hạn khi còn ≤ 2 ngày tới end_date


def _now_utc() -> datetime:
    return datetime.now(timezone.utc)


def _iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds")


def _ts(v: Any) -> Optional[datetime]:
    return ST._ts(v)


def _day(v: Any) -> Optional[date]:
    return ST._day(v)


def _num(v: Any) -> str:
    return TS._fmt(v)


def _pct(v: Any) -> str:
    return TS._pct(v)


def cfg_of(policy: Any) -> dict[str, Any]:
    """Khối `testing` hiệu lực (mặc định §D.10 + policy đã siết theo control; trần cứng giữ ở lõi)."""
    blk = policy.get("testing") if policy is not None else None
    return TS.config_for(NETWORK, blk if isinstance(blk, Mapping) else None)


def _line(event: T.LedgerEvent, product: str, **kw: Any) -> dict[str, Any]:
    out: dict[str, Any] = {"event": event.value, "product": product}
    for k, v in kw.items():
        if k not in T.LEDGER_FIELDS:
            raise T.UacError(f"testing_uac: khoá sổ lạ '{k}'")
        out[k] = v
    return out


def _alert(product: str, code: str, text: str, *, p: str = "P2", mail: Any = None) -> dict[str, Any]:
    detail: dict[str, Any] = {"p": p, "code": code, "text": text}
    if mail is not None and getattr(mail, "message_id", None):
        detail["message_id_sha256"] = T.sha256_hex(str(mail.message_id))
    return _line(T.LedgerEvent.ALERT, product, actor="system", note=text, detail=detail)


def _tline(event: T.LedgerEvent, product: str, detail: Mapping[str, Any], *, actor: str = "system", note: str = "",
           approval: Optional[Mapping[str, Any]] = None) -> dict[str, Any]:
    kw: dict[str, Any] = {"actor": actor, "note": note, "detail": T.to_jsonable(dict(detail))}
    if approval is not None:
        kw["approval"] = dict(approval)
    return _line(event, product, **kw)


# ============================================================================ sổ
def _lines_of(state: T.LedgerState, tid: str) -> list[dict[str, Any]]:
    t = str(tid or "").upper()
    return [ln for ln in state.test_lines or [] if str((ln.get("detail") or {}).get("test_id") or "").upper() == t]


def _detail(state: T.LedgerState, tid: str, event: str) -> Optional[dict[str, Any]]:
    ds = [dict(ln.get("detail") or {}, _ts=ln.get("ts")) for ln in _lines_of(state, tid) if ln.get("event") == event]
    return ds[-1] if ds else None


def state_of(state: T.LedgerState, tid: str, now: datetime) -> str:
    return TS.test_state(_lines_of(state, tid), tid, now=now)


def plan_of(state: T.LedgerState, tid: str) -> Optional[TS.TestPlan]:
    d = _detail(state, tid, "TEST_PLAN")
    if not d or not isinstance(d.get("plan"), Mapping):
        return None
    try:
        return TS.plan_from_dict(d["plan"])
    except Exception:  # noqa: BLE001 — phiếu hỏng = không có phiếu (đọc lỗi = từ chối)
        return None


def records(state: T.LedgerState, now: datetime) -> list[dict[str, Any]]:
    return L.test_records(state, now=now)


def record(state: T.LedgerState, tid: str, now: datetime) -> Optional[dict[str, Any]]:
    t = str(tid or "").upper()
    return next((r for r in records(state, now) if r["test_id"] == t), None)


def test_ids(state: T.LedgerState) -> list[str]:
    out: list[str] = []
    for ln in state.test_lines or []:
        tid = str((ln.get("detail") or {}).get("test_id") or "").upper()
        if tid and tid not in out:
            out.append(tid)
    return out


def _entities(state: T.LedgerState, tid: str) -> list[dict[str, Any]]:
    """Thực thể máy tạo mang test_id: [{kind: campaign|ad_group, id, campaign_id, rec}]."""
    out = []
    for rec in ST.struct_records(state):
        if str(rec.get("test_id") or "").upper() != str(tid).upper() or rec.get("purpose") != "test":
            continue
        if rec.get("kind") in S.CAMPAIGN_KINDS:
            out.append({"kind": "campaign", "id": str(rec["campaign_id"]), "campaign_id": str(rec["campaign_id"]),
                        "rec": rec})
        else:
            for ag in rec.get("ad_group_ids") or []:
                out.append({"kind": "ad_group", "id": str(ag), "campaign_id": str(rec["campaign_id"]), "rec": rec})
    return out


def _effective_end(state: T.LedgerState, tid: str, plan: TS.TestPlan) -> tuple[date, int]:
    """(ngày kết thúc hiệu lực, số ngày kế hoạch hiệu lực) — có kéo dài (TEST_CHECK state EXTENDED / T_EXTEND đã
    áp) thì theo hạn mới."""
    end = plan.end_date
    op = _detail(state, tid, "TEST_OPEN")
    if op and _day(op.get("end_date")):
        end = _day(op["end_date"])
    for ln in _lines_of(state, tid):
        d = ln.get("detail") or {}
        # testing F6: camp test có hạn phía nền tảng — hạn mới chỉ có hiệu lực khi T_EXTEND ĐÃ ÁP (vòng dưới); dòng
        # TEST_CHECK EXTENDED chỉ là ý định. Ad group không có hạn phía nền tảng → kéo dài ghi ở TEST_CHECK là đủ
        if plan.split != "CAMP" and ln.get("event") == "TEST_CHECK" \
                and str(d.get("state") or "").upper() == "EXTENDED" and _day(d.get("end_date")):
            end = max(end, _day(d["end_date"]))
    for a in state.actions.values():
        if (a.state in T.APPLIED_STATES and a.proposal.field is F.END_DATE
                and str((a.proposal.evidence or {}).get("test_id") or "").upper() == tid):
            d = _day(a.proposal.after)
            if d:
                end = max(end, d)
    start = _day((op or {}).get("_ts")) or (plan.end_date - timedelta(days=plan.days_planned))
    return end, max(1, (end - start).days)


# ============================================================================ mã HMAC (scope loại "test")
def test_scope(verb: str, *, test_id: str, product: str, plan_sha256: str, expires_at: Optional[str]) -> dict[str, Any]:
    """Phạm vi băm mã của lệnh trên mã test: gắn plan_sha256 (đổi phiếu → mã cũ vô hiệu)."""
    return {"verb": str(verb), "kind": "test", "test_id": str(test_id).upper(), "product": str(product),
            "plan_sha256": str(plan_sha256 or ""), "expires_at": expires_at}


def expiry(verb: str, state: T.LedgerState, tid: str) -> Optional[str]:
    """Hạn mã: DUYET = confirm_expires_at của TEST_PLAN; HOAN = hạn xác nhận + 42 + 7 ngày (đủ phủ cả test). Suy lại
    được từ sổ nên kiểm được mà không lưu mã."""
    d = _detail(state, tid, "TEST_PLAN")
    exp = _ts((d or {}).get("confirm_expires_at"))
    if exp is None:
        return None
    if str(verb) == "HOAN":
        exp = exp + timedelta(days=TS.TEST_MAX_PLANNED_DAYS + HOAN_TTL_EXTRA_DAYS)
    return _iso(exp)


def scope_for(verb: str, state: T.LedgerState, tid: str, product: str) -> Optional[dict[str, Any]]:
    d = _detail(state, tid, "TEST_PLAN")
    if not d:
        return None
    return test_scope(verb, test_id=tid, product=product, plan_sha256=str(d.get("plan_sha256") or ""),
                      expires_at=expiry(verb, state, tid))


def issue_token(verb: str, tid: str, state: T.LedgerState, *, product: str, key: bytes) -> Optional[str]:
    """Mã cho thư phiếu (DUYET) / thư ngày (HOAN). Không lưu mã ở đâu (chỉ băm khi đã dùng)."""
    from uac_autopilot import approvals as AP
    sc = scope_for(verb, state, tid, product)
    if sc is None or not key:
        return None
    return AP.issue_token(sc, key)


# ============================================================================ lệnh email
def _sender_tier(sender: T.SenderCheck, control: Optional[T.ControlFile] = None) -> Optional[T.ActionClass]:
    """Bậc HIỆU LỰC của người gửi cho luật test = min(bậc danh bạ runner, bậc trong control.approver_tiers) — cùng ý
    "mọi lệnh trừ DUNG theo bậc hiệu lực trong control" của approvals.apply_command (người T2 ở danh bạ nhưng chỉ T1 trong
    control là T1 ở đây). Có control mà người không có tên trong đó → None (bậc thấp nhất). Không control → bậc danh bạ."""
    if sender.max_tier is None:
        return None
    tier = T.ActionClass(sender.max_tier)
    if control is None:
        return tier
    from uac_autopilot import approvals as AP
    ct = AP.control_tier(control, sender.handle)
    if ct is None:
        return None
    return ct if T.TIER_RANK.get(ct, -1) < T.TIER_RANK.get(tier, -1) else tier


def _parent_cell(control: T.ControlFile, market: str) -> tuple[Optional[T.Cell], str]:
    """Ô cha của test ở thị trường: ô bật `structure.allow_test` (ưu tiên core). Tập đóng — không đoán."""
    cells = [c for c in control.cells.values() if c.market == market]
    if not cells:
        return None, f"thị trường {market} không thuộc ô nào trong control"
    ok = [c for c in cells if c.structure.allow_test]
    if not ok:
        return None, f"ô của {market} chưa bật structure.allow_test trong control — máy không mở test ở đây"
    core = [c for c in ok if c.role == "core"] or ok
    if len(core) > 1:
        return None, (f"{market} có {len(core)} ô cho phép test ({', '.join(c.cell for c in core)}) — máy không đoán; "
                      "khai một ô allow_test cho mỗi thị trường")
    return core[0], ""


def nl_test_ctx(control: Optional[T.ControlFile]) -> Optional[dict[str, Any]]:
    """`test_ctx` cho autopilot_core.nl_intent.interpret (đọc ý REQUEST_TEST): tập ô cho phép test + content theme.
    Control không có ô nào allow_test → None (không đọc ý test bằng câu tự nhiên)."""
    if control is None or not any(c.structure.allow_test for c in control.cells.values()):
        return None
    core = getattr(control, "product_core", None)
    themes = [dict(th.raw) for th in (getattr(core, "content_themes", None) or [])]
    return {"markets": sorted({c.market for c in control.cells.values() if c.structure.allow_test}),
            "themes": themes}


def _declared_themes(control: Optional[T.ControlFile]) -> list[dict[str, Any]]:
    """Content theme đã khai trong product_core của control (dạng thô: name / label / terms)."""
    core = getattr(control, "product_core", None) if control is not None else None
    return [dict(th.raw) for th in (getattr(core, "content_themes", None) or [])]


def _theme_terms(control: T.ControlFile, theme: Optional[str], extra: Mapping[str, Sequence[str]]
                 ) -> tuple[Optional[dict[str, list[str]]], str]:
    """Thuật ngữ NGUYÊN VĂN của test: chủ đề đã khai → `terms` của content theme (+ chữ: người đưa); chuỗi ngoặc kép
    → chính chuỗi đó. LLM không mở rộng thuật ngữ (I14)."""
    out: dict[str, list[str]] = {}
    if theme:
        core = getattr(control, "product_core", None)
        raw = core.content_theme(theme) if core is not None else None
        if raw is None:
            return None, f"chủ đề '{theme}' chưa khai trong product_core (content_themes) — dùng chuỗi trong ngoặc kép"
        for lg, lst in (raw.get("terms") or {}).items():
            if not str(lg).startswith("_"):
                out[str(lg)] = [str(x) for x in lst or []]
    for lg, lst in (extra or {}).items():
        cur = out.setdefault(str(lg), [])
        cur += [str(x) for x in lst or [] if str(x) not in cur]
    if not any(out.values()):
        return None, "không có thuật ngữ chủ đề nào"
    return out, ""


def handle_command(cmd: T.ApprovalCommand, sender: T.SenderCheck, *, product: str, ledger: T.LedgerState,
                   now: datetime) -> T.ApplyResult:
    """Giao diện cố định §H. Không có control / policy / khoá trong chữ ký → TEST bị từ chối (thiếu control) và mã
    DUYET / HOAN không kiểm được (thiếu khoá) — đọc lỗi = từ chối. approvals.apply_command gọi `handle` kèm ngữ cảnh."""
    return handle(cmd, sender, product=product, ledger=ledger, now=now)


def handle(cmd: T.ApprovalCommand, sender: T.SenderCheck, *, product: str, ledger: T.LedgerState,
           now: datetime, control: Optional[T.ControlFile] = None, policy: Optional[T.PolicyBundle] = None,
           keys: Optional[Mapping[str, bytes]] = None, mail: Any = None,
           design: Optional[Callable[[TS.TestRequest], Any]] = None, source: Optional[str] = None) -> T.ApplyResult:
    """Lệnh email trên test → các dòng sổ cần ghi (người gọi bổ sung run_id + 4 mã băm, như approvals.apply_command).
    Người gửi đã được approvals kiểm (verify_sender + tier tối thiểu); ở đây kiểm phần riêng của test."""
    verb = T.ApprovalVerb(cmd.verb)
    by = sender.handle or ""
    if verb is T.ApprovalVerb.TEST:
        return _on_test(cmd, sender, product=product, ledger=ledger, now=now, control=control, policy=policy,
                        mail=mail, design=design, source=source)
    tid = str(cmd.target or "").upper()
    if not TS.is_test_id(tid):
        return [_alert(product, "TEST_ID_INVALID", f"{verb.value} {cmd.target}: không phải mã test.", mail=mail)]
    if tid not in test_ids(ledger):
        return [_alert(product, "TEST_UNKNOWN", f"{verb.value} {tid}: không có test này trên sổ của {product}.",
                       mail=mail)]
    st = state_of(ledger, tid, now)
    req = _detail(ledger, tid, "TEST_REQUEST") or {}
    approval = {"verb": verb.value, "by": by, "header_sha256": sender.header_sha256,
                "message_id_sha256": T.sha256_hex(str(getattr(mail, "message_id", "") or ""))}
    if verb is T.ApprovalVerb.DUYET:
        if st == "EXPIRED":
            return [_alert(product, "TEST_EXPIRED", f"DUYET {tid}: phiếu đã hết hạn xác nhận — gửi lại TEST.", mail=mail)]
        if st != "PLANNED":
            return [_alert(product, "TEST_STATE", f"DUYET {tid}: test đang ở trạng thái {st or 'không rõ'}, không xác "
                           "nhận được.", mail=mail)]
        if by != str(req.get("requester") or ""):
            return [_alert(product, "TEST_NOT_REQUESTER", f"DUYET {tid}: chỉ người yêu cầu test ({req.get('requester')}) "
                           "xác nhận được phiếu của mình.", mail=mail)]
        pd = _detail(ledger, tid, "TEST_PLAN") or {}
        plan = plan_of(ledger, tid)
        if plan is None:
            return [_alert(product, "TEST_PLAN_READ", f"DUYET {tid}: không đọc được phiếu trên sổ — không mở test.",
                           mail=mail)]
        if plan.needs_tier:
            return [_alert(product, "TEST_SHARE_OVER", f"DUYET {tid}: phiếu xin vượt trần 20% ngân sách tháng ô — máy "
                           f"không mở; cần bậc {plan.needs_tier} chọn phương án (gửi lại TEST ≤ 20%).", mail=mail)]
        sc = scope_for("DUYET", ledger, tid, product)
        res = _check_token(cmd, sc, keys, ledger, now)
        if res:
            return [_alert(product, res[0], res[1], mail=mail)]
        approval["token_sha256"] = T.sha256_hex(str(cmd.token or "").upper())
        ch = "manual_email" if req.get("source") == "manual" else "email"
        return [_tline(T.LedgerEvent.TEST_CONFIRM, product,
                       {"test_id": tid, "plan_sha256": pd.get("plan_sha256"), "by": by, "channel": ch,
                        "product": product}, actor=f"human:{by}", approval=approval,
                       note=f"Xác nhận phiếu test {tid} qua email bởi {by}")]
    if verb is T.ApprovalVerb.TUCHOI:
        if st not in PRE_OPEN:
            return [_alert(product, "TEST_STATE", f"TUCHOI {tid}: test đã mở thực thể ({st}) — muốn dừng dùng HOAN "
                           f"{tid} <mã>.", mail=mail)]
        if by != str(req.get("requester") or "") and not T.tier_at_least(_sender_tier(sender, control) or "T1", "T2"):
            return [_alert(product, "TEST_NOT_REQUESTER", f"TUCHOI {tid}: chỉ người yêu cầu hoặc bậc T2+ bỏ được phiếu.",
                           mail=mail)]
        return [_tline(T.LedgerEvent.TEST_ABORT, product, {"test_id": tid, "reason": cmd.reason or "người từ chối phiếu",
                                                           "by": by, "product": product},
                       actor=f"human:{by}", approval=approval, note=f"TUCHOI {tid} qua email bởi {by}")]
    if verb is T.ApprovalVerb.HOAN:
        if st not in OPEN_STATES:
            return [_alert(product, "TEST_STATE", f"HOAN {tid}: test không còn mở ({st}).", mail=mail)]
        sc = scope_for("HOAN", ledger, tid, product)
        res = _check_token(cmd, sc, keys, ledger, now)
        if res:
            return [_alert(product, res[0], res[1], mail=mail)]
        approval["token_sha256"] = T.sha256_hex(str(cmd.token or "").upper())
        out = [_tline(T.LedgerEvent.TEST_ABORT, product, {"test_id": tid, "reason": "HOAN qua email", "by": by,
                                                          "product": product},
                      actor=f"human:{by}", approval=approval, note=f"HOAN {tid}: dừng test, tạm dừng mọi thực thể test")]
        for p in pause_proposals(ledger, tid, now=now, currency=getattr(control, "currency", "") or "",
                                 why="HOAN qua email", source="email"):
            out.append(_line(T.LedgerEvent.PROPOSED, product, action_id=None, parent_id=None,
                             customer_id=p.customer_id, campaign_id=p.campaign_id, app_id=p.app_id, cell=p.cell,
                             rule_id=p.rule_id.value, field=p.field.value, before=p.before, after=p.after,
                             step_pct=None, currency=p.currency, state=T.ActionState.PROPOSED.value,
                             actor=f"human:{by}", approval={k: v for k, v in approval.items() if k != "token_sha256"},
                             note=f"Tạm dừng thực thể test {tid} theo lệnh HOAN qua email",
                             detail={"proposal": T.to_jsonable(p), "test_id": tid, "pre_approved_by": by,
                                     "pre_approved_verb": "HOAN"}))
        return out
    return [_alert(product, "TEST_VERB", f"Lệnh {verb.value} không dùng cho mã test {tid}.", mail=mail)]


def _check_token(cmd: T.ApprovalCommand, scope: Optional[Mapping[str, Any]], keys: Optional[Mapping[str, bytes]],
                 ledger: T.LedgerState, now: datetime) -> Optional[tuple[str, str]]:
    from uac_autopilot import approvals as AP
    if scope is None:
        return "TEST_PLAN_READ", f"Lệnh {cmd.verb.value} {cmd.target}: không đọc được phiếu test trên sổ để kiểm mã."
    return AP._check_token(cmd, scope, keys or {}, ledger, now)


def _on_test(cmd: T.ApprovalCommand, sender: T.SenderCheck, *, product: str, ledger: T.LedgerState, now: datetime,
             control: Optional[T.ControlFile], policy: Optional[T.PolicyBundle], mail: Any,
             design: Optional[Callable[[TS.TestRequest], Any]], source: Optional[str]) -> T.ApplyResult:
    by = sender.handle or ""
    params = dict(cmd.params or {})
    net = str(params.get("network") or cmd.network or "")
    if net and net != NETWORK:
        return []                                         # yêu cầu test của network khác — engine ASA xử lý
    if params.get("errors"):
        return [_alert(product, "TEST_INCOMPLETE", "Yêu cầu test còn thiếu: " + "; ".join(params["errors"])
                       + ". Gửi lại: TEST <MÃ> GG <THỊ_TRƯỜNG> <chủ đề> [x%] [n ngày] [ADGROUP|CAMP] [chỉ search] "
                       "[chữ: \"…\"] [media: …]", mail=mail)]
    if control is None:
        return [_alert(product, "TEST_NO_CONTROL", "Không đọc được control của sản phẩm — máy không lập phiếu test "
                       "(đọc lỗi = từ chối).", mail=mail)]
    c = cfg_of(policy)
    if c.get("enabled") is not True:
        return [_alert(product, "TEST_DISABLED", "Thử nghiệm nội dung đang tắt trong policy (testing.enabled).",
                       mail=mail)]
    market = str(params.get("market") or "").upper()
    cell, why = _parent_cell(control, market)
    if cell is None:
        return [_alert(product, "TEST_MARKET", f"Yêu cầu test: {why}.", mail=mail)]
    if getattr(control, "copy_policy", None) is None:
        # structure R4: test UAC luôn ghi chữ (ad group / camp mới kèm App ad) — thiếu copy_policy thì cổng chữ từ chối
        # mọi dòng (GATE_SETUP) và lệnh mở rơi về việc tay; báo NGAY lúc yêu cầu thay vì lập phiếu không bao giờ mở được
        return [_alert(product, "TEST_SETUP", f"Ô {cell.cell} bật allow_test nhưng control chưa khai `copy_policy` — máy "
                       "không viết được chữ quảng cáo cho thực thể test, chưa lập phiếu. Khai `copy_policy` trong "
                       "control (đổi mã băm → SHADOW, KICHHOAT lại) rồi gửi lại yêu cầu.", mail=mail)]
    tier = _sender_tier(sender, control)        # bậc HIỆU LỰC (min danh bạ, control) — không chỉ bậc danh bạ runner
    if not T.tier_at_least(tier or T.ActionClass.AUTO, T.ActionClass.T2) and str(cell.owner_handle or "") != by:
        return [_alert(product, "TEST_NOT_OWNER", f"{by} (bậc T1) chỉ yêu cầu test ở ô mình phụ trách; ô {cell.cell} do "
                       f"{cell.owner_handle or 'người khác'} phụ trách.", mail=mail)]
    opn = [r for r in records(ledger, now) if r["state"] in OPEN_STATES or r["state"] in ("REQUESTED", "PLANNED")]
    per_cell = [r for r in opn if r["cell"] == cell.cell]
    if len(per_cell) >= int(c["max_open_per_cell"]):
        return [_alert(product, "TEST_OPEN_CAP", f"Ô {cell.cell} đã có {len(per_cell)} test đang mở / chờ "
                       f"({', '.join(r['test_id'] for r in per_cell)}) — tối đa {c['max_open_per_cell']}.", mail=mail)]
    if len(opn) >= int(c["max_open_per_product"]):
        return [_alert(product, "TEST_OPEN_CAP", f"Sản phẩm đã có {len(opn)} test đang mở / chờ — tối đa "
                       f"{c['max_open_per_product']}.", mail=mail)]
    # testing F7: chủ đề trong ngoặc kép trùng tên / nhãn content theme đã khai → là chủ đề đã khai (như câu tự nhiên)
    params = TS.resolve_quoted_theme(params, _declared_themes(control))
    theme = params.get("theme")
    terms, why = _theme_terms(control, theme, params.get("terms") or {})
    if terms is None:
        return [_alert(product, "TEST_THEME", f"Yêu cầu test: {why}.", mail=mail)]
    day = ST._day(now) or now.date()
    try:
        seq = TS.next_test_seq(test_ids(ledger), day, product, ACTION_PREFIX)
        tid = TS.make_test_id(ACTION_PREFIX, product, day, seq)
    except ValueError as e:
        return [_alert(product, "TEST_ID", f"Không cấp được mã test: {e}.", mail=mail)]
    src = source or ("nl" if str(cmd.line or "").startswith("[câu tự nhiên]") else "email")
    p2 = {k: v for k, v in params.items() if k not in ("errors", "negated")}
    p2["terms"] = terms
    try:
        req = TS.request_from_params({**p2, "errors": []}, product=product, requester=by, source=src,
                                     raw_quote=str(cmd.line or "")[:300], test_id=tid, cell=cell.cell)
    except ValueError as e:
        return [_alert(product, "TEST_INCOMPLETE", f"Yêu cầu test: {e}.", mail=mail)]
    approval = {"verb": "TEST", "by": by, "header_sha256": sender.header_sha256,
                "message_id_sha256": T.sha256_hex(str(getattr(mail, "message_id", "") or ""))}
    out = [_tline(T.LedgerEvent.TEST_REQUEST, product,
                  {"test_id": tid, "product": product, "network": NETWORK, "market": market, "requester": by,
                   "source": src, "request": T.to_jsonable(p2), "cell": cell.cell},
                  actor=f"human:{by}", approval=approval, note=f"Yêu cầu test {tid} ({theme or terms}) ở {market}")]
    if design is not None:
        out += design_lines(req, design(req), policy=policy, product=product, now=now, currency=control.currency)
    return out


# ============================================================================ phiếu
def parent_campaign(ctx: Any, cell_id: str) -> Optional[T.ManagedCampaign]:
    """Camp cha của test trong ô: camp khai tay (không phải máy đăng ký) ENABLED theo cây, có đòn nhân bản hoặc tạo ad
    group; nhiều camp → chi 28 ngày lớn nhất (tất định, hoà → id nhỏ)."""
    tr = ST.tree(ctx)
    cands = []
    for mc in ctx.control.campaigns.values():
        if mc.cell != cell_id or mc.registered:
            continue
        levers = [F(x) for x in mc.allowed_levers or []]
        if F.CAMPAIGN_CLONE not in levers and F.AD_GROUP_CREATE not in levers:
            continue
        if tr is not None and (mc.campaign_id not in tr.campaigns or tr.campaigns[mc.campaign_id].status != "ENABLED"):
            continue
        cands.append(mc)
    if not cands:
        return None
    return sorted(cands, key=lambda m: (-ST.spend_window(ctx, m.campaign_id, 28), m.campaign_id))[0]


def _langs(mc: T.ManagedCampaign) -> list[str]:
    out = [d.language for d in mc.ad_groups if d.language and not d.mixed]
    out += [str(x).lower() for x in mc.text_languages or []]
    return [x for x in dict.fromkeys(out) if x and x != "*"]


def _asset_rn(customer_id: str, x: str) -> str:
    s = str(x or "").strip()
    return f"customers/{customer_id}/assets/{s}" if s.isdigit() else s


def design_context(ctx: Any, req: TS.TestRequest) -> "TS.DesignContext | str":
    """DesignContext từ control + dữ kiện của lượt (số do Python tính); lý do (chuỗi) khi thiếu số — đọc lỗi = từ chối."""
    control = ctx.control
    cell = control.cells.get(str(req.cell or ""))
    if cell is None:
        return "ô cha của test không còn trong control"
    month = ST._month(ctx.as_of)
    pm = cell.month_plan(month)
    if pm is None:
        return f"ô {cell.cell} chưa có kế hoạch tháng {month} (KPI + ngân sách)"
    mc = parent_campaign(ctx, cell.cell)
    if mc is None:
        return f"ô {cell.cell} không có camp đang chạy bật đòn nhân bản / tạo ad group"
    cm = (ctx.cells or {}).get(cell.cell)
    if cm is None:
        return f"thiếu số tháng tới nay của ô {cell.cell}"
    dim = ST._dim(ctx.as_of)
    monthly = float(pm.monthly_budget)
    others = 0.0
    for t in records(ctx.ledger, ctx.now):
        if t["cell"] == cell.cell and t["test_id"] != req.test_id and t["state"] in OPEN_STATES:
            others += float(t.get("test_budget_total") or 0.0)
    # money F1: phong bì còn lại theo phanh LTV/CAC (kế hoạch × min(1, k)) — trần 20% vẫn tính trên kế hoạch gốc (writer)
    eff = getattr(cm, "monthly_budget_eff", None)
    env_base = min(monthly, float(eff)) if eff is not None and float(eff) > 0 else monthly
    env = max(0.0, env_base - float(cm.spend_mtd or 0.0) - others)
    days = ST.camp_days(ctx, mc.campaign_id)
    last = max((d.date for d in days), default=None)
    conv28 = sum(float(d.installs or 0.0) for d in days if last and (last - d.date).days < 28)
    shares = []
    for rec in ST.struct_records(ctx.ledger):
        if str(rec.get("campaign_id")) != mc.campaign_id or rec.get("kind") != "ad_group_create":
            continue
        t0 = _day(rec.get("_ts"))
        for ag in rec.get("ad_group_ids") or []:
            ad = ST.ag_days(ctx, str(ag))
            a = sum(v["cost"] for d, v in ad.items() if t0 and d < t0 + timedelta(days=28))
            p = sum(float(x.cost or 0.0) for x in days if t0 and t0 <= x.date < t0 + timedelta(days=28))
            if p > 0 and ad:
                shares.append(a / p)
    m = (ctx.metrics or {}).get(mc.campaign_id)
    pfl = ctx.policy.get("metrics.phi_floor") if ctx.policy is not None else None
    tr = ST.tree(ctx)
    pmedia = {"images": set(), "videos": set()}
    if tr is not None:
        from uac_autopilot import facts as FX
        pmedia = FX.product_media(tr)
    kinds: dict[str, Optional[str]] = {}
    for x in req.media or []:
        rn = _asset_rn(mc.customer_id, x)
        kinds[str(x)] = "image" if rn in pmedia["images"] else "video" if rn in pmedia["videos"] else None
    avail = {"images": [], "videos": []}
    if req.theme:
        avail = ST.media_for(ctx, ks=(req.theme,), market=cell.market, platform=cell.platform,
                             source="reuse_same_key_content_same_market")
    langs = _langs(mc)
    if not langs:
        return f"camp cha {mc.campaign_id} chưa khai ngôn ngữ chữ (text_languages / ad_groups[].language)"
    return TS.DesignContext(
        kpi=float(pm.kpi_cpi), tcpa=ST.camp_tcpa(ctx, mc.campaign_id), monthly_budget=monthly, days_in_month=dim,
        envelope_remaining=env, parent_conv_per_day=conv28 / 28.0,
        adgroup_share_hist=statistics.median(shares) if shares else None,
        phi_cell=float(getattr(m, "phi", 0.0) or 0.0), phi_floor=float(pfl or 1.0), network=NETWORK,
        today=ctx.as_of, parent_camp_daily_budget=ST.camp_budget(ctx, mc.campaign_id), languages=langs,
        req_media_kinds=kinds, available_media=avail)


def design_lines(req: TS.TestRequest, dctx: Any, *, policy: Any, product: str, now: datetime,
                 currency: str = "") -> list[dict[str, Any]]:
    """TEST_PLAN (phiếu + plan_sha256 + hạn xác nhận + chữ phiếu) hoặc TEST_ABORT (máy không lập được phiếu / từ chối)."""
    c = cfg_of(policy)
    if isinstance(dctx, str) or dctx is None:
        why = str(dctx or "không dựng được ngữ cảnh thiết kế")
        return [_tline(T.LedgerEvent.TEST_ABORT, product, {"test_id": req.test_id, "reason": f"không lập phiếu: {why}",
                                                           "by": "system", "product": product},
                       note=f"Test {req.test_id}: {why}")]
    res = TS.design(req, dctx, c)
    if isinstance(res, TS.Refusal):
        opts = "; ".join(res.options)
        return [_tline(T.LedgerEvent.TEST_ABORT, product,
                       {"test_id": req.test_id, "reason": f"{res.code}: {res.reason_vi}", "by": "system",
                        "product": product, "refusal": T.to_jsonable(dataclasses.asdict(res))},
                       note=f"Test {req.test_id} không mở: {res.reason_vi}" + (f" Phương án: {opts}" if opts else ""))]
    pd = TS.plan_to_dict(res)
    exp = now + timedelta(hours=int(c["confirm_ttl_hours"]))
    ticket = TS.ticket_vi(res, currency=currency)
    if res.needs_tier:
        ticket.append(f"Phương án (cần bậc {res.needs_tier} chọn): (1) giảm còn {_pct(c['max_share_month'])} và chấp "
                      f"nhận chênh ±{_pct(res.mde_at_end)}; (2) kéo sang tháng sau; (3) người có thẩm quyền duyệt vượt — "
                      "trần 20% của writer vẫn chặn, nên phương án này là việc tay trên giao diện.")
    return [_tline(T.LedgerEvent.TEST_PLAN, product,
                   {"test_id": req.test_id, "plan": pd, "plan_sha256": TS.plan_sha256(pd),
                    "confirm_expires_at": _iso(exp), "product": product, "ticket": ticket},
                   note=f"Phiếu test {req.test_id}: {res.split}, {_num(res.budget_total)} {currency} trong "
                        f"{res.days_planned} ngày")]


def design_pending(ctx: Any) -> list[dict[str, Any]]:
    """Lập phiếu cho mọi TEST_REQUEST chưa có phiếu (khi lượt đọc thư chạy trước phân tích)."""
    out = []
    for tid in test_ids(ctx.ledger):
        if state_of(ctx.ledger, tid, ctx.now) != "REQUESTED":
            continue
        d = _detail(ctx.ledger, tid, "TEST_REQUEST") or {}
        try:
            req = TS.request_from_params({**dict(d.get("request") or {}), "errors": []}, product=ctx.code,
                                         requester=str(d.get("requester") or ""),
                                         source=str(d.get("source") or "email"), test_id=tid, cell=d.get("cell"))
        except ValueError as e:
            out.append(_tline(T.LedgerEvent.TEST_ABORT, ctx.code, {"test_id": tid, "reason": f"yêu cầu hỏng: {e}",
                                                                   "by": "system", "product": ctx.code}))
            continue
        out += design_lines(req, design_context(ctx, req), policy=ctx.policy, product=ctx.code, now=ctx.now,
                            currency=ctx.control.currency)
    return out


def ticket_text(state: T.LedgerState, tid: str, *, product: str, token: Optional[str]) -> str:
    """Chữ thư phiếu: các dòng phiếu + hướng dẫn xác nhận (mã do người gọi phát bằng issue_token)."""
    d = _detail(state, tid, "TEST_PLAN") or {}
    lines = [str(x) for x in d.get("ticket") or []]
    exp = str(d.get("confirm_expires_at") or "")[:16].replace("T", " ")
    if token:
        lines += ["", f"Xác nhận mở test: trả lời DUYET {tid} {token} (hạn {exp} UTC). Bỏ phiếu: TUCHOI {tid}."]
    return "\n".join(lines)


# ============================================================================ mở thực thể (T_OPEN)
def _k_of(plan: TS.TestPlan) -> tuple[tuple[str, ...], list[str]]:
    """(K cho copy_gate, key_content ghi vào spec). Chủ đề đã khai → (theme,); chuỗi nguyên văn → K nội bộ `_test`
    (thuật ngữ lấy từ phiếu — writer đọc TEST_PLAN, W27). Writer đòi key_content không rỗng; ad group mang K `_test` mà
    ở lại sau test thì thay chữ tự từ chối (K chưa khai) tới khi người khai content theme (§D.7)."""
    if plan.theme:
        return (str(plan.theme),), [str(plan.theme)]
    return (K_QUOTED,), [K_QUOTED]


def _theme_slug(plan: TS.TestPlan) -> str:
    if plan.theme:
        return ST.slug(plan.theme)
    first = next((x for v in (plan.terms or {}).values() for x in v), "test")
    return ST.slug(first)


def _live(ctx: Any, tid: str, rules: Iterable[T.RuleId]) -> list[T.Action]:
    rs = set(rules)
    return ST._live_actions(ctx.ledger, lambda a: a.proposal.rule_id in rs
                            and str((a.proposal.evidence or {}).get("test_id") or "").upper() == tid)


def _any_action(ctx: Any, tid: str, rules: Iterable[T.RuleId]) -> list[T.Action]:
    rs = set(rules)
    return [a for a in ctx.ledger.actions.values() if a.proposal.rule_id in rs
            and str((a.proposal.evidence or {}).get("test_id") or "").upper() == tid
            and (a.state not in T.TERMINAL_STATES
                 or a.state in (T.ActionState.ROLLED_BACK, T.ActionState.REVERTED_BY_HUMAN))]


def _open_props(ctx: Any, tid: str, plan: TS.TestPlan, notes: list[str]) -> list[T.Proposal]:
    control = ctx.control
    cell = control.cells.get(str(plan.cell or ""))
    if cell is None:
        notes.append(f"Test {tid}: ô cha {plan.cell} không còn trong control — không mở.")
        return []
    mc = parent_campaign(ctx, cell.cell)
    if mc is None:
        notes.append(f"Test {tid}: ô {cell.cell} không có camp cha đang chạy có đòn tạo — không mở.")
        return []
    k, kc = _k_of(plan)
    content = plan.content or {}
    langs = [x for x in content.get("languages") or [] if x and x != "*"]
    req_terms = content.get("required_terms") or {}
    media = content.get("media") or {}
    imgs = [_asset_rn(mc.customer_id, x) for x in media.get("images") or []]
    vids = [_asset_rn(mc.customer_id, x) for x in media.get("videos") or []]
    ag_cfg = (ST._create_cfg(ctx).get("ad_group") or {})
    target = dict(ag_cfg.get("text_target") or {"HEADLINE": 5, "DESCRIPTION": 5})
    tmin = dict(ag_cfg.get("text_min") or {"HEADLINE": 3, "DESCRIPTION": 2})
    if not langs:
        notes.append(f"Test {tid}: phiếu không có ngôn ngữ chữ — không mở.")
        return []
    end = ctx.as_of + timedelta(days=int(plan.days_planned))
    ev_base = {"test_id": tid, "split": plan.split, "theme": plan.theme, "plan_sha256": TS.plan_sha256(plan),
               "opt_in": True, "purpose": "test"}
    out: list[T.Proposal] = []
    texts: list[tuple[str, dict]] = []
    for lg in langs:
        terms = req_terms.get(lg) or req_terms.get("*")
        pairs = ST.kc_ad_groups(ctx, ST.market_camps(control, cell.market, cell.platform), k, lg) if plan.theme else []
        name_probe = f"{_theme_slug(plan)}_{lg}"
        text, errs, meta = ST.compose_text(ctx, k=k, lang=lg, reuse=ST.reuse_text(ctx, pairs), target=target,
                                           text_min=tmin, ad_group_name=name_probe, terms=terms,
                                           generator=ST._g(ctx, "generator"))
        if text is None:
            out.append(ST.manual(ctx, rule=R.T_OPEN, mc=mc, campaign_id=mc.campaign_id, cell=cell.cell,
                                 evidence={**ev_base, "language": lg, "text_errors": errs[:5], **meta},
                                 text=f"Test {tid}: chữ cho ngôn ngữ {lg} không đạt sàn {tmin} sau bộ kiểm chữ — máy "
                                      "chưa mở test; việc tay: viết thêm dòng mang thuật ngữ test."))
            return out
        texts.append((lg, text))
    levers = [F(x) for x in mc.allowed_levers or []]
    if plan.split == "CAMP":
        if F.CAMPAIGN_CLONE not in levers:
            notes.append(f"Test {tid}: camp cha {mc.campaign_id} chưa bật `campaign_clone` — không mở camp test.")
            return []
        base = {"product": ctx.code, "network": NETWORK, "kind": "campaign_clone", "parent": mc.campaign_id,
                "purpose": "test", "key_content": kc, "language": None, "market": cell.market, "test_id": tid}
        gen, ok, why = ST._gen(ctx, base)
        if not ok:
            notes.append(f"Test {tid}: {why}.")
            return []
        ik = S.intent_key({**base, "generation": gen})
        i8 = ik[:8]
        name = S.machine_name([cell.market, ctx.code, ST._plat(cell), _theme_slug(plan)], i8, prefix="[TEST] ")
        ags = [{"name": S.machine_name([_theme_slug(plan), lg], i8, prefix=""), "key_content": list(kc),
                "language": lg, "ad": {**tx, "images": imgs[:5], "youtube_videos": vids[:5]}}
               for lg, tx in texts][:TS.MAX_AD_GROUPS_PER_CLONE]
        spec = {"kind": "campaign_clone", "product": ctx.code, "customer_id": mc.customer_id,
                "source_campaign_id": mc.campaign_id, "name": name, "cell": cell.cell, "purpose": "test",
                "test_id": tid, "intent_key": ik, "expect_source": ST.expect_source(ctx, mc),
                "daily_budget": round(float(plan.budget_daily or 0.0), 2), "criteria": "same_as_source",
                "planned_days": int(plan.days_planned), "end_date": end.isoformat(),
                "test_budget_total": round(float(plan.budget_total), 2), "ad_groups": ags}
        if content.get("target_cpa") is not None:
            spec["target_cpa"] = round(float(content["target_cpa"]), 2)
        before, after = T.struct_create_values(F.CAMPAIGN_CLONE, spec=spec, intent_key=ik,
                                               parent_campaign_id=mc.campaign_id)
        over_p, over_w, cw = ST.caps_check(ctx, campaigns=1, ad_groups=len(ags))
        if over_w:
            notes.append(f"Test {tid}: vượt trần writer ({'; '.join(cw)}) — chưa mở.")
            return []
        out.append(ST.proposal(ctx, mc=mc, campaign_id=mc.campaign_id, cell=cell.cell, rule=R.T_OPEN,
                               fld=F.CAMPAIGN_CLONE, before=before, after=after,
                               evidence={**ev_base, "intent_key": ik, "generation": gen, "name": name,
                                         "end_date": end.isoformat(), "daily_budget": spec["daily_budget"],
                                         "test_budget_total": spec["test_budget_total"], "over_policy_cap": over_p,
                                         "caps_why": cw, "name_exists": ST._name_taken(ctx, name)},
                               review_days=int(plan.days_planned)))
        # camp cha bị ngân sách giữ (D01) → cặp hạ ngân sách camp cha đúng bằng ngân sách ngày test (≤ 50% / bước)
        m = (ctx.metrics or {}).get(mc.campaign_id)
        if m is not None and getattr(m.budget_state, "value", m.budget_state) == T.BudgetState.LIMITED.value:
            bud = ST.camp_budget(ctx, mc.campaign_id)
            if not (bud and F.DAILY_BUDGET in levers):
                # testing F3 (vòng chốt): camp cha bị ngân sách giữ mà máy không dựng được lệnh hạ (thiếu đòn ngân sách
                # / không đọc được ngân sách live) → đánh dấu trên T_OPEN: _enable_test không bật camp test tới khi có
                # lệnh hạ đã áp (người hạ qua máy) — không cộng tiền test lên ô đang bị ngân sách giữ
                out[-1].evidence["parent_limited"] = True
                if bud:
                    notes.append(f"Test {tid}: camp cha bị ngân sách giữ mà chưa bật đòn `daily_budget` — camp test chỉ "
                                 "bật sau khi ngân sách camp cha được hạ.")
            if bud and F.DAILY_BUDGET in levers:
                new = max(bud - float(plan.budget_daily or 0.0), bud * 0.5)
                out.append(ST.proposal(ctx, mc=mc, campaign_id=mc.campaign_id, cell=cell.cell, rule=R.T_OPEN,
                                       fld=F.DAILY_BUDGET, before=bud, after=round(new, 2),
                                       evidence={**ev_base, "t_pair": ik, "cut_for_test": True,
                                                 "parent_cut_daily": round(bud - new, 2),
                                                 "why": "camp cha bị ngân sách giữ (D01) — nhường ngân sách ngày cho camp "
                                                        "test, không cộng thêm vào ô"}))
            elif not bud:
                notes.append(f"Test {tid}: camp cha bị ngân sách giữ nhưng không đọc được ngân sách live — camp test chỉ "
                             "bật sau khi người hạ ngân sách camp cha.")
        return out
    if F.AD_GROUP_CREATE not in levers:
        notes.append(f"Test {tid}: camp cha {mc.campaign_id} chưa bật `ad_group_create` — không mở ad group test.")
        return []
    share_total = round(float(plan.budget_total) / max(1, len(texts)), 2)
    for lg, tx in texts[:TS.MAX_LANG_ADGROUP]:
        base = {"product": ctx.code, "network": NETWORK, "kind": "ad_group_create", "parent": mc.campaign_id,
                "purpose": "test", "key_content": kc, "language": lg, "market": cell.market, "test_id": tid}
        gen, ok, why = ST._gen(ctx, base)
        if not ok:
            notes.append(f"Test {tid} ({lg}): {why}.")
            continue
        ik = S.intent_key({**base, "generation": gen})
        name = S.machine_name([_theme_slug(plan), lg], ik[:8], prefix="")
        spec = {"kind": "ad_group_create", "product": ctx.code, "customer_id": mc.customer_id,
                "campaign_id": mc.campaign_id, "cell": cell.cell, "purpose": "test", "test_id": tid, "intent_key": ik,
                "expect_source": {"app_id": str(mc.app_id)}, "planned_days": int(plan.days_planned),
                "test_budget_total": share_total,
                "ad_groups": [{"name": name, "key_content": list(kc), "language": lg,
                               "ad": {**tx, "images": imgs[:5], "youtube_videos": vids[:5]}}]}
        before, after = T.struct_create_values(F.AD_GROUP_CREATE, spec=spec, intent_key=ik,
                                               parent_campaign_id=mc.campaign_id)
        over_p, over_w, cw = ST.caps_check(ctx, ad_groups=1)
        if over_w:
            notes.append(f"Test {tid}: vượt trần writer ({'; '.join(cw)}) — chưa mở.")
            return []
        out.append(ST.proposal(ctx, mc=mc, campaign_id=mc.campaign_id, cell=cell.cell, rule=R.T_OPEN,
                               fld=F.AD_GROUP_CREATE, before=before, after=after,
                               evidence={**ev_base, "intent_key": ik, "generation": gen, "name": name, "language": lg,
                                         "test_budget_total": share_total, "end_date": end.isoformat(),
                                         "over_policy_cap": over_p, "caps_why": cw,
                                         "name_exists": ST._name_taken(ctx, name)},
                               review_days=int(plan.days_planned)))
    return out


def plan_result(ctx: Any) -> dict[str, Any]:
    """T_OPEN cho test đã XÁC NHẬN (phiếu còn khớp plan_sha256), chưa có thực thể / lệnh mở còn sống."""
    notes: list[str] = []
    out: list[T.Proposal] = []
    if cfg_of(ctx.policy).get("enabled") is not True:
        return {"proposals": [], "notes": ["Thử nghiệm nội dung đang tắt trong policy."]}
    if ST.tree(ctx) is None:
        return {"proposals": [], "notes": ["Thử nghiệm: không có cây live — chưa mở test nào lượt này."]}
    for tid in test_ids(ctx.ledger):
        if state_of(ctx.ledger, tid, ctx.now) != "CONFIRMED":
            continue
        if _any_action(ctx, tid, (R.T_OPEN,)) or _entities(ctx.ledger, tid):
            continue
        pd = _detail(ctx.ledger, tid, "TEST_PLAN") or {}
        cf = _detail(ctx.ledger, tid, "TEST_CONFIRM") or {}
        plan = plan_of(ctx.ledger, tid)
        if plan is None or str(cf.get("plan_sha256") or "") != str(pd.get("plan_sha256") or "") \
                or TS.plan_sha256(pd.get("plan") or {}) != str(pd.get("plan_sha256") or ""):
            notes.append(f"Test {tid}: phiếu đã xác nhận không khớp plan_sha256 trên sổ — không mở.")
            continue
        try:
            out += _open_props(ctx, tid, plan, notes)
        except Exception as e:  # noqa: BLE001 — một test lỗi không làm hỏng lượt (không mở test đó)
            notes.append(f"Test {tid}: lỗi khi dựng lệnh mở ({type(e).__name__}: {e}) — không mở.")
    return {"proposals": out, "notes": notes}


def plan(ctx: Any) -> list[T.Proposal]:
    """Đề xuất mở thực thể test đã xác nhận (T_OPEN, + cặp hạ ngân sách camp cha khi D01)."""
    return list(plan_result(ctx)["proposals"])


# ============================================================================ trong lúc chạy
def frozen_entities(state: T.LedgerState) -> set[str]:
    """id camp / ad group test còn mở — luật số (R3–R6, R8, thay chữ) không đụng (§D.5). Writer cũng khoá (I21).
    Giao diện cố định §H; lượt có mốc giờ riêng dùng `frozen_entities_at(state, now)`."""
    return frozen_entities_at(state, _now_utc())


def frozen_entities_at(state: T.LedgerState, now: datetime) -> set[str]:
    """Như frozen_entities, theo mốc `now` của lượt (tất định)."""
    out: set[str] = set()
    for t in records(state, now):
        if t["state"] in OPEN_STATES and t["closed_on"] is None:
            out.update(str(x) for x in t["campaign_ids"])
            out.update(str(x) for x in t["ad_group_ids"])
    return out


def open_test_cells(state: T.LedgerState, now: Optional[datetime] = None) -> set[str]:
    """Ô cha có test đang mở (kể cả đã xác nhận chưa mở) — R8 tắt trong các ô này (§C.4.1 mục 2, §D.5)."""
    now = now or _now_utc()
    return {str(t["cell"]) for t in records(state, now) if t["state"] in OPEN_STATES and t["cell"]
            and t["closed_on"] is None}


def reserved_daily(cell_id: str, state: T.LedgerState, as_of: date) -> float:
    """Phần phong bì NGÀY của ô cha giữ chỗ cho camp test (cách B) từ khi TEST_CONFIRM tới end_date / khi đóng (§D.4.1).
    Cách A (ad group) không giữ chỗ phong bì ngày — tiền nằm trong ngân sách camp cha, giữ chỗ ở cam kết test."""
    now = datetime.combine(as_of, time(12, 0), tzinfo=timezone.utc)
    tot = 0.0
    for t in records(state, now):
        if t["cell"] != cell_id or t["state"] not in OPEN_STATES or t["closed_on"] is not None:
            continue
        if t["split"] != "CAMP":
            continue
        end = _day(t.get("end_date"))
        if end is not None and end <= as_of:
            continue
        tot += float(t.get("daily_budget") or 0.0)
    return tot


def _currency_of(state: T.LedgerState, rec: Mapping[str, Any]) -> str:
    """Tiền tệ của đề xuất đã tạo thực thể (action_id trong STRUCT_CREATED) — không đoán."""
    a = (state.actions or {}).get(str(rec.get("action_id") or ""))
    return str(a.proposal.currency or "") if a is not None else ""


def pause_proposals(state: T.LedgerState, tid: str, *, now: datetime, currency: Optional[str] = "", why: str,
                    source: str = "watch", rule: T.RuleId = R.T_CLOSE) -> list[T.Proposal]:
    """Lệnh TẠM DỪNG mọi thực thể của test (camp test / ad group test) — không bao giờ xoá. `currency=None` → lấy
    từ đề xuất tạo thực thể trên sổ."""
    out = []
    for e in _entities(state, tid):
        rec = e["rec"]
        cur = currency if currency is not None else _currency_of(state, rec)
        ev = {"test_id": tid, "why": why, "entity": e["kind"], "intent_key": rec.get("intent_key"), "creator": "machine"}
        if e["kind"] == "campaign":
            fld, before, after = F.STATUS, "ENABLED", "PAUSED"
        else:
            fld = F.AD_GROUP_STATUS
            before = T.entity_status_value(fld, ad_group_id=e["id"], status="ENABLED")
            after = T.entity_status_value(fld, ad_group_id=e["id"], status="PAUSED")
            ev["ad_group_id"] = e["id"]
        out.append(T.Proposal(product=state.product, customer_id=str(rec.get("account") or ""),
                              campaign_id=e["campaign_id"], app_id=str(rec.get("app_id") or ""), cell=rec.get("cell"),
                              rule_id=rule, field=fld, before=before, after=after, step_pct=None,
                              direction=T.Direction.DOWN, currency=cur, evidence=ev, expectation=None,
                              rollback_condition=None, review_date=None, campaign_name=str(rec.get("name") or ""),
                              is_increase=False, source=source))
    return out


def stop_all(state: T.LedgerState, now: datetime) -> list[T.Proposal]:
    """DUNG HOAN: tạm dừng MỌI thực thể test đang mở, bất kể tuổi (I8). Lệnh tăng khác do approvals gom như cũ.
    Tiền tệ của lệnh dừng lấy từ đề xuất tạo thực thể trên sổ (T_OPEN) — không đọc control."""
    out: list[T.Proposal] = []
    for t in records(state, now):
        if t["state"] not in OPEN_STATES or t["closed_on"] is not None:
            continue
        out += pause_proposals(state, t["test_id"], now=now, currency=None, why="DUNG HOAN — dừng mọi test đang mở",
                               source="email")
    return out


def stop_all_lines(state: T.LedgerState, now: datetime, *, by: str) -> list[dict[str, Any]]:
    """Dòng TEST_ABORT cho mọi test còn mở / chờ khi DUNG HOAN."""
    out = []
    for t in records(state, now):
        if t["state"] in OPEN_STATES or t["state"] in ("REQUESTED", "PLANNED"):
            out.append(_tline(T.LedgerEvent.TEST_ABORT, state.product, {"test_id": t["test_id"],
                                                                        "reason": "DUNG HOAN", "by": by or "system",
                                                                        "product": state.product}))
    return out


# ---------------------------------------------------------------------------- số của test
def _extend_gap_days(ctx: Any, tid: str, rows: Mapping[date, Sequence[float]]) -> set[date]:
    """testing F6: ngày camp test đứng vì đã tới hạn cũ (before của T_EXTEND đã áp) cho tới ngày lệnh gia hạn áp, mà
    thực thể test không có chi — nền tảng không phục vụ những ngày đó."""
    out: set[date] = set()
    for a in ctx.ledger.actions.values():
        p = a.proposal
        if a.state not in T.APPLIED_STATES or p.rule_id is not R.T_EXTEND \
                or str((p.evidence or {}).get("test_id") or "").upper() != tid:
            continue
        old, ex = _day(p.before), _day(a.executed_at)
        if old is None or ex is None or ex < old:
            continue
        d = old
        while d <= ex:
            if float((rows.get(d) or (0.0, 0.0))[0] or 0.0) <= 0.0:
                out.add(d)
            d += timedelta(days=1)
    return out


def _budget_pause_day(ctx: Any, tid: str) -> Optional[date]:
    """testing F1: ngày lệnh T_BRAKE tạm dừng thực thể test vì chạm ngân sách test (interim PAUSE_BUDGET) đã áp —
    sớm nhất; chưa có → None."""
    best = None
    for a in ctx.ledger.actions.values():
        p = a.proposal
        ev = p.evidence or {}
        if a.state not in T.APPLIED_STATES or p.rule_id is not R.T_BRAKE \
                or str(ev.get("test_id") or "").upper() != tid or ev.get("interim") != "PAUSE_BUDGET":
            continue
        if ST._status_target(p)[2] != "PAUSED":
            continue
        d = _day(a.executed_at)
        if d and (best is None or d < best):
            best = d
    return best


def _start(ctx: Any, tid: str, ents: Sequence[Mapping[str, Any]]) -> Optional[date]:
    """Ngày test bắt đầu chạy: ngày lệnh bật thực thể test đã áp (STRUCT_ENABLE) — chưa bật → None."""
    ids = {(e["kind"], e["id"]) for e in ents}
    best = None
    for a in ctx.ledger.actions.values():
        if a.state not in T.APPLIED_STATES:
            continue
        kind, eid, st = ST._status_target(a.proposal)
        if (kind, eid) in ids and st == "ENABLED":
            d = _day(a.executed_at)
            if d and (best is None or d < best):
                best = d
    return best


def _rows(ctx: Any, e: Mapping[str, Any], start: date) -> list[tuple[date, float, float]]:
    if e["kind"] == "campaign":
        return [(d.date, float(d.cost or 0.0), float(d.installs or 0.0)) for d in ST.camp_days(ctx, e["id"])
                if d.date >= start]
    return [(d, v["cost"], v["conv"]) for d, v in sorted(ST.ag_days(ctx, e["id"]).items()) if d >= start]


def _cpi_window(ctx: Any, cids: Iterable[str], a: date, b: date) -> tuple[float, float]:
    cost = inst = 0.0
    for cid in cids:
        for d in ST.camp_days(ctx, cid):
            if a <= d.date <= b:
                cost += float(d.cost or 0.0)
                inst += float(d.installs or 0.0)
    return cost, inst


def _quality(ctx: Any, cid: str) -> str:
    q = (ST._g(ctx, "quality", {}) or {}).get(str(cid))
    st = str(getattr(getattr(q, "state", None), "value", getattr(q, "state", "")) or "").upper()
    return st if st in ("GREEN", "AMBER", "RED") else "MISSING"


def observe(ctx: Any, tid: str, plan: TS.TestPlan, ents: Sequence[Mapping[str, Any]], start: date
            ) -> tuple[TS.TestObs, dict[str, Any]]:
    """TestObs của test (§D.5–D.6) từ dữ kiện lượt: chi từ lúc bật (kể cả học), số chấm trên ngày SAU burn-in và
    đã chín (tới D-data_lag). Cách B thêm ăn chéo (install ô trước / sau, cộng trả phần cha bị cắt)."""
    cr = plan.criteria
    burn = int(cr.get("burn_in_days", 7))
    lag = int(cr.get("data_lag_days", 3))
    data_end = min(ctx.as_of - timedelta(days=lag), plan.end_date - timedelta(days=1))   # sau hạn: không còn ngày chạy
    rows: dict[date, list[float]] = {}
    for e in ents:
        for d, c, n in _rows(ctx, e, start):
            r = rows.setdefault(d, [0.0, 0.0])
            r[0] += c
            r[1] += n
    srt = sorted(rows.items())
    s0 = start + timedelta(days=burn)
    # testing F6 (vòng chốt): những ngày camp test KHÔNG chạy vì đã tới hạn cũ mà lệnh gia hạn (T_EXTEND) chưa áp → bỏ khỏi
    # ngày được chấm và mẫu số volume_ratio (không pha loãng thành LOSE_VOLUME giả)
    gap = _extend_gap_days(ctx, tid, rows)
    scored = [(d, c, n) for d, (c, n) in srt if s0 <= d <= data_end and d not in gap]
    spend = sum(c for _d, (c, _n) in srt)
    last3 = [c for _d, (c, _n) in srt[-3:]]
    days_scored = max(0, (data_end - s0).days + 1) if data_end >= s0 else 0
    days_scored = max(0, days_scored - sum(1 for d in gap if s0 <= d <= data_end))
    sp_sc = sum(c for _d, c, _n in scored)
    cv_sc = sum(n for _d, _c, n in scored)
    obs = TS.TestObs(days_run=(ctx.as_of - start).days, days_scored=days_scored,
                     matured_scored_days=len(scored), spend=spend,
                     spend_projected=spend + (statistics.mean(last3) * lag if last3 else 0.0),
                     conversions=cv_sc, cpi=(sp_sc / cv_sc) if cv_sc > 0 else None, spend_scored=sp_sc,
                     conversions_total=sum(n for _d, (_c, n) in srt))
    mc = parent_campaign(ctx, str(plan.cell or ""))
    pid = mc.campaign_id if mc is not None else None
    camp_ent = next((e for e in ents if e["kind"] == "campaign"), None)
    obs.quality = _quality(ctx, camp_ent["id"]) if camp_ent else "MISSING"
    if pid:
        pm = (ctx.metrics or {}).get(pid)
        obs.parent_cpi7 = pm.cpi7.value if pm is not None and pm.cpi7 is not None else None
        pc, pi = _cpi_window(ctx, [pid], start - timedelta(days=14), start - timedelta(days=1))
        obs.parent_cpi7_pre = obs.parent_cpi_pre = (pc / pi) if pi > 0 else None
        if scored:
            pc2, pi2 = _cpi_window(ctx, [pid], s0, data_end)
            obs.parent_cpi = (pc2 / pi2) if pi2 > 0 else None
            obs.parent_conversions = pi2
        if ctx.facts is not None:
            from uac_autopilot import facts as FX
            obs.parent_search_cpi = FX.network_cpi(ctx.facts, pid, start=start - timedelta(days=28),
                                                   end=start - timedelta(days=1)).get("cpi")
    cm = (ctx.cells or {}).get(str(plan.cell or ""))
    obs.cell_mode = str(getattr(getattr(cm, "regime", None), "value", getattr(cm, "regime", "")) or "") or None
    if plan.split == "CAMP" and camp_ent is not None:
        tm = (ctx.metrics or {}).get(camp_ent["id"])
        obs.budget_constrained = bool(tm is not None and getattr(tm.budget_state, "value", tm.budget_state)
                                      == T.BudgetState.LIMITED.value)
        if plan.budget_daily and days_scored > 0:
            obs.volume_ratio = sp_sc / (float(plan.budget_daily) * days_scored)
        cell_ids = [cid for cid, m in ctx.control.campaigns.items() if m.cell == plan.cell]
        if days_scored > 0:
            n_win = days_scored
            post_c, post_i = _cpi_window(ctx, cell_ids, s0, data_end)
            pre_c, pre_i = _cpi_window(ctx, cell_ids, start - timedelta(days=n_win), start - timedelta(days=1))
            if pre_i > 0 or pre_c > 0:
                obs.cell_installs_pre, obs.cell_installs_post = pre_i, post_i
                obs.cell_spend_pre, obs.cell_spend_post = pre_c, post_c
        cut = [a for a in ST._applied(ctx.ledger, lambda a: a.proposal.rule_id is R.T_OPEN
                                      and a.proposal.field is F.DAILY_BUDGET
                                      and str((a.proposal.evidence or {}).get("test_id") or "").upper() == tid)]
        if cut:
            obs.parent_budget_cut_daily = sum(float(a.proposal.before or 0) - float(a.proposal.after or 0) for a in cut)
    else:
        if pid and scored:
            pc, _pi = _cpi_window(ctx, [pid], s0, data_end)
            obs.spend_share = (sp_sc / pc) if pc > 0 else None
            tr = ST.tree(ctx)
            n_en = len(tr.enabled_ad_groups(pid)) if tr is not None else 0
            obs.equal_share = (1.0 / n_en) if n_en > 0 else None
    t0 = datetime.combine(start, time(0, 0), tzinfo=timezone.utc)
    obs.human_edited = any(ST._human_touched(ctx.ledger, e["campaign_id"], t0) for e in ents
                           if e["kind"] == "campaign")
    nums = {"start": start.isoformat(), "spend": round(spend, 2), "conversions": cv_sc,
            "cpi": obs.cpi, "days_run": obs.days_run, "days_scored": days_scored}
    if obs.cpi and cv_sc > 0:
        lo, hi = TS.ci80(obs.cpi, max(float(plan.phi or 1.0), 1.0), cv_sc)
        nums.update(ci_lo=lo, ci_hi=hi)
    return obs, nums


def _close(ctx: Any, tid: str, why: str, rule: T.RuleId = R.T_CLOSE) -> list[T.Proposal]:
    """Tạm dừng thực thể test còn ENABLED (theo cây) chưa có lệnh dừng còn sống."""
    tr = ST.tree(ctx)
    out = []
    for p in pause_proposals(ctx.ledger, tid, now=ctx.now, currency=ctx.control.currency, why=why, rule=rule):
        kind, eid, _st = ST._status_target(p)
        c = tr.campaigns.get(p.campaign_id) if tr is not None else None
        live = (c.status if kind == "campaign" else (c.ad_groups.get(eid).status if c and c.ad_groups.get(eid) else "")) \
            if c is not None else ""
        if live != "ENABLED":
            continue
        if ST._live_actions(ctx.ledger, lambda a, k=(kind, eid): ST._status_target(a.proposal)[:2] == k):
            continue
        out.append(p)
    return out


def _extend_room(ctx: Any, tid: str, plan: TS.TestPlan, new_end: date, c: Mapping[str, Any]) -> tuple[bool, str]:
    """testing F6 — §D.7 "còn trần 20%": cam kết test của ô cha SAU khi gia hạn tới `new_end` (structops.test_commitment,
    cùng hàm G29 / writer) ≤ max_share_month × ngân sách tháng ô. Đọc lỗi → không gia hạn."""
    cell = ctx.control.cells.get(str(plan.cell or ""))
    pm = cell.month_plan(ST._month(ctx.as_of)) if cell is not None else None
    if pm is None or not pm.monthly_budget:
        return False, "ô cha chưa khai ngân sách tháng — không tính được trần cam kết"
    try:
        tests = [dict(x) for x in L.tests_for_commitment(ctx.ledger, now=ctx.now, cell=cell.cell)]
        for x in tests:
            if str(x.get("id")) == tid:
                x["end_date"] = new_end.isoformat()
        total = S.test_commitment(tests, now=ctx.now, spent={})
    except (ValueError, TypeError) as e:
        return False, f"không tính được cam kết test ({e})"
    cap = float(c["max_share_month"]) * float(pm.monthly_budget)
    if total > cap + 1e-6:
        return False, (f"cam kết test sau gia hạn {_num(total)} > {_pct(c['max_share_month'])} ngân sách tháng ô "
                       f"({_num(cap)})")
    return True, ""


def _extend(ctx: Any, tid: str, ent: Mapping[str, Any], end: date, days: int, why: str) -> Optional[T.Proposal]:
    """T_EXTEND: gia hạn camp test qua writer (`--end-date`, kiểm cam kết 20% + 42 ngày). Ad group không có hạn phía
    nền tảng → không có lệnh ghi (kéo dài ghi ở TEST_CHECK)."""
    if ent["kind"] != "campaign":
        return None
    if _live(ctx, tid, (R.T_EXTEND,)):
        return None
    rec = ent["rec"]
    mc = ctx.control.campaigns.get(ent["id"])
    new = max(end, ctx.as_of) + timedelta(days=days)     # camp đã tới hạn (chờ số chín để chấm) → tính từ hôm nay
    ev: dict[str, Any] = {"test_id": tid, "why": why, "extend_days": days,
                          "delta_spend_day": float(rec.get("daily_budget") or 0.0)}
    tm = (ctx.metrics or {}).get(ent["id"])
    if tm is not None:
        # money F3 (vòng chốt): chi kỳ vọng / ngày của chính camp test đã nằm trong dự phóng ô (tới hết tháng) — phép
        # phong bì (classify / G15 / executor qua T.extend_offset) không đếm hai lần; delta_spend_day giữ nguyên (I3)
        v = tm.expected_spend if getattr(tm, "expected_spend", None) is not None else tm.spend_avg7
        if v:
            ev["in_projection_daily"] = round(float(v), 2)
    return ST.proposal(ctx, mc=mc, campaign_id=ent["id"], customer_id=str(rec.get("account") or ""),
                       app_id=str(rec.get("app_id") or ""), cell=rec.get("cell"), rule=R.T_EXTEND, fld=F.END_DATE,
                       before=end.isoformat(), after=new.isoformat(), evidence=ev)


def _anchor_end(ctx: Any, tid: str, plan: TS.TestPlan, ents: Sequence[Mapping[str, Any]], start: date, end: date,
                c: Mapping[str, Any], notes: list[str]) -> list[T.Proposal]:
    """testing F5 (vòng chốt): hạn camp test chốt từ ngày LẬP T_OPEN, còn ngày bật thật trễ hơn (lượt sau, G19 hoãn qua
    cuối tuần…) → số ngày phục vụ < days_planned. Neo lại: MỘT lệnh T_EXTEND (`--end-date`, writer kiểm 42 ngày + trần
    20%) đưa hạn về ngày bật thật + days_planned. Không tính vào lần "kéo dài một lần" (không ghi TEST_CHECK EXTENDED).
    Không còn chỗ trần 20% / quá 42 ngày → ghi chú, không neo (đọc lỗi = từ chối)."""
    want = start + timedelta(days=int(plan.days_planned))
    if want <= end or end <= ctx.as_of:
        return []                                       # đủ ngày, hoặc camp đã tới hạn (gia hạn do lần chấm quyết)
    camp = next((e for e in ents if e["kind"] == "campaign"), None)
    if camp is None:
        return []
    done = [a for a in ctx.ledger.actions.values() if a.proposal.rule_id is R.T_EXTEND
            and str((a.proposal.evidence or {}).get("test_id") or "").upper() == tid
            and (a.proposal.evidence or {}).get("anchor")]
    if done:
        return []                                       # một lần neo; bị từ chối thì không đề xuất lại mỗi lượt
    if (want - start).days > TS.TEST_MAX_PLANNED_DAYS:
        want = start + timedelta(days=TS.TEST_MAX_PLANNED_DAYS)
    ok, why = _extend_room(ctx, tid, plan, want, c)
    if not ok:
        notes.append(f"Test {tid}: camp test bật trễ {(want - end).days} ngày so với phiếu nhưng không neo lại hạn — {why}.")
        return []
    p = _extend(ctx, tid, camp, end, (want - max(end, ctx.as_of)).days,
                f"neo hạn theo ngày bật thật {start:%d/%m} + {plan.days_planned} ngày (phiếu hứa {plan.days_planned} ngày "
                "phục vụ)")
    if p is None:
        return []
    p.evidence["anchor"] = True
    return [p]


def _merge_create(ctx: Any, tid: str, plan: TS.TestPlan) -> list[T.Proposal]:
    """WIN cách B: dựng sẵn ad group gộp (purpose merge, PAUSED trong camp cha) để T_MERGE bật khi tới lúc gộp."""
    mc = parent_campaign(ctx, str(plan.cell or ""))
    if mc is None or F.AD_GROUP_CREATE not in [F(x) for x in mc.allowed_levers or []]:
        return []
    if _any_action(ctx, tid, (R.T_MERGE,)):
        return []
    cell = ctx.control.cells[mc.cell]
    k, kc = _k_of(plan)
    out = []
    test_ents = _entities(ctx.ledger, tid)
    camp = next((e for e in test_ents if e["kind"] == "campaign"), None)
    tr = ST.tree(ctx)
    src_ags = list(tr.campaigns.get(camp["id"]).ad_groups.values()) if camp and tr and camp["id"] in tr.campaigns else []
    for lg in [x for x in (plan.content or {}).get("languages") or [] if x != "*"][:TS.MAX_LANG_ADGROUP]:
        base = {"product": ctx.code, "network": NETWORK, "kind": "ad_group_create", "parent": mc.campaign_id,
                "purpose": "merge", "key_content": kc, "language": lg, "market": cell.market, "test_id": tid}
        gen, ok, why = ST._gen(ctx, base)
        if not ok:
            continue
        ik = S.intent_key({**base, "generation": gen})
        name = S.machine_name([_theme_slug(plan), lg], ik[:8], prefix="")
        ads = [ad for g in src_ags for ad in g.ads if ad.status == "ENABLED" and ad.approval_status not in ST.DISAPPROVED]
        if not ads:
            continue
        ad = ads[0]
        spec = {"kind": "ad_group_create", "product": ctx.code, "customer_id": mc.customer_id,
                "campaign_id": mc.campaign_id, "cell": cell.cell, "purpose": "merge", "test_id": tid,
                "intent_key": ik, "expect_source": {"app_id": str(mc.app_id)},
                "ad_groups": [{"name": name, "key_content": list(kc), "language": lg,
                               "ad": {"headlines": list(ad.headlines), "descriptions": list(ad.descriptions),
                                      "images": list(ad.images)[:5], "youtube_videos": list(ad.videos)[:5]}}]}
        before, after = T.struct_create_values(F.AD_GROUP_CREATE, spec=spec, intent_key=ik,
                                               parent_campaign_id=mc.campaign_id)
        out.append(ST.proposal(ctx, mc=mc, campaign_id=mc.campaign_id, cell=cell.cell, rule=R.T_MERGE,
                               fld=F.AD_GROUP_CREATE, before=before, after=after,
                               evidence={"test_id": tid, "intent_key": ik, "purpose": "merge", "language": lg,
                                         "opt_in": True, "stage": "create"}))
    return out


def _merge_switch(ctx: Any, tid: str) -> list[T.Proposal]:
    """T_MERGE: bật ad group gộp + tạm dừng camp test trong CÙNG lượt (lệnh dừng ngay sau lệnh bật — không chạy song
    song)."""
    tr = ST.tree(ctx)
    out = []
    for rec in ST.struct_records(ctx.ledger):
        if rec.get("purpose") != "merge" or str(rec.get("test_id") or "").upper() != tid:
            continue
        mc = ctx.control.campaigns.get(str(rec.get("campaign_id")))
        c = tr.campaigns.get(str(rec.get("campaign_id"))) if tr is not None else None
        if mc is None or c is None:
            continue
        for ag in rec.get("ad_group_ids") or []:
            g = c.ad_groups.get(str(ag))
            if g is None or g.status != "PAUSED":
                continue
            if ST._live_actions(ctx.ledger, lambda a, x=str(ag): ST._status_target(a.proposal)[:2] == ("ad_group", x)):
                continue
            m = (ctx.metrics or {}).get(mc.campaign_id)
            ev: dict[str, Any] = {"test_id": tid, "stage": "switch", "entity": "ad_group", "ad_group_id": str(ag),
                                  "intent_key": rec.get("intent_key")}
            if c.budget is not None and m is not None and m.spend_avg7 is not None:
                ev["delta_spend_day"] = max(0.0, float(c.budget) - float(m.spend_avg7))
            out.append(ST.proposal(ctx, mc=mc, campaign_id=mc.campaign_id, cell=mc.cell, rule=R.T_MERGE,
                                   fld=F.AD_GROUP_STATUS,
                                   before=T.entity_status_value(F.AD_GROUP_STATUS, ad_group_id=str(ag), status="PAUSED"),
                                   after=T.entity_status_value(F.AD_GROUP_STATUS, ad_group_id=str(ag),
                                                               status="ENABLED"), evidence=ev))
    if out:
        out += _close(ctx, tid, "gộp xong — tạm dừng camp test ngay sau khi bật ad group gộp")
    return out


def _recut(ctx: Any, tid: str, last: T.Action, notes: list[str]) -> list[T.Proposal]:
    """Đề xuất LẠI lệnh hạ ngân sách camp cha của cặp T_OPEN khi lệnh trước không thành vì máy (guard chặn, hết hạn,
    writer từ chối, lỗi) — cùng mức nhường (parent_cut_daily), trên ngân sách live hiện tại. Người TỪ CHỐI / PHỦ QUYẾT
    / hoàn → không đề xuất lại (việc của người). Đọc lỗi → không gì cả."""
    if last.state in (T.ActionState.REJECTED, T.ActionState.VETOED, T.ActionState.ROLLED_BACK,
                      T.ActionState.REVERTED_BY_HUMAN):
        notes.append(f"Test {tid}: người đã từ chối / hoàn lệnh hạ camp cha — camp test giữ tạm dừng, cần người quyết.")
        return []
    p0 = last.proposal
    cid = str(p0.campaign_id)
    mc = ctx.control.campaigns.get(cid)
    bud = ST.camp_budget(ctx, cid)
    give = _num_or_none((p0.evidence or {}).get("parent_cut_daily"))
    if mc is None or not bud or give is None or give <= 0 \
            or F.DAILY_BUDGET not in [F(x) for x in mc.allowed_levers or []]:
        notes.append(f"Test {tid}: không dựng lại được lệnh hạ camp cha {cid} (thiếu ngân sách live / đòn) — camp test "
                     "giữ tạm dừng.")
        return []
    new = max(float(bud) - give, float(bud) * 0.5)
    ev = {k: v for k, v in (p0.evidence or {}).items()}
    ev.update(parent_cut_daily=round(float(bud) - new, 2), recut_of=last.action_id)
    return [ST.proposal(ctx, mc=mc, campaign_id=cid, cell=mc.cell, rule=R.T_OPEN, fld=F.DAILY_BUDGET,
                        before=float(bud), after=round(new, 2), evidence=ev)]


def _unopened_abort(ctx: Any, tid: str, plan: TS.TestPlan) -> str:
    """testing F3: lý do tự huỷ test CHƯA BẬT ("" = không): lệnh hạ camp cha cuối cùng bị người TỪ CHỐI / PHỦ QUYẾT /
    hoàn; hoặc đã tới hạn (end_date của TEST_OPEN / phiếu) mà thực thể test vẫn chưa bật."""
    cuts = sorted((a for a in ctx.ledger.actions.values() if a.proposal.rule_id is R.T_OPEN
                   and a.proposal.field is F.DAILY_BUDGET
                   and str((a.proposal.evidence or {}).get("test_id") or "").upper() == tid),
                  key=lambda a: (str(a.created_at or ""), a.action_id))
    if cuts and cuts[-1].state in (T.ActionState.REJECTED, T.ActionState.VETOED, T.ActionState.ROLLED_BACK,
                                   T.ActionState.REVERTED_BY_HUMAN):
        return f"người đã từ chối / hoàn lệnh hạ ngân sách camp cha {cuts[-1].action_id} ({cuts[-1].state.value})"
    op = _detail(ctx.ledger, tid, "TEST_OPEN") or {}
    end = _day(op.get("end_date")) or plan.end_date
    if end is not None and end <= ctx.as_of:
        return f"tới hạn {end:%d/%m/%Y} mà thực thể test chưa được bật"
    return ""


def _num_or_none(x: Any) -> Optional[float]:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if v == v else None


def _enable_test(ctx: Any, tid: str, ents: Sequence[Mapping[str, Any]], notes: list[str]) -> list[T.Proposal]:
    """STRUCT_ENABLE cho thực thể test vừa tạo (PAUSED). Cách B có cặp hạ camp cha → chỉ bật khi lệnh hạ đã áp và
    đọc lại khớp."""
    tr = ST.tree(ctx)
    # testing F3: xét MỌI lệnh hạ camp cha của test (cả trạng thái kết thúc) — lệnh hạ bị chặn / hết hạn / writer từ
    # chối / bị hoàn mà vẫn bật camp test = tiền test CỘNG THÊM vào ô (trái §D.4.1 "hạ không khớp thì không bật")
    applied = (T.ActionState.EXECUTED, T.ActionState.VERIFIED, T.ActionState.ALREADY_APPLIED)
    cuts = sorted((a for a in ctx.ledger.actions.values() if a.proposal.rule_id is R.T_OPEN
                   and a.proposal.field is F.DAILY_BUDGET
                   and str((a.proposal.evidence or {}).get("test_id") or "").upper() == tid),
                  key=lambda a: (str(a.created_at or ""), a.action_id))
    if cuts and cuts[-1].state not in applied:
        last = cuts[-1]
        if last.state not in T.TERMINAL_STATES:
            notes.append(f"Test {tid}: chờ lệnh hạ ngân sách camp cha áp + đọc lại khớp rồi mới bật camp test.")
            return []
        notes.append(f"Test {tid}: lệnh hạ ngân sách camp cha {last.action_id} kết thúc ở {last.state.value} — không bật "
                     "camp test (hạ không khớp thì không bật, §D.4.1).")
        return _recut(ctx, tid, last, notes)
    if not cuts and any(e["kind"] == "campaign" for e in ents):
        # testing F3 (vòng chốt): không có lệnh hạ camp cha đã áp mà camp cha đang bị ngân sách giữ (chỉ số lượt này),
        # hoặc T_OPEN đã ghi "cha bị giữ, không dựng được lệnh hạ" mà nay không đọc được chỉ số camp cha → không bật
        opens = [a for a in ctx.ledger.actions.values() if a.proposal.rule_id is R.T_OPEN
                 and a.proposal.field is F.CAMPAIGN_CLONE
                 and str((a.proposal.evidence or {}).get("test_id") or "").upper() == tid]
        marked = any((a.proposal.evidence or {}).get("parent_limited") for a in opens)
        for pid in sorted({str(a.proposal.campaign_id) for a in opens}):
            pm = (ctx.metrics or {}).get(pid)
            bst = getattr(pm.budget_state, "value", pm.budget_state) if pm is not None else None
            if bst == T.BudgetState.LIMITED.value or (marked and pm is None):
                notes.append(f"Test {tid}: camp cha {pid} " + ("đang bị ngân sách giữ" if pm is not None else
                                                                "không đọc được chỉ số (lúc mở đang bị ngân sách giữ)")
                             + " mà chưa có lệnh hạ ngân sách camp cha đã áp — không bật camp test (không cộng tiền test "
                               "lên ô, §D.4.1).")
                return []
    out = []
    for e in ents:
        rec = e["rec"]
        st, act = ST.last_status(ctx.ledger, e["kind"], e["id"], "PAUSED")
        if act is not None:
            continue                                     # đã từng bật / máy đã dừng → không bật lại (I21)
        c = tr.campaigns.get(e["campaign_id"]) if tr is not None else None
        if c is None:
            continue
        mc = ctx.control.campaigns.get(e["campaign_id"])
        if mc is None:
            notes.append(f"Test {tid}: camp {e['campaign_id']} chưa được nhận vào control hiệu lực — chưa bật.")
            continue
        t0 = ST._ts(rec.get("_ts"))
        if ST._human_touched(ctx.ledger, e["campaign_id"], t0) and e["kind"] == "campaign":
            continue
        if ST._live_actions(ctx.ledger, lambda a, k=(e["kind"], e["id"]): ST._status_target(a.proposal)[:2] == k):
            continue
        ev: dict[str, Any] = {"test_id": tid, "entity": e["kind"], "struct_action_id": rec.get("action_id"),
                              "intent_key": rec.get("intent_key"), "purpose": "test"}
        if e["kind"] == "campaign":
            if c.status != "PAUSED":
                continue
            if c.budget is not None:
                # I3 / §D.4.1: Δ chi/ngày = ngân sách ngày LIVE của camp test (không bao giờ coi là 0). money F3: dự
                # phóng tháng của ô đã cộng phần GIỮ CHỖ của chính test này (stats.apply_test_reserve, camp test chưa
                # chi) → ghi phần đó vào `reserved_daily_counted`; phép PHONG BÌ (classify / G15 / executor qua
                # T.test_reserve_offset) chỉ cộng phần vượt — không đếm hai lần
                cm = (ctx.cells or {}).get(mc.cell)
                counted = 0.0
                left = getattr(cm, "test_reserve_unspent_daily", None) if cm is not None else None
                if left is None and cm is not None:
                    left = getattr(cm, "test_reserved_daily", None)
                if left:
                    t_rec = next((t for t in records(ctx.ledger, ctx.now) if t["test_id"] == tid), None)
                    if t_rec is not None and t_rec["split"] == "CAMP" and t_rec["state"] in OPEN_STATES \
                            and t_rec["closed_on"] is None:
                        counted = min(float(t_rec.get("daily_budget") or 0.0), float(left), float(c.budget))
                ev["delta_spend_day"] = float(c.budget)
                if counted > 0:
                    ev["reserved_daily_counted"] = counted
            else:
                ev["delta_missing"] = "không đọc được ngân sách ngày live của camp test"
            out.append(ST.proposal(ctx, mc=mc, campaign_id=e["id"], cell=mc.cell, rule=R.STRUCT_ENABLE, fld=F.STATUS,
                                   before="PAUSED", after="ENABLED", evidence=ev))
        else:
            g = c.ad_groups.get(e["id"])
            if g is None or g.status != "PAUSED":
                continue
            m = (ctx.metrics or {}).get(e["campaign_id"])
            if c.status != "ENABLED":
                ev["delta_spend_day"] = 0.0
            elif c.budget is not None and m is not None and m.spend_avg7 is not None:
                ev["delta_spend_day"] = max(0.0, float(c.budget) - float(m.spend_avg7))
            else:
                ev["delta_missing"] = "thiếu ngân sách camp cha hoặc chi TB 7 ngày"
            out.append(ST.proposal(ctx, mc=mc, campaign_id=e["campaign_id"], cell=mc.cell, rule=R.STRUCT_ENABLE,
                                   fld=F.AD_GROUP_STATUS,
                                   before=T.entity_status_value(F.AD_GROUP_STATUS, ad_group_id=e["id"], status="PAUSED"),
                                   after=T.entity_status_value(F.AD_GROUP_STATUS, ad_group_id=e["id"],
                                                               status="ENABLED"), evidence=ev))
    return out


def _human_paused(ctx: Any, ents: Sequence[Mapping[str, Any]]) -> Optional[str]:
    """Thực thể test PAUSED trên nền tảng mà máy không dừng (máy đặt ENABLED lần cuối) → người dừng (G12)."""
    tr = ST.tree(ctx)
    if tr is None:
        return None
    for e in ents:
        st, act = ST.last_status(ctx.ledger, e["kind"], e["id"], "PAUSED")
        if act is None or st != "ENABLED":
            continue
        c = tr.campaigns.get(e["campaign_id"])
        live = c.status if c and e["kind"] == "campaign" else (c.ad_groups[e["id"]].status
                                                               if c and e["id"] in c.ad_groups else "")
        if live == "PAUSED" and not ST._live_actions(
                ctx.ledger, lambda a, k=(e["kind"], e["id"]): ST._status_target(a.proposal)[:2] == k):
            return f"{e['kind']} {e['id']}"
    return None


def review(ctx: Any) -> dict[str, Any]:
    """Một lượt theo dõi mọi test: {"proposals": [...], "lines": [dòng sổ TEST_*], "rows": [hàng báo cáo],
    "notes": [...]}. Phanh giữa kỳ chỉ dừng / tuyên thua; THẮNG chỉ ở lần chấm cuối (§D.5)."""
    props: list[T.Proposal] = []
    lines: list[dict[str, Any]] = []
    rows: list[dict[str, Any]] = []
    notes: list[str] = []
    c = cfg_of(ctx.policy)
    code = ctx.code
    for t in records(ctx.ledger, ctx.now):
        tid, st = t["test_id"], t["state"]
        plan = plan_of(ctx.ledger, tid)
        row = {"test_id": tid, "state": st, "cell": t["cell"], "market": t["market"], "split": t["split"],
               "theme": (plan.theme if plan else None) or (", ".join(x for v in (plan.terms or {}).values() for x in v)
                                                            if plan else ""),
               "budget_total": plan.budget_total if plan else None, "days_planned": plan.days_planned if plan else None,
               "kpi": (plan.criteria or {}).get("kpi") if plan else None, "end_date": t["end_date"]}
        rows.append(row)
        if plan is None or st not in OPEN_STATES:
            continue
        ents = _entities(ctx.ledger, tid)
        # TEST_OPEN: lệnh mở đã có mã trên sổ mà chưa có dòng TEST_OPEN
        if st == "CONFIRMED":
            opens = _any_action(ctx, tid, (R.T_OPEN,))
            if opens and not _detail(ctx.ledger, tid, "TEST_OPEN"):
                end = next((str((a.proposal.evidence or {}).get("end_date")) for a in opens
                            if (a.proposal.evidence or {}).get("end_date")), plan.end_date.isoformat())
                lines.append(_tline(T.LedgerEvent.TEST_OPEN, code, {"test_id": tid, "split": plan.split,
                                                                    "action_ids": sorted(a.action_id for a in opens),
                                                                    "end_date": end, "product": code}))
            if not ents:
                continue
            # testing F5: thực thể đã tạo (STRUCT_CREATED) → bật NGAY trong lượt ghi TEST_OPEN, không đợi thêm một lượt
            # (end_date chốt từ ngày mở; mỗi lượt trễ là một ngày phục vụ / ngày chấm bị mất)
        if not ents:
            continue
        who = _human_paused(ctx, ents)
        if who:
            lines.append(_tline(T.LedgerEvent.TEST_ABORT, code, {"test_id": tid, "reason": f"người dừng {who}",
                                                                 "by": "human", "product": code}))
            notes.append(f"Test {tid}: người đã tạm dừng {who} — máy không bật lại, test ABORTED.")
            row["state"] = "ABORTED"
            continue
        start = _start(ctx, tid, ents)
        if start is None:
            ab = _unopened_abort(ctx, tid, plan)
            if ab:
                # testing F3 (vòng chốt): người từ chối / hoàn lệnh hạ camp cha, hoặc tới hạn mà thực thể test chưa bật →
                # tự huỷ test (nhả suất ô, R8, bỏ đóng băng); thực thể test vẫn tạm dừng, không xoá
                lines.append(_tline(T.LedgerEvent.TEST_ABORT, code, {"test_id": tid, "reason": ab, "by": "system",
                                                                     "product": code}))
                notes.append(f"Test {tid}: {ab} — test ABORTED (thực thể test giữ tạm dừng).")
                row["state"] = "ABORTED"
                props += _close(ctx, tid, ab)
                continue
            props += _enable_test(ctx, tid, ents, notes)
            continue
        end, days_eff = _effective_end(ctx.ledger, tid, plan)
        if plan.split == "CAMP" and st in ("OPENING", "RUNNING"):
            props += _anchor_end(ctx, tid, plan, ents, start, end, c, notes)
        bpause = _budget_pause_day(ctx, tid) if plan.split == "ADGROUP" else None
        if bpause is not None and bpause + timedelta(days=1) < end:
            # testing F1 (vòng chốt): ad group test đã tạm dừng vì chạm ngân sách test → cửa sổ chấm (data_end, tỉ trọng
            # chi, số camp cha) dừng ở ngày tạm dừng; chấm ngay khi số chín (ngày dừng + data_lag_days), không đợi hạn
            # kế hoạch — không đếm những ngày ad group không chạy, nhả suất ô sớm
            end = max(start + timedelta(days=1), bpause + timedelta(days=1))
            days_eff = max(1, (end - start).days)
        plan_eff = dataclasses.replace(plan, days_planned=days_eff, end_date=end)
        obs, nums = observe(ctx, tid, plan_eff, ents, start)
        row.update(nums, spend_share=obs.spend_share, quality=obs.quality, end_date=end.isoformat(),
                   judge_date=(end + timedelta(days=int(plan.criteria.get("data_lag_days", 3)))).isoformat())
        if st == "CLOSING":
            if t["closed_on"] is not None or (plan.split == "CAMP" and end <= ctx.as_of):
                lines.append(_tline(T.LedgerEvent.TEST_CLOSE, code, {"test_id": tid, "reason": "thực thể test đã dừng",
                                                                     "product": code}))
            else:
                props += _close(ctx, tid, "đóng test")
            continue
        if st == "JUDGED":
            props += _judged_followup(ctx, tid, plan, ents, start, end, c, notes, lines)
            continue
        if st == "EXTENDED" and plan.split == "CAMP":
            # testing F6: hạn mới chỉ tính khi T_EXTEND đã áp; còn chờ → chưa chấm lại; guard / writer từ chối → camp đã
            # dừng ở hạn cũ → đóng CHƯA KẾT LUẬN (không chấm thêm những ngày camp không chạy)
            exts = sorted((a for a in ctx.ledger.actions.values() if a.proposal.rule_id is R.T_EXTEND
                           and str((a.proposal.evidence or {}).get("test_id") or "").upper() == tid),
                          key=lambda a: (str(a.created_at or ""), a.action_id))
            if exts and exts[-1].state not in T.APPLIED_STATES:
                if exts[-1].state not in T.TERMINAL_STATES:
                    notes.append(f"Test {tid}: chờ lệnh gia hạn {exts[-1].action_id} áp rồi mới chấm lại.")
                    continue
                why = f"gia hạn {exts[-1].action_id} không được áp ({exts[-1].state.value}) — camp dừng ở hạn cũ"
                lines.append(_tline(T.LedgerEvent.TEST_RESULT, code, {"test_id": tid, "verdict": "INCONCLUSIVE",
                                                                      "flags": {"extend_refused": True},
                                                                      "numbers": {**T.to_jsonable(nums), "why": why},
                                                                      "reasons": [why], "product": code}))
                lines.append(_tline(T.LedgerEvent.TEST_CLOSE, code, {"test_id": tid, "reason": why, "closing": True,
                                                                     "product": code}))
                props += _close(ctx, tid, why)
                continue
        verdict = TS.interim(obs, plan_eff, c)
        check = {"test_id": tid, "day": obs.days_run, "interim": verdict, "numbers": T.to_jsonable(nums),
                 "state": st if st in ("RUNNING", "EXTENDED") else "RUNNING", "product": code}
        lines.append(_tline(T.LedgerEvent.TEST_CHECK, code, check))
        row["interim"] = verdict
        if verdict in ("PAUSE_ZERO", "PAUSE_EARLY_LOSE", "PAUSE_RED", "PAUSE_BUDGET"):
            why = {"PAUSE_ZERO": "0 chuyển đổi với chi ≥ 10 × tCPA", "PAUSE_EARLY_LOSE": "thua sớm (cận dưới CI80 "
                   "> 1,5 × KPI)", "PAUSE_RED": "chất lượng ĐỎ", "PAUSE_BUDGET": "chi dự phóng chạm ngân sách test"}[verdict]
            brakes = _close(ctx, tid, why, rule=R.T_BRAKE)
            for b in brakes:
                b.evidence["interim"] = verdict          # testing F1: nhận ra lần tạm dừng vì chạm ngân sách test
            props += brakes
            if verdict != "PAUSE_BUDGET":
                v = TS.judge(obs, plan_eff, c)
                lines.append(_tline(T.LedgerEvent.TEST_RESULT, code, {"test_id": tid, "verdict": "LOSE",
                                                                      "flags": v.flags, "numbers": {**nums, "why": why},
                                                                      "product": code}))
                lines.append(_tline(T.LedgerEvent.TEST_CLOSE, code, {"test_id": tid, "reason": why, "closing": True,
                                                                     "product": code}))
            continue
        due = int(obs.days_run or 0) >= int(plan_eff.days_planned) + int(plan.criteria.get("data_lag_days", 3))
        if verdict == "CUT_HALF_CORE":
            # bảo vệ lõi (§D.5): giảm ngân sách test 50% MỘT lần (AUTO, chiều giảm) + báo P2; tới hạn vẫn chấm
            camp = next((e for e in ents if e["kind"] == "campaign"), None)
            done = [a for a in _any_action(ctx, tid, (R.T_BRAKE,)) if a.proposal.field is F.DAILY_BUDGET]
            if camp is not None and not done:
                bud = ST.camp_budget(ctx, camp["id"])
                mc = ctx.control.campaigns.get(camp["id"])
                if bud and mc is not None:
                    props.append(ST.proposal(ctx, mc=mc, campaign_id=camp["id"], cell=mc.cell, rule=R.T_BRAKE,
                                             fld=F.DAILY_BUDGET, before=bud, after=round(bud * 0.5, 2),
                                             evidence={"test_id": tid, "p": "P2", "why": "bảo vệ lõi: camp cha xấu đi "
                                                       "/ nghi hai camp ăn chéo nhau — giảm ngân sách test 50%"}))
                    notes.append(f"Test {tid}: nghi hai camp ăn chéo nhau / camp cha xấu đi — giảm ngân sách test 50%.")
            if not due:
                continue
        elif verdict != "JUDGE_NOW":
            continue
        v = TS.judge(obs, plan_eff, c)
        if bpause is not None:
            # testing F1: ngân sách test hết → không kéo dài (ad group đã dừng, không có thêm tiền); hết ngân sách ngay
            # trong giai đoạn học (0 ngày được chấm nhưng CÓ chuyển đổi) → chưa kết luận, không tuyên thua "0 chuyển đổi"
            v.flags["budget_paused"] = True
            if v.verdict == "LOSE" and float(obs.conversions or 0) <= 0 and float(obs.conversions_total or 0) > 0:
                v = dataclasses.replace(v, verdict="INCONCLUSIVE", reasons=[
                    "ngân sách test hết trước khi có ngày được chấm (giai đoạn học) — chưa kết luận"])
        row["verdict"] = v.verdict
        props += _on_verdict(ctx, tid, plan, plan_eff, ents, v, obs, c, end, notes, lines)
    return {"proposals": props, "lines": lines, "rows": rows, "notes": notes}


def _on_verdict(ctx: Any, tid: str, plan: TS.TestPlan, plan_eff: TS.TestPlan, ents: Sequence[Mapping[str, Any]],
                v: TS.Verdict, obs: TS.TestObs, c: Mapping[str, Any], end: date, notes: list[str],
                lines: list[dict[str, Any]]) -> list[T.Proposal]:
    """Kết luận tự động (§D.7)."""
    code = ctx.code
    out: list[T.Proposal] = []
    res = {"test_id": tid, "verdict": v.verdict, "flags": T.to_jsonable(v.flags), "numbers": T.to_jsonable(v.numbers),
           "reasons": list(v.reasons), "product": code}
    if v.verdict == "INCONCLUSIVE":
        extended = any(str((ln.get("detail") or {}).get("state") or "").upper() == "EXTENDED"
                       for ln in _lines_of(ctx.ledger, tid) if ln.get("event") == "TEST_CHECK")
        limited = bool(v.flags.get("budget_limited"))
        n_more = max(0.0, float(plan.n_target) - float(obs.conversions or 0.0))
        days = int(min(int(c["extend_max_days"]), max(int(c["extend_step_days"]),
                                                      math.ceil(n_more / max(obs.conversions / max(1, obs.days_scored),
                                                                             1e-9)) if obs.conversions else
                                                      int(c["extend_max_days"]))))
        new_end = (max(end, ctx.as_of) if plan.split == "CAMP" else end) + timedelta(days=days)
        room_ok, room_why = (_extend_room(ctx, tid, plan, new_end, c) if plan.split == "CAMP" else (True, ""))
        if v.flags.get("budget_paused"):
            limited = False                     # testing F1: ad group test đã tiêu hết ngân sách test — không kéo dài
        if limited and c.get("extend_once") and not extended and plan_eff.days_planned < int(c["max_days"]) \
                and not room_ok:
            notes.append(f"Test {tid}: không kéo dài — {room_why} (§D.7 'còn trần 20%').")
        if limited and c.get("extend_once") and not extended and plan_eff.days_planned < int(c["max_days"]) and room_ok:
            lines.append(_tline(T.LedgerEvent.TEST_CHECK, code, {"test_id": tid, "day": obs.days_run,
                                                                 "interim": "JUDGE_NOW", "state": "EXTENDED",
                                                                 "verdict": "INCONCLUSIVE",
                                                                 "end_date": new_end.isoformat(),
                                                                 "numbers": res["numbers"], "product": code}))
            camp = next((e for e in ents if e["kind"] == "campaign"), None)
            if camp is not None:
                p = _extend(ctx, tid, camp, end, days, "chưa kết luận vì thiếu mẫu do ngân sách giữ — kéo dài một lần")
                if p is not None:
                    out.append(p)
            return out
        n_more = max(0.0, float(plan.n_target) - float(obs.conversions or 0.0))
        notes.append(f"Test {tid} CHƯA KẾT LUẬN: cần thêm ≈ {_num(n_more)} chuyển đổi ≈ "
                     f"{_num(n_more * float(plan.criteria.get('kpi') or 0))} {ctx.control.currency}, hoặc chấp nhận chỉ "
                     f"phát hiện chênh ±{_pct(TS.mde_for_n(plan.phi, max(1.0, float(obs.conversions or 1))))}.")
        lines.append(_tline(T.LedgerEvent.TEST_RESULT, code, res))
        lines.append(_tline(T.LedgerEvent.TEST_CLOSE, code, {"test_id": tid, "reason": "chưa kết luận", "closing": True,
                                                             "product": code}))
        return out + _close(ctx, tid, "chưa kết luận — hết hạn / hết lần kéo dài")
    lines.append(_tline(T.LedgerEvent.TEST_RESULT, code, res))
    if v.verdict in ("LOSE", "LOSE_VOLUME"):
        lines.append(_tline(T.LedgerEvent.TEST_CLOSE, code, {"test_id": tid, "reason": v.verdict, "closing": True,
                                                             "product": code}))
        return out + _close(ctx, tid, "; ".join(v.reasons[:2]) or v.verdict)
    # WIN / WIN_UNMEASURED
    mc = parent_campaign(ctx, str(plan.cell or ""))
    if plan.split == "ADGROUP":
        lines.append(_tline(T.LedgerEvent.TEST_CLOSE, code, {"test_id": tid, "reason": f"{v.verdict} — ad group ở lại "
                                                             "làm ad group thường", "product": code}))
        if mc is not None:
            out.append(ST.manual(ctx, rule=R.T_CLOSE, mc=mc, campaign_id=mc.campaign_id, cell=mc.cell,
                                 evidence={"test_id": tid, "verdict": v.verdict},
                                 text=f"Test {tid} thắng ({v.verdict}): khai ad group test vào control "
                                      "(`ad_groups[].key_content`" + ("" if plan.theme else " + `content_themes`")
                                      + ") để thay chữ sau này giữ chủ đề."))
        return out
    cannibal = bool(v.flags.get("cannibal"))
    human = bool(v.flags.get("human_edited"))          # người sửa tay thực thể test → vẫn chấm, KHÔNG tự gộp (§D.5)
    hist = None
    tail = (" rồi đóng (nghi ăn chéo — không gộp)." if cannibal else
            " — người đã sửa tay camp test nên máy không tự gộp." if human else
            f"; hết {c['merge_fallback_after_days']} ngày chưa ai quyết thì máy gộp.")
    text = (f"Test {tid} thắng ({v.verdict}, CPI {_num(v.numbers.get('cpi'))} so với KPI "
            f"{_num(v.numbers.get('kpi'))}). Chọn (a) lập ô chuyên đề cho chủ đề (người khai control: KPI + ngân sách)"
            + ("" if cannibal else "; hoặc (b) gộp vào camp chính (dự báo tỉ trọng sau gộp = trung vị tỉ trọng ad group "
                                   "mới của camp cha" + (f" {_pct(hist)}" if hist else "") + ")")
            + f". Camp test chạy tiếp tới {end:%d/%m}" + tail)
    if mc is not None:
        out.append(ST.manual(ctx, rule=R.T_MERGE, mc=mc, campaign_id=mc.campaign_id, cell=mc.cell,
                             evidence={"test_id": tid, "verdict": v.verdict, "decision_tier": "T2",
                                       "cannibal": cannibal, "human_edited": human}, text=text))
    if not cannibal and c.get("win_keep_until_decision", True):
        # giữ camp test thắng chạy chờ quyết định T2: gia hạn qua writer (T_EXTEND ≤ 7 ngày / lần, trong 42 ngày + trần
        # 20%) + dựng sẵn ad group gộp PAUSED cho phương án lùi
        camp = next((e for e in ents if e["kind"] == "campaign"), None)
        start = _start(ctx, tid, ents)
        step = int(c["extend_step_days"])
        if camp is not None and start is not None and \
                (max(end, ctx.as_of) + timedelta(days=step) - start).days <= TS.TEST_MAX_PLANNED_DAYS:
            p = _extend(ctx, tid, camp, end, step, "giữ camp test thắng chạy chờ quyết định (T2)")
            if p is not None:
                out.append(p)
        if not human:
            out += _merge_create(ctx, tid, plan)
    return out


def _judged_followup(ctx: Any, tid: str, plan: TS.TestPlan, ents: Sequence[Mapping[str, Any]], start: date, end: date,
                     c: Mapping[str, Any], notes: list[str], lines: list[dict[str, Any]]) -> list[T.Proposal]:
    """Test đã chấm THẮNG (cách B): giữ camp test chạy bằng T_EXTEND 7 ngày / lần (trong 42 ngày + trần 20% writer);
    tới ngày `merge_fallback_after_days` chưa ai quyết → T_MERGE (trừ cờ cannibal → để camp tự dừng ở end_date)."""
    res = _detail(ctx.ledger, tid, "TEST_RESULT") or {}
    if res.get("verdict") not in ("WIN", "WIN_UNMEASURED") or plan.split != "CAMP":
        return _close(ctx, tid, f"đã kết luận {res.get('verdict')}")
    camp = next((e for e in ents if e["kind"] == "campaign"), None)
    if camp is None:
        return []
    cannibal = bool((res.get("flags") or {}).get("cannibal"))
    human = bool((res.get("flags") or {}).get("human_edited"))
    age = (ctx.as_of - start).days
    if cannibal:
        # WIN_UNMEASURED kèm cờ ăn chéo: không T_MERGE, không gia hạn — camp test chạy tới end_date rồi đóng (§D.7)
        if end <= ctx.as_of:
            lines.append(_tline(T.LedgerEvent.TEST_CLOSE, ctx.code, {"test_id": tid, "reason": "thắng nhưng nghi ăn chéo "
                                                                     "— đóng ở end_date", "product": ctx.code}))
        return []
    if human and age >= int(c["merge_fallback_after_days"]):
        # người đã sửa tay camp test: máy không tự gộp — để camp tự dừng ở end_date, chờ người quyết (§D.5)
        if end <= ctx.as_of:
            lines.append(_tline(T.LedgerEvent.TEST_CLOSE, ctx.code, {"test_id": tid, "reason": "thắng, người đã sửa tay "
                                                                     "— không tự gộp, đóng ở end_date",
                                                                     "product": ctx.code}))
        return []
    step = int(c["extend_step_days"])
    can_extend = (max(end, ctx.as_of) + timedelta(days=step) - start).days <= TS.TEST_MAX_PLANNED_DAYS
    refused = [a for a in ctx.ledger.actions.values() if a.proposal.rule_id is R.T_EXTEND
               and str((a.proposal.evidence or {}).get("test_id") or "").upper() == tid
               and not (a.proposal.evidence or {}).get("anchor")
               and a.state in (T.ActionState.REFUSED, T.ActionState.FAILED, T.ActionState.BLOCKED,
                               T.ActionState.FORBIDDEN)]
    fallback = age >= int(c["merge_fallback_after_days"]) or (end <= ctx.as_of and (not can_extend or refused))
    if fallback and human:
        return []                                         # người đã sửa tay: không tự gộp (§D.5)
    if fallback:
        # hết 42 ngày chưa ai quyết, hoặc writer không cho gia hạn nữa và camp đã tới hạn → gộp (phương án lùi)
        sw = _merge_switch(ctx, tid)
        if sw:
            lines.append(_tline(T.LedgerEvent.TEST_CLOSE, ctx.code, {"test_id": tid, "reason": "gộp (phương án lùi sau "
                                                                     f"{c['merge_fallback_after_days']} ngày / hết gia "
                                                                     "hạn)", "closing": True, "product": ctx.code}))
            return sw
        if not _any_action(ctx, tid, (R.T_MERGE,)):
            mk = _merge_create(ctx, tid, plan)
            creates = [a for a in ctx.ledger.actions.values() if a.proposal.rule_id is R.T_MERGE
                       and a.proposal.field is F.AD_GROUP_CREATE
                       and str((a.proposal.evidence or {}).get("test_id") or "").upper() == tid]
            if mk and not creates:
                return mk
            # testing F2 (vòng chốt): không gộp được — camp cha không có đòn tạo ad group / không có ad đang chạy để
            # dùng lại / ý định gộp hết lượt (mk rỗng), hoặc lệnh dựng ad group gộp đã kết thúc mà không áp → camp test
            # tới hạn thì ĐÓNG (nhả suất ô, R8) + việc tay, không kẹt JUDGED mãi
            why = ("lệnh dựng ad group gộp không được áp (" + ", ".join(sorted({a.state.value for a in creates}))
                   + ")" if creates else "camp cha không gộp được (thiếu đòn tạo ad group / ad đang chạy để dùng lại / "
                   "ý định gộp hết lượt)")
            if end > ctx.as_of:
                notes.append(f"Test {tid}: {why} — camp test chạy tới hạn {end:%d/%m} rồi đóng.")
                return []
            lines.append(_tline(T.LedgerEvent.TEST_CLOSE, ctx.code, {"test_id": tid, "reason": f"thắng, {why} — đóng",
                                                                     "closing": True, "product": ctx.code}))
            mc = parent_campaign(ctx, str(plan.cell or ""))
            out = _close(ctx, tid, f"thắng nhưng {why}")
            if mc is not None:
                out.append(ST.manual(ctx, rule=R.T_MERGE, mc=mc, campaign_id=mc.campaign_id, cell=mc.cell,
                                     evidence={"test_id": tid, "verdict": res.get("verdict"), "merge_failed": True},
                                     text=f"Test {tid} thắng nhưng máy không gộp được: {why}. Test đã đóng — người tự "
                                          "gộp vào camp chính hoặc lập ô chuyên đề."))
            return out
        return []
    if (end - ctx.as_of).days <= EXTEND_LEAD_DAYS and can_extend:
        p = _extend(ctx, tid, camp, end, step, "giữ camp test thắng chạy chờ quyết định (T2)")
        return [p] if p is not None else []
    return []


def watch(ctx: Any) -> list[T.Proposal]:
    """Phanh / chấm / gia hạn / gộp / đóng test đang chạy + bật thực thể test vừa tạo."""
    return list(review(ctx)["proposals"])


# ============================================================================ báo cáo / thư
def report_rows(state: T.LedgerState, now: datetime, *, review_rows: Optional[Sequence[Mapping[str, Any]]] = None
                ) -> list[dict[str, Any]]:
    """Mục "Thử nghiệm nội dung": mỗi test một hàng — chủ đề, ô, cách tách, ngày x / y, chi / trần, chuyển đổi, CPI
    [CI80] so với KPI, chất lượng, trạng thái, ngày chấm. Có `review_rows` (review(ctx)["rows"]) thì dùng số lượt này;
    không thì lấy số của TEST_CHECK cuối trên sổ."""
    by_id = {str(r.get("test_id")): dict(r) for r in review_rows or []}
    out = []
    for t in records(state, now):
        tid = t["test_id"]
        plan = plan_of(state, tid)
        row = by_id.get(tid) or {}
        last = {}
        for ln in _lines_of(state, tid):
            if ln.get("event") == "TEST_CHECK":
                last = (ln.get("detail") or {}).get("numbers") or {}
        res = _detail(state, tid, "TEST_RESULT") or {}
        raw = (_detail(state, tid, "TEST_PLAN") or {}).get("plan") or {}      # phiếu thô (khi không dựng lại được)
        raw = raw if isinstance(raw, Mapping) else {}
        nums = {**last, **{k: v for k, v in row.items() if v is not None}}
        terms = (plan.terms if plan else raw.get("terms")) or {}
        theme = (plan.theme if plan else raw.get("theme")) or ", ".join(
            str(x) for v in (terms.values() if isinstance(terms, Mapping) else []) for x in v or [])
        out.append({"test_id": tid, "state": row.get("state") or t["state"], "cell": t["cell"], "market": t["market"],
                    "split": t["split"] or (plan.split if plan else raw.get("split")), "theme": theme,
                    "days_run": nums.get("days_run"),
                    "days_planned": plan.days_planned if plan else raw.get("days_planned"),
                    "spend": nums.get("spend"),
                    "budget_total": plan.budget_total if plan else (t.get("test_budget_total") or
                                                                    raw.get("budget_total")),
                    "conversions": nums.get("conversions"), "cpi": nums.get("cpi"), "ci_lo": nums.get("ci_lo"),
                    "ci_hi": nums.get("ci_hi"),
                    "kpi": ((plan.criteria or {}) if plan else (raw.get("criteria") or {})).get("kpi"),
                    "quality": nums.get("quality") or "MISSING", "verdict": res.get("verdict") or row.get("verdict"),
                    "end_date": t["end_date"], "judge_date": nums.get("judge_date"),
                    "campaign_ids": t["campaign_ids"], "ad_group_ids": t["ad_group_ids"], "open": t["open"]})
    return out


def mail_lines(rows: Sequence[Mapping[str, Any]], *, currency: str = "",
               tokens: Optional[Mapping[str, str]] = None) -> list[str]:
    """Mục "Thử nghiệm nội dung" của thư ngày: mỗi test một dòng, kèm lệnh HOAN (mã do người gọi phát)."""
    out = []
    for r in rows:
        if r.get("state") not in OPEN_STATES and r.get("state") not in ("REQUESTED", "PLANNED"):
            continue
        tok = (tokens or {}).get(str(r.get("test_id")))
        q = {"GREEN": "XANH", "AMBER": "VÀNG", "RED": "ĐỎ"}.get(str(r.get("quality")), "chưa đo")
        ci = (f" [{_num(r.get('ci_lo'))}; {_num(r.get('ci_hi'))}]" if r.get("ci_lo") is not None else "")
        out.append(f"- {r.get('test_id')}: “{r.get('theme')}” · ô {r.get('cell')} · "
                   f"{'camp test' if r.get('split') == 'CAMP' else 'ad group'} · ngày {r.get('days_run') or 0}/"
                   f"{r.get('days_planned') or '?'} · chi {_num(r.get('spend') or 0)}/{_num(r.get('budget_total'))} "
                   f"{currency} · {_num(r.get('conversions') or 0)} chuyển đổi · CPI {_num(r.get('cpi'))}{ci} so với KPI "
                   f"{_num(r.get('kpi'))} · chất lượng {q} · {r.get('state')} · chấm {r.get('judge_date') or '—'}"
                   + (f" · dừng test: HOAN {r.get('test_id')} {tok}" if tok else ""))
    return out


__all__ = ["SKELETON", "plan", "plan_result", "watch", "review", "handle_command", "frozen_entities", "open_test_cells",
           "reserved_daily", "stop_all", "stop_all_lines", "pause_proposals", "design_context", "design_lines",
           "design_pending", "issue_token", "test_scope", "scope_for", "expiry", "nl_test_ctx", "report_rows",
           "mail_lines", "ticket_text", "observe", "parent_campaign", "plan_of", "state_of", "records"]
