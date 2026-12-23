# Skill `ua-paid-ads-specialist`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Chuyen gia Paid Ads / Media Buyer cho bat ky app hoac san pham nao tren Google Ads, Meta Ads, TikTok Ads, Apple Search Ads va cac nen tang quang cao khac.
> **Vị trí:** `.claude/skills/ua-paid-ads-specialist/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `tai sao CPI tang` · `creative nao nen giu` · `nen bid bao nhieu`
- `budget phan bo the nao` · `chay ads thi truong nao`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `references/` | 13 | Khung/phương pháp skill đọc khi cần chi tiết |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Cấu hình máy đọc**
- `config/bq_query_registry.json`
- `config/meta-credentials.json`
- `config/projects.json`
- `config/user_quality_scorecard.json`

**Tri thức dự án**
- `knowledge-base/data-notes/global.md`
- `knowledge-base/data-notes/metric-definitions.md`
- `knowledge-base/data-notes/pre-analysis-checklist.md`
- `knowledge-base/frameworks/uac-user-quality-scorecard.md`
- `knowledge-base/insights/global.md`
- `knowledge-base/insights/paid-ads-benchmarks.md`
- `knowledge-base/methodology/asc-data-methodology.md`
- `knowledge-base/methodology/platform-data-apis.md`
- `knowledge-base/product/attribution-links.md`
- `knowledge-base/strategy/ads-targeting-defaults.md`
- `knowledge-base/vertical/competitors.md`

**Công cụ gọi kèm**
- `scripts/asa_funnel_decomp.py`
- `scripts/asa_pull.py`
- `scripts/asa_update.py`
- `scripts/asa_write_guard.py`
- `scripts/fx_rate.py`
- `scripts/google_ads_funnel_decomp.py`
- `scripts/google_ads_update.py`
- `scripts/lib/registry.mjs`
- `scripts/meta_ads_funnel_decomp.py`
- `scripts/meta_ads_pull.py`
- `scripts/meta_creative_diagnose.py`
- `scripts/meta_creative_pull.py`
- `scripts/meta_mcp_call.py`
- `scripts/meta_mcp_oauth.py`
- … và 8 nguồn nữa

## Nhân bản sang sản phẩm khác

Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:

| Loại | Mức | Lượt |
|---|---|---:|
| neo lĩnh vực của sản phẩm | medium | 33 |
| tên sản phẩm / công ty | high | 17 |
| mã dự án trong tên file / logic | high | 11 |
| tên đối thủ | medium | 3 |
| danh sách thị trường cứng (>=3 mã liền nhau) | medium | 1 |

⚠️ Có token mức **high** — đây là loại làm sản phẩm khác **chạy sai mà không báo lỗi**. Xử lý trước khi nhân bản.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
