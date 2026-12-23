# Skill `skill-creator`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Create new skills, modify and improve existing skills, and measure skill performance.
> **Vị trí:** `.agents/skills/skill-creator/` · **Cây:** `.agents` · **Đồng bộ 2 cây:** có (`scripts/sync_skills.py`)

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `agents/` | 3 | Đơn vị fan-out riêng của skill |
| `assets/` | 1 | Tài nguyên tĩnh |
| `eval-viewer/` | 2 | Công cụ xem kết quả eval |
| `references/` | 2 | Khung/phương pháp skill đọc khi cần chi tiết |
| `scripts/` | 9 | Script kèm skill |
| `LICENSE.txt` | 1 | — |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Công cụ gọi kèm**
- `scripts/Y.py`

## Nhân bản sang sản phẩm khác

✅ **Không còn token riêng sản phẩm nào** — skill chạy được cho sản phẩm khác mà không cần sửa gì trong thư mục này.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
