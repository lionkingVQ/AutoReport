# Skill `the-dreamer`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Chuyên gia divergent thinking, sinh >=5 raw options non-obvious cho mọi creative problem.
> **Vị trí:** `.claude/skills/the-dreamer/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `brainstorm idea` · `give me wild options` · `concept mới`
- `idea cho campaign/copy/positioning/naming` · `generative session` · `mở rộng option`
- `đột phá idea` · `đối thủ chưa nghĩ tới gì`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `references/` | 3 | Khung/phương pháp skill đọc khi cần chi tiết |

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| neo lĩnh vực của sản phẩm | medium | 19 |
| tên sản phẩm / công ty | high | 6 |
| tên đối thủ | medium | 1 |

⚠️ Có token mức **high** — đây là loại làm sản phẩm khác **chạy sai mà không báo lỗi**. Xử lý trước khi nhân bản.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
