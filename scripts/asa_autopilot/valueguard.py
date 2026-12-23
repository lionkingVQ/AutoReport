"""valueguard — nối lõi `autopilot_core.value` (LTV/CAC cấp THỊ TRƯỜNG) vào ASA Autopilot (SPEC v2 §C · rep_37).

Định nghĩa giữ đúng repo: LTV/CAC = Σ Re ÷ Σ ME tổng của thị trường (= 1 ÷ Me/Re), cửa sổ 28 ngày kết thúc D − 3,
tính MỖI TUẦN một lần (job tuần `quality-weekly` trên runner) → một dòng sổ VALUE_WEEK cho mọi thị trường khai trong
`control.value_guard` (để hệ số trước, số tuần dưới ngưỡng, độ cũ đọc lại được từ sổ — tái lập được).

Đòn bẩy là TRẦN CHI (phong bì), KHÔNG phải trần CPI (rep_37 §4.3): hệ số k_m nhân vào phân bổ (`allocate.allocate`
tham số `value_k`):
  * K = Σ_m tỉ_trọng_chi_28_ngày_m × k_m → mức tự vượt = mức tự vượt × K (kẹp ≤ min(trần LEADER, trần cứng));
  * thị trường có chi mà hệ số chặn nới (k < 1 hoặc dữ liệu lỗi/cũ) → KHÔNG tự vượt 100% kế hoạch (mức tự vượt
    = min(1, K) — K < 1 thì R7 cắt dự phóng về K × kế hoạch);
  * trần ngân sách ngày theo ô chia lại theo tỉ trọng × k_m (Σ không đổi).
Trần cứng của writer (spend tháng dự phóng ≤ 150% kế hoạch, bid ≤ 1,0 × KPI…) không đổi; KPI CPI không bao giờ đổi
theo LTV/CAC.

`control.value_guard.enabled` = false → CHỈ tính + ghi sổ + in báo cáo (SHADOW giá trị), không áp hệ số vào trần chi.
Đọc lỗi = từ chối nới: không có dòng sổ tuần còn hạn / khối control đã đổi so với dòng sổ → k = min(k cũ, 1), chặn nới.

    cfg(bundle) · enabled(bundle) · params(bundle) · markets(vg) · cfg_sha(vg)
    assess_all(code, bundle, lines, as_of)      tính một bước tuần cho mọi thị trường (đọc BusMetrics qua product.py)
    current(lines, bundle, today)               trạng thái cho lượt hằng ngày (từ dòng sổ VALUE_WEEK mới nhất)
    alloc_factors(cur)                          {thị trường: {k, expand}} cho allocate (None khi tắt / chưa khai)
    alerts(cur) · annotate_reviews(reviews, cur) · public(cur)

Không mã sản phẩm, thị trường, KPI nào nằm trong file này."""
from __future__ import annotations

import hashlib
import json
import math
import sys
from datetime import date
from pathlib import Path
from typing import Any, Iterable, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from autopilot_core import feasibility as F  # noqa: E402
from autopilot_core import value as V  # noqa: E402

EVENT = M.LedgerEvent.VALUE_WEEK
WEEK_DAYS = 7                     # nhịp tính (rep_37 §4.2): 1 lần / tuần
EXPAND_OPEN, EXPAND_BLOCK, EXPAND_NEUTRAL = "open", "block", "neutral"


# ----------------------------------------------------------------------------------------------- khai báo
def cfg(bundle: M.Bundle) -> Optional[dict]:
    vg = (bundle.control or {}).get("value_guard")
    return vg if isinstance(vg, dict) else None


def enabled(bundle: M.Bundle) -> bool:
    vg = cfg(bundle)
    return bool(vg and vg.get("enabled") is True)


def params(bundle: M.Bundle) -> dict[str, float]:
    """Khối policy `value_guard` (đã gộp _default ⊕ khối sản phẩm chỉ-siết). Thiếu / sai → ConfigError."""
    raw = bundle.p("value_guard")
    if not isinstance(raw, dict):
        raise M.ConfigError("policy thiếu khối value_guard (_default của config/asa_autopilot.json)")
    errs = V.validate_policy(raw)
    if errs:
        raise M.ConfigError("policy.value_guard sai: " + "; ".join(errs[:6]))
    return {k: float(raw[k]) for k in V.POLICY_KEYS}


def check_control(vg: Any) -> None:
    """Kiểm khối control.value_guard (gọi từ config.load_control). Sai → ConfigError (không đoán mục tiêu)."""
    if vg is None:
        return
    errs = V.validate_cfg(vg)
    if errs:
        raise M.ConfigError("control.value_guard sai: " + "; ".join(errs[:6]))
    for m in markets(vg):
        if not isinstance(m, str) or not m.strip():
            raise M.ConfigError(f"control.value_guard: mã thị trường {m!r} không hợp lệ")


def markets(vg: Optional[dict]) -> list[str]:
    """Thị trường có khai mục tiêu (targets ∪ derive_from_me_re.me_re_kpi), bỏ khoá chú thích '_…'."""
    if not isinstance(vg, dict):
        return []
    out: set[str] = set()
    for tab in (vg.get("targets"), (vg.get("derive_from_me_re") or {}).get("me_re_kpi")
                if isinstance(vg.get("derive_from_me_re"), dict) else None):
        if isinstance(tab, dict):
            out |= {str(m) for m in tab if not str(m).startswith("_")}
    return sorted(out)


def cfg_sha(vg: Optional[dict]) -> str:
    blob = json.dumps(vg or {}, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()[:16]


def _as_date(x: Any) -> Optional[date]:
    try:
        return date.fromisoformat(str(x)[:10])
    except (TypeError, ValueError):
        return None


def _fin(x: Any) -> Optional[float]:
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(float(x)):
        return None
    return float(x)


def week_id(day: date) -> str:
    y, w, _ = day.isocalendar()
    return f"{y}-W{w:02d}"


# ----------------------------------------------------------------------------------------------- sổ
def history(lines: Iterable[dict], code: str) -> list[dict]:
    """Các dòng VALUE_WEEK của sản phẩm, theo thứ tự ghi (seq)."""
    out = [r for r in (lines or []) if isinstance(r, dict) and r.get("event") == EVENT.value
           and r.get("product") == code]
    return sorted(out, key=lambda r: int(r.get("seq") or 0))


def prev_state(hist: list[dict], market: str, as_of: date) -> tuple[Optional[float], Optional[int], int]:
    """(k lần trước, số ngày đã không có tỉ số hợp lệ — None = chưa từng có, số tuần liên tiếp dưới ngưỡng)."""
    prev_k: Optional[float] = None
    weeks_below = 0
    last_valid: Optional[date] = None
    for rec in hist:
        m = ((rec.get("markets") or {}).get(market)) or {}
        if not m:
            continue
        k = _fin(m.get("k"))
        if k is not None and k > 0:
            prev_k = k
        try:
            weeks_below = max(0, int(m.get("weeks_below") or 0))
        except (TypeError, ValueError):
            weeks_below = 0
        if _fin(m.get("r")) is not None:
            d = _as_date(rec.get("as_of"))
            if d is not None:
                last_valid = d
    stale = None if last_valid is None else max(0, (as_of - last_valid).days)
    return prev_k, stale, weeks_below


# ----------------------------------------------------------------------------------------------- tính tuần
def _market_row(res: dict) -> dict:
    lv = res.get("ltv_cac") or {}
    tg = res.get("target") or {}
    f = res.get("factor") or {}
    ratio = _fin(lv.get("ratio"))
    return F.clean({
        "window_start": lv.get("window_start"), "window_end": lv.get("window_end"),
        "ltv_cac": ratio, "ltv_cac_raw": _fin(lv.get("ratio_raw")), "re": _fin(lv.get("re")), "me": _fin(lv.get("me")),
        "me_re": (1.0 / ratio) if ratio else None, "days_covered": lv.get("days_covered"),
        "stale_days": lv.get("stale_days"), "data_ok": bool(lv.get("ok")), "data_reasons": list(lv.get("reasons") or [])[:3],
        "target": _fin(tg.get("target")) if tg else None, "target_source": tg.get("source") if tg else None,
        "target_key": tg.get("key") if tg else None, "granularity": tg.get("granularity") if tg else None,
        "me_re_kpi": _fin(tg.get("me_re_kpi")) if tg else None, "ads_share": _fin(tg.get("ads_share")) if tg else None,
        "r": _fin(res.get("r")), "cv": _fin((res.get("cv") or {}).get("cv")),
        "k": _fin(f.get("k")), "prev_k": _fin(f.get("prev_k")), "action": f.get("action"), "expand": f.get("expand"),
        "stale": bool(f.get("stale")), "infeasible": bool(f.get("infeasible")),
        "weeks_below": int(f.get("weeks_below") or 0), "band": _fin(f.get("band")), "reason": f.get("reason"),
    })


def assess_all(code: str, bundle: M.Bundle, lines: Iterable[dict], as_of: date, *,
               base_dir: Optional[Path] = None) -> Optional[dict]:
    """Một bước tuần cho mọi thị trường khai trong control.value_guard. None khi control không có khối này.
    Khai báo sai → ConfigError. Đọc dữ liệu lỗi ở một thị trường → thị trường đó stale (giữ k cũ / về 1,0, chặn nới)."""
    vg = cfg(bundle)
    if vg is None:
        return None
    check_control(vg)
    P = params(bundle)
    # MỘT bước hệ số mỗi tuần: lần chạy lại trong CÙNG tuần (thử lại theo lịch khi một thị trường thiếu dữ liệu, hoặc
    # --force) tính từ trạng thái của TUẦN TRƯỚC — không lấy k / số tuần dưới ngưỡng từ dòng vừa ghi của chính tuần
    # này (nếu lấy: k bị chỉnh thêm một bước và weeks_below cộng thêm 1 mỗi lần chạy lại → phá bước tối đa/tuần và
    # luật "infeasible_weeks TUẦN liên tiếp").
    wk = week_id(as_of)
    hist = [r for r in history(lines, code) if r.get("week") != wk]
    out: dict[str, dict] = {}
    for m in markets(vg):
        prev_k, stale_for, wb = prev_state(hist, m, as_of)
        try:
            res = V.assess(code, m, as_of, vg, P, prev_k=prev_k, stale_for_days=stale_for, weeks_below=wb,
                           base_dir=base_dir)
            row = _market_row(res)
            if res.get("target") is None:
                row.update(k=1.0, expand=EXPAND_NEUTRAL, action="NO_TARGET")
        except V.ConfigError as e:
            raise M.ConfigError(f"value_guard {m}: {e}") from e
        except Exception as e:  # noqa: BLE001 — đọc lỗi = stale (không nới), không làm sập job
            f = V.factor(None, prev_k, None, P, stale_for_days=stale_for, weeks_below=wb)
            row = F.clean({"data_ok": False, "data_reasons": [f"không đọc được BusMetrics: {type(e).__name__}: {e}"[:200]],
                           "k": f["k"], "prev_k": f.get("prev_k"), "action": f["action"], "expand": f["expand"],
                           "stale": True, "infeasible": False, "weeks_below": wb, "reason": f["reason"]})
        out[m] = row
    return {"as_of": as_of.isoformat(), "week": week_id(as_of), "enabled": vg.get("enabled") is True,
            "cfg_sha": cfg_sha(vg), "revenue_basis": vg.get("revenue_basis"), "cost_basis": vg.get("cost_basis"),
            "platforms": list(vg.get("platforms") or []), "markets": out,
            "params": {k: P[k] for k in ("window_days", "settle_lag_days", "k_min", "k_max", "min_spend_x_plan",
                                         "infeasible_ratio", "infeasible_weeks", "stale_max_days")}}


def record_fields(rec: dict) -> dict:
    """Trường của dòng sổ VALUE_WEEK (không có chữ tự do ngoài lý do máy sinh)."""
    return {k: v for k, v in rec.items() if k != "product"}


def week_done(lines: Iterable[dict], code: str, week: str, sha: str) -> Optional[dict]:
    """Dòng VALUE_WEEK cùng tuần + cùng khối control mà mọi thị trường đọc được → đã tính (bỏ qua, trừ --force)."""
    for rec in reversed(history(lines, code)):
        if rec.get("week") == week and rec.get("cfg_sha") == sha:
            if all((m or {}).get("data_ok") for m in (rec.get("markets") or {}).values()):
                return rec
            return None
    return None


# ----------------------------------------------------------------------------------------------- lượt hằng ngày
def current(lines: Iterable[dict], bundle: M.Bundle, today: date) -> dict:
    """Trạng thái giá trị cho lượt hằng ngày từ dòng VALUE_WEEK mới nhất. {configured, enabled, source, week, as_of,
    markets{m: {...k, expand}}, reason}. source: ledger | none | stale | cfg_changed (ba cái sau: chặn nới, k ≤ 1)."""
    vg = cfg(bundle)
    if vg is None:
        return {"configured": False, "enabled": False, "markets": {}}
    P = params(bundle)
    sha = cfg_sha(vg)
    hist = history(lines, bundle.product)
    rec = hist[-1] if hist else None
    out: dict[str, Any] = {"configured": True, "enabled": vg.get("enabled") is True, "cfg_sha": sha,
                           "disabled_reason": str(vg.get("_disabled_reason") or "") if vg.get("enabled") is not True else "",
                           "params": {k: P[k] for k in ("k_min", "k_max", "min_spend_x_plan", "infeasible_ratio",
                                                        "infeasible_weeks", "stale_max_days")},
                           "markets": {}}
    max_age = WEEK_DAYS + int(P["stale_max_days"])
    rd = _as_date(rec.get("as_of")) if rec else None
    if rec is None or rd is None:
        source, why = "none", "chưa có lần tính LTV/CAC tuần nào trên sổ"
    elif rec.get("cfg_sha") != sha:
        source, why = "cfg_changed", "khối value_guard của control đã đổi sau lần tính tuần gần nhất — chờ job tuần tính lại"
    elif (today - rd).days > max_age:
        source, why = "stale", f"lần tính tuần gần nhất {rd.isoformat()} cũ hơn {max_age} ngày (job tuần không chạy?)"
    elif (today - rd).days > WEEK_DAYS:
        # lỡ một lượt job tuần: còn giữ phần CẮT (k < 1) của tuần trước, nhưng KHÔNG nới trên số đã quá một tuần
        source, why = "late", (f"lần tính tuần gần nhất {rd.isoformat()} đã quá {WEEK_DAYS} ngày (lỡ job tuần) — "
                               "giữ phần cắt, chặn nới tới khi job tuần tính lại")
    else:
        source, why = "ledger", ""
    out.update(source=source, reason=why, week=(rec or {}).get("week"), as_of=(rec or {}).get("as_of"),
               assessed_at=(rec or {}).get("ts"))
    rmk = (rec or {}).get("markets") or {}
    for m in markets(vg):
        row = dict(rmk.get(m) or {})
        k = _fin(row.get("k"))
        if source != "ledger":
            k = 1.0 if (k is None or source == "stale") else min(k, 1.0)
            row.update(k=k, expand=EXPAND_BLOCK, held=source, held_reason=why)
        elif k is None or k <= 0:
            row.update(k=1.0, expand=EXPAND_BLOCK, held="bad_row", held_reason="dòng sổ thiếu hệ số hợp lệ")
        elif row.get("expand") not in (EXPAND_OPEN, EXPAND_BLOCK, EXPAND_NEUTRAL):
            row["expand"] = EXPAND_BLOCK
        out["markets"][m] = row
    return out


def alloc_factors(cur: Optional[dict]) -> Optional[dict]:
    """{thị trường: {k, expand}} cho allocate — None khi chưa khai hoặc enabled=false (SHADOW giá trị: không áp)."""
    if not cur or not cur.get("configured") or not cur.get("enabled"):
        return None
    return {m: {"k": float(r.get("k") or 1.0), "expand": str(r.get("expand") or EXPAND_BLOCK)}
            for m, r in (cur.get("markets") or {}).items()}


def alerts(cur: Optional[dict]) -> list[dict]:
    """Cảnh báo (trong báo cáo ngày, không khẩn): KPI Me/Re không khả thi (ngừng cắt — người xem lại KPI Me/Re);
    hệ số đang chặn nới vì dữ liệu (chỉ khi bật)."""
    out: list[dict] = []
    if not cur or not cur.get("configured"):
        return out
    for m, r in sorted((cur.get("markets") or {}).items()):
        if r.get("infeasible"):
            out.append({"kind": "ME_RE_KHA_THI", "priority": "P1", "market": m, "subject": f"value_infeasible:{m}",
                        "text": f"KPI Me/Re {m} không khả thi: LTV/CAC 28 ngày chỉ bằng "
                                f"{_pct(r.get('r'))} mục tiêu {r.get('weeks_below')} tuần liên tiếp — máy ngừng cắt "
                                "trần chi thêm; người xem lại KPI Me/Re (control.value_guard)"})
    if cur.get("enabled") and cur.get("source") != "ledger":
        out.append({"kind": "GIA_TRI", "subject": f"value_stale:{cur.get('source')}",
                    "text": f"Hệ số giá trị LTV/CAC chưa dùng được ({cur.get('reason')}) — máy không tự vượt 100% kế "
                            "hoạch tới khi job tuần tính lại"})
    return out


def _pct(x: Any) -> str:
    v = _fin(x)
    if v is None:
        return "—"
    s = f"{v * 100:,.0f}".replace(",", ".")
    return f"{s}%"


def annotate_reviews(reviews: list[dict], cur: Optional[dict]) -> None:
    """Gắn số giá trị (LTV/CAC, Me/Re, mục tiêu, k) của thị trường vào từng đề xuất xem lại KPI; phương án nâng KPI
    kèm LTV/CAC ước tính ở KPI mới (cận XẤU NHẤT: giả định mọi chi của thị trường đổi theo CPI — feasibility.ltv_cac_at
    với ads_share = 1)."""
    if not reviews or not cur or not cur.get("configured"):
        return
    for rv in reviews:
        r = (cur.get("markets") or {}).get(rv.get("market"))
        if not r:
            continue
        info = {k: r.get(k) for k in ("ltv_cac", "me_re", "target", "me_re_kpi", "ads_share", "r", "k",
                                      "infeasible", "window_start", "window_end")}
        info["enabled"] = bool(cur.get("enabled"))
        rv["value"] = F.clean(info)
        for pr in rv.get("proposals") or []:
            if pr.get("kpi_new") is not None and rv.get("direction") == "UP":
                pr["ltv_cac_at_new_kpi"] = F.ltv_cac_at(pr.get("kpi_new"), ltv_cac_now=r.get("ltv_cac"),
                                                       cpi_now=rv.get("kpi"), ads_share=1.0)


def public(cur: Optional[dict]) -> Optional[dict]:
    if cur is None:
        return None
    return F.clean(cur)


def preview(code: str, bundle: M.Bundle, lines: Iterable[dict], today: date) -> Optional[dict]:
    """Số tính tại chỗ CHỈ để hiển thị khi sổ chưa có dòng tuần còn hạn (không áp, không ghi sổ). Lỗi → None."""
    try:
        return assess_all(code, bundle, lines, today)
    except Exception:  # noqa: BLE001
        return None
