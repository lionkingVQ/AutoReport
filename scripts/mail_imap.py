#!/usr/bin/env python3
"""
mail_imap.py - Làm việc với hộp thư công ty trên MÁY CHỦ THƯ RIÊNG (chuẩn IMAP/SMTP, không phải Gmail) bằng tài khoản CÁ NHÂN
của người đang chạy: đọc/tìm thư, đọc cả luồng thư, gửi, soạn nháp, trả lời đúng luồng, đánh dấu đã đọc/gắn sao.

Vì sao có file này: hộp thư nằm trên máy chủ thư riêng của công ty chứ không phải Gmail, nên `send_email.py` (Gmail API)
và connector Google của claude.ai không thấy thư. Công cụ này nói chuyện thẳng với máy chủ thư công ty (IMAP đọc, SMTP gửi).
Máy chủ được TỰ TÌM từ đuôi email (autoconfig công khai của chính máy chủ thư, rồi mail.<đuôi>); không gõ cứng tên máy chủ nào.

Điều kiện: chạy `python scripts/mail_imap.py login` 1 lần (nhập email + mật khẩu hộp thư; tạo
config/mail-imap-credentials.json, GITIGNORED, không lên git). Chỉ dùng thư viện chuẩn của Python.

Lệnh con:
  login     nối hộp thư (hỏi email + mật khẩu, thử đăng nhập IMAP + SMTP rồi mới lưu)   [--email] [--password-stdin]
            [--imap-host H] [--smtp-host H]  (chỉ khi tự tìm máy chủ không ra)
  check     kiểm tra đã nối: đăng nhập IMAP + SMTP, số thư, thư mục
  folders   liệt kê thư mục (Inbox, Sent, Drafts…)
  search    tìm/liệt kê thư        [--folder INBOX] [--query "<cú pháp kiểu Gmail>"] [--max N] [--json]   (bí danh: list)
  read      đọc 1 thư / cả luồng   --id <uid> [--folder] | --thread <uid> [--folder]  [--max-chars N] [--json] [--headers]
                                   [--save-attachments THƯ_MỤC]
  send      gửi thư mới            --to --subject --body|--body-file|--html|--html-file [--attach] [--dry-run]
  draft     lưu thư mới vào Nháp   (cùng cờ như send)
  reply     trả lời ĐÚNG luồng     --id <uid> [--folder] --body|--body-file [--draft] [--reply-all] [--dry-run]
  mark      đánh dấu               --id <uid> [--folder] [--read|--unread|--flag|--unflag]

Cú pháp --query (giống Gmail, dịch sang tìm kiếm của máy chủ thư):
  from:a@x.com  to:  cc:  subject:"báo cáo"  is:unread|read|starred|answered  has:attachment (ước lượng)
  newer_than:7d  older_than:2w (d/w/m/y)  after:2026-11-01  before:2026-11-15  -from:x (loại trừ)  từ_tự_do (tìm trong thân + tiêu đề)
Lưu ý: máy chủ này KHÔNG có sẵn tính năng gom luồng; `read --thread` tự ghép luồng theo header Message-ID/References/
In-Reply-To trên các thư mục (trừ Thùng rác/Rác). Thư không ghi References (hiếm) có thể rớt khỏi luồng.

Ví dụ:
  python scripts/mail_imap.py search --query "is:unread newer_than:3d" --max 10
  python scripts/mail_imap.py read --thread 1234
  python scripts/mail_imap.py send --to a@x.com --subject "Báo cáo tuần" --body-file report.md --attach report.pdf
  python scripts/mail_imap.py reply --id 1234 --body-file reply.txt --draft      # lưu nháp trả lời, chưa gửi
  python scripts/mail_imap.py send --to a@x.com --subject Test --body hi --dry-run   # chỉ dựng, không gửi

CHỐNG TỰ DUYỆT (UAC/ASA Autopilot): thư dựng ở đây đi qua ĐÚNG cổng của `send_email.build_message` — từ chối dòng lệnh
duyệt (DUYET/TUCHOI/VETO/HOAN/DUNG/TIEPTUC/KICHHOAT), tag luồng [UAC-…]/[ASA-…], trả lời vào luồng thư của bot — và gắn
header người gửi của send_email (`gm.SENDER_HEADER`). Không có cờ nào để tắt cổng này. Tự kiểm offline: python scripts/mail_imap.py --selftest
"""

from __future__ import annotations

import argparse
import base64
import binascii
import datetime as dt
import email
import email.policy
import imaplib
import json
import os
import re
import shlex
import smtplib
import socket
import ssl
import sys
from email.message import EmailMessage
from email.utils import formataddr, formatdate, getaddresses, make_msgid, parseaddr
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import send_email as gm  # noqa: E402  (cổng chống tự duyệt + dựng thư dùng chung với bản Gmail)

CREDENTIALS = ROOT / "config" / "mail-imap-credentials.json"
DEFAULTS = {"imap_port": 993, "smtp_port": 587, "smtp_security": "starttls"}  # máy chủ (host) do discover_servers() tìm
COMMANDS = {"login", "check", "folders", "search", "list", "read", "send", "draft", "reply", "mark"}
TIMEOUT = 30
MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
# thư mục KHÔNG quét khi ghép luồng (rác/thùng rác không phải luồng làm việc)
SKIP_ROLES = ("\\trash", "\\junk")
SKIP_NAMES = ("trash", "junk", "spam", "deleted", "bin")


class MailError(SystemExit):
    """Lỗi người dùng hiểu được (chưa nối hộp thư, sai mật khẩu…) — in thông điệp, thoát mã 1."""

    def __init__(self, message: str):
        super().__init__(f"Lỗi: {message}")


# ── Chìa đăng nhập ──────────────────────────────────────────────────────────────────────────────


def load_credentials(path: Path = CREDENTIALS) -> dict:
    if not path.is_file():
        raise MailError("Chưa nối hộp thư công ty. Chạy 1 lần: python scripts/mail_imap.py login")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise MailError(f"Không đọc được {path.name}: {exc}. Chạy lại: python scripts/mail_imap.py login")
    for key in ("email", "password", "imap_host", "smtp_host"):
        if not data.get(key):
            raise MailError(f"{path.name} thiếu '{key}'. Chạy lại: python scripts/mail_imap.py login")
    return {**DEFAULTS, **data}


def save_credentials(data: dict, path: Path = CREDENTIALS) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


# ── Tự tìm máy chủ thư từ đuôi email ────────────────────────────────────────────────────────────


def autoconfig_urls(domain: str) -> list[str]:
    return [
        f"https://autoconfig.{domain}/mail/config-v1.1.xml",
        f"https://{domain}/.well-known/autoconfig/mail/config-v1.1.xml",
        f"https://mail.{domain}/.well-known/autoconfig/mail/config-v1.1.xml",
        f"https://mail.{domain}/mail/config-v1.1.xml",
    ]


def parse_autoconfig(xml_text: str) -> dict:
    """Đọc cấu hình kiểu Thunderbird (config-v1.1.xml) → {imap_host, imap_port, smtp_host, smtp_port}. Chỉ lấy host + cổng:
    `socketType` trong file này hay khai sai (vd ghi SSL cho cổng 587 vốn là STARTTLS) nên kiểu mã hoá suy từ CỔNG."""
    import xml.etree.ElementTree as ET

    root = ET.fromstring(xml_text)
    out: dict = {}
    for tag, prefix in (("incomingServer", "imap"), ("outgoingServer", "smtp")):
        for node in root.iter(tag):
            if prefix == "imap" and node.get("type") != "imap":
                continue
            host, port = node.findtext("hostname"), node.findtext("port")
            if host and port and port.isdigit():
                out[f"{prefix}_host"], out[f"{prefix}_port"] = host.strip(), int(port)
                break
    return out


def _tls_ok(host: str, port: int) -> bool:
    try:
        with socket.create_connection((host, port), timeout=10) as raw, ssl.create_default_context().wrap_socket(raw, server_hostname=host):
            return True
    except (OSError, ssl.SSLError):
        return False


def _cert_names(host: str, port: int) -> list[str]:
    """Tên máy chủ ghi trong chứng chỉ TLS. Vẫn kiểm chuỗi chứng chỉ (CA tin cậy); chỉ bỏ so tên máy để ĐỌC được danh sách tên."""
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    try:
        with socket.create_connection((host, port), timeout=10) as raw, ctx.wrap_socket(raw, server_hostname=host) as tls:
            cert = tls.getpeercert() or {}
    except (OSError, ssl.SSLError):
        return []
    return [v for k, v in cert.get("subjectAltName", ()) if k == "DNS" and not v.startswith("*")]


def verified_alias(host: str, port: int) -> str:
    """Nhiều tên miền cùng trỏ về MỘT máy chủ thư nhưng chứng chỉ chỉ cấp cho một tên (vd mail.<đuôi A> và mail.<đuôi B> cùng IP).
    Máy chủ `host` qua được TLS → giữ nguyên; không qua (sai tên) → thử các tên trong chính chứng chỉ, tên nào qua TLS thì dùng."""
    if _tls_ok(host, port):
        return host
    for name in _cert_names(host, port):
        if _tls_ok(name, port):
            return name
    return host


def discover_servers(address: str, fetch=None, alias_fn=None) -> dict:
    """Tìm máy chủ IMAP/SMTP theo đuôi email: autoconfig công khai của chính máy chủ thư → rơi về mail.<đuôi>."""
    domain = address.rsplit("@", 1)[-1].strip().lower()
    if fetch is None:
        import urllib.request

        def fetch(url: str) -> str | None:
            try:
                with urllib.request.urlopen(url, timeout=10) as resp:  # noqa: S310 — URL https dựng từ đuôi email người dùng nhập
                    return resp.read().decode("utf-8", "replace")
            except Exception:
                return None
    for url in autoconfig_urls(domain):
        body = fetch(url)
        if body and "<clientConfig" in body:
            try:
                found = parse_autoconfig(body)
            except Exception:
                continue
            if found.get("imap_host") and found.get("smtp_host"):
                return {**DEFAULTS, **found, "discovered_from": url}
    host = (alias_fn or verified_alias)(f"mail.{domain}", DEFAULTS["imap_port"])
    why = "mặc định mail.<đuôi email>" if host == f"mail.{domain}" else f"tên trong chứng chỉ TLS của mail.{domain}"
    return {**DEFAULTS, "imap_host": host, "smtp_host": host, "discovered_from": why}


def smtp_security_for(port: int) -> str:
    return "ssl" if int(port) == 465 else "starttls"


# ── Kết nối ─────────────────────────────────────────────────────────────────────────────────────


def imap_connect(cred: dict) -> imaplib.IMAP4:
    try:
        m = imaplib.IMAP4_SSL(cred["imap_host"], int(cred["imap_port"]), ssl_context=ssl.create_default_context(), timeout=TIMEOUT)
    except (OSError, ssl.SSLError) as exc:
        raise MailError(f"Không kết nối được {cred['imap_host']}:{cred['imap_port']} ({type(exc).__name__}: {exc}). Kiểm tra mạng/VPN.")
    try:
        m.login(cred["email"], cred["password"])
    except imaplib.IMAP4.error as exc:
        raise MailError(f"Máy chủ thư từ chối đăng nhập IMAP ({exc}). Sai mật khẩu, hoặc hộp thư cần mật khẩu ứng dụng. Chạy lại: python scripts/mail_imap.py login")
    return m


def smtp_connect(cred: dict) -> smtplib.SMTP:
    host, port, mode = cred["smtp_host"], int(cred["smtp_port"]), cred["smtp_security"]
    ctx = ssl.create_default_context()
    try:
        if mode == "ssl":
            s = smtplib.SMTP_SSL(host, port, context=ctx, timeout=TIMEOUT)
        else:
            s = smtplib.SMTP(host, port, timeout=TIMEOUT)
            s.ehlo()
            s.starttls(context=ctx)
            s.ehlo()
        s.login(cred["email"], cred["password"])
    except smtplib.SMTPAuthenticationError as exc:
        raise MailError(f"Máy chủ thư từ chối đăng nhập SMTP ({exc.smtp_code}). Sai mật khẩu hoặc tài khoản chưa bật gửi thư.")
    except (OSError, smtplib.SMTPException, ssl.SSLError) as exc:
        raise MailError(f"Không kết nối/đăng nhập được SMTP {host}:{port} ({type(exc).__name__}: {exc}).")
    return s


# ── Tên thư mục (IMAP dùng UTF-7 biến thể cho chữ có dấu) ───────────────────────────────────────


def utf7_decode(s: str) -> str:
    def repl(mo: re.Match) -> str:
        raw = mo.group(1)
        if raw == "":
            return "&"
        b64 = raw.replace(",", "/")
        return base64.b64decode(b64 + "=" * (-len(b64) % 4)).decode("utf-16-be")

    return re.sub(r"&([^-]*)-", repl, s)


def utf7_encode(s: str) -> str:
    out, buf = [], []

    def flush() -> None:
        if buf:
            b64 = base64.b64encode("".join(buf).encode("utf-16-be")).decode().rstrip("=").replace("/", ",")
            out.append(f"&{b64}-")
            buf.clear()

    for ch in s:
        if 0x20 <= ord(ch) <= 0x7E:
            flush()
            out.append("&-" if ch == "&" else ch)
        else:
            buf.append(ch)
    flush()
    return "".join(out)


def _q(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def parse_list_line(line: bytes | str) -> dict | None:
    text = line.decode("utf-8", "replace") if isinstance(line, bytes) else line
    mo = re.match(r'\((?P<flags>[^)]*)\)\s+(?P<delim>"[^"]*"|NIL)\s+(?P<name>.+)$', text.strip())
    if not mo:
        return None
    name = mo.group("name").strip()
    if name.startswith('"') and name.endswith('"'):
        name = name[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    flags = [f.lower() for f in mo.group("flags").split()]
    return {"raw": name, "name": utf7_decode(name), "flags": flags}


def list_folders(m: imaplib.IMAP4) -> list[dict]:
    typ, data = m.list()
    if typ != "OK":
        raise MailError("Không liệt kê được thư mục.")
    return [f for f in (parse_list_line(x) for x in data if x) if f]


def find_folder(folders: list[dict], role: str, names: tuple[str, ...]) -> str | None:
    """Tìm thư mục theo cờ SPECIAL-USE (\\Sent, \\Drafts…), rơi về tên quen thuộc; trả tên THÔ để gửi cho máy chủ."""
    for f in folders:
        if role in f["flags"]:
            return f["raw"]
    low = {f["name"].lower().split("/")[-1].split(".")[-1]: f["raw"] for f in folders}
    for n in names:
        if n in low:
            return low[n]
    return None


def select_folder(m: imaplib.IMAP4, folder: str, readonly: bool = True) -> int:
    raw = "INBOX" if folder.upper() == "INBOX" else utf7_encode(folder) if not re.search(r"&[^-]*-", folder) else folder
    typ, data = m.select(_q(raw), readonly=readonly)
    if typ != "OK":
        raise MailError(f"Không mở được thư mục '{folder}' ({data[0].decode('utf-8', 'replace') if data and data[0] else typ}). Xem: python scripts/mail_imap.py folders")
    return int(data[0]) if data and data[0] else 0


# ── Tìm kiếm ────────────────────────────────────────────────────────────────────────────────────


def imap_date(d: dt.date) -> str:
    return f"{d.day:02d}-{MONTHS[d.month - 1]}-{d.year}"  # không phụ thuộc locale


def _parse_date(text: str) -> dt.date:
    try:
        return dt.date.fromisoformat(text.replace("/", "-"))
    except ValueError:
        raise MailError(f"Ngày không hợp lệ '{text}' (dùng YYYY-MM-DD).")


def _relative(text: str, today: dt.date) -> dt.date:
    mo = re.fullmatch(r"(\d+)([dwmy])", text.lower())
    if not mo:
        raise MailError(f"newer_than/older_than cần dạng 7d / 2w / 3m / 1y, nhận '{text}'.")
    n, unit = int(mo.group(1)), mo.group(2)
    return today - dt.timedelta(days={"d": 1, "w": 7, "m": 30, "y": 365}[unit] * n)


FIELD_KEYS = {"from": "FROM", "to": "TO", "cc": "CC", "bcc": "BCC", "subject": "SUBJECT"}
IS_KEYS = {"unread": ["UNSEEN"], "read": ["SEEN"], "starred": ["FLAGGED"], "flagged": ["FLAGGED"], "answered": ["ANSWERED"], "draft": ["DRAFT"]}


def translate_query(query: str | None, today: dt.date | None = None) -> list[tuple[str, bool]]:
    """Dịch cú pháp kiểu Gmail → danh sách (token, là_giá_trị_cần_nháy). Rỗng → ALL."""
    today = today or dt.date.today()
    out: list[tuple[str, bool]] = []
    try:
        tokens = shlex.split(query or "")
    except ValueError as exc:
        raise MailError(f"--query sai dấu nháy: {exc}")
    for tok in tokens:
        neg = tok.startswith("-") and len(tok) > 1
        t = tok[1:] if neg else tok
        crit: list[tuple[str, bool]]
        key, sep, val = t.partition(":")
        key = key.lower()
        if sep and key in FIELD_KEYS and val:
            crit = [(FIELD_KEYS[key], False), (val, True)]
        elif sep and key == "is" and val.lower() in IS_KEYS:
            crit = [(k, False) for k in IS_KEYS[val.lower()]]
        elif sep and key == "has" and val.lower() == "attachment":
            crit = [("HEADER", False), ("Content-Type", True), ("multipart/mixed", True)]
        elif sep and key == "newer_than" and val:
            crit = [("SINCE", False), (imap_date(_relative(val, today)), False)]
        elif sep and key == "older_than" and val:
            crit = [("BEFORE", False), (imap_date(_relative(val, today)), False)]
        elif sep and key in ("after", "since") and val:
            crit = [("SINCE", False), (imap_date(_parse_date(val)), False)]
        elif sep and key == "before" and val:
            crit = [("BEFORE", False), (imap_date(_parse_date(val)), False)]
        else:
            crit = [("TEXT", False), (t, True)]
        out += ([("NOT", False)] if neg else []) + crit
    return out or [("ALL", False)]


def imap_search(m: imaplib.IMAP4, criteria: list[tuple[str, bool]]) -> list[int]:
    """UID SEARCH. Có ký tự ngoài ASCII → gửi CHARSET UTF-8 (giá trị là byte UTF-8 trong dấu nháy)."""
    values = [v for v, quoted in criteria if quoted]
    utf8 = any(not v.isascii() for v in values)
    args: list = []
    if utf8:
        args += ["CHARSET", "UTF-8"]
    for v, quoted in criteria:
        s = _q(v) if quoted else v
        args.append(s.encode("utf-8") if utf8 else s)
    typ, data = m.uid("SEARCH", *args)
    if typ != "OK":
        raise MailError(f"Máy chủ thư không hiểu truy vấn tìm kiếm ({data[0].decode('utf-8', 'replace') if data and data[0] else typ}).")
    return sorted(int(x) for x in (data[0] or b"").split())


# ── Lấy thư ─────────────────────────────────────────────────────────────────────────────────────


def parse_fetch(data: list) -> dict[int, dict]:
    """Gom phản hồi FETCH của imaplib → {uid: {flags, raw}}; chịu được FLAGS/UID đứng trước hoặc sau khối nội dung."""
    out: dict[int, dict] = {}
    cur: dict | None = None
    for item in data:
        if isinstance(item, tuple):
            meta, payload = item
            cur = {"flags": [], "raw": payload}
            _absorb_meta(cur, meta)
            if cur.get("uid") is not None:
                out[cur["uid"]] = cur
        elif isinstance(item, (bytes, bytearray)) and cur is not None:
            _absorb_meta(cur, bytes(item))
            if cur.get("uid") is not None:
                out[cur["uid"]] = cur
    return out


def _absorb_meta(cur: dict, meta: bytes) -> None:
    text = meta.decode("utf-8", "replace")
    mo = re.search(r"UID (\d+)", text)
    if mo:
        cur["uid"] = int(mo.group(1))
    mo = re.search(r"FLAGS \(([^)]*)\)", text)
    if mo:
        cur["flags"] = mo.group(1).split()


HEADER_FIELDS = "FROM TO CC SUBJECT DATE MESSAGE-ID IN-REPLY-TO REFERENCES REPLY-TO " + gm.SENDER_HEADER.upper()


def fetch_headers(m: imaplib.IMAP4, uids: list[int]) -> dict[int, dict]:
    if not uids:
        return {}
    typ, data = m.uid("FETCH", ",".join(map(str, uids)), f"(UID FLAGS BODY.PEEK[HEADER.FIELDS ({HEADER_FIELDS})])")
    if typ != "OK":
        raise MailError("Không lấy được tiêu đề thư.")
    return parse_fetch(data)


def fetch_full(m: imaplib.IMAP4, uid: int) -> dict:
    typ, data = m.uid("FETCH", str(uid), "(UID FLAGS BODY.PEEK[])")  # PEEK: đọc không tự đánh dấu "đã đọc"
    got = parse_fetch(data) if typ == "OK" else {}
    if uid not in got or not got[uid].get("raw"):
        raise MailError(f"Không thấy thư uid={uid} trong thư mục đang mở.")
    return got[uid]


def parse_message(raw: bytes) -> email.message.EmailMessage:
    return email.message_from_bytes(raw, policy=email.policy.default)  # type: ignore[return-value]


def _hdr(msg, name: str) -> str:
    try:
        return str(msg.get(name, "") or "").strip()
    except Exception:
        return ""


def _fmt_date(value: str) -> str:
    try:
        return email.utils.parsedate_to_datetime(value).astimezone().strftime("%Y-%m-%d %H:%M")
    except Exception:
        return value


def _sort_key(item: dict):
    try:
        return email.utils.parsedate_to_datetime(item["date_raw"]).timestamp()
    except Exception:
        return 0.0


def summary_view(uid: int, flags: list[str], raw: bytes, folder: str) -> dict:
    msg = parse_message(raw)
    return {
        "uid": uid, "folder": folder, "unread": "\\Seen" not in flags, "flagged": "\\Flagged" in flags,
        "date": _fmt_date(_hdr(msg, "Date")), "date_raw": _hdr(msg, "Date"),
        "from": _hdr(msg, "From"), "to": _hdr(msg, "To"), "cc": _hdr(msg, "Cc"), "subject": _hdr(msg, "Subject") or "(không tiêu đề)",
        "message_id": _hdr(msg, "Message-ID"), "in_reply_to": _hdr(msg, "In-Reply-To"), "references": _hdr(msg, "References"),
        "reply_to": _hdr(msg, "Reply-To"), "sender_tag": _hdr(msg, gm.SENDER_HEADER),
    }


def message_view(uid: int, flags: list[str], raw: bytes, folder: str, max_chars: int = 20000) -> dict:
    msg = parse_message(raw)
    view = summary_view(uid, flags, raw, folder)
    text = ""
    try:
        body = msg.get_body(preferencelist=("plain", "html"))
        if body is not None:
            content = body.get_content()
            text = gm._html_to_text(content) if body.get_content_type() == "text/html" else content
    except Exception as exc:  # thư hỏng mã hoá: vẫn trả phần còn lại
        text = f"(không giải mã được nội dung: {exc})"
    files = []
    for part in msg.iter_attachments():
        payload = part.get_payload(decode=True) or b""
        files.append({"filename": part.get_filename() or "(không tên)", "type": part.get_content_type(), "size": len(payload)})
    truncated = bool(max_chars) and len(text) > max_chars
    view.update({"text": text[:max_chars] if truncated else text, "truncated": truncated, "attachments": files})
    return view


def print_view(v: dict) -> None:
    mark = ("●" if v["unread"] else " ") + ("★" if v["flagged"] else " ")
    print(f"── [{v['folder']} #{v['uid']}] {mark} {v['date']}")
    print(f"Từ: {v['from']}\nĐến: {v['to']}" + (f"\nCc: {v['cc']}" if v["cc"] else ""))
    print(f"Tiêu đề: {v['subject']}\nMessage-ID: {v['message_id']}")
    for a in v.get("attachments", []):
        print(f"Đính kèm: {a['filename']} ({a['type']}, {a['size']} byte)")
    print()
    print(v.get("text", "").rstrip() + ("\n…(đã cắt, dùng --max-chars 0 để xem đủ)" if v.get("truncated") else ""))
    print()


# ── Ghép luồng thư ──────────────────────────────────────────────────────────────────────────────


def _ids(value: str) -> list[str]:
    return re.findall(r"<[^<>\s]+>", value or "")


def thread_root(view: dict) -> str:
    refs = _ids(view["references"])
    return refs[0] if refs else (_ids(view["in_reply_to"]) or _ids(view["message_id"]) or [""])[0]


def thread_criteria(root: str) -> list[tuple[str, bool]]:
    return [("OR", False), ("OR", False),
            ("HEADER", False), ("Message-ID", True), (root, True),
            ("HEADER", False), ("References", True), (root, True),
            ("HEADER", False), ("In-Reply-To", True), (root, True)]


def thread_folders(folders: list[dict]) -> list[str]:
    out = []
    for f in folders:
        if "\\noselect" in f["flags"] or any(r in f["flags"] for r in SKIP_ROLES):
            continue
        if f["name"].lower().split("/")[-1].split(".")[-1] in SKIP_NAMES:
            continue
        out.append(f["name"])
    return out


def collect_thread(m: imaplib.IMAP4, folder: str, uid: int) -> list[dict]:
    """Ghép luồng của thư (folder, uid): trả list view tóm tắt (kèm `raw` để đọc tiếp), cũ → mới."""
    select_folder(m, folder)
    head = fetch_headers(m, [uid]).get(uid)
    if not head:
        raise MailError(f"Không thấy thư uid={uid} trong '{folder}'.")
    base = summary_view(uid, head["flags"], head["raw"], folder)
    root = thread_root(base)
    found: dict[str, dict] = {(base["message_id"] or f"{folder}#{uid}"): base}
    if root:
        for fname in thread_folders(list_folders(m)):
            try:
                select_folder(m, fname)
                uids = imap_search(m, thread_criteria(root))
            except MailError:
                continue
            for u, h in fetch_headers(m, uids).items():
                v = summary_view(u, h["flags"], h["raw"], fname)
                found.setdefault(v["message_id"] or f"{fname}#{u}", v)
    return sorted(found.values(), key=_sort_key)


# ── Chống tự duyệt cho trả lời ──────────────────────────────────────────────────────────────────


def assert_thread_safe(thread: list[dict]) -> None:
    """Cùng cổng với send_email._assert_thread_not_approval, nhưng đọc luồng từ IMAP: luồng mang tag [UAC-…]/[ASA-…]
    hoặc có thư do hộp thư bot autopilot gửi thì từ chối."""
    for v in thread:
        if gm.APPROVAL_THREAD_RE.search(gm._fold(v["subject"])):
            gm._refuse_approval([f"luồng mang tag của máy: {v['subject'][:80]!r}"])
        if gm._is_autopilot_sender(v["sender_tag"]) or gm.is_bot_message_id(v["message_id"]):
            gm._refuse_approval([f"luồng có thư do hộp thư bot autopilot gửi ({v['subject'][:60]!r})"])


def reply_context(view: dict, me: str, reply_all: bool) -> gm.ReplyContext:
    sender = view["reply_to"] or view["from"]
    to = [a for _, a in getaddresses([sender]) if a]
    cc: list[str] = []
    if me and any(a.lower() == me.lower() for a in to):  # thư gốc do chính mình gửi → trả lời tiếp cho người nhận gốc
        to = [a for _, a in getaddresses([view["to"]]) if a]
    if reply_all:
        taken = {t.lower() for t in to}
        for _, addr in getaddresses([v for v in (view["to"], view["cc"]) if v]):   # bỏ trường rỗng: getaddresses chặt trả [] khi có phần tử rỗng
            if addr and addr.lower() != me.lower() and addr.lower() not in taken:
                cc.append(addr)
                taken.add(addr.lower())
    return gm.ReplyContext(
        thread_id=thread_root(view), message_id=view["message_id"], references=view["references"], subject=view["subject"],
        to=to, cc=cc, origin_autopilot=gm._is_autopilot_sender(view["sender_tag"]),
    )


# ── Dựng thư gửi đi ─────────────────────────────────────────────────────────────────────────────


def finalize_message(msg: EmailMessage, me: str, from_name: str | None = None) -> EmailMessage:
    """Gắn From/Date/Message-ID. From CHỈ được là địa chỉ của chính tài khoản (chống giả mạo người gửi)."""
    name, addr = parseaddr(from_name or "")
    if "@" not in addr:  # chỉ có tên hiển thị ("Marketing Team"), không kèm địa chỉ
        name, addr = (from_name or "").strip(), ""
    if addr and addr.lower() != me.lower():
        raise MailError(f"--from-name chứa địa chỉ {addr} khác tài khoản đã nối ({me}). Chỉ được đổi tên hiển thị.")
    display = name
    for h in ("From", "Date"):
        if h in msg:
            del msg[h]
    msg["From"] = formataddr((display, me)) if display else me
    msg["Date"] = formatdate(localtime=True)
    if "Message-ID" not in msg:  # thư bot autopilot tự mang Message-ID nhận diện (build_autopilot_message) → không được đè
        msg["Message-ID"] = make_msgid(domain=me.split("@", 1)[1] if "@" in me else None)
    return msg


def wire_message(msg: EmailMessage) -> tuple[EmailMessage, list[str]]:
    """Bản gửi qua SMTP: người nhận thật = To+Cc+Bcc, nhưng header Bcc phải bỏ để người khác không thấy."""
    recipients = [a for _, a in getaddresses([str(v) for v in (msg.get("To", ""), msg.get("Cc", ""), msg.get("Bcc", "")) if v]) if a]   # bỏ trường rỗng (xem reply_context)
    out = email.message_from_bytes(msg.as_bytes(), policy=email.policy.SMTP)
    if "Bcc" in out:
        del out["Bcc"]
    return out, recipients  # type: ignore[return-value]


def summarize(msg: EmailMessage, args: argparse.Namespace, reply: gm.ReplyContext | None = None) -> str:
    return gm._summary(msg, args, reply)


# ── Lệnh ────────────────────────────────────────────────────────────────────────────────────────


def cmd_login(args: argparse.Namespace) -> None:
    import getpass

    existing = {}
    if CREDENTIALS.is_file():
        try:
            existing = json.loads(CREDENTIALS.read_text(encoding="utf-8"))
        except ValueError:
            pass
    addr = args.email or input(f"Email công ty{' [' + existing['email'] + ']' if existing.get('email') else ''}: ").strip() or existing.get("email", "")
    if not addr or "@" not in addr:
        raise MailError("Email không hợp lệ.")
    password = sys.stdin.readline().rstrip("\r\n") if args.password_stdin else getpass.getpass("Mật khẩu hộp thư (gõ không hiện chữ): ")
    if not password:
        raise MailError("Chưa nhập mật khẩu.")
    found = discover_servers(addr)
    if args.imap_host:
        found["imap_host"] = args.imap_host
    if args.smtp_host:
        found["smtp_host"] = args.smtp_host
    source = found.pop("discovered_from", "")
    cred = {**found, "email": addr, "password": password, "smtp_security": smtp_security_for(found["smtp_port"])}
    print(f"Máy chủ thư: IMAP {cred['imap_host']}:{cred['imap_port']} · SMTP {cred['smtp_host']}:{cred['smtp_port']} (tìm từ: {source or 'tham số tay'}).")
    m = imap_connect(cred)
    typ, data = m.select("INBOX", readonly=True)
    print(f"IMAP: đăng nhập OK, INBOX có {int(data[0]) if data and data[0] else 0} thư.")
    m.logout()
    smtp_error = None
    tried = [(cred["smtp_port"], cred["smtp_security"])] + [alt for alt in ((587, "starttls"), (465, "ssl")) if alt != (cred["smtp_port"], cred["smtp_security"])]
    for port, mode in tried:  # cấu hình tự tìm đôi khi sai cổng/kiểu mã hoá → thử nốt hai cổng chuẩn
        try:
            smtp_connect({**cred, "smtp_port": port, "smtp_security": mode}).quit()
            cred["smtp_port"], cred["smtp_security"], smtp_error = port, mode, None
            print(f"SMTP: đăng nhập OK ({cred['smtp_host']}:{port}, {mode}).")
            break
        except MailError as exc:
            smtp_error = smtp_error or exc
    if smtp_error:
        print(f"CẢNH BÁO — {smtp_error}\n(Đọc thư vẫn dùng được; gửi thư chưa được cho tới khi sửa.)")
    save_credentials(cred)
    print(f"Đã lưu {CREDENTIALS.relative_to(ROOT)} (chỉ nằm trên máy này, không lên git).")


def cmd_check(args: argparse.Namespace) -> None:
    cred = load_credentials()
    m = imap_connect(cred)
    folders = list_folders(m)
    n = select_folder(m, "INBOX")
    unseen = len(imap_search(m, [("UNSEEN", False)]))
    print(f"IMAP OK — {cred['email']} @ {cred['imap_host']}: INBOX {n} thư, {unseen} chưa đọc, {len(folders)} thư mục.")
    print(f"Thư Đã gửi: {find_folder(folders, chr(92) + 'sent', ('sent', 'sent items', 'sent messages')) or 'KHÔNG THẤY'} · "
          f"Nháp: {find_folder(folders, chr(92) + 'drafts', ('drafts', 'draft')) or 'KHÔNG THẤY'}")
    m.logout()
    try:
        smtp_connect(cred).quit()
        print(f"SMTP OK — {cred['smtp_host']}:{cred['smtp_port']} ({cred['smtp_security']}).")
    except MailError as exc:
        print(f"SMTP LỖI — {exc}")


def cmd_folders(args: argparse.Namespace) -> None:
    m = imap_connect(load_credentials())
    for f in list_folders(m):
        role = next((fl for fl in f["flags"] if fl in ("\\sent", "\\drafts", "\\trash", "\\junk", "\\archive")), "")
        print(f"{f['name']}{'  ' + role if role else ''}")
    m.logout()


def cmd_search(args: argparse.Namespace) -> None:
    m = imap_connect(load_credentials())
    select_folder(m, args.folder)
    uids = imap_search(m, translate_query(args.query))
    total = len(uids)
    uids = uids[-args.max:][::-1] if args.max else uids[::-1]  # mới nhất trước
    heads = fetch_headers(m, uids)
    rows = [summary_view(u, heads[u]["flags"], heads[u]["raw"], args.folder) for u in uids if u in heads]
    m.logout()
    if args.json:
        print(json.dumps([{k: v for k, v in r.items() if k != "date_raw"} for r in rows], ensure_ascii=False, indent=2))
        return
    print(f"{total} thư khớp trong {args.folder} (hiện {len(rows)} thư mới nhất). Đọc: read --id <uid> --folder {args.folder}")
    for r in rows:
        mark = ("●" if r["unread"] else " ") + ("★" if r["flagged"] else " ")
        print(f"#{r['uid']:<7} {mark} {r['date']}  {r['from'][:38]:<38}  {r['subject'][:80]}")


def _save_attachments(raw: bytes, directory: str, uid: int) -> list[str]:
    out_dir = Path(directory)
    out_dir.mkdir(parents=True, exist_ok=True)
    saved = []
    for i, part in enumerate(parse_message(raw).iter_attachments(), 1):
        name = re.sub(r"[^\w.\- ]", "_", part.get_filename() or f"attachment-{i}")[:120] or f"attachment-{i}"
        target = out_dir / f"{uid}-{name}"
        target.write_bytes(part.get_payload(decode=True) or b"")
        saved.append(str(target))
    return saved


def cmd_read(args: argparse.Namespace) -> None:
    if bool(args.id) == bool(args.thread):
        raise MailError("Cần đúng một trong --id <uid> hoặc --thread <uid>.")
    m = imap_connect(load_credentials())
    views: list[dict] = []
    saved: list[str] = []
    if args.thread:
        thread = collect_thread(m, args.folder, int(args.thread))
        for v in thread:
            select_folder(m, v["folder"])
            full = fetch_full(m, v["uid"])
            views.append(message_view(v["uid"], full["flags"], full["raw"], v["folder"], args.max_chars))
            if args.save_attachments:
                saved += _save_attachments(full["raw"], args.save_attachments, v["uid"])
    else:
        select_folder(m, args.folder)
        full = fetch_full(m, int(args.id))
        views.append(message_view(int(args.id), full["flags"], full["raw"], args.folder, args.max_chars))
        if args.save_attachments:
            saved += _save_attachments(full["raw"], args.save_attachments, int(args.id))
    m.logout()
    for v in views:
        v.pop("date_raw", None)
    if args.json:
        print(json.dumps(views, ensure_ascii=False, indent=2))
    else:
        if args.thread:
            print(f"Luồng {len(views)} thư (cũ → mới), theo header Message-ID/References.\n")
        for v in views:
            print_view(v)
            if args.headers:
                print(f"  Reply-To: {v['reply_to'] or '-'} · In-Reply-To: {v['in_reply_to'] or '-'}\n  References: {v['references'] or '-'}\n"
                      f"  {gm.SENDER_HEADER}: {v['sender_tag'] or '-'}\n")
    for p in saved:
        print(f"Đã lưu đính kèm: {p}")


def _mail_identity(dry_run: bool) -> str:
    try:
        return load_credentials()["email"]
    except MailError:
        if dry_run:
            return "(chua-noi-hop-thu)@example.com"  # --dry-run không cần đăng nhập
        raise


def _store_copy(m: imaplib.IMAP4, msg: EmailMessage, role: str, names: tuple[str, ...], flags: str) -> str | None:
    folder = find_folder(list_folders(m), role, names)
    if not folder:
        return None
    typ, _ = m.append(_q(folder), flags, imaplib.Time2Internaldate(dt.datetime.now(dt.timezone.utc)), msg.as_bytes(policy=email.policy.SMTP))
    return folder if typ == "OK" else None


def _deliver(msg: EmailMessage, args: argparse.Namespace, as_draft: bool, reply: gm.ReplyContext | None, mark_uid: tuple[str, int] | None = None) -> None:
    print("DRY-RUN — " + summarize(msg, args, reply) if args.dry_run else "")
    if args.dry_run:
        return
    cred = load_credentials()
    if as_draft:
        m = imap_connect(cred)
        folder = _store_copy(m, msg, "\\drafts", ("drafts", "draft"), "(\\Draft)")
        m.logout()
        if not folder:
            raise MailError("Không tìm thấy thư mục Nháp để lưu.")
        print(f"Đã lưu nháp vào '{utf7_decode(folder)}': " + summarize(msg, args, reply))
        return
    wire, recipients = wire_message(msg)
    s = smtp_connect(cred)
    try:
        refused = s.send_message(wire, from_addr=cred["email"], to_addrs=recipients)
    except smtplib.SMTPException as exc:
        raise MailError(f"Máy chủ thư không nhận thư ({type(exc).__name__}: {exc}).")
    finally:
        try:
            s.quit()
        except Exception:
            pass
    if refused:
        print(f"CẢNH BÁO — máy chủ từ chối một phần người nhận: {refused}")
    print("Đã gửi: " + summarize(msg, args, reply))
    m = imap_connect(cred)  # máy chủ này không tự lưu Đã gửi → tự chép vào
    sent = _store_copy(m, msg, "\\sent", ("sent", "sent items", "sent messages"), "(\\Seen)")
    if mark_uid:
        try:
            select_folder(m, mark_uid[0], readonly=False)
            m.uid("STORE", str(mark_uid[1]), "+FLAGS", "(\\Answered)")
        except MailError:
            pass
    m.logout()
    print(f"Bản lưu trong Đã gửi: {utf7_decode(sent) if sent else 'KHÔNG lưu được (thư vẫn đã gửi)'}")


def cmd_send(args: argparse.Namespace, as_draft: bool = False) -> None:
    me = _mail_identity(args.dry_run)
    msg = finalize_message(gm.build_message(args), me, args.from_name)
    _deliver(msg, args, as_draft, None)


def cmd_reply(args: argparse.Namespace) -> None:
    if not args.id:
        raise MailError("Trả lời cần --id <uid> (lấy từ search/read).")
    cred = load_credentials()
    m = imap_connect(cred)
    thread = collect_thread(m, args.folder, int(args.id))
    m.logout()
    assert_thread_safe(thread)  # cổng chống tự duyệt, đọc cả luồng thật (không tin tiêu đề người dùng gõ)
    target = next(v for v in thread if v["uid"] == int(args.id) and v["folder"] == args.folder)
    ctx = reply_context(target, cred["email"], args.reply_all)
    msg = finalize_message(gm.build_message(args, ctx), cred["email"], args.from_name)
    _deliver(msg, args, args.draft, ctx, mark_uid=(args.folder, int(args.id)))


def cmd_mark(args: argparse.Namespace) -> None:
    ops = [(args.read, "+FLAGS", "\\Seen"), (args.unread, "-FLAGS", "\\Seen"), (args.flag, "+FLAGS", "\\Flagged"), (args.unflag, "-FLAGS", "\\Flagged")]
    todo = [(op, fl) for on, op, fl in ops if on]
    if not todo:
        raise MailError("Chọn ít nhất một cờ: --read / --unread / --flag / --unflag.")
    m = imap_connect(load_credentials())
    select_folder(m, args.folder, readonly=False)
    for op, fl in todo:
        typ, _ = m.uid("STORE", str(args.id), op, f"({fl})")
        if typ != "OK":
            raise MailError(f"Không đổi được cờ {fl} cho uid={args.id}.")
    m.logout()
    print(f"Đã cập nhật uid={args.id} trong {args.folder}: " + ", ".join(f"{op[0]}{fl}" for op, fl in todo))


# ── Tham số dòng lệnh ───────────────────────────────────────────────────────────────────────────


def _compose_flags(p: argparse.ArgumentParser, subject_required: bool) -> None:
    p.add_argument("--to", nargs="+", help="Người nhận (cách nhau bằng khoảng trắng, dấu phẩy hoặc chấm phẩy).")
    p.add_argument("--cc", nargs="+")
    p.add_argument("--bcc", nargs="+")
    p.add_argument("--subject", required=subject_required, help="Tiêu đề." + ("" if subject_required else " Bỏ trống = tự đặt 'Re: <tiêu đề gốc>'."))
    p.add_argument("--body", help="Nội dung chữ thường.")
    p.add_argument("--body-file", help="Đọc nội dung chữ thường từ file UTF-8.")
    p.add_argument("--html", help="Nội dung HTML.")
    p.add_argument("--html-file", help="Đọc nội dung HTML từ file UTF-8.")
    p.add_argument("--attach", nargs="+", help="File đính kèm.")
    p.add_argument("--inline", nargs="+", help="Ảnh nhúng trong thân HTML, dạng cid=đường_dẫn (HTML gọi bằng src=\"cid:<cid>\").")
    p.add_argument("--from-name", help='Tên hiển thị người gửi, vd "Marketing Team" (nếu kèm địa chỉ thì phải là địa chỉ của chính tài khoản).')
    p.add_argument("--product", "-P", help="Mã sản phẩm đang làm việc (ghi vào header người gửi, như send_email.py).")
    p.add_argument("--dry-run", action="store_true", help="Chỉ dựng và in tóm tắt, KHÔNG gửi / KHÔNG lưu nháp.")


def _build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="Hộp thư công ty trên máy chủ thư riêng (IMAP/SMTP): đọc/tìm thư, đọc luồng, gửi, nháp, trả lời đúng luồng.")
    sub = ap.add_subparsers(dest="cmd", metavar="{login,check,folders,search,read,send,draft,reply,mark}")

    lg = sub.add_parser("login", help="Nối hộp thư (chạy 1 lần).")
    lg.add_argument("--email", help="Địa chỉ email công ty.")
    lg.add_argument("--password-stdin", action="store_true", help="Đọc mật khẩu từ stdin (thay vì hỏi).")
    lg.add_argument("--imap-host", help="Ép máy chủ IMAP (chỉ khi tự tìm không ra).")
    lg.add_argument("--smtp-host", help="Ép máy chủ SMTP (chỉ khi tự tìm không ra).")

    sub.add_parser("check", help="Kiểm tra đã nối được IMAP + SMTP.")
    sub.add_parser("folders", help="Liệt kê thư mục.")

    s = sub.add_parser("search", aliases=["list"], help="Tìm/liệt kê thư (cú pháp kiểu Gmail).")
    s.add_argument("--folder", default="INBOX")
    s.add_argument("--query", "-q", help='vd "from:a@x.com is:unread newer_than:7d"')
    s.add_argument("--max", type=int, default=20, help="Số thư mới nhất hiển thị (0 = tất cả).")
    s.add_argument("--json", action="store_true")

    r = sub.add_parser("read", help="Đọc 1 thư hoặc cả luồng.")
    r.add_argument("--id", help="uid thư (lấy từ search).")
    r.add_argument("--thread", help="uid thư thuộc luồng cần đọc cả cuộc hội thoại.")
    r.add_argument("--folder", default="INBOX")
    r.add_argument("--max-chars", type=int, default=20000, help="Cắt nội dung mỗi thư ở N ký tự (0 = không cắt).")
    r.add_argument("--json", action="store_true")
    r.add_argument("--headers", action="store_true", help="In thêm Reply-To / In-Reply-To / References / " + gm.SENDER_HEADER + ".")
    r.add_argument("--save-attachments", metavar="THƯ_MỤC", help="Lưu file đính kèm vào thư mục này.")

    _compose_flags(sub.add_parser("send", help="Gửi thư mới."), True)
    _compose_flags(sub.add_parser("draft", help="Lưu thư mới vào Nháp (không gửi)."), True)

    rp = sub.add_parser("reply", help="Trả lời đúng luồng (In-Reply-To, References, 'Re:').")
    _compose_flags(rp, False)
    rp.add_argument("--id", help="uid thư cần trả lời.")
    rp.add_argument("--folder", default="INBOX")
    rp.add_argument("--draft", action="store_true", help="Lưu vào Nháp thay vì gửi ngay.")
    rp.add_argument("--reply-all", action="store_true", help="Trả lời tất cả (người gửi + To/Cc gốc, trừ chính mình).")

    mk = sub.add_parser("mark", help="Đánh dấu đã đọc / chưa đọc / gắn sao.")
    mk.add_argument("--id", required=True)
    mk.add_argument("--folder", default="INBOX")
    mk.add_argument("--read", action="store_true")
    mk.add_argument("--unread", action="store_true")
    mk.add_argument("--flag", action="store_true")
    mk.add_argument("--unflag", action="store_true")
    return ap


# ── Tự kiểm offline ─────────────────────────────────────────────────────────────────────────────


def selftest() -> int:
    import tempfile

    fails: list[str] = []

    def chk(name: str, cond: bool, detail: str = "") -> None:
        print(("OK   " if cond else "FAIL ") + name + (f" — {detail}" if detail and not cond else ""))
        if not cond:
            fails.append(name)

    def refused(fn) -> bool:
        try:
            fn()
        except SystemExit:
            return True
        return False

    # 1. UTF-7 tên thư mục
    for name in ("INBOX", "Thư đã gửi", "A & B", "Sent Items", "Lưu trữ/2026"):
        chk(f"utf7 vòng tròn {name!r}", utf7_decode(utf7_encode(name)) == name)
    chk("utf7 giải mã mẫu RFC", utf7_decode("~peter/mail/&U,BTFw-/&ZeVnLIqe-") == "~peter/mail/台北/日本語")

    # 2. Dòng LIST
    f = parse_list_line(b'(\\HasNoChildren \\Sent) "/" "Sent Items"')
    chk("parse LIST có cờ \\Sent", bool(f) and f["name"] == "Sent Items" and "\\sent" in f["flags"], str(f))
    f2 = parse_list_line(b'(\\HasNoChildren) "." INBOX')
    chk("parse LIST tên không nháy", bool(f2) and f2["name"] == "INBOX", str(f2))
    folders = [parse_list_line(x) for x in (b'(\\HasNoChildren) "." INBOX', b'(\\HasNoChildren) "." "Sent Items"', b'(\\HasNoChildren \\Drafts) "." Nhap', b'(\\HasNoChildren) "." Junk')]
    chk("tìm Sent theo tên", find_folder(folders, "\\sent", ("sent", "sent items")) == "Sent Items")
    chk("tìm Drafts theo cờ", find_folder(folders, "\\drafts", ("drafts",)) == "Nhap")
    chk("ghép luồng bỏ Junk", "Junk" not in thread_folders(folders) and "INBOX" in thread_folders(folders))

    # 3. Dịch truy vấn
    today = dt.date(2026, 11, 16)
    q = translate_query('from:a@x.com is:unread newer_than:7d subject:"báo cáo" -from:spam@x.com hello', today)
    flat = [t for t, _ in q]
    chk("query: FROM/UNSEEN/SINCE/SUBJECT/NOT/TEXT", flat == ["FROM", "a@x.com", "UNSEEN", "SINCE", "09-Nov-2026", "SUBJECT", "báo cáo", "NOT", "FROM", "spam@x.com", "TEXT", "hello"], str(flat))
    chk("query rỗng = ALL", translate_query("", today) == [("ALL", False)])
    chk("query ngày tuyệt đối", [t for t, _ in translate_query("after:2026/11/01 before:2026-11-15", today)] == ["SINCE", "01-Nov-2026", "BEFORE", "15-Nov-2026"])
    chk("query sai ngày bị từ chối", refused(lambda: translate_query("newer_than:abc", today)))

    class FakeIMAP:
        def __init__(self) -> None:
            self.calls: list[tuple] = []

        def uid(self, *a):
            self.calls.append(a)
            return "OK", [b"3 7 5"]

    fk = FakeIMAP()
    res = imap_search(fk, [("SUBJECT", False), ("báo cáo", True)])  # type: ignore[arg-type]
    chk("search UTF-8 gửi CHARSET + byte", fk.calls[-1][:3] == ("SEARCH", "CHARSET", "UTF-8") and isinstance(fk.calls[-1][-1], bytes) and res == [3, 5, 7], str(fk.calls[-1]))
    imap_search(fk, [("FROM", False), ("a@x.com", True)])  # type: ignore[arg-type]
    chk("search ASCII không CHARSET", fk.calls[-1] == ("SEARCH", "FROM", '"a@x.com"'), str(fk.calls[-1]))
    chk("tiêu chí luồng có OR OR", [t for t, _ in thread_criteria("<r@x>")][:2] == ["OR", "OR"])

    # 4. Phản hồi FETCH kiểu Dovecot (FLAGS trước và sau khối nội dung)
    data = [(b"1 (UID 12 FLAGS (\\Seen) BODY[HEADER.FIELDS (FROM)] {20}", b"From: a@x.com\r\n\r\n"), b")",
            (b"2 (UID 13 BODY[HEADER.FIELDS (FROM)] {20}", b"From: b@x.com\r\n\r\n"), b" FLAGS (\\Flagged))"]
    got = parse_fetch(data)
    chk("parse FETCH flags trước/sau", got[12]["flags"] == ["\\Seen"] and got[13]["flags"] == ["\\Flagged"] and got[13]["raw"].startswith(b"From: b"), str(got))

    # 5. Đọc thư: HTML + file đính kèm + tiêu đề tiếng Việt mã hoá
    m1 = EmailMessage()
    m1["From"] = "Nguyễn Văn A <a@example.com>"
    m1["To"] = "me@example.com"
    m1["Subject"] = "Báo cáo tuần ✓"
    m1["Date"] = "Mon, 16 Nov 2026 09:00:00 +0700"
    m1["Message-ID"] = "<root@example.com>"
    m1.set_content("Xin chào")
    m1.add_alternative("<p>Xin <b>chào</b></p>", subtype="html")
    m1.add_attachment(b"abc", maintype="application", subtype="pdf", filename="r.pdf")
    v = message_view(5, [], m1.as_bytes(), "INBOX")
    chk("đọc thư: tiêu đề + thân + đính kèm", v["subject"] == "Báo cáo tuần ✓" and "Xin chào" in v["text"] and v["attachments"] == [{"filename": "r.pdf", "type": "application/pdf", "size": 3}] and v["unread"], str(v)[:200])
    with tempfile.TemporaryDirectory() as td:
        saved = _save_attachments(m1.as_bytes(), td, 5)
        chk("lưu đính kèm", len(saved) == 1 and Path(saved[0]).read_bytes() == b"abc")

    # 6. Dựng thư + From + Bcc + cổng chống tự duyệt (cùng cổng với send_email.py)
    ns = argparse.Namespace(to=["b@x.com"], cc=None, bcc=["hidden@x.com"], subject="Hello", body="Nội dung", body_file=None, html=None, html_file=None,
                            attach=None, inline=None, from_name=None, product=None, dry_run=True, draft=False, reply_all=False, id=None, folder="INBOX")
    msg = finalize_message(gm.build_message(ns), "me@example.com")
    wire, rcpt = wire_message(msg)
    chk("From = tài khoản đã nối", msg["From"] == "me@example.com")
    chk("có header người gửi (gm.SENDER_HEADER)", bool(msg[gm.SENDER_HEADER]))
    pre = gm.build_message(ns)
    pre["Message-ID"] = gm.bot_message_id()
    chk("giữ Message-ID có sẵn (thư bot autopilot)", finalize_message(pre, "me@example.com")["Message-ID"] == pre["Message-ID"] and gm.is_bot_message_id(pre["Message-ID"]))
    chk("Bcc nhận thư nhưng không lộ header", "hidden@x.com" in rcpt and "Bcc" not in wire and "hidden@x.com" not in wire.as_string(), str(rcpt))
    # hồi quy 16/11/2026: getaddresses() chặt của Python 3.12 trả [('', '')] khi danh sách có phần tử RỖNG → thư chỉ có To (không
    # Cc/Bcc) mất hết người nhận khi gửi thật. wire_message / reply_context phải bỏ trường rỗng trước khi tách địa chỉ.
    only_to = argparse.Namespace(**{**vars(ns), "bcc": None, "cc": None})
    w_to, r_to = wire_message(finalize_message(gm.build_message(only_to), "me@example.com"))
    chk("thư CHỈ có To → đủ người nhận (không mất khi không có Cc/Bcc)", r_to == ["b@x.com"], str(r_to))
    to_bcc = argparse.Namespace(**{**vars(ns), "cc": None})
    w_tb, r_tb = wire_message(finalize_message(gm.build_message(to_bcc), "me@example.com"))
    chk("To + Bcc → CẢ HAI địa chỉ có mặt, Bcc không lộ header", sorted(r_tb) == ["b@x.com", "hidden@x.com"] and "Bcc" not in w_tb, str(r_tb))
    to_cc = argparse.Namespace(**{**vars(ns), "bcc": None, "cc": ["c@x.com"]})
    w_tc, r_tc = wire_message(finalize_message(gm.build_message(to_cc), "me@example.com"))
    chk("To + Cc (không Bcc) → đủ hai địa chỉ", sorted(r_tc) == ["b@x.com", "c@x.com"], str(r_tc))
    chk("từ chối From giả địa chỉ khác", refused(lambda: finalize_message(gm.build_message(ns), "me@example.com", "Boss <ceo@example.com>")))
    chk("cho đổi tên hiển thị", finalize_message(gm.build_message(ns), "me@example.com", "Marketing Team")["From"] == "Marketing Team <me@example.com>")
    ns_bad = argparse.Namespace(**{**vars(ns), "body": "DUYET GA-1"})
    chk("chặn dòng lệnh duyệt Autopilot", refused(lambda: gm.build_message(ns_bad)))
    ns_bad2 = argparse.Namespace(**{**vars(ns), "subject": "[UAC-DUYET] x"})
    chk("chặn tag luồng máy [UAC-…]", refused(lambda: gm.build_message(ns_bad2)))

    # 7. Trả lời: ngữ cảnh + cổng luồng
    base = {"uid": 5, "folder": "INBOX", "message_id": "<root@example.com>", "references": "", "in_reply_to": "", "reply_to": "", "from": "Nguyễn Văn A <a@example.com>",
            "to": "me@example.com, c@example.com", "cc": "d@example.com", "subject": "Báo cáo tuần", "sender_tag": ""}
    ctx = reply_context(base, "me@example.com", reply_all=True)
    chk("reply-all: To=người gửi, Cc=còn lại trừ mình", ctx.to == ["a@example.com"] and ctx.cc == ["c@example.com", "d@example.com"], str((ctx.to, ctx.cc)))
    ctx_nocc = reply_context({**base, "cc": ""}, "me@example.com", reply_all=True)
    chk("reply-all khi thư gốc KHÔNG có Cc → vẫn đủ Cc từ To gốc (không mất do trường rỗng)", ctx_nocc.to == ["a@example.com"] and ctx_nocc.cc == ["c@example.com"], str((ctx_nocc.to, ctx_nocc.cc)))
    ctx_only = reply_context({**base, "to": "me@example.com", "cc": ""}, "me@example.com", reply_all=True)
    chk("reply-all khi To gốc chỉ có mình, không Cc → To = người gửi, Cc rỗng", ctx_only.to == ["a@example.com"] and ctx_only.cc == [], str((ctx_only.to, ctx_only.cc)))
    rmsg = gm.build_message(argparse.Namespace(**{**vars(ns), "to": None, "bcc": None, "subject": None}), ctx)
    chk("reply: Re: + In-Reply-To + References", rmsg["Subject"] == "Re: Báo cáo tuần" and rmsg["In-Reply-To"] == "<root@example.com>" and "<root@example.com>" in rmsg["References"])
    chk("luồng sạch được trả lời", not refused(lambda: assert_thread_safe([base])))
    bot = {**base, "message_id": gm.bot_message_id()}
    chk("chặn trả lời vào luồng có thư của bot", refused(lambda: assert_thread_safe([base, bot])))
    chk("chặn luồng có tag [UAC-…]", refused(lambda: assert_thread_safe([{**base, "subject": "[UAC-TONG-HOP] 16/11"}])))
    chk("chặn khi thư gốc mang tag role=autopilot", refused(lambda: gm.build_message(argparse.Namespace(**{**vars(ns), "to": None, "bcc": None, "subject": None}),
                                                                                  reply_context({**base, "sender_tag": "send_email.py; role=autopilot"}, "me@example.com", False))))
    own = {**base, "from": "me@example.com", "to": "x@example.com"}
    chk("trả lời thư của chính mình → gửi cho người nhận gốc", reply_context(own, "me@example.com", False).to == ["x@example.com"])

    # 8. Chìa đăng nhập: lưu/đọc/thiếu trường
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "c.json"
        chk("thiếu file chìa → báo cách nối", refused(lambda: load_credentials(p)))
        save_credentials({"email": "me@example.com", "password": "pw", "imap_host": "mail.example.com", "smtp_host": "mail.example.com"}, p)
        cr = load_credentials(p)
        chk("đọc chìa + giá trị mặc định cổng", cr["imap_port"] == 993 and cr["smtp_port"] == 587 and cr["email"] == "me@example.com")
        p.write_text('{"email": "me@example.com"}', encoding="utf-8")
        chk("chìa thiếu mật khẩu bị từ chối", refused(lambda: load_credentials(p)))

    # 8b. Tự tìm máy chủ từ đuôi email (bộ lấy trang giả, không mạng)
    cfg = ('<clientConfig version="1.1"><emailProvider id="x"><incomingServer type="imap"><hostname>mx.example.com</hostname><port>993</port>'
           '<socketType>SSL</socketType></incomingServer><outgoingServer type="smtp"><hostname>mx.example.com</hostname><port>587</port>'
           '<socketType>SSL</socketType></outgoingServer></emailProvider></clientConfig>')
    seen: list[str] = []

    def fake_fetch(url: str):
        seen.append(url)
        return cfg if "mail.example.com/.well-known" in url else None

    d = discover_servers("me@example.com", fake_fetch)
    chk("autoconfig: lấy host + cổng IMAP/SMTP", (d["imap_host"], d["imap_port"], d["smtp_host"], d["smtp_port"]) == ("mx.example.com", 993, "mx.example.com", 587), str(d))
    chk("autoconfig: thử lần lượt các địa chỉ", len(seen) == 3 and seen[0].startswith("https://autoconfig.example.com"), str(seen))
    chk("kiểu mã hoá suy từ cổng (bỏ qua socketType sai)", smtp_security_for(587) == "starttls" and smtp_security_for(465) == "ssl")
    d2 = discover_servers("me@example.org", lambda u: None, lambda h, p: h)
    chk("không có autoconfig → rơi về mail.<đuôi>", d2["imap_host"] == "mail.example.org" and d2["smtp_host"] == "mail.example.org", str(d2))
    d3 = discover_servers("me@example.org", lambda u: None, lambda h, p: "mail.other.test")
    chk("sai tên trong chứng chỉ → dùng tên trong chứng chỉ", d3["imap_host"] == "mail.other.test" and "chứng chỉ" in d3["discovered_from"], str(d3))

    # 9. Chìa không được lên git
    ignored = os.popen(f'git -C "{ROOT}" check-ignore "config/mail-imap-credentials.json"').read().strip()
    chk("config/mail-imap-credentials.json nằm trong .gitignore", bool(ignored), "thêm vào .gitignore")

    print(f"\n{'TẤT CẢ ĐẠT' if not fails else 'LỖI: ' + ', '.join(fails)}")
    return 1 if fails else 0


def main() -> None:
    argv = sys.argv[1:]
    if argv[:1] == ["--selftest"]:
        raise SystemExit(selftest())
    ap = _build_parser()
    args = ap.parse_args(argv)
    handlers = {
        "login": cmd_login, "check": cmd_check, "folders": cmd_folders, "search": cmd_search, "list": cmd_search,
        "read": cmd_read, "send": cmd_send, "draft": lambda a: cmd_send(a, as_draft=True), "reply": cmd_reply, "mark": cmd_mark,
    }
    if not args.cmd:
        ap.print_help()
        raise SystemExit(2)
    handlers[args.cmd](args)


if __name__ == "__main__":
    main()
