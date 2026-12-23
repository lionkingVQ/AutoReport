"""Trang duyệt bản v4 -> review_v4.html (tự chứa, ảnh nhúng base64)"""
import base64
import io
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
FIN = HERE.parents[1] / "Finalized" / "aso" / "xmas-2026-v4"


def uri(path, w, q=80):
    im = Image.open(path).convert("RGB")
    im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, "JPEG", quality=q, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


FR = [("01_hook", "Hook", "Bánh xe màu đổi sang palette Modern Christmas."),
      ("02_palette", "Bảng màu", "Ba palette Classic Christmas, Vintage Harvest, Basic; một tranh phong cảnh tô theo từng palette; đã bỏ quà dưới đáy."),
      ("03_color-peek", "Color Peek", "Nút ống hút nhỏ như trong app gắn góc thẻ mẫu, ba chấm màu bay về bánh xe."),
      ("04_brushes", "Nét cọ", "Năm cọ lấy lại từ Figma (nét sắc, đủ chi tiết), mỗi cọ kèm nét đúng màu; bỏ quà dưới đáy."),
      ("05_cozy-pages", "Hộp quà", "Chùm tranh bung ra; quà nhỏ ở gốc cây thông và dưới đáy, bỏ quả cầu tuyết."),
      ("06_closer", "Kêu gọi", "Một chú chim cánh cụt giữa trời tuyết.")]
ipad = "".join(f'<figure class="shot"><img loading="lazy" src="{uri(FIN / "apple_ipad/en-US" / (f + ".png"), 700)}" alt="iPad {t}"><figcaption><b>{f[:2]} · {t}</b><span>{d}</span></figcaption></figure>' for f, t, d in FR)
iphone = "".join(f'<figure class="shot phone"><img loading="lazy" src="{uri(FIN / "apple/en-US" / (f + ".png"), 430)}" alt="iPhone {t}"><figcaption><b>{f[:2]} · {t}</b></figcaption></figure>' for f, t, d in FR)
arts = uri(HERE / "contact_arts4.jpg", 1300, 84)
bgs = uri(HERE / "bg" / "xmas_bg2_ipad.png", 520, 80)
bgp = uri(HERE / "bg" / "xmas_bg2_iphone.png", 340, 80)

HTML = f"""<title>Artasy Christmas Night v4</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&family=Petrona:ital,wght@0,600;0,700;1,700&display=swap">
<style>
/* Bố cục: một cột đọc + lưới ảnh theo thiết bị. Tím Artasy, Petrona + Manrope. */
:root {{ --bg:#F7F3FA; --panel:#FFFFFF; --fg:#3E3B47; --muted:#6E6A7A; --line:#E3DCEB; --accent:#7A3FCF; --accent-soft:#EBDDFB; --warn:#9A5B00; --warn-bg:#FFF2D6; --ok:#2E6B45; --ok-bg:#E1F3E7;
  --display:"Petrona",Georgia,serif; --body:"Manrope",system-ui,sans-serif; }}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{ --bg:#1B1428; --panel:#271D3A; --fg:#F1ECF8; --muted:#B5ABC9; --line:#3B2F52; --accent:#C9A0FF; --accent-soft:#3A2860; --warn:#FFD27A; --warn-bg:#3F3014; --ok:#9BE0B2; --ok-bg:#183425; color-scheme:dark; }} }}
:root[data-theme="dark"] {{ --bg:#1B1428; --panel:#271D3A; --fg:#F1ECF8; --muted:#B5ABC9; --line:#3B2F52; --accent:#C9A0FF; --accent-soft:#3A2860; --warn:#FFD27A; --warn-bg:#3F3014; --ok:#9BE0B2; --ok-bg:#183425; color-scheme:dark; }}
body {{ background:var(--bg); color:var(--fg); font-family:var(--body); font-size:15px; line-height:1.55; padding-block:28px 64px; padding-left:max(16px, env(safe-area-inset-left,0px)); padding-right:max(16px, env(safe-area-inset-right,0px)); }}
.wrap {{ max-width:1180px; margin:0 auto; display:grid; gap:44px; }}
h1 {{ font-family:var(--display); font-weight:700; font-size:clamp(30px,5vw,48px); line-height:1.08; margin:0 0 10px; text-wrap:balance; }}
h1 em {{ font-style:italic; color:var(--accent); }}
h2 {{ font-family:var(--display); font-size:26px; margin:0 0 6px; text-wrap:balance; }}
p {{ margin:0; max-width:68ch; }} .muted {{ color:var(--muted); }} .head p {{ font-size:16px; }}
.chips {{ display:flex; flex-wrap:wrap; gap:8px; margin-top:16px; }}
.chip {{ background:var(--accent-soft); color:var(--accent); font-weight:600; font-size:12.5px; padding:5px 11px; border-radius:99px; }}
.grid3 {{ display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:18px; margin-top:18px; }}
.grid6 {{ display:grid; grid-template-columns:repeat(6,minmax(0,1fr)); gap:14px; margin-top:18px; }}
@media (max-width:900px) {{ .grid3 {{ grid-template-columns:repeat(2,minmax(0,1fr)); }} .grid6 {{ grid-template-columns:repeat(3,minmax(0,1fr)); }} }}
@media (max-width:560px) {{ .grid3 {{ grid-template-columns:minmax(0,1fr); }} .grid6 {{ grid-template-columns:repeat(2,minmax(0,1fr)); }} }}
.shot {{ margin:0; background:var(--panel); border:1px solid var(--line); border-radius:14px; overflow:hidden; display:flex; flex-direction:column; }}
.shot img {{ width:100%; display:block; aspect-ratio:2064/2752; object-fit:cover; background:#3b2380; }}
.shot.phone img {{ aspect-ratio:1290/2796; }}
.shot figcaption {{ padding:11px 13px 13px; display:grid; gap:4px; font-size:13px; }}
.shot figcaption b {{ font-size:13.5px; }} .shot figcaption span {{ color:var(--muted); }}
.sheet {{ background:var(--panel); border:1px solid var(--line); border-radius:14px; padding:12px; margin-top:16px; display:grid; gap:10px; min-width:0; }}
.sheet img {{ width:100%; display:block; border-radius:8px; }}
.cols {{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:18px; }}
@media (max-width:860px) {{ .cols {{ grid-template-columns:minmax(0,1fr); }} }}
.box {{ background:var(--panel); border:1px solid var(--line); border-radius:14px; padding:18px; display:grid; gap:10px; align-content:start; min-width:0; }}
.box h3 {{ margin:0; font-size:15px; }}
.tag {{ display:inline-block; font-size:11.5px; font-weight:700; padding:2px 8px; border-radius:99px; letter-spacing:.03em; text-transform:uppercase; }}
.tag.ok {{ background:var(--ok-bg); color:var(--ok); }} .tag.warn {{ background:var(--warn-bg); color:var(--warn); }}
.bgrow {{ display:flex; gap:14px; flex-wrap:wrap; align-items:flex-start; }} .bgrow img {{ border-radius:10px; max-width:100%; height:auto; display:block; }}
</style>
<div class="wrap">
<header class="head"><h1>Artasy <em>Christmas</em> Night v4</h1>
<p>Thay background cho cả 6 khung (element lấy từ Figma), tranh mới từ folder Drive 11_2 (chỉ chọn tranh có động vật, rõ chủ đề mùa đông hoặc Noel). Khung 4 và 5 đã làm lại theo ý tưởng mới. iPad 13" và iPhone 6.9", chữ en-US, chưa đẩy lên store.</p>
<div class="chips"><span class="chip">Element Noel từ Figma</span><span class="chip">12 tranh động vật mùa đông</span><span class="chip">Modern Christmas · Classic Christmas · Vintage Harvest · Basic</span></div></header>

<section><h2>iPad 13"</h2><div class="grid3">{ipad}</div></section>
<section><h2>iPhone 6.9"</h2><div class="grid6">{iphone}</div></section>

<section><h2>Background mới</h2><p class="muted">Dựng hoàn toàn từ element trong Figma (trang Christmas 2026): cây thông và quà, quả cầu tuyết, bóng thông, cặp chuông, dây đèn, cỏ. Sắp xếp theo ô cố định: dây đèn và đồ treo đối xứng ở trên, trăng, giữa để trống cho tiêu đề, cây thông bên trái, quả cầu tuyết bên phải, hàng quà dưới đáy.</p>
<div class="bgrow sheet"><img src="{bgs}" alt="Background iPad" style="width:min(520px,100%)"><img src="{bgp}" alt="Background iPhone" style="width:min(340px,100%)"></div></section>

<section><h2>Tranh đã chọn và tô</h2><p class="muted">Lấy từ folder Drive 11_2, dò nét thành vector rồi tô tay từng vùng. Hàng 1: tranh phong cảnh làm khung 2 tô theo ba palette, chó kéo xe (khung 1), phòng khách (khung 3), chợ Noel, gấu nướng bánh, heo thỏ kẹo gậy. Các tranh sau là tranh xếp chồng ở khung 5 và chim cánh cụt ở khung 6.</p>
<div class="sheet"><img src="{arts}" alt="Tranh mới đã tô"></div></section>

<section><h2>Cần Leader hoặc Product quyết</h2><div class="cols">
<div class="box"><h3><span class="tag warn">Xác nhận</span> Palette Noel</h3><p>Màu của Modern Christmas, Classic Christmas, Vintage Harvest, Basic tôi tự đặt theo tên, chưa đối chiếu với màu thật trong app (repo không có mã màu của các palette này). Cần Product gửi mã màu để thay.</p></div>
<div class="box"><h3><span class="tag warn">Quan trọng</span> Ảnh khác app thật</h3><p>Bánh xe Modern Christmas, brush bông tuyết và nút ống hút gắn thẻ mẫu cần khớp app trước khi lên store.</p></div>
<div class="box"><h3><span class="tag warn">Xác nhận</span> Tranh có trong app</h3><p>Các tranh mới lấy từ kho Drive, chưa kiểm là đã lên app; quyền dùng cho ảnh store chưa xác nhận.</p></div>
<div class="box"><h3><span class="tag ok">Đã kiểm</span> Kỹ thuật</h3><p>12/12 ảnh đúng cỡ App Store, RGB không alpha. Tương phản chữ trên nền từ 6,9:1 (ngưỡng 4,5).</p></div></div></section>
</div>
"""
(HERE / "review_v4.html").write_text(HTML, encoding="utf-8")
print(len(HTML) // 1024, "KB")
