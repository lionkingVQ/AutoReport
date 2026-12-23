"""copy_gate — bộ kiểm CHỮ QUẢNG CÁO tất định (SPEC v2 §E, rep_35 §6 bước 4). Chủ: decide (writer chạy lại).

Chữ do LLM viết (copygen) là DỮ LIỆU KHÔNG TIN CẬY: nó chỉ thành tham số ghi khi qua cổng này (thuần Python, không
LLM) — ở lượt lập kế hoạch (`pick`) VÀ lần nữa ngay trong writer (`writer_check`, phòng thủ hai lớp). Không chứa mã
sản phẩm, thuật ngữ hay thị trường nào: mọi thứ đọc lúc chạy từ

- `config/brand_safety_lexicon.json`   bộ từ brand safety dùng chung, đa ngôn ngữ (thiếu/hỏng → TỪ CHỐI mọi dòng);
- `control.product_core`               chủ đề cốt lõi (thuật ngữ = anchor theo ngôn ngữ) + `forbidden_terms` + tên đối
                                       thủ/app anh em (tự trừ qua asa_portfolio) — thiếu/hỏng → TỪ CHỐI;
- `control.copy_policy`                anchor_terms / brand_terms / banned_terms / number_whitelist theo sản phẩm —
                                       thiếu → TỪ CHỐI (không lùi về sản phẩm khác).

Một dòng QUA khi (rep_35 §6 bước 4): không ký tự điều khiển / zero-width / đổi chiều chữ (U+202A–E, U+2066–9) /
xuống dòng / emoji / URL / @ / số điện thoại; không `!!` `??`; chữ HOA ≤ caps_max_share; độ rộng ≤ 30 (HEADLINE) / 90
(DESCRIPTION) với chữ Đông Á rộng = 2; ngôn ngữ (do bộ nhận chữ viết quyết định, không do LLM) đúng ngôn ngữ đích;
chứa ≥ 1 anchor của ngôn ngữ đó (giữ đặc tính cốt lõi); không trúng bộ từ brand safety / banned / chữ cấm của
product_core / tên đối thủ hay app anh em; mọi token số nằm trong number_whitelist; không trùng (sau chuẩn hoá) dòng
anh em, dòng đang gỡ, hay dòng từng bị hoàn / bị từ chối; độ phủ chủ đề cốt lõi của camp sau thay ≥ tối thiểu hoặc
tăng (core_text.text_write_check). Chọn ứng viên ĐẦU TIÊN qua cổng theo thứ tự đầu ra — LLM không tự xếp hạng.

SPEC v3 §C.4.1 mục 6 — chữ theo KEY CONTENT (K) của ad group (product_core v2 `content_themes`). Ngữ cảnh có K
(`build_context(..., k=…)`, `check_line`, `check_ad_group`, `new_ad_group_check`, `writer_check(..., ad_group_id=…)`):
- 6.1 K = `ad_groups[].key_content` của ad group chứa dòng; ad group chưa khai → không thay; `mixed` → hành vi v2.
  Camp không khai `ad_groups` → hành vi v2 nguyên vẹn (`ad_group_anchor`).
- 6.2 ngôn ngữ = `language` đã khai; ngôn ngữ trội của dòng anh em phải trùng, lệch → không thay.
- 6.3 thuật ngữ K đòi theo ĐỘ PHỦ CẢ AD GROUP (`check_ad_group`), không theo từng dòng: một dòng đơn lẻ không bắt buộc
  mang K, và (khi K không chứa chủ đề cốt lõi) không bắt buộc mang thuật ngữ cốt lõi.
- 6.4 mỗi dòng: không mang content theme ngoài K ∪ compatible_with(K) (`FOREIGN_THEME`; theme `exclusive: false` không
  tính), cộng mọi phép v2 (bộ từ brand safety, banned, chữ cấm product_core, tên đối thủ / app anh em…). Thuật ngữ cốt
  lõi được phép trừ khi `content_theme_rules.core_terms_allowed_in_content_lines` = false (`CORE_TERM`).
- 6.5 dưới mức tối thiểu thì độ phủ K phải TĂNG (không gỡ dòng mang K làm tụt dưới mức); ad group mới đủ mức ngay.
- 6.6 ràng buộc chủ đề cốt lõi (`core_themes[].uac.min_text_assets`) chỉ áp khi K chứa chủ đề cốt lõi, ad group mixed
  (v2), hoặc mức cấp camp của camp role core; camp thematic / test không bị ép chữ cốt lõi.
- 6.8 `number_whitelist` của chủ đề K gộp vào `copy_policy.number_whitelist`.
Test (§D.3, W27): thuật ngữ K truyền thẳng (`terms`, từ dòng TEST_PLAN trên sổ), so ĐÚNG hoa / thường khi là chữ nguyên
văn người đưa; độ phủ tính bằng chính các thuật ngữ đó. Đọc lỗi (thiếu bộ từ / product_core / copy_policy / tên đối thủ,
K chưa khai, K không có thuật ngữ cho ngôn ngữ đích) = TỪ CHỐI.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

LEXICON_REL = ("config", "brand_safety_lexicon.json")
TEXT_MAX_WIDTH = {"HEADLINE": 30, "DESCRIPTION": 90}     # = google_ads_update.TEXT_MAX_WIDTH (selftest đối chiếu)
TEXT_LIST_LEN = 5
DEFAULT_CAPS_MAX_SHARE = 0.5
TEXT_FIELDS = tuple(TEXT_MAX_WIDTH)                    # ("HEADLINE", "DESCRIPTION")
# Độ phủ K tối thiểu của một ad group khi chủ đề K không khai `uac.min_text_assets_per_ad_group` (hoặc khai toàn 0):
# ad group mang K mà không có dòng nào nói K là sai mục đích (SPEC v3 W27) — mức sàn, không phải ngưỡng tinh chỉnh.
DEFAULT_MIN_COVER = {"HEADLINE": 1, "DESCRIPTION": 1}

_CTRL_RE = re.compile(r"[\x00-\x1f\x7f-\x9f]")
_ZW_RE = re.compile(r"[​-‏  ‪-‮⁠-⁤⁦-⁩﻿]")
_EMOJI_RE = re.compile("[\U0001F000-\U0001FAFF\U00002600-\U000027BF\U0001F900-\U0001F9FF️⃣]")
_URL_RE = re.compile(r"(https?://|www\.|\b[a-z0-9-]+\.(com|net|org|io|app|vn|jp|me|ly|co)\b)", re.I)
_PHONE_RE = re.compile(r"(\+?\d[\d\s().-]{7,}\d)")
_NUM_RE = re.compile(r"[#№]?[0-9A-Za-z]*\d[0-9A-Za-z]*(?:[.,]\d+)*\s*[%％]?")    # cả token chứa số (vd N5, 100%)
_REPEAT_RE = re.compile(r"[!！]{2,}|[?？]{2,}")
_VI_RE = re.compile(r"[ăâđêôơưĂÂĐÊÔƠƯ]|[̀-̣]|[àáạảãầấậẩẫằắặẳẵèéẹẻẽềếệểễìíịỉĩòóọỏõồốộổỗờớợởỡùúụủũừứựửữỳýỵỷỹ]",
                    re.I)
_DE_RE = re.compile(r"[äöüßÄÖÜ]")
# Chữ Hán CHỈ có ở một dạng (giản thể ↔ phồn thể) — bảng cặp thường gặp, dùng cho mọi sản phẩm: dòng nhắm zh-Hant
# (hoặc TW/HK/MO) chứa chữ chỉ-giản-thể → sai hệ chữ, và ngược lại. Không đầy đủ, nhưng chặn được lỗi phổ biến nhất
# (LLM viết giản thể cho ad phồn thể); anchor cũng chỉ lấy đúng biến thể (anchors_for).
_HANS_ONLY = frozenset("万与专业东两个为义乐习书买从们价优会体关写剧务动区华单卖历发号听国场声学实对帮应开戏无时机来极欢气汇汉满点热爱现电确简级线练网脑视览认让记讲证识词译试话语说读课费车边达过还这进选释长门问间阅难韩页频题鲜")  # agnostic-ok: bảng hệ chữ Unicode, dùng cho mọi sản phẩm
_HANT_ONLY = frozenset("來個們價優兩劇動務匯區問單國場學實寫專對幫從愛應戲時書會東業極樂機歡歷氣準滿漢為無熱現發確簡級網線練義習聲聽腦與華萬號視覽記詞試話認語說課講證識譯讀讓買費賣車這進過達選還邊釋長門開間閱關難電韓頁頻題體鮮點")  # agnostic-ok: bảng hệ chữ Unicode, dùng cho mọi sản phẩm
_HANT_TAGS = frozenset({"hant", "tw", "hk", "mo"})
_HANS_TAGS = frozenset({"hans", "cn", "sg"})


def _zh_variant(lang: str) -> Optional[str]:
    """'hant' | 'hans' | None (mã zh không nói biến thể)."""
    tags = set(str(lang or "").strip().lower().replace("_", "-").split("-")[1:])
    if tags & _HANT_TAGS:
        return "hant"
    if tags & _HANS_TAGS:
        return "hans"
    return None


# ----------------------------------------------------------------------------- chuẩn hoá / đo
def normalize(text: Any) -> str:
    """NFKC + gộp khoảng trắng + bỏ đầu/cuối (giữ hoa/thường — dòng gửi Google)."""
    s = unicodedata.normalize("NFKC", str(text or ""))
    return re.sub(r"[ \t]+", " ", s).strip()


def key(text: Any) -> str:
    """Khoá so trùng: NFKC + casefold + gộp khoảng trắng."""
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", str(text or "")).casefold()).strip()


def width(text: Any) -> int:
    """Độ rộng theo luật Google: ký tự Đông Á rộng (W/F) = 2, còn lại = 1."""
    return sum(2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1 for ch in str(text or ""))


def scripts_of(text: str) -> set[str]:
    out: set[str] = set()
    for ch in text:
        o = ord(ch)
        if 0x3040 <= o <= 0x30FF or 0x31F0 <= o <= 0x31FF or 0xFF66 <= o <= 0xFF9F:
            out.add("kana")  # agnostic-ok: tên hệ chữ Unicode / mẫu chữ thử, dùng cho mọi ngôn ngữ
        elif 0x4E00 <= o <= 0x9FFF or 0x3400 <= o <= 0x4DBF or 0xF900 <= o <= 0xFAFF:
            out.add("han")
        elif 0xAC00 <= o <= 0xD7AF or 0x1100 <= o <= 0x11FF or 0x3130 <= o <= 0x318F:
            out.add("hangul")
        elif 0x0E00 <= o <= 0x0E7F:
            out.add("thai")
        elif ch.isalpha() and (o < 0x0250 or 0x1E00 <= o <= 0x1EFF):
            out.add("latin")
        elif ch.isalpha():
            out.add("other")
    return out


def _base(lang: str) -> str:
    return str(lang or "").strip().lower().split("-")[0]


# structure R3: các ngôn ngữ chữ Latin dùng chung một luật chữ viết → camp khai cả `en` lẫn `id` thì mọi dòng khớp cả
# hai (dominant_language hoà → không thay được chữ; ad group `id` nhận dòng tiếng Anh). Tách bằng TỪ CHỨC NĂNG phổ thông
# của từng ngôn ngữ (không phải từ của sản phẩm nào): dòng có từ của ngôn ngữ KHÁC mà không có từ của chính nó → không
# khớp. Dòng không có từ nào trong hai bảng → như cũ (chỉ luật chữ viết).
_LATIN_MARKERS: dict[str, frozenset[str]] = {
    "en": frozenset({"the", "and", "for", "with", "your", "you", "every", "best", "free", "now", "learn", "easy",
                     "fast", "new", "more", "today", "try", "from", "this", "our", "all", "get", "to", "of", "in",
                     "is", "are", "anytime", "anywhere", "a", "an", "on", "at", "by", "it", "can", "will", "my", "we",
                     "how", "daily"}),
    "id": frozenset({"yang", "dan", "untuk", "dengan", "dari", "ini", "itu", "adalah", "tidak", "bisa", "lebih",
                     "terbaik", "mudah", "gratis", "setiap", "hari", "kamu", "anda", "kami", "belajar", "bahasa",
                     "sekarang", "semua", "cara", "dalam", "akan", "juga", "atau", "sangat", "cepat", "lengkap", "di",
                     "ke", "pada", "bagi", "harian", "baru", "lagi", "tanpa", "mulai", "sudah", "kita", "ada", "agar"}),
}
_LATIN_MARKERS["ms"] = _LATIN_MARKERS["id"]
_MARKER_WORD_RE = re.compile(r"[a-z]+")


def _marker_foreign(text: str, b: str) -> bool:
    """Dòng có từ chức năng của một ngôn ngữ Latin KHÁC (trong bảng) mà không có từ nào của chính `b`."""
    own = _LATIN_MARKERS.get(b)
    if own is None:
        return False
    words = set(_MARKER_WORD_RE.findall(str(text or "").lower()))
    if words & own:
        return False
    return any(words & ws for lg, ws in _LATIN_MARKERS.items() if ws is not own)


# structure R3 (vòng chốt): ngôn ngữ chữ Latin CHỈ tách được bằng từ chức năng (vi có dấu riêng → không thuộc nhóm này)
LATIN_FW_LANGS = frozenset({"en", "id", "ms", "tl", "fil", "es", "pt", "fr", "it", "nl", "de"})


def latin_strict(langs: Iterable[Any]) -> bool:
    """Tập ngôn ngữ khai có ≥ 2 ngôn ngữ chữ Latin chỉ tách được bằng từ chức năng → mọi dòng chữ Latin phải có BẰNG
    CHỨNG DƯƠNG của ngôn ngữ đích (structure R3)."""
    return len({_base(x) for x in langs or () if _base(x) in LATIN_FW_LANGS}) >= 2


def control_languages(control: Any) -> list[str]:
    """Ngôn ngữ khai trên MỌI camp của control (text_languages ∪ language của ad group) — dùng khi lời gọi không nói camp."""
    out: list[str] = []
    for camp in (getattr(control, "campaigns", None) or {}).values():
        out.extend(str(x) for x in getattr(camp, "text_languages", None) or [] if x)
        out.extend(str(getattr(ag, "language", "") or "") for ag in getattr(camp, "ad_groups", None) or ()
                   if getattr(ag, "language", None))
    return out


def latin_strict_of(control: Any, camp_languages: Optional[Iterable[Any]] = None) -> bool:
    """latin_strict theo ngôn ngữ của camp nếu biết camp, không thì theo mọi ngôn ngữ khai trên control (an toàn hơn)."""
    return latin_strict(camp_languages if camp_languages is not None else control_languages(control))


def _latin_positive(text: str, b: str) -> bool:
    own = _LATIN_MARKERS.get(b)
    return own is not None and bool(set(_MARKER_WORD_RE.findall(str(text or "").lower())) & own)


def language_ok(text: str, lang: str, strict: bool = False) -> bool:
    """Chữ viết của dòng khớp ngôn ngữ đích (tất định, không LLM). Ngôn ngữ chưa biết → False (từ chối). Ngôn ngữ chữ
    Latin có bảng từ chức năng (en / id / ms) còn kiểm thêm từ của ngôn ngữ khác (structure R3). `strict` (camp / sản
    phẩm khai ≥ 2 ngôn ngữ chữ Latin — latin_strict): dòng chữ Latin phải có ≥ 1 từ chức năng của CHÍNH ngôn ngữ đích;
    không có từ nào, hoặc ngôn ngữ chưa có bảng từ → False (từ chối, không "như cũ")."""
    sc = scripts_of(text)
    b = _base(lang)
    if strict and b in LATIN_FW_LANGS and not _latin_positive(text, b):
        return False
    if not sc or "other" in sc:
        return False
    if b == "ja":
        return bool(sc & {"kana", "han"}) and not sc & {"hangul", "thai"}  # agnostic-ok: tên hệ chữ Unicode / mẫu chữ thử, dùng cho mọi ngôn ngữ
    if b == "zh":
        if "han" not in sc or sc & {"kana", "hangul", "thai"}:  # agnostic-ok: tên hệ chữ Unicode / mẫu chữ thử, dùng cho mọi ngôn ngữ
            return False
        v = _zh_variant(lang)
        if v == "hant" and any(ch in _HANS_ONLY for ch in text):
            return False                                   # giản thể trong dòng phồn thể
        if v == "hans" and any(ch in _HANT_ONLY for ch in text):
            return False                                   # phồn thể trong dòng giản thể
        return True
    if b == "ko":
        return "hangul" in sc and not sc & {"kana", "thai"}  # agnostic-ok: tên hệ chữ Unicode / mẫu chữ thử, dùng cho mọi ngôn ngữ
    if b == "th":
        return "thai" in sc and not sc & {"kana", "han", "hangul"}  # agnostic-ok: tên hệ chữ Unicode / mẫu chữ thử, dùng cho mọi ngôn ngữ
    if b == "vi":
        return sc == {"latin"} and bool(_VI_RE.search(text))
    if b in ("en", "id", "ms", "tl", "fil", "es", "pt", "fr", "it", "nl"):
        return sc == {"latin"} and not _VI_RE.search(text) and not _DE_RE.search(text) \
            and not _marker_foreign(text, b)
    if b == "de":
        return sc == {"latin"} and not _VI_RE.search(text)
    return False


def dominant_language(texts: Iterable[str], langs: Sequence[str]) -> Optional[str]:
    """Ngôn ngữ trội của các dòng anh em trong ad, chỉ xét ngôn ngữ đã khai (text_languages). Cần ≥ 2 dòng khớp và
    thắng tuyệt đối (hoà → None: không đoán)."""
    counts = {lg: sum(1 for t in texts if language_ok(normalize(t), lg)) for lg in langs}
    if not counts:
        return None
    best = max(counts.values())
    top = [lg for lg, n in counts.items() if n == best]
    return top[0] if best >= 2 and len(top) == 1 else None


# ----------------------------------------------------------------------------- bộ từ
@dataclass
class Lexicon:
    terms: list[tuple[str, str, re.Pattern]] = field(default_factory=list)   # (nhóm, ngôn ngữ, regex)
    sha256: str = ""


def _term_rx(term: str) -> re.Pattern:
    t = key(term)
    if re.search(r"[a-z0-9]", t) and not scripts_of(t) & {"han", "kana", "hangul", "thai"}:  # agnostic-ok: tên hệ chữ Unicode / mẫu chữ thử, dùng cho mọi ngôn ngữ
        return re.compile(r"(?<![\w])" + re.escape(t) + r"(?![\w])")
    return re.compile(re.escape(t))


def load_lexicon(root: Optional[Path] = None) -> tuple[Optional[Lexicon], str]:
    """(Lexicon, '') hoặc (None, lý do). Đọc ở gốc repo hiện hành (gốc giả của selftest khi chạy thử)."""
    import hashlib
    if root is None:
        try:
            import registry
            root = Path(registry.repo_root())
        except Exception as e:  # noqa: BLE001
            return None, f"không xác định được gốc repo ({type(e).__name__})"
    p = Path(root).joinpath(*LEXICON_REL)
    try:
        raw_b = p.read_bytes()
        raw = json.loads(raw_b.decode("utf-8"))
    except FileNotFoundError:
        return None, f"thiếu {'/'.join(LEXICON_REL)}"
    except Exception as e:  # noqa: BLE001
        return None, f"{'/'.join(LEXICON_REL)} hỏng ({type(e).__name__})"
    cats = raw.get("categories") if isinstance(raw, Mapping) else None
    if not isinstance(cats, Mapping) or not cats:
        return None, f"{'/'.join(LEXICON_REL)} không có nhóm `categories`"
    lx = Lexicon(sha256=hashlib.sha256(raw_b).hexdigest())
    for cat, blk in cats.items():
        if str(cat).startswith("_"):
            continue
        terms = (blk or {}).get("terms") if isinstance(blk, Mapping) else None
        if not isinstance(terms, Mapping):
            return None, f"nhóm `{cat}` của bộ từ thiếu `terms`"
        why = str((blk or {}).get("why") or cat)
        for lang, lst in terms.items():
            if not isinstance(lst, list) or not all(isinstance(x, str) and x.strip() for x in lst):
                return None, f"nhóm `{cat}`/{lang} của bộ từ phải là danh sách chuỗi"
            for t in lst:
                lx.terms.append((why, str(lang), _term_rx(t)))
    return lx, ""


# ----------------------------------------------------------------------------- ngữ cảnh kiểm
@dataclass
class GateContext:
    field_type: str
    language: str
    siblings: list[str]                       # dòng CÙNG loại còn lại trong ad (sau khi gỡ dòng cũ)
    removed: str                              # dòng đang gỡ
    anchors: list[str]                        # thuật ngữ cốt lõi của ngôn ngữ đích (≥ 1 phải có trong dòng mới)
    lexicon: Lexicon
    banned: list[re.Pattern] = field(default_factory=list)
    numbers: set[str] = field(default_factory=set)
    blacklist: set[str] = field(default_factory=set)   # khoá dòng từng bị hoàn / bị từ chối (sổ)
    core: Any = None                          # ProductCore (forbidden_hits, excluded)
    control: Any = None                       # cho kiểm độ phủ chủ đề (core_text.text_write_check)
    scope_before: Optional[list[tuple[str, str]]] = None   # [(field_type, chữ)] đang chạy của camp
    caps_max_share: float = DEFAULT_CAPS_MAX_SHARE
    # dòng gỡ KHÔNG chạy (Google từ chối) nên vốn không nằm trong `scope_before`: nó không phủ chủ đề nào → trước =
    # phạm vi, sau = phạm vi + dòng mới. Chỉ text_swap đặt cờ này cho chỗ thay lý do DISAPPROVED (phản biện v2 A/E).
    removed_inactive: bool = False
    # ---- SPEC v3 §C.4.1 mục 6: key content K của ad group. None = hành vi v2 (camp không khai K / ad group mixed).
    k: Optional[tuple[str, ...]] = None
    k_terms: Any = None                       # thuật ngữ K truyền thẳng (test: từ TEST_PLAN); None = theme_terms(core, K)
    k_case_sensitive: bool = False            # so thuật ngữ `k_terms` đúng hoa / thường (đã phân giải lúc dựng)
    avoid: list[re.Pattern] = field(default_factory=list)   # thuật ngữ cần tránh (avoid_terms) — trúng → từ chối
    core_camp: bool = True                    # camp role core (không phải thematic / test): giữ tối thiểu cốt lõi cấp camp
    ad_group_before: Optional[list[tuple[str, str]]] = None  # chữ đang chạy của AD GROUP; None = dòng của ad đang thay
    min_cover: Optional[dict[str, int]] = None   # mức độ phủ K theo loại dòng; None = khai báo của chủ đề K
    latin_strict: bool = False                # structure R3: ≥ 2 ngôn ngữ chữ Latin → đòi từ chức năng của ngôn ngữ đích


def _num_token(tok: str) -> str:
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", tok)).casefold()


def check(line: Any, ctx: GateContext) -> list[str]:
    """Lý do TỪ CHỐI (mã + chữ) của MỘT dòng thay vào. Rỗng = qua. Luật từng dòng + độ phủ: v2 khi `ctx.k` None; có K
    → độ phủ K theo ad group (6.3, 6.5) + tối thiểu cốt lõi cấp camp chỉ khi camp role core hoặc K chứa chủ đề cốt lõi
    (6.6)."""
    out = _line_reasons(line, ctx, require_field=True)
    if out or ctx.core is None:
        return out
    t = normalize(line)
    if ctx.k is None or ctx.core_camp or _k_has_core(ctx.core, ctx.k):
        out.extend(f"COVERAGE: {why}" for why in coverage_violations(ctx, t))
    if ctx.k is not None:
        out.extend(k_coverage_violations(ctx, t))
    return out


def _line_reasons(line: Any, ctx: GateContext, *, require_field: bool = True) -> list[str]:
    """Luật TỪNG DÒNG (không gồm độ phủ). `require_field` False (check_line không nói loại dòng) → bỏ phép độ rộng."""
    if not isinstance(line, str):
        return ["NOT_TEXT: ứng viên không phải chuỗi"]
    raw = line
    if "\n" in raw or "\r" in raw:
        return ["NEWLINE: dòng có xuống dòng"]
    if _CTRL_RE.search(raw):
        return ["CONTROL_CHAR: có ký tự điều khiển"]
    if _ZW_RE.search(raw):
        return ["INVISIBLE_CHAR: có ký tự vô hình / đổi chiều chữ"]
    t = normalize(raw)
    out: list[str] = []
    ft = str(ctx.field_type or "").upper()
    if require_field and ft not in TEXT_MAX_WIDTH:
        return [f"FIELD_TYPE: loại {ctx.field_type!r} không phải HEADLINE/DESCRIPTION"]
    if not t:
        return ["EMPTY: dòng rỗng"]
    if ft in TEXT_MAX_WIDTH and width(t) > TEXT_MAX_WIDTH[ft]:
        out.append(f"TOO_WIDE: độ rộng {width(t)} > {TEXT_MAX_WIDTH[ft]}")
    if _EMOJI_RE.search(t):
        out.append("EMOJI: có emoji/biểu tượng")
    if _URL_RE.search(t):
        out.append("URL: có đường dẫn/tên miền")
    if "@" in t or "＠" in raw:
        out.append("AT_SIGN: có @")
    if _PHONE_RE.search(t):
        out.append("PHONE: giống số điện thoại")
    if _REPEAT_RE.search(t):
        out.append("REPEAT_PUNCT: !! hoặc ?? (lỗi biên tập)")
    letters = [c for c in t if c.isalpha() and c.lower() != c.upper()]
    if len(letters) >= 4 and sum(1 for c in letters if c.isupper()) / len(letters) > ctx.caps_max_share + 1e-9:
        out.append("CAPS: chữ HOA quá nhiều")
    if not language_ok(t, ctx.language):
        out.append(f"LANG: chữ viết không khớp ngôn ngữ đích '{ctx.language}'")
    elif ctx.latin_strict and not language_ok(t, ctx.language, strict=True):
        out.append(f"LANG: dòng không có từ chức năng nào của '{ctx.language}' — camp khai ≥ 2 ngôn ngữ chữ Latin, cần "
                   "bằng chứng dương của ngôn ngữ đích")
    k = key(t)
    # 6.3: có K không chứa chủ đề cốt lõi → dòng đơn lẻ KHÔNG bắt buộc mang thuật ngữ cốt lõi (độ phủ đo theo ad group)
    if ctx.k is None or _k_has_core(ctx.core, ctx.k):
        if ctx.anchors:
            if not any(_term_rx(a).search(k) for a in ctx.anchors):
                out.append("NO_ANCHOR: không chứa thuật ngữ cốt lõi nào của ngôn ngữ đích")
        else:
            out.append("NO_ANCHOR: chưa khai thuật ngữ cốt lõi cho ngôn ngữ đích — không ghi chữ")
    for why, _lg, rx in ctx.lexicon.terms:
        if rx.search(k):
            out.append(f"LEXICON: trúng bộ từ brand safety ({why})")
            break
    for rx in ctx.banned:
        if rx.search(k):
            out.append("BANNED: trúng chữ cấm của sản phẩm (copy_policy.banned_terms)")
            break
    if ctx.core is not None:
        for why in ctx.core.forbidden_hits(t, "uac_text"):
            out.append(f"FORBIDDEN_CORE: {why}")
        hit = ctx.core.excluded(t)
        if hit:
            out.append(f"RIVAL: chứa tên {hit}")
    else:
        out.append("NO_CORE: chưa nạp đặc tính cốt lõi sản phẩm")
    allowed = {_num_token(x) for x in ctx.numbers}
    for m in _NUM_RE.finditer(t):
        tok = _num_token(m.group(0))
        if tok not in allowed and tok.lstrip("#№") not in allowed:
            out.append(f"NUMBER: số '{m.group(0).strip()}' ngoài number_whitelist")
            break
    if k == key(ctx.removed):
        out.append("SAME_AS_REMOVED: trùng dòng đang gỡ")
    if any(k == key(s) for s in ctx.siblings):
        out.append("DUP_SIBLING: trùng dòng anh em trong ad")
    if k in ctx.blacklist:
        out.append("BLACKLISTED: dòng từng bị hoàn / bị Google từ chối")
    if ctx.k is not None and ctx.core is not None:
        out.extend(_k_line_reasons(t, ctx))
    return out


def _k_line_reasons(t: str, ctx: GateContext) -> list[str]:
    """Luật từng dòng theo K (6.4): content theme ngoài K ∪ compatible_with(K); thuật ngữ cốt lõi khi product_core cấm;
    thuật ngữ cần tránh. Lỗi khi kiểm = từ chối."""
    core, ks = ctx.core, tuple(ctx.k or ())
    out: list[str] = []
    try:
        fx = _foreign(core, t, ks, ctx.language, ctx.k_terms, ctx.k_case_sensitive)
    except Exception as e:  # noqa: BLE001 — đọc lỗi = từ chối
        return [f"FOREIGN_THEME: không kiểm được key content ngoài K ({type(e).__name__})"]
    if fx:
        out.append("FOREIGN_THEME: dòng mang key content ngoài K ∪ compatible_with(K): " + ", ".join(fx))
    rules = getattr(core, "content_rules", None) or {}
    if rules.get("core_terms_allowed_in_content_lines", True) is False and not _k_has_core(core, ks):
        hits = core.theme_hits(t, ctx.language)
        if hits:
            out.append("CORE_TERM: product_core cấm thuật ngữ cốt lõi trong dòng của ad group key content: "
                       + ", ".join(hits))
    kk = key(t)
    if any(rx.search(kk) for rx in ctx.avoid):
        out.append("AVOID: dòng chứa thuật ngữ cần tránh (avoid_terms)")
    return out


def coverage_violations(ctx: GateContext, added: str) -> list[str]:
    """Độ phủ chủ đề cốt lõi (product_core.core_themes[].uac.min_text_assets) của ĐÚNG loại dòng đang thay, trong phạm
    vi `scope_before` (camp; thiếu → các dòng của ad): sau thay ≥ tối thiểu, HOẶC đang dưới tối thiểu thì phải TĂNG
    (đi dần về phía đủ). Loại dòng khác không bị xét. Dòng gỡ không có trong phạm vi → từ chối (đọc lỗi)."""
    core, ft = ctx.core, str(ctx.field_type).upper()
    before = list(ctx.scope_before) if ctx.scope_before is not None else \
        [(ft, x) for x in [*ctx.siblings, ctx.removed]]
    after = list(before)
    i = next((k for k, (f, x) in enumerate(after) if str(f).upper() == ft and key(x) == key(ctx.removed)), None)
    if i is None and not ctx.removed_inactive:
        return ["dòng gỡ không có trong chữ đang chạy — không kiểm được độ phủ chủ đề"]
    if i is not None:
        after.pop(i)
    after.append((ft, added))
    cb, ca = core.text_coverage(before, ctx.language), core.text_coverage(after, ctx.language)
    out = []
    for th in core.themes:
        mn = int(th.uac_min.get(ft, 0) or 0)
        b, a = cb[th.name][ft], ca[th.name][ft]
        if mn and a < mn and a <= b:
            out.append(f"chủ đề cốt lõi '{th.name}' ở {ft}: sau thay còn {a} dòng (tối thiểu {mn}, trước {b})")
    return out


def k_coverage_violations(ctx: GateContext, added: str) -> list[str]:
    """Độ phủ K (6.3, 6.5) của ĐÚNG loại dòng đang thay, trong phạm vi AD GROUP (`ad_group_before`; thiếu → các dòng
    của ad). Loại dòng khác không đổi nên không bị xét. Dòng gỡ không có trong phạm vi → từ chối (đọc lỗi)."""
    ft = str(ctx.field_type).upper()
    if ctx.ad_group_before is not None:
        before = [(str(f).upper(), str(x)) for f, x in ctx.ad_group_before]
    else:
        before = [(ft, x) for x in [*ctx.siblings, *([] if ctx.removed_inactive else [ctx.removed])]]
    after = list(before)
    i = next((n for n, (f, x) in enumerate(after) if f == ft and key(x) == key(ctx.removed)), None)
    if i is None and not ctx.removed_inactive:
        return ["K_COVERAGE: dòng gỡ không có trong chữ đang chạy của ad group — không kiểm được độ phủ key content"]
    if i is not None:
        after.pop(i)
    after.append((ft, added))
    return check_ad_group(ctx.core, after, k=ctx.k, lang=ctx.language, min_cover=ctx.min_cover, terms=ctx.k_terms,
                          before=before, fields=(ft,), case_sensitive=ctx.k_case_sensitive)


# ----------------------------------------------------------------------------- key content K (SPEC v3 §C.4.1 mục 6)
def _get(obj: Any, name: str) -> Any:
    """Đọc trường của khai báo control (dataclass của engine HOẶC dict thô) — không import kiểu mới của engine."""
    if obj is None:
        return None
    if isinstance(obj, Mapping):
        return obj.get(name)
    return getattr(obj, name, None)


def _core_names(core: Any) -> set[str]:
    return {str(th.name) for th in (getattr(core, "themes", None) or [])}


def _k_has_core(core: Any, ks: Any) -> bool:
    names = _core_names(core)
    return any(str(n) in names for n in (ks or ()))


def _k_tuple(k: Any) -> tuple[Optional[tuple[str, ...]], str]:
    if isinstance(k, str):
        raw: Iterable[Any] = (k,)
    else:
        try:
            raw = tuple(k)
        except TypeError:
            raw = ()
    ks = tuple(dict.fromkeys(str(x).strip() for x in raw if x is not None and str(x).strip()))
    if not ks:
        return None, "K_EMPTY: ad group chưa có key content (K rỗng) — không kiểm được chữ theo key content"
    return ks, ""


def _terms_map(terms: Any) -> dict[str, list[str]]:
    """Thuật ngữ truyền thẳng → {ngôn ngữ | "*": [chữ]}. Danh sách / chuỗi (đã chọn đúng ngôn ngữ) → "*"."""
    if isinstance(terms, Mapping):
        out: dict[str, list[str]] = {}
        for lg, v in terms.items():
            if str(lg).startswith("_"):
                continue
            vals = v if isinstance(v, (list, tuple)) else ([v] if isinstance(v, str) else [])
            out[str(lg)] = [str(x) for x in vals if isinstance(x, str) and x.strip()]
        return out
    if isinstance(terms, str):
        return {"*": [terms]} if terms.strip() else {}
    try:
        return {"*": [str(x) for x in terms if isinstance(x, str) and x.strip()]}
    except TypeError:
        return {}


def _explicit_theme(terms: Any, cs: bool) -> Any:
    """Bộ khớp cho thuật ngữ truyền thẳng — dùng đúng luật khớp của content theme (product_core.ContentTheme)."""
    from autopilot_core import product_core as PC
    return PC.ContentTheme(name="_k", label="_k", terms=_terms_map(terms), case_sensitive=bool(cs),
                           compatible=frozenset(), number_whitelist=[], uac_min_ag={}, season_events=[],
                           exclusive=True, raw={})


def _k_cs(core: Any, ks: Sequence[str], terms: Any, case_sensitive: Optional[bool]) -> bool:
    """So thuật ngữ truyền thẳng đúng hoa / thường? Chỉ định → theo đó; K đều đã khai → theo khai báo (content theme
    `case_sensitive`, chủ đề cốt lõi = không); có tên chưa khai = chữ nguyên văn người đưa (thư TEST) → ĐÚNG hoa / thường
    (I14: "AI Kaiwa" khác "Ai cũng học")."""
    if case_sensitive is not None:
        return bool(case_sensitive)
    if terms is None:
        return False
    names = _core_names(core)
    flags: list[bool] = []
    for n in ks:
        raw = core.content_theme(n)
        if raw is not None:
            flags.append(raw.get("case_sensitive") is True)
        elif n in names:
            flags.append(False)
        else:
            return True
    return any(flags)


def _k_hit_fn(core: Any, ks: Sequence[str], lang: str, terms: Any, cs: bool
              ) -> tuple[Optional[Callable[[str], bool]], str]:
    """(hàm "dòng mang K", '') hoặc (None, lý do). K chưa khai (không truyền thuật ngữ) / không có thuật ngữ cho ngôn ngữ
    đích → None (đọc lỗi = từ chối)."""
    if terms is not None:
        th = _explicit_theme(terms, cs)
        if not th.term_list(lang):
            return None, f"NO_K_TERMS: thuật ngữ key content truyền vào không có cho ngôn ngữ '{lang}'"
        return (lambda s: th.hit(s, lang)), ""
    names = _core_names(core)
    unknown = [n for n in ks if core.content_theme(n) is None and n not in names]
    if unknown:
        return None, f"K_UNKNOWN: chủ đề {', '.join(unknown)} chưa khai trong product_core"
    if not core.theme_terms(ks, lang):
        return None, f"NO_K_TERMS: key content {', '.join(ks)} chưa có thuật ngữ cho ngôn ngữ '{lang}'"
    return (lambda s: any(core.theme_hit(s, n, lang) for n in ks)), ""


def _int0(v: Any) -> int:
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return 0
    return max(0, int(v))


def k_min_cover(core: Any, k: Any, min_cover: Any = None) -> dict[str, int]:
    """Mức độ phủ K theo loại dòng: `min_cover` (dict theo loại, hoặc một số cho cả hai) nếu truyền; ngược lại max trên
    K của `uac.min_text_assets_per_ad_group` (content theme) / `uac.min_text_assets` (chủ đề cốt lõi). Toàn 0 → mức sàn
    DEFAULT_MIN_COVER (ad group mang K phải có dòng nói K)."""
    if isinstance(min_cover, Mapping):
        m = {f: _int0(min_cover.get(f)) for f in TEXT_FIELDS}
    elif isinstance(min_cover, (int, float)) and not isinstance(min_cover, bool):
        m = {f: _int0(min_cover) for f in TEXT_FIELDS}
    else:
        m = {f: 0 for f in TEXT_FIELDS}
        ks, _why = _k_tuple(k)
        core_th = {str(th.name): th for th in (getattr(core, "themes", None) or [])}
        for n in ks or ():
            raw = core.content_theme(n) if core is not None else None
            if raw is not None:
                mta = (raw.get("uac") or {}).get("min_text_assets_per_ad_group") or {}
                for f in TEXT_FIELDS:
                    m[f] = max(m[f], _int0(mta.get(f) if isinstance(mta, Mapping) else None))
            elif n in core_th:
                for f in TEXT_FIELDS:
                    m[f] = max(m[f], _int0((core_th[n].uac_min or {}).get(f)))
    if sum(m.values()) <= 0:
        m = dict(DEFAULT_MIN_COVER)
    return m


def _k_numbers(core: Any, ks: Sequence[str]) -> list[str]:
    """6.8: number_whitelist của các content theme trong K."""
    out: list[str] = []
    for n in ks:
        raw = core.content_theme(n)
        if raw is not None:
            out.extend(str(x) for x in (raw.get("number_whitelist") or []) if isinstance(x, str))
    return out


def _foreign(core: Any, text: str, ks: Sequence[str], lang: str, terms: Any, cs: bool) -> list[str]:
    """Content theme ngoài K ∪ compatible_with(K) mà dòng mang (product_core.foreign_themes). Có thuật ngữ truyền thẳng
    → bỏ phần chữ trúng các thuật ngữ đó trước (vd thuật ngữ test "AI Kaiwa" chứa thuật ngữ của content theme khác)."""
    hits = list(core.foreign_themes(text, set(ks), lang))
    if hits and terms is not None:
        from autopilot_core import product_core as PC
        residual = PC.norm_cs(text)
        for rx in _explicit_theme(terms, cs).regexes(lang):
            residual = rx.sub(" ", residual)
        left = set(core.foreign_themes(residual, set(ks), lang))
        hits = [h for h in hits if h in left]
    return hits


def _split_core(obj: Any, copy_policy: Any = None) -> tuple[Any, Any, str]:
    """(ProductCore, copy_policy, lý do thiếu core). Nhận control (có `product_core`), LoadResult, hoặc ProductCore."""
    if obj is None:
        return None, copy_policy, "chưa nạp product_core"
    if hasattr(obj, "product_core"):
        cp = copy_policy if copy_policy is not None else getattr(obj, "copy_policy", None)
        core = obj.product_core
        return core, cp, ("" if core is not None else str(getattr(obj, "core_reason", "") or "chưa nạp product_core"))
    if hasattr(obj, "ok") and hasattr(obj, "errors") and hasattr(obj, "core"):
        core = obj.core
        return core, copy_policy, ("" if core is not None else str(getattr(obj, "reason", "") or "product_core lỗi"))
    if hasattr(obj, "foreign_themes") and hasattr(obj, "theme_hits"):
        return obj, copy_policy, ""
    return None, copy_policy, f"không nhận ra đặc tính cốt lõi sản phẩm ({type(obj).__name__})"


def _rows(lines: Any, what: str) -> tuple[list[tuple[str, str]], list[str]]:
    """[(loại dòng, chữ)] từ cặp / dict {field_type, text}. Sai dạng → lỗi SHAPE (đọc lỗi = từ chối)."""
    out: list[tuple[str, str]] = []
    try:
        items = list(lines)
    except TypeError:
        return [], [f"SHAPE: {what} không phải danh sách (loại dòng, chữ)"]
    for i, it in enumerate(items):
        if isinstance(it, Mapping):
            f, x = it.get("field_type"), it.get("text")
        elif isinstance(it, (list, tuple)) and len(it) == 2:
            f, x = it
        else:
            return [], [f"SHAPE: {what}[{i}] không phải cặp (loại dòng, chữ)"]
        f = str(f or "").upper()
        if f not in TEXT_FIELDS or not isinstance(x, str):
            return [], [f"SHAPE: {what}[{i}] sai loại dòng / chữ"]
        out.append((f, x))
    return out, []


def check_ad_group(core: Any, lines: Any, *, k: Any, lang: str, min_cover: Any = None, terms: Any = None,
                   before: Any = None, fields: Optional[Iterable[str]] = None,
                   case_sensitive: Optional[bool] = None) -> list[str]:
    """Độ phủ K theo CẢ AD GROUP (§C.4.1 mục 6.3, 6.5). Rỗng = qua.

    `lines`: [(HEADLINE|DESCRIPTION, chữ)] của ad group SAU thay (hoặc của ad group mới). Đếm dòng mang thuật ngữ K
    (`theme_terms(core, K, lang)`; hoặc `terms` truyền thẳng — test); mỗi loại dòng trong `fields` (mặc định cả hai)
    phải ≥ `k_min_cover`, HOẶC — khi có `before` (chữ trước thay) — đang dưới mức thì phải TĂNG (đi dần về phía đủ, không
    gỡ dòng mang K làm tụt). `core` nhận ProductCore / LoadResult / control."""
    pc, _cp, why = _split_core(core)
    if pc is None:
        return [f"NO_CORE: {why}"]
    ks, why = _k_tuple(k)
    if ks is None:
        return [why]
    rows, errs = _rows(lines, "lines")
    if errs:
        return errs
    b_rows: Optional[list[tuple[str, str]]] = None
    if before is not None:
        b_rows, errs = _rows(before, "before")
        if errs:
            return errs
    fs = TEXT_FIELDS if fields is None else tuple(str(f).upper() for f in fields)
    bad = [f for f in fs if f not in TEXT_FIELDS]
    if bad:
        return [f"SHAPE: loại dòng {', '.join(bad)} không phải HEADLINE/DESCRIPTION"]
    try:
        cs = _k_cs(pc, ks, terms, case_sensitive)
        hit, why = _k_hit_fn(pc, ks, lang, terms, cs)
        if hit is None:
            return [why]
        mn = k_min_cover(pc, ks, min_cover)
        out: list[str] = []
        label = ", ".join(ks)
        for f in fs:
            need = mn.get(f, 0)
            if need <= 0:
                continue
            a = sum(1 for ft, x in rows if ft == f and hit(x))
            b = None if b_rows is None else sum(1 for ft, x in b_rows if ft == f and hit(x))
            if a < need and (b is None or a <= b):
                prev = "" if b is None else f", trước {b}"
                out.append(f"K_COVERAGE: key content '{label}' ở {f}: {a} dòng mang thuật ngữ (tối thiểu {need}{prev})")
        return out
    except Exception as e:  # noqa: BLE001 — đọc lỗi = từ chối
        return [f"K_COVERAGE: không kiểm được độ phủ key content ({type(e).__name__})"]


def check_line(core: Any, line: Any, *, k: Any, lang: str, avoid: Iterable[str] = (), terms: Any = None,
               field_type: Optional[str] = None, copy_policy: Any = None, lexicon: Optional[Lexicon] = None,
               siblings: Sequence[str] = (), blacklist: Iterable[str] = (), case_sensitive: Optional[bool] = None,
               caps_max_share: float = DEFAULT_CAPS_MAX_SHARE, root: Optional[Path] = None,
               camp_languages: Optional[Sequence[str]] = None) -> list[str]:
    """Luật TỪNG DÒNG cho chữ của ad group mang K (§C.4.1 mục 6.4, 6.8). Rỗng = qua. Không đòi dòng mang K (độ phủ là
    việc của `check_ad_group`); K chứa chủ đề cốt lõi → vẫn đòi thuật ngữ cốt lõi như v2.

    `core`: control (lấy luôn `copy_policy` của nó) hoặc ProductCore (khi đó PHẢI truyền `copy_policy`). Thiếu bộ từ
    brand safety / product_core / copy_policy / danh sách tên đối thủ, K chưa khai, K không có thuật ngữ cho `lang` →
    `GATE_SETUP: …` (đọc lỗi = từ chối). `field_type` có → kiểm thêm độ rộng; `siblings` → không trùng dòng anh em."""
    pc, cp, reason = _split_core(core, copy_policy)
    ctx, errs = _make_context(pc, cp, core_reason=reason, field_type=str(field_type or ""), language=str(lang),
                              siblings=list(siblings), removed="", blacklist=blacklist, scope_before=None,
                              caps_max_share=caps_max_share, lexicon=lexicon, root=root, removed_inactive=False,
                              control=core if hasattr(core, "product_core") else None, k=k, terms=terms, avoid=avoid,
                              case_sensitive=case_sensitive,
                              latin_strict=latin_strict_of(core if hasattr(core, "product_core") else None,
                                                           camp_languages))
    if ctx is None:
        return [f"GATE_SETUP: {e}" for e in errs]
    return _line_reasons(line, ctx, require_field=field_type is not None)


def new_ad_group_check(control: Any, *, k: Any, lang: str, headlines: Sequence[str], descriptions: Sequence[str],
                       terms: Any = None, avoid: Iterable[str] = (), min_cover: Any = None,
                       text_min: Optional[Mapping[str, int]] = None, blacklist: Iterable[str] = (),
                       case_sensitive: Optional[bool] = None, lexicon: Optional[Lexicon] = None,
                       root: Optional[Path] = None, caps_max_share: float = DEFAULT_CAPS_MAX_SHARE,
                       camp_languages: Optional[Sequence[str]] = None) -> list[str]:
    """Cổng chữ trọn bộ cho ad group MỚI (tạo ad group / camp theo key content, ad group test): số dòng (≤ 5, ≥ `text_min`
    nếu truyền), `check_line` từng dòng (có độ rộng, không trùng trong cùng loại), rồi `check_ad_group` (đủ mức ngay lúc
    tạo, 6.5). Rỗng = qua. Lý do dạng "<LOẠI>[i] <mã>: …" — không chép chữ ứng viên."""
    groups = (("HEADLINE", list(headlines or [])), ("DESCRIPTION", list(descriptions or [])))
    out: list[str] = []
    for f, lst in groups:
        if len(lst) > TEXT_LIST_LEN:
            out.append(f"TEXT_LIST_LEN: {f} có {len(lst)} dòng (tối đa {TEXT_LIST_LEN})")
        need = _int0((text_min or {}).get(f)) if isinstance(text_min, Mapping) else 0
        if len(lst) < need:
            out.append(f"TEXT_MIN: {f} có {len(lst)} dòng (sàn {need})")
    lx = lexicon
    if lx is None:
        lx, why = load_lexicon(root)
        if lx is None:
            return out + [f"GATE_SETUP: bộ từ brand safety: {why}"]
    for f, lst in groups:
        for i, line in enumerate(lst):
            sib = [x for j, x in enumerate(lst) if j != i and isinstance(x, str)]
            why = check_line(control, line, k=k, lang=lang, avoid=avoid, terms=terms, field_type=f, lexicon=lx,
                             siblings=sib, blacklist=blacklist, case_sensitive=case_sensitive,
                             caps_max_share=caps_max_share, root=root, camp_languages=camp_languages)
            if any(w.startswith("GATE_SETUP") for w in why):
                return out + sorted(set(w for w in why if w.startswith("GATE_SETUP")))
            out.extend(f"{f}[{i}] {w}" for w in why)
    rows = [(f, x) for f, lst in groups for x in lst if isinstance(x, str)]
    out.extend(check_ad_group(control, rows, k=k, lang=lang, min_cover=min_cover, terms=terms,
                              case_sensitive=case_sensitive))
    return out


def ad_group_anchor(control: Any, campaign_id: Any, ad_group_id: Any = None) -> tuple[Optional[dict[str, Any]], str]:
    """Neo chữ của một ad group theo control (6.1, 6.2, 6.6): ({mode, k, language, mixed, core_camp, declared}, '') hoặc
    (None, lý do không thay). mode "v2" = camp không khai `ad_groups` (hành vi v2 nguyên vẹn) hoặc ad group `mixed`;
    mode "k" = ad group khai key_content K. Đọc khai báo kiểu duck (dataclass của engine hoặc dict thô)."""
    camp = (getattr(control, "campaigns", None) or {}).get(str(campaign_id))
    if camp is None:
        return None, f"camp {campaign_id} không có trong control"
    core_camp = _camp_is_core(control, camp)
    decls = _get(camp, "ad_groups")
    if not decls:
        return {"mode": "v2", "k": None, "language": None, "mixed": False, "core_camp": core_camp,
                "declared": False}, ""
    if ad_group_id is None or not str(ad_group_id).strip():
        return None, "camp đã khai ad group theo key content nhưng lệnh không nói ad group nào — không thay chữ"
    d = next((x for x in decls if str(_get(x, "ad_group_id") or "") == str(ad_group_id).strip()), None)
    if d is None:
        return None, f"ad group {ad_group_id} chưa khai trong control — máy không thay chữ ở đó"
    kc = _get(d, "key_content")
    kc_t = (kc,) if isinstance(kc, str) else tuple(kc or ())
    kc_t = tuple(str(x) for x in kc_t if str(x).strip())
    mixed = _get(d, "mixed") is True
    if mixed == bool(kc_t):
        return None, f"ad group {ad_group_id} khai sai: key_content và mixed phải có đúng một"
    lang = _get(d, "language")
    if not isinstance(lang, str) or not lang.strip():
        return None, f"ad group {ad_group_id} chưa khai language — không thay chữ"
    if mixed:
        return {"mode": "v2", "k": None, "language": lang.strip(), "mixed": True, "core_camp": core_camp,
                "declared": True}, ""
    return {"mode": "k", "k": kc_t, "language": lang.strip(), "mixed": False, "core_camp": core_camp,
            "declared": True}, ""


def _camp_is_core(control: Any, camp: Any) -> bool:
    """Camp role core (6.6): purpose test / thematic (camp máy đăng ký) hoặc ô role thematic → không core. Thiếu role →
    core (tương thích control v1)."""
    purpose = _get(camp, "purpose")
    if purpose is not None and str(getattr(purpose, "value", purpose)).lower() in ("test", "thematic"):
        return False
    cell = (getattr(control, "cells", None) or {}).get(str(_get(camp, "cell") or ""))
    role = _get(cell, "role")
    return str(getattr(role, "value", role) or "core").lower() == "core"


def required_terms(core: Any, k: Any, lang: str, terms: Any = None) -> list[str]:
    """Thuật ngữ K cho gói gửi copygen (6.7): `terms` truyền thẳng (test) hoặc theme_terms(core, K, lang). Chỉ là dữ
    liệu cho bộ sinh — cổng tất định mới quyết."""
    pc, _cp, _why = _split_core(core)
    ks, _w = _k_tuple(k)
    if ks is None:
        return []
    if terms is not None:
        return _explicit_theme(terms, True).term_list(lang)
    return list(pc.theme_terms(ks, lang)) if pc is not None else []


def avoid_terms(core: Any, k: Any, lang: str) -> list[str]:
    """Thuật ngữ cần tránh cho gói gửi copygen (6.7): content theme `exclusive` ngoài K ∪ compatible_with(K), cộng thuật
    ngữ cốt lõi khi product_core cấm chúng trong dòng key content."""
    pc, _cp, _why = _split_core(core)
    ks, _w = _k_tuple(k)
    if pc is None or ks is None:
        return []
    ok = pc.compatible(ks)
    out: list[str] = []
    for th in getattr(pc, "content_themes", None) or []:
        if th.name not in ok and th.exclusive:
            out.extend(th.term_list(lang))
    rules = getattr(pc, "content_rules", None) or {}
    if rules.get("core_terms_allowed_in_content_lines", True) is False and not _k_has_core(pc, ks):
        out.extend(pc.theme_terms(sorted(_core_names(pc)), lang))
    return list(dict.fromkeys(out))


def pick(candidates: Any, ctx: GateContext) -> tuple[Optional[str], list[dict[str, Any]]]:
    """Ứng viên ĐẦU TIÊN qua cổng (theo thứ tự đầu ra), đã chuẩn hoá — kèm danh sách bị loại [{i, reasons}] (không
    chép chữ ứng viên vào lý do). Đầu ra hỏng → (None, [...])."""
    if not isinstance(candidates, list):
        return None, [{"i": None, "reasons": ["BAD_OUTPUT: đầu ra không phải danh sách"]}]
    rejected: list[dict[str, Any]] = []
    for i, c in enumerate(candidates):
        why = check(c, ctx)
        if not why:
            return normalize(c), rejected
        rejected.append({"i": i, "reasons": why})
    return None, rejected


# ----------------------------------------------------------------------------- dựng ngữ cảnh từ control
def _lang_match(lg: Any, lang: str) -> bool:
    """Nhóm thuật ngữ mã `lg` dùng được cho ngôn ngữ đích `lang`: trùng mã đầy đủ, HOẶC cùng mã gốc khi một trong hai
    không nói biến thể ('zh' ↔ 'zh-Hant'). Hai biến thể KHÁC nhau ('zh-Hans' vs 'zh-Hant') không trộn."""
    a, b = str(lg or "").strip().lower(), str(lang or "").strip().lower()
    if a == b:
        return True
    return _base(a) == _base(b) and ("-" not in a or "-" not in b)


def anchors_for(control: Any, lang: str) -> list[str]:
    """Thuật ngữ chủ đề cốt lõi (product_core) + copy_policy.anchor_terms của ngôn ngữ đích (_lang_match)."""
    return _anchors(getattr(control, "product_core", None), getattr(control, "copy_policy", None), lang)


def _anchors(core: Any, cp: Any, lang: str) -> list[str]:
    out: list[str] = []
    if core is not None:
        for th in (core.raw.get("core_themes") or []):
            for lg, terms in (th.get("terms") or {}).items():
                if str(lg).startswith("_"):
                    continue
                if _lang_match(lg, lang):
                    out.extend(str(t) for t in terms or [])
    cp = cp if isinstance(cp, Mapping) else {}
    for lg, terms in (cp.get("anchor_terms") or {}).items() if isinstance(cp.get("anchor_terms"), Mapping) else []:
        if _lang_match(lg, lang):
            out.extend(str(t) for t in terms or [])
    return list(dict.fromkeys(x for x in out if x.strip()))


def copy_policy_errors(cp: Any) -> list[str]:
    if not isinstance(cp, Mapping):
        return ["control chưa khai `copy_policy` — máy không ghi chữ"]
    errs: list[str] = []
    for k in ("anchor_terms", "banned_terms"):
        v = cp.get(k, {})
        if not isinstance(v, Mapping) or not all(isinstance(x, list) and all(isinstance(t, str) for t in x)
                                                 for kk, x in v.items() if not str(kk).startswith("_")):
            errs.append(f"copy_policy.{k} phải là object {{ngôn ngữ: [chuỗi]}}")
    for k in ("number_whitelist", "brand_terms"):
        v = cp.get(k, [])
        if not isinstance(v, list) or not all(isinstance(t, str) for t in v):
            errs.append(f"copy_policy.{k} phải là danh sách chuỗi")
    return errs


def build_context(control: Any, *, field_type: str, language: str, siblings: Sequence[str], removed: str,
                  blacklist: Iterable[str] = (), scope_before: Optional[Sequence[tuple[str, str]]] = None,
                  caps_max_share: float = DEFAULT_CAPS_MAX_SHARE, lexicon: Optional[Lexicon] = None,
                  root: Optional[Path] = None, removed_inactive: bool = False, k: Any = None, terms: Any = None,
                  avoid: Iterable[str] = (), case_sensitive: Optional[bool] = None, core_camp: bool = True,
                  ad_group_before: Optional[Sequence[tuple[str, str]]] = None, min_cover: Any = None,
                  latin_strict: Optional[bool] = None) -> tuple[Optional[GateContext], list[str]]:
    """(GateContext, []) hoặc (None, lý do) — fail-closed khi thiếu bộ từ / product_core / copy_policy.

    `k` None → hành vi v2. `k` = key content của ad group (SPEC v3 §C.4.1 mục 6): `terms` (thuật ngữ test truyền thẳng),
    `avoid` (thuật ngữ cần tránh), `core_camp` (camp role core → giữ tối thiểu cốt lõi cấp camp), `ad_group_before`
    (chữ đang chạy của ad group, phạm vi độ phủ K), `min_cover` (ghi đè mức độ phủ K)."""
    return _make_context(getattr(control, "product_core", None), getattr(control, "copy_policy", None),
                         core_reason=str(getattr(control, "core_reason", "") or ""), field_type=field_type,
                         language=language, siblings=siblings, removed=removed, blacklist=blacklist,
                         scope_before=scope_before, caps_max_share=caps_max_share, lexicon=lexicon, root=root,
                         removed_inactive=removed_inactive, control=control, k=k, terms=terms, avoid=avoid,
                         case_sensitive=case_sensitive, core_camp=core_camp, ad_group_before=ad_group_before,
                         min_cover=min_cover,
                         latin_strict=(latin_strict_of(control) if latin_strict is None else bool(latin_strict)))


def _make_context(core: Any, cp: Any, *, core_reason: str, field_type: str, language: str, siblings: Sequence[str],
                  removed: str, blacklist: Iterable[str], scope_before: Optional[Sequence[tuple[str, str]]],
                  caps_max_share: float, lexicon: Optional[Lexicon], root: Optional[Path], removed_inactive: bool,
                  control: Any = None, k: Any = None, terms: Any = None, avoid: Iterable[str] = (),
                  case_sensitive: Optional[bool] = None, core_camp: bool = True,
                  ad_group_before: Optional[Sequence[tuple[str, str]]] = None, min_cover: Any = None,
                  latin_strict: bool = False) -> tuple[Optional[GateContext], list[str]]:
    errs: list[str] = []
    lx = lexicon
    if lx is None:
        lx, why = load_lexicon(root)
        if lx is None:
            errs.append(f"bộ từ brand safety: {why}")
    if core is None:
        r = str(core_reason or "chưa nạp product_core")
        errs.append(f"đặc tính cốt lõi sản phẩm không dùng được: {r}")
    else:
        # phản biện v2 (A): thiếu config/asa_portfolio.json thì product_core vẫn nạp (chỉ cảnh báo) nhưng bộ trừ tên
        # đối thủ/app anh em RỖNG → phép RIVAL âm thầm tắt. Đường ghi chữ: đọc lỗi = từ chối.
        bf = getattr(core, "brands", None)
        if bf is None or not list(getattr(bf, "exclude", None) or []):
            errs.append("danh sách tên đối thủ/app anh em (config/asa_portfolio.json) thiếu hoặc trống — không kiểm "
                        "được tên đối thủ trong chữ, không ghi chữ")
        elif list(getattr(bf, "errors", None) or []):
            errs.append("danh sách tên đối thủ/app anh em đọc lỗi: " + "; ".join(bf.errors)[:200])
    errs.extend(copy_policy_errors(cp))
    ks: Optional[tuple[str, ...]] = None
    k_cs = False
    if k is not None and core is not None:
        ks, why = _k_tuple(k)
        if ks is None:
            errs.append(why)
        else:
            try:
                k_cs = _k_cs(core, ks, terms, case_sensitive)
                fn, why = _k_hit_fn(core, ks, str(language), terms, k_cs)
            except Exception as e:  # noqa: BLE001 — đọc lỗi = từ chối
                fn, why = None, f"key content đọc lỗi ({type(e).__name__})"
            if fn is None:
                errs.append(why)
    if errs:
        return None, errs
    banned: list[re.Pattern] = []
    for lg, lst in (cp.get("banned_terms") or {}).items():
        if str(lg).startswith("_"):
            continue
        if lg == "*" or str(lg).lower() == str(language).lower() or _base(lg) == _base(language):
            banned.extend(_term_rx(t) for t in lst if t.strip())
    nums = set(str(x) for x in cp.get("number_whitelist") or [])
    if ks is not None:
        nums |= set(_k_numbers(core, ks))                 # 6.8
    ctx = GateContext(field_type=str(field_type).upper(), language=str(language), siblings=list(siblings),
                      removed=str(removed), anchors=_anchors(core, cp, language), lexicon=lx, banned=banned,
                      numbers=nums, blacklist={key(x) for x in blacklist}, core=core, control=control,
                      scope_before=list(scope_before) if scope_before is not None else None,
                      caps_max_share=float(caps_max_share), removed_inactive=bool(removed_inactive),
                      k=ks, k_terms=terms if ks is not None else None, k_case_sensitive=k_cs,
                      avoid=[_term_rx(a) for a in (avoid or ()) if isinstance(a, str) and a.strip()],
                      core_camp=bool(core_camp),
                      ad_group_before=list(ad_group_before) if ad_group_before is not None else None,
                      min_cover=(dict(min_cover) if isinstance(min_cover, Mapping) else
                                 ({f: _int0(min_cover) for f in TEXT_FIELDS}
                                  if isinstance(min_cover, (int, float)) and not isinstance(min_cover, bool)
                                  else None)),
                      latin_strict=bool(latin_strict))
    return ctx, []


def swap_shape(before: Sequence[str], after: Sequence[str]) -> tuple[Optional[str], Optional[str], list[str]]:
    """(dòng gỡ, dòng thêm, lỗi) — after phải đúng 5 dòng, khác before ĐÚNG MỘT dòng (so theo multiset sau chuẩn hoá),
    không trùng lặp."""
    errs: list[str] = []
    if len(before) != TEXT_LIST_LEN or len(after) != TEXT_LIST_LEN:
        errs.append(f"TEXT_LIST_LEN: danh sách phải đúng {TEXT_LIST_LEN} dòng (trước {len(before)}, sau {len(after)})")
        return None, None, errs
    kb, ka = [key(x) for x in before], [key(x) for x in after]
    if len(set(ka)) != len(ka):
        errs.append("TEXT_DUPLICATE: danh sách sau có dòng trùng")
    rem, add = list(kb), []
    for x in ka:
        if x in rem:
            rem.remove(x)
        else:
            add.append(x)
    if len(rem) != 1 or len(add) != 1:
        errs.append(f"TEXT_LINES_CHANGED: phải đổi đúng 1 dòng (đổi {max(len(rem), len(add))})")
        return None, None, errs
    removed = before[kb.index(rem[0])]
    added = after[ka.index(add[0])]
    return removed, added, errs


def writer_check(control: Any, *, campaign_id: str, field_type: str, before: Sequence[str], after: Sequence[str],
                 scope_before: Optional[Sequence[tuple[str, str]]] = None, blacklist: Iterable[str] = (),
                 policy: Any = None, root: Optional[Path] = None, ad_group_id: Any = None,
                 ad_group_scope_before: Optional[Sequence[tuple[str, str]]] = None,
                 lexicon: Optional[Lexicon] = None) -> list[str]:
    """Lượt kiểm THỨ HAI ngay trong writer (rep_35 §2): hình dạng lệnh + ngôn ngữ trội của dòng anh em ∈ text_languages
    + toàn bộ `check` trên dòng mới. Rỗng = qua. Đọc lỗi = từ chối.

    SPEC v3 §C.4.1 mục 6 (`ad_group_anchor`): camp KHÔNG khai `ad_groups` → hành vi v2 nguyên vẹn. Camp có khai → cần
    `ad_group_id` của ad chứa dòng; ad group chưa khai → từ chối; ngôn ngữ trội ≠ `language` khai → từ chối; `mixed` →
    luật v2; key_content K → luật K (độ phủ K trên `ad_group_scope_before` — chữ đang chạy của cả ad group; thiếu → các
    dòng của ad đang thay)."""
    camp = (getattr(control, "campaigns", None) or {}).get(str(campaign_id))
    if camp is None:
        return [f"camp {campaign_id} không có trong control"]
    langs = list(getattr(camp, "text_languages", None) or [])
    if not langs:
        return [f"camp {campaign_id} chưa khai text_languages"]
    removed, added, errs = swap_shape(list(before), list(after))
    if errs:
        return errs
    siblings = [x for x in after if key(x) != key(added)]
    lang = dominant_language(siblings, langs)
    if lang is None:
        return ["LANG: không xác định được ngôn ngữ trội của các dòng anh em trong text_languages"]
    anchor, why_a = ad_group_anchor(control, campaign_id, ad_group_id)
    if anchor is None:
        return [f"AD_GROUP: {why_a}"]
    declared = anchor.get("language")
    if declared is not None and str(declared).strip().lower() != str(lang).strip().lower():
        return [f"LANG: ngôn ngữ trội của các dòng anh em ('{lang}') khác ngôn ngữ khai của ad group ('{declared}') — "
                "không thay"]
    caps = DEFAULT_CAPS_MAX_SHARE
    try:
        if policy is not None:
            caps = float(policy.get("text_swap.caps_max_share", DEFAULT_CAPS_MAX_SHARE))
    except Exception:  # noqa: BLE001
        caps = DEFAULT_CAPS_MAX_SHARE
    extra: dict[str, Any] = {}
    if anchor["mode"] == "k":
        extra = {"k": anchor["k"], "core_camp": bool(anchor["core_camp"]),
                 "ad_group_before": list(ad_group_scope_before) if ad_group_scope_before is not None else None}
    ctx, why = build_context(control, field_type=field_type, language=lang, siblings=siblings, removed=str(removed),
                             blacklist=blacklist, scope_before=scope_before, caps_max_share=caps, root=root,
                             lexicon=lexicon, latin_strict=latin_strict(langs), **extra)
    if ctx is None:
        return why
    if scope_before is None:
        ctx.scope_before = [(str(field_type).upper(), x) for x in before]
    return check(added, ctx)


# ----------------------------------------------------------------------------- selftest nhỏ (thuần hàm)
def selftest() -> tuple[int, int, list[str]]:
    """Phép thử thuần hàm (đo/chuẩn hoá/ngôn ngữ/hình dạng) + luật key content v3 (`_selftest_v3`, product_core /
    control / bộ từ GIẢ dựng trong bộ nhớ, không ghi file). Phép thử đầy đủ với control giả: selftest_text_swap."""
    fails: list[str] = []
    n = 0

    def chk(label: str, cond: Any) -> None:
        nonlocal n
        n += 1
        if not cond:
            fails.append(label)
    chk("độ rộng CJK = 2", width("字典") == 4 and width("ab") == 2)
    chk("NFKC gộp toàn hình", normalize("ＡＢ  c") == "AB c")
    chk("vi cần dấu", language_ok("Tra từ nhanh", "vi") and not language_ok("Tra tu nhanh", "vi"))
    chk("en không nhận dấu Việt", language_ok("Quick lookup", "en") and not language_ok("Tra từ", "en"))
    chk("ja nhận kana/hán, zh không nhận kana", language_ok("辞書アプリ", "ja") and not language_ok("辞書アプリ", "zh-hant"))  # agnostic-ok: tên hệ chữ Unicode / mẫu chữ thử, dùng cho mọi ngôn ngữ
    chk("ngôn ngữ lạ → từ chối", not language_ok("abc", "xx"))
    chk("zh-Hant chặn chữ chỉ-giản-thể, zh-Hans chặn chữ chỉ-phồn-thể, 'zh' trần nhận cả hai",
        not language_ok("学习好书", "zh-Hant")
        and language_ok("學習好書", "zh-Hant")
        and not language_ok("學習好書", "zh-Hans")
        and language_ok("学习好书", "zh-TW") is False
        and language_ok("学习好书", "zh"))
    chk("nhóm thuật ngữ: hai biến thể khác nhau không trộn, mã gốc dùng chung",
        not _lang_match("zh-Hans", "zh-hant") and _lang_match("zh", "zh-Hant") and _lang_match("zh-Hant", "zh-hant")
        and _lang_match("en", "en"))
    chk("ngôn ngữ trội cần ≥ 2 và không hoà",
        dominant_language(["Tra từ", "Học từ", "Look up"], ["vi", "en"]) == "vi"
        and dominant_language(["Tra từ", "Look up"], ["vi", "en"]) is None)
    id_lines = ["Belajar bahasa setiap hari", "Kamus terbaik untuk kamu", "Cara mudah belajar"]
    en_lines = ["Learn faster every day", "The best quiz for you", "Try it free today"]
    langs4 = ["en", "vi", "id", "zh-hant"]
    chk("structure R3: camp khai cả en lẫn id — ngôn ngữ trội tách được bằng từ chức năng (không hoà → thay được chữ)",
        dominant_language(id_lines, langs4) == "id" and dominant_language(en_lines, langs4) == "en")
    # structure R3 (vòng chốt, đổi kỳ vọng): dòng KHÔNG có từ chức năng nào chỉ qua khi tập ngôn ngữ không có ≥ 2 ngôn
    # ngữ chữ Latin; camp / sản phẩm khai ≥ 2 (en + id) → phải có bằng chứng dương của ngôn ngữ đích, không "như cũ"
    chk("structure R3: ad group `id` không nhận dòng tiếng Anh, `en` không nhận dòng tiếng Indonesia; dòng không có từ "
        "chức năng chỉ qua khi KHÔNG có ≥ 2 ngôn ngữ chữ Latin",
        not any(language_ok(x, "id") for x in en_lines) and not any(language_ok(x, "en") for x in id_lines)
        and language_ok("Quiz Pro", "en") and not language_ok("Quiz Pro", "id", strict=True)
        and not language_ok("Quiz Pro", "en", strict=True))
    bare_en = ["Glyph Drill Practice", "Moonish Mock Tests", "Quiz Drills Online"]
    chk("structure R3: tập ngôn ngữ en + id (≥ 2 chữ Latin) → strict; en + vi / chỉ en → không",
        latin_strict(["en", "id"]) and latin_strict(["en", "vi", "id", "zh-hant"]) and not latin_strict(["en", "vi"])
        and not latin_strict(["en"]))
    chk("structure R3: strict — dòng tiếng Anh không có từ chức năng bị từ chối cho `id`; dòng có từ của chính nó qua; "
        "ngôn ngữ Latin chưa có bảng từ (es) → từ chối",
        not any(language_ok(x, "id", strict=True) for x in bare_en)
        and all(language_ok(x, "id", strict=True) for x in id_lines)
        and all(language_ok(x, "en", strict=True) for x in en_lines)
        and not language_ok("Aprende rápido", "es", strict=True))
    r, a, e = swap_shape(["a", "b", "c", "d", "e"], ["a", "b", "c", "d", "f"])
    chk("đổi đúng 1 dòng", (r, a, e) == ("e", "f", []))
    chk("đổi 2 dòng → lỗi", swap_shape(["a", "b", "c", "d", "e"], ["a", "b", "c", "x", "f"])[2])
    chk("trùng dòng → lỗi", any("DUPLICATE" in x for x in swap_shape(["a", "b", "c", "d", "e"],
                                                                     ["a", "b", "c", "d", "a"])[2]))
    chk("thiếu dòng → lỗi", swap_shape(["a", "b"], ["a", "c"])[2])
    try:
        _selftest_v3(chk)
    except Exception as e:  # noqa: BLE001 — lỗi giữa chừng = đỏ, không làm vỡ cả area
        chk(f"v3 key content: selftest ném {type(e).__name__}: {e}", False)
    return n - len(fails), n, fails


def _st_core(rules: Optional[dict] = None, portfolio: Any = "default") -> Any:
    """ProductCore v2 GIẢ cho selftest (ZZ, thuật ngữ giả). Không đọc file."""
    from autopilot_core import product_core as PC
    raw = {"product": "ZZ", "schema_version": 2, "status": "DRAFT", "protected_keywords": [],
           "core_themes": [{"name": "dictionary", "terms": {"en": ["dictionary"], "vi": ["từ điển"]},
                            "uac": {"min_text_assets": {"HEADLINE": 1, "DESCRIPTION": 1}, "per": "campaign"},
                            "asa": {"min_enabled_keywords_per_market": 0}}],
           "forbidden_terms": [{"pattern": r"\bzorbcoin\b", "scope": ["uac_text"], "why": "chữ cấm thử"}],
           "content_themes": [
               {"name": "quiz", "label": "Luyện đề", "terms": {"*": ["quiz"], "vi": ["quiz", "luyện đề"]},
                "compatible_with": ["dictionary"], "number_whitelist": ["Q1", "Q2"],
                "uac": {"min_text_assets_per_ad_group": {"HEADLINE": 1, "DESCRIPTION": 1}}},
               {"name": "glyph", "label": "Chữ viết", "terms": {"en": ["glyph"]}},
               {"name": "ai", "label": "Hội thoại AI", "terms": {"*": ["AI"]}, "case_sensitive": True,
                "compatible_with": ["learn"]},
               {"name": "learn", "label": "Học", "terms": {"en": ["learn moonish"]}, "compatible_with": ["ai"]},
               {"name": "notes", "label": "Ghi chú", "terms": {"en": ["notebook"]}, "exclusive": False}],
           "content_theme_rules": rules or {"exclusive_default": True, "core_terms_allowed_in_content_lines": True}}
    pf = {"owner_brand_aliases": {"ZZ": "zeebrand"}, "rival_brand_terms": "rivalapp"} if portfolio == "default" \
        else portfolio
    return PC.ProductCore(raw, pf, "ZZ")


def _selftest_v3(chk: Callable[[str, Any], None]) -> None:
    """SPEC v3 §C.4.1 mục 6 (key content K) + §D.3 / W27 (thuật ngữ test) trên product_core / control GIẢ (ZZ)."""
    from types import SimpleNamespace as NS
    core = _st_core()
    lx = Lexicon(terms=[("brand safety thử", "*", _term_rx("miracle cure"))])
    cp = {"anchor_terms": {}, "banned_terms": {"*": ["zebra"]}, "number_whitelist": ["V7"], "brand_terms": []}
    ags = [{"ad_group_id": "9001", "key_content": ["quiz"], "language": "en"},
           {"ad_group_id": "9002", "mixed": True, "language": "en"},
           {"ad_group_id": "9004", "key_content": ["quiz"], "language": "vi"},
           {"ad_group_id": "9005", "key_content": ["quiz"], "mixed": True, "language": "en"}]

    def ctl(*, ad_groups: Any = ags, role: str = "core", purpose: Any = None, core_: Any = core, cp_: Any = cp) -> Any:
        cell = NS(cell="M1|android|install", role=role)
        camp = NS(campaign_id="701", cell=cell.cell, text_languages=["en", "vi"], ad_groups=ad_groups, purpose=purpose)
        return NS(product_core=core_, copy_policy=cp_, core_reason="", campaigns={"701": camp},
                  cells={cell.cell: cell})

    hq = ["Quiz practice every day", "Study smarter today", "Dictionary at your fingertips", "Practice on the bus",
          "Daily review made simple"]

    def wc(i: int, new: str, *, c: Any = None, ag: Any = "9001", **kw: Any) -> list[str]:
        after = list(hq)
        after[i] = new
        return writer_check(c if c is not None else ctl(), campaign_id="701", field_type="HEADLINE", before=hq,
                            after=after, ad_group_id=ag, lexicon=lx, **kw)

    def has(why: list[str], code: str) -> bool:
        return any(str(w).startswith(code) for w in why)

    # ---- writer_check theo K (6.1–6.6, 6.8)
    chk("v3 6.3 ad group K: dòng mới KHÔNG mang K, không mang thuật ngữ cốt lõi → qua (độ phủ còn đủ)",
        wc(3, "Practice on the go") == [])
    chk("v3 6.5 gỡ dòng K duy nhất bằng dòng không K → K_COVERAGE", has(wc(0, "Practice on the go"), "K_COVERAGE"))
    chk("v3 6.6 camp role core: gỡ dòng cốt lõi duy nhất của camp → COVERAGE",
        has(wc(2, "Quiz sets for you"), "COVERAGE"))
    chk("v3 6.6 camp thematic / camp test không bị ép chữ cốt lõi",
        wc(2, "Quiz sets for you", c=ctl(role="thematic")) == []
        and wc(2, "Quiz sets for you", c=ctl(purpose="test")) == [])
    chk("v3 6.4 dòng mang content theme ngoài K ∪ compatible → FOREIGN_THEME",
        has(wc(3, "Glyph drills daily"), "FOREIGN_THEME"))
    chk("v3 6.4 content theme exclusive=false không tính là ngoài K", wc(3, "Notebook for quiz fans") == [])
    chk("v3 6.4 thuật ngữ cốt lõi được phép trong dòng K", wc(3, "Dictionary quiz drills") == [])
    chk("v3 6.8 number_whitelist của K gộp copy_policy: Q1 (K) và V7 (copy_policy) qua, số khác → NUMBER",
        wc(3, "Quiz Q1 set") == [] and wc(3, "Quiz V7 pack") == [] and has(wc(3, "Quiz 7 sets"), "NUMBER"))
    chk("v3 6.1 ad group mixed → luật v2 (dòng phải mang thuật ngữ cốt lõi)",
        has(wc(3, "Practice on the go", ag="9002"), "NO_ANCHOR") and wc(3, "Dictionary for daily use", ag="9002") == [])
    chk("v3 camp không khai ad_groups → hành vi v2 nguyên vẹn",
        has(wc(3, "Practice on the go", c=ctl(ad_groups=None), ag=None), "NO_ANCHOR"))
    chk("v3 6.1 camp có khai: thiếu ad_group_id / ad group chưa khai / khai sai (K và mixed) → AD_GROUP",
        has(wc(3, "Practice on the go", ag=None), "AD_GROUP") and has(wc(3, "Practice on the go", ag="9999"), "AD_GROUP")
        and has(wc(3, "Practice on the go", ag="9005"), "AD_GROUP"))
    chk("v3 6.2 ngôn ngữ trội ≠ language khai → LANG", has(wc(3, "Practice on the go", ag="9004"), "LANG"))
    g_scope = [("HEADLINE", x) for x in hq] + [("HEADLINE", "Quiz mode for your bus ride"),
                                               ("DESCRIPTION", "Take a quiz in minutes")]
    chk("v3 6.3 độ phủ tính trên CẢ ad group (ad_group_scope_before): gỡ dòng K của ad này vẫn đủ nhờ ad khác",
        wc(0, "Practice on the go", ad_group_scope_before=g_scope) == [])
    # ---- check_line (6.4, 6.8)
    cl = check_line

    def ln(line: str, **kw: Any) -> list[str]:
        kw.setdefault("k", ["quiz"])
        kw.setdefault("lang", "en")
        return cl(kw.pop("core_", ctl()), line, lexicon=kw.pop("lexicon", lx), **kw)

    chk("v3 check_line: dòng K không mang K vẫn qua; nhận control (copy_policy của nó)",
        ln("Practice on the go") == [] and ln("Quiz practice") == [])
    chk("v3 check_line: content theme compatible hai chiều qua, ngoài K → FOREIGN_THEME",
        ln("Learn moonish with AI", k=["ai"]) == [] and has(ln("Learn moonish with AI"), "FOREIGN_THEME"))
    chk("v3 check_line: K chứa chủ đề cốt lõi → vẫn đòi thuật ngữ cốt lõi (v2)",
        has(ln("Practice on the go", k=["dictionary"]), "NO_ANCHOR") and ln("Dictionary practice", k=["dictionary"]) == [])
    chk("v3 check_line: core_terms_allowed_in_content_lines=false → CORE_TERM",
        has(ln("Dictionary quiz drills", core_=ctl(core_=_st_core({"exclusive_default": True,
                                                                     "core_terms_allowed_in_content_lines": False}))),
            "CORE_TERM"))
    chk("v3 check_line: chữ cấm product_core / tên đối thủ / bộ từ brand safety / banned của sản phẩm vẫn chặn",
        has(ln("Quiz zorbcoin deals"), "FORBIDDEN_CORE") and has(ln("Better than rivalapp"), "RIVAL")
        and has(ln("A miracle cure quiz"), "LEXICON") and has(ln("Zebra quiz"), "BANNED"))
    chk("v3 check_line: avoid_terms → AVOID", has(ln("Quiz daily grind", avoid=["daily grind"]), "AVOID"))
    chk("v3 check_line: field_type → kiểm độ rộng; trùng dòng anh em → DUP_SIBLING",
        has(ln("Quiz " + "x" * 30, field_type="HEADLINE"), "TOO_WIDE") and ln("Quiz " + "x" * 30) == []
        and has(ln("quiz PRACTICE", siblings=["Quiz practice"]), "DUP_SIBLING"))
    chk("v3 check_line: ProductCore không kèm copy_policy → GATE_SETUP (đọc lỗi = từ chối); kèm → qua",
        has(cl(core, "Practice on the go", k=["quiz"], lang="en", lexicon=lx), "GATE_SETUP")
        and cl(core, "Practice on the go", k=["quiz"], lang="en", lexicon=lx, copy_policy=cp) == [])
    chk("v3 check_line: thiếu bộ từ brand safety (gốc không có file) → GATE_SETUP",
        has(cl(ctl(), "Practice on the go", k=["quiz"], lang="en", root=Path(__file__).parent / "_no_such_root_"),
            "GATE_SETUP"))
    chk("v3 check_line: thiếu danh sách tên đối thủ → GATE_SETUP",
        has(ln("Practice on the go", core_=ctl(core_=_st_core(portfolio={}))), "GATE_SETUP"))
    chk("v3 check_line: K chưa khai / K rỗng / K không có thuật ngữ cho ngôn ngữ đích → GATE_SETUP",
        has(ln("Practice on the go", k=["nope"]), "GATE_SETUP") and has(ln("Practice on the go", k=[]), "GATE_SETUP")
        and has(ln("Luyện nói mỗi ngày", k=["glyph"], lang="vi"), "GATE_SETUP"))
    chk("v3 check_line: thuật ngữ test truyền thẳng (chủ đề chưa khai): phần chữ trúng thuật ngữ test không tính là "
        "content theme khác; chủ đề khác ngoài phần đó vẫn FOREIGN_THEME",
        ln("AI Kaiwa every day", k=["t_lit"], terms=["AI Kaiwa"]) == []
        and has(ln("AI Kaiwa quiz night", k=["t_lit"], terms=["AI Kaiwa"]), "FOREIGN_THEME"))
    # ---- check_ad_group (6.3, 6.5, W27)
    ag = check_ad_group
    vi_ai = [("HEADLINE", "Ai cũng học được"), ("HEADLINE", "Luyện nói mỗi ngày"),
             ("DESCRIPTION", "Học hội thoại với AI mỗi ngày")]
    r_ai = ag(core, vi_ai, k=["ai"], lang="vi")
    chk("v3 check_ad_group: chủ đề case_sensitive — 'Ai cũng học được' không tính là dòng AI",
        has(r_ai, "K_COVERAGE") and any("HEADLINE" in x for x in r_ai) and not any("DESCRIPTION" in x for x in r_ai))
    no_k = [("HEADLINE", "Practice daily"), ("DESCRIPTION", "Speak with confidence")]
    chk("v3 W27: thuật ngữ test không có trong CẢ ad group → K_COVERAGE (kể cả khi min_cover = 0)",
        has(ag(core, no_k, k=["t_lit"], lang="en", terms=["AI Kaiwa"]), "K_COVERAGE")
        and has(ag(core, no_k, k=["t_lit"], lang="en", terms=["AI Kaiwa"],
                   min_cover={"HEADLINE": 0, "DESCRIPTION": 0}), "K_COVERAGE")
        and ag(core, [("HEADLINE", "AI Kaiwa daily"), ("DESCRIPTION", "Chat with AI Kaiwa")], k=["t_lit"],
               lang="en", terms=["AI Kaiwa"]) == [])
    one = [("HEADLINE", "Quiz now"), ("HEADLINE", "Study now")]
    zero = [("HEADLINE", "Learn now"), ("HEADLINE", "Study now")]
    chk("v3 6.5 dưới mức: TĂNG thì qua, đứng yên / giảm → K_COVERAGE",
        ag(core, one, k=["quiz"], lang="en", min_cover={"HEADLINE": 2}, before=zero) == []
        and has(ag(core, one, k=["quiz"], lang="en", min_cover={"HEADLINE": 2}, before=one), "K_COVERAGE")
        and has(ag(core, zero, k=["quiz"], lang="en", before=one, fields=("HEADLINE",)), "K_COVERAGE"))
    chk("v3 check_ad_group: fields giới hạn loại dòng xét; sai dạng → SHAPE",
        ag(core, one, k=["quiz"], lang="en", fields=("HEADLINE",)) == []
        and has(ag(core, [("FOO", "x")], k=["quiz"], lang="en"), "SHAPE"))
    chk("v3 k_min_cover: khai của chủ đề; không khai → sàn mặc định; một số → cả hai loại",
        k_min_cover(core, ["quiz"]) == {"HEADLINE": 1, "DESCRIPTION": 1}
        and k_min_cover(core, ["ai"]) == DEFAULT_MIN_COVER and k_min_cover(core, ["quiz"], 2) == {"HEADLINE": 2,
                                                                                                   "DESCRIPTION": 2})
    # ---- ad group mới (6.5, §C.4.1 mục 3) + gói copygen (6.7)
    nh = ["Quiz practice every day", "Study smarter today", "Learn at your pace", "Practice on the go",
          "Daily review made simple"]
    nd = ["Sharpen skills with a quick quiz each day", "Short sessions that fit your schedule"]
    tm = {"HEADLINE": 3, "DESCRIPTION": 2}
    na = new_ad_group_check
    chk("v3 new_ad_group_check: đủ sàn + độ phủ → qua; thiếu sàn → TEXT_MIN",
        na(ctl(), k=["quiz"], lang="en", headlines=nh, descriptions=nd, text_min=tm, lexicon=lx) == []
        and has(na(ctl(), k=["quiz"], lang="en", headlines=nh[:2], descriptions=nd, text_min=tm, lexicon=lx),
                "TEXT_MIN"))
    r_new = na(ctl(), k=["quiz"], lang="en", headlines=nh, descriptions=[nd[1], "Glyph drills for fun"], lexicon=lx)
    chk("v3 new_ad_group_check: dòng ngoài K → '<LOẠI>[i] FOREIGN_THEME'; thiếu K ở mô tả → K_COVERAGE",
        any(x.startswith("DESCRIPTION[1] FOREIGN_THEME") for x in r_new) and has(r_new, "K_COVERAGE"))
    # structure R3 (vòng chốt): control khai ≥ 2 ngôn ngữ chữ Latin (camp en + id) → bộ dòng tiếng Anh không có từ chức
    # năng gửi cho ad group `id` bị LANG (trước: nhận cả 7/7); writer_check trên camp en + id: dòng thay không có từ
    # chức năng của ngôn ngữ trội → LANG
    ags_id = [{"ad_group_id": "9001", "key_content": ["quiz"], "language": "en"},
              {"ad_group_id": "9006", "key_content": ["quiz"], "language": "id"}]
    c_id = ctl(ad_groups=ags_id)
    c_id.campaigns["701"].text_languages = ["en", "id"]
    bare_h = ["Quiz Practice Daily", "Quiz Mock Tests", "Quiz Drills Online"]
    bare_d = ["Quiz drills, mock tests and daily review", "Quiz sessions on the go, anytime review"]
    r_id = na(c_id, k=["quiz"], lang="id", headlines=bare_h, descriptions=bare_d, lexicon=lx)
    chk("structure R3: control en + id — ad group `id` nhận bộ dòng tiếng Anh không có từ chức năng → mọi dòng LANG",
        sum(1 for x in r_id if "LANG" in x) == len(bare_h) + len(bare_d))
    hq_en = ["Quiz practice every day", "Study the quiz today", "Quiz for your commute", "Learn with a quiz",
             "Quiz review for you"]
    w_bare = writer_check(c_id, campaign_id="701", field_type="HEADLINE", before=hq_en,
                          after=hq_en[:4] + ["Quiz Mock Tests Online"], ad_group_id="9001", lexicon=lx)
    chk("structure R3: writer_check camp en + id — dòng thay không có từ chức năng của 'en' → LANG",
        has(w_bare, "LANG"))
    chk("v3 required_terms / avoid_terms cho gói copygen",
        required_terms(core, ["quiz"], "vi") == ["quiz", "luyện đề"]
        and required_terms(core, ["t_lit"], "en", terms={"*": ["AI Kaiwa"]}) == ["AI Kaiwa"]
        and {"glyph", "AI", "learn moonish"} <= set(avoid_terms(core, ["quiz"], "en"))
        and not {"quiz", "notebook"} & set(avoid_terms(core, ["quiz"], "en"))
        and "learn moonish" not in avoid_terms(core, ["ai"], "en"))
    # ---- build_context: v2 không đổi; K → pick chọn dòng không ép K / không ép cốt lõi
    g2, _e2 = build_context(ctl(), field_type="HEADLINE", language="en", siblings=hq[1:], removed=hq[0], lexicon=lx)
    chk("v3 build_context k=None → luật v2 (NO_ANCHOR)", g2 is not None and has(check("Practice on the go", g2),
                                                                                "NO_ANCHOR"))
    gk, _ek = build_context(ctl(), field_type="HEADLINE", language="en", siblings=hq[:3] + hq[4:], removed=hq[3],
                            lexicon=lx, k=["quiz"])
    chk("v3 build_context k=K → pick bỏ dòng ngoài K, chọn dòng không ép K",
        gk is not None and pick(["Glyph drills daily", "Practice on the go"], gk)[0] == "Practice on the go")
