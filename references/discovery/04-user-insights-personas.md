# 4. USER INSIGHTS & PERSONAS

> **Loại:** Discovery
> **Cập nhật:** 05/04/2026 | **Nguồn:** Dữ liệu nội bộ Mazii + nghiên cứu thị trường bên ngoài

---

## 4.1 Tổng quan dữ liệu người dùng

### Nguồn dữ liệu

- **In-app survey:** 10,795 responses (4.25/5 rating trung bình)
- **Phỏng vấn định tính TW & VN:** Dữ liệu chi tiết về hành vi và nhu cầu
- **Phỏng vấn user Indonesia:** Insights đặc thù thị trường ID
- **Phỏng vấn định tính tính năng tra cứu:** Deep dive vào core feature
- **App reviews:** 10,795+ reviews phân tích
- **Product idea collection:** Ý tưởng từ CS team
- **Demographics data:** GA4 data theo quốc gia và platform

### Phân bổ người dùng

**Theo quốc gia (survey):**
- Việt Nam: 63%
- Indonesia: 14%
- Đài Loan: 8%
- Nhật Bản: Đáng kể (in-Japan users)
- Khác: 15%

**Theo trạng thái thanh toán:**
- Free users: 76%
- Paying users: 24%

**Theo độ tuổi (GA4):**

| Nhóm tuổi | New Users | Active Users | Engagement Time/User | Revenue Share |
|------------|-----------|--------------|---------------------|---------------|
| 18-24 | 35,877 | 277,494 | 28.3 phút | Cao nhất ($6,898) |
| 25-34 | 15,725 | 110,077 | 31.1 phút | Cao ($3,492) |
| 35-44 | 14,060 | 35,311 | 14.9 phút | Trung bình ($1,140) |
| 45-54 | 9,916 | 19,373 | 11.5 phút | Thấp ($106) |
| 55-64 | 5,844 | 11,192 | 5.9 phút | Rất thấp ($63) |
| 65+ | 2,869 | 5,596 | 17.7 phút | Tối thiểu ($32) |

**Insight:** Nhóm 18-34 chiếm đa số active users VÀ revenue. Nhóm 25-34 có engagement time cao nhất (31.1 phút) → giá trị nhất.

---

## 4.2 Hành vi sử dụng sản phẩm

### Core Features Usage (theo survey)

| Feature | % Users sử dụng | Vai trò |
|---------|-----------------|---------|
| Tra cứu từ vựng/Kanji | 85% | Core value proposition |
| Flashcards/My Words | 74.6% | Learning reinforcement |
| Dịch/Đọc hiểu | 63.6% | Secondary value |
| JLPT study | 17.3% | Monetization driver |
| Luyện nói | 6.4% | Under-developed |

### Key Events (iOS — platform có data tốt nhất)

| Event | Active Users | Events/User | Insight |
|-------|-------------|-------------|---------|
| DictScr_Show | 343,566 | - | Dictionary = most visited screen |
| DictScr_Query_Submit | 326,287 | - | 95% dict users actually search |
| DictScr_Word_Result_Success | 321,471 | - | 98.5% queries return results |
| HomeScr_Show | 389,681 | - | Home screen engagement |
| user_engagement | 419,667 | 71.5 | High per-session engagement |

**North Star Metric (2026):** D0 Activation Rate = % New Users thực hiện ≥3 tra cứu tại D0 (baseline 19.0%, target 25%)

### Event Tracking Plan — Bản mới nhất (Update UI/UX CR2)

> Nguồn: `Raw Data/Product Performance Metrics/[Mazii] Event Tracking.xlsx`, sheet `Event (Update UIUX - CR2)` (ưu tiên), fallback sang các sheet khác nếu event chưa có.

**Tổng quan:** ~112 events, 10 screens, naming convention `{ScreenName}Scr_{Action}_{Detail}`

**Event map theo flow chính:**

| Flow | Screen | Events chính | KPI liên quan |
|------|--------|-------------|---------------|
| **FO/Onboarding** | Splash → Language → Level | `SplashScr_Show`, `LanguageScr_Show`, `LanguageScr_Lang_Clicked`, `LanguageScr_Continue_Clicked`, `LevelScr_Show`, `LevelScr_Level_Selected`, `LevelScr_Continue_Clicked` | CR (Activation funnel) |
| **Home** | Home | `HomeScr_Show`, `HomeScr_Search_Clicked`, `HomeScr_Exam_Clicked`, `HomeScr_Jlpt_Clicked`, `HomeScr_Notebook_Clicked`, `HomeScr_Upgrade_Clicked`, `HomeScr_TodayQuiz_Answer_Selected`, `HomeScr_WeeklyPlan_Start_Clicked` + 40+ events khác | Engagement, Feature Discovery |
| **Upgrade** | Paywall | `PaywallScr_Show`, `PaywallScr_Buy_Click`, `PaywallScr_Close_Clicked`, `PaywallScr_SeeMore_Click`, `PaywallScr_RewardAds_Click`, `PaywallScr_RewardAds_Result`, `PaywallScr_Image_Swipe` | CR (Conversion funnel) |
| **Profile** | Profile | `ProfileScr_Show`, `ProfileScr_Upgrade_Clicked`, `ProfileScr_Signin_Clicked`, `ProfileScr_Signout_Clicked`, `ProfileScr_ActiveCode_Clicked`, `ProfileScr_Share_Clicked` + 10+ events | Retention, Account |
| **Settings** | Settings | `SettingScr_Show`, `SettingScr_Darkmode_Toggle`, `SettingScr_NotiReminder_Clicked`, `SettingScr_Language_Clicked`, `SettingScr_QuickSearch_Toggle` + 10+ events | Retention, Personalization |
| **Campaign** | CheckIn, Điểm danh | `CheckInCampScr_Show`, `CheckInCampScr_CheckIn_Clicked`, `CheckInCampScr_Share_Clicked`, `CheckInDialog_Show`, `YearEndReviewScr_Show` + seasonal events | Engagement, Virality |

**Event properties phổ biến:**

| Property | Type | Mô tả | Sample Values |
|----------|------|-------|---------------|
| `language` | Event Property | Ngôn ngữ app | vi, en |
| `type` | Event Property | Loại paywall/tính năng trigger | Theo tính năng bị giới hạn |
| `value` | Event Property | Giá trị được chọn (level, plan...) | 5, 4, 3 (level), plan names |
| `index` | Event Property | Vị trí trong list | 0, 1, 2... |
| `platform` | — | Nền tảng | All Mobile, iOS, Android |

**Lưu ý:** 1 event có thể có nhiều properties — các row liên tiếp không có Event Name trong file gốc là properties bổ sung của event ở row trên. Trạng thái implement (iOS/Android) và QA test được track trong file.

### Retention Drivers (từ survey)

| Lý do ở lại | % | Insight |
|-------------|---|---------|
| Dễ sử dụng | 35% | UX is key differentiator |
| Hiệu quả học tập | 25% | Core value proposition works |
| Đa tính năng | 20% | All-in-one advantage |
| Community contributions | 10% | Network effect |
| Nội dung đáng tin cậy | 7% | Trust factor |

### Sessions & Engagement

- **Sessions/Day:** 1.74 trung bình (1.84 đầu năm → 1.63 cuối năm, giảm)
- **Avg Session Duration:** 444-625 giây (7.4-10.4 phút)
- **Engagement Time (returning users):** 500-600+ giây (8.3-10 phút)
- **Target 2026:** 12 phút/session

---

## 4.3 Pain Points & Unmet Needs

### Top Pain Points (từ reviews + interviews)

| Hạng | Pain Point | Số mentions | Severity | Impact |
|------|-----------|-------------|----------|--------|
| 1 | **Performance/Lag/Crash** | 195 | Cao | Retention killer |
| 2 | **Bugs kỹ thuật** | 164 | Cao | Brand perception |
| 3 | **Quảng cáo intrusive** | 84 | Trung bình | Churn trigger |
| 4 | **Thiếu lộ trình học** | Nhiều (interview) | Rất cao | #1 unmet need |
| 5 | **Search features ẩn** | Nhiều (interview) | Cao | Feature discovery |
| 6 | **Pronunciation yếu** | 37 mentions | Trung bình | Competitive gap |
| 7 | **AI chat thiếu context** | 137 mentions | Trung bình | AI expectation gap |

### Deep Dive: "Thiếu lộ trình học" — Pain Point #1

Đây là pain point quan trọng nhất được phát hiện qua phỏng vấn định tính:

**Biểu hiện:**
- Users mới không biết bắt đầu từ đâu
- Users đang học không biết nên học gì tiếp theo
- Không có personalized recommendation dựa trên trình độ
- Không có progression tracking rõ ràng

**Tác động:**
- Retention thấp tại ID (D30 = 2.9%) và TW (D30 = 2.8%)
- Users dùng rồi bỏ (one-time usage cao)
- Miss cơ hội upsell (không biết user cần gì → không offer đúng)

**Cơ hội giải quyết:**
- AI-powered learning path recommendation
- Level assessment quiz khi onboard
- Daily/weekly learning plan tự động
- Progress dashboard với milestones

### Deep Dive: Performance Issues — Retention Killer

- 195 complaints về lag/crash (chỉ 3.8% positive khi đề cập topic này)
- Đặc biệt nghiêm trọng trên Android (47% users)
- Ảnh hưởng trực tiếp đến brand perception và retention

---

## 4.4 User Personas

### Persona 1: "Minh" — Vietnamese XKLĐ Worker

**Demographics:**
- 22 tuổi, nam, Nghệ An
- Đang chuẩn bị đi Nhật theo chương trình Tokutei Ginou
- Thu nhập hiện tại: 5-7 triệu VND/tháng

**Mục tiêu:**
- Đạt JLPT N4 trong 6 tháng
- Có thể giao tiếp cơ bản khi sang Nhật
- Tìm được đơn hàng tốt (lương cao, điều kiện tốt)

**Hành vi với Mazii:**
- Tra từ 50-100 lần/ngày trong quá trình học
- Dùng JLPT study materials + flashcards
- Sử dụng cả app và web
- Thanh toán qua transfer/bank
- **Event signature (CR2):** `HomeScr_Search_Clicked` → `DictScr_Query_Submit` cao, `HomeScr_Exam_Clicked`, `HomeScr_Jlpt_Clicked`, `HomeScr_WeeklyPlan_Start_Clicked`

**Pain Points:**
- Cần lộ trình rõ ràng "N4 trong 6 tháng"
- Muốn practice speaking nhưng tính năng yếu
- Quảng cáo gây phiền khi đang học

**Willingness to Pay:** Trung bình (100-200K VND/tháng) — đầu tư vì ROI rõ ràng

---

### Persona 2: "Yuki" — Vietnamese Worker in Japan

**Demographics:**
- 28 tuổi, nữ, đang sống tại Osaka
- Làm việc trong nhà máy sản xuất
- Thu nhập: 180,000-250,000 JPY/tháng

**Mục tiêu:**
- Đọc hiểu email, tài liệu công việc
- Giao tiếp tốt hơn với đồng nghiệp Nhật
- Nâng JLPT từ N3 lên N2 để có cơ hội thăng tiến

**Hành vi với Mazii:**
- Tra từ 30-50 lần/ngày (chủ yếu trong giờ làm)
- Dùng translation feature cho email/tài liệu
- Companion user — dùng hàng ngày, retention cao
- Thanh toán IAP (thu nhập Nhật)
- **Event signature (CR2):** `HomeScr_Search_Clicked` cao, `HomeScr_ConversationTrans_Clicked`, `HomeScr_ImgTrans_Clicked`, `HomeScr_WriteTrans_Clicked`, `SettingScr_QuickSearch_Toggle` (bật quick search cho tra nhanh)

**Pain Points:**
- Cần translation chính xác cho context công việc
- Muốn AI chat hiểu context nghề nghiệp
- Cần offline mode (nhà máy có thể không có Wi-Fi)

**Willingness to Pay:** Cao (500-1000 JPY/tháng) — thu nhập Nhật, nhu cầu thiết thực

---

### Persona 3: "Adi" — Indonesian Anime Fan/Student

**Demographics:**
- 19 tuổi, nam, Jakarta
- Sinh viên đại học năm 2
- Biết đến tiếng Nhật qua anime và manga

**Mục tiêu:**
- Đọc manga tiếng Nhật gốc
- Hiểu anime không cần phụ đề
- Có thể du học Nhật trong tương lai

**Hành vi với Mazii:**
- Tra từ khi đọc manga/xem anime
- Dùng không đều (bùng phát khi có anime mới)
- Chủ yếu dùng Android
- Rating cao (4.57★) nhưng dễ bỏ
- **Event signature (CR2):** `HomeScr_Search_Clicked` thấp hơn, `HomeScr_News_Item_Clicked`, `HomeScr_Community_Item_Clicked` (xem content cộng đồng). D0 Activation Rate Android ID chỉ 6.1% — nhiều users "Adi" không vượt qua Aha Moment

**Pain Points:**
- Không biết bắt đầu từ đâu (thiếu guidance)
- Kanji quá khó (non-Kanji background)
- Motivation giảm sau phase hứng thú ban đầu
- Purchasing power thấp

**Willingness to Pay:** Thấp (20-50K IDR/tháng) — student budget, cần freemium model tốt

---

### Persona 4: "Wei-Lin" — Taiwanese Hobby Learner

**Demographics:**
- 35 tuổi, nữ, Taipei
- Nhân viên văn phòng
- Thích du lịch Nhật Bản, xem J-drama

**Mục tiêu:**
- Đọc hiểu menu, biển chỉ dẫn khi du lịch
- Xem drama hiểu nhiều hơn
- Đọc được manga/light novel cơ bản
- Không có áp lực thi cử

**Hành vi với Mazii:**
- Dùng chủ yếu buổi tối (leisure time)
- Tra từ khi xem drama hoặc đọc
- Engagement vừa phải, không consistent
- Có nền tảng chữ Hán → Kanji dễ hơn
- **Event signature (CR2):** `HomeScr_Search_Clicked`, `HomeScr_KanjiRadicals_Clicked` (lợi thế chữ Hán), `HomeScr_News_Item_Clicked`. D0 Activation Rate Android TW chỉ 5.8% — onboarding chưa phù hợp cho hobby learner

**Pain Points:**
- App có quá nhiều tính năng, overwhelming
- Muốn content thú vị (không chỉ textbook)
- Thiếu reading material ở trình độ phù hợp

**Willingness to Pay:** Trung bình-Cao (200-500 TWD/tháng) — có purchasing power, nhưng cần thấy giá trị

---

### Persona 5: "Alex" — US College Student

**Demographics:**
- 21 tuổi, nam, California
- Sinh viên đại học, ngành Computer Science
- Anime/gaming enthusiast, muốn học tiếng Nhật "nghiêm túc"

**Mục tiêu:**
- Đạt conversational fluency
- Có thể đọc game/visual novel tiếng Nhật
- Long-term: làm việc tại công ty game Nhật

**Hành vi với Mazii:**
- Loyal user khi đã adopt (D30 = 15.4%)
- Dùng kết hợp nhiều tools (Anki, WaniKani, Mazii)
- Kỳ vọng UX chất lượng cao, snappy performance
- Sẵn sàng trả premium cho giá trị thực
- **Event signature (CR2):** `HomeScr_Search_Clicked` cao, `HomeScr_History_Flashcard_Clicked`, `HomeScr_Notebook_Clicked`, `SettingScr_Darkmode_Toggle`, `SettingScr_FontSize_Selected` (customize trải nghiệm). iOS US activation 44.4% — cao nhất toàn hệ thống

**Pain Points:**
- So sánh với các app premium khác (Nihongo, Bunpo)
- Muốn spaced repetition mạnh
- Cần AI tutor thông minh
- Kỳ vọng performance hoàn hảo

**Willingness to Pay:** Cao ($5-15/tháng) — nếu app đạt quality standard

---

## 4.5 User Journey Map (cập nhật với Event Tracking CR2)

### Phase 1: Awareness → Download

| Kênh | VN | JP | ID | TW | US |
|------|----|----|----|----|-----|
| Organic Search | 69.2% | 58.3%↓ | 46.4% | 45.9% | 56.2% |
| Paid Ads | 30.8% | 41.7%↑ | 53.6% | 54.1% | 43.8% |
| Referral/Social | Cao | 40% from VN social | Thấp | Thấp | Thấp |
| University/Institution | Đang phát triển | - | - | - | - |

### Phase 2: Activation — Onboarding Flow (D0)

**Event funnel đo bằng CR2:**
```
first_open → SplashScr_Show → LanguageScr_Show → LanguageScr_Lang_Clicked
    → LanguageScr_Continue_Clicked → LevelScr_Show → LevelScr_Level_Selected
    → LevelScr_Continue_Clicked → HomeScr_Show → HomeScr_Search_Clicked
    → DictScr_Query_Submit (×3 = Aha Moment → Activated)
```

**D0 Activation Rate (baseline 09/03–05/04/2026):**

| Thị trường | Overall | iOS | Android | Gap |
|-----------|---------|-----|---------|-----|
| Nhật Bản | 27.9% | 31.9% | 18.7% | -13.2pp |
| Việt Nam | 24.9% | 29.6% | 16.8% | -12.8pp |
| Hoa Kỳ | 15.0% | 44.4% | 6.7% | -37.7pp |
| Đài Loan | 13.6% | 22.6% | 5.8% | -16.8pp |
| Indonesia | 7.4% | 27.9% | 6.1% | -21.8pp |
| **Toàn cầu** | **19.0%** | **29.1%** | **11.1%** | **-18pp** |

**Phát hiện:** Gap iOS-Android 18pp là vấn đề nghiêm trọng nhất. 93% new users Indonesia đến từ Android với activation chỉ 6.1%.

- **D1 Retention:** 16.8%-28.1% (tùy thị trường) → mất 70-83% users ngay ngày đầu

### Phase 3: Engagement (D1-D7) — Home Screen là hub

**Events đo engagement trên Home (từ CR2):**
- Feature discovery: `HomeScr_Exam_Clicked`, `HomeScr_Jlpt_Clicked`, `HomeScr_Notebook_Clicked`, `HomeScr_ConversationTrans_Clicked`, `HomeScr_ImgTrans_Clicked`, `HomeScr_Voicetrans_Clicked`
- Content engagement: `HomeScr_News_Item_Clicked`, `HomeScr_Community_Item_Clicked`, `HomeScr_TodayQuiz_Answer_Selected`
- Learning behavior: `HomeScr_WeeklyPlan_Start_Clicked`, `HomeScr_History_Flashcard_Clicked`, `HomeScr_Course_Online_Clicked`
- Scroll depth: `HomeScr_SwipeEnd` (cuộn đến cuối Home = high engagement)

**Drop-off D1→D7:** Mất thêm 40-60% active users. Habit loop chưa rõ — thiếu daily triggers compelling. Feature discovery yếu: users chỉ dùng 1-2 features chính.

### Phase 4: Retention (D7-D30) — Settings & Personalization

**Events liên quan retention (từ CR2):**
- Personalization: `SettingScr_Darkmode_Toggle`, `SettingScr_FontSize_Selected`, `SettingScr_Language_Clicked` → dấu hiệu user đang "làm tổ"
- Notification: `SettingScr_NotiReminder_Clicked`, `SettingScr_NotiApp_Clicked` → bật noti = retention signal mạnh
- Utility adoption: `SettingScr_QuickSearch_Toggle`, `SettingScr_LockScreen_Toogle`, `SettingScr_Widget_Clicked` → dùng tiện ích = sticky user
- Campaign engagement: `CheckInCampScr_CheckIn_Clicked`, `CheckInCampScr_Share_Clicked` → gamification giữ chân user

**D30 range:** 2.8% (TW) — 15.4% (US). Returning users: 500-600+ giây/session.

### Phase 5: Monetization — Paywall Funnel

**Event funnel Paywall (từ CR2):**
```
PaywallScr_Show → PaywallScr_Image_Swipe (xem benefits)
    → PaywallScr_SeeMore_Click (xem ưu đãi khác)
    → PaywallScr_Buy_Click (mua) hoặc PaywallScr_Close_Clicked (bỏ)
    Nhánh thay thế: PaywallScr_RewardAds_Click → PaywallScr_RewardAds_Result
```

**Property quan trọng:** `type` cho biết tính năng nào dẫn đến paywall (trigger point) → data này giúp hiểu user sẵn sàng trả tiền cho feature nào.

- **Conversion Rate:** 0.59% (ID) — 5.2% (JP)
- **Trigger:** JLPT exam approaching, premium feature need, ad fatigue
- **Barrier:** Performance issues, unclear value proposition, pricing perception

**Bổ sung từ Profile:** `ProfileScr_Upgrade_Clicked` và `ProfileScr_ActiveCode_Clicked` là 2 entry points monetization ngoài paywall.

### Phase 6: Advocacy

- **NPS implied:** 81% give 4-5★
- **Community contributions:** 10% retention driver
- **Share behavior (từ CR2):** `CheckInCampScr_Share_Clicked`, `CheckInDialog_Screenshot_Clicked`, `ProfileScr_Share_Clicked`, `YearEndReviewScr_Share_Clicked` → có nhiều touch point share nhưng cần đo tỷ lệ thực tế
- **Referral:** Strong in VN (brand + word of mouth), weak elsewhere

---

## 4.6 Key User Insights Summary

1. **"Companion" vs "Tool":** Users tại JP và VN coi Mazii như companion hàng ngày (high retention, high frequency). Users tại ID và TW coi Mazii như tool dùng khi cần (low retention, bursty usage). Chuyển users từ "tool mindset" sang "companion mindset" là chìa khóa tăng retention. Dấu hiệu companion behavior đo qua CR2: bật `SettingScr_NotiReminder_Clicked`, dùng `SettingScr_QuickSearch_Toggle`, `SettingScr_Widget_Clicked`.

2. **Onboarding là critical gap — event funnel xác nhận:** Mất 70-83% users ngay D1. Event tracking CR2 cho thấy onboarding funnel (Splash → Language → Level → Home → Search) có nhiều drop-off points cần đo. D0 Activation Rate (≥3 tra cứu) chỉ 19.0% toàn cầu, đặc biệt Android 11.1% vs iOS 29.1%.

3. **Performance > Features:** 195 crash complaints đánh bại mọi feature mới. Fix performance trước khi thêm tính năng. Android ID activation 6.1% chứng minh UX Android là bottleneck #1.

4. **Paywall funnel cần tối ưu:** CR2 track đầy đủ paywall flow (`PaywallScr_Show` → `Buy_Click` / `Close_Clicked`), bao gồm property `type` cho biết feature nào trigger paywall. Data này cho phép tối ưu paywall theo từng tính năng. 76% là free users, CR thấp nhất 0.59%.

5. **Regional personalization cần thiết:** Mỗi thị trường có motivation, pain points, và willingness to pay khác nhau. One-size-fits-all approach đang giới hạn growth. Brand guideline (04/2026) đã định vị rõ chiến lược từng thị trường: VN = "Nền tảng học toàn diện", nước ngoài = "Từ điển chuyên sâu + JLPT", với chiến lược riêng cho JP (Defend & Monetize), TW (Cut Losses or Fix), ID (Fix Product Before Scaling), US (Pause & Prepare).

6. **Event tracking cho phép đo hành vi chưa từng đo được:** CR2 cung cấp ~112 events bao phủ toàn bộ user journey từ first open đến share/advocacy. Đặc biệt: `HomeScr_SwipeEnd` (scroll depth), `PaywallScr_Image_Swipe` (xem benefit), `LanguageScr_Scrooll_To_End` (khám phá ngôn ngữ) — những micro-behavior signals chưa được khai thác.

---

*Nguồn: In-app Survey (10,795 responses), Phỏng vấn định tính TW&VN, Phỏng vấn user Indonesia, Phỏng vấn tính năng tra cứu, App Reviews Analysis, GA4 Demographics Data, Retention Data by Country, [Mazii] Event Tracking.xlsx — sheet "Event (Update UIUX - CR2)" (bản mới nhất), Brand Guidelines (04/2026)*
