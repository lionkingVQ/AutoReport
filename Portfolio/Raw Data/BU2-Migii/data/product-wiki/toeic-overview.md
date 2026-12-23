---
date: 2026-04-22
owner: Product Lead (Chris)
purpose: Tóm lược feature map Migii TOEIC — snapshot 2026-04-22 (codebase-only)
sources:
  - eup/migii-toeic-android @ production (196 commits, v1.7.7 / build 102) — ⚠ chưa migrate sang GitHub eup-repo
  - eup/migii-toeic-ios @ production (57 commits) — ⚠ chưa migrate sang GitHub eup-repo
audience: Team Migii TOEIC (Product, BA, DevLead, Content, UIUX, MKT)
note: File này tạo hoàn toàn từ source code review. Chưa có data từ strategy, LIONS report, eUp Docs, hay metrics. Cần bổ sung khi có.
---

# Migii TOEIC — Product Overview (snapshot 2026-04-22)

## 1. Executive Summary

- **Package ID**: `com.eup.migiitoeic`
- **Platforms**: Android (Kotlin), iOS (Swift)
- **Android version**: 1.7.7 (versionCode 102), compileSdk 34, targetSdk 34, minSdk 21
- **Ngôn ngữ UI**: 11 ngôn ngữ — VI, EN, JA, KO, ZH-CN, ZH-TW, ES, FR, DE, ID, PT, TH
- **Backend API**: `https://toeic.migii.net/resapi/`
- **Branch strategy**: Default branch = `production`. Cần xác nhận với Tech xem `production` hay `main` là branch phát hành thực tế.
- **Repo size**: Android 809.9 MB (196 commits) | iOS 148.5 MB (57 commits)
- **Vị thế BCG**: _Chưa xác định — cần bổ sung từ strategy_
- **Metrics**: _Chưa có — cần bổ sung từ LIONS / GA4_

---

## 2. Feature Map — 9 nhóm (từ source code)

### 2.1 Practice — Luyện tập theo Part

| Feature | Có trên | Ghi chú code |
|---|---|---|
| Luyện tập Part 1–7 (TOEIC Listening + Reading) | Android + iOS | `PartPracticeVC`, `PartPracticeFragment` |
| Mô tả dạng bài từng Part | Android + iOS | `PartDescriptionVC/Fragment` — hiển thị trước khi luyện |
| Guide / hướng dẫn làm bài | Android | `GuideFragment` |
| Kết quả luyện tập + review đáp án | Android + iOS | `PartResultVC`, `PracticeResultFragment` + `PracticeAnswerFragment` |
| Lịch sử luyện tập | Android + iOS | `HistoryHomePracticeAdapter`, `HistoryPracticeSync` |
| Ôn lại câu sai (Practice Wrong) | Android + iOS | `question_wrong/`, `practice_wrong/` |
| Chọn loại luyện tập | Android | `SelectPraticeFragment` |

### 2.2 Exam — Phòng thi thử

| Feature | Có trên | Ghi chú code |
|---|---|---|
| Full Exam (đề thi đầy đủ) | Android + iOS | `ExamTestVC/Fragment`, `ExamPrepareVC/Fragment` |
| Mini Exam (đề rút gọn) | Android | `MiniExamPrepareFragment`, `MiniExamTestFragment` |
| Speaking & Writing Exam | Android | `SpeakingWritingFragment`, `ExamSpeakWriteAnswerVC` (iOS) |
| Chuẩn bị thi (Exam Prepare) | Android + iOS | Xác nhận trước khi bắt đầu, hiển thị thông tin đề |
| Kết quả thi + tổng hợp đáp án | Android + iOS | `ExamResultVC/Fragment`, `SumAnswerExamQuestionFragment` |
| Lịch sử thi | Android + iOS | `ExamHistoryResultObject` |
| Biểu đồ kết quả | Android + iOS | `chartsview/`, `chartview_result/`, `ChartNode` |

### 2.3 Exam Online — Thi online sự kiện

| Feature | Có trên | Ghi chú code |
|---|---|---|
| Danh sách sự kiện thi online | Android + iOS | `ExamOnlineEventFragment/VC`, `Events/eventList` API |
| Thi online real-time | Android + iOS | `ExamOnlinePracticeFragment`, `PracticeExamOnline.swift` |
| Bảng xếp hạng (Ranking) | Android + iOS | `Events/testOnlineRank` API, `AdapterExamOnlineRank` |
| Lịch sử + kết quả thi online | Android + iOS | `DetailHistoryExamOnlineVC`, `Events/testOnlineHistory` API |
| Phần thưởng sự kiện | Android + iOS | `UserPrizeJSONObject`, `Events/userPrizeGet` API |
| Notification sự kiện | Android | `ExamOnlineNotifyService` |

### 2.4 Roadmap — Lộ trình học

| Feature | Có trên | Ghi chú code |
|---|---|---|
| Kiểm tra đầu vào (Entrance Test) | Android + iOS | `TestLevelRouteFragment`, `RoadmapEntranceVC`, `Routes/testEvaluateLevel` API |
| Chọn mục tiêu điểm (Target Score) | Android | `ChooseTargetScorerFragment` |
| Chọn trình độ (Level) | Android | `ChooseLevelFragment` |
| Lộ trình hàng ngày | iOS | `RoadmapDailyView`, `RoadmapDayView` — nhiều views chi tiết |
| Chi tiết lộ trình | iOS | `RoadmapDetailView`, `RoadmapInfor1-7View` (7 info views) |
| Đánh giá tiến độ (Evaluate) | Android + iOS | `EvaluateFragment`, `RoadmapEvaluateVC`, `Questions/evaluate` API |
| Luyện tập theo lộ trình | Android | `PracticeRouteFragment` |
| Reset lộ trình | iOS | `Routes/resetRoute` API |

### 2.5 Theory — Lý thuyết

| Feature | Có trên | Ghi chú code |
|---|---|---|
| Bài học ngữ pháp | iOS | `GrammarLessonVC` |
| Bài học từ vựng | iOS | `VocabLessonVC` |
| Lý thuyết tổng hợp | Android + iOS | `TheoryVC/Fragment` |
| Flashcard ôn tập | Android + iOS | `FlashCardVC`, `TheoryFlashCardFragment` |
| Game luyện từ vựng | Android + iOS | `GameTheoryVC`, `PracticeGameFragment` |
| Download lý thuyết offline | Android + iOS | `TheoryDownloadFragment/View` |
| Kiểm tra lý thuyết | iOS | `LevelTheoryTest`, `ObjectGetTheoryTest`, `ObjectPostTheoryTest` |

### 2.6 Vocabulary & Notebook

| Feature | Có trên | Ghi chú code |
|---|---|---|
| Chi tiết từ vựng | Android + iOS | `DetailWordFragment`, `DetailWordDunnoVC` |
| Từ vựng đã lưu (Saved) | Android + iOS | `ReviewSavedFragment`, `MoreMyVocabVC` |
| Notebook (ghi chú câu hỏi) | Android + iOS | `DetailNotebookFragment/VC`, `MoreNotebookVC` |
| Tra từ Dunno (từ điển) | iOS | `DetailWordDunnoVC` (tích hợp Dunno dictionary) |

### 2.7 Premium & Monetization

| SKU ID | Gói | Ghi chú |
|---|---|---|
| `migii_toeic_preforever` | Trọn đời (Lifetime) | + sale variants `_sale10` → `_sale90` |
| `migii_toeic_12months_auto` | 12 tháng (Annual) | Subscription auto-renew + sale variants |
| `migii_toeic_6months_auto` | 6 tháng (Semi-annual) | Subscription auto-renew + sale variants |
| `migii_toeic_3months_auto` | 3 tháng (Quarterly) | Subscription auto-renew + sale variants |
| `migii_toeic_1months_auto` | 1 tháng (Monthly) | — |
| `migii_toeic_15_days` | 15 ngày | — |
| `migii_toeic_7_days` | 7 ngày | — |
| `migii_toeic_5_trial_days` | 5 ngày dùng thử (Trial) | — |
| `sku_custom` | Custom (admin set) | `timeExpired` là thời hạn, không biết gói cụ thể |

**Hệ thống sale:**
- Sale countdown timer (`PremiumCountdownView`)
- Voucher system (voucher % giảm giá)
- Sale 70% special promotion
- Strikethrough giá gốc

**Billing:**
- Android: Google Play Billing v7.1.1
- iOS: SwiftyStoreKit (StoreKit wrapper)
- Xác thực: `verifieds/verifiedAppStore` API endpoint

### 2.8 User & Authentication

| Feature | Có trên | Ghi chú code |
|---|---|---|
| Đăng nhập Email | Android + iOS | `Users/signin` API |
| Đăng nhập Google | Android + iOS | `Users/signinWithGmail` API |
| Đăng nhập Apple | iOS | `Users/signinWithApple` API |
| Đăng ký tài khoản | Android + iOS | `Users/register` API |
| Đổi mật khẩu | iOS | `ChangePasswordVC`, `Users/updateUserPassword` API |
| Xóa tài khoản | iOS | `Users/deleteAccount` API |
| Đồng bộ cross-device | Android + iOS | `Users/userSynchronizedGet/Update` API |
| Quản lý thiết bị | Android + iOS | `Devices/userDeviceManagerGet/Update` API |

### 2.9 Onboarding

| Bước | Có trên | Ghi chú code |
|---|---|---|
| Chọn ngôn ngữ giao diện | Android + iOS | `LanguageSplashFragment`, `OnboardingLanguageView` |
| Giới thiệu app (Intro) | Android + iOS | `OnBoarding1Fragment`, `OnboardingIntroduceView`, `OnboardingStartView` |
| Nhắc nhở tính năng | iOS | `OnboardingReminderView`, `OnboardingReminderSetupView` |
| Gợi ý đăng nhập/đăng ký | Android + iOS | `RegisterOnBoardFragment`, `OnboardingLoginView`, `OnboardingRegisterView` |

---

## 3. Tech Stack & Architecture

### 3.1 Tổng quan platforms

| | Android | iOS |
|---|---|---|
| **Ngôn ngữ** | Kotlin | Swift |
| **Architecture** | MVVM + Navigation Component | MVC/MVVM hybrid |
| **UI** | Fragment-based + ViewBinding | UIKit + SnapKit (programmatic) |
| **Network** | Retrofit2 + OkHttp3 (v3.12.12) + Gson | Alamofire |
| **Database local** | Room (v2.6.1) | SQLite.swift + CoreData |
| **Reactive** | Coroutines (v1.7.1) + EventBus (v3.3.1) | didSet observers |
| **Ads** | Google AdMob (v23.4.0) | Google Mobile Ads SDK |
| **IAP** | Google Play Billing (v7.1.1) | SwiftyStoreKit |
| **Analytics** | Firebase Analytics + Crashlytics + RemoteConfig + FCM | Firebase (tương tự) |
| **Attribution** | AppsFlyer (v6.3.2) + TikTok SDK (v1.2.8) + Facebook SDK (v15.1.0) | TikTok Business SDK + Facebook SDK (v15.1.0) |
| **Auth** | Google Sign-In (v21.2.0) | GoogleSignIn + Facebook |
| **Navigation** | Jetpack Navigation (v2.8.2) + SafeArgs | Manual VC push/present |
| **Image Loading** | Glide (v4.15.1) | CachedImageView (custom) |
| **Download** | PRDownloader + Fetch2 | SSZipArchive |
| **Theme** | — | SwiftTheme (day/night) |
| **Charts** | Custom chartsview | Custom LineCharts |
| **UI Components** | CardStackView (flashcard), ExpandableLayout, FlowLayout, SpinKit | Koloda (flashcard), FSPagerView, AdvancedPageControl |
| **Notifications** | Firebase Messaging + WorkManager (v2.9.1) | Firebase Messaging |
| **WebView** | — | WKWebViewJavascriptBridge (lý thuyết + grammar) |
| **Build** | Gradle 8.2.2, Kotlin 1.9.22, Java 17 | Xcode, CocoaPods |

### 3.2 Backend & API

| Base URL | Mục đích |
|---|---|
| `https://toeic.migii.net/resapi/` | Production API chính |
| `https://mytest.eupgroup.net/resapi/` | MyTest API (shared platform) |
| `https://product.eupgroup.net/resapi/ads/` | Ads in-house (cross-promotion) |

**API Endpoints chính:**

| Nhóm | Endpoint | Method |
|---|---|---|
| **Auth** | `Users/signin`, `Users/signinWithGmail`, `Users/signinWithApple`, `Users/register` | POST |
| **User** | `Users/updateUserInformation`, `Users/updateUserPassword`, `Users/deleteAccount` | POST |
| **Premium** | `Users/userPremiumGet`, `Users/premiumTrial`, `verifieds/verifiedAppStore` | GET/POST |
| **Practice** | `Questions/practice`, `Questions/practiceOffline` | GET |
| **Exam** | `Questions/listExam`, `Questions/testExam`, `Questions/listMiniExam`, `Questions/testMiniExam` | GET |
| **Questions** | `Questions/countQuestionDetail`, `Questions/getQuestionById`, `Questions/getQuestionByIds` | GET |
| **Question Wrong** | `History/userQuestionHistory`, `Questions/getQuantityQuestionIncorrect`, `Questions/getQuestionByIncorrect` | GET/POST |
| **Roadmap** | `Routes/testEvaluateLevel`, `Routes/testEvaluateLevelResult`, `Routes/detail`, `Routes/updateRoute`, `Routes/resetRoute` | GET/POST |
| **Evaluate** | `Questions/evaluate` | GET |
| **Theory** | `Theories/userTheoryGet`, `Theories/userTheoryUpdate` | GET/POST |
| **Sync** | `Users/userSynchronizedGet`, `Users/userSynchronizedUpdate` | GET/POST |
| **Practice Sync** | `Users/userSyncPracticeList`, `Users/userSyncPracticeInsert`, `Users/userSyncPracticeGet` | GET/POST |
| **Events** | `Events/eventList`, `Events/testOnline`, `Events/testOnlineDetail`, `Events/testOnlineRank`, `Events/testOnlineHistory`, `Events/testOnlineResult`, `Events/userPrizeGet` | GET/POST |
| **Device** | `Users/userDevice`, `Users/updateUserDevice`, `Devices/userDeviceManagerGet`, `Devices/userDeviceManagerUpdate` | GET/POST |
| **Report** | `Questions/errorQuestionReport` | POST |
| **History** | `Users/updateHistory` | POST |
| **Purchase** | `Users/countPurchaseGet` | GET |
| **Server** | `Users/timeServer` | GET |

### 3.3 Database local

| Table/Entity | Chức năng | Platform |
|---|---|---|
| Room DB | Tổng hợp (questions, history, theory, vocab, route, etc.) | Android |
| `QuestionDB` | Cache câu hỏi luyện tập + thi thử | Android |
| `HistoryDB` | Lịch sử làm bài | Android + iOS |
| `TheoryDB` + `TheorySaveDB` | Nội dung lý thuyết + đã lưu | Android |
| `WordDB` + `VocabLocalDB` | Từ vựng + từ đã lưu local | Android |
| `TypeRouteDB` | Lộ trình học (route types) | Android |
| `QuestionSaveDB` | Câu hỏi đã bookmark | Android |
| `MigiiDB` (CoreData) | Entity chính iOS | iOS |
| `WordDB` (CoreData) | Từ vựng iOS | iOS |
| `SQLite.swift` | Direct SQLite access | iOS |

### 3.4 Cross-promotion ecosystem

App TOEIC liên kết với các app eUp khác (declared trong AndroidManifest):
- `com.mazii.dictionary` — Mazii Dictionary
- `com.mazii.japanese` — Mazii Japanese
- `com.eup.heyjapan` — Hey Japan
- `com.eup.mytest` — Migii JLPT
- `com.eup.migiihsk` — Migii HSK
- `com.eup.japanvoice` — Japan Voice
- `com.eup.janki` — Janki
- `com.eup.heykorea` — Hey Korea
- `com.eup.hanzii` — Hanzii
- `ai.dunno.dict` — Dunno Dictionary
- `mobi.eup.easykorean` — Easy Korean

---

## 4. Navigation Structure

### 4.1 Android Navigation (nav_graph.xml — 30+ fragments)

```
SplashFragment
  ├─ First-time → LanguageSplashFragment → OnBoarding1Fragment → OnBoarding2Fragment
  │   ├─ → RegisterOnBoardFragment → HomeFragment
  │   └─ → HomeFragment (skip)
  └─ Returning → HomeFragment

HomeFragment (main hub)
  ├─ Practice: SelectPraticeFragment → PartDescriptionFragment → PartPracticeFragment
  │   └─ → PracticeResultFragment → PracticeAnswerFragment
  ├─ Exam: ExamFragment → ExamPrepareFragment → ExamTestFragment → ExamResultFragment
  │   └─ → SumAnswerExamQuestionFragment → ExamAnswerFragment
  ├─ Mini Exam: MiniExamFragment → MiniExamPrepareFragment → MiniExamTestFragment
  │   └─ → MiniExamResultFragment
  ├─ Speaking/Writing: SpeakingWritingFragment → ExamPrepareFragment
  │   └─ → SpeakingWritingTestResultFragment → AnswerSpeakingWritingTestFragment
  ├─ Roadmap: ChooseTargetScorerFragment, ChooseLevelFragment, TestLevelRouteFragment
  │   └─ → EvaluateFragment, PracticeRouteFragment
  ├─ Theory: TheoryDownloadFragment → TheoryFragment → TheoryFlashCardFragment
  │   └─ → PracticeGameFragment
  ├─ Review: ReviewSavedFragment → DetailWordFragment / FlashCard / PracticeGame
  │   └─ → MoreVocabFragment, MoreNotebookFragment, DetailNotebookFragment
  ├─ Exam Online: ExamOnlineEventFragment → InfoExamOnlineFragment
  │   └─ → DetailExamOnlineHappeningFragment → PreparePracticeExamOnlineFragment
  │   └─ → ExamOnlinePracticeFragment → ResultPracticeExamOnlineFragment
  ├─ User: SignInFragment ↔ RegisterFragment
  ├─ Settings: AccountManagerFragment, IntroduceMigiiFragment
  ├─ Billing: BillingFragment
  └─ Update: UpgradeFragment
```

### 4.2 iOS Tab Structure

| Tab | View | Chức năng |
|---|---|---|
| Home | `HomeVC` | Hub chính |
| Practice | `PracticeTabView` | Luyện tập theo Part |
| Exam | `ExamTabView` | Phòng thi thử |
| Roadmap | `RoadmapTabView` | Lộ trình học |
| Premium | `PremiumTabView` | Gói premium + IAP |
| Theory | `TheoryContentView` | Lý thuyết (grammar/vocab) |
| Settings | `SettingsTabView` | Cài đặt + tài khoản |

---

## 5. Monetization & Premium Model

| Tầng | Nội dung | Ghi chú code |
|---|---|---|
| **Free** | Luyện tập giới hạn, một số đề thi, lý thuyết cơ bản | Premium check gate ở nhiều fragment |
| **Premium** (Lifetime / 12m / 6m / 3m / 1m / 15d / 7d) | Full tests + unlock tất cả nội dung | Nhiều gói hơn JLPT (thêm 1m, 15d, 7d) |
| **Trial** | 5 ngày dùng thử miễn phí | `migii_toeic_5_trial_days` |
| **Sale system** | Sale 10%–90% cho gói Lifetime, 3m, 6m, 12m | Countdown timer + voucher |
| **In-app Purchase Verification** | Server-side qua `verifieds/verifiedAppStore` | — |

---

## 6. So sánh TOEIC vs JLPT (codebase level)

| Dimension | TOEIC | JLPT |
|---|---|---|
| **Ngôn ngữ code** | Kotlin (Android) / Swift (iOS) | Java + Kotlin (Android) / ObjC + Swift (iOS) |
| **Kích thước repo** | Android 810 MB / iOS 149 MB | Android lớn hơn (có Flutter module) |
| **Database** | Room ORM (Android) | SQLite raw (Android) — tech debt |
| **Async** | Coroutines | RxJava2 |
| **DI** | Không rõ | Dagger Hilt |
| **Backend** | `toeic.migii.net` | `v2.migii.net` |
| **Gói premium** | 8 SKUs (Lifetime + 12m + 6m + 3m + 1m + 15d + 7d + Trial) | 4 SKUs (Lifetime + 12m + 6m + 3m) |
| **Exam types** | Full Exam + Mini Exam + Speaking/Writing | JLPT + NAT-TEST + JFT + JOPT + JLCT |
| **Roadmap** | Entrance test + Target score + Daily route | Tương tự + 7-day intensive |
| **AI features** | Không thấy trong code | AI dự đoán điểm, gen giải thích, Scan & Solve |
| **Flashcard library** | CardStackView (Android) / Koloda (iOS) | Tương tự |
| **Dictionary/OCR** | Không thấy | Google ML Kit OCR tiếng Nhật |
| **Flutter module** | Không | Có (`jlpt_flutter/`) |
| **Analytics tracking** | Firebase + AppsFlyer + TikTok + Facebook | Firebase + Facebook (+ AppsFlyer Android) |
| **Beginner mode** | Không | Hiragana/Katakana learning |

---

## 7. Technical Debt & Observations

| Issue | Severity | Chi tiết |
|---|---|---|
| **Crash logs committed** | 🟡 | 9 files `hs_err_pid*.log` + `replay_pid*.log` nằm trong root repo — nên add vào .gitignore |
| **JKS keystore committed** | 🔴 | `migii_toeic.jks` (signing key) nằm trong repo — security risk |
| **OkHttp3 version pinned cũ** | 🟡 | `strictly '3.12.12'` — phiên bản cũ, có thể có security issues |
| **EventBus pattern** | 🟡 | `org.greenrobot:eventbus:3.3.1` — legacy pattern, nên migrate sang Coroutines/Flow |
| **Pods committed** | 🟡 | iOS commit toàn bộ `Pods/` folder — tăng repo size, nên dùng Podfile.lock + CI install |
| **GoogleService-Info.plist committed** | 🟡 | iOS — chứa API keys. Nên check Firebase security rules |
| **Screenshot committed** | 🟡 | `Screenshot_20221109-144914.png` tại root — nên cleanup |
| **Branch `production` vs thực tế** | ⚠ | Default branch = `production` nhưng cần xác nhận đây có phải branch phát hành mới nhất không |

---

## 8. Gaps & Open Questions

1. **Không có data metrics**: Cần bổ sung revenue, CR, ARPU, retention, rating từ LIONS report hoặc GA4.

2. **Không rõ vị thế BCG**: TOEIC nằm ở đâu trong portfolio matrix? Cash Cow, Star, hay Question Mark?

3. **Thị trường mục tiêu chưa rõ**: 11 ngôn ngữ UI nhưng chưa biết market breakdown (revenue by country, user by country).

4. **AI features thiếu so với JLPT**: Không thấy AI dự đoán điểm, gen giải thích, hay Scan & Solve trong codebase TOEIC. Có kế hoạch port không?

5. **Speaking/Writing chỉ có trên Android**: iOS không có fragment/VC tương đương rõ ràng. Cần xác nhận parity.

6. **Branch production vs main**: Cần xác nhận branch phát hành thực tế. Nếu `production` là branch cũ (như JLPT), code review có thể không reflect version mới nhất.

7. **Roadmap feature asymmetry**: iOS có UI lộ trình chi tiết hơn (7 info views, daily view, detail view). Android có Target Score + Level selection. Cần đánh giá feature parity.

8. **Nhiều SKU hơn JLPT**: TOEIC có 8 SKUs vs JLPT 4 SKUs. Có cần simplify pricing? Gói 7 ngày, 15 ngày có performance tốt không?

9. **No eUp Docs/Drive links**: Chưa map được feature docs trên eUp Docs. Cần bổ sung links khi có.

10. **Competitive analysis thiếu**: Chưa có competitor mapping cho TOEIC market.

---

## 9. Khuyến nghị tiếp theo

1. **Bổ sung metrics section**: Pull data từ GA4 / LIONS report để hoàn thiện Section 5 (Metrics Snapshot).

2. **Xác nhận branch strategy**: Hỏi Tech team branch nào là production thực tế, so sánh với `production` branch đã review.

3. **Map eUp Docs pages**: Tìm và link tất cả feature specs trên eUp Docs Space TOEIC.

4. **Đánh giá feature parity Android–iOS**: Speaking/Writing, Roadmap, và một số features có sự khác biệt đáng kể giữa 2 platforms.

5. **Security cleanup**: Remove `migii_toeic.jks` khỏi repo, add crash logs vào `.gitignore`.

6. **Firebase audit**: Kiểm tra Analytics có bị disabled trên iOS không (giống vấn đề JLPT).

---

## Sources

**Repos (⚠ chưa migrate sang GitHub eup-repo — T08/2026):**
- `eup/migii-toeic-android` @ branch `production` — Kotlin, 196 commits
- `eup/migii-toeic-ios` @ branch `production` — Swift, 57 commits

**eUp Docs:** _Chưa map — cần bổ sung_

**Related Documents:**
- [[jlpt-overview]] — Migii JLPT feature map 2026
- [[topik-overview]] — Migii TOPIK feature map 2026
- [[hsk-overview]] — Migii HSK feature map 2026
- [[migii-overview]] — Portfolio overview
- [[STRATEGY_4M_2026-2028]] — Chiến lược 4M 2026-2028
