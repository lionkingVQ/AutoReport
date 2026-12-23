"""Dựng lại các con số đầu bảng của nghiên cứu hủy gia hạn iOS (thuê bao Artasy) trên gói dữ liệu đã dựng.

Nguồn mã: các đoạn kiểm lại chạy ngày 20/10/2026 sau khi sáu mô-đun phân tích xong (phần A–I, trích nguyên,
chỉ bỏ đường dẫn tuyệt đối và gom thành hàm), cộng các đoạn đếm lại ngày 28/10/2026 từ CSV của gói (phần J) và phép kiểm
liên kết user (phần K). Mọi phần chỉ in số tổng hợp, không in ID.

Đầu vào (thư mục làm việc, xem paths.py): data/pq/*.parquet (make_parquet.py), data/f1a_webhooks.csv, data/panel_*.csv,
data/g3_purchase_events.csv. Dựng gói theo README.md trước.

Chạy:  python -X utf8 scripts/sql/aa_cancel_behavior_20261020/core_checks.py [--part A,B,...]
Cuối cùng in bảng "mục KB | tính lại | KB | khớp?"; thoát mã 1 nếu có số lệch.
"""
import argparse
import collections
import csv
import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import paths  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import featurekit as fk  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
pd.set_option("display.width", 220)

CHECKS = []      # (mục KB, tính lại, KB, dung sai)
CACHE = {}


def chk(label, got, want, tol=0.0):
    CHECKS.append((label, got, want, tol))


def _con():
    if "con" not in CACHE:
        CACHE["con"] = fk.connect()
    return CACHE["con"]


# --------------------------------------------------------------------------------------------------------------------
def part_a():
    """Người mua mới: tắt tự gia hạn luỹ kế trên 100 người, theo gói; các lần tắt theo pha trong kỳ."""
    B = pd.read_parquet(fk.PQ / "buyers.parquet")
    B["pl"] = B.plan_first.replace({"yearly_offer": "yearly_offer"})
    print("== A. Người mua mới: tắt tự gia hạn luỹ kế trên 100 người (chỉ người đã quan sát đủ lâu), theo gói")
    rows = []
    for pl, g in B.groupby("pl"):
        for lab, h in [("<=1h", 1), ("<=24h", 24), ("<=7d", 168), ("<=30d", 720)]:
            e = g[g.obs_h >= h]
            if len(e) < 5:
                continue
            k = int(((e.off_after_h <= h) & e.turned_off_first).sum())
            n = len(e)
            lo, hi = fk.wilson(k, n)
            rows.append((pl, lab, n, k, round(100 * k / n, 1), f"{100 * lo:.0f}-{100 * hi:.0f}"))
    print(pd.DataFrame(rows, columns=["plan", "horizon", "n_obs", "n_off", "%", "95%CI"]).to_string(index=False))
    c = B[B.turned_off_first].copy()
    c["phase"] = pd.cut(c.off_after_h, [-1, 1, 24, 72, 24 * 7, 1e9], labels=["<1h", "1-24h", "1-3d", "3-7d", ">7d"])
    print(c.groupby(["pl", "phase"], observed=True).size().unstack(fill_value=0))
    print("== B. Các lần tắt (mọi kỳ): theo pha trong kỳ")
    C = pd.read_parquet(fk.PQ / "cases.parquet")
    C["phase"] = pd.cut(C.off_after_h, [-1, 1, 24, 72, 168, 24 * 30, 24 * 90, 1e9], labels=["<1h", "1-24h", "1-3d", "3-7d", "7-30d", "30-90d", ">90d"])
    tab = C.groupby(["plan", "is_first_period", "phase"], observed=True).size().unstack(fill_value=0)
    print(tab)
    y = tab.loc["yearly"].sum()
    chk("§3: gói năm tắt ở 30–90 ngày", int(y["30-90d"]), 14)
    chk("§3: gói năm tắt từ 90 ngày", int(y[">90d"]), 14)
    chk("§3: gói năm tổng số lần tắt (kỳ đầu)", int(y.sum()), 43)


def part_b():
    """App có đang mở quanh lúc tắt không: ca tắt so với đối chứng khớp (GA4, bỏ máy thử)."""
    con = _con()
    print("== C. Quanh lúc tắt có đang dùng app không? (GA4) ca tắt vs đối chứng khớp")
    q = """
WITH a AS (SELECT * FROM anchors WHERE anchor_time - INTERVAL 24 HOUR >= TIMESTAMP '2026-08-21'),
last AS (SELECT a.anchor_id, MAX(g.ts) lt FROM a LEFT JOIN ga_slim g ON g.uid=a.uid AND g.ts<=a.anchor_time AND g.ts>a.anchor_time-INTERVAL 24 HOUR GROUP BY 1),
nxt AS (SELECT a.anchor_id, MIN(g.ts) nt FROM a LEFT JOIN ga_slim g ON g.uid=a.uid AND g.ts>a.anchor_time AND g.ts<=a.anchor_time+INTERVAL 24 HOUR GROUP BY 1)
SELECT a.anchor_id,a.case_id,a.role,a.plan,a.is_first_period,a.anchor_elapsed_h, epoch(a.anchor_time-last.lt)/60 min_since_last, epoch(nxt.nt-a.anchor_time)/60 min_to_next FROM a JOIN last USING(anchor_id) JOIN nxt USING(anchor_id)
"""
    d = con.execute(q).df()
    for thr in [5, 15, 60, 360]:
        d[f"last_{thr}m"] = (d.min_since_last <= thr).astype(int)
        d[f"next_{thr}m"] = (d.min_to_next <= thr).astype(int)
    d["y"] = (d.role == "case").astype(int)
    res = []
    for f in ["last_5m", "last_15m", "last_60m", "last_360m", "next_60m"]:
        ev = d.rename(columns={f: "e"})
        orr, lo, hi, p = fk.mh_odds_ratio(ev, "e", "y", "case_id")
        res.append((f, round(d[d.role == "case"][f].mean() * 100, 1), round(d[d.role == "control"][f].mean() * 100, 1), round(orr, 2), f"{lo:.2f}-{hi:.2f}", f"{p:.2g}"))
    print(pd.DataFrame(res, columns=["feature", "cases%", "controls%", "MH OR", "CI", "p"]).to_string(index=False))
    print("n anchors với 24h GA phủ:", d.groupby("role").size().to_dict())
    chk("§4: số ca tắt dùng được / số đối chứng (có GA4 phủ 24 giờ)", (int((d.role == "case").sum()), int((d.role == "control").sum())), (188, 1311))
    for sub, name in [(d[d.is_first_period & (d.anchor_elapsed_h < 24)], "kỳ đầu, <24h sau khi trả tiền"), (d[d.is_first_period & (d.anchor_elapsed_h >= 24)], "kỳ đầu, >=24h"), (d[~d.is_first_period], "các kỳ sau")]:
        ev = sub.rename(columns={"last_60m": "e"})
        if (ev.role == "case").sum() >= 10:
            orr, lo, hi, p = fk.mh_odds_ratio(ev, "e", "y", "case_id")
            sc, sk = 100 * ev[ev.role == "case"].e.mean(), 100 * ev[ev.role == "control"].e.mean()
            print(f"  last_60m trong [{name}]: ca tắt {sc:.1f}% vs đối chứng {sk:.1f}% | n_case {int((ev.role == 'case').sum())} | OR {orr:.2f} ({lo:.2f}-{hi:.2f}) p={p:.2g}")
            if name.startswith("kỳ đầu, <24h"):
                chk("§4: tắt trong 24 giờ đầu có sự kiện app trong 60 phút trước, ca tắt %", round(sc, 1), 80.0, 0.05)
                chk("§4: cùng chỉ số, đối chứng khớp %", round(sk, 1), 19.5, 0.05)
                chk("§4: cùng chỉ số, OR (làm tròn)", round(orr), 42, 0.5)


def part_c():
    """Khối lượng dùng app trước lúc tắt: ca tắt vs đối chứng khớp, cửa sổ 72 giờ / 7 / 14 ngày + lặp lại."""
    con = _con()

    def feats(W):
        q = f"""
    WITH a AS (SELECT * FROM anchors WHERE anchor_time - INTERVAL {W} HOUR >= TIMESTAMP '2026-08-21')
    SELECT a.anchor_id,a.case_id,a.role,a.plan,a.is_first_period,a.anchor_elapsed_h,a.anchor_time,a.uid,
      COUNT(DISTINCT CASE WHEN g.event_name='session_start' THEN g.ga_session_id END) sess,
      COUNT(CASE WHEN g.event_name='color_fm_session_end' THEN 1 END) col_sess,
      SUM(CASE WHEN g.event_name='color_fm_session_end' THEN COALESCE(g.duration_seconds,0) END)/60.0 col_min,
      SUM(CASE WHEN g.event_name='user_engagement' THEN COALESCE(g.engagement_ms,0) END)/60000.0 eng_min,
      COUNT(DISTINCT g.d) days_active
    FROM a LEFT JOIN ga_slim g ON g.uid=a.uid AND g.ts>a.anchor_time-INTERVAL {W} HOUR AND g.ts<=a.anchor_time
    GROUP BY 1,2,3,4,5,6,7,8"""
        return con.execute(q).df().fillna(0)

    out = []
    for W, lab in [(72, "3d"), (168, "7d"), (336, "14d")]:
        d = feats(W)
        d["W"] = lab
        CACHE[f"feats_{lab}"] = d
        out.append(d)
    vars_ = ["sess", "col_sess", "col_min", "eng_min", "days_active"]
    print("== D. So sánh cặp (ca tắt trừ trung bình các đối chứng của nó), cửa sổ GA4 trước lúc tắt")
    rows = []
    for d, lab in [(out[0], "72h"), (out[1], "7d"), (out[2], "14d")]:
        for v in vars_:
            r = fk.paired_case_vs_controls(d, v, n_perm=3000)
            d["z"] = fk.zscore(np.log1p(d[v]))
            cl = fk.cond_logit(d, ["z"])
            rows.append((lab, v, r["n_strata"], round(r["mean_case"], 2), round(r["mean_ctrl"], 2), round(r["frac_case_higher"] * 100), f"{r['p_perm_signflip']:.2g}", round(float(cl.OR[0]), 2), f"{float(cl.lo[0]):.2f}-{float(cl.hi[0]):.2f}"))
    print(pd.DataFrame(rows, columns=["window", "feature", "n_strata", "case_mean", "ctrl_mean", "%cases>ctrl", "p_perm", "OR/SD(log1p)", "CI"]).to_string(index=False))
    print("\n== E. Lặp lại trên 14 ngày (OR mỗi 1 độ lệch chuẩn của log1p, conditional logit)")
    d = out[2].copy()

    def run(sub, name, want=None):
        res = []
        for v in ["sess", "col_sess", "col_min"]:
            s = sub.copy()
            s["z"] = fk.zscore(np.log1p(s[v]))
            try:
                cl = fk.cond_logit(s, ["z"])
                res.append(f"{v}: OR {float(cl.OR[0]):.2f} ({float(cl.lo[0]):.2f}-{float(cl.hi[0]):.2f}) n_case={int((s.role == 'case').sum())}")
                if want and v == "col_min":
                    chk(want[0] + ": OR", round(float(cl.OR[0]), 2), want[1], 0.005)
                    chk(want[0] + ": cận dưới", round(float(cl.lo[0]), 2), want[2], 0.005)
                    chk(want[0] + ": cận trên", round(float(cl.hi[0]), 2), want[3], 0.005)
                    chk(want[0] + ": n ca", int((s.role == "case").sum()), want[4])
            except Exception:
                res.append(f"{v}: n/a")
        print(f"{name:42s}", " | ".join(res))

    run(d, "ALL")
    run(d[d.anchor_time < "2026-09-15"], "tách thời gian: tắt trước 15/09")
    run(d[d.anchor_time >= "2026-09-15"], "tách thời gian: tắt từ 15/09")
    run(d[d.plan == "monthly"], "chỉ gói tháng")
    run(d[d.plan.isin(["yearly", "yearly_offer"])], "chỉ gói năm")
    run(d[d.is_first_period], "chỉ kỳ đầu")
    run(d[~d.is_first_period], "chỉ các kỳ sau", want=("§4: các kỳ sau kỳ đầu, phút tô 14 ngày", 0.79, 0.52, 1.20, 35))
    run(d[d.anchor_elapsed_h >= 24], "bỏ neo <24h sau đầu kỳ")
    hv = d.groupby("uid").sess.sum()
    cut = hv.quantile(.95)
    keep = d[~d.uid.isin(hv[hv > cut].index)]
    run(keep, "bỏ 5% người dùng nhiều nhất")


def part_d():
    """Mốc 24 giờ trên người mua mới: ai tắt trong ngày 1–7 sau khi đã ở lại qua 24 giờ (cổng mua, thời gian từ lúc cài)."""
    from scipy import stats
    con = _con()
    B = pd.read_parquet(fk.PQ / "buyers.parquet")
    B = B[B.uid.notna()].copy()
    B["uid"] = B.uid.astype("int64")
    B["CENS"] = pd.Timestamp("2026-10-05 17:50:40")
    con.register("b", B[["otx", "uid", "buy_time", "plan_first"]])
    q = """
SELECT b.otx,
  COUNT(DISTINCT CASE WHEN g.ts>b.buy_time AND g.ts<=b.buy_time+INTERVAL 24 HOUR THEN g.ga_session_id END) post_sess24,
  COUNT(CASE WHEN g.event_name='color_fm_session_end' AND g.ts>b.buy_time AND g.ts<=b.buy_time+INTERVAL 24 HOUR THEN 1 END) post_col24,
  SUM(CASE WHEN g.event_name='color_fm_session_end' AND g.ts>b.buy_time AND g.ts<=b.buy_time+INTERVAL 24 HOUR THEN COALESCE(g.duration_seconds,0) END)/60.0 post_colmin24,
  COUNT(CASE WHEN g.event_name='paywall_scr_view' AND g.ts>b.buy_time+INTERVAL 5 MINUTE AND g.ts<=b.buy_time+INTERVAL 24 HOUR THEN 1 END) post_paywall24,
  COUNT(CASE WHEN g.ts>b.buy_time AND g.ts<=b.buy_time+INTERVAL 1 HOUR THEN 1 END) post_ev1h,
  COUNT(CASE WHEN g.ts>b.buy_time+INTERVAL 5 MINUTE AND g.ts<=b.buy_time+INTERVAL 24 HOUR THEN 1 END) post_ev24,
  COUNT(CASE WHEN g.event_name='paywall_scr_view' AND g.ts<=b.buy_time AND g.ts>b.buy_time-INTERVAL 7 DAY THEN 1 END) pre_paywall_views,
  COUNT(CASE WHEN g.event_name='color_fm_session_end' AND g.ts<=b.buy_time AND g.ts>b.buy_time-INTERVAL 7 DAY THEN 1 END) pre_col7,
  MIN(CASE WHEN g.event_name='paywall_scr_view' AND g.ts<=b.buy_time AND g.ts>b.buy_time-INTERVAL 7 DAY THEN g.ts END) first_pw
FROM b LEFT JOIN ga_slim g ON g.uid=b.uid AND g.ts>b.buy_time-INTERVAL 7 DAY AND g.ts<=b.buy_time+INTERVAL 24 HOUR GROUP BY 1"""
    F = con.execute(q).df()
    gate = con.execute("""SELECT b.otx, ANY_VALUE(g.p_paywall_source) gate, ANY_VALUE(g.dev_cat) dev, ANY_VALUE(g.app_ver) ver FROM b JOIN ga_slim g ON g.uid=b.uid AND g.event_name='paywall_payment_complete' AND ABS(epoch(g.ts)-epoch(b.buy_time))<=300 GROUP BY 1""").df()
    D = B.merge(F, on="otx", how="left").merge(gate, on="otx", how="left").merge(pd.read_parquet(fk.PQ / "user_dim.parquet")[["uid", "country", "created_at", "has_email"]], on="uid", how="left")
    D["hrs_install_to_buy"] = (D.buy_time - D.created_at).dt.total_seconds() / 3600
    D["gate2"] = D.gate.fillna("(no GA match)")
    D["us"] = (D.country == "us").astype(int)
    D["used_1h"] = (D.post_ev1h > 0).astype(int)
    D["used_24h"] = (D.post_ev24 > 0).astype(int)
    D["col_24h"] = (D.post_col24 > 0).astype(int)
    D["fast_buy_1h"] = (D.hrs_install_to_buy <= 1).astype(int)
    D["paywall_after"] = (D.post_paywall24 > 0).astype(int)
    print("== F. Người mua mới: mốc 24 giờ")
    print("buyers", len(D), "| có khớp sự kiện mua GA4", int(gate.shape[0]))
    chk("§4: người mua mới có liên kết người dùng", len(D), 385)
    L = D[(D.obs_h >= 168) & ~((D.turned_off_first) & (D.off_after_h <= 24))].copy()
    L["y"] = ((L.turned_off_first) & (L.off_after_h > 24) & (L.off_after_h <= 168)).astype(int)
    print("mốc 24h: n=", len(L), "số lần tắt ngày 1–7 =", int(L.y.sum()), "| tỉ lệ", round(100 * L.y.mean(), 1), "%")
    chk("§4: người mua đủ 7 ngày quan sát còn bật sau 24 giờ", len(L), 282)
    chk("§4: số lần tắt từ 24 giờ trở đi trong nhóm đó", int(L.y.sum()), 19)
    rows = []
    for f in ["used_24h", "col_24h", "paywall_after", "us", "fast_buy_1h", "has_email"]:
        e = L[f].fillna(0).astype(int)
        a = int(((e == 1) & (L.y == 1)).sum()); n1 = int((e == 1).sum()); c = int(((e == 0) & (L.y == 1)).sum()); n0 = int((e == 0).sum())
        if n1 >= 5 and n0 >= 5:
            p = stats.fisher_exact([[a, n1 - a], [c, n0 - c]])[1]
            rows.append((f, n1, round(100 * a / n1, 1), n0, round(100 * c / n0, 1), f"{p:.3f}"))
    print(pd.DataFrame(rows, columns=["feature=1", "n1", "off%", "n0", "off% (feature=0)", "fisher p"]).to_string(index=False))
    print(L.groupby("plan_first").agg(n=("y", "size"), ev=("y", "sum")).to_dict())
    g = L.groupby("gate2").agg(n=("y", "size"), ev=("y", "sum"))
    g["rate%"] = (100 * g.ev / g.n).round(1)
    print(g.sort_values("n", ascending=False).head(8))
    for f in ["post_colmin24", "post_sess24", "hrs_install_to_buy", "pre_paywall_views", "pre_col7"]:
        s = L[f].fillna(0)
        r = stats.mannwhitneyu(s[L.y == 1], s[L.y == 0], alternative="two-sided")
        print(f"{f:22s} trung vị tắt=1: {s[L.y == 1].median():.1f} (n={int(L.y.sum())}) vs tắt=0: {s[L.y == 0].median():.1f} | MWU p={r.pvalue:.3f}")
    nu = D[(D.obs_h >= 168)].copy()
    nu["never24"] = (nu.post_ev24 == 0)
    print("\nngười mua KHÔNG có sự kiện app từ phút thứ 5 đến giờ thứ 24 sau khi trả tiền:", round(100 * nu.never24.mean(), 1), "% (n=", len(nu), ")")
    for flag, g2 in nu.groupby("never24"):
        print(f"  never_used_24h={flag}: n={len(g2)} tắt trong 7 ngày: {int(((g2.turned_off_first) & (g2.off_after_h <= 168)).sum())} ({100 * ((g2.turned_off_first) & (g2.off_after_h <= 168)).mean():.1f}%)  tắt trong 24 giờ đầu: {int(((g2.turned_off_first) & (g2.off_after_h <= 24)).sum())}")
    e = D[D.turned_off_first & (D.off_after_h <= 24)]
    chk("§4: số lần tắt trong 24 giờ đầu kể từ lúc mua", len(e), 40)
    print("\nngười tắt trong 24 giờ đầu n=", len(e), "| dùng app trong 1 giờ sau khi mua:", round(100 * e.used_1h.mean(), 1), "%; người không tắt (obs>=24h):", round(100 * D[(~(D.turned_off_first & (D.off_after_h <= 24))) & (D.obs_h >= 24)].used_1h.mean(), 1), "%")
    CACHE["buyers"] = D


def part_e():
    """Mẫu nội dung (tranh premium, hoàn thành, số chủ đề, độ mới, tô lại) của ca tắt vs đối chứng, đã chỉnh theo khối lượng."""
    A = pd.read_parquet(fk.PQ / "anchors.parquet")
    act = pd.read_parquet(fk.PQ / "actions.parquet")
    act["cat1"] = act.cats.fillna("").str.split(",").str[0]
    rows = []
    acts = {u: g.sort_values("ts") for u, g in act.groupby("uid")}
    for r in A.itertuples():
        g = acts.get(r.uid)
        if g is None:
            rows.append((r.anchor_id, 0, 0, np.nan, np.nan, 0, np.nan, np.nan, np.nan))
            continue
        w = g[(g.ts <= r.anchor_time) & (g.ts > r.anchor_time - pd.Timedelta(days=30))]
        st = w[w.status == "started"]
        co = w[w.status == "completed"]
        n = len(st)
        prem = st.is_premium.mean() if n else np.nan
        ncat = st.cat1.nunique() if n else 0
        nov = ((st.ts - st.pic_created).dt.days <= 30).mean() if n else np.nan
        comp = len(co) / n if n else np.nan
        rep = 1 - st.picture_id.nunique() / n if n else np.nan
        rows.append((r.anchor_id, n, len(co), prem, comp, ncat, nov, rep, st.picture_id.nunique() if n else 0))
    F = pd.DataFrame(rows, columns=["anchor_id", "starts30", "comp30", "prem_share", "comp_ratio", "n_cats", "novel_share", "repeat_share", "distinct_pics"])
    D = A.merge(F, on="anchor_id")
    D["lv"] = np.log1p(D.starts30)
    print("== G. Mẫu nội dung 30 ngày trước lúc tắt (bảng lượt tô của DB)")
    print("n anchors", len(D), "| anchors có >=1 lượt bắt đầu trong 30 ngày: ca tắt", int(((D.role == "case") & (D.starts30 > 0)).sum()), "đối chứng", int(((D.role == "control") & (D.starts30 > 0)).sum()))
    res = []
    for v in ["starts30", "comp30", "distinct_pics"]:
        r = fk.paired_case_vs_controls(D, v, n_perm=3000)
        res.append((v, "all", r["n_strata"], round(r["mean_case"], 2), round(r["mean_ctrl"], 2), f"{r['p_perm_signflip']:.2g}"))
    H = D[D.starts30 >= 3].copy()
    ok = H.groupby("case_id").role.agg(lambda s: (s == "case").any() and (s == "control").any())
    H = H[H.case_id.isin(ok[ok].index)]
    want = {"prem_share": 0.91, "comp_ratio": 1.04, "n_cats": 1.06, "novel_share": 0.97, "repeat_share": 1.00}
    for v in ["prem_share", "comp_ratio", "n_cats", "novel_share", "repeat_share"]:
        r = fk.paired_case_vs_controls(H, v, n_perm=3000)
        H["z"] = fk.zscore(H[v])
        H["lvz"] = fk.zscore(H.lv)
        try:
            cl = fk.cond_logit(H.dropna(subset=["z"]), ["z", "lvz"])
            orr = f"{float(cl.OR[0]):.2f} ({float(cl.lo[0]):.2f}-{float(cl.hi[0]):.2f}) p={float(cl.p[0]):.2g}"
            chk(f"§4: {v}, OR mỗi 1 độ lệch chuẩn đã chỉnh theo khối lượng", round(float(cl.OR[0]), 2), want[v], 0.005)
        except Exception:
            orr = "n/a"
        res.append((v, ">=3 starts", r["n_strata"], round(r["mean_case"], 2), round(r["mean_ctrl"], 2), f"{r['p_perm_signflip']:.2g} | adj-for-volume OR/SD {orr}"))
    print(pd.DataFrame(res, columns=["feature", "pop", "n_strata", "case", "control", "p / adjusted"]).to_string(index=False))


def part_f():
    """Ma sát kỹ thuật và màn hình: crash, cài đặt, cập nhật, paywall, intro offer, cộng đồng, quà, color peek."""
    con = _con()
    q = """
WITH a AS (SELECT * FROM anchors WHERE anchor_time - INTERVAL 14 DAY >= TIMESTAMP '2026-08-21')
SELECT a.anchor_id,a.case_id,a.role,a.plan,a.is_first_period,
  COUNT(CASE WHEN g.event_name='app_exception' THEN 1 END) crash14,
  COUNT(CASE WHEN g.event_name='paywall_scr_view' AND g.ts>a.anchor_time-INTERVAL 7 DAY THEN 1 END) paywall7,
  COUNT(CASE WHEN g.event_name IN ('paywall_intro_offer_shown','intro_offer_floating_click') AND g.ts>a.anchor_time-INTERVAL 7 DAY THEN 1 END) intro7,
  COUNT(CASE WHEN g.event_name LIKE 'setting_%' AND g.ts>a.anchor_time-INTERVAL 7 DAY THEN 1 END) setting7,
  COUNT(CASE WHEN g.event_name='setting_scr_view' AND g.ts>a.anchor_time-INTERVAL 60 MINUTE THEN 1 END) settingview60m,
  COUNT(CASE WHEN g.event_name IN ('app_update','os_update') THEN 1 END) update14,
  COUNT(CASE WHEN g.event_name LIKE 'community_%' AND g.ts>a.anchor_time-INTERVAL 14 DAY THEN 1 END) community14,
  COUNT(CASE WHEN g.event_name IN ('picture_gift_click') THEN 1 END) giftclick14,
  COUNT(CASE WHEN g.event_name='color_peek_scr_view' THEN 1 END) peek14
FROM a LEFT JOIN ga_slim g ON g.uid=a.uid AND g.ts>a.anchor_time-INTERVAL 14 DAY AND g.ts<=a.anchor_time GROUP BY 1,2,3,4,5"""
    d = con.execute(q).df()
    d["y"] = (d.role == "case").astype(int)
    res = []
    share = {}
    for v in ["crash14", "paywall7", "intro7", "setting7", "update14", "community14", "giftclick14", "peek14"]:
        r = fk.paired_case_vs_controls(d, v, n_perm=3000)
        e = d.assign(e=(d[v] > 0).astype(int))
        orr, lo, hi, p = fk.mh_odds_ratio(e, "e", "y", "case_id")
        sc, sk = 100 * (e[e.role == "case"].e.mean()), 100 * (e[e.role == "control"].e.mean())
        share[v] = (round(sc), round(sk))
        res.append((v, r["n_strata"], round(r["mean_case"], 2), round(r["mean_ctrl"], 2), f"{sc:.0f}% vs {sk:.0f}%", f"{orr:.2f} ({lo:.2f}-{hi:.2f})", f"{r['p_perm_signflip']:.2g}"))
    print("== H. Ma sát và màn hình trong 14 / 7 ngày trước lúc tắt")
    print(pd.DataFrame(res, columns=["feature(14d or 7d before)", "n_strata", "mean case", "mean ctrl", "any use: case vs ctrl", "MH OR (any)", "p (count, perm)"]).to_string(index=False))
    chk("§4: crash, ca tắt %", share["crash14"][0], 1)
    chk("§4: crash, đối chứng %", share["crash14"][1], 1)
    chk("§4: vào màn Cài đặt, ca tắt %", share["setting7"][0], 15)
    chk("§4: vào màn Cài đặt, đối chứng %", share["setting7"][1], 15)
    chk("§4: xem paywall, ca tắt %", share["paywall7"][0], 32)
    chk("§4: xem paywall, đối chứng %", share["paywall7"][1], 24)
    print("xem màn Cài đặt trong 60 phút trước lúc tắt: ca tắt", int(d[d.role == "case"].settingview60m.gt(0).sum()), "trên", int((d.role == "case").sum()))
    q2 = """
SELECT a.anchor_id, a.role, g.event_name, g.p_firebase_screen scr, epoch(a.anchor_time-g.ts)/60 mins
FROM anchors a JOIN ga_slim g ON g.uid=a.uid AND g.ts<=a.anchor_time AND g.ts>a.anchor_time-INTERVAL 60 MINUTE
WHERE a.is_first_period AND a.anchor_elapsed_h<24"""
    e = con.execute(q2).df()
    ec = e[e.role == "case"]
    ek = e[e.role == "control"]
    print("\nlần tắt trong 24 giờ đầu: sự kiện trong 60 phút trước lúc tắt (số ca có sự kiện =", ec.anchor_id.nunique(), "):")
    fam = lambda s: s.map(fk.family)  # noqa: E731
    t = pd.DataFrame({"cases_share%": (fam(ec.event_name).value_counts(normalize=True) * 100).round(1), "ctrl_share%": (fam(ek.event_name).value_counts(normalize=True) * 100).round(1)}).fillna(0)
    print(t.sort_values("cases_share%", ascending=False).head(8))
    last = ec.sort_values("mins").groupby("anchor_id").head(1)
    print("sự kiện cuối trước lúc tắt (top):", last.event_name.value_counts().head(8).to_dict())
    med = round(last.mins.median(), 1)
    print("số phút giữa sự kiện cuối và lúc tắt: trung vị", med, "p25", round(last.mins.quantile(.25), 1), "p75", round(last.mins.quantile(.75), 1))
    chk("§4: trung vị phút từ sự kiện cuối đến lúc tắt (trong 24 giờ đầu; KB ghi khoảng 1 phút)", med, 1.0, 0.15)
    print("lần tắt có sự kiện paywall_* trong 60 phút trước:", int(ec[ec.event_name.str.startswith("paywall_")].anchor_id.nunique()), "trên", ec.anchor_id.nunique())


def part_g():
    """Giả thuyết cổng mua `app_bar`, mua sau cài >=24 giờ, >=5 lượt xem paywall; tỉ lệ bỏ kỳ theo gói và thâm niên."""
    from scipy import stats
    if "buyers" not in CACHE:
        part_d()
    D = CACHE["buyers"]
    L = D[(D.obs_h >= 168) & ~((D.turned_off_first) & (D.off_after_h <= 24))].copy()
    L["y"] = ((L.turned_off_first) & (L.off_after_h > 24) & (L.off_after_h <= 168)).astype(int)
    L["appbar"] = (L.gate == "app_bar").astype(int)
    L["slow"] = (L.hrs_install_to_buy >= 24).astype(int)
    L["pw5"] = (L.pre_paywall_views >= 5).astype(int)
    print("== I. Giả thuyết (chưa hiệu chỉnh nhiều phép thử)")
    print("nhóm mốc", len(L), "số lần tắt", int(L.y.sum()))
    for f, lab in [("appbar", "cổng mua = app_bar"), ("slow", "mua >=24h sau khi cài"), ("pw5", ">=5 lượt xem paywall trong 7 ngày trước khi mua")]:
        a = int(((L[f] == 1) & (L.y == 1)).sum()); n1 = int((L[f] == 1).sum()); c = int(((L[f] == 0) & (L.y == 1)).sum()); n0 = int((L[f] == 0).sum())
        p = stats.fisher_exact([[a, n1 - a], [c, n0 - c]])[1]
        e = L.rename(columns={f: "e"})
        orr, lo, hi, pm = fk.mh_odds_ratio(e, "e", "y", "plan_first")
        print(f"{lab:42s} {a}/{n1} ({100 * a / n1:.1f}%) vs {c}/{n0} ({100 * c / n0:.1f}%) | Fisher p={p:.4f} | MH OR theo gói {orr:.2f} ({lo:.2f}-{hi:.2f})")
        if f == "appbar":
            chk("§4: cổng app_bar tắt/số người", (a, n1), (9, 46))
            chk("§4: cổng app_bar, tỉ lệ %", round(100 * a / n1, 1), 19.6, 0.05)
            chk("§4: nhóm còn lại, tỉ lệ %", round(100 * c / n0, 1), 4.2, 0.05)
            chk("§4: cổng app_bar, OR Mantel–Haenszel", (round(orr, 1), round(lo, 1), round(hi, 1)), (5.0, 1.9, 13.0))
        if f == "slow":
            chk("§4: mua >=24h sau cài, tỉ lệ %", round(100 * a / n1, 1), 12.2, 0.05)
            chk("§4: mua <24h sau cài, tỉ lệ %", round(100 * c / n0, 1), 4.2, 0.05)
            chk("§4: mua >=24h sau cài, OR Mantel–Haenszel", (round(orr, 1), round(lo, 1), round(hi, 1)), (3.2, 1.2, 8.3))
    print("người mua qua app_bar: tỉ lệ mua >=24h sau khi cài:", round(100 * L[L.appbar == 1].slow.mean()), "% so với nhóm khác", round(100 * L[L.appbar == 0].slow.mean()), "%; theo gói:", L[L.appbar == 1].plan_first.value_counts().to_dict())
    L["h2"] = (L.buy_time >= "2026-09-15").astype(int)
    for h, g in L[L.appbar == 1].groupby("h2"):
        print(f"  người mua qua app_bar {'từ 15/09' if h else 'trước 15/09'}: {int(g.y.sum())}/{len(g)} tắt ở ngày 1–7")
    print("tỉ lệ ở các cổng khác:", round(L[L.appbar == 0].y.mean() * 100, 1), "%")
    E = D[D.obs_h >= 168].copy()
    E["off7"] = ((E.turned_off_first) & (E.off_after_h <= 168)).astype(int)
    g = E.groupby("gate2").agg(n=("off7", "size"), off7=("off7", "sum"))
    g["%"] = (100 * g.off7 / g.n).round(1)
    print(g.sort_values("n", ascending=False).head(8).to_string())
    P = pd.read_parquet(fk.PQ / "periods.parquet")
    W0, W1 = pd.Timestamp("2026-08-25 05:43"), pd.Timestamp("2026-10-05 17:50:40")
    e = P[(P.exp >= W0) & (P.exp <= W1) & P.outcome.isin(["renewed", "lapsed_voluntary"])].copy()
    e["lapse"] = (e.outcome == "lapsed_voluntary").astype(int)
    e["tenure_m"] = ((e.exp - e.opd).dt.days / 30.4).round()
    print("\n== J. Tỉ lệ bỏ (huỷ chủ động) trong các kỳ đã kết thúc, theo gói và loại kỳ")
    t = e.groupby(["plan", "is_first_period"]).agg(n=("lapse", "size"), lapsed=("lapse", "sum"))
    t["lapse%"] = (100 * t.lapsed / t.n).round(1)
    print(t)
    m = e[(e.plan == "monthly")].copy()
    m["ten"] = pd.cut(m.tenure_m, [-1, 1, 2, 3, 5, 100], labels=["1", "2", "3", "4-5", "6+"])
    t = m.groupby("ten", observed=True).agg(n=("lapse", "size"), lapsed=("lapse", "sum"))
    t["lapse%"] = (100 * t.lapsed / t.n).round(1)
    t["CI"] = [f"{100 * a:.0f}-{100 * b:.0f}" for a, b in [fk.wilson(int(r.lapsed), int(r.n)) for r in t.itertuples()]]
    print(t)
    m1 = e[(e.plan == "monthly") & e.is_first_period].copy()
    m1["us"] = (m1.currency == "USD").astype(int)
    t = m1.groupby("us").agg(n=("lapse", "size"), lapsed=("lapse", "sum"))
    t["lapse%"] = (100 * t.lapsed / t.n).round(1)
    print("gói tháng kỳ đầu: USD(1) so với tiền khác(0):")
    print(t)
    w = e[(e.plan == "weekly")]
    print("gói tuần các kỳ sau: n", len(w), "bỏ", int(w.lapse.sum()))


def part_h():
    """Người mua gói tháng có kỳ đầu đã đóng trước ngày chốt: kết cục theo loại mua."""
    B = pd.read_parquet(fk.PQ / "buyers.parquet")
    P = pd.read_parquet(fk.PQ / "periods.parquet")
    m = B[(B.plan_first == "monthly") & B.first_period_closed]
    print("== K. Người mua gói tháng (INITIAL_BUY/RESUB) có kỳ đầu đóng trước 05/10: n", len(m))
    print(m.groupby(["buy_kind", "first_period_outcome"]).size())
    e = P[(P.plan == "monthly") & P.is_first_period & (P.exp >= "2026-08-25 05:43") & (P.exp <= "2026-10-05 17:50:40")]
    print("\ntất cả kỳ đầu gói tháng kết thúc trong cửa sổ, theo cách lần đầu thấy và kết cục:")
    print(e.groupby(["first_seen_kind", "outcome"]).size().unstack(fill_value=0))
    b = e[e.first_seen_kind == "buy"]
    print("chỉ INITIAL_BUY (thấy lúc mua trong cửa sổ): n", len(b), "gia hạn", int((b.outcome == "renewed").sum()), "huỷ chủ động", int((b.outcome == "lapsed_voluntary").sum()), "lỗi thanh toán", int(b.outcome.isin(["lapsed_billing", "billing_retry_open"]).sum()))
    x = e[e.first_seen_kind != "buy"]
    print("còn lại (lần đầu thấy là sự kiện loại gia hạn/suy ra):", x.first_seen_kind.value_counts().to_dict(), "| tỉ lệ huỷ chủ động", round((x.outcome == "lapsed_voluntary").mean() * 100, 1))


def part_i():
    """Hai tuần trước lúc tắt: tuần 1 so với tuần 2, không tô lần nào trong 14 ngày (neo từ 04/09, đủ 14 ngày GA4)."""
    if "feats_7d" not in CACHE:
        part_c()
    a, b = CACHE["feats_7d"], CACHE["feats_14d"]
    m = b.merge(a[["anchor_id", "col_min", "col_sess", "sess"]], on="anchor_id", suffixes=("_14", "_7"))
    m = m[m.anchor_time >= pd.Timestamp("2026-09-04")]            # đủ 14 ngày GA4
    m["wk1_min"] = m.col_min_7
    m["wk2_min"] = (m.col_min_14 - m.col_min_7).clip(lower=0)
    m["wk1_sess"] = m.col_sess_7
    m["wk2_sess"] = (m.col_sess_14 - m.col_sess_7).clip(lower=0)
    print("== L. Khối lượng tô màu theo tuần trước lúc tắt; số tầng (ca tắt)", m[m.role == "case"].shape[0])
    for v, l in [("wk2_min", "phút tô, ngày 8-14 trước"), ("wk1_min", "phút tô, ngày 1-7 trước"), ("wk2_sess", "phiên tô, ngày 8-14 trước"), ("wk1_sess", "phiên tô, ngày 1-7 trước")]:
        r = fk.paired_case_vs_controls(m, v, n_perm=3000)
        m["z"] = fk.zscore(np.log1p(m[v]))
        cl = fk.cond_logit(m, ["z"])
        print(f"{l:34s} ca tắt {r['mean_case']:.1f} vs đối chứng {r['mean_ctrl']:.1f} | perm p={r['p_perm_signflip']:.2g} | OR/SD {float(cl.OR[0]):.2f} ({float(cl.lo[0]):.2f}-{float(cl.hi[0]):.2f})")
        if v == "wk1_min":
            chk("§4: phút tô 7 ngày trước, ca tắt", round(r["mean_case"], 1), 26.6, 0.05)
            chk("§4: phút tô 7 ngày trước, đối chứng", round(r["mean_ctrl"], 1), 52.6, 0.05)
            chk("§4: phút tô 7 ngày trước, OR mỗi 1 độ lệch chuẩn", (round(float(cl.OR[0]), 2), round(float(cl.lo[0]), 2), round(float(cl.hi[0]), 2)), (0.58, 0.44, 0.77))
        if v == "wk1_sess":
            chk("§4: phiên tô 7 ngày trước, ca tắt", round(r["mean_case"], 1), 5.2, 0.05)
            chk("§4: phiên tô 7 ngày trước, đối chứng", round(r["mean_ctrl"], 1), 9.2, 0.05)
    m["z2"] = fk.zscore(np.log1p(m.wk2_min))
    m["z1"] = fk.zscore(np.log1p(m.wk1_min))
    cl = fk.cond_logit(m, ["z2", "z1"])
    print(cl[["feature", "OR", "lo", "hi", "p"]].round(3).to_string(index=False))
    z2 = cl[cl.feature == "z2"].iloc[0]
    chk("§4: ngày 8–14, OR đã chỉnh theo tuần cuối", (round(float(z2.OR), 2), round(float(z2.lo), 2), round(float(z2.hi), 2)), (0.89, 0.69, 1.15))
    m["zero14"] = ((m.col_sess_14 == 0)).astype(int)
    m["y"] = (m.role == "case").astype(int)
    zc, zk = round(100 * m[m.role == "case"].zero14.mean()), round(100 * m[m.role == "control"].zero14.mean())
    mh = [round(x, 2) for x in fk.mh_odds_ratio(m.rename(columns={"zero14": "e"}), "e", "y", "case_id")]
    print("không tô lần nào trong 14 ngày: ca tắt", zc, "% vs đối chứng", zk, "%  MH OR", mh)
    chk("§4: không tô lần nào trong 14 ngày, ca tắt %", zc, 45)
    chk("§4: không tô lần nào trong 14 ngày, đối chứng %", zk, 41)
    chk("§4: không tô lần nào trong 14 ngày, OR Mantel–Haenszel", tuple(mh[:3]), (1.62, 1.02, 2.58))
    act = m[m.col_sess_14 > 0]
    ok = act.groupby("case_id").role.agg(lambda s: (s == "case").any() and (s == "control").any())
    act = act[act.case_id.isin(ok[ok].index)]
    r = fk.paired_case_vs_controls(act, "col_min_14", n_perm=3000)
    print("trong nhóm có tô màu trong 14 ngày: số tầng", r["n_strata"], "ca tắt", round(r["mean_case"], 1), "đối chứng", round(r["mean_ctrl"], 1), "perm p", f"{r['p_perm_signflip']:.2g}")


# --------------------------------------------------------------------------------------------------------------------
def _csv(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def part_j():
    """Đếm lại ngày 28/10/2026 từ gói dữ liệu: thông báo store (AUTO_RENEW_DISABLED) và nhóm người mua lần đầu."""
    rows = _csv(paths.DATA / "f1a_webhooks.csv")
    print("== M. Thông báo giao dịch của store (25/08–05/10/2026)")
    off = [r for r in rows if r["nsub"] == "AUTO_RENEW_DISABLED" and r["platforms"] == "ios"]
    byp = collections.Counter(r["product_id"] for r in off)
    print("iOS AUTO_RENEW_DISABLED", len(off), dict(byp))
    chk("§3: iOS AUTO_RENEW_DISABLED", len(off), 199)
    chk("§3: ... gói tháng / năm / yearly_offer / tuần", (byp["artasy_sub_monthly"], byp["artasy_sub_yearly"], byp["artasy_sub_yearly_offer"], byp["artasy_sub_weekly"]), (112, 43, 34, 10))

    def ms(x):
        return dt.datetime.fromtimestamp(int(x) / 1000, dt.timezone.utc).replace(tzinfo=None) if x else None

    bk = collections.Counter()
    n = 0
    for r in off:
        pm, sg, ex = ms(r["sti_purchase_ms"]), ms(r["signed_ms"]), ms(r["sti_expires_ms"])
        if not (pm and sg and ex):
            continue
        h = (sg - pm).total_seconds() / 3600
        left = (ex - sg).total_seconds() / 3600
        if h < 1:
            b = "<1h"
        elif h < 24:
            b = "1-24h"
        elif h < 72:
            b = "day2-3"
        elif left <= 48:
            b = "last48h"
        else:
            b = "mid"
        bk[b] += 1
        n += 1
    pct = {k: round(100 * v / n) for k, v in bk.items()}
    print("vị trí trong chu kỳ lúc tắt (n=%d):" % n, pct)
    chk("§3: dưới 1 giờ / 1–24 giờ / ngày 2–3 / giữa chu kỳ / 48 giờ cuối (%)", (pct["<1h"], pct["1-24h"], pct["day2-3"], pct["mid"], pct["last48h"]), (14, 9, 11, 60, 6))
    byd = collections.Counter(r["event_time"][:10] for r in rows)
    offd = collections.Counter(r["event_time"][:10] for r in rows if r["nsub"] == "AUTO_RENEW_DISABLED")
    print("\nsố thông báo và số lần tắt theo ngày quanh 22/09:")
    for d in sorted(byd):
        if "2026-09-20" <= d <= "2026-09-24":
            print(" ", d, byd[d], offd.get(d, 0))
    vals = sorted(byd.values())
    print("trung vị thông báo mỗi ngày", vals[len(vals) // 2], "nhỏ nhất", vals[0], "số ngày", len(byd))
    chk("§3: thông báo ngày 22/09 (số dòng, số lần tắt)", (byd["2026-09-22"], offd.get("2026-09-22", 0)), (14, 0))
    chk("§3: trung vị thông báo mỗi ngày", vals[len(vals) // 2], 28)
    # nhóm người mua lần đầu
    rows = _csv(paths.DATA / "panel_buyers.csv")

    def f(x):
        try:
            return float(x)
        except Exception:
            return None

    buy = [r for r in rows if r["buy_kind"] == "buy"]
    print("\n== N. Người mua lần đầu iOS 25/08–05/10 (INITIAL_BUY):", len(buy))
    chk("§3: số người mua lần đầu", len(buy), 365)

    def stat(sel, h):
        k = sum(1 for r in sel if f(r["off_after_h"]) is not None and f(r["off_after_h"]) <= h)
        return k, len(sel)

    for h in (1, 24, 168):
        k, n = stat(buy, h)
        print(f"  tất cả    <= {h:>3}h: {k}/{n} = {100 * k / n:.1f}%")
        for lab, fl in (("tháng", lambda r: r["plan_first"] == "monthly"), ("yearly", lambda r: r["product_first"] == "artasy_sub_yearly"), ("yearly_offer", lambda r: r["product_first"] == "artasy_sub_yearly_offer")):
            k2, n2 = stat([r for r in buy if fl(r)], h)
            print(f"  {lab:12s}<= {h:>3}h: {k2}/{n2} = {100 * k2 / n2:.1f}%")
    k1, n1 = stat(buy, 1)
    k24, n24 = stat(buy, 24)
    k7, n7 = stat(buy, 168)
    chk("§3: người mua mới tắt trong 1 giờ / 24 giờ / 7 ngày (%)", (round(100 * k1 / n1, 1), round(100 * k24 / n24, 1), round(100 * k7 / n7, 1)), (6.6, 9.9, 15.6))
    for lab, fl, w in (("tháng", lambda r: r["plan_first"] == "monthly", (15, 145)), ("yearly", lambda r: r["product_first"] == "artasy_sub_yearly", (4, 34)), ("yearly_offer", lambda r: r["product_first"] == "artasy_sub_yearly_offer", (17, 186))):
        chk(f"§3: {lab}, tắt trong 24 giờ (số, mẫu)", stat([r for r in buy if fl(r)], 24), w)
    sel = [r for r in buy if r["buy_time"][:10] <= "2026-09-28"]
    print("  --- người mua đến 28/09 (đủ 7 ngày quan sát) ---", len(sel))
    chk("§3: người mua đến 28/09", len(sel), 301)
    for lab, fl, w in (("tháng", lambda r: r["plan_first"] == "monthly", (22, 119)), ("yearly", lambda r: r["product_first"] == "artasy_sub_yearly", (6, 33)), ("yearly_offer", lambda r: r["product_first"] == "artasy_sub_yearly_offer", (21, 149))):
        k2, n2 = stat([r for r in sel if fl(r)], 168)
        print(f"  {lab:12s}<= 168h: {k2}/{n2} = {100 * k2 / n2:.1f}%")
        chk(f"§3: {lab}, tắt trong 7 ngày, người mua đến 28/09 (số, mẫu)", (k2, n2), w)


def part_k():
    """Kiểm liên kết user: user_id của GA4 khớp user.id của DB theo giao dịch mua trong ±180 giây."""
    g = pd.read_csv(paths.DATA / "g3_purchase_events.csv", dtype=str)
    g["t"] = pd.to_datetime(pd.to_numeric(g.event_timestamp), unit="us")
    S = pd.read_csv(paths.DATA / "panel_subs.csv")
    S["buy_time"] = pd.to_datetime(S.buy_time)
    ok = S[S.new_in_window & S.uid.notna()].copy()
    hit = agree = 0
    for _, r in ok.sample(120, random_state=1).iterrows():
        c = g[(g.product_id == r.product_first) & ((g.t - r.buy_time).abs() <= pd.Timedelta(seconds=180)) & (g.user_id.notna())]
        u = c.user_id.dropna().unique()
        if len(u) == 1:
            hit += 1
            agree += (str(int(r.uid)) == u[0])
    print("== O. Kiểm liên kết user (mẫu 120 giao dịch đã biết user): khớp duy nhất", hit, "đồng ý", agree)
    chk("§4: giao dịch khớp user_id GA4 với user.id DB trong ±180 giây (khớp / thử)", (agree, hit), (108, 108))


PARTS = {"A": part_a, "B": part_b, "C": part_c, "D": part_d, "E": part_e, "F": part_f, "G": part_g, "H": part_h, "I": part_i, "J": part_j, "K": part_k}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--part", default="A,B,C,D,E,F,G,H,I,J,K", help="các phần cần chạy, cách nhau bằng dấu phẩy")
    a = ap.parse_args()
    for k in a.part.split(","):
        k = k.strip().upper()
        if k in PARTS:
            print("\n" + "#" * 8, "phần", k, "#" * 8)
            PARTS[k]()
    print("\n" + "=" * 100)
    print(f"{'mục KB':92s} | {'tính lại':>22s} | {'KB':>16s} | khớp?")
    bad = 0
    for label, got, want, tol in CHECKS:
        if isinstance(got, tuple):
            okk = len(got) == len(want) and all(abs(x - y) <= tol for x, y in zip(got, want))
        else:
            okk = abs(got - want) <= tol
        bad += (not okk)
        print(f"{label[:92]:92s} | {str(got):>22s} | {str(want):>16s} | {'khớp' if okk else 'LỆCH'}")
    print(f"\n{len(CHECKS)} số đã kiểm, {bad} lệch")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
