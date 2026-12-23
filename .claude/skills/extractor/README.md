# Skill `extractor`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Bộ điều phối PULL DATA — cổng vào duy nhất để KÉO/CẬP NHẬT dữ liệu thô vào Raw Data/ (chỉ pull, KHÔNG phân tích).
> **Vị trí:** `.claude/skills/extractor/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `refresh data` · `cập nhật Raw Data`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `references/` | 1 | Khung/phương pháp skill đọc khi cần chi tiết |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Cấu hình máy đọc**
- `config/applovin-credentials.json`
- `config/asa-api-credentials.json`
- `config/asc-accounts.json`
- `config/bq_query_registry.json`
- `config/data_scopes.json`
- `config/extractor_sources.json`
- `config/ga4_funnels.json`
- `config/google-ads-credentials.json`
- `config/markets.json`
- `config/meta-credentials.json`
- `config/powerbi-credentials.json`
- `config/projects.json`
- `config/pull_tools.json`
- `config/sa-bigquery.json`
- … và 6 nguồn nữa

**Tri thức dự án**
- `knowledge-base/methodology/asc-data-methodology.md`
- `knowledge-base/methodology/platform-data-apis.md`
- `knowledge-base/methodology/process-incidents.md`
- `knowledge-base/methodology/social-channel-reading.md`

**Công cụ gọi kèm**
- `scripts/applovin_pull.py`
- `scripts/appstore_version_history.py`
- `scripts/apptweak_login.py`
- `scripts/apptweak_pull.py`
- `scripts/asa_change_history_pull.py`
- `scripts/asa_portfolio_pull.py`
- `scripts/asa_pull.py`
- `scripts/asc_accounts_probe.py`
- `scripts/asc_cpp_pull.py`
- `scripts/asc_price_history.py`
- `scripts/asc_pull.py`
- `scripts/asc_report_request_ensure.py`
- `scripts/asc_reviews_export.py`
- `scripts/asc_sales_reports_pull.py`
- … và 51 nguồn nữa

## Nhân bản sang sản phẩm khác

✅ **Không còn token riêng sản phẩm nào** — skill chạy được cho sản phẩm khác mà không cần sửa gì trong thư mục này.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
