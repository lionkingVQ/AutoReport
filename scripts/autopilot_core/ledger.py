"""ledger — sổ máy chỉ ghi thêm, chuỗi băm HMAC (network-agnostic, không import gì riêng ASA).

Khuôn dòng (JSONL, một file mỗi tháng UTC `<YYYY-MM>.jsonl`):
    {seq, ts, prev_hash, hash, event, product, ...trường riêng sự kiện}
    hash = HMAC-SHA256(key, JSON chuẩn tắc của dòng KHÔNG gồm "hash"); dòng đầu prev_hash = GENESIS.
Chuỗi nối xuyên tháng. verify() bắt sửa / xoá / chèn / đổi thứ tự / sai khoá.

Dòng hành động mang "action" (dict JSON của Action.to_json()) và "action_id". derive_state() suy MỌI trạng thái
từ sự kiện; không có trạng thái nào khác ngoài sổ (bộ nhớ, kích hoạt, duyệt, dừng đều tái lập được).

Trường quy ước theo sự kiện (bên ghi điền, derive_state đọc):
    APPROVED     action_id, handle, tier, ceiling_pct, expires_at?
    WATCH_RESULT action_id, verdict (KEEP → VERIFIED), metrics?
    ROLLED_BACK  action_id (action cha), rolled_back_by (action con)
    HUMAN_EDIT   entity_key, field, old, new, changed_at? (giờ người sửa; thiếu → ts), action_id? (→ REVERTED_BY_HUMAN)
    MEMORY_UPDATE payload
    KILL         reason, source · RESUME reason, source
    ACTIVATE     hashes {control, policy, engine, approvers}, handle
    RUN_START / RUN_DONE  slot, day (YYYY-MM-DD)
    QUALITY_WEEK week (YYYY-Www), cohort_start, cohort_end (YYYY-MM-DD), markets {mã: {state, detail}}, assessed_at
                 — derive_state giữ bản của tuần cohort MỚI NHẤT (cùng tuần: dòng sau thắng)
"""
from __future__ import annotations

import enum
import hashlib
import hmac
import json
import math
import os
import re
from dataclasses import dataclass, field as dc_field, is_dataclass, asdict
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Optional

from .clock import local_date, parse_ts
from .runner import exclusive_lock

GENESIS = "0" * 64
LOCK_NAME = ".ledger.lock"
_FILE_RE = re.compile(r"^\d{4}-\d{2}\.jsonl$")
_RESERVED = ("seq", "ts", "prev_hash", "hash")

# Trường "số" cho hạn mức lệnh số/ngày (chuỗi thuần — core không import enum Field).
NUMERIC_FIELDS = frozenset({"bid", "default_bid", "cpa_goal", "daily_budget", "status"})

# Sự kiện → trạng thái hành động (None = giữ trạng thái, chỉ thêm lịch sử).
_ACTION_EVENT_STATE: dict[str, Optional[str]] = {
    "PROPOSED": "__from_action__", "NOTIFIED": None, "APPROVED": "APPROVED", "REJECTED": "REJECTED",
    "EXPIRED": "EXPIRED", "STALE": "STALE", "INTENT": "INTENT", "EXECUTED": "EXECUTED",
    "ALREADY_APPLIED": "ALREADY_APPLIED", "ABORTED": "ABORTED", "REFUSED": "REFUSED", "FAILED": "FAILED",
    "UNKNOWN": "UNKNOWN", "READBACK_MISMATCH": "READBACK_MISMATCH", "WATCH_RESULT": None,
    "ROLLED_BACK": "ROLLED_BACK",
}
_APPLIED_EVENTS = frozenset({"EXECUTED", "ALREADY_APPLIED"})
_KILLING_EVENTS = frozenset({"UNKNOWN", "READBACK_MISMATCH"})
_SENSITIVE_KEYS = frozenset({"from_addr", "email", "emails", "to", "cc", "headers", "message_id", "auth_results",
                             "token", "permit", "raw", "html", "text", "body", "secret", "key", "evidence_path"})
_EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")


class LedgerError(RuntimeError):
    """Sổ hỏng / khoá thiếu — mọi bên gọi coi là đọc lỗi (từ chối)."""


# ----------------------------------------------------------------------------------------------- khoá HMAC


def read_key(secrets_dir: Path, name: str) -> bytes:
    """Đọc `<name>-hmac.key` (hex). Thiếu / rỗng / hỏng / ngắn hơn 16 byte → LedgerError."""
    p = Path(secrets_dir) / f"{name}-hmac.key"
    try:
        raw = p.read_text(encoding="utf-8").strip()
    except OSError as e:
        raise LedgerError(f"thiếu khoá HMAC {p.name}: {e}") from e
    try:
        key = bytes.fromhex(raw)
    except ValueError as e:
        raise LedgerError(f"khoá HMAC {p.name} không phải hex") from e
    if len(key) < 16:
        raise LedgerError(f"khoá HMAC {p.name} quá ngắn ({len(key)} byte)")
    return key


# ----------------------------------------------------------------------------------------------- chuẩn tắc + băm


def _clean(v: Any) -> Any:
    """Đưa về kiểu JSON thuần, ổn định qua vòng ghi–đọc (enum → value, ngày → ISO, NaN/inf → None)."""
    if isinstance(v, enum.Enum):
        return _clean(v.value)
    if isinstance(v, bool) or v is None or isinstance(v, (int, str)):
        return v
    if isinstance(v, float):
        return v if math.isfinite(v) else None
    if isinstance(v, datetime):
        return (v if v.tzinfo else v.replace(tzinfo=timezone.utc)).isoformat()
    if isinstance(v, date):
        return v.isoformat()
    if isinstance(v, Path):
        return v.as_posix()
    if isinstance(v, dict):
        return {str(_clean(k)): _clean(x) for k, x in v.items()}
    if isinstance(v, (list, tuple, set, frozenset)):
        items = [_clean(x) for x in v]
        return sorted(items, key=lambda x: json.dumps(x, sort_keys=True)) if isinstance(v, (set, frozenset)) else items
    if is_dataclass(v) and not isinstance(v, type):
        if hasattr(v, "to_json"):
            return _clean(v.to_json())
        return _clean(asdict(v))
    if hasattr(v, "item"):          # số numpy
        try:
            return _clean(v.item())
        except Exception:  # noqa: BLE001
            pass
    raise TypeError(f"không ghi được kiểu {type(v).__name__} vào sổ")


def canonical(d: Any) -> bytes:
    return json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")


def _line_hash(rec: dict, key: bytes) -> str:
    body = {k: v for k, v in rec.items() if k != "hash"}
    return hmac.new(key, canonical(body), hashlib.sha256).hexdigest()


# ----------------------------------------------------------------------------------------------- đọc / ghi


def _ledger_files(directory: Path) -> list[Path]:
    d = Path(directory)
    if not d.is_dir():
        return []
    return sorted(p for p in d.iterdir() if p.is_file() and _FILE_RE.match(p.name))


def _parse_file(p: Path) -> list[dict]:
    out: list[dict] = []
    with open(p, "r", encoding="utf-8", newline="") as fh:
        for lineno, raw in enumerate(fh, start=1):
            s = raw.strip()
            if not s:
                continue
            try:
                obj = json.loads(s)
                if not isinstance(obj, dict):
                    raise ValueError("không phải object")
            except Exception:  # noqa: BLE001 — dòng hỏng vẫn trả về để verify bắt
                obj = {"_corrupt": s[:500], "_file": p.name, "_lineno": lineno}
            out.append(obj)
    return out


def read(directory: Path) -> list[dict]:
    """Mọi dòng của sổ theo thứ tự file tháng rồi thứ tự dòng. Dòng không đọc được → {"_corrupt": …}."""
    lines: list[dict] = []
    for p in _ledger_files(directory):
        lines.extend(_parse_file(p))
    return lines


def verify(lines: list[dict], key: bytes) -> tuple[bool, Optional[int], str]:
    """(ok, chỉ số dòng hỏng đầu tiên, lý do). Sổ rỗng = ok."""
    prev = GENESIS
    for i, rec in enumerate(lines):
        if "_corrupt" in rec:
            return False, i, f"dòng {i} không đọc được ({rec.get('_file')}:{rec.get('_lineno')})"
        if rec.get("seq") != i + 1:
            return False, i, f"dòng {i}: seq={rec.get('seq')} ≠ {i + 1} (thiếu / chèn / đổi thứ tự)"
        if rec.get("prev_hash") != prev:
            return False, i, f"dòng {i}: prev_hash không nối với dòng trước"
        h = rec.get("hash")
        if not isinstance(h, str) or not hmac.compare_digest(h, _line_hash(rec, key)):
            return False, i, f"dòng {i}: HMAC sai (nội dung bị sửa hoặc sai khoá)"
        prev = h
    return True, None, f"{len(lines)} dòng hợp lệ" if lines else "sổ trống"


def _tail(directory: Path) -> tuple[int, str, Optional[str]]:
    """(seq cuối, hash cuối, tên file tháng cuối). Dòng cuối hỏng → LedgerError (không ghi tiếp lên sổ hỏng)."""
    files = _ledger_files(directory)
    for p in reversed(files):
        recs = _parse_file(p)
        if not recs:
            continue
        last = recs[-1]
        if "_corrupt" in last or not isinstance(last.get("seq"), int) or not isinstance(last.get("hash"), str):
            raise LedgerError(f"dòng cuối của {p.name} hỏng — không ghi tiếp, cần đối soát")
        return last["seq"], last["hash"], p.stem
    return 0, GENESIS, None


def append(directory: Path, entries: list[dict], *, key: bytes, now: datetime,
           lock_timeout: float = 30.0) -> list[dict]:
    """Ghi thêm các dòng (nguyên khối dưới khoá độc quyền). Trả về các dòng đúng như đã ghi."""
    if not entries:
        return []
    if now.tzinfo is None:
        raise ValueError("now phải có tzinfo (UTC)")
    if not key:
        raise LedgerError("thiếu khoá HMAC của sổ")
    now = now.astimezone(timezone.utc)
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    prepared: list[dict] = []
    for e in entries:
        if not isinstance(e, dict) or not e.get("event") or not e.get("product"):
            raise ValueError("mỗi dòng sổ cần 'event' và 'product'")
        prepared.append({k: _clean(v) for k, v in e.items() if k not in _RESERVED})
    with exclusive_lock(directory / LOCK_NAME, timeout=lock_timeout):
        seq, prev, last_month = _tail(directory)
        month = f"{now.year:04d}-{now.month:02d}"
        if last_month and month < last_month:      # đồng hồ lùi: không mở file tháng cũ, giữ thứ tự file
            month = last_month
        ts = now.isoformat(timespec="milliseconds")
        written: list[dict] = []
        for body in prepared:
            seq += 1
            rec = dict(body)
            rec.update({"seq": seq, "ts": ts, "prev_hash": prev})
            rec["hash"] = _line_hash(rec, key)
            prev = rec["hash"]
            written.append(rec)
        payload = "".join(json.dumps(r, sort_keys=True, ensure_ascii=False, allow_nan=False) + "\n" for r in written)
        path = directory / f"{month}.jsonl"
        with open(path, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
            fh.flush()
            os.fsync(fh.fileno())
    return written


def entry(event: Any, *, product: str, action: Optional[dict] = None, **fields: Any) -> dict:
    ev = event.value if isinstance(event, enum.Enum) else str(event)
    d: dict[str, Any] = {"event": ev, "product": product}
    if action is not None:
        a = action.to_json() if hasattr(action, "to_json") else dict(action)
        d["action"] = a
        d["action_id"] = a.get("action_id")
    d.update(fields)
    return d


# ----------------------------------------------------------------------------------------------- trạng thái suy ra


@dataclass
class LedgerState:
    actions: dict[str, dict] = dc_field(default_factory=dict)
    killed: bool = False
    kill_reason: str = ""
    activations: list[dict] = dc_field(default_factory=list)
    human_edits: list[dict] = dc_field(default_factory=list)
    approvals: dict[str, dict] = dc_field(default_factory=dict)
    commands: list[dict] = dc_field(default_factory=list)
    memory: dict = dc_field(default_factory=dict)
    selfcheck: Optional[dict] = None
    runs: list[dict] = dc_field(default_factory=list)
    alerts: list[dict] = dc_field(default_factory=list)
    # bổ sung (ngoài hợp đồng tối thiểu)
    kills: list[dict] = dc_field(default_factory=list)       # dòng KILL / RESUME / sự kiện tự dừng (seq, ts, event, reason)
    reconciles: list[dict] = dc_field(default_factory=list)
    quality_week: Optional[dict] = None                       # dòng QUALITY_WEEK của tuần cohort mới nhất
    last_seq: int = 0
    head_hash: str = GENESIS
    now: Optional[datetime] = None


def _meta(rec: dict) -> dict:
    return {k: v for k, v in rec.items() if k not in ("hash", "prev_hash", "action")}


def _str(v: Any) -> str:
    return v.value if isinstance(v, enum.Enum) else str(v)


def derive_state(lines: list[dict], *, now: datetime) -> LedgerState:
    st = LedgerState(now=now)
    for rec in lines:
        if "_corrupt" in rec:
            st.killed, st.kill_reason = True, "sổ có dòng không đọc được"
            st.kills.append({"event": "CORRUPT", "seq": None, "reason": st.kill_reason})
            continue
        ev = str(rec.get("event") or "")
        seq = rec.get("seq") if isinstance(rec.get("seq"), int) else st.last_seq
        st.last_seq = max(st.last_seq, seq)
        if isinstance(rec.get("hash"), str):
            st.head_hash = rec["hash"]
        ts = rec.get("ts")
        aid = rec.get("action_id") or (rec.get("action") or {}).get("action_id")

        if aid and (ev in _ACTION_EVENT_STATE or rec.get("action") is not None or ev == "HUMAN_EDIT"):
            a = st.actions.get(aid)
            if a is None:
                a = {"action_id": aid, "state": None, "history": [], "executed_at": None, "rolled_back_by": None,
                     "parent_action_id": None}
                st.actions[aid] = a
            if isinstance(rec.get("action"), dict):
                keep = {k: a.get(k) for k in ("state", "history", "executed_at", "rolled_back_by")}
                a.update(rec["action"])
                a.update(keep)
                a["parent_action_id"] = rec["action"].get("parent_action_id")
            a["history"].append({"event": ev, "ts": ts, "seq": seq,
                                 **{k: v for k, v in _meta(rec).items()
                                    if k not in ("event", "ts", "seq", "product", "action_id")}})
            target = _ACTION_EVENT_STATE.get(ev)
            if target == "__from_action__":
                a["state"] = rec.get("state") or (rec.get("action") or {}).get("state") or "PROPOSED"
            elif target:
                a["state"] = target
            if ev in _APPLIED_EVENTS:
                a["executed_at"] = rec.get("executed_at") or ts
            if ev == "WATCH_RESULT":
                a["watch"] = {"verdict": rec.get("verdict"), "ts": ts, "metrics": rec.get("metrics")}
                if _str(rec.get("verdict") or "") == "KEEP":
                    a["state"] = "VERIFIED"
            if ev == "ROLLED_BACK":
                a["rolled_back_by"] = rec.get("rolled_back_by") or rec.get("by")
            if ev == "HUMAN_EDIT":
                a["state"] = "REVERTED_BY_HUMAN"
            if ev == "APPROVED":
                exp = parse_ts(rec.get("expires_at"))
                if exp is None or now is None or exp > now:
                    st.approvals[aid] = {"handle": rec.get("handle"), "tier": rec.get("tier"), "ts": ts,
                                         "ceiling_pct": rec.get("ceiling_pct"), "expires_at": rec.get("expires_at")}
            elif ev in ("REJECTED", "EXPIRED", "STALE"):
                st.approvals.pop(aid, None)
            if ev in _KILLING_EVENTS:
                st.killed, st.kill_reason = True, f"{ev} ở {aid} — cần đối soát"
                st.kills.append({"event": ev, "seq": seq, "ts": ts, "reason": st.kill_reason})

        if ev == "KILL":
            st.killed = True
            st.kill_reason = str(rec.get("reason") or "KILL")
            st.kills.append({"event": "KILL", "seq": seq, "ts": ts, "reason": st.kill_reason,
                             "source": rec.get("source")})
        elif ev == "RESUME":
            st.killed, st.kill_reason = False, ""
            st.kills.append({"event": "RESUME", "seq": seq, "ts": ts, "reason": rec.get("reason"),
                             "source": rec.get("source")})
        elif ev == "ACTIVATE":
            st.activations.append(_meta(rec))
        elif ev == "HUMAN_EDIT":
            st.human_edits.append({"entity_key": rec.get("entity_key"), "field": rec.get("field"),
                                   "ts": rec.get("changed_at") or ts, "old": rec.get("old"), "new": rec.get("new"),
                                   "seq": seq, "action_id": rec.get("action_id"),
                                   "modified_by": rec.get("modified_by")})
        elif ev == "COMMAND":
            st.commands.append(_meta(rec))
        elif ev == "MEMORY_UPDATE":
            p = rec.get("payload")
            st.memory = p if isinstance(p, dict) else {k: v for k, v in _meta(rec).items()
                                                        if k not in ("event", "product", "seq", "ts")}
        elif ev == "SELFCHECK":
            st.selfcheck = _meta(rec)
        elif ev in ("RUN_START", "RUN_DONE"):
            st.runs.append({"event": ev, "slot": rec.get("slot"), "day": rec.get("day"), "ts": ts, "seq": seq})
        elif ev == "ALERT":
            st.alerts.append(_meta(rec))
        elif ev == "RECONCILE":
            st.reconciles.append(_meta(rec))
        elif ev == "QUALITY_WEEK":
            cur = st.quality_week
            if cur is None or str(rec.get("cohort_start") or "") >= str(cur.get("cohort_start") or ""):
                st.quality_week = _meta(rec)
    return st


# ----------------------------------------------------------------------------------------------- truy vấn


def _exec_ts(a: dict) -> Optional[datetime]:
    return parse_ts(a.get("executed_at"))


def executed(state: LedgerState) -> list[dict]:
    """Mọi hành động đã áp (có executed_at), cũ → mới."""
    out = [a for a in state.actions.values() if _exec_ts(a) is not None]
    return sorted(out, key=lambda a: _exec_ts(a))


def _match(a: dict, entity_key: Optional[str], field: Optional[str]) -> bool:
    if entity_key is not None and a.get("entity_key") != entity_key:
        return False
    if field is not None and a.get("field") != _str(field):
        return False
    return True


def executed_since(state: LedgerState, *, since: datetime, entity_key: Optional[str] = None,
                   field: Optional[str] = None) -> list[dict]:
    return [a for a in executed(state) if _exec_ts(a) >= since and _match(a, entity_key, field)]


def last_executed(state: LedgerState, entity_key: str, field: Optional[str]) -> Optional[dict]:
    hits = [a for a in executed(state) if _match(a, entity_key, field)]
    return hits[-1] if hits else None


def count_on_day(state: LedgerState, day: date, tz: str) -> dict:
    """Đếm hành động đã áp trong NGÀY LOCAL `day` của múi giờ tz."""
    by_entity: dict[str, int] = {}
    by_rule: dict[str, int] = {}
    numeric = total = 0
    for a in executed(state):
        if local_date(_exec_ts(a), tz) != day:
            continue
        total += 1
        ek = a.get("entity_key") or "?"
        by_entity[ek] = by_entity.get(ek, 0) + 1
        r = str(a.get("rule_id") or "?")
        by_rule[r] = by_rule.get(r, 0) + 1
        if str(a.get("field") or "") in NUMERIC_FIELDS:
            numeric += 1
    return {"by_entity": by_entity, "numeric": numeric, "by_rule": by_rule, "total": total}


def reverted_levels(state: LedgerState, entity_key: str, field: str, since: datetime) -> list[float]:
    """Mức (giá trị `after`) từng bị hoàn: ROLLED_BACK, REVERTED_BY_HUMAN hoặc watch phán REVERT, áp từ `since`."""
    out: list[float] = []
    for a in executed_since(state, since=since, entity_key=entity_key, field=field):
        verdict = _str((a.get("watch") or {}).get("verdict") or "")
        if a.get("state") in ("ROLLED_BACK", "REVERTED_BY_HUMAN") or verdict == "REVERT":
            v = a.get("after")
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                out.append(float(v))
    return out


def human_edit_since(state: LedgerState, entity_key: str, field: Optional[str], since: datetime) -> Optional[dict]:
    best: Optional[dict] = None
    for h in state.human_edits:
        if h.get("entity_key") != entity_key:
            continue
        if field is not None and h.get("field") != _str(field):
            continue
        t = parse_ts(h.get("ts"))
        if t is None or t < since:
            continue
        if best is None or t >= parse_ts(best.get("ts")):
            best = h
    return best


def run_done(state: LedgerState, day: date, slot: Any) -> bool:
    d, s = day.isoformat(), _str(slot)
    return any(r["event"] == "RUN_DONE" and str(r.get("day")) == d and _str(r.get("slot") or "") == s
               for r in state.runs)


def next_action_id(state: LedgerState, code: str, day: date, *, prefix: str, taken: Iterable[str] = ()) -> str:
    stem = f"{prefix}-{code}-{day.strftime('%Y%m%d')}-"
    n = 0
    for aid in list(state.actions.keys()) + list(taken):
        if isinstance(aid, str) and aid.startswith(stem):
            tail = aid[len(stem):]
            if tail.isdigit():
                n = max(n, int(tail))
    return f"{stem}{n + 1:02d}"


# ----------------------------------------------------------------------------------------------- giấy phép ghi


def _permit_repr(v: Any) -> str:
    if isinstance(v, enum.Enum):
        v = v.value
    if isinstance(v, bool) or v is None:
        return repr(v)
    if isinstance(v, (int, float)):
        return repr(float(v))                    # 2 và 2.0 cùng một giấy phép
    if isinstance(v, (dict, list, tuple)):
        return canonical(_clean(v)).decode("utf-8")
    return repr(v)


def issue_permit(key: bytes, action_id: str, entity_key: str, field: Any, after: Any) -> str:
    msg = f"{action_id}|{entity_key}|{_str(field)}|{_permit_repr(after)}".encode("utf-8")
    return hmac.new(key, msg, hashlib.sha256).hexdigest()[:32]


def verify_permit(key: bytes, permit: Optional[str], action_id: str, entity_key: str, field: Any, after: Any) -> bool:
    if not key or not permit or not isinstance(permit, str):
        return False
    return hmac.compare_digest(permit.strip().lower(), issue_permit(key, action_id, entity_key, field, after))


# ----------------------------------------------------------------------------------------------- xuất làm sạch


def _scrub(v: Any) -> Any:
    if isinstance(v, dict):
        return {k: _scrub(x) for k, x in v.items() if str(k).lower() not in _SENSITIVE_KEYS}
    if isinstance(v, list):
        return [_scrub(x) for x in v]
    if isinstance(v, str):
        return _EMAIL_RE.sub("<email>", v)
    return v


def export_sanitized(lines: list[dict]) -> list[dict]:
    """Bản xuất cho knowledge-base: bỏ email/header/token/giấy phép, thu gọn hành động, giữ 16 ký tự đầu mã băm."""
    out: list[dict] = []
    for rec in lines:
        if "_corrupt" in rec:
            out.append({"event": "CORRUPT"})
            continue
        d = {k: v for k, v in rec.items() if k not in ("hash", "prev_hash", "action")}
        if isinstance(rec.get("hash"), str):
            d["hash_prefix"] = rec["hash"][:16]
        a = rec.get("action")
        if isinstance(a, dict):
            d["action"] = {k: a.get(k) for k in ("action_id", "rule_id", "entity_key", "field", "op", "before",
                                                 "after", "direction", "cell", "step_pct", "reason_vi", "state",
                                                 "cls", "tier", "parent_action_id") if k in a}
        out.append(_scrub(d))
    return out
