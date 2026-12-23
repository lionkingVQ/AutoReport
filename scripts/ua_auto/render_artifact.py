#!/usr/bin/env python3
"""Renderer Artifact 2 tầng cho báo cáo UA tự động.

Tầng TỔNG (exec) — cho quản lý: gộp theo NHÓM NGÔN NGỮ (đọc từ config lúc chạy),
mỗi nhóm một dòng: Install tổng · Install Ads · Organic · Chi tiêu · CPI, kèm Δ liền kỳ & YoY.
Tầng DỰ ÁN — chi tiết: chọn 1 app → bảng overview (thị trường × nền tảng) + paid theo kênh
(giữ đơn vị tiền gốc) + phễu ASO.

KHÔNG tự tính lại số — chỉ ĐỌC ba file lát (`paid_slices.json`, `ov_slices.json`,
`aso_slices.json`) mà scripts/ua_weekly sinh ra, rồi TRÌNH BÀY. Phân tích/nhận định do lớp
điều phối (AI) điền qua tham số `analysis`; thiếu thì để chỗ trống có nhãn.

CLI (dựng thử từ slice có sẵn):
    python scripts/ua_auto/render_artifact.py --period-dir Portfolio/Reports/UA/weekly/2026-07-01_2026-07-31 --out /tmp/ua.html
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


# ------------------------------------------------------------------ dữ liệu

def lang_groups() -> dict:
    cfg = json.loads((ROOT / "config" / "keyword_taxonomy.json").read_text(encoding="utf-8"))
    return cfg["portfolio_categories"]["language_groups"]


def product_names() -> dict:
    p = json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8"))["projects"]
    return {k: (v.get("name") or k) for k, v in p.items() if isinstance(v, dict)}


def _load(period_dir: Path, name: str) -> dict:
    f = period_dir / name
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def _pct(cur, pop):
    if pop in (None, 0) or cur is None:
        return None
    return (cur - pop) / pop * 100.0


def _split(key: str):
    parts = key.split("|")
    return (parts + ["", "", ""])[:3]


def build_model(period_dir: Path) -> dict:
    """Gộp lát thành mô hình 2 tầng. Tất cả số lấy nguyên từ lát, không tính lại cách đo."""
    ov = _load(period_dir, "ov_slices.json").get("slices", {})
    paid = _load(period_dir, "paid_slices.json").get("slices", {})
    aso = _load(period_dir, "aso_slices.json").get("slices", {})
    groups = lang_groups()
    names = product_names()
    lang_of = {app: g for g, spec in groups.items() for app in (spec.get("apps") or [])}

    # ---- tầng tổng: gộp ov theo nhóm ngôn ngữ (Install/Organic/Ads/Chi tiêu là số CỘNG ĐƯỢC)
    def zero():
        return {p: {"total": 0.0, "ads": 0.0, "organic": 0.0, "spend": 0.0} for p in ("cur", "pop", "yoy")}

    exec_rows = {g: {"label": spec["label"], "apps": set(), "agg": zero(),
                     "missing": []} for g, spec in groups.items()}
    for key, s in ov.items():
        if s.get("state") != "ok":
            continue
        code, plat, mkt = _split(key)
        g = lang_of.get(code)
        if not g:
            continue
        exec_rows[g]["apps"].add(code)
        for p in ("cur", "pop", "yoy"):
            a = exec_rows[g]["agg"][p]
            for fld, sfld in (("total", "total"), ("ads", "ads"), ("organic", "organic"), ("spend", "spend")):
                v = (s.get(sfld) or {}).get(p)
                if isinstance(v, (int, float)):
                    a[fld] += v

    # ---- tầng dự án: gom lát theo mã sản phẩm
    projects: dict[str, dict] = {}
    for code in names:
        projects[code] = {"name": names[code], "lang": lang_of.get(code, "?"),
                          "ov": [], "paid": [], "aso": []}
    for key, s in ov.items():
        code, plat, mkt = _split(key)
        if code in projects:
            projects[code]["ov"].append({"plat": plat, "mkt": mkt, **s})
    for key, s in paid.items():
        code, plat, mkt = _split(key)
        if code in projects:
            projects[code]["paid"].append({"plat": plat, "mkt": mkt, **s})
    for key, s in aso.items():
        code, plat, mkt = _split(key)
        if code in projects:
            projects[code]["aso"].append({"plat": plat, "mkt": mkt, **s})
    # chỉ giữ project có ít nhất một lát
    projects = {k: v for k, v in projects.items() if v["ov"] or v["paid"] or v["aso"]}
    for g in exec_rows.values():
        g["apps"] = sorted(g["apps"])
    return {"exec": exec_rows, "projects": projects, "group_order": list(groups.keys())}


# ------------------------------------------------------------------ HTML

def render(period_dir: Path, out: Path, window_meta: dict | None = None,
           analysis: dict | None = None) -> Path:
    model = build_model(period_dir)
    window_meta = window_meta or {}
    analysis = analysis or {}
    payload = json.dumps({"model": model, "window": window_meta, "analysis": analysis},
                         ensure_ascii=False)
    label = window_meta.get("label") or period_dir.name
    cur = window_meta.get("cur")
    through = (cur[1] if cur else "—")
    html = _PAGE.replace("__PAYLOAD__", payload).replace("__LABEL__", label).replace("__THROUGH__", str(through))
    out.write_text(html, encoding="utf-8")
    return out


_PAGE = r"""<!doctype html>
<html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>UA Weekly — __LABEL__</title>
<style>
:root{--bg:#fff;--fg:#16181d;--ink2:#5b6472;--line:#e6e8ec;--card:#f7f8fa;--pos:#0a7d3c;--neg:#c02626;--accent:#1d5fd6;}
:root:not([data-theme=light]) @media (prefers-color-scheme:dark){}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#111318;--fg:#e8eaed;--ink2:#9aa3b0;--line:#2a2e37;--card:#181b21;--pos:#3ecf7a;--neg:#ff6b6b;--accent:#6ea3ff;}}
:root[data-theme=dark]{--bg:#111318;--fg:#e8eaed;--ink2:#9aa3b0;--line:#2a2e37;--card:#181b21;--pos:#3ecf7a;--neg:#ff6b6b;--accent:#6ea3ff;}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;}
.wrap{max-width:1180px;margin:0 auto;padding:20px 16px 64px;}
h1{font-size:22px;margin:0 0 2px} .sub{color:var(--ink2);font-size:13px;margin-bottom:16px}
.tabs{display:flex;gap:8px;border-bottom:1px solid var(--line);margin-bottom:18px;flex-wrap:wrap}
.tab{padding:9px 14px;border:0;background:none;color:var(--ink2);font-size:15px;cursor:pointer;border-bottom:2px solid transparent}
.tab.on{color:var(--fg);border-bottom-color:var(--accent);font-weight:600}
table{border-collapse:collapse;width:100%;margin:10px 0 22px;font-size:14px}
th,td{padding:8px 10px;text-align:right;border-bottom:1px solid var(--line);white-space:nowrap}
th:first-child,td:first-child{text-align:left}
thead th{color:var(--ink2);font-weight:600;font-size:12.5px;text-transform:uppercase;letter-spacing:.02em}
tbody tr:hover{background:var(--card)}
.tot{font-weight:700;border-top:2px solid var(--line)}
.d{font-size:12px;margin-left:6px} .up{color:var(--pos)} .dn{color:var(--neg)} .flat{color:var(--ink2)}
.badge{display:inline-block;font-size:11px;color:var(--ink2);background:var(--card);border:1px solid var(--line);border-radius:10px;padding:1px 7px;margin-left:6px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:12px 0}
.card h3{margin:0 0 6px;font-size:15px}
.muted{color:var(--ink2);font-size:13px}
select{font-size:15px;padding:7px 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--fg)}
.row{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin-bottom:8px}
.sec{font-size:16px;font-weight:700;margin:22px 0 4px}
button.theme{margin-left:auto;font-size:12px;padding:5px 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink2);cursor:pointer}
.hide{display:none}
</style></head>
<body><div class="wrap">
<div class="row"><div><h1>Báo cáo UA — tuần __LABEL__</h1>
<div class="sub">Số đến ngày __THROUGH__ · so liền kỳ (cùng các thứ tuần trước) & cùng kỳ năm ngoái</div></div>
<button class="theme" id="tt" onclick="tog()">Dark / Light</button></div>
<div class="tabs"><button class="tab on" data-t="exec" onclick="go('exec')">Tổng quan (quản lý)</button>
<button class="tab" data-t="proj" onclick="go('proj')">Chi tiết dự án</button></div>
<div id="p-exec"></div>
<div id="p-proj" class="hide"></div>
</div>
<script>
const D=__PAYLOAD__;
const vn=(x,dec=0)=>x==null||isNaN(x)?"—":Number(x).toLocaleString("vi-VN",{maximumFractionDigits:dec,minimumFractionDigits:dec});
function pct(cur,pop){if(pop==null||pop===0||cur==null)return null;return (cur-pop)/pop*100;}
function dcell(cur,pop,goodDown=false){const p=pct(cur,pop);if(p==null)return '<span class="d flat">·</span>';
 const good=goodDown?p<0:p>0;const cls=Math.abs(p)<0.05?'flat':(good?'up':'dn');const s=(p>0?'+':'')+p.toFixed(1)+'%';
 return '<span class="d '+cls+'">'+s+'</span>';}
function cell(cur,pop,dec=0,goodDown=false){return vn(cur,dec)+dcell(cur,pop,goodDown);}

function execTab(){
 const M=D.model, gs=M.group_order, ex=M.exec; let tot={cur:{},pop:{},yoy:{}};
 ['cur','pop','yoy'].forEach(p=>{tot[p]={total:0,ads:0,organic:0,spend:0};});
 let rows='';
 gs.forEach(g=>{const r=ex[g]; if(!r||!r.apps.length)return; const a=r.agg;
  ['cur','pop','yoy'].forEach(p=>{['total','ads','organic','spend'].forEach(f=>tot[p][f]+=a[p][f]);});
  const cpi=a.cur.ads?a.cur.spend/a.cur.ads:null, cpiP=a.pop.ads?a.pop.spend/a.pop.ads:null;
  rows+=`<tr><td>${r.label} <span class="badge">${r.apps.length} app</span></td>
   <td>${cell(a.cur.total,a.pop.total)}</td><td>${cell(a.cur.ads,a.pop.ads)}</td>
   <td>${cell(a.cur.organic,a.pop.organic)}</td><td>${cell(a.cur.spend,a.pop.spend,0,true)}</td>
   <td>${cell(cpi,cpiP,0,true)}</td></tr>`;});
 const cpiT=tot.cur.ads?tot.cur.spend/tot.cur.ads:null, cpiTP=tot.pop.ads?tot.pop.spend/tot.pop.ads:null;
 rows+=`<tr class="tot"><td>Toàn danh mục</td><td>${cell(tot.cur.total,tot.pop.total)}</td>
  <td>${cell(tot.cur.ads,tot.pop.ads)}</td><td>${cell(tot.cur.organic,tot.pop.organic)}</td>
  <td>${cell(tot.cur.spend,tot.pop.spend,0,true)}</td><td>${cell(cpiT,cpiTP,0,true)}</td></tr>`;
 const an=(D.analysis.exec)||"";
 return `<p class="muted">Tổng theo nhóm ngôn ngữ — Δ so liền kỳ. Chi tiêu quy VND; CPI = Chi tiêu / Install Ads.</p>
  <table><thead><tr><th>Nhóm ngôn ngữ</th><th>Install tổng</th><th>Install Ads</th><th>Organic</th><th>Chi tiêu (VND)</th><th>CPI (VND)</th></tr></thead><tbody>${rows}</tbody></table>
  ${an?`<div class="card"><h3>Nhận định</h3><div>${an}</div></div>`:`<div class="card muted">Nhận định (AI điền khi chạy tự động).</div>`}`;
}

function projTab(){
 const P=D.model.projects, codes=Object.keys(P).sort();
 let opt=codes.map(c=>`<option value="${c}">${c} — ${P[c].name}</option>`).join('');
 return `<div class="row"><label>Chọn dự án:&nbsp;</label><select id="psel" onchange="drawProj()">${opt}</select></div><div id="pbody"></div>`;
}
function drawProj(){
 const c=document.getElementById('psel').value, pr=D.model.projects[c]; if(!pr)return;
 // Overview theo thị trường × nền tảng
 let ov=pr.ov.filter(s=>s.state==='ok').sort((a,b)=>(b.total?.cur||0)-(a.total?.cur||0));
 let ovR=ov.map(s=>`<tr><td>${s.mkt} · ${s.plat}</td><td>${cell(s.total?.cur,s.total?.pop)}</td>
   <td>${cell(s.ads?.cur,s.ads?.pop)}</td><td>${cell(s.organic?.cur,s.organic?.pop)}</td>
   <td>${cell(s.spend?.cur,s.spend?.pop,0,true)}</td><td>${cell(s.cpi?.cur,s.cpi?.pop,0,true)}</td></tr>`).join('');
 // Paid theo kênh (giữ đơn vị gốc)
 let pr2=[]; pr.paid.forEach(s=>{(s.channels||[]).forEach(ch=>pr2.push({mkt:s.mkt,plat:s.plat,...ch}));});
 pr2.sort((a,b)=>(b.cur?.spend||0)-(a.cur?.spend||0));
 let pdR=pr2.map(ch=>`<tr><td>${ch.channel} · ${ch.mkt}/${ch.plat}</td><td>${vn(ch.cur?.spend)} ${ch.currency}${dcell(ch.cur?.spend,ch.pop?.spend,true)}</td>
   <td>${cell(ch.cur?.install,ch.pop?.install)}</td>
   <td>${cell(ch.cur?.spend&&ch.cur?.install?ch.cur.spend/ch.cur.install:null, ch.pop?.spend&&ch.pop?.install?ch.pop.spend/ch.pop.install:null,0,true)}</td></tr>`).join('');
 let anP=(D.analysis.projects&&D.analysis.projects[c])||"";
 document.getElementById('pbody').innerHTML=`
  <div class="sec">Tổng quan cài đặt — ${c}</div>
  <table><thead><tr><th>Thị trường · Nền tảng</th><th>Install tổng</th><th>Install Ads</th><th>Organic</th><th>Chi tiêu</th><th>CPI</th></tr></thead><tbody>${ovR||'<tr><td class="muted">Chưa có số overview</td></tr>'}</tbody></table>
  <div class="sec">Paid Ads theo kênh <span class="muted" style="font-weight:400">(giữ đơn vị tiền gốc, không cộng tổng)</span></div>
  <table><thead><tr><th>Kênh · Thị trường/Nền tảng</th><th>Chi tiêu</th><th>Install</th><th>CPI</th></tr></thead><tbody>${pdR||'<tr><td class="muted">Chưa có số paid</td></tr>'}</tbody></table>
  ${anP?`<div class="card"><h3>Phân tích & Action — ${c}</h3><div>${anP}</div></div>`:`<div class="card muted">Phân tích & đề xuất action (AI điền khi chạy tự động).</div>`}`;
}

function go(t){document.querySelectorAll('.tab').forEach(b=>b.classList.toggle('on',b.dataset.t===t));
 document.getElementById('p-exec').classList.toggle('hide',t!=='exec');
 document.getElementById('p-proj').classList.toggle('hide',t!=='proj');}
function tog(){const r=document.documentElement;const cur=r.getAttribute('data-theme');
 r.setAttribute('data-theme', cur==='dark'?'light':'dark');}
document.getElementById('p-exec').innerHTML=execTab();
document.getElementById('p-proj').innerHTML=projTab();
drawProj();
</script></body></html>"""


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Dựng Artifact UA 2 tầng từ file lát")
    ap.add_argument("--period-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--label", default=None)
    a = ap.parse_args(argv)
    pdir = Path(a.period_dir)
    if not pdir.is_absolute():
        pdir = ROOT / pdir
    wm = {"label": a.label or pdir.name}
    out = render(pdir, Path(a.out), window_meta=wm)
    print(f"✓ Đã dựng: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
