"""lifetable.py - hazard shape of turn-off over the paid period (H1) + cumulative incidence + minutes after purchase.
Outputs T1..T7 csv and ledger part 'lt'.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import *

L = Ledger("lt")
rng = np.random.default_rng(SEED)
N_BOOT = 2000
N_MC = 100000
STRATA = ["monthly_first", "monthly_later", "weekly_later", "yearly_first", "yearly_offer_first"]
PREP = {"monthly": 720.0, "weekly": 168.0, "yearly": 8760.0, "yearly_offer": 8760.0}
PH_LABELS = {"early": ["A1", "A2", "A3", "A4"], "mid": ["B1", "B2", "B3", "B4", "B5", "B6", "B7"], "last48": ["C1", "C2", "C3"]}
HORIZ = {"5min": ["A1"], "1h": ["A1", "A2"], "6h": ["A1", "A2", "A3"], "24h": ["A1", "A2", "A3", "A4"], "7d": ["A1", "A2", "A3", "A4", "B1", "B2"]}
HORIZ_H = {"5min": 1 / 12, "1h": 1.0, "6h": 6.0, "24h": 24.0, "7d": 168.0}


def agg(d):
    X, D, LO, HI = exposure_events(d)
    return X, D


def cluster_agg(d, X, D):
    cl = d["otx"].values
    uc, inv = np.unique(cl, return_inverse=True)
    Xc = np.zeros((len(uc), X.shape[1]))
    Dc = np.zeros_like(Xc)
    np.add.at(Xc, inv, X)
    np.add.at(Dc, inv, D)
    return Xc, Dc


def widths(plan):
    P = PREP[plan]
    w = np.zeros(len(LABELS))
    for lab, lo, hi in bins_for(plan, P):
        w[LAB_IDX[lab]] = hi - lo
    return w


def horizon_idx(names):
    return [LAB_IDX[l] for l in names]


def pe_F(Xs, Ds, w, idx):
    """cumulative incidence 1-exp(-sum rate*width) over bins idx; bins with zero exposure make the estimate undefined (nan)."""
    Xs, Ds, w = np.asarray(Xs), np.asarray(Ds), np.asarray(w)
    x = Xs[idx]
    if np.any((x <= 0) & (w[idx] > 0)):
        return np.nan
    Hh = np.sum(Ds[idx] / x * w[idx])
    return 1 - np.exp(-Hh)


def boot_stat(Xc, Dc, fn, n_boot=N_BOOT, seed=SEED):
    r = np.random.default_rng(seed)
    n = Xc.shape[0]
    vals = []
    for _ in range(n_boot):
        s = r.integers(0, n, n)
        vals.append(fn(Xc[s].sum(0), Dc[s].sum(0)))
    vals = np.array(vals, float)
    return vals


def pct_ci(v):
    v = v[~np.isnan(v)]
    if len(v) < 50:
        return (np.nan, np.nan)
    return float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))


def phase_arrays(Xs, Ds):
    E = np.array([Xs[horizon_idx(PH_LABELS[k])].sum() for k in ("early", "mid", "last48")])
    Dk = np.array([Ds[horizon_idx(PH_LABELS[k])].sum() for k in ("early", "mid", "last48")])
    return E, Dk


def omnibus(E, Dk, n_mc=N_MC, seed=SEED):
    """Multinomial GOF of event counts over phases vs exposure shares. Returns TVD, chi2, p_mc."""
    D = int(Dk.sum())
    if D == 0 or E.sum() <= 0:
        return np.nan, np.nan, np.nan
    pe = E / E.sum()
    mu = D * pe
    ok = mu > 0
    chi = np.sum((Dk[ok] - mu[ok]) ** 2 / mu[ok])
    r = np.random.default_rng(seed)
    sim = r.multinomial(D, pe, size=n_mc)
    chis = np.sum(np.where(ok, (sim - mu) ** 2 / np.where(ok, mu, 1), 0), axis=1)
    p = (np.sum(chis >= chi - 1e-12) + 1) / (n_mc + 1)
    return tvd(Dk, pe * D), float(chi), float(p)


def stratum_frame(d, s, sample):
    x = d[d.stratum == s]
    if sample == "new":
        x = x[x.entry_h == 0]
    return x


def analyse(d, tag, sample="all", log_ledger=True, primary=False, family_suffix="", window="2026-08-25..2026-10-05"):
    """Full hazard-shape analysis for every stratum in frame d. Returns dict of tables."""
    T1, T2, T3 = [], [], []
    for s in STRATA:
        x = stratum_frame(d, s, sample)
        if len(x) == 0:
            continue
        plan = s.rsplit("_", 1)[0]
        X, D = agg(x)
        Xs, Ds = X.sum(0), D.sum(0)
        Xc, Dc = cluster_agg(x, X, D)
        ev = int(Ds.sum())
        tot_rate = Ds.sum() / Xs.sum()
        # --- T1 hazard by bin
        w = widths(plan)
        for lab in LABELS:
            k = LAB_IDX[lab]
            if Xs[k] <= 0 and Ds[k] == 0:
                continue
            lo_, hi_ = garwood(int(Ds[k]), Xs[k]) if Xs[k] > 0 else (np.nan, np.nan)
            T1.append(dict(tag=tag, sample=sample, stratum=s, label=lab, desc=LAB_DESC[lab], events=int(Ds[k]), exposure_person_days=Xs[k] / 24,
                           rate_per_1000_person_days=1000 * 24 * Ds[k] / Xs[k] if Xs[k] > 0 else np.nan, ci_lo=1000 * 24 * lo_, ci_hi=1000 * 24 * hi_,
                           rel_to_stratum_avg=(Ds[k] / Xs[k]) / tot_rate if Xs[k] > 0 else np.nan))
        # --- phases (H1)
        E, Dk = phase_arrays(Xs, Ds)
        tv, chi, pmc = omnibus(E, Dk)
        # bootstrap TVD CI
        def f_tvd(xs, ds):
            e_, d_ = phase_arrays(xs, ds)
            return tvd(d_, e_ / e_.sum() * d_.sum()) if d_.sum() > 0 else np.nan
        tv_ci = pct_ci(boot_stat(Xc, Dc, f_tvd, n_boot=1000))
        pe = E / E.sum()
        rowp = dict(tag=tag, sample=sample, stratum=s, n_periods=len(x), n_events=ev, tvd=tv, tvd_lo=tv_ci[0], tvd_hi=tv_ci[1], chi2=chi, p_mc=pmc)
        for i, ph in enumerate(("early", "mid", "last48")):
            lo_, hi_ = clopper(int(Dk[i]), ev)
            share = Dk[i] / ev if ev else np.nan
            ratio = share / pe[i] if pe[i] > 0 else np.nan
            pb = binom_two_sided(int(Dk[i]), ev, pe[i])
            T2.append(dict(tag=tag, sample=sample, stratum=s, phase=ph, events_in_phase=int(Dk[i]), events_total=ev, observed_share=share, expected_share=pe[i],
                           OE_ratio=ratio, ci_lo=lo_ / pe[i] if pe[i] > 0 else np.nan, ci_hi=hi_ / pe[i] if pe[i] > 0 else np.nan, p_binom=pb,
                           exposure_person_days=E[i] / 24))
            rowp[f"{ph}_obs_share"] = share
            rowp[f"{ph}_exp_share"] = pe[i]
            rowp[f"{ph}_OE"] = ratio
        T2.append(dict(tag=tag, sample=sample, stratum=s, phase="OMNIBUS", events_in_phase=ev, events_total=ev, observed_share=np.nan, expected_share=np.nan, OE_ratio=np.nan,
                       ci_lo=tv_ci[0], ci_hi=tv_ci[1], p_binom=pmc, exposure_person_days=E.sum() / 24))
        # --- cumulative incidence: PE model with cluster bootstrap
        for hz, names in list(HORIZ.items()) + [("end", LABELS)]:
            idx = horizon_idx(names)
            if hz == "end" and plan_family(plan) == "long":
                continue
            F = pe_F(Xs, Ds, w, idx)
            vals = boot_stat(Xc, Dc, lambda xs, ds, idx=idx: pe_F(xs, ds, w, idx), n_boot=1000)
            lo_, hi_ = pct_ci(vals)
            T3.append(dict(tag=tag, sample=sample, stratum=s, horizon=hz, method="PE", F=F, ci_lo=lo_, ci_hi=hi_, n_risk=np.nan, n_events=int(Ds[idx].sum())))
        if plan_family(plan) == "long":
            for hz, hnames, hh in (("30d", ["A1", "A2", "A3", "A4", "B1", "B2", "B3"], 720.0), ("90d", ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4"], 2160.0),
                                   ("180d", ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4", "B5"], 4320.0)):
                idx = horizon_idx(hnames)
                F = pe_F(Xs, Ds, w, idx)
                vals = boot_stat(Xc, Dc, lambda xs, ds, idx=idx: pe_F(xs, ds, w, idx), n_boot=1000)
                lo_, hi_ = pct_ci(vals)
                T3.append(dict(tag=tag, sample=sample, stratum=s, horizon=hz, method="PE", F=F, ci_lo=lo_, ci_hi=hi_, n_risk=np.nan, n_events=int(Ds[idx].sum())))
        # --- KM with delayed entry
        km = km_delayed(x.entry_h.values, x.exit_h.values, x.event.values.astype(int))
        hz_km = dict(HORIZ_H)
        if plan_family(plan) == "short":
            hz_km["end"] = PREP[plan] - 0.5
        else:
            hz_km.update({"30d": 720.0, "90d": 2160.0, "180d": 4320.0})
        for hz, tt in hz_km.items():
            r = km_cuminc_at(km, x.entry_h.values, x.exit_h.values, tt)
            T3.append(dict(tag=tag, sample=sample, stratum=s, horizon=hz, method="KM", F=r["F"], ci_lo=r["lo"], ci_hi=r["hi"], n_risk=r["n_risk"], n_events=r["n_events"]))
        if log_ledger:
            L.add(family="H1_omnibus" + family_suffix if primary else "H1_rep" + family_suffix, population=f"{s} ({sample}, {tag})", feature="3-phase distribution vs constant-hazard exposure",
                  window=window, n_case=ev, n_control=len(x), case_value="early %.3f / mid %.3f / last48 %.3f" % (rowp["early_obs_share"], rowp["mid_obs_share"], rowp["last48_obs_share"]),
                  control_value="early %.3f / mid %.3f / last48 %.3f" % (rowp["early_exp_share"], rowp["mid_exp_share"], rowp["last48_exp_share"]), effect=tv, ci_lo=tv_ci[0],
                  ci_hi=tv_ci[1], p=pmc, direction="TVD (0-1) observed vs expected shares", primary=int(primary), note="omnibus multinomial MC; period=%d" % len(x))
            for i, ph in enumerate(("early", "mid", "last48")):
                rr = [r_ for r_ in T2 if r_["stratum"] == s and r_["phase"] == ph and r_["tag"] == tag and r_["sample"] == sample][-1]
                L.add(family="phase_OE" + family_suffix, population=f"{s} ({sample}, {tag})", feature=f"O/E share in phase {ph}", window=window, n_case=rr["events_in_phase"],
                      n_control=ev, case_value=rr["observed_share"], control_value=rr["expected_share"], effect=rr["OE_ratio"], ci_lo=rr["ci_lo"], ci_hi=rr["ci_hi"], p=rr["p_binom"],
                      direction="ratio>1 = more cancels than constant hazard", primary=0, note="exact binomial")
        T1.append(dict())  # spacer removed below
    T1 = [r for r in T1 if r]
    return pd.DataFrame(T1), pd.DataFrame(T2), pd.DataFrame(T3)


if __name__ == "__main__":
    d = load_clean()
    print("risk-set periods:", len(d), "events:", int(d.event.sum()))
    tabs = {}
    # ---------------- primary: clean, all periods (delayed entry)
    t1, t2, t3 = analyse(d, "clean", "all", primary=True)
    tabs["clean_all"] = (t1, t2, t3)
    # new-buyer-only sample (entry at purchase)
    t1n, t2n, t3n = analyse(d, "clean", "new", primary=False, family_suffix="_newonly")
    tabs["clean_new"] = (t1n, t2n, t3n)

    # ---------------- replications
    reps = {}
    tsplit = pd.Timestamp("2026-09-15")
    reps["time_before_15sep"] = clip_windows(d, [(W0, tsplit)])
    reps["time_from_15sep"] = clip_windows(d, [(tsplit, CEN)])
    reps["excl_22_23sep"] = clip_windows(d, [(W0, pd.Timestamp("2026-09-22")), (pd.Timestamp("2026-09-24"), CEN)])
    reps["excl_nolink_buyers"] = d[~d.no_link].copy()
    reps["excl_resub_first"] = d[~(d.resub & d.is_first_clean)].copy()
    reps["excl_purchase_row_inferred"] = d[d.source == "webhook"].copy()
    for k, dd in reps.items():
        a, b, c = analyse(dd, k, "all", primary=False, family_suffix="_" + k)
        tabs[k] = (a, b, c)
    # ---------------- as given (panel strata, no exclusions, panel off_time)
    g = pd.read_csv(OUT / "periods_clean.csv", parse_dates=["pd", "exp", "opd", "event_time", "off_time", "reenable_time", "refund_time"])
    g["stratum"] = g["stratum_given"]
    g["event"] = g.turned_off.astype(bool)
    g["event_time"] = g.off_time
    g["elapsed_h"] = (g.off_time - g.pd).dt.total_seconds() / H
    g["elapsed_h"] = np.where(g.event, np.minimum(g.elapsed_h, g.P_h - 1e-6), g.elapsed_h)
    ex0 = nonevent_exit_h(g)
    g["exit_h"] = np.where(g.event, g.elapsed_h, ex0)
    g["entry_h"] = np.maximum(0.0, (W0 - g.pd).dt.total_seconds() / H)
    g = g[g.exit_h > g.entry_h].copy()
    a, b, c = analyse(g, "as_given", "all", primary=False, family_suffix="_as_given")
    tabs["as_given"] = (a, b, c)

    T1 = pd.concat([v[0] for v in tabs.values()], ignore_index=True)
    T2 = pd.concat([v[1] for v in tabs.values()], ignore_index=True)
    T3 = pd.concat([v[2] for v in tabs.values()], ignore_index=True)
    T1.to_csv(OUT / "T1_hazard_bins.csv", index=False)
    T2.to_csv(OUT / "T2_phase_OE.csv", index=False)
    T3.to_csv(OUT / "T3_cumulative_incidence.csv", index=False)

    # ---------------- minutes after purchase (first periods)
    fp = d[d.is_first_clean & d.event].copy()
    fp["min_after"] = fp.elapsed_h * 60
    rows = []
    for s, g_ in list(fp.groupby("stratum")) + [("all_first", fp)]:
        v = g_.min_after.values
        n = len(v)
        for lab, thr in (("<=1 min", 1), ("<=5 min", 5), ("<=15 min", 15), ("<=60 min", 60), ("<=6 h", 360), ("<=24 h", 1440), ("<=7 d", 10080)):
            k = int((v <= thr).sum())
            lo_, hi_ = wilson_ci(k, n)
            rows.append(dict(stratum=s, n_cancels=n, threshold=lab, k=k, share=k / n if n else np.nan, ci_lo=lo_, ci_hi=hi_))
        rows.append(dict(stratum=s, n_cancels=n, threshold="median_min", k=np.nan, share=float(np.median(v)) if n else np.nan, ci_lo=np.nan, ci_hi=np.nan))
        rows.append(dict(stratum=s, n_cancels=n, threshold="p25_min", k=np.nan, share=float(np.percentile(v, 25)) if n else np.nan, ci_lo=np.nan, ci_hi=np.nan))
        rows.append(dict(stratum=s, n_cancels=n, threshold="p75_min", k=np.nan, share=float(np.percentile(v, 75)) if n else np.nan, ci_lo=np.nan, ci_hi=np.nan))
    pd.DataFrame(rows).to_csv(OUT / "T5_minutes_after_purchase.csv", index=False)

    # ---------------- closed cohort (pd >= W0, exp <= CEN) raw shares per phase
    rows = []
    cc = d[(d.pd >= W0) & (d.exp <= CEN)].copy()
    for s in STRATA + ["all_first", "all_later"]:
        if s == "all_first":
            x = cc[cc.is_first_clean]
        elif s == "all_later":
            x = cc[~cc.is_first_clean]
        else:
            x = cc[cc.stratum == s]
        n = len(x)
        ev = x[x.event]
        if n == 0:
            continue
        el, P_ = ev.elapsed_h.values, ev.P_h.values
        ph = np.where(el < 24, "early", np.where(P_ - el <= 48, "last48", "mid"))
        for k_ in ("early", "mid", "last48"):
            k = int((ph == k_).sum())
            lo_, hi_ = wilson_ci(k, len(ev)) if len(ev) else (np.nan, np.nan)
            rows.append(dict(stratum=s, n_periods_closed=n, n_cancels=len(ev), cancel_rate_per_period=len(ev) / n, rate_ci_lo=wilson_ci(len(ev), n)[0], rate_ci_hi=wilson_ci(len(ev), n)[1],
                             phase=k_, k=k, share_of_cancels=k / len(ev) if len(ev) else np.nan, ci_lo=lo_, ci_hi=hi_))
    pd.DataFrame(rows).to_csv(OUT / "T4_closed_cohort_shares.csv", index=False)

    # ---------------- days-to-expiry bins (rates)
    TTE_EDGES = [0, 8, 24, 48, 72, 168, 336, 100000]
    rows = []
    for s in STRATA:
        x = d[d.stratum == s]
        P_ = x.P_h.values
        en, ex_ = x.entry_h.values, x.exit_h.values
        ev_t = x.tte_h.values
        evm = x.event.values
        for lo_, hi_ in zip(TTE_EDGES[:-1], TTE_EDGES[1:]):
            # exposure where tte in [lo,hi): elapsed in (P-hi, P-lo]
            a = np.maximum(en, P_ - hi_)
            b = np.minimum(ex_, P_ - lo_)
            E = np.clip(b - a, 0, None).sum()
            dcount = int(np.sum(evm & (ev_t >= lo_) & (ev_t < hi_)))
            if E <= 0:
                continue
            gl, gh = garwood(dcount, E)
            rows.append(dict(stratum=s, tte_lo_h=lo_, tte_hi_h=hi_ if hi_ < 1e5 else np.inf, events=dcount, exposure_person_days=E / 24, rate_per_1000_pd=1000 * 24 * dcount / E,
                             ci_lo=1000 * 24 * gl, ci_hi=1000 * 24 * gh))
    pd.DataFrame(rows).to_csv(OUT / "T6_hazard_by_days_to_expiry.csv", index=False)

    L.save()
    print("done; ledger rows:", len(L.rows))
