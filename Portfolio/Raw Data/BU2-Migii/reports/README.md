# Reports

Thư mục này chứa báo cáo thực thi và review.

## Cấu trúc

```
reports/
├── weekly/YYYY/[product]/     # Báo cáo tuần: YYYY-WXX-[product].md (+ xlsx đính kèm cùng tuần)
├── monthly/                   # Báo cáo tháng
│   ├── YYYY-MM-[role].md      #   báo cáo cấp BU / role
│   ├── marketing/[product]/   #   báo cáo tháng marketing: YYYY-MM-marketing-[product].md
│   └── [product]/             #   báo cáo tháng chuyên đề theo sản phẩm (product, không phải marketing)
├── quarterly/                 # Báo cáo quý: YYYY-QX-[role].md; marketing → quarterly/marketing/[product]/
├── yearly/                    # Báo cáo năm
├── daily/                     # Daily funnel: YYYY-MM-DD-daily-funnel.md|xlsx
│
│   ── Báo cáo chuyên đề (ad-hoc, không theo kỳ) ──
├── product/                   # Product health, user insights, PRD review
│   ├── NPD/[PRODUCT]-NPD/     #   Nghiên cứu sản phẩm mới
│   └── csat/                  #   Dashboard CSAT (từ /analyze-csat)
├── analysis/                  # Phân tích feature/event/version (GA4, BQ)
├── marketing/                 # Marketing performance (từ /performance-review)
├── brand/                     # Brand health, positioning
├── IP/                        # SEO / bản quyền / nhãn hiệu
├── market-research/           # Competitive analysis, market sizing
├── design-reviews/            # Design & UX review logs
├── code-reviews/              # Code review, audit kỹ thuật
├── incidents/                 # Incident postmortems
├── sales/                     # Pipeline reviews, forecasts
├── hr/                        # Team health reports
└── cross-team/                # Cross-team reviews
```

`[product]` ∈ {`migii-jlpt`, `migii-hsk`, `migii-topik`, `chung`}.

**Không đặt ở đây:** file data đã convert (`*-converted.md` → `data/`), guide/template (→ `docs/`), file gốc xlsx/docx (→ `data/raw/`). Không lưu file thẳng vào root `reports/`.

## Naming convention

`YYYY-[period]-[topic].md` — ví dụ:
- `2026-Q2-marketing-analysis.md`
- `2026-04-11-jlpt-web-landing-review.md`
- `2025-competitive-analysis.md`

## Skills liên quan

- `/end-of-period-review` - Tạo báo cáo cuối kỳ
- `/performance-review` - Review marketing performance
- `/pipeline-review` - Review sales pipeline
- `/cross-team-review` - Review tổng hợp liên team
- `/incident-review` - Postmortem incident

## Quy trình

1. Leader gửi data thực thi vào `data/`
2. Chạy skill review tương ứng
3. AI phân tích data, so sánh với kế hoạch và chiến lược
4. Tạo báo cáo với đề xuất next actions
5. Leader review, chấp nhận/điều chỉnh
6. Commit + push

## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- ~~financial-health-unit-economics-2026-04~~ — Đã chuyển sang private zone (bảo mật tài chính)
- [[reports/product/2025-product-health-user-insights.md]] — Product health
- [[reports/market-research/2025-competitive-analysis.md]] — Competitive 2025
- [[reports/market-research/2026-04-competitive-analysis.md]] — Competitive 04/2026
- [[reports/marketing/2026-Q2-marketing-summary.md]] — Marketing summary
- [[reports/marketing/2026-Q2-marketing-analysis.md]] — Marketing analysis
- [[reports/marketing/2026-Q2-marketing-action-plan.md]] — Marketing action plan
- [[reports/market-research/2025-sensor-tower-market-summary.md]] — Sensor Tower summary
- [[docs/sensor-tower-analysis-guide.md]] — Sensor Tower guide
- [[reports/weekly/2026/chung/2026-W14-Sensor-Tower-Insights.md]] — Weekly Sensor Tower
- [[reports/design-reviews/2026-04-10-jlpt-app-ux-review.md]] — JLPT App UX review (Figma)
- [[reports/design-reviews/2026-04-11-jlpt-web-landing-review.md]] — JLPT Web landing review
- [[reports/daily/2026-06-17-app-health-jlpt.md]] — App health daily JLPT 17/06
- [[data/README.md]] — Data sources cho reports
- [[operations/README.md]] — Operations dựa trên reports
- [[decisions/README.md]] — Decisions từ report insights
