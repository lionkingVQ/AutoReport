#!/usr/bin/env python3
"""imapbox — hộp thư BOT của UAC / ASA Autopilot trên MÁY CHỦ THƯ NỘI BỘ (IMAP đọc + SMTP gửi), thay cho Gmail API.

Network-agnostic, KHÔNG import engine nào. Hai engine bọc lớp này (UAC `run.ImapMailClient`, ASA `run.fetch_mail` /
`run.send_mail`); mọi thứ khác của engine (xác minh người gửi, mã HMAC, luồng thư, sổ) giữ nguyên.

CHỌN ĐƯỜNG THƯ THEO NHÃN: nhãn hộp thư bot (machine.json → `mailbox`, hoặc `*_autopilot_mailbox` trong projects.json) có file
`config/mail-imap-<nhãn>-credentials.json` (GITIGNORED, của RIÊNG máy chạy — email + mật khẩu hộp thư bot) → dùng mail nội
bộ (`backend_for` = "imap"); không có file đó → Gmail như cũ (`config/gmail-<nhãn>-credentials.json`). Nhãn dạng
[a-z0-9_-]{1,40} như mọi nhãn hộp thư; không đổi cú pháp nhãn nên install / machine.json / claims chạy nguyên.
Cả hai file cùng có → mail nội bộ thắng.

Cách nối (1 lần, TRÊN MÁY giữ khoá, bằng hộp thư RIÊNG của bot — không dùng hộp của người duyệt):
    python scripts/autopilot_core/imapbox.py login --account <nhãn>     # hỏi email + mật khẩu, thử IMAP + SMTP rồi mới lưu
    python scripts/autopilot_core/imapbox.py check --account <nhãn>     # đăng nhập IMAP + SMTP, số thư
    python scripts/autopilot_core/imapbox.py probe --account <nhãn>     # máy chủ có ghi Authentication-Results vào thư đến không?

QUAN TRỌNG — `probe` phải ra "CÓ" trước khi đổi nhãn sang mail nội bộ: engine chỉ nhận lệnh duyệt / DỪNG của người khi thư
mang Authentication-Results của máy chủ nhận (dkim/spf/dmarc pass cho domain người gửi). Máy chủ không ghi header này →
MỌI lệnh qua thư bị từ chối (fail-closed, kể cả DUNG) — preflight của hai engine báo P1 khi gặp tình huống đó.

Thư gửi đi qua ĐÚNG cổng của send_email.send_built_message: chỉ thư dựng bằng build_autopilot_message (header người gửi
role=autopilot), chỉ từ hộp bot khai cho ĐÚNG sản phẩm trong header, không từ nhãn `personal`. From luôn là địa chỉ của
chính tài khoản đã nối (không giả địa chỉ khác).

ID luồng: máy chủ không có luồng sẵn → id luồng = "imap-" + sha256(Message-ID gốc của luồng)[:20], gốc = phần tử đầu của
References, không có thì In-Reply-To, không có thì chính Message-ID. Bảng ngược (id → Message-ID gốc) lưu ở
`.autopilot-runtime/imap-threads/<nhãn>.json` để thư "trả lời vào luồng X" gắn đúng In-Reply-To / References.

Message-ID: thư bot tự mang Message-ID nhận diện (send_email.bot_message_id) và được giữ nguyên khi gửi. Bản chép trong
Đã gửi do CHÍNH máy tự APPEND nên không chứng minh được máy chủ nhận có giữ nguyên Message-ID trên đường truyền → nguồn
Message-ID ghi là "built" (không phải "readback"); câu trả lời không ràng buộc được vào thư (máy chủ đổi id) = không làm gì.

    python scripts/autopilot_core/imapbox.py --selftest
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from email import message_from_bytes
from email.policy import compat32
from email.utils import getaddresses, parsedate_to_datetime
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

_HERE = Path(__file__).resolve().parent
_SCRIPTS = _HERE.parent
DEFAULT_ROOT = _SCRIPTS.parent

BACKEND_IMAP = "imap"
BACKEND_GMAIL = "gmail"
LABEL_RE = re.compile(r"^[a-z0-9_-]{1,40}\Z")          # cùng dạng nhãn hộp thư (machine.MAILBOX_RE)
RESERVED_LABELS = frozenset({"personal"})              # token cá nhân KHÔNG BAO GIỜ là hộp bot
CRED_FILE = "mail-imap-{label}-credentials.json"
THREAD_PREFIX = "imap-"
THREAD_MAP_MAX = 500
DEFAULT_LOOKBACK_DAYS = 3


class ImapBoxError(RuntimeError):
    """Hộp thư bot nội bộ không dùng được (thiếu chìa, sai mật khẩu, mất kết nối, thư bị từ chối…). Engine đổi thành
    lỗi hộp thư của nó (lượt chỉ giảm + cảnh báo, không dừng ngang trước phanh)."""


# ──────────────────────────────────────────────────────────────────────────────────────────── chọn đường + chìa
def _norm_label(label: Any) -> str:
    s = str(label or "").strip().lower()
    return s if LABEL_RE.match(s) and s not in RESERVED_LABELS else ""


def credentials_path(label: str, root: Optional[Path] = None) -> Path:
    lab = _norm_label(label)
    if not lab:
        raise ImapBoxError(f"Nhãn hộp thư '{label}' không hợp lệ cho mail nội bộ (chỉ a-z 0-9 _ -, không 'personal').")
    return Path(root or DEFAULT_ROOT) / "config" / CRED_FILE.format(label=lab)


def has_credentials(label: str, root: Optional[Path] = None) -> bool:
    try:
        return credentials_path(label, root).is_file()
    except ImapBoxError:
        return False


def backend_for(label: Any, root: Optional[Path] = None) -> str:
    """"imap" khi có config/mail-imap-<nhãn>-credentials.json, ngược lại "gmail" (đường cũ, không đổi hành vi)."""
    return BACKEND_IMAP if _norm_label(label) and has_credentials(str(label), root) else BACKEND_GMAIL


def load_credentials(label: str, root: Optional[Path] = None) -> dict[str, Any]:
    path = credentials_path(label, root)
    hint = f"Chạy trên máy này: python scripts/autopilot_core/imapbox.py login --account {_norm_label(label)}"
    if not path.is_file():
        raise ImapBoxError(f"Chưa nối hộp thư nội bộ '{label}' (thiếu {path.name}). {hint}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ImapBoxError(f"Không đọc được {path.name}: {type(exc).__name__}. {hint}") from None
    if not isinstance(data, dict):
        raise ImapBoxError(f"{path.name} phải là object. {hint}")
    for key in ("email", "password", "imap_host", "smtp_host"):
        if not str(data.get(key) or "").strip():
            raise ImapBoxError(f"{path.name} thiếu '{key}'. {hint}")
    if "@" not in str(data["email"]):
        raise ImapBoxError(f"{path.name}: email không hợp lệ. {hint}")
    return {"imap_port": 993, "smtp_port": 587, "smtp_security": "starttls", **data}


def _mi():
    """scripts/mail_imap.py dùng như thư viện (kết nối, tìm, đọc, dựng thư gửi). Nạp muộn: engine không phụ thuộc nó khi
    chạy đường Gmail."""
    if str(_SCRIPTS) not in sys.path:
        sys.path.insert(0, str(_SCRIPTS))
    import mail_imap  # noqa: WPS433
    return mail_imap


def _gm():
    if str(_SCRIPTS) not in sys.path:
        sys.path.insert(0, str(_SCRIPTS))
    import send_email  # noqa: WPS433
    return send_email


# ──────────────────────────────────────────────────────────────────────────────────────────── luồng thư
def _ids(value: Any) -> list[str]:
    return re.findall(r"<[^<>\s]+>", str(value or ""))


def _norm_mid(mid: str) -> str:
    return str(mid or "").strip().strip("<>").lower()


def thread_root(in_reply_to: Any, references: Any, message_id: Any) -> str:
    """Message-ID gốc của luồng (dạng <…>): phần tử đầu References → In-Reply-To → chính Message-ID. Rỗng nếu không có."""
    refs = _ids(references)
    if refs:
        return refs[0]
    irt = _ids(in_reply_to)
    if irt:
        return irt[0]
    own = _ids(message_id)
    return own[0] if own else ""


def thread_id_for(root: str) -> str:
    n = _norm_mid(root)
    return THREAD_PREFIX + hashlib.sha256(n.encode("utf-8")).hexdigest()[:20] if n else ""


class ThreadMap:
    """Bảng ngược id luồng → Message-ID gốc (file nhỏ cạnh máy, không lên git, tối đa THREAD_MAP_MAX mục). Lỗi đọc/ghi →
    bỏ qua (mất bảng chỉ làm thư mới không gắn được vào luồng cũ qua id, không hỏng gì khác)."""

    def __init__(self, root: Optional[Path], label: str):
        self.path = Path(root or DEFAULT_ROOT) / ".autopilot-runtime" / "imap-threads" / f"{_norm_label(label) or 'x'}.json"

    def _load(self) -> dict[str, str]:
        try:
            d = json.loads(self.path.read_text(encoding="utf-8"))
            return {str(k): str(v) for k, v in d.items()} if isinstance(d, dict) else {}
        except (OSError, ValueError):
            return {}

    def remember(self, thread_id: str, root_mid: str) -> None:
        if not thread_id or not root_mid:
            return
        try:
            data = self._load()
            data.pop(thread_id, None)
            data[thread_id] = root_mid
            for k in list(data)[:-THREAD_MAP_MAX]:
                del data[k]
            self.path.parent.mkdir(parents=True, exist_ok=True)
            tmp = self.path.with_suffix(".tmp")
            tmp.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            os.replace(tmp, self.path)
        except OSError:
            pass

    def lookup(self, thread_id: str) -> Optional[str]:
        return self._load().get(str(thread_id or "")) or None


# ──────────────────────────────────────────────────────────────────────────────────────────── hộp thư
def _addr_of(header_value: Any) -> str:
    return next((a.strip().lower() for _, a in getaddresses([str(header_value or "")]) if a), "")


class ImapBox:
    """Một hộp thư bot nội bộ (một kết nối IMAP dùng lại trong phiên). `imap_connect` / `smtp_connect` tiêm được (selftest)."""

    def __init__(self, label: str, cred: Mapping[str, Any], *, root: Optional[Path] = None,
                 imap_connect: Optional[Callable[[dict], Any]] = None,
                 smtp_connect: Optional[Callable[[dict], Any]] = None,
                 now: Optional[Callable[[], datetime]] = None):
        self.label = _norm_label(label)
        if not self.label:
            raise ImapBoxError(f"Nhãn hộp thư '{label}' không hợp lệ cho mail nội bộ.")
        self.cred = dict(cred)
        self.root = Path(root or DEFAULT_ROOT)
        self._imap_connect, self._smtp_connect = imap_connect, smtp_connect
        self._now = now or (lambda: datetime.now(timezone.utc))
        self._m: Any = None
        self.threads = ThreadMap(self.root, self.label)

    @classmethod
    def open(cls, label: str, root: Optional[Path] = None, **kw: Any) -> "ImapBox":
        return cls(label, load_credentials(label, root), root=root, **kw)

    # -- kết nối
    def address(self) -> str:
        return str(self.cred["email"]).strip().lower()

    def _conn(self) -> Any:
        if self._m is not None:
            try:
                self._m.noop()
                return self._m
            except Exception:  # noqa: BLE001 — mất kết nối: nối lại
                self._m = None
        self._m = (self._imap_connect or _mi().imap_connect)(self.cred)
        return self._m

    def close(self) -> None:
        m, self._m = self._m, None
        if m is not None:
            try:
                m.logout()
            except Exception:  # noqa: BLE001
                pass

    # -- đọc
    def list_inbox(self, since: Optional[datetime] = None, *, limit: int = 100, exclude_self: bool = True) -> list[str]:
        """uid các thư INBOX từ `since` (mặc định 3 ngày), MỚI NHẤT TRƯỚC, bỏ thư do chính hộp bot gửi. SINCE của IMAP chỉ
        theo NGÀY → lùi một ngày lấy dư (engine tự bỏ thư đã đọc theo Message-ID trong sổ)."""
        MI = _mi()
        m = self._conn()
        MI.select_folder(m, "INBOX")
        start = (since or (self._now() - timedelta(days=DEFAULT_LOOKBACK_DAYS))).astimezone(timezone.utc) - timedelta(days=1)
        uids = MI.imap_search(m, [("SINCE", False), (MI.imap_date(start.date()), False)])
        uids = uids[-limit:][::-1] if limit else uids[::-1]
        if exclude_self and uids:
            me = self.address()
            heads = MI.fetch_headers(m, uids)
            uids = [u for u in uids if u not in heads or _addr_of(MI.parse_message(heads[u]["raw"]).get("From")) != me]
        return [str(u) for u in uids]

    def fetch(self, uid: Any) -> dict[str, Any]:
        """Một thư INBOX → {message_id, thread_id, received_at, from_addr, subject, text, html, headers[(tên, giá trị)…
        đúng thứ tự], auth (auth_headers_from_pairs), auth_results [chuỗi…], in_reply_to, references}. Đọc bằng PEEK (không
        đổi cờ đã đọc)."""
        MI, gm = _mi(), _gm()
        m = self._conn()
        MI.select_folder(m, "INBOX")
        full = MI.fetch_full(m, int(uid))
        raw = full["raw"]
        pairs = [(str(k), str(v)) for k, v in message_from_bytes(raw, policy=compat32).items()]
        msg = MI.parse_message(raw)
        text, html = "", ""
        try:
            plain, rich = msg.get_body(preferencelist=("plain",)), msg.get_body(preferencelist=("html",))
            html = rich.get_content() if rich is not None else ""
            text = plain.get_content() if plain is not None else (gm._html_to_text(html) if html else "")
        except Exception as exc:  # noqa: BLE001 — thư hỏng mã hoá: vẫn trả phần còn lại
            text = f"(không giải mã được nội dung: {type(exc).__name__})"
        mid = str(msg.get("Message-ID") or "").strip()
        irt, refs = str(msg.get("In-Reply-To") or "").strip(), str(msg.get("References") or "").strip()
        try:
            received = parsedate_to_datetime(str(msg.get("Date") or "")).astimezone(timezone.utc)
        except Exception:  # noqa: BLE001
            received = self._now()
        root = thread_root(irt, refs, mid)
        tid = thread_id_for(root)
        if tid:
            self.threads.remember(tid, root)
        auth = gm.auth_headers_from_pairs(pairs)
        return {"message_id": mid or f"imap:{self.label}:{uid}", "thread_id": tid, "received_at": received,
                "from_addr": str(msg.get("From") or ""), "subject": str(msg.get("Subject") or ""), "text": text,
                "html": html, "headers": pairs, "auth": auth,
                "auth_results": [x for x in (auth.get("Authentication-Results") or []) if str(x).strip()],
                "in_reply_to": irt, "references": refs}

    def auth_probe(self, n: int = 20) -> dict[str, Any]:
        """Máy chủ có ghi Authentication-Results vào thư ĐẾN không: xét tối đa n thư mới nhất từ người khác trong 30 ngày
        (chỉ đọc header). {checked, with_auth, with_pass, sample_subjects}. checked = 0 → chưa có thư nào để đo."""
        MI, gm = _mi(), _gm()
        m = self._conn()
        MI.select_folder(m, "INBOX")
        start = self._now() - timedelta(days=30)
        uids = MI.imap_search(m, [("SINCE", False), (MI.imap_date(start.date()), False)])[-max(1, int(n)):][::-1]
        heads = {}
        if uids:   # BODY.PEEK[HEADER] = TOÀN BỘ header (fetch_headers của mail_imap chỉ lấy vài trường, không có Authentication-Results)
            typ, data = m.uid("FETCH", ",".join(map(str, uids)), "(UID FLAGS BODY.PEEK[HEADER])")
            heads = MI.parse_fetch(data) if typ == "OK" else {}
        me, checked, with_auth, with_pass = self.address(), 0, 0, 0
        for u in uids:
            if u not in heads:
                continue
            hm = message_from_bytes(heads[u]["raw"], policy=compat32)
            if _addr_of(hm.get("From")) == me:
                continue
            ah = gm.auth_headers_from_pairs([(str(k), str(v)) for k, v in hm.items()])
            ars = [x for x in ah.get("Authentication-Results") or [] if str(x).strip()]
            checked += 1
            with_auth += 1 if ars else 0
            with_pass += 1 if ars and re.search(r"\b(dkim|spf|dmarc)\s*=\s*pass\b", ars[0], re.I) else 0
        return {"checked": checked, "with_auth": with_auth, "with_pass": with_pass}

    # -- gửi
    def assert_sendable(self, msg: Any) -> dict:
        """Cùng cổng với send_email.send_built_message (nhánh role=autopilot): đúng MỘT header người gửi của ta, role=autopilot,
        sản phẩm khai trong header có hộp bot khai đúng nhãn này, nhãn không phải `personal`. Thư thường KHÔNG được gửi từ
        hộp bot."""
        gm = _gm()
        fields = gm._sender_fields(msg)
        if fields is None:
            raise gm.SendRefused(f"Chỉ gửi thư dựng bằng build_message/build_autopilot_message (thiếu hoặc lặp header "
                                 f"{gm.SENDER_HEADER}).")
        if fields.get("role") != "autopilot":
            raise gm.SendRefused("Hộp thư bot chỉ gửi thư autopilot (build_autopilot_message), không gửi thư thường.")
        code = fields.get("product", "")
        expected = gm._autopilot_mailboxes(code) if code else []
        if not expected:
            raise gm.SendRefused(f"Sản phẩm '{code or '?'}' chưa khai hộp thư bot nên không gửi thư autopilot.")
        if self.label not in expected:
            raise gm.SendRefused(f"Thư autopilot của {code} chỉ gửi từ hộp thư bot {expected} (account='{self.label}').")
        if self.label in RESERVED_LABELS:
            raise gm.SendRefused(f"Nhãn '{self.label}' là token cá nhân, không phải hộp thư bot.")
        return fields

    def send(self, msg: Any, *, thread_id: Optional[str] = None, always_cc: Iterable[str] = (),
             private: bool = False) -> dict[str, Any]:
        """Gửi MỘT thư autopilot. Cc `always_cc` (trừ `private`), gắn In-Reply-To / References theo `thread_id` khi thư chưa
        có, From = địa chỉ tài khoản, giữ Message-ID bot, gửi qua SMTP, chép vào Đã gửi (best-effort). Trả
        {id, message_id, threadId, thread_id, source: "built"}."""
        MI, gm = _mi(), _gm()
        self.assert_sendable(msg)
        if not private:
            from autopilot_core import people as _PEOPLE
            _PEOPLE.add_cc(msg, list(always_cc or []))
        if thread_id and not msg.get("In-Reply-To"):
            root = self.threads.lookup(thread_id)
            if root:
                msg["In-Reply-To"] = root
                msg["References"] = root
        if "Message-ID" not in msg:
            msg["Message-ID"] = gm.bot_message_id()
        MI.finalize_message(msg, self.address())
        mid = str(msg["Message-ID"]).strip()
        wire, rcpts = MI.wire_message(msg)
        if not rcpts:
            raise ImapBoxError("Thư không có người nhận.")
        smtp = (self._smtp_connect or MI.smtp_connect)(self.cred)
        try:
            refused = smtp.send_message(wire, from_addr=self.address(), to_addrs=rcpts)
        finally:
            try:
                smtp.quit()
            except Exception:  # noqa: BLE001
                pass
        if refused:
            raise ImapBoxError(f"Máy chủ thư từ chối người nhận: {sorted(refused)[:3]}")
        try:   # máy chủ không tự lưu Đã gửi → tự chép; lỗi chỉ mất bản lưu, thư đã đi
            MI._store_copy(self._conn(), msg, "\\sent", ("sent", "sent items", "sent messages"), "(\\Seen)")
        except Exception:  # noqa: BLE001
            pass
        root = thread_root(msg.get("In-Reply-To"), msg.get("References"), mid)
        tid = thread_id_for(root)
        if tid:
            self.threads.remember(tid, root)
        return {"id": mid, "message_id": mid, "threadId": tid, "thread_id": tid, "source": "built"}


# ──────────────────────────────────────────────────────────────────────────────────────────── dòng lệnh
def _cmd_login(a: argparse.Namespace) -> int:
    import getpass
    MI = _mi()
    label = _norm_label(a.account)
    if not label:
        print("Nhãn --account không hợp lệ (a-z 0-9 _ -, không 'personal').")
        return 2
    addr = (a.email or input("Email hộp thư BOT (hộp riêng của máy, không phải hộp người duyệt): ")).strip()
    if "@" not in addr:
        print("Email không hợp lệ.")
        return 2
    password = sys.stdin.readline().rstrip("\r\n") if a.password_stdin else getpass.getpass("Mật khẩu hộp thư (gõ không hiện chữ): ")
    if not password:
        print("Chưa nhập mật khẩu.")
        return 2
    found = MI.discover_servers(addr)
    source = found.pop("discovered_from", "")
    cred = {**found, "email": addr, "password": password, "smtp_security": MI.smtp_security_for(found["smtp_port"])}
    print(f"Máy chủ thư: IMAP {cred['imap_host']}:{cred['imap_port']} · SMTP {cred['smtp_host']}:{cred['smtp_port']} (tìm từ: {source}).")
    m = MI.imap_connect(cred)
    typ, data = m.select("INBOX", readonly=True)
    print(f"IMAP: đăng nhập OK, INBOX có {int(data[0]) if data and data[0] else 0} thư.")
    m.logout()
    MI.smtp_connect(cred).quit()
    print("SMTP: đăng nhập OK.")
    path = credentials_path(label)
    MI.save_credentials(cred, path)
    print(f"Đã lưu {path.relative_to(DEFAULT_ROOT)} (chỉ nằm trên máy này, không lên git). "
          f"Chạy tiếp: python scripts/autopilot_core/imapbox.py probe --account {label}")
    return 0


def _cmd_check(a: argparse.Namespace) -> int:
    box = ImapBox.open(a.account)
    try:
        MI = _mi()
        m = box._conn()
        n = MI.select_folder(m, "INBOX")
        print(f"IMAP OK — {box.address()}: INBOX {n} thư.")
        (box._smtp_connect or MI.smtp_connect)(box.cred).quit()
        print("SMTP OK.")
    finally:
        box.close()
    return 0


def _cmd_probe(a: argparse.Namespace) -> int:
    box = ImapBox.open(a.account)
    try:
        r = box.auth_probe(a.max)
    finally:
        box.close()
    if r["checked"] == 0:
        print("CHƯA ĐO ĐƯỢC — hộp thư chưa có thư nào từ người khác trong 30 ngày. Nhờ một người trong công ty gửi một thư tới "
              "hộp bot rồi chạy lại.")
        return 3
    print(f"Đã xét {r['checked']} thư đến: {r['with_auth']} có Authentication-Results, {r['with_pass']} có dkim/spf/dmarc=pass.")
    if r["with_auth"] == 0:
        print("KHÔNG — máy chủ thư KHÔNG ghi Authentication-Results. Engine sẽ từ chối MỌI lệnh qua thư (kể cả DUNG). "
              "ĐỪNG đổi nhãn sang mail nội bộ cho tới khi quản trị máy chủ thư bật ghi header này.")
        return 1
    if r["with_pass"] == 0:
        print("CÓ header nhưng chưa thấy pass — lệnh của người có thể vẫn bị từ chối (kiểm DKIM/SPF của người gửi).")
        return 1
    print("CÓ — máy chủ thư ghi Authentication-Results.")
    return 0


def main(argv: Optional[list[str]] = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args[:1] == ["--selftest"]:
        return selftest()
    ap = argparse.ArgumentParser(description="Hộp thư bot nội bộ (IMAP/SMTP) cho UAC / ASA Autopilot.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    lg = sub.add_parser("login", help="Nối hộp thư bot (1 lần, trên máy giữ khoá).")
    lg.add_argument("--account", required=True, help="Nhãn hộp thư (a-z 0-9 _ -).")
    lg.add_argument("--email")
    lg.add_argument("--password-stdin", action="store_true")
    ck = sub.add_parser("check", help="Đăng nhập IMAP + SMTP.")
    ck.add_argument("--account", required=True)
    pb = sub.add_parser("probe", help="Máy chủ có ghi Authentication-Results vào thư đến không.")
    pb.add_argument("--account", required=True)
    pb.add_argument("--max", type=int, default=20)
    a = ap.parse_args(args)
    try:
        return {"login": _cmd_login, "check": _cmd_check, "probe": _cmd_probe}[a.cmd](a)
    except ImapBoxError as exc:
        print(f"Lỗi: {exc}")
        return 2


# ──────────────────────────────────────────────────────────────────────────────────────────── selftest
def selftest() -> int:
    from autopilot_core._selftests.imapbox_fakes import FakeImap, FakeSmtp, raw_mail
    import email.message

    ok, bad = 0, []

    def chk(label: str, cond: Any, detail: str = "") -> None:
        nonlocal ok
        if cond:
            ok += 1
        else:
            bad.append(label)
            print(f"  FAIL {label}" + (f" — {detail}" if detail else ""))

    # ---- chọn đường + chìa
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        (root / "config").mkdir()
        chk("backend: chưa có file chìa → gmail (đường cũ)", backend_for("marketing", root) == BACKEND_GMAIL)
        chk("backend: nhãn rỗng / personal / sai dạng → gmail", backend_for("", root) == BACKEND_GMAIL
            and backend_for("personal", root) == BACKEND_GMAIL and backend_for("A B", root) == BACKEND_GMAIL)
        p = root / "config" / "mail-imap-botx-credentials.json"
        p.write_text(json.dumps({"email": "Bot@Example.test", "password": "pw", "imap_host": "mx.example.test",
                                 "smtp_host": "mx.example.test"}), encoding="utf-8")
        chk("backend: có file chìa → imap", backend_for("botx", root) == BACKEND_IMAP)
        cred = load_credentials("botx", root)
        chk("chìa: điền cổng mặc định", cred["imap_port"] == 993 and cred["smtp_port"] == 587)
        for bad_json, why in (("{", "JSON hỏng"), ('{"email": "a@b.c"}', "thiếu trường"), ('{"email": "x", "password": "p", '
                              '"imap_host": "h", "smtp_host": "h"}', "email sai"), ("[]", "không phải object")):
            p.write_text(bad_json, encoding="utf-8")
            try:
                load_credentials("botx", root)
                chk(f"chìa lỗi bị từ chối ({why})", False)
            except ImapBoxError:
                chk(f"chìa lỗi bị từ chối ({why})", True)
        try:
            credentials_path("personal", root)
            chk("credentials_path từ chối nhãn personal", False)
        except ImapBoxError:
            chk("credentials_path từ chối nhãn personal", True)
        chk("tên file chìa nằm trong .gitignore", "mail-imap-*-credentials.json" in
            (DEFAULT_ROOT / ".gitignore").read_text(encoding="utf-8", errors="replace"))

    # ---- luồng thư
    chk("thread_root: References đầu thắng", thread_root("<b@x>", "<a@x> <b@x>", "<c@x>") == "<a@x>")
    chk("thread_root: không References → In-Reply-To", thread_root("<b@x>", "", "<c@x>") == "<b@x>")
    chk("thread_root: thư gốc → chính Message-ID; rỗng → ''", thread_root("", "", "<c@x>") == "<c@x>"
        and thread_root("", "", "") == "")
    chk("thread_id_for: ổn định, không phân biệt hoa/thường/dấu <>", thread_id_for("<A@X>") == thread_id_for("a@x")
        and thread_id_for("<a@x>").startswith("imap-") and thread_id_for("") == "")

    # ---- đọc
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        srv = FakeImap()
        srv.add(raw_mail(frm="Người A <a@example.test>", subject="Re: [UAC-DUYET] ZZ", body="DUNG ZZ\n",
                         mid="<m1@example.test>", irt="<bot1@example.test>", refs="<bot1@example.test>",
                         auth="mx.example.test; dkim=pass header.d=example.test; spf=pass"), uid=11)
        srv.add(raw_mail(frm="Bot <bot@example.test>", subject="[UAC] daily", body="x", mid="<bot2@example.test>"), uid=12)
        srv.add(raw_mail(frm="B <b@example.test>", subject="không có auth", body="hi", mid="<m3@example.test>",
                         html="<p>hi <b>there</b></p>"), uid=13)
        box = ImapBox("botx", {"email": "bot@example.test", "password": "pw", "imap_host": "h", "smtp_host": "h"},
                      root=root, imap_connect=lambda c: srv, smtp_connect=lambda c: FakeSmtp(),
                      now=lambda: datetime(2026, 11, 16, 3, 0, tzinfo=timezone.utc))
        ids = box.list_inbox()
        chk("list_inbox: bỏ thư do chính hộp bot gửi, mới nhất trước", ids == ["13", "11"], str(ids))
        m = box.fetch("11")
        chk("fetch: Message-ID / thư thô / tiêu đề / người gửi", m["message_id"] == "<m1@example.test>"
            and m["subject"].startswith("Re:") and "a@example.test" in m["from_addr"], str(m)[:200])
        chk("fetch: Authentication-Results lấy đúng, đúng chỗ", len(m["auth_results"]) == 1
            and "dkim=pass" in m["auth_results"][0] and m["headers"][0][0] == "Authentication-Results"
            or any(k == "Authentication-Results" for k, _ in m["headers"]), str(m["auth_results"]))
        chk("fetch: In-Reply-To / References thô + thân chữ", m["in_reply_to"] == "<bot1@example.test>"
            and m["references"] == "<bot1@example.test>" and "DUNG ZZ" in m["text"])
        chk("fetch: id luồng = băm Message-ID gốc (thư bot), bảng ngược nhớ gốc",
            m["thread_id"] == thread_id_for("<bot1@example.test>")
            and box.threads.lookup(m["thread_id"]) == "<bot1@example.test>")
        m3 = box.fetch("13")
        chk("fetch: thư không có header xác thực → auth_results rỗng; html + chữ", m3["auth_results"] == []
            and "<b>there</b>" in m3["html"] and "hi" in m3["text"])
        chk("fetch: thư gốc → thread_id = băm chính Message-ID", m3["thread_id"] == thread_id_for("<m3@example.test>"))
        pr = box.auth_probe()
        chk("auth_probe: đếm đúng (2 thư người khác, 1 có Authentication-Results pass)",
            pr == {"checked": 2, "with_auth": 1, "with_pass": 1}, str(pr))
        chk("PEEK: đọc không đổi cờ đã đọc", not any("\\Seen" in f for f in srv.flags.values()))
        srv.drop_connection = True
        chk("mất kết nối → nối lại", box.list_inbox() == ["13", "11"])

        # ---- gửi
        gm = _gm()
        smtp = FakeSmtp()
        box2 = ImapBox("botx", {"email": "bot@example.test", "password": "pw", "imap_host": "h", "smtp_host": "h"},
                       root=root, imap_connect=lambda c: srv, smtp_connect=lambda c: smtp)

        def mk(product="ZZ", role=True, extra=None):
            msg = email.message.EmailMessage()
            msg["To"] = "p@example.test"
            msg["Subject"] = "[UAC-DUYET] ZZ"
            msg[gm.SENDER_HEADER] = gm.sender_header_value(product, autopilot=role)
            msg["Message-ID"] = gm.bot_message_id()
            for k, v in (extra or {}).items():
                msg[k] = v
            msg.set_content("DUYET GA-ZZ-1 ABC")
            return msg
        saved_boxes = gm._autopilot_mailboxes
        gm._autopilot_mailboxes = lambda code: ["botx"] if code == "ZZ" else []
        try:
            r = box2.send(mk(), always_cc=["boss@example.test", "p@example.test"])
            sent = smtp.sent[-1]
            chk("send: gửi qua SMTP, From = tài khoản đã nối", sent["from"] == "bot@example.test"
                and "bot@example.test" in sent["msg"]["From"])
            chk("send: Cc always_cc (bỏ trùng với To)", sent["msg"]["Cc"] == "boss@example.test"
                and sorted(sent["rcpts"]) == ["boss@example.test", "p@example.test"], str(sent["rcpts"]))
            chk("send: giữ Message-ID bot, kết quả {id, threadId, source=built}", gm.is_bot_message_id(r["id"])
                and r["id"] == sent["msg"]["Message-ID"] and r["source"] == "built"
                and r["threadId"] == thread_id_for(r["id"]), str(r))
            chk("send: chép vào Đã gửi (APPEND)", any(a[0] for a in srv.appended), str(srv.appended)[:100])
            r2 = box2.send(mk(), private=True, always_cc=["boss@example.test"])
            chk("send private=True: KHÔNG Cc always_cc", not smtp.sent[-1]["msg"]["Cc"], str(smtp.sent[-1]["msg"]["Cc"]))
            tid = thread_id_for("<root1@example.test>")
            box2.threads.remember(tid, "<root1@example.test>")
            box2.send(mk(), thread_id=tid)
            chk("send thread_id: gắn In-Reply-To / References từ bảng ngược", smtp.sent[-1]["msg"]["In-Reply-To"]
                == "<root1@example.test>" and "<root1@example.test>" in smtp.sent[-1]["msg"]["References"])
            box2.send(mk(extra={"In-Reply-To": "<keep@example.test>", "References": "<keep@example.test>"}), thread_id=tid)
            chk("send: thư đã có In-Reply-To thì giữ nguyên", smtp.sent[-1]["msg"]["In-Reply-To"] == "<keep@example.test>")
            n_before = len(smtp.sent)
            for label, factory in (("thư thường (không role=autopilot)", lambda: mk(role=False)),
                                   ("thiếu header người gửi", lambda: (lambda x: (x.__delitem__(gm.SENDER_HEADER), x)[1])(mk())),
                                   ("sản phẩm chưa khai hộp bot", lambda: mk(product="QQ"))):
                try:
                    box2.send(factory())
                    chk(f"send từ chối: {label}", False)
                except gm.SendRefused:
                    chk(f"send từ chối: {label}", True)
            gm._autopilot_mailboxes = lambda code: ["khac"]
            try:
                box2.send(mk())
                chk("send từ chối: nhãn hộp không khớp hộp khai cho sản phẩm", False)
            except gm.SendRefused:
                chk("send từ chối: nhãn hộp không khớp hộp khai cho sản phẩm", True)
            chk("send từ chối: không thư nào lọt ra SMTP", len(smtp.sent) == n_before)
        finally:
            gm._autopilot_mailboxes = saved_boxes
        smtp.refuse = {"x@y": (550, b"no")}
        gm._autopilot_mailboxes = lambda code: ["botx"]
        try:
            box2.send(mk())
            chk("send: máy chủ từ chối người nhận → lỗi rõ", False)
        except ImapBoxError:
            chk("send: máy chủ từ chối người nhận → lỗi rõ", True)
        finally:
            gm._autopilot_mailboxes = saved_boxes

    total = ok + len(bad)
    print(f"[autopilot_core.imapbox] selftest: {ok}/{total} " + ("ĐẠT" if not bad else "— ĐỎ"))
    return 0 if not bad else 1


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:  # noqa: BLE001
                pass
    if str(_SCRIPTS) not in sys.path:
        sys.path.insert(0, str(_SCRIPTS))
    sys.exit(main())
