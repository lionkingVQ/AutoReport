# Skill `dynamic-link`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> - Tạo và kiểm tra dynamic link đo lường (short link tự dựng trên host của sản phẩm → store hoặc web, mang UTM + campaign token qua lượt cài).
> **Vị trí:** `.claude/skills/dynamic-link/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `tạo dynamic link` · `tạo link đo lường` · `link cho page/campaign này`
- `đặt tên slug` · `điền UTM thế nào` · `kiểm tra link vừa tạo`
- `link tracking cho ads/KOL/QR`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Cấu hình máy đọc**
- `config/dynamic-link-registry.json`
- `config/markets.json`
- `config/projects.json`

**Tri thức dự án**
- `knowledge-base/product/attribution-links.md`
- `knowledge-base/product/dynamic-link-naming.md`

**Thông tin sản phẩm / brand**
- `references/product-info/dynamic-link-guide-dev.md`

**Công cụ gọi kèm**
- `scripts/dynamic_link_registry.py`
- `scripts/registry.py`

## Nhân bản sang sản phẩm khác

✅ **Không còn token riêng sản phẩm nào** — skill chạy được cho sản phẩm khác mà không cần sửa gì trong thư mục này.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
