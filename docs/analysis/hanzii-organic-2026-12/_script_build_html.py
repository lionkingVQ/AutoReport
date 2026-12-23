import glob, json, re, html as H, markdown, pandas as pd
ROOT = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main"
SRC = ROOT + r"\docs\analysis\hanzii-organic-2026-12.md"
OUT = ROOT + r"\docs\analysis\hanzii-organic-2026-12.html"
# ---- daily revenue both years
import os
rows=[]
for f in glob.glob(ROOT + "/products/HA/Raw Data/Business Metrics/202*/HA_busMetrics_*_Q*_202*.csv"):
    m = re.search(r"HA_busMetrics_([A-Za-z]+)_(Adr|iOS|Web)_Q", os.path.basename(f))
    if not m: continue
    x = pd.read_csv(f); x["mk"], x["pl"] = m.group(1), m.group(2); rows.append(x)
B = pd.concat(rows); B["Date"] = pd.to_datetime(B.Date); B = B.sort_values("Date").drop_duplicates(["Date", "mk", "pl"], keep="last")
W = {}
for mk in ["VN","TH","ID","KR"]:
    y = B[(B.mk==mk)&B.pl.isin(["iOS","Adr"])&(B.Date>="2026-10-05")&(B.Date<="2026-12-06")].dropna(subset=["New User Tổng"]).copy(); y["User Ads"]=y["User Ads"].fillna(0)
    ok = y.groupby("Date").pl.nunique(); y = y[y.Date.isin(ok[ok==2].index)]
    x = y.groupby("Date")[["New User Tổng","User Ads"]].sum().resample("W-SUN").mean().round(0)
    W[mk] = {"lab":[i.strftime("%d/%m") for i in x.index],"nu":x["New User Tổng"].tolist(),"ads":x["User Ads"].tolist()}
data = W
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
<title>Hanzii Organic tháng 12</title>
<meta name="claude:search" content="Báo cáo organic của app Hanzii tách theo 4 thị trường Việt Nam, Thái Lan, Indonesia, Hàn Quốc, từ 01/11 đến đầu tháng 12/2026. Mở đầu bằng 4 biểu đồ nhỏ người dùng mới và người dùng từ quảng cáo theo tuần, sau đó là bảng số, chi tiết từng thị trường và đề xuất.">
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
.fig{{position:relative;height:340px;margin:8px 0 6px}}.fig.sm{{height:200px}}.grid4{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:12px 24px}}h3.mk{{margin:8px 0 0;font-size:17px}}.fig>svg{{position:absolute;inset:0;width:100%;height:100%}}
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
<h1>Organic Hanzii theo thị trường: VN hồi lại từ cuối tháng 11, TH yếu đi 2 tuần gần nhất, ID và KR phụ thuộc quảng cáo</h1>
<p class="lede">Người dùng mới theo tuần (TB/ngày, iOS + Android, Power BI), từ tháng 10 tới 06/12/2026 (mốc là ngày Chủ nhật cuối tuần). Khoảng cách giữa hai đường là người dùng mới tự nhiên; đường quảng cáo nằm trên đường tổng nghĩa là quảng cáo được ghi nhiều hơn số người dùng mới.</p>
<div class="grid4"><div><h3 class="mk">VN</h3><div class="fig sm"><svg id="cVN" role="img" aria-label="Người dùng mới và User Ads theo tuần, VN"></svg></div></div><div><h3 class="mk">TH</h3><div class="fig sm"><svg id="cTH" role="img" aria-label="Người dùng mới và User Ads theo tuần, TH"></svg></div></div><div><h3 class="mk">ID</h3><div class="fig sm"><svg id="cID" role="img" aria-label="Người dùng mới và User Ads theo tuần, ID"></svg></div></div><div><h3 class="mk">KR</h3><div class="fig sm"><svg id="cKR" role="img" aria-label="Người dùng mới và User Ads theo tuần, KR"></svg></div></div></div>
<div class="legend"><span><i style="background:var(--s)"></i>New User Tổng</span><span><i style="background:var(--y)"></i>User Ads</span></div>
<div class="kpis">
<div class="kpi hot"><b>−54%</b><span>VN: người dùng mới tự nhiên T11 YoY (540/ngày)</span></div>
<div class="kpi"><b>+61%</b><span>TH: Returning User T11 YoY</span></div>
<div class="kpi"><b>1.400 → 160</b><span>ID: hiển thị tìm kiếm tự nhiên App Store/ngày, trước và sau khi dừng quảng cáo</span></div>
<div class="kpi"><b>28 / 27</b><span>KR: User Ads / New User Tổng mỗi ngày T11</span></div>
</div>
<div class="meta">{meta_html}</div>
</header>
<nav class="band toc" style="padding-top:0;padding-bottom:0">{nav}</nav>
<main class="band" style="padding-top:8px">{bh}</main>
<script>{{
const D={json.dumps(data)};
const css=n=>`var(${{n}})`;
const draw=(s,d)=>{{const W=s.clientWidth,H=s.clientHeight,L=38,R=6,T=10,B=22,n=d.lab.length;
const mx=Math.max(...d.nu,...d.ads)*1.1,mn=Math.min(0,...d.nu,...d.ads);const x=i=>L+(W-L-R)*i/(n-1),y=v=>T+(H-T-B)*(mx-v)/(mx-mn);let o='';
const st=mx>1500?500:mx>300?100:mx>60?20:10;for(let t=0;t<=mx;t+=st)o+=`<line x1="${{L}}" x2="${{W-R}}" y1="${{y(t)}}" y2="${{y(t)}}" style="stroke:${{css('--rule')}}"/><text x="${{L-5}}" y="${{y(t)+4}}" text-anchor="end" font-size="11" style="fill:${{css('--mute')}}">${{t}}</text>`;
const ln=(a,c)=>`<path d="${{a.map((v,i)=>(i?'L':'M')+x(i)+','+y(v)).join('')}}" style="fill:none;stroke:${{css(c)}};stroke-width:2.5"/>`+a.map((v,i)=>`<circle cx="${{x(i)}}" cy="${{y(v)}}" r="3" style="fill:${{css(c)}}"><title>${{d.lab[i]}}: ${{v}}</title></circle>`).join('');
o+=`<path d="${{d.nu.map((v,i)=>(i?'L':'M')+x(i)+','+y(v)).join('')}}${{d.ads.map((v,i)=>'L'+x(n-1-i)+','+y(d.ads[n-1-i])).join('')}}Z" style="fill:${{css('--s')}};opacity:.08"/>`;
o+=ln(d.nu,'--s')+ln(d.ads,'--y');
const step=W<360?3:2;d.lab.forEach((l,i)=>{{if(i%step)return;o+=`<text x="${{x(i)}}" y="${{H-6}}" text-anchor="middle" font-size="11" style="fill:${{css('--mute')}}">${{l}}</text>`}});
s.innerHTML=o}};
const all=()=>{{for(const k in D){{const s=document.getElementById('c'+k);if(s)draw(s,D[k])}}}};
const ro=new ResizeObserver(all);document.querySelectorAll('.grid4 svg').forEach(s=>ro.observe(s));
new MutationObserver(all).observe(document.documentElement,{{attributes:true,attributeFilter:['data-theme']}});
}}</script>
</body></html>"""
open(OUT, "w", encoding="utf-8").write(page)
print("ok", len(page), sec)
