import os, pandas as pd, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUTD = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\docs\analysis\hanzii-market-seasonality-2026-11"
ROOT = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products"
import glob, re
def bm(app, mkt, plat):
    fr = []
    for f in glob.glob(os.path.join(ROOT, app, "Raw Data", "Business Metrics", "20*", f"{app}_busMetrics_{mkt}_{plat}_Q*_20*.csv")):
        fr.append(pd.read_csv(f))
    d = pd.concat(fr); d["Date"] = pd.to_datetime(d.Date); d = d[d.Date <= "2026-11-21"].drop_duplicates("Date").set_index("Date").sort_index(); return d
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
C25, C26 = "#9aa5b1", "#0f766e"
# 1 monthly seasonal curve VN iOS + HC VN iOS
fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
mon = ["T6", "T7", "T8", "T9", "T10", "T11", "T12", "T1", "T2", "T3", "T4", "T5"]
for ax, (app, title) in zip(axs, [("HA", "Hanzii — iOS VN"), ("HC", "HeyChina — iOS VN")]):
    d = bm(app, "VN", "iOS"); m = d.Re.resample("MS").mean() / 1e6
    s25 = m.loc["2025-06-01":"2026-05-01"].values; s26 = m.loc["2026-06-01":"2026-11-01"].values
    ax.plot(range(len(s25)), s25, marker="o", color=C25, lw=2, label="06/2025 – 05/2026")
    ax.plot(range(len(s26)), s26, marker="o", color=C26, lw=2.4, label="06/2026 – 11/2026 (T11 tới 21/11)")
    ax.set_xticks(range(12)); ax.set_xticklabels(mon); ax.set_title(title); ax.set_ylabel("Revenue TB/ngày (triệu VND)"); ax.grid(axis="y", alpha=.3)
    ax.legend(fontsize=8)
fig.tight_layout(); fig.savefig(os.path.join(OUTD, "c1_seasonal_curve.png"), dpi=130); plt.close(fig)
# 2 ASC VN search impressions monthly history + 2026 ongoing points
h = pd.read_csv(os.path.join(OUTD, "04_asc_vn_monthly_history.csv"), parse_dates=["Date"]).set_index("Date")
fig, ax = plt.subplots(figsize=(12, 3.8))
ax.bar(h.index, h["Search Impr"], width=20, color="#c9d6e8", label="Search impressions TB/ngày (lịch sử ASC)")
ax2 = ax.twinx(); ax2.plot(h.index, h["Search Inst"], color=C26, marker="o", lw=2, label="Cài từ Search TB/ngày")
ax2.spines["right"].set_visible(True)
pts = {"2026-10-16": (13032, 1337), "2026-11-01": (13384, 1121)}
for k, (im, ins) in pts.items():
    ax.bar(pd.Timestamp(k), im, width=12, color="#e67e22", alpha=.7); ax2.plot(pd.Timestamp(k), ins, marker="D", color="#e67e22")
ax.set_title("App Store VN — nhu cầu tìm kiếm Hanzii theo tháng (cam: 16–31/10 và 01–20/11/2026, báo cáo ongoing)")
ax.set_ylabel("Impressions"); ax2.set_ylabel("Cài"); ax.legend(loc="upper left", fontsize=8); ax2.legend(loc="upper right", fontsize=8)
fig.tight_layout(); fig.savefig(os.path.join(OUTD, "c2_asc_search_history.png"), dpi=130); plt.close(fig)
# 3 competitor weekly downloads index
w = pd.read_csv(os.path.join(OUTD, "05b_competitors_weekly_downloads.csv"), parse_dates=["Date"]).set_index("Date")
idx = w.div(w.iloc[1]) * 100
cols = {"Hanzii": C26, "SuperChinese": "#d9480f", "Pleco": "#5f3dc4", "Chinese Hanzi Dictionary": "#1971c2", "ChineseSkill": "#e8590c", "Chinesia": "#868e96"}
fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
for c, col in cols.items():
    axs[0].plot(idx.index, idx[c], marker="o", lw=2.6 if c == "Hanzii" else 1.6, color=col, label=c)
axs[0].axhline(100, color="#adb5bd", lw=.8); axs[0].set_title("Tải ước tính theo tuần (tuần kết thúc 11/10 = 100)"); axs[0].legend(fontsize=8); axs[0].grid(axis="y", alpha=.3)
axs[0].tick_params(axis="x", rotation=30)
s = pd.read_csv(os.path.join(OUTD, "05_competitors_st_summary.csv")).set_index("app")
order = ["Hanzii", "SuperChinese", "Chinese Hanzi Dictionary", "Pleco", "ChineseSkill", "Chinesia"]
x = np.arange(len(order)); wdt = .38
axs[1].bar(x - wdt / 2, s.loc[order, "Tải Δ%"], wdt, color="#adb5bd", label="Tải Δ% (T11 vs T10, 01–21)")
axs[1].bar(x + wdt / 2, s.loc[order, "Doanh thu Δ%"], wdt, color=C26, label="Doanh thu IAP Δ%")
axs[1].axhline(0, color="#495057", lw=.8); axs[1].set_xticks(x); axs[1].set_xticklabels(["Hanzii", "SuperCh.", "Hanzi Dict", "Pleco", "ChSkill", "Chinesia"], fontsize=9)
axs[1].set_title("Thay đổi T11 so với T10 (Sensor Tower, iOS VN)"); axs[1].legend(fontsize=8); axs[1].grid(axis="y", alpha=.3)
for i, a in enumerate(order):
    v = s.loc[a, "Doanh thu Δ%"]; axs[1].text(i + wdt / 2, v + (4 if v >= 0 else -9), f"{v:.0f}%", ha="center", fontsize=8)
fig.tight_layout(); fig.savefig(os.path.join(OUTD, "c3_competitors.png"), dpi=130); plt.close(fig)
print("ok")
