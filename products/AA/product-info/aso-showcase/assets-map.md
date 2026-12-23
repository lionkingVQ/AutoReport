# Bộ ảnh store AA v4 — danh mục tài sản + quy ước (cho agent dựng)

Thư mục làm việc W = D:/eUp Workspace/arch/products/AA/scratchpad/aso-creative-ipad-20261021

## Chạy dựng
- `import sys; sys.path.insert(0, W); import kit; from callout_lib import *` rồi `kit.page(name, dev, bg, glows, body, title, sub)`.
- `dev` = 'ipad' (2064x2752) hoặc 'iphone' (1290x2796). `name` = "<n>_<slug>" ví dụ "3_color-pick" → ra W/set4/<dev>/<name>.png.
- Chữ lấy từ `kit.copy(n)` (copy_deck.json): `c["title"]` (HTML, có <em> chữ nhấn), `c["sub"]`, `c["bg"]` (tên nền trong kit.BG). KHÔNG sửa chữ, không thêm chữ mới ngoài chữ có thật trong UI/bìa/tên bảng màu.
- `kit.device(kind, ui_png, x, y, width, rot=0, art=(line_png,color_png), reveal=True)` = máy có BEZEL THẬT + màn hình UI Figma, màn bo góc đúng mặt nạ bezel; art phủ tranh lên canvas (reveal=True → tô dở bằng mặt nạ nét cọ). `kind` 'ipad'|'iphone'. width = bề rộng cả khung máy. Có thể xoay (rot). Máy tràn mép ảnh được (bị cắt đẹp).
- Helper: kit.sparkle / kit.dot / kit.glow; callout_lib: float_el (thả nổi PNG tách nền, đổ bóng theo hình), bubble (bong bóng tròn zoom), lift_card (thẻ nền trắng bo góc), swipe (vệt cọ sơn), ring, connector, crop_asset(src, box, name). Mọi toạ độ = px của khung ảnh cuối.
- Đo tương phản: `python measure_scene2.py <dev> <name>` (tiêu đề/chữ phụ >= 4.5, chữ nhấn >= 3.0).
- iPhone 6.9" 1290x2796: chữ tiêu đề đã chỉnh cỡ trong kit; thiết kế iPhone KHÔNG phải iPad thu nhỏ: bố cục dọc, máy to, callout bám mép máy, đừng để chữ/UI nhỏ (đọc được ở 40%).

## UI thật xuất từ Figma (W/...)
iPad dọc (2304x3060 = màn 768x1020 @3, canvas trắng x348-1955,y558-2165):
- ui/brush_V.png — màn tô + thanh công cụ (xô sơn, 5 công cụ, bánh xe 9 mảnh, undo/redo, bút chọn màu) · ui/color_default_V.png · ui/palette_V.png (bảng Default/Custom palette, tranh nữ bơi) · ui_s2/ipad_peek_default_V.png (Color Peek: thẻ tham chiếu nổi trên canvas) · ui_s2/ipad_peek_select_V.png (ngăn Color Peek chọn tranh tham chiếu) · ui/collection_list_V.png (danh mục: chip Free/Collection/For You/New/Trending/5-minutes Colorings/Cute/Landscapes + lưới bìa artist) · ui/artist_popup.png (hồ sơ artist Nan) · ui/coll_*.png.
iPhone (1560x3376 = màn 390x844 @4, canvas trắng x144-1415,y900-2171):
- ui_s2/m_color_default.png · m_peek_default.png (thẻ tham chiếu nổi góc trái-trên) · m_peek_select.png (ngăn "Color Peek – Get inspired with artist's complete work") · m_palette.png (ngăn Default/Custom palette + bánh xe Macaroon) · m_brush.png (dải xô sơn + cọ) · m_collection.png (hồ sơ artist Nan, bìa, banner Real Artists Real Stories) · m_home_top.png (trang chủ DARK mode, popup "Meet Color Peek! Keep It Floating · Pick Any Colors · Inspire & Create").
Thành phần lẻ tách nền (xuất @4, trong suốt): ui_el/cut/ — wheel_tablet/wheel_mobile (bánh xe 9 mảnh + cung sắc độ), bucket_selected, brush_soft/grain/brush/autograph/texture_selected (+ file *_selected). ui_el/covers/ — bìa artist GỐC (sweet_kiki, kuro, garden_dream, joocee, naomi, she_in_bloom, made_by_you, love_piece_by_piece, polalas_day, bear_binoculars, nan_boomie_cat, nan_three_lands, bearly_in_love), nan_signature.png, nan_avatar_circle.png (ảnh người thật), app_icon_store.jpg (icon app 256px).
Bezel (đã tải): iPad Air 13" xám và iPhone 17 xám-tím — kit.device dùng sẵn.

## Tranh tô (W/art/*.png, RGBA 2048, nền ngoài trong suốt)
Tranh vivid: 1940440001__vivid (capybara onsen) + _line, 3190010001__vivid (gấu ôm bí) + _line. Tranh bộ màu gốc: 3190030001 (thỏ nướng marshmallow), 2820160001 (khinh khí cầu hoa), 1260100001 (tiên rừng), 1710140001 (cốc thu), 1810340001 (làng ven hồ), 1810310001 (lâu đài), 2830260001 (waffle), 2880040001 (kasbah), 3200360001 (cô gái nghỉ), 3210010001 (sư tử), 3250130001 (ma Halloween). Biến thể BẢNG MÀU THẬT của app: 1810340001|2820160001|1810310001 + "__pal_<Tên>" với Tên ∈ VelvetDermis, PhoenixDawn, Moonlit, ForestBloom, GreenLeaf, Macaroon, Skin. palettes.json: tên bảng màu → 10 mã màu. Muốn tô vivid thêm tranh khác: xem colorize_art.py (hàm shift/pal_map) — chỉ copy sang file MỚI.

## Quy ước chung
- Brand: tím chính #AE61E5; mực #3E3B47; hồng nhấn #F084A4; bánh xe 9 màu #B88D6D #9EC582 #F3A8AD #FFE5E4 #F084A4 #667057 #F59F84 #914D4E #C0B2E3; Petrona/Manrope. Nền do kit.BG (violet/indigo/orchid/berry) — xoay vòng để cả bộ có nhịp màu; chữ nhấn gradient hồng→đào→kem + gạch uốn kem (kit lo).
- Cấm: từ trị liệu/y khoa (healing, therapy, điều trị), nhắc người <18 tuổi, tôn giáo, LGBTQ+, hôn nhân, tên đối thủ; số liệu/claim mới; chữ AI sinh. Tên + ảnh thật của người dùng cộng đồng KHÔNG được xuất hiện (chỉ artist đã công khai trong bìa/hồ sơ Nan).
- Phóng thành phần lẻ tối đa ~1.15x kích thước gốc của file; bìa 1024px chỉ hiển thị tối đa ~1150px.
- Hook của repo chặn lệnh bash nhắc tên file .html và việc Write/Edit trực tiếp file .html → chỉ Write file .py, để Python sinh HTML + render; chạy 'python ten_file.py'. Nếu hook nhắc skill visualizer, gọi Skill 'designer-aso' một lần rồi chạy lại. Windows: đặt PYTHONIOENCODING=utf-8.

## Header + Search Result (23/10/2026)

| Thư mục / file | Là gì | Lấy ở đâu |
|---|---|---|
| `art_src/1315040001-02.svg` | Tranh nghệ sĩ tô sẵn (SVG Illustrator: nhóm `Mang` = mảng màu, `Net_11_` = nét) | Drive file id `11YB8FBfzqHLDyFsDCeMoXj3W2xrV2g-G` (`/30_7/Output/1315040001`) — xem `../design-sources.md` §2; `drive_search` theo mã KHÔNG tìm ra, phải duyệt thư mục |
| `art/1315040001_02_color.png`, `_line.png` | Lớp màu / lớp nét render 2560 px | `python build_assets.py prep` (tách nhóm, render vector bằng Playwright) |
| `art_src/header_panorama_ai.png` + `header_panorama_PROMPT.txt` | Panorama 21:9 do GPT Image mở rộng tranh (1916×821) + lời nhắc | Bản lưu trong repo: `sources/header_panorama_ai_1916x821.png` + `sources/header_panorama_PROMPT.txt` (`setup_workdir.py` tự chép vào `art_src/`). **Không tái lập chính xác** — giữ file nguồn; sinh lại bằng `mcp__codex-imagegen__generate_image` (tham chiếu `art/1315040001_02_color.png`) |
| `art_src/<mã>-0N.svg` ×10, `art/<mã>_artist.png` ×10 | Tranh nghệ sĩ tô sẵn cho collage Search Result | `python render_arts.py` (tự kéo SVG từ Drive theo file id trong file đó + `../design-sources.md` §2, rồi render 2048 px) |
| `art/*__vivid.png`, `art/3210010001.png`, `art/2880040001.png`… | Tranh bộ screenshot đã tô tự động (12 tranh dùng ở collage) | `python colorize_batch.py` (như bộ screenshot) |
| `set4/header/A1_header.png` | Header dựng (phóng 2× panorama) | `python build_assets.py header` |
| `set4/search/H5*.png` (+ `s4_search_H5*.html`) | Search Result "a lovely mess" theo bộ chữ (en-US, en-GB, de-DE, es-ES, fr-FR, fr-CA) | `python build_search_collage.py H5 --audit` (0 vấn đề) → `python build_search_collage.py H5 --decks all` → `python export_search.py` |
