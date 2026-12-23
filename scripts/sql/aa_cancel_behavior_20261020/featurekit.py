"""featurekit.py — shared helpers for the iOS subscriber cancel-behavior study (AA, 20/10/2026).
Usage:  import sys; sys.path.insert(0, r"<this folder>"); import featurekit as fk; con = fk.connect()
Everything is UTC, naive timestamps. Read README.md first (definitions, coverage, rules).
"""
from __future__ import annotations
import math
import sys
from pathlib import Path
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import paths  # noqa: E402  (đường dẫn dùng chung)

BASE = paths.WORK            # thư mục chứa data/ và out/ (không theo git)
PQ = paths.DATA / "pq"
OUT = paths.OUT

GA_START = pd.Timestamp("2026-08-21 00:00:00")   # first day of CONTINUOUS GA4 coverage (older fragments: 14/05–12/06, 17/06–26/06, 01/07–12/07)
GA_END = pd.Timestamp("2026-10-20 00:00:00")     # exclusive: last full GA4 day is 19/10
DB_END = pd.Timestamp("2026-10-05 17:50:40")     # DB snapshot + webhooks stop here (not refreshed since)
WEBHOOK_START = pd.Timestamp("2026-08-25 05:43:00")

TABLES = ["ga_raw", "ga_micro", "ga_extra", "ga_has_action", "actions", "pictures", "anchors", "buyers", "periods", "subs", "cases", "controls", "user_dim", "device", "gems", "gifts",
          "missions", "notifs", "posts", "post_likes", "comments", "follows", "pins", "feedback", "survey", "ai_gen", "purchase_log", "purchases_all",
          "user_map", "likes_received", "followers"]


def connect():
    """DuckDB connection with one view per parquet file in data/pq + views ga_raw_u (ga_raw with DB user id) and ga_clean (debug traffic removed)."""
    import duckdb
    con = duckdb.connect()
    # the host has ~7.8 GB RAM shared with other sessions: keep DuckDB small and let it spill
    con.execute("SET memory_limit='1GB'")
    con.execute("SET threads=2")
    tmp = (BASE / "data" / "duck_tmp")
    tmp.mkdir(exist_ok=True)
    con.execute(f"SET temp_directory='{tmp.as_posix()}'")
    for t in TABLES:
        f = PQ / f"{t}.parquet"
        if f.exists():
            con.execute(f"CREATE VIEW {t} AS SELECT * FROM read_parquet('{f.as_posix()}')")
    if (PQ / "ga_raw.parquet").exists():
        con.execute("""CREATE VIEW ga_raw_u AS SELECT r.*, COALESCE(r.top_uid, m.uid) AS uid FROM ga_raw r LEFT JOIN user_map m ON m.pseudo = r.pseudo""")
        if (PQ / "ga_extra.parquet").exists():
            con.execute("""CREATE VIEW ga_extra_u AS SELECT e.*, COALESCE(e.top_uid, m.uid) AS uid FROM ga_extra e LEFT JOIN user_map m ON m.pseudo = e.pseudo
                           WHERE COALESCE(e.p_debug_event,'0') NOT IN ('1','true','TRUE')""")
        con.execute("""CREATE VIEW ga_clean AS SELECT * FROM ga_raw_u
                       WHERE COALESCE(p_debug_event,'0') NOT IN ('1','true','TRUE') AND COALESCE(p_paywall_source,'') <> 'debug'""")
    if (PQ / "ga_has_action.parquet").exists():
        con.execute("""CREATE VIEW ga_has_action_u AS SELECT h.*, COALESCE(h.top_uid, m.uid) AS uid FROM ga_has_action h LEFT JOIN user_map m ON m.pseudo = h.pseudo""")
    if (PQ / "ga_raw.parquet").exists():
        # light typed subset of ga_clean for most feature work (prefer this over ga_clean/ga_raw)
        con.execute("""CREATE VIEW ga_slim AS SELECT d, ts, event_name, pseudo, uid, dev_cat, dev_model, os_ver, app_ver, country, u_user_type,
                         TRY_CAST(p_ga_session_id AS BIGINT) AS ga_session_id, TRY_CAST(p_engagement_time_msec AS BIGINT) AS engagement_ms,
                         p_firebase_screen, p_image_id, p_collection_id, p_paywall_source, p_type, p_package, p_status, p_source, p_is_completed,
                         TRY_CAST(p_duration_seconds AS DOUBLE) AS duration_seconds, p_image_type, p_popup_type, p_gift_kind,
                         p_view_post_source, p_fatal, p_product_id, p_price
                       FROM ga_clean""")
    return con


def ga_window_ok(anchor_time, lookback_h):
    """True when [anchor-lookback, anchor] lies inside the continuous GA4 coverage."""
    return (pd.Timestamp(anchor_time) - pd.Timedelta(hours=lookback_h)) >= GA_START and pd.Timestamp(anchor_time) <= GA_END


# ------------------------------------------------------------------ event families (GA4 iOS, 248 names)
def family(ev: str) -> str:
    e = str(ev)
    if e.startswith(("splash_", "obd_")) or e == "noti_permission":
        return "onboarding"
    if e.startswith(("signin_", "signup_")):
        return "account"
    if e.startswith("color_fm_"):
        return "free_mode"
    if e.startswith("color_number_"):
        return "color_by_number"
    if e.startswith("blank_canvas"):
        return "blank_canvas"
    if e.startswith("color_peek"):
        return "color_peek"
    if e.startswith(("color_", "finish_", "finsh_")):
        return "coloring_other"
    if e.startswith(("home_", "gallery_", "collection_", "search_", "artist_")):
        return "discovery"
    if e.startswith("myzone_") or e.startswith("mypost_"):
        return "myzone"
    if e.startswith(("community_", "profile_", "ugc_")) and "premium" not in e:
        return "community"
    if e.startswith(("paywall_", "intro_offer_", "sale_", "ad_")) or e in ("in_app_purchase", "collection_premium_click", "artist_premium_click", "ugc_claim_premium_click"):
        return "monetization"
    if e.startswith(("picture_gift_", "popup_", "notification_")):
        return "gifts_popups_notif"
    if e.startswith(("music_", "ambient_")):
        return "audio"
    if e.startswith("setting_"):
        return "settings"
    if e in ("session_start", "first_open", "screen_view", "user_engagement", "app_update", "os_update", "app_exception", "system_surface_open", "app_remove", "app_clear_data"):
        return "lifecycle"
    return "other"


# ------------------------------------------------------------------ statistics helpers
def wilson(k, n, z=1.96):
    if n == 0:
        return (np.nan, np.nan)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def bh_fdr(pvals):
    """Benjamini–Hochberg q-values (NaN-safe, order preserved)."""
    p = np.asarray(pvals, dtype=float)
    q = np.full_like(p, np.nan)
    ok = ~np.isnan(p)
    if ok.sum() == 0:
        return q
    pv = p[ok]
    order = np.argsort(pv)
    ranked = pv[order] * len(pv) / (np.arange(len(pv)) + 1)
    ranked = np.minimum.accumulate(ranked[::-1])[::-1]
    out = np.empty_like(pv)
    out[order] = np.minimum(ranked, 1.0)
    q[ok] = out
    return q


def mh_odds_ratio(df, exposure, outcome, strata):
    """Mantel–Haenszel OR across strata for binary (0/1) exposure and outcome columns.
    Returns (OR, lo95, hi95, p_CMH). Variance: Robins–Breslow–Greenland."""
    from scipy import stats
    tabs = []
    for _, g in df.groupby(strata):
        a = int(((g[exposure] == 1) & (g[outcome] == 1)).sum())
        b = int(((g[exposure] == 1) & (g[outcome] == 0)).sum())
        c = int(((g[exposure] == 0) & (g[outcome] == 1)).sum())
        d = int(((g[exposure] == 0) & (g[outcome] == 0)).sum())
        if a + b + c + d >= 2:
            tabs.append((a, b, c, d))
    R = S = sPR = sPSQR = sQS = 0.0
    sumA = sumE = sumV = 0.0
    for a, b, c, d in tabs:
        n = a + b + c + d
        r_, s_ = a * d / n, b * c / n
        Pi, Qi = (a + d) / n, (b + c) / n
        R += r_
        S += s_
        sPR += Pi * r_
        sPSQR += Pi * s_ + Qi * r_
        sQS += Qi * s_
        n1, n0, m1, m0 = a + b, c + d, a + c, b + d
        sumA += a
        sumE += n1 * m1 / n
        sumV += n1 * n0 * m1 * m0 / (n * n * (n - 1))
    if R == 0 or S == 0:
        return (np.nan, np.nan, np.nan, np.nan)
    orr = R / S
    var = sPR / (2 * R * R) + sPSQR / (2 * R * S) + sQS / (2 * S * S)
    se = math.sqrt(var)
    lo, hi = math.exp(math.log(orr) - 1.96 * se), math.exp(math.log(orr) + 1.96 * se)
    chi = (abs(sumA - sumE) - 0.5) ** 2 / sumV if sumV > 0 else np.nan
    p = float(1 - stats.chi2.cdf(chi, 1)) if chi == chi else np.nan
    return (orr, lo, hi, p)


def paired_case_vs_controls(df, value, case_col="role", strata="case_id", agg="mean", n_perm=5000, seed=1):
    """Matched risk-set comparison for a numeric feature. For each stratum: case value minus mean/median of its controls.
    Returns dict(n_strata, mean_case, mean_ctrl, mean_diff, median_diff, p_wilcoxon, p_perm_signflip, frac_case_higher)."""
    from scipy import stats
    rows = []
    for _, g in df.groupby(strata):
        c = g[g[case_col] == "case"][value]
        k = g[g[case_col] == "control"][value]
        if len(c) == 0 or len(k) == 0 or c.isna().all() or k.isna().all():
            continue
        ctl = k.mean() if agg == "mean" else k.median()
        rows.append((float(c.iloc[0]), float(ctl)))
    if not rows:
        return dict(n_strata=0)
    a = np.array(rows)
    diff = a[:, 0] - a[:, 1]
    nz = diff[diff != 0]
    try:
        pw = stats.wilcoxon(nz).pvalue if len(nz) >= 5 else np.nan
    except Exception:
        pw = np.nan
    rng = np.random.default_rng(seed)
    obs = diff.mean()
    signs = rng.choice([-1, 1], size=(n_perm, len(diff)))
    perm = (signs * diff).mean(axis=1)
    pp = (np.sum(np.abs(perm) >= abs(obs)) + 1) / (n_perm + 1)
    return dict(n_strata=len(diff), mean_case=float(a[:, 0].mean()), mean_ctrl=float(a[:, 1].mean()), mean_diff=float(obs), median_diff=float(np.median(diff)),
                p_wilcoxon=float(pw) if pw == pw else np.nan, p_perm_signflip=float(pp), frac_case_higher=float((diff > 0).mean()), frac_equal=float((diff == 0).mean()))


def cond_logit(df, features, case_col="role", strata="case_id"):
    """Conditional logistic regression (statsmodels). features: list of numeric column names (standardise them first).
    Returns DataFrame(feature, coef, se, OR, lo, hi, p). Strata with no case or no control are dropped."""
    from statsmodels.discrete.conditional_models import ConditionalLogit
    d = df.dropna(subset=features).copy()
    d["y"] = (d[case_col] == "case").astype(int)
    ok = d.groupby(strata).y.agg(["sum", "count"])
    keep = ok[(ok["sum"] >= 1) & (ok["count"] - ok["sum"] >= 1)].index
    d = d[d[strata].isin(keep)]
    m = ConditionalLogit(d.y.values, d[features].values, groups=d[strata].values).fit(disp=False)
    ci = m.conf_int()
    return pd.DataFrame({"feature": features, "coef": m.params, "se": m.bse, "OR": np.exp(m.params), "lo": np.exp(ci[:, 0]), "hi": np.exp(ci[:, 1]), "p": m.pvalues, "n_strata": len(keep)})


def zscore(s):
    s = pd.to_numeric(s, errors="coerce")
    sd = s.std(ddof=0)
    return (s - s.mean()) / sd if sd and sd == sd else s * 0


def save_json(obj, path):
    import json
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=2, default=str), encoding="utf-8")


if __name__ == "__main__":
    # smoke test with synthetic data
    rng = np.random.default_rng(0)
    rows = []
    for i in range(80):
        rows.append(dict(case_id=i, role="case", x=rng.normal(1.0, 1)))
        for _ in range(5):
            rows.append(dict(case_id=i, role="control", x=rng.normal(0.0, 1)))
    t = pd.DataFrame(rows)
    print(paired_case_vs_controls(t, "x"))
    t["xz"] = zscore(t.x)
    print(cond_logit(t, ["xz"]))
    b = pd.DataFrame({"e": rng.integers(0, 2, 500), "o": rng.integers(0, 2, 500), "s": rng.integers(0, 4, 500)})
    print(mh_odds_ratio(b, "e", "o", "s"))
    print(bh_fdr([0.001, 0.02, 0.5, 0.04]))
