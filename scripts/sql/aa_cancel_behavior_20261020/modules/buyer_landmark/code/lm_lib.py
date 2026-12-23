"""lm_lib.py -- shared helpers for module buyer_landmark (feature definitions, risk sets, Firth logistic, Cox, ledger rows).
Import with:  thêm thư mục gốc nghiên cứu và thư mục code của mô-đun vào sys.path
"""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import math
import numpy as np
import pandas as pd
from pathlib import Path
from scipy import stats

ROOT = paths.WORK
OUT = ROOT / "out" / "buyer_landmark"
OUT.mkdir(parents=True, exist_ok=True)
CAP_H = 720.0   # administrative censoring for time-to-event (= end of first month; monthly first period is 720-745 h)

LEDGER_COLS = ["test_id", "family", "population", "feature", "window", "n_case", "n_control", "case_value", "control_value", "effect", "ci_lo", "ci_hi", "p", "q_bh",
               "direction", "primary", "note"]


# ------------------------------------------------------------------------------------------------------------------ Firth logistic
def _sigmoid(z):
    return 1.0 / (1.0 + np.exp(-np.clip(z, -35, 35)))


def _pll(X, y, b):
    p = _sigmoid(X @ b)
    w = p * (1 - p)
    XW = X * np.sqrt(w)[:, None]
    I = XW.T @ XW
    sign, logdet = np.linalg.slogdet(I)
    ll = float(np.sum(y * np.log(p + 1e-300) + (1 - y) * np.log(1 - p + 1e-300)))
    return ll + 0.5 * (logdet if sign > 0 else -1e9)


def firth_fit(X, y, fixed=(), max_iter=300, tol=1e-8):
    """Firth penalised logistic regression. X must include the intercept column. `fixed` = column indices constrained to 0 (the Jeffreys penalty always uses the FULL design,
    which is what the penalised likelihood-ratio test needs). Returns (beta, cov_full, pll, converged)."""
    n, k = X.shape
    free = [i for i in range(k) if i not in set(fixed)]
    b = np.zeros(k)
    cur = _pll(X, y, b)
    ok = False
    for it in range(max_iter):
        p = _sigmoid(X @ b)
        w = p * (1 - p)
        XW = X * np.sqrt(w)[:, None]
        I = XW.T @ XW
        Iinv = np.linalg.pinv(I)
        h = np.einsum("ij,jk,ik->i", XW, Iinv, XW)
        U = X.T @ (y - p + h * (0.5 - p))
        If = I[np.ix_(free, free)]
        step = np.zeros(k)
        step[free] = np.linalg.pinv(If) @ U[free]
        mx = np.abs(step).max()
        if mx > 3:
            step = step * 3 / mx
        t = 1.0
        while t > 1e-6:
            nb = b + t * step
            val = _pll(X, y, nb)
            if val >= cur - 1e-10:
                break
            t /= 2
        b = nb
        cur = val
        if np.abs(t * step).max() < tol:
            ok = True
            break
    p = _sigmoid(X @ b)
    w = p * (1 - p)
    XW = X * np.sqrt(w)[:, None]
    cov = np.linalg.pinv(XW.T @ XW)
    return b, cov, cur, ok


def firth_effect(x, y, standardize=False):
    """Single predictor. Returns dict(or_, lo, hi, p, ok, sd). p = penalised likelihood-ratio test (beta_j fixed at 0 inside the full-design penalty). Wald CI from the Firth covariance.
    If standardize the predictor is z-scored first (OR per 1 SD)."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    if standardize:
        sd = x.std(ddof=0)
        if not sd > 0:
            return dict(or_=np.nan, lo=np.nan, hi=np.nan, p=np.nan, ok=False, sd=np.nan)
        x = (x - x.mean()) / sd
    else:
        sd = np.nan
    X1 = np.column_stack([np.ones(len(x)), x])
    b1, cov1, pll1, ok1 = firth_fit(X1, y)
    b0, cov0, pll0, ok0 = firth_fit(X1, y, fixed=(1,))
    chi = max(2 * (pll1 - pll0), 0.0)
    p = float(stats.chi2.sf(chi, 1))
    se = math.sqrt(cov1[1, 1])
    return dict(or_=float(math.exp(b1[1])), lo=float(math.exp(b1[1] - 1.96 * se)), hi=float(math.exp(b1[1] + 1.96 * se)), p=p, ok=bool(ok1 and ok0), sd=float(sd) if sd == sd else np.nan)


def firth_multi(Xdf: pd.DataFrame, y, labels=None):
    """Multi-predictor Firth logistic: coefficients, ORs, Wald CI and per-predictor penalised LRT p. Xdf columns are used as given (z-score before)."""
    cols = list(Xdf.columns)
    X = np.column_stack([np.ones(len(Xdf)), Xdf.values.astype(float)])
    y = np.asarray(y, dtype=float)
    b, cov, pll, ok = firth_fit(X, y)
    rows = []
    for j, c in enumerate(cols, start=1):
        b0, cov0, pll0, ok0 = firth_fit(X, y, fixed=(j,))
        chi = max(2 * (pll - pll0), 0.0)
        se = math.sqrt(cov[j, j])
        rows.append(dict(feature=c, coef=float(b[j]), se=se, OR=float(math.exp(b[j])), lo=float(math.exp(b[j] - 1.96 * se)), hi=float(math.exp(b[j] + 1.96 * se)),
                         p=float(stats.chi2.sf(chi, 1))))
    return pd.DataFrame(rows), dict(n=len(y), events=int(y.sum()), converged=ok)


# ------------------------------------------------------------------------------------------------------------------ Cox
def cox_effect(df, dur, ev, x, strata="plan_fam", standardize=False, penalizer=0.0):
    """Single-predictor Cox (lifelines) with strata. Returns dict(hr, lo, hi, p, n, events)."""
    from lifelines import CoxPHFitter
    d = df[[dur, ev, strata, x]].dropna().copy()
    if standardize:
        sd = d[x].std(ddof=0)
        if not sd > 0:
            return dict(hr=np.nan, lo=np.nan, hi=np.nan, p=np.nan, n=len(d), events=int(d[ev].sum()))
        d[x] = (d[x] - d[x].mean()) / sd
    if d[x].nunique() < 2 or d[ev].sum() < 3:
        return dict(hr=np.nan, lo=np.nan, hi=np.nan, p=np.nan, n=len(d), events=int(d[ev].sum()))
    try:
        m = CoxPHFitter(penalizer=penalizer)
        m.fit(d, duration_col=dur, event_col=ev, strata=[strata] if strata else None)
        s = m.summary.loc[x]
        return dict(hr=float(s["exp(coef)"]), lo=float(s["exp(coef) lower 95%"]), hi=float(s["exp(coef) upper 95%"]), p=float(s["p"]), n=len(d), events=int(d[ev].sum()))
    except Exception as e:  # convergence
        try:
            m = CoxPHFitter(penalizer=0.05)
            m.fit(d, duration_col=dur, event_col=ev, strata=[strata] if strata else None)
            s = m.summary.loc[x]
            return dict(hr=float(s["exp(coef)"]), lo=float(s["exp(coef) lower 95%"]), hi=float(s["exp(coef) upper 95%"]), p=float(s["p"]), n=len(d), events=int(d[ev].sum()), note="penalizer0.05")
        except Exception as e2:
            return dict(hr=np.nan, lo=np.nan, hi=np.nan, p=np.nan, n=len(d), events=int(d[ev].sum()), note="fail:" + str(e2)[:40])


# ------------------------------------------------------------------------------------------------------------------ risk sets
def fixed_window(F, lo, hi):
    """Fixed-window outcome with complete follow-up: at risk = still ON at lo AND followed to hi. y=1 if turn-off in (lo, hi]."""
    on = F.off_h.isna() | (F.off_h > lo)
    obs = F.fu_h >= hi
    S = F[on & obs].copy()
    S["y"] = ((S.off_h > lo) & (S.off_h <= hi)).astype(int)
    return S


def landmark_tte(F, lo, cap=CAP_H):
    """Time-to-event after landmark lo: at risk = still ON at lo and followed beyond lo. Duration measured from lo, administratively censored at cap hours from T0."""
    on = F.off_h.isna() | (F.off_h > lo)
    S = F[on & (F.fu_h > lo)].copy()
    t_end = np.where(S.event == 1, S.off_h, S.fu_h)
    cens_cap = t_end > cap
    t_end = np.minimum(t_end, cap)
    ev = ((S.event == 1) & (~cens_cap)).astype(int)
    S["dur"] = t_end - lo
    S["ev"] = ev
    S = S[S.dur > 0]
    return S


# ------------------------------------------------------------------------------------------------------------------ misc stats
def wilson(k, n, z=1.96):
    if n == 0:
        return (np.nan, np.nan)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def perm_chi2(cat, y, n_perm=5000, seed=7):
    """Permutation chi-square p for a categorical feature vs a binary outcome."""
    cat = pd.Series(cat).astype(str).values
    y = np.asarray(y, dtype=int)
    levels, inv = np.unique(cat, return_inverse=True)
    def stat(yv):
        obs = np.zeros((len(levels), 2))
        np.add.at(obs, (inv, yv), 1)
        row = obs.sum(1, keepdims=True)
        col = obs.sum(0, keepdims=True)
        exp = row * col / obs.sum()
        with np.errstate(divide="ignore", invalid="ignore"):
            t = np.where(exp > 0, (obs - exp) ** 2 / exp, 0).sum()
        return t
    t0 = stat(y)
    rng = np.random.default_rng(seed)
    cnt = 0
    yy = y.copy()
    for _ in range(n_perm):
        rng.shuffle(yy)
        if stat(yy) >= t0 - 1e-12:
            cnt += 1
    return t0, (cnt + 1) / (n_perm + 1), len(levels)


def bh(pvals):
    p = np.asarray(pvals, dtype=float)
    q = np.full_like(p, np.nan)
    ok = ~np.isnan(p)
    if ok.sum() == 0:
        return q
    pv = p[ok]
    order = np.argsort(pv)
    ranked = pv[order] * len(pv) / (np.arange(len(pv)) + 1)
    ranked = np.minimum.accumulate(ranked[::-1])[::-1]
    out = np.empty_like(pv)
    out[order] = np.minimum(ranked, 1.0)
    q[ok] = out
    return q


class Ledger:
    def __init__(self):
        self.rows = []
        self.n = 0

    def add(self, **kw):
        self.n += 1
        r = {c: np.nan for c in LEDGER_COLS}
        r.update(kw)
        r["test_id"] = kw.get("test_id") or f"T{self.n:04d}"
        self.rows.append(r)

    def df(self):
        return pd.DataFrame(self.rows, columns=LEDGER_COLS)

    def finalize(self, path, qfamily=True):
        d = self.df()
        if qfamily:
            d["q_bh"] = np.nan
            for fam, g in d.groupby("family"):
                d.loc[g.index, "q_bh"] = bh(g.p.values)
        d.to_csv(path, index=False, encoding="utf-8")
        return d
