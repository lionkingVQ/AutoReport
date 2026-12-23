#!/usr/bin/env python3
"""Loop Framework - FAMILY 'research' (unit = claim trong report nghiên cứu).

Module này chuyển claim nghiên cứu thành unit có thể chấm bằng learning-loop.
Ground truth tối thượng là calibration: confidence ban đầu so với outcome đã resolve.
"""
import json
import re
from collections import defaultdict

UNIT_COLS = [
    "unit_id", "source", "report_id", "report_path", "date", "market", "mode", "segment", "framework",
    "claim", "text", "claim_type", "confidence", "confidence_norm", "source_tier", "has_source", "has_primary",
    "has_so_what", "is_falsifiable", "proxy_disclosed", "no_bias",
    "quality_composite", "quality_pct", "tier", "clickbait",
    "resolved", "outcome", "expected_p", "actual_p", "calibration_error",
    "theme", "features", "period", "cycle", "distilled",
]
LEDGER_COLS = UNIT_COLS

_CONF_MAP = {
    "verified": ("high", 0.90),
    "estimated": ("med", 0.65),
    "likely": ("med", 0.65),
    "speculative": ("low", 0.35),
    "assumption": ("low", 0.35),
}
_SOURCE_TIER_SCORE = {
    "primary": 1.0,
    "authoritative": 0.8,
    "aggregator": 0.5,
    "blog": 0.3,
    "": 0.1,
    "unknown": 0.1,
}
_BIAS_RE = re.compile(
    r"hy sinh|nghiêm trọng|giảm mạnh|tăng mạnh|bất chấp|đáng kể|rất xấu|rất đắt|"
    r"rất rẻ|red flag|bright spot|healthy|exceptional",
    re.I,
)


def _text(x):
    return "" if x is None else str(x)


def _bool(x):
    if isinstance(x, bool):
        return x
    if x is None:
        return False
    if isinstance(x, (int, float)):
        return bool(x)
    return str(x).strip().lower() in {"1", "true", "yes", "y", "có", "co"}


def _fnum(x):
    try:
        if x in ("", None):
            return None
        return float(x)
    except Exception:
        return None


def confidence_norm(confidence):
    key = _text(confidence).strip().lower()
    return _CONF_MAP.get(key, ("low", 0.35))[0]


def expected_p(confidence):
    key = _text(confidence).strip().lower()
    return _CONF_MAP.get(key, ("low", 0.35))[1]


def source_tier_score(source_tier):
    key = _text(source_tier).strip().lower()
    return _SOURCE_TIER_SCORE.get(key, 0.1)


def actual_p(outcome):
    key = _text(outcome).strip().lower()
    if key == "correct":
        return 1.0
    if key == "partial":
        return 0.5
    if key == "incorrect":
        return 0.0
    return None


def features(raw):
    so = raw.get("so_what") or {}
    if not isinstance(so, dict):
        so = {}
    has_so_what = all(_text(so.get(k)).strip() for k in ("observation", "so_what", "therefore"))
    is_falsifiable = (
        _bool(raw.get("is_falsifiable"))
        and bool(_text(raw.get("resolution_criterion")).strip())
        and bool(_text(raw.get("resolution_date")).strip())
    )
    claim = _text(raw.get("claim"))
    no_bias = not bool(_BIAS_RE.search(claim))
    return {
        "has_so_what": has_so_what,
        "is_falsifiable": is_falsifiable,
        "has_primary": _bool(raw.get("has_primary_evidence")),
        "source_tier_score": source_tier_score(raw.get("source_tier")),
        "proxy_disclosed": _bool(raw.get("proxy_disclosed")),
        "no_bias": no_bias,
        "claim_type": _text(raw.get("claim_type") or "insight"),
        "mode": _text(raw.get("mode")),
    }


def build_units(raw):
    """Dựng unit claim research từ adapter raw; chịu được field thiếu/None."""
    out = []
    for r in raw or []:
        claim = _text(r.get("claim"))
        report_id = _text(r.get("report_id"))
        claim_idx = r.get("claim_idx", 0)
        unit_id = _text(r.get("unit_id")) or f"research:{report_id}:{claim_idx}"
        feat = features(r)
        exp = expected_p(r.get("confidence"))
        resolved = _bool(r.get("resolved"))
        act = actual_p(r.get("outcome")) if resolved else None
        err = abs(exp - act) if act is not None else None
        raw_source = _text(r.get("source")).strip()
        unit = {
            "unit_id": unit_id,
            "source": "research",
            "report_id": report_id,
            "report_path": _text(r.get("report_path")),
            "date": _text(r.get("date")),
            "market": _text(r.get("market")),
            "mode": _text(r.get("mode")),
            "segment": _text(r.get("segment")),
            "framework": _text(r.get("framework")),
            "claim": claim,
            "claim_type": _text(r.get("claim_type") or "insight"),
            "confidence": _text(r.get("confidence") or "Assumption"),
            "confidence_norm": confidence_norm(r.get("confidence")),
            "source_tier": _text(r.get("source_tier")),
            "has_source": bool(raw_source),
            "has_primary": feat["has_primary"],
            "has_so_what": feat["has_so_what"],
            "is_falsifiable": feat["is_falsifiable"],
            "proxy_disclosed": feat["proxy_disclosed"],
            "no_bias": feat["no_bias"],
            "quality_composite": None,
            "quality_pct": None,
            "tier": "",
            "clickbait": False,
            "resolved": resolved,
            "outcome": _text(r.get("outcome")) if resolved else "",
            "expected_p": exp,
            "actual_p": act,
            "calibration_error": err,
            "theme": "",
            "features": feat,
            "text": claim,
        }
        out.append(unit)
    return out


def _features_value(v):
    if isinstance(v, dict):
        return v
    if not v:
        return {}
    try:
        return json.loads(v)
    except Exception:
        return {}


def analysis_segments(rows):
    """Gom ledger rows theo market|mode|framework cho distill/playbook."""
    seg = defaultdict(list)
    for r in rows or []:
        claim = r.get("claim") or r.get("text") or ""
        if not claim:
            continue
        seg[f"{r.get('market', '')}|{r.get('mode', '')}|{r.get('framework', '')}"].append({
            "claim": claim,
            "tier": r.get("tier", ""),
            "confidence": r.get("confidence", ""),
            "confidence_norm": r.get("confidence_norm", ""),
            "quality_composite": r.get("quality_composite", ""),
            "calibration_error": r.get("calibration_error", ""),
            "resolved": r.get("resolved", ""),
            "outcome": r.get("outcome", ""),
            "features": _features_value(r.get("features")),
        })
    return seg


def apply_worksheet(rows, context_id, playbook_rel, market=None, language=None, top=15):
    """Tạo worksheet bổ sung evidence/cấu trúc và hiệu chỉnh confidence."""
    filtered = [r for r in (rows or []) if not market or r.get("market") == market]
    cut = [r for r in filtered if r.get("tier") == "CUT" and (r.get("claim") or r.get("text"))]

    high_cal = []
    for r in filtered:
        err = _fnum(r.get("calibration_error"))
        exp = _fnum(r.get("expected_p"))
        act = _fnum(r.get("actual_p"))
        if err is not None and err >= 0.4 and exp is not None and act is not None and exp > act:
            high_cal.append(r)

    groups = defaultdict(list)
    for r in cut:
        groups[(r.get("market", ""), r.get("mode", ""), r.get("framework", ""))].append(r)
    cal_groups = defaultdict(list)
    for r in high_cal:
        cal_groups[(r.get("market", ""), r.get("mode", ""), r.get("framework", ""))].append(r)

    n_groups = len(set(groups) | set(cal_groups))
    L = [f"# Apply Worksheet - {context_id}", ""]
    L.append(f"> Worksheet research calibration loop theo playbook `{playbook_rel}`.")
    L.append("> Cảnh báo: CUT không có nghĩa claim sai; đó là claim cần bổ sung evidence/cấu trúc trước khi dùng làm learning unit.")
    L.append("")
    L.append("## A. Claim chất lượng thấp cần bổ sung")
    if not groups:
        L.append("- Không có claim tier CUT trong phạm vi lọc.")
        L.append("")
    for key, rs in sorted(groups.items()):
        rs.sort(key=lambda r: (_fnum(r.get("quality_composite")) or 0))
        L.append(f"### {key[0]} · mode {key[1]} · {key[2]}")
        L.append("| Claim | Confidence | Lý do kiểm | Action |")
        L.append("|---|---|---|---|")
        for r in rs[:top]:
            feat = _features_value(r.get("features"))
            missing = []
            if not _bool(r.get("has_so_what") or feat.get("has_so_what")):
                missing.append("thiếu so_what")
            if not _bool(r.get("has_source")):
                missing.append("thiếu source")
            if not _bool(r.get("is_falsifiable") or feat.get("is_falsifiable")):
                missing.append("chưa falsifiable")
            reason = ", ".join(missing) or "quality thấp trong peer group"
            L.append(f"| {r.get('claim') or r.get('text') or ''} | {r.get('confidence', '')} | {reason} | Bổ sung bằng chứng/cấu trúc |")
        L.append("")

    L.append("## B. Claim resolved có calibration error cao")
    if not cal_groups:
        L.append("- Chưa có claim resolved overconfident với calibration_error >= 0.4.")
        L.append("")
    for key, rs in sorted(cal_groups.items()):
        rs.sort(key=lambda r: -(_fnum(r.get("calibration_error")) or 0))
        L.append(f"### {key[0]} · mode {key[1]} · {key[2]}")
        L.append("| Claim | Confidence | Outcome | Expected | Actual | Error | Action |")
        L.append("|---|---|---|---|---|---|---|")
        for r in rs[:top]:
            L.append(
                f"| {r.get('claim') or r.get('text') or ''} | {r.get('confidence', '')} | "
                f"{r.get('outcome', '')} | {r.get('expected_p', '')} | {r.get('actual_p', '')} | "
                f"{r.get('calibration_error', '')} | Hiệu chỉnh confidence |"
            )
        L.append("")
    return "\n".join(L), len(cut), n_groups
