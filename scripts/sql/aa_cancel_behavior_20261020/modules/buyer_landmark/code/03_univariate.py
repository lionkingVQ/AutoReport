"""03_univariate.py -- univariate landmark tests (all logged to the ledger). Output: out/buyer_landmark/ledger_univ.csv, risk_sets.csv
Run: python -X utf8 modules/buyer_landmark/code/03_univariate.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys, warnings
warnings.simplefilter("ignore")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np, pandas as pd
from scipy import stats
import lm_lib as ll, lm_features as lf

PRIMARY = {("L0_Y1", "gate_onboarding"): "H1", ("L0_Y5", "hrs_ge7d_vs_lt1h"): "H2", ("L0_Y5", "pre24_pw_ge3"): "H3", ("L24_Y3", "post24h_color_any_bin"): "H4a",
           ("L24_COX", "post24h_color_any_bin"): "H4b", ("L24_COX", "post24h_pw_any"): "H5", ("L24_COX", "log_pre7d_col_min"): "H6",
           ("L0_Y1", "offer_vs_monthly"): "H7a", ("L0_Y5", "offer_vs_monthly"): "H7b", ("L0_Y5", "us_f"): "H8"}
FAMS = [
    dict(fam="L0_Y1", window="(0,1h]", kind="fixed", lo=0, hi=1, L=None),
    dict(fam="L0_Y5", window="(0,7d]", kind="fixed", lo=0, hi=168, L=None),
    dict(fam="L1_Y5b", window="(1h,7d]", kind="fixed", lo=1, hi=168, L=1),
    dict(fam="L24_Y3", window="(24h,7d]", kind="fixed", lo=24, hi=168, L=24),
    dict(fam="L24_COX", window="(24h,30d] censored", kind="tte", lo=24, hi=None, L=24),
    dict(fam="L72_Y7", window="(72h,14d]", kind="fixed", lo=72, hi=336, L=72),
    dict(fam="L72_COX", window="(72h,30d] censored", kind="tte", lo=72, hi=None, L=72),
]
CATS = ["gate_grp", "hrs_inst_bucket", "storefront_grp", "appv_grp", "hour_block_utc", "plan_grp"]


def popname(fd, n):
    return (f"landmark {fd['L']}h" if fd["L"] else "purchase") + f"; n={n}"


def run_family(F, fd, led, rs_rows=None, tag=None, only=None, do_cats=True, prim_override=None):
    """Run all (or `only`) feature tests of one family on frame F. Rows go to led. tag overrides family name."""
    fam, kind = fd["fam"], fd["kind"]
    S = ll.fixed_window(F, fd["lo"], fd["hi"]) if kind == "fixed" else ll.landmark_tte(F, fd["lo"])
    ycol = "y" if kind == "fixed" else "ev"
    n_ev = int(S[ycol].sum()); n_all = len(S)
    if rs_rows is not None:
        rs_rows.append(dict(family=fam, window=fd["window"], at_risk=n_all, events=n_ev, rate=n_ev / max(n_all, 1)))
    feats = list(lf.PRE_FEATURES) + (lf.post_features(fd["L"]) if fd["L"] else [])
    for col, label, ftype in feats:
        if only is not None and col not in only:
            continue
        if col not in S.columns:
            continue
        x = S[col]
        ok = x.notna()
        xs = x[ok]; d = S[ok]
        ys = d[ycol]
        nev = int(ys.sum()); nn = len(d)
        key = (fam, col)
        prim = 1 if key in PRIMARY else 0
        if prim_override is not None:
            prim = prim_override
        cv = float(xs[ys == 1].mean()) if nev else np.nan
        ctv = float(xs[ys == 0].mean()) if (nn - nev) else np.nan
        fam_out = tag or fam
        base = dict(family=fam_out, population=popname(fd, nn), feature=col, window=fd["window"], n_case=nev, n_control=nn - nev, case_value=cv, control_value=ctv, primary=prim)
        hname = f" [{PRIMARY[key]}]" if key in PRIMARY else ""
        if ftype == "bin":
            n1 = int((xs == 1).sum()); n0 = int((xs == 0).sum())
            a = int(((xs == 1) & (ys == 1)).sum()); c = int(((xs == 0) & (ys == 1)).sum())
            if nev < 3 or n1 < 3 or n0 < 3:
                led.add(**base, note=f"SKIPPED sparse: x1={n1} (events {a}), x0={n0} (events {c}); {label}{hname}")
                continue
            note0 = f"risk_x1={a/n1:.3f} ({a}/{n1}); risk_x0={c/n0:.3f} ({c}/{n0}); {label}"
            try:
                fisher_p = stats.fisher_exact([[a, n1 - a], [c, n0 - c]])[1]
            except Exception:
                fisher_p = np.nan
            if kind == "fixed":
                r = ll.firth_effect(xs.values, ys.values, standardize=False)
                eff, lo_, hi_, p = r["or_"], r["lo"], r["hi"], r["p"]
                nt = f"OR(Firth); p=penalised LRT; Fisher p={fisher_p:.3g}; " + note0
            else:
                r = ll.cox_effect(d, "dur", "ev", col, strata="plan_fam", standardize=False)
                eff, lo_, hi_, p = r["hr"], r["lo"], r["hi"], r["p"]
                nt = f"HR(Cox strat plan_fam); p=Wald; Fisher p={fisher_p:.3g}; {note0}"
        else:
            if xs.nunique() < 4 or xs.std(ddof=0) == 0 or nev < 3:
                led.add(**base, note=f"SKIPPED sparse/no variance: nunique={xs.nunique()}, events={nev}; {label}{hname}")
                continue
            mw = stats.mannwhitneyu(xs[ys == 1], xs[ys == 0]).pvalue
            if kind == "fixed":
                r = ll.firth_effect(xs.values, ys.values, standardize=True)
                eff, lo_, hi_, p = r["or_"], r["lo"], r["hi"], r["p"]
                nt = f"OR per 1 SD (Firth); p=penalised LRT; MWU p={mw:.3g}; {label}"
            else:
                r = ll.cox_effect(d, "dur", "ev", col, strata="plan_fam", standardize=True)
                eff, lo_, hi_, p = r["hr"], r["lo"], r["hi"], r["p"]
                nt = f"HR per 1 SD (Cox strat plan_fam); p=Wald; MWU p={mw:.3g}; {label}"
        direction = "higher_off" if (eff == eff and eff > 1) else ("lower_off" if (eff == eff and eff < 1) else "na")
        led.add(**base, effect=eff, ci_lo=lo_, ci_hi=hi_, p=p, direction=direction, note=nt + hname)
    if do_cats and only is None:
        for cc in CATS:
            d = S[S[cc].notna()].copy()
            d[cc] = d[cc].astype(str)
            lev = d.groupby(cc)[ycol].agg(["sum", "count"])
            lev_s = "; ".join(f"{i}: {int(r['sum'])}/{int(r['count'])} ({r['sum']/r['count']:.2f})" for i, r in lev.iterrows())
            if kind == "fixed":
                t0, pp, k = ll.perm_chi2(d[cc].values, d[ycol].values)
            else:
                from lifelines.statistics import multivariate_logrank_test
                try:
                    res = multivariate_logrank_test(d["dur"], d[cc], d["ev"])
                    t0, pp, k = res.test_statistic, res.p_value, d[cc].nunique()
                except Exception:
                    t0, pp, k = np.nan, np.nan, d[cc].nunique()
            led.add(family=tag or fam, population=popname(fd, len(d)), feature="CAT:" + cc, window=fd["window"], n_case=int(d[ycol].sum()), n_control=len(d) - int(d[ycol].sum()),
                    effect=float(t0), p=float(pp), direction="global", primary=0,
                    note=("perm chi-square (5000)" if kind == "fixed" else "log-rank (all strata)") + f"; levels={k}; " + lev_s)
    return S


if __name__ == "__main__":
    F = lf.load()
    led = ll.Ledger()
    rs_rows = []
    for fd in FAMS:
        S = run_family(F, fd, led, rs_rows)
        print(f"== {fd['fam']} {fd['window']}: at risk {len(S)}, events {int(S['y' if fd['kind']=='fixed' else 'ev'].sum())}")
    L = led.finalize(ll.OUT / "ledger_univ.csv")
    pd.DataFrame(rs_rows).to_csv(ll.OUT / "risk_sets.csv", index=False)
    print(pd.DataFrame(rs_rows))
    pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 110); pd.set_option("display.max_rows", 500)
    for fam, g in L.groupby("family", sort=False):
        g = g.dropna(subset=["p"]).sort_values("p").head(14)
        print("\n#####", fam)
        print(g[["feature", "n_case", "n_control", "case_value", "control_value", "effect", "ci_lo", "ci_hi", "p", "q_bh", "primary"]].round(4).to_string(index=False))
