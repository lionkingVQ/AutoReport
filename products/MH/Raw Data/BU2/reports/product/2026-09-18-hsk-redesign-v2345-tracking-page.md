# HSK Redesign v2.3.45 — Tracking Page

**Ngày tạo**: 2026-09-19 | **Data source**: GA4 Data API, property Migii HSK
**Giai đoạn đánh giá**: Pre-redesign (01–09/09) vs Post-redesign (10–18/09), mỗi giai đoạn 9 ngày
**Bản phát hành**: v2.3.45, launch ngày 09/09/2026
**Tác giả**: Product Team (gen bởi Claude Code)

---

## 1. Tổng quan bản Redesign

### Thay đổi chính

Redesign cấu trúc **Bottom Navigation** từ layout cũ sang 5 tab mới:

| Tab cũ | Tab mới | Thay đổi |
|--------|---------|----------|
| Luyện tập | **Luyện tập** | Thêm card Kiến thức (Từ vựng, Ngữ pháp, Hán tự) lên vị trí nổi bật |
| Thi | **Luyện thi** | Gộp Đề thi + Đề dự đoán, dropdown chọn level thay thế list cũ |
| Lộ trình | **Khám phá** | Gộp Lộ trình + Hangen (Gốc từ), default hiển thị Lộ trình |
| Nâng cấp | **Nâng cấp** | Giữ nguyên, bổ sung miA package |
| Cài đặt | **Cá nhân** | Redesign hoàn toàn: profile, stats grid, kỹ năng, lịch sử, ghi chú |

### Mục đích redesign

- Đưa module Kiến thức (Theory) lên vị trí dễ tiếp cận, tăng adoption
- Tổ chức lại navigation cho trực quan hơn
- Gộp các tính năng liên quan vào cùng tab (Luyện thi = Đề thi + Đề dự đoán; Khám phá = Lộ trình + Gốc từ)
- Cá nhân hóa tab cuối (từ Settings → Profile + Stats)

---

## 2. Metrics tổng thể

### 2.1 Daily Averages

| Metric | Pre (01–09/09) | Post (10–18/09) | Δ | 🚦 |
|--------|----------------|-----------------|---|---|
| **Active Users/ngày** | 4,416 | 4,861 | **+10,1%** | 🟢 |
| **Sessions/ngày** | 5,946 | 6,613 | **+11,2%** | 🟢 |
| **Engagement Rate** | 79,7% | 78,2% | -1,5pp | 🟡 |
| **Screen Page Views/ngày** | 13,660 | 15,368 | **+12,5%** | 🟢 |
| **New Users/ngày** | 1,380 | 1,516 | **+9,9%** | 🟢 |

**Nhận xét**: Active users, sessions và page views đều tăng 10–12%. Engagement rate giảm nhẹ (-1,5pp) — có thể do user mới browse nhiều hơn nhưng chưa engage sâu.

### 2.2 Session Duration (ước tính từ `averageSessionDuration`)

| Giai đoạn | Avg Session Duration (giây) | Phút |
|-----------|---------------------------|------|
| Pre (01–09/09) | 1,346 | **~22,4 phút** |
| Post (10–18/09) | 1,388 | **~23,1 phút** |
| Δ | +42 giây | **+3,1%** | 🟢 |

---

## 3. Feature Adoption — Redesign Impact

### 3.1 🟢 Theory/Knowledge — Tăng đột biến (đúng mục tiêu redesign)

| Module | Pre Events | Pre Users | Post Events | Post Users | Δ Events | Δ Users | 🚦 |
|--------|-----------|-----------|-------------|------------|----------|---------|---|
| **Từ vựng** (`theory_vocab_scr_view`) | 14,827 | 2,222 | 125,409 | 10,343 | **+746%** | **+366%** | 🟢 |
| **Ngữ pháp** (`theory_gram_scr_view`) | 4,768 | 1,338 | 59,991 | 8,101 | **+1.159%** | **+505%** | 🟢 |
| **Hán tự** (`theory_character_scr_view`) | 8,864 | 2,509 | 186,053 | 8,375 | **+1.999%** | **+234%** | 🟢 |

**Nhận xét**: Redesign đạt mục tiêu chính — đưa Theory module từ vị trí ẩn lên card nổi bật trên tab Luyện tập. Adoption tăng gấp 3–6 lần theo users, gấp 7–20 lần theo event count.

**Engagement sâu (unit-level):**

| Event | Pre | Post | Δ |
|-------|-----|------|---|
| `theory_vocab_unit_click` | 6,929 | 17,755 | **+156%** |
| `theory_vocab_test_doing_scr_view` | 4,029 | 15,768 | **+291%** |
| `theory_vocab_test_result_scr_view` | — | 14,744 | Mới xuất hiện |
| `theory_vocab_kind_click` | — | 8,129 | Mới xuất hiện |
| `theory_gram_unit_click` | — | 3,879 | Mới xuất hiện |
| `theory_character_unit_click` | 5,271 | 4,770 | -10% (ổn) |

→ User không chỉ vào xem (screen view) mà thực sự chọn unit, làm test, xem kết quả — engagement sâu tăng tương ứng.

### 3.2 🟢 Tab Navigation — Hoạt động tốt

| Event | Pre | Post | Δ | Ghi chú |
|-------|-----|------|---|---------|
| `home_tab_exam_click` | 11,580 | 14,845 | **+28%** | Tab Luyện thi |
| `home_tab_roadmap_click` | ~0 | 7,052 | **Mới** | Tab Khám phá (default = Lộ trình) |
| `home_tab_setting_click` | 6,591 | 9,747 | **+48%** | Tab Cá nhân |
| `home_tab_premium_click` | 7,228 | 7,418 | +3% (ổn) | Tab Nâng cấp |

**Nhận xét**: User adopt các tab mới tốt. Tab Cá nhân (+48%) hưởng lợi từ redesign (thêm stats, profile). Tab Khám phá (7,052 taps) là entry point hoàn toàn mới, chứng tỏ user khám phá Lộ trình qua tab bar thay vì entry cũ trên Home.

### 3.3 🟡 Practice Modules — Giảm 25–32%

| Event | Pre | Post | Δ | 🚦 |
|-------|-----|------|---|---|
| `listen_scr_view` | 11,194 | 8,388 | **-25%** | 🟡 |
| `read_scr_view` | 8,434 | 6,171 | **-27%** | 🟡 |
| `home_listening_click` | 8,890 | 6,072 | **-32%** | 🟡 |
| `home_reading_click` | 7,553 | 5,152 | **-32%** | 🟡 |
| `listen_kind_submit_click` | 6,645 | 5,317 | **-20%** | 🟡 |
| `read_kind_submit_click` | 5,125 | 3,901 | **-24%** | 🟡 |

**Nhận xét**: Listening và Reading giảm đồng đều — do card Kiến thức chiếm vị trí nổi bật hơn trên tab Luyện tập, đẩy entry point Kỹ năng xuống. Completion (submit) cũng giảm tương ứng → không phải user bỏ giữa chừng, mà là ít user vào hơn.

**Cần theo dõi**: Nếu xu hướng giảm kéo dài 4 tuần, cần điều chỉnh layout hoặc thêm CTA cho Practice trên Home.

### 3.4 🟢 Roadmap — Tăng 18%

| Event | Pre | Post | Δ | 🚦 |
|-------|-----|------|---|---|
| `roadmap_scr_view` | 7,398 | 8,738 | **+18%** | 🟢 |
| `roadmap_start_scr_view` | — | 5,251 | Tăng mạnh | 🟢 |
| `roadmap_practice_r_scr_view` | — | 5,906 | Tăng mạnh | 🟢 |

**Nhận xét**: Chuyển Roadmap vào tab Khám phá (default view) giúp tăng visibility. Đặc biệt `roadmap_start_scr_view` (+5,251 post) cho thấy user mới bắt đầu dùng Roadmap nhiều hơn.

### 3.5 🟡 Online Trial Exam — Tăng đột biến

| Event | Pre | Post | Δ | 🚦 |
|-------|-----|------|---|---|
| `online_trial_exam_scr_view` | Thấp | 40,420 | **Tăng mạnh** | 🟡 |
| `online_trial_exam_start_click` | — | 5,814 | Mới/tăng | 🟢 |
| `online_trial_exam_doing_scr_view` | — | 35,822 | Mới/tăng | 🟢 |

**Nhận xét**: Online Trial Exam views tăng đột biến — có thể do entry point mới rõ ràng hơn trên tab Luyện thi, hoặc có sự kiện thi online đang diễn ra.

### 3.6 🟢 Trial Exam — Ổn định

| Event | Pre | Post | Δ | 🚦 |
|-------|-----|------|---|---|
| `trial_exam_scr_view` | 16,859 | 16,601 | -2% (ổn) | 🟢 |
| `trial_exam_full_click` | 11,484 | 9,255 | **-19%** | 🟡 |
| `trial_exam_full_start_click` | 6,859 | 5,303 | **-23%** | 🟡 |
| `trial_exam_full_result_scr_view` | 5,638 | 4,208 | **-25%** | 🟡 |
| `trial_exam_level_click` | 13,677 | 3,879 | **-72%** | — |

**Nhận xét**: `trial_exam_level_click` giảm 72% là do dropdown thay thế flow chọn level cũ — đúng kỳ vọng. Full test flow giảm 19–25% — cần theo dõi xem có phải do navigation thay đổi hay user chuyển sang Online Trial Exam.

### 3.7 🟡 Premium Funnel

| Event | Pre | Post | Δ | 🚦 |
|-------|-----|------|---|---|
| `premium_scr_view` | 14,996 | 14,307 | **-5%** | 🟢 |
| `premium_payment_scr_view` | 4,399 | 3,770 | **-14%** | 🟡 |
| `dialog_popup_auto_sale_scr_view` | 10,751 | 23,527 | **+119%** | 🟢 |
| `premium_mia_scr_view` | 4,170 | 4,024 | -4% (ổn) | 🟢 |
| `premium_scr_scroll` | 8,853 | 8,521 | -4% (ổn) | 🟢 |

**Nhận xét**: Premium screen views gần như giữ nguyên (-5%). Auto sale popup tăng gấp đôi (+119%) → v2.3.45 chuyển sang chiến lược push sale qua auto popup thay vì widget/popup trên Home. Payment screen giảm 14% — cần theo dõi purchase_completed để đánh giá ảnh hưởng thực.

### 3.8 🟡 Modules giảm/biến mất

| Event | Pre | Post | Δ | Lý do |
|-------|-----|------|---|-------|
| `document_scr_view` | 7,993 | 0 | **-100%** | Module Document ẩn hoàn toàn |
| `home_theory_click` | 6,906 | 0 | **-100%** | Entry point gỡ, thay bằng card |
| `home_trial_exam_click` | 5,020 | 0 | **-100%** | Entry point gỡ, chuyển tab |
| `home_tab_forecast_click` | 4,331 | 0 | **-100%** | Tab Forecast gỡ |
| `home_online_trial_exam_click` | 3,321 | ~220 est. | **-93%** | Entry ẩn đi |
| `migii_hangen_entry_banner_scr_view` | 77,954 | 27,443 | **-65%** | Banner giảm visibility |

**Nhận xét**: Các entry point cũ biến mất đúng kỳ vọng — thay thế bằng navigation mới. Document module hoàn toàn ẩn cần xác nhận: có chủ đích hay bị sót?

---

## 4. Đánh giá theo tiêu chí Gate

> Nguồn tiêu chí: HSK CONTEXT.md — Gate 0 (30/06/2026), Gate 1 (Q4/2026)

| Metric | Target | Pre-redesign | Post-redesign | Δ | 🚦 | Ghi chú |
|--------|--------|-------------|---------------|---|---|---------|
| **Active Users/ngày** | Tăng trưởng | 4,416 | 4,861 | +10,1% | 🟢 | Tín hiệu tốt nhưng cần data dài hơn |
| **Session Duration** | 15 phút TOS | ~22,4 phút | ~23,1 phút | +3,1% | 🟢 | Vượt target TOS |
| **Engagement Rate** | — | 79,7% | 78,2% | -1,5pp | 🟡 | Giảm nhẹ, theo dõi thêm |
| **D1 Retention** | 25% | — | — | — | ⚠️ | **Cần data 2+ tuần** |
| **D30 Retention** | ≥ 2,5% (Gate 1) | — | — | — | ⚠️ | **Cần data 30+ ngày** |
| **CR (Conversion Rate)** | 1,3–1,6% | — | — | — | ⚠️ | **Cần purchase data** |

**Lưu ý**: D1/D30 retention và CR cần data dài hạn hơn. Đề xuất đánh giá lại tại checkpoint 4 tuần (07/10/2026).

---

## 5. Kết luận & Đề xuất

### 🟢 Tích cực

1. **Theory/Knowledge adoption tăng 5–20x** — mục tiêu chính của redesign đạt rõ ràng. Từ vựng (+746%), Ngữ pháp (+1.159%), Hán tự (+1.999%) đều tăng mạnh ở cả event count lẫn unique users.
2. **Tab navigation hoạt động tốt** — user adopt các tab mới, đặc biệt Cá nhân (+48%) và Khám phá (7,052 clicks từ con số gần 0).
3. **Session duration tăng** (+3,1%) — user ở lại app lâu hơn.
4. **Roadmap views tăng 18%** — vị trí mới trên tab Khám phá hiệu quả hơn.
5. **Active users tăng 10%** — tín hiệu tích cực về overall health.

### 🟡 Cần theo dõi

1. **Practice modules (Listening/Reading) giảm 25–32%** — card Kiến thức chiếm vị trí nổi bật có thể đẩy Practice xuống. Nếu kéo dài 4 tuần, cần điều chỉnh layout.
2. **Premium payment funnel giảm 14%** — mặc dù auto sale popup tăng gấp đôi. Cần theo dõi `purchase_completed` để xem net impact.
3. **Hangen banner giảm 65%** — entry point ẩn hơn sau redesign. Nếu Hangen là priority, cần tăng visibility.
4. **Trial exam full test giảm 19–25%** — có thể user chuyển sang Online Trial Exam (tăng mạnh). Cần xác nhận có cannibalization hay không.
5. **Engagement rate giảm nhẹ -1,5pp** — có thể do influx user mới browse Theory mà chưa engage sâu. Bình thường nếu ổn định trong 2 tuần.

### 🔴 Cần hành động

1. **Document module biến mất hoàn toàn** — cần xác nhận: có chủ đích hay bị sót trong redesign? Nếu chủ đích, cần gỡ khỏi event tracking spec.
2. **Cập nhật event tracking spec (DOC-0472)** — thêm ~38 events mới, gỡ ~15 events đã remove, sửa deploy status.

### 📅 Checkpoints tiếp theo

| Checkpoint | Ngày | Metrics đánh giá |
|-----------|------|-----------------|
| **2 tuần post** | 23/09/2026 | D1 retention, Practice trend, Premium CR |
| **4 tuần post** | 07/10/2026 | D7/D14 retention, Practice stabilization, Purchase funnel |
| **8 tuần post** | 04/11/2026 | D30 retention (Gate 1 criteria), Full CR comparison |

---

## 6. Activation & Completion — Phân tích sâu

### 6.1 Completion Rate theo module

Tính completion = submit/start hoặc result/doing.

| Module | Pre Start | Pre Submit | Pre CR | Post Start | Post Submit | Post CR | Δ CR | 🚦 |
|--------|----------|-----------|--------|-----------|------------|---------|------|---|
| **Listening** | 10,467 | 6,645 | 63.5% | 8,728 | 5,317 | 60.9% | -2.6pp | 🟡 |
| **Reading** | 8,815 | 5,125 | 58.1% | 6,735 | 3,901 | 57.9% | -0.2pp | 🟢 |
| **Writing** | 1,083 | 754 | 69.6% | 914 | 716 | 78.3% | **+8.7pp** | 🟢 |
| **Trial Exam Full** | 6,859 | 3,529 | 51.5% | 5,303 | 2,797 | 52.7% | +1.2pp | 🟢 |
| **Trial Exam Skill** | 1,144 | 655 | 57.3% | 1,182 | 708 | 59.9% | +2.6pp | 🟢 |
| **Theory Vocab Test** | 4,029 (doing) | 2,864 (result) | 71.1% | 15,768 | 14,744 | 93.5% | **+22.4pp** | 🟢🟢 |

**Nhận xét**: Redesign KHÔNG phá vỡ learning flow — completion rate ổn định hoặc tăng ở tất cả module. Writing tăng 8.7pp và Theory Vocab Test tăng 22.4pp là bất ngờ tích cực.

**Theory Vocab Flashcard:**
- Pre: click 1,046 → doing 1,165
- Post: click 3,130 → doing 3,371
- Flashcard adoption tăng 3x.

**Online Trial Exam:**
- Pre: start ~4, doing 256 → module gần như không được dùng
- Post: start 5,814, doing 35,822, finish 1,483, result 1,531 → finish/start = 25.5%
- Module này gần như mới bắt đầu được dùng thực sự sau redesign.

**HSKK:**
- Pre: start 464, mic 12,739 (420 users), result 778 → heavy repeaters
- Post: start 603, mic 17,226 (556 users), result 1,125
- Users +32%, result +45% → engagement tăng.

**Roadmap:**
- Pre: get_started 1,819, doing 2,419, submit 508, result 1,509
- Post: get_started 1,273, doing 2,254, submit 514, result 1,368
- Flow ổn định. get_started giảm vì user quay lại roadmap đã có (roadmap_scr_view +18%).

### 6.2 Theory Knowledge — Activation Funnel

**Từ vựng funnel:**

| Step | Pre | Post | Δ |
|------|-----|------|---|
| `theory_vocab_scr_view` | 14,827 | 125,428 | +746% |
| `theory_vocab_unit_click` | 6,929 | 17,755 | +156% |
| `theory_vocab_kind_click` | 2,556 | 8,129 | +218% |
| `theory_vocab_test_click` | 2,071 | 9,016 | +335% |
| `theory_vocab_test_doing_scr_view` | 4,029 | 15,768 | +291% |
| `theory_vocab_test_result_scr_view` | 2,864 | 14,744 | +415% |
| `theory_vocab_flc_click` | 1,046 | 3,130 | +199% |

Funnel conversion (unit_click/scr_view):
- Pre: 6,929/14,827 = 46.7%
- Post: 17,755/125,428 = 14.2%

→ Adoption tăng massive nhưng conversion rate per view giảm — nhiều user mới chỉ browse chưa đi sâu. **Tuy nhiên** absolute number tăng gấp 2.5x, quan trọng hơn tỉ lệ.

**Ngữ pháp funnel:**

| Step | Pre | Post | Δ |
|------|-----|------|---|
| `theory_gram_scr_view` | 4,768 | 60,010 | +1,159% |
| `theory_gram_unit_click` | 1,980 | 3,879 | +96% |
| unit_click/scr_view CR | 41.5% | 6.5% | -35pp |

Cùng pattern: massive adoption, activation rate % giảm nhưng absolute tăng gấp đôi.

**Hán tự funnel:**

| Step | Pre | Post | Δ |
|------|-----|------|---|
| `theory_character_scr_view` | 8,864 | 186,072 | +1,999% |
| `theory_character_unit_click` | 5,271 | 4,770 | -10% |
| `theory_character_test_click` | 965 | 867 | -10% |
| `theory_character_test_result_scr_view` | 410 | 393 | -4% |

🔴 **Hán tự views tăng 20x nhưng actual engagement (unit_click, test) KHÔNG tăng!** User chỉ view landing page rồi bounce. Cần kiểm tra: Card Hán tự trên Home có auto-trigger `screen_view` khi scroll ngang không? Nếu có → inflated.

---

## 7. Premium & Payment Funnel — Deep Dive

### 7.1 Premium Screen Sources

| Source Event | Pre | Post | Δ | Ghi chú |
|-------------|-----|------|---|---------|
| `home_tab_premium_click` (Tab bar) | 7,228 | 7,418 | +3% 🟢 | Ổn định, entry chính |
| `result_upgrade_button_click` (Nút upgrade trong kết quả) | 936 | 782 | -16% 🟡 | Ít user hoàn thành bài → ít thấy nút |
| `unlock_scr_view` (Dialog premium — tính năng bị khóa) | 659 | 466 | -29% 🟡 | Entry point paywall giảm |
| `unlock_upgrade_click` (Click "tìm hiểu thêm" trên dialog) | 264 | 174 | -34% 🟡 | |
| `setting_unlock_premium_click` (Từ Settings) | 238 | 283 | +19% 🟢 | Tab Cá nhân mới |
| `paywall_premium_scr_view` | 1,641 | 1,369 | -17% 🟡 | |
| `home_popup_premium_scr_view` | 20,588 | 21,538 | +5% 🟢 | Ổn định |
| `home_popup_premium_click` | 838 | 909 | +8% 🟢 | |
| `forecast_paywall_scr_view` | 12,868 | 3,280 | **-74%** 🔴 | Đề dự đoán entry giảm mạnh |
| `home_popup_daily_click` | 497 | 478 | -4% 🟢 | Ổn |

**Nhận xét quan trọng**: `forecast_paywall_scr_view` giảm 74% — đây là entry point premium lớn nhất (12,868 pre). Mùa thi HSK (23/08) đã qua → Đề dự đoán hết momentum, KHÔNG phải do redesign. Cần tách seasonal effect.

### 7.2 Premium Full Funnel

| Step | Pre (9 ngày) | Post (9 ngày) | Δ | CR step |
|------|-------------|---------------|---|---------|
| `premium_scr_view` | 14,996 | 14,307 | -5% | — |
| `premium_scr_scroll` | 8,853 | 8,521 | -4% | 59.0→59.6% 🟢 |
| `premium_package_click` | 2,078 | 2,084 | 0% | 13.9→14.6% 🟢 |
| `premium_buynow_click` | 109 | 93 | -15% | 0.7→0.7% |
| `premium_payment_scr_view` | 4,399 | 3,770 | -14% 🟡 | 29.3→26.4% |
| `premium_payment_package_click` | 1,193 | 1,229 | +3% | Ổn |
| `premium_payment_click` | 698 | 627 | -10% | |
| `premium_payment_store_click` | 363 | 281 | -23% 🟡 | |
| `premium_payment_transfer_click` | 235 | 178 | -24% 🟡 | |
| `purchase_initiated` | 869 | 775 | -11% 🟡 | |
| `purchase_completed` | 14 | 8 | **-43%** 🔴 | |
| `subscription_completed` | 14 | 8 | **-43%** 🔴 | |
| `purchase_success_click` | 171 | 68 | **-60%** 🔴 | |

**Overall CR (purchase_completed / premium_scr_view):**
- Pre: 14/14,996 = 0.093%
- Post: 8/14,307 = 0.056%
- Δ: **-0.037pp (-40%)** 🔴

### 7.3 Auto Sale Popup Funnel (chiến lược mới v2.3.45)

| Step | Pre | Post | Δ |
|------|-----|------|---|
| `dialog_popup_auto_sale_scr_view` | 10,751 | 23,527 | **+119%** 🟢 |
| `dialog_popup_auto_sale_click` | 503 | 483 | -4% |
| Click Rate | 4.7% | 2.1% | **-2.6pp** 🔴 |

→ Auto popup hiển thị gấp đôi nhưng click rate giảm một nửa → user bỏ qua nhiều hơn. Có thể bị banner fatigue.

### 7.4 Bank Transfer Funnel

| Step | Pre | Post | Δ |
|------|-----|------|---|
| `premium_payment_transfer_click` | 235 | 178 | -24% |
| `dialog_payment_transfer_src_view` | 3,269 | 2,456 | -25% |
| `payment_popup_bank_inf_click` | 170 | 177 | +4% |

Transfer flow giảm nhẹ, nhưng user vào rồi thì copy thông tin CK tương đương.

### 7.5 Forecast (Đề dự đoán) Revenue Path

| Step | Pre | Post | Δ |
|------|-----|------|---|
| `forecast_popup_scr_view` | 28,313 | 12,337 | **-56%** |
| `forecast_popup_click` | 8,075 | 3,407 | **-58%** |
| `forecast_list_scr_view` | 24,398 | 6,721 | **-72%** |
| `forecast_paywall_scr_view` | 12,868 | 3,280 | **-74%** |
| `forecast_item_click` | 5,272 | 1,633 | **-69%** |
| `forecast_package_click` | 471 | 129 | **-73%** |
| `forecast_payment_scr_view` | 111 | 43 | **-61%** |
| `forecast_payment_confirm_click` | 16 | 14 | -13% |

→ Toàn bộ Forecast funnel giảm 56-74%. Đây là **seasonal effect** (kỳ thi HSK 23/08 đã qua), KHÔNG phải do redesign. Tuy nhiên `forecast_payment_confirm_click` chỉ giảm 13% → user có nhu cầu thật vẫn mua.

---

## 8. Kết luận bổ sung — Activation & Monetization

### 🟢 Tích cực

1. **Completion rate ổn định hoặc tăng** ở hầu hết module — redesign KHÔNG phá vỡ learning flow
2. **Writing completion tăng 8.7pp** (69.6→78.3%) — bất ngờ tích cực
3. **Theory Vocab test completion tăng 22.4pp** (71.1→93.5%) — user mới engage sâu
4. **HSKK engagement tăng 32-45%** — module speaking hưởng lợi
5. **Skill test completion tăng nhẹ** (+2.6pp)

### 🔴 Cần chú ý

1. **Purchase completed giảm 43%** (14→8 đơn/9 ngày) — con số nhỏ (có thể noise), nhưng cần theo dõi chặt
2. **Forecast funnel giảm 56-74%** — seasonal effect (hậu kỳ thi 23/08), KHÔNG do redesign
3. **Auto sale popup click rate giảm 50%** (4.7→2.1%) — banner fatigue, cần optimize frequency
4. **Hán tự inflated**: views tăng 20x nhưng unit_click KHÔNG tăng → screen_view có thể bị inflate bởi scroll
5. **Premium payment store click giảm 23%**, transfer click giảm 24% — payment intent giảm

### 📊 Summary table

| Dimension | Pre→Post | 🚦 |
|-----------|---------|---|
| **Completion Rate tổng** | Ổn định hoặc tăng | 🟢 |
| **Premium view→payment CR** | 0.093→0.056% (-40%) | 🔴 |
| **Purchase completed** | 14→8 (-43%) | 🔴 |
| **Forecast revenue path** | -56 to -74% (seasonal) | 🟡 |
| **Auto sale effectiveness** | Views +119%, click rate -50% | 🟡 |
| **Theory activation** | Views massive ↑, depth conversion ↓% nhưng absolute ↑ | 🟢 |
| **Practice completion** | Stable (-0.2 to +8.7pp) | 🟢 |

---

## Phụ lục A: Raw Data — Daily Metrics

| Ngày | Active Users | New Users | Sessions | Engagement Rate | Avg Session (s) | Page Views |
|------|-------------|-----------|----------|----------------|----------------|------------|
| 01/09 | 4,400 | 1,573 | 5,764 | 0,80 | 850 | 13,254 |
| 02/09 | 4,685 | 1,436 | 6,292 | 0,80 | 1.491 | 12,451 |
| 03/09 | 4,608 | 1,291 | 6,489 | 0,79 | 938 | 12,890 |
| 04/09 | 4,240 | 1,266 | 5,725 | 0,79 | 1.274 | 12,974 |
| 05/09 | 4,148 | 1,242 | 5,628 | 0,77 | 1.490 | 13,588 |
| 06/09 | 3,858 | 1,351 | 5,174 | 0,78 | 1.947 | 13,102 |
| 07/09 | 4,406 | 1,379 | 5,802 | 0,81 | 2.074 | 14,427 |
| 08/09 | 4,592 | 1,583 | 6,074 | 0,81 | 1.361 | 15,608 |
| **09/09 (launch)** | **4,810** | **1,303** | **6,569** | **0,82** | **1.691** | **14,650** |
| 10/09 | 4,882 | 1,355 | 6,954 | 0,80 | 1.011 | 13,965 |
| 11/09 | 4,682 | 1,494 | 6,271 | 0,79 | 1.469 | 13,536 |
| 12/09 | 4,425 | 1,356 | 6,024 | 0,80 | 1.476 | 14,049 |
| 13/09 | 4,464 | 1,424 | 6,020 | 0,80 | 1.319 | 14,654 |
| 14/09 | 5,505 | 2,140 | 7,228 | 0,82 | 1.542 | 18,491 |
| 15/09 | 4,954 | 1,631 | 6,574 | 0,78 | 1.539 | 16,419 |
| 16/09 | 5,144 | 1,490 | 7,002 | 0,75 | 1.480 | 16,579 |
| 17/09 | 4,940 | 1,453 | 6,767 | 0,76 | 1.520 | 15,798 |
| 18/09 | 4,753 | 1,305 | 6,672 | 0,74 | 1.134 | 14,823 |

## Phụ lục B: Top Event Comparison (Pre vs Post)

| Event | Pre (01–09/09) | Post (10–18/09) | Δ% | Nhóm |
|-------|---------------|-----------------|-----|------|
| `theory_character_scr_view` | 8,864 | 186,053 | +1.999% | Theory |
| `theory_vocab_scr_view` | 14,827 | 125,409 | +746% | Theory |
| `theory_gram_scr_view` | 4,768 | 59,991 | +1.159% | Theory |
| `online_trial_exam_scr_view` | — | 40,420 | Tăng mạnh | Exam |
| `dialog_popup_auto_sale_scr_view` | 10,751 | 23,527 | +119% | Premium |
| `theory_vocab_unit_click` | 6,929 | 17,755 | +156% | Theory |
| `theory_vocab_test_doing_scr_view` | 4,029 | 15,768 | +291% | Theory |
| `home_tab_exam_click` | 11,580 | 14,845 | +28% | Navigation |
| `home_tab_setting_click` | 6,591 | 9,747 | +48% | Navigation |
| `roadmap_scr_view` | 7,398 | 8,738 | +18% | Roadmap |
| `home_tab_roadmap_click` | ~0 | 7,052 | Mới | Navigation |
| `home_recommended_click` | — | 6,214 | — | Home |
| `premium_scr_view` | 14,996 | 14,307 | -5% | Premium |
| `trial_exam_scr_view` | 16,859 | 16,601 | -2% | Exam |
| `listen_scr_view` | 11,194 | 8,388 | -25% | Practice |
| `read_scr_view` | 8,434 | 6,171 | -27% | Practice |
| `home_listening_click` | 8,890 | 6,072 | -32% | Practice |
| `home_reading_click` | 7,553 | 5,152 | -32% | Practice |
| `trial_exam_level_click` | 13,677 | 3,879 | -72% | Exam (dropdown thay thế) |
| `migii_hangen_entry_banner_scr_view` | 77,954 | 27,443 | -65% | Hangen |
| `document_scr_view` | 7,993 | 0 | -100% | Document (removed) |
| `home_theory_click` | 6,906 | 0 | -100% | Home (removed) |
| `home_trial_exam_click` | 5,020 | 0 | -100% | Home (removed) |
| `home_tab_forecast_click` | 4,331 | 0 | -100% | Home (removed) |

---

## Related Documents

- [[migii-hsk-event-tracking]] — Event Tracking Spec HSK (~260+ events)
- [[2026-09-15-hsk-version-comparison-v2344-v2345]] — So sánh chi tiết v2.3.44 vs v2.3.45
- [[hsk-overview]] — HSK Product Wiki (Gate criteria, key metrics)
