# ASO Screenshot Guideline — Layout, Typography, Contrast, Callout

> **Loại:** Product Info | **Cập nhật:** 15/07/2026 | **Nguồn:** đo pixel trực tiếp trên ảnh screenshot ASO đang live thật (`aso-screenshot-examples/VI/IOS/2,3,7,8.png`) + bản render đã được Leader MKT duyệt phần layout/hình ảnh (band_h=0.25, không viền chữ, bóng mềm, text theo nền).
> Đọc bởi `scripts/aso-screenshot/resolve_brand_pack.py` → gộp vào `brand.json` key `screenshot_layout` + `background_bank`. Skill `designer-aso` ưu tiên đọc các giá trị này; chỉ dùng default cứng trong code khi file này vắng mặt.

---

## §1 Layout chuẩn

- `band_h` theo role (tỉ lệ chiều cao khung dành cho headline+subcaption), đã duyệt qua bản render thực tế (v6):

| role | band_h |
|---|---|
| hook | 0.26 |
| clarity | 0.24 |
| differentiation | 0.25 |
| depth | 0.24 |
| transformation | 0.25 |
| trust | 0.23 |
| action | 0.26 |
| (mặc định, role khác) | 0.25 |

- Điện thoại (device-frame) phải chiếm phần còn lại (~72–75% chiều cao khung) — đo được trên ảnh thật (`3.png`, `7.png`): phone bắt đầu ở y≈27.6% chiều cao khung.
- KHÔNG có nền CSS tự vẽ (sunburst/halftone đã gỡ) — nền LUÔN từ `background_bank`/bộ nền/`bg_ai`/`bg`/`key_color` (hoặc pastel style Kanji); thiếu nền → engine **FAIL + yêu cầu cung cấp** (§5).
- **Theo MODE (designer-aso):** §1 = luật mặc định **BASIC** — engine dùng `band_h_by_role.default` (≈0.25) ĐỒNG ĐỀU cho mọi frame → device cùng size cả bộ (AC-8); bảng per-role ở trên là tham chiếu legacy (engine không đọc per-role cho basic). **CREATIVE** nới thành advisory: per-frame `band_h` được honor (device size biến thiên có chủ ý).

## §2 Typography — FONT SIZE CỐ ĐỊNH (không auto-scale theo từng ảnh)

Đo trực tiếp band chữ (từ đỉnh dấu/ký tự tới đáy, gồm cả dấu tiếng Việt) trên 4 ảnh thật (`2,3,7,8.png`, khung 1320×2868):

| Ảnh | Headline height/frame_h | Subcaption height/frame_h |
|---|---|---|
| 2.png | 117px = 4.08% | 86px = 3.00% |
| 3.png | 116px = 4.04% | 80px = 2.79% |
| 7.png | 118px = 4.11% | 77px = 2.68% |
| 8.png | 127px = 4.43% | 81px = 2.82% |
| **Trung bình (áp dụng)** | **`headline_size_ratio = 0.042`** | **`sub_size_ratio = 0.028`** |

**Quy tắc bắt buộc:**
- **Theo MODE (designer-aso):** §2 = luật mặc định **BASIC** — font CỐ ĐỊNH đồng nhất cả bộ (KHÔNG auto-scale, KHÔNG `font_scale` per-frame; overflow → chỉ flag + route copywriter, engine KHÔNG co chữ). **CREATIVE** nới thành advisory: `font_scale` per-frame + auto-scale co dự phòng được honor.
- Áp DÙNG CHUNG đúng 1 `headline_size` và 1 `sub_size` (tính từ 2 ratio trên × chiều cao khung) cho **mọi frame trong cùng 1 bộ** — không co giãn theo độ dài chữ riêng từng ảnh. Đây là điểm khác biệt cốt lõi với hành vi auto-scale cũ.
- Không dùng text-stroke (viền chữ đen) — brand thật không viền.
- Chữ luôn có bóng mềm (blur nhẹ), không bóng cứng (hard shadow không blur).
- Nếu 1 headline/subcaption đo được sẽ tràn ở cỡ cố định trên → đây là dấu hiệu **VI PHẠM giới hạn số từ (§3)**, phải rút ngắn chữ (route copywriter), KHÔNG hạ cỡ chữ để né tránh. **BASIC:** engine KHÔNG co chữ (giữ cỡ cố định + flag `caption_overflow`). **CREATIVE:** cho phép co dự phòng khi lệch nhẹ do font-metrics.

## §3 Số từ headline/subcaption (gate bắt buộc)

Đếm trực tiếp trên 7 headline + 7 subcaption thật đang live (bỏ ảnh 1 vì là wordmark "mazii", không phải headline câu):

| # | Headline (số từ) | Subcaption (số từ) |
|---|---|---|
| 2 | Ghi nhớ kanji (3) | Bằng hình ảnh minh hoạ (5) |
| 3 | Tra cứu kanji (3) | Qua viết tay (3) |
| 4 | Mẫu câu đa dạng (4) | Dễ dàng ứng dụng (4) |
| 5 | Học từ vựng (3) | Qua sổ tay cá nhân (5) |
| 6 | Ôn tập từ vựng (4) | Nhanh chóng dễ hiểu (4) |
| 7 | Luyện thi JLPT (3) | Kèm mẹo ghi nhớ (4) |
| 8 | Cộng đồng học tập (4) | Kết nối & chia sẻ kinh nghiệm (6) |

**Chuẩn áp dụng:**
- **Headline: ≤4 từ, LUÔN 1 dòng** (không `\n` thủ công, không được wrap).
- **Subcaption: ≤6 từ, LUÔN 1 dòng.**
- Copywriter tự đếm + tự gate trước khi trả cho designer-aso (xem `copywriter/references/platform-specs.md`). designer-aso GATE-COPY validate lại bằng đếm token thật (không dựa cờ ước lượng kỹ thuật của script).

**⚠️ Lưu ý đã verify thực nghiệm (15/07/2026):** subcaption đúng 6 từ là ngưỡng RỦI RO, không phải an toàn tuyệt đối — ước lượng bề rộng chữ của `frame_compose.py` (hệ số ký tự cố định) có thể đánh giá thấp hơn thực tế với cụm từ nhiều dấu/âm tiết ghép (vd "Hỏi đáp, chia sẻ kinh nghiệm" — 6 từ — bị wrap 2 dòng dù script báo `caption_overflow: false`). Khi subcaption chạm đúng 6 từ: ưu tiên rút xuống ≤5 từ, hoặc bắt buộc render thử + xem ảnh thật trước khi coi là bản cuối (không chỉ tin field `caption_overflow` của script).

## §4 Tương phản nền/chữ (auto-contrast)

- Ngưỡng luminance quyết định màu chữ: `contrast_luminance_threshold = 160` (thang 0–255, công thức `0.299R+0.587G+0.114B`).
- Đo trung bình luminance vùng top band_h của ảnh nền (`bg_ai`): **≥160 → nền sáng → chữ màu `colors.primary`** (brand xanh, giống `references/product-info/aso-screenshot-examples/VI/IOS/2.png`); **<160 → nền tối → chữ trắng** (`colors.paper`), giống `3.png`/`7.png`.
- Bóng chữ (`text-shadow`) nhạt hơn khi chữ tối trên nền sáng (vd `rgba(0,0,0,0.12)`), đậm hơn khi chữ trắng trên nền tối (`rgba(0,0,0,0.30)`).
- Cơ chế: tự động, không cần khai báo `text_theme` thủ công trong manifest trừ khi muốn override.
- **Theo MODE (designer-aso):** ngưỡng **đọc-được (WCAG AA) là INVARIANT — enforced CẢ 2 mode** (giống store hard-spec; Creative đẹp mấy cũng không được ra chữ không đọc được). Chỉ *cơ chế chọn màu* mới theo mode: BASIC = auto-contrast (đo luminance); CREATIVE cho `text_theme`/bespoke per-frame — nhưng vẫn phải đạt ngưỡng đọc-được.

## §5 Bộ nền có sẵn (background bank)

- Vị trí: `references/product-info/aso-backgrounds/01/*.png` (8 nền, đã pull từ Drive 26/06/2026).
- Registry đo sẵn: `references/product-info/aso-backgrounds/01/registry.json` — mỗi nền có `{file, top25_luminance, text_theme_recommended}`.
- Đã đo trong phiên 15/07/2026: `1_1, 3_1, 5_1, 7_1` = tối (top25 luminance ~86-88 → chữ trắng); `2_1, 4_1, 6_1, 8_1` = sáng (top25 luminance ~240-241 → chữ xanh brand).
- designer-aso CHỌN từ bank này (round-robin/theo order). **KHÔNG còn fallback CSS tự vẽ** (halftone/sunburst đã gỡ): bank trống + frame không có `bg_ai`/`bg`/`key_color`/kanji → engine **FAIL + yêu cầu cung cấp nền** (flow "cứng", không bịa nền).

## §6 Callout (zoom chi tiết màn hình thật)

- **Callout = ring highlight trên phần tử UI thật + dim/vignette nhẹ phần còn lại của `screen_rect` + connector mảnh + breakout card ở khe bên.** UI gốc giữ sắc; KHÔNG blur toàn màn hình, KHÔNG dùng chip chữ nổi thay cho vùng thật.
- **DETECT:** producer khai `anchor_text` theo locale (ví dụ `{"vi":"Kết hợp từ","en":"Collocations","ja":"..."}`) để `callout_detect.py` chạy OCR + snap-to-component trên ảnh app gốc. Nếu anchor là từ generic/dễ trùng, producer PHẢI kèm `region_hint = x,y,w,h` để ưu tiên đúng vùng. Fallback chain: anchor miss → dùng `region_hint`; thiếu cả hai → lỗi rõ, không suy đoán.
- **PLACE:** `probe_frame_geometry.py` đo DOM sidecar từ HTML đã render; `callout_compose.py` chỉ dùng sidecar đó để map region theo object-fit `cover` + `top center`. Card đặt cùng phía nguồn (`auto`: nguồn nửa trái → khe trái, nửa phải → khe phải); mép ngoài card neo tại safe-zone 5% của frame, card có thể cắt qua mép bezel. `y_snap` dùng 3 mức `top/mid/bottom`; auto chọn mức gần tâm nguồn nhất và tránh band/ring khi có thể.
- **Gate:** compose emit `checks` gồm safe-zone, band overlap, ring overlap, connector-band, zoom effective và confidence detect. BASIC tối đa 1 callout/frame; CREATIVE có thể nhiều callout nhưng vẫn phải đọc report trước khi final.

Tham số mặc định parse vào `brand.json.screenshot_layout.callout` theo format `key = value`:

| key | value |
|---|---|
| max_width_ratio | `max_width_ratio = 0.38` |
| zoom_default | `zoom_default = 1.35` |
| ring_padding_ratio | `ring_padding_ratio = 0.02` |
| crop_pad_min_ratio | `crop_pad_min_ratio = 0.12` |
| crop_pad_max_ratio | `crop_pad_max_ratio = 0.45` |
| figma_size_tolerance | `figma_size_tolerance = 0.15` |
| dim_opacity | `dim_opacity = 0.35` |
| vignette | `vignette = 1` |
| connector_width_px | `connector_width_px = 3` |
| slot_default | `slot_default = auto` |
| y_snap | `y_snap = auto` |
| max_per_frame_basic | `max_per_frame_basic = 1` |
| min_breakout_ratio | `min_breakout_ratio = 0.08` |
| snap_area_cap | `snap_area_cap = 6` |
| confidence_min | `confidence_min = 0.6` |
| zoom_min_effective | `zoom_min_effective = 1.15` |

## §7 Known quirks (đã verify, KHÔNG phải lỗi)

- Font headline brand (Neulis Cursive ExtraBold) vẽ chữ "r" thường dạng vòng lặp cách điệu (nhìn giống "π" khi zoom cận) — đã đối chiếu và khớp với ảnh screenshot store CHÍNH THỨC đang live (`aso-screenshot-examples/VI/IOS/1.png`, chữ "Tra Cứu"). Đây là đặc điểm cố định của font, không phải lỗi render — không cần re-flag ở các lần chạy sau.

## §8 Auto-fit 1 dòng

- BASIC chạy auto-fit cấp bộ trước khi render: chọn đúng 1 `headline_size_px` và 1 `sub_size_px` cho toàn bộ manifest, sao cho caption trong giới hạn số từ vừa 1 dòng trên store/device đó.
- Phép đo dùng font thật từ `brand.json` (`fonts.headline.file`, `fonts.headline_cjk.file` cho `ja`/`zh-TW`, và `fonts.body.file`), bỏ token `[[accent]]...[[/accent]]`, gộp newline thành space, rồi đo bằng PIL `ImageFont.getlength`.
- Cỡ chữ chỉ được co đến sàn đọc được `min-scale = 0.80` so với ratio gốc. Caption vượt `headline_max_words` / `subcaption_max_words` bị flag cho copywriter và không được dùng để kéo font cả bộ xuống nhỏ.
