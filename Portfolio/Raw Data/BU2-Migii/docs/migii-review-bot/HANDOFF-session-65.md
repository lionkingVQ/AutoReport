# Handoff — Session 65 (2026-06-14~17)

## Tổng kết

Hoàn thành toàn bộ 4 phases + deploy production. Review Bot Web App live tại **https://migii-reviews.web.app**.

## Đã hoàn thành

### Phase 1-4: Full Implementation
- **25/25 user stories** implemented
- React 18 + Vite + Tailwind v4 + Chart.js + Firebase Auth
- Code splitting: Dashboard lazy loaded (initial bundle 343KB)

### Auth & Phân quyền
- Firebase Auth Google login, domain restriction (@eupgroup.net)
- Sheet-based role management (tab "Users") — Admin đổi role trên Settings page
- External email: Admin thêm trên Settings → user login được ngay (không cần rebuild)
- Login redirect về URL gốc sau sign-in

### Reviews Page
- Inbox/All tabs, 9 filters (search, month, platform, rating, status, market, scenario, keyword, sentiment)
- Detail modal centered, actions theo status + role (Operator only)
- Bulk approve: checkbox + "Approve Selected (N)"
- Skip/Revert API endpoints
- Export CSV client-side
- Mobile: hamburger menu, card layout, responsive filters

### Dashboard
- Platform filter (All/Android/iOS) + date range + Apply
- 4 metric cards, Rating chart, Sentiment gauge + trend line
- Market Breakdown, Top Scenarios tables
- Review Insights: Strengths / Weaknesses / Emerging (keyword-driven)
- Keyword Sentiment Analysis table + drill-down to Reviews
- Sentiment derived from rating for imported reviews (no Gemini data)

### Backend (Code.gs v9)
- 18 API endpoints (GET: reviews, review, dashboard, fetch, retry, clearCache, export, getRole, getUsers | POST: approve, bulkApprove, post, markReplied, skip, revert, setRole)
- Google Translate (free) thay Gemini cho dịch VN → tiết kiệm 40% tokens
- Gemini prompt 12 rules: email migii@eupgroup.net, no rating requests, acknowledge specific issues, vary replies
- Auto-detect store replies on fetch → sync replied_manual
- Review history tracking: detect user updates, store previous versions in column U (history_json)
- retryErrors function: fix error reviews + missing translations

### Data
- 308+ reviews trong Sheet (295 imported Jan-Jun 2026 + bot-fetched)
- Demo HTML updated với 295 real reviews + dynamic dashboard + keyword drill-down + history timeline

### Infrastructure
- Firebase Hosting: migii-reviews.web.app (domain authorized)
- Apps Script: Version 9 deployed (same URL, Edit → New version)
- Sheet tabs: Config, Reviews (21 cols A-U), Reply Templates, Brand Voice (28 rules), ASO Master, Skip Log, Analytics, Users

## Files quan trọng

| File | Vai trò |
|---|---|
| `review-bot-web/` | Frontend source (React SPA) |
| `review-bot-web/README.md` | Operator guide (dưới 200 chữ) |
| `docs/migii-review-bot/Code.gs` | Apps Script backend (v9) |
| `docs/migii-review-bot/SPEC-web-app.md` | Requirements spec |
| `docs/migii-review-bot/demo-dashboard.html` | Interactive prototype (295 reviews) |
| `docs/migii-review-bot/WORKFLOW-implementation.md` | Progress tracking |

## Key URLs

| Resource | URL |
|---|---|
| **Web App** | https://migii-reviews.web.app |
| **Sheet** | https://docs.google.com/spreadsheets/d/1xsVIFb84_mXkaDqKyys8LoBsCtw-ofEHvphDsLA-0jc/edit |
| **Apps Script** | https://script.google.com/u/0/home/projects/1nfSV_JeFfXZ02ONomWeqOc5tdqObQngjBm4YX7wX9_XbDgqNXhZcdeHr/edit |
| **CF Worker** | https://migii-asc-jwt-signer.trungtk.workers.dev |

## Lưu ý kỹ thuật

- POST to Apps Script dùng `Content-Type: text/plain` (tránh CORS preflight)
- Gemini model: `gemini-2.5-flash-lite` (free 1000 RPD, reset midnight Pacific = 2PM VN)
- Deploy Apps Script: "Manage deployments → Edit → New version" — KHÔNG "New deployment"
- `.env` chứa Firebase keys + admin emails — KHÔNG push lên git
- Sheet column U: `history_json` — JSON array of previous review versions

## Backlog v1.1

- Multi-app support (TOPIK, HSK)
- Weekly trigger auto-fetch
- Notification khi có reviews mới
- Loading skeletons
- Search highlight matches

---
## Related Documents
- [[docs/migii-review-bot/HANDOFF-session-64.md]] — Handoff session trước
- [[docs/migii-review-bot/WORKFLOW-implementation.md]] — Workflow implementation
- [[review-bot-web/README.md]] — Quy trình operator
