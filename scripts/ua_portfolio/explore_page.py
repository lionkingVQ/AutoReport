#!/usr/bin/env python3
"""CSS và JS của trang bổ tương tác — thừa hưởng nguyên `page.CSS`, thêm đúng phần trang này cần.

VÌ SAO KHÔNG CÓ BẢNG MÀU RIÊNG. `visual_lint` chặn ở trần 18 mã màu / 3 hue / 2 họ font, và trang
tĩnh cùng bộ đã dùng KÍN đúng 18 mã. Nên mọi trạng thái mới của trang này (thẻ đang trỏ, nút đang
chọn, nút bị vô hiệu hoá, thẻ hover) đều pha từ token có sẵn bằng `color-mix` — thêm một mã màu là
phải BỎ một mã đang dùng, và không có trạng thái nào ở đây đáng giá bằng một token của trang tĩnh.

VÌ SAO CÂU PHÂN TÍCH LUÔN NẰM TRONG DOM. Cách rẻ nhất để "hover mới hiện" là `title=` hoặc dựng
tooltip bằng JS; cả hai đều làm trình đọc màn hình nghe một trang khác với trang người dùng chuột
thấy, và bàn phím thì không chạm tới được. Ở đây câu nằm sẵn trong DOM, chỉ bị THU GỌN THỊ GIÁC
(`max-height:0`), và bung ra bằng `:hover, :focus-within` CÙNG LÚC — chuột và bàn phím đi cùng một
đường, trình đọc màn hình nghe đủ câu ngay từ đầu. Ai bật "giảm chuyển động" thì câu hiện thường
trực, vì với họ thao tác bung/thu mới là phần gây khó.

VÌ SAO CẮT NÚT ĐỔI NỀN BẰNG MỐC. Bản artifact là một PHÉP BIẾN ĐỔI của trang, nên nó có thể chết JS
trong khi bản nội bộ vẫn tốt (đã dính 24/08/2026 ở trang tĩnh: phép khớp nguyên văn cả khối JS
trượt im lặng, `btn` là null, và MỌI đoạn JS phía sau chết theo). Khối nút ở đây bọc trong hai mốc
`@themebtn:start|end` và `if(btn)`, và `explore.to_artifact` BÁO LỖI khi thiếu mốc.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import page as PG  # noqa: E402

# Nút đổi nền: nguyên văn markup của trang tĩnh, để phép cắt bản artifact dùng ĐÚNG một chuỗi mốc
# cho cả hai trang. Khai ở đây thay vì gõ hai lần trong khung HTML và trong phép cắt.
THEME_BTN = ('<button class="xbtn themebtn" type="button" id="tt" '
             'aria-label="Đổi nền sáng hoặc tối">Light Mode</button>')
JS_MARK = ("/* @themebtn:start", "/* @themebtn:end */")

XCSS = """
/* ================= trang bổ tương tác — SÂN NODE ================= */
/* Leader MKT chốt 25/08/2026: trang này KHÔNG phải một tờ báo cáo cuộn từ trên xuống. Nó là một
   cái cây bung dần trên nền kéo–thả: mở ra chỉ có bốn nút chỉ số, bấm một nút thì lớp con MỚI
   hiện ra, và các lớp nối với nhau bằng DÂY — dây dày theo tỉ trọng của ô con trong ô cha, nên
   nhìn là thấy tương quan chứ không phải bốn cái thẻ rời. Bản cũ bày sẵn năm bảng lớp 1, một lưới
   thẻ, hai đoạn dẫn và một dải tag: đủ mọi thứ trên màn hình cùng lúc, và đó chính là lời phàn
   nàn "vẫn quá bừa bãi". Năm bảng đó nay sống ở MỘT FILE RIÊNG (bản đọc được khi tắt JS). */
.xmain{grid-column:1/-1;max-width:1440px}
/* TRẦN BỀ NGANG CỦA RIÊNG TRANG BỔ (Leader MKT 03/09/2026 — "màn 21:9 mà canvas không tự nở ra").
   `page.CSS` kẹp `.page` ở 1440px và nó DÙNG CHUNG với trang tĩnh lẫn file bảng lớp 1: cả hai là
   trang đọc tuần tự, ở đó 1440px là ĐỘ DÀI DÒNG CHỮ chứ không phải một giới hạn tuỳ tiện. Sân node
   thì ngược lại — nó không có dòng chữ nào, nó có một HÀNG 13 ô rộng 3.608px (13×248 + 12×32).
   VÌ SAO 2.640px CHỨ KHÔNG `max-width:none`. Mở toang thì bậc gốc 3–4 node thành một cụm nhỏ giữa
   bãi trống, đúng thứ `focusPair` đã phải dựng riêng để chữa. Con số này ĐO RA, không chọn cho
   đẹp: `render()` chỉ canh lại cả cây (`fit()`) khi `fitK() ≥ 0,62`, mà `fitK = (sb.width−56)/3608`
   → cần `sb.width ≥ 2.293px`; cộng thanh `.nvrail` 206px + khe 22px + hai lề 48px ⇒ 2.617px, làm
   tròn lên 2.640px. Đo lại sau khi nới: `.xmain` 1.372 → 2.640px ở 3440px, `fitK` 0,365 → 0,71,
   tức bậc Country lần đầu tiên hiện TRỌN mà không phải kéo.
   KHÔNG dùng mẹo full-bleed `100vw`: nó tính cả thanh cuộn nên đẻ cuộn ngang ở 390px, và phép
   `pageScroll` của cổng (10) sẽ đỏ. */
.page.xwide{--stage-max:2640px;max-width:var(--stage-max);padding:0 clamp(20px,1.6vw,48px);
  grid-template-columns:minmax(0,1fr);gap:0}
.page.xwide>.xmain{max-width:none}
/* HAI TAB (Leader MKT chốt 25/08/2026). Sân node phải chiếm trọn màn hình, nên MỌI khối chữ —
   dòng ô-đang-đứng, câu nhận định, chú giải, cách đọc, giới hạn, chân trang — dọn sang tab thứ hai.
   Trước đó chúng nằm ngay dưới sân và ăn mất nửa dưới màn hình. */
.xtabs{display:flex;gap:var(--sp-md);border-bottom:1px solid var(--hair);margin-top:var(--sp-md)}
.xtab{appearance:none;background:none;border:0;border-bottom:2px solid transparent;
  color:var(--ink-3);font-family:inherit;font-size:14.5px;padding:9px 2px;cursor:pointer;
  min-height:40px;touch-action:manipulation;transition:color .18s ease,border-color .18s ease}
.xtab[aria-selected="true"]{color:var(--ink);border-bottom-color:var(--accent)}
.xtab:hover{color:var(--ink-2)}
/* Không có JS thì KHÔNG có tab — hai phần hiện thẳng ra, vì `hidden` lúc đó là một lời hứa mà
   không ai thực hiện được: người tắt JS sẽ mất hẳn nửa nội dung mà không có nút nào mở lại. */
html:not(.js) .xpane[hidden]{display:block}
/* Đầu trang gọn về ba dòng. Khối 5 trường bắt buộc vẫn còn nguyên — nhưng gấp trong `details`, vì
   nó là trường KHAI BÁO của báo cáo, không phải thứ người đọc cần thấy trước cái cây. */
/* ĐẦU TRANG GỘP THÀNH MỘT THANH: tên báo cáo và hai tab đứng CÙNG một hàng. Ba vòng trước đầu
   trang lần lượt là 440px (h1 cỡ báo in + nhận định + đoạn dẫn), rồi 234px (h1 một dòng + hàng
   eyebrow + hàng tab riêng) — sân node vẫn không "full màn hình" như yêu cầu. Nay còn ~46px:
   eyebrow và mọi khối chữ xuống tab hai, h1 co lại và cắt đuôi khi hẹp. */
.xhead{display:flex;flex-wrap:wrap;align-items:center;gap:var(--sp-xs) var(--sp-lg);
  padding:var(--sp-sm) 0 0;border-bottom:1px solid var(--hair)}
.xhead h1{font-family:var(--display);font-size:clamp(15px,1.5vw,20px);line-height:1.3;margin:0;
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:min(56vw,660px)}
.xhead .xtabs{border-bottom:0;margin-top:0;margin-left:auto}
/* NÚT ĐỔI NỀN đứng trong header và ĐI CÙNG BẢN PHÁT HÀNH (Leader MKT chốt 25/08/2026). Trước đó nó
   là nút nổi góc màn hình và bị cắt khỏi bản artifact — với lý do "bản phát hành theo nền của nơi
   nhúng". Lý do đó đúng về kỹ thuật nhưng sai về nhu cầu: người xem muốn đổi nền NGAY TRÊN TRANG,
   không phải đi đổi cài đặt của cả tài khoản rồi quay lại. Nơi nhúng vẫn thắng khi người xem đổi
   nền ở đó — đây là nút thêm một đường, không phải nút giành quyền. */
.xhead .themebtn{position:static;right:auto;bottom:auto;z-index:auto;min-height:32px;
  padding:5px 10px;font-family:var(--mono);font-size:12px;border-radius:6px}
/* Tab "Sân node" không cuộn: sân đã ăn hết chỗ trống, phần đệm dưới của `main` chỉ đẻ ra một dải
   trống và một thanh cuộn dọc dài 20px — vừa đủ để trang giật khi lăn chuột chạm mép sân. */
.xmain{padding-bottom:0}
#pane-info{padding-bottom:var(--sp-lg)}
#pane-info .eyebrow{margin-top:var(--sp-md)}
#pane-info .finding{margin-top:var(--sp-xs)}
#pane-info .lead{margin-top:var(--sp-sm)}
.xmeta{margin:var(--sp-sm) 0 0}
.xmeta>summary{cursor:pointer;min-height:34px;padding:5px 0;font-family:var(--mono);font-size:11px;
  letter-spacing:.08em;text-transform:uppercase;color:var(--ink-3);transition:color .18s ease}
.xmeta>summary:hover,.xmeta[open]>summary{color:var(--ink)}
.xmeta .meta-head{margin:var(--sp-xs) 0 0}
/* Thanh công cụ: kỳ đối chiếu · đường đang đứng · phóng to thu nhỏ. Một hàng, cuộn ngang khi hẹp
   thay vì xuống ba dòng — sân node bên dưới mới là chỗ đáng chiều cao. */
/* HÀNG CÔNG CỤ ĐÃ BIẾN MẤT. Kỳ đối chiếu và nút phóng lên header; đường-đang-đứng và bộ chọn
   chiều bổ xuống thẳng sân. Còn đúng một thanh trên đầu, sân ăn hết phần còn lại. */
.xtool{display:flex;flex-wrap:wrap;gap:var(--sp-xs) var(--sp-md);align-items:center;
  border-bottom:1px solid var(--hair);padding:6px 0;margin-top:0}
.xtool .xlbl{font-family:var(--mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase;
  color:var(--ink-3)}
.xhead .xspace{flex:1 1 auto}
.xrow{display:flex;flex-wrap:wrap;gap:var(--sp-xs) var(--sp-sm);min-width:0}
/* KỲ ĐỐI CHIẾU = hai nút PoP / YoY trên header (Leader MKT chốt 25/08/2026). Bên trong vẫn là
   RADIO THẬT trong fieldset/legend, chỉ mặc áo nút: bàn phím (mũi tên chọn trong nhóm), trình đọc
   màn hình (biết đây là chọn-một-trong-hai) và mobile đã có sẵn hành vi đúng cho radio — dựng lại
   bằng `button` + `aria-checked` là dựng lại một thứ trình duyệt làm tốt hơn, và cổng khung màn
   hình chặn đúng chuyện đó. Nhãn ngày tháng bỏ khỏi nút: nó nằm sẵn trong khối 5 trường ở tab hai,
   in lại lần nữa trên header chỉ để nút dài gấp bốn. */
.xfs{border:0;margin:0;padding:0;display:inline-flex;align-items:center;gap:0}
.xfs legend{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;
  clip-path:inset(50%);white-space:nowrap}
.xrad{display:inline-flex;align-items:center;justify-content:center;min-height:32px;
  font-family:var(--mono);font-size:12px;letter-spacing:.04em;color:var(--ink-3);
  border:1px solid var(--hair-2);padding:5px 12px;cursor:pointer;
  transition:color .18s ease,border-color .18s ease,background-color .18s ease}
.xrad:first-of-type{border-radius:6px 0 0 6px}
.xrad:last-of-type{border-radius:0 6px 6px 0;border-left:0}
.xrad input{position:absolute;opacity:0;width:1px;height:1px}
.xrad:hover{color:var(--ink)}
.xrad:has(input:checked){color:var(--ink);border-color:var(--accent);
  background:color-mix(in srgb, var(--accent) 15%, var(--bg-2))}
.xrad:has(input:focus-visible){outline:2px solid var(--accent);outline-offset:2px}
/* Mọi thứ bấm được là `button` thật — kể cả node trên sân. Div có onclick thì bàn phím không tới,
   Enter/Space không ăn, và trình đọc màn hình không biết đó là chỗ bấm. */
.xbtn{appearance:none;background:var(--bg-2);border:1px solid var(--hair-2);border-radius:6px;
  color:var(--ink-2);font-family:var(--body);font-size:13.5px;padding:8px 12px;min-height:40px;
  cursor:pointer;touch-action:manipulation;text-align:left;
  transition:color .18s ease,border-color .18s ease,background-color .18s ease}
.xbtn:hover{color:var(--ink);border-color:var(--accent);
  background:color-mix(in srgb, var(--accent) 8%, var(--bg-2))}
.xbtn[aria-pressed="true"],.xbtn[aria-current="page"]{color:var(--ink);border-color:var(--accent);
  background:color-mix(in srgb, var(--accent) 15%, var(--bg-2))}
/* Nút không dùng được KHÔNG biến mất — nó ở lại, mờ đi, và mang chữ lý do. Ẩn nút đi thì người
   đọc tưởng chiều đó không tồn tại, rồi đi tìm nó ở chỗ khác. */
.xbtn:disabled{cursor:not-allowed;background:none;border-color:var(--hair);
  color:color-mix(in srgb, var(--ink-3) 62%, var(--bg))}
/* Lý do vô hiệu hoá phải THÀNH CHỮ, không chỉ nằm trong thuộc tính: nút xám không lời giải thích
   thì người đọc đi tìm chiều đó ở chỗ khác. */
.xbtn:disabled .why{display:block;font-family:var(--mono);font-size:10.5px;line-height:1.35;
  margin-top:2px}
.xbtn .why{display:none}
/* ĐƯỜNG ĐANG ĐỨNG = dải DỌC neo bên trái sân (Leader MKT chốt 25/08/2026). Cây đổ xuống, nên một
   danh sách xếp dọc đọc đúng chiều của cây: bậc trên ở trên, bậc dưới ở dưới, và người đọc thấy
   ngay mình đã chọn những ô nào mà không phải rời mắt khỏi sân. Bản nằm ngang trên thanh công cụ
   thì mỗi bậc là một chip rời, cùng đọc từ trái sang trong khi cây đọc từ trên xuống. */
.xcrumb{display:flex;flex-direction:column;align-items:stretch;gap:2px;margin:0;padding:0;
  list-style:none;min-width:0}
.xcrumb li{display:block}
.xcrumb .xsep{display:block;font-family:var(--mono);font-size:10px;line-height:1;
  color:var(--ink-3);margin:1px 0 1px 11px}
.xcrumb .xbtn{font-size:12px;padding:5px 9px;min-height:30px;width:100%;
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nvrail{position:absolute;left:10px;top:10px;z-index:8;max-width:min(206px,34%);
  max-height:calc(100% - 20px);overflow:auto;overscroll-behavior:contain;
  background:color-mix(in srgb, var(--bg) 88%, transparent);
  border:1px solid var(--hair);border-radius:8px;padding:7px 8px}
/* TẦNG TRÊN CÙNG của đường đang đứng = ĐIỂM ĐẦU của đường bổ. Không có nó thì dải đọc là "Cả danh
   mục → Tiếng Nhật → Mazii" mà không nói đang đọc con số nào — Total User hay Spend đọc ra hai câu
   chuyện khác hẳn. Cố tình KHÔNG phải nút: bấm vào nó không có chỗ nào để đi (đổi chỉ số là bấm
   node ở hàng gốc), và một nút bấm không làm gì là một lời hứa suông.
   NÓ IN ĐIỂM ĐẦU, KHÔNG IN CHỈ SỐ ĐANG XEM (Leader MKT chốt 05/09/2026: *"khi bấm transfer thì
   điểm khởi đầu cũng bị đổi thành transfer luôn, đáng lẽ vẫn phải là Revenue"*). Đây là dải ĐƯỜNG
   ĐI: đọc từ trên xuống nó phải trả lời *xuất phát từ đâu → qua những bậc nào*, mà một dải có
   `Transfer` ở đỉnh RỒI `Revenue mix: Transfer` ở bậc dưới thì nói cùng một thứ hai lần và mất
   hẳn tên của chỗ xuất phát. Chỉ số đang xem KHÔNG mất khỏi trang: bậc cuối của chính dải này nói
   ra nó, khối đọc ở tab Appendix in `{chỉ số} · ô đang đứng`, và mặt node mang nhãn của nó. */
.nvmetric{display:block;font-family:var(--mono);font-size:11.5px;letter-spacing:.03em;
  line-height:1.5;color:var(--ink);border:1px solid var(--accent);border-radius:6px;
  background:color-mix(in srgb, var(--accent) 7%, var(--bg-2));padding:5px 9px;min-height:30px;
  /* Nền NHẠT HƠN ô đang-đứng (7% so với 15%): trong một dải dọc chỉ được có MỘT thứ nổi nhất, và
     thứ đó phải là chỗ mình đang đứng, không phải cái nhãn chỉ số. */
  /* Viền TRÒN ĐỦ BỐN CẠNH chứ không phải vạch màu bên trái: `visual_lint` cấm công thức
     "border-left stripe callout" — nó là khuôn hộp-chú-ý của template dashboard, và trang này đã
     có một ngôn ngữ riêng cho "đang chọn" (viền accent + nền pha accent) ở nút và ở node. */
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nvrail>.xlbl{display:block;font-family:var(--mono);font-size:10px;letter-spacing:.08em;
  text-transform:uppercase;color:var(--ink-3);margin-bottom:5px}
/* ---- THANH THU VỀ MỘT NHÃN — chốt cửa CUỐI của phép chống che node ----
   VÌ SAO CÓ (đo 28/08/2026 trên 3.350 lượt soi tâm node, cả hai sân, cả hai khổ). `.nvrail` đứng
   ĐÈ lên sân (`z-index:8`, nền 88% đục), nên node rơi vào cột của nó là node KHÔNG BẤM ĐƯỢC. Phép
   né bằng cách DỊCH CÂY (`avoidRail`) gỡ được phần lớn, nhưng nó không thể gỡ hết và lý do là hình
   học chứ không phải thiếu sót: một hàng 13 ô Country rộng gấp mấy lần sân, nên đẩy cây sang phải
   để cứu ô đang bị che thì một ô KHÁC (vốn nằm ngoài mép trái) trôi vào đúng cột đó — đuổi bắt vô
   tận, và đó là lý do vòng lặp dừng ở ba lượt. Đo trước khi có luật này: 2 node bị che ở 1440×900
   và 28 node ở 988×596, tất cả đều `<- .nvrail`, không một node nào bị thứ khác che.
   Nên khi hết đường dịch, thanh THU VỀ ĐÚNG MỘT NHÃN (~24px cao): phần chiếm sân co lại còn một
   góc bé xíu mà phép dịch gỡ nổi. Nhãn vẫn nằm nguyên chỗ cũ kèm dấu `+` và bấm vào là mở lại, nên
   không có gì biến mất khỏi trang — chỉ tạm nhường chỗ, đúng cách trang này đã nhường chỗ cho chú
   giải ở khổ điện thoại.
   DẤU MỞ LÀ `+` THUẦN ASCII, và đó là một phép sửa đã trả giá một lượt: bản đầu dùng `▸` (U+25B8)
   và bộ chữ mono của trang KHÔNG có glyph đó — Chrome vẽ ô tofu kèm mã hex bên trong, nên nhãn
   đọc lên thành `CURRENT FLOW ◻25B8`. Cũng KHÔNG mượn `↓`: `.xcrumb .xsep` đã dùng đúng dấu ấy cho
   nghĩa "bậc tiếp theo của đường đang đứng", và một dấu hai nghĩa trên cùng một trang bổ số là
   đúng lớp lỗi §36. `+` thì bộ chữ nào cũng có và nghĩa "mở ra" thì không lẫn với gì.
   LUẬT NÀY KHÔNG THAY `avoidRail`, NÓ LÀ BẬC THỨ HAI CỦA CHÍNH NÓ: phép dịch chạy trước (giữ được
   thanh thì giữ), thu về nhãn chỉ chạy khi phép dịch đã bó tay. */
.nvwrap.railtuck .nvrail{max-height:none;height:auto;overflow:hidden;cursor:pointer;
  max-width:min(168px,32%)}
.nvwrap.railtuck .nvrail>*:not(.xlbl){display:none}
.nvwrap.railtuck .nvrail>.xlbl{margin-bottom:0;color:var(--ink-2)}
.nvwrap.railtuck .nvrail>.xlbl::after{content:" +";color:var(--accent)}

/* ---------------- sân node: nền kéo–thả, phóng to thu nhỏ ---------------- */
/* `touch-action:none` để một ngón kéo nền thay vì cuộn trang; nếu để mặc định thì trên điện thoại
   sân này không kéo được, chỉ zoom được — mà zoom không có kéo là bị nhốt ở góc trái trên. */
/* Chiều cao ĐẶT BẰNG JS theo chỗ trống thật còn lại của khung nhìn; con số dưới đây chỉ là mức
   lùi khi JS chưa chạy. Dùng `vh` cứng thì trên máy có thanh công cụ trình duyệt cao, mép dưới của
   sân bị đẩy khuất và người đọc không thấy thanh Bổ tiếp. */
.nvwrap{position:relative;height:82vh;min-height:380px;margin-top:var(--sp-sm);
  border:1px solid var(--hair);border-radius:8px;background:var(--bg-2);overflow:hidden;
  touch-action:none;cursor:grab;contain:paint}
.nvwrap.drag{cursor:grabbing}
.nvwrap:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
/* Lớp thế giới: MỘT phép biến đổi duy nhất cho cả dây lẫn node, nên chúng không bao giờ lệch nhau.
   Vẽ dây bằng SVG riêng rồi định vị node bằng CSS thì hai hệ toạ độ phải khớp — cách chắc chắn
   nhất là để chung một lớp và chỉ transform lớp đó. */
.nvworld{position:absolute;left:0;top:0;transform-origin:0 0;will-change:transform}
.nvedges{position:absolute;left:0;top:0;overflow:visible;pointer-events:none}
/* Dây nối KHÔNG mã hoá hướng tăng/giảm — chỉ mã hoá TỈ TRỌNG bằng độ dày. Với chi tiêu thì giảm là
   tốt, nên một bảng màu "xanh lên / đỏ xuống" trên dây sẽ nói ngược ở đúng nhánh Spend; hướng đã
   nằm ở chữ trong node rồi. */
/* MÀU DÂY ĐO RA CHỨ KHÔNG CHỌN CHO ĐẸP. Bản trước lấy `--hair-2` (màu đường kẻ) làm dây trung
   tính — đo được 1,12:1 so với nền ở CẢ HAI nền, tức không nhìn thấy gì. Đường kẻ ô và dây nối là
   hai vai khác nhau: đường kẻ cố tình mờ để không tranh chỗ, còn dây nối LÀ NỘI DUNG. Lấy `--ink-3`
   (màu chữ phụ) làm gốc và nâng đáy độ mờ, đạt ngưỡng 3:1 của thành phần đồ hoạ. */
.nvedge{fill:none;stroke:var(--ink-3);stroke-linecap:round}
/* Dây mang HAI mã hoá: độ dày = tỉ trọng của ô con trong ô cha; màu = mức đóng góp vào thay đổi.
   Nhờ vậy sợi vừa dày vừa đỏ chính là đường dẫn tới chỗ hỏng nhất — nhìn một cái là thấy. */
.nvedge.bad3{stroke:var(--neg)}
.nvedge.bad2{stroke:color-mix(in srgb, var(--neg) 62%, var(--hair-2))}
.nvedge.good{stroke:var(--pos)}
.nvedge.on{stroke:var(--accent)}
.nvlevel{position:absolute;left:0;top:0;width:0;height:0;margin:0;padding:0;list-style:none}
/* Chiều cao TỰ CO. Node có hai chip (vd "mẫu mỏng · n=1" + "đóng góp 7,6%") thì một hàng chip
   không đủ chỗ và chữ bị cắt cụt giữa chừng — đã thấy khi soi ảnh ở bậc sản phẩm. Phép xếp cây ĐO
   chiều cao thật của từng node sau khi chèn DOM, nên node cao thấp khác nhau không phá xếp lớp. */
.nvnode{position:absolute;display:flex;flex-direction:column;gap:1px;width:206px;min-height:92px;
  background:var(--bg-2);border:1px solid var(--hair-2);border-radius:8px;
  padding:9px 12px;color:var(--ink);font-family:var(--body);text-align:left;cursor:pointer;
  touch-action:manipulation;overflow:visible;
  transition:border-color .18s ease,background-color .18s ease}
.nvnode:hover{border-color:var(--accent);
  background:color-mix(in srgb, var(--accent) 7%, var(--bg-2))}
.nvnode:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
/* MÀU THEO MỨC ĐỘ VẤN ĐỀ (Leader MKT chốt 25/08/2026: "màu sắc đa dạng lên để thể hiện rõ ở đâu
   đang có vấn đề lớn nhất"). Sắc độ mã hoá PHẦN ĐÓNG GÓP vào mức thay đổi của lớp, không mã hoá
   độ lớn tuyệt đối — ô to mà đứng yên thì không phải vấn đề.
   HƯỚNG TÍNH THEO NGHĨA, KHÔNG THEO DẤU: với Spend thì CHI TĂNG mới là đỏ, chi giảm là xanh. Một
   bảng màu "âm là đỏ" sẽ tô đỏ đúng cái nhánh đang tiết kiệm được tiền.
   Mọi sắc độ pha từ `--neg`/`--pos` bằng `color-mix` — trần 18 mã màu của visual_lint đã kín, thêm
   một mã mới là phải bỏ một mã đang dùng. */
.nvnode{border-left-width:3px}
.nvnode[data-sev="bad3"]{border-left-color:var(--neg);
  background:color-mix(in srgb, var(--neg) 14%, var(--bg-2))}
.nvnode[data-sev="bad2"]{border-left-color:color-mix(in srgb, var(--neg) 72%, var(--hair-2));
  background:color-mix(in srgb, var(--neg) 7%, var(--bg-2))}
.nvnode[data-sev="bad1"]{border-left-color:color-mix(in srgb, var(--neg) 38%, var(--hair-2))}
.nvnode[data-sev="good"]{border-left-color:var(--pos);
  background:color-mix(in srgb, var(--pos) 9%, var(--bg-2))}
.nvnode[data-sev="flat"]{border-left-color:var(--hair-2)}
/* Node OTHERS là RỔ GỘP của những ô không được tick, không phải một ô thật của phép bổ — viền đứt
   để mắt phân biệt ngay. Nó VẪN mang số thật và vẫn cộng vào tổng của ô cha: gộp chứ không giấu. */
.nvnode.other{border-style:dashed}
/* NODE "CHƯA QUY ĐƯỢC" — viền CHẤM, cố ý KHÁC viền ĐỨT của rổ `Others`. Hai rổ nghe giống nhau mà
   khác hẳn nguồn gốc: `Others` là những ô người đọc bỏ tick (bấm vào là mở lại), còn node này là
   khoản chi mà NGUỒN không tách xuống được chiều đang bổ — đo kỳ 2026-07, bổ ME theo nền tảng thì
   nó mang 727.916.299 VND = 27,4% ME. Không thêm mã màu nào: chỉ đổi kiểu nét viền, vì trần 18 mã
   của `visual_lint` đã kín. */
.nvnode.unattr{border-style:dotted}
/* NODE CỦA HỌ SÂN "wide" RỘNG HƠN — 248px thay vì 206px, và đây là con số ĐO RA chứ không chọn cho
   đẹp. Số của tab UA là lượt cài (`351.931` — 7 ký tự), số của tab Business là tiền theo triệu kèm
   đơn vị (`8.130,1 tr` — 10 ký tự) và nó đứng cùng hàng với mức đổi: `8.130,1 tr −16,9%` là 17 ký
   tự × ~12px của JetBrains Mono 20px = 204px, trong khi lòng node 206px chỉ còn 182px. Hậu quả đo
   thật ở 1440px: MỌI node tiền in ra `8.130,1…` — mất đúng cái đơn vị. Hai dòng tỉ số cũng cần chỗ
   (`Me/Re đủ — (không quy được)` là 27 ký tự mono 11,5px = 186px).
   Ở 390px thì giữ nguyên 152px của khối hẹp: hai node cạnh nhau phải lọt một màn (2 × 152 + khe 30
   = 334 trên khung sân ~348), rộng hơn là người dùng điện thoại phải kéo ngang cho từng ô. */
.xpane[data-nodew="wide"] .nvnode{width:248px}
/* Dòng tỉ số ĐƯỢC XUỐNG DÒNG. Ba dòng khác của node là số ngắn nên cắt bằng `…` không mất nghĩa;
   dòng này mang CÂU LÝ DO (`— (không quy được)`), và một câu bị cắt đuôi thì phần bị cắt chính là
   phần nói vì sao. Phép xếp cây ĐO chiều cao thật sau khi chèn DOM nên node cao thêm không phá xếp
   lớp. */
.nvnode .xr{white-space:normal}
/* Node đang đứng: viền đậm hơn + nền pha accent. Không đổi kích thước — node phình ra khi chọn thì
   cả lớp phải xếp lại, và mắt mất chỗ neo. Đứng SAU khối màu mức độ để thắng nó. */
.nvnode[aria-pressed="true"],.nvnode.cur{border-color:var(--accent);
  background:color-mix(in srgb, var(--accent) 15%, var(--bg-2))}
.nvnode .xname{font-size:13.5px;line-height:1.25;color:var(--ink);
  overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.nvnode .xval{font-family:var(--mono);font-size:20px;font-weight:600;line-height:1.15;
  letter-spacing:-.01em;color:var(--ink)}
/* Số chính và mức đổi CÙNG MỘT HÀNG: mắt đọc "bao nhiêu" và "đổi bao nhiêu" trong một nhịp, và
   node tiết kiệm được một dòng.
   KHÔNG CO SỐ CHÍNH, CHO HÀNG XUỐNG DÒNG (sửa 27/08/2026). Bản trước để `flex:0 1 auto` nên khi
   hai thứ không đủ chỗ thì SỐ TIỀN bị cắt bằng `…` — mà phần bị cắt luôn là ĐUÔI, tức đúng cái
   đơn vị: `8.130,1 tr` thành `8.130,…`, đọc ra sai hẳn bậc độ lớn. Đo thật: ở 390×780 có 14/29 con
   số bị cắt (11 mất chữ `tr`), ở 1440 còn node `Thị trường khác` cần 83px trong ô 71px vì mức đổi
   của nó in nguyên `−12,9 tr VND` (141px). Cho hàng xuống dòng thì mức đổi tụt xuống dòng dưới,
   hai thứ vẫn CÙNG CỠ và CÙNG ĐỘ ĐẬM nên vẫn ngang cấp đúng như đã chốt — chỉ khác là xếp dọc, và
   chỉ khi thật sự không đủ chỗ. `overflow` + `ellipsis` giữ lại làm chốt cửa cho chuỗi dài bất
   thường. */
.nvnode .xvalrow{display:flex;flex-wrap:wrap;align-items:baseline;gap:7px;min-width:0}
.nvnode .xvalrow .xval{flex:0 0 auto;min-width:0;overflow:hidden;text-overflow:ellipsis;
  white-space:nowrap}
/* NGANG CẤP THẬT: cùng cỡ, cùng độ đậm, cùng khoảng chữ với số chính. Mức đổi là thứ người đọc
   báo cáo so-kỳ tìm trước tiên, nên để nó nhỏ hơn là xếp nó xuống hàng hai bằng thị giác trong khi
   nội dung thì không. */
.nvnode .xdelta{flex:0 0 auto;font-family:var(--mono);font-size:20px;font-weight:600;
  line-height:1.15;letter-spacing:-.01em;font-style:normal;white-space:nowrap}
/* 13px, KHÔNG 11,5px (Leader MKT chốt 03/09/2026 — "tag bên dưới số chính hơi nhỏ"). Bậc so với
   `.xval` 20px đi từ 1,74 xuống 1,54, tức vẫn thấp hơn số chính một nhịp rõ ràng nhưng đọc được ở
   khoảng cách ngồi họp. Ngưỡng tương phản KHÔNG đổi: `explore_gate._need()` chỉ hạ xuống 3,0:1 khi
   chữ ≥24px (hoặc ≥18,66px và đậm), nên 13px vẫn phải đạt 4,5:1 y như 11,5px — phóng to chữ ở đây
   không mua rẻ được một dấu tích nào của phép (11)/(28). */
.nvnode .xd,.nvnode .xshare{font-family:var(--mono);font-size:13px;color:var(--ink-2);
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
/* Chip ở cùng vùng "tag dưới số chính" nên đi cùng một nhịp. Khai TRONG `XCSS` chứ không sửa
   `page.CSS` — bảng màu/cỡ chữ ở đó dùng chung với TRANG TĨNH và với file bảng lớp 1, hai trang
   đọc tuần tự mà cỡ chip của chúng không liên quan gì tới mặt node. */
.nvnode .chip{font-size:12px}
/* Delta giá nằm TRÊN NỀN ĐÃ PHA (node đang chọn pha accent, node xấu pha đỏ) nên màu gốc không còn
   đủ tương phản: đo được 3,99:1 ở nền tối và 4,04:1 ở nền sáng, dưới ngưỡng 4,5:1 của chữ nhỏ. Pha
   thêm màu CHỮ vào: nền tối thì `--ink` sáng nên màu sáng lên, nền sáng thì `--ink` tối nên màu đậm
   lại — một công thức, đúng cho cả hai nền. */
.nvnode .d.good{color:color-mix(in srgb, var(--pos) 74%, var(--ink))}
.nvnode .d.bad{color:color-mix(in srgb, var(--neg) 74%, var(--ink))}
.nvnode .xchips{display:flex;flex-wrap:wrap;gap:4px;margin-top:2px}
/* Node KHÔNG còn khối chữ bung ra: hai chỉ số giá đã thành hai dòng thường trực. Khối bung ra
   chỉ hiện khi có chuột — điện thoại không có chuột, và bản in thì mất hẳn. */
.xnote i{display:block;font-style:normal}
.xnote i+i{margin-top:3px}
/* Nút phóng to thu nhỏ neo vào góc sân, KHÔNG nằm trong lớp thế giới — nếu nằm trong thì chính nó
   cũng bị phóng to và ở mức thu nhỏ nhất thì bấm không trúng. */
/* ĐỨNG NGOÀI SÂN, trên thanh công cụ. Hai lần thử đặt nó trong sân đều hỏng: góc dưới-phải thì
   đụng nút đổi nền (cố định theo khung nhìn), góc trên-phải thì đè lên chính node của lớp cuối —
   cả hai đều chỉ thấy khi SOI ẢNH. Một cụm nút nổi trên sân luôn tranh chỗ với nội dung của sân;
   chỗ đúng của nó là ngoài sân. */
.nvzoom{display:flex;gap:5px}
.nvzoom .xbtn{min-height:34px;padding:5px 10px;font-family:var(--mono);font-size:12px}
.nvtip{position:absolute;right:10px;bottom:10px;z-index:8;font-family:var(--mono);font-size:11px;
  color:var(--ink-3);background:color-mix(in srgb, var(--bg) 82%, transparent);
  border:1px solid var(--hair);border-radius:6px;padding:5px 9px;pointer-events:none}
/* Thanh BỔ TIẾP nổi trên sân, góc dưới-trái. Nó là CONTROL chứ không phải chữ, nên nó ở lại sân
   khi mọi khối chữ dọn sang tab hai — bỏ nó đi thì không còn cách nào đổi chiều bổ. */
/* BỘ CHỌN CHIỀU nằm NGAY GIỮA HAI BẬC, trên sân (Leader MKT chốt 25/08/2026). Đây là chỗ đúng
   về nghĩa: nó chính là phép biến đổi từ bậc trên xuống bậc dưới, nên nó đứng ở khe giữa hai bậc
   chứ không phải ở một thanh công cụ đâu đó. Mỗi khe một ô — đổi chiều ở khe nào thì cây cắt từ
   khe đó xuống. Ô nằm TRONG lớp thế giới nên nó phóng to thu nhỏ cùng cây; đặt ngoài thì ở mức
   thu nhỏ nó lơ lửng giữa trời, không còn dính vào khe nào.
   Ô là `<select>` gốc của trình duyệt: trên điện thoại nó bung ra bộ chọn của hệ điều hành, bàn
   phím có sẵn mũi tên, và trình đọc màn hình biết đây là chọn-một-trong-nhiều — ba thứ mà một
   danh sách `div` phải dựng lại từ đầu và luôn dựng thiếu. */
.nvpick{position:absolute;z-index:6;display:inline-flex;align-items:center}
.nvsel{appearance:none;background:var(--bg-2);border:1px solid var(--hair-2);border-radius:6px;
  color:var(--ink-2);font-family:var(--mono);font-size:12px;line-height:1.2;
  padding:5px 24px 5px 10px;min-height:30px;max-width:15em;cursor:pointer;
  text-overflow:ellipsis;transition:color .18s ease,border-color .18s ease}
.nvsel:hover{color:var(--ink);border-color:var(--accent)}
.nvsel:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.nvpick .nvcaret{margin-left:-18px;pointer-events:none;font-family:var(--mono);font-size:10px;
  color:var(--ink-3)}
/* THANH LỌC GOM VỀ MỘT SIDEBAR (Leader MKT chốt 25/08/2026), nằm ngay dưới đường-đang-đứng ở cột
   trái sân. Bản trước rải mỗi khe một ô lọc: mỗi lần muốn đổi bộ lọc phải đi tìm đúng cái khe, và
   khe thì trôi theo cây. Sidebar thì đứng yên, và liệt kê MỌI chiều đang có — nhìn một chỗ là biết
   mình đang lọc những gì. Bộ lọc vốn đã khai theo CHIỀU chứ không theo khe, nên đây chỉ là dọn chỗ
   đứng, không đổi ngữ nghĩa. */
.nvfinds{margin-top:8px;border-top:1px solid var(--hair);padding-top:5px}
/* KHỐI GỘP NGUỒN đứng RIÊNG khỏi các khối lọc (Leader MKT chốt 26/08/2026). Nó không đổi thứ HIỆN
   RA — đó là việc của bộ lọc — mà đổi node LÀ CÁI GÌ. Trộn nó vào danh sách tick là mời người đọc
   tưởng nó cũng chỉ là một cái kính lúp, trong khi nó đổi chỗ mình đang đứng và vì vậy nó vào địa
   chỉ trang. Lý do bị khoá viết THÀNH CHỮ ngay dưới ô tick, không nấp trong `title=`. */
.nvmerge .nvwhy{margin:2px 0 0 19px;font-family:var(--mono);font-size:9.5px;
  line-height:1.35;color:var(--ink-3);max-width:15em}
/* KHỐI PHẠM VI đứng TRÊN khối lọc: thứ tự đọc từ trên xuống là `Re` LÀ CÁI GÌ → thấy bao nhiêu ô →
   đọc bằng đường nào. Nó không bao giờ bị khoá, nên nó cũng không có trạng thái xám để tô. */
.nvscope .nvchk{margin-top:2px}
/* GẤP LẠI ĐƯỢC. Ở 390px năm ô lọc cộng đường-đang-đứng cao gần 380px và che mất nửa sân — đúng
   thứ sidebar sinh ra để tránh. `details` gốc của trình duyệt: gấp/mở bằng bàn phím, trình đọc màn
   hình biết trạng thái, và tắt JS vẫn bấm được. JS chỉ quyết định trạng thái BAN ĐẦU theo bề ngang
   màn hình, rồi thôi — người đọc gấp/mở tay thì trang không giành lại. */
.nvfinds>summary{cursor:pointer;list-style:none;min-height:26px;display:flex;align-items:center;
  gap:5px;font-family:var(--mono);font-size:10px;letter-spacing:.08em;text-transform:uppercase;
  color:var(--ink-3);transition:color .18s ease}
.nvfinds>summary::-webkit-details-marker{display:none}
.nvfinds>summary::before{content:"▸";font-size:9px;color:var(--accent)}
.nvfinds[open]>summary::before{content:"▾"}
.nvfinds>summary:hover,.nvfinds[open]>summary{color:var(--ink)}
.nvfinds>div{margin-top:5px}
/* MỖI CHIỀU MỘT KHỐI GẤP ĐƯỢC. Năm chiều × danh sách tick = sidebar cao bằng cả sân và đè lên
   node ở cột trái. Mở sẵn ĐÚNG chiều đang bổ, còn lại gấp — vẫn "có chiều nào thì có bộ lọc đó",
   chỉ khác là không bày cả năm cùng lúc. Người đọc gấp/mở tay thì trang nhớ, không giành lại. */
.nvfindrow{display:block;margin-top:5px}
.nvfindrow:first-of-type{margin-top:0}
.nvfindrow>summary{list-style:none;cursor:pointer}
.nvfindrow>summary::-webkit-details-marker{display:none}
.nvfindrow>summary::after{content:"▸";font-size:9px;color:var(--accent);margin-left:auto}
.nvfindrow[open]>summary::after{content:"▾"}
.nvfindrow:focus-within .nvchecks{border-color:var(--accent)}
.nvfindhead{display:flex;align-items:center;justify-content:space-between;gap:6px;
  font-family:var(--mono);font-size:10px;letter-spacing:.06em;text-transform:uppercase;
  color:var(--ink-3);margin-bottom:3px}
/* CHECKBOX chứ không phải ô gõ chữ (Leader MKT chốt 25/08/2026): 13 nước mà phải gõ tay thì lọc
   đến bao giờ. Danh sách cuộn trong khung riêng — dài bao nhiêu cũng không đẩy sidebar cao lên. */
/* Ô SEARCH lọc chính DANH SÁCH TICK (không lọc canvas): bậc Country 13 ô cộng Project 12 ô thì tìm
   bằng mắt vẫn chậm dù đã cuộn được. Nó là kính lúp cho danh sách; thứ quyết định canvas vẫn là
   dấu tick. */
.nvsearch{appearance:none;width:100%;margin-top:3px;background:var(--bg-2);
  border:1px solid var(--hair-2);border-radius:6px;color:var(--ink);
  font-family:var(--body);font-size:11.5px;line-height:1.2;padding:4px 7px;min-height:26px;
  transition:border-color .18s ease}
.nvsearch::placeholder{color:var(--ink-3)}
.nvsearch:hover,.nvsearch:focus{border-color:var(--accent)}
.nvsearch:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.nvchecks{max-height:7.8em;overflow:auto;overscroll-behavior:contain;margin-top:3px;
  border:1px solid var(--hair);border-radius:6px;padding:4px 5px;background:var(--bg-2);
  transition:border-color .18s ease}
/* Hàng tick là `div` CHỨA một `label`, không phải chính `label` — nút ONLY nằm cùng hàng, mà nút
   nằm trong `label` thì bấm nó cũng lật luôn ô tick (hành vi mặc định của nhãn). Tách ra là hết
   phải chống đỡ bằng `preventDefault`. */
.nvchk{display:flex;align-items:center;gap:6px;min-height:24px;padding:1px 3px;border-radius:4px;
  font-size:12px;line-height:1.25;color:var(--ink-2);
  transition:color .18s ease,background-color .18s ease}
.nvchk:hover{color:var(--ink);background:color-mix(in srgb, var(--accent) 10%, transparent)}
.nvchk>label{display:flex;align-items:center;gap:6px;flex:1 1 auto;min-width:0;cursor:pointer}
.nvchk input{accent-color:var(--accent);width:13px;height:13px;flex:0 0 auto;cursor:pointer}
.nvchk span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.nvonly{appearance:none;background:none;border:0;flex:0 0 auto;cursor:pointer;padding:2px 3px;
  min-height:20px;font-family:var(--mono);font-size:9.5px;letter-spacing:.06em;
  text-transform:uppercase;color:var(--ink-3);transition:color .18s ease}
.nvonly:hover{color:var(--accent);text-decoration:underline;text-underline-offset:2px}
.nvonly:focus-visible{outline:2px solid var(--accent);outline-offset:1px}
/* Ô ĐANG BỔ THEO thì khoá: bỏ tick nó là tự cắt mất chỗ mình đang đứng. */
.nvchk input:disabled{cursor:not-allowed}
.nvchk input:disabled+span{color:var(--ink-3)}
.nvchk:has(input:focus-visible){outline:2px solid var(--accent);outline-offset:1px}
.nvacts{display:flex;gap:10px;margin-top:4px}
.nvact{appearance:none;background:none;border:0;padding:2px 0;min-height:22px;cursor:pointer;
  font-family:var(--mono);font-size:10px;letter-spacing:.05em;text-transform:uppercase;
  color:var(--ink-3);text-decoration:underline;text-underline-offset:2px;
  transition:color .18s ease}
.nvact:hover{color:var(--accent)}
.nvact:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
/* Chip đếm CHỈ hiện khi đang lọc — nó là lời khai "bạn đang không nhìn thấy hết", nên nó phải
   mang màu nhấn chứ không lẫn vào nền. */
.nvcount{font-family:var(--mono);font-size:10px;white-space:nowrap;
  color:var(--accent);border:1px solid var(--accent);border-radius:5px;padding:3px 6px;
  background:color-mix(in srgb, var(--accent) 12%, var(--bg-2))}
/* Khe ĐANG mở (bậc cuối) tô nhấn: đó là ô người đọc sắp đụng tới. */
.nvpick.on .nvsel{color:var(--ink);border-color:var(--accent);
  background:color-mix(in srgb, var(--accent) 12%, var(--bg-2))}
.nvdims .xlbl{font-family:var(--mono);font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;
  color:var(--ink-3)}
.nvdims .xbtn{font-size:12.5px;padding:6px 9px;min-height:34px}
.nvdims .xbtn:disabled .why{max-width:13em;white-space:normal}
/* Chú giải bản ĐẦY ĐỦ ở tab hai — cùng nội dung, viết thành câu, không bị bó trong 70% bề ngang. */
.xkeyfull{display:grid;gap:var(--sp-xs);margin-top:var(--sp-sm);padding:0;list-style:none;
  color:var(--ink-2);font-size:13px;max-width:52em}
/* Dải đọc dưới sân: chỗ đang đứng (một dòng) rồi câu của cả lớp (một dòng). Hai dòng này là toàn
   bộ phần chữ thường trực của trang. */
/* ĐỔ DỌC, không dàn ngang. Bản dàn ngang nhồi nhãn · số · Δ · chip · câu vào một dòng dài, mắt
   phải quét ngang qua bốn loại chữ khác nhau mới đọc xong một ý — Leader MKT: "vẫn rất khó đọc". */
.nvread{display:block;position:relative;margin-top:var(--sp-md);padding:var(--sp-md) 0;
  border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);max-width:46em}
.nvread>*{display:block}
.nvread .xname{font-family:var(--mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;
  color:var(--ink-3)}
.nvread .xval{font-family:var(--mono);font-size:clamp(19px,2vw,25px);font-weight:600;
  line-height:1.1;color:var(--ink)}
.nvread .xd{font-family:var(--mono);font-size:13px;color:var(--ink-2);margin-top:3px}
.nvread .xchips{display:flex;flex-wrap:wrap;gap:4px;margin-top:var(--sp-sm)}
.nvread .xnote{position:static;max-height:none;opacity:1;border:0;background:none;padding:0;
  margin-top:var(--sp-sm);font-size:12.5px;color:var(--ink-3);line-height:1.5}
.xclass{margin-top:var(--sp-sm);max-width:60em;color:var(--ink-2);font-size:13.5px}
.xclass b{color:var(--ink);font-weight:500}
.xempty{margin-top:var(--sp-sm);color:var(--ink-2);font-size:13.5px}
/* Dòng trạng thái cho trình đọc màn hình: phải NẰM TRONG DOM và đọc được bằng tai, nhưng nó lặp
   lại đúng thứ mắt đã thấy nên không chiếm chỗ trên màn hình. Không dùng `display:none` — thứ đó
   trình đọc màn hình cũng bỏ qua. */
.xsr{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;
  clip-path:inset(50%);white-space:nowrap;border:0}
.xsect{scroll-margin-top:70px;padding-top:var(--sp-lg)}
/* Bảng lớp 1 nay ở FILE RIÊNG (bản đọc được khi tắt JS). Khuôn của nó vẫn khai ở đây vì hai file
   dùng chung một bảng CSS — trang bổ không mang `details` nào có bảng số. */
.xdet{border-top:1px solid var(--hair);margin-top:var(--sp-lg)}
.xdet>summary{cursor:pointer;padding:var(--sp-sm) 0;min-height:40px;font-family:var(--mono);
  font-size:12px;letter-spacing:.04em;text-transform:uppercase;color:var(--ink-2);
  transition:color .18s ease}
.xdet>summary:hover,.xdet[open]>summary{color:var(--ink)}
.xdet .xsub{margin:0 0 var(--sp-sm);font-size:12.5px;color:var(--ink-3);max-width:52em}
@media(max-width:760px){
  /* Ở 390px sân vẫn phải kéo được, chỉ thấp hơn. Node hẹp hẳn xuống 152px là con số ĐO RA chứ
     không chọn cho đẹp: khung sân rộng ~348px, nên muốn thấy CẢ node cha lẫn cột con trong một
     màn thì 2 × 152 + khe 30 = 334 vừa đủ. Để 190px như trước thì cột con luôn bị cắt mất một
     nửa và người dùng điện thoại phải kéo ngang cho từng ô một. */
  /* Ở 390px đầu trang từng ăn 310px (h1 + tab + hai dòng radio + hàng đường-đi + hàng nút phóng +
     hàng Bổ tiếp) — sân chỉ còn 61% màn hình. Cắt những thứ đã có chỗ khác: khoảng ngày của radio
     nằm sẵn trong khối 5 trường ở tab hai, nên bỏ khỏi nhãn radio là gọn được một dòng. */
  .xhead{gap:2px var(--sp-md);padding:6px 0 0}
  .xhead h1{max-width:100%;font-size:15px}
  .xhead .xtabs{margin-left:0;gap:var(--sp-md)}
  .xtab{font-size:13.5px;padding:6px 2px;min-height:34px}
  .xrad .xsep{display:none}
  .xrad{font-size:12.5px;min-height:34px}
  .xtool{gap:4px var(--sp-sm)}
  .xcrumb .xbtn{font-size:11.5px;padding:4px 7px;min-height:30px}
  .nvzoom .xbtn{min-height:30px;padding:4px 8px}
  .nvwrap{height:70vh;min-height:340px}
  /* Ở 390px hai lớp phủ ăn gần hết sân: thanh Bổ tiếp xuống ba dòng, chú giải đè lên node đầu.
     Thanh Bổ tiếp giữ MỘT dòng và cuộn ngang (nó là control, không bỏ được); chú giải thì ẩn —
     bản đầy đủ của nó nằm ở tab "Số liệu & cách đọc", cách đúng một lần chạm. */
  /* TRẦN CHIỀU CAO CỦA THANH ĐIỀU KHIỂN ở khổ điện thoại. Không có trần thì nó cao theo số bậc đã
     bổ (đo thật ở 390×780: 260px khi chưa bổ → 344px ở bậc thứ ba) và ở sân Business còn cộng thêm
     khối `Merge`, nên nó chiếm gần trọn nửa trên của sân và nuốt luôn hàng node gốc. Nó vốn đã
     `overflow:auto` nên phần vượt trần vẫn cuộn tới được, không mất mục nào. */
  .nvrail{max-width:44%;max-height:min(38%, calc(100% - 20px));padding:6px;left:8px;top:8px}
  .nvrail .xbtn{font-size:11px;padding:4px 7px;min-height:28px}
  .nvsel{font-size:11px;max-width:11em;min-height:28px;padding:4px 22px 4px 8px}
  .nvchecks{max-height:7.5em}
  .nvchk{font-size:11px;min-height:22px}
  .nvcount{font-size:9px;padding:1px 4px}
  .nvfinds{margin-top:6px;padding-top:5px}
  .nvdims .xrow{flex-wrap:nowrap}
  .nvdims .xbtn{font-size:11.5px;padding:5px 7px;white-space:nowrap}
  .nvdims .xbtn:disabled .why{max-width:9em}
  .nvnode{width:152px;min-height:96px;padding:8px 10px}
  /* Node của họ "wide" PHẢI được kéo về đúng 152px như mọi node khác ở đây. Luật rộng-hơn của nó
     khai bằng `.xpane[data-nodew="wide"] .nvnode` (độ ưu tiên 0-2-0) nên nó THẮNG dòng ngay trên
     (0-1-0) kể cả trong khối hẹp này — hệ quả đo thật ở 390px: mỗi màn chỉ còn nhét vừa MỘT node.
     Viết lại đúng một cặp bộ chọn CÙNG độ ưu tiên là hết. */
  .xpane[data-nodew="wide"] .nvnode{width:152px}
  /* Ở 390px node chỉ rộng 152px mà phải chứa CẢ số lẫn phần trăm ở cùng cỡ — hạ một nhịp cho cả
     hai (không hạ riêng cái nào, không thì lại hết ngang cấp) và thu khe giữa chúng. */
  .nvnode .xval,.nvnode .xdelta{font-size:16px}
  /* Luật "không co số chính, cho hàng xuống dòng" khai ở khối gốc nên áp luôn cho khổ này; ở đây
     chỉ thu khe. */
  .nvnode .xvalrow{gap:5px}
  .nvnode .xname{font-size:12.5px}
  .nvnode .xd{font-size:12px}
}
@media (prefers-reduced-motion: reduce){
  /* Với người bật giảm chuyển động thì chính động tác bung/thu là phần gây khó — câu hiện
     thường trực, không cần hover. */
  .nvnode{height:auto;min-height:92px}
}
@media print{
  /* Máy in không có kéo–thả: in ra chỉ được đúng khung nhìn hiện tại của sân, nên bản in của SỐ là
     file bảng lớp 1 chứ không phải trang này. Nói thẳng điều đó thay vì in một sân bị cắt. */
  .nvzoom,.nvtip{display:none !important}
  .nvwrap{height:auto;min-height:520px;overflow:visible}
}
"""

CSS = PG.CSS + XCSS

# ------------------------------------------------------------------ JS
# Ba khối dữ liệu nhúng (`uax-data` lát lá · `uax-tpl` mẫu câu · `uax-cfg` bảng chiều/ngưỡng) đều là
# <script type="application/json">, tức DỮ LIỆU chứ không phải nội dung trang — `visual_lint` cắt bỏ
# chúng trước khi soi nên gói lá không làm sai phép đếm mã màu / họ font / độ dài đoạn văn.
JS = r"""
(function(){
  var root=document.documentElement;
  /* "JS đang chạy" phải đánh dấu NGAY câu đầu: luật ẩn của hiệu ứng hiện dần là `html.js .reveal`,
     nếu không có class này thì tắt JS trang vẫn đọc được, còn bật JS mà câu này chạy muộn thì
     người đọc thấy một khoảng trắng. */
  root.classList.add('js');
/* @themebtn:start — bản artifact CẮT nguyên khối này (xem explore.to_artifact). Cắt bằng MỐC chứ
   không bằng cách khớp nguyên văn cả khối: sửa một dòng bên trong là phép khớp trượt IM LẶNG, nút
   bị bỏ mà mã gọi nút vẫn còn, `btn` là null, và mọi đoạn JS phía sau chết theo. */
  var btn=document.getElementById('tt');
  if(btn){
    /* Nhãn nút nói CHẾ ĐỘ SẮP SANG, không phải chế độ đang ở: đang nền tối thì nút mời sang
       "Light Mode". Nhãn chrome để tiếng Anh (Leader MKT chốt 25/08/2026). */
    var label=function(){btn.textContent = root.dataset.theme==='dark' ? 'Light Mode' : 'Dark Mode';};
    try{var s=localStorage.getItem('ua-portfolio-theme'); if(s) root.dataset.theme=s;}catch(e){}
    label();
    btn.addEventListener('click',function(){
      root.dataset.theme = root.dataset.theme==='dark' ? 'light' : 'dark';
      try{localStorage.setItem('ua-portfolio-theme',root.dataset.theme);}catch(e){}
      label();
    });
  }
/* @themebtn:end */
  function J(id){var n=document.getElementById(id); return n ? JSON.parse(n.textContent) : null;}

  /* ---------------------------------------------------------------- chữ và số kiểu Việt
     Dịch từ `common.vn` / `pct` / `signed`: số âm của `vn` dùng gạch nối ASCII, còn `signed` dùng
     dấu trừ thật (U+2212) — giữ đúng như bên Python để hai trang in ra CÙNG một chuỗi.
     Bảy hàm dưới đây ĐỨNG NGOÀI `mountStage` vì chúng thuần tuý: hai sân dùng chung MỘT bản in số
     thì không có đường nào để hai sân in cùng một con số ra hai chuỗi khác nhau. */
  function vn(x,dec){
    if(x===null||x===undefined) return '—';
    if(typeof x!=='number'||!isFinite(x)) return '—';
    dec = dec||0;
    var s=Math.abs(x).toFixed(dec), neg=x<0, p=s.split('.');
    var ip=p[0].replace(/\B(?=(\d{3})+(?!\d))/g,'.');
    return (neg?'-':'')+ip+(p[1]?','+p[1]:'');
  }
  function pct(x,dec){ return (x===null||x===undefined)?'—':vn(x,dec===undefined?1:dec)+'%'; }
  function signed(x,dec,unit){
    if(x===null||x===undefined) return '—';
    return (x>=0?'+':'−')+vn(Math.abs(x),dec===undefined?1:dec)+(unit===undefined?'%':unit);
  }
  function moneyTr(v){ return (v===null||v===undefined)?'—':vn(v/1e6,1); }
  function esc(s){ return String(s).replace(/[&<>"]/g,function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function has(o,k){ return Object.prototype.hasOwnProperty.call(o,k); }
  function fill(tpl,vals){
    return String(tpl).replace(/\{(\w+)\}/g,function(m,k){
      return has(vals,k) ? String(vals[k]) : m; });
  }
  function fillHtml(tpl,vals){
    return String(tpl).replace(/\{(\w+)\}/g,function(m,k){
      return has(vals,k) ? esc(vals[k]) : m; });
  }
  function el(tag,cls,text){
    var e=document.createElement(tag);
    if(cls) e.className=cls;
    if(text!==undefined && text!==null) e.textContent=text;
    return e;
  }
  function shallow(o){
    var out={};
    for(var k in o) if(has(o,k)) out[k]=o[k];
    return out;
  }

  /* ================================================================ MỘT SÂN NODE
     `mountStage(ns, tab, NAV)` dựng TRỌN một sân: gói lá riêng (`#<ns>-data`), bảng khai riêng
     (`#<ns>-cfg`), mẫu câu riêng (`#<ns>-tpl`), và MỌI móc DOM mang tiền tố `<ns>-`.

     VÌ SAO BỌC THÀNH HÀM CHỨ KHÔNG DÙNG CHUNG MỘT SÂN ĐỔI BỘ CHỈ SỐ: cổng (2) gọi
     `__UAX.aggAll` làm oracle, và một sân dùng chung nghĩa là kết quả `aggAll` PHỤ THUỘC TAB NÀO
     ĐANG MỞ — tức oracle phụ thuộc việc ai vừa bấm gì. Bọc hàm thì mọi biến cấp module (`VIEW`,
     `FITTED`, `DEPTH`, `WORLD`, `OFF`, `STATE`, `DRAG`, `PINCH`…) TỰ ĐỘNG thành biến của từng
     sân chứ không gán đè lên nhau — đúng lớp lỗi `data.channel_spend` đã trả giá (chi ASA in
     2.370,5 USD thay vì 27.179,5).

     SÂN KHỞI SINH TRONG PANE `hidden` VẪN GẮN DOM VÀ ĐĂNG KÝ SỰ KIỆN NGAY, nhưng KHÔNG ĐƯỢC VẼ:
     `layout()` đo `offsetHeight` và trong pane ẩn nó trả 0, `WORLD` teo về 16px và sân ra trống
     trơn (đúng lỗi đã trả giá ở 390px ngày 25/08/2026). Nên `render()` đầu tiên hoãn tới `show()`,
     và mọi lượt `go()` lúc sân đang ẩn chỉ ghi trạng thái rồi đánh dấu `DIRTY`. */
  /* `pack` = GÓI LÁ sân đọc; `ns` = tiền tố id của RIÊNG sân. Hai sân cùng vũ trụ số dùng chung
     một gói (`uab-data`, 137.255 B) nhưng KHÁC bảng khai và mẫu câu — nên gói tra theo `pack`, còn
     `tpl`/`cfg`/mọi phần tử DOM tra theo `ns`. Trang chỉ phát một gói mỗi `pack`; đọc gói theo `ns`
     ở đây là sân thứ hai tìm `#uab2-data` không có rồi tự tắt, im lặng, ngay lúc nạp trang. */
  function mountStage(ns,tab,NAV,pack){
    var DATA=J((pack||ns)+'-data'), TPL=J(ns+'-tpl'), CFG=J(ns+'-cfg');
    if(!DATA||!TPL||!CFG) return null;
    var elWrap=document.getElementById(ns+'-canvas');
    if(!elWrap) return null;
    var META=DATA.meta, FIELDS=META.fields, RP=META.ratio_pairs, OT=['pop','yoy'];
    /* BẢNG KHAI SỐ DẪN XUẤT đi theo gói (`meta.derived`): mỗi mục `[tên, tử, mẫu, kiểu]`, kiểu
       `pct` nhân 100. Trước 26/08/2026 bốn số của tab UA là bốn lời gọi gõ cứng ở đây; tab
       Business có bộ khác hẳn (`Me/Re`, `Me/Re đủ`) nên gõ cứng lần thứ hai là dựng luật thứ hai.
       `KIND` còn quyết định ĐƠN VỊ CỦA CHÊNH LỆCH: chênh của một TỈ TRỌNG đọc bằng ĐIỂM, chênh
       của một MỨC GIÁ đọc bằng phần trăm tương đối. */
    var DERIV=META.derived||[], OVERF=META.over_flags||{}, KIND={}, PAIRA={}, PAIRB={};
    DERIV.forEach(function(x){ KIND[x[0]]=x[3]; PAIRA[x[0]]=x[1]; PAIRB[x[0]]=x[2]; });
    var CUT=CFG.cut_dims, DIMS=CFG.dims, ROOTS=CFG.roots, TH=CFG.thresh, L=CFG.labels;
    /* HƯỚNG "XẤU" ĐỌC TỪ BẢNG KHAI, không so chuỗi `field === 'spend'`. Đây là bảng THÀNH VIÊN
       (có tên trong bảng = tăng là xấu), KHÔNG phải bảng tra `{trường: true/false}` — bảng tra
       thiếu một khoá thì trả `undefined`, và `undefined` rơi vào nhánh "giảm là xấu" tức tô ĐỎ
       đúng cái nhánh đang tiết kiệm được tiền. */
    var BADUP=CFG.bad_up||[], MONEY=CFG.money||[], UNITS=CFG.units||{};
    /* NODE NÀO ĐỌC MÀU TỪ DÒNG TỈ SỐ thay vì từ mức đổi của chính nó — cũng là BẢNG THÀNH VIÊN,
       cũng khai một chỗ bên Python (`explore_blocks.COST_FIELDS`, sinh ra từ `BAD_WHEN_UP`).
       `SEVNA` là câu nói ra khi dòng tỉ số ấy không đo được: node tô trung tính, và chữ đứng ngay
       trên mặt node chứ không nấp trong `title=`. */
    var COSTF=CFG.cost_fields||[], SEVNA=CFG.sev_na||'';
    var LINES=CFG.node_lines||[], DLBL=CFG.derived_label||{}, BLOCKF=CFG.block_full||{};
    /* DÒNG CHỈ IN Ở KHỐI ĐỌC, không lên mặt node — sân Business khai `mere_full` ở đây từ
       28/08/2026. Mặt node còn MỘT cặp tái lập được; dòng cộng thô vẫn phải có một chỗ chính thức
       trên trang, vì nó là con số duy nhất nói ra phần chi không gắn được vào lát có doanh thu
       (2.658,5 tr so 1.925,6 tr, kỳ 2026-07). Bản Python `_read_names` nối hai danh sách y hệt. */
    var READL=CFG.read_lines||[];
    /* Dòng CỘNG THÔ: nhãn đã mang sẵn hậu tố "(cộng thô)" từ `derived_label`, còn bảng này nói
       dòng nào phải in kèm ĐỘ PHỦ của dòng ghép nào. Hai thứ tách nhau vì nhãn đi khắp trang
       (mặt node, dải đọc, bảng lớp 1) còn phần độ phủ chỉ có chỗ trên mặt node. */
    var RAWS=CFG.raw_sum||{}, RAWCOV=CFG.raw_cover||'';
    /* ĐƠN VỊ CHÊNH CỦA MỘT TỈ TRỌNG, khai theo sân (`explore_blocks.PCT_DELTA_*`). Đọc từ bảng
       khai chứ không gõ mã sân: `mountStage` là MỘT hàm cho cả ba sân. */
    var PCTD=CFG.pct_delta||'point';
    var CHIPS=CFG.chips||{}, OVER_AT=CFG.chip_over_at, MDIMS=CFG.metric_dims||{};
    var FCHIPS=CFG.field_chips||{};
    /* DẢI CHIP ĐƯỢC PHÉP LÊN MẶT NODE, khai theo sân (`explore_blocks.FACE_CHIP_KINDS`). Sân
       Business khai một dải hẹp hơn — chỉ giữ chip CƠ CHẾ, bỏ chip NGƯỠNG. Đọc từ bảng khai chứ
       không gõ một mã sân nào ở đây: `mountStage` là MỘT hàm dùng chung cho cả ba sân, nên một
       nhánh `if(ns==='…')` bên này là một nhánh không bảng khai nào nói ra. Khối đọc `#<ns>-cur`
       KHÔNG lọc theo dải này — nó là nơi ở chính thức của mẫu số (§29). */
    var FACECH=CFG.face_chips||[];
    /* LOẠI CHIỀU THỨ BA — phân rã NHÂN TỬ (`explore_blocks.FACTOR_DIMS`). Khác `metric` ở luật
       cộng: `metric` tách một TỔNG thành các cấu phần CỘNG lại thành nó; `factor` tách một chỉ số
       thành các nhân tử NHÂN với nhau, và thứ cộng khít là MỨC ĐỔI (xem `lmdi` bên dưới).
       `FPARTS` gom mọi nhân tử của mọi chiều loại này để `isFactor()` không phải quét lồng. */
    var FDIMS=CFG.factor_dims||{}, FPARTS=[];
    for(var _fk in FDIMS) if(has(FDIMS,_fk))
      (FDIMS[_fk].parts||[]).forEach(function(f){ if(FPARTS.indexOf(f)<0) FPARTS.push(f); });
    var PERN=CFG.per_name||{}, FLINE=CFG.factor_line||'', FGAP=CFG.factor_gap||{};
    var MRL=CFG.mr_lines||{};
    /* LOẠI CHIỀU THỨ TƯ — bổ theo một chiều mà TẬP LÁT KHÔNG CÓ, đọc từ MỘT SỔ KHÁC
       (`explore_blocks.BOOK_DIMS`). Phép cộng của nó vẫn là Mix-vs-Rate, và nó gọi ĐÚNG `mrOne`
       mà chiều cắt lát đang dùng — xem `pkgKids`. Cái khác duy nhất là chỗ lấy ô.
       `PKG` là chính sổ đó, đi theo gói (`meta.pkg`): mã sản phẩm → ô `thị trường|nền tảng` →
       gói → sáu số (ba doanh thu, ba số đơn, theo thứ tự `meta.periods`). VẮNG MÃ nghĩa là sản
       phẩm đó KHÔNG CÓ SỔ — khác hẳn "bán được 0 đồng", và trang phải nói ra sự khác nhau đó. */
    var BDIMS=CFG.book_dims||{}, PKG=META.pkg||{}, PKGW=CFG.pkg_why||{};
    /* LOẠI CHIỀU THỨ NĂM — `Prod Usage` (`explore_blocks.USAGE_DIMS`). Bốn loại kia đều bổ MỘT con
       số thành các phần cộng lại được; chiều này KHÔNG bổ gì cả — nó bày ra BỐN TỈ SỐ ĐỘC LẬP của
       chính ô đang đứng, đọc từ một sổ khác (`usage_slices.json`), và bốn con số ấy không cộng lại
       thành nhau, cũng không cộng lại thành con số đang xem.
       Vì vậy nó cũng KHÔNG CÓ `root`: bốn loại kia khoá khi chỉ số đang xem không phải node cha
       của phép tách, còn chiều này mở ở MỌI node tra được một dòng của nguồn (Leader MKT chốt
       13/09/2026 — *"đôi khi xem theo thị trường mà nhìn thấy các chỉ số Prod luôn thì cũng tốt"*).
       Điều kiện mở của nó là DỮ LIỆU, và `usageBox` là chỗ duy nhất đo điều kiện ấy.
       `USG` VẮNG là chuyện thường, không phải lỗi: kỳ nào không phủ trọn một tháng dương lịch thì
       `explore.usage_block` trả `None` và chiều khoá kèm lý do — phần còn lại của trang không đổi
       một byte. Một khoá rỗng vẫn phải có mặt ở `cfg`, cùng lý do đã ghi ở `factor_dims`. */
    var UDIMS=CFG.usage_dims||{}, USG=META.usage||null, UWHY=CFG.usage_why||{};
    /* Bảng tra của BỐN chỉ số, dựng MỘT LẦN lúc mount: `metrics` là dòng nguồn tính sẵn (kèm
       TRỌNG SỐ để gộp nhiều sản phẩm), `derived` là dòng dựng lại từ hai trọng số (`daumau =
       Σw_dau / Σw_mau`). Kiểu (`pct`/`num`) quyết định cách in VÀ đơn vị của chênh lệch — cùng
       luật với `KIND` của số dẫn xuất, không có nhánh riêng cho chỉ số nào. */
    var UMET={}, UDER={};
    if(USG){
      (USG.metrics||[]).forEach(function(m){ UMET[m[0]]=m; });
      (USG.derived||[]).forEach(function(x){ UDER[x[0]]=x; });
    }
    var GROUPS=CFG.merge||[], ROOTHOOK=CFG.root_hook||'root';
    /* PHẠM VI DOANH THU — bảng khai đọc từ `explore_blocks.SCOPES` (mà bảng đó lại đọc từ
       `config/portfolio_metrics.json`). Sân nào không khai thì `SCOPES` rỗng và mọi nhánh phạm vi
       dưới đây tự tắt — không có nhánh `if` nào theo tên sân. */
    var SCOPES=CFG.scopes||[], SCOPE_DEF=CFG.scope_default||'';
    /* Chiều cơ cấu MỞ RA chính trường bị phạm vi thay (`remix` mở ra `re`) — tra từ bảng khai chứ
       không gõ `'remix'`: đây là chỗ duy nhất hai bảng khai gặp nhau. */
    var SCOPE_MIX=(function(){
      var fld=SCOPES.length ? SCOPES[0].field : null;
      if(!fld) return null;
      for(var d in MDIMS) if(has(MDIMS,d) && MDIMS[d].root===fld) return d;
      return null;
    })();
    /* Mẫu câu của node thuộc chiều "đổi chỉ số", khai theo sân: tab UA có hai bản riêng cho Paid
       và Organic (câu của chúng nói tỉ trọng mua và đòn bẩy tự nhiên), tab Business dùng một bản
       chung cho mọi cấu phần (khoá `*`). */
    var PARTNOTE=CFG.part_note||{};
    var BASEF=CFG.base_field||'total';
    var MINB=(META.th&&typeof META.th[CFG.min_base_key]==='number')
               ? META.th[CFG.min_base_key] : CFG.min_base;
    var UNATTR=META.unattr_code||null;
    var NOVAL=[null,null,null];

    /* ---------------------------------------------------------------- số học
       Bản dịch TỪNG DÒNG của `common.paired_sum` / `common._ratio` / `common.d_paired` /
       `explore.coverage` / `explore.ratio_cover`. Ba luật không được phép trôi:
         · tập ghép chỉ cộng khi CẢ HAI kỳ có số — thiếu một đầu thì bỏ cả cặp, không lấy 0 thay;
         · cặp tỉ số đòi ĐỦ CẢ BỐN số (tử và mẫu, hai kỳ), vì cộng riêng từng trường rồi chia đã
           cho ra "tỉ trọng mua 105,6%";
         · `ratio` giữ nhánh dự phòng khi không lát nào đủ cả bốn số — đúng nhánh đó là chỗ
           `Me/Re đủ` sống (tử số trải trên ba khối, mẫu số chỉ có ở khối `cells`).
       BẪY ĐÃ VIẾT ĐÚNG NGAY: `isFinite(null)` trả TRUE trong JS, nên dùng nó để nhận "có số" thì
       mọi lát thiếu trường sẽ được cộng như 0. Chỉ `typeof x === 'number'` mới tương đương
       `isinstance(x, (int, float))` bên Python (và nó loại luôn `boolean`, đúng như `_num`). */
    function NUM(x){ return typeof x === 'number' ? x : null; }
    /* GÓI TAB BUSINESS BỎ HẲN TRƯỜNG RỖNG CẢ BA KỲ (`build_bus._trim`: 250,9 KB → 125,2 KB), nên
       `v[f]` có thể KHÔNG TỒN TẠI. Bên Python `agg` đã đọc `vals.get(f) or _NO_VALUE`; ở đây cũng
       phải vậy, không thì sân Business chết ngay vòng lặp đầu. Gói tab UA đủ bốn trường ở mọi lá
       nên nhánh này không đổi một bit đường số UA. */
    function VF(v,f){ return v[f]||NOVAL; }
    /* GIÁ TRỊ LÁ CỦA MỘT TRƯỜNG, ĐÃ ÁP NHÓM DỰNG LẠI. Trường nào bị một nhóm `extra` thay thì đọc
       bằng cách cộng các mảnh của nhóm NGAY TẠI LÁ; trường khác đọc thẳng.
       VÌ SAO HÀM NÀY TỒN TẠI: vòng `FIELDS` đã biết bỏ trường bị thay (`GSKIP`) rồi dựng lại ở
       vòng `extra`, nhưng vòng CẶP TỈ SỐ thì đọc thẳng `VF(v,a)`/`VF(v,b)` và KHÔNG ai dạy nó về
       nhóm. Với nhóm `transfer` (28/08/2026) lỗ hổng đó không cắn vì mẫu số của `Me/Re` là `re`;
       với phạm vi doanh thu (03/09/2026) thì nó cắn ngay: node `Re` in 7.431,7 tr trong khi
       `Me/Re` vẫn chia cho 6.661,1 tr dựng từ `re` đầy đủ — và KHÔNG phép nào trong 34 phép kêu
       ((26) vẫn khép vì nó chia đúng hai con số đang in, (27) vẫn xanh vì mẫu số vẫn khác mức gộp
       của node). Một accessor, hai vòng. */
    function SVF(v,f,GMAP){
      if(!GMAP || !GMAP[f]) return VF(v,f);
      var ps=GMAP[f], out=[null,null,null];
      for(var t=0;t<3;t++){
        var s=0, got=false;
        for(var q=0;q<ps.length;q++){
          var x=NUM(VF(v,ps[q])[t]);
          if(x!==null){ s+=x; got=true; }
        }
        out[t]=got?s:null;
      }
      return out;
    }

    function agg(filters, wantLang, extra){
      var row={}, S=DATA.slices;
      function add(k,v){ row[k]=(row[k]||0)+v; }
      function bump(k){ row[k]=(row[k]||0)+1; }
      /* NHÓM GỘP TRÙNG TÊN MỘT TRƯỜNG THÌ THAY NÓ, KHÔNG CỘNG THÊM VÀO NÓ.
         Từ 28/08/2026 `transfer` vừa là TRƯỜNG lưu sẵn vừa là mã nhóm gộp (`IAP + Mobile`). Vòng
         `FIELDS` cộng trường trước, rồi vòng `extra` gọi `add()` lần nữa lên CÙNG một khoá — bật ô
         tick lên là con số nhân đôi, và nó nhân đôi im lặng vì cả hai đường đều có thật (kỳ
         2026-07: `Transfer` 7.047.499.204 sẽ đọc ra 14.094.998.408, tức 1,73 lần cả `Re`).
         Bỏ trường ở vòng trên thì ô tick thành đúng cái nó nên là: một CÔNG TẮC ĐỔI ĐƯỜNG ĐỌC —
         tắt thì đọc trường đã lưu, bật thì dựng lại từ hai cấu phần ở tầng lá — và hai đường phải
         ra cùng một con số. Đó là phép kiểm, không phải phép cộng. */
      var GSKIP={}, GMAP={};
      if(extra) for(var gk=0;gk<extra.length;gk++){
        GSKIP[extra[gk].code]=1;
        GMAP[extra[gk].code]=extra[gk].parts;
      }
      for(var i=0;i<S.length;i++){
        var lf=S[i];
        if(wantLang && wantLang!=='ALL' && lf.cat!==wantLang) continue;
        var pass=true;
        for(var dk in filters){
          if(!has(filters,dk)) continue;
          if(lf[dk]!==filters[dk]){ pass=false; break; }
        }
        if(!pass) continue;
        var v=lf.v;
        bump('n_ok');
        for(var fi=0;fi<FIELDS.length;fi++){
          var f=FIELDS[fi];
          if(GSKIP[f]) continue;   /* nhóm gộp cùng tên dựng lại trường này ở vòng `extra` */
          var cur=NUM(VF(v,f)[0]);
          if(cur!==null){ add(f+'_cur',cur); bump(f+'_n'); }
          for(var oi=0;oi<2;oi++){
            var other=OT[oi], base=NUM(VF(v,f)[oi+1]);
            if(base!==null) add(f+'_'+other,base);
            if(cur!==null && base!==null){
              add(f+'_cur_vs_'+other,cur);
              add(f+'_'+other+'_paired',base);
              bump(f+'_pair_'+other);
            }
          }
        }
        for(var pi=0;pi<RP.length;pi++){
          var a=RP[pi][0], b=RP[pi][1], pre='r_'+a+'_'+b+'_';
          var VA=SVF(v,a,GMAP), VB=SVF(v,b,GMAP);
          var ca=NUM(VA[0]), cb=NUM(VB[0]);
          if(ca!==null && cb!==null){ add(pre+'cur_a',ca); add(pre+'cur_b',cb); bump(pre+'n_cur'); }
          for(var oj=0;oj<2;oj++){
            var o2=OT[oj], oa=NUM(VA[oj+1]), ob=NUM(VB[oj+1]);
            if(ca===null||cb===null||oa===null||ob===null) continue;
            add(pre+o2+'_a',oa); add(pre+o2+'_b',ob); bump(pre+'n_'+o2);
          }
        }
        /* TRƯỜNG GỘP NGUỒN — cộng Ở TẦNG LÁ, không cộng hai tổng đã có. Cộng hai tổng thì số lát
           ghép của trường gộp không tính lại được: một lát có IAP mà thiếu Mobile vẫn phải đếm là
           MỘT lát ghép của `Transfer`, không phải hai.
           `extra` chỉ được truyền khi ĐANG DỰNG NODE (`kidsOf`); gọi `agg` không tham số thứ ba
           thì hàng ra không thêm MỘT khoá nào — nhờ vậy `aggAll` (oracle của cổng) độc lập hoàn
           toàn với ô tick trên sidebar. */
        if(extra) for(var gi=0;gi<extra.length;gi++){
          var g=extra[gi], ps=g.parts, kc=g.code, sum=0, got=false, pj;
          for(pj=0;pj<ps.length;pj++){
            var x=NUM(VF(v,ps[pj])[0]);
            if(x!==null){ sum+=x; got=true; }
          }
          if(got){ add(kc+'_cur',sum); bump(kc+'_n'); }
          for(var ok=0;ok<2;ok++){
            var s2=0, got2=false;
            for(pj=0;pj<ps.length;pj++){
              var y=NUM(VF(v,ps[pj])[ok+1]);
              if(y!==null){ s2+=y; got2=true; }
            }
            if(got2) add(kc+'_'+OT[ok],s2);
            if(got && got2){
              add(kc+'_cur_vs_'+OT[ok],sum);
              add(kc+'_'+OT[ok]+'_paired',s2);
              bump(kc+'_pair_'+OT[ok]);
            }
          }
        }
      }
      return row;
    }

    /* HAI CON SỐ mà phép chia THẬT SỰ ĐÃ DÙNG — dịch từ `explore.ratio_parts`, và là bản DUY NHẤT
       biết nhánh nào được chọn: `ratio()` chia chính hai con số này thay vì rẽ nhánh lần thứ hai.
       Phải phơi ra vì con số in trên mặt node KHÔNG phải mẫu số của phép chia: `ratio()` chỉ cộng
       lát có đủ cả tử lẫn mẫu, nên ở node `Thị trường khác` mẫu số thật 275,2 tr chỉ bằng 34% con
       số `Re` 803,1 tr in trên chính node đó — bấm máy tính ra một con số lệch gần BA LẦN. */
    function ratioParts(row,a,b,p){
      var pre='r_'+a+'_'+b+'_', num, den;
      if(row[pre+'n_'+p]){ num=row[pre+p+'_a']; den=row[pre+p+'_b']; }
      else { num=row[a+'_'+p]; den=row[b+'_'+p]; }        /* nhánh dự phòng: cộng thô từng trường */
      if(!den || num===undefined || num===null) return null;
      return [num,den];
    }
    function ratio(row,a,b,p){
      var q=ratioParts(row,a,b,p);
      return q===null ? null : q[0]/q[1];
    }
    /* ĐỘ PHỦ CỦA MẪU SỐ — phần mẫu số THẬT SỰ ghép được, trên toàn bộ mẫu số của ô. Dịch từ
       `explore.ratio_cover`. Bắt buộc chứ không phải trang trí: `ratio()` chỉ cộng lát có ĐỦ cả
       tử lẫn mẫu, nên tỉ số in trên node đo trên một MẪU SỐ NHỎ HƠN con số cũng in trên chính
       node đó. Đo kỳ 2026-07: `Σme/Σre` ra 23,75% còn trên tập ghép ra 28,91% — lệch hơn 5 điểm,
       và cả hai con số đều có thật nên mắt không bắt được. */
    function ratioCover(row,a,b,p){
      var den=row[b+'_'+p], got=row['r_'+a+'_'+b+'_'+p+'_b'];
      if(!den || got===undefined || got===null) return null;
      return got/den*100;
    }
    /* Giá trị của MỘT số dẫn xuất, tra bảng khai — không viết một hàm riêng cho từng chỉ số. */
    function dval(row,name,p){
      var a=PAIRA[name];
      if(a===undefined) return null;
      var r=ratio(row,a,PAIRB[name],p);
      return r===null ? null : (KIND[name]==='pct' ? r*100 : r);
    }
    /* Độ phủ mẫu số của một số dẫn xuất — CHỈ CÓ KHI cặp tử/mẫu của nó nằm trong `ratio_pairs`,
       tức chỉ có với những dòng THẬT SỰ ghép theo lát. Trả `null` cho dòng cộng thô, và `null` ở
       đây là câu trả lời ĐÚNG: `Σ tử / Σ mẫu` của cả ô không có khái niệm "mẫu số ghép được bao
       nhiêu phần" — mẫu số của nó là toàn bộ mẫu số.
       ĐỌC KỸ TRƯỚC KHI SỬA (chú thích cũ ở đây đã sai và nó là chỗ người sửa tiếp đọc đầu tiên):
       `Me/Re đủ` vắng `ratio_pairs` là HỢP ĐỒNG, không phải thiếu sót — xem `explore.BUS_RATIO_PAIRS`.
       Nó không bị cổng độ phủ chặn (không có độ phủ để chặn), mà bị chặn ở bậc nền tảng bằng một
       luật khác (`BLOCKF`), và bù lại bằng hai thứ: nhãn nói rõ "cộng thô" (`RAWS[...].suffix`) và
       độ phủ của dòng GHÉP đứng trên in kèm ngay trên dòng đó (`RAWS[...].cover_of`). */
    function dcov(row,name,p){
      var a=PAIRA[name];
      if(a===undefined) return null;
      for(var i=0;i<RP.length;i++)
        if(RP[i][0]===a && RP[i][1]===PAIRB[name]) return ratioCover(row,a,PAIRB[name],p);
      return null;
    }
    /* Cờ "vượt ngưỡng" đọc từ `meta.over_flags` — tab UA khai `mix: 100.5` (tỉ trọng mua vượt
       100% là DẤU HIỆU HAI PHÉP ĐO: cửa hàng đếm theo thiết bị, kênh tự báo đếm theo lượt gán),
       tab Business khai RỖNG vì Me/Re vượt 100% là SỐ THẬT của kỳ. */
    function overFlag(row,p){
      for(var i=0;i<DERIV.length;i++){
        var nm=DERIV[i][0], lim=OVERF[nm];
        if(lim===undefined||lim===null) continue;
        var v=dval(row,nm,p);
        if(v!==null && v>lim) return true;
      }
      return false;
    }
    function deltaPct(cur,base){
      if(cur===undefined||cur===null||base===undefined||base===null||base===0) return null;
      return (cur-base)/base*100;
    }
    function dPaired(row,f,other){
      if(!(row[f+'_pair_'+other])) return null;
      return deltaPct(row[f+'_cur_vs_'+other], row[f+'_'+other+'_paired']);
    }
    /* Độ phủ — KHÔNG phải số lát — là thứ làm `%` nói dối: ở tầng sản phẩm mọi ô đều có n<5 nên
       ngưỡng theo n sẽ xoá sạch cả tầng, còn "iOS +317% cùng kỳ" sinh ra vì kỳ đối chiếu chỉ ghép
       được 5/24 lát. */
    function cover(row,f,other){
      var tot=row[f+'_cur'];
      if(!tot) return null;
      return (row[f+'_cur_vs_'+other]||0)/tot*100;
    }
    function dAbs(row,f,other){
      var a=row[f+'_cur_vs_'+other], b=row[f+'_'+other+'_paired'];
      if(a===undefined||a===null||b===undefined||b===null) return null;
      return a-b;
    }
    function derive(row,extra){
      var out={n_ok:Math.round(row.n_ok||0)}, ps=['cur','pop','yoy'], i, p, di;
      for(i=0;i<ps.length;i++){
        p=ps[i];
        for(di=0;di<DERIV.length;di++){
          var dn=DERIV[di][0];
          out[dn+'_'+p]=dval(row,dn,p);
          /* HAI MỨC CỦA PHÉP CHIA đi kèm chính tỉ số, cùng một khoá cho cả hai tầng
             (`explore.derive` sinh y hệt) — mặt node in đủ ba con số nên `tử ÷ mẫu = tỉ số in`. */
          var qp=ratioParts(row,DERIV[di][1],DERIV[di][2],p);
          out[dn+'_'+p+'_a']=qp===null?null:qp[0];
          out[dn+'_'+p+'_b']=qp===null?null:qp[1];
        }
        out['over_'+p]=overFlag(row,p);
      }
      var xf=FIELDS.concat(extra||[]);
      for(var oi=0;oi<2;oi++){
        var o=OT[oi];
        for(var fi=0;fi<xf.length;fi++){
          var f=xf[fi];
          out['d_'+f+'_'+o]=dPaired(row,f,o);
          out['n_'+f+'_'+o]=Math.round(row[f+'_pair_'+o]||0);
          out['cover_'+f+'_'+o]=cover(row,f,o);
        }
        for(var pi=0;pi<RP.length;pi++)
          out['n_r_'+RP[pi][0]+'_'+RP[pi][1]+'_'+o]=
            Math.round(row['r_'+RP[pi][0]+'_'+RP[pi][1]+'_n_'+o]||0);
      }
      for(var qi=0;qi<RP.length;qi++) for(i=0;i<ps.length;i++)
        out['cov_r_'+RP[qi][0]+'_'+RP[qi][1]+'_'+ps[i]]=
          ratioCover(row,RP[qi][0],RP[qi][1],ps[i]);
      return out;
    }

    /* Không gian ô để cổng đối soát — dựng lại ĐÚNG thứ tự của `explore.combos`:
       itertools.combinations (chỉ số tăng dần) rồi itertools.product (chiều cuối chạy nhanh nhất),
       và cả `null` lẫn `'ALL'` cho bộ chọn nhóm vì `paired_sum` xử hai giá trị đó bằng hai nhánh. */
    function combos(depth){
      depth = depth || 2;
      var vals={}, i;
      for(i=0;i<CUT.length;i++)
        vals[CUT[i]]=(META[CFG.meta_of[CUT[i]]]||[]).map(function(r){return r.code;});
      var langs=[null,'ALL'].concat((META.cats||[]).map(function(r){return r.code;}));
      var filters=[{}];
      var kmax=Math.min(depth,CUT.length);
      for(var k=1;k<=kmax;k++){
        combi(CUT,k).forEach(function(dims){
          product(dims.map(function(d){return vals[d];})).forEach(function(pick){
            var f={};
            for(var j=0;j<dims.length;j++) f[dims[j]]=pick[j];
            filters.push(f);
          });
        });
      }
      var out=[];
      filters.forEach(function(f){ langs.forEach(function(lg){ out.push([f,lg]); }); });
      return out;
    }
    function combi(arr,k){
      var out=[];
      (function walk(start,cur){
        if(cur.length===k){ out.push(cur.slice()); return; }
        for(var i=start;i<arr.length;i++){ cur.push(arr[i]); walk(i+1,cur); cur.pop(); }
      })(0,[]);
      return out;
    }
    function product(lists){
      var out=[[]];
      for(var i=0;i<lists.length;i++){
        var nxt=[];
        for(var a=0;a<out.length;a++) for(var b=0;b<lists[i].length;b++)
          nxt.push(out[a].concat([lists[i][b]]));
        out=nxt;
      }
      return out;
    }

    /* ---------------------------------------------------------------- đơn vị và hướng đọc
       Ba bảng khai thay ba chỗ từng gõ `field === 'spend'`. Chúng trả lời ba câu hỏi KHÁC NHAU,
       nên không gộp làm một: `orders` không phải tiền nhưng tăng là tốt; `me` là tiền và tăng là
       xấu; `spend` là tiền, tăng là xấu, và in theo triệu. */
    function isMoney(f){ return MONEY.indexOf(f)>=0; }
    function badUp(f){ return BADUP.indexOf(f)>=0; }
    function unitOf(f){ return isMoney(f) ? 'VND' : (UNITS[f]||UNITS['*']||'user'); }
    /* "CHƯA ĐO ĐƯỢC" IN RA `—`, KHÔNG IN `— tr`. Đơn vị dán vào một dấu gạch đọc thành một con số
       bị cắt mất phần đầu — thấy ngay ở bậc nền tảng của tab Business, nơi `Web` và `NA` không có
       đồng chi phí nào. Tab UA không lộ ra vì `spend` có ở mọi lát của mọi kỳ. */
    function fmtVal(f,x){
      if(x===null||x===undefined) return '—';
      return isMoney(f) ? moneyTr(x)+' tr' : vn(x,0);
    }
    function fmtAbs(f,x){
      if(x===null||x===undefined) return '—';
      return isMoney(f) ? signed(x/1e6,1,' tr VND') : signed(x,0,' '+unitOf(f));
    }

    /* ---------------------------------------------------------------- chỉ số TRƯỜNG vs chỉ số TỈ SỐ
       Từ 27/08/2026 chỉ số đang xem có thể là một TỈ SỐ (`%CR_Tổng`, `ARPU` — hai trong ba nhân tử
       của `Re`). Tỉ số KHÔNG có khoá `<tên>_cur` trong hàng gộp: nó phải chia lại ở mọi tầng (§32).
       Bốn hàm dưới đây là chỗ DUY NHẤT biết sự khác nhau đó — mọi nơi khác gọi chúng, không tự hỏi
       "chỉ số này là gì". Nhận diện đọc từ BẢNG KHAI (`meta.derived` có cặp tử/mẫu của nó không),
       không so tên chỉ số: thêm một nhân tử là thêm một dòng bảng, không phải một nhánh `if`. */
    function isRatio(f){ return PAIRA[f]!==undefined; }
    function isFactor(f){ return FPARTS.indexOf(f)>=0; }
    function mval(row,f,p){
      if(isRatio(f)) return dval(row,f,p);
      var v=row[f+'_'+p];
      return (v===undefined) ? null : v;
    }
    /* MỘT MỨC in ra chữ. Tỉ trọng lấy 4 chữ số lẻ vì `%CR_Tổng` của cả danh mục là 1,2978% — làm
       tròn về 1,3% thì đồng nhất thức `User × CR × ARPU = Re` không còn kiểm được bằng mắt trên
       chính con số trang in ra. */
    function flvl(f,v){
      if(v===null||v===undefined) return '—';
      if(!isRatio(f)) return fmtVal(f,v);
      return KIND[f]==='pct' ? pct(v,4) : vn(v,0);
    }
    function mtxt(row,f){ return flvl(f,mval(row,f,'cur')); }
    /* CON SỐ CHÍNH TRÊN MẶT MỘT NODE GỐC — và khi chỉ số là một MỨC GIÁ nó phải in KÈM ĐƠN VỊ.
       Đo kỳ 2026-07 trên sân có hai điểm đầu `Số đơn` và `ARPPU`: `534.063` đứng ngay cạnh
       `13.824` trên cùng một hàng, hai con số đọc lên như cùng một phép đếm — đúng lớp lỗi §36
       (một trang bổ số in hai đại lượng khác thứ nguyên mà không nói ra). Đơn vị đọc từ bảng khai
       (`units`), không gõ chuỗi ở đây: sân nào có mức giá thì sân đó khai đơn vị của nó.
       Tỉ trọng KHÔNG cần vế này — dấu `%` đã là đơn vị của nó.
       Bản Python `_root_txt` in ra ĐÚNG chuỗi này (phép (29) so từng ký tự). */
    function rootTxt(f,row){
      if(!isRatio(f)) return fmtVal(f,row[f+'_cur']);
      var v=mval(row,f,'cur');
      if(v===null||v===undefined) return '—';
      return (KIND[f]==='pct') ? pct(v,4) : (vn(v,0)+' '+unitOf(f));
    }
    /* MỨC ĐỔI TUYỆT ĐỐI của chỉ số đang xem. Với một tỉ số CỘNG THÔ CẤP NODE thì "mức đổi trên tập
       ghép" không tồn tại — mẫu số của nó là toàn bộ lát của ô — nên phép trừ thẳng hai mức là phép
       đúng, và đó cũng chính là vế trái của phép kiểm Mix-vs-Rate. */
    function mdelta(row,f,other){
      if(!isRatio(f)) return dAbs(row,f,other);
      var a=mval(row,f,'cur'), b=mval(row,f,other);
      return (a===null||b===null) ? null : (a-b);
    }
    /* Chênh của một MỨC GIÁ đọc bằng đơn vị tiền; chênh của một TỈ TRỌNG đọc theo LỜI KHAI CỦA SÂN
       (`pct_delta`) — điểm hay % tương đối. Cùng luật với `ratioLine`, không có nhánh riêng cho chỉ
       số nào và không có tên sân nào ở đây.

       `ref` LÀ MỨC CỦA CHÍNH TỈ SỐ ẤY Ở KỲ ĐỐI CHIẾU, và nó là thứ phân biệt hai đại lượng mà hàm
       này in ra:
         · chỗ gọi CÓ truyền `ref` → `d` là chênh của một MỨC, chia được;
         · chỗ gọi KHÔNG truyền   → `d` là ĐÓNG GÓP vào Δ (hai dòng `Cơ cấu`/`Đơn giá`, ô
           Mix-vs-Rate). Đóng góp không có mẫu số của riêng nó; chia nó cho mức của node cha là đổi
           hẳn đại lượng chứ không đổi đơn vị, nên nó Ở LẠI ĐIỂM và điều đó là chủ ý.
       Ba ca rơi về điểm (thiếu `ref` · `ref = 0` · `ref < 0`) khai ở `explore_blocks.PCT_DELTA_REL`. */
    function mdtxt(f,d,ref){
      if(d===null||d===undefined) return '—';
      if(!isRatio(f)) return fmtAbs(f,d);
      if(KIND[f]!=='pct') return signed(d,0,' VND');
      if(PCTD!=='rel' || ref===null || ref===undefined || !(ref>0))
        return signed(d,2,CFG.point_unit);
      return signed(d/ref*100);
    }

    /* ĐỘ DÀY DÂY NỐI mã hoá "ô con chiếm bao nhiêu phần của ô cha", nên trọng số phải là một thứ
       CỘNG ĐƯỢC. Với một TỈ SỐ thì bản thân nó không cộng được — thứ cộng được là MẪU SỐ của nó
       (`User Tổng` cho `%CR_Tổng`, `Số đơn` cho `ARPU`), và mẫu số cũng đúng là tỉ trọng `s` mà
       phần MIX đang đo. Với node NHÂN TỬ thì trọng số là độ lớn phần đóng góp. */
    function wval(row,f){
      return Math.abs((isRatio(f) ? row[PAIRB[f]+'_cur'] : row[f+'_cur']) || 0);
    }
    function nodeWeight(item){
      /* Node của chiều SỔ mang trọng số RIÊNG (`w` = mẫu số của chính gói, tức số đơn bán được).
         Không có nó thì mọi gói cùng đọc `wval(item.row, …)` — mà `row` của chúng là CÙNG một
         hàng gộp của ô cha, nên tám gói ra tám sợi dây dày y hệt nhau và độ dày thôi mã hoá gì.
         Đây đúng là đại lượng mà phần MIX đang đo (tỉ trọng `s`), y như chiều cắt lát dùng mẫu số
         của từng ô. */
      if(item.w!==undefined && item.w!==null) return Math.abs(item.w);
      return item.factor ? Math.abs(item.d||0) : wval(item.row,item.field);
    }

    /* ---------------------------------------------------------------- phân rã NHÂN TỬ (LMDI)
       Bản dịch TỪNG DÒNG của `explore.lmdi`. Phép phân rã CHÍNH XÁC của MỨC THAY ĐỔI: với
       `L(a,b) = (a−b)/ln(a/b)` thì `Σᵢ L(Re₁,Re₀)·ln(fᵢ₁/fᵢ₀) = Re₁ − Re₀`, không phần dư — nên
       luật gốc của sân (*Σ node con = node cha*) GIỮ NGUYÊN, chỉ khác là node cha ở đây là ΔRe.
       HAI LỐI TẮT BỊ CẤM, cả hai đều cho một tổng vẫn khít mà số thì sai: quy nhân tử hụt về 0
       ("không đổi" ≠ "không đo được"), và lặng lẽ bỏ nó khỏi phép nhân (hai nhân tử còn lại nuốt
       trọn phần của nó). Vì lối tắt thứ hai vô hình với mọi phép cộng, hụt một nhân tử là hụt CẢ
       CỤM — không có bản "phân rã một phần". */
    function logMean(a,b){ return a===b ? a : (a-b)/Math.log(a/b); }
    function fInputs(f){ return isRatio(f) ? [PAIRA[f],PAIRB[f]] : [f]; }
    function fGap(row,f,p){
      var ins=fInputs(f);
      for(var i=0;i<ins.length;i++){
        var v=row[ins[i]+'_'+p];
        if(v===undefined||v===null) return {f:ins[i], p:p, k:'none'};
        if(!(v>0)) return {f:ins[i], p:p, k:'zero'};
      }
      return null;
    }
    /* Lý do in ra là địa chỉ của một TRƯỜNG + một KỲ ("Số đơn kỳ PoP bằng 0"), không phải tên nhân
       tử: "%CR_Tổng chưa đo được" không nói được phải đi tra ở đâu. */
    function gapText(g){
      return g ? fill(FGAP[g.k]||'', {L:mlabel(g.f), p:PERN[g.p]||g.p}) : '';
    }
    function lmdi(row,other,fd){
      var root=fd.root, parts=fd.parts||[];
      var r1=row[root+'_cur'], r0=row[root+'_'+other];
      var rg=fGap(row,root,'cur')||fGap(row,root,other);
      var d=(r1===undefined||r1===null||r0===undefined||r0===null)?null:(r1-r0);
      var lw=rg?null:logMean(r1,r0), ok=true, out=[];
      parts.forEach(function(f){
        var g=rg||fGap(row,f,'cur')||fGap(row,f,other);
        var v1=mval(row,f,'cur'), v0=mval(row,f,other), c=null;
        if(!g && v1!==null && v0!==null && v1>0 && v0>0) c=lw*Math.log(v1/v0);
        else if(!g) g={f:f, p:((v1!==null&&v1>0)?other:'cur'), k:'zero'};
        if(c===null) ok=false;
        out.push({f:f, cur:v1, base:v0, contrib:c, gap:g});
      });
      /* CẢ CỤM HỤT THÌ MỌI NHÂN TỬ ĐỀU IN `—`, và nhân tử tự nó đủ số vẫn phải NÓI RA lý do —
         lý do của nó là số vắng của cụm, vì đồng nhất thức chỉ khép khi cả ba cùng đo được. Bỏ
         trống chỗ lý do thì node in `— ()`, một dấu ngoặc rỗng không nói gì. */
      if(!ok){
        var first=null;
        out.forEach(function(p){ if(!first && p.gap) first=p.gap; });
        out.forEach(function(p){ p.contrib=null; if(!p.gap) p.gap=first; });
      }
      var s=0;
      out.forEach(function(p){
        p.pct=(p.contrib===null||!d)?null:p.contrib/d*100;
        if(p.contrib!==null) s+=p.contrib;
      });
      return {d:d, ok:ok, parts:out, sum:ok?s:null, root:root};
    }

    /* ---------------------------------------------------------------- Mix-vs-Rate (đối xứng)
       Bản dịch của `explore.mix_rate`. Với `s` = tỉ trọng MẪU SỐ của ô và `p` = đơn giá `tử/mẫu`:
           MIX  = (s₁ − s₀)·(p₀ + p₁)/2      RATE = (s₀ + s₁)/2·(p₁ − p₀)
       Cộng lại đúng `s₁p₁ − s₀p₀`, nên `Σ (MIX + RATE) = tỉ số mới − tỉ số cũ` — kiểm được bằng
       phép cộng. Đối xứng nên đổi kỳ nào làm gốc cũng ra cùng con số.
       PHẢI IN CẢ HAI PHẦN, KHÔNG IN MỖI TỔNG (Simpson): một tỉ số gộp phẳng vẫn có thể là RATE tăng
       mạnh bị MIX âm triệt tiêu hết, và bản chỉ in tổng sẽ nói "không có gì xảy ra".
       Ô có TỬ SỐ mà MẪU SỐ rỗng thì đơn giá không tồn tại và phần của ô rơi khỏi tổng — trang nói
       ra phần dư đó chứ không làm tròn cho khít (đo kỳ 2026-07: `%CR_Tổng` × Platform hụt 0,0143
       điểm vì `Web` 628 đơn và `NA` 1 đơn không có `User Tổng`). */
    function mrOne(r,parent,f,other){
      var a=PAIRA[f], b=PAIRB[f], sc=(KIND[f]==='pct')?100:1;
      var B1=parent[b+'_cur']||0, B0=parent[b+'_'+other]||0;
      if(!B1||!B0) return null;
      var a1=r[a+'_cur']||0, a0=r[a+'_'+other]||0, n1=r[b+'_cur']||0, n0=r[b+'_'+other]||0;
      var s1=n1/B1, s0=n0/B0, p1=n1?a1/n1:0, p0=n0?a0/n0:0;
      var mx=(s1-s0)*(p0+p1)/2*sc, rt=(s0+s1)/2*(p1-p0)*sc;
      /* `base` — MỨC TỈ SỐ CỦA NODE CHA Ở KỲ ĐỐI CHIẾU (Leader MKT chốt 06/09/2026).
         `mix`, `rate`, `sum` là ĐÓNG GÓP vào Δ của node cha, nên mẫu số của chúng là mẫu số của
         NODE CHA — không phải của ô. Chia CẢ BA cho cùng một `base` dương thì đồng nhất thức
         Σ(mix+rate) = Δ vẫn khép NGUYÊN, chỉ đổi thang; và nhờ vậy con số trên node con cộng lại
         ra đúng con số trên node cha, kể cả khi node cha đã đọc bằng % tương đối.
         `base` ≤ 0 hoặc vắng thì `mdtxt` tự rơi về ĐIỂM cho CẢ cụm — xem `PCT_DELTA_REL`. */
      var A0=parent[a+'_'+other];
      return {mix:mx, rate:rt, sum:mx+rt, hole:(!!a1 && !n1), price:(n1?p1*sc:null),
              base:((A0===undefined||A0===null||!B0) ? null : A0/B0*sc)};
    }

    /* ---------------------------------------------------------------- chiều SỔ (`Pack mix`)
       Bản dịch của `explore.pkg_cells` + `explore.pkg_rate`. Hai điều khoản, cả hai đã trả giá ở
       chỗ khác của trang nên chúng được viết ra chứ không để người sau suy:

       (1) PHÉP CỘNG KHÔNG ĐƯỢC CHÉP LẠI. `pkgKids` dựng cho mỗi gói một HÀNG GIẢ mang đúng hai
           trường (tử, mẫu) của tỉ số đang xem, rồi gọi CHÍNH `mrOne` — cùng hàm mà chiều cắt lát
           dùng. Chép công thức Mix-vs-Rate lần thứ hai là mở đúng cửa mà `mrOne` đã đóng: hai bản
           trôi khỏi nhau thì mỗi bản vẫn cho một tổng khít với CHÍNH NÓ, và không phép cộng nào
           bắt được.

       (2) NODE CHA LÀ TỈ SỐ CỦA SỔ, KHÔNG PHẢI CỦA NODE. Mẫu số cha (`B`) là Σ số đơn của chính
           các gói, nên `Σ (MIX + RATE) = Δ tỉ số của SỔ` khít tuyệt đối. Tỉ số của node là một
           con số KHÁC (sổ phủ 5/12 thị trường của Mazii), và trang in cả hai kèm phần lệch. */
    function pkgSide(bv,f){ return (bv.sides||{})[f]; }
    function pkgBox(bv,filters,f,other){
      var side=pkgSide(bv,f);
      if(side===undefined) return {gap:['root']};
      var prods={}, pairs={}, thieu=[], S=DATA.slices;
      for(var i=0;i<S.length;i++){
        var lf=S[i], pass=true;
        for(var dk in filters){
          if(!has(filters,dk)) continue;
          if(lf[dk]!==filters[dk]){ pass=false; break; }
        }
        if(!pass) continue;
        prods[lf.prod]=1;
        pairs[lf.mkt+'|'+lf.plat]=1;
      }
      var codes=[];
      for(var c in prods) if(has(prods,c)){
        codes.push(c);
        if(!has(PKG,c)) thieu.push(c);
      }
      if(!codes.length || thieu.length) return {gap:['sach',thieu.sort()]};
      var wantWeb = side===bv.web_side;
      /* Ô CỦA NODE ở đúng vế đang xét — mẫu số của độ phủ THỊ TRƯỜNG. Rổ chưa-quy-được bị loại ở
         đây: nó là "nguồn có số mà không gắn được thị trường/nền tảng", nên nó không thể có trong
         một sổ khai theo thị trường × nền tảng, và đếm nó vào mẫu số là làm độ phủ thấp đi vì một
         lý do không liên quan. */
      var nodeO=[], nodeSet={};
      for(var pk in pairs) if(has(pairs,pk)){
        var pp=pk.split('|');
        if(pp[0]===UNATTR||pp[1]===UNATTR) continue;
        if((pp[1]===CFG.web_platform)!==wantWeb) continue;
        nodeO.push(pk); nodeSet[pk]=1;
      }
      if(!nodeO.length) return {gap:['ve',side,wantWeb]};
      /* ĐỘ PHỦ NGÀY lấy mức THẤP NHẤT trên các sản phẩm có mặt, và chỉ soi hai kỳ ĐANG DÙNG. Một
         sổ dừng giữa kỳ làm hai kỳ khác số ngày, và phần MIX nuốt trọn chênh lệch đó — một gói
         bán đều tay sẽ hiện ra như một gói đang mất tỉ trọng. Không nới thành ngưỡng phần trăm. */
      var pers=['cur',other];
      for(var q=0;q<pers.length;q++){
        var have=null, want=0;
        codes.forEach(function(cd){
          var nv=((PKG[cd]||{}).ngay_phu||{})[pers[q]]||[0,0];
          have=(have===null)?nv[0]:Math.min(have,nv[0]);
          want=Math.max(want,nv[1]);
        });
        if((have||0)<want) return {gap:['ngay',pers[q],have||0,want]};
      }
      var goi={}, dung=[];
      codes.sort().forEach(function(cd){
        var o=(PKG[cd]||{}).o||{};
        for(var key in o) if(has(o,key)){
          if(!nodeSet[key]) continue;
          if(dung.indexOf(key)<0) dung.push(key);
          var subs=o[key];
          for(var sub in subs) if(has(subs,sub)){
            var v=subs[sub], c2=goi[sub]||(goi[sub]=[null,null,null,null,null,null]);
            for(var z=0;z<6;z++){
              var x=(z<v.length)?v[z]:null;
              if(x!==null&&x!==undefined) c2[z]=(c2[z]||0)+x;
            }
          }
        }
      });
      var subsN=[];
      for(var sk in goi) if(has(goi,sk)) subsN.push(sk);
      if(!subsN.length) return {gap:['o',nodeO.sort().slice(0,6),nodeO.length]};
      return {gap:null, goi:goi, subs:subsN.sort(), side:side,
              dung:dung.sort(), thieu:nodeO.filter(function(k){ return dung.indexOf(k)<0; }).sort(),
              nNode:nodeO.length};
    }
    /* Lý do KHOÁ thành chữ — bản JS của `explore_blocks._pkg_gap_text`, đọc CÙNG bảng `pkg_why`.
       Hai tầng nói cùng một câu cho cùng một mã: bảng lớp 1 khai một lý do còn sân node khai lý do
       khác thì người đọc có hai câu trả lời cho một câu hỏi. */
    function pkgWhy(bv,gap,f){
      if(!gap) return '';
      var k=gap[0], t=PKGW[k]||'';
      if(k==='root') return fill(t,{name:(bv.roots||[]).map(mlabel).join(' hoặc ')});
      if(k==='sach') return fill(t,{list:(gap[1]||[]).join(', ')||'(không rõ)'});
      /* TÊN CHỈ SỐ THẬT, không phải chữ "chỉ số này": câu này hay được đọc rời khỏi mặt node (nó
         nằm trong ô chọn chiều, mở ra khi người đọc chưa bấm gì), nên một đại từ ở đây bắt họ
         đoán đang nói về cái gì. */
      if(k==='ve') return fill(t,{name:mlabel(f),
                                  plat:gap[2]?CFG.web_platform:('≠ '+CFG.web_platform)});
      if(k==='o') return fill(t,{list:(gap[1]||[]).join(', ')||'(không có ô nào)'});
      if(k==='ngay') return fill(t,{per:PERN[gap[1]]||gap[1], have:gap[2], want:gap[3]});
      if(k==='don') return fill(t,{per:PERN[gap[1]]||gap[1]});
      return t;
    }
    /* Ô của chiều sổ, ĐÃ qua `mrOne`. Trả `{kids, box, B, A}` — `A`/`B` là tử/mẫu của SỔ, tức hai
       số dựng nên tỉ số cha của lớp này. */
    function pkgKids(bv,filters,f,other){
      var box=pkgBox(bv,filters,f,other);
      if(box.gap) return {kids:[], box:box};
      /* Chỉ số kỳ đọc từ `meta.periods` chứ không gõ `pop→1, yoy→2`: sáu số của một gói xếp
         theo đúng thứ tự đó, và một ngày thứ tự ấy đổi thì bản gõ cứng lặng lẽ đọc nhầm kỳ. */
      var PP=META.periods||['cur','pop','yoy'];
      var a=PAIRA[f], b=PAIRB[f], i1=PP.indexOf('cur'), i0=PP.indexOf(other);
      var B1=0,B0=0,A1=0,A0=0;
      box.subs.forEach(function(sub){
        var c=box.goi[sub];
        A1+=c[i1]||0; A0+=c[i0]||0; B1+=c[3+i1]||0; B0+=c[3+i0]||0;
      });
      if(!B1||!B0) return {kids:[], box:{gap:['don', B1?other:'cur']}};
      /* HÀNG GIẢ CỦA Ô CHA mang đúng hai trường mà `mrOne` đọc — nhờ vậy phép tính đi qua CHÍNH
         hàm của chiều cắt lát, không qua một bản chép. */
      var parent={}; parent[b+'_cur']=B1; parent[b+'_'+other]=B0;
      var kids=box.subs.map(function(sub){
        var c=box.goi[sub], r={};
        r[a+'_cur']=c[i1]||0; r[a+'_'+other]=c[i0]||0;
        r[b+'_cur']=c[3+i1]||0; r[b+'_'+other]=c[3+i0]||0;
        var m=mrOne(r,parent,f,other);
        /* `gone` — gói KHÔNG bán được đơn nào ở kỳ này. Khác `hole` (có tử số mà không có mẫu số,
           phần của ô RƠI KHỎI TỔNG): ở đây cả tử lẫn mẫu đều trống, đơn giá không tồn tại nhưng
           phần của ô VẪN trong tổng — toàn bộ là cơ cấu âm, gói biến mất khỏi rổ hàng. Mặt node
           in `—` ở chỗ đơn giá, và `—` không nói được vì sao nếu không có chữ đi kèm. */
        m.gone = !m.hole && !(c[3+i1]||0);
        return {code:sub, label:sub, mr:m, n:1, w:c[3+i1]||0};
      });
      var sc=(KIND[f]==='pct')?100:1;
      return {kids:kids, box:box, A:[A1,A0], B:[B1,B0],
              d:(A1/B1-A0/B0)*sc, arppu:[A1/B1*sc, A0/B0*sc]};
    }

    /* ---------------------------------------------------------------- chiều `Prod Usage`
       BA ĐIỀU KHOẢN CỨNG, và vi phạm một điều là in ra một con số sai hàng chục lần. Cả ba đo trên
       chính kỳ 2026-07, ghi số ra đây để lượt sau không phải đo lại:

       (1) KHÔNG CỘNG NGANG THỊ TRƯỜNG. Bốn tỉ lệ đếm NGƯỜI DUY NHẤT, và mẫu số thật của chúng
           không có trong nguồn. Cộng lát rồi chia, so với dòng tổng của CHÍNH nguồn: `Retention D1`
           lệch +2,5%…+316%, `Retention D7` lệch +5,7%…**+1.310%** (13 sản phẩm). Nên node phủ ĐỦ
           thị trường đọc thẳng dòng `Total` của nguồn, còn node gộp MỘT PHẦN thị trường thì KHOÁ —
           không có đường nào dựng lại nó bằng phép cộng.
       (2) KHÔNG CỘNG Android + iOS. Một ngày thật: Android 11,54% (đoàn hệ 470) + iOS 50,00%
           (đoàn hệ 162) ra 21,46%, trong khi dòng `App` của chính nguồn ngày ấy là 12,03% — lệch
           +78%. Node không cắt theo nền tảng vì vậy đọc dòng `App`, không cộng hai nền tảng.
       (3) CỘNG NGANG SẢN PHẨM LÀ NGOẠI LỆ DUY NHẤT — nguồn không thể có dòng "cả danh mục". Khi đó
           dùng TRỌNG SỐ đi kèm từng ô (`w_new` cho hai dòng Retention · `w_dau` cho Session/AU ·
           `daumau = Σw_dau / Σw_mau`), và câu của lớp phải nói ra rằng đây là một phép gộp
           (`usage_class_multi`), không phải một dòng của nguồn.

       HÀM NÀY KHÔNG TIN BẢNG KHAI SUÔNG — nó chạy THẬT phép lấy ô, đúng như `pkgBox` ngay trên:
       một chiều "có khai" mà ô đang đứng không tra được dòng nào vẫn phải rơi về câu lý do THẬT,
       chứ không mở ra một bậc rỗng không lý do (lớp lỗi "ngõ cụt câm", §44). */
    function usgNames(){ return (USG && USG.order) ? USG.order : []; }
    /* THỨ TỰ HIỆN RA đọc từ GÓI (`usage.order`, sinh từ `explore.USAGE_ORDER` — nguyên văn lời
       chốt của Leader MKT: *Retention D1, D7, DAU/MAU, Session/AU*), KHÔNG đọc từ bảng khai của
       sân. Hai bảng cùng sinh ra từ một hằng bên Python, nhưng chỉ MỘT trong hai đi kèm con số —
       và `dimState` khai `n` còn `kidsOf` sinh node, nên hai chỗ ấy phải đọc CÙNG một danh sách. */
    function usgKind(name){
      var m=UMET[name];
      if(m) return m[1];
      var d=UDER[name];
      return d ? d[3] : 'num';
    }
    /* MỘT GIÁ TRỊ CỦA MỘT KỲ, gộp trên các ô đã chọn. `idx` là VỊ TRÍ trong `usage.periods` — sáu
       số của một ô xếp theo đúng thứ tự đó, và gõ cứng `pop→1, yoy→2` là lặng lẽ đọc nhầm kỳ ngày
       thứ tự ấy đổi (cùng bẫy đã ghi ở `pkgKids`).
       THIẾU MỘT VẾ THÌ BỎ CẢ Ô, KHÔNG LẤY 0 THAY — y như `paired_sum`: một ô không có trọng số thì
       không có chỗ đứng trong một trung bình có trọng số, và quy nó về 0 là kéo cả trung bình
       xuống bằng một con số không ai đo. Không ô nào đủ thì trả `null`, và `null` in ra `—`. */
    function usgVal(cells,name,idx){
      if(idx===undefined || idx===null || idx<0) return null;
      var m=UMET[name], i, s=0, w=0, ok=false;
      if(m){
        for(i=0;i<cells.length;i++){
          var v=NUM((cells[i][m[0]]||NOVAL)[idx]), q=NUM((cells[i][m[2]]||NOVAL)[idx]);
          if(v===null || q===null) continue;
          s+=v*q; w+=q; ok=true;
        }
        return (ok && w) ? s/w : null;
      }
      var d=UDER[name];
      if(!d) return null;
      for(i=0;i<cells.length;i++){
        var a=NUM((cells[i][d[1]]||NOVAL)[idx]), b=NUM((cells[i][d[2]]||NOVAL)[idx]);
        if(a===null || b===null) continue;
        s+=a; w+=b; ok=true;
      }
      return (ok && w) ? s/w : null;
    }
    /* MỘT MỨC in ra chữ. Sổ ghi tỉ lệ ở dạng 0..1 (nguyên dạng nguồn), nên phép nhân 100 nằm ở
       ĐÚNG CHỖ IN — giữ nguyên thang lúc tính thì phép chia không phải nhớ mình đã nhân ở đâu.
       ĐƠN VỊ ĐỌC TỪ `CFG.units`, không gõ chuỗi: `%` cho ba tỉ lệ, `phiên/AU` cho Session/AU. Rơi
       về mức lùi `*` là in đơn vị của một phép ĐẾM cho một phép CHIA (§55 · phép 38f), và
       `explore_blocks._usage_bits` đã dừng sạch lúc nạp nếu một chỉ số chưa khai đơn vị. */
    function usgTxt(name,v){
      if(v===null||v===undefined) return '—';
      return (usgKind(name)==='pct') ? vn(v*100,1)+unitOf(name) : vn(v,2)+' '+unitOf(name);
    }
    /* MỨC ĐỔI ĐỌC THEO LUẬT CHUNG CỦA TRANG, không theo một luật riêng của chiều này: chênh của một
       TỈ TRỌNG đi qua lời khai `cfg.pct_delta` (mặc định `rel` từ 06/09/2026 — §58), chênh của một
       MỨC (`Session/AU`) đọc bằng phần trăm TƯƠNG ĐỐI y như mọi mức khác. Ba ca rơi về ĐIỂM (kỳ đối
       chiếu thiếu · bằng 0 · âm) giữ đúng hình của `mdtxt`, nên hai chỗ không thể in hai đơn vị
       khác nhau cho cùng một phép trừ. */
    function usgDtxt(name,cur,ref){
      if(cur===null||cur===undefined||ref===null||ref===undefined) return '—';
      var d=cur-ref;
      if(usgKind(name)==='pct' && (PCTD!=='rel' || !(ref>0)))
        return signed(d*100,2,CFG.point_unit);
      return (ref>0) ? signed(d/ref*100) : '—';
    }
    /* THÁNG in dạng `MM/YYYY`. Sổ ghi ngày đầu tháng (`2026-07-01`) và ở đây CẮT CHUỖI chứ không
       dựng `Date`: `new Date('2026-07-01')` đọc là UTC rồi in theo múi giờ máy, nên ở mọi múi giờ
       âm nó lùi sang tháng 6 — một cái tháng sai mà không máy nào ở múi giờ dương thấy được. */
    function usgMonth(k){
      var s=String(((USG&&USG.months)||{})[k]||''), p=s.split('-');
      return (p.length>=2) ? p[1]+'/'+p[0] : (s||'—');
    }
    function usgWeights(){ return ((USG&&USG.weights)||[]).map(mlabel).join(' · '); }
    function usageBox(st,filters){
      var F=filters || (st ? filtersOf(st) : {});
      /* B1 — sân không khai chiều này, hoặc kỳ không có sổ. Một câu chỉ đường (dựng sổ bằng lệnh
         nào) chứ không phải một lời từ chối: đây là lý do DUY NHẤT trong năm lý do mà người đọc gỡ
         được, và gỡ bằng một lệnh có sẵn. */
      if(!USG) return {ok:false, why:UWHY.usage_none||''};
      /* B2 — NỀN TẢNG. Không cắt theo nền tảng thì đọc dòng `App` của nguồn (điều khoản (2) ở
         trên); cắt rồi thì đọc đúng nền tảng ấy. Nền tảng ngoài vũ trụ của bốn chỉ số (`Web` là
         một tập người dùng khác hẳn, rổ chưa gắn nền tảng thì không có người dùng nào để đo) là
         KHOÁ — và không cú bấm nào gỡ được, nên câu của nó phải khác hẳn bốn câu kia. */
      var plat=has(F,'plat') ? F.plat : USG.app;
      if((USG.plats||[]).indexOf(plat)<0) return {ok:false, why:UWHY.usage_plat||''};
      /* B3 — THỊ TRƯỜNG, và đây là chỗ điều khoản (1) được thi hành.
         Có bậc `mkt` trên đường bổ → đọc đúng mã ấy. Hai mã DÀNH RIÊNG bị loại ở đây: rổ gộp của
         BỘ LỌC (`meta.other_code`) là một tập do người đọc tự chọn — nguồn không thể có sẵn dòng
         cho nó — còn rổ chưa-quy-được (`meta.unattr_code`) không phải một thị trường nào cả.
         KHÔNG có bậc `mkt` → chỉ được đọc dòng `Total` khi bộ lọc thị trường CÒN TICK ĐỦ. Bỏ tick
         một nước là ô đang đứng không còn là "toàn bộ thị trường" nữa, mà dòng `Total` thì vẫn là
         toàn bộ — in nó ở đó là gán số của một rổ khác cho ô này, đúng lớp lỗi KHÔNG MƯỢN. Đọc
         CHÍNH biến trạng thái tick mà node `Others` đang đọc (`offOf`), không dựng một đường trạng
         thái thứ hai. */
      var mkt;
      if(has(F,'mkt')){
        mkt=F.mkt;
        if(mkt===OTHER_CODE || (UNATTR && mkt===UNATTR))
          return {ok:false, why:UWHY.usage_mkt||''};
      } else {
        var offm=offOf('mkt');
        for(var oc in offm) if(has(offm,oc) && offm[oc])
          return {ok:false, why:UWHY.usage_mkt||''};
        mkt=USG.total;
      }
      /* B4 — SẢN PHẨM. Tập mã lấy từ chính những lát qua được bộ lọc, cùng vòng lọc mà `pkgBox` và
         `dimValues` dùng: một đường lọc thứ hai là một đường cổng chưa soi.
         Sản phẩm KHÔNG CÓ DÒNG trong nguồn ở độ cắt này bị BỎ khỏi phép gộp, không quy về 0 và
         cũng không đếm vào `{n}` — nó không có trọng số nào để cân, và khai nó vào câu "gộp {n}
         sản phẩm" là khai một phép gộp không xảy ra. */
      var prods={}, S=DATA.slices, i;
      for(i=0;i<S.length;i++){
        var lf=S[i], pass=true;
        for(var dk in F){
          if(!has(F,dk)) continue;
          if(lf[dk]!==F[dk]){ pass=false; break; }
        }
        if(!pass) continue;
        prods[lf.prod]=1;
      }
      var codes=[], cells=[], used=[], UC=USG.cells||{};
      for(var c in prods) if(has(prods,c)) codes.push(c);
      codes.sort();
      for(i=0;i<codes.length;i++){
        var row=UC[codes[i]+'|'+plat+'|'+mkt];
        if(!row) continue;
        cells.push(row); used.push(codes[i]);
      }
      if(!cells.length) return {ok:false, why:UWHY.usage_gap||''};
      /* B6 — `multi` là CỜ CỦA PHÉP GỘP, nên nó đếm sản phẩm THỰC SỰ góp một dòng. Một ô lọc ra
         bốn sản phẩm mà chỉ một sản phẩm có dòng thì con số in ra là dòng của ĐÚNG sản phẩm ấy —
         gọi nó là "trung bình có trọng số giữa bốn sản phẩm" là nói sai chuyện đã xảy ra. */
      return {ok:true, plat:plat, mkt:mkt, cells:cells, prods:used, multi:used.length>1};
    }

    /* ---------------------------------------------------------------- nhãn + giá trị của chiều */
    var LBL={};
    CUT.forEach(function(d){
      LBL[d]={};
      (META[CFG.meta_of[d]]||[]).forEach(function(r){ LBL[d][r.code]=r.label; });
    });
    function labelOf(d,code){ return (LBL[d]&&LBL[d][code]) || code; }
    /* NHÃN CỦA MỘT BẬC — MỘT hàm, hai chỗ in (dải đường-đang-đứng và câu trạng thái). `LBL` chỉ có
       bảng cho chiều CẮT LÁT (nó dựng từ `meta`), nên bậc đổi-trường/nhân-tử phải tra bảng nhãn
       CHỈ SỐ (`mlabel`) — không thì dải crumb in ra mã trần `remix: transfer` thay vì
       `Revenue mix: Transfer`. Hai chỗ in mà chỉ một chỗ tra là đúng cái bẫy `blockedAt` đã mắc. */
    function stepText(s){
      return dimName(s.d)+': '+(isCut(s.d) ? labelOf(s.d,s.v) : mlabel(s.v));
    }
    /* Nhãn chỉ số. `L` được `explore_blocks.cfg()` / `biz_cfg()` dựng TỪ CHÍNH những bảng khai ra
       bộ điểm đầu, cấu phần của chiều cơ cấu và mã nhóm gộp — nên với `st.i` và `md.root` nó không
       thể thiếu khoá, và hai chỗ đó tra thẳng `L[...]`. Mức lùi dưới đây dành cho nhãn đi từ DỮ
       LIỆU (mã một cấu phần lạ): thiếu khoá thì in ra mã, không in chữ `undefined`. */
    /* NHÃN CHỈ SỐ, KÈM HẬU TỐ PHẠM VI. Khi phạm vi khác `all`, trường bị thay KHÔNG còn nghĩa cũ —
       `Re` ở phạm vi `noAdmob` là `Transfer + Web`, không phải cột `Re` của nguồn. Một chữ mang
       hai nghĩa tuỳ trạng thái một ô chọn là đúng lớp lỗi §36 mà trang này đã trả giá hai lần, nên
       hậu tố dán ở ĐÚNG MỘT CHỖ — hàm này — rồi lan tới mặt node, dải chỉ số, khối đọc, thanh
       trạng thái và `aria-label`, vì tất cả đều đi qua đây. */
    function mlabel(f){
      var base=L[f]||f, s=(typeof scopeOf==='function') ? scopeOf(null) : null;
      return (s && s.suffix && f===s.field) ? base+s.suffix : base;
    }
    function dimName(d){
      for(var i=0;i<DIMS.length;i++) if(DIMS[i][0]===d) return DIMS[i][1];
      return d;
    }
    function dimValues(filters,dim){
      var n={}, S=DATA.slices;
      for(var i=0;i<S.length;i++){
        var lf=S[i], pass=true;
        for(var dk in filters){
          if(!has(filters,dk)) continue;
          if(lf[dk]!==filters[dk]){ pass=false; break; }
        }
        if(!pass) continue;
        var v=lf[dim];
        if(v===null||v===undefined) continue;
        n[v]=(n[v]||0)+1;
      }
      var out=[];
      for(var c in n) if(has(n,c)) out.push({code:c,label:labelOf(dim,c),n:n[c]});
      out.sort(function(a,b){ return (b.n-a.n) || (a.code<b.code?-1:(a.code>b.code?1:0)); });
      return out;
    }

    /* ---------------------------------------------------------------- trạng thái
       Sân SỞ HỮU CÂY, router sở hữu hash. Hai sân cùng ghi một hash là hai sân ghi đè nhau, nên
       ở đây `toHash`/`fromHash` chỉ dựng và đọc PHẦN CỦA MÌNH (`i c o p g`), còn khoá `t` và lượt
       `pushState` là việc của router.
       `localStorage` chỉ giữ nền sáng/tối và kỳ đối chiếu ưa dùng — giữ cả đường bổ ở đó thì mở
       link người khác gửi lại ra chỗ của mình. Chiều đang chờ nằm ở CUỐI `p` dưới dạng token
       không có dấu hai chấm, nên nó không tốn thêm một khoá nào trong hash và cũng không thành
       một bậc breadcrumb. */
    var ROOTKEYS=ROOTS.map(function(r){return r[0];});
    var DIMKEYS=DIMS.map(function(r){return r[0];});
    var GCODES=GROUPS.map(function(g){return g.code;});
    /* Bấm một node của chiều cơ cấu là ĐỔI CHỈ SỐ ĐANG XEM sang chính cấu phần đó — giống hệt
       cách bấm node `Paid User` ở tab UA. Cấu phần và mã nhóm gộp vì vậy cũng là giá trị hợp lệ
       của khoá `i` trong hash; thiếu chúng thì gửi link lúc đang đứng trên `IAP` sẽ mở ra `Re`. */
    var IKEYS=ROOTKEYS.slice();
    DIMKEYS.forEach(function(d){
      var md=MDIMS[d];
      if(md) (md.parts||[]).forEach(function(f){ if(IKEYS.indexOf(f)<0) IKEYS.push(f); });
      /* Bấm một node NHÂN TỬ cũng là đổi chỉ số đang xem sang chính nhân tử đó, nên `users`, `cr`,
         `arpu` phải là giá trị hợp lệ của khoá `i` — thiếu chúng thì gửi link lúc đang đứng trên
         `ARPU` sẽ mở ra `Re`. */
      var xd=CFG.factor_dims&&CFG.factor_dims[d];
      if(xd){
        var brs=(xd.branches&&xd.branches.length) ? xd.branches : [{parts:xd.parts||[]}];
        brs.forEach(function(b){
          (b.parts||[]).forEach(function(f){ if(IKEYS.indexOf(f)<0) IKEYS.push(f); });
        });
      }
    });
    GCODES.forEach(function(c){ if(IKEYS.indexOf(c)<0) IKEYS.push(c); });
    function prefCmp(){
      try{ var v=localStorage.getItem('ua-portfolio-x-cmp'); if(v==='pop'||v==='yoy') return v; }
      catch(e){}
      return 'pop';
    }
    function used(path,d){ for(var i=0;i<path.length;i++) if(path[i].d===d) return true; return false; }
    function fromHash(q){
      /* `o` = ĐÃ BẤM CHƯA. Mở trang thì `o=0`: chỉ các node chỉ số, không lớp con nào — Leader
         MKT chốt 25/08/2026 "khi chưa chọn thì trên màn hình không cần hiện gì cả". Nó nằm trong
         hash chứ không phải một biến rời, để nút Back và link gửi đi đều về đúng trạng thái đó.
         `i` KHÔNG THUỘC bộ của sân này thì rơi về điểm đầu đầu tiên, không nổ: mỗi tab có bộ
         điểm đầu riêng, và một link cũ trỏ sang tab khác vẫn phải mở được. */
      var st={i:ROOTKEYS[0], c:prefCmp(), path:[], pend:null, on:false, g:[], s:SCOPE_DEF};
      q = q || {};
      /* PHẠM VI DOANH THU vào địa chỉ trang (`s=`) vì nó đổi CON SỐ mà người nhận link sẽ đọc —
         khác bộ lọc (kính lúp, không vào hash). Mã lạ rơi về mặc định, không nổ. */
      if(has(q,'s')){
        for(var si=0;si<SCOPES.length;si++) if(SCOPES[si].code===q.s) st.s=q.s;
      }
      if(has(q,'i') && IKEYS.indexOf(q.i)>=0) st.i=q.i;
      if(has(q,'c') && (q.c==='pop'||q.c==='yoy')) st.c=q.c;
      if(has(q,'o')) st.on=(q.o==='1');
      if(has(q,'g')) String(q.g).split(',').forEach(function(c){
        if(GCODES.indexOf(c)>=0 && st.g.indexOf(c)<0) st.g.push(c);
      });
      if(has(q,'p')) String(q.p).split('!').forEach(function(t){
        if(!t) return;
        var j=t.indexOf(':');
        if(j<0){ if(DIMKEYS.indexOf(t)>=0) st.pend=t; return; }
        var d=t.slice(0,j), val=decodeURIComponent(t.slice(j+1));
        var kd=kindOf(d);
        /* BA LOẠI BẬC ĐỀU ĐỌC ĐƯỢC TỪ HASH (03/09/2026). Loại KHÔNG nằm trong hash — nó suy ra từ
           chính `d`, vì bốn bảng khai có tập mã rời nhau. Chiều SỔ (`book`) không bao giờ vào
           đường bổ: gói là LÁ, và `agg` không lọc được theo nó.
           Link CŨ (`p=prod:MA!plat:iOS`) đọc ra y hệt hôm qua — không một dòng tương thích ngược
           nào, vì khuôn `d:v` không đổi. */
        if(!kd || kd==='book') return;
        if(kd==='cut' && used(st.path,d)) return;
        /* CHIỀU `Prod Usage` KHÔNG BAO GIỜ LÀ MỘT BẬC CỦA ĐƯỜNG BỔ. Bốn node của nó là LÁ: chúng
           là bốn phép đo song song của CÙNG một ô, không phải bốn mảnh để bổ tiếp. Cú bấm không
           đẩy được nó vào đường bổ, nhưng HASH thì đẩy được — và một `p=produse:r1` gõ tay sẽ dựng
           ra một cây mà giao diện không tạo nổi: chỉ số đang xem thành `Retention D1` trong khi
           mọi node con vẫn dựng từ TẬP LÁT (đo thật: node con in `Me/Re 28,2%` ngay dưới một crumb
           ghi `Retention D1`). Chặn ngay ở cửa đọc hash, đúng chỗ §50 đã khai là cửa duy nhất dựng
           được một đường mà giao diện từ chối. */
        if(kd==='usage') return;
        st.path.push({d:d,v:val});
      });
      /* PHÁT LẠI QUA ĐÚNG CÁI VAN CỦA GIAO DIỆN. Hash là chỗ duy nhất dựng được đường bổ mà KHÔNG
         đi qua một cú bấm nào, nên nó cũng là chỗ duy nhất dựng được đường mà giao diện từ chối:
         `p=driver:re` vẽ ra một cây không cú bấm nào tạo được, và mọi phép cổng đi bằng `_act`
         (bấm thật) nên không phép nào bắt được. Bậc đầu tiên KHÔNG hợp lệ thì cắt nó cùng cả phần
         đuôi — link hỏng mở ra phần đọc được của nó, không mở ra một trang bịa. */
      for(var k=0;k<st.path.length;k++){
        var s0={i:metricAt(st,k), c:st.c, path:st.path.slice(0,k), pend:null, g:st.g};
        if(!dimState(s0, filtersAt(st.path,k), st.path[k].d).ok){ st.path.length=k; break; }
      }
      if(st.path.length) st.i=metricAt(st,st.path.length);
      if(st.path.length) st.on=true;
      return st;
    }
    function toHash(st){
      var p=st.path.map(function(s){ return s.d+':'+encodeURIComponent(s.v); });
      if(st.pend) p.push(st.pend);
      return 'i='+st.i+'&c='+st.c+'&o='+(st.on?'1':'0')+'&p='+p.join('!')
             + ((st.g && st.g.length) ? '&g='+st.g.join(',') : '')
             /* CHỈ PHÁT `s=` KHI KHÁC MẶC ĐỊNH — nhờ vậy mọi link đã phát hành và mọi khẳng định
                hash của cổng giữ nguyên từng ký tự. */
             + ((st.s && st.s!==SCOPE_DEF) ? '&s='+st.s : '');
    }
    var STATE=fromHash(null), MOUNTED=false, DIRTY=true;
    function visible(){ return elWrap.offsetParent!==null; }
    function go(st,push,focus){
      st.on = !!st.on || st.path.length > 0;   /* bổ xuống một bậc là đã bấm, không cần khai lại */
      if(!st.g) st.g=[];
      /* PHẠM VI GIỮ NGUYÊN QUA MỌI CÚ BẤM, và mặc định ở ĐÚNG MỘT CHỖ. Bắt hai chục chỗ gọi `go`
         cùng nhớ chép một khoá là cách chắc chắn nhất để một chỗ quên — và chỗ quên đó âm thầm
         đưa trang về phạm vi mặc định giữa chừng. */
      if(!st.s) st.s=STATE.s||SCOPE_DEF;
      STATE=st;
      NAV(tab,push);
      /* VẼ CHỈ KHI SÂN ĐANG HIỆN. Trong pane `hidden` mọi phép đo kích thước trả 0 và cây xếp
         thành một cục ở góc; đánh dấu `DIRTY` rồi vẽ lại lúc `show()` là đúng thứ tự. */
      if(visible()) render(focus); else DIRTY=true;
    }

    /* ---------------------------------------------------------------- câu phân tích
       Mẫu câu khai MỘT CHỖ bên Python (`explore_blocks.NOTE_TPL` / `NOTE_TPL_BIZ`) rồi nhúng
       nguyên vẹn xuống đây — viết template hai lần là hai bản sẽ trôi khỏi nhau, và bản trôi là
       bản không ai soi. Module Python tự kiểm lúc nạp: mẫu có tỉ lệ thì phải có {n}, ≤2 mệnh đề,
       ≤240 ký tự, KHÔNG chứa từ nhân quả. */
    function chip(txt,cls){ return el('span','chip'+(cls?' '+cls:''),txt); }
    /* PHÉP CHIA CỦA MỘT DÒNG TỈ SỐ, in đủ ba con số — `Me/Re 28,9% = 1.925,6 / 6.661,1 tr`.
       Hai mức đọc từ `derive` (tức từ `ratioParts`), KHÔNG lấy mức gộp của node: con số `Re` trên
       mặt node lớn hơn mẫu số thật ở mọi node có độ phủ < 100%, và ở node `Thị trường khác` nó lớn
       gấp ba. In mức gộp cạnh một tỉ số ghép chính là cái bẫy lượt này đi sửa.
       Hai vế CÙNG ĐƠN VỊ thì đơn vị in một lần ở cuối; khác đơn vị thì mỗi vế mang đơn vị của nó
       (`CPI Ads 3.588 = 784,7 tr / 218.694`). Cả hai khuôn khai bên Python. */
    function divTxt(row,dr,nm){
      var a=PAIRA[nm], b=PAIRB[nm];
      if(a===undefined) return '';
      var num=dr[nm+'_cur_a'], den=dr[nm+'_cur_b'];
      if(num===null||num===undefined||den===null||den===undefined) return '';
      if(isMoney(a) && isMoney(b))
        return fill(CFG.ratio_div_unit||'',{num:moneyTr(num),den:moneyTr(den),unit:'tr'});
      return fill(CFG.ratio_div||'',{num:fmtVal(a,num),den:fmtVal(b,den)});
    }
    /* BẬC CẤM CỦA MỘT DÒNG TỈ SỐ — MỘT chỗ tra cho MỌI chỗ in (`ratioLine` của mặt node và
       `extraLine` của khối đọc). `cutd` là những chiều ĐÃ CẮT tới ô đang đứng.
       VÌ SAO PHẢI LÀ MỘT HÀM: hai chỗ in mà chỉ một chỗ tra thì cái chắn tắt lặng lẽ ngay lúc dòng
       ấy đổi nhà — đúng việc đã xảy ra ngày 28/08/2026 và chỉ lộ ra ở vòng nghiệm thu 02/09/2026.
       Bản Python `_blocked_at` là bản dịch từng dòng của hàm này. */
    function blockedAt(name,cutd){
      var blk=BLOCKF[name];
      if(!blk) return null;
      var dims=blk.dims||[], cd=cutd||[];
      for(var i=0;i<dims.length;i++) if(cd.indexOf(dims[i])>=0) return blk;
      return null;
    }
    /* Câu số dẫn xuất của KHỐI ĐỌC (dải ô-đang-đứng ở tab Appendix) — N mục theo `node_lines`, mỗi
       mục mang cả hai mức của phép chia, nối bằng `extra_sep`. Bản Python `_extra_txt` in ra ĐÚNG
       chuỗi này: hai bộ dựng nói hai câu khác nhau là lớp lỗi trang này đã gặp. */
    function extraLine(row,dr,names,cutd){
      return (names||LINES).map(function(nm){
        /* BẬC CẤM ÁP CHO CẢ HAI CHỖ IN, không riêng mặt node. Tới 02/09/2026 `BLOCKF` chỉ được tra
           ở `ratioLine`, nên khi `Me/Re đủ` rời mặt node sang khối đọc (28/08/2026) thì cái chắn
           mất đường bắn: khối đọc in `Me/Re đủ (cộng thô) 24,8% = 1.200,9 / 4.841,3 tr` ở bậc nền
           tảng, trong khi Σ`me_full`(iOS) BẰNG ĐÚNG Σ`me_slice`(iOS) từng đồng — toàn bộ 727,9 tr chi
           phí chung nằm ở `__unattr__`, nên con số mang nhãn "đủ" ở đó không chứa một đồng chi
           chung nào. Chắn phải ở chỗ TRA, không ở chỗ GỌI. */
        var blk=blockedAt(nm,cutd);
        var cur=dval(row,nm,'cur');
        return fill(TPL.extra,{L:DLBL[nm]||nm, n:Math.round(row.n_ok||0),
                               v:blk ? fill(CFG.ratio_na,{why:blk.why})
                                     : ((KIND[nm]==='pct') ? pct(cur) : vn(cur,0)),
                               div:blk ? '' : divTxt(row,dr,nm)});
      }).join(CFG.extra_sep||' · ');
    }
    /* Danh sách dòng của KHỐI ĐỌC: `node_lines` rồi tới `read_lines` — nối ở đúng một chỗ, y hệt
       bản Python `_read_names`, để hai bộ dựng không thể xếp khác thứ tự nhau. */
    function readNames(){ return LINES.concat(READL); }
    /* CÂU NÓI RA HAI PHÉP CHIA KHÁC NHAU. Khối đọc in `Me/Re` (ghép theo lát) cạnh `Me/Re đủ`
       (cộng thô cả node) kèm mẫu số riêng của từng dòng — 6.661,1 tr so 8.130,1 tr ở node cả danh
       mục, cách nhau 1.469,0 tr tức 18,07% doanh thu. Hai tỉ số cùng họ tên đứng cạnh nhau mà
       không nói là khác nhau chính là §36; luật §40 đã ghi điều này từ trước, đây là chỗ trang
       NÓI RA nó. Bản Python `_read_note()` in ra đúng chuỗi này. */
    function readNote(){
      if(!READL.length || !LINES.length || !TPL.read_ratio) return '';
      return fill(TPL.read_ratio,{L:DLBL[LINES[0]]||LINES[0], name:DLBL[READL[0]]||READL[0]});
    }
    /* CHIP CỦA TỈ SỐ — chỉ nói ĐO ĐƯỢC HAY KHÔNG, không phán CAO HAY THẤP. Bảng ngưỡng Me/Re
       đang lệch giữa hai nguồn và chưa chốt, nên không có ngưỡng đánh giá nào lên trang.
       Bốn chip, bốn lý do khác hẳn nhau (kỳ 2026-07):
         · `nocost` — MK có doanh thu mà KHÔNG ô chi phí nào có số → thiếu TỬ SỐ, in "—" chứ không 0%;
         · `norev`  — node chưa-quy-được có 727,9 tr chi phí mà KHÔNG có doanh thu → thiếu MẪU SỐ;
         · `cover`  — mẫu số ghép được 81,9% của Re, nên % đứng cạnh một con số Re lớn hơn nó;
         · `over`   — EZ 270,7%: chi vượt doanh thu, SỐ THẬT, in nguyên không kẹp trần. */
    /* CHIP CỦA MỘT TRƯỜNG — nói CƠ CHẾ, không nói ngưỡng, nên nó không tra một con số nào.
       Hôm nay đúng một mục: `Admob` không sinh đơn (MA kỳ 2026-07: 333.718.312 đ = 27,5% doanh
       thu, 0 đơn). Không có chip này thì node `Admob` đứng cạnh `Transfer` và `Web` trông y hệt
       hai nhánh kia, trong khi nó là nhánh DUY NHẤT không bổ tiếp được — và người đọc bấm vào rồi
       kết luận trang hỏng. Dùng lại đúng bậc chữ `t3` của chip "chưa đo được", không màu mới. */
    function fieldChip(f){
      var k=FCHIPS[f];
      return (k && CHIPS[k]) ? [fill(CHIPS[k],{name:mlabel(f)}),'t3','field'] : null;
    }
    /* CỬA VÀO HỎI "CÓ BẢNG CHIP KHÔNG", KHÔNG HỎI "CÓ CHIP `cover` KHÔNG" (sửa 04/09/2026).
       Bản cũ gác bằng `CHIPS.cover`, nên một sân khai `nocost`/`norev` mà không khai `cover` mất
       luôn hai chip LÝ DO: mọi ô in `—` không nói vì sao. Sân GIÁ đúng là ca đó — dòng đầu của nó
       là phép CỘNG THÔ nên `dcov` luôn null, chip độ phủ ở đấy sẽ không bao giờ bắn (phép (33) của
       cổng đo lại điều này), nhưng `ARPPU` vẫn in `—` ở `plat:Web` (không có `Số đơn (app)` nào)
       và ở hai ô chưa-quy-được. Ba nhánh dưới đã tự gác từng chip một, cửa này chỉ hỏi đúng thứ nó
       muốn hỏi. Bản Python `_ratio_chips` sửa cùng một dòng. */
    function ratioChips(row,dr){
      var out=[];
      if(!LINES.length || !CHIPS || !Object.keys(CHIPS).length) return out;
      var nm=LINES[0], lab=DLBL[nm]||nm, cur=dr[nm+'_cur'], cv=dcov(row,nm,'cur');
      if(cur===null||cur===undefined){
        /* HAI NGUYÊN NHÂN NGƯỢC NHAU THÌ PHẢI LÀ HAI CHUỖI CHỮ. Trước 27/08/2026 cả hai vế cùng
           bắn "chưa đo được chi phí", nên node `Chưa quy được về Platform` in `727,9 tr` rồi ngay
           dưới nói là chưa đo được chi phí — câu chữ nói ngược con số đứng trên nó.
           Đọc THẲNG TỪ `row` xem vế nào vắng, và theo đúng thứ tự mà `ratio()` trả `null`: mẫu số
           rỗng chặn trước, nên nó được hỏi trước. */
        var den=row[PAIRB[nm]+'_cur'];
        var key=(!den && CHIPS.norev) ? 'norev' : 'nocost';
        if(CHIPS[key]) out.push([CHIPS[key],'t3',key]);
        return out;
      }
      /* MÃ LOẠI PHẢI PHÂN BIỆT ĐƯỢC HAI CHIP KHÁC NHAU (tách 05/09/2026). Tới lượt này cả hai
         mã dưới đây TRÙNG với mã của `cardNote`: `cover` ở đó nói độ phủ của CẶP GHÉP HAI KỲ,
         `over` ở đó là `kênh tự báo > cửa hàng` — hai chuyện khác hẳn hai chip này (mẫu số của
         DÒNG TỈ SỐ, và chi vượt doanh thu). Trùng mã thì một dải lọc theo loại sẽ giết nhầm, và
         nó giết trong im lặng: chip mất khỏi mặt node, trang vẫn in đủ số, không phép cộng nào
         sai. Tiền tố `r` = "của dòng tỉ số". */
      if(cv!==null && cv<100 && CHIPS.cover)
        out.push([fill(CHIPS.cover,{name:lab,cover:pct(cv,0)}),
                  cv<TH.cover_min?'t3':'t2','rcover']);
      if(OVER_AT!==undefined && OVER_AT!==null && cur>OVER_AT && CHIPS.over)
        out.push([CHIPS.over,'warn','rover']);
      return out;
    }
    function cardNote(row,dr,f,other,shareTxt,cutd){
      if(isRatio(f)){
        /* CHỈ SỐ ĐANG XEM LÀ MỘT TỈ SỐ CỘNG THÔ CẤP NODE (`%CR_Tổng`, `ARPU`). Nó không có tập
           ghép nên KHÔNG có `n_<tên>_<kỳ>` — đi tiếp xuống dưới thì `n` là `undefined` và câu ra
           thành "kỳ đối chiếu chưa ghép được lát nào", một câu SAI về một ô có đủ số.
           Mẫu số đúng của nó là TOÀN BỘ lát của ô, nên câu nói "n=… lát của ô", không nói "lát
           ghép" — gọi nhầm tên là mời người đọc đi tìm một độ phủ không tồn tại. */
        var chz=[];
        if(overFlag(row,'cur')) chz.push([L.over_warn,'warn','over']);
        ratioChips(row,dr).forEach(function(c){ chz.push(c); });
        return {chips:chz, tpl:'here_ratio', extra:extraLine(row,dr,null,cutd),
                text:fill(TPL.here_ratio||'', {val:mtxt(row,f),
                                               d:mdtxt(f,mdelta(row,f,other),
                                                       mval(row,f,other)),
                                               n:Math.round(row.n_ok||0)})};
      }
      var n=dr['n_'+f+'_'+other], cv=dr['cover_'+f+'_'+other], d=dr['d_'+f+'_'+other];
      var cur=row[f+'_cur'], base=row[BASEF+'_cur'];
      var chips=[], tpl='ok', vals={
        n:n, share:shareTxt||'—', d:signed(d), cover:pct(cv,0),
        abs:fmtAbs(f,dAbs(row,f,other)), val:fmtVal(f,cur), min:fmtVal(BASEF,MINB),
        mix:pct(dval(row,'mix','cur')), lev:vn(dval(row,'lev','cur'),2),
        L_mix:L.paid_share, L_lev:L.organic_per_paid
      };
      /* Bốn tín hiệu của bảng mẫu-mỏng-và-độ-phủ, xếp theo mức nặng. CHIP thì cộng dồn (một ô có
         thể vừa nền nhỏ vừa mẫu mỏng), còn CÂU thì chọn một — thẻ không phải chỗ đọc bốn cảnh báo.
         Chip mang thêm NHÃN LOẠI (phần tử thứ ba) để nơi hiển thị lọc được theo loại thay vì đoán
         theo chuỗi chữ. Node trên sân bỏ chip 'thin' (Leader MKT chốt 25/08/2026); dòng ô-đang-đứng
         ở tab Appendix vẫn in đủ cả bốn loại, nên cảnh báo mẫu mỏng KHÔNG mất khỏi báo cáo.
         NỀN của phép "nền quá nhỏ" khai theo sân (`base_field`): tab UA đo trên Total User, tab
         Business đo trên Revenue — cùng một luật chống nhiễu, hai mẫu số. */
      var small = typeof base==='number' && typeof MINB==='number' && base < MINB;
      if(!n){ chips.push(['không so được','t3','nopair']); tpl='nopair'; }
      else if(small){ chips.push(['nền quá nhỏ','t3','small']); tpl='small'; }
      else if(cv!==null && cv<TH.cover_min){ chips.push(['phủ '+pct(cv,0),'t3','cover']); tpl='cover'; }
      else if(n<=TH.thin_n){ chips.push(['mẫu mỏng · n='+n,'t2','thin']); tpl='thin'; }
      if(n && small && tpl!=='small') chips.push(['nền quá nhỏ','t3','small']);
      if(n && n<=TH.thin_n && tpl!=='thin') chips.push(['mẫu mỏng · n='+n,'t2','thin']);
      if(overFlag(row,'cur')) chips.push([L.over_warn,'warn','over']);
      ratioChips(row,dr).forEach(function(c){ chips.push(c); });
      /* Thẻ đang đứng không có "đóng góp vào lớp" (nó CHÍNH LÀ lớp), nên hai mẫu có {share} có bản
         riêng cho nó — thay vì in một dấu gạch vào giữa câu. */
      var key = (!shareTxt && (tpl==='ok'||tpl==='thin')) ? 'here_'+tpl : tpl;
      return {chips:chips, text:fill(TPL[key],vals), tpl:tpl, extra:extraLine(row,dr,null,cutd)};
    }
    /* Câu của CẢ LỚP tái dùng NGUYÊN luật `blocks.cmp_note`, kể cả ngưỡng 40% "dồn vào một chỗ" /
       "rải trên nhiều chỗ" — và `explore_blocks` đối chiếu ba mẫu này với chính `cmp_note` lúc nạp,
       nên hai bản không thể trôi khỏi nhau mà không ai thấy. */
    function classNote(kids,other,unit){
      var got=kids.filter(function(k){ return k.d; });
      if(!got.length) return esc(TPL.lop_empty);
      var top=got[0];
      var n=Math.round(top.row[BASEF+'_pair_'+other]||0);
      var conc=((top.share||0)>=TPL.lop_thresh) ? TPL.lop_conc_hi : TPL.lop_conc_lo;
      var vals={conc:conc, name:top.label, d:signed(top.d,0,' '+unit), n:n,
                share:pct(Math.abs(top.share||0))};
      /* `fillHtml` chỉ thoát GIÁ TRỊ; thẻ in đậm nằm sẵn trong mẫu nên không bị thoát theo — nhãn
         có ký tự lạ vẫn an toàn mà câu vẫn in đậm đúng chỗ. */
      return fillHtml(top.share ? TPL.lop : TPL.lop_noshare, vals);
    }

    /* ---------------------------------------------------------------- sân node
       Móc DOM (`#<ns>-…`, `button[data-i]`, `button.card[data-d][data-v]`, `.card-num`, `.xnote`)
       là HỢP ĐỒNG với `explore_gate`: cổng bấm thật vào chính những móc này rồi so số với
       `explore.agg`. Đổi tên một móc là cổng mất đường vào và im lặng bỏ qua.

       BA LỚP TRONG SÂN, và thứ tự có lý do: SVG dây vẽ TRƯỚC node trong cùng một lớp thế giới, nên
       dây luôn nằm dưới node mà không cần z-index; cả hai chịu CHUNG một phép biến đổi nên không
       thể lệch nhau khi phóng to. Nút phóng to thu nhỏ nằm NGOÀI lớp thế giới — nằm trong thì
       chính nó cũng bị thu nhỏ và ở mức nhỏ nhất thì bấm không trúng. */
    var elWorld=document.getElementById(ns+'-world'),
        elEdges=document.getElementById(ns+'-edges'),
        elRoots=document.getElementById(ns+'-roots'),
        elMids=document.getElementById(ns+'-mids'),
        elGrid=document.getElementById(ns+'-children'),
        elCrumb=document.getElementById(ns+'-crumbs'),
        elNow=document.getElementById(ns+'-cur'),
        elPicks=document.getElementById(ns+'-picks'),
        elFind=document.getElementById(ns+'-find'),
        elClass=document.getElementById(ns+'-class'),
        elStat=document.getElementById(ns+'-status'),
        elHint=document.getElementById(ns+'-hint');
    var elPane=elWrap.closest('.xpane') || document;
    var elTip=elPane.querySelector('.nvtip'), elRail=elPane.querySelector('.nvrail');
    var CMPINS=[].slice.call(document.querySelectorAll('input[name="x-cmp"]'));
    /* Mã của node gộp — ĐỌC TỪ GÓI NHÚNG (`explore.OTHER_CODE`), không gõ lại ở đây. Gõ lại là mở
       đường cho hai tầng trôi khỏi nhau: bên Python đổi mã cho khỏi đụng một giá trị thật mới xuất
       hiện, còn bên JS vẫn dùng mã cũ và lại đụng đúng chỗ vừa tránh. `leaf_payload` đã chặn mọi va
       chạm giữa mã này với giá trị thật của MỌI chiều (kỳ 2026-07 có sẵn thị trường `Other` và team
       `OTHER` — hai giá trị THẬT, không phải rổ của bộ lọc). */
    var OTHER_CODE=META.other_code;
    var SVGNS='http://www.w3.org/2000/svg';
    var WORLD={w:0,h:0};
    /* BỘ LỌC = TẬP Ô ĐÃ BỎ TICK, khai theo CHIỀU chứ không theo khe — bỏ tick vài nước thì lựa chọn
       đó giữ nguyên khi người đọc bổ sang nhánh khác rồi quay lại.
       KHÔNG nằm trong địa chỉ trang: nó là kính lúp để nhìn, không phải chỗ đang đứng; gửi link cho
       người khác là gửi ĐƯỜNG BỔ, không gửi kính lúp của mình.
       Ô bỏ tick KHÔNG BIẾN MẤT — chúng gộp thành một node `Others`, nên tổng các node con vẫn bằng ô
       cha. Giấu hẳn thì người đọc thấy một bậc cụt mà vẫn tin nó là toàn bộ. */
    var OFF={}, OPENDIM={}, Q={}, REFOCUS=null, SIDEINIT=false;
    function offOf(d){ return OFF[d] || (OFF[d]={}); }
    function isOff(d,code){ return !!offOf(d)[code]; }
    var VIEW={x:24,y:24,k:1}, FITTED=false, DEPTH=-1, LASTW=0, RSZ=null;

    /* BỘ LỌC CỦA MỘT ĐƯỜNG BỔ CHỈ GỒM CÁC BẬC CẮT LÁT. Từ 03/09/2026 đường bổ mang cả bậc ĐỔI
       TRƯỜNG (`remix`/`memix`/`usermix`) và bậc NHÂN TỬ (`driver`) — chúng đổi ĐANG ĐO CÁI GÌ,
       không đổi ĐO TRÊN LÁT NÀO. Nhét chúng vào bộ lọc là gọi `agg({driver:'cr'})`, một khoá không
       lát nào có, và mọi node in dấu `—` mà cả trang vẫn "có số thật". */
    function filtersAt(path,k){
      var f={};
      for(var i=0;i<k;i++) if(isCut(path[i].d)) f[path[i].d]=path[i].v;
      return f;
    }
    function filtersOf(st){ return filtersAt(st.path, st.path.length); }
    /* CHỈ SỐ ĐANG XEM TẠI BẬC `k` — bậc đổi-trường/nhân-tử gần nhất ĐỨNG TRƯỚC nó, hoặc chỉ số của
       lớp 0 nếu chưa có bậc nào như thế. Phát lại một bậc giữa cây phải dùng chỉ số CỦA BẬC ĐÓ,
       không dùng chỉ số cuối đường: đứng ở `Re → Revenue mix: Transfer → Nhân tử: %CR_Tổng` mà vẽ
       lại hàng `Revenue mix` bằng `%CR_Tổng` thì ba node `Transfer/Web/Admob` mang số của một chỉ
       số khác — ba con số đều có thật nên mắt không bắt được. */
    function metricAt(st,k){
      for(var i=k-1;i>=0;i--) if(!isCut(st.path[i].d)) return st.path[i].v;
      return rootOf(st);
    }
    /* CHỈ SỐ CỦA LỚP 0 — suy TỪ ĐƯỜNG BỔ, không cất thêm một khoá vào hash. Bậc đổi-trường/nhân-tử
       đầu tiên trên đường đã nói ra nó mọc từ chỉ số nào: chiều cơ cấu khai `root`, chiều nhân tử
       thì nhánh nào chứa nhân tử ấy khai `root` của nhánh. Nhờ vậy hash giữ nguyên `i` + `p` như
       mọi link đã phát hành, và không có khoá thứ hai nào để trôi. */
    /* MẪU SỐ CỦA ĐỘ DÀY DÂY phải lấy từ TỔNG TRỌNG SỐ CỦA CHÍNH LỚP CON ở bốn tình huống mà trọng
       số node cha KHÔNG cùng thứ nguyên với trọng số node con:
         (1) lớp này là lớp NHÂN TỬ  — con mang |đóng góp| (đồng), cha mang một mức;
         (2) lớp này là lớp SỔ       — con mang số đơn của gói, cha mang một tỉ số;
         (3) chỉ số tại bậc là TỈ SỐ — con mang mẫu số của ô, cha mang tỉ số;
         (4) node cha LÀ node NHÂN TỬ — cha mang |đóng góp|, con mang một mức. Đây là vế MỚI của
             03/09/2026 và là vế duy nhất chưa từng có: không có nó thì `Transfer → Nhân tử →
             User Tổng → Country` vẽ ra 13 sợi dây DÀY BẰNG NHAU, tức độ dày thôi mã hoá gì mà
             không một con số nào trên trang đổi để ai đó thấy.
       Với chiều cắt lát thường thì `Σ trọng số con = trọng số cha`, nên bốn vế này không đổi một
       pixel nào của sân UA. */
    function needPV(st,k,dim){
      var kd=kindOf(dim);
      return kd==='factor' || kd==='book' || isRatio(metricAt(st,k))
             || (k>0 && st.path[k-1] && kindOf(st.path[k-1].d)==='factor');
    }
    /* NODE CHA CỦA MỘT BẬC NHÂN TỬ — nhánh nào chứa nhân tử ấy thì `root` của nhánh đó là node cha
       (`Transfer` cho `users/cr/arppu`, `Web` cho `orders_web/arppu_web`). Đọc từ bảng khai, không
       so tên: thêm một nhánh thứ ba mà quên chỗ này thì câu chuyển vế nói sai node cha. */
    function factorRootOf(s){
      var xd=fdim(s.d);
      if(!xd) return null;
      var br=(xd.branches&&xd.branches.length) ? xd.branches
                                               : [{root:xd.root, parts:xd.parts||[]}];
      for(var k=0;k<br.length;k++) if((br[k].parts||[]).indexOf(s.v)>=0) return br[k].root;
      return null;
    }
    function rootOf(st){
      for(var i=0;i<st.path.length;i++){
        var d=st.path[i].d;
        if(isCut(d)) continue;
        var md=mdim(d);
        if(md) return md.root;
        var fr=factorRootOf(st.path[i]);
        if(fr) return fr;
        return st.i;
      }
      return st.i;
    }
    /* CHIỀU "ĐỔI CHỈ SỐ" đọc từ BẢNG KHAI (`explore_blocks.METRIC_DIMS`), không so chuỗi. Ba mục
       hôm nay: `mix` (Paid–Organic của tab UA), `remix` (cơ cấu doanh thu) và `memix` (cơ cấu chi
       phí) của tab Business. Cả ba KHÔNG cắt lát và KHÔNG thêm một bậc breadcrumb: chúng đổi
       TRƯỜNG đang đọc trên đúng tập lát đang đứng. */
    function mdim(d){ return has(MDIMS,d) ? MDIMS[d] : null; }
    function fdim(d){ return has(FDIMS,d) ? FDIMS[d] : null; }
    function bdim(d){ return has(BDIMS,d) ? BDIMS[d] : null; }
    function udim(d){ return has(UDIMS,d) ? UDIMS[d] : null; }
    /* LOẠI CỦA MỘT CHIỀU, suy TỪ BẢNG KHAI chứ không gõ danh sách mã. Năm bảng khai có tập mã rời
       nhau tuyệt đối (`CUT` · `MDIMS` · `FDIMS` · `BDIMS` · `UDIMS`), nên loại không cần cất vào
       hash: đọc `d` là biết. Một ký hiệu loại thứ hai trong hash là chỗ thứ hai để trôi.
       `usage` HỎI TRƯỚC `cut` — mã của nó không nằm trong `CUT` nên thứ tự này không đổi một kết
       quả nào hôm nay, nhưng nó khai ra ý định: chiều thứ năm là một LOẠI, không phải phần còn lại
       sau khi bốn loại kia đã hỏi xong. Rơi xuống nhánh cuối là đúng hình của lớp lỗi §54. */
    function kindOf(d){
      return bdim(d) ? 'book' : (fdim(d) ? 'factor'
             : (mdim(d) ? 'metric' : (udim(d) ? 'usage'
             : (CUT.indexOf(d)>=0 ? 'cut' : null))));
    }
    function isCut(d){ return CUT.indexOf(d)>=0; }
    /* MỘT CHIỀU `Nhân tử`, BA NHÁNH — nhánh nào mở là do CHỈ SỐ ĐANG XEM quyết định, không do một
       chiều riêng cho từng nhánh (hai dòng cùng tên trong ô chọn là đúng lớp lỗi §36).
         `Transfer` → ba nhân tử (User Tổng × %CR_Tổng × ARPPU)
         `Web`      → HAI nhân tử (Số đơn Web × ARPPU_Web) — nguồn KHÔNG đo user Web
         `Admob`    → khoá, kèm lý do riêng: nó không sinh đơn nào
       Trả `null` nghĩa là "chỉ số đang xem không phải node cha của nhánh nào". */
    function fbranch(xd,i){
      var br=(xd&&xd.branches&&xd.branches.length)
               ? xd.branches : [{root:xd.root, parts:xd.parts||[]}];
      for(var k=0;k<br.length;k++) if(br[k].root===i) return br[k];
      return null;
    }
    /* Danh sách node cha hợp lệ, thành chữ — câu từ chối phải kể ĐỦ, không kể mỗi nhánh đầu:
       "chỉ phân rã được khi đang xem Transfer hoặc Web". */
    function froots(xd){
      var br=(xd&&xd.branches&&xd.branches.length)
               ? xd.branches : [{root:xd.root}];
      return br.map(function(b){ return mlabel(b.root); }).join(' hoặc ');
    }
    function firstFreeDim(st){
      for(var i=0;i<CUT.length;i++) if(!used(st.path,CUT[i])) return CUT[i];
      /* VÒNG QUÉT THỨ HAI — hết chiều CẮT LÁT thì mới tới bốn loại kia, theo đúng thứ tự khai của
         sân. `udim` vào đây cùng ba loại còn lại: bậc sâu nhất mà KHÔNG có lối nào là đúng cái ngõ
         cụt câm §47 đi sửa, mà `Prod Usage` mở được ở mọi ô tra được một dòng nên nó thường là lối
         còn lại cuối cùng. Nó đứng CUỐI danh sách khai của cả ba sân, nên nhánh này không đổi chiều
         mặc định của một bậc nào đang có. */
      for(var j=0;j<DIMS.length;j++)
        if(mdim(DIMS[j][0])||fdim(DIMS[j][0])||bdim(DIMS[j][0])||udim(DIMS[j][0]))
          return DIMS[j][0];
      return CUT[0];
    }
    function dimState(st,filters,d){
      var bv=bdim(d);
      if(bv){
        /* CHIỀU SỔ — sáu lý do khoá, mỗi lý do một câu KHÁC HẲN (xem `PKG_WHY`). Gộp chúng làm
           một là bảo người đọc đi tìm một node không tồn tại: "đứng sai chỉ số" gỡ được bằng một
           cú bấm, còn "sản phẩm này không có sổ" thì không cú bấm nào gỡ.
           `pkgBox` được gọi ở đây chứ không tin bảng khai suông: một chỉ số có tên trong `roots`
           mà nhánh đang đứng không có ô nào trong sổ vẫn phải rơi về câu lý do THẬT. */
        /* Gọi `pkgKids` chứ không `pkgBox`: `pkgBox` dừng ở "có ô nào không", còn phép chia
           còn một cửa nữa — MẪU SỐ CỦA MỘT TRONG HAI KỲ bằng 0 (sổ có ô nhưng kỳ ấy không bán
           được đơn nào). Kiểm bằng `pkgBox` thì chiều MỞ rồi lớp vẽ ra 0 node, tức một bậc rỗng
           không lý do — đúng lớp lỗi "ngõ cụt câm" đã phải sửa ngày 28/08/2026. */
        var pk=pkgKids(bv,filters,st.i,st.c);
        if(pk.box.gap) return {ok:false, why:pkgWhy(bv,pk.box.gap,st.i)};
        return {ok:true, n:pk.kids.length};
      }
      var uv=udim(d);
      if(uv){
        /* CHIỀU THỨ NĂM — ĐỨNG SAU chiều SỔ, TRƯỚC chiều NHÂN TỬ, và chỗ đứng ấy là điều khoản:
           hai chiều đọc-sổ-khác hỏi cùng một câu ("ô này tra được dòng nào không") nên chúng đứng
           cạnh nhau, còn ba chiều còn lại hỏi câu khác hẳn ("chỉ số đang xem có phải node cha của
           phép tách không").
           NÓ KHÔNG HỎI `st.i`. Bốn tỉ số này không tách con số đang xem, nên đứng ở `Spend` hay ở
           `Revenue` thì chúng vẫn là bốn con số ấy — điều kiện mở là DỮ LIỆU. Gắn thêm một điều
           kiện theo chỉ số ở đây là dựng một lời từ chối không có phép đo nào đỡ lưng.
           `usageBox` chạy THẬT phép lấy ô chứ không tin bảng khai suông — cùng lý do đã ghi ở
           nhánh SỔ ngay trên: một chiều "có khai" mà ô đang đứng không tra được dòng nào phải rơi
           về câu lý do THẬT, không mở ra một bậc rỗng không lý do.
           Năm lý do khoá, mỗi lý do một câu KHÁC HẲN (`USAGE_WHY`): gộp chúng làm một là bảo người
           đọc đi tìm một node không tồn tại — "kỳ này chưa có sổ" gỡ được bằng một lệnh, còn "nền
           tảng Web không thuộc vũ trụ này" thì không cú bấm nào gỡ. */
        var ub=usageBox(st,filters);
        if(!ub.ok) return {ok:false, why:ub.why};
        return {ok:true, n:usgNames().length};
      }
      var xd=fdim(d);
      if(xd){
        /* `Transfer = User Tổng × %CR_Tổng × ARPPU` chỉ khép vào `Transfer`, `Web = Số đơn Web ×
           ARPPU_Web` chỉ khép vào `Web`. Đứng trên `ME tổng` mà bổ nhân tử của `Transfer` thì các
           node con cộng lại thành mức đổi của một chỉ số KHÁC — cùng luật với `Paid–Organic`, chỉ
           khó thấy hơn vì node con vẫn hiện ra số có thật. */
        var br=fbranch(xd,st.i);
        if(!br){
          /* HAI CÂU TỪ CHỐI KHÁC HẲN NHAU. `Admob` không phải "đứng sai chỗ" — nó KHÔNG CÓ phép
             phân rã nào tồn tại, vì nó không sinh một đơn nào. Dùng chung một câu là bảo người đọc
             đi tìm một node không có. */
          var lk=(xd.locked||{})[st.i];
          if(lk) return {ok:false, why:fill(CFG.why[lk],{name:mlabel(st.i)})};
          return {ok:false, why:fill(CFG.why[xd.why_key],{name:froots(xd)})};
        }
        /* Chiều VẪN HỢP LỆ khi một nhân tử không đủ điều kiện loga — node của nó in `—` kèm lý do
           cụ thể, và đó là thông tin. Chỉ khoá khi ô không có lấy một trường nào của phép phân rã:
           lúc đó không có gì để nói, kể cả lý do. */
        var rr=agg(filters,null,AG(st)), any=false;
        (br.parts||[]).forEach(function(f){
          fInputs(f).forEach(function(x){ if(typeof rr[x+'_cur']==='number') any=true; });
        });
        if(!any) return {ok:false, why:CFG.why[xd.none_key]};
        return {ok:true, n:(br.parts||[]).length};
      }
      var md=mdim(d);
      if(md){
        /* Paid + Organic = Total, nên phép tách này CHỈ hợp lệ khi chỉ số đang xem là Total User.
           Đứng trên Paid User mà vẫn tách ra Paid/Organic thì hai node con cộng lại LỚN HƠN node
           cha — cây nói một điều số học sai, mà cả hai con số đều có thật nên mắt không bắt được.
           Cùng luật đó cho `Revenue mix` (chỉ khi đang xem Revenue) và `Cost mix` (chỉ khi đang
           xem ME tổng). Muốn xem một cấu phần thì bấm chính node của nó, đó mới là chỗ đổi chỉ số. */
        if(st.i!==md.root) return {ok:false, why:fill(CFG.why[md.why_key],{name:mlabel(md.root)})};
        var r=agg(filters,null,AG(st)), any=false, mps=scopeParts(st,md);
        mps.forEach(function(f){ if(typeof r[f+'_cur']==='number') any=true; });
        if(!any) return {ok:false, why:CFG.why[md.none_key]};
        return {ok:true, n:mps.length};
      }
      if(used(st.path,d)) return {ok:false, why:CFG.why.used};
      var vals=dimValues(filters,d);
      if(!vals.length) return {ok:false, why:CFG.why.empty};
      if(vals.length<2) return {ok:false, why:fill(CFG.why.one,{name:labelOf(d,vals[0].code)})};
      return {ok:true, n:vals.length};
    }

    /* LỐI ĐI TIẾP CỦA MỘT CHIỀU ĐANG KHOÁ — vế thứ hai của luật "ngõ cụt phải nói ra nó là ngõ
       cụt" (Leader MKT chốt 03/09/2026): **và nói ra lối còn lại nếu có**.
       Một chiều đổi-chỉ-số hay chiều nhân tử chỉ khoá vì MỘT lý do người đọc gỡ được: chỉ số đang
       xem không phải node cha của phép tách. Cái đó đổi bằng đúng một cú bấm vào hàng node gốc, và
       ĐƯỜNG BỔ GIỮ NGUYÊN — `go` chép `st.path` chứ không xoá. Đo ở node Leader dừng lại
       (kỳ 2026-07 · `cat:ZH!prod:HA!mkt:VN!plat:iOS` · `iOS` 110.842): bấm `Revenue` xong `path`
       vẫn đủ bốn bậc và `Revenue mix` mở ra `Transfer 1.138,4 tr` · `Web —` · `Admob 86,5 tr`.
       BA LUẬT CỦA HÀM NÀY:
         · **sinh từ BẢNG KHAI** — `root` và `parts` đọc thẳng từ `METRIC_DIMS` / `FACTOR_DIMS`
           (`branches` cho chiều nhân tử), không gõ tay một tên chỉ số nào. Đục một chiều khỏi bảng
           khai thì câu ngắn đi đúng một mục;
         · **không tin bảng khai suông** — mỗi ứng viên đi qua CHÍNH `dimState` với chỉ số giả
           định, nên một `root` mà ô đang đứng không có số vẫn rơi về danh sách khoá kèm lý do
           thật, chứ không thành một lời hứa suông;
         · **chỉ nhận `root` NẰM TRONG HÀNG NODE GỐC** — hàng đó luôn trên màn hình nên câu "đổi
           chỉ số sang X" là một cú bấm có thật. `Web` không phải node gốc (nó mở ra qua chính
           `Revenue mix`), nên nhánh Web của chiều `Nhân tử` không được rao là lối đi tiếp: chiều
           `Revenue mix` đã có mục riêng, và đi qua nó là tới. */
    function openWays(st,filters,d,dname){
      var md=mdim(d), xd=fdim(d), out=[];
      var brs = xd
        ? ((xd.branches&&xd.branches.length) ? xd.branches : [{root:xd.root, parts:xd.parts||[]}])
        : (md ? [{root:md.root, parts:md.parts||[]}] : []);
      brs.forEach(function(br){
        if(!br || br.root===st.i || ROOTKEYS.indexOf(br.root)<0) return;
        var alt={i:br.root, c:st.c, path:st.path.slice(), pend:null, on:st.on, g:st.g.slice()};
        if(!dimState(alt,filters,d).ok) return;
        /* CẮT DANH SÁCH THÌ ĐẾM PHẦN BỊ CẮT. `Cost mix` bổ ra bảy khoản chi; in đủ bảy làm câu
           gợi ý dài 470 ký tự ở đúng chỗ người đọc đang liếc tìm lối ra. Trần đọc từ bảng khai
           (`NODIM_OPEN_MAX`), không gõ số vào đây. */
        var pl=(br.parts||[]).map(mlabel), cap=CFG.nodim_open_max||pl.length;
        var ptxt = pl.length>cap
          ? fill(CFG.nodim_open_more,{list:pl.slice(0,cap).join(' · '), n:pl.length-cap})
          : pl.join(' · ');
        out.push(fill(CFG.nodim_open_one,{
          metric:mlabel(br.root), dim:dname, parts:ptxt}));
      });
      return out;
    }

    /* CỘNG HAI HÀNG GỘP. Mọi khoá trong hàng của `agg` đều là TỔNG hoặc ĐẾM — cả hai đều cộng
       được — nên cộng hàng của n ô cho ra ĐÚNG hàng mà `agg` trả về nếu gộp thẳng n ô đó. Nhờ vậy
       node `Others` không cần một đường số thứ hai: nó là chính những hàng đã được cổng đối soát,
       cộng lại. (Không cộng được thì phải thêm nhánh "lọc theo TẬP" vào `agg`, tức thêm một đường
       mã mà cổng chưa soi.) */
    function sumRows(rows){
      var out={};
      rows.forEach(function(r){
        for(var k in r) if(has(r,k)) out[k]=(out[k]||0)+r[k];
      });
      return out;
    }

    /* TÁCH một bậc thành [ô được tick] + [node Others gộp phần còn lại].
       `mustCode` là ô đang nằm trên đường bổ: luôn được giữ riêng, dù có bị bỏ tick — gộp nó vào
       Others là tự cắt mất chỗ mình đang đứng. */
    /* `pRow` là hàng gộp của Ô CHA, không phải một con số `net` dựng sẵn: khi chỉ số đang xem là
       một TỈ SỐ thì rổ `Others` phải tính lại Mix-vs-Rate của chính nó, mà phép đó cần MẪU SỐ của ô
       cha ở cả hai kỳ. Cộng mix của từng ô lại KHÔNG ra mix của rổ (mix không cộng được), nhưng
       `mix + rate` thì cộng được — nên tổng vẫn khít và rổ vẫn là một phép Mix-vs-Rate đúng ở cấp
       nhóm. */
    function splitKids(kids,dim,other,metric,pRow,mustCode){
      var net=mdelta(pRow,metric,other);
      var on=[], off=[];
      kids.forEach(function(kd){
        if(isOff(dim,kd.code) && kd.code!==mustCode) off.push(kd); else on.push(kd);
      });
      if(!off.length) return {list:on, total:kids.length, shown:on.length, merged:0};
      var row=sumRows(off.map(function(k){ return k.row; })), dr=derive(row,AC());
      var mr=isRatio(metric) ? mrOne(row,pRow,metric,other) : null;
      var d=mr ? mr.sum : dAbs(row,metric,other);
      on.push({code:OTHER_CODE, label:CFG.other_label, row:row, dr:dr, field:metric, d:d, mr:mr,
               share:(d&&net)?d/net*100:null, n:off.reduce(function(a,k){ return a+(k.n||0); },0),
               other:true, merged:off.length, cutd:[]});
      return {list:on, total:kids.length, shown:on.length-1, merged:off.length};
    }

    /* Nhóm gộp nguồn ĐANG BẬT của một chiều cơ cấu. Ô tick không phải bộ lọc: nó đổi node LÀ CÁI
       GÌ, không đổi CÁI GÌ ĐƯỢC HIỆN RA — nên nó nằm trong hash (`g=`) chứ không nằm trong chip
       đếm `{k}/{n} ô`. Gửi link cho sếp mà node `Transfer` tách trở lại thành hai node là gửi một
       trang khác trang mình đang nhìn. */
    function mergeOn(dim){
      return GROUPS.filter(function(g){ return g.dim===dim && STATE.g.indexOf(g.code)>=0; });
    }
    /* NHÓM ĐANG BẬT phải đi theo MỌI lượt gộp của phép vẽ, không riêng lượt dựng chiều cơ cấu.
       Bấm node `Transfer` là đặt chỉ số đang xem thành `transfer` — một TRƯỜNG ẢO chỉ tồn tại khi
       `agg` được đưa bảng nhóm. Không đưa thì bổ tiếp theo Country cho ra 13 node in dấu `—`, mà
       cả 13 đều "có thật" nên mắt không bắt được là trang vừa mất một chỉ số.
       `aggAll` (oracle của cổng) KHÔNG BAO GIỜ nhận tham số này, nên hàng nó trả về vẫn độc lập
       hoàn toàn với ô tick. */
    /* PHẠM VI ĐI CHUNG MỘT CỬA VỚI NHÓM GỘP, và đó là lý do không phải sửa tám chỗ gọi `agg`.
       Cả hai là "dựng lại một trường ở tầng lá"; khác nhau ở NGHĨA (gộp = phép kiểm, hai đường một
       số · phạm vi = phép hạn chế, cố ý ra số khác) chứ không khác ở cơ chế cộng. */
    function scopeOf(st){
      /* `STATE` chưa có lúc mount (nhãn được tra khi dựng bảng `L`), nên mức lùi là MÃ MẶC ĐỊNH —
         đúng phạm vi mà trang mở ra, không phải `all`. */
      var cur=st || (typeof STATE!=='undefined' ? STATE : null);
      var code=(cur && cur.s) || SCOPE_DEF;
      for(var i=0;i<SCOPES.length;i++) if(SCOPES[i].code===code) return SCOPES[i];
      return null;
    }
    /* Nhóm dựng lại `re` của phạm vi đang chọn — RỖNG ở `all`: phạm vi đầy đủ đọc TRƯỜNG đã lưu,
       còn cộng lại ba mảnh ở tầng lá là đường đọc THỨ HAI tới cùng con số. Hai đường độc lập thì
       mới so được với nhau. */
    function scopeGroup(st){
      var s=scopeOf(st);
      if(!s || !s.parts || !s.parts.length || s.code==='all') return [];
      return [{code:s.field, parts:s.parts, label:mlabel(s.field), scope:true}];
    }
    function AG(st){
      return GROUPS.filter(function(g){ return (st||STATE).g.indexOf(g.code)>=0; })
                   .concat(scopeGroup(st));
    }
    function AC(st){ return AG(st).map(function(g){ return g.code; }); }
    /* CÁC MẢNH CÒN LẠI của phạm vi đang chọn — dùng để lọc `parts` của chiều `Revenue mix`. Không
       lọc thì bậc ấy vẫn in ra `Admob` trong khi node cha đã bỏ nó: Σ node con LỚN HƠN node cha,
       và đó là luật gốc của cả sân node. KHÔNG sửa `METRIC_DIMS` — bảng khai là hợp đồng, không
       phải một biến trạng thái. */
    function scopeParts(st,md){
      var s=scopeOf(st), ps=md.parts||[];
      if(!s || s.code==='all' || md.root!==s.field) return ps;
      return ps.filter(function(f){ return s.parts.indexOf(f)>=0; });
    }
    /* Những mảnh BỊ BỎ — trang phải NÓI RA chúng, không để chúng biến mất im lặng. */
    function scopeDropped(st,root){
      var s=scopeOf(st);
      if(!s || s.code==='all' || root!==s.field) return [];
      var full=(MDIMS[SCOPE_MIX] && MDIMS[SCOPE_MIX].parts) || [];
      return full.filter(function(f){ return s.parts.indexOf(f)<0; });
    }
    function groupOf(code){
      for(var i=0;i<GROUPS.length;i++) if(GROUPS[i].code===code) return GROUPS[i];
      return null;
    }

    function kidsOf(st,filters,dim){
      var other=st.c, out=[], cutd=Object.keys(filters);
      var bv=bdim(dim);
      if(bv){
        /* MỖI GÓI MỘT NODE, đo trên SỔ chứ không trên tập lát — nhưng `row`/`dr` vẫn là hàng gộp
           của ô đang đứng, đúng như node nhân tử: mặt node cần chúng để biết `n` và để `sevOf`
           có chỗ đọc, còn con số in ra thì lấy từ `mr` (đơn giá + hai phần).
           `leaf:true` — gói là bậc SÂU NHẤT của sổ: sổ không có chiều nào dưới gói, và bấm vào nó
           cũng không đổi chỉ số (một gói không phải một chỉ số). Nói ra bằng cờ chứ không để cú
           bấm im lặng không làm gì. */
        var one=agg(filters,null,AG(st)), od=derive(one,AC(st));
        var pk=pkgKids(bv,filters,st.i,other);
        pk.kids.forEach(function(k){
          out.push({code:k.code, label:k.label, row:one, dr:od, field:st.i, leaf:true,
                    mr:k.mr, d:k.mr.sum, share:(k.mr.sum&&pk.d)?k.mr.sum/pk.d*100:null,
                    n:1, w:k.w, cutd:cutd});
        });
        out.sort(function(a,b){ return Math.abs(b.d||0)-Math.abs(a.d||0); });
        return out;
      }
      var uv=udim(dim);
      if(uv){
        /* BỐN NODE LÁ, THEO ĐÚNG `usage.order` — và KHÔNG xếp lại theo độ lớn như mọi lớp khác.
           Thứ tự ấy là lời chốt của Leader MKT (*Retention D1, D7, DAU/MAU, Session/AU*), không
           phải một khẩu vị: xếp theo |Δ| thì cùng một ô đọc ra hai thứ tự ở hai kỳ đối chiếu, và
           mắt phải đi tìm lại dòng mình vừa đọc.
           `share:null` và `w:0` — KHÔNG CÓ TỈ TRỌNG ĐỂ KHOE. Bốn tỉ số không cộng lại thành gì nên
           không ô nào chiếm "bao nhiêu phần" của ô cha; dây nối vì vậy mảnh đều, và đó là câu trả
           lời ĐÚNG chứ không phải một phép mã hoá chết. `needPV` cố ý KHÔNG nhận chiều này: đẩy
           mẫu số về tổng trọng số của lớp thì bốn sợi dây dày bằng nhau vì một lý do khác hẳn, và
           lúc đó độ dày trông như đang nói một điều gì đó.
           `row`/`dr` vẫn là hàng gộp của ô đang đứng, đúng như node nhân tử: mặt node cần chúng để
           `sevOf` có chỗ đọc — và nó đọc ra `undefined` nên node tô TRUNG TÍNH, đúng ý (xem
           `nodeBox`). Một hàng gộp cho cả bốn node, không gọi `agg` bốn lần. */
        var ub=usageBox(st,filters);
        if(!ub.ok) return out;
        var oneU=agg(filters,null,AG(st)), odU=derive(oneU,AC(st));
        /* Chỉ số kỳ đọc từ `meta.usage.periods`, KHÔNG gõ `pop→1, yoy→2` — cùng bẫy đã ghi ở
           `pkgKids`: sáu số của một ô xếp theo đúng thứ tự ấy, và một ngày thứ tự đổi thì bản gõ
           cứng lặng lẽ đọc nhầm kỳ mà mọi con số vẫn "có thật". */
        var PPU=USG.periods||['cur','pop','yoy'];
        var iu1=PPU.indexOf('cur'), iu0=PPU.indexOf(other);
        usgNames().forEach(function(nm){
          out.push({code:nm, label:mlabel(nm), row:oneU, dr:odU, field:nm,
                    usage:true, leaf:true, leafWhy:CFG.usage_leaf_why,
                    uv:{cur:usgVal(ub.cells,nm,iu1), ref:usgVal(ub.cells,nm,iu0)},
                    d:null, share:null, w:0,
                    n:Math.round(oneU.n_ok||0), cutd:cutd});
        });
        return out;
      }
      var xd=fdim(dim);
      if(xd){
        /* BA NODE NHÂN TỬ đo trên ĐÚNG tập lát đang đứng — một hàng gộp cho cả ba, cùng lý do như
           chiều cơ cấu: gọi `agg` ba lần là mở đường cho ba con số lệch nhau.
           `d` của node là ĐÓNG GÓP VÀO ΔRe (không phải mức đổi của chính nhân tử), và `share` là
           phần trăm của ΔRe — nhờ vậy sắc độ node, độ dày dây và chip đóng góp dùng nguyên bộ máy
           sẵn có, không có một thang mã hoá thứ hai. */
        var one=agg(filters,null,AG(st)), od=derive(one,AC(st));
        var LM=lmdi(one,other,fbranch(xd,st.i)||xd);
        LM.parts.forEach(function(p){
          out.push({code:p.f, label:mlabel(p.f), row:one, dr:od, field:p.f, factor:true,
                    lm:p, d:p.contrib, share:p.pct, root:xd.root,
                    n:Math.round(one.n_ok||0), cutd:cutd});
        });
        return out;
      }
      var md=mdim(dim);
      if(md){
        /* KHÔNG cắt lát: các node dưới đây đo trên ĐÚNG tập lát đang đứng, chỉ đổi TRƯỜNG. Vì vậy
           chúng dùng chung MỘT hàng gộp — gọi `agg` nhiều lần là mở đường cho hai con số lệch nhau.
           Nhóm gộp nguồn cộng ngay trong lượt gộp đó (`extra`), nên `Σ node con = node cha` vẫn
           khít tuyệt đối ở CẢ HAI trạng thái của ô tick, và payload không đổi một byte. */
        /* PHẠM VI ĐI CÙNG cả ở lượt gộp của chiều cơ cấu — nếu không, node cha đọc `Re` theo phạm
           vi còn hàng con đọc một `Re` khác, và mọi số dẫn xuất có mẫu số `Re` trên hàng con sẽ
           chia cho một con số không có trên trang. */
        /* HAI DANH SÁCH KHÁC NHAU, và trộn chúng là một lỗi đã đo: `gs` là NHÓM GỘP của chính
           chiều này (nó quyết định node nào bị gom lại thành một node), còn phạm vi chỉ dựng lại
           TRƯỜNG ở tầng lá cho phép cộng. Đưa phạm vi vào `gs` thì vòng `taken` bên dưới gom cả
           `transfer` lẫn `web` về một node mang mã `re` — bậc `Revenue mix` in ra ĐÚNG MỘT node
           tên `Revenue`, tức mất trọn cây ba nhánh. */
        var gs=mergeOn(dim), codes=gs.map(function(g){return g.code;});
        var one=agg(filters,null,gs.concat(scopeGroup(st))), od=derive(one,codes);
        var taken={}, seen={};
        gs.forEach(function(g){ g.parts.forEach(function(p){ taken[p]=g.code; }); });
        scopeParts(st,md).forEach(function(f){
          var gc=taken[f];
          if(gc){
            if(seen[gc]) return;
            seen[gc]=1;
            out.push({code:gc, label:mlabel(gc), row:one, dr:od, field:gc,
                      d:dAbs(one,gc,other), share:null, n:Math.round(one.n_ok||0),
                      cutd:cutd, mixField:true});
            return;
          }
          out.push({code:f, label:mlabel(f), row:one, dr:od, field:f,
                    d:dAbs(one,f,other), share:null, n:Math.round(one.n_ok||0),
                    cutd:cutd, mixField:true});
        });
        return out;
      }
      var gx=AG(st), cx=AC(st);
      var parent=agg(filters,null,gx), net=mdelta(parent,st.i,other);
      /* BỔ MỘT TỈ SỐ THEO MỘT CHIỀU CẮT LÁT thì phép cộng đổi: mức đổi của tỉ số tách thành CƠ CẤU
         và ĐƠN GIÁ trên từng ô (Mix-vs-Rate), chứ không phải hiệu hai tổng. Đây là nhánh khiến ba
         node nhân tử "bổ tiếp được" — không có nó thì bấm vào `%CR_Tổng` xong bổ theo Country cho
         ra 13 node in dấu `—`, mà cả 13 đều trông có thật. */
      var ratio=isRatio(st.i);
      dimValues(filters,dim).forEach(function(v){
        var f={};
        for(var k in filters) if(has(filters,k)) f[k]=filters[k];
        f[dim]=v.code;
        var r=agg(f,null,gx);
        var mr=ratio ? mrOne(r,parent,st.i,other) : null;
        var d=mr ? mr.sum : dAbs(r,st.i,other);
        out.push({code:v.code, label:v.label, row:r, dr:derive(r,cx), field:st.i, d:d, mr:mr,
                  share:(d&&net)?d/net*100:null, n:v.n, cutd:Object.keys(f)});
      });
      out.sort(function(a,b){
        return (Math.abs(b.d||0)-Math.abs(a.d||0)) ||
               ((mval(b.row,st.i,'cur')||0)-(mval(a.row,st.i,'cur')||0));
      });
      return out;
    }

    /* ---------------------------------------------------------------- phép kéo và phóng
       `translate` rồi `scale` trên MỘT lớp: mọi toạ độ trong bài toán xếp cây là toạ độ THẾ GIỚI,
       và chỉ có đúng một chỗ đổi chúng sang toạ độ màn hình. Trộn hai hệ toạ độ là cách chắc chắn
       nhất để dây và node trôi khỏi nhau ở mức phóng to nào đó mà không ai thử tới.
       CHIỀU CAO SÂN = chỗ trống thật còn lại của khung nhìn, đo sau khi trang đã dựng. `vh` cứng
       không dùng được: đầu trang cao thấp khác nhau tuỳ độ dài câu nhận định của kỳ, và trên máy
       có thanh công cụ trình duyệt cao thì mép dưới sân bị đẩy khuất. */
    function sizeCanvas(){
      if(!visible()) return;
      var top=elWrap.getBoundingClientRect().top;
      var h=Math.max(340, Math.round((window.innerHeight||700)-top-18));
      if(elWrap.style.height!==h+'px') elWrap.style.height=h+'px';
    }
    function applyView(){
      elWorld.style.transform='translate('+VIEW.x.toFixed(2)+'px,'+VIEW.y.toFixed(2)+'px) scale('
        +VIEW.k.toFixed(4)+')';
    }
    function clampK(k){ return Math.max(0.28, Math.min(2.4, k)); }
    function viewBox(){ return elWrap.getBoundingClientRect(); }
    function span(axis){
      /* Giới hạn KÉO. Cây nhỏ hơn khung thì VẪN kéo được — khoá cứng nó ở giữa thì người đọc
         kéo mà không thấy gì nhúc nhích và kết luận sân bị hỏng (đã bị cổng (10) bắt đúng thế).
         Ràng buộc thật là KHÔNG ĐƯỢC KÉO MẤT CÂY: luôn giữ lại trong khung ít nhất 55% bề đó. */
      var r=viewBox(), size=(axis==='x'?WORLD.w:WORLD.h)*VIEW.k,
          room=(axis==='x'?r.width:r.height);
      if(!size) return [0,0];
      var keep=Math.min(size,room)*0.55;
      return [keep-size, room-keep];
    }
    function tight(axis){
      /* Giới hạn cho CON LĂN, chặt hơn hẳn: chỉ đẩy cây khi thật sự có phần nằm ngoài khung. Không
         thì `null` — và con lăn được trả lại cho trang, vì dưới sân còn phần cách đọc và chân trang.
         Nhốt con lăn trong một khung cao 72vh là cách chắc chắn để người đọc không xuống được. */
      var r=viewBox(), size=(axis==='x'?WORLD.w:WORLD.h)*VIEW.k,
          room=(axis==='x'?r.width:r.height);
      if(!size || size<=room) return null;
      return [room-size-16, 16];
    }
    function clampView(){
      var bx=span('x'), by=span('y');
      VIEW.x=Math.max(bx[0],Math.min(bx[1],VIEW.x));
      VIEW.y=Math.max(by[0],Math.min(by[1],VIEW.y));
    }
    function zoomAt(cx,cy,f){
      var k2=clampK(VIEW.k*f);
      if(k2===VIEW.k) return;
      VIEW.x=cx-(cx-VIEW.x)*(k2/VIEW.k);
      VIEW.y=cy-(cy-VIEW.y)*(k2/VIEW.k);
      VIEW.k=k2;
      clampView(); applyView();
    }
    function zoomStep(f){ var r=viewBox(); zoomAt(r.width/2, r.height/2, f); }
    /* KHUNG NHÌN AN TOÀN = khung nhìn TRỪ dải thanh `Current flow` chiếm.
       VÌ SAO PHẢI CÓ (đo 28/08/2026, và đây là lỗi thứ ba của lượt vá): `.nvrail` có `z-index:8`
       và nền gần đục, nó phủ LÊN `#uab-world` — mà mọi phép canh khung (`fit` · `focusPair` ·
       `ensure`) lại canh theo TOÀN BỘ khung nhìn, tức chúng có quyền đặt một node xuống ngay dưới
       thanh. Đo trên đúng đường Leader đi: node `Team Hanzii` nằm dưới sidebar, cú bấm chuột thật
       HẾT GIỜ 30 giây và `elementFromPoint` tại tâm node trả về `.nvchecks`; chỉ còn dải mép phải
       28px (1440×900) / 103px (988×596) là bấm trúng.
       Chừa chỗ ở PHÉP CANH thì node không bao giờ bị đặt vào đó ngay từ đầu — `avoidRail` chỉ còn
       là chốt cửa cuối, không phải chỗ sửa hậu quả. */
    function safeBox(){
      var r=viewBox(), q=railRect(), left=0;
      if(q && q.b>0 && q.t<r.height) left=Math.max(0, q.rt+12);
      return {left:left, width:Math.max(160, r.width-left), height:r.height};
    }
    function fitK(){
      var r=viewBox(), sb=safeBox();
      if(!WORLD.w||!WORLD.h||!r.width) return 0;
      return clampK(Math.min((sb.width-56)/WORLD.w,(r.height-56)/WORLD.h,1.1));
    }
    function fit(){
      var r=viewBox(), sb=safeBox();
      if(!WORLD.w||!WORLD.h||!r.width) return;
      VIEW.k=fitK();
      VIEW.x=sb.left+(sb.width-WORLD.w*VIEW.k)/2;
      VIEW.y=(r.height-WORLD.h*VIEW.k)/2;
      clampView(); applyView();
    }
    function focusPair(levels){
      /* Bậc sâu: KHÔNG canh cả cây (thu nhỏ xuống dưới 0,62 là chữ trong node hết đọc được), mà đưa
         node CHA lên gần ĐỈNH khung rồi canh giữa theo bề ngang của chính nó. Người đọc thấy đúng
         cặp "chỗ mình đứng → hàng con ngay bên dưới"; các bậc trên trôi lên trên và vẫn kéo lại
         được, còn đường đi đầy đủ thì đã nằm ở thanh đường-đang-đứng. */
      var r=viewBox(), sb=safeBox(), k=VIEW.k,
          last=levels[levels.length-1], up=levels[levels.length-2];
      var pn=up ? up.nodes[Math.max(0,up.sel)] : (last?last.nodes[0]:null);
      if(!pn||!last) return;
      /* Canh giữa theo KHUNG AN TOÀN, không theo cả khung nhìn — canh theo cả khung thì ở khổ hẹp
         node cha rơi đúng dưới thanh `Current flow`. */
      VIEW.x = sb.left + sb.width/2 - (pn.x+pn.w/2)*k;
      /* Cây đổ xuống nên chiều CAO thường vừa khung trong khi chiều NGANG thì không (13 ô một hàng).
         Vừa khung theo chiều cao thì canh giữa cả cây — bản đầu đẩy node cha lên 16% và để trống nửa
         dưới sân, đúng loại khoảng trống làm trang trông như bị lỗi. */
      var fullH=WORLD.h*k;
      VIEW.y = (fullH<=r.height-40) ? (r.height-fullH)/2
                                    : r.height*(r.height<520?0.05:0.16)-pn.y*k;
      clampView(); applyView();
    }
    /* THANH ĐIỀU KHIỂN NỔI KHÔNG ĐƯỢC ĐÈ LÊN HÀNG NODE GỐC. Thanh `Current flow` neo góc trên-trái
       của sân và nền của nó gần như đục (`bg` 88%), nên node nằm dưới nó là node KHÔNG ĐỌC ĐƯỢC.
       Ở 1440px không bao giờ chạm nhau; ở 390×780 thì có: thanh của sân Business cao 260px (nó có
       thêm khối `Merge`) và đo thật đã phủ 36% node gốc `Revenue` KỂ CẢ CON SỐ, trong khi thanh
       của sân UA cao 145px nên phủ 0%. Tức đây không phải "hành vi có sẵn của sân", mà là hệ quả
       của việc thanh dài thêm.
       Đẩy XUỐNG chứ không đẩy sang phải: thanh neo bên trái và hàng gốc thì canh giữa, nên đẩy
       ngang sẽ hất đuôi hàng ra khỏi khung, còn đẩy dọc chỉ tốn phần sân trống phía dưới. Phép
       dịch đi qua `clampView()` như mọi phép dịch khác nên không kéo mất cây. */
    function railRect(){
      if(!elRail || !elRail.offsetParent) return null;
      var rr=elRail.getBoundingClientRect(), r=viewBox();
      if(!rr.width || !rr.height) return null;
      return {l:rr.left-r.left, t:rr.top-r.top, rt:rr.right-r.left, b:rr.bottom-r.top};
    }
    /* PHẦN ĐÈ CÒN LẠI, ĐO TRÊN MỌI NODE CỦA MỌI BẬC — không riêng hàng node gốc.
       Bản trước chỉ soi `levels[0]`, nên node của các bậc SÂU (chỗ Leader thật sự bấm: `Team
       Hanzii`) không được soi lấy một lần. Ô chọn chiều (`.nvpick`) cũng vào phép soi: nó là điều
       khiển duy nhất mở ra bậc tiếp theo, nằm dưới thanh thì cả nhánh đó câm. */
    function railOverlap(levels){
      var q=railRect();
      if(!q) return null;
      var r=viewBox(), k=VIEW.k, rx=0, ry=0;
      function hit(x0,y0,x1,y1){
        if(x1>q.l && x0<q.rt && y1>q.t && y0<q.b){
          rx=Math.max(rx, q.rt+10-x0);
          ry=Math.max(ry, q.b+10-y0);
        }
      }
      (levels||[]).forEach(function(lv){
        lv.nodes.forEach(function(nd){
          hit(nd.x*k+VIEW.x, nd.y*k+VIEW.y, (nd.x+nd.w)*k+VIEW.x, (nd.y+nd.h)*k+VIEW.y);
        });
      });
      if(elPicks) [].slice.call(elPicks.querySelectorAll('.nvpick')).forEach(function(e){
        if(e.style.display==='none') return;
        var b=e.getBoundingClientRect();
        if(!b.width||!b.height) return;
        hit(b.left-r.left, b.top-r.top, b.right-r.left, b.bottom-r.top);
      });
      return (rx>0||ry>0) ? {x:rx, y:ry} : null;
    }
    /* THU THANH VỀ MỘT NHÃN / MỞ LẠI. Trả về `true` khi trạng thái ĐỔI — bên gọi phải đo lại
       `railRect()` sau đó, vì hộp của thanh vừa nhỏ đi. */
    function railTuck(on){
      if(!elWrap) return false;
      var had=elWrap.classList.contains('railtuck');
      if(had===!!on) return false;
      elWrap.classList.toggle('railtuck', !!on);
      return true;
    }
    /* MỞ LẠI THANH TRƯỚC MỖI LƯỢT VẼ — và cố ý đặt NGOÀI `avoidRail`.
       Thứ tự là điều khoản: `fit`/`focusPair` canh cây theo `safeBox()`, mà `safeBox` đọc bề ngang
       THẬT của thanh. Nếu thanh còn đang thu từ lượt trước thì cây được canh vào một khung an toàn
       RỘNG HƠN sự thật, rồi thanh mở lại và phủ đúng phần vừa được canh vào — tức phép sửa tự sinh
       ra lại đúng cái lỗi nó đang chữa. Mở trước, đo sau.
       Đặt ngoài `avoidRail` còn giữ cho phép đục lỗ G12 còn răng: G12 xoá đúng dòng gọi
       `avoidRail(levels)` rồi đòi cổng kêu "node bị che". Nếu phép thu nằm ngoài cùng với phép mở
       thì xoá dòng đó vẫn còn thu — cổng im, và một phép đục lỗ chết lặng lẽ. */
    function railOpen(){ railTuck(false); }
    /* BẤM VÀO NHÃN ĐANG THU LÀ MỞ LẠI. Không có nút mới nào được thêm vào DOM: cả thanh khi đang
       thu CHÍNH LÀ cái nút (`cursor:pointer`, nhãn mang dấu ▸), nên không đẻ thêm một điều khiển
       chỉ hiện ở một trạng thái — thứ mà người đọc gặp một lần rồi không tìm lại được.
       Mở bằng tay KHÔNG bị lượt vẽ sau đó thu lại ngay: `avoidRail` chỉ chạy khi trang vẽ lại, mà
       trang chỉ vẽ lại khi người đọc bấm một node hay đổi một bộ lọc — tức đúng lúc chỗ đứng đã
       khác và câu hỏi "thanh có che node nào không" phải được hỏi lại từ đầu. */
    if(elRail) elRail.addEventListener('click', function(e){
      if(!elWrap.classList.contains('railtuck')) return;
      e.preventDefault(); e.stopPropagation();
      railOpen();
    }, true);
    function avoidRail(levels){
      if(!levels || !levels.length) return;
      /* HAI BẬC. Bậc 1 — ĐẨY SANG PHẢI TRƯỚC, xuống dưới sau: thanh neo MÉP TRÁI và cao tới 38%
         sân ở khổ hẹp, nên đẩy xuống phải đẩy cả cây đi qua hết chiều cao của thanh — cây tụt khỏi
         khung. Đẩy ngang chỉ tốn đúng bề ngang của thanh (216px). Chỉ khi phép kẹp (`clampView`)
         không cho dịch ngang thêm nữa mới đổi sang đẩy dọc, và lặp tối đa ba lượt để không có vòng
         vô tận.
         Bậc 2 — THU THANH VỀ MỘT NHÃN. Chỉ chạy khi bậc 1 đã hết đường, vì bậc 1 giữ được thanh
         nguyên vẹn còn bậc 2 thì phải nhường chỗ. Vì sao bậc 1 KHÔNG BAO GIỜ đủ một mình: hàng ô ở
         bậc sâu rộng gấp mấy lần sân, nên đẩy cây sang phải để cứu ô đang bị che sẽ kéo một ô KHÁC
         (vốn ngoài mép trái) vào đúng cột của thanh — đuổi bắt vô tận. Thu thanh lại thì cột đó
         chỉ còn một góc ~168×24px, và bậc 1 chạy lượt hai gỡ nốt phần bé đó. */
      for(var round=0; round<2; round++){
        for(var pass=0; pass<3; pass++){
          var need=railOverlap(levels);
          if(!need) return;
          var x0=VIEW.x, y0=VIEW.y;
          if(need.x>0){ VIEW.x+=need.x; clampView(); }
          if(VIEW.x===x0 && need.y>0){ VIEW.y+=need.y; clampView(); }
          applyView();
          if(VIEW.x===x0 && VIEW.y===y0) break;
        }
        if(!railOverlap(levels)) return;
        if(round===0 && !railTuck(true)) return;
      }
    }
    function ensure(box){
      /* Đưa một vùng THẾ GIỚI vào khung nhìn bằng phép dịch NHỎ NHẤT có thể — không nhảy về giữa,
         vì mắt vừa neo vào node cha và một cú nhảy toàn cảnh là mất chỗ neo. */
      var r=viewBox(), sb=safeBox(), k=VIEW.k, m=26, mL=Math.max(m, sb.left+12);
      var x0=box.x*k+VIEW.x, y0=box.y*k+VIEW.y, x1=(box.x+box.w)*k+VIEW.x, y1=(box.y+box.h)*k+VIEW.y;
      if(x1>r.width-m) VIEW.x-=(x1-(r.width-m));
      /* Mép trái của phép "nhích tối thiểu" là mép phải của thanh `Current flow`, không phải mép
         sân — nhích tới mép sân là nhích node vào đúng chỗ không bấm được. */
      if(x0<mL) VIEW.x+=(mL-x0);
      if(y1>r.height-m) VIEW.y-=(y1-(r.height-m));
      if(y0<m) VIEW.y+=(m-y0);
      clampView(); applyView();
    }

    /* ---------------------------------------------------------------- dựng node
       Node là `button` THẬT nên bàn phím, Enter/Space và trình đọc màn hình có sẵn hành vi đúng.
       MỨC ĐỘ VẤN ĐỀ của một ô — bốn bậc, mã hoá bằng sắc độ trên node và trên dây nối. Thang đo là
       PHẦN ĐÓNG GÓP vào mức thay đổi của lớp (ô to mà đứng yên không phải vấn đề); ô không có phần
       đóng góp (các node gốc) thì rơi về mức đổi của chính nó.
       HƯỚNG TÍNH THEO NGHĨA, tra `BAD_WHEN_UP`: chi TĂNG mới đáng lo, chi giảm là xanh. */
    /* THANG BỐN BẬC — MỘT chỗ cho cả hai luật dưới. Bản Python `_sev_grade` dịch từng dòng. */
    function sevGrade(d,bad,share){
      if(d===null||d===undefined||d===0) return 'flat';
      if(!bad) return 'good';
      if(share===null||share===undefined)
        return Math.abs(d)>=15 ? 'bad3' : (Math.abs(d)>=5 ? 'bad2' : 'bad1');
      var sh=Math.abs(share);
      return sh>=40 ? 'bad3' : (sh>=15 ? 'bad2' : 'bad1');
    }
    /* MÀU CỦA MỘT NODE — hai luật, chia theo CON SỐ CHÍNH của node là cái gì (Leader MKT chốt
       03/09/2026). Bản Python `_sev` dịch từng dòng.
       · Con số chính KHÔNG phải khoản chi (`Revenue`, `Transfer`, `Orders`, `Total User`, node
         nhân tử, ô Mix-vs-Rate) → giữ nguyên cách tô: mức đổi của chính nó, thang theo phần đóng
         góp khi có. Doanh thu tăng là tốt, không mập mờ.
       · Con số chính LÀ MỘT KHOẢN CHI (`cost_fields`) → đọc mức đổi của DÒNG TỈ SỐ ĐẦU TIÊN trên
         mặt node (`node_lines[0]` — `Me/Re` ở sân Business, `CPI Ads` ở sân UA), là `dp0` mà
         `ratioLine` vừa trả về. Vì sao dòng đầu: nó ĐÃ ĐƯỢC KHAI (không phải đoán) và nó in ngay
         dưới con số, nên màu và bằng chứng của màu đứng cạnh nhau.
         Đo kỳ 2026-07: `ME tổng −9,37%` tô XANH trong khi `Me/Re` cùng node xấu đi `+4,02 điểm`;
         5/12 sản phẩm đo được có dấu ΔME nói NGƯỢC dấu Δ`Me/Re` (ba node XANH mà đang xấu đi,
         một node ĐỎ mà đang tốt lên, một node phủ 17,81% nên nay trung tính kèm chip). Màu đang
         mã hoá mức chi, còn kết luận nằm ở tỉ số.
       · Tỉ số KHÔNG đo được (`dp0 === null`) → `flat`, và `nodeBox` bắn chip `CFG.sev_na`. KHÔNG
         rơi ngầm về mức chi: rơi ngầm chính là hành vi lượt này đi sửa. */
    function isCost(f){ return COSTF.indexOf(f)>=0; }
    /* MỨC ĐỔI CỦA CHÍNH NODE. Node nhân tử và ô Mix-vs-Rate KHÔNG có khoá `d_<trường>_<kỳ>`: mức
       đổi của chúng là đóng góp vào mức đổi của node cha, đã tính sẵn ở `item.d`. Đọc `dr` cho
       chúng thì được `undefined`, và `undefined` rơi vào nhánh "giảm là xấu" — tô đỏ đúng cái ô
       đang kéo lên. Hai loại node đó không bao giờ mang trường chi (`item.factor` chỉ nhận nhân
       tử, `item.mr` chỉ bật khi chỉ số đang xem là một TỈ SỐ). */
    function ownDelta(item,other){
      if(item.factor||item.mr) return item.d;
      /* ĐIỂM ĐẦU LÀ MỘT TỈ SỐ: hàng gộp KHÔNG có khoá `d_<tên>_<kỳ>` cho nó — tỉ số phải chia lại
         ở mọi tầng (§32), nên nó không có "mức đổi trên tập ghép". Đọc `dr` cho nó trả `undefined`
         và `undefined` rơi vào nhánh đầu của `sevOf`, tức MỌI node gốc tỉ số tô `flat`: một node
         đang đổi 6,7% mang màu "không đổi", đúng lỗi `—` KHÁC `0%` mà trang đã trả giá.
         Mức đổi của nó là HIỆU HAI MỨC — cũng chính là vế trái của phép Mix-vs-Rate, nên màu node
         và tổng các ô con của nó đọc cùng một con số. */
      if(isRatio(item.field)) return mdelta(item.row,item.field,other);
      return item.dr['d_'+item.field+'_'+other];
    }
    /* `item.dp0` — mức đổi của DÒNG TỈ SỐ ĐẦU TIÊN, do `nodeBox` gắn vào ngay sau lượt in dòng ấy.
       Nó đi theo `item` chứ không thành tham số thứ ba, và đó là chủ ý: `item` vốn đã mang mọi thứ
       `sevOf` cần (`field` · `d` · `share` · `dr`), nên thêm một tham số là mở đường cho hai chỗ
       gọi truyền hai thứ khác nhau. Chữ ký `sevOf(item,other)` vì vậy KHÔNG ĐỔI. */
    function sevOf(item,other){
      var d=ownDelta(item,other);
      /* CHƯA GHÉP ĐƯỢC MỨC ĐỔI NÀO thì không có kết luận nào để tô — luật này đứng TRƯỚC cả hai
         nhánh dưới, y như trước lượt này. Node `ME Tool` kỳ 2026-07 in `—` ở cả mức lẫn mức đổi;
         chấm màu cho nó theo `Me/Re` của cả ô là dán một kết luận lên một ô không có số. */
      if(d===null||d===undefined) return 'flat';
      if(isCost(item.field)) return sevRatio(item.dp0);
      return sevGrade(d, badUp(item.field) ? d>0 : d<0, item.share);
    }
    /* NODE CHI PHÍ CÓ MỨC ĐỔI CỦA RIÊNG NÓ MÀ DÒNG TỈ SỐ KHÔNG ĐO ĐƯỢC — đúng ca mà bản cũ lặng lẽ
       rơi về mức chi. Một hàm dùng chung cho chỗ TÔ MÀU và chỗ BẮN CHIP: hai chỗ hỏi hai câu hơi
       khác nhau là đúng cách để có một node xám không kèm chữ nào. */
    function sevUngraded(item,other){
      var d=ownDelta(item,other), dp0=item.dp0;
      return isCost(item.field) && d!==null && d!==undefined
             && (!LINES.length || dp0===null || dp0===undefined);
    }
    /* Màu chấm theo dòng tỉ số. `dp0 === null` nghĩa là dòng ấy in `—`, in mức tuyệt đối vì độ phủ
       dưới `cover_min`, hoặc kỳ đối chiếu không có mức để trừ — cả ba đều là CHƯA CHẤM ĐƯỢC. */
    function sevRatio(dp0){
      if(!LINES.length || dp0===null || dp0===undefined) return 'flat';
      return sevGrade(dp0, badUp(LINES[0]) ? dp0>0 : dp0<0, null);
    }

    /* MỘT DÒNG SỐ DẪN XUẤT trên mặt node. Ba luật, cả ba đều là chỗ đã sai hoặc suýt sai:
       1. ĐƠN VỊ CỦA CHÊNH LỆCH đọc từ `kind`. `deltaPct` (phần trăm TƯƠNG ĐỐI) đúng cho CPI — một
          mức giá — nhưng SAI cho Me/Re: `25,24% → 28,10%` phải đọc `+2,86 đ` (điểm), không phải
          `+11,3%`. Trước 26/08/2026 hàm này gọi `deltaPct` cho mọi dòng.
       2. MẪU SỐ CỦA TỈ SỐ KHÁC CON SỐ IN NGAY TRÊN NODE. `ratio()` chỉ cộng lát có đủ cả tử lẫn
          mẫu, nên Me/Re đo trên 81,9% của Re. Dưới `cover_min` thì CHẶN in %, in mức tuyệt đối
          của TỬ SỐ và nói rõ đó là tử số — in một tỉ lệ mà mẫu số chỉ phủ 42% là in một con số
          không ai kiểm được.
       3. `—` KHÁC `0%`. MK không có ô chi phí nào có số → Me/Re KHÔNG TỒN TẠI. In `0%` ở đó là bịa
          một phép đo, và nó sẽ là con số ĐẸP NHẤT trang.
       Thêm luật thứ tư của `Me/Re đủ`: tử số của nó trải trên cả ba khối lát, còn bậc NỀN TẢNG chỉ
       có phần quảng cáo — nên ở bậc đó nó không có nghĩa và in `— (không quy được)`.
       LUẬT THỨ NĂM (Leader MKT yêu cầu 28/08/2026): dòng in ĐỦ BA CON SỐ, `tử ÷ mẫu = tỉ số in`.
       Leader bổ từ `ME tổng` xuống và không đọc được kết luận — "thấy ME tăng nhưng không thấy
       tương quan doanh thu". Đo lại 02/09/2026 thì thiếu hụt lớn hơn cảm giác: 5/12 sản phẩm đo
       được cho kết luận NGƯỢC DẤU khi nhìn ΔME một mình (MA chi −12,69% mà Me/Re XẤU đi 7,36
       điểm vì doanh thu −21,46%; cả danh mục chi −9,37% mà Me/Re xấu đi 4,02 điểm),
       và cả hai mức của phép chia đều KHÔNG phải con số in trên node — mẫu số 6.661,1 tr so với
       `Re` 8.130,1 tr, tử số 1.925,6 tr so với `ME tổng` 2.658,5 tr. Vì vậy phải in CẢ HAI: in mỗi
       mẫu số thì `2.658,5 ÷ 6.661,1` vẫn ra 39,9% chứ không ra 28,9%.
       Chênh lệch tử số CHÍNH LÀ THÔNG TIN: 732,9 tr chi phí không gắn được vào lát nào có doanh
       thu (Booking/Branding hạt sản phẩm × thị trường, Tool/Lương NS hạt sản phẩm).
       TRẢ VỀ `dp` — mức đổi của chính dòng vừa in, hoặc `null` khi không đo được. Luật màu của
       node chi phí đọc đúng con số này; tính lại nó ở chỗ khác là chép cả bốn nhánh dưới đây sang
       một nhà thứ hai, và lúc bản chép trôi thì màu node nói một đằng còn dòng chữ ngay dưới nó
       nói một nẻo. Bản Python `_ratio_lines` trả về cùng con số theo cùng đường. */
    function ratioLine(b,name,dr,row,other,cutd){
      var kind=KIND[name]||'num', lab=DLBL[name]||name;
      var line=el('span','xd xr');
      var blk=blockedAt(name,cutd), txt=null, dp=null, dpPt=true;
      var cur=dr[name+'_cur'], base=dr[name+'_'+other];
      if(blk){
        txt=lab+' '+fill(CFG.ratio_na,{why:blk.why});
      } else if(cur===null||cur===undefined){
        txt=lab+' —';
      } else if(kind==='pct'){
        var cv=dcov(row,name,'cur');
        if(cv!==null && cv<TH.cover_min){
          txt=fill(CFG.ratio_low,{L:lab, Lnum:mlabel(PAIRA[name]),
                                  abs:fmtVal(PAIRA[name], row['r_'+PAIRA[name]+'_'+PAIRB[name]+'_cur_a'])});
        } else {
          txt=lab+' '+pct(cur);
          /* ĐỔI SANG % TƯƠNG ĐỐI NGAY TẠI CHỖ TÍNH, KHÔNG Ở CHỖ IN. `dp` này vừa là con số in ra
             vừa là `b.__dp0` mà `sevOf` chấm màu node chi phí; đổi ở chỗ in thì phép (34) đọc chuỗi
             in rồi xếp bậc theo MỘT THANG KHÁC thang đã tô — màu nói một đằng, chữ ngay dưới nói
             một nẻo. `dpPt` nhớ lại ca rơi về ĐIỂM để chỗ in dán đúng đơn vị. */
          dpPt=(PCTD!=='rel') || !(base>0);
          dp=(base===null||base===undefined) ? null
             : (dpPt ? (cur-base) : (cur-base)/base*100);
          /* DÒNG CỘNG THÔ KHÔNG ĐƯỢC ĐỨNG TRẦN. Nó chia Σ chi của cả node cho Σ doanh thu của cả
             node, kể cả phần doanh thu chưa đo được đồng chi phí nào — nên nó phải đi kèm độ phủ
             của dòng GHÉP đứng trên, là con số nói bao nhiêu phần doanh thu thật sự có chi phí
             đo được. Đo kỳ 2026-07 ở node cả danh mục: `Me/Re đủ (cộng thô) 32,7% · Me/Re phủ 82%`. */
          var raw=RAWS[name];
          if(raw && raw.cover_of){
            var rc=dcov(row,raw.cover_of,'cur');
            if(rc!==null && rc!==undefined)
              txt+=fill(RAWCOV,{L:DLBL[raw.cover_of]||raw.cover_of, cover:pct(rc,0)});
          }
        }
      } else {
        txt=lab+' '+vn(cur,0);
        dp=deltaPct(cur,base);
      }
      line.appendChild(el('i','',txt));
      /* `deltaPct` trả `Infinity` khi mức kỳ đối chiếu bằng 0 — một con số không in được thì cũng
         là một con số không chấm màu được, nên cắt nó về `null` NGAY Ở ĐÂY, trước cả hai bên dùng.
         Bản Python `C.delta_pct` trả `None` ở đúng ca đó. */
      if(dp!==null && !isFinite(dp)) dp=null;
      /* MỨC ĐỔI CỦA DÒNG ĐẦU GẮN THẲNG VÀO NODE, không trả về cho chỗ gọi. `sevOf` đọc nó ở đó để
         chấm màu node chi phí, nên nó phải đến từ CHÍNH lượt in ra dòng ấy — tính lại ở chỗ khác là
         chép cả bốn nhánh trên sang một nhà thứ hai, và bản chép sẽ trôi. Gắn vào `b` (một node vừa
         dựng, chưa ai chạm) chứ không vào một biến cấp module: node này không thể đọc nhầm con số
         của node khác. Bản Python `_ratio_lines` trả cùng con số theo cùng đường. */
      if(name===LINES[0] && b.__dp0===undefined) b.__dp0=dp;
      if(dp!==null){
        /* Hướng đọc theo NGHĨA: giá RẺ hơn là TỐT, và Me/Re TĂNG là xấu — cả hai đều nằm trong
           `BAD_WHEN_UP`, không có nhánh `if` riêng cho chỉ số nào. */
        var bad=badUp(name) ? dp>0 : dp<0;
        var cls=(dp===0?'flat':(bad?'bad':'good'));
        line.appendChild(el('i','d '+cls,' '+((kind==='pct'&&dpPt)?signed(dp,1,CFG.point_unit)
                                                                 :signed(dp))));
      }
      b.appendChild(line);
    }

    function nodeBox(item,other,st,shareTxt,isNow){
      var b=el('button','nvnode card');
      b.type='button';
      /* GÓI LÀ BẬC SÂU NHẤT CỦA SỔ — nút vẫn nhận được tiêu điểm bàn phím (bỏ nó khỏi thứ tự Tab
         là cắt người dùng bàn phím khỏi chính danh sách đang đọc), nhưng nó KHAI ra rằng bấm
         không dẫn đi đâu. Không khai thì cú bấm im lặng không làm gì, và đó là cách chắc chắn
         nhất để người đọc kết luận trang hỏng. */
      if(item.leaf){
        b.setAttribute('aria-disabled','true');
        b.dataset.leaf='1';
        /* LÝ DO ĐI THEO NODE, không theo một hằng của sổ cơ cấu gói. Hai bậc đều là LÁ nhưng vì hai
           lý do khác hẳn nhau — "sổ không có bậc nào dưới gói" so với "bốn phép đo song song của
           cùng một ô, không phải bốn mảnh của một tổng" — và dán nhầm câu là bảo người đọc đi tìm
           một bậc không tồn tại, đúng lớp lỗi mà `PKG_WHY` sinh ra để chặn. */
        var lwhy=item.leafWhy || CFG.pkg_leaf_why;
        if(lwhy) b.title=lwhy;
      }
      b.appendChild(el('span','xname', item.label));
      /* SỐ CHÍNH VÀ MỨC ĐỔI ĐỨNG CÙNG HÀNG (Leader MKT chốt 25/08/2026). Bỏ tiền tố `PoP`/`YoY`:
         kỳ đối chiếu đã là hai nút trên header — in lại ở từng node là lặp một thứ KHÔNG ĐỔI giữa
         các node, mà node thì chỉ có bốn dòng.
         MẶT NODE CŨNG KHÔNG CÒN MẪU SỐ: nó ở lại nguyên vẹn trong dòng ô-đang-đứng của tab Appendix
         và trong file bảng lớp 1, tức vẫn có đúng một chỗ chính thức để đối chiếu. */
      var vrow=el('span','xvalrow');
      var kn=item.dr['n_'+item.field+'_'+other], kcv=item.dr['cover_'+item.field+'_'+other], dtxt;
      var dv=item.dr['d_'+item.field+'_'+other];
      if(item.usage){
        /* MẶT NODE CỦA CHIỀU `Prod Usage` — một con số của CHÍNH nguồn, không phải một phép cộng.
           Nó KHÔNG đi qua `flvl`/`mdtxt`: hai hàm đó nhận một chỉ số là "tỉ số" bằng cách tra
           `meta.derived` của GÓI LÁ, mà bốn chỉ số này không nằm trong bảng ấy (chúng không dựng
           từ trường nào của lát). Đi vào đó thì `r1` rơi vào nhánh phép ĐẾM và mặt node in `0` cho
           một tỉ lệ 27,2% — một con số sai mà không phép cộng nào bắt được.
           `kn=1` là một PHÁT BIỂU, cùng nghĩa với nhánh tỉ số ngay dưới: ô này không có khái niệm
           "ghép được bao nhiêu lát", câu trả lời cho "có mức đổi không" nằm ở chính hai giá trị. */
        var uc=(item.uv||{}).cur, ur=(item.uv||{}).ref;
        vrow.appendChild(el('span','xval card-num', usgTxt(item.field,uc)));
        dtxt=usgDtxt(item.field,uc,ur);
        /* `dv` PHẢI LÀ ĐÚNG CON SỐ MÀ `dtxt` VỪA IN (bài học 04/09/2026, xem nhánh Mix-vs-Rate
           ngay dưới): lớp màu của dòng đọc `dv`, nên để nó lệch là mặt node in một dấu dưới một
           lớp nói dấu ngược lại. Thiếu một vế thì `null` — `dcls` tự rơi về `flat`. */
        dv=(uc===null||uc===undefined||ur===null||ur===undefined) ? null : (uc-ur);
        kn=1;
      } else if(item.factor || item.mr){
        /* MẶT NODE CỦA NHÂN TỬ / Ô MIX-RATE in MỨC CỦA CHÍNH NÓ + MỨC ĐỔI CỦA CHÍNH NÓ. Với node
           nhân tử đó là mức của nhân tử (1.065.181 · 1,2978% · 588.115); với ô Mix-vs-Rate đó là
           đơn giá của chính ô. Phần đóng góp vào node cha xuống dòng riêng ở dưới — hai con số hai
           nghĩa, để chung một hàng là mời người đọc cộng nhầm. */
        var lv=item.factor ? item.lm.cur : (item.mr ? item.mr.price : null);
        vrow.appendChild(el('span','xval card-num', flvl(item.field,lv)));
        /* MỘT CON SỐ, MỘT DẤU — `dv` phải là ĐÚNG con số mà `dtxt` vừa in (sửa 04/09/2026).
           Bản cũ để `dv=null` ở nhánh Mix-vs-Rate trong khi `dtxt` in `item.mr.sum`, nên lớp màu
           của chính dòng ấy (`dcls` ngay dưới) rơi về `flat` — mặt node in `+15.885 VND` dưới một
           lớp nói "không đổi", còn `data-sev` của cả node lại đọc `item.d` (= chính `mr.sum`) nên
           nó tô `good`. Ba chỗ, hai kết luận, cùng một con số.
           VÌ SAO CHƯA AI THẤY: ô Mix-vs-Rate ở sân Business chỉ tới được sau bốn cú bấm
           (`Re → Revenue mix → Transfer → Nhân tử → …`), ngoài tầm đi của phép (34); ở sân GIÁ nó
           là BẬC THỨ NHẤT của điểm đầu `ARPPU`, nên lỗi có sẵn ấy lộ ra ngay — 9 lượt node ở kỳ
           2026-07 (`Tiếng Nhật +15.885` · `Tiếng Hàn +9.166` · `Tiếng Đức +8.907` · `Tiếng Trung
           −225` · `Đa ngữ +26` · `Chưa quy được −1`, ở cả màn hình mở lẫn bậc `cat`). */
        var od=item.factor ? mdelta(item.row,item.field,other)
                           : (item.mr ? item.mr.sum : null);
        dv=od;
        /* MẪU SỐ CHỈ CÓ Ở NHÁNH NHÂN TỬ: ở đó `od` là chênh của MỨC nhân tử tại chính ô này, nên
           nó chia được cho mức của ô ở kỳ đối chiếu. Ô Mix-vs-Rate in ĐÓNG GÓP vào Δ của node cha
           — không truyền mẫu số, và vì vậy nó ở lại ĐIỂM (xem `mdtxt`). */
        dtxt=mdtxt(item.field,od,
                   item.factor ? mval(item.row,item.field,other)
                               : (item.mr ? item.mr.base : null));
        kn=1;
      } else if(isRatio(item.field)){
        /* NODE GỐC MANG MỘT TỈ SỐ (`ARPPU`). Ba khoá mà nhánh dưới đọc — `<tên>_cur` ·
           `n_<tên>_<kỳ>` · `d_<tên>_<kỳ>` — KHÔNG TỒN TẠI cho một tỉ số: nó phải chia lại ở mọi
           tầng (§32). Đi vào nhánh đó thì mặt node in `— —` ở đúng con số Leader mở trang ra để
           đọc, mà không một phép cộng nào sai để cổng bắt được.
           `kn=1` là một PHÁT BIỂU: một tỉ số cộng thô cấp node không có khái niệm "ghép được bao
           nhiêu lát" (mẫu số của nó là toàn bộ lát của ô), nên câu trả lời cho "có mức đổi không"
           nằm ở chính `dv`, không ở số lát ghép. Cùng cách mà nhánh nhân tử ngay trên đang làm. */
        vrow.appendChild(el('span','xval card-num', rootTxt(item.field,item.row)));
        dv=mdelta(item.row,item.field,other);
        dtxt=mdtxt(item.field,dv,mval(item.row,item.field,other));
        kn=1;
      } else {
        vrow.appendChild(el('span','xval card-num',
                            fmtVal(item.field, item.row[item.field+'_cur'])));
        if(!kn) dtxt='—';
        else if(kcv!==null && kcv<TH.cover_min) dtxt=fmtAbs(item.field,item.d);
        else dtxt=signed(dv);
      }
      /* Màu đọc theo NGHĨA: user giảm là xấu, còn chi TĂNG mới là xấu — tra `BAD_WHEN_UP`. */
      var dbad=badUp(item.field) ? (dv>0) : (dv<0);
      var dcls=(!kn||dv===null||dv===undefined||dv===0) ? 'flat' : (dbad?'bad':'good');
      vrow.appendChild(el('i','xdelta d '+dcls, dtxt));
      b.appendChild(vrow);
      if(item.factor){
        /* DÒNG THỨ BA CỦA NODE NHÂN TỬ: phần đóng góp vào mức đổi của node cha, bằng ĐỒNG. Nó thay
           chỗ hai dòng `Me/Re` — ba node nhân tử đo trên CÙNG một hàng gộp nên hai dòng đó in ra
           ba lần y hệt nhau, đúng thứ đã phải gỡ ở `Me/Re đủ` ngày 27/08/2026.
           `—` KÈM LÝ DO CỤ THỂ, không in 0: "đóng góp 0" nghĩa là nhân tử này không đổi. */
        var cline=el('span','xd xr');
        var cv=item.lm.contrib;
        cline.appendChild(el('i','', fill(FLINE,{L:mlabel(item.root),
          v:(cv===null||cv===undefined) ? fill(CFG.ratio_na,{why:gapText(item.lm.gap)})
                                        : signed(cv/1e6,1,' tr')})));
        if(cv!==null && cv!==undefined){
          var cbad=badUp(item.root) ? (cv>0) : (cv<0);
          cline.appendChild(el('i','d '+(cv===0?'flat':(cbad?'bad':'good')),
                               ' '+pct(item.share,1)));
        }
        b.appendChild(cline);
      } else if(item.mr){
        /* HAI PHẦN CỦA MỘT TỈ SỐ in THÀNH HAI DÒNG, không in mỗi tổng: nghịch lý Simpson — một tỉ
           số gộp phẳng vẫn có thể là đơn giá tăng mạnh bị cơ cấu âm triệt tiêu hết. */
        ['mix','rate'].forEach(function(k){
          var ln=el('span','xd xr'), v=item.mr[k];
          ln.appendChild(el('i','', fill(MRL[k]||'',{v:mdtxt(item.field,v,item.mr.base)})));
          var bad2=badUp(item.field) ? (v>0) : (v<0);
          ln.appendChild(el('i','d '+(v===0?'flat':(bad2?'bad':'good')),''));
          b.appendChild(ln);
        });
      } else {
        /* DÒNG SỐ DẪN XUẤT NGANG CẤP với dòng PoP/YoY — cùng kiểu chữ, cùng cỡ (Leader MKT chốt
           25/08/2026). Tab UA in CPI Ads và CPI Tổng, tab Business còn MỘT dòng `Me/Re` từ
           28/08/2026 (mỗi dòng nay in đủ ba con số nên hai phép chia trên một mặt node là bốn con
           số chồng nhau — `Me/Re đủ` chuyển sang khối đọc bên phải);
           khai ở `node_lines` nên thêm một sân là thêm một dòng bảng, không phải một nhánh mã.
           Node nhân tử và ô Mix-vs-Rate KHÔNG in hai dòng này: ba node nhân tử đo trên CÙNG một
           hàng gộp nên chúng in ra ba lần y hệt nhau — đúng thứ đã phải gỡ ở `Me/Re đủ`. */
        /* `ratioLine` gắn mức đổi của DÒNG ĐẦU vào `b.__dp0` — thứ mà `sevOf` chấm màu cho node
           chi phí. Lời gọi giữ nguyên hình dạng cũ: `explore_selftest` đục lỗ vào ĐÚNG chuỗi này.
           NODE `Prod Usage` KHÔNG in dòng tỉ số nào, cùng lý do với node nhân tử: bốn node ấy đo
           trên CÙNG một hàng gộp nên `Me/Re` (hay `CPI Ads`) in ra BỐN LẦN y hệt nhau ngay dưới
           bốn con số khác hẳn nó — và người đọc không có cách nào biết dòng ấy nói về ô cha chứ
           không nói về chỉ số đang đứng trên nó. */
        if(!item.usage)
          LINES.forEach(function(nm){ ratioLine(b,nm,item.dr,item.row,other,item.cutd); });
      }
      /* Node nhân tử và ô Mix-vs-Rate KHÔNG mang chip nào: ba node nhân tử đo trên CÙNG một hàng
         gộp nên mọi chip của hàng đó in ra ba lần y hệt; còn thứ người đọc cần cảnh báo — nhân tử
         không đủ điều kiện loga — đã là dòng `— (lý do)` ngay trên mặt node. */
      /* NODE `Prod Usage` KHÔNG mang chip NGƯỠNG nào, và đây là một lời khai chứ không phải chỗ
         quên. Bốn chip ấy (`không so được` · `nền quá nhỏ` · `phủ N%`) nói về ĐỘ TIN của một con số
         dựng từ TẬP LÁT của ô — mà bốn tỉ số này không dựng từ lát nào: chúng là một dòng của
         nguồn. Dán chúng lên đây là trả lời một câu hỏi không ai hỏi, bằng một phép đo của chỉ số
         khác. Thứ CẦN nói — "ô này không tra được dòng nào" — đã là chính dấu `—` cộng câu lý do
         mà `dimState` in ra trước khi node kịp sinh ra. */
      var note = item.usage
        ? {chips: [], text: '', extra: ''}
        : (item.factor || item.mr)
        ? {chips: (item.mr && item.mr.hole && CFG.mr_hole)
                    ? [[CFG.mr_hole,'t3','hole']]
                    : ((item.mr && item.mr.gone && CFG.pkg_no_sale)
                        ? [[CFG.pkg_no_sale,'t3','nosale']] : []),
           text: '', extra: ''}
        : item.mixField
        ? {chips: (fieldChip(item.field) ? [fieldChip(item.field)] : [])
                    .concat(overFlag(item.row,'cur') ? [[L.over_warn,'warn','over']] : [])
                    .concat(ratioChips(item.row,item.dr)),
           text: fill(TPL[PARTNOTE[item.field]||PARTNOTE['*']]||'',
                      {name:item.label, L_mix:L.paid_share, mix:pct(dval(item.row,'mix','cur')),
                       L_lev:L.organic_per_paid, lev:vn(dval(item.row,'lev','cur'),2),
                       val:fmtVal(item.field,item.row[item.field+'_cur']),
                       d:signed(item.dr['d_'+item.field+'_'+other]), n:kn}),
           extra: extraLine(item.row,item.dr,null,item.cutd)}
        : cardNote(item.row,item.dr,item.field,other,shareTxt,item.cutd);
      /* CHIP: chỉ còn CẢNH BÁO NẶNG (nền quá nhỏ · độ phủ thấp · không so được · kênh tự báo vượt
         cửa hàng · ba chip của tỉ số). Bỏ chip "đóng góp x%" — phần đóng góp đã được mã hoá bằng
         SẮC ĐỘ của chính node và độ dày dây, in thêm một con số nữa là nói hai lần. Bỏ chip "mẫu
         mỏng" theo yêu cầu; nó vẫn còn ở dòng ô-đang-đứng của tab Appendix. */
      /* Node nhân tử / ô Mix-vs-Rate không in dòng tỉ số nào nên `b.__dp0` vắng — `undefined`
         quy về `null` ngay ở đây, để `sevOf` và `sevUngraded` chỉ phải biết một dạng vắng. */
      item.dp0=(b.__dp0===undefined) ? null : b.__dp0;
      /* LỌC THEO LOẠI ĐÃ KHAI, không gõ một mã loại nào vào đây. Bản trước khoá cứng đúng một mã
         (`thin`) nên mọi sân bỏ cùng một chip và không sân nào bỏ được chip khác — mà dải chip
         đúng ra là một lời khai của SÂN. Mã loại chưa có trong `face_chips` thì chip đó không lên
         mặt node; nó vẫn còn nguyên ở khối đọc. */
      var chs=el('span','xchips');
      note.chips.forEach(function(c){
        if(FACECH.indexOf(c[2])<0) return;
        chs.appendChild(chip(String(c[0]).split(' · n=')[0],c[1]));
      });
      /* CHIP CUỐI DẢI, và chỉ trên node CHI PHÍ mà dòng tỉ số không đo được: node tô trung tính
         thì phải NÓI RA là màu chưa chấm được. `flat` trên trang này vốn nghĩa là "không đổi", nên
         một node đang đổi 17% mang màu ấy mà im lặng là dựng lại đúng lỗi `—` KHÁC `0%`.
         Đứng cuối ở CẢ HAI bộ dựng (`_sev_chip` bên Python): phép (29) so toàn bộ `textContent`
         của mặt node, nên thứ tự chip là hợp đồng chứ không phải khẩu vị. */
      if(SEVNA && sevUngraded(item,other)) chs.appendChild(chip(SEVNA,'t2'));
      b.appendChild(chs);
      b.dataset.sev=sevOf(item,other);
      if(item.other){
        b.classList.add('other');
        b.setAttribute('aria-label', fill(CFG.other_aria,{n:item.merged}));
      }
      /* NODE "CHƯA QUY ĐƯỢC" — viền CHẤM, khác viền ĐỨT của rổ `Others`. Nhãn của nó đã NÓI RA lý
         do (`explore.UNATTR_LABEL` khác chữ theo chiều) nên chữ nằm sẵn trong DOM, không nấp
         trong `title=`. */
      if(UNATTR && item.code===UNATTR) b.classList.add('unattr');
      if(isNow) b.classList.add('cur');
      return b;
    }


    /* ---------------------------------------------------------------- xếp cây
       CÂY ĐỔ XUỐNG DƯỚI (Leader MKT chốt 25/08/2026, vòng ba): mỗi bậc là một HÀNG NGANG, bậc sau
       nằm dưới bậc trước. Xếp từ BẬC SÂU NHẤT ngược lên: node cha đứng giữa dải con của nó, anh em
       của cha xếp ra hai bên từ chỗ đó. Làm ngược lại (cha trước, con sau) thì mỗi lần bung một
       bậc là cả cây phải dịch, và dây nối sẽ cắt chéo qua node khác. */
    /* ---- HÀNG GỐC GẤP THÀNH NHIỀU DÒNG Ở KHỔ HẸP ----
       VÌ SAO CÓ (đo 28/08/2026, sân Business ở 988×596). Điểm đầu nay có BỐN node (`Transfer` vào
       làm điểm đầu thứ tư ngày 28/08) nên hàng gốc rộng 1.104px thế giới, trong khi khung an toàn
       — khung nhìn TRỪ dải `.nvrail` chiếm — chỉ còn 719px. Phép canh cả cây đòi thu xuống
       (719−56)/1.104 = 0,6005, tức DƯỚI trần 0,62, nên `fit()` bị từ chối và sân rơi về `focusPair`
       (canh-cặp). Hậu quả đo thật: màn hình MỞ chỉ còn 1/4 node gốc lọt khung — ba điểm đầu kia
       nằm ngoài mép phải, và người đọc mở trang ra không biết chúng tồn tại.
       KHÔNG HẠ TRẦN 0,62 — dưới mức đó chữ trong node hết đọc được, đó mới là thứ trần này canh.
       Sửa CÁCH XẾP: gấp hàng gốc làm nhiều dòng thì bề ngang thu lại còn bề cao thì sân đang thừa
       (world cao 132px trên sân cao 478px). Đo sau khi gấp làm hai dòng: thế giới 544×324, phép
       canh ra 1,10 (chạm trần trên) và 4/4 node gốc lọt khung.
       BA RÀNG BUỘC, và cả ba đều cố ý hẹp:
         · CHỈ ở màn hình MỞ (`levels.length===1`). Bổ xuống một bậc rồi thì hàng gốc không còn là
           thứ người đọc nhìn, và gấp nó lúc đó làm dây nối cắt chéo qua node khác.
         · CHỈ khi một dòng KHÔNG đạt trần. Ở 1440×900 (khung an toàn 1.143px) và ở sân UA
           (node hẹp hơn, thanh hẹp hơn → 0,7521) phép này KHÔNG chạy, hàng gốc giữ nguyên một dòng.
         · Chọn số node MỖI DÒNG LỚN NHẤT còn đạt trần — gấp càng ít dòng càng giữ được hình dạng
           "một hàng điểm đầu" mà người đọc đã quen. */
    function foldRoots(levels, gapH, gapV){
      if(levels.length!==1) return 0;
      var nodes=levels[0].nodes, n=nodes.length;
      if(n<3) return 0;
      var r=viewBox(), sb=safeBox();
      if(!r.width) return 0;
      function shape(per){
        var rows=Math.ceil(n/per), w=0, h=0, i, j, rw, rh, lim;
        for(i=0;i<rows;i++){
          rw=0; rh=0; lim=Math.min(n,(i+1)*per);
          for(j=i*per;j<lim;j++){ rw+=(nodes[j].w||224)+gapH; rh=Math.max(rh, nodes[j].h||92); }
          if(rw-gapH>w) w=rw-gapH;
          h+=(rh||92)+gapV;
        }
        return {w:w+16, h:h-gapV+16};
      }
      function ok(per){
        var s=shape(per);
        if(!s.w||!s.h) return true;
        return clampK(Math.min((sb.width-56)/s.w,(r.height-56)/s.h,1.1))>=0.62;
      }
      if(ok(n)) return 0;
      /* ĐI THEO SỐ DÒNG, không đi theo số node mỗi dòng — và đây là chỗ đã đo được cái giá của
         cách kia. Duyệt `per` giảm dần thì bốn điểm đầu ra hình 3+1: ba node một dòng, `Orders`
         đứng lẻ một mình ở dòng dưới. Nó ĐẠT trần (0,8046) và đủ bốn node lọt khung, nhưng đọc lên
         như một node bị rơi xuống chứ không như một khối điểm đầu. Chia đều theo số dòng cho hình
         2+2, cùng đạt trần (1,10 — chạm trần trên) và cân. */
      for(var rows=2; rows<=n; rows++){
        var per=Math.ceil(n/rows);
        if(per>=n) continue;
        if(ok(per)) return per;
      }
      return 0;
    }

    function layout(levels){
      var narrow=viewBox().width<620;
      /* Khe dọc phải chứa được Ô CHỌN CHIỀU (cao 30px) cộng chỗ thở hai đầu. */
      var gapH=(narrow?16:32), gapV=(narrow?54:76), i, k;
      levels.forEach(function(lv){
        lv.nodes.forEach(function(nd){
          nd.h=nd.el.offsetHeight||92; nd.w=nd.el.offsetWidth||224;
        });
      });
      /* Số node mỗi dòng của hàng gốc — 0 nghĩa là KHÔNG gấp (một dòng như cũ). Tính SAU khi đo
         bề node vì phép quyết định đọc chính bề đó, và TRƯỚC khi dựng `rowY` vì gấp làm hàng gốc
         chiếm nhiều dòng nên nó đổi luôn mốc dọc của mọi bậc dưới. */
      var foldPer=foldRoots(levels, gapH, gapV);
      var rowY=[], accY=0;
      for(k=0;k<levels.length;k++){
        if(k===0 && foldPer){
          /* `dy` = độ lệch DỌC của node so với mốc của bậc — chỉ hàng gốc đã gấp mới khác 0. */
          var nds=levels[0].nodes, rowsN=Math.ceil(nds.length/foldPer), rI, jI, rH, off=0, lim0;
          for(rI=0;rI<rowsN;rI++){
            rH=0; lim0=Math.min(nds.length,(rI+1)*foldPer);
            for(jI=rI*foldPer;jI<lim0;jI++) if(nds[jI].h>rH) rH=nds[jI].h;
            for(jI=rI*foldPer;jI<lim0;jI++) nds[jI].dy=off;
            off+=(rH||92)+gapV;
          }
          /* `off` đã cộng sẵn một `gapV` đuôi, đúng như nhánh không gấp cộng `hMax+gapV` — nhờ vậy
             `WORLD.h = accY - gapV + 16` ở cuối hàm vẫn đúng, không phải sửa hai chỗ. */
          rowY[k]=accY; accY+=off;
        } else {
          var hMax=0;
          levels[k].nodes.forEach(function(nd){ nd.dy=0; if(nd.h>hMax) hMax=nd.h; });
          rowY[k]=accY; accY+=(hMax||92)+gapV;
        }
      }
      var xs=[];
      for(k=levels.length-1;k>=0;k--){
        var lv=levels[k], n=lv.nodes.length, x=[];
        /* LỚP DƯỚI RỖNG thì lớp này tự xếp như lớp cuối. Từ 28/08/2026 lớp chờ RỖNG vẫn được đẩy
           vào `levels` (đó là phép vá lỗi "ngõ cụt câm" — ô chọn chiều buộc vào `levels.length-1`),
           nên nhánh "canh theo dải con" có thể gặp một dải con RỖNG: `lo` là `Infinity`, `hi` là
           `-Infinity`, và `mid` thành `NaN` — cả cây biến mất. */
        if(k===0 && foldPer){
          /* Hàng gốc đã gấp: mỗi dòng canh giữa theo DÒNG RỘNG NHẤT, không canh theo mép trái —
             dòng cuối thường ít node hơn, để nó dính mép trái thì khối bốn điểm đầu đọc lên như
             một cái bảng bị lệch chứ không như một hàng. */
          var nds2=lv.nodes, rowsX=Math.ceil(n/foldPer), rw=[], wide=0, a2, b2, s2, limX;
          for(a2=0;a2<rowsX;a2++){
            s2=0; limX=Math.min(n,(a2+1)*foldPer);
            for(b2=a2*foldPer;b2<limX;b2++) s2+=nds2[b2].w+gapH;
            rw[a2]=s2-gapH; if(rw[a2]>wide) wide=rw[a2];
          }
          for(a2=0;a2<rowsX;a2++){
            var accX=(wide-rw[a2])/2; limX=Math.min(n,(a2+1)*foldPer);
            for(b2=a2*foldPer;b2<limX;b2++){ x[b2]=accX; accX+=nds2[b2].w+gapH; }
          }
        } else if(k===levels.length-1 || !xs[k+1] || !xs[k+1].length){
          var acc=0;
          for(i=0;i<n;i++){ x[i]=acc; acc+=lv.nodes[i].w+gapH; }
        } else {
          var below=xs[k+1], lo=Infinity, hi=-Infinity, ix=Math.max(0,lv.sel), mid;
          for(i=0;i<below.length;i++){
            lo=Math.min(lo,below[i]);
            hi=Math.max(hi,below[i]+levels[k+1].nodes[i].w);
          }
          /* CANH THEO ĐÚNG ĐỨA CON ĐÃ CHỌN, không canh giữa cả dải con. Bậc Country có 13 ô, dải
             con rộng gấp ba khung; canh giữa cả dải thì mỗi bậc lệch đi vài trăm pixel và tới bậc
             thứ tư hàng gốc đã trôi hẳn ra ngoài khung. Bậc CUỐI chưa chọn gì nên vẫn canh giữa
             dải, và vẫn cắt dải theo phần lọt khung. */
          if(levels[k+1].sel>=0){
            var sx=levels[k+1].sel;
            mid=below[sx]+levels[k+1].nodes[sx].w/2;
          } else {
            var visW=Math.max(260,(viewBox().width-70)/Math.max(0.3,VIEW.k));
            mid=(lo+Math.min(hi, lo+visW))/2;
          }
          x[ix]=mid-lv.nodes[ix].w/2;
          for(i=ix-1;i>=0;i--) x[i]=x[i+1]-gapH-lv.nodes[i].w;
          for(i=ix+1;i<n;i++) x[i]=x[i-1]+lv.nodes[i-1].w+gapH;
        }
        xs[k]=x;
      }
      var minX=Infinity, maxX=-Infinity;
      for(k=0;k<levels.length;k++) for(i=0;i<xs[k].length;i++){
        minX=Math.min(minX,xs[k][i]);
        maxX=Math.max(maxX,xs[k][i]+levels[k].nodes[i].w);
      }
      if(!isFinite(minX)){ minX=0; maxX=0; }
      for(k=0;k<levels.length;k++){
        for(i=0;i<levels[k].nodes.length;i++){
          var nd=levels[k].nodes[i];
          nd.x=xs[k][i]-minX+8; nd.y=rowY[k]+(nd.dy||0)+8;
          nd.el.style.left=nd.x+'px';
          nd.el.style.top=nd.y+'px';
        }
      }
      WORLD.w=(maxX-minX)+16;
      WORLD.h=(accY-gapV)+16;
      elWorld.style.width=WORLD.w+'px';
      elWorld.style.height=WORLD.h+'px';
      elEdges.setAttribute('width',WORLD.w);
      elEdges.setAttribute('height',WORLD.h);
      elEdges.setAttribute('viewBox','0 0 '+WORLD.w+' '+WORLD.h);
    }

    function drawEdges(levels){
      while(elEdges.firstChild) elEdges.removeChild(elEdges.firstChild);
      for(var k=1;k<levels.length;k++){
        var up=levels[k-1], pn=up.nodes[up.sel];
        if(!pn) continue;
        var pv=(levels[k].pv===undefined||levels[k].pv===null)
                 ? Math.abs(pn.val||0) : Math.abs(levels[k].pv);
        levels[k].nodes.forEach(function(nd,ix){
          var sh=pv?Math.min(1,Math.abs(nd.val||0)/pv):0;
          var p=document.createElementNS(SVGNS,'path');
          /* Cây đổ xuống nên dây đi từ ĐÁY node cha xuống ĐỈNH node con; hai điểm điều khiển đặt
             ở cao độ giữa để sợi dây rời node theo phương thẳng đứng — rời theo phương ngang thì ở
             chỗ hai node gần nhau, dây bẻ gấp và cắt qua mép node bên cạnh. */
          var x0=pn.x+pn.w/2, y0=pn.y+pn.h, x1=nd.x+nd.w/2, y1=nd.y, my=(y0+y1)/2;
          p.setAttribute('d','M'+x0+' '+y0+' C'+x0+' '+my+' '+x1+' '+my+' '+x1+' '+y1);
          p.setAttribute('class','nvedge '+(nd.sev||'flat')+(ix===levels[k].sel?' on':''));
          p.setAttribute('stroke-width',(1.2+5.4*sh).toFixed(2));
          /* Đáy 0,74 — con số GIẢI RA, không chọn tay: để sợi mảnh nhất đạt 3:1 (ngưỡng WCAG cho
             thành phần đồ hoạ) trên nền tối cần ≥0,65 và trên nền sáng cần ≥0,72, lấy mức cao hơn
             rồi làm tròn lên. Bản 0,42 đo được 1,12:1 — vô hình ở cả hai nền. */
          p.setAttribute('stroke-opacity',(0.74+0.22*sh).toFixed(2));
          elEdges.appendChild(p);
        });
      }
    }

    /* ---------------------------------------------------------------- vẽ lại toàn bộ */
    function render(focus){
      var st=STATE, filters=filtersOf(st), other=st.c;
      DIRTY=false;
      sizeCanvas();
      railOpen();
      var pend=st.pend || firstFreeDim(st);
      /* `used` CHỈ ÁP CHO CHIỀU CẮT LÁT. Chiều đổi-trường và chiều nhân tử tự khoá bằng một điều
         kiện CÓ SỐ HỌC phía sau (`md.root === chỉ số đang xem` · `fbranch(...)` khác null), nên
         thêm luật "một lần một đường" cho chúng là thêm một luật không có phép đo đỡ lưng. */
      if(isCut(pend) && used(st.path,pend)) pend=firstFreeDim(st);
      /* Chiều đang chờ có thể HẾT hợp lệ mà không ai bấm gì: đổi chỉ số điểm đầu từ Revenue sang
         ME làm `Revenue mix` mất hiệu lực. Rơi về chiều hợp lệ đầu tiên thay vì vẽ một bậc sai.
         KHÔNG CÒN CHIỀU NÀO HỢP LỆ THÌ `pend` PHẢI LÀ `null` (sửa 28/08/2026). Bản trước để nó ở
         lại một chiều KHÔNG hợp lệ, và ba khối chữ của trang đọc thẳng từ nó nên cả ba cùng nói
         sai ở bậc sâu nhất: `#uab-hint` in "0 ô ở bậc Project… Bấm một ô để bổ tiếp" (bảo bấm vào
         một ô không tồn tại), `#uab-status` in "bậc tiếp theo Project (0 ô)" (khai một bậc không
         có), còn `#uab-class` in "Kỳ so sánh không ghép được lát nào ở tầng này" — một lý do SAI
         HẲN, vì kỳ so sánh ghép được bình thường, chỉ là hết chiều để bổ. Trang tự khai còn một
         bậc rồi không đưa ra bậc đó: chính ba dòng ấy làm người đọc kết luận trang hỏng. */
      if(!dimState(st,filters,pend).ok){
        var alt=null;
        for(var pi=0;pi<DIMS.length && !alt;pi++)
          if(dimState(st,filters,DIMS[pi][0]).ok) alt=DIMS[pi][0];
        pend=alt;
      }
      var NODIM=!pend, LEFT=[], OPEN=[], OPENDIMS=[];
      if(NODIM) DIMS.forEach(function(dd){
        /* Chỉ kể chiều CÒN TRONG DANH SÁCH. Chiều đã bổ ở bậc trên không phải "còn lại" — nó nằm
           sẵn trên dải đường-đang-đứng, kể lại là làm câu dài ra mà không thêm gì. */
        var stt=dimState(st,filters,dd[0]);
        if(stt.ok || stt.why===CFG.why.used) return;
        /* HAI DANH SÁCH, KHÔNG PHẢI MỘT. Chiều mà người đọc GỠ ĐƯỢC (đổi chỉ số một cú bấm là mở)
           đi vào vế "lối đi tiếp"; chiều khoá vì chính tập lát này ở lại vế "còn trong danh sách"
           kèm lý do như cũ. Trộn hai loại vào một danh sách là bắt người đọc tự đoán dòng nào là
           lời từ chối và dòng nào là lối ra. */
        var ways=openWays(st,filters,dd[0],dd[1]);
        if(ways.length){
          ways.forEach(function(w){ OPEN.push(w); });
          OPENDIMS.push(dd[1]);
          return;
        }
        LEFT.push(fill(CFG.nodim_left_one,{dim:dd[1], why:stt.why}));
      });
      var OPENTXT = NODIM
        ? (OPEN.length ? fill(CFG.nodim_open,{list:OPEN.join(' · ')}) : CFG.nodim_open_none)
        : '';
      var LEFTTXT=LEFT.length ? fill(CFG.nodim_left,{list:LEFT.join(' · ')}) : '';
      var open=!!st.on;

      CMPINS.forEach(function(r){ r.checked=(r.value===other); });

      /* ---- lớp 0: các chỉ số lõi, mỗi cái một node ---- */
      var levels=[], base=agg({},null,AG(st)), bd=derive(base,AC(st));
      elRoots.textContent='';
      /* CHỈ SỐ CỦA LỚP 0 khác chỉ số ĐANG XEM kể từ 03/09/2026: đứng ở `Nhân tử: %CR_Tổng` thì
         `st.i` là `cr`, nhưng node được bật ở hàng gốc vẫn phải là `Re` — nơi đường bổ mọc ra. */
      var i0=rootOf(st);
      var lv0={nodes:[], sel:0};
      ROOTS.forEach(function(rr,ix){
        var f=rr[0];
        var item={code:f, label:mlabel(f), row:base, dr:bd, field:f,
                  d:dAbs(base,f,other), n:Math.round(base.n_ok||0), cutd:[]};
        var b=nodeBox(item,other,st,null,f===i0 && !st.path.length);
        b.classList.add(ROOTHOOK);
        b.dataset.i=f;
        b.setAttribute('aria-pressed', String(f===i0));
        b.addEventListener('click',function(){
          /* Đổi chỉ số ở lớp 0 thì GIỮ các bậc CẮT LÁT và BỎ các bậc đổi-trường/nhân-tử: chuỗi
             đổi-trường cũ mọc ra từ chỉ số cũ, giữ nó lại là để cây khai `Re → Transfer` trong khi
             hàng gốc đang bật `ME tổng` — ba con số đều thật, và cây nói một chuyện không có. */
          go({i:f,c:other,path:st.path.filter(function(s){ return isCut(s.d); }),
              pend:st.pend,on:true,g:st.g.slice()},true,null);
        });
        elRoots.appendChild(b);
        lv0.nodes.push({el:b, val:base[f+'_cur']||0, sev:b.dataset.sev});
        if(f===i0) lv0.sel=ix;
      });
      levels.push(lv0);

      /* ---- các lớp ĐÃ CHỌN: anh em của từng bậc vẫn ở lại, bấm là đổi nhánh ---- */
      elMids.textContent='';
      st.path.forEach(function(step,k){
        /* PHÁT LẠI MỘT BẬC GIỮA CÂY bằng ĐÚNG bộ lọc và ĐÚNG chỉ số của bậc ấy — không phải bộ
           lọc/chỉ số ở cuối đường. `filtersAt` bỏ qua bậc đổi-trường (chúng không lọc lát) và
           `metricAt` trả chỉ số đang có hiệu lực TẠI bậc đó. */
        var mk=metricAt(st,k), gf=filtersAt(st.path,k);
        var kids=kidsOf({i:mk,c:other,path:st.path.slice(0,k),g:st.g}, gf, step.d);
        var pRow=agg(gf,null,AG(st));
        var sp=splitKids(kids,step.d,other,mk,pRow,step.v);
        var shown=sp.list;
        var box=el('div','nvlevel'), lv={nodes:[], sel:0, dim:step.d,
                                         total:sp.total, shown:sp.shown};
        shown.forEach(function(kd,ix){
          var shareTxt=(kd.share===null||kd.share===undefined)?null:pct(Math.abs(kd.share));
          var b=nodeBox(kd,other,st,shareTxt, kd.code===step.v && k===st.path.length-1);
          b.dataset.d=step.d; b.dataset.v=kd.code;
          b.setAttribute('aria-pressed', String(kd.code===step.v));
          b.addEventListener('click',function(){
            if(kd.other){ OFF[step.d]={}; render(null); return; }
            var np=st.path.slice(0,k); np.push({d:step.d,v:kd.code});
            /* Bấm một anh em ở bậc ĐỔI TRƯỜNG / NHÂN TỬ là đổi luôn chỉ số đang xem sang chính
               node ấy; bấm anh em ở bậc CẮT LÁT thì chỉ số giữ nguyên của bậc đó. */
            go({i:isCut(step.d)?mk:kd.code,c:other,path:np,pend:null,g:st.g.slice()},true,null);
          });
          box.appendChild(b);
          lv.nodes.push({el:b, val:nodeWeight(kd), sev:b.dataset.sev});
          if(kd.code===step.v) lv.sel=ix;
        });
        elMids.appendChild(box);
        /* MẪU SỐ CỦA ĐỘ DÀY DÂY: node cha của lớp này mang giá trị của CHỈ SỐ, nhưng khi chỉ số là
           một tỉ số hoặc một nhân tử thì con số đó không phải cái mà các ô con chia nhau. Tổng
           trọng số của chính lớp con mới là mẫu số đúng — và với chiều cắt lát thường thì nó BẰNG
           ĐÚNG giá trị node cha, nên nhánh này không đổi một pixel nào của sân UA. */
        if(needPV(st,k,step.d)) lv.pv=lv.nodes.reduce(function(a,n){ return a+(n.val||0); },0);
        levels.push(lv);
      });

      /* ---- lớp ĐANG CHỜ CHỌN: đây là "các node tiếp theo" mở ra sau cú bấm vừa rồi ---- */
      var row0=agg(filters,null,AG(st));
      var kids=(open && pend && dimState(st,filters,pend).ok) ? kidsOf(st,filters,pend) : [];
      var spN=splitKids(kids,pend,other,st.i,row0,null);
      var shownN=spN.list;
      elGrid.textContent='';
      var lvN={nodes:[], sel:-1, dim:pend, total:spN.total, shown:spN.shown};
      shownN.forEach(function(k2){
        var shareTxt=(k2.share===null||k2.share===undefined)?null:pct(Math.abs(k2.share));
        var b=nodeBox(k2,other,st,shareTxt,false);
        b.dataset.d=pend; b.dataset.v=k2.code;
        b.addEventListener('click',function(){
          /* Bấm vào rổ gộp = TICK LẠI cả rổ (mở nó ra thành từng ô), không phải bổ xuống — nó không
             phải một giá trị của chiều nên không có bậc nào để bổ. */
          if(k2.other){ OFF[pend]={}; render(null); return; }
          /* GÓI LÀ LÁ. Sổ cơ cấu gói không có chiều nào dưới gói, và một gói không phải một chỉ
             số — nên cú bấm ở đây KHÔNG bổ tiếp (đẩy `{d:'pkg', v:'1Y'}` vào đường bổ là bịa ra
             một bậc mà `agg` không lọc được) và KHÔNG đổi chỉ số. Nút vẫn là nút để bàn phím đi
             qua được, nhưng nó khai `aria-disabled` và mang chữ lý do — một nút im lặng không làm
             gì là cách chắc chắn nhất để người đọc kết luận trang hỏng. */
          if(k2.leaf) return;
          /* BA LOẠI CHIỀU ĐỀU ĐẨY MỘT BẬC (Leader MKT 03/09/2026 — "chọn tới platform rồi phải bổ
             tiếp được xuống User × CR × ARPPU"). Trước lượt này, bấm một node của chiều đổi-trường
             hay chiều nhân tử chỉ ĐỔI CHỈ SỐ và giữ nguyên đường bổ — nên hàng vừa mở ra BIẾN MẤT
             ngay sau cú bấm, và cây không bao giờ sâu quá số chiều cắt lát. Nay chúng thành bậc
             thật: hàng ở lại, anh em ở lại (bấm là đổi nhánh), và bên dưới còn bổ tiếp được.
             Khác nhau còn lại đúng một điều, và nó nằm ở `filtersAt`: bậc cắt lát thì THÊM BỘ LỌC,
             hai loại kia thì KHÔNG — chúng đổi đang-đo-cái-gì, không đổi đo-trên-lát-nào. */
          var np=st.path.slice(); np.push({d:pend,v:k2.code});
          go({i:isCut(pend)?st.i:k2.code,c:other,path:np,pend:null,on:true,g:st.g.slice()},
             true,null);
        });
        elGrid.appendChild(b);
        lvN.nodes.push({el:b, val:nodeWeight(k2), sev:b.dataset.sev});
      });
      if(needPV(st,st.path.length,pend))
        lvN.pv=lvN.nodes.reduce(function(a,n){ return a+(n.val||0); },0);
      /* LỚP CHỜ RỖNG VẪN ĐƯỢC ĐẨY VÀO — đây là phép vá lỗi "ngõ cụt câm" (28/08/2026). Số ô chọn
         chiều buộc chặt vào `levels.length-1`, nên bỏ lớp rỗng ra khỏi `levels` là XOÁ HẲN ô chọn
         của khe cuối: đo thật ở bậc sâu nhất, bấm `Android` xong số ô chọn vẫn là 4 và ô gần nhất
         nằm PHÍA TRÊN node vừa bấm 52px (1440×900) / 71px (988×596), vẫn ghi `Platform (4)` —
         trông y như điều khiển của lớp đã mở. Ô không bị đẩy khỏi khung, nó KHÔNG TỒN TẠI.
         `layout` đã được dạy nhận một lớp rỗng (xem nhánh `!xs[k+1].length`). */
      if(lvN.nodes.length || open) levels.push(lvN);

      /* ---- Ô CHỌN CHIỀU: MỘT ô cho MỖI KHE giữa hai bậc, nằm ngay trong lớp thế giới.
         Ô ở khe thứ g quyết định phép bổ từ bậc g xuống bậc g+1, nên đổi nó là CẮT cây từ khe đó
         xuống. Lựa chọn không hợp lệ thì `disabled` KÈM CHỮ LÝ DO ngay trong nhãn (không chỉ trong
         `data-why`): danh sách bung ra mà thấy một dòng xám không giải thích thì người đọc đi tìm
         chiều đó ở chỗ khác. ---- */
      elPicks.textContent='';
      var PICKS=[];
      for(var g=0; g<levels.length-1; g++) (function(gi){
        var upto=st.path.slice(0,gi), gf=filtersAt(st.path,gi), gm=metricAt(st,gi);
        var curDim=(gi<st.path.length) ? st.path[gi].d : pend;
        var last=(gi===levels.length-2);
        var wrap=el('div','nvpick'+(last?' on':''));
        var sel=document.createElement('select');
        sel.className='nvsel';
        sel.dataset.pick=String(gi);
        sel.setAttribute('aria-label', fill(CFG.pick_label,{n:gi+1}));
        /* KHÔNG CÒN CHIỀU HỢP LỆ thì ô chọn phải có một dòng NÓI ĐÚNG TÌNH TRẠNG ở vị trí đang
           hiện. Không có dòng này thì trình duyệt tự chọn giúp dòng đầu tiên — một chiều xám bất
           kỳ — và ô chọn trông y như đang mở được chiều đó. */
        if(!curDim){
          var o0=document.createElement('option');
          o0.value='';
          /* Ô CHỌN NÓI CÙNG MỘT ĐIỀU VỚI KHỐI CHỮ. Đây chính là chỗ Leader chụp màn hình, nên để
             nó chỉ nói "hết" trong khi khối chữ ngay dưới nói "còn lối" là bắt người đọc tin dòng
             bi quan hơn — và người đọc tin dòng nằm gần cú bấm của mình. Bản có lối đi tiếp NỐI TỪ
             `nodim_pick` bên Python, nên phép (25) của cổng (tìm `NODIM_PICK` là CHUỖI CON của
             dòng đang hiện) vẫn bắn đúng chỗ. */
          o0.textContent = OPENDIMS.length
            ? fill(CFG.nodim_pick_open,{dims:OPENDIMS.join(' · ')})
            : CFG.nodim_pick;
          o0.disabled=true; o0.selected=true;
          sel.appendChild(o0);
        }
        DIMS.forEach(function(dd){
          var d=dd[0], stt=dimState({i:gm,c:other,path:upto,pend:null,g:st.g}, gf, d);
          var o=document.createElement('option');
          o.value=d;
          o.textContent=dd[1]+(stt.ok&&stt.n?' ('+stt.n+')':'')+(stt.ok?'':' — '+stt.why);
          if(!stt.ok){ o.disabled=true; o.dataset.why=stt.why; }
          if(d===curDim) o.selected=true;
          sel.appendChild(o);
        });
        sel.addEventListener('change',function(){
          /* Cắt cây từ khe `gi` xuống thì chỉ số đang xem cũng phải lùi về chỉ số CỦA BẬC ĐÓ —
             giữ chỉ số cuối đường là đứng ở `%CR_Tổng` trong khi đường bổ đã cắt mất bậc nhân tử
             sinh ra nó. */
          go({i:gm,c:other,path:st.path.slice(0,gi),pend:sel.value,on:true,g:st.g.slice()},
             true,null);
        });
        wrap.appendChild(sel);
        wrap.appendChild(el('span','nvcaret','▾'));
        wrap.dataset.gap=String(gi);
        if(last) wrap.id=ns+'-dims';
        elPicks.appendChild(wrap);
        PICKS.push({el:wrap, gap:gi});
      })(g);
      layout(levels);
      /* Ô chọn đặt SAU khi xếp cây: nó neo vào giữa khe, mà khe chỉ biết được sau khi biết node cha
         nằm đâu và hàng con bắt đầu từ đâu. */
      PICKS.forEach(function(pk){
        var up=levels[pk.gap], dn=levels[pk.gap+1], pn=up.nodes[Math.max(0,up.sel)];
        if(!pn||!dn){ pk.el.style.display='none'; return; }
        var pw=pk.el.offsetWidth||150, ph=pk.el.offsetHeight||30, top;
        if(dn.nodes.length){
          top=Infinity;
          dn.nodes.forEach(function(nd){ top=Math.min(top,nd.y); });
          top=(pn.y+pn.h+top)/2-ph/2;
        } else {
          /* LỚP CHỜ RỖNG: ô chọn NEO NGAY DƯỚI NODE ĐANG ĐỨNG, không neo giữa một khe không có
             đáy. Người đọc vừa bấm một node và đang nhìn XUỐNG DƯỚI nó — đặt ô chọn ở đó thì câu
             "Nhân tử — chỉ phân rã được khi đang xem Transfer hoặc Web" rơi vào đúng tầm mắt,
             thay vì nằm trong ô chọn ở khe TRÊN mà không ai nghĩ tới việc mở ra. */
          top=pn.y+pn.h+18;
        }
        /* Ô chọn RỘNG HƠN node (còn thanh lọc và chip đếm bên cạnh), nên canh giữa theo node cha là
           nó thò ra ngoài mép thế giới — mà mép thế giới chính là giới hạn kéo, nên phần thò ra
           KHÔNG kéo tới được: người đọc thấy "ntry (13)" thay vì "Country (13)". */
        var px=pn.x+pn.w/2-pw/2;
        if(pw<WORLD.w) px=Math.max(4, Math.min(WORLD.w-pw-4, px));
        pk.el.style.left=Math.round(px)+'px';
        pk.el.style.top=Math.round(top)+'px';
      });
      drawEdges(levels);
      /* THÊM MỘT BẬC thì canh lại cả cây, CÙNG MỘT BẬC thì chỉ nhích tối thiểu. Chỉ "nhích tối
         thiểu" thôi thì sau vài bậc cây dạt hẳn sang phải và nửa trái sân bỏ trống; canh lại MỌI
         lần thì mắt mất chỗ neo vào node vừa bấm. Và không canh lại khi phép canh đòi thu nhỏ dưới
         0,62 — chữ trong node lúc đó không đọc được nữa. */
      if(elTip) elTip.style.display = open ? 'none' : '';
      var depth=levels.length, grew=(!FITTED || depth!==DEPTH);
      FITTED=true; DEPTH=depth;
      if(grew && fitK()>=0.62){ fit(); }
      else if(grew){ focusPair(levels); }
      else {
        var last=levels[levels.length-1], lo=Infinity, hi=-Infinity, y0=0, y1=0;
        last.nodes.forEach(function(nd){
          lo=Math.min(lo,nd.x); hi=Math.max(hi,nd.x+nd.w); y0=nd.y; y1=nd.y+nd.h;
        });
        if(isFinite(lo)) ensure({x:lo,y:y0,w:Math.min(hi-lo, viewBox().width/VIEW.k-52),h:y1-y0});
      }

      /* ---- KHỐI GỘP NGUỒN: một ô tick, đứng RIÊNG khỏi các khối lọc ----
         Nó không đổi thứ HIỆN RA (việc của bộ lọc) mà đổi node LÀ CÁI GÌ, nên nó KHÔNG vào chip
         đếm `{k}/{n} ô` và — khác bộ lọc — nó VÀO hash. Khoá kèm LÝ DO THÀNH CHỮ khi chiều đang bổ
         không phải chiều của nhóm; không bao giờ để nó biến mất, vì nút biến mất thì người đọc đi
         tìm nó ở chỗ khác. */
      [].slice.call(elPane.querySelectorAll('input[data-merge]')).forEach(function(cb){
        var g=groupOf(cb.dataset.merge);
        if(!g) return;
        /* Mở khoá ở HAI trường hợp, và trường hợp thứ hai là bắt buộc: đang ĐỨNG TRÊN node gộp
           (`st.i` là mã nhóm) thì chiều cơ cấu tự khoá lại — cùng luật với `Paid–Organic` khi đang
           xem Paid User — nên nếu chỉ mở khoá theo chiều đang bổ thì người đọc bấm vào `Transfer`
           một lần là không bao giờ bỏ tick lại được. */
        var okDim=(pend===g.dim || st.i===g.code);
        cb.checked=st.g.indexOf(g.code)>=0;
        cb.disabled=!okDim;
        var wrap=cb.closest('.nvchk'), why=wrap?wrap.parentNode.querySelector('.nvwhy'):null;
        if(why) why.textContent = okDim ? g.why
                                        : fill(CFG.why.merge_dim,{name:dimName(g.dim)});
      });

      /* ---- KHỐI PHẠM VI: hai radio, KHÔNG BAO GIỜ bị khoá ----
         Khác ô tick gộp ở đúng chỗ đó: gộp gắn với một chiều nên nó khoá theo chiều đang bổ, còn
         phạm vi áp cho mọi chiều/mọi điểm đầu/mọi bậc. Một ô phạm vi xám ở một bậc nào đó là nói
         dối về thứ nó đang làm. */
      [].slice.call(elPane.querySelectorAll('input[data-scope]')).forEach(function(rb){
        rb.checked = (rb.dataset.scope === (st.s||SCOPE_DEF));
      });

      /* ---- SIDEBAR LỌC: một ô cho MỖI chiều đang có, đứng yên một chỗ ----
         Đếm theo BẬC ĐANG HIỆN của chiều đó nếu có (số ô thật đang bị giấu), nếu chiều đó chưa có
         bậc nào trên sân thì đếm trên toàn bộ danh sách giá trị của gói lá. Chip đếm CHỈ hiện khi
         đang lọc: nó là lời khai "bạn đang không nhìn thấy hết", mà tỉ trọng và mức đóng góp thì vẫn
         tính trên TOÀN BỘ ô của bậc. */
      var lvlOf={};
      levels.forEach(function(lv){ if(lv.dim) lvlOf[lv.dim]=lv; });
      var elBox=document.getElementById(ns+'-findbox');
      /* Ngưỡng 520px chứ không 760: khung nhúng artifact thường rộng 700–1100, mà ở đó vẫn thừa
         chỗ cho sidebar — gấp sẵn khiến người xem tưởng trang không có bộ lọc. */
      if(elBox && !SIDEINIT){ SIDEINIT=true; elBox.open = viewBox().width>=520; }
      /* GIỮ CHỖ CUỘN. Mỗi lần tick là cả sidebar dựng lại, và danh sách mới bắt đầu từ đầu — người
         đọc vừa tick ô thứ 11 thì bị ném về ô thứ 1 rồi phải cuộn lại. */
      var keepRail=elRail?elRail.scrollTop:0, keepBox={};
      [].slice.call(elFind.querySelectorAll('.nvchecks')).forEach(function(b){
        keepBox[b.dataset.find]=b.scrollTop;
      });
      elFind.textContent='';
      CUT.forEach(function(d){
        var vals=META[CFG.meta_of[d]]||[];
        if(vals.length<2) return;
        var lv=lvlOf[d], off=offOf(d);
        var total=lv?lv.total:vals.length;
        var nOff=vals.filter(function(v){ return off[v.code]; }).length;
        var shown=lv?lv.shown:(vals.length-nOff);
        /* Ô đang nằm trên đường bổ thì KHOÁ tick: bỏ nó là tự cắt mất chỗ mình đang đứng. */
        var lockCode=null;
        st.path.forEach(function(sx){ if(sx.d===d) lockCode=sx.v; });

        var row=document.createElement('details');
        row.className='nvfindrow';
        row.open=(d in OPENDIM) ? !!OPENDIM[d] : (d===pend);
        var head=document.createElement('summary');
        head.className='nvfindhead';
        /* Ghi trạng thái gấp/mở CHỈ khi người đọc tự bấm. Bắt sự kiện `toggle` thì lần mở TỰ ĐỘNG
           (chiều đang bổ) cũng bị ghi lại như một lựa chọn của người đọc. Bấm vào summary xảy ra
           TRƯỚC khi `open` lật, nên `!row.open` chính là trạng thái sắp tới. */
        head.addEventListener('click',function(){ OPENDIM[d]=!row.open; });
        head.appendChild(el('span','',dimName(d)));
        if(nOff) head.appendChild(el('span','nvcount',fill(CFG.count_tpl,{k:shown,n:total})));
        row.appendChild(head);

        var qs=String(Q[d]||'').trim().toLowerCase();
        var sInp=document.createElement('input');
        sInp.type='search'; sInp.className='nvsearch'; sInp.dataset.find=d;
        sInp.placeholder=CFG.search_ph;
        sInp.setAttribute('aria-label',fill(CFG.search_label,{dim:dimName(d)}));
        sInp.value=String(Q[d]||'');
        sInp.addEventListener('input',function(){
          Q[d]=sInp.value;
          REFOCUS={dim:d, search:true, pos:sInp.selectionStart};
          render(null);
        });
        sInp.addEventListener('keydown',function(e){ e.stopPropagation(); });
        row.appendChild(sInp);

        var box=el('div','nvchecks');
        box.dataset.find=d;
        vals.filter(function(v){
          if(!qs || v.code===lockCode) return true;
          return String(v.label||'').toLowerCase().indexOf(qs)>=0
              || String(v.code||'').toLowerCase().indexOf(qs)>=0;
        }).forEach(function(v){
          var wrap=el('div','nvchk');
          var lab=el('label');
          var cb=document.createElement('input');
          cb.type='checkbox'; cb.dataset.find=d; cb.value=v.code;
          cb.checked=!off[v.code] || v.code===lockCode;
          if(v.code===lockCode){ cb.disabled=true; cb.title=CFG.lock_why; }
          cb.addEventListener('change',function(){
            if(cb.checked) delete offOf(d)[v.code]; else offOf(d)[v.code]=true;
            REFOCUS={dim:d, code:v.code};
            render(null);
          });
          cb.addEventListener('keydown',function(e){ e.stopPropagation(); });
          lab.appendChild(cb);
          lab.appendChild(el('span','',v.label));
          wrap.appendChild(lab);
          /* ONLY = giữ đúng ô này, bỏ tick mọi ô còn lại. Ô đang nằm trên đường bổ vẫn phải giữ. */
          var only=el('button','nvonly',CFG.act_only);
          only.type='button'; only.dataset.only=v.code; only.dataset.find=d;
          only.addEventListener('click',function(){
            var m={};
            vals.forEach(function(x){
              if(x.code!==v.code && x.code!==lockCode) m[x.code]=true;
            });
            OFF[d]=m;
            REFOCUS={dim:d, code:v.code};
            render(null);
          });
          wrap.appendChild(only);
          box.appendChild(wrap);
        });
        row.appendChild(box);

        var acts=el('div','nvacts');
        [[CFG.act_all,false],[CFG.act_none,true]].forEach(function(a){
          var bt=el('button','nvact',a[0]);
          bt.type='button'; bt.dataset.act=(a[1]?'none':'all'); bt.dataset.find=d;
          bt.addEventListener('click',function(e){
            e.preventDefault();
            var m={};
            if(a[1]) vals.forEach(function(v){ if(v.code!==lockCode) m[v.code]=true; });
            OFF[d]=m;
            render(null);
          });
          acts.appendChild(bt);
        });
        row.appendChild(acts);
        elFind.appendChild(row);
      });
      [].slice.call(elFind.querySelectorAll('.nvchecks')).forEach(function(b){
        var v=keepBox[b.dataset.find];
        if(v) b.scrollTop=v;
      });
      if(elRail && keepRail) elRail.scrollTop=keepRail;

      /* ---- đường đang đứng ---- */
      elCrumb.textContent='';
      /* Tầng đầu là ĐIỂM ĐẦU của đường bổ — không phải một bậc bổ, nên nó là `div` chứ không phải
         nút và KHÔNG mang class `crumb` (cổng đếm bậc bổ theo `.crumb`, thêm nó vào là lệch phép
         đếm).
         `rootOf(st)` chứ KHÔNG `st.i`: bậc đổi-trường/nhân-tử đầu tiên trên đường khai node cha mà
         nó mọc ra, nên đứng ở `Re → Revenue mix: Transfer → Nhân tử: %CR_Tổng` thì đỉnh dải vẫn
         là `Revenue`. Đường bổ bắt đầu từ `Orders` hay `ME tổng` thì đỉnh in đúng hai chỉ số ấy —
         nó là điểm đầu CỦA ĐƯỜNG NÀY, không phải một chuỗi đóng băng. Bản Python `_stage()` dựng
         sẵn `ML.en(roots[0])` ở đúng ô này, và ở trạng thái mở trang (`path` rỗng) hai bên ra cùng
         một chuỗi — phép (29) so từng ký tự chỗ khác, còn chỗ này là hợp đồng của (11) và (3). */
      var liM=el('li');
      var mDiv=el('div','nvmetric', L[rootOf(st)]);
      mDiv.id=ns+'-metric';
      mDiv.title=CFG.metric_why;
      liM.appendChild(mDiv);
      elCrumb.appendChild(liM);
      var steps=[{d:null,v:null}].concat(st.path);
      steps.forEach(function(s,ix){
        var li=el('li');
        li.appendChild(el('span','xsep','↓'));   /* dải dọc thì mũi tên phải chỉ xuống */
        var b=el('button','xbtn crumb', ix ? stepText(s) : CFG.root_label);
        b.type='button';
        if(ix===steps.length-1) b.setAttribute('aria-current','page');
        b.addEventListener('click',function(){
          var drop=st.path[ix];
          go({i:metricAt(st,ix),c:other,path:st.path.slice(0,ix),pend:null,on:ix>0,
              g:st.g.slice()},true, drop ? {d:drop.d, v:drop.v} : null);
        });
        li.appendChild(b);
        elCrumb.appendChild(li);
      });

      /* ---- dải đọc: chỗ đang đứng (tab Appendix) ---- */
      var row=agg(filters,null,AG(st)), dr=derive(row,AC(st));
      var note=cardNote(row,dr,st.i,other,null,Object.keys(filters));
      elNow.textContent='';
      elNow.appendChild(el('span','xname', mlabel(st.i)+' · '+CFG.here));
      elNow.appendChild(el('span','xval card-num', mtxt(row,st.i)));
      var nn=dr['n_'+st.i+'_'+other], cv=dr['cover_'+st.i+'_'+other], dtxt0;
      /* TRUYỀN `ref` Ở ĐÂY, KHÔNG ĐƯỢC QUÊN — đây là chỗ gọi ANH EM của `cardNote` nhánh
         `here_ratio`, và hai chỗ in ra CÙNG MỘT con số cách nhau đúng một dòng trong cùng khối
         `#<ns>-cur`. Bản 05/09/2026 thêm `ref` cho chỗ kia mà sót chỗ này, và cái giá đo được ngay
         trên trang đã dựng: `PoP: −0,32 điểm` đứng cạnh `đổi −17,1%` — MỘT mức đổi, HAI đơn vị,
         HAI con số. Đúng lớp lỗi §36 mà trang này đã trả giá hai lần, và không phép cổng nào bắt
         được vì cả hai con số đều thật. */
      if(isRatio(st.i))
        dtxt0=mdtxt(st.i,mdelta(row,st.i,other),mval(row,st.i,other))
              +' (n='+Math.round(row.n_ok||0)+' lát của ô)';
      else if(!nn) dtxt0='—';
      else if(cv!==null && cv<TH.cover_min)
        dtxt0=fmtAbs(st.i,dAbs(row,st.i,other))+' (n='+nn+' lát ghép)';
      else dtxt0=signed(dr['d_'+st.i+'_'+other])+' (n='+nn+' lát ghép)';
      elNow.appendChild(el('span','xd', CFG.cmp_label[other]+': '+dtxt0));
      var chwrap=el('span','xchips');
      note.chips.forEach(function(c){ chwrap.appendChild(chip(c[0],c[1])); });
      chwrap.appendChild(chip(Math.round(row.n_ok||0)+' lát trong ô','t2'));
      elNow.appendChild(chwrap);
      var nz=el('span','xnote');
      nz.appendChild(el('i','',note.text));
      /* KHỐI ĐỌC IN ĐỦ SỐ, kể cả khi độ phủ thấp — mặt node chặn `%` dưới `cover_min` vì ở đó tỉ
         số đứng cạnh một con số `Re` lớn hơn mẫu số của nó; ở đây cả tử lẫn mẫu đều in ra nên con
         số tái lập được ngay tại chỗ (`Me/Re 7,0% = 19,2 / 275,2 tr` ở `Thị trường khác`, phủ
         34%), và chip độ phủ đứng ngay trên nó. Đây là nơi ở chính thức của mẫu số (§29). */
      nz.appendChild(el('i','',extraLine(row,dr,readNames(),Object.keys(filters))));
      var rn=readNote();
      if(rn) nz.appendChild(el('i','',rn));
      elNow.appendChild(nz);

      var mdp=mdim(pend), fdp=fdim(pend), udp=udim(pend);
      /* Bổ một TỈ SỐ theo chiều cắt lát thì câu dẫn phải nói ra là mỗi ô tách làm hai phần — nếu
         không, người đọc thấy bốn dòng số trên node mà không biết hai dòng giữa là gì. */
      var bdp=bdim(pend);
      var hintKey = udp ? (udp.hint_key||'usage')
                        : bdp ? (bdp.hint_key||'pkg')
                        : fdp ? (fdp.hint_key||'factor')
                        : (mdp ? (mdp.hint_key||'mix') : (isRatio(st.i) ? 'mixrate' : 'cut'));
      elHint.textContent = !open
        ? CFG.hint.none
        : (NODIM ? fill(CFG.hint.nodim,{metric:mlabel(st.i), open:OPENTXT, left:LEFTTXT})
                 : fill(CFG.hint[hintKey]||CFG.hint.cut,
                        {dim:dimName(pend), metric:mlabel(st.i), n:kids.length}));

      if(!open) elClass.innerHTML=esc(CFG.empty_prompt);
      else if(NODIM)
        elClass.innerHTML=esc(fill(CFG.class_nodim,{metric:mlabel(st.i), open:OPENTXT,
                                                    left:LEFTTXT}));
      else if(udp){
        /* CÂU CỦA LỚP `Prod Usage` KHÔNG CÓ VẾ "Σ = Δ", và đó là điều khoản chứ không phải một chỗ
           quên. Mọi lớp khác của trang kết bằng một phép cộng khép; bốn tỉ số này không cộng lại
           thành gì, nên viết câu của nó theo khuôn kia là HỨA một phép cộng không tồn tại.
           Thứ nó phải nói thay vào đó là hai chuyện người đọc không tự biết được: kỳ đối chiếu của
           riêng bốn dòng này là THÁNG DƯƠNG LỊCH (khác kỳ của cả trang), và ô đang đứng có phải là
           một phép gộp nhiều sản phẩm hay không — nếu có thì nó KHÔNG còn là một dòng của nguồn. */
        var ubc=usageBox(st,filters);
        elClass.innerHTML = ubc.ok
          ? esc(fill(ubc.multi ? CFG.usage_class_multi : CFG.usage_class,
                     {n:ubc.prods.length, w:usgWeights(),
                      pop:usgMonth('pop'), yoy:usgMonth('yoy')}))
          : esc(ubc.why||'');
      }
      else if(fdp){
        /* CÂU CỦA CẢ LỚP NHÂN TỬ IN ĐỦ HAI VẾ của phép kiểm cộng: Σ ba đóng góp và mức đổi của node
           cha. In mỗi phần lệch thì một số 0 không nói được nó đang so cái gì với cái gì. */
        var LMc=lmdi(row,other,fbranch(fdp,st.i)||fdp);
        elClass.innerHTML = LMc.ok
          ? esc(fill(CFG.factor_class,{n:LMc.parts.length, metric:mlabel(st.i),
                                       sum:signed(LMc.sum/1e6,1,' tr VND'),
                                       droot:signed(LMc.d/1e6,1,' tr VND')}))
          : esc(CFG.factor_class_na);
      }
      else if(bdp){
        /* CÂU CỦA LỚP SỔ in BA vế, không hai. Hai vế đầu là phép kiểm cộng (Σ hai phần và mức đổi
           của SỔ) — y như mọi lớp Mix-vs-Rate. Vế thứ ba là phép ĐỐI SOÁT HAI SỔ, và nó phải có
           mặt LUÔN LUÔN, kể cả khi lệch bằng 0: node in một con số, sổ in một con số khác, và
           người đọc không có cách nào biết vì sao nếu trang không nói.
           Đo kỳ 2026-07 ở `prod:MA`: sổ phủ 10/24 ô, ARPPU sổ 426.292 so với 418.373 của node. */
        var pkc=pkgKids(bdp,filters,st.i,other), msum2=0, nhole2=0;
        pkc.kids.forEach(function(k){ msum2+=k.mr.sum; if(k.mr.hole) nhole2++; });
        var bx=pkc.box, txt='';
        if(bx.gap) txt=esc(pkgWhy(bdp,bx.gap,st.i));
        else {
          /* BA CON SỐ CỦA MỘT PHÉP CỘNG PHẢI CÙNG MỘT THANG. `mbase` là mức tỉ số của SỔ ở kỳ
             đối chiếu — cùng mẫu số mà từng ô con dùng (`k.mr.base`), nên `Σ = Δ` vẫn đọc ra đúng
             trên màn hình sau khi đổi thang. Thiếu nó thì câu tổng kết in ĐIỂM còn node cha in %,
             và người đọc cộng con lại không ra cha. */
          var mbase2=(pkc.kids[0]&&pkc.kids[0].mr) ? pkc.kids[0].mr.base : null;
          txt=esc(fill(nhole2?CFG.pkg_class_resid:CFG.pkg_class,
            {metric:mlabel(st.i), sum:mdtxt(st.i,msum2,mbase2), d:mdtxt(st.i,pkc.d,mbase2),
             resid:mdtxt(st.i,msum2-pkc.d,mbase2), n:nhole2}));
          var bA=row[PAIRA[st.i]+'_cur'], bB=row[PAIRB[st.i]+'_cur'];
          var bval=mval(row,st.i,'cur');
          var rec={k:bx.dung.length, n:bx.nNode, metric:mlabel(st.i),
                   pre:fmtVal(PAIRA[st.i],pkc.A[0]), pdon:vn(pkc.B[0],0),
                   bre:fmtVal(PAIRA[st.i],bA||0), bdon:vn(bB||0,0),
                   pval:flvl(st.i,pkc.arppu[0]), bval:flvl(st.i,bval),
                   /* `lech` là hiệu HAI MỨC của cùng một tỉ số ở CÙNG kỳ (sổ so với node), nên
                      mẫu số của nó là mức của NODE — không phải mức kỳ đối chiếu. */
                   lech:(bval===null||bval===undefined)?'—'
                        :mdtxt(st.i,pkc.arppu[0]-bval,bval)};
          txt+=esc(fill((bval===null||bval===undefined)?CFG.pkg_recon_na:CFG.pkg_recon,rec));
          /* Ô NGOÀI SỔ kể TÊN, có cắt. "Phủ 10/24" một mình là một phân số không hành động được:
             người đọc không biết bỏ bậc nào ra thì sổ phủ trọn. */
          if(bx.thieu.length){
            var cap=CFG.pkg_miss_max||bx.thieu.length;
            txt+=esc(fill(CFG.pkg_miss,{list: bx.thieu.length>cap
              ? fill(CFG.pkg_miss_more,{list:bx.thieu.slice(0,cap).join(' · '),
                                        n:bx.thieu.length-cap})
              : bx.thieu.join(' · ')}));
          }
        }
        elClass.innerHTML=txt;
      }
      else if(isRatio(st.i) && CUT.indexOf(pend)>=0){
        /* Σ(mix + rate) = Δ tỉ số — in CẢ HAI VẾ, và in phần dư khi có ô nào có tử số mà mẫu số
           rỗng. Làm tròn cho khít là bịa; im lặng thì người đọc tự cộng rồi thấy vênh. */
        var msum=0, nhole=0;
        kids.forEach(function(k){
          if(k.mr){ msum+=k.mr.sum; if(k.mr.hole) nhole++; }
        });
        var dtot=mdelta(row,st.i,other);
        /* CÙNG MỘT THANG cho cả ba con số của phép cộng — xem chú thích ở câu của lớp SỔ. Mọi ô
           con của lớp này dùng chung một `base` (mức tỉ số của node CHA ở kỳ đối chiếu), nên lấy
           của ô đầu tiên có `mr` là đủ và là đúng. */
        var mbase=null;
        for(var mi=0;mi<kids.length;mi++) if(kids[mi].mr){ mbase=kids[mi].mr.base; break; }
        /* HAI CÂU, KHÔNG PHẢI MỘT CÂU NỐI THÊM VẾ: có phần dư thì câu "cộng lại đúng bằng" là SAI,
           và để hai mệnh đề chọi nhau trong một đoạn là mời người đọc tin vế nào tiện hơn. */
        elClass.innerHTML=esc(fill(nhole?CFG.mr_class_resid:CFG.mr_class,
          {metric:mlabel(st.i), sum:mdtxt(st.i,msum,mbase), d:mdtxt(st.i,dtot,mbase),
           resid:mdtxt(st.i,msum-dtot,mbase), n:nhole}));
      }
      else if(mdp){
        /* PHẦN DƯ CHỈ CÓ Ở CHIỀU KHAI `resid`. `Paid + Organic` là HAI PHÉP ĐO khác nhau (kênh tự
           báo đếm theo lượt gán, cửa hàng đếm theo thiết bị) nên chúng lệch nhau thật — nói ra chứ
           đừng làm tròn cho khớp. `IAP + Admob + Mobile + Web` thì KHÔNG: đó là MỘT phép đo được
           tách cột, cộng lại khít từng đồng, nên một câu "lệch bao nhiêu" ở đó là bịa một phần dư. */
        var extra='';
        if(mdp.resid){
          var parts=mdp.parts||[], sum=0, okAll=true;
          parts.forEach(function(f){
            if(typeof row[f+'_cur']!=='number') okAll=false; else sum+=row[f+'_cur'];
          });
          var tot=row[mdp.root+'_cur'];
          if(okAll && typeof tot==='number'){
            var resid=sum-tot;
            if(Math.abs(resid)>=1)
              extra=fill(CFG.mix_resid,{sum:vn(sum,0), resid:signed(resid,0,' '+unitOf(mdp.root)),
                                        metric:mlabel(mdp.root)});
          }
        }
        elClass.innerHTML=esc(fill(CFG.metric_class[mdp.class_key||'mix'],
                                   {metric:mlabel(st.i)})+extra);
      }
      else elClass.innerHTML=classNote(kids,other,unitOf(st.i));

      /* CÂU CHUYỂN VẾ — bậc NGAY DƯỚI một bậc nhân tử đổi vế phải của phép cộng. Hàng trên vừa nói
         "Σ ba đóng góp = mức đổi của Transfer"; hàng này cộng lại thành MỘT CHỈ SỐ KHÁC (User
         Tổng), và hai phép cộng ấy đứng cách nhau 76px. Trước 03/09/2026 không có bậc nào ở dưới
         bậc nhân tử nên chưa ai phải nói ra; nay có, nên trang phải tự nói. */
      var pstep=st.path.length ? st.path[st.path.length-1] : null;
      if(pstep && kindOf(pstep.d)==='factor' && open && kids.length && CFG.factor_handoff){
        var fr=factorRootOf(pstep);
        if(fr) elClass.innerHTML += esc(fill(CFG.factor_handoff,
                                             {metric:mlabel(st.i), root:mlabel(fr)}));
      }
      /* PHẦN BỊ PHẠM VI BỎ PHẢI ĐƯỢC NÓI RA — không được biến mất im lặng. Ở phạm vi `noAdmob`,
         bậc `Revenue mix` in HAI node ở chỗ nó vẫn in BA, và người đọc kết luận trang hỏng (đúng
         câu Leader hỏi 28/08/2026 về `Admob`). Con số lấy từ hàng gộp của CHÍNH ô đang đứng, không
         gõ cứng — nó đổi theo từng nhánh. */
      var drop=scopeDropped(st,st.i);
      if(drop.length && CFG.scope_drop){
        var dsum=0, dok=false, fsum=0;
        drop.forEach(function(f){
          var x=row[f+'_cur'];
          if(typeof x==='number'){ dsum+=x; dok=true; }
        });
        var cur0=row[st.i+'_cur'];
        if(typeof cur0==='number') fsum=cur0+dsum;
        if(dok && fsum)
          elClass.innerHTML += esc(fill(CFG.scope_drop,{
            list: drop.map(function(f){ return L[f]||f; }).join(' · '),
            val: fmtVal(st.i,dsum), share: pct(dsum/fsum*100,1),
            total: L[st.i]||st.i}));
      }

      var where=[CFG.root_label].concat(st.path.map(function(s){
        return dimName(s.d)+' '+(isCut(s.d) ? labelOf(s.d,s.v) : mlabel(s.v)); })).join(' → ');
      elStat.textContent = !open
        ? fill(CFG.status_none,{where:where, metric:mlabel(st.i), cmp:CFG.cmp_name[other],
                                val:mtxt(row,st.i)})
        : (NODIM
            ? fill(CFG.status_nodim,{where:where, metric:mlabel(st.i),
                                     cmp:CFG.cmp_name[other], val:mtxt(row,st.i)})
            : fill(CFG.status,{where:where, metric:mlabel(st.i), cmp:CFG.cmp_name[other],
                               dim:dimName(pend), n:kids.length, val:mtxt(row,st.i)}));

      /* Gõ một ký tự vào ô lọc là cả sân vẽ lại, tức ô lọc cũ bị vứt đi — không trả con trỏ về thì
         người đọc gõ được đúng một chữ rồi phải bấm lại vào ô. */
      if(REFOCUS){
        var rf=REFOCUS; REFOCUS=null;
        var fi=rf.search
          ? elFind.querySelector('.nvsearch[data-find="'+rf.dim+'"]')
          : elFind.querySelector('input[data-find="'+rf.dim+'"][value="'+
                                 String(rf.code).replace(/"/g,'\\"')+'"]');
        if(fi){
          try{ fi.focus({preventScroll:true}); }catch(e){ try{ fi.focus(); }catch(e2){} }
          if(rf.search){ try{ fi.setSelectionRange(rf.pos,rf.pos); }catch(e3){} }
        }
      }

      /* lùi thì trả focus về ĐÚNG node vừa bấm — không thì mỗi lần Back là focus về đầu trang */
      if(focus && focus.v){
        var sel='button.card[data-d="'+focus.d+'"][data-v="'
                +String(focus.v).replace(/"/g,'\\"')+'"]';
        var t=elWorld.querySelector(sel);
        if(t){ try{ t.focus({preventScroll:true}); }catch(e){ try{ t.focus(); }catch(e2){} } }
      }
      /* CHỐT CỬA CUỐI CÙNG: hàng node gốc không được nằm dưới thanh điều khiển.
         Chạy SAU cả ba nhánh canh khung (`fit` · `focusPair` · `ensure`) VÀ sau khi dải đường-đang-
         đứng đã dựng xong — thanh cao lên theo số bậc đã bổ, nên đo nó trước khi dựng lại là đo
         chiều cao của lần vẽ TRƯỚC và phép né hụt đúng bằng phần vừa dài thêm. Không có phần đè
         thì hàm không làm gì, nên khổ máy rộng không bị đụng tới. */
      avoidRail(levels);
      MOUNTED=true;
    }

    /* ---------------------------------------------------------------- kéo, phóng, bàn phím
       Một ngón kéo nền · hai ngón chụm để phóng · Ctrl+lăn để phóng · lăn trơn thì đẩy cây, và khi
       cây đã chạm mép thì THẢ cho trang cuộn tiếp (không `preventDefault`). */
    var PT={}, DRAG=null, PINCH=null;
    /* KHÔNG BAO GIỜ KÉO SÂN khi con trỏ đang đặt lên một CONTROL. Bản trước chỉ chừa `button`, nên
       bấm vào ô lọc hay ô chọn chiều là sân bắt được `pointerdown`, gọi `setPointerCapture` và kéo
       cả cây đi — người dùng bấm vào ô lọc thì thấy cây giật, gõ không được, và kết luận "không
       click được filter". */
    var NODRAG='button,select,input,textarea,label,summary,a,option,.nvrail,.nvpick';
    function inCtl(e){ return !!(e.target && e.target.closest && e.target.closest(NODRAG)); }
    function ptList(){
      var out=[];
      for(var k in PT) if(has(PT,k)) out.push(PT[k]);
      return out;
    }
    elWrap.addEventListener('pointerdown',function(e){
      if(inCtl(e)) return;
      PT[e.pointerId]={x:e.clientX,y:e.clientY};
      try{ elWrap.setPointerCapture(e.pointerId); }catch(err){}
      var ps=ptList();
      if(ps.length===1){ DRAG={x:e.clientX,y:e.clientY,vx:VIEW.x,vy:VIEW.y}; elWrap.classList.add('drag'); }
      else if(ps.length===2){
        DRAG=null;
        PINCH={d:Math.hypot(ps[0].x-ps[1].x, ps[0].y-ps[1].y), k:VIEW.k};
      }
    });
    elWrap.addEventListener('pointermove',function(e){
      if(!PT[e.pointerId]) return;
      PT[e.pointerId]={x:e.clientX,y:e.clientY};
      var ps=ptList(), r=viewBox();
      if(PINCH && ps.length===2){
        var d2=Math.hypot(ps[0].x-ps[1].x, ps[0].y-ps[1].y);
        if(PINCH.d>0){
          var cx=(ps[0].x+ps[1].x)/2-r.left, cy=(ps[0].y+ps[1].y)/2-r.top;
          zoomAt(cx,cy,clampK(PINCH.k*d2/PINCH.d)/VIEW.k);
        }
        return;
      }
      if(DRAG){
        VIEW.x=DRAG.vx+(e.clientX-DRAG.x);
        VIEW.y=DRAG.vy+(e.clientY-DRAG.y);
        clampView(); applyView();
      }
    });
    function endPt(e){
      delete PT[e.pointerId];
      try{ elWrap.releasePointerCapture(e.pointerId); }catch(err){}
      if(ptList().length<2) PINCH=null;
      if(!ptList().length){ DRAG=null; elWrap.classList.remove('drag'); }
    }
    elWrap.addEventListener('pointerup',endPt);
    elWrap.addEventListener('pointercancel',endPt);
    elWrap.addEventListener('wheel',function(e){
      /* Con lăn TRÊN SIDEBAR là để cuộn sidebar (nó có `overflow:auto` và có thể dài hơn sân), không
         phải để đẩy cây. */
      if(e.target && e.target.closest && e.target.closest('.nvrail')) return;
      var r=viewBox();
      if(e.ctrlKey||e.metaKey){
        e.preventDefault();
        zoomAt(e.clientX-r.left, e.clientY-r.top, Math.pow(0.992, e.deltaY));
        return;
      }
      var by=tight('y'), bx=tight('x');
      var ny=by?Math.max(by[0],Math.min(by[1],VIEW.y-e.deltaY)):VIEW.y;
      var nx=bx?Math.max(bx[0],Math.min(bx[1],VIEW.x-e.deltaX)):VIEW.x;
      if(ny===VIEW.y && nx===VIEW.x) return;   /* chạm mép → trả con lăn lại cho trang */
      e.preventDefault();
      VIEW.y=ny; VIEW.x=nx; applyView();
    },{passive:false});
    elWrap.addEventListener('keydown',function(e){
      /* Phím của sân (mũi tên · +/− · 0) chỉ ăn khi tiêu điểm ở CHÍNH sân. Đang ở trong ô chọn chiều
         thì mũi tên là để đổi lựa chọn, không phải để kéo cây. */
      if(e.target!==elWrap) return;
      var step=e.shiftKey?120:48, hit=true;
      if(e.key==='ArrowLeft') VIEW.x+=step;
      else if(e.key==='ArrowRight') VIEW.x-=step;
      else if(e.key==='ArrowUp') VIEW.y+=step;
      else if(e.key==='ArrowDown') VIEW.y-=step;
      else if(e.key==='+'||e.key==='=') zoomStep(1.18);
      else if(e.key==='-'||e.key==='_') zoomStep(1/1.18);
      else if(e.key==='0') fit();
      else hit=false;
      if(!hit) return;
      if(e.target===elWrap) e.preventDefault();
      clampView(); applyView();
    });
    /* Nút phóng to thu nhỏ đứng trên HEADER, ngoài mọi pane — nó là chrome dùng chung cho cả hai
       sân. Nên tìm nó ở tầm trang, rồi để sân ĐANG ẨN bỏ qua: hai sân cùng nghe một nút mà không
       chặn thì cú bấm phóng to cũng đổi hệ số của sân người đọc không nhìn thấy. */
    [].slice.call(document.querySelectorAll('button[data-zoom]')).forEach(function(b){
      b.addEventListener('click',function(){
        if(!visible()) return;
        var z=b.dataset.zoom;
        if(z==='in') zoomStep(1.22);
        else if(z==='out') zoomStep(1/1.22);
        else fit();
      });
    });
    /* Ô TICK GỘP NGUỒN — nghe MỘT LẦN lúc gắn sân, vì khối này nằm ngoài `#<ns>-find` nên nó không
       bị dựng lại ở mỗi lượt vẽ; `render()` chỉ cập nhật `checked`/`disabled`/lý do.
       BỎ TICK KHI ĐANG ĐỨNG TRÊN NODE GỘP thì phải cắt đường bổ từ bậc đó xuống: chỉ số đang xem
       là một mã không còn tồn tại, giữ nguyên nó là để trang đọc một trường không có trong lát nào. */
    [].slice.call(elPane.querySelectorAll('input[data-merge]')).forEach(function(cb){
      cb.addEventListener('change',function(){
        var code=cb.dataset.merge, g=groupOf(code);
        if(!g) return;
        var arr=STATE.g.filter(function(c){ return c!==code; });
        if(cb.checked) arr.push(code);
        var i=STATE.i;
        if(!cb.checked && i===code) i=(mdim(g.dim)||{}).root || ROOTKEYS[0];
        go({i:i,c:STATE.c,path:STATE.path.slice(),pend:STATE.pend,on:true,g:arr},true,null);
      });
      cb.addEventListener('keydown',function(e){ e.stopPropagation(); });
    });
    /* PHẠM VI DOANH THU — nghe MỘT LẦN lúc gắn sân, cùng lý do với ô tick gộp. Đổi phạm vi thì CẮT
       đường bổ về gốc: một đường bổ đang đứng trên `Admob` (mảnh vừa bị bỏ khỏi phạm vi) là đứng
       trên một node không còn tồn tại, và giữ nó lại là để trang đọc một trường ngoài phạm vi mình
       vừa khai. Cắt về gốc là câu trả lời đọc được, không phải một trang trắng. */
    [].slice.call(elPane.querySelectorAll('input[data-scope]')).forEach(function(rb){
      rb.addEventListener('change',function(){
        if(!rb.checked) return;
        var code=rb.dataset.scope, ok=false;
        for(var i=0;i<SCOPES.length;i++) if(SCOPES[i].code===code) ok=true;
        if(!ok) return;
        go({i:rootOf(STATE),c:STATE.c,path:[],pend:null,on:STATE.on,g:STATE.g.slice(),s:code},
           true,null);
      });
      rb.addEventListener('keydown',function(e){ e.stopPropagation(); });
    });
    /* ĐỔI BỀ NGANG LÀ PHẢI XẾP LẠI, không phải chỉ kẹp lại khung nhìn. Node hẹp lại ở 390px nên mọi
       toạ độ cũ sai bề rộng, và phép canh cũ đẩy cả cây ra ngoài khung: xoay máy ngang rồi xoay lại
       là sân TRỐNG TRƠN (đo thật 25/08/2026 ở 390px). Chờ một nhịp rồi vẽ lại, vì resize bắn ra
       hàng chục lần trong một lượt kéo cửa sổ. Sân đang ẩn thì bỏ qua — `show()` vẽ lại từ đầu. */
    addEventListener('resize',function(){
      clearTimeout(RSZ);
      RSZ=setTimeout(function(){
        if(!visible()){ DIRTY=true; return; }
        var w=viewBox().width;
        var h0=elWrap.offsetHeight;
        sizeCanvas();
        if(Math.abs(w-LASTW)>2 || Math.abs(elWrap.offsetHeight-h0)>2){
          LASTW=w; FITTED=false; DEPTH=-1; render(null);
        } else { clampView(); applyView(); }
      },140);
    });

    CMPINS.forEach(function(r){
      r.addEventListener('change',function(){
        if(!r.checked) return;
        try{ localStorage.setItem('ua-portfolio-x-cmp',r.value); }catch(e){}
        go({i:STATE.i,c:r.value,path:STATE.path.slice(),pend:STATE.pend,on:STATE.on,
            g:STATE.g.slice()},true,null);
      });
    });
    addEventListener('keydown',function(e){
      /* Escape = quay lui một bậc: cùng nghĩa với nút Back, nhưng không bắt tay rời bàn phím.
         Trừ khi đang gõ trong một control — lúc đó Escape là của control (xoá ô tìm, đóng danh sách
         chọn), lùi một bậc ở đó là cướp phím. Và chỉ sân ĐANG HIỆN mới nghe: hai sân cùng nghe thì
         một phím Escape lùi hai cây. */
      if(!visible()) return;
      if(e.target && e.target.closest && e.target.closest('input,select,textarea')) return;
      if(e.key!=='Escape' || !STATE.path.length) return;
      var s=STATE.path[STATE.path.length-1];
      go({i:metricAt(STATE,STATE.path.length-1),c:STATE.c,path:STATE.path.slice(0,-1),pend:null,
          on:STATE.path.length>1,g:STATE.g.slice()},true,{d:s.d,v:s.v});
    });

    return {
      /* Router gọi bốn hàm này; sân không bao giờ tự đụng vào `location`. */
      read:function(q){ STATE=fromHash(q); DIRTY=true; },
      hash:function(){ return toHash(STATE); },
      show:function(){ sizeCanvas(); FITTED=false; DEPTH=-1; render(null); },
      redraw:function(focus){ if(visible()) render(focus); else DIRTY=true; },
      /* Cửa cho cổng kiểm: `aggAll` chạy CHÍNH hàm gộp đang phục vụ người đọc trên toàn không gian
         ô rồi trả về để Python so với `common.paired_sum`. Oracle là hàm thật trong bản báo cáo
         thật — không phải một bản dựng riêng cho phép kiểm. Nó KHÔNG nhận `extra`, nên kết quả của
         nó độc lập hoàn toàn với ô tick gộp nguồn và với tab nào đang mở. */
      api:{
        data:DATA, cfg:CFG, tpl:TPL,
        agg:agg, derive:derive, combos:combos,
        /* `path` GIỮ NGUYÊN ĐỊNH DẠNG — cổng và `popstate` đọc nó, đổi hình là đổi hợp đồng với
           mọi phép đã viết. Hai khoá THÊM VÀO chứ không thay: `cuts` (chỉ những bậc CẮT LÁT) là
           thứ điều khoản "bậc nhân tử không cắt lát" phải đo, và `root` là chỉ số của lớp 0 —
           `i` nay là chỉ số ĐANG XEM, hai cái đó khác nhau kể từ 03/09/2026. */
        state:function(){ return {i:STATE.i, c:STATE.c, on:STATE.on,
          path:STATE.path.map(function(s){return s.d+':'+s.v;}),
          cuts:STATE.path.filter(function(s){ return isCut(s.d); })
                         .map(function(s){return s.d+':'+s.v;}),
          root:rootOf(STATE), pend:STATE.pend, s:STATE.s||SCOPE_DEF,
          g:STATE.g.slice()}; },
        goto:function(h){ location.hash=h; ROUTE(); },
        /* `aggAll(specs)` nhận DANH SÁCH ô do Python sinh (`explore.combos`) và trả MẢNG CÙNG ĐỘ
           DÀI, mỗi phần tử là hàng gộp thô — đúng hình dạng khoá của `common.paired_sum` để cổng so
           từng khoá. Không trả kèm khối dẫn xuất: cổng đối soát TỔNG, và trộn hai loại số vào một
           mảng là mở đường cho phép so trượt sang nhầm khoá. */
        aggAll:function(specs){
          var list = Array.isArray(specs)
            ? specs.map(function(s){ return [(s && s.f) || {}, s ? s.l : null]; })
            : combos(typeof specs === 'number' ? specs : 2);
          return list.map(function(pair){ return agg(pair[0], pair[1]); });
        },
        /* `lmdi(filters, other)` trả ĐÓNG GÓP THÔ của từng nhân tử — số chưa làm tròn, chưa đổi
           đơn vị. Cổng cần nó vì mặt node in tiền theo TRIỆU với một chữ số lẻ, nên bước phân
           biệt nhỏ nhất trên DOM là 0,05 triệu: nhân MỌI đóng góp với 1,00001 lệch 8.071 đ ở node
           lớn nhất và 16.320 đ ở tổng — dưới bước làm tròn ở mọi tầng, nên DOM vẫn khớp, hai vế
           câu của lớp vẫn in cùng chuỗi, ba phần trăm vẫn cộng 100,0 và cổng im (đo 27/08/2026,
           đòn phá (f) đi lọt cả 21 phép). Một con số CHÍNH XÁC đi ra khỏi JS là cách duy nhất để
           phép so không phải mượn độ chính xác của phép in. */
        lmdi:function(filters, other, root){
          var fd = (CFG.factor_dims || {})[Object.keys(CFG.factor_dims || {})[0]];
          if (!fd) return null;
          /* `root` chọn NHÁNH (`transfer` mặc định, `web` là nhánh hai nhân tử). Không truyền thì
             trả nhánh mặc định, đúng như trước 28/08/2026 — link và phép kiểm cũ không đổi. */
          var br = root ? fbranch(fd, root) : null;
          if (root && !br) return null;
          return lmdi(agg(filters || {}, null), other || 'pop', br || fd);
        },
        /* `usage(filters, other)` trả SỐ THÔ của bốn chỉ số ở một ô — chưa làm tròn, chưa đổi
           thang, chưa dán đơn vị. Cùng lý do với `lmdi` ngay trên: mặt node in tỉ lệ với MỘT chữ
           số lẻ, nên bước phân biệt nhỏ nhất trên DOM là 0,05 điểm — một sai lệch đều nhỏ hơn thế
           đi lọt mọi phép đọc-từ-DOM. Cổng cần một con số CHÍNH XÁC đi ra khỏi JS để không phải
           mượn độ chính xác của phép in.
           Trả kèm `plat`/`mkt`/`prods`: ba thứ ấy LÀ câu trả lời cho "ô này đọc dòng nào của
           nguồn", và một phép đối soát không biết mình đang so với dòng nào thì nó chỉ chứng minh
           được rằng JS bằng chính JS. Ô không tra được dòng nào trả `{ok:false, why}` — cổng đọc
           `why` để biết trang từ chối vì LÝ DO NÀO trong năm lý do. */
        usage:function(filters, other){
          var st={i:ROOTS[0][0], c:other||'pop', path:[], pend:null, on:true, g:[]};
          var ub=usageBox(st, filters || {});
          if(!ub.ok) return {ok:false, why:ub.why||''};
          var PP=USG.periods||['cur','pop','yoy'], val={};
          usgNames().forEach(function(nm){
            val[nm]={};
            PP.forEach(function(pn,ix){ val[nm][pn]=usgVal(ub.cells,nm,ix); });
          });
          return {ok:true, plat:ub.plat, mkt:ub.mkt, prods:ub.prods.slice(),
                  multi:ub.multi, order:usgNames().slice(), val:val};
        }
      }
    };
  }

  /* ================================================================ ROUTER
     SÂN SỞ HỮU CÂY, ROUTER SỞ HỮU ĐỊA CHỈ TRANG. Trước 26/08/2026 sân tự ghi hash — với một sân
     thì đúng, với hai sân thì hai sân ghi đè nhau và link gửi đi mở ra trạng thái của sân kia.
     Hash mang thêm khoá `t` (tab đang mở): `#t=biz&i=re&c=pop&o=1&p=prod:MA!plat:iOS&g=transfer`.
     Chỉ sân ĐANG HIỆN mang trạng thái vào địa chỉ; sân kia giữ nguyên trong bộ nhớ và lấy lại đúng
     chỗ cũ khi bấm về. Thiếu `t` thì rơi về tab mặc định — mọi link đã phát hành mở ra ĐÚNG thứ hôm
     qua nó mở. `t` lạ cũng rơi về mặc định thay vì trang trắng. */
  var elTabBar=document.querySelector('.xtabs');
  var DEFTAB=(elTabBar && elTabBar.dataset.default) || 'ua';
  var elTabs=[].slice.call(document.querySelectorAll('.xtab'));
  var PANES={};
  elTabs.forEach(function(t){
    var p=document.getElementById('pane-'+t.dataset.tab);
    if(p) PANES[t.dataset.tab]=p;
  });
  if(!PANES[DEFTAB]) DEFTAB=(elTabs[0]||{dataset:{}}).dataset.tab || DEFTAB;
  var CURTAB=DEFTAB, STAGES={}, SILENT=false;

  function parseHash(){
    var h=(location.hash||'').replace(/^#/,''), out={};
    h.split('&').forEach(function(kv){
      var q=kv.indexOf('='); if(q<0) return;
      out[kv.slice(0,q)]=kv.slice(q+1);
    });
    return out;
  }
  function write(push){
    var st=STAGES[CURTAB];
    var h='#t='+CURTAB+(st?'&'+st.hash():'');
    SILENT=true;
    try{
      if(push) history.pushState(null,'',h);
      else history.replaceState(null,'',h);
    }catch(e){ location.hash=h; }
    SILENT=false;
  }
  /* Sân gọi `NAV` mỗi lượt `go()`. Chỉ sân đang hiện được ghi địa chỉ — sân ẩn vẫn đổi trạng thái
     trong bộ nhớ (ví dụ khi người đọc đổi kỳ đối chiếu trên header, cả hai sân theo). */
  function NAV(tab,push){ if(tab===CURTAB) write(!!push); }

  /* MỖI PANE KHAI TIỀN TỐ SÂN CỦA NÓ (`data-stage`) — router không gõ lại một chuỗi id nào, và
     thêm một sân là thêm một pane trong `explore_blocks.document()`. */
  Object.keys(PANES).forEach(function(tab){
    var ns=PANES[tab].dataset.stage;
    if(!ns) return;
    var st=mountStage(ns,tab,NAV,PANES[tab].dataset.pack||ns);
    if(st) STAGES[tab]=st;
  });

  function applyTab(name){
    CURTAB=name;
    elTabs.forEach(function(t){
      var on=(t.dataset.tab===name);
      t.setAttribute('aria-selected', String(on));
      var pane=PANES[t.dataset.tab];
      if(pane) pane.hidden=!on;
    });
    /* Sân bị `hidden` thì mọi phép đo kích thước trả 0, nên vào lại tab phải XẾP LẠI TỪ ĐẦU —
       không thì cây giữ nguyên toạ độ tính lúc bề rộng bằng 0 và sân hiện ra trống trơn. Đây cũng
       là lượt vẽ ĐẦU TIÊN của sân khởi sinh trong pane ẩn. */
    var st=STAGES[name];
    if(st) st.show();
  }
  function setTab(name,push){
    if(!PANES[name]) name=DEFTAB;
    if(name===CURTAB){ write(!!push); return; }
    applyTab(name);
    write(push!==false);
  }
  elTabs.forEach(function(t){
    t.addEventListener('click',function(){ setTab(t.dataset.tab,true); });
  });

  /* Đọc địa chỉ trang → chia trạng thái cho từng sân → hiện tab. Sân KHÔNG được vẽ ở đây: chỉ sân
     của tab đang mở mới có kích thước thật, `applyTab` lo lượt vẽ đó. */
  function ROUTE(focus){
    var q=parseHash();
    var t=(q.t && PANES[q.t]) ? q.t : DEFTAB;
    var st=STAGES[t];
    if(st) st.read(q);
    if(t!==CURTAB) applyTab(t);
    else if(st) st.show();
    write(false);
    if(focus && st) st.redraw(focus);
  }
  addEventListener('popstate',function(){
    if(SILENT) return;
    var q=parseHash(), t=(q.t && PANES[q.t]) ? q.t : DEFTAB, st=STAGES[t];
    /* Lùi trong CÙNG một sân thì trả tiêu điểm về đúng node vừa bấm — không thì mỗi lần Back là
       tiêu điểm về đầu trang. */
    var hint=null;
    if(st && t===CURTAB){
      var old=st.api.state().path, nw=fromPath(q.p);
      if(nw.length<old.length){
        var s=old[nw.length];
        if(s){ var j=s.indexOf(':'); hint={d:s.slice(0,j), v:s.slice(j+1)}; }
      }
    }
    if(st) st.read(q);
    if(t!==CURTAB) applyTab(t);
    else if(st){ st.show(); if(hint) st.redraw(hint); }
    write(false);
  });
  function fromPath(p){
    var out=[];
    String(p||'').split('!').forEach(function(t){ if(t && t.indexOf(':')>=0) out.push(t); });
    return out;
  }

  Object.keys(STAGES).forEach(function(tab){ STAGES[tab].read({}); });
  ROUTE(null);

  /* Cửa cho cổng kiểm — `__UAX` là sân UA, `__UAB` là sân Business. Giữ NGUYÊN tên `__UAX` để cổng
     (2)(9)(10) không phải đổi đường vào. */
  Object.keys(STAGES).forEach(function(tab){
    var ns=PANES[tab].dataset.stage;
    window['__'+ns.toUpperCase()]=STAGES[tab].api;
  });

  if(!window.matchMedia('(prefers-reduced-motion: reduce)').matches){
    var io=new IntersectionObserver(function(es){ es.forEach(function(e){
      if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } }); },
      {rootMargin:'0px 0px -8% 0px'});
    document.querySelectorAll('.reveal').forEach(function(el2){ io.observe(el2); });
  } else {
    document.querySelectorAll('.reveal').forEach(function(el2){ el2.classList.add('in'); });
  }
})();
"""
