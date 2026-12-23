"""stats_lib.py - matched risk-set analysis helpers for module content_features (imported by 02_tests.py / 03_*.py)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys, math, warnings
import featurekit as fk
import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")


def _tf(s, transform):
    s = pd.to_numeric(s, errors="coerce")
    if transform == "log1p":
        return np.log1p(s.clip(lower=0))
    return s


def keep_valid_strata(d):
    """strata with >=1 case row and >=1 control row"""
    g = d.groupby("case_id").role.agg(lambda r: ((r == "case").sum() >= 1) and ((r == "control").sum() >= 1))
    return d[d.case_id.isin(g[g].index)]


def analyse(df, feat, kind="num", transform="raw", adjust=None, seed=1, n_perm=5000, perm=True):
    """Matched analysis of one feature. kind: 'num' (clogit OR per 1 SD of transformed feature) or 'bin' (MH OR; clogit when adjusting).
    adjust: list of covariate names (numeric columns; z-scored unless in df-level binary list passed as ('bin', col)).
    Returns dict with keys n_case, n_control, case_value, control_value, effect, lo, hi, p, p_perm, p_wilcoxon, mean_diff, n_inform, note."""
    adjust = adjust or []
    cols = ["case_id", "role", feat] + [c for c in adjust if c not in ("case_id", "role", feat)]
    d = df[cols].copy()
    d = d.dropna(subset=[feat] + adjust)
    d = keep_valid_strata(d)
    res = dict(n_case=0, n_control=0, case_value=np.nan, control_value=np.nan, effect=np.nan, lo=np.nan, hi=np.nan, p=np.nan, p_perm=np.nan, p_wilcoxon=np.nan,
               mean_diff=np.nan, n_inform=np.nan, note="")
    if d.empty or d.role.eq("case").sum() < 3:
        res["note"] = "too few strata"
        res["n_case"] = int(d.role.eq("case").sum()) if not d.empty else 0
        return res
    res["n_case"] = int(d.role.eq("case").sum())
    res["n_control"] = int(d.role.eq("control").sum())
    raw = pd.to_numeric(d[feat], errors="coerce")
    # case value and mean of control means (raw scale)
    cm = raw[d.role == "case"].mean()
    ctl_means = raw[d.role == "control"].groupby(d.case_id[d.role == "control"]).mean()
    res["case_value"] = float(cm)
    res["control_value"] = float(ctl_means.mean())
    x = _tf(raw, transform)
    d = d.assign(_x=x.values)
    if kind == "num":
        sd = d._x.std(ddof=0)
        if not sd or sd != sd:
            res["note"] = "zero variance"
            return res
        d["_z"] = (d._x - d._x.mean()) / sd
        feats = ["_z"]
        for c in adjust:
            s = pd.to_numeric(d[c], errors="coerce")
            if set(s.dropna().unique()) <= {0.0, 1.0}:
                d["_a_" + c] = s
            else:
                sdc = s.std(ddof=0)
                d["_a_" + c] = (s - s.mean()) / sdc if sdc and sdc == sdc else s * 0
            feats.append("_a_" + c)
        try:
            cl = fk.cond_logit(d.rename(columns={"role": "role"}), feats)
            r0 = cl.iloc[0]
            res.update(effect=float(r0.OR), lo=float(r0.lo), hi=float(r0.hi), p=float(r0.p))
        except Exception as e:  # singular etc.
            res["note"] += f"clogit failed: {type(e).__name__}; "
        if perm and not adjust:
            pc = paired_light(d.assign(_v=d._x), "_v", n_perm=n_perm, seed=seed)
            res["p_perm"] = pc.get("p_perm_signflip", np.nan)
            res["p_wilcoxon"] = pc.get("p_wilcoxon", np.nan)
            res["mean_diff"] = pc.get("mean_diff", np.nan)
            res["note"] += f"frac_case_higher={pc.get('frac_case_higher', np.nan):.2f}; frac_equal={pc.get('frac_equal', np.nan):.2f}; "
    else:  # binary
        d["_e"] = (raw.values > 0).astype(int)
        d["_y"] = (d.role == "case").astype(int)
        # informative (discordant) strata: exposure varies inside the stratum
        inf = d.groupby("case_id")._e.agg(lambda s: s.nunique() > 1).sum()
        res["n_inform"] = int(inf)
        if not adjust:
            try:
                o, lo, hi, p = fk.mh_odds_ratio(d, "_e", "_y", "case_id")
                res.update(effect=float(o), lo=float(lo), hi=float(hi), p=float(p))
            except Exception as e:
                res["note"] += f"mh failed: {type(e).__name__}; "
            if res["effect"] != res["effect"] or res["effect"] in (0.0, float("inf")):
                try:
                    cl = fk.cond_logit(d.assign(_ef=d._e.astype(float)), ["_ef"])
                    r0 = cl.iloc[0]
                    res.update(effect=float(r0.OR), lo=float(r0.lo), hi=float(r0.hi), p=float(r0.p))
                    res["note"] += "MH undefined; clogit used; "
                except Exception as e:
                    res["note"] += f"clogit failed: {type(e).__name__}; "
        else:
            d["_ef"] = d._e.astype(float)
            feats = ["_ef"]
            for c in adjust:
                s = pd.to_numeric(d[c], errors="coerce")
                if set(s.dropna().unique()) <= {0.0, 1.0}:
                    d["_a_" + c] = s
                else:
                    sdc = s.std(ddof=0)
                    d["_a_" + c] = (s - s.mean()) / sdc if sdc and sdc == sdc else s * 0
                feats.append("_a_" + c)
            try:
                cl = fk.cond_logit(d, feats)
                r0 = cl.iloc[0]
                res.update(effect=float(r0.OR), lo=float(r0.lo), hi=float(r0.hi), p=float(r0.p))
            except Exception as e:
                res["note"] += f"clogit failed: {type(e).__name__}; "
    return res


LEDGER_COLS = ["test_id", "family", "population", "feature", "window", "n_case", "n_control", "case_value", "control_value", "effect", "ci_lo", "ci_hi", "p", "q_bh",
               "direction", "primary", "note"]


def direction_of(res, kind):
    e = res["effect"]
    if e != e:
        return "na"
    if abs(math.log(e)) < 1e-9:
        return "none"
    return "case_higher" if e > 1 else "case_lower"


def paired_light(df, value, n_perm=5000, seed=1, chunk=250):
    """Memory-light version of featurekit.paired_case_vs_controls (same statistics; chunked sign-flip permutation)."""
    from scipy import stats
    rows = []
    for _, g in df.groupby("case_id"):
        c = g[g.role == "case"][value]
        k = g[g.role == "control"][value]
        if len(c) == 0 or len(k) == 0 or c.isna().all() or k.isna().all():
            continue
        rows.append((float(c.iloc[0]), float(k.mean())))
    if not rows:
        return dict(n_strata=0)
    a = np.array(rows)
    diff = a[:, 0] - a[:, 1]
    nz = diff[diff != 0]
    try:
        pw = stats.wilcoxon(nz).pvalue if len(nz) >= 5 else np.nan
    except Exception:
        pw = np.nan
    rng = np.random.default_rng(seed)
    obs = diff.mean()
    ge = 0
    done = 0
    while done < n_perm:
        m = min(chunk, n_perm - done)
        signs = rng.integers(0, 2, size=(m, len(diff)), dtype=np.int8) * 2 - 1
        perm = (signs * diff).mean(axis=1)
        ge += int(np.sum(np.abs(perm) >= abs(obs) - 1e-15))
        done += m
    pp = (ge + 1) / (n_perm + 1)
    return dict(n_strata=len(diff), mean_case=float(a[:, 0].mean()), mean_ctrl=float(a[:, 1].mean()), mean_diff=float(obs), median_diff=float(np.median(diff)),
                p_wilcoxon=float(pw) if pw == pw else np.nan, p_perm_signflip=float(pp), frac_case_higher=float((diff > 0).mean()), frac_equal=float((diff == 0).mean()))


def analyse_retry(*a, tries=6, **kw):
    import time
    last = None
    for i in range(tries):
        try:
            return analyse(*a, **kw)
        except MemoryError as e:
            last = e
            time.sleep(5 * (i + 1))
    raise last
