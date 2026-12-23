"""product_core — ĐẶC TÍNH CỐT LÕI theo sản phẩm, dùng chung cho UAC + ASA Autopilot (engine-agnostic).

Vì sao có module này (SPEC Autopilot v2 §A, LuongTD 10/11/2026):
mỗi sản phẩm có keyword / chủ đề nội dung mà máy KHÔNG BAO GIỜ được bỏ (ví dụ một app từ điển: keyword
"<ngôn ngữ> dictionary" và chữ quảng cáo nói về tra từ điển). Trước đây hai engine chỉ biết brand, nên có ít nhất
6 đường code của ASA gỡ/giảm được keyword cốt lõi và brief thay chữ của UAC có thể gỡ đúng các dòng mang chủ đề
cốt lõi. Đặc tính khai THEO SẢN PHẨM trong một file, engine đọc lúc chạy, không mã sản phẩm nào trong code.

File: products/<MÃ>/product-info/ua-campaign-specs/product_core.json
    {"product", "schema_version": 1, "status": "DRAFT|FINAL", "_sources": [..],
     "protected_keywords": [{"id", "pattern", "match": "regex|contains|exact", "markets": [..], "theme",
                             "never": ["pause","negative","campaign_pause","adgroup_pause"],
                             "min_enabled_per_market", "bid_floor": {"x_cpt28", "min_usd"},
                             "max_spend_share_cell", "escalate_cpi_x_kpi"}],
     "core_themes": [{"name", "terms": {lang: [..]},
                      "uac": {"min_text_assets": {"HEADLINE": n, "DESCRIPTION": n}, "per": "campaign"},
                      "asa": {"min_enabled_keywords_per_market": n}}],
     "forbidden_terms": [{"pattern", "scope": ["uac_text","asa_harvest"], "why"}]}
Khoá bắt đầu bằng "_" (nguồn, bằng chứng, ghi chú) được bỏ qua khi kiểm, ở mọi tầng.

schema_version 2 (SPEC v3 §C.1, LuongTD 11/11/2026) thêm — file v1 (không các khoá này) vẫn hợp lệ:
     "content_themes": [{"name" (^[a-z][a-z_]{1,15}$, duy nhất trên core ∪ content), "label",
                         "terms": {lang | "*": [..]}, "case_sensitive", "compatible_with": [tên chủ đề],
                         "number_whitelist", "uac": {"min_text_assets_per_ad_group": {"HEADLINE": n, "DESCRIPTION": n}},
                         "season_events", "exclusive"}],
     "content_theme_rules": {"exclusive_default", "core_terms_allowed_in_content_lines"},
     "protected_keywords"[*].seeds: {thị trường: [keyword NGUYÊN VĂN]}   (hạt giống camp ADVANTAGE của ASA)
  Content theme = KEY CONTENT của ad group (một kỳ thi, một tính năng…), KHÁC chủ đề cốt lõi: không vào `themes`,
  không ép độ phủ cấp camp. Thuật ngữ content theme khớp với ranh giới "không kề chữ Latin / số" (chữ viết liền không
  dấu cách đứng sát vẫn trúng); `case_sensitive: true` so trên chữ chỉ NFKC (không casefold) — "AI" không trúng
  "Ai cũng…".

Ngữ nghĩa chốt:
- Tên đối thủ + app anh em (config/asa_portfolio.json: `rival_brand_terms`, `sibling_brand_aliases`, brand chủ của
  các mã KHÁC trong `owner_brand_aliases`) được TỰ TRỪ lúc chạy: "<đối thủ> <ngôn ngữ> dictionary" không được bảo vệ
  dù khớp mẫu. Không phải khai lại ở file này.
- Brand chủ của chính sản phẩm KHÔNG khai ở đây (đã được bảo vệ qua asa_portfolio/brand_tokens — một nguồn sự thật):
  mẫu bảo vệ khớp tên brand chủ là LỖI.
- `contains`/`exact`: `pattern` là chuỗi literal, nhiều phương án ngăn bằng "|". `regex`: biểu thức Python, IGNORECASE.
  Mọi so khớp chạy trên chữ đã chuẩn hoá NFKC + casefold + gộp khoảng trắng.
- Chủ đề: thuật ngữ có chữ Latin khớp theo ranh giới từ; chữ viết liền không dấu cách (Hán, Hangul, Thái…) khớp chuỗi con.
- Sàn bid hiệu lực = max(sàn memory, x_cpt28 × CPT28, min_usd), kẹp ≤ trần cứng writer; sàn cốt lõi > trần cứng →
  `unfundable` (engine phát CORE_UNFUNDABLE + đề xuất khai KPI theo thị trường).
- Độ phủ: lệnh gỡ/giảm vi phạm khi độ phủ SAU lệnh < min VÀ < độ phủ TRƯỚC lệnh (lệnh không đụng độ phủ thì không
  bị chặn). Thay chữ hợp lệ khi độ phủ sau ≥ min HOẶC tăng so với trước (đi dần về phía đủ).

Fail-closed: `load()` KHÔNG BAO GIỜ ném — thiếu/hỏng/sai file → `ok=False` + lý do; engine chỉ chạy SHADOW và nêu lý
do, và guard chặn lệnh gỡ/giảm keyword + lệnh ghi chữ. Module thuần (chỉ thư viện chuẩn), không import engine nào.

    python scripts/autopilot_core/product_core.py --selftest
    python scripts/autopilot_core/product_core.py --product <MÃ>      # nạp + kiểm file thật, in tóm tắt
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tempfile
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Optional

SCHEMA_VERSION = 2                    # bản mới nhất (v2: content_themes, content_theme_rules, seeds)
SCHEMA_VERSIONS = (1, 2)              # file v1 vẫn hợp lệ (tương thích ngược)
CORE_REL = ("product-info", "ua-campaign-specs", "product_core.json")
STATUSES = ("DRAFT", "FINAL")
MATCH_MODES = ("regex", "contains", "exact")
NEVER_VALUES = ("pause", "negative", "campaign_pause", "adgroup_pause")
SCOPES = ("uac_text", "asa_harvest")
TEXT_FIELDS = ("HEADLINE", "DESCRIPTION")
TEXT_LIST_LEN = 5                     # Google App campaign: tối đa 5 dòng mỗi loại
UAC_PER = ("campaign", "ad_group")
X_CPT28_MAX = 1.5
TOP_KEYS = ("product", "schema_version", "status", "protected_keywords", "core_themes", "forbidden_terms",
            "content_themes", "content_theme_rules")
V2_TOP_KEYS = ("content_themes", "content_theme_rules")
RULE_KEYS = ("id", "pattern", "match", "markets", "theme", "never", "min_enabled_per_market", "bid_floor",
             "max_spend_share_cell", "escalate_cpi_x_kpi", "seeds")
CONTENT_KEYS = ("name", "label", "terms", "case_sensitive", "compatible_with", "number_whitelist", "uac",
                "season_events", "exclusive")
CONTENT_RULE_KEYS = ("exclusive_default", "core_terms_allowed_in_content_lines")
_LANG_RE = re.compile(r"^[a-z]{2,3}(-[A-Za-z]{2,4})?$")
_MARKET_RE = re.compile(r"^[A-Z0-9]{2,3}$")
_LATIN_RE = re.compile(r"[A-Za-zÀ-ɏḀ-ỿ]")
_THEME_NAME_RE = re.compile(r"^[a-z][a-z_]{1,15}$")   # ghép được vào id ô UAC + tên ad group máy tạo
_SCRIPT_B = "0-9A-Za-zÀ-ɏḀ-ỿ" + "\\u0300-\\u036f"   # ranh giới thuật ngữ content theme: không kề chữ Latin / số
_REPO = Path(__file__).resolve().parents[2]


# --------------------------------------------------------------------------------------------- chuẩn hoá
def norm(text: Any) -> str:
    """NFKC + casefold + gộp khoảng trắng/gạch dưới. Dùng cho MỌI phép so (chữ keyword, chữ asset, thuật ngữ)."""
    s = unicodedata.normalize("NFKC", str(text or "")).casefold().replace("_", " ")
    return re.sub(r"\s+", " ", s).strip()


def norm_cs(text: Any) -> str:
    """Như norm() nhưng GIỮ hoa / thường — chỉ cho thuật ngữ content theme `case_sensitive: true` (v2)."""
    s = unicodedata.normalize("NFKC", str(text or "")).replace("_", " ")
    return re.sub(r"\s+", " ", s).strip()


def _num(v: Any) -> Optional[float]:
    if isinstance(v, bool) or v is None:
        return None
    if isinstance(v, (int, float)):
        f = float(v)
        return f if f == f and f not in (float("inf"), float("-inf")) else None
    return None


def _is_int(v: Any) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def _compile(pattern: str) -> re.Pattern:
    return re.compile(unicodedata.normalize("NFKC", pattern), re.IGNORECASE)


def _term_regex(term: str, *, case_sensitive: bool = False, script_boundary: bool = False) -> re.Pattern:
    """Thuật ngữ có chữ Latin → ranh giới từ; chữ viết liền (Hán, Hangul, Thái…) → chuỗi con.

    case_sensitive (v2): so trên chữ norm_cs (không casefold) và không IGNORECASE — bên gọi phải chuẩn hoá chữ cần so
    bằng norm_cs. script_boundary (content theme v2): ranh giới = không kề chữ Latin / số (thay `\\w`), để thuật ngữ
    Latin đứng sát chữ viết liền (vd "<từ Latin><chữ Hán>") vẫn trúng."""
    t = norm_cs(term) if case_sensitive else norm(term)
    body = r"\s+".join(re.escape(p) for p in t.split(" "))
    flags = 0 if case_sensitive else re.IGNORECASE
    if _LATIN_RE.search(t):
        if script_boundary:
            return re.compile(f"(?<![{_SCRIPT_B}])" + body + f"(?![{_SCRIPT_B}])", flags)
        return re.compile(r"(?<!\w)" + body + r"(?!\w)", flags)
    return re.compile(body, flags)


def _pick_langs(keys: Iterable[str], lang: Optional[str]) -> list[str]:
    """Khoá ngôn ngữ dùng cho `lang`: đúng mã → cùng gốc (zh ↔ zh-Hant) → rồi "*". lang None / "*" → mọi khoá."""
    ks = [str(k) for k in keys if not str(k).startswith("_")]
    if lang is None or str(lang).strip() in ("", "*"):
        return ks
    lg = str(lang).strip()
    hit = [k for k in ks if k != "*" and k.lower() == lg.lower()]
    if not hit:
        base = lg.split("-")[0].lower()
        hit = [k for k in ks if k != "*" and k.split("-")[0].lower() == base]
    return hit + (["*"] if "*" in ks else [])


def _split_alts(pattern: str) -> list[str]:
    """Tách nhánh `|` ở tầng ngoài cùng của một regex (bỏ qua `|` trong ngoặc/lớp ký tự/escape)."""
    out, cur, depth, cls, i = [], [], 0, False, 0
    while i < len(pattern):
        ch = pattern[i]
        if ch == "\\" and i + 1 < len(pattern):
            cur.append(pattern[i:i + 2])
            i += 2
            continue
        if cls:
            cls = ch != "]"
        elif ch == "[":
            cls = True
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif ch == "|" and depth == 0:
            out.append("".join(cur))
            cur = []
            i += 1
            continue
        cur.append(ch)
        i += 1
    out.append("".join(cur))
    return [x for x in out if x]


def regex_samples(pattern: str) -> list[str]:
    """Chuỗi mẫu literal rút từ một regex brand (để kiểm mẫu bảo vệ có nuốt nhầm tên đối thủ/brand không).

    Bỏ `\\b`, lookahead/lookbehind; `\\s*`/`\\s+` → một dấu cách. Nhánh còn ký tự regex khác thì bỏ (không đoán)."""
    out: list[str] = []
    for alt in _split_alts(str(pattern or "")):
        s = re.sub(r"\(\?[!=<][^)]*\)", "", alt)
        s = s.replace(r"\b", "")
        s = re.sub(r"\\s[*+]?", " ", s)
        if re.search(r"[\\\[\](){}?*+.^$|]", s):
            continue
        s = norm(s)
        if s:
            out.append(s)
    return out


# --------------------------------------------------------------------------------------------- khai báo phụ
def core_path(code: str, root: Optional[Path] = None) -> Path:
    """products/<MÃ>/product-info/ua-campaign-specs/product_core.json. `root=None` → đi qua scripts/product.py."""
    code = str(code or "").strip().upper()
    if root is None:
        try:
            sys.path.insert(0, str(_REPO / "scripts")) if str(_REPO / "scripts") not in sys.path else None
            import product as _product  # noqa: WPS433  (khai báo đường dẫn sản phẩm — không phải engine)
            return _product.product_info_dir(*CORE_REL[1:-1], code=code) / CORE_REL[-1]
        except Exception:  # noqa: BLE001
            root = _REPO
    return Path(root).joinpath("products", code, *CORE_REL)


def _read_json(path: Path) -> tuple[Any, Optional[str]]:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8-sig")), None
    except FileNotFoundError:
        return None, "missing"
    except Exception as e:  # noqa: BLE001
        return None, f"{type(e).__name__}: {e}"


def load_portfolio(root: Optional[Path] = None) -> tuple[dict, list[str]]:
    """config/asa_portfolio.json → (dict, cảnh báo). Không có file → {} + cảnh báo; hỏng → {} + LỖI (tiền tố ERR)."""
    path = Path(root or _REPO) / "config" / "asa_portfolio.json"
    raw, err = _read_json(path)
    if err == "missing":
        return {}, ["không có config/asa_portfolio.json — không tự trừ được tên đối thủ/app anh em"]
    if err or not isinstance(raw, dict):
        return {}, [f"ERR config/asa_portfolio.json đọc lỗi: {err or 'không phải object'}"]
    return raw, []


def load_projects(root: Optional[Path] = None) -> tuple[dict, Optional[str]]:
    path = Path(root or _REPO) / "config" / "projects.json"
    raw, err = _read_json(path)
    if err or not isinstance(raw, dict):
        return {}, f"config/projects.json đọc lỗi: {err or 'không phải object'}"
    return raw, None


def _projects_map(projects: Any) -> dict:
    if not isinstance(projects, dict):
        return {}
    inner = projects.get("projects")
    return inner if isinstance(inner, dict) else projects


@dataclass
class BrandFilter:
    """Tên đối thủ + app anh em + brand chủ của mã KHÁC → bị trừ khỏi mọi phép bảo vệ. Brand của CHÍNH sản phẩm (khai ở
    owner_brand_aliases HOẶC sibling_brand_aliases của mã này) là `owner`; chỗ khớp tên mã khác nằm TRỌN trong chỗ khớp
    brand chính không tính (vd brand chính "<A> <B>" chứa brand "<A>" của app anh em)."""
    exclude: list[tuple[str, re.Pattern]] = field(default_factory=list)   # (nhãn, regex)
    owner: Optional[re.Pattern] = None                                    # brand chủ của chính sản phẩm
    samples_exclude: list[tuple[str, str]] = field(default_factory=list)  # (nhãn, chuỗi mẫu)
    samples_owner: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    @classmethod
    def from_portfolio(cls, portfolio: Any, code: str) -> "BrandFilter":
        bf = cls()
        pf = portfolio if isinstance(portfolio, dict) else {}
        code = str(code or "").upper()
        pats: list[tuple[str, str]] = []
        rival = pf.get("rival_brand_terms")
        if isinstance(rival, str) and rival.strip():
            pats.append(("đối thủ", rival))
        own: list[str] = []
        for key, label in (("sibling_brand_aliases", "app anh em"), ("owner_brand_aliases", "app anh em")):
            for c, p in (pf.get(key) or {}).items() if isinstance(pf.get(key), dict) else []:
                if not isinstance(p, str) or not p.strip():
                    continue
                if str(c).upper() == code:
                    # brand của CHÍNH sản phẩm — khai ở owner_brand_aliases hay sibling_brand_aliases đều là brand chủ
                    try:
                        _compile(p)
                        own.append(p)
                    except re.error as e:
                        bf.errors.append(f"asa_portfolio {key}[{c}] regex hỏng: {e}")
                    bf.samples_owner.extend(regex_samples(p))
                    continue
                pats.append((f"{label} {c}", p))
        if own:
            bf.owner = _compile("|".join(f"(?:{p})" for p in own))
        for label, p in pats:
            try:
                bf.exclude.append((label, _compile(p)))
            except re.error as e:
                bf.errors.append(f"asa_portfolio ({label}) regex hỏng: {e}")
                continue
            bf.samples_exclude.extend((label, s) for s in regex_samples(p))
        return bf

    def hit(self, text: str) -> str:
        """Nhãn nhóm brand bị trừ mà chữ (đã chuẩn hoá) trúng; '' nếu không trúng. Chỗ khớp nằm TRỌN trong một chỗ
        khớp brand chính (owner) không tính — tên sản phẩm chứa brand app anh em không bị coi là app anh em."""
        own = ([(m.start(), m.end()) for m in self.owner.finditer(text) if m.end() > m.start()]
               if self.owner is not None else [])
        for label, rx in self.exclude:
            for m in rx.finditer(text):
                if m.end() <= m.start():
                    continue
                if not any(a <= m.start() and m.end() <= b for a, b in own):
                    return label
        return ""


# --------------------------------------------------------------------------------------------- kiểm hợp lệ
def _rule_matcher(rule: dict) -> Any:
    mode = rule.get("match", "regex")
    pat = str(rule.get("pattern") or "")
    if mode == "regex":
        rx = _compile(pat)
        return lambda t: bool(rx.search(t))
    alts = [norm(a) for a in pat.split("|") if norm(a)]
    if mode == "contains":
        return lambda t: any(a in t for a in alts)
    return lambda t: t in alts


def validate(core: Any, projects: Any, portfolio: Any, code: Optional[str] = None) -> tuple[list[str], list[str]]:
    """Kiểm nội dung product_core. Trả (lỗi, cảnh báo). Lỗi ≠ rỗng = KHÔNG dùng được (engine SHADOW, lint V12 đỏ).

    `projects`: config/projects.json (cả file hoặc khối `projects`). `portfolio`: config/asa_portfolio.json.
    """
    errs: list[str] = []
    warns: list[str] = []
    if not isinstance(core, dict):
        return ["product_core phải là một object JSON"], warns
    prod = str(core.get("product") or "").strip().upper()
    code = str(code or prod).strip().upper()
    pmap = _projects_map(projects)
    if not prod:
        errs.append("thiếu `product`")
    elif prod != code:
        errs.append(f"`product` = '{prod}' khác mã sản phẩm đang nạp '{code}' (chép file của sản phẩm khác?)")
    pspec = pmap.get(code) if isinstance(pmap.get(code), dict) else None
    if pspec is None:
        errs.append(f"mã '{code}' chưa khai trong config/projects.json")
        pspec = {}
    sv = core.get("schema_version")
    if isinstance(sv, bool) or sv not in SCHEMA_VERSIONS:
        errs.append(f"`schema_version` phải là một trong {list(SCHEMA_VERSIONS)}")
        sv = None
    elif sv == 1:
        for k in V2_TOP_KEYS:
            if k in core:
                errs.append(f"`{k}` chỉ có ở schema_version 2 — đổi schema_version thành 2")
        pk1 = core.get("protected_keywords")
        if isinstance(pk1, list) and any(isinstance(r, dict) and "seeds" in r for r in pk1):
            errs.append("`protected_keywords[].seeds` chỉ có ở schema_version 2 — đổi schema_version thành 2")
    status = core.get("status")
    if status not in STATUSES:
        errs.append(f"`status` phải là một trong {list(STATUSES)}")
    elif status == "DRAFT":
        warns.append("status DRAFT — bản nháp máy dựng, chưa có người chốt")
    srcs = core.get("_sources")
    if not isinstance(srcs, list) or not srcs or not all(isinstance(s, str) and s.strip() for s in srcs):
        errs.append("`_sources` phải là danh sách nguồn không rỗng (mỗi khai báo phải truy được về nguồn)")
    for k in core:
        if not str(k).startswith("_") and k not in TOP_KEYS:
            warns.append(f"khoá lạ ở gốc: '{k}' (gõ sai tên?)")

    bf = BrandFilter.from_portfolio(portfolio, code)
    errs.extend(bf.errors)
    proj_markets = {str(m).upper() for m in (pspec.get("markets") or []) if m}
    # chữ cấm biên dịch trước (thuật ngữ content theme + seeds kiểm với chúng); mẫu hỏng báo ở mục chữ cấm bên dưới
    forb_rx: list[tuple[Any, str]] = []
    forb_raw = core.get("forbidden_terms")
    for ft in forb_raw if isinstance(forb_raw, list) else []:
        if isinstance(ft, dict) and isinstance(ft.get("pattern"), str) and ft["pattern"].strip():
            try:
                forb_rx.append((_compile(ft["pattern"]), str(ft.get("why") or ft["pattern"])))
            except re.error:
                pass

    # ---- chủ đề
    themes = core.get("core_themes")
    theme_names: set[str] = set()
    all_terms: list[tuple[str, str]] = []
    core_lang_terms: list[tuple[str, str, str]] = []      # (chủ đề, ngôn ngữ, thuật ngữ) — kiểm trùng với content
    if not isinstance(themes, list) or not themes:
        errs.append("`core_themes` phải có ít nhất một chủ đề")
        themes = []
    for i, th in enumerate(themes):
        where = f"core_themes[{i}]"
        if not isinstance(th, dict):
            errs.append(f"{where} phải là object")
            continue
        name = th.get("name")
        if not isinstance(name, str) or not name.strip():
            errs.append(f"{where} thiếu `name`")
        elif name in theme_names:
            errs.append(f"{where} trùng tên chủ đề '{name}'")
        else:
            theme_names.add(name)
            where = f"chủ đề '{name}'"
            if sv == 2 and not _THEME_NAME_RE.match(name):
                errs.append(f"{where}: tên chủ đề phải dạng ^[a-z][a-z_]{{1,15}}$ ở schema_version 2 (ghép vào id ô / "
                            "tên ad group máy tạo)")
        terms = th.get("terms")
        n_terms = 0
        if not isinstance(terms, dict) or not terms:
            errs.append(f"{where}: `terms` phải là object {{ngôn ngữ: [thuật ngữ]}}")
            terms = {}
        for lang, lst in terms.items():
            if str(lang).startswith("_"):
                continue
            if not _LANG_RE.match(str(lang)):
                errs.append(f"{where}: mã ngôn ngữ '{lang}' sai dạng (vd en, ja, zh-Hant)")
            if not isinstance(lst, list) or not all(isinstance(t, str) and norm(t) for t in lst):
                errs.append(f"{where}: terms['{lang}'] phải là danh sách chuỗi không rỗng")
                continue
            for t in lst:
                n_terms += 1
                all_terms.append((str(name), t))
                core_lang_terms.append((str(name), str(lang), t))
                lab = bf.hit(norm(t))
                if lab:
                    errs.append(f"{where}: thuật ngữ '{t}' trúng tên {lab} — chủ đề cốt lõi không được mang tên "
                                "đối thủ/app anh em")
        if n_terms == 0 and isinstance(terms, dict) and terms:
            errs.append(f"{where}: không có thuật ngữ nào")
        uac = th.get("uac")
        if uac is not None:
            if not isinstance(uac, dict):
                errs.append(f"{where}: `uac` phải là object")
            else:
                mta = uac.get("min_text_assets") or {}
                if not isinstance(mta, dict):
                    errs.append(f"{where}: uac.min_text_assets phải là object")
                    mta = {}
                for f_, n in mta.items():
                    if f_ not in TEXT_FIELDS:
                        errs.append(f"{where}: uac.min_text_assets có loại '{f_}' (chỉ {list(TEXT_FIELDS)})")
                    elif not _is_int(n) or not 0 <= n <= TEXT_LIST_LEN:
                        errs.append(f"{where}: uac.min_text_assets.{f_} phải là số nguyên 0..{TEXT_LIST_LEN}")
                if uac.get("per", "campaign") not in UAC_PER:
                    errs.append(f"{where}: uac.per phải là một trong {list(UAC_PER)}")
        asa = th.get("asa")
        if asa is not None:
            n = asa.get("min_enabled_keywords_per_market", 0) if isinstance(asa, dict) else None
            if not _is_int(n) or n < 0:
                errs.append(f"{where}: asa.min_enabled_keywords_per_market phải là số nguyên ≥ 0")

    # ---- content theme (v2): key content của ad group
    cts = core.get("content_themes")
    content_names: set[str] = set()
    content_terms: list[tuple[str, str, str]] = []
    compat: dict[str, set[str]] = {}
    if cts is not None and not isinstance(cts, list):
        errs.append("`content_themes` phải là danh sách")
        cts = []
    for i, th in enumerate(cts or []):
        where = f"content_themes[{i}]"
        if not isinstance(th, dict):
            errs.append(f"{where} phải là object")
            continue
        name = th.get("name")
        if not isinstance(name, str) or not _THEME_NAME_RE.match(name):
            errs.append(f"{where}: `name` phải dạng ^[a-z][a-z_]{{1,15}}$ (ghép vào id ô / tên ad group máy tạo), "
                        f"gặp {name!r}")
            name = None
        elif name in theme_names or name in content_names:
            errs.append(f"{where}: tên chủ đề '{name}' trùng — tên phải duy nhất trên core_themes ∪ content_themes")
            name = None
        else:
            content_names.add(name)
            where = f"content theme '{name}'"
        for k in th:
            if not str(k).startswith("_") and k not in CONTENT_KEYS:
                warns.append(f"{where}: khoá lạ '{k}'")
        if "label" in th and (not isinstance(th["label"], str) or not th["label"].strip()):
            errs.append(f"{where}: `label` phải là chuỗi không rỗng")
        for bk in ("case_sensitive", "exclusive"):
            if bk in th and not isinstance(th[bk], bool):
                errs.append(f"{where}: `{bk}` phải là true / false")
        terms = th.get("terms")
        n_terms = 0
        if not isinstance(terms, dict) or not terms:
            errs.append(f"{where}: `terms` phải là object {{ngôn ngữ | \"*\": [thuật ngữ]}}")
            terms = {}
        for lang, lst in terms.items():
            if str(lang).startswith("_"):
                continue
            if lang != "*" and not _LANG_RE.match(str(lang)):
                errs.append(f"{where}: mã ngôn ngữ '{lang}' sai dạng (vd en, ja, zh-Hant, hoặc \"*\")")
            if not isinstance(lst, list) or not all(isinstance(t, str) and norm(t) for t in lst):
                errs.append(f"{where}: terms['{lang}'] phải là danh sách chuỗi không rỗng")
                continue
            for t in lst:
                n_terms += 1
                if name:
                    content_terms.append((name, str(lang), t))
                lab = bf.hit(norm(t))
                if lab:
                    errs.append(f"{where}: thuật ngữ '{t}' trúng tên {lab} — key content không được mang tên đối thủ/app "
                                "anh em")
                for rx, why in forb_rx:
                    if rx.search(norm(t)):
                        errs.append(f"{where}: thuật ngữ '{t}' trúng chữ cấm ({why})")
                        break
        if n_terms == 0:
            errs.append(f"{where}: phải có ít nhất một thuật ngữ")
        cw = th.get("compatible_with", [])
        if not isinstance(cw, list) or not all(isinstance(x, str) and x for x in cw):
            errs.append(f"{where}: `compatible_with` phải là danh sách tên chủ đề")
            cw = []
        if name:
            compat[name] = set(cw)
        for lk in ("number_whitelist", "season_events"):
            v = th.get(lk)
            if v is not None and (not isinstance(v, list) or not all(isinstance(x, str) and x.strip() for x in v)):
                errs.append(f"{where}: `{lk}` phải là danh sách chuỗi không rỗng")
        uac = th.get("uac")
        if uac is not None:
            if not isinstance(uac, dict):
                errs.append(f"{where}: `uac` phải là object")
            else:
                for k in uac:
                    if not str(k).startswith("_") and k != "min_text_assets_per_ad_group":
                        warns.append(f"{where}: uac có khoá lạ '{k}'")
                mta = uac.get("min_text_assets_per_ad_group") or {}
                if not isinstance(mta, dict):
                    errs.append(f"{where}: uac.min_text_assets_per_ad_group phải là object")
                    mta = {}
                for f_, n in mta.items():
                    if f_ not in TEXT_FIELDS:
                        errs.append(f"{where}: uac.min_text_assets_per_ad_group có loại '{f_}' (chỉ {list(TEXT_FIELDS)})")
                    elif not _is_int(n) or not 0 <= n <= TEXT_LIST_LEN:
                        errs.append(f"{where}: uac.min_text_assets_per_ad_group.{f_} phải là số nguyên 0..{TEXT_LIST_LEN}")
    known = theme_names | content_names
    for n_, cw in compat.items():
        for x in sorted(cw):
            if x not in known:
                errs.append(f"content theme '{n_}': compatible_with có '{x}' chưa khai ở core_themes / content_themes")
    # thuật ngữ trùng giữa hai chủ đề cùng ngôn ngữ ("*" = mọi ngôn ngữ) — chỉ được khi hai content theme tương thích
    # HAI CHIỀU; trùng với chủ đề cốt lõi luôn là lỗi (chữ đó sẽ được đếm cho cả hai)
    pool = [(n_, lg, norm(t), True) for n_, lg, t in content_terms] + \
           [(n_, lg, norm(t), False) for n_, lg, t in core_lang_terms] if content_terms else []
    dup_seen: set = set()
    for a in range(len(pool)):
        na, la, ta, ca = pool[a]
        if not ca:
            continue
        for b in range(len(pool)):
            nb, lb, tb, cb = pool[b]
            if nb == na or ta != tb or not (la == lb or "*" in (la, lb)) or (cb and b < a):
                continue
            two_way = cb and nb in compat.get(na, set()) and na in compat.get(nb, set())
            key = (min(na, nb), max(na, nb), ta)
            if two_way or key in dup_seen:
                continue
            dup_seen.add(key)
            errs.append(f"thuật ngữ '{ta}' ({la}) trùng giữa chủ đề '{na}' và '{nb}' — "
                        + ("khai compatible_with hai chiều" if cb else "không được trùng chủ đề cốt lõi"))
    ctr = core.get("content_theme_rules")
    if ctr is not None:
        if not isinstance(ctr, dict):
            errs.append("`content_theme_rules` phải là object")
        else:
            for k, v in ctr.items():
                if str(k).startswith("_"):
                    continue
                if k not in CONTENT_RULE_KEYS:
                    warns.append(f"content_theme_rules: khoá lạ '{k}'")
                elif not isinstance(v, bool):
                    errs.append(f"content_theme_rules.{k} phải là true / false")

    # ---- keyword bảo vệ
    rules = core.get("protected_keywords")
    if rules is None:
        rules = []
    if not isinstance(rules, list):
        errs.append("`protected_keywords` phải là danh sách")
        rules = []
    if not rules:
        warns.append("chưa khai keyword bảo vệ nào (`protected_keywords` rỗng) — chỉ chủ đề được giữ")
    ids: set[str] = set()
    for i, r in enumerate(rules):
        where = f"protected_keywords[{i}]"
        if not isinstance(r, dict):
            errs.append(f"{where} phải là object")
            continue
        rid = r.get("id")
        if not isinstance(rid, str) or not rid.strip():
            errs.append(f"{where} thiếu `id`")
        elif rid in ids:
            errs.append(f"{where}: trùng id '{rid}'")
        else:
            ids.add(rid)
            where = f"keyword bảo vệ '{rid}'"
        for k in r:
            if not str(k).startswith("_") and k not in RULE_KEYS:
                warns.append(f"{where}: khoá lạ '{k}'")
        mode = r.get("match", "regex")
        pat = r.get("pattern")
        matcher = None
        if mode not in MATCH_MODES:
            errs.append(f"{where}: `match` phải là một trong {list(MATCH_MODES)}")
        elif not isinstance(pat, str) or not pat.strip():
            errs.append(f"{where}: thiếu `pattern`")
        else:
            try:
                matcher = _rule_matcher(r)
            except re.error as e:
                errs.append(f"{where}: regex không biên dịch được: {e}")
        if matcher is not None:
            for lab, s in bf.samples_exclude:
                if matcher(s):
                    # chỉ CẢNH BÁO: lúc chạy rules_for/keyword_theme_hits trừ tên đối thủ/app anh em TRƯỚC khi khớp
                    # (keyword mang tên đó không bao giờ được bảo vệ) — chặn ở đây làm keyword cốt lõi là chuỗi con
                    # của tên đối thủ không bao giờ khai được (phản biện v2)
                    warns.append(f"{where}: mẫu cũng khớp tên {lab} '{s}' — keyword mang tên đó tự bị trừ lúc chạy "
                                 "(không được bảo vệ)")
                    break
            for s in bf.samples_owner:
                if matcher(s):
                    errs.append(f"{where}: mẫu khớp brand chủ '{s}' — brand đã được bảo vệ qua "
                                "config/asa_portfolio.json, không khai lại ở đây (hai nguồn sự thật)")
                    break
        mk = r.get("markets")
        if not isinstance(mk, list) or not mk:
            errs.append(f"{where}: `markets` phải là danh sách mã thị trường không rỗng")
        else:
            for m in mk:
                mu = str(m).upper()
                if not _MARKET_RE.match(mu):
                    errs.append(f"{where}: mã thị trường '{m}' sai dạng")
                elif proj_markets and mu not in proj_markets:
                    errs.append(f"{where}: thị trường '{m}' không có trong config/projects.json "
                                f"(markets của {code}: {', '.join(sorted(proj_markets))})")
        seeds = r.get("seeds")
        if seeds is not None:
            rmk = {str(m).upper() for m in mk} if isinstance(mk, list) else set()
            if not isinstance(seeds, dict) or not any(not str(k).startswith("_") for k in seeds):
                errs.append(f"{where}: `seeds` phải là object {{thị trường: [keyword nguyên văn]}} không rỗng")
                seeds = {}
            for m, lst in seeds.items():
                if str(m).startswith("_"):
                    continue
                if str(m).upper() not in rmk:
                    errs.append(f"{where}: seeds có thị trường '{m}' ngoài `markets` của luật")
                if not isinstance(lst, list) or not lst or not all(isinstance(s, str) and norm(s) for s in lst):
                    errs.append(f"{where}: seeds['{m}'] phải là danh sách keyword không rỗng")
                    continue
                for s in lst:
                    t = norm(s)
                    if matcher is not None and not matcher(t):
                        errs.append(f"{where}: seed '{s}' ({m}) không khớp `pattern` của chính luật")
                    lab = bf.hit(t)
                    if lab:
                        errs.append(f"{where}: seed '{s}' ({m}) trúng tên {lab}")
                    if bf.owner is not None and bf.owner.search(t):
                        errs.append(f"{where}: seed '{s}' ({m}) trúng brand chủ — keyword brand thuộc camp BRAND")
                    for rx, why in forb_rx:
                        if rx.search(t):
                            errs.append(f"{where}: seed '{s}' ({m}) trúng chữ cấm ({why})")
                            break
        theme = r.get("theme")
        if theme is not None and theme not in theme_names:
            errs.append(f"{where}: `theme` = '{theme}' không có trong core_themes")
        nv = r.get("never")
        if not isinstance(nv, list) or not nv or any(x not in NEVER_VALUES for x in nv):
            errs.append(f"{where}: `never` phải là danh sách con không rỗng của {list(NEVER_VALUES)}")
        me = r.get("min_enabled_per_market", 1)
        if not _is_int(me) or me < 0:
            errs.append(f"{where}: `min_enabled_per_market` phải là số nguyên ≥ 0")
        bfl = r.get("bid_floor")
        if bfl is not None:
            if not isinstance(bfl, dict):
                errs.append(f"{where}: `bid_floor` phải là object")
            else:
                x = bfl.get("x_cpt28")
                if x is not None and (_num(x) is None or not 0 < float(x) <= X_CPT28_MAX):
                    errs.append(f"{where}: bid_floor.x_cpt28 phải trong (0; {X_CPT28_MAX}] hoặc null")
                mu = bfl.get("min_usd")
                if mu is not None and (_num(mu) is None or float(mu) <= 0):
                    errs.append(f"{where}: bid_floor.min_usd phải > 0 hoặc null")
        ms = r.get("max_spend_share_cell")
        if ms is not None and (_num(ms) is None or not 0 < float(ms) <= 1):
            errs.append(f"{where}: `max_spend_share_cell` phải trong (0; 1] hoặc null")
        ex = r.get("escalate_cpi_x_kpi")
        if ex is not None and (_num(ex) is None or float(ex) < 1):
            errs.append(f"{where}: `escalate_cpi_x_kpi` phải ≥ 1 hoặc null")

    # ---- chữ cấm
    forb = core.get("forbidden_terms")
    if forb is None:
        forb = []
    if not isinstance(forb, list):
        errs.append("`forbidden_terms` phải là danh sách")
        forb = []
    for i, ft in enumerate(forb):
        where = f"forbidden_terms[{i}]"
        if not isinstance(ft, dict):
            errs.append(f"{where} phải là object")
            continue
        pat = ft.get("pattern")
        rx = None
        if not isinstance(pat, str) or not pat.strip():
            errs.append(f"{where}: thiếu `pattern`")
        else:
            try:
                rx = _compile(pat)
            except re.error as e:
                errs.append(f"{where}: regex không biên dịch được: {e}")
        sc = ft.get("scope")
        if not isinstance(sc, list) or not sc or any(x not in SCOPES for x in sc):
            errs.append(f"{where}: `scope` phải là danh sách con không rỗng của {list(SCOPES)}")
        if not isinstance(ft.get("why"), str) or not ft.get("why", "").strip():
            errs.append(f"{where}: thiếu `why` (vì sao cấm)")
        if rx is not None:
            for tname, t in all_terms:
                if rx.search(norm(t)):
                    errs.append(f"{where}: chữ cấm trúng thuật ngữ '{t}' của chủ đề cốt lõi '{tname}' — hai khai "
                                "báo mâu thuẫn (một bên đòi có, một bên cấm)")
                    break
    return errs, warns


# --------------------------------------------------------------------------------------------- lõi đã nạp
@dataclass
class Rule:
    id: str
    markets: frozenset
    theme: Optional[str]
    never: frozenset
    min_enabled: int
    x_cpt28: Optional[float]
    min_usd: Optional[float]
    max_share: Optional[float]
    escalate_x: Optional[float]
    raw: dict
    _m: Any = None

    def matches(self, t: str) -> bool:
        return bool(self._m(t))


@dataclass
class Theme:
    name: str
    terms: dict                        # lang → [regex]
    uac_min: dict                      # HEADLINE/DESCRIPTION → n
    per: str
    asa_min: int

    def regexes(self, lang: Optional[str]) -> list[re.Pattern]:
        if lang:
            lang = str(lang)
            if lang in self.terms:
                return self.terms[lang]
            base = lang.split("-")[0].lower()
            same = [rx for k, v in self.terms.items() if k.split("-")[0].lower() == base for rx in v]
            if same:
                return same
        return [rx for v in self.terms.values() for rx in v]


@dataclass
class ContentTheme:
    """Content theme (key content của ad group, v2). terms giữ chữ gốc theo ngôn ngữ ("*" = mọi ngôn ngữ)."""
    name: str
    label: str
    terms: dict                        # lang | "*" → [chữ gốc]
    case_sensitive: bool
    compatible: frozenset
    number_whitelist: list
    uac_min_ag: dict                   # HEADLINE / DESCRIPTION → n (độ phủ K theo cả ad group)
    season_events: list
    exclusive: bool
    raw: dict
    _rx: dict = field(default_factory=dict)

    def term_list(self, lang: Optional[str]) -> list[str]:
        return [t for k in _pick_langs(self.terms, lang) for t in self.terms.get(k) or []]

    def regexes(self, lang: Optional[str]) -> list[re.Pattern]:
        out = []
        for k in _pick_langs(self.terms, lang):
            if k not in self._rx:
                self._rx[k] = [_term_regex(t, case_sensitive=self.case_sensitive, script_boundary=True)
                               for t in self.terms.get(k) or []]
            out.extend(self._rx[k])
        return out

    def hit(self, text: Any, lang: Optional[str]) -> bool:
        t = norm_cs(text) if self.case_sensitive else norm(text)
        return bool(t) and any(rx.search(t) for rx in self.regexes(lang))


@dataclass
class Floor:
    value: Optional[float]             # sàn hiệu lực đã kẹp trần (None = không có sàn)
    core_floor: Optional[float]        # sàn do product_core (chưa kẹp)
    source: str                        # "core" | "memory" | "none"
    unfundable: bool                   # sàn cốt lõi > trần cứng → CORE_UNFUNDABLE
    rule_ids: list[str]


class ProductCore:
    """product_core đã kiểm hợp lệ. Mọi hàm nhận chữ thô; tự chuẩn hoá + tự trừ tên đối thủ/app anh em."""

    def __init__(self, raw: dict, portfolio: Any = None, code: Optional[str] = None) -> None:
        self.raw = raw
        self.code = str(code or raw.get("product") or "").upper()
        self.status = raw.get("status")
        self.brands = BrandFilter.from_portfolio(portfolio, self.code)
        self.rules: list[Rule] = []
        for r in raw.get("protected_keywords") or []:
            bfl = r.get("bid_floor") or {}
            self.rules.append(Rule(
                id=r["id"], markets=frozenset(str(m).upper() for m in r.get("markets") or []),
                theme=r.get("theme"), never=frozenset(r.get("never") or []),
                min_enabled=int(r.get("min_enabled_per_market", 1)),
                x_cpt28=_num(bfl.get("x_cpt28")), min_usd=_num(bfl.get("min_usd")),
                max_share=_num(r.get("max_spend_share_cell")), escalate_x=_num(r.get("escalate_cpi_x_kpi")),
                raw=r, _m=_rule_matcher(r)))
        self.themes: list[Theme] = []
        for th in raw.get("core_themes") or []:
            uac = th.get("uac") or {}
            self.themes.append(Theme(
                name=th["name"],
                terms={k: [_term_regex(t) for t in v] for k, v in (th.get("terms") or {}).items()
                       if not str(k).startswith("_")},
                uac_min={f: int((uac.get("min_text_assets") or {}).get(f, 0)) for f in TEXT_FIELDS},
                per=str(uac.get("per", "campaign")),
                asa_min=int((th.get("asa") or {}).get("min_enabled_keywords_per_market", 0))))
        self.forbidden = [(_compile(f["pattern"]), frozenset(f.get("scope") or []), str(f.get("why") or ""))
                          for f in raw.get("forbidden_terms") or []]
        # ---- v2: content theme (KHÔNG vào self.themes — chủ đề cốt lõi giữ nguyên nghĩa v1)
        self.schema_version = raw.get("schema_version", 1)
        rr = raw.get("content_theme_rules") if isinstance(raw.get("content_theme_rules"), dict) else {}
        self.content_rules = {"exclusive_default": rr.get("exclusive_default", True) is not False,
                              "core_terms_allowed_in_content_lines":
                                  rr.get("core_terms_allowed_in_content_lines", True) is not False}
        self._core_terms = {th["name"]: {k: list(v) for k, v in (th.get("terms") or {}).items()
                                         if not str(k).startswith("_")}
                            for th in raw.get("core_themes") or []}
        self.content_themes: list[ContentTheme] = []
        for th in raw.get("content_themes") or []:
            mta = ((th.get("uac") or {}).get("min_text_assets_per_ad_group") or {})
            self.content_themes.append(ContentTheme(
                name=th["name"], label=str(th.get("label") or th["name"]),
                terms={k: list(v) for k, v in (th.get("terms") or {}).items() if not str(k).startswith("_")},
                case_sensitive=th.get("case_sensitive") is True,
                compatible=frozenset(th.get("compatible_with") or []),
                number_whitelist=list(th.get("number_whitelist") or []),
                uac_min_ag={f: int(mta.get(f, 0)) for f in TEXT_FIELDS},
                season_events=list(th.get("season_events") or []),
                exclusive=(th["exclusive"] if isinstance(th.get("exclusive"), bool)
                           else self.content_rules["exclusive_default"]),
                raw=th))
        self._content = {th.name: th for th in self.content_themes}

    @property
    def is_final(self) -> bool:
        return self.status == "FINAL"

    # ---- keyword
    def excluded(self, text: str) -> str:
        """Nhãn đối thủ/app anh em mà chữ trúng ('' = không) — chữ đó KHÔNG BAO GIỜ được bảo vệ."""
        return self.brands.hit(norm(text))

    def rules_for(self, text: str, market: Optional[str] = None) -> list[Rule]:
        t = norm(text)
        if not t or self.brands.hit(t):
            return []
        mk = str(market).upper() if market else None
        return [r for r in self.rules if (mk is None or mk in r.markets) and r.matches(t)]

    def match(self, text: str, market: Optional[str] = None) -> list[str]:
        """id các keyword bảo vệ mà chữ khớp ở thị trường (None = bất kỳ thị trường nào đã khai)."""
        return [r.id for r in self.rules_for(text, market)]

    def is_protected(self, text: str, market: Optional[str] = None) -> bool:
        return bool(self.rules_for(text, market))

    def blocks(self, text: str, market: Optional[str], op: str) -> list[str]:
        """id các luật cấm thao tác `op` (pause|negative|campaign_pause|adgroup_pause) trên chữ này."""
        return [r.id for r in self.rules_for(text, market) if op in r.never]

    def keyword_theme_hits(self, text: str) -> list[str]:
        """Chủ đề mà một KEYWORD thuộc về (mọi ngôn ngữ; đã trừ đối thủ/app anh em)."""
        t = norm(text)
        if not t or self.brands.hit(t):
            return []
        return [th.name for th in self.themes if any(rx.search(t) for rx in th.regexes(None))]

    def owner_hit(self, text: str) -> bool:
        """Chữ trúng brand chủ của CHÍNH sản phẩm (asa_portfolio owner_brand_aliases)."""
        t = norm(text)
        return bool(t and self.brands.owner is not None and self.brands.owner.search(t))

    def coverage(self, keywords: Iterable[dict], market: str, exclude_keys: Iterable[str] = ()) -> dict:
        """Độ phủ ở một thị trường: {"rules": {id: n}, "themes": {tên: n}} — đếm keyword CHUNG ĐANG BẬT.

        keywords: dict có `text` (hoặc `keyword`), `market`, `enabled` (mặc định True), `key` (định danh thực thể).
        `exclude_keys`: các key coi như đã bị gỡ (để tính độ phủ SAU lệnh).
        Keyword mang brand chủ ("<brand> <cụm cốt lõi>") KHÔNG tính vào độ phủ: brand chủ đã được bảo vệ riêng qua
        asa_portfolio, còn độ phủ chỉ đo keyword chung — nếu đếm, một keyword brand sẽ vô hiệu bảo vệ keyword chung."""
        mk = str(market or "").upper()
        ex = {str(k) for k in exclude_keys or ()}
        rules = {r.id: 0 for r in self.rules if mk in r.markets}
        themes = {th.name: 0 for th in self.themes}
        for kw in keywords or ():
            if str(kw.get("market") or "").upper() != mk or kw.get("enabled", True) is False:
                continue
            if str(kw.get("key")) in ex:
                continue
            txt = kw.get("text", kw.get("keyword", ""))
            if self.owner_hit(txt):
                continue
            for rid in self.match(txt, mk):
                rules[rid] = rules.get(rid, 0) + 1
            for tn in self.keyword_theme_hits(txt):
                themes[tn] += 1
        return {"rules": rules, "themes": themes}

    def removal_violations(self, keywords: Iterable[dict], market: str, removing_keys: Iterable[str]) -> list[dict]:
        """Lệnh gỡ (dừng/negative/dừng camp/ad group) làm độ phủ SAU < min và < TRƯỚC → vi phạm (guard BLOCK)."""
        kws = list(keywords or ())
        before = self.coverage(kws, market)
        after = self.coverage(kws, market, removing_keys)
        out: list[dict] = []
        for r in self.rules:
            if r.id not in before["rules"]:
                continue
            b, a = before["rules"][r.id], after["rules"][r.id]
            if a < b and a < r.min_enabled:
                out.append({"kind": "keyword", "id": r.id, "market": str(market).upper(), "before": b, "after": a,
                            "min": r.min_enabled})
        for th in self.themes:
            b, a = before["themes"][th.name], after["themes"][th.name]
            if a < b and a < th.asa_min:
                out.append({"kind": "theme", "id": th.name, "market": str(market).upper(), "before": b, "after": a,
                            "min": th.asa_min})
        return out

    def floor(self, text: str, market: Optional[str], *, cpt28: Optional[float] = None,
              mem_floor: Optional[float] = None, hard_cap: Optional[float] = None) -> Floor:
        """Sàn bid hiệu lực = max(memory, x_cpt28 × CPT28, min_usd), kẹp ≤ trần cứng; sàn cốt lõi > trần → unfundable."""
        rs = self.rules_for(text, market)
        mem = _num(mem_floor)
        cap = _num(hard_cap)
        core_f: Optional[float] = None
        c28 = _num(cpt28)
        for r in rs:
            cands = [v for v in ((r.x_cpt28 * c28) if (r.x_cpt28 and c28 and c28 > 0) else None, r.min_usd)
                     if v is not None]
            if cands:
                core_f = max(cands) if core_f is None else max(core_f, max(cands))
        vals = [v for v in (mem, core_f) if v is not None]
        if not vals:
            return Floor(None, None, "none", False, [r.id for r in rs])
        val = max(vals)
        src = "core" if core_f is not None and core_f >= (mem or 0) else "memory"
        unf = bool(core_f is not None and cap is not None and core_f > cap)
        if cap is not None and val > cap:
            val = cap
        return Floor(round(val, 6), core_f, src, unf, [r.id for r in rs])

    def escalation(self, text: str, market: Optional[str], *, cpi: Optional[float] = None,
                   kpi: Optional[float] = None, spend_share_cell: Optional[float] = None,
                   spend: Optional[float] = None, installs: Optional[float] = None) -> list[str]:
        """Cờ khi keyword cốt lõi tốn quá mức: CORE_SPEND_SHARE / CORE_CPI_ESCALATE (bid về sàn + cảnh báo, không dừng).
        Có chi mà 0 install (CPI vô cực — `spend`/`installs` của cùng cửa sổ): chi > escalate_cpi_x_kpi × KPI tức là
        CPI chắc chắn đã vượt ngưỡng ngay cả khi install kế tiếp tới → CORE_CPI_ESCALATE (ca đốt tiền nặng nhất)."""
        out: list[str] = []
        for r in self.rules_for(text, market):
            sh = _num(spend_share_cell)
            if r.max_share is not None and sh is not None and sh > r.max_share and "CORE_SPEND_SHARE" not in out:
                out.append("CORE_SPEND_SHARE")
            c, k = _num(cpi), _num(kpi)
            sp, ins = _num(spend), _num(installs)
            zero_burn = bool(c is None and ins is not None and ins <= 0 and sp is not None and k
                             and r.escalate_x is not None and sp > r.escalate_x * k)
            hot = r.escalate_x is not None and ((c is not None and bool(k) and c > r.escalate_x * k) or zero_burn)
            if hot and "CORE_CPI_ESCALATE" not in out:
                out.append("CORE_CPI_ESCALATE")
        return out

    # ---- chữ quảng cáo
    def theme_hits(self, text: str, lang: Optional[str] = None) -> list[str]:
        """Chủ đề cốt lõi mà một dòng chữ mang (lang: mã ngôn ngữ của dòng; không khai → mọi ngôn ngữ)."""
        t = norm(text)
        if not t:
            return []
        return [th.name for th in self.themes if any(rx.search(t) for rx in th.regexes(lang))]

    def forbidden_hits(self, text: str, scope: str) -> list[str]:
        """Lý do cấm (why) của các chữ cấm trúng, theo phạm vi uac_text | asa_harvest."""
        t = norm(text)
        return [why for rx, sc, why in self.forbidden if scope in sc and rx.search(t)]

    def text_coverage(self, texts: Iterable[tuple[str, str]], lang: Optional[str] = None) -> dict:
        """{chủ đề: {HEADLINE: n, DESCRIPTION: n}} cho danh sách (field_type, chữ) của một camp/ad group."""
        cov = {th.name: {f: 0 for f in TEXT_FIELDS} for th in self.themes}
        for ftype, txt in texts or ():
            f = str(ftype or "").upper()
            if f not in TEXT_FIELDS:
                continue
            for tn in self.theme_hits(txt, lang):
                cov[tn][f] += 1
        return cov

    def text_gaps(self, texts: Iterable[tuple[str, str]], lang: Optional[str] = None) -> list[dict]:
        """Thiếu chủ đề cốt lõi: [{theme, field, have, min}] — dùng cho dòng 'thiếu chủ đề cốt lõi' của báo cáo."""
        cov = self.text_coverage(texts, lang)
        return [{"theme": th.name, "field": f, "have": cov[th.name][f], "min": th.uac_min[f]}
                for th in self.themes for f in TEXT_FIELDS if cov[th.name][f] < th.uac_min[f]]

    def removable_text(self, texts: list[tuple[str, str]], idx: int, lang: Optional[str] = None) -> bool:
        """Gỡ dòng thứ idx có làm độ phủ chủ đề < min (và giảm) không. False = KHÔNG được đề xuất gỡ."""
        before = self.text_coverage(texts, lang)
        after = self.text_coverage([x for i, x in enumerate(texts) if i != idx], lang)
        for th in self.themes:
            for f in TEXT_FIELDS:
                if after[th.name][f] < before[th.name][f] and after[th.name][f] < th.uac_min[f]:
                    return False
        return True

    def text_swap_check(self, before: list[tuple[str, str]], after: list[tuple[str, str]],
                        lang: Optional[str] = None) -> list[str]:
        """Kiểm một lượt thay chữ. Rỗng = hợp lệ. Độ phủ sau ≥ min HOẶC tăng so với trước; dòng mới không trúng chữ cấm."""
        reasons: list[str] = []
        cb, ca = self.text_coverage(before, lang), self.text_coverage(after, lang)
        for th in self.themes:
            for f in TEXT_FIELDS:
                mn, b, a = th.uac_min[f], cb[th.name][f], ca[th.name][f]
                if mn and a < mn and a <= b:
                    reasons.append(f"chủ đề cốt lõi '{th.name}' ở {f}: sau thay còn {a} dòng (tối thiểu {mn}, "
                                   f"trước {b})")
        old = {(str(f).upper(), norm(t)) for f, t in before}
        for f, t in after:
            if (str(f).upper(), norm(t)) in old:
                continue
            for why in self.forbidden_hits(t, "uac_text"):
                reasons.append(f"dòng mới '{t}' trúng chữ cấm: {why}")
        return reasons

    # ---- v2: key content (content theme)
    def content_theme(self, name: str) -> Optional[dict]:
        """Khai báo gốc của content theme `name` (None = không phải content theme). Chỉ đọc."""
        th = self._content.get(str(name))
        return th.raw if th is not None else None

    def compatible(self, names: Iterable[str]) -> set[str]:
        """K ∪ compatible_with(K) ∪ {chủ đề khai K trong compatible_with của nó} — tập chủ đề được phép xuất hiện trong
        dòng chữ của ad group mang K. Tương thích là quan hệ HAI CHIỀU (structure R5): chủ đề cốt lõi không khai được
        compatible_with, nên ad group K = chủ đề cốt lõi phải nhận các content theme đã khai tương thích với nó; và
        "chủ đề A tương thích chủ đề B" khi B khai A trong compatible_with của B."""
        ks = {str(n) for n in names or ()}
        out = set(ks)
        for n in ks:
            th = self._content.get(n)
            if th is not None:
                out |= set(th.compatible)
        for th in self.content_themes:
            if ks & set(th.compatible):
                out.add(th.name)
        return out

    def theme_terms(self, names: Iterable[str], lang: Optional[str]) -> list[str]:
        """Thuật ngữ của các chủ đề `names` ở ngôn ngữ `lang`: đúng ngôn ngữ (hoặc cùng gốc) trước, "*" sau; bỏ trùng.
        Content theme không có ngôn ngữ đó và không có "*" → không có thuật ngữ. Tên chủ đề cốt lõi: như
        Theme.regexes (ngôn ngữ chưa khai → mọi ngôn ngữ)."""
        out: list[str] = []
        seen: set[str] = set()
        for n in names or ():
            th = self._content.get(str(n))
            if th is not None:
                lst = th.term_list(lang)
            elif str(n) in self._core_terms:
                d = self._core_terms[str(n)]
                ks = _pick_langs(d, lang) or list(d)
                lst = [t for k in ks for t in d.get(k) or []]
            else:
                lst = []
            for t in lst:
                key = norm_cs(t)
                if key and key not in seen:
                    seen.add(key)
                    out.append(t)
        return out

    def theme_hit(self, text: Any, name: str, lang: Optional[str]) -> bool:
        """Dòng chữ mang chủ đề `name` (content theme: tôn trọng case_sensitive; chủ đề cốt lõi: như theme_hits)."""
        th = self._content.get(str(name))
        if th is not None:
            return th.hit(text, lang)
        return str(name) in self.theme_hits(str(text or ""), lang)

    def foreign_themes(self, text: Any, allowed: Iterable[str], lang: Optional[str]) -> list[str]:
        """Content theme NGOÀI K ∪ compatible_with(K) mà dòng chữ mang (vi phạm luật "mỗi dòng chỉ nói key content của
        ad group"). Bỏ chủ đề cốt lõi; content theme `exclusive: false` không tính."""
        ok = self.compatible(allowed)
        return [th.name for th in self.content_themes if th.name not in ok and th.exclusive and th.hit(text, lang)]

    def advantage_seeds(self, market: str) -> list[tuple[str, str]]:
        """(id luật, keyword nguyên văn) từ protected_keywords[*].seeds[market] — hạt giống camp ADVANTAGE (ASA).
        Bỏ seed trúng đối thủ / app anh em / brand chủ hoặc không khớp mẫu của luật (phòng thủ khi file chưa kiểm)."""
        mk = str(market or "").upper()
        out: list[tuple[str, str]] = []
        seen: set[str] = set()
        for r in self.rules:
            if mk not in r.markets:
                continue
            seeds = r.raw.get("seeds") if isinstance(r.raw.get("seeds"), dict) else {}
            lst = next((v for k, v in seeds.items() if str(k).upper() == mk), None) or []
            for kw in lst if isinstance(lst, list) else []:
                t = norm(kw)
                if not t or t in seen or self.brands.hit(t) or self.owner_hit(kw) or not r.matches(t):
                    continue
                seen.add(t)
                out.append((r.id, kw))
        return out

    def theme_of_name(self, name: Any, lang_hint: Optional[str] = None) -> list[str]:
        """Dự phòng: suy key content từ TÊN ad group (tên chủ đề hoặc thuật ngữ trong tên). Content theme trước, chủ đề
        cốt lõi sau. Chỉ dùng cho báo cáo (SPEC v3 §C.5) — không làm căn cứ thay chữ / dừng / tạo."""
        t = norm(name)
        if not t:
            return []
        out: list[str] = []
        for th in self.content_themes:
            if _term_regex(th.name.replace("_", " "), script_boundary=True).search(t) or th.hit(name, lang_hint):
                out.append(th.name)
        for th in self.themes:
            if _term_regex(th.name.replace("_", " "), script_boundary=True).search(t) or \
                    any(rx.search(t) for rx in th.regexes(lang_hint)):
                out.append(th.name)
        return out

    def summary(self) -> dict:
        return {"product": self.code, "status": self.status, "schema_version": self.schema_version,
                "protected": [{"id": r.id, "markets": sorted(r.markets), "never": sorted(r.never),
                               "seeds": {m: len(v) for m, v in (r.raw.get("seeds") or {}).items()
                                         if not str(m).startswith("_") and isinstance(v, list)}}
                              for r in self.rules],
                "themes": [{"name": th.name, "langs": sorted(th.terms), "uac_min": th.uac_min, "asa_min": th.asa_min}
                           for th in self.themes],
                "content_themes": [{"name": th.name, "langs": sorted(th.terms), "case_sensitive": th.case_sensitive,
                                    "compatible_with": sorted(th.compatible), "uac_min_ad_group": th.uac_min_ag}
                                   for th in self.content_themes],
                "forbidden": len(self.forbidden)}


# --------------------------------------------------------------------------------------------- nạp
@dataclass
class LoadResult:
    ok: bool
    core: Optional[ProductCore]
    errors: list[str]
    warnings: list[str]
    path: Path
    sha256: Optional[str]
    status: Optional[str] = None

    @property
    def reason(self) -> str:
        """Câu lý do cho báo cáo SHADOW (rỗng khi ok)."""
        if self.ok:
            return ""
        return f"đặc tính cốt lõi sản phẩm ({self.path.name}) không dùng được: " + "; ".join(self.errors)[:400]


def load(code: str, root: Optional[Path] = None, *, projects: Any = None, portfolio: Any = None) -> LoadResult:
    """Nạp + kiểm products/<MÃ>/…/product_core.json. KHÔNG BAO GIỜ ném (fail-closed: ok=False + lý do)."""
    code = str(code or "").strip().upper()
    path = core_path(code, root)
    try:
        data = path.read_bytes()
    except FileNotFoundError:
        return LoadResult(False, None, [f"thiếu file products/{code}/{'/'.join(CORE_REL)}"], [], path, None)
    except Exception as e:  # noqa: BLE001
        return LoadResult(False, None, [f"không đọc được {path.name}: {type(e).__name__}: {e}"], [], path, None)
    sha = hashlib.sha256(data).hexdigest()
    try:
        raw = json.loads(data.decode("utf-8-sig"))
    except Exception as e:  # noqa: BLE001
        return LoadResult(False, None, [f"{path.name} không phải JSON hợp lệ: {e}"], [], path, sha)
    warns: list[str] = []
    if projects is None:
        projects, perr = load_projects(root)
        if perr:
            return LoadResult(False, None, [perr], [], path, sha)
    if portfolio is None:
        portfolio, pw = load_portfolio(root)
        errs_pf = [w[4:] for w in pw if w.startswith("ERR ")]
        if errs_pf:
            return LoadResult(False, None, errs_pf, [], path, sha)
        warns.extend(pw)
    try:
        errs, w2 = validate(raw, projects, portfolio, code)
    except Exception as e:  # noqa: BLE001
        errs, w2 = [f"kiểm product_core lỗi: {type(e).__name__}: {e}"], []
    warns.extend(w2)
    status = raw.get("status") if isinstance(raw, dict) else None
    if errs:
        return LoadResult(False, None, errs, warns, path, sha, status)
    try:
        core = ProductCore(raw, portfolio, code)
    except Exception as e:  # noqa: BLE001
        return LoadResult(False, None, [f"dựng product_core lỗi: {type(e).__name__}: {e}"], warns, path, sha, status)
    return LoadResult(True, core, [], warns, path, sha, status)


# ------------------------------------------------------------------------- hàm mức module (đúng tên trong SPEC §A)
def match(core: ProductCore, text: str, market: Optional[str] = None) -> list[str]:
    return core.match(text, market)


def theme_hits(core: ProductCore, text: str, lang: Optional[str] = None) -> list[str]:
    return core.theme_hits(text, lang)


def coverage(core: ProductCore, keywords: Iterable[dict], market: str, exclude_key: Any = None) -> dict:
    ex = [exclude_key] if isinstance(exclude_key, (str, int)) else list(exclude_key or [])
    return core.coverage(keywords, market, ex)


def floor(core: ProductCore, text: str, market: Optional[str], **kw: Any) -> Floor:
    return core.floor(text, market, **kw)


# ------------------------------------------------------------------- API v2 mức module (đúng tên trong SPEC v3 §C.1)
def _as_core(core: Any) -> ProductCore:
    if isinstance(core, ProductCore):
        return core
    if isinstance(core, LoadResult) and core.core is not None:
        return core.core
    raise TypeError("cần ProductCore đã nạp (product_core.load(...).core)")


def content_theme(core: Any, name: str) -> Optional[dict]:
    return _as_core(core).content_theme(name)


def theme_terms(core: Any, names: Iterable[str], lang: Optional[str]) -> list[str]:
    return _as_core(core).theme_terms(names, lang)


def theme_hit(text: Any, core: Any, name: str, lang: Optional[str]) -> bool:
    return _as_core(core).theme_hit(text, name, lang)


def foreign_themes(text: Any, core: Any, allowed: Iterable[str], lang: Optional[str]) -> list[str]:
    return _as_core(core).foreign_themes(text, allowed, lang)


def advantage_seeds(core: Any, market: str) -> list[tuple[str, str]]:
    return _as_core(core).advantage_seeds(market)


def theme_of_name(name: Any, core: Any, lang_hint: Optional[str] = None) -> list[str]:
    return _as_core(core).theme_of_name(name, lang_hint)


# --------------------------------------------------------------------------------------------- selftest
def _fixture(root: Path, core: Any, *, portfolio: Any = "default") -> None:
    (root / "config").mkdir(parents=True, exist_ok=True)
    (root / "config" / "projects.json").write_text(json.dumps({"projects": {
        "ZZ": {"name": "Zed", "active": True, "markets": ["M1", "M2"]},
        "YY": {"name": "Why", "active": True, "markets": ["M1"]}}}), encoding="utf-8")
    if portfolio == "default":
        portfolio = {"owner_brand_aliases": {"ZZ": r"zeebrand|\bzee dictionary\b", "YY": r"whybrand"},
                     "sibling_brand_aliases": {"XX": r"xx\s*glyph"},
                     "rival_brand_terms": r"rivalapp|\brivo\b|mojo辞書"}
    if portfolio is not None:
        (root / "config" / "asa_portfolio.json").write_text(json.dumps(portfolio, ensure_ascii=False),
                                                           encoding="utf-8")
    if core is not None:
        p = root.joinpath("products", "ZZ", *CORE_REL)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(core if isinstance(core, str) else json.dumps(core, ensure_ascii=False), encoding="utf-8")


def _good_core() -> dict:
    return {
        "product": "ZZ", "schema_version": 1, "status": "DRAFT", "_sources": ["selftest"],
        "protected_keywords": [
            {"id": "dict-lang-en", "pattern": r"(?<!\w)(?:moonish|moon)(?:[\s\-]+[\w\-]+){0,2}?[\s\-]+dictionary(?!\w)",
             "match": "regex", "markets": ["M1"], "theme": "dictionary",
             "never": ["pause", "negative", "campaign_pause", "adgroup_pause"], "min_enabled_per_market": 1,
             "bid_floor": {"x_cpt28": 1.0, "min_usd": None}, "max_spend_share_cell": 0.35,
             "escalate_cpi_x_kpi": 2.0, "_source": "selftest"},
            {"id": "dict-lang-xx", "pattern": "月語辞書|月語字典", "match": "contains", "markets": ["M1", "M2"],
             "theme": "dictionary", "never": ["negative"], "min_enabled_per_market": 1,
             "bid_floor": {"x_cpt28": None, "min_usd": 0.5}},
            {"id": "exact-one", "pattern": "moon words", "match": "exact", "markets": ["M2"], "theme": None,
             "never": ["pause"], "min_enabled_per_market": 2}],
        "core_themes": [{"name": "dictionary",
                         "terms": {"en": ["dictionary"], "ja": ["辞書", "辞典"], "zh-Hant": ["字典", "辭典"],
                                   "vi": ["từ điển"], "id": ["kamus"]},
                         "uac": {"min_text_assets": {"HEADLINE": 1, "DESCRIPTION": 1}, "per": "campaign"},
                         "asa": {"min_enabled_keywords_per_market": 1}}],
        "forbidden_terms": [{"pattern": r"\bhalal\b|kết hôn|結婚", "scope": ["uac_text", "asa_harvest"],
                             "why": "brand safety: tôn giáo/hôn nhân"},
                            {"pattern": r"\bporn", "scope": ["asa_harvest"], "why": "nội dung người lớn"}]}


def _good_core_v2() -> dict:
    """Bản v2 hợp lệ của _good_core (content theme + seeds) — dùng chung cho selftest các gói khác."""
    c = _good_core()
    c["schema_version"] = 2
    c["protected_keywords"][0]["seeds"] = {"M1": ["moonish dictionary", "moon english dictionary"]}
    c["content_themes"] = [
        {"name": "quiz", "label": "Luyện đề", "terms": {"*": ["quiz"], "vi": ["quiz", "luyện đề"]},
         "compatible_with": ["dictionary"], "number_whitelist": ["Q1", "Q2"],
         "uac": {"min_text_assets_per_ad_group": {"HEADLINE": 1, "DESCRIPTION": 1}}, "season_events": ["mốc giả"],
         "_source": ["selftest"]},
        {"name": "glyph", "label": "Chữ viết", "terms": {"en": ["glyph"], "vi": ["chữ tượng hình"], "ja": ["字形"]},
         "compatible_with": ["dictionary"]},
        {"name": "ai", "label": "Hội thoại AI", "terms": {"*": ["AI"]}, "case_sensitive": True,
         "compatible_with": ["learn"]},
        {"name": "learn", "label": "Học", "terms": {"en": ["learn moonish"], "vi": ["học tiếng trăng"]},
         "compatible_with": ["ai"]}]
    c["content_theme_rules"] = {"exclusive_default": True, "core_terms_allowed_in_content_lines": True}
    return c


def selftest() -> int:
    ok = bad = 0

    def chk(label: str, cond: Any, detail: Any = "") -> None:
        nonlocal ok, bad
        if cond:
            ok += 1
        else:
            bad += 1
            print(f"  FAIL {label}" + (f" — {detail}" if detail != "" else ""))

    def errs_of(mutate: Any, portfolio: Any = "default") -> list[str]:
        c = json.loads(json.dumps(_good_core()))
        mutate(c)
        with tempfile.TemporaryDirectory() as tmp:
            r = Path(tmp)
            _fixture(r, c, portfolio=portfolio)
            res = load("ZZ", r)
            return res.errors

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        # ---- nạp
        _fixture(root, None)
        res = load("ZZ", root)
        chk("thiếu file → ok=False, không ném, lý do nêu đường dẫn", not res.ok and res.core is None
            and "product_core.json" in res.reason, res.errors)
        _fixture(root, "{ hỏng")
        res = load("zz", root)
        chk("JSON hỏng → ok=False + sha có", not res.ok and res.sha256 and "JSON" in res.errors[0], res.errors)
        _fixture(root, json.dumps([1, 2]))
        chk("gốc không phải object → ok=False", not load("ZZ", root).ok)
        _fixture(root, _good_core())
        res = load("ZZ", root)
        chk("file đúng → ok, core có, status DRAFT, cảnh báo DRAFT", res.ok and res.core is not None
            and res.status == "DRAFT" and any("DRAFT" in w for w in res.warnings), (res.errors, res.warnings))
        sha1 = res.sha256
        chk("sha256 = băm byte file", sha1 == hashlib.sha256(core_path("ZZ", root).read_bytes()).hexdigest())
        core = res.core
        chk("core_path dưới products/<MÃ>/product-info/ua-campaign-specs",
            core_path("zz", root).as_posix().endswith("products/ZZ/product-info/ua-campaign-specs/product_core.json"))
        # portfolio hỏng → fail-closed; thiếu → cảnh báo
        _fixture(root, _good_core(), portfolio=None)
        (root / "config" / "asa_portfolio.json").unlink(missing_ok=True)
        r2 = load("ZZ", root)
        chk("thiếu asa_portfolio → vẫn nạp + cảnh báo không trừ được đối thủ",
            r2.ok and any("đối thủ" in w for w in r2.warnings), r2.warnings)
        (root / "config" / "asa_portfolio.json").write_text("{x", encoding="utf-8")
        chk("asa_portfolio hỏng → ok=False", not load("ZZ", root).ok)
        _fixture(root, _good_core())

    # ---- kiểm hợp lệ: mỗi lỗi bắt đúng
    def setp(path: str, val: Any) -> Any:
        def _m(c: dict) -> None:
            obj: Any = c
            keys = path.split(".")
            for k in keys[:-1]:
                obj = obj[int(k)] if k.isdigit() else obj[k]
            last = keys[-1]
            if val is KeyError:
                obj.pop(last, None)
            elif last.isdigit():
                obj[int(last)] = val
            else:
                obj[last] = val
        return _m

    cases = [
        ("product khác mã", setp("product", "YY"), "khác mã"),
        ("schema_version sai (đổi theo SPEC v3 §C.1: 2 nay hợp lệ)", setp("schema_version", 3), "schema_version"),
        ("status lạ", setp("status", "OK"), "status"),
        ("thiếu _sources", setp("_sources", KeyError), "_sources"),
        ("core_themes rỗng", setp("core_themes", []), "core_themes"),
        ("never lạ", setp("protected_keywords.0.never", ["delete"]), "never"),
        ("match lạ", setp("protected_keywords.0.match", "fuzzy"), "match"),
        ("regex hỏng", setp("protected_keywords.0.pattern", "(moon"), "biên dịch"),
        ("thị trường ngoài projects", setp("protected_keywords.0.markets", ["M1", "M9"]), "M9"),
        ("markets rỗng", setp("protected_keywords.0.markets", []), "markets"),
        ("theme không tồn tại", setp("protected_keywords.0.theme", "glyph"), "theme"),
        ("x_cpt28 > 1,5", setp("protected_keywords.0.bid_floor.x_cpt28", 2.0), "x_cpt28"),
        ("min_usd âm", setp("protected_keywords.0.bid_floor.min_usd", -1), "min_usd"),
        ("max_spend_share_cell > 1", setp("protected_keywords.0.max_spend_share_cell", 1.5), "max_spend_share"),
        ("escalate < 1", setp("protected_keywords.0.escalate_cpi_x_kpi", 0.5), "escalate"),
        ("min_enabled âm", setp("protected_keywords.0.min_enabled_per_market", -1), "min_enabled"),
        ("trùng id", setp("protected_keywords.1.id", "dict-lang-en"), "trùng id"),
        ("contains quá rộng nuốt brand chủ", setp("protected_keywords.1.pattern", "dictionary"), "brand chủ"),
        ("thuật ngữ chủ đề là tên đối thủ", setp("core_themes.0.terms.en", ["dictionary", "rivo"]), "đối thủ"),
        ("mã ngôn ngữ sai dạng", setp("core_themes.0.terms.EN_US", ["x"]), "sai dạng"),
        ("min_text_assets > 5", setp("core_themes.0.uac.min_text_assets.HEADLINE", 6), "min_text_assets"),
        ("min_text_assets loại lạ", setp("core_themes.0.uac.min_text_assets.IMAGE", 1), "IMAGE"),
        ("uac.per lạ", setp("core_themes.0.uac.per", "account"), "per"),
        ("asa min âm", setp("core_themes.0.asa.min_enabled_keywords_per_market", -2), "asa.min"),
        ("forbidden scope lạ", setp("forbidden_terms.0.scope", ["email"]), "scope"),
        ("forbidden thiếu why", setp("forbidden_terms.0.why", ""), "why"),
        ("forbidden regex hỏng", setp("forbidden_terms.0.pattern", "[x"), "biên dịch"),
        ("forbidden mâu thuẫn thuật ngữ chủ đề", setp("forbidden_terms.1.pattern", "từ điển"), "mâu thuẫn"),
    ]
    for label, mut, needle in cases:
        e = errs_of(mut)
        chk(f"validate bắt: {label}", any(needle in x for x in e), e)
    chk("validate trên bản tốt: 0 lỗi", errs_of(lambda c: None) == [], errs_of(lambda c: None))
    # phản biện v2: mẫu bảo vệ khớp tên đối thủ / app anh em chỉ CẢNH BÁO (lúc chạy tên đó tự bị trừ trước khi khớp)
    pf_def = {"owner_brand_aliases": {"ZZ": r"zeebrand|\bzee dictionary\b", "YY": r"whybrand"},
              "sibling_brand_aliases": {"XX": r"xx\s*glyph"}, "rival_brand_terms": r"rivalapp|\brivo\b|mojo辞書"}
    for lbl, pat, mi in (("đối thủ", r"rivalapp|moonish dictionary", 0), ("app anh em", "glyph", 1)):
        c_w = json.loads(json.dumps(_good_core()))
        c_w["protected_keywords"][mi]["pattern"] = pat
        e_w, w_w = validate(c_w, {"ZZ": {"markets": ["M1", "M2"]}, "YY": {}}, pf_def, "ZZ")
        chk(f"mẫu khớp tên {lbl} → cảnh báo, KHÔNG lỗi (lúc chạy tự trừ)",
            not any(lbl in x for x in e_w) and any(lbl in x for x in w_w), (e_w, w_w))
    c_rt = ProductCore(json.loads(json.dumps(dict(_good_core(), protected_keywords=[dict(
        _good_core()["protected_keywords"][0], pattern=r"rivalapp|moonish dictionary")]))), pf_def, "ZZ")
    chk("lúc chạy keyword mang tên đối thủ không được bảo vệ dù mẫu khớp",
        not c_rt.rules_for("rivalapp dictionary", "M1") and c_rt.rules_for("moonish dictionary", "M1"))
    # phản biện v2: brand CHÍNH khai ở sibling_brand_aliases (tên chứa brand của mã khác) không bị coi là app anh em
    pf_sib = {"owner_brand_aliases": {"QQ": r"\bstarlex\b"}, "sibling_brand_aliases": {"WW": r"starlex\s*pro"},
              "rival_brand_terms": r"rivalapp"}
    bf_b = BrandFilter.from_portfolio(pf_sib, "WW")
    bf_a = BrandFilter.from_portfolio(pf_sib, "QQ")
    chk("brand chính ở sibling_brand_aliases → owner; chữ chỉ có brand chính không trúng app anh em",
        bf_b.owner is not None and bf_b.hit(norm("starlex pro luyện chữ")) == ""
        and bf_b.hit(norm("starlex dictionary")) != "" and bf_b.hit(norm("rivalapp pro")) == "đối thủ",
        (bf_b.hit(norm("starlex pro luyện chữ")), bf_b.hit(norm("starlex dictionary"))))
    chk("sản phẩm kia vẫn thấy brand chứa tên mình là app anh em",
        bf_a.hit(norm("starlex pro")) != "" and bf_a.hit(norm("starlex dictionary")) == "",
        (bf_a.hit(norm("starlex pro")), bf_a.hit(norm("starlex dictionary"))))
    e, w = validate(_good_core(), {"ZZ": {"markets": ["M1", "M2"]}}, {}, "ZZ")
    chk("validate nhận khối projects trần + portfolio rỗng", e == [], e)
    e, w = validate(_good_core(), {"projects": {}}, {}, "ZZ")
    chk("mã chưa khai trong projects → lỗi", any("chưa khai" in x for x in e), e)
    e, w = validate({**_good_core(), "protected_keywords": [], "foo": 1}, {"ZZ": {}}, {}, "ZZ")
    chk("protected rỗng = cảnh báo (không lỗi) + khoá lạ cảnh báo",
        e == [] and any("rỗng" in x for x in w) and any("'foo'" in x for x in w), (e, w))
    e, _ = validate({**_good_core(), "status": "FINAL"}, {"ZZ": {}}, {}, "ZZ")
    chk("project không khai markets → không ép tập thị trường", e == [], e)

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _fixture(root, _good_core())
        core = load("ZZ", root).core
        assert core is not None
        # ---- match
        chk("match: biến thể chính ở M1", core.match("moonish dictionary", "M1") == ["dict-lang-en"])
        chk("match: biến thể có từ chen giữa", core.match("Moon English Dictionary", "M1") == ["dict-lang-en"])
        chk("match: chữ toàn khổ (NFKC) + hoa thường", core.match("ＭＯＯＮＩＳＨ　ＤＩＣＴＩＯＮＡＲＹ", "M1") == ["dict-lang-en"])
        chk("match: thị trường không khai → không bảo vệ", core.match("moonish dictionary", "M2") == [])
        chk("match: market=None → mọi thị trường đã khai", core.match("moonish dictionary") == ["dict-lang-en"])
        chk("match: tên đối thủ + mẫu → TỰ TRỪ", core.match("rivalapp moonish dictionary", "M1") == []
            and core.excluded("rivalapp moonish dictionary") == "đối thủ")
        chk("match: app anh em (brand chủ của mã khác) → tự trừ", core.match("whybrand moonish dictionary", "M1") == [])
        chk("match: sibling regex có \\s* → tự trừ", core.match("xx glyph moon dictionary", "M1") == [])
        chk("match: contains (chữ Hán) ở M2", core.match("月語辞書 アプリ", "M2") == ["dict-lang-xx"])
        chk("match: đối thủ chữ Hán bị trừ", core.match("mojo辞書 月語辞書", "M2") == [])
        chk("match: exact chỉ khớp nguyên chữ", core.match("moon words", "M2") == ["exact-one"]
            and core.match("moon words app", "M2") == [])
        chk("match: chữ không liên quan → rỗng", core.match("learn glyph", "M1") == [])
        chk("blocks: negative bị cấm cho keyword bảo vệ", core.blocks("moonish dictionary", "M1", "negative")
            == ["dict-lang-en"] and core.blocks("月語辞書", "M2", "pause") == [])
        chk("wrapper mức module match()", match(core, "moonish dictionary", "M1") == ["dict-lang-en"])
        # ---- chủ đề
        chk("theme_hits en ranh giới từ", core.theme_hits("Best dictionary app", "en") == ["dictionary"]
            and core.theme_hits("dictionaryx", "en") == [])
        chk("theme_hits ja chuỗi con", core.theme_hits("無料の月語辞書", "ja") == ["dictionary"])
        chk("theme_hits zh → khớp zh-Hant theo gốc", core.theme_hits("月文字典", "zh") == ["dictionary"]
            and core.theme_hits("月文字典", "zh-TW") == ["dictionary"])
        chk("theme_hits ngôn ngữ chưa khai → dùng mọi ngôn ngữ", core.theme_hits("kamus bulan", "ms") == ["dictionary"])
        chk("theme_hits vi có dấu + ranh giới", core.theme_hits("Từ điển tiếng Trăng", "vi") == ["dictionary"])
        chk("theme_hits đúng ngôn ngữ thì không lấy thuật ngữ ngôn ngữ khác",
            core.theme_hits("dictionary", "vi") == [])
        chk("wrapper theme_hits()", theme_hits(core, "kamus", "id") == ["dictionary"])
        chk("keyword_theme_hits trừ đối thủ", core.keyword_theme_hits("rivalapp dictionary") == []
            and core.keyword_theme_hits("kamus bulan") == ["dictionary"])
        # ---- độ phủ keyword
        kws = [{"key": "K1", "text": "moonish dictionary", "market": "M1"},
               {"key": "K2", "text": "moon english dictionary", "market": "M1"},
               {"key": "K3", "text": "moonish dictionary", "market": "M1", "enabled": False},
               {"key": "K4", "text": "moonish dictionary", "market": "M2"},
               {"key": "K5", "text": "rivalapp moonish dictionary", "market": "M1"}]
        cov = core.coverage(kws, "M1")
        chk("coverage: đếm keyword bật đúng thị trường, trừ đối thủ",
            cov["rules"].get("dict-lang-en") == 2 and cov["themes"]["dictionary"] == 2, cov)
        chk("coverage wrapper exclude_key đơn", coverage(core, kws, "m1", "K1")["rules"]["dict-lang-en"] == 1)
        chk("removal: gỡ 1/2 → hợp lệ", core.removal_violations(kws, "M1", ["K1"]) == [])
        v = core.removal_violations(kws, "M1", ["K1", "K2"])
        chk("removal: gỡ cả 2 → vi phạm keyword + chủ đề",
            {x["kind"] for x in v} == {"keyword", "theme"} and all(x["after"] == 0 for x in v), v)
        chk("removal: gỡ keyword đang tắt/đối thủ → không vi phạm", core.removal_violations(kws, "M1", ["K3", "K5"]) == [])
        own = [{"key": "K1", "text": "moonish dictionary", "market": "M1"},
               {"key": "KB", "text": "zeebrand moonish dictionary", "market": "M1"}]
        chk("coverage: keyword mang brand chủ KHÔNG tính độ phủ (chỉ đếm keyword chung)",
            core.coverage(own, "M1")["rules"]["dict-lang-en"] == 1 and core.coverage(own, "M1")["themes"]["dictionary"]
            == 1 and core.match("zeebrand moonish dictionary", "M1") == ["dict-lang-en"], core.coverage(own, "M1"))
        vo = core.removal_violations(own, "M1", ["K1"])
        chk("removal: keyword brand chủ đang bật không cứu được việc gỡ keyword chung cuối cùng → vi phạm",
            {x["kind"] for x in vo} == {"keyword", "theme"}, vo)
        v2 = core.removal_violations([{"key": "A", "text": "moon words", "market": "M2"}], "M2", ["A"])
        chk("removal: độ phủ trước đã < min, gỡ nốt → vẫn vi phạm (làm tệ hơn)",
            any(x["id"] == "exact-one" and x["before"] == 1 for x in v2), v2)
        chk("removal: không đụng độ phủ (đã 0) → không vi phạm",
            core.removal_violations([{"key": "B", "text": "learn", "market": "M2"}], "M2", ["B"]) == [])
        # ---- sàn bid
        f = core.floor("moonish dictionary", "M1", cpt28=0.45, mem_floor=0.1, hard_cap=1.0)
        chk("floor: max(memory, x_cpt28×CPT28)", f.value == 0.45 and f.source == "core" and not f.unfundable, f)
        f = core.floor("moonish dictionary", "M1", cpt28=0.45, mem_floor=0.1, hard_cap=0.23)
        chk("floor: sàn cốt lõi > trần cứng → kẹp trần + unfundable", f.value == 0.23 and f.unfundable
            and f.core_floor == 0.45, f)
        f = core.floor("moonish dictionary", "M1", cpt28=0.2, mem_floor=0.3, hard_cap=1.0)
        chk("floor: memory cao hơn → nguồn memory", f.value == 0.3 and f.source == "memory", f)
        f = core.floor("learn glyph", "M1", cpt28=0.45, mem_floor=0.12, hard_cap=1.0)
        chk("floor: keyword thường → chỉ sàn memory", f.value == 0.12 and f.core_floor is None and f.rule_ids == [], f)
        f = core.floor("月語辞書", "M2", cpt28=None, mem_floor=None, hard_cap=None)
        chk("floor: min_usd khi không có CPT28", f.value == 0.5 and f.source == "core", f)
        f = core.floor("learn", "M1")
        chk("floor: không có gì → None", f.value is None and f.source == "none", f)
        chk("wrapper floor()", floor(core, "moonish dictionary", "M1", cpt28=0.4).value == 0.4)
        chk("floor: CPT28 hỏng (NaN/âm) không làm sàn", core.floor("moonish dictionary", "M1",
                                                                  cpt28=float("nan")).value is None)
        # ---- leo thang
        chk("escalation: CPI > 2×KPI + tỷ trọng chi > trần",
            core.escalation("moonish dictionary", "M1", cpi=0.74, kpi=0.23, spend_share_cell=0.5)
            == ["CORE_SPEND_SHARE", "CORE_CPI_ESCALATE"])
        chk("escalation: trong ngưỡng → rỗng",
            core.escalation("moonish dictionary", "M1", cpi=0.3, kpi=0.23, spend_share_cell=0.2) == [])
        # ---- chữ quảng cáo
        heads = [("HEADLINE", "Từ điển tiếng Trăng"), ("HEADLINE", "Học chữ mỗi ngày"),
                 ("DESCRIPTION", "Tra từ điển offline nhanh"), ("DESCRIPTION", "300.000 từ vựng")]
        cov = core.text_coverage(heads, "vi")
        chk("text_coverage đếm theo loại", cov["dictionary"] == {"HEADLINE": 1, "DESCRIPTION": 1}, cov)
        chk("text_gaps: đủ → rỗng", core.text_gaps(heads, "vi") == [])
        gaps = core.text_gaps(heads[1:2] + heads[3:], "vi")
        chk("text_gaps: thiếu cả hai loại", {g["field"] for g in gaps} == {"HEADLINE", "DESCRIPTION"}, gaps)
        chk("removable_text: dòng mang chủ đề duy nhất → KHÔNG gỡ", core.removable_text(heads, 0, "vi") is False)
        chk("removable_text: dòng thường → gỡ được", core.removable_text(heads, 1, "vi") is True)
        after = [heads[0], ("HEADLINE", "Từ điển Trăng Việt"), heads[2], heads[3]]
        chk("text_swap: thay dòng thường bằng dòng chủ đề → hợp lệ", core.text_swap_check(heads, after, "vi") == [])
        after = [("HEADLINE", "Học tiếng Trăng"), heads[1], heads[2], heads[3]]
        r = core.text_swap_check(heads, after, "vi")
        chk("text_swap: thay mất dòng chủ đề duy nhất → chặn", r and "HEADLINE" in r[0], r)
        after = [heads[0], ("HEADLINE", "Học xong rồi kết hôn"), heads[2], heads[3]]
        r = core.text_swap_check(heads, after, "vi")
        chk("text_swap: dòng mới trúng chữ cấm → chặn", any("chữ cấm" in x for x in r), r)
        thin = [("HEADLINE", "Học chữ"), ("DESCRIPTION", "300.000 từ vựng")]
        chk("text_swap: trước đã thiếu, lượt thay KHÔNG thêm chủ đề → chặn",
            core.text_swap_check(thin, [("HEADLINE", "Học ngữ pháp"), thin[1]], "vi") != [])
        c2 = ProductCore({**_good_core(), "core_themes": [{**_good_core()["core_themes"][0],
                                                           "uac": {"min_text_assets": {"HEADLINE": 2}}}]}, {}, "ZZ")
        chk("text_swap: tăng độ phủ dù chưa đủ min → hợp lệ (đi dần về phía đủ)",
            c2.text_swap_check(thin, [("HEADLINE", "Từ điển Trăng"), thin[1]], "vi") == [])
        chk("forbidden_hits theo phạm vi", core.forbidden_hits("halal food", "asa_harvest")
            and core.forbidden_hits("porn", "uac_text") == [] and core.forbidden_hits("porn site", "asa_harvest"))
        chk("summary() có đủ mục", core.summary()["protected"][0]["id"] == "dict-lang-en"
            and core.summary()["forbidden"] == 2)

    # ---- v2 (SPEC v3 §C.1): content theme, seeds, case_sensitive
    def errs_v2(mutate: Any) -> list[str]:
        c = json.loads(json.dumps(_good_core_v2()))
        mutate(c)
        with tempfile.TemporaryDirectory() as tmp:
            r = Path(tmp)
            _fixture(r, c)
            return load("ZZ", r).errors

    chk("v2: bản v2 tốt → 0 lỗi", errs_v2(lambda c: None) == [], errs_v2(lambda c: None))
    chk("v1 (không content_themes) vẫn hợp lệ", errs_of(lambda c: None) == [] and SCHEMA_VERSIONS == (1, 2))
    v2_cases = [
        ("content_themes ở schema_version 1", setp("schema_version", 1), "schema_version 2"),
        ("seeds ở schema_version 1",
         lambda c: (c.pop("content_themes"), c.pop("content_theme_rules"), c.__setitem__("schema_version", 1)),
         "seeds"),
        ("tên content theme sai dạng", setp("content_themes.0.name", "Quiz!"), "^[a-z]"),
        ("tên content theme trùng chủ đề cốt lõi", setp("content_themes.1.name", "dictionary"), "trùng"),
        ("tên content theme trùng nhau", setp("content_themes.1.name", "quiz"), "trùng"),
        ("chủ đề cốt lõi sai dạng ở v2", setp("core_themes.0.name", "Dictionary"), "^[a-z]"),
        ("mã ngôn ngữ sai dạng", setp("content_themes.0.terms.VI_vn", ["x"]), "sai dạng"),
        ("terms rỗng", setp("content_themes.1.terms", {}), "terms"),
        ("case_sensitive không phải bool", setp("content_themes.2.case_sensitive", "yes"), "case_sensitive"),
        ("compatible_with tên chưa khai", setp("content_themes.0.compatible_with", ["nope"]), "chưa khai"),
        ("thuật ngữ trùng chủ đề khác (không tương thích hai chiều)", setp("content_themes.1.terms.en", ["quiz"]),
         "trùng giữa"),
        ("thuật ngữ trùng chủ đề cốt lõi", setp("content_themes.1.terms.vi", ["từ điển"]), "cốt lõi"),
        ("thuật ngữ trúng tên đối thủ", setp("content_themes.0.terms.vi", ["rivo"]), "đối thủ"),
        ("thuật ngữ trúng chữ cấm", setp("content_themes.0.terms.vi", ["kết hôn"]), "chữ cấm"),
        ("min_text_assets_per_ad_group > 5", setp("content_themes.0.uac.min_text_assets_per_ad_group.HEADLINE", 6),
         "min_text_assets_per_ad_group"),
        ("seed không khớp pattern", setp("protected_keywords.0.seeds", {"M1": ["moon words"]}), "không khớp"),
        ("seed ngoài thị trường của luật", setp("protected_keywords.0.seeds", {"M2": ["moonish dictionary"]}),
         "ngoài `markets`"),
        ("seed trúng tên đối thủ", setp("protected_keywords.0.seeds", {"M1": ["rivalapp moonish dictionary"]}),
         "đối thủ"),
        ("seed trúng brand chủ", setp("protected_keywords.0.seeds", {"M1": ["zeebrand moonish dictionary"]}),
         "brand chủ"),
        ("content_theme_rules sai kiểu", setp("content_theme_rules.exclusive_default", "x"), "content_theme_rules"),
    ]
    for label, mut, needle in v2_cases:
        e = errs_v2(mut)
        chk(f"validate v2 bắt: {label}", any(needle in x for x in e), e)

    def two_way(c: dict) -> None:
        c["content_themes"][1]["terms"]["en"] = ["glyph", "quiz"]
        c["content_themes"][0]["compatible_with"] = ["dictionary", "glyph"]
        c["content_themes"][1]["compatible_with"] = ["dictionary", "quiz"]
    chk("v2: thuật ngữ trùng nhưng compatible_with hai chiều → hợp lệ", errs_v2(two_way) == [], errs_v2(two_way))
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _fixture(root, _good_core_v2())
        res2 = load("ZZ", root)
        c2v = res2.core
        chk("v2 nạp: content theme tách khỏi chủ đề cốt lõi",
            res2.ok and c2v is not None and [t.name for t in c2v.themes] == ["dictionary"]
            and [t.name for t in c2v.content_themes] == ["quiz", "glyph", "ai", "learn"], res2.errors)
        assert c2v is not None
        chk("case_sensitive AI: 'AI Kaiwa' trúng, 'Ai cũng học' không trúng",
            theme_hit("AI Kaiwa", c2v, "ai", "ja") and not theme_hit("Ai cũng học được", c2v, "ai", "vi")
            and not theme_hit("ai cũng học", c2v, "ai", "vi"))
        chk("content theme: thuật ngữ Latin sát chữ viết liền vẫn trúng ('AIと会話', 'QUIZ対策')",
            theme_hit("AIと会話", c2v, "ai", "ja") and theme_hit("QUIZ対策アプリ", c2v, "quiz", "ja")
            and not theme_hit("quizzes", c2v, "quiz", "en"))
        chk("foreign_themes: dòng quiz có 'glyph' khi không compatible_with → vi phạm",
            foreign_themes("Quiz with glyph practice", c2v, {"quiz"}, "en") == ["glyph"])
        chk("foreign_themes: chủ đề cốt lõi luôn được phép; compatible_with mở chủ đề tương thích",
            foreign_themes("Quiz dictionary offline", c2v, {"quiz"}, "en") == []
            and foreign_themes("AI giúp học tiếng trăng", c2v, {"ai"}, "vi") == []
            and foreign_themes("AI quiz", c2v, {"learn"}, "en") == ["quiz"])
        chk("structure R5: tương thích hai chiều — ad group K = chủ đề cốt lõi 'dictionary' nhận quiz / glyph (hai chủ đề "
            "khai tương thích với dictionary); AI không khai → vẫn ngoại",
            foreign_themes("Quiz dictionary offline", c2v, {"dictionary"}, "en") == []
            and foreign_themes("Glyph lookup", c2v, {"dictionary"}, "en") == []
            and foreign_themes("AI chat dictionary", c2v, {"dictionary"}, "en") == ["ai"]
            and c2v.compatible({"dictionary"}) == {"dictionary", "quiz", "glyph"})
        c_nx = ProductCore({**_good_core_v2(), "content_theme_rules": {"exclusive_default": False}}, {}, "ZZ")
        chk("foreign_themes: exclusive_default false → không chủ đề nào độc quyền",
            c_nx.foreign_themes("Quiz with glyph", {"quiz"}, "en") == [])
        chk("theme_terms: ngôn ngữ trước, '*' sau, bỏ trùng",
            theme_terms(c2v, ["quiz"], "vi") == ["quiz", "luyện đề"] and theme_terms(c2v, ["quiz"], "en") == ["quiz"]
            and theme_terms(c2v, ["glyph"], "fr") == [] and theme_terms(c2v, ["glyph", "quiz"], "en")
            == ["glyph", "quiz"] and theme_terms(c2v, ["dictionary"], "vi") == ["từ điển"]
            and theme_terms(c2v, ["không có"], "vi") == [])
        chk("content_theme trả khai báo gốc; chủ đề cốt lõi → None",
            content_theme(c2v, "quiz")["number_whitelist"] == ["Q1", "Q2"] and content_theme(c2v, "dictionary") is None
            and c2v._content["quiz"].uac_min_ag == {"HEADLINE": 1, "DESCRIPTION": 1})
        chk("advantage_seeds theo thị trường",
            advantage_seeds(c2v, "m1") == [("dict-lang-en", "moonish dictionary"),
                                           ("dict-lang-en", "moon english dictionary")]
            and advantage_seeds(c2v, "M2") == [])
        chk("theme_of_name: tên máy tạo, tên người đặt, chủ đề cốt lõi",
            theme_of_name("quiz_vi_ap1a2b3c4d", c2v) == ["quiz"] and theme_of_name("AI Learn - M1", c2v)
            == ["ai", "learn"] and theme_of_name("Moon Dictionary EN", c2v, "en") == ["dictionary"]
            and theme_of_name("Tài liệu chung", c2v, "vi") == [], theme_of_name("AI Learn - M1", c2v))
        chk("chủ đề cốt lõi giữ nguyên hành vi v1 trên bản v2",
            c2v.theme_hits("Best dictionary app", "en") == ["dictionary"] and c2v.text_gaps(
                [("HEADLINE", "Quiz mỗi ngày")], "vi") != [])
        chk("summary() có content_themes + seeds", c2v.summary()["content_themes"][2]["case_sensitive"] is True
            and c2v.summary()["protected"][0]["seeds"] == {"M1": 2})
        try:
            theme_terms({"content_themes": []}, ["quiz"], "vi")
            chk("API v2 từ chối dict thô (cần ProductCore đã nạp)", False)
        except TypeError:
            chk("API v2 từ chối dict thô (cần ProductCore đã nạp)", True)

    # ---- tiện ích
    brand_rx = r"zeeb(?!\s*glyph)|\bzee\b|hey\s*moon|exam\s*plus|n[1-5]"
    chk("regex_samples: bỏ \\b, \\s*, nhánh regex phức tạp",
        regex_samples(brand_rx) == ["zeeb", "zee", "hey moon", "exam plus"], regex_samples(brand_rx))
    chk("_split_alts tôn trọng ngoặc + lớp ký tự", _split_alts(r"a(b|c)|[|]d|e\|f") == ["a(b|c)", "[|]d", r"e\|f"])
    chk("norm gộp khoảng trắng + gạch dưới", norm("  Moonish_Dictionary \t App ") == "moonish dictionary app")
    print(f"product_core selftest: {ok}/{ok + bad} ĐẠT" if not bad else f"product_core selftest: {ok}/{ok + bad} — ĐỎ")
    return 0 if not bad else 1


def main(argv: Optional[list[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Đặc tính cốt lõi sản phẩm (product_core) — nạp/kiểm")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--product", "-P")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not a.product:
        ap.error("cần --product <MÃ> hoặc --selftest")
    res = load(a.product)
    print(f"{res.path} — {'DÙNG ĐƯỢC' if res.ok else 'KHÔNG DÙNG ĐƯỢC'} (status {res.status}, sha {str(res.sha256)[:12]})")
    for e in res.errors:
        print(f"  [LỖI] {e}")
    for w in res.warnings:
        print(f"  [cảnh báo] {w}")
    if res.core:
        print(json.dumps(res.core.summary(), ensure_ascii=False, indent=2))
    return 0 if res.ok else 1


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:  # noqa: BLE001
                pass
    sys.exit(main())
