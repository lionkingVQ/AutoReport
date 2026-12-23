"""executor — trình tự GHI của ASA Autopilot (chỉ qua scripts/asa_update.py). Hợp đồng: model.py.

Mỗi lệnh: kill check → INTENT (WAL, sổ chuỗi băm) → GET live → guards pha EXECUTE → writer (giấy phép HMAC)
→ sự kiện kết quả. UNKNOWN / READBACK_MISMATCH ⇒ KILL sản phẩm + bỏ mọi lệnh còn lại.
Nhóm nguyên tử: seq>0 chỉ chạy khi seq-1 EXECUTED/ALREADY_APPLIED; id mới của thực thể vừa TẠO thay vào chỗ
giữ chỗ (id rỗng / bắt đầu bằng "NEW") của các bước sau.
A6 tự kiểm writer: Mode LIVE mà sổ chưa có SELFCHECK ok cho mã băm engine hiện tại → chạy trước MỘT lệnh DOWN SET
có |bước| nhỏ nhất; đọc lại khớp ⇒ SELFCHECK ok; lệch ⇒ SELFCHECK fail + KILL. Chưa có selfcheck ⇒ hoãn lệnh UP.
Thao tác ghi CHƯA chứng minh trên profile (client.unproven, vd mọi lệnh ghi v1): lệnh UP còn đòi SELFCHECK ok của
ĐÚNG thao tác đó (op_key) — tự kiểm bằng lệnh DOWN cùng thao tác, không có thì hoãn; writer cũng đòi allow_unproven.
Máy KHÔNG giữ khoá (ASA, MÃ) (D3, 14/11/2026 — thay "không phải runner") hoặc Mode ≠ LIVE ⇒ không ghi gì
(SHADOW_ONLY) — trừ ctx.fake_client (client giả, sổ vào ledger_dir được truyền, thường là thư mục tạm). Writer
(asa_update.write) còn tự kiểm khoá lần nữa trước MỌI lệnh ghi thật (NOT_CLAIM_HOLDER)."""
from __future__ import annotations

import sys
import time
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot.model import (  # noqa: E402
    Action, ActionClass, ActionState, Direction, EntityKind, EntityRef, ExecResult, Field, LedgerEvent, Mode,
    Op, Phase, WriteRequest, WriteStatus,
)

OK_STATES = frozenset({ActionState.EXECUTED, ActionState.ALREADY_APPLIED})
KILL_STATES = frozenset({ActionState.UNKNOWN, ActionState.READBACK_MISMATCH})
_WRITE_TO_STATE = {
    WriteStatus.APPLIED: ActionState.EXECUTED,
    WriteStatus.ALREADY_APPLIED: ActionState.ALREADY_APPLIED,
    WriteStatus.REFUSED: ActionState.REFUSED,
    WriteStatus.FAILED: ActionState.FAILED,
    WriteStatus.UNKNOWN: ActionState.UNKNOWN,
    WriteStatus.READBACK_MISMATCH: ActionState.READBACK_MISMATCH,
}


# ----------------------------------------------------------------------------------------------- phụ thuộc (import trễ)
def _ledger():
    from asa_autopilot.core import ledger
    return ledger


def _kill():
    from asa_autopilot.core import kill
    return kill


def _guards():
    """Selftest được thay hàm này để tiêm guard giả."""
    from asa_autopilot import guards
    return guards


def _writer():
    import asa_update
    return asa_update


def _paths():
    from asa_autopilot import paths
    return paths


# ----------------------------------------------------------------------------------------------- chọn + sắp lệnh
def _runnable(a: Action) -> bool:
    if a.cls == ActionClass.FORBIDDEN:
        return False
    if a.state == ActionState.APPROVED:
        return True
    return a.cls == ActionClass.AUTO and a.state in (ActionState.PROPOSED, ActionState.APPROVED)


def _ordered(actions: list[Action]) -> list[Action]:
    """Giữ thứ tự đầu vào; mỗi nhóm nguyên tử gom về vị trí phần tử đầu tiên, sắp theo group_seq."""
    out: list[Action] = []
    seen: set[str] = set()
    for a in actions:
        if not a.group_id:
            out.append(a)
            continue
        if a.group_id in seen:
            continue
        seen.add(a.group_id)
        out.extend(sorted([x for x in actions if x.group_id == a.group_id], key=lambda x: x.group_seq))
    return out


def _abs_step(a: Action) -> float:
    if a.step_pct is not None:
        try:
            return abs(float(a.step_pct))
        except (TypeError, ValueError):
            pass
    try:
        return abs(float(a.after) / float(a.before) - 1.0)
    except (TypeError, ValueError, ZeroDivisionError):
        return float("inf")


def _selfcheck_candidates(actions: list[Action]) -> list[Action]:
    c = [a for a in actions if a.direction == Direction.DOWN and a.op == Op.SET and not (a.group_id and a.group_seq > 0)]
    return sorted(c, key=_abs_step)


def _selfcheck_ok(lines: list[dict], engine_hash: str, profile: Optional[str] = None,
                  op_key: Optional[str] = None) -> bool:
    """Đã tự kiểm writer cho (mã engine, profile API[, thao tác]) chưa. Đổi profile (vd v5 → v1 khi Apple tắt v5) =
    đường ghi khác ⇒ phải tự kiểm lại. Dòng cũ không ghi profile chỉ có giá trị cho profile v5 (đường duy nhất lúc
    đó). `op_key` (vd "SET campaign.daily_budget"): chỉ tính dòng tự kiểm ĐÚNG thao tác đó — dùng cho thao tác ghi
    chưa chứng minh trên profile (một thao tác khớp không chứng minh thao tác khác).
    Bàn giao máy (MAIL-ACTIVATION-4, 15/11/2026): sổ đã nhập (dòng IMPORT) → chỉ dòng SELFCHECK ghi TỪ lúc nhập sổ
    cuối trở đi mới tính. Dòng của máy cũ được chép nguyên (giữ `ts` gốc, đứng NGAY SAU dòng IMPORT trong chuỗi) nên
    phân biệt bằng thời điểm, không bằng vị trí: tự kiểm của máy cũ (chìa ghi / user API khác) không chứng minh đường
    ghi của máy này ⇒ lượt LIVE đầu trên máy mới tự kiểm bằng một lệnh giảm trước mọi lệnh tăng. Dòng thiếu thời điểm
    khi sổ có IMPORT → không tính (fail-closed)."""
    from autopilot_core import clock as _clock
    imp_at = None
    for rec in lines:
        if rec.get("event") == "IMPORT":
            t = _clock.parse_ts(rec.get("ts"))
            if t is not None and (imp_at is None or t > imp_at):
                imp_at = t
            elif t is None and imp_at is None:
                imp_at = datetime.max.replace(tzinfo=timezone.utc)     # IMPORT không đọc được giờ → không tin dòng nào
    ok = False
    for rec in lines:
        if rec.get("event") == LedgerEvent.SELFCHECK.value and rec.get("engine_hash") == engine_hash:
            if imp_at is not None:
                t = _clock.parse_ts(rec.get("ts"))
                if t is None or t < imp_at:
                    continue                   # tự kiểm của máy giữ khoá trước (nhập qua bàn giao)
            rp = rec.get("profile") or "v5"
            if profile is not None and rp != profile and profile != "fake":
                continue
            if op_key is not None and rec.get("op_key") != op_key:
                continue
            ok = bool(rec.get("ok"))           # dòng mới nhất cho (mã băm, profile[, thao tác]) này quyết định
    return ok


def _op_key(a: Action) -> str:
    return _writer()._op_key(a.entity.kind, a.field, a.op)


def _org_gate(client: Any) -> Optional[tuple[ActionState, str, str]]:
    """Chìa của client có THẤY org của sản phẩm không — kiểm MỘT lần trước vòng lệnh, TRƯỚC cả GET live (GET bằng chìa
    không thấy org ra 403/404 → ABORTED 'không đọc được live', không cảnh báo: mất phanh im lặng). None = thấy, hoặc
    client giả khai tường minh `is_fake = True` mà không có phép kiểm. Còn lại → (trạng thái, mã từ chối, chi tiết):
      • KeyOrgUnseen                                   → REFUSED KEY_ORG_UNSEEN
      • không mở được file chìa (OSError)               → REFUSED NO_CREDENTIALS
      • client không phải giả mà thiếu verify_org_access → REFUSED KEY_ORG_UNVERIFIED (không bao giờ coi là thấy)
      • Apple từ chối chắc chắn (4xx), phản hồi sai khuôn, lỗi khác → REFUSED KEY_ORG_UNVERIFIED
      • lỗi tạm (429, mất mạng, 5xx)                   → ABORTED (lượt này không ghi gì; lượt sau kiểm lại)
    Ba mã REFUSED nằm trong run.BRAKE_REFUSALS ⇒ lệnh phanh/giảm bị từ chối kiểu này bật cảnh báo khẩn MAT_PHANH."""
    verify = getattr(client, "verify_org_access", None)
    if not callable(verify):
        if getattr(client, "is_fake", False) is True:
            return None
        return (ActionState.REFUSED, "KEY_ORG_UNVERIFIED",
                f"client {type(client).__name__} không có phép kiểm chìa thấy org (verify_org_access) — không ghi khi "
                "chưa kiểm được")
    W = _writer()
    try:
        verify()
    except W.KeyOrgUnseen as exc:
        return (ActionState.REFUSED, "KEY_ORG_UNSEEN",
                f"chìa ghi không thấy org của sản phẩm: {exc.body} — cần chìa Read & Write cấp trong org này")
    except W.RateLimited as exc:
        return ActionState.ABORTED, "", f"không kiểm được chìa thấy org (lỗi tạm: {exc}) — lượt này không ghi"
    except W.TransportTimeout as exc:
        return ActionState.ABORTED, "", f"không kiểm được chìa thấy org (lỗi tạm: {exc}) — lượt này không ghi"
    except W.ApiError as exc:
        if exc.retryable:
            return ActionState.ABORTED, "", f"không kiểm được chìa thấy org (lỗi tạm: {exc}) — lượt này không ghi"
        return (ActionState.REFUSED, "KEY_ORG_UNVERIFIED",
                f"không xác nhận được chìa ghi thấy org: {str(exc)[:300]}")
    except OSError as exc:
        return ActionState.REFUSED, "NO_CREDENTIALS", f"không mở được file chìa ghi Apple Ads: {type(exc).__name__}"
    except Exception as exc:  # noqa: BLE001 — kiểm lỗi = coi như không thấy (fail-closed)
        return (ActionState.REFUSED, "KEY_ORG_UNVERIFIED",
                f"kiểm chìa thấy org lỗi: {type(exc).__name__}: {str(exc)[:300]}")
    return None


def _unproven(client: Any, a: Action) -> bool:
    """Thao tác ghi của lệnh này CHƯA chứng minh trên profile của client (vd mọi lệnh ghi v1). Lỗi = coi là chưa."""
    f = getattr(client, "unproven", None)
    if not callable(f):
        return False
    try:
        return bool(f(a.entity.kind, a.field, a.op))
    except Exception:  # noqa: BLE001 — fail-closed
        return True


# ----------------------------------------------------------------------------------------------- thay id giữ chỗ
# SPEC v3 I17: chỗ giữ chỗ theo NHÃN. Mỗi lệnh TẠO mang `placeholder` (vd "NEW:camp", "NEW:ag_exact"); lệnh con trỏ id
# bằng đúng nhãn đó trong EntityRef. `created[nhóm]` = {nhãn → id Apple trả về}. Nhóm có nhãn ⇒ chỉ thay theo nhãn
# (nhãn chưa có id → không chạy lệnh con: chặn ghép sai id khi nhóm có 2 ad group). Nhóm KHÔNG có nhãn nào (lệnh cũ
# trước v3) ⇒ cách cũ: một id mỗi loại thực thể (khoá "#<KIND>").
def _placeholder(v: Optional[str]) -> bool:
    return v is None or str(v).strip() == "" or str(v).upper().startswith("NEW")


def _kind_key(kind: EntityKind) -> str:
    return f"#{kind.value}"


def _own_slot(a: Action) -> Optional[str]:
    """Giá trị id ở ô của CHÍNH thực thể lệnh tạo (camp → campaign_id, ad group → adgroup_id, còn lại → keyword_id)."""
    e = a.entity
    if e.kind == EntityKind.CAMPAIGN:
        return e.campaign_id
    if e.kind == EntityKind.ADGROUP:
        return e.adgroup_id
    return e.keyword_id


def _label_of(a: Action) -> Optional[str]:
    """Nhãn giữ chỗ của lệnh TẠO: `placeholder`, hoặc giá trị chỗ giữ chỗ ở ô của chính nó (vd "new:<tên>" của lệnh cũ)."""
    if a.placeholder:
        return str(a.placeholder)
    own = _own_slot(a)
    if own and str(own).upper().startswith("NEW"):
        return str(own)
    return None


def _register(created: dict[str, str], a: Action, new_id: str) -> None:
    lab = _label_of(a)
    if lab:
        created[lab] = str(new_id)
    created[_kind_key(a.entity.kind)] = str(new_id)


def _substitute(a: Action, created: dict[str, str], labels: Optional[set] = None) -> Action:
    """Thay chỗ giữ chỗ của lệnh con bằng id thật. `labels`: nhãn của mọi lệnh tạo trong nhóm (rỗng = nhóm cũ, thay
    theo loại). Ô còn mang chỗ giữ chỗ sau khi thay → ValueError (không gửi lệnh với id giả / id của thực thể khác)."""
    if not created and not labels:
        return a
    e = a.entity
    vals = {"campaign_id": e.campaign_id, "adgroup_id": e.adgroup_id, "keyword_id": e.keyword_id}
    own_attr = {EntityKind.CAMPAIGN: "campaign_id", EntityKind.ADGROUP: "adgroup_id"}.get(e.kind, "keyword_id")
    if labels:
        for attr, v in vals.items():
            if a.op == Op.CREATE and attr == own_attr:
                continue                       # ô của chính thực thể sắp tạo — giữ nhãn (writer bỏ qua)
            if v is not None and str(v) in created:
                vals[attr] = created[str(v)]
            elif v is not None and str(v) in labels:
                raise ValueError(f"chỗ giữ chỗ '{v}' chưa có id (lệnh tạo nhãn đó chưa xong)")
        out = (vals["campaign_id"], vals["adgroup_id"], vals["keyword_id"])
    else:
        cid, agid, kid = e.campaign_id, e.adgroup_id, e.keyword_id
        if _kind_key(EntityKind.CAMPAIGN) in created and _placeholder(cid):
            cid = created[_kind_key(EntityKind.CAMPAIGN)]
        needs_ag = e.kind in (EntityKind.ADGROUP, EntityKind.KEYWORD, EntityKind.AD) or (
            e.kind == EntityKind.NEGATIVE and e.adgroup_id is not None)
        if _kind_key(EntityKind.ADGROUP) in created and needs_ag and _placeholder(agid) and not (
                a.op == Op.CREATE and e.kind == EntityKind.ADGROUP):
            agid = created[_kind_key(EntityKind.ADGROUP)]
        if a.op == Op.SET and e.kind in (EntityKind.KEYWORD, EntityKind.NEGATIVE, EntityKind.AD) \
                and _kind_key(e.kind) in created and _placeholder(kid):
            kid = created[_kind_key(e.kind)]
        out = (cid, agid, kid)
    if out == (e.campaign_id, e.adgroup_id, e.keyword_id):
        return a
    return replace(a, entity=replace(e, campaign_id=out[0], adgroup_id=out[1], keyword_id=out[2]))


# ----------------------------------------------------------------------------------------------- STRUCT_CREATED
def _struct_records(members: list[Action], ids: dict[str, str], bundle: M.Bundle) -> list[dict]:
    """Bản ghi STRUCT_CREATED (trường phẳng, đủ structops.STRUCT_CREATED_FIELDS) cho một nhóm tạo đã xong mà lệnh tạo
    đầu (camp, hoặc ad group khi nhóm không tạo camp) mang intent_key. Negative tạo trong nhóm → bản ghi RIÊNG kind
    negative_create (writer đếm trần negative theo kind này, không lẫn vào trần keyword). `ids` = action_id → id tạo."""
    creates = [a for a in members if a.op == Op.CREATE and a.action_id in ids]
    head = next((a for a in creates if a.entity.kind == EntityKind.CAMPAIGN), None) or \
        next((a for a in creates if a.entity.kind == EntityKind.ADGROUP), None)
    if head is None or not head.intent_key:
        return []
    pc = dict(head.create_payload or {})
    ev = head.evidence or {}
    camp_id = ids[head.action_id] if head.entity.kind == EntityKind.CAMPAIGN else str(head.entity.campaign_id)
    ag_ids = [ids[a.action_id] for a in creates if a.entity.kind == EntityKind.ADGROUP]
    kw_ids = [ids[a.action_id] for a in creates if a.entity.kind == EntityKind.KEYWORD]
    ad_ids = [ids[a.action_id] for a in creates if a.entity.kind == EntityKind.AD]
    neg_ids = [ids[a.action_id] for a in creates if a.entity.kind == EntityKind.NEGATIVE]
    end = pc.get("endTime") or pc.get("end_time")
    kc = ev.get("key_content")
    base = {"action_id": head.action_id, "intent_key": head.intent_key, "network": "ASA",
            "kind": "campaign_create" if head.entity.kind == EntityKind.CAMPAIGN else "ad_group_create",
            "account": str(bundle.org_id), "campaign_id": str(camp_id), "ad_group_ids": ag_ids, "ad_ids": ad_ids,
            "keyword_ids": kw_ids, "resource_names": [], "source_campaign_id": ev.get("source_campaign_id"),
            "cell": head.cell, "purpose": head.purpose or "template", "test_id": head.test_id,
            "key_content": [str(kc)] if kc else [], "language": None, "name": str(pc.get("name") or ""),
            "created_status": "PAUSED",
            "daily_budget": (float(pc["dailyBudgetAmount"]) if head.entity.kind == EntityKind.CAMPAIGN
                             and pc.get("dailyBudgetAmount") is not None else None),
            "end_date": str(end)[:10] if end else None, "app_id": str(bundle.adam_id), "tree_sha256": None,
            "generation": int(ev.get("generation") or 1),
            "allowed_levers": list(ev.get("allowed_levers") or ["status", "daily_budget"])}
    out = [base]
    if neg_ids:
        out.append(dict(base, kind="negative_create", ad_group_ids=[], keyword_ids=neg_ids, ad_ids=[],
                        daily_budget=None))
    return out


# ----------------------------------------------------------------------------------------------- tiện ích
def _kpi_for(a: Action, bundle: M.Bundle) -> Optional[float]:
    by_mkt = (bundle.control or {}).get("kpi_cpi_by_market") or {}
    if a.cell:
        try:
            mkt = M.CellKey.parse(a.cell).market
        except Exception:  # noqa: BLE001
            mkt = None
        if mkt and by_mkt.get(mkt):
            return float(by_mkt[mkt])
    return float(bundle.kpi_cpi) if bundle.kpi_cpi else None


def _month_numbers(a: Action, bundle: M.Bundle, gctx: Any) -> tuple[Optional[float], Optional[float]]:
    alloc = getattr(gctx, "alloc", None)
    budget = getattr(alloc, "budget_month", None) or bundle.budget_month or None
    proj = getattr(alloc, "projection_month", None)
    if proj is None:
        return budget, None
    return budget, float(proj) + float(a.month_spend_delta or 0.0)


def _bump_counts(gctx: Any, a: Action) -> None:
    """Sau một lệnh đã áp: cập nhật bộ đếm trong ngày để guard của lệnh sau thấy (G16)."""
    tc = getattr(gctx, "today_counts", None)
    if isinstance(tc, dict):
        be = tc.setdefault("by_entity", {})
        be[a.entity.key()] = be.get(a.entity.key(), 0) + 1
        br = tc.setdefault("by_rule", {})
        br[a.rule_id.value] = br.get(a.rule_id.value, 0) + 1
        if a.op == Op.SET:
            tc["numeric"] = tc.get("numeric", 0) + 1
        tc["total"] = tc.get("total", 0) + 1
    if hasattr(gctx, "org_count"):
        try:
            gctx.org_count = int(gctx.org_count or 0) + 1
        except Exception:  # noqa: BLE001
            pass


def _bump_projection(gctx: Any, a: Action) -> None:
    """Sau một lệnh TĂNG chi đã áp: cộng Δ spend tháng (thứ mới: trần tiêu thử nghiệm) vào dự phóng của gctx để guard
    EXECUTE + trần 150% của writer ở lệnh SAU thấy tổng cộng dồn trong lượt (không xét mỗi lệnh như lệnh duy nhất)."""
    if a.direction != Direction.UP:
        return
    alloc = getattr(gctx, "alloc", None)
    if alloc is None:
        return
    try:
        d = float(a.month_spend_delta or 0.0)
        if d <= 0 and a.is_experiment:
            d = float(a.experiment_cost_cap or 0.0)
        if d > 0:
            alloc.projection_month = float(alloc.projection_month) + d
            if alloc.budget_month:
                alloc.projection_pct = alloc.projection_month / float(alloc.budget_month)
    except (TypeError, ValueError):
        pass


class _Run:
    """Một lượt execute: giữ khoá, sổ, kết quả."""

    def __init__(self, *, bundle, ctx, gctx, client, ledger_dir: Path, keys: dict, now: datetime, sleep,
                 verify_chain: bool = True):
        self.verify_chain = verify_chain
        self.bundle, self.ctx, self.gctx, self.client = bundle, ctx, gctx, client
        self.ledger_dir, self.keys, self.now, self.sleep = Path(ledger_dir), keys, now, sleep
        self.product = bundle.product
        self.results: list[ExecResult] = []
        self.stopped: Optional[str] = None
        self.proven_ops: set[str] = set()      # thao tác chưa chứng minh trên profile nhưng đã tự kiểm khớp (A6)
        self.writer_log_dir = self.ledger_dir.parent / M.WRITER_LOG_SUBDIR

    # ---- sổ
    def log(self, event: Any, a: Optional[Action] = None, **fields: Any) -> None:
        L = _ledger()
        L.append(self.ledger_dir, [L.entry(event, product=self.product, action=a.to_json() if a else None, **fields)],
                 key=self.keys["ledger"], now=self.now)

    def lines(self) -> list[dict]:
        return _ledger().read(self.ledger_dir)

    def killed(self) -> tuple[bool, str]:
        try:
            L = _ledger()
            lines = L.read(self.ledger_dir)
            if self.verify_chain:
                ok, _i, why = L.verify(lines, self.keys["ledger"])
                if not ok:
                    return True, f"sổ máy sai chuỗi băm HMAC ({why})"
            state = L.derive_state(lines, now=self.now)
        except Exception as exc:  # noqa: BLE001 — đọc lỗi = coi như dừng
            return True, f"không đọc được sổ: {exc}"
        try:
            kf = _paths().kill_file(self.product)
        except Exception as exc:  # noqa: BLE001
            return True, f"không phân giải được file dừng khẩn: {exc}"
        # công tắc dừng CHUNG đọc LẠI từ đĩa trước mỗi lệnh (policy của bundle là bản chụp lúc mở phiên)
        try:
            from autopilot_core import settings as CS
            core_killed, core_why = CS.network_killed(_paths().repo_root(), "ASA")
        except Exception as exc:  # noqa: BLE001 — đọc lỗi = coi như dừng
            return True, f"không đọc được công tắc dừng chung: {type(exc).__name__}: {exc}"
        if core_killed:
            return True, core_why
        return _kill().is_killed(policy=self.bundle.policy, state=state, kill_file=kf)

    def add(self, a: Action, state: ActionState, detail: str = "", write=None) -> ExecResult:
        r = ExecResult(action_id=a.action_id, state=state, write=write, detail=detail)
        self.results.append(r)
        return r

    def kill(self, reason: str, a: Optional[Action] = None) -> None:
        self.stopped = reason
        try:
            self.log(LedgerEvent.KILL, None, reason=reason, source="executor",
                     action_id_ref=a.action_id if a else None)
        except Exception:  # noqa: BLE001 — sự kiện UNKNOWN/READBACK đã tự làm sổ "dừng"
            pass

    # ---- một lệnh
    def run_one(self, a: Action) -> ExecResult:
        killed, why = self.killed()
        if killed:
            self.stopped = f"KILL: {why}"
            return self.add(a, ActionState.ABORTED, self.stopped)
        try:
            self.log(LedgerEvent.INTENT, replace(a, state=ActionState.INTENT))
        except Exception as exc:  # noqa: BLE001 — không ghi được WAL = không ghi gì lên Apple
            self.stopped = f"không ghi được dòng INTENT: {exc}"
            return self.add(a, ActionState.ABORTED, self.stopped)

        # guard pha EXECUTE đọc sổ MỚI (có dòng INTENT vừa ghi — G24) chứ không phải trạng thái lúc lập kế hoạch
        try:
            L = _ledger()
            self.gctx.ledger_state = L.derive_state(L.read(self.ledger_dir), now=self.now)
        except Exception:  # noqa: BLE001 — giữ trạng thái cũ; G24 sẽ chặn nếu thiếu INTENT
            pass

        def abort(detail: str, state: ActionState = ActionState.ABORTED) -> ExecResult:
            try:
                self.log(LedgerEvent.ABORTED, replace(a, state=state), detail=detail)
            except Exception:  # noqa: BLE001
                pass
            return self.add(a, state, detail)

        # GET live (SET: chính thực thể; CREATE: thực thể cha)
        try:
            if a.op == Op.SET:
                live = self.client.get(a.entity)
                if live is None or live.deleted:
                    return abort("thực thể không còn trên Apple (biến mất / đã xoá)")
            else:
                parent = _writer()._parent_ref(WriteRequest(product=a.product, entity=a.entity, field=a.field,
                                                            op=a.op, value=None))
                live = self.client.get(parent) if parent is not None else None
        except Exception as exc:  # noqa: BLE001
            return abort(f"không đọc được live: {type(exc).__name__}: {exc}")

        # guards pha EXECUTE — GET vừa xong ngay trên dòng trước (G23 kiểm độ tươi theo mốc này)
        try:
            self.gctx.live_fetched_at = self.now
        except Exception:  # noqa: BLE001
            pass
        try:
            G = _guards()
            results = G.check(a, self.gctx, Phase.EXECUTE, live)
            outcome = G.outcome(results)
        except Exception as exc:  # noqa: BLE001
            return abort(f"guard lỗi (fail-closed): {type(exc).__name__}: {exc}")
        a.guards = list(results or [])
        if outcome != M.GuardOutcome.PASS:
            bad = "; ".join(f"{g.gid.value}: {g.detail}" for g in a.blocked_by()) or str(outcome)
            if outcome == M.GuardOutcome.DEFER:
                return abort(f"guard hoãn: {bad}", ActionState.DEFERRED)
            return abort(f"guard chặn: {bad}")

        # writer
        W = _writer()
        budget, proj = _month_numbers(a, self.bundle, self.gctx)
        req = WriteRequest(
            product=a.product, entity=a.entity, field=a.field, op=a.op,
            value=None if a.op == Op.CREATE else a.after,
            expect_before=None if a.op == Op.CREATE else a.before,
            create_payload=dict(a.create_payload or {}), kpi_cpi=_kpi_for(a, self.bundle), month_budget=budget,
            month_projection_after=proj, apply=True, action_id=a.action_id, manual_order=None,
            reason=(a.reason_vi or a.rule_id.value)[:500], actor=f"asa_autopilot@{self.ctx.host or 'may-giu-khoa'}",
            # thao tác chưa chứng minh: chỉ xác nhận cho lệnh KHÔNG tăng chi (phanh + đọc lại bảo vệ) hoặc lệnh tăng
            # mà đúng thao tác đó đã tự kiểm khớp
            allow_unproven=a.direction != Direction.UP or _op_key(a) in self.proven_ops)
        try:
            ek, f, after = W.permit_subject(req)
            req.permit = _ledger().issue_permit(self.keys["permit"], a.action_id, ek, f, after)
            # SPEC v3 I9: sổ máy + khoá của nó = nguồn thứ hai của trần số thực thể tạo (STRUCT_CREATED) ở writer
            wres = W.write(req, self.client, now=self.now, log_dir=self.writer_log_dir,
                           permit_key=self.keys["permit"], sleep=self.sleep, ledger_dir=self.ledger_dir,
                           ledger_key=self.keys.get("ledger"))
        except Exception as exc:  # noqa: BLE001 — sau INTENT mà writer nổ: không biết đã gửi chưa
            state = ActionState.UNKNOWN
            detail = f"writer ném lỗi sau INTENT: {type(exc).__name__}: {exc}"
            self.log(LedgerEvent.UNKNOWN, replace(a, state=state), detail=detail)
            self.kill(f"UNKNOWN ở {a.action_id}: {detail}", a)
            return self.add(a, state, detail)
        state = _WRITE_TO_STATE.get(wres.status, ActionState.ABORTED)
        if wres.status == WriteStatus.REFUSED and wres.refused_reason in ("CAS_MISMATCH", "CHANGED_ELSEWHERE"):
            state = ActionState.ABORTED
        wjson = {"status": wres.status.value, "before_live": W._jsonable(wres.before_live),
                 "after_live": W._jsonable(wres.after_live), "created_id": wres.created_id,
                 "request_ids": list(wres.request_ids), "refused_reason": wres.refused_reason,
                 "detail": wres.detail, "sends": wres.sends}
        extra: dict[str, Any] = {"write": wjson}
        if state in OK_STATES:
            extra["executed_at"] = self.now.isoformat(timespec="seconds")
        try:
            self.log(LedgerEvent(state.value), replace(a, state=state), **extra)
        except Exception as exc:  # noqa: BLE001
            self.kill(f"không ghi được kết quả {a.action_id} vào sổ: {exc}", a)
            return self.add(a, ActionState.UNKNOWN, f"đã gọi writer ({wres.status.value}) nhưng không ghi được sổ",
                            wres)
        if state in KILL_STATES:
            self.kill(f"{state.value} ở {a.action_id}: {wres.detail}", a)
        elif state in OK_STATES:
            _bump_counts(self.gctx, a)
            _bump_projection(self.gctx, a)
        return self.add(a, state, wres.detail, wres)


# ----------------------------------------------------------------------------------------------- API
def _holds(ctx: Any) -> bool:
    """Máy giữ khoá (ASA, sản phẩm): trường `holds_claim` (nếu bên gọi đặt) thắng, không có → `is_runner` (run.py đặt
    = claims.holds từ 14/11/2026). Chỉ True tường minh mới tính (fail-closed)."""
    v = getattr(ctx, "holds_claim", None)
    if v is None:
        v = getattr(ctx, "is_runner", False)
    return v is True


def execute(actions: list[Action], *, bundle: M.Bundle, ctx: M.RunContext, gctx: Any, client: Any,
            ledger_dir: Path, keys: dict[str, bytes], now: datetime,
            sleep: Optional[Callable[[float], Any]] = None, verify_chain: bool = True) -> list[ExecResult]:
    """Chạy các lệnh AUTO / APPROVED. Trả một ExecResult cho mỗi lệnh được xét (lệnh khác bỏ qua).
    `verify_chain`: kiểm chuỗi băm HMAC của sổ trước MỖI lệnh (sai → dừng). Chỉ tắt khi chạy khô trên bản sao sổ
    ký bằng khoá ngẫu nhiên (run.py execute --fake không --ledger-dir)."""
    todo = _ordered([a for a in actions if _runnable(a)])
    if not todo:
        return []
    # D3 (14/11/2026): ctx.is_runner = máy GIỮ khoá (ASA, MÃ) còn hạn (run.claim_hold) — tên trường giữ như cũ
    live_ok = _holds(ctx) and ctx.mode == Mode.LIVE
    if ctx.fake_client:
        if not getattr(client, "is_fake", False):
            return [ExecResult(a.action_id, ActionState.ABORTED, detail="fake_client=True nhưng client không phải "
                                                                         "client giả — từ chối (fail-closed)")
                    for a in todo]
        if sleep is None:
            sleep = lambda _s: None  # noqa: E731 — chạy khô không chờ đọc lại
    elif not live_ok:
        why = (f"máy này không giữ khoá ASA {getattr(ctx, 'product', '')}".rstrip() if not _holds(ctx)
               else f"Mode {ctx.mode.value}")
        return [ExecResult(a.action_id, ActionState.SHADOW_ONLY, detail=f"{why} — chỉ báo cáo, không ghi")
                for a in todo]
    if not keys or not keys.get("ledger") or not keys.get("permit"):
        return [ExecResult(a.action_id, ActionState.ABORTED, detail="thiếu khoá sổ/giấy phép — không ghi")
                for a in todo]
    run = _Run(bundle=bundle, ctx=ctx, gctx=gctx, client=client, ledger_dir=ledger_dir, keys=keys, now=now,
               sleep=sleep or time.sleep, verify_chain=verify_chain)
    done: dict[str, ActionState] = {}

    # ---- chìa thấy org: kiểm MỘT lần trước mọi lệnh (kể cả tự kiểm A6). Không thấy/không kiểm được ⇒ không lệnh nào
    #      chạm Apple; lệnh ghi kết cục REFUSED kèm mã từ chối (phanh/giảm → MAT_PHANH ở run) hoặc ABORTED khi lỗi tạm.
    #      Sản phẩm đang dừng: bỏ qua phép kiểm, vòng lệnh tự ABORTED theo KILL như cũ.
    stopped_now, _why = run.killed()
    gate = None if stopped_now else _org_gate(client)
    if gate is not None:
        g_state, g_code, g_detail = gate
        for a in todo:
            w = None
            extra: dict[str, Any] = {"detail": g_detail}
            if g_state == ActionState.REFUSED:
                w = M.WriteResult(status=WriteStatus.REFUSED, refused_reason=g_code, detail=g_detail)
                extra = {"write": {"status": WriteStatus.REFUSED.value, "refused_reason": g_code, "detail": g_detail,
                                   "sends": 0}}
            try:
                run.log(LedgerEvent(g_state.value), replace(a, state=g_state), **extra)
            except Exception:  # noqa: BLE001 — không ghi được sổ vẫn không gửi gì lên Apple
                pass
            run.add(a, g_state, g_detail, w)
        return run.results

    # ---- A6 tự kiểm writer
    engine_hash = str((bundle.hashes or {}).get("engine") or "")
    profile = getattr(client, "profile", None)

    def selfcheck(cands: list[Action]) -> bool:
        """Chạy lần lượt ứng viên DOWN tới khi một lệnh EXECUTED (đọc lại khớp) ⇒ SELFCHECK ok (kèm op_key)."""
        for cand in cands:
            if cand.action_id in done:
                continue
            r = run.run_one(cand)
            done[cand.action_id] = r.state
            if r.state == ActionState.EXECUTED:
                try:
                    run.log(LedgerEvent.SELFCHECK, None, ok=True, engine_hash=engine_hash, profile=profile,
                            op_key=_op_key(cand), action_id_ref=cand.action_id, detail="đọc lại khớp")
                    run.proven_ops.add(_op_key(cand))
                    return True
                except Exception:  # noqa: BLE001
                    return False
            if r.state in KILL_STATES:
                try:
                    run.log(LedgerEvent.SELFCHECK, None, ok=False, engine_hash=engine_hash, profile=profile,
                            op_key=_op_key(cand), action_id_ref=cand.action_id, detail=r.detail)
                except Exception:  # noqa: BLE001
                    pass
                run.kill(f"tự kiểm writer trượt ({r.state.value}) ở {cand.action_id}", cand)
                return False
            if run.stopped:
                return False
        return False

    allow_up = True
    if ctx.mode == Mode.LIVE:
        try:
            have = bool(engine_hash) and _selfcheck_ok(run.lines(), engine_hash, profile)
        except Exception:  # noqa: BLE001
            have = False
        if not have:
            allow_up = selfcheck(_selfcheck_candidates(todo))

    # ---- A6 theo TỪNG thao tác chưa chứng minh trên profile (vd mọi lệnh ghi v1): lệnh TĂNG chi chỉ chạy khi đúng
    #      thao tác đó đã tự kiểm khớp (sổ hoặc ngay lượt này bằng lệnh DOWN cùng thao tác) — một thao tác khớp không
    #      mở khoá thao tác khác.
    up_keys: list[str] = []
    for a in todo:
        if a.direction == Direction.UP and a.action_id not in done and _unproven(client, a):
            k = _op_key(a)
            if k not in up_keys:
                up_keys.append(k)
    if up_keys and allow_up and not run.stopped:
        try:
            lines = run.lines()
        except Exception:  # noqa: BLE001
            lines = []
        for k in up_keys:
            if k in run.proven_ops:
                continue
            if engine_hash and _selfcheck_ok(lines, engine_hash, profile, k):
                run.proven_ops.add(k)
                continue
            selfcheck([c for c in _selfcheck_candidates(todo) if _op_key(c) == k and _unproven(client, c)])
            if run.stopped:
                break

    # ---- các lệnh còn lại
    created: dict[str, dict[str, str]] = {}
    created_by: dict[str, dict[str, str]] = {}       # nhóm → {action_id lệnh tạo → id tạo} (STRUCT_CREATED)
    group_labels: dict[str, set] = {}
    for a in todo:
        if a.group_id and a.op == Op.CREATE and a.placeholder:
            group_labels.setdefault(a.group_id, set()).add(str(a.placeholder))
    group_last: dict[str, ActionState] = {}
    for a in todo:
        if a.action_id in done:
            st = done[a.action_id]
            if a.group_id:
                group_last[a.group_id] = st
            continue
        if run.stopped:
            run.add(a, ActionState.ABORTED, f"dừng: {run.stopped}")
            continue
        if not allow_up and a.direction == Direction.UP:
            run.add(a, ActionState.DEFERRED, "hoãn: writer chưa tự kiểm (A6) cho mã engine hiện tại")
            if a.group_id:
                group_last[a.group_id] = ActionState.DEFERRED
            continue
        if a.direction == Direction.UP and _unproven(client, a) and _op_key(a) not in run.proven_ops:
            run.add(a, ActionState.DEFERRED, f"hoãn: thao tác '{_op_key(a)}' chưa chứng minh trên profile "
                                             f"{profile or '?'} và chưa tự kiểm (A6) — cần một lệnh giảm cùng thao tác "
                                             "đọc lại khớp trước")
            if a.group_id:
                group_last[a.group_id] = ActionState.DEFERRED
            continue
        if a.group_id and a.group_seq > 0:
            prev = group_last.get(a.group_id)
            if prev not in OK_STATES:
                detail = f"nhóm nguyên tử {a.group_id}: bước trước chưa xong ({prev.value if prev else 'chưa chạy'})"
                try:
                    run.log(LedgerEvent.ABORTED, replace(a, state=ActionState.ABORTED), detail=detail)
                except Exception:  # noqa: BLE001
                    pass
                run.add(a, ActionState.ABORTED, detail)
                group_last[a.group_id] = ActionState.ABORTED
                continue
        if a.group_id:
            try:
                a = _substitute(a, created.get(a.group_id, {}), group_labels.get(a.group_id))
            except ValueError as exc:
                detail = f"nhóm nguyên tử {a.group_id}: {exc}"
                try:
                    run.log(LedgerEvent.ABORTED, replace(a, state=ActionState.ABORTED), detail=detail)
                except Exception:  # noqa: BLE001
                    pass
                run.add(a, ActionState.ABORTED, detail)
                group_last[a.group_id] = ActionState.ABORTED
                continue
        r = run.run_one(a)
        if a.group_id:
            group_last[a.group_id] = r.state
            if r.write is not None and r.write.created_id and r.state in OK_STATES and a.op == Op.CREATE:
                _register(created.setdefault(a.group_id, {}), a, r.write.created_id)
                created_by.setdefault(a.group_id, {})[a.action_id] = str(r.write.created_id)
    # ---- SPEC v3: STRUCT_CREATED sau nhóm tạo — mọi lệnh TẠO của nhóm đã xong (thực thể đã có trên Apple, PAUSED),
    #      kể cả khi bước bật bị chặn: sổ phải biết thực thể máy tạo để đếm trần, nhận loại camp, hoàn / dừng đúng.
    by_group: dict[str, list[Action]] = {}
    for a in todo:
        if a.group_id:
            by_group.setdefault(a.group_id, []).append(a)
    for gid, members in by_group.items():
        ids = created_by.get(gid) or {}
        if not ids:
            continue            # nhóm không tạo được gì — không có thực thể máy tạo để ghi
        # Ghi khi lệnh tạo ĐỈNH (camp, hoặc ad group khi nhóm không tạo camp) đã xong — kể cả khi bước sau (ad group /
        # keyword / bật) bị chặn: thực thể đỉnh đã nằm trên Apple (PAUSED), sổ phải biết để đếm trần, nhận loại camp,
        # đếm thế hệ (generation_allowed) và hoàn / dừng đúng. _struct_records chỉ lấy id của lệnh tạo đã xong.
        try:
            recs = _struct_records(members, ids, bundle)
        except Exception as exc:  # noqa: BLE001 — không dựng được bản ghi: báo trên sổ, không đoán
            try:
                run.log(LedgerEvent.ALERT, None, kind="STRUCT_CREATED_LOI", group_id=gid,
                        detail=f"{type(exc).__name__}: {exc}"[:300])
            except Exception:  # noqa: BLE001
                pass
            continue
        SO = _structops()
        for rec in recs:
            errs = SO.validate_struct_record(rec)
            if errs:
                try:
                    run.log(LedgerEvent.ALERT, None, kind="STRUCT_CREATED_LOI", group_id=gid,
                            detail="; ".join(errs)[:300])
                except Exception:  # noqa: BLE001
                    pass
                continue
            try:
                run.log(LedgerEvent.STRUCT_CREATED, None, **rec)
            except Exception as exc:  # noqa: BLE001 — mất dòng sổ cấu trúc: dừng (trần đếm không được về 0 im lặng)
                run.kill(f"không ghi được STRUCT_CREATED của nhóm {gid}: {exc}")
    return run.results


def _structops():
    from autopilot_core import structops as SO   # noqa: PLC0415 — lõi chung (không import engine)
    return SO
