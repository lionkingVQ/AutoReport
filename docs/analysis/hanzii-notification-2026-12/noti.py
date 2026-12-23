import glob, os, re, pandas as pd, numpy as np
R = "C:/Claude - Hanzii/eUp-Marketing-Agents-main"
OUT = R + "/docs/analysis/hanzii-notification-2026-12"; os.makedirs(OUT, exist_ok=True)
pd.set_option("display.width", 250)
n = pd.read_csv(R + "/products/HA/Raw Data/GA4/Firebase Messaging/fcm_HA_messaging_report_2026-10-01_2026-12-09.csv")
n["Date"] = pd.to_datetime(n.DATE, format="%m/%d/%Y"); n = n.set_index("Date").drop(columns="DATE")
n.columns = ["send", "recv", "disp", "open"]
n["recv_rate"] = n.recv / n.send; n["open_disp"] = n.open / n.disp; n["open_send"] = n.open / n.send
# 2-day smoothing: received lags send by ~1 day on big days
n["send2"] = n.send.rolling(2).sum(); n["recv2"] = n.recv.rolling(2).sum()
print(n[["send", "recv", "disp", "open"]].describe().round(0).to_string())
# day type
n["type"] = np.where(n.send < 600_000, "gửi ít (<0,6 tr)", np.where(n.send >= 4_500_000, "gửi nhiều (≥4,5 tr)", "thường (2,3–3,1 tr)"))
# Power BI daily total orders / revenue
bb = []
for f in glob.glob(R + "/products/HA/Raw Data/Business Metrics/2026/HA_busMetrics_*_Q4_2026.csv"):
    x = pd.read_csv(f); bb.append(x)
B = pd.concat(bb); B["Date"] = pd.to_datetime(B.Date)
d = B.groupby("Date")[["Re", "Số đơn", "Returning User"]].sum(min_count=1)
n = n.join(d)
sale = pd.to_datetime(["2026-11-04", "2026-11-05", "2026-11-10", "2026-11-11", "2026-11-17", "2026-11-18", "2026-11-24", "2026-11-25", "2026-12-08", "2026-12-09"])
flash = pd.to_datetime(["2026-11-13", "2026-11-20", "2026-11-27"])
n["sale"] = np.where(n.index.isin(sale), "sale", np.where(n.index.isin(flash), "flash", ""))
print(n.groupby("type")[["send", "recv", "disp", "open", "Số đơn"]].agg(["count", "mean"]).round(0).to_string())
# monthly
m = n.groupby(n.index.to_period("M"))[["send", "recv", "disp", "open"]].sum()
m["recv/send"] = (m.recv / m.send * 100).round(1); m["open/disp"] = (m.open / m.disp * 100).round(2); m["open/send"] = (m.open / m.send * 1e4).round(2)
days = n.groupby(n.index.to_period("M")).size(); m["days"] = days
for c in ["send", "recv", "disp", "open"]: m[c + "/ngày"] = (m[c] / days).round(0)
print(m.to_string())
# weekly Tue-Mon
WK = pd.date_range("2026-09-29", "2026-12-08", freq="7D")
rows = []
for w in WK:
    x = n[(n.index >= w) & (n.index <= w + pd.Timedelta(days=6))]
    if not len(x): continue
    rows.append(dict(tuan=f"{w:%d/%m}", ngay=len(x), send=x.send.mean(), recv=x.recv.mean(), disp=x.disp.mean(), open=x.open.mean(),
                     open_disp=x.open.sum() / x.disp.sum() * 100, recv_send=x.recv.sum() / x.send.sum() * 100, don=x["Số đơn"].mean()))
W = pd.DataFrame(rows).round(2); print(W.to_string())
W.to_csv(OUT + "/02_weekly.csv", index=False, encoding="utf-8-sig")
n.round(5).to_csv(OUT + "/01_daily.csv", encoding="utf-8-sig")
print(n[n.sale != ""][["send", "recv", "open", "Số đơn", "sale"]].to_string())
print("opens top10"); print(n.sort_values("open", ascending=False).head(10)[["send", "recv", "open", "Số đơn", "sale", "type"]].to_string())
# correlations (daily, through 07/12 where orders complete)
z = n[n.index <= "2026-12-07"].dropna(subset=["Số đơn"])
print("corr open~don", round(z.open.corr(z["Số đơn"]), 2), "recv~open", round(z.recv.corr(z.open), 2), "send~open", round(z.send.corr(z.open), 2))
# opens vs same-day received: marginal
import numpy.polynomial.polynomial as P
c = np.polyfit(z.recv, z.open, 1); print("open = %.5f*recv + %.0f" % (c[0], c[1]))
# sale vs non-sale normal days
for lab_, msk in [("sale", z.sale == "sale"), ("flash", z.sale == "flash"), ("ngày thường gửi thường", (z.sale == "") & (z.type.str.startswith("thường")))]:
    print(lab_, z[msk][["recv", "open", "Số đơn"]].mean().round(0).to_dict(), "open/recv %", round(z[msk].open.sum() / z[msk].recv.sum() * 100, 2))
