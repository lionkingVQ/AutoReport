# Operations

Thư mục này chứa kế hoạch vận hành hàng tuần và hàng tháng.

## Cấu trúc

```
operations/
├── weekly/                        # Kế hoạch tuần: YYYY-WXX-[role].md
├── monthly/                       # Kế hoạch tháng: YYYY-MM-[role].md
│   └── marketing/[product]/       #   YYYY-MM-marketing-[product].md
├── quarterly/                     # Kế hoạch quý: YYYY-QX-[role].md
│   └── marketing/[product]/       #   YYYY-QX-[PRODUCT]-marketing.md
├── yearly/                        # Kế hoạch năm: YYYY-[role].md
├── campaigns/                     # Campaign plans: YYYY-MM-[campaign-name].md
├── sprints/                       # Sprint plans: sprint-XX-YYYY-MM-DD.md
└── *.md                           # Roadmap, design system, hiring plan, content calendar (file cấp operations)
```

`[product]` ∈ {`migii-jlpt`, `migii-hsk`, `migii-topik`, `chung`}. Báo cáo/kết quả thực thi KHÔNG đặt ở đây — vào `reports/`.

## Skills liên quan

- `/weekly-plan` - Tạo kế hoạch tuần
- `/monthly-plan` - Tạo kế hoạch tháng
- `/daily-standup` - Cập nhật standup (append vào file tuần)
- `/sprint-planning` - Sprint planning cho tech
- `/campaign-plan` - Campaign plan cho marketing
- `/content-calendar` - Content calendar cho marketing

## Naming Convention

- Tuần: `YYYY-WXX-[role].md` (ví dụ: `2026-W14-product.md`)
- Tháng: `YYYY-MM-[role].md` (ví dụ: `2026-04-marketing.md`)
- Campaign: `YYYY-MM-[campaign-name].md`
- Sprint: `sprint-XX-YYYY-MM-DD.md`

## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Kế hoạch dựa trên strategy
- [[reports/README.md]] — Reports phản ánh kết quả operations
- [[data/README.md]] — Data vận hành input cho kế hoạch
