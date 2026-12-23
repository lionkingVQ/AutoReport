# Implementation Workflow — Review Bot Web App

**Dùng file này khi code cùng Claude Code.** Mỗi session mới, yêu cầu Claude đọc file này + SPEC-web-app.md để nắm context.

---

## Skills & Agents Integration Map

### Khi nào dùng gì — theo giai đoạn code

```
START TASK
  │
  ├─ Hiểu yêu cầu chưa rõ?
  │   └─ /brainstorming → explore intent + requirements trước khi code
  │
  ├─ Task phức tạp, nhiều bước?
  │   └─ /writing-plans → viết plan chi tiết
  │       └─ /executing-plans → execute plan step-by-step với checkpoints
  │
  ├─ Nhiều tasks độc lập?
  │   └─ /dispatching-parallel-agents → chạy song song
  │       └─ /subagent-driven-development → chia nhỏ + delegate
  │
  ├─ BẮT ĐẦU CODE
  │   ├─ /test-driven-development → viết test TRƯỚC code (Red→Green→Refactor)
  │   ├─ agent `architect` → system design
  │   ├─ skill `ui-ux-pro-max` → UI components
  │   ├─ skill `ui-styling` → Tailwind styling
  │   └─ skill `search-first` → tìm lib/pattern trước khi tự viết
  │
  ├─ GẶP BUG?
  │   └─ /systematic-debugging → diagnose root cause có hệ thống
  │       └─ agent `build-error-resolver` → fix build errors nhanh
  │
  ├─ CODE XONG
  │   ├─ /verification-before-completion → verify TRƯỚC khi claim done
  │   ├─ /requesting-code-review → tự review structured
  │   ├─ agent `code-reviewer` → automated code review
  │   ├─ agent `security-reviewer` → check auth, XSS, injection
  │   └─ /verify skill → test feature hoạt động
  │
  ├─ NHẬN FEEDBACK
  │   └─ /receiving-code-review → evaluate feedback kỹ, không blind apply
  │
  └─ MERGE
      └─ /finishing-a-development-branch → cleanup + merge options
```

### Superpowers skills (mới cài — obra/superpowers)

| Skill | Trigger khi | Cách gọi |
|---|---|---|
| `/brainstorming` | Trước bất kỳ creative work nào — tạo feature, component, UI | "Dùng /brainstorming để explore..." |
| `/writing-plans` | Có spec/requirements, cần plan multi-step trước khi code | "Dùng /writing-plans cho task này" |
| `/executing-plans` | Có plan sẵn, cần execute step-by-step | "Dùng /executing-plans theo plan..." |
| `/dispatching-parallel-agents` | 2+ tasks độc lập có thể chạy song song | "Dispatch parallel: task A + task B" |
| `/subagent-driven-development` | Task lớn cần chia nhỏ cho subagents | "Dùng subagent-driven cho..." |
| `/test-driven-development` | Trước khi viết implementation code | "TDD: viết test trước cho..." |
| `/systematic-debugging` | Gặp bug, test fail, behavior lạ | "Debug systematic: [mô tả bug]" |
| `/verification-before-completion` | Trước khi claim task done | "Verify trước khi commit" |
| `/requesting-code-review` | Code xong, cần review | "Request code review cho..." |
| `/receiving-code-review` | Nhận feedback, cần evaluate | "Evaluate feedback: [feedback]" |
| `/finishing-a-development-branch` | Implementation xong, tests pass | "Finish branch: merge options?" |
| `/using-git-worktrees` | Cần isolation cho feature work | "Setup worktree cho feature X" |
| `/writing-skills` | Tạo/edit skill mới | "Write skill cho..." |

### Existing skills & agents (đã có sẵn)

| Tool | Loại | Dùng khi |
|---|---|---|
| `architect` | Agent | System design, component structure, API design |
| `interface-design` | Agent | Generate UI mockups |
| `ui-ux-pro-max` | Skill | Build UI components, responsive, accessibility |
| `ui-styling` | Skill | Tailwind CSS, shadcn/ui components |
| `soft-skill` | Skill | High-end design patterns, anti-generic |
| `openchart` / `d3js` | Skill | Charts, data visualization |
| `diagram` | Skill | Mermaid diagrams (architecture, flow) |
| `code-reviewer` | Agent | Automated code quality review |
| `security-reviewer` | Agent | Auth, XSS, CORS, injection checks |
| `typescript-reviewer` | Agent | TypeScript/JS specific review |
| `build-error-resolver` | Agent | Fix build/compile errors |
| `performance-optimizer` | Agent | Bundle size, render perf |
| `refactor-cleaner` | Agent | Dead code, duplication cleanup |
| `tdd-guide` | Agent | TDD specialist (overlap với superpowers TDD) |
| `search-first` | Skill | Research libs/patterns trước khi code |
| `santa-method` | Skill | Dual independent review cho output quan trọng |
| `/verify` | Skill | Run app + verify feature works |
| `repo-scan` | Skill | Audit toàn bộ source code |

---

## Cách dùng

Mỗi session code:
```
Đọc docs/migii-review-bot/SPEC-web-app.md và docs/migii-review-bot/WORKFLOW-implementation.md
Tôi đang ở Phase [X], Step [Y]. Tiếp tục.
```

Khi hoàn thành mỗi step, đánh dấu ✅ trong file này để session sau biết progress.

---

## Phase 1: API Layer + Reviews List (~1 tuần)

### Step 1.1 — Architecture Setup
**Yêu cầu Claude:**
```
Dùng agent `architect` để thiết kế project structure cho:
- Firebase Hosting SPA (React + Tailwind + Chart.js)
- Apps Script API layer (doGet/doPost)
- Firebase Auth integration
Tham khảo SPEC Section 4 (Architecture) và Section 5 (API Endpoints).
```
**Output:** Project folder structure, package.json, firebase config
**Status:** [x] Done 2026-06-14 — 20 source files, React+Vite+Tailwind+Firebase+Chart.js

### Step 1.2 — Apps Script API Layer
**Yêu cầu Claude:**
```
Đọc docs/migii-review-bot/Code.gs (backend hiện tại).
Thêm doGet() và doPost() handlers theo SPEC Section 5.
Endpoints cần: reviews (with filters), review (by id), fetch, retry, clearCache.
Auth: check X-Auth-Token header.
```
**Output:** Code.gs updated với API endpoints
**Agent:** Trực tiếp code, sau đó chạy `code-reviewer` agent
**Status:** [x] Done 2026-06-14 — doGet/doPost + 12 API functions + dashboard aggregation + CSV export

### Step 1.3 — Firebase Project Setup
**Yêu cầu Claude:**
```
Setup Firebase project cho web app:
- Firebase Hosting init
- Firebase Auth (Google provider)
- Env-var roles (Firestore ở Datastore mode, không dùng được)
- Deploy config
```
**Lưu ý:** Firestore Datastore mode → dùng VITE_ADMIN_EMAILS/VITE_OPERATOR_EMAILS thay Firestore roles
**Status:** [x] Done 2026-06-14 — Firebase Auth Google enabled, .env created, roles via env-var

### Step 1.4 — Auth & Login Page
**Stories:** US-01, US-03
**Status:** [x] Done 2026-06-14 — Google sign-in, role check, redirect to dashboard

### Step 1.5 — Reviews List Page
**Stories:** US-07, US-08, US-13, US-21
**Status:** [x] Done 2026-06-14 — Inbox/All tabs, 7 filters + search, detail panel with actions per status, pagination, mobile cards

### Step 1.6 — Operations Buttons
**Stories:** US-04, US-05
**Status:** [x] Done 2026-06-14 — Fetch Now, Retry Errors, Post Approved, Export — loading states + toasts

### Step 1.2b — Apps Script Deploy
**Status:** [x] Done 2026-06-14 — Web App deployed, URL: https://script.google.com/macros/s/AKfycbx2Jz6-.../exec, Access: Anyone

### Step 1.7 — Phase 1 Review
**Yêu cầu Claude:**
```
Chạy agent `code-reviewer` review toàn bộ code Phase 1.
Chạy agent `security-reviewer` check auth + API security.
Chạy skill `/verify` để test login → reviews list → fetch → filter.
```
**Status:** [ ]

---

## Phase 2: Approve & Post (~3-4 ngày)

### Step 2.1 — Approve/Edit UI
**Yêu cầu Claude:**
```
Dùng skill `ui-ux-pro-max` để build approve workflow:
- Detail panel: review gốc + review_vn side-by-side
- Draft reply display + draft_vn
- Textarea cho edited_reply, pre-fill draft_reply
- Character counter (GP /350, ASC /5970) — dynamic theo platform
- Buttons: "Approve", "Save & Approve" (khi edit), "Skip"
- Gọi POST approve API → update status → refresh list
```
**Stories:** US-09, US-10
**Status:** [ ]

### Step 2.2 — Post Approved
**Yêu cầu Claude:**
```
Build Post workflow:
- Button "Post Approved (N)" với count badge
- Confirm dialog trước khi post
- Call POST post API → progress indicator (1/5, 2/5...)
- Result summary: X posted, Y errors (show error details expandable)
- Auto-refresh reviews list after post
```
**Story:** US-12
**Status:** [ ]

### Step 2.3 — Admin Role Management
**Yêu cầu Claude:**
```
Build admin panel (admin role only):
- List Firebase users + current role
- Dropdown: admin/operator/viewer
- Save to Firestore users collection
- Only admin can access this page
```
**Story:** US-02
**Status:** [ ]

### Step 2.4 — Phase 2 Review
**Yêu cầu Claude:**
```
Chạy agent `code-reviewer` review Phase 2 code.
Chạy skill `/verify`: login → approve 1 review → post → verify status updated.
```
**Status:** [ ]

---

## Phase 3: Dashboard (~1 tuần)

### Step 3.1 — Dashboard API
**Yêu cầu Claude:**
```
Apps Script: thêm dashboard endpoint.
Aggregate từ Reviews sheet:
- Total reviews, avg rating, response rate, pending count (per time range)
- Rating distribution per week/month
- Sentiment counts per week
- Scenario counts
- Market breakdown (count, avg rating, sentiment %, top scenario)
Hỗ trợ params: from, to (date range)
```
**Status:** [ ]

### Step 3.2 — Overview Cards
**Yêu cầu Claude:**
```
Dùng skill `ui-ux-pro-max` để build dashboard overview:
- 4 cards: Total Reviews, Avg Rating, Response Rate %, Pending Count
- Trend indicator ▲▼ so với kỳ trước (calculated from API)
- Time range selector: This week / This month / This quarter / Custom
- Responsive grid: 4 cols desktop, 2 cols tablet, 1 col mobile
```
**Stories:** US-16, US-21
**Status:** [ ]

### Step 3.3 — Charts
**Yêu cầu Claude:**
```
Build dashboard charts using Chart.js:
1. Rating distribution — stacked bar chart 1★-5★ per week/month (US-17)
2. Sentiment trend — line chart positive/neutral/negative (US-18)
3. Top scenarios — horizontal bar sorted by count (US-19)
4. Market breakdown — table with heatmap coloring (US-20)
Tất cả charts responsive, hover tooltips, consistent color scheme.
```
**Stories:** US-17, US-18, US-19, US-20
**Status:** [ ]

### Step 3.4 — Phase 3 Review
**Yêu cầu Claude:**
```
Chạy agent `code-reviewer` review dashboard code.
Chạy skill `/verify`: load dashboard → verify cards show data → charts render correctly.
```
**Status:** [ ]

---

## Phase 4: Polish (~3-4 ngày)

### Step 4.1 — Bulk Approve + Search + Export
**Yêu cầu Claude:**
```
Build remaining P1 features:
- Bulk approve: checkbox per row + "Approve Selected (N)" button (US-11)
- Full-text search: search box, debounce 300ms, highlight (US-14)
- Export CSV: button downloads filtered reviews as .csv (US-15)
- Clear config cache: confirm dialog + API call (US-06)
```
**Stories:** US-06, US-11, US-14, US-15
**Status:** [ ]

### Step 4.2 — Mobile Polish
**Yêu cầu Claude:**
```
Dùng skill `ui-ux-pro-max` để review + fix responsive:
- Reviews list: table → card layout on mobile
- Approve panel: full-screen on mobile (không side panel)
- Dashboard: charts stack vertically, cards 1-col
- Touch targets ≥44px
- Test trên 375px width (iPhone SE)
```
**Status:** [ ]

### Step 4.3 — Error Handling & Loading States
**Yêu cầu Claude:**
```
Review toàn bộ app, thêm:
- Loading skeletons cho list + dashboard
- Error states với retry button
- Empty states (no reviews found, no pending)
- Toast notifications (success/error/warning)
- API timeout handling (>30s → show warning)
```
**Status:** [ ]

### Step 4.4 — Final Review & Deploy
**Yêu cầu Claude:**
```
1. Chạy agent `code-reviewer` — full codebase review
2. Chạy agent `security-reviewer` — auth, API, XSS, CORS
3. Chạy skill `/verify` — end-to-end test tất cả flows
4. Firebase deploy: `firebase deploy --only hosting`
5. Apps Script deploy: Manage deployments → New version (KHÔNG New deployment)
```
**Lưu ý Deploy Apps Script:** Dùng "Manage deployments → Edit → New version". KHÔNG dùng "New deployment" — URL sẽ thay đổi → web app config phải update.
**Status:** [ ]

---

## Quick Reference: Skills & Agents

| Task | Dùng gì | Cách gọi |
|---|---|---|
| System design | `architect` agent | "Dùng agent architect để..." |
| UI components | `ui-ux-pro-max` skill | "Dùng skill ui-ux-pro-max để..." |
| Tailwind styling | `ui-styling` skill | "Dùng skill ui-styling để..." |
| Charts/viz | `openchart` skill hoặc Chart.js trực tiếp | |
| Code review | `code-reviewer` agent | "Chạy agent code-reviewer review..." |
| Security check | `security-reviewer` agent | "Chạy agent security-reviewer..." |
| Build errors | `build-error-resolver` agent | Auto khi build fail |
| Test feature | `/verify` skill | "Chạy /verify để test..." |
| Generate UI mockup | `interface-design` agent + Stitch MCP | Nếu cần visual trước code |
| Diagram | `diagram` skill | "Tạo diagram cho..." |

---

## Checklist tổng

- [x] Phase 1: API + Reviews List + Auth + Filter + Fetch/Retry
- [x] Phase 2: Approve + Edit + Post + Admin roles
- [x] Phase 3: Dashboard cards + Charts + Insights + Keywords
- [x] Phase 4: Bulk approve + Search + Export + Mobile + Deploy
- [x] Auth hardening: domain restriction, Sheet-based roles, external email support
- [x] Firebase deploy: https://migii-reviews.web.app
- [x] Apps Script deploy: Version 9
- [x] Google Translate thay Gemini cho dịch VN
- [x] Auto-detect store replies on fetch
- [x] Review history tracking (user updates)
- [x] Gemini prompt quality improvements (12 rules)
- [x] Fetch/Retry result modal
- [x] Readme page for operators

---
## Related Documents
- [[docs/migii-review-bot/SPEC-web-app.md]] — Spec kỹ thuật web app
- [[docs/migii-review-bot/PRD-review-bot-web-app.md]] — PRD web app
- [[docs/migii-review-bot/HANDOFF-session-65.md]] — Handoff session 65 (deploy production)
