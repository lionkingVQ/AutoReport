# Skill `report-writer`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Chuyên viết BÁO CÁO TUẦN và BÁO CÁO THÁNG cho Product Marketing theo cấu trúc GỌN 3 phần: (1) tổng quan doanh thu thực đạt từng thị trường + % mục tiêu; (2) chi tiết biến động (tăng/giảm ở đâu, bất thường → vấn đề + giả thuyết + action kiểm…
> **Vị trí:** `.claude/skills/report-writer/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `viết báo cáo tuần` · `báo cáo tháng` · `report tuần này`
- `recap tuần/tháng` · `tổng kết banner/feature/paywall tuần/tháng` · `làm báo cáo product marketing`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `references/` | 2 | Khung/phương pháp skill đọc khi cần chi tiết |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Tri thức dự án**
- `knowledge-base/product/banner-system.md`

**Công cụ gọi kèm**
- `scripts/extract_bm_period.py`

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| neo lĩnh vực của sản phẩm | medium | 1 |

Tất cả đều mức trung bình/nhẹ — phần lớn là **ví dụ minh hoạ**, không ảnh hưởng logic. Xem `docs/add-new-product.md` để biết cái nào cần đổi, cái nào để nguyên được.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
