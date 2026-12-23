# Skill `visualizer`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Chuyên gia trực quan hóa dữ liệu và báo cáo cho BẤT KỲ dự án nào.
> **Vị trí:** `.agents/skills/visualizer/` · **Cây:** `.agents` · **Đồng bộ 2 cây:** có (`scripts/sync_skills.py`)

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `nhìn thấy` · `cho anh xem` · `visualize`
- `tạo dashboard` · `vẽ chart` · `trình bày trực quan`
- `làm đẹp báo cáo`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `references/` | 2 | Khung/phương pháp skill đọc khi cần chi tiết |
| `templates/` | 1 | Mẫu output — không chứa số liệu dự án |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Cấu hình máy đọc**
- `config/policy_rules.json`

**Công cụ gọi kèm**
- `scripts/analyze_image_palette.py`
- `scripts/anomaly_scan.py`
- `scripts/artifact_read_audit.py`
- `scripts/ua_portfolio/run.py`
- `scripts/ua_weekly/notes.py`
- `scripts/ua_weekly/run.py`
- `scripts/visual_lint.py`

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| tên sản phẩm / công ty | high | 2 |
| mã màu thương hiệu hardcode | medium | 1 |
| neo lĩnh vực của sản phẩm | medium | 1 |

⚠️ Có token mức **high** — đây là loại làm sản phẩm khác **chạy sai mà không báo lỗi**. Xử lý trước khi nhân bản.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
