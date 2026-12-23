"""Email UA Daily Report DẠNG HÌNH — dựng từ số đã kéo (Meta + TikTok + AppLovin) + nhận định ngắn của Claude.

Người đọc không đọc bảng số: thân thư = thẻ KPI (Spend · Install · CPI kèm Δ) → 3 biểu đồ → vấn đề + đề xuất ngắn.
Biểu đồ là ảnh PNG nhúng bằng cid (Gmail không chạy JS/SVG). Bản .md đầy đủ (có số từng camp/ad set/ad) vẫn là
tài liệu lưu trữ + đính kèm email, không còn là thân thư.

Nhận định do Claude ghi vào JSON `insights` (xem SCHEMA); thiếu/hỏng thì email vẫn gửi, chỉ bớt phần chữ.

  python scripts/email_report/ua_daily.py --product AA --meta m.json --net n.json [--insights i.json] --out-dir d
  → d/ua_daily.html + d/*.png ; in ra danh sách --inline cho send_email.py
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from email_report.palette import Palette, load_palette, mix  # noqa: E402
from email_report.shell import (  # noqa: E402
    Col, Email, GROUP_NAME, Raw, Row, delta_pct, num, toned,
)

SCHEMA = """insights.json = {
  "headline": "1-2 câu verdict cả ngày (network nào kéo/giữ, vấn đề lớn nhất)",
  "networks": {"Meta": "1 câu", "TikTok": "1 câu", "AppLovin": "1 câu"},
  "quality": "1-2 câu về chất lượng người dùng (retention D1/D3, event/user, session, thời lượng): tốt/xấu hơn hôm trước ở đâu, liên hệ với network/CPI nếu kiểm được",
  "problems": [{"p": "P1|P2|P3", "network": "Meta|TikTok|AppLovin", "text": "chỉ số nào có vấn đề + yếu tố kéo (CPM / CTR / cvr), kèm số"}],
  "actions": [{"p": "P1|P2|P3", "network": "...", "action": "việc nên làm", "why": "lý do 1 câu", "metric": "metric kỳ vọng"}],
  "note": "nguồn dữ liệu + caveat ngắn (n nhỏ, tỷ giá; KHÔNG nhắc SKAN)"
}"""

GOOD, BAD, NEUTRAL = "#2E8B57", "#C8453B", "#8B93A1"
GOOD_BG, GOOD_INK, BAD_BG, BAD_INK = "#E3F4E8", "#14612B", "#FDEBEA", "#9B1C1C"
NETS = ("Meta", "TikTok", "AppLovin")
# Nhãn theo loại báo cáo — cùng khung cho daily / weekly (monthly dùng lại khung này); build() đặt theo `kind`.
LABELS = {
    "daily": {"title": "UA Daily Report", "cur": "Hôm qua", "prev": "Hôm trước", "vs": "so với hôm trước", "when": "hôm qua",
              "cur_l": "hôm qua"},
    "weekly": {"title": "UA Weekly Report", "cur": "Tuần này", "prev": "Tuần trước", "vs": "so với tuần trước", "when": "tuần này",
               "cur_l": "tuần này"},
    "monthly": {"title": "UA Monthly Report", "cur": "Tháng này", "prev": "Tháng trước", "vs": "so với tháng trước", "when": "tháng này",
                "cur_l": "tháng này"},
}
LBL = dict(LABELS["daily"])


# ── số liệu ──────────────────────────────────────────────────────────────────
def vnd(x) -> str:
    if x is None:
        return "—"
    return f"{num(x / 1e6, 2)} tr" if abs(x) >= 1e6 else f"{num(x / 1e3, 0)}k"


def agg(rows):
    """rows = [(spend, installs)] → dict spend/installs/cpi."""
    s, i = sum(r[0] for r in rows), sum(r[1] for r in rows)
    return {"spend": s, "installs": i, "cpi": (s / i) if i else None}


def collect(meta: dict, net: dict) -> dict:
    """Gom về {network: {camps:[{name,day,prev,ref_cpi,ref_label}], day, prev}} — tất cả VND."""
    out = {}
    base = (meta.get("baseline") or {}).get("pooled_cpi_vnd")
    camps = []
    for c in meta.get("campaigns", []):
        camps.append({"name": c["name"], "day": c["day"], "prev": c["prev"], "ref": base,
                      "ref_label": "mốc Meta 14 ngày" if base else None, "by_claude": c.get("by_claude")})
    out["Meta"] = {"camps": camps, "error": None}
    for n in net.get("networks", []):
        if n.get("network") not in ("TikTok", "AppLovin"):
            continue
        cs = []
        for c in n.get("campaigns", []):
            l7 = c["last7"]
            cs.append({"name": c["name"], "day": c["day"], "prev": c["prev"], "ref": l7.get("cpi"),
                       "ref_label": "7 ngày gần nhất"})
        out[n["network"]] = {"camps": cs, "error": n.get("error")}
    for k in NETS:
        out.setdefault(k, {"camps": [], "error": "không có dữ liệu"})
        d = out[k]
        for per in ("day", "prev"):
            d[per] = agg([(c[per]["spend"], c[per]["installs"] or 0) for c in d["camps"]])
    return out


# ── chất lượng người dùng (GA4: retention D1/D3, event/user, session, thời lượng) ─────────────────────────
SLICES = (("all", "Toàn app", None, None), ("usios", "US · iOS", "US", "IOS"))


def _rows(path):
    try:
        with open(path, encoding="utf-8", newline="") as fh:
            return list(csv.DictReader(fh))
    except (OSError, TypeError):
        return []


def quality_data(eng_path, ret_path, day: str) -> dict:
    """Từ 2 CSV GA4 hằng ngày → số theo lát (Toàn app · US iOS) cho ngày `day`, ngày liền trước và chuỗi 7 ngày.
    Retention theo ngày QUAN SÁT: D1 của ngày t = cohort cài ngày t-1 còn dùng ở t; D3 của ngày t = cohort t-3."""
    d0 = date.fromisoformat(day)
    eng, ret = _rows(eng_path), _rows(ret_path)
    if not eng:
        return {}
    out = {"day": day, "slices": {}, "ga4_note": None}

    def e_sum(slice_, d):
        _, _, region, plat = slice_
        reg = region or "ALL"
        acc = [0.0, 0.0, 0.0, 0.0]
        for r in eng:
            if r["report_date"] == d.isoformat() and r["region"] == reg and (plat is None or r["platform"] == plat):
                for i, k in enumerate(("active_users", "events", "sessions", "engagement_msec")):
                    acc[i] += float(r[k] or 0)
        return acc

    def c_sum(slice_, cohort, k):
        _, _, region, plat = slice_
        n = a = 0.0
        for r in ret:
            if r["cohort_date"] == cohort.isoformat() and (region is None or r["region"] == region) and (plat is None or r["platform"] == plat):
                n += float(r["new_users"] or 0)
                a += float(r[f"d{k}_active"] or 0)
        return (a / n * 100 if n else None), n

    def metrics(slice_, d):
        au, ev, ss, ms = e_sum(slice_, d)
        r1, n1 = c_sum(slice_, d - timedelta(days=1), 1)
        r3, n3 = c_sum(slice_, d - timedelta(days=3), 3)
        return {"active_users": au, "event_per_user": ev / au if au else None, "session_per_user": ss / au if au else None,
                "min_per_user": ms / 60000 / au if au else None, "min_per_session": ms / 60000 / ss if ss else None,
                "d1": r1, "d1_n": n1, "d3": r3, "d3_n": n3}

    for slice_ in SLICES:
        out["slices"][slice_[0]] = {
            "label": slice_[1], "day": metrics(slice_, d0), "prev": metrics(slice_, d0 - timedelta(days=1)),
            "series": {(d0 - timedelta(days=i)).isoformat(): metrics(slice_, d0 - timedelta(days=i)) for i in range(6, -1, -1)}}
    base = [out["slices"]["all"]["series"][(d0 - timedelta(days=i)).isoformat()]["active_users"] for i in range(1, 4)]
    cur = out["slices"]["all"]["day"]["active_users"]
    if not cur:
        out["ga4_note"] = f"GA4 chưa có số ngày {day} — các chỉ số chất lượng bỏ trống."
    elif base and cur < 0.75 * (sum(base) / len(base)):
        out["ga4_note"] = (f"GA4 ngày {day} có thể chưa về đủ (người dùng hoạt động {cur:,.0f} so với trung bình 3 ngày trước "
                           f"{sum(base) / len(base):,.0f}) — số tạm tính.")
    return out


QUALITY_ROWS = (("d1", "Retention D1", "pp"), ("d3", "Retention D3", "pp"), ("event_per_user", "Event / user", "rel"),
                ("session_per_user", "Session / user", "rel"), ("min_per_user", "Phút tương tác / user", "rel"),
                ("min_per_session", "Phút / session", "rel"))


def chart_quality(q, pal, path):
    """4 đường 7 ngày: D1, D3, event/user, phút/user — US·iOS (đậm) và Toàn app (nhạt); điểm cuối = hôm qua."""
    panels = (("d1", "Retention D1 (%)", 1), ("d3", "Retention D3 (%)", 1), ("event_per_user", "Event / user", 0),
              ("min_per_user", "Phút tương tác / user", 1))
    fig, axes = plt.subplots(2, 2, figsize=(7.6, 4.4), dpi=170)
    style_c = {"usios": (pal.main, 2.4, 1.0), "all": (pal.muted, 1.6, 0.8)}
    for ax, (key, title, dec) in zip(axes.flat, panels):
        for sk in ("all", "usios"):
            ser = q["slices"][sk]["series"]
            ys = [ser[d][key] for d in ser if ser[d].get(key) is not None]
            if not ys:
                continue
            c, lw, al = style_c[sk]
            ax.plot(range(len(ys)), ys, color=c, lw=lw, alpha=al, marker="o", ms=3.2,
                    label=q["slices"][sk]["label"] if key == "d1" else None, zorder=3 if sk == "usios" else 2)
            ax.text(len(ys) - 1, ys[-1], f" {ys[-1]:.{dec}f}", color=c, fontsize=9, fontweight="bold", va="center")
        ax.set_title(title, fontsize=10.5)
        ax.set_xticks([])
        ax.margins(x=0.22, y=0.2)
        ax.grid(axis="y", color=pal.border, lw=0.6)
    h, l = axes.flat[0].get_legend_handles_labels()
    fig.legend(h, l, frameon=False, fontsize=9, loc="upper right", ncol=2, bbox_to_anchor=(0.99, 1.0))
    fig.text(0.5, 0.005, "7 ngày gần nhất (retention theo ngày quan sát; ô chưa đủ ngày bỏ trống), điểm cuối = hôm qua",
             ha="center", fontsize=8.5, color=pal.muted)
    fig.tight_layout(rect=(0, 0.03, 1, 0.96))
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def _fmt(v, kind):
    if kind == "pp":
        return f"{v:.1f}%".replace(".", ",")
    if v >= 1000:
        return f"{v:,.0f}".replace(",", ".")
    return (f"{v:.2f}" if v < 10 else f"{v:.1f}").replace(".", ",")


def quality_table(q, pal, rows_def=None) -> Raw:
    def cell(m, prev, kind, key, n_key):
        v, p = m.get(key), prev.get(key)
        if v is None:
            return "—", ""
        txt = _fmt(v, kind)
        if kind == "pp":
            dd = None if p is None else f"{'+' if v - p > 0 else ''}{v - p:.1f} điểm".replace(".", ",").replace("-", "−")
            good = None if p is None else (v - p)
        else:
            dd = delta_pct(v, p)
            good = None if not p else (v / p - 1) * 100
        col = pal.muted
        if good is not None and abs(good) >= (1.0 if kind == "pp" else 5.0):
            col = GOOD_INK if good > 0 else BAD_INK
        n = m.get(n_key) if n_key else None
        small = f' <span style="color:{pal.muted};font-weight:400;">(n={n:,.0f})</span>'.replace(",", ".") if n_key and n is not None else ""
        return f"<strong>{txt}</strong>{small}", f'<span style="color:{col};font-weight:600;">{dd or "—"}</span>'

    th = (f"padding:6px 8px;background:{pal.head_bg};color:{pal.main_dark};border:1px solid {pal.border};"
          f"border-bottom:2px solid {pal.main};font-size:12px;")
    head = "".join(f'<th colspan="2" style="{th}">{q["slices"][k]["label"]}</th>' for k in ("usios", "all"))
    rows = []
    for key, label, kind in (rows_def or QUALITY_ROWS):
        n_key = {"d1": "d1_n", "d3": "d3_n", "act0": "act0_n"}.get(key)
        tds = ""
        for k in ("usios", "all"):
            sl = q["slices"][k]
            val, dl = cell(sl["day"], sl["prev"], kind, key, n_key)
            tds += (f'<td align="right" style="padding:6px 8px;border:1px solid {pal.border};font-size:12.5px;">{val}</td>'
                    f'<td align="right" style="padding:6px 8px;border:1px solid {pal.border};font-size:12px;width:86px;">{dl}</td>')
        rows.append(f'<tr><td style="padding:6px 8px;border:1px solid {pal.border};font-size:12.5px;">{label}</td>{tds}</tr>')
    return Raw('<table role="presentation" cellpadding="0" cellspacing="0" style="border-collapse:collapse;width:100%;margin:2px 0 8px;">'
               f'<tr><th style="{th}"></th>{head}</tr>' + "".join(rows) + "</table>")


# ── hành vi in-app theo TUẦN (8 tuần Thứ 2–Chủ nhật) ───────────────────────────────────────────────────────
WEEKLY_ROWS = (("d1", "Retention D1", "pp"), ("d3", "Retention D3", "pp"), ("act0", "Kích hoạt ngày 0 (vào màn tô)", "pp"),
               ("event_per_user", "Event / user", "rel"), ("session_per_user", "Session / user", "rel"),
               ("min_per_user", "Phút tương tác / user", "rel"), ("fm_ends_per_user", "Lượt tô xong / user", "rel"),
               ("paywall_rate", "Thấy paywall (% user)", "pp"), ("pay_cr", "Mua / thấy paywall", "pp"),
               ("dau_avg", "Người dùng hoạt động TB/ngày", "rel"), ("new_users", "Cài mới", "rel"))


def quality_weekly_data(eng_path, ret_path, end_iso: str) -> dict:
    """8 tuần Thứ 2–Chủ nhật kết thúc ở `end_iso` (Chủ nhật). Mỗi lát (Toàn app · US iOS) có series 8 tuần + day/prev = tuần này/tuần trước.
    Metric engagement = tổng ÷ tổng người dùng hoạt động theo ngày (cùng định nghĩa bản daily). Retention theo cohort cài trong tuần; chỉ cộng
    cohort đã đủ ngày quan sát tới `end` (tuần gần nhất: D1 = cohort tới Thứ 7, D3 = cohort tới Thứ 5)."""
    end = date.fromisoformat(end_iso)
    eng, ret = _rows(eng_path), _rows(ret_path)
    if not eng:
        return {}
    weeks = [(end - timedelta(days=7 * i + 6), end - timedelta(days=7 * i)) for i in range(7, -1, -1)]
    out = {"kind": "weekly", "day": end_iso, "weeks": [{"start": a.isoformat(), "end": b.isoformat()} for a, b in weeks],
           "slices": {}, "ga4_note": None}

    def metrics(slice_, a, b):
        region, plat = slice_[2], slice_[3]
        t = dict.fromkeys(("au", "ev", "ss", "ms", "nu", "fe", "pw", "pay"), 0.0)
        for r in eng:
            d = date.fromisoformat(r["report_date"])
            if a <= d <= b and r["region"] == (region or "ALL") and (plat is None or r["platform"] == plat):
                for k, col in (("au", "active_users"), ("ev", "events"), ("ss", "sessions"), ("ms", "engagement_msec"),
                               ("nu", "new_users"), ("fe", "fm_ends"), ("pw", "paywall_users"), ("pay", "pay_users")):
                    t[k] += float(r[col] or 0)
        n1 = a1 = n3 = a3 = nn = f0 = 0.0
        c1 = c3 = 0
        seen1, seen3 = set(), set()
        for r in ret:
            c = date.fromisoformat(r["cohort_date"])
            if not (a <= c <= b) or (region is not None and r["region"] != region) or (plat is not None and r["platform"] != plat):
                continue
            n = float(r["new_users"] or 0)
            nn += n
            f0 += float(r["fm_d0"] or 0)
            if c + timedelta(days=1) <= end:
                n1 += n
                a1 += float(r["d1_active"] or 0)
                seen1.add(c)
            if c + timedelta(days=3) <= end:
                n3 += n
                a3 += float(r["d3_active"] or 0)
                seen3.add(c)
        au = t["au"]
        return {"active_users": au, "dau_avg": au / 7, "new_users": t["nu"],
                "event_per_user": t["ev"] / au if au else None, "session_per_user": t["ss"] / au if au else None,
                "min_per_user": t["ms"] / 60000 / au if au else None, "fm_ends_per_user": t["fe"] / au if au else None,
                "paywall_rate": t["pw"] / au * 100 if au else None, "pay_cr": t["pay"] / t["pw"] * 100 if t["pw"] else None,
                "d1": a1 / n1 * 100 if n1 else None, "d1_n": n1, "d1_days": len(seen1),
                "d3": a3 / n3 * 100 if n3 else None, "d3_n": n3, "d3_days": len(seen3),
                "act0": f0 / nn * 100 if nn else None, "act0_n": nn}

    for slice_ in SLICES:
        series = [metrics(slice_, a, b) for a, b in weeks]
        out["slices"][slice_[0]] = {"label": slice_[1], "day": series[-1], "prev": series[-2], "series": series}
    cur = out["slices"]["all"]["day"]
    if not cur["active_users"]:
        out["ga4_note"] = f"GA4 chưa có số tuần kết thúc {end_iso} — các chỉ số hành vi bỏ trống."
    elif cur["d1_days"] < 7 or cur["d3_days"] < 7:
        out["ga4_note"] = (f"Retention tuần gần nhất tính trên cohort đã đủ ngày quan sát: D1 {cur['d1_days']}/7 ngày cài, D3 {cur['d3_days']}/7 ngày cài "
                           "(điểm cuối vẽ rỗng) — so với tuần trước (đủ 7/7) chỉ mang tính tham khảo.")
    return out


def chart_quality_weekly(q, pal, path):
    """6 đường 8 tuần: D1, D3, event/user, phút/user, lượt tô xong/user, mua/thấy paywall — US·iOS (đậm) và Toàn app (nhạt)."""
    panels = (("d1", "Retention D1 (%)", 1), ("d3", "Retention D3 (%)", 1), ("event_per_user", "Event / user", 0),
              ("min_per_user", "Phút tương tác / user", 1), ("fm_ends_per_user", "Lượt tô xong / user", 2), ("pay_cr", "Mua / thấy paywall (%)", 2))
    labels = [date.fromisoformat(w["start"]).strftime("%d/%m") for w in q["weeks"]]
    fig, axes = plt.subplots(3, 2, figsize=(7.6, 7.0), dpi=170)
    style_c = {"usios": (pal.main, 2.4, 1.0), "all": (pal.muted, 1.6, 0.8)}
    for ax, (key, title, dec) in zip(axes.flat, panels):
        for sk in ("all", "usios"):
            ser = q["slices"][sk]["series"]
            xs = [i for i, m in enumerate(ser) if m.get(key) is not None]
            ys = [ser[i][key] for i in xs]
            if not ys:
                continue
            c, lw, al = style_c[sk]
            ax.plot(xs, ys, color=c, lw=lw, alpha=al, marker="o", ms=3.4, zorder=3 if sk == "usios" else 2,
                    label=q["slices"][sk]["label"] if key == "d1" else None)
            part = key in ("d1", "d3") and ser[-1].get(f"{key}_days", 7) < 7
            if part and xs and xs[-1] == len(ser) - 1:  # điểm cuối chưa đủ cohort → rỗng
                ax.plot([xs[-1]], [ys[-1]], marker="o", ms=5.2, mfc="white", mec=c, zorder=4, ls="none")
            ax.text(xs[-1], ys[-1], f" {ys[-1]:.{dec}f}", color=c, fontsize=8.5, fontweight="bold", va="center")
        ax.set_title(title, fontsize=10.2)
        ax.set_xticks(range(len(labels)))
        ax.set_xticklabels(labels, fontsize=7.2, rotation=0)
        ax.margins(x=0.12, y=0.22)
        ax.grid(axis="y", color=pal.border, lw=0.6)
    h, l = axes.flat[0].get_legend_handles_labels()
    fig.legend(h, l, frameon=False, fontsize=9, loc="upper right", ncol=2, bbox_to_anchor=(0.99, 1.0))
    fig.text(0.5, 0.004, "8 tuần Thứ 2–Chủ nhật (nhãn = ngày đầu tuần); điểm rỗng = tuần chưa đủ cohort quan sát", ha="center", fontsize=8, color=pal.muted)
    fig.tight_layout(rect=(0, 0.02, 1, 0.97))
    fig.savefig(path, facecolor="white")
    plt.close(fig)


# ── biểu đồ ──────────────────────────────────────────────────────────────────
def style(pal: Palette):
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": pal.border, "axes.labelcolor": pal.muted,
        "xtick.color": pal.muted, "ytick.color": pal.ink, "axes.spines.top": False, "axes.spines.right": False,
        "axes.titleweight": "bold", "axes.titlesize": 12, "axes.titlecolor": pal.ink, "axes.titlelocation": "left",
    })


def net_colors(pal: Palette) -> dict:
    return {"Meta": pal.main, "TikTok": pal.accent, "AppLovin": mix(pal.main_dark, "#1F6F78", 0.55)}


def chart_mix(data, pal, path):
    """Tỷ trọng Spend vs Install theo network — cho thấy network nào cho nhiều install hơn phần tiền bỏ ra."""
    col = net_colors(pal)
    tot_s = sum(data[n]["day"]["spend"] for n in NETS) or 1
    tot_i = sum(data[n]["day"]["installs"] for n in NETS) or 1
    fig, ax = plt.subplots(figsize=(7.6, 2.0), dpi=170)
    for row, (label, key, tot) in enumerate((("Install", "installs", tot_i), ("Spend", "spend", tot_s))):
        left = 0
        for n in NETS:
            v = data[n]["day"][key] / tot * 100
            ax.barh(row, v, left=left, color=col[n], edgecolor="white", height=0.56, label=n if row == 0 else None)
            if v >= 7:
                ax.text(left + v / 2, row, f"{v:.0f}%", ha="center", va="center", color="white", fontsize=10, fontweight="bold")
            left += v
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["Install", "Spend"])
    ax.set_xlim(0, 100)
    ax.set_xticks([])
    ax.spines[["left", "bottom"]].set_visible(False)
    ax.tick_params(left=False)
    ax.legend(ncol=3, frameon=False, loc="lower center", bbox_to_anchor=(0.5, -0.45), fontsize=9.5)
    ax.set_title(f"Tiền đi đâu, Install về từ đâu ({LBL['when']})")
    fig.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def chart_cpi(data, pal, path):
    """CPI theo network: hôm qua vs hôm trước. CPI thấp hơn = tốt hơn."""
    col = net_colors(pal)
    fig, ax = plt.subplots(figsize=(7.6, 3.1), dpi=170)
    w = 0.34
    for k, n in enumerate(NETS):
        d, p = data[n]["day"]["cpi"], data[n]["prev"]["cpi"]
        for j, (val, alpha, lab) in enumerate(((p, 0.38, LBL["prev"]), (d, 1.0, LBL["cur"]))):
            x = k + (j - 0.5) * w
            if val is None:
                ax.text(x, 0, "chưa có\nInstall", ha="center", va="bottom", color=pal.muted, fontsize=8.5)
                continue
            ax.bar(x, val / 1e3, w * 0.92, color=col[n], alpha=alpha, label=lab if k == 0 else None)
            ax.text(x, val / 1e3, f"{val / 1e3:.0f}k", ha="center", va="bottom", fontsize=9.5,
                    fontweight="bold" if j else "normal", color=pal.ink)
        dd = delta_pct(d, p)
        if dd and d is not None and p:
            worse = d > p
            ax.text(k, -0.17, dd, transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=10,
                    fontweight="bold", color=BAD if worse else GOOD)
    ax.set_xticks(range(len(NETS)))
    ax.set_xticklabels(NETS, fontsize=10.5)
    ax.tick_params(axis="x", pad=2)
    ax.set_ylabel("CPI (nghìn VNĐ)")
    ax.legend(frameon=False, fontsize=9, loc="upper right")
    ax.set_title("CPI theo network — thấp hơn là tốt hơn")
    ax.margins(y=0.18)
    fig.tight_layout()
    fig.subplots_adjust(bottom=0.2)
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def status(c):
    """good / bad / none / mid theo CPI ngày so với mốc của chính camp (luật cố định của report Meta: ≤90% tốt, >130% xấu)."""
    i, ref = c["day"]["installs"] or 0, c.get("ref")
    if not i:
        return "none"
    if not ref:
        return "mid"
    r = (c["day"]["spend"] / i) / ref
    return "good" if r <= 0.9 else ("bad" if r > 1.3 else "mid")


def chart_camps(data, pal, path, product="", top=10):
    """Camp theo Spend hôm qua; màu thanh = CPI so với mốc; chữ cuối thanh = Install · CPI."""
    rows = []
    for n in NETS:
        for c in data[n]["camps"]:
            if c["day"]["spend"] > 0:
                rows.append((n, c))
    rows.sort(key=lambda r: r[1]["day"]["spend"])
    rows = rows[-top:]
    if not rows:
        return False
    tone = {"good": GOOD, "bad": BAD, "mid": NEUTRAL, "none": "#D5D9E0"}
    fig, ax = plt.subplots(figsize=(7.6, 0.46 * len(rows) + 1.2), dpi=170)
    mx = max(c["day"]["spend"] for _, c in rows)
    for y, (n, c) in enumerate(rows):
        s = status(c)
        ax.barh(y, c["day"]["spend"] / 1e3, color=tone[s], height=0.62, hatch="//" if s == "none" else None,
                edgecolor="white" if s != "none" else "#B5BAC4", linewidth=0)
        inst = int(c["day"]["installs"] or 0)
        cpi = c["day"]["spend"] / inst if inst else None
        ax.text(c["day"]["spend"] / 1e3 + mx / 1e3 * 0.015, y, f"{inst} install" + (f" · CPI {cpi / 1e3:.0f}k" if cpi else ""),
                va="center", fontsize=9, color=pal.ink)
    labels, seen = [], {}
    for n, c in rows:
        nm = c["name"].replace(f"_{product}_", "_") if product else c["name"]  # mã sản phẩm đã có trong tiêu đề
        key = (n, nm)
        seen[key] = seen.get(key, 0) + 1
        labels.append(f"{n} · {nm[:30]}" + (f" #{seen[key]}" if sum(1 for m, d in rows if m == n and d["name"].replace(f"_{product}_", "_") == nm) > 1 else ""))
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels(labels, fontsize=8.8)
    ax.set_xlim(0, mx / 1e3 * 1.42)
    ax.set_xlabel(f"Spend {LBL['cur_l']} (nghìn VNĐ)")
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=GOOD, label="CPI ≤ 90% mốc"), Patch(color=NEUTRAL, label="trong mốc"),
                       Patch(color=BAD, label="CPI > 130% mốc"),
                       Patch(facecolor="#D5D9E0", hatch="//", edgecolor="#B5BAC4", label="chưa có Install")],
              frameon=False, fontsize=8.5, ncol=4, loc="lower center", bbox_to_anchor=(0.4, -0.2 - 0.3 / max(len(rows), 4)))
    ax.set_title("Camp đang chi tiền: ai tốt, ai kém")
    fig.tight_layout()
    fig.savefig(path, facecolor="white", bbox_inches="tight")
    plt.close(fig)
    return True


# ── HTML ─────────────────────────────────────────────────────────────────────
def kpi_cards(data, pal) -> Raw:
    tot = {p: agg([(data[n][p]["spend"], data[n][p]["installs"]) for n in NETS]) for p in ("day", "prev")}
    cards = []
    for label, key, fmt, lower_better in (("Tổng Spend", "spend", vnd, None), ("Tổng Install", "installs", lambda v: num(v), False),
                                          ("CPI tổng", "cpi", vnd, True)):
        d, p = tot["day"][key], tot["prev"][key]
        dd = delta_pct(d, p)
        colour = pal.muted
        if dd and lower_better is not None and d is not None and p:
            better = (d < p) if lower_better else (d > p)
            colour = GOOD_INK if better else BAD_INK
        arrow = "" if not dd else ("▲ " if d > p else "▼ ")
        cards.append(
            f'<td width="33%" style="padding:0 4px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" '
            f'style="background:{pal.head_bg};border:1px solid {pal.border};border-radius:6px;"><tr><td style="padding:12px 14px;">'
            f'<div style="font-size:11px;color:{pal.muted};text-transform:uppercase;letter-spacing:.6px;">{label}</div>'
            f'<div style="font-size:26px;font-weight:700;color:{pal.ink};line-height:1.25;">{fmt(d)}</div>'
            f'<div style="font-size:12px;font-weight:600;color:{colour};">{arrow}{dd or "chưa có kỳ so sánh"}'
            f'<span style="font-weight:400;color:{pal.muted};"> {LBL["vs"]}</span></div></td></tr></table></td>')
    return Raw('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:4px -4px 8px;'
               'width:calc(100% + 8px);"><tr>' + "".join(cards) + "</tr></table>")


def net_strip(data, ins, pal) -> Raw:
    col = net_colors(pal)
    rows = []
    for n in NETS:
        d = data[n]
        say = (ins.get("networks") or {}).get(n, "")
        if d["error"] and not d["camps"]:
            say = f"Chưa lấy được số hôm nay ({d['error'][:80]})."
        dd = delta_pct(d["day"]["cpi"], d["prev"]["cpi"])
        rows.append(
            f'<tr><td style="padding:7px 8px;border-bottom:1px solid {pal.border};width:96px;vertical-align:top;">'
            f'<span style="display:inline-block;width:10px;height:10px;border-radius:2px;background:{col[n]};margin-right:6px;"></span>'
            f'<strong>{n}</strong></td>'
            f'<td style="padding:7px 8px;border-bottom:1px solid {pal.border};white-space:nowrap;vertical-align:top;font-size:12.5px;color:{pal.muted};">'
            f'{vnd(d["day"]["spend"])} · {num(d["day"]["installs"])} install<br>CPI <strong style="color:{pal.ink};">{vnd(d["day"]["cpi"])}</strong>'
            f'{f" ({dd})" if dd else ""}</td>'
            f'<td style="padding:7px 8px;border-bottom:1px solid {pal.border};font-size:13px;vertical-align:top;">{say}</td></tr>')
    return Raw('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-collapse:collapse;'
               'margin-bottom:6px;">' + "".join(rows) + "</table>")


def img(cid, alt) -> Raw:
    return Raw(f'<img src="cid:{cid}" alt="{alt}" width="752" style="display:block;width:100%;max-width:752px;height:auto;'
               f'border:0;margin:2px 0 10px;">')


P_TONE = {"P1": "bad", "P2": None, "P3": "good"}


def build(product: str, day: str, meta: dict, net: dict, ins: dict, out_dir: Path, subject: str, qual: dict | None = None, kind: str = "daily"):
    out_dir.mkdir(parents=True, exist_ok=True)
    LBL.clear()
    LBL.update(LABELS[kind])
    pal = load_palette(product)
    style(pal)
    data = collect(meta, net)
    inline = {}
    charts = (("mix", chart_mix, "Tỷ trọng Spend và Install theo network"),
              ("cpi", chart_cpi, "CPI theo network"),
              ("camps", chart_camps, "Camp theo Spend và CPI"))
    for cid, fn, _ in charts:
        p = out_dir / f"{cid}.png"
        if (fn(data, pal, p, product) if fn is chart_camps else fn(data, pal, p)) is not False:
            inline[cid] = p

    qual = qual or {}
    if qual.get("slices"):
        p = out_dir / "quality.png"
        (chart_quality_weekly if qual.get("kind") == "weekly" else chart_quality)(qual, pal, p)
        inline["quality"] = p

    if kind in ("weekly", "monthly"):
        a, b = (meta.get("period") or f"{day}..{day}").split("..")
        wk = "Tháng" if kind == "monthly" else "Tuần"
        sub = (f"{wk} {a[8:]}/{a[5:7]} – {b[8:]}/{b[5:7]}/{b[:4]} so với {wk.lower()} liền trước · Meta + TikTok + AppLovin · tất cả quy VNĐ")
    else:
        sub = f"Số ngày {day[8:]}/{day[5:7]}/{day[:4]} so với ngày liền trước · Meta + TikTok + AppLovin · tất cả quy VNĐ"
    mail = Email(pal, kicker=f"{GROUP_NAME} · {pal.brand}", title=LBL["title"], role="Paid Ads Specialist (AI)", subtitle=sub, subject=subject)
    mail.greeting("Chào team,")
    if ins.get("headline"):
        mail.callout(ins["headline"])
    mail.raw(kpi_cards(data, pal), "")
    mail.raw(net_strip(data, ins, pal), "")
    if "mix" in inline:
        mail.raw(img("mix", "Tỷ trọng Spend và Install theo network"), "")
    if "cpi" in inline:
        mail.raw(img("cpi", "CPI theo network"), "")
    if "camps" in inline:
        mail.raw(img("camps", "Camp theo Spend và CPI"), "")

    if qual.get("slices") and qual.get("kind") == "weekly":
        mail.section("Hành vi người dùng in-app — xu hướng 8 tuần", "(GA4 · retention, mức tương tác, tô màu, paywall)")
        if ins.get("quality"):
            mail.paragraph(ins["quality"])
        mail.raw(quality_table(qual, pal, WEEKLY_ROWS), "")
        mail.raw(img("quality", "Xu hướng 8 tuần hành vi in-app"), "")
        if qual.get("ga4_note"):
            mail.note(qual["ga4_note"])
        mail.note("Retention theo cohort cài trong tuần (D1 = còn mở app hôm sau, D3 = sau 3 ngày); n = số người cài. Event, session, phút, lượt tô xong = tổng ÷ tổng "
                  "người dùng hoạt động theo ngày. Lượt tô xong = color_fm_session_end. Mua/thấy paywall = user-ngày mua xong ÷ user-ngày thấy paywall. "
                  "Toàn app = Android + iOS mọi thị trường; US · iOS = nơi chiến dịch đang chạy.")
    elif qual.get("slices"):
        mail.section("Chất lượng người dùng sau cài", "(GA4 · retention D1/D3, event, session, thời lượng)")
        if ins.get("quality"):
            mail.paragraph(ins["quality"])
        mail.raw(quality_table(qual, pal), "")
        mail.raw(img("quality", "Retention và mức tương tác 7 ngày"), "")
        if qual.get("ga4_note"):
            mail.note(qual["ga4_note"])
        mail.note("Retention D1/D3 tính theo ngày quan sát: D1 = người cài hôm trước hôm qua còn mở app hôm qua; D3 = người cài 3 ngày trước. "
                  "n = số người cài của cohort (n nhỏ thì biến động mạnh). Toàn app = Android + iOS mọi thị trường; US · iOS = nơi chiến dịch đang chạy.")
    if ins.get("problems"):
        mail.section("Vấn đề cần chú ý")
        mail.table([Col("Mức", 8), Col("Network", 14), Col("Vấn đề", 78)],
                   [Row([toned(p.get("p", ""), P_TONE.get(p.get("p"))), p.get("network", ""), p.get("text", "")])
                    for p in ins["problems"]])
    if ins.get("actions"):
        mail.section("Đề xuất — chờ bạn duyệt", "(không tự thực thi)")
        mail.table([Col("Mức", 7), Col("Network", 11), Col("Đề xuất", 36), Col("Lý do", 28), Col("Kỳ vọng", 18)],
                   [Row([toned(a.get("p", ""), P_TONE.get(a.get("p"))), a.get("network", ""), a.get("action", ""),
                         a.get("why", ""), a.get("metric", "")]) for a in ins["actions"]])
    notes = [f"Báo cáo đầy đủ (số từng camp / ad set / ad) nằm ở file .md đính kèm."]
    if ins.get("note"):
        notes.insert(0, ins["note"])
    fx = next((n.get("note") for n in net.get("networks", []) if n.get("network") == "AppLovin" and n.get("note")), None)
    if fx and "USD" not in " ".join(notes):
        notes.insert(1, fx.split(". Ngày")[0] + ".")
    mail.note(" ".join(notes))

    html = mail.render_html()
    (out_dir / "ua_daily.html").write_text(html, encoding="utf-8")
    text = mail.render_text()
    (out_dir / "ua_daily.txt").write_text(text, encoding="utf-8")
    return out_dir / "ua_daily.html", out_dir / "ua_daily.txt", inline


def screenshot(out_dir: Path, section: str | None = None) -> Path:
    """Chụp bản dựng bằng Playwright (ảnh cid → data URI trong bộ nhớ) để soi bằng mắt trước khi đổi/gửi. section = tiêu đề mục để cắt từ đó xuống."""
    import base64
    import re

    from playwright.sync_api import sync_playwright

    html = (out_dir / "ua_daily.html").read_text(encoding="utf-8")
    html = re.sub(r"cid:([a-z]+)", lambda m: "data:image/png;base64," + base64.b64encode((out_dir / f"{m.group(1)}.png").read_bytes()).decode(), html)
    shot = out_dir / "shot.png"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 860, "height": 900})
        pg.set_content(html)
        if section and pg.locator(f"text={section}").count():
            y = pg.locator(f"text={section}").first.bounding_box()["y"]
            pg.screenshot(path=str(shot), full_page=True, clip={"x": 0, "y": max(y - 20, 0), "width": 860, "height": 900})
        else:
            pg.screenshot(path=str(shot), full_page=True)
        b.close()
    return shot


def load_json(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8")) if p and Path(p).exists() else {}
    except (OSError, ValueError):
        return {}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", required=True)
    ap.add_argument("--meta", required=True)
    ap.add_argument("--net", required=True)
    ap.add_argument("--insights")
    ap.add_argument("--kind", choices=("daily", "weekly"), default="daily")
    ap.add_argument("--eng", help="CSV engagement GA4 hằng ngày")
    ap.add_argument("--ret", help="CSV retention GA4 hằng ngày")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--shot", nargs="?", const="", metavar="MỤC", help="Chụp bản dựng ra shot.png (có thể kèm tiêu đề mục để cắt từ đó)")
    ap.add_argument("--subject", default="UA Daily Report")
    a = ap.parse_args()
    meta, net = load_json(a.meta), load_json(a.net)
    qfn = quality_weekly_data if a.kind == "weekly" else quality_data
    qual = qfn(a.eng, a.ret, meta.get("date", "")) if a.eng else {}
    html, txt, inline = build(a.product, meta.get("date", ""), meta, net, load_json(a.insights), Path(a.out_dir), a.subject, qual, a.kind)
    if a.shot is not None:
        print(screenshot(Path(a.out_dir), a.shot or None))
    print(html)
    print(" ".join(f"{k}={v}" for k, v in inline.items()))


if __name__ == "__main__":
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    main()
