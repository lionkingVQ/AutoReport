"""Hiệu quả từng thay đổi ASA (May–Nov 2026) và ASO (Mar–Nov 2026). Read-only."""
import os, glob, json, pandas as pd, numpy as np
ROOT = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main"
R = ROOT + r"\products\HA\Raw Data"
OUTD = ROOT + r"\docs\analysis\hanzii-asa-aso-2026-05-11"
LOG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "chg.txt"), "w", encoding="utf-8")
def P(*a): print(*a, file=LOG)
pd.set_option("display.width", 300); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 800); pd.set_option("display.max_colwidth", 60)
END = pd.Timestamp("2026-11-27"); W = 14
# ================= ASA
a = pd.read_csv(sorted(glob.glob(R + r"\UA\Paid Ads\Cleaned\asa_campaign_daily_usd_HA_2025-01-01_2026-11-2*.csv"))[-1], parse_dates=["date"])
a = a[(a.date >= "2026-04-01") & (a.date <= END)]
ch = pd.concat([pd.read_csv(f) for f in glob.glob(R + r"\UA\Paid Ads\ASA\asa_change_history_173550_HA_*.csv")]).drop_duplicates()
ch["date"] = pd.to_datetime(ch.event_date); ch["mk"] = ch.campaign_name.str[:2]
NOISE = {"busPublishedTime", "modifiedUserId", "creationTime", "systemStatus", "systemStatusReasons", "name", "bidStrategy.bidCurrency", "dailyBudget.value.currency",
         "campaign_bidStrategyType"} | {f for f in ch.field.unique() if str(f).startswith("invoiceDetail")}
c = ch[~ch.field.isin(NOISE)].copy()
def cls(r):
    e, t, f = r.entity_type, r.event_type, str(r.field)
    if t == "UPDATE" and t != "" and r.entity_type == "Ad" and f == "systemStatus": return None
    if e == "Campaign":
        if t == "CREATE": return "Tạo campaign"
        if t == "DELETE": return "Xoá campaign"
        if f == "status": return "Bật campaign" if str(r.new_value) == "ENABLED" else "Tắt campaign"
        if f.startswith("dailyBudget"): return "Đổi budget"
        if f.startswith("bidStrategy"): return "Đổi chiến lược bid"
        if f.startswith("targeting"): return "Đổi targeting"
        if f == "startTime": return None
    if e == "AdGroup":
        if t == "CREATE": return "Thêm ad group"
        if f == "status": return "Bật ad group" if str(r.new_value) == "ENABLED" else "Tắt ad group"
        if f == "cpaGoal.amount": return "Đổi CPA goal"
        if f.startswith("bidStrategy"): return "Đổi chiến lược bid" if f in ("bidStrategy.type", "bidStrategy.goal") else "Đổi bid"
        if f.startswith("targeting") or f == "automatedKeywordsRequired": return "Đổi targeting"
        if f == "startTime": return None
    if e == "Keyword":
        if f == "bid.amount": return "Đổi bid"
        if t in ("CREATE",): return "Thêm keyword"
        if t == "DELETE" or (f == "status" and str(r.new_value) == "PAUSED"): return "Bớt keyword"
        if f == "status": return "Bật lại keyword"
    if e == "NegativeKeyword": return "Negative keyword"
    if e == "Ad": return "Đổi ad/CPP"
    return None
c["cls"] = c.apply(cls, axis=1); c = c.dropna(subset=["cls"])
# bid direction
def bdir(g):
    x = g[g.cls.isin(["Đổi bid", "Đổi budget", "Đổi CPA goal"])]
    try:
        o = pd.to_numeric(x.old_value, errors="coerce"); n = pd.to_numeric(x.new_value, errors="coerce")
        up = (n > o).sum(); dn = (n < o).sum()
        return f"↑{up}/↓{dn}" if up + dn else ""
    except Exception: return ""
ev = c.groupby(["mk", "campaign_id", "campaign_name", "date"]).apply(lambda g: pd.Series({
    "chg": "; ".join(f"{k}×{v}" for k, v in g.cls.value_counts().items()), "n": len(g), "dirn": bdir(g),
    "detail": "; ".join(sorted({f"{r.entity_name[:22]}:{r.field}:{str(r.old_value)[:14]}→{str(r.new_value)[:14]}" for r in g.itertuples()
                                 if r.cls in ("Đổi budget", "Đổi chiến lược bid", "Đổi CPA goal", "Tắt campaign", "Bật campaign", "Đổi targeting", "Tắt ad group", "Bật ad group")}))[:220]})).reset_index()
ev = ev[ev.mk.isin(["VN", "TH", "ID", "KR", "JP", "TW", "SG", "US"])]
P("events", len(ev), ev.groupby("mk").size().to_dict())
daily = a.groupby(["campaignId", "date"])[["spend", "installs", "totalNewDownloads", "impressions", "taps"]].sum()
mkd = a.groupby(["market", "date"])[["spend", "installs", "totalNewDownloads"]].sum()
def win(s, d0, d1):
    x = s.loc[d0:d1]; n = (d1 - d0).days + 1
    return x.sum() / n, x
rows = []
for r in ev.itertuples():
    d = r.date; pre0, pre1 = d - pd.Timedelta(days=W), d - pd.Timedelta(days=1); post0 = d + pd.Timedelta(days=1); post1 = min(d + pd.Timedelta(days=W), END)
    npost = (post1 - post0).days + 1
    if npost < 5:
        rows.append(dict(**r._asdict(), npost=max(npost, 0), verdict="Chưa đủ dữ liệu sau thay đổi")); continue
    cid = int(r.campaign_id)
    cd = daily.loc[cid] if cid in daily.index.get_level_values(0) else pd.DataFrame(columns=daily.columns)
    cd = cd.reindex(pd.date_range("2026-04-01", END)).fillna(0)
    p, q = cd.loc[pre0:pre1].sum(), cd.loc[post0:post1].sum()
    mkt = mkd.loc[r.mk].reindex(pd.date_range("2026-04-01", END)).fillna(0)
    mp, mq = mkt.loc[pre0:pre1].sum(), mkt.loc[post0:post1].sum()
    op, oq = mp - p, mq - q  # control = các campaign khác cùng thị trường
    f = lambda v, n: v / n
    inst_p, inst_q = p.installs / W, q.installs / npost
    cpa_p = p.spend / p.installs if p.installs else np.nan; cpa_q = q.spend / q.installs if q.installs else np.nan
    ocpa_p = op.spend / op.installs if op.installs else np.nan; ocpa_q = oq.spend / oq.installs if oq.installs else np.nan
    oinst = (oq.installs / npost) / (op.installs / W) - 1 if op.installs else np.nan
    dinst = inst_q / inst_p - 1 if inst_p else np.nan
    dcpa = cpa_q / cpa_p - 1 if cpa_p and not np.isnan(cpa_p) else np.nan
    docpa = ocpa_q / ocpa_p - 1 if ocpa_p and not np.isnan(ocpa_p) else np.nan
    did_inst = (1 + dinst) / (1 + oinst) - 1 if not np.isnan(dinst) and not np.isnan(oinst) else np.nan
    did_cpa = (1 + dcpa) / (1 + docpa) - 1 if not np.isnan(dcpa) and not np.isnan(docpa) else np.nan
    mk_inst = (mq.installs / npost) / (mp.installs / W) - 1 if mp.installs else np.nan
    mk_cpa = ((mq.spend / mq.installs) / (mp.spend / mp.installs) - 1) if mp.installs and mq.installs else np.nan
    # confounder: other change same campaign within post window (excluding same day), or same-market changes on big campaigns
    oth = ev[(ev.campaign_id == r.campaign_id) & (ev.date > d) & (ev.date <= post1)]
    conf = len(oth)
    rows.append(dict(**r._asdict(), npost=npost, spend_pre=p.spend / W, spend_post=q.spend / npost, inst_pre=inst_p, inst_post=inst_q, cpa_pre=cpa_p, cpa_post=cpa_q,
                     dinst=dinst, dcpa=dcpa, ctrl_dinst=oinst, ctrl_dcpa=docpa, did_inst=did_inst, did_cpa=did_cpa, mk_dinst=mk_inst, mk_dcpa=mk_cpa, conf_n=conf,
                     conf_dates=",".join(sorted({x.strftime("%d/%m") for x in oth.date}))))
E = pd.DataFrame(rows).drop(columns=["Index"], errors="ignore")
def verdict(r):
    if isinstance(r.get("verdict"), str): return r["verdict"]
    t = r["chg"]
    if "Tắt campaign" in t or "Xoá campaign" in t or "Tạo campaign" in t or ("Bật campaign" in t and r.spend_pre < 0.5):
        # đánh giá ở cấp thị trường
        di, dc = r.mk_dinst, r.mk_dcpa
    else:
        if r.spend_pre < 2 and r.spend_post < 2: return "Quá nhỏ để đánh giá"
        di, dc = r.did_inst, r.did_cpa
    if pd.isna(di) or pd.isna(dc): return "Không đo được"
    if dc <= -0.10 and di >= -0.10 or di >= 0.15 and dc <= 0.10: v = "Tốt"
    elif dc >= 0.10 and di <= 0.15 or di <= -0.15 and dc >= -0.10: v = "Xấu"
    else: v = "Trung tính"
    return v + (" (nhiễu: có thay đổi khác trong 14 ngày)" if r.conf_n > 0 else "")
E["verdict"] = E.apply(verdict, axis=1)
E["scope"] = np.where(E["chg"].str.contains("Tắt campaign|Xoá campaign|Tạo campaign"), "thị trường", "campaign vs đối chứng")
E = E.sort_values(["mk", "date"])
cols = ["mk", "date", "campaign_name", "chg", "dirn", "spend_pre", "spend_post", "inst_pre", "inst_post", "cpa_pre", "cpa_post", "did_inst", "did_cpa", "mk_dinst", "mk_dcpa", "conf_n", "verdict", "detail"]
E[cols].to_csv(os.path.join(OUTD, "09_asa_change_effects.csv"), index=False, encoding="utf-8-sig", float_format="%.3f")
for mk in ["VN", "TH", "ID", "KR", "SG", "JP", "TW", "US"]:
    x = E[E.mk == mk]
    if len(x): P(f"== {mk}\n", x[cols[1:]].round(3).to_string())
E["v0"] = E.verdict.str.split(" ").str[0]
P("== verdict by mk\n", pd.crosstab(E.mk, E.verdict).to_string())
# clean (unconfounded) by change class
E["cls1"] = E["chg"].str.split("×").str[0]
cl = E[E.verdict.isin(["Tốt", "Xấu", "Trung tính"])]
P("== unconfounded by first class\n", pd.crosstab([cl.mk, cl.cls1], cl.verdict).to_string())
allc = E[E.v0.isin(["Tốt", "Xấu", "Trung"])]
P("== all measurable by class (incl confounded)\n", pd.crosstab(allc.cls1, allc.v0).to_string())
P("== median DiD by class (measurable, campaign spend_pre>=2)\n", allc[allc.spend_pre >= 2].groupby("cls1")[["did_inst", "did_cpa"]].median().round(3).to_string())
# ================= ASO (ASC API = organic-only)
A = R + r"\UA\ASO\App Store Connect"
def build(metric, src):
    out = {}
    fs = glob.glob(os.path.join(A, metric, f"{metric}_iOS_{src}_api_*.csv"))
    parts = [pd.read_csv(f, parse_dates=["Date"]).set_index("Date") for f in fs]
    for mk in ["VN", "TH"]:
        cols = [d[mk] for d in parts if mk in d.columns]
        if cols: out[mk] = pd.concat(cols, axis=1).max(axis=1)
    return pd.DataFrame(out).sort_index()
SI, SP, SN = build("Impression", "StoreSearch"), build("ProductPageView", "StoreSearch"), build("Install", "StoreSearch")
BI, BN = build("Impression", "Browse"), build("Install", "Browse")
P("ASC ranges", SI.VN.dropna().index.min(), SI.VN.dropna().index.max(), "TH", SI.TH[SI.TH > 0].index.min() if "TH" in SI else None)
asa_mk = a.groupby(["market", "date"])["spend"].sum()
asa25 = pd.read_csv(sorted(glob.glob(R + r"\UA\Paid Ads\Cleaned\asa_campaign_daily_usd_HA_2025-01-01_2026-11-2*.csv"))[-1], parse_dates=["date"]).groupby(["market", "date"])["spend"].sum()
ASO = [("VN", "2026-03-19", "4.8.8: đổi toàn bộ keyword field (13 từ, bỏ 'learn,chinese,dictionary,viết,dịch,online,từ vựng'; thêm 'hoa,tra,phiên,vựng,luyện thi,nghe nói,phát âm,hội thoại') + mô tả 2450→1766 ký tự + promo text"),
       ("VN", "2026-03-22", "4.8.9: gỡ promo text"),
       ("VN", "2026-04-02", "4.9.3: thay 6/8 screenshot iPhone (từ ảnh #1)"),
       ("VN", "2026-07-27", "5.2.0: thêm promo text (voice / streak freeze)"),
       ("VN", "2026-08-02", "5.2.1: gỡ promo text"),
       ("VN", "2026-08-17", "5.2.3: đổi keyword field (thêm lại 'dịch,chinese,học,luyện,nghe,nói,viết,tiếng trung,dictionary'; bỏ 'hoa,tra,phiên,giao tiếp,phát âm,hội thoại,luyện thi') + mô tả 1766→2820 (HANZII AI, HSK 3.0)"),
       ("VN", "2026-08-27", "5.2.6: đảo thứ tự screenshot từ ảnh #2"),
       ("VN", "2026-09-18", "5.3.0: đảo thứ tự screenshot từ ảnh #3"),
       ("VN", "2026-10-23", "In-App Event Halloween (23/10–05/11)"),
       ("VN", "2026-11-06", "In-App Event Hanzii Hunter (06–30/11)"),
       ("TH", "2026-08-17", "5.2.3: đổi keyword field + mô tả 1537→2294"),
       ("TH", "2026-08-27", "5.2.6: đảo thứ tự screenshot"),
       ("TH", "2026-11-16", "In-App Event Loy Krathong (16–30/11)")]
def wsum(s, d0, d1):
    x = s.loc[d0:d1]; x = x[x > 0]
    return x.mean() if len(x) >= 4 else np.nan, len(x)
ar = []
for mk, ds, desc in ASO:
    d = pd.Timestamp(ds)
    # windows: pre 14d (d-14..d-1), post: d+1..d+14 (but promo windows short -> keep 14 to measure)
    pre0, pre1, post0, post1 = d - pd.Timedelta(days=W), d - pd.Timedelta(days=1), d + pd.Timedelta(days=1), min(d + pd.Timedelta(days=W), pd.Timestamp("2026-11-29"))
    r = dict(mk=mk, date=ds, change=desc)
    for nm, s in [("impr", SI[mk]), ("ppv", SP[mk]), ("inst", SN[mk]), ("browse_inst", BN[mk] if mk in BN else None)]:
        if s is None: continue
        v0, n0 = wsum(s, pre0, pre1); v1, n1 = wsum(s, post0, post1)
        r[f"{nm}_pre"], r[f"{nm}_post"] = v0, v1
        # YoY control: same calendar windows 2025
        o = pd.DateOffset(years=1)
        y0, _ = wsum(s, pre0 - o, pre1 - o); y1, _ = wsum(s, post0 - o, post1 - o)
        r[f"{nm}_chg"] = v1 / v0 - 1 if v0 else np.nan
        r[f"{nm}_ly_chg"] = y1 / y0 - 1 if y0 else np.nan
        r["n_pre"], r["n_post"] = n0, n1
    r["conv_pre"] = r["inst_pre"] / r["impr_pre"] if r.get("impr_pre") else np.nan; r["conv_post"] = r["inst_post"] / r["impr_post"] if r.get("impr_post") else np.nan
    r["conv_chg"] = r["conv_post"] / r["conv_pre"] - 1 if r["conv_pre"] else np.nan
    sp = asa_mk.loc[mk] if mk in asa_mk.index.get_level_values(0) else pd.Series(dtype=float)
    r["asa_pre"], r["asa_post"] = sp.loc[pre0:pre1].mean(), sp.loc[post0:post1].mean()
    def adj(k):
        c, l = r.get(f"{k}_chg"), r.get(f"{k}_ly_chg")
        return (1 + c) / (1 + l) - 1 if pd.notna(c) and pd.notna(l) else np.nan
    r["impr_adj"], r["inst_adj"] = adj("impr"), adj("inst")
    # conv ly
    try:
        o = pd.DateOffset(years=1)
        ci0 = wsum(SN[mk], pre0 - o, pre1 - o)[0] / wsum(SI[mk], pre0 - o, pre1 - o)[0]; ci1 = wsum(SN[mk], post0 - o, post1 - o)[0] / wsum(SI[mk], post0 - o, post1 - o)[0]
        r["conv_ly_chg"] = ci1 / ci0 - 1
    except Exception: r["conv_ly_chg"] = np.nan
    r["conv_adj"] = (1 + r["conv_chg"]) / (1 + r["conv_ly_chg"]) - 1 if pd.notna(r["conv_ly_chg"]) else np.nan
    ar.append(r)
AE = pd.DataFrame(ar)
P("== ASO change effects\n", AE.round(3).T.to_string())
AE.to_csv(os.path.join(OUTD, "10_aso_change_effects.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
# longer-term keyword periods VN: KW set A (19/03–16/08) vs set B (17/08–) — compare monthly YoY
m = pd.DataFrame({"impr": SI.VN, "inst": SN.VN}).where(lambda x: x > 0).resample("MS").mean()
m["conv"] = m.inst / m.impr
m["impr_yoy"] = m.impr / m.impr.shift(12) - 1; m["inst_yoy"] = m.inst / m.inst.shift(12) - 1; m["conv_yoy"] = m.conv / m.conv.shift(12) - 1
P("== VN monthly organic search YoY\n", m.loc["2025-06":].round(3).to_string())
asm = asa_mk.loc["VN"].resample("MS").mean(); asm25 = asa25.loc["VN"].resample("MS").mean()
P("VN ASA spend monthly 2026\n", asm.round(1).to_string(), "\n2025\n", asm25.loc["2025-03":"2025-12"].round(1).to_string())
mt = pd.DataFrame({"impr": SI.TH, "inst": SN.TH}).where(lambda x: x > 0)
P("TH daily ASC from", mt.dropna().index.min(), "weekly\n", mt.resample("W-SUN").mean().loc["2026-07-01":].round(1).to_string())
