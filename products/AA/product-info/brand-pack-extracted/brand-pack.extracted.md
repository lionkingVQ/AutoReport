# Brand pack Artasy — Figma (mới nhất) + số đo trang store

> **Cập nhật:** 17/10/2026 · **Nguồn ưu tiên:** 2 file Figma do team Design cung cấp (đọc bằng Figma MCP) — mâu thuẫn với số đo từ ảnh store thì **Figma đúng**, vì store đang hiển thị bản cũ.
> - **Design native (Glass):** `[App Design] 04. Liquid Glass 3.0` → trang `❖ Color Peek` (node `1065:4073`, file `gkeJ9XIqtVCRo6io2FxehV`)
> - **Design System:** `01. Design System` → trang `Artasy's Icon` (node `7508:61`, file `GRJX0y0I6vfrtdB5uGjv4X`)
> Token đầy đủ dạng máy đọc: [`brand-tokens.figma.json`](brand-tokens.figma.json). Số đo ảnh store: [`brand-tokens.extracted.json`](brand-tokens.extracted.json) (`extract_from_store.py`).
> Dùng cho playable AppLovin ([`../playable-ads/applovin/`](../playable-ads/applovin/)). Bản chính thức dạng văn: [`../brand-guideline.md`](../brand-guideline.md).

---

## 1. Màu (Figma)

| Vai trò | Hex | Biến Figma |
|---|---|---|
| **Chính** | `#AE61E5` (chữ trên nền chính `#FFFFFF`) | `Color/Primary` · `Color/Primary/On Primary` |
| Màu cọ | `#A273E5` | `Color BRUSH` |
| **Nền màn tô** | `#F2EFF3` | `Background/Coloring Free Mode` = `Surface/container` |
| Bề mặt trắng | `#FFFFFF` | `Surface/lowest` · `Background/primary` |
| Viền | `#EAE7EC` · `#F2EFF3` | `Border/tertiary` · `Border/quaternary` |
| **Chữ chính** | `#3E3B47` | `Content/primary` (= `Dark`) |
| Chữ hành động phụ | `#65636D` | `Action Secondary` |
| Chữ phụ | `#8E8C99` | `Content/secondary` |
| Chữ mờ / lưới chấm | `#D0CDD7` · `#E3DFE6` | `Content/tertiary` · `Content/quaternary` |
| Lớp phủ tối | `#211F264D` (30%) · `#211F2640` (25%) | `State Layers/Surface Container/Dark/Opacity-30` · `25%` |
| Nhãn hệ thống | `#000000` · `#BFBFBF` | `Labels/Primary` · `Labels - Vibrant - Controls/Tertiary` |

**Bánh xe màu (9 mảnh, trái → phải; mỗi mảnh 20°, bán kính 96→160 px):**
`#B88D6D` · `#9EC582` · `#F3A8AD` · `#FFE5E4` · **`#F084A4`** (mặc định đang chọn, ở giữa) · `#667057` · `#F59F84` · `#914D4E` · `#C0B2E3`.
Thanh sắc độ (cung tròn): trắng → màu gốc (≈49%) → rất đậm (`#14091B` với hồng).

> ⚠️ **Khác bản store:** bảng "Basic" 10 chấm (`#9BF0CE … #FE00C1`) và tím icon `#9F46D8` đo từ ảnh store là **UI cũ**. UI mới (Liquid Glass) dùng bánh xe 9 mảnh ở trên và tím chính `#AE61E5`.

## 2. Chữ (Figma)

| Vai trò | Phông | Kiểu |
|---|---|---|
| **Tiêu đề** (`Font/family/Headline`) | **Petrona** | Bold 700 — `heading 4/bold-mobile` = 24 px, line-height 100% |
| **Thân / nút / nhãn** (`Font/family/Body`) | **Manrope** | Medium 500 · SemiBold 600 · Bold 700 |
| Cỡ chữ | xs 10 · sm 12 · md 14 · lg 16 · xl 18 · 3xl 24 (+ body-xlg 22) | |

Kiểu chữ dùng thật: `body-xxs/medium` 10 · `body-xs/medium` 12 · `body-sm/medium` 14 · `action-sm/semibold` 13 · `action-md/semibold` 16 · `action-lg/semibold` 18 · `body-xlg/bold` 22.
Các biến `Title / Label / Caption / Display` có khai trong Design System nhưng chưa đọc được giá trị.

✅ **Đã xác nhận bằng Figma** (bản nháp trước chỉ *suy luận* "serif kiểu Baskerville" từ ảnh store): tiêu đề = **Petrona**, thân = **Manrope**. Cả hai là phông mã nguồn mở (OFL); playable nhúng bản subset qua `_src/make_fonts.py`.

## 3. Liquid Glass (Figma)

| Biến | Giá trị |
|---|---|
| Frost – Regular | 7 |
| Refraction | 100 |
| Splay – Regular | 6 |
| Depth – Regular | 16 |
| Light Angle | −45° |
| Dispersion | 0 |

**Nút kính "Button - Liquid Glass - Symbol"** (`4:764`): 36×36, radius 1000; nền = trắng 65% + `#DDD` (color-burn) + `#F7F7F7` (darken); bóng `0 8 40 rgba(0,0,0,.12)`; thêm lớp "Glass Effect" (khúc xạ — CSS chỉ xấp xỉ được bằng `backdrop-filter: blur(7px)`). Style viền: `stroke glass`, `StrokeGlass-Darkmode`.
Bóng thẻ: `lg` = `0 3 6 −2 #14151A0D, 0 10 16 −3 #14151A14`; `xs` = `0 1 2 #14151A0D + trong 0 −1 1 #0000001A`. Mờ nền: 60 (Dark-Large), nút Expand 12.

## 4. Khoảng cách · bo góc

Spacing 0 · 2 · 4 · 8 · 12 · 16 · 20 · 24 · 32 · 40. Radius 0 · 6 · 12 · 16 · 24 · 28 · 1000. Nét icon 1,5. Lề màn mobile 16.

## 5. Màn "Color Free Mode" (đã dựng thành playable)

Mobile 390×844 (tablet 768×1020 · 1024×768): nền `#F2EFF3` có **lưới chấm** · header 44 px với nút kính (trái: Back, Music · phải: **Color Peek**, Settings, Done) · tranh nền trắng · thanh bên **Control Dot** + nhãn `COLOR HISTORY` · pill Undo/Redo (`rgba(255,255,255,.41)`, radius 26) · nút Expand · **Tool bar**: bánh xe màu 320×172 + cung sắc độ + công cụ cọ 54 px.
**Color Peek** (tính năng mới): thẻ tham chiếu nổi + chọn màu từ tham chiếu. Giọng copy trong Figma: "Meet Color Peek! — Keep inspiration within reach", ba ý *Keep It Floating · Pick Any Colors · Inspire & Create*, nút "Try It Out!" (viên thuốc tối `#3E3B47`).

## 6. Icon · logo

Design System có ≈160 icon 24 px tên `Artasy/*` (Brush, Palette, Color-picker, Undo/Redo…) và trang `Brand Logo` (Brand Logo 01 / 02, cỡ 16–64 px, node `10176:12535` · `10802:1596`) — **chưa tải logo SVG**. Icon app = ảnh store ([`icon-256.jpg`](icon-256.jpg)).

## 7. Điều cần Leader chốt

- Store hiện dùng "Therapy in Colors", "Healing in a creative way"; [`brand-voice.md`](../../knowledge-base/brand/brand-voice.md) v1 **cấm** ngôn ngữ trị liệu. Playable bám brand voice.
- Màu tím: Figma `#AE61E5` / `#A273E5` khác tím icon đo từ store (`#9F46D8`) — icon app chưa đổi theo Figma?

---

## Phụ lục — số đo từ ảnh store (UI cũ, 15/10/2026)

Nguồn: App Store US "Artasy - Cozy Coloring Book" v2.1.7 (iTunes lookup). Đo trên điểm ảnh — chỉ dùng khi cần bám đúng ảnh store hiện hành.

| Thứ | Giá trị |
|---|---|
| Nền ảnh store, 6 mốc dọc | `#e1ccf6` · `#dcc2f4` · `#cca7f3` · `#bd8cf0` · `#b67ef0` · `#aa66ee` |
| Chữ tiêu đề ảnh store | `#242524` (nền sáng) · `#fcfcfc` (nền đậm) |
| Tím icon | `#9f46d8` · `#9c32d8` · `#b35edf` · `#a97ae5` · `#935ce0` · `#d7bff2` |
| Bảng "Basic" | `#9bf0ce #95e7b0 #8b9cff #8ad3e5 #2773fd #ff8686 #9c49d7 #f3b243 #e01c42 #fe00c1` |
| Bảng "Phoenix Dawn" | `#822817 #ed2b0a #ee5909 #ffa116 #ffd71c #b41332 #b44d0f #f01d7a #f12551 #a62083` |
| Trung tính UI cũ | thẻ `#ffffff` · canvas `#f2eff3` · pill `#f3f0f4` / chữ `#918f9b` |
| Số liệu store lúc đo | 4,68★ / 370 lượt (US), miễn phí |
