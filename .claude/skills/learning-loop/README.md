# Skill `learning-loop`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> - Orchestrator GENERIC cho mọi vòng lặp tự cải thiện (eval-driven, bộ nhớ nén).
> **Vị trí:** `.claude/skills/learning-loop/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `chạy learning loop` · `review content/loop <context>` · `cập nhật playbook`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Tri thức dự án**
- `knowledge-base/insights/loops/_registry.json`
- `knowledge-base/insights/loops/research--insight--all/README.md`

**Công cụ gọi kèm**
- `scripts/asa_bid_watch.py`
- `scripts/asa_change_history_pull.py`
- `scripts/asa_pull.py`
- `scripts/gads_change_history_ingest.py`
- `scripts/google_ads_update.py`
- `scripts/loops/adapter_asa_changes.py`
- `scripts/loops/adapter_google_ads_changes.py`
- `scripts/loops/core.py`
- `scripts/loops/loop.py`

## Nhân bản sang sản phẩm khác

✅ **Không còn token riêng sản phẩm nào** — skill chạy được cho sản phẩm khác mà không cần sửa gì trong thư mục này.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
