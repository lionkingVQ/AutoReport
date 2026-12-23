# SPEC: Migii Review Bot — Web App

**Product:** Migii JLPT Review Reply Bot — Web Dashboard & Operations
**Owner:** TrungTK (Product Lead)
**Created:** 2026-06-10
**Status:** Ready for Implementation

---

## 1. Overview

Web app trên Firebase Hosting cho phép team vận hành Review Reply Bot (fetch, draft, approve, post) và theo dõi user sentiment qua dashboard — thay vì dùng Google Sheet trực tiếp.

**Backend:** Apps Script + Google Sheet (giữ nguyên, thêm API layer)
**Frontend:** SPA trên Firebase Hosting (React hoặc Vue + Tailwind)
**Auth:** Firebase Auth (Google login, restrict Firebase JLPT project members)

---

## 2. Key Decisions (từ interview 2026-06-10)

| # | Decision | Rationale |
|---|---|---|
| D1 | V1 chỉ cho JLPT | Focus, đơn giản hóa |
| D2 | Shared credentials (OAuth/JWT dùng chung account TrungTK) | Stores không track ai post, đơn giản nhất |
| D3 | Auth = Firebase JLPT project members | Không cần quản lý user list riêng |
| D4 | Roles: Admin (TrungTK), Operator (TrungTK + ThuyPTT), Viewer (all Firebase members) | Phân quyền đơn giản |
| D5 | Reply Templates / Brand Voice / ASO Keywords không hiển thị trên web | Sửa trực tiếp trên Sheet |
| D6 | Không notification, Operator tự vào check | Giảm complexity |
| D7 | Responsive design (mobile + desktop) | Operator có thể approve trên mobile |
| D8 | Old reviews import thủ công vào Sheet, cần synthetic review_id | Để có data cho thematic dashboard |
| D9 | Initiative riêng Product + Marketing, không nằm trong user-facing roadmap | OKR dual: response rate + app rating |
| D10 | Không cần PRD formal, dùng SPEC file này làm reference cross-session | Trực tiếp code cùng Claude |

---

## 3. Personas & Roles

| Role | Users | Permissions |
|---|---|---|
| **Admin** | TrungTK | Full access + Config + User roles |
| **Operator** | TrungTK, ThuyPTT | Fetch, Retry, Approve, Edit, Post, View, Export |
| **Viewer** | All Firebase JLPT members | View reviews list, Dashboard, Filter, Export CSV |

---

## 3b. Information Architecture

```
📱 Migii Review Bot
├── 🏠 Dashboard (default)
│   ├── Overview cards (total, avg rating, response rate, pending)
│   ├── Rating distribution chart
│   ├── Sentiment trend chart
│   ├── Scenario breakdown
│   ├── Market breakdown table
│   └── Time range selector
├── 📋 Reviews
│   ├── Tab: Inbox (Operator default)
│   │   ├── Status: pending + error + approved only
│   │   ├── Filter bar
│   │   ├── Badge count trên sidebar = pending + error
│   │   └── Click row → detail panel với action buttons
│   └── Tab: All Reviews (Viewer default)
│       ├── Tất cả status: pending, approved, posted, skipped, error, imported
│       ├── Full filter + search
│       ├── Export CSV
│       └── Click row → detail panel (read-only cho posted/imported)
├── ⚙️ Settings (Admin only)
│   ├── User roles management
│   ├── Clear cache
│   └── Weekly trigger on/off
└── 👤 Profile (login/logout)
```

**Sidebar navigation (chỉ navigation, không có action buttons):**
- Dashboard (chart icon)
- Reviews (message icon + badge count pending+error)
- User profile bottom

**Action bar (nằm ở header area trang Reviews, Operator only):**
- Fetch Now, Retry Errors, Post Approved (N), Export CSV
- Cùng hàng, cùng level — tất cả là interactive actions
- Viewer chỉ thấy Export CSV

---

## 4. Architecture

```
┌─────────────────────────────────────┐
│     Firebase Hosting (SPA)          │
│  React/Vue + Tailwind + Chart.js    │
│  Firebase Auth (Google login)       │
│  Role check: Firestore user doc     │
└──────────────┬──────────────────────┘
               │ HTTPS
               ▼
┌─────────────────────────────────────┐
│  Apps Script Web App (API)          │
│  doGet(?action=...) → JSON          │
│  doPost(action, payload) → JSON     │
│  Auth: X-Auth-Token header          │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│  Google Sheet (Database)            │
│  Tabs: Config, Reviews, Reply       │
│  Templates, Brand Voice, ASO Master,│
│  Skip Log, Analytics                │
└──────────────┬──────────────────────┘
               │
    ┌──────────┼──────────┐
    ▼          ▼          ▼
Google Play  App Store   Gemini
  OAuth2    JWT Worker   2.5 Flash Lite
```

---

## 5. API Endpoints (Apps Script)

| Method | Action | Params | Response | Role |
|---|---|---|---|---|
| GET | `reviews` | month, platform, status, rating, market, scenario, sentiment, search, limit, offset | `{reviews: [...], total: N}` | All |
| GET | `review` | id | `{review: {...}}` | All |
| GET | `dashboard` | from, to | `{cards: {...}, charts: {...}}` | All |
| GET | `fetch` | — | `{gp: N, asc: N, new: N, drafted: N, skipped: N}` | Operator |
| GET | `retry` | — | `{fixed: N, translated: N}` | Operator |
| GET | `clearCache` | — | `{ok: true}` | Admin |
| GET | `export` | (same filters as reviews) | CSV file | All |
| POST | `approve` | `{reviewId, editedReply?}` | `{ok: true}` | Operator |
| POST | `bulkApprove` | `{reviewIds: [...]}` | `{ok: true, count: N}` | Operator |
| POST | `post` | — | `{posted: N, errors: N, details: [...]}` | Operator |

---

## 6. User Stories

### Epic 1: Auth & Access (P0)

| ID | Story | Acceptance Criteria |
|---|---|---|
| US-01 | Login bằng Google account có quyền Firebase JLPT | Google sign-in popup → redirect to dashboard; reject nếu không có quyền |
| US-02 | Admin phân quyền Operator/Viewer | Admin panel: list users + role dropdown; lưu Firestore |
| US-03 | Viewer không thấy action buttons (Fetch, Approve, Post) | Role check render conditional; API reject nếu role sai |

### Epic 2: Operations — Operator only (P0)

| ID | Story | Acceptance Criteria |
|---|---|---|
| US-04 | Fetch Now — trigger fetch GP+ASC 7 ngày | Button → loading → result toast (GP: X, ASC: Y, new: Z, drafted: W); reviews list refresh |
| US-05 | Retry Errors — fix error rows + thiếu dịch | Button → loading → result toast (X fixed, Y translated); affected rows update |
| US-06 | Clear Config Cache (P1) | Confirm dialog → toast "Cache cleared" |

### Epic 3: Review & Reply — Operator only (P0)

**Reviews page có 2 tabs:**
- **Inbox** (default cho Operator): chỉ hiện status = pending + error + approved (actionable). Sidebar badge count = pending + error.
- **All Reviews** (default cho Viewer): toàn bộ reviews bao gồm posted, skipped, imported. Data source cho Dashboard.

| ID | Story | Acceptance Criteria |
|---|---|---|
| US-07 | Xem Inbox — reviews cần action | Tab "Inbox" default: status=pending+error+approved, sort date desc; columns: platform, author, rating★, review excerpt, lang, scenario badge, status badge; Sidebar badge count = pending+error |
| US-07b | Xem All Reviews — toàn bộ lưu trữ | Tab "All Reviews": tất cả status (pending, approved, posted, skipped, error, imported), sort date desc; same columns + posted_at; Viewer default tab |
| US-08 | Xem detail review — actions theo status | Side panel hiển thị tất cả trường bên dưới. **Actions thay đổi theo status.** |

**Detail panel hiển thị (tất cả status):**

| Section | Trường | Ghi chú |
|---|---|---|
| Header | Platform, Author, Rating★, Date, Status badge | Luôn hiện |
| Classification | Scenario badge, Sentiment badge, Confidence score | Trống nếu imported/skipped |
| Original Review | review_text (ngôn ngữ gốc) + detected_lang label | Luôn hiện |
| Vietnamese Translation | review_vn | Ẩn nếu lang=vi hoặc trống |
| AI Draft Reply | draft_reply (ngôn ngữ reply) | Ẩn nếu trống |
| Draft Reply VN | draft_vn | Ẩn nếu lang=vi hoặc trống |
| Edited Reply | edited_reply (nếu Operator đã sửa trước post) | Chỉ hiện nếu khác draft_reply |
| **Posted Reply** | edited_reply hoặc draft_reply (reply thực tế đã post) | **Chỉ hiện khi status=posted**, highlight box |
| **Posted At** | posted_at timestamp | **Chỉ hiện khi status=posted** |
| Device Info | device_info, app_version | Chỉ GP, ẩn nếu trống |
| Error Note | error_note | Chỉ hiện khi status=error |

**Detail panel actions theo status:**

| Status | Actions hiển thị | Ghi chú |
|---|---|---|
| **pending** | Approve, Edit & Approve, Skip | Có textarea edit + char counter |
| **approved** | Edit Reply (sửa trước post), Revert to Pending, Skip | Cho phép sửa lại trước khi post |
| **posted** | View Posted Reply (read-only), posted_at timestamp | Không có action, chỉ xem |
| **error** | Retry This Review, Skip | Retry 1 review đơn lẻ |
| **skipped** | (read-only) — hiện skip reason | Không cần action |
| **imported** | (read-only) — historical data | Không cần action |
| **replied_manual** | "Marked as replied" + note | Khi Operator đã reply trực tiếp trên store |

| ID | Story | Acceptance Criteria |
|---|---|---|
| US-09 | Approve reply | Một button "Approve" duy nhất — luôn lấy nội dung hiện tại trong textarea (dù user sửa hay không). Nếu textarea khác draft gốc → ghi vào edited_reply. Status=approved |
| US-10 | Edit reply trước approve | Textarea pre-filled draft_reply, char counter (GP /350, ASC /5970). User sửa trực tiếp trong textarea → click Approve |
| US-10b | Edit approved reply trước khi post | Với reviews status=approved: cho phép mở textarea sửa lại, "Update Reply" button |
| US-10c | Revert approved → pending | Button "Revert to Pending" cho reviews status=approved nếu cần xem xét lại |
| US-10d | Mark as Replied (manual) | Button "Mark as Replied" cho pending/error reviews khi Operator đã reply trực tiếp trên store (bypass bot). Optional note field. Status → `replied_manual` | P0 |
| US-11 | Bulk approve (P1) | Checkbox per row, "Approve Selected (N)" button, confirm dialog |
| US-12 | Post Approved | Button "Post (N)" → confirm → progress bar (1/5, 2/5...) → result: X posted, Y errors; posted reviews chuyển sang All Reviews tab |

### Epic 4: Filter, Search & Export — All users (P0/P1)

Filters áp dụng trên cả 2 tabs (Inbox filter subset, All Reviews filter toàn bộ).

| ID | Story | Acceptance Criteria | Priority |
|---|---|---|---|
| US-13 | Filter reviews theo tháng, platform, rating, status, market, **scenario**, sentiment | Filter bar combinable (AND); URL params reflect state (shareable); result count; áp dụng trên tab hiện tại; **scenario dropdown lấy unique values từ data** | P0 |
| US-13b | Phân trang reviews list | 20 reviews/page; Previous/Next buttons; "Showing 1-20 of 87"; áp dụng cả Inbox và All Reviews | P0 |
| US-14 | Full-text search review text + review_vn | Search box, debounce 300ms, highlight matches | P1 |
| US-15 | Export CSV theo filter | Button "Export CSV" → download file với filtered rows từ tab hiện tại | P1 |

### Epic 5: Dashboard — All users (P0/P1)

| ID | Story | Acceptance Criteria | Priority |
|---|---|---|---|
| US-16 | Overview cards | Total reviews, Avg rating, Response rate %, Pending count; trend indicator ▲▼ vs kỳ trước | P0 |
| US-17 | Rating distribution chart | Stacked bar 1★-5★ per week/month; hover tooltip; platform toggle | P0 |
| US-18 | Sentiment trend | Line chart positive/neutral/negative per week; percentage toggle | P1 |
| US-19 | Top scenarios breakdown | Horizontal bar sorted by count; click → filter reviews | P1 |
| US-20 | Market breakdown table | Market, Count, Avg Rating, Sentiment %, Top Scenario; sortable, heatmap coloring | P1 |
| US-21 | Time range selector | Presets: 7 days / 30 days / 3 months + **Custom date range picker** (from–to date inputs). Default: 30 days. Apply cho cả dashboard charts + metric cards | P0 |
| US-22 | Click chart segment → drill down (P2) | Click bar/line point → navigate to reviews list with filter applied | P2 |

### Epic 6: Error Handling (P0)

**Fetch Now — error scenarios:**

| Error | Hiển thị cho user | Ghi chú |
|---|---|---|
| GP OAuth token expired | ⚠ "Google Play: OAuth token expired. Admin cần re-authorize." + link hướng dẫn | Chỉ Admin fix được |
| ASC JWT Worker error | ⚠ "App Store: JWT Worker error — [error message]" | Check CF Worker status |
| ASC Invalid appid | ⚠ "App Store: Invalid App ID. Chạy Clear Config Cache rồi thử lại." | Config cache issue |
| **Gemini 429 quota** | ⚠ "Gemini API quota hết (model: gemini-2.5-flash-lite, free tier: 1,000 RPD). X reviews đã fetch nhưng chưa có AI draft. Chạy Retry Errors khi quota reset (midnight Pacific = ~2PM VN)." | **Hiện rõ model + quota limit + thời gian reset + hướng dẫn retry** |
| Gemini other error | ⚠ "Gemini API error: [message]. X reviews chưa có draft." | |
| Network error | ⚠ "Không thể kết nối server. Kiểm tra mạng và thử lại." | |

**Fetch result toast — luôn hiển thị đầy đủ:**
```
✓ Fetch complete
GP: 5 | ASC: 3 | New: 8 | Drafted: 6 | Skipped: 2
⚠ Gemini quota hit 3 lần — 2 reviews chưa có draft. Chạy Retry Errors sau khi quota reset.
```

**Post Approved — error scenarios:**

| Error | Hiển thị cho user |
|---|---|
| GP post failed (specific review) | Row hiện ❌ + error message. Các review khác vẫn post tiếp. |
| ASC post failed | Tương tự — per-review error, không stop batch |
| Reply quá dài (sau compress) | ⚠ "Reply cho [author] quá dài ([length]/[max] chars). Sửa reply ngắn hơn." |
| All posted successfully | ✓ "X replies posted successfully!" |

**Post result — hiện chi tiết per review:**
```
Posting replies...  3/5
├── ✓ Rina S. — posted to Google Play
├── ✓ Budi P. — posted to Google Play
├── ✓ JapanLover_TW — posted to App Store
├── ❌ CrashTester — Error: reply too long (372/350 chars)
└── ⏳ 小明学日语 — posting...
```

**Retry Errors — result:**
```
✓ Retry complete
├── 3 errors fixed (AI draft generated)
├── 2 translations added (ID→VN, ZH→VN)
└── ⚠ 1 review vẫn error: Gemini quota — retry lại sau 2PM VN
```

---

## 7. Data: Import Old Reviews

Khi paste old reviews vào Sheet tab Reviews:

| Cột | Bắt buộc | Format | Ghi chú |
|---|---|---|---|
| Cột | Bắt buộc | Format | Ghi chú |
|---|---|---|---|
| A: review_id | ✅ | `imported_[platform]_[YYYYMMDD]_[NNN]` | Phải unique, dùng formula gen |
| B: platform | ✅ | `google_play` hoặc `app_store` | |
| C: review_date | ✅ | `YYYY-MM-DD` hoặc Date | |
| D: author | Nên có | Text | |
| E: rating | ✅ | 1-5 | |
| F: review_text | ✅ | Text gốc | iOS: ghép `Tiêu đề — Review` thành 1 text |
| G: review_vn | Nên có | Text tiếng Việt | Nếu trống → Retry Errors sẽ dịch |
| H: detected_lang | Nên có | `vi`, `en`, `id`, `ja`, `ko`, `zh`... | Android "Ngôn ngữ app" ≈ gần đúng, không chính xác 100% |
| I-M | Optional | | Scenario, sentiment, draft — bỏ trống OK |
| N: status | ✅ | `imported` | Tránh bot cố post |
| Q: device_info | Optional | Text | Android: ghép `Thiết bị (Android XX)` |
| R: app_version | Optional | Text | |
| **U: country** | **Nên có** | `VN`, `JP`, `KR`, `ID`, `US`, `TW`... | **Cột mới — quan trọng cho market breakdown dashboard. iOS có "Quốc gia", Android derive từ language** |

**Cột U: country — CẦN THÊM vào Sheet structure:**
- Import iOS: lấy trực tiếp từ "Quốc gia"
- Import Android: derive từ "Ngôn ngữ app" (id→ID, vi→VN, ja→JP, ko→KR, zh→TW, en→US)
- Fetch mới: derive từ detected_lang qua `langToMarket()` trong script
- Dashboard Market Breakdown đọc từ cột này thay vì derive từ lang

Formula gen review_id (paste vào A2, kéo xuống):
```
="imported_"&B2&"_"&TEXT(C2,"YYYYMMDD")&"_"&TEXT(ROW()-1,"000")
```

**Import KHÔNG ảnh hưởng fetch mới:**
- Fetch dùng `appendRow` (thêm cuối Sheet)
- Dedup check `review_id`: imported dùng prefix `imported_*`, fetch dùng `gp_*`/`asc_*` → không trùng
- **Không ghi đè, không mất data cũ**

---

## 8. Phased Delivery

### Phase 1: API Layer + Reviews List (P0 core)
**Stories:** US-01, US-03, US-04, US-05, US-07, US-08, US-13, US-21
**Scope:**
- Apps Script: doGet/doPost endpoints với auth check
- Firebase: project setup, Auth, Hosting
- Web: Login, Reviews list + filter + detail view
- Web: Fetch Now + Retry Errors buttons
**Estimate:** ~1 tuần

### Phase 2: Approve & Post (P0 workflow)
**Stories:** US-02, US-09, US-10, US-12
**Scope:**
- Web: Approve/edit UI, Post workflow + progress
- Apps Script: approve + post endpoints
- Admin: role management panel
**Estimate:** 3-4 ngày

### Phase 3: Dashboard (P0 + P1 charts)
**Stories:** US-16, US-17, US-18, US-19, US-20
**Scope:**
- Web: Dashboard page với cards + charts (Chart.js)
- Apps Script: dashboard endpoint aggregate data
**Estimate:** ~1 tuần

### Phase 4: Polish (P1 + P2)
**Stories:** US-06, US-11, US-14, US-15, US-22
**Scope:**
- Bulk approve, search, CSV export
- Clear cache, drill-down

### Backlog: v1.1 (sau MVP)
- **User reply tracking:** Fetch detect review updated (GP `lastModified` khác) → update row thay vì skip. Thêm cột `user_reply` + `user_reply_date` nếu user reply lại developer comment.
- **Multi-app support:** Mở rộng cho TOPIK, HSK (thêm app selector)
- Mobile responsive polish
- Error handling + loading states
**Estimate:** 3-4 ngày

---

## 9. Non-Functional Requirements

| Requirement | Target |
|---|---|
| Page load | <3s initial, <1s navigation |
| API response | <5s for reviews list, <30s for fetch/retry |
| Auth | Firebase Auth, Google provider only |
| Browser support | Chrome, Safari, Edge (latest) |
| Mobile | Responsive, touch-friendly approve workflow |
| Security | HTTPS only, API auth header, role-based access |
| Data | Sheet = source of truth, web reads/writes via API |

---
## Related Documents
- [[docs/migii-review-bot/PRD-review-bot-web-app.md]] — PRD web app
- [[docs/migii-review-bot/DESIGN.md]] — Design system dashboard
- [[docs/migii-review-bot/WORKFLOW-implementation.md]] — Workflow implementation
- [[review-bot-web/README.md]] — Quy trình operator
