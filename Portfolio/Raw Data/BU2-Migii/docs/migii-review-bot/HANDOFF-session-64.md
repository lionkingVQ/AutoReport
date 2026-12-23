# Handoff — Session 64 (2026-06-13~14)

## Đã hoàn thành

### Review Bot Web App — Spec & Architecture
1. **PRD Interview Flow** (Team B pipeline Bước 1-3):
   - Problem statement, 5 sections interview, user story mapping (22 stories → 3 releases)
   - Quyết định: V1 JLPT only, shared credentials, Firebase Auth, no notification, responsive

2. **SPEC-web-app.md v2** — spec đầy đủ:
   - 25 user stories (US-01 → US-22 + US-07b, US-10b, US-10c, US-10d, US-13b)
   - Reviews page: 2 tabs (Inbox/All Reviews), detail panel actions per status
   - 7 statuses: pending, approved, posted, error, skipped, imported, replied_manual
   - Error handling: Gemini quota message, per-review post errors
   - Import old reviews: mapping iOS/Android fields → Sheet columns
   - Custom date range picker cho Dashboard

3. **DESIGN.md** — replygenius-style design system (colors, typography, 8 components, Chart.js configs)

4. **demo-dashboard.html v4** — interactive prototype:
   - Dashboard + Reviews (Inbox/All tabs) + detail panel per status
   - 1 button Approve (gộp), Mark as Replied, Revert to Pending
   - Scenario filter, pagination, action bar (Fetch/Retry/Export/Post)
   - Custom date range picker

5. **WORKFLOW-implementation.md** — 4 phases, 17 steps + superpowers skills integration

6. **Superpowers installed** — 14 skills vào ~/.claude/skills/ + shared-migii-product/skills/superpowers/

7. **Phase 1 Step 1.1 — Architecture Setup ✅**:
   - `review-bot-web/` scaffolded: React 18 + Vite + Tailwind v4 + Firebase + Chart.js + Lucide
   - 20 source files: config, contexts, hooks, services, utils, UI components, pages
   - Build passing

## Đang làm

### Phase 1 Step 1.2 — Apps Script API Layer
- Cần thêm `doGet()` + `doPost()` vào Code.gs hiện tại
- Endpoints: reviews (filters), review (by id), dashboard, fetch, retry, clearCache, export
- POST: approve, bulkApprove, post, markReplied
- Auth: token param validation

## Files quan trọng

| File | Vai trò |
|---|---|
| `docs/migii-review-bot/SPEC-web-app.md` | Source of truth cho requirements |
| `docs/migii-review-bot/DESIGN.md` | Design system (colors, typography, components) |
| `docs/migii-review-bot/WORKFLOW-implementation.md` | Implementation steps + skills routing |
| `docs/migii-review-bot/demo-dashboard.html` | Interactive prototype |
| `docs/migii-review-bot/Code.gs` | Existing Apps Script (cần thêm API layer) |
| `review-bot-web/` | Frontend project (Step 1.1 done) |

## Key URLs
- Sheet: https://docs.google.com/spreadsheets/d/1xsVIFb84_mXkaDqKyys8LoBsCtw-ofEHvphDsLA-0jc/edit
- Apps Script: https://script.google.com/u/0/home/projects/1nfSV_JeFfXZ02ONomWeqOc5tdqObQngjBm4YX7wX9_XbDgqNXhZcdeHr/edit
- CF Worker: https://migii-asc-jwt-signer.trungtk.workers.dev

## Lưu ý kỹ thuật
- Apps Script Web App **không reliable forward custom headers** → dùng token trong query param/POST body
- POST to Apps Script dùng `Content-Type: text/plain` (không phải application/json) để tránh CORS preflight
- Gemini model: `gemini-2.5-flash-lite` (free 1000 RPD)
- Config cache: LUÔN clear trước Fetch (ASC appId invisible chars)
- Deploy Apps Script: "Manage deployments → Edit → New version" — KHÔNG "New deployment"

---
## Related Documents
- [[docs/migii-review-bot/SPEC-web-app.md]] — Spec kỹ thuật web app
- [[docs/migii-review-bot/HANDOFF-session-65.md]] — Handoff session tiếp theo
- [[docs/migii-review-bot/WORKFLOW-implementation.md]] — Workflow implementation
