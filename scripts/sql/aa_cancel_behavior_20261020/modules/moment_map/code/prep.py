"""prep.py - build periods_clean.csv / events_clean.csv for module moment_map.
Re-derives the effective turn-off per paid period from the raw App Store notifications in data/f1a_webhooks.csv and compares with the panel `periods`
(data/ is read-only; nothing is written there). Documents every deviation from the panel in prep_log.txt and data_issues.csv.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import hashlib
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import *
import pycountry

log = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    log.append(s)


con = fk.connect()
P = con.execute("select * from periods").df()
U = con.execute("select uid, country from user_dim").df()
P["uid"] = P["uid"].astype("Int64")
P["row_id"] = np.arange(len(P))
say("periods as given:", len(P), "| turned_off:", int(P.turned_off.sum()), "| off_time not null:", int(P.off_time.notna().sum()))

# ------------------------------------------------------------------ raw webhooks
Wr = pd.read_csv(Path(BASE) / "data" / "f1a_webhooks.csv", dtype=str)
Wr = Wr[(Wr.platforms == "ios") & (Wr.env == "Production")].copy()
Wr["t"] = pd.to_datetime(Wr.event_time, format="ISO8601")
Wr = Wr.rename(columns={"original_transaction_id": "otx"})
off = Wr[Wr.raw_type == "DID_CHANGE_RENEWAL_STATUS/AUTO_RENEW_DISABLED"][["otx", "t", "id"]].copy()
on = Wr[Wr.raw_type == "DID_CHANGE_RENEWAL_STATUS/AUTO_RENEW_ENABLED"][["otx", "t"]].copy()
pref = Wr[Wr.raw_type.str.startswith("DID_CHANGE_RENEWAL_PREF")][["otx", "t", "sri_auto_renew", "sri_next_product", "product_id"]].copy()
say("raw off events:", len(off), "| on:", len(on), "| pref:", len(pref))

# pre-billing lead (DID_RENEW notification time vs start of the new period)
rn = Wr[Wr.raw_type == "DID_RENEW"].copy()
rn["pdt"] = pd.to_datetime(pd.to_numeric(rn.sti_purchase_ms), unit="ms")
lead = (rn.pdt - rn.t).dt.total_seconds() / H
say("DID_RENEW lead before new period start (h): n=%d median=%.3f p05=%.3f p95=%.3f min=%.3f" % (len(lead), lead.median(), lead.quantile(.05), lead.quantile(.95), lead.min()))
PREBILL_H = 8.0

# ------------------------------------------------------------------ assign each off event to the paid period that contains it
TOL = pd.Timedelta(minutes=5)
asg = []
for _, e in off.iterrows():
    c = P[(P.otx == e.otx) & (P.pd - TOL <= e.t) & (e.t <= P.exp)]
    if len(c) == 0:
        asg.append(dict(otx=e.otx, t=e.t, row_id=-1))
    else:
        # if boundary overlap (t within 5 min before the next period start), prefer the period whose [pd,exp] strictly contains t
        cc = c[(c.pd <= e.t) & (e.t < c.exp)]
        r = (cc if len(cc) else c).sort_values("pd").iloc[-1]
        asg.append(dict(otx=e.otx, t=e.t, row_id=int(r.row_id)))
A = pd.DataFrame(asg)
say("off events inside a paid period:", int((A.row_id >= 0).sum()), "| outside any period (billing retry etc.):", int((A.row_id < 0).sum()))

# effective cancel per period = last off in the period that is not followed by an on (re-enable) before period end + 1 day
eff = {}
for rid, g in A[A.row_id >= 0].groupby("row_id"):
    row = P.loc[P.row_id == rid].iloc[0]
    g = g.sort_values("t")
    ons = on[(on.otx == row.otx) & (on.t > g.t.min()) & (on.t <= row.exp + pd.Timedelta(days=1))]
    best = None
    for _, e in g.iterrows():
        later_on = ons[ons.t > e.t]
        if len(later_on) == 0:
            best = e.t  # keep the last such off
    eff[rid] = dict(eff_off=best, n_off=len(g), n_on=len(ons))
P["eff_off_time"] = P.row_id.map(lambda r: eff.get(r, {}).get("eff_off", pd.NaT))
P["n_off_in_period"] = P.row_id.map(lambda r: eff.get(r, {}).get("n_off", 0))
P["n_on_in_period"] = P.row_id.map(lambda r: eff.get(r, {}).get("n_on", 0))

# compare with panel
panel_has = P.turned_off
mine_has = P.eff_off_time.notna()
same = (panel_has & mine_has & ((P.off_time - P.eff_off_time).abs() < pd.Timedelta(seconds=1)))
only_panel = P[panel_has & ~same]
only_mine = P[mine_has & ~same]
say("panel turned_off:", int(panel_has.sum()), "| rebuilt effective off:", int(mine_has.sum()), "| identical:", int(same.sum()))
say("in panel but not (identically) in rebuild:", len(only_panel), "| in rebuild but not in panel:", len(only_mine))
for _, r in only_panel.iterrows():
    say("  panel-only:", r.otx, r.plan, "first" if r.is_first_period else "later", str(r.pd), "->", str(r.exp), "panel off", str(r.off_time), "outcome", r.outcome)
for _, r in only_mine.iterrows():
    say("  rebuild-only:", r.otx, r.plan, str(r.pd), "->", str(r.exp), "rebuilt off", str(r.eff_off_time), "panel off", str(r.off_time), "outcome", r.outcome)

# ------------------------------------------------------------------ flags / exclusions
P["is_first_clean"] = P.is_first_period.copy()
fix_first = (P.source == "inferred_prev") & ((P.pd - P.opd).abs() < pd.Timedelta(hours=1)) & (~P.is_first_period)
P.loc[fix_first, "is_first_clean"] = True
say("relabelled to first period (inferred_prev with pd=opd):", int(fix_first.sum()), P[fix_first].plan.value_counts().to_dict())

# 3 dòng gói năm có cùng dấu thời gian (nghi dòng thử/tổng hợp). Mã giao dịch gốc lưu dạng băm MD5, cùng quy ước với scripts/sql/aa_admindb_webhook_userlevel.sql.
SUSPECT_MD5 = ["6770211725083d949747ed868b188cf7",
               "8fb454b497e9ba7d56a43b33a3e4e07a",
               "66cda27437fc64a56fb855f520a8f140"]
P["flag_suspect"] = P.otx.astype(str).map(lambda x: hashlib.md5(x.encode()).hexdigest()).isin(SUSPECT_MD5)

# plan switch: off within 1 min of a renewal-pref change that keeps auto-renew on
P["flag_plan_switch"] = False
for _, r in P[P.eff_off_time.notna()].iterrows():
    pf = pref[(pref.otx == r.otx) & ((pref.t - r.eff_off_time).abs() < pd.Timedelta(minutes=1)) & (pref.sri_auto_renew == "1")]
    if len(pf):
        P.loc[P.row_id == r.row_id, "flag_plan_switch"] = True
say("plan-switch turn-offs:", int(P.flag_plan_switch.sum()), P[P.flag_plan_switch].otx.tolist())

P["period_h_calc"] = (P.exp - P.pd).dt.total_seconds() / H
P["P_h"] = P.period_h_calc
P["flag_precancel"] = (P.pd < W0) & (P.outcome == "lapsed_voluntary") & P.eff_off_time.isna()
say("already cancelled before window (excluded from risk set):", int(P.flag_precancel.sum()))

# billing-retry off / duplicates detected by panel off_time > exp (present in panel, absent in rebuild)
P["flag_panel_off_after_exp"] = P.turned_off & (P.off_time > P.exp)
say("panel off_time > exp:", int(P.flag_panel_off_after_exp.sum()), P[P.flag_panel_off_after_exp][["otx", "outcome"]].values.tolist())

# events (clean)
P["event_time"] = P.eff_off_time
P.loc[P.flag_plan_switch | P.flag_suspect, "event_time"] = pd.NaT
P["event"] = P.event_time.notna() & (P.event_time >= W0) & (P.event_time <= CEN)
P["elapsed_h"] = (P.event_time - P.pd).dt.total_seconds() / H
P["tte_h"] = (P.exp - P.event_time).dt.total_seconds() / H
P["post_prebill"] = P.event & (P.tte_h < PREBILL_H)

# at-risk window
P["entry_h"] = np.maximum(0.0, (W0 - P.pd).dt.total_seconds() / H)
refund_h = (P.refund_time - P.pd).dt.total_seconds() / H
exit_nonevent = np.minimum(P.P_h, (CEN - P.pd).dt.total_seconds() / H)
exit_nonevent = np.where(refund_h.notna(), np.minimum(exit_nonevent, refund_h), exit_nonevent)
P["exit_h"] = np.where(P.event, P.elapsed_h, exit_nonevent)
P["at_risk"] = (~P.flag_precancel) & (~P.flag_suspect) & (P.exit_h > P.entry_h)
say("periods in risk set:", int(P.at_risk.sum()), "| dropped (no exposure inside window):", int(((P.exit_h <= P.entry_h) & ~P.flag_precancel & ~P.flag_suspect).sum()))

P["stratum"] = P.plan + "_" + np.where(P.is_first_clean, "first", "later")
P["stratum_given"] = P.plan + "_" + np.where(P.is_first_period, "first", "later")
P["no_link"] = P.uid.isna()
P["resub"] = P.first_seen_kind.eq("resub")
P["exposure_src"] = P.source
P["new_buyer"] = P.is_first_clean & (P.pd >= W0)

# ------------------------------------------------------------------ time zone
TZ = {"us": "America/New_York", "ca": "America/Toronto", "au": "Australia/Sydney", "br": "America/Sao_Paulo", "mx": "America/Mexico_City", "id": "Asia/Jakarta",
      "cl": "America/Santiago", "de": "Europe/Berlin", "es": "Europe/Madrid", "my": "Asia/Kuala_Lumpur", "nz": "Pacific/Auckland", "pt": "Europe/Lisbon",
      "uz": "Asia/Tashkent", "ru": "Europe/Moscow", "kz": "Asia/Almaty", "cn": "Asia/Shanghai", "fr": "Europe/Paris"}
import pytz


def tz_of(cc):
    if cc is None or (isinstance(cc, float) and cc != cc):
        return None
    cc = str(cc).lower()
    if cc in TZ:
        return TZ[cc]
    z = pytz.country_timezones.get(cc.upper())
    return z[0] if z else None


def iso3_to_2(s):
    try:
        return pycountry.countries.get(alpha_3=s).alpha_2.lower()
    except Exception:
        return None


P = P.merge(U.rename(columns={"country": "country_user"}), on="uid", how="left")
P["country_used"] = P.country_user
miss = P.country_used.isna()
P.loc[miss, "country_used"] = P.loc[miss, "storefront"].map(lambda s: iso3_to_2(s) if isinstance(s, str) else None)
P["tz"] = P.country_used.map(tz_of)
say("time zone: periods with tz:", int(P.tz.notna().sum()), "of", len(P), "| events without tz:", int((P.event & P.tz.isna()).sum()))
P["tz_flag"] = np.where(P.tz.isna(), "unknown->UTC", "")
P["tz"] = P.tz.fillna("UTC")
P["tz_la"] = np.where(P.country_used.eq("us"), "America/Los_Angeles", P.tz)

# ------------------------------------------------------------------ summaries
S = P[P.at_risk].groupby("stratum").agg(periods=("otx", "size"), events=("event", "sum"), exposure_days=("exit_h", lambda s: 0)).reset_index()
S["exposure_days"] = P[P.at_risk].assign(x=lambda d: (d.exit_h - d.entry_h) / 24).groupby("stratum").x.sum().values
say("\nstratum summary (clean risk set):\n" + S.to_string())
G = P.groupby("stratum_given").agg(periods=("otx", "size"), events_panel=("turned_off", "sum")).reset_index()
say("\nstratum summary (as given in panel, all rows):\n" + G.to_string())
say("\nevents by stratum x post_prebill:\n" + P[P.event].groupby(["stratum", "post_prebill"]).size().unstack(fill_value=0).to_string())

keep_cols = ["row_id", "otx", "uid", "pd", "exp", "opd", "plan", "price", "currency", "storefront", "reason", "offer_type", "first_seen_kind", "source", "period_no", "outcome",
             "is_first_period", "is_first_clean", "stratum", "stratum_given", "P_h", "entry_h", "exit_h", "event", "event_time", "elapsed_h", "tte_h", "post_prebill",
             "at_risk", "flag_precancel", "flag_suspect", "flag_plan_switch", "flag_panel_off_after_exp", "no_link", "resub", "new_buyer", "country_used", "tz", "tz_la",
             "tz_flag", "off_time", "turned_off", "reenable_time", "refund_time", "n_off_in_period", "n_on_in_period"]
P[keep_cols].to_csv(OUT / "periods_clean.csv", index=False)
P[P.event][["row_id", "otx", "uid", "plan", "stratum", "pd", "exp", "event_time", "elapsed_h", "tte_h", "P_h", "post_prebill", "tz", "country_used", "no_link", "resub", "outcome"]].to_csv(
    OUT / "events_clean.csv", index=False)

# data issues table
issues = []
issues.append(dict(issue="31 monthly inferred_prev periods with pd=opd carry is_first_period=False (they are first periods of subscribers that renewed)", example_key="periods.otx=<otx> period_no=1 source=inferred_prev", n=int(fix_first.sum())))
for _, r in P[P.flag_panel_off_after_exp].iterrows():
    issues.append(dict(issue="turn-off dated after period end counted as cancel of that period (%s)" % ("billing retry" if r.outcome == "lapsed_billing" else "duplicate of next period"), example_key="periods.otx=%s pd=%s" % (r.otx, r.pd), n=1))
issues.append(dict(issue="turn-off then re-enable then second turn-off in the same period: only first off kept, period counted as not turned off", example_key="periods.otx=<otx> period_no=1 (second off 2026-09-10 20:54:04.763)", n=1))
issues.append(dict(issue="plan switch (AUTO_RENEW_DISABLED + DID_CHANGE_RENEWAL_PREF 22 s later) counted as cancel", example_key="periods.otx=<otx> off_time=2026-09-21 01:18:39", n=int(P.flag_plan_switch.sum())))
issues.append(dict(issue="DID_RENEW notification time precedes new period start by ~8.0 h (n=335, p05=%.2f h): renewal is billed ~8 h before expiry, turn-off in the last 8 h cannot stop the charge; period `exp` vs webhook time must not be mixed" % lead.quantile(.05), example_key="webhook id for otx=<otx>: DID_RENEW 2026-08-30 06:56 for period starting 14:55", n=int(len(lead))))
issues.append(dict(issue="3 yearly otx with identical purchase timestamp 2026-09-25 05:43:09, reason RENEWAL on a buy event and an inferred previous period 2025-09-25 (looks synthetic/test)", example_key="periods.otx=<otx>", n=3))
issues.append(dict(issue="35 new yearly_offer buyers (no user link) come in groups of 2-4 distinct otx with the identical purchaseDate second and INITIAL_BUY delayed ~30 min", example_key="subs.otx=<otx> first_pd=2026-09-25 17:47:48", n=35))
issues.append(dict(issue="56 periods already cancelled before 2026-08-25 05:43 appear only through EXPIRED/VOLUNTARY (no off event); must be removed from the risk set", example_key="periods.otx=<otx> outcome=lapsed_voluntary pd=2026-08-13", n=int(P.flag_precancel.sum())))
issues.append(dict(issue="purchase_row yearly periods (478) have unknown auto-renew state at window start; DB purchase.auto_renew_status is populated for only 16 of 528 yearly rows", example_key="periods.otx=P2274", n=int((P.source == 'purchase_row').sum())))
pd.DataFrame(issues).to_csv(OUT / "data_issues.csv", index=False)
(OUT / "prep_log.txt").write_text("\n".join(log), encoding="utf-8")
