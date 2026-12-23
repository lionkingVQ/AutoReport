# Frame Grammar — Bố cục 1 screenshot ASO

> Reference cho **designer-aso** ở bước Build/Composite. PHƯƠNG PHÁP bố cục — KHÔNG chứa data brand (màu/font lấy từ `brand.json`). `frame_compose.py` đổ template theo grammar này.

---

## Z-order (dưới → trên), gói trong 1 file HTML

```
z0  NỀN          background của .frame: màu/gradient brand evergreen (xanh #1371E2 + pastel — store ASO là EVERGREEN, KHÔNG theo campaign) + sunburst SVG nhẹ. ← MẶC ĐỊNH.
                 (CPP / custom store listing theo campaign → đổi sang key color của campaign đó.)
                 (Tùy chọn Mode 2: nền nghệ thuật AI gen làm background-image, đã chừa vùng.)
                 (BỘ NỀN theo set: brand.json `background_sets` — chọn 1 bộ theo audience → mỗi frame lấy nền thứ order trong bộ (frames[order-1].file làm background-image cover + text_theme kèm sẵn). Xem SKILL.md §Đọc từ project.)
                 (Opt-in legacy: bộ nền PNG đơn ở products/<MÃ>/product-info/aso-backgrounds/01/ — CHỈ khi user yêu cầu rõ "dùng background mặc định"; KHÔNG tự áp.)
z1  APP-ZONE     .device-frame bọc .app-image (ảnh UI app thật, object-fit: cover).
                 device_style: phone|tablet|none = bezel SVG/CSS (mặc định, không cần asset);
                 device_style=realistic = KHUNG iPHONE THẬT (bezel Apple official, PNG trong suốt vùng màn hình)
                   — asset ở products/<MÃ>/product-info/device-frames/{store}_{device}/ (frame.png gitignored + tự tải qua setup, meta.json = screen bbox). Thiếu asset → tự fallback về bezel CSS (không vỡ).
                   CHỈ thẳng trực diện: Apple guideline yêu cầu dùng bezel AS-IS, KHÔNG nghiêng/3D → không tilt khung Apple.
z2  SCRIM        (chỉ Layout B overlay) lớp gradient tối/blur sau caption để contrast.
z3  CAPTION BAND .headline (font tiêu đề brand) + .subcaption (font body / CJK) + viền 2 lớp.
z4  DECOR        (tùy chọn) badge rating ★, tag số, mũi tên — CSS/SVG phẳng.
z5  CALLOUT      (tùy chọn, OPT-IN — chỉ frame khai `callout` trong manifest, ghép SAU render bằng callout_compose.py, KHÔNG phải lớp HTML)
                 breakout card zoom chi tiết UI thật ở KHE BÊN cùng phía phần tử (mép ngoài neo biên safe-zone, card cắt qua mép bezel)
                 + ring highlight bo quanh phần tử nguồn + connector mảnh màu accent + dim/vignette nhẹ trong màn (UI giữ SẮC, KHÔNG blur toàn màn).
                 Định vị phần tử = DETECT (anchor_text per-locale, OCR); geometry = probe từ HTML đã render (không công thức suy diễn).
                 Kỷ luật: y hít 3 mức (top/mid/bottom), BASIC ≤1 callout/frame + khe khoá chung cả bộ (`callout_slot`), card không đè band/ring,
                 vẫn tôn trọng safe-zone ≥5%. Chi tiết tham số: aso-screenshot-guideline.md §6 (đọc qua brand.json screenshot_layout.callout).
```

HTML-only (mặc định ASO): z0 dựng bằng CSS gradient + sunburst SVG, không cần AI.

---

## 3 vùng & tỉ lệ

```
┌─────────────────────────┐  ← .frame (W×H = px store slot)
│   CAPTION BAND (z3)      │  band-h ≈ 23–26% (đọc từ brand.json `screenshot_layout.band_h_by_role`, xem `products/<MÃ>/product-info/aso-screenshot-guideline.md` §1 — đo từ ảnh store thật, điện thoại chiếm phần còn lại ~72-75%), band-pos = top|bottom
│   headline + subcaption  │
├─────────────────────────┤
│                         │
│   APP-ZONE (z1)         │  app-zone-h ≈ 72–75% (= 1 − band-h − safe)
│   device-frame + UI     │
│                         │
└─────────────────────────┘
   safe-zone ≥ 5% mỗi mép (caption + device không chạm mép)
```

- **band-pos theo vai trò:** Hook/Trust → band TOP (đập vào mắt trước). Action/CTA → band BOTTOM. Mặc định TOP.
- **Layout options** (kế thừa screenshot-storytelling.md) — **theo MODE:** BASIC dùng **1 layout đồng đều cả bộ** (mặc định A); per-frame layout khác nhau chỉ ở CREATIVE (advisory):
  - **A — Band ~23-26% + App ~72-75%** (mặc định): caption dẫn dắt, UI minh hoạ.
  - **B — Full-bleed UI + caption overlay**: khi UI đẹp; bắt buộc scrim (z2) cho contrast.
  - **C — Split before/after**: transformation.
  - **D — Device-in-lifestyle**: hero shot (frame 1) / lifestyle (frame cuối). (Biến thể trình bày của band/overlay — không phải enum `layout` riêng.)

> **Ví dụ tỉ lệ đã áp dụng (reference, KHÔNG fix cứng):** `products/<MÃ>/product-info/aso-screenshot-examples/` — bộ store thật (5 locale × IOS/AND) cho thấy band caption ~20–25% + app-zone ~70% + popup chip & card breakout tràn mép device. Đối chiếu khi cần; KHÔNG ghi đè mặc định Layout A.

---

## Safe-zone & thumbnail readability (cứng)

- Chừa **≥5% mỗi mép** (Apple bo góc, Play crop preview). Caption + device-frame không chạm mép.
- **3 frame đầu iOS = CTR**, hiện ở ~40% size → headline phải đọc được khi thu nhỏ:
  - `headline font-size = headline_size_ratio × chiều cao frame` (mặc định 4.2%, đọc từ brand.json `screenshot_layout` — xem `aso-screenshot-guideline.md` §2), **LUÔN 1 dòng**.
  - **1 focal point** mỗi frame; **headline ≤4 từ, subcaption ≤6 từ** (đo từ ảnh store thật — §3 cùng file).
  - Contrast text/nền ≥ WCAG AA (đảm bảo bằng auto-contrast, xem §4).
- **Font size CỐ ĐỊNH, KHÔNG auto-scale theo từng ảnh (`frame_compose.py`) — luật BASIC:** mọi frame trong 1 bộ dùng ĐÚNG 1 `headline_size`/`sub_size` (từ brand.json). Nếu caption vượt ngưỡng số từ → `frame_compose.py` trả `flags.word_count.exceeded=true`, **KHÔNG tự co chữ** — route producer/copywriter rút ngắn (basic KHÔNG co dự phòng). **CREATIVE:** `font_scale` per-frame + co dự phòng được honor (AC-10 advisory). Safe-zone + thumbnail-readable + ngưỡng WCAG = cứng CẢ 2 mode.

---

## Contract template ↔ frame_compose (CSS vars + placeholder)

`frame.html.tmpl` tham số hóa hoàn toàn — `frame_compose.py` điền các biến dưới (giá trị brand lấy từ `brand.json`, giá trị bố cục từ manifest entry):

| CSS var / placeholder | Nguồn | Vai trò |
|-----------------------|-------|---------|
| `--frame-w`, `--frame-h` | store-spec (theo device) | px khung = px ảnh |
| `--bg`, `--accent`, `--ink`, `--paper` | brand.json (palette evergreen; CPP campaign → key color campaign) | màu nền/accent/chữ |
| `--band-pos` (top\|bottom), `--band-h` | manifest (vai trò frame) | vị trí + cao caption band |
| `--app-zone-h` | = 1 − band-h − safe | cao vùng app |
| `--headline-size`, `--sub-size` | frame_compose (cố định từ `screenshot_layout.headline_size_ratio`/`sub_size_ratio`, đồng nhất cả bộ) | cỡ chữ |
| `--headline-font`, `--sub-font` | brand.json (CJK → font phủ glyph Nhật) | family |
| `--device-style` (phone\|tablet\|none) | manifest device | kiểu bezel |
| `{{FONT_FACE_BLOCK}}` | brand.json fonts | `@font-face` (file:/// tuyệt đối, encode `%5Bwght%5D`) |
| `{{BG_LAYER}}` | evergreen brand / Mode 2 nền AI / nền PNG opt-in | CSS gradient+sunburst evergreen (**mặc định**); hoặc `background-image` nền AI (Mode 2); hoặc PNG từ `products/<MÃ>/product-info/aso-backgrounds/` — **chỉ khi user yêu cầu** |
| `{{HEADLINE}}`, `{{SUBCAPTION}}` | manifest caption (đã GATE-COPY) | nội dung chữ |
| `{{APP_IMAGE_URI}}` | intake UI (resolve) / placeholder | `file:///` ảnh UI |
| `{{DECOR}}` | manifest (tùy chọn) | badge/tag SVG |

> Template **không chứa** số hex / tên app / tên font cứng — tất cả qua var/placeholder. Đây là điểm giữ product-agnostic ở tầng render.

---

## Font (đọc brand.json — quy tắc quan trọng)

- **Tiêu đề chính = font chủ đạo brand** (kể cả tiếng Việt có dấu). Nhúng `@font-face` đường dẫn local tuyệt đối `file:///D:/...`; variable font có `[wght]` → encode `%5Bwght%5D`.
- **Locale CJK (ja, zh-TW):** headline đổi sang font phủ glyph Nhật (brand.json `fonts.headline_cjk`) — đây là case "font chủ đạo thực sự thiếu glyph" hợp lệ. Verify bằng render thử (GATE-COPY bắt chữ vuông tofu).
- Chờ `document.fonts` loaded mới screenshot (render_html.py đã làm).

## Đa khổ / đa locale
- 1 template, đổi `--frame-w/h` + CSS vars → ra mọi khổ store (store-spec.md).
- Đa locale: dựng nền 1 lần, đổi lớp chữ + font theo locale (không dựng lại nền). Ngưỡng giãn chữ: `caption-localization.md`.
