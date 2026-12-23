# Screenshot Storytelling — Vai trò từng frame trong 1 bộ ASO

> Reference cho **designer-aso** khi dựng manifest — quyết vai trò (`role`) mỗi frame kể chuyện gì, band-pos mặc định, và layout nào (A/B/C/D, xem `frame-grammar.md`) hợp với vai trò đó. PRODUCT-AGNOSTIC — không chứa data brand.
>
> **Theo MODE:** role → band-pos/layout **gợi ý** áp cả 2 mode; thumbnail-readable 3 ảnh đầu iOS = cứng cả 2 mode. Ở **BASIC**, kích thước device/font/band đồng đều cả bộ (per-frame divergence bị bỏ qua); per-frame band_pos/layout khác gợi ý chỉ tự do ở **CREATIVE**.

---

## Nguyên tắc kể chuyện qua 1 bộ screenshot

Một bộ ASO (thường 4-10 ảnh) không phải tập hợp ảnh rời — nó là 1 hành trình thuyết phục: **bắt mắt → làm rõ giá trị lõi → khác biệt hoá → đào sâu → cho thấy chuyển hoá → tạo tin cậy → thúc đẩy hành động**. 3 ảnh đầu (iOS) hiện trong kết quả tìm kiếm → phải tự đứng vững (thumbnail-readable), không phụ thuộc ảnh trước/sau.

## 7 role (khớp enum `manifest.schema.json`)

| role | Kể gì | band-pos mặc định | Layout gợi ý (frame-grammar.md) | Ghi chú |
|---|---|---|---|---|
| `hook` | Giá trị lõi/lời hứa lớn nhất của sản phẩm — câu đầu tiên user đọc | top | A (band top + app dưới) | Luôn là frame 1. Headline benefit trực tiếp, không feature label |
| `clarity` | Làm rõ 1 tính năng cốt lõi hoạt động thế nào | top | A | Dùng khi cần giải thích thêm ngay sau hook |
| `differentiation` | Điểm khác biệt so với đối thủ/cách làm cũ | top | A hoặc B (nếu UI đẹp, cần full-bleed) | Câu hỏi/tương phản ("Chưa biết X? Làm Y") hiệu quả ở role này. **Ưu tiên #1 khi AUTO-SELECT callout** (zoom đúng phần tử tạo khác biệt) |
| `depth` | Chiều sâu nội dung/tính năng (số lượng, độ phong phú) | top | A | **Ưu tiên #2 khi AUTO-SELECT callout** (breakout zoom nhấn 1 chi tiết cụ thể — SKILL.md §Callout, `aso-screenshot-guideline.md` §6) |
| `transformation` | Trước/sau, hành trình thay đổi của user | top | C (split before/after) | Cần 2 UI state hoặc 2 ảnh minh hoạ |
| `trust` | Bằng chứng xã hội — cộng đồng, số liệu, review thật | top | A | Tránh bịa số liệu chưa verify (brand-safety) |
| `action` | Thúc đẩy hành động cuối (CTA, ưu đãi) | **bottom** | D (device-in-lifestyle) hoặc A đảo | Duy nhất role dùng band bottom mặc định |

## Layout A/B/C/D (chi tiết kỹ thuật ở `frame-grammar.md` §3 vùng & tỉ lệ)

- **A — Band + App tách** (mặc định mọi role trừ khi ghi chú khác): caption dẫn dắt phía trên, UI minh hoạ phía dưới, ranh giới rõ.
- **B — Full-bleed UI + caption overlay**: dùng khi bản thân UI đã đẹp/nổi bật, cần scrim (lớp tối mờ) sau caption để giữ tương phản.
- **C — Split before/after**: 2 nửa khung, dùng cho role `transformation`.
- **D — Device-in-lifestyle**: hero shot hoặc bối cảnh đời thường, thường dùng cho frame đầu (hook) hoặc frame cuối (action/CTA).

## Thứ tự đề xuất 1 bộ 4 frame (rút gọn từ 7 role)

Khi chỉ cần 4 ảnh (phổ biến cho custom store listing hoặc test nhanh): `hook → differentiation → depth → trust` là tổ hợp tối thiểu bao phủ đủ: giá trị lõi, khác biệt, chiều sâu, tin cậy — không cần `action` nếu không có ưu đãi cụ thể để CTA.

## Liên kết

- Kích thước/format per store+device: `store-spec.md`.
- CSS vars + contract render: `frame-grammar.md`.
- Số từ/font-size/contrast/callout cụ thể của brand: `products/<MÃ>/product-info/aso-screenshot-guideline.md` (đọc qua `brand.json.screenshot_layout`).
