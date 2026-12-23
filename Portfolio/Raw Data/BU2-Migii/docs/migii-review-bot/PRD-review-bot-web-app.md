# PRD: Migii Review Bot — Web App

**Product:** Migii JLPT Review Reply Bot — Web Dashboard & Operations
**Owner:** Trịnh Khánh Trung (Product Lead)
**Status:** Draft
**Created:** 2026-06-10

---

## 1. Problem Statement

Team Marketing + Product cần theo dõi và phản hồi user reviews trên Google Play + App Store Connect cho Migii JLPT. Hiện tại hệ thống hoạt động qua Google Sheet + Apps Script — chỉ 1-2 người có access, không có dashboard tổng quan, các bộ phận khác không theo dõi được sentiment và themes từ reviews.

**Pain points hiện tại:**
- Chỉ người có access Google Sheet mới dùng được
- Không có dashboard thematic/sentiment cho leadership và cross-functional teams
- Workflow approve/post phụ thuộc vào Sheet UI (khó dùng trên mobile)
- Không filter/search reviews theo tháng, market, rating, scenario
- Không có alert khi có reviews tiêu cực cần xử lý gấp

---

## 2. Users & Personas

### P1: Operator (Helena — Marketing Lead)
- **Goal:** Fetch reviews hàng tuần, review AI drafts, approve/edit replies, post lên stores
- **Frequency:** 1-2 lần/tuần
- **Tech comfort:** Trung bình — quen dùng Google Sheet, cần UI đơn giản

### P2: Reviewer (Marketing team members)
- **Goal:** Xem reviews mới, đọc draft replies, đề xuất chỉnh sửa trước khi post
- **Frequency:** 1-2 lần/tuần
- **Tech comfort:** Thấp-trung bình

### P3: Viewer (Product, CS, Leadership)
- **Goal:** Theo dõi sentiment trends, xem thematic reports, filter reviews theo tháng/market để hiểu user feedback
- **Frequency:** 1-2 lần/tháng (hoặc khi cần)
- **Tech comfort:** Đa dạng

### P4: Admin (Product Lead — trungtk)
- **Goal:** Quản lý config (API keys, templates, brand voice), monitor system health, troubleshoot
- **Frequency:** Ad-hoc
- **Tech comfort:** Cao

---

## 3. Use Cases

### UC-01: Fetch reviews mới
**Actor:** Operator
**Precondition:** Config đã setup (OAuth, JWT, Gemini API key)
**Flow:**
1. Operator mở web app → click "Fetch Now"
2. System fetch reviews 7 ngày gần nhất từ GP + ASC
3. System dedup với reviews đã có
4. System chạy skip rules (S0-S3) cho reviews mới
5. System detect language + gọi Gemini AI draft reply
6. System fallback translate review_vn + draft_vn nếu cần
7. System ghi kết quả vào Sheet + hiển thị trên web
8. Operator thấy toast/notification: "Fetch xong: X mới, Y drafted, Z skipped"

**Alternate:**
- 3a. Gemini quota hết → hiển thị warning, reviews ghi status "error"
- 3b. ASC API error → log error, tiếp tục xử lý GP reviews

### UC-02: Retry errors & fix translations
**Actor:** Operator
**Precondition:** Có reviews với status "error" hoặc review_vn chưa dịch
**Flow:**
1. Operator click "Retry Errors"
2. System quét tất cả rows trong Sheet
3. Rows status=error → gọi lại Gemini draft + translate
4. Rows review_vn chưa dịch → gọi translateToVietnamese
5. System update trực tiếp trên Sheet
6. Hiển thị kết quả: "X errors fixed, Y translations added"

### UC-03: Review và approve draft replies
**Actor:** Operator / Reviewer
**Precondition:** Reviews đã fetch + draft
**Flow:**
1. User mở web app → thấy danh sách reviews pending
2. User click vào 1 review → thấy:
   - Review text gốc + rating + platform + date
   - review_vn (bản dịch tiếng Việt)
   - draft_reply (AI đã gen, bằng ngôn ngữ gốc)
   - draft_vn (bản dịch reply sang VN)
   - scenario + sentiment + confidence
3. User có thể:
   - a. **Approve as-is** → status = "approved"
   - b. **Edit reply** → gõ edited_reply → approve
   - c. **Skip** → để pending, xử lý sau
   - d. **Flag** → đánh dấu cần discussion
4. System ghi thay đổi vào Sheet

### UC-04: Post approved replies lên stores
**Actor:** Operator
**Precondition:** Có reviews với status "approved"
**Flow:**
1. Operator click "Post Approved"
2. System đọc tất cả rows status=approved
3. Với mỗi review:
   - Lấy edited_reply (nếu có) hoặc draft_reply
   - Validate độ dài (GP ≤350, ASC ≤5970)
   - Compress nếu quá dài
   - Post lên store tương ứng (GP via OAuth, ASC via JWT)
4. Update status = "posted" + posted_at timestamp
5. Nếu lỗi → status = "post_error" + error_note
6. Hiển thị kết quả: "X posted, Y errors"

### UC-05: Filter và tìm kiếm reviews
**Actor:** Operator / Reviewer / Viewer
**Flow:**
1. User mở Reviews list
2. User filter theo:
   - Tháng (dropdown hoặc date range)
   - Platform (Google Play / App Store / All)
   - Rating (1★-5★, hoặc range)
   - Status (pending / approved / posted / error / skipped)
   - Market/Language (VN, JP, KR, ID, EN, ZH, ...)
   - Scenario (từ Reply Templates)
   - Sentiment (positive / neutral / negative)
3. User có thể search text trong review_text hoặc review_vn
4. Kết quả hiển thị dạng table, sortable theo cột

### UC-06: Xem Dashboard thematic report
**Actor:** Viewer / Operator / Leadership
**Flow:**
1. User mở Dashboard tab
2. User chọn time range (tuần/tháng/quý)
3. Dashboard hiển thị:
   - **Overview cards:** Total reviews, avg rating, response rate, avg response time
   - **Rating distribution:** Bar chart 1★-5★ theo thời gian
   - **Sentiment trend:** Line chart positive/neutral/negative theo tuần
   - **Top scenarios:** Pie chart hoặc bar chart — scenario nào xuất hiện nhiều nhất
   - **Market breakdown:** Rating + volume per market (VN, JP, KR, ID, EN, ...)
   - **Platform comparison:** GP vs ASC metrics
   - **Keyword cloud:** Từ khóa xuất hiện nhiều trong reviews (từ review_vn)
4. User có thể click vào segment → drill down xem chi tiết reviews

### UC-07: Xem review detail
**Actor:** All users
**Flow:**
1. User click vào 1 review từ list hoặc dashboard
2. Detail view hiển thị:
   - Review metadata: author, date, platform, market, rating
   - Review text gốc + review_vn (side by side nếu khác ngôn ngữ)
   - AI classification: scenario, sentiment, confidence
   - Draft reply + draft_vn
   - Edited reply (nếu có)
   - Status history: pending → approved → posted (timeline)
   - Device info + app version (GP only)

### UC-08: Quản lý config (Admin)
**Actor:** Admin
**Flow:**
1. Admin mở Config tab (protected, chỉ admin thấy)
2. Admin có thể xem/sửa:
   - API keys (Gemini, OAuth, JWT)
   - Reply Templates
   - Brand Voice rules
   - ASO Keywords per market
3. Thay đổi ghi trực tiếp vào Sheet Config/Templates/BrandVoice tabs
4. Admin click "Clear Config Cache" khi cần refresh

### UC-09: Setup auto-fetch (Admin)
**Actor:** Admin
**Flow:**
1. Admin mở Settings → Weekly Trigger
2. Chọn ngày + giờ chạy auto-fetch
3. System tạo Apps Script time-driven trigger
4. Mỗi tuần tự động chạy batchFetchReviews
5. Admin có thể disable trigger

---

## 4. User Stories

### Epic 1: Operations — Fetch & Draft

**US-01: Fetch reviews từ web**
> As an **Operator**, I want to **click Fetch Now trên web app** so that **reviews mới từ GP + ASC được lấy về + AI draft mà không cần mở Google Sheet**.

Acceptance Criteria:
- [ ] Button "Fetch Now" trên web gọi Apps Script API
- [ ] Hiển thị loading state trong khi fetch
- [ ] Kết quả hiện: GP count, ASC count, new, drafted, skipped
- [ ] Nếu Gemini 429 → hiển thị warning rõ ràng
- [ ] Reviews list auto-refresh sau khi fetch xong

**US-02: Retry errors từ web**
> As an **Operator**, I want to **retry errors trực tiếp trên web** so that **reviews bị lỗi draft/translate được fix mà không cần xóa data**.

Acceptance Criteria:
- [ ] Button "Retry Errors" gọi retryErrors API
- [ ] Hiển thị số errors found trước khi chạy
- [ ] Kết quả hiện: X fixed, Y translations added
- [ ] Rows đã fix update trên web realtime

**US-03: Clear config cache từ web**
> As an **Admin**, I want to **clear config cache từ web** so that **không cần mở Apps Script editor khi config thay đổi**.

Acceptance Criteria:
- [ ] Button "Clear Cache" trong admin panel
- [ ] Confirm dialog trước khi clear
- [ ] Toast notification khi xong

### Epic 2: Review & Approve

**US-04: Xem danh sách reviews pending**
> As an **Operator/Reviewer**, I want to **xem list reviews cần approve** so that **biết reviews nào cần xử lý**.

Acceptance Criteria:
- [ ] Default view: reviews status=pending, sorted by date desc
- [ ] Mỗi row hiển thị: platform icon, author, rating (stars), review excerpt, detected lang, scenario badge, status badge
- [ ] Click row → mở detail
- [ ] Badge count pending reviews trên navigation

**US-05: Approve/edit reply**
> As an **Operator**, I want to **approve hoặc edit draft reply trên web** so that **workflow nhanh hơn, có thể làm trên mobile**.

Acceptance Criteria:
- [ ] Detail view hiển thị: review gốc, review_vn, draft_reply, draft_vn
- [ ] Textarea để gõ edited_reply (pre-fill draft_reply)
- [ ] Character counter (GP: /350, ASC: /5970)
- [ ] Buttons: Approve, Edit & Approve, Skip, Flag
- [ ] Approve → ghi vào Sheet → update status
- [ ] Có thể swipe/navigate qua review tiếp theo

**US-06: Bulk approve**
> As an **Operator**, I want to **select nhiều reviews và approve cùng lúc** so that **xử lý nhanh khi nhiều drafts đã OK**.

Acceptance Criteria:
- [ ] Checkbox select trên list view
- [ ] "Approve Selected" button
- [ ] Confirm dialog: "Approve X reviews?"
- [ ] Batch update Sheet

**US-07: Post approved replies**
> As an **Operator**, I want to **post replies đã approve lên stores** so that **users nhận được phản hồi**.

Acceptance Criteria:
- [ ] Button "Post Approved" với count badge
- [ ] Confirm dialog trước khi post
- [ ] Progress indicator: posting 1/5, 2/5...
- [ ] Kết quả: X posted, Y errors (with error details)
- [ ] Status update realtime trên list

### Epic 3: Filter & Search

**US-08: Filter reviews**
> As a **Viewer**, I want to **filter reviews theo tháng, platform, rating, status, market** so that **xem đúng segment tôi quan tâm**.

Acceptance Criteria:
- [ ] Filter bar với dropdowns: Month, Platform, Rating, Status, Market, Scenario, Sentiment
- [ ] Multiple filters combinable (AND logic)
- [ ] URL params reflect filters (shareable link)
- [ ] Result count hiển thị
- [ ] Clear all filters button

**US-09: Search reviews**
> As a **Viewer**, I want to **search text trong reviews** so that **tìm nhanh reviews đề cập topic cụ thể**.

Acceptance Criteria:
- [ ] Search box full-text trên review_text + review_vn
- [ ] Search highlight trên kết quả
- [ ] Debounce 300ms

### Epic 4: Dashboard & Reports

**US-10: Overview dashboard**
> As a **Viewer/Leadership**, I want to **xem dashboard tổng quan** so that **nắm được health của app reviews nhanh chóng**.

Acceptance Criteria:
- [ ] Cards: Total reviews, Avg rating, Response rate (%), Avg response time
- [ ] Time range selector: This week / This month / This quarter / Custom
- [ ] Trend indicators: ▲▼ so với kỳ trước

**US-11: Rating distribution chart**
> As a **Viewer**, I want to **xem phân bổ rating theo thời gian** so that **theo dõi trend rating**.

Acceptance Criteria:
- [ ] Stacked bar chart: 1★-5★ per week/month
- [ ] Hover tooltip: count + percentage
- [ ] Platform filter toggle

**US-12: Sentiment trend**
> As a **Viewer**, I want to **xem xu hướng sentiment** so that **phát hiện sớm khi negative tăng**.

Acceptance Criteria:
- [ ] Line chart: positive/neutral/negative count per week
- [ ] Percentage mode toggle
- [ ] Click data point → drill down to reviews

**US-13: Scenario breakdown**
> As a **Product/CS**, I want to **xem scenario nào xuất hiện nhiều nhất** so that **biết vấn đề lớn nhất cần fix**.

Acceptance Criteria:
- [ ] Horizontal bar chart sorted by count
- [ ] Click scenario → filter reviews list
- [ ] Compare across months

**US-14: Market breakdown**
> As a **Leadership**, I want to **xem rating + volume per market** so that **biết market nào cần chú ý**.

Acceptance Criteria:
- [ ] Table: Market | Count | Avg Rating | Sentiment % | Top Scenario
- [ ] Sortable columns
- [ ] Heatmap color coding (rating)

### Epic 5: Authentication & Permissions

**US-15: Google login**
> As a **User**, I want to **login bằng Google account công ty** so that **chỉ team nội bộ truy cập được**.

Acceptance Criteria:
- [ ] Firebase Auth với Google provider
- [ ] Restrict domain: @eupgroup.net
- [ ] Session persistent (không login lại mỗi lần)

**US-16: Role-based access**
> As an **Admin**, I want to **phân quyền user** so that **chỉ Operator mới post replies, Viewer chỉ xem**.

Acceptance Criteria:
- [ ] Roles: Admin, Operator, Viewer
- [ ] Admin: full access + config
- [ ] Operator: fetch, approve, post, view
- [ ] Viewer: view reviews + dashboard only
- [ ] Role assignment trong Firestore hoặc config

---

## 5. Information Architecture

```
📱 Migii Review Bot
├── 🏠 Dashboard (default)
│   ├── Overview cards
│   ├── Rating distribution
│   ├── Sentiment trend
│   ├── Scenario breakdown
│   └── Market breakdown
├── 📋 Reviews
│   ├── Filter bar
│   ├── Search
│   ├── List view (table)
│   └── Detail view (side panel hoặc modal)
├── ✅ Actions (Operator only)
│   ├── Fetch Now
│   ├── Retry Errors
│   ├── Post Approved
│   └── Status/progress
├── ⚙️ Settings (Admin only)
│   ├── Config viewer
│   ├── Clear cache
│   ├── Weekly trigger on/off
│   └── User roles
└── 👤 Profile
    ├── Login/logout
    └── Role indicator
```

---

## 6. Technical Architecture

```
┌─────────────────────────────────┐
│     Firebase Hosting (SPA)      │
│  React/Vue + Tailwind + Charts  │
│  Firebase Auth (Google login)   │
└──────────────┬──────────────────┘
               │ HTTPS fetch
               ▼
┌─────────────────────────────────┐
│  Apps Script Web App (API)      │
│  doGet(?action=...) → JSON      │
│  doPost(approve/post) → JSON    │
│  Auth: X-Auth header check      │
└──────────────┬──────────────────┘
               │ read/write
               ▼
┌─────────────────────────────────┐
│  Google Sheet (Database)        │
│  7 tabs: Config, Reviews,       │
│  Reply Templates, Brand Voice,  │
│  ASO Master, Skip Log, Analytics│
└─────────────────────────────────┘
               │
    ┌──────────┼──────────┐
    ▼          ▼          ▼
Google Play  App Store   Gemini
  OAuth2    JWT Worker   2.5 Flash
```

---

## 7. API Endpoints (Apps Script doGet/doPost)

| Method | Action | Params | Response | Role |
|---|---|---|---|---|
| GET | `reviews` | month, platform, status, market, limit, offset | JSON array reviews | All |
| GET | `dashboard` | from, to | JSON stats object | All |
| GET | `fetch` | — | JSON result summary | Operator |
| GET | `retry` | — | JSON result summary | Operator |
| GET | `clearCache` | — | JSON ok | Admin |
| POST | `approve` | reviewId, editedReply? | JSON ok | Operator |
| POST | `bulkApprove` | reviewIds[] | JSON ok | Operator |
| POST | `post` | — | JSON result summary | Operator |

---

## 8. Phased Delivery

### Phase 1: API Layer + Basic Web (1 tuần)
- Apps Script doGet/doPost endpoints
- Firebase Hosting + Auth setup
- Reviews list + filter + detail view
- Fetch Now + Retry Errors buttons

### Phase 2: Approve & Post Workflow (3-4 ngày)
- Approve/edit UI
- Bulk approve
- Post approved + progress indicator
- Status badges + notifications

### Phase 3: Dashboard & Reports (1 tuần)
- Overview cards
- Charts: rating distribution, sentiment trend, scenario breakdown
- Market breakdown table
- Time range selector + drill down

### Phase 4: Polish (2-3 ngày)
- Mobile responsive
- Role-based access enforcement
- Error handling + loading states
- URL params for shareable filter links

**Total estimate:** ~3 tuần

---

## 9. Success Metrics

| Metric | Target | Đo bằng |
|---|---|---|
| Response rate | ≥80% reviews có reply trong 7 ngày | Sheet posted_at - review_date |
| Avg response time | ≤3 ngày | Sheet timestamps |
| Team adoption | ≥3 bộ phận xem dashboard/tháng | Firebase Auth logs |
| Draft accept rate | ≥60% approve without edit | Sheet edited_reply empty vs filled |
| Negative review SLA | 100% 1-2★ replied trong 48h | Sheet filter |

---

## 10. Out of Scope (v1)

- Multi-app support (chỉ Migii JLPT, chưa TOPIK/HSK)
- Telegram/Slack notifications
- Auto-approve rules (tất cả cần human review)
- Public-facing review response page
- Review response templates marketplace
- A/B test reply variants

---
## Related Documents
- [[docs/migii-review-bot/SPEC-web-app.md]] — Spec kỹ thuật web app
- [[docs/migii-review-bot/DESIGN.md]] — Design system dashboard
- [[docs/migii-review-bot/WORKFLOW-implementation.md]] — Workflow implementation
