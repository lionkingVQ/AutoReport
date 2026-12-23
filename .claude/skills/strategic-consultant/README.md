# Skill `strategic-consultant`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Strategic Consultant — tư vấn chiến lược kinh doanh và marketing dựa trên bằng chứng; hành động đa kênh per market, đánh giá thị trường, định vị (positioning), business decisions.
> **Vị trí:** `.claude/skills/strategic-consultant/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `chiến lược tháng/quý tới` · `nên focus gì` · `thị trường X nên đi hướng nào`
- `align các kênh` · `positioning có đúng không` · `nên đổi định vị không`
- `budget phân bổ thế nào` · `review strategy` · `đối thủ đang thay đổi mình nên làm gì`
- `launch market mới` · `đổi pricing` · `feature X có nên priority không`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `references/` | 6 | Khung/phương pháp skill đọc khi cần chi tiết |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Cấu hình máy đọc**
- `config/projects.json`

**Tri thức dự án**
- `knowledge-base/strategy/channel-evolution-lessons.md`
- `knowledge-base/strategy/positioning-global.md`
- `knowledge-base/vertical/competitors.md`

**Công cụ gọi kèm**
- `scripts/competitor_analysis.py`
- `scripts/product_readiness.py`

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| tên sản phẩm / công ty | high | 46 |
| neo lĩnh vực của sản phẩm | medium | 44 |
| tên đối thủ | medium | 11 |
| danh sách thị trường cứng (>=3 mã liền nhau) | medium | 1 |

⚠️ Có token mức **high** — đây là loại làm sản phẩm khác **chạy sai mà không báo lỗi**. Xử lý trước khi nhân bản.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
