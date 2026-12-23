"""Shared helpers for module renewal_tenure (iOS renewers vs voluntary lapsers at the period boundary).
Run every script as:  python -X utf8 -I code/<script>.py   (cwd irrelevant; paths are absolute).
"""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys, math, json
from pathlib import Path
import numpy as np
import pandas as pd

PKG = paths.WORK
sys.path.insert(0, str(PKG))
import featurekit as fk  # noqa: E402

MOD = PKG / "out" / "renewal_tenure"
TAB = MOD / "tables"
LEDGER_PARTS = MOD / "ledger_parts"
TAB.mkdir(parents=True, exist_ok=True)
LEDGER_PARTS.mkdir(parents=True, exist_ok=True)

W0 = fk.WEBHOOK_START            # 2026-08-25 05:43:00
CEN = fk.DB_END                  # 2026-10-05 17:50:40
GA_START = fk.GA_START           # 2026-08-21
GA_END = fk.GA_END               # 2026-10-20 (exclusive)
SPLIT = pd.Timestamp("2026-09-15")
GUARD_LO = pd.Timedelta(hours=12)
GUARD_HI = pd.Timedelta(minutes=10)
SEED = 20261020

LEDGER_COLS = ["test_id", "family", "population", "feature", "window", "n_case", "n_control", "case_value", "control_value", "effect", "ci_lo", "ci_hi", "p",
               "q_bh", "direction", "primary", "note"]


class Ledger:
    def __init__(self, name):
        self.name = name
        self.rows = []

    def add(self, test_id, family, population, feature, window, n_case, n_control, case_value, control_value, effect, ci_lo, ci_hi, p, direction="", primary=0, note=""):
        self.rows.append(dict(test_id=test_id, family=family, population=population, feature=feature, window=window, n_case=n_case, n_control=n_control,
                              case_value=case_value, control_value=control_value, effect=effect, ci_lo=ci_lo, ci_hi=ci_hi, p=p, q_bh=np.nan, direction=direction,
                              primary=int(primary), note=note))

    def save(self):
        df = pd.DataFrame(self.rows, columns=LEDGER_COLS)
        df.to_csv(LEDGER_PARTS / f"{self.name}.csv", index=False, encoding="utf-8")
        return df


def rnd(x, k=4):
    try:
        if x is None or (isinstance(x, float) and math.isnan(x)):
            return np.nan
        return round(float(x), k)
    except Exception:
        return x


# ------------------------------------------------------------------ time helpers
def to_ts(s):
    return pd.to_datetime(s, format="ISO8601", errors="coerce")


def ms(s):
    return pd.to_datetime(pd.to_numeric(s, errors="coerce"), unit="ms", errors="coerce")


# ------------------------------------------------------------------ stats helpers
def wilson(k, n, z=1.96):
    return fk.wilson(k, n, z)


def risk_diff_newcombe(k1, n1, k0, n0):
    """Newcombe hybrid score CI for p1 - p0 (Wilson-based)."""
    l1, u1 = wilson(k1, n1)
    l0, u0 = wilson(k0, n0)
    p1, p0 = k1 / n1, k0 / n0
    d = p1 - p0
    lo = d - math.sqrt((p1 - l1) ** 2 + (u0 - p0) ** 2)
    hi = d + math.sqrt((u1 - p1) ** 2 + (p0 - l0) ** 2)
    return d, lo, hi


def risk_ratio_ci(k1, n1, k0, n0):
    if min(k1, k0) == 0:
        return (np.nan, np.nan, np.nan)
    rr = (k1 / n1) / (k0 / n0)
    se = math.sqrt(1 / k1 - 1 / n1 + 1 / k0 - 1 / n0)
    return rr, math.exp(math.log(rr) - 1.96 * se), math.exp(math.log(rr) + 1.96 * se)


def fisher_p(k1, n1, k0, n0):
    from scipy import stats
    return stats.fisher_exact([[k1, n1 - k1], [k0, n0 - k0]])[1]


def logit_cluster(df, y, xcols, cluster, strata=None, add_const=True):
    """Logit with cluster-robust SE. strata: list of columns turned into dummies (fixed effects). Returns (params DataFrame) with OR, lo, hi, p, n, n_events."""
    import statsmodels.api as sm
    d = df.copy()
    X = d[xcols].astype(float).copy()
    if strata:
        for s in strata:
            dm = pd.get_dummies(d[s].astype(str), prefix=f"st_{s}", drop_first=True, dtype=float)
            X = pd.concat([X, dm], axis=1)
    if add_const:
        X = sm.add_constant(X, has_constant="add")
    keep = X.notna().all(axis=1) & d[y].notna()
    X, yy, g = X[keep], d.loc[keep, y].astype(float), pd.factorize(d.loc[keep, cluster])[0]
    # drop constant columns (except const)
    cols = [c for c in X.columns if c == "const" or X[c].nunique() > 1]
    X = X[cols]
    try:
        m = sm.Logit(yy, X).fit(disp=0, cov_type="cluster", cov_kwds={"groups": g}, maxiter=200)
    except Exception:
        # separation / singular: fall back to ridge-stabilised GLM
        m = sm.GLM(yy, X, family=sm.families.Binomial()).fit(cov_type="cluster", cov_kwds={"groups": g}, maxiter=200)
    ci = m.conf_int()
    out = pd.DataFrame({"term": X.columns, "coef": m.params.values, "se": m.bse.values, "OR": np.exp(m.params.values), "lo": np.exp(ci[0].values), "hi": np.exp(ci[1].values), "p": m.pvalues.values})
    out["n"] = int(len(yy))
    out["n_events"] = int(yy.sum())
    return out


def zwithin(df, col, strata):
    """z-score a column within strata (population SD). Constant strata -> 0."""
    def f(s):
        sd = s.std(ddof=0)
        return (s - s.mean()) / sd if sd and sd == sd and sd > 0 else s * 0
    return df.groupby(strata)[col].transform(f)


def strat_perm_p(y, x, strata, n_perm=5000, seed=SEED):
    """Two-sided permutation p for T = sum_{y=1} x (x already centred within strata), shuffling y within strata."""
    rng = np.random.default_rng(seed)
    y = np.asarray(y, dtype=int)
    x = np.asarray(x, dtype=float)
    st = pd.factorize(pd.Series(strata).astype(str))[0]
    idx = [np.where(st == s)[0] for s in np.unique(st)]
    obs = float((y * x).sum())
    cnt = 0
    for _ in range(n_perm):
        t = 0.0
        for ii in idx:
            yy = y[ii]
            if yy.sum() == 0 or yy.sum() == len(yy):
                t += (yy * x[ii]).sum()
            else:
                t += (rng.permutation(yy) * x[ii]).sum()
        if abs(t) >= abs(obs) - 1e-12:
            cnt += 1
    return (cnt + 1) / (n_perm + 1)


def stratified_feature_test(d, y, feat, strata, cluster, n_perm=5000, seed=SEED):
    """OR per 1 SD of `feat` (z-scored within strata), logit with stratum dummies + cluster-robust SE, permutation p within strata, raw means by group."""
    d = d.dropna(subset=[feat]).copy()
    d["_z"] = zwithin(d, feat, strata)
    n1, n0 = int((d[y] == 1).sum()), int((d[y] == 0).sum())
    res = dict(n_case=n1, n_control=n0, case_mean=float(d.loc[d[y] == 1, feat].mean()) if n1 else np.nan, control_mean=float(d.loc[d[y] == 0, feat].mean()) if n0 else np.nan,
               case_median=float(d.loc[d[y] == 1, feat].median()) if n1 else np.nan, control_median=float(d.loc[d[y] == 0, feat].median()) if n0 else np.nan)
    if n1 < 3 or n0 < 3 or d["_z"].nunique() < 2:
        res.update(OR=np.nan, lo=np.nan, hi=np.nan, p=np.nan, p_perm=np.nan)
        return res
    try:
        lo = logit_cluster(d, y, ["_z"], cluster=cluster, strata=strata if isinstance(strata, list) else [strata])
        r = lo[lo.term == "_z"].iloc[0]
        res.update(OR=float(r.OR), lo=float(r.lo), hi=float(r.hi), p=float(r.p))
    except Exception as ex:  # pragma: no cover
        res.update(OR=np.nan, lo=np.nan, hi=np.nan, p=np.nan, err=str(ex))
    stratkey = d[strata].astype(str).agg("|".join, axis=1) if isinstance(strata, list) else d[strata]
    res["p_perm"] = float(strat_perm_p(d[y].values, d["_z"].values, stratkey.values, n_perm=n_perm, seed=seed))
    return res


def mh_binary(d, exposure, outcome, strata_cols):
    """Mantel-Haenszel OR + CI + p for binary exposure/outcome using featurekit; returns (OR, lo, hi, p, n)."""
    d = d.copy()
    d["_s"] = d[strata_cols].astype(str).agg("|".join, axis=1) if isinstance(strata_cols, list) else d[strata_cols].astype(str)
    orr, lo, hi, p = fk.mh_odds_ratio(d, exposure, outcome, "_s")
    return orr, lo, hi, p


def fmt_ci(lo, hi, k=2):
    return f"[{rnd(lo, k)}, {rnd(hi, k)}]"
