"""common.py - shared helpers for module moment_map (iOS cancel timing, AA, 20/10/2026).
Run scripts with:  python -X utf8 -I <script>.py   (the scripts add BASE and CODE to sys.path themselves).
All times are UTC naive unless stated.
"""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys
BASE = str(paths.WORK)
CODE = str(Path(__file__).resolve().parent)
for _p in (BASE, CODE):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import math
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
import featurekit as fk

OUT = Path(BASE) / "out" / "moment_map"
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "ledger_parts").mkdir(exist_ok=True)
W0 = fk.WEBHOOK_START
CEN = fk.DB_END
SEED = 20261020
H = 3600.0

PHASE_OF = {"A": "early", "B": "mid", "C": "last48"}
LABELS = ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4", "B5", "B6", "B7", "C1", "C2", "C3"]
LAB_IDX = {l: i for i, l in enumerate(LABELS)}
LAB_DESC = {
    "A1": "0-5 min", "A2": "5-60 min", "A3": "1-6 h", "A4": "6-24 h",
    "B1": "1-3 d", "B2": "3-7 d", "B3": "7-14 d (yearly 7-30 d)", "B4": "14-21 d (yearly 30-90 d)", "B5": "21 d-(P-48 h) (yearly 90-180 d)",
    "B6": "yearly 180-330 d", "B7": "yearly 330 d-(P-48 h)", "C1": "48-24 h before expiry", "C2": "24-8 h before expiry", "C3": "last 8 h before expiry",
}


def plan_family(plan: str) -> str:
    return "long" if plan in ("yearly", "yearly_offer") else "short"


def bins_for(plan: str, P_h: float):
    """List of (label, lo_h, hi_h) for a period of length P_h hours (hours since period start)."""
    last = P_h - 48.0
    out = [("A1", 0.0, 1 / 12), ("A2", 1 / 12, 1.0), ("A3", 1.0, 6.0), ("A4", 6.0, 24.0)]
    if plan_family(plan) == "long":
        edges = [24.0, 72.0, 168.0, 720.0, 2160.0, 4320.0, 7920.0]
        labs = ["B1", "B2", "B3", "B4", "B5", "B6", "B7"]
    else:
        edges = [24.0, 72.0, 168.0, 336.0, 504.0]
        labs = ["B1", "B2", "B3", "B4", "B5"]
    for k, lab in enumerate(labs):
        lo = edges[k]
        hi = edges[k + 1] if k + 1 < len(edges) else last
        hi = min(hi, last)
        if lo < hi:
            out.append((lab, lo, hi))
    out += [("C1", last, P_h - 24.0), ("C2", P_h - 24.0, P_h - 8.0), ("C3", P_h - 8.0, P_h)]
    return out


def bin_matrix(df: pd.DataFrame):
    """LO, HI arrays (n x 14) for each period row (nan where the bin does not exist)."""
    n = len(df)
    LO = np.full((n, len(LABELS)), np.nan)
    HI = np.full((n, len(LABELS)), np.nan)
    for i, (plan, P) in enumerate(zip(df["plan"].values, df["P_h"].values)):
        for lab, lo, hi in bins_for(plan, P):
            LO[i, LAB_IDX[lab]] = lo
            HI[i, LAB_IDX[lab]] = hi
    return LO, HI


def exposure_events(df: pd.DataFrame, entry=None, exit_=None, event=None):
    """Exposure (hours) X and event indicator D per period x bin. df needs columns plan,P_h,entry_h,exit_h,event,elapsed_h."""
    entry = df["entry_h"].values if entry is None else entry
    exit_ = df["exit_h"].values if exit_ is None else exit_
    event = df["event"].values if event is None else event
    LO, HI = bin_matrix(df)
    lo = np.maximum(LO, entry[:, None])
    hi = np.minimum(HI, exit_[:, None])
    X = np.where(np.isnan(LO), 0.0, np.clip(hi - lo, 0, None))
    el = df["elapsed_h"].values
    D = np.zeros_like(X)
    ev = event.astype(bool)
    for i in np.where(ev)[0]:
        e = el[i]
        for k in range(len(LABELS)):
            if np.isnan(LO[i, k]):
                continue
            last_bin = (LABELS[k] == "C3")
            if LO[i, k] <= e < HI[i, k] or (last_bin and LO[i, k] <= e <= HI[i, k] + 1e-9):
                D[i, k] = 1
                break
    return X, D, LO, HI


# ----------------------------------------------------------------------------- statistics
def garwood(d: int, E: float, alpha=0.05):
    """Exact Poisson CI of a rate d/E."""
    lo = 0.0 if d == 0 else stats.chi2.ppf(alpha / 2, 2 * d) / 2 / E
    hi = stats.chi2.ppf(1 - alpha / 2, 2 * (d + 1)) / 2 / E
    return lo, hi


def clopper(k: int, n: int, alpha=0.05):
    if n == 0:
        return (np.nan, np.nan)
    lo = 0.0 if k == 0 else stats.beta.ppf(alpha / 2, k, n - k + 1)
    hi = 1.0 if k == n else stats.beta.ppf(1 - alpha / 2, k + 1, n - k)
    return lo, hi


def wilson_ci(k, n):
    return fk.wilson(k, n)


def binom_two_sided(k: int, n: int, p0: float):
    if n == 0:
        return np.nan
    return float(stats.binomtest(int(k), int(n), float(min(max(p0, 1e-12), 1 - 1e-12))).pvalue)


def km_delayed(entry, exit_, event):
    """Kaplan-Meier with delayed entry. Returns table t,n,d,S,V (Greenwood)."""
    entry = np.asarray(entry, float)
    exit_ = np.asarray(exit_, float)
    event = np.asarray(event, int)
    ets = np.unique(exit_[event == 1])
    S, V, rows = 1.0, 0.0, []
    for t in ets:
        n = int(np.sum((entry < t) & (exit_ >= t)))
        d = int(np.sum((exit_ == t) & (event == 1)))
        if n > 0:
            S *= (1 - d / n)
            V += d / (n * (n - d)) if n > d else np.inf
        rows.append((t, n, d, S, V))
    return pd.DataFrame(rows, columns=["t", "n", "d", "S", "V"])


def km_cuminc_at(tab: pd.DataFrame, entry, exit_, t):
    """Cumulative incidence F(t)=1-S(t) with log-log Greenwood CI; also n at risk at t and events up to t."""
    entry = np.asarray(entry, float)
    exit_ = np.asarray(exit_, float)
    sub = tab[tab.t <= t]
    nrisk = int(np.sum((entry < t) & (exit_ >= t)))
    nent = int(np.sum(entry < t))
    if len(sub) == 0:
        F, lo, hi, nev = 0.0, 0.0, (1 - 0.025 ** (1 / max(nrisk, 1)) if nrisk > 0 else np.nan), 0
        return dict(F=F, lo=lo, hi=hi, n_risk=nrisk, n_entered=nent, n_events=nev)
    S, V = float(sub.S.iloc[-1]), float(sub.V.iloc[-1])
    nev = int(sub.d.sum())
    if 0 < S < 1 and np.isfinite(V):
        se = math.sqrt(V) / abs(math.log(S))
        slo, shi = S ** math.exp(1.96 * se), S ** math.exp(-1.96 * se)
    else:
        slo, shi = (0.0 if S == 0 else S), (S if S > 0 else 0.0)
    return dict(F=1 - S, lo=1 - shi, hi=1 - slo, n_risk=nrisk, n_entered=nent, n_events=nev)


def tvd(o, e):
    o = np.asarray(o, float)
    e = np.asarray(e, float)
    return 0.5 * np.abs(o / o.sum() - e / e.sum()).sum()


def sig(p):
    return "" if p != p else ("***" if p < .001 else "**" if p < .01 else "*" if p < .05 else "")


# ----------------------------------------------------------------------------- ledger
LEDGER_COLS = ["test_id", "family", "population", "feature", "window", "n_case", "n_control", "case_value", "control_value", "effect", "ci_lo", "ci_hi", "p", "q_bh",
               "direction", "primary", "note"]


class Ledger:
    """Collects test rows of one script; save() writes ledger_parts/<name>.csv (BH is applied later in assemble.py within family)."""

    def __init__(self, name):
        self.name = name
        self.rows = []

    def add(self, family, population, feature, window, n_case, n_control, case_value, control_value, effect, ci_lo, ci_hi, p, direction="", primary=0, note=""):
        tid = f"{self.name}-{len(self.rows) + 1:03d}"
        self.rows.append(dict(test_id=tid, family=family, population=population, feature=feature, window=window, n_case=n_case, n_control=n_control,
                              case_value=case_value, control_value=control_value, effect=effect, ci_lo=ci_lo, ci_hi=ci_hi, p=p, q_bh=np.nan, direction=direction,
                              primary=int(primary), note=note))
        return tid

    def save(self):
        df = pd.DataFrame(self.rows, columns=LEDGER_COLS)
        df.to_csv(OUT / "ledger_parts" / f"{self.name}.csv", index=False)
        return df


def fmt(x, nd=3):
    if x is None or (isinstance(x, float) and x != x):
        return "nan"
    return f"{x:.{nd}f}"


# ----------------------------------------------------------------------------- data access
def load_clean(at_risk_only=True) -> pd.DataFrame:
    d = pd.read_csv(OUT / "periods_clean.csv", parse_dates=["pd", "exp", "opd", "event_time", "off_time", "reenable_time", "refund_time"])
    d["event"] = d["event"].astype(bool)
    if at_risk_only:
        d = d[d.at_risk].copy()
    return d.reset_index(drop=True)


def nonevent_exit_h(d: pd.DataFrame) -> np.ndarray:
    """End of follow-up (hours since pd) ignoring the event: period end, censor time, refund."""
    ex = np.minimum(d["P_h"].values, (CEN - d["pd"]).dt.total_seconds().values / H)
    rf = (d["refund_time"] - d["pd"]).dt.total_seconds().values / H
    ex = np.where(np.isnan(rf), ex, np.minimum(ex, rf))
    return ex


def clip_windows(d: pd.DataFrame, windows):
    """Re-define entry/exit/event inside absolute windows [(T0,T1),...] (stacked). Each period appears once per window with exposure."""
    out = []
    pdv = d["pd"]
    ex0 = nonevent_exit_h(d)
    for T0, T1 in windows:
        T0, T1 = pd.Timestamp(T0), pd.Timestamp(T1)
        e_in = np.maximum(d["entry_h"].values, (T0 - pdv).dt.total_seconds().values / H)
        ev_t = d["event_time"]
        ev_in = d["event"].values & (ev_t >= T0).values & (ev_t < T1).values
        ev_before = d["event"].values & (ev_t < T0).values
        t1_h = (T1 - pdv).dt.total_seconds().values / H
        exit_ = np.where(ev_in, d["elapsed_h"].values, np.where(d["event"].values, np.minimum(d["P_h"].values, t1_h), np.minimum(ex0, t1_h)))
        # events before the window: not at risk inside it
        exit_ = np.where(ev_before, e_in, exit_)
        dd = d.copy()
        dd["entry_h"], dd["exit_h"], dd["event"] = e_in, exit_, ev_in
        dd = dd[dd["exit_h"] > dd["entry_h"]]
        out.append(dd)
    return pd.concat(out, ignore_index=True)


def cluster_boot_indices(clusters: np.ndarray, n_boot: int, seed=SEED):
    """Yield arrays of cluster draws (indices into the unique cluster list)."""
    rng = np.random.default_rng(seed)
    uc = np.unique(clusters)
    for _ in range(n_boot):
        yield rng.integers(0, len(uc), len(uc))
