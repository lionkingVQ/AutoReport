# Skill `the-evil`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Independent adversarial reviewer ("con quỷ phản biện") for marketing reports, analyses and recommendations.
> **Vị trí:** `.agents/skills/the-evil/` · **Cây:** `.agents` · **Đồng bộ 2 cây:** có (`scripts/sync_skills.py`)

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `con quỷ phản biện` · `phản biện` · `challenge`
- `tìm lỗ hổng` · `pre-mortem` · `the evil`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `agents/` | 1 | Đơn vị fan-out riêng của skill |
| `.codex-only` | 1 | — |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Công cụ gọi kèm**
- `scripts/the_evil_codex.mjs`

## Nhân bản sang sản phẩm khác

✅ **Không còn token riêng sản phẩm nào** — skill chạy được cho sản phẩm khác mà không cần sửa gì trong thư mục này.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
