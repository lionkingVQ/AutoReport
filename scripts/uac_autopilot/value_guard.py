"""value_guard — nối lõi `autopilot_core.value` (LTV/CAC cấp THỊ TRƯỜNG) vào UAC Autopilot (SPEC v2 §C, rep_37).

Định nghĩa giữ đúng repo: LTV/CAC = Σ Re ÷ Σ ME tổng các nền tảng của thị trường (= 1 ÷ Me/Re cùng kỳ, không phải
LTV theo nhóm cài), cửa sổ `value_guard.window_days` ngày kết thúc ở D − `settle_lag_days`. Mục tiêu: control
`value_guard.targets` (khai thẳng) hoặc suy từ Me/Re KPI × `ads_share` (lõi `derive_target` — thiếu `ads_share` khi cơ
sở chi phí khác nhau là lỗi, không âm thầm dùng 1/Me/Re).

Đòn bẩy = TRẦN CHI THÁNG (phong bì), không phải trần CPI:
  * hệ số k_m (lõi `factor`: vùng chết, gain, bước tối đa, [k_min, k_max], stale → giữ rồi về 1,0) nhân `monthly_budget`
    ở CẢ phong bì ngày lẫn nhịp volume (stats.cell_metrics `budget_factor`) — UAC chỉ áp phần ≤ 1: siết (k < 1) tự chạy
    qua cơ chế sẵn có (B tăng → hết SCALE, R5_BUDGET_TRIM kéo ngân sách về phần phong bì); nới (k > 1) KHÔNG tự nâng
    phong bì mà chỉ MỞ đường ENVELOPE_EXPAND (T2, người duyệt — rep_37 §4.4: muốn UAC tự nới phải đổi bảng bậc);
  * `expand`: 'block' (k < 1, số đọc lỗi/cũ, khối control sai khi đang bật) → không đề xuất ENVELOPE_EXPAND;
    'open' (k > 1) → ENVELOPE_EXPAND được đề xuất kèm căn cứ LTV/CAC; 'neutral' → hành vi cũ;
  * k không bao giờ chạm KPI CPI hay trần cứng writer (tCPA ≤ 1,2 × KPI control, bước ngân sách ≤ 50 %).

Chống vòng xoáy cắt mãi: r < infeasible_ratio liên tiếp `infeasible_weeks` lần tính → lõi ngừng cắt (INFEASIBLE_HOLD),
engine gắn cờ D22 + cảnh báo P1 + KPI_REVIEW nêu Me/Re (policy._value_review) — người quyết KPI nào thắng.

Nhịp: một lần tính / `cadence_days` ngày cho mỗi thị trường — lượt QUALITY tuần (sau khi runner kéo BusMetrics, lệnh
`autopilot_core.value.build_pull_command`) luôn tính lại; lượt khác dùng lại lần tính gần nhất trên sổ, chỉ tự tính khi
sổ chưa có hoặc đã quá `cadence_days`. Mỗi lần tính = MỘT dòng sổ VALUE_FACTOR mang đủ đầu vào (`inputs`: r, k trước,
CV28, số ngày chưa có số hợp lệ, số lần liền dưới ngưỡng) → `replay_entry` tính lại đúng k (tái lập được).

`enabled: false` (bản nháp DRAFT) = SHADOW của riêng tính năng: vẫn tính + in LTV/CAC, mục tiêu, k vào báo cáo và sổ
(dòng `applied: false`) nhưng KHÔNG áp vào phong bì, không mở/chặn ENVELOPE_EXPAND, không KPI_REVIEW.

Thuần trên đầu vào (control, policy, dòng sổ, BusMetrics qua scripts/product.py) — không ghi đĩa, không mạng. Không mã
sản phẩm, thị trường, KPI nào trong mã.
"""
from __future__ import annotations

import math
import sys
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from autopilot_core import value as V  # noqa: E402
from uac_autopilot import types as T  # noqa: E402

EVENT = T.LedgerEvent.VALUE_FACTOR.value
ENGINE_KEYS = ("cadence_days",)
_DATA_ERRORS = (V.ConfigError, ValueError, OSError, ImportError, KeyError, TypeError)


# ----------------------------------------------------------------------------- tiện ích
def _f(x: Any) -> Optional[float]:
    if isinstance(x, bool):
        return None
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def _d(x: Any) -> Optional[date]:
    try:
        return date.fromisoformat(str(x)[:10])
    except (TypeError, ValueError):
        return None


def _r(x: Any, nd: int = 6) -> Optional[float]:
    v = _f(x)
    return None if v is None else round(v, nd)


def params(policy: Optional[T.PolicyBundle]) -> dict[str, Any]:
    """Khối policy.value_guard (đủ khoá lõi + khoá engine). Thiếu / sai → ConfigError (tính năng bỏ, đường nới chặn)."""
    blk = policy.get("value_guard") if policy is not None else None
    if not isinstance(blk, Mapping):
        raise T.ConfigError("Chính sách thiếu nhóm `value_guard` (config/uac_autopilot.json).")
    errs = list(V.validate_policy(blk))
    cd = blk.get("cadence_days")
    if isinstance(cd, bool) or not isinstance(cd, (int, float)) or float(cd) < 1 or float(cd) != int(cd):
        errs.append(f"value_guard.cadence_days phải là số nguyên ≥ 1 (đang: {cd!r})")
    if errs:
        raise T.ConfigError("Chính sách value_guard sai: " + "; ".join(errs))
    return {k: blk[k] for k in V.POLICY_KEYS + ENGINE_KEYS}


def markets_of(control: T.ControlFile) -> list[str]:
    """Thị trường của các ô khai trong control (k dùng chung cho mọi ô cùng thị trường)."""
    return sorted({str(c.market) for c in (control.cells or {}).values()})


# ----------------------------------------------------------------------------- sổ
def entries(lines: Iterable[Mapping[str, Any]], market: str) -> list[dict[str, Any]]:
    """detail của mọi dòng VALUE_FACTOR của thị trường, theo (ngày tính, seq)."""
    out = []
    for ln in lines or ():
        if str(ln.get("event") or "") != EVENT:
            continue
        d = ln.get("detail") or {}
        if not isinstance(d, Mapping) or str(d.get("market") or "") != market or _d(d.get("as_of")) is None:
            continue
        out.append((str(d.get("as_of"))[:10], int(ln.get("seq") or 0), dict(d)))
    out.sort(key=lambda x: (x[0], x[1]))
    return [x[2] for x in out]


def history(lines: Iterable[Mapping[str, Any]], market: str, *, as_of: date, applied: bool,
            cadence_days: int) -> dict[str, Any]:
    """Trạng thái đọc từ sổ cho lần tính ngày `as_of`: dòng hôm nay (nếu đã tính), dòng gần nhất trước hôm nay, k của
    lần ÁP gần nhất (cùng chế độ applied), lần gần nhất có r hợp lệ, số lần liền dưới ngưỡng."""
    es = entries(lines, market)
    today = [e for e in es if _d(e.get("as_of")) == as_of and bool(e.get("applied")) == applied]
    before = [e for e in es if (_d(e.get("as_of")) or as_of) < as_of]
    same = [e for e in before if bool(e.get("applied")) == applied]
    prev = same[-1] if same else None
    valid = [e for e in before if _f((e.get("inputs") or {}).get("r")) is not None]
    last_any = before[-1] if before else None
    wb = 0
    if last_any is not None:
        age = (as_of - _d(last_any.get("as_of"))).days
        if age <= 2 * int(cadence_days):
            try:
                wb = max(0, int(last_any.get("weeks_below") or 0))
            except (TypeError, ValueError):
                wb = 0
    return {"today": today[-1] if today else None, "prev": prev,
            "prev_k": _f(prev.get("k")) if prev is not None else None,
            "last_valid": valid[-1] if valid else None,
            "stale_for_days": ((as_of - _d(valid[-1].get("as_of"))).days if valid else None),
            "weeks_below": wb}


def replay_entry(detail: Mapping[str, Any], policy: Any) -> dict[str, Any]:
    """Tính lại hệ số từ đầu vào ghi trên dòng sổ (cùng policy) — phải ra đúng `k` đã ghi."""
    inp = detail.get("inputs") or {}
    P = policy if isinstance(policy, Mapping) else params(policy)
    return V.factor(_f(inp.get("r")), _f(inp.get("prev_k")), _f(inp.get("cv")), P,
                    stale_for_days=inp.get("stale_for_days"), weeks_below=int(inp.get("weeks_below") or 0))


# ----------------------------------------------------------------------------- một thị trường
def _neutral(market: str, *, action: str, reason: str, expand: str, applied: bool, as_of: date) -> dict[str, Any]:
    return {"market": market, "as_of": as_of.isoformat(), "fresh": False, "applied": applied, "k": 1.0,
            "k_env": 1.0, "expand": expand, "action": action, "reason": reason, "infeasible": False,
            "weeks_below": 0, "stale": action not in ("NO_TARGET",), "r": None, "ratio": None, "ratio_raw": None,
            "target": None, "entry": None}


def _compute(code: str, market: str, cfg: Mapping[str, Any], P: Mapping[str, Any], *, as_of: date, applied: bool,
             hist: Mapping[str, Any], base_dir: Optional[Path]) -> dict[str, Any]:
    end, n = V.window_for(as_of, P)
    rb, cb, plats = cfg["revenue_basis"], cfg["cost_basis"], list(cfg["platforms"])
    tgt = V.derive_target(cfg, market, end)
    lv: dict[str, Any] = {}
    reasons: list[str] = []
    try:
        lv = V.ltv_cac(code, market, end, n, rb, cb, plats, base_dir=base_dir)
        reasons = list(lv.get("reasons") or [])
    except _DATA_ERRORS as exc:
        reasons = [f"không đọc được BusMetrics: {type(exc).__name__}: {exc}"]
    ratio = _f(lv.get("ratio"))
    cv: dict[str, Any] = {"cv": None, "n": 0}
    if tgt is not None and ratio is not None:
        try:
            cv = V.cv_28d(code, market, end, window_days=n, revenue_basis=rb, cost_basis=cb, platforms=plats,
                          base_dir=base_dir)
        except _DATA_ERRORS as exc:
            reasons.append(f"không tính được CV28: {type(exc).__name__}")
    r = (ratio / float(tgt["target"])) if (tgt is not None and ratio is not None) else None
    stale_in = 0 if r is not None else hist.get("stale_for_days")
    inputs = {"r": _r(r, 9), "prev_k": _r(hist.get("prev_k"), 9), "cv": _r(cv.get("cv"), 9),
              "stale_for_days": stale_in, "weeks_below": int(hist.get("weeks_below") or 0)}
    if tgt is None:
        f = {"k": 1.0, "action": "NO_TARGET", "expand": "neutral", "stale": False, "infeasible": False,
             "weeks_below": 0, "reason": "thị trường chưa khai mục tiêu LTV/CAC cho tháng này — không áp phanh giá trị"}
    else:
        f = V.factor(inputs["r"], inputs["prev_k"], inputs["cv"], P, stale_for_days=stale_in,
                     weeks_below=inputs["weeks_below"])
    k = float(f["k"])
    has_target = tgt is not None
    k_env = min(k, 1.0) if (applied and has_target) else 1.0
    expand = str(f.get("expand") or "neutral") if applied else "neutral"
    rr = _f(lv.get("ratio_raw"))
    res = {
        "market": market, "as_of": as_of.isoformat(), "fresh": True, "applied": applied,
        "k": round(k, 4), "k_env": round(k_env, 4), "expand": expand, "action": f.get("action"),
        "reason": f.get("reason"), "infeasible": bool(f.get("infeasible")), "stale": bool(f.get("stale")),
        "weeks_below": int(f.get("weeks_below") or 0), "band": _r(f.get("band")), "prev_k": _r(f.get("prev_k")),
        "r": _r(r), "ratio": _r(ratio), "ratio_raw": _r(rr), "me_re": _r(1.0 / rr) if rr else None,
        "target": _r(tgt["target"]) if tgt else None, "target_source": tgt.get("source") if tgt else None,
        "target_key": tgt.get("key") if tgt else None, "granularity": tgt.get("granularity") if tgt else None,
        "me_re_kpi": _r(tgt.get("me_re_kpi")) if tgt else None, "ads_share": _r(tgt.get("ads_share")) if tgt else None,
        "formula": tgt.get("formula") if tgt else None, "kpi_source": (tgt or {}).get("kpi_source") or None,
        "window_start": lv.get("window_start") or (end - timedelta(days=n - 1)).isoformat(),
        "window_end": lv.get("window_end") or end.isoformat(), "window_days": n,
        "re": _r(lv.get("re"), 2), "me": _r(lv.get("me"), 2), "days_covered": lv.get("days_covered"),
        "stale_days": lv.get("stale_days"), "latest": lv.get("latest"), "data_reasons": reasons[:6],
        "cv": _r(cv.get("cv")), "cv_n": cv.get("n"), "revenue_basis": rb, "cost_basis": cb, "platforms": plats,
        "inputs": inputs,
    }
    res["entry"] = {"event": EVENT, "actor": "system",
                    "note": f"Phanh giá trị {market}: hệ số trần chi {res['k']:.4f} ({res['action']})",
                    "detail": {k2: v for k2, v in res.items() if k2 not in ("entry", "fresh")}}
    return res


def _carry(e: Mapping[str, Any], *, as_of: date) -> dict[str, Any]:
    res = dict(e)
    res["fresh"] = False
    res["carried_from"] = str(e.get("as_of"))[:10]
    res["entry"] = None
    k = _f(e.get("k")) or 1.0
    applied = bool(e.get("applied"))
    has_target = e.get("target") is not None
    res["k_env"] = round(min(k, 1.0), 4) if (applied and has_target) else 1.0
    res["expand"] = str(e.get("expand") or "neutral") if applied else "neutral"
    return res


# ----------------------------------------------------------------------------- cả sản phẩm
def assess_all(*, code: str, control: T.ControlFile, policy: T.PolicyBundle, lines: Sequence[Mapping[str, Any]],
               as_of: date, recompute: bool = False, base_dir: Optional[Path] = None) -> dict[str, Any]:
    """{present, enabled, applied, errors, cadence_days, markets: {thị trường: kết quả}}.

    Không có khối control → present False, markets rỗng (tính năng chưa khai — engine như cũ). Khối sai / policy sai →
    không tính; khối đang bật thì mọi thị trường `expand = block` (fail-closed: không nới chi), k 1,0 (không cắt dựa
    trên cấu hình hỏng). `recompute` (lượt QUALITY tuần) = tính lại kể cả khi sổ có lần tính trong `cadence_days`
    (trừ khi hôm nay CHÍNH lượt tuần đã tính — lượt thử lại không ghi trùng). Dòng hôm nay do lượt thường (MAIN 10:00,
    chạy TRƯỚC khi lượt tuần kéo BusMetrics mới) ghi không chặn lượt tuần: lượt tuần tính lại trên số mới và ghi dòng
    mới (seq lớn hơn thắng khi đọc lại) — phản biện v2 C: trước đây MAIN chiếm nhịp, lượt tuần dùng lại số cũ, tuần
    sau số "quá hạn" về 1,0 và phanh không bao giờ cắt nữa."""
    cfg = getattr(control, "value_guard", None)
    out: dict[str, Any] = {"present": cfg is not None, "enabled": False, "applied": False, "errors": [],
                           "cadence_days": None, "markets": {}}
    if cfg is None:
        return out
    enabled = bool(cfg.get("enabled")) if isinstance(cfg, Mapping) else False
    out["enabled"] = enabled is True
    errs = list(getattr(control, "value_guard_errors", None) or [])
    P: Optional[dict[str, Any]] = None
    try:
        P = params(policy)
        out["cadence_days"] = int(P["cadence_days"])
    except T.ConfigError as exc:
        errs.append(str(exc))
    out["errors"] = errs
    mkts = markets_of(control)
    if errs or P is None:
        exp = "block" if out["enabled"] else "neutral"
        why = "cấu hình phanh giá trị sai — " + "; ".join(errs[:3])
        out["markets"] = {m: _neutral(m, action="CONFIG_ERROR", reason=why, expand=exp, applied=False, as_of=as_of)
                          for m in mkts}
        return out
    applied = out["enabled"]
    out["applied"] = applied
    cad = int(P["cadence_days"])
    for m in mkts:
        hist = history(lines, m, as_of=as_of, applied=applied, cadence_days=cad)
        if hist["today"] is not None and not (recompute and not hist["today"].get("weekly")):
            out["markets"][m] = _carry(hist["today"], as_of=as_of)
            continue
        prev = hist["prev"]
        age = (as_of - _d(prev.get("as_of"))).days if prev is not None else None
        if not recompute and prev is not None and age is not None and age < cad:
            out["markets"][m] = _carry(prev, as_of=as_of)
            continue
        try:
            res = _compute(code, m, cfg, P, as_of=as_of, applied=applied, hist=hist, base_dir=base_dir)
            res["weekly"] = bool(recompute)          # lần tính của lượt tuần (số BusMetrics vừa kéo)
            if isinstance(res.get("entry"), dict) and isinstance(res["entry"].get("detail"), dict):
                res["entry"]["detail"]["weekly"] = bool(recompute)
            out["markets"][m] = res
        except (V.ConfigError, T.ConfigError) as exc:
            out["markets"][m] = _neutral(m, action="CONFIG_ERROR", reason=f"cấu hình phanh giá trị sai — {exc}",
                                         expand="block" if applied else "neutral", applied=False, as_of=as_of)
    return out


def market_result(va: Optional[Mapping[str, Any]], market: str) -> dict[str, Any]:
    return dict(((va or {}).get("markets") or {}).get(market) or {})


def k_env_for(va: Optional[Mapping[str, Any]], market: str) -> Optional[float]:
    """Hệ số nhân trần tháng của ô (≤ 1); None khi không áp (tính năng chưa khai / chưa bật / không mục tiêu)."""
    m = market_result(va, market)
    k = _f(m.get("k_env"))
    if not m or k is None or abs(k - 1.0) < 1e-9:
        return None
    return k


def cell_view(va: Optional[Mapping[str, Any]], market: str) -> dict[str, Any]:
    """Tóm tắt gắn vào CellMetrics.value_guard (policy/diagnose/report đọc). Rỗng khi tính năng chưa khai."""
    m = market_result(va, market)
    if not m:
        return {}
    keys = ("market", "as_of", "applied", "k", "k_env", "expand", "action", "reason", "infeasible", "weeks_below",
            "stale", "r", "ratio", "ratio_raw", "me_re", "target", "target_source", "me_re_kpi", "ads_share",
            "window_start", "window_end", "carried_from", "fresh")
    return {k: m.get(k) for k in keys if k in m}


def ledger_entries(va: Optional[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Dòng sổ VALUE_FACTOR của các lần tính MỚI trong lượt này (runner ghi)."""
    out = []
    for m in sorted(((va or {}).get("markets") or {})):
        e = ((va or {})["markets"][m] or {}).get("entry")
        if e:
            out.append(T.to_jsonable(e))
    return out


def pull_needed(control: T.ControlFile) -> bool:
    """Job tuần kéo BusMetrics khi sản phẩm có khai khối value_guard (kể cả đang tắt — SHADOW cần số để in)."""
    return getattr(control, "value_guard", None) is not None


def pull_command(code: str, as_of: date, *, python: Optional[str] = None) -> list[str]:
    """Lệnh kéo BusMetrics của job tuần (CHỈ dựng — runner chạy). Một nguồn với ASA: lõi value.build_pull_command."""
    return V.build_pull_command(code, as_of, python=python)
