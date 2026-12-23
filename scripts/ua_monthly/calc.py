#!/usr/bin/env python3
"""Tính số cho báo cáo THÁNG UA (khuôn khoá cứng: .claude/skills/_shared/ua-monthly-report/FORMAT.md).

Đầu vào (đã cộng sẵn, VND):
  --us-network  CSV cột network,period,spend,impr,clicks,inst   (period = prev|curr; network = Meta, TikTok, AppLovin…; chỉ thị trường US)
  --behavior    CSV do `scripts/bq_extract.py --only aa_ga4_behavior_usios_vs_app_monthly` sinh ra (segment, period = T9|T10, …)
  --us-revenue  "<kỳ trước>,<kỳ này>"  Revenue US (VND), tuỳ chọn
Đầu ra (--out): usmetrics.csv · wf.csv · behav2.csv · texts.json — đúng tên bộ dữ liệu của `artifact-page.html`.

Luật số (người yêu cầu chốt 02–03/11/2026): thay đổi của MỌI chỉ số viết theo % TƯƠNG ĐỐI (CTR 1,86% → 1,99% = +6,9%),
không viết "điểm"; thác nước Install đi tuần tự Chi → CPM → CTR → cr, mỗi bước là số Install tăng/giảm thêm so với bước trước.
"""
import argparse
import csv
import json
import os
import sys

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")


def vn(x, n=0):
    return f"{abs(x):,.{n}f}".replace(",", "#").replace(".", ",").replace("#", ".")


def sg(x):
    return "+" if x > 0 else ("−" if x < 0 else "")


def pct(r, n=1):
    """r = tỷ lệ thay đổi tương đối (mới/cũ − 1) → '+6,9%'."""
    return sg(r) + vn(r * 100, n) + "%"


def write_csv(path, rows, cols):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in rows:
            w.writerow([r.get(c, "") for c in cols])


def metrics(s, i, c, n):
    return dict(spend=s, cpi=s / n, cpm=s / i * 1000, impr=i, ctr=c / i, clicks=c, cr=n / c, install=n)


# (khoá, nhãn, chiều tốt) — Hiển thị và Clicks có trong bộ dữ liệu nhưng khuôn KHÔNG hiển thị
LAB = [("spend", "Spend (VND)", "neutral"), ("cpi", "CPI (VND)", "down"), ("cpm", "CPM (VND)", "down"), ("impr", "Hiển thị", "up"),
       ("ctr", "CTR", "up"), ("clicks", "Clicks", "up"), ("cr", "cr (Install ÷ click)", "up"), ("install", "Install", "up")]


def fmt(k, v):
    return vn(v * 100, 2) + "%" if k in ("ctr", "cr") else vn(v)


def us_block(path, out, usrev):
    raw = {}
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            raw.setdefault(r["network"], {})[r["period"]] = tuple(float(r[k]) for k in ("spend", "impr", "clicks", "inst"))
    rows, wf, texts = [], [], {}
    tot = {"prev": [0, 0], "curr": [0, 0]}
    for net, d in raw.items():
        m10 = metrics(*d["curr"])
        m9 = metrics(*d["prev"]) if d.get("prev") and d["prev"][3] else None
        for p in ("prev", "curr"):
            if d.get(p):
                tot[p][0] += d[p][0]
                tot[p][1] += d[p][3]
        for k, lab, good in LAB:
            r = dict(network=net, metric=lab, good=good, t10_txt=fmt(k, m10[k]))
            if m9:
                ch = m10[k] / m9[k] - 1
                r.update(t9_txt=fmt(k, m9[k]), delta=round(ch * 100, 1), d_txt=pct(ch))
            else:
                r.update(t9_txt="—", delta="", d_txt="mới chạy")
            rows.append(r)
        if m9:
            n9, cur = m9["install"], m9["install"]
            ch = {"Chi": m10["spend"] / m9["spend"] - 1, "CPM": m10["cpm"] / m9["cpm"] - 1, "CTR": m10["ctr"] / m9["ctr"] - 1, "cr": m10["cr"] / m9["cr"] - 1}
            fac = [("Chi", m10["spend"] / m9["spend"]), ("CPM", m9["cpm"] / m10["cpm"]), ("CTR", m10["ctr"] / m9["ctr"]), ("cr", m10["cr"] / m9["cr"])]
            wf.append(dict(net=net, order=0, step="Install T9", label="Install T9", metric_txt="", value=n9, pct_txt="", start=0, end=n9, kind="total"))
            parts = []
            for i, (nm, f_) in enumerate(fac, 1):
                nxt = cur * f_
                dv = nxt - cur
                wf.append(dict(net=net, order=i, step=nm, label=nm + " " + pct(ch[nm]), metric_txt=pct(ch[nm]), value=round(dv, 1),
                               pct_txt=pct(dv / n9), start=round(cur, 1), end=round(nxt, 1), kind="step"))
                parts.append(f"{nm} {pct(ch[nm])} → {sg(dv)}{vn(abs(dv))} Install ({pct(dv / n9)})")
                cur = nxt
            n10 = m10["install"]
            wf.append(dict(net=net, order=5, step="Install T10", label="Install T10", metric_txt="", value=n10, pct_txt=pct(n10 / n9 - 1), start=0, end=n10, kind="total"))
            texts[net] = f"Install {vn(n9)} → {vn(n10)} ({sg(n10 - n9)}{vn(abs(n10 - n9))}, {pct(n10 / n9 - 1)}): " + "; ".join(parts) + "."
    # tổng 3 network (chỉ Spend, CPI, Install, + Revenue US)
    if tot["prev"][1] and tot["curr"][1]:
        s9, n9 = tot["prev"]; s10, n10 = tot["curr"]
        rows += [
            dict(network="3 network", metric="Spend (VND)", good="neutral", t9_txt=vn(s9), t10_txt=vn(s10), delta=round((s10 / s9 - 1) * 100, 1), d_txt=pct(s10 / s9 - 1)),
            dict(network="3 network", metric="CPI (VND)", good="down", t9_txt=vn(s9 / n9), t10_txt=vn(s10 / n10), delta=round(((s10 / n10) / (s9 / n9) - 1) * 100, 1), d_txt=pct((s10 / n10) / (s9 / n9) - 1)),
            dict(network="3 network", metric="Install", good="up", t9_txt=vn(n9), t10_txt=vn(n10), delta=round((n10 / n9 - 1) * 100, 1), d_txt=pct(n10 / n9 - 1)),
        ]
        if usrev:
            r9, r10 = usrev
            rows.append(dict(network="3 network", metric="Revenue US (VND)", good="up", t9_txt=vn(r9), t10_txt=vn(r10), delta=round((r10 / r9 - 1) * 100, 1), d_txt=pct(r10 / r9 - 1)))
    write_csv(os.path.join(out, "usmetrics.csv"), rows, ["network", "metric", "good", "t9_txt", "t10_txt", "delta", "d_txt"])
    write_csv(os.path.join(out, "wf.csv"), wf, ["net", "order", "step", "label", "metric_txt", "value", "pct_txt", "start", "end", "kind"])
    return texts


def behavior_block(path, out):
    rows = list(csv.DictReader(open(path, encoding="utf-8")))

    def get(seg, per):
        r = next(x for x in rows if x["segment"] == seg and x["period"] == per)
        f = {k: float(v) for k, v in r.items() if k not in ("segment", "period")}
        return {"d1": f["d1_active"] / f["d1_base"] * 100, "d3": f["d3_active"] / f["d3_base"] * 100, "act": f["activated_d0"] / f["new_users"] * 100,
                "ev": f["events"] / f["dau_days"], "ss": f["sessions"] / f["dau_days"], "min": f["eng_msec"] / 60000 / f["dau_days"], "done": f["color_done"] / f["dau_days"],
                "pw": f["paywall_users"] / f["active_users"] * 100, "buy": f["buyers"] / f["paywall_users"] * 100, "dau": f["dau_avg"], "new": f["new_users"],
                "n_d1": f["d1_base"], "n_d3": f["d3_base"], "n_new": f["new_users"]}

    ROWS = [("d1", "Retention D1", "pt", "n_d1"), ("d3", "Retention D3", "pt", "n_d3"), ("act", "Kích hoạt ngày 0 (vào màn tô)", "pt", "n_new"),
            ("ev", "Event / user", "n", ""), ("ss", "Session / user", "n", ""), ("min", "Phút tương tác / user", "n", ""), ("done", "Lượt tô xong / user", "n", ""),
            ("pw", "Thấy paywall (% user)", "pt", ""), ("buy", "Mua / thấy paywall", "pt", ""), ("dau", "Người dùng hoạt động TB/ngày", "n", ""), ("new", "Cài mới", "n", "")]

    def tx(key, kind, v):
        if kind == "pt":
            return vn(v, 2 if key == "buy" else 1) + "%"
        if key in ("dau", "new"):
            return vn(v)
        return vn(v, 2 if key in ("ss", "done") else 1)

    out_rows = []
    for key, lab, kind, nk in ROWS:
        row = dict(key=lab)
        for seg, t in (("us_ios", "us"), ("app", "app")):
            a, b = get(seg, "T9"), get(seg, "T10")
            ch = b[key] / a[key] - 1
            row.update({f"{t}_t9_txt": tx(key, kind, a[key]), f"{t}_t10_txt": tx(key, kind, b[key]), f"{t}_pct": round(ch * 100, 1), f"{t}_d_txt": pct(ch),
                        f"{t}_n": int(b[nk]) if nk else ""})
        out_rows.append(row)
    cols = ["key"] + [f"{t}_{c}" for t in ("us", "app") for c in ("t9_txt", "t10_txt", "pct", "d_txt", "n")]
    write_csv(os.path.join(out, "behav2.csv"), out_rows, cols)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--us-network", required=True)
    ap.add_argument("--behavior", required=True)
    ap.add_argument("--us-revenue", default="")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    usrev = tuple(float(x) for x in a.us_revenue.split(",")) if a.us_revenue else None
    texts = us_block(a.us_network, a.out, usrev)
    behavior_block(a.behavior, a.out)
    json.dump({"texts": texts}, open(os.path.join(a.out, "texts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Đã ghi usmetrics.csv, wf.csv, behav2.csv, texts.json vào", a.out)


if __name__ == "__main__":
    main()
