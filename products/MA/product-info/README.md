# `references/product-info/` — Sự thật nền tảng về sản phẩm

> **Cập nhật:** 03/08/2026 | **Loại:** Product Info
> Đây là **một trong bốn vùng** chứa thông tin riêng của sản phẩm (ba vùng còn lại: `config/`, `knowledge-base/`, `Raw Data/`). Chứa thứ **ít thay đổi**: brand, tính năng, KPI năm, asset thiết kế.
> Thêm sản phẩm khác vào danh mục: [`docs/add-new-product.md`](../../../docs/add-new-product.md) — bước 5 (brand & thông tin sản phẩm).

---

## 0. Khác gì `knowledge-base/`

| | `references/product-info/` | `knowledge-base/` |
|---|---|---|
| Bản chất | **Sự thật nền tảng** do leadership/Design phát hành | **Hiểu biết** rút ra từ phân tích |
| Nhịp thay đổi | Hiếm — khi rebrand, đổi KPI năm, đổi gói | Liên tục, mỗi phiên |
| Mâu thuẫn thì ai đúng | **File ở đây đúng** | Sửa lại KB |

---

## 1. File văn bản

| File | Chứa gì | Đổi khi |
|---|---|---|
| `brand-guideline.md` | Giọng thương hiệu, tông, nhận diện, quy tắc thông điệp, linh vật | Rebrand |
| `brand-tokens.json` | **Bản máy đọc của brand** — alias màu, mẫu tìm font, locale CJK, gói nhận dạng chữ theo locale, chữ chìm nền, bảng màu nền, mô tả bộ nền | Đổi brand hoặc thêm ngôn ngữ |
| `product-features.md` | Danh sách tính năng hiện tại (miễn phí vs trả phí) | Cần bản chụp mới |
| `product-docs-sources.md` | **Đường vào tài liệu gốc** (SRS/BRS/API) do Product cập nhật liên tục. Chỉ lưu lối đi, **không chép nội dung** | Đổi nơi lưu tài liệu |
| `dynamic-link-guide-dev.md` | Hướng dẫn của Dev về công cụ tạo dynamic link + dashboard thống kê: từng trường trong form, cạm bẫy đo lường (slug vĩnh viễn, iOS không đo được lượt cài, giờ UTC, attribution lifetime). Quy ước đặt tên của MKT: [`knowledge-base/product/dynamic-link-naming.md`](../../knowledge-base/product/dynamic-link-naming.md) | Dev đổi công cụ |
| `kpi-targets-<năm>.md` | Mục tiêu năm theo thị trường × tháng | Mỗi năm một file mới |
| `aso-screenshot-guideline.md` | Spec bố cục ảnh store (cỡ chữ, an toàn lề, tỉ lệ) | Đổi bộ ảnh chuẩn |
| `aso-screenshot-layout-by-store.json` · `aso-design-styles.json` · `figma-ui-metrics.json` | Tham số bố cục máy đọc | Đổi mẫu thiết kế |
| `ai-image-gen-reference-spec.md` | Cách viết prompt sinh ảnh + mô hình màu 3 lớp | Đổi cách làm creative |
| `creative-types.md` | Các loại creative + đặc điểm từng loại | Thêm loại mới |

> **`brand-tokens.json` là file quan trọng nhất khi nhân bản.** Engine ảnh đọc nó thay vì đoán. Không khai `background_watermark_glyphs` → **tắt** chữ chìm, không mượn bộ của sản phẩm cũ. Không tìm thấy font khai trong `font_lookup` → **báo**, không lặng lẽ đổi font.

---

## 2. Thư mục asset

| Thư mục | Dùng bởi | Ghi chú |
|---|---|---|
| `brand-assets/fonts/` | Mọi engine dựng ảnh | File font thật; tên khai trong `brand-tokens.json` |
| `brand-assets/mascot/` · `brand-assets/logo/` | `designer` | Ảnh nền trong suốt |
| `creative-refs/` | `designer` | Ảnh tham chiếu **tổ chức theo campaign** (mỗi thư mục = 1 campaign = 1 màu chủ đạo). Đính 2–4 ref **cùng campaign** khi sinh nền. Xem `creative-refs/_README.md` |
| `aso-backgrounds/` | `designer-aso` | Bộ nền ảnh store **đang dùng**. **Chỉ áp khi được yêu cầu rõ** — mặc định engine dựng nền bằng CSS |
| `aso-screenshot-examples/` | `designer-aso` | Ảnh store hoàn chỉnh đã áp dụng — **tham khảo tỉ lệ, không fix cứng** |
| `app-ui/` · `app-screens/` | `designer-aso` | Ảnh chụp màn hình app thật để ghép vào khung máy |
| `device-frames/` | `designer-aso` | Khung viền thiết bị + bảng chọn màu khung |
| `aso-screenshots-live-asc/` · `aso-screenshots-live-play/` | `designer-aso` | Bản chụp listing đang live trên store |
| `aso-design-layers/` · `aso-design-styles/` | `designer-aso` | Lớp thiết kế + preset phong cách |
| `aso-screenshot-design-history/` | `designer-aso` | Lịch sử các đợt làm screenshot store Mazii 07/2025 → 04/2026 (mỗi thư mục = một đợt `YYYYMMDD …` hoặc một bộ `Mazii_SS_…`; kèm file nguồn `.ai`, font, ảnh xuất). Chỉ để tra lại / lấy nguồn thiết kế — **không phải ảnh đang live** (live nằm ở `Finalized/aso/`) |

---

## 3. Không lưu ở đây

| Thứ | Lưu ở đâu | Vì sao |
|---|---|---|
| Giá + cơ cấu gói | `knowledge-base/product/packages-pricing.md` | Đổi thường xuyên do thử nghiệm |
| Cập nhật sản phẩm mới | `knowledge-base/product/` | Cần theo dõi theo thời gian |
| Định vị thị trường | `knowledge-base/strategy/positioning-*.md` | Là kết quả phân tích, không phải sự thật cố định |
| Định danh app, thị trường | `config/projects.json`, `config/markets.json` | Máy đọc, không phải người đọc |

---

## 4. Nhân bản sang sản phẩm khác

**Thay toàn bộ thư mục này.** Thứ tự:

1. `brand-guideline.md` — dán guideline của brand mới.
2. `brand-tokens.json` — khai lại alias màu, mẫu tìm font, locale, chữ chìm. **Không chắc thì bỏ trống**, engine sẽ tắt tính năng tương ứng thay vì dùng giá trị cũ.
3. `brand-assets/fonts/` + `mascot/` + `logo/` — đặt file thật vào, tên khớp `font_lookup`.
4. `kpi-targets-<năm>.md` · `product-features.md` — điền theo sản phẩm mới.
5. `product-docs-sources.md` — trỏ tới nơi Product của dự án mới lưu tài liệu.
6. Xoá sạch `creative-refs/`, `aso-backgrounds/`, `aso-screenshot-examples/`, `app-ui/`, `aso-screenshots-live-*`.

**Kiểm:**

```
python scripts/aso-screenshot/resolve_brand_pack.py --out <file tạm>
```

Mở file kết quả xem màu + font có đúng brand mới không. Cảnh báo `unknown_brand_token_key` nghĩa là có khoá gõ sai trong `brand-tokens.json` — cơ chế trộn cũ **bỏ qua lặng lẽ** khoá sai, nên cảnh báo này là cố ý thêm vào.

---

## 5. Nguồn brand chuẩn (dự án hiện tại)

Guideline gốc do team Design phát hành nằm trên Google Drive; service account `config/sa-workspace.json` đọc và tải được. Bản PDF/markdown đã đồng bộ về `Raw Data/Brand Guideline/`. Kéo lại bằng `python scripts/drive_pull.py --folder <ID> --out references/product-info/brand-assets/...`.

Với dự án mới: hỏi Design đường dẫn Drive tương ứng, share cho service account, rồi kéo về cùng cách.
