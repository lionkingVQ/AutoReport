# Skill `ua-aso-specialist`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Chuyen gia App Store Optimization (ASO) cho BAT KY app nao tren Apple App Store va Google Play Store, 2 MODE.
> **Vị trí:** `.claude/skills/ua-aso-specialist/` · **Cây:** `.claude`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `references/` | 16 | Khung/phương pháp skill đọc khi cần chi tiết |
| `scripts/` | 3 | Script kèm skill |
| `PORTABILITY-GUIDE.md` | 1 | — |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Tri thức dự án**
- `knowledge-base/data-notes/data-registry.md`
- `knowledge-base/data-notes/global.md`
- `knowledge-base/data-notes/metric-definitions.md`
- `knowledge-base/data-notes/pre-analysis-checklist.md`
- `knowledge-base/methodology/process-incidents.md`
- `knowledge-base/product/global.md`
- `knowledge-base/strategy/markets.md`
- `knowledge-base/vertical/competitors.md`

**Công cụ gọi kèm**
- `scripts/asc_pull.py`
- `scripts/compare_competitors.py`
- `scripts/fetch_itunes.py`
- `scripts/fetch_playstore.py`
- `scripts/play_console_export.py`
- `scripts/play_console_login.py`
- `scripts/ua_weekly/notes.py`
- `scripts/ua_weekly/run.py`

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| neo lĩnh vực của sản phẩm | medium | 113 |
| tên sản phẩm / công ty | high | 30 |
| app id / package / adam id / account id | high | 5 |
| danh sách thị trường cứng (>=3 mã liền nhau) | medium | 3 |
| tên đối thủ | medium | 3 |

⚠️ Có token mức **high** — đây là loại làm sản phẩm khác **chạy sai mà không báo lỗi**. Xử lý trước khi nhân bản.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
