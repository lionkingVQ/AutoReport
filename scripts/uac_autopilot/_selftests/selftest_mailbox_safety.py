"""Selftest nhóm mailbox_safety — hộp thư bot hỏng / dùng chung, quyền ra lệnh theo control, xác thực người gửi
(sản phẩm giả ZZ + YY, offline, không mạng).

M1  mọi lỗi Gmail ở GmailMailClient (address / list / get / send / message_id_of) — SystemExit VÀ lỗi đường truyền
    (ConnectionError, ConnectTimeout, ReadTimeout, SSLError, HTTPError), JSON hỏng, dữ liệu sai dạng → T.MailboxError
    (origin = lớp gốc); lượt POLL không dừng ngang: lệnh GIẢM đã duyệt vẫn chạy, P1 MAILBOX_UNAVAILABLE, chỉ giảm;
    read_inbox gặp lỗi lạ của hộp thư khác cũng thế.
M2  một thư liệt kê được mà đọc lỗi (get_message ném): lượt CHỈ GIẢM + P1 (không chỉ ghi chú P2), lệnh đọc được vẫn áp,
    thư lỗi không đánh dấu đã đọc → lượt sau đọc lại (DUNG có hiệu lực); không gửi thư nào ngoài một thư cảnh báo.
M3  DUYET / TUCHOI / VETO / HOAN / TIEPTUC / đổi mức cần bậc HIỆU LỰC trong control (người chỉ có trong danh bạ → bị
    từ chối, không "ăn" mục, không chặn phanh); DUNG nhận từ mọi người trong danh bạ; DUNG HOAN của người ngoài control
    hạ về DUNG.
M4  MỘT hộp thư bot cho hai sản phẩm: thư của sản phẩm kia (GA-<khác>-…, DUNG <khác>, KICHHOAT <khác>, câu tự nhiên
    trên luồng của sản phẩm kia) bỏ im (P3, đã đọc), không P1 SENDER_REJECTED; DUNG ALL + lệnh của sản phẩm này như cũ.
M5  Authentication-Results: chỉ header TRÊN CÙNG, đọc theo từng phương thức; `dkim=pass header.d=<công ty>` chèn trong
    chú thích / chuỗi của người gửi không thành kết quả; `fail` tường minh = từ chối; header hai nghĩa / hỏng = từ chối.
M6  preflight: handle của control (approver_tiers + recipients) không có trong danh bạ runner → nêu tên.
"""
from __future__ import annotations

import copy
import dataclasses
import json
import re
import sys
from datetime import timedelta
from pathlib import Path
from typing import Any, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

CODE = fakes.FAKE_CODE
OTHER = fakes.FAKE_OTHER_CODE
DOM = fakes.FAKE_DOMAIN
LEAD1 = f"lead1@{DOM}"
LEAD2 = f"lead2@{DOM}"
CMO = f"cmo@{DOM}"
_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")


def _E():
    from uac_autopilot._selftests import selftest_e2e as E
    return E


def _R():
    from uac_autopilot import run as R
    return R


def _AX():
    from uac_autopilot._selftests import selftest_approvals_exec as AX
    return AX


def _codes(lines: list[dict]) -> list[str]:
    return [str((ln.get("detail") or {}).get("code")) for ln in lines if ln.get("event") == "ALERT"]


def _p1(lines: list[dict]) -> list[str]:
    return [str((ln.get("detail") or {}).get("code")) for ln in lines
            if ln.get("event") == "ALERT" and (ln.get("detail") or {}).get("p") == "P1"]


def _evs(lines: list[dict]) -> list[str]:
    return [str(ln.get("event")) for ln in lines]


# ----------------------------------------------------------------------------- M1 lỗi Gmail → MailboxError
class _Resp:
    def __init__(self, status: int = 200, payload: Any = None, bad_json: bool = False) -> None:
        self.status_code = status
        self._payload = payload if payload is not None else {}
        self._bad = bad_json
        self.content = b"x"
        self.text = "lỗi giả"

    def json(self) -> Any:
        if self._bad:
            raise ValueError("Expecting value: line 1 column 1 (char 0)")
        return self._payload


def _transport(kind: str):
    import requests

    def req(method: str, url: str, **kw: Any) -> Any:
        if kind == "ConnectionError":
            raise requests.exceptions.ConnectionError("Max retries exceeded (giả)")
        if kind == "ConnectTimeout":
            raise requests.exceptions.ConnectTimeout("connect timed out (giả)")
        if kind == "ReadTimeout":
            raise requests.exceptions.ReadTimeout("Read timed out. (read timeout=120) (giả)")
        if kind == "SSLError":
            raise requests.exceptions.SSLError("EOF occurred in violation of protocol (giả)")
        if kind == "HTTPError":
            r = requests.Response()
            r.status_code = 503
            raise requests.exceptions.HTTPError("503 Server Error (giả)", response=r)
        if kind == "ValueError":
            return _Resp(bad_json=True)
        if kind == "SystemExit":
            return _Resp(status=401)
        if kind == "shape":           # JSON hợp lệ nhưng sai dạng (danh sách thay vì đối tượng)
            return _Resp(payload=["x"])
        if kind == "badmsg":          # thư Gmail sai dạng (payload không phải đối tượng)
            return _Resp(payload={"id": "m1", "payload": "hỏng", "internalDate": "abc", "messages": [{"x": 1}]})
        raise AssertionError(kind)
    return req


class _Patched:
    """Thay tầng truyền của send_email (requests.request) + gieo token giả — giữ NGUYÊN send_email._api thật."""

    def __init__(self, kind: str) -> None:
        self.kind = kind

    def __enter__(self) -> None:
        import send_email as SE
        self.SE = SE
        self.saved = (SE.requests.request, dict(SE._token_cache), dict(SE._address_cache))
        SE.requests.request = _transport(self.kind)
        SE._address_cache.clear()
        SE._token_cache[fakes.FAKE_MAILBOX] = "token-gia-khong-mang"

    def __exit__(self, *a: Any) -> bool:
        SE = self.SE
        SE.requests.request = self.saved[0]
        SE._token_cache.clear()
        SE._token_cache.update(self.saved[1])
        SE._address_cache.clear()
        SE._address_cache.update(self.saved[2])
        return False


def _t_transport(h: Harness, tmp: Path) -> None:
    from uac_autopilot import approvals as A
    from uac_autopilot import executor as X
    E, R, AX = _E(), _R(), _AX()
    with fakes.fake_root(tmp / "m1", control_mode="APPROVE") as fr:
        gm = R.GmailMailClient(fakes.FAKE_MAILBOX)
        msg = A._build(AX._ctx(), to=[LEAD1], cc=[], subject="[UAC-CANH-BAO] ZZ thử", text="x")
        calls = {"address": lambda: gm.address(), "list_messages": lambda: gm.list_messages("in:inbox"),
                 "get_message": lambda: gm.get_message("m1"), "send": lambda: gm.send(copy.deepcopy(msg)),
                 "message_id_of": lambda: gm.message_id_of("s1")}
        for kind in ("ConnectionError", "ConnectTimeout", "ReadTimeout", "SSLError", "HTTPError", "ValueError",
                     "SystemExit"):
            got: dict[str, str] = {}
            with fakes.no_network(), _Patched(kind):
                for name, fn in calls.items():
                    try:
                        fn()
                        got[name] = "không ném"
                    except T.MailboxError as exc:
                        got[name] = "OK" if exc.origin == kind and str(exc).startswith("Hộp thư bot") else \
                            f"origin={exc.origin}"
                    except BaseException as exc:  # noqa: BLE001 — trước bản vá: lỗi gốc lọt ra ngoài
                        got[name] = f"lọt {type(exc).__name__}"
            h.check(f"M1 {kind}: mọi lời gọi GmailMailClient → T.MailboxError(origin={kind})",
                    all(v == "OK" for v in got.values()), str(got))
        with fakes.no_network(), _Patched("shape"):
            err: Any = None
            try:
                gm.list_messages("in:inbox")
            except BaseException as exc:  # noqa: BLE001
                err = exc
        h.check("M1 Gmail trả JSON sai dạng → T.MailboxError", isinstance(err, T.MailboxError), repr(err))
        with fakes.no_network(), _Patched("badmsg"):
            errs: list = []
            for fn in (lambda: gm.get_message("m1"), lambda: gm.list_messages("in:inbox")):
                try:
                    fn()
                    errs.append(None)
                except BaseException as exc:  # noqa: BLE001
                    errs.append(exc)
        h.check("M1 thư Gmail sai dạng (payload / ngày / thiếu id) → T.MailboxError",
                all(isinstance(e, T.MailboxError) for e in errs), repr(errs))
        me = T.MailboxError
        h.check("M1 digest_send_not_delivered: ConnectTimeout / HTTP 4xx = chưa tới; ConnectionError / ReadTimeout / "
                "SSLError / 503 = có thể đã tới (không gửi lại)",
                R.digest_send_not_delivered(me("x", origin="ConnectTimeout"))
                and R.digest_send_not_delivered(me("x", origin="HTTPError", status=400))
                and not R.digest_send_not_delivered(me("x", origin="ConnectionError"))
                and not R.digest_send_not_delivered(me("x", origin="ReadTimeout"))
                and not R.digest_send_not_delivered(me("x", origin="SSLError"))
                and not R.digest_send_not_delivered(me("x", origin="HTTPError", status=503)))
        # trọn lượt: lệnh GIẢM đã duyệt, rồi POLL với hộp thư THẬT mà đường truyền đứt
        E._scenario(fr, E.AS_OF)
        E._activate(fr, "APPROVE")
        client, box = E._client(), fakes.FakeMailbox()
        s1 = E._session(T.RunSlot.MAIN, E.NOW)
        out1 = R.cycle(s1, client=client, mailbox=box)
        act = E._find(out1["analysis"].actions, "501", T.RuleId.R6_PULL_TO_CAP)
        if act is None:
            h.check("M1 có đề xuất giảm 501 để thử", False)
            return
        tok = R.tokens_for(s1, [s1.ledger.actions[act.action_id]])[act.action_id]
        box.add_reply(from_addr=E.LEAD1, text=f"DUYET {act.action_id} {tok}", thread_id=E._thread(s1),
                      received_at=E.NOW + timedelta(minutes=10))
        s2 = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=30))
        R.cycle(s2, client=None, mailbox=box)
        h.check("M1 chuẩn bị: lệnh giảm đã DUYỆT", s2.ledger.actions[act.action_id].state is T.ActionState.APPROVED)
        out3: Any = None
        with fakes.no_network(), _Patched("ConnectionError"):
            s3 = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=60))
            try:
                out3 = R.cycle(s3, client=client, mailbox=R.GmailMailClient(fakes.FAKE_MAILBOX))
            except BaseException as exc:  # noqa: BLE001 — trước bản vá: ConnectionError làm dừng ngang lượt
                out3 = {"crash": f"{type(exc).__name__}: {exc}"}
        res = {r.action_id: r.state for r in (out3 or {}).get("results") or []}
        h.check("M1 mất kết nối Gmail: lượt POLL KHÔNG dừng ngang, lệnh giảm đã duyệt vẫn chạy (EXECUTED)",
                "crash" not in (out3 or {}) and res.get(act.action_id) is T.ActionState.EXECUTED,
                str((out3 or {}).get("crash")) + " " + str(res))
        al = [x for x in s3.lines if x.get("event") == "ALERT" and (x.get("detail") or {}).get("code") == R.MAILBOX_ALERT]
        h.check("M1 mất kết nối Gmail: P1 MAILBOX_UNAVAILABLE (sổ + lượt), lượt chỉ giảm, không email trong sổ",
                len(al) == 1 and (al[0].get("detail") or {}).get("p") == "P1" and s3.mailbox_down
                and "ConnectionError" in s3.mailbox_down
                and any(a.get("code") == R.MAILBOX_ALERT and a.get("p") == "P1" for a in s3.alerts)
                and not _EMAIL_RE.search(json.dumps(al, ensure_ascii=False)), str(al)[:300])
        for kind in ("ReadTimeout", "SSLError", "ValueError"):
            with fakes.no_network(), _Patched(kind):
                sk = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=70))
                try:
                    R.read_inbox(sk, R.GmailMailClient(fakes.FAKE_MAILBOX))
                    ok = bool(sk.mailbox_down) and kind in sk.mailbox_down
                except BaseException as exc:  # noqa: BLE001
                    ok = False
                    sk.notes.append(f"lọt {type(exc).__name__}")
            h.check(f"M1 read_inbox với {kind}: không ném, lượt chỉ giảm", ok, str(sk.mailbox_down)[:200] or str(sk.notes))

        class _Weird(fakes.FakeMailbox):
            def list_messages(self, query: str, since: Any = None) -> list[str]:
                raise RuntimeError("hộp thư lạ hỏng (giả)")
        sw = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=80))
        try:
            R.read_inbox(sw, _Weird())
            ok = bool(sw.mailbox_down) and "RuntimeError" in sw.mailbox_down
        except BaseException:  # noqa: BLE001
            ok = False
        h.check("M1 read_inbox: hộp thư khác GmailMailClient ném lỗi lạ → chỉ giảm + P1 (không dừng ngang)", ok,
                str(sw.mailbox_down)[:200])
        cap: dict[str, Any] = {}
        saved = X.execute_due

        def fake_due(code, run, g, cl, *, keys, now, only=None, notify=None):
            cap["only"] = None if only is None else list(only)
            return []
        X.execute_due = fake_due
        try:
            with fakes.no_network(), _Patched("ReadTimeout"):
                s5 = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=90))
                R.cycle(s5, client=client, mailbox=R.GmailMailClient(fakes.FAKE_MAILBOX))
        finally:
            X.execute_due = saved
        down = {aid for aid, x in s5.ledger.actions.items() if x.proposal.direction is T.Direction.DOWN}
        h.check("M1 hết giờ đọc Gmail: executor chỉ được chạy lệnh chiều GIẢM",
                cap.get("only") is not None and set(cap["only"]) <= (down | {R._NO_ACTION_ID}), str(cap))


# ----------------------------------------------------------------------------- M2 một thư đọc lỗi
class _GetFails(fakes.FakeMailbox):
    """Liệt kê được; get_message ném với thư trong `broken` (MailboxError hoặc lỗi lạ)."""

    def __init__(self, *a: Any, **k: Any) -> None:
        super().__init__(*a, **k)
        self.broken: dict[str, BaseException] = {}

    def get_message(self, message_id: str) -> T.InboundMail:
        if message_id in self.broken:
            raise self.broken[message_id]
        return super().get_message(message_id)


def _t_get_fail(h: Harness, tmp: Path) -> None:
    from uac_autopilot import approvals as A
    from uac_autopilot import executor as X
    E, R, AX = _E(), _R(), _AX()
    d, pol, ctl = AX._directory(), AX._policy(), AX._control()

    def inbox(kind: BaseException) -> tuple[list[dict], list[str]]:
        box = _GetFails()
        m1 = box.add_reply(from_addr="nhanvien@example.test", text="DUNG ZZ", thread_id="t-new",
                           received_at=AX.NOW - timedelta(minutes=9))
        m2 = box.add_reply(from_addr=LEAD1, text="DUNG ZZ", thread_id="t", received_at=AX.NOW - timedelta(minutes=8))
        m3 = box.add_reply(from_addr=LEAD2, text="cảm ơn", thread_id="t", received_at=AX.NOW - timedelta(minutes=7))
        box.broken[m2.message_id] = kind
        lines = A.process_inbox(CODE, box, ledger=T.LedgerState(product=CODE), directory=d, policy=pol, keys=AX.KEYS,
                                now=AX.NOW, thread_ids=["t"], control=ctl)
        shas = [A._sha(m.message_id) for m in (m1, m2, m3)]
        return lines, shas
    mb = T.MailboxError("Hộp thư bot: Gmail báo lỗi (401)", origin="SystemExit", status=401)
    lines, shas = inbox(mb)
    un = A.unreadable_lines(lines)
    seen = A.seen_from_lines(lines)
    h.check("M2 process_inbox: thư đọc lỗi → dòng MAIL_UNREADABLE (không message_id → lượt sau đọc lại); thư đọc được "
            "trước đó vẫn áp (KILL)", len(un) == 1 and "message_id_sha256" not in (un[0].get("detail") or {})
            and "KILL" in _evs(lines) and shas[0] in seen and shas[1] not in seen, str(lines)[:400])
    h.check("M2 process_inbox: hộp thư hỏng (MailboxError) → thôi đọc tiếp lượt này (một dòng, không lặp mỗi thư)",
            shas[2] not in seen and len(un) == 1, str(seen))
    lines2, shas2 = inbox(KeyError("payload"))
    h.check("M2 process_inbox: thư hỏng riêng lẻ (lỗi lạ) → đọc tiếp thư sau, vẫn có dòng MAIL_UNREADABLE",
            len(A.unreadable_lines(lines2)) == 1 and shas2[2] in A.seen_from_lines(lines2), str(lines2)[:300])
    # trọn lượt: thư DUYỆT lệnh giảm đọc được + thư DUNG đọc lỗi
    with fakes.fake_root(tmp / "m2", control_mode="APPROVE") as fr:
        E._scenario(fr, E.AS_OF)
        E._activate(fr, "APPROVE")
        client, box = E._client(), _GetFails()
        s1 = E._session(T.RunSlot.MAIN, E.NOW)
        out1 = R.cycle(s1, client=client, mailbox=box)
        act = E._find(out1["analysis"].actions, "501", T.RuleId.R6_PULL_TO_CAP)
        if act is None:
            h.check("M2 có đề xuất giảm 501 để thử", False)
            return
        tok = R.tokens_for(s1, [s1.ledger.actions[act.action_id]])[act.action_id]
        box.add_reply(from_addr=E.LEAD1, text=f"DUYET {act.action_id} {tok}", thread_id=E._thread(s1),
                      received_at=E.NOW + timedelta(minutes=10))
        dung = box.add_reply(from_addr=E.LEAD2, text=f"DUNG {CODE}", thread_id=E._thread(s1),
                             received_at=E.NOW + timedelta(minutes=11))
        box.broken[dung.message_id] = T.MailboxError("Hộp thư bot: Gmail báo lỗi (403) ở messages/x",
                                                     origin="SystemExit", status=403)
        n0 = len(box.sent)
        cap: dict[str, Any] = {}
        saved = X.execute_due

        def spy_due(code, run, g, cl, *, keys, now, only=None, notify=None):
            cap["only"] = None if only is None else list(only)
            return saved(code, run, g, cl, keys=keys, now=now, only=only, notify=notify)
        X.execute_due = spy_due
        try:
            s2 = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=30))
            try:
                out2 = R.cycle(s2, client=client, mailbox=box)
            except BaseException as exc:  # noqa: BLE001
                out2 = {"crash": f"{type(exc).__name__}: {exc}"}
        finally:
            X.execute_due = saved
        res = {r.action_id: r.state for r in out2.get("results") or []}
        h.check("M2 một thư đọc lỗi: lượt CHỈ GIẢM (executor lọc theo chiều giảm), lệnh giảm vừa duyệt vẫn chạy",
                "crash" not in out2 and s2.mailbox_down and cap.get("only") is not None
                and act.action_id in cap["only"] and res.get(act.action_id) is T.ActionState.EXECUTED,
                f"{out2.get('crash')} only={cap.get('only')} res={res}")
        h.check("M2 một thư đọc lỗi: cảnh báo P1 MAILBOX_UNAVAILABLE (lượt + sổ), không còn chỉ là ghi chú P2",
                any(a.get("code") == R.MAILBOX_ALERT and a.get("p") == "P1" for a in s2.alerts)
                and any(x.get("event") == "ALERT" and (x.get("detail") or {}).get("code") == R.MAILBOX_ALERT
                        and (x.get("detail") or {}).get("p") == "P1" for x in s2.lines), str(s2.alerts)[:300])
        new = [str(s["msg"]["Subject"]) for s in box.sent[n0:]]
        h.check("M2 lượt chỉ giảm: không gửi thư nào ngoài MỘT thư cảnh báo (không biên nhận)",
                len(new) == 1 and "CANH-BAO" in new[0], str(new))
        box.broken.clear()
        s3 = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=60))
        R.read_inbox(s3, box)
        h.check("M2 lượt sau đọc được thư DUNG (chưa bị đánh dấu đã đọc) → DỪNG; hộp thư ổn → không còn chỉ giảm",
                any(x.get("event") == "KILL" for x in s3.lines[len(s2.lines):]) and not s3.mailbox_down,
                f"down={s3.mailbox_down!r} new={[x.get('event') for x in s3.lines[len(s2.lines):]]}")


# ----------------------------------------------------------------------------- M3 bậc trong control cho mọi lệnh
def _t_control_tier(h: Harness, tmp: Path) -> None:
    from uac_autopilot import approvals as A
    AX = _AX()
    NOW, KEYS = AX.NOW, AX.KEYS
    pol, ctl = AX._policy(), AX._control()
    brake = AX._action("GA-ZZ-20261106-01", AX._proposal("501", T.Field.DAILY_BUDGET, 1500.0, 1000.0,
                                                         rule=T.RuleId.R1_BRAKE),
                       cls=T.ActionClass.T1, state=T.ActionState.PENDING_APPROVAL)
    auto = AX._action("GA-ZZ-20261106-02", AX._proposal("502", T.Field.DAILY_BUDGET, 1500.0, 1650.0),
                      cls=T.ActionClass.AUTO, state=T.ActionState.PENDING_VETO)
    done = AX._action("GA-ZZ-20261106-03", AX._proposal("503", T.Field.DAILY_BUDGET, 1500.0, 1650.0),
                      cls=T.ActionClass.T1, state=T.ActionState.EXECUTED, executed_at=NOW - timedelta(hours=2))
    tok_duyet = A.issue_token(A.action_scope(brake, T.ApprovalVerb.DUYET, ttl_hours=24), KEYS["approval"])
    tok_hoan = A.issue_token(A.action_scope(done, T.ApprovalVerb.HOAN, ttl_hours=24), KEYS["approval"])

    def mail(addr: str) -> T.InboundMail:
        return T.InboundMail(message_id=f"<m-{addr}@x>", thread_id="t", received_at=NOW, from_addr=addr, subject="Re",
                             text="", html="", headers=[])

    def run(cmd: T.ApprovalCommand, handle: str, tier: T.ActionClass, control: Any = "DEFAULT") -> list[dict]:
        st = AX._state(copy.deepcopy(brake), copy.deepcopy(auto), copy.deepcopy(done))
        snd = T.SenderCheck(ok=True, handle=handle, max_tier=tier)
        return A.apply_command(cmd, snd, product=CODE, ledger=st, keys=KEYS, now=NOW, mail=mail(handle), policy=pol,
                               control=ctl if control == "DEFAULT" else control)
    cmds = {
        "DUYET": T.ApprovalCommand(verb=T.ApprovalVerb.DUYET, target=brake.action_id, token=tok_duyet),
        "TUCHOI": T.ApprovalCommand(verb=T.ApprovalVerb.TUCHOI, target=brake.action_id, reason="thử"),
        "VETO": T.ApprovalCommand(verb=T.ApprovalVerb.VETO, target=auto.action_id),
        "HOAN": T.ApprovalCommand(verb=T.ApprovalVerb.HOAN, target=done.action_id, token=tok_hoan),
    }
    effect = {"DUYET": "APPROVED", "TUCHOI": "REJECTED", "VETO": "VETOED", "HOAN": "PROPOSED"}
    for verb, cmd in cmds.items():
        bad = run(cmd, "ZzCmo", T.ActionClass.T2)
        good = run(cmd, "ZzLead1", T.ActionClass.T1)
        h.check(f"M3 {verb} của người CHỈ có trong danh bạ (T2, không có trong control) → TIER_TOO_LOW, không đổi trạng "
                "thái", _codes(bad) == ["TIER_TOO_LOW"] and effect[verb] not in _evs(bad)
                and "approver_tiers" in str(bad), str(bad)[:300])
        h.check(f"M3 {verb} của người duyệt trong control (T1) → {effect[verb]}", effect[verb] in _evs(good),
                str(good)[:300])
    h.check("M3 TUCHOI một PHANH của người ngoài control không ghi hạn chặn đề xuất lại (G13 không bị lợi dụng)",
            not any((ln.get("detail") or {}).get("suppress_until") for ln in run(cmds["TUCHOI"], "ZzCmo",
                                                                                   T.ActionClass.T2)))
    nc = run(cmds["DUYET"], "ZzLead1", T.ActionClass.T1, control=None)
    h.check("M3 không có control → DUYET bị từ chối (fail-closed)", _codes(nc) == ["TIER_TOO_LOW"]
            and "APPROVED" not in _evs(nc), str(nc)[:200])
    # bậc control thấp hơn bậc danh bạ: control quyết
    t2 = dataclasses.replace(brake, classification=T.Classification(T.ActionClass.T2))
    tok_t2 = A.issue_token(A.action_scope(t2, T.ApprovalVerb.DUYET, ttl_hours=24), KEYS["approval"])
    st = AX._state(t2)
    low = A.apply_command(T.ApprovalCommand(verb=T.ApprovalVerb.DUYET, target=t2.action_id, token=tok_t2),
                          T.SenderCheck(ok=True, handle="ZzLead1", max_tier=T.ActionClass.T3), product=CODE, ledger=st,
                          keys=KEYS, now=NOW, mail=mail(LEAD1), policy=pol, control=ctl)
    h.check("M3 danh bạ T3 nhưng control chỉ T1 → không duyệt được mục T2 (control quyết)",
            _codes(low) == ["TIER_TOO_LOW"] and "chỉ có lớp T1" in str(low), str(low)[:300])
    tiep = run(T.ApprovalCommand(verb=T.ApprovalVerb.TIEPTUC, target=CODE, token="ABCDEFGHJK"), "ZzCmo",
               T.ActionClass.T2)
    h.check("M3 TIEPTUC của người chỉ có trong danh bạ → TIER_TOO_LOW (giữ như cũ)", _codes(tiep) == ["TIER_TOO_LOW"])
    dung = run(T.ApprovalCommand(verb=T.ApprovalVerb.DUNG, target=CODE), "ZzCmo", T.ActionClass.T2)
    h.check("M3 DUNG của người chỉ có trong danh bạ → vẫn DỪNG (an toàn)", "KILL" in _evs(dung), str(dung)[:200])
    dh_bad = run(T.ApprovalCommand(verb=T.ApprovalVerb.DUNG_HOAN, target=CODE), "ZzCmo", T.ActionClass.T2)
    h.check("M3 DUNG HOAN của người ngoài control → DỪNG + cảnh báo, KHÔNG dựng lệnh hoàn",
            "KILL" in _evs(dh_bad) and "PROPOSED" not in _evs(dh_bad)
            and "STOP_ROLLBACK_NOT_APPROVER" in _codes(dh_bad)
            and not any((ln.get("detail") or {}).get("stop_rollback") for ln in dh_bad), str(dh_bad)[:300])
    dh_ok = run(T.ApprovalCommand(verb=T.ApprovalVerb.DUNG_HOAN, target=CODE), "ZzLead1", T.ActionClass.T1)
    h.check("M3 DUNG HOAN của người duyệt trong control → DỪNG + lệnh hoàn lần tăng đã chạy",
            "KILL" in _evs(dh_ok) and any(ln.get("event") == "PROPOSED" and ln.get("parent_id") == done.action_id
                                          for ln in dh_ok), str(dh_ok)[:300])
    st_a = AX._state(copy.deepcopy(brake))
    amend_bad = A.apply_amend(cmds["DUYET"], 1200.0, T.SenderCheck(ok=True, handle="ZzCmo", max_tier=T.ActionClass.T2),
                              product=CODE, ledger=st_a, keys=KEYS, now=NOW, mail=mail(CMO), policy=pol, control=ctl)
    amend_ok = A.apply_amend(cmds["DUYET"], 1200.0, T.SenderCheck(ok=True, handle="ZzLead1", max_tier=T.ActionClass.T1),
                             product=CODE, ledger=AX._state(copy.deepcopy(brake)), keys=KEYS, now=NOW, mail=mail(LEAD1),
                             policy=pol, control=ctl)
    h.check("M3 đổi mức (câu tự nhiên) của người ngoài control → TIER_TOO_LOW, mục không bị thay",
            _codes(amend_bad) == ["TIER_TOO_LOW"] and "SUPERSEDED" not in _evs(amend_bad), str(amend_bad)[:200])
    h.check("M3 đổi mức của người duyệt trong control qua được cổng bậc", "TIER_TOO_LOW" not in _codes(amend_ok),
            str(amend_ok)[:200])
    # trọn đường thư: ZzCmo (danh bạ T2 ALL) trả lời TUCHOI trên luồng bot
    raw = fakes.sample_approvers()
    raw["approvers"]["ZzCmo"] = {"emails": [CMO], "max_tier": "T2", "products": ["ALL"]}
    d = T.ApproversDirectory(allowed_domains=raw["allowed_domains"], approvers={
        k: T.ApproverEntry(handle=k, emails=v["emails"], max_tier=T.ActionClass(v["max_tier"]), products=v["products"])
        for k, v in raw["approvers"].items()}, sha="d" * 64)
    box = fakes.FakeMailbox()
    box.add_reply(from_addr=CMO, text=f"TUCHOI {brake.action_id} không cần", thread_id="t",
                  received_at=NOW - timedelta(minutes=5))
    box.add_reply(from_addr=CMO, text=f"DUYET {brake.action_id} {tok_duyet}", thread_id="t",
                  received_at=NOW - timedelta(minutes=4))
    box.add_reply(from_addr=LEAD1, text=f"DUYET {brake.action_id} {tok_duyet}", thread_id="t",
                  received_at=NOW - timedelta(minutes=3))
    lines = A.process_inbox(CODE, box, ledger=AX._state(copy.deepcopy(brake)), directory=d, policy=pol, keys=KEYS,
                            now=NOW, thread_ids=["t"], control=ctl)
    appr = [ln for ln in lines if ln.get("event") == "APPROVED"]
    h.check("M3 qua thư: TUCHOI / DUYET của người ngoài control bị từ chối, người duyệt thật vẫn DUYỆT được phanh",
            "REJECTED" not in _evs(lines) and len(appr) == 1 and (appr[0].get("approval") or {}).get("by") == "ZzLead1"
            and _codes(lines).count("TIER_TOO_LOW") == 2, str([(ln.get("event"), _codes([ln])) for ln in lines]))


# ----------------------------------------------------------------------------- M4 một hộp thư bot cho hai sản phẩm
def _t_shared(h: Harness, tmp: Path) -> None:
    from uac_autopilot import approvals as A
    AX = _AX()
    NOW, KEYS = AX.NOW, AX.KEYS
    d, pol = AX._directory(), AX._policy()
    ctl_zz = AX._control()
    ctl_yy = dataclasses.replace(AX._control(), product=OTHER)
    a_zz = AX._action("GA-ZZ-20261106-11", AX._proposal("501", T.Field.DAILY_BUDGET, 1500.0, 1200.0,
                                                        rule=T.RuleId.R6_PULL_TO_CAP),
                      cls=T.ActionClass.T1, state=T.ActionState.PENDING_APPROVAL)
    a_yy = AX._action("GA-YY-20261106-11", dataclasses.replace(
        AX._proposal("601", T.Field.DAILY_BUDGET, 1500.0, 1200.0, rule=T.RuleId.R6_PULL_TO_CAP), product=OTHER),
                      cls=T.ActionClass.T1, state=T.ActionState.PENDING_APPROVAL)
    tok_zz = A.issue_token(A.action_scope(a_zz, T.ApprovalVerb.DUYET, ttl_hours=24), KEYS["approval"])
    tok_yy = A.issue_token(A.action_scope(a_yy, T.ApprovalVerb.DUYET, ttl_hours=24), KEYS["approval"])
    codes = {CODE, OTHER}
    sub_yy = f"Re: [UAC-DUYET] {OTHER} 06/11 — 1 đề xuất"
    sub_zz = f"Re: [UAC-DUYET] {CODE} 06/11 — 1 đề xuất"

    def read(box: fakes.FakeMailbox, code: str, *, cds: Optional[set] = None, use_codes: bool = True) -> list[dict]:
        if code == CODE:
            st, ctl, threads = AX._state(copy.deepcopy(a_zz)), ctl_zz, ["t-zz"]
        else:
            st, ctl, threads = T.LedgerState(product=OTHER, actions={a_yy.action_id: copy.deepcopy(a_yy)}), ctl_yy, \
                ["t-yy", "t-yy-act"]
        return A.process_inbox(code, box, ledger=st, directory=d, policy=pol, keys=KEYS, now=NOW, thread_ids=threads,
                               control=ctl, codes=(cds or codes) if use_codes else None)
    box = fakes.FakeMailbox()
    m = [box.add_reply(from_addr=LEAD1, text=f"DUYET {a_zz.action_id} {tok_zz}", thread_id="t-zz", subject=sub_zz,
                       received_at=NOW - timedelta(minutes=10)),
         box.add_reply(from_addr=LEAD2, text=f"DUYET {a_yy.action_id} {tok_yy}", thread_id="t-yy", subject=sub_yy,
                       received_at=NOW - timedelta(minutes=9)),
         box.add_reply(from_addr="nhanvien@example.test", text=f"DUNG {OTHER}", thread_id="t-new", subject="dừng",
                       received_at=NOW - timedelta(minutes=8)),
         box.add_reply(from_addr=LEAD2, text="TUCHOI GA-YY-20261106-12 chưa ổn", thread_id="t-yy", subject=sub_yy,
                       received_at=NOW - timedelta(minutes=7)),
         box.add_reply(from_addr=LEAD2, text=f"KICHHOAT {OTHER} ABCDEFGHJK", thread_id="t-yy-act",
                       subject=f"Re: [UAC-DUYET] {OTHER} — mã kích hoạt (thư 2/2)", received_at=NOW - timedelta(minutes=6)),
         box.add_reply(from_addr=LEAD2, text="ok cảm ơn nhé", thread_id="t-yy", subject=sub_yy,
                       received_at=NOW - timedelta(minutes=5))]
    zz = read(box, CODE)
    seen = A.seen_from_lines(zz)
    h.check("M4 ZZ đọc hộp thư chung: lệnh của ZZ áp (APPROVED), KHÔNG cảnh báo P1 nào (không SENDER_REJECTED)",
            [ln.get("action_id") for ln in zz if ln.get("event") == "APPROVED"] == [a_zz.action_id] and not _p1(zz),
            str([(ln.get("event"), _codes([ln])) for ln in zz]))
    h.check("M4 ZZ: thư của YY (DUYET, DUNG YY, TUCHOI, KICHHOAT YY, câu tự nhiên trên luồng YY) → P3 OTHER_PRODUCT, "
            "không DỪNG ZZ, mọi thư đánh dấu đã đọc",
            _codes(zz).count(A.OTHER_PRODUCT) == 5 and "KILL" not in _evs(zz)
            and all(A._sha(x.message_id) in seen for x in m)
            and all((ln.get("detail") or {}).get("p") == "P3" for ln in zz if _codes([ln]) == [A.OTHER_PRODUCT]),
            str([(ln.get("event"), _codes([ln])) for ln in zz]))
    yy = read(box, OTHER)
    h.check("M4 YY đọc cùng hộp thư: lệnh của YY áp (APPROVED + DỪNG YY), thư của ZZ → P3 OTHER_PRODUCT, không "
            "SENDER_REJECTED",
            [ln.get("action_id") for ln in yy if ln.get("event") == "APPROVED"] == [a_yy.action_id]
            and "KILL" in _evs(yy) and _codes(yy).count(A.OTHER_PRODUCT) == 1
            and "SENDER_REJECTED" not in _codes(yy), str([(ln.get("event"), _codes([ln])) for ln in yy]))
    b2 = fakes.FakeMailbox()
    b2.add_reply(from_addr="nhanvien@example.test", text="DUNG ALL", thread_id="t-new", received_at=NOW)
    h.check("M4 DUNG ALL trên hộp thư chung → cả hai sản phẩm DỪNG (như cũ)",
            "KILL" in _evs(read(b2, CODE)) and "KILL" in _evs(read(b2, OTHER)))
    b3 = fakes.FakeMailbox()
    b3.add_reply(from_addr=LEAD1, text=f"DUYET {a_zz.action_id} {tok_zz}", thread_id="t-yy", subject=sub_yy,
                 received_at=NOW)
    own = read(b3, CODE)
    h.check("M4 lệnh của ZZ gửi nhầm luồng YY → ZZ vẫn từ chối P1 SENDER_REJECTED (xử lý của sản phẩm mình không đổi)",
            "SENDER_REJECTED" in _p1(own) and "APPROVED" not in _evs(own), str(own)[:300])
    b4 = fakes.FakeMailbox()
    b4.add_reply(from_addr=LEAD2, text=f"DUYET {a_yy.action_id} {tok_yy}\n\nThôi dừng lại hết đi", thread_id="t-yy",
                 subject=sub_yy, received_at=NOW)
    z4, y4 = read(b4, CODE), read(b4, OTHER)
    h.check("M4 thư YY có 'dừng' cạnh dòng lệnh: YY DỪNG + không DUYỆT; ZZ không dừng (luồng của YY, không ghi mã ZZ)",
            "KILL" in _evs(y4) and "APPROVED" not in _evs(y4) and "KILL" not in _evs(z4) and not _p1(z4),
            f"zz={_evs(z4)} yy={_evs(y4)}")
    b5 = fakes.FakeMailbox()
    b5.add_reply(from_addr=LEAD2, text=f"DUYET {a_yy.action_id} {tok_yy}\n\nDừng tất cả sản phẩm", thread_id="t-yy",
                 subject=sub_yy, received_at=NOW)
    z5 = read(b5, CODE)
    h.check("M4 thư YY có 'dừng tất cả sản phẩm' → ZZ cũng DỪNG (ALL)",
            any(ln.get("event") == "KILL" and (ln.get("detail") or {}).get("scope") == "ALL" for ln in z5), str(z5)[:300])
    b6 = fakes.FakeMailbox()
    b6.add_reply(from_addr=LEAD2, text=f"DUYET GA-QQ-20261106-01 {tok_yy}", thread_id="t-yy", subject=sub_yy,
                 received_at=NOW)
    h.check("M4 mã sản phẩm lạ (không có trong sổ) → không coi là sản phẩm khác, báo như cũ",
            A.OTHER_PRODUCT not in _codes(read(b6, CODE)))
    h.check("M4 không có danh sách mã sản phẩm → xử lý như cũ (không bỏ im)",
            "SENDER_REJECTED" in _codes(read(box, CODE, use_codes=False)))
    # trọn đường run.read_inbox: mã sản phẩm đọc từ sổ (gốc giả có ZZ + YY)
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "m4", control_mode="APPROVE"):
        sess = E._session(T.RunSlot.POLL, E.NOW)
        bx = fakes.FakeMailbox()
        bx.add_reply(from_addr=E.LEAD1, text=f"DUYET GA-{OTHER}-20261104-01 ABCDEFGHJK", thread_id="thread-of-yy",
                     subject=sub_yy, received_at=E.NOW - timedelta(minutes=5))
        n0 = len(sess.lines)
        R.read_inbox(sess, bx)
        new = sess.lines[n0:]
        h.check("M4 run.read_inbox (mã sản phẩm từ config/projects.json): DUYET của YY trên luồng YY → P3 OTHER_PRODUCT, "
                "không P1, lượt không chỉ giảm",
                _codes(new) == [A.OTHER_PRODUCT] and not _p1(new) and not sess.mailbox_down,
                str([(x.get("event"), _codes([x])) for x in new]))


# ----------------------------------------------------------------------------- M5 Authentication-Results
def _t_auth(h: Harness, tmp: Path) -> None:
    from uac_autopilot import approvals as A
    AX = _AX()
    d, pol = AX._directory(), AX._policy()
    D = DOM
    legit = (f"mx.google.com; dkim=pass header.i=@{D} header.s=google header.b=AbCd12; spf=pass (google.com: domain "
             f"of lead1@{D} designates 209.85.220.41 as permitted sender) smtp.mailfrom=lead1@{D}; dmarc=pass "
             f"(p=NONE sp=NONE dis=NONE) header.from={D}")

    def chk(auth: list[str], *, dkim_d: Optional[str] = D) -> T.SenderCheck:
        hdrs = [("From", LEAD1), ("Subject", "Re: [UAC-DUYET]"), ("Message-ID", f"<a-{len(auth)}@{D}>")]
        hdrs += [("Authentication-Results", a) for a in auth]
        if dkim_d:
            hdrs.append(("DKIM-Signature", f"v=1; a=rsa-sha256; d={dkim_d}; s=s1; b=fake"))
        mail = T.InboundMail(message_id=f"a-{len(auth)}", thread_id="t", received_at=AX.NOW, from_addr=LEAD1,
                             subject="Re: [UAC-DUYET]", text="", html="", headers=hdrs)
        return A.verify_sender(mail, d, product=CODE, thread_ids=["t"], policy=pol)

    def auth_reasons(sc: T.SenderCheck) -> str:
        return " | ".join(r for r in sc.reasons if r.startswith(A.R_AUTH))
    ok = chk([legit])
    h.check("M5 header Gmail thật (chú thích, header.s/b) → đạt", ok.ok and ok.handle == "ZzLead1", str(ok.reasons))
    arc = legit.replace("; spf=pass", f"; arc=pass (i=1 spf=pass spfdomain={D} dkim=pass dkdomain={D} dmarc=pass "
                                      f"fromdomain={D}); spf=pass", 1)
    h.check("M5 có ARC (chú thích chứa spf=pass dkim=pass …) → vẫn đạt (không từ chối nhầm)", chk([arc]).ok,
            str(chk([arc]).reasons))
    hd = f"mx.google.com; dkim=pass header.d={D} header.s=s1; spf=pass smtp.mailfrom={D}"
    h.check("M5 DKIM căn chỉnh qua header.d → đạt", chk([hd]).ok, str(chk([hd]).reasons))
    smug = (f'mx.google.com; spf=pass (google.com: domain of "x;dkim=pass header.d={D};spf=pass smtp.mailfrom={D} x"'
            f'@evil.test designates 1.2.3.4 as permitted sender) smtp.mailfrom="x;dkim=pass header.d={D};spf=pass '
            f'smtp.mailfrom={D} x"@evil.test')
    res = A._ar_results(smug) or []
    h.check("M5 'dkim=pass header.d=<công ty>' chèn trong chuỗi + chú thích của người gửi KHÔNG thành kết quả",
            [m for m, _, _ in res] == ["spf"] and res[0][2].get("smtp.mailfrom", [""])[0].endswith("@evil.test"),
            str(res))
    s1 = chk([smug])
    h.check("M5 người gửi chèn kết quả giả (DKIM-Signature d=<công ty> giả, SPF evil) → từ chối AUTH",
            not s1.ok and "DKIM" in auth_reasons(s1) and "SPF" in auth_reasons(s1), str(s1.reasons))
    paren = (f'mx.google.com; spf=pass (google.com: domain of "x) ; dkim=pass header.d={D} ; spf=pass '
             f'smtp.mailfrom={D} ; ("@evil.test designates 1.2.3.4 as permitted sender) smtp.mailfrom="x) ; '
             f'dkim=pass header.d={D} ; ("@evil.test')
    s2 = chk([paren])
    h.check("M5 ngoặc chèn qua chuỗi của người gửi (header đọc ra hai nghĩa) → từ chối", not s2.ok
            and "hai nghĩa" in auth_reasons(s2), str(s2.reasons))
    s3 = chk([legit.replace("dmarc=pass", "dmarc=fail")])
    h.check("M5 dkim/spf đạt nhưng dmarc=fail tường minh → từ chối", not s3.ok and "DMARC" in auth_reasons(s3),
            str(s3.reasons))
    s3b = chk([legit.replace("dmarc=pass (p=NONE sp=NONE dis=NONE)", "dmarc=fail (dmarc=pass header.from=x)")])
    h.check("M5 'dmarc=pass' nằm trong chú thích không che được dmarc=fail", not s3b.ok and "DMARC" in auth_reasons(s3b))
    s4 = chk([legit.replace("; spf=pass", "; dkim=fail header.i=@list.other.test; spf=pass", 1)])
    h.check("M5 có một kết quả dkim=fail tường minh (kể cả domain khác) → từ chối", not s4.ok
            and "fail" in auth_reasons(s4), str(s4.reasons))
    s5 = chk([legit.replace("mx.google.com;", f"mx.google.com; dkim=neutral (no key) header.i=@{D};", 1)])
    h.check("M5 chữ ký DKIM của domain người gửi không đạt (neutral) dù có chữ ký khác đạt → từ chối", not s5.ok,
            str(s5.reasons))
    s6 = chk([legit + "; spf=pass smtp.mailfrom=evil.test"])
    h.check("M5 nhiều kết quả spf trong một header → từ chối", not s6.ok and "nhiều kết quả" in auth_reasons(s6))
    top_fail = legit.replace("dkim=pass", "dkim=fail")
    s7 = chk([top_fail, legit])
    h.check("M5 chỉ tin header TRÊN CÙNG: header dưới (người gửi chèn) ghi pass không cứu header trên fail", not s7.ok,
            str(s7.reasons))
    s8 = chk([f"dkim=pass header.i=@{D}; spf=pass smtp.mailfrom={D}"])
    h.check("M5 header trên cùng thiếu tên máy chủ nhận → từ chối", not s8.ok and "sai dạng" in auth_reasons(s8))
    s9 = chk([f"mx.google.com; dkim=pass (oops header.i=@{D}; spf=pass smtp.mailfrom={D}"])
    h.check("M5 header ngoặc không đóng → từ chối", not s9.ok and "sai dạng" in auth_reasons(s9))
    s10 = chk([legit], dkim_d="evil.test")
    h.check("M5 DKIM-Signature không mang d=<domain người gửi> → từ chối (giữ như cũ)", not s10.ok)
    s11 = chk([f"mx.google.com; spf=pass (domain of x;dkim=pass header.d={D}@evil.test) smtp.mailfrom=x@evil.test"])
    h.check("M5 chữ 'dkim=pass' trong chú thích không ngoặc kép → không thành kết quả, từ chối", not s11.ok
            and "DKIM" in auth_reasons(s11))


# ----------------------------------------------------------------------------- M6 preflight handle của control
def _t_preflight(h: Harness, tmp: Path) -> None:
    from uac_autopilot import approvals as A
    E, R, AX = _E(), _R(), _AX()
    d, ctl = AX._directory(), AX._control()
    h.check("M6 control khớp danh bạ → preflight_control_people sạch", A.preflight_control_people(d, ctl, CODE) == [])
    bad = dataclasses.replace(ctl, approver_tiers={"T1": ["ZzLead1"], "T2": ["ZzLead2", "ZzGhost"], "T3": ["ZzOwner"]},
                              recipients={"to": ["ZzLead1"], "cc": ["ZzTypo"], "t3_cc": ["ZzOwner"]})
    out = A.preflight_control_people(d, bad, CODE)
    h.check("M6 handle approver_tiers / recipients không có trong danh bạ → nêu tên + hậu quả, không nêu email",
            any("`ZzGhost`" in p and "approver_tiers.T2" in p and "duyệt" in p for p in out)
            and any("`ZzTypo`" in p and "recipients.cc" in p and "không nhận được thư" in p for p in out)
            and not any(_EMAIL_RE.search(p) for p in out), str(out))
    d2 = dataclasses.replace(d, approvers={**d.approvers, "ZzLead1": dataclasses.replace(d.approvers["ZzLead1"],
                                                                                        products=[OTHER])})
    out2 = A.preflight_control_people(d2, ctl, CODE)
    h.check("M6 người duyệt trong control mà danh bạ không cho sản phẩm này → báo",
            any("`ZzLead1`" in p and CODE in p for p in out2), str(out2))
    h.check("M6 skip (người duyệt toàn cục đã báo ở preflight_people) / chưa có danh bạ → không lặp",
            A.preflight_control_people(d, bad, CODE, skip=["ZzGhost", "ZzTypo"]) == []
            and A.preflight_control_people(None, bad, CODE) == [])
    with fakes.fake_root(tmp / "m6", control_mode="SHADOW") as fr:
        raw = fakes.sample_control(CODE, mode="SHADOW")
        raw["approver_tiers"]["T2"] = ["ZzLead2", "ZzGhost"]
        raw["recipients"]["cc"] = ["ZzLead2", "ZzTypo"]
        fr.write_control(raw)
        probs = R.preflight(E._session(T.RunSlot.ADHOC, E.NOW))
        h.check("M6 run.preflight nêu handle control gõ sai", any("`ZzGhost`" in p for p in probs)
                and any("`ZzTypo`" in p for p in probs), str(probs)[:400])


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("mailbox_safety")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    for name, fn in (("lỗi Gmail → MailboxError", _t_transport), ("một thư đọc lỗi", _t_get_fail),
                     ("bậc trong control", _t_control_tier), ("hộp thư dùng chung", _t_shared),
                     ("Authentication-Results", _t_auth), ("preflight handle control", _t_preflight)):
        h.guarded(name, lambda fn=fn: fn(h, tmp))
    return h.result()
