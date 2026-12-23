"""commands — đọc lệnh trong email trả lời + xác minh người gửi + mã HMAC (network-agnostic, không import gì riêng ASA).

Ngữ pháp (đầu thư, mỗi dòng một lệnh, so khớp không dấu / không phân biệt hoa thường):
    DUYET <action_id> <mã>      TUCHOI <action_id> <lý do>     DUNG <MÃ|ALL> [GG|ASA]
    DUNG HOAN <MÃ> [GG|ASA]     TIEPTUC <MÃ> <mã>              KICHHOAT <MÃ> <mã>
    HOAN <test_id> <mã>         (chỉ mã test, đuôi 9000–9999 — dừng giữa chừng một test; HOAN mã thường không ở lõi)
    TEST <MÃ> <GG|ASA> <THỊ_TRƯỜNG> <chủ đề> [<x>%] [<n> ngày] [ADGROUP|CAMP] [chỉ search]
         [chữ: "a", "b"] [kw: "a", "b"] [media: <id>, <id>]          (SPEC v3.1 §D.2 Kênh 1 — yêu cầu test key content)
DUNG theo network: xem networks.py (từ thứ hai phải là tên network; "DUNG GG" = ALL GG; không network = MỌI network).
TEST: động từ nhận trên dòng đã fold như mọi động từ; THAM SỐ cắt từ DÒNG GỐC chưa fold (giữ hoa/thường + dấu, nháy
thẳng " lẫn nháy cong “ ”). Mã sản phẩm lạ → không phải lệnh. Thiếu network / thị trường / chủ đề, chữ lạ, ngoặc không
đóng → Command TEST có params["errors"] (máy trả thư hỏi lại, không đoán). <chủ đề> = tên content theme đã khai (chữ
thường) hoặc chuỗi trong ngoặc kép (= thuật ngữ nguyên văn); ASA với chủ đề CHƯA khai bắt buộc có kw: (engine ASA
xét sau khi đối chiếu nhãn chủ đề đã khai — testing.resolve_quoted_theme; lõi không xét).
Phần trích dẫn thư cũ bị bỏ trước khi đọc. Bộ quét dòng GIỐNG UAC (uac_autopilot.approvals): dòng không phải lệnh
(lời chào, câu thường) bị bỏ qua chứ KHÔNG kết thúc vùng lệnh; tiền tố danh sách/trích dẫn ("- ", "1. ", "> ", "**")
bị bóc trước khi đọc — để thư "Chào anh," rồi dòng "DUNG <MÃ>" dừng MỌI engine như nhau.
Tối đa `max_commands` lệnh KHÔNG phải lệnh dừng (thừa → chỉ lấy các lệnh đầu); DUNG / DUNG HOAN luôn được đọc,
không tính vào trần (một lệnh dừng không bao giờ bị rơi vì thư có nhiều lệnh duyệt).
Mã = 10 ký tự base32 từ HMAC(scope chuẩn tắc); scope gồm verb, action_id/product, expires_at.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import html as _html
import json
import re
import unicodedata
from dataclasses import dataclass, field
from datetime import datetime, timezone
from email.utils import parseaddr
from typing import Any, Optional

from .clock import parse_ts
from .networks import normalize_network, parse_stop_args

SENDER_HEADER = "X-eUp-Sender"  # agnostic-ok: tên header cố định cấp công ty (thư do bot dựng mang header này)
TOKEN_LEN = 10
TIER_RANK = {"NONE": 0, "LEADER": 1, "OWNER": 2}

_ID_RE = re.compile(r"^[A-Z]{1,6}-[A-Z0-9]{1,8}-\d{8}-\d{2,4}$")
# Mã test: cùng dạng _ID_RE, đuôi số trong dải dành riêng 9000–9999 (autopilot_core.testing.TEST_SEQ_MIN..MAX)
_TEST_ID_RE = re.compile(r"^[A-Z]{1,6}-[A-Z0-9]{2,8}-\d{8}-9\d{3}$")
_CODE_RE = re.compile(r"^[A-Z0-9]{1,8}$")
_TOKEN_RE = re.compile(r"^[A-Z2-7]{10}$")
_TRAIL = ".,;:!?)(*[]{}\"'`"
# Tiền tố dòng bị bóc trước khi đọc lệnh — cùng tập ký tự với send_email._LINE_PREFIX_RE / approvals._ARG_PREFIX.
_LINE_PREFIX = re.compile(r"^(?:[\s>|*•·#»›→⇒`\"'“”‘’_~\-‐‑‒–—―−]|\d{1,3}[.)])+")
_ZERO_WIDTH = {"​", "‌", "‍", "⁠", "﻿", "­", "᠎"}


@dataclass
class InboundMail:
    from_addr: str
    subject: str = ""
    text: str = ""
    html: str = ""
    headers: dict = field(default_factory=dict)
    message_id: str = ""
    # Authentication-Results TRÊN CÙNG (chuỗi), hoặc list các bản theo thứ tự từ trên xuống — chỉ bản đầu được xét.
    auth_results: Optional[Any] = None
    # Ràng buộc luồng cho câu trả lời ngôn ngữ tự nhiên (nl_intent.bind_thread). Mặc định rỗng = tương thích ngược:
    # thư dựng theo cách cũ vẫn đọc cú pháp cứng như trước, chỉ không qua được bước ràng buộc luồng.
    thread_id: str = ""
    in_reply_to: str = ""                 # header In-Reply-To thô (thường một Message-ID)
    references: str = ""                  # header References thô (chuỗi Message-ID cách nhau khoảng trắng)


@dataclass
class Command:
    verb: str
    args: list[str]
    raw: str
    network: Optional[str] = None      # DUNG / DUNG HOAN / TEST: "GG" | "ASA" | None (= mọi network)
    params: Optional[dict] = None      # TEST: tham số đã tách (khoá "errors" rỗng = đủ) — testing.request_from_params


# ----------------------------------------------------------------------------------------------- chuẩn hoá chữ


def clean_text(s: str) -> str:
    """NFKC (toàn-độ rộng → thường, NBSP → space) + bỏ ký tự ẩn/định dạng."""
    s = unicodedata.normalize("NFKC", s or "")
    return "".join(ch for ch in s if ch not in _ZERO_WIDTH and unicodedata.category(ch) != "Cf")


def fold(s: str) -> str:
    """Bỏ dấu tiếng Việt + viết hoa (đ → D). Không đổi số token tách theo khoảng trắng."""
    s = clean_text(s).replace("đ", "d").replace("Đ", "D")
    s = "".join(ch for ch in unicodedata.normalize("NFD", s) if unicodedata.category(ch) != "Mn")
    return unicodedata.normalize("NFC", s).upper()


# ----------------------------------------------------------------------------------------------- bỏ trích dẫn


_HTML_CUT = re.compile(r"<div[^>]*class=[\"'][^\"']*gmail_quote|<blockquote|<div[^>]*id=[\"']?(?:appendonsend|"
                       r"divRplyFwdMsg)|<hr[^>]*id=[\"']?stopSpelling", re.IGNORECASE)


def _html_to_text(h: str) -> str:
    m = _HTML_CUT.search(h)
    if m:
        h = h[:m.start()]
    h = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", "", h)
    h = re.sub(r"(?i)<br\s*/?>|</p>|</div>|</li>|</tr>", "\n", h)
    h = re.sub(r"<[^>]+>", "", h)
    return _html.unescape(h)


_START_ON = re.compile(r"^\s*(ON|VAO)\b")
_END_WROTE = re.compile(r"(WROTE|DA VIET)\s*:?\s*$")


def strip_quoted(text: str, html: str = "") -> str:
    """Phần người gửi tự viết: cắt ở dòng 'On … wrote:' / 'Vào … đã viết:' / '-----Original Message-----' /
    khối From:+Sent: kiểu Outlook / gạch dài; bỏ mọi dòng bắt đầu bằng '>'. Không có text → dùng html."""
    return split_quoted(text, html)[0]


def _html_quoted(h: str) -> str:
    m = _HTML_CUT.search(h or "")
    if not m:
        return ""
    q = h[m.start():]
    q = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", "", q)
    q = re.sub(r"(?i)<br\s*/?>|</p>|</div>|</li>|</tr>", "\n", q)
    return _html.unescape(re.sub(r"<[^>]+>", "", q))


_Q_ANCHOR_N = re.compile(r"^\s*\[(\d{1,2})\]")
_Q_ANCHOR_ID = re.compile(r"(?<![A-Z0-9-])([A-Z]{1,6}-[A-Z0-9]{1,8}-\d{8}-\d{2,4})(?![A-Z0-9-])")
_OWN_CMD_WORDS = {"DUNG", "DUYET", "TUCHOI", "TU", "HOAN", "TIEPTUC", "TIEP", "KICHHOAT", "KICH", "VETO", "TEST"}
_OWN_SEL = re.compile(r"\d|\[\s*\?\s*\]")


def _own_cmd(line: str) -> bool:
    """Dòng lệnh cú pháp cứng gõ kiểu HOA ("DUYET MA …", "TU CHOI …", "DỪNG MA") — giữ nguyên, không gắn mục."""
    ws = line.split()
    return bool(ws) and ws[0].isupper() and fold(ws[0]).strip("*`'\"") in _OWN_CMD_WORDS


def anchor_interleaved(head: list[str]) -> list[str]:
    """Phần tự viết (bỏ dòng '>'). Thư trả lời XEN KẼ — có chữ mới nằm GIỮA các dòng trích dẫn ("> [1] …" / "ok" /
    "> [2] …"): mỗi khối chữ mới đứng sau trích dẫn được gắn với mục ngay phía trên nó — "[n] " (số mục của thư bot)
    hoặc mã hành động GA-/AS- — để nl_rules đọc đúng mục; không gắn được → "[?] " (nl_rules: mơ hồ, hỏi lại). KHÔNG BAO
    GIỜ để một chữ "ok" viết dưới mục [1] thành DUYỆT mọi mục (NL-SAFETY-7). Khối có dòng lệnh cú pháp cứng / đã có số /
    mã → giữ nguyên (người viết đã chỉ rõ). Thư không xen kẽ → y như cũ (chỉ bỏ dòng '>')."""
    is_q = [x.lstrip().startswith(">") for x in head]
    q_idx = [k for k, q in enumerate(is_q) if q]
    if not q_idx or not any(not is_q[k] and head[k].strip() for k in range(q_idx[0], q_idx[-1])):
        return [x for x, q in zip(head, is_q) if not q]
    out: list[str] = []
    k = 0
    while k < len(head):
        if is_q[k]:
            k += 1
            continue
        j = k
        while j < len(head) and not is_q[j]:
            j += 1
        block = head[k:j]
        if k > q_idx[0] and any(x.strip() for x in block) and not any(
                _own_cmd(x) or _OWN_SEL.search(x) for x in block):
            anchor = None
            m = k - 1
            while m >= 0 and is_q[m] and anchor is None:      # khối trích dẫn NGAY phía trên, dòng gần nhất trước
                body = re.sub(r"^(?:\s*>)+\s?", "", head[m])
                mn = _Q_ANCHOR_N.match(body)
                mi = _Q_ANCHOR_ID.search(body.upper())
                anchor = f"[{mn.group(1)}]" if mn else (mi.group(1) if mi else None)
                m -= 1
            first = next(i for i, x in enumerate(block) if x.strip())
            block = list(block)
            block[first] = f"{anchor or '[?]'} {block[first].strip()}"
        out.extend(block)
        k = j
    return out


def split_quoted(text: str, html: str = "") -> tuple[str, str]:
    """(phần người gửi tự viết, phần TRÍCH DẪN thư cũ). Cùng cách cắt với strip_quoted; phần trích dẫn = từ dòng cắt
    trở xuống + mọi dòng '>' (đã bóc '>'). Phần trích dẫn CHỈ dùng để suy đích (nl_intent.infer_target: mã hành động
    GA-/AS-) — không bao giờ đọc lệnh, mã duyệt hay đưa vào LLM từ đó."""
    src = text if (text or "").strip() else _html_to_text(html or "")
    if not (text or "").strip() and html:
        extra_quoted = _html_quoted(html)
    else:
        extra_quoted = ""
    lines = clean_text(src).replace("\r\n", "\n").replace("\r", "\n").split("\n")
    folded = [fold(x) for x in lines]
    cut = len(lines)
    for i, f in enumerate(folded):
        s = f.strip()
        if _START_ON.match(s) and any(_END_WROTE.search(folded[j].strip()) for j in range(i, min(i + 3, len(lines)))):
            cut = i
            break
        if re.match(r"^-{2,}\s*ORIGINAL MESSAGE\s*-{2,}", s) or re.match(r"^_{10,}$", s):
            cut = i
            break
        if re.match(r"^(FROM|TU)\s*:", s) and any(re.match(r"^(SENT|DATE|TO|SUBJECT|GUI LUC|DEN|CHU DE)\s*:",
                                                           folded[j].strip()) for j in range(i + 1, min(i + 5, len(lines)))):
            cut = i
            break
    kept = anchor_interleaved(lines[:cut])
    quoted = [re.sub(r"^(?:\s*>)+\s?", "", x) for x in lines[:cut] if x.lstrip().startswith(">")] + \
        [re.sub(r"^(?:\s*>)+\s?", "", x) for x in lines[cut:]]
    q = "\n".join(quoted).strip()
    if extra_quoted.strip():
        q = (q + "\n" + clean_text(extra_quoted)).strip()
    return "\n".join(kept).strip(), q


# ----------------------------------------------------------------------------------------------- đọc lệnh


_MULTI = {("DUNG", "HOAN"): "DUNG HOAN", ("TIEP", "TUC"): "TIEPTUC", ("KICH", "HOAT"): "KICHHOAT",
          ("TU", "CHOI"): "TUCHOI"}
_SINGLE = {"DUYET", "TUCHOI", "DUNG", "TIEPTUC", "KICHHOAT", "TEST", "HOAN"}


def _arg(tok: str) -> str:
    return tok.strip(_TRAIL)


# ----------------------------------------------------------------------------------------------- TEST (§D.2 Kênh 1)
_QUOTE_CHARS = "\"“”„«»"
# một token: chuỗi trong ngoặc (thẳng / cong, mở “ đóng ” hoặc " … ") · dấu phẩy · từ không chứa khoảng trắng/phẩy/ngoặc
_TEST_TOK = re.compile(r"[“\"„«]([^“”\"„«»]*)[”\"“»]|,|[^\s,“”\"„«»]+")
_MARKET_RE = re.compile(r"^[A-Z][A-Z0-9]{1,5}$")
_THEME_NAME_RE = re.compile(r"^[a-z][a-z_]{1,15}$")
_PCT_TOK = re.compile(r"^(\d{1,3}(?:[.,]\d+)?)%$")
_NUM_TOK = re.compile(r"^\d{1,3}(?:[.,]\d+)?$")
_DAYS_TOK = re.compile(r"^(\d{1,3})(NGAY|DAYS?|D)$")
_DAY_UNITS = {"NGAY": 1, "DAY": 1, "DAYS": 1, "TUAN": 7, "WEEK": 7, "WEEKS": 7}
_LIST_LABELS = {"CHU": "terms", "KW": "seed_keywords", "MEDIA": "media"}
_LABEL_VI = {"CHU": "chữ:", "KW": "kw:", "MEDIA": "media:"}


def _parse_test(rest: str, clean: str, known_codes: Optional[set[str]]) -> Optional[Command]:
    """TEST <MÃ> <GG|ASA> <THỊ_TRƯỜNG> <chủ đề> [tuỳ chọn…] — tham số cắt từ dòng GỐC (chưa fold). None = không phải
    lệnh (mã sản phẩm lạ / thiếu). Lỗi cú pháp khác → Command có params["errors"] để engine hỏi lại."""
    toks: list[tuple[str, str]] = []
    n_quoted = 0
    for m in _TEST_TOK.finditer(rest):
        if m.group(1) is not None:
            toks.append(("q", m.group(1)))
            n_quoted += 1
        elif m.group(0) == ",":
            toks.append(("c", ","))
        else:
            toks.append(("w", m.group(0)))
    if not toks or toks[0][0] != "w":
        return None
    code_raw = _arg(toks[0][1])
    code = fold(code_raw)
    if not _CODE_RE.match(code) or code == "ALL":
        return None
    if known_codes is not None:
        if code not in known_codes:
            return None
    elif not re.fullmatch(r"[A-Z0-9]{1,8}", code_raw):       # không có sổ mã: chỉ nhận mã viết HOA (tránh câu "Test thử…")
        return None
    p: dict[str, Any] = {"product": code, "network": None, "market": None, "theme": None, "theme_quoted": None,
                         "terms": {}, "seed_keywords": [], "share_pct": None, "days": None, "split_pref": None,
                         "network_scope": "all", "media": [], "errors": []}
    errs: list[str] = p["errors"]

    def done() -> Command:
        args = [code] + ([p["network"] or "", p["market"] or "", p["theme"] or p["theme_quoted"] or ""]
                         if p["network"] else [])
        return Command(verb="TEST", args=args, raw=clean, network=p["network"], params=p)
    if sum(rest.count(ch) for ch in _QUOTE_CHARS) != 2 * n_quoted:
        errs.append("thiếu dấu đóng ngoặc kép")
    net = normalize_network(_arg(toks[1][1])) if len(toks) > 1 and toks[1][0] == "w" else None
    if net is None:
        errs.append("thiếu network (GG hoặc ASA) — máy không đoán; gửi lại: TEST <MÃ> <GG|ASA> <THỊ_TRƯỜNG> <chủ đề> …")
        return done()
    p["network"] = net
    mk = fold(_arg(toks[2][1])) if len(toks) > 2 and toks[2][0] == "w" else ""
    if not _MARKET_RE.match(mk) or _PCT_TOK.match(mk) or mk in ("ADGROUP", "CAMP"):
        errs.append("thiếu thị trường (mã thị trường của ô trong control) — máy không đoán")
        return done()
    p["market"] = mk
    th = toks[3] if len(toks) > 3 else None
    if th is not None and th[0] == "q" and th[1].strip():
        p["theme_quoted"] = th[1].strip()
    elif th is not None and th[0] == "w" and _THEME_NAME_RE.match(_arg(th[1]).lower()) \
            and fold(_arg(th[1])).rstrip(":") not in (*_LIST_LABELS, "ADGROUP", "CAMP", "CAMPAIGN", "CHI", "AD"):
        p["theme"] = _arg(th[1]).lower()
    else:
        errs.append("thiếu chủ đề (tên chủ đề đã khai, hoặc thuật ngữ trong ngoặc kép)")
        return done()
    extra_terms: list[str] = []
    i, seen = 4, set()

    def once(key: str) -> bool:
        if key in seen:
            errs.append(f"tham số {key} lặp lại")
            return False
        seen.add(key)
        return True
    while i < len(toks):
        kind, v = toks[i]
        if kind == "c":
            i += 1
            continue
        if kind == "q":
            errs.append(f"chuỗi “{v}” thừa — thuật ngữ thêm đặt sau chữ:, keyword sau kw:")
            i += 1
            continue
        vf = fold(v)
        base = vf.rstrip(":")
        nxt = fold(toks[i + 1][1]).rstrip(":") if i + 1 < len(toks) and toks[i + 1][0] == "w" else ""
        mp = _PCT_TOK.match(v)
        if mp or (_NUM_TOK.match(v) and nxt == "%"):
            if once("phần trăm"):
                p["share_pct"] = float((mp.group(1) if mp else v).replace(",", "."))
            i += 1 if mp else 2
            continue
        md = _DAYS_TOK.match(vf)
        if md or (re.fullmatch(r"\d{1,3}", v) and nxt in _DAY_UNITS):
            if once("số ngày"):
                p["days"] = int(md.group(1)) if md else int(v) * _DAY_UNITS[nxt]
            i += 1 if md else 2
            continue
        if base in ("ADGROUP", "CAMP", "CAMPAIGN") or (base == "AD" and nxt == "GROUP"):
            if once("cách tách"):
                p["split_pref"] = "CAMP" if base in ("CAMP", "CAMPAIGN") else "ADGROUP"
            i += 2 if base == "AD" else 1
            continue
        if base == "CHI" and nxt == "SEARCH":
            p["network_scope"] = "search_play"
            i += 2
            continue
        if base in _LIST_LABELS:
            key = _LIST_LABELS[base]
            i += 1
            if i < len(toks) and toks[i] == ("w", ":"):
                i += 1
            items: list[str] = []
            want_item = True
            while i < len(toks):
                k2, v2 = toks[i]
                if k2 == "c":
                    want_item = True
                    i += 1
                    continue
                if not want_item:
                    break
                if k2 == "q":
                    if v2.strip():
                        items.append(v2.strip())
                elif key == "media":
                    items.append(v2.strip(_TRAIL))
                else:
                    errs.append(f"{_LABEL_VI[base]} phải là chuỗi trong ngoặc kép (“{v2}”)")
                want_item = False
                i += 1
            if not items:
                errs.append(f"{_LABEL_VI[base]} không có mục nào")
            elif once(_LABEL_VI[base]):
                if key == "terms":
                    extra_terms = items
                else:
                    p[key] = list(dict.fromkeys(items))
            continue
        errs.append(f"không hiểu “{v}”")
        i += 1
    if p["share_pct"] is not None and not 0 < p["share_pct"] <= 100:
        errs.append("phần trăm phải trong (0; 100]")
    if p["days"] is not None and not 1 <= p["days"] <= 365:
        errs.append("số ngày phải trong 1–365")
    base_terms = [p["theme_quoted"]] if p["theme_quoted"] else []
    allt = list(dict.fromkeys(base_terms + extra_terms))
    if allt:
        p["terms"] = {"*": allt}
    # testing F7 (vòng chốt): luật "ASA: chủ đề chưa khai cần kw:" KHÔNG xét ở đây — lõi không biết content theme đã khai
    # của sản phẩm, nên "<nhãn đã khai>" trong ngoặc kép bị coi là chưa khai. Engine ASA xét sau resolve_quoted_theme
    # (testing_asa.handle_command), cùng luật parse_test_text của câu tự nhiên.
    return done()


def _parse_line(line: str, known_codes: Optional[set[str]] = None) -> Optional[Command]:
    clean = _LINE_PREFIX.sub("", clean_text(line)).strip()
    if not clean:
        return None
    raw_toks = clean.split()
    toks = [fold(t) for t in raw_toks]
    if not toks:
        return None
    toks[0] = _arg(toks[0])
    verb, k = None, 0
    if len(toks) >= 2 and (toks[0], _arg(toks[1])) in _MULTI:
        verb, k = _MULTI[(toks[0], _arg(toks[1]))], 2
    elif toks[0] in _SINGLE:
        verb, k = toks[0], 1
    if verb is None:
        return None
    if verb == "TEST":
        head = re.match(r"\S+", clean)
        return _parse_test(clean[head.end():] if head else "", clean, known_codes)
    rest = [_arg(t) for t in toks[k:]]
    if verb == "HOAN":                                   # chỉ mã test (dừng giữa chừng); HOAN mã thường: engine riêng
        ok = len(rest) == 2 and bool(_TEST_ID_RE.match(rest[0])) and bool(_TOKEN_RE.match(rest[1]))
        return Command(verb=verb, args=list(rest), raw=clean) if ok else None
    if verb == "DUYET":
        ok = len(rest) == 2 and _ID_RE.match(rest[0]) and _TOKEN_RE.match(rest[1])
        args = rest
    elif verb == "TUCHOI":
        ok = len(rest) >= 1 and bool(_ID_RE.match(rest[0]))
        reason = " ".join(raw_toks[k + 1:]).strip()
        args = [rest[0]] + ([reason] if reason else []) if rest else []
    elif verb in ("DUNG", "DUNG HOAN"):
        parsed = parse_stop_args(rest, known_codes=known_codes,
                                 allow_all=(verb == "DUNG"))          # DUNG HOAN chỉ cho một sản phẩm
        ok = parsed is not None
        args = [parsed[0]] if parsed else rest
        if ok:
            return Command(verb=verb, args=list(args), raw=clean, network=parsed[1])
    else:                                                # TIEPTUC / KICHHOAT
        ok = (len(rest) == 2 and bool(_CODE_RE.match(rest[0])) and rest[0] != "ALL"
              and bool(_TOKEN_RE.match(rest[1])))
        args = rest
    return Command(verb=verb, args=list(args), raw=clean) if ok else None


def parse_commands(text: str, *, max_commands: int = 5, known_codes: Optional[Any] = None) -> list[Command]:
    """Mỗi dòng một lệnh; dòng không phải lệnh bị bỏ qua (không kết thúc vùng lệnh). `known_codes`: mã sản phẩm trong
    sổ — tên network trùng một mã thật thì là MÃ (networks.parse_stop_args). DUNG/DUNG HOAN không tính vào trần."""
    codes = {str(c).upper() for c in known_codes} if known_codes else None
    out: list[Command] = []
    others = 0
    for line in clean_text(text or "").replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        if not line.strip():
            continue
        cmd = _parse_line(line, codes)
        if cmd is None:                                  # câu thường / lời chào: bỏ qua, đọc tiếp
            continue
        if cmd.verb not in ("DUNG", "DUNG HOAN"):
            if others >= max_commands:
                continue                                 # quá trần: bỏ lệnh thường, vẫn đọc lệnh dừng phía sau
            others += 1
        out.append(cmd)
    return out


# ----------------------------------------------------------------------------------------------- mã HMAC


def _scope_bytes(scope: dict) -> bytes:
    def norm(v: Any) -> Any:
        if hasattr(v, "value") and not isinstance(v, (str, int, float)):
            v = v.value
        if isinstance(v, datetime):
            return v.astimezone(timezone.utc).isoformat()
        if isinstance(v, dict):
            return {str(k): norm(x) for k, x in v.items()}
        if isinstance(v, (list, tuple)):
            return [norm(x) for x in v]
        return v if isinstance(v, (int, float, bool)) or v is None else str(v)
    return json.dumps(norm(dict(scope)), sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def issue_token(scope: dict, key: bytes) -> str:
    if not key:
        raise ValueError("thiếu khoá HMAC duyệt")
    digest = hmac.new(key, _scope_bytes(scope), hashlib.sha256).digest()
    return base64.b32encode(digest).decode("ascii")[:TOKEN_LEN]


def verify_token(token: str, scope: dict, key: bytes, *, now: Optional[datetime] = None) -> bool:
    """Đúng mã + đúng scope + chưa hết hạn (scope["expires_at"], nếu có; thiếu now → giờ hiện tại UTC)."""
    if not key or not token or not isinstance(scope, dict):
        return False
    tok = fold(str(token)).strip()
    if not _TOKEN_RE.match(tok):
        return False
    if "expires_at" in scope:
        exp = parse_ts(scope["expires_at"])
        cur = now or datetime.now(timezone.utc)
        if exp is None or cur >= exp:
            return False
    return hmac.compare_digest(tok, issue_token(scope, key))


# ----------------------------------------------------------------------------------------------- người gửi


def _header(headers: dict, name: str) -> Optional[str]:
    """Giá trị header `name` (không phân biệt hoa/thường). Header lặp (list/tuple, thứ tự từ TRÊN xuống) → CHỈ bản đầu."""
    for k, v in (headers or {}).items():
        if str(k).strip().lower() == name.lower():
            if isinstance(v, (list, tuple)):
                return str(v[0]) if v else ""
            return v if isinstance(v, str) else str(v)
    return None


def _domain_of(value: str) -> str:
    """Domain trong một giá trị thuộc tính: `@d` / `local@d` / `d` / `"local"@d` → d (chữ thường, bỏ dấu chấm cuối)."""
    v = str(value or "").strip()
    if len(v) >= 2 and v[0] == v[-1] == '"' and "@" not in v[1:-1]:
        v = v[1:-1]
    if "@" in v:
        v = v.rsplit("@", 1)[1]
    return v.strip().lower().rstrip(".")


def _aligned(d: str, from_dom: str) -> bool:
    """Căn chỉnh kiểu DMARC 'relaxed': trùng domain hoặc một bên là subdomain của bên kia. Bên ngắn hơn phải có ≥ 2 nhãn
    (một đuôi trần như `net` không bao giờ căn chỉnh với `<x>.net`)."""
    d, f = _domain_of(d), str(from_dom or "").strip().lower().rstrip(".")
    if not d or not f or "." not in d or "." not in f:
        return False
    return d == f or f.endswith("." + d) or d.endswith("." + f)


# --- Authentication-Results (RFC 8601) ---------------------------------------------------------------------------
# Đọc theo ngữ pháp, KHÔNG tách thô bằng ';': chú thích (…) bị bỏ, chuỗi trong ngoặc kép là MỘT giá trị — để phần do
# kẻ gửi điều khiển (phần local của địa chỉ phong bì, HELO, lời chú thích của máy chủ) không mọc thêm một
# "dkim=pass header.d=<domain công ty>" giả. Cú pháp lệch (ngoặc lệch, ngoặc kép chưa đóng, đoạn không phải
# method=result, thuộc tính không phải key=value) = CẢ header không tin được → không chứng thực.
_AR_KEYWORD = re.compile(r"^[a-z0-9](?:[a-z0-9_-]*[a-z0-9])?$")
_AR_PROP = re.compile(r"^[a-z0-9][a-z0-9_.-]*$")
_AR_FAIL = "fail"


@dataclass
class AuthResult:
    method: str                                        # dkim · spf · dmarc · arc … (chữ thường, bỏ /phiên bản)
    result: str                                        # pass · fail · none · neutral · softfail … (chữ thường)
    props: dict = field(default_factory=dict)          # "header.d" → [giá trị…] (khoá chữ thường, giá trị nguyên văn)

    def values(self, *keys: str) -> list[str]:
        return [v for k in keys for v in self.props.get(k, [])]


def _strip_comments(s: str) -> Optional[str]:
    """Bỏ chú thích (…) lồng nhau (RFC 5322 CFWS) — thay bằng một khoảng trắng; ngoặc kép TRONG chú thích là chữ thường,
    ngoặc tròn TRONG chuỗi ngoặc kép là chữ thường; `\\x` là ký tự thoát ở cả hai. Ngoặc lệch / chưa đóng → None."""
    out: list[str] = []
    depth, quoted, i, n = 0, False, 0, len(s)
    while i < n:
        ch = s[i]
        if ch == "\\" and (quoted or depth):
            if i + 1 >= n:
                return None
            if quoted:
                out.append(s[i:i + 2])
            i += 2
            continue
        if quoted:
            out.append(ch)
            if ch == '"':
                quoted = False
        elif depth:
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if not depth:
                    out.append(" ")
        elif ch == "(":
            depth = 1
        elif ch == ")":
            return None
        else:
            out.append(ch)
            if ch == '"':
                quoted = True
        i += 1
    return None if (depth or quoted) else "".join(out)


def _split_unquoted(s: str, sep: str) -> list[str]:
    """Tách theo `sep` NGOÀI chuỗi ngoặc kép (chú thích đã bỏ trước)."""
    parts, buf, quoted, i = [], [], False, 0
    while i < len(s):
        ch = s[i]
        if quoted and ch == "\\" and i + 1 < len(s):
            buf.append(s[i:i + 2])
            i += 2
            continue
        if ch == '"':
            quoted = not quoted
        if ch == sep and not quoted:
            parts.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
        i += 1
    parts.append("".join(buf))
    return parts


def _ar_tokens(seg: str) -> list[tuple[str, bool]]:
    """(chữ, có khoảng trắng đứng trước). '=' là token riêng; chuỗi ngoặc kép nằm nguyên trong chữ chứa nó."""
    toks: list[tuple[str, bool]] = []
    buf, buf_gap, gap, quoted, i = "", True, True, False, 0
    while i < len(seg):
        ch = seg[i]
        if quoted:
            buf += ch
            if ch == "\\" and i + 1 < len(seg):
                buf += seg[i + 1]
                i += 2
                continue
            if ch == '"':
                quoted = False
        elif ch.isspace():
            if buf:
                toks.append((buf, buf_gap))
                buf = ""
            gap = True
        elif ch == "=":
            if buf:
                toks.append((buf, buf_gap))
                buf = ""
            toks.append(("=", gap))
            gap = False
        else:
            if not buf:
                buf_gap, gap = gap, False
            buf += ch
            if ch == '"':
                quoted = True
        i += 1
    if buf:
        toks.append((buf, buf_gap))
    return toks


def _parse_resinfo(seg: str) -> Optional[AuthResult]:
    """`method[/ver] = result [reason=…] [ptype.prop=value …]` → AuthResult; sai dạng → None."""
    t = _ar_tokens(seg)
    if len(t) < 3 or t[0][0] == "=" or t[1][0] != "=" or t[2][0] == "=":
        return None
    method = t[0][0].lower().split("/", 1)[0].strip()
    result = t[2][0].lower()
    if not _AR_KEYWORD.match(method) or not _AR_KEYWORD.match(result):
        return None
    props: dict[str, list[str]] = {}
    i = 3
    while i < len(t):
        if i + 2 >= len(t) or not t[i][1] or t[i][0] == "=" or t[i + 1][0] != "=" or t[i + 2][0] == "=":
            return None
        key = t[i][0].lower()
        if not _AR_PROP.match(key):
            return None
        val = t[i + 2][0]
        i += 3
        while i < len(t) and not t[i][1]:            # giá trị dính liền (vd local-part có '=') → cùng một giá trị
            val += t[i][0]
            i += 1
        props.setdefault(key, []).append(val)
    return AuthResult(method=method, result=result, props=props)


def parse_auth_results(value: Any) -> Optional[tuple[str, list[AuthResult]]]:
    """Một header Authentication-Results → (authserv-id, [AuthResult…]); không đọc được / sai cú pháp → None."""
    if not isinstance(value, str) or not value.strip():
        return None
    body = _strip_comments(value)
    if body is None:
        return None
    segs = _split_unquoted(body, ";")
    head = segs[0].split()
    if not head or len(head) > 2 or "=" in segs[0] or '"' in head[0] or (len(head) == 2 and not head[1].isdigit()):
        return None
    out: list[AuthResult] = []
    rest = [s for s in segs[1:] if s.strip()]
    if [s.strip().lower() for s in rest] == ["none"]:
        return head[0].lower(), out                  # "authserv-id; none" = máy chủ không xét gì
    for s in rest:
        r = _parse_resinfo(s)
        if r is None:
            return None
        out.append(r)
    return head[0].lower(), out


def _top_auth_results(auth: Any) -> Optional[str]:
    """CHỈ header Authentication-Results trên cùng (do máy chủ nhận của hộp thư thêm). Nhận chuỗi, hoặc list/tuple các bản
    theo thứ tự từ trên xuống — bản phía dưới có thể do người gửi tự chèn, không bao giờ được xét."""
    if isinstance(auth, (list, tuple)):
        auth = next((a for a in auth if isinstance(a, str) and a.strip()), None)
    return auth if isinstance(auth, str) and auth.strip() else None


def auth_check(auth: Any, from_dom: str = "") -> tuple[bool, str]:
    """(đạt, lý do) — header Authentication-Results trên cùng chứng minh thư đến từ domain From (`from_dom`):
      • đọc theo ngữ pháp RFC 8601 (parse_auth_results); sai cú pháp → từ chối;
      • mọi kết quả `fail` tường minh cho domain người gửi → từ chối: dmarc=fail (DMARC luôn xét domain From),
        dkim=fail có header.d/header.i căn chỉnh, spf=fail có smtp.mailfrom căn chỉnh;
      • hơn một kết quả dmarc, hoặc dmarc mang header.from khác domain From → từ chối (header bị chèn / nhiều From);
      • đạt khi: dmarc=pass CÓ header.from căn chỉnh, hoặc dkim=pass với header.d/header.i (có ít nhất một, mọi cái
        có mặt đều căn chỉnh). spf=pass đứng riêng KHÔNG đủ (SPF xét domain phong bì, kẻ ngoài pass SPF cho domain họ)."""
    top = _top_auth_results(auth)
    if not top or not from_dom:
        return False, "thiếu header Authentication-Results"
    parsed = parse_auth_results(top)
    if parsed is None:
        return False, "header Authentication-Results sai cú pháp (có thể bị chèn) — không tin"
    _authserv, res = parsed
    dmarcs = [r for r in res if r.method == "dmarc"]
    if len(dmarcs) > 1:
        return False, f"header Authentication-Results có {len(dmarcs)} kết quả dmarc — không tin"
    for r in dmarcs:
        hfs = r.values("header.from")
        if any(not _aligned(x, from_dom) for x in hfs):
            return False, "dmarc xét một domain From khác người gửi — không tin"
    for r in res:
        if r.result != _AR_FAIL:
            continue
        if r.method == "dmarc":
            return False, "dmarc=fail cho domain người gửi"
        if r.method == "dkim" and any(_aligned(x, from_dom) for x in r.values("header.d", "header.i")):
            return False, "dkim=fail cho domain người gửi"
        if r.method == "spf" and any(_aligned(x, from_dom) for x in r.values("smtp.mailfrom")):
            return False, "spf=fail cho domain người gửi"
    for r in res:
        if r.result != "pass":
            continue
        if r.method == "dmarc":
            hfs = r.values("header.from")
            if hfs and all(_aligned(x, from_dom) for x in hfs):
                return True, "dmarc=pass căn chỉnh domain người gửi"
        elif r.method == "dkim":
            ds = r.values("header.d", "header.i")
            if ds and all(_aligned(x, from_dom) for x in ds):
                return True, "dkim=pass căn chỉnh domain người gửi"
    return False, "không có dmarc=pass hoặc dkim=pass căn chỉnh domain người gửi"


def _auth_ok(auth: Any, from_dom: str = "") -> bool:
    """Tương thích ngược: auth_check(...)[0]."""
    return auth_check(auth, from_dom)[0]


def verify_sender(mail: InboundMail, approvers: dict, *, domains: list[str], need_tier: Optional[str],
                  product: Optional[str], bot_mailbox: Optional[str]) -> tuple[bool, Optional[str], str]:
    """(hợp lệ, handle, lý do). need_tier None = lệnh DUNG: chỉ cần thư thật từ domain công ty.
    `approvers` = nội dung approvers.json ({"approvers": {handle: {emails, tier, products}}}) hoặc chính mapping đó."""
    addr = parseaddr(mail.from_addr or "")[1].strip().lower()
    if not addr or "@" not in addr:
        return False, None, "không đọc được địa chỉ người gửi"
    if _header(mail.headers, SENDER_HEADER) is not None:
        return False, None, f"thư mang header {SENDER_HEADER} (thư do máy dựng) — bỏ qua"
    if bot_mailbox and addr == parseaddr(bot_mailbox)[1].strip().lower():
        return False, None, "thư gửi từ chính hộp thư bot — bỏ qua"
    auth = mail.auth_results if mail.auth_results is not None else _header(mail.headers, "Authentication-Results")
    auth_ok, auth_why = auth_check(auth, addr.rsplit("@", 1)[1])
    if not auth_ok:
        return False, None, f"{auth_why} — không xác minh được người gửi"
    allowed = {str(d).strip().lower().lstrip("@") for d in (domains or []) if str(d).strip()}
    dom = addr.rsplit("@", 1)[1]
    if not allowed:
        return False, None, "chưa khai domain công ty — từ chối"
    if dom not in allowed:
        return False, None, f"domain {dom} không thuộc domain công ty"
    table = approvers.get("approvers") if isinstance(approvers, dict) and isinstance(approvers.get("approvers"), dict) \
        else (approvers if isinstance(approvers, dict) else {})
    handle, info = None, None
    for h, v in table.items():
        if not isinstance(v, dict):
            continue
        emails = {str(e).strip().lower() for e in (v.get("emails") or [])}
        if addr in emails:
            handle, info = h, v
            break
    if need_tier is None:
        return True, handle, "thư từ domain công ty (lệnh dừng không cần bậc duyệt)"
    if handle is None:
        return False, None, "người gửi không có trong danh sách người duyệt"
    prods = {str(p).strip().upper() for p in (info.get("products") or [])}
    if product and "ALL" not in prods and str(product).upper() not in prods:
        return False, handle, f"{handle} không được duyệt cho sản phẩm này"
    need = str(getattr(need_tier, "value", need_tier)).upper()
    have = str(info.get("tier") or "NONE").upper()
    if TIER_RANK.get(have, 0) < TIER_RANK.get(need, 99):
        return False, handle, f"{handle} bậc {have} chưa đủ (cần {need})"
    return True, handle, f"{handle} bậc {have} hợp lệ"
