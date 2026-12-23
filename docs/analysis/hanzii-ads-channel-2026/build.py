import json, re, html as H, markdown, pandas as pd
ROOT = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main"
SRC = ROOT + r"\docs\analysis\hanzii-ads-channel-2026-05-12.md"
OUT = ROOT + r"\docs\analysis\hanzii-ads-channel-2026-05-12.html"
t = pd.read_csv(ROOT + "/docs/analysis/hanzii-ads-channel-2026/03_channel_total.csv")
t = t[t.spend_tr >= 2]
nm = {"ASA": "Apple Search Ads", "Google UAC": "Google UAC", "Meta": "Meta", "TikTok": "TikTok"}
rows = []
for mk in ["VN", "TH", "ID"]:
    x = t[t.market == mk].sort_values("LTV_CPI", ascending=False)
    for _, r in x.iterrows():
        rows.append({"mk": mk, "lab": nm[r.ch] + " " + ("iOS" if r.plat == "iOS" else "Android"), "v": round(r.LTV_CPI, 2), "sp": round(r.spend_tr)})
data = rows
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
<title>Hanzii hiệu quả kênh quảng cáo 05–12/2026</title>
<meta name="claude:search" content="Hiệu quả từng kênh quảng cáo Hanzii (Apple Search Ads, Google UAC, Meta, TikTok) theo CR, CPI, CAC ước tính và LTV proxy, thị trường VN, TH, ID, 01/05–16/12/2026. VN mọi kênh hoàn vốn ước tính; TH iOS Meta, TikTok, Apple Search Ads chưa hoàn vốn; ID không kênh nào hoàn vốn.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700&display=swap" rel="stylesheet">
<style>
/* VOICE: báo cáo kiểm toán, kết luận trước số
   PICTURE: thanh ngang LTV proxy / CPI theo kênh, vạch hoàn vốn = 1
   COLOUR: vàng chỉ cho kênh hoàn vốn */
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
<h1>VN: mọi kênh quảng cáo hoàn vốn theo ước tính. TH iOS và ID: chưa</h1>
<p class="lede">LTV proxy / CPI theo kênh × nền tảng, 01/05–16/12/2026 (ID: 07/07–11/11). Từ 1 trở lên nghĩa là mỗi lượt cài mua được mang về nhiều doanh thu gói hơn tiền mua lượt cài, theo ước tính chung của thị trường × nền tảng. Chỉ gồm kênh chi từ 2 triệu đ.</p>
<div class="fig" id="wrap"><svg id="ch" role="img" aria-label="LTV proxy chia CPI theo kênh và thị trường"></svg></div>
<div class="legend"><span><i style="background:var(--y)"></i>Hoàn vốn theo ước tính (≥ 1)</span><span><i style="background:var(--s)"></i>Chưa hoàn vốn (&lt; 1)</span></div>
<div class="kpis">
<div class="kpi hot"><b>573 tr</b><span>Chi TH cho 3 nhóm iOS chưa hoàn vốn (Apple Search Ads, Meta, TikTok), trên 702 tr chi TH</span></div>
<div class="kpi"><b>1,8–3,5</b><span>LTV proxy / CPI các kênh VN</span></div>
<div class="kpi"><b>+72%</b><span>CPI Apple Search Ads TH, 05 → 11–12/2026</span></div>
<div class="kpi"><b>0,48–0,74</b><span>LTV proxy / CPI các kênh ID (đã dừng từ 11/11)</span></div>
</div>
<div class="meta">{meta_html}</div>
</header>
<nav class="band toc" style="padding-top:0;padding-bottom:0">{nav}</nav>
<main class="band" style="padding-top:8px">{bh}</main>
<script>{{
const D={json.dumps(data, ensure_ascii=False)};
const s=document.getElementById('ch'),w=document.getElementById('wrap');
const css=n=>`var(${{n}})`;
const RH=24,GAP=26;
const draw=()=>{{const W=s.clientWidth;const LW=Math.min(190,W*.42),R=56,T=8;
let yy=T,o='',prev='';const mx=4;
const nG=new Set(D.map(d=>d.mk)).size;const Hh=T+D.length*RH+nG*GAP+24;w.style.height=Hh+'px';
const x=v=>LW+(W-LW-R)*Math.min(v,mx)/mx;
D.forEach(d=>{{if(d.mk!==prev){{yy+=GAP;o+=`<text x="0" y="${{yy-8}}" font-size="13" font-weight="700" style="fill:${{css('--ink')}}">${{d.mk}}</text>`;prev=d.mk}}
const c=d.v>=1?css('--y'):css('--s');
o+=`<text x="${{LW-8}}" y="${{yy+RH/2+4}}" text-anchor="end" font-size="12" style="fill:${{css('--ink')}}">${{d.lab}}</text>`;
o+=`<rect x="${{LW}}" y="${{yy+4}}" width="${{x(d.v)-LW}}" height="${{RH-8}}" style="fill:${{c}}"><title>${{d.mk}} ${{d.lab}}: ${{d.v}} (chi ${{d.sp}} tr)</title></rect>`;
o+=`<text x="${{x(d.v)+6}}" y="${{yy+RH/2+4}}" font-size="12" style="fill:${{css('--mute')}}">${{d.v.toFixed(2).replace('.',',')}}</text>`;yy+=RH}});
o+=`<line x1="${{x(1)}}" x2="${{x(1)}}" y1="${{T}}" y2="${{yy+4}}" style="stroke:${{css('--ink')}}" stroke-dasharray="3 3"/><text x="${{x(1)}}" y="${{yy+18}}" text-anchor="middle" font-size="11" style="fill:${{css('--mute')}}">hoàn vốn = 1</text>`;
s.innerHTML=o}};
const ro=new ResizeObserver(draw);ro.observe(s);
matchMedia('(prefers-color-scheme: dark)').addEventListener('change',draw);
new MutationObserver(draw).observe(document.documentElement,{{attributes:true,attributeFilter:['data-theme']}});
}}</script>
</body></html>"""
open(OUT, "w", encoding="utf-8").write(page)
print("ok", len(page), sec)
