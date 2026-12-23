"""imapbox_fakes — máy chủ IMAP/SMTP GIẢ (trong bộ nhớ, không mạng) cho selftest của hộp thư bot nội bộ (imapbox.py) và
của hai engine. Chỉ cài phần imaplib / smtplib mà scripts/mail_imap.py + imapbox.py dùng.

    FakeImap  — select / noop / list / append / logout + `uid("SEARCH" | "FETCH" | "STORE", …)` theo đúng dạng trả về của imaplib
    FakeSmtp  — send_message / quit, ghi lại thư + người nhận thật; `refuse` = {người nhận: lỗi} như smtplib
    raw_mail  — dựng thư thô RFC 822 (tiêu đề, thân chữ/HTML, Message-ID, In-Reply-To, References, Authentication-Results)
"""
from __future__ import annotations

import re
from email.message import EmailMessage
from typing import Any, Optional


def raw_mail(*, frm: str, subject: str, body: str, mid: str, to: str = "bot@example.test", irt: Optional[str] = None,
             refs: Optional[str] = None, auth: Optional[str] = None, html: Optional[str] = None,
             date: str = "Mon, 16 Nov 2026 09:00:00 +0700", extra: Optional[dict] = None) -> bytes:
    msg = EmailMessage()
    if auth is not None:                      # header của máy chủ nhận nằm TRÊN CÙNG, như thật
        msg["Authentication-Results"] = auth
    msg["From"], msg["To"], msg["Subject"], msg["Date"], msg["Message-ID"] = frm, to, subject, date, mid
    if irt:
        msg["In-Reply-To"] = irt
    if refs:
        msg["References"] = refs
    for k, v in (extra or {}).items():
        msg[k] = v
    msg.set_content(body)
    if html:
        msg.add_alternative(html, subtype="html")
    return msg.as_bytes()


class FakeImap:
    """Hộp thư INBOX + Sent. `drop_connection = True` → lần `noop()` kế tiếp ném lỗi (mô phỏng mất kết nối) rồi tự hết."""

    def __init__(self) -> None:
        self.mail: dict[int, bytes] = {}
        self.flags: dict[int, set] = {}
        self.appended: list[tuple[str, bytes]] = []
        self.selected = "INBOX"
        self.drop_connection = False
        self.calls: list[tuple] = []

    def add(self, raw: bytes, uid: int, flags: Optional[set] = None) -> None:
        self.mail[uid] = raw
        self.flags[uid] = set(flags or ())

    # ---- imaplib
    def noop(self):
        if self.drop_connection:
            self.drop_connection = False
            raise OSError("mất kết nối (giả)")
        return "OK", [b"NOOP completed"]

    def login(self, *_a):
        return "OK", [b"logged in"]

    def logout(self):
        return "BYE", [b"bye"]

    def select(self, mailbox, readonly=False):
        self.selected = str(mailbox).strip('"')
        return "OK", [str(len(self.mail)).encode()]

    def list(self):
        return "OK", [b'(\\HasNoChildren) "." INBOX', b'(\\HasNoChildren \\Sent) "." Sent',
                      b'(\\HasNoChildren \\Drafts) "." Drafts']

    def append(self, folder, flags, date_time, message):
        self.appended.append((str(folder).strip('"'), bytes(message)))
        return "OK", [b"APPEND completed"]

    def uid(self, command, *args):
        self.calls.append((command, *args))
        cmd = str(command).upper()
        if cmd == "SEARCH":
            return "OK", [b" ".join(str(u).encode() for u in sorted(self.mail))]
        if cmd == "FETCH":
            return self._fetch(str(args[0]), str(args[1]))
        if cmd == "STORE":
            return "OK", [b"done"]
        return "BAD", [b"unsupported"]

    def _fetch(self, uid_csv: str, spec: str):
        out: list[Any] = []
        for u in [int(x) for x in uid_csv.split(",") if x.strip()]:
            if u not in self.mail:
                continue
            raw = self.mail[u]
            fl = " ".join(sorted(self.flags.get(u, ())))
            if "HEADER.FIELDS" in spec:
                names = {n.lower() for n in re.search(r"HEADER\.FIELDS \(([^)]*)\)", spec).group(1).split()}
                head = raw.split(b"\r\n\r\n", 1)[0].split(b"\n\n", 1)[0]
                lines, keep = re.split(rb"\r?\n", head), []
                take = False
                for ln in lines:
                    if ln[:1] in (b" ", b"\t"):
                        if take:
                            keep.append(ln)
                        continue
                    take = ln.split(b":", 1)[0].decode("ascii", "replace").lower() in names
                    if take:
                        keep.append(ln)
                payload = b"\r\n".join(keep) + b"\r\n\r\n"
                label = "BODY[HEADER.FIELDS (...)]"
            elif "BODY.PEEK[HEADER]" in spec or "BODY[HEADER]" in spec:
                payload = re.split(rb"\r?\n\r?\n", raw, 1)[0] + b"\r\n\r\n"
                label = "BODY[HEADER]"
            else:
                payload, label = raw, "BODY[]"
            out.append((f"{u} (UID {u} FLAGS ({fl}) {label} {{{len(payload)}}}".encode(), payload))
            out.append(b")")
        return "OK", out


class FakeSmtp:
    def __init__(self) -> None:
        self.sent: list[dict] = []
        self.refuse: dict = {}
        self.quit_called = False

    def send_message(self, msg, from_addr=None, to_addrs=None):
        self.sent.append({"msg": msg, "from": from_addr, "rcpts": list(to_addrs or [])})
        return dict(self.refuse)

    def quit(self):
        self.quit_called = True
        return 221, b"bye"
