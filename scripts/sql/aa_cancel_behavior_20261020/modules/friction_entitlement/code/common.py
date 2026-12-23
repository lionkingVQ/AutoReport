"""common.py — shared helpers for module friction_entitlement (AA iOS cancel-behaviour study).
Import with:  thêm thư mục gốc nghiên cứu và thư mục code của mô-đun vào sys.path
Run python as:  python -X utf8 -I script.py
"""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import math
import sys
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = paths.WORK
sys.path.insert(0, str(ROOT))
import featurekit as fk  # noqa: E402

MOD = ROOT / "out" / "friction_entitlement"
TMP = MOD / "tmp"
TAB = MOD / "tables"
for _d in (TMP, TAB):
    _d.mkdir(parents=True, exist_ok=True)

GA_START = fk.GA_START
GA_END = fk.GA_END
DB_END = fk.DB_END
BUFFER_H = 10 / 60.0   # 10-minute buffer after period start (purchase flow)

LOCK_SOURCES = ("premium_pic", "premium_palette", "premium_collection", "blank_canvas", "color_peek", "demo_brush")
UNPROMPTED_SOURCES = ("app_launch", "app_bar", "home_banner", "after_fm_session", "remove_ads", "intro_floating_button", "intro_offer_paywall", "intro_offer", "onboarding")
SETTINGS_EVENTS = ("setting_scr_view", "setting_exit_click", "setting_display_scr_view", "setting_display_click", "setting_language_click", "setting_language_scr_view",
                   "setting_logout_click", "setting_delete_click", "setting_delete_delete2_click", "setting_term_click", "setting_feedback_click", "setting_privacy_click",
                   "setting_rate_click", "profile_setting_click")
SETTINGS_SCREENS = ("setting", "settingDisplay", "settingAudio", "settingLanguage", "settingMusicCredits", "settingPrivacyModeration", "settingEditName", "subscriptionManager")


def q_in(vals):
    return "(" + ",".join("'" + v + "'" for v in vals) + ")"


# ---------------------------------------------------------------------------------------------------------- exact conditional OR (binary exposure, 1:k matched sets)
def _pb_dist(probs):
    dist = np.array([1.0])
    for p in probs:
        dist = np.convolve(dist, np.array([1.0 - p, p]))
    return dist


def exact_cond_or(df, x, strata="case_id", role="role", alpha=0.05):
    """Exact conditional odds ratio for a binary exposure x in matched sets (1 case + k controls per stratum).
    Conditional on stratum margins the number of exposed cases T is Poisson-binomial with p_s(psi)=psi*m/(psi*m+n-m).
    Returns dict(or, lo, hi, p, n_strata, n_inform, case_share, ctrl_share, n_case, n_ctrl, t_obs)."""
    S = []
    t_obs = 0
    case_x, ctrl_share, n_ctrl = [], [], 0
    for cid, g in df.groupby(strata):
        cs = g[g[role] == "case"]
        ct = g[g[role] == "control"]
        if len(cs) != 1 or len(ct) == 0:
            continue
        xs = g[x].astype(float).values
        n = len(xs)
        m = int(xs.sum())
        cx = int(cs[x].iloc[0])
        case_x.append(cx)
        ctrl_share.append(float(ct[x].astype(float).mean()))
        n_ctrl += len(ct)
        if 0 < m < n:
            S.append((n, m))
            t_obs += cx
    res = dict(n_strata=len(case_x), n_case=len(case_x), n_ctrl=n_ctrl, case_share=float(np.mean(case_x)) if case_x else np.nan,
               ctrl_share=float(np.mean(ctrl_share)) if ctrl_share else np.nan, n_inform=len(S), t_obs=t_obs,
               **{"or": np.nan, "lo": np.nan, "hi": np.nan, "p": np.nan})
    if not S:
        return res
    nm = np.array(S, dtype=float)

    def probs(psi):
        return psi * nm[:, 1] / (psi * nm[:, 1] + nm[:, 0] - nm[:, 1])

    def tail_ge(psi, t):
        d = _pb_dist(probs(psi))
        return float(d[int(t):].sum()) if t <= len(d) - 1 else 0.0

    def tail_le(psi, t):
        d = _pb_dist(probs(psi))
        return float(d[: int(t) + 1].sum())

    K = len(S)
    # exact two-sided p under psi = 1
    p_ge = tail_ge(1.0, t_obs)
    p_le = tail_le(1.0, t_obs)
    res["p"] = float(min(1.0, 2.0 * min(p_ge, p_le)))

    def bisect(fn, target, increasing):
        lo_, hi_ = -9.0, 9.0   # log psi
        for _ in range(60):
            mid = (lo_ + hi_) / 2
            v = fn(math.exp(mid))
            if (v < target) == increasing:
                lo_ = mid
            else:
                hi_ = mid
        return math.exp((lo_ + hi_) / 2)

    # conditional MLE: E[T|psi] = t_obs
    if t_obs == 0:
        res["or"] = 0.0
    elif t_obs == K:
        res["or"] = np.inf
    else:
        res["or"] = bisect(lambda ps: float(probs(ps).sum()), t_obs, True)
    # CI by inversion
    if t_obs <= 0:
        res["lo"] = 0.0
    else:
        res["lo"] = bisect(lambda ps: tail_ge(ps, t_obs), alpha / 2, True)   # P(T>=t) increases with psi
    if t_obs >= K:
        res["hi"] = np.inf
    else:
        res["hi"] = bisect(lambda ps: tail_le(ps, t_obs), alpha / 2, False)   # P(T<=t) decreases with psi
    return res


def cond_logit_adj(df, x, covs, strata="case_id", role="role"):
    """Conditional logit with exposure x and covariates (list of columns); returns OR, lo, hi, p for x (NaN if not estimable)."""
    from statsmodels.discrete.conditional_models import ConditionalLogit
    d = df.dropna(subset=[x] + covs).copy()
    d["y"] = (d[role] == "case").astype(int)
    ok = d.groupby(strata).y.agg(["sum", "count"])
    keep = ok[(ok["sum"] == 1) & (ok["count"] >= 2)].index
    d = d[d[strata].isin(keep)]
    if d[x].nunique() < 2 or len(keep) < 10:
        return dict(or_adj=np.nan, lo_adj=np.nan, hi_adj=np.nan, p_adj=np.nan)
    try:
        X = d[[x] + covs].astype(float).values
        m = ConditionalLogit(d.y.values, X, groups=d[strata].values).fit(disp=False)
        ci = m.conf_int()
        return dict(or_adj=float(np.exp(m.params[0])), lo_adj=float(np.exp(ci[0, 0])), hi_adj=float(np.exp(ci[0, 1])), p_adj=float(m.pvalues[0]))
    except Exception:
        return dict(or_adj=np.nan, lo_adj=np.nan, hi_adj=np.nan, p_adj=np.nan)


def mh_or(df, x, strata="case_id", role="role"):
    d = df.copy()
    d["_e"] = d[x].astype(int)
    d["_o"] = (d[role] == "case").astype(int)
    try:
        return fk.mh_odds_ratio(d, "_e", "_o", strata)
    except Exception:
        return (np.nan,) * 4


# ---------------------------------------------------------------------------------------------------------- ledger
class Ledger:
    COLS = ["test_id", "family", "population", "feature", "window", "n_case", "n_control", "case_value", "control_value", "effect", "ci_lo", "ci_hi", "p", "q_bh", "direction", "primary", "note"]

    def __init__(self, path):
        self.path = Path(path)
        self.rows = []
        self.counter = 0

    def add(self, family, population, feature, window, n_case, n_control, case_value, control_value, effect, ci_lo, ci_hi, p, direction, primary=0, note="", tid=None):
        self.counter += 1
        tid = tid or f"T{self.counter:04d}"
        self.rows.append(dict(test_id=tid, family=family, population=population, feature=feature, window=window, n_case=n_case, n_control=n_control,
                              case_value=case_value, control_value=control_value, effect=effect, ci_lo=ci_lo, ci_hi=ci_hi, p=p, q_bh=np.nan, direction=direction,
                              primary=int(primary), note=note))
        return tid

    def frame(self):
        d = pd.DataFrame(self.rows, columns=self.COLS)
        return d

    def finalize(self, bh_families_exclude_prefix=("REPL",)):
        d = self.frame()
        for fam, idx in d.groupby("family").groups.items():
            if any(str(fam).startswith(pre) for pre in bh_families_exclude_prefix):
                continue
            d.loc[idx, "q_bh"] = fk.bh_fdr(d.loc[idx, "p"].values)
        return d

    def save(self, extra_existing=None):
        d = self.finalize()
        if extra_existing is not None:
            d = pd.concat([extra_existing, d], ignore_index=True)
        d.to_csv(self.path, index=False, encoding="utf-8")
        return d


def direction_of(effect, null=1.0):
    if effect is None or (isinstance(effect, float) and (np.isnan(effect))):
        return "na"
    if effect == np.inf:
        return "case>control"
    if effect > null:
        return "case>control"
    if effect < null:
        return "case<control"
    return "equal"


def fmt(x, nd=3):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "NA"
    if x == np.inf:
        return "inf"
    return f"{x:.{nd}f}"
