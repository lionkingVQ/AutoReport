"""ledger — sổ JSONL chỉ ghi thêm, chuỗi băm HMAC; MỌI trạng thái suy ra từ sổ. Chủ: config-ledger.

Hợp đồng: contract.md §4.2 + §3.4 (dòng sổ = types.LedgerLine / types.LEDGER_FIELDS).
Vị trí: product.audited_dir("uac-autopilot", "ledger", code=code) / "<YYYY-MM>.jsonl" (gitignore, máy chạy
không commit; bàn giao sang máy khác qua bản sao trên nhánh khoá chung — mirror_files / import_mirror). Khoá: config.load_secret_key("ledger"). Ghi: append + flush + fsync, khoá file độc quyền.
Chuỗi hỏng → LedgerError; người gọi KILL sản phẩm, không làm gì.

Chuỗi: seq bắt đầu từ 1, `prev_hash` dòng đầu = GENESIS_HASH, `hash = HMAC(khoá, prev_hash + canonical_json(dòng
bỏ "hash"))`; tháng mới nối hash cuối tháng trước. WAL: executor ghi INTENT (append + fsync) TRƯỚC bước ghi Google,
rồi ĐÚNG MỘT dòng kết thúc sau kết quả. Máy không giữ khoá sản phẩm / dry_run → NGƯỜI GỌI không append.

QUY ƯỚC DÒNG SỔ mà derive_state đọc (người ghi phải theo; trường không nói = để trống):
- Dòng gắn action (action_entry dựng sẵn): action_id, rule_id, class, tier, state (SAU sự kiện), field, before,
  after, …, detail.proposal {direction, review_date, diag_codes, quality_state, campaign_name, fraction,
  manual_text, is_increase, source}, detail.classification {reasons, overspend_pct_after, veto_minutes},
  detail.action {created_at, expires_at, veto_deadline}. State mới = trường `state` nếu có, không thì
  EVENT_TO_STATE[event]; NOTIFIED/VALIDATED/WATCH_RESULT/MEMORY_UPDATE/ALERT không đổi state.
- APPROVED/REJECTED/VETOED: approval {verb, by (handle), header_sha256, message_id_sha256, token_sha256?}.
  Mọi dòng có approval.token_sha256 → used_tokens; có approval.by hoặc actor `human:<handle>` →
  last_approver_activity. REJECTED → suppressed_until["<camp>|<rule>|<chiều>"] = ts + approval.reject_suppress_days.
- EXECUTED/ALREADY_APPLIED: readback {ok, value} → ChangeRecord bot (after = readback.value nếu có).
  Action con có parent_id EXECUTED → cha.rolled_back_by = con. ROLLED_BACK (trên cha) → bộ nhớ camp nhận
  reverted_values {field, value = after của cha, until = ts + anti_oscillation.avoid_reverted_days}.
- UNKNOWN/READBACK_MISMATCH → KILL tự động (tới khi có RESUME). KILL: detail {scope: <MÃ>|ALL, source, by};
  RESUME: xoá KILL.
- CONTROL_ACTIVATE: 4 mã băm ở trường gốc control_sha/policy_sha/engine_sha/approvers_sha.
- RUN_DONE: detail {day: YYYY-MM-DD, slot: RunSlot} (hoặc detail.key) → run_done "<day>/<slot>";
  detail.regimes {ô: CellRegime} (dòng bất kỳ) → regimes.
- HUMAN_EDIT: campaign_id, field (nếu là đòn bẩy), before, after, detail {lever: target_cpa|daily_budget|status|
  asset|ad_group|other, client_type, user_hash, outside_policy_band, actor_kind: human|google_auto} →
  ChangeRecord người + đóng băng G12 (cooldown_days.human_lever / human_other_lever / human_asset_tcpa) +
  HUMAN_OWNED nếu ngoài dải. HUMAN_OWNED: campaign_id + field. RELEASED: campaign_id (+ field, trống = mọi đòn).
- MANUAL_ORDER có google.outcome APPLIED/ALREADY_APPLIED → ChangeRecord người.
- RULE_DISABLED: campaign_id, rule_id, detail.until. Tự động: ≥ caps.rule_disable_human_reverts_30d lần
  REVERTED_BY_HUMAN cùng (camp, luật) trong 30 ngày tới `now` → tắt tới lần cuối + 30 ngày.
- MEMORY_UPDATE: campaign_id, detail {set: {trường CampaignMemory: giá trị}, append: {eps_samples|reverted_values:
  [...]}, rule_hit: {rule, keep}}.
- VALUE_FACTOR (phanh giá trị LTV/CAC, value_guard): detail {market, as_of, applied, k, inputs {r, prev_k, cv,
  stale_for_days, weeks_below}, …} — derive_state không đọc; value_guard.history đọc thẳng các dòng này (k lần trước,
  chuỗi tuần dưới ngưỡng, lần cuối có số hợp lệ) và replay_entry tính lại đúng k từ `inputs` + policy.
- NL_INTENT (thư trả lời câu tự nhiên đã đọc, autopilot_core.nl_intent): detail {message_id_sha256 (băm thư người
  — đánh dấu đã đọc), path, via (rules | llm), confidence, excerpt, model, prompt_sha, output_sha, intents,
  needs_confirm, needs_clarify, clarify_options, confirm_resolved?} — chữ thư CHỈ ở `excerpt` (câu gốc rút gọn ≤ 200
  ký tự, đã lọc email / số điện thoại / link / mã — DESIGN v5 N-f), không đổi state; lệnh dựng từ ý là các dòng
  APPROVED/REJECTED/… riêng (approval.via = syntax | rules | llm, kèm excerpt).
- NL_CONFIRM_PENDING (thư xin xác nhận "Trả lời 'đúng'" / thư HỎI LẠI lựa chọn đánh số đã gửi): detail {bot_msgid_sha256, thread_id, expires_at,
  intents, product_verbs, by, kill_since (khi có TIẾP TỤC)} — approvals.nl_records ràng buộc câu trả lời; chỉ người `by`
  xác nhận được; đóng khi NL_INTENT.confirm_resolved.
- NOTIFIED: detail {kind PROPOSAL|RECEIPT|DAILY|NL_ACK|WEEKLY_DIGEST…, thread_id, sent_id_sha256, bot_msgid_sha256
  (Message-ID đọc lại sau khi gửi), display_items [{n, action_id}] đúng thứ tự in, expires_at}.
- Mọi dòng: detail.frozen_until {"<camp>|<field>" | "<field>": ISO} → lever_frozen_until (lấy mốc xa nhất).

SỰ KIỆN MỚI (14/11/2026 — nhiều máy; types.LedgerEvent chưa có thì sổ vẫn nhận qua EXTRA_EVENTS; không đổi state):
- IMPORT (D4): mở đầu phần sổ NHẬP từ bản sao (mirror) của máy giữ khoá trước — detail {source (máy cũ: host, user,
  machine_id, handle), commit, claim_commit, files {đường dẫn: {sha256, lines}}, mode FRESH|CATCH_UP|DIVERGED,
  imported, skipped, hmac_verified, trust}. Các dòng sau nó là dòng gốc của máy cũ GHI LẠI bằng khoá máy này (giữ
  nguyên nội dung + ts từng sự kiện; seq/prev_hash/hash mới). Phiếu chờ duyệt của máy cũ → dòng EXPIRED (mã ký bằng
  khoá máy cũ hết hiệu lực; engine gửi lại phiếu mới nếu còn cần).
- ENGINE_UPDATE / POLICY_UPDATE (D5): mã kiểm toán đổi so với lần SELFCHECK_OK / kích hoạt gần nhất — detail
  {from, to, commit, …}. SELFCHECK_OK / SELFCHECK_FAIL: kết quả tự kiểm sau khi mã engine đổi — detail {engine_sha,
  policy_sha, …}. Đọc bằng audit_marks().
"""
from __future__ import annotations

import contextlib
import hmac
import json
import os
import re
import socket
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Mapping, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from autopilot_core import export as _CORE_EXPORT  # noqa: E402
from uac_autopilot import types as T  # noqa: E402

LOCK_TIMEOUT_S = 15.0
_APPEND_LOCK = ".append.lock"
_CHAIN_FIELDS = ("seq", "ts", "prev_hash", "hash")
_ENTRY_FIELDS = frozenset(T.LEDGER_FIELDS) - set(_CHAIN_FIELDS)
_RULE_DISABLE_WINDOW_DAYS = 30
_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
_PRE_EXEC_STATES = frozenset({T.ActionState.PROPOSED, T.ActionState.PENDING_VETO, T.ActionState.PENDING_APPROVAL,
                              T.ActionState.APPROVED, T.ActionState.INTENT, T.ActionState.UNKNOWN,
                              T.ActionState.READBACK_MISMATCH})
_APPLIED_EVENTS = frozenset({T.LedgerEvent.EXECUTED.value, T.LedgerEvent.ALREADY_APPLIED.value})
_NO_STATE_EVENTS = frozenset({"NOTIFIED", "VALIDATED", "WATCH_RESULT", "MEMORY_UPDATE", "ALERT", "RECONCILE",
                              "HUMAN_EDIT", "HUMAN_OWNED", "RELEASED", "RULE_DISABLED", "KILL", "RESUME",
                              "CONTROL_ACTIVATE", "RUN_START", "RUN_DONE", "VALUE_FACTOR",
                              "NL_INTENT", "NL_CONFIRM_PENDING"}
                             | {e.value for e in T.STRUCT_LEDGER_EVENTS})
_STRUCT_EVENTS = frozenset(e.value for e in T.STRUCT_LEDGER_EVENTS)
# Sự kiện cấp sản phẩm mới (nhiều máy, 14/11/2026) — sổ nhận dù types.LedgerEvent chưa khai (không đổi state action)
EXTRA_EVENTS = ("IMPORT", "ENGINE_UPDATE", "POLICY_UPDATE", "SELFCHECK_OK", "SELFCHECK_FAIL")
_NO_STATE_EVENTS = _NO_STATE_EVENTS | frozenset(EXTRA_EVENTS)
_TEST_EVENTS = frozenset(e.value for e in T.TEST_EVENTS)
# Trạng thái test còn "mở" (giữ chỗ tiền / chặn mở test khác) — TERMINAL của lõi (CLOSED / ABORTED / EXPIRED) là đóng;
# REQUESTED / PLANNED chưa có cam kết (chưa xác nhận).
_TEST_OPEN_STATES = ("CONFIRMED", "OPENING", "RUNNING", "EXTENDED", "JUDGED", "CLOSING")
TEST_COMMIT_LOOKBACK_DAYS = 30          # test đóng trong 30 ngày qua vẫn tính chi vào cam kết (§A.5.1 bước 6)


# =============================================================================== khoá file
class FileLock:
    """Khoá độc quyền liên tiến trình bằng một file khoá (Windows: msvcrt, POSIX: flock).

    `timeout=0` → không chờ: đang bị giữ thì ném LedgerError ngay."""

    def __init__(self, path: Path, *, timeout: float = LOCK_TIMEOUT_S, what: str = "sổ"):
        self.path = Path(path)
        self.timeout = timeout
        self.what = what
        self._fh = None

    def _try(self) -> bool:
        fh = self._fh
        try:
            if os.name == "nt":
                import msvcrt
                fh.seek(0)
                msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            return True
        except OSError:
            return False

    def acquire(self) -> "FileLock":
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._fh = open(self.path, "a+b")
        deadline = time.monotonic() + max(0.0, self.timeout)
        delay = 0.005
        while not self._try():
            if time.monotonic() >= deadline:
                self._fh.close()
                self._fh = None
                raise T.LedgerError(f"Không lấy được khoá {self.what} ({self.path.name}) — đang có tiến trình khác giữ")
            time.sleep(delay)
            delay = min(delay * 2, 0.1)
        return self

    def release(self) -> None:
        fh, self._fh = self._fh, None
        if fh is None:
            return
        try:
            if os.name == "nt":
                import msvcrt
                fh.seek(0)
                msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(fh.fileno(), fcntl.LOCK_UN)
        finally:
            fh.close()

    def __enter__(self) -> "FileLock":
        return self.acquire()

    def __exit__(self, *exc: Any) -> None:
        self.release()


# =============================================================================== chuỗi băm dùng chung
def _utc_iso(now: datetime) -> str:
    if not isinstance(now, datetime) or now.tzinfo is None:
        raise T.LedgerError("`now` phải là datetime có múi giờ")
    return now.astimezone(timezone.utc).isoformat(timespec="seconds")


def line_hash(line: Mapping[str, Any], key: bytes) -> str:
    body = {k: v for k, v in line.items() if k != "hash"}
    return T.hmac_hex(key, str(line.get("prev_hash") or "") + T.canonical_json(body))


def month_files(directory: Path) -> list[Path]:
    if not directory.is_dir():
        return []
    return sorted(p for p in directory.glob("*.jsonl") if T.MONTH_RE.match(p.stem))


def read_dir(directory: Path, months: Optional[Iterable[str]] = None) -> list[dict[str, Any]]:
    """Mọi dòng của các file tháng trong thư mục, theo thứ tự file rồi thứ tự dòng. Dòng hỏng → LedgerError."""
    want = set(months) if months is not None else None
    out: list[dict[str, Any]] = []
    for p in month_files(directory):
        if want is not None and p.stem not in want:
            continue
        with open(p, "r", encoding="utf-8") as f:
            for i, raw in enumerate(f, 1):
                s = raw.strip()
                if not s:
                    continue
                try:
                    obj = json.loads(s)
                except json.JSONDecodeError as e:
                    raise T.LedgerError(f"Dòng sổ hỏng {p.name}:{i}: {e}") from e
                if not isinstance(obj, dict):
                    raise T.LedgerError(f"Dòng sổ hỏng {p.name}:{i}: không phải object")
                out.append(obj)
    return out


def verify_lines(lines: list[Mapping[str, Any]], key: bytes) -> tuple[bool, Optional[int], str]:
    """Kiểm seq liên tục từ 1, prev_hash nối tiếp từ GENESIS, HMAC từng dòng."""
    prev, expect = T.GENESIS_HASH, 1
    for ln in lines:
        seq = ln.get("seq")
        if seq != expect:
            return False, seq if isinstance(seq, int) else expect, f"seq {seq!r} không liên tục (chờ {expect})"
        if ln.get("prev_hash") != prev:
            return False, seq, f"prev_hash của seq {seq} không nối với dòng trước"
        h = ln.get("hash")
        if not isinstance(h, str) or not hmac.compare_digest(h, line_hash(ln, key)):
            return False, seq, f"hash của seq {seq} sai (dòng bị sửa hoặc sai khoá)"
        prev, expect = h, expect + 1
    return True, None, ""


def chain_append(directory: Path, entries: list[Mapping[str, Any]], *, key: bytes, now: datetime,
                 guard: Optional[Callable[[list[dict[str, Any]]], bool]] = None,
                 field_order: Iterable[str] = T.LEDGER_FIELDS, what: str = "sổ") -> list[dict[str, Any]]:
    """Nối các dòng vào chuỗi dưới khoá file: kiểm dòng cuối (HMAC) rồi gán seq/ts/prev_hash/hash, ghi một lần,
    flush + fsync. `guard(mọi_dòng)` (tuỳ chọn) chạy DƯỚI KHOÁ trên toàn bộ sổ; trả False → không ghi gì, trả []."""
    if not key:
        raise T.LedgerError("Thiếu khoá HMAC — không ghi sổ")
    ts = _utc_iso(now)
    directory.mkdir(parents=True, exist_ok=True)
    with FileLock(directory / _APPEND_LOCK, what=what):
        files = month_files(directory)
        if guard is not None:
            all_lines = read_dir(directory)
            ok, bad, why = verify_lines(all_lines, key)
            if not ok:
                raise T.LedgerError(f"Chuỗi {what} hỏng ở seq {bad}: {why} — không ghi thêm")
            if not guard(all_lines):
                return []
            last = all_lines[-1] if all_lines else None
        else:
            last = None
            for p in reversed(files):
                tail = read_dir(directory, months=[p.stem])
                if tail:
                    last = tail[-1]
                    break
            if last is not None and not hmac.compare_digest(str(last.get("hash") or ""), line_hash(last, key)):
                raise T.LedgerError(f"Dòng cuối của {what} (seq {last.get('seq')}) sai hash — không ghi thêm")
        seq = int(last["seq"]) if last else 0
        prev = str(last["hash"]) if last else T.GENESIS_HASH
        month = ts[:7]
        if files and files[-1].stem > month:
            month = files[-1].stem              # đồng hồ lùi: giữ thứ tự chuỗi trong file mới nhất
        order = list(field_order)
        out: list[dict[str, Any]] = []
        for e in entries:
            seq += 1
            body = {"seq": seq, "ts": ts, "prev_hash": prev}
            body.update({k: v for k, v in e.items() if k not in _CHAIN_FIELDS})
            body = T.to_jsonable(body)
            ordered = {k: body[k] for k in order if k in body}
            ordered.update({k: v for k, v in body.items() if k not in ordered})
            try:
                ordered["hash"] = line_hash(ordered, key)
            except ValueError as ex:          # NaN/inf trong số
                raise T.LedgerError(f"Dòng {what} chứa số không hợp lệ: {ex}") from ex
            prev = ordered["hash"]
            out.append(ordered)
        data = "".join(json.dumps(x, ensure_ascii=False, allow_nan=False) + "\n" for x in out)
        with open(directory / f"{month}.jsonl", "a", encoding="utf-8", newline="\n") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        return out


# =============================================================================== đường dẫn
def _code(code: str) -> str:
    import registry
    norm = registry.product_code_shape(code) if code else None
    if not norm:
        raise T.LedgerError(f"Mã sản phẩm '{code}' sai dạng")
    return norm


def ledger_dir(code: str, ensure: bool = False) -> Path:
    import product
    try:
        return product.audited_dir(T.AUDIT_AREA, "ledger", code=_code(code), ensure=ensure)
    except T.LedgerError:
        raise
    except Exception as e:  # noqa: BLE001
        raise T.ConfigError(f"Không phân giải được thư mục sổ của {code}: {e}") from e


def ledger_file(code: str, month: str) -> Path:
    if not T.MONTH_RE.match(str(month)):
        raise T.LedgerError(f"Tháng `{month}` sai dạng YYYY-MM")
    return ledger_dir(code) / f"{month}.jsonl"


# =============================================================================== ghi
def _check_struct_detail(event: str, detail: Any, code: str) -> None:
    """STRUCT_CREATED: detail đủ structops.STRUCT_CREATED_FIELDS + network GG; TEST_*: detail theo testing.RECORDS.
    Sai → LedgerError (không ghi) — hợp đồng sổ I5 / §A.4 chốt ở U2."""
    from autopilot_core import structops as _S   # noqa: WPS433 — lõi dùng chung, không import engine
    from autopilot_core import testing as _TS     # noqa: WPS433
    if event == T.LedgerEvent.STRUCT_CREATED.value:
        errs = _S.validate_struct_record(detail)
        if not errs and isinstance(detail, Mapping) and detail.get("network") != "GG":
            errs = [f"network {detail.get('network')!r} — sổ UAC chỉ ghi bản ghi GG"]
    else:
        errs = _TS.validate_record(event, detail if isinstance(detail, Mapping) else {})
        tid = str((detail or {}).get("test_id") or "") if isinstance(detail, Mapping) else ""
        m = T.ACTION_ID_RE.match(tid.upper())
        if not errs and (m is None or m.group(1) != code):
            errs = [f"test_id {tid!r} không thuộc sản phẩm {code} (mã test của engine UAC có tiền tố GA-)"]
        if not errs and isinstance(detail, Mapping) and detail.get("product") not in (None, "", code):
            errs = [f"detail.product {detail.get('product')!r} khác sổ {code}"]
    if errs:
        raise T.LedgerError(f"Dòng {event} sai hợp đồng detail: " + "; ".join(errs[:5]))


def known_event(ev: Any) -> bool:
    """Sự kiện sổ hợp lệ: types.LedgerEvent hoặc EXTRA_EVENTS (nhiều máy)."""
    v = ev.value if isinstance(ev, T.LedgerEvent) else ev
    if isinstance(v, str) and v in EXTRA_EVENTS:
        return True
    try:
        T.LedgerEvent(v)
    except ValueError:
        return False
    return True


def _check_entry(code: str, entry: Mapping[str, Any]) -> dict[str, Any]:
    if not isinstance(entry, Mapping):
        raise T.LedgerError("Dòng sổ phải là dict")
    bad = sorted(set(entry) - _ENTRY_FIELDS)
    if bad:
        raise T.LedgerError(f"Dòng sổ có khoá lạ/không được tự gán: {bad}")
    ev = entry.get("event")
    if not known_event(ev):
        raise T.LedgerError(f"Sự kiện sổ lạ: {ev!r}")
    e = dict(entry)
    prod = e.get("product")
    if prod is None:
        e["product"] = code
    elif prod != code:
        raise T.LedgerError(f"Dòng sổ của sản phẩm {prod} không được ghi vào sổ {code}")
    if e.get("action_id") is not None and not T.ACTION_ID_RE.match(str(e["action_id"])):
        raise T.LedgerError(f"action_id `{e['action_id']}` sai dạng GA-<MÃ>-<YYYYMMDD>-<nn>")
    if e.get("action_id"):
        m = T.ACTION_ID_RE.match(str(e["action_id"]))
        if m.group(1) != code:
            raise T.LedgerError(f"action_id {e['action_id']} không thuộc sản phẩm {code}")
        if T.is_test_action_id(e["action_id"]):
            raise T.LedgerError(f"action_id {e['action_id']} nằm trong dải mã test {T.TEST_SEQ_MIN}–{T.TEST_SEQ_MAX} — "
                                "mã test ghi ở detail.test_id, không phải action_id")
    ev_s = ev.value if isinstance(ev, T.LedgerEvent) else str(ev)
    if ev_s in _STRUCT_EVENTS:
        _check_struct_detail(ev_s, e.get("detail"), code)
    payload = T.canonical_json({k: v for k, v in e.items() if k != "actor"})
    if _EMAIL_RE.search(payload):
        raise T.LedgerError("Dòng sổ chứa địa chỉ email — chỉ được ghi handle + sha256 header")
    return e


def append(code: str, entry: Mapping[str, Any], *, key: bytes, now: datetime) -> T.LedgerLine:
    """Gán seq, ts (UTC), prev_hash, hash = HMAC(key, prev_hash + canonical_json(dòng bỏ 'hash')); ghi một dòng.
    `entry` chỉ được chứa khoá trong types.LEDGER_FIELDS (khoá lạ → LedgerError)."""
    return append_many(code, [entry], key=key, now=now)[0]


class ActionIdTaken(T.LedgerError):
    """Mã action của một dòng PROPOSED đã có trên sổ (tiến trình khác vừa cấp từ cùng ảnh chụp sổ). Không ghi gì —
    người gọi đọc lại sổ, cấp mã mới rồi ghi lại."""

    def __init__(self, ids: Iterable[str]):
        self.ids = sorted(set(ids))
        super().__init__(f"Mã action đã có trên sổ: {', '.join(self.ids)} — đọc lại sổ rồi cấp mã mới")


def _event_value(e: Mapping[str, Any]) -> Any:
    ev = e.get("event")
    return ev.value if isinstance(ev, T.LedgerEvent) else ev


def append_many(code: str, entries: Iterable[Mapping[str, Any]], *, key: bytes, now: datetime) -> list[T.LedgerLine]:
    """Ghi nhiều dòng một lần. Dòng PROPOSED mang action_id đã có PROPOSED trên sổ → ActionIdTaken, không ghi dòng nào
    (kiểm DƯỚI khoá ghi: hai lượt chạy cùng phút không thể cùng cấp một mã — reducer sẽ đè đề xuất này lên lịch sử
    thực thi của đề xuất kia)."""
    code = _code(code)
    checked = [_check_entry(code, e) for e in entries]
    if not checked:
        return []
    proposed = [str(e["action_id"]) for e in checked
                if e.get("action_id") and _event_value(e) == T.LedgerEvent.PROPOSED.value]
    new_ids = set(proposed)
    if len(new_ids) != len(proposed):
        raise ActionIdTaken(x for x in new_ids if proposed.count(x) > 1)
    taken: list[str] = []
    guard = None
    if new_ids:
        def guard(all_lines: list[dict[str, Any]]) -> bool:
            taken.extend(str(ln.get("action_id")) for ln in all_lines
                         if ln.get("event") == T.LedgerEvent.PROPOSED.value and str(ln.get("action_id")) in new_ids)
            return not taken
    out = chain_append(ledger_dir(code, ensure=True), checked, key=key, now=now, guard=guard, what=f"sổ {code}")
    if taken:
        raise ActionIdTaken(taken)
    return out  # type: ignore[return-value]


# =============================================================================== đọc + kiểm
def read(code: str, *, months: Optional[Iterable[str]] = None) -> list[T.LedgerLine]:
    """Mọi dòng theo seq (mọi tháng nếu months=None)."""
    return read_dir(ledger_dir(code), months)  # type: ignore[return-value]


def read_consistent(code: str) -> list[T.LedgerLine]:
    """read() DƯỚI khoá ghi thêm của sổ — không bao giờ thấy dòng đang ghi dở của tiến trình khác (writer đọc sổ
    ngay trước lệnh ghi thật; đọc lệch do tranh chấp sẽ thành LEDGER_UNVERIFIED và dừng sản phẩm oan)."""
    directory = ledger_dir(code)
    if not directory.is_dir():
        return []
    with FileLock(directory / _APPEND_LOCK, what=f"sổ {_code(code)}"):
        return read_dir(directory)  # type: ignore[return-value]


def verify_chain(lines: list[T.LedgerLine], key: bytes) -> tuple[bool, Optional[int], str]:
    """(ok, seq hỏng đầu tiên, lý do). Sửa một dòng mà không có khoá → phải bắt được."""
    return verify_lines(lines, key)  # type: ignore[arg-type]


# =============================================================================== suy trạng thái
def _parse_ts(s: Any) -> Optional[datetime]:
    if not s:
        return None
    try:
        d = datetime.fromisoformat(str(s))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def _iso(d: datetime) -> str:
    return d.astimezone(timezone.utc).isoformat(timespec="seconds")


def _later(cur: Optional[str], new: Optional[str]) -> Optional[str]:
    a, b = _parse_ts(cur), _parse_ts(new)
    if b is None:
        return cur
    if a is None or b > a:
        return _iso(b)
    return cur


def _pget(policy: Optional[T.PolicyBundle], dotted: str) -> Any:
    return policy.get(dotted) if policy is not None else None


def _actor_handle(actor: Any) -> Optional[str]:
    s = str(actor or "")
    return s.split(":", 1)[1] if s.startswith("human:") else None


def _action_from_line(line: Mapping[str, Any]) -> T.Action:
    d = line.get("detail") or {}
    pd = dict(d.get("proposal") or {})
    fld = line.get("field")
    direction = pd.get("direction")
    if direction is None:
        direction = T.direction_of(fld, line.get("before"), line.get("after")).value if fld else T.Direction.NONE.value
    if not line.get("rule_id"):
        raise T.LedgerError(f"Dòng seq {line.get('seq')} gắn action {line.get('action_id')} mà thiếu rule_id")
    prop = T.proposal_from_dict({
        "product": line.get("product"), "customer_id": line.get("customer_id") or "",
        "campaign_id": line.get("campaign_id") or "", "app_id": line.get("app_id") or "", "cell": line.get("cell"),
        "rule_id": line.get("rule_id"), "field": fld, "before": line.get("before"), "after": line.get("after"),
        "step_pct": line.get("step_pct"), "direction": direction, "currency": line.get("currency") or "",
        "evidence": line.get("evidence") or {}, "expectation": line.get("expected"),
        "rollback_condition": line.get("revert_if"), "review_date": pd.get("review_date"),
        "diag_codes": pd.get("diag_codes") or [], "quality_state": pd.get("quality_state"),
        "campaign_name": pd.get("campaign_name") or "", "parent_id": line.get("parent_id"),
        "fraction": pd.get("fraction"), "manual_text": pd.get("manual_text") or "",
        "is_increase": bool(pd.get("is_increase", direction == T.Direction.UP.value)),
        "source": pd.get("source") or "policy"})
    cd = d.get("classification") or {}
    cls = T.Classification(T.ActionClass(line.get("class") or T.ActionClass.AUTO.value),
                           reasons=list(cd.get("reasons") or []), overspend_pct_after=cd.get("overspend_pct_after"),
                           veto_minutes=cd.get("veto_minutes"))
    ad = d.get("action") or {}
    return T.Action(
        action_id=str(line["action_id"]), proposal=prop, classification=cls,
        state=T.ActionState(line.get("state") or T.ActionState.PROPOSED.value), run_id=str(line.get("run_id") or ""),
        created_at=str(ad.get("created_at") or line.get("ts") or ""),
        guards=[T.guard_result_from_dict(g) for g in (line.get("guards") or [])],
        expires_at=ad.get("expires_at"), veto_deadline=ad.get("veto_deadline"),
        policy_sha=str(line.get("policy_sha") or ""), control_sha=str(line.get("control_sha") or ""))


def _new_state(line: Mapping[str, Any]) -> Optional[T.ActionState]:
    ev = str(line.get("event"))
    if ev in _NO_STATE_EVENTS:
        return None
    st = line.get("state")
    if st:
        return T.ActionState(st)
    try:
        return T.EVENT_TO_STATE.get(T.LedgerEvent(ev))
    except ValueError:
        return None


def kill_on_state(line: Mapping[str, Any]) -> Optional[str]:
    """Dòng action đưa action vào trạng thái dừng-sản-phẩm (T.KILL_ON_STATES: UNKNOWN / READBACK_MISMATCH) → tên
    trạng thái; không → None. Đúng luật derive_state dùng (writer gọi để không lệch engine khi dòng KILL tự động
    chưa kịp ghi)."""
    if not line.get("action_id"):
        return None
    try:
        ns = _new_state(line)
    except ValueError:
        return None
    return ns.value if ns is not None and ns in T.KILL_ON_STATES else None


def _memory(state: T.LedgerState, cid: str) -> T.CampaignMemory:
    if cid not in state.memory:
        state.memory[cid] = T.CampaignMemory(campaign_id=cid)
    return state.memory[cid]


def _freeze(state: T.LedgerState, cid: str, fld: str, until: datetime) -> None:
    k = f"{cid}|{fld}"
    state.lever_frozen_until[k] = _later(state.lever_frozen_until.get(k), _iso(until)) or _iso(until)


def _apply_human_edit(state: T.LedgerState, line: Mapping[str, Any], ts: datetime,
                      policy: Optional[T.PolicyBundle]) -> None:
    d = line.get("detail") or {}
    cid = str(line.get("campaign_id") or "")
    lever = str(d.get("lever") or line.get("field") or "other")
    fields = [f.value for f in T.Field]
    if lever in fields:
        state.changes.append(T.ChangeRecord(
            ts=str(line.get("ts")), campaign_id=cid, field=T.Field(lever), before=line.get("before"),
            after=line.get("after"), actor_kind=str(d.get("actor_kind") or "human"),
            rule_id=line.get("rule_id"), action_id=line.get("action_id"), is_rollback=False))
        own, other = _pget(policy, "cooldown_days.human_lever"), _pget(policy, "cooldown_days.human_other_lever")
        if own is not None:
            _freeze(state, cid, lever, ts + timedelta(days=float(own)))
        if other is not None:
            for f in fields:
                if f != lever:
                    _freeze(state, cid, f, ts + timedelta(days=float(other)))
        if d.get("outside_policy_band"):
            state.human_owned.setdefault(f"{cid}|{lever}", str(line.get("ts")))
    elif lever in ("asset", "ad_group"):
        # người (không phải tự động hoá Google) sửa ad/asset → nhớ mốc: lệnh thay chữ máy làm TRƯỚC mốc này không bị
        # hoàn theo kết quả chấm (phản biện v2 E — "người sửa ad → không hoàn")
        if lever == "asset" and str(d.get("actor_kind") or "human") == "human" and cid:
            when = str(d.get("ts") or line.get("ts") or "")
            if when:
                state.human_ad_edits[cid] = _later(state.human_ad_edits.get(cid), when) or when
        days = _pget(policy, "cooldown_days.human_asset_tcpa")
        if days is not None:
            _freeze(state, cid, T.Field.TARGET_CPA.value, ts + timedelta(days=float(days)))
        # người sửa asset/ad → máy không thay chữ camp đó trong text_swap.human_quiet_days ngày (SPEC v2 §E)
        quiet = _pget(policy, "text_swap.human_quiet_days")
        if quiet is not None:
            _freeze(state, cid, T.Field.TEXT_ASSETS.value, ts + timedelta(days=float(quiet)))


def _apply_memory_update(state: T.LedgerState, line: Mapping[str, Any]) -> None:
    cid = str(line.get("campaign_id") or "")
    if not cid:
        return
    mem = _memory(state, cid)
    d = line.get("detail") or {}
    names = {f for f in T.CampaignMemory.__dataclass_fields__ if f != "campaign_id"}
    for k, v in (d.get("set") or {}).items():
        if k in names:
            setattr(mem, k, v)
    for k, v in (d.get("append") or {}).items():
        if k in ("eps_samples", "reverted_values") and isinstance(v, list):
            getattr(mem, k).extend(v)
    rh = d.get("rule_hit")
    if isinstance(rh, Mapping) and rh.get("rule"):
        slot = mem.rule_hits.setdefault(str(rh["rule"]), {"n": 0, "keep": 0})
        slot["n"] += 1
        slot["keep"] += 1 if rh.get("keep") else 0


def derive_state(code: str, lines: list[T.LedgerLine], *, now: datetime,
                 policy: Optional[T.PolicyBundle] = None) -> T.LedgerState:
    """Dựng LedgerState: actions (state cuối theo EVENT_TO_STATE / trường `state`), changes, kill, activation,
    run_done, human_owned, lever_frozen_until, rule_disabled_until, suppressed_until, memory, regimes,
    last_approver_activity, used_tokens. Tất định: cùng dòng + cùng now + cùng policy → cùng state (replay).
    Khoảng thời gian đóng băng/khoá cần `policy`; policy=None chỉ dùng mốc ghi sẵn trong dòng sổ."""
    code = _code(code)
    st = T.LedgerState(product=code)
    human_reverts: dict[str, list[datetime]] = {}
    for line in lines:
        ev = str(line.get("event") or "")
        ts_s = str(line.get("ts") or "")
        ts = _parse_ts(ts_s)
        if ts is None:
            raise T.LedgerError(f"Dòng seq {line.get('seq')} thiếu/sai ts")
        st.last_seq = int(line.get("seq") or st.last_seq)
        st.last_hash = str(line.get("hash") or st.last_hash)
        d = line.get("detail") or {}
        appr = line.get("approval") or {}
        cid = str(line.get("campaign_id") or "")
        aid = line.get("action_id")

        # ---- người duyệt, mã đã dùng
        if isinstance(appr, Mapping):
            if appr.get("token_sha256"):
                st.used_tokens.add(str(appr["token_sha256"]))
            if appr.get("by"):
                st.last_approver_activity = _later(st.last_approver_activity, ts_s)
        if _actor_handle(line.get("actor")):
            st.last_approver_activity = _later(st.last_approver_activity, ts_s)

        # ---- đổi khung + test (SPEC v3): sổ đăng ký thực thể máy tạo + dòng TEST_* — không đổi state action
        if ev in _STRUCT_EVENTS:
            if ev == T.LedgerEvent.STRUCT_CREATED.value and isinstance(d, Mapping):
                st.struct_created.append({**dict(d), "_ts": ts_s, "_seq": line.get("seq")})
            elif ev in _TEST_EVENTS:
                st.test_lines.append({"event": ev, "ts": ts_s, "seq": line.get("seq"),
                                      "detail": dict(d) if isinstance(d, Mapping) else {}})
            aid = None

        # ---- action
        if aid:
            act = st.actions.get(aid)
            if act is None or ev in ("PROPOSED", "CLASSIFIED"):
                fresh = _action_from_line(line)
                if act is not None:
                    fresh.approvals, fresh.watch = act.approvals, act.watch
                    fresh.executed_at, fresh.executed_after = act.executed_at, act.executed_after
                    fresh.rolled_back_by, fresh.created_at = act.rolled_back_by, act.created_at
                act = st.actions[aid] = fresh
            ns = _new_state(line)
            if ns is not None:
                act.state = ns
            if line.get("guards"):
                act.guards = [T.guard_result_from_dict(g) for g in line["guards"]]
            ad = d.get("action") or {}
            for k in ("expires_at", "veto_deadline"):
                if ad.get(k):
                    setattr(act, k, ad[k])
            if ev in ("APPROVED", "REJECTED", "VETOED") and isinstance(appr, Mapping) and appr.get("by"):
                verb = appr.get("verb") or {"APPROVED": "DUYET", "REJECTED": "TUCHOI", "VETOED": "VETO"}[ev]
                act.approvals.append(T.ApprovalRecord(
                    verb=T.ApprovalVerb(verb), by_handle=str(appr["by"]), at=ts_s,
                    header_sha256=str(appr.get("header_sha256") or ""),
                    message_id_sha256=str(appr.get("message_id_sha256") or ""), reason=str(line.get("note") or "")))
            if ev == "REJECTED":
                days = _pget(policy, "approval.reject_suppress_days")
                key = f"{act.proposal.campaign_id}|{act.proposal.rule_id.value}|{act.proposal.direction.value}"
                until = d.get("suppress_until") or (_iso(ts + timedelta(days=float(days))) if days is not None else None)
                if until:
                    st.suppressed_until[key] = _later(st.suppressed_until.get(key), until) or until
            if ev in _APPLIED_EVENTS:
                rb = line.get("readback") or {}
                after = rb.get("value") if isinstance(rb, Mapping) and rb.get("value") is not None else line.get("after")
                act.executed_at, act.executed_after = ts_s, after
                if act.proposal.field is not None:
                    st.changes.append(T.ChangeRecord(
                        ts=ts_s, campaign_id=act.proposal.campaign_id, field=act.proposal.field,
                        before=line.get("before", act.proposal.before), after=after, actor_kind="bot",
                        rule_id=act.proposal.rule_id.value, action_id=aid,
                        is_rollback=act.proposal.rule_id in T.ROLLBACK_RULES or bool(act.proposal.parent_id)))
                par = st.actions.get(act.proposal.parent_id or "")
                if par is not None and act.proposal.rule_id in T.ROLLBACK_RULES:
                    par.rolled_back_by = aid
            if ev == "ROLLED_BACK":
                if d.get("by"):
                    act.rolled_back_by = str(d["by"])
                days = _pget(policy, "anti_oscillation.avoid_reverted_days")
                until = d.get("until") or (_iso(ts + timedelta(days=float(days))) if days is not None else None)
                if act.proposal.field is not None and until:
                    _memory(st, act.proposal.campaign_id).reverted_values.append(
                        {"field": act.proposal.field.value, "value": act.proposal.after, "until": until})
            if ev == "REVERTED_BY_HUMAN":
                human_reverts.setdefault(f"{act.proposal.campaign_id}|{act.proposal.rule_id.value}", []).append(ts)
            if ev == "WATCH_RESULT":
                act.watch.append({"ts": ts_s, **{k: v for k, v in d.items()}})
            if ns in T.KILL_ON_STATES:
                st.kill = T.KillState(True, code, ts_s, "auto",
                                      f"action {aid} ở trạng thái {ns.value} — dừng sản phẩm tới khi đối soát", "ledger")

        # ---- sự kiện cấp sản phẩm
        if ev == "KILL":
            st.kill = T.KillState(True, str(d.get("scope") or code), ts_s,
                                  str(d.get("by") or _actor_handle(line.get("actor")) or line.get("actor") or "auto"),
                                  str(line.get("note") or d.get("reason") or ""), str(d.get("source") or "ledger"))
        elif ev == "RESUME":
            st.kill = T.KillState()
        elif ev == "CONTROL_ACTIVATE":
            st.activation = {h: str(line.get(h) or "") for h in ("control_sha", "policy_sha", "engine_sha",
                                                                 "approvers_sha")}
            if d.get("commit"):   # commit worktree lúc kích hoạt — chỉ thông tin (G05 không còn đối chiếu, D5)
                st.activation["commit"] = str(d["commit"])
            st.activated_at = ts_s
            st.activated_by = str((appr or {}).get("by") or _actor_handle(line.get("actor")) or line.get("actor") or "")
        elif ev == "RUN_DONE":
            k = d.get("key") or (f"{d.get('day')}/{d.get('slot')}" if d.get("day") and d.get("slot") else None)
            if k:
                st.run_done.add(str(k))
        elif ev == "HUMAN_EDIT":
            _apply_human_edit(st, line, ts, policy)
        elif ev == "HUMAN_OWNED" and cid and line.get("field"):
            st.human_owned.setdefault(f"{cid}|{line['field']}", ts_s)
        elif ev == "RELEASED" and cid:
            fl = line.get("field")
            for k in [k for k in st.human_owned if k.startswith(f"{cid}|") and (not fl or k == f"{cid}|{fl}")]:
                del st.human_owned[k]
        elif ev == "RULE_DISABLED" and cid and line.get("rule_id") and d.get("until"):
            k = f"{cid}|{line['rule_id']}"
            st.rule_disabled_until[k] = _later(st.rule_disabled_until.get(k), d["until"]) or str(d["until"])
        elif ev == "MEMORY_UPDATE":
            _apply_memory_update(st, line)
        elif ev == "MANUAL_ORDER" and cid and line.get("field") in {f.value for f in T.Field}:
            g = line.get("google") or {}
            if isinstance(g, Mapping) and g.get("outcome") in ("APPLIED", "ALREADY_APPLIED"):
                rb = line.get("readback") or {}
                st.changes.append(T.ChangeRecord(
                    ts=ts_s, campaign_id=cid, field=T.Field(line["field"]), before=line.get("before"),
                    after=rb.get("value") if isinstance(rb, Mapping) and rb.get("value") is not None else line.get("after"),
                    actor_kind="human", rule_id=T.RuleId.MANUAL_ORDER.value, action_id=aid, is_rollback=False))

        # ---- trường chung
        for k, v in (d.get("frozen_until") or {}).items():
            kk = k if "|" in k else f"{cid}|{k}"
            st.lever_frozen_until[kk] = _later(st.lever_frozen_until.get(kk), v) or str(v)
        if isinstance(d.get("regimes"), Mapping):
            for cell, rg in d["regimes"].items():
                st.regimes[str(cell)] = T.CellRegime(rg)

    # tắt luật sau N lần người sửa ngược trong 30 ngày (tính tới `now`)
    n_max = _pget(policy, "caps.rule_disable_human_reverts_30d")
    if n_max:
        lo = now - timedelta(days=_RULE_DISABLE_WINDOW_DAYS)
        for k, tss in sorted(human_reverts.items()):
            recent = [t for t in tss if lo <= t <= now]
            if len(recent) >= int(n_max):
                until = _iso(max(recent) + timedelta(days=_RULE_DISABLE_WINDOW_DAYS))
                st.rule_disabled_until[k] = _later(st.rule_disabled_until.get(k), until) or until
    return st


def load_state(code: str, *, key: bytes, now: datetime, policy: Optional[T.PolicyBundle] = None) -> T.LedgerState:
    """read + verify_chain + derive_state. Chuỗi hỏng → state.chain_ok=False, state.kill.active=True (dựng từ phần
    đầu còn nguyên để báo cáo vẫn đọc được)."""
    code = _code(code)
    try:
        lines = read(code)
    except T.LedgerError as e:
        st = T.LedgerState(product=code, chain_ok=False)
        st.kill = T.KillState(True, code, _iso(now), "auto", f"Không đọc được sổ: {e}", "ledger")
        return st
    ok, bad, why = verify_chain(lines, key)
    good = lines if ok else [ln for ln in lines if isinstance(ln.get("seq"), int) and ln["seq"] < (bad or 1)]
    try:
        st = derive_state(code, good, now=now, policy=policy)
    except (T.LedgerError, ValueError, KeyError, TypeError) as e:
        st = T.LedgerState(product=code)
        ok, why = False, f"không dựng được trạng thái: {e}"
    if not ok:
        st.chain_ok = False
        st.kill = T.KillState(True, code, _iso(now), "auto",
                              f"Chuỗi sổ hỏng{f' ở seq {bad}' if bad else ''}: {why} — dừng sản phẩm, không làm gì",
                              "ledger")
    return st


# =============================================================================== truy vấn trên state
def next_action_id(code: str, day: date, state: T.LedgerState, *, taken: Iterable[str] = ()) -> str:
    """GA-<MÃ>-<YYYYMMDD>-<nn>, nn = (lớn nhất trong ngày đó) + 1, 2 chữ số tới 99 rồi 3–4 chữ số.
    `taken` = mã đã cấp trong lượt hiện tại mà chưa ghi sổ (tránh trùng khi cấp nhiều mã một lượt)."""
    code = _code(code)
    prefix = f"GA-{code}-{day:%Y%m%d}-"
    best = 0
    for aid in list(state.actions) + list(taken):
        m = T.ACTION_ID_RE.match(str(aid))
        if m and str(aid).startswith(prefix) and not T.is_test_action_id(aid):
            best = max(best, int(m.group(3)))
    n = best + 1
    # dải 9000–9999 dành cho mã test (SPEC v3 §D.1) — bộ cấp action id thường không bao giờ phát số trong dải đó
    if n >= T.TEST_SEQ_MIN:
        raise T.LedgerError(f"Hết số action trong ngày {day} cho {code} (số ≥ {T.TEST_SEQ_MIN} dành cho mã test)")
    return f"{prefix}{n:02d}"


# =============================================================================== đổi khung + test (SPEC v3)
def registered_campaigns(state: T.LedgerState) -> dict[str, dict[str, Any]]:
    """campaign_id → bản ghi STRUCT_CREATED mới nhất của camp do MÁY tạo (lệnh nhân bản / tạo camp). Camp chứa của
    lệnh tạo ad group KHÔNG vào đây (camp người tạo không thành "của máy"). Chỉ bản ghi đúng hợp đồng."""
    from autopilot_core import structops as _S   # noqa: WPS433
    out: dict[str, dict[str, Any]] = {}
    for rec in state.struct_created or []:
        if rec.get("kind") in _S.CAMPAIGN_KINDS and not _S.validate_struct_record(
                {k: v for k, v in rec.items() if not str(k).startswith("_")}):
            out[str(rec["campaign_id"])] = rec
    return out


def _d10(v: Any) -> Optional[date]:
    try:
        return date.fromisoformat(str(v or "")[:10])
    except ValueError:
        return None


def _test_entities(state: T.LedgerState, test_id: str) -> tuple[list[str], list[str], list[dict[str, Any]]]:
    """(camp test, ad group test, bản ghi STRUCT_CREATED) của test_id — thực thể máy tạo mang test_id đó."""
    camps: list[str] = []
    ags: list[str] = []
    recs: list[dict[str, Any]] = []
    for rec in state.struct_created or []:
        if str(rec.get("test_id") or "").upper() != test_id or rec.get("purpose") != "test":
            continue
        recs.append(rec)
        if rec.get("kind") in ("campaign_clone", "campaign_create"):
            camps.append(str(rec.get("campaign_id")))
        else:
            ags.extend(str(x) for x in rec.get("ad_group_ids") or [])
    return camps, ags, recs


def _paused_on(state: T.LedgerState, camps: Iterable[str], ags: Iterable[str]) -> Optional[date]:
    """Ngày sớm nhất có lệnh ghi THÀNH CÔNG tạm dừng thực thể test (định nghĩa "đóng" như writer, §A.5.1 bước 6)."""
    cs, gs = set(camps), set(ags)
    best: Optional[date] = None
    for a in state.actions.values():
        if a.state not in T.APPLIED_STATES or not a.executed_at:
            continue
        f, after = a.proposal.field, a.proposal.after
        hit = (f is T.Field.STATUS and a.proposal.campaign_id in cs and str(after or "").upper() == "PAUSED") or (
            f is T.Field.AD_GROUP_STATUS and isinstance(after, Mapping) and str(after.get("ad_group_id")) in gs
            and str(after.get("status") or "").upper() == "PAUSED")
        if hit:
            d = _d10(a.executed_at)
            if d is not None and (best is None or d < best):
                best = d
    return best


def test_records(state: T.LedgerState, *, now: datetime) -> list[dict[str, Any]]:
    """Mọi test trên sổ, mỗi test một bản tóm tắt tất định: {test_id, state (testing.test_state), cell, market,
    network, split, kind (campaign | ad_group), daily_budget, test_budget_total, start, end_date, closed_on,
    campaign_ids, ad_group_ids, plan_sha256, open}. `open` = trạng thái mở (CONFIRMED … CLOSING), chưa có lệnh tạm
    dừng thành công trên thực thể test, và end_date (nếu có) chưa qua."""
    from autopilot_core import testing as _TS   # noqa: WPS433
    lines = list(state.test_lines or [])
    ids: list[str] = []
    for ln in lines:
        tid = str((ln.get("detail") or {}).get("test_id") or "").upper()
        if tid and tid not in ids:
            ids.append(tid)
    today = now.astimezone(timezone.utc).date() if now.tzinfo else now.date()
    out = []
    for tid in ids:
        mine = [ln for ln in lines if str((ln.get("detail") or {}).get("test_id") or "").upper() == tid]
        stt = _TS.test_state(mine, tid, now=now)
        req = next((ln["detail"] for ln in mine if ln["event"] == "TEST_REQUEST"), {}) or {}
        plan_ln = [ln["detail"] for ln in mine if ln["event"] == "TEST_PLAN"]
        plan = (plan_ln[-1].get("plan") if plan_ln and isinstance(plan_ln[-1].get("plan"), Mapping) else {}) or {}
        opn = [ln for ln in mine if ln["event"] == "TEST_OPEN"]
        od = opn[-1]["detail"] if opn else {}
        camps, ags, _recs = _test_entities(state, tid)
        split = str(od.get("split") or plan.get("split") or "")
        end = _d10(od.get("end_date") or plan.get("end_date"))
        start = _d10(opn[0]["ts"]) if opn else None
        closed_on = _paused_on(state, camps, ags)
        is_open = stt in _TEST_OPEN_STATES and closed_on is None and (end is None or end > today)
        out.append({"test_id": tid, "state": stt, "cell": plan.get("cell") or req.get("cell"),
                    "market": plan.get("market") or req.get("market"), "network": req.get("network") or "GG",
                    "split": split, "kind": "campaign" if split == "CAMP" else "ad_group",
                    "daily_budget": plan.get("budget_daily"), "test_budget_total": plan.get("budget_total"),
                    "start": start.isoformat() if start else None, "end_date": end.isoformat() if end else None,
                    "closed_on": closed_on.isoformat() if closed_on else None, "campaign_ids": camps,
                    "ad_group_ids": ags, "plan_sha256": (plan_ln[-1].get("plan_sha256") if plan_ln else None),
                    "open": is_open})
    return out


def open_tests(state: T.LedgerState, *, now: datetime, cell: Optional[str] = None) -> list[dict[str, Any]]:
    """Test còn mở (định nghĩa "đóng" như writer, §A.5.1 bước 6: có lệnh tạm dừng thành công trên thực thể test,
    hoặc end_date đã qua, hoặc trạng thái kết thúc). `cell` = chỉ test của ô cha đó."""
    return [t for t in test_records(state, now=now) if t["open"] and (cell is None or t["cell"] == cell)]


def tests_for_commitment(state: T.LedgerState, *, now: datetime, cell: Optional[str] = None) -> list[dict[str, Any]]:
    """Đầu vào của autopilot_core.structops.test_commitment (G29 dùng cùng hàm với writer): test đã mở thực thể
    (có TEST_OPEN) còn mở, hoặc đã đóng trong TEST_COMMIT_LOOKBACK_DAYS ngày. Mỗi mục {id, kind, daily_budget,
    test_budget_total, start, end_date, closed_on}. Thiếu số (ngân sách / ngày) → giữ nguyên None để hàm lõi ném
    ValueError (đọc lỗi = từ chối), không đoán."""
    today = now.astimezone(timezone.utc).date() if now.tzinfo else now.date()
    out = []
    for t in test_records(state, now=now):
        if cell is not None and t["cell"] != cell:
            continue
        if t["start"] is None:
            continue                                   # chưa mở thực thể: phiếu chưa cam kết tiền
        closed = t["closed_on"] or (t["end_date"] if t["end_date"] and _d10(t["end_date"]) <= today else None)
        if not t["open"] and t["state"] in ("ABORTED", "EXPIRED", "CLOSED") and closed is None:
            closed = t["start"]
        if closed and _d10(closed) < today - timedelta(days=TEST_COMMIT_LOOKBACK_DAYS):
            continue
        out.append({"id": t["test_id"], "kind": t["kind"], "daily_budget": t["daily_budget"],
                    "test_budget_total": t["test_budget_total"], "start": t["start"], "end_date": t["end_date"],
                    "closed_on": t["closed_on"]})
    return out


def pending_actions(state: T.LedgerState) -> list[T.Action]:
    """Action chưa tới trạng thái kết thúc trước-thực-thi (đề xuất, chờ, đã duyệt, đang ghi, chưa rõ)."""
    return [a for _, a in sorted(state.actions.items()) if a.state in _PRE_EXEC_STATES]


def changes_for(state: T.LedgerState, campaign_id: str, field_: "T.Field | str", *, since: Optional[datetime] = None,
                until: Optional[datetime] = None, actor_kinds: Optional[Iterable[str]] = None) -> list[T.ChangeRecord]:
    f = T.Field(field_)
    kinds = set(actor_kinds) if actor_kinds is not None else None
    out = []
    for c in state.changes:
        if c.campaign_id != str(campaign_id) or c.field is not f:
            continue
        t = _parse_ts(c.ts)
        if (since and t < since) or (until and t > until):
            continue
        if kinds is not None and c.actor_kind not in kinds:
            continue
        out.append(c)
    return out


def last_value(state: T.LedgerState, campaign_id: str, field_: "T.Field | str") -> Any:
    ch = changes_for(state, campaign_id, field_)
    return ch[-1].after if ch else None


def last_change_at(state: T.LedgerState, campaign_id: str, field_: "T.Field | str", *,
                   actor_kinds: Optional[Iterable[str]] = ("bot",)) -> Optional[datetime]:
    ch = changes_for(state, campaign_id, field_, actor_kinds=actor_kinds)
    return _parse_ts(ch[-1].ts) if ch else None


def cumulative_ratio(state: T.LedgerState, campaign_id: str, field_: "T.Field | str", *, since: datetime,
                     until: Optional[datetime] = None, actor_kinds: Iterable[str] = ("bot",),
                     classes: Optional[Iterable["T.ActionClass | str"]] = None) -> float:
    """Tích các tỉ số after/before của các lần đổi tiền trong cửa sổ (1.0 = không đổi). Dùng cho trần luỹ kế
    28 ngày (G14): tCPA ±% = (tỉ số − 1) × 100; ngân sách × = tỉ số. `classes` lọc theo lớp của action (AUTO…)."""
    f = T.Field(field_)
    if f is T.Field.STATUS:
        raise T.LedgerError("status không có luỹ kế")
    want = {T.ActionClass(c) for c in classes} if classes is not None else None
    r = 1.0
    for c in changes_for(state, campaign_id, f, since=since, until=until, actor_kinds=actor_kinds):
        if want is not None:
            a = state.actions.get(c.action_id or "")
            if a is None or a.classification.action_class not in want:
                continue
        try:
            b, a2 = float(c.before), float(c.after)
        except (TypeError, ValueError):
            continue
        if b > 0:
            r *= a2 / b
    return r


def direction_reversals(state: T.LedgerState, campaign_id: str, field_: "T.Field | str", *, since: datetime,
                        actor_kinds: Iterable[str] = ("bot",)) -> int:
    """Số lần đổi NGƯỢC chiều với lần đổi trước trên cùng trường trong cửa sổ (G25 chống dao động)."""
    dirs = [T.direction_of(c.field, c.before, c.after) for c in
            changes_for(state, campaign_id, field_, since=since, actor_kinds=actor_kinds)]
    dirs = [d for d in dirs if d is not T.Direction.NONE]
    return sum(1 for a, b in zip(dirs, dirs[1:]) if a is not b)


def count_changes(state: T.LedgerState, campaign_id: str, field_: "T.Field | str", *, since: datetime,
                  actor_kinds: Iterable[str] = ("bot",)) -> int:
    """Số lần đổi (kể cả hoàn) trong cửa sổ — vd ≤ 2 lần đổi tCPA/camp/14 ngày."""
    return len(changes_for(state, campaign_id, field_, since=since, actor_kinds=actor_kinds))


def cooldown_until(state: T.LedgerState, campaign_id: str, field_: "T.Field | str", policy: T.PolicyBundle, *,
                   low_volume: bool = False) -> Optional[datetime]:
    """Mốc hết cooldown theo LẦN ĐỔI CỦA BOT gần nhất: tCPA cooldown_days.tcpa (tcpa_low_volume nếu low_volume),
    ngân sách cooldown_days.budget, sau hoàn ≥ cooldown_days.after_rollback. Điều kiện "đủ 100 conversion" do
    người gọi kiểm trên dữ liệu (không có trong sổ). None = không có lần đổi nào."""
    f = T.Field(field_)
    ch = changes_for(state, campaign_id, f, actor_kinds=("bot",))
    if not ch:
        return None
    last = ch[-1]
    t = _parse_ts(last.ts)
    if f is T.Field.TARGET_CPA:
        days = policy.get("cooldown_days.tcpa_low_volume" if low_volume else "cooldown_days.tcpa")
    elif f is T.Field.DAILY_BUDGET:
        days = policy.get("cooldown_days.budget")
    else:
        days = 0
    if days is None:
        raise T.ConfigError(f"policy thiếu cooldown cho {f.value}")
    until = t + timedelta(days=float(days))
    if last.is_rollback:
        ar = policy.get("cooldown_days.after_rollback")
        if ar is None:
            raise T.ConfigError("policy thiếu cooldown_days.after_rollback")
        until = max(until, t + timedelta(days=float(ar)))
    return until


def changes_on_day(state: T.LedgerState, day: date, *, tz: str, actor_kinds: Iterable[str] = ("bot",)) -> dict[str, int]:
    """Số lần đổi theo camp trong một ngày (múi giờ tài khoản) — G16 cấp camp/sản phẩm."""
    from zoneinfo import ZoneInfo
    z = ZoneInfo(tz)
    kinds = set(actor_kinds)
    out: dict[str, int] = {}
    for c in state.changes:
        t = _parse_ts(c.ts)
        if c.actor_kind in kinds and t is not None and t.astimezone(z).date() == day:
            out[c.campaign_id] = out.get(c.campaign_id, 0) + 1
    return out


# =============================================================================== dựng dòng
def action_entry(event: T.LedgerEvent, action: T.Action, run: T.RunContext, hashes: Mapping[str, str], *,
                 actor: str, **extra: Any) -> dict[str, Any]:
    """Dựng dict dòng sổ từ Action (event, action_id, parent_id, customer/campaign/app/cell, rule_id, class, tier,
    state, field, before, after, step_pct, currency, evidence, expected, revert_if, guards…) + extra.
    `extra` chỉ nhận khoá của LEDGER_FIELDS (vd approval, google, readback, note, state); `detail` được GỘP."""
    p = action.proposal
    ev = T.LedgerEvent(event)
    # state SAU sự kiện: sự kiện có state đích cố định thắng action.state (người gọi có thể chưa cập nhật);
    # PROPOSED/CLASSIFIED và sự kiện không đổi state giữ action.state; `state=` trong extra thắng tất cả.
    after_state = T.EVENT_TO_STATE.get(ev) if ev not in (T.LedgerEvent.PROPOSED,) else None
    after_state = after_state or T.ActionState(action.state)
    e: dict[str, Any] = {
        "event": ev.value, "run_id": run.run_id, "action_id": action.action_id, "parent_id": p.parent_id,
        "product": p.product, "customer_id": p.customer_id, "campaign_id": p.campaign_id, "app_id": p.app_id,
        "cell": p.cell, "rule_id": T.RuleId(p.rule_id).value,
        "policy_sha": hashes.get("policy_sha", action.policy_sha or ""),
        "control_sha": hashes.get("control_sha", action.control_sha or ""),
        "engine_sha": hashes.get("engine_sha", ""), "approvers_sha": hashes.get("approvers_sha", ""),
        "class": T.ActionClass(action.classification.action_class).value,
        "tier": action.tier.value if action.tier else None, "state": after_state.value,
        "field": p.field.value if p.field is not None else None, "before": p.before, "after": p.after,
        "step_pct": p.step_pct, "currency": p.currency, "evidence": T.to_jsonable(p.evidence or {}),
        "expected": T.to_jsonable(p.expectation) if p.expectation else None,
        "revert_if": T.to_jsonable(p.rollback_condition) if p.rollback_condition else None,
        "actor": actor, "guards": [T.to_jsonable(g) for g in action.guards], "note": "",
        "detail": {
            "proposal": {"direction": T.Direction(p.direction).value, "review_date": p.review_date,
                         "diag_codes": [T.DiagCode(x).value for x in p.diag_codes],
                         "quality_state": p.quality_state.value if p.quality_state else None,
                         "campaign_name": p.campaign_name, "fraction": p.fraction, "manual_text": p.manual_text,
                         "is_increase": bool(p.is_increase), "source": p.source},
            "classification": {"reasons": list(action.classification.reasons),
                               "overspend_pct_after": action.classification.overspend_pct_after,
                               "veto_minutes": action.classification.veto_minutes},
            "action": {"created_at": action.created_at, "expires_at": action.expires_at,
                       "veto_deadline": action.veto_deadline},
        },
    }
    for k, v in extra.items():
        if k not in _ENTRY_FIELDS:
            raise T.LedgerError(f"action_entry: khoá lạ `{k}`")
        if k == "detail" and isinstance(v, Mapping):
            e["detail"].update(T.to_jsonable(dict(v)))
        else:
            e[k] = T.to_jsonable(v)
    return e


# =============================================================================== khoá lượt + xuất
@contextlib.contextmanager
def run_lock(code: str) -> Iterator[None]:
    """Khoá độc quyền một lượt chạy (file khoá trong audited_dir('uac-autopilot','locks')). Đang bị giữ →
    LedgerError (G03)."""
    import product
    code = _code(code)
    path = product.audited_dir(T.AUDIT_AREA, "locks", code=code, ensure=True) / "run.lock"
    lk = FileLock(path, timeout=0, what=f"lượt chạy {code} (G03)")
    lk.acquire()
    try:
        try:
            info = f"{os.getpid()} {socket.gethostname()} {datetime.now(timezone.utc).isoformat(timespec='seconds')}"
            with open(path.with_suffix(".info"), "w", encoding="utf-8") as f:
                f.write(info)
        except OSError:
            pass
        yield
    finally:
        lk.release()


def export_path(code: str, month: str) -> Path:
    """product.kb_dir('actions', 'uac-autopilot', code=code) / f'{code}_uac-autopilot-ledger_{month}.jsonl'."""
    import product
    code = _code(code)
    if not T.MONTH_RE.match(str(month)):
        raise T.LedgerError(f"Tháng `{month}` sai dạng YYYY-MM")
    p = product.kb_dir("actions", T.AUDIT_AREA, code=code) / f"{code}_uac-autopilot-ledger_{month}.jsonl"
    return product.assert_owner(p, code)


_EXPORT_DROP_APPROVAL = ("header_sha256", "message_id_sha256", "token_sha256")


def export_sanitized(code: str, month: str, *, key: bytes) -> Path:
    """Bản xuất đã làm sạch (bỏ approval.header_sha256, message ids, mã đã dùng, detail nội bộ) cho KB + learning
    loop. Chỉ sự kiện gắn action + WATCH_RESULT; kiểm chuỗi trước khi xuất (hỏng → LedgerError)."""
    code = _code(code)
    lines = read(code)
    ok, bad, why = verify_chain(lines, key)
    if not ok:
        raise T.LedgerError(f"Chuỗi sổ {code} hỏng ở seq {bad}: {why} — không xuất")
    out_lines = []
    for ln in lines:
        if str(ln.get("ts", ""))[:7] != month:
            continue
        if not ln.get("action_id") and ln.get("event") != T.LedgerEvent.WATCH_RESULT.value:
            continue
        x = {k: v for k, v in ln.items() if k not in ("prev_hash", "detail")}
        if ln.get("event") == T.LedgerEvent.WATCH_RESULT.value:
            x["detail"] = ln.get("detail") or {}
        else:
            prop = (ln.get("detail") or {}).get("proposal") or {}
            x["direction"] = prop.get("direction")
            x["review_date"] = prop.get("review_date")
        if isinstance(ln.get("approval"), Mapping):
            x["approval"] = {k: v for k, v in ln["approval"].items() if k not in _EXPORT_DROP_APPROVAL}
        # phong bì chung mọi engine (autopilot_core.export) — dòng gốc giữ nguyên để adapter cũ đọc như trước
        x["export_schema"], x["network"] = _CORE_EXPORT.EXPORT_SCHEMA, "GG"
        out_lines.append(x)
    try:
        _CORE_EXPORT.assert_clean(out_lines)
    except ValueError as e:
        raise T.LedgerError(f"Bản xuất sổ {code} chưa sạch: {e} — không xuất") from e
    path = export_path(code, month)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".jsonl.tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        for x in out_lines:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)
    return path


# =============================================================================== bàn giao sổ giữa máy (D4)
# Máy giữ khoá (GG, MÃ) đẩy bản sao sổ lên nhánh khoá chung (autopilot_core.claims, mirror/GG/<MÃ>/…) mỗi lần heartbeat
# ghi và khi nhả khoá; máy nhận khoá NHẬP lại trước lượt đầu. Engine cung cấp danh sách file (mirror_files), lõi chỉ
# vận chuyển. Chuỗi HMAC của máy cũ KHÔNG kiểm được (khoá riêng của máy cũ) → chỉ kiểm cấu trúc (seq liên tục,
# prev_hash nối hash dòng trước, đúng sản phẩm, khoá dòng hợp lệ, không email) rồi tin theo quyền ghi repo (R2), GHI
# LẠI bằng khoá máy mới. Giữ được: KILL (dòng KILL/RESUME), kích hoạt (CONTROL_ACTIVATE — mã khoá không phụ thuộc
# máy, D5), cooldown/freeze/HUMAN_OWNED/RULE_DISABLED, lịch sử thay đổi (trần luỹ kế 28 ngày, thang ngân sách),
# VALUE_FACTOR, bộ nhớ, STRUCT_CREATED, dòng TEST_*, mã đã dùng.
IMPORT_EVENT = "IMPORT"
_IMPORT_PENDING_STATES = frozenset({T.ActionState.PROPOSED, T.ActionState.PENDING_VETO,
                                    T.ActionState.PENDING_APPROVAL, T.ActionState.APPROVED})
_WRITER_LOG_SUB = "writer_log"


def _repo_root() -> Path:
    import registry
    return Path(registry.repo_root())


def _rel(path: Path) -> str:
    return Path(path).resolve().relative_to(_repo_root().resolve()).as_posix()


def writer_log_dir(code: str) -> Path:
    """products/<MÃ>/Audited/uac-autopilot/writer_log (sổ writer google_ads_update.py — JSONL thường, không chuỗi)."""
    import product
    return product.audited_dir(T.AUDIT_AREA, _WRITER_LOG_SUB, code=_code(code))


def mirror_files(code: str, *, include_exports: bool = True) -> dict[str, Path]:
    """{đường dẫn tương đối gốc repo: file} để đẩy lên mirror/GG/<MÃ>/ (claims.heartbeat / release / claim
    `mirror_files=`): mọi tháng sổ máy + sổ writer của sản phẩm (+ bản xuất đã làm sạch cho learning loop — D9).
    Không bao giờ gồm khoá / .secrets / token. Thư mục chưa có → {}."""
    code = _code(code)
    out: dict[str, Path] = {}
    dirs = [ledger_dir(code), writer_log_dir(code)]
    for d in dirs:
        for f in month_files(d):
            out[_rel(f)] = f
    if include_exports:
        try:
            import product
            kb = product.kb_dir("actions", T.AUDIT_AREA, code=code)
            for f in sorted(kb.glob(f"{code}_{T.AUDIT_AREA}-ledger_*.jsonl")) if kb.is_dir() else []:
                out[_rel(f)] = f
        except Exception:  # noqa: BLE001 — không có KB: bỏ phần xuất, sổ vẫn đi
            pass
    return out


def _fingerprint(line: Mapping[str, Any]) -> str:
    """Danh tính một sự kiện độc lập với chuỗi (bỏ seq / prev_hash / hash) — so sổ hai máy."""
    return T.canonical_json({k: v for k, v in line.items() if k not in _CHAIN_FIELDS})


def _structure_errors(lines: list[Mapping[str, Any]], code: str) -> list[str]:
    """Kiểm cấu trúc bản sao (KHÔNG cần khoá): seq liên tục, prev_hash nối hash dòng trước (dòng seq 1 nối GENESIS),
    đúng sản phẩm, khoá dòng ⊂ LEDGER_FIELDS, sự kiện hợp lệ, ts đọc được, không có địa chỉ email."""
    errs: list[str] = []
    prev_hash, prev_seq = None, None
    allowed = set(T.LEDGER_FIELDS)
    for i, ln in enumerate(lines):
        seq = ln.get("seq")
        where = f"dòng {i + 1} (seq {seq!r})"
        if not isinstance(seq, int) or isinstance(seq, bool):
            errs.append(f"{where}: seq không phải số")
            break
        if prev_seq is not None and seq != prev_seq + 1:
            errs.append(f"{where}: seq không liên tục (sau {prev_seq})")
            break
        if prev_seq is None and seq == 1 and ln.get("prev_hash") != T.GENESIS_HASH:
            errs.append(f"{where}: dòng đầu không nối GENESIS")
            break
        if prev_hash is not None and ln.get("prev_hash") != prev_hash:
            errs.append(f"{where}: prev_hash không nối hash dòng trước (bản sao bị cắt / sửa)")
            break
        if not (isinstance(ln.get("hash"), str) and T.SHA256_RE.match(ln["hash"])):
            errs.append(f"{where}: hash sai dạng")
            break
        bad = sorted(set(ln) - allowed)
        if bad:
            errs.append(f"{where}: khoá lạ {bad}")
            break
        if ln.get("product") not in (None, code):
            errs.append(f"{where}: dòng của sản phẩm {ln.get('product')!r}, không phải {code}")
            break
        if not known_event(ln.get("event")):
            errs.append(f"{where}: sự kiện lạ {ln.get('event')!r}")
            break
        if _parse_ts(ln.get("ts")) is None:
            errs.append(f"{where}: ts đọc không được")
            break
        if _EMAIL_RE.search(T.canonical_json({k: v for k, v in ln.items() if k != "actor"})):
            errs.append(f"{where}: chứa địa chỉ email")
            break
        prev_hash, prev_seq = ln["hash"], seq
    return errs


def _append_imported(directory: Path, entries: list[dict[str, Any]], *, key: bytes, now: datetime,
                     what: str) -> list[dict[str, Any]]:
    """Như chain_append nhưng GIỮ ts gốc từng dòng (dòng nhập); kiểm TOÀN BỘ chuỗi cục bộ dưới khoá trước khi ghi."""
    if not key:
        raise T.LedgerError("Thiếu khoá HMAC — không ghi sổ")
    stamp = _utc_iso(now)
    directory.mkdir(parents=True, exist_ok=True)
    with FileLock(directory / _APPEND_LOCK, what=what):
        files = month_files(directory)
        all_lines = read_dir(directory)
        ok, bad, why = verify_lines(all_lines, key)
        if not ok:
            raise T.LedgerError(f"Chuỗi {what} hỏng ở seq {bad}: {why} — không nhập")
        last = all_lines[-1] if all_lines else None
        seq = int(last["seq"]) if last else 0
        prev = str(last["hash"]) if last else T.GENESIS_HASH
        month = stamp[:7]
        if files and files[-1].stem > month:
            month = files[-1].stem
        order = list(T.LEDGER_FIELDS)
        out: list[dict[str, Any]] = []
        for e in entries:
            seq += 1
            body = {"seq": seq, "ts": str(e.get("ts") or stamp), "prev_hash": prev}
            body.update({k: v for k, v in e.items() if k not in _CHAIN_FIELDS})
            body = T.to_jsonable(body)
            ordered = {k: body[k] for k in order if k in body}
            ordered.update({k: v for k, v in body.items() if k not in ordered})
            ordered["hash"] = line_hash(ordered, key)
            prev = ordered["hash"]
            out.append(ordered)
        data = "".join(json.dumps(x, ensure_ascii=False, allow_nan=False) + "\n" for x in out)
        with open(directory / f"{month}.jsonl", "a", encoding="utf-8", newline="\n") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        return out


def _find_mirror_dir(src: Path, rel: str, code: str, leaf: str) -> Optional[Path]:
    """Thư mục `rel` trong bản sao; không có → tìm …/uac-autopilot/<leaf>/ dưới thư mục sản phẩm `code`."""
    d = src.joinpath(*rel.split("/"))
    if d.is_dir():
        return d
    for cand in sorted(src.rglob(leaf)):
        parts = cand.parts
        if cand.is_dir() and T.AUDIT_AREA in parts and code in parts:
            return cand
    return None


def _import_writer_log(code: str, src_dir: Optional[Path], *, only: Optional[set[str]] = None) -> dict[str, Any]:
    """Sổ writer (JSONL thường, chỉ ghi thêm): tháng chưa có trên máy → chép nguyên; tháng đã có → NỐI THÊM các dòng
    bản sao chưa có (so nguyên dòng), không sửa / xoá dòng cục bộ nào. `only` = tên file được nhận (manifest)."""
    out: dict[str, Any] = {"copied": [], "appended": 0, "unchanged": []}
    if src_dir is None:
        return out
    dst_dir = writer_log_dir(code)
    for f in month_files(src_dir):
        if only is not None and f.name not in only:
            continue
        try:
            src_lines = [ln for ln in f.read_text(encoding="utf-8").splitlines() if ln.strip()]
        except OSError:
            continue
        dst = dst_dir / f.name
        if not dst.exists():
            dst_dir.mkdir(parents=True, exist_ok=True)
            with open(dst, "w", encoding="utf-8", newline="\n") as h:
                h.write("".join(x + "\n" for x in src_lines))
                h.flush()
                os.fsync(h.fileno())
            out["copied"].append(f.name)
            continue
        have = {x.strip() for x in dst.read_text(encoding="utf-8").splitlines() if x.strip()}
        add = [x for x in src_lines if x.strip() not in have]
        if not add:
            out["unchanged"].append(f.name)
            continue
        with open(dst, "a", encoding="utf-8", newline="\n") as h:
            h.write("".join(x + "\n" for x in add))
            h.flush()
            os.fsync(h.fileno())
        out["appended"] += len(add)
    return out


def _file_digest(paths: Iterable[Path], root: Path) -> dict[str, dict[str, Any]]:
    import hashlib
    out: dict[str, dict[str, Any]] = {}
    for f in paths:
        data = f.read_bytes()
        try:
            rel = f.relative_to(root).as_posix()
        except ValueError:
            rel = f.name
        out[rel] = {"sha256": hashlib.sha256(data).hexdigest(),
                    "lines": data.count(b"\n") + (0 if not data or data.endswith(b"\n") else 1)}
    return out


def _holder_brief(source: Any) -> Optional[dict[str, str]]:
    """Máy cũ (manifest mirror.holder) — chỉ host / user / machine_id / handle (không địa chỉ email)."""
    if not isinstance(source, Mapping):
        return None
    out = {k: str(source.get(k) or "") for k in ("host", "user", "machine_id", "handle")}
    return {k: v for k, v in out.items() if v and not _EMAIL_RE.search(v)} or None


def import_mirror(code: str, src_dir: "Path | str", *, key: bytes, now: datetime,
                  source: Optional[Mapping[str, Any]] = None, commit: str = "", claim_commit: str = "",
                  manifest: Optional[Mapping[str, Any]] = None,
                  policy: Optional[T.PolicyBundle] = None, my_machine_id: Optional[str] = None,
                  mirror_at: str = "") -> dict[str, Any]:
    """D4: NHẬP bản sao sổ (thư mục claims.download_mirror đã chép, giữ đường dẫn tương đối gốc repo) vào sổ máy này.

    Trả {"ok", "status", "mode", "imported", "skipped", "expired", "writer_log", "files", "kill_active", "activated",
    "message"}. status:
    - NO_MIRROR: bản sao không có sổ máy lẫn sổ writer — không làm gì (ok).
    - UP_TO_DATE: mọi sự kiện của bản sao đã có trên sổ máy này (ok).
    - IMPORTED: đã ghi dòng IMPORT + các dòng thiếu (mode FRESH = sổ máy trống; CATCH_UP = sổ máy là phần đầu của bản
      sao; DIVERGED = sổ máy có dòng bản sao không có nhưng CŨ hơn dòng cuối bản sao — vẫn nối thêm, báo).
    - LOCAL_NEWER: CHỈ khi bản sao là của CHÍNH máy này (`source.machine_id` = `my_machine_id`) và sổ máy có dòng mới
      hơn dòng cuối của bản sao → KHÔNG nhập, chỉ báo (ok). SAFETY-2 (15/11/2026): bản sao do máy KHÁC (hoặc không rõ
      máy) đẩy thì dòng riêng mới hơn KHÔNG chứng tỏ đã nhập — vẫn nhập phần thiếu (DIVERGED, nối sau) để KILL / cooldown
      / STRUCT_CREATED / lịch sử ngân sách của máy trước không bao giờ bị bỏ. Bản sao của chính máy mà đang DỪNG (dòng KILL
      sổ cục bộ không có) → ghi KILL cục bộ + ok=False.
    - REFUSED: bản sao hỏng cấu trúc / khác sản phẩm / chuỗi cục bộ hỏng → KHÔNG ghi gì (ok=False; bên cài dừng
      trước khi đăng ký lịch — fail-closed).
    Sau khi nhập: phiếu chờ duyệt (PROPOSED / PENDING_VETO / PENDING_APPROVAL / APPROVED) của máy cũ → dòng EXPIRED
    (mã duyệt ký bằng khoá máy cũ). Sổ writer: chép tháng thiếu / nối dòng thiếu (_import_writer_log).
    GIT-CLAIMS-6: `manifest.files` có liệt kê → CHỈ đọc đúng các file tháng manifest nêu (file tháng cũ còn sót trong
    thư mục tải không bao giờ bị nhập lẫn)."""
    code = _code(code)
    src = Path(src_dir)
    res: dict[str, Any] = {"ok": True, "status": "NO_MIRROR", "mode": None, "imported": 0, "skipped": 0,
                           "expired": [], "writer_log": {"copied": [], "appended": 0, "unchanged": []}, "files": {},
                           "kill_active": False, "activated": False, "message": ""}
    led_src = _find_mirror_dir(src, _rel(ledger_dir(code)), code, "ledger") if src.is_dir() else None
    wl_src = _find_mirror_dir(src, _rel(writer_log_dir(code)), code, _WRITER_LOG_SUB) if src.is_dir() else None
    listed = _manifest_names(manifest)
    src_files = _listed(month_files(led_src), src, listed) if led_src is not None else []
    wl_files = _listed(month_files(wl_src), src, listed) if wl_src is not None else []
    if not src_files and not wl_files:
        res["message"] = f"{code}: bản sao không có sổ máy / sổ writer — không có gì để nhập"
        return res
    try:
        mirror = read_dir(led_src, months=[f.stem for f in src_files]) if led_src is not None else []
    except T.LedgerError as e:
        return {**res, "ok": False, "status": "REFUSED", "message": f"{code}: bản sao sổ đọc lỗi: {e} — không nhập"}
    errs = _structure_errors(mirror, code)
    if errs:
        return {**res, "ok": False, "status": "REFUSED",
                "message": f"{code}: bản sao sổ hỏng cấu trúc — {errs[0]} — không nhập (máy giữ khoá trước đẩy lại "
                           "bản sao, hoặc người phụ trách đối soát)"}
    res["files"] = _file_digest(src_files, src) if src_files else {}
    if isinstance(manifest, Mapping):
        want = manifest.get("files") if isinstance(manifest.get("files"), Mapping) else {}
        for rel, info in res["files"].items():
            exp = (want.get(rel) or {}).get("sha256") if isinstance(want.get(rel), Mapping) else None
            if exp and exp != info["sha256"]:
                return {**res, "ok": False, "status": "REFUSED",
                        "message": f"{code}: {rel} lệch sha256 so với manifest bản sao — không nhập"}
    try:
        local = read(code)
    except T.LedgerError as e:
        return {**res, "ok": False, "status": "REFUSED", "message": f"{code}: sổ máy này đọc lỗi: {e} — không nhập"}
    ok_local, bad, why = verify_lines(local, key)
    if not ok_local:
        return {**res, "ok": False, "status": "REFUSED",
                "message": f"{code}: chuỗi sổ máy này hỏng ở seq {bad}: {why} — không nhập"}
    # sổ writer đi kèm (độc lập với sổ máy — nối thêm, không ghi đè)
    try:
        res["writer_log"] = _import_writer_log(code, wl_src, only={f.name for f in wl_files})
    except OSError as e:
        res["writer_log"] = {"copied": [], "appended": 0, "unchanged": [], "error": f"{type(e).__name__}: {e}"}
    if not mirror:
        res["status"] = "UP_TO_DATE"
        res["message"] = f"{code}: bản sao chỉ có sổ writer — đã nhập sổ writer"
        return res
    local_fps = {_fingerprint(x) for x in local}
    mirror_fps = {_fingerprint(x) for x in mirror}
    missing = [x for x in mirror if _fingerprint(x) not in local_fps]
    res["skipped"] = len(mirror) - len(missing)
    if not missing:
        res.update(status="UP_TO_DATE", message=f"{code}: sổ máy này đã có đủ {len(mirror)} sự kiện của bản sao")
        return _after_import(code, res, key=key, now=now, policy=policy)
    local_only = [x for x in local if _fingerprint(x) not in mirror_fps]
    mirror_last = max(_parse_ts(x.get("ts")) for x in mirror)
    src_mid = str((source or {}).get("machine_id") or "") if isinstance(source, Mapping) else ""
    own = bool(my_machine_id) and src_mid == str(my_machine_id)
    newer = False
    if local_only:
        lo_last = max((_parse_ts(x.get("ts")) for x in local_only if _parse_ts(x.get("ts"))), default=None)
        newer = lo_last is not None and lo_last >= mirror_last
        if newer and own:
            res.update(status="LOCAL_NEWER", skipped=len(mirror),
                       message=(f"{code}: bản sao của CHÍNH máy này; sổ máy có {len(local_only)} sự kiện bản sao không "
                                f"có, mới nhất {lo_last.isoformat()} ≥ dòng cuối bản sao {mirror_last.isoformat()} — "
                                "KHÔNG nhập (không ghi đè), người phụ trách đối soát"))
            return _local_newer_guard(code, res, mirror=mirror, missing=missing, key=key, now=now, policy=policy)
        mode = "DIVERGED"
    else:
        mode = "FRESH" if not local else "CATCH_UP"
    hmac_ok = verify_lines(mirror, key)[0]
    head = {"event": IMPORT_EVENT, "product": code, "actor": "system",
            "note": (f"Nhập {len(missing)} sự kiện sổ {code} từ bản sao của máy giữ khoá trước"
                     + (f" ({(_holder_brief(source) or {}).get('host', '?')})" if source else "")
                     + ((" — sổ máy này có dòng MỚI hơn bản sao nhưng bản sao do máy khác đẩy, chưa nhập: nối các "
                         "sự kiện thiếu (SAFETY-2)") if mode == "DIVERGED" and newer else
                        " — sổ máy này lệch bản sao (có dòng cũ bản sao không có)" if mode == "DIVERGED" else "")),
            "detail": {"source": _holder_brief(source), "commit": str(commit or ""),
                       "claim_commit": str(claim_commit or ""), "mirror_at": str(mirror_at or ""),
                       "files": res["files"], "mode": mode, "local_newer": bool(newer),
                       "imported": len(missing), "skipped": res["skipped"], "mirror_lines": len(mirror),
                       "first_ts": str(missing[0].get("ts") or ""), "last_ts": str(missing[-1].get("ts") or ""),
                       "hmac_verified": bool(hmac_ok),
                       "trust": "chuỗi HMAC của máy cũ không kiểm được bằng khoá máy này — tin theo quyền ghi repo "
                                "(R2); đã kiểm cấu trúc (seq, prev_hash, sản phẩm, khoá dòng)"}}
    _check_entry(code, head)
    copies = [{k: v for k, v in x.items() if k not in ("seq", "prev_hash", "hash")} for x in missing]
    _append_imported(ledger_dir(code, ensure=True), [head] + copies, key=key, now=now, what=f"sổ {code}")
    res.update(status="IMPORTED", mode=mode, imported=len(missing),
               message=(f"{code}: đã nhập {len(missing)} sự kiện ({mode}) từ bản sao"
                        + (f", bỏ {res['skipped']} sự kiện đã có" if res["skipped"] else "")))
    imported_ids = {str(x.get("action_id")) for x in missing if x.get("action_id")}
    return _after_import(code, res, key=key, now=now, policy=policy, expire_ids=imported_ids)


def _after_import(code: str, res: dict[str, Any], *, key: bytes, now: datetime,
                  policy: Optional[T.PolicyBundle] = None, expire_ids: Iterable[str] = ()) -> dict[str, Any]:
    """Phiếu chờ duyệt của máy cũ → EXPIRED; điền kill_active / activated từ sổ sau khi nhập."""
    st = load_state(code, key=key, now=now, policy=policy)
    want = set(expire_ids)
    stale = sorted(aid for aid, a in st.actions.items()
                   if aid in want and T.ActionState(a.state) in _IMPORT_PENDING_STATES)
    if stale:
        lines = [{"event": T.LedgerEvent.EXPIRED.value, "product": code, "action_id": aid,
                  "rule_id": T.RuleId(st.actions[aid].proposal.rule_id).value,
                  "state": T.ActionState.EXPIRED.value, "actor": "system",
                  "note": "Phiếu của máy giữ khoá trước — mã duyệt ký bằng khoá máy cũ, hết hiệu lực sau bàn giao "
                          "(máy này đề xuất lại nếu còn cần)",
                  "detail": {"reason": "handover", "previous_state": T.ActionState(st.actions[aid].state).value}}
                 for aid in stale]
        append_many(code, lines, key=key, now=now)
        res["expired"] = stale
        st = load_state(code, key=key, now=now, policy=policy)
    res["kill_active"] = bool(st.kill and st.kill.active)
    res["activated"] = bool(st.activation)
    if not st.chain_ok:
        res["ok"] = False
        res["message"] += " — chuỗi sổ sau khi nhập hỏng (không lẽ xảy ra): sản phẩm DỪNG"
    return res


def _local_newer_guard(code: str, res: dict[str, Any], *, mirror: list[dict[str, Any]],
                       missing: list[dict[str, Any]], key: bytes, now: datetime,
                       policy: Optional[T.PolicyBundle] = None) -> dict[str, Any]:
    """LOCAL_NEWER (bản sao của chính máy này): bản sao đang DỪNG bằng một dòng KILL sổ cục bộ KHÔNG có (sổ cục bộ mất
    dòng) mà sổ cục bộ không dừng → ghi KILL cục bộ + ok=False (KILL luôn thắng — SAFETY-2). Còn lại như _after_import."""
    try:
        mst = derive_state(code, mirror, now=now, policy=policy)
    except (T.LedgerError, ValueError, KeyError, TypeError):
        mst = None
    out = _after_import(code, res, key=key, now=now, policy=policy)
    lost_kill = any(str(x.get("event") or "") == T.LedgerEvent.KILL.value for x in missing)
    if mst is not None and mst.kill and mst.kill.active and lost_kill and not out.get("kill_active"):
        why = (f"Bản sao sổ {code} đang DỪNG ({mst.kill.reason or mst.kill.source or 'KILL'}) mà sổ máy này thiếu dòng "
               "KILL đó và không nhập được (sổ cục bộ mới hơn) — dừng sản phẩm, người phụ trách đối soát rồi TIEPTUC")
        append(code, {"event": T.LedgerEvent.KILL.value, "actor": "system", "note": why[:300],
                      "detail": {"scope": code, "by": "auto", "source": "import", "reason": why[:300]}},
               key=key, now=now)
        out.update(ok=False, kill_active=True, message=str(out.get("message") or "") + " — " + why)
    return out


def _manifest_names(manifest: Optional[Mapping[str, Any]]) -> Optional[set[str]]:
    """Đường dẫn tương đối các file manifest bản sao liệt kê (None = manifest không liệt kê → nhận mọi file)."""
    if not isinstance(manifest, Mapping) or not isinstance(manifest.get("files"), Mapping) or not manifest["files"]:
        return None
    return {str(k).replace("\\", "/").lstrip("/") for k in manifest["files"]}


def _listed(files: list[Path], root: Path, listed: Optional[set[str]]) -> list[Path]:
    """Lọc `files` theo danh sách manifest (đường dẫn tương đối `root`); `listed` None → giữ hết."""
    if listed is None:
        return files
    out = []
    for f in files:
        try:
            rel = f.relative_to(root).as_posix()
        except ValueError:
            rel = f.name
        if rel in listed:
            out.append(f)
    return out


def imported_seqs(lines: Iterable[Mapping[str, Any]]) -> set[int]:
    """seq của mọi dòng NHẬP từ bản sao máy khác (khối ngay sau dòng IMPORT, dài detail.imported dòng) — dòng mang mã
    / phiếu ký bằng khoá máy CŨ (MAIL-ACTIVATION-1: đề nghị KICHHOAT, phiếu test không còn hiệu lực trên máy này)."""
    out: set[int] = set()
    for ln in lines or []:
        if str(ln.get("event") or "") != IMPORT_EVENT:
            continue
        try:
            seq, n = int(ln.get("seq")), int((ln.get("detail") or {}).get("imported") or 0)
        except (TypeError, ValueError):
            continue
        out.update(range(seq + 1, seq + 1 + max(0, n)))
    return out


def _clean_mirror_dest(dest: Path) -> None:
    """GIT-CLAIMS-6: xoá thư mục tải bản sao trước khi tải lại — CHỈ khi nó nằm dưới <gốc repo>/.autopilot-runtime/mirror/
    (không bao giờ xoá ngoài vùng đó)."""
    import shutil
    try:
        base = (_repo_root() / ".autopilot-runtime" / "mirror").resolve()
        d = Path(dest).resolve()
        d.relative_to(base)
    except (ValueError, OSError):
        return
    if d != base and d.is_dir():
        shutil.rmtree(d, ignore_errors=True)


def import_from_claims(code: str, *, key: bytes, now: datetime, dest_dir: "Path | str | None" = None,
                       fetch: bool = True, download: Optional[Callable[..., Any]] = None,
                       policy: Optional[T.PolicyBundle] = None,
                       my_machine_id: Optional[str] = None) -> dict[str, Any]:
    """Tải bản sao mirror/GG/<MÃ>/ (autopilot_core.claims.download_mirror) vào `dest_dir` (mặc định
    .autopilot-runtime/mirror/GG/<MÃ>/ — chỉ đọc; XOÁ SẠCH trước khi tải — GIT-CLAIMS-6) rồi import_mirror.
    `download` tiêm được (selftest). `my_machine_id` (mặc định đọc .autopilot-runtime/machine.json) — phân biệt bản
    sao của chính máy này (SAFETY-2). Lỗi tải → ok=False, status DOWNLOAD_FAILED (bên cài dừng trước khi đăng ký
    lịch)."""
    code = _code(code)
    dest = Path(dest_dir) if dest_dir is not None else _repo_root() / ".autopilot-runtime" / "mirror" / "GG" / code
    _clean_mirror_dest(dest)
    if my_machine_id is None:
        try:
            from autopilot_core import machine as _MC   # noqa: WPS433
            my_machine_id = _MC.machine_id(_repo_root()) or None
        except Exception:  # noqa: BLE001 — không đọc được: coi bản sao là của máy khác (luôn nhập phần thiếu)
            my_machine_id = None
    if download is None:
        from autopilot_core import claims as _CL   # noqa: WPS433 — git CLI, import lười
        mres = _CL.download_mirror("GG", code, dest, fetch=fetch, root=_repo_root())
    else:
        mres = download("GG", code, dest, fetch=fetch)
    if not getattr(mres, "ok", False):
        return {"ok": False, "status": "DOWNLOAD_FAILED", "mode": None, "imported": 0, "skipped": 0, "expired": [],
                "writer_log": {}, "files": {}, "kill_active": False, "activated": False,
                "message": f"{code}: không tải được bản sao sổ — {getattr(mres, 'message', '?')}"}
    man = getattr(mres, "manifest", None)
    return import_mirror(code, dest, key=key, now=now, source=getattr(mres, "source", None),
                         commit=str((man or {}).get("commit") or "") if isinstance(man, Mapping) else "",
                         claim_commit=str(getattr(mres, "commit", "") or ""), manifest=man, policy=policy,
                         my_machine_id=my_machine_id,
                         mirror_at=str((man or {}).get("at") or "") if isinstance(man, Mapping) else "")


def audit_marks(lines: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Dòng cuối của từng sự kiện kiểm toán (ENGINE_UPDATE, POLICY_UPDATE, SELFCHECK_OK, SELFCHECK_FAIL) + mọi dòng
    IMPORT: {"SELFCHECK_OK": {ts, seq, engine_sha, policy_sha, detail}, …, "IMPORT": [{ts, seq, detail}]} — run.py so
    engine_sha hiện hành với SELFCHECK_OK cuối để quyết ghi ENGINE_UPDATE + chạy tự kiểm (D5)."""
    out: dict[str, Any] = {"IMPORT": []}
    for ln in lines or []:
        ev = str(ln.get("event") or "")
        if ev not in EXTRA_EVENTS:
            continue
        rec = {"ts": ln.get("ts"), "seq": ln.get("seq"), "engine_sha": ln.get("engine_sha"),
               "policy_sha": ln.get("policy_sha"), "detail": dict(ln.get("detail") or {})}
        if ev == IMPORT_EVENT:
            out["IMPORT"].append(rec)
        else:
            out[ev] = rec
    return out
