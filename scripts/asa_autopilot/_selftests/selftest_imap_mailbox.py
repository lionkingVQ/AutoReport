"""Selftest nhóm imap_mailbox — ASA Autopilot dùng hộp thư bot trên MÁY CHỦ THƯ NỘI BỘ (IMAP/SMTP) thay Gmail (16/11/2026).

Máy chủ IMAP / SMTP GIẢ trong bộ nhớ (autopilot_core._selftests.imapbox_fakes) — không mạng, không mật khẩu thật.

IM1  chọn đường theo nhãn: có config/mail-imap-<nhãn>-credentials.json → "imap"; không có → "gmail" (đường cũ); địa chỉ hộp bot =
     email của chìa (không cần mạng).
IM2  đọc: fetch_mail trên mail nội bộ trả InboundMail đủ (header xác thực trên cùng, luồng imap-…, In-Reply-To / References thô,
     bỏ thư do chính hộp bot gửi).
IM3  đầu-cuối: DUNG của người trong domain (Authentication-Results pass) qua mail nội bộ → KILL ngay trong lượt; thư KHÔNG có
     Authentication-Results → không dừng (fail-closed).
IM4  gửi: send_mail qua SMTP nội bộ — From = hộp bot, Message-ID bot giữ nguyên, nguồn "built", luồng imap-…; _deliver Cc
     always_cc ĐÚNG MỘT lần (lớp gửi không Cc lần nữa); thư thường / sản phẩm sai hộp bị từ chối, không thư nào lọt ra SMTP.
IM5  preflight: máy chủ KHÔNG ghi Authentication-Results → vấn đề chặn; có pass → sạch; chưa có thư → thông tin; nhãn Gmail → bỏ qua.
"""
from __future__ import annotations

import json
from datetime import timedelta
from pathlib import Path
from typing import Any

from asa_autopilot import fakes
from asa_autopilot import model as M
from asa_autopilot._selftests import CLAIMS, Harness

CODE = fakes.FAKE_CODE
DOM = fakes.FAKE_DOMAIN
LABEL = "botx"
BOT = f"bot@{DOM}"
AUTH_PASS = "mx.example.test; dkim=pass header.i=@{d}; spf=pass smtp.mailfrom={d}; dmarc=pass header.from={d}"
CRED = {"email": BOT, "password": "pw-gia", "imap_host": "mx.example.test", "smtp_host": "mx.example.test"}


def _E():
    from asa_autopilot._selftests import selftest_e2e as E
    return E


def _P():
    from asa_autopilot._selftests import selftest_people as P
    return P


def _world(fr: Any, *, cred: bool = True) -> None:
    """Nhãn hộp bot của sản phẩm = nhãn hợp lệ `botx` (gốc giả mặc định dùng địa chỉ làm nhãn) + chìa mail nội bộ."""
    pj = Path(fr.root) / "config" / "projects.json"
    d = json.loads(pj.read_text(encoding="utf-8"))
    d["projects"][CODE]["asa_autopilot_mailbox"] = LABEL
    pj.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    if cred:
        (Path(fr.root) / "config" / f"mail-imap-{LABEL}-credentials.json").write_text(json.dumps(CRED), encoding="utf-8")


def _box(fr: Any, srv: Any, smtp: Any) -> Any:
    from autopilot_core import imapbox as IB
    return IB.ImapBox(LABEL, CRED, root=Path(fr.root), imap_connect=lambda c: srv, smtp_connect=lambda c: smtp)


def _human(frm: str, body: str, mid: str, *, auth: bool = True, irt: str = "", subject: str = "Re: [ASA-BAO-CAO] ZZ") -> bytes:
    from autopilot_core._selftests.imapbox_fakes import raw_mail
    extra = {"DKIM-Signature": f"v=1; a=rsa-sha256; d={DOM}; s=s1; b=fake"} if auth else None
    return raw_mail(frm=frm, subject=subject, body=body, mid=mid, to=BOT, irt=irt or None, refs=irt or None,
                    auth=AUTH_PASS.format(d=DOM) if auth else None, extra=extra)


def _cycle(fr: Any, RUN: Any, now: Any) -> dict:
    from asa_autopilot.fake_client import FakeAsaClient
    E = _E()
    client = FakeAsaClient.from_facts(RUN.build_run(CODE, now=now).facts)
    return RUN.cycle(CODE, now=now, client=client, sleep=E._noop, worktree_ok=True, pull=False, narrate=False, force=True)


def _t_headers(h: Harness) -> None:
    """Lỗi cũ (cả đường Gmail): auth_headers* khởi tạo MỌI tên header xác thực với danh sách rỗng → bảng header gom cả
    khoá header người gửi của máy (gm.SENDER_HEADER) rỗng → verify_sender coi MỌI thư là "thư do máy dựng" và bỏ hết lệnh email."""
    from asa_autopilot import run as RUN
    from asa_autopilot.core import commands as C
    import send_email as gm
    ah = gm.auth_headers_from_pairs([("Authentication-Results", AUTH_PASS.format(d=DOM)), ("From", f"Lead <lead@{DOM}>"),
                                     ("Message-ID", f"<x@{DOM}>")])
    hd = RUN._headers_dict(ah)
    h.check("IM2 _headers_dict chỉ giữ header CÓ trong thư (không khoá rỗng của header người gửi của máy)",
            gm.SENDER_HEADER not in hd and hd.get("From") and "Authentication-Results" in hd, str(sorted(hd)))
    mail = C.InboundMail(from_addr=f"Lead <lead@{DOM}>", subject="Re: x", text="DUNG ZZ", headers=hd,
                         message_id=f"<x@{DOM}>", auth_results=ah["Authentication-Results"][0])
    ok, _handle, why = C.verify_sender(mail, {}, domains=[DOM], need_tier=None, product=CODE, bot_mailbox=BOT)
    h.check("IM2 thư người thật (có Authentication-Results pass) qua bảng header này được xác minh", ok, why)
    ah2 = gm.auth_headers_from_pairs([("Authentication-Results", AUTH_PASS.format(d=DOM)), ("From", f"Lead <lead@{DOM}>"),
                                      (gm.SENDER_HEADER, "send_email.py; product=ZZ; role=autopilot")])
    mail2 = C.InboundMail(from_addr=f"Lead <lead@{DOM}>", subject="x", text="DUNG ZZ", headers=RUN._headers_dict(ah2),
                          auth_results=ah2["Authentication-Results"][0])
    h.check("IM2 thư THẬT SỰ do máy dựng (có header người gửi của máy) vẫn bị loại", not C.verify_sender(
        mail2, {}, domains=[DOM], need_tier=None, product=CODE, bot_mailbox=BOT)[0])


def _t_select(h: Harness) -> None:
    from asa_autopilot import run as RUN
    P = _P()
    with fakes.fake_root(control=P._control()) as fr:
        _world(fr, cred=False)
        P._setup(fr)
        h.check("IM1 chưa có chìa mail nội bộ → gmail (đường cũ)", RUN.mail_backend(LABEL) == "gmail")
        _world(fr, cred=True)
        h.check("IM1 có config/mail-imap-<nhãn>-credentials.json → imap", RUN.mail_backend(LABEL) == "imap")
        h.check("IM1 nhãn personal / rỗng / sai dạng → gmail", RUN.mail_backend("personal") == "gmail"
                and RUN.mail_backend("") == "gmail" and RUN.mail_backend(f"bot@{DOM}") == "gmail")
        why: list = []
        h.check("IM1 địa chỉ hộp bot = email của chìa (không cần mạng)", RUN.bot_address(CODE, why=why) == BOT, str(why))


def _t_cycle(h: Harness) -> None:
    from asa_autopilot import run as RUN
    from autopilot_core._selftests.imapbox_fakes import FakeImap, FakeSmtp, raw_mail
    E, P = _E(), _P()
    sent_log = fakes.FakeMailbox()
    saved = (RUN.send_mail, RUN.fetch_mail, RUN._imap_box)
    try:
        # ---- IM2 + IM3: đọc + DUNG đầu-cuối
        with fakes.fake_root(control=P._control()) as fr:
            _world(fr)
            P._setup(fr)
            E._prep(fr)
            srv, smtp = FakeImap(), FakeSmtp()
            srv.add(raw_mail(frm=f"Bot <{BOT}>", subject="[ASA] báo cáo", body="DUNG ZZ", mid=f"<own@{DOM}>"), uid=5)
            srv.add(_human(f"Lead <lead@{DOM}>", "đã xem", f"<h1@{DOM}>", irt=f"<botmsg@{DOM}>"), uid=6)
            box = _box(fr, srv, smtp)
            RUN._imap_box = lambda label: box
            why: list = []
            mails = RUN._fetch_mail_imap(CODE, LABEL, since_hours=48, why=why, box=box)
            h.check("IM2 fetch_mail nội bộ: chỉ thư của người khác (bỏ thư của chính hộp bot)",
                    mails is not None and len(mails) == 1 and mails[0].message_id == f"<h1@{DOM}>", f"{mails} {why}")
            m = mails[0]
            h.check("IM2 InboundMail: Authentication-Results trên cùng + luồng imap-… + In-Reply-To/References thô",
                    isinstance(m.auth_results, str) and "dkim=pass" in m.auth_results and m.thread_id.startswith("imap-")
                    and m.in_reply_to == f"<botmsg@{DOM}>" and m.references == f"<botmsg@{DOM}>", str(m)[:300])
            bad: list = []
            box_down = _box(fr, srv, smtp)
            box_down._imap_connect = lambda c: (_ for _ in ()).throw(OSError("mất mạng (giả)"))
            h.check("IM2 mất kết nối → None + lý do (lượt chỉ phanh/giảm)", RUN._fetch_mail_imap(
                CODE, LABEL, since_hours=48, why=bad, box=box_down) is None and bool(bad), str(bad))
            RUN.send_mail = sent_log
            RUN.fetch_mail = lambda code, **kw: RUN._fetch_mail_imap(code, LABEL, since_hours=kw.get("since_hours", 48),
                                                                      why=kw.get("why"))
            srv.add(_human(f"Lead <lead@{DOM}>", f"DUNG {CODE}", f"<dung1@{DOM}>", subject="Re: luồng khác"), uid=7)
            out = _cycle(fr, RUN, E.NOW)
            h.check("IM3 DUNG (Authentication-Results pass) qua mail nội bộ → KILL ngay trong lượt",
                    out["run"].state.killed and out["run"].bundle.mode == M.Mode.OFF,
                    f"killed={out['run'].state.killed} {out['run'].bundle.mode} {out.get('commands')}")
        with fakes.fake_root(control=P._control()) as fr:
            _world(fr)
            P._setup(fr)
            E._prep(fr)
            srv, smtp = FakeImap(), FakeSmtp()
            srv.add(_human(f"Lead <lead@{DOM}>", f"DUNG {CODE}", f"<dung2@{DOM}>", auth=False, subject="Re: bất kỳ"), uid=8)
            box = _box(fr, srv, smtp)
            RUN._imap_box = lambda label: box
            out = _cycle(fr, RUN, E.NOW)
            h.check("IM3 thư DUNG KHÔNG có Authentication-Results → KHÔNG dừng (fail-closed)",
                    not out["run"].state.killed, f"{out['run'].state.killed} {out.get('commands')}")
    finally:
        RUN.send_mail, RUN.fetch_mail, RUN._imap_box = saved


def _t_send(h: Harness) -> None:
    from asa_autopilot import run as RUN
    from autopilot_core._selftests.imapbox_fakes import FakeImap, FakeSmtp
    import email.message
    import send_email as gm
    E, P = _E(), _P()
    saved = RUN._imap_box
    try:
        with fakes.fake_root(control=P._control()) as fr:
            _world(fr)
            P._setup(fr)
            E._prep(fr)
            srv, smtp = FakeImap(), FakeSmtp()
            box = _box(fr, srv, smtp)
            RUN._imap_box = lambda label: box
            msg = RUN.build_mail(CODE, to=[P.UA], subject="[ASA-DUYET] ZZ đề xuất", text="DUYET AS-ZZ-1 ABCDEF")
            err, sent = RUN.send_mail(CODE, msg)
            m = smtp.sent[-1]["msg"] if smtp.sent else None
            h.check("IM4 send_mail qua SMTP nội bộ: không lỗi, From = hộp bot, Message-ID bot giữ nguyên",
                    err is None and m is not None and BOT in str(m["From"]) and gm.is_bot_message_id(m["Message-ID"]),
                    f"{err} {m['From'] if m else None}")
            h.check("IM4 kết quả {id, message_id, thread_id, source=built}, luồng imap-…", sent["source"] == "built"
                    and sent["message_id"] == str(m["Message-ID"]).strip() and str(sent["thread_id"]).startswith("imap-"),
                    str(sent))
            msg2 = RUN.build_mail(CODE, to=[P.UA], subject="[ASA-BAO-CAO] ZZ", text="báo cáo")
            err2, sent2 = RUN._deliver(CODE, msg2)
            cc = [a.strip().lower() for a in str(smtp.sent[-1]["msg"]["Cc"] or "").split(",") if a.strip()]
            h.check("IM4 _deliver: always_cc được Cc ĐÚNG MỘT lần, không trùng với To", err2 is None
                    and len(cc) == len(set(cc)) and P.BOSS.lower() in cc and P.UA.lower() not in cc, f"{err2} {cc}")
            normal = email.message.EmailMessage()
            normal["To"] = P.UA
            normal["Subject"] = "thư thường"
            normal[gm.SENDER_HEADER] = gm.sender_header_value(CODE, autopilot=False)
            normal.set_content("xin chào")
            n = len(smtp.sent)
            err3, _ = RUN.send_mail(CODE, normal)
            h.check("IM4 thư thường KHÔNG gửi được từ hộp bot (không lọt ra SMTP)", bool(err3) and len(smtp.sent) == n, str(err3))
    finally:
        RUN._imap_box = saved


def _t_preflight(h: Harness) -> None:
    from asa_autopilot import run as RUN
    from autopilot_core._selftests.imapbox_fakes import FakeImap, FakeSmtp, raw_mail
    P = _P()
    saved = RUN._imap_box
    try:
        with fakes.fake_root(control=P._control()) as fr:
            _world(fr)
            P._setup(fr)
            srv = FakeImap()
            box = _box(fr, srv, FakeSmtp())
            RUN._imap_box = lambda label: box
            block, info = RUN.imap_auth_problems(CODE)
            h.check("IM5 chưa có thư nào từ người khác → chỉ thông tin (chưa đo được)", not block and info
                    and "imapbox.py probe" in info[0], f"{block} {info}")
            srv.add(raw_mail(frm=f"A <a@{DOM}>", subject="x", body="y", mid=f"<n1@{DOM}>"), uid=1)
            block, info = RUN.imap_auth_problems(CODE)
            h.check("IM5 máy chủ KHÔNG ghi Authentication-Results → vấn đề chặn", len(block) == 1
                    and "KHÔNG ghi Authentication-Results" in block[0], f"{block} {info}")
            srv.add(_human(f"B <b@{DOM}>", "ok", f"<n2@{DOM}>"), uid=2)
            block, info = RUN.imap_auth_problems(CODE)
            h.check("IM5 có Authentication-Results pass → sạch", not block and not info, f"{block} {info}")
        with fakes.fake_root(control=P._control()) as fr:
            _world(fr, cred=False)
            P._setup(fr)
            h.check("IM5 nhãn Gmail (không có chìa nội bộ) → bỏ qua", RUN.imap_auth_problems(CODE) == ([], []))
    finally:
        RUN._imap_box = saved


def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("imap_mailbox")
    for name, fn in (("header", _t_headers), ("chọn đường", _t_select), ("đọc + DUNG", _t_cycle), ("gửi", _t_send), ("preflight", _t_preflight)):
        try:
            fn(h)
        except Exception as e:  # noqa: BLE001
            import traceback
            h.check(f"nhóm '{name}' không được ném lỗi", False, f"{type(e).__name__}: {e}\n{traceback.format_exc()[-700:]}")
    return h.result()
