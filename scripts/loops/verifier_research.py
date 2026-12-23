#!/usr/bin/env python3
"""Loop Framework - VERIFIER 'research' (quality + calibration).

CHỜ DUYỆT: dùng cho research calibration loop. Đổi CONFIG nghĩa là verifier v2
và cần Leader MKT duyệt lại trước khi coi là production gate.
"""
import statistics
from collections import defaultdict

VERSION = "research-v1"
APPROVED_BY = "(chờ duyệt - Leader MKT)"
APPROVED_DATE = None
MONEY_FIELD = "calibration_error"

CONFIG = {
    "w_so_what": 0.30,
    "w_falsifiable": 0.20,
    "w_primary": 0.20,
    "w_source_tier": 0.15,
    "w_no_bias": 0.10,
    "w_proxy_disclosed": 0.05,
    "min_group": 4,
    "win_pct": 0.75,
    "cut_pct": 0.25,
    "expected_p": {"high": 0.90, "med": 0.65, "low": 0.35},
    "overconfident_gap": 0.4,
}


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


def _actual_p(outcome):
    key = str(outcome or "").strip().lower()
    if key == "correct":
        return 1.0
    if key == "partial":
        return 0.5
    if key == "incorrect":
        return 0.0
    return None


def _pct_rank(value, sorted_vals):
    n = len(sorted_vals)
    if n <= 1:
        return 0.5
    return sum(1 for v in sorted_vals if v < value) / (n - 1)


def _quality(u):
    feat = u.get("features") if isinstance(u.get("features"), dict) else {}
    source_tier_score = _fnum(feat.get("source_tier_score"))
    if source_tier_score is None:
        source_tier_score = 0.1
    cfg = CONFIG
    return (
        cfg["w_so_what"] * (1 if _bool(u.get("has_so_what")) else 0)
        + cfg["w_falsifiable"] * (1 if _bool(u.get("is_falsifiable")) else 0)
        + cfg["w_primary"] * (1 if _bool(u.get("has_primary")) else 0)
        + cfg["w_source_tier"] * source_tier_score
        + cfg["w_no_bias"] * (1 if _bool(u.get("no_bias")) else 0)
        + cfg["w_proxy_disclosed"] * (1 if _bool(u.get("proxy_disclosed")) else 0)
    )


def _ensure_calibration(u):
    norm = str(u.get("confidence_norm") or "low").strip().lower()
    exp = _fnum(u.get("expected_p"))
    if exp is None:
        exp = CONFIG["expected_p"].get(norm, 0.35)
        u["expected_p"] = exp
    resolved = _bool(u.get("resolved"))
    u["resolved"] = resolved
    if not resolved:
        u["actual_p"] = None
        u["calibration_error"] = None
        return
    act = _fnum(u.get("actual_p"))
    if act is None:
        act = _actual_p(u.get("outcome"))
        u["actual_p"] = act
    u["calibration_error"] = abs(exp - act) if act is not None else None


def score(units):
    cfg = CONFIG
    groups = defaultdict(list)
    for u in units or []:
        u["quality_composite"] = round(_quality(u), 4)
        u["clickbait"] = False
        _ensure_calibration(u)
        groups[(u.get("market", ""), u.get("mode", ""))].append(u)

    for gus in groups.values():
        if len(gus) < cfg["min_group"]:
            for u in gus:
                u["quality_pct"] = 0.5
                u["tier"] = "SMALL_GROUP"
            continue
        vals = sorted(_fnum(u.get("quality_composite")) or 0.0 for u in gus)
        for u in gus:
            pct = _pct_rank(_fnum(u.get("quality_composite")) or 0.0, vals)
            u["quality_pct"] = round(pct, 3)
            if pct >= cfg["win_pct"]:
                u["tier"] = "WIN"
            elif pct <= cfg["cut_pct"]:
                u["tier"] = "CUT"
            else:
                u["tier"] = "MID"
    return units


def _median(vals):
    vals = [v for v in vals if v is not None]
    return round(statistics.median(vals), 4) if vals else None


def build_aggregates(units):
    agg = defaultdict(lambda: {"qualities": [], "errors": [], "resolved": [], "tiers": defaultdict(list)})
    for u in units or []:
        key = f"{u.get('market', '')}|{u.get('mode', '')}"
        a = agg[key]
        a["qualities"].append(_fnum(u.get("quality_composite")))
        if _bool(u.get("resolved")):
            err = _fnum(u.get("calibration_error"))
            act = _fnum(u.get("actual_p"))
            exp = _fnum(u.get("expected_p"))
            a["errors"].append(err)
            a["resolved"].append(u)
            tier = str(u.get("confidence_norm") or "low").strip().lower()
            a["tiers"][tier].append((act, exp))

    out = {}
    for key, a in agg.items():
        hit_rate_by_tier = {}
        for tier in ("high", "med", "low"):
            vals = a["tiers"].get(tier, [])
            acts = [x[0] for x in vals if x[0] is not None]
            exps = [x[1] for x in vals if x[1] is not None]
            hit_rate_by_tier[tier] = {
                "n": len(vals),
                "actual_mean": round(sum(acts) / len(acts), 4) if acts else None,
                "expected_mean": round(sum(exps) / len(exps), 4) if exps else None,
            }
        out[key] = {
            "n_units": len(a["qualities"]),
            "n_resolved": len(a["resolved"]),
            "quality_median": _median(a["qualities"]),
            "calibration_error_median": _median(a["errors"]),
            "hit_rate_by_tier": hit_rate_by_tier,
        }
    return out
