# Skill `tiktok-post-analysis`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Resolve TikTok short links or direct post URLs and analyze the public post content, metadata, photomode slides, captions, hashtags, and on-screen text.
> **Vị trí:** `.agents/skills/tiktok-post-analysis/` · **Cây:** `.agents` · **Đồng bộ 2 cây:** có (`scripts/sync_skills.py`)

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `agents/` | 1 | Đơn vị fan-out riêng của skill |
| `references/` | 4 | Khung/phương pháp skill đọc khi cần chi tiết |
| `scripts/` | 1 | Script kèm skill |
| `.codex-only` | 1 | — |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Công cụ gọi kèm**
- `scripts/tiktok_post_probe.py`

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| tên sản phẩm / công ty | high | 32 |
| neo lĩnh vực của sản phẩm | medium | 3 |
| tên đối thủ | medium | 2 |

⚠️ Có token mức **high** — đây là loại làm sản phẩm khác **chạy sai mà không báo lỗi**. Xử lý trước khi nhân bản.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
