# Phân tích D0: Người dùng 1 lần vs Quay lại (Android, 5 quốc gia)
## Giai đoạn: 2026-03-10 ~ 2026-04-06

---

## 1. TỔNG QUAN RETENTION RATE

| Quốc gia | 1 lần (churn) | Quay lại | Retention D0→D1+ | Đánh giá |
|----------|--------------|----------|-------------------|----------|
| Vietnam | 7,125 | 3,705 | **34.2%** | Trung bình |
| Indonesia | 24,617 | 8,764 | **26.3%** | Thấp |
| Japan | 8,372 | 4,168 | **33.2%** | Trung bình |
| Taiwan | 5,201 | 1,746 | **25.1%** | Thấp |
| US | 1,211 | 606 | **33.3%** | Trung bình |

**Nhận định:** Indonesia và Taiwan đang mất ~75% người dùng ngay từ D0. Đây là 2 thị trường cần ưu tiên vá.

---

## 2. ĐỘ SÂU SESSION (session_start / user)

| Quốc gia | 1 lần | Quay lại | Hệ số |
|----------|-------|----------|-------|
| Vietnam | 3.65 | 5.90 | 1.6x |
| Indonesia | 2.01 | 3.85 | **1.9x** |
| Japan | 3.86 | 7.42 | **1.9x** |
| Taiwan | 2.08 | 4.21 | **2.0x** |
| US | 2.14 | 3.67 | 1.7x |

**Nhận định:** Người dùng 1 lần ở Indonesia và Taiwan chỉ mở app ~2 phiên/ngày - chưa đủ để tạo habit. Japan và VN có session depth khá hơn nhưng gap vẫn lớn.

---

## 3. TỶ LỆ TIẾP CẬN TÍNH NĂNG CHÍNH (% users dùng tính năng)

### 3.1 Dictionary (core feature)

| Quốc gia | Metric | 1 lần | Quay lại | Gap |
|----------|--------|-------|----------|-----|
| **Vietnam** | Dict Word Show | 53% | 68% | +15pp |
| | Dict Query Submit | 34% | 48% | +15pp |
| **Indonesia** | Dict Word Show | 40% | 59% | **+19pp** |
| | Dict Query Submit | 17% | 28% | +11pp |
| **Japan** | Dict Word Show | 53% | 72% | **+19pp** |
| | Dict Query Submit | 36% | 61% | **+25pp** |
| **Taiwan** | Dict Word Show | 35% | 51% | +16pp |
| | Dict Query Submit | 19% | 35% | +16pp |
| **US** | Dict Word Show | 35% | 41% | +6pp |
| | Dict Query Submit | 21% | 23% | +3pp |

**Vấn đề lớn:**
- **Japan:** 25pp gap ở Query Submit = người churn không biết cách tra từ. Đây là gap lớn nhất trong tất cả quốc gia.
- **Indonesia:** 60% người churn CHƯA TỪNG xem 1 từ nào. Core feature không được activate.
- **Taiwan:** Chỉ 35% người churn xem từ → tương tự Indonesia, chưa reach được core value.

### 3.2 Translate

| Quốc gia | 1 lần | Quay lại | Gap |
|----------|-------|----------|-----|
| Vietnam | 25% | 35% | +10pp |
| Indonesia | 29% | 48% | **+19pp** |
| Japan | 22% | 32% | +10pp |
| Taiwan | 12% | 18% | +6pp |
| US | 15% | 12% | -3pp |

**Vấn đề lớn:**
- **Indonesia:** Gap 19pp → Translate là "second hook" cực mạnh ở ID nhưng 71% người churn không dùng.

### 3.3 Study / Flashcard / Test

| Quốc gia | Study Show (1 lần → Quay lại) | Gap | ListTest Show gap |
|----------|-------------------------------|-----|-------------------|
| Vietnam | 38% → 48% | +11pp | N/A (thấp) |
| Indonesia | 36% → 54% | **+18pp** | **+17pp** |
| Japan | 24% → 34% | +10pp | N/A |
| Taiwan | 18% → 24% | +7pp | N/A |
| US | 21% → 18% | -3pp | N/A |

**Vấn đề lớn:**
- **Indonesia:** Study + ListTest có gap cực lớn. Người dùng ID đến với mục đích học JLPT rất rõ ràng (ListTestScr_N5_Show = 30% vs 47%). Nếu không được guide vào Study flow ngay D0, họ churn.

### 3.4 News / Content

| Quốc gia | News Easy Show (1 lần → Quay lại) | Gap |
|----------|-----------------------------------|-----|
| Indonesia | 37% → 55% | **+19pp** |
| Vietnam | 19% → 23% | +5pp |
| Taiwan | 19% → 27% | +7pp |

**Vấn đề lớn:**
- **Indonesia:** News content là retention driver đặc biệt quan trọng ở ID.

---

## 4. ONBOARDING FUNNEL

### Tỷ lệ hoàn thành Onboarding (OnboardingScr → LanguageScr_Continue_Clicked)

| Quốc gia | 1 lần | Quay lại | Gap |
|----------|-------|----------|-----|
| Vietnam | 93% | 97% | +4pp |
| Indonesia | **79%** | **97%** | **+18pp** |
| Japan | N/A* | N/A* | - |
| Taiwan | **81%** | **88%** | +7pp |
| US | N/A (quá ít data) | - | - |

*Japan: LanguageScr_Continue_Clicked không xuất hiện → có thể flow khác*

**Vấn đề lớn:**
- **Indonesia:** 21% người churn KHÔNG HOÀN THÀNH onboarding. Đây là lỗ hổng nghiêm trọng nhất. Nhóm quay lại hoàn thành 97% → onboarding completion là điều kiện gần như bắt buộc để retain.
- **Taiwan:** 19% không hoàn thành onboarding.

---

## 5. NOTIFICATION PERMISSION & ENGAGEMENT

| Quốc gia | Noti Receive (1 lần) | Noti Receive (Quay lại) | Gap |
|----------|---------------------|------------------------|-----|
| Vietnam | 50% | 75% | **+25pp** |
| Indonesia | 39% | 72% | **+34pp** |
| Japan | 26% | 46% | **+20pp** |
| Taiwan | 10% | 20% | +10pp |
| US | 18% | 23% | +6pp |

**Noti_permission (VN):** 1 lần=36%, Quay lại=63% → Gap **+27pp**

**Vấn đề lớn:**
- **Indonesia:** Gap 34pp! Người không nhận notification churn gấp ~3x nhiều hơn. Notification là hook kéo người quay lại mạnh nhất.
- **Vietnam:** Gap 25pp → notification permission là yếu tố phân biệt lớn thứ 2 sau onboarding.
- **Japan:** Gap 20pp → notification cũng quan trọng nhưng tỷ lệ nhận thấp hơn.

---

## 6. PAYWALL / UPGRADE EXPOSURE

| Quốc gia | Paywall Show (1 lần) | Paywall Show (Quay lại) | Gap |
|----------|---------------------|------------------------|-----|
| Vietnam | 35% | 47% | +12pp |
| Indonesia | 38% | 57% | **+19pp** |
| Taiwan | 21% | 29% | +8pp |

**Nhận định:** Paywall show có tương quan dương với retention. Người quay lại được expose vào paywall nhiều hơn → KHÔNG PHẢI vì paywall giúp retain, mà vì họ dùng app nhiều hơn nên gặp paywall nhiều hơn. Tuy nhiên, paywall timing kém có thể gây churn sớm.

---

## 7. TỶ LỆ GỠ CÀI ĐẶT (app_remove)

| Quốc gia | 1 lần | Quay lại | Hệ số |
|----------|-------|----------|-------|
| Vietnam | 17% | 10% | 1.7x |
| Taiwan | 25% | 22% | 1.1x |
| US | 15% | 6% | **2.5x** |

**Vấn đề lớn:**
- **Taiwan:** 25% uninstall rate ở nhóm 1 lần là CAO NHẤT. 1/4 người dùng gỡ app ngay D0.
- **US:** Hệ số 2.5x cho thấy người churn ở US rất "quyết liệt" - họ không im lặng mà xóa luôn.

---

## 8. HÀNH ĐỘNG CẦN VÁ THEO TỪNG QUỐC GIA

---

### INDONESIA (Ưu tiên #1 - Volume lớn nhất, retention thấp nhất)

**Retention: 26.3% → Mục tiêu: 35%**

| # | Vấn đề | Metric gap | Hành động |
|---|--------|-----------|-----------|
| 1 | **21% không hoàn thành onboarding** | Onboarding 79% vs 97% | Rút gọn onboarding còn 2-3 bước. Bỏ các bước không thiết yếu. Thêm skip option rõ ràng. |
| 2 | **60% chưa tra từ lần nào** | Dict Word Show 40% vs 59% | Bước tra từ đầu tiên TRONG onboarding. Cho người dùng tra 1 từ bất kỳ để cảm nhận core value. |
| 3 | **71% không dùng Translate** | TransScr 29% vs 48% | Thêm quick-translate widget trên HomeScr. Promote translate như feature #2 ngay sau dict. |
| 4 | **66% không được push notification** | Noti receive 39% vs 72% | Ask notification permission SAU khi user hoàn thành 1 action có giá trị (vd: tra từ thành công). Không hỏi khi vừa vào app. |
| 5 | **64% không xem Study/Test** | Study 36% vs 54% | Thêm "Start JLPT N5 Study" CTA trên Home cho new user. ID có nhu cầu JLPT rất lớn. |
| 6 | **63% không đọc News** | News 37% vs 55% | Card "Today's Easy Read" trên Home để dẫn người dùng vào content loop. |

---

### TAIWAN (Ưu tiên #2 - Retention thấp, uninstall cao)

**Retention: 25.1% → Mục tiêu: 33%**

| # | Vấn đề | Metric gap | Hành động |
|---|--------|-----------|-----------|
| 1 | **25% uninstall ngay D0** | app_remove 25% | First impression kém. Review lại app size, loading time, và first screen. |
| 2 | **65% chưa tra từ** | Dict Word Show 35% vs 51% | Giống ID: ép tra từ trong onboarding. TW user cần thấy core value ngay. |
| 3 | **81% chưa tra từ bằng query** | Dict Query 19% vs 35% | Search bar cần prominent hơn. Gợi ý "Try searching: 食べる" |
| 4 | **88% không dùng Translate** | TransScr 12% vs 18% | Translate adoption cực thấp ở TW. Cần hiểu tại sao - có thể UI không phù hợp nhu cầu Traditional Chinese? |
| 5 | **90% không nhận notification** | Noti receive 10% vs 20% | Notification adoption thấp nhất trong 5 thị trường. Timing hỏi permission cần cải thiện mạnh. |
| 6 | **19% không hoàn thành onboarding** | Onboarding 81% vs 88% | Onboarding quá dài hoặc không relevant cho TW user. |

---

### VIETNAM (Thị trường chính - Cần tăng từ 34% lên 42%)

**Retention: 34.2% → Mục tiêu: 42%**

| # | Vấn đề | Metric gap | Hành động |
|---|--------|-----------|-----------|
| 1 | **64% không bật notification** | Noti_permission 36% vs 63% | Delay permission request. Hỏi sau khi user tra 2-3 từ thành công. Giải thích giá trị: "Nhận từ vựng mới mỗi ngày" |
| 2 | **47% chưa tra từ bằng query** | Dict Query 34% vs 48% | Thêm "Từ hôm nay" hoặc từ gợi ý trên Home để khởi động hành vi tra từ. |
| 3 | **62% chưa dùng Study** | Study 38% vs 48% | CTA "Bắt đầu ôn tập N5" cho new user. Hook study vào ngay D0. |
| 4 | **75% chưa dùng Translate** | TransScr 25% vs 35% | Quick translate shortcut trên Home. |
| 5 | **Paywall show quá sớm** | PaywallScr 35% vs 47% | Delay paywall. Chỉ show sau khi user hoàn thành 3+ actions có giá trị. Premium_scr_scroll cao ở nhóm 1 lần → họ bị dồn vào paywall trước khi thấy giá trị. |

---

### JAPAN (Market có giá trị cao - Cần giữ 33% và tăng lên 40%)

**Retention: 33.2% → Mục tiêu: 40%**

| # | Vấn đề | Metric gap | Hành động |
|---|--------|-----------|-----------|
| 1 | **64% không tra từ bằng query** | Dict Query 36% vs **61%** | **Gap lớn nhất trong 5 thị trường.** JP user quay lại là những người tra từ NHIỀU. Cần guide vào search ngay lập tức. |
| 2 | **47% chưa xem Dict** | Dict Word Show 53% vs 72% | JP user cần depth: tra từ → xem ngữ pháp → xem kanji. Guide họ vào "learning path" từ dict. |
| 3 | **59% chưa xem Detail Search** | Detail Search 21% vs 36% | JP user thích chi tiết. Promote Advanced Search feature. |
| 4 | **74% không nhận notification** | Noti receive 26% vs 46% | JP user không thích notification nhiều. Cần tinh tế hơn: "1 từ mới/ngày" thay vì nhiều noti. |
| 5 | **76% chưa dùng Study** | Study 24% vs 34% | Study adoption thấp nhất. Cần làm study relevant hơn cho JP market (có thể họ không cần JLPT, mà cần Kanji practice). |

---

### US (Market nhỏ nhưng có giá trị - Giữ 33%)

**Retention: 33.3%**

| # | Vấn đề | Metric gap | Hành động |
|---|--------|-----------|-----------|
| 1 | **Sample size nhỏ** (1,211 + 606 users) | - | Cần tăng volume trước khi optimize sâu. |
| 2 | **Community Show gap** | 12% vs 18% | Community có thể là hook ở US (social learning). |
| 3 | **Dictionary adoption thấp** | 35% vs 41% | Gap nhỏ → US user đã biết họ muốn gì. Cần làm dictionary UX tốt hơn cho English speaker. |
| 4 | **Sign In rate cao** | SignIn_Clicked xuất hiện sớm | US user muốn đăng nhập → leverage account creation để tạo commitment. |
| 5 | **Uninstall gap 2.5x** | app_remove 15% vs 6% | US user không cho cơ hội thứ 2. First impression phải perfect. |

---

## 9. MA TRẬN ƯU TIÊN TỔNG HỢP

| Hành động | ID | TW | VN | JP | US | Priority |
|-----------|----|----|----|----|----|----|
| Fix onboarding completion | *** | ** | * | - | - | P0 |
| Ép tra từ đầu tiên trong onboarding | *** | *** | ** | *** | * | P0 |
| Delay notification permission | *** | ** | *** | ** | - | P0 |
| Thêm translate shortcut trên Home | *** | * | ** | * | - | P1 |
| JLPT/Study CTA trên Home | *** | * | ** | * | - | P1 |
| News content card trên Home | *** | - | * | - | - | P1 |
| Delay paywall exposure | * | * | ** | * | - | P1 |
| Cải thiện first load/app size | * | *** | - | - | * | P1 |
| Giảm tần suất notification (JP) | - | - | - | ** | - | P2 |
| Community feature cho US | - | - | - | - | ** | P2 |

**Legend:** *** = Nghiêm trọng, ** = Quan trọng, * = Nên có, - = Không áp dụng

---

## 10. KẾT LUẬN

**3 hành động có impact lớn nhất trên toàn bộ 5 thị trường:**

1. **Bước tra từ đầu tiên trong onboarding** → Tăng Dict activation từ 35-53% lên 60-70% cho nhóm 1 lần. Đây là hành động có ROI cao nhất vì dictionary là core value của Mazii.

2. **Delay notification permission request** → Hỏi SAU khi user đạt được "aha moment" (tra từ thành công, xem kết quả dịch). Có thể tăng notification opt-in 15-25pp, trực tiếp ảnh hưởng retention.

3. **Rút gọn onboarding (đặc biệt cho Indonesia & Taiwan)** → 21% drop-off ở Indonesia là số tiền mất trắng. Mỗi % cải thiện = ~250 user/tháng được giữ lại chỉ riêng ở Indonesia.
