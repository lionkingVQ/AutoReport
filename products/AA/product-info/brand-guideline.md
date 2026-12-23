# Bộ nhận diện thương hiệu

> **Sản phẩm:** Artasy
> **Trạng thái:** 🟡 ĐIỀN TỪ FIGMA — chờ team Design rà lại các mục ghi "chưa đọc được"
> **Cập nhật:** 17/10/2026  | **Nguồn:** Figma `[App Design] 04. Liquid Glass 3.0` (`gkeJ9XIqtVCRo6io2FxehV`, trang Color Peek `1065:4073`) + `01. Design System` (`GRJX0y0I6vfrtdB5uGjv4X`, trang Icon `7508:61`) — đọc bằng Figma MCP
> **Loại:** Product Info | Bản do team Design phát hành. Mâu thuẫn với tri thức trong `knowledge-base/` thì **file này đúng**.
> Chi tiết + token máy đọc: [`brand-pack-extracted/brand-pack.extracted.md`](brand-pack-extracted/brand-pack.extracted.md) · [`brand-tokens.figma.json`](brand-pack-extracted/brand-tokens.figma.json)

---

## Màu

| Vai trò | Mã màu | Dùng ở đâu |
|---|---|---|
| Chính (`Color/Primary`) | `#AE61E5` (chữ trên nền chính `#FFFFFF`) | điểm nhấn thương hiệu, từ khoá tô tím trong tiêu đề |
| Phụ (`Color BRUSH`) | `#A273E5` | màu cọ mặc định |
| Nền màn tô (`Background/Coloring Free Mode`) | `#F2EFF3` | nền app, có lưới chấm `#E3DFE6` |
| Chữ chính (`Content/primary`, `Dark`) | `#3E3B47` | tiêu đề, nút tối ("Try It Out!") |
| Chữ phụ | `#65636D` · `#8E8C99` · `#D0CDD7` | mô tả, nhãn mờ |
| Nhấn (`Color Wheel` — mảnh chọn sẵn) | `#F084A4` | mảnh hồng mặc định của bánh xe màu; Figma chưa khai token Accent riêng (`Color/Primary/Primary Container` … có nhưng chưa lấy giá trị) |
| Đỏ khoá (`Wheel/maroon`) | `#914D4E` | màu khoá "red" cho creative, lấy từ bánh xe màu (không phải token đặt tên) |
| Xanh lá khoá (`Wheel/green`) | `#9EC582` | màu khoá "green" cho creative, lấy từ bánh xe màu (không phải token đặt tên) |

Bánh xe màu mặc định của app (9 mảnh): `#B88D6D · #9EC582 · #F3A8AD · #FFE5E4 · #F084A4 · #667057 · #F59F84 · #914D4E · #C0B2E3`.

> Đã khai vào [`brand-tokens.json`](brand-tokens.json) ngày 17/10/2026 (theo yêu cầu Leader): `color_aliases` trỏ vào các dòng trên (khớp theo tên biến Figma trong ngoặc) + `background_palette`. Giữ nguyên tên biến Figma trong cột 1 — đổi tên là bộ giải màu của engine ảnh store (`designer-aso`) không tìm ra màu. Token đầy đủ: [`brand-pack-extracted/brand-tokens.figma.json`](brand-pack-extracted/brand-tokens.figma.json).

## Phông chữ

| Vai trò | Phông | File |
|---|---|---|
| Tiêu đề (`Font/family/Headline`) | **Petrona** Bold 700 (heading 4 = 24 px) | `brand-assets/fonts/petrona/Petrona[wght].ttf` (OFL; subset nhúng playable ở `playable-ads/applovin/_src/fonts/`) |
| Nội dung (`Font/family/Body`) | **Manrope** Medium 500 / SemiBold 600 / Bold 700 | `brand-assets/fonts/manrope/Manrope[wght].ttf` (OFL) |

## Logo & linh vật

Trang `Brand Logo` trong Design System có Brand Logo 01 / 02 (cỡ 16–64 px, node `10176:12535`, `10802:1596`) — chưa tải về. Icon app: [`brand-pack-extracted/icon-256.jpg`](brand-pack-extracted/icon-256.jpg) (từ store). Linh vật: chưa có.

## Giao diện (Liquid Glass 3.0)

Nút kính 36 px (radius 1000, nền trắng 65%, bóng `0 8 40 rgba(0,0,0,.12)`, Frost 7 / Refraction 100 / Depth 16 / Light Angle −45°); lề mobile 16; radius 6/12/16/24/28/1000; icon `Artasy/*` 24 px nét 1,5.

## Điều cấm

- Ngôn ngữ y khoa/trị liệu ("chữa lành", "điều trị"), nhấn mạnh kỹ năng/thành tích, tôn giáo, LGBTQ+, hôn nhân, người dưới 18 tuổi, nêu tên đối thủ — xem [`knowledge-base/brand/brand-voice.md`](../knowledge-base/brand/brand-voice.md).
- Các điều cấm riêng về logo (tỉ lệ, nền, tương phản): chưa có tài liệu từ Design.
