# Todaii Japanese (TJ) — thư mục làm việc của sản phẩm

> **Loại:** Product Info
> **Cập nhật:** tự dựng bởi `python scripts/product_init.py TJ`
> Mọi thứ RIÊNG của sản phẩm này sống ở đây. Engine (`scripts/`, `.claude/`, `tools/`,
> `config/`) dùng chung cho cả danh mục và **không** được mang tên sản phẩm.

---

## Trong thư mục có gì

| Thư mục | Chứa gì |
|---|---|
| `Raw Data/` | Dữ liệu thô của sản phẩm này (immutable — không sửa tay) |
| `Audited/` | Dữ liệu đã phân loại (đầu ra của `scripts/`) |
| `Reports/` | Báo cáo theo bộ phận |
| `Finalized/` | File đã chốt |
| `knowledge-base/` | Tri thức riêng sản phẩm: định vị, insight, gói/giá, mùa vụ, action |
| `product-info/` | Brand guideline, brand token, font, mascot, KPI, spec ảnh store |

Tri thức DÙNG CHUNG mọi sản phẩm (framework, phương pháp, KOL, benchmark ngành) nằm ở
`knowledge-base/` gốc repo — đừng nhân bản vào đây.

Dữ liệu **không thuộc riêng sản phẩm nào** (thị phần/đối thủ theo dọc ngành, tỷ giá, xu
hướng tìm kiếm) nằm ở `Raw Data/` gốc repo, khai trong `config/data_scopes.json`.

## Cần điền gì để sản phẩm chạy được

Xem [`docs/add-new-product.md`](../../docs/add-new-product.md).
