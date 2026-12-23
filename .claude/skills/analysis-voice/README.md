# Skill `analysis-voice`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> "Cây bút" house-style cho MỌI bản phân tích/diễn giải marketing
> **Vị trí:** `.claude/skills/analysis-voice/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `Cây bút` · `nên làm gì` · `viết phân tích theo phong cách này`
- `diễn giải theo giọng verdict-first` · `viết lại bản phân tích cho dễ đọc` · `trình bày phân tích cho gọn`
- `làm bản phân tích dễ hiểu` · `áp house style phân tích` · `trình bày kết quả cho leadership đọc nhanh`
- `phân tích này có over-claim không` · `siết lại độ chắc claim`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `references/` | 2 | Khung/phương pháp skill đọc khi cần chi tiết |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Cấu hình máy đọc**
- `config/terminology.json`

## Nhân bản sang sản phẩm khác

✅ **Không còn token riêng sản phẩm nào** — skill chạy được cho sản phẩm khác mà không cần sửa gì trong thư mục này.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
