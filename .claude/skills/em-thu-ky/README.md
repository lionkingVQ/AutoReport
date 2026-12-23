# Skill `em-thu-ky`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Thu ky du an — ghi chep knowledge base, theo doi de xuat, tao quick report, dien Marketing Report Sheet (Fill mode), va quan ly LICH TEAM (tao/sua/xoa event Google Calendar theo bo phan: Social/UA/IAM/Campaign/Product, moi bo phan 1 mau).
> **Vị trí:** `.claude/skills/em-thu-ky/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `em-thu-ky` · `len lich` · `tao event/su kien`
- `lich sale` · `lich campaign` · `nhac lich`
- `[bo phan] them lich ...` · `xem lich tuan` · `sua/xoa event`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `references/` | 1 | Khung/phương pháp skill đọc khi cần chi tiết |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Cấu hình máy đọc**
- `config/marketing-report-registry.json`
- `config/team-calendars.json`

**Tri thức dự án**
- `knowledge-base/README.md`
- `knowledge-base/methodology/google-workspace-api-gotchas.md`

**Công cụ gọi kèm**
- `scripts/session_identity.py`

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| tên sản phẩm / công ty | high | 4 |

⚠️ Có token mức **high** — đây là loại làm sản phẩm khác **chạy sai mà không báo lỗi**. Xử lý trước khi nhân bản.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
