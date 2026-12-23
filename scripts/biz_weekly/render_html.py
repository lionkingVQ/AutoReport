#!/usr/bin/env python3
"""render_html.py — trang trực quan của báo cáo kinh doanh tuần (một file HTML tự chứa).

Đọc `<nhóm>_facts.json` (số) + báo cáo `.md` đã chốt (lấy các ý của mục A — chữ KHÔNG viết
trong code) → `Portfolio/Reports/Visual/all_visual_all_<YYYYMM>_biz-weekly-<slug>_<tuần>.html`.
Khuôn trang cố định: thẻ KPI (nhóm + từng app) → phân rã Δ Re từng app → xu hướng 8 tuần → top ô
thị trường × nền tảng → độ phủ dữ liệu. Không thư viện ngoài, SVG vẽ tay theo MỘT thang mỗi biểu đồ.

Dùng:
    python scripts/biz_weekly/render_html.py --group <nhóm> --week 2026-W37 --report <đường dẫn .md>
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402
import render_md as R  # noqa: E402

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

#: màu nhận diện từng app theo THỨ TỰ khai trong nhóm (không gắn mã app vào code)
#: MỘT hue cho mọi app (visualizer: multi-series = 1 hue × độ đậm); app phân biệt bằng nhãn
SERIES = ["--accent", "--accent", "--accent", "--accent", "--accent"]

CSS = """
:root{--bg:#f7f7f5;--panel:#ffffff;--ink:#1b2130;--muted:#5b6475;--line:#e2e2dc;--accent:#1f5fae;--up:#1f7a4d;--down:#b4461f;
color-scheme:light}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#121418;--panel:#1a1d24;--ink:#e9ebef;--muted:#9aa2b1;
--line:#2c313b;--accent:#6aa2e8;--up:#5cc28f;--down:#ec8a5f;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#121418;--panel:#1a1d24;--ink:#e9ebef;--muted:#9aa2b1;--line:#2c313b;--accent:#6aa2e8;
--up:#5cc28f;--down:#ec8a5f;color-scheme:dark}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--ink);font:15px/1.55 "Be Vietnam Pro",system-ui,-apple-system,"Segoe UI",sans-serif;margin:0}
.wrap{max-width:1180px;margin:0 auto;padding-inline:20px;padding-block:28px 56px;display:grid;gap:28px}
h1{font-size:26px;line-height:1.25;margin:0;text-wrap:balance;font-weight:700}
h2{font-size:17px;margin:0 0 12px;font-weight:600;scroll-margin-top:24px}
.eyebrow{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.meta{color:var(--muted);font-size:13px}
.num,td.n,.kpi .v{font-family:"JetBrains Mono",ui-monospace,Menlo,monospace;font-variant-numeric:tabular-nums}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:18px}
.chot{margin:0;padding-left:18px;display:grid;gap:6px;max-width:80ch}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}
.kpi{background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:14px 16px;display:grid;gap:6px}
.kpi .name{font-weight:600;display:flex;justify-content:space-between;gap:8px}
.kpi .v{font-size:24px;font-weight:600}
.kpi dl{display:grid;grid-template-columns:auto 1fr;gap:2px 12px;margin:0;font-size:13px}
.kpi dt{color:var(--muted)}.kpi dd{margin:0;text-align:right;white-space:nowrap}
.pill{font-size:11px;padding:1px 8px;border-radius:99px;border:1px solid var(--line);color:var(--muted);align-self:center}
.up{color:var(--up)}.down{color:var(--down)}
.grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:12px}
svg{display:block;width:100%;height:auto}
svg text{fill:var(--muted);font:10.5px "Be Vietnam Pro",system-ui,sans-serif}
svg .lbl{fill:var(--ink)}
.tbl{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:13px}
th,td{padding:6px 8px;border-bottom:1px solid var(--line);text-align:left;white-space:nowrap}
th{color:var(--muted);font-weight:500}td.n,th.n{text-align:right}
tbody tr{transition:background-color .15s ease}
tbody tr:hover{background:color-mix(in srgb,var(--accent) 6%,transparent)}
a{color:var(--accent);transition:color .15s ease,text-decoration-color .15s ease}
.kpi{transition:border-color .15s ease}.kpi:hover{border-color:var(--muted)}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.note{font-size:13px;color:var(--muted);max-width:90ch}
.prose{max-width:80ch;margin:0 0 8px}
h3{font-size:15px;margin:0 0 10px;font-weight:600}
.toc{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:13px}
.toc a{text-decoration:none}.toc a:hover{text-decoration:underline}
section[id]{scroll-margin-top:16px}
table.mset td .v1{font-family:"JetBrains Mono",ui-monospace,Menlo,monospace;font-variant-numeric:tabular-nums}
table.mset td .v2{font-size:11.5px;color:var(--muted);font-variant-numeric:tabular-nums}
table.mset th{white-space:normal;min-width:90px}
td{vertical-align:top}
.wrap>*,section,.panel,article,.grid3>*,.kpis>*{min-width:0}
.tbl{max-width:100%}
table.md th,table.md td{white-space:normal;min-width:72px;line-height:1.45}
table.md td:first-child,table.md th:first-child{min-width:28px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;transition-duration:.01ms!important}}
@media print{body{background:#fff;color:#000}.panel,.kpi{break-inside:avoid}}
"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700'
         '&family=JetBrains+Mono:wght@400;600&display=swap">')

E = html.escape


def cls(v) -> str:
    return "" if v is None else ("up" if v > 0 else "down" if v < 0 else "")


def chot_from_report(path: Path | None) -> list:
    if not path or not path.exists():
        return []
    txt = path.read_text(encoding="utf-8")
    m = re.search(r"## A\.[^\n]*\n(.*?)\n\|", txt, re.S)
    if not m:
        return []
    out = []
    for line in m.group(1).splitlines():
        if line.startswith("- "):
            s = E(line[2:])
            s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
            s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
            out.append(s)
    return out


def kpi_card(title: str, h: dict, color: str, pill: str = "") -> str:
    re_ = h["re"]
    rows = [("Re — so tuần trước", R.dpct(re_["d_pop"]), cls(re_["d_pop"])),
            ("Re — so cùng kỳ", R.dpct(re_["d_yoy"]), cls(re_["d_yoy"])),
            ("Số đơn (đơn)", f"{R.num(h['orders']['cur'])} · {R.dpct(h['orders']['d_pop'])}", ""),
            ("User tổng (người)", f"{R.num(h['users']['cur'])} · {R.dpct(h['users']['d_pop'])}", ""),
            ("%CR_Tổng", f"{R.rate(h['cr_tong']['cur'])} · {R.dpp(h['cr_tong']['cur'], h['cr_tong']['pop'])}", ""),
            ("ARPPU (VND/đơn)", f"{R.money(h['arppu']['cur'])} · {R.dpct(h['arppu']['d_pop'])}", ""),
            ("Me/Re", R.rate(h["me_re"]["cur"]), "")]
    dl = "".join(f"<dt>{E(k)}</dt><dd class='num {c}'>{E(v)}</dd>" for k, v, c in rows)
    p = f"<span class='pill'>{E(pill)}</span>" if pill else ""
    return (f"<article class='kpi'><div class='name'><span>{E(title)}</span>{p}</div>"
            f"<div class='v'>{E(R.money(re_['cur']))}</div><div class='meta'>Re tuần (VND)</div><dl>{dl}</dl></article>")


def decomp_svg(e: dict, color: str) -> str:
    """Thanh ngang đóng góp Δ Re (so tuần trước), MỘT thang cho mọi nhánh của app."""
    d = e["decomp"]["pop"]
    if not d:
        return "<p class='note'>Không đủ số để phân rã.</p>"
    if d.get("kieu") == "don_x_arppu":   # bản sớm: User tổng chưa về đủ → tách theo Số đơn × ARPPU
        head = [("do Số đơn", d["parts"]["don"]), ("do ARPPU", d["parts"]["arppu"])]
    else:
        head = [("do User", d["parts"]["user"]), ("do CR", d["parts"]["cr"]), ("do ARPPU", d["parts"]["arppu"])]
    parts = head + [("do Web", d["parts"]["web"]), ("do Admob", d["parts"]["admob"]), ("Δ Re", d["total"])]
    W, rowh, lw, vw = 380, 26, 66, 76   # nhãn nhánh | vùng thanh | cột giá trị cố định bên phải
    mx = max(abs(v) for _, v in parts) or 1
    x0, x1 = lw, W - vw
    mid = x0 + (x1 - x0) / 2
    half = (x1 - x0) / 2 - 2
    H = rowh * len(parts) + 10
    g = [f"<line x1='{mid}' y1='0' x2='{mid}' y2='{H - 6}' stroke='var(--line)' stroke-width='1'/>"]
    for i, (name, v) in enumerate(parts):
        y = 6 + i * rowh
        w = abs(v) / mx * half
        x = mid if v >= 0 else mid - w
        total = name == "Δ Re"
        fill = "var(--ink)" if total else f"var({color})"
        g.append(f"<text x='0' y='{y + 15}' class='lbl'>{E(name)}</text>")
        g.append(f"<rect x='{x:.1f}' y='{y + 4}' width='{max(w, 1):.1f}' height='14' rx='2' fill='{fill}'/>")
        cls_ = "up" if v > 0 else ("down" if v < 0 else "")
        g.append(f"<text x='{W - 2}' y='{y + 15}' text-anchor='end' class='lbl'>{E(R.signed_money(v))}</text>")
    return (f"<svg viewBox='0 0 {W} {H}' role='img' aria-label='Phân rã Δ Re so tuần trước'>{''.join(g)}</svg>")


def trend_svg(rows: list, key: str, color: str, fmt) -> str:
    vals = [r[key] for r in rows]
    ok = [v for v in vals if v is not None]
    if not ok:
        return ""
    W, H, l, r_, t, b = 320, 120, 8, 8, 18, 22
    lo, hi = min(ok), max(ok)
    if hi == lo:
        hi = lo + 1
    n = len(vals)
    xs = [l + i * (W - l - r_) / max(n - 1, 1) for i in range(n)]
    ys = [None if v is None else t + (1 - (v - lo) / (hi - lo)) * (H - t - b) for v in vals]
    pts = [(x, y) for x, y in zip(xs, ys) if y is not None]
    path = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = path + f" L{pts[-1][0]:.1f},{H - b} L{pts[0][0]:.1f},{H - b} Z"
    g = [f"<line x1='{l}' y1='{H - b}' x2='{W - r_}' y2='{H - b}' stroke='var(--line)'/>",
         f"<path d='{area}' fill='var({color})' opacity='0.12'/>",
         f"<path d='{path}' fill='none' stroke='var({color})' stroke-width='2'/>"]
    ex, ey = pts[-1]
    g.append(f"<circle cx='{ex:.1f}' cy='{ey:.1f}' r='3.5' fill='var({color})'/>")
    g.append(f"<text x='{W - r_}' y='12' text-anchor='end' class='lbl'>{E(fmt(vals[-1]))}</text>")
    g.append(f"<text x='{l}' y='12'>{E(fmt(hi))} cao nhất</text>")
    for i in (0, n - 1):
        g.append(f"<text x='{xs[i]:.1f}' y='{H - 6}' text-anchor='{'start' if i == 0 else 'end'}'>"
                 f"{E(rows[i].get('nhan') or rows[i]['week'][-3:])}</text>")
    return f"<svg viewBox='0 0 {W} {H}' role='img' aria-label='Xu hướng {E(key)}'>{''.join(g)}</svg>"


def cells_table(e: dict) -> str:
    ok = R._share_ok(e, "pop")
    rows = []
    for r in e["top_cells"]["pop"]:
        u = R.num(r["users_cur"]) if r["users_cur"] is not None else "— (Web)"
        share = "—" if (r["share_d"] is None or not ok) else R._vn(r["share_d"], 0) + "%"
        rows.append(f"<tr><td>{E(r['o'])}</td><td class='n'>{E(R.money(r['re_cur']))}</td>"
                    f"<td class='n {cls(r['d_re'])}'>{E(R.signed_money(r['d_re']))}</td><td class='n'>{E(share)}</td>"
                    f"<td class='n'>{E(u)}</td><td class='n'>{E(R.rate(r['cr_cur']))} ({E(R.rate(r['cr_base']))})</td></tr>")
    return ("<div class='tbl'><table><thead><tr><th>Ô</th><th class='n'>Re tuần (VND)</th><th class='n'>Δ Re so tuần trước (VND)</th>"
            "<th class='n'>% của Δ</th><th class='n'>User tổng (người)</th><th class='n'>%CR_Tổng (tuần trước)</th></tr></thead>"
            f"<tbody>{''.join(rows)}</tbody></table></div>")


def coverage_notes(f: dict) -> list:
    out = []
    cur_end = f["_period"]["cur"][1]
    for code, e in f["products"].items():
        paid = e.get("paid") or {}
        stale = [ch for ch, v in (paid.get("kenh") or {}).items() if not v.get("phu_ky")]
        if stale:
            out.append(f"{code}: paid ads chưa phủ tới {cur_end} ở {', '.join(stale)}.")
        fr = e["freshness"]
        if not fr["du"]:
            out.append(f"{code}: User tổng chưa đủ ngày {', '.join(fr['ngay_thieu_user'])}.")
    if not out:
        out.append("Mọi nguồn phủ đủ kỳ.")
    return out


# ───────────────────────────────────────────────────────────── đọc báo cáo .md
def _inline(t: str) -> str:
    t = E(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"<a href='\2'>\1</a>", t)
    return t


def md_section(txt: str, letter: str) -> str:
    """Phần `## <letter>. …` của báo cáo, tới trước `## ` kế tiếp."""
    m = re.search(rf"^## {re.escape(letter)}\.[^\n]*\n(.*?)(?=^## |\Z)", txt, re.S | re.M)
    return m.group(1).strip() if m else ""


def md_to_html(block: str) -> str:
    """Markdown tối giản của báo cáo → HTML: bảng `|…|`, gạch đầu dòng, đoạn, trích dẫn."""
    out, lines, i = [], block.splitlines(), 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i]); i += 1
            cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
            head, body = cells[0], [r for r in cells[2:]]
            out.append("<div class='tbl'><table class='md'><thead><tr>" + "".join(f"<th>{_inline(h)}</th>" for h in head)
                       + "</tr></thead><tbody>" + "".join(
                           "<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in r) + "</tr>" for r in body)
                       + "</tbody></table></div>")
            continue
        if ln.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(lines[i][2:]); i += 1
            out.append("<ul class='chot'>" + "".join(f"<li>{_inline(x)}</li>" for x in items) + "</ul>")
            continue
        if ln.startswith("<!--") or not ln.strip() or ln.startswith("#"):
            i += 1
            continue
        if ln.startswith(">"):
            out.append(f"<p class='note'>{_inline(ln.lstrip('> '))}</p>")
        else:
            out.append(f"<p class='prose'>{_inline(ln)}</p>")
        i += 1
    return "".join(out)


# ───────────────────────────────────────────────────────────── bộ chỉ số
METRIC_SETS = [
    ("Doanh thu", "VND", ["re", "iap", "admob", "mobile", "web"]),
    ("Đơn và chuyển đổi", None, ["orders", "cr_tong", "arppu"]),
    ("Người dùng", "người", ["users", "new", "returning", "users_ads", "users_org"]),
    ("Chi phí và hiệu quả chi", None, ["me_total", "me", "cpi_ads", "me_re", "net", "re_per_me_ads"]),
]
_EXTRA = {"new": "New User Tổng (người)", "returning": "Returning User (người)"}


def _metric_cell(block: dict, k: str) -> str:
    if k in ("new", "returning"):
        u = block.get("_split") or {}
        if not u:
            return "<td class='n'>—</td>"
        cur, dp, dy = u["cur"][k], u["d_pop"][k], u["d_yoy"][k]
        val = R.num(cur)
        dpop, dyoy = R.dpct(dp), R.dpct(dy)
        cp, cy = cls(dp), cls(dy)
    else:
        h = block["headline"][k]
        val = R.fmt(k, h["cur"])
        if k in R.RATIOS:
            dpop, dyoy = R.dpp(h["cur"], h["pop"]), R.dpp(h["cur"], h["yoy"])
            cp = cls((h["cur"] or 0) - (h["pop"] or 0) if h["pop"] is not None else None)
            cy = cls((h["cur"] or 0) - (h["yoy"] or 0) if h["yoy"] is not None else None)
        elif k == "re_per_me_ads":
            val = R._vn(h["cur"], 2) if h["cur"] is not None else "—"
            dpop, dyoy, cp, cy = R.dpct(h.get("d_pop")), R.dpct(h.get("d_yoy")), cls(h.get("d_pop")), cls(h.get("d_yoy"))
        else:
            dpop, dyoy, cp, cy = R.dpct(h.get("d_pop")), R.dpct(h.get("d_yoy")), cls(h.get("d_pop")), cls(h.get("d_yoy"))
    return (f"<td class='n'><div class='v1'>{E(val)}</div>"
            f"<div class='v2'><span class='{cp}'>{E(dpop)}</span> · <span class='{cy}'>{E(dyoy)}</span></div></td>")


def metric_sets(f: dict) -> str:
    codes = f["_products"]
    ents = [("Cả nhóm", {"headline": f["group"]["headline"], "_split": _group_split(f)})] + [
        (c, {"headline": f["products"][c]["headline"], "_split": f["products"][c].get("user_split")}) for c in codes]
    html = []
    for title, unit, keys in METRIC_SETS:
        head = "".join(f"<th class='n'>{E(_EXTRA.get(k) or R.LABEL.get(k, k))}</th>" for k in keys)
        body = "".join("<tr><th>" + E(name) + "</th>" + "".join(_metric_cell(b, k) for k in keys) + "</tr>"
                       for name, b in ents)
        html.append(f"<article class='panel'><h3>{E(title)}</h3><div class='tbl'><table class='mset'>"
                    f"<thead><tr><th></th>{head}</tr></thead><tbody>{body}</tbody></table></div></article>")
    return ("<p class='note'>Mỗi ô: giá trị tuần này, dòng dưới là thay đổi so tuần trước · so cùng kỳ năm trước "
            "(tỷ lệ thì tính bằng điểm %). Cột chi phí so cùng kỳ để trống khi năm trước thiếu khoản chi.</p>"
            + "".join(html))


def _group_split(f: dict) -> dict:
    tot = {p: {"new": 0.0, "returning": 0.0} for p in ("cur", "pop", "yoy")}
    for c in f["_products"]:
        u = f["products"][c].get("user_split") or {}
        for p in tot:
            for k in ("new", "returning"):
                v = (u.get(p) or {}).get(k)
                # một app không có số (bản sớm) thì tổng nhóm cũng KHÔNG có số — đừng cộng 0 vào
                tot[p][k] = None if (v is None or tot[p][k] is None) else tot[p][k] + v
    pc = lambda a, b: ((a - b) / b * 100) if (a is not None and b) else None  # noqa: E731
    return {**tot, "d_pop": {k: pc(tot["cur"][k], tot["pop"][k]) for k in ("new", "returning")},
            "d_yoy": {k: pc(tot["cur"][k], tot["yoy"][k]) for k in ("new", "returning")}}


def audit_status(f: dict) -> str:
    a = F.out_dir(f["_period"]["week"]) / f"{f['_group']}_audit.md"
    if not a.exists():
        return "Chưa chạy bước rà độc lập cho tuần này."
    head = a.read_text(encoding="utf-8").splitlines()[2] if len(a.read_text(encoding="utf-8").splitlines()) > 2 else ""
    return re.sub(r"\*\*", "", head).replace("Kết quả:", "Rà độc lập (cộng lại từ dữ liệu ngày, đối chiếu Power BI):")


def render(f: dict, report: Path | None) -> str:
    grp_label = f["_label"]
    week = F.week_label_vn(f["_period"]["week"])
    cur, pop, yoy = R.md_period(f["_period"])
    codes = f["_products"]
    col = {c: SERIES[i % len(SERIES)] for i, c in enumerate(codes)}
    chot = chot_from_report(report)
    parts = [f"<!-- visualizer: biz_weekly/render_html.py · {E(week)} -->", f"<title>Kinh doanh tuần {E(week)}</title>",
             FONTS, f"<style>{CSS}</style>", "<main class='wrap'>",
             f"<header style='display:grid;gap:6px'><div class='eyebrow'>Báo cáo kinh doanh tuần · {E(week)}</div>"
             f"<h1>{E(grp_label)} — {E(cur)}</h1>"
             f"<div class='meta'>So tuần trước {E(pop)} · so cùng kỳ {E(yoy)} · Re = IAP + Admob + Mobile + Web · "
             f"yêu cầu bởi {E(f['_requested_by'])}</div></header>"]
    txt = report.read_text(encoding="utf-8") if (report and report.exists()) else ""
    nav = [("tong-quan", "Tổng quan"), ("chi-so", "Bộ chỉ số"), ("van-de", "Vấn đề chính"),
           ("gia-thuyet", "Giả thuyết và việc cần kiểm"), ("hanh-dong", "Hành động"),
           ("phan-ra", "Phân rã doanh thu"), ("xu-huong", "Xu hướng"), ("o-thi-truong", "Thị trường"),
           ("du-lieu", "Độ tin cậy dữ liệu")]
    parts.append("<nav class='toc'>" + " · ".join(f"<a href='#{a}'>{E(b)}</a>" for a, b in nav) + "</nav>")
    early = bool(f.get("_ban_som"))
    if early:
        parts.append("<section class='panel' role='note'><h2>Bản sớm</h2><p class='prose'><code>User tổng</code> của "
                     "tuần này chưa về đủ từ nguồn, nên User, %CR_Tổng, CPI và phần tách theo User × CR đang để "
                     "trống (—). Doanh thu, Số đơn, ARPPU và chi phí đã đủ. Trang sẽ được cập nhật khi nguồn về "
                     "đủ user.</p></section>")
    if chot:
        parts.append("<section class='panel' id='tong-quan'><h2>Tổng quan tuần</h2><ul class='chot'>"
                     + "".join(f"<li>{c}</li>" for c in chot) + "</ul></section>")
    else:
        parts.append("<section class='panel' id='tong-quan'><h2>Tổng quan tuần</h2><p class='note'>Tuần này chưa có "
                     "phần diễn giải — trang chỉ có số.</p></section>")
    cards = [kpi_card("Cả nhóm", f["group"]["headline"], "--ink")]
    for c in codes:
        e = f["products"][c]
        sh = e.get("share_of_group_d", {}).get("pop")
        pill = f"{R._vn(sh, 0)}% Δ nhóm" if sh is not None else ""
        cards.append(kpi_card(c, e["headline"], col[c], pill))
    parts.append(f"<section id='chi-so'><h2>Bộ chỉ số tổng quan</h2><div class='kpis'>{''.join(cards)}</div></section>")
    parts.append(f"<section style='display:grid;gap:12px'>{metric_sets(f)}</section>")
    for sid, letter, title in (("van-de", "C", "Vấn đề chính tuần này"),
                               ("gia-thuyet", "D", "Giả thuyết và việc cần kiểm"),
                               ("hanh-dong", "E", "Hành động")):
        body = md_section(txt, letter)
        if body:
            parts.append(f"<section class='panel' id='{sid}'><h2>{E(title)}</h2>{md_to_html(body)}</section>")
    dec = "".join(f"<article class='panel'><h2 style='color:var({col[c]})'>{E(c)}</h2>{decomp_svg(f['products'][c], col[c])}</article>"
                  for c in codes)
    parts.append("<section id='phan-ra'><h2>Δ Re so tuần trước tách theo nhánh (đơn vị: VND)</h2>"
                 "<p class='note'>Mỗi thanh là phần tiền (VND) của Δ Re do một nhân tố thay đổi — không phải số "
                 + ("user hay số đơn. Bản sớm: Transfer = Số đơn app × ARPPU (Transfer / đơn app), chưa tách "
                    "User × CR vì User tổng chưa về đủ; " if early else
                    "user hay số đơn. Transfer = User tổng × CR (đơn app / User tổng) × ARPPU (Transfer / đơn app); ")
                 + "Admob và Web đứng riêng. Các thanh cộng đúng bằng Δ Re.</p>"
                 f"<div class='grid3'>{dec}</div></section>")
    tr = []
    for c in codes:
        rows = f["trend"]["products"][c]
        tr.append(f"<article class='panel'><h2 style='color:var({col[c]})'>{E(c)}</h2>"
                  f"<div class='eyebrow'>Re (VND)</div>{trend_svg(rows, 're', col[c], R.money)}"
                  f"<div class='eyebrow'>%CR_Tổng (%)</div>{trend_svg(rows, 'cr_tong', col[c], R.rate)}"
                  f"<div class='eyebrow'>User tổng (người)</div>{trend_svg(rows, 'users', col[c], R.num)}</article>")
    parts.append(f"<section id='xu-huong'><h2>Xu hướng {len(f['trend']['weeks'])} tuần</h2><div class='grid3'>{''.join(tr)}</div></section>")
    ct = "".join(f"<article class='panel'><h2 style='color:var({col[c]})'>{E(c)}</h2>{cells_table(f['products'][c])}</article>"
                 for c in codes)
    parts.append(f"<section id='o-thi-truong'><h2>Ô thị trường × nền tảng đóng góp Δ lớn nhất</h2><div style='display:grid;gap:12px'>{ct}</div></section>")
    gaps = md_section(txt, "F")
    parts.append("<section class='panel' id='du-lieu'><h2>Độ tin cậy dữ liệu</h2>"
                 + f"<p class='prose'>{E(audit_status(f))}</p><ul class='chot'>"
                 + "".join(f"<li>{E(x)}</li>" for x in coverage_notes(f)) + "</ul>"
                 + (f"<h3>Dữ liệu còn thiếu</h3>{md_to_html(gaps)}" if gaps else "")
                 + (f"<p class='note'>Báo cáo đầy đủ: <code>{E(str(report.relative_to(ROOT)))}</code></p>" if report else "")
                 + "</section>")
    parts.append("</main>")
    return "\n".join(parts)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--group", required=True)
    ap.add_argument("--week", required=True)
    ap.add_argument("--report", default=None, help="báo cáo .md đã qua The Evil (lấy mục A)")
    a = ap.parse_args(argv)
    grp, _ = F.load_group(a.group)
    f = json.loads((F.out_dir(a.week) / f"{a.group}_facts.json").read_text(encoding="utf-8"))
    rep = (ROOT / a.report) if a.report else None
    yyyymm = f["_period"]["cur"][1][:7].replace("-", "")
    out = ROOT / "Portfolio" / "Reports" / "Visual" / f"all_visual_all_{yyyymm}_biz-weekly-{grp['slug']}_{a.week}.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(f, rep), encoding="utf-8")
    print(f"[biz_weekly] trang trực quan → {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
