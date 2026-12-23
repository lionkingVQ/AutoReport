# Skill `art-director`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> | Giám đốc nghệ thuật — KIỂM DUYỆT THẨM MỸ (taste) cho creative dạng ảnh, dựa KHOA HỌC MÀU đã công khai + ĐO LƯỜNG ĐỊNH LƯỢNG từ pixel (không phán "đẹp/xấu" cảm tính).
> **Vị trí:** `.claude/skills/art-director/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `đẹp/xấu` · `kiểm duyệt nghệ thuật/hình ảnh` · `art director`
- `duyệt thẩm mỹ` · `phối màu có ổn/đau mắt/chói không` · `ảnh này đẹp/pro chưa`
- `trông rẻ/cân đối chưa` · `review/đánh giá bộ ảnh này` · `art direction cho bộ này`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `references/` | 2 | Khung/phương pháp skill đọc khi cần chi tiết |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Thông tin sản phẩm / brand**
- `references/product-info/ai-image-gen-reference-spec.md`

**Công cụ gọi kèm**
- `scripts/analyze_image_palette.py`
- `scripts/aso-screenshot/resolve_brand_pack.py`
- `scripts/visual_lint.py`

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| tên sản phẩm / công ty | high | 7 |

⚠️ Có token mức **high** — đây là loại làm sản phẩm khác **chạy sai mà không báo lỗi**. Xử lý trước khi nhân bản.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
