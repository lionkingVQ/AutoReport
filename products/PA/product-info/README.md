# Panji (PA) — Thông tin sản phẩm

> **Loại:** Product Info | **Cập nhật:** 27/08/2026
> **Yêu cầu bởi:** Leader MKT - Lương Thân
> Thư mục này là **nền tảng**: bản do Marketing/Design phát hành, ít đổi. Mâu thuẫn với `knowledge-base/` thì **thư mục này đúng**.

---

## Có gì trong đây

| File / thư mục | Ai đọc | Nội dung |
|---|---|---|
| [`brand-guideline.md`](brand-guideline.md) | người + engine dựng ảnh + `brand-auditor` | màu, phông, tên gọi, điều cấm. Engine bóc mã màu và tên app từ đây |
| [`brand-tokens.json`](brand-tokens.json) | engine dựng ảnh | bản máy đọc, **trộn đè** lên bản bóc từ guideline. Lệch nhau thì file này thắng |
| [`ai-image-gen-reference-spec.md`](ai-image-gen-reference-spec.md) | `designer`, `art-director` | mô hình ba lớp, bảng màu, khuôn câu lệnh dựng nền |
| [`aso-screenshot-guideline.md`](aso-screenshot-guideline.md) | engine dựng ảnh cửa hàng | số liệu bố cục, cỡ chữ, giới hạn chữ, ngưỡng tương phản |
| [`aso-flow/`](aso-flow/) | người + bộ dựng | **bộ khung ảnh cửa hàng của Panji** — bố cục riêng + file chữ + một lệnh dựng. Đổi nội dung ảnh thì vào đây |
| [`app-ui/`](app-ui/) | bộ dựng ảnh cửa hàng | ảnh giao diện app thật, theo quy ước `<NN>-<tên-màn>.png` — xem [README](app-ui/README.md) |
| [`aso-backgrounds/`](aso-backgrounds/) | bộ dựng ảnh cửa hàng | hai bộ nền 8 ảnh (sáng + tối) + công thức sinh lại |
| [`aso-screenshot-examples/`](aso-screenshot-examples/) | người | 5 khung ảnh cửa hàng mẫu — nguồn của mọi số đo bố cục |
| [`brand-assets/fonts/`](brand-assets/fonts/) | engine dựng ảnh | Mulish + Noto Sans JP + Noto Sans TC, kèm giấy phép |
| `brand-assets/logo/` · `brand-assets/mascot/` | `designer` | **trống có chủ ý** — đọc README trong từng thư mục trước khi tìm asset ở nơi khác |
| [`creative-refs/`](creative-refs/) | `art-director` | trống — chưa có creative nào làm mốc |
| `device-frames/` | engine dựng ảnh | khung máy Apple chính thức (ảnh khung bị gitignore theo giấy phép Apple, `meta.json` thì commit) |

---

## Chưa có, và hệ quả

| Thiếu | Hệ quả |
|---|---|
| Logo | không dựng được wordmark; `designer` phải chừa chỗ |
| Linh vật | **cố ý không có** — không phải thiếu |
| Ảnh mẫu sáng tạo | `art-director` chấm không có mốc đối chiếu |
| Mục tiêu KPI | chưa tồn tại mục tiêu doanh thu nào cho Panji |
| Phông gốc của app | phông đang dùng là phông chọn bằng phép đo, không phải phông app khai |

---

## Kiểm lại bộ nhận diện

```bash
PROJECT_CODE=PA python scripts/aso-screenshot/resolve_brand_pack.py --out <đường-dẫn-tạm>/brand.json
```

Đạt = thoát 0 và `warnings` rỗng. Mở file ra phải thấy đúng màu, đúng phông, và có phần `screenshot_layout`.
