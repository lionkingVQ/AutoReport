# Mazii — AI Image-Gen Reference Spec

> **Loại:** Product Info
> **Cập nhật:** 26/06/2026 | **Nguồn:** `brand-guideline.md` (PDF gốc 37 trang) + Kho thiết kế đã triển khai 2026 (Google Drive — xem §5). Đánh giá lại 26/06/2026 (đối chiếu brand guideline + soi creative theo campaign + phản biện độc lập).
> Spec để điều khiển AI gen ảnh (GPT Image, Ideogram, Flux...) ra creative đúng chất Mazii. Đọc khi: viết prompt gen banner/social/in-app event, brief Codex build tool gen ảnh hàng loạt, chọn ref đính kèm, hoặc audit ảnh AI tạo ra có đúng brand không.

---

## 0. Cách dùng spec này (quan trọng)

AI gen ảnh đúng brand cần **2 lớp đầu vào song song**, thiếu một là ra ảnh lệch:

1. **Luật cứng (text)** → nhét vào prompt: mã màu (theo key visual campaign), mascot, tỷ lệ, do/don't (§2 + §4).
2. **Ảnh tham chiếu (reference image)** → đính kèm 2–4 ảnh mẫu **cùng campaign/cùng archetype** khi gọi model (§5). Đây là thứ dạy model "thần thái" mà chữ không tả hết.

> Quy trình thực dụng (xem §6, lý do §7): **AI gen phần NỀN + vật thể trang trí → chữ và mascot overlay thủ công bằng HTML/CSS.** AI KHÔNG render chữ, KHÔNG sinh mascot, KHÔNG quyết màu brand.

> **Ràng buộc phong cách — Leader xác nhận 16/07/2026 (thắng mọi chỗ khác trong spec này):** style thật của Mazii = **nền PHẲNG** (lưới ô vuông, hoặc comic sunburst + chấm halftone) + **vector phẳng**. **KHÔNG** 3D render, **KHÔNG** gradient mềm/nặng, **KHÔNG** cảnh minh hoạ kiểu tranh (Phú Sĩ, trời đêm, bokeh, mesh), **KHÔNG** ảnh minh hoạ AI làm nền — bộ nền AI kiểu đó đã bị bác. Nền ưu tiên dựng bằng code (SVG/CSS, xem `aso-backgrounds/README.md`) để đúng màu brand và tái lập; chỉ AI gen nền khi user yêu cầu rõ, và khi đó prompt §3 phải ra phong cách phẳng như trên. Chi tiết style: `brand-guideline.md` §5.

> **Cách AI imagegen "học theo" — đọc kỹ:** mình **KHÔNG train được** GPT Image / model nào. "Học theo" = lúc tạo ảnh, mình **đính kèm vài ảnh mẫu cùng phong cách** (in-context reference) + mô tả luật bằng chữ. Claude **không gen ảnh** — Claude lo phân tích ref + viết prompt + overlay chữ/mascot. Vì vậy reference set phải: gom đúng nhóm (cùng campaign/archetype), ưu tiên bản **nền sạch** (đã xoá chữ+mascot), và ≥3–5 mẫu/nhóm để model trích "mẫu số chung". Ref trộn nhiều style hoặc còn nguyên chữ → model học loạn (xem §7).

---

## 1. MÔ HÌNH 3 LỚP — cách màu & style thật sự vận hành ở Mazii

> **Đính chính nền tảng (26/06/2026):** bản spec cũ chia "Hệ A = nền VÀNG / Hệ B = nền XANH" và ngầm hiểu *màu gắn theo loại creative*. **Sai.** Brand guideline gốc (trang 21–24) KHÔNG gán màu theo nền tảng (social/store/ads) cũng KHÔNG gán màu theo loại campaign (event/sale) — nó chỉ cho **1 bảng màu chung + quy tắc phối 6:3:1**, để mỗi campaign tự chọn key visual. Quan sát kho thật xác nhận: cùng chủ đề JLPT xuất hiện ở cả nền vàng (hộp quà) lẫn nền xanh (nhả vía, tài trợ) → **màu là lựa chọn của từng CAMPAIGN, không phải hằng số theo kênh/loại.**

Mọi creative Mazii = chồng **3 lớp**:

### Lớp 1 — BRAND DNA (bất biến: luôn có ở MỌI creative, MỌI nền tảng, MỌI campaign)
Đây là thứ làm ảnh "ra chất Mazii" bất kể màu gì. **Không bao giờ bỏ:**
- **Mascot Maziiko** — mèo xanh dương, bụng trắng, **vòng tròn chữ あ đỏ** trên bụng. Vui vẻ, lanh lợi.
- **Nền có tia sáng toả tròn (radial sunburst)** từ tâm + lấm tấm **halftone dots**.
- **Typography hero siêu đậm, viền dày 2 lớp** — font **Neulis Cursive** (kể cả tiếng Việt có dấu).
- **CTA: nút pill bo tròn** (thường vàng) + mũi tên.
- **Decorative:** sao sparkle, sét/tia hồng-magenta, voucher tag, chat-bubble dots (…), confetti.
- **Tín hiệu nhận diện:** kính lúp, chữ あ, shuriken.
- **Accent chủ lực: magenta-hồng** (`#FF52A5` / `#FF6FB4`) — đậm hơn Pink guideline, gần như thay vai "đỏ".
- **Tỷ lệ phối 6:3:1** (nền 60% : chữ 30% : trang trí 10%).

### Lớp 2 — KEY VISUAL theo CAMPAIGN (chọn 1 lần mỗi campaign → phủ ĐỒNG NHẤT mọi điểm chạm)
Mỗi đợt truyền thông (campaign) chọn:
- **Key COLOR** — 1 màu chủ đạo lấy **tự do từ palette** (vàng / xanh / hồng / xanh lục / tím...). **KHÔNG theo nền tảng, KHÔNG theo loại creative.**
- **Hero motif** (vật thể/nhân vật trung tâm), **slogan**, **badge ngày/offer**.

> **Nguyên tắc vàng (đúng như team Design vận hành):** 1 campaign có key visual màu X thì **toàn bộ ấn phẩm cho mọi điểm chạm** (social post, banner, popup/dialog, ads, web, push) **đều cùng vibe màu X**. Ví dụ thật: campaign **Sale −60% (18/06)** trải 4 loại điểm chạm — banner + popup + social + web — đều cùng key visual (xanh đậm + sét hồng + đồng hồ "TODAY ONLY" + badge 18/06 + maneki-neko). Nếu mai một campaign sale chọn key visual **hồng**, guideline cho phép → mọi ấn phẩm theo hồng.

> **Bằng chứng xác nhận (đã soi tận ảnh 26/06/2026):** campaign **Tết "Khai bút đầu năm" (20260210)** dùng **một** key visual **ĐỎ** (mascot áo dài khai bút + sakura + lì xì vàng) đồng nhất qua **6 loại điểm chạm trong cùng campaign**: KV, banner in-app, popup, social, minigame, PC đa khổ. Điểm mấu chốt: **minigame** Tết (nếu theo lối nghĩ cũ "event/quà = vàng") lẽ ra phải vàng — nhưng nó **ĐỎ** như cả campaign. → Màu KHÔNG theo loại creative; màu = key visual campaign (ở đây Tết = đỏ may mắn). Mascot vẫn **xanh + あ đỏ** ở mọi mẫu (Lớp 1 bất biến). Đây là test phân định campaign-keyed vs type-keyed — kết quả: **campaign-keyed**.

> **Bất biến cắt ngang mọi màu:** dù key color đổi theo campaign, **Lớp 1 (Brand DNA) luôn giữ nguyên** — mascot あ đỏ, Neulis, sunburst, CTA pill. Phần lớn cảm giác "nhất quán xuyên điểm chạm" đến từ Lớp 1 (brand system cố định) cộng với Lớp 2 (key color thống nhất trong campaign đó).

### Lớp 3 — MOTIF / LAYOUT ARCHETYPE (mô tả HERO + bố cục theo MỤC ĐÍCH — KHÔNG quy định màu)
Đây mới là phần "Hệ A/B" cũ *đúng nghĩa*: chúng là **khuôn bố cục + hero motif lặp lại theo mục đích creative**, KHÔNG phải luật màu. Màu của mỗi archetype = **key visual của campaign** (cột "màu hay gặp" chỉ là *thói quen quan sát*, KHÔNG bắt buộc):

| Archetype | Hero motif + bố cục | Dùng cho | Màu hay gặp (KHÔNG bắt buộc) |
|---|---|---|---|
| **Reward / Event** (cũ "Hệ A") | Hộp quà nắp xanh, bục/podium, đồng xu "?" bóng, vật thưởng thật; mây bo mềm đáy; mascot đứng cạnh hero như sidekick | sự kiện, quà thưởng, JLPT event, minigame | ấm/vàng-sakura |
| **Sale / Urgency** (cũ "Hệ B") | Con số ưu đãi ("−60%") cực to hồng-magenta; đồng hồ + chữ urgency ("TODAY ONLY") + tag ngày; maneki-neko khung lục giác; sét hồng | giảm giá, flash sale, upgrade | xanh dương |
| **Community / Content** | Hero thông điệp/con số cộng đồng ("1 TỶ"), mascot tương tác vật phẩm; layout thông tin | tài trợ, daily JLPT, nội dung | xanh / đa dạng |

> Cùng 1 campaign có thể dùng **nhiều archetype** (vd campaign Tết vừa có event creative vừa có sale creative) nhưng **chung 1 key color** của campaign đó. Archetype quyết *hero + bố cục*, campaign quyết *màu*.

### Ngoại lệ — STORE / ASO screenshot = EVERGREEN (KHÔNG theo campaign)
Bộ screenshot store là **tài sản nền always-on** (bán core value app quanh năm), giữ **design language brand ổn định riêng** (nền xanh `#1371E2` + pastel luân phiên, feature-led, KHÔNG countdown/sale/dịp), **KHÔNG repaint theo từng campaign**. Đây là việc của skill **designer-aso** (frame-grammar evergreen), tách khỏi creative campaign (skill **designer**). Muốn store theo campaign → dùng **Custom Product Page (Apple) / custom store listing (Play)** làm biến thể riêng cho traffic của campaign đó; listing mặc định vẫn evergreen.

---

## 2. LUẬT CỨNG — màu & nhận diện (từ brand guideline)

### Bảng màu (palette dùng CHUNG — chọn key color cho campaign từ đây)
| Vai trò | Tên | Hex |
|---------|-----|-----|
| Primary (giá trị brand mạnh nhất) | Mazii Blue | `#1371E2` |
| Truyền thông | Yellow 300 | `#FFB700` |
| Accent đỏ | Mazii Red | `#D9362A` |
| Accent hồng (burst/ribbon — chủ lực thực tế) | Pink | `#FF52A5` / `#FF6FB4` / `#FF9BCB` |
| Truyền thông | Green 300 | `#31CC66` |
| Truyền thông | Purple 200 | `#A252D5` |
| Text tối | Mazii Black | `#1B1B1A` |

Mỗi nhóm còn ramp sắc độ nhạt→đậm (xem `brand-guideline.md` §4) để phối đa dạng.

- **Tỷ lệ phối:** 6 nền : 3 chữ : 1 trang trí. **Thứ tự lớp màu giữ nguyên, không đảo.**
- **4 combo gợi ý (brand guideline):** (1) Vàng+Xanh dương+Xanh lục; (2) Xanh dương+Vàng+Đỏ; (3) Xanh lục+Vàng+Hồng; (4) Xanh dương+Vàng+Xanh lục.
- **Mục đích bảng màu (trang 22):** "thể hiện nội dung đa dạng đầy màu sắc" → chủ đích là *đa dạng theo từng ấn phẩm/campaign*, KHÔNG khoá 1 màu cho 1 kênh/loại.

### Mascot Maziiko (asset cố định — KHÔNG để AI vẽ lại tự do)
- Mèo xanh dương, bụng trắng, **vòng tròn chữ あ đỏ**, vui vẻ – lanh lợi. Giữ nguyên tỉ lệ/đặc điểm; ưu tiên **dán mascot có sẵn** thay vì AI sinh (lý do §7). Asset: `references/product-info/brand-assets/mascot/`.

### Font (lớp overlay HTML — KHÔNG để AI gen render chữ)
- **Tiêu đề chính: LUÔN dùng Neulis Cursive** (Extra Bold/Black) — **kể cả chữ tiếng Việt có dấu** (đã verify: Neulis phủ đủ dấu tiếng Việt). KHÔNG đổi font chỉ vì text là tiếng Việt.
- **Body / Latin phụ:** Montserrat.
- **Chữ tiếng Nhật (kana/kanji) hoặc cần glyph rộng / CJK (ja, zh-TW):** M PLUS Rounded 1c.
- Chỉ đổi font tiêu đề khỏi Neulis khi Neulis **thực sự thiếu glyph** (verify bằng render thử).
- Asset: `references/product-info/brand-assets/fonts/` (`neulis-cursive/`, `mplus-rounded-1c/`, `montserrat/`). Nhúng `@font-face` đường dẫn local tuyệt đối `file:///D:/...`; Montserrat có `[wght]` → encode `%5Bwght%5D`.

---

## 3. Prompt template (gen NỀN + vật thể) — màu là BIẾN theo key visual campaign

> Prompt tiếng Anh (model chạy tốt nhất). **`{{KEY_COLOR}}` = key color của campaign** (mặc định ví dụ ghi sẵn, nhưng LUÔN thay theo campaign). Chữ + mascot KHÔNG nằm trong prompt — chừa vùng trống.

### Archetype Reward / Event
```
A vibrant, playful FLAT vector promotional background for a Japanese-learning app.
Background in {{KEY_COLOR}} (e.g. warm yellow #FFB700): solid flat color with a flat
two-tone radial sunburst from the center and subtle halftone dots; flat white rounded
clouds at the bottom edge. Center hero: a flat vector open gift box with a blue lid on a
podium, a flat coin with a sparkle "?" (solid fills, thick outlines, flat offset shadows;
no gloss, no gradients, no 3D render); confetti of small gift boxes, coins, magenta-pink
ribbons, sparkle stars, and percent-discount voucher tags scattered around. Festive,
celebratory, gamified lucky-box mood. Bright saturated colors, high energy. Leave the
[TOP / CENTER] area empty for headline text and a mascot to be added later.
--no text, --no letters, --no words, --no watermark, --no human faces, --no mascot
Aspect ratio: [1:1 social | 9:16 portrait | 4:1 in-app banner 4000x1000]
```

### Archetype Sale / Urgency
```
A vibrant, playful FLAT vector promotional background for a Japanese-learning app sale.
Background in {{KEY_COLOR}} (e.g. deep blue #1371E2): solid flat color with a flat
two-tone radial sunburst from the center and subtle halftone dots. Decorative magenta-pink
lightning bolts, white sparkle stars, and small chat-bubble dots scattered around.
Bright, energetic, urgent discount mood. Leave the CENTER empty for a large discount
number, the TOP empty for a headline ribbon, and the BOTTOM-CENTER empty for a pill CTA
button. Bright saturated colors, high contrast.
--no text, --no letters, --no words, --no watermark, --no human faces, --no mascot
Aspect ratio: [1:1 social | 9:16 portrait | 4:1 in-app banner 4000x1000]
```

**Biến thay theo brief:** `{{KEY_COLOR}}` (từ key visual campaign), archetype (motif hero), loại ưu đãi/phần thưởng, tỷ lệ, vùng chừa trống.

### Negative prompt (luôn kèm)
```
text, letters, words, numbers, captions, watermark, human faces, mascot, character,
realistic photo, dull/muted colors, dark background, cluttered, low contrast,
generic stock-photo look, distorted text, gibberish letters, extra limbs,
off-brand colors (orange-dominant, teal-dominant), corporate/B2B flat template,
3D render, glossy highlights, soft or heavy gradients, mesh gradient, bokeh,
illustrated scenery (Mount Fuji, night sky)
```

---

## 4. Do / Don't

| ✅ Nên | ❌ Tránh |
|--------|----------|
| Chọn **1 key color/campaign** rồi dùng đồng nhất mọi điểm chạm | Khoá màu theo nền tảng ("social = X, store = Y") |
| Lấy key color **tự do trong palette** theo brief campaign | Mặc định "sale phải xanh / event phải vàng" như luật |
| Giữ **Brand DNA** (あ đỏ, Neulis, sunburst, CTA pill) ở mọi ảnh | Bỏ DNA để chạy theo màu lạ |
| Nền `{{KEY_COLOR}}` phẳng + radial sunburst phẳng + halftone | Nền tối, nền ảnh thật, nền minh hoạ AI kiểu tranh (Phú Sĩ, trời đêm, bokeh, mesh) |
| Hero vector phẳng (màu đặc, viền dày, bóng đổ phẳng) theo archetype (hộp quà / số % / hero cộng đồng) | Hero 3D render, bóng glossy, gradient nặng |
| Chừa vùng trống cho headline + mascot | Để AI tự render chữ / tự sinh mascot |
| Màu trong palette brand | Cam/teal lạc tông |
| Đính kèm 2–4 ref **cùng campaign/archetype** | Trộn ref nhiều màu/nhiều style → model loạn |

---

## 5. Bộ ảnh tham chiếu chuẩn (reference set)

> **Quy tắc đính kèm:** chỉ kèm 2–4 ảnh **cùng campaign HOẶC cùng archetype + cùng key color** với creative đang gen. Ưu tiên bản **nền sạch** (đã xoá chữ+mascot) — đó là thứ dạy "thần thái" nền mà không làm model cố vẽ lại chữ.

**Kho gốc (canonical source — đã đăng ký):** folder "Thiết kế đã triển khai 2026"
`https://drive.google.com/drive/folders/1olhWEpLzN8xTX4LPj-aOVnTBUE7Iy1ms` (ID `1olhWEpLzN8xTX4LPj-aOVnTBUE7Iy1ms`).
Cấu trúc: `THÁNG{1–6}/<designer>/<campaign YYYYMMDD TÊN>/[touchpoint]/[png|webp]`. ~2.765 ảnh phẳng, ~80 campaign, 6 tháng 2026, 19 locale. Truy cập qua **service account** (`scripts/drive_pull.py`) — folder công khai, không cần share thêm.

**Tổ chức local (kéo về mới dùng được trong skill):** `references/product-info/creative-refs/` — gom **theo CAMPAIGN** (7 folder: tet-2026, sale-jun-60, jlpt-giftbox, jlpt-via, jlpt-minigame-id, sale-doraemon-jun1, community-1ty) + `_clean-bg/` (4 nền sạch sale xanh/hồng + event vàng/đỏ). Xem `creative-refs/_README.md`.

- Mascot → `references/product-info/brand-assets/mascot/`.
- Ảnh chụp **màn hình app thật** cho designer-aso → `references/product-info/app-ui/<locale>/` (folder `UI/` trên Drive KHÔNG có ảnh screen trần).
- Bộ screenshot store mẫu (evergreen reference tỉ lệ) → `references/product-info/aso-screenshot-examples/` (5 locale × iOS/AND).
- Bộ nền PNG opt-in → `references/product-info/aso-backgrounds/` (CHỈ dùng khi user yêu cầu rõ).

---

## 6. Workflow gen 1 creative (thực dụng)

1. **Chốt key visual campaign:** key color (từ palette) + archetype (motif hero) + slogan + offer. Màu lấy theo campaign, KHÔNG theo nền tảng/loại.
2. **AI gen NỀN + vật thể** theo prompt §3 với `{{KEY_COLOR}}` = key color campaign (chừa vùng trống).
3. **Overlay chữ** font brand: tiêu đề = Neulis Cursive (luôn, kể cả tiếng Việt), body = Montserrat, tiếng Nhật/CJK = M PLUS Rounded 1c.
4. **Dán mascot Maziiko** từ asset có sẵn (không AI sinh).
5. **Audit** đối chiếu §1 (đủ 3 lớp) + §2 + §4 (Claude/brand-auditor) trước khi dùng.

---

## 7. Giới hạn đã biết (không tô hồng)

- **Chữ tiếng Việt/Nhật có dấu:** AI gen render **rất tệ** → tách text ra overlay HTML.
- **Mascot Maziiko:** AI **không tái tạo nhất quán** → giữ làm asset cố định.
- **Reference cho imagegen — 4 điều khiến ref CHƯA đủ để model học style nhất quán (khắc phục khi dựng bộ ref):**
  1. **Trộn nhiều key color/archetype** trong 1 lần đính kèm → model thấy style mâu thuẫn, blend ra ảnh lệch. → Chỉ kèm ref cùng nhóm.
  2. **Ref còn nguyên chữ + mascot + CTA** → model học luôn cả chữ rồi cố vẽ lại → gibberish + mascot méo. → Dùng bản **nền sạch** ở `creative-refs/_clean-bg/` (4 plate sale xanh/hồng + event vàng/đỏ, dựng HTML/CSS deterministic, không chữ/mascot). KHÔNG bổ sung bản nền **3D bóng** (hộp quà/podium): Leader 16/07/2026 loại 3D — nền mới dựng bằng code theo phong cách phẳng (xem ghi chú ràng buộc phong cách ở §0).
  3. **1 ảnh / 1 concept** → mỗi style chỉ 1 điểm, model không trích được "mẫu số chung". → Cần ≥3–5 mẫu/style.
  4. **Tỉ lệ trộn** (ngang/dọc/vuông) → khoá aspect ratio bằng prompt (§3), KHÔNG để ref quyết layout.
- **Màu quyết bằng LUẬT CỨNG text** (key color campaign), KHÔNG để model tự "đoán màu" từ ref hỗn hợp. Ref chỉ dạy thần thái.
</content>
</invoke>
