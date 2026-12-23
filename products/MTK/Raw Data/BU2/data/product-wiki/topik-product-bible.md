# Product Bible — Migii TOPIK

**Last updated**: 08/04/2026
**Owner**: Product Owner (PO)
**Loại tài liệu**: Product Bible (nội bộ team Product)

---

## 1. Tổng quan & Vision

### 1.1 Mô tả sản phẩm

Migii TOPIK là ứng dụng ôn và luyện thi chứng chỉ **TOPIK** (Test of Proficiency in Korean) và **EPS-TOPIK** (Employment Permit System) trên nền tảng iOS, Android và Web. Sản phẩm thuộc dòng Migii của eUp, tập trung vào mô hình **100% B2C** — giải quyết bài toán của người học cá nhân.

**Sản phẩm hỗ trợ:**
- TOPIK I (Level 1-2): Dành cho người mới bắt đầu
- TOPIK II (Level 3-6): Dành cho trung và cao cấp
- EPS-TOPIK: Dành cho lao động xuất khẩu sang Hàn Quốc

### 1.2 Vision

> **2026**: Nền tảng học và luyện thi chứng chỉ TOPIK & EPS hàng đầu VN, KR và JP
> **2030**: Cộng đồng học và luyện thi chứng chỉ TOPIK & EPS hàng đầu châu Á

### 1.3 Vị trí chiến lược

TOPIK là **STAR** trong ma trận BCG của Migii — Scale aggressively.

| Metric | Giá trị |
|--------|---------|
| Revenue FY2025 | ~$56K (19.7% portfolio) |
| Niche Share | 39% (#1 thị trường) |
| Margin | [BO-only] |
| Vị trí BCG | STAR — invest mạnh |
| Target 2026 | Tăng trưởng +30% revenue |

**North Star Metric (toàn dòng Migii)**: Số người học đạt mốc sẵn sàng thi (exam-readiness threshold)

### 1.4 Ba trụ cột chiến lược 2026

1. **Tăng Retention** — Gamification (Đấu trường, Leaderboard), Community Hub, Micro Learning (Widget, Quick Action, Flashcard)
2. **Tăng CR & ARPU** — Đề dự đoán, AI Writing (câu 51-54), tách gói EPS, Premium+ (gộp AI + Premium)
3. **Mở rộng thị trường** — Phục hồi organic VN, scale KR, test PH/SG/BR

### 1.5 Target Users

**Thị trường chính:**
- **Việt Nam** (56% active users): Sinh viên chuyên ngành tiếng Hàn (Hanu, ĐHQG...), người chuẩn bị du học/xuất khẩu lao động
- **Hàn Quốc** (32% active users): Du học sinh Việt (visa D-2), lao động (visa E-9), người nước ngoài tại Hàn

**Thị trường phụ (đang test):** Indonesia, Japan, Philippines

### 1.6 User Personas

#### Persona 1: Du học sinh tại Hàn Quốc
- **Đại diện**: Võ Phương Dung, 21 tuổi, TOPIK 5, ĐH Soongsil (Seoul)
- **Motivation**: Học bổng (TOPIK 6 = 100% học bổng), lên chuyên ngành (TOPIK 3+)
- **Hành vi**: Dùng Naver tra từ + Papago dịch. Khi học cao: app ít đáp ứng, chuyển sang sách. Chủ yếu làm đề + chữa đề
- **Pain points**: Thiếu content chuyên ngành, thiếu luyện nói, thanh toán khó (Hanpass/SBI/GMoney)
- **Ảnh hưởng**: Hallyu (BTS, phim Hàn), idol content là motivation chính

#### Persona 2: Sinh viên tiếng Hàn tại Việt Nam
- **Đại diện**: Nguyễn Thị Tuyết Chinh, 21 tuổi, TOPIK 5, ĐH Hanu
- **Motivation**: Thành thạo 2 ngôn ngữ, cơ hội việc làm, chuẩn đầu ra ĐH
- **Hành vi**: Tra từ Naver, Google ngữ pháp, Quizlet ôn từ. Khó nhất: phần nói (thiếu môi trường)
- **Pain points**: "Trang chủ hơi rối mắt", "thích hợp học iPad hơn điện thoại"

#### Persona 3: Lao động EPS
- **Motivation**: Thi EPS-TOPIK để được visa E-9 sang Hàn làm việc
- **Hành vi**: Ôn tập nhanh, tập trung vào phần nghe + đọc EPS
- **Pain points**: Cần gói EPS riêng biệt, UI phù hợp trình độ cơ bản

> **Source chi tiết**: [[user-research-migii-topik-phong-van-khach-hang]]

---

## 2. Features & Tech

### 2.1 Feature Map

#### A. Học (Learning)

| Tính năng | Mô tả | Status |
|-----------|-------|--------|
| **Từ vựng** | Level 1-6 + EPS, theo giáo trình | Active |
| **Ngữ pháp** | Lý thuyết theo level, phân tích ngữ pháp AI | Active |
| **Từ vựng nâng cao** | Từ chuyên ngành, từ vựng theo chủ đề | Active |
| **Giáo trình** | Sejong, Kyunghee, Yonsei, Seoul, KIIP, Sogang, EPS | Active |
| **Học qua video** | YouTube integration, đa ngôn ngữ phụ đề (VN/EN/KR/ID/TH/JP/CN), dictation, shadowing | Active |
| **Phát âm** | 13 loại bài phát âm khác nhau | Active |
| **Từ điển** | Tra từ, ví dụ câu, tiểu từ đi kèm | Active |
| **Động từ bất quy tắc** | Bảng chia động từ bất quy tắc | Active |
| **Sổ tay từ vựng** | Ghi chú từ vựng cá nhân | In Progress (Q2) |
| **Tự tạo flashcard** | Flashcard cá nhân hóa | Planned (T5) |

#### B. Luyện tập (Practice)

| Tính năng | Mô tả | Status |
|-----------|-------|--------|
| **Nghe** | Luyện nghe theo dạng bài, level | Active |
| **Đọc** | Luyện đọc hiểu, phân tích | Active |
| **Viết** | Luyện viết câu 51-54, AI chấm điểm | Active (53, 54), In Progress (51, 52) |
| **Nói** | Chưa có — nhu cầu rất cao từ user research | Parking Lot |
| **Chép chính tả** | Dictation từ video, realtime character validation | Active |
| **Lý thuyết từng dạng bài** | Hướng dẫn cách làm từng dạng (adoption rate hiện 25%) | Active |

#### C. Thi thử (Test)

| Tính năng | Mô tả | Status |
|-----------|-------|--------|
| **Full Test** | Đề thi đầy đủ TOPIK I, TOPIK II | Active |
| **Mini Test** | Đề thi rút gọn | Active |
| **Hard Test** | Đề thi nâng cao | Active |
| **Đề dự đoán** | Đề dự đoán theo kỳ thi (lever mạnh cho CR + DT) | Active |
| **Lộ trình ôn thi** | 30/60/90/180 ngày, personalized | Active |
| **Làm lại câu sai** | Review đáp án sai, giải thích | Active |
| **Tự tạo đề thi** | User tạo đề tùy chỉnh | Active |

#### D. AI Features

| Tính năng | Mô tả | Status |
|-----------|-------|--------|
| **AI chấm viết** | Chấm câu 53, 54 (active); câu 51, 52 (Q2 planned) | Partial |
| **AI phân tích ngữ pháp** | Phân tích chi tiết ngữ pháp trong bài | Active |
| **AI Chatbot** | Hỏi đáp tiếng Hàn, dùng Deepgram API | Active |
| **AI Video dictation** | Chép chính tả từ video YouTube | Active |
| **AI biên phiên dịch** | Module mới cho TOPIK 5-6 | Planned (Q2-Q3) |

#### E. Gamification & Community

| Tính năng | Mô tả | Status |
|-----------|-------|--------|
| **Đấu trường TOPIK** | Thi đấu hàng tháng (2 vòng/tháng), giải thưởng 500K-100K VND | Active (đang update phase 2) |
| **Leaderboard** | Bảng xếp hạng toàn cầu | Active (redesign Q2) |
| **Lucky Spin** | Vòng quay may mắn sau mỗi bài test | Active |
| **Community Hub** | Cộng đồng người học — thi, chia sẻ, kéo user mới | Planned (T5-T6) |
| **Home Widget** | Widget màn hình chính điện thoại | Planned (T5-T6) |
| **Quick Action** | Entry point nhanh vào tính năng | Planned (T6) |

#### F. Module EPS riêng

| Tính năng | Mô tả | Status |
|-----------|-------|--------|
| **EPS Overview** | Giới thiệu kỳ thi EPS | Active |
| **EPS Listening** | Luyện nghe EPS | Active |
| **EPS Reading** | Luyện đọc EPS | Active |
| **EPS Vocabulary** | Từ vựng chuyên biệt EPS | Active |
| **Tách gói bán EPS** | Gói EPS tách riêng khỏi TOPIK | Planned (Q2) |

### 2.2 Premium Model

| Gói | Mô tả |
|-----|-------|
| **Free** | Giới hạn: 10 câu luyện tập/lần, 1 lần thi thử/tháng, AI hạn chế, 2 đề thi free mỗi cấp độ |
| **Premium** | Lifetime / 1-year / 6-month — Mở toàn bộ đề thi, luyện tập không giới hạn |
| **AI Package** | Gói riêng cho AI chấm viết + phân tích ngữ pháp |
| **Premium+ (planned)** | Gộp Premium + AI — tăng ARPPU | Planned Q2 |
| **EPS Package (planned)** | Gói EPS tách riêng | Planned Q2 |

**Monetization khác:**
- Affiliate codes (đạt đỉnh 103M/tháng, ~25% rev tổng Q1/2026)
- In-app promotion + paywall
- Lucky Spin → discount codes tự động điền (3 ngày)

### 2.3 Platforms

| Platform | Trạng thái | Notes |
|----------|-----------|-------|
| **iOS** | Active | 52.3% revenue, CR 2.40% |
| **Android** | Active | 35.5% revenue, CR 0.93% |
| **Web** | Active | 12% revenue, giảm 46.8% VN Q1 — cần điều tra |

### 2.4 Event Tracking

Hệ thống tracking ~460+ events trên iOS & Android, bao gồm:
- Splash, Onboarding, Signup/Signin flows
- Course, Practice, Test interactions
- Purchase, Premium conversion
- Feature adoption rates

> **File chi tiết**: [[migii-topik-event-tracking]]

### 2.5 Content Sources

| Nhà xuất bản / Nguồn | Loại content |
|----------------------|-------------|
| Sejong | Giáo trình tiếng Hàn |
| Kyunghee | Giáo trình tiếng Hàn |
| Yonsei | Giáo trình tiếng Hàn (sát đề thi TOPIK nhất) |
| Seoul | Giáo trình tiếng Hàn |
| Sogang | Giáo trình tiếng Hàn (nâng cao) |
| KIIP | Chương trình hội nhập xã hội Hàn Quốc |
| EPS | Tài liệu EPS-TOPIK chính thống |

### 2.6 Tech Stack & API

- **AI Writing**: AI chấm viết tiếng Hàn (Sseugi), 25 lần chấm/phiên
- **Speech**: Deepgram API (transcription, speech recognition)
- **Video**: YouTube API integration, multi-language subtitles
- **Backend**: REST API (user auth, course/lesson management, question/exam, purchase/subscription, email automation, device management, analytics)
- **Data sync**: Local storage cho guest → server sync khi login (merge logic)

### 2.7 Figma & Design

> *Chờ link Figma từ PO — sẽ bổ sung sau*

**UI hiện tại đang thay đổi:**
- Q2/2026: Đồng bộ lại style UI toàn app (In Progress)
- Home screen: Menu tính năng drag-and-drop (3-7 features pinned)
- Feedback từ user: "Trang chủ hơi rối mắt" → đang redesign

---

## 3. Metrics & Performance

### 3.1 Financials (Q1/2026)

| Chỉ số | Target | Actual | vs Target | YoY |
|--------|--------|--------|-----------|-----|
| **Doanh thu Q1** | 1.313M VND | **1.386M VND** | **+5.6%** | +6.8% |
| Doanh thu T1 | 417.8M | 405.9M | 97% | +23.7% |
| Doanh thu T2 | 379.6M | 363.0M | 95.6% | -21.8% |
| Doanh thu T3 | 515.2M | **644.0M** | **+25%** | +23.4% |

**Highlights:**
- T3 burst 644M nhờ kỳ TOPIK 105 (trọng điểm: du học T9, tốt nghiệp ĐH, đổi visa)
- Đề dự đoán TOPIK 105 có impact tích cực lên doanh thu T3
- Affiliate đạt đỉnh 103M/tháng (~25% rev tổng)
- KR market: DT +139% YoY, web payment mới +36.3M

### 3.2 Product Metrics (Q1/2026)

| Chỉ số | Target | Actual | vs Target | YoY |
|--------|--------|--------|-----------|-----|
| **CR trung bình** | 1.70% | **2.47%** | **+145%** | +56% |
| ARPPU | ~780K | 798K | 102% | +4.4% |
| D1 Retention | 25% | 17.74% | 71% | — |
| D7 Retention | 7% | 4.96% | 71% | — |
| **D30 Retention** | 3% | **1.96%** | **65%** | -3.6% |
| TOS (phút) | 18 | 12.26 | 68% | -8.5% |
| LTV/CAC | 5 | 3.97 | 79% | +26% |

**Unit Economics by Platform:**

| Metric | Android | iOS |
|--------|---------|-----|
| CR | 0.93% | 2.40% |
| ARPU | 640K VND | 693K VND |
| LTV/CAC | 2.63 | 2.87 |
| D30 Retention | 1.6% | 2.4% |

### 3.3 GA4 Overview (Last 90 days, tính đến 07/04/2026)

| Metric | Giá trị |
|--------|---------|
| **Active Users** | 136,892 |
| **New Users** | 82,974 |
| **Total Sessions** | 504,345 |
| **Page Views** | 5,992,007 |
| **Engagement Rate** | 75.6% |
| **Avg Session Duration** | 31 phút 13 giây |
| **Sessions/User** | 3.68 |

**Realtime (07/04/2026):**

| Metric | Giá trị |
|--------|---------|
| DAU | 4,590 |
| WAU (7 ngày) | 22,519 |
| MAU (28 ngày) | 64,370 |

### 3.4 Phân bổ theo quốc gia

| Quốc gia | Active Users | Sessions | % Users |
|----------|-------------|----------|---------|
| **Vietnam** | 77,200 | 268,664 | **56.4%** |
| **South Korea** | 43,001 | 174,273 | **31.5%** |
| Indonesia | 2,997 | 9,224 | 2.2% |
| Uzbekistan | 1,936 | 6,499 | 1.4% |
| Japan | 1,645 | 5,007 | 1.2% |
| China | 1,310 | 2,735 | 1.0% |
| United States | 1,127 | 2,823 | 0.8% |
| Russia | 915 | 2,536 | 0.7% |
| India | 858 | 2,397 | 0.6% |

> VN + KR chiếm **87.9%** tổng active users

### 3.5 Phân bổ theo thiết bị

| Device | Active Users | % Users | Avg Session |
|--------|-------------|---------|-------------|
| **Mobile** | 111,670 | **81.6%** | 30m 49s |
| Desktop | 12,702 | 9.3% | 11m 16s |
| Tablet | 12,320 | 9.0% | **51m 29s** |

> Tablet có session dài nhất (51 phút) — phù hợp với feedback "thích hợp học iPad hơn"

### 3.6 ASO & App Store

**Android VN:**
- **#1** cho keyword "topik" (traffic score 3.7, ~20,046 downloads, 45% tổng)
- Top keywords: "ôn thi topik", "luyện thi topik", "migii topik"

**iOS VN:**
- **SOV 64-96%** trên branded keywords
- Đối thủ ASA chính: "My TOPIK - AI coach for TOPIK", HeyKorea

**App Store Ratings:**

| Platform | Rating | Số reviews |
|----------|--------|-----------|
| iOS | **4.7** | 139 |
| Android | **4.0** | 152 |

> **Source chi tiết**: [[appstore-reviews-topik-apps]]

### 3.7 Top Events (GA4)

| Event | Count | Insight |
|-------|-------|---------|
| screen_view | 5,930,161 | Dominant metric |
| user_engagement | 3,341,148 | High engagement |
| notification_receive | 2,544,198 | Push notification reach rộng |
| notification_dismiss | 1,227,980 | Dismiss rate ~48% |
| click_explain_of_kind | 472,073 | Feature lý thuyết từng dạng bài |
| home_scr_view | 413,012 | Home screen traffic |
| theory_vocab_scr_view | 282,988 | Từ vựng là content chính |
| signup_scr_view | 269,830 | Signup funnel |

### 3.8 Vấn đề cần giải quyết

| Vấn đề | Mức độ | Chi tiết |
|--------|--------|---------|
| **D30 Retention thấp** | Critical | 1.96% vs target 3% — mọi growth lever bị "đánh thuế" |
| **Organic giảm mạnh** | High | VN -11.5%, KR -53.5% |
| **Adoption rate luyện thi thấp** | High | 30% (vs JLPT >60%, HSK >40%) |
| **Web VN sụt** | High | -46.8% — chưa rõ nguyên nhân gốc |
| **KR phụ thuộc mùa thi** | Medium | Revenue burst theo kỳ thi, giảm mạnh giữa kỳ |
| **AFF phụ thuộc 2 đối tác** | Medium | 80%+ DT AFF từ 2 publisher → cần mở rộng >10 mã |

---

## 4. Roadmap hiện tại

### Q2/2026 — Đang triển khai

**Tháng 4 (Now):**

| # | Feature | Nhóm | Status | Owner | Metric |
|---|---------|------|--------|-------|--------|
| 1 | Thay UI toàn app | Retention | In Progress | PO | D1 +5%, NPS |
| 2 | Đề dự đoán kỳ 106 | CR | Planned | BA | DT burst T4 |
| 3 | Đấu trường TOPIK phase 2 | CR | Planned | BA | CR ≥1% |
| 4 | Gói bán AI học qua video | CR | Planned | DevLead | DT AI ≥10M/tháng |
| 5 | Tách gói EPS | CR | Planned | PO | CR EPS tăng |
| 6 | Sổ tay từ vựng (data) | TOS | In Progress | Content | TOS +1 phút |
| 7 | AI chấm viết câu 51, 52 | CR | Planned | DevLead | Tăng gói AI |
| 8 | Gộp gói Premium + AI | ARPU | Planned | PO | ARPPU +10% |
| 9 | Refactor API cũ | Tech Debt | Planned | DevLead | Giảm lỗi |

**Tháng 5:** Sổ tay từ vựng (feature), Flashcard, Module biên phiên dịch, Community Hub research, Leaderboard redesign, Home widget design

**Tháng 6:** AI biên phiên dịch, Community Hub launch, Leaderboard + Home widget + Quick Action lên app

**Horizon Q3-Q4/2026:** Cộng đồng, AI biên phiên dịch, Module EPS, QC nội dung tiếng Anh

**Strategy Gate 2027:** Nếu HSK Học+Luyện validated → rollout mô hình Học+Luyện sang TOPIK

> **Kế hoạch chi tiết**: [[2026-Q2-TOPIK-plan]]
> **Roadmap đầy đủ**: [[product-roadmap-topik]]

### Parking Lot (Backlog có giá trị, chưa schedule)

| Feature | Trigger để activate |
|---------|---------------------|
| Học+Luyện TOPIK | HSK pilot validation (Gate 1a Q1/2027) |
| Luyện nói với AI | Resource + AI speech tech mature |
| iPad/Tablet optimization | DAU iPad đủ lớn |
| Cẩm nang thanh toán KR | KR revenue > 150M/tháng |
| Tích hợp Weverse/idol content | Partnership hoặc API available |
| ASA competitor keyword KR | Budget UA KR tăng |

### Đối thủ đáng chú ý

| Đối thủ | Thị trường | Động thái |
|---------|-----------|-----------|
| TOPIK - 한국어능력시험 | KR | ASO #1 KR, rating 4.7, ~140 downloads/ngày |
| TOPIK Writing - Easy6 | KR | Thêm luyện đọc thông minh, chế độ IBT |
| My TOPIK | VN | Đánh ASA keyword "migii topik" trực tiếp |
| hanjahero.com | VN | Web + App mới, mở free, core features giống Migii |
| topik.go.kr | Global | Web ôn thi chính thống miễn phí từ BTC |

> **Phân tích chi tiết**: [[2026-topik-competitors-analysis-converted]], [[competitor-topik-baocao]]

---

## 5. Quick Links

### Nội bộ (Repo)

| Tài liệu | Link |
|-----------|------|
| Chiến lược tổng | [[STRATEGY_4M_2026-2028]] |
| Roadmap TOPIK | [[product-roadmap-topik]] |
| Kế hoạch Q2/2026 | [[2026-Q2-TOPIK-plan]] |
| LIONS Q1/2026 | [[2026-Q1-TOPIK-lions-converted]] |
| Event tracking (~460 events) | [[migii-topik-event-tracking]] |
| User research phỏng vấn | [[user-research-migii-topik-phong-van-khach-hang]] |
| App Store reviews | [[appstore-reviews-topik-apps]] |
| Competitor analysis | [[2026-topik-competitors-analysis-converted]] |
| Competitor báo cáo chi tiết | [[competitor-topik-baocao]] |
| Competitor KR-VN | [[competitor-topik-kr-vn-240424]] |
| ASO Android VN | [[ua-topik-aso-keyword-android-vn]] |
| ASO Android KR | [[ua-topik-aso-keyword-android-kr]] |
| ASO Android TH | [[ua-topik-aso-keyword-android-th]] |
| SOV iOS VN | [[ua-topik-sov-ios-vn]] |
| SOV iOS KR | [[ua-topik-sov-ios-kr]] |
| Marketing Q1 review | |
| Social media Q1 | [[marketing-2026-social-topik-quy1]] |

### GA4 Dashboards

| Tháng | Link |
|-------|------|
| T1/2026 | `docs/dashboards/ga4/topik/2026-01-ga4-dashboard-topik.html` |
| T2/2026 | `docs/dashboards/ga4/topik/2026-02-ga4-dashboard-topik.html` |
| T3/2026 | `docs/dashboards/ga4/topik/2026-03-ga4-dashboard-topik.html` |
| T4/2026 | `docs/dashboards/ga4/topik/2026-04-ga4-dashboard-topik.html` |
| Q1/2026 | `docs/dashboards/ga4/topik/2026-Q1-ga4-dashboard-topik.html` |

### eUp Docs

| Space | Nội dung |
|-------|---------|
| **MTOPIK** | Product specs, feature details, API docs, UI/UX updates |
| **MT** | Legacy documentation, API references |

### Figma

> *Chờ link Figma từ PO*

### Nextcloud (gdrive)

| File | Path |
|------|------|
| User Personas TOPIK | `/Users/nguyenthang/Nextcloud/gdrive/[Migii TOPIK] User Personas.docx` |
| Phân tích BCKD TOPIK | `/Users/nguyenthang/Nextcloud/gdrive/Phân tích BCKD Migii_Topik.xlsx` |
| Tính năng triển khai tiếp | `/Users/nguyenthang/Nextcloud/gdrive/Các tính năng triển khai tiếp.xlsx` |
| TOPIK drawio | `/Users/nguyenthang/Nextcloud/gdrive/TOPIK.drawio` |
| Purchase data | `/Users/nguyenthang/Nextcloud/gdrive/Bản sao của dữ liệu mua hàng của Migii TOPIK...xlsx` |

---

## 6. Team

| Vai trò | Tên | Ghi chú |
|---------|-----|---------|
| **PO** (Product Owner) | Thắng ND | Owner sản phẩm |
| **BA** (Business Analyst) | Thuỷ NTT | Phân tích nghiệp vụ |
| **FE** (Frontend) | Long LBH | Phát triển giao diện |
| **BE** (Backend) | Hải NX | Phát triển server |
| **AI** (AI Engineer) | Sinh ND | Phát triển tính năng AI |
| **BTV** (Biên tập viên) | Dung HN | Nội dung & content |
| **Tester** (QA) | Trang TPD | Kiểm thử chất lượng |
| **UIUX** (Designer) | Anh PQ | Thiết kế giao diện |

**Tổng nhân sự**: 8 người

---

## Related Documents

- [[STRATEGY_4M_2026-2028]] — Chiến lược tổng thể Migii 2026-2028
- [[product-roadmap-topik]] — Roadmap chi tiết TOPIK
- [[2026-Q2-TOPIK-plan]] — Kế hoạch Q2/2026
- [[2026-Q1-TOPIK-lions-converted]] — LIONS Report Q1/2026
- [[2026-Q1-LIONS-overview-converted]] — LIONS Overview toàn sản phẩm
- [[product-roadmap-master]] — Master Roadmap
- [[product-roadmap-detail]] — Feature Roadmap chi tiết
