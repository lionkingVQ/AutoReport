"""Selftest nhóm imap_mailbox — UAC Autopilot dùng hộp thư bot trên MÁY CHỦ THƯ NỘI BỘ (IMAP/SMTP) thay Gmail (16/11/2026).

Máy chủ IMAP / SMTP GIẢ trong bộ nhớ (autopilot_core._selftests.imapbox_fakes) — không mạng, không mật khẩu thật.

M1  chọn đường theo nhãn: có config/mail-imap-<nhãn>-credentials.json → ImapMailClient; không có → GmailMailClient (đường cũ);
    nhãn personal / rỗng → Gmail.
M2  đầu-cuối trên mail nội bộ: máy giữ khoá gửi thư đề nghị KICHHOAT 1/2 + 2/2 qua SMTP (To người T3, Cc always_cc, From = hộp
    bot, Message-ID bot giữ nguyên, id luồng "imap-…", nguồn Message-ID "built") → người T3 trả lời đúng luồng (In-Reply-To /
    References, Authentication-Results pass) → lượt POLL đọc thư qua IMAP → CONTROL_ACTIVATE → ACTIVE.
M3  DUNG qua mail nội bộ (kể cả ngoài luồng) → KILL; thư KHÔNG có Authentication-Results → bị từ chối (fail-closed), không dừng,
    không kích hoạt; thư do chính hộp bot gửi bị bỏ.
M4  lỗi hộp thư (mất kết nối / thiếu chìa / thư thường gửi từ hộp bot) → T.MailboxError, không thư nào lọt ra SMTP.
M5  preflight: máy chủ KHÔNG ghi Authentication-Results → vấn đề chặn; có pass → sạch; chưa có thư → thông tin.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import timedelta
from pathlib import Path
from typing import Any

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

CODE = fakes.FAKE_CODE
DOM = fakes.FAKE_DOMAIN
OWNER, BOSS, LEAD2 = f"owner@{DOM}", f"boss@{DOM}", f"lead2@{DOM}"
LABEL = fakes.FAKE_MAILBOX
BOT = fakes.FAKE_BOT
_TOKEN_IN = re.compile(rf"KICHHOAT {CODE} ([A-Z2-7]{{10}})")
CRED = {"email": BOT, "password": "pw-gia", "imap_host": "mx.example.test", "smtp_host": "mx.example.test"}


def _E():
    from uac_autopilot._selftests import selftest_e2e as E
    return E


def _R():
    from uac_autopilot import run as R
    return R


def _approvers() -> dict[str, Any]:
    raw = fakes.sample_approvers()
    raw["approvers"]["ZzBoss"] = {"emails": [BOSS], "max_tier": "T3", "products": ["ALL"]}
    return raw


def _core() -> dict[str, Any]:
    return fakes.sample_core_settings(super_approvers=("ZzBoss",), always_cc=("ZzBoss", "ZzLead2"))


def _text(msg: Any) -> str:
    return msg.get_body(preferencelist=("plain",)).get_content()


def _addrs(v: Any) -> set[str]:
    return {a.strip().lower() for a in str(v or "").split(",") if a.strip()}


def _write_cred(fr: Any, label: str = LABEL) -> Path:
    p = Path(fr.root) / "config" / f"mail-imap-{label}-credentials.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(CRED), encoding="utf-8")
    return p


def _client(fr: Any, srv: Any, smtp: Any, sess: Any = None, *, always_cc: Any = ()) -> Any:
    from autopilot_core import imapbox as IB
    R = _R()
    box = IB.ImapBox(LABEL, CRED, root=Path(fr.root), imap_connect=lambda c: srv, smtp_connect=lambda c: smtp)
    return R.ImapMailClient(LABEL, always_cc, box=box)


def _human(frm: str, body: str, mid: str, *, irt: str = "", auth: bool = True, subject: str = "Re: [UAC-KICH-HOAT] ZZ") -> bytes:
    from autopilot_core._selftests.imapbox_fakes import raw_mail
    extra = {"DKIM-Signature": f"v=1; a=rsa-sha256; d={DOM}; s=s1; b=fake"} if auth else None
    return raw_mail(frm=frm, subject=subject, body=body, mid=mid, to=BOT, irt=irt or None, refs=irt or None,
                    auth=fakes.AUTH_PASS.format(d=DOM) if auth else None, extra=extra)


def _t_select(h: Harness, tmp: Path) -> None:
    R = _R()
    with fakes.fake_root(tmp / "sel", control_mode="APPROVE") as fr:
        h.check("M1 chưa có chìa mail nội bộ → Gmail (đường cũ)", R.mail_backend(LABEL) == "gmail"
                and isinstance(R.make_mailbox(LABEL), R.GmailMailClient))
        _write_cred(fr)
        h.check("M1 có config/mail-imap-<nhãn>-credentials.json → mail nội bộ", R.mail_backend(LABEL) == "imap"
                and isinstance(R.make_mailbox(LABEL, ["a@x.test"]), R.ImapMailClient)
                and R.make_mailbox(LABEL, ["a@x.test"]).always_cc == ["a@x.test"])
        h.check("M1 nhãn khác (chưa có chìa) vẫn Gmail", R.mail_backend("nhan-khac") == "gmail")
        h.check("M1 nhãn personal / rỗng → Gmail", R.mail_backend("personal") == "gmail" and R.mail_backend("") == "gmail")
        addr, why = R._mailbox_address_or_why(LABEL)
        h.check("M1 install đọc địa chỉ hộp = email của chìa (không cần mạng)", addr == BOT.lower() and not why, f"{addr} {why}")


def _t_e2e(h: Harness, tmp: Path) -> None:
    from autopilot_core._selftests.imapbox_fakes import FakeImap, FakeSmtp
    from uac_autopilot import approvals as A
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "e2e", control_mode="APPROVE", approvers=_approvers(), core_settings=_core()) as fr:
        _write_cred(fr)
        srv, smtp = FakeImap(), FakeSmtp()
        s1 = E._session(T.RunSlot.ADHOC, E.NOW)
        client = _client(fr, srv, smtp, always_cc=R.always_cc_emails(s1))
        r = R.request_activation(s1, client)
        h.check("M2 gửi đề nghị KICHHOAT qua SMTP nội bộ (2 thư)", r["sent"] and len(smtp.sent) == 2, str(r))
        m1, m2 = smtp.sent[0]["msg"], smtp.sent[1]["msg"]
        h.check("M2 From = hộp bot, To = người T3, Cc = always_cc (không trùng To)",
                BOT.lower() in str(m2["From"]).lower() and _addrs(m2["To"]) == {OWNER, BOSS} and _addrs(m2["Cc"]) == {LEAD2},
                f"{m2['From']} | {m2['To']} | {m2['Cc']}")
        h.check("M2 Message-ID bot giữ nguyên (nhận diện được)", all(__import__("send_email").is_bot_message_id(m["Message-ID"])
                                                                    for m in (m1, m2)))
        req = [x for x in s1.lines if x.get("event") == "NOTIFIED" and (x.get("detail") or {}).get("kind")
               == A.ACTIVATION_REQUEST_KIND]
        d = (req[-1].get("detail") or {}) if req else {}
        h.check("M2 sổ: id luồng 'imap-…', nguồn Message-ID 'built', băm Message-ID khớp thư đã gửi",
                str(d.get("thread_id") or "").startswith("imap-") and d.get("msgid_source") == "built"
                and d.get("bot_msgid_sha256") == __import__("autopilot_core.nl_intent", fromlist=["x"]).msgid_sha(
                    str(m2["Message-ID"])), json.dumps(d)[:300])
        h.check("M2 Đã gửi được chép vào máy chủ (APPEND)", len(srv.appended) == 2)
        tok = (_TOKEN_IN.search(_text(m2)) or [None, ""])[1]
        mid2 = str(m2["Message-ID"]).strip()
        srv.add(_human(f"Boss <{BOSS}>", f"KICHHOAT {CODE} {tok}", f"<rep1@{DOM}>", irt=mid2), uid=21)
        sp = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=30))
        out = R.cycle(sp, mailbox=client)
        acts = [x for x in sp.lines if x.get("event") == "CONTROL_ACTIVATE"]
        h.check("M2 T3 trả lời đúng luồng → đọc qua IMAP → CONTROL_ACTIVATE → ACTIVE", bool(tok) and len(acts) == 1
                and sp.activation.status is T.ActivationStatus.ACTIVE,
                f"tok={tok!r} acts={len(acts)} {sp.activation.status.value} "
                f"{[(x.get('detail') or {}).get('code') for x in sp.lines if x.get('event') == 'ALERT'][:4]}")
        h.check("M2 người kích hoạt ghi đúng handle T3 (qua thư)", "ZzBoss" in str(sp.ledger.activated_by),
                str(sp.ledger.activated_by))


def _t_stop_and_failclosed(h: Harness, tmp: Path) -> None:
    from autopilot_core._selftests.imapbox_fakes import FakeImap, FakeSmtp, raw_mail
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "stop", control_mode="APPROVE", approvers=_approvers(), core_settings=_core()) as fr:
        _write_cred(fr)
        srv, smtp = FakeImap(), FakeSmtp()
        srv.add(raw_mail(frm=f"Bot <{BOT}>", subject="[UAC] tự gửi", body="DUNG ZZ", mid=f"<own@{DOM}>"), uid=30)
        srv.add(_human(f"Boss <{BOSS}>", f"DUNG {CODE}", f"<noauth@{DOM}>", auth=False, subject="Re: bất kỳ"), uid=31)
        sp = E._session(T.RunSlot.POLL, E.NOW)
        client = _client(fr, srv, smtp)
        R.cycle(sp, mailbox=client)
        rejected = [x for x in sp.lines if x.get("event") == "ALERT"
                    and (x.get("detail") or {}).get("code") in ("SENDER_REJECTED", "MAIL_PARSE")]
        h.check("M3 thư DUNG KHÔNG có Authentication-Results → từ chối (fail-closed), KHÔNG dừng", not sp.kill.active
                and bool(rejected), f"kill={sp.kill.active} alerts={[(x.get('detail') or {}).get('code') for x in sp.lines if x.get('event') == 'ALERT']}")
        h.check("M3 thư do chính hộp bot gửi bị bỏ (không đọc như lệnh)", not any("own@" in json.dumps(x) for x in sp.lines))
    with fakes.fake_root(tmp / "stop2", control_mode="APPROVE", approvers=_approvers(), core_settings=_core()) as fr:
        _write_cred(fr)
        srv, smtp = FakeImap(), FakeSmtp()
        srv.add(_human(f"Lead2 <{LEAD2}>", f"DUNG {CODE}", f"<dung1@{DOM}>", subject="Re: luồng khác"), uid=40)
        sp = E._session(T.RunSlot.POLL, E.NOW)
        R.cycle(sp, mailbox=_client(fr, srv, smtp))
        h.check("M3 DUNG hợp lệ (có Authentication-Results pass, ngoài luồng) → KILL, chế độ OFF",
                sp.kill.active and sp.kill.source == "email" and sp.mode is T.Mode.OFF, f"{sp.kill} {sp.mode.value}")


def _t_errors(h: Harness, tmp: Path) -> None:
    from autopilot_core import imapbox as IB
    from autopilot_core._selftests.imapbox_fakes import FakeImap, FakeSmtp
    import email.message
    import send_email as gm
    R = _R()
    with fakes.fake_root(tmp / "err", control_mode="APPROVE", approvers=_approvers(), core_settings=_core()) as fr:
        def boom(_c):
            raise OSError("mất mạng (giả)")
        box = IB.ImapBox(LABEL, CRED, root=Path(fr.root), imap_connect=boom, smtp_connect=lambda c: FakeSmtp())
        client = R.ImapMailClient(LABEL, box=box)
        try:
            client.list_messages("x")
            h.check("M4 mất kết nối → T.MailboxError", False)
        except T.MailboxError:
            h.check("M4 mất kết nối → T.MailboxError", True)
        c2 = R.ImapMailClient("chua-co-chia")
        try:
            c2.address()
            h.check("M4 thiếu chìa → T.MailboxError (nêu cách nối)", False)
        except T.MailboxError as exc:
            h.check("M4 thiếu chìa → T.MailboxError (nêu cách nối)", "imapbox.py login" in str(exc), str(exc)[:200])
        _write_cred(fr)
        smtp = FakeSmtp()
        c3 = _client(fr, FakeImap(), smtp)
        normal = email.message.EmailMessage()
        normal["To"] = "p@example.test"
        normal["Subject"] = "thư thường"
        normal[gm.SENDER_HEADER] = gm.sender_header_value(CODE, autopilot=False)
        normal.set_content("xin chào")
        try:
            c3.send(normal)
            h.check("M4 thư thường KHÔNG gửi được từ hộp bot", False)
        except T.MailboxError:
            h.check("M4 thư thường KHÔNG gửi được từ hộp bot", not smtp.sent)


def _t_preflight(h: Harness, tmp: Path) -> None:
    from autopilot_core._selftests.imapbox_fakes import FakeImap, FakeSmtp, raw_mail
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "pre", control_mode="APPROVE", approvers=_approvers(), core_settings=_core()) as fr:
        _write_cred(fr)
        s = E._session(T.RunSlot.ADHOC, E.NOW)
        srv = FakeImap()
        c = _client(fr, srv, FakeSmtp())
        block, info = R.imap_auth_problems(s, c)
        h.check("M5 chưa có thư nào từ người khác → chỉ thông tin (chưa đo được)", not block and info
                and "imapbox.py probe" in info[0], f"{block} {info}")
        srv.add(raw_mail(frm=f"A <a@{DOM}>", subject="x", body="y", mid=f"<n1@{DOM}>"), uid=1)
        block, info = R.imap_auth_problems(s, c)
        h.check("M5 máy chủ KHÔNG ghi Authentication-Results → vấn đề chặn (mọi lệnh sẽ bị từ chối)",
                len(block) == 1 and "KHÔNG ghi Authentication-Results" in block[0], f"{block} {info}")
        srv.add(_human(f"B <b@{DOM}>", "ok", f"<n2@{DOM}>"), uid=2)
        block, info = R.imap_auth_problems(s, c)
        h.check("M5 có Authentication-Results pass → sạch", not block and not info, f"{block} {info}")
        h.check("M5 hộp Gmail → không kiểm gì", R.imap_auth_problems(s, fakes.FakeMailbox()) == ([], []))
        probs = R.preflight(s, mailbox=_client(fr, FakeImap(), FakeSmtp()))
        h.check("M5 preflight không ném với hộp mail nội bộ", isinstance(probs, list))


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("imap_mailbox")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    with fakes.no_network():
        for name, fn in (("chọn đường", _t_select), ("đầu-cuối", _t_e2e), ("DUNG + fail-closed", _t_stop_and_failclosed),
                         ("lỗi hộp thư", _t_errors), ("preflight", _t_preflight)):
            h.guarded(name, lambda fn=fn: fn(h, tmp))
    return h.result()
