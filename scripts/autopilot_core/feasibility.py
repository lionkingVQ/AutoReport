#!/usr/bin/env python3
"""feasibility — phát hiện "KPI CPI không thể đạt" cho MỘT ô (sản phẩm × thị trường × network), dùng chung UAC + ASA.

Hàm THUẦN: không đọc file, không mạng, không import engine (bất biến 9). Bên gọi (engine) đưa chuỗi ngày, KPI, số bước
siết, cờ loại trừ; module trả dict thuần (JSON được, KHÔNG có inf/NaN — số không xác định = None). Chữ trong kết quả
chỉ là MÃ lý do + nhãn tiếng Việt KHÔNG kèm số: engine tự định dạng số bằng `_num` của mình khi in báo cáo/thư.

Thiết kế theo rep_39 §6 (P1–P4):
  P1  assess_cell()          trạng thái ô FEASIBLE / AT_RISK / INFEASIBLE (đủ cả bốn điều kiện, xem dưới)
      fit_curve() + Curve    đường cong chi–CPI log–log: CPI = B·S^κ (S = chi/ngày — đòn bẩy máy điều khiển, đo ít
                             nhiễu), WLS trọng số Poisson, khoảng 80% (t theo bậc tự do n − 2); suy ra theo volume
                             V = S/CPI: ε = κ/(1 − κ), CPI biên = CPI/(1 − κ)
      feasible_cpi()         CPI khả thi tại volume kế hoạch (kèm LTV/CAC tương ứng nếu bên gọi có số LTV/CAC hiện tại)
  P2  volume_floor() + floor_check()   sàn volume, ngoại lệ phanh 0-install, trần chống đốt tiền hard_max_cpi_x_kpi
  P3  kpi_review_options()   3 phương án có số: (a) nâng KPI kẹp +30% · (b) giữ KPI chấp nhận volume X · (c) giảm ngân
                             sách tháng; review_due() — INFEASIBLE liên tục ≥ 7 ngày; clamp_kpi_override() ≤ 1,3 × KPI
                             control. Máy KHÔNG BAO GIỜ tự nâng KPI: mọi phương án đều requires_human=True.
  P4  underdelivery()        cờ UNDERDELIVERY: pace < 0,85 liên tục ≥ 10 ngày VÀ (mCPI_lo80 ≥ KPI hoặc luật scale bị
                             cổng mCPI chặn) — kèm "chi tối đa ở KPI ≈ X/ngày (Y% kế hoạch)" khi có đường cong.

Tham số: dict `policy` — nhận cả khối phẳng {"min_days": 14, …} lẫn policy đầy đủ {"feasibility": {…}}. Khoá thiếu →
mặc định dưới đây; khoá sai kiểu/âm → ValueError (bên gọi coi là lỗi cấu hình, không đoán).

    min_days                      14     ngày quan sát tối thiểu trước khi được kết luận INFEASIBLE
    at_risk_min_days              7      ngày tối thiểu để gắn AT_RISK theo CPI
    min_tighten_steps             2      số bước siết đã chạy (hoặc bị trần luỹ kế / sàn / chờ duyệt chặn: blocked=True)
    gap_tol                       0.05   CPI14_lo80 phải > KPI × (1 + gap_tol)
    window_days                   14     cửa sổ CPI (ngày CÓ CHI gần nhất, trong lookback_days)
    lookback_days                 28     ô đã tắt hẳn → vẫn đọc 14 ngày có chi gần nhất trong 28 ngày
    ladder_min_net_volume         0.85   volume ròng ≤ ngưỡng này × đầu thang (khớp watch.ladder)
    net_volume_window_days        7      cửa sổ volume "hiện tại" khi bên gọi không đưa net_volume_ratio
    z80                           1.2816 z cho khoảng 80% hai phía (khớp metrics.ci_z80 của engine)
    phi                           1.0    hệ số phân tán quá mức của install (≥ 1)
    curve_min_points              3      số điểm tối thiểu để khớp đường cong
    curve_min_spread              1.1    max(V)/min(V) tối thiểu giữa các điểm
    curve_settle_days             1      bỏ N ngày ngay sau mỗi lần đổi khi cắt đoạn
    curve_min_segment_days        3      đoạn ngắn hơn thì bỏ
    prior_epsilon                 0.5    ε giả định khi chưa đủ điểm (kết quả gắn basis="prior", không có khoảng tin cậy)
    volume_floor_x_baseline       0.5    sàn volume = 0,5 × volume mốc (control ghi đè: min_installs_per_day)
    hard_max_cpi_x_kpi            2.0    CPI ô > 2 × KPI → sàn không giữ nữa (dừng được nhưng T1 + cảnh báo)
    kpi_up_max_pct                30     phương án (a) nâng KPI tối đa +30% so với KPI đang dùng
    kpi_override_max_x            1.3    KPI duyệt lưu trên sổ ≤ 1,3 × KPI control
    review_after_infeasible_days  7      INFEASIBLE liên tục ≥ 7 ngày → đến hạn đề xuất KPI_REVIEW
    underdelivery_pace_max        0.85   pace dưới ngưỡng này tính là thiếu tiêu
    underdelivery_min_days        10     số ngày liên tục thiếu tiêu tối thiểu

    python scripts/autopilot_core/feasibility.py --selftest
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import dataclass, field
from datetime import date, timedelta
from typing import Any, Iterable, Mapping, Optional, Sequence

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except Exception:  # noqa: BLE001
            pass

FEASIBLE, AT_RISK, INFEASIBLE = "FEASIBLE", "AT_RISK", "INFEASIBLE"
STATES = (FEASIBLE, AT_RISK, INFEASIBLE)
STATE_LABEL_VI = {FEASIBLE: "khả thi", AT_RISK: "có nguy cơ không đạt KPI", INFEASIBLE: "KPI không khả thi"}
EXCLUSIONS = ("learning", "seasonal_freeze", "integrity_gate")
EXCLUSION_LABEL_VI = {"learning": "đang học (learning)", "seasonal_freeze": "cửa sổ đóng băng mùa vụ",
                      "integrity_gate": "cổng toàn vẹn dữ liệu trượt"}
REASON_LABEL_VI = {
    "MIN_DAYS": "chưa đủ ngày quan sát",
    "MIN_STEPS": "chưa đủ bước siết",
    "CPI_NOT_ABOVE_KPI": "cận lạc quan của CPI chưa vượt KPI",
    "VOLUME_NOT_DROPPED": "volume ròng chưa giảm tới ngưỡng",
    "NO_SPEND_WINDOW": "không có ngày nào có chi trong cửa sổ",
    "EXCLUDED": "đang trong giai đoạn loại trừ",
}
FLOOR_VERDICT_LABEL_VI = {
    "ALLOW": "trên sàn volume — được chạy",
    "ALLOW_SAFETY": "phanh an toàn (chi mà 0 install) — được chạy",
    "MANUAL": "rơi dưới sàn volume — hạ thành MANUAL + cảnh báo P1",
    "ALLOW_T1": "CPI vượt trần chống đốt tiền — được dừng nhưng T1 + cảnh báo",
}
OPTION_LABEL_VI = {"a": "nâng KPI tới CPI khả thi (kẹp mức tăng)",
                   "b": "giữ KPI, chấp nhận volume thấp hơn",
                   "c": "giảm ngân sách tháng về mức chi được ở KPI"}

DEFAULTS: dict[str, float] = {
    "min_days": 14, "at_risk_min_days": 7, "min_tighten_steps": 2, "gap_tol": 0.05, "window_days": 14,
    "lookback_days": 28, "ladder_min_net_volume": 0.85, "net_volume_window_days": 7, "z80": 1.2816, "phi": 1.0,
    "curve_min_points": 3, "curve_min_spread": 1.1, "curve_settle_days": 1, "curve_min_segment_days": 3,
    "prior_epsilon": 0.5, "volume_floor_x_baseline": 0.5, "hard_max_cpi_x_kpi": 2.0, "kpi_up_max_pct": 30,
    "kpi_override_max_x": 1.3, "review_after_infeasible_days": 7, "underdelivery_pace_max": 0.85,
    "underdelivery_min_days": 10,
}
_INT_KEYS = {"min_days", "at_risk_min_days", "min_tighten_steps", "window_days", "lookback_days",
             "net_volume_window_days", "curve_min_points", "curve_settle_days", "curve_min_segment_days",
             "review_after_infeasible_days", "underdelivery_min_days"}
# t một phía 0,90 (khoảng 80% hai phía) theo bậc tự do; df lớn → z80
_T90 = {1: 3.078, 2: 1.886, 3: 1.638, 4: 1.533, 5: 1.476, 6: 1.440, 7: 1.415, 8: 1.397, 9: 1.383, 10: 1.372,
        12: 1.356, 15: 1.341, 20: 1.325, 30: 1.310}


# ------------------------------------------------------------------------------------------------ tiện ích
def params(policy: Optional[Mapping[str, Any]] = None) -> dict[str, float]:
    """Gộp policy với DEFAULTS. Nhận {"feasibility": {...}} hoặc khối phẳng. Sai kiểu / âm → ValueError."""
    src: Mapping[str, Any] = {}
    if policy:
        inner = policy.get("feasibility") if isinstance(policy, Mapping) else None
        src = inner if isinstance(inner, Mapping) else policy
    out = dict(DEFAULTS)
    for k in DEFAULTS:
        if k not in src or src[k] is None:
            continue
        v = src[k]
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(float(v)) or float(v) < 0:
            raise ValueError(f"feasibility.{k} phải là số ≥ 0 (nhận {v!r})")
        out[k] = int(v) if k in _INT_KEYS else float(v)
    if out["phi"] < 1.0:
        raise ValueError("feasibility.phi phải ≥ 1")
    if out["curve_min_points"] < 2:
        raise ValueError("feasibility.curve_min_points phải ≥ 2")
    return out


def _fin(x: Any) -> Optional[float]:
    """float hữu hạn hoặc None (không bao giờ trả inf/NaN)."""
    try:
        f = float(x)
    except (TypeError, ValueError):
        return None
    return f if math.isfinite(f) else None


def clean(v: Any) -> Any:
    """Đệ quy: inf/NaN → None, tuple → list, date → ISO — để json.dumps(allow_nan=False) không nổ."""
    if isinstance(v, float):
        return v if math.isfinite(v) else None
    if isinstance(v, Mapping):
        return {str(k): clean(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [clean(x) for x in v]
    if isinstance(v, date):
        return v.isoformat()
    return v


def _day(x: Any) -> date:
    if isinstance(x, date):
        return x
    return date.fromisoformat(str(x)[:10])


def _t90(df: int, z80: float) -> float:
    if df <= 0:
        return z80
    if df in _T90:
        return _T90[df]
    for k in sorted(_T90):
        if k > df:
            return _T90[k]
    return z80


def normalize_series(series: Iterable[Any]) -> list[tuple[date, float, float]]:
    """Chuỗi ngày → [(ngày, chi, install)] tăng dần, gộp ngày trùng. Mỗi phần tử: (ngày, chi, install) hoặc mapping có
    day|date, spend|cost, installs|conversions. Chi/install âm hoặc không phải số → ValueError (đọc lỗi = từ chối)."""
    acc: dict[date, list[float]] = {}
    for row in series or ():
        if isinstance(row, Mapping):
            d = row.get("day", row.get("date"))
            s = row.get("spend", row.get("cost"))
            i = row.get("installs", row.get("conversions"))
        else:
            d, s, i = row[0], row[1], row[2]
        dd = _day(d)
        sf, inf_ = _fin(s if s is not None else 0.0), _fin(i if i is not None else 0.0)
        if sf is None or inf_ is None or sf < 0 or inf_ < 0:
            raise ValueError(f"chuỗi ngày {dd}: chi/install không hợp lệ ({s!r}, {i!r})")
        cur = acc.setdefault(dd, [0.0, 0.0])
        cur[0] += sf
        cur[1] += inf_
    return [(d, v[0], v[1]) for d, v in sorted(acc.items())]


def cpi_window(rows: Sequence[tuple[date, float, float]], *, z80: float = DEFAULTS["z80"],
               phi: float = DEFAULTS["phi"]) -> dict[str, Any]:
    """CPI của một cửa sổ + khoảng 80% (install ~ Poisson × phi). lo80 = cận LẠC QUAN (CPI thấp nhất còn hợp lý).
    0 install mà có chi → cpi None, lo80 = chi ÷ (z·√phi) (hữu hạn), hi80 None (không chặn trên)."""
    n = len(rows)
    s = sum(r[1] for r in rows)
    i = sum(r[2] for r in rows)
    sd = math.sqrt(phi * max(i, 1.0))
    lo = s / (i + z80 * sd) if s > 0 else None
    hi_den = i - z80 * sd
    hi = s / hi_den if s > 0 and hi_den > 0 else None
    return {"days": n, "spend": s, "installs": i, "cpi": s / i if i > 0 else None, "cpi_lo80": lo, "cpi_hi80": hi,
            "spend_pd": s / n if n else None, "ipd": i / n if n else None}


def _window_rows(rows: Sequence[tuple[date, float, float]], end: date, days: int) -> list[tuple[date, float, float]]:
    start = end - timedelta(days=days - 1)
    return [r for r in rows if start <= r[0] <= end]


def _trailing_zero_spend(rows: Sequence[tuple[date, float, float]], end: date) -> int:
    """Số ngày liên tục (lịch) tới `end` có chi = 0 (ngày không có dòng tính là 0)."""
    have = {r[0]: r[1] for r in rows}
    n, d = 0, end
    first = rows[0][0] if rows else end
    while d >= first and have.get(d, 0.0) <= 0:
        n += 1
        d -= timedelta(days=1)
    return n


# ------------------------------------------------------------------------------------------------ P1 trạng thái ô
def assess_cell(series: Iterable[Any], *, kpi: float, tighten_steps: int = 0, blocked: bool = False,
                net_volume_ratio: Optional[float] = None, baseline_ipd: Optional[float] = None,
                exclusions: Iterable[str] = (), policy: Optional[Mapping[str, Any]] = None,
                as_of: Optional[Any] = None, volume_capped: Optional[bool] = None) -> dict[str, Any]:
    """Trạng thái khả thi của một ô.

    INFEASIBLE khi đủ CẢ BỐN:
      1. ≥ min_days ngày quan sát;
      2. ≥ min_tighten_steps bước siết đã chạy, HOẶC blocked=True (bước siết bị trần luỹ kế / sàn / chờ duyệt chặn);
      3. CPI14_lo80 > kpi × (1 + gap_tol) — cửa sổ = window_days ngày CÓ CHI gần nhất trong lookback_days;
      4. volume ròng ≤ ladder_min_net_volume × đầu thang (bên gọi đưa net_volume_ratio từ watch.ladder; không có thì
         tính thô: ipd net_volume_window_days ngày cuối ÷ baseline_ipd, mặc định ipd của 7 ngày đầu chuỗi),
         HOẶC volume_capped=True: máy không siết được thêm vì một chặn CẤU TRÚC (sàn volume giữ lệnh, ô đang giữ chờ
         xem lại KPI) nên không thể có bằng chứng "siết tốn volume". `volume_capped=None` (mặc định) = lấy theo
         `blocked` (cách cũ — bên gọi mà `blocked` vốn chỉ mang chặn cấu trúc/giữ trễ). Bên gọi có `blocked` gồm cả
         lệnh siết người CHƯA trả lời phải truyền `volume_capped` riêng: người im lặng không chứng minh KPI bất khả
         (phản biện v2 B — một lệnh hạ tCPA hết hạn không được đủ để tuyên INFEASIBLE khi volume đứng yên).
    AT_RISK: cận lạc quan CPI > KPI × (1 + gap_tol) với ≥ at_risk_min_days ngày, hoặc CPI điểm > KPI mà đã có bước siết
    / bị chặn / volume ròng đã giảm tới ngưỡng. Còn lại FEASIBLE.
    Loại trừ (learning / seasonal_freeze / integrity_gate — bên gọi truyền): không bao giờ ra INFEASIBLE, hạ về
    AT_RISK (raw_state giữ kết quả chưa hạ). KPI không hợp lệ → ValueError."""
    k = _fin(kpi)
    if k is None or k <= 0:
        raise ValueError(f"kpi phải > 0 (nhận {kpi!r})")
    P = params(policy)
    rows = normalize_series(series)
    if as_of is not None:
        end = _day(as_of)
        rows = [r for r in rows if r[0] <= end]
    else:
        end = rows[-1][0] if rows else date.today()
    excl = sorted({str(x) for x in exclusions or () if x})
    n_days = len(rows)
    look = [r for r in _window_rows(rows, end, int(P["lookback_days"])) if r[1] > 0]
    win = look[-int(P["window_days"]):]
    w = cpi_window(win, z80=P["z80"], phi=P["phi"])
    gap = k * (1.0 + P["gap_tol"])
    method = "ladder"
    net = _fin(net_volume_ratio)
    if net is None:
        method = "raw"
        nv = int(P["net_volume_window_days"])
        base = _fin(baseline_ipd)
        if base is None and rows:
            first = rows[0][0]
            head = [r for r in rows if r[0] < first + timedelta(days=nv)]
            base = sum(r[2] for r in head) / len(head) if head else None
        now_rows = _window_rows(rows, end, nv)
        now_ipd = sum(r[2] for r in now_rows) / nv if rows else None
        net = now_ipd / base if base and base > 0 and now_ipd is not None else None
        if net is None:
            method = "none"
    steps = int(tighten_steps or 0)
    cond = {
        "min_days": n_days >= P["min_days"],
        "tighten": steps >= P["min_tighten_steps"] or bool(blocked),
        "cpi_above_kpi": w["cpi_lo80"] is not None and w["cpi_lo80"] > gap,
        "volume_dropped": (net is not None and net <= P["ladder_min_net_volume"])
        or bool(blocked if volume_capped is None else volume_capped),
    }
    reasons = [code for code, ok in (("MIN_DAYS", cond["min_days"]), ("MIN_STEPS", cond["tighten"]),
                                     ("CPI_NOT_ABOVE_KPI", cond["cpi_above_kpi"]),
                                     ("VOLUME_NOT_DROPPED", cond["volume_dropped"])) if not ok]
    if not win:
        reasons.append("NO_SPEND_WINDOW")
    if all(cond.values()):
        raw = INFEASIBLE
    elif cond["cpi_above_kpi"] and n_days >= P["at_risk_min_days"]:
        raw = AT_RISK
    elif w["cpi"] is not None and w["cpi"] > k and (steps >= 1 or blocked or
                                                    (net is not None and net <= P["ladder_min_net_volume"])):
        raw = AT_RISK
    else:
        raw = FEASIBLE
    state = raw
    if excl and raw == INFEASIBLE:
        state = AT_RISK
        reasons.append("EXCLUDED")
    out = {
        "state": state, "raw_state": raw, "label_vi": STATE_LABEL_VI[state], "as_of": end, "kpi": k,
        "kpi_gap": gap, "conditions": cond, "reasons": reasons, "excluded": excl, "n_days": n_days,
        "window": w, "cpi_x_kpi": (w["cpi"] / k) if w["cpi"] is not None else None,
        "net_volume_ratio": net, "net_volume_method": method, "tighten_steps": steps, "blocked": bool(blocked),
        "zero_spend_days": _trailing_zero_spend(rows, end) if rows else 0,
    }
    return clean(out)


def infeasible_streak(history: Iterable[Any]) -> int:
    """Số ngày LIÊN TỤC (lịch) tính tới ngày cuối của lịch sử mà trạng thái là INFEASIBLE.
    history: [(ngày, trạng thái)] hoặc [{"day"/"date":…, "state":…}]; ngày hở = đứt chuỗi."""
    items: dict[date, str] = {}
    for h in history or ():
        if isinstance(h, Mapping):
            items[_day(h.get("day", h.get("date")))] = str(h.get("state"))
        else:
            items[_day(h[0])] = str(h[1])
    if not items:
        return 0
    d = max(items)
    n = 0
    while items.get(d) == INFEASIBLE:
        n += 1
        d -= timedelta(days=1)
    return n


def review_due(history: Iterable[Any], policy: Optional[Mapping[str, Any]] = None) -> bool:
    """Đến hạn đề xuất KPI_REVIEW: INFEASIBLE liên tục ≥ review_after_infeasible_days."""
    return infeasible_streak(history) >= params(policy)["review_after_infeasible_days"]


# ------------------------------------------------------------------------------------------------ P1 đường cong
@dataclass
class Curve:
    """Đường cong chi–CPI log–log: log CPI = a + κ·log S (S = chi/ngày, đòn bẩy máy điều khiển, đo ít nhiễu).
    Suy ra theo volume V = S ÷ CPI: ε = κ ÷ (1 − κ) (CPI ∝ V^ε), CPI biên d(chi)/dV = CPI ÷ (1 − κ).
    Khoảng 80% (delta method, hiệp phương sai WLS của (a, κ)) — `t` theo bậc tự do n − 2."""
    usable: bool
    reason: Optional[str] = None
    basis: str = "fit"                      # fit | prior
    a: Optional[float] = None
    b: Optional[float] = None               # κ — độ co giãn CPI theo chi
    s2: float = 1.0
    t: float = DEFAULTS["z80"]
    sum_w: float = 0.0
    xbar: float = 0.0
    sxx: float = 0.0
    n: int = 0
    df: int = 0
    s_min: Optional[float] = None
    s_max: Optional[float] = None
    points: list[dict[str, Any]] = field(default_factory=list)

    # -- hiệp phương sai (a, κ); prior → không có
    def _cov(self) -> Optional[tuple[float, float, float]]:
        if self.basis != "fit" or self.sum_w <= 0 or self.sxx <= 0:
            return None
        vb = self.s2 / self.sxx
        va = self.s2 * (1.0 / self.sum_w + self.xbar ** 2 / self.sxx)
        cab = -self.s2 * self.xbar / self.sxx
        return va, vb, cab

    def _band(self, y: float, ga: float, gb: float) -> tuple[float, Optional[float], Optional[float]]:
        cv = self._cov()
        if cv is None:
            return y, None, None
        va, vb, cab = cv
        var = ga * ga * va + gb * gb * vb + 2.0 * ga * gb * cab
        se = math.sqrt(max(var, 0.0))
        return y, y - self.t * se, y + self.t * se

    def _spend_bands(self, x: float) -> tuple[float, Optional[float], Optional[float]]:
        return self._band(float(self.a) + float(self.b) * x, 1.0, x)  # type: ignore[arg-type]

    def _vol_bands(self, lv: float) -> tuple[float, Optional[float], Optional[float]]:
        """log CPI tại log V: y = (a + κ·lnV) ÷ (1 − κ)."""
        a, b = float(self.a), float(self.b)  # type: ignore[arg-type]
        d = 1.0 - b
        return self._band((a + b * lv) / d, 1.0 / d, (lv + a) / (d * d))

    def extrapolated(self, spend_pd: Optional[float]) -> Optional[bool]:
        if spend_pd is None:
            return None
        return self.s_min is None or self.s_max is None or not (
            self.s_min * 0.999 <= spend_pd <= self.s_max * 1.001)

    def epsilon(self) -> Optional[float]:
        return self.b / (1.0 - self.b) if self.b is not None and self.b < 1.0 else None

    def kappa_ci(self) -> tuple[Optional[float], Optional[float]]:
        cv = self._cov()
        if self.b is None or cv is None:
            return None, None
        se = math.sqrt(cv[1])
        return self.b - self.t * se, self.b + self.t * se

    def epsilon_ci(self) -> tuple[Optional[float], Optional[float]]:
        """Khoảng của ε (ánh xạ đơn điệu từ khoảng κ); cận trên κ ≥ 1 → None (không chặn)."""
        lo, hi = self.kappa_ci()

        def f(k: Optional[float]) -> Optional[float]:
            return k / (1.0 - k) if k is not None and k < 1.0 else None
        return f(lo), f(hi)

    # -- dự báo theo CHI
    def cpi_at_spend(self, spend_pd: float) -> dict[str, Any]:
        s = _fin(spend_pd)
        if not self.usable or s is None or s <= 0:
            return {"spend_pd": s, "cpi": None, "cpi_lo80": None, "cpi_hi80": None, "volume": None,
                    "extrapolated": None}
        c, lo, hi = self._spend_bands(math.log(s))
        cpi = _exp(c)
        return clean({"spend_pd": s, "cpi": cpi, "cpi_lo80": _exp(lo), "cpi_hi80": _exp(hi),
                      "volume": s / cpi if cpi else None, "extrapolated": self.extrapolated(s)})

    def marginal_cpi_at_spend(self, spend_pd: float) -> dict[str, Any]:
        """CPI BIÊN tại mức chi: CPI ÷ (1 − κ); khoảng = khoảng CPI ÷ (1 − κ) (bỏ qua sai số của κ ở hệ số)."""
        r = self.cpi_at_spend(spend_pd)
        if r["cpi"] is None or self.b is None or self.b >= 1.0:
            return {"spend_pd": r["spend_pd"], "mcpi": None, "mcpi_lo80": None, "mcpi_hi80": None}
        f = 1.0 / (1.0 - float(self.b))
        return clean({"spend_pd": r["spend_pd"], "mcpi": f * r["cpi"],
                      "mcpi_lo80": f * r["cpi_lo80"] if r["cpi_lo80"] is not None else None,
                      "mcpi_hi80": f * r["cpi_hi80"] if r["cpi_hi80"] is not None else None})

    # -- dự báo theo VOLUME (install/ngày)
    def cpi_at(self, volume: float) -> dict[str, Any]:
        """CPI bình quân để mua `volume` install/ngày + khoảng 80% + chi/ngày cần."""
        v = _fin(volume)
        if not self.usable or v is None or v <= 0:
            return {"volume": v, "cpi": None, "cpi_lo80": None, "cpi_hi80": None, "spend_pd": None,
                    "extrapolated": None}
        c, lo, hi = self._vol_bands(math.log(v))
        cpi = _exp(c)
        sp = v * cpi if cpi else None
        return clean({"volume": v, "cpi": cpi, "cpi_lo80": _exp(lo), "cpi_hi80": _exp(hi), "spend_pd": sp,
                      "extrapolated": self.extrapolated(sp)})

    def volume_at(self, cpi: float) -> dict[str, Any]:
        """Volume (install/ngày) và chi/ngày tại đó CPI bình quân = cpi. volume_hi80 = lạc quan (cận dưới CPI chạm
        cpi ở mức chi cao hơn), volume_lo80 = bi quan; không giao trong ±12 đơn vị log → None (không chặn)."""
        c = _fin(cpi)
        if not self.usable or c is None or c <= 0 or not self.b or self.b <= 0:
            return {"cpi": c, "volume": None, "volume_lo80": None, "volume_hi80": None, "spend_pd": None,
                    "extrapolated": None}
        y = math.log(c)
        x0 = (y - float(self.a)) / float(self.b)  # type: ignore[arg-type]
        hi = lo = None
        if self.basis == "fit":
            hi = _root(lambda x: self._spend_bands(x)[1] - y, x0, x0 + 12.0)  # type: ignore[operator]
            lo = _root(lambda x: self._spend_bands(x)[2] - y, x0 - 12.0, x0)  # type: ignore[operator]
        s = _exp(x0)
        return clean({"cpi": c, "spend_pd": s, "volume": s / c if s else None,
                      "volume_lo80": (_exp(lo) or 0.0) / c if lo is not None else None,
                      "volume_hi80": (_exp(hi) or 0.0) / c if hi is not None else None,
                      "extrapolated": self.extrapolated(s)})

    def spend_at(self, volume: float) -> Optional[float]:
        return self.cpi_at(volume)["spend_pd"]

    def marginal_cpi_at(self, volume: float) -> dict[str, Any]:
        """CPI BIÊN tại volume: d(chi)/dV = CPI(V) ÷ (1 − κ) = (1 + ε)·CPI(V)."""
        r = self.cpi_at(volume)
        if r["cpi"] is None or self.b is None or self.b >= 1.0:
            return {"volume": r["volume"], "mcpi": None, "mcpi_lo80": None, "mcpi_hi80": None}
        f = 1.0 / (1.0 - float(self.b))
        return clean({"volume": r["volume"], "mcpi": f * r["cpi"],
                      "mcpi_lo80": f * r["cpi_lo80"] if r["cpi_lo80"] is not None else None,
                      "mcpi_hi80": f * r["cpi_hi80"] if r["cpi_hi80"] is not None else None})

    def to_dict(self) -> dict[str, Any]:
        klo, khi = self.kappa_ci()
        elo, ehi = self.epsilon_ci()
        return clean({"usable": self.usable, "reason": self.reason, "basis": self.basis, "kappa": self.b,
                      "kappa_lo80": klo, "kappa_hi80": khi, "epsilon": self.epsilon(), "epsilon_lo80": elo,
                      "epsilon_hi80": ehi, "n_points": self.n, "df": self.df, "dispersion": self.s2,
                      "spend_min_pd": self.s_min, "spend_max_pd": self.s_max, "points": self.points})


def _exp(x: Optional[float]) -> Optional[float]:
    if x is None:
        return None
    try:
        v = math.exp(x)
    except OverflowError:
        return None
    return v if math.isfinite(v) else None


def _root(g, lo: float, hi: float, it: int = 80) -> Optional[float]:
    glo, ghi = g(lo), g(hi)
    if glo == 0:
        return lo
    if ghi == 0:
        return hi
    if (glo < 0) == (ghi < 0):
        return None
    for _ in range(it):
        mid = (lo + hi) / 2.0
        gm = g(mid)
        if (gm < 0) == (glo < 0):
            lo, glo = mid, gm
        else:
            hi = mid
    return (lo + hi) / 2.0


def points_from_segments(series: Iterable[Any], change_days: Iterable[Any], *,
                         policy: Optional[Mapping[str, Any]] = None) -> list[dict[str, Any]]:
    """Cắt chuỗi ngày tại các ngày đổi (bước siết/tăng), bỏ curve_settle_days ngày ngay sau mỗi lần đổi, gộp mỗi đoạn
    thành một điểm {spend_pd, volume (install/ngày), cpi, installs, spend, days, start, end}. Đoạn <
    curve_min_segment_days ngày hoặc 0 install bị bỏ."""
    P = params(policy)
    rows = normalize_series(series)
    if not rows:
        return []
    cuts = sorted({_day(d) for d in change_days or ()})
    bounds = [rows[0][0]] + [c for c in cuts if rows[0][0] < c <= rows[-1][0]]
    pts: list[dict[str, Any]] = []
    for idx, start in enumerate(bounds):
        stop = bounds[idx + 1] if idx + 1 < len(bounds) else rows[-1][0] + timedelta(days=1)
        s0 = start + timedelta(days=int(P["curve_settle_days"])) if idx > 0 else start
        seg = [r for r in rows if s0 <= r[0] < stop]
        if len(seg) < P["curve_min_segment_days"]:
            continue
        sp, ins = sum(r[1] for r in seg), sum(r[2] for r in seg)
        if ins <= 0 or sp <= 0:
            continue
        pts.append({"spend_pd": sp / len(seg), "volume": ins / len(seg), "cpi": sp / ins, "installs": ins,
                    "spend": sp, "days": len(seg), "start": seg[0][0].isoformat(), "end": seg[-1][0].isoformat()})
    return pts


def fit_curve(points: Iterable[Any], *, policy: Optional[Mapping[str, Any]] = None) -> Curve:
    """Khớp log CPI = a + κ·log S bằng WLS, trọng số w = install ÷ phi (var log CPI ≈ phi/install). Hệ số phân tán
    s2 = max(1, χ²/df); khoảng dùng t(df) (df = n − 2, df lớn → z80) — nhiễu ngoài Poisson (chi lệch ngày, mùa vụ)
    không nằm trong trọng số nên với 3 điểm phải dùng t rộng.
    Điểm: mapping {spend_pd, cpi, installs} (thiếu spend_pd thì = volume × cpi) hoặc tuple (spend_pd, cpi, installs).
    Không dùng được → Curve(usable=False, reason): too_few_points · narrow_spend_spread (max/min chi < curve_min_spread)
    · kappa_not_positive (CPI không tăng theo chi — không ngoại suy được) · saturated (κ ≥ 1: chi thêm ra ít install
    hơn — trần volume)."""
    P = params(policy)
    pts: list[dict[str, Any]] = []
    for p in points or ():
        if isinstance(p, Mapping):
            s, c, i = _fin(p.get("spend_pd")), _fin(p.get("cpi")), _fin(p.get("installs"))
            if s is None and _fin(p.get("volume")) is not None and c is not None:
                s = float(p["volume"]) * c
        else:
            s, c, i = _fin(p[0]), _fin(p[1]), _fin(p[2] if len(p) > 2 else None)
        if s is None or c is None or s <= 0 or c <= 0:
            continue
        pts.append({"spend_pd": s, "cpi": c, "volume": s / c, "installs": i if i is not None and i > 0 else s / c})
    n = len(pts)
    base = {"n": n, "points": clean(pts), "s_min": min((p["spend_pd"] for p in pts), default=None),
            "s_max": max((p["spend_pd"] for p in pts), default=None)}
    if n < P["curve_min_points"]:
        return Curve(usable=False, reason="too_few_points", **base)
    if base["s_max"] / base["s_min"] < P["curve_min_spread"]:
        return Curve(usable=False, reason="narrow_spend_spread", **base)
    w = [p["installs"] / P["phi"] for p in pts]
    x = [math.log(p["spend_pd"]) for p in pts]
    y = [math.log(p["cpi"]) for p in pts]
    sw = sum(w)
    xb = sum(wi * xi for wi, xi in zip(w, x)) / sw
    yb = sum(wi * yi for wi, yi in zip(w, y)) / sw
    sxx = sum(wi * (xi - xb) ** 2 for wi, xi in zip(w, x))
    if sxx <= 0:
        return Curve(usable=False, reason="narrow_spend_spread", **base)
    b = sum(wi * (xi - xb) * (yi - yb) for wi, xi, yi in zip(w, x, y)) / sxx
    a = yb - b * xb
    df = n - 2
    chi2 = sum(wi * (yi - a - b * xi) ** 2 for wi, xi, yi in zip(w, x, y))
    s2 = max(1.0, chi2 / df if df > 0 else 1.0)
    cv = Curve(usable=True, basis="fit", a=a, b=b, s2=s2, t=_t90(df, P["z80"]), sum_w=sw, xbar=xb, sxx=sxx, df=df,
               **base)
    if b <= 0:
        cv.usable, cv.reason = False, "kappa_not_positive"
    elif b >= 1:
        cv.usable, cv.reason = False, "saturated"
    return cv


def prior_curve(cpi_now: float, ipd_now: float, *, policy: Optional[Mapping[str, Any]] = None) -> Curve:
    """Đường cong GIẢ ĐỊNH qua điểm hiện tại với ε = prior_epsilon (κ = ε ÷ (1 + ε)) khi chưa đủ điểm — basis="prior",
    không có khoảng tin cậy; bên gọi phải nói rõ đây là giả định."""
    P = params(policy)
    c, v = _fin(cpi_now), _fin(ipd_now)
    if c is None or v is None or c <= 0 or v <= 0 or P["prior_epsilon"] <= 0:
        return Curve(usable=False, reason="no_current_point", basis="prior")
    k = P["prior_epsilon"] / (1.0 + P["prior_epsilon"])
    s = c * v
    return Curve(usable=True, basis="prior", a=math.log(c) - k * math.log(s), b=k, n=1, s_min=s, s_max=s,
                 points=[{"spend_pd": s, "volume": v, "cpi": c}])


def ltv_cac_at(cpi: Optional[float], *, ltv_cac_now: Optional[float], cpi_now: Optional[float],
               ads_share: float = 1.0) -> Optional[float]:
    """LTV/CAC (= Re ÷ ME) ước tính nếu CPI đổi từ cpi_now sang cpi, CÙNG volume và doanh thu/install:
    ME mới = ME × (ads_share × cpi/cpi_now + (1 − ads_share)). Thiếu số → None (không đoán)."""
    c, r, c0, sh = _fin(cpi), _fin(ltv_cac_now), _fin(cpi_now), _fin(ads_share)
    if None in (c, r, c0, sh) or c0 <= 0 or c <= 0 or not 0 <= sh <= 1:  # type: ignore[operator]
        return None
    f = sh * c / c0 + (1.0 - sh)  # type: ignore[operator]
    return r / f if f > 0 else None  # type: ignore[operator]


def feasible_cpi(curve: Curve, volume_plan: float, *, ltv_cac_now: Optional[float] = None,
                 cpi_now: Optional[float] = None, ads_share: float = 1.0) -> dict[str, Any]:
    """CPI khả thi tại volume kế hoạch (install/ngày) + khoảng 80% + LTV/CAC tương ứng (nếu có số hiện tại)."""
    r = curve.cpi_at(volume_plan)
    r = dict(r, basis=curve.basis, ltv_cac=ltv_cac_at(r["cpi"], ltv_cac_now=ltv_cac_now, cpi_now=cpi_now,
                                                       ads_share=ads_share))
    return clean(r)


# ------------------------------------------------------------------------------------------------ P2 sàn volume
def volume_floor(*, baseline_ipd: Optional[float], policy: Optional[Mapping[str, Any]] = None,
                 min_installs_per_day: Optional[float] = None) -> Optional[float]:
    """Sàn volume (install/ngày) của ô: control `min_installs_per_day` (> 0) ghi đè; không thì volume_floor_x_baseline
    × volume mốc. Không có mốc lẫn ghi đè → None (bên gọi coi là không biết sàn — KHÔNG chặn phanh)."""
    o = _fin(min_installs_per_day)
    if o is not None and o > 0:
        return o
    b = _fin(baseline_ipd)
    if b is None or b <= 0:
        return None
    return params(policy)["volume_floor_x_baseline"] * b


def project_volume(cell_ipd: Optional[float], *, removed_ipd: float = 0.0, scale: float = 1.0) -> Optional[float]:
    """Volume 7 ngày dự phóng của ô sau lệnh: (cell − removed) × scale, không âm. removed = volume thực thể bị dừng;
    scale = hệ số volume ước tính của bước cắt (vd 0,8)."""
    c = _fin(cell_ipd)
    if c is None:
        return None
    return max(0.0, (c - (_fin(removed_ipd) or 0.0)) * (_fin(scale) if _fin(scale) is not None else 1.0))


def floor_check(*, projected_ipd: Optional[float], floor_ipd: Optional[float], cpi: Optional[float], kpi: float,
                zero_install_brake: bool = False, policy: Optional[Mapping[str, Any]] = None) -> dict[str, Any]:
    """Phán quyết cho MỘT lệnh giảm volume (UAC R3_PAUSE/R3_REPAIR_*/R2_QUALITY_CUT; ASA S6/R7/R3_REPAIR):
      ALLOW         dự phóng ≥ sàn, hoặc không biết sàn/dự phóng (sàn không chặn phanh khi thiếu số)
      ALLOW_SAFETY  phanh an toàn chi-mà-0-install (R1/D08) — luôn được chạy
      ALLOW_T1      dưới sàn nhưng CPI ô > hard_max_cpi_x_kpi × KPI → được dừng, bậc T1, cảnh báo
      MANUAL        dưới sàn, CPI ô ≤ trần chống đốt tiền → hạ thành MANUAL + cảnh báo P1
    CPI ô không có (0 install) → coi như vượt trần (ALLOW_T1) — không giữ chi khi không mua được install."""
    P = params(policy)
    k = _fin(kpi)
    hard = P["hard_max_cpi_x_kpi"] * k if k and k > 0 else None
    pv, fv, c = _fin(projected_ipd), _fin(floor_ipd), _fin(cpi)
    nums = {"projected_ipd": pv, "floor_ipd": fv, "cpi": c, "kpi": k, "hard_max_cpi": hard}
    if zero_install_brake:
        v, alert, tier = "ALLOW_SAFETY", None, None
    elif pv is None or fv is None or pv >= fv:
        v, alert, tier = "ALLOW", None, None
    elif hard is None or c is None or c > hard:
        v, alert, tier = "ALLOW_T1", "P1", "T1"
    else:
        v, alert, tier = "MANUAL", "P1", None
    return clean({"verdict": v, "label_vi": FLOOR_VERDICT_LABEL_VI[v], "alert": alert, "tier": tier,
                  "below_floor": pv is not None and fv is not None and pv < fv, **nums})


# ------------------------------------------------------------------------------------------------ P3 xem lại KPI
def clamp_kpi_override(requested: Optional[float], *, kpi_control: float,
                       policy: Optional[Mapping[str, Any]] = None) -> Optional[float]:
    """KPI duyệt để lưu thành kpi_override: kẹp ≤ kpi_override_max_x × KPI control. Không hợp lệ → None."""
    r, kc = _fin(requested), _fin(kpi_control)
    if r is None or kc is None or r <= 0 or kc <= 0:
        return None
    return min(r, params(policy)["kpi_override_max_x"] * kc)


def kpi_review_options(*, kpi: float, volume_plan_ipd: float, curve: Optional[Curve] = None,
                       kpi_control: Optional[float] = None, cpi_now: Optional[float] = None,
                       ipd_now: Optional[float] = None, monthly_budget: Optional[float] = None,
                       days_in_month: int = 30, spend_mtd: float = 0.0, days_left: Optional[int] = None,
                       ltv_cac_now: Optional[float] = None, ads_share: float = 1.0,
                       policy: Optional[Mapping[str, Any]] = None) -> dict[str, Any]:
    """Ba phương án có số cho thư KPI_REVIEW (UAC) / proposal cùng loại (ASA):
      (a) nâng KPI tới CPI khả thi tại volume kế hoạch, kẹp ≤ KPI × (1 + kpi_up_max_pct%) và ≤ kpi_override_max_x ×
          KPI control; kèm volume dự kiến ở KPI mới + LTV/CAC tương ứng;
      (b) giữ KPI, chấp nhận volume X/ngày = volume tại CPI = KPI (đọc từ đường cong, có khoảng);
      (c) giảm ngân sách tháng về mức chi được ở KPI = chi tháng tới nay + X × KPI × số ngày còn lại.
    Đường cong không dùng được → dựng đường cong giả định qua (cpi_now, ipd_now) với prior_epsilon (basis="prior").
    Trong lúc chờ quyết: hold_at_floor + stop_tighten_rules. requires_human luôn True (máy không tự nâng KPI).
    recommended: "a" khi CPI khả thi nằm trong mức kẹp; không thì "c" (đưa kế hoạch về mức chi được ở KPI)."""
    P = params(policy)
    k = _fin(kpi)
    vp = _fin(volume_plan_ipd)
    if k is None or k <= 0 or vp is None or vp <= 0:
        raise ValueError("kpi và volume_plan_ipd phải > 0")
    kc = _fin(kpi_control) or k
    cv = curve if curve is not None and curve.usable else prior_curve(cpi_now or 0, ipd_now or 0, policy=P)
    fc = feasible_cpi(cv, vp, ltv_cac_now=ltv_cac_now, cpi_now=cpi_now, ads_share=ads_share)
    cap = min(k * (1.0 + P["kpi_up_max_pct"] / 100.0), P["kpi_override_max_x"] * kc)
    opt_a: dict[str, Any] = {"label_vi": OPTION_LABEL_VI["a"], "cap": cap}
    if fc["cpi"] is None:
        opt_a.update(new_kpi=None, reason="NO_CURVE")
    elif fc["cpi"] <= k:
        opt_a.update(new_kpi=None, reason="ALREADY_FEASIBLE")
    else:
        nk = min(fc["cpi"], cap)
        va = cv.volume_at(nk)
        opt_a.update(new_kpi=nk, kpi_up_pct=(nk / k - 1.0) * 100.0, clipped=fc["cpi"] > cap,
                     volume=va["volume"], volume_lo80=va["volume_lo80"], volume_hi80=va["volume_hi80"],
                     volume_pct_plan=(va["volume"] / vp * 100.0) if va["volume"] is not None else None,
                     ltv_cac=ltv_cac_at(nk, ltv_cac_now=ltv_cac_now, cpi_now=cpi_now, ads_share=ads_share))
    vb = cv.volume_at(k)
    x = vb["volume"]
    opt_b = {"label_vi": OPTION_LABEL_VI["b"], "kpi": k, "volume": x, "volume_lo80": vb["volume_lo80"],
             "volume_hi80": vb["volume_hi80"], "volume_pct_plan": (x / vp * 100.0) if x is not None else None,
             "spend_pd": x * k if x is not None else None, "extrapolated": vb["extrapolated"],
             "ltv_cac": ltv_cac_at(k, ltv_cac_now=ltv_cac_now, cpi_now=cpi_now, ads_share=ads_share)}
    dl = int(days_left) if days_left is not None else int(days_in_month)
    mb = _fin(monthly_budget)
    nb = (float(spend_mtd or 0.0) + x * k * dl) if x is not None else None
    opt_c = {"label_vi": OPTION_LABEL_VI["c"], "monthly_budget_now": mb, "monthly_budget_new": nb,
             "budget_pct_now": (nb / mb * 100.0) if nb is not None and mb else None, "days_left": dl,
             "spend_mtd": float(spend_mtd or 0.0)}
    recommended = "a" if opt_a.get("new_kpi") is not None and not opt_a.get("clipped") else "c"
    return clean({"kpi": k, "kpi_control": kc, "volume_plan_ipd": vp, "feasible": fc, "curve": cv.to_dict(),
                  "options": {"a": opt_a, "b": opt_b, "c": opt_c}, "recommended": recommended,
                  "hold_at_floor": True, "stop_tighten_rules": True, "requires_human": True})


# ------------------------------------------------------------------------------------------------ P4 thiếu tiêu
def underdelivery(pace: Iterable[Any], *, kpi: float, mcpi_lo80: Optional[float] = None, scale_blocked: bool = False,
                  curve: Optional[Curve] = None, spend_pd_now: Optional[float] = None,
                  plan_daily_spend: Optional[float] = None,
                  policy: Optional[Mapping[str, Any]] = None) -> dict[str, Any]:
    """Cờ UNDERDELIVERY: pace (chi thực ÷ chi kế hoạch) < underdelivery_pace_max LIÊN TỤC ≥ underdelivery_min_days
    ngày tính tới ngày cuối, VÀ chi thêm không mua được install dưới KPI: mcpi_lo80 ≥ KPI, hoặc scale_blocked (luật
    scale bị cổng mCPI chặn), hoặc (không có mcpi_lo80) cận dưới CPI biên trên đường cong tại mức chi hiện tại
    spend_pd_now ≥ KPI.
    Kèm chi tối đa ở KPI ≈ volume_at(KPI) × KPI mỗi ngày và % kế hoạch; đề xuất phương án (a) hoặc (c) của P3."""
    P = params(policy)
    k = _fin(kpi)
    if k is None or k <= 0:
        raise ValueError("kpi phải > 0")
    items: dict[date, Optional[float]] = {}
    for p in pace or ():
        if isinstance(p, Mapping):
            items[_day(p.get("day", p.get("date")))] = _fin(p.get("pace"))
        else:
            items[_day(p[0])] = _fin(p[1])
    streak = 0
    if items:
        d = max(items)
        while d in items and items[d] is not None and items[d] < P["underdelivery_pace_max"]:  # type: ignore[operator]
            streak += 1
            d -= timedelta(days=1)
    m = _fin(mcpi_lo80)
    basis = "mcpi_lo80" if m is not None else None
    if m is None and curve is not None and curve.usable and _fin(spend_pd_now):
        m = curve.marginal_cpi_at_spend(float(spend_pd_now)).get("mcpi_lo80")  # type: ignore[arg-type]
        basis = "curve" if m is not None else None
    marginal_bad = (m is not None and m >= k) or bool(scale_blocked)
    flag = streak >= P["underdelivery_min_days"] and marginal_bad
    max_spend = pct = None
    if curve is not None and curve.usable:
        va = curve.volume_at(k)
        if va["volume"] is not None:
            max_spend = va["volume"] * k
            ps = _fin(plan_daily_spend)
            pct = max_spend / ps * 100.0 if ps and ps > 0 else None
    return clean({"flag": flag, "code": "UNDERDELIVERY" if flag else None, "pace_streak_days": streak,
                  "marginal_cpi_lo80": m, "marginal_basis": "scale_blocked" if (scale_blocked and basis is None)
                  else basis, "scale_blocked": bool(scale_blocked), "max_spend_pd_at_kpi": max_spend,
                  "max_spend_pct_plan": pct, "suggest_options": ["a", "c"] if flag else []})


# ------------------------------------------------------------------------------------------------ selftest
def _synth(days: int, schedule, *, start: date, seed: int) -> list[tuple[date, float, float]]:
    """Chuỗi tổng hợp tất định: schedule(i) → (install/ngày kỳ vọng, CPI kỳ vọng); install ~ N(μ, √μ) làm tròn,
    chi = μ·CPI·(1 ± 2%)."""
    import random
    rng = random.Random(seed)
    out = []
    for i in range(days):
        mu, cpi = schedule(i)
        ins = max(0, round(rng.gauss(mu, math.sqrt(mu)))) if mu > 0 else 0
        sp = max(0.0, mu * cpi * (1.0 + rng.gauss(0.0, 0.02))) if mu > 0 else 0.0
        out.append((start + timedelta(days=i), sp, float(ins)))
    return out


def selftest() -> int:
    import re
    from pathlib import Path
    ok = bad = 0

    def chk(label: str, cond: Any, detail: Any = "") -> None:
        nonlocal ok, bad
        if cond:
            ok += 1
        else:
            bad += 1
            print(f"  FAIL {label}" + (f" — {detail}" if detail != "" else ""))

    def js(x: Any) -> bool:
        try:
            json.dumps(x, allow_nan=False, ensure_ascii=False)
            return True
        except (TypeError, ValueError):
            return False

    d0 = date(2026, 11, 1)

    # thị trường giả kiểu UAC (rep_39 §1): CPI = max(0,95·tCPA, sàn), V ∝ tCPA², dưới sàn sụp theo luỹ thừa 8
    def market(tcpa: float, floor: float, v0: float = 133.0, t0: float = 10.5) -> tuple[float, float]:
        raw = 0.95 * tcpa
        v = v0 * (tcpa / t0) ** 2 * (min(1.0, raw / floor) ** 8)
        return v, max(raw, floor)

    # ---------------- ca A — KPI = 0,5 × CPI đạt được, sàn 0,8 × (CPI gốc 9,975)
    kpi_a, floor_a = 4.99, 7.98
    tc_a = [10.5] * 7 + [9.1] * 7 + [8.4] * 7

    def sched_a(i: int) -> tuple[float, float]:
        return market(tc_a[i], floor_a)
    ser_a = _synth(21, sched_a, start=d0, seed=1)
    steps_a = [d0 + timedelta(days=7), d0 + timedelta(days=14)]
    r = assess_cell(ser_a, kpi=kpi_a, tighten_steps=2)
    chk("A: 21 ngày, 2 bước siết, CPI ≈ 1,7 × KPI, volume ròng ≈ 0,64 → INFEASIBLE",
        r["state"] == INFEASIBLE and all(r["conditions"].values()), r)
    chk("A: volume ròng tính thô (không có thang) ≤ 0,85", r["net_volume_method"] == "raw"
        and r["net_volume_ratio"] is not None and r["net_volume_ratio"] <= 0.85, r["net_volume_ratio"])
    chk("A: kết quả JSON được (không inf/NaN)", js(r))
    r10 = assess_cell(ser_a[:11], kpi=kpi_a, tighten_steps=1)
    chk("A ngày 11 (1 bước): AT_RISK, chưa INFEASIBLE (thiếu ngày + bước)",
        r10["state"] == AT_RISK and "MIN_DAYS" in r10["reasons"] and "MIN_STEPS" in r10["reasons"], r10)
    rl = assess_cell(ser_a, kpi=kpi_a, tighten_steps=2, exclusions=["learning"])
    chk("A + learning: không bao giờ INFEASIBLE (hạ AT_RISK, raw giữ INFEASIBLE)",
        rl["state"] == AT_RISK and rl["raw_state"] == INFEASIBLE and "EXCLUDED" in rl["reasons"], rl)
    rs = assess_cell(ser_a, kpi=kpi_a, tighten_steps=2, exclusions=["seasonal_freeze"], net_volume_ratio=0.6)
    chk("A + đóng băng mùa vụ: không INFEASIBLE; net_volume_ratio của thang được dùng",
        rs["state"] == AT_RISK and rs["net_volume_method"] == "ladder")
    # ca A "im lặng": không lệnh nào chạy (đề xuất dừng camp chờ duyệt), volume đứng yên
    ser_as = _synth(21, lambda i: market(10.5, floor_a), start=d0, seed=2)
    r_bl = assess_cell(ser_as, kpi=kpi_a, tighten_steps=0, blocked=True)
    r_nb = assess_cell(ser_as, kpi=kpi_a, tighten_steps=0, blocked=False)
    chk("A im lặng + bước siết bị chặn/chờ duyệt → INFEASIBLE (không spam đề xuất mãi)", r_bl["state"] == INFEASIBLE,
        r_bl)
    chk("A im lặng, KHÔNG bị chặn, chưa siết → chỉ AT_RISK", r_nb["state"] == AT_RISK
        and "MIN_STEPS" in r_nb["reasons"] and "VOLUME_NOT_DROPPED" in r_nb["reasons"], r_nb)
    r_bn = assess_cell(ser_as, kpi=kpi_a, tighten_steps=0, blocked=True, volume_capped=False)
    r_bc = assess_cell(ser_as, kpi=kpi_a, tighten_steps=0, blocked=True, volume_capped=True)
    chk("bị chặn (người chưa trả lời) nhưng volume đứng yên, KHÔNG chặn cấu trúc → không INFEASIBLE (phản biện v2 B)",
        r_bn["state"] == AT_RISK and "VOLUME_NOT_DROPPED" in r_bn["reasons"], r_bn)
    chk("bị chặn + chặn cấu trúc (sàn/giữ chờ KPI) → INFEASIBLE", r_bc["state"] == INFEASIBLE, r_bc)
    # ô đã tắt hẳn 5 ngày: cửa sổ CPI vẫn đọc 14 ngày có chi gần nhất
    ser_dead = ser_a + [(d0 + timedelta(days=21 + j), 0.0, 0.0) for j in range(5)]
    rd = assess_cell(ser_dead, kpi=kpi_a, tighten_steps=2)
    chk("A ô đã tắt 5 ngày: vẫn INFEASIBLE, zero_spend_days = 5", rd["state"] == INFEASIBLE
        and rd["zero_spend_days"] == 5 and rd["window"]["days"] == 14, rd)

    pts_a = points_from_segments(ser_a, steps_a)
    cv_a = fit_curve(pts_a)
    eps_lo, eps_hi = cv_a.epsilon_ci()
    chk("A: 3 điểm từ 3 nấc thang, đường cong dùng được, ε ≈ 0,5", len(pts_a) == 3 and cv_a.usable
        and 0.3 <= (cv_a.epsilon() or 0) <= 0.7, (len(pts_a), cv_a.to_dict()))
    chk("A: khoảng tin cậy ε bao giá trị thật 0,5", eps_lo is not None and eps_lo <= 0.5 <= eps_hi, (eps_lo, eps_hi))
    fa = feasible_cpi(cv_a, 133.0)
    chk("A: CPI khả thi tại volume kế hoạch 133/ngày ≈ 9,975 (có khoảng, lo ≤ cpi ≤ hi)",
        fa["cpi"] is not None and abs(fa["cpi"] - 9.975) / 9.975 < 0.08
        and fa["cpi_lo80"] <= fa["cpi"] <= fa["cpi_hi80"], fa)
    plan_budget_a = 133.0 * 9.975 * 30
    o = kpi_review_options(kpi=kpi_a, volume_plan_ipd=133.0, curve=cv_a, monthly_budget=plan_budget_a,
                           days_in_month=30)
    oa, ob, oc = o["options"]["a"], o["options"]["b"], o["options"]["c"]
    chk("A (a): nâng KPI bị kẹp ở +30% (≤ 1,3 × KPI control), cần người duyệt",
        oa["clipped"] is True and abs(oa["new_kpi"] - kpi_a * 1.3) < 1e-9 and o["requires_human"] is True, oa)
    chk("A (b): giữ KPI → volume X < kế hoạch, có số + cờ ngoại suy",
        ob["volume"] is not None and ob["volume"] < 133.0 and ob["extrapolated"] is True
        and abs(ob["volume"] - 133.0 * (kpi_a / 9.975) ** 2) / ob["volume"] < 0.35, ob)
    chk("A (c): ngân sách tháng mới = X × KPI × 30 < ngân sách hiện tại",
        oc["monthly_budget_new"] is not None and abs(oc["monthly_budget_new"] - ob["volume"] * kpi_a * 30) < 1e-6
        and oc["budget_pct_now"] < 100, oc)
    chk("A: khuyến nghị (c) khi (a) bị kẹp; trong lúc chờ HOLD tại sàn + ngừng siết",
        o["recommended"] == "c" and o["hold_at_floor"] and o["stop_tighten_rules"])
    chk("A: phương án JSON được", js(o))
    hist = [(d0 + timedelta(days=14 + j), INFEASIBLE) for j in range(7)]
    chk("A: INFEASIBLE 7 ngày liên tục → đến hạn KPI_REVIEW; 6 ngày → chưa",
        review_due(hist) and not review_due(hist[1:]) and infeasible_streak(hist) == 7)
    chk("A: ngày hở / AT_RISK chen giữa → đứt chuỗi",
        infeasible_streak(hist[:3] + hist[4:]) == 3
        and infeasible_streak(hist + [(d0 + timedelta(days=21), AT_RISK)]) == 0)
    # sàn volume (P2)
    fl = volume_floor(baseline_ipd=133.0)
    chk("sàn = 0,5 × mốc; control min_installs_per_day ghi đè", abs(fl - 66.5) < 1e-9
        and volume_floor(baseline_ipd=133.0, min_installs_per_day=20) == 20
        and volume_floor(baseline_ipd=None) is None)
    pv = project_volume(85.0, removed_ipd=85.0)
    f1 = floor_check(projected_ipd=pv, floor_ipd=fl, cpi=8.3, kpi=kpi_a)
    chk("A: dừng cả ô (dự phóng 0 < sàn), CPI ≤ 2 × KPI → MANUAL + P1", f1["verdict"] == "MANUAL"
        and f1["alert"] == "P1", f1)
    f2 = floor_check(projected_ipd=40.0, floor_ipd=volume_floor(baseline_ipd=133.0, min_installs_per_day=20),
                     cpi=8.3, kpi=kpi_a)
    chk("ghi đè sàn 20/ngày: dự phóng 40 → ALLOW", f2["verdict"] == "ALLOW", f2)
    f3 = floor_check(projected_ipd=0.0, floor_ipd=fl, cpi=10.5, kpi=kpi_a)
    chk("CPI 10,5 > 2 × KPI 4,99 → được dừng nhưng T1 + cảnh báo", f3["verdict"] == "ALLOW_T1"
        and f3["tier"] == "T1" and f3["alert"] == "P1", f3)
    f4 = floor_check(projected_ipd=0.0, floor_ipd=fl, cpi=None, kpi=kpi_a, zero_install_brake=True)
    chk("phanh chi-mà-0-install luôn được chạy (ALLOW_SAFETY)", f4["verdict"] == "ALLOW_SAFETY", f4)
    f5 = floor_check(projected_ipd=None, floor_ipd=fl, cpi=8.0, kpi=kpi_a)
    chk("thiếu số dự phóng → sàn không chặn phanh (ALLOW)", f5["verdict"] == "ALLOW")
    chk("kpi_override kẹp ≤ 1,3 × KPI control", clamp_kpi_override(9.0, kpi_control=kpi_a) == kpi_a * 1.3
        and clamp_kpi_override(5.5, kpi_control=kpi_a) == 5.5 and clamp_kpi_override(-1, kpi_control=kpi_a) is None)

    # ---------------- ca B — KPI = 0,85 × CPI tốt nhất (sàn 0,9 × CPI gốc)
    floor_b = 0.9 * 9.975
    kpi_b = round(0.85 * floor_b, 2)
    tc_b = [10.5] * 7 + [9.6] * 7 + [9.1] * 7

    def sched_b(i: int) -> tuple[float, float]:
        return market(tc_b[i], floor_b)
    ser_b = _synth(21, sched_b, start=d0, seed=3)
    rb = assess_cell(ser_b, kpi=kpi_b, tighten_steps=2)
    chk("B: KPI hụt 15%, 2 bước, volume ròng < 0,85 → INFEASIBLE", rb["state"] == INFEASIBLE, rb)
    rb9 = assess_cell(ser_b[:10], kpi=kpi_b, tighten_steps=1)
    chk("B ngày 10 (1 bước): AT_RISK", rb9["state"] == AT_RISK, rb9)
    cv_b = fit_curve(points_from_segments(ser_b, [d0 + timedelta(days=7), d0 + timedelta(days=14)]))
    ob_ = kpi_review_options(kpi=kpi_b, volume_plan_ipd=133.0, curve=cv_b, cpi_now=rb["window"]["cpi"],
                             ltv_cac_now=1.5, ads_share=0.7, monthly_budget=133.0 * 9.975 * 30, days_in_month=30,
                             spend_mtd=10000.0, days_left=10)
    a_b = ob_["options"]["a"]
    chk("B (a): KPI mới trong (KPI, 1,3 × KPI]", a_b["new_kpi"] is not None and kpi_b < a_b["new_kpi"]
        <= kpi_b * 1.3 + 1e-9, a_b)
    chk("B: LTV/CAC tại KPI mới < tại KPI cũ (CPI cao hơn → LTV/CAC thấp hơn)",
        a_b["ltv_cac"] is not None and ob_["options"]["b"]["ltv_cac"] is not None
        and a_b["ltv_cac"] < ob_["options"]["b"]["ltv_cac"], (a_b["ltv_cac"], ob_["options"]["b"]["ltv_cac"]))
    chk("B (c): ngân sách mới = chi tới nay + X × KPI × ngày còn lại",
        abs(ob_["options"]["c"]["monthly_budget_new"] - (10000.0 + ob_["options"]["b"]["volume"] * kpi_b * 10)) < 1e-6)
    chk("LTV/CAC: ads_share 1 → tỉ lệ nghịch CPI; thiếu số → None",
        abs(ltv_cac_at(12.0, ltv_cac_now=2.0, cpi_now=6.0) - 1.0) < 1e-12
        and ltv_cac_at(12.0, ltv_cac_now=None, cpi_now=6.0) is None)

    # ---------------- ca C — ngân sách 3 × nhịp chi, CPI = 0,8 × KPI, CPI ∝ chi^0,6 (ε thật = 0,6/0,4 = 1,5)
    kpi_c = 12.47
    cpi0, v0 = 0.8 * kpi_c, 133.0
    s0 = cpi0 * v0
    mult = [1.0] * 7 + [1.2] * 7 + [1.44] * 7

    def sched_c(i: int) -> tuple[float, float]:
        s = s0 * mult[i]
        c = cpi0 * (s / s0) ** 0.6
        return s / c, c
    ser_c = _synth(21, sched_c, start=d0, seed=4)
    rc = assess_cell(ser_c, kpi=kpi_c, tighten_steps=0)
    chk("C: CPI < KPI → FEASIBLE (không phải KPI không đạt)", rc["state"] == FEASIBLE, rc)
    cv_c = fit_curve(points_from_segments(ser_c, [d0 + timedelta(days=7), d0 + timedelta(days=14)]))
    chk("C: ε ≈ 1,5 (từ các bước tăng ngân sách)", cv_c.usable and 1.0 <= (cv_c.epsilon() or 0) <= 2.2, cv_c.to_dict())
    plan_pd = 3.0 * s0
    pace_c = [(r_[0], r_[1] / plan_pd) for r_ in ser_c]
    s_now = sum(r_[1] for r_ in ser_c[-7:]) / 7
    u = underdelivery(pace_c, kpi=kpi_c, curve=cv_c, spend_pd_now=s_now, plan_daily_spend=plan_pd)
    chk("C: UNDERDELIVERY (pace ≈ 0,33–0,48 suốt 21 ngày, CPI biên ≥ KPI theo đường cong)",
        u["flag"] and u["code"] == "UNDERDELIVERY" and u["pace_streak_days"] == 21 and u["marginal_basis"] == "curve",
        u)
    chk("C: chi tối đa ở KPI ≈ 48% kế hoạch (thật 48,3%)", u["max_spend_pct_plan"] is not None
        and 40.0 <= u["max_spend_pct_plan"] <= 56.0, u["max_spend_pct_plan"])
    chk("C: CPI biên tại volume hiện tại ≈ 2 × KPI (rep_39: 2,1 ×)",
        1.6 <= cv_c.marginal_cpi_at_spend(s_now)["mcpi"] / kpi_c <= 2.6, cv_c.marginal_cpi_at_spend(s_now))
    u2 = underdelivery(pace_c, kpi=kpi_c, mcpi_lo80=20.0)
    u3 = underdelivery(pace_c, kpi=kpi_c, mcpi_lo80=10.0)
    u4 = underdelivery(pace_c[-9:], kpi=kpi_c, mcpi_lo80=20.0)
    u5 = underdelivery(pace_c, kpi=kpi_c, scale_blocked=True)
    chk("C: mcpi_lo80 ≥ KPI → cờ; < KPI → không; 9 ngày → không; scale bị chặn → cờ",
        u2["flag"] and not u3["flag"] and not u4["flag"] and u5["flag"], (u2, u3, u4, u5))
    pace_gap = pace_c[:10] + [(d0 + timedelta(days=10), 0.95)] + pace_c[11:]
    chk("C: một ngày pace ≥ 0,85 → đứt chuỗi", underdelivery(pace_gap, kpi=kpi_c, mcpi_lo80=20.0)["pace_streak_days"]
        == 10 and js(u))
    oc_ = kpi_review_options(kpi=kpi_c, volume_plan_ipd=plan_pd / kpi_c, curve=cv_c)
    chk("C: CPI khả thi ở volume kế hoạch > KPI → (a) có số; JSON được",
        oc_["options"]["a"]["new_kpi"] is not None and js(oc_))

    # ---------------- biên / an toàn
    zero = [(d0 + timedelta(days=i), 50.0, 0.0) for i in range(21)]
    rz = assess_cell(zero, kpi=5.0, tighten_steps=2, baseline_ipd=10.0)
    chk("chi mà 0 install 21 ngày: cpi None, lo80 hữu hạn, hi80 None, INFEASIBLE, JSON được",
        rz["window"]["cpi"] is None and rz["window"]["cpi_lo80"] is not None and rz["window"]["cpi_hi80"] is None
        and rz["state"] == INFEASIBLE and js(rz), rz)
    rz0 = assess_cell(zero, kpi=5.0, tighten_steps=2)
    chk("0 install từ đầu, không có mốc volume → không kết luận INFEASIBLE (thuộc phanh 0-install, không phải KPI)",
        rz0["state"] == AT_RISK and rz0["net_volume_method"] == "none", rz0)
    chk("đường cong < 3 điểm → không dùng được; phương án lùi về đường cong giả định (basis prior)",
        not fit_curve(pts_a[:2]).usable and fit_curve(pts_a[:2]).reason == "too_few_points"
        and kpi_review_options(kpi=kpi_a, volume_plan_ipd=133.0, curve=fit_curve(pts_a[:2]), cpi_now=8.3,
                               ipd_now=85.0)["curve"]["basis"] == "prior")
    flat = [{"volume": 100, "cpi": 9, "installs": 700}, {"volume": 101, "cpi": 9.1, "installs": 700},
            {"volume": 102, "cpi": 9.2, "installs": 700}]
    chk("độ trải chi hẹp → không khớp", fit_curve(flat).reason == "narrow_spend_spread")
    neg = [{"volume": 50, "cpi": 12, "installs": 350}, {"volume": 100, "cpi": 9, "installs": 700},
           {"volume": 150, "cpi": 7, "installs": 1050}]
    chk("κ ≤ 0 → không dùng được (không ngoại suy CPI giảm theo chi)",
        fit_curve(neg).reason == "kappa_not_positive" and fit_curve(neg).volume_at(5.0)["volume"] is None)
    chk("policy lồng {feasibility:{…}} được đọc; khoá thiếu → mặc định",
        params({"feasibility": {"min_days": 21}})["min_days"] == 21 and params({"min_days": 7})["min_days"] == 7
        and params(None)["hard_max_cpi_x_kpi"] == 2.0)
    try:
        params({"feasibility": {"gap_tol": -1}})
        chk("policy âm → ValueError", False)
    except ValueError:
        chk("policy âm → ValueError", True)
    r21 = assess_cell(ser_a, kpi=kpi_a, tighten_steps=2, policy={"feasibility": {"min_days": 28}})
    chk("min_days 28 từ policy → chưa INFEASIBLE ở ngày 21", r21["state"] != INFEASIBLE and "MIN_DAYS" in r21["reasons"])
    for bad_kpi in (0, None, -3):
        try:
            assess_cell(ser_a, kpi=bad_kpi)  # type: ignore[arg-type]
            chk(f"KPI {bad_kpi!r} → ValueError", False)
        except ValueError:
            chk(f"KPI {bad_kpi!r} → ValueError", True)
    try:
        normalize_series([(d0, -1.0, 3.0)])
        chk("chi âm → ValueError (đọc lỗi = từ chối)", False)
    except ValueError:
        chk("chi âm → ValueError (đọc lỗi = từ chối)", True)
    chk("chuỗi mapping + ngày ISO + gộp ngày trùng",
        normalize_series([{"date": "2026-11-01", "cost": 5, "conversions": 1}, ("2026-11-01", 5, 1)])
        == [(d0, 10.0, 2.0)])
    src = Path(__file__).read_text(encoding="utf-8")
    chk("lõi thuần: không import engine, không đọc file/mạng ngoài selftest",
        not re.search(r"^\s*(from|import)\s+(uac_autopilot|asa_autopilot|requests|urllib|subprocess)\b", src, re.M))
    print(f"feasibility selftest: {ok}/{ok + bad} ĐẠT" if not bad else f"feasibility selftest: {ok}/{ok + bad} — ĐỎ")
    return 0 if not bad else 1


def main(argv: Optional[list[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Bộ phát hiện KPI không khả thi (lõi dùng chung Autopilot)")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
