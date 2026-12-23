# Skill `growth-strategist`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Bộ não In-App Performance — 1 skill điều phối phủ TOÀN BỘ hoạt động sau install.
> **Vị trí:** `.claude/skills/growth-strategist/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `CR/ARPPU/ retention/churn tăng giảm tại sao` · `growth review` · `funnel drop`
- `aha moment` · `paywall nào hút` · `phân tích in-app`
- `tại sao user rời app`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `references/` | 2 | Khung/phương pháp skill đọc khi cần chi tiết |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Cấu hình máy đọc**
- `config/ga4_funnels.json`
- `config/growth_config.json`

**Tri thức dự án**
- `knowledge-base/data-notes/metric-definitions.md`
- `knowledge-base/product/noti-system.md`
- `knowledge-base/strategy/lifecycle-stages.md`

## Nhân bản sang sản phẩm khác

✅ **Không còn token riêng sản phẩm nào** — skill chạy được cho sản phẩm khác mà không cần sửa gì trong thư mục này.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
