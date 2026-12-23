# Skill `designer-aso`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> | Bộ điều phối RENDER SCREENSHOT ASO (ảnh marketing cho App Store / Google Play) — biến screenshot brief dạng chữ thành bộ ảnh PNG đúng spec store, dùng được ngay.
> **Vị trí:** `.claude/skills/designer-aso/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `tạo/làm screenshot ASO` · `render screenshot cho App Store/Play` · `ảnh screenshot store`
- `screenshot listing cho [market]` · `làm bộ screenshot ASO` · `render screenshot brief`
- `screenshot CPP / custom store listing`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `references/` | 8 | Khung/phương pháp skill đọc khi cần chi tiết |
| `templates/` | 4 | Mẫu output — không chứa số liệu dự án |
| `HANDOFF-callout.md` | 1 | — |
| `HANDOFF.md` | 1 | — |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Cấu hình máy đọc**
- `config/aso_listing.json`
- `config/projects.json`
- `config/sa-workspace.json`

**Công cụ gọi kèm**
- `scripts/agent_name_guard.py`
- `scripts/asc_screenshots_backup.py`
- `scripts/aso-screenshot/build_bg_picker.py`
- `scripts/aso-screenshot/build_bg_sets.py`
- `scripts/aso-screenshot/build_frame_color_registry.py`
- `scripts/aso-screenshot/build_review_gallery.py`
- `scripts/aso-screenshot/callout_compose.py`
- `scripts/aso-screenshot/callout_detect.py`
- `scripts/aso-screenshot/callout_detect_harness.py`
- `scripts/aso-screenshot/device_frame_select.py`
- `scripts/aso-screenshot/figma_ui_metrics.py`
- `scripts/aso-screenshot/frame_compose.py`
- `scripts/aso-screenshot/make_backgrounds.py`
- `scripts/aso-screenshot/probe_frame_geometry.py`
- … và 12 nguồn nữa

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| neo lĩnh vực của sản phẩm | medium | 22 |
| tên sản phẩm / công ty | high | 6 |
| mã màu thương hiệu hardcode | medium | 3 |

⚠️ Có token mức **high** — đây là loại làm sản phẩm khác **chạy sai mà không báo lỗi**. Xử lý trước khi nhân bản.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
