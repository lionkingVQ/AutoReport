#!/usr/bin/env python3
"""Dựng NHÁP đặc tính cốt lõi (product_core.json) cho một sản phẩm — chỉ ghi DRAFT, mỗi mục ghi nguồn.

Vì sao có script này (SPEC Autopilot v2 §A): UAC + ASA Autopilot đọc products/<MÃ>/product-info/ua-campaign-specs/
product_core.json để không bao giờ gỡ keyword / chữ quảng cáo cốt lõi. Phần lớn sản phẩm chưa có tài liệu đặc tính
máy đọc được, nên bản nháp được DỰNG TỪ DỮ LIỆU THẬT của chính sản phẩm:

  1. config/projects.json → `taxonomy.line` (loại sản phẩm), `taxonomy.language` (ngôn ngữ đích), `domain_anchors`,
     `markets`.
  2. config/product_core_seeds.json → thuật ngữ chủ đề theo line × ngôn ngữ chữ (không mã sản phẩm nào).
  3. Keyword Apple Search Ads 90 ngày gần nhất (Raw Data/UA/Paid Ads/Cleaned/asa_api_keywords_<MÃ>_*.csv) → mẫu
     bảo vệ nào thật sự mang install ở thị trường nào (đã trừ brand chủ, đối thủ, app anh em —
     config/asa_portfolio.json).
  4. Chữ asset Google Ads (google_ads_asset_content_*_<MÃ>_<ngày>.csv) của các camp đang khai trong control UAC →
     độ phủ chủ đề hiện tại (bằng chứng, không tự hạ ngưỡng).
  5. knowledge-base/brand/brand-safety.md của sản phẩm (nếu có) + brand safety toàn cục → `forbidden_terms`.

KHÔNG MƯỢN: chỉ đọc file mang mã của chính sản phẩm; thiếu nguồn thì ghi rõ là thiếu. Không bao giờ ghi đè bản FINAL.

    python scripts/product_core_draft.py --product <MÃ>            # in tóm tắt + kiểm, không ghi
    python scripts/product_core_draft.py --product <MÃ> --write    # ghi DRAFT (từ chối nếu file hiện là FINAL)
    python scripts/product_core_draft.py --product <MÃ> --json     # in nguyên bản nháp
    python scripts/product_core_draft.py --selftest                # sản phẩm giả ZZ trong thư mục tạm
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import tempfile
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Optional

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from autopilot_core import product_core as PC  # noqa: E402

SEEDS_REL = ("config", "product_core_seeds.json")
ASA_KW_DIR = ("Raw Data", "UA", "Paid Ads", "Cleaned")
GADS_DIR = ("Raw Data", "UA", "Paid Ads", "Google Ads")
UAC_CONTROL_REL = ("product-info", "ua-campaign-specs", "google_uac_control.json")
_DATED = re.compile(r"_(\d{4}-\d{2}-\d{2})_(\d{4}-\d{2}-\d{2})\.csv$")
_ONE_DATE = re.compile(r"_(\d{4}-\d{2}-\d{2})\.csv$")


class DraftError(RuntimeError):
    """Thiếu khai báo bắt buộc — báo rõ, không lùi về sản phẩm khác."""


def _repo_root() -> Path:
    try:
        from registry import repo_root  # noqa: WPS433
        return repo_root()
    except Exception:  # noqa: BLE001
        return _SCRIPTS.parent


def _read_json(path: Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def _rel(root: Path, p: Path) -> str:
    try:
        return Path(p).resolve().relative_to(Path(root).resolve()).as_posix()
    except ValueError:
        return Path(p).as_posix()


def _f(v: Any) -> float:
    try:
        x = float(str(v).strip() or 0)
        return x if x == x else 0.0
    except ValueError:
        return 0.0


# ------------------------------------------------------------------------------------------- mẫu bảo vệ
def _alt(words: list[str], spaced: bool) -> str:
    out = []
    for w in sorted({PC.norm(x) for x in words if PC.norm(x)}, key=lambda s: (-len(s), s)):
        e = re.escape(w)
        out.append(e.replace(r"\ ", r"\s+") if spaced else e)
    return "|".join(out)


def name_term_pattern(names: list[str], terms: list[str], spec: dict) -> str:
    """Regex '<tên ngôn ngữ> <thuật ngữ>' theo cách ghép của ngôn ngữ chữ (thứ tự, có/không dấu cách)."""
    spaced = bool(spec.get("spaced", True))
    order = spec.get("order", "both")
    n, t = _alt(names, spaced), _alt(terms, spaced)
    if spaced:
        nf = rf"(?<!\w)(?:{n})(?:[\s\-]+[\w\-]+){{0,2}}?[\s\-]+(?:{t})(?!\w)"
        tf = rf"(?<!\w)(?:{t})(?:[\s\-]+[\w\-]+){{0,1}}?[\s\-]+(?:{n})(?!\w)"
    else:
        nf = rf"(?:{n}).{{0,3}}?(?:{t})"
        tf = rf"(?:{t}).{{0,3}}?(?:{n})"
    return {"name_first": nf, "term_first": tf}.get(order, nf + "|" + tf)


def anchor_pattern(anchors: list[str]) -> str:
    parts = []
    for a in sorted({PC.norm(x) for x in anchors if PC.norm(x)}, key=lambda s: (-len(s), s)):
        e = re.escape(a).replace(r"\ ", r"\s+")
        parts.append(rf"(?<!\w){e}(?!\w)" if PC._LATIN_RE.search(a) else e)
    return "|".join(parts)


# ------------------------------------------------------------------------------------------- dữ liệu ASA
def _asa_keyword_rows(root: Path, code: str, today: date, window_days: int) -> tuple[list[dict], dict]:
    """Dòng keyword ASA trong cửa sổ (khử trùng giữa các file chồng nhau: file kết thúc muộn hơn thắng)."""
    d = Path(root, "products", code, *ASA_KW_DIR)
    info: dict = {"files": [], "start": None, "end": None, "dir": _rel(root, d)}
    files = []
    for p in sorted(d.glob(f"asa_api_keywords_{code}_*.csv")) if d.is_dir() else []:
        m = _DATED.search(p.name)
        if m:
            files.append((m.group(2), m.group(1), p))
    if not files:
        return [], info
    files.sort()
    # cuối cửa sổ = ngày dữ liệu muộn nhất ≤ hôm nay (đọc thật, không tin tên file)
    rows_by_key: dict = {}
    max_seen = None
    horizon_start = (today - timedelta(days=window_days * 2)).isoformat()
    for f_end, f_start, p in files:
        if f_end < horizon_start:
            continue
        with p.open(encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                dt = str(r.get("date") or "")[:10]
                if not dt or dt > today.isoformat() or dt < horizon_start:
                    continue
                k = (dt, r.get("campaignId"), r.get("adGroupId"), r.get("keyword"), r.get("matchType"))
                rows_by_key[k] = (r, p.name)
                if max_seen is None or dt > max_seen:
                    max_seen = dt
    if not max_seen:
        return [], info
    end = date.fromisoformat(max_seen)
    start = end - timedelta(days=window_days - 1)
    info["start"], info["end"] = start.isoformat(), end.isoformat()
    kept = [(r, fn) for (dt, *_), (r, fn) in rows_by_key.items() if dt >= info["start"]]
    info["files"] = sorted({fn for _, fn in kept})
    return [r for r, _ in kept], info


def _campaign_markets(root: Path, code: str) -> dict:
    """campaignId → market từ asa_campaign_daily_usd_<MÃ>_*.csv (cột market đã phân loại sẵn)."""
    d = Path(root, "products", code, *ASA_KW_DIR)
    out: dict = {}
    for p in sorted(d.glob(f"asa_campaign_daily_usd_{code}_*.csv")) if d.is_dir() else []:
        try:
            with p.open(encoding="utf-8-sig", newline="") as fh:
                for r in csv.DictReader(fh):
                    cid, mk = str(r.get("campaignId") or ""), str(r.get("market") or "").upper()
                    if cid and mk:
                        out[cid] = mk
        except OSError:
            continue
    return out


def _row_market(r: dict, cmap: dict, markets: set) -> str:
    mk = cmap.get(str(r.get("campaignId") or ""), "")
    if mk:
        return mk
    # dự phòng: tiền tố tên camp ("<TT>_<MÃ>_…"); thị trường ngoài projects vẫn trả về để ghi lý do không bảo vệ
    tok = str(r.get("campaignName") or "").split("_")[0].strip().upper()
    return tok if re.fullmatch(r"(?=[A-Z0-9]*[A-Z])[A-Z0-9]{2,3}", tok) else ""


# ------------------------------------------------------------------------------------------- chữ asset UAC
def _uac_text_evidence(root: Path, code: str, theme_terms: dict) -> dict:
    ctl = Path(root, "products", code, *UAC_CONTROL_REL)
    try:
        cids = [str(c.get("campaign_id")) for c in (_read_json(ctl).get("campaigns") or []) if c.get("campaign_id")]
    except Exception:  # noqa: BLE001
        return {"_note": f"không đọc được {_rel(root, ctl)} — chưa có danh sách camp UAC đang quản"}
    d = Path(root, "products", code, *GADS_DIR)
    latest: dict = {}
    for p in d.glob(f"google_ads_asset_content_*_{code}_*.csv") if d.is_dir() else []:
        m = _ONE_DATE.search(p.name)
        if not m:
            continue
        acct = p.name[len("google_ads_asset_content_"):].split("_")[0]
        if acct not in latest or m.group(1) > latest[acct][0]:
            latest[acct] = (m.group(1), p)
    if not latest:
        return {"_note": "chưa có file chữ asset Google Ads của sản phẩm"}
    rx = [PC._term_regex(t) for v in theme_terms.values() for t in v]
    seen: set = set()
    cov: dict = {c: {"HEADLINE": [0, 0], "DESCRIPTION": [0, 0]} for c in cids}
    for _, p in latest.values():
        with p.open(encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                cid, ft = str(r.get("campaign.id") or ""), str(r.get("field_type") or "").upper()
                if cid not in cov or ft not in cov[cid] or str(r.get("enabled")).lower() not in ("true", "1"):
                    continue
                k = (cid, r.get("asset.id"), ft)
                if k in seen:
                    continue
                seen.add(k)
                txt = PC.norm(r.get("asset.textAsset.text") or r.get("asset.text_asset.text") or "")
                if not txt:
                    continue
                cov[cid][ft][1] += 1
                if any(x.search(txt) for x in rx):
                    cov[cid][ft][0] += 1
    return {"files": sorted(_rel(root, p) for _, p in latest.values()),
            "per_campaign": {c: {f: f"{v[0]}/{v[1]}" for f, v in fv.items()} for c, fv in cov.items()},
            "_doc": "số dòng chữ đang bật mang chủ đề / tổng dòng chữ đang bật, theo camp đang khai trong control UAC"}


# ------------------------------------------------------------------------------------------- nguồn văn bản
def _feature_citations(root: Path, code: str, files: list[str], terms: list[str], label: str, limit: int = 3) -> list[str]:
    rx = [PC._term_regex(t) for t in terms] + ([PC._term_regex(label)] if label else [])
    hits: list[tuple[int, int, int, str]] = []
    for fi, rel in enumerate(files):
        p = Path(root, "products", code, rel)
        if not p.is_file():
            continue
        for i, line in enumerate(p.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
            if any(x.search(PC.norm(line)) for x in rx):
                # tiêu đề / dòng trích dẫn (khai thứ tự ưu tiên, "Core Feature") đứng trước dòng bảng chi tiết
                head = 0 if line.lstrip().startswith(("#", ">")) else 1
                hits.append((head, fi, i, f"products/{code}/{rel}:{i}"))
    out: list[str] = []
    for fi in range(len(files)):  # mỗi file tối đa `limit` dòng — tài liệu định vị không bị tài liệu tính năng lấn
        out += [h[3] for h in sorted(x for x in hits if x[1] == fi)[:limit]]
    return out


def _brand_safety_tokens(root: Path, code: str, rel: str, groups: list[dict]) -> tuple[dict, Optional[str]]:
    """Bảng '| **Nhóm** | a, b, c |' của brand-safety.md → {group: ([token], [dòng])}."""
    p = Path(root, "products", code, rel)
    if not p.is_file():
        return {}, None
    out: dict = {}
    for i, line in enumerate(p.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.strip().startswith("|") else []
        if len(cells) < 2:
            continue
        head = PC.norm(re.sub(r"[*`]", "", cells[0])).rstrip("+")
        g = next((g for g in groups if any(PC.norm(a) == head for a in g.get("heading_aliases") or [])), None)
        if not g:
            continue
        toks = []
        for raw in cells[1].split(","):
            t = PC.norm(raw.strip().strip('"“”'))
            if t and "/" not in t and len(t.split()) <= 3:
                toks.append(t)
        out.setdefault(g["group"], ([], []))
        out[g["group"]][0].extend(toks)
        out[g["group"]][1].append(i)
    return out, f"products/{code}/{rel}"


def _forbidden(root: Path, code: str, seeds: dict) -> list[dict]:
    groups = seeds.get("forbidden_global") or []
    parsed, bs_path = _brand_safety_tokens(root, code, seeds.get("brand_safety_file") or "", groups)
    out = []
    for g in groups:
        pat = g["pattern"]
        src = [g.get("source") or "config/product_core_seeds.json"]
        extra_src = None
        if g["group"] in parsed:
            toks, lines = parsed[g["group"]]
            base = PC._compile(pat)
            add = [t for t in dict.fromkeys(toks) if not base.search(t)]
            if add:
                pat = pat + "|" + "|".join(re.escape(t).replace(r"\ ", r"\s+") for t in add)
            extra_src = f"{bs_path}:{','.join(map(str, lines))} (bảng nhóm cấm" + (
                f"; thêm: {', '.join(add)})" if add else "; đã phủ bởi bộ từ chung)")
        if extra_src:
            src.append(extra_src)
        out.append({"pattern": pat, "scope": list(g.get("scope") or PC.SCOPES), "why": g["why"],
                    "_group": g["group"], "_source": src})
    return out


# ------------------------------------------------------------------------------------------- dựng nháp
def build_draft(code: str, root: Optional[Path] = None, *, today: Optional[date] = None) -> tuple[dict, dict]:
    """Trả (nháp product_core, thông tin dựng). Ném DraftError khi thiếu khai báo bắt buộc."""
    root = Path(root or _repo_root())
    code = str(code or "").strip().upper()
    today = today or date.today()
    projects = _read_json(root / "config" / "projects.json")
    spec = (projects.get("projects") or {}).get(code)
    if not isinstance(spec, dict):
        raise DraftError(f"mã '{code}' chưa khai trong config/projects.json")
    try:
        seeds = _read_json(Path(root, *SEEDS_REL))
    except FileNotFoundError as e:
        raise DraftError("thiếu config/product_core_seeds.json") from e
    tax = spec.get("taxonomy") or {}
    line, target = str(tax.get("line") or ""), str(tax.get("language") or "")
    lseed = (seeds.get("lines") or {}).get(line)
    if not lseed:
        raise DraftError(f"chưa có hạt giống cho taxonomy.line = '{line}' trong config/product_core_seeds.json")
    anchors = [str(a) for a in spec.get("domain_anchors") or [] if str(a).strip()]
    markets = {str(m).upper() for m in spec.get("markets") or []}
    portfolio, pf_warn = PC.load_portfolio(root)
    if any(w.startswith("ERR ") for w in pf_warn):
        raise DraftError(pf_warn[0][4:])
    bf = PC.BrandFilter.from_portfolio(portfolio, code)
    defaults = seeds.get("defaults") or {}
    cand = seeds.get("candidate_rule") or {}
    info: dict = {"warnings": list(pf_warn), "dropped_terms": [], "rules": [], "skipped_rules": []}

    # ---- chủ đề
    theme = lseed["theme"]
    raw_terms = lseed.get("terms") or {}
    star = [x for x in raw_terms.get("*", [])]
    terms: dict = {}
    for lang, lst in raw_terms.items():
        if lang == "*" or str(lang).startswith("_"):
            continue
        terms[lang] = list(lst) + star
    if star and not terms:
        terms["en"] = list(star)
    for lang in list(terms):
        out = []
        for t in terms[lang]:
            for tt in (anchors if t == "{anchors}" else [t]):
                n = PC.norm(tt)
                lab = bf.hit(n)
                if lab:
                    info["dropped_terms"].append(f"{tt} ({lab})")
                elif n and n not in out:
                    out.append(n)
        if out:
            terms[lang] = out
        else:
            terms.pop(lang)
    theme_sources = [f"config/projects.json: {code}.taxonomy.line={line}",
                     f"config/product_core_seeds.json: lines.{line}"]
    kt_path = root / "config" / "keyword_taxonomy.json"
    try:
        kt = (_read_json(kt_path).get(code) or {}).get("themes") or []
    except Exception:  # noqa: BLE001
        kt = []
    for name, rx in kt:
        try:
            crx = PC._compile(rx)
        except re.error:
            continue
        if any(crx.search(t) for lst in terms.values() for t in lst):
            alts = PC.regex_samples(rx)
            rival = [a for a in alts if bf.hit(a)]
            theme_sources.append(f"config/keyword_taxonomy.json: {code}.themes['{name}'] (đối chiếu)" +
                                 (f" — bỏ {', '.join(rival)}: tên đối thủ/app anh em, không bao giờ bảo vệ"
                                  if rival else ""))
            info["dropped_terms"].extend(f"{a} (keyword_taxonomy: tên đối thủ/app anh em)" for a in rival)
    theme_sources += _feature_citations(root, code, seeds.get("feature_files") or [],
                                        [t for lst in terms.values() for t in lst], "")

    # ---- dữ liệu keyword ASA
    win = int(cand.get("window_days", 90))
    min_inst = float(cand.get("min_installs_per_market", 20))
    rows, kinfo = _asa_keyword_rows(root, code, today, win)
    cmap = _campaign_markets(root, code)
    if not rows:
        info["warnings"].append(f"không có keyword Apple Search Ads của {code} trong {win} ngày — chưa dựng được "
                                "keyword bảo vệ từ dữ liệu (protected_keywords để trống)")
    kw_src = (f"products/{code}/{'/'.join(ASA_KW_DIR)}/ ({len(kinfo['files'])} file, {kinfo['start']}..{kinfo['end']})"
              if rows else None)

    def _evaluate(pattern: str) -> dict:
        rx = PC._compile(pattern)
        per: dict = defaultdict(lambda: {"installs": 0.0, "spend_usd": 0.0, "kw": defaultdict(float)})
        excl: dict = defaultdict(float)
        for r in rows:
            kw = PC.norm(r.get("keyword"))
            if not kw or not rx.search(kw):
                continue
            inst = _f(r.get("installs"))
            if bf.owner is not None and bf.owner.search(kw):
                excl[f"{kw} (brand chủ — đã bảo vệ qua asa_portfolio)"] += inst
                continue
            lab = bf.hit(kw)
            if lab:
                excl[f"{kw} ({lab})"] += inst
                continue
            mk = _row_market(r, cmap, markets)
            if not mk:
                continue
            per[mk]["installs"] += inst
            per[mk]["spend_usd"] += _f(r.get("spend"))
            per[mk]["kw"][kw] += inst
        return {"per": per, "excluded": excl}

    def _rule(rid: str, pattern: str, basis: str) -> None:
        ev = _evaluate(pattern)
        keep, dropped = [], {}
        evidence = {}
        for mk, v in sorted(ev["per"].items()):
            top = sorted(v["kw"].items(), key=lambda kv: (-kv[1], kv[0]))[: int(cand.get("max_examples", 6))]
            evidence[mk] = {"installs": int(round(v["installs"])), "spend_usd": round(v["spend_usd"], 2),
                            "keywords": {k: int(round(n)) for k, n in top}}
            if markets and mk not in markets:
                dropped[mk] = "không có trong config/projects.json markets"
            elif v["installs"] < min_inst:
                dropped[mk] = f"install {int(round(v['installs']))} < ngưỡng {int(min_inst)}"
            else:
                keep.append(mk)
        excluded = {k: int(round(n)) for k, n in sorted(ev["excluded"].items(), key=lambda kv: -kv[1])}
        if not keep:
            info["skipped_rules"].append({"id": rid, "why": "không thị trường nào đủ ngưỡng", "evidence": evidence})
            return
        covered = {(mk, k) for mk in keep for k in ev["per"][mk]["kw"]}
        if covered <= seen_kw:
            info["skipped_rules"].append({"id": rid, "why": "mọi keyword khớp đã nằm trong mẫu bảo vệ trước "
                                                         "(chữ viết khác, cùng keyword)", "evidence": evidence})
            return
        seen_kw.update(covered)
        pdef = defaults.get("protected") or {}
        rule = {"id": rid, "pattern": pattern, "match": "regex", "markets": keep, "theme": theme,
                "never": list(pdef.get("never") or ["pause", "negative", "campaign_pause"]),
                "min_enabled_per_market": int(pdef.get("min_enabled_per_market", 1)),
                "bid_floor": dict(pdef.get("bid_floor") or {"x_cpt28": 1.0, "min_usd": None}),
                "max_spend_share_cell": pdef.get("max_spend_share_cell"),
                "escalate_cpi_x_kpi": pdef.get("escalate_cpi_x_kpi"),
                "_source": [basis, kw_src],
                "_evidence_asa_90d": evidence}
        if dropped:
            rule["_markets_not_protected"] = dropped
        if excluded:
            rule["_excluded_keywords_installs"] = excluded
        info["rules"].append(rid)
        rules.append(rule)

    rules: list[dict] = []
    seen_kw: set = set()
    mode = (lseed.get("protect") or {}).get("mode", "none")
    if rows and mode == "name_term":
        names_by_lang = (seeds.get("language_names") or {}).get(target) or {}
        if not names_by_lang:
            info["warnings"].append(f"chưa có tên ngôn ngữ đích '{target}' trong hạt giống — không dựng mẫu "
                                    "'<ngôn ngữ> <chủ đề>'")
        for tl, tspec in (seeds.get("text_languages") or {}).items():
            names = names_by_lang.get(tl)
            tts = terms.get(tl)
            if not names or not tts:
                continue
            pat = name_term_pattern(names, tts, tspec)
            _rule(f"{theme}-{target}-{tl}".lower(), pat,
                  f"config/product_core_seeds.json: language_names.{target}.{tl} × lines.{line}.terms.{tl}")
    elif rows and mode == "anchor" and anchors:
        _rule(f"{theme}-anchor", anchor_pattern(anchors), f"config/projects.json: {code}.domain_anchors")

    # ---- độ phủ chủ đề trên keyword ASA (bằng chứng)
    theme_rx = [PC._term_regex(t) for lst in terms.values() for t in lst]
    asa_theme: dict = defaultdict(lambda: {"keywords": set(), "installs": 0.0})
    for r in rows:
        kw = PC.norm(r.get("keyword"))
        if not kw or bf.hit(kw) or not any(x.search(kw) for x in theme_rx):
            continue
        mk = _row_market(r, cmap, markets)
        if mk:
            asa_theme[mk]["installs"] += _f(r.get("installs"))
            if _f(r.get("installs")) > 0:
                asa_theme[mk]["keywords"].add(kw)
    tdef = defaults.get("theme") or {}
    theme_obj = {
        "name": theme, "terms": terms,
        "uac": json.loads(json.dumps(tdef.get("uac") or {"min_text_assets": {"HEADLINE": 1, "DESCRIPTION": 1},
                                                          "per": "campaign"})),
        "asa": json.loads(json.dumps(tdef.get("asa") or {"min_enabled_keywords_per_market": 1})),
        "_label": lseed.get("label"),
        "_source": theme_sources,
        "_evidence_asa_90d": {mk: {"keywords_with_installs": len(v["keywords"]), "installs": int(round(v["installs"]))}
                              for mk, v in sorted(asa_theme.items())},
        "_evidence_uac_text": _uac_text_evidence(root, code, terms),
    }

    forbidden = _forbidden(root, code, seeds)
    sources = [f"config/projects.json: {code}", "config/product_core_seeds.json", "config/asa_portfolio.json"]
    if kw_src:
        sources.append(kw_src)
    for f in forbidden:
        for s in f["_source"]:
            if s.startswith("products/") and s.split(":")[0] not in sources:
                sources.append(s.split(":")[0])
    draft = {
        "_doc": ("Đặc tính cốt lõi của sản phẩm cho UAC + ASA Autopilot (scripts/autopilot_core/product_core.py). "
                 "BẢN NHÁP do máy dựng từ dữ liệu thật — người chốt rà từng mục rồi đổi status sang FINAL. Sửa file "
                 "này làm đổi mã băm kích hoạt của cả hai engine (về SHADOW, phải KICHHOAT lại)."),
        "_drafted": {"by": "scripts/product_core_draft.py", "date": today.isoformat(),
                     "asa_window": [kinfo.get("start"), kinfo.get("end")], "asa_files": kinfo.get("files"),
                     "candidate_rule": {"window_days": win, "min_installs_per_market": min_inst},
                     "dropped_terms": sorted(set(info["dropped_terms"])),
                     "skipped_rules": info["skipped_rules"]},
        "product": code, "schema_version": PC.SCHEMA_VERSION, "status": "DRAFT",
        "_sources": sources,
        "protected_keywords": rules,
        "core_themes": [theme_obj],
        "forbidden_terms": forbidden,
    }
    errs, warns = PC.validate(draft, projects, portfolio, code)
    info["errors"], info["warnings"] = errs, info["warnings"] + warns
    return draft, info


def _summary(draft: dict, info: dict) -> list[str]:
    code = draft["product"]
    out = [f"Nháp đặc tính cốt lõi {code} — status {draft['status']}"]
    for r in draft["protected_keywords"]:
        ev = r.get("_evidence_asa_90d") or {}
        mk = ", ".join(f"{m} ({ev[m]['installs']} install)" for m in r["markets"] if m in ev)
        out.append(f"  · Keyword bảo vệ '{r['id']}': {mk}")
        for k, n in list((r.get("_excluded_keywords_installs") or {}).items())[:4]:
            out.append(f"      không bảo vệ: {k} — {n} install")
    if not draft["protected_keywords"]:
        out.append("  · Chưa có keyword bảo vệ nào đủ ngưỡng dữ liệu")
    for th in draft["core_themes"]:
        out.append(f"  · Chủ đề '{th['name']}': {sum(len(v) for v in th['terms'].values())} thuật ngữ, "
                   f"{len(th['terms'])} ngôn ngữ ({', '.join(sorted(th['terms']))})")
    out.append(f"  · Chữ cấm: {len(draft['forbidden_terms'])} nhóm")
    for e in info.get("errors") or []:
        out.append(f"  [LỖI] {e}")
    for w in info.get("warnings") or []:
        out.append(f"  [cảnh báo] {w}")
    return out


def write_draft(code: str, draft: dict, root: Optional[Path] = None) -> Path:
    """Ghi DRAFT. Từ chối khi bản hiện có là FINAL (người đã chốt — máy không ghi đè)."""
    path = PC.core_path(code, root)
    if path.exists():
        try:
            cur = _read_json(path)
        except Exception:  # noqa: BLE001
            cur = {}
        if isinstance(cur, dict) and cur.get("status") == "FINAL":
            raise DraftError(f"{path.name} của {code} đang là FINAL (người đã chốt) — máy không ghi đè bản nháp lên")
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(draft, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    tmp.replace(path)
    return path


# ------------------------------------------------------------------------------------------- selftest
def selftest() -> int:
    ok = bad = 0

    def chk(label: str, cond: Any, detail: Any = "") -> None:
        nonlocal ok, bad
        if cond:
            ok += 1
        else:
            bad += 1
            print(f"  FAIL {label}" + (f" — {detail}" if detail != "" else ""))

    # A. hạt giống THẬT: cấu trúc đúng, regex biên dịch, không mã sản phẩm
    seeds = _read_json(Path(_repo_root(), *SEEDS_REL))
    lines = seeds.get("lines") or {}
    chk("hạt giống: có đủ line của taxonomy.json", set(lines) >= {
        k for k in (_read_json(Path(_repo_root(), "config", "taxonomy.json")).get("dimensions", {})
                    .get("line", {}).get("values") or {})}, sorted(lines))
    chk("hạt giống: mỗi line có theme + terms + protect.mode hợp lệ",
        all(v.get("theme") and v.get("terms") and (v.get("protect") or {}).get("mode") in ("name_term", "anchor", "none")
            for v in lines.values()))
    langs = [k for v in lines.values() for k in v["terms"] if k != "*"]
    chk("hạt giống: mã ngôn ngữ đúng dạng", all(PC._LANG_RE.match(k) for k in langs), langs)
    chk("hạt giống: text_languages có order/spaced hợp lệ",
        all(s.get("order") in ("name_first", "term_first", "both") and isinstance(s.get("spaced"), bool)
            for s in (seeds.get("text_languages") or {}).values()))
    try:
        for g in seeds.get("forbidden_global") or []:
            PC._compile(g["pattern"])
        comp = True
    except re.error as e:
        comp = str(e)
    chk("hạt giống: chữ cấm biên dịch được", comp is True, comp)
    chk("hạt giống: 3 nhóm brand safety toàn cục đủ",
        {"religion", "lgbtq", "marriage"} <= {g["group"] for g in seeds.get("forbidden_global") or []})
    real_codes = set((_read_json(Path(_repo_root(), "config", "projects.json")).get("projects") or {}))
    blob = json.dumps(seeds, ensure_ascii=False)
    hits = [c for c in real_codes if re.search(rf"(?<![A-Za-z0-9]){re.escape(c)}(?![A-Za-z0-9])", blob)]
    chk("hạt giống: không chứa mã sản phẩm nào", hits == [], hits)
    fg = {g["group"]: PC._compile(g["pattern"]) for g in seeds.get("forbidden_global") or []}
    all_seed_terms = [PC.norm(t) for v in lines.values() for k, lst in v["terms"].items() for t in lst if "{" not in t]
    clash = [(g, t) for g, rx in fg.items() for t in all_seed_terms if rx.search(t)]
    chk("hạt giống: chữ cấm không trúng thuật ngữ chủ đề nào", clash == [], clash)

    # B. đầu–cuối trên sản phẩm giả ZZ (hạt giống giả, ngôn ngữ giả)
    fake_seeds = {
        "lines": {"dictionary": {"theme": "dictionary", "label": "Từ điển",
                                 "terms": {"en": ["dictionary"], "vi": ["từ điển"], "xz": ["月典"]},
                                 "protect": {"mode": "name_term"}},
                  "test-prep": {"theme": "exam", "terms": {"*": ["{anchors}"], "en": ["exam"]},
                                "protect": {"mode": "anchor"}}},
        "language_names": {"mo": {"en": ["moonish", "moon"], "vi": ["tiếng trăng", "trăng"], "xz": ["月語"]}},
        "text_languages": {"en": {"order": "both", "spaced": True}, "vi": {"order": "term_first", "spaced": True},
                           "xz": {"order": "name_first", "spaced": False}},
        "candidate_rule": {"window_days": 90, "min_installs_per_market": 20, "max_examples": 4},
        "defaults": seeds.get("defaults"),
        "feature_files": ["product-info/product-features.md"],
        "brand_safety_file": "knowledge-base/brand/brand-safety.md",
        "forbidden_global": [g for g in seeds.get("forbidden_global") or []],
    }
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "config").mkdir()
        (root / "config" / "projects.json").write_text(json.dumps({"projects": {
            "ZZ": {"name": "Zed", "active": True, "taxonomy": {"language": "mo", "line": "dictionary"},
                   "domain_anchors": ["MX1"], "markets": ["M1", "M2", "M3"]},
            "YY": {"name": "Why", "active": True, "taxonomy": {"language": "mo", "line": "test-prep"},
                   "domain_anchors": ["MX1", "MX2"], "markets": ["M1"]},
            "QQ": {"name": "Q", "active": True, "taxonomy": {"language": "mo", "line": "lifestyle"}}}}),
            encoding="utf-8")
        (root / "config" / "product_core_seeds.json").write_text(json.dumps(fake_seeds, ensure_ascii=False),
                                                                 encoding="utf-8")
        (root / "config" / "asa_portfolio.json").write_text(json.dumps({
            "owner_brand_aliases": {"ZZ": "zeebrand", "YY": "whybrand"},
            "rival_brand_terms": r"rivalapp|\brivo\b"}), encoding="utf-8")
        (root / "config" / "keyword_taxonomy.json").write_text(json.dumps({"ZZ": {"themes": [
            ["Dict", r"dictionary|từ điển|rivalapp"]]}}, ensure_ascii=False), encoding="utf-8")
        kdir = root.joinpath("products", "ZZ", *ASA_KW_DIR)
        kdir.mkdir(parents=True)
        hdr = "date,orgId,campaignId,campaignName,adGroupId,keyword,matchType,impressions,taps,installs,spend,currency\n"

        def row(dt: str, cid: str, cname: str, kw: str, inst: int, spend: float) -> str:
            return f"{dt},1,{cid},{cname},9,{kw},BROAD,100,10,{inst},{spend},USD\n"
        old = hdr + row("2026-06-01", "11", "M1_ZZ_a", "moonish dictionary", 500, 50)   # ngoài cửa sổ
        (kdir / "asa_api_keywords_ZZ_2026-05-01_2026-06-30.csv").write_text(old, encoding="utf-8")
        body = hdr + "".join([
            row("2026-10-01", "11", "M1_ZZ_a", "moonish dictionary", 15, 6.0),
            row("2026-10-02", "11", "M1_ZZ_a", "moon english dictionary", 10, 3.0),
            row("2026-10-02", "22", "M2_ZZ_b", "moonish dictionary", 5, 2.0),            # dưới ngưỡng
            row("2026-10-03", "11", "M1_ZZ_a", "rivalapp moonish dictionary", 80, 9.0),  # đối thủ
            row("2026-10-03", "11", "M1_ZZ_a", "zeebrand moonish dictionary", 40, 1.0),          # brand chủ
            row("2026-10-04", "33", "M3_ZZ_c", "từ điển tiếng trăng", 30, 4.0),
            row("2026-10-04", "44", "M9_ZZ_d", "moonish dictionary", 99, 4.0),           # thị trường lạ
            row("2026-10-05", "11", "M1_ZZ_a", "月語辞書月典", 25, 2.0),
            row("2026-12-31", "11", "M1_ZZ_a", "moonish dictionary", 999, 9.0),           # sau hôm nay
        ])
        (kdir / "asa_api_keywords_ZZ_2026-09-01_2026-10-31.csv").write_text(body, encoding="utf-8")
        # file chồng ngày: dòng 10-01 bản muộn hơn thắng (15 → 15, không cộng đôi)
        (kdir / "asa_api_keywords_ZZ_2026-10-01_2026-11-05.csv").write_text(
            hdr + row("2026-10-01", "11", "M1_ZZ_a", "moonish dictionary", 15, 6.0), encoding="utf-8")
        (kdir / "asa_campaign_daily_usd_ZZ_2026-09-01_2026-10-31.csv").write_text(
            "date,campaignId,campaignName,market\n2026-10-01,22,M2_ZZ_b,M2\n", encoding="utf-8")
        # tài liệu sản phẩm + brand safety + control UAC + chữ asset
        pdir = root / "products" / "ZZ"
        (pdir / "product-info").mkdir(parents=True, exist_ok=True)
        (pdir / "product-info" / "product-features.md").write_text("# Tính năng\n\n## 1. Từ điển (cốt lõi)\n",
                                                                   encoding="utf-8")
        (pdir / "knowledge-base" / "brand").mkdir(parents=True)
        (pdir / "knowledge-base" / "brand" / "brand-safety.md").write_text(
            "| Nhóm | Bao gồm |\n|---|---|\n| **Tôn giáo** | hijab, lễ hội zeta, ép thờ cúng |\n"
            "| **Hôn nhân** | áp lực lấy chồng/vợ, \"kapan nikah\" |\n", encoding="utf-8")
        cdir = pdir / "product-info" / "ua-campaign-specs"
        cdir.mkdir(parents=True, exist_ok=True)
        (cdir / "google_uac_control.json").write_text(json.dumps({"campaigns": [{"campaign_id": "501"},
                                                                                {"campaign_id": "502"}]}),
                                                      encoding="utf-8")
        gdir = root.joinpath("products", "ZZ", *GADS_DIR)
        gdir.mkdir(parents=True)
        ghdr = "asset.id,asset.type,asset.textAsset.text,campaign.id,field_type,enabled\n"
        (gdir / "google_ads_asset_content_777_ZZ_2026-11-01.csv").write_text(
            ghdr + "1,TEXT,Moonish dictionary,501,HEADLINE,True\n", encoding="utf-8")
        (gdir / "google_ads_asset_content_777_ZZ_2026-11-09.csv").write_text(ghdr + "".join([
            "1,TEXT,Moonish dictionary,501,HEADLINE,True\n", "1,TEXT,Moonish dictionary,501,HEADLINE,True\n",
            "2,TEXT,Learn fast,501,HEADLINE,True\n", "3,TEXT,Offline mode,501,DESCRIPTION,True\n",
            "4,TEXT,Old dictionary,501,DESCRIPTION,False\n", "5,TEXT,Từ điển tiếng Trăng,502,HEADLINE,True\n"]),
            encoding="utf-8")

        draft, info = build_draft("zz", root, today=date(2026, 11, 10))
        rules = {r["id"]: r for r in draft["protected_keywords"]}
        chk("nháp: status DRAFT + product ZZ + 0 lỗi validate", draft["status"] == "DRAFT" and draft["product"] == "ZZ"
            and info["errors"] == [], info["errors"])
        en = rules.get("dictionary-mo-en")
        chk("nháp: mẫu en bảo vệ M1 (25 install, khử trùng file chồng)", en and en["markets"] == ["M1"]
            and en["_evidence_asa_90d"]["M1"]["installs"] == 25, en and en.get("_evidence_asa_90d"))
        chk("nháp: M2 dưới ngưỡng + M9 ngoài projects → không bảo vệ, có lý do",
            en and set(en.get("_markets_not_protected", {})) == {"M2", "M9"}, en and en.get("_markets_not_protected"))
        chk("nháp: market lấy từ file camp (M2) trước tên camp", en and "M2" in en["_evidence_asa_90d"])
        chk("nháp: keyword đối thủ + brand chủ bị loại khỏi bằng chứng, có ghi lại",
            en and any("rivalapp" in k for k in en.get("_excluded_keywords_installs", {}))
            and any("brand chủ" in k for k in en.get("_excluded_keywords_installs", {})), en)
        chk("nháp: dòng ngoài cửa sổ 90 ngày + sau hôm nay không tính",
            en and en["_evidence_asa_90d"]["M1"]["installs"] == 25 and draft["_drafted"]["asa_window"]
            == ["2026-07-08", "2026-10-05"], draft["_drafted"]["asa_window"])
        vi = rules.get("dictionary-mo-vi")
        chk("nháp: mẫu vi (thuật ngữ trước tên) bảo vệ M3", vi and vi["markets"] == ["M3"], vi)
        xz = rules.get("dictionary-mo-xz")
        chk("nháp: mẫu chữ viết liền bảo vệ M1", xz and xz["markets"] == ["M1"], xz)
        chk("nháp: mỗi keyword bảo vệ có _source", all(r.get("_source") and all(r["_source"])
                                                       for r in draft["protected_keywords"]))
        th = draft["core_themes"][0]
        chk("nháp: chủ đề đủ ngôn ngữ của hạt giống", set(th["terms"]) == {"en", "vi", "xz"}, th["terms"])
        chk("nháp: chủ đề ghi nguồn tài liệu sản phẩm có số dòng",
            any(s.startswith("products/ZZ/product-info/product-features.md:3") for s in th["_source"]), th["_source"])
        chk("nháp: keyword_taxonomy đối chiếu, tên đối thủ trong đó bị bỏ + ghi lại",
            any("keyword_taxonomy" in s and "rivalapp" in s for s in th["_source"]), th["_source"])
        uev = th["_evidence_uac_text"]
        chk("nháp: độ phủ chữ UAC dùng file mới nhất, khử trùng, bỏ dòng tắt",
            uev.get("per_campaign", {}).get("501") == {"HEADLINE": "1/2", "DESCRIPTION": "0/1"}
            and uev["per_campaign"]["502"]["HEADLINE"] == "1/1", uev)
        fb = {f["_group"]: f for f in draft["forbidden_terms"]}
        chk("nháp: chữ cấm đủ nhóm toàn cục", {"religion", "lgbtq", "marriage", "adult"} <= set(fb), list(fb))
        rel = fb.get("religion", {})
        chk("nháp: token riêng từ brand-safety.md được thêm + ghi nguồn có dòng",
            "lễ\\s+hội\\s+zeta" in rel.get("pattern", "") and any("brand-safety.md:3" in s for s in rel.get("_source", [])),
            rel)
        chk("nháp: token chứa '/' không đưa vào mẫu", "chồng/vợ" not in fb.get("marriage", {}).get("pattern", ""))
        res_core = PC.ProductCore(draft, _read_json(root / "config" / "asa_portfolio.json"), "ZZ")
        chk("nháp dùng được: đối thủ không được bảo vệ, mẫu chính được",
            res_core.match("rivalapp moonish dictionary", "M1") == [] and
            res_core.match("moonish dictionary", "M1") == ["dictionary-mo-en"])
        # ghi
        p = write_draft("ZZ", draft, root)
        lr = PC.load("ZZ", root)
        chk("--write ghi DRAFT nạp lại được (ok)", p.exists() and lr.ok and lr.status == "DRAFT", lr.errors)
        cur = _read_json(p)
        cur["status"] = "FINAL"
        p.write_text(json.dumps(cur), encoding="utf-8")
        try:
            write_draft("ZZ", draft, root)
            refused = False
        except DraftError:
            refused = True
        chk("không ghi đè bản FINAL", refused and _read_json(p)["status"] == "FINAL")
        # line anchor + thiếu dữ liệu
        d2, i2 = build_draft("YY", root, today=date(2026, 11, 10))
        chk("sản phẩm không có keyword ASA → protected rỗng + cảnh báo, chủ đề có anchor",
            d2["protected_keywords"] == [] and any("chưa dựng được" in w for w in i2["warnings"])
            and "mx1" in d2["core_themes"][0]["terms"]["en"] and i2["errors"] == [], (i2, d2["core_themes"]))
        for bad_code, needle in (("QQ", "hạt giống"), ("NOPE", "chưa khai")):
            try:
                build_draft(bad_code, root, today=date(2026, 11, 10))
                hit = ""
            except DraftError as e:
                hit = str(e)
            chk(f"thiếu khai báo ({bad_code}) → DraftError rõ, không lùi sản phẩm khác", needle in hit, hit)
    print(f"product_core_draft selftest: {ok}/{ok + bad} ĐẠT" if not bad
          else f"product_core_draft selftest: {ok}/{ok + bad} — ĐỎ")
    return 0 if not bad else 1


def main(argv: Optional[list[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Dựng nháp product_core.json (đặc tính cốt lõi) cho một sản phẩm")
    ap.add_argument("--product", "-P")
    ap.add_argument("--write", action="store_true", help="ghi DRAFT vào products/<MÃ>/product-info/ua-campaign-specs/")
    ap.add_argument("--json", action="store_true", help="in nguyên bản nháp")
    ap.add_argument("--today", help="YYYY-MM-DD (mặc định hôm nay)")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not a.product:
        ap.error("cần --product <MÃ> (strict_product_scope: không lùi về sản phẩm mặc định)")
    try:
        draft, info = build_draft(a.product, today=date.fromisoformat(a.today) if a.today else None)
    except DraftError as e:
        print(f"[product-core-draft] {e}", file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps(draft, ensure_ascii=False, indent=2))
    else:
        print("\n".join(_summary(draft, info)))
    if info["errors"]:
        print("[product-core-draft] bản nháp còn lỗi — KHÔNG ghi", file=sys.stderr)
        return 1
    if a.write:
        try:
            p = write_draft(draft["product"], draft)
        except DraftError as e:
            print(f"[product-core-draft] {e}", file=sys.stderr)
            return 2
        print(f"Đã ghi DRAFT: {p}")
    return 0


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:  # noqa: BLE001
                pass
    sys.exit(main())
