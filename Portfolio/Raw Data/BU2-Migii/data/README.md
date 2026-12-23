# Data

Thư mục này chứa 2 loại data:

## 1. Data chiến lược (điền 1 lần khi bắt đầu)

Các file `01~07-*.md` là **template data intake** - leaders điền vào khi mới setup:

| File | Nội dung | Ai điền |
|------|---------|---------|
| `01-business-overview.md` | Revenue, users, funding, runway | BO/CEO |
| `02-market-and-competitors.md` | Thị trường, đối thủ, segments | BO + Marketing |
| `03-product-current-state.md` | Features, metrics, PMF signals | Product + Tech |
| `04-team-overview.md` | Team structure, skill gaps | HR + BO |
| `05-customer-feedback.md` | Reviews, complaints, win/loss | Product + Sales |
| `06-marketing-sales-current.md` | Channels, funnel, pipeline | Marketing + Sales |
| `07-goals-and-vision.md` | Vision, mục tiêu, constraints | BO/CEO |

**Sau khi điền** -> chạy `/analyze-strategy` để AI phân tích và đề xuất chiến lược.

## 2. Data vận hành (gửi liên tục hàng tuần/tháng)

Folder `operational/` chứa data thực thi theo từng role:

```
data/operational/
├── product/       # DAU, retention, NPS, features shipped
├── marketing/     # Channel metrics, spend, leads, CAC
├── tech/          # Velocity, uptime, bugs, deployments
├── design/        # Output, turnaround, QA issues
├── sales/         # Pipeline, deals, revenue, win rate
└── hr/            # Headcount, hiring, satisfaction
```

**Cách gửi**: Chạy `/submit-data` -> chọn role -> paste/nhập số liệu -> AI format và lưu.

**Naming**: `YYYY-WXX.md` (tuần) hoặc `YYYY-MM.md` (tháng)

Nghiên cứu thứ cấp: `operational/research/[ngôn-ngữ]/[competitors|market-research|user-research]/` — `[ngôn-ngữ]` ∈ {japanese, chinese, korean, english, overall}.

## Các folder khác trong `data/`

```
data/
├── raw/[role|nguồn]/   # File gốc (xlsx, docx, pdf, csv, json) — giữ nguyên tên, KHÔNG chỉnh sửa
│                       #   vd raw/product/, raw/marketing/, raw/research/, raw/sensortower/, raw/reddit/
├── converted/          # File .md do /init convert từ raw/ — skill đọc làm context, KHÔNG xoá folder
└── product-wiki/       # Overview từng sản phẩm (nguồn tra cứu ưu tiên cho wikilink)
```

**Không đặt ở đây:** script (→ `scripts/`), báo cáo phân tích (→ `reports/`). File binary chỉ nằm trong `raw/`, không để trong `operational/`.

## 3. Data phát sinh từ skills

```
data/
├── feature-proposals/    # Từ /feature-proposal (PM)
├── feedback-analysis/    # Từ /user-feedback (PM)
└── deals/               # Từ /deal-strategy (Sales)
```

## Lưu ý

- KHÔNG đặt data nhạy cảm cá nhân (PII) vào repo
- Data nên ở dạng aggregated/anonymized
- Ghi rõ nguồn và ngày của data
- Mục nào chưa có thì ghi "Chưa có data" - AI sẽ chỉ phân tích dựa trên những gì có

## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược sử dụng data này
- [[data/01-business-overview.md]] — Business fundamentals
- [[data/02-market-and-competitors.md]] — Market & competitors
- [[data/03-product-current-state.md]] — Product state
- [[data/04-team-overview.md]] — Team structure
- [[data/05-customer-feedback.md]] — Customer feedback
- [[data/06-marketing-sales-current.md]] — Marketing & sales
- [[data/07-goals-and-vision.md]] — Goals & vision
- [[reports/README.md]] — Reports dựa trên data này
- [[operations/README.md]] — Operations sử dụng data vận hành
- [[decisions/README.md]] — Decisions dựa trên data analysis
