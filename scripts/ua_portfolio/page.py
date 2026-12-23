#!/usr/bin/env python3
"""Ghép trang HTML báo cáo danh mục — 3 tab × bộ chọn nhóm ngôn ngữ, mọi biến thể dựng sẵn.

Bộ chọn nhóm ngôn ngữ đổi TOÀN BỘ số trên trang. Cách làm: dựng sẵn mọi biến thể trong HTML rồi
bật/tắt bằng thuộc tính `hidden`. Nhờ vậy tắt JavaScript vẫn đọc được biến thể "Tất cả" — bản
tĩnh phải đọc được là luật của báo cáo tra cứu.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import render as R  # noqa: E402

esc = R.esc
money_tr = R.money_tr

CSS = """
:root{
  color-scheme:dark;
  --bg:#0C0C0D; --bg-2:color-mix(in srgb, #EDEDED 6%, #0C0C0D);
  --ink:#EDEDED; --ink-2:#A3A0A8; --ink-3:#8E8A96;
  --hair:#26242A; --hair-2:#333039;
  --accent:#F0B93A; --accent-deep:#F0B93A; --accent-soft:rgba(240,185,58,.16);
  --pos:#54B37E; --neg:#D4756B;
  --sp-xs:5px; --sp-sm:10px; --sp-md:19px; --sp-lg:38px; --sp-xl:58px; --sp-2xl:77px;
  --display:"Newsreader",'Times New Roman',Georgia,serif;
  --body:ui-sans-serif,system-ui,"Segoe UI","Zen Kaku Gothic New","Hiragino Sans",
    "Yu Gothic UI","Malgun Gothic","Apple SD Gothic Neo","Microsoft JhengHei UI",
    "Leelawadee UI",sans-serif;
  --mono:"JetBrains Mono",ui-monospace,"SFMono-Regular",Menlo,monospace;
}
:root[data-theme="light"]{
  color-scheme:light;
  --bg:#FAF8F3; --bg-2:#FFFFFF; --ink:#141317; --ink-2:#4B4854; --ink-3:#6B6776;
  --hair:#E4DFD4; --hair-2:#E4DFD4;
  --accent:#7E5703; --accent-deep:#7E5703; --accent-soft:rgba(126,87,3,.12);
  --pos:#2E7D51; --neg:#A63D33;
}
@media (prefers-color-scheme: light){
  :root:not([data-theme="dark"]){
  color-scheme:light;
  --bg:#FAF8F3; --bg-2:#FFFFFF; --ink:#141317; --ink-2:#4B4854; --ink-3:#6B6776;
  --hair:#E4DFD4; --hair-2:#E4DFD4;
  --accent:#7E5703; --accent-deep:#7E5703; --accent-soft:rgba(126,87,3,.12);
  --pos:#2E7D51; --neg:#A63D33;
  }
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--body);font-size:16px;
  line-height:1.55}
.num,table,.val,.kpi-value,.ax,.sub,.mono{font-variant-numeric:tabular-nums}
a{color:var(--ink);text-decoration:none;border-bottom:1px solid var(--hair-2)}
a:hover{border-bottom-color:var(--accent)}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px;border-radius:2px}
h1,h2,h3{font-family:var(--display);font-weight:700;text-wrap:balance;margin:0}
h1{font-size:clamp(34px,4.4vw,58px);line-height:1.05;letter-spacing:-.02em}
h2{font-size:clamp(23px,2.5vw,32px);line-height:1.14}
h3{font-size:clamp(17px,1.5vw,20px);line-height:1.3}
p{margin:0}
.page{display:grid;grid-template-columns:1fr;max-width:1440px;margin:0 auto;padding:0 20px}
.toc-col{display:none}
@media(min-width:1200px){
  .page{grid-template-columns:186px minmax(0,1fr);gap:44px;padding:0 34px}
  .toc-col{display:block}
  .toc{position:sticky;top:26px;padding-top:var(--sp-xl)}
}
.toc ol{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:var(--sp-sm)}
.toc a{border:0;font-size:13px;color:var(--ink-3);display:flex;gap:8px;min-height:24px;
  align-items:center}
.toc a:hover{color:var(--ink)}
.toc .n{font-family:var(--mono);font-size:11px;color:var(--accent)}
main{min-width:0;padding-bottom:var(--sp-lg)}
.eyebrow{font-family:var(--mono);font-size:11.5px;letter-spacing:.09em;text-transform:uppercase;
  color:var(--ink-3)}
.hero{padding:var(--sp-xl) 0 var(--sp-md)}
.hero h1{max-width:22em;margin:var(--sp-md) 0}
.hero .lead{max-width:40em;color:var(--ink-2);font-size:17.5px}
.tags{display:flex;flex-wrap:wrap;gap:var(--sp-xs);margin-top:var(--sp-md)}
/* Dải SỐ CHỐT của kỳ. Lý do có khối này: bản 23/08/2026 nhồi 6 câu và 8 con số vào một
   đoạn văn ở hero, người đọc phải dò từng câu mới thấy số — Leader MKT phản hồi "viết thành đoạn
   văn nên rất khó đọc". Số tách khỏi câu thì quét mắt là thấy. KHÔNG phải lưới thẻ KPI 4 ô: đây là
   dải tự xếp, có gạch trên-dưới, chữ nhãn nằm dưới số. */
.hero-keys{display:grid;grid-template-columns:repeat(auto-fit,minmax(15em,1fr));
  gap:var(--sp-md) var(--sp-lg);list-style:none;margin:var(--sp-lg) 0 0;padding:var(--sp-md) 0;
  border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);max-width:60em}
.hkey b{display:block;font-family:var(--mono);font-size:clamp(17px,1.7vw,21px);font-weight:500;
  color:var(--ink);letter-spacing:-.01em}
.hkey span{display:block;margin-top:4px;color:var(--ink-2);font-size:13px;line-height:1.45}
.hero-tbl{margin-top:var(--sp-lg);max-width:46em}
/* Thẻ việc cần quyết: bốn phần có nhãn (điều đã đo · số · quyết · cách biết đúng) thay cho một
   đoạn 4–6 câu. Cùng lý do như trên — đoạn văn dài không đọc được trên báo cáo định kỳ. */
.dcard{display:block;padding:var(--sp-md) 0;border-bottom:1px solid var(--hair)}
.dcard .dtitle{display:flex;gap:var(--sp-sm);align-items:baseline;color:var(--ink);
  font-family:var(--display);font-size:17.5px;line-height:1.3;margin:0}
.dcard .dnum{font-family:var(--mono);font-size:12px;color:var(--accent)}
.dfacts{display:flex;flex-wrap:wrap;gap:var(--sp-xs);margin:var(--sp-sm) 0 0;padding:0;
  list-style:none}
.dfacts li{font-family:var(--mono);font-size:11.5px;color:var(--ink-2);
  border:1px solid var(--hair);border-radius:5px;padding:3px 8px}
.drow{display:grid;grid-template-columns:auto minmax(0,1fr);gap:4px var(--sp-md);
  margin:var(--sp-sm) 0 0;font-size:14.5px;color:var(--ink-2)}
.drow dt{font-family:var(--mono);font-size:11px;letter-spacing:.05em;text-transform:uppercase;
  color:var(--ink-3);white-space:nowrap;padding-top:3px}
.drow dd{margin:0}
.wlist{margin:var(--sp-sm) 0 0;padding:0;list-style:none;color:var(--ink-2)}
.wlist li{padding:var(--sp-xs) 0;border-bottom:1px solid var(--hair);font-size:14.5px}
.wlist li:last-child{border-bottom:0}
.wlist b{color:var(--ink);font-weight:500}
.tag{font-family:var(--mono);font-size:11.5px;color:var(--ink-2);border:1px solid var(--hair);
  padding:3px 8px;border-radius:5px}
.warnbar{border:1px solid var(--accent-deep);background:var(--accent-soft);border-radius:6px;
  padding:var(--sp-sm) var(--sp-md);margin-top:var(--sp-md);font-size:13.5px;color:var(--ink)}
/* Khối 5 trường bắt buộc ngay dưới tiêu đề. Lưới hai cột (nhãn · giá trị), KHÔNG phải
   lưới bốn ô bằng nhau — khuôn thẻ KPI của dashboard, cổng visual_lint chặn. */
.meta-head{display:grid;grid-template-columns:auto minmax(0,1fr);gap:5px var(--sp-md);
  margin:var(--sp-md) 0 var(--sp-lg);max-width:64em;font-size:13px;
  border-left:1px solid var(--hair);padding-left:var(--sp-md)}
.meta-head dt{font-family:var(--mono);font-size:11.5px;letter-spacing:.04em;
  text-transform:uppercase;color:var(--ink-3);white-space:nowrap}
.meta-head dd{margin:0;color:var(--ink-2);overflow-wrap:anywhere}
.meta-head dd b{color:var(--ink);font-weight:500}
.finding{font-family:var(--display);font-size:clamp(19px,2vw,23px);line-height:1.35;
  color:var(--ink);max-width:34em;margin:0 0 var(--sp-sm);text-wrap:balance}
/* Bộ chọn category: dropdown gốc + thanh tìm lọc option. */
.catbar{display:flex;flex-wrap:wrap;gap:var(--sp-md);align-items:flex-end;
  border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);
  padding:var(--sp-sm) 0;margin:var(--sp-md) 0 0}
.catbar .fld{display:flex;flex-direction:column;gap:4px;min-width:0}
.catbar label{font-family:var(--mono);font-size:11px;letter-spacing:.08em;
  text-transform:uppercase;color:var(--ink-3)}
.catq,.cat{appearance:none;background:var(--bg-2);border:1px solid var(--hair-2);
  border-radius:5px;color:var(--ink);font-family:var(--mono);font-size:13px;
  padding:8px 11px;min-height:38px;min-width:15em;max-width:100%}
.cat{cursor:pointer;padding-right:var(--sp-lg)}
.catq:focus-visible,.cat:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.cat-help{flex:1 1 18em;margin:0;font-size:12px;color:var(--ink-2);align-self:center}
.cat-count{font-family:var(--mono);color:var(--ink-3);white-space:nowrap}
.kpi-zones{display:flex;flex-wrap:wrap;gap:var(--sp-lg);margin-bottom:var(--sp-lg)}
.kpi-zone{flex:1 1 420px;min-width:0}
.zone-title{font-family:var(--mono);font-size:11px;letter-spacing:.09em;text-transform:uppercase;
  color:var(--ink-3);margin-bottom:var(--sp-xs)}
.kpi-row{display:flex;flex-wrap:wrap;align-items:stretch;gap:var(--sp-md);
  border-bottom:1px solid var(--hair);padding:var(--sp-md) 0}
.kpi-item{display:flex;flex-direction:column;gap:2px;text-align:left;flex:1 1 158px}
.kpi-value{font-family:var(--mono);font-size:clamp(22px,2.2vw,30px);font-weight:600;line-height:1.1}
.kpi-label{font-size:12.5px;color:var(--ink-3)}
.kpi-delta{font-family:var(--mono);font-size:11.5px;color:var(--ink-2);margin-top:3px}
.kpi-divider{width:1px;background:var(--hair);align-self:stretch}
@media(max-width:760px){.kpi-divider{display:none}
  .kpi-item{border-bottom:1px solid var(--hair);padding-bottom:var(--sp-sm)}}
.tabs{display:flex;gap:var(--sp-md);flex-wrap:wrap;border-bottom:1px solid var(--hair);
  margin-bottom:var(--sp-lg);position:sticky;top:0;background:var(--bg);z-index:5;
  padding-top:var(--sp-sm)}
.tab{appearance:none;background:none;border:0;border-bottom:2px solid transparent;
  color:var(--ink-3);font-family:inherit;font-size:14.5px;padding:9px 2px;cursor:pointer;
  min-height:40px;touch-action:manipulation;transition:color .18s ease,border-color .18s ease}
.tab[aria-selected="true"]{color:var(--ink);border-bottom-color:var(--accent)}
.tab:hover{color:var(--ink-2)}
.chapter{scroll-margin-top:70px;padding-bottom:var(--sp-lg)}
.chapter-anchor{display:flex;align-items:baseline;gap:var(--sp-sm);margin-bottom:var(--sp-sm)}
.chapter-number{font-family:var(--mono);font-size:12px;color:var(--accent);font-weight:500}
.chapter-em{color:var(--ink-3)}
.chapter-lead{max-width:40em;color:var(--ink-2);font-size:17px;margin-top:var(--sp-sm)}
.prose{max-width:42em;color:var(--ink-2);margin-top:var(--sp-md)}
.prose b,.prose strong{color:var(--ink);font-weight:500}
.fig-block{margin-top:var(--sp-lg)}
.chart-title{margin-bottom:4px}
.chart-sub{font-size:13px;color:var(--ink-2);max-width:54em;margin-bottom:var(--sp-md)}
.fig{display:block;overflow:visible}
.figwrap{overflow-x:auto;overscroll-behavior-x:contain;padding-bottom:var(--sp-xs)}
@media(max-width:900px){.figwrap::after{content:"cuộn ngang để xem hết biểu đồ";display:block;
  font-family:var(--mono);font-size:11px;color:var(--ink-3);padding-top:var(--sp-xs)}}
.gl{stroke:var(--hair);stroke-width:1}
.track2{fill:var(--bg-2);stroke:var(--hair);stroke-width:1}
.fill{fill:var(--accent-deep);fill-opacity:.92}
.edge2{stroke:var(--hair-2);stroke-width:1;stroke-dasharray:4 4}
.bar{fill:var(--hair-2)}
.bar.up{fill:var(--pos)}
.bar.down{fill:var(--neg)}
.bub{fill:var(--accent-soft);stroke:var(--accent);stroke-width:1.4}
text{font-family:var(--mono);fill:var(--ink-2)}
.ax{font-size:12px;fill:var(--ink-3)}
.lbl{font-family:var(--body);font-size:13px;fill:var(--ink)}
.val{font-size:13px;fill:var(--ink);font-weight:500}
.val.sm{font-size:12px}
.sub{font-size:12px;fill:var(--ink-3)}
.zlbl{font-size:10.5px;fill:var(--ink-3)}
.bublbl{font-size:10px;fill:var(--ink)}
/* số nằm trong thanh: nền thanh là màu đặc nên chữ phải lấy màu nền trang */
.val.inbar{fill:var(--bg);font-weight:700}
svg .eyebrow{font-size:10.5px;fill:var(--ink-3);letter-spacing:.09em}
.tw{overflow-x:auto;margin-top:var(--sp-md);border-top:1px solid var(--hair)}
table{border-collapse:collapse;width:100%;font-size:13px}
th,td{padding:10px 14px;border-bottom:1px solid var(--hair);vertical-align:top;white-space:nowrap}
th{position:sticky;top:0;background:var(--bg);text-align:left;font-weight:500;color:var(--ink-2);
  font-size:12px;letter-spacing:.03em;text-transform:uppercase;cursor:pointer;z-index:2}
th:hover{color:var(--ink)}
td.r,th.r{text-align:right;font-family:var(--mono)}
td.r{font-size:14px;font-weight:500}
/* Kẻ sọc + hover dùng color-mix nên KHÔNG thêm mã màu mới vào bảng màu (trần 18). */
tbody tr:nth-child(even){background:color-mix(in srgb, var(--ink) 4%, var(--bg))}
tbody tr{transition:background .14s ease}
tbody tr:hover{background:color-mix(in srgb, var(--ink) 9%, var(--bg))}
/* Khối so kỳ: hai khối liên tiếp trong một chương, có vạch phân cách để mắt biết đang đọc
   kỳ nào — thay cho hai cột "liền kỳ / cùng kỳ" nằm cạnh nhau trong cùng một bảng. */
.cmp{border-top:1px solid var(--hair);padding-top:var(--sp-md);margin-top:var(--sp-lg)}
.cmp .eyebrow{margin-bottom:var(--sp-xs)}
.cmp-note{max-width:52em;color:var(--ink-2);font-size:13.5px;margin-top:var(--sp-sm)}
.cmp-note b{color:var(--ink);font-weight:500}
.wrapcell{white-space:normal;max-width:38em;display:block}
.wrapcell>div{margin-bottom:4px}
/* Ở màn hẹp, ô "vì sao" xuống dòng làm hàng cao vọt trong khi phần chữ nằm ngoài khung nhìn:
   người đọc chỉ thấy một dải trống. Giữ nguyên chữ, cho nó chạy ngang theo bảng. */
@media(max-width:760px){.wrapcell,.wrapcell>div{white-space:nowrap;max-width:none}}
td .sub{font-size:12px;color:var(--ink-2);white-space:normal;display:block;max-width:40em}
/* CÙNG BỆNH với .wrapcell ở trên: ở 390px, mẫu số "(n=80 lát ghép)" xuống dòng thành 3–4
   dòng nên MỌI hàng bảng cao gấp 2–4 lần, và bảng so kỳ ở hero thành một dải trống — số
   thật nằm ngoài khung nhìn. Bảng vốn đã cuộn ngang trong khung riêng (.tw), nên cho chữ
   chạy ngang là đổi đúng chiều: cột rộng thêm còn hàng giữ hai dòng. Chỉ thấy khi SOI ẢNH. */
@media(max-width:760px){td .sub{white-space:nowrap;max-width:none}}
.d{font-family:var(--mono);font-weight:500;white-space:nowrap}
.d.good{color:var(--pos)}
.d.bad{color:var(--neg)}
.d.flat{color:var(--ink-2)}
/* Chú giải mã hoá: đặt ngay dưới tiêu đề hình, KHÔNG dùng hộp legend trong biểu đồ. */
.legend-key{display:flex;flex-wrap:wrap;gap:var(--sp-md);margin:0 0 var(--sp-sm);
  font-family:var(--mono);font-size:11.5px;color:var(--ink-2)}
.lg-item{display:inline-flex;align-items:center;gap:6px}
.lg-item i{width:12px;height:12px;border-radius:3px;display:inline-block}
i.sw-fill{background:var(--accent-deep)}
i.sw-track{background:var(--bg-2);border:1px solid var(--hair-2)}
i.sw-up{background:var(--pos)}
i.sw-down{background:var(--neg)}
i.sw-dot-a{background:var(--ink-3);border-radius:50%}
/* Với GIÁ, rẻ hơn là tốt — nên ô màu của chú giải phải theo NGHĨA, không theo hướng. */
i.sw-good{background:var(--pos)}
i.sw-bad{background:var(--neg)}
.dumb{stroke-width:3}
.dumb.up{stroke:var(--neg)}
.dumb.down{stroke:var(--pos)}
.dot-a{fill:var(--ink-3)}
.dot-b.up{fill:var(--neg)}
.dot-b.down{fill:var(--pos)}
.chip{font-family:var(--mono);font-size:11px;padding:2px 7px;border-radius:5px;
  border:1px solid var(--hair-2);color:var(--ink-2);white-space:nowrap}
.chip.t1{color:var(--pos);border-color:var(--pos)}
.chip.t2{color:var(--ink-2)}
.chip.t3{color:var(--neg);border-color:var(--neg)}
.chip.mock{color:var(--accent);border-color:var(--accent-deep)}
/* chip cảnh báo dùng lại màu âm để không thêm mã màu mới vào bảng màu */
.chip.warn{color:var(--neg);border-color:var(--neg);white-space:normal}
.mockcell{background-image:repeating-linear-gradient(135deg,var(--accent-soft) 0 6px,
  transparent 6px 12px)}
.callout{border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);
  padding:var(--sp-md) 0;margin-top:var(--sp-lg);max-width:46em}
.callout ul{margin:var(--sp-sm) 0 0;padding-left:18px;color:var(--ink-2)}
.callout li{margin-bottom:var(--sp-xs)}
/* Thanh mở PHẦN. Trang chia ba phần (toàn bộ liền kỳ · toàn bộ cùng kỳ năm trước · phần không
   phụ thuộc phép so) nên ranh giới phải NHÌN THẤY ngay khi cuộn qua, không thì hai phần có tên
   chương giống hệt nhau sẽ đọc như trang bị lặp. */
.partbar{border-top:2px solid var(--accent);padding:var(--sp-lg) 0 var(--sp-md);
  margin-top:var(--sp-xl);max-width:46em;scroll-margin-top:70px}
.partbar:first-child{margin-top:var(--sp-md)}
.part-title{font-family:var(--display);font-size:clamp(26px,3vw,34px);line-height:1.15;
  letter-spacing:-.02em;color:var(--ink);margin:var(--sp-xs) 0 0}
.part-lead{color:var(--ink-2);font-size:15px;margin-top:var(--sp-sm);max-width:40em}
.toc-part{font-family:var(--mono);font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;
  color:var(--ink-3);margin:var(--sp-md) 0 4px;padding-top:var(--sp-xs);
  border-top:1px solid var(--hair)}
.toc ol>li.toc-part:first-child{margin-top:0;border-top:0;padding-top:0}
.decisions{counter-reset:d;margin-top:var(--sp-md);padding:0;list-style:none;max-width:46em}
/* CON TRỰC TIẾP: chip số bằng chứng bên trong thẻ cũng là <li>, để selector con-cháu thì chúng
   bị đánh số tiếp 01…18 xuyên các thẻ (đã thấy khi soi ảnh). */
.decisions>li:not(.dcard){counter-increment:d;display:flex;gap:var(--sp-md);padding:var(--sp-sm) 0;
  border-bottom:1px solid var(--hair);color:var(--ink)}
.decisions>li:not(.dcard)::before{content:counter(d,decimal-leading-zero);font-family:var(--mono);
  font-size:12px;color:var(--accent);padding-top:3px}
footer{border-top:1px solid var(--hair);padding:var(--sp-lg) 0;margin-top:var(--sp-lg);
  color:var(--ink-3);font-size:13px}
footer dl{display:grid;grid-template-columns:auto 1fr;gap:var(--sp-xs) var(--sp-md);margin:0;
  max-width:54em}
footer dt{font-family:var(--mono);font-size:11.5px;text-transform:uppercase;letter-spacing:.06em}
footer dd{margin:0;color:var(--ink-2)}
/* Đường dẫn file là MỘT từ dài không có chỗ ngắt: ở 390px nó tràn khỏi mép phải và bị cắt
   mất đuôi — người đọc thấy nửa đường dẫn, tưởng trang hỏng. Cho ngắt ở bất kỳ đâu khi
   cần; từ thường không bị ảnh hưởng vì luật này chỉ nổ khi không còn chỗ ngắt hợp lệ. */
footer dd,footer dd .mono,.prose .mono,.prose a,.chapter-lead a,.chapter-lead .mono{overflow-wrap:anywhere}
.themebtn{position:fixed;right:14px;bottom:14px;z-index:20;background:var(--bg-2);
  border:1px solid var(--hair-2);color:var(--ink-2);font-family:var(--mono);font-size:11.5px;
  padding:9px 12px;border-radius:6px;cursor:pointer;min-height:40px;touch-action:manipulation;
  transition:color .18s ease,border-color .18s ease}
.themebtn:hover{color:var(--ink);border-color:var(--accent)}
/* Chỉ ẩn khi JS CÓ MẶT: bản cũ đặt opacity:0 vô điều kiện nên tắt JS là trang trắng —
   trong khi luật của báo cáo này là bản tĩnh phải đọc được. */
html.js .reveal{opacity:0;transform:translateY(12px);transition:opacity .4s ease,transform .4s ease}
/* PHẢI cùng độ ưu tiên với dòng trên (`html.js` là một mức nữa): viết `.reveal.in` trơn thì luật ẩn
   thắng luật hiện, JS gắn class `in` mà nội dung vẫn trong suốt — đúng lỗi 24/08/2026, cả trang chỉ
   đọc được phần đầu. gate.check_artifact đo opacity thật sau khi cuộn nên nay không lọt được nữa. */
html.js .reveal.in{opacity:1;transform:none}
@media (prefers-reduced-motion: reduce){
  *,*::before,*::after{animation-duration:.01ms !important;animation-iteration-count:1 !important;
    transition-duration:.01ms !important;scroll-behavior:auto !important}
  .reveal{opacity:1;transform:none}
}
@media print{
  :root{--bg:#FFFFFF;--bg-2:#FFFFFF;--ink:#141317;--ink-2:#4B4854;--ink-3:#6B6776;
    --hair:#E4DFD4;--hair-2:#E4DFD4;--accent:#7E5703;--accent-deep:#7E5703;
    --accent-soft:rgba(126,87,3,.14)}
  body{background:#FFFFFF;color:#141317}
  .tabs,.themebtn,.toc-col,.langbar{display:none !important}
  .panel,.langpane{display:block !important}
  .fig-block,table,.chapter{break-inside:avoid}
  .reveal{opacity:1;transform:none}
}
"""

JS = """
(function(){
  var root=document.documentElement;
  /* Đánh dấu "JS đang chạy" NGAY câu đầu: hiệu ứng hiện dần chỉ được ẩn nội dung khi có JS
     để bật lại, nếu không thì tắt JS là trang trắng. */
  root.classList.add('js');
/* @themebtn:start — bản artifact CẮT nguyên khối này (xem run.to_artifact). Cắt bằng mốc, không
   bằng cách khớp nguyên văn cả khối: sửa một dòng bên trong là phép khớp im lặng trượt, nút bị bỏ
   mà mã gọi nút vẫn còn, và MỌI đoạn JS phía sau chết theo (đã dính 24/08/2026: bản artifact không
   bấm được tab và mọi chương ở dưới trong suốt). */
  var btn=document.getElementById('tt');
  if(btn){
    var label=function(){btn.textContent = root.dataset.theme==='dark' ? 'nền sáng' : 'nền tối';};
    try{var s=localStorage.getItem('ua-portfolio-theme'); if(s) root.dataset.theme=s;}catch(e){}
    label();
    btn.addEventListener('click',function(){
      root.dataset.theme = root.dataset.theme==='dark' ? 'light' : 'dark';
      try{localStorage.setItem('ua-portfolio-theme',root.dataset.theme);}catch(e){}
      label();
    });
  }
/* @themebtn:end */
  var tabs=[].slice.call(document.querySelectorAll('.tab'));
  function showTab(id){
    tabs.forEach(function(t){t.setAttribute('aria-selected', String(t.dataset.p===id));});
    [].slice.call(document.querySelectorAll('.panel')).forEach(function(p){p.hidden = p.id!==id;});
  }
  tabs.forEach(function(t){t.addEventListener('click',function(){showTab(t.dataset.p);});});
  /* Bộ chọn category: dropdown gốc + thanh tìm lọc option.
     Ẩn <option> bằng CSS không đáng tin trên mọi trình duyệt, nên thanh tìm DỰNG LẠI danh
     sách từ một mảng, và luôn giữ lại lựa chọn đang xem để trang không bị trắng khi lọc
     không khớp gì. So khớp bỏ dấu: gõ "nhat" tìm được "Tiếng Nhật". */
  var sel=document.getElementById('cat'), q=document.getElementById('catq'),
      cnt=document.querySelector('.cat-count'), scope=document.getElementById('scope-cat');
  var CATS=sel?[].slice.call(sel.options).map(function(o){
      return {v:o.value,t:o.textContent,d:o.disabled};}):[];
  function nrm(t){return (t||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();}
  function showLang(code){
    [].slice.call(document.querySelectorAll('.langpane')).forEach(function(p){
      p.hidden = p.dataset.l!==code;});
    if(scope){var c=CATS.filter(function(o){return o.v===code;})[0];
      if(c) scope.textContent=c.t.split(' · ')[0];}
    try{localStorage.setItem('ua-portfolio-lang',code);}catch(e){}
  }
  var MATCH=[];   /* category KHỚP thanh tìm — Enter chọn cái đầu trong đây, không phải
                     option đầu của dropdown (option đầu có thể là lựa chọn đang xem được
                     giữ lại để trang không trắng). */
  function fillCats(){
    if(!sel) return;
    var k=nrm(q?q.value.trim():''), cur=sel.value;
    var keep=CATS.filter(function(o){
      return !k || nrm(o.t).indexOf(k)>=0 || nrm(o.v).indexOf(k)>=0;});
    MATCH=keep.filter(function(o){return !o.d;});
    if(!keep.some(function(o){return o.v===cur;})){
      var c=CATS.filter(function(o){return o.v===cur;})[0]; if(c) keep=[c].concat(keep);}
    sel.innerHTML='';
    keep.forEach(function(o){var e=document.createElement('option');
      e.value=o.v; e.textContent=o.t; e.disabled=o.d; sel.appendChild(e);});
    sel.value=cur;
    if(cnt) cnt.textContent=keep.length+'/'+CATS.length+' category'
      + (k && keep.length<=1 ? ' — không có category nào khớp “'+q.value.trim()+'”' : '');
  }
  if(sel){
    sel.addEventListener('change',function(){showLang(sel.value);});
    if(q){
      q.addEventListener('input',fillCats);
      q.addEventListener('keydown',function(e){
        if(e.key==='Escape'){q.value='';fillCats();}
        if(e.key==='Enter'){e.preventDefault();
          var f=MATCH[0];
          if(f){sel.value=f.v;showLang(f.v);}}});
    }
    fillCats();
    try{var L=localStorage.getItem('ua-portfolio-lang');
        if(L && CATS.some(function(o){return o.v===L && !o.d;})){sel.value=L;showLang(L);}
    }catch(e){}
  }
  if(!window.matchMedia('(prefers-reduced-motion: reduce)').matches){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){
      if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},
      {rootMargin:'0px 0px -8% 0px'});
    document.querySelectorAll('.reveal').forEach(function(el){io.observe(el);});
  } else {
    document.querySelectorAll('.reveal').forEach(function(el){el.classList.add('in');});
  }
  document.querySelectorAll('table').forEach(function(tb){
    tb.querySelectorAll('th').forEach(function(th,ci){
      th.tabIndex=0;
      function sort(){
        var body=tb.tBodies[0], rows=[].slice.call(body.rows);
        var dir = th.dataset.dir==='asc' ? -1 : 1;
        th.dataset.dir = dir===1 ? 'asc' : 'desc';
        rows.sort(function(a,b){
          var x=a.cells[ci].textContent.trim(), y=b.cells[ci].textContent.trim();
          var nx=parseFloat(x.replace(/\\./g,'').replace(',','.').replace(/[^0-9.\\-]/g,''));
          var ny=parseFloat(y.replace(/\\./g,'').replace(',','.').replace(/[^0-9.\\-]/g,''));
          if(!isNaN(nx)&&!isNaN(ny)) return (nx-ny)*dir;
          return x.localeCompare(y,'vi')*dir;
        });
        rows.forEach(function(r){body.appendChild(r);});
      }
      th.addEventListener('click',sort);
      th.addEventListener('keydown',function(e){
        if(e.key==='Enter'||e.key===' '){e.preventDefault();sort();}});
    });
  });
})();
"""
