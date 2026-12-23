"""01_base.py -- builds the landmark cohort base table for module buyer_landmark.
Run:  python -X utf8 modules/buyer_landmark/code/01_base.py
Outputs (all under out/buyer_landmark/): base.parquet, base_nolink.parquet, base_log.txt
Definitions: index period = the paid period created by the purchase at buy_time (pd within 10 min before buy_time); T0 = its pd (purchaseDate).
Outcome clocks are measured from T0. Follow-up is right-censored at DB_END (2026-10-05 17:50:40 UTC).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys
import featurekit as fk
import pandas as pd, numpy as np
from pathlib import Path

OUT = paths.OUT / "buyer_landmark"
OUT.mkdir(parents=True, exist_ok=True)
log = []
def L(s):
    print(s); log.append(str(s))

con = fk.connect()
b = con.execute("SELECT * FROM buyers").df()
p = con.execute("SELECT * FROM periods").df()
L(f"buyers rows {len(b)}; periods rows {len(p)}")

# ---- index period -------------------------------------------------------------------------------------------
m = b[["otx", "uid", "buy_time"]].merge(p, on=["otx"], how="left", suffixes=("", "_p"))
m["dt_s"] = (m.buy_time - m.pd).dt.total_seconds()
m = m[(m.dt_s >= -60) & (m.dt_s <= 600)]
m = m.sort_values(["otx", "dt_s"]).drop_duplicates("otx", keep="first")
idx = m[["otx", "pd", "exp", "off_time", "reenable_time", "expire_vol_time", "expire_bill_time", "fail_time", "refund_time", "outcome", "period_h",
         "is_first_period", "period_no", "plan", "offer_type", "price", "reason", "first_seen_kind", "next_kind", "renewed"]].rename(
    columns={"pd": "T0", "exp": "T_exp", "off_time": "off_time_idx", "outcome": "idx_outcome", "period_h": "idx_period_h", "plan": "plan_idx",
             "offer_type": "offer_type_idx", "price": "price_idx", "reenable_time": "reenable_time_idx"})
base = b.merge(idx, on="otx", how="left")
base["idx_ok"] = base.T0.notna().astype(int)
L(f"index period matched: {base.idx_ok.sum()} / {len(base)}; unmatched: {(1 - base.idx_ok).sum()}")
bad = base[base.idx_ok == 0]
L("unmatched otx (restore / purchase outside the app):")
L(bad[["otx", "plan_first", "buy_time", "first_pd", "buy_kind"]].to_string())

# ---- flags ------------------------------------------------------------------------------------------------------
base["resub"] = (base.buy_kind == "resub").astype(int)
base["plan_grp"] = base.plan_first.replace({"weekly": "monthly"})   # weekly n=1 (a resub) folded in monthly only for plan splits
base["plan_fam"] = np.where(base.plan_first.isin(["yearly", "yearly_offer"]), "yearly_family", "monthly_weekly")
base["is_offer"] = (base.plan_first == "yearly_offer").astype(int)
base["us"] = (base.storefront == "USA").astype(int)

# ---- clocks from T0 (hours) -------------------------------------------------------------------------------------
def hrs(a, t0):
    return (a - t0).dt.total_seconds() / 3600.0
base["off_h"] = hrs(base.off_time_idx, base.T0)                              # NaN = no turn-off in the index period
base["reen_h"] = hrs(base.reenable_time_idx, base.T0)
base["exp_h"] = hrs(base.T_exp, base.T0)
base["refund_h"] = hrs(base.refund_time, base.T0)
base["lapse_vol_h"] = hrs(base.expire_vol_time, base.T0)
base["lapse_bill_h"] = hrs(base.expire_bill_time, base.T0)
base["obs_idx_h"] = (fk.DB_END - base.T0).dt.total_seconds() / 3600.0
# follow-up inside the first paid period: until min(DB_END, expiry, refund)
base["fu_h"] = base[["obs_idx_h", "exp_h"]].min(axis=1)
base.loc[base.refund_h.notna(), "fu_h"] = base[["fu_h", "refund_h"]].min(axis=1)
base["event"] = base.off_h.notna().astype(int)
base["time_h"] = np.where(base.event == 1, base.off_h, base.fu_h)         # time to turn-off (event) or censoring time
# sanity: any turn-off that happened after follow-up end (should not)
L(f"turn-offs in the index period: {int(base.event.sum())}; negative off_h: {(base.off_h < 0).sum()}; off_h>fu_h: {(base.off_h > base.fu_h + 1e-6).sum()}")
L(f"re-enabled after turn-off: {base.reen_h.notna().sum()}")
L(f"refund in index period: {base.refund_h.notna().sum()}; refund hours: {base.refund_h.dropna().round(1).tolist()}")
L("index outcome vs original first_period_outcome (cross-tab):")
L(pd.crosstab(base.first_period_outcome, base.idx_outcome.fillna('NA')).to_string())
L("origin vs index: turned_off_first != event -> rows:")
chg = base[(base.turned_off_first.astype(int) != base.event)]
L(chg[["otx", "plan_first", "buy_kind", "buy_time", "off_time", "off_time_idx", "event"]].to_string())

# ---- events inside the index period only if off_time inside [T0, exp] ----------------------------------------------
base["off_in_period"] = ((base.off_h >= 0) & (base.off_h <= base.exp_h + 1)).astype(int)
L(f"off events outside [T0,exp]: {int(((base.event == 1) & (base.off_in_period == 0)).sum())}")

# ---- second-subscription hint: user has other otx in subs? ---------------------------------------------------------
subs = con.execute("SELECT otx, uid, buy_time, plan_first FROM subs WHERE uid IS NOT NULL").df()
cnt = subs.groupby("uid").otx.nunique().rename("n_otx_user")
base = base.merge(cnt, left_on="uid", right_index=True, how="left")
L(f"buyers whose user has >1 otx in panel: {(base.n_otx_user > 1).sum()}")

# ---- user dim + device ------------------------------------------------------------------------------------------------
ud = con.execute("""SELECT uid, country, language, membership, created_at AS acct_created, last_active, age_group, gender, difficulty_level, favourite_category,
                    time_per_day, has_email, has_password, deleted_at FROM user_dim""").df()
base = base.merge(ud, on="uid", how="left")
dev = con.execute("SELECT uid, device, platforms, platforms_version, app_version AS dev_app_version, created_at AS dev_created, updated_at AS dev_updated FROM device").df()
ndev = dev.groupby("uid").size().rename("n_device_rows")
base = base.merge(ndev, left_on="uid", right_index=True, how="left")
L(f"buyers with no user_dim row: {base.acct_created.isna().sum()}; with no device row: {base.n_device_rows.isna().sum()}")
base["hours_acct_to_T0"] = hrs(base.T0, base.acct_created) * -1.0
base["hours_acct_to_T0"] = (base.T0 - base.acct_created).dt.total_seconds() / 3600.0

# ---- save ----------------------------------------------------------------------------------------------------------------
base.to_parquet(OUT / "base.parquet")
L(f"saved base.parquet rows={len(base)} cols={base.shape[1]}")

# ---- 35 subscriptions without a user link (timing only) ----------------------------------------------------------------
s = con.execute("SELECT * FROM subs").df()
nolink = s[s.uid.isna()].copy()
pp = p[p.otx.isin(nolink.otx)].sort_values(["otx", "pd"]).drop_duplicates("otx", keep="first")
nolink = nolink.merge(pp[["otx", "pd", "exp", "off_time", "outcome", "period_h", "refund_time"]], on="otx", how="left")
nolink["T0"] = nolink.pd
nolink["off_h"] = hrs(nolink.off_time, nolink.T0)
nolink["obs_idx_h"] = (fk.DB_END - nolink.T0).dt.total_seconds() / 3600.0
nolink.to_parquet(OUT / "base_nolink.parquet")
L(f"no-link subscriptions: {len(nolink)}; new_in_window: {int(nolink.new_in_window.sum())}")
(OUT / "base_log.txt").write_text("\n".join(log), encoding="utf-8")
