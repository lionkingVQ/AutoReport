import glob, json, re, html as H, markdown, pandas as pd
ROOT = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main"
SRC = ROOT + r"\docs\analysis\hanzii-mkt-status-2026-12.md"
OUT = ROOT + r"\docs\analysis\hanzii-mkt-status-2026-12.html"
# ---- daily revenue both years
r = [pd.read_csv(f) for f in glob.glob(ROOT + r"\products\HA\Raw Data\Business Metrics\202*\HA_busMetrics_*_Q4_202*.csv")]
B = pd.concat(r); B["Date"] = pd.to_datetime(B.Date)
d = B.groupby("Date")[["Re", "Số đơn"]].sum()
days = pd.date_range("2026-11-01", "2026-12-05")
y26 = [round(d.Re.get(x, float("nan")) / 1e6, 1) for x in days]
y25 = [round(d.Re.get(x - pd.DateOffset(years=1), float("nan")) / 1e6, 1) for x in days]
sale = ["2026-11-04", "2026-11-05", "2026-11-10", "2026-11-11", "2026-11-17", "2026-11-18", "2026-11-24", "2026-11-25"]
flash = ["2026-11-13", "2026-11-20", "2026-11-27"]
data = {"lab": [x.strftime("%d/%m") for x in days], "y26": y26, "y25": y25,
        "sale": [x.strftime("%Y-%m-%d") in sale for x in days], "flash": [x.strftime("%Y-%m-%d") in flash for x in days]}
# ---- markdown body
md = open(SRC, encoding="utf-8").read().split("\n")
assert md[0].startswith("# ")
body = "\n".join(md[1:])
meta, rest = body.split("\n---\n", 1)
meta_html = markdown.markdown(meta.strip().replace("> ", ""), extensions=["tables"])
sections = rest
conv = markdown.Markdown(extensions=["tables", "sane_lists"])
bh = conv.convert(sections)
bh = bh.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
def numcell(m):
    inner = m.group(1); t = re.sub("<[^>]+>", "", inner).strip()
    if re.fullmatch(r"[−\-+~]?[\d.,]+\s?(%|tr|\$|đ)?(\s?\(.*\))?", t): return f'<td class="n">{inner}</td>'
    return f"<td>{inner}</td>"
bh = re.sub(r"<td>(.*?)</td>", numcell, bh)
bh = bh.replace("<hr />", "")
# section ids
sec = []
def hid(m):
    t = re.sub("<[^>]+>", "", m.group(1)); i = "s" + str(len(sec)); sec.append((i, t)); return f'<h2 id="{i}">{m.group(1)}</h2>'
bh = re.sub(r"<h2>(.*?)</h2>", hid, bh)
nav = "".join(f'<a href="#{i}">{H.escape(t)}</a>' for i, t in sec)
page = f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hanzii Marketing tháng 12</title>
<meta name="claude:search" content="Báo cáo tình hình Marketing của app Hanzii từ 01/11 đến 08/12/2026, gồm User Acquisition (ASA, Meta, TikTok, ASO) và Social Facebook. Mở đầu bằng biểu đồ doanh thu theo ngày so với cùng kỳ năm trước, đánh dấu ngày sale, sau đó là bảng số và đề xuất. Dạng báo cáo kiểm toán, nền trắng chữ đen.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700&display=swap" rel="stylesheet">
<style>
/* VOICE: báo cáo kiểm toán, câu kết luận trước số
   IDEA: tờ báo cáo số liệu có một ô vàng đánh dấu con số quan trọng
   PICTURE: doanh thu theo ngày 2026 so với 2025, cột vàng là ngày sale
   COLOUR and TYPE: trắng, mực #101418, vàng #ffd84a chỉ cho con số chính; Manrope
   LAYOUT: tiêu đề kết luận, biểu đồ ngay dưới, chỉ số chính, rồi các mục */
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#101418);--ink:light-dark(#101418,#eef1f4);--mute:light-dark(#5b6670,#9aa6b1);--rule:light-dark(#e3e6ea,#2a3138);--y:#ffd84a;--y-ink:#101418;--s:light-dark(#3d4954,#c3ccd5);--ly:light-dark(#b7c0c8,#4d5862);--panel:light-dark(#f6f7f8,#161c22)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Manrope,system-ui,sans-serif;overflow-x:clip}}
.band{{padding:clamp(24px,4vw,56px) max(5vw,16px);max-width:1240px;margin:0 auto}}
h1{{font-size:clamp(30px,4.2vw,46px);line-height:1.08;margin:0 0 12px;text-wrap:balance;font-weight:700;max-width:22ch}}
h2{{font-size:26px;line-height:1.15;margin:48px 0 12px;font-weight:700}}h3{{font-size:19px;margin:32px 0 8px}}
.lede{{color:var(--mute);max-width:70ch;margin:0 0 20px}}
.fig{{position:relative;height:340px;margin:8px 0 6px}}.fig>svg{{position:absolute;inset:0;width:100%;height:100%}}
.legend{{display:flex;flex-wrap:wrap;gap:16px;font-size:13px;color:var(--mute)}}.legend i{{display:inline-block;width:14px;height:10px;margin-right:6px;vertical-align:middle;border-radius:2px}}
.kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:1px;background:var(--rule);border:1px solid var(--rule);margin:24px 0}}
.kpi{{background:var(--bg);padding:16px}}.kpi b{{display:block;font-size:clamp(26px,3vw,34px);line-height:1.1}}.kpi span{{font-size:13px;color:var(--mute)}}
.kpi.hot b{{background:var(--y);color:var(--y-ink);display:inline-block;padding:0 6px}}
.meta{{font-size:13px;color:var(--mute);border-top:1px solid var(--rule);padding-top:12px}}.meta p{{margin:4px 0}}
.toc{{display:flex;gap:18px;overflow-x:auto;padding:10px 0;border-bottom:1px solid var(--rule);font-size:14px;white-space:nowrap}}
.toc a{{color:var(--ink);text-decoration:none;flex:none}}.toc a:hover{{text-decoration:underline}}
@media(min-width:900px){{.toc{{position:sticky;top:0;background:var(--bg);z-index:2}}}}
table{{border-collapse:collapse;width:100%;font-size:14px;margin:8px 0 16px}}
th,td{{text-align:left;padding:8px 10px;border-bottom:1px solid var(--rule);vertical-align:top}}th{{font-weight:600;color:var(--mute);border-bottom:2px solid var(--ink)}}
td.n{{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}}
.scroll{{overflow-x:auto}}code{{overflow-wrap:anywhere;font-size:.92em;background:var(--panel);padding:1px 4px;border-radius:3px}}
ul{{padding-left:20px}}li{{margin:6px 0;max-width:80ch}}p{{max-width:80ch}}
html{{scroll-padding-top:56px}}
@media(max-width:600px){{table{{font-size:13px}}h2{{font-size:22px}}}}
</style></head><body>
<header class="band">
<h1>Doanh thu Hanzii giảm vì các đợt sale yếu đi, không phải vì thiếu người dùng mới</h1>
<p class="lede">Doanh thu theo ngày (triệu đ, toàn Hanzii, Power BI), 01/11 – 05/12/2026 so với cùng ngày năm 2025. Ngày thường năm nay cao hơn năm trước; đỉnh sale thấp và thưa hơn.</p>
<div class="fig"><svg id="ch" role="img" aria-label="Biểu đồ doanh thu theo ngày 2026 so với 2025"></svg></div>
<div class="legend"><span><i style="background:var(--y)"></i>2026, ngày sale (deal 2 ngày, Black Friday)</span><span><i style="background:var(--s)"></i>2026, ngày thường</span><span><i style="background:var(--s);opacity:.45"></i>2026, flash sale vài giờ</span><span><i style="background:none;border-top:2px solid var(--ly);height:0"></i>2025 cùng ngày</span></div>
<div class="kpis">
<div class="kpi hot"><b>−16%</b><span>Re T11 so với T11/2025 (57,6 tr/ngày)</span></div>
<div class="kpi"><b>−42%</b><span>Doanh thu từ ngày sale T11 YoY</span></div>
<div class="kpi"><b>+6%</b><span>Re ngày thường T11 YoY</span></div>
<div class="kpi"><b>+26%</b><span>User Ads T11 YoY, CPI Ads −9%</span></div>
<div class="kpi"><b>−19%</b><span>User Organic T11 YoY</span></div>
<div class="kpi"><b>67%</b><span>Lifetime / (Lifetime + 1 năm) T11, năm trước 96%</span></div>
</div>
<div class="meta">{meta_html}</div>
</header>
<nav class="band toc" style="padding-top:0;padding-bottom:0">{nav}</nav>
<main class="band" style="padding-top:8px">{bh}</main>
<script>{{
const D={json.dumps(data)};
const s=document.getElementById('ch');
const css=n=>`var(${{n}})`;
const draw=()=>{{const W=s.clientWidth,Hh=s.clientHeight,L=40,R=8,T=12,B=28,n=D.lab.length;
const mx=Math.max(...D.y26,...D.y25.filter(v=>v===v))*1.08,bw=(W-L-R)/n;
const y=v=>T+(Hh-T-B)*(1-v/mx);let o='';
for(const t of [0,25,50,75,100,125]){{if(t>mx)break;o+=`<line x1="${{L}}" x2="${{W-R}}" y1="${{y(t)}}" y2="${{y(t)}}" style="stroke:${{css('--rule')}}"/><text x="${{L-6}}" y="${{y(t)+4}}" text-anchor="end" font-size="11" style="fill:${{css('--mute')}}">${{t}}</text>`}}
D.y26.forEach((v,i)=>{{if(v!==v)return;const c=D.sale[i]?css('--y'):css('--s');const op=D.flash[i]?0.45:1;o+=`<rect x="${{L+i*bw+bw*.15}}" y="${{y(v)}}" width="${{bw*.7}}" height="${{y(0)-y(v)}}" style="fill:${{c}}" opacity="${{op}}"><title>${{D.lab[i]}}: ${{v}} tr</title></rect>`}});
let p='';D.y25.forEach((v,i)=>{{if(v!==v)return;p+=(p?'L':'M')+(L+i*bw+bw/2)+','+y(v)}});
o+=`<path d="${{p}}" style="fill:none;stroke:${{css('--ly')}}" stroke-width="2"/>`;
const step=W<520?7:3;D.lab.forEach((l,i)=>{{if(i%step)return;o+=`<text x="${{L+i*bw+bw/2}}" y="${{Hh-8}}" text-anchor="middle" font-size="11" style="fill:${{css('--mute')}}">${{l}}</text>`}});
o+=`<text x="${{L}}" y="${{T}}" font-size="11" style="fill:${{css('--mute')}}">tr đ</text>`;
s.innerHTML=o}};
const ro=new ResizeObserver(draw);ro.observe(s);
matchMedia('(prefers-color-scheme: dark)').addEventListener('change',draw);
new MutationObserver(draw).observe(document.documentElement,{{attributes:true,attributeFilter:['data-theme']}});
}}</script>
</body></html>"""
open(OUT, "w", encoding="utf-8").write(page)
print("ok", len(page), sec)
