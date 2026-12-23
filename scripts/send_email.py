#!/usr/bin/env python3
"""
send_email.py - Làm việc với Gmail bằng tài khoản Google CÁ NHÂN của người đang chạy: gửi, soạn nháp, đọc/tìm thư,
trả lời đúng thread, gắn/bỏ nhãn.

Điều kiện: đã chạy `python scripts/gmail_oauth.py` 1 lần (tạo config/gmail-personal-credentials.json, quyền `gmail.modify`:
đọc, tìm, nháp, gửi, trả lời, nhãn; KHÔNG xoá vĩnh viễn thư). Người gửi = tài khoản đã đăng nhập ở bước đó.
Hộp thư DÙNG CHUNG của team (vd artasyteam): thêm `--account <tên>` vào BẤT KỲ lệnh con nào (token riêng
`config/gmail-<tên>-credentials.json`, tạo bằng `gmail_oauth.py --account <tên>`); chỉ dùng được cho sản phẩm sở hữu hộp thư đó
(`gmail_account` ở config/projects.json) và bắt buộc nói rõ `--product <MÃ>` (hoặc PROJECT_CODE), sai sản phẩm thì dừng, không có cờ bỏ qua.

Lệnh con (bỏ lệnh con = `send`, giữ tương thích cách gọi cũ):
  send     gửi thư mới            --to --subject --body|--body-file|--html|--html-file [--attach] [--dry-run]
  draft    lưu thư mới vào Nháp   (cùng cờ như send)
  search   tìm/liệt kê thư        [--query "<cú pháp Gmail>"] [--label TÊN] [--max N] [--json]   (bí danh: list)
  read     đọc 1 thư / 1 thread   --id <messageId> | --thread <threadId> [--max-chars N] [--json]
  reply    trả lời ĐÚNG thread    --id <messageId> --body|--body-file [--draft] [--reply-all] [--dry-run]
  labels   liệt kê nhãn
  label    gắn/bỏ nhãn            --id <messageId> | --thread <threadId> [--add TÊN...] [--remove TÊN...] [--create] [--dry-run]

Ví dụ:
  python scripts/send_email.py --to a@x.com --subject "Báo cáo tuần" --body-file report.md --attach report.pdf
  python scripts/send_email.py send --to a@x.com --subject Test --html-file mail.html --dry-run   # chỉ dựng, không gửi
  python scripts/send_email.py send --to a@x.com --subject Test --html-file mail.html --inline hero=hero.jpg   # ảnh nhúng cid:hero
  python scripts/send_email.py --account artasyteam --product AA search --query "in:inbox" --max 5   # hộp thư dùng chung của AA
  python scripts/send_email.py search --query "is:unread from:creator@x.com newer_than:14d" --max 10
  python scripts/send_email.py read --thread 18f2a3b4c5d6e7f8
  python scripts/send_email.py reply --id 18f2a3b4c5d6e7f8 --body-file reply.txt --draft      # lưu nháp trả lời, chưa gửi
  python scripts/send_email.py reply --id 18f2a3b4c5d6e7f8 --body-file reply.txt --dry-run    # xem trước, không gửi/không lưu
  python scripts/send_email.py label --thread 18f2a3b4c5d6e7f8 --add "UGC/Đã trả lời" --remove UNREAD --create

Trả lời không cần gọi Gmail (kiểm thử/dry-run offline): thay --id bằng bối cảnh tự khai
  reply --in-reply-to "<abc@mail.gmail.com>" --thread-id <threadId> --orig-subject "Tiêu đề gốc" --to creator@x.com --body "..." --dry-run

Header xác thực thô (cho bộ xác minh thư duyệt): read --id <messageId> --headers [--json]
Tự kiểm offline (không mạng, không gửi gì): python scripts/send_email.py --selftest

CHỐNG TỰ DUYỆT (UAC Autopilot) — áp cho send / draft / reply và mọi script import build_message:
  • TỪ CHỐI (exit 1) khi tiêu đề hoặc thân (chữ/HTML, kể cả nội dung --body-file/--html-file, kể cả dòng trích dẫn
    "> …", gạch đầu dòng, số thứ tự "1.") có DÒNG bắt đầu bằng lệnh duyệt DUYET · TUCHOI · VETO · HOAN · DUNG ·
    TIEPTUC · KICHHOAT (đã quy chữ toàn khổ, ký tự ẩn, chữ Kirin giống Latin). Viết HOA thuần ASCII (DUYET, TU CHOI,
    DUNG…) → luôn chặn. Dạng khác (thường, có dấu, HOA có dấu như DỪNG) → chặn CHỈ khi từ kế tiếp là mã đề xuất GA-…,
    mã sản phẩm trong sổ, ALL hoặc HOAN + mã — nên "Đúng", "Dừng campaign", "ĐÚNG HẠN", ô bảng "Tiếp tục" vẫn gửi được.
    Không đọc được sổ sản phẩm → fail-closed: mọi từ 2–5 chữ/số sau lệnh đều coi là mã.
  • TỪ CHỐI tiêu đề mang MỌI tag luồng của máy [UAC-…] / [ASA-…] (DUYET, TIEPTUC, KICH-HOAT, CANH-BAO, XAC-NHAN,
    TONG-HOP…; cả –, _, dấu cách) và mọi trả lời vào luồng đó. Người duyệt nay trả lời được bằng CÂU TỰ NHIÊN (không
    có ngữ pháp để bắt), nên chặn thêm theo LUỒNG: thư không phải autopilot có In-Reply-To/References trỏ tới
    Message-ID của bot (tiền tố BOT_MSGID_PREFIX do build_autopilot_message đặt, hoặc id bot đọc lại từ sổ) hoặc trả
    lời một thư mang `role=autopilot` → từ chối.
    Trả lời gửi THẬT đọc lại tiêu đề + header người gửi + Message-ID cả luồng từ Gmail → token chỉ có quyền gửi
    (gmail.send) không trả lời được nữa, cần token quyền gmail.modify (mặc định của gmail_oauth.py). --dry-run không gọi Gmail.
  • File đính kèm KHÔNG được quét; header người gửi đi kèm cả thư marketing ra ngoài (send_campaign.py) — cố ý giữ.
  • Mọi thư dựng ở đây mang header `X-eUp-Sender: send_email.py[; product=<MÃ>]` — bộ xác minh loại mọi thư có header này.  agnostic-ok: tên header cố định cấp công ty
  Ngoại lệ DUY NHẤT: hộp thư bot của autopilot gọi build_autopilot_message() (tham số Python
  allow_approval_grammar=True; mã sản phẩm phải có trong sổ) rồi send_built_message(account=<hộp thư bot>) —
  hộp thư bot phải đúng `uac_autopilot_mailbox` / `asa_autopilot_mailbox` của sản phẩm đó HOẶC nhãn hộp của MÁY
  (.autopilot-runtime/machine.json → mailbox) khi máy đang GIỮ KHOÁ sản phẩm (xem dưới), không nhận token cá nhân.
  Cố ý KHÔNG có cờ dòng lệnh để CLI/phiên Claude không đi vòng được.

HỘP THƯ BOT AUTOPILOT (nhãn token khai ở `uac_autopilot_mailbox` / `asa_autopilot_mailbox` của sản phẩm, hoặc nhãn
hộp của máy — D6 · R5):
  • Mỗi máy tự chọn hộp gửi: `.autopilot-runtime/machine.json` → `mailbox` (gitignore; `install --yes --mailbox <nhãn>`).
    Nhãn đó là hộp bot của sản phẩm CHỈ khi máy đang giữ khoá (GG hoặc ASA, sản phẩm) — autopilot_core.claims.holds
    (đọc ref cục bộ, nhanh) qua autopilot_core.networks. Không có cờ dòng lệnh / biến môi trường nào khai được nhãn
    này; không giữ khoá → nhãn máy KHÔNG phải hộp bot của sản phẩm (từ chối như mọi hộp lạ).
  • Không cần `gmail_account`: engine đọc/gửi bằng nhãn đó cho ĐÚNG sản phẩm đang chạy (--product / PROJECT_CODE).
  • CHỈ đường gọi trong chương trình của engine/máy canh (_api/_access_token, send_built_message với thư autopilot,
    mailbox_address) dùng được hộp bot. Dòng lệnh KHÔNG dùng được hộp bot, kể cả đọc (search/list/read/labels): thư đã
    gửi của bot mang mã xác nhận lệnh tay 6 số chỉ dành cho một người, và đọc/đánh dấu thư hộp bot là việc của engine.
    send/draft/reply/label và send_built_message với thư thường từ hộp bot (không đồng thời là `gmail_account` của sản
    phẩm) → từ chối. Kiểm token hộp bot sau gmail_oauth.py: lệnh `preflight` của engine autopilot.
  • Nhãn `personal` (token cá nhân) không bao giờ là hộp thư bot.
  • mailbox_address(<nhãn>) = địa chỉ thật của hộp (Gmail users/me/profile, nhớ trong phiên) — engine dùng khi cần
    ĐỊA CHỈ (gửi biên nhận tới chính hộp bot, so người gửi) thay vì nhãn.
"""

from __future__ import annotations

import argparse
import base64
import functools
import html as _htmllib
import json
import mimetypes
import os
import re
import sys
import unicodedata
import uuid
from dataclasses import dataclass, field
from email.message import EmailMessage
from email.utils import getaddresses
from html.parser import HTMLParser
from pathlib import Path

import requests

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parents[1]


def credentials_path(account: str | None) -> Path:
    """Token cá nhân mặc định; có `account` = hộp thư dùng chung của team (vd artasyteam)."""
    return ROOT / "config" / (f"gmail-{account}-credentials.json" if account else "gmail-personal-credentials.json")


API = "https://gmail.googleapis.com/gmail/v1/users/me"
SEND_URL = f"{API}/messages/send"

SCOPE_SEND = "https://www.googleapis.com/auth/gmail.send"
SCOPE_MODIFY = "https://www.googleapis.com/auth/gmail.modify"
SYSTEM_LABELS = {"INBOX", "UNREAD", "STARRED", "IMPORTANT", "SENT", "DRAFT", "SPAM", "TRASH"}
COMMANDS = {"send", "draft", "search", "list", "read", "reply", "labels", "label"}


def _split(values: list[str] | None) -> list[str]:
    out: list[str] = []
    for value in values or []:
        out += [p.strip() for p in value.replace(";", ",").split(",") if p.strip()]
    return out


# ── Dựng thư ────────────────────────────────────────────────────────────────────────────────────


@dataclass
class ReplyContext:
    """Bối cảnh của thư gốc để trả lời đúng thread."""

    thread_id: str
    message_id: str  # header Message-ID của thư gốc → In-Reply-To
    references: str  # chuỗi References của thư gốc (chưa gồm message_id)
    subject: str
    to: list[str] = field(default_factory=list)
    cc: list[str] = field(default_factory=list)
    origin_autopilot: bool = False  # thư gốc mang header người gửi role=autopilot (đọc từ Gmail ở fetch_reply_context)


def _re_subject(subject: str) -> str:
    return subject if re.match(r"^\s*re\s*:", subject, re.I) else f"Re: {subject}".rstrip()


# ── Chống tự duyệt (UAC Autopilot) ─────────────────────────────────────────────────────────────


SENDER_HEADER = "X-eUp-Sender"  # agnostic-ok: tên header cố định cấp công ty (plan §8)
SENDER_TAG = "send_email.py"
APPROVAL_COMMANDS = ("DUYET", "TUCHOI", "VETO", "HOAN", "DUNG", "TIEPTUC", "KICHHOAT", "TEST")
# MỌI tag luồng của máy: [UAC-DUYET] · [ASA-TIEPTUC] · [ASA-KICH-HOAT] · [UAC-CANH-BAO] · [UAC-XAC-NHAN] · [UAC-TONG-HOP]…
# So trên chuỗi đã _fold; nhận cả – / _ / dấu cách giữa các phần. "[ASA]" trần hay "Báo cáo ASA" không phải tag của máy.
APPROVAL_THREAD_RE = re.compile(r"\[\s*(?:UAC|ASA)(?:[\W_]{1,3}[A-Z0-9]+)+\s*\]", re.I)
# Message-ID do build_autopilot_message đặt: <autopilot-bot.<uuid>@autopilot.invalid>. Gmail có thể thay Message-ID khi
# gửi (chưa kiểm), nên engine còn ĐỌC LẠI Message-ID thật sau khi gửi và lưu vào sổ (is_bot_message_id nhận `known=`),
# và trả lời gửi thật còn kiểm header role=autopilot của mọi thư trong luồng (_assert_thread_not_approval).
BOT_MSGID_PREFIX = "autopilot-bot."
BOT_MSGID_DOMAIN = "autopilot.invalid"
AUTOPILOT_MAILBOX_FIELD = "uac_autopilot_mailbox"  # trường projects.json: tên --account của hộp thư bot (plan §2)
# Mọi trường khai hộp thư bot autopilot (UAC + ASA). Thư role=autopilot được gửi từ BẤT KỲ hộp nào đã khai cho đúng
# sản phẩm trong header — ASA Autopilot đọc/gửi theo `asa_autopilot_mailbox` (lùi về `uac_autopilot_mailbox`).
AUTOPILOT_MAILBOX_FIELDS = (AUTOPILOT_MAILBOX_FIELD, "asa_autopilot_mailbox")
# Nhãn token KHÔNG BAO GIỜ là hộp thư bot: "personal" = token cá nhân (credentials_path) — khai nó làm hộp bot là giao hộp
# thư của một người (có thể chính người duyệt) cho máy đọc/gửi thay.
RESERVED_MAILBOX_LABELS = frozenset({"personal"})
_APPROVAL_CMD_RE = re.compile(r"(DUYET|TU\s*CHOI|VETO|HOAN|DUNG|TIEP\s*TUC|KICH\s*HOAT|TEST)\b(.*)$", re.I)
# HOA thuần ASCII, phân biệt hoa/thường. KHÔNG có TEST: "TEST" là chữ thường gặp ("TEST A/B: …") — dòng TEST chỉ là lệnh
# khi từ kế tiếp là mã sản phẩm trong sổ (lệnh yêu cầu test key content, SPEC v3.1 §D.2)
_ASCII_CMD_RE = re.compile(r"(DUYET|TU\s*CHOI|VETO|HOAN|DUNG|TIEP\s*TUC|KICH\s*HOAT)\b")
# Tiền tố đầu dòng bỏ trước khi so: trích dẫn "> > ", gạch đầu dòng, số thứ tự "1." "1)", mũi tên, #, ngoặc kép, backtick
_LINE_PREFIX_RE = re.compile(r"^(?:[\s>|*•·#»›→⇒`\"'“”‘’_~\-‐‑‒–—―−]|\d{1,3}[.)])+")
_HTML_BLOCK_RE = re.compile(
    r"<\s*/?\s*(?:br|p|div|tr|td|th|li|ul|ol|dl|dt|dd|table|thead|tbody|tfoot|caption|blockquote|pre|hr|h[1-6]|address|"
    r"article|aside|center|details|dialog|fieldset|figcaption|figure|footer|form|header|legend|main|nav|section|summary)\b[^>]*>",
    re.I)
_DASHES = str.maketrans({c: "-" for c in "‐‑‒–—―−"})
# Chữ Kirin/Hy Lạp trông y hệt chữ Latin (vd "DUУET" dùng У Kirin thay Y) → quy về Latin trước khi so
_CONFUSABLES = str.maketrans(dict(zip("АВЕКМНОРСТУХаеорсухІіЈјΑΒΕΗΙΚΜΝΟΡΤΥΧΖ", "ABEKMHOPCTYXaeopcyxIiJjABEHIKMNOPTYXZ")))
_CODES_OVERRIDE: set[str] | None = None  # selftest đặt mã giả, không đọc config; set() = giả lập đọc sổ hỏng
_MAILBOX_OVERRIDE: dict[str, str] | None = None  # selftest: {mã: hộp thư bot}, không đọc config
# selftest: (nhãn hộp của máy, {mã máy đang giữ khoá}) — không đọc machine.json / sổ khoá thật. None + _MAILBOX_OVERRIDE
# đang đặt → coi như máy CHƯA chọn hộp (selftest cũ không phụ thuộc máy đang chạy).
_MACHINE_OVERRIDE: tuple[str | None, frozenset[str]] | None = None


class SendRefused(SystemExit):
    """Từ chối dựng/gửi thư (ngữ pháp duyệt, luồng [UAC-DUYET], chèn header). Exit 1, thông báo tiếng Việt."""


def _prep(text: str) -> str:
    """NFKC (chữ toàn khổ) + bỏ ký tự ẩn (Cf) + quy chữ giống Latin về Latin. GIỮ dấu và hoa/thường."""
    s = unicodedata.normalize("NFKC", text or "")
    return "".join(ch for ch in s if unicodedata.category(ch) != "Cf").translate(_CONFUSABLES)


def _fold(text: str) -> str:
    """Chuẩn hoá để so: _prep + bỏ dấu tiếng Việt, đ→d. Giữ hoa/thường."""
    s = _prep(text).translate(str.maketrans("đĐðÐ", "dDdD"))
    s = "".join(ch for ch in unicodedata.normalize("NFD", s) if unicodedata.category(ch) != "Mn")
    return unicodedata.normalize("NFC", s)


def _registry():
    """Nạp scripts/registry.py dù send_email.py được import từ đâu (thêm thư mục scripts/ vào sys.path nếu thiếu)."""
    here = str(Path(__file__).resolve().parent)
    if here not in sys.path:
        sys.path.insert(0, here)
    import registry

    return registry


@functools.lru_cache(maxsize=1)
def _registry_codes() -> frozenset[str] | None:
    """Mã sản phẩm từ sổ; None = không đọc được sổ (người gọi phải fail-closed, không coi là 'không có mã')."""
    try:
        codes = frozenset(str(c).upper() for c in _registry().project_codes())
        return codes or None
    except Exception:
        return None


def _known_codes() -> set[str] | None:
    base = _CODES_OVERRIDE if _CODES_OVERRIDE is not None else _registry_codes()
    return {c.upper() for c in base} if base else None


def _is_code(tok: str, codes: set[str] | None) -> bool:
    # Sổ hỏng/rỗng → fail-closed: mọi token 2–5 chữ/số (không phân biệt hoa thường) đều coi là mã
    return tok in codes if codes else re.fullmatch(r"[A-Z0-9]{2,5}", tok) is not None


_NETWORK_ALIASES_FALLBACK = frozenset({"GG", "GOOGLE", "UAC", "ASA", "APPLE"})


@functools.lru_cache(maxsize=1)
def _network_aliases() -> frozenset[str]:
    """Bí danh network của Autopilot (autopilot_core.networks.NETWORK_ALIASES); không nạp được → bộ mặc định."""
    here = str(Path(__file__).resolve().parent)
    if here not in sys.path:
        sys.path.insert(0, here)
    try:
        from autopilot_core.networks import NETWORK_ALIASES
        return frozenset(str(k).upper() for k in NETWORK_ALIASES) | _NETWORK_ALIASES_FALLBACK
    except Exception:  # noqa: BLE001
        return _NETWORK_ALIASES_FALLBACK


# Ký tự bao quanh đối số lệnh bị bóc trước khi so (Markdown **ZZ**, `ZZ`, "ZZ", (asa)…) — PHẢI trùng
# autopilot_core.commands._TRAIL, nếu không 'Dừng **ZZ**' lọt cổng gửi thư mà bộ đọc lệnh vẫn coi là DUNG.
_ARG_TRAIL_FALLBACK = ".,;:!?()[]{}\"'`*"


@functools.lru_cache(maxsize=1)
def _arg_trail() -> str:
    """Tập ký tự bóc đầu/cuối đối số (autopilot_core.commands._TRAIL); không nạp được → bộ mặc định. Luôn hợp với bộ mặc định."""
    here = str(Path(__file__).resolve().parent)
    if here not in sys.path:
        sys.path.insert(0, here)
    try:
        from autopilot_core.commands import _TRAIL
        return "".join(dict.fromkeys(str(_TRAIL) + _ARG_TRAIL_FALLBACK))
    except Exception:  # noqa: BLE001
        return _ARG_TRAIL_FALLBACK


@functools.lru_cache(maxsize=4)
def _cmd_res(trail: str) -> tuple[re.Pattern, re.Pattern]:
    """(_ASCII_CMD_RE, _APPROVAL_CMD_RE) cho phép ký tự bao giữa hai nửa động từ ('Từ** chối', 'Kích* hoạt', 'TU, CHOI')
    — bộ đọc lệnh autopilot_core bóc _TRAIL khỏi từng nửa nên các dạng này vẫn là lệnh."""
    sep = rf"[\s{re.escape(trail)}]*"
    verbs = rf"DUYET|TU{sep}CHOI|VETO|HOAN|DUNG|TIEP{sep}TUC|KICH{sep}HOAT"
    return re.compile(rf"({verbs})\b"), re.compile(rf"({verbs}|TEST)\b(.*)$", re.I)


def _core_reads_command(line: str, codes: set[str] | None) -> bool:
    """Bộ đọc lệnh chung (autopilot_core.commands._parse_line) đọc dòng này thành lệnh CÓ ĐÍCH THẬT (mã hành động ·
    mã sản phẩm trong sổ · ALL)? Lớp đồng bộ cấu trúc: ngữ pháp bộ đọc nới ra thì cổng gửi thư chặn theo ngay. Đích
    không phải mã (vd 'Đúng hạn' → DUNG HAN) không làm gì ở bộ đọc → không chặn. Không nạp được → False (còn lớp regex)."""
    here = str(Path(__file__).resolve().parent)
    if here not in sys.path:
        sys.path.insert(0, here)
    try:
        from autopilot_core.commands import _parse_line
        cmd = _parse_line(_prep(line), known_codes=codes)
    except Exception:  # noqa: BLE001
        return False
    if cmd is None:
        return False
    if cmd.verb in ("DUYET", "TUCHOI"):
        return True                                       # đối số đầu đã khớp mẫu mã hành động (_ID_RE)
    target = str(cmd.args[0]).upper() if cmd.args else ""
    return target == "ALL" or _is_code(target, codes)


def is_approval_line(line: str, codes: set[str] | None = None) -> bool:
    """Dòng có dạng lệnh duyệt (plan §8)? Bộ xác minh thư duyệt CHỈ được nhận dòng mà hàm này trả True.

    • Lệnh viết HOA thuần ASCII (DUYET, TU CHOI, DUNG…) ở đầu dòng → luôn True.
    • Mọi dạng khác (thường, Hoa đầu, HOA có dấu như DỪNG/ĐÚNG) → True CHỈ khi từ kế tiếp có dạng đối số lệnh:
      GA-… / AS-… · mã sản phẩm trong sổ · ALL · HOAN + mã. Nên "Đúng", "Dừng campaign", "ĐÚNG HẠN" vẫn gửi được.
      Lệnh dừng theo network ("DUNG <MÃ> GG|ASA", "DUNG ALL ASA") bị chặn như DUNG thường (mã/ALL đứng đầu);
      "Dừng GG" / "dung asa" (tên network đứng MỘT MÌNH = DUNG ALL <network>) cũng là lệnh → True.
    • TEST (yêu cầu test key content, SPEC v3.1 §D.2): mọi dạng chữ → True CHỈ khi từ kế tiếp là mã sản phẩm trong sổ
      ("TEST ZZ GG M1 \"AI\""). "TEST A/B …", "Test thử nội dung …", "test" viết thường trong câu → gửi được.
    """
    codes = _known_codes() if codes is None else ({c.upper() for c in codes} or None)
    if _core_reads_command(line, codes):
        return True
    trail = _arg_trail()
    # Bóc tiền tố đầu dòng + ký tự bao (autopilot_core.commands bóc _TRAIL khỏi CẢ động từ): '(Dừng ZZ)', '[DUNG ALL]', ',dừng all'
    raw, prev = _LINE_PREFIX_RE.sub("", _prep(line)), None
    while raw != prev:
        prev, raw = raw, _LINE_PREFIX_RE.sub("", raw.lstrip(trail))
    ascii_re, cmd_re = _cmd_res(trail)
    if ascii_re.match(raw):
        return True
    m = cmd_re.match(_fold(raw))
    if not m:
        return False
    toks = [t.strip(trail).upper() for t in m.group(2).translate(_DASHES).lstrip(" \t:.,;-").split()]
    toks = [t for t in toks if t]
    if not toks:
        return False
    verb =re.sub(r"\s+", "", m.group(1).upper())
    if verb == "TEST":  # TEST <MÃ> <GG|ASA> … — chỉ là lệnh khi mã sản phẩm đứng ngay sau (autopilot_core.commands)
        return _is_code(toks[0], codes)
    # "DUNG GG" / "Dừng ASA" (tên network ĐỨNG MỘT MÌNH sau DUNG) = DUNG ALL GG|ASA (autopilot_core.networks) — mọi
    # dạng chữ (thường, có dấu) đều là lệnh dừng, như mọi dạng DUNG khác. "Dừng UAC iOS" (có chữ thừa) vẫn là câu thường.
    if verb == "DUNG" and len(toks) == 1 and toks[0] in _network_aliases():
        return True
    if toks[0] == "HOAN":  # "DUNG HOAN <mã>"
        toks = toks[1:] or [""]
    # GA-… = mã hành động UAC Autopilot, AS-… = ASA Autopilot (autopilot_core.networks); DUNG <MÃ> [GG|ASA]: mã đứng đầu
    return toks[0].startswith(("GA-", "AS-")) or toks[0] == "ALL" or _is_code(toks[0], codes)


def _html_views(html: str) -> list[str]:
    """Ba cách đọc HTML thành chữ: như trình đọc thư, tách dòng ở thẻ khối, và tách dòng ở MỌI thẻ (bắt
    cả <span style=display:block> mà Gmail hiện thành dòng riêng)."""
    split = _htmllib.unescape(re.sub(r"<[^>]*>", "", _HTML_BLOCK_RE.sub("\n", html)))
    every = _htmllib.unescape(re.sub(r"<[^>]*>", "\n", html))
    return [_html_to_text(html), split, every]


def find_approval_grammar(subject: str | None = None, text: str | None = None, html: str | None = None,
                          reply_subject: str | None = None) -> list[str]:
    """Liệt kê chỗ vi phạm (rỗng = sạch). Dùng chung cho build_message và selftest."""
    hits: list[str] = []
    for where, value in (("tiêu đề", subject), ("tiêu đề luồng gốc", reply_subject)):
        if value and APPROVAL_THREAD_RE.search(_fold(value)):
            hits.append(f"{where} mang tag luồng của máy [UAC-…]/[ASA-…]: {value[:80]!r}")
    subj_core = re.sub(r"^(?:\s*(?:re|fw|fwd|tl|tr)\s*:\s*)+", "", subject or "", flags=re.I)  # bỏ tiền tố "Re:"/"Fwd:"
    sources = [("tiêu đề", subj_core), ("thân chữ", text)] + [("thân HTML", v) for v in (_html_views(html) if html else [])]
    seen: set[str] = set()
    for where, value in sources:
        for line in (value or "").splitlines():
            if line.strip() and is_approval_line(line):
                key = f"{where}: {line.strip()[:80]!r}"
                if key not in seen:
                    seen.add(key)
                    hits.append(key)
    return hits


def bot_message_id() -> str:
    """Message-ID mới cho thư của hộp thư bot autopilot (tiền tố nhận diện được, không chứa tên máy/sản phẩm)."""
    return f"<{BOT_MSGID_PREFIX}{uuid.uuid4().hex}@{BOT_MSGID_DOMAIN}>"


def _msgid_list(value: str | None) -> list[str]:
    s = str(value or "")
    ids = re.findall(r"<([^<>\s]+)>", s) or [x for x in s.split() if "@" in x]
    return [x.strip().strip("<>").lower() for x in ids if x.strip().strip("<>")]


def is_bot_message_id(mid: str | None, known=None) -> bool:
    """Message-ID có phải của thư bot autopilot không: tiền tố BOT_MSGID_PREFIX, hoặc nằm trong `known` (Message-ID
    thật đọc lại sau khi gửi — chuỗi thô hoặc băm sha256 của dạng đã chuẩn hoá, như autopilot_core.nl_intent.msgid_sha)."""
    import hashlib
    ks = {str(k).strip().strip("<>").lower() for k in (known or [])}
    for x in _msgid_list(mid):
        if x.startswith(BOT_MSGID_PREFIX):
            return True
        if ks and (x in ks or hashlib.sha256(x.encode("utf-8")).hexdigest() in ks):
            return True
    return False


def find_bot_reply(reply: "ReplyContext | None", known=None) -> list[str]:
    """Chỗ một thư trả lời trỏ vào thư của bot (rỗng = sạch): In-Reply-To / References là Message-ID bot, hoặc thư
    gốc mang header role=autopilot. Câu tự nhiên trên luồng đó được máy đọc như lệnh duyệt → không gửi thay người."""
    if reply is None:
        return []
    hits: list[str] = []
    if reply.origin_autopilot:
        hits.append("thư gốc do hộp thư bot autopilot gửi")
    for where, value in (("In-Reply-To", reply.message_id), ("References", reply.references)):
        if any(is_bot_message_id(f"<{x}>", known) for x in _msgid_list(value)):
            hits.append(f"{where} trỏ tới Message-ID của bot autopilot")
    return hits


def _refuse_approval(hits: list[str]) -> None:
    raise SendRefused(
        "Từ chối gửi: thư chứa ngữ pháp duyệt của UAC Autopilot — " + "; ".join(hits[:3])
        + (f" (+{len(hits) - 3} chỗ khác)" if len(hits) > 3 else "")
        + ". Lệnh DUYET/TUCHOI/VETO/HOAN/DUNG/TIEPTUC/KICHHOAT chỉ do người duyệt tự gõ từ hộp thư của mình; "
        "send_email.py không gửi/nháp/trả lời các dòng đó (kể cả trích dẫn '> …') và không trả lời vào luồng thư của máy "
        "([UAC-…]/[ASA-…] hoặc thư do hộp thư bot gửi). "
        "Bỏ hoặc viết lại dòng đó rồi chạy lại."
    )


def _assert_header_safe(name: str, value: str | None) -> None:
    if value and any(ch in value for ch in "\r\n\x00"):
        raise SendRefused(f"Từ chối gửi: {name} chứa ký tự xuống dòng — có thể chèn header giả. Viết lại trên một dòng.")


def sender_header_value(product: str | None = None, autopilot: bool = False) -> str:
    parts = [SENDER_TAG]
    code = re.sub(r"[^A-Za-z0-9_-]", "", product or "")[:16]
    if code:
        parts.append(f"product={code}")
    if autopilot:
        parts.append("role=autopilot")
    return "; ".join(parts)


def build_message(args: argparse.Namespace, reply: ReplyContext | None = None, *,
                  allow_approval_grammar: bool = False) -> EmailMessage:
    """Dựng thư. `allow_approval_grammar=True` CHỈ dành cho build_autopilot_message (hộp thư bot); không đọc từ args."""
    to = _split(args.to) or (reply.to if reply else [])
    cc = _split(args.cc) or (reply.cc if reply else [])
    bcc = _split(args.bcc)
    if not to:
        raise SystemExit("Thiếu người nhận: --to.")

    text = args.body if args.body is not None else (Path(args.body_file).read_text(encoding="utf-8") if args.body_file else None)
    html = args.html if args.html is not None else (Path(args.html_file).read_text(encoding="utf-8") if args.html_file else None)
    if text is None and html is None:
        raise SystemExit("Thiếu nội dung: --body / --body-file / --html / --html-file.")

    subject = args.subject
    if reply:
        subject = args.subject or _re_subject(reply.subject)
    if not subject:
        raise SystemExit("Thiếu tiêu đề: --subject.")

    headers = [("Tiêu đề", subject), ("--from-name", args.from_name)] + [("Người nhận", a) for a in to + cc + bcc]
    if reply:
        headers += [("In-Reply-To", reply.message_id), ("References", reply.references)]
    for name, value in headers:
        _assert_header_safe(name, value)
    if not allow_approval_grammar:
        hits = find_approval_grammar(subject, text, html, reply.subject if reply else None) + find_bot_reply(reply)
        if hits:
            _refuse_approval(hits)

    msg = EmailMessage()
    msg["To"] = ", ".join(to)
    if cc:
        msg["Cc"] = ", ".join(cc)
    if bcc:
        msg["Bcc"] = ", ".join(bcc)
    msg["Subject"] = subject
    if reply and reply.message_id:
        msg["In-Reply-To"] = reply.message_id
        msg["References"] = f"{reply.references} {reply.message_id}".strip()
    if args.from_name:
        msg["From"] = args.from_name  # Gmail tự gắn địa chỉ thật của tài khoản đã đăng nhập
    product = getattr(args, "product", None) or os.environ.get("PROJECT_CODE")
    msg[SENDER_HEADER] = sender_header_value(product, autopilot=allow_approval_grammar)
    if allow_approval_grammar:
        msg["Message-ID"] = bot_message_id()  # nhận diện thư bot khi người trả lời (In-Reply-To/References)
    msg.set_content(text if text is not None else "Email này cần trình đọc hỗ trợ HTML.")
    if html is not None:
        msg.add_alternative(html, subtype="html")

    html_part = msg.get_body(preferencelist=("html",))  # lấy 1 lần: các ảnh sau gắn vào cùng khối multipart/related
    for spec in getattr(args, "inline", None) or []:
        cid, _, raw = spec.partition("=")
        p = Path(raw)
        body = html_part
        if not (cid and p.is_file()) or body is None:
            raise SystemExit(f"--inline cần dạng cid=đường_dẫn_ảnh (kèm nội dung HTML) và file phải tồn tại: {spec}")
        mime, _ = mimetypes.guess_type(p.name)
        maintype, subtype = (mime or "application/octet-stream").split("/", 1)
        body.add_related(p.read_bytes(), maintype=maintype, subtype=subtype, cid=f"<{cid}>", filename=p.name)

    for path in args.attach or []:
        p = Path(path)
        if not p.is_file():
            raise SystemExit(f"Không thấy file đính kèm: {p}")
        mime, _ = mimetypes.guess_type(p.name)
        maintype, subtype = (mime or "application/octet-stream").split("/", 1)
        msg.add_attachment(p.read_bytes(), maintype=maintype, subtype=subtype, filename=p.name)
    return msg


def build_autopilot_message(*, to: list[str], subject: str, product: str, text: str | None = None,
                            html: str | None = None, cc: list[str] | None = None,
                            reply: ReplyContext | None = None) -> EmailMessage:
    """CHỈ cho hộp thư bot của UAC Autopilot: thư đề xuất/biên nhận được phép chứa hướng dẫn lệnh duyệt
    (DUYET …) và trả lời trong luồng [UAC-DUYET]. Header ghi `role=autopilot`; bộ xác minh vẫn loại thư này."""
    code = (product or "").strip().upper()
    if not code:
        raise SendRefused("Thư autopilot phải ghi rõ mã sản phẩm (product).")
    known = _known_codes()
    if known is None:
        raise SendRefused("Không đọc được danh sách sản phẩm trong config/projects.json nên không dựng thư autopilot.")
    if code not in known:
        raise SendRefused(f"Mã sản phẩm '{code}' không có trong config/projects.json — không dựng thư autopilot.")
    ns = argparse.Namespace(to=to, cc=cc, bcc=None, subject=subject, body=text, body_file=None, html=html,
                            html_file=None, attach=None, inline=None, from_name=None, product=code)
    return build_message(ns, reply, allow_approval_grammar=True)


def _sender_fields(msg: EmailMessage) -> dict | None:
    """Tách header SENDER_HEADER do script này gắn →{'product': …, 'role': …}; None nếu thiếu/lặp/không phải của ta."""
    values = msg.get_all(SENDER_HEADER) or []
    if len(values) != 1:
        return None
    parts = [p.strip() for p in str(values[0]).split(";")]
    if parts[0] != SENDER_TAG:
        return None
    return dict(p.split("=", 1) for p in parts[1:] if "=" in p)


def _autopilot_mailbox(code: str) -> str | None:
    boxes = _autopilot_mailboxes(code)
    return boxes[0] if boxes else None


def _project_mailboxes(code: str) -> list[str]:
    """Hộp thư bot khai trong config/projects.json cho sản phẩm (thứ tự AUTOPILOT_MAILBOX_FIELDS, không trùng)."""
    if _MAILBOX_OVERRIDE is not None:
        v = _MAILBOX_OVERRIDE.get(code)
        return [v] if v else []
    out: list[str] = []
    for f in AUTOPILOT_MAILBOX_FIELDS:
        try:
            v = _registry().project_field_or_none(f, code)
        except Exception:
            v = None
        if v and v not in out:
            out.append(v)
    return out


def _machine_label() -> str | None:
    """Nhãn hộp của MÁY (.autopilot-runtime/machine.json → mailbox) đã kiểm dạng, không phải `personal`; chưa chọn /
    sai / không nạp được lõi → None. KHÔNG kiểm khoá (rẻ: chỉ đọc file)."""
    if _MACHINE_OVERRIDE is not None:
        label = _MACHINE_OVERRIDE[0]
        return label if label and not _is_reserved_label(label) else None
    if _MAILBOX_OVERRIDE is not None:
        return None
    try:
        _registry()                     # bảo đảm scripts/ trên sys.path
        from autopilot_core import networks as _NET
        label, _why = _NET.machine_mailbox()
        return label or None
    except Exception:  # noqa: BLE001
        return None


def _machine_holds(code: str) -> bool:
    """Máy đang giữ khoá (GG hoặc ASA, code)? Lõi khoá chưa có / lỗi → False (fail-closed)."""
    code = str(code or "").upper()
    if _MACHINE_OVERRIDE is not None:
        return code in _MACHINE_OVERRIDE[1]
    if _MAILBOX_OVERRIDE is not None:
        return False
    try:
        _registry()
        from autopilot_core import networks as _NET
        return bool(_NET.held_networks(code))
    except Exception:  # noqa: BLE001
        return False


def _machine_bot_label(code: str) -> str | None:
    """Nhãn hộp của máy là hộp bot của `code` khi máy đang GIỮ KHOÁ sản phẩm (D6). Không → None."""
    label = _machine_label()
    return label if label and _machine_holds(code) else None


def _autopilot_mailboxes(code: str) -> list[str]:
    """Mọi hộp thư bot autopilot của sản phẩm: khai trong projects.json (AUTOPILOT_MAILBOX_FIELDS) + nhãn hộp của máy
    nếu máy đang giữ khoá sản phẩm. Không trùng."""
    out = _project_mailboxes(code)
    ml = _machine_bot_label(code)
    if ml and ml not in out:
        out.append(ml)
    return out


def _is_reserved_label(account: str | None) -> bool:
    return str(account or "").strip().lower() in RESERVED_MAILBOX_LABELS


def _bot_products(account: str | None) -> list[str]:
    """Sản phẩm nhận `account` làm hộp thư bot autopilot: khai ở AUTOPILOT_MAILBOX_FIELDS, hoặc `account` là nhãn hộp
    của máy và máy đang giữ khoá sản phẩm. Nhãn dành riêng / không đọc được sổ → [] (fail-closed)."""
    if not account or _is_reserved_label(account):
        return []
    machine = _machine_label() == account          # chỉ hỏi sổ khoá khi đúng là nhãn của máy (tránh gọi git thừa)
    if _MAILBOX_OVERRIDE is not None:
        held = (_MACHINE_OVERRIDE or (None, frozenset()))[1]
        codes = sorted(set(_MAILBOX_OVERRIDE) | set(held))
    else:
        try:
            codes = list(_registry().project_codes())
        except Exception:  # noqa: BLE001
            return []
    return [c for c in codes if account in _project_mailboxes(c) or (machine and _machine_holds(c))]


def send_built_message(msg: EmailMessage, *, account: str | None = None, thread_id: str | None = None,
                       as_draft: bool = False) -> dict:
    """Gửi/nháp một thư đã dựng bằng build_message/build_autopilot_message (khi import từ Python).

    Thư `role=autopilot` CHỈ đi từ hộp thư bot khai ở `uac_autopilot_mailbox` / `asa_autopilot_mailbox` của đúng sản
    phẩm trong header (không nhận token cá nhân, không nhận nhãn `personal`, không cần `gmail_account`). Thư thường: kiểm
    hộp thư dùng chung như CLI (assert_mailbox_allowed — hộp thư bot không gửi thư thường) và, nếu gửi vào một luồng,
    kiểm luồng không mang [UAC-DUYET]."""
    global _ACCOUNT
    fields = _sender_fields(msg)
    if fields is None:
        raise SendRefused(f"Chỉ gửi thư dựng bằng build_message/build_autopilot_message (thiếu hoặc lặp header {SENDER_HEADER}).")
    autopilot = fields.get("role") == "autopilot"
    if autopilot:
        code = fields.get("product", "")
        expected = _autopilot_mailboxes(code) if code else []
        if not expected:
            raise SendRefused(f"Sản phẩm '{code or '?'}' chưa khai hộp thư bot ({' / '.join(AUTOPILOT_MAILBOX_FIELDS)}) "
                              "trong config/projects.json và máy này không giữ khoá sản phẩm với hộp riêng của máy "
                              "(.autopilot-runtime/machine.json → mailbox) nên không gửi thư autopilot.")
        if account not in expected:
            raise SendRefused(f"Thư autopilot của {code} chỉ gửi từ hộp thư bot {expected} (account='{account or 'cá nhân'}'; "
                              "hộp riêng của máy chỉ dùng được khi máy đang giữ khoá sản phẩm).")
        if _is_reserved_label(account):
            raise SendRefused(f"Nhãn '{account}' là token cá nhân, không phải hộp thư bot — khai hộp thư bot riêng "
                              f"({' / '.join(AUTOPILOT_MAILBOX_FIELDS)}) cho {code}.")
    else:
        _registry()  # bảo đảm `import registry` trong assert_mailbox_allowed chạy được
        assert_mailbox_allowed(account)
    prev, _ACCOUNT = _ACCOUNT, account
    try:
        if thread_id and not autopilot:
            _assert_thread_not_approval(thread_id)
        payload: dict = {"raw": _raw(msg)}
        if thread_id:
            payload["threadId"] = thread_id
        if as_draft:
            return _api("POST", "drafts", body={"message": payload})
        return _api("POST", SEND_URL, body=payload, accept_scopes=(SCOPE_SEND, SCOPE_MODIFY))
    finally:
        _ACCOUNT = prev


def _summary(msg: EmailMessage, args: argparse.Namespace, reply: ReplyContext | None = None) -> str:
    attachments = [p.name for p in map(Path, args.attach or [])]
    out = f"To={msg['To']} Cc={msg['Cc'] or '-'} Bcc={msg['Bcc'] or '-'} Subject={msg['Subject']!r} Attach={attachments or '-'}"
    if reply:
        out += f" Thread={reply.thread_id or '-'} In-Reply-To={msg['In-Reply-To'] or '-'}"
    return out


# ── Gọi Gmail API ───────────────────────────────────────────────────────────────────────────────

def assert_mailbox_allowed(account: str | None, *, bot_ok: bool = False) -> None:
    """Hộp thư DÙNG CHUNG chỉ dùng được cho đúng sản phẩm sở hữu nó (mọi lệnh con: đọc, nháp, gửi, trả lời, nhãn).

    Sở hữu khai ở `gmail_account` của từng sản phẩm trong config/projects.json. Dùng hộp thư chung là hành động ra
    ngoài, không rút lại được → đòi mã sản phẩm TƯỜNG MINH (`--product` hoặc PROJECT_CODE), không lùi về
    sản phẩm mặc định; hộp thư chưa gắn với sản phẩm nào thì từ chối. Không có `account` = token cá nhân,
    không kiểm.

    `bot_ok=True` CHỈ cho đường gọi Gmail trong chương trình của engine/máy canh (_access_token): hộp thư bot autopilot
    (`uac_autopilot_mailbox` / `asa_autopilot_mailbox`) cũng tính là thuộc sản phẩm khai nó — không cần `gmail_account`.
    Mặc định False — mọi lệnh con dòng lệnh (kể cả đọc: search/list/read/labels), send_campaign và thư thường: hộp chỉ
    khai làm hộp bot bị từ chối (thư đã gửi của bot mang mã xác nhận lệnh tay riêng một người; đọc/đánh dấu thư hộp
    bot là việc của engine).
    """
    if not account:
        return
    registry = _registry()

    owners = [c for c in registry.project_codes() if registry.project_field_or_none("gmail_account", c) == account]
    bots = _bot_products(account)
    if not owners and not (bot_ok and bots):
        if bots:
            raise SystemExit(
                f"Hộp thư '{account}' là hộp thư bot autopilot của {', '.join(bots)}: chỉ engine autopilot đọc/gửi thư "
                "bằng hộp này; dòng lệnh không dùng được, kể cả đọc (search/list/read/labels) — thư đã gửi của bot mang mã "
                "xác nhận riêng một người. Kiểm token hộp bot: lệnh `preflight` của engine autopilot. Gửi thư thường: dùng "
                "token cá nhân (bỏ --account) hoặc hộp thư dùng chung của sản phẩm (`gmail_account`)."
            )
        mine = (" Đây là hộp riêng của MÁY này (.autopilot-runtime/machine.json): chỉ là hộp bot của sản phẩm máy đang "
                "GIỮ KHOÁ (python scripts/autopilot_core/claims.py status).") if _machine_label() == account else ""
        raise SystemExit(
            f"Hộp thư dùng chung '{account}' chưa gắn với sản phẩm nào nên không dùng. "
            f"Khai `gmail_account: \"{account}\"` ở sản phẩm sở hữu nó trong config/projects.json"
            f" (hộp thư bot autopilot: `{AUTOPILOT_MAILBOX_FIELD}` / `asa_autopilot_mailbox`).{mine}"
        )
    if bot_ok:
        owners = owners + [c for c in bots if c not in owners]
    dec = registry.resolve_product_code()
    if dec["problem"]:
        raise SystemExit(f"Không dùng hộp thư '{account}': {dec['problem'][1]}")
    if not dec["explicit"]:
        raise SystemExit(
            f"Hộp thư '{account}' thuộc sản phẩm {', '.join(owners)} — phải nói rõ đang làm việc cho sản phẩm nào "
            f"(thêm `--product {owners[0]}` hoặc đặt PROJECT_CODE={owners[0]}), không tự đoán."
        )
    if dec["code"] not in owners:
        raise SystemExit(
            f"Hộp thư '{account}' chỉ dùng cho sản phẩm {', '.join(owners)}, còn đang làm việc cho {dec['code']} "
            f"nên KHÔNG dùng. Dùng token cá nhân (bỏ --account) hoặc hộp thư của đúng sản phẩm."
        )


_token_cache: dict[str, str] = {}
_ACCOUNT: str | None = None  # hộp thư dùng chung đang dùng (đặt ở main từ --account); None = token cá nhân


def _hint(account: str | None) -> str:
    return f" --account {account}" if account else ""


def _access_token(account: str | None = None, accept_scopes: tuple[str, ...] = (SCOPE_SEND, SCOPE_MODIFY)) -> str:
    """Access token của token cá nhân (account=None) hoặc hộp thư dùng chung. Mặc định đủ để GỬI (gmail.send hoặc gmail.modify) —
    send_campaign.py gọi kiểu này; lệnh đọc/nhãn đi qua `_api` và đòi gmail.modify."""
    key = account or ""
    if key in _token_cache:
        return _token_cache[key]
    # Hộp thư bot được nhận ở tầng token (engine đọc/gửi thư autopilot qua _api); cổng dòng lệnh (mọi lệnh con, kể cả
    # đọc) / gửi thư thường / gửi hàng loạt đã kiểm chặt hơn (bot_ok=False) TRƯỚC khi tới đây.
    assert_mailbox_allowed(account, bot_ok=True)
    acct = _hint(account)
    path = credentials_path(account)
    if not path.exists():
        raise SystemExit(f"Chưa cấp quyền Gmail. Chạy 1 lần: python scripts/gmail_oauth.py{acct}")
    cred = json.loads(path.read_text(encoding="utf-8"))
    saved = cred.get("scopes")
    if saved and not set(saved) & set(accept_scopes):
        raise SystemExit(
            f"Token Gmail hiện tại chỉ có quyền cũ ({', '.join(saved)}) — chưa đủ cho lệnh này. "
            f"Chạy lại để cấp quyền mới: python scripts/gmail_oauth.py{acct}"
        )
    resp = requests.post(
        cred.get("token_uri", "https://oauth2.googleapis.com/token"),
        data={
            "client_id": cred["client_id"],
            "client_secret": cred["client_secret"],
            "refresh_token": cred["refresh_token"],
            "grant_type": "refresh_token",
        },
        timeout=60,
    )
    if resp.status_code != 200:
        raise SystemExit(f"Token Gmail hết hạn/bị thu hồi ({resp.status_code}). Chạy lại: python scripts/gmail_oauth.py{acct}")
    _token_cache[key] = resp.json()["access_token"]
    return _token_cache[key]


def _api(method: str, path: str, *, params: dict | None = None, body: dict | None = None,
         accept_scopes: tuple[str, ...] = (SCOPE_MODIFY,)) -> dict:
    resp = requests.request(
        method,
        path if path.startswith("http") else f"{API}/{path}",
        headers={"Authorization": f"Bearer {_access_token(_ACCOUNT, accept_scopes)}"},
        params=params,
        json=body,
        timeout=120,
    )
    if resp.status_code == 200:
        return resp.json() if resp.content else {}
    detail = resp.text
    if resp.status_code == 403 and ("has not been used" in detail or "accessNotConfigured" in detail or "disabled" in detail):
        raise SystemExit(
            "Gmail API chưa được bật trên project Google Cloud của OAuth client dùng chung — "
            "người quản trị project cần bật 'Gmail API' (APIs & Services → Library). Chi tiết lỗi:\n" + detail
        )
    if resp.status_code in (401, 403) and ("insufficient" in detail.lower() or "SCOPE" in detail):
        raise SystemExit(f"Token Gmail chưa đủ quyền cho lệnh này. Chạy lại để cấp quyền mới: python scripts/gmail_oauth.py{_hint(_ACCOUNT)}\n" + detail)
    raise SystemExit(f"Gmail báo lỗi ({resp.status_code}) ở {path}: {detail}")


def _raw(msg: EmailMessage) -> str:
    return base64.urlsafe_b64encode(msg.as_bytes()).decode("ascii")


def _header(message: dict, name: str) -> str:
    for h in (message.get("payload") or {}).get("headers", []):
        if h.get("name", "").lower() == name.lower():
            return h.get("value", "")
    return ""


AUTH_HEADER_NAMES = ("Authentication-Results", "ARC-Authentication-Results", "DKIM-Signature", "From", "Reply-To",
                     "Message-ID", "In-Reply-To", "References", SENDER_HEADER)


def auth_headers_from_pairs(pairs) -> dict:
    """Header xác thực THÔ (giữ mọi bản lặp, đúng thứ tự) + `dkim_domains` (d= của từng DKIM-Signature)."""
    lookup = {n.lower(): n for n in AUTH_HEADER_NAMES}
    out: dict = {n: [] for n in AUTH_HEADER_NAMES}
    for name, value in pairs:
        key = lookup.get(str(name or "").strip().lower())
        if key:
            out[key].append(re.sub(r"\r?\n[ \t]+", " ", str(value or "")).strip())
    out["dkim_domains"] = [m.group(1).lower() for v in out["DKIM-Signature"]
                           for m in [re.search(r"(?:^|;)\s*d\s*=\s*([^;\s]+)", v)] if m]
    return out


def auth_headers(message: dict) -> dict:
    """Từ thư Gmail API (format=full hoặc metadata)."""
    return auth_headers_from_pairs((h.get("name"), h.get("value")) for h in (message.get("payload") or {}).get("headers", []))


def auth_headers_from_raw(raw: bytes | str) -> dict:
    """Từ thư RFC 822 thô (Gmail format=raw đã giải base64url)."""
    from email import message_from_bytes
    from email.policy import compat32

    data = raw.encode("utf-8", "surrogateescape") if isinstance(raw, str) else raw
    return auth_headers_from_pairs(message_from_bytes(data, policy=compat32).items())


def _is_autopilot_sender(value: str | None) -> bool:
    parts = [p.strip().lower() for p in str(value or "").split(";")]
    return bool(parts) and parts[0] == SENDER_TAG.lower() and "role=autopilot" in parts[1:]


def _assert_thread_not_approval(thread_id: str) -> None:
    """Gửi thật vào một luồng: đọc tiêu đề + header người gửi + Message-ID CẢ luồng từ Gmail (không tin --orig-subject);
    có tag luồng của máy [UAC-…]/[ASA-…], hoặc có thư do hộp thư bot autopilot gửi, thì từ chối."""
    thread = _api("GET", f"threads/{thread_id}",
                  params={"format": "metadata", "metadataHeaders": ["Subject", SENDER_HEADER, "Message-ID"]})
    for m in thread.get("messages", []):
        subject = _header(m, "Subject")
        if APPROVAL_THREAD_RE.search(_fold(subject)):
            _refuse_approval([f"luồng {thread_id} mang tag của máy: {subject[:80]!r}"])
        if _is_autopilot_sender(_header(m, SENDER_HEADER)) or is_bot_message_id(_header(m, "Message-ID")):
            _refuse_approval([f"luồng {thread_id} có thư do hộp thư bot autopilot gửi ({subject[:60]!r})"])


def _profile_email() -> str:
    return _api("GET", "profile").get("emailAddress", "").lower()


_address_cache: dict[str, str] = {}
_EMAIL_RE = re.compile(r"[^@\s<>,;\"]+@[^@\s<>,;\"]+\.[^@\s<>,;\"]+")


def mailbox_address(account: str | None) -> str:
    """Địa chỉ email THẬT (chữ thường) của hộp thư mang nhãn `account` — Gmail users/me/profile, nhớ theo nhãn trong
    phiên. Engine dùng khi cần ĐỊA CHỈ của hộp thư bot (gửi biên nhận tới chính nó, so người gửi, chống tự duyệt) thay vì
    nhãn token. Cùng cổng hộp thư như mọi lời gọi Gmail (_access_token). Gmail không trả địa chỉ hợp lệ → SystemExit
    (không bao giờ trả chuỗi rỗng để so khớp nhầm)."""
    global _ACCOUNT
    key = account or ""
    if key in _address_cache:
        return _address_cache[key]
    prev, _ACCOUNT = _ACCOUNT, account
    try:
        addr = _profile_email().strip()
    finally:
        _ACCOUNT = prev
    if not _EMAIL_RE.fullmatch(addr):
        raise SystemExit(f"Gmail không trả địa chỉ hợp lệ cho hộp thư '{account or 'cá nhân'}' (profile: {addr[:60]!r}).")
    _address_cache[key] = addr
    return addr


def fetch_reply_context(message_id: str, reply_all: bool) -> ReplyContext:
    m = _api("GET", f"messages/{message_id}", params={"format": "metadata", "metadataHeaders": ["Message-ID", "References", "Subject", "From", "Reply-To", "To", "Cc", SENDER_HEADER]})
    me = _profile_email()
    sender = _header(m, "Reply-To") or _header(m, "From")
    to = [a for _, a in getaddresses([sender]) if a]
    cc: list[str] = []
    if me and any(a.lower() == me for a in to):  # thư gốc do chính mình gửi → trả lời tiếp cho người nhận gốc
        to = [a for _, a in getaddresses([_header(m, "To")]) if a]
    if reply_all:
        extra = [a for _, a in getaddresses([_header(m, "To"), _header(m, "Cc")]) if a]
        for addr in extra:
            if addr.lower() != me and addr.lower() not in {t.lower() for t in to}:
                cc.append(addr)
    return ReplyContext(
        thread_id=m.get("threadId", ""),
        message_id=_header(m, "Message-ID"),
        references=_header(m, "References"),
        subject=_header(m, "Subject"),
        to=to,
        cc=cc,
        origin_autopilot=_is_autopilot_sender(_header(m, SENDER_HEADER)),
    )


def _manual_reply_context(args: argparse.Namespace) -> ReplyContext:
    missing = [flag for flag, v in (("--in-reply-to", args.in_reply_to), ("--thread-id", args.thread_id), ("--orig-subject", args.orig_subject)) if not v]
    if missing:
        raise SystemExit("Trả lời cần --id <messageId>, hoặc tự khai bối cảnh: --in-reply-to --thread-id --orig-subject (+ --to). Thiếu: " + ", ".join(missing))
    return ReplyContext(
        thread_id=args.thread_id,
        message_id=args.in_reply_to,
        references=args.references or "",
        subject=args.orig_subject,
        to=_split(args.to),
    )


# ── Đọc / tìm thư ───────────────────────────────────────────────────────────────────────────────


class _HtmlText(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []
        self._skip = 0

    def handle_starttag(self, tag: str, attrs: list) -> None:
        if tag in ("script", "style"):
            self._skip += 1
        elif tag in ("br", "p", "div", "tr", "li", "h1", "h2", "h3"):
            self.parts.append("\n")

    def handle_endtag(self, tag: str) -> None:
        if tag in ("script", "style") and self._skip:
            self._skip -= 1

    def handle_data(self, data: str) -> None:
        if not self._skip:
            self.parts.append(data)


def _html_to_text(html: str) -> str:
    p = _HtmlText()
    p.feed(html)
    return re.sub(r"\n{3,}", "\n\n", "".join(p.parts)).strip()


def _decode(data: str) -> str:
    return base64.urlsafe_b64decode(data + "=" * (-len(data) % 4)).decode("utf-8", "replace")


def _walk(part: dict, plain: list[str], html: list[str], files: list[str]) -> None:
    mime, body = part.get("mimeType", ""), part.get("body") or {}
    if part.get("filename"):
        files.append(f"{part['filename']} ({body.get('size', 0)} B)")
    elif mime == "text/plain" and body.get("data"):
        plain.append(_decode(body["data"]))
    elif mime == "text/html" and body.get("data"):
        html.append(_decode(body["data"]))
    for sub in part.get("parts") or []:
        _walk(sub, plain, html, files)


def message_view(message: dict) -> dict:
    plain: list[str] = []
    html: list[str] = []
    files: list[str] = []
    _walk(message.get("payload") or {}, plain, html, files)
    text = "\n".join(plain).strip() or _html_to_text("\n".join(html))
    return {
        "id": message.get("id"),
        "threadId": message.get("threadId"),
        "from": _header(message, "From"),
        "to": _header(message, "To"),
        "cc": _header(message, "Cc"),
        "subject": _header(message, "Subject"),
        "date": _header(message, "Date"),
        "messageId": _header(message, "Message-ID"),
        "labels": message.get("labelIds", []),
        "attachments": files,
        "text": text or (message.get("snippet") or ""),
    }


def _print_view(v: dict, max_chars: int) -> None:
    print(f"── {v['id']} (thread {v['threadId']}) ─────────────")
    for key, title in (("from", "Từ"), ("to", "Tới"), ("cc", "Cc"), ("date", "Ngày"), ("subject", "Tiêu đề"), ("messageId", "Message-ID")):
        if v[key]:
            print(f"{title}: {v[key]}")
    print(f"Nhãn: {', '.join(v['labels']) or '-'}")
    if v["attachments"]:
        print("Đính kèm: " + "; ".join(v["attachments"]))
    text = v["text"]
    if max_chars and len(text) > max_chars:
        text = text[:max_chars] + f"\n… [cắt, còn {len(v['text']) - max_chars} ký tự — dùng --max-chars 0 để xem đủ]"
    print("\n" + text + "\n")


def cmd_search(args: argparse.Namespace) -> None:
    params: dict = {"maxResults": args.max, "q": args.query or ""}
    if args.label:
        params["labelIds"] = [_resolve_label(args.label)]
    if args.include_spam_trash:
        params["includeSpamTrash"] = "true"
    ids = [m["id"] for m in _api("GET", "messages", params=params).get("messages", [])]
    rows = []
    for mid in ids:
        m = _api("GET", f"messages/{mid}", params={"format": "metadata", "metadataHeaders": ["From", "To", "Subject", "Date"]})
        rows.append({
            "id": m["id"], "threadId": m.get("threadId"), "date": _header(m, "Date"), "from": _header(m, "From"),
            "subject": _header(m, "Subject"), "labels": m.get("labelIds", []), "snippet": m.get("snippet", ""),
        })
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return
    if not rows:
        print("Không có thư khớp.")
        return
    for r in rows:
        print(f"{r['id']}  thread={r['threadId']}  {r['date']}\n  Từ: {r['from']}\n  Tiêu đề: {r['subject']}\n  Nhãn: {', '.join(r['labels']) or '-'}\n  {r['snippet']}\n")
    print(f"{len(rows)} thư (tối đa {args.max}). Đọc đủ: send_email.py read --id <id> | --thread <threadId>")


def cmd_read(args: argparse.Namespace) -> None:
    if bool(args.id) == bool(args.thread):
        raise SystemExit("Chọn đúng một: --id <messageId> hoặc --thread <threadId>.")
    if args.thread:
        messages = _api("GET", f"threads/{args.thread}", params={"format": "full"}).get("messages", [])
    else:
        messages = [_api("GET", f"messages/{args.id}", params={"format": "full"})]
    views = [message_view(m) for m in messages]
    if getattr(args, "headers", False):
        for v, m in zip(views, messages):
            v["authHeaders"] = auth_headers(m)
    if args.json:
        print(json.dumps(views, ensure_ascii=False, indent=2))
        return
    for v in views:
        _print_view(v, args.max_chars)
        if "authHeaders" in v:
            print("Header xác thực (thô):")
            for name in AUTH_HEADER_NAMES:
                for value in v["authHeaders"][name]:
                    print(f"  {name}: {value}")
            print(f"  DKIM d=: {', '.join(v['authHeaders']['dkim_domains']) or '-'}\n")


# ── Gửi / nháp / trả lời ────────────────────────────────────────────────────────────────────────


def _deliver(msg: EmailMessage, args: argparse.Namespace, as_draft: bool, reply: ReplyContext | None) -> None:
    summary = _summary(msg, args, reply)
    if args.dry_run:
        print(f"[dry-run] Chưa {'lưu nháp' if as_draft else 'gửi'}. {summary}")
        if reply:
            print(f"[dry-run] Trả lời trong thread {reply.thread_id or '-'}; In-Reply-To={msg['In-Reply-To']}; References={msg['References']}")
        return
    payload: dict = {"raw": _raw(msg)}
    if reply and reply.thread_id:
        payload["threadId"] = reply.thread_id
    if as_draft:
        data = _api("POST", "drafts", body={"message": payload})
        print(f"Đã lưu nháp (draft {data.get('id')}, thread {(data.get('message') or {}).get('threadId', '-')}). Mở Gmail → Nháp để duyệt & gửi. {summary}")
        return
    data = _api("POST", SEND_URL, body=payload, accept_scopes=(SCOPE_SEND, SCOPE_MODIFY))
    print(f"Đã gửi (id {data.get('id')}, thread {data.get('threadId', '-')}). {summary}")


def cmd_send(args: argparse.Namespace, as_draft: bool = False) -> None:
    _deliver(build_message(args), args, as_draft, None)


def cmd_reply(args: argparse.Namespace) -> None:
    ctx = fetch_reply_context(args.id, args.reply_all) if args.id else _manual_reply_context(args)
    msg = build_message(args, ctx)
    if not args.dry_run and ctx.thread_id:
        _assert_thread_not_approval(ctx.thread_id)
    _deliver(msg, args, args.draft, ctx)


# ── Nhãn ────────────────────────────────────────────────────────────────────────────────────────


def _labels() -> list[dict]:
    return _api("GET", "labels").get("labels", [])


def _resolve_label(name: str, create: bool = False) -> str:
    if name.upper() in SYSTEM_LABELS:
        return name.upper()
    for label in _labels():
        if label["name"].lower() == name.lower() or label["id"] == name:
            return label["id"]
    if not create:
        raise SystemExit(f"Không có nhãn {name!r}. Thêm --create để tạo mới, hoặc xem danh sách: send_email.py labels")
    return _api("POST", "labels", body={"name": name, "labelListVisibility": "labelShow", "messageListVisibility": "show"})["id"]


def cmd_labels(args: argparse.Namespace) -> None:
    for label in sorted(_labels(), key=lambda x: (x.get("type") != "user", x["name"].lower())):
        print(f"{label['id']}\t{label['name']}\t{label.get('type', '')}")


def cmd_label(args: argparse.Namespace) -> None:
    if bool(args.id) == bool(args.thread):
        raise SystemExit("Chọn đúng một: --id <messageId> hoặc --thread <threadId>.")
    add, remove = _split(args.add), _split(args.remove)
    if not add and not remove:
        raise SystemExit("Thiếu việc cần làm: --add TÊN... và/hoặc --remove TÊN...")
    target = f"thread {args.thread}" if args.thread else f"thư {args.id}"
    if args.dry_run:
        print(f"[dry-run] Chưa đổi nhãn. {target}: thêm={add or '-'} bỏ={remove or '-'}")
        return
    body = {"addLabelIds": [_resolve_label(n, args.create) for n in add], "removeLabelIds": [_resolve_label(n) for n in remove]}
    _api("POST", f"threads/{args.thread}/modify" if args.thread else f"messages/{args.id}/modify", body=body)
    print(f"Đã đổi nhãn {target}: thêm={add or '-'} bỏ={remove or '-'}")


# ── CLI ─────────────────────────────────────────────────────────────────────────────────────────


def _mailbox_flags(p: argparse.ArgumentParser) -> None:
    """Chọn hộp thư — có ở MỌI lệnh con (đọc, nháp, gửi, trả lời, nhãn)."""
    p.add_argument("--account", help="Dùng hộp thư dùng chung đã nối qua `gmail_oauth.py --account <tên>` (vd artasyteam). Bỏ trống = token cá nhân. Hộp thư chung chỉ dùng được cho sản phẩm sở hữu nó (`gmail_account` trong config/projects.json) và đòi --product.")
    p.add_argument("--product", "-P", help="Mã sản phẩm đang làm việc. Bắt buộc khi dùng --account (hộp thư chung chỉ cho đúng sản phẩm sở hữu).")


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
    p.add_argument("--inline", nargs="+", help='Ảnh nhúng trong thân HTML, dạng cid=đường_dẫn (HTML gọi bằng src="cid:<cid>"), vd hero=img/hero.jpg.')
    p.add_argument("--from-name", help='Tên hiển thị người gửi, vd "Marketing Team <me@x.com>" (địa chỉ phải là của chính tài khoản).')
    p.add_argument("--dry-run", action="store_true", help="Chỉ dựng và in tóm tắt, KHÔNG gửi / KHÔNG lưu nháp / KHÔNG đổi nhãn.")
    _mailbox_flags(p)


def _build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="Gmail (cá nhân hoặc hộp thư dùng chung của sản phẩm): gửi, nháp, đọc/tìm thư, trả lời đúng thread, nhãn.")
    sub = ap.add_subparsers(dest="cmd", metavar="{send,draft,search,read,reply,labels,label}")

    _compose_flags(sub.add_parser("send", help="Gửi thư mới (mặc định khi không ghi lệnh con)."), True)
    _compose_flags(sub.add_parser("draft", help="Lưu thư mới vào Nháp (không gửi)."), True)

    s = sub.add_parser("search", aliases=["list"], help="Tìm/liệt kê thư bằng cú pháp Gmail (from:, newer_than:, is:unread, label:…).")
    s.add_argument("--query", "-q", help='Truy vấn Gmail, vd "from:a@x.com is:unread newer_than:7d".')
    s.add_argument("--label", help="Chỉ lấy thư có nhãn này (tên nhãn hoặc INBOX/UNREAD/…).")
    s.add_argument("--max", type=int, default=20, help="Số thư tối đa (mặc định 20).")
    s.add_argument("--include-spam-trash", action="store_true")
    s.add_argument("--json", action="store_true")
    _mailbox_flags(s)

    r = sub.add_parser("read", help="Đọc 1 thư hoặc cả thread.")
    r.add_argument("--id", help="Gmail messageId.")
    r.add_argument("--thread", help="Gmail threadId (đọc cả cuộc hội thoại).")
    r.add_argument("--max-chars", type=int, default=20000, help="Cắt nội dung mỗi thư ở N ký tự (0 = không cắt).")
    r.add_argument("--json", action="store_true")
    r.add_argument("--headers", action="store_true", help="In thêm header xác thực thô (Authentication-Results, ARC, DKIM d=, From, Reply-To, Message-ID, In-Reply-To, References, " + SENDER_HEADER + ").")
    _mailbox_flags(r)

    rp = sub.add_parser("reply", help="Trả lời đúng thread (In-Reply-To, References, threadId, 'Re:').")
    _compose_flags(rp, False)
    rp.add_argument("--id", help="messageId của thư cần trả lời (lấy từ search/read).")
    rp.add_argument("--draft", action="store_true", help="Lưu vào Nháp thay vì gửi ngay.")
    rp.add_argument("--reply-all", action="store_true", help="Trả lời tất cả (người gửi + To/Cc gốc, trừ chính mình).")
    rp.add_argument("--in-reply-to", help="Offline: header Message-ID của thư gốc (thay cho --id).")
    rp.add_argument("--thread-id", help="Offline: threadId của thư gốc.")
    rp.add_argument("--references", help="Offline: header References của thư gốc (nếu có).")
    rp.add_argument("--orig-subject", help="Offline: tiêu đề thư gốc.")

    _mailbox_flags(sub.add_parser("labels", help="Liệt kê nhãn."))

    lb = sub.add_parser("label", help="Gắn/bỏ nhãn cho thư hoặc thread.")
    lb.add_argument("--id", help="Gmail messageId.")
    lb.add_argument("--thread", help="Gmail threadId.")
    lb.add_argument("--add", nargs="+", metavar="TÊN", help="Nhãn cần gắn.")
    lb.add_argument("--remove", nargs="+", metavar="TÊN", help="Nhãn cần bỏ (UNREAD = đánh dấu đã đọc).")
    lb.add_argument("--create", action="store_true", help="Tạo nhãn mới nếu chưa có khi --add.")
    lb.add_argument("--dry-run", action="store_true")
    _mailbox_flags(lb)

    return ap


# ── Tự kiểm offline ─────────────────────────────────────────────────────────────────────────────


def _selftest_bot_mailbox(chk, ns, refused, *, real_api) -> None:
    """Hộp thư bot autopilot đi qua cổng THẬT: _api + _access_token + assert_mailbox_allowed thật; OAuth/Gmail là đối
    tượng `requests` giả, token là file giả trong thư mục tạm, sổ sản phẩm là hàm giả (ZZ/YY). Không mạng, không ghi config."""
    import contextlib
    import io
    import tempfile

    global _api, requests, credentials_path, _MAILBOX_OVERRIDE, _ACCOUNT, _MACHINE_OVERRIDE, _CODES_OVERRIDE

    class _Resp:
        def __init__(self, code: int, data: dict) -> None:
            self.status_code, self._data = code, data
            self.content = b"x"
            self.text = json.dumps(data)

        def json(self) -> dict:
            return self._data

    class _FakeRequests:
        def __init__(self) -> None:
            self.posts: list = []
            self.calls: list = []
            self.token_status = 200
            self.profile = "Bot@Example.TEST"

        def post(self, url, data=None, timeout=None, **kw):
            self.posts.append((url, dict(data or {})))
            if self.token_status != 200:
                return _Resp(self.token_status, {"error": "invalid_grant"})
            return _Resp(200, {"access_token": f"tok-{len(self.posts)}"})

        def request(self, method, url, headers=None, params=None, json=None, timeout=None):  # noqa: A002
            self.calls.append((method, url, (headers or {}).get("Authorization"), json))
            if url.endswith("/profile"):
                return _Resp(200, {"emailAddress": self.profile})
            if url == SEND_URL:
                return _Resp(200, {"id": "sent-1", "threadId": "t-1"})
            return _Resp(200, {"messages": []})

    reg = _registry()
    saved = (_api, requests, credentials_path, _MAILBOX_OVERRIDE, _ACCOUNT, dict(_token_cache), dict(_address_cache),
             reg.project_codes, reg.project_field_or_none, reg.resolve_product_code, _MACHINE_OVERRIDE)
    fake = _FakeRequests()
    cur = {"code": "ZZ", "explicit": True}
    gmail_accounts = {"ZZ": "team-zz"}

    def fake_resolve(*a, **k):
        return {"code": cur["code"], "source": "cli", "explicit": cur["explicit"], "ambiguous": False,
                "active": ["ZZ", "YY"], "note": "", "problem": None}

    def fresh() -> None:
        _token_cache.clear()
        _address_cache.clear()

    def sysexit(fn) -> str | None:
        try:
            fn()
        except SystemExit as exc:
            return str(exc)
        return None

    with tempfile.TemporaryDirectory() as tmp:
        for acct in ("bot-zz", "team-zz", "personal", "bot-may"):
            (Path(tmp) / f"gmail-{acct}-credentials.json").write_text(json.dumps({
                "client_id": "c", "client_secret": "s", "refresh_token": f"r-{acct}",
                "token_uri": "https://oauth.invalid/token", "scopes": [SCOPE_MODIFY]}), encoding="utf-8")
        try:
            _api, requests = real_api, fake
            credentials_path = lambda account: Path(tmp) / f"gmail-{account or 'personal'}-credentials.json"  # noqa: E731
            _MAILBOX_OVERRIDE = {"ZZ": "bot-zz"}
            reg.project_codes = lambda active_only=False: ["ZZ", "YY"]
            reg.project_field_or_none = lambda field, code=None: (gmail_accounts.get(code) if field == "gmail_account"
                                                                  else None)
            reg.resolve_product_code = fake_resolve
            am = build_autopilot_message(to=["lead@example.test"], subject="[UAC-DUYET] ZZ 11/11 — 1 đề xuất",
                                         product="ZZ", text="DUYET GA-ZZ-20261111-01 <mã>")
            fresh()
            res = sysexit(lambda: send_built_message(am, account="bot-zz"))
            sends = [c for c in fake.calls if c[1] == SEND_URL]
            chk("bot không khai gmail_account: thư autopilot ZZ đi qua cổng token thật (refresh token giả → Gmail giả)",
                res is None and len(fake.posts) == 1 and fake.posts[0][1].get("refresh_token") == "r-bot-zz"
                and len(sends) == 1 and sends[0][2] == "Bearer tok-1", repr((res, fake.posts, fake.calls)))
            n_post, n_call = len(fake.posts), len(fake.calls)
            fresh()
            cur.update(code="YY")
            chk("bot của ZZ, đang chạy cho YY → token bị từ chối, KHÔNG gọi mạng",
                sysexit(lambda: send_built_message(am, account="bot-zz"))
                and (len(fake.posts), len(fake.calls)) == (n_post, n_call))
            fresh()
            cur.update(code="ZZ", explicit=False)
            msg_ne = sysexit(lambda: send_built_message(am, account="bot-zz"))
            chk("bot: không nói rõ sản phẩm (--product / PROJECT_CODE) → từ chối, không đoán",
                msg_ne and "--product ZZ" in msg_ne and len(fake.posts) == n_post, str(msg_ne))
            cur.update(explicit=True)
            fresh()
            m_cli = sysexit(lambda: assert_mailbox_allowed("bot-zz"))
            chk("bot: cổng dòng lệnh / thư thường (bot_ok=False) → từ chối, nêu rõ là hộp thư bot",
                m_cli and "hộp thư bot autopilot" in m_cli and "ZZ" in m_cli, str(m_cli))
            chk("bot: cổng tầng token của engine (bot_ok=True) → cho qua",
                sysexit(lambda: assert_mailbox_allowed("bot-zz", bot_ok=True)) is None)
            plain = build_message(ns(body="Báo cáo tuần", product="ZZ"))
            chk("bot: thư THƯỜNG qua send_built_message từ hộp bot → từ chối, không gọi mạng",
                sysexit(lambda: send_built_message(plain, account="bot-zz")) and len(fake.posts) == n_post)
            team_ok = sysexit(lambda: assert_mailbox_allowed("team-zz"))
            cur.update(code="YY")
            team_other = sysexit(lambda: assert_mailbox_allowed("team-zz"))
            cur.update(code="ZZ")
            chk("gmail_account (hộp chung) vẫn như cũ: đúng sản phẩm → qua; sai sản phẩm → chặn",
                team_ok is None and team_other and "team-zz" in team_other, str((team_ok, team_other)))
            _MAILBOX_OVERRIDE = {"ZZ": "personal"}
            fresh()
            am_p = build_autopilot_message(to=["lead@example.test"], subject="x", product="ZZ", text="x")
            chk("nhãn 'personal' (token cá nhân) khai làm hộp bot → thư autopilot bị từ chối, không gọi mạng",
                refused(lambda: send_built_message(am_p, account="personal")) and len(fake.posts) == n_post)
            chk("nhãn 'personal' không bao giờ qua cổng bot (kể cả bot_ok=True)",
                sysexit(lambda: assert_mailbox_allowed("personal", bot_ok=True)) is not None
                and _bot_products("personal") == [] and _bot_products("PERSONAL") == [])
            _MAILBOX_OVERRIDE = {"ZZ": "bot-zz", "YY": "bot-zz"}
            cur.update(code="YY")
            shared_yy = sysexit(lambda: assert_mailbox_allowed("bot-zz", bot_ok=True))
            cur.update(code="ZZ")
            chk("một hộp bot dùng chung cho nhiều sản phẩm → mỗi sản phẩm khai nó đều dùng được",
                _bot_products("bot-zz") == ["YY", "ZZ"] and shared_yy is None, str(shared_yy))
            # ---- D6 · R5: hộp riêng của MÁY (machine.json → mailbox) là hộp bot CHỈ cho sản phẩm máy đang giữ khoá
            _MAILBOX_OVERRIDE = {"ZZ": "bot-zz"}
            _MACHINE_OVERRIDE = ("bot-may", frozenset({"ZZ"}))
            fresh()
            n_post = len(fake.posts)
            res_m = sysexit(lambda: send_built_message(am, account="bot-may"))
            sends = [c for c in fake.calls if c[1] == SEND_URL]
            chk("D6 hộp của máy, máy GIỮ KHOÁ ZZ: thư autopilot ZZ đi qua cổng token thật bằng nhãn máy",
                res_m is None and len(fake.posts) == n_post + 1 and fake.posts[-1][1].get("refresh_token") == "r-bot-may"
                and _autopilot_mailboxes("ZZ") == ["bot-zz", "bot-may"], repr((res_m, fake.posts[-1:])))
            chk("D6 hộp của máy: _bot_products = sản phẩm máy giữ khoá (+ sản phẩm khai trong projects.json)",
                _bot_products("bot-may") == ["ZZ"] and _bot_products("bot-zz") == ["ZZ"], str(_bot_products("bot-may")))
            m_cli_m = sysexit(lambda: assert_mailbox_allowed("bot-may"))
            chk("D6 hộp của máy: dòng lệnh (bot_ok=False) vẫn bị chặn như mọi hộp bot",
                m_cli_m and "hộp thư bot autopilot" in m_cli_m, str(m_cli_m))
            codes_saved, _CODES_OVERRIDE = _CODES_OVERRIDE, {"ZZ", "YY"}
            try:
                am_yy = build_autopilot_message(to=["lead@example.test"], subject="x", product="YY", text="x")
            finally:
                _CODES_OVERRIDE = codes_saved
            fresh()
            n_post = len(fake.posts)
            chk("D6 hộp của máy: thư của sản phẩm máy KHÔNG giữ khoá → từ chối, không gọi mạng",
                refused(lambda: send_built_message(am_yy, account="bot-may")) and len(fake.posts) == n_post)
            _MACHINE_OVERRIDE = ("bot-may", frozenset())
            fresh()
            m_rel = refused(lambda: send_built_message(am, account="bot-may"))
            chk("D6 hộp của máy: máy đã NHẢ khoá → nhãn máy không còn là hộp bot (từ chối, nêu lý do giữ khoá)",
                m_rel and "giữ khoá" in m_rel and len(fake.posts) == n_post and _bot_products("bot-may") == [],
                str(m_rel))
            m_tok = sysexit(lambda: assert_mailbox_allowed("bot-may", bot_ok=True))
            chk("D6 hộp của máy: không giữ khoá → cổng token cũng từ chối, nói rõ là hộp riêng của MÁY + cách tra khoá",
                m_tok and "hộp riêng của MÁY" in m_tok and "claims.py status" in m_tok, str(m_tok))
            _MACHINE_OVERRIDE = ("personal", frozenset({"ZZ"}))
            fresh()
            chk("D6 hộp của máy: nhãn `personal` không bao giờ thành hộp bot (dù giữ khoá)",
                refused(lambda: send_built_message(am_p, account="personal")) and _autopilot_mailboxes("ZZ") == ["bot-zz"]
                and _bot_products("personal") == [] and len(fake.posts) == n_post)
            _MACHINE_OVERRIDE = None
            chk("D6 selftest cũ không phụ thuộc máy đang chạy (_MAILBOX_OVERRIDE đặt → không đọc machine.json/sổ khoá)",
                _machine_label() is None and _machine_holds("ZZ") is False and _autopilot_mailboxes("ZZ") == ["bot-zz"])
            _MAILBOX_OVERRIDE = {"ZZ": "bot-zz"}
            fresh()
            n_post, n_call = len(fake.posts), len(fake.calls)
            fake.token_status = 401
            _ACCOUNT = "bot-zz"          # như engine: đặt hộp thư rồi gọi _api
            m_exp = sysexit(lambda: real_api("GET", "messages"))
            _ACCOUNT = None
            chk("token bot hết hạn → SystemExit 'hết hạn' (engine phải bắt: chỉ giảm + cảnh báo), không gọi Gmail",
                m_exp and "hết hạn" in m_exp and len(fake.calls) == n_call, str(m_exp))
            fake.token_status = 200
            fresh()
            _ACCOUNT = "khac"
            a1 = mailbox_address("bot-zz")
            n_after = len(fake.calls)
            a2 = mailbox_address("bot-zz")
            chk("mailbox_address: địa chỉ thật (chữ thường) từ Gmail profile, nhớ trong phiên, trả _ACCOUNT về như cũ",
                a1 == a2 == "bot@example.test" and len(fake.calls) == n_after and _ACCOUNT == "khac"
                and fake.calls[-1][1].endswith("/profile"), repr((a1, a2, fake.calls[-2:])))
            _ACCOUNT = None
            fresh()
            fake.profile = ""
            m_bad = sysexit(lambda: mailbox_address("bot-zz"))
            chk("mailbox_address: profile không có địa chỉ hợp lệ → SystemExit, không nhớ chuỗi rỗng",
                m_bad and "bot-zz" not in _address_cache, str(m_bad))
            fake.profile = "Bot@Example.TEST"
            fresh()
            cur.update(code="YY")
            chk("mailbox_address: cùng cổng hộp thư (đang chạy cho sản phẩm khác → từ chối)",
                sysexit(lambda: mailbox_address("bot-zz")) is not None)
            cur.update(code="ZZ")
            fresh()
            out, err = io.StringIO(), io.StringIO()
            argv0 = sys.argv

            def cli(*argv: str) -> str | None:
                global _ACCOUNT
                sys.argv = ["send_email.py", *argv]
                try:
                    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                        return sysexit(main)
                finally:
                    sys.argv = argv0
                    _ACCOUNT = None

            m_send = cli("send", "--to", "a@example.test", "--subject", "s", "--body", "b", "--account", "bot-zz",
                         "--product", "ZZ", "--dry-run")
            chk("CLI send (kể cả --dry-run) bằng hộp bot → từ chối", m_send and "hộp thư bot autopilot" in m_send, str(m_send))
            # UAC-MB-3: thư đã gửi của bot mang mã xác nhận lệnh tay 6 số riêng một người → dòng lệnh KHÔNG đọc được hộp bot
            fresh()
            n_post, n_call = len(fake.posts), len(fake.calls)
            reads = {
                "search in:sent": cli("search", "--account", "bot-zz", "--product", "ZZ", "--query",
                                      "in:sent subject:UAC-XAC-NHAN", "--max", "1", "--json"),
                "list": cli("list", "--account", "bot-zz", "--product", "ZZ", "--max", "1"),
                "read --id": cli("read", "--account", "bot-zz", "--product", "ZZ", "--id", "m1"),
                "read --thread --headers": cli("read", "--account", "bot-zz", "--product", "ZZ", "--thread", "t1",
                                               "--headers"),
                "labels": cli("labels", "--account", "bot-zz", "--product", "ZZ"),
                "label --remove UNREAD --dry-run": cli("label", "--account", "bot-zz", "--product", "ZZ", "--id", "m1",
                                                       "--remove", "UNREAD", "--dry-run"),
            }
            chk("CLI ĐỌC bằng hộp bot (search/list/read/labels, cả đánh dấu đã đọc) → từ chối, nêu rõ là hộp thư bot",
                all(v and "hộp thư bot autopilot" in v and "kể cả đọc" in v for v in reads.values()),
                repr({k: (v or "")[:60] for k, v in reads.items()}))
            chk("CLI đọc hộp bot bị chặn TRƯỚC khi lấy token / gọi Gmail (không mạng, không nhớ token)",
                (len(fake.posts), len(fake.calls)) == (n_post, n_call) and "bot-zz" not in _token_cache)
            fresh()
            _ACCOUNT = "bot-zz"          # đường gọi trong chương trình của engine/máy canh (bot_ok ở tầng token)
            try:
                m_eng = sysexit(lambda: real_api("GET", "messages", params={"q": "newer_than:2d -from:me"}))
            finally:
                _ACCOUNT = None
            chk("đường gọi trong chương trình của engine (_api + _access_token) vẫn đọc được hộp bot",
                m_eng is None and fake.calls[-1][0] == "GET" and fake.calls[-1][1].endswith("/messages")
                and str(fake.calls[-1][2]).startswith("Bearer "), repr((m_eng, fake.calls[-1:])))
            gmail_accounts["ZZ"] = "bot-zz"   # hộp vừa là bot vừa là gmail_account của ZZ → cổng hộp chung như cũ
            try:
                fresh()
                both_zz = cli("search", "--account", "bot-zz", "--product", "ZZ", "--max", "1", "--json")
                cur.update(code="YY")
                fresh()
                both_yy = cli("search", "--account", "bot-zz", "--product", "YY", "--max", "1", "--json")
            finally:
                cur.update(code="ZZ")
                gmail_accounts["ZZ"] = "team-zz"
            chk("hộp vừa khai gmail_account của ZZ: CLI dùng được cho ZZ, sản phẩm khác vẫn bị chặn (cổng cũ giữ nguyên)",
                both_zz is None and both_yy and "bot-zz" in both_yy, repr((both_zz, both_yy)))
            fresh()
            cur.update(code="YY")
            m_team = cli("search", "--account", "team-zz", "--product", "YY", "--max", "1")
            cur.update(code="ZZ")
            chk("hộp dùng chung (gmail_account) của sản phẩm khác qua CLI → vẫn chặn", m_team and "team-zz" in m_team,
                str(m_team))
        finally:
            (_api, requests, credentials_path, _MAILBOX_OVERRIDE, _ACCOUNT) = saved[:5]
            _token_cache.clear()
            _token_cache.update(saved[5])
            _address_cache.clear()
            _address_cache.update(saved[6])
            reg.project_codes, reg.project_field_or_none, reg.resolve_product_code = saved[7:10]
            _MACHINE_OVERRIDE = saved[10]


def selftest() -> int:
    """Không mạng, không gửi: chặn ngữ pháp duyệt, chặn chèn header, header người gửi, ngoại lệ autopilot, đọc header."""
    import contextlib
    import io
    import subprocess
    import tempfile

    global _CODES_OVERRIDE, _MAILBOX_OVERRIDE, _api
    results: list[tuple[bool, str]] = []

    def chk(label: str, cond: bool, extra: str = "") -> None:
        results.append((bool(cond), label))
        print(f"  [{'OK ' if cond else 'LỖI'}] {label}{(' — ' + extra) if extra and not cond else ''}")

    def ns(**kw) -> argparse.Namespace:
        base = dict(to=["a@example.com"], cc=None, bcc=None, subject="Báo cáo tuần", body=None, body_file=None, html=None,
                    html_file=None, attach=None, inline=None, from_name=None, product=None, dry_run=True)
        base.update(kw)
        return argparse.Namespace(**base)

    def refused(fn) -> str | None:
        try:
            fn()
        except SendRefused as exc:
            return str(exc)
        return None

    def build(**kw):
        return lambda: build_message(ns(**kw))

    def no_network(*a, **k):
        raise AssertionError("selftest không được gọi mạng")

    saved = (_CODES_OVERRIDE, _api, os.environ.pop("PROJECT_CODE", None), _MAILBOX_OVERRIDE)
    _CODES_OVERRIDE, _api = {"ZZ"}, no_network  # sản phẩm giả, chặn mọi lời gọi Gmail
    gid = "GA-ZZ-20261105-01"
    try:
        print("1) Thân/tiêu đề chứa lệnh duyệt → phải TỪ CHỐI")
        for label, body in [
            ("DUYET hoa", f"DUYET {gid} a1b2c3d4e5"), ("duyet thường + mã GA", f"duyet {gid.lower()} abc"),
            ("Duyệt có dấu", f"Duyệt {gid} abc"), ("DUYỆT hoa có dấu", f"DUYỆT {gid} abc"),
            ("trích dẫn '> DUYET'", f"Cảm ơn bạn.\n> DUYET {gid} abc"), ("trích dẫn lồng '>> > DUYET'", f">> > DUYET {gid}"),
            ("TỪ CHỐI hoa có dấu", f"TỪ CHỐI {gid} vì CPI cao"), ("Từ chối + mã GA", f"Từ chối {gid} vì sai"),
            ("TUCHOI", f"TUCHOI {gid} lý do"), ("VETO", f"VETO {gid}"), ("HOAN", f"HOAN {gid} abc"),
            ("DUNG ALL", "DUNG ALL"), ("Dừng + mã sản phẩm thường", "Dừng zz"), ("DUNG HOAN", "DUNG HOAN ZZ"),
            ("TIEPTUC", "TIEPTUC ZZ abc"), ("Tiếp tục + mã", "Tiếp tục ZZ abc"), ("KICHHOAT", "KICHHOAT ZZ abc"),
            ("Kích hoạt + mã", "Kích hoạt ZZ"), ("DUYET hoa đứng một mình", "DUYET"), ("Duyệt: GA-…", f"Duyệt: {gid} abc"),
            ("ký tự ẩn DU\\u200bYET", f"DU​YET {gid}"), ("chữ toàn khổ ＤＵＹＥＴ", f"ＤＵＹＥＴ {gid}"),
            ("gạch đầu dòng '- DUYET'", f"- DUYET {gid}"), ("Dừng ALL", "Dừng ALL"), ("dừng hoãn + mã", "dừng hoãn zz"),
            ("duyet + GA gạch ngang dài", "duyet ga–zz–20261105–01 abc"), ("'1. DUYET'", f"1. DUYET {gid}"),
            ("'1) DUYET'", f"1) DUYET {gid}"), ("'→ DUYET'", f"→ DUYET {gid}"), ("'» DUYET'", f"» DUYET {gid}"),
            ("'# DUYET'", f"# DUYET {gid}"), ("'`DUYET'", f"`DUYET {gid}`"), ("'\"DUYET'", f"\"DUYET {gid}\""),
            ("'**DUYET**'", f"**DUYET** {gid}"), ("chữ Kirin DU\\u0423ET", f"DUУET {gid}"), ("chữ Kirin DUY\\u0415T", f"DUYЕT {gid}"),
            # ASA Autopilot (mã AS-…) + DUNG theo network (autopilot_core.networks)
            ("duyet + mã ASA thường", "duyet as-zz-20261110-01 abcdefghjk"), ("Tu choi AS-…", "Tu choi AS-ZZ-20261110-01 x"),
            ("DUNG ZZ GG", "DUNG ZZ GG"), ("Dừng ZZ ASA", "Dừng ZZ ASA"), ("dừng all asa", "dừng all asa"),
            ("Dừng hoàn ZZ GG", "Dừng hoàn ZZ GG"), ("DUNG GG (không mã)", "DUNG GG"),
            # tên network đứng một mình sau DUNG (mọi dạng chữ) = DUNG ALL <network> → là lệnh, phải chặn
            ("Dừng GG (có dấu, không mã)", "Dừng GG"), ("dung gg (thường)", "dung gg"), ("Dừng ASA", "Dừng ASA"),
            ("dung asa.", "dung asa."), ("dừng apple", "dừng apple"), ("DỪNG GOOGLE", "DỪNG GOOGLE"),
            # đối số bọc Markdown (**…**, `…`) — bộ đọc lệnh autopilot_core bóc '*' nên đây là lệnh thật
            ("Dừng **ZZ**", "Dừng **ZZ**"), ("dừng **all**", "dừng **all**"), ("Dừng hoàn **ZZ**", "Dừng hoàn **ZZ**"),
            ("duyet **AS-…** tok", "duyet **AS-ZZ-20261110-01** abcdefghjk"), ("dung **gg**", "dung **gg**"),
            ("Dừng `ZZ`", "Dừng `ZZ`"),
            # ký tự bao ĐẦU dòng / giữa hai nửa động từ — autopilot_core.commands bóc _TRAIL khỏi cả động từ
        ] + [(f"bao quanh động từ {b!r}", b) for b in (
            "(Dừng ZZ)", "[Dừng ZZ]", "{Dừng ZZ}", "(DUNG ZZ)", "[DUNG ALL]", "!Dừng ZZ", ".Dừng ZZ", ",dừng all",
            "?Dừng ZZ", ":Dừng ZZ", ";Dừng ZZ", ")Dừng ZZ", "(Dừng hoàn ZZ)", "(duyet AS-ZZ-20261110-01 abcdefghjk)",
            "[TU CHOI AS-ZZ-20261110-01]", "(Từ chối AS-ZZ-20261110-01)", "Từ** chối AS-ZZ-20261110-01",
            "Từ, chối AS-ZZ-20261110-01", "Tiếp** tục ZZ abcdefghjk", "Kích* hoạt ZZ abcdefghjk", "(Dừng GG)",
            "(dung asa)", "[KICHHOAT ZZ ABCDEFGHJK]", "(Tiếp tục ZZ abcdefghjk)", "1. (Dừng ZZ)", "> [dừng all]",
            "Từ **chối** AS-ZZ-20261110-01", "Kích hoạt** ZZ abcdefghjk", "Dừng) hoàn ZZ")] + [
            # lệnh yêu cầu test key content (SPEC v3.1 §D.2) + DUYET / HOAN trên mã test (đuôi 9000–9999)
            ("TEST + mã", 'TEST ZZ GG M1 "AI"'), ("Test thường + mã", 'Test zz asa M1 ai kw: "ai kaiwa"'),
            ("TEST thiếu network (bộ đọc trả thư hỏi lại)", 'TEST ZZ M1 "AI"'), ("'- TEST' gạch đầu dòng", '- TEST ZZ GG M2 ai'),
            ("TEST nháy cong", "TEST ZZ GG M1 “AI Kaiwa” 15% 21 ngày"), ("DUYET mã test", "DUYET GA-ZZ-20261111-9001 abc"),
            ("HOAN mã test", "HOAN GA-ZZ-20261111-9001 abc")]:
            chk(label, refused(build(body=body)))
        chk("is_approval_line('TEST ZZ GG M1 \"AI\"') → True", is_approval_line('TEST ZZ GG M1 "AI"'))
        for b in ("test thử nội dung AI ở M2", "kết quả test tuần này tốt", "test", "TEST", "TEST A/B tháng này",
                  "Test thử nội dung AI ở M2", "Testing creative mới", "TEST QQ GG M1 \"AI\""):
            chk(f"dòng thường có chữ test {b!r} → không phải lệnh", not is_approval_line(b))
        for label, html in [
            ("HTML <p>DUYET", f"<p>Chào</p><p>DUYET {gid} abc</p>"),
            ("HTML blockquote &gt; DUYET", f"<div>Ok</div><blockquote>&gt; DUYET {gid}</blockquote>"),
            ("HTML thực thể &#68;UYET", f"<div>&#68;UYET {gid}</div>"),
        ] + [(f"HTML <{t}>DUYET", f"hi<{t}>DUYET {gid}</{t}>")
             for t in ("section", "article", "center", "dd", "address", "details", "main")] + [
            ("HTML <span display:block>DUYET", f"hi<span style='display:block'>DUYET {gid}</span>"),
            ("HTML <b>DUYET</b> GA-…", f"<p>Ok</p><b>DUYET</b> {gid}"),
        ]:
            chk(label, refused(build(html=html)))
        chk("tiêu đề chứa DUYET", refused(build(subject=f"DUYET {gid} abc", body="x")))
        chk("tiêu đề [UAC-DUYET] (thư mới)", refused(build(subject="[UAC-DUYET] ZZ 05/11 — 3 đề xuất", body="x")))
        chk("tiêu đề [UAC-DUYỆT] có dấu", refused(build(subject="Re: [UAC-DUYỆT] ZZ 05/11", body="x")))
        for s in ("Re: [UAC–DUYET] ZZ", "[UAC DUYET] ZZ", "[UAC_DUYET] ZZ"):
            chk(f"tiêu đề biến thể {s!r}", refused(build(subject=s, body="ok")))
        # Luồng duyệt ASA Autopilot dùng chung regex
        for s in ("[ASA-DUYET] ZZ 07/11 — 1 đề xuất scale", "Re: [ASA-DUYỆT] ZZ 07/11", "[ASA–DUYET] ZZ",
                  "[ASA DUYET] ZZ", "[asa_duyet] ZZ"):
            chk(f"tiêu đề luồng ASA {s!r}", refused(build(subject=s, body="ok")))
        chk("trả lời vào luồng [ASA-DUYET] (thân vô hại)", refused(lambda: build_message(
            ns(subject=None, body="Ok"), ReplyContext(thread_id="t2", message_id="<m2@x>", references="",
                                                      subject="[ASA-DUYET] ZZ 07/11", to=["bot@example.com"]))))
        chk("tiêu đề thường nhắc ASA không bị chặn", refused(build(subject="Báo cáo ASA ZZ 07/11 — CPI giảm",
                                                                body="ok")) is None)
        with tempfile.TemporaryDirectory() as tmp:
            bf = Path(tmp) / "body.txt"
            bf.write_text(f"Báo cáo\n\n> HOAN {gid} abc\n", encoding="utf-8")
            hf = Path(tmp) / "mail.html"
            hf.write_text(f"<html><body><p>Kích hoạt ZZ</p></body></html>", encoding="utf-8")
            chk("--body-file có '> HOAN'", refused(build(body_file=str(bf))))
            chk("--html-file có 'Kích hoạt ZZ'", refused(build(html_file=str(hf))))
        ctx = ReplyContext(thread_id="t1", message_id="<m1@x>", references="", subject="[UAC-DUYET] ZZ 05/11 — 2 đề xuất",
                           to=["bot@example.com"])
        chk("trả lời vào luồng [UAC-DUYET] (thân vô hại)", refused(lambda: build_message(ns(subject=None, body="Ok"), ctx)))

        print("1b) Mọi tag luồng của máy + trả lời vào thư bot (câu tự nhiên không có ngữ pháp để bắt)")
        for s in ("[ASA-TIEPTUC] ZZ — mã tiếp tục", "[ASA-KICH-HOAT] ZZ", "[UAC-KICH-HOAT] ZZ — thư 1/2",
                  "[UAC-CANH-BAO] ZZ", "Re: [UAC-TONG-HOP] ZZ", "[UAC-XAC-NHAN] ZZ", "Fwd: [ASA-CANH-BAO] ZZ",
                  "[UAC–CANH–BAO] ZZ", "[asa tieptuc] ZZ", "[UAC-CẢNH-BÁO] ZZ", "[ UAC - XAC - NHAN ] ZZ"):
            chk(f"tiêu đề tag máy {s!r}", refused(build(subject=s, body="ok")))
        for s in ("[UAC-CANH-BAO] ZZ", "[ASA-TIEPTUC] ZZ"):
            chk(f"trả lời vào luồng {s!r} (thân 'ok duyệt hết')", refused(lambda s=s: build_message(
                ns(subject=None, body="ok duyệt hết"), ReplyContext(thread_id="t3", message_id="<m3@x>", references="",
                                                                    subject=s, to=["bot@example.com"]))))
        for s in ("[ASA] họp tuần", "Báo cáo UAC tuần 45", "[AUTOPILOT-NHIP] ZZ ASA QUALITY 2026-11-12", "[UACX-DUYET] x"):
            chk(f"tiêu đề không phải tag máy {s!r} → gửi được", refused(build(subject=s, body="ok")) is None)
        am0 = build_autopilot_message(to=["lead@example.com"], subject="ZZ UAC Autopilot [10/11]", product="ZZ", text="x")
        bot_mid = am0["Message-ID"] or ""
        chk("thư autopilot mang Message-ID bot nhận diện được", is_bot_message_id(bot_mid)
            and bot_mid.startswith("<" + BOT_MSGID_PREFIX) and "ZZ" not in bot_mid, bot_mid)
        am1 = build_autopilot_message(to=["lead@example.com"], subject="x", product="ZZ", text="x")
        chk("mỗi thư bot một Message-ID riêng", am1["Message-ID"] != bot_mid)
        chk("thư thường KHÔNG tự đặt Message-ID bot", build_message(ns(body="x"))["Message-ID"] is None)
        chk("is_bot_message_id: id thường → không; id đọc lại từ sổ (thô / băm) → có",
            not is_bot_message_id("<CA+abc@mail.gmail.com>")
            and is_bot_message_id("<CA+abc@mail.gmail.com>", known=["<ca+abc@mail.gmail.com>"])
            and is_bot_message_id("<CA+abc@mail.gmail.com>",
                                  known=[__import__("hashlib").sha256(b"ca+abc@mail.gmail.com").hexdigest()]))
        plain = dict(thread_id="t4", references="", subject="Báo cáo ngày", to=["bot@example.com"])
        chk("trả lời thư báo cáo ngày của bot (tiêu đề không tag, In-Reply-To = Message-ID bot) → từ chối",
            refused(lambda: build_message(ns(subject=None, body="ok duyệt hết"),
                                          ReplyContext(message_id=bot_mid, **plain))))
        chk("References chứa Message-ID bot → từ chối", refused(lambda: build_message(
            ns(subject=None, body="tạm thời đừng tăng nữa"),
            ReplyContext(message_id="<nguoi@x>", **{**plain, "references": f"<a@x> {bot_mid}"}))))
        chk("thư gốc mang role=autopilot (Message-ID bị Gmail thay) → từ chối", refused(lambda: build_message(
            ns(subject=None, body="ok"), ReplyContext(message_id="<CA+z@mail.gmail.com>", origin_autopilot=True, **plain))))
        chk("trả lời thư người thường → gửi được", refused(lambda: build_message(
            ns(subject=None, body="ok"), ReplyContext(message_id="<CA+z@mail.gmail.com>", **plain))) is None)
        try:
            build_autopilot_message(to=["lead@example.com"], subject="Re: [UAC-XAC-NHAN] ZZ", product="ZZ",
                                    text="Máy hiểu: DUYỆT [1]", reply=ReplyContext(message_id=bot_mid, **plain))
            bot_reply_ok = True
        except SendRefused:
            bot_reply_ok = False
        chk("chính hộp thư bot trả lời trong luồng của nó (thư 'Máy hiểu') → được", bot_reply_ok)

        print("2) Văn bản thường → phải GỬI ĐƯỢC")
        for label, body in [
            ("Hoàn thành KPI", "Hoàn thành 80% KPI tuần này"), ("Đúng như dự báo", "Đúng như dự báo, CPI giảm"),
            ("Dừng campaign …", "Dừng campaign TikTok vì CPI cao"), ("Tiếp tục theo dõi", "Tiếp tục theo dõi thêm 3 ngày"),
            ("Kích hoạt lại …", "Kích hoạt lại thông báo đẩy"), ("DUYET giữa câu", f"Người duyệt trả lời DUYET {gid} để duyệt"),
            ("Veto tiếng Anh", "Veto power belongs to the board"), ("Hoàn tiền", "Hoàn tiền cho 3 đơn lỗi"),
        ] + [(f"dòng thường {b!r}", b) for b in (
            "Đúng", "Dừng", "Tiếp tục", "Hoàn", "Kích hoạt", "dừng", "Dừng.", "Đúng!", "Duyệt", "Đúng KPI", "Dừng ASA vì CPI cao",
            "Dừng UAC iOS", "Tiếp tục ROAS", "Dừng QQ", "Dừng hoàn toàn", "ĐÚNG HẠN", "HOÀN THÀNH 80% KPI",
            "DỪNG CAMPAIGN X", "TIẾP TỤC THEO DÕI", "KÍCH HOẠT NGÀY 0", "Đúng MỘT nửa vượt ngưỡng", "1. Đúng như kỳ vọng",
            # bộ đọc chung đọc ra DUNG HAN / DUNG CAMPAIGN (đích không phải mã → không tác dụng) → vẫn gửi được
            "Đúng hạn", "Dừng campaign", "Dừng **campaign**", "(Đúng hạn)", "(Dừng campaign)", "[Dừng]", "(Đúng)",
            "(Kích hoạt lại thông báo đẩy)", "Từ chối thẳng", "(Dừng QQ)")]:
            chk(label, refused(build(body=body)) is None)
        chk("HTML thường", refused(build(html="<h1>Báo cáo</h1><p>Hoàn tất</p><p>Đúng hạn</p>")) is None)
        chk("HTML bảng kết luận <td>Đúng</td><td>Dừng</td>", refused(build(html=(
            "<table><tr><th>Đề xuất</th><th>Kết quả</th><th>Kết luận</th></tr>"
            "<tr><td>Tăng ngân sách</td><td>Đúng</td><td>Tiếp tục</td></tr>"
            "<tr><td>Đổi creative</td><td>Sai</td><td>Dừng</td></tr></table>"))) is None)
        chk("HTML tiêu đề HOA có dấu", refused(build(html="<h2>ĐÚNG HẠN</h2><h3>DỪNG CAMPAIGN X</h3><p><b>Dừng</b> ASA vì CPI cao</p>")) is None)
        chk("HTML '<b>Dừng</b> ASA' (tên network đứng một mình = lệnh dừng) bị chặn",
            refused(build(html="<p><b>Dừng</b> ASA</p>")))
        chk("HTML nút chiến dịch 'Kích hoạt'", refused(build(html="<td><a href='https://example.com'>Kích hoạt</a></td>")) is None)

        print("2b) Không đọc được sổ sản phẩm → fail-closed")
        _CODES_OVERRIDE = set()
        for b in ("Dừng aa", "dung 4e", "tiep tuc aa x", "kichhoat aa x"):
            chk(f"sổ rỗng: {b!r} bị chặn", refused(build(body=b)))
        chk("sổ rỗng: 'Dừng campaign …' vẫn gửi được", refused(build(body="Dừng campaign TikTok vì CPI cao")) is None)
        chk("sổ rỗng: không dựng được thư autopilot", refused(lambda: build_autopilot_message(
            to=["a@example.com"], subject="x", product="ZZ", text="x")))
        _CODES_OVERRIDE = {"ZZ"}

        print(f"3) Chèn header → phải TỪ CHỐI; header {SENDER_HEADER} đúng")
        chk("tiêu đề có \\r\\nBcc:", refused(build(subject="Hi\r\nBcc: evil@example.com", body="x")))
        chk("tiêu đề có \\nDUYET", refused(build(subject=f"Hi\nDUYET {gid}", body="x")))
        chk("--from-name có xuống dòng", refused(build(from_name=f"A <a@example.com>\n{SENDER_HEADER}: fake", body="x")))
        chk("người nhận có \\r\\nCc:", refused(build(to=["a@example.com\r\nCc: b@example.com"], body="x")))
        bad = ReplyContext(thread_id="t", message_id="<a@x>\r\nBcc: e@example.com", references="", subject="Hi", to=["a@example.com"])
        chk("In-Reply-To có xuống dòng → từ chối tiếng Việt", refused(lambda: build_message(ns(subject=None, body="Ok"), bad)))
        bad = ReplyContext(thread_id="t", message_id="<a@x>", references="<r@x>\nBcc: e@example.com", subject="Hi", to=["a@example.com"])
        chk("References có xuống dòng → từ chối tiếng Việt", refused(lambda: build_message(ns(subject=None, body="Ok"), bad)))
        m = build_message(ns(body="Hoàn thành", product="ZZ\r\nX-Evil: 1"))
        vals = m.get_all(SENDER_HEADER) or []
        chk("mã sản phẩm bẩn bị làm sạch", vals == ["send_email.py; product=ZZX-Evil1"] and m.get("X-Evil") is None, repr(vals))
        m = build_message(ns(body="x", product="ZZ"))
        chk("header người gửi đúng 1 bản, có mã sản phẩm", m.get_all(SENDER_HEADER) == ["send_email.py; product=ZZ"], repr(m.get_all(SENDER_HEADER)))
        m = build_message(ns(body="x"))
        chk("header người gửi khi chưa biết sản phẩm", m.get_all(SENDER_HEADER) == ["send_email.py"], repr(m.get_all(SENDER_HEADER)))
        chk("header nằm trong thư thô", f"{SENDER_HEADER}: send_email.py".encode() in m.as_bytes())

        print("4) Ngoại lệ nội bộ của autopilot")
        body = f"Trả lời mỗi dòng một lệnh:\nDUYET {gid} <mã>\nTUCHOI {gid} <lý do>"
        try:
            am = build_autopilot_message(to=["lead@example.com"], subject="[UAC-DUYET] ZZ 05/11 — 1 đề xuất", product="ZZ", text=body)
            chk("build_autopilot_message cho phép lệnh + tiêu đề [UAC-DUYET]",
                am.get_all(SENDER_HEADER) == ["send_email.py; product=ZZ; role=autopilot"], repr(am.get_all(SENDER_HEADER)))
        except SendRefused as exc:
            chk("build_autopilot_message cho phép lệnh + tiêu đề [UAC-DUYET]", False, str(exc))
        chk("autopilot vẫn chặn chèn header", refused(lambda: build_autopilot_message(to=["a@example.com"], subject="x\r\nBcc: e@example.com", product="ZZ", text="x")))
        chk("autopilot đòi mã sản phẩm", refused(lambda: build_autopilot_message(to=["a@example.com"], subject="x", product="", text="x")))
        chk("args.allow_approval_grammar=True KHÔNG mở khoá", refused(lambda: build_message(ns(body=f"DUYET {gid}", allow_approval_grammar=True))))
        with contextlib.redirect_stderr(io.StringIO()):
            try:
                _build_parser().parse_args(["send", "--to", "a@example.com", "--subject", "s", "--body", "b", "--allow-approval-grammar"])
                no_flag = False
            except SystemExit as exc:
                no_flag = exc.code == 2
        chk("CLI không có cờ --allow-approval-grammar", no_flag)
        chk("send_built_message từ chối thư không dựng ở đây", refused(lambda: send_built_message(EmailMessage())))
        chk("autopilot đòi mã có trong sổ", refused(lambda: build_autopilot_message(to=["a@example.com"], subject="x", product="QQ", text="x")))
        dup = build_message(ns(body="x", product="ZZ"))
        dup[SENDER_HEADER] = sender_header_value("ZZ", autopilot=True)
        chk("send_built_message từ chối header người gửi lặp", refused(lambda: send_built_message(dup, account="bot-zz")))
        _MAILBOX_OVERRIDE = {}
        chk("autopilot: sản phẩm chưa khai hộp thư bot → từ chối", refused(lambda: send_built_message(am, account="bot-zz")))
        _MAILBOX_OVERRIDE = {"ZZ": "bot-zz"}
        chk("autopilot: token cá nhân (account=None) → từ chối", refused(lambda: send_built_message(am)))
        chk("autopilot: sai hộp thư → từ chối", refused(lambda: send_built_message(am, account="khac")))
        sent: list = []
        _api = lambda *a, **k: sent.append((a, k)) or {"id": "x"}
        ok = refused(lambda: send_built_message(am, account="bot-zz", thread_id="t9"))
        chk("autopilot: đúng hộp thư bot → gửi (Gmail giả, không kiểm luồng)",
            ok is None and len(sent) == 1 and sent[0][1]["body"].get("threadId") == "t9", repr((ok, sent)))
        _api = no_network
        try:
            send_built_message(build_message(ns(body="x")), account="hop-thu-khong-ton-tai-zz")
            mailbox_checked = False
        except SystemExit as exc:
            mailbox_checked = "hop-thu-khong-ton-tai-zz" in str(exc)
        chk("thư thường + hộp thư lạ → assert_mailbox_allowed chặn", mailbox_checked)
        _api = lambda *a, **k: {"messages": [{"payload": {"headers": [{"name": "Subject", "value": "[UAC-DUYET] ZZ"}]}}]}
        chk("thư thường gửi vào luồng [UAC-DUYET] qua send_built_message → từ chối",
            refused(lambda: send_built_message(build_message(ns(body="ok")), thread_id="t1")))
        _api = no_network

        print("5) Trả lời gửi thật: kiểm tiêu đề cả luồng (Gmail giả)")
        _api = lambda *a, **k: {"messages": [{"payload": {"headers": [{"name": "Subject", "value": "Re: [UAC-DUYET] ZZ 05/11"}]}}]}
        chk("luồng có [UAC-DUYET] → từ chối", refused(lambda: _assert_thread_not_approval("t1")))
        _api = lambda *a, **k: {"messages": [{"payload": {"headers": [{"name": "Subject", "value": "Hợp tác KOL"}]}}]}
        chk("luồng thường → cho qua", refused(lambda: _assert_thread_not_approval("t2")) is None)
        _api = lambda *a, **k: {"messages": [{"payload": {"headers": [{"name": "Subject", "value": "Re: [ASA-TIEPTUC] ZZ"}]}}]}
        chk("luồng [ASA-TIEPTUC] → từ chối", refused(lambda: _assert_thread_not_approval("t5")))
        _api = lambda *a, **k: {"messages": [{"payload": {"headers": [
            {"name": "Subject", "value": "ZZ UAC Autopilot [10/11]"},
            {"name": SENDER_HEADER, "value": "send_email.py; product=ZZ; role=autopilot"}]}}]}
        chk("luồng báo cáo ngày của bot (không tag, header role=autopilot) → từ chối",
            refused(lambda: _assert_thread_not_approval("t6")))
        _api = lambda *a, **k: {"messages": [{"payload": {"headers": [
            {"name": "Subject", "value": "Báo cáo"}, {"name": "Message-ID", "value": f"<{BOT_MSGID_PREFIX}x@y>"}]}}]}
        chk("luồng có Message-ID bot → từ chối", refused(lambda: _assert_thread_not_approval("t7")))
        _api = lambda *a, **k: {"messages": [{"payload": {"headers": [
            {"name": "Subject", "value": "Báo cáo tuần"}, {"name": SENDER_HEADER, "value": "send_email.py; product=ZZ"}]}}]}
        chk("luồng có thư người gửi qua script (không role=autopilot) → cho qua",
            refused(lambda: _assert_thread_not_approval("t8")) is None)
        calls_seen: list = []

        def fake_meta(method, path, **kw):
            calls_seen.append((path, kw.get("params")))
            if path == "profile":
                return {"emailAddress": "me@example.com"}
            return {"threadId": "t9", "payload": {"headers": [
                {"name": "Message-ID", "value": "<CA+q@mail.gmail.com>"}, {"name": "Subject", "value": "ZZ UAC Autopilot"},
                {"name": "From", "value": "Bot <bot@example.com>"},
                {"name": SENDER_HEADER, "value": "send_email.py; product=ZZ; role=autopilot"}]}}
        _api = fake_meta
        rc9 = fetch_reply_context("m9", False)
        chk("fetch_reply_context đọc header role=autopilot của thư gốc → origin_autopilot",
            rc9.origin_autopilot and SENDER_HEADER in (calls_seen[0][1] or {}).get("metadataHeaders", []), calls_seen)
        chk("reply --id vào thư bot → build_message từ chối", refused(lambda: build_message(ns(subject=None, body="ok"), rc9)))
        _api = no_network

        print("5b) Hộp thư bot autopilot qua cổng THẬT (_api + _access_token thật; OAuth/Gmail/sổ sản phẩm giả, không mạng)")
        _selftest_bot_mailbox(chk, ns, refused, real_api=saved[1])

        print("6) Đọc header xác thực thô")
        fake = {"payload": {"headers": [
            {"name": "Authentication-Results", "value": "mx.google.com; dkim=pass header.i=@example.com; spf=pass; dmarc=pass"},
            {"name": "ARC-Authentication-Results", "value": "i=1; mx.google.com; dkim=pass"},
            {"name": "authentication-results", "value": "second; dkim=fail"},
            {"name": "DKIM-Signature", "value": "v=1; a=rsa-sha256; c=relaxed/relaxed; d=Example.com; s=g1; bh=abc=; b=xyz"},
            {"name": "From", "value": "Lead <lead@example.com>"}, {"name": "Message-ID", "value": "<m2@example.com>"},
            {"name": "Subject", "value": "bỏ qua"},
        ]}}
        h = auth_headers(fake)
        chk("giữ mọi bản Authentication-Results", len(h["Authentication-Results"]) == 2, repr(h["Authentication-Results"]))
        chk("DKIM d= (bỏ qua bh=)", h["dkim_domains"] == ["example.com"], repr(h["dkim_domains"]))
        chk("không lấy header ngoài danh sách", "Subject" not in h and h["From"] == ["Lead <lead@example.com>"])
        raw = (b"From: Lead <lead@example.com>\r\nDKIM-Signature: v=1; a=rsa-sha256;\r\n\td=mail.example.org; s=s1;\r\n\tb=AAA\r\n"
               + SENDER_HEADER.encode() + b": send_email.py; product=ZZ\r\nIn-Reply-To: <m1@x>\r\nSubject: t\r\n\r\nbody\r\n")
        hr = auth_headers_from_raw(raw)
        chk("thư thô: DKIM gập dòng + header người gửi", hr["dkim_domains"] == ["mail.example.org"] and hr[SENDER_HEADER] == ["send_email.py; product=ZZ"],
            repr((hr["dkim_domains"], hr[SENDER_HEADER])))
    finally:
        _CODES_OVERRIDE, _api, _MAILBOX_OVERRIDE = saved[0], saved[1], saved[3]
        if saved[2] is not None:
            os.environ["PROJECT_CODE"] = saved[2]

    print("7) Dòng lệnh thật (dry-run, không mạng)")
    env = {k: v for k, v in os.environ.items() if k != "PROJECT_CODE"}
    env["PYTHONIOENCODING"] = "utf-8"
    base = [sys.executable, str(Path(__file__).resolve()), "send", "--to", "a@example.com", "--subject", "Test", "--dry-run"]
    r = subprocess.run(base + ["--body", f"> DUYET {gid} abc"], capture_output=True, text=True, encoding="utf-8", env=env, timeout=120)
    chk("CLI send '> DUYET' → exit 1 + thông báo tiếng Việt", r.returncode == 1 and "Từ chối gửi" in r.stderr, f"rc={r.returncode} {r.stderr[-200:]}")
    r = subprocess.run(base + ["--body", "Hoàn thành KPI"], capture_output=True, text=True, encoding="utf-8", env=env, timeout=120)
    chk("CLI send văn bản thường → dry-run OK", r.returncode == 0 and "[dry-run]" in r.stdout, f"rc={r.returncode} {r.stderr[-200:]}")
    rp = [sys.executable, str(Path(__file__).resolve()), "reply", "--in-reply-to", "<m1@x>", "--thread-id", "t1",
          "--orig-subject", "[UAC-DUYET] ZZ 05/11", "--to", "bot@example.com", "--body", "Ok", "--dry-run"]
    r = subprocess.run(rp, capture_output=True, text=True, encoding="utf-8", env=env, timeout=120)
    chk("CLI reply vào luồng [UAC-DUYET] → exit 1", r.returncode == 1 and "UAC-DUYET" in r.stderr, f"rc={r.returncode} {r.stderr[-200:]}")
    rp2 = [sys.executable, str(Path(__file__).resolve()), "reply", "--in-reply-to", f"<{BOT_MSGID_PREFIX}abc@{BOT_MSGID_DOMAIN}>",
           "--thread-id", "t1", "--orig-subject", "Báo cáo ngày", "--to", "bot@example.com", "--body", "ok duyệt hết",
           "--dry-run"]
    r = subprocess.run(rp2, capture_output=True, text=True, encoding="utf-8", env=env, timeout=120)
    chk("CLI reply trỏ Message-ID bot (câu tự nhiên) → exit 1", r.returncode == 1 and "bot autopilot" in r.stderr,
        f"rc={r.returncode} {r.stderr[-200:]}")
    probe = ("import importlib.util, sys\n"
             "spec = importlib.util.spec_from_file_location('se_probe', sys.argv[1])\n"
             "m = importlib.util.module_from_spec(spec); sys.modules['se_probe'] = m; spec.loader.exec_module(m)\n"
             "print('CODES', bool(m._registry_codes()))\n")
    with tempfile.TemporaryDirectory() as tmp:  # cwd ngoài repo, scripts/ không nằm trên sys.path
        r = subprocess.run([sys.executable, "-c", probe, str(Path(__file__).resolve())], capture_output=True, text=True,
                           encoding="utf-8", env=env, cwd=tmp, timeout=120)
    chk("nạp bằng đường dẫn từ ngoài scripts/ vẫn đọc được sổ sản phẩm", "CODES True" in r.stdout, f"rc={r.returncode} {r.stderr[-200:]}")

    failed = [label for ok, label in results if not ok]
    print(f"\nKết quả: {len(results) - len(failed)}/{len(results)} ca đạt" + (f" — HỎNG: {', '.join(failed)}" if failed else ""))
    return 1 if failed else 0


def main() -> None:
    global _ACCOUNT
    argv = sys.argv[1:]
    if argv[:1] == ["--selftest"]:
        raise SystemExit(selftest())
    ap = _build_parser()
    if argv and argv[0] not in COMMANDS and argv[0] not in ("-h", "--help"):
        argv = ["send"] + argv  # cách gọi cũ: send_email.py --to ... --subject ...
    args = ap.parse_args(argv)

    handlers = {
        "send": cmd_send,
        "draft": lambda a: cmd_send(a, as_draft=True),
        "search": cmd_search,
        "list": cmd_search,
        "read": cmd_read,
        "reply": cmd_reply,
        "labels": cmd_labels,
        "label": cmd_label,
    }
    if not args.cmd:
        ap.print_help()
        raise SystemExit(2)
    _ACCOUNT = args.account
    # kiểm TRƯỚC khi dựng thư/gọi Gmail, kể cả --dry-run; hộp thư CHỈ khai làm hộp bot autopilot: dòng lệnh không dùng
    # được ở MỌI lệnh con, kể cả đọc (bot_ok=False) — chỉ đường gọi trong chương trình của engine dùng hộp bot
    assert_mailbox_allowed(_ACCOUNT)
    handlers[args.cmd](args)


if __name__ == "__main__":
    main()
