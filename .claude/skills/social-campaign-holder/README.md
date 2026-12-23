# Skill `social-campaign-holder`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Khởi tạo, brief, điều phối, đánh giá social media campaign (organic + KOL/seeding + minigame) cho subscription app/mobile product; product-agnostic.
> **Vị trí:** `.claude/skills/social-campaign-holder/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `lên campaign` · `master plan campaign` · `content calendar campaign`
- `brief KOL` · `brief design` · `seeding plan`
- `minigame campaign` · `phase check` · `campaign đang chạy ổn không`
- `tổng kết campaign` · `TỔNG KẾT CAMP` · `review campaign vừa chạy`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `projects/` | 13 | **Context theo dự án** — nơi đặt thông tin riêng sản phẩm |
| `references/` | 6 | Khung/phương pháp skill đọc khi cần chi tiết |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Cấu hình máy đọc**
- `config/projects.json`

**Tri thức dự án**
- `knowledge-base/brand/brand-safety.md`
- `knowledge-base/brand/brand-voice-mazii.md`
- `knowledge-base/brand/content-playbook-mazii.md`
- `knowledge-base/brand/voice-zones.md`
- `knowledge-base/frameworks/seeding-architecture.md`
- `knowledge-base/insights/id.md`
- `knowledge-base/resources/global.md`
- `knowledge-base/strategy/global.md`
- `knowledge-base/vertical/competitors.md`
- `knowledge-base/vertical/tiktok-booking-vn-id-japan-life.md`

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| neo lĩnh vực của sản phẩm | medium | 23 |
| tên sản phẩm / công ty | high | 5 |
| danh sách thị trường cứng (>=3 mã liền nhau) | medium | 2 |

⚠️ Có token mức **high** — đây là loại làm sản phẩm khác **chạy sai mà không báo lỗi**. Xử lý trước khi nhân bản.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
