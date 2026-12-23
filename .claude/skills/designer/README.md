# Skill `designer`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> | Bộ não điều phối tạo CREATIVE QUẢNG BÁ (social post, in-app event, banner, popup/dialog) — KHÔNG phải dashboard data.
> **Vị trí:** `.claude/skills/designer/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `thiết kế/làm cho anh 1 post|banner|event|popup` · `creative sale|JLPT|campaign` · `design ảnh cho [thị trường]`
- `làm ảnh quảng bá` · `banner sale` · `ảnh in-app event`
- `tạo creative`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `references/` | 2 | Khung/phương pháp skill đọc khi cần chi tiết |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Thông tin sản phẩm / brand**
- `references/product-info/ai-image-gen-reference-spec.md`
- `references/product-info/creative-types.md`

**Công cụ gọi kèm**
- `scripts/gen_image.py`
- `scripts/render_html.py`

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| neo lĩnh vực của sản phẩm | medium | 1 |

Tất cả đều mức trung bình/nhẹ — phần lớn là **ví dụ minh hoạ**, không ảnh hưởng logic. Xem `docs/add-new-product.md` để biết cái nào cần đổi, cái nào để nguyên được.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
