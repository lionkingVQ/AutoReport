# Skill `brand-auditor`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> | Chuyên gia Brand Audit cho bất kỳ dự án nào — kiểm soát brand voice, visual identity, brand consistency, và brand perception.
> **Vị trí:** `.claude/skills/brand-auditor/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `brand` · `thương hiệu` · `brand voice`
- `visual identity` · `brand guideline` · `tone of voice`
- `nhất quán thương hiệu` · `mission vision` · `sentiment thương hiệu`
- `perception gap`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `references/` | 5 | Khung/phương pháp skill đọc khi cần chi tiết |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Tri thức dự án**
- `knowledge-base/brand/compliance-log.md`
- `knowledge-base/brand/health-log.md`
- `knowledge-base/brand/product-alignment-log.md`
- `knowledge-base/brand/visual-discovery-draft.md`

**Công cụ gọi kèm**
- `scripts/visual_lint.py`

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| tên sản phẩm / công ty | high | 10 |
| neo lĩnh vực của sản phẩm | medium | 6 |
| danh sách thị trường cứng (>=3 mã liền nhau) | medium | 2 |
| tên đối thủ | medium | 1 |

⚠️ Có token mức **high** — đây là loại làm sản phẩm khác **chạy sai mà không báo lỗi**. Xử lý trước khi nhân bản.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
