# Skill `ua-leader`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> UA Leader
> **Vị trí:** `.claude/skills/ua-leader/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `report tháng` · `báo cáo tháng` · `tổng kết tháng`
- `report UA Weekly` · `UA weekly` · `báo cáo tuần UA`
- `báo cáo tuần ASO` · `báo cáo tuần Paid Ads` · `weekly report UA`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `modes/` | 4 | Từng chế độ chạy tách file |
| `references/` | 6 | Khung/phương pháp skill đọc khi cần chi tiết |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Tri thức dự án**
- `knowledge-base/strategy/positioning-global.md`

**Công cụ gọi kèm**
- `scripts/ua_monthly/calc.py`
- `scripts/ua_portfolio/run.py`
- `scripts/ua_weekly/notes.py`
- `scripts/ua_weekly/run.py`
- `scripts/visual_lint.py`

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| tên sản phẩm / công ty | high | 12 |
| neo lĩnh vực của sản phẩm | medium | 7 |
| mã dự án trong tên file / logic | high | 3 |

⚠️ Có token mức **high** — đây là loại làm sản phẩm khác **chạy sai mà không báo lỗi**. Xử lý trước khi nhân bản.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
