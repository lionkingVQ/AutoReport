---
title: "Bunpo — bóc tách nhóm tính năng tạo D1 retention 29–32% (JP / ID / PH) và gap với Migii JLPT"
date: 2026-10-22
tags: [market-research, competitor, bunpo, retention, onboarding, truc-0, migii-jlpt]
---

# Bunpo — vì sao D1 đạt 29–32%? Bóc tách theo nhóm tính năng

> **Input**: theo thông tin user cung cấp, D1 của Bunpo tại JP, ID và PH thường ở mức **29–32%**. Con số này không có trong repo nên báo cáo dùng nó như giả định đầu vào. Để so sánh, Migii JLPT có D1 **18–22%** trong T1–T9/2026 ([[2026-07-product-health-retention-BU2]], [[2026-Q3-bo-tong-ket-q3-t9-ke-hoach-q4-t10]]).
> **Nguồn về Bunpo** (crawl bằng Agent Reach ngày 22/10/2026):
> - Metadata 21 màn onboarding iOS bản v3.25.0 trên Appllama (https://appllama.io/apps/1279720052/bunpo-language-learning).
> - Help center bunpo.app: các trang reminders, practice-review-tool, platinum-subscription, progress-sync.
> - Version history App Store và Google Play.
> - Review có ảnh chụp màn hình trên app-liv.jp (10/2026) và note.com (07/10/2026); video walkthrough trên YouTube (03/2026); review store.
> **Dữ liệu nội bộ dùng để đối chiếu**: [[2026-10-06-topik-feature-effectiveness-t1-t9]], [[2026-10-12-topik-widget-flow-evaluation]], [[2026-10-14-topik-fsrs-phase3-evaluation-update]], [[2026-04-10-jlpt-app-ux-review]], [[jlpt-overview]].
> **Ký hiệu**: **[XN]** = thấy trực tiếp trong nguồn · **[CXN]** = suy luận. Mọi quan hệ giữa tính năng và D1 trong báo cáo là **giả thuyết có căn cứ**, chưa phải đo nhân quả, vì Bunpo không công bố dữ liệu nội bộ.
> Báo cáo liên quan: [[2026-10-22-bunpo-90-ngay-tinh-nang-event-jp-id-ph]] · [[2026-10-12-bunpo-12-thang-cap-nhat-jp-id-ph]].

---

## 0. TL;DR

1. **D1 cao của Bunpo không đến từ một tính năng "thần kỳ" nào.** Nó đến từ việc **toàn bộ hành trình ngày 0 được thiết kế để cài sẵn lý do và kênh quay lại ngày 1**, trước khi user kịp rời app. Hành trình có 5 lớp, xếp theo mức tác động ước tính lên D1:

   | # | Nhóm | Tác động ước tính | Ý chính |
   |---|---|---|---|
   | ① | **Kích hoạt không ma sát** | Cao nhất | Không bắt đăng ký, không có paywall trước bài 1, bài đầu dưới 4 phút, nói và được chấm ngay |
   | ② | **Cam kết trong onboarding** | Cao | Mục tiêu học → mục tiêu phút/ngày → mục tiêu streak 3/7/14 ngày; ăn mừng "first streak target" ngay ngày 0 |
   | ③ | **Cài sẵn kênh nhắc ngay trong onboarding** | Cao | Màn giải thích trước khi xin quyền thông báo, đặt sau màn chọn daily goal; 5 màn hướng dẫn gắn widget; Smart scheduling, email, Live Activity |
   | ④ | **Nội dung tự tạo lý do quay lại** | Trung bình–cao | SRS đưa bài ôn đến hạn sau 4–6 giờ; monthly challenge |
   | ⑤ | **Game hóa và cảm xúc** | Trung bình với D1, cao hơn với D7+ | Streak calendar, XP, combo, League (khóa lúc đầu), avatar, nhân vật Kiki, animation, icon theo mùa |

2. **Bằng chứng nội bộ củng cố giả thuyết** (từ Migii TOPIK, mới là tương quan):
   - User **hoàn thành ít nhất 1 bài ngay ngày 0 có D1 30,5%**, so với 17,7% ở nhóm không hoàn thành. Mức 30,5% gần như trùng với D1 của Bunpo.
   - User **dùng FSRS** có D1 52,2%, so với 30,2% ở nhóm không dùng flashcard.
   - User **có widget** (premium) có D1 52,8%, so với 43,9% ở nhóm không có.
   - Cả 3 đòn bẩy này **Migii JLPT đều chưa có**. Event `daily_reminder_*` của JLPT cũng đã về 0 từ T8.
3. **Phát hiện ngược với khuyến nghị cũ**: onboarding của Bunpo **dài tới 21 màn**, dài hơn 8 bước của Migii JLPT, nhưng vẫn đạt D1 cao. Lý do là mỗi màn đều là một **cam kết** (mục tiêu, phút/ngày, streak) hoặc một **lần cài kênh nhắc** (thông báo, widget), và **không có màn nào gây ma sát** như bắt đăng nhập hay paywall. Vì vậy với JLPT, **cần bỏ ma sát, không cần cắt số bước**. Đây là điều chỉnh cho khuyến nghị "rút onboarding xuống ≤4 bước" trong [[2026-04-10-jlpt-app-ux-review]].
4. **Lưu ý khi so sánh**:
   - Ở JP, Bunpo là sản phẩm **AI英会話** (người Nhật học tiếng Anh), không phải app học tiếng Nhật.
   - Bunpo học tổng quát, không theo mùa thi.
   - Nguồn user chủ yếu là organic từ short-video, rating 4,9★.

   Do đó một phần chênh lệch 8–12pp đến từ **chất lượng traffic và loại sản phẩm**, không hoàn toàn do tính năng. Ước tính hợp lý: Migii JLPT có thể lên **D1 khoảng 24–26%** nếu áp dụng các lớp ①–④, chứ không nên kỳ vọng 30%. Cách tính ở mục 4.

---

## 1. Hành trình ngày 0 → ngày 1 của Bunpo (dựng lại)

| Thời điểm | Màn / sự kiện | Cơ chế retention | Nguồn |
|---|---|---|---|
| Phút 0 | Splash → Welcome: Kiki chào, có 2 nút "Get started" và "I already have an account" | **Không bắt đăng ký**, có guest mode | [XN] Appllama; help progress-sync |
| Phút 0–1 | Onboarding Intro → Setup Intro: nhân vật nói chuyện qua speech bubble | Cá nhân hóa, tạo cảm giác có người dẫn đường | [XN] Appllama |
| Phút 1 | Chọn ngôn ngữ → "Biết Bunpo từ đâu" (2 màn) | Đo attribution | [XN] |
| Phút 1–2 | **Goal Selection → Motivation Confirmation** | **Cam kết lần 1**: user tự nói lý do học, app xác nhận lại | [XN] |
| Phút 2 | **Proficiency Selection → Beginner Social Proof** | Giảm lo âu ("nhiều người cũng bắt đầu từ đây") | [XN] |
| Phút 2 | Course Recommendation | Trả lời ngay câu hỏi "học gì", không bắt user tự chọn giữa nhiều module | [XN] |
| Phút 2–3 | **Daily Goal Selection** (5/10/15/30 phút) | **Cam kết lần 2**: user chọn con số cụ thể | [XN] app-liv |
| Phút 3 | **Notification Prompt Guide → Notification Permission** | Màn giải thích **đặt ngay sau khi chọn daily goal**, nên lời xin quyền có lý do rõ: "nhắc bạn giữ mục tiêu" → tỷ lệ cho phép cao [CXN] | [XN] thứ tự màn |
| Phút 3–4 | **Widget Setup: Intro → Hold → Edit → Add Menu → Search Guide** | **Cài sẵn kênh nhắc thụ động**: streak hiện trên màn hình chính mỗi lần mở điện thoại | [XN] 5 màn |
| Phút 4 | Onboarding Benefits → Course Home (có Promo Banner) | Paywall chỉ dạng **banner**, không chặn đường vào bài | [XN] |
| Phút 4–8 | **Bài 1, dưới 4 phút**: Kiki dẫn, flashcard, **nói ngay** ("お話しください Hello!"), chấm phát âm có tick xanh, sai thì nói lại, chạm từng từ để luyện | **First win ở dạng nói**, mức cảm xúc cao hơn một câu trắc nghiệm đúng | [XN] app-liv, note.com |
| Phút 8 | Lesson Encouragement → Lesson Results (XP, thời gian, số câu đã nói, độ chính xác) | Cho user thấy ngay mình tiến bộ | [XN] |
| Phút 8–9 | **Daily Streak → "Streak Target Reached" → Streak Goal Selection (3/7/14 ngày)** | **Cam kết lần 3**: mốc 3 ngày gần nên dễ đạt; được ăn mừng "first streak target" **ngay ngày 0** | [XN] Appllama, YouTube 03/2026 |
| Phút 9 | Discount Offer (rương báu), trial 7 ngày | Đặt sau first win, không chặn trước | [XN] |
| Giờ 4–6 | **Bài ôn SRS đến hạn** (review "blocked for 4 hours", ôn được "every 4–6 hours") | Có **nội dung mới chờ sẵn** để quay lại trong ngày hoặc sáng hôm sau | [XN] review store; help SRS |
| Giờ 0–24 | Widget streak; **Practice reminder theo giờ user chọn hoặc "Smart scheduling"**; email reminder (từ 09/2026); thông báo Streak Guard, League, weekly progress | Nhiều lớp kích hoạt: chủ động (push, email) và thụ động (widget) | [XN] help reminders |
| Ngày 1 | Mở app → streak 2/3 → thêm bài ôn SRS → thêm bài mới | Vòng lặp khép kín | [CXN] |

**Chưa xác định được**: nội dung và giờ gửi thực tế của push/email, điều kiện mở khóa League, ranh giới free/paid của streak cơ bản.

---

## 2. Bóc tách 5 nhóm tính năng

### ① Kích hoạt không ma sát: tác động D1 cao nhất

| Thành phần | Bunpo | Ship |
|---|---|---|
| Guest mode, không bắt đăng ký trước khi học | Tiến độ lưu trên máy, đăng nhập sau để đồng bộ | Thường trực [XN] |
| Không có paywall chặn trước bài 1 | Paywall chỉ là banner ở Home; khóa nội dung từ khoảng bài 3–8 | [XN] |
| Bài đầu rất ngắn | Dưới 4 phút; app tự chọn khóa cho user | [XN] |
| First win ở dạng **nói** | Chấm phát âm ngay, tick xanh, nói lại khi sai, chạm từng từ | Speaking từ 2025–2026; chấm điểm AI cho speaking lesson trên Android từ 23/09/2026 [XN] |
| Nhân vật dẫn dắt | Kiki và linh vật cáo xuất hiện xuyên suốt onboarding và bài học | [XN] |

**Vì sao quan trọng nhất**: D1 phụ thuộc chủ yếu vào việc user **có kịp nhận được giá trị trong phiên đầu không**. Số liệu TOPIK của mình cho thấy hoàn thành ít nhất 1 bài ở ngày 0 tạo chênh **+12,8pp D1** (30,5% so với 17,7%). Toàn bộ thiết kế của Bunpo nhằm đẩy gần 100% user mới vào một bài học trong vòng 5 phút đầu.

### ② Cam kết trong onboarding (commitment devices): tác động cao

- Có **3 lần cam kết tăng dần**:
  1. Mục tiêu học, kèm màn xác nhận động lực.
  2. Daily goal 5/10/15/30 phút.
  3. Streak goal 3/7/14 ngày, chọn **sau** bài đầu, khi user đang có hứng.
- Cả ba đều là lựa chọn **do user tự đưa ra**, nên tạo hiệu ứng nhất quán (consistency bias): đã chọn "10 phút/ngày, 3 ngày" thì ngày mai dễ quay lại hơn [CXN].
- **"First streak target reached" được ăn mừng ngay ngày 0**: user bắt đầu với một thành tích có sẵn, nên mất streak trở thành một mất mát cụ thể (loss aversion).
- Social proof ("Beginner Social Proof") và Course Recommendation giảm lo âu và giảm số lựa chọn user phải tự đưa ra.

### ③ Cài sẵn kênh nhắc ngay trong onboarding (trigger stack): tác động cao

| Kênh | Chi tiết | Ship |
|---|---|---|
| Xin quyền thông báo **có ngữ cảnh** | Màn giải thích đặt ngay sau Daily Goal, rồi mới hiện popup của hệ thống | Onboarding hiện tại [XN] |
| Practice reminder | User chọn giờ, **hoặc** bật "Smart scheduling" để app tự chọn giờ tốt nhất khi user quên học | [XN] help |
| Email reminder | Kênh dự phòng khi user tắt push | 09/2026 (Android 3.23.1) [XN] |
| Thông báo Streak Guard, League, weekly progress | Thông báo theo sự kiện, mang ý nghĩa "sắp mất streak" hoặc "bị vượt hạng" | 03–08/2026 [XN] |
| **Widget streak** | **5 màn hướng dẫn gắn widget ngay trong onboarding**, nên user không cần tự tìm | Widget từ 04/2026, đưa vào onboarding [XN] |
| Live Activity / Dynamic Island | Hiện tiến độ bài đang học trên màn khóa | 05/2026 [XN] |
| Focus Mode | Chặn app gây xao nhãng đến khi xong bài, giúp **hoàn thành phiên** | 20/10/2026 [XN] |

**Điểm khác biệt lớn nhất so với các app cùng ngành**: Bunpo **không chờ user tự khám phá** widget hay reminder mà cài sẵn cả hai trong 4 phút đầu. Số liệu TOPIK cho thấy chỉ khoảng 5,8% user vào Từ vựng tự thêm widget ([[2026-10-12-topik-widget-flow-evaluation]]). Đó là mức adoption khi để user tự tìm.

### ④ Nội dung tự tạo lý do quay lại: tác động trung bình–cao

- **SRS**: mỗi bài đẩy vài mục vào hàng ôn; ôn đúng thì khoảng cách dài dần, tối đa khoảng 6 tháng [XN help]. Review store cho biết lượt ôn bị khóa khoảng 4 giờ và ôn được mỗi 4–6 giờ [XN]. Như vậy **ngay tối ngày 0 hoặc sáng ngày 1 đã có bài ôn đến hạn**, và push nhắc học có nội dung cụ thể ("có X câu cần ôn").
- **Monthly challenge**, ví dụ 20 bài hoặc 15 lượt ôn, có huy chương [XN]. Tác dụng chủ yếu với D7–D30.
- **Bài ngắn, cấu trúc cố định**: intro → ngữ pháp → flashcard → tip → nói → bài tập. Chi phí bắt đầu một bài thấp.
- Bằng chứng nội bộ: user TOPIK dùng FSRS có D1 52,2%, so với 30,2% ở nhóm không dùng flashcard ([[2026-Q3-bo-tong-ket-q3-t9-ke-hoach-q4-t10]]). Có selection bias, nhưng chiều tác động trùng với Bunpo.

### ⑤ Game hóa và cảm xúc: tác động trung bình với D1, cao hơn với D7+

| Thành phần | Vai trò | Ship / ghi chú |
|---|---|---|
| Streak calendar, Streak Guard | Giữ chuỗi; Streak Guard (đóng băng streak) giảm số ca bỏ app vì vừa mất chuỗi | Streak Guard nằm trong quyền lợi **Platinum** [XN] |
| XP, combo đúng liên tiếp, animation, âm thanh quiz | Feedback tức thì trong bài | 04/2026 [XN] |
| **League** (khóa lúc đầu) | Màn "Leagues Locked" biến chính League thành mục tiêu mở khóa | [XN]; điều kiện mở khóa chưa rõ |
| Avatar trên bảng xếp hạng League | Cá nhân hóa, tăng gắn bó với League | 28/08–05/09/2026 [XN] |
| Kiki và AI voice/video call | Trải nghiệm có cảm xúc, nhưng **gói trong Platinum**, nên user free gần như không dùng được ở ngày 0 | [XN] → tác động chủ yếu lên conversion và retention của user trả phí, ít tác động lên D1 [CXN] |
| Icon theo mùa (sakura), tone mùa vụ trong release note | Tạo cảm giác app luôn "sống" | [XN] |

> **Điểm đáng chú ý về monetization**: Bunpo đưa **League, Streak Guard và Monthly Challenge vào quyền lợi Platinum** [XN help platinum]. Họ thu tiền từ chính thói quen học: streak cơ bản là mồi cho user free, còn bảo vệ streak và thi đua là phần trả phí [CXN].

### Yếu tố không phải tính năng (cần trừ ra khi so sánh)

| Yếu tố | Tác động lên D1 |
|---|---|
| Nguồn user: organic từ short-video, có intent "muốn nói được" | Tăng D1 |
| Tỷ trọng iOS cao ở JP và tăng mạnh ở ID/PH ([[2026-10-12-bunpo-12-thang-cap-nhat-jp-id-ph]]) | Tăng D1, vì iOS thường có retention cao hơn Android |
| Học tổng quát, không theo mùa thi | Tăng D1 đều quanh năm, trong khi D1 của Migii dao động theo mùa thi (JLPT T7 tụt từ 22,2% xuống 19,9%) |
| JP là sản phẩm AI英会話 khác hẳn | Không so trực tiếp được với Migii JLPT ở JP |

---

## 3. Gap với Migii JLPT (đối chiếu cả TOPIK, nơi đã có dữ liệu)

| Lớp | Bunpo | Migii JLPT (10/2026) | Migii TOPIK | Bằng chứng nội bộ |
|---|---|---|---|---|
| ① Đăng ký trước khi dùng | Không (guest mode) | **Bắt đăng nhập** trong onboarding (Android: Google Sign-In trước khi chọn level; iOS: 3 màn login/register) | Có cho phép skip | HSK: 62% bấm skip màn sign-up → user bị chặn sẽ bỏ app |
| ① First win dưới 5 phút | Bài 1 dưới 4 phút, app chọn sẵn | Vào Home có 5 tab, user tự chọn kỹ năng hoặc đề thi | Tương tự | TOPIK: 25,5% NU hoàn thành ít nhất 1 bài ngày 0 → **D1 30,5% so với 17,7%** |
| ② Mục tiêu và daily goal | 3 lần cam kết | Chỉ chọn level N5–N1 | Chọn level (15,3% không chọn, nhóm này D1 chỉ 4,3%) | User không chọn level có D1 thấp gấp 4 lần |
| ③ Xin quyền thông báo có ngữ cảnh | Ngay sau daily goal | Không có màn giải thích; **`daily_reminder_*` = 0 từ T8** | Có daily_reminder | — |
| ③ Widget cài trong onboarding | 5 màn hướng dẫn | **Không có widget** | Có widget, user tự tìm (5,8%) | Premium có widget: D1 52,8% so với 43,9% |
| ④ SRS / bài ôn đến hạn | Có, 4–6 giờ | **Không có** | FSRS (01/10, còn lỗi map rating) + Wrong drill | FSRS: D1 52,2% so với 30,2% |
| ⑤ Streak / Daily Mission | Có + Streak Guard | **Không có** (Trục 0 chưa ship) | Không có | — |
| ⑤ Thi đua | League + avatar | Đấu trường (Arena) | Đấu trường TV | — |
| ⑤ AI có cảm xúc | Kiki voice/video (Platinum) | Migii Sensei: adoption 8,5%, D1 của tính năng 16% | — | AI tutor chưa thành thói quen |

> ⚠️ **Xung đột chiến lược** (nhắc lại từ [[2026-Q3-bo-tong-ket-q3-t9-ke-hoach-q4-t10]]): [[STRATEGY_4M_2026-2028]] v2.3, mục D6, đặt **Trục 0 là prerequisite bắt buộc**, với target D1 ≥22%, D30 Android ≥2,5%, DAU/MAU ≥9%. Thực tế đến hết T9, Retention Bundle **chưa ship trên JLPT và HSK**, và kế hoạch Q4 của cả Product lẫn Marketing **không có action Trục 0**. Nghiên cứu Bunpo cho thấy chính các thành phần Trục 0 (streak, daily goal, SRS, reminder, onboarding) là những gì tạo ra mức D1 mà Migii chưa đạt.

---

## 4. Ước tính dư địa D1 cho Migii JLPT

Dùng tỷ lệ của TOPIK để ước tính (chỉ là tương quan và có selection bias, nên xem như ước lượng định hướng):

- D1 ≈ (% NU hoàn thành ít nhất 1 bài ngày 0) × 30,5% + (phần còn lại) × 17,7%.
- Với tỷ lệ hiện tại 25,5%: 0,255 × 30,5 + 0,745 × 17,7 ≈ **21,0%**, khớp với D1 thực tế của TOPIK (21,0%).

| Kịch bản | % hoàn thành bài ngày 0 | D1 ước tính | Đòn bẩy |
|---|---|---|---|
| Hiện tại | ~25% | ~21% | — |
| Bỏ ma sát + first win có dẫn dắt (lớp ①) | 45% | **~23,5%** | Bỏ bắt login, vào thẳng mini-practice 10 câu theo level |
| ① + cam kết + kênh nhắc (②③) | 55–60% | **~24,5–25,5%** | Daily goal, màn giải thích xin quyền thông báo, widget |
| ①–④ (thêm SRS ôn lỗi sai đến hạn) | 60% + hiệu ứng SRS | **~25–27%** | Bài ôn đến hạn trong 24 giờ |
| Mức Bunpo | — | 29–32% | Phần còn lại phụ thuộc chất lượng traffic và loại sản phẩm (xem mục 2) |

→ Mục tiêu Trục 0 **D1 ≥22% có thể đạt chỉ với lớp ①**. Lớp ②–④ mới là phần đẩy D7 và D30 (khoảng D1→D7 hiện đang mất 72–76% user).

---

## 5. Đề xuất cho Migii JLPT (theo thứ tự công sức/tác động, khớp Trục 0)

| Ưu tiên | Việc | Học từ Bunpo | Công sức | KPI |
|---|---|---|---|---|
| **P0 – Q4/2026** | **Bật lại `daily_reminder` + thêm màn giải thích trước khi xin quyền thông báo**, đặt ngay sau khi user chọn level và kỳ thi | Lớp ③ | S | Tỷ lệ cho phép thông báo; D1 |
| **P0 – Q4/2026** | **First win ngày 0**: chọn level → vào thẳng **mini-practice khoảng 3 phút** (10 câu theo level, có giải thích) → màn kết quả có ăn mừng. **Dời đăng nhập ra sau** bài đầu (đồng bộ với hướng "Bỏ Login để Purchase" đang làm) | Lớp ① | M | % NU hoàn thành bài ngày 0 (baseline JLPT cần đo, TOPIK là 25,5%) |
| **P0 – H1/2027** | **Daily goal + streak** (mục tiêu 3/7 ngày, ăn mừng mốc đầu ngay ngày 0) **+ widget streak** dùng lại widget TOPIK, có hướng dẫn gắn ngay trong onboarding | Lớp ②③ | M–L | D1, D7, DAU/MAU |
| **P1 – H1/2027** | **Ôn lỗi sai SRS** (dùng lại FSRS và Wrong drill của TOPIK): câu sai ngày 0 được lên lịch ôn trong 24 giờ; push nhắc kèm số câu cụ thể ("có 7 câu N3 cần ôn") | Lớp ④ | M | D1/D7 của nhóm có bài ôn đến hạn |
| **P2** | Gắn Đấu trường làm **mục tiêu mở khóa** sau 3 ngày streak; monthly challenge gắn với **đếm ngược ngày thi** | Lớp ⑤ | M | D7–D30 |
| Cân nhắc | **Streak Freeze là quyền lợi Premium**, giống cách Bunpo đưa Streak Guard vào gói trả phí | Monetization | S | CR, renewal |

**Không nên học theo**:
- Khóa nội dung từ khoảng bài 3, vì đây là nguồn review 1★ lớn nhất của Bunpo.
- Ẩn gói rẻ.
- Đặt toàn bộ phần AI có cảm xúc sau paywall.

Migii có định vị exam-readiness và giá local, nên nên giữ **bài đầu và bài ôn lỗi sai miễn phí**.

**Đề xuất kiểm chứng trước khi build** (dữ liệu nội bộ, BigQuery JLPT):
1. Đo % NU JLPT hoàn thành ít nhất 1 bài ở ngày 0 và D1 theo nhóm, để xác nhận tỷ lệ 30,5/17,7 của TOPIK cũng đúng với JLPT.
2. Xác nhận `daily_reminder_*` đang tắt thật hay chỉ mất tracking.
3. Đo tỷ lệ bỏ app ở màn đăng nhập của onboarding JLPT.

---

## 6. Giới hạn

- D1 29–32% của Bunpo là dữ liệu user cung cấp, chưa kiểm chứng được nguồn và cách tính (theo cohort hay theo ngày; có gồm Android không).
- Thứ tự 21 màn onboarding lấy từ iOS v3.25.0; ảnh màn hình bị khóa. Có thể khác trên Android hoặc giữa các nước.
- Chưa có nội dung và tần suất push/email thực tế, chưa rõ điều kiện mở khóa League, chưa rõ ranh giới free/paid của streak cơ bản.
- Các con số D1 theo tính năng của Migii là **tương quan** (có selection bias), không phải kết quả A/B test.
