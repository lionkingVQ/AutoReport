# eUp Operations — Skill Catalog

## Skills theo Role

### Business Owner / CEO / COO
- `/init` - **Khởi tạo toàn bộ hệ thống**: scan raw data → convert → auto-fill templates → đề xuất strategy draft
- `/analyze-strategy` - Phân tích data và đề xuất chiến lược
- `/import-strategy` - Import file chiến lược đã có vào hệ thống
- `/review-strategy` - Review và cập nhật chiến lược định kỳ
- `/cross-team-review` - Review tổng hợp liên team
- `/end-of-period-review` - Review cuối kỳ (tuần/tháng/quý)

### Product Manager
- `/feature-proposal` - Đề xuất tính năng mới (đảm bảo align với strategy)
- `/product-roadmap` - Cập nhật và review roadmap
- `/user-feedback` - Phân tích user feedback
- `/weekly-plan` - Tạo kế hoạch tuần cho product
- `/convert-product-report` - Convert báo cáo sản phẩm sang định dạng chuẩn
- `/product-stage-analysis` - Phân tích giai đoạn sản phẩm (lifecycle stage)
- `/new-product-research` - Nghiên cứu sản phẩm mới (8 giai đoạn P0–P8)

### Marketing Manager
- `/campaign-plan` - Lập kế hoạch campaign marketing
- `/content-calendar` - Tạo content calendar
- `/performance-review` - Review hiệu quả marketing

### Tech Manager
- `/tech-decision` - Đánh giá và document quyết định kỹ thuật
- `/sprint-planning` - Lập sprint planning
- `/incident-review` - Review và document incident

### Design Manager
- `/design-review` - Review design output
- `/design-system-update` - Cập nhật design system

### Sales Manager
- `/pipeline-review` - Review sales pipeline
- `/deal-strategy` - Phân tích và đề xuất chiến lược deal
- `/forecast` - Dự báo doanh thu

### HR Manager
- `/hiring-plan` - Lập kế hoạch tuyển dụng
- `/team-health` - Đánh giá sức khỏe team

### Tất cả Roles
- `/daily-standup` - Cập nhật standup hàng ngày
- `/weekly-plan` - Tạo kế hoạch tuần
- `/monthly-plan` - Tạo kế hoạch tháng
- `/submit-data` - Gửi data vận hành (metrics, số liệu) vào hệ thống
- `/convert-data` - Chuyển đổi file Excel/CSV sang markdown (tự động trigger khi gửi file qua `/submit-data`)
- `/sync-check` - Kiểm tra đề xuất có phù hợp chiến lược không

---

## Brian BA Skills (Personal — `.claude/brian-workspace/skills/`)

### brian-ba-marketing v2.5
- **Trigger**: Khi đọc số tổng, tìm vấn đề/cơ hội, audit performance, review campaign, kiểm tra chất lượng user, phân tích doanh thu, so sánh kênh, phân tích báo cáo tuần/tháng cho Migii/Mazii/HeyJapan/HeyKorea/HeyChina
- **Logic**: Top-down hướng về Revenue + Cross-layer parallel check
- **Agents**: Intake → Triage → Deep-dive (Marketing/Product) → Solution

### metrics-diagnostic v1.0
- **Trigger**: Số liệu giảm, tìm nguyên nhân, validate metrics, chẩn đoán vấn đề, tại sao Revenue/Install/CR/Retention/CPI/ARPU giảm, root cause analysis — kể cả khi chỉ nói "số giảm rồi"
- **Framework**: Validate 2 tầng (Marketing vs Product → drill-down sub-metrics)
- **Agents**: 01-intake-consultant → 02-triage → 03-marketing-deep-dive → 04-product-deep-dive → 05-solution-recommender
- **References**: ecosystem-map, layer1-validation, layer2-validation, principles

### brand-health-positioning v1.0
- **Trigger**: brand health, brand audit, brand equity, brand awareness, brand positioning, định vị thương hiệu, repositioning, perceptual map, brand abuse, fake app, NPS, share of voice — kể cả khi user không nói rõ "brand health"
- **Pipeline**: 01-sentiment-miner → (02-brand-health-analyzer ‖ 03-brand-abuse-detector) → 04-positioning-analyzer → 05-report-writer (.docx output)
- **Agents**: 6 (00-README + 5 agents)
- **References**: brand-abuse-playbook, survey-templates

### monetization v1.3
- **Trigger**: Chiến lược monetize, sub rate thấp, ad_rate/pkg_click_rate, conversion gap, payment failure, pricing theo market, Ghost user, per-product monetization report, upload CSV device data
- **Framework**: 5-tier taxonomy (Diamond/Gold/Silver/Bronze/Ghost) × funnel paywall→purchase_complete
- **Agents**: 01-intake → 02-tier-classifier → 03-funnel-diagnostic → 04-playbook-advisor → 05-priority-actions → 06-report-generator
- **References**: tier-taxonomy, device-benchmark, pricing-architecture, payment-friction, principles, report-template, payment-source
