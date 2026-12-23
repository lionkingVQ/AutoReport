"""Build the boundary population (BP) and its static features. Output: tables/bp.csv, tables/strict_events.csv, tables/build_log.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
sys.path.insert(0, str(paths.REPO / "scripts"))
from product import raw_dir  # noqa: E402  (bộ giải đường dẫn dữ liệu theo sản phẩm)
FX_DIR = raw_dir("FX", code=paths.PRODUCT)   # tỷ giá dùng chung, ở gốc repo
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rt_common import *  # noqa
import warnings
warnings.filterwarnings("ignore")

con = fk.connect()
log = {}

# ------------------------------------------------------------------ raw notifications (iOS production)
w = pd.read_csv(PKG / "data" / "f1a_webhooks.csv", dtype=str)
w = w[(w.platforms == "ios") & (w.env == "Production")].copy()
w["t"] = to_ts(w.event_time)
w["pd"] = ms(w.sti_purchase_ms)
w["exp"] = ms(w.sti_expires_ms)
w["opd"] = ms(w.sti_orig_purchase_ms)
w["otx"] = w.original_transaction_id.astype(str)
w["uid_w"] = pd.to_numeric(w.user_id, errors="coerce")
w["price"] = pd.to_numeric(w.sti_price, errors="coerce") / 1000.0
kind = {"SUBSCRIBED/INITIAL_BUY": "buy", "SUBSCRIBED/RESUBSCRIBE": "resub", "DID_RENEW": "renew", "DID_RENEW/BILLING_RECOVERY": "recover",
        "DID_CHANGE_RENEWAL_STATUS/AUTO_RENEW_DISABLED": "off", "DID_CHANGE_RENEWAL_STATUS/AUTO_RENEW_ENABLED": "on", "DID_FAIL_TO_RENEW": "fail",
        "EXPIRED/VOLUNTARY": "expire_vol", "EXPIRED/BILLING_RETRY": "expire_bill", "REFUND": "refund", "DID_CHANGE_RENEWAL_PREF/DOWNGRADE": "pref",
        "DID_CHANGE_RENEWAL_PREF": "pref"}
w["kind"] = w.raw_type.map(kind)
w["long_otx"] = w.otx.str.len() >= 17
w.to_pickle(TAB / "webhooks_clean.pkl")
log["webhooks_ios_prod"] = int(len(w))
log["long_otx_rows"] = int(w.long_otx.sum())
log["long_otx_ids"] = int(w.loc[w.long_otx, "otx"].nunique())

# alias check: share of 18-digit otx whose purchase/expiry/product/price equals a 15-digit otx
real = w[~w.long_otx]
key = ["sti_purchase_ms", "sti_expires_ms", "product_id", "sti_price", "sti_currency"]
rk = set(map(tuple, real[key].drop_duplicates().values))
alias = w[w.long_otx].drop_duplicates("otx")
alias_has_twin = alias.apply(lambda r: tuple(r[k] for k in key) in rk, axis=1)
log["alias_otx_with_real_twin"] = int(alias_has_twin.sum())
log["alias_otx_total"] = int(len(alias))

# lead of DID_RENEW notification before the new period start
rn = w[w.kind == "renew"].copy()
rn["lead_h"] = (rn.pd - rn.t).dt.total_seconds() / 3600
log["did_renew_lead_h"] = dict(n=int(len(rn)), min=rnd(rn.lead_h.min(), 2), median=rnd(rn.lead_h.median(), 2), max=rnd(rn.lead_h.max(), 2))
ex = w[w.kind == "expire_vol"].copy()
ex["delay_s"] = (ex.t - ex.exp).dt.total_seconds()
log["expired_vol_delay_s"] = dict(n=int(len(ex)), median=rnd(ex.delay_s.median(), 1), p95=rnd(ex.delay_s.quantile(.95), 1), max=rnd(ex.delay_s.max(), 1))

# ------------------------------------------------------------------ periods
p = con.execute("select * from periods").df()
p["long_otx"] = p.otx.str.len() >= 17
p = p.sort_values(["otx", "pd"]).reset_index(drop=True)

# strict attribution of turn-off events to periods: pd <= t < exp ; reverted if an ENABLED event follows inside the period
offs = w[w.kind == "off"][["otx", "t", "sri_exp_intent"]].copy()
ons = w[w.kind == "on"][["otx", "t"]].copy()
off_by = {k: g.sort_values("t") for k, g in offs.groupby("otx")}
on_by = {k: g.sort_values("t") for k, g in ons.groupby("otx")}
off_strict, off_reverted, off_pre, off_intent2 = [], [], [], []
for r in p.itertuples():
    g = off_by.get(r.otx)
    t0 = pd.NaT
    rev = False
    pre = pd.NaT
    i2 = False
    if g is not None:
        s = g[(g.t >= r.pd) & (g.t < r.exp)]
        if len(s):
            t0 = s.t.iloc[0]
            i2 = str(s.sri_exp_intent.iloc[0]) == "2"
            gg = on_by.get(r.otx)
            if gg is not None and len(gg[(gg.t > t0) & (gg.t < r.exp)]):
                rev = True
        sp = g[(g.t >= r.pd - pd.Timedelta(hours=9)) & (g.t < r.pd)]
        if len(sp):
            pre = sp.t.iloc[0]
    off_strict.append(t0)
    off_reverted.append(rev)
    off_pre.append(pre)
    off_intent2.append(i2)
p["off_strict"] = off_strict
p["off_reverted"] = off_reverted
p["off_pre_charge"] = off_pre
p["off_billing_state"] = off_intent2

# RESUBSCRIBE structure: periods with reason PURCHASE but pd - opd >= 48h => resub_start; chain flag from that start on
p["lag_opd_h"] = (p.pd - p.opd).dt.total_seconds() / 3600
p["period_type"] = np.where(p.lag_opd_h < 48, "first", np.where(p.reason == "PURCHASE", "resub_start", "later"))
p["months_since_opd"] = (p.pd - p.opd).dt.total_seconds() / 86400 / 30.4375
p["days_since_opd"] = (p.pd - p.opd).dt.total_seconds() / 86400
p["resub_chain"] = 0
for otx, g in p[p.period_type == "resub_start"].groupby("otx"):
    first_start = g.pd.min()
    p.loc[(p.otx == otx) & (p.pd >= first_start), "resub_chain"] = 1
# also otx with a RESUBSCRIBE notification whose period start is before W0 is flagged through the resub_start rule above
resub_otx = set(w.loc[w.kind == "resub", "otx"])
p["has_resub_event"] = p.otx.isin(resub_otx).astype(int)

p["life_idx"] = np.where(p.plan == "weekly", np.round(p.days_since_opd / 7.0) + 1, np.round(p.months_since_opd) + 1)

def sku_variant(pid):
    s = str(pid)
    if s.startswith("trial_"):
        return "trial"
    if "sale" in s:
        return "sale"
    if s.startswith("base_"):
        return "base_prefix"
    if "yearly_offer" in s:
        return "intro_yearly_offer"
    return "base"

p["sku_variant"] = p.product_id.map(sku_variant)

# BP flags
p["in_window_guarded"] = (p.exp >= W0 + GUARD_LO) & (p.exp <= CEN - GUARD_HI)
p["bp"] = p.in_window_guarded & (~p.long_otx) & p.outcome.isin(["renewed", "lapsed_voluntary"])
log["periods_total"] = int(len(p))
log["periods_exp_in_window_raw"] = int(((p.exp >= W0) & (p.exp <= CEN)).sum())
log["periods_exp_in_window_guarded"] = int(p.in_window_guarded.sum())
log["bp_n"] = int(p.bp.sum())
log["bp_by_plan_outcome"] = p[p.bp].groupby(["plan", "outcome"]).size().unstack(fill_value=0).to_dict()
log["excluded_in_window_by_outcome"] = p[p.in_window_guarded & (~p.long_otx) & (~p.bp)].outcome.value_counts().to_dict()
log["long_otx_periods_in_window"] = int((p.in_window_guarded & p.long_otx).sum())

# panel is_first_period vs own definition
bp = p[p.bp].copy()
log["first_flag_mismatch"] = int(((~bp.is_first_period) & (bp.period_type == "first")).sum())
log["first_flag_mismatch_sources"] = bp[(~bp.is_first_period) & (bp.period_type == "first")].source.value_counts().to_dict()
log["first_flag_mismatch_example_otx"] = bp[(~bp.is_first_period) & (bp.period_type == "first")].otx.head(3).tolist()

# ------------------------------------------------------------------ user-level features
ud = con.execute("select uid, country, has_email, has_password, created_at, last_active, membership from user_dim").df()
ud = ud.drop_duplicates("uid")
dev = con.execute("select uid, device, platforms, app_version, created_at dev_created, updated_at from device").df()
dev = dev[dev.platforms == "ios"].copy()
dev["dev_class"] = dev.device.str.extract(r"^(iPad|iPhone|iPod)")[0].fillna("other")
ndev = dev.groupby("uid").size().rename("n_ios_devices")
dev = dev.sort_values("updated_at").groupby("uid").tail(1)[["uid", "dev_class", "device", "app_version"]].merge(ndev, on="uid")
bp = bp.merge(ud, on="uid", how="left").merge(dev, on="uid", how="left")
bp["is_us_store"] = (bp.storefront == "USA").astype(int)
bp["acct_to_period_days"] = (bp.pd - bp.created_at).dt.total_seconds() / 86400
bp["has_email"] = bp.has_email.astype("float")

# ------------------------------------------------------------------ OS major version from GA4 (modal os_ver in [pd-30d, pd+3d] inside coverage, else first event in coverage)
os_df = con.execute("""
  select uid, os_ver, ts from ga_clean where os_ver is not null and uid is not null
""").df()
os_df["os_major"] = os_df.os_ver.str.extract(r"iOS (\d+)")[0].astype(float)
os_by = {k: g.sort_values("ts") for k, g in os_df.groupby("uid")}
os_major = []
for r in bp.itertuples():
    g = os_by.get(r.uid)
    if g is None or pd.isna(r.uid):
        os_major.append(np.nan)
        continue
    s = g[(g.ts >= r.pd - pd.Timedelta(days=30)) & (g.ts <= r.pd + pd.Timedelta(days=3))]
    if len(s) == 0:
        s = g.head(50)
    os_major.append(s.os_major.mode().iloc[0] if s.os_major.notna().any() else np.nan)
bp["os_major"] = os_major

# ------------------------------------------------------------------ price features
# current/legacy within USD, relative to US (FX available for AUD CAD EUR GBP VND)
fx = {}
for cur, f in [("AUD", "audusd_daily.csv"), ("CAD", "cadusd_daily.csv"), ("EUR", "eurusd_daily.csv"), ("GBP", "gbpusd_daily.csv")]:
    d = pd.read_csv(FX_DIR / f, dtype=str)
    d["date"] = pd.to_datetime(d["date"])
    d["rate"] = pd.to_numeric(d["rate"])
    fx[cur] = d.set_index("date").rate
vn = pd.read_csv(FX_DIR / "usdvnd_daily.csv", dtype=str)
log["usdvnd_cols"] = list(vn.columns)
vn["date"] = pd.to_datetime(vn[vn.columns[0]], errors="coerce")
ratecol = "rate" if "rate" in vn.columns else vn.columns[3]
vn["rate"] = pd.to_numeric(vn[ratecol], errors="coerce")
# usdvnd = VND per USD ; convert to USD per VND = 1/rate
fx["VND"] = (1.0 / vn.dropna(subset=["date", "rate"]).drop_duplicates("date").set_index("date").rate)

def fx_rate(cur, day):
    if cur == "USD":
        return 1.0
    s = fx.get(cur)
    if s is None:
        return np.nan
    day = pd.Timestamp(day).normalize()
    s2 = s[s.index <= day]
    if len(s2) == 0:
        return np.nan
    return float(s2.iloc[-1])

bp["fx_usd"] = [fx_rate(c, d) for c, d in zip(bp.currency.fillna("USD"), bp.pd)]
bp["price_usd_equiv"] = bp.price * bp.fx_usd
# US reference price per plan x opd month: modal USD price among USA-storefront periods (all periods, not only BP)
usp = p[(p.storefront == "USA") & (p.currency == "USD") & (~p.long_otx) & p.price.notna()].copy()
usp["opd_m"] = usp.opd.dt.to_period("M").astype(str)
ref = usp.groupby(["plan", "opd_m"]).price.agg(lambda s: s.mode().iloc[0]).rename("us_ref_price").reset_index()
bp["opd_m"] = bp.opd.dt.to_period("M").astype(str)
bp = bp.merge(ref, on=["plan", "opd_m"], how="left")
# if cohort month missing use plan-level mode among BP-window periods
plan_mode = usp[usp.pd >= W0].groupby("plan").price.agg(lambda s: s.mode().iloc[0])
bp["us_ref_price"] = bp.us_ref_price.fillna(bp.plan.map(plan_mode))
bp["price_ratio_us"] = np.where(bp.fx_usd.notna() & bp.us_ref_price.notna(), bp.price_usd_equiv / bp.us_ref_price, np.nan)
bp.loc[bp.source == "inferred_prev", "price_inferred"] = 1
bp["price_inferred"] = bp.price_inferred.fillna(0)
# USD monthly current list = 12.99 (modal price among monthly first periods bought in the window)
cur_list = usp[(usp.pd >= W0) & (usp.period_type == "first")].groupby("plan").price.agg(lambda s: s.mode().iloc[0]) if "period_type" in usp else None
bp["usd_price_class"] = np.where((bp.currency == "USD") & bp.price.notna(), np.where(bp.price == 12.99, "cur", np.where(bp.price < 12.99, "legacy_lt", "gt")), "")
log["price_ratio_coverage_bp"] = dict(n=int(len(bp)), with_ratio=int(bp.price_ratio_us.notna().sum()), non_usd=int((bp.currency != "USD").sum()), non_usd_with_ratio=int(((bp.currency != "USD") & bp.price_ratio_us.notna()).sum()))

# ------------------------------------------------------------------ outcome fields
bp["y"] = (bp.outcome == "lapsed_voluntary").astype(int)
bp["recovered_renewal"] = ((bp.outcome == "renewed") & (bp.next_kind == "recover")).astype(int)
bp["exp_date"] = bp.exp.dt.normalize()
bp["late"] = (bp.exp >= SPLIT).astype(int)
bp["thin_days"] = bp.exp.dt.normalize().isin([pd.Timestamp("2026-09-22"), pd.Timestamp("2026-09-23")]).astype(int)
bp["uid_key"] = bp.uid.fillna(-1).astype(int).astype(str)
bp.loc[bp.uid.isna(), "uid_key"] = "otx" + bp.loc[bp.uid.isna(), "otx"]
bp["cluster"] = bp.uid_key
bp["stratum"] = bp.plan + "|" + bp.period_type
bp.to_csv(TAB / "bp.csv", index=False)
p.to_csv(TAB / "periods_enriched.csv", index=False)

log["bp_period_types"] = bp.groupby(["plan", "period_type"]).y.agg(["size", "sum"]).reset_index().to_dict("records")
log["bp_lapsers_without_strict_off"] = int(((bp.y == 1) & bp.off_strict.isna()).sum())
log["bp_lapsers_without_strict_off_pd_ge_W0"] = int(((bp.y == 1) & bp.off_strict.isna() & (bp.pd >= W0)).sum())
log["bp_lapsers_precharge_off"] = int(((bp.y == 1) & bp.off_strict.isna() & bp.off_pre_charge.notna()).sum())
log["bp_renewed_with_strict_off"] = int(((bp.y == 0) & bp.off_strict.notna()).sum())
log["bp_users_missing_dev"] = int(bp.dev_class.isna().sum())
log["bp_dev_class"] = bp.dev_class.value_counts(dropna=False).to_dict()
log["bp_has_email"] = bp.has_email.value_counts(dropna=False).to_dict()
log["bp_uid_missing"] = int(bp.uid.isna().sum())
log["bp_os_major"] = bp.os_major.value_counts(dropna=False).to_dict()
fk.save_json(log, TAB / "build_log.json")
print(json.dumps(log, indent=1, default=str)[:6000])
