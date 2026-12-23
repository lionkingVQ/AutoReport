"""Family S: static covariates known at the period start (storefront, device, account, price, SKU variant, lag from account creation). Primary: S1 (P5), S4 (P4)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rt_common import *  # noqa
import warnings
warnings.filterwarnings("ignore")

L = Ledger("S")
bp = pd.read_csv(TAB / "bp.csv", parse_dates=["pd", "exp", "opd", "off_strict"])
bp["cluster"] = bp.cluster.astype(str)
heavy = pd.read_csv(TAB / "heavy.csv", parse_dates=["pd"])
bp = bp.merge(heavy, on=["otx", "pd"], how="left")
res = {}
mon = bp[(bp.plan == "monthly") & bp.period_type.isin(["first", "later"])].copy()
both = bp[bp.plan.isin(["monthly", "weekly"]) & bp.period_type.isin(["first", "later"])].copy()
both["stratum"] = both.plan + "|" + both.period_type


def binary_test(tid, d, expo, label, strata, pop, primary=0, window="boundary", note="", clus="cluster"):
    """MH OR for binary exposure (1 = exposed) on outcome y; logistic check; ledger row. case_value = exposed share among lapsers; control_value = among renewers."""
    d = d.dropna(subset=[expo]).copy()
    d[expo] = d[expo].astype(int)
    n1, n0 = int((d.y == 1).sum()), int((d.y == 0).sum())
    ex_c = d.loc[d.y == 1, expo].mean() if n1 else np.nan
    ex_r = d.loc[d.y == 0, expo].mean() if n0 else np.nan
    lapse_exp = d.loc[d[expo] == 1, "y"].mean() if (d[expo] == 1).any() else np.nan
    lapse_unx = d.loc[d[expo] == 0, "y"].mean() if (d[expo] == 0).any() else np.nan
    n_e, n_u = int((d[expo] == 1).sum()), int((d[expo] == 0).sum())
    k_e, k_u = int(d.loc[d[expo] == 1, "y"].sum()), int(d.loc[d[expo] == 0, "y"].sum())
    orr, lo, hi, p = (np.nan,) * 4
    try:
        orr, lo, hi, p = mh_binary(d, expo, "y", strata)
    except Exception:
        pass
    # logistic check
    try:
        lg = logit_cluster(d, "y", [expo], cluster=clus, strata=strata if isinstance(strata, list) else [strata])
        r = lg[lg.term == expo].iloc[0]
        lor, llo, lhi, lp = float(r.OR), float(r.lo), float(r.hi), float(r.p)
    except Exception:
        lor, llo, lhi, lp = (np.nan,) * 4
    # primary p = logistic cluster-robust (accounts for several periods per user); MH shown in note
    pp = lp if lp == lp else p
    eff, elo, ehi = (lor, llo, lhi) if lor == lor else (orr, lo, hi)
    L.add(tid, "S", pop, label, window, n1, n0, ex_c, ex_r, eff, elo, ehi, pp, "exposed lapse more" if eff > 1 else "exposed lapse less", primary,
          f"OR exposed vs ref; cluster-robust logit with strata dummies (primary p); MH OR {rnd(orr, 2)} [{rnd(lo, 2)},{rnd(hi, 2)}] p={rnd(p, 4)}; lapse share exposed {k_e}/{n_e}={rnd(lapse_exp, 3)} vs ref {k_u}/{n_u}={rnd(lapse_unx, 3)}; case_value=exposed share among lapsers, control_value=among renewers. {note}")
    return dict(tid=tid, n_exposed=n_e, k_exposed=k_e, n_ref=n_u, k_ref=k_u, lapse_exposed=lapse_exp, lapse_ref=lapse_unx, OR=eff, lo=elo, hi=ehi, p=pp, mh=(orr, lo, hi, p), logit=(lor, llo, lhi, lp))


# ---------------------------------------------------------------- S1 (primary): non-US storefront vs US, monthly, strata period_type
mon["non_us"] = 1 - mon.is_us_store
res["S1"] = binary_test("S1", mon, "non_us", "non-US storefront (ref US)", ["period_type"], "monthly BP (first+later)", primary=1)
# S1 weekly + pooled
wk = bp[(bp.plan == "weekly") & (bp.period_type == "later")].copy()
wk["non_us"] = 1 - wk.is_us_store
res["S1_weekly"] = binary_test("S1w", wk, "non_us", "non-US storefront (ref US)", ["period_type"], "weekly later BP", note="plan split replication; only 9 lapses")
both["non_us"] = 1 - both.is_us_store
res["S1_pooled"] = binary_test("S1p", both, "non_us", "non-US storefront (ref US)", ["stratum"], "monthly+weekly BP, strata plan x period_type")

# ---------------------------------------------------------------- S2 device iPhone vs iPad
for nm, d, st in [("monthly", mon, ["period_type"]), ("pooled", both, ["stratum"])]:
    d = d.copy()
    d["iphone"] = np.where(d.dev_class.isin(["iPhone"]), 1, np.where(d.dev_class == "iPad", 0, np.nan))
    res[f"S2_{nm}"] = binary_test(f"S2_{nm}", d, "iphone", "iPhone (ref iPad)", st, f"{nm} BP", note=f"iPhone share {rnd(d.iphone.mean(), 3)}")

# ---------------------------------------------------------------- S3 account (has_email)
for nm, d, st in [("monthly", mon, ["period_type"]), ("pooled", both, ["stratum"])]:
    d = d.copy()
    res[f"S3_{nm}"] = binary_test(f"S3_{nm}", d, "has_email", "has email account (ref none)", st, f"{nm} BP")

# ---------------------------------------------------------------- S4 (primary): monthly USD later periods, legacy price vs current list, adjusted for log2 tenure
m4 = bp[(bp.plan == "monthly") & (bp.period_type == "later") & (bp.currency == "USD") & bp.price.notna() & (bp.resub_chain == 0)].copy()
m4 = m4[m4.usd_price_class.isin(["cur", "legacy_lt"])]
m4["legacy"] = (m4.usd_price_class == "legacy_lt").astype(int)
m4["log2_months"] = np.log2(m4.months_since_opd.clip(lower=0.5))
n1, n0 = int(m4.y.sum()), int((1 - m4.y).sum())
lg = logit_cluster(m4, "y", ["legacy", "log2_months"], cluster="cluster")
r = lg[lg.term == "legacy"].iloc[0]
rt = lg[lg.term == "log2_months"].iloc[0]
k_l, n_l = int(m4[m4.legacy == 1].y.sum()), int((m4.legacy == 1).sum())
k_c, n_c = int(m4[m4.legacy == 0].y.sum()), int((m4.legacy == 0).sum())
L.add("S4", "S", "monthly later periods, USD, price class cur(12.99) vs legacy(<12.99), no resub chain", "legacy USD price (<12.99) vs current list 12.99, adj log2 tenure", "boundary", n1, n0,
      m4.loc[m4.y == 1, "legacy"].mean(), m4.loc[m4.y == 0, "legacy"].mean(), float(r.OR), float(r.lo), float(r.hi), float(r.p), "legacy lapse more" if r.OR > 1 else "legacy lapse less", 1,
      f"lapse share legacy {k_l}/{n_l}={k_l / n_l:.3f} vs current {k_c}/{n_c}={k_c / n_c:.3f}; tenure OR/doubling {rt.OR:.2f} [{rt.lo:.2f},{rt.hi:.2f}]; legacy price = cohort bought before ~05/2026 so price and cohort are not separable")
res["S4"] = dict(n=int(len(m4)), legacy_k=k_l, legacy_n=n_l, cur_k=k_c, cur_n=n_c, OR=float(r.OR), lo=float(r.lo), hi=float(r.hi), p=float(r.p), tenure_OR=float(rt.OR))
# crude (unadjusted) version
lg2 = logit_cluster(m4, "y", ["legacy"], cluster="cluster")
r2 = lg2[lg2.term == "legacy"].iloc[0]
L.add("S4c", "S", "same as S4", "legacy USD price, unadjusted", "boundary", n1, n0, np.nan, np.nan, float(r2.OR), float(r2.lo), float(r2.hi), float(r2.p), "", 0, "crude version of S4 (shows the confounding with tenure)")
res["S4_crude"] = dict(OR=float(r2.OR), lo=float(r2.lo), hi=float(r2.hi), p=float(r2.p))

# ---------------------------------------------------------------- S4w weekly USD price levels (cohort-tied) exploratory
w4 = bp[(bp.plan == "weekly") & (bp.period_type == "later") & (bp.currency == "USD") & bp.price.notna() & (bp.resub_chain == 0)].copy()
w4["hi_price"] = (w4.price >= 6.99).astype(int)
res["S4w"] = binary_test("S4w", w4.assign(stratum=w4.plan), "hi_price", "weekly USD 6.99 (ref 4.99/2.99)", ["stratum"], "weekly later USD", note="cohort-tied price; only a few lapses")

# ---------------------------------------------------------------- S5 relative price vs US (FX-covered subset), monthly + weekly
for nm, d, st in [("monthly", mon, ["period_type"]), ("pooled", both, ["stratum"])]:
    s5 = d.dropna(subset=["price_ratio_us"]).copy()
    s5 = s5[s5.price_inferred == 0] if False else s5
    s5["ratio10"] = s5.price_ratio_us * 10
    n1, n0 = int(s5.y.sum()), int((1 - s5.y).sum())
    lg = logit_cluster(s5, "y", ["ratio10"], cluster="cluster", strata=st)
    r = lg[lg.term == "ratio10"].iloc[0]
    L.add(f"S5_{nm}", "S", f"{nm} BP with FX-derivable price ratio (USD, AUD, CAD, EUR, GBP, VND)", "price relative to US price of same plan/cohort, per +0.1", "boundary", n1, n0,
          s5.loc[s5.y == 1, "price_ratio_us"].mean(), s5.loc[s5.y == 0, "price_ratio_us"].mean(), float(r.OR), float(r.lo), float(r.hi), float(r.p), "higher relative price lapse more" if r.OR > 1 else "higher relative price lapse less", 0,
          f"n with ratio={len(s5)}; ratio quantiles {s5.price_ratio_us.quantile([.05,.25,.5,.75,.95]).round(2).tolist()}; FX at period start date (Raw Data/FX, currency-api, fetched 26/09 and 20/10/2026); other currencies not available -> excluded")
    res[f"S5_{nm}"] = dict(n=len(s5), OR=float(r.OR), lo=float(r.lo), hi=float(r.hi), p=float(r.p), ratio_q=s5.price_ratio_us.quantile([.05, .25, .5, .75, .95]).round(3).tolist())
    # low-price (<0.8 of US) vs parity
    s5["low_price"] = (s5.price_ratio_us < 0.8).astype(int)
    res[f"S5low_{nm}"] = binary_test(f"S5low_{nm}", s5, "low_price", "relative price < 0.8 of US (ref >=0.8)", st, f"{nm} BP with FX ratio", note=f"n low-price periods {int(s5.low_price.sum())}")

# ---------------------------------------------------------------- S6 SKU variant (trial / sale vs base)
b6 = both.copy()
b6["promo_sku"] = (b6.sku_variant.isin(["trial", "sale"])).astype(int)
res["S6"] = binary_test("S6", b6, "promo_sku", "promotional SKU (trial_ monthly / *_sale) vs base SKU", ["stratum"], "monthly+weekly BP", note=f"n promo periods {int(b6.promo_sku.sum())}")

# ---------------------------------------------------------------- S7 lag from account creation to purchase (first periods, monthly)
f7 = mon[mon.period_type == "first"].copy()
f7 = f7[(f7.acct_to_period_days >= 0) & f7.acct_to_period_days.notna()]
f7["log10_lag"] = np.log10(1 + f7.acct_to_period_days)
r7 = stratified_feature_test(f7.assign(st="first"), "y", "log10_lag", "st", "cluster")
L.add("S7", "S", "monthly first periods with account lag", "log10(1+days from account creation to purchase), OR per SD", "pre-purchase", r7["n_case"], r7["n_control"], r7["case_median"], r7["control_median"], r7["OR"], r7["lo"], r7["hi"],
      r7["p"], "longer lag lapse more" if r7["OR"] > 1 else "longer lag lapse less", 0, f"medians (days+1 log10) lapsers vs renewers; permutation p {rnd(r7['p_perm'], 4)}; raw median days lapsers {rnd(f7.loc[f7.y==1,'acct_to_period_days'].median(), 2)} vs renewers {rnd(f7.loc[f7.y==0,'acct_to_period_days'].median(), 2)}")
res["S7"] = r7 | dict(med_days_lapsers=float(f7.loc[f7.y == 1, "acct_to_period_days"].median()), med_days_renewers=float(f7.loc[f7.y == 0, "acct_to_period_days"].median()))
f7["lag7"] = (f7.acct_to_period_days >= 7).astype(int)
f7["st"] = "first"
res["S7b"] = binary_test("S7b", f7, "lag7", "bought >=7 d after account creation (ref <7 d)", ["st"], "monthly first periods", note=f"share >=7d {rnd(f7.lag7.mean(), 3)}")

# ---------------------------------------------------------------- S8 OS major version (>=26 vs <26), GA4 users only (exploratory)
o8 = both.dropna(subset=["os_major"]).copy()
o8["os26"] = (o8.os_major >= 26).astype(int)
res["S8"] = binary_test("S8", o8, "os26", "iOS >= 26 (ref < 26), users seen in GA4", ["stratum"], "monthly+weekly BP with GA4 OS", note=f"n with OS={len(o8)}")

# ---------------------------------------------------------------- S9 non-US lapse by period type (context for replication) and by storefront group
for pt in ("first", "later"):
    d = mon[mon.period_type == pt]
    d = d.assign(st="x")
    res[f"S1_{pt}"] = binary_test(f"S1_{pt}", d, "non_us", "non-US storefront (ref US)", ["st"], f"monthly {pt} BP", note="period-type split (replication)")

# ---------------------------------------------------------------- S10 yearly family: offer / intro / offer code are not observable at a boundary
res["S10_offer_info"] = dict(
    intro_periods_total=int(((bp.offer_type == 1)).sum()),
    note="boundary population holds 0 periods with offer_type 1 (introductory) or 3 (offer code); the 220 intro and 3 offer-code periods all end after 05/10/2026")
fk.save_json(res, TAB / "S_results.json")
L.save()
for k, v in res.items():
    print(k, v)
