# Skill `per-iam-specialist`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> In-App Marketing Specialist — owner messaging channel (push + banner/popup) và retention/engagement analysis.
> **Vị trí:** `.claude/skills/per-iam-specialist/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `lên kế hoạch noti/push` · `content calendar push` · `plan noti camp sale`
- `banner camp sale` · `retention D7/D30 thấp` · `push open rate giảm`
- `session frequency drop` · `user không quay lại / engagement decay` · `setup banner`
- `đổi banner` · `thêm banner mới` · `campaign banner`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Cấu hình máy đọc**
- `config/projects.json`

**Tri thức dự án**
- `knowledge-base/data-notes/metric-definitions.md`
- `knowledge-base/product/noti-system.md`
- `knowledge-base/product/packages-pricing.md`
- `knowledge-base/strategy/lifecycle-stages.md`

**Công cụ gọi kèm**
- `scripts/banner/generate.py`

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| neo lĩnh vực của sản phẩm | medium | 4 |
| tên sản phẩm / công ty | high | 1 |

⚠️ Có token mức **high** — đây là loại làm sản phẩm khác **chạy sai mà không báo lỗi**. Xử lý trước khi nhân bản.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
