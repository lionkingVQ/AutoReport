#!/usr/bin/env python3
"""Loop Framework - ADAPTER 'research' (file-based, read-only).

Đọc claims_inbox.jsonl và resolutions.json trong context research--insight--all.
Không gọi API, không tự chấm quality; chỉ merge raw claim với trạng thái resolve.
"""
import json
import sys
from collections import defaultdict

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

import core

CONTEXT_ID = "research--insight--all"
SOURCE = "research"

_CLAIM_DEFAULTS = {
    "report_id": "",
    "report_path": "",
    "date": "",
    "project": "MA",
    "market": "",
    "mode": "",
    "segment": "",
    "framework": "",
    "claim": "",
    "claim_type": "insight",
    "confidence": "Assumption",
    "source": "",
    "source_url": "",
    "source_tier": "",
    "has_primary_evidence": False,
    "so_what": {"observation": "", "so_what": "", "therefore": ""},
    "proxy_disclosed": False,
    "resolution_criterion": "",
    "resolution_date": "",
    "is_falsifiable": False,
}
_EXPECTED = {"high": 0.90, "med": 0.65, "low": 0.35}
_CONF = {
    "verified": "high",
    "estimated": "med",
    "likely": "med",
    "speculative": "low",
    "assumption": "low",
}


def _context_dir():
    return core.LOOPS_ROOT / CONTEXT_ID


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


def _confidence_norm(confidence):
    return _CONF.get(str(confidence or "").strip().lower(), "low")


def _actual_p(outcome):
    key = str(outcome or "").strip().lower()
    if key == "correct":
        return 1.0
    if key == "partial":
        return 0.5
    if key == "incorrect":
        return 0.0
    return None


def _read_resolutions():
    path = _context_dir() / "resolutions.json"
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _read_claims():
    path = _context_dir() / "claims_inbox.jsonl"
    if not path.exists():
        return []
    claims = []
    per_report = defaultdict(int)
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except Exception:
                continue
            if not isinstance(r, dict):
                continue
            r = {**_CLAIM_DEFAULTS, **r}
            report_id = str(r.get("report_id") or "")
            claim_idx = per_report[report_id]
            per_report[report_id] += 1
            r["report_id"] = report_id
            r["claim_idx"] = claim_idx
            r["project"] = r.get("project") or "MA"
            r["unit_id"] = f"research:{report_id}:{claim_idx}"
            claims.append(r)
    return claims


def collect(project, start, end):
    resolutions = _read_resolutions()
    proj = str(project).strip() if project else None
    out = []
    for r in _read_claims():
        date = str(r.get("date") or "")
        if proj and str(r.get("project") or "MA").strip() != proj:
            continue
        if start and date and date < start:
            continue
        if end and date and date > end:
            continue
        merged = dict(r)
        res = resolutions.get(merged["unit_id"], {})
        if isinstance(res, dict):
            merged["resolved"] = _bool(res.get("resolved"))
            merged["outcome"] = str(res.get("outcome") or "")
            merged["resolved_date"] = str(res.get("resolved_date") or "")
            merged["resolution_note"] = str(res.get("note") or "")
            merged["resolution_evidence"] = str(res.get("evidence") or "")
        else:
            merged["resolved"] = False
            merged["outcome"] = ""
            merged["resolved_date"] = ""
        out.append(merged)
    return out


def _row_calibration(row):
    norm = str(row.get("confidence_norm") or "").strip().lower() or _confidence_norm(row.get("confidence"))
    exp = _fnum(row.get("expected_p"))
    if exp is None:
        exp = _EXPECTED.get(norm, 0.35)
    act = _fnum(row.get("actual_p"))
    if act is None:
        act = _actual_p(row.get("outcome"))
    err = _fnum(row.get("calibration_error"))
    if err is None and act is not None:
        err = abs(exp - act)
    return norm, exp, act, err


def _resolved_rows_from_ledger(project, market):
    paths = core.ctx_paths(CONTEXT_ID)
    rows = core.read_ledger(paths)
    out = []
    for r in rows:
        if market and r.get("market") != market:
            continue
        if not _bool(r.get("resolved")):
            continue
        out.append(r)
    return out


def _resolved_rows_from_inbox(project, market):
    rows = []
    for r in collect(project, "0000-00-00", "9999-12-31"):
        if market and r.get("market") != market:
            continue
        if not _bool(r.get("resolved")):
            continue
        norm = _confidence_norm(r.get("confidence"))
        exp = _EXPECTED.get(norm, 0.35)
        act = _actual_p(r.get("outcome"))
        rows.append({
            **r,
            "confidence_norm": norm,
            "expected_p": exp,
            "actual_p": act,
            "calibration_error": abs(exp - act) if act is not None else None,
        })
    return rows


def measure(project, applied=None, window=14, lag=7, market=None):
    rows = _resolved_rows_from_ledger(project, market)
    source = "ledger"
    if not rows:
        rows = _resolved_rows_from_inbox(project, market)
        source = "inbox"

    scope = (project or "ALL") + (f"·{market}" if market else "")
    print(f"MEASURE research calibration {scope} | source={source} | resolved={len(rows)}")
    if not rows:
        print("  Chưa có claim resolved; calibration rỗng, chưa đủ dữ liệu để kết luận.")
        return

    by = defaultdict(list)
    wrong_high = []
    for r in rows:
        norm, exp, act, err = _row_calibration(r)
        if act is None:
            continue
        by[norm].append((act, exp, err, r))
        if norm == "high" and str(r.get("outcome") or "").strip().lower() != "correct":
            wrong_high.append(r)

    for tier in ("high", "med", "low"):
        vals = by.get(tier, [])
        if not vals:
            print(f"  {tier}: n=0 | actual=n/a | expected=n/a | gap=n/a")
            continue
        actual = sum(v[0] for v in vals) / len(vals)
        expected = sum(v[1] for v in vals) / len(vals)
        gap = expected - actual
        label = "overconfident" if gap > 0 else "underconfident" if gap < 0 else "calibrated"
        print(f"  {tier}: n={len(vals)} | actual={actual:.2f} | expected={expected:.2f} | gap={gap:+.2f} ({label})")

    if wrong_high:
        print(f"  CẢNH BÁO: {len(wrong_high)} claim confidence high/Verified resolve không đúng.")
        for r in wrong_high[:5]:
            print(f"    - {r.get('unit_id', '')}: {str(r.get('claim') or '')[:90]} | outcome={r.get('outcome', '')}")
