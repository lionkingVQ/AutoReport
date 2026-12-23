# Skill `copywriter`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Chuyen gia Copywriting da nen tang — viet content thuyet phuc, chuyen doi cao cho BAT KY thuong hieu, san pham, chien dich.
> **Vị trí:** `.claude/skills/copywriter/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `viet copy` · `headline nay co tot khong` · `sua lai caption`
- `CTA nao hay hon` · `viet cho toi 1 bai ads` · `email marketing`
- `slogan` · `tagline`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `references/` | 6 | Khung/phương pháp skill đọc khi cần chi tiết |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Tri thức dự án**
- `knowledge-base/brand/brand-safety.md`
- `knowledge-base/brand/brand-voice-mazii.md`
- `knowledge-base/brand/voice-zones.md`

**Thông tin sản phẩm / brand**
- `references/product-info/aso-screenshot-guideline.md`

**Công cụ gọi kèm**
- `scripts/visual_lint.py`

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| tên đối thủ | medium | 3 |
| danh sách thị trường cứng (>=3 mã liền nhau) | medium | 1 |

Tất cả đều mức trung bình/nhẹ — phần lớn là **ví dụ minh hoạ**, không ảnh hưởng logic. Xem `docs/add-new-product.md` để biết cái nào cần đổi, cái nào để nguyên được.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
