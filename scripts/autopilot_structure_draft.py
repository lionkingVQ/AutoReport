#!/usr/bin/env python3
"""Dựng NHÁP khai báo cấu trúc camp cho UAC + ASA Autopilot của một sản phẩm — chỉ ghi DRAFT, không bao giờ sửa control.

Vì sao có script này (SPEC Autopilot v3 §C.6): engine v3 đọc khai báo cấu trúc (ô thematic, key content + ngôn ngữ của
từng ad group UAC, `ignore` / `unmanaged_assign`, loại camp ASA, khuôn 5 nhóm × thị trường, key content của sản phẩm,
hạt keyword lợi thế). Khai tay từ đầu thì chậm và dễ sai; script này dựng bản nháp TỪ DỮ LIỆU THẬT của chính sản phẩm,
mỗi mục ghi nguồn (file + số đếm), mỗi số kinh doanh (KPI, ngân sách, thị trường mở) mang `_todo` cho người chốt.

Đầu vào (chỉ file mang mã của chính sản phẩm — KHÔNG MƯỢN):
  - UAC: adgroup network daily, campaign settings, asset content, ad strength, và preset `ad_groups` /
    `ad_group_ad_media` khi đã kéo (Raw Data/UA/Paid Ads/Google Ads/);
  - ASA: campaign / adgroup / keyword daily (Raw Data/UA/Paid Ads/Cleaned/), change history (…/ASA/);
  - control UAC + ASA hiện có, product_core.json, config/asa_portfolio.json, config/seasonal_calendar.json;
  - config/content_theme_seeds.json: hạt thuật ngữ chủ đề theo taxonomy × ngôn ngữ (không mã sản phẩm), cùng khuôn
    config/product_core_seeds.json (lấy `language_names` từ đó).

Thuật toán:
  - key content của ad group suy từ tên (+ chữ của từng ad khi có preset `ad_group_ad_media`);
  - ngôn ngữ chữ: chữ viết của dòng chữ đang bật; camp nhiều ngôn ngữ → theo tiền tố tên ad group;
  - loại camp ASA theo tỉ trọng chi keyword: brand chủ / đối thủ / cốt lõi / còn lại; ≥ 60% một loại → loại đó; hai
    loại cùng ≥ 25% → `mixed`; ad group search match (không keyword tường minh) có chi → DISCOVERY;
  - seeds = keyword có chi + install trong 90 ngày khớp `pattern` của luật bảo vệ;
  - thuật ngữ chủ đề chỉ vào `terms` khi có bằng chứng (tên ad group, chữ asset, keyword); còn lại `_unverified_terms`.

Đầu ra `--write`: products/<MÃ>/product-info/ua-campaign-specs/structure_draft.json (DRAFT). `--diff` in khác biệt
so với control + product_core hiện tại.

    python scripts/autopilot_structure_draft.py --product <MÃ>                  # tóm tắt, không ghi
    python scripts/autopilot_structure_draft.py --product <MÃ> --network uac    # chỉ UAC (asa | both)
    python scripts/autopilot_structure_draft.py --product <MÃ> --json           # in nguyên bản nháp
    python scripts/autopilot_structure_draft.py --product <MÃ> --diff           # so với control hiện tại
    python scripts/autopilot_structure_draft.py --product <MÃ> --write          # ghi structure_draft.json
    python scripts/autopilot_structure_draft.py --selftest                      # sản phẩm giả ZZ, thư mục tạm
"""
from __future__ import annotations

import argparse
import calendar
import csv
import json
import re
import sys
import tempfile
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Iterable, Optional

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from autopilot_core import product_core as PC  # noqa: E402

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass

SEEDS_REL = ("config", "content_theme_seeds.json")
CORE_SEEDS_REL = ("config", "product_core_seeds.json")
PORTFOLIO_REL = ("config", "asa_portfolio.json")
CALENDAR_REL = ("config", "seasonal_calendar.json")
SPECS_SUB = "ua-campaign-specs"
DRAFT_NAME = "structure_draft.json"
UAC_CONTROL = "google_uac_control.json"
ASA_CONTROL = "asa_autopilot_control.json"
CORE_NAME = "product_core.json"
GADS_SUB = ("UA", "Paid Ads", "Google Ads")
CLEANED_SUB = ("UA", "Paid Ads", "Cleaned")
ASA_SUB = ("UA", "Paid Ads", "ASA")
ASA_TYPES = ("BRAND", "COMPETITOR", "CATEGORY", "ADVANTAGE", "DISCOVERY")
STORE_PLATFORM = {"GOOGLE_APP_STORE": "android", "APPLE_APP_STORE": "ios"}
# nhãn loại camp suy từ tên (cột loai_campaign do asa_pull gắn theo config/paid_ads_engines.json) → loại khai v2
NAME_LABEL_TYPE = {"brand": "BRAND", "competitor": "COMPETITOR", "discovery": "DISCOVERY", "category": "CATEGORY",
                   "generic": "CATEGORY", "advantage": "ADVANTAGE"}
TODO_BUSINESS = "NGƯỜI CHỐT — quyết định kinh doanh, nháp không có hiệu lực tới khi người chuyển vào control"

_KANA = re.compile(r"[぀-ヿ]")
_HAN = re.compile(r"[㐀-鿿豈-﫿]")
_HANGUL = re.compile(r"[ᄀ-ᇿ가-힯]")
_THAI = re.compile(r"[฀-๿]")
_VI = re.compile(r"[ăâđêôơưàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ]", re.IGNORECASE)
_LATIN = re.compile(r"[A-Za-z]")
_DAY = r"(\d{4}-\d{2}-\d{2})"


class DraftError(RuntimeError):
    """Thiếu khai báo bắt buộc — báo rõ, không lùi về sản phẩm khác."""


# ------------------------------------------------------------------------------------------------ đường dẫn
@dataclass
class Ctx:
    code: str
    root: Path                 # gốc repo (config/)
    spec: dict                 # khối của sản phẩm trong config/projects.json
    gads_dir: Path
    cleaned_dir: Path
    asa_dir: Path
    specs_dir: Path
    today: date
    sources: dict = field(default_factory=dict)
    gaps: list = field(default_factory=list)

    def rel(self, p: Path) -> str:
        try:
            return Path(p).resolve().relative_to(Path(self.root).resolve()).as_posix()
        except ValueError:
            return Path(p).as_posix()

    def src(self, key: str, paths: Iterable[Path], n: int) -> None:
        ps = sorted({self.rel(p) for p in paths})
        if ps:
            self.sources[key] = f"{', '.join(ps)} ({n} dòng)"


def ctx_live(code: str, today: date) -> Ctx:
    """Đường dẫn qua scripts/product.py, định danh qua scripts/registry.py. Mã chưa khai → DraftError."""
    import product  # noqa: WPS433
    import registry  # noqa: WPS433
    try:
        spec = registry.project(code)
        raw = product.raw_dir("UA", code=code)
        specs = product.product_info_dir(SPECS_SUB, code=code)
    except Exception as e:  # noqa: BLE001 — thiếu khai báo: báo rõ, không lùi về sản phẩm khác
        raise DraftError(f"mã '{code}': {e}") from e
    base = Path(raw).parent
    return Ctx(code=code, root=Path(registry.repo_root()), spec=dict(spec), gads_dir=base.joinpath(*GADS_SUB),
               cleaned_dir=base.joinpath(*CLEANED_SUB), asa_dir=base.joinpath(*ASA_SUB), specs_dir=Path(specs),
               today=today)


def ctx_at(root: Path, code: str, today: date) -> Ctx:
    """Cây products/<MÃ>/… dưới một gốc cho trước (selftest: gốc tạm)."""
    root = Path(root)
    try:
        projects = _read_json(root / "config" / "projects.json")
    except FileNotFoundError as e:
        raise DraftError("thiếu config/projects.json") from e
    spec = (projects.get("projects") or {}).get(code)
    if not isinstance(spec, dict):
        raise DraftError(f"mã '{code}' chưa khai trong config/projects.json")
    import product  # noqa: WPS433 — tên thư mục vùng dữ liệu lấy từ một nguồn, không gõ cứng
    proot = root / product.PRODUCTS_DIR / code
    base = proot / product.AREAS["raw"]
    return Ctx(code=code, root=root, spec=dict(spec), gads_dir=base.joinpath(*GADS_SUB),
               cleaned_dir=base.joinpath(*CLEANED_SUB), asa_dir=base.joinpath(*ASA_SUB),
               specs_dir=proot / product.AREAS["product_info"] / SPECS_SUB, today=today)


# ------------------------------------------------------------------------------------------------ tiện ích
def _read_json(path: Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def _read_opt(path: Path) -> Optional[dict]:
    try:
        v = _read_json(path)
        return v if isinstance(v, dict) else None
    except FileNotFoundError:
        return None


def _f(v: Any) -> float:
    try:
        x = float(str(v).strip() or 0)
        return x if x == x else 0.0
    except ValueError:
        return 0.0


def _g(r: dict, *keys: str) -> str:
    for k in keys:
        v = r.get(k)
        if v not in (None, ""):
            return str(v)
    return ""


def _rows(p: Path) -> list[dict]:
    with Path(p).open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def _snapshots(d: Path, prefix: str, code: str, today: date) -> dict[str, tuple[str, Path]]:
    """Ảnh chụp mới nhất ≤ hôm nay theo tài khoản: <prefix>_<tài khoản>_<MÃ>_<ngày>.csv."""
    rx = re.compile(rf"^{re.escape(prefix)}_([0-9A-Za-z]+)_{re.escape(code)}_{_DAY}\.csv$")
    out: dict[str, tuple[str, Path]] = {}
    for p in sorted(d.glob(f"{prefix}_*_{code}_*.csv")) if d.is_dir() else []:
        m = rx.match(p.name)
        if not m or m.group(2) > today.isoformat():
            continue
        if m.group(1) not in out or m.group(2) > out[m.group(1)][0]:
            out[m.group(1)] = (m.group(2), p)
    return out


def _ranges(d: Path, rx: re.Pattern, glob: str, horizon: str) -> list[tuple[str, str, Path, str]]:
    """File dạng …_<đầu>_<cuối>.csv, sắp theo (cuối, đầu) tăng — file kết thúc muộn hơn ghi đè khi khử trùng."""
    out = []
    for p in sorted(d.glob(glob)) if d.is_dir() else []:
        m = rx.match(p.name)
        if not m:
            continue
        acct, start, end = (m.group(1), m.group(2), m.group(3)) if m.re.groups == 3 else ("", m.group(1), m.group(2))
        if end >= horizon:
            out.append((end, start, p, acct))
    return sorted(out)


def _norm(text: Any) -> str:
    return PC.norm(text)


def _round(x: float, nd: int = 2) -> float:
    return round(float(x), nd)


# ------------------------------------------------------------------------------------------------ ngôn ngữ chữ
def detect_lang(text: str, market: str, cfg: dict) -> str:
    """Ngôn ngữ một dòng chữ theo chữ viết (khuôn content_theme_seeds.json → lang_detect)."""
    t = str(text or "")
    if _KANA.search(t):
        return "ja"
    if _HANGUL.search(t):
        return "ko"
    if _THAI.search(t):
        return "th"
    if _HAN.search(t):
        return "zh-Hant" if str(market or "").upper() in set(cfg.get("zh_hant_markets") or []) else "zh-Hans"
    if _VI.search(t):
        return "vi"
    words = set(re.findall(r"[a-z]+", t.casefold()))
    if words & {w.casefold() for w in cfg.get("id_words") or []}:
        return "id"
    if _LATIN.search(t):
        return "en"
    return ""


def name_prefix_lang(name: str, prefixes: dict) -> tuple[Optional[str], Optional[str]]:
    head = str(name or "").split(" - ")[0].strip() if " - " in str(name or "") else ""
    if head and head.upper() in {k.upper() for k in prefixes}:
        k = next(k for k in prefixes if k.upper() == head.upper())
        return prefixes[k], head
    return None, None


# ------------------------------------------------------------------------------------------------ chủ đề
@dataclass
class Theme:
    name: str
    label: str
    terms: dict                       # {lang: [term]}
    case_sensitive: bool = False
    compatible: list = field(default_factory=list)
    number_whitelist: Optional[list] = None
    name_hints: dict = field(default_factory=dict)
    core: bool = False                # chủ đề cốt lõi của product_core (chỉ dùng nhận tên)
    dropped: list = field(default_factory=list)

    def _rx(self, term: str) -> re.Pattern:
        return PC._term_regex(term, case_sensitive=self.case_sensitive, script_boundary=True)

    def term_list(self) -> list[tuple[str, str]]:
        return [(lg, t) for lg, lst in self.terms.items() for t in lst]

    def find(self, text: str, *, with_hints: bool = False) -> int:
        """Vị trí khớp sớm nhất của thuật ngữ (hoặc gợi ý tên) trong chữ; -1 nếu không khớp."""
        s = PC.norm_cs(text) if self.case_sensitive else _norm(text)
        pos = [m.start() for _, t in self.term_list() for m in [self._rx(t).search(s)] if m]
        if with_hints:
            s2 = _norm(text)
            pos += [m.start() for lst in self.name_hints.values() for t in lst
                    for m in [PC._term_regex(t, script_boundary=True).search(s2)] if m]
        return min(pos) if pos else -1

    def hits(self, text: str) -> list[tuple[str, str]]:
        s = PC.norm_cs(text) if self.case_sensitive else _norm(text)
        return [(lg, t) for lg, t in self.term_list() if self._rx(t).search(s)]


def load_seeds(root: Path) -> tuple[dict, dict]:
    try:
        seeds = _read_json(Path(root, *SEEDS_REL))
    except FileNotFoundError as e:
        raise DraftError("thiếu config/content_theme_seeds.json") from e
    try:
        core_seeds = _read_json(Path(root, *CORE_SEEDS_REL))
    except FileNotFoundError as e:
        raise DraftError("thiếu config/product_core_seeds.json (bảng language_names)") from e
    if not isinstance(seeds.get("themes"), list):
        raise DraftError("config/content_theme_seeds.json thiếu danh sách `themes`")
    return seeds, core_seeds


def candidate_themes(seeds: dict, core_seeds: dict, spec: dict, core_raw: Optional[dict]) -> tuple[list[Theme], list[Theme], list[str]]:
    """(content theme ứng viên, chủ đề cốt lõi, ghi chú). Lọc theo taxonomy.line × taxonomy.language của sản phẩm."""
    tax = spec.get("taxonomy") or {}
    line, target = str(tax.get("line") or ""), str(tax.get("language") or "")
    names = (core_seeds.get("language_names") or {}).get(target) or {}
    notes: list[str] = []
    core_themes: list[Theme] = []
    core_names: set[str] = set()
    hints = seeds.get("core_name_hints") or {}
    for th in (core_raw or {}).get("core_themes") or []:
        if not isinstance(th, dict) or not th.get("name"):
            continue
        terms = {k: [str(x) for x in v] for k, v in (th.get("terms") or {}).items()
                 if not str(k).startswith("_") and isinstance(v, list)}
        core_names.add(th["name"])
        core_themes.append(Theme(name=th["name"], label=str(th.get("_label") or th["name"]), terms=terms, core=True,
                                 name_hints=dict(hints.get(th["name"]) or {})))
    out: list[Theme] = []
    for th in seeds.get("themes") or []:
        lines = th.get("lines") or ["*"]
        tl = th.get("target_languages") or ["*"]
        if "*" not in lines and line not in lines:
            continue
        if "*" not in tl and target not in tl:
            continue
        if th["name"] in core_names:
            notes.append(f"chủ đề '{th['name']}' trùng tên chủ đề cốt lõi — bỏ (chủ đề cốt lõi đã phủ)")
            continue
        terms: dict = {}
        dropped: list[str] = []
        for lg, lst in (th.get("terms") or {}).items():
            if str(lg).startswith("_"):
                continue
            for t in lst:
                if "{lang}" in t:
                    nm = (names.get(lg) or [None])[0] if lg != "*" else None
                    if not nm:
                        dropped.append(f"{t} ({lg}: chưa có tên ngôn ngữ đích '{target}' trong product_core_seeds)")
                        continue
                    t = t.replace("{lang}", nm)
                if t not in terms.setdefault(lg, []):
                    terms[lg].append(t)
        label = str(th.get("label") or th["name"])
        if "{lang}" in label:
            label = label.replace("{lang}", ((names.get("vi") or names.get("en") or [target])[0]))
        out.append(Theme(name=th["name"], label=label, terms={k: v for k, v in terms.items() if v},
                         case_sensitive=bool(th.get("case_sensitive", False)),
                         compatible=list(th.get("compatible_with") or []),
                         number_whitelist=th.get("number_whitelist"), name_hints=dict(th.get("name_hints") or {}),
                         dropped=dropped))
    return out, core_themes, notes


def kc_from_name(name: str, themes: list[Theme], core_themes: list[Theme]) -> list[str]:
    """Key content suy từ tên ad group: content theme + chủ đề cốt lõi, theo thứ tự xuất hiện trong tên."""
    hit = []
    for th in list(themes) + list(core_themes):
        p = th.find(name, with_hints=True)
        if p >= 0:
            hit.append((p, th.name))
    return [n for _, n in sorted(hit)]


def is_mixed_name(name: str, patterns: list[str]) -> bool:
    t = _norm(name)
    return any(re.search(p, t) for p in patterns)


def _term_ok(term: str, bf: PC.BrandFilter, forb: list) -> str:
    """'' nếu thuật ngữ dùng được; ngược lại lý do bỏ (tên đối thủ / app anh em / brand chủ / chữ cấm)."""
    n = _norm(term)
    lab = bf.hit(n)
    if lab:
        return lab
    if bf.owner is not None and bf.owner.search(n):
        return "brand chủ"
    for rx, why in forb:
        if rx.search(n):
            return f"chữ cấm ({why})"
    return ""


# ------------------------------------------------------------------------------------------------ bằng chứng
@dataclass
class Corpus:
    """Mọi chuỗi chữ của sản phẩm dùng làm bằng chứng cho thuật ngữ chủ đề."""
    names: list = field(default_factory=list)       # tên ad group (UAC + ASA)
    texts: list = field(default_factory=list)       # chữ asset UAC đang bật
    keywords: list = field(default_factory=list)    # keyword ASA có chi trong cửa sổ


def build_content_themes(themes: list[Theme], core_themes: list[Theme], corpus: Corpus, bf: PC.BrandFilter,
                         forb: list, control_events: list[str], defaults: dict) -> tuple[list[dict], list[str]]:
    """Content theme của nháp: chỉ thuật ngữ có bằng chứng vào `terms`; chủ đề 0 bằng chứng bị bỏ."""
    notes: list[str] = []
    core_terms: dict = defaultdict(set)
    for th in core_themes:
        for lg, t in th.term_list():
            core_terms[lg].add(_norm(t))
    taken: dict = {}            # (lang, term) → tên chủ đề đã giữ
    out: list[dict] = []
    for th in themes:
        verified: dict = defaultdict(list)
        unverified: dict = defaultdict(list)
        ev = {"ad_group_names": 0, "asset_lines": 0, "asa_keywords": 0}
        ex: dict = defaultdict(list)
        dropped = list(th.dropped)
        for lg, t in th.term_list():
            why = _term_ok(t, bf, forb)
            if why:
                dropped.append(f"{t} ({why})")
                continue
            nt = _norm(t)
            if any(nt in core_terms.get(x, set()) for x in ({lg, "*"} if lg != "*" else set(core_terms))):
                dropped.append(f"{t} (trùng thuật ngữ chủ đề cốt lõi)")
                continue
            owner = next((o for (l2, t2), o in taken.items() if t2 == nt and (l2 == lg or "*" in (l2, lg))), None)
            if owner and not (owner in th.compatible):
                dropped.append(f"{t} (trùng thuật ngữ chủ đề '{owner}')")
                continue
            rx = th._rx(t)
            seen = False
            for kind, pool in (("ad_group_names", corpus.names), ("asset_lines", corpus.texts),
                               ("asa_keywords", corpus.keywords)):
                n = 0
                for s in pool:
                    if rx.search(PC.norm_cs(s) if th.case_sensitive else _norm(s)):
                        n += 1
                        if len(ex[kind]) < 4 and s not in ex[kind]:
                            ex[kind].append(s)
                ev[kind] += n
                seen = seen or n > 0
            (verified if seen else unverified)[lg].append(t)
        if not verified:
            notes.append(f"chủ đề '{th.name}': không có bằng chứng nào trong dữ liệu của sản phẩm — bỏ")
            continue
        for lg, lst in verified.items():
            for t in lst:
                taken.setdefault((lg, _norm(t)), th.name)
        src = []
        if ev["ad_group_names"]:
            src.append(f"tên ad group ({ev['ad_group_names']}): " + " · ".join(f"'{x}'" for x in ex["ad_group_names"]))
        if ev["asset_lines"]:
            src.append(f"chữ asset UAC đang bật ({ev['asset_lines']} dòng): " + " · ".join(ex["asset_lines"][:2]))
        if ev["asa_keywords"]:
            src.append(f"keyword ASA có chi ({ev['asa_keywords']}): " + " · ".join(ex["asa_keywords"]))
        d: dict = {"name": th.name, "label": th.label, "terms": dict(verified)}
        if th.case_sensitive:
            d["case_sensitive"] = True
        d["compatible_with"] = list(th.compatible)
        if th.number_whitelist:
            d["number_whitelist"] = list(th.number_whitelist)
        evs = [e for e in control_events if th.find(e) >= 0]
        if evs:
            d["season_events"] = evs
        if defaults:
            # mức sàn độ phủ K của ad group chỉ khai khi khác sàn mặc định của cổng chữ (1 + 1) — không đổi hành vi
            d["uac"] = {"min_text_assets_per_ad_group": dict(defaults)}
        d["_source"] = src
        if unverified:
            d["_unverified_terms"] = dict(unverified)
        if dropped:
            d["_dropped_terms"] = dropped
        out.append(d)
    names = {d["name"] for d in out} | {th.name for th in core_themes}
    considered = {th.name for th in themes}
    for d in out:
        # compatible_with chỉ giữ tên chủ đề có trong nháp; tên ứng viên bị bỏ vì thiếu bằng chứng thì ghi lại
        bad = [x for x in d["compatible_with"] if x not in names and x in considered]
        d["compatible_with"] = [x for x in d["compatible_with"] if x in names]
        if bad:
            d["_dropped_compatible"] = bad
    return out, notes


# ------------------------------------------------------------------------------------------------ UAC
def _accounts(spec: dict, control: Optional[dict]) -> list[str]:
    acc = [str((a or {}).get("customer_id") if isinstance(a, dict) else a).replace("-", "")
           for a in (control or {}).get("accounts") or []]
    if not acc:
        for a in spec.get("google_ads_accounts") or []:
            acc.append(str((a or {}).get("customer_id") if isinstance(a, dict) else a).replace("-", ""))
        if spec.get("google_ads_customer_id"):
            acc.append(str(spec["google_ads_customer_id"]).replace("-", ""))
    return [a for a in dict.fromkeys(acc) if a]


def _app_ids(spec: dict) -> dict[str, str]:
    out = {}
    if spec.get("play_package"):
        out[str(spec["play_package"])] = "android"
    for k in ("asc_app_id", "asa_adam_id"):
        if spec.get(k):
            out[str(spec[k])] = "ios"
    return out


def _cell_parts(cell: str) -> tuple[str, str, str]:
    a = str(cell).split("|")
    return (a + ["", "", ""])[:3] if len(a) < 3 else (a[0], a[1], a[2])


def _calendar_end(cal: Optional[dict], market: str, th: Theme, start: date) -> Optional[tuple[str, str]]:
    best = None
    for ev in ((cal or {}).get("markets") or {}).get(market) or []:
        name, end = str(ev.get("ten_moc") or ""), str(ev.get("ngay_ket_thuc") or ev.get("ngay_bat_dau") or "")
        if not name or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", end) or end < start.isoformat():
            continue
        if th.find(name) >= 0 and (best is None or end < best[0]):
            best = (end, name)
    return best


def _month_days(start: date, end: Optional[date]) -> list[tuple[str, int]]:
    """[(YYYY-MM, số ngày phục vụ trong tháng)] từ start tới end (gồm cả end); không có end → hết tháng của start."""
    if end is None:
        end = date(start.year, start.month, calendar.monthrange(start.year, start.month)[1])
    out, d = [], date(start.year, start.month, 1)
    while d <= end:
        last = date(d.year, d.month, calendar.monthrange(d.year, d.month)[1])
        a, b = max(d, start), min(last, end)
        if b >= a:
            out.append((d.strftime("%Y-%m"), (b - a).days + 1))
        d = last + timedelta(days=1)
    return out


def build_uac(ctx: Ctx, seeds: dict, themes: list[Theme], core_themes: list[Theme], control: Optional[dict],
              cal: Optional[dict], corpus: Corpus) -> dict:
    cfg = seeds.get("uac") or {}
    ld = seeds.get("lang_detect") or {}
    prefixes = seeds.get("name_prefix_languages") or {}
    mixed_pats = list(seeds.get("mixed_name_patterns") or [])
    accounts = _accounts(ctx.spec, control)
    apps = _app_ids(ctx.spec)
    code = ctx.code
    if not accounts:
        ctx.gaps.append("UAC: sản phẩm chưa khai tài khoản Google Ads (control.accounts / projects.json) — bỏ phần UAC")
        return {}
    # ---- cài đặt camp (ảnh chụp mới nhất mỗi tài khoản)
    sett: dict[str, dict] = {}
    snaps = _snapshots(ctx.gads_dir, "google_ads_campaign_settings", code, ctx.today)
    n = 0
    for acct, (_, p) in snaps.items():
        if acct not in accounts:
            continue
        for r in _rows(p):
            app = _g(r, "campaign.appCampaignSetting.appId", "app_id")
            if app in apps and _g(r, "campaign.id"):
                sett[_g(r, "campaign.id")] = dict(r, _account=acct, _snapshot=_)
                n += 1
    ctx.src("SET", [p for a, (_, p) in snaps.items() if a in accounts], n)
    if not sett:
        ctx.gaps.append("UAC: chưa có ảnh chụp campaign_settings của tài khoản trong control — không xét được camp "
                        "chưa khai")
    # ---- chi theo ad group (adgroup network daily, khử trùng giữa các file chồng nhau)
    win = int(cfg.get("window_days", 60))
    rec = int(cfg.get("recent_days", 30))
    horizon = (ctx.today - timedelta(days=win * 2)).isoformat()
    rx = re.compile(rf"^google_ads_adgroup_network_daily_(\d+)_{re.escape(code)}_{_DAY}_{_DAY}\.csv$")
    files = [f for f in _ranges(ctx.gads_dir, rx, f"google_ads_adgroup_network_daily_*_{code}_*.csv", horizon)
             if f[3] in accounts]
    by_key: dict = {}
    for _end, _start, p, _a in files:
        for r in _rows(p):
            dt = _g(r, "segments.date")[:10]
            if not dt or dt > ctx.today.isoformat():
                continue
            by_key[(dt, _g(r, "campaign.id"), _g(r, "adGroup.id"), _g(r, "segments.adNetworkType"))] = r
    end = max((k[0] for k, r in by_key.items() if _f(r.get("metrics.costMicros")) > 0), default=None)
    agg: dict = {}
    if end:
        e = date.fromisoformat(end)
        w0, r0 = (e - timedelta(days=win - 1)).isoformat(), (e - timedelta(days=rec - 1)).isoformat()
        for (dt, cid, agid, _net), r in by_key.items():
            if dt < w0 or dt > end:
                continue
            o = agg.setdefault((cid, agid), {"name": _g(r, "adGroup.name"), "c": 0.0, "v": 0.0, "c_rec": 0.0,
                                             "d0": None, "d1": None})
            c, v = _f(r.get("metrics.costMicros")), _f(r.get("metrics.conversions"))
            o["c"] += c
            o["v"] += v
            if dt >= r0:
                o["c_rec"] += c
            if c > 0:
                o["d0"] = min(o["d0"] or dt, dt)
                o["d1"] = max(o["d1"] or dt, dt)
        ctx.src("AGD", [f[2] for f in files], len(by_key))
    else:
        ctx.gaps.append("UAC: chưa có file adgroup_network_daily có chi — không đo được chi theo ad group")
    # ---- cây ad group: ad strength (+ preset ad_groups / ad_group_ad_media khi có)
    ads: dict = defaultdict(list)
    agname: dict = {}
    agstatus: dict = {}
    snaps_ads = _snapshots(ctx.gads_dir, "google_ads_ad_strength", code, ctx.today)
    n = 0
    for acct, (_, p) in snaps_ads.items():
        if acct not in accounts:
            continue
        for r in _rows(p):
            cid, agid = _g(r, "campaign.id"), _g(r, "adGroup.id", "ad_group.id")
            if not cid or not agid:
                continue
            n += 1
            ads[(cid, agid)].append({"ad_id": _g(r, "adGroupAd.ad.id", "ad_group_ad.ad.id"),
                                     "ad_status": _g(r, "adGroupAd.status", "ad_group_ad.status") or None,
                                     "ad_strength": _g(r, "adGroupAd.adStrength", "ad_group_ad.ad_strength") or None})
            agname[(cid, agid)] = _g(r, "adGroup.name", "ad_group.name")
            st = _g(r, "adGroup.status", "ad_group.status")
            if st:
                agstatus[(cid, agid)] = st
    ctx.src("ADS", [p for a, (_, p) in snaps_ads.items() if a in accounts], n)
    snaps_ag = {**_snapshots(ctx.gads_dir, "google_ads_ad_groups", code, ctx.today)}
    n = 0
    for acct, (_, p) in snaps_ag.items():
        for r in _rows(p):
            cid, agid = _g(r, "campaign.id"), _g(r, "adGroup.id", "ad_group.id")
            if cid in sett or (control and cid in {str(c.get("campaign_id")) for c in control.get("campaigns") or []}):
                n += 1
                agname.setdefault((cid, agid), _g(r, "adGroup.name", "ad_group.name"))
                if _g(r, "adGroup.status", "ad_group.status"):
                    agstatus[(cid, agid)] = _g(r, "adGroup.status", "ad_group.status")
    if snaps_ag:
        ctx.src("AGS", [p for _, p in snaps_ag.values()], n)
    ag_text: dict = defaultdict(list)
    snaps_md = _snapshots(ctx.gads_dir, "google_ads_ad_group_ad_media", code, ctx.today)
    n = 0
    for acct, (_, p) in snaps_md.items():
        for r in _rows(p):
            agid = _g(r, "ad_group.id", "adGroup.id")
            for k in ("headlines_json", "descriptions_json"):
                try:
                    lst = json.loads(r.get(k) or "[]")
                except ValueError:
                    lst = []
                for t in lst if isinstance(lst, list) else []:
                    t = t.get("text") if isinstance(t, dict) else t
                    if isinstance(t, str) and t.strip():
                        ag_text[agid].append(t)
                        n += 1
    if snaps_md:
        ctx.src("MEDIA", [p for _, p in snaps_md.values()], n)
    else:
        ctx.gaps.append("UAC: chưa kéo preset ad_group_ad_media — ngôn ngữ / key content chỉ suy được từ tên ad group "
                        "và chữ cấp camp (asset content không có chiều ad group)")
    if not agstatus:
        ctx.gaps.append("UAC: chưa có trạng thái AD GROUP (preset ad_groups / cột ad_group.status của ad_strength) — "
                        "ad group 0 chi chưa biết là PAUSED hay không được phân phối")
    # ---- chữ asset cấp camp → ngôn ngữ của camp
    camp_lang: dict = defaultdict(lambda: defaultdict(int))
    snaps_txt = _snapshots(ctx.gads_dir, "google_ads_asset_content", code, ctx.today)
    n = 0
    seen_assets: set = set()
    managed = {str(c.get("campaign_id")): c for c in (control or {}).get("campaigns") or [] if c.get("campaign_id")}
    cell_market = {str(c.get("cell")): str(c.get("market") or _cell_parts(c.get("cell"))[0])
                   for c in (control or {}).get("cells") or []}

    def market_of(cid: str) -> str:
        if cid in managed:
            return _cell_parts(managed[cid].get("cell"))[0]
        s = sett.get(cid) or {}
        geo = [x for x in _g(s, "geo_countries").split("|") if x]
        return geo[0] if len(geo) == 1 else _g(s, "camp_country")

    for acct, (_, p) in snaps_txt.items():
        if acct not in accounts:
            continue
        for r in _rows(p):
            cid, ft = _g(r, "campaign.id"), _g(r, "field_type").upper()
            if ft not in ("HEADLINE", "DESCRIPTION") or str(r.get("enabled")).lower() not in ("true", "1"):
                continue
            if cid not in sett and cid not in managed:
                continue
            k = (cid, _g(r, "asset.id"), ft)
            if k in seen_assets:
                continue
            seen_assets.add(k)
            t = _g(r, "asset.textAsset.text", "asset.text_asset.text")
            if not t:
                continue
            n += 1
            corpus.texts.append(t)
            lg = detect_lang(t, market_of(cid), ld)
            if lg:
                camp_lang[cid][lg] += 1
    ctx.src("TXT", [p for a, (_, p) in snaps_txt.items() if a in accounts], n)
    for t in ag_text.values():
        corpus.texts.extend(t)
    min_single = float(ld.get("single_language_min_share", 0.8))

    def camp_ad_groups(cid: str) -> list[dict]:
        keys = sorted({k for k in list(agg) + list(ads) + list(agname) if k[0] == cid},
                      key=lambda k: (-(agg.get(k) or {}).get("c_rec", 0), -(agg.get(k) or {}).get("c", 0), k[1]))
        tot_rec = sum((agg.get(k) or {}).get("c_rec", 0) for k in keys)
        counts = camp_lang.get(cid) or {}
        tot = sum(counts.values())
        top = max(counts.items(), key=lambda kv: kv[1]) if counts else None
        single = top[0] if top and tot and top[1] / tot >= min_single else None
        out = []
        for k in keys:
            o = agg.get(k)
            nm = (o or {}).get("name") or agname.get(k) or ""
            corpus.names.append(nm)
            kc = kc_from_name(nm, themes, core_themes)
            kc_src = "tên ad group" if kc else None
            mixed = is_mixed_name(nm, mixed_pats)
            if not kc and not mixed and ag_text.get(k[1]):
                cnt: dict = defaultdict(int)
                for line in ag_text[k[1]]:
                    for th in themes:
                        if th.find(line) >= 0:
                            cnt[th.name] += 1
                lines = len(ag_text[k[1]])
                kc = [nm2 for nm2, c in sorted(cnt.items(), key=lambda kv: -kv[1]) if c >= max(2, 0.3 * lines)][:2]
                kc_src = "chữ của ad (ad_group_ad_media)" if kc else None
            lang, lsrc = None, None
            if ag_text.get(k[1]):
                lc: dict = defaultdict(int)
                for line in ag_text[k[1]]:
                    lg = detect_lang(line, market_of(cid), ld)
                    if lg:
                        lc[lg] += 1
                if lc:
                    lg, c = max(lc.items(), key=lambda kv: kv[1])
                    if c / sum(lc.values()) >= min_single:
                        lang, lsrc = lg, f"chữ của ad: {c}/{sum(lc.values())} dòng"
            if lang is None and single:
                lang, lsrc = single, f"chữ asset cấp camp: {counts[single]}/{tot} dòng đang bật là '{single}'"
            if lang is None:
                pl, head = name_prefix_lang(nm, prefixes)
                if pl:
                    lang, lsrc = pl, (f"tiền tố tên ad group '{head}'" + (
                        f" (camp chạy nhiều ngôn ngữ: {dict(counts)})" if counts else ""))
            # control UAC ghi mã ngôn ngữ chữ thường (config._LANG_RE: vi · en · zh-hant)
            g: dict = {"ad_group_id": k[1], "name_hint": nm, "key_content": kc or None, "mixed": bool(mixed and not kc),
                       "language": lang.lower() if lang else None}
            g["_key_content_source"] = kc_src or ("tên ad group gợi ý trộn chủ đề (mixed)" if g["mixed"] else
                                                  "CHƯA SUY ĐƯỢC — người khai")
            g["_language_source"] = lsrc or "CHƯA SUY ĐƯỢC — người khai"
            if k in agstatus:
                g["status"] = agstatus[k]
            if o and o["c"] > 0:
                g["_evidence"] = {"spend_window": _round(o["c"], 0), "conversions_window": _round(o["v"], 1),
                                  "spend_recent": _round(o["c_rec"], 0),
                                  "share_spend_recent_in_camp": _round(o["c_rec"] / tot_rec, 3) if tot_rec else None,
                                  "spend_days": f"{o['d0']}..{o['d1']}", "src": "AGD"}
            else:
                g["_evidence"] = {"spend_window": 0, "src": "ADS" if k in ads else "AGS"}
            if k in ads:
                g["_evidence"]["ads"] = ads[k]
            if not kc and not g["mixed"]:
                g["_todo"] = "người khai key_content (hoặc mixed: true) — chưa khai thì máy không thay chữ / dừng ở đây"
            elif lang is None:
                g["_todo"] = "người khai language"
            out.append(g)
        return out

    def camp_entry(cid: str, cell: Optional[str], in_control: bool) -> dict:
        s = sett.get(cid) or {}
        groups = camp_ad_groups(cid)
        e: dict = {"campaign_id": cid, "name_hint": _g(s, "campaign.name") or (managed.get(cid) or {}).get("name_hint"),
                   "cell": cell, "in_current_control": in_control}
        if s:
            e["status_snapshot"] = f"{_g(s, 'campaign.status')}/{_g(s, 'campaign.servingStatus')}/" \
                                   f"{_g(s, 'campaign.primaryStatus')} ({s.get('_snapshot')})"
            e["settings_snapshot"] = {"tcpa": _f(_g(s, "campaign.targetCpa.targetCpaMicros",
                                                    "campaign.maximizeConversions.targetCpaMicros")) or None,
                                      "daily_budget": _f(s.get("campaignBudget.amountMicros")) or None,
                                      "geo": _g(s, "geo_countries") or None, "start": _g(s, "campaign.startDateTime")[:10],
                                      "end": _g(s, "campaign.endDateTime")[:10] or None}
        counts = camp_lang.get(cid) or {}
        if counts:
            e["_text_languages_measured"] = dict(sorted(counts.items(), key=lambda kv: -kv[1]))
        e["text_languages"] = sorted({g["language"] for g in groups if g.get("language")})
        e["ad_groups"] = groups
        return e

    camps = []
    for cid, c in managed.items():
        camps.append(camp_entry(cid, c.get("cell"), True))
    # ---- camp chưa khai: ENDED → ignore; đang chạy → unmanaged_assign (+ đề xuất ô thematic); PAUSED → chỉ ghi nhận
    ignore, assign, known, cells_add = [], {}, [], []
    n_old = 0
    cells = {str(c.get("cell")): c for c in (control or {}).get("cells") or []}
    ign_now = {str(x) for x in (control or {}).get("ignore") or []}
    spend_by_camp: dict = defaultdict(float)
    for (cid, _ag), o in agg.items():
        spend_by_camp[cid] += o["c"]
    recent_cut = (ctx.today - timedelta(days=int(cfg.get("assign_recent_spend_days", 28)))).isoformat()
    last_spend: dict = {}
    for (cid, _ag), o in agg.items():
        if o["d1"]:
            last_spend[cid] = max(last_spend.get(cid, ""), o["d1"])
    for cid, s in sorted(sett.items()):
        if cid in managed:
            continue
        st, serving, prim = (_g(s, "campaign.status").upper(), _g(s, "campaign.servingStatus").upper(),
                             _g(s, "campaign.primaryStatus").upper())
        name = _g(s, "campaign.name")
        plat = STORE_PLATFORM.get(_g(s, "campaign.appCampaignSetting.appStore", "app_store"), "")
        mk = market_of(cid)
        if st == "REMOVED":
            continue
        if st == "ENABLED" and ("ENDED" in (serving, prim) or "ENDED" in prim.split("|")):
            if spend_by_camp.get(cid, 0) <= 0:
                ignore.append({"campaign_id": cid, "name_hint": name,
                               "_why": f"status ENABLED nhưng servingStatus {serving} (ngày kết thúc "
                                       f"{_g(s, 'campaign.endDateTime')[:10] or '?'} đã qua), 0 chi {win} ngày",
                               "_source": "SET + AGD", "in_current_control": cid in ign_now})
            continue
        started = _g(s, "campaign.startDateTime")[:10]
        recent = last_spend.get(cid, "") >= recent_cut or (started and started >= recent_cut)
        if st == "ENABLED" and recent:
            parent = f"{mk}|{plat}|install"
            entry = camp_entry(cid, None, False)
            kcs = {tuple(g["key_content"] or ()) for g in entry["ad_groups"]}
            camp_kc = kc_from_name(name, themes, [])
            k1 = (list(kcs)[0][0] if len(kcs) == 1 and len(list(kcs)[0]) == 1 else (camp_kc[0] if camp_kc else None))
            th = next((t for t in themes if t.name == k1), None)
            entry["handling"] = "unmanaged_assign"
            entry["_why"] = (f"camp ENABLED cùng app chưa khai trong control (start {started}, chi gần nhất "
                             f"{last_spend.get(cid) or '—'}) — chưa khai thì máy coi là camp người quản chưa gán ô và "
                             f"chỉ cho GIẢM ở mọi ô cùng nền tảng")
            if parent in cells:
                assign[cid] = parent
                entry["cell"] = parent
                entry["_assign_note"] = "gán tải vào ô core cùng thị trường + nền tảng (chỉ gán tải, không quyết ngân sách)"
            else:
                entry["_todo"] = f"NGƯỜI CHỐT — chưa có ô {parent} trong control để gán tải"
            camps.append(entry)
            if th is not None and parent in cells:
                cells_add.append(_thematic_cell(ctx, s, th, parent, cells[parent], cal, cid))
            continue
        if not last_spend.get(cid) and not (started and started >= recent_cut):
            n_old += 1
            continue
        known.append({"campaign_id": cid, "name_hint": name, "status": f"{st}/{serving}", "platform": plat or None,
                      "last_spend": last_spend.get(cid), "handling": "không quản (đang dừng) — bật lại thì khai ô / gán tải"})
    out = {"_target_file": f"{ctx.rel(ctx.specs_dir / UAC_CONTROL)} (khoá v2: cells[].structure, campaigns[].ad_groups, "
                           "ignore, unmanaged_assign)",
           "window": {"spend": [((date.fromisoformat(end) - timedelta(days=win - 1)).isoformat() if end else None), end],
                      "recent_days": rec},
           "cells_add": cells_add, "campaigns": camps, "ignore": ignore, "unmanaged_assign": assign,
           "unmanaged_known": known,
           "_unmanaged_paused_old": f"{n_old} camp cùng app đang dừng, không chi trong {win} ngày — không cần khai"}
    return out


def _thematic_cell(ctx: Ctx, s: dict, th: Theme, parent: str, pcell: dict, cal: Optional[dict], cid: str) -> dict:
    mk, plat, _obj = _cell_parts(parent)
    start = date.fromisoformat(_g(s, "campaign.startDateTime")[:10] or ctx.today.isoformat())
    daily = _f(s.get("campaignBudget.amountMicros"))
    tcpa = _f(_g(s, "campaign.targetCpa.targetCpaMicros", "campaign.maximizeConversions.targetCpaMicros"))
    ev = _calendar_end(cal, mk, th, start)
    end = date.fromisoformat(ev[0]) if ev else None
    kpi = {str(p.get("month")): p.get("kpi_cpi") for p in pcell.get("plan") or []}
    plan = []
    for month, days in _month_days(start, end):
        budget = round(daily * days)
        p = {"month": month, "kpi_cpi": kpi.get(month), "monthly_budget": budget, "daily_budget_ceiling": None,
             "seasonal_factor": 1.0,
             "_todo": f"{TODO_BUSINESS}. KPI = KPI ô cha {parent} tháng {month} (không có KPI riêng cho chủ đề); "
                      f"ngân sách = ngân sách ngày live {daily:,.0f} × {days} ngày phục vụ trong tháng"}
        if tcpa and days and budget / days < 50 * tcpa:
            p["_warn"] = (f"{budget / days:,.0f}/ngày = {budget / days / tcpa:.1f} × tCPA {tcpa:,.0f} — dưới mức "
                          "50 × Google khuyên; máy không tự dựng camp chuyên đề dưới 50 ×")
        plan.append(p)
    cell = {"cell": f"{mk}|{plat}|install_{th.name}", "market": mk, "platform": plat, "objective": "install",
            "role": "thematic", "segment": th.name, "segment_kind": "key_content", "parent_cell": parent,
            "key_content": [th.name], "cpi_definition": pcell.get("cpi_definition"),
            "multi_country": False, "countries": [mk], "plan": plan,
            "end_after": end.isoformat() if end else None, "on_end": "pause",
            "_todo": f"{TODO_BUSINESS} — chuyển sang `cells` + đổi unmanaged_assign của {cid} thành campaigns[] thuộc ô "
                     "này khi người chốt KPI / ngân sách / end_after",
            "_source": f"SET camp {cid} (ngân sách ngày {daily:,.0f}, tCPA {tcpa:,.0f}, start {start})"
                       + (f" + config/seasonal_calendar.json markets.{mk} '{ev[1]}' {ev[0]}" if ev else "")}
    if not ev:
        cell["_todo_end_after"] = "không tìm được mốc mùa vụ khớp chủ đề — người khai end_after (hoặc bỏ)"
    return cell


# ------------------------------------------------------------------------------------------------ ASA
def _kw_type(kw: str, market: str, bf: PC.BrandFilter, core: Optional[PC.ProductCore], forb: list) -> Optional[str]:
    """Loại một keyword theo thứ tự route_term: chữ cấm / brand anh em → bỏ (None); brand chủ → BRAND; đối thủ →
    COMPETITOR; khớp keyword bảo vệ của thị trường → ADVANTAGE; còn lại → CATEGORY."""
    n = _norm(kw)
    if not n:
        return None
    for rx, _why in forb:
        if rx.search(n):
            return None
    lab = bf.hit(n)
    if lab and not lab.startswith("đối thủ"):
        return None
    if bf.owner is not None and bf.owner.search(n):
        return "BRAND"
    if lab:
        return "COMPETITOR"
    if core is not None and core.match(n, market):
        return "ADVANTAGE"
    return "CATEGORY"


def _shares(sp: dict) -> list[tuple[str, float]]:
    tot = sum(sp.values())
    return sorted(((k, v / tot) for k, v in sp.items() if v > 0), key=lambda kv: -kv[1]) if tot > 0 else []


def _classify(sp: dict, cfg: dict) -> tuple[Optional[str], bool, str]:
    sh = _shares(sp)
    if not sh:
        return None, False, "không có chi keyword / ad group trong cửa sổ"
    single, mix = float(cfg.get("single_min_share", 0.6)), float(cfg.get("mixed_min_share", 0.25))
    top, second = sh[0], (sh[1] if len(sh) > 1 else (None, 0.0))
    txt = " · ".join(f"{k} {v:.0%}" for k, v in sh)
    mixed = second[1] >= mix
    if top[1] >= single and not mixed:
        return top[0], False, f"{txt} (≥ {single:.0%} một loại)"
    if mixed:
        return top[0], True, f"{txt} (hai loại cùng ≥ {mix:.0%} → trộn)"
    return top[0], False, f"{txt} (không loại nào ≥ {single:.0%} — lấy loại lớn nhất, người rà)"


def build_asa(ctx: Ctx, seeds: dict, themes: list[Theme], core_themes: list[Theme], core: Optional[PC.ProductCore],
              bf: PC.BrandFilter, forb: list, control: Optional[dict], corpus: Corpus) -> tuple[dict, dict]:
    """(khối asa, hạt keyword lợi thế theo luật bảo vệ)."""
    cfg = seeds.get("asa_type") or {}
    scfg = seeds.get("seeds") or {}
    code = ctx.code
    win, rec = int(cfg.get("window_days", 90)), int(cfg.get("recent_days", 30))
    horizon = (ctx.today - timedelta(days=win * 2)).isoformat()
    markets = [str(m).upper() for m in ctx.spec.get("markets") or []]

    def load(prefix: str, keys: tuple) -> tuple[dict, list]:
        rx = re.compile(rf"^{prefix}_{re.escape(code)}_{_DAY}_{_DAY}\.csv$")
        files = _ranges(ctx.cleaned_dir, rx, f"{prefix}_{code}_*.csv", horizon)
        out: dict = {}
        for _e, _s, p, _a in files:
            for r in _rows(p):
                dt = _g(r, "date")[:10]
                if dt and dt <= ctx.today.isoformat():
                    out[tuple([dt] + [_g(r, k) for k in keys])] = r
        return out, [f[2] for f in files]

    cd, cfiles = load("asa_campaign_daily_usd", ("campaignId",))
    if not cd:
        ctx.gaps.append("ASA: chưa có asa_campaign_daily_usd của sản phẩm — bỏ phần ASA")
        return {}, {}
    end = max((k[0] for k, r in cd.items() if _f(r.get("spend")) > 0), default=None)
    if not end:
        ctx.gaps.append("ASA: không có ngày nào có chi — bỏ phần ASA")
        return {}, {}
    e = date.fromisoformat(end)
    w0, r0 = (e - timedelta(days=win - 1)).isoformat(), (e - timedelta(days=rec - 1)).isoformat()
    ctx.src("ASAC", cfiles, len(cd))
    camps: dict = {}
    mkt: dict = {}
    for (dt, cid), r in cd.items():
        mkt[cid] = _g(r, "market").upper() or mkt.get(cid, "")
        if dt < w0 or dt > end:
            continue
        o = camps.setdefault(cid, {"name": _g(r, "campaignName"), "label": _g(r, "loai_campaign"), "sp": 0.0,
                                   "sp_rec": 0.0, "inst_rec": 0.0, "last": None})
        sp = _f(r.get("spend"))
        o["sp"] += sp
        if dt >= r0:
            o["sp_rec"] += sp
            o["inst_rec"] += _f(r.get("installs"))
        if sp > 0:
            o["last"] = max(o["last"] or dt, dt)
    ag, afiles = load("asa_adgroup_daily_usd", ("campaignId", "adGroupId"))
    ctx.src("ASAG", afiles, len(ag))
    ags: dict = {}
    for (dt, cid, agid), r in ag.items():
        if dt < w0 or dt > end:
            continue
        o = ags.setdefault(agid, {"cid": cid, "name": _g(r, "adGroupName"), "sp": 0.0, "sp_rec": 0.0, "inst": 0.0})
        o["sp"] += _f(r.get("spend"))
        o["inst"] += _f(r.get("installs"))
        if dt >= r0:
            o["sp_rec"] += _f(r.get("spend"))
    kw, kfiles = load("asa_api_keywords", ("campaignId", "adGroupId", "keyword", "matchType"))
    ctx.src("ASAK", kfiles, len(kw))
    kws: dict = defaultdict(lambda: {"sp": 0.0, "inst": 0.0})
    ag_has_kw: set = set()
    for (dt, cid, agid, k, mt), r in kw.items():
        if dt < w0 or dt > end:
            continue
        ag_has_kw.add(agid)
        o = kws[(cid, agid, _norm(k), mt)]
        o["sp"] += _f(r.get("spend"))
        o["inst"] += _f(r.get("installs"))
    for (cid, agid, k, mt), o in kws.items():
        if o["sp"] > 0:
            corpus.keywords.append(k)
    # ---- change history: trạng thái camp gần nhất
    status_ev: dict = {}
    hist = sorted(ctx.asa_dir.glob(f"asa_change_history_*_{code}_*.csv")) if ctx.asa_dir.is_dir() else []
    n = 0
    for p in hist:
        for r in _rows(p):
            if _g(r, "entity_type").upper() == "CAMPAIGN" and _g(r, "field") == "status":
                n += 1
                cid = _g(r, "campaign_id", "entity_id")
                ts = _g(r, "event_ts_utc")
                if cid and (cid not in status_ev or ts > status_ev[cid][0]):
                    status_ev[cid] = (ts, f"{_g(r, 'old_value')}→{_g(r, 'new_value')} ngày {_g(r, 'event_date')} "
                                          f"({'bot' if _g(r, 'user_type').upper() == 'API' else 'người'})")
    if hist:
        ctx.src("ASAH", hist, n)
    # ---- loại camp / ad group theo tỉ trọng chi keyword
    cdecl = {str(c.get("campaign_id")): c for c in (control or {}).get("campaigns") or [] if c.get("campaign_id")}
    mixed_pats = list(seeds.get("mixed_name_patterns") or [])
    kc_min = float(cfg.get("key_content_min_share", 0.6))
    out_camps = []
    spend_by_type_mkt: dict = defaultdict(lambda: defaultdict(float))
    for cid, o in sorted(camps.items(), key=lambda kv: (mkt.get(kv[0], ""), -kv[1]["sp_rec"], -kv[1]["sp"])):
        if o["sp"] <= 0:
            continue
        m = mkt.get(cid, "")
        camp_sp: dict = defaultdict(float)
        camp_kc: dict = defaultdict(float)
        camp_kw_sp = 0.0
        groups = []
        for agid, a in sorted(((k, v) for k, v in ags.items() if v["cid"] == cid), key=lambda kv: -kv[1]["sp"]):
            corpus.names.append(a["name"])
            ag_sp: dict = defaultdict(float)
            top_kw = []
            for (c2, ag2, k, mt), ko in kws.items():
                if c2 != cid or ag2 != agid or ko["sp"] <= 0:
                    continue
                t = _kw_type(k, m, bf, core, forb)
                if t:
                    ag_sp[t] += ko["sp"]
                camp_kw_sp += ko["sp"]
                for th in themes:
                    if th.find(k) >= 0:
                        camp_kc[th.name] += ko["sp"]
                        break
                top_kw.append((ko["sp"], k, mt, ko["inst"], t))
            search_match = agid not in ag_has_kw
            if search_match and a["sp"] > 0:
                ag_sp["DISCOVERY"] += a["sp"]
            for t, v in ag_sp.items():
                camp_sp[t] += v
            t_ag, mixed_ag, why_ag = _classify(ag_sp, cfg)
            kc = kc_from_name(a["name"], themes, core_themes)
            groups.append({"ad_group_id": agid, "name_hint": a["name"], "_type": t_ag, "_type_mixed": mixed_ag,
                           "_type_why": why_ag, "key_content": kc[0] if kc else None,
                           "mixed": bool(is_mixed_name(a["name"], mixed_pats) or mixed_ag),
                           "search_match": search_match,
                           "_evidence": {"spend_window_usd": _round(a["sp"]), "spend_recent_usd": _round(a["sp_rec"]),
                                         "installs_window": int(round(a["inst"])),
                                         "top_keywords": [f"{k} [{mt}] {sp:.2f} USD / {int(round(i))} inst"
                                                          + (f" → {t}" if t else " → bỏ (brand anh em / chữ cấm)")
                                                          for sp, k, mt, i, t in sorted(top_kw, reverse=True)[:5]],
                                         "src": "ASAG + ASAK"}})
        ctype, mixed, why = _classify(camp_sp, cfg)
        by_label = NAME_LABEL_TYPE.get(o["label"].strip().lower())
        if ctype is None:
            ctype = by_label
            why = f"không có chi keyword — loại theo nhãn tên '{o['label']}'" if ctype else why
        elif mixed and by_label and by_label != ctype and \
                dict(_shares(camp_sp)).get(by_label, 0.0) >= float(cfg.get("mixed_min_share", 0.25)):
            ctype = by_label
            why += f" — loại chính theo nhãn tên '{o['label']}' (nằm trong các loại đáng kể)"
        kc_camp = None
        if camp_kw_sp > 0 and camp_kc:
            k1, v1 = max(camp_kc.items(), key=lambda kv: kv[1])
            if v1 / camp_kw_sp >= kc_min:
                kc_camp = k1
        for g in groups:
            ov = g.pop("_type")
            g.pop("_type_mixed")
            g["type_override"] = ov if ov and ov != ctype else None
            if g["key_content"] == kc_camp:
                g["key_content"] = None
        for t, v in camp_sp.items():
            spend_by_type_mkt[m][t] += v * (o["sp_rec"] / o["sp"] if o["sp"] else 0)
        ent = {"campaign_id": cid, "name_hint": o["name"], "market": m, "type": ctype, "mixed": mixed,
               "key_content": kc_camp, "_type_why": why, "name_label_today": o["label"] or None,
               "in_market_scope": m in markets, "last_spend_date": o["last"],
               "status_last_change": (status_ev.get(cid) or (None, None))[1],
               "in_current_control": cid in cdecl,
               "_evidence": {"spend_window_usd": _round(o["sp"]), "spend_recent_usd": _round(o["sp_rec"]),
                             "installs_recent": int(round(o["inst_rec"])), "src": "ASAC + ASAG + ASAK"},
               "ad_groups": groups}
        if ctype is None:
            ent["_todo"] = "người khai type"
        out_camps.append(ent)
    # ---- khuôn × thị trường, độ phủ, đề xuất
    active_cut = (e - timedelta(days=6)).isoformat()
    coverage: dict = {}
    for m in markets:
        cov = {t: [] for t in ASA_TYPES}
        for c in out_camps:
            if c["market"] != m or not c["last_spend_date"] or c["last_spend_date"] < active_cut:
                continue
            if c["type"]:
                cov[c["type"]].append(c["campaign_id"])
            for g in c["ad_groups"]:
                if g["type_override"] and g["_evidence"]["spend_recent_usd"] > 0:
                    cov[g["type_override"]].append(f"ag {g['ad_group_id']} trong {c['campaign_id']}")
        coverage[m] = {t: (v or "—") for t, v in cov.items()}
    out_scope = sorted({c["market"] for c in out_camps if not c["in_market_scope"] and c["market"]})
    has_comp = any(c["type"] == "COMPETITOR" or any(g["type_override"] == "COMPETITOR" for g in c["ad_groups"])
                   for c in out_camps)
    structure = {
        "markets": {m: {"allow_create": False, "allow_split": False, "allow_cross_negative": False,
                        "_todo": f"{TODO_BUSINESS} — mở dựng khuôn / tách / negative chéo = mở camp, tiêu quỹ "
                                 "(SPEC v3 §E.3)"} for m in markets},
        "template_default": {"BRAND": "required", "COMPETITOR": "required" if has_comp else "optional",
                             "CATEGORY": "required", "ADVANTAGE": "required", "DISCOVERY": "required"},
        "competitor_markets": "auto",
        "_template_why": ("COMPETITOR required vì sản phẩm đang chi cho keyword đối thủ" if has_comp else
                          "COMPETITOR optional — chưa có chi keyword đối thủ")}
    if out_scope:
        structure["_out_of_scope"] = {m: "có camp chi trong cửa sổ nhưng ngoài markets của sản phẩm (projects.json)"
                                      for m in out_scope}
    proposals = []
    for c in out_camps:
        if c["mixed"] and c["last_spend_date"] and c["last_spend_date"] >= active_cut and c["in_market_scope"]:
            proposals.append({"id": f"S10-{c['campaign_id']}", "what": f"Tách camp trộn {c['name_hint']} ({c['market']})",
                              "why": c["_type_why"], "needs": f"structure.markets.{c['market']}.allow_split"})
    seeds_out: dict = {}
    if core is not None:
        min_inst = float(scfg.get("min_installs", 1))
        cap = int(scfg.get("max_per_market", 10))
        for r in core.rules:
            per: dict = defaultdict(lambda: defaultdict(float))
            for (cid, agid, k, mt), ko in kws.items():
                m = mkt.get(cid, "")
                if m not in r.markets or ko["sp"] <= 0 or not k:
                    continue
                if _kw_type(k, m, bf, None, forb) != "CATEGORY" or not r.matches(k):
                    continue
                per[m][k] += ko["inst"]
            got = {m: [k for k, i in sorted(v.items(), key=lambda kv: (-kv[1], kv[0])) if i >= min_inst][:cap]
                   for m, v in sorted(per.items())}
            got = {m: v for m, v in got.items() if v}
            if got:
                seeds_out[r.id] = got
        for m in markets:
            has_adv = any(m == c["market"] and (c["type"] == "ADVANTAGE" or any(
                g["type_override"] == "ADVANTAGE" for g in c["ad_groups"])) for c in out_camps
                          if c["last_spend_date"] and c["last_spend_date"] >= active_cut)
            if any(m in v for v in seeds_out.values()) and not any(
                    c["type"] == "ADVANTAGE" and c["market"] == m for c in out_camps):
                proposals.append({"id": f"S5-ADV-{m}", "what": f"Dựng camp ADVANTAGE ở {m} từ seeds (Exact)",
                                  "why": "keyword cốt lõi đang nằm rải trong camp loại khác" if has_adv else
                                         "chưa có camp / ad group ADVANTAGE nào",
                                  "needs": f"structure.markets.{m}.allow_create"})
    for m in markets:
        if coverage.get(m, {}).get("DISCOVERY") == "—" and any(c["market"] == m for c in out_camps):
            proposals.append({"id": f"S5-DISCO-{m}", "what": f"Dựng DISCOVERY (search match) ở {m}",
                              "why": "không có ad group search match nào đang chạy → máy không có nguồn hái keyword",
                              "needs": f"structure.markets.{m}.allow_create"})
    block = {"_target_file": f"{ctx.rel(ctx.specs_dir / ASA_CONTROL)} (khoá v2: campaigns[], structure)",
             "window": {"window": [w0, end], "recent": [r0, end]},
             "campaigns": out_camps, "structure": structure, "coverage": coverage, "proposals": proposals}
    return block, seeds_out


# ------------------------------------------------------------------------------------------------ dựng nháp
def build_draft(code: str, *, root: Optional[Path] = None, network: str = "both",
                today: Optional[date] = None) -> dict:
    """Bản nháp structure_draft.json của sản phẩm. `root` = gốc giả (selftest); không truyền → repo qua product.py."""
    code = str(code or "").strip().upper()
    if not code:
        raise DraftError("thiếu --product <MÃ>")
    today = today or date.today()
    ctx = ctx_at(root, code, today) if root is not None else ctx_live(code, today)
    seeds, core_seeds = load_seeds(ctx.root)
    core_lr = PC.load(code, root=ctx.root)
    core_raw = _read_opt(ctx.specs_dir / CORE_NAME)
    core = core_lr.core if core_lr.ok else None
    if not core_lr.ok:
        ctx.gaps.append("product_core chưa dùng được: " + "; ".join(core_lr.errors)[:300]
                        + " — bỏ loại ADVANTAGE và seeds")
    portfolio, _pw = PC.load_portfolio(ctx.root)
    bf = PC.BrandFilter.from_portfolio(portfolio, code)
    if bf.owner is None and ctx.spec.get("brand_tokens"):
        bf.owner = PC._compile("|".join(rf"(?<!\w){re.escape(PC.norm(t))}(?!\w)" for t in ctx.spec["brand_tokens"]))
    forb = [(PC._compile(f["pattern"]), str(f.get("why") or "")) for f in (core_raw or {}).get("forbidden_terms") or []
            if isinstance(f, dict) and isinstance(f.get("pattern"), str)]
    themes, core_themes, notes = candidate_themes(seeds, core_seeds, ctx.spec, core_raw)
    # thuật ngữ trúng brand chủ / đối thủ / app anh em / chữ cấm không bao giờ dùng (kể cả để nhận tên ad group)
    kept: list[Theme] = []
    for th in themes:
        for lg in list(th.terms):
            bad = [(t, _term_ok(t, bf, forb)) for t in th.terms[lg]]
            th.dropped += [f"{t} ({why})" for t, why in bad if why]
            th.terms[lg] = [t for t, why in bad if not why]
            if not th.terms[lg]:
                del th.terms[lg]
        if th.terms:
            kept.append(th)
        else:
            notes.append(f"chủ đề '{th.name}': mọi thuật ngữ trúng brand / đối thủ / chữ cấm — bỏ ({'; '.join(th.dropped)})")
    themes = kept
    uac_ctl = _read_opt(ctx.specs_dir / UAC_CONTROL)
    asa_ctl = _read_opt(ctx.specs_dir / ASA_CONTROL)
    cal = _read_opt(Path(ctx.root, *CALENDAR_REL))
    corpus = Corpus()
    uac_block: dict = {}
    asa_block: dict = {}
    seeds_out: dict = {}
    if network in ("uac", "both"):
        if uac_ctl is None:
            ctx.gaps.append(f"UAC: chưa có {UAC_CONTROL} — nháp UAC dựng từ khai báo projects.json")
        uac_block = build_uac(ctx, seeds, themes, core_themes, uac_ctl, cal, corpus)
    if network in ("asa", "both"):
        asa_block, seeds_out = build_asa(ctx, seeds, themes, core_themes, core, bf, forb, asa_ctl, corpus)
    events = [str(x) for x in (uac_ctl or {}).get("season_events") or []]
    defaults = dict((seeds.get("content_defaults") or {}).get("min_text_assets_per_ad_group") or {})
    if defaults == {"HEADLINE": 1, "DESCRIPTION": 1}:      # = sàn mặc định của cổng chữ → không khai lại
        defaults = {}
    cts, notes2 = build_content_themes(themes, core_themes, corpus, bf, forb, events, defaults)
    sources = {"SEEDS": "config/content_theme_seeds.json + config/product_core_seeds.json (language_names)",
               "CORE": ctx.rel(ctx.specs_dir / CORE_NAME), "PORTFOLIO": "config/asa_portfolio.json"}
    if uac_ctl is not None:
        sources["CTL"] = ctx.rel(ctx.specs_dir / UAC_CONTROL)
    if asa_ctl is not None:
        sources["ACTL"] = ctx.rel(ctx.specs_dir / ASA_CONTROL)
    if cal is not None:
        sources["CAL"] = "config/seasonal_calendar.json"
    sources.update(ctx.sources)
    tax = ctx.spec.get("taxonomy") or {}
    draft = {
        "_doc": "NHÁP khai báo cấu trúc camp cho UAC + ASA Autopilot (SPEC v3 §C.6). KHÔNG phải file máy đọc và không "
                "bao giờ được máy chép vào control: người rà từng mục rồi tự chuyển phần đồng ý vào control / "
                "product_core. Mọi mục có nguồn (_source / _evidence); số kinh doanh mang _todo.",
        "_built": today.isoformat(), "_built_by": "scripts/autopilot_structure_draft.py", "_status": "DRAFT",
        "product": code, "network": network, "taxonomy": {"line": tax.get("line"), "language": tax.get("language")},
        "_sources": sources,
        "product_core_extension": {
            "_target_file": f"{ctx.rel(ctx.specs_dir / CORE_NAME)} (schema_version 2: content_themes, "
                            "content_theme_rules, protected_keywords[].seeds)",
            "content_themes": cts,
            "content_theme_rules": {"exclusive_default": True, "core_terms_allowed_in_content_lines": True},
            "seeds": seeds_out,
            "_seeds_rule": "keyword có chi + install trong cửa sổ ASA, khớp `pattern` của luật, không brand / đối thủ / "
                           "app anh em / chữ cấm",
            "_notes": notes + notes2},
        "uac": uac_block, "asa": asa_block, "data_gaps": ctx.gaps}
    return draft


# ------------------------------------------------------------------------------------------------ so với hiện tại
def diff_report(draft: dict, *, uac_ctl: Optional[dict], asa_ctl: Optional[dict], core_raw: Optional[dict]) -> list[str]:
    """Dòng khác biệt: '+' nháp có mà control chưa khai, '≠' khác, '-' control khai mà nháp không thấy, '=' khớp."""
    out: list[str] = []
    pce = draft.get("product_core_extension") or {}
    # ---- product_core
    out.append("== product_core")
    cur = {t.get("name"): t for t in (core_raw or {}).get("content_themes") or [] if isinstance(t, dict)}
    for t in pce.get("content_themes") or []:
        c = cur.get(t["name"])
        if c is None:
            out.append(f"  + content theme '{t['name']}' ({sum(len(v) for v in t['terms'].values())} thuật ngữ có bằng chứng)")
            continue
        a = {(lg, x) for lg, v in (t.get("terms") or {}).items() for x in v}
        b = {(lg, x) for lg, v in (c.get("terms") or {}).items() if not str(lg).startswith("_") for x in v}
        if a == b and bool(t.get("case_sensitive")) == bool(c.get("case_sensitive")):
            out.append(f"  = content theme '{t['name']}'")
        else:
            out.append(f"  ≠ content theme '{t['name']}': nháp thêm {sorted(a - b)} · control có thêm {sorted(b - a)}")
    for n in sorted(set(cur) - {t["name"] for t in pce.get("content_themes") or []}):
        out.append(f"  - content theme '{n}' có trong product_core, nháp không thấy bằng chứng")
    rules = {r.get("id"): r for r in (core_raw or {}).get("protected_keywords") or [] if isinstance(r, dict)}
    for rid, per in (pce.get("seeds") or {}).items():
        have = (rules.get(rid) or {}).get("seeds") or {}
        for m, lst in per.items():
            h = have.get(m) or []
            if not h:
                out.append(f"  + seeds {rid}.{m}: {lst}")
            elif set(h) == set(lst):
                out.append(f"  = seeds {rid}.{m}")
            else:
                out.append(f"  ≠ seeds {rid}.{m}: nháp thêm {sorted(set(lst) - set(h))} · control có thêm "
                           f"{sorted(set(h) - set(lst))}")
    # ---- UAC
    uac = draft.get("uac") or {}
    if uac:
        out.append("== UAC")
        ctl = uac_ctl or {}
        camps = {str(c.get("campaign_id")): c for c in ctl.get("campaigns") or []}
        for c in uac.get("campaigns") or []:
            cid = c["campaign_id"]
            if cid not in camps:
                h = c.get("handling") or "chưa khai"
                ua = (ctl.get("unmanaged_assign") or {}).get(cid)
                if h == "unmanaged_assign" and ua == c.get("cell"):
                    out.append(f"  = unmanaged_assign {cid} → {ua}")
                elif h == "unmanaged_assign":
                    out.append(f"  + unmanaged_assign {cid} → {c.get('cell') or '?'} (control: {ua or 'chưa khai'})")
                continue
            have = {str(g.get("ad_group_id")): g for g in camps[cid].get("ad_groups") or []}
            n_eq = 0
            for g in c.get("ad_groups") or []:
                decl = g["key_content"] is not None or g["mixed"]
                h = have.get(g["ad_group_id"])
                if h is None:
                    if decl:
                        out.append(f"  + {cid} ad group {g['ad_group_id']} '{g['name_hint']}': "
                                   f"{g['key_content'] or 'mixed'} / {g['language']}")
                    else:
                        out.append(f"  ? {cid} ad group {g['ad_group_id']} '{g['name_hint']}': nháp chưa suy được "
                                   "key content — để người khai")
                    continue
                same = (sorted(h.get("key_content") or []) == sorted(g["key_content"] or [])
                        and bool(h.get("mixed")) == bool(g["mixed"])
                        and str(h.get("language") or "").lower() == str(g["language"] or "").lower())
                if same:
                    n_eq += 1
                else:
                    out.append(f"  ≠ {cid} ad group {g['ad_group_id']} '{g['name_hint']}': control "
                               f"{h.get('key_content') or ('mixed' if h.get('mixed') else None)}/{h.get('language')} · "
                               f"nháp {g['key_content'] or ('mixed' if g['mixed'] else None)}/{g['language']}")
            for agid in sorted(set(have) - {g['ad_group_id'] for g in c.get("ad_groups") or []}):
                out.append(f"  - {cid} ad group {agid}: control khai, dữ liệu không thấy")
            tl_c = {str(x).lower() for x in camps[cid].get("text_languages") or []}
            tl_d = {str(x).lower() for x in c.get("text_languages") or []}
            if tl_c != tl_d:
                out.append(f"  ≠ {cid} text_languages: control {sorted(tl_c)} · nháp {sorted(tl_d)}")
            if n_eq:
                out.append(f"  = {cid}: {n_eq} ad group khớp")
        ign = {str(x) for x in ctl.get("ignore") or []}
        for i in uac.get("ignore") or []:
            out.append(("  = " if i["campaign_id"] in ign else "  + ") + f"ignore {i['campaign_id']} ({i['name_hint']})")
        prop = {str(c.get("cell")) for c in (ctl.get("cells") or [])}
        prop_p = {str(c.get("cell")) for c in (ctl.get("_proposed_cells") or []) if isinstance(c, dict)}
        for c in uac.get("cells_add") or []:
            if c["cell"] in prop:
                out.append(f"  = ô {c['cell']} (đã ở cells)")
            elif c["cell"] in prop_p:
                out.append(f"  = ô {c['cell']} đã ghi ở _proposed_cells (chưa hiệu lực — chờ người chốt KPI / ngân sách)")
            else:
                out.append(f"  + ô đề xuất {c['cell']} (DRAFT, cần người chốt)")
    # ---- ASA
    asa = draft.get("asa") or {}
    if asa:
        out.append("== ASA")
        ctl = asa_ctl or {}
        camps = {str(c.get("campaign_id")): c for c in ctl.get("campaigns") or []}
        for c in asa.get("campaigns") or []:
            h = camps.get(c["campaign_id"])
            if h is None:
                out.append(f"  + camp {c['campaign_id']} '{c['name_hint']}' ({c['market']}): {c['type']}"
                           + (" mixed" if c["mixed"] else "") + (f" key_content {c['key_content']}" if c["key_content"] else ""))
                continue
            diffs = []
            if str(h.get("type") or "").upper() != str(c["type"] or "").upper():
                diffs.append(f"type control {h.get('type')} · nháp {c['type']} ({c['_type_why']})")
            if bool(h.get("mixed")) != bool(c["mixed"]):
                diffs.append(f"mixed control {bool(h.get('mixed'))} · nháp {c['mixed']}")
            if (h.get("key_content") or None) != c["key_content"]:
                diffs.append(f"key_content control {h.get('key_content')} · nháp {c['key_content']}")
            hg = {str(g.get("ad_group_id")): g for g in h.get("ad_groups") or []}
            for g in c["ad_groups"]:
                x = hg.get(g["ad_group_id"]) or {}
                # so loại HIỆU LỰC của ad group (ghi đè hoặc loại camp) — ghi đè thô phụ thuộc loại camp từng bên
                eff_c = str(x.get("type_override") or h.get("type") or "").upper() or None
                eff_d = g["type_override"] or c["type"]
                if eff_c != eff_d:
                    diffs.append(f"ad group '{g['name_hint']}' loại control {eff_c} · nháp {eff_d}")
                if (x.get("key_content") or None) != g["key_content"]:
                    diffs.append(f"ad group '{g['name_hint']}' key_content control {x.get('key_content')} · "
                                 f"nháp {g['key_content']}")
            if diffs:
                out.append(f"  ≠ camp {c['campaign_id']} '{c['name_hint']}': " + "; ".join(diffs))
            else:
                out.append(f"  = camp {c['campaign_id']} '{c['name_hint']}'")
        st = ctl.get("structure") or {}
        for m, v in ((asa.get("structure") or {}).get("markets") or {}).items():
            h = (st.get("markets") or {}).get(m)
            if h is None:
                out.append(f"  + structure.markets.{m} (allow_create false — người chốt)")
            else:
                flags = {k: bool(h.get(k, False)) for k in ("allow_create", "allow_split", "allow_cross_negative")}
                out.append(("  = " if not any(flags.values()) else "  ≠ ")
                           + f"structure.markets.{m}: control {flags} · nháp tất cả false (chờ người chốt)")
        td = (asa.get("structure") or {}).get("template_default") or {}
        htd = {k: v for k, v in (st.get("template_default") or {}).items() if not str(k).startswith("_")}
        out.append(("  = " if htd == td else ("  + " if not htd else "  ≠ ")) + f"structure.template_default nháp {td}"
                   + (f" · control {htd}" if htd and htd != td else ""))
    return out


# ------------------------------------------------------------------------------------------------ CLI
def write_draft(draft: dict, specs_dir: Path) -> Path:
    """Chỉ ghi structure_draft.json — không bao giờ đụng control / product_core."""
    p = Path(specs_dir) / DRAFT_NAME
    assert p.name == DRAFT_NAME and p.name not in (UAC_CONTROL, ASA_CONTROL, CORE_NAME)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(draft, ensure_ascii=False, indent=1) + "\n")
    return p


def summary(draft: dict) -> list[str]:
    out = [f"Nháp khai báo cấu trúc {draft['product']} ({draft['_built']}, mạng {draft['network']}) — DRAFT"]
    pce = draft["product_core_extension"]
    out.append(f"- product_core: {len(pce['content_themes'])} content theme ("
               + ", ".join(t["name"] for t in pce["content_themes"]) + f"); seeds {sum(len(v) for v in pce['seeds'].values())}"
               " cặp luật × thị trường")
    uac = draft.get("uac") or {}
    if uac:
        n_ag = sum(len(c["ad_groups"]) for c in uac["campaigns"])
        n_kc = sum(1 for c in uac["campaigns"] for g in c["ad_groups"] if g["key_content"] or g["mixed"])
        out.append(f"- UAC: {len(uac['campaigns'])} camp, {n_ag} ad group ({n_kc} suy được key content / mixed); "
                   f"ignore {len(uac['ignore'])}; unmanaged_assign {len(uac['unmanaged_assign'])}; "
                   f"ô đề xuất {len(uac['cells_add'])}")
    asa = draft.get("asa") or {}
    if asa:
        by = defaultdict(int)
        for c in asa["campaigns"]:
            by[(c["type"] or "?") + (" (trộn)" if c["mixed"] else "")] += 1
        out.append(f"- ASA: {len(asa['campaigns'])} camp có chi — " + ", ".join(f"{k} {v}" for k, v in sorted(by.items()))
                   + f"; đề xuất {len(asa['proposals'])}")
    for g in draft.get("data_gaps") or []:
        out.append(f"- thiếu dữ liệu: {g}")
    return out


def main(argv: Optional[list[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Dựng nháp khai báo cấu trúc camp (UAC + ASA Autopilot) — chỉ DRAFT")
    ap.add_argument("--product", help="mã sản phẩm (config/projects.json)")
    ap.add_argument("--network", choices=("uac", "asa", "both"), default="both")
    ap.add_argument("--write", action="store_true", help="ghi product-info/ua-campaign-specs/structure_draft.json")
    ap.add_argument("--json", action="store_true", help="in nguyên bản nháp")
    ap.add_argument("--diff", action="store_true", help="in khác biệt so với control + product_core hiện tại")
    ap.add_argument("--today", help="ngày chạy YYYY-MM-DD (mặc định hôm nay)")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not a.product:
        print("Thiếu --product <MÃ> (không lùi về sản phẩm mặc định).", file=sys.stderr)
        return 2
    try:
        today = date.fromisoformat(a.today) if a.today else date.today()
        code = a.product.strip().upper()
        draft = build_draft(code, network=a.network, today=today)
        ctx = ctx_live(code, today)
    except DraftError as e:
        print(f"Lỗi: {e}", file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps(draft, ensure_ascii=False, indent=1))
    else:
        print("\n".join(summary(draft)))
    if a.diff:
        print("\n".join(diff_report(draft, uac_ctl=_read_opt(ctx.specs_dir / UAC_CONTROL),
                                    asa_ctl=_read_opt(ctx.specs_dir / ASA_CONTROL),
                                    core_raw=_read_opt(ctx.specs_dir / CORE_NAME))))
    if a.write:
        p = write_draft(draft, ctx.specs_dir)
        print(f"Đã ghi {ctx.rel(p)} (DRAFT — control không bị đụng)")
    return 0


# ------------------------------------------------------------------------------------------------ selftest
def _w_csv(path: Path, header: list[str], rows: list[list[Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)


def _w_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")


def _fixture(root: Path) -> None:
    """Sản phẩm giả ZZ (thị trường M1, M2; ngôn ngữ đích giả 'xx'; app anh em YY) — mọi file ZZ dưới gốc tạm."""
    acct, other_acct = "1112223334", "9998887776"
    _w_json(root / "config" / "projects.json", {"projects": {
        "ZZ": {"name": "Zed", "active": True, "markets": ["M1", "M2"], "taxonomy": {"language": "xx", "line": "lookup"},
               "brand_tokens": ["zeebrand"], "google_ads_customer_id": acct, "play_package": "com.zz.app",
               "asc_app_id": "999", "asa_org_id": "1"},
        "YY": {"name": "Why", "active": True, "markets": ["M1"], "brand_tokens": ["whybrand"]}}})
    _w_json(root / "config" / "asa_portfolio.json", {
        "owner_brand_aliases": {"ZZ": "zeebrand", "YY": "whybrand"},
        "sibling_brand_aliases": {"YY": r"zeebrand\s*plus"}, "rival_brand_terms": r"rivalapp|otherdict"})
    _w_json(root / "config" / "product_core_seeds.json", {"language_names": {"xx": {"en": ["xlang"], "vi": ["tiếng x"]}},
                                                          "lines": {}})
    _w_json(root / "config" / "content_theme_seeds.json", {
        "schema_version": 1,
        "themes": [
            {"name": "quiz", "label": "Luyện đề", "lines": ["*"], "target_languages": ["xx"],
             "terms": {"*": ["quiz"], "vi": ["luyện đề"], "en": ["practice exam"]}, "compatible_with": ["lookup", "ghost"],
             "number_whitelist": ["Q1"]},
            {"name": "glyph", "label": "Hệ chữ", "lines": ["*"], "target_languages": ["xx"],
             "terms": {"en": ["glyph"], "vi": ["chữ x"]}, "compatible_with": ["lookup"]},
            {"name": "talk", "label": "Hội thoại", "lines": ["*"], "target_languages": ["*"], "terms": {"*": ["TK"]},
             "case_sensitive": True, "compatible_with": []},
            {"name": "learn", "label": "Học {lang}", "lines": ["*"], "target_languages": ["*"],
             "terms": {"en": ["learn {lang}"], "vi": ["học {lang}"], "ko": ["{lang} 공부"]},
             "name_hints": {"vi": ["học từ"]}, "compatible_with": ["quiz"]},
            {"name": "ghost", "label": "Không bằng chứng", "lines": ["*"], "target_languages": ["*"],
             "terms": {"en": ["ghostterm"]}},
            {"name": "other", "label": "Ngôn ngữ đích khác", "lines": ["*"], "target_languages": ["yy"],
             "terms": {"en": ["glyph"]}},
            {"name": "lookup", "label": "Trùng chủ đề cốt lõi", "lines": ["*"], "target_languages": ["*"],
             "terms": {"en": ["lookup"]}},
            {"name": "rival", "label": "Tên đối thủ", "lines": ["*"], "target_languages": ["*"],
             "terms": {"en": ["rivalapp", "badword"]}}],
        "core_name_hints": {"lookup": {"*": ["lkp"]}},
        "mixed_name_patterns": ["(?<![a-z])best"],
        "name_prefix_languages": {"EN": "en", "VI": "vi"},
        "lang_detect": {"id_words": ["kamus"], "zh_hant_markets": ["M2"], "single_language_min_share": 0.8},
        "uac": {"window_days": 60, "recent_days": 30, "assign_recent_spend_days": 28},
        "asa_type": {"window_days": 90, "recent_days": 30, "single_min_share": 0.6, "mixed_min_share": 0.25,
                     "key_content_min_share": 0.6},
        "seeds": {"window_days": 90, "min_installs": 1, "max_per_market": 10}})
    _w_json(root / "config" / "seasonal_calendar.json", {"markets": {"M1": [
        {"ten_moc": "QUIZ kỳ 12 tại M1", "ngay_bat_dau": "2026-12-06", "ngay_ket_thuc": "2026-12-06"},
        {"ten_moc": "Lễ khác", "ngay_bat_dau": "2026-11-20", "ngay_ket_thuc": "2026-11-20"}]}})
    specs = root / "products" / "ZZ" / "product-info" / SPECS_SUB
    _w_json(specs / CORE_NAME, {
        "product": "ZZ", "schema_version": 1, "status": "DRAFT", "_sources": ["selftest"],
        "core_themes": [{"name": "lookup", "terms": {"en": ["lookup"], "vi": ["tra cứu"]}}],
        "protected_keywords": [{"id": "lookup-en", "pattern": r"(?<!\w)xlang\s+lookup(?!\w)", "match": "regex",
                                "markets": ["M1"], "theme": "lookup", "never": ["pause"]}],
        "forbidden_terms": [{"pattern": r"\bbadword\b", "scope": ["uac_text", "asa_harvest"], "why": "chữ cấm giả"}]})
    plan = [{"month": "2026-11", "kpi_cpi": 1000, "monthly_budget": 900000},
            {"month": "2026-12", "kpi_cpi": 1000, "monthly_budget": 900000}]
    _w_json(specs / UAC_CONTROL, {
        "product": "ZZ", "schema_version": 1, "mode": "SHADOW", "currency": "VND", "accounts": [{"customer_id": acct}],
        "cells": [{"cell": "M1|android|install", "market": "M1", "platform": "android", "objective": "install",
                   "cpi_definition": "google_install_conversions", "plan": plan},
                  {"cell": "M2|android|install", "market": "M2", "platform": "android", "objective": "install",
                   "cpi_definition": "google_install_conversions", "plan": plan}],
        "campaigns": [{"campaign_id": "100", "customer_id": acct, "app_id": "com.zz.app", "cell": "M1|android|install"},
                      {"campaign_id": "200", "customer_id": acct, "app_id": "com.zz.app", "cell": "M2|android|install"}],
        "season_events": ["QUIZ kỳ 12 tại M1", "Lễ khác"]})
    _w_json(specs / ASA_CONTROL, {"product": "ZZ", "network": "asa", "kpi_cpi": 1.0, "currency": "USD"})
    g = root / "products" / "ZZ" / "Raw Data" / "UA" / "Paid Ads" / "Google Ads"
    sh = ["campaign.id", "campaign.name", "campaign.status", "campaign.servingStatus", "campaign.primaryStatus",
          "campaign.targetCpa.targetCpaMicros", "campaign.startDateTime", "campaign.endDateTime",
          "campaign.appCampaignSetting.appId", "campaign.appCampaignSetting.appStore", "campaignBudget.amountMicros",
          "geo_countries", "camp_country", "app_id"]
    gp, ap = "GOOGLE_APP_STORE", "com.zz.app"
    _w_csv(g / f"google_ads_campaign_settings_{acct}_ZZ_2026-11-07.csv", sh, [
        ["100", "M1_ZZ_core", "ENABLED", "SERVING", "ELIGIBLE", "900", "2026-01-01 00:00:00", "", ap, gp, "30000", "M1", "M1", ap],
        ["200", "M2_ZZ_core", "ENABLED", "SERVING", "ELIGIBLE", "900", "2026-01-01 00:00:00", "", ap, gp, "30000", "M2", "M2", ap],
        ["300", "M1_ZZ_old_ab", "ENABLED", "ENDED", "ENDED", "900", "2023-12-01 00:00:00", "2024-01-01 23:59:59", ap, gp,
         "30000", "M1", "M1", ap],
        ["400", "M1_ZZ_Quiz 6/11", "ENABLED", "SERVING", "LEARNING", "1000", "2026-11-06 09:00:00", "", ap, gp, "30000",
         "M1", "M1", ap],
        ["500", "M1_ZZ_paused", "PAUSED", "SERVING", "PAUSED", "900", "2026-03-01 00:00:00", "", ap, gp, "30000", "M1",
         "M1", ap],
        ["600", "M1_ZZ_ancient", "PAUSED", "SERVING", "PAUSED", "900", "2020-03-01 00:00:00", "", ap, gp, "30000", "M1",
         "M1", ap],
        ["700", "M1_other_app", "ENABLED", "SERVING", "ELIGIBLE", "900", "2026-11-01 00:00:00", "", "com.other", gp,
         "30000", "M1", "M1", "com.other"]])
    _w_csv(g / f"google_ads_campaign_settings_{other_acct}_ZZ_2026-11-07.csv", sh, [
        ["800", "M1_ZZ_otheracct", "ENABLED", "SERVING", "ELIGIBLE", "900", "2026-11-01 00:00:00", "", ap, gp, "30000",
         "M1", "M1", ap]])
    dh = ["segments.date", "campaign.id", "adGroup.id", "adGroup.name", "segments.adNetworkType", "metrics.costMicros",
          "metrics.conversions"]
    rows = []
    for d in ("2026-10-20", "2026-11-01", "2026-11-06"):
        rows += [[d, "100", "1001", "EN - Quiz", "SEARCH", "5000", "5"],
                 [d, "100", "1002", "VI - Glyph Lookup", "SEARCH", "3000", "3"],
                 [d, "100", "1003", "EN Best", "SEARCH", "4000", "4"],
                 [d, "100", "1004", "EN - Video", "YOUTUBE", "1000", "1"],
                 [d, "100", "1005", "VI - Học từ mới", "SEARCH", "1000", "1"],
                 [d, "100", "1006", "EN - TK chat", "SEARCH", "1000", "1"],
                 [d, "100", "1007", "EN - tk thường", "SEARCH", "1000", "1"],
                 [d, "200", "2001", "Quiz", "SEARCH", "2000", "2"],
                 [d, "200", "2002", "Lkp 2", "SEARCH", "2000", "2"]]
    rows += [["2026-11-06", "400", "4001", "Quiz", "SEARCH", "30000", "20"],
             ["2026-10-01", "500", "5001", "Quiz", "SEARCH", "100", "1"]]
    _w_csv(g / f"google_ads_adgroup_network_daily_{acct}_ZZ_2026-09-08_2026-11-06.csv", dh, rows)
    # file cũ chồng ngày 2026-10-20 với số khác — file kết thúc muộn hơn phải thắng khi khử trùng
    _w_csv(g / f"google_ads_adgroup_network_daily_{acct}_ZZ_2026-09-01_2026-10-25.csv", dh,
           [["2026-10-20", "100", "1001", "EN - Quiz", "SEARCH", "999999", "9"]])
    _w_csv(g / f"google_ads_ad_strength_{acct}_ZZ_2026-11-09.csv",
           ["campaign.id", "campaign.name", "adGroup.id", "adGroup.name", "adGroupAd.ad.id", "adGroupAd.status",
            "adGroupAd.adStrength"],
           [["100", "M1_ZZ_core", "1001", "EN - Quiz", "9001", "ENABLED", "GOOD"],
            ["100", "M1_ZZ_core", "1008", "EN - Glyph", "9008", "ENABLED", "POOR"]])
    th = ["asset.id", "asset.textAsset.text", "campaign.id", "field_type", "enabled"]
    trows = [[f"a{i}", t, "100", "HEADLINE", "True"] for i, t in enumerate(
        ["Quiz every day", "Glyph lookup fast", "Learn xlang now", "TK chat with tutor", "Free quiz app",
         "Luyện đề mỗi ngày", "Học tiếng x dễ", "Tra cứu chữ x"])]
    trows += [[f"b{i}", t, "200", "DESCRIPTION", "True"] for i, t in enumerate(
        ["Luyện đề quiz mỗi ngày", "Học tiếng x cùng bạn", "Tra cứu nhanh", "Ai cũng học được", "Đề thi thử miễn phí"])]
    trows += [["c1", "Luyện đề quiz trước kỳ thi", "400", "HEADLINE", "True"],
              ["c2", "badword quiz", "100", "HEADLINE", "False"]]
    _w_csv(g / f"google_ads_asset_content_{acct}_ZZ_2026-11-09.csv", th, trows)
    c = root / "products" / "ZZ" / "Raw Data" / "UA" / "Paid Ads" / "Cleaned"
    camps = [("11", "M1_ZZ_Brand", "M1", "Brand"), ("12", "M1_ZZ_Mix", "M1", "Other"), ("13", "M1_ZZ_Disco", "M1", "Discovery"),
             ("14", "M1_ZZ_Quiz", "M1", "Category"), ("15", "M1_ZZ_Comp", "M1", "Competitor"), ("16", "M9_ZZ_X", "M9", "Other"),
             ("17", "M1_ZZ_zero", "M1", "Other")]
    crow = []
    for d in ("2026-10-01", "2026-11-06"):
        for cid, nm, mk, lab in camps:
            crow.append([d, cid, nm, mk, lab, "0" if cid == "17" else "10", "5"])
    _w_csv(c / "asa_campaign_daily_usd_ZZ_2026-08-01_2026-11-06.csv",
           ["date", "campaignId", "campaignName", "market", "loai_campaign", "spend", "installs"], crow)
    ags = [("11", "111", "brand"), ("12", "121", "Best mix"), ("13", "131", "Automated"), ("14", "141", "Quiz N1"),
           ("14", "142", "Lookup"), ("15", "151", "comp"), ("16", "161", "x")]
    arow = [[d, cid, agid, nm, "10", "5"] for d in ("2026-10-01", "2026-11-06") for cid, agid, nm in ags]
    _w_csv(c / "asa_adgroup_daily_usd_ZZ_2026-08-01_2026-11-06.csv",
           ["date", "campaignId", "adGroupId", "adGroupName", "spend", "installs"], arow)
    kws = [("11", "111", "zeebrand", 10, 50), ("12", "121", "zeebrand app", 5, 5), ("12", "121", "quiz app", 5, 5),
           ("14", "141", "quiz n1", 8, 5), ("14", "141", "quiz test", 2, 1), ("14", "142", "xlang lookup", 2, 4),
           ("14", "142", "xlang lookup online", 0.5, 0), ("14", "142", "zeebrand xlang lookup", 0.5, 3),
           ("15", "151", "rivalapp", 4, 2), ("15", "151", "zeebrand plus", 1, 1), ("16", "161", "quiz", 1, 1)]
    _w_csv(c / "asa_api_keywords_ZZ_2026-08-01_2026-11-06.csv",
           ["date", "campaignId", "adGroupId", "keyword", "matchType", "spend", "installs"],
           [["2026-11-01", cid, ag, k, "EXACT", sp, i] for cid, ag, k, sp, i in kws])
    _w_csv(root / "products" / "ZZ" / "Raw Data" / "UA" / "Paid Ads" / "ASA" / "asa_change_history_1_ZZ_2026-05-01_2026-11-05.csv",
           ["event_ts_utc", "event_date", "user_type", "entity_type", "entity_id", "campaign_id", "field", "old_value",
            "new_value"],
           [["2026-10-26T01:00:00", "2026-10-26", "CUSTOMER", "Campaign", "12", "12", "status", "ENABLED", "PAUSED"]])


def selftest() -> int:  # noqa: C901 — một kịch bản dài, đọc từ trên xuống
    ok_n = fail_n = 0

    def chk(name: str, cond: bool, extra: Any = "") -> None:
        nonlocal ok_n, fail_n
        if cond:
            ok_n += 1
        else:
            fail_n += 1
            print(f"  ĐỎ  {name}" + (f" — {extra}" if extra != "" else ""))

    today = date(2026, 11, 12)
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        _fixture(root)
        specs = root / "products" / "ZZ" / "product-info" / SPECS_SUB
        before = {p.name: p.read_bytes() for p in specs.iterdir()}
        d = build_draft("ZZ", root=root, today=today)
        chk("S1 nháp DRAFT đúng sản phẩm", d["_status"] == "DRAFT" and d["product"] == "ZZ" and d["network"] == "both")
        # ---- UAC
        uac = d["uac"]
        camps = {c["campaign_id"]: c for c in uac["campaigns"]}
        ag = {g["ad_group_id"]: g for c in uac["campaigns"] for g in c["ad_groups"]}
        chk("S2 camp được quản + camp gán tải có mặt, camp app khác / tài khoản khác không",
            set(camps) == {"100", "200", "400"}, sorted(camps))
        chk("S2a key content từ tên + ngôn ngữ theo tiền tố (camp nhiều ngôn ngữ)",
            ag["1001"]["key_content"] == ["quiz"] and ag["1001"]["language"] == "en"
            and "tiền tố" in ag["1001"]["_language_source"], ag["1001"])
        chk("S2b nhiều chủ đề theo thứ tự trong tên, chủ đề cốt lõi cũng nhận",
            ag["1002"]["key_content"] == ["glyph", "lookup"] and ag["1002"]["language"] == "vi", ag["1002"])
        chk("S2c tên 'Best' → mixed, không key content", ag["1003"]["mixed"] is True and ag["1003"]["key_content"] is None)
        chk("S2d không suy được → _todo, không khai bừa",
            ag["1004"]["key_content"] is None and not ag["1004"]["mixed"] and "_todo" in ag["1004"])
        chk("S2e gợi ý tên (name_hints) nhận chủ đề", ag["1005"]["key_content"] == ["learn"], ag["1005"])
        chk("S2f chủ đề phân biệt hoa thường: 'TK' trúng, 'tk' không",
            ag["1006"]["key_content"] == ["talk"] and ag["1007"]["key_content"] is None, (ag["1006"], ag["1007"]))
        chk("S2g ad group 0 chi (chỉ có ở ad strength) vẫn liệt kê",
            "1008" in ag and ag["1008"]["_evidence"]["spend_window"] == 0 and ag["1008"]["key_content"] == ["glyph"])
        chk("S2h khử trùng: file kết thúc muộn hơn thắng", ag["1001"]["_evidence"]["spend_window"] == 15000,
            ag["1001"]["_evidence"])
        chk("S3 camp một ngôn ngữ theo chữ đang bật + gợi ý tên chủ đề cốt lõi",
            ag["2001"]["language"] == "vi" and "cấp camp" in ag["2001"]["_language_source"]
            and ag["2002"]["key_content"] == ["lookup"] and camps["200"]["text_languages"] == ["vi"], ag["2002"])
        chk("S3a text_languages camp nhiều ngôn ngữ", camps["100"]["text_languages"] == ["en", "vi"],
            camps["100"]["text_languages"])
        chk("S4 ENDED → ignore", [i["campaign_id"] for i in uac["ignore"]] == ["300"], uac["ignore"])
        chk("S4a camp mới đang chạy → unmanaged_assign ô core cùng thị trường",
            uac["unmanaged_assign"] == {"400": "M1|android|install"} and camps["400"]["handling"] == "unmanaged_assign")
        chk("S4b camp dừng có chi gần đây chỉ ghi nhận; camp dừng lâu chỉ đếm",
            [k["campaign_id"] for k in uac["unmanaged_known"]] == ["500"] and uac["_unmanaged_paused_old"].startswith("1 "),
            (uac["unmanaged_known"], uac["_unmanaged_paused_old"]))
        cell = (uac["cells_add"] or [{}])[0]
        chk("S5 đề xuất ô thematic từ camp gán tải mang một chủ đề",
            cell.get("cell") == "M1|android|install_quiz" and cell.get("parent_cell") == "M1|android|install"
            and cell.get("segment_kind") == "key_content" and cell.get("on_end") == "pause", cell)
        pl = {p["month"]: p for p in cell.get("plan") or []}
        chk("S5a end_after từ lịch mùa vụ khớp chủ đề; ngân sách = ngân sách ngày × ngày phục vụ",
            cell.get("end_after") == "2026-12-06" and pl.get("2026-11", {}).get("monthly_budget") == 750000
            and pl.get("2026-12", {}).get("monthly_budget") == 180000 and pl["2026-11"]["kpi_cpi"] == 1000, pl)
        chk("S5b mọi số kinh doanh mang _todo; cảnh báo dưới 50 × tCPA",
            "_todo" in cell and all("_todo" in p for p in pl.values()) and all("_warn" in p for p in pl.values()))
        # ---- product_core
        pce = d["product_core_extension"]
        ct = {t["name"]: t for t in pce["content_themes"]}
        chk("S6 chủ đề: có bằng chứng giữ; không bằng chứng / khác ngôn ngữ đích / trùng chủ đề cốt lõi bỏ",
            set(ct) == {"quiz", "glyph", "talk", "learn"}, sorted(ct))
        chk("S6a thuật ngữ chưa có bằng chứng sang _unverified_terms",
            ct["quiz"]["terms"].get("*") == ["quiz"] and ct["quiz"]["terms"].get("vi") == ["luyện đề"]
            and ct["quiz"]["_unverified_terms"] == {"en": ["practice exam"]}, ct["quiz"])
        chk("S6b {lang} thay bằng tên ngôn ngữ đích; ngôn ngữ thiếu tên bị bỏ có ghi",
            ct["learn"]["terms"].get("vi") == ["học tiếng x"] and ct["learn"]["terms"].get("en") == ["learn xlang"]
            and ct["learn"]["label"] == "Học tiếng x", ct["learn"])
        chk("S6c case_sensitive giữ; 'Ai cũng học được' không là bằng chứng của 'TK'",
            ct["talk"].get("case_sensitive") is True and ct["talk"]["terms"] == {"*": ["TK"]})
        chk("S6d season_events của chủ đề lấy từ control", ct["quiz"].get("season_events") == ["QUIZ kỳ 12 tại M1"],
            ct["quiz"].get("season_events"))
        chk("S6e compatible_with chỉ giữ tên có trong nháp; tên ứng viên bị bỏ ghi lại",
            ct["quiz"]["compatible_with"] == ["lookup"] and ct["quiz"].get("_dropped_compatible") == ["ghost"],
            ct["quiz"])
        notes = " | ".join(pce["_notes"])
        chk("S6f ghi chú: trùng chủ đề cốt lõi + không bằng chứng + tên đối thủ",
            "'lookup' trùng tên chủ đề cốt lõi" in notes and "'ghost'" in notes and "'rival'" in notes, notes)
        chk("S7 seeds: keyword có chi + install khớp pattern, bỏ brand chủ / 0 install",
            pce["seeds"] == {"lookup-en": {"M1": ["xlang lookup"]}}, pce["seeds"])
        merged = json.loads((specs / CORE_NAME).read_text(encoding="utf-8"))
        merged["schema_version"] = 2
        merged["content_themes"] = pce["content_themes"]
        merged["content_theme_rules"] = pce["content_theme_rules"]
        for r in merged["protected_keywords"]:
            if r["id"] in pce["seeds"]:
                r["seeds"] = pce["seeds"][r["id"]]
        projects = _read_json(root / "config" / "projects.json")
        portfolio = _read_json(root / "config" / "asa_portfolio.json")
        errs, _w = PC.validate(merged, projects, portfolio, "ZZ")
        chk("S7a nháp ghép vào product_core v2 qua kiểm hợp lệ của lõi (0 lỗi)", errs == [], errs)
        # ---- ASA
        asa = d["asa"]
        ac = {c["campaign_id"]: c for c in asa["campaigns"]}
        chk("S8 camp 0 chi không liệt kê", "17" not in ac and len(ac) == 6, sorted(ac))
        chk("S8a brand chủ ≥ 60% → BRAND", ac["11"]["type"] == "BRAND" and not ac["11"]["mixed"], ac["11"]["_type_why"])
        chk("S8b hai loại cùng ≥ 25% → mixed", ac["12"]["mixed"] is True, ac["12"]["_type_why"])
        chk("S8c ad group search match có chi → DISCOVERY",
            ac["13"]["type"] == "DISCOVERY" and ac["13"]["ad_groups"][0]["search_match"] is True)
        g142 = next(g for g in ac["14"]["ad_groups"] if g["ad_group_id"] == "142")
        chk("S8d key content camp theo tỉ trọng chi keyword; ad group keyword bảo vệ → ghi đè ADVANTAGE",
            ac["14"]["key_content"] == "quiz" and ac["14"]["type"] == "CATEGORY" and g142["type_override"] == "ADVANTAGE",
            (ac["14"]["_type_why"], g142))
        chk("S8e keyword đối thủ → COMPETITOR; brand anh em bị bỏ khỏi tỉ trọng",
            ac["15"]["type"] == "COMPETITOR" and not ac["15"]["mixed"], ac["15"]["_type_why"])
        chk("S8f thị trường ngoài phạm vi đánh dấu", ac["16"]["in_market_scope"] is False
            and "M9" in asa["structure"].get("_out_of_scope", {}))
        chk("S8g change history: trạng thái gần nhất của camp", "ENABLED→PAUSED" in str(ac["12"]["status_last_change"]))
        mk = asa["structure"]["markets"]
        chk("S9 thị trường khai đủ nhưng không mở gì + _todo (quyết định kinh doanh)",
            set(mk) == {"M1", "M2"} and all(not v["allow_create"] and not v["allow_split"] and not v["allow_cross_negative"]
                                            and "_todo" in v for v in mk.values()))
        chk("S9a khuôn: COMPETITOR required khi có chi đối thủ",
            asa["structure"]["template_default"]["COMPETITOR"] == "required")
        # ---- ghi + so sánh
        p = write_draft(d, specs)
        after = {q.name: q.read_bytes() for q in specs.iterdir() if q.name != DRAFT_NAME}
        chk("S10 --write chỉ ghi structure_draft.json; control / product_core không đổi",
            p.name == DRAFT_NAME and after == before and _read_json(p)["_status"] == "DRAFT")
        uac_ctl = _read_json(specs / UAC_CONTROL)
        rep = diff_report(d, uac_ctl=uac_ctl, asa_ctl=_read_json(specs / ASA_CONTROL),
                          core_raw=_read_json(specs / CORE_NAME))
        txt = "\n".join(rep)
        chk("S11 diff trước khi khai: ad group / ignore / gán tải / ô đề xuất / camp ASA / theme đều '+'",
            "+ 100 ad group 1001" in txt and "+ ignore 300" in txt and "+ unmanaged_assign 400" in txt
            and "+ ô đề xuất M1|android|install_quiz" in txt and "+ camp 11" in txt and "+ content theme 'quiz'" in txt
            and "? 100 ad group 1004" in txt, txt[:600])
        for c in uac_ctl["campaigns"]:
            dc = camps[c["campaign_id"]]
            c["text_languages"] = dc["text_languages"]
            c["ad_groups"] = [{"ad_group_id": g["ad_group_id"], "language": g["language"],
                               **({"mixed": True} if g["mixed"] else {"key_content": g["key_content"]})}
                              for g in dc["ad_groups"] if g["key_content"] or g["mixed"]]
        uac_ctl["ignore"] = ["300"]
        uac_ctl["unmanaged_assign"] = {"400": "M1|android|install"}
        uac_ctl["_proposed_cells"] = [{"cell": "M1|android|install_quiz"}]
        txt2 = "\n".join(diff_report(d, uac_ctl=uac_ctl, asa_ctl=None, core_raw=merged))
        chk("S11a diff sau khi khai: '=' cho phần đã khai, ô đề xuất nằm ở _proposed_cells",
            "= 100: 6 ad group khớp" in txt2 and "= ignore 300" in txt2 and "= unmanaged_assign 400" in txt2
            and "_proposed_cells" in txt2 and "= content theme 'quiz'" in txt2 and "= seeds lookup-en.M1" in txt2
            and "+ 100 ad group" not in txt2, txt2[:800])
        uac_ctl["campaigns"][0]["ad_groups"][0]["key_content"] = ["glyph"]
        txt3 = "\n".join(diff_report(d, uac_ctl=uac_ctl, asa_ctl=None, core_raw=merged))
        chk("S11b diff báo '≠' khi control khai khác nháp", "≠ 100 ad group 1001" in txt3)
        # ---- mạng / lỗi khai báo
        du = build_draft("ZZ", root=root, today=today, network="uac")
        da = build_draft("ZZ", root=root, today=today, network="asa")
        chk("S12 --network chỉ dựng phần được chọn", du["asa"] == {} and du["uac"] and da["uac"] == {} and da["asa"])
        for bad, why in (("QQ", "chưa khai"), ("", "thiếu")):
            try:
                build_draft(bad, root=root, today=today)
                chk(f"S13 mã '{bad}' → DraftError", False)
            except DraftError as e:
                chk(f"S13 mã '{bad}' → DraftError", why in str(e), str(e))
        (root / "config" / "content_theme_seeds.json").unlink()
        try:
            build_draft("ZZ", root=root, today=today)
            chk("S13a thiếu content_theme_seeds.json → DraftError", False)
        except DraftError as e:
            chk("S13a thiếu content_theme_seeds.json → DraftError", "content_theme_seeds" in str(e))
    # ---- nhận ngôn ngữ chữ
    ld = {"id_words": ["kamus"], "zh_hant_markets": ["M2"]}
    chk("S14 nhận ngôn ngữ theo chữ viết",
        detect_lang("ひらがな表", "M1", ld) == "ja" and detect_lang("字典", "M2", ld) == "zh-Hant"
        and detect_lang("字典", "M1", ld) == "zh-Hans" and detect_lang("Học mỗi ngày", "M1", ld) == "vi"
        and detect_lang("Kamus offline", "M1", ld) == "id" and detect_lang("Learn fast", "M1", ld) == "en"
        and detect_lang("사전", "M1", ld) == "ko")
    chk("S14a tiền tố tên → ngôn ngữ", name_prefix_lang("EN - Quiz", {"EN": "en"}) == ("en", "EN")
        and name_prefix_lang("Quiz - EN", {"EN": "en"}) == (None, None))
    # ---- file hạt giống thật của repo: hợp lệ, không mã / brand sản phẩm
    real = _SCRIPTS.parent / SEEDS_REL[0] / SEEDS_REL[1]
    try:
        rs = _read_json(real)
        txt = real.read_text(encoding="utf-8")
        names = [t.get("name") for t in rs.get("themes") or []]
        good = all(isinstance(n, str) and re.fullmatch(r"[a-z][a-z_]{1,15}", n) for n in names) and len(set(names)) == len(names)
        good = good and all(any(isinstance(v, list) and v for k, v in (t.get("terms") or {}).items()) for t in rs["themes"])
        chk("S15 config/content_theme_seeds.json hợp lệ (tên chủ đề, thuật ngữ)", good, names)
        projects = (_read_json(_SCRIPTS.parent / "config" / "projects.json").get("projects") or {})
        leak = [f"{k}:{t}" for k, v in projects.items() for t in (v.get("brand_tokens") or [])
                if re.search(rf"(?<![A-Za-z]){re.escape(str(t))}(?![A-Za-z])", txt, re.IGNORECASE)]
        leak += [k for k in projects if f'"{k}"' in txt and k not in (rs.get("name_prefix_languages") or {})]
        chk("S15a hạt giống không chứa brand / mã sản phẩm nào", not leak, leak)
    except FileNotFoundError:
        chk("S15 config/content_theme_seeds.json có mặt", False)
    import contextlib
    import io
    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        rc = main([])
    chk("S16 CLI thiếu --product → mã 2, không lùi về sản phẩm mặc định", rc == 2 and "--product" in err.getvalue())
    total = ok_n + fail_n
    print(f"autopilot_structure_draft selftest: {ok_n}/{total} " + ("ĐẠT" if not fail_n else "ĐỎ"))
    return 0 if not fail_n else 1


if __name__ == "__main__":
    sys.exit(main())
