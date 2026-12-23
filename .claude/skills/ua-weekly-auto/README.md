# Skill `ua-weekly-auto`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Báo cáo UA TỰ ĐỘNG hàng tuần (Paid Ads) + hàng tháng (ASO) dạng Artifact 2 tầng — tầng TỔNG gộp theo nhóm ngôn ngữ cho quản lý, tầng DỰ ÁN chi tiết + action cho từng app.
> **Vị trí:** `.claude/skills/ua-weekly-auto/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `chạy report UA tuần` · `báo cáo UA tự động` · `ua weekly`
- `report paid tuần này` · `chạy ua auto` · `report ASO tháng`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Công cụ gọi kèm**
- `scripts/ua_auto/run.py`
- `scripts/visual_lint.py`

## Nhân bản sang sản phẩm khác

✅ **Không còn token riêng sản phẩm nào** — skill chạy được cho sản phẩm khác mà không cần sửa gì trong thư mục này.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
