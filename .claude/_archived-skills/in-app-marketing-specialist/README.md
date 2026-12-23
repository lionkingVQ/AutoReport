# Skill `in-app-marketing-specialist`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Chuyen gia lap ke hoach va toi uu toan bo communication trong app — push notification va in-app banner/popup — dong thoi phan tich retention/engagement de de xuat action cu the.
> **Vị trí:** `.claude/skills/in-app-marketing-specialist/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `len ke hoach noti` · `plan push tuan nay` · `banner camp sale`
- `retention dang thap` · `user khong quay lai` · `push notification`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Tri thức dự án**
- `knowledge-base/product/ga4-event-dictionary.csv`
- `knowledge-base/product/noti-system.md`

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| neo lĩnh vực của sản phẩm | medium | 5 |

Tất cả đều mức trung bình/nhẹ — phần lớn là **ví dụ minh hoạ**, không ảnh hưởng logic. Xem `docs/add-new-product.md` để biết cái nào cần đổi, cái nào để nguyên được.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
