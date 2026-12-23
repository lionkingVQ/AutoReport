# Skill `skill-creator-enhanced`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Create, port, audit, test, and improve Codex skills when a user wants more than a basic scaffold: translating Claude skills to Codex, designing multi-skill systems, choosing scripts/references/assets, creating eval sets, running qualitative…
> **Vị trí:** `.agents/skills/skill-creator-enhanced/` · **Cây:** `.agents` · **Đồng bộ 2 cây:** có (`scripts/sync_skills.py`)

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `agents/` | 1 | Đơn vị fan-out riêng của skill |
| `assets/` | 1 | Tài nguyên tĩnh |
| `eval-viewer/` | 2 | Công cụ xem kết quả eval |
| `references/` | 9 | Khung/phương pháp skill đọc khi cần chi tiết |
| `scripts/` | 9 | Script kèm skill |
| `.codex-only` | 1 | — |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Công cụ gọi kèm**
- `scripts/aggregate_benchmark.py`
- `scripts/evaluate_description.py`
- `scripts/generate_openai_yaml.py`
- `scripts/init_skill.py`
- `scripts/quick_validate.py`

## Nhân bản sang sản phẩm khác

✅ **Không còn token riêng sản phẩm nào** — skill chạy được cho sản phẩm khác mà không cần sửa gì trong thư mục này.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
