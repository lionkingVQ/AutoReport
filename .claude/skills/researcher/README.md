# Skill `researcher`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Chuyen gia Research — nghien cuu user behavior, market intelligence, va data synthesis.
> **Vị trí:** `.claude/skills/researcher/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `research user behavior` · `tim benchmark` · `market intelligence`
- `insight ve user` · `tam ly khach hang` · `data synthesis`
- `ket noi data` · `thiet ke survey` · `interview guide`
- `research plan`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `references/` | 4 | Khung/phương pháp skill đọc khi cần chi tiết |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Cấu hình máy đọc**
- `config/data_scopes.json`
- `config/markets.json`
- `config/projects.json`
- `config/topic_taxonomy_universal.json`

**Tri thức dự án**
- `knowledge-base/frameworks/marketing-psychology.md`
- `knowledge-base/insights/loops/research--insight--all/README.md`
- `knowledge-base/insights/loops/research--insight--all/claims_inbox.json`
- `knowledge-base/product/packages-pricing.md`
- `knowledge-base/vertical/competitors.md`
- `knowledge-base/vertical/market-learner-source-catalog.md`

**Công cụ gọi kèm**
- `scripts/gen_skill_readme.py`
- `scripts/registry.py`

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| tên sản phẩm / công ty | high | 4 |
| neo lĩnh vực của sản phẩm | medium | 1 |

⚠️ Có token mức **high** — đây là loại làm sản phẩm khác **chạy sai mà không báo lỗi**. Xử lý trước khi nhân bản.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
