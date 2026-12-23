# Skill `per-growth`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Growth — chủ sở hữu HÀNH VI & HÀNH TRÌNH user post-install.
> **Vị trí:** `.claude/skills/per-growth/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `growth review` · `funnel drop ở đâu` · `activation/retention thấp`
- `churn` · `tại sao user không quay lại` · `aha moment`
- `define segment/lifecycle` · `thiết kế onboarding/permission/checkout/re-engagement flow`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Cấu hình máy đọc**
- `config/ga4_funnels.json`

**Tri thức dự án**
- `knowledge-base/data-notes/metric-definitions.md`
- `knowledge-base/product/ga4-event-dictionary.csv`
- `knowledge-base/strategy/lifecycle-stages.md`

## Nhân bản sang sản phẩm khác

✅ **Không còn token riêng sản phẩm nào** — skill chạy được cho sản phẩm khác mà không cần sửa gì trong thư mục này.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
