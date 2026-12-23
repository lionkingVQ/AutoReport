# Migii JLPT Review Bot — Sheet Content Guide

> Hướng dẫn điền nội dung vào 7 tabs trong Google Sheet. Copy-paste từng section vào tab tương ứng.

---

## Tab 1: Config

| Key | Value | Ghi chú |
|---|---|---|
| APP_NAME | Migii JLPT | |
| APP_DESCRIPTION | Japanese language proficiency test preparation app with AI Score Prediction | |
| GEMINI_API_KEY | (paste key từ aistudio.google.com) | Bắt buộc |
| OAUTH_CLIENT_ID | (từ Google Cloud Console) | Nếu có Google Play |
| OAUTH_CLIENT_SECRET | (từ Google Cloud Console) | Nếu có Google Play |
| GOOGLE_PLAY_PACKAGE | (package name Android) | Nếu có Google Play |
| JWT_WORKER_URL | (URL Cloudflare Worker sau deploy) | Nếu có App Store |
| JWT_SHARED_SECRET | (random string, cùng giá trị trong CF Worker) | Nếu có App Store |
| APP_STORE_APP_ID | (App Store ID từ URL) | Nếu có App Store |

---

## Tab 2: Reviews — Headers (Row 1)

Copy hàng này vào row 1:

```
review_id | platform | review_date | author | rating | review_text | review_vn | detected_lang | scenario | sentiment | needs_reply | draft_reply | draft_vn | status | posted_at | error_note | device_info | app_version | edited_reply | confidence
```

20 cột A–T. Data bắt đầu từ row 2 (bot tự điền).

**Data Validation cột N (status):** Dropdown: `pending, approved, skipped_auto, skipped_short, posted, error`

**Conditional Formatting:**
- Nếu rating (E) = 1 hoặc 2 VÀ status (N) = "pending" → nền đỏ nhạt
- Nếu rating (E) = 3 VÀ status (N) = "pending" → nền cam nhạt
- Nếu status (N) = "posted" → nền xanh nhạt
- Nếu status (N) chứa "skipped" → nền xám nhạt

**Sheet Protection:**
- Protected (code điền): A–J, O–R, T
- Editable (user điền): K (needs_reply), L (draft_reply), N (status), S (edited_reply)

---

## Tab 3: Reply Templates

4 cột: scenario_id | scenario_name | trigger_keywords | reply_template_en

### Data (paste từ row 2):

| scenario_id | scenario_name | trigger_keywords | reply_template_en |
|---|---|---|---|
| GRAMMAR_THEORY_BUG | Grammar/Theory section bug | grammar missing, theory gone, grammar section, lý thuyết, ngữ pháp bị xóa, 文法がない | Thank you for reaching out. We're aware that the Grammar/Theory section was affected in a recent update. Our team has been working to restore it — please update to the latest version. If the issue persists, contact us at [support email]. We apologize for the inconvenience. — Migii Team |
| AUDIO_QUALITY | Audio quality complaint | audio bad, sound quality, recording, recorded in toilet, âm thanh tệ, 音質が悪い, 오디오 | We appreciate your feedback about audio quality. We've already re-recorded over 4,000 listening exercises with professional studio audio in our recent updates. We're continuing to improve the remaining content. Please update your app for the best experience. — Migii Team |
| PREMIUM_ACTIVATION | Premium activation failure | paid but, premium not working, already paid, đã mua nhưng, không kích hoạt, 課金したのに, 결제했는데 | We're sorry to hear about this issue! Please try: (1) Restore purchases in Settings, (2) Log out and log back in. If it still doesn't work, email us at [support email] with your purchase receipt and we'll resolve it within 24 hours. — Migii Team |
| SCORE_RESET_BUG | Score/record reset bug | score reset, record lost, data gone, điểm bị reset, 記録がリセット, 점수 초기화 | We're sorry about the data issue. This has been identified and our team is working on a fix. In the meantime, please make sure you're logged in to sync your progress across devices. Contact us at [support email] if you need help recovering your data. — Migii Team |
| CRASH_FREEZE | App crash or freeze | crash, freeze, stuck, not loading, lag, giật, treo, クラッシュ, 멈춤 | We're sorry for the inconvenience. Please try: (1) Update to the latest version, (2) Clear app cache, (3) Restart the app. If the issue continues, please contact us at [support email] with your device model and OS version so we can investigate. — Migii Team |
| LEVEL_CALIBRATION | Level/content calibration wrong | wrong level, N5 has N4, mixed levels, trộn cấp độ, レベルが違う, 레벨이 | Thank you for pointing this out. We take content accuracy seriously and have noted your feedback. Our content team reviews and calibrates exercises regularly. Please let us know the specific section via [support email] so we can prioritize the fix. — Migii Team |
| LOCALIZATION_POOR | Poor translation/explanation | makes no sense, translation wrong, explanation bad, giải thích sai, 翻訳がおかしい, 해석이 이상 | Thank you for your feedback on translations. We've been improving explanations across languages — including 16,000 Korean explanations fine-tuned recently and ongoing Chinese/English improvements. If you spot specific errors, please report via [support email]. — Migii Team |
| FREE_TIER_LIMIT | Free tier too restrictive | too limited, only 2 free, paywall, quá ít miễn phí, 無料が少ない, 무료 콘텐츠 | Thank you for your feedback. We offer a generous free tier including placement tests, daily exercises, and sample mock exams. Premium unlocks the full library of 5,000+ exercises and AI Score Prediction. We regularly run promotions — check the app for current offers! — Migii Team |
| CONTENT_WRONG | Content/answer error | wrong answer, answer incorrect, error in question, đáp án sai, 答えが間違い, 정답 오류 | Thank you for reporting this. Content accuracy is our top priority. Please share the specific question via [support email] (screenshot helps!) so our content team can correct it in the next update. — Migii Team |
| FEATURE_REQUEST | Feature request | please add, wish there was, suggestion, nên thêm, 追加してほしい, 기능 추가 | Thank you for the suggestion! We're always looking for ways to improve. Your feedback has been shared with our product team. Stay tuned for updates — we release improvements regularly. — Migii Team |
| SUBSCRIPTION_CANCEL | Subscription/cancel issue | cancel subscription, auto-renew, refund, hủy đăng ký, サブスク解約, 구독 취소 | To cancel your subscription: iOS → Settings → Apple ID → Subscriptions → Migii. Android → Play Store → Subscriptions → Migii. For refund requests, please contact the respective store directly. If you need help, reach out to us at [support email]. — Migii Team |
| DISCOUNT_PRICING | Discount/pricing concern | expensive, too costly, scam, permanent discount, giá cao, đắt, 高すぎる, 비싸 | Thank you for your feedback on pricing. Migii JLPT offers flexible plans (3-month to lifetime) to fit different study timelines. Our pricing reflects the quality of 5,000+ exercises, AI-powered score prediction, and regular content updates. Check the app for current offers! — Migii Team |
| COMPETITOR_COMPARE | Comparing with competitor | better than, worse than, unlike other apps, compared to, so với app khác, 他のアプリと比べ, 다른 앱 | Thank you for sharing your experience! Migii JLPT is the only app with AI Score Prediction that tells you your estimated JLPT score before the exam. Combined with 5,000+ exercises across all JLPT levels and multi-exam support (JLPT, NAT-TEST, JFT), we aim to be your complete study companion. — Migii Team |
| POSITIVE_GENERAL | General positive review | great app, love it, good, tốt, hay, いいアプリ, 좋은 앱, bagus | Thank you so much for your kind words! We're glad Migii JLPT is helping with your studies. Keep up the great work — you've got this! — Migii Team |
| SCORE_PREDICTION_POSITIVE | Positive about AI/score prediction | score prediction, AI, predicted score, dự đoán điểm, スコア予測, 점수 예측, prediksi skor | Thank you! Our AI Score Prediction uses IRT statistical models trained on real JLPT data to give you an accurate estimate of your score. The more you practice, the more precise it gets. Keep studying and watch your predicted score grow! — Migii Team |
| LEARNING_PROFILE_POSITIVE | Positive about learning profile/roadmap | learning profile, study plan, roadmap, hồ sơ học tập, lộ trình, 学習プロフィール, 학습 프로필 | Thank you! The Learning Profile is designed to show you exactly where you stand and what to focus on next. It analyzes your performance across all skill areas and creates a personalized study path. Keep following your recommended exercises for the best results! — Migii Team |
| POSITIVE_EXAM | Positive about mock test/exam | mock test, practice test, exam, đề thi, 模擬試験, 모의고사, ujian | Thank you! Our mock tests are designed to be slightly harder than the real JLPT to build your confidence. With 5,000+ practice questions across all levels, you'll be well-prepared. Good luck on your exam! — Migii Team |
| OTHER | Unclassified review | (fallback) | Thank you for your feedback. We've noted your comments and our team will review them. If you need immediate assistance, please contact us at [support email]. — Migii Team |

---

## Tab 4: Brand Voice

| Key | Value |
|---|---|
| tone_default | Professional-warm. Empathetic for negative reviews, enthusiastic for positive. Never defensive or dismissive. |
| market_jp | Formal and respectful. Use 丁寧語 (polite form). JP App Store 90D rating is low — extra careful tone. Acknowledge issues directly, avoid vague promises. |
| market_kr | Highlight AI differentiator vs competitors (Todaii, JLPT Plus). KR market is booming — position Migii as the premium choice. Use formal Korean. |
| market_id | Warm and casual. 78% of ID reviews are 5★ — match their enthusiasm. Use natural Indonesian, not Google-translate-like. |
| market_tw | Professional. TW is best-performing market — protect trust. Acknowledge bugs quickly if reported. Use Traditional Chinese. |
| market_vn | Friendly, xưng 'bạn'/'chúng mình'. VN is home market — tone can be slightly more casual but still professional. |
| salutation_vn | Cảm ơn bạn |
| salutation_en | Thank you |
| salutation_jp | レビューありがとうございます |
| salutation_kr | 리뷰 감사합니다 |
| sign_off | — Migii Team |
| banned_words_vn | hy vọng, thân mến, kính chào, trân trọng |
| banned_words_en | hope, glad, pleased, delighted |
| max_emoji | 0-1 per reply. No emoji for negative reviews. |
| reply_style | Address the specific issue in the review, don't give generic responses. If the user mentions a specific feature, acknowledge it by name. |
| aso_rule | Embed 1-2 ASO keywords ONLY in positive (4-5★) reviews. Must be natural, not forced. Never embed in negative/bug replies. |
| multi_exam | Migii supports JLPT, NAT-TEST, JFT, JOPT, JLCT. Mention multi-exam support when relevant (competitor compare, feature request scenarios). |

---

## Tab 5: ASO Master

5 cột: market | keyword | tier | target_scenarios | natural_phrase

### Data:

| market | keyword | tier | target_scenarios | natural_phrase |
|---|---|---|---|---|
| VN | luyện thi JLPT | high | POSITIVE_GENERAL, POSITIVE_EXAM | Migii giúp bạn luyện thi JLPT hiệu quả với hơn 5.000 bài tập |
| VN | dự đoán điểm JLPT | high | SCORE_PREDICTION_POSITIVE | Tính năng dự đoán điểm JLPT bằng AI giúp bạn biết chính xác trình độ |
| VN | đề dự đoán JLPT | mid | POSITIVE_EXAM | Đề dự đoán JLPT được cập nhật trước mỗi kỳ thi |
| VN | hồ sơ học tập | mid | LEARNING_PROFILE_POSITIVE | Hồ sơ học tập cá nhân hóa lộ trình ôn thi cho bạn |
| VN | ôn thi tiếng Nhật | mid | POSITIVE_GENERAL | Ứng dụng ôn thi tiếng Nhật toàn diện từ N5 đến N1 |
| JP | JLPT対策アプリ | high | POSITIVE_GENERAL, POSITIVE_EXAM | JLPT対策アプリとして5,000問以上の練習問題を提供しています |
| JP | JLPT スコア予測 | high | SCORE_PREDICTION_POSITIVE | AIによるJLPTスコア予測で、本番前に実力を把握できます |
| JP | 日本語能力試験 模擬試験 | mid | POSITIVE_EXAM | 日本語能力試験の模擬試験で本番さながらの練習ができます |
| JP | JLPT N3 対策 | mid | POSITIVE_GENERAL | N5からN1まで全レベルのJLPT対策に対応しています |
| TW | 日語能力試驗 | high | POSITIVE_GENERAL, POSITIVE_EXAM | 針對日語能力試驗設計的全方位學習工具 |
| TW | JLPT備考 | high | POSITIVE_GENERAL | JLPT備考に最適な5,000題以上の練習問題 |
| TW | 分數預測 | high | SCORE_PREDICTION_POSITIVE | AI分數預測功能讓您了解目前的實力水平 |
| TW | 模擬考 | mid | POSITIVE_EXAM | 模擬考的難度略高於實際考試，幫助建立信心 |
| KR | JLPT 시험 준비 | high | POSITIVE_GENERAL, POSITIVE_EXAM | JLPT 시험 준비에 최적화된 5,000개 이상의 연습 문제 |
| KR | JLPT 점수 예측 | high | SCORE_PREDICTION_POSITIVE | AI 기반 JLPT 점수 예측으로 실력을 정확히 파악하세요 |
| KR | JLPT 모의고사 | mid | POSITIVE_EXAM | JLPT 모의고사로 실전처럼 연습할 수 있습니다 |
| ID | belajar bahasa jepang JLPT | high | POSITIVE_GENERAL | Aplikasi belajar bahasa Jepang JLPT terlengkap dengan 5.000+ soal latihan |
| ID | prediksi skor JLPT | high | SCORE_PREDICTION_POSITIVE | Fitur prediksi skor JLPT menggunakan AI untuk mengetahui kemampuanmu |
| ID | ujian JLPT | mid | POSITIVE_EXAM | Latihan ujian JLPT dengan soal yang lebih menantang dari ujian asli |
| EN-US | JLPT preparation app | high | POSITIVE_GENERAL, POSITIVE_EXAM | The most comprehensive JLPT preparation app with 5,000+ practice questions |
| EN-US | AI score prediction JLPT | high | SCORE_PREDICTION_POSITIVE | AI-powered JLPT score prediction gives you an accurate estimate before exam day |
| EN-US | Japanese proficiency test | mid | POSITIVE_GENERAL | Prepare for the Japanese proficiency test with personalized study paths |
| EN-US | JLPT mock test | mid | POSITIVE_EXAM | JLPT mock tests designed slightly harder than the real exam for confidence building |
| EN-US | learn Japanese JLPT | mid | POSITIVE_GENERAL | Learn Japanese and prepare for JLPT with AI-guided exercises |

---

## Tab 6: Skip Log

Headers row 1:
```
review_id | timestamp | skip_reason | review_snippet
```

Data tự động điền bởi bot. Không cần điền thủ công.

---

## Tab 7: Analytics

Để trống. Bot tự generate khi click "Generate stats" từ menu.

---

## Setup Checklist

Sau khi điền xong tất cả tabs:

- [ ] Config: tất cả keys có giá trị
- [ ] Reviews: 20 headers đúng, data validation cột N hoạt động, conditional formatting test OK
- [ ] Reply Templates: 18 scenarios, mỗi scenario có template EN
- [ ] Brand Voice: có market-specific rules (JP, KR, ID, TW, VN)
- [ ] ASO Master: 6 markets, 24 keywords với natural_phrase
- [ ] Skip Log: headers set
- [ ] Analytics: trống
- [ ] Sheet Protection: cột K, L, N, S editable — còn lại protected
- [ ] Thay `[support email]` trong tất cả Reply Templates bằng email thực

---

## Deploy Checklist

- [ ] Paste Code.gs vào Apps Script editor
- [ ] Add OAuth2 library (ID: 1B7FSrk5Zi6L1rSxxTDgDEUsPzlukDsi4KGuTMorsTQHhGBzBkMun4iDF)
- [ ] Deploy Cloudflare Worker (cloudflare-jwt-signer.js) + set 4 secrets
- [ ] Deploy Apps Script: Web app → Execute as Me → **Anyone** (KHÔNG "Anyone with Google account")
- [ ] Run startOAuth() → authorize Google Play
- [ ] Run setupWeeklyTrigger() → verify 1 trigger only
- [ ] Test: Fetch now → verify reviews in Sheet
- [ ] Test: Approve 1 review (5★ safe) → Post approved → verify trên store

## ⚠️ Redeploy Rule

Khi update code sau này: **Manage deployments → Edit → New version**
KHÔNG dùng **New deployment** — URL sẽ thay đổi → phải update CF Worker + re-setup.

---
## Related Documents
- [[docs/migii-review-bot/SETUP.md]] — Setup guide review bot
