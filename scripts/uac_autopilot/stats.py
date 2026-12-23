"""stats — thống kê thuần cho quyết định (không I/O). Chủ: facts-stats.

Hợp đồng: contract.md §4.5. Chỉ thư viện chuẩn. Mọi hàm TẤT ĐỊNH, không đọc file, không đọc đồng hồ
(ngày truyền vào). Không đủ dữ liệu → trả None, không ném lỗi, không bịa số.

Bản đồ công thức → plan `sequential-hatching-leaf.md`:
- §3.2  CPI7/CPI14 chỉ-install + CI80 = CPI·exp(±1,28·√(φ/n))           → cpi, dispersion_phi, cpi_ci
- §3.2  b = CPI14 ÷ tCPA (binding ≥ 0,92 · slack ≤ 0,87)                 → binding_ratio, binding_state
- §3.2  U7 = chi 7 ngày ÷ Σ ngân sách theo snapshot                      → u7
- §3.2  chi kỳ vọng = min(ngân sách, chi TB 7 ngày) × (1+x)^(1+ε̂)        → expected_spend
- §3.2  mCPI = Δchi ÷ Δconversion so đối chứng, CI delta method, z ≥ 2    → mcpi
- §3.4  R5  mCPI kỳ vọng khi tCPA +x = CPI·[(1+x)(1+εx) − 1]/(εx)        → expected_mcpi_tcpa
- §3.4  R6  ε = Δconversion% (trừ đối chứng) ÷ ΔtCPA%                    → elasticity
- §3.2  CPR3 = chi ÷ (install × R3)                                       → cpr3
- §3.2  nhịp volume = install MTD ÷ (ngân sách tháng ÷ KPI × phần tháng)  → volume_pace
- §3.2  phong bì ngày = min((trần − chi MTD) ÷ ngày còn lại, 1,10 × trần ÷ số ngày) → envelope_day
- §3.2  chế độ ô theo B (SCALE < 0,85 · CPI-DOWN ≥ 0,95 · REPAIR khi CPI7_lo80 ô > KPI) + dải trễ → regime
- §4    z = (p̂ − p₀)/√(p₀(1−p₀)/n + τ²), τ² giữa các tuần, Holm, CUSUM hiệu chỉnh thứ, z bền MAD
- §12   MDE theo camp                                                      → mde_rel

SPEC v3 §B.3 (ngân sách v3, LuongTD 11/11/2026; hàm thuần dùng chung ở autopilot_core.budget_ladder):
- U7 chỉ đếm ngày CÓ DỮ LIỆU (sửa lỗi U7)                                  → campaign_metrics
- chuỗi ngày chi / ngân sách / install của một camp                        → budget_points, budget_steps
- cổng tiền lệ CPI biên: lần NGƯỜI tăng ngân sách, 14 ngày trước / 14 sau  → precedent_events, precedent_gate
- điểm bão hoà khởi tạo từ lịch sử (|z| ≥ 2 và CPI biên > KPI)              → saturation_seed
- CPI biên ngầm định của thang vừa xong + nhãn "dưới ngưỡng đo được"        → implied_mcpi_window
- giữ chỗ phong bì ngày cho camp test (§D.4.1)                            → apply_test_reserve
"""
from __future__ import annotations

import math
import statistics
import sys
from collections import OrderedDict
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from autopilot_core import budget_ladder as BL  # noqa: E402 — lõi dùng chung (không import engine)
from uac_autopilot import types as T  # noqa: E402

MAD_SCALE = 1.4826          # MAD → độ lệch chuẩn khi phân phối chuẩn
_LEARNING_TOKENS = ("LEARNING",)
_BUDGET_REASON_TOKEN = "BUDGET"


def _num(x: Any) -> Optional[float]:
    if x is None:
        return None
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


# ============================================================================ CPI + phân tán
def cpi(cost: float, installs: float) -> Optional[float]:
    """CPI = chi ÷ install (chỉ action install). install ≤ 0 → None (không bịa CPI)."""
    c, n = _num(cost), _num(installs)
    if c is None or n is None or n <= 0:
        return None
    return c / n


def dispersion_phi(daily_installs: Sequence[float], expected: Optional[Sequence[float]] = None,
                   floor: float = 1.0) -> float:
    """φ quasi-Poisson = Pearson χ²/(n−1) quanh trung bình (hoặc quanh `expected` từng ngày), sàn `floor`.

    Plan §3.2: φ đo theo từng camp (thật: 1,3 → 6,2). Ít hơn 2 ngày hoặc trung bình 0 → trả sàn."""
    xs = [float(x) for x in daily_installs if _num(x) is not None]
    n = len(xs)
    if n < 2:
        return float(floor)
    if expected is not None:
        es = [float(e) for e in expected]
        if len(es) != n:
            return float(floor)
        chi2 = sum((x - e) ** 2 / e for x, e in zip(xs, es) if e > 0)
    else:
        mean = sum(xs) / n
        if mean <= 0:
            return float(floor)
        chi2 = sum((x - mean) ** 2 for x in xs) / mean
    return max(float(floor), chi2 / (n - 1))


def cpi_ci(cost: float, installs: float, phi: float, z: float = 1.28) -> T.CI:
    """CI80 = CPI × exp(±z·√(φ/n)) (plan §3.2). n = install; n ≤ 0 → CI(None, None, None).

    Lý do: log CPI = log chi − log n; chi biết chắc, Var(log n) ≈ φ/n với n quasi-Poisson."""
    v = cpi(cost, installs)
    if v is None:
        return T.CI(None, None, None)
    half = z * math.sqrt(max(float(phi), 0.0) / float(installs))
    return T.CI(v, v * math.exp(-half), v * math.exp(half))


# ============================================================================ chất lượng (§4)
def binom_z(p_hat: float, p0: float, n: int, tau2: float = 0.0) -> Optional[float]:
    """z = (p̂ − p₀) / √(p₀(1−p₀)/n + τ²) (plan §4). n ≤ 0, p₀ ∉ (0,1) hoặc mẫu số 0 → None."""
    ph, p, tt = _num(p_hat), _num(p0), _num(tau2)
    if ph is None or p is None or n is None or n <= 0 or not (0.0 < p < 1.0):
        return None
    var = p * (1.0 - p) / float(n) + max(tt or 0.0, 0.0)
    if var <= 0:
        return None
    return (ph - p) / math.sqrt(var)


def between_week_var(rates: Sequence[float], ns: Sequence[int]) -> float:
    """τ² — phương sai giữa các tuần trừ phần nhiễu nhị thức (sàn 0) (plan §4, nền 8 tuần).

    τ² = max(0, var_mẫu(p_i) − trung bình_i[p̄(1−p̄)/n_i]), p̄ = Σp_i·n_i ÷ Σn_i."""
    pairs = [(float(p), int(n)) for p, n in zip(rates, ns) if _num(p) is not None and n and n > 0]
    if len(pairs) < 2:
        return 0.0
    tot = sum(n for _, n in pairs)
    pbar = sum(p * n for p, n in pairs) / tot
    var = statistics.variance([p for p, _ in pairs])
    noise = sum(pbar * (1.0 - pbar) / n for _, n in pairs) / len(pairs)
    return max(0.0, var - noise)


def holm(pvalues: Mapping[str, float], alpha: float = 0.05) -> dict[str, bool]:
    """Holm–Bonferroni (plan §4: R1/R3/onboarding). Trả {tên: bác bỏ H0?}. p thiếu → không bác bỏ."""
    clean = [(k, float(v)) for k, v in pvalues.items() if _num(v) is not None]
    out = {k: False for k in pvalues}
    m = len(clean)
    for i, (k, p) in enumerate(sorted(clean, key=lambda kv: (kv[1], kv[0]))):
        if p <= alpha / (m - i):
            out[k] = True
        else:
            break
    return out


def norm_sf(z: float) -> float:
    """P(Z ≥ z) của chuẩn tắc (tiện cho Holm khi có z)."""
    return 0.5 * math.erfc(z / math.sqrt(2.0))


def cusum(residuals: Sequence[float], k: float = 0.5, h: float = 4.0) -> dict:
    """CUSUM một phía (phía GIẢM) trên phần dư chuẩn hoá (plan §4; policy quality.cusum k 0,5 · h 4,0).

    S_t = max(0, S_{t−1} − r_t − k); báo động lần đầu S_t > h. Trả {'alarm', 'at', 'max', 'path'}."""
    s, smax, at = 0.0, 0.0, None
    path: list[float] = []
    for i, r in enumerate(residuals):
        rv = _num(r)
        if rv is None:
            path.append(s)
            continue
        s = max(0.0, s - rv - k)
        path.append(s)
        smax = max(smax, s)
        if at is None and s > h:
            at = i
    return {"alarm": at is not None, "at": at, "max": smax, "path": path}


def dow_residuals(points: Sequence[tuple[date, float]], *, baseline_n: Optional[int] = None) -> list[float]:
    """Phần dư chuẩn hoá có HIỆU CHỈNH THỨ TRONG TUẦN (plan §4: "CUSUM … có hiệu chỉnh thứ trong tuần").

    Trung bình theo thứ (T2…CN) và độ lệch chuẩn gộp đo trên `baseline_n` điểm đầu (mặc định: tất cả);
    r_t = (x_t − TB_thứ(t)) ÷ sd_gộp. Thứ không có trong nền → dùng TB chung. sd = 0 → toàn 0."""
    pts = [(d, float(v)) for d, v in points if _num(v) is not None]
    if not pts:
        return []
    base = pts[:baseline_n] if baseline_n else pts
    by_wd: dict[int, list[float]] = {}
    for d, v in base:
        by_wd.setdefault(d.weekday(), []).append(v)
    overall = sum(v for _, v in base) / len(base)
    means = {wd: sum(vs) / len(vs) for wd, vs in by_wd.items()}
    devs = [v - means[d.weekday()] for d, v in base]
    dof = max(1, len(devs) - len(means))
    sd = math.sqrt(sum(x * x for x in devs) / dof) if len(devs) > 1 else 0.0
    if sd <= 0:
        return [0.0 for _ in pts]
    return [(v - means.get(d.weekday(), overall)) / sd for d, v in pts]


def cusum_dow(points: Sequence[tuple[date, float]], *, baseline_n: Optional[int] = None, k: float = 0.5,
              h: float = 4.0) -> dict:
    """CUSUM phía giảm trên phần dư đã hiệu chỉnh thứ (dow_residuals → cusum). Chỉ chấm phần SAU nền."""
    res = dow_residuals(points, baseline_n=baseline_n)
    tail = res[baseline_n:] if baseline_n else res
    out = cusum(tail, k=k, h=h)
    out["offset"] = baseline_n or 0
    return out


def robust_z(x: float, series: Sequence[float]) -> Optional[float]:
    """z bền theo MAD (plan §4: thời lượng phiên, event/user): (x − trung vị) ÷ (1,4826·MAD).

    < 3 điểm hoặc MAD = 0 → None."""
    xv = _num(x)
    s = [float(v) for v in series if _num(v) is not None]
    if xv is None or len(s) < 3:
        return None
    med = statistics.median(s)
    mad = statistics.median([abs(v - med) for v in s])
    if mad <= 0:
        return None
    return (xv - med) / (MAD_SCALE * mad)


# ============================================================================ đòn bẩy + biên
def elasticity(conv_pct_net: Optional[float], tcpa_pct: float) -> Optional[float]:
    """ε = Δconversion% (đã trừ đối chứng) ÷ ΔtCPA% (plan §3.4 R6 phán quyết GIỮ ε ≤ 2 · BIÊN ≤ 3,5 · HOÀN).

    Viết theo tỉ số CÓ DẤU để ε > 0 khi conversion đi CÙNG chiều tCPA ở cả hai chiều: ép −5% mà
    conversion −8% → ε = 1,6 (đúng nghĩa "mất 1,6% volume cho mỗi 1% giá"); tăng +10% mà +20% → ε = 2.
    (Plan ghi "÷ |ΔtCPA%|" với Δconversion là phần MẤT khi ép — cùng giá trị.) Hai đầu vào cùng đơn vị
    (cùng % hoặc cùng tỉ lệ). ΔtCPA = 0 hoặc thiếu → None."""
    c, t = _num(conv_pct_net), _num(tcpa_pct)
    if c is None or t is None or t == 0:
        return None
    return c / t


def expected_mcpi_tcpa(cpi_now: float, x: float, eps: float) -> float:
    """mCPI kỳ vọng khi tCPA +x (plan §3.4 R5): CPI·[(1+x)(1+εx) − 1]/(εx).

    Giả định CPI mới ≈ CPI·(1+x), volume mới ≈ n·(1+εx). εx ≤ 0 → +∞ (không mua thêm được install)."""
    ex = float(eps) * float(x)
    if ex <= 0:
        return math.inf
    return float(cpi_now) * ((1.0 + x) * (1.0 + ex) - 1.0) / ex


def mcpi(spend_pre: float, conv_pre: float, spend_post: float, conv_post: float, *, days_pre: int, days_post: int,
         ctrl_conv_ratio: Optional[float] = None, phi: float = 1.0, z80: float = 1.28,
         min_z: float = 2.0) -> T.MCPI:
    """CPI biên (plan §3.2) = Δchi/ngày ÷ Δconversion/ngày so đối chứng, CI80 theo delta method.

    - Δc = c_post − c_pre·r, r = ctrl_conv_ratio (tỉ số volume sau/trước của đối chứng; None → 1, method
      "pre_trend"); Δs = s_post − s_pre (chi là đòn bẩy, coi như biết chắc).
    - Var(Δc) = φ·C_post/d_post² + r²·φ·C_pre/d_pre² (quasi-Poisson); z_conv = Δc ÷ √Var.
    - mCPI = Δs ÷ Δc; se = |Δs|/Δc² · √Var(Δc) (delta method); CI80 = mCPI ± z80·se.
    - usable chỉ khi |z_conv| ≥ min_z (plan: z ≥ 2) VÀ Δs, Δc cùng dấu (tăng chi mà mất volume không có
      "CPI biên" — watch xử như HOÀN). Không xác định → value None, usable False ("đứng yên")."""
    method = "control" if ctrl_conv_ratio is not None else "pre_trend"
    if not days_pre or not days_post or days_pre <= 0 or days_post <= 0:
        return T.MCPI(None, None, None, None, False, method)
    r = float(ctrl_conv_ratio) if ctrl_conv_ratio is not None else 1.0
    s0, s1 = float(spend_pre) / days_pre, float(spend_post) / days_post
    c0, c1 = float(conv_pre) / days_pre, float(conv_post) / days_post
    dc = c1 - c0 * r
    ds = s1 - s0
    var = float(phi) * (max(conv_post, 0.0) / days_post ** 2 + r * r * max(conv_pre, 0.0) / days_pre ** 2)
    z = dc / math.sqrt(var) if var > 0 else None
    if dc == 0:
        return T.MCPI(None, None, None, z, False, method)
    m = ds / dc
    se = abs(ds) / (dc * dc) * math.sqrt(var) if var > 0 else 0.0
    usable = bool(z is not None and abs(z) >= min_z and ds != 0 and (ds > 0) == (dc > 0))
    return T.MCPI(m, m - z80 * se, m + z80 * se, z, usable, method)


def mde_rel(installs_per_day: float, days: int, phi: float, z_alpha: float = 1.28, z_power: float = 0.84) -> Optional[float]:
    """Mức thay đổi CPI tương đối nhỏ nhất phát hiện được khi so HAI cửa sổ `days` ngày (plan §12 "kiểm MDE").

    Var(log CPI_a − log CPI_b) = 2φ/n, n = install/ngày × ngày → MDE = exp((z_α+z_β)·√(2φ/n)) − 1."""
    ipd = _num(installs_per_day)
    if ipd is None or ipd <= 0 or not days or days <= 0:
        return None
    n = ipd * days
    return math.exp((z_alpha + z_power) * math.sqrt(2.0 * max(float(phi), 0.0) / n)) - 1.0


def cpr3(spend: float, installs: float, r3_rate: Optional[float]) -> Optional[float]:
    """CPR3 = chi ÷ (install × R3) (plan §3.2): chi phí cho một user còn ở ngày 3. Thiếu/0 → None."""
    s, n, r = _num(spend), _num(installs), _num(r3_rate)
    if s is None or n is None or r is None or n <= 0 or r <= 0:
        return None
    return s / (n * r)


# ============================================================================ ràng buộc + ô
def binding_ratio(cpi14: Optional[float], tcpa: Optional[float]) -> Optional[float]:
    """b = CPI14 ÷ tCPA (plan §3.2)."""
    c, t = _num(cpi14), _num(tcpa)
    if c is None or t is None or t <= 0:
        return None
    return c / t


def binding_state(b: Optional[float], *, binding_min: float = 0.92, slack_max: float = 0.87) -> T.BindingState:
    """BINDING khi b ≥ 0,92 · SLACK khi b ≤ 0,87 · MIDDLE ở giữa · UNKNOWN khi không có b."""
    if b is None:
        return T.BindingState.UNKNOWN
    if b >= binding_min:
        return T.BindingState.BINDING
    if b <= slack_max:
        return T.BindingState.SLACK
    return T.BindingState.MIDDLE


def u7(spend7: float, budgets7: Sequence[Optional[float]]) -> Optional[float]:
    """U7 = chi 7 ngày ÷ Σ ngân sách ngày theo snapshot của chính 7 ngày đó (plan §3.2). Thiếu ngân sách → None."""
    bs = [_num(b) for b in budgets7]
    if not bs or any(b is None for b in bs):
        return None
    tot = sum(bs)  # type: ignore[arg-type]
    if tot <= 0:
        return None
    return float(spend7) / tot


def expected_spend(budget: Optional[float], spend_avg7: Optional[float], *, x: float = 0.0,
                   eps: float = 2.0) -> Optional[float]:
    """Chi kỳ vọng/ngày (plan §3.2) = min(ngân sách, chi TB 7 ngày) × (1+x)^(1+ε̂).

    x = bước tCPA đang chờ hiệu lực (0 nếu không có). Kết quả không vượt ngân sách ngày (ngân sách là trần
    chi trung bình của Google). Không có chi TB → None."""
    s = _num(spend_avg7)
    b = _num(budget)
    if s is None:
        return None
    base = min(b, s) if b is not None and b > 0 else s
    val = base * (1.0 + float(x)) ** (1.0 + float(eps)) if x else base
    if b is not None and b > 0:
        val = min(val, b)
    return val


def volume_pace(installs_mtd: float, monthly_budget: Optional[float], kpi_cpi: Optional[float],
                month_fraction: float) -> Optional[float]:
    """Nhịp volume (plan §3.2) = install từ đầu tháng ÷ (ngân sách tháng ÷ KPI CPI × phần tháng đã qua)."""
    mb, k = _num(monthly_budget), _num(kpi_cpi)
    if mb is None or k is None or k <= 0 or mb <= 0 or month_fraction <= 0:
        return None
    planned = mb / k * month_fraction
    return float(installs_mtd) / planned if planned > 0 else None


def envelope_day(ceiling: Optional[float], spend_mtd: float, days_remaining: int, days_in_month: int, *,
                 front_load_x: float = 1.10, daily_ceiling: Optional[float] = None) -> Optional[float]:
    """Phong bì ngày (plan §3.2) = min((trần tháng − chi MTD) ÷ ngày còn lại, 1,10 × trần ÷ số ngày).

    Vế sau chặn dồn tiền cuối tháng. `daily_ceiling` (control `daily_budget_ceiling`) là trần thêm.
    Hết tiền → 0 (không âm). Không có trần / không còn ngày → None."""
    c = _num(ceiling)
    if c is None or c <= 0 or days_in_month <= 0 or days_remaining <= 0:
        return None
    env = min((c - float(spend_mtd)) / days_remaining, front_load_x * c / days_in_month)
    dc = _num(daily_ceiling)
    if dc is not None and dc > 0:
        env = min(env, dc)
    return max(0.0, env)


def regime(b: Optional[float], prev: Optional[T.CellRegime] = None, *, cpi7_lo80: Optional[float] = None,
           kpi: Optional[float] = None, envelope: Optional[float] = None,
           policy: Optional[T.PolicyBundle] = None, scale_below: float = 0.85, cpi_down_from: float = 0.95,
           hysteresis: float = 0.03) -> T.CellRegime:
    """Chế độ ô theo B (plan §3.2) + dải trễ (§3.4 "chế độ có dải trễ khi vào/ra").

    - REPAIR đè mọi chế độ khi CPI7_lo80 của ô > KPI.
    - Không có tiền tham chiếu (prev None/REPAIR): B < 0,85 → SCALE · B ≥ 0,95 → CPI_DOWN · còn lại NEUTRAL.
    - Đang SCALE: giữ SCALE tới khi B ≥ 0,85 + h. Đang CPI_DOWN: giữ tới khi B < 0,95 − h.
      Đang NEUTRAL: vào SCALE khi B < 0,85 − h, vào CPI_DOWN khi B ≥ 0,95 + h (h = regime.hysteresis).
    - B None: phong bì = 0 (hết trần) → CPI_DOWN; còn lại giữ prev (hoặc NEUTRAL)."""
    if policy is not None:
        scale_below = float(policy.get("regime.scale_below_b", scale_below))
        cpi_down_from = float(policy.get("regime.cpi_down_from_b", cpi_down_from))
        hysteresis = float(policy.get("regime.hysteresis", hysteresis))
    lo, k = _num(cpi7_lo80), _num(kpi)
    if lo is not None and k is not None and lo > k:
        return T.CellRegime.REPAIR
    bv = _num(b)
    if bv is None:
        env = _num(envelope)
        if env is not None and env <= 0:
            return T.CellRegime.CPI_DOWN
        return prev if prev in (T.CellRegime.SCALE, T.CellRegime.NEUTRAL, T.CellRegime.CPI_DOWN) \
            else T.CellRegime.NEUTRAL
    h = float(hysteresis)
    if prev == T.CellRegime.SCALE:
        if bv < scale_below + h:
            return T.CellRegime.SCALE
        return T.CellRegime.CPI_DOWN if bv >= cpi_down_from + h else T.CellRegime.NEUTRAL
    if prev == T.CellRegime.CPI_DOWN:
        if bv >= cpi_down_from - h:
            return T.CellRegime.CPI_DOWN
        return T.CellRegime.SCALE if bv < scale_below - h else T.CellRegime.NEUTRAL
    if prev == T.CellRegime.NEUTRAL:
        if bv < scale_below - h:
            return T.CellRegime.SCALE
        if bv >= cpi_down_from + h:
            return T.CellRegime.CPI_DOWN
        return T.CellRegime.NEUTRAL
    if bv < scale_below:
        return T.CellRegime.SCALE
    if bv >= cpi_down_from:
        return T.CellRegime.CPI_DOWN
    return T.CellRegime.NEUTRAL


def pooled_phi(pairs: Iterable[tuple[float, float]]) -> float:
    """φ gộp của tổng nhiều camp: Σφ_i·n_i ÷ Σn_i (phương sai của tổng = Σφ_i·μ_i). Rỗng → 1."""
    ps = [(float(p), float(n)) for p, n in pairs if _num(p) is not None and _num(n) and n > 0]
    tot = sum(n for _, n in ps)
    return sum(p * n for p, n in ps) / tot if tot > 0 else 1.0


# ============================================================================ chỉ số camp
def _merge_by_date(days: Sequence[T.CampaignDay]) -> "OrderedDict[date, T.CampaignDay]":
    """Gộp nhiều dòng cùng ngày (chuỗi `replaces`) thành một: cộng số, cài đặt lấy dòng cuối có giá trị."""
    out: "OrderedDict[date, T.CampaignDay]" = OrderedDict()
    for d in sorted(days, key=lambda x: (x.date, x.campaign_id)):
        cur = out.get(d.date)
        if cur is None:
            out[d.date] = T.CampaignDay(**{f: getattr(d, f) for f in T.FACT_COLUMNS})
            out[d.date].labels = list(d.labels or [])
            continue
        for f in ("cost", "impressions", "clicks", "conversions", "installs"):
            setattr(cur, f, (getattr(cur, f) or 0.0) + (getattr(d, f) or 0.0))
        cur.install_share = (cur.installs / cur.conversions) if cur.conversions else cur.install_share
        for f in ("status", "primary_status", "primary_status_reasons", "bidding_strategy_type",
                  "bidding_system_status", "goal_type", "tcpa", "budget", "budget_shared", "currency"):
            if getattr(d, f) is not None:
                setattr(cur, f, getattr(d, f))
        cur.human_change = cur.human_change or d.human_change
        cur.bot_change = cur.bot_change or d.bot_change
    return out


def _sum(rows: Iterable[T.CampaignDay], f: str) -> float:
    return float(sum((getattr(r, f) or 0.0) for r in rows))


def _window(by_date: Mapping[date, T.CampaignDay], end: date, n: int) -> list[T.CampaignDay]:
    start = end - timedelta(days=n - 1)
    return [r for d, r in by_date.items() if start <= d <= end]


def _active_days(by_date: Mapping[date, T.CampaignDay], end: date, n: int) -> int:
    """Số ngày trong cửa sổ tính từ ngày đầu camp có dữ liệu (ngày 0 hoạt động không có dòng → vẫn đếm)."""
    if not by_date:
        return 0
    first = min(by_date)
    start = max(first, end - timedelta(days=n - 1))
    return max(0, (end - start).days + 1)


def _is_learning(r: T.CampaignDay) -> bool:
    for v in (r.bidding_system_status, r.primary_status, r.primary_status_reasons):
        if v and any(t in str(v).upper() for t in _LEARNING_TOKENS):
            return True
    return False


def campaign_metrics(days: Sequence[T.CampaignDay], *, as_of: date, policy: T.PolicyBundle, platform: T.Platform,
                     memory: Optional[T.CampaignMemory] = None, pooled_eps: Optional[float] = None,
                     cpr3: Optional[float] = None) -> T.CampaignMetrics:
    """Chỉ số một camp (plan §3.2). Cửa sổ CPI kết thúc ở D-2 (iOS D-4: windows.settle_lag_days[_ios]).

    - spend7/installs7/conv7, CPI7/CPI14 (chỉ install) + CI80 với φ đo trên install ngày 28 ngày đã chín.
    - spend_avg7 = chi TB 7 ngày đã đóng (D-7…D-1; chi không cần chờ chín) — nền của phanh và chi kỳ vọng.
    - U7 = chi D-7…D-1 ÷ Σ ngân sách từng ngày đó theo dòng thời gian cài đặt.
    - tCPA/ngân sách = giá trị của ngày dữ liệu mới nhất. BudgetState LIMITED khi U7 ≥ u7_budget_limited
      hoặc primary_status_reasons ngày mới nhất có BUDGET.
    - Chi kỳ vọng: x = tCPA mới nhất ÷ tCPA đầu cửa sổ D-7 − 1 (bước đang chờ hiệu lực).
    - ε̂: trung vị mẫu của camp (bộ nhớ) → gộp → prior (metrics.eps_prior). mCPI để None (watch điền).
    `days` có thể chứa nhiều camp của cùng chuỗi `replaces` — gộp theo ngày."""
    p = policy
    lag = int(p.get("windows.settle_lag_days_ios", 4) if platform == T.Platform.IOS
              else p.get("windows.settle_lag_days", 2))
    n_short = int(p.get("windows.cpi_short_days", 7))
    n_long = int(p.get("windows.cpi_long_days", 14))
    n_ref = int(p.get("windows.cpi_ref_days", 28))
    z80 = float(p.get("metrics.ci_z80", 1.28))
    phi_floor = float(p.get("metrics.phi_floor", 1.0))
    window_end = as_of - timedelta(days=lag)
    last_closed = as_of - timedelta(days=1)

    by_date = _merge_by_date([d for d in days if d.date <= last_closed])
    ordered = sorted(days, key=lambda d: d.date)
    cid = ordered[-1].campaign_id if ordered else ""
    cell = next((d.cell for d in reversed(ordered) if d.cell), None)
    settled = OrderedDict((d, r) for d, r in by_date.items() if d <= window_end)

    w7, w14, w28 = (_window(settled, window_end, n) for n in (n_short, n_long, n_ref))
    spend7, spend14, spend28 = _sum(w7, "cost"), _sum(w14, "cost"), _sum(w28, "cost")
    inst7, inst14, inst28 = _sum(w7, "installs"), _sum(w14, "installs"), _sum(w28, "installs")
    conv7 = _sum(w7, "conversions")

    # φ trên chuỗi install ngày đầy đủ (ngày không có dòng = 0) trong 28 ngày đã chín
    n28 = _active_days(settled, window_end, n_ref)
    series = [(settled[d].installs if d in settled else 0.0)
              for d in (window_end - timedelta(days=i) for i in range(n28 - 1, -1, -1))]
    phi = dispersion_phi(series, floor=phi_floor)

    c7 = cpi_ci(spend7, inst7, phi, z80)
    c14 = cpi_ci(spend14, inst14, phi, z80)
    c28 = cpi(spend28, inst28)
    n14 = _active_days(settled, window_end, n_long)
    ipd = inst14 / n14 if n14 > 0 else 0.0

    latest = by_date[next(reversed(by_date))] if by_date else None
    tcpa = next((r.tcpa for r in reversed(list(by_date.values())) if r.tcpa is not None), None)
    budget = next((r.budget for r in reversed(list(by_date.values())) if r.budget is not None), None)

    last7 = _window(by_date, last_closed, 7)
    n_last7 = _active_days(by_date, last_closed, 7)
    spend_last7 = _sum(last7, "cost")
    spend_avg7 = spend_last7 / n_last7 if n_last7 > 0 else 0.0
    # U7 (SPEC v3 §B.3.1 — sửa lỗi U7): chỉ NGÀY CÓ DỮ LIỆU (có dòng + ngân sách của chính ngày đó) vào CẢ tử lẫn mẫu.
    # Bản cũ lấp ngày chưa về dữ liệu bằng ngân sách mới nhất và chi 0 → U7 bị kéo thấp giả khi dữ liệu trễ (lượt 11/11:
    # 7 ngày lịch, 3 ngày có dữ liệu → U7 0,27). Ngày thiếu ngân sách cũng không vào mẫu (khớp budget_ladder.hit_days).
    u_rows = [r for r in last7 if _num(r.budget) is not None and float(r.budget) > 0]
    budgets7 = [float(r.budget) for r in u_rows]
    u = u7(_sum(u_rows, "cost"), budgets7) if u_rows else None

    b = binding_ratio(c14.value, tcpa)
    bstate = binding_state(b, binding_min=float(p.get("metrics.binding_b_min", 0.92)),
                           slack_max=float(p.get("metrics.slack_b_max", 0.87)))
    reasons = (latest.primary_status_reasons or "") if latest else ""
    if u is None and not reasons:
        budget_state = T.BudgetState.UNKNOWN
    elif (u is not None and u >= float(p.get("metrics.u7_budget_limited", 0.90))) \
            or _BUDGET_REASON_TOKEN in reasons.upper():
        budget_state = T.BudgetState.LIMITED
    else:
        budget_state = T.BudgetState.NOT_LIMITED

    learning_days = 0
    for r in reversed(list(by_date.values())):
        if _is_learning(r):
            learning_days += 1
        else:
            break
    learning = bool(latest and _is_learning(latest))

    # ε̂: camp → gộp → prior
    samples = [s for s in (memory.eps_samples if memory else []) if _num(s) is not None]
    if samples:
        eps_hat, eps_src = float(statistics.median(samples)), "campaign"
    elif _num(pooled_eps) is not None:
        eps_hat, eps_src = float(pooled_eps), "pooled"  # type: ignore[arg-type]
    else:
        eps_hat, eps_src = float(p.get("metrics.eps_prior", 2.0)), "prior"

    start7 = last_closed - timedelta(days=6)
    tcpa_then = next((r.tcpa for d, r in by_date.items() if d >= start7 and r.tcpa is not None), None)
    x_pending = (tcpa / tcpa_then - 1.0) if (tcpa and tcpa_then) else 0.0
    exp_spend = expected_spend(budget, spend_avg7, x=x_pending, eps=eps_hat) if by_date else None

    impr14 = _sum(w14, "impressions")
    clicks14 = _sum(w14, "clicks")
    extra: dict[str, Any] = {
        "lag_days": lag, "spend_last7": spend_last7, "budget_sum7": sum(budgets7),
        "days_last7": n_last7, "u7_days": len(u_rows), "installs28": inst28, "spend28": spend28, "tcpa_7d_ago": tcpa_then,
        "pending_tcpa_x": x_pending, "data_through": (max(by_date) if by_date else None),
        "cvr14": (inst14 / clicks14) if clicks14 else None,
        "mcpi_expected_tcpa_up": None,
    }
    step = _num(p.get("bid_scale.tcpa_step_pct"))
    if c7.value is not None and step:
        extra["mcpi_expected_tcpa_up"] = expected_mcpi_tcpa(c7.value, step / 100.0, eps_hat)
        if not math.isfinite(extra["mcpi_expected_tcpa_up"]):
            extra["mcpi_expected_tcpa_up"] = None

    return T.CampaignMetrics(
        campaign_id=cid, cell=cell, as_of=as_of, window_end=window_end,
        spend7=spend7, spend14=spend14, installs7=inst7, installs14=inst14, conv7=conv7,
        cpi7=c7, cpi14=c14, cpi28=c28, phi=phi, installs_per_day=ipd, tcpa=tcpa, budget=budget,
        spend_avg7=spend_avg7, u7=u, binding_b=b, binding=bstate, budget_state=budget_state,
        learning=learning, learning_days=learning_days, expected_spend=exp_spend, mcpi=None,
        cpr3=cpr3, eps_hat=eps_hat, eps_source=eps_src, mde_rel=mde_rel(ipd, n_short, phi),
        ipm14=(inst14 / impr14 * 1000.0) if impr14 else None, cvr_search14=None,
        network_share={}, extra=extra)


def _month_bounds(month: str) -> tuple[date, int]:
    y, m = int(month[:4]), int(month[5:7])
    start = date(y, m, 1)
    nxt = date(y + (m == 12), (m % 12) + 1, 1)
    return start, (nxt - start).days


def cell_metrics(cell: T.Cell, plan: Optional[T.PlanMonth], campaigns: Mapping[str, T.CampaignMetrics],
                 unmanaged_days: Sequence[T.CampaignDay], month_days: Sequence[T.CampaignDay], *, as_of: date,
                 policy: T.PolicyBundle, budget_factor: Optional[float] = None) -> T.CellMetrics:
    """Chỉ số ô (plan §3.2). Regime để None (policy.cell_regime gán, có thể dùng stats.regime).

    - spend_mtd/installs_mtd = Σ dòng tháng của `month_days` (camp bot quản của ô) + `unmanaged_days` (camp
      người quản NGƯỜI GỌI đã gán vào ô), ngày < as_of. cpi_mtd + nhịp tính trên ngày ĐÃ CHÍN (≤ D-2/D-4).
    - phong bì ngày = envelope_day(trần tháng, chi MTD, ngày còn lại kể cả hôm nay, số ngày tháng,
      regime.envelope_front_load_x, daily_budget_ceiling).
    - tải cố định = chi D-7…D-1 của unmanaged_days ÷ 7; chi kỳ vọng = Σ expected_spend camp (thiếu → chi TB 7
      ngày) + tải cố định; B = chi kỳ vọng ÷ phong bì (phong bì 0 → B None, policy coi là hết trần).
    - CPI7_lo80 / CPI14_hi80 cấp ô gộp các camp bot quản, φ gộp Σφ·n/Σn.
    - dự phóng tháng = chi MTD + chi kỳ vọng × ngày còn lại.
    - `budget_factor` (k_m của phanh giá trị LTV/CAC, value_guard; None = không áp): trần tháng × k dùng cho CẢ phong
      bì ngày LẪN nhịp volume (sửa một chỗ thì R5b đòi đủ install theo trần cũ và đẩy chi ngược lại — rep_37 §4.3).
      `monthly_budget` của ô giữ trần gốc (vượt chi, trần cứng guard/writer tính theo trần gốc).
    plan None → valid=False (ô chỉ báo cáo)."""
    month = plan.month if plan else f"{as_of.year:04d}-{as_of.month:02d}"
    mstart, dim = _month_bounds(month)
    lag = int(policy.get("windows.settle_lag_days_ios", 4) if cell.platform == T.Platform.IOS
              else policy.get("windows.settle_lag_days", 2))
    settled_end = as_of - timedelta(days=lag)
    last_closed = as_of - timedelta(days=1)
    rows = [r for r in list(month_days) + list(unmanaged_days)
            if mstart <= r.date <= last_closed and r.date.strftime("%Y-%m") == month]
    spend_mtd = _sum(rows, "cost")
    inst_mtd = _sum(rows, "installs")
    srows = [r for r in rows if r.date <= settled_end]
    cpi_mtd = cpi(_sum(srows, "cost"), _sum(srows, "installs"))
    days_elapsed = max(0, min(dim, (as_of - mstart).days))
    days_remaining = dim - days_elapsed
    settled_elapsed = max(0, min(dim, (settled_end - mstart).days + 1))

    u_start = last_closed - timedelta(days=6)
    unmanaged_load = _sum([r for r in unmanaged_days if u_start <= r.date <= last_closed], "cost") / 7.0
    exp_managed = 0.0
    for m in campaigns.values():
        v = m.expected_spend if m.expected_spend is not None else m.spend_avg7
        exp_managed += float(v or 0.0)
    expected_day = exp_managed + unmanaged_load

    z80 = float(policy.get("metrics.ci_z80", 1.28))
    phi_c = pooled_phi((m.phi, m.installs14) for m in campaigns.values())
    c7 = cpi_ci(sum(m.spend7 for m in campaigns.values()), sum(m.installs7 for m in campaigns.values()), phi_c, z80)
    c14 = cpi_ci(sum(m.spend14 for m in campaigns.values()), sum(m.installs14 for m in campaigns.values()), phi_c,
                 z80)

    if plan is None:
        return T.CellMetrics(cell=cell.cell, month=month, kpi_cpi=None, monthly_budget=None, spend_mtd=spend_mtd,
                             installs_mtd=inst_mtd, cpi_mtd=cpi_mtd, days_elapsed=days_elapsed, days_in_month=dim,
                             envelope_day=None, expected_spend_day=expected_day, unmanaged_load=unmanaged_load,
                             b_ratio=None, pace=None, cpi7_lo80=c7.lo, cpi14_hi80=c14.hi,
                             projected_month_spend=spend_mtd + expected_day * days_remaining, regime=None,
                             valid=False, invalid_reason=f"Ô {cell.cell} chưa khai kế hoạch tháng {month} trong control")

    kf = _num(budget_factor)
    mb_eff = (float(plan.monthly_budget) * kf) if (kf is not None and kf > 0 and plan.monthly_budget) else None
    env = envelope_day(mb_eff if mb_eff is not None else plan.monthly_budget, spend_mtd, days_remaining, dim,
                       front_load_x=float(policy.get("regime.envelope_front_load_x", 1.10)),
                       daily_ceiling=plan.daily_budget_ceiling)
    b = (expected_day / env) if env else None
    pace = volume_pace(_sum(srows, "installs"), mb_eff if mb_eff is not None else plan.monthly_budget, plan.kpi_cpi,
                       settled_elapsed / dim)
    valid, why = True, ""
    if cell.cpi_definition != "google_install_conversions":
        valid, why = False, f"cpi_definition '{cell.cpi_definition}' chưa hỗ trợ (chỉ google_install_conversions)"
    return T.CellMetrics(cell=cell.cell, month=month, kpi_cpi=plan.kpi_cpi, monthly_budget=plan.monthly_budget,
                         spend_mtd=spend_mtd, installs_mtd=inst_mtd, cpi_mtd=cpi_mtd, days_elapsed=days_elapsed,
                         days_in_month=dim, envelope_day=env, expected_spend_day=expected_day,
                         unmanaged_load=unmanaged_load, b_ratio=b, pace=pace, cpi7_lo80=c7.lo, cpi14_hi80=c14.hi,
                         projected_month_spend=spend_mtd + expected_day * days_remaining, regime=None,
                         valid=valid, invalid_reason=why, budget_factor=kf if mb_eff is not None else None,
                         monthly_budget_eff=mb_eff)


# ============================================================================ ngân sách v3 (SPEC v3 §B.3)
def budget_points(days: Sequence[T.CampaignDay], *, until: date) -> list[BL.DayPoint]:
    """Chuỗi ngày của MỘT camp (gộp chuỗi `replaces` theo ngày) tới hết `until` (thường D-1 — chi không cần chờ chín):
    chi, ngân sách ngày của CHÍNH ngày đó (thiếu / ≤ 0 → None), install. Ngày không có dòng thì không có điểm (không
    phải chi 0) — budget_ladder.hit_days và U7 chỉ đếm ngày có dữ liệu."""
    out: list[BL.DayPoint] = []
    for d, r in _merge_by_date([x for x in days if x.date <= until]).items():
        b = _num(r.budget)
        out.append(BL.DayPoint(day=d, spend=_num(r.cost), budget=b if b is not None and b > 0 else None,
                               conversions=_num(r.installs)))
    return out


def budget_steps(points: Sequence[BL.DayPoint]) -> list[tuple[date, float, float]]:
    """Mọi lần ngân sách đổi giữa hai ngày có ngân sách liền nhau (bất kể ai đổi): (ngày đầu của mức mới, trước, sau).
    Ngày đổi chi lẫn hai mức nên các phép đo trước / sau đều bỏ nó."""
    seq = sorted((p for p in points if p.budget is not None), key=lambda p: p.day)
    out: list[tuple[date, float, float]] = []
    for a, b in zip(seq, seq[1:]):
        if abs(float(b.budget) - float(a.budget)) > max(1e-9, 1e-6 * max(abs(a.budget), abs(b.budget))):
            out.append((b.day, float(a.budget), float(b.budget)))
    return out


def window_sum(points: Sequence[BL.DayPoint], start: date, end: date) -> tuple[int, float, float]:
    """(số ngày có chi, Σ chi, Σ install) của chuỗi ngày trong [start, end] (watch dùng cho phản ứng chi của bước)."""
    return _span({p.day: p for p in points}, start, end)


def _span(by_day: Mapping[date, BL.DayPoint], start: date, end: date) -> tuple[int, float, float]:
    """(số ngày có chi, Σ chi, Σ install) trong [start, end]."""
    n, s, i = 0, 0.0, 0.0
    d = start
    while d <= end:
        p = by_day.get(d)
        if p is not None and p.spend is not None:
            n += 1
            s += float(p.spend)
            i += float(p.conversions or 0.0)
        d += timedelta(days=1)
    return n, s, i


def spend_responses(points: Sequence[BL.DayPoint], *, now: date, window_days: int,
                    block_days: int) -> list[tuple[date, Optional[float]]]:
    """§B.3.1 "chặn thêm": phản ứng chi của mỗi lần TĂNG ngân sách (bất kể ai đổi) trong `block_days` ngày qua =
    budget_ladder.spend_response(chi TB `window_days` ngày TRƯỚC, chi TB `window_days` ngày SAU, ngân sách trước, sau);
    ngày đổi không tính (chi lẫn hai mức). Chưa đủ `window_days` ngày có chi ở mỗi phía → None (chưa chấm)."""
    by = {p.day: p for p in points}
    out: list[tuple[date, Optional[float]]] = []
    for d, b0, b1 in budget_steps(points):
        if b1 <= b0 or not 0 <= (now - d).days <= int(block_days):
            continue
        w = int(window_days)
        n0, s0, _ = _span(by, d - timedelta(days=w), d - timedelta(days=1))
        n1, s1, _ = _span(by, d + timedelta(days=1), d + timedelta(days=w))
        r = BL.spend_response(s0 / n0, s1 / n1, b0, b1) if n0 >= w and n1 >= w else None
        out.append((d, r))
    return out


def precedent_events(points: Sequence[BL.DayPoint], *, as_of: date, end: date, bot_days: Iterable[date],
                     window_days: int, pre_days: int = 14, post_days: int = 14, phi: float = 1.0
                     ) -> list[dict[str, Any]]:
    """Các lần NGƯỜI tăng ngân sách (§B.3.2b) trong `window_days` ngày trước `as_of`: lần đổi lên trong chuỗi ngân sách
    ngày, TRỪ ngày bot đổi ngân sách theo sổ máy (±1 ngày — lệch múi giờ). CPI biên đo như disc_budget §4: `pre_days`
    ngày trước / `post_days` ngày sau, bỏ ngày đổi, cả hai cửa sổ phải đủ ngày có chi và cửa sổ sau đã chín (≤ `end`).
    Chi không tăng (Δchi ≤ 0) → bỏ (không đo được CPI biên). Chi tăng mà install không tăng → `no_gain` (CPI biên
    không giới hạn — cổng tính là vô hạn). z = Δinstall/ngày ÷ sd (quasi-Poisson, cùng công thức watch._mcpi).
    Mỗi lần: {day, budget_before, budget_after, cpi_before, mcpi, ratio, no_gain, dspend_pd, dinst_pd, z}."""
    by = {p.day: p for p in points}
    bots = [d for d in bot_days if d is not None]
    out: list[dict[str, Any]] = []
    for d, b0, b1 in budget_steps(points):
        if b1 <= b0 or (as_of - d).days > int(window_days) or (as_of - d).days < 0:
            continue
        if any(abs((d - bd).days) <= 1 for bd in bots):
            continue                                    # bước của bot — không phải tiền lệ của người
        if d + timedelta(days=int(post_days)) > end:
            continue                                    # cửa sổ sau chưa chín đủ
        n0, s0, i0 = _span(by, d - timedelta(days=int(pre_days)), d - timedelta(days=1))
        n1, s1, i1 = _span(by, d + timedelta(days=1), d + timedelta(days=int(post_days)))
        if n0 < int(pre_days) or n1 < int(post_days) or i0 <= 0:
            continue
        ds = s1 / n1 - s0 / n0
        if ds <= 0:
            continue
        di = i1 / n1 - i0 / n0
        sd = math.sqrt(max(float(phi), 1.0) * (i1 / n1 / n1 + i0 / n0 / n0))
        cpi_b = s0 / i0
        mc = ds / di if di > 0 else None
        out.append({"day": d.isoformat(), "budget_before": b0, "budget_after": b1, "cpi_before": cpi_b,
                    "mcpi": mc, "ratio": (mc / cpi_b) if mc is not None else None, "no_gain": mc is None,
                    "dspend_pd": ds, "dinst_pd": di, "z": (di / sd) if sd > 0 else None})
    return out


def precedent_gate(events: Sequence[Mapping[str, Any]], *, cpi7: Optional[float], kpi: float, cfg: Mapping[str, Any],
                   portfolio_x: Optional[float] = None) -> dict[str, Any]:
    """Cổng tiền lệ CPI biên (§B.3.2b) trên `precedent_events`: M_camp = trung vị (CPI biên ÷ CPI trước); chặn AUTO khi
    CPI7 × M_camp > marginal_cpi_max_x_kpi × KPI. Lần chi tăng mà install không tăng tính CPI biên vô hạn (phía an
    toàn). Ít hơn precedent_min_events lần đo → không áp cổng (in ước lượng theo hệ số danh mục khi policy khai
    `portfolio_x`). Không có lần "không mua thêm được" → gọi thẳng budget_ladder.precedent_gate (một cài đặt)."""
    fin = [(float(e["cpi_before"]), float(e["mcpi"])) for e in events if _num(e.get("mcpi")) and e["mcpi"] > 0]
    nog = sum(1 for e in events if e.get("no_gain"))
    if not nog:
        out = dict(BL.precedent_gate(cpi7=cpi7, events=fin, kpi=kpi, cfg=cfg, portfolio_x=portfolio_x))
    else:
        need = int(cfg["precedent_min_events"])
        n = len(fin) + nog
        lim = float(cfg["marginal_cpi_max_x_kpi"]) * float(kpi)
        c7 = _num(cpi7)
        out = {"m_camp": None, "n": n, "expected_mcpi": None, "limit": lim, "portfolio_mcpi": None, "block": False,
               "why": ""}
        if n < need:
            px = _num(portfolio_x)
            if px is not None and c7 is not None:
                out["portfolio_mcpi"] = c7 * px
            out["why"] = f"chưa có tiền lệ riêng ({n} lần đo, cần {need})"
        else:
            m = statistics.median(sorted([b_m[1] / b_m[0] for b_m in fin] + [math.inf] * nog))
            if c7 is None:
                out.update(block=True, why="có tiền lệ CPI biên nhưng thiếu CPI7")
            elif not math.isfinite(m):
                out.update(block=True, why=f"đa số lần người tăng ngân sách ({nog}/{n}) chi thêm mà không thêm install "
                                           "— CPI biên không giới hạn")
            else:
                out.update(m_camp=m, expected_mcpi=c7 * m, block=c7 * m > lim + 1e-9,
                           why=(f"CPI biên dự kiến {c7 * m:,.2f} " + ("vượt" if c7 * m > lim + 1e-9 else "trong")
                                + f" ngưỡng {lim:,.2f} ({n} lần đo, hệ số {m:.2f})"))
    out["n_no_gain"] = nog
    out["events"] = [{"day": e.get("day"),
                      "ratio": round(float(e["ratio"]), 4) if _num(e.get("ratio")) is not None else None,
                      "no_gain": bool(e.get("no_gain"))} for e in events]
    return out


def saturation_seed(events: Sequence[Mapping[str, Any]], *, kpi: float, as_of: date, window_days: int,
                    min_z: float = 2.0) -> Optional[dict[str, Any]]:
    """Điểm bão hoà khởi tạo từ lịch sử (§B.3.7 mục 5): lần NGƯỜI tăng ngân sách trong `window_days` ngày qua mà sau
    đó |z| ≥ min_z và CPI biên > KPI (chi tăng mà install giảm rõ rệt cũng tính) → mức ngân sách TRƯỚC lần đó là trần
    mềm — máy chỉ vượt qua R4_SCALE_PROPOSE (T1). Nhiều lần → mức thấp nhất (phía an toàn). Không có → None."""
    hits = []
    for e in events:
        try:
            d = date.fromisoformat(str(e.get("day"))[:10])
        except ValueError:
            continue
        z = _num(e.get("z"))
        if (as_of - d).days > int(window_days) or z is None or abs(z) < float(min_z):
            continue
        mc = _num(e.get("mcpi"))
        if mc is None or mc > float(kpi):
            hits.append(e)
    if not hits:
        return None
    return {"cap": min(float(e["budget_before"]) for e in hits), "days": [str(e["day"]) for e in hits],
            "n": len(hits)}


def implied_mcpi_window(points: Sequence[BL.DayPoint], *, start: date, end: date, days: int = 14,
                        phi: float = 1.0) -> dict[str, Any]:
    """CPI biên ngầm định của một thang (§B.3.5): budget_ladder.implied_mcpi giữa `days` ngày TRƯỚC bước đầu và `days`
    ngày SAU (bỏ ngày bước đầu; cửa sổ sau cắt ở `end` = ngày đã chín). Nhãn "dưới ngưỡng đo được" khi |Δinstall|
    tương đối < MDE `days`v`days` của camp (mde_rel). Thiếu số → value None."""
    by = {p.day: p for p in points}
    n0, s0, i0 = _span(by, start - timedelta(days=int(days)), start - timedelta(days=1))
    n1, s1, i1 = _span(by, start + timedelta(days=1), min(start + timedelta(days=int(days)), end))
    out: dict[str, Any] = {"value": None, "pre_days": n0, "post_days": n1, "dinst_rel": None, "mde_rel": None,
                           "below_mde": False, "label": ""}
    if not n0 or not n1:
        return out
    out["value"] = BL.implied_mcpi(s0 / n0, i0 / n0, s1 / n1, i1 / n1)
    if i0 > 0:
        rel = (i1 / n1) / (i0 / n0) - 1.0
        mde = mde_rel(i0 / n0, int(days), phi)
        below = mde is not None and abs(rel) < mde
        out.update(dinst_rel=rel, mde_rel=mde, below_mde=below, label="dưới ngưỡng đo được" if below else "")
    return out


def apply_test_reserve(cm: T.CellMetrics, reserved_daily: Optional[float], test_spend_day: float = 0.0) -> bool:
    """Giữ chỗ phong bì ngày của ô cha cho camp test (§D.4.1; số từ testing_uac.reserved_daily): phong bì ngày trừ phần
    giữ chỗ; B = (chi kỳ vọng − chi kỳ vọng của camp test) ÷ (phong bì − giữ chỗ) — chế độ ô tính trên PHẦN CÒN LẠI và
    camp chính tự nhường tiền qua luật thường; dự phóng tháng cộng phần giữ chỗ CHƯA chi (max(0, giữ chỗ − chi camp
    test)) × ngày còn lại — lệnh tăng của camp khác không ăn vào tiền test (§B.3.4). Giữ chỗ ≥ phong bì → phong bì 0
    (B None → CPI_DOWN). Áp MỘT lần cho mỗi CellMetrics (đánh dấu `test_reserved_daily`); trả True khi có áp."""
    r = _num(reserved_daily)
    if r is None or r <= 0 or getattr(cm, "test_reserved_daily", None) is not None:
        return False
    ts = max(0.0, _num(test_spend_day) or 0.0)
    cm.test_reserved_daily = r  # type: ignore[attr-defined]
    cm.test_reserve_unspent_daily = max(0.0, r - ts)  # type: ignore[attr-defined]  # phần đã cộng vào dự phóng (F3)
    remaining = max(0, int(cm.days_in_month) - int(cm.days_elapsed))
    if cm.envelope_day is not None:
        env = max(0.0, float(cm.envelope_day) - r)
        cm.envelope_day = env
        own = max(0.0, float(cm.expected_spend_day or 0.0) - ts)
        cm.b_ratio = (own / env) if env > 0 else None
    if cm.projected_month_spend is not None:
        cm.projected_month_spend = float(cm.projected_month_spend) + max(0.0, r - ts) * remaining
    return True
