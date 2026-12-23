# Skill `campaign-holder`

<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->

> Orchestrator/PM cấp campaign đa kênh — điều phối kế hoạch truyền thông TOÀN DIỆN từ đầu đến cuối (Brief → Research → Big Idea → Phasing → Master Plan → 4-leader fan-out → IMC Plan → KPI Tracking → Báo cáo vận hành).
> **Vị trí:** `.claude/skills/campaign-holder/` · **Cây:** `.claude`

## Khi nào skill này tự bật

Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):

- `campaign holder` · `làm kế hoạch truyền thông` · `lên campaign đa kênh`
- `xây dựng kế hoạch campaign` · `campaign từ đầu đến cuối` · `IMC plan`
- `master plan campaign đa kênh` · `brief campaign cho các bộ phận` · `campaign UA + social + performance`
- `IMC ý tưởng` · `moodboard campaign`

## Có gì trong thư mục

| Thư mục / file | Số file | Nội dung |
|---|---:|---|
| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |
| `projects/` | 13 | **Context theo dự án** — nơi đặt thông tin riêng sản phẩm |
| `references/` | 16 | Khung/phương pháp skill đọc khi cần chi tiết |
| `FLOW-SPEC.md` | 1 | — |

## Skill này đọc gì lúc chạy

Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.

**Cấu hình máy đọc**
- `config/bq_query_registry.json`
- `config/campaign-workbook-registry.json`
- `config/terminology.json`

**Tri thức dự án**
- `knowledge-base/brand/brand-safety.md`
- `knowledge-base/data-notes/data-registry.md`
- `knowledge-base/frameworks/seeding-architecture.md`
- `knowledge-base/insights/channel-benchmarks.md`
- `knowledge-base/insights/global.md`
- `knowledge-base/insights/jp.md`
- `knowledge-base/insights/loops/SCHEMA.md`
- `knowledge-base/insights/social-media-multi-market.md`
- `knowledge-base/insights/vn.md`
- `knowledge-base/strategy/channel-evolution-lessons.md`
- `knowledge-base/strategy/positioning-global.md`
- `knowledge-base/vertical/competitors.md`

**Thông tin sản phẩm / brand**
- `references/product-info/product-features.md`

**Công cụ gọi kèm**
- `scripts/campaign_holder_feature_baseline.py`

## Nhân bản sang sản phẩm khác

✅ **Không còn token riêng sản phẩm nào** — skill chạy được cho sản phẩm khác mà không cần sửa gì trong thư mục này.

Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.

---

*Sinh tự động bởi `scripts/gen_skill_readme.py`. Sửa nội dung skill rồi chạy lại script để cập nhật file này.*
