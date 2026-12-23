#!/usr/bin/env python3
"""nl_rules — bộ luật cụm từ TẤT ĐỊNH hiểu câu trả lời thư Autopilot (DESIGN v5 N-b bước 2). Không mạng, không LLM.

Tiếng Việt có dấu / không dấu + tiếng Anh, sai chính tả nhẹ (lặp chữ "okkk", lệch một chữ "duyt"). nl_intent.interpret
gọi `read()` SAU bộ lọc DỪNG (stop_prepass — DỪNG HARD đã xử lý trước, không bao giờ tới đây) và TRƯỚC LLM:

    MATCH     hiểu rõ → `raw` cùng dạng đầu ra LLM → nl_intent.validate (tập đóng, trạng thái mục) → áp (via=rules)
    CHAT      chỉ chào / cảm ơn → không việc, không gọi LLM
    PARTIAL   có tín hiệu nhưng còn chữ chưa hiểu (số tiền / %, test, câu hỏi, chữ lạ) → để LLM; không LLM → hỏi lại
    AMBIGUOUS tín hiệu trái nhau (đồng ý + phủ định / chờ, một mục hai ý, mục không có, "1 hoặc 3"…) → hỏi lại,
              KHÔNG gọi LLM. "ok" trần kèm lời cảm ơn / "đã nhận" ở bất kỳ đâu trong thư ("ok cảm ơn", "yes, thanks")
              cũng là AMBIGUOUS (có thể chỉ là lời báo đã đọc — không duyệt mù, 16/11/2026)
    NONE      không thấy tín hiệu nào → để LLM (không LLM → im, hoặc hỏi lại khi thư có mục chờ)

Ngữ pháp (theo mệnh đề — tách ở , ; . ! ? xuống dòng, "nhưng/còn/riêng/but/however", "và" đứng trước động từ):
- động từ: đồng ý / duyệt / ok / được / chạy đi / approve / yes · từ chối / không / bỏ / hủy / reject / no ·
  hoàn lại / quay về như cũ / rollback / undo · tiếp tục / chạy lại / resume · phủ quyết / chặn / veto ·
  khoan / chưa / để sau / wait (CHỜ — không làm gì) · "đừng/không … tăng" (CHẶN TĂNG) · kích hoạt (chỉ khi activation)
- chọn mục: "cái/mục/số/#/[n]" + số, "thứ nhất/hai…", "1 và 3", "1, 3", "1-3", "hết/tất cả/all", "còn lại/the rest",
  "trừ/ngoại trừ/except …", "cái tăng / cái giảm", mã thị trường / ô / camp có trong thư
- phủ định ("không/chưa/đừng/khoan/not/don't…") đứng trước (hoặc sau, "cái 2 thì không") động từ đồng ý → KHÔNG BAO GIỜ
  thành đồng ý: "không" → TỪ CHỐI, "chưa/khoan" → CHỜ. Phủ định của từ chối ("đừng bỏ") → mơ hồ.
- "ok/được/yes" đứng riêng mà thư còn ý khác có chỉ mục ("ok, bỏ cái 2") → mơ hồ (không tự duyệt phần còn lại);
  "duyệt" đứng riêng cạnh ý có chỉ mục ("bỏ cái 2, duyệt") → phần còn lại.
KICHHOAT không bao giờ nằm trong `raw` (tập đóng của LLM không có nó): đồng ý rõ khi `activation=True` (engine đã ràng
buộc đúng thư 2/2 của CHÍNH máy) → `Read.activation = True`; ngoài đó "kích hoạt" → mơ hồ (hỏi lại).

    python scripts/autopilot_core/nl_rules.py --selftest
"""
from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from typing import Any, Iterable, Mapping, Optional

if sys.platform == "win32" and __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass

SCHEMA = "autopilot-nl-intent/1"            # = nl_intent.NL_SCHEMA (nl_intent selftest đối chiếu)
S_PENDING_APPROVAL, S_PENDING_VETO, S_APPLIED = "PENDING_APPROVAL", "PENDING_VETO", "APPLIED"
DEFAULT_VERB_STATE: dict[str, frozenset] = {      # = nl_intent.DEFAULT_VERB_STATE (selftest đối chiếu)
    "DUYET": frozenset({S_PENDING_APPROVAL}),
    "TUCHOI": frozenset({S_PENDING_APPROVAL, S_PENDING_VETO}),
    "VETO": frozenset({S_PENDING_VETO, "APPROVED"}),
    "HOAN": frozenset({S_APPLIED}),
}
LAST = -1                                   # "cái cuối"


# ================================================================================================ chữ
def prep(s: Any) -> str:
    """NFKC + bỏ ký tự ẩn (Cf) + xuống dòng thống nhất + NFC. Giữ dấu, giữ hoa/thường."""
    t = unicodedata.normalize("NFKC", str(s or ""))
    t = "".join(ch for ch in t if unicodedata.category(ch) != "Cf")
    return unicodedata.normalize("NFC", t.replace("\r\n", "\n").replace("\r", "\n"))


def fold(s: Any) -> str:
    """Bỏ dấu tiếng Việt (đ → d), chữ thường."""
    t = prep(s).replace("đ", "d").replace("Đ", "D")
    t = "".join(ch for ch in unicodedata.normalize("NFD", t) if unicodedata.category(ch) != "Mn")
    return unicodedata.normalize("NFC", t).lower()


def has_marks(s: str) -> bool:
    return any(ch in "đĐ" or unicodedata.combining(ch) for ch in unicodedata.normalize("NFD", s))


# ---- lọc chữ nhạy cảm (N-e prompt, N-f sổ) ------------------------------------------------------------------------
_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
_URL_RE = re.compile(r"(?i)\b(?:https?://|www\.)\S+")
# số điện thoại: mở bằng + hoặc 0, ≥ 9 chữ số (số tiền "150.000.000" mở bằng 1-9 → không phải số điện thoại)
_PHONE_RE = re.compile(r"(?<![\w.,])(?:\+\d{1,3}[\s.\-]?|0)\d(?:[\s.\-]?\d){7,11}(?!\w)")
_TOKEN_RE = re.compile(r"(?<![A-Za-z0-9])[A-Z2-7]{10}(?![A-Za-z0-9])")      # mã duyệt 10 ký tự base32


def scrub(text: Any) -> str:
    """Bỏ địa chỉ email, đường link, số điện thoại, mã duyệt 10 ký tự khỏi chữ (trước khi đưa LLM / ghi sổ)."""
    t = _EMAIL_RE.sub("[email]", str(text or ""))
    t = _URL_RE.sub("[link]", t)
    t = _PHONE_RE.sub("[sđt]", t)
    return _TOKEN_RE.sub("[mã]", t)


def excerpt(text: Any, max_chars: int = 200) -> str:
    """Câu gốc rút gọn cho sổ (N-f): đã lọc (scrub), gộp khoảng trắng, ≤ max_chars ký tự."""
    t = re.sub(r"\s+", " ", scrub(prep(text))).strip()
    return t if len(t) <= max_chars else t[:max_chars - 1].rstrip() + "…"


# ================================================================================================ từ vựng
_CAT_VERB = ("APPROVE", "APPROVE_W", "REJECT", "VETO", "HOAN", "HOAN_AMB", "RESUME", "ACTIVATE", "HOLD", "BLOCKUP",
             "THOI", "YES_SOLO", "SKIP")
_UP_W = {"tăng", "tang", "nâng", "nang", "đẩy", "thêm", "scale", "increase", "raise", "up"}
_DOWN_W = {"giảm", "giam", "hạ", "bớt", "cut", "decrease", "reduce", "lower", "down"}
_NUMWORD = {"một": 1, "mot": 1, "nhất": 1, "nhat": 1, "đầu": 1, "dau": 1, "đầu tiên": 1, "dau tien": 1, "hai": 2,
            "nhì": 2, "nhi": 2, "ba": 3, "bốn": 4, "bon": 4, "tư": 4, "năm": 5, "nam": 5, "sáu": 6, "bảy": 7,
            "bay": 7, "tám": 8, "chín": 9, "chin": 9, "mười": 10, "muoi": 10, "cuối": LAST, "cuoi": LAST,
            "cuối cùng": LAST, "cuoi cung": LAST, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
            "seven": 7, "eight": 8, "nine": 9, "ten": 10}
_ORD_EN = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "last": LAST, "1st": 1, "2nd": 2,
           "3rd": 3, "4th": 4, "5th": 5}

# (cụm chuẩn, loại, tuỳ chọn). strict=True: chữ người viết CÓ dấu thì phải đúng dấu này (đừng ≠ đúng ≠ dừng,
# hoàn ≠ hoãn); ascii=False: viết KHÔNG dấu thì không nhận (chữ không dấu trùng nhiều nghĩa).
_LEX_SRC: list[tuple[str, str, dict]] = []


def _lex(cat: str, words: str, **opt: Any) -> None:
    for w in words.split("|"):
        w = w.strip()
        if w:
            _LEX_SRC.append((w, cat, opt))


_lex("FILLER", "anh|em|bạn|mình|tôi|tao|ad|admin|bot|máy|nhé|nhe|nhá|nha|ạ|à|ah|ơi|oi|đi|luôn|luon|giúp|giup|giùm|"
     "gium|hộ|dùm|dum|cho|với|voi|thì|thi|là|la|này|nhỉ|vậy|vay|thế|đó|đấy|nữa|nua|rồi|roi|đã|lại|lai|đây|các|cac|"
     "mấy|để|de|nên|nen|phải|phai|muốn|muon|hãy|lắm|làm|lam|rất|rat|quá|chỉ|chi|ngay|bây giờ|bay gio|"
     "đề xuất|de xuat|đề nghị|de nghi|proposal|proposals|camp|camps|campaign|campaigns|chiến dịch|chien dich|"
     "quảng cáo|quang cao|ads|ngân sách|ngan sach|budget|budgets|thị trường|thi truong|market|markets|ô|cell|"
     "tạm thời|tam thoi|hoàn toàn|hoan toan|hoàn thành|hoan thanh|hoàn tất|hoan tat|hoàn hảo|hoan hao|hết hạn|"
     "het han|please|pls|plz|just|only|then|so|now|the|a|an|them|these|those|to|for|of|in|on|with|i|we|you|me|us|"
     "let|lets|let's|is|are|be|also|too|all good|là được|mà|ma|nhau|xin phép|xin phep|xin")
_lex("FILLER", "những", strict=True, ascii=False)
_lex("FILLER", "chị", strict=True, ascii=False)
_lex("FILLER", "cần", strict=True, ascii=False)       # "can" tiếng Anh ("Can you approve") ≠ "cần" (NL-SAFETY-5)
_lex("FILLER", "không sao|ko sao|khong sao|k sao|không vấn đề|không vấn đề gì|khong van de|không có gì|khong co gi|"
     "không thành vấn đề|no problem|no worries|not a problem")
_lex("FILLER", "đừng lo", strict=True, ascii=False)
_lex("CHAT", "chào|chao|xin chào|xin chao|hi|hello|hey|dear|regards|best regards|trân trọng|tran trong|chúc|chuc|"
     "good morning|morning|sếp|sep|mọi người|moi nguoi|team")
# lời cảm ơn / báo đã đọc (val "ack"): cạnh "ok" đứng riêng → HỎI LẠI ("ok cảm ơn" có thể chỉ là "đã nhận")
_lex("CHAT", "cảm ơn|cam on|cám ơn|thanks|thank you|thank|thx|tks|ty|cheers|noted|got it|đã nhận|da nhan|nhận được|"
     "nhan duoc|received|đã xem|da xem|đã đọc|da doc", val="ack")
# đồng ý (mạnh) / đồng ý (yếu — "ok" cạnh ý khác có chỉ mục là mơ hồ)
_lex("APPROVE", "duyệt|duyet|duyệt đi|duyet di|đồng ý|dong y|dongy|đồng í|dong i|approve|approved|approves|accept|"
     "accepted|agree|agreed|go ahead|chạy đi|chay di|cho chạy|cho chay|làm đi|lam di|triển khai|trien khai|"
     "tiến hành|tien hanh|chốt|chot|nhất trí|nhat tri|xác nhận|xac nhan|confirm|confirmed|lgtm|proceed|do it")
_lex("APPROVE_W", "ok|oke|okay|okie|oki|okey|oky|okê|ôkê|okela|ô kê|o k|được|duoc|đc|dc|ừ|ờ|uh|uhm|um|ừm|chuẩn|"
     "chuan|chuẩn rồi|chính xác|chinh xac|yes|yep|yeah|yup|ya|sure|fine|good|tốt|tot|great|perfect|được rồi|"
     "duoc roi|đúng vậy|chạy|chay|go")
_lex("APPROVE_W", "đúng", strict=True, ascii=False)
_lex("APPROVE_W", "đúng rồi", strict=True)
_lex("APPROVE_W", "ổn|ổn rồi", strict=True, ascii=False)
_lex("YES_SOLO", "có|co|vâng|vang")
_lex("YES_SOLO", "dạ", strict=True, ascii=False)                    # "da" không dấu = "đã" / "da" — không phải "dạ"
_lex("REJECT", "từ chối|tu choi|tuchoi|bỏ đi|bo di|hủy|huỷ|huy|hủy bỏ|huy bo|reject|rejected|decline|declined|"
     "deny|denied|cancel|cancelled|canceled|drop|nope|kđc|kdc|no way")
_lex("REJECT", "không cần|khong can|ko can|k can|khỏi|khoi", val="negp")   # "không cần duyệt" = từ chối
_lex("REJECT", "bỏ|bo", strict=True)
_lex("REJECT", "dẹp", strict=True, ascii=False)
_lex("NEG", "chả|chớ", strict=True, ascii=False, val="no")       # "cho" / "cha" không dấu là chữ khác
_lex("NEG", "không|khong|ko|k|kg|khg|no|dont|don't|do not|never|cant|can't|cannot|wont|won't|"
     "shouldnt|shouldn't", val="no")
_lex("NEG", "not", strict=True, val="no")        # "nốt" (làm NỐT) gập dấu cũng ra "not" — có dấu thì không phải phủ định
_lex("FILLER", "nốt", strict=True, ascii=False)  # "duyệt nốt cái 2" = duyệt (nốt) mục 2
_lex("NEG", "đừng|chẳng|hông", strict=True, ascii=False, val="no")
_lex("NEG", "chưa|chua|khoan", val="hold")
_lex("HOLD", "khoan đã|khoan da|chờ đã|cho da|đợi đã|doi da|chờ chút|đợi chút|để sau|de sau|để mai|de mai|"
     "để tính|de tinh|để mai tính|de mai tinh|tính sau|tinh sau|để tính sau|de tinh sau|"
     "để xem|de xem|xem lại|xem lai|xem đã|xem da|từ từ|tu tu|tạm hoãn|tam hoan|wait|hold|"
     "hold on|later|not yet|not now|tuần sau|tuan sau|mai tính|mai tinh|không vội|khong voi|chưa vội|chua voi|"
     "suy nghĩ thêm|suy nghi them|cân nhắc|can nhac|check lại|check lai|đừng vội")
_lex("HOLD", "chờ|đợi|hoãn|hoãn lại", strict=True, ascii=False)
_lex("HOAN", "hoàn|hoàn lại", strict=True, ascii=False)
_lex("HOAN", "hoàn tác|hoan tac|hoàn về|hoan ve|hoan lai nhu cu|quay về như cũ|quay ve nhu cu|quay lại như cũ|"
     "quay lai nhu cu|trả lại như cũ|tra lai nhu cu|về như cũ|ve nhu cu|đưa về như cũ|dua ve nhu cu|như cũ|"
     "nhu cu|khôi phục|khoi phuc|rollback|roll back|undo|revert")
_lex("HOAN_AMB", "hoan|hoan lai", strict=True)          # không dấu: hoàn (trả lại) hay hoãn (để sau)?
_lex("RESUME", "tiếp tục|tiep tuc|tieptuc|chạy lại|chay lai|chạy tiếp|chay tiep|cho chạy lại|cho chay lai|bật lại|"
     "bat lai|mở lại|mo lai|bỏ dừng|gỡ dừng|khởi động lại|khoi dong lai|resume|continue|restart|unpause|"
     "start again|turn back on|bật lên lại|bat len lai")
_lex("ACTIVATE", "kích hoạt|kich hoat|kichhoat|kích hoạt lại|kich hoat lai|activate|bật lên|bat len|enable|"
     "turn on|go live|khởi động|khoi dong")
_lex("ACTIVATE", "bật", strict=True, ascii=False)
_lex("VETO", "phủ quyết|phu quyet|veto|chặn lại|chan lai|block")
_lex("VETO", "chặn", strict=True, ascii=False)
_lex("THOI", "thôi|thoi")
_lex("SKIP", "bỏ qua|bo qua|skip")
_lex("TEST", "test|thử nghiệm|thu nghiem|a/b|ab test|thử xem")
_lex("TEST", "thử", strict=True, ascii=False)
_lex("UPDOWN", "tăng|tang|nâng|nang|scale|increase|raise|giảm|giam|hạ|cut|decrease|reduce|lower")
_lex("UPDOWN", "thêm|bớt|đẩy", strict=True, ascii=False)
_lex("SEL_ALL", "hết|het|tất cả|tat ca|toàn bộ|toan bo|cả|ca|all|everything|both|all of them|hết thảy|het thay")
_lex("SEL_ALL", "mọi", strict=True, ascii=False)
_lex("SEL_REST", "còn lại|con lai|phần còn lại|phan con lai|mấy cái còn lại|may cai con lai|các cái còn lại|"
     "những cái còn lại|mấy cái kia|may cai kia|các cái kia|cac cai kia|những cái kia|mấy cái khác|may cai khac|"
     "các cái khác|cac cai khac|những cái khác|cái khác|cai khac|the rest|rest|others|the others|remaining|"
     "the remaining")
_lex("EXCEPT", "trừ|tru|ngoại trừ|ngoai tru|trừ ra|tru ra|except|excluding|except for|không tính|khong tinh")   # "but not": nhánh BUT tự quyết (NL-SAFETY-2)
_lex("SEL_NOUN", "cái|cai|mục|muc|số|so|món|dòng|item|items|option|line|number|no.")
_lex("THU", "thứ|thu|cái thứ|cai thu|mục thứ|muc thu|số thứ|so thu")
_lex("DEICTIC", "cái này|cai nay|cái đó|cai do|cái kia|cai kia|cái ấy|this|this one|that|that one|it")
_lex("CSEP", "nhưng|nhung|nhưng mà|nhung ma|tuy nhiên|tuy nhien|however|riêng|rieng|còn về|con ve")
_lex("CON", "còn|con")                                   # "còn" (+ không phải "lại") = tách mệnh đề
_lex("BUT", "but")
_lex("CONJ", "và|va|cùng|lẫn|and|với cả|voi ca")
_lex("OR", "hoặc|hoac|hay|or")


@dataclass(frozen=True)
class _Entry:
    cat: str
    marked: tuple
    strict: bool
    ascii: bool
    val: Any = None


def _build_lex() -> tuple[dict, int]:
    lex: dict[tuple, list[_Entry]] = {}
    for w, cat, opt in _LEX_SRC:
        low = tuple(prep(w).lower().split())
        key = tuple(fold(x) for x in low)
        lex.setdefault(key, []).append(_Entry(cat, low, bool(opt.get("strict")), opt.get("ascii", True) is not False,
                                              opt.get("val")))
    return lex, max(len(k) for k in lex)


_LEX, _MAXL = _build_lex()
_FUZZY = {"duyet": "APPROVE", "approve": "APPROVE", "approved": "APPROVE", "reject": "REJECT", "tuchoi": "REJECT",
          "rollback": "HOAN", "resume": "RESUME", "continue": "RESUME", "tieptuc": "RESUME", "kichhoat": "ACTIVATE",
          "cancel": "REJECT", "confirm": "APPROVE", "dongy": "APPROVE"}
_FUZZY_STOP = {"duyen", "duet", "cancer", "resune"}
# tên người Việt trùng dạng không dấu với từ khoá (Huy = hủy, Vang = vâng…) — dòng chữ ký cuối thư chỉ gồm tên
_NAME_LIKE = {"huy", "duyen", "vang", "co", "da", "tu", "thu", "tam", "hai", "nam", "an", "chi", "bao", "chot", "tot"}
_CMD_WORDS = {"DUYET": "APPROVE", "TUCHOI": "REJECT", "HOAN": "HOAN", "TIEPTUC": "RESUME", "KICHHOAT": "ACTIVATE",
              "VETO": "VETO"}
_UNIT_WORDS = {"k", "usd", "đ", "d", "vnd", "tr", "triệu", "trieu", "nghìn", "ngàn", "nghin", "ngan", "đồng", "dong",
               "percent", "phần", "phan", "lần", "lan", "x", "ngày", "ngay", "tuần", "tuan", "tháng", "thang",
               "days", "day", "weeks", "week", "giờ", "gio", "h"}


def _dl1(a: str, b: str) -> bool:
    """Khoảng cách Damerau–Levenshtein ≤ 1."""
    if a == b:
        return True
    la, lb = len(a), len(b)
    if abs(la - lb) > 1:
        return False
    if la == lb:
        diff = [i for i in range(la) if a[i] != b[i]]
        return len(diff) == 1 or (len(diff) == 2 and diff[1] == diff[0] + 1 and a[diff[0]] == b[diff[1]]
                                  and a[diff[1]] == b[diff[0]])
    s, t = (a, b) if la < lb else (b, a)
    i = 0
    while i < len(s) and s[i] == t[i]:
        i += 1
    return s[i:] == t[i + 1:]


# ================================================================================================ tách từ → đơn vị
@dataclass
class _Tok:
    raw: str
    low: str
    f: str
    start: int
    end: int
    punct: bool
    marks: bool


_TOK_RE = re.compile(r"\n|\d+(?:[.,]\d+)+|\w+(?:['’]\w+)?|[^\w\s]")


def _tokens(text: str) -> list[_Tok]:
    out: list[_Tok] = []
    for m in _TOK_RE.finditer(text):
        raw = m.group(0)
        punct = not (raw[0].isalnum() or raw[0] == "_")
        low = raw.lower().replace("’", "'")
        if not punct and low.isalpha():
            low = re.sub(r"(.)\1{2,}", r"\1", low)            # "okkk" → "ok", "duyệttt" → "duyệt"
        out.append(_Tok(raw=raw, low=low, f=fold(low), start=m.start(), end=m.end(), punct=punct,
                        marks=has_marks(low)))
    return out


@dataclass
class Unit:
    cat: str
    start: int
    end: int
    val: Any = None
    neg: Optional[str] = None          # phủ định gắn vào (no | hold)
    used: bool = False
    strong: bool = True
    tag: Optional[str] = None          # stopq ("đừng/không chạy") · past ("đã") · thi ("thì") — dấu cho _analyze


# tiểu từ hỏi cuối câu tiếng Việt ("ok à", "chạy lại rồi à", "duyệt hả") — chỉ dạng CÓ dấu ("a" không dấu = "ạ"/mạo từ)
_QPART = {"à", "hả", "hở", "ư", "nhỉ", "chứ", "sao", "hử", "chăng"}
_QPART_TAIL = {"anh", "em", "chị", "bạn", "ơi", "ạ", "a", "nhỉ", "nhé"}
_SENT_END = frozenset({chr(10), ".", "!", "?", ";"})
# từ mở đầu câu hỏi tiếng Anh ("Can you approve", "Should we resume") — câu hỏi không có "?"
_QWORD_EN = {"can", "could", "should", "would", "will", "shall", "may", "might"}
_QWORD_EN_DO = {"do", "does", "did"}
_QWORD_EN_SUBJ = {"you", "we", "i", "they", "it"}
# "2 cái cuối" / "3 mục đầu" / "2 cái còn lại": số LƯỢNG đứng trước danh từ đếm (không phải số thứ tự)
_COUNT_NOUN = {"cai", "muc", "mon", "dong", "item", "items", "proposal", "proposals", "de"}
_CARDINAL = {"một": 1, "mot": 1, "hai": 2, "ba": 3, "bốn": 4, "bon": 4, "năm": 5, "sáu": 6, "sau": 6, "bảy": 7,
             "bay": 7, "tám": 8, "tam": 8, "chín": 9, "chin": 9, "mười": 10, "muoi": 10, "two": 2, "three": 3,
             "four": 4, "five": 5}


_SIG_BOUND = re.compile(r"(?im)^\s*(?:--\s*|—+\s*|_{3,}\s*|(?:trân trọng|tran trong|best regards|kind regards|regards|"
                        r"best|thanks|thank you|many thanks|cảm ơn|cám ơn|cam on|sent from my|gửi từ|gui tu|"
                        r"get outlook)\b[^\n]*)$")


def cut_signature(text: str) -> str:
    """Bỏ chữ ký cuối thư: từ dòng "--" / "Trân trọng" / "Best regards" / "Sent from my…" (không phải dòng đầu tiên) trở
    xuống; dòng cuối chỉ gồm ≤ 3 chữ Viết Hoa Đầu (tên người) cũng bỏ."""
    # KHÔNG BAO GIỜ bỏ phần có tín hiệu (động từ / phủ định / chọn mục / số tiền): "ok\nThanks, bỏ cái 2" giữ nguyên.
    t = prep(text)
    lines = t.split("\n")
    first = next((k for k, ln in enumerate(lines) if ln.strip()), 0)
    for k, ln in enumerate(lines):
        if k > first and _SIG_BOUND.match(ln) and not _has_signal("\n".join(lines[k:])):
            lines = lines[:k]
            break
    while len(lines) > 1 and not lines[-1].strip():
        lines.pop()
    if len([ln for ln in lines if ln.strip()]) > 1:
        last = lines[-1].strip().strip(",.")
        ws = last.split()
        if _title_words(ws):
            # tên ký ngay SAU lời cảm ơn / "Noted" / dòng trống là chữ ký kể cả khi trùng động từ CÓ dấu ("Noted\nDuyệt",
            # "Thanks\nHoàn" — NL-SAFETY-8); còn lại chỉ bỏ khi không mang tín hiệu (tên trùng chữ không dấu: Huy, Duyên)
            prev = lines[-2] if len(lines) >= 2 else ""
            if _ack_line(prev) or not prev.strip() \
                    or not _has_signal(" ".join(w for w in ws if has_marks(w) or fold(w) not in _NAME_LIKE)):
                lines = lines[:-1]
    return "\n".join(lines).strip()


def _title_words(ws: list[str]) -> bool:
    """1–3 chữ Viết Hoa Đầu (không phải chữ HOA kiểu lệnh) — dạng một dòng tên người."""
    return 1 <= len(ws) <= 3 and all(w[:1].isupper() and w.isalpha() and not w.isupper() for w in ws)


def _ack_line(line: str) -> bool:
    """Dòng chỉ gồm lời cảm ơn / "Noted" / "Trân trọng" (+ lời đệm) — dòng đứng ngay trước tên ký."""
    if not line.strip():
        return False
    if _SIG_BOUND.match(line):
        return True
    us = [u for u in _Units(prep(line), []).run() if u.cat not in ("SEP",)]
    return bool(us) and all(u.cat in ("CHAT", "FILLER") for u in us) and any(u.cat == "CHAT" and u.val == "ack"
                                                                             for u in us)


def _bare_title_verb(text: str) -> str:
    """Thư nhiều dòng mà dòng cuối chỉ là MỘT chữ Viết Hoa Đầu mang tín hiệu ("ok\\nDuyệt", "Chào anh\\nHoàn") — có thể
    là tên người ký → trả chữ đó (read() coi là mơ hồ). Không thì ""."""
    lines = [ln for ln in prep(text).split("\n") if ln.strip()]
    if len(lines) < 2:
        return ""
    ws = lines[-1].strip().strip(",.").split()
    if len(ws) == 1 and _title_words(ws) and _has_signal(ws[0]):
        return ws[0]
    return ""


_SIGNAL_CATS = frozenset(_CAT_VERB + ("NEG", "SELN", "SELF", "SELD", "SEL_ALL", "SEL_REST", "EXCEPT", "DEICTIC",
                                     "AMEND", "TEST", "SELQ", "SELCNT"))


def _has_signal(text: str) -> bool:
    """Chữ có đơn vị mang ý (động từ, phủ định, chọn mục, số tiền, test) — chữ ký / lời chào thì không."""
    return any(u.cat in _SIGNAL_CATS for u in _Units(text, []).run())


class _Units:
    """Dò từ trái sang phải → danh sách đơn vị (động từ / phủ định / chọn mục / nối / tách / chữ lạ)."""

    def __init__(self, text: str, items: list[dict]) -> None:
        self.text = text
        self.toks = _tokens(text)
        self.items = items
        self.units: list[Unit] = []
        self.fields: list[tuple[str, set]] = []         # (chuỗi chữ thường, {id}) — thị trường / ô / camp có trong thư
        seen: dict[str, set] = {}
        for it in items:
            for k in ("market", "cell", "camp", "id"):      # id: mã GA-/AS- (commands.split_quoted gắn khi xen kẽ)
                v = str(it.get(k) or "").strip()
                if len(v) >= 2:
                    seen.setdefault(v.lower(), set()).add(str(it["id"]))
        self.fields = sorted(seen.items(), key=lambda kv: -len(kv[0]))

    # ---- tra từ điển
    def match(self, i: int) -> tuple[Optional[_Entry], int]:
        n = len(self.toks)
        for L in range(min(_MAXL, n - i), 0, -1):
            seg = self.toks[i:i + L]
            if any(t.punct and t.raw not in ("/", ".", "'") for t in seg):
                continue
            if L > 1 and any(t.raw == "\n" for t in seg):
                continue
            key = tuple(t.f for t in seg if not t.punct or t.raw in ("/",))
            if any(t.punct and t.raw in (".", "'") for t in seg):
                continue
            ents = _LEX.get(key)
            if not ents:
                continue
            anymarks = any(t.marks for t in seg)
            low = tuple(t.low for t in seg)
            if anymarks:
                # gõ có dấu: đúng dấu thắng trước (chờ ≠ cho, đừng ≠ đúng, hoàn ≠ hoãn); rồi cụm không "strict" theo dạng
                # bỏ dấu (gõ lệch dấu "duyêt" vẫn là duyệt)
                hit = next((e for e in ents if e.marked == low), None) or next((e for e in ents if not e.strict), None)
            else:
                # gõ không dấu: chỉ cụm cho phép không dấu ("dung roi" = đúng rồi); cụm mang nghĩa đứng trước lời đệm
                hit = next((e for e in sorted(ents, key=lambda x: x.cat == "FILLER") if e.ascii), None)
            if hit is not None:
                return hit, L
        return None, 0

    def field_at(self, i: int) -> tuple[Optional[set], int]:
        t0 = self.toks[i]
        if t0.punct:
            return None, 0
        for L in range(min(9, len(self.toks) - i), 0, -1):
            seg = self.toks[i:i + L]
            if seg[-1].punct:
                continue
            s = self.text[seg[0].start:seg[-1].end].lower()
            for v, ids in self.fields:
                if s == v:
                    raw = self.text[seg[0].start:seg[-1].end]
                    if raw.isupper() or any(c.isdigit() or c == "_" for c in raw) or raw == raw.lower() == v:
                        return ids, L
        return None, 0

    def _num_at(self, i: int, *, words: bool) -> tuple[Optional[list], int, bool]:
        """Số mục ở vị trí i: chữ số nhỏ / 'a,b' / chữ số đếm (khi `words`) / thứ tự tiếng Anh.
        → (danh sách, số token, cờ 'hoặc')."""
        if i >= len(self.toks):
            return None, 0, False
        t = self.toks[i]
        if t.punct:
            if t.raw in "[#(" and i + 1 < len(self.toks) and self.toks[i + 1].raw.isdigit():
                v, L, orf = self._num_at(i + 1, words=False)
                if v is not None:
                    k = i + 1 + L
                    if k < len(self.toks) and self.toks[k].raw in "])":
                        k += 1
                    return v, k - i, orf
            return None, 0, False
        if re.fullmatch(r"\d{1,2}", t.raw):
            nxt = self.toks[i + 1] if i + 1 < len(self.toks) else None
            if nxt is not None and (nxt.raw == "%" or nxt.low in _UNIT_WORDS):
                return None, 0, False
            return [int(t.raw)], 1, False
        if re.fullmatch(r"\d{1,2}(?:,\d{1,2})+", t.raw):
            return [int(x) for x in t.raw.split(",")], 1, False
        if t.low in _ORD_EN:
            return [_ORD_EN[t.low]], 1, False
        if words:
            for L in (2, 1):
                seg = self.toks[i:i + L]
                if len(seg) == L and not any(x.punct for x in seg):
                    k = " ".join(x.low for x in seg)
                    kf = " ".join(x.f for x in seg)
                    if k in _NUMWORD:
                        return [_NUMWORD[k]], L, False
                    if not any(x.marks for x in seg) and kf in _NUMWORD and kf not in ("sau",):
                        return [_NUMWORD[kf]], L, False
        return None, 0, False

    def num_list(self, i: int, *, words: bool) -> tuple[Optional[list], int, bool]:
        """Danh sách số mục từ i: '1 và 3', '1, 3', 'cái 1 với cái 3', '1-3', '1 đến 3'. Có 'hoặc' → cờ mơ hồ."""
        first, L, orf = self._num_at(i, words=words)
        if first is None:
            return None, 0, False
        out = list(first)
        k = i + L
        while k < len(self.toks):
            t = self.toks[k]
            rng = is_or = False
            if t.raw in (",", "&", "+") or t.f in ("va", "voi", "and", "cung", "lan"):
                j = k + 1
            elif t.f in ("hoac", "hay", "or"):
                is_or, j = True, k + 1                 # "1 hoặc 3" → cờ mơ hồ (chỉ khi có số đứng sau)
            elif t.raw in ("-", "–") or t.f in ("den", "toi", "to", "through"):
                rng, j = True, k + 1
            else:
                break
            # bỏ danh từ chọn mục lặp lại: "cái 1 và cái 3", "mục 2, mục 4"
            if j < len(self.toks) and self.toks[j].f in ("the",):
                j += 1
            if j < len(self.toks) and self.toks[j].f in ("cai", "muc", "so", "item", "thu") and not self.toks[j].punct:
                j += 1
                if j < len(self.toks) and self.toks[j].f == "thu":
                    j += 1
            nxt, L2, orf2 = self._num_at(j, words=words)
            if nxt is None:
                break
            if rng and len(nxt) == 1 and out[-1] != LAST and nxt[0] != LAST and 0 < out[-1] <= nxt[0] <= 50:
                out.extend(range(out[-1] + 1, nxt[0] + 1))
            else:
                out.extend(nxt)
            orf = orf or orf2 or is_or
            k = j + L2
        return out, k - i, orf

    def _final(self, i: int) -> bool:
        """Chữ ở i đứng cuối câu (chỉ còn lời gọi / đệm "anh", "ạ"… rồi hết câu / xuống dòng / . ! ? ;)."""
        j, n = i + 1, len(self.toks)
        while j < n and not self.toks[j].punct and self.toks[j].low in _QPART_TAIL:
            j += 1
        return j >= n or self.toks[j].raw in _SENT_END

    def _count_sel(self, i: int, cnt: int) -> Optional[tuple[str, int, dict]]:
        """Số LƯỢNG ở i đứng trước danh từ đếm: "2 cái cuối" → SELQ(last 2) · "3 mục đầu" → SELQ(first 3) ·
        "2 cái còn lại" → SEL_REST(count 2) · "2 cái" trần → SELCNT (mơ hồ: số lượng hay số thứ tự?). None = không phải."""
        toks, n = self.toks, len(self.toks)
        j = i + 1
        if j >= n or toks[j].punct:
            return None
        if toks[j].f == "de" and j + 1 < n and toks[j + 1].f == "xuat":
            k = j + 2                                        # "2 đề xuất"
        elif toks[j].f in _COUNT_NOUN and toks[j].f != "de":
            k = j + 1
        else:
            return None
        if k < n and not toks[k].punct and (toks[k].raw.isdigit() or toks[k].f in ("thu",)):
            return None                                      # "2 cái 3" / "2 cái thứ…" — để đường thường
        if k < n and toks[k].f == "cuoi":
            L = k + 1 - i + (1 if k + 1 < n and toks[k + 1].f == "cung" else 0)
            return "SELQ", L, {"count": cnt, "pos": "last"}
        if k < n and toks[k].f == "dau":
            L = k + 1 - i + (1 if k + 1 < n and toks[k + 1].f == "tien" else 0)
            return "SELQ", L, {"count": cnt, "pos": "first"}
        if k + 1 < n and toks[k].f == "con" and toks[k + 1].f == "lai":
            return "SEL_REST", k + 2 - i, {"count": cnt}
        return "SELCNT", k - i, {"count": cnt}

    # ---- dò chính
    def run(self) -> list[Unit]:
        toks, U = self.toks, self.units
        i, n = 0, len(self.toks)

        def add(cat: str, a: int, b: int, val: Any = None, strong: bool = True, tag: Optional[str] = None) -> None:
            U.append(Unit(cat, toks[a].start, toks[b - 1].end, val=val, strong=strong, tag=tag))

        def prev_sig() -> Optional[Unit]:
            for u in reversed(U):
                if u.cat not in ("FILLER", "CHAT"):
                    return u
            return None

        while i < n:
            t = toks[i]
            if t.punct:
                if t.raw == "[" and i + 2 < n and toks[i + 1].raw == "?" and toks[i + 2].raw == "]":
                    # dấu "[?]" do commands.split_quoted gắn: dòng trả lời XEN KẼ trong trích dẫn không gắn được với mục
                    # nào (NL-SAFETY-7) → mơ hồ, hỏi lại
                    add("AMBMARK", i, i + 3)
                    i += 3
                    continue
                if t.raw in "[#(":
                    v, L, orf = self.num_list(i, words=False)
                    if v is not None:
                        add("SELN", i, i + L, val={"ns": v, "or": orf})
                        i += L
                        continue
                if t.raw in ("\n", ".", "!", "?", ";", ","):
                    add("SEP", i, i + 1, val=t.raw)
                elif t.raw in ("&", "+"):
                    add("CONJ", i, i + 1)
                elif t.raw in ("%", "$"):
                    add("AMOUNT", i, i + 1)
                i += 1
                continue
            # tiểu từ hỏi cuối câu ("ok à", "chạy lại rồi à", "duyệt hả anh") = dấu "?" (NL-SAFETY-5)
            if t.low in _QPART and self._final(i):
                add("SEP", i, i + 1, val="?")
                i += 1
                continue
            # câu hỏi tiếng Anh không "?": "Can you approve", "Should we resume", "Do you approve"
            p0 = prev_sig()
            if (p0 is None or p0.cat in ("SEP", "CSEP")) and i + 1 < n and not toks[i + 1].punct and (
                    t.f in _QWORD_EN or (t.f in _QWORD_EN_DO and toks[i + 1].f in _QWORD_EN_SUBJ)):
                add("QWORD", i, i + 1)
                i += 1
                continue
            # thứ tự tiếng Anh đứng riêng: "approve the first and the third"
            if t.low in _ORD_EN:
                v, L, orf = self.num_list(i, words=False)
                if v is not None:
                    add("SELN", i, i + L, val={"ns": v, "or": orf})
                    i += L
                    continue
            # chữ số
            if t.raw[0].isdigit():
                p = prev_sig()
                sel_ctx = p is None or p.cat in _CAT_VERB + ("NEG", "SEL_NOUN", "THU", "EXCEPT", "SEP", "CSEP", "CON",
                                                               "CONJ", "SEL_ALL") or p.cat == "BUT"
                if sel_ctx and re.fullmatch(r"\d{1,2}", t.raw) and not (p is not None and p.cat == "SEL_ALL"):
                    cq = self._count_sel(i, int(t.raw))
                    if cq is not None:                      # "2 cái cuối" / "3 mục đầu" / "2 cái" (NL-SAFETY-6)
                        add(cq[0], i, i + cq[1], val=cq[2])
                        i += cq[1]
                        continue
                v, L, orf = self.num_list(i, words=False) if sel_ctx else (None, 0, False)
                if v is not None and not (p is not None and p.cat == "SEL_ALL"):
                    add("SELN", i, i + L, val={"ns": v, "or": orf})
                    i += L
                    continue
                if v is not None and p is not None and p.cat == "SEL_ALL":   # "cả 2" = cả hai
                    p.val = {"count": v[0]} if len(v) == 1 else None
                    i += L
                    continue
                add("AMOUNT", i, i + 1)
                i += 1
                continue
            # trường của mục (thị trường / ô / camp) — trước từ điển (mã thị trường có thể trùng chữ thường)
            ids, L = self.field_at(i)
            if ids is not None:
                add("SELF", i, i + L, val=set(ids))
                i += L
                continue
            # số đếm bằng chữ trước danh từ đếm: "hai cái cuối", "ba mục đầu"
            cw = _CARDINAL.get(t.low) if t.marks else _CARDINAL.get(t.f)
            if cw is not None:
                p = prev_sig()
                if p is None or p.cat in _CAT_VERB + ("NEG", "EXCEPT", "SEP", "CSEP", "CON", "CONJ", "BUT"):
                    cq = self._count_sel(i, cw)
                    if cq is not None:
                        add(cq[0], i, i + cq[1], val=cq[2])
                        i += cq[1]
                        continue
            # động từ viết HOA kiểu lệnh (DUYET / TUCHOI / HOAN / TIEPTUC / KICHHOAT) — người gõ thiếu mã
            if t.raw in _CMD_WORDS:
                add(_CMD_WORDS[t.raw], i, i + 1)
                i += 1
                continue
            e, L = self.match(i)
            if e is not None:
                cat = e.cat
                if cat == "NEG" and e.val == "no":
                    # "đừng / không … tăng" (≤ 3 từ chen) = CHẶN TĂNG
                    up_at = None
                    for j in range(i + L, min(i + L + 4, n)):
                        if toks[j].punct:
                            break
                        if toks[j].low in _UP_W or (not toks[j].marks and toks[j].f in ("tang", "nang", "scale")):
                            up_at = j
                            break
                    if up_at is not None:
                        add("BLOCKUP", i, up_at + 1)
                        i = up_at + 1
                    else:
                        # "đừng chạy (nữa)" / "không cho chạy": có thể là DỪNG sản phẩm, không chỉ từ chối (NL-SAFETY-9)
                        e2, _L2 = self.match(i + L) if i + L < n else (None, 0)
                        stopq = e2 is not None and e2.cat in ("APPROVE_W", "APPROVE") and tuple(e2.marked) in (
                            ("chạy",), ("chay",), ("cho", "chạy"), ("cho", "chay"))
                        add("NEG", i, i + L, val=e.val, tag="stopq" if stopq else None)
                        i += L
                    continue
                if cat in ("SEL_NOUN", "THU"):
                    v, L2, orf = self.num_list(i + L, words=True)
                    if v is not None:
                        add("SELN", i, i + L + L2, val={"ns": v, "or": orf})
                        i += L + L2
                        continue
                    if cat == "SEL_NOUN" and i + L < n:
                        d = toks[i + L]
                        if d.low in _UP_W or d.f in ("tang", "nang"):
                            add("SELD", i, i + L + 1, val="UP")
                            i += L + 1
                            continue
                        if d.low in _DOWN_W or d.f in ("giam",):
                            add("SELD", i, i + L + 1, val="DOWN")
                            i += L + 1
                            continue
                    add("FILLER", i, i + L)
                    i += L
                    continue
                if cat == "CON":
                    nx = toks[i + L] if i + L < n else None
                    add("CSEP" if nx is None or nx.f != "lai" else "FILLER", i, i + L)
                    i += L
                    continue
                if cat == "BUT":
                    v, L2, _o = self.num_list(i + L, words=False)
                    add("EXCEPT" if v is not None else "CSEP", i, i + L)
                    i += L
                    continue
                if cat == "UPDOWN":
                    p = prev_sig()
                    if p is not None and p.cat in ("FILLER",):
                        pass
                    add("AMEND", i, i + L)
                    i += L
                    continue
                tag = None
                if cat == "FILLER" and L == 1:
                    tag = "past" if toks[i].low == "đã" else ("thi" if toks[i].f == "thi" else None)
                add(cat, i, i + L, val=e.val, strong=(cat != "APPROVE_W"), tag=tag)
                i += L
                continue
            # sai chính tả nhẹ (một chữ lệch) cho động từ dài — chỉ chữ KHÔNG dấu, không Viết Hoa Đầu (tên người:
            # "Duyên" ≈ "duyet" lệch một chữ), không thuộc từ thật trùng dạng (_FUZZY_STOP)
            if t.f.isalpha() and len(t.f) >= 4 and not t.marks and t.f not in _FUZZY_STOP \
                    and not (t.raw[:1].isupper() and not t.raw.isupper()):
                hit = next((c for w, c in _FUZZY.items() if w[0] == t.f[0] and abs(len(w) - len(t.f)) <= 1
                            and _dl1(t.f, w)), None)
                if hit:
                    add(hit, i, i + 1)
                    i += 1
                    continue
            if t.low in _UNIT_WORDS and U and U[-1].cat == "AMOUNT":
                i += 1
                continue
            add("UNKNOWN", i, i + 1, val=t.raw)
            i += 1
        return U


def _units(text: str, items: list[dict]) -> list[Unit]:
    return _Units(text, items).run()


def go_words(text: str) -> list[str]:
    """Động từ 'đi tiếp' (đồng ý / duyệt / chạy lại / kích hoạt) KHÔNG bị phủ định có trong chữ — dùng khi thư có ý DỪNG
    để báo rõ phần đó chưa làm (DESIGN v5 N-d: trộn dừng + đồng ý = mơ hồ, DỪNG vẫn áp)."""
    us = _units(prep(text), [])
    out: list[str] = []
    neg_open = False
    for u in us:
        if u.cat == "NEG":
            neg_open = True
            continue
        if u.cat in ("APPROVE", "RESUME", "ACTIVATE"):     # "ok" trần chỉ là lời đệm, không tính
            if not neg_open:
                out.append(u.cat)
        if u.cat in ("SEP", "CSEP"):
            neg_open = False
        elif u.cat not in ("FILLER", "CHAT"):
            neg_open = False if u.cat in _CAT_VERB else neg_open
    return out


_STOP_HINT_RE = re.compile(r"(?<!\w)(?:tắt|ngắt|off|shut|shutdown|kill|halt|pause|stop|dừng|ngừng|ngưng)(?!\w)")


def stop_hint(text: str) -> bool:
    """Thư có chữ kiểu tắt / ngừng / off / "đừng chạy nữa" mà lọc DỪNG tất định không nhận là DỪNG chắc ("đừng tắt…",
    "tắt thông báo", "đừng chạy nữa") → thư HỎI LẠI đặt lựa chọn DỪNG lên đầu (NL-SAFETY-9)."""
    t = prep(text)
    if _STOP_HINT_RE.search(re.sub(r"(?:tóm|viết|đường|lối|phím) tắt", " ", t.lower())):
        return True
    return any(u.tag == "stopq" for u in _units(t, []))


def wants_rollback(text: str) -> bool:
    """Thư DỪNG có kèm ý HOÀN LẠI không bị phủ định ("dừng và hoàn lại như cũ") → engine dựng DUNG HOAN."""
    us = [u for u in _units(prep(text), []) if u.cat not in ("FILLER", "CHAT")]
    for k, u in enumerate(us):
        if u.cat == "HOAN" and not (k > 0 and us[k - 1].cat == "NEG"):
            return True
    return False


# ================================================================================================ mệnh đề
@dataclass
class _Sel:
    ns: set = field(default_factory=set)
    ids: set = field(default_factory=set)
    all: bool = False
    all_count: Optional[int] = None
    rest: bool = False
    dirs: set = field(default_factory=set)
    deictic: bool = False
    orf: bool = False
    head: Optional[int] = None            # "3 cái đầu" → 3 mục đầu (theo số thứ tự)
    tail: Optional[int] = None            # "2 cái cuối" → 2 mục cuối
    rest_count: Optional[int] = None      # "2 cái còn lại" → phần còn lại phải đúng 2 mục

    def empty(self) -> bool:
        return not (self.ns or self.ids or self.all or self.rest or self.dirs or self.deictic or self.head
                    or self.tail)

    def explicit(self) -> bool:
        return bool(self.ns or self.ids or self.dirs or self.deictic or self.head or self.tail)


@dataclass
class _Clause:
    units: list[Unit]
    start: int
    end: int
    question: bool = False
    verbs: list[Unit] = field(default_factory=list)
    cats: list[str] = field(default_factory=list)
    sel: _Sel = field(default_factory=_Sel)
    exc: _Sel = field(default_factory=_Sel)
    unknown: int = 0
    amend: bool = False
    test: bool = False
    chat: bool = False
    amb: list[str] = field(default_factory=list)
    split_sel: bool = False
    has_except: bool = False              # có "trừ / except / không tính" (kể cả khi sau đó không chọn được mục nào)
    bare_neg: bool = False                # ý TỪ CHỐI / CHỜ của mệnh đề chỉ là một lời phủ định trần ("Không.", "no")
    stopq: bool = False                   # "đừng / không chạy (nữa)" không chỉ mục — có thể là DỪNG sản phẩm


def _clauses(units: list[Unit]) -> list[_Clause]:
    out: list[_Clause] = []
    cur: list[Unit] = []

    def flush(q: bool = False) -> None:
        sig = [u for u in cur if u.cat not in ("SEP", "CSEP", "CONJ")]
        if sig:
            out.append(_Clause(units=list(cur), start=sig[0].start, end=sig[-1].end,
                               question=q or any(u.cat == "QWORD" for u in cur)))
        cur.clear()
    for k, u in enumerate(units):
        if u.cat == "SEP":
            flush(q=(u.val == "?"))
            continue
        if u.cat == "CSEP":
            flush()
            continue
        if u.cat == "CONJ":
            nxt = next((x for x in units[k + 1:] if x.cat not in ("FILLER", "CHAT")), None)
            if nxt is not None and (nxt.cat in _CAT_VERB or nxt.cat in ("NEG",)):
                flush()
                continue
        cur.append(u)
    flush()
    return out


_FLIP = {"no": {"APPROVE": "REJECT", "APPROVE_W": "REJECT", "YES_SOLO": "REJECT", "HOAN": "HOLD", "HOAN_AMB": "HOLD",
                "RESUME": "HOLD", "ACTIVATE": "HOLD"},
         "hold": {"APPROVE": "HOLD", "APPROVE_W": "HOLD", "YES_SOLO": "HOLD", "HOAN": "HOLD", "HOAN_AMB": "HOLD",
                  "RESUME": "HOLD", "ACTIVATE": "HOLD"}}


def _analyze(c: _Clause) -> _Clause:
    sig = [u for u in c.units if u.cat not in ("FILLER", "CHAT", "CONJ")]
    c.chat = any(u.cat == "CHAT" for u in c.units)
    target = c.sel
    verb_seen_at: Optional[int] = None
    sel_before = sel_after = False
    # câu hỏi không "?" (NL-SAFETY-11): "có nên duyệt không" / "co duyet khong" (có … không) · "duyệt (hết) không" /
    # "chạy lại không" (động từ đồng ý / chạy lại + "không" cuối mệnh đề, không có "thì" chen) — hỏi, không phải lệnh
    core = [u for u in sig if u.cat not in ("SEP", "QWORD", "AMBMARK")]
    if len(core) >= 2 and core[-1].cat == "NEG" and core[-1].val == "no":
        if core[0].cat == "YES_SOLO":
            c.question = True
        else:
            k_verb = next((k for k, u in enumerate(core[:-1]) if u.cat in ("APPROVE", "RESUME", "ACTIVATE")), None)
            between = core[k_verb + 1:-1] if k_verb is not None else []
            thi = any(u.tag == "thi" for u in c.units if core[0].start <= u.start <= core[-1].start)
            if k_verb is not None and not thi and all(u.cat in ("SEL_ALL", "SEL_REST", "SELN", "SELF", "SELD")
                                                      for u in between)                     and not any(u.cat == "NEG" for u in core[:k_verb]):
                c.question = True
    # "đã chạy lại" / "đã kích hoạt": câu kể / hỏi việc đã xảy ra, chưa phải lệnh (NL-SAFETY-5)
    for a, b in zip(c.units, c.units[1:]):
        if a.tag == "past" and b.cat in ("RESUME", "ACTIVATE"):
            c.question = True
    for k, u in enumerate(sig):
        if u.cat == "AMBMARK":
            c.amb.append("dòng trả lời xen kẽ trong phần trích dẫn — chưa rõ thuộc mục nào")
            continue
        if u.cat == "SELCNT":
            c.amb.append(f"'{u.val['count']} cái / mục' — số lượng hay số thứ tự? (vd 'duyệt cái 2' hoặc "
                         f"'duyệt 2 cái cuối')")
            continue
        if u.cat == "EXCEPT":
            target = c.exc
            c.has_except = True
            continue
        if u.cat == "SKIP":
            if any(x.cat in _CAT_VERB and x.cat != "SKIP" for x in sig):
                target = c.exc
                continue
            u.cat = "HOLD"
        if u.cat in ("SELN", "SELF", "SELD", "SEL_ALL", "SEL_REST", "DEICTIC", "SELQ"):
            if target is c.sel:
                if verb_seen_at is None:
                    sel_before = True
                else:
                    sel_after = True
            if u.cat == "SELN":
                target.ns |= set(u.val["ns"])
                target.orf = target.orf or bool(u.val.get("or"))
            elif u.cat == "SELF":
                target.ids |= set(u.val)
            elif u.cat == "SELD":
                target.dirs.add(u.val)
            elif u.cat == "SEL_ALL":
                target.all = True
                if isinstance(u.val, Mapping):
                    target.all_count = u.val.get("count")
            elif u.cat == "SEL_REST":
                target.rest = True
                if isinstance(u.val, Mapping):
                    target.rest_count = u.val.get("count")
            elif u.cat == "SELQ":
                if u.val.get("pos") == "first":
                    target.head = max(target.head or 0, int(u.val["count"]))
                else:
                    target.tail = max(target.tail or 0, int(u.val["count"]))
            else:
                target.deictic = True
            continue
        if u.cat in _CAT_VERB or u.cat == "NEG":
            if target is c.exc and u.cat != "NEG":
                target = c.sel                       # "trừ cái 2 thì duyệt hết": sau động từ quay về nhóm chính
            if u.cat != "NEG" and verb_seen_at is None:
                verb_seen_at = k
            continue
        if u.cat == "AMEND" or u.cat == "AMOUNT":
            c.amend = True
        elif u.cat == "TEST":
            c.test = True
        elif u.cat == "UNKNOWN":
            c.unknown += 1
    c.split_sel = sel_before and sel_after
    if any(u.tag == "stopq" for u in sig) and c.sel.empty():
        c.stopq = True
        c.amb.append("'đừng / không chạy (nữa)' — DỪNG cả sản phẩm hay chỉ từ chối các mục? (muốn dừng: trả lời 'dừng')")
    # ---- phủ định
    verbs = [u for u in sig if u.cat in _CAT_VERB or u.cat == "NEG"]
    for k, u in enumerate(verbs):
        if u.cat == "REJECT" and u.val == "negp" and k + 1 < len(verbs) \
                and verbs[k + 1].cat in ("APPROVE", "APPROVE_W") and sig.index(verbs[k + 1]) - sig.index(u) <= 2:
            verbs[k + 1].neg = "no"              # "không cần duyệt" / "khỏi duyệt" → từ chối
    for k, u in enumerate(verbs):
        if u.cat != "NEG" or u.used:
            continue
        nxt = verbs[k + 1] if k + 1 < len(verbs) else None
        if nxt is not None and nxt.cat != "NEG" and sig.index(nxt) - sig.index(u) <= 3:
            nxt.neg, u.used = u.val, True
            # "không được duyệt": động từ đồng ý liền sau cũng bị phủ định
            for m in verbs[k + 2:]:
                if m.cat in ("APPROVE", "APPROVE_W") and nxt.cat in ("APPROVE", "APPROVE_W", "YES_SOLO") \
                        and m.neg is None:
                    m.neg = u.val
                else:
                    break
            continue
        prv = next((x for x in reversed(verbs[:k]) if x.cat != "NEG" and x.neg is None), None)
        u.used = True
        if prv is not None:
            if prv.cat in ("APPROVE_W", "YES_SOLO"):
                c.amb.append("câu kiểu 'ok không' — chưa rõ đồng ý hay hỏi")
            prv.neg = u.val
        else:
            u.cat = "REJECT" if u.val == "no" else "HOLD"
            u.neg = None
            c.bare_neg = True
    cats: list[str] = []
    for u in verbs:
        if u.cat == "NEG":
            continue
        cat = u.cat
        if u.neg:
            fl = _FLIP[u.neg].get(cat)
            if fl is None:
                c.amb.append("phủ định của một ý từ chối / chờ (vd 'đừng bỏ') — chưa rõ")
                continue
            cat = fl
        cats.append(cat)
        c.verbs.append(u)
    others = [x for x in cats if x not in ("THOI", "YES_SOLO")]
    if "THOI" in cats:
        cats = [x for x in cats if x != "THOI"] if others else ["REJECT" if x == "THOI" else x for x in cats]
    sigcount = len([u for u in sig if u.cat not in ("SEP",)])
    if "YES_SOLO" in cats:
        cats = [x for x in cats if x != "YES_SOLO"] if (others or sigcount > 1) else \
            ["APPROVE_W" if x == "YES_SOLO" else x for x in cats]
    strong_other = {x for x in cats if x not in ("APPROVE", "APPROVE_W")}
    if strong_other and "APPROVE_W" in cats:
        cats = [x for x in cats if x != "APPROVE_W"]           # "ok, hoàn lại" / "ok chạy lại": 'ok' chỉ là đệm
    if {"RESUME", "ACTIVATE"} & set(cats) and "APPROVE" in cats:
        cats = [x for x in cats if x != "APPROVE"]             # "đồng ý chạy lại" = chạy lại
    if "APPROVE" in cats and "APPROVE_W" in cats:
        cats = [x for x in cats if x != "APPROVE_W"]
    c.cats = list(dict.fromkeys(cats))
    if len(set(c.cats)) > 1:
        c.amb.append("một câu vừa " + " vừa ".join(_CAT_VI.get(x, x) for x in c.cats))
    if c.sel.orf or c.exc.orf:
        c.amb.append("chọn mục kiểu 'cái này HOẶC cái kia'")
    if c.split_sel and c.cats:
        c.amb.append("số mục nằm cả trước lẫn sau động từ — chưa rõ mục nào nhận ý nào")
    return c


_CAT_VI = {"APPROVE": "đồng ý", "APPROVE_W": "đồng ý", "REJECT": "từ chối", "VETO": "phủ quyết", "HOAN": "hoàn lại",
           "HOAN_AMB": "hoàn/hoãn", "RESUME": "chạy lại", "ACTIVATE": "kích hoạt", "HOLD": "chờ",
           "BLOCKUP": "chặn tăng"}


# ================================================================================================ ghép → ý
@dataclass
class Read:
    status: str = "NONE"                      # MATCH | CHAT | PARTIAL | AMBIGUOUS | NONE
    raw: Optional[dict] = None                # dạng đầu ra LLM (MATCH; PARTIAL: phỏng đoán nếu ghép được)
    activation: bool = False                  # đồng ý KÍCH HOẠT (chỉ khi activation=True)
    hold: bool = False                        # người viết bảo chờ / chưa — không làm gì
    reasons: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    candidates: list[dict] = field(default_factory=list)   # [{"raw": …, "activation": bool}] cho hỏi lại
    quote: str = ""
    cats: list[str] = field(default_factory=list)

    @property
    def signal(self) -> bool:
        return bool(self.cats)


def _item_verb(cat: str, it: Mapping, vs: Mapping[str, Iterable[str]]) -> Optional[str]:
    st = str(it.get("state") or "")

    def ok(v: str) -> bool:
        return st in set(vs.get(v, ()))
    if cat in ("APPROVE", "APPROVE_W"):
        return "DUYET" if ok("DUYET") else ("NONE" if st == S_PENDING_VETO else None)
    if cat == "REJECT":
        return next((v for v in ("TUCHOI", "VETO") if ok(v)), None)
    if cat == "VETO":
        return next((v for v in ("VETO", "TUCHOI") if ok(v)), None)
    if cat == "HOAN":
        return "HOAN" if (ok("HOAN") or st in (S_PENDING_APPROVAL, S_PENDING_VETO)) else None
    if cat == "BLOCKUP":                     # = nl_intent._block_up: chờ duyệt → TỪ CHỐI, chờ phủ quyết → PHỦ QUYẾT
        if str(it.get("direction") or "").upper() != "UP":
            return "SKIP"
        order = ("VETO", "TUCHOI") if st == S_PENDING_VETO else ("TUCHOI", "VETO")
        return next((v for v in order if ok(v)), "SKIP")
    if cat == "HOLD":
        return "NONE"
    return None


def _targets(sel: _Sel, items: list[dict], *, taken: set, reasons: list[str]) -> Optional[set]:
    """Tập id của một nhóm chọn. None = mặc định (không chọn). Chọn sai (số không có…) → ghi lý do."""
    by_n = {int(i["n"]): str(i["id"]) for i in items if i.get("n") is not None}
    allids = [str(i["id"]) for i in items]
    out: set = set()
    if sel.ns:
        for x in sorted(sel.ns):
            if x == LAST:
                if by_n:
                    out.add(by_n[max(by_n)])
                continue
            if x not in by_n:
                reasons.append(f"thư không có mục [{x}]")
                continue
            out.add(by_n[x])
    out |= {x for x in sel.ids if x in allids}
    order = [by_n[k] for k in sorted(by_n)]
    for want, part in ((sel.head, order[:sel.head or 0]), (sel.tail, order[-(sel.tail or 1):] if sel.tail else [])):
        if want:
            if want > len(order):
                reasons.append(f"'{want} cái' nhưng thư chỉ có {len(order)} mục")
            out |= set(part)
    for d in sel.dirs:
        out |= {str(i["id"]) for i in items if str(i.get("direction") or "").upper() == d}
    if sel.deictic:
        if len(items) == 1:
            out.add(allids[0])
        else:
            reasons.append("'cái này / cái đó' khi thư có nhiều mục")
    if sel.all:
        if sel.all_count is not None and sel.all_count != len(items):
            reasons.append(f"'cả {sel.all_count}' nhưng thư có {len(items)} mục")
        out |= set(allids) - taken
    if sel.rest:
        rest = set(allids) - taken
        if sel.rest_count is not None and sel.rest_count != len(rest):
            reasons.append(f"'{sel.rest_count} cái còn lại' nhưng còn lại {len(rest)} mục")
        out |= rest
    if sel.empty():
        return None
    return out


_NOT_AFTER_VERB = re.compile(r"(?<!\w)(?:duyet|duyệt|lam|làm|chay|chạy|xu ly|xử lý|xem)\s+not(?!\w)")


def read(text: str, items: Optional[list[dict]] = None, *, verb_state: Optional[Mapping[str, Iterable[str]]] = None,
         activation: bool = False, killed: Optional[bool] = None) -> Read:
    """Đọc tất định MỘT thư (đã bỏ trích dẫn, đã lọc DỪNG HARD). `items` = nl_intent.build_items (n, id, state,
    direction, market, cell, camp). `activation`: thư đang trả lời là thư 2/2 có mã KICHHOAT của chính máy.
    `killed`: sản phẩm đang dừng (chỉ dùng cho câu báo / lựa chọn hỏi lại)."""
    items = list(items or [])
    vs = verb_state or DEFAULT_VERB_STATE
    body = cut_signature(text)
    rd = Read()
    if not body.strip():
        return rd
    # lời cảm ơn / "đã nhận" ở BẤT KỲ đâu trong thư (kể cả dòng cuối bị cắt như chữ ký): "ok" trần + cảm ơn → hỏi lại
    ack = any(u.cat == "CHAT" and u.val == "ack" for u in _Units(prep(text), []).run())
    units = _units(body, items)
    clauses = [_analyze(c) for c in _clauses(units)]
    cats_all: list[str] = []
    for c in clauses:
        cats_all += c.cats
    rd.cats = list(dict.fromkeys(cats_all))
    rd.quote = body
    has_sel = any(not c.sel.empty() or not c.exc.empty() for c in clauses)
    # chữ lạ trong mệnh đề có tín hiệu, hoặc mệnh đề toàn chữ lạ không phải lời chào → chưa chắc (để LLM / hỏi lại)
    flags_unknown = any(c.unknown for c in clauses if (c.cats or not c.sel.empty() or c.amend or c.test or not c.chat))
    if not rd.cats and not has_sel and not any(c.amend or c.test or c.question for c in clauses):
        if any(c.unknown for c in clauses):
            rd.status = "NONE"
        else:
            rd.status = "CHAT"
        return rd
    amb: list[str] = []
    for c in clauses:
        if c.question and (c.cats or not c.sel.empty()):
            continue
        amb += c.amb
    partial = flags_unknown or any(c.amend or c.test for c in clauses) or \
        any(c.question and (c.cats or not c.sel.empty()) for c in clauses) or \
        any(not c.cats and not c.sel.empty() for c in clauses if not c.question)
    live = [c for c in clauses if c.cats and not c.question]
    # "trừ / except / không tính" mà sau đó không chọn được mục nào ("duyệt hết trừ ngân sách", "approve except ads") —
    # ngoại lệ không được bỏ im rồi áp cho hết (NL-SAFETY-2)
    if any(c.has_except and c.exc.empty() for c in clauses if not c.question):
        amb.append("có 'trừ / except' nhưng máy không biết trừ mục nào")
    # tên ký một chữ Viết Hoa Đầu trùng động từ ở dòng cuối ("ok" rồi xuống dòng "Duyệt") — NL-SAFETY-8
    tv = _bare_title_verb(body)
    if tv:
        amb.append(f"dòng cuối '{tv}' có thể là tên người ký — chưa rõ có phải lệnh không")
    # "duyet not cai 2" (không dấu): "nốt" (duyệt NỐT mục 2) hay "not" tiếng Anh (KHÔNG duyệt)? — đọc ngược ý người viết
    # là sai cả khi chiều đó an toàn → hỏi lại
    if _NOT_AFTER_VERB.search(prep(body).lower()):
        amb.append("'not' không dấu ngay sau động từ — 'nốt' (làm nốt) hay 'not' (không)?")
    refuse_cl = [c for c in live if set(c.cats) & {"REJECT", "HOLD", "BLOCKUP", "VETO"} or c.stopq]
    # ---- động từ cấp sản phẩm
    resume = [c for c in live if "RESUME" in c.cats]
    act = [c for c in live if "ACTIVATE" in c.cats]
    if resume and refuse_cl:
        # "chạy lại nhưng chưa phải bây giờ", "chạy lại, không", "không, chạy lại" — kể cả mệnh đề phủ định không có
        # đích (thư báo dừng không có mục): không bao giờ TIẾP TỤC (NL-SAFETY-3)
        amb.append("vừa chạy lại vừa từ chối / chờ — chưa rõ có chạy lại không")
    hoan_amb = [c for c in live if "HOAN_AMB" in c.cats]
    if hoan_amb:
        amb.append("'hoan' không dấu — hoàn lại (trả về như cũ) hay hoãn (để sau)?")
    for c in resume + act:
        if not c.sel.empty():
            amb.append(f"'{_CAT_VI[c.cats[0]]}' áp cho cả sản phẩm nhưng lại kèm mục cụ thể")
    if act and not activation:
        amb.append("kích hoạt bằng câu tự nhiên chỉ nhận khi trả lời ngay trong luồng thư có mã kích hoạt của máy "
                   "(UAC: thư 2/2; ASA: thư cấp mã KICHHOAT)")
    # ---- động từ theo mục
    item_clauses = [c for c in live if set(c.cats) - {"RESUME", "ACTIVATE", "HOAN_AMB"}]
    explicit = [c for c in item_clauses if c.sel.explicit()]
    general = [c for c in item_clauses if not c.sel.explicit() and (c.sel.all or c.sel.rest)]
    default = [c for c in item_clauses if c.sel.empty()]
    assign: dict[str, str] = {}
    except_ids: set = set()
    sel_reasons: list[str] = []

    def put(cat: str, ids: Iterable[str]) -> None:
        for x in ids:
            if x in assign and assign[x] != cat:
                amb.append(f"một mục nhận hai ý ({_CAT_VI.get(assign[x], assign[x])} / {_CAT_VI.get(cat, cat)})")
            assign[x] = cat
    for c in item_clauses:
        ex = _targets(c.exc, items, taken=set(), reasons=sel_reasons)
        if ex:
            except_ids |= ex
    for c in explicit:
        ts = _targets(c.sel, items, taken=set(), reasons=sel_reasons) or set()
        put(c.cats[0], ts - except_ids)
    named = set(assign)                       # mục người viết CHỈ RÕ (số / thị trường / camp / chiều)
    taken = set(assign)
    for c in general:
        ts = _targets(c.sel, items, taken=taken, reasons=sel_reasons) or set()
        put(c.cats[0], ts - except_ids)
    taken = set(assign)
    weak_default = [c for c in default if c.cats == ["APPROVE_W"]]
    strong_default = [c for c in default if c.cats != ["APPROVE_W"]]
    default_cats = {c.cats[0] for c in strong_default}
    candidates: list[dict] = []
    if len(default_cats) > 1:
        amb.append("thư vừa " + " vừa ".join(_CAT_VI.get(x, x) for x in sorted(default_cats)) + " mà không chỉ mục")
        for cat in sorted(default_cats - {"HOLD"}):
            candidates.append({cat: sorted(set(str(i["id"]) for i in items) - except_ids)})
    elif strong_default:
        cat = strong_default[0].cats[0]
        rest = set(str(i["id"]) for i in items) - taken - except_ids
        other = {v for v in assign.values() if v != cat}
        if items and not rest and other:
            # "duyệt tất cả, nhưng khoan" / "Không. Duyệt hết" / "approve all, not now": mệnh đề không chỉ mục còn
            # lại MỒ CÔI (mệnh đề 'hết' đã lấy mọi mục) — không nuốt im ý chờ / từ chối (NL-SAFETY-1)
            amb.append(f"thư vừa {'/'.join(_CAT_VI.get(x, x) for x in sorted(other))} mọi mục vừa "
                       f"'{_CAT_VI.get(cat, cat)}' không chỉ mục")
        elif {"APPROVE", "APPROVE_W"} & other and any(c.bare_neg or "HOLD" in c.cats for c in strong_default):
            # "duyệt cái 1, nhưng khoan" / "Không. Duyệt cái 1": lời phủ định / chờ TRẦN cạnh ý đồng ý → mơ hồ (N-d)
            amb.append(f"thư vừa đồng ý vừa '{_CAT_VI.get(cat, cat)}' không chỉ mục — chưa rõ")
        put(cat, rest)
    for c in weak_default:
        others = {c2.cats[0] for c2 in explicit + general + strong_default if c2.cats}
        if not others and not strong_default:
            rest = set(str(i["id"]) for i in items) - taken - except_ids
            if ack and rest:
                # "ok cảm ơn" / "ok thanks" / "yes, thanks": có thể chỉ là lời báo đã đọc — không duyệt mù (tăng chi)
                amb.append("'ok' kèm lời cảm ơn / đã nhận — có thể chỉ là lời báo đã đọc, chưa rõ có duyệt không")
                candidates.append({"APPROVE": sorted(rest)})
            else:
                put("APPROVE_W", rest)
        elif others == {"APPROVE"} or others == {"APPROVE_W"}:
            continue                                  # "ok, duyệt cái 1": 'ok' chỉ là đệm
        elif default_cats and default_cats != {"APPROVE"}:
            amb.append("'ok' đứng riêng trong thư còn có ý "
                       + "/".join(_CAT_VI.get(x, x) for x in sorted(default_cats)))
            candidates.append({"APPROVE": sorted(set(str(i["id"]) for i in items) - taken - except_ids)})
        elif others:
            amb.append("'ok' đứng riêng trong thư có ý khác chỉ mục cụ thể — chưa rõ có duyệt phần còn lại không")
            base = {cat: sorted(x for x, v in assign.items() if v == cat) for cat in set(assign.values())}
            candidates.append({**base, "APPROVE": sorted(set(str(i["id"]) for i in items) - taken - except_ids)})
            candidates.append(dict(base))
    amb += sel_reasons
    # ---- dựng raw
    by_id = {str(i["id"]): i for i in items}
    intents: dict[str, list] = {}
    inapplicable: dict[str, list] = {}
    for aid, cat in assign.items():
        if cat == "HOAN_AMB":
            continue
        if cat == "HOAN" and aid not in named and str(by_id[aid].get("state")) not in set(vs.get("HOAN", ())):
            continue                          # "hoàn lại" không chỉ mục: chỉ các mục ĐÃ ÁP, không đụng mục đang chờ
        v = _item_verb(cat, by_id[aid], vs)
        if v == "SKIP":
            continue
        if v is None:
            inapplicable.setdefault(cat, []).append(aid)
            continue
        intents.setdefault(v, []).append(aid)
    for cat, ids in inapplicable.items():
        if cat in ("REJECT", "VETO", "HOAN") and not any(intents.get(v) for v in ("TUCHOI", "VETO", "HOAN")):
            ns = ", ".join(f"[{by_id[x].get('n')}]" for x in ids)
            if cat == "REJECT" and all(str(by_id[x].get("state")) == S_APPLIED for x in ids):
                amb.append(f"mục {ns} đã áp — 'không/bỏ' nghĩa là HOÀN LẠI?")
                candidates.append({"HOAN": sorted(ids)})
            else:
                amb.append(f"'{_CAT_VI.get(cat, cat)}' không áp được cho mục {ns} ở trạng thái hiện tại")
        else:
            rd.notes.append(f"'{_CAT_VI.get(cat, cat)}' bỏ qua mục " + ", ".join(f"[{by_id[x].get('n')}]" for x in ids)
                            + " (trạng thái không hợp)")
    for aid in except_ids:
        if aid in by_id and aid not in assign:
            intents.setdefault("NONE", []).append(aid)
    quote = re.sub(r"\s+", " ", body).strip()
    raw_intents = []
    for v in ("DUYET", "TUCHOI", "VETO", "HOAN", "NONE"):
        ids = sorted(intents.get(v, []), key=lambda x: int(by_id[x].get("n") or 0))
        if ids:
            raw_intents.append({"verb": v, "ids": ids, "n": [], "quote": _quote_for(v, live, body, quote),
                                "selector": None, "amend": None})
    if resume and not act:
        raw_intents.append({"verb": "TIEPTUC", "ids": [], "n": [], "quote": _quote_for("TIEPTUC", resume, body, quote),
                            "selector": None, "amend": None})
    rd.hold = any("HOLD" in c.cats for c in live) and not any(v != "NONE" for v in intents) and not resume
    raw = {"schema": SCHEMA, "intents": raw_intents, "stop_signal": False, "ambiguous": False, "confidence": 1.0}
    if activation:
        # KÍCH HOẠT chỉ khi ĐỒNG Ý RÕ (N-d): "kích hoạt" / "đồng ý" / "duyệt" / "chạy đi"… — lời đồng ý yếu ("ok", "được",
        # "good", "dạ") trên thư kích hoạt → hỏi lại (NL-SAFETY-5)
        consent = bool(act) or (not items and any(set(c.cats) & {"APPROVE", "RESUME"} for c in live))
        weak = not consent and not items and any("APPROVE_W" in c.cats for c in live)
        refuse = bool(refuse_cl)
        if (consent or weak) and refuse:
            amb.append("vừa đồng ý vừa từ chối / chờ kích hoạt")
        elif weak:
            amb.append("'ok' / 'được' trên thư kích hoạt chưa đủ rõ — muốn kích hoạt: trả lời 'đồng ý' hoặc "
                       "'kích hoạt'" + (" (thư có lời cảm ơn — có thể chỉ là đã nhận)" if ack else ""))
        elif consent:
            rd.activation = True
            if resume and not act:
                raw["intents"] = [x for x in raw["intents"] if x["verb"] != "TIEPTUC"]
    rd.raw = raw
    for cand in candidates:
        rd.candidates.append({"raw": _raw_from_assign(cand, items, vs, quote), "activation": False})
    if amb:
        rd.status = "AMBIGUOUS"
        rd.reasons = list(dict.fromkeys(amb))
        return rd
    if partial:
        rd.status = "PARTIAL"
        rd.reasons.append("thư còn chữ máy chưa đọc chắc (số tiền / %, test, câu hỏi, từ lạ)")
        return rd
    rd.status = "MATCH"
    return rd


def _quote_for(verb: str, clauses: list[_Clause], body: str, whole: str) -> str:
    """Trích dẫn cho một ý = chữ của mệnh đề sinh ra nó (nl_intent.validate kiểm: có trong thư, không đứng sau phủ
    định)."""
    want = {"DUYET": ("APPROVE", "APPROVE_W"), "TUCHOI": ("REJECT", "BLOCKUP", "VETO"), "VETO": ("VETO", "REJECT",
                                                                                                 "BLOCKUP"),
            "HOAN": ("HOAN",), "TIEPTUC": ("RESUME",)}.get(verb, ())
    ranked = sorted(clauses, key=lambda c: (c.sel.empty(), c.cats in (["APPROVE_W"],)))
    for c in ranked:
        if set(c.cats) & set(want):
            # mệnh đề bắt đầu bằng phủ định → giữ cả phủ định ("không duyệt" là trích dẫn hợp lệ của TỪ CHỐI)
            s = c.start
            for u in c.units:
                if u.cat == "NEG" and u.start < s:
                    s = u.start
            q = body[s:c.end].strip(" ,.;:!?")
            if q:
                return q
    return whole


def _raw_from_assign(assign: Mapping[str, Iterable[str]], items: list[dict], vs: Mapping, quote: str) -> dict:
    by_id = {str(i["id"]): i for i in items}
    out: dict[str, list] = {}
    for cat, ids in assign.items():
        for aid in ids:
            if aid not in by_id:
                continue
            v = _item_verb(cat, by_id[aid], vs)
            if v and v != "SKIP":
                out.setdefault(v, []).append(aid)
    ints = [{"verb": v, "ids": ids, "n": [], "quote": quote, "selector": None, "amend": None}
            for v, ids in out.items() if ids]
    return {"schema": SCHEMA, "intents": ints, "stop_signal": False, "ambiguous": False, "confidence": 1.0}


# ================================================================================================ chọn số khi hỏi lại
_CHOICE_LEAD = r"(?:số|so|chọn|chon|phương án|phuong an|lựa chọn|lua chon|option|choice|cách|cach|ý|y|#)?"
_CHOICE_RE = re.compile(r"^\s*" + _CHOICE_LEAD + r"\s*[\(\[]?\s*(\d{1,2})\s*[\)\]\.]?\s*$", re.I)


def read_choice(text: str, n_options: int) -> Optional[int]:
    """Câu trả lời thư HỎI LẠI: số lựa chọn 1..n_options ("2", "số 2", "chọn 2", "phương án 2", "(2)", "option 2"),
    có thể kèm lời đệm ("2 nhé", "chọn 1 ạ", "1, cảm ơn"). Nhiều số / số ngoài khoảng / chữ khác → None (không đoán)."""
    t = prep(cut_signature(text)).strip()
    if not t or len(t) > 80:
        return None
    t = re.sub(r"(?i)[,.;!]*\s*(?:nhé|nhe|nha|nhá|ạ|a|ak|ah|đi|di|luôn|luon|thanks|thank you|cảm ơn|cám ơn|cam on|"
               r"please|pls|em|anh|chị|chi|bạn|ban)\s*[.!]*\s*$", "", t)
    t = re.sub(r"(?i)[,.;!]*\s*(?:nhé|nhe|nha|nhá|ạ|a|ak|ah|đi|di|luôn|luon)\s*[.!]*\s*$", "", t).strip(" .!,")
    m = _CHOICE_RE.match(t)
    if not m:
        return None
    k = int(m.group(1))
    return k if 1 <= k <= n_options else None


# ================================================================================================ selftest
def selftest() -> int:  # noqa: C901 — bảng ca phẳng
    ok = bad = 0

    def chk(label: str, cond: Any, detail: Any = "") -> None:
        nonlocal ok, bad
        if cond:
            ok += 1
        else:
            bad += 1
            print(f"  FAIL {label}" + (f" — {detail}" if detail != "" else ""))
    A = {k: f"GA-ZZ-20261116-0{k}" for k in range(1, 7)}
    items = [
        {"n": 1, "id": A[1], "state": "PENDING_APPROVAL", "direction": "UP", "market": "M1", "cell": "M1-AND",
         "camp": "ZZ_M1_A"},
        {"n": 2, "id": A[2], "state": "PENDING_APPROVAL", "direction": "UP", "market": "M2", "cell": "M2-AND",
         "camp": "ZZ_M2_A"},
        {"n": 3, "id": A[3], "state": "PENDING_APPROVAL", "direction": "DOWN", "market": "M1", "cell": "M1-IOS",
         "camp": "ZZ_M1_I"},
    ]
    applied = [{"n": 1, "id": A[4], "state": "APPLIED", "direction": "UP", "market": "M1"},
               {"n": 2, "id": A[5], "state": "APPLIED", "direction": "DOWN", "market": "M2"}]

    def verbs(r: Read) -> list:
        return sorted((x["verb"], tuple(x["ids"])) for x in (r.raw or {}).get("intents", []))

    print("1) Đồng ý / từ chối / đa đích (có dấu, không dấu, tiếng Anh, sai chính tả nhẹ)")
    ALL3 = (A[1], A[2], A[3])
    for s in ("ok duyệt hết", "ok duyet het", "Đồng ý", "dong y", "duyệt", "Duyệt hết nhé anh", "approve all",
              "Approved", "yes", "OK", "okkk", "duyt hết", "đồng ý tất cả", "đồng ý cả 3", "DUYET", "go ahead",
              "Chào anh, ok duyệt hết. Cảm ơn", "ok duyệt hết\n\n--\nLuong\n0912 345 678", "ừ", "được", "có",
              "Hoàn toàn đồng ý", "không sao, duyệt đi", "ok thôi", "thôi duyệt đi", "em xin phép duyệt hết ạ",
              "Dạ em duyệt ạ", "cho chạy hết", "đúng rồi, duyệt đi"):
        r = read(s, items)
        chk(f"DUYỆT tất cả: {s!r}", r.status == "MATCH" and verbs(r) == [("DUYET", ALL3)], (r.status, verbs(r),
                                                                                             r.reasons))
    for s, want in (("duyệt 1 và 3", [("DUYET", (A[1], A[3]))]), ("duyet cai 1, cai 3", [("DUYET", (A[1], A[3]))]),
                    ("approve 1,3", [("DUYET", (A[1], A[3]))]), ("duyệt [2]", [("DUYET", (A[2],))]),
                    ("duyệt #2", [("DUYET", (A[2],))]), ("duyệt cái thứ hai", [("DUYET", (A[2],))]),
                    ("ok cái đầu tiên", [("DUYET", (A[1],))]), ("duyệt 1-2", [("DUYET", (A[1], A[2]))]),
                    ("approve the first and the third", [("DUYET", (A[1], A[3]))]),
                    ("duyệt hết trừ cái 2", [("DUYET", (A[1], A[3])), ("NONE", (A[2],))]),
                    ("duyet het tru cai 2", [("DUYET", (A[1], A[3])), ("NONE", (A[2],))]),
                    ("approve all except 2", [("DUYET", (A[1], A[3])), ("NONE", (A[2],))]),
                    ("approve all but 2", [("DUYET", (A[1], A[3])), ("NONE", (A[2],))]),
                    ("đồng ý trừ camp M1", [("DUYET", (A[2],)), ("NONE", (A[1], A[3]))]),
                    ("trừ cái 2 thì duyệt hết", [("DUYET", (A[1], A[3])), ("NONE", (A[2],))]),
                    ("bỏ cái 2", [("TUCHOI", (A[2],))]), ("bo cai 2", [("TUCHOI", (A[2],))]),
                    ("cái thứ 2 thì không, còn lại ok", [("DUYET", (A[1], A[3])), ("TUCHOI", (A[2],))]),
                    ("cai 2 thi khong, con lai ok", [("DUYET", (A[1], A[3])), ("TUCHOI", (A[2],))]),
                    ("duyệt 1 và 3, bỏ cái 2", [("DUYET", (A[1], A[3])), ("TUCHOI", (A[2],))]),
                    ("duyệt 1 và bỏ 2", [("DUYET", (A[1],)), ("TUCHOI", (A[2],))]),
                    ("bỏ cái 2, duyệt", [("DUYET", (A[1], A[3])), ("TUCHOI", (A[2],))]),
                    ("reject 2", [("TUCHOI", (A[2],))]), ("từ chối hết", [("TUCHOI", ALL3)]),
                    ("không", [("TUCHOI", ALL3)]), ("No", [("TUCHOI", ALL3)]), ("không duyệt", [("TUCHOI", ALL3)]),
                    ("không đồng ý cái 1", [("TUCHOI", (A[1],))]), ("đừng duyệt cái 1", [("TUCHOI", (A[1],))]),
                    ("don't approve 1", [("TUCHOI", (A[1],))]), ("không được duyệt", [("TUCHOI", ALL3)]),
                    ("thôi", [("TUCHOI", ALL3)]), ("hủy hết", [("TUCHOI", ALL3)]),
                    ("cái giảm thì ok, cái tăng không", [("DUYET", (A[3],)), ("TUCHOI", (A[1], A[2]))]),
                    ("duyệt camp M2", [("DUYET", (A[2],))]), ("duyệt M1-AND", [("DUYET", (A[1],))]),
                    ("ok cái cuối", [("DUYET", (A[3],))]), ("phủ quyết cái 1", [("TUCHOI", (A[1],))]),
                    ("đừng tăng nữa", [("TUCHOI", (A[1], A[2]))]), ("dont increase", [("TUCHOI", (A[1], A[2]))]),
                    ("không tăng cái 2", [("TUCHOI", (A[2],))]),
                    ("duyệt cái 1 thôi", [("DUYET", (A[1],))])):
        r = read(s, items)
        chk(f"{s!r} → {want}", r.status == "MATCH" and verbs(r) == sorted(want), (r.status, verbs(r), r.reasons))

    print("2) Phủ định / chờ không bao giờ thành đồng ý")
    for s in ("chưa duyệt", "khoan", "khoan đã", "để mai tính", "chưa", "để sau nhé", "wait", "not yet",
              "chua duyet", "đừng vội", "hoãn lại", "duyệt thì chưa", "chờ đã"):
        r = read(s, items)
        chk(f"CHỜ (không làm gì): {s!r}", r.status == "MATCH" and all(v == "NONE" for v, _ in verbs(r)) and r.hold,
            (r.status, verbs(r), r.reasons))
    for s in ("ok nhưng khoan", "ok, nhưng chưa duyệt", "duyệt đi, à mà thôi khoan", "ok, không", "ok không",
              "đồng ý nhưng đừng", "yes no", "ok, bỏ cái 2", "duyệt 1 hoặc 3", "duyệt cái 7", "đừng bỏ cái 2",
              "cái 2 duyệt cái 1", "duyệt cái này"):
        r = read(s, items)
        chk(f"MƠ HỒ (hỏi lại): {s!r}", r.status == "AMBIGUOUS" and r.reasons, (r.status, verbs(r), r.reasons))
    chk("'ok, bỏ cái 2' → lựa chọn: (bỏ 2 + duyệt còn lại) / (chỉ bỏ 2)",
        len(read("ok, bỏ cái 2", items).candidates) == 2)
    for s in ("không duyệt cái nào", "đừng chạy"):
        r = read(s, items)
        chk(f"phủ định không ra DUYỆT: {s!r}", not any(v == "DUYET" for v, _ in verbs(r)), (r.status, verbs(r)))

    print("3) Hoàn / tiếp tục / kích hoạt")
    for s in ("hoàn lại", "quay về như cũ", "rollback", "undo cái 1", "hoan tac", "hoàn lại cái 1", "HOAN"):
        r = read(s, applied)
        want_ids = (A[4],) if "1" in s else (A[4], A[5])
        chk(f"HOÀN: {s!r}", r.status == "MATCH" and verbs(r) == [("HOAN", want_ids)], (r.status, verbs(r), r.reasons))
    chk("'hoàn thành' không phải HOÀN", read("hoàn thành rồi", applied).status != "MATCH"
        or verbs(read("hoàn thành rồi", applied)) == [])
    chk("'hoan lai' không dấu → mơ hồ (hoàn hay hoãn)", read("hoan lai", applied).status == "AMBIGUOUS")
    chk("'không' trên biên nhận đã áp → hỏi lại kèm phương án HOÀN",
        read("không", applied).status == "AMBIGUOUS" and read("không", applied).candidates)
    for s in ("tiếp tục", "chạy lại đi", "chay lai", "resume", "ok chạy lại", "tiep tuc nhe", "TIEPTUC",
              "cho chạy lại nhé anh"):
        r = read(s, [])
        chk(f"TIẾP TỤC: {s!r}", r.status == "MATCH" and verbs(r) == [("TIEPTUC", ())], (r.status, verbs(r), r.reasons))
    for s in ("chưa chạy lại", "đừng chạy lại", "khoan chạy lại"):
        r = read(s, [])
        chk(f"không TIẾP TỤC: {s!r}", verbs(r) == [] and r.status in ("MATCH", "AMBIGUOUS"), (r.status, verbs(r)))
    chk("tiếp tục kèm số mục → mơ hồ", read("chạy lại cái 2", items).status == "AMBIGUOUS")
    for s in ("đồng ý", "kích hoạt đi", "Kích hoạt", "yes, activate", "ok kích hoạt", "kich hoat", "KICHHOAT",
              "đồng ý, cảm ơn"):
        r = read(s, [], activation=True)
        chk(f"KÍCH HOẠT trong luồng 2/2: {s!r}", r.status == "MATCH" and r.activation and verbs(r) == [],
            (r.status, r.activation, r.reasons))
    for s in ("không", "chưa kích hoạt", "khoan", "đừng kích hoạt", "ok nhưng khoan", "ok", "good", "dạ", "yes",
              "ok à", "kích hoạt rồi à", "ok but not now", "yes but not now", "đồng ý, nhưng chưa", "ok cảm ơn"):
        r = read(s, [], activation=True)
        chk(f"KHÔNG kích hoạt: {s!r}", not r.activation, (r.status, r.reasons))
    r = read("kích hoạt đi", items)
    chk("kích hoạt NGOÀI luồng 2/2 → mơ hồ, không kích hoạt", r.status == "AMBIGUOUS" and not r.activation, r.reasons)

    print("4) Phần chưa đọc chắc → để LLM (PARTIAL), chào hỏi → CHAT")
    for s in ("camp M2 chỉ tăng 10% thôi, mấy cái kia duyệt", "duyệt nhưng giảm còn 50 USD",
              "test thử nội dung AI ở M2",
              "sao lại tăng nhiều thế?", "duyệt cái 1 vì CPI tốt", "Camp Facebook tháng này lỗ, xem lại", "cái 2"):
        r = read(s, items)
        chk(f"PARTIAL: {s!r}", r.status == "PARTIAL", (r.status, verbs(r), r.reasons))
    for s in ("Cảm ơn anh", "thanks!", "Hi team", ""):
        chk(f"CHAT/không tín hiệu: {s!r}", read(s, items).status in ("CHAT", "NONE"), read(s, items).status)
    chk("chữ lạ hoàn toàn → NONE", read("abc xyz", items).status == "NONE")

    print("5) Lọc chữ nhạy cảm + chữ ký + chọn số")
    s = scrub("liên hệ a.b@corp.example.vn hoặc 0912 345 678, +84 912345678, mã ABCDEFGHJK, https://x.test/a")
    chk("scrub: email / sđt / mã / link", "@" not in s and "0912" not in s and "ABCDEFGHJK" not in s
        and "x.test" not in s
        and "[email]" in s and "[sđt]" in s and "[mã]" in s, s)
    chk("scrub giữ số tiền / %", scrub("lên 150.000.000 đ, tăng 10%") == "lên 150.000.000 đ, tăng 10%")
    ex = excerpt("ok duyệt hết " * 40 + " lh a@b.vn")
    chk("excerpt ≤ 200 ký tự, không email", len(ex) <= 200 and "@" not in ex, len(ex))
    chk("cắt chữ ký", cut_signature("ok duyệt\n\nTrân trọng,\nLương\n0912345678") == "ok duyệt"
        and cut_signature("Duyệt hết\nLuong Than") == "Duyệt hết", cut_signature("Duyệt hết\nLuong Than"))
    for s in ("ok\nThanks, bỏ cái 2 nhé", "duyệt hết\nCảm ơn, nhưng trừ cái 3", "ok\nBỏ Cái Hai"):
        chk(f"KHÔNG cắt phần có lệnh: {s!r}", cut_signature(s) == s, cut_signature(s))
    r = read("ok\nThanks, bỏ cái 2 nhé", items)
    chk("'ok' + dòng 'Thanks, bỏ cái 2' → không duyệt mù cả thư (mơ hồ, hỏi lại)", r.status == "AMBIGUOUS", r.status)
    for s in ("Cảm ơn anh\nHuy", "Thanks\nDuyên", "Cảm ơn\nVang"):
        chk(f"tên người ký cuối thư không thành lệnh: {s!r}", read(s, items).status == "CHAT", (read(s, items).status,
                                                                                              verbs(read(s, items))))
    chk("'Hủy' (có dấu) ở dòng cuối vẫn là lệnh; 'duyt' thường vẫn sửa chính tả", read("Hủy", items).status == "MATCH"
        and verbs(read("duyt", items)) == [("DUYET", ALL3)])
    for s in ("duyet cho anh", "duyệt cho anh nhé"):
        chk(f"'cho' không phải phủ định: {s!r}", verbs(read(s, items)) == [("DUYET", ALL3)], verbs(read(s, items)))
    for s, st in (("chờ", "HOLD"), ("chớ duyệt", "REJECT"), ("ờ", "APPROVE_W"), ("ổn", "APPROVE_W")):
        chk(f"đúng dấu thắng: {s!r} → {st}", st in read(s, items).cats, read(s, items).cats)
    chk("'da' không dấu đứng riêng không phải 'dạ' (không duyệt)", verbs(read("da", items)) == [])
    for s in ("ok cảm ơn", "ok thanks", "yes, thanks", "Ok cam on anh", "ok\nCảm ơn anh"):
        r = read(s, items)
        chk(f"'ok' trần + lời cảm ơn → HỎI LẠI (có thể chỉ là đã nhận), lựa chọn = duyệt hết: {s!r}",
            r.status == "AMBIGUOUS" and not verbs(r) and r.candidates, (r.status, verbs(r), r.reasons))
    for s in ("ok chạy đi, cảm ơn", "duyệt hết, thanks", "Hi anh, ok nhé", "ok\nTrân trọng"):
        chk(f"đồng ý rõ / lời chào (không phải cảm ơn) → vẫn DUYỆT: {s!r}", verbs(read(s, items)) == [("DUYET", ALL3)],
            (read(s, items).status, verbs(read(s, items))))
    chk("thư kích hoạt: 'ok' / 'ok cảm ơn' (đồng ý yếu) → hỏi lại; 'đồng ý, cảm ơn' → kích hoạt (NL-SAFETY-5)",
        read("ok cảm ơn", [], activation=True).status == "AMBIGUOUS"
        and read("ok", [], activation=True).status == "AMBIGUOUS"
        and read("đồng ý, cảm ơn", [], activation=True).activation)
    chk("'đã xem' / 'noted' → lời báo đã đọc, không việc", read("đã xem", items).status == "CHAT"
        and read("Noted, thanks", items).status == "CHAT", (read("đã xem", items).status,
                                                           read("Noted, thanks", items).status))
    for s, want in (("1", 1), ("2", 2), ("số 2", 2), ("chọn 3 nhé", 3), ("phương án 1", 1), ("(2)", 2), ("2.", 2),
                    ("option 2", 2), ("4", None), ("1 và 2", None), ("duyệt cái 1", None), ("0", None), ("", None),
                    ("Chọn 1 ạ", 1)):
        chk(f"read_choice {s!r} → {want}", read_choice(s, 3) == want, read_choice(s, 3))
    chk("go_words: 'dừng nhưng ok duyệt' có ý đồng ý; 'dừng, không duyệt' không", go_words("dừng nhưng ok duyệt")
        and not go_words("dừng, không duyệt"), (go_words("dừng nhưng ok duyệt"), go_words("dừng, không duyệt")))
    chk("wants_rollback: 'dừng và hoàn lại như cũ' có; 'dừng, đừng hoàn' / 'dừng, hoàn tất rồi' không",
        wants_rollback("dừng và hoàn lại như cũ") and not wants_rollback("dừng, đừng hoàn")
        and not wants_rollback("dừng lại, hoàn tất rồi"))

    print("6) Hồi quy an toàn 16/11 (NL-SAFETY-1/2/3/5/6/7/8/9/11): không bao giờ thành đồng ý / chạy lại mù")
    for s in ("duyệt tất cả, nhưng khoan", "duyệt hết, nhưng chờ chút", "approve all, not now", "approve all. no",
              "chờ đã, đồng ý tất cả", "wait, approve all", "not yet. approve all", "khoan, duyệt hết", "chưa, duyệt hết",
              "Không. Duyệt hết", "không duyệt. duyệt hết", "từ chối. duyệt hết", "duyệt hết. không",
              "duyệt cái 1, nhưng khoan",
              # NL-SAFETY-2: 'trừ / except / but not' không chọn được mục
              "ok but not now", "yes but not now", "approve but not now", "approve all but not now",
              "duyệt hết trừ ngân sách", "duyệt trừ camp", "approve all except budgets", "approve except ads",
              "duyệt hết trừ", "ok, không tính",
              # NL-SAFETY-5 / 11: câu hỏi không có "?"
              "ok à", "đồng ý à", "Can you approve", "can you approve all", "duyệt hả anh", "có nên duyệt không",
              "co nen duyet khong", "duyệt hết không", "Should we approve them",
              # NL-SAFETY-8: tên ký trùng động từ có dấu
              "Noted\nDuyệt", "Thanks\nDuyệt", "Cảm ơn anh\n\nDuyệt", "ok\nDuyệt",
              # NL-SAFETY-9: 'đừng / không chạy nữa' không chỉ mục
              "đừng chạy nữa", "không chạy nữa", "không cho chạy nữa",
              # NL-SAFETY-6: '2 cái / 2 mục' trần
              "duyệt 2 mục", "duyệt 2 cái",
              # NL-SAFETY-7: dòng xen kẽ không gắn được mục (dấu của commands.split_quoted)
              "[?] ok"):
        r = read(s, items)
        chk(f"KHÔNG DUYỆT mù (mơ hồ / hỏi / để LLM): {s!r}", r.status != "MATCH" and not r.activation,
            (r.status, verbs(r), r.reasons))
    for s in ("chạy lại nhưng chưa phải bây giờ", "chạy lại nhưng không phải bây giờ", "ok chạy lại nhưng không",
              "chạy lại, không", "không, chạy lại", "resume but not now", "chạy lại à", "chạy lại rồi à",
              "tiếp tục à", "đã chạy lại", "chạy lại không", "Can you resume", "resume, not now"):
        r = read(s, [], killed=True)
        chk(f"KHÔNG TIẾP TỤC: {s!r}", r.status != "MATCH", (r.status, verbs(r), r.reasons))
    r = read("chạy lại, bỏ cái 2", items, killed=True)
    chk("chạy lại + từ chối mục → mơ hồ (không TIẾP TỤC mù)", r.status == "AMBIGUOUS", (r.status, r.reasons))
    five = [{"n": k, "id": f"GA-ZZ-20261116-1{k}", "state": "PENDING_APPROVAL", "direction": "UP"} for k in range(1, 6)]
    F = {k: f"GA-ZZ-20261116-1{k}" for k in range(1, 6)}
    for s, want in (("bỏ 2 cái cuối, còn lại duyệt", [("DUYET", (F[1], F[2], F[3])), ("TUCHOI", (F[4], F[5]))]),
                    ("duyệt 2 cái cuối", [("DUYET", (F[4], F[5]))]),
                    ("duyệt 3 cái đầu", [("DUYET", (F[1], F[2], F[3]))]),
                    ("duyệt hai cái cuối", [("DUYET", (F[4], F[5]))]),
                    ("bỏ cái 2; 4 cái còn lại duyệt", [("DUYET", (F[1], F[3], F[4], F[5])), ("TUCHOI", (F[2],))])):
        r = read(s, five)
        chk(f"số LƯỢNG trước danh từ đếm: {s!r} → {want}", r.status == "MATCH" and verbs(r) == sorted(want),
            (r.status, verbs(r), r.reasons))
    r = read("bỏ cái 2; 2 cái còn lại duyệt", five)
    chk("'2 cái còn lại' mà còn 4 mục → mơ hồ", r.status == "AMBIGUOUS", (r.status, r.reasons))
    # "nốt" (làm nốt) gập dấu ra "not": có dấu → không phải phủ định; không dấu ngay sau động từ → hỏi lại (gate5)
    r = read("duyệt nốt cái 2", five)
    chk("'duyệt nốt cái 2' → DUYỆT [2] (nốt ≠ not)", r.status == "MATCH" and verbs(r) == [("DUYET", (F[2],))],
        (r.status, verbs(r), r.reasons))
    r = read("duyệt nốt", five)
    chk("'duyệt nốt' → DUYỆT (không thành TỪ CHỐI)", r.status == "MATCH" and [v for v, _ in verbs(r)] == ["DUYET"],
        (r.status, verbs(r)))
    for s in ("duyet not cai 2", "duyet not", "chay not di"):
        r = read(s, five)
        chk(f"'not' không dấu sau động từ → mơ hồ, không áp: {s!r}", r.status == "AMBIGUOUS", (r.status, r.reasons))
    for s, want in (("do not approve 2", [("TUCHOI", (F[2],))]), ("approve 1, not 2", [("DUYET", (F[1],)),
                                                                                       ("TUCHOI", (F[2],))])):
        r = read(s, five)
        chk(f"'not' tiếng Anh vẫn là phủ định: {s!r}", r.status == "MATCH" and verbs(r) == sorted(want),
            (r.status, verbs(r)))
    r = read("duyệt 7 cái cuối", five)
    chk("'7 cái cuối' khi thư có 5 mục → mơ hồ", r.status == "AMBIGUOUS", (r.status, r.reasons))
    for s in ("Noted\nHoàn", "Thanks\nHoàn", "ok\nHoàn"):
        r = read(s, applied)
        chk(f"tên ký 'Hoàn' không thành HOÀN (tăng chi trở lại): {s!r}", r.status != "MATCH", (r.status, verbs(r)))
    chk("cắt tên ký sau 'Noted' / dòng trống kể cả khi trùng động từ có dấu",
        cut_signature("Noted\nDuyệt") == "Noted" and cut_signature("duyệt hết\n\nHoàn") == "duyệt hết",
        (cut_signature("Noted\nDuyệt"), cut_signature("duyệt hết\n\nHoàn")))
    for s, want in (("approve all but 2", [("DUYET", (A[1], A[3])), ("NONE", (A[2],))]),
                    ("duyệt hết, cảm ơn", [("DUYET", ALL3)]), ("bỏ cái 2, duyệt", [("DUYET", (A[1], A[3])),
                                                                                  ("TUCHOI", (A[2],))]),
                    ("duyệt thì không", [("TUCHOI", ALL3)]), ("duyệt cái 1 thôi", [("DUYET", (A[1],))])):
        r = read(s, items)
        chk(f"vẫn hiểu rõ (không hồi quy): {s!r}", r.status == "MATCH" and verbs(r) == sorted(want),
            (r.status, verbs(r), r.reasons))
    chk("stop_hint: 'đừng chạy nữa' / 'tắt thông báo' / 'turn it off pls' có; 'duyệt hết' không",
        stop_hint("đừng chạy nữa") and stop_hint("tắt thông báo") and stop_hint("turn it off pls")
        and not stop_hint("duyệt hết"))

    print(f"nl_rules selftest: {ok}/{ok + bad} ĐẠT" if not bad else f"nl_rules selftest: {ok}/{ok + bad} — ĐỎ")
    return 0 if not bad else 1


def main(argv: Optional[list[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Luật cụm từ tất định hiểu câu trả lời thư Autopilot (lõi chung)")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--read", metavar="TEXT", help="đọc thử một câu (không mục)")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.read is not None:
        r = read(a.read, [])
        print(r.status, r.raw, r.reasons, r.activation)
        return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
