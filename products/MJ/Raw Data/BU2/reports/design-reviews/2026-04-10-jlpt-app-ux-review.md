---
date: 2026-04-10
product: Migii JLPT
figma_file: jZzemvckKgePVdsTBE2U9A
figma_url: https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/
reviewer: Claude Code (Design Review + Figma MCP)
scope: Full app UX/UI review — 42 Figma pages, 16 sections reviewed
strategy_ref: STRATEGY_4M_2026-2028.md v2.4
---

# Design Review: Migii JLPT — Full App UX/UI Audit

## Executive Summary

| Metric | Giá trị |
|--------|---------|
| **Tổng findings** | **47** (12 Must Fix, 19 Should Fix, 16 Nice to Have) |
| **Figma pages** | 42 pages, 22 pages có design content, 20 pages trống/separator |
| **Flows reviewed** | 13/16 flows (3 flows thiếu design: Dictionary, Settings, Beginner Mode) |
| **Overall assessment** | ⚠️ **Approved with changes** |
| **Design gaps** | 3 flows hoàn toàn không có Figma design |
| **Dark mode coverage** | ~40% screens có dark mode variant |
| **Strategy alignment** | 🟡 Partially aligned — retention UX chưa tối ưu cho D30 target 3% |

### Key Strategic Impact

| Metric đang 🔴 | Root cause từ UX | Impact ước tính nếu fix |
|----------------|------------------|-------------------------|
| **D30 = 1.84%** (target 3%) | Onboarding dài, Home quá tải, thiếu daily engagement hook | +0.5-1% D30 |
| **TOS = 11.6 phút** (target 18) | Practice flow thiếu progressive engagement, dead-end sau kết quả | +3-5 phút TOS |
| **CR = 1.92%** (target 2.5%) | Paywall transition đột ngột, Premium page quá dài | +0.3-0.5% CR |

---

## 1. Design System Assessment

### 1.1 Visual Identity

| Element | Đánh giá | Ghi chú |
|---------|----------|---------|
| **Primary Color** | 🟢 Consistent | Teal/mint green (`#2CC5B4` range) — nhận diện rõ |
| **Mascot** | 🟢 Strong | Nhân vật rùa Migii xuất hiện xuyên suốt, tạo personality |
| **Typography** | 🟡 Mixed | Có nơi dùng system font, có nơi custom — chưa thống nhất |
| **Spacing** | 🟡 Inconsistent | Padding/margin khác nhau giữa các sections |
| **Dark mode** | 🔴 Incomplete | Chỉ ~40% screens có dark variant, phần lớn practice thiếu |
| **Icon system** | 🟡 Mixed | Tab bar icons consistent, nhưng feature icons style khác nhau |

### 1.2 Component Library

| Component | Status | Issue |
|-----------|--------|-------|
| Button (Primary) | ✅ Consistent | Teal filled, rounded corners |
| Button (Secondary) | 🟡 Varies | Có nơi outline, có nơi ghost, có nơi text-only |
| Card | 🟡 Mixed | Home cards ≠ Practice cards ≠ Payment cards |
| Navigation Bar | ✅ Consistent | Teal header với back arrow |
| Tab Bar | ✅ Consistent | 5 tabs, icon + label |
| Modal/Popup | 🟡 Mixed | Paywall popup ≠ explanation popup ≠ settings popup |
| Input fields | ✅ OK | Standard design across forms |
| Progress indicators | 🟡 Mixed | Multiple styles: linear, circular, percentage text |

### 1.3 Design System Verdict

> **Should Fix:** Cần design system audit toàn diện. Hiện tại component library tồn tại (`In-file Components` page — node `51:7363`) nhưng **page trống** (0 children). Components nằm rải rác trong từng page. Cần consolidate thành shared library.

---

## 2. Flow-by-Flow Reviews

---

### 2.1 Onboarding Flow

**Figma:** Page `0:1` — Section `46:6829` (Đăng nhập), `67:11159` (Đăng ký)
**Screens reviewed:** ~40+ screens (full Đăng nhập section + Đăng ký + Hỗ trợ + Quên mật khẩu)

#### Brand Consistency
- [x] Typography theo brand — teal header, white cards
- [x] Mascot presence — nhân vật rùa xuất hiện ở intro screens
- [ ] Visual style — mix giữa illustration style và flat UI
- [x] Color palette — consistent teal/white/dark

#### UX Quality
- [ ] **User flow logic** — 🔴 **Quá dài**: 8+ screens trước khi vào app (iOS). Nhiều pathway: Google/Apple/Email/Bỏ qua. Flow arrows cho thấy ≥4 branches
- [ ] **Error states** — 🟡 Có "Lỗi" section nhưng chỉ 2 screens, không rõ context
- [ ] **Loading states** — 🔴 Không thấy loading state design nào
- [ ] **Empty states** — 🔴 Không có empty state design
- [x] **Accessibility** — Touch targets OK (buttons full-width)

#### Strategy Alignment
- **Target user:** Người học JLPT 8 nước → OK, chọn ngôn ngữ ngay đầu
- **D30 impact:** 🔴 Onboarding dài = drop-off cao = ảnh hưởng D1 (hiện 19.85%, target 35%)

#### Findings

##### Must Fix (Blocking)
1. **MF-OB-01: Onboarding quá dài (8+ steps)** — User phải chọn ngôn ngữ → xem 4 intro slides → đăng nhập/đăng ký → chọn level → mới vào app. Target: giảm xuống ≤4 steps. Benchmark: Duolingo 3 steps (chọn ngôn ngữ → mục tiêu → bắt đầu).
2. **MF-OB-02: Thiếu loading & empty states** — Không có design cho skeleton screens, shimmer loading, hoặc empty states khi lần đầu vào app. Cần bổ sung cho: Practice tab (chưa có data), History (chưa thi), Saved items (chưa lưu).

##### Should Fix (Important)
3. **SF-OB-01: "Bỏ qua đăng nhập" flow không rõ** — Có nút "Bỏ qua đăng nhập" nhưng không thấy flow sau đó xử lý data sync thế nào khi user quyết định đăng nhập sau
4. **SF-OB-02: Đăng ký flow phức tạp** — 9393px width section → nhiều screens cho việc tạo account. Cần simplify, ưu tiên social login (Google/Apple) lên đầu

##### Nice to Have
5. **NH-OB-01: Personalization trong onboarding** — Sau chọn level, hỏi thêm 1-2 câu: mục tiêu (thi kỳ nào?), thời gian ôn (bao lâu?) → personalize Home ngay từ đầu

---

### 2.2 Home Screen

**Figma:** Page `3723:35961` — Section `3747:26150` (Home)
**Screens reviewed:** 5 states (first open, premium, free, login prompt, recent history)

#### Brand Consistency
- [x] Mascot prominent — teal/green header area
- [x] Brand colors consistent
- [ ] Banner promotions — quá lớn, chiếm ~25% viewport

#### UX Quality
- [ ] **Information density** — 🔴 Quá nhiều elements: banner + 4 skills + 8 features + đề xuất + lịch sử + ghi chú + "Đã lưu" (6 counters = 0) → overwhelming
- [x] **Tab bar** — 5 tabs clear: Luyện tập, Lộ trình, Thi, Nâng cấp, Cài đặt
- [ ] **Feature discoverability** — 🟡 "Tính năng khác" section có 8 items với "NEW" badges → chưa rõ hierarchy
- [ ] **Scroll depth** — 🔴 Rất nhiều content below fold, user có thể không discover

#### Strategy Alignment
- **TOS impact:** Home không guide user vào hành trình học, chỉ show danh sách features
- **D30 impact:** Thiếu daily engagement hook (Daily Mission, Streak — đúng như strategy Trục 0 note)

#### Findings

##### Must Fix (Blocking)
6. **MF-HO-01: Home quá tải thông tin** — 6+ sections visible, user mới không biết bắt đầu từ đâu. Cần: (a) Giảm bớt sections visible mặc định, (b) Hero section = suggested next action ("Tiếp tục luyện N3 Ngữ pháp"), (c) Collapse "Đã lưu" khi tất cả = 0
7. **MF-HO-02: Thiếu Daily Engagement Hook** — Không có Daily Mission/Streak/Progress bar theo ngày. Đây là gap vs Strategy Trục 0 (Retention Infrastructure). Design cần bổ sung: daily goal widget, streak counter, progress ring.

##### Should Fix (Important)
8. **SF-HO-01: Banner quảng cáo chiếm quá nhiều space** — Banner promotion 665K chiếm ~25% viewport đầu tiên. User thấy quảng cáo trước content học → negative impression. Đề xuất: thu nhỏ hoặc chuyển thành floating banner
9. **SF-HO-02: "Đã lưu" section show 0/0/0/0** — Khi user mới chưa có data, show 4 ô đều = 0 tạo empty feeling. Cần empty state hoặc ẩn khi chưa có data

##### Nice to Have
10. **NH-HO-01: Personalized greeting** — "Chào [tên], hôm nay ôn gì nhỉ?" thay vì banner static

---

### 2.3 Payment Flow

**Figma:** Page `3860:25630` — Section `4147:28892` (Thanh toán)
**Screens reviewed:** ~15 screens (QR, chuyển khoản, multi-country, Apple Pay)

#### Brand Consistency
- [x] Teal header maintained
- [ ] Red/green accent colors cho payment — khác với brand palette
- [ ] Payment screens text-heavy — thiếu visual hierarchy

#### UX Quality
- [x] **Multi-payment methods** — Chuyển khoản QR + Apple Pay + Apple Store → đa dạng
- [x] **Multi-country** — VN, ID, TH, KR, JP, MY pricing → good localization
- [ ] **Information clarity** — 🟡 Payment detail screens rất text-heavy (chi tiết thanh toán, voucher, giảm giá, tổng cộng)
- [ ] **Trust signals** — 🔴 Thiếu trust badges, security icons, guarantee mentions

#### Strategy Alignment
- **CR impact:** Payment flow là bước cuối conversion → mỗi % drop ở đây = revenue mất
- **ARPU:** Multi-country pricing OK, A/B test giá +10% đã thành công

#### Findings

##### Must Fix (Blocking)
11. **MF-PA-01: Thiếu trust signals** — Màn thanh toán không có: security badge, money-back guarantee icon, encrypted payment indicator. Đặc biệt quan trọng cho thị trường ID/TH/MM (trust-sensitive markets)

##### Should Fix (Important)
12. **SF-PA-01: Payment screens quá text-heavy** — Chi tiết thanh toán trông như invoice hơn là checkout UX. Cần: visual hierarchy (giá lớn, details nhỏ), progress indicator (Step 1/2/3), CTA nổi bật hơn
13. **SF-PA-02: QR payment flow phức tạp** — QR → nhập thông tin → chờ xác nhận → nhiều bước manual. Xem xét auto-verify sau khi chuyển khoản

##### Nice to Have
14. **NH-PA-01: Countdown urgency** — "Ưu đãi còn X giờ" đã có trên banner nhưng không trên payment screen

---

### 2.4 Premium / Upsell Page

**Figma:** Page `6530:32564` — Section `6759:24984`
**Screens reviewed:** Full premium landing page (dark theme)

#### Brand Consistency
- [x] Mascot prominent — rùa premium với vương miện
- [x] Dark theme cho premium — tạo premium feel
- [ ] Rất dài (3258px height) — scroll nhiều

#### UX Quality
- [x] **Feature comparison** — FREE vs Premium table rõ ràng
- [x] **Social proof** — "100,000+ học viên"
- [x] **FAQ section** — Giải đáp thắc mắc
- [ ] **CTA visibility** — 🟡 CTA "Bắt đầu dùng thử miễn phí 7 ngày" ở bottom — user phải scroll rất xa mới thấy
- [ ] **Pricing clarity** — 🟡 Giá 620K nhưng gói 3 tháng/1 năm chưa so sánh trực quan

#### Strategy Alignment
- **CR:** Premium page phải convert tốt cho CASH COW. Free trial 7 ngày = good hook

#### Findings

##### Should Fix (Important)
15. **SF-PR-01: CTA bị chìm ở bottom** — Page 3258px height = user phải scroll ~4 viewport mới thấy CTA. Cần: sticky CTA bottom bar, hoặc CTA sau mỗi section (benefit → CTA → comparison → CTA → social proof → CTA)
16. **SF-PR-02: Pricing comparison không visual** — 3 gói (Trọn đời, 1 năm, 3 tháng) cần table comparison ngang với recommended badge cho gói tối ưu

##### Nice to Have
17. **NH-PR-01: User testimonials** — Có "Học viên nói gì về chúng tôi?" nhưng chỉ text. Thêm rating stars + app store reviews real-time

---

### 2.5 FlexZone

**Figma:** Page `7070:2` — Sections `7112:7734` (Key), `7225:22108` (Premium), `7225:22109` (Free)
**Screens reviewed:** ~15 screens (Home entry, Hall of Fame, Certificate form)

#### Brand Consistency
- [x] Consistent with home screen design
- [x] Mascot presence in Hall of Fame

#### UX Quality
- [x] **Premium vs Free** — Hai trải nghiệm khác biệt rõ
- [ ] **Certificate form** — 🟡 Form "Đạt chứng chỉ" dài, nhiều fields
- [ ] **Empty 4th screen** — 🔴 Screen thứ 4 trong Key Screen trống hoàn toàn

#### Strategy Alignment
- **CR:** FlexZone là conversion zone nhưng Q1 "Không thể đo lường" → cần event tracking trước khi optimize UX

#### Findings

##### Must Fix (Blocking)
18. **MF-FZ-01: Blank screen trong Key Screen** — Frame thứ 4 hoàn toàn trống → thiếu design hoặc broken component. Cần fix hoặc remove

##### Should Fix (Important)
19. **SF-FZ-01: Certificate form quá nhiều fields** — Form đăng ký chứng chỉ yêu cầu nhiều thông tin. Cần: progressive disclosure, auto-fill từ profile, reduce fields to minimum
20. **SF-FZ-02: Conversion path không rõ** — Từ Hall of Fame → Premium không có visual cue rõ ràng. Cần highlight "Nâng cấp để tham gia" prominent hơn

---

### 2.6 Hồ sơ Học tập (Learning Profile)

**Figma:** Page `7909:94` — Section `8097:91390`
**Screens reviewed:** ~10 screens (Profile, Goal setting, AI prediction, Radar chart)

#### Brand Consistency
- [x] Consistent UI language
- [x] Dark mode variant có

#### UX Quality
- [x] **Data visualization** — Radar chart 4 skills, progress indicators rõ
- [x] **Goal setting** — 3 mốc điểm (90/120/150) trực quan
- [ ] **AI prediction explanation** — 🟡 Modal giải thích AI prediction rất text-heavy, dark background khó đọc
- [ ] **Flow complexity** — 🟡 Nhiều Click arrows → user path phức tạp

#### Strategy Alignment
- **NSM:** Directly supports exam-readiness prediction
- **D30:** Profile = reason to return → good for retention nếu prediction updates

#### Findings

##### Should Fix (Important)
21. **SF-HS-01: AI prediction explanation quá text-heavy** — Modal giải thích "AI hoạt động như thế nào..." rất dài và academic. User không cần biết chi tiết IRT — cần simplified version: "Dựa trên X bài bạn đã làm, AI dự đoán bạn đạt Y/180 với độ tin cậy Z%"
22. **SF-HS-02: Goal setting → kết quả không liên kết** — Sau khi set goal, cần show rõ "Bạn cần làm gì để đạt mục tiêu" → link trực tiếp tới Đề xuất học tập

##### Nice to Have
23. **NH-HS-01: Progress animation** — Khi điểm dự đoán tăng, animate radar chart expansion → gamification feel

---

### 2.7 Lộ trình Cấp tốc (Intensive Learning Path)

**Figma:** Page `5062:19584` — Section `5354:194699` (Light mode)
**Screens reviewed:** ~50+ screens (rất lớn: 10849x7342px)

#### Brand Consistency
- [x] Both light and dark mode
- [x] Teal accent consistent
- [ ] Orange accent cho cấp bách items — thêm color chưa có trong main palette

#### UX Quality
- [ ] **Flow overwhelming** — 🔴 Rất nhiều screens, nhiều branching paths
- [x] **Score display** — Charts, radar diagrams, progress rings visually appealing
- [ ] **Daily learning structure** — 🟡 Nhiều screen states nhưng chưa rõ daily cadence

#### Strategy Alignment
- **TOS:** Lộ trình học = structured engagement → should increase TOS
- **D30:** Daily lessons = daily return reason → good for retention

#### Findings

##### Must Fix (Blocking)
24. **MF-LT-01: Flow quá phức tạp** — Section 10849x7342px chứa 50+ screens với nhiều branches. User path không clear. Cần: simplified happy path, progressive disclosure cho edge cases

##### Should Fix (Important)
25. **SF-LT-01: Thiếu daily progress indicator** — Lộ trình cấp tốc nên show "Ngày X/7" prominent, with today's tasks highlighted. Hiện tại nhiều screens nhưng daily cadence không rõ
26. **SF-LT-02: Completion rewards không thấy** — Hoàn thành ngày/tuần → cần celebratory screen, badge, hoặc streak indicator

---

### 2.8 Khóa bớt Dạng Luyện tập (Practice Lock)

**Figma:** Page `9944:200028` — Section `9953:212243`
**Screens reviewed:** 5 screens (Result, Premium upsell, Practice settings)

#### UX Quality
- [x] **Practice result** — Kết quả rõ ràng với scores
- [ ] **Paywall upsell** — 🟡 "Nâng cấp Premium" modal generic, không personalized
- [x] **Practice settings** — Số lượng câu hỏi, kiểm tra mode, tự động chuyển câu

#### Findings

##### Should Fix (Important)
27. **SF-KL-01: Paywall upsell generic** — Modal "Nâng cấp Premium để luyện tập không giới hạn" không mention cụ thể feature bị khóa. Cần: "Bạn đã dùng hết 5 lượt Ngữ pháp N3 hôm nay. Nâng cấp để luyện không giới hạn + xem giải thích chi tiết"
28. **SF-KL-02: Practice settings — số lượng câu hỏi popup** — Popup chọn số câu (13-17) chiếm full screen → nên dùng inline picker hoặc slider

---

### 2.9 Từ Vựng Practice (Cách đọc Kanji)

**Figma:** Page `128:9526` — Section `1898:42840`
**Screens reviewed:** ~15 screens (question, answer, explanation, dark mode)

#### UX Quality
- [x] **Question format** — Clear: question → 4 options → explanation
- [x] **Explanation tabs** — Đáp án, Từ vựng, Ngữ pháp, Tham Khảo → comprehensive
- [ ] **Dark placeholder screens** — 🔴 4 screens đầu flow hoàn toàn đen → missing design
- [ ] **Progress indicator** — 🟡 "01/30" ở top nhưng nhỏ, thiếu progress bar

#### Findings

##### Must Fix (Blocking)
29. **MF-TV-01: 4 dark placeholder screens** — Đầu flow có 4 screens hoàn toàn đen (chỉ có small label). Đây là missing design cần hoàn thành — có thể là question loading states hoặc transition screens

##### Should Fix (Important)
30. **SF-TV-01: Thiếu progress bar visual** — "01/30" text nhỏ ở corner. Cần linear progress bar nổi bật để user biết đã làm bao nhiêu % → tăng completion motivation

##### Nice to Have
31. **NH-TV-01: Post-session summary** — Sau khi hoàn thành 30 câu, screen cuối "Bắn pháo hoa" → cần celebratory animation + statistics (đúng X/30, thời gian Y phút, so với lần trước)

---

### 2.10 Ngữ pháp Practice (Dạng Ngữ pháp)

**Figma:** Page `2573:92657` — Section `2573:92658`

#### UX Quality
- [x] **Consistent pattern** — Giống hệt Từ Vựng flow → good consistency
- [ ] **Same dark placeholder issue** — 🔴 4 screens đen ở đầu flow
- [ ] **Monotonous** — 🟡 Identical layout cho mọi skill type → user có thể bored

#### Findings

##### Must Fix (Blocking)
32. **MF-NP-01: Dark placeholder screens** — Tương tự MF-TV-01, cần design completion

##### Nice to Have
33. **NH-NP-01: Variety in question types** — Hiện tại đều là MCQ 4 options. Xem xét thêm: fill-in-blank, matching, drag-and-drop để tăng engagement và TOS

---

### 2.11 Đọc hiểu Practice (Đoạn văn ngắn)

**Figma:** Page `2573:97331` — Section `2573:97333`

#### UX Quality
- [x] **Reading passage** — Text display rõ ràng, font size đủ lớn
- [ ] **Long passages** — 🟡 Đoạn văn dài cần scroll → user phải scroll qua lại giữa text và câu hỏi
- [ ] **Dark placeholders** — 🔴 Vẫn có screens đen ở đầu

#### Findings

##### Should Fix (Important)
34. **SF-DH-01: Split-view cho reading passages** — Đọc hiểu yêu cầu đọc passage + trả lời câu hỏi. Hiện tại phải scroll. Cần: split-screen hoặc collapsible passage panel để user reference text khi trả lời
35. **SF-DH-02: Font size control** — Đọc hiểu tiếng Nhật cần font size adjustable, đặc biệt cho Kanji nhỏ. Thêm A+/A- button

---

### 2.12 Nghe hiểu Practice (Nghe hiểu chủ đề)

**Figma:** Page `2573:97330` — Section `2666:7128`

#### UX Quality
- [x] **Audio player** — Play/pause visible
- [x] **Illustrations** — Có hình ảnh minh họa cho listening → good comprehension aid
- [ ] **Audio controls** — 🟡 Chưa thấy: playback speed, rewind 10s, replay count
- [ ] **Dark placeholders** — 🔴 Screens đen ở đầu

#### Findings

##### Should Fix (Important)
36. **SF-NH-01: Audio playback controls thiếu** — Listening practice cần: speed control (0.75x, 1x, 1.25x), rewind 10s button, play count indicator. Đặc biệt quan trọng cho N1/N2 listening (nhanh)

##### Nice to Have
37. **NH-NH-01: Transcript toggle** — Sau khi trả lời, cho phép xem transcript song ngữ

---

### 2.13 Page to Payment (Paywall Entry)

**Figma:** Page `10227:115857` — Section `10227:115858` (Xem giải thích)
**Screens reviewed:** 3 screens (Practice → Giải thích popup → Nâng cấp → Payment)

#### UX Quality
- [x] **Clear conversion path** — Question → want explanation → paywall → payment
- [ ] **Transition đột ngột** — 🔴 Từ "Giải thích" tab nhảy thẳng vào "Nâng cấp" full-screen → jarring

#### Findings

##### Must Fix (Blocking)
38. **MF-PP-01: Paywall transition quá đột ngột** — User đang đọc giải thích → bị block → full-screen upsell. Cần: (a) Show partial explanation (blur phần còn lại) → "Nâng cấp để xem đầy đủ", (b) Inline upsell thay vì full-screen takeover. Benchmark: các app education dùng "teaser" approach, not hard block

---

### 2.14 Ghi chú (Notes)

**Figma:** Page `2291:24180` — Section `2291:24181`

#### UX Quality
- [x] **Full note-taking flow** — Write + read + edit states
- [ ] **Keyboard overlap** — 🟡 Keyboard covers significant portion of note content
- [x] **Community notes** — "Ban ghi chú" section cho shared notes

#### Findings

##### Nice to Have
39. **NH-GC-01: Rich text support** — Hiện chỉ plain text. Thêm: highlight, bold, image insertion → useful cho note-taking học tiếng Nhật

---

### 2.15 Bảng câu hỏi (Question Board)

**Figma:** Page `2573:97332` — Section `2527:11845`

#### UX Quality
- [x] **Grid layout** — Numbered grid, color-coded (answered/unanswered/flagged)
- [ ] **Touch targets** — 🟡 Grid cells nhỏ trên mobile, đặc biệt ở dark mode
- [x] **Navigation** — Swipe/tap để chuyển câu

#### Findings

##### Should Fix (Important)
40. **SF-BQ-01: Touch targets quá nhỏ** — Grid answer cells (1,2,3,4) nhìn nhỏ cho mobile. Minimum 44x44pt (iOS) / 48x48dp (Android). Cần kiểm tra actual size

---

### 2.16 Dự đoán Đề thi (Prediction Exam)

**Figma:** Page `3747:49032` — Section `4037:7122` (Flow Other Country)

#### UX Quality
- [x] **Multi-market** — Flow VN ≠ Flow Other Country → localized
- [x] **Rich visual** — Charts, mascot poses, promotional banners
- [ ] **Promotional overload** — 🟡 Quá nhiều promotional screens trong flow → feels like marketing hơn learning

#### Findings

##### Should Fix (Important)
41. **SF-DD-01: Balance giữa content và promotion** — Flow dự đoán đề thi có nhiều screens quảng cáo giá/khuyến mãi xen kẽ với content học. Cần tách rõ: content flow (làm đề → xem kết quả → phân tích) vs commercial flow (mua gói → thanh toán)

---

## 3. Design Gaps — Flows thiếu Design

| Flow | Wiki Section | Figma Status | Priority |
|------|-------------|-------------|----------|
| **Dictionary** (Từ điển) | 11.7 | ❌ Không có page | 🟡 Medium — feature đã live |
| **Settings** (Cài đặt) | 11.9 | ❌ Không có page | 🟡 Medium — 23+ options, cần design system |
| **Beginner Mode** (Hiragana/Katakana) | 11.10 | ❌ Không có page | 🟢 Low — niche feature |
| **Thi thử** (Mock Exam) | 11.5 | ⚠️ Page tồn tại (`1184:27631`) nhưng **trống** (0 children) | 🔴 High — core feature |

##### Must Fix (Blocking)
42. **MF-GAP-01: Thi thử (Mock Exam) không có design** — Đây là core feature (Phòng thi thử) nhưng Figma page trống hoàn toàn. Cần design ngay vì ảnh hưởng trực tiếp CR (user thử thi → thấy giá trị → mua premium)
43. **MF-GAP-02: Dictionary thiếu design** — Feature Camera OCR (ML Kit) có trong code nhưng không có Figma design → không review được UX

---

## 4. Cross-Cutting Reviews

### 4.1 Accessibility (WCAG 2.1 AA)

| Criterion | Status | Detail |
|-----------|--------|--------|
| **Color contrast** | 🟡 | Teal on white generally OK (~4.5:1), nhưng light gray text trên trắng ở một số labels có thể fail |
| **Touch targets** | 🟡 | Answer grid cells (Bảng câu hỏi) và một số icon buttons có thể < 44pt |
| **Text scaling** | 🔴 | Không thấy evidence của dynamic type/font scaling support trong design |
| **Dark mode** | 🟡 | ~40% coverage — practice flows thiếu dark mode |
| **Multi-language truncation** | 🔴 | 12 ngôn ngữ nhưng chưa thấy designs cho dài nhất (DE, ID) → risk text overflow |
| **Screen reader** | ❌ | Không thể đánh giá từ Figma — cần code review |

##### Must Fix (Blocking)
44. **MF-A11Y-01: Thiếu dynamic font size support** — Migii JLPT là app học tiếng → typography cực kỳ quan trọng. User cần: adjust font size (đặc biệt Kanji), pinch-to-zoom text. Design cần account cho font scale 100%-150%

### 4.2 UX Copy Quality

| Area | Status | Issue |
|------|--------|-------|
| **CTA buttons** | 🟡 | "Nâng cấp" generic — cần context: "Nâng cấp để xem giải thích" vs "Nâng cấp để luyện không giới hạn" |
| **Error messages** | 🔴 | Section "Lỗi" chỉ có 2 screens — cần comprehensive error message design |
| **Empty states** | 🔴 | Không có empty state copy cho bất kỳ section nào |
| **Microcopy** | 🟡 | Tooltips, helper text tồn tại nhưng inconsistent |
| **Notification text** | ❌ | Không có trong Figma — push notification design thiếu |

##### Should Fix (Important)
45. **SF-COPY-01: Contextual CTAs** — Thay "Nâng cấp" generic bằng contextual: "Xem giải thích đầy đủ", "Luyện thêm 20 câu", "Mở khóa N2" → tăng CR
46. **SF-COPY-02: Empty state designs** — Tạo bộ empty states cho: Lịch sử (chưa thi), Ghi chú (chưa viết), Đã lưu (chưa bookmark), Đề xuất (chưa đủ data) — mỗi cái có CTA hướng user hành động

### 4.3 Strategy Alignment Summary

| Strategy Direction | Design Status | Gap |
|-------------------|---------------|-----|
| **Trục 0 — Retention Infrastructure** | 🔴 **Thiếu hoàn toàn** | Daily Mission, Streak System, Onboarding Fix, Error Notebook — chưa có design nào |
| **Cash Cow — Protect margin [BO-only]** | 🟡 Partial | Payment flow có, Premium page có, nhưng conversion UX chưa tối ưu |
| **Multi-market 8 nước** | 🟢 Good | Payment multi-country, dự đoán đề thi VN/Other, 12 ngôn ngữ UI |
| **NSM: DAU/MAU ≥ 10%** | 🔴 **Thiếu** | Không có daily engagement mechanism trong design |
| **D30 ≥ 2.5%** (strategy) / 3% (product) | 🔴 **Critical gap** | Home không có retention hooks, onboarding dài, practice thiếu progressive engagement |

##### Must Fix (Blocking)
47. **MF-STR-01: Trục 0 Retention Infrastructure chưa có design** — Strategy v2.4 (BO đã duyệt) yêu cầu Q2/2026: Daily Mission, Streak System, Onboarding Fix, Error Notebook. Hiện tại Figma KHÔNG CÓ design cho bất kỳ component nào. Đây là P0 — cần design sprint ngay T4/2026

---

## 5. Prioritized Action Items

| # | Finding | Severity | Flow | Expected Impact | Effort | Sprint |
|---|---------|----------|------|-----------------|--------|--------|
| 1 | MF-STR-01: Design Trục 0 (Daily Mission, Streak, Onboarding Fix) | 🔴 Must Fix | Cross-cutting | D30 +0.5-1%, DAU/MAU +2% | L (2-3 sprints) | T4 Sprint 1 |
| 2 | MF-OB-01: Rút ngắn Onboarding ≤4 steps | 🔴 Must Fix | Onboarding | D1 +5%, Funnel +15% | M (1 sprint) | T4 Sprint 1 |
| 3 | MF-HO-01: Simplify Home, thêm suggested action | 🔴 Must Fix | Home | TOS +2min, D7 +1% | M (1 sprint) | T4 Sprint 1 |
| 4 | MF-PP-01: Soft paywall (blur/teaser) thay vì hard block | 🔴 Must Fix | Paywall | CR +0.3% | S (3-5 days) | T4 Sprint 1 |
| 5 | MF-GAP-01: Design Thi thử (Mock Exam) | 🔴 Must Fix | Exam | CR attribution | M (1 sprint) | T4 Sprint 2 |
| 6 | MF-HO-02: Daily engagement hook design | 🔴 Must Fix | Home | D30 +0.5% | M (1 sprint) | T4 Sprint 1 |
| 7 | MF-PA-01: Trust signals cho Payment | 🔴 Must Fix | Payment | CR +0.1-0.2% | S (2-3 days) | T4 Sprint 2 |
| 8 | MF-TV/NP-01: Fix dark placeholder screens (8 screens) | 🔴 Must Fix | Practice | Design completeness | S (1-2 days) | T4 Sprint 1 |
| 9 | MF-FZ-01: Fix blank FlexZone screen | 🔴 Must Fix | FlexZone | Design completeness | XS (1 day) | T4 Sprint 1 |
| 10 | MF-A11Y-01: Dynamic font size design | 🔴 Must Fix | Cross-cutting | Accessibility compliance | M (1 sprint) | T5 |
| 11 | MF-GAP-02: Design Dictionary | 🔴 Must Fix | Dictionary | Design completeness | M (1 sprint) | T5 |
| 12 | MF-LT-01: Simplify Lộ trình flow | 🔴 Must Fix | Lộ trình | Completion +20% | L (1-2 sprints) | T5 |
| 13 | SF-PR-01: Sticky CTA on Premium page | 🟡 Should Fix | Premium | CR +0.2% | S (2-3 days) | T4 Sprint 2 |
| 14 | SF-PA-01: Visual hierarchy Payment screens | 🟡 Should Fix | Payment | Checkout completion +5% | M (1 sprint) | T5 |
| 15 | SF-COPY-01: Contextual CTAs | 🟡 Should Fix | Cross-cutting | CR +0.1-0.3% | S (3-5 days) | T4 Sprint 2 |
| 16 | SF-COPY-02: Empty state designs | 🟡 Should Fix | Cross-cutting | D1 +2% | M (1 sprint) | T5 |
| 17 | SF-DH-01: Split-view cho Đọc hiểu | 🟡 Should Fix | Đọc hiểu | TOS +3min | M (1 sprint) | T5 |
| 18 | SF-NH-01: Audio playback controls | 🟡 Should Fix | Nghe hiểu | CSAT +0.1 | S (3-5 days) | T5 |

---

## 6. Decision

- [ ] Approved
- [x] **Approved with changes** — 12 Must Fix items cần address trong T4-T5/2026
- [ ] Needs revision

### Recommendation

1. **T4 Sprint 1 (ưu tiên cao nhất):** Fix design gaps (placeholder screens, blank screens) + Bắt đầu Trục 0 design (Daily Mission, Streak) + Simplify Onboarding + Soft paywall
2. **T4 Sprint 2:** Payment trust signals + Sticky CTA Premium + Contextual CTAs + Mock Exam design
3. **T5:** Dictionary design + Dynamic font size + Reading split-view + Audio controls + Empty states
4. **Design System Sprint (T5-T6):** Consolidate component library từ `In-file Components` (hiện trống) → shared library dùng chung cho tất cả pages

---

## Sources

- Figma file: [[jZzemvckKgePVdsTBE2U9A|Migii JLPT Design]]
- Strategy: [[STRATEGY_4M_2026-2028]] v2.4
- Product wiki: [[jlpt-overview]]
- LIONS Q1: [[2026-Q1-JLPT-lions-converted]]
- Skill template: `.claude/skills/design/design-review/SKILL.md`

---

## Related Documents

- [[jlpt-overview]] — Product overview JLPT (Section 12: Design Resources)
- [[STRATEGY_4M_2026-2028]] — Chiến lược 4M 2026-2028
- [[2026-Q2-JLPT-plan]] — Kế hoạch Q2 JLPT
- [[2026-Q1-JLPT-lions-converted]] — LIONS Report Q1
