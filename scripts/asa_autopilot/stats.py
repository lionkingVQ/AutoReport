"""stats — thống kê nhỏ cho ASA Autopilot: CI quasi-Poisson cho CPI, CI tỉ lệ, CPI biên giữa hai cửa sổ, MDE.

Mô hình: installs ~ Poisson với hệ số phân tán φ ≥ 1 (quasi-Poisson: Var = φ·μ); spend coi như đã biết.
CPI = spend ÷ installs ⇒ khoảng tin cậy của CPI là nghịch đảo khoảng tin cậy của số install.
Không dùng tap→install làm căn cứ (view-through làm nó > 100%).

Hàm thuần, không đọc file, không phụ thuộc sản phẩm. CHỈ dùng thư viện chuẩn (không scipy/numpy): engine ASA chạy
được trên máy mới (Mac/Windows) chỉ với `requirements.txt`. Khoảng Garwood tự tính bằng hàm gamma không đầy đủ
chuẩn hoá P(a, x) và nghịch đảo của nó (0,5·χ²_ppf(q, 2a) = P⁻¹(a, q)); khớp scipy ≤ 1e-12 tương đối trên lưới
count 0–1e5 × z 0–3 (selftest `data`, bảng giá trị chuẩn)."""
from __future__ import annotations

import functools
import math
from typing import Iterable, Optional

INF = float("inf")

# ------------------------------------------------------------------ gamma không đầy đủ (thay scipy.stats.chi2/norm)
_EPS = 1e-15
_TINY = 1e-300
_LN2PI = math.log(2.0 * math.pi)
# Phần dư Stirling của lnΓ(a), dùng khi a ≥ 10: sai số < 1e-16.
_STIRLING = (1.0 / 12.0, -1.0 / 360.0, 1.0 / 1260.0, -1.0 / 1680.0, 1.0 / 1188.0, -691.0 / 360360.0, 1.0 / 156.0)
_A_QUAD = 200.0          # a từ ngưỡng này: cầu phương (chuỗi/liên phân số cần ~√a vòng)


def _gauss_legendre(n: int) -> tuple[tuple[float, ...], tuple[float, ...]]:
    """Nút + trọng số Gauss–Legendre n điểm trên [0, 1] (Newton trên đa thức Legendre — tính một lần khi nạp)."""
    ys: list[float] = []
    ws: list[float] = []
    for i in range(1, n + 1):
        z = math.cos(math.pi * (i - 0.25) / (n + 0.5))
        pp = 1.0
        for _ in range(100):
            p1, p2 = 1.0, 0.0
            for j in range(1, n + 1):
                p3, p2 = p2, p1
                p1 = ((2.0 * j - 1.0) * z * p2 - (j - 1.0) * p3) / j
            pp = n * (z * p1 - p2) / (z * z - 1.0)
            z1, z = z, z - p1 / pp
            if abs(z - z1) <= 1e-15:
                break
        ys.append(0.5 * (1.0 - z))
        ws.append(1.0 / ((1.0 - z * z) * pp * pp))
    return tuple(ys), tuple(ws)


_GL_Y, _GL_W = _gauss_legendre(48)


def _log_kernel(a: float, x: float) -> float:
    """ln(x^a·e^(−x)/Γ(a)), x > 0. a ≥ 10: viết theo t = (x − a)/a và Stirling để khỏi trừ hai số cỡ a·ln a
    (cách trừ thẳng mất ~1e-9 tương đối khi a ~ 1e6)."""
    if a < 10.0:
        return a * math.log(x) - x - math.lgamma(a)
    t = (x - a) / a
    if abs(t) < 0.1:                       # t − ln(1+t) = Σ_{k≥2} (−t)^k / k — cộng thẳng để giữ chữ số khi t nhỏ
        d, term, k = 0.0, t, 1
        while True:
            k += 1
            term *= -t
            nd = d - term / k
            if nd == d:
                break
            d = nd
    else:
        d = t - math.log1p(t)
    inv = 1.0 / a
    inv2 = inv * inv
    s, pw = 0.0, inv
    for c in _STIRLING:
        s += c * pw
        pw *= inv2
    return -a * d + 0.5 * (math.log(a) - _LN2PI) - s


def _gammp_quad(a: float, x: float) -> float:
    """P(a, x) cho a lớn: Gauss–Legendre trên cửa sổ đủ rộng quanh x (kiểu Numerical Recipes gammpapprox)."""
    sa = math.sqrt(a)
    if x > a:
        xu = max(a + 11.5 * sa, x + 6.0 * sa)            # Q = ∫_x^xu
    else:
        xu = max(0.0, min(a - 7.5 * sa, x - 5.0 * sa))     # P = ∫_xu^x
    h = xu - x
    s = 0.0
    for y, w in zip(_GL_Y, _GL_W):
        t = x + h * y
        if t > 0.0:
            s += w * math.exp(_log_kernel(a, t)) / t
    ans = s * h
    return 1.0 - ans if x > a else -ans                    # theo phía tích phân (ans dưới tràn = 0 vẫn đúng phía)


def _gammp(a: float, x: float) -> float:
    """Hàm gamma không đầy đủ dưới, chuẩn hoá: P(a, x) = γ(a, x)/Γ(a); a > 0."""
    if x <= 0.0:
        return 0.0
    if a >= _A_QUAD:
        return min(1.0, max(0.0, _gammp_quad(a, x)))
    lpre = _log_kernel(a, x)
    cap = 400 + int(30.0 * math.sqrt(a + x))
    if x < a + 1.0:                                        # chuỗi
        ap = a
        d = s = 1.0 / a
        for _ in range(cap):
            ap += 1.0
            d *= x / ap
            s += d
            if abs(d) < abs(s) * _EPS:
                break
        return min(1.0, s * math.exp(lpre))
    b = x + 1.0 - a                                        # liên phân số (Lentz) cho Q = 1 − P
    c = 1.0 / _TINY
    d = 1.0 / b
    h = d
    for i in range(1, cap):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < _TINY:
            d = _TINY
        c = b + an / c
        if abs(c) < _TINY:
            c = _TINY
        d = 1.0 / d
        dl = d * c
        h *= dl
        if abs(dl - 1.0) < _EPS:
            break
    return max(0.0, 1.0 - math.exp(lpre) * h)


def _gammp_inv(a: float, p: float) -> float:
    """x sao cho P(a, x) = p (= scipy.special.gammaincinv). Đoán đầu kiểu Numerical Recipes invgammp rồi Halley tới
    bước < 1e-11·x. p ≤ 0 → 0; p ≥ 1 → vô cực; NaN / a vô cực → NaN (như scipy)."""
    if p != p or a != a or a == INF:
        return math.nan
    if p <= 0.0:
        return 0.0
    if p >= 1.0:
        return INF
    if a > 1.0:
        pp = p if p < 0.5 else 1.0 - p
        t = math.sqrt(-2.0 * math.log(pp))
        x = (2.30753 + t * 0.27061) / (1.0 + t * (0.99229 + t * 0.04481)) - t
        if p < 0.5:
            x = -x
        x = max(1e-3, a * (1.0 - 1.0 / (9.0 * a) - x / (3.0 * math.sqrt(a))) ** 3)
    else:
        t = 1.0 - a * (0.253 + a * 0.12)
        x = (p / t) ** (1.0 / a) if p < t else 1.0 - math.log(1.0 - (p - t) / (1.0 - t))
    for _ in range(60):
        if x <= 0.0:
            return 0.0
        err = _gammp(a, x) - p
        dens = math.exp(_log_kernel(a, x)) / x
        if not dens > 0.0:
            break
        u = err / dens
        step = u / (1.0 - 0.5 * min(1.0, u * ((a - 1.0) / x - 1.0)))
        x -= step
        if x <= 0.0:
            x = 0.5 * (x + step)
        if abs(step) <= 1e-11 * x:
            break
    return x


@functools.lru_cache(maxsize=8192)
def _poisson_ci(count: float, z: float) -> tuple[float, float]:
    """Khoảng Garwood (chính xác) cho trung bình Poisson, mức tin cậy hai phía ứng với z.

    lo = 0,5·χ²_ppf(α/2, 2k) = P⁻¹(k, α/2); hi = 0,5·χ²_ppf(1 − α/2, 2k + 2) = P⁻¹(k + 1, 1 − α/2);
    α = 2·(1 − Φ(z)) = erfc(z/√2)."""
    alpha = math.erfc(float(z) / math.sqrt(2.0))
    k = max(0.0, float(count))
    lo = 0.0 if k <= 0 else _gammp_inv(k, alpha / 2.0)
    hi = _gammp_inv(k + 1.0, 1.0 - alpha / 2.0)
    return float(lo), float(hi)


def installs_ci(installs: float, *, z: float = 1.28, phi: float = 1.0) -> tuple[float, float]:
    """CI số install theo quasi-Poisson: co về cỡ mẫu hiệu dụng n/φ, tính Garwood, rồi nhân lại φ."""
    phi = max(1.0, float(phi or 1.0))
    n_eff = max(0.0, float(installs)) / phi
    lo, hi = _poisson_ci(n_eff, z)
    return lo * phi, hi * phi


def cpi_ci(spend: float, installs: float, *, z: float = 1.28, phi: float = 1.0
           ) -> tuple[Optional[float], Optional[float], Optional[float]]:
    """(cpi, lo, hi). installs = 0 → cpi None, lo = spend/hi_install, hi = vô cực. spend ≤ 0 và installs = 0 → (None, None, None)."""
    spend = float(spend or 0.0)
    installs = float(installs or 0.0)
    if installs <= 0 and spend <= 0:
        return None, None, None
    lo_i, hi_i = installs_ci(installs, z=z, phi=phi)
    cpi = spend / installs if installs > 0 else None
    lo = spend / hi_i if hi_i > 0 else 0.0
    hi = spend / lo_i if lo_i > 0 else INF
    return cpi, lo, hi


def prop_ci(k: float, n: float, *, z: float = 1.28) -> tuple[Optional[float], Optional[float], Optional[float]]:
    """Tỉ lệ k/n kèm khoảng Wilson. n ≤ 0 → (None, None, None)."""
    n = float(n or 0.0)
    if n <= 0:
        return None, None, None
    p = min(1.0, max(0.0, float(k) / n))
    den = 1.0 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return p, max(0.0, centre - half), min(1.0, centre + half)


def dispersion(observed: Iterable[float], expected: Iterable[float]) -> float:
    """Hệ số phân tán φ = Pearson χ² / bậc tự do (sàn 1,0). Dùng cho chuỗi đếm theo ngày."""
    obs = [float(x) for x in observed]
    exp = [float(x) for x in expected]
    pairs = [(o, e) for o, e in zip(obs, exp) if e > 0]
    if len(pairs) < 3:
        return 1.0
    chi2 = sum((o - e) ** 2 / e for o, e in pairs)
    return max(1.0, chi2 / (len(pairs) - 1))


def marginal_cpi(spend_a: float, installs_a: float, spend_b: float, installs_b: float, *,
                 z: float = 1.28, phi: float = 1.0, z_min: float = 2.0) -> Optional[dict]:
    """CPI biên của phần tiền THÊM giữa cửa sổ a (trước) và b (sau), hai cửa sổ cùng độ dài.

    Δspend = b − a, Δinstalls = b − a; Var(Δinstalls) = φ·(installs_a + installs_b).
    Trả None khi: Δinstalls ≤ 0, Δspend ≤ 0 (không có tiền thêm để chấm), hoặc z(Δinstalls) < z_min
    (chênh install chưa phân biệt được với nhiễu). Ngược lại {cpi, lo, hi, z, d_spend, d_installs}.
    """
    ds = float(spend_b or 0) - float(spend_a or 0)
    di = float(installs_b or 0) - float(installs_a or 0)
    if di <= 0 or ds <= 0:
        return None
    phi = max(1.0, float(phi or 1.0))
    sd = math.sqrt(phi * (max(0.0, float(installs_a or 0)) + max(0.0, float(installs_b or 0))))
    if sd <= 0:
        return None
    zi = di / sd
    if zi < z_min:
        return None
    lo_i = di - z * sd
    hi_i = di + z * sd
    return {"cpi": ds / di, "lo": ds / hi_i, "hi": (ds / lo_i) if lo_i > 0 else INF,
            "z": zi, "d_spend": ds, "d_installs": di}


def mde(installs: float, *, alpha_z: float = 1.96, power_z: float = 0.84, phi: float = 1.0) -> Optional[float]:
    """Hiệu ứng tương đối nhỏ nhất phát hiện được khi so hai cửa sổ cùng độ dài, mỗi cửa sổ ~`installs` install.

    rel = (z_α + z_β) · sqrt(2φ / n). installs ≤ 0 → None."""
    n = float(installs or 0.0)
    if n <= 0:
        return None
    return (alpha_z + power_z) * math.sqrt(2.0 * max(1.0, float(phi or 1.0)) / n)


def two_prop_z(p_new: float, n_new: float, p_base: float, n_base: float, *, phi: float = 1.0) -> Optional[float]:
    """z của chênh hai tỉ lệ (p_new − p_base) dưới H0 dùng p gộp; chia √φ cho phân tán giữa ngày."""
    if n_new <= 0 or n_base <= 0:
        return None
    p = (p_new * n_new + p_base * n_base) / (n_new + n_base)
    var = p * (1 - p) * (1.0 / n_new + 1.0 / n_base) * max(1.0, float(phi or 1.0))
    if var <= 0:
        return None
    return (p_new - p_base) / math.sqrt(var)


def pooled(rows: Iterable[tuple[float, float]]) -> tuple[float, float]:
    """Gộp (spend, installs) của nhiều thực thể ít mẫu (ad group/ô) → (Σspend, Σinstalls)."""
    s = i = 0.0
    for sp, ins in rows:
        s += float(sp or 0)
        i += float(ins or 0)
    return s, i
