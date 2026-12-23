import glob, json, re, html as H, markdown, pandas as pd
ROOT = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main"
SRC = ROOT + r"\docs\analysis\hanzii-social-2026-12.md"
OUT = ROOT + r"\docs\analysis\hanzii-social-2026-12.html"
# ---- daily revenue both years
n = pd.read_csv(ROOT + "/docs/analysis/hanzii-social-2026-12/01_posts_classified.csv")
n = n[n.page == "Hanzii Chinese Dictionary"].sort_values("t")
EV = ["Sự kiện / minigame", "Sale / ưu đãi", "Giới thiệu tính năng", "Lễ / chúc mừng"]
data = {"lab": [x[8:10] + "/" + x[5:7] for x in n.t], "y26": [int(v) for v in n.eng], "y25": [None]*len(n),
        "sale": [g not in EV for g in n.nhom], "flash": [g in EV for g in n.nhom]}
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
<title>Hanzii Social Q4</title>
<meta name="claude:search" content="Báo cáo social Facebook và TikTok (@hanzii.dict_vn, @bonanhlasigmahan) của Hanzii 01/10–08/12/2026: xếp hạng nhóm nội dung theo tương tác (meme, ngôn tình, giải nghĩa từ, câu hay, mẹo học, sự kiện, sale), giờ đăng và ngày trong tuần tốt nhất, định dạng bài, đề xuất cho 2 fanpage tiếng Việt và phụ lục fanpage TH. Mở đầu bằng biểu đồ cột tương tác từng bài.">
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
<h1>Social Hanzii: Facebook lên nhờ meme và ngôn tình, bài sự kiện/sale gần như bằng 0; TikTok kênh chính đang chững và ngừng đăng từ 26/11</h1>
<p class="lede">Meta — tương tác của từng bài trên fanpage "Hanzii Chinese Dictionary", 01/10 – 08/12/2026, theo thứ tự đăng. Cột vàng là bài nội dung, cột nhạt là bài sự kiện, sale, tính năng.</p>
<div class="fig"><svg id="ch" role="img" aria-label="Biểu đồ doanh thu theo ngày 2026 so với 2025"></svg></div>
<div class="legend"><span><i style="background:var(--y)"></i>Bài nội dung (meme, ngôn tình, từ vựng, câu hay, mẹo học)</span><span><i style="background:var(--s);opacity:.45"></i>Bài sự kiện, sale, tính năng, lễ</span></div>
<div class="kpis">
<div class="kpi hot"><b>298–882</b><span>Trung vị tương tác/bài nhóm nội dung (trang chính)</span></div>
<div class="kpi"><b>26 / 10</b><span>Trung vị bài sự kiện / bài sale</span></div>
<div class="kpi"><b>485 / 225</b><span>Bài nội dung đăng 8–10h so với 14–16h</span></div>
<div class="kpi"><b>422</b><span>TikTok @hanzii.dict_vn: trung vị lượt xem T11 (T7–T8 ~920)</span></div>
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
const mx=Math.max(...D.y26)*1.08,bw=(W-L-R)/n;
const y=v=>T+(Hh-T-B)*(1-v/mx);let o='';
for(const t of [0,1000,2000,3000,4000,5000]){{if(t>mx)break;o+=`<line x1="${{L}}" x2="${{W-R}}" y1="${{y(t)}}" y2="${{y(t)}}" style="stroke:${{css('--rule')}}"/><text x="${{L-6}}" y="${{y(t)+4}}" text-anchor="end" font-size="11" style="fill:${{css('--mute')}}">${{t}}</text>`}}
D.y26.forEach((v,i)=>{{if(v!==v)return;const c=D.sale[i]?css('--y'):css('--s');const op=D.flash[i]?0.45:1;o+=`<rect x="${{L+i*bw+bw*.15}}" y="${{y(v)}}" width="${{bw*.7}}" height="${{y(0)-y(v)}}" style="fill:${{c}}" opacity="${{op}}"><title>${{D.lab[i]}}: ${{v}} tương tác</title></rect>`}});
let p='';D.y25.forEach((v,i)=>{{if(v===null||v!==v)return;p+=(p?'L':'M')+(L+i*bw+bw/2)+','+y(v)}});
o+=`<path d="${{p}}" style="fill:none;stroke:${{css('--ly')}}" stroke-width="2"/>`;
const step=W<520?30:14;D.lab.forEach((l,i)=>{{if(i%step)return;o+=`<text x="${{L+i*bw+bw/2}}" y="${{Hh-8}}" text-anchor="middle" font-size="11" style="fill:${{css('--mute')}}">${{l}}</text>`}});
o+=`<text x="${{L}}" y="${{T}}" font-size="11" style="fill:${{css('--mute')}}">tương tác/bài</text>`;
s.innerHTML=o}};
const ro=new ResizeObserver(draw);ro.observe(s);
matchMedia('(prefers-color-scheme: dark)').addEventListener('change',draw);
new MutationObserver(draw).observe(document.documentElement,{{attributes:true,attributeFilter:['data-theme']}});
}}</script>
</body></html>"""
open(OUT, "w", encoding="utf-8").write(page)
print("ok", len(page), sec)
