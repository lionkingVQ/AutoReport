"""Convert landed CSVs to compact parquet + build the standard anchor tables.
Run after run_g2.py finished. Idempotent.
Outputs in data/pq/: ga_raw, ga_micro, actions(+picture meta), anchors, buyers, periods, subs, user_dim, user_map and the small DB tables.
"""
import sys, glob
from pathlib import Path
import numpy as np
import pandas as pd
import duckdb

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import paths  # noqa: E402
D = paths.DATA
PQ = D / "pq"
PQ.mkdir(parents=True, exist_ok=True)
con = duckdb.connect()


def ts_us(x):  # GA4 microseconds -> naive UTC timestamp
    return pd.to_datetime(pd.to_numeric(x, errors="coerce"), unit="us")


# ------------------------------------------------------------------ user map
um = pd.read_csv(D / "ga4_user_map.csv", dtype=str)
um["uid"] = pd.to_numeric(um.user_id, errors="coerce").astype("Int64")
um = um.rename(columns={"user_pseudo_id": "pseudo"})[["pseudo", "uid"]].drop_duplicates()
um.to_parquet(PQ / "user_map.parquet", index=False)
p2u = dict(zip(um.pseudo, um.uid))

# ------------------------------------------------------------------ GA4 raw + micro
raw_files = sorted(glob.glob(str(D / "g2_raw_*.csv")))
mic_files = sorted(glob.glob(str(D / "g2_micro_*.csv")))
print("raw chunks:", len(raw_files), "micro chunks:", len(mic_files))
if raw_files:
    con.execute("CREATE OR REPLACE TABLE raw AS SELECT * FROM read_csv_auto(?, union_by_name=true, all_varchar=true, ignore_errors=true)", [raw_files])
    con.execute("""
      CREATE OR REPLACE TABLE ga_raw AS
      SELECT strptime(event_date,'%Y%m%d')::DATE AS d,
             epoch_ms(CAST(CAST(event_timestamp AS BIGINT)/1000 AS BIGINT)) AS ts,
             event_name, user_pseudo_id AS pseudo, TRY_CAST(user_id AS BIGINT) AS top_uid,
             * EXCLUDE (event_date, event_timestamp, event_name, user_pseudo_id, user_id)
      FROM raw""")
    con.execute(f"COPY ga_raw TO '{(PQ / 'ga_raw.parquet').as_posix()}' (FORMAT PARQUET, COMPRESSION ZSTD)")
    n = con.execute("SELECT COUNT(*), MIN(ts), MAX(ts), COUNT(DISTINCT pseudo) FROM ga_raw").fetchone()
    print("ga_raw rows/min/max/pseudo:", n)
if mic_files:
    con.execute("CREATE OR REPLACE TABLE micro0 AS SELECT * FROM read_csv_auto(?, union_by_name=true, all_varchar=true, ignore_errors=true)", [mic_files])
    con.execute("""
      CREATE OR REPLACE TABLE ga_micro AS
      SELECT strptime(event_date,'%Y%m%d')::DATE AS d, user_pseudo_id AS pseudo, TRY_CAST(top_user_id AS BIGINT) AS top_uid,
             TRY_CAST(ga_session_id AS BIGINT) AS ga_session_id, image_id, event_name, TRY_CAST(n AS BIGINT) AS n,
             epoch_ms(CAST(CAST(first_ts AS BIGINT)/1000 AS BIGINT)) AS first_ts, epoch_ms(CAST(CAST(last_ts AS BIGINT)/1000 AS BIGINT)) AS last_ts,
             TRY_CAST(eng_ms AS BIGINT) AS eng_ms
      FROM micro0""")
    con.execute(f"COPY ga_micro TO '{(PQ / 'ga_micro.parquet').as_posix()}' (FORMAT PARQUET, COMPRESSION ZSTD)")
    print("ga_micro rows:", con.execute("SELECT COUNT(*) FROM ga_micro").fetchone())

# ------------------------------------------------------------------ extra params for a few events (themes, popup response, music mood, session_engaged ...)
if (D / "g4_extra.csv").exists():
    con.execute("CREATE OR REPLACE TABLE ex0 AS SELECT * FROM read_csv_auto(?, all_varchar=true, ignore_errors=true)", [str(D / "g4_extra.csv")])
    con.execute("""
      CREATE OR REPLACE TABLE ga_extra AS
      SELECT strptime(event_date,'%Y%m%d')::DATE AS d, epoch_ms(CAST(CAST(event_timestamp AS BIGINT)/1000 AS BIGINT)) AS ts, user_pseudo_id AS pseudo,
             TRY_CAST(top_user_id AS BIGINT) AS top_uid, event_name, * EXCLUDE (event_date, event_timestamp, user_pseudo_id, event_name, top_user_id)
      FROM ex0""")
    con.execute(f"COPY ga_extra TO '{(PQ / 'ga_extra.parquet').as_posix()}' (FORMAT PARQUET, COMPRESSION ZSTD)")
    print("ga_extra rows:", con.execute("SELECT COUNT(*) FROM ga_extra").fetchone())

# ------------------------------------------------------------------ has_action flag of colouring-session events
if (D / "g5_has_action.csv").exists():
    con.execute("CREATE OR REPLACE TABLE ha0 AS SELECT * FROM read_csv_auto(?, all_varchar=true, ignore_errors=true)", [str(D / "g5_has_action.csv")])
    con.execute("""
      CREATE OR REPLACE TABLE ga_has_action AS
      SELECT strptime(event_date,'%Y%m%d')::DATE AS d, epoch_ms(CAST(CAST(event_timestamp AS BIGINT)/1000 AS BIGINT)) AS ts, user_pseudo_id AS pseudo,
             TRY_CAST(top_user_id AS BIGINT) AS top_uid, event_name, TRY_CAST(ga_session_id AS BIGINT) AS ga_session_id, has_action
      FROM ha0 WHERE COALESCE(debug_event,'0') NOT IN ('1','true','TRUE')""")
    con.execute(f"COPY ga_has_action TO '{(PQ / 'ga_has_action.parquet').as_posix()}' (FORMAT PARQUET, COMPRESSION ZSTD)")
    print("ga_has_action rows:", con.execute("SELECT COUNT(*) FROM ga_has_action").fetchone())

# ------------------------------------------------------------------ DB tables -> parquet (timestamps parsed)
NUMC = ["rating", "amount", "status_code", "likes_received", "followers", "total_xp", "total_coin", "total_gem", "ai_gen_sketch_turns", "milestone", "time_expired",
        "has_email", "has_password", "number_pieces", "freemode_pieces", "following_id", "language", "favourite_color", "target", "time_per_day", "exchange", "active",
        "bookmarked", "is_read", "is_deleted", "deleted_flg", "is_highlighted", "is_taken_down", "activate_flag", "n", "amt"]


def conv(csv, out, tcols=()):
    df = pd.read_csv(D / csv, dtype=str, keep_default_na=False, na_values=[""])
    for c in tcols:
        if c in df:
            df[c] = pd.to_datetime(df[c], format="ISO8601", errors="coerce")
    for c in NUMC:
        if c in df:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    if "user_id" in df:
        df["uid"] = pd.to_numeric(df["user_id"], errors="coerce").astype("Int64")
    df.to_parquet(PQ / out, index=False)
    return df


act = conv("db_actions.csv", "actions_raw.parquet", ["created_at", "updated_at"])
pic = conv("db_pictures.csv", "pictures.parquet", ["created_at"])
pic["is_premium"] = pic.purchase.fillna("").str.lower().ne("free")
pic.to_parquet(PQ / "pictures.parquet", index=False)
act["uid"] = pd.to_numeric(act.user_id)
act = act.merge(pic[["picture_id", "purchase", "is_premium", "difficulty", "feeling", "cats", "colls", "created_at", "number_pieces"]].rename(
    columns={"created_at": "pic_created", "purchase": "pic_purchase"}), on="picture_id", how="left")
act = act.rename(columns={"created_at": "ts"}).drop(columns=["user_id"])
act.to_parquet(PQ / "actions.parquet", index=False)
print("actions:", len(act), "pictures:", len(pic))
for csv, out, tc in [("db_user_dim.csv", "user_dim.parquet", ["created_at", "last_active", "deleted_at"]), ("db_device.csv", "device.parquet", ["created_at", "updated_at"]),
                     ("db_gems.csv", "gems.parquet", ["created_at"]), ("db_gifts.csv", "gifts.parquet", ["granted_at", "acked_at"]),
                     ("db_missions.csv", "missions.parquet", ["created_at", "updated_at"]), ("db_notifs.csv", "notifs.parquet", ["created_at"]),
                     ("db_posts.csv", "posts.parquet", ["created_at", "deleted_at"]), ("db_post_likes.csv", "post_likes.parquet", ["created_at"]),
                     ("db_comments.csv", "comments.parquet", ["created_at"]), ("db_follows.csv", "follows.parquet", ["created_at"]), ("db_pins.csv", "pins.parquet", ["created_at"]),
                     ("db_feedback.csv", "feedback.parquet", ["created_at"]), ("db_survey.csv", "survey.parquet", ["created_at"]), ("db_ai_gen.csv", "ai_gen.parquet", ["created_at"]),
                     ("db_purchase_log.csv", "purchase_log.parquet", ["created_at"]), ("db_purchases_all.csv", "purchases_all.parquet", ["purchase_date", "created_at", "updated_at"]),
                     ("db_likes_received.csv", "likes_received.parquet", ["last_like"]), ("db_followers.csv", "followers.parquet", [])]:
    try:
        conv(csv, out, tc)
    except Exception as e:
        print("skip", csv, type(e).__name__, str(e)[:80])

# ------------------------------------------------------------------ panel tables
def pdt(csv, out, tcols):
    df = pd.read_csv(D / csv, dtype={"otx": str, "case_otx": str, "ctrl_otx": str})
    for c in tcols:
        if c in df:
            df[c] = pd.to_datetime(df[c], errors="coerce")
    df.to_parquet(PQ / out, index=False)
    return df


per = pdt("panel_periods.csv", "periods.parquet", ["pd", "exp", "opd", "next_pd", "off_time", "expire_vol_time", "expire_bill_time", "fail_time", "refund_time", "reenable_time"])
subs = pdt("panel_subs.csv", "subs.parquet", ["opd", "first_pd", "last_exp", "buy_time"])
buy = pdt("panel_buyers.csv", "buyers.parquet", ["opd", "first_pd", "last_exp", "buy_time", "first_exp", "off_time", "reenable_time"])
cas = pdt("panel_cases.csv", "cases.parquet", ["pd", "exp", "opd", "next_pd", "off_time", "expire_vol_time", "expire_bill_time", "fail_time", "refund_time", "reenable_time"])
ctl = pdt("panel_controls.csv", "controls.parquet", ["anchor_time"])
cs = cas[["case_id", "otx", "uid", "plan", "is_first_period", "pd", "exp", "off_time", "elapsed_h", "period_no"]].copy()
cs["role"] = "case"
cs["anchor_id"] = cs.case_id + "_case"
cs["anchor_time"] = cs.off_time
cs = cs.rename(columns={"pd": "period_start", "exp": "period_end"})
cs["anchor_elapsed_h"] = cs.elapsed_h
cc = ctl.merge(per[["otx", "pd", "exp", "is_first_period", "period_no", "uid"]].drop_duplicates("otx", keep="first"), left_on="ctrl_otx", right_on="otx", how="left", suffixes=("", "_p"))
# control period = the period covering anchor_time
per_ix = per[["otx", "uid", "pd", "exp", "is_first_period", "period_no"]]
rows = []
for _, r in ctl.iterrows():
    cand = per_ix[(per_ix.otx == r.ctrl_otx) & (per_ix.pd <= r.anchor_time) & (per_ix.exp > r.anchor_time)]
    if len(cand):
        c = cand.iloc[0]
        rows.append(dict(case_id=r.case_id, role="control", otx=r.ctrl_otx, uid=r.ctrl_uid, plan=r.plan, is_first_period=c.is_first_period, period_start=c.pd, period_end=c.exp,
                         period_no=c.period_no, anchor_time=r.anchor_time, anchor_elapsed_h=r.ctrl_elapsed_h, anchor_id=f"{r.case_id}_ctl_{r.ctrl_otx}"))
cc = pd.DataFrame(rows)
anch = pd.concat([cs[["anchor_id", "case_id", "role", "otx", "uid", "plan", "is_first_period", "period_no", "period_start", "period_end", "anchor_time", "anchor_elapsed_h"]],
                  cc[["anchor_id", "case_id", "role", "otx", "uid", "plan", "is_first_period", "period_no", "period_start", "period_end", "anchor_time", "anchor_elapsed_h"]]], ignore_index=True)
n0 = anch.case_id.nunique()
anch = anch[anch.uid.notna()].copy()
okc = anch.groupby("case_id").role.agg(lambda r: (r == "case").any() and (r == "control").any())
anch = anch[anch.case_id.isin(okc[okc].index)].copy()
print("anchor strata kept:", anch.case_id.nunique(), "of", n0, "(dropped: case or all controls without user link)")
anch["uid"] = anch.uid.astype("int64")
anch.to_parquet(PQ / "anchors.parquet", index=False)
print("anchors:", len(anch), anch.role.value_counts().to_dict(), "| cases:", anch[anch.role == "case"].case_id.nunique())
print("parquet files:", sorted(p.name for p in PQ.glob("*.parquet")))
