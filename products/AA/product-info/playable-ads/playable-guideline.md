# Guideline playable AppLovin — Artasy (AA)

> **Cập nhật:** 19/10/2026 · **Phạm vi:** mọi playable trong [`applovin/`](applovin/) (bản v1, 9:16, nền tím kiểu store).
> **Nguồn:** (1) trang chính thức AppLovin → Creatives → Best practices & guidelines (mục HTML playable) · (2) [`../brand-guideline.md`](../brand-guideline.md) (từ Figma) · (3) lưu ý của Leader 19/10/2026: auto-tô phải ra tranh đẹp (§3) và playable là quảng cáo, không phải bản sao giao diện app (§0).

---

## 0. Nguyên tắc nền — playable là QUẢNG CÁO, không phải bản sao giao diện app (Leader, 19/10/2026)

> Brand guideline / Figma dùng để **rút trích phần tử (màu, phông, bảng màu, kiểu nút) và phong cách**, không phải để dựng lại màn hình app. Người xem quảng cáo không cần các nút của app.

1. **Bố cục tối giản, chỉ gồm:** logo + tên, một tiêu đề, một dòng gợi ý thao tác, tranh, **bánh xe màu** (kèm thanh sắc độ nằm trong lõi), nút tải (hiện sau chạm đầu), endcard một CTA. Đây chính là bố cục v1; mỗi format §6 chỉ được thêm đúng phần tử đã nêu ở bảng (thanh tiến độ / ngón tay mô phỏng / nhãn tâm trạng / thẻ ảnh mẫu).
2. **Cấm phần tử thừa:** nút quay lại, nhạc/cài đặt, phóng to, lịch sử màu, tab cạnh, tẩy/chấm màu/undo/redo, tên bảng màu kèm mũi tên điều hướng, icon bảng màu… — mọi nút trang trí không phục vụ hành động **tô** hoặc **CTA**.
3. **Tông chủ đạo tím:** nền gradient lavender → violet kiểu store, nút chính `#AE61E5`, nét trang trí chỉ họ tím/trắng. Không dùng nền xám-trắng kiểu màn hình app.
4. Bản "native Liquid Glass" (v2) dựng theo màn hình app **đã bị loại 19/10/2026** vì quá nhiều phần tử như app; 3 bản dựng, khuôn và asset Figma của nó đã **xoá** (còn trong lịch sử git, commit `eebb2184`); các bản v0 cũ cũng đã xoá.

## 1. Chuẩn AppLovin — cách các bản đang đáp ứng

| Yêu cầu của AppLovin | Cách đáp ứng | Kiểm bằng |
|---|---|---|
| ≤ 5 MB, **một** file HTML, tài nguyên nhúng base64, **cấm gọi mạng ngoài** | 123–139 KB; tranh, icon, phông đều nhúng; `build.py` thoát lỗi nếu >5 MB hoặc có tham chiếu ngoài | `build.py` in dung lượng + "tài nguyên ngoài: KHÔNG" |
| MRAID 2.0: **chờ `ready`** (hoặc `getState()≠'loading'`) rồi mới gọi API MRAID **và quyết định bố cục/kích thước** | Toàn bộ khởi động (`fit`, dựng bánh xe/bảng màu, gắn sự kiện) nằm trong `boot()`, chỉ chạy sau `ready`; trước đó sân khấu ẩn | test giả `getState()='loading'` → sân khấu ẩn, bắn `ready` → hiện, 0 lỗi |
| Click-through bằng **`mraid.open()`** | `openStore()` gọi `mraid.open(url)` (App Store / Play theo UA); `window.open` chỉ là đường lùi khi chạy ngoài SDK | test: sau khi tô, bấm CTA → `open` nhận link đúng |
| **Không chuyển store ở chạm đầu**, không auto-click | Nút GET và CTA bị chặn tới khi đã tô ≥ 1 vùng | test bấm sớm → `open` = 0 lần |
| **Timer chỉ bắt đầu sau tương tác đầu**; âm thanh tắt tới tương tác đầu | Chỉ có một timer (nhắc gợi ý khi nhàn rỗi 5 s) và nó chỉ chạy sau chạm đầu; không có âm thanh. Ngoại lệ có chủ ý: format `cocolor` chạy hoạt ảnh minh hoạ ~3 s trước chạm đầu (chỉ hiệu ứng thị giác — không đếm giờ, không chuyển store, dừng ngay khi người xem chạm); format `mood` hẹn giờ hiện endcard nhưng chỉ sau khi người xem chọn tâm trạng (§6) | đọc mã |
| Chạy được **dọc lẫn ngang** | Sân khấu cố định 9:16 co vừa cửa sổ (màn ngang → cột 9:16 ở giữa); `resize` / `orientationchange` / MRAID `sizeChange` đều gọi `fit()` | chụp 390×693 và 960×540 |
| Tạm dừng khi bị ẩn | `viewableChange` → dừng timer nhắc | đọc mã |
| **Playable Analytics** (sự kiện đo của AppLovin — bài "HTML analytics integration") | Mọi bản gọi `window.ALPlayableAnalytics.trackEvent(<tên>)`, luôn bọc kiểm tra tồn tại, mỗi sự kiện một lần, không tự định nghĩa đối tượng. Thứ tự: `LOADING` (bắt đầu dựng bản đồ vùng) → `LOADED` → `DISPLAYED` → `CHALLENGE_STARTED` (lần tô đầu **của người chơi**; ngón tay mô phỏng của `cocolor` không tính) → `CHALLENGE_PASS_25/50/75` (theo tiến độ tô; `mood`: theo số tâm trạng đã thử) → `CHALLENGE_SOLVED` + `ENDCARD_SHOWN` (khi hiện endcard) → `CTA_CLICKED` (bấm GET/CTA đã qua cổng "đã tô"). **Không** dùng `CHALLENGE_FAILED`/`RETRY` (không có thua) và `COMPLETED` (đã deprecated). Giả định cần AppLovin xác nhận: coi "tô xong trang" là thử thách (bài khuyên không gắn cho demo thuần không thắng/thua) | test giả SDK: đúng thứ tự, mỗi sự kiện một lần, GET/CTA sớm không gửi `CTA_CLICKED`, ngón tay mô phỏng không gửi `CHALLENGE_STARTED`; đọc kết quả thật ở cột `html_displayed`/`challenge_*` của `applovin_playable_daily_usd_<MÃ>.csv` |
| Nút đóng do SDK cấp | chừa ~200 px bên phải dải header | nhìn ảnh |
| Tải nhanh, tương tác được | không tải gì ngoài file; bản đồ vùng dựng ngay sau `ready` | — |
| **Thử trên AppLovin Playable Preview** (https://p.applov.in/playablePreview?create=1) | **Chưa làm** — cần tài khoản AppLovin; bắt buộc làm trước khi chạy thật | — |

## 2. Chuẩn brand (Figma)

- Phông: tiêu đề **Petrona Bold**, thân **Manrope** 500/600/700 (nhúng bản subset, tạo bằng `_src/make_fonts.py`). Cỡ chữ chỉ dùng token Figma: 10 · 12 · 13 · 14 · 16 · 18 · 22 · 24.
- Màu: chính `#AE61E5`, màu cọ `#A273E5`, chữ `#3E3B47` / `#65636D` / `#8E8C99`, ô chấm của khung tranh `#E3DFE6`. **Bảng màu của playable = 9 mảnh bánh xe màu Artasy** (`#B88D6D · #9EC582 · #F3A8AD · #FFE5E4 · #F084A4 · #667057 · #F59F84 · #914D4E · #C0B2E3`, mặc định hồng `#F084A4`) — không dùng bảng "Basic" 10 màu của store (có xanh dương/đỏ tươi/hồng neon lệch brand). **Hiển thị dạng bánh xe** nửa dưới màn hình (18 mảnh 20° = 9 màu lặp 2 vòng để nửa trên luôn đủ 9 màu); chọn 1 mảnh thì bánh xe **lăn mảnh đó ra chính giữa** (đường quay ngắn nhất, ~0,5 s), mảnh được chọn nổi lên, màu cọ đổi theo; thanh sắc độ nằm trong lõi trắng. Chi tiết: [`../brand-guideline.md`](../brand-guideline.md).
- Nền gradient lavender → violet giữ kiểu ảnh store (không phải token Figma) để giữ tông tím chủ đạo (§0); mọi phần tử còn lại (phông, màu chữ, nút chính, bảng màu) theo token.
- Giọng copy theo [`brand-voice.md`](../../knowledge-base/brand/brand-voice.md): không ngôn ngữ trị liệu, không thành tích, không "free".

## 3. Quy tắc auto-tô — lưu ý của Leader (19/10/2026)

> Khi hiệu ứng tự động tô toàn tranh chạy xong, **artwork cuối cùng phải là một tranh đẹp, màu sắc hợp lý** — không phải đổ màu bừa bãi.

1. **Cấm** tô ngẫu nhiên / băm theo toạ độ / xoay vòng bảng màu. Mỗi tranh có **bộ màu chuẩn chấm tay theo ngữ nghĩa** (trời, cây, nhân vật, đồ vật…): [`applovin/_src/colorways/<mã tranh>.map.json`](applovin/_src/colorways/) → build thành `<mã tranh>.json` (seeds) và nhúng vào playable.
2. Màu lấy từ **họ màu thương hiệu** (bánh xe 9 màu Artasy + biến thể sáng/tối), mỗi tranh một câu chuyện màu (Halloween dusk, campfire hoàng hôn, autumn cocoa); nhân vật chính nổi trên nền, vùng kề nhau đủ tương phản; chi tiết nhỏ chưa khai thì thừa hưởng màu vùng bao quanh, đậm hơn 18%.
3. **Hoàn thiện = tô lại cả tranh** theo bộ màu chuẩn, kể cả những vùng người chơi đã tô (để bức cuối luôn hài hoà dù người chơi chọn màu thế nào); sóng màu lan ra từ điểm vừa chạm. Nền ngoài khung trả về giấy trắng; tranh **không khung** (nền ngoài là một phần bức tranh, vd trời) khai thêm khoá `"outside": "#RRGGBB"` trong `.map.json` (đừng khai số vùng nền trong `regions`).
4. Hoạt ảnh tô mới của một vùng **thay thế** hoạt ảnh cũ của vùng đó (tránh màu người chơi đè lên sóng hoàn thiện).
5. **Không giao tranh chưa có bộ màu riêng** (mã có đường lùi theo thứ tự diện tích chỉ để không vỡ, không đạt chuẩn đẹp).

## 4. Đặt tên file + thêm tranh mới

**Quy ước tên (cố định, không đặt tay):** `aa_applovin_<format>-<category>-<mã tranh>_v1-brand-9x16` (đuôi HTML), ví dụ `aa_applovin_coloring-cute-3190030001_v1-brand-9x16`, `aa_applovin_mood-landscapes-1810340001_v1-brand-9x16`. `<format>` = `coloring` (bản gốc) · `onepage` · `cocolor` · `mood` · `peek` (§6); mỗi tranh khai danh sách `formats` trong `arts.json`.
- `<category>` = **category chính thức của app** trong catalog tranh (`Raw Data/AdminDB/AA_picture_catalog_*.csv`, cột `categories`, lấy giá trị đầu, giữ nguyên chữ của catalog): `cute · landscapes · people · creatures · magic · fairy · food · culture · holiday · animal · lettering · horoscope · tutorial`. Tranh chưa có trong catalog thì suy theo chủ đề và ghi chú trong `arts.json`.
- `<mã tranh>` = mã ảnh của app (truy ngược được về kho Drive + catalog). Không đặt tên theo "vẻ ngoài" (ghost, bunny…).
- Nguồn sự thật: [`applovin/_src/arts.json`](applovin/_src/arts.json) (mã → category + tiêu đề); `build.py` tự suy tên file từ đó, tranh chưa khai thì **không dựng**.
- Chọn tranh: SVG potrace, khung **vuông**, độ khó easy/medium, **không có watermark của bên thứ ba** (vd "SOUTHERNLOTUS.COM"), không chủ đề tôn giáo/LGBTQ+/hôn nhân (brand safety).

```
# 1) khai tranh trong applovin/_src/arts.json (id, category theo catalog, title); kéo SVG vào _src/ bằng scripts/drive_pull.py --file <id>
python products/AA/product-info/playable-ads/applovin/_src/author_colorway.py analyze <mã tranh>   # ảnh đánh số vùng (thư mục tạm)
# 2) tự chấm màu → applovin/_src/colorways/<mã tranh>.map.json   {"name": "...", "regions": {"<số>": "#RRGGBB"}}
python products/AA/product-info/playable-ads/applovin/_src/author_colorway.py export <mã tranh>    # ghi seeds + ảnh xem trước
# 3) dựng (tên file tự theo category)
python products/AA/product-info/playable-ads/applovin/_src/build.py --svg <mã tranh>.svg           # hoặc --all cho mọi tranh trong arts.json
```
Tranh SVG lấy từ kho Drive Artasy (`scripts/drive_pull.py --file <id> --out products/AA/product-info/playable-ads/applovin/_src`). `build.py` thoát lỗi nếu tranh chưa có bộ màu chuẩn.

**Bản theo mùa/chủ đề (ngoại lệ có chủ đích của §0 mục 3, 04/11/2026):** `build.py --theme <tên>` đổi nền, màu chính, bánh xe màu, nét trang trí và chữ title/endcard trên cùng một khuôn (không fork). Hiện có `xmas` (Giáng sinh: nền kem → đỏ Noel, nút `#C8102E`, bánh xe đỏ/xanh thông/vàng/kem/xanh băng); tên file thêm hậu tố, ví dụ `aa_applovin_coloring-cute-1840280001_v1-xmas-9x16`. Tranh Giáng sinh khai trong `arts.json` với `"formats": []` (chỉ dựng bằng `--theme xmas`, không lọt `--all`); bộ màu tô sẵn chấm theo tông Noel bằng `_src/author_xmas.py <mã>` rồi `author_colorway.py export <mã>`. Thêm chủ đề mới = thêm mục vào `THEMES` trong `build.py` — `build.py` thoát lỗi nếu một chuỗi cần thay không còn trong khuôn. Cổng nghiệm thu §5 vẫn áp đủ, riêng ý "nền tím chủ đạo" đọc theo màu của chủ đề.

## 5. Nghiệm thu trước khi giao

- [ ] `build.py`: dung lượng ≤ 5 MB, "tài nguyên ngoài: KHÔNG", "chỗ giữ chỗ chưa thay: KHÔNG".
- [ ] **Bố cục đúng §0**: chỉ các phần tử trong danh sách cho phép, không nút/tab thừa; nền tím chủ đạo; bảng màu = bánh xe 9 màu Artasy, chọn thì lăn ra giữa.
- [ ] Test tự động (Chromium): 0 lỗi console · MRAID `loading → ready` · CTA/GET bị chặn trước lần tô đầu · màn cuối + `mraid.open` đúng link · ngang/dọc.
- [ ] **Tranh cuối khớp bộ màu chuẩn** (đọc điểm ảnh tại mọi seed = 100%) và **đã xem ảnh tranh cuối**: đẹp, hợp lý.
- [ ] Upload AppLovin Playable Preview, ghi lại kết quả.

## 6. Các format playable (19/10/2026)

Nguồn ý tưởng: đề xuất format playable ngày 19/10/2026 (cơ sở: báo cáo Meta creative 14/09 — "tô cùng", nét trắng → màu đầy, lời rủ; báo cáo hành vi in-app — 53,2% user chỉ tô 1 bức; brand-voice). Một khuôn `playable.template.html` phục vụ cả 5 format qua biến `FMT` (build.py gắn). Mọi format giữ nguyên §0: không thêm nút/tab như app — chỉ thêm đúng phần tử nêu dưới đây.

| Format (`<format>`) | Ý tưởng | Cơ chế | Phần tử thêm | Tranh đã dựng |
|---|---|---|---|---|
| `coloring` | bản gốc: chạm để tô | bánh xe màu + thanh sắc độ, tự hoàn thiện | — | 13 tranh |
| `onepage` | "Một trang là đủ" — hứa ít hơn: một trang, vài phút, không chuỗi ngày | như gốc; thanh tiến độ "One page · a few minutes" chạy theo số vùng đã tô; endcard "One page is enough. No streaks. No next page." | thanh tiến độ nhỏ | food 2830260001 · landscapes 1710140001 · holiday 3250130001 |
| `cocolor` | "Tô cùng" — biến lời rủ "color with me" thành cơ chế | vòng tròn "ngón tay" mô phỏng tô 4 vùng lớn bên trái trong ~3 s (bánh xe lăn theo), rồi nhường lượt ("Your turn."); hoạt ảnh minh hoạ, **không** tính là tô của người chơi (nút GET/CTA vẫn khoá tới lần tô đầu của người xem); người xem chạm là demo dừng ngay | ngón tay mô phỏng | cute 3190030001 · people 3200360001 · fairy 1260100001 |
| `mood` | "Một chạm, một tâm trạng" — cả tranh lên màu bằng một chạm | bánh xe = 6 tâm trạng (Storybook, Blush, Mint, Honey, Lilac, Night); chọn tâm trạng → sóng màu dâng từ đáy phủ cả tranh, đổi qua lại được; chạm vùng = tô vùng đó theo màu tâm trạng; sau tâm trạng thứ 3 (hoặc ~4 s yên) hiện endcard. Màu tâm trạng **sinh tự động** từ bộ màu chuẩn (xoay tông về một màu trung tâm, giữ độ sáng, chặn bão hoà — `build.py` `MOODS`), phải **xem lại bằng mắt** cho từng tranh mới | nhãn tâm trạng trong lõi bánh xe | landscapes 1810340001 · landscapes 1810310001 · magic 2820160001 |
| `peek` | "Tô theo ảnh mẫu" — giới thiệu Color Peek | **vẫn giữ bánh xe màu + thanh sắc độ** (thu nhỏ, bên phải); Color Peek chỉ là **lựa chọn thêm**: thẻ **tranh mẫu = chính tranh đã tô xong** (có nét, bộ màu chuẩn; `colorways/<mã>.ref.png` do `author_colorway.py export` sinh) nằm cạnh bên trái. Chạm vật nào trên mẫu thì lấy đúng màu vật đó (trung vị vùng chạm, bỏ điểm nét) và màu đó thành màu gốc của thanh sắc độ (chỉnh đậm nhạt được như màu bánh xe), rồi chạm vùng tương ứng trên tranh tô để đổ; vòng chọn nhấp nháy đúng chỗ tương ứng với vòng gợi ý trên tranh. **Không dùng ảnh nhoè/bảng màu trừu tượng, không bỏ bánh xe** (Leader 19/10) | thẻ tranh mẫu + vòng chọn màu (bánh xe thu nhỏ) | culture 2880040001 · cute 1940440001 · cute 3190010001 |

**Lưu ý khi dùng:**
- Mọi format là **giả thuyết chưa chạy thật**: chưa thử AppLovin Playable Preview, chưa có số playable của AA. Khi đo, chọn thắng/thua theo tỉ lệ trả tiền theo lượt cài và D1, không chỉ CPI (xem đề xuất 19/10).
- `peek`: câu chữ endcard "Meet Color Peek. Pick colors from a reference." lấy theo màn Color Peek của Figma — Product nên xác nhận đúng chức năng trong app hiện hành trước khi chạy thật; khung phải là "lấy cảm hứng", không chấm đúng/sai (brand-voice).
- Tranh **không khung** có khoá `outside` (sư tử, lâu đài) mới tô được nền; tranh không khai thì giấy trắng ngoài tranh **không tô được** (chạm vào không có tác dụng).
- Thêm format mới = thêm nhánh `FMT` trong khuôn + khai trong `build.py` (`FORMATS`) + cập nhật bảng này + thêm test; cổng nghiệm thu §5 áp cho mọi format.
