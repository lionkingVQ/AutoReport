# Artasy (AA) — Nguồn thiết kế và kho tranh (đường vào)

> **Loại:** Product Info
> **Cập nhật:** 22/10/2026 (Leader MKT - LuongTD giao nguồn; đã kiểm thư mục Drive đọc được ngày này)
> Chỉ ghi **đường vào + cách lấy**, không chép nội dung. Đã ghi để lần sau không phải xin lại link: cần thiết kế UI thì lấy ở **Figma**, cần tranh tô thì lấy ở **kho tranh Drive**.

---

## 1. Figma — UI thật của app

| File | Khoá file | Đường vào |
|---|---|---|
| `[App Design] 04. Liquid Glass 3.0` | `gkeJ9XIqtVCRo6io2FxehV` | `https://www.figma.com/design/gkeJ9XIqtVCRo6io2FxehV/-App-Design--04.-Liquid-Glass-3.0?node-id=267-775` (link Leader gửi 22/10, trỏ trang Paywall) |
| `01. Design System` | `GRJX0y0I6vfrtdB5uGjv4X` | `https://www.figma.com/design/GRJX0y0I6vfrtdB5uGjv4X?node-id=7508-61` (node này là trang **icon**, không phải màu — màu/phông lấy từ frame App Design bằng `get_variable_defs`) |

**Quyền:** connector Figma của claude.ai đang nối tài khoản Lương Thân (`thanducluong@gmail.com`); hai file đã chia sẻ **Can edit** cho tài khoản này (17/10/2026) — Figma MCP đòi quyền sửa, chỉ xem là không đọc được. Mất quyền thì chủ file chia sẻ lại; không cần token `config/figma-token.local`.

**Cách đọc:** các tool Figma (`get_metadata`, `get_screenshot`, `get_design_context`, `get_variable_defs`, `download_assets`) nằm dạng deferred — nạp bằng ToolSearch `select:` trước khi gọi. `get_metadata` trên trang/section trả file rất lớn: để tool tự lưu rồi parse bằng python. `download_assets`: `defaultScale` tối đa 4, xuất PNG nền giấy `#F2EFF3` đặc (tách nền bằng flood-fill từ mép); `rawImages` trả ảnh nguồn gốc (bìa artist tới 2048px, avatar, chữ ký) — lấy từ đó thay vì cắt ảnh màn hình.

**Bản đồ trang** (file `gkeJ9XIqtVCRo6io2FxehV`): `Collection` `860:2703` · `Coloring Free Mode` `1:30` · `Homepage` `235:2` · `Paywall` `267:775` · `Community` `426:2041` · `Color Peek` `1065:4073`.

**Frame iPad dọc 768×1024** (xuất @3 ra 2304×3060, canvas trắng ở x348–1955, y558–2165): màn tô có công cụ cọ `2051:46313` (mặc định `2051:45276`, mở bảng màu `2051:43145`) · danh sách Artist Collection `1304:14363` · popup Artist Profile "Real Artists, Real Stories" `1280:25194` (trong frame `1280:24528`) · chi tiết bộ sưu tập "Three Lands, One Spirit" `860:7032`. **Frame mobile / frame lấy biến màu-phông bằng `get_variable_defs`:** `2254:28342` (Mobile/Color Free Mode), `2253:27784`, `1383:15083`.

**Thành phần lẻ:** bánh xe màu `2041:36578` (tablet) / `2040:35026` (mobile, lớn hơn) · công cụ trạng thái Selected: bucket `2044:40316`, soft brush `2044:40585`, grain `2044:40386`, brush `2044:40462`, autograph `2044:40640`, texture `2123:89823` · thẻ palette `2038:34909`.

## 2. Kho tranh — Google Drive

| Mục | Giá trị |
|---|---|
| Thư mục gốc | `1a_OLUOnrVVUQfJWg9EVmB-kRBI1E3VJO` (https://drive.google.com/drive/folders/1a_OLUOnrVVUQfJWg9EVmB-kRBI1E3VJO) |
| Cấu trúc | 100+ thư mục con (liệt kê một lượt đã chạm trần 100), đặt theo ngày (`10_20`, `9_30`…), bộ sưu tập (`BST Fall`, `Petal Paws`, `BST Tiny`…) hoặc artist (`Artist Kuro`, `Artist Thùy Linh`) |
| Quyền | service account `sa-workspace` **chỉ đọc** (đã kiểm 22/10/2026: liệt kê được thư mục gốc); không ghi được lên Drive này |
| Đọc / kéo | liệt kê qua MCP `google-workspace` `drive_list` / `drive_search` (tìm theo mã tranh: `name contains '<mã>'`); kéo file bằng `python scripts/drive_pull.py --file <id> --out <đường dẫn>` |
| Định dạng | mỗi tranh là SVG potrace MỘT path đen trên nền trắng — **không có vùng tô sẵn**; vùng tô tách lúc chạy (raster, gắn nhãn vùng trắng kín) |

**Bản đã kéo về repo (13 tranh, có trong git):** `products/AA/product-info/playable-ads/applovin/_src/<mã>.svg`; bảng mã → category → tên nằm ở `_src/arts.json`; bộ màu chấm tay `_src/colorways/<mã>.map.json` (công cụ `_src/author_colorway.py`); catalog đầy đủ của app: `products/AA/Raw Data/AdminDB/AA_picture_catalog_20261002.csv`.

| Mã | Tên (arts.json) |
|---|---|
| 1260100001 | Forest Fairy's Harvest |
| 1710140001 | Cozy Autumn Mug |
| 1810310001 | Fairy Tale Castle on a Hill |
| 1810340001 | Peaceful Lakeside Village |
| 1940440001 | Chibi Capybara Hot Spring Retreat |
| 2820160001 | Cute Animals in a Magical Flower Balloon |
| 2830260001 | Sweet Waffles and Ice Cream Delight |
| 2880040001 | Kasbah Building Entrance |
| 3190010001 | Bear Cub Hugging a Giant Pumpkin |
| 3190030001 | Bunny's Marshmallow Roast |
| 3200360001 | Young Girl Taking a Break Outdoors |
| 3210010001 | Cartoon Lion Resting in a Grassy Field |
| 3250130001 | Halloween ghost with pumpkin bucket |

**Tô tranh ra ảnh dựng store (RGBA 2048, nền ngoài trong suốt):** `colorize_art.py` đọc `_src/<mã>.svg` + `colorways/<mã>.map.json`, ghi ra `<mã>.png` (bộ màu chấm tay), `<mã>_line.png` (bản nét) và các biến thể trong `VARS` (`__vivid` = tăng bão hoà HSV ×1,55–1,75, độ sáng ×0,97). Xoay hue làm lệch màu tranh có nhân vật — dùng ánh xạ bảng màu theo độ sáng (`palettes.json`). Công cụ đang nằm trong thư mục nháp bên dưới, đường ra còn gõ cứng.

**Tranh có bản NGHỆ SĨ TÔ SẴN (3 bảng màu) — dùng cho Header/Search Result (23/10/2026):** thư mục con `Output/<mã tranh>` của các thư mục ngày/BST (vd `/30_7/Output/1315040001`) chứa `<mã>-01.svg`, `-02.svg`, `-03.svg` = cùng một tranh, ba bảng màu do nghệ sĩ tô; mỗi file là SVG Illustrator có hai nhóm `Mang` (mảng màu) và `Net_11_` (nét) → render vector ở mọi cỡ, tách được lớp nét. Tranh đã dùng: **1315040001 bản `-02`** (catalog: "The gnome's berry home"; Drive file id `11YB8FBfzqHLDyFsDCeMoXj3W2xrV2g-G`, thư mục `/30_7/Output/1315040001`). Lưu ý: `drive_search` theo mã tranh trả rỗng (kể cả mã đã kéo trước đó) — muốn tìm file phải liệt kê/duyệt thư mục (`drive_list` theo `folder_id`, hoặc duyệt đệ quy bằng service account chỉ-đọc); tên file là `<mã tranh>.svg` hoặc `<mã tranh>-0N.svg`.

**Tranh nghệ sĩ tô sẵn đã dùng cho Search Result "a lovely mess" (23/10/2026)** — Drive file id (duyệt SA chỉ-đọc; `builders/render_arts.py` tự kéo nếu thiếu và render PNG 2048 vào `art/<mã>_artist.png`; thư mục dưới tính từ gốc kho `1a_OLUOnrVVUQfJWg9EVmB-kRBI1E3VJO`):

| Tranh (bản) | Drive file id | Thư mục |
|---|---|---|
| 9870010001 `-01` (tiên + rồng hồng) | `1IYbojm8YEQawYESFz3dD0tMl0n3EvbcO` | `/13_5/Output/9870010001` |
| 8180080001 `-01` (lâu đài trên đảo bay) | `124GOmQ8rYGWZjonSDJYIrZSRTXIaS86_` | `/18_8/Output/8180080001` |
| 1260830001 `-03` (tiên ôm hai chú cáo) | `1DnKrPDFfFqPa1a2MqtUseRCdeXltxQEW` | `/11_9/Output/1260830001` |
| 1315010001 (cây đèn lồng) | `1doDWZttQWTg8fuEbC7mlUQJsTHC3oCR6` | `/30_7/Output/1315010001` |
| 1231220001 `-01` (chồn phù thuỷ) | `1tvSQt8V2p1BJfGMzPAxfw0X06ksuN7V8` | `/16_9/cuteeee animal/output/1231220001` |
| 3031220001 `-03` (khu vườn thú nhỏ) | `1RgmmNiYLg5m3y6PjuuJdehx7tMvrj1Ww` | `/16_9/Cute bean/Output/3031220001` |
| 1315030001 `-02` (giường giữa rừng nấm) | `1RjBt1fZKqG44hZWoEWAqU2ao4Z_6-WUt` | `/30_7/Output/1315030001` |
| 130033 `-02` (nhà trong thân cây) | `1yvp7cqdAQYMyMUF1LkKoFpfL0LZ2uQaZ` | `/5_4/SKETCH/Output/130033` |
| 130034 `-01` (rừng nấm đỏ) | `1Le5_VpxCY-uoZSZlfieUTu-Ni2PHfBu-` | `/5_4/SKETCH/Output/130034` |
| 1305030001 `-03` (góc đọc sách trong rừng) | `1Nit4_4zEFIFLhpfRho63-g0kwM5_SlVX` | `/30_7/Output/1305030001` |

Mọi tranh trên: SVG 2048×2048 đã có màu. Quyền dùng cho quảng bá store CHƯA xác nhận (cùng trạng thái với bộ screenshot).

## 3. Tư liệu đã dựng từ hai nguồn trên (chỉ có trên máy này)

Thư mục nháp `products/AA/scratchpad/aso-creative-ipad-20261021/` (nằm trong `.gitignore`, **không lên git**): UI Figma đã xuất (`ui/`, `ui_s2/`), thành phần lẻ tách nền + bìa artist gốc (`ui_el/cut/`, `ui_el/covers/`), tranh đã tô (`art/`), khung dựng chung `kit.py`, 8 script khung `build_s4_*`, `README_s4.md` (quy ước), `copy_deck.json` (chữ), ảnh ra ở `set4/final/{ipad,iphone}/`. Mất thư mục này thì dựng lại được hoàn toàn từ **mã node ở mục 1 + mã tranh ở mục 2**.

Tranh dùng trong bộ 8 ảnh: khung 1 = 1260100001 · khung 2 = 1810340001 (3 bảng màu) · khung 3 = 3200360001 · khung 6 = 1940440001 + 3190010001 + 2820160001 · khung 7 = 3190010001 · khung 8 = 1940440001, 3190010001, 3190030001, 3210010001, 2820160001. Khung 4 (nét cọ) và 5 (artist) không dùng tranh trong kho.

## 4. Việc còn mở

- **Quyền dùng tranh trong kho cho ảnh quảng bá store chưa ai xác nhận** (và bìa/tên/chân dung artist ở khung 5). Chi tiết từng nội dung: `set4/final/03_checklist-quyen-su-dung-artist.md` trong thư mục nháp.
- Nếu muốn bộ dựng sống lâu hơn máy này: chuyển `kit.py` + script khung + `colorize_art.py` ra thư mục có git và bỏ đường dẫn gõ cứng (chưa làm — cần Leader duyệt).
