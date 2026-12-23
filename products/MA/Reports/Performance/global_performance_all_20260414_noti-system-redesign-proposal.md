# Đề xuất thiết kế lại hệ thống Notification — Mazii

> **Report Date:** 14/04/2026
> **Sản phẩm:** Mazii (MA)
> **Yêu cầu bởi:** Performance - DucND
> **Phân tích bởi:** In-App Marketing Specialist (per-iam-specialist)
> **Nguồn:** Báo cáo noti tháng 4/2026 + Research EdTech industry + Mazii product context
> **North Star:** Retention & DAU/WAU/MAU

---

## Mục lục

- [Phần 1: Brainstorm & Phân loại toàn bộ loại Noti](#phần-1-brainstorm--phân-loại-toàn-bộ-loại-noti)
- [Vòng 2: Deep Dive — Logic chi tiết P0 & P1](#vòng-2-deep-dive--logic-chi-tiết-p0--p1)
- [Phần 2: Logic, Tần suất & Ưu tiên](#phần-2-logic-tần-suất--ưu-tiên)
- [Phần 3: Hệ thống đánh giá](#phần-3-hệ-thống-đánh-giá)
- [Roadmap triển khai đề xuất](#roadmap-triển-khai-đề-xuất)

---

# Phần 1: Brainstorm & Phân loại toàn bộ loại Noti

## Cách đọc

- **Trạng thái:** `ĐÃ CÓ` = đang chạy trên app | `CẢI THIỆN` = có nhưng cần nâng cấp | `MỚI` = chưa có, đề xuất thêm
- **North Star Impact:** R = Retention | DAU | WAU | MAU | Rev = Revenue
- **Trigger:** Scheduled (lịch cố định) | Event (sự kiện hệ thống) | Behavior (hành vi user) | Algorithm (thuật toán tính toán)
- **Ưu tiên:** P0 (phải có) | P1 (nên có sớm) | P2 (nice-to-have) | Skip (bỏ qua)

---

## Tổng hợp ưu tiên sau review (14/04/2026)

### P0 — Phải có, triển khai sớm nhất

| # | Tên | Nhóm | Trạng thái | Ghi chú |
|---|-----|------|------------|---------|
| 1.1 | SRS Vocabulary Review | Learning | CẢI THIỆN | **Ưu tiên #1** — sync với Product update Learning cuối T4 |
| 2.1 | Welcome Sequence (+2.3 merged) | Onboarding | MỚI | Chuỗi 3 noti: T+2h/T+24h/T+72h, bao gồm First Action Nudge |
| 2.2 | Feature Discovery Drip | Onboarding | MỚI | + integrate Feature Promotion (nhóm 11). Cần user data xác nhận feature order |
| 5.1 | Sale MKT — Open | Conversion | ĐÃ CÓ | Giữ & cải thiện angle |
| 5.2 | Sale MKT — Social Proof | Conversion | ĐÃ CÓ | Giữ & cải thiện angle |
| 5.3 | Sale MKT — Urgency Close | Conversion | ĐÃ CÓ | Giữ & cải thiện angle |
| 5.6 | Sale Premium Screen | Conversion | ĐÃ CÓ | Giữ & cải thiện, rút timing 2-4h |

### P1 — Nên có sớm

| # | Tên | Nhóm | Trạng thái | Ghi chú |
|---|-----|------|------------|---------|
| 2.5 | Permission Priming | Onboarding | MỚI | Kết hợp vào flow Onboarding + lợi ích SRS |
| 5.4 | Sale NU (New User) | Conversion | CẢI THIỆN | Suppress khi trùng ngày Sale MKT — Sale MKT ưu tiên hơn |
| 5.7 | Checkout Recovery | Conversion | MỚI | Pilot flow chuyển khoản, event PreOrderScr_Continue_Clicked |

### P2 — Nice-to-have

| # | Tên | Nhóm | Ghi chú |
|---|-----|------|---------|
| 1.6 | Contextual Vocabulary | Learning | |
| 1.7 | Sentence of the Day + Audio | Learning | |
| 1.9 | JLPT Countdown + Daily Tip | Learning | |
| 1.10 | Quiz-in-Notification | Learning | |
| 2.6 | Early Win Celebration | Onboarding | |
| 5.5 | Sale Comeback | Conversion | |
| 5.8 | Feature Gate Upsell | Conversion | |
| 5.9 | Trial Ending Reminder | Conversion | Chưa có action Free Trial |
| 5.10 | Subscription Renewal Reminder | Conversion | |
| 5.11 | Payment Failed / Grace Period | Conversion | |
| 5.12 | Win-Back Offer (Churned Sub) | Conversion | |
| 6.1-6.6 | Re-engagement & Win-back (toàn bộ) | Re-engagement | |
| Nhóm 3 | Engagement & Habit (toàn bộ) | Engagement | |
| Nhóm 4 | Social & Community (toàn bộ) | Social | Product chưa ưu tiên |
| Nhóm 7 | Content & Trend (toàn bộ) | Content | MKT push manual |
| Nhóm 8 | Gamification & Achievement (toàn bộ) | Gamification | Chưa rõ impact |
| Nhóm 10 | Transactional & Utility (toàn bộ) | Transactional | |

### Skip

| # | Tên | Lý do |
|---|-----|-------|
| 1.2 | Forgetting Curve Alert | |
| 1.3 | Word of the Day | Data chưa sẵn sàng (mẹo nhớ, nghĩa cần sắp xếp lại) |
| 1.4 | Grammar Point of the Day | |
| 1.5 | Kanji Breakdown | |
| 1.8 | Mistake Pattern Alert | |
| 2.4 | Goal Setting Prompt | |
| Nhóm 9 | Personalized & AI-driven (toàn bộ) | |

---

## Chi tiết brainstorm theo nhóm

### Nhóm 1: Learning & Knowledge

Mục đích nhóm: Cung cấp giá trị học tập trực tiếp qua notification — user "học được gì" mà chưa cần mở app.

| # | Tên Noti | Mô tả | Trigger | Trạng thái | North Star | Ví dụ | Ưu tiên | Ghi chú |
|---|----------|--------|---------|------------|------------|-------|---------|---------|
| 1.1 | **SRS Vocabulary Review** | Nhắc ôn từ vựng theo interval SRS (24h, 3d, 7d, 14d). Push đúng lúc từ sắp bị quên theo đường cong Ebbinghaus. Kèm mẹo nhớ kanji + ví dụ câu. | Algorithm | CẢI THIỆN | R, DAU | "⏰ 勉強 — 24h rồi, ôn lại nhé! 勉(gắng sức) + 強(mạnh)" | **P0** | Ưu tiên #1 — sync Product update Learning cuối T4 |
| 1.2 | **Forgetting Curve Alert** | Cảnh báo từ sắp "biến mất" khỏi bộ nhớ — urgency nhẹ, dựa trên recall probability. Khác SRS Review ở chỗ đây là "emergency" cho từ quá hạn lâu. | Algorithm | MỚI | R, DAU | "😬 魚(sakana) sắp biến mất khỏi bộ nhớ... Cứu nó ngay!" | Skip | |
| 1.3 | **Word of the Day** | Từ vựng/kanji/thành ngữ mỗi ngày, phân theo level JLPT của user. Kèm phiên âm + nghĩa + mẹo nhớ. Giá trị "học mà không cần mở app". | Scheduled | ĐÃ CÓ | DAU, R | "桜(さくら) — Mẹo: Người phụ nữ(女) dưới gốc cây(木) ngắm hoa 🌸" | Skip | Data chưa sẵn sàng (mẹo nhớ, nghĩa cần sắp xếp lại) |
| 1.4 | **Grammar Point of the Day** | Điểm ngữ pháp ngắn gọn, ví dụ câu thực tế. Xoay vòng theo level. Angle khác từ vựng — giúp user hiểu cấu trúc. | Scheduled | MỚI | DAU, R | "〜てしまう = làm gì đó một cách đáng tiếc. 食べてしまった = Ăn mất rồi 😅" | Skip | |
| 1.5 | **Kanji Breakdown** | Phân tích 1 kanji: bộ thủ, nét, từ ghép phổ biến. Visual trong rich notification. Dành cho user thích kanji. | Scheduled | MỚI | DAU | "今日の漢字: 森 = 木+木+木 (3 cây = rừng). Từ ghép: 森林(shinrin)" | Skip | |
| 1.6 | **Contextual Vocabulary** | Push từ user đã học + ngữ cảnh mới (câu báo chí, hội thoại thực tế). Reinforcement ngoài formal review. | Algorithm + Scheduled | MỚI | R | "勉強 trong thực tế: '毎日勉強しています' — Tôi học mỗi ngày" | P2 | |
| 1.7 | **Sentence of the Day + Audio** | Câu tiếng Nhật tự nhiên + audio playback trong rich notification. Luyện nghe passive. | Scheduled | MỚI | DAU | "今日の一文: 'お疲れ様です' — Cảm ơn bạn đã vất vả [▶ Nghe]" | P2 | |
| 1.8 | **Mistake Pattern Alert** | Phát hiện user hay nhầm 2 từ/kanji giống nhau → push mini-lesson phân biệt. | Algorithm | MỚI | R | "Bạn hay nhầm 持つ(giữ) và 待つ(đợi) — xem cách phân biệt nhanh" | Skip | |
| 1.9 | **JLPT Countdown + Daily Tip** | Đếm ngược đến kỳ thi JLPT kèm 1 tip học mỗi ngày. Chỉ active trong mùa thi (4-6 tuần trước T7 và T12). | Scheduled (seasonal) | MỚI | DAU, R, Rev | "JLPT N3 còn 52 ngày — Hôm nay: ôn 聴解 pattern 3, chiếm 30% điểm" | P2 | |
| 1.10 | **Quiz-in-Notification** | Mini quiz trực tiếp trong notification (rich notification iOS/Android). User trả lời không cần mở app. | Scheduled / Algorithm | MỚI | DAU | "[Quiz] 食べる nghĩa là? A.Uống B.Ăn C.Ngủ → Tap để trả lời" | P2 | |

---

## Nhóm 2: Onboarding & Activation

Mục đích nhóm: Dẫn dắt new user từ install → first value → habit formation trong 14 ngày đầu.

| # | Tên Noti | Mô tả | Trigger | Trạng thái | North Star | Ví dụ | Ưu tiên | Ghi chú |
|---|----------|--------|---------|------------|------------|-------|---------|---------|
| 2.1 | **Welcome Sequence** | Chuỗi 2-3 noti sau install: chào mừng → hướng dẫn feature cốt lõi → set learning goal. | Event (first_open) | MỚI | Activation | "Chào mừng đến Mazii! 🎌 Thử tra từ đầu tiên bằng camera nhé 📸" | **P0** | |
| 2.2 | **Feature Discovery Drip** | Chuỗi noti giới thiệu tính năng theo thứ tự phức tạp tăng dần. Day 1: Tra từ → Day 3: Sổ tay → Day 5: Flashcard → Week 2: JLPT test → Week 3: AI. | Scheduled (drip) | MỚI | Activation, R | "Day 3: Bạn đã tra 12 từ — lưu vào Sổ tay để ôn lại bất cứ lúc nào 📒" | **P0** | + integrate Feature Promotion (nhóm 11) |
| 2.3 | **First Action Nudge** | User install nhưng chưa hoàn thành action đầu tiên (tra từ, tạo sổ tay) sau 2-4h. | Behavior | MỚI | Activation | "Mazii đang chờ bạn! Tra từ đầu tiên chỉ mất 3 giây ⚡" | **P0** | Cần tránh trùng lặp với 2.1 |
| 2.4 | **Goal Setting Prompt** | Sau 2-3 session, gợi ý set mục tiêu JLPT level + thời gian học/ngày. | Behavior (sau 2-3 sessions) | MỚI | R | "Bạn đang học level nào? Set mục tiêu để Mazii lên kế hoạch cho bạn 🎯" | Skip | |
| 2.5 | **Permission Priming** | Giải thích tại sao noti hữu ích TRƯỚC khi hỏi permission (pre-permission noti). Tăng opt-in rate. | Event (first_open) | MỚI | Reach | "Mazii sẽ nhắc bạn ôn từ đúng lúc sắp quên — bật thông báo nhé?" | P1 | |
| 2.6 | **Early Win Celebration** | Khen ngợi khi user hoàn thành milestone đầu tiên (tra 10 từ, tạo sổ tay đầu tiên, pass minitest). | Event | MỚI | R, Activation | "Bạn vừa tra 10 từ đầu tiên trên Mazii! Tiếp tục phát huy nhé 💪" | P2 | |

---

## Nhóm 3: Engagement & Habit

Mục đích nhóm: Xây dựng và duy trì thói quen học tập hàng ngày — biến user thành daily active.

> **Ưu tiên nhóm: P2** — Nice-to-have

| # | Tên Noti | Mô tả | Trigger | Trạng thái | North Star | Ví dụ | Ưu tiên | Ghi chú |
|---|----------|--------|---------|------------|------------|-------|---------|---------|
| 3.1 | **Streak Reminder** | Nhắc user chưa hoàn thành session hôm nay — streak sắp mất. Chỉ push khi user chưa vào app. | Behavior (chưa active hôm nay) | CẢI THIỆN | DAU, R | "🔥 Streak 15 ngày sắp mất! Chỉ cần 1 phút là giữ được" | | |
| 3.2 | **Streak Milestone** | Chúc mừng khi đạt mốc streak (7, 14, 30, 60, 100, 365). Social proof + so sánh. | Event (streak count) | MỚI | R | "🎉 30 ngày liên tiếp! Bạn thuộc top 5% người học chăm nhất Mazii" | | |
| 3.3 | **Weekly Progress Summary** | Tổng kết tuần: từ đã học, thời gian, accuracy, tiến độ JLPT. | Scheduled (CN tối) | MỚI | WAU, R | "Tuần này: 47 từ mới, 89% accuracy, tiến độ N3: 64%. Tuần sau cố lên!" | | |
| 3.4 | **Daily Challenge Reminder** | Nhắc hoàn thành thử thách hàng ngày nếu chưa làm. | Behavior (chưa hoàn thành challenge) | CẢI THIỆN | DAU | "Thử thách hôm nay đang chờ bạn — 5 phút là xong 🎯" | | |
| 3.5 | **Study Session Reminder** | Nhắc theo giờ user thường học (personalized timing từ data). Không phải broadcast — gửi đúng giờ từng user. | Algorithm (learning pattern) | MỚI | DAU | "Mỗi tối 20h bạn hay mở Mazii — hôm nay có 8 từ chờ ôn" | | |
| 3.6 | **Learning Goal Check-in** | Giữa tuần: so sánh tiến độ vs mục tiêu đã set. Nudge nếu chậm, khen nếu đúng/vượt. | Scheduled (giữa tuần) | MỚI | WAU | "Mục tiêu: 50 từ/tuần. Hiện tại: 32 từ. Còn 3 ngày — tăng tốc nhé!" | | |
| 3.7 | **Micro-Learning Moment** | "Có 2 phút? Học 1 kanji nhanh" — push vào thời điểm rảnh (commute hours). Ultra-short session. | Scheduled (commute hours) | MỚI | DAU | "Đợi xe buýt? 2 phút học 1 kanji: 雨(あめ) = mưa ☔" | | |
| 3.8 | **Monthly Recap** | Tổng kết tháng: thành tích, so sánh tháng trước, level progress. Gợi ý mục tiêu tháng sau. | Scheduled (đầu tháng) | MỚI | MAU | "Tháng 3: 203 từ mới (+15% vs T2), streak dài nhất 22 ngày" | | |

---

## Nhóm 4: Social & Community

Mục đích nhóm: Tận dụng yếu tố xã hội để tăng engagement — social proof, peer pressure tích cực, community interaction.

> **Ưu tiên nhóm: P2** — Product chưa ưu tiên, khó triển khai

| # | Tên Noti | Mô tả | Trigger | Trạng thái | North Star | Ví dụ | Ưu tiên | Ghi chú |
|---|----------|--------|---------|------------|------------|-------|---------|---------|
| 4.1 | **Từ Hot Hôm Nay** | Từ được tra nhiều nhất hôm nay trên Mazii — social proof + cultural relevance. | Scheduled | MỚI | DAU | "🔥 Từ hot: 関税(かんぜい) — 12.000 lượt tra hôm nay. Bạn biết nghĩa chưa?" | | |
| 4.2 | **Community Reply** | Có người trả lời câu hỏi của bạn trên cộng đồng Q&A. | Event | CẢI THIỆN | DAU, R | "💬 MinhAnh vừa trả lời câu hỏi của bạn về cách dùng 〜てしまう" | | |
| 4.3 | **Notebook Liked/Shared** | Sổ tay của bạn được yêu thích hoặc chia sẻ bởi user khác. | Event | MỚI | R | "📒 Sổ tay 'N3 Vocabulary' của bạn vừa được 5 người save!" | | |
| 4.4 | **Leaderboard Update** | Thay đổi ranking (lên top 3, sắp bị rớt hạng, kết quả cuối tuần). | Event / Scheduled | CẢI THIỆN | DAU, WAU | "Bạn đang #5 tuần này — chỉ cần 20 XP nữa để lên #3 💪" | | |
| 4.5 | **Peer Achievement** | Bạn bè/người cùng level đạt thành tích — tạo FOMO tích cực. | Event | MỚI | DAU | "TanakaSan vừa hoàn thành N3 Vocabulary — bạn đang ở 64%" | | |
| 4.6 | **Dictionary Contribution** | Từ bạn đóng góp/sửa được approve bởi cộng đồng. | Event | MỚI | R | "✅ Bản dịch của bạn cho 忖度 đã được cộng đồng approve!" | | |
| 4.7 | **"This Day in Japanese"** | Sự kiện văn hóa/lịch sử Nhật hôm nay + từ vựng liên quan. Cultural connection. | Scheduled (calendar) | MỚI | DAU | "Hôm nay là 花見(hanami) season 🌸 Từ liên quan: 桜、散る、宴会" | | |
| 4.8 | **Friend Nudge** | User gửi nhắc bạn bè chưa học hôm nay (nếu Mazii có friend system). | User-initiated | MỚI | DAU | "TrungDT gửi: 'Ê, hôm nay học tiếng Nhật chưa? 😤'" | | |

---

## Nhóm 5: Conversion & Monetization

Mục đích nhóm: Drive revenue — sale, upsell, checkout recovery, paywall optimization.

| # | Tên Noti | Mô tả | Trigger | Trạng thái | North Star | Ví dụ | Ưu tiên | Ghi chú |
|---|----------|--------|---------|------------|------------|-------|---------|---------|
| 5.1 | **Sale MKT — Open** | Noti mở sale chính thức. Angle: lợi ích học tập + giá. Slot 8h sáng. | Scheduled | ĐÃ CÓ | Rev | "🎯 JLPT T7 còn 90 ngày. Hôm nay Mazii giảm 60% — đầu tư cho mục tiêu!" | **P0** | Giữ & cải thiện angle |
| 5.2 | **Sale MKT — Social Proof** | Mid-day reminder. Angle: bao nhiêu người đã mua, đang còn bao lâu. Slot 12h. | Scheduled | ĐÃ CÓ | Rev | "🔥 2.400 người đã nâng cấp sáng nay — còn 399K, sale đến 20h" | **P0** | Giữ & cải thiện angle |
| 5.3 | **Sale MKT — Urgency Close** | Đếm ngược cuối ngày. Angle: countdown + feature unlock. Slot 20h. | Scheduled | ĐÃ CÓ | Rev | "⏰ 3h nữa hết sale 60% — mở khóa 100+ đề JLPT + AI kaiwa" | **P0** | Giữ & cải thiện angle |
| 5.4 | **Sale NU (New User)** | Offer cho user mới sau first_open. Angle: value education — show cụ thể unlock gì. | Event (first_open) | CẢI THIỆN | Rev | "🎁 Mở khóa 100+ đề JLPT + AI kaiwa + sổ tay không giới hạn — chỉ 399K" | P1 | Cân đối với nhóm 2 Onboarding |
| 5.5 | **Sale Comeback** | Offer cho user vắng X ngày. Angle: emotional re-engagement trước, sale là secondary. | Behavior (lapsed) | CẢI THIỆN | Rev, R | "Mazii nhớ bạn 💙 Vắng [X] ngày — quay lại hôm nay, tặng ưu đãi 50%" | P2 | |
| 5.6 | **Sale Premium Screen** | User vào xem Premium nhưng chưa mua → nudge sau 1 ngày. | Behavior (viewed paywall) | ĐÃ CÓ | Rev | "Bạn đang cân nhắc Premium? Hôm nay giảm thêm 20% — chỉ cho bạn" | **P0** | Giữ & cải thiện |
| 5.7 | **Checkout Recovery** | Chuỗi 3 noti cho user chọn chuyển khoản nhưng chưa hoàn thành. T+30min, T+3h, T+24h. | Event (checkout abandoned) | MỚI | Rev | "+30min: '🏦 Còn 1 bước nữa!' / +3h: 'Mã CK: [mã] — cần hỗ trợ?' / +24h: '⚠️ Đơn sắp hết hạn'" | P1 | |
| 5.8 | **Feature Gate Upsell** | User chạm giới hạn free (OCR 3/ngày, JLPT test 15, AI 3/ngày) → soft upsell. | Event (limit reached) | MỚI | Rev | "Bạn đã dùng hết 3 lần dịch hình hôm nay — Premium = unlimited 📸" | P2 | |
| 5.9 | **Trial Ending Reminder** | Nếu có trial: chuỗi reminder 3 ngày trước, 1 ngày trước, ngày hết hạn. | Scheduled | MỚI | Rev | "Trial Premium còn 1 ngày — giữ trọn bộ tính năng với 399K/năm" | P2 | Chưa có action Free Trial |
| 5.10 | **Subscription Renewal Reminder** | Nhắc trước khi gia hạn tự động 3-7 ngày. Transparency + trust building. | Scheduled | MỚI | Rev (churn prevention) | "Premium của bạn gia hạn ngày 20/04 — tiếp tục học không giới hạn 💙" | P2 | |
| 5.11 | **Payment Failed / Grace Period** | Thanh toán thất bại → nhắc cập nhật payment method trong grace period. | Event (billing failure) | MỚI | Rev (involuntary churn) | "⚠️ Thanh toán Premium chưa thành công — cập nhật trước 25/04 để giữ gói" | P2 | |
| 5.12 | **Win-Back Offer (Churned Subscriber)** | Offer đặc biệt cho user đã hủy subscription 7-30 ngày trước. | Behavior (subscription cancelled) | MỚI | Rev | "Quay lại Premium — giảm 40% tháng đầu. Sổ tay và flashcard vẫn chờ bạn" | P2 | |
| 5.13 | **Price Anchoring / Value Reminder** | Nhắc user free về giá trị Premium đã bỏ lỡ (tính ra giá/ngày). Không gắn sale. | Scheduled | MỚI | Rev | "Premium = 1.100đ/ngày — rẻ hơn 1 gói mì. Unlock 100+ đề JLPT + AI" | P2 | Ưu tiên MKT push |

---

## Nhóm 6: Re-engagement & Win-back

Mục đích nhóm: Kéo user quay lại khi đã lapsed — từ nhẹ (3 ngày) đến nặng (30+ ngày).

| # | Tên Noti | Mô tả | Trigger | Trạng thái | North Star | Ví dụ | Ưu tiên | Ghi chú |
|---|----------|--------|---------|------------|------------|-------|---------|---------|
| 6.1 | **Early Lapse (3-7 ngày)** | Nhẹ nhàng, không nhắc streak. Offer giá trị: "có từ mới chờ ôn". | Behavior | MỚI | R | "42 từ trong sổ tay đang chờ ôn — 5 phút là đủ 📖" | P2 | |
| 6.2 | **Medium Lapse (7-14 ngày)** | Highlight những gì user bỏ lỡ: content mới, bạn bè hoạt động, SRS tích lũy. | Behavior | MỚI | R | "7 ngày rồi — Mazii có thêm 3 bài đọc mới ở level bạn. Thử xem?" | P2 | |
| 6.3 | **Deep Lapse (14-30 ngày)** | Acknowledge vắng mặt, không guilt. Offer fresh start hoặc feature mới. | Behavior | MỚI | R | "Lâu rồi không gặp! Mazii vừa thêm AI pronunciation — thử giọng mình nhé" | P2 | |
| 6.4 | **Win-back + Offer (30+ ngày)** | Kết hợp re-engagement + offer giảm giá. Last resort trước khi user rời hẳn. | Behavior | MỚI | R, Rev | "Quay lại Mazii — tặng 7 ngày Premium miễn phí để bắt đầu lại 💙" | P2 | |
| 6.5 | **Seasonal Re-hook** | Gắn re-engagement với sự kiện mùa (JLPT sắp thi, đầu năm học, Tết). | Scheduled + Behavior | MỚI | R | "JLPT T7 còn 60 ngày — bắt đầu lại lộ trình N3 với Mazii?" | P2 | |
| 6.6 | **"We've Changed" Update** | Sau app update lớn, nhắc lapsed user về feature mới. | Event (new version) + Behavior | MỚI | R | "Mazii 4.0 ra mắt — giao diện mới + AI conversation mode. Quay lại xem!" | P2 | |

---

## Nhóm 7: Content & Trend

Mục đích nhóm: Tạo relevance với thời điểm thực tế — bắt trend, sự kiện, tin tức. Kéo user bằng sự thú vị.

> **Ưu tiên nhóm: P2** — MKT push manual, giữ như hiện tại

| # | Tên Noti | Mô tả | Trigger | Trạng thái | North Star | Ví dụ | Ưu tiên | Ghi chú |
|---|----------|--------|---------|------------|------------|-------|---------|---------|
| 7.1 | **Trend / Chơi chữ** | Bắt trend ngoài đời, sự kiện đang hot. Tone vui vẻ, Gen Z, sarcastic nhẹ. | Scheduled | ĐÃ CÓ | DAU | "Anh trai vượt ngàn chông gai 🛌 Còn người dùng Mazii thì ngủ nướng" | | |
| 7.2 | **Seasonal / Cultural Event** | Sự kiện theo mùa/văn hóa: Tết, JLPT, Golden Week, Obon, Hanami... | Scheduled (calendar) | CẢI THIỆN | DAU | "🎍 明けましておめでとう — Chúc mừng năm mới! Biết bao nhiêu lời chúc Tết JP?" | | |
| 7.3 | **"Kanji in the Wild"** | Từ user đã học xuất hiện trong tin tức/trending topic thực tế. Relevance cực cao. | Algorithm + Content | MỚI | R, DAU | "Từ bạn học tuần trước — 関税 — đang trên headline báo Nhật hôm nay 📰" | | |
| 7.4 | **Trending Japanese News** | Tin Nhật Bản đang hot + từ vựng liên quan. Phù hợp user intermediate+. | Scheduled / Content | MỚI | DAU | "Tin hot: 日銀 giữ lãi suất 0% — từ mới: 金利(きんり) = lãi suất" | | |
| 7.5 | **Pop Culture Reference** | Anime, manga, J-drama, J-pop quote + từ vựng. Rất hấp dẫn cho Gen Z. | Scheduled | MỚI | DAU | "名探偵コナン: '真実はいつも一つ' — Sự thật luôn chỉ có một! 🔍" | | |

---

## Nhóm 8: Gamification & Achievement

Mục đích nhóm: Tạo dopamine loop — khen, thưởng, cạnh tranh. Duolingo-style nhưng phù hợp dictionary app.

> **Ưu tiên nhóm: P2** — Chưa rõ impact

| # | Tên Noti | Mô tả | Trigger | Trạng thái | North Star | Ví dụ | Ưu tiên | Ghi chú |
|---|----------|--------|---------|------------|------------|-------|---------|---------|
| 8.1 | **Milestone Achievement** | Đạt mốc: 100 từ, 500 kanji, 1000 từ, hoàn thành N5 vocabulary... | Event | MỚI | R | "🏅 200 từ tháng này — nhiều hơn tháng trước 15%! Keep going!" | | |
| 8.2 | **Badge/Trophy Earned** | Unlock badge mới cho thành tích cụ thể. | Event | CẢI THIỆN | R | "🏆 Bạn vừa nhận huy hiệu 'Kanji Master' — đã viết đúng 50 kanji liên tiếp" | | |
| 8.3 | **JLPT Level Readiness** | Mastery đạt ngưỡng JLPT level mới — push làm test thử. | Event (mastery score) | MỚI | R, Rev | "📊 Vocabulary N4 đạt 80% — sẵn sàng cho đề thử chưa?" | | |
| 8.4 | **"Your Japanese Level Today"** | Ước tính level hiện tại dựa trên activity gần đây. Periodic motivation. | Scheduled (weekly) | MỚI | WAU | "Level tuần này: N3.2 (↑0.3 vs tuần trước). Tiếp tục phát huy!" | | |
| 8.5 | **Top Learner Spotlight** | User nằm trong top X% → spotlight. Social proof + tự hào. | Event / Scheduled | MỚI | R | "🌟 Tuần này bạn trong top 3% người học chăm nhất market VN!" | | |

---

## Nhóm 9: Personalized & AI-driven

Mục đích nhóm: Notification thông minh dựa trên hành vi cá nhân — không phải broadcast, mỗi user nhận noti khác nhau.

> **Ưu tiên nhóm: Skip**

| # | Tên Noti | Mô tả | Trigger | Trạng thái | North Star | Ví dụ | Ưu tiên | Ghi chú |
|---|----------|--------|---------|------------|------------|-------|---------|---------|
| 9.1 | **Personalized Learning Recommendation** | AI gợi ý nên học gì tiếp theo dựa trên lịch sử + weak areas. | Algorithm | MỚI | R, DAU | "AI phân tích: bạn yếu 聴解 — hôm nay thử 1 bài nghe N3 nhé?" | | |
| 9.2 | **Adaptive Difficulty** | Thông báo khi nên tăng/giảm level dựa trên performance. | Algorithm | MỚI | R | "Quiz accuracy 95% liên tiếp 3 tuần — sẵn sàng lên N2 chưa?" | | |
| 9.3 | **Weak Area Focus** | Highlight điểm yếu cụ thể + gợi ý bài tập targeted. | Algorithm | MỚI | R | "Điểm yếu tuần này: Katakana words — thử 10 flashcard katakana?" | | |
| 9.4 | **AI Conversation Invite** | Gợi ý chủ đề AI conversation dựa trên từ vựng gần đây. | Algorithm | MỚI | DAU, Rev | "Bạn vừa học 5 từ về ẩm thực — thử nói chuyện với AI về đồ ăn Nhật?" | | |
| 9.5 | **Personalized Send Time** | Không phải loại noti riêng — là optimization layer: gửi mọi noti vào giờ user hay active nhất. | Algorithm | MỚI | All metrics | *(Áp dụng cho tất cả noti — mỗi user nhận vào giờ tối ưu của riêng họ)* | | |

---

## Nhóm 10: Transactional & Utility

Mục đích nhóm: Thông tin giao dịch, hệ thống — không marketing, nhưng cần thiết cho trải nghiệm.

> **Ưu tiên nhóm: P2**

| # | Tên Noti | Mô tả | Trigger | Trạng thái | North Star | Ví dụ | Ưu tiên | Ghi chú |
|---|----------|--------|---------|------------|------------|-------|---------|---------|
| 10.1 | **Payment Confirmation** | Xác nhận thanh toán thành công. Trust building. | Event | MỚI | Rev (trust) | "✅ Thanh toán Premium thành công — chào mừng bạn đến VIP club! 🎉" | | |
| 10.2 | **Subscription Status Change** | Subscription upgrade/downgrade/cancel confirmation. | Event | MỚI | Rev (trust) | "Gói Premium đã được kích hoạt — explore tất cả tính năng tại đây" | | |
| 10.3 | **Offline Data Ready** | Download offline dictionary hoàn thành. | Event | MỚI | R | "📥 Từ điển offline đã tải xong — tra từ mọi lúc, không cần mạng" | | |
| 10.4 | **App Update Highlight** | Tính năng mới sau cập nhật. Khác "We've Changed" ở chỗ đây cho active user. | Event | MỚI | Feature adoption | "Mazii 4.1: Thêm chế độ luyện viết Kanji mới — thử ngay!" | | |
| 10.5 | **Data Sync / Backup** | Sync sổ tay, flashcard qua thiết bị. | Event | MỚI | Multi-device | "☁️ Sổ tay đã đồng bộ — tiếp tục học trên thiết bị khác" | | |

---

## Nhóm 11: Tính năng Feature Promotion

Mục đích nhóm: Tăng feature adoption — giới thiệu tính năng user chưa biết/chưa dùng.

> **Ưu tiên nhóm: Integrate** — Gộp vào kịch bản P0 (nhóm 2 Onboarding & Activation)

| # | Tên Noti | Mô tả | Trigger | Trạng thái | North Star | Ví dụ | Ưu tiên | Ghi chú |
|---|----------|--------|---------|------------|------------|-------|---------|---------|
| 11.1 | **Feature Highlight (Scheduled)** | Push tính năng underused với benefit cụ thể. Xoay vòng, không lặp trong 7 ngày. | Scheduled | ĐÃ CÓ | DAU, Feature adoption | "87% user đánh giá cao Luyện viết ✍️ — bạn đã thử chưa?" | | |
| 11.2 | **Feature Unlock Trigger** | User dùng feature A → gợi ý feature B liên quan. Cross-sell feature. | Behavior | MỚI | Feature adoption | "Bạn vừa tra 5 từ — lưu vào Flashcard để ôn tự động nhé" | | |
| 11.3 | **Widget/Extension Discovery** | Giới thiệu iOS Widget, Android Bubble Search, Keyboard Extension — nhiều user không biết có. | Behavior (chưa dùng) | MỚI | DAU | "Biết chưa? Mazii Widget hiện từ vựng ngay trên Home Screen — cài thử!" | | |
| 11.4 | **AI Feature Teaser** | Free user → giới thiệu AI feature với 3 lần dùng thử miễn phí. | Scheduled / Behavior | MỚI | Rev, Feature adoption | "Thử AI phát âm miễn phí — đọc 1 câu, Mazii chấm điểm ngay 🎤" | | |
| 11.5 | **Platform-Specific Feature** | Tính năng chỉ có trên 1 platform (iOS Share Extension, Android Screen Translator). | Behavior + Platform | MỚI | DAU | "[Android] Dịch mọi thứ trên màn hình — bật Screen Translator ngay!" | | |

---

## Tổng hợp sau review

| Nhóm | Ưu tiên nhóm | P0 | P1 | P2 | Skip |
|------|-------------|-----|-----|-----|------|
| 1. Learning & Knowledge | **P0** (ưu tiên Algorithm) | 1 | 0 | 4 | 5 |
| 2. Onboarding & Activation | **P0** | 2 (2.3→merge 2.1) | 1 | 1 | 1 |
| 3. Engagement & Habit | P2 | — | — | 8 | — |
| 4. Social & Community | P2 | — | — | 8 | — |
| 5. Conversion & Monetization | **P0** | 4 | 2 (5.13→P2) | 7 | 0 |
| 6. Re-engagement & Win-back | P1→P2 | 0 | 0 | 6 | 0 |
| 7. Content & Trend | P2 | — | — | 5 | — |
| 8. Gamification & Achievement | P2 | — | — | 5 | — |
| 9. Personalized & AI-driven | Skip | — | — | — | 5 |
| 10. Transactional & Utility | P2 | — | — | 5 | — |
| 11. Feature Promotion | Integrate→Nhóm 2 | — | — | — | — |
| **TỔNG** | | **7** | **3** | **49** | **11** |

**Focus triển khai: 7 loại P0 + 3 loại P1 = 10 loại noti ưu tiên.** (2.3 merge vào 2.1, 5.13 chuyển P2)

---

## Vòng 2: Deep Dive — Logic chi tiết P0 & P1

### 1.1 SRS Vocabulary Review (P0 — CẢI THIỆN) ⭐ Ưu tiên #1

**Thuật toán:** FSRS (Free Spaced Repetition Scheduler)
- Retrievability: `R = (1 + (19/81) × (t/S))^(−0.5)`
- R = Retrievability, S = Stability (lưu per word per user), t = days since last review
- Phân loại: R < 0.65 → Forgot | 0.65 ≤ R < 0.8 → Vaguely remember | 0.8 ≤ R < 0.9 → Fairly good | R ≥ 0.9 → Mastered

**Trigger:** Algorithm — server tính R cho mỗi từ, chọn từ có R < 0.8 (ưu tiên R thấp nhất)
**Channel:** Product auto push (server push, không qua Firebase MKT)
**Segment:** All user có từ trong sổ tay (free + paid)
**Timing:** Buổi tối 19-21h (theo timezone user). Product handle server push.
**Content direction:** Hiện từ + phiên âm + gợi ý nhớ. Rich notification nếu có.
**Daily cap:** Max 1 SRS noti/ngày. Nếu có nhiều từ → gom thành "Có X từ cần ôn".
**Suppression:** Bị suppress khi có Sale MKT cùng ngày (P4 trong queue).
**Cần Product:** S (Stability) per word per user, server push infrastructure, FSRS calculation.

---

### 2.1 Welcome Sequence + 2.3 First Action Nudge (P0 — MỚI, merged)

**Chuỗi 3 noti:**

| # | Timing | Trigger | Angle | Channel |
|---|--------|---------|-------|---------|
| W1 | T+2h sau first_open | first_open + chưa tra từ | Chào mừng + nudge action đầu tiên (tra từ/camera) | Push |
| W2 | T+24h | first_open + đã/chưa action | Feature cốt lõi #2 (Sổ tay/Flashcard) | Push |
| W3 | T+72h | first_open | Learning goal / habit formation | Push |

**Segment:** New User (tất cả user mới, không yêu cầu hoàn thành Onboarding)
**Suppression:** Nếu user đã convert (mua Premium) → dừng chuỗi. Nếu trùng ngày Sale MKT → delay W sang ngày sau.
**Content direction:** Warm, educational — show benefit cụ thể, không generic "chào mừng".
**Cần Product:** Track first_open event, drip scheduling (T+2h/24h/72h).

---

### 2.2 Feature Discovery Drip (P0 — MỚI)

**Chuỗi noti theo thứ tự tính năng (phức tạp tăng dần):**

| Ngày | Feature | Trigger condition |
|------|---------|-------------------|
| Day 3 | Sổ tay (Notebook) | User đã tra từ nhưng chưa lưu sổ tay |
| Day 5 | Flashcard / SRS | User có từ trong sổ tay nhưng chưa dùng Flashcard |
| Day 8 | JLPT Test | User active ≥5 ngày |
| Day 14 | AI features | User active ≥10 ngày |

**Segment:** New User active (mở app ≥2 ngày trong 5 ngày)
**Timing:** Buổi tối 19-21h
**Content direction:** Personalized — "Bạn đã tra X từ → lưu vào Sổ tay để ôn lại"
**Suppression:** Skip noti nếu user đã dùng feature đó. Không gửi trong ngày Sale MKT.
**⚠️ Cần data:** Feature adoption data để xác nhận thứ tự feature phù hợp. Thứ tự trên là draft — cần validate bằng user data thực tế.
**Integrate:** Nhóm 11 (Feature Promotion) gộp vào đây.

---

### 5.1 / 5.2 / 5.3 Sale MKT — Open / Social Proof / Urgency (P0 — ĐÃ CÓ)

**3 slot trong 1 ngày sale:**

| Slot | Giờ | Angle | Tone |
|------|-----|-------|------|
| 5.1 Open | 8h sáng | Lợi ích học tập + giá cụ thể. Gắn JLPT/mục tiêu nếu đúng mùa | Benefit-focused, warm |
| 5.2 Social Proof | 12h trưa | Bao nhiêu người đã mua + còn bao lâu + giá | FOMO nhẹ, social proof |
| 5.3 Urgency Close | 20h tối | Đếm ngược + feature unlock cụ thể | Urgency, countdown |

**Segment:** Free users only — không push cho paid users
**Offer:** Theo brief từ Monetization (không tự đặt offer)
**Suppression:** Ngày sale: tắt/delay Sale Product auto (NU, Comeback). Giữ Checkout Recovery. Max 3 noti/ngày/user.
**Channel:** Push (Firebase MKT) + in-app banner suốt ngày sale
**Content direction:** Mỗi slot angle riêng biệt, không lặp message. Ví dụ cải thiện đã duyệt ở trên.

---

### 5.6 Sale Premium Screen (P0 — ĐÃ CÓ, cải thiện)

**Trigger:** User view Premium screen ≥ 10s nhưng không purchase → push sau 2-4h (rút ngắn từ 1 ngày)
**Segment:** Free user đã view Premium screen
**Timing:** 2-4h sau khi rời Premium screen. Nếu rơi vào 22h-7h → delay sang 8h sáng hôm sau.
**Offer:** Theo config Sale tự động (Daily - 20%)
**Angle:** Soft nudge — nhắc lại feature cụ thể user đang xem + offer
**Suppression:** Không gửi nếu cùng ngày đã có Sale MKT. Max 1 lần/user/tuần.
**Channel:** Push + in-app banner nhỏ khi mở app lần sau
**Cần Product:** Track Premium screen view duration, delay push 2-4h logic.

---

### 2.5 Permission Priming (P1 — MỚI)

**Format:** In-app screen (không phải push — chưa có permission)
**Trigger:** First app open, nằm trong flow Onboarding
**Flow:** Onboarding → In-app priming screen (show lợi ích bật noti + SRS) → User nhấn "Bật thông báo" → iOS/Android native permission dialog
**Segment:** New User chưa grant/deny noti permission
**Content direction:** 2-3 lợi ích cụ thể: "Nhắc ôn từ đúng lúc sắp quên (SRS)", "Thông báo sale độc quyền", "Từ mới mỗi ngày"
**Metric:** Opt-in rate trước vs sau khi có priming screen
**Lưu ý:** Đã được đề xuất kết hợp vào flow Onboarding với lợi ích SRS. Cần Product implement in-app screen.

---

### 5.4 Sale NU — New User (P1 — CẢI THIỆN)

**Trigger:** first_open + đã hoàn thành ≥1 action (tra từ, xem bài học)
**Timing:** Sau 1-2h kể từ first_open — cho user trải nghiệm giá trị trước
**Segment:** New User (free)
**Offer:** Theo config Sale tự động (Daily - 10%)
**Angle:** Value education — show cụ thể tính năng Premium unlock (JLPT, AI, sổ tay không giới hạn)
**Suppression:**
- **Sale MKT ưu tiên hơn Sale NU.** Nếu trùng ngày Sale MKT → suppress Sale NU hoàn toàn.
- Không gửi nếu user đã mua.
- Cách ≥2h với 2.1 Welcome Sequence.
**Channel:** In-app popup (Premium screen) + push sau 1h nếu chưa convert

---

### 5.7 Checkout Recovery (P1 — MỚI)

**Pilot:** Flow chuyển khoản trước. Sau khi user hoàn thành điền form chuyển khoản nhưng chưa thanh toán.
**Trigger:** Event `PreOrderScr_Continue_Clicked` + không có purchase event trong 30 phút
**Timing:** Push sau 1-2h kể từ abandon. **Không delay 22h-7h** — đây là hot lead, gửi ngay.
**Segment:** Free user đã initiate checkout (điền form chuyển khoản)
**Offer:** Không thêm offer mới (tránh tạo thói quen chờ giảm giá). Chỉ nhắc lại offer đang có nếu đang có sale.
**Angle:** Nhắc nhẹ — "Đơn của bạn đang chờ" + nhắc lại benefit chính của gói đã chọn + mã CK nếu cần
**Suppression:** Max 1 lần/user/event. Không gửi nếu user đã convert. Giữ nguyên trong ngày sale (vì user có pending order).
**Channel:** Push notification
**Priority:** P2 trong queue (cao hơn MKT manual, thấp hơn Transactional)
**Mở rộng sau:** Áp dụng cho các flow thanh toán khác (IAP, card...) khi có event tracking.
**Lưu ý:** Home app hiện đã có section nhắc khi có đơn pending → push bổ sung thêm kênh ngoài app.

---

# Phần 2: Logic, Tần suất & Ưu tiên

## 2.1 Priority Queue

Hệ thống ưu tiên khi có nhiều noti cùng eligible cho 1 user tại cùng thời điểm. Noti priority cao hơn sẽ được gửi, noti thấp hơn bị suppress hoặc delay.

| Priority | Loại noti | Lý do |
|----------|-----------|-------|
| **P1 — Transactional** | Payment confirmation, Subscription status, Checkout Recovery (5.7) | User đang trong flow giao dịch, cần phản hồi ngay. Hot lead. |
| **P2 — Sale Product Auto** | Sale Premium Screen (5.6), Sale NU (5.4) | Behavior-triggered, intent signal cao. Nhưng nhường cho Sale MKT khi trùng ngày. |
| **P3 — Sale MKT** | Sale MKT Open/Social Proof/Urgency (5.1/5.2/5.3) | Revenue driver chính, ngày sale chỉ có 1-2 ngày/tháng — maximize impact. |
| **P4 — Onboarding** | Welcome Sequence (2.1), Feature Discovery (2.2), Permission Priming (2.5) | Quan trọng cho activation nhưng drip theo schedule, có thể delay 1 ngày. |
| **P5 — Learning** | SRS Vocabulary Review (1.1) | Giá trị cao cho retention nhưng chạy hàng ngày — dễ reschedule. |
| **P6 — MKT Manual** | Trend/Chơi chữ, Tính năng, Từ vựng/Quote (nhóm 7, 11) | Engagement content, linh hoạt nhất trong scheduling. |

**Quy tắc áp dụng:**
- Khi 2 noti cùng eligible → gửi noti priority cao hơn, delay noti thấp hơn sang slot tiếp theo hoặc ngày sau.
- Cùng priority → gửi noti có trigger time sớm hơn.

### Ngoại lệ quan trọng

| Tình huống | Xử lý |
|------------|-------|
| Ngày sale + Sale NU trùng | **Suppress Sale NU hoàn toàn** — Sale MKT ưu tiên cho dù user mới tải app |
| Ngày sale + Sale Premium Screen | Suppress Sale Premium Screen — Sale MKT đã cover |
| Ngày sale + SRS | Delay SRS sang ngày sau hoặc gửi buổi tối nếu Sale MKT slot cuối = 20h |
| Ngày sale + Checkout Recovery | **Giữ Checkout Recovery** — user có pending order, không suppress |
| Ngày sale + Onboarding drip | Delay Onboarding sang ngày sau |

## 2.2 Daily Cap

**Nguyên tắc:** Chưa có dữ liệu cho thấy noti ảnh hưởng đến bounce rate → không áp daily cap chung cho cả 2 bộ phận (MKT + Product) vì tốn effort đồng bộ. Cap chỉ áp riêng cho Product Push.

| Bộ phận | Cap | Ghi chú |
|---------|-----|---------|
| **MKT Push** | **Không cap cứng** | Tự quản lý qua content calendar. Ngày thường 1-2 noti, ngày sale 3 noti. |
| **Product Push** | **Max 2 noti/user/ngày** | SRS + Sale auto. Tránh spam từ trigger tự động. |
| **Tổng MKT + Product** | **Không cap chung** | Mỗi bộ phận tự quản. Chỉ cần suppression rules (mục 2.3) để tránh chồng chéo. |

**Lưu ý:** In-app banner/popup không tính là push — không áp bất kỳ cap nào. Nếu sau này có data cho thấy noti gây tăng opt-out hoặc bounce → revisit daily cap chung.

## 2.3 Suppression Rules — Chống chồng chéo MKT × Product

| Rule | Mô tả |
|------|-------|
| **Sale MKT suppress Sale Product** | Ngày sale → tắt Sale NU, Sale Comeback, Sale Premium Screen. Chỉ giữ Checkout Recovery. |
| **Same-type cooldown** | Không gửi 2 noti cùng loại trong 24h (VD: 2 SRS review, 2 Feature Discovery). |
| **Onboarding window** | Welcome Sequence chỉ active 72h đầu. Feature Discovery chỉ active 30 ngày đầu. |
| **Post-purchase silence** | Sau khi user mua Premium → tắt toàn bộ Sale noti (MKT + Product). Chỉ giữ Onboarding (feature discovery Premium). |
| **Opt-out respect** | User tắt noti 1 loại → không gửi loại đó. Không chuyển sang loại khác để bù. |
| **Min gap** | Giữa 2 push bất kỳ → cách tối thiểu 2 tiếng. |

## 2.4 Timing Matrix

| Loại noti | Khung giờ tối ưu | Ghi chú |
|-----------|------------------|---------|
| SRS Review (1.1) | 19-21h | Buổi tối, user sẵn sàng ôn |
| Welcome W1 (2.1) | T+2h sau install | Realtime trigger |
| Welcome W2 (2.1) | T+24h | Realtime trigger |
| Welcome W3 (2.1) | T+72h | Realtime trigger |
| Feature Discovery (2.2) | 19-21h | Buổi tối, user relax |
| Permission Priming (2.5) | In-app, khi mở app | Không phải push |
| Sale MKT Open (5.1) | 8h sáng | Mở sale đầu ngày |
| Sale MKT Social Proof (5.2) | 12h trưa | Mid-day reminder |
| Sale MKT Urgency (5.3) | 20h tối | Đếm ngược cuối ngày |
| Sale NU (5.4) | T+1-2h sau first_open | Intent còn warm |
| Sale Premium Screen (5.6) | T+2-4h sau view | Intent còn warm. 22h-7h → delay 8h sáng |
| Checkout Recovery (5.7) | T+1-2h sau abandon | **Không delay 22h-7h** — hot lead |
| MKT Manual | 7-9h / 11-13h / 19-22h | Theo loại content |

**Tránh:** 22h-7h cho tất cả noti (ngoại trừ Checkout Recovery).

## 2.5 Ví dụ lịch 1 tuần mẫu

**Tuần có 1 ngày sale (Thứ 4):**

| Thứ | Slot 1 (8h) | Slot 2 (12-13h) | Slot 3 (19-21h) | Ghi chú |
|-----|------------|-----------------|-----------------|---------|
| T2 | — | — | SRS Review | 1 noti |
| T3 | — | Feature Discovery (D5) | SRS Review | 2 noti — đúng cap |
| **T4 (SALE)** | **Sale MKT Open** | **Sale MKT Social Proof** | **Sale MKT Urgency** | **3 noti — sale day. SRS delay → T5** |
| T5 | — | — | SRS Review | 1 noti (SRS bù từ T4) |
| T6 | MKT Trend/Chơi chữ | — | SRS Review | 2 noti |
| T7 | — | MKT Tính năng | SRS Review | 2 noti |
| CN | — | — | SRS Review | 1 noti |

**Tuần cho New User (ngày 1-7, không có sale):**

| Ngày | Noti | Loại |
|------|------|------|
| D0 (install) | Permission Priming (in-app) | 2.5 — in-app screen |
| D0 + 2h | Welcome W1: Chào mừng + nudge tra từ | 2.1 |
| D0 + 1-2h (nếu đã action) | Sale NU | 5.4 — nếu không trùng sale day |
| D1 | Welcome W2: Feature cốt lõi #2 | 2.1 |
| D3 | Welcome W3 + Feature Discovery (Sổ tay) | 2.1 + 2.2 (chọn 1, cap 2) |
| D5 | Feature Discovery (Flashcard) + SRS bắt đầu | 2.2 + 1.1 |
| D7+ | SRS Review hàng ngày + MKT manual | Chuyển sang lịch thường |

## 2.6 MKT × Product Sync Protocol

| Khi | MKT cần | Product cần |
|-----|---------|-------------|
| **Đầu tháng** | Gửi calendar noti tháng (ngày sale, event đặc biệt) | Biết ngày nào suppress Sale Product auto |
| **Trước ngày sale** (≥2 ngày) | Brief offer + segment từ Monetization | Config suppress Sale NU/Comeback/Premium Screen |
| **Sau ngày sale** | — | Bật lại Sale Product auto |
| **Khi launch noti mới** | Test A/B, monitor opt-out rate | Event tracking, server push nếu cần |

---

# Phần 3: Hệ thống đánh giá

## 3.1 Measurement Framework

### Nguồn dữ liệu

| Channel | Platform đo | Ghi chú |
|---------|-------------|---------|
| MKT push (Firebase) | Firebase Analytics + GA4 | Delivered, Opened (click), Opt-out. **Lưu ý:** iOS không report Delivered chính xác — dùng Sent làm proxy. |
| Product push (server) | GA4 / server log | Delivered, Opened, Action completed (review từ, mua gói) |
| In-app banner/popup | GA4 | Impression, Click, Dismiss |

### KPI per loại noti

| Loại noti | Primary KPI | Secondary KPI | Guardrail |
|-----------|-------------|---------------|-----------|
| 1.1 SRS Review | **Session after push** (% user mở app & ôn từ) | Words reviewed / session | Opt-out rate < 3%/tháng |
| 2.1 Welcome Sequence | **D1 retention** (% user quay lại ngày 2) | First action completion rate | — |
| 2.2 Feature Discovery | **Feature adoption rate** (% user dùng feature được giới thiệu) | D7 retention | Opt-out rate < 5% (new user nhạy cảm) |
| 2.5 Permission Priming | **Opt-in rate** | — | — |
| 5.1/5.2/5.3 Sale MKT | **CR (push → purchase)** | Revenue per push, AOV | Opt-out rate < 2%/ngày sale |
| 5.4 Sale NU | **NU CR (D0 purchase)** | Revenue per new user | D1 retention không giảm (guardrail) |
| 5.6 Sale Premium Screen | **CR (view Premium → purchase within 24h)** | Time to convert | Opt-out rate < 2%/tuần |
| 5.7 Checkout Recovery | **Recovery rate** (% complete payment sau push) | Time to complete | — |

## 3.2 Target Benchmarks

Dựa trên EdTech industry averages + điều chỉnh cho Mazii (dictionary app, lower engagement baseline so với Duolingo-type apps):

| KPI | EdTech Average | Mazii Target | Ghi chú |
|-----|---------------|-------------|---------|
| Push Open Rate (all) | 5-8% | **6%** | iOS thấp hơn Android ~2-3% |
| Push Open Rate (SRS) | — | **10-15%** | Personalized, high relevance |
| Push Open Rate (Sale MKT) | 3-5% | **4-6%** | 3 noti/ngày sale → tổng reach cao hơn |
| Opt-out Rate (monthly) | 1-3% | **< 2%** | Theo dõi weekly, alert nếu > 1.5% |
| D1 Retention (with Welcome) | 25-35% | **30%+** | So với baseline không có Welcome |
| D7 Retention (with SRS) | 15-25% | **20%+** | SRS là retention lever chính |
| Checkout Recovery Rate | 5-15% | **8-10%** | Pilot flow chuyển khoản trước |
| Permission Opt-in Rate | 50-65% (với priming) | **55%+** | Baseline không priming ~35-45% |

## 3.3 Retention Impact Tracking

**Cohort comparison:** Noti vs No-noti

| Metric | Đo gì | Cách đo |
|--------|-------|---------|
| D1 Retention | Welcome Sequence impact | Cohort có Welcome vs không (A/B hoặc trước/sau) |
| D7 Retention | SRS + Feature Discovery impact | Cohort SRS on vs off |
| D14 Retention | Full noti stack impact | Cohort full noti vs minimal |
| D30 Retention | Long-term habit | Cohort full noti vs minimal |

**Guardrails cho retention:**
- Nếu D1 retention giảm > 5% sau khi thêm noti mới → dừng, investigate
- Nếu opt-out rate tăng > 50% WoW → dừng, rollback

## 3.4 A/B Test Framework

| Biến số test | Ví dụ | Chỉ số đo | Sample size tối thiểu |
|-------------|-------|-----------|----------------------|
| **Timing** | SRS 19h vs 21h | Open rate, Session after push | 5.000 users/variant, 2 tuần |
| **Angle** | Sale MKT: benefit vs urgency vs social proof | CR, Revenue per push | 3.000 users/variant, 1 sale day |
| **Frequency** | SRS 1x/ngày vs 2x/ngày | D7 retention, Opt-out rate | 5.000 users/variant, 4 tuần |
| **Content** | Personalized vs generic | Open rate, Click-to-action | 3.000 users/variant, 2 tuần |
| **Timing Sale Premium** | 2h vs 4h vs 24h delay | CR within 48h | 2.000 users/variant, 4 tuần |

**Decision criteria:**
- Significance: p < 0.05
- Practical significance: Δ > 10% relative improvement cho primary KPI
- Guardrail check: opt-out rate không tăng quá 20% relative

## 3.5 iOS Received Gap — Workarounds

iOS không report `Delivered` event chính xác (vì notification service extension không phải lúc nào cũng fire). Workarounds:

| Approach | Mô tả | Accuracy |
|----------|-------|----------|
| **Sent as proxy** | Dùng Firebase Sent thay Delivered. Overcount ~10-15% (DND, uninstall) | ~85-90% |
| **Open Rate = Opened / Sent** | Chấp nhận rate thấp hơn thực tế | Consistent để so sánh trend |
| **Server-side tracking** | Product push đo qua server log (gửi thành công hay không) | ~95% cho Product push |

**Khuyến nghị:** Dùng `Sent` làm denominator cho tất cả rate calculations. So sánh iOS vs Android riêng, không gộp.

## 3.6 Action Items — Cần Product Implement

| # | Action | Noti liên quan | Priority | Ghi chú |
|---|--------|----------------|----------|---------|
| 1 | Server push infrastructure cho SRS | 1.1 | Cao | Product đã đồng ý, sync cuối T4/2026 |
| 2 | FSRS calculation (R, S per word) | 1.1 | Cao | Product có S sẵn |
| 3 | Welcome drip scheduling (T+2h/24h/72h) | 2.1 | Cao | |
| 4 | Feature Discovery drip (Day 3/5/8/14) | 2.2 | Cao | Cần user data xác nhận feature order |
| 5 | Permission Priming screen trong Onboarding | 2.5 | Trung bình | Đã đề xuất kết hợp Onboarding + SRS |
| 6 | Premium screen view duration tracking | 5.6 | Trung bình | Cho trigger 2-4h delay |
| 7 | Sale NU suppress khi trùng Sale MKT | 5.4 | Trung bình | Server-side logic |
| 8 | Checkout Recovery push (event PreOrderScr_Continue_Clicked) | 5.7 | Trung bình | Pilot flow chuyển khoản |
| 9 | GA4 event standardization cho noti tracking | All | Cao | UTM params, custom events |
| 10 | Noti opt-out tracking per type | All | Trung bình | Hiện chỉ có global opt-out |

---

## Roadmap triển khai đề xuất

| Phase | Timeline | Loại noti | Dependency |
|-------|----------|-----------|------------|
| **Phase 1** | T5/2026 | 1.1 SRS Review (cải thiện) + 5.1/5.2/5.3 Sale MKT (cải thiện angle) | Product: FSRS server push |
| **Phase 2** | T5-T6/2026 | 2.1 Welcome Sequence + 2.5 Permission Priming + 5.4 Sale NU (cải thiện suppression) | Product: drip scheduling, Onboarding screen |
| **Phase 3** | T6/2026 | 5.6 Sale Premium Screen (timing 2-4h) + 5.7 Checkout Recovery (pilot CK) | Product: view duration tracking, event trigger |
| **Phase 4** | T7/2026 | 2.2 Feature Discovery Drip | User data analysis + Product: drip engine |
| **Ongoing** | Mỗi tháng | A/B test, monitor KPI, optimize | GA4 tracking standardization |

---

## Bước tiếp theo

1. **Product review** proposal này → chốt loại noti triển khai + timeline
2. **Tạo HTML visualization** từ proposal đã duyệt → dùng làm việc với Product team
3. **Sau Product chốt:** Update KB (`noti-system.md`) + tạo KB mới (`noti-frequency-rules.md`)
4. **Pending:** Lấy user data cho 2.2 Feature Discovery Drip → xác nhận feature order
