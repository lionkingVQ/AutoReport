"""Build the iOS subscription panel (periods, turn-off cases, risk-set controls, new-buyer landmark table).
Inputs : data/f1a_webhooks.csv (App Store server notifications 25/08–05/10/2026), data/f1b_purchases.csv
Outputs: data/panel_periods.csv, data/panel_subs.csv, data/panel_cases.csv, data/panel_controls.csv, data/panel_buyers.csv
All times are UTC (DB stores UTC). Censor time = last DB write (2026-10-05 17:50 UTC).
"""
import sys, random
from pathlib import Path
import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import paths  # noqa: E402
D = paths.DATA
W0 = pd.Timestamp("2026-08-25 05:43:00")      # first webhook
CENSOR = pd.Timestamp("2026-10-05 17:50:40")  # last webhook
SEED = 20261020


def to_ts(s):
    return pd.to_datetime(s, format="ISO8601", errors="coerce")


def ms(s):
    return pd.to_datetime(pd.to_numeric(s, errors="coerce"), unit="ms", errors="coerce")


def plan_of(pid):
    s = str(pid).replace("base_", "").replace("trial_", "")
    if "weekly" in s:
        return "weekly"
    if "monthly" in s:
        return "monthly"
    if "yearly_offer" in s:
        return "yearly_offer"
    if "yearly" in s:
        return "yearly"
    return "other"


def plan_len(plan, start):
    if plan == "weekly":
        return pd.DateOffset(days=7)
    if plan == "monthly":
        return pd.DateOffset(months=1)
    return pd.DateOffset(years=1)


# ---------------------------------------------------------------- webhooks
w = pd.read_csv(D / "f1a_webhooks.csv", dtype=str)
w = w[(w.platforms == "ios") & (w.env == "Production")].copy()
w["t"] = to_ts(w.event_time)
w["pd"] = ms(w.sti_purchase_ms)
w["exp"] = ms(w.sti_expires_ms)
w["opd"] = ms(w.sti_orig_purchase_ms)
w["uid"] = pd.to_numeric(w.user_id, errors="coerce")
w["plan"] = w.product_id.map(plan_of)
w["price"] = pd.to_numeric(w.sti_price, errors="coerce") / 1000.0
kind = {
    "SUBSCRIBED/INITIAL_BUY": "buy",
    "SUBSCRIBED/RESUBSCRIBE": "resub",
    "DID_RENEW": "renew",
    "DID_RENEW/BILLING_RECOVERY": "recover",
    "DID_CHANGE_RENEWAL_STATUS/AUTO_RENEW_DISABLED": "off",
    "DID_CHANGE_RENEWAL_STATUS/AUTO_RENEW_ENABLED": "on",
    "DID_FAIL_TO_RENEW": "fail",
    "EXPIRED/VOLUNTARY": "expire_vol",
    "EXPIRED/BILLING_RETRY": "expire_bill",
    "REFUND": "refund",
    "DID_CHANGE_RENEWAL_PREF/DOWNGRADE": "pref",
    "DID_CHANGE_RENEWAL_PREF": "pref",
}
w["kind"] = w.raw_type.map(kind)
w = w.rename(columns={"original_transaction_id": "otx"})
w = w.sort_values(["t", "id"]).reset_index(drop=True)

# purchases (for user mapping + pre-existing yearly)
p = pd.read_csv(D / "f1b_purchases.csv", dtype=str)
p = p[p.platforms == "ios"].copy()
p["uid"] = pd.to_numeric(p.user_id, errors="coerce")
p["pdt"] = to_ts(p.purchase_date)
p["exp_p"] = pd.to_datetime(pd.to_numeric(p.time_expired, errors="coerce"), unit="ms", errors="coerce")
p["plan"] = p.product_id.map(plan_of)
p = p[p.product_id.str.contains("sub")].copy()

# ---- user mapping per otx: webhook user_id, else purchase.transaction_id
tx2uid = dict(zip(p.transaction_id, p.uid))
w["uid_map"] = w.uid
miss = w.uid_map.isna()
w.loc[miss, "uid_map"] = w.loc[miss, "transaction_id"].map(tx2uid)
otx_uid = (w.dropna(subset=["uid_map"]).groupby("otx").uid_map.agg(lambda s: s.mode().iloc[0]))
multi = w.dropna(subset=["uid_map"]).groupby("otx").uid_map.nunique()
print("otx with >1 user:", int((multi > 1).sum()), "| otx without user:", int(w.otx.nunique() - len(otx_uid)))
w["uid_final"] = w.otx.map(otx_uid)

# ---------------------------------------------------------------- periods
pr = w.dropna(subset=["pd", "exp"]).copy()
pr = pr.sort_values(["otx", "pd", "t"]).drop_duplicates(["otx", "pd"], keep="first")
pr = pr[["otx", "uid_final", "pd", "exp", "opd", "product_id", "plan", "price", "sti_currency", "sti_storefront", "sti_reason", "sti_offer_type", "kind"]].rename(
    columns={"uid_final": "uid", "kind": "first_seen_kind", "sti_reason": "reason", "sti_currency": "currency", "sti_storefront": "storefront", "sti_offer_type": "offer_type"})
pr["source"] = "webhook"

# inferred previous period for otx whose earliest seen period is a RENEWAL after window start
first_per = pr.sort_values("pd").groupby("otx").head(1)
inf = first_per[(first_per.reason == "RENEWAL") & (first_per.pd > W0)].copy()
rows = []
for _, r in inf.iterrows():
    start = r.pd - plan_len(r.plan, r.pd)
    rows.append(dict(otx=r.otx, uid=r.uid, pd=start, exp=r.pd, opd=r.opd, product_id=r.product_id, plan=r.plan, price=r.price, currency=r.currency,
                     storefront=r.storefront, reason="RENEWAL", offer_type=np.nan, first_seen_kind="inferred_prev", source="inferred_prev"))
pr = pd.concat([pr, pd.DataFrame(rows)], ignore_index=True)

# synthetic periods for pre-existing yearly subs not covered by webhooks (no events yet = still running)
cov = set()
wk = pr[pr.source == "webhook"]
for _, r in wk.iterrows():
    cov.add((r.uid, r.plan if r.plan != "yearly_offer" else "yearly_offer", r.pd.floor("min")))
syn = []
for _, r in p[p.plan.isin(["yearly", "yearly_offer"])].iterrows():
    if pd.isna(r.pdt) or pd.isna(r.exp_p):
        continue
    # skip if a webhook period for same user starts within 10 min of purchase
    m = wk[(wk.uid == r.uid) & ((wk.pd - r.pdt).abs() <= pd.Timedelta(minutes=10))]
    if len(m):
        continue
    if r.exp_p <= W0 or r.pdt > CENSOR:
        continue
    syn.append(dict(otx="P%s" % r.id, uid=r.uid, pd=r.pdt, exp=r.exp_p, opd=r.pdt, product_id=r.product_id, plan=r.plan, price=np.nan, currency=np.nan,
                    storefront=np.nan, reason="PURCHASE", offer_type=np.nan, first_seen_kind="purchase_row", source="purchase_row"))
pr = pd.concat([pr, pd.DataFrame(syn)], ignore_index=True)
print("periods:", pr.source.value_counts().to_dict())

# ---------------------------------------------------------------- outcome per period
off = w[w.kind == "off"].sort_values("t")
on = w[w.kind == "on"].sort_values("t")
exp_v = w[w.kind == "expire_vol"]
exp_b = w[w.kind == "expire_bill"]
fail = w[w.kind == "fail"]
refund = w[w.kind == "refund"]
buy = w[w.kind.isin(["buy", "resub"])]

pr = pr.sort_values(["otx", "pd"]).reset_index(drop=True)
pr["period_no"] = pr.groupby("otx").cumcount() + 1
nxt = pr.groupby("otx").pd.shift(-1)
pr["next_pd"] = nxt
pr["next_kind"] = pr.groupby("otx").first_seen_kind.shift(-1)
# renewed = the next period was created by a DID_RENEW or a billing recovery; a later RESUBSCRIBE/INITIAL_BUY after an EXPIRED event is NOT a renewal
pr["renewed"] = pr.next_pd.notna() & pr.next_kind.isin(["renew", "recover"]) & (pr.next_pd >= pr.exp - pd.Timedelta(days=2))


def first_time(df, otx, lo, hi):
    s = df[(df.otx == otx) & (df.t >= lo) & (df.t <= hi)]
    return s.t.min() if len(s) else pd.NaT


off_t, on_t, ev_t, eb_t, fl_t, rf_t = [], [], [], [], [], []
for _, r in pr.iterrows():
    lo = r.pd - pd.Timedelta(minutes=5)
    hi = r.exp + pd.Timedelta(days=1)
    off_t.append(first_time(off, r.otx, lo, hi))
    ev_t.append(first_time(exp_v, r.otx, r.exp - pd.Timedelta(days=1), r.exp + pd.Timedelta(days=62)))
    eb_t.append(first_time(exp_b, r.otx, r.exp - pd.Timedelta(days=1), r.exp + pd.Timedelta(days=62)))
    fl_t.append(first_time(fail, r.otx, r.exp - pd.Timedelta(days=1), r.exp + pd.Timedelta(days=62)))
    rf_t.append(first_time(refund, r.otx, r.pd, r.exp + pd.Timedelta(days=30)))
pr["off_time"] = off_t
pr["expire_vol_time"] = ev_t
pr["expire_bill_time"] = eb_t
pr["fail_time"] = fl_t
pr["refund_time"] = rf_t
# re-enable after turn-off in same period
re_on = []
for _, r in pr.iterrows():
    if pd.isna(r.off_time):
        re_on.append(pd.NaT)
        continue
    s = on[(on.otx == r.otx) & (on.t > r.off_time) & (on.t <= r.exp + pd.Timedelta(days=1))]
    re_on.append(s.t.min() if len(s) else pd.NaT)
pr["reenable_time"] = re_on


def outcome(r):
    if pd.notna(r.refund_time):
        return "refund"
    if r.renewed:
        return "renewed"
    if pd.notna(r.expire_vol_time):
        return "lapsed_voluntary"
    if pd.notna(r.expire_bill_time):
        return "lapsed_billing"
    if pd.notna(r.next_pd) and r.next_kind in ("resub", "buy"):
        return "lapsed_then_resub"
    if pd.notna(r.fail_time):
        return "billing_retry_open"
    if r.exp > CENSOR:
        return "ongoing"
    return "unknown_end"


pr["outcome"] = pr.apply(outcome, axis=1)
pr["is_first_period"] = (pr.reason == "PURCHASE") | (pr.period_no == 1) & (pr.reason != "RENEWAL")
pr.loc[pr.reason == "RENEWAL", "is_first_period"] = False
pr["turned_off"] = pr.off_time.notna() & pr.reenable_time.isna()
pr["off_after_h"] = (pr.off_time - pr.pd).dt.total_seconds() / 3600
pr["off_before_end_h"] = (pr.exp - pr.off_time).dt.total_seconds() / 3600
pr["period_h"] = (pr.exp - pr.pd).dt.total_seconds() / 3600
pr.to_csv(D / "panel_periods.csv", index=False)
print(pr.outcome.value_counts().to_dict())
print("turned_off periods:", int(pr.turned_off.sum()), "| off events kept:", int(pr.off_time.notna().sum()), "| re-enabled:", int(pr.reenable_time.notna().sum()))

# ---------------------------------------------------------------- subscription level
sub = pr.sort_values("pd").groupby("otx").agg(uid=("uid", "first"), plan_first=("plan", "first"), product_first=("product_id", "first"), opd=("opd", "min"),
                                              first_pd=("pd", "min"), last_exp=("exp", "max"), n_periods=("pd", "count"), storefront=("storefront", "first"),
                                              currency=("currency", "first"), price=("price", "first"), offer_type=("offer_type", "first")).reset_index()
b = buy.groupby("otx").agg(buy_time=("t", "min"), buy_kind=("kind", "first")).reset_index()
sub = sub.merge(b, on="otx", how="left")
sub["new_in_window"] = sub.buy_time.notna()
sub.to_csv(D / "panel_subs.csv", index=False)
print("subs:", len(sub), "| new in window:", int(sub.new_in_window.sum()), "| without uid:", int(sub.uid.isna().sum()))

# ---------------------------------------------------------------- cases + risk-set controls
cases = pr[pr.turned_off & (pr.off_time >= W0)].copy().reset_index(drop=True)
cases["case_id"] = ["C%03d" % i for i in range(len(cases))]
cases["elapsed_h"] = cases.off_after_h
cases.to_csv(D / "panel_cases.csv", index=False)
print("cases:", len(cases), cases.groupby(["plan", "is_first_period"]).size().to_dict())

rng = random.Random(SEED)
risk = pr[pr.uid.notna()].copy()


def tol_h(plan, e):
    if plan == "weekly":
        return 6
    if plan == "monthly":
        return 12 if e < 72 else (24 if e < 360 else 48)
    return 12 if e < 72 else 72


ctrl_rows = []
for _, c in cases.iterrows():
    t = c.off_time
    e = (t - c.pd).total_seconds() / 3600
    base = risk[(risk.plan == c.plan) & (risk.otx != c.otx) & (risk.uid != c.uid) & (risk.pd <= t) & (risk.exp > t) & (risk.is_first_period == c.is_first_period)]
    base = base[(base.off_time.isna()) | (base.off_time > t) | (base.reenable_time.notna() & (base.reenable_time <= t))]
    base = base.assign(el=(t - base.pd).dt.total_seconds() / 3600)
    tl = tol_h(c.plan, e)
    chosen = pd.DataFrame()
    for mult in (1, 2, 4):
        cand = base[(base.el - e).abs() <= tl * mult]
        if len(cand) >= 3 or mult == 4:
            chosen = cand
            used = mult
            break
    if len(chosen) == 0:
        continue
    idx = list(chosen.index)
    rng.shuffle(idx)
    for i in idx[:10]:
        r = chosen.loc[i]
        ctrl_rows.append(dict(case_id=c.case_id, anchor_time=t, case_otx=c.otx, ctrl_otx=r.otx, ctrl_uid=r.uid, plan=c.plan, case_elapsed_h=e,
                              ctrl_elapsed_h=r.el, tol_mult=used, n_candidates=len(chosen), ctrl_turned_off_later=bool(r.turned_off), ctrl_period_source=r.source))
ctrl = pd.DataFrame(ctrl_rows)
ctrl.to_csv(D / "panel_controls.csv", index=False)
print("controls rows:", len(ctrl), "| cases with controls:", ctrl.case_id.nunique(), "| median controls/case:", ctrl.groupby("case_id").size().median())
print(ctrl.groupby("plan").agg(cases=("case_id", "nunique"), rows=("case_id", "size")).to_dict())

# ---------------------------------------------------------------- new buyers (landmark table)
nb = sub[sub.new_in_window & sub.uid.notna()].copy()
first = pr.sort_values("pd").groupby("otx").head(1).set_index("otx")
nb["first_exp"] = nb.otx.map(first.exp)
nb["first_period_outcome"] = nb.otx.map(first.outcome)
nb["off_time"] = nb.otx.map(first.off_time)
nb["reenable_time"] = nb.otx.map(first.reenable_time)
nb["turned_off_first"] = nb.otx.map(first.turned_off)
nb["period_h"] = nb.otx.map(first.period_h)
nb["obs_h"] = (CENSOR - nb.buy_time).dt.total_seconds() / 3600
nb["off_after_h"] = (nb.off_time - nb.buy_time).dt.total_seconds() / 3600
nb["first_period_closed"] = nb.first_exp <= CENSOR
nb.to_csv(D / "panel_buyers.csv", index=False)
print("new buyers with uid:", len(nb), nb.groupby("plan_first").size().to_dict(), "| turned off in first period:", int(nb.turned_off_first.sum()))
