"""lib_cc.py — helpers for engagement_cc: fast conditional logit, permutation test, ledger, test wrappers, dose-response, joint model, CV-AUC."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys, math, json
import numpy as np, pandas as pd
from pathlib import Path
from scipy import stats
import featurekit as fk

OUT = paths.OUT / "engagement_cc"
OUT.mkdir(parents=True, exist_ok=True)
SEED = 2026
B_PERM = 5000

# ------------------------------------------------------------------------------------------------ transformations
RAW_FEATS = ("g_col_rate", "g_undo_ratio", "g_trend_sess", "g_trend_eng", "g_trend_days", "g_decay3", "g_cons_ps")


def tr_kind(feat):
    base = feat
    if base.startswith(RAW_FEATS):
        return "raw"
    return "log1p"


def apply_tr(x, kind):
    x = pd.to_numeric(x, errors="coerce")
    return np.log1p(x) if kind == "log1p" else x


# ------------------------------------------------------------------------------------------------ data
def load_feat():
    F = pd.read_parquet(OUT / "feat.parquet")
    F["role01"] = (F.role == "case").astype(int)
    # stratum-level attributes (taken from the case row; controls are matched on plan / first-vs-later / elapsed)
    c = F[F.role == "case"].set_index("case_id")
    F["s_plan_family"] = F.case_id.map(c.plan_family)
    F["s_first"] = F.case_id.map(c.is_first_period.astype(int))
    F["s_elapsed_h"] = F.case_id.map(c.anchor_elapsed_h)
    F["s_elapsed_lt24"] = (F.s_elapsed_h < 24).astype(int)
    F["s_time"] = F.case_id.map(c.anchor_time)
    F["s_after15sep"] = (F.s_time >= pd.Timestamp("2026-09-15")).astype(int)
    F["s_thin_2223sep"] = ((F.s_time >= pd.Timestamp("2026-09-22")) & (F.s_time < pd.Timestamp("2026-09-24"))).astype(int)
    return F


def keep_strata(d, strata="case_id"):
    """keep strata that still contain exactly one case and >=1 control"""
    g = d.groupby(strata).role01.agg(["sum", "count"])
    keep = g[(g["sum"] == 1) & (g["count"] - g["sum"] >= 1)].index
    return d[d[strata].isin(keep)].sort_values(strata, kind="stable")


# ------------------------------------------------------------------------------------------------ fast conditional logit (one case per stratum)
def _struct(sc):
    starts = np.flatnonzero(np.r_[True, sc[1:] != sc[:-1]])
    counts = np.diff(np.r_[starts, len(sc)])
    return starts, counts


def clogit_fit(X, y, sc, max_iter=60, tol=1e-10):
    """Conditional (stratified) logistic regression by Newton–Raphson. X (n,p) float, y 0/1, sc: stratum labels sorted so rows of a stratum are contiguous.
    Returns dict(beta, se, llf, ll0, p, n_strata, conv)."""
    X = np.asarray(X, float)
    if X.ndim == 1:
        X = X[:, None]
    y = np.asarray(y, float)
    starts, counts = _struct(np.asarray(sc))
    n, p = X.shape
    S = len(starts)
    rep = lambda a: np.repeat(a, counts, axis=0)
    ll0 = -np.log(counts).sum()
    beta = np.zeros(p)

    def ll_grad_hess(b):
        eta = X @ b
        m = np.maximum.reduceat(eta, starts)
        w = np.exp(eta - rep(m))
        Ssum = np.add.reduceat(w, starts)
        pr = w / rep(Ssum)
        xbar = np.add.reduceat(pr[:, None] * X, starts, axis=0)
        ll = (np.add.reduceat(y * eta, starts) - m - np.log(Ssum)).sum()
        grad = np.add.reduceat(y[:, None] * X, starts, axis=0).sum(0) - xbar.sum(0)
        XX = X[:, :, None] * X[:, None, :]
        Ex = np.add.reduceat(pr[:, None, None] * XX, starts, axis=0)
        H = (Ex - xbar[:, :, None] * xbar[:, None, :]).sum(0)      # information matrix (positive semi-definite)
        return ll, grad, H

    ll, grad, H = ll_grad_hess(beta)
    conv = False
    for it in range(max_iter):
        try:
            step = np.linalg.solve(H + 1e-12 * np.eye(p), grad)
        except np.linalg.LinAlgError:
            break
        t = 1.0
        while t > 1e-6:
            nb = beta + t * step
            nll, ngrad, nH = ll_grad_hess(nb)
            if np.isfinite(nll) and nll >= ll - 1e-12:
                break
            t /= 2
        beta, ll_old = nb, ll
        ll, grad, H = nll, ngrad, nH
        if abs(ll - ll_old) < tol and np.max(np.abs(grad)) < 1e-6:
            conv = True
            break
    try:
        cov = np.linalg.inv(H)
        se = np.sqrt(np.diag(cov))
    except np.linalg.LinAlgError:
        cov, se = np.full((p, p), np.nan), np.full(p, np.nan)
    z = beta / se
    pv = 2 * (1 - stats.norm.cdf(np.abs(z)))
    return dict(beta=beta, se=se, cov=cov, llf=ll, ll0=ll0, p=pv, n_strata=S, conv=conv, n=n)


def lr_test(ll_full, ll_red, df):
    chi = max(2 * (ll_full - ll_red), 0.0)
    return chi, float(1 - stats.chi2.cdf(chi, df))


def perm_p(z, y, sc, B=B_PERM, seed=SEED):
    """within-stratum label permutation test of the conditional-logit score statistic for one predictor (exact conditional reference)."""
    starts, counts = _struct(np.asarray(sc))
    S = len(starts)
    mean_s = np.add.reduceat(z, starts) / counts
    zc_case = np.add.reduceat(z * y, starts)
    t_obs = (zc_case - mean_s).sum()
    rng = np.random.default_rng(seed)
    idx = starts[None, :] + (rng.random((B, S)) * counts[None, :]).astype(int)
    T = (z[idx] - mean_s[None, :]).sum(1)
    return float((np.sum(np.abs(T) >= abs(t_obs) - 1e-9) + 1) / (B + 1))


# ------------------------------------------------------------------------------------------------ ledger
class Ledger:
    COLS = ["test_id", "family", "population", "feature", "window", "n_case", "n_control", "case_value", "control_value", "effect", "ci_lo", "ci_hi", "p", "q_bh", "direction", "primary", "note"]

    def __init__(self):
        self.rows = []

    def add(self, family, population, feature, window, n_case, n_control, case_value, control_value, effect, ci_lo, ci_hi, p, primary=0, note="", direction=None):
        tid = f"T{len(self.rows) + 1:04d}"
        if direction is None:
            direction = "" if (effect is None or effect != effect) else ("case_higher" if effect > 1 else ("case_lower" if effect < 1 else "none"))
        self.rows.append(dict(test_id=tid, family=family, population=population, feature=feature, window=window, n_case=n_case, n_control=n_control, case_value=case_value,
                              control_value=control_value, effect=effect, ci_lo=ci_lo, ci_hi=ci_hi, p=p, q_bh=np.nan, direction=direction, primary=primary, note=note))
        return tid

    def frame(self):
        d = pd.DataFrame(self.rows, columns=self.COLS)
        for fam, idx in d.groupby("family").groups.items():
            d.loc[idx, "q_bh"] = fk.bh_fdr(d.loc[idx, "p"].values)
        return d

    def save(self, path=None):
        d = self.frame()
        d.to_csv(path or (OUT / "tests_ledger.csv"), index=False, float_format="%.6g")
        return d


# ------------------------------------------------------------------------------------------------ single-feature tests
def _desc(d, feat):
    """raw-scale paired description: mean case value, mean (over strata) of stratum-mean control value, medians, share of strata with case > control mean"""
    cs = d[d.role01 == 1].set_index("case_id")[feat]
    ct = d[d.role01 == 0].groupby("case_id")[feat].mean()
    j = pd.concat([cs.rename("c"), ct.rename("k")], axis=1).dropna()
    diff = j.c - j.k
    return dict(case_mean=float(j.c.mean()), ctrl_mean=float(j.k.mean()), case_med=float(j.c.median()), ctrl_med=float(d[d.role01 == 0][feat].median()), med_diff=float(diff.median()),
                frac_higher=float((diff > 0).mean()), frac_eq=float((diff == 0).mean()))


def test_cont(L, F, feat, family, window, pop="ALL", primary=0, mask=None, ref=None, tr=None, extra="", feat_label=None, do_perm=True, log=True, min_cases=15):
    """Single continuous feature: conditional logit OR per +1 SD of the transformed feature. ref=(mean, sd) fixes the scaling (used in subgroup/replication runs)."""
    kind = tr or tr_kind(feat)
    d = F if mask is None else F[mask]
    d = d[["case_id", "role01", feat]].dropna()
    d = keep_strata(d)
    nc, nk = int(d.role01.sum()), int((1 - d.role01).sum())
    label = feat_label or feat
    if nc < min_cases:
        if log:
            L.add(family, pop, label, window, nc, nk, np.nan, np.nan, np.nan, np.nan, np.nan, np.nan, primary, f"{kind}; too few strata (<{min_cases}); not tested {extra}")
        return None
    x = apply_tr(d[feat], kind).values
    mu, sd = (x.mean(), x.std()) if ref is None else ref
    z = (x - mu) / sd if sd > 0 else x * 0
    r = clogit_fit(z, d.role01.values, d.case_id.values)
    b, se, p = r["beta"][0], r["se"][0], r["p"][0]
    pp = perm_p(z, d.role01.values, d.case_id.values) if do_perm else np.nan
    ds = _desc(d, feat)
    out = dict(feat=feat, n_case=nc, n_control=nk, OR=math.exp(b), lo=math.exp(b - 1.96 * se), hi=math.exp(b + 1.96 * se), p=p, p_perm=pp, beta=b, se=se, mde=math.exp(2.8 * se), sd=sd, mu=mu,
               kind=kind, **ds)
    if log:
        note = (f"{kind}; OR per +1 SD (sd={sd:.3g}); p=Wald, p_perm={pp:.4g}; median case={ds['case_med']:.3g}, median ctrl={ds['ctrl_med']:.3g}; median paired diff={ds['med_diff']:.3g}; "
                f"case>ctrl in {ds['frac_higher']:.0%} of strata, tied {ds['frac_eq']:.0%}; MDE_OR={out['mde']:.2f}; strata={r['n_strata']} {extra}")
        out["test_id"] = L.add(family, pop, label, window, nc, nk, ds["case_mean"], ds["ctrl_mean"], out["OR"], out["lo"], out["hi"], p, primary, note)
    return out


def test_bin(L, F, feat_bin, family, window, pop="ALL", primary=0, mask=None, extra="", feat_label=None, log=True, min_cases=15):
    """binary exposure: Mantel–Haenszel OR across strata"""
    d = F if mask is None else F[mask]
    d = d[["case_id", "role01", feat_bin]].dropna()
    d = keep_strata(d)
    nc, nk = int(d.role01.sum()), int((1 - d.role01).sum())
    label = feat_label or feat_bin
    if nc < min_cases:
        if log:
            L.add(family, pop, label, window, nc, nk, np.nan, np.nan, np.nan, np.nan, np.nan, np.nan, primary, f"binary MH; too few strata; not tested {extra}")
        return None
    orr, lo, hi, p = fk.mh_odds_ratio(d, feat_bin, "role01", "case_id")
    pc = float(d[d.role01 == 1][feat_bin].mean())
    pk = float(d[d.role01 == 0].groupby("case_id")[feat_bin].mean().mean())
    out = dict(feat=feat_bin, n_case=nc, n_control=nk, OR=orr, lo=lo, hi=hi, p=p, case_share=pc, ctrl_share=pk)
    if log:
        out["test_id"] = L.add(family, pop, label, window, nc, nk, pc, pk, orr, lo, hi, p, primary, f"binary exposure; Mantel-Haenszel OR (Robins-Breslow-Greenland CI), CMH p; share exposed in cases vs mean control share {extra}")
    return out


def interaction_test(L, F, feat, group_col, family, window, pop="ALL", primary=0, mask=None, tr=None, extra="", ref=None, log=True, min_cases=20):
    """heterogeneity of the per-SD OR across a stratum-level binary group (interaction Wald test); also returns group-specific ORs (pooled scaling)."""
    kind = tr or tr_kind(feat)
    d = F if mask is None else F[mask]
    d = d[["case_id", "role01", feat, group_col]].dropna()
    d = keep_strata(d)
    x = apply_tr(d[feat], kind).values
    mu, sd = (x.mean(), x.std()) if ref is None else ref
    z = (x - mu) / sd
    g = d[group_col].values.astype(float)
    res = {}
    for gv in (0, 1):
        m = g == gv
        dd = keep_strata(d[m]) if m.sum() else d[m]
        if dd.role01.sum() >= min_cases:
            zz = ((apply_tr(dd[feat], kind).values) - mu) / sd
            r = clogit_fit(zz, dd.role01.values, dd.case_id.values)
            res[gv] = dict(n_case=int(dd.role01.sum()), n_control=int((1 - dd.role01).sum()), OR=math.exp(r["beta"][0]), lo=math.exp(r["beta"][0] - 1.96 * r["se"][0]), hi=math.exp(r["beta"][0] + 1.96 * r["se"][0]),
                           p=r["p"][0], beta=r["beta"][0], se=r["se"][0])
        else:
            res[gv] = dict(n_case=int(dd.role01.sum()), n_control=int((1 - dd.role01).sum()), OR=np.nan, lo=np.nan, hi=np.nan, p=np.nan, beta=np.nan, se=np.nan)
    ri = clogit_fit(np.c_[z, z * g], d.role01.values, d.case_id.values)
    bi, sei, pi = ri["beta"][1], ri["se"][1], ri["p"][1]
    out = dict(feat=feat, group=group_col, p_int=pi, ratio_OR=math.exp(bi), ratio_lo=math.exp(bi - 1.96 * sei), ratio_hi=math.exp(bi + 1.96 * sei), g0=res[0], g1=res[1])
    if log:
        note = (f"interaction z*{group_col}; OR/SD group0 (n_case={res[0]['n_case']})={res[0]['OR']:.3g} [{res[0]['lo']:.3g},{res[0]['hi']:.3g}]; group1 (n_case={res[1]['n_case']})={res[1]['OR']:.3g} [{res[1]['lo']:.3g},{res[1]['hi']:.3g}]; "
                f"effect=ratio of ORs group1/group0 {extra}")
        out["test_id"] = L.add(family, pop, f"{feat}|{group_col}", window, int(d.role01.sum()), int((1 - d.role01).sum()), np.nan, np.nan, out["ratio_OR"], out["ratio_lo"], out["ratio_hi"], pi, primary, note)
    return out


# ------------------------------------------------------------------------------------------------ dose-response
def make_cats(x_ctrl, x_all, n_q=4, tie_share=0.25):
    """category index 0.. K-1 by ascending value; edges from the control distribution. If >=25% of controls tie at the minimum, lowest category = {min}, rest split into tertiles (or fewer)."""
    x_ctrl = np.asarray(x_ctrl, float)
    mn = np.nanmin(x_ctrl)
    share_min = np.mean(x_ctrl == mn)
    if share_min >= tie_share:
        pos = x_ctrl[x_ctrl > mn]
        qs = np.unique(np.quantile(pos, [1 / 3, 2 / 3])) if len(pos) else np.array([])
        # category 0: <= mn ; then (mn, q1], (q1, q2], (q2, inf)
        cat = np.where(x_all <= mn, 0, (1 + np.digitize(x_all, qs, right=True)) if len(qs) else 1)
    else:
        qs = np.unique(np.quantile(x_ctrl, [0.25, 0.5, 0.75]))
        cat = np.digitize(x_all, qs, right=True)
    # relabel to consecutive
    u = np.unique(cat)
    mp = {v: i for i, v in enumerate(u)}
    return np.array([mp[c] for c in cat]), len(u)


def dose_response(L, F, feat, more_is_engaged, family_cat, family_trend, window, pop="ALL", mask=None, extra=""):
    """categorical conditional logit; reference = most engaged category; p-trend by ordinal score (0 = most engaged)."""
    kind = tr_kind(feat)
    d = F if mask is None else F[mask]
    d = d[["case_id", "role01", "role", feat]].dropna()
    d = keep_strata(d)
    x = d[feat].values.astype(float)
    cat, K = make_cats(x[d.role01.values == 0], x)
    if more_is_engaged:                              # reverse so that 0 = highest usage
        cat = (K - 1) - cat
    d = d.assign(cat=cat)
    # edges description
    desc = []
    for k in range(K):
        v = x[cat == k]
        desc.append(f"cat{k}[{v.min():.3g}-{v.max():.3g}] cases={int(((cat == k) & (d.role01.values == 1)).sum())}/ctrls={int(((cat == k) & (d.role01.values == 0)).sum())}")
    X = np.column_stack([(cat == k).astype(float) for k in range(1, K)])
    r = clogit_fit(X, d.role01.values, d.case_id.values)
    rows = []
    for k in range(1, K):
        b, se, p = r["beta"][k - 1], r["se"][k - 1], r["p"][k - 1]
        nc_k = int(((cat == k) & (d.role01.values == 1)).sum())
        nk_k = int(((cat == k) & (d.role01.values == 0)).sum())
        tid = L.add(family_cat, pop, f"{feat}|cat{k}_vs_cat0", window, nc_k, nk_k, np.nan, np.nan, math.exp(b), math.exp(b - 1.96 * se), math.exp(b + 1.96 * se), p, 0,
                    f"{kind}; reference cat0 = most engaged ({'highest' if more_is_engaged else 'most recent/lowest'} values); categories: {'; '.join(desc)} {extra}")
        rows.append(dict(feature=feat, cat=k, OR=math.exp(b), lo=math.exp(b - 1.96 * se), hi=math.exp(b + 1.96 * se), p=p, n_case=nc_k, n_control=nk_k, test_id=tid))
    rt = clogit_fit(cat.astype(float), d.role01.values, d.case_id.values)
    b, se, p = rt["beta"][0], rt["se"][0], rt["p"][0]
    tid = L.add(family_trend, pop, f"{feat}|trend_per_category", window, int(d.role01.sum()), int((1 - d.role01).sum()), np.nan, np.nan, math.exp(b), math.exp(b - 1.96 * se), math.exp(b + 1.96 * se), p, 0,
                f"{kind}; ordinal score 0 (most engaged) .. {K - 1} (least engaged); OR per category step; categories: {'; '.join(desc)} {extra}")
    return rows, dict(feature=feat, OR_trend=math.exp(b), lo=math.exp(b - 1.96 * se), hi=math.exp(b + 1.96 * se), p_trend=p, K=K, test_id=tid, desc=desc)


# ------------------------------------------------------------------------------------------------ joint model utilities
def zmat(d, cols_kinds):
    """cols_kinds: list of (column, kind). returns standardised matrix (n,p), mu, sd"""
    cols = []
    mus, sds = [], []
    for c, k in cols_kinds:
        x = apply_tr(d[c], k).values.astype(float)
        mus.append(x.mean())
        sds.append(x.std())
        cols.append((x - x.mean()) / x.std())
    return np.column_stack(cols), np.array(mus), np.array(sds)


def vif_table(Z, sc):
    """VIF pooled and within-stratum-centred (relevant for the conditional likelihood)"""
    starts, counts = _struct(np.asarray(sc))
    Zc = Z - np.repeat(np.add.reduceat(Z, starts, axis=0) / counts[:, None], counts, axis=0)
    out = []
    for j in range(Z.shape[1]):
        row = {}
        for nm, M in (("pooled", Z), ("within", Zc)):
            others = np.delete(M, j, axis=1)
            if others.shape[1] == 0:
                row[nm] = 1.0
                continue
            coef, *_ = np.linalg.lstsq(others, M[:, j], rcond=None)
            res = M[:, j] - others @ coef
            r2 = 1 - (res ** 2).sum() / ((M[:, j] - M[:, j].mean()) ** 2).sum()
            row[nm] = 1.0 / max(1 - r2, 1e-9)
        out.append(row)
    return out


def within_auc(score, y, sc):
    """mean over strata of P(case score > control score) (+0.5 ties) -> array per stratum"""
    starts, counts = _struct(np.asarray(sc))
    res = []
    for s0, c in zip(starts, counts):
        sl = slice(s0, s0 + c)
        yy, ss = y[sl], score[sl]
        if yy.sum() != 1 or c < 2:
            res.append(np.nan)
            continue
        sc_case = ss[yy == 1][0]
        ctrl = ss[yy == 0]
        res.append(float(np.mean((sc_case > ctrl) + 0.5 * (sc_case == ctrl))))
    return np.array(res)


def cv_auc(d, Z, folds=5, repeats=3, seed=SEED, return_strata=False):
    """5-fold CV by case_id (repeated), conditional-logit fitted on training strata, scored on test strata. d must be sorted by case_id and contain case_id, role01. Z (n,p).
    Returns mean within-stratum AUC (averaged over repeats) + per-stratum array + strata ids."""
    cid = d.case_id.values
    uniq = pd.unique(cid)
    y = d.role01.values
    rng = np.random.default_rng(seed)
    per = np.zeros((repeats, len(uniq)))
    pos = {c: i for i, c in enumerate(uniq)}
    sidx = np.array([pos[c] for c in cid])
    for r in range(repeats):
        perm = rng.permutation(len(uniq))
        fold_of = np.empty(len(uniq), int)
        fold_of[perm] = np.arange(len(uniq)) % folds
        f_row = fold_of[sidx]
        score = np.zeros(len(d))
        for f in range(folds):
            tr, te = f_row != f, f_row == f
            fit = clogit_fit(Z[tr], y[tr], cid[tr])
            score[te] = Z[te] @ fit["beta"]
        a = within_auc(score, y, cid)
        per[r] = a                                  # strata appear in cid order = uniq order
    per_s = per.mean(0)
    return (float(np.nanmean(per_s)), per_s, uniq) if return_strata else float(np.nanmean(per_s))


def boot_ci(per_s, B=1000, seed=SEED):
    rng = np.random.default_rng(seed)
    v = per_s[~np.isnan(per_s)]
    m = np.array([v[rng.integers(0, len(v), len(v))].mean() for _ in range(B)])
    return float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))
