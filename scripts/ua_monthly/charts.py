#!/usr/bin/env python3
"""Vẽ 2 hình PNG của báo cáo THÁNG UA (bản .md) từ cùng bộ CSV với artifact.

  --cpi-us   CSV network,t9,t10,d_txt          → chart_cpi_us.png  (cột dọc T9 xám + T10 xanh, % dưới tên)
  --week-rev CSV week,meta,tiktok,applovin,revenue (triệu VND) → chart_us_week_rev.png (cột chồng Spend + đường Revenue US)
  --out      thư mục assets/ cạnh báo cáo .md
Khuôn: .claude/skills/_shared/ua-monthly-report/FORMAT.md. Số lấy từ CSV, không gõ tay.
"""
import argparse
import csv
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})


def vn(x):
    return f"{x:,.0f}".replace(",", ".")


def num(v):
    return None if v in ("", None) else float(v)


def cpi_chart(path, out):
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    names = [r["network"] for r in rows]
    t9 = [num(r["t9"]) for r in rows]
    t10 = [num(r["t10"]) for r in rows]
    fig, ax = plt.subplots(figsize=(7.6, 3.8))
    w = 0.36
    for i in range(len(rows)):
        if t9[i] is not None:
            ax.bar(i - w / 2, t9[i], w, color="#B8BDC7")
            ax.text(i - w / 2, t9[i], vn(t9[i]), ha="center", va="bottom", fontsize=7, color="#666")
        if t10[i] is not None:
            ax.bar(i + w / 2, t10[i], w, color="#4C78A8")
            ax.text(i + w / 2, t10[i], vn(t10[i]), ha="center", va="bottom", fontsize=7.5, color="#1f3b5c")
    ax.set_xticks(range(len(rows)))
    ax.set_xticklabels([f"{r['network']}\n{r['d_txt']}" for r in rows], fontsize=8.5)
    ax.set_ylabel("CPI (VND)")
    ax.set_ylim(0, max(v for v in t9 + t10 if v) * 1.18)
    ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color="#B8BDC7"), plt.Rectangle((0, 0), 1, 1, color="#4C78A8")], labels=["Kỳ trước", "Kỳ này"], frameon=False, fontsize=8, loc="upper right")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_title("CPI US theo network", loc="left", fontsize=11)
    fig.tight_layout()
    fig.savefig(os.path.join(out, "chart_cpi_us.png"), dpi=160)
    plt.close(fig)


def week_chart(path, out):
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    lab = [r["week"][8:10] + "/" + r["week"][5:7] for r in rows]
    lab[-1] += "*"
    fig, ax = plt.subplots(figsize=(7.6, 3.6))
    bot = [0.0] * len(rows)
    for c, name, col in (("meta", "Spend Meta", "#4C78A8"), ("tiktok", "Spend TikTok", "#54A24B"), ("applovin", "Spend AppLovin", "#E45756")):
        v = [float(r[c]) for r in rows]
        ax.bar(lab, v, bottom=bot, label=name, color=col, width=0.6)
        bot = [b + x for b, x in zip(bot, v)]
    rev = [float(r["revenue"]) for r in rows]
    ax.plot(lab, rev, color="#F58518", marker="o", linewidth=2, label="Revenue US")
    for x, v in zip(lab, rev):
        ax.annotate(f"{v:.1f}".replace(".", ","), (x, v), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=8, color="#B85F00")
    ax.set_ylabel("triệu VND")
    ax.legend(frameon=False, fontsize=8, ncol=4, loc="upper left")
    ax.set_ylim(0, max(max(bot), max(rev)) * 1.25)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_title("Spend và Revenue US theo tuần (T2–CN)", loc="left", fontsize=11)
    fig.text(0.01, 0.01, "* tuần cuối chỉ gồm các ngày đến hết tháng", fontsize=8, color="gray")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(os.path.join(out, "chart_us_week_rev.png"), dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cpi-us", required=True)
    ap.add_argument("--week-rev", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    cpi_chart(a.cpi_us, a.out)
    week_chart(a.week_rev, a.out)
    print("Đã vẽ chart_cpi_us.png, chart_us_week_rev.png vào", a.out)
