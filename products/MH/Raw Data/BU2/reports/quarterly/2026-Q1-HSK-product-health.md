# Migii HSK — Đánh giá sức khỏe sản phẩm Q1/2026

**Ngày phân tích:** 2026-04-10
**Nguồn dữ liệu:** GA4 (01/01 – 31/03/2026), In-App Survey, HSK Overview
**Branch:** Migii-HSK

---

## 1. Tổng quan Q1

| Chỉ số | Giá trị | Đánh giá |
|---|---|---|
| Active Users (Q1) | **146,974** | |
| New Users | 83,314 (56.7% tổng) | Lượng new user lớn nhưng retention thấp |
| Sessions | 432,276 | |
| Sessions/User | 2.94 | Thấp — user quay lại ít |
| Engagement Rate | 78.6% | Khá |
| Avg Session Duration | **25m 37s** | Tốt cho education app |
| CSAT (In-App Survey) | **84.3%** (4.41/5) | Tốt |
| D30 Retention | **1.41%** 🔴 | Rất thấp — vấn đề nghiêm trọng nhất |

---

## 2. Xu hướng theo tháng

### 2.1 Active Users & New Users

| Tháng | DAU trung bình | New Users/ngày TB | Engagement Rate |
|---|---|---|---|
| Tháng 1 | ~3,600 (spike 14,246 ngày 14/01) | ~800 | 77% |
| Tháng 2 | ~2,900 | ~700 | 75% |
| Tháng 3 | ~3,900 | ~1,080 | 79% |

**Nhận xét:**
- **Tháng 1**: Spike bất thường ngày 14/01 (14,246 DAU vs ~3,500 bình thường) — có thể do campaign UA hoặc feature launch
- **Tháng 2**: Sụt giảm rõ rệt (DAU giảm ~20% vs T1), đặc biệt nửa cuối tháng (15-16/02 chỉ ~2,100 DAU)
- **Tháng 3**: Phục hồi mạnh — DAU tăng ~35% so với T2, new users tăng ~54%. Đây là tháng tốt nhất Q1

### 2.2 Session Duration theo tháng

Avg session duration dao động **17-34 phút/ngày**, tương đối ổn định. Không có dấu hiệu suy giảm engagement depth.

---

## 3. Phân tích luồng tính năng chính

### 3.1 Onboarding Funnel

| Bước | Event | Users Q1 | Drop-off |
|---|---|---|---|
| First Open | `first_open` | 67,253 | — |
| Onboarding View | `obd_scr_view` | 68,019 | ~0% (tốt) |
| Get Started Click | `obd_scr_get_started_click` | 66,874 | **1.7%** ✅ |
| Sign-up View | `obd_signup_scr_view` | 44,865 | **32.9%** 🟡 |
| Google Sign-in | `obd_google_click` | 39,722 | **11.5%** |
| Skip Sign-up | `obd_signup_skip_click` | 27,810 | — |
| Notification Reminder | `noti_reminder_scr_view` | 66,874 | — |
| Noti Continue | `noti_reminder_continue_click` | 51,177 | **23.5%** |
| Choose Level | `choose_level_scr_view` | 71,158 | — |
| Level Continue | `choose_level_continue_click` | 69,526 | **2.3%** ✅ |
| LFO (Learn for Onboard) | `lfo_scr_view` | 75,189 | — |
| LFO Continue | `lfo_continue_click` | 67,962 | **9.6%** |
| Home Screen | `home_scr_view` | 103,475 | — |

**Vấn đề chính:**
- **Sign-up barrier**: 33% drop từ Get Started → Sign-up View. User bị chặn bởi màn đăng ký
- Skip rate cao: 27,810/44,865 = **62%** user chọn skip sign-up → không có account để re-engage

### 3.2 Exam Funnel (Core Feature — 51,525 users)

| Bước | Event | Users | Drop-off từ bước trước |
|---|---|---|---|
| Xem danh sách đề thi | `trial_exam_scr_view` | 51,525 | — |
| Chọn level | `trial_exam_level_click` | 40,488 | **21.4%** |
| Chọn đề thi | `trial_exam_full_click` | 32,461 | **19.8%** |
| Đang làm đề | `trial_exam_full_doing_scr_view` | 30,087 | **7.3%** |
| Nộp bài | `trial_exam_full_submit_click` | 16,981 | **43.5%** 🔴 |
| Xem kết quả | `trial_exam_full_result_scr_view` | 10,348 | **39.1%** 🔴 |
| Xem chi tiết đáp án | `trial_exam_adv_result_ans_detail_click` | 6,450 | 37.7% |
| Xem giải thích | `explain_question_click` | 21,557 | — |

**Vấn đề nghiêm trọng:**
- **Completion rate rất thấp**: Chỉ **16,981/30,087 = 56.4%** user bắt đầu làm đề thực sự nộp bài
- **43.5% bỏ ngang** trong khi đang làm đề → đề quá dài, quá khó, hoặc UX có vấn đề
- Từ view đến nộp bài: chỉ **33% conversion** (51,525 → 16,981)

### 3.3 Online Trial Exam (Đấu trường)

| Bước | Event | Users |
|---|---|---|
| Xem đấu trường | `online_trial_exam_scr_view` | 38,169 |
| Đang thi | `online_trial_exam_doing_scr_view` | 6,253 |
| Xem kết quả | `online_trial_exam_result` | 11,327 |

- **Participation rate**: 6,253/38,169 = **16.4%** 🔴 — Quá thấp. Đa số user chỉ xem rồi thoát
- CR từ ARENA60 chỉ 2.01% (target 3%) theo HSK overview

### 3.4 Listening Practice

| Bước | Event | Users |
|---|---|---|
| Intro | `listen_intro_scr_view` | 37,072 |
| Chọn bài | `listen_kind_click` | 28,917 |
| Bắt đầu | `listen_kind_start_click` | 33,730 |
| Đang luyện | `listen_kind_doing_scr_view` | 31,622 |
| Nộp bài | `listen_kind_submit_click` | 17,595 |

- **Submit rate**: 17,595/31,622 = **55.6%** — tương tự Exam, ~44% bỏ ngang

### 3.5 Reading Practice

| Bước | Event | Users |
|---|---|---|
| Intro | `read_intro_scr_view` | 26,691 |
| Chọn bài | `read_kind_click` | 24,699 |
| Bắt đầu | `read_kind_start_click` | 24,656 |
| Đang đọc | `read_kind_doing_scr_view` | 24,601 |
| Nộp bài | `read_kind_submit_click` | 14,190 |

- **Submit rate**: 14,190/24,601 = **57.7%** — cùng pattern: ~42% drop

### 3.6 Theory (Lý thuyết)

| Module | Event | Users |
|---|---|---|
| Grammar unit view | `theory_gram_unit_scr_view` | 6,278 (nhưng 418K events → heavy usage) |
| Vocab view | `theory_vocab_scr_view` | 17,153 |
| Vocab unit click | `theory_vocab_unit_click` | 21,657 |
| Vocab test doing | `theory_vocab_test_doing_scr_view` | 7,073 |
| Character view | `theory_character_scr_view` | 18,811 |
| Character test | `theory_character_test_doing_scr_view` | 6,595 |

- Grammar: Ít user nhưng **sử dụng cực kỳ sâu** (418K events / 6,278 users = 66.6 views/user)
- Vocab test: chỉ 7,073/21,657 = **32.7%** user học vocab thực sự làm test → thiếu CTA hoặc flow chưa rõ

### 3.7 Premium Funnel

| Bước | Event | Users |
|---|---|---|
| Home popup premium | `home_popup_premium_scr_view` | 51,434 |
| Premium screen view | `premium_scr_view` | 29,199 |
| Premium scroll | `premium_scr_scroll` | 34,334 |
| Premium payment view | `premium_payment_scr_view` | 11,508 |
| Auto sale popup | `dialog_popup_auto_sale_scr_view` | 26,065 |
| Payment transfer view | `dialog_payment_transfer_src_view` | 1,984 |

- **Conversion from popup → payment**: 11,508/51,434 = **22.4%** xem đến màn payment
- **Từ payment → transfer**: 1,984/11,508 = **17.2%** → CR thực tế rất thấp
- Ước tính overall CR: ~1.4% (khớp với data overview 1.21%)

### 3.8 HSKK (Nói)

| Event | Users |
|---|---|
| `hskk_trial_exam_mic_click` | 3,149 |

- Chỉ **3,149 user** sử dụng HSKK trong Q1 — rất ít
- In-app survey: HSKK có CSAT thấp nhất (**57.9%**, rating 3.55)
- Phản hồi: ghi âm hay bị lỗi, AI chưa chính xác

---

## 4. Retention Analysis

### 4.1 New vs Returning

| Segment | Users | Sessions | Engagement Rate | Avg Duration |
|---|---|---|---|---|
| New | 101,452 | 80,103 | **91%** | 19.4 phút |
| Returning | 101,337 | 301,692 | **82%** | 20.5 phút |

**Insight quan trọng:**
- New users có engagement rate cao hơn (91% vs 82%) → trải nghiệm lần đầu tốt
- Nhưng returning users tạo **3.76x sessions** nhiều hơn → core users rất loyal
- **Vấn đề**: 101,452 new users nhưng chỉ 101,337 returning → **tỷ lệ quay lại cực thấp**
- D30 = 1.41% 🔴 nghĩa là cứ 100 user mới, chỉ ~1.4 user còn active sau 30 ngày

### 4.2 Sessions/User

- Overall: **2.94 sessions/user** — thấp cho education app (benchmark 5-8)
- Returning users: 301,692/101,337 = **2.98 sessions** — user quay lại cũng chỉ dùng ~3 lần

### 4.3 Proxy Retention từ monthly data

| Metric | Tháng 1 | Tháng 2 | Tháng 3 |
|---|---|---|---|
| Total new users | ~24,696 | ~19,804 | ~33,415 |
| DAU trung bình | ~3,600 | ~2,900 | ~3,900 |
| DAU/New ratio | 14.6% | 14.6% | 11.7% |

Tháng 3 có nhiều new users hơn nhưng DAU/New ratio giảm → user mới đến nhiều nhưng không stick

---

## 5. Platform & Market Analysis

### 5.1 Platform

| OS | Users | Sessions | Engagement | Avg Duration |
|---|---|---|---|---|
| iOS | 78,361 (53%) | 223,765 | 82% | 26.8 phút |
| Android | 58,686 (40%) | 174,116 | 78% | 27.2 phút |
| Web | 8,761 (6%) | 25,440 | 66% | 8.7 phút |

- Android engagement thấp hơn iOS (-4%) — khớp với in-app survey (4.30 vs 4.43 rating)
- Web engagement rất thấp (66%) và session duration chỉ 8.7 phút

### 5.2 Top Markets

| Thị trường | Users | % tổng |
|---|---|---|
| Vietnam | 126,909 | **86.4%** |
| China | 2,878 | 2.0% |
| Japan | 2,639 | 1.8% |
| Indonesia | 1,380 | 0.9% |
| Thailand | 1,342 | 0.9% |

- VN chiếm 86% — phụ thuộc hoàn toàn vào 1 thị trường
- In-app survey: Thai (3.73) và Japan (3.77) rating thấp nhất → localization chưa đủ

---

## 6. So sánh tính năng: Tháng 1 vs Tháng 3

| Tính năng | T1 Users | T3 Users | Tăng/Giảm |
|---|---|---|---|
| Exam (trial_exam_scr_view) | 21,241 | 23,286 | **+9.6%** ✅ |
| Online Exam | 15,232 | 17,750 | **+16.5%** ✅ |
| Listen Practice | 12,647 | 17,221 | **+36.2%** ✅ |
| Read Practice | 9,082 | 12,544 | **+38.1%** ✅ |
| Theory Vocab | 6,611 | 7,646 | **+15.7%** ✅ |
| Theory Character | 6,789 | 8,583 | **+26.4%** ✅ |
| Premium Payment View | 4,383 | 4,826 | **+10.1%** ✅ |

Tất cả tính năng đều tăng trưởng T1→T3 — xu hướng tích cực. Listen & Read Practice tăng mạnh nhất (~36-38%).

---

## 7. Tổng hợp vấn đề & Đề xuất

### 🔴 Vấn đề nghiêm trọng

| # | Vấn đề | Bằng chứng | Impact |
|---|---|---|---|
| 1 | **D30 Retention = 1.41%** | GA4 + Overview | Mất 98.6% user sau 30 ngày — waste toàn bộ UA spend |
| 2 | **43-44% drop trong khi làm bài** | Exam/Listen/Read submit rate ~56% | User không hoàn thành content → không thấy value |
| 3 | **62% skip sign-up** | obd_signup_skip vs total | Không re-engage được, mất user vĩnh viễn |
| 4 | **Online Exam participation 16.4%** | 6,253/38,169 | Tính năng highlight nhưng ít người dùng thực sự |

### 🟡 Vấn đề cần theo dõi

| # | Vấn đề | Bằng chứng |
|---|---|---|
| 5 | HSKK/AI features rating thấp | Survey: HSKK 3.55, AI Chatbot 3.69 |
| 6 | Android UX kém hơn iOS | 4.30 vs 4.43 rating, 78% vs 82% engagement |
| 7 | Vocab test adoption thấp | 32.7% user học vocab → test |
| 8 | T2 sụt giảm mạnh | DAU giảm 20%, engagement 69-75% |

### Đề xuất ưu tiên Q2

1. **Fix retention trước (vấn đề #1)**: Tập trung early retention (D1-D7). Push notification strategy, personalized reminders, streak/gamification. Target D30 ≥ 2.5% (Gate 1 criteria)
2. **Giảm exam drop-off (vấn đề #2)**: Chia đề ngắn hơn, progress save, mini-quizzes thay vì full test. Target submit rate ≥ 70%
3. **Tối ưu sign-up flow (vấn đề #3)**: Cho dùng trước, yêu cầu sign-up sau khi user thấy value (delayed registration). Target skip rate < 40%
4. **HSKK/AI quality (vấn đề #5)**: Fix ghi âm trước, cải thiện AI accuracy sau

---

## Related Documents

- [[strategy/migii-hsk-strategy-2026]] — Chiến lược HSK 2026 (context để đánh giá Q1 vs target)
- [[data/operational/product/MIGII_HSK_InApp_Survey_2026]] — In-app survey data nguồn CSAT trong report này
- [[operations/Migii_HSK_Roadmap_2026]] — Roadmap HSK 2026 (ưu tiên Q2 từ report này)
- [[strategy/STRATEGY_4M_2026-2028]] — Chiến lược tổng thể (Gate 0: D30 ≥ 2.5%, Profit > 0)

*Báo cáo tự động từ GA4 + In-App Survey data. Cross-reference với [[hsk-overview]] và [[2026-Q2-HSK-plan]].*
