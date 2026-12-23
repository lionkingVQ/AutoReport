# Post-Launch Evaluation (sớm) — Module Từ vựng TOPIK Phase 3: Space Repetition (FSRS-6)

**Feature**: module-tu-vung-phase3: ôn từ vựng theo lịch FSRS-6, flashcard + 3 nút tự chấm (Khó/Tốt/Dễ, ẩn Again), mô hình 5 cấp (Ôn lần 1→4, Đã nhớ)
**Product**: Migii TOPIK | **Version**: 2.0.29 → 2.0.31. iOS 2.0.29 có từ 24/9 và Android từ 30/9, nhưng **đến 30/9 chỉ có 1–4 user/ngày dùng FSRS**. Rollout thực tế bắt đầu từ **01–02/10** trên cả 2 OS.
**Evaluation period**: 01/10 → 06/10/2026 (6 ngày; ngày 06/10 lấy từ bảng intraday vì bảng daily chưa export)
**Baseline / đối chứng**: user cùng version (≥2.0.29) có vào màn Từ vựng nhưng không dùng FSRS; tỷ lệ dùng flashcard giai đoạn 15–30/9
**Source**: BigQuery `migiitopik.analytics_309406280`
**PRD**: [[2026-08-module-tu-vung-phase3-PRD-draft]] | **Brainstorm**: [[2026-09-space-repetition-brainstorm]] | **Phase 2**: [[2026-09-24-topik-module-tu-vung-phase2-evaluation]]
**Strategy**: phục vụ **Trục 0 — Retention Infrastructure** (SRS nằm trong Retention Bundle, P0) → không có xung đột với STRATEGY
**Generated**: 2026-10-07

> ⚠️ **Đây là đánh giá sớm, chỉ dựa trên 6 ngày dữ liệu.** Chưa đo được D7 và D30, là 2 primary metric của PRD. Báo cáo này nên được đọc như **health check về thiết kế thuật toán và tracking**, chưa phải kết luận về retention.

---

## 0. TL;DR

| # | Hạng mục | Kết quả | 🚦 |
|---|---|---|---|
| P1 | Adoption | **11,5%** user vào Từ vựng có chấm ≥1 từ (401/3.498), tương đương **75%** user mở flashcard (401/532). Tuy nhiên tỷ lệ mở flashcard **không đổi** (13,2% → 13,6% user-ngày Từ vựng) | 🟡 Đi theo flashcard, chưa kéo thêm user |
| P2 | Quay lại ôn (khác ngày) | **23,9%** user (78/327) quay lại ôn từ đến hạn ở một ngày sau. Ôn ngay hôm sau (D1): **15,9%**. Cohort 01–03/10, ôn trong D1–3: **27,2%** (46/169) | 🟡 Cần notification |
| P3 | Phiên ôn | 894 lượt màn kết quả / 368 user, tương đương **2,4 lượt/user trong 6 ngày**; trung vị 10 từ/lượt. ⚠️ Proxy này gộp cả lượt học từ mới | 📊 Chưa có baseline |
| P4 | Retention (tương quan) | User-ngày có dùng FSRS quay lại app hôm sau **52,2%**, so với 40,4% (mở flashcard nhưng không chấm) và 30,2% (vào Từ vựng, không flashcard). Quay lại trong D1–3: **68,1%**, so với 49,3% và 43,5% | 🟢 Tín hiệu tốt, ⚠️ có selection bias |
| M1 | Phân bố rating | **Khó 39–46% · Tốt 15–16% · Dễ 39–45%**. "Tốt" là nút được chọn ít nhất. Trong 253 user chấm ≥10 lần: 19% chấm ≥90% là Dễ, 15% chấm ≥90% là Khó | 🔴 Sai lệch với giả định của FSRS |
| M3 | Tốt nghiệp | **2 từ tốt nghiệp chỉ sau ≤6 ngày** (Android). Theo lý thuyết FSRS, cần 5 lần ôn thành công nên gần như không thể đạt trong 6 ngày | 🔴 Nghi lỗi logic |
| T | Tracking | PRD yêu cầu khoảng 8 event, thực tế chỉ có **2 event**. Không có `word_id`, `interval` hay `stability` | 🔴 Không kiểm chứng được FSRS |

**Verdict:**
1. **Hành vi người dùng có tín hiệu tích cực.** Nhóm dùng FSRS quay lại app cao hơn rõ rệt (+12–22pp next-day), và gần 1/4 user tự quay lại ôn dù **chưa có notification** và entry point chỉ nằm trong module Từ vựng. Đây là tín hiệu tương quan, chưa phải nhân quả.
2. **Vấn đề lớn nhất nằm ở cách map rating vào FSRS, không nằm ở UI.** Nút Again bị ẩn nên user dùng "Khó" với nghĩa "quên/chưa thuộc" (39–46% lượt chấm). Nhưng trong FSRS, **Hard được tính là nhớ thành công**: stability vẫn tăng, interval vẫn giãn và không bao giờ ghi nhận lapse. Hệ quả là lịch ôn bị đẩy xa hơn mức cần, nên mục tiêu desired retention 90% sẽ không đạt được.
3. **Có 2 tín hiệu nghi lỗi logic** cần dev check trước khi mở rộng: từ tốt nghiệp sau ≤6 ngày, và quy tắc "tốt nghiệp = rời SRS" đang chồng lên logic của FSRS.
4. **Tracking hiện tại không đủ để đánh giá FSRS có lên lịch đúng hay không** (không có interval distribution, recall rate, hay nhận diện từ). Cần bổ sung trước khi đo D7/D30.

---

## 1. Rollout & Adoption (P1)

### 1.1 Rollout theo version

| Ngày | iOS (user chấm, cộng theo version) | Android (user chấm, cộng theo version) | Ghi chú |
|---|---:|---:|---|
| 22–29/9 | 1–3/ngày | — | Gần như chỉ có test nội bộ (2.0.26, 2.0.28, 2.0.29) |
| 30/9 | 0 | 4 | Android 2.0.29 lên store |
| 01/10 | 8 | 12 | Bắt đầu có volume |
| 02/10 | 36 | 19 | |
| 03/10 | 71 | 40 | |
| 04/10 | 71 | 42 | |
| 05/10 | 81 | 35 | |
| 06/10 | 89 | 31 | intraday |

### 1.2 Funnel adoption (01–06/10, version ≥2.0.29)

| Bước | Tất cả | iOS | Android | % bước trước |
|---|---:|---:|---:|---:|
| User active | 9.687 | 6.489 | 3.198 | — |
| Vào màn Từ vựng | 3.498 | 2.376 | 1.122 | 36,1% |
| Mở flashcard | 532 | 343 | 189 | 15,2% |
| **Chấm ≥1 từ (vào FSRS)** | **401** | 271 | 130 | **75,4%** |
| Có lượt ôn lại từ đã vào SRS (`is_first_entry=0`) | 126 | 85 | 41 | 31,4% |
| Thấy màn kết quả SRS | 368 | 255 | 113 | — |

**Nhận xét:**
- FSRS **phụ thuộc hoàn toàn vào luồng flashcard** (trigger = chấm từ trong flashcard). Tỷ lệ mở flashcard trên user-ngày Từ vựng **không đổi** sau khi FSRS ra mắt: 13,2% (15–30/9) so với 13,6% (01–06/10, version mới). Nghĩa là FSRS chưa kéo thêm người vào flashcard. Phạm vi tối đa của feature hiện tại vào khoảng 15% user Từ vựng.
- 25% user mở flashcard nhưng không chấm từ nào. Có thể họ chỉ xem lướt, hoặc chưa hiểu cần chấm. Không có event onboarding nên không biết họ đã xem onboarding chưa.
- Không đo được user vào FSRS từ entry card "Ôn tập từ vựng — N từ đến hạn" vì không có event cho card và dashboard.

---

## 2. Quay lại ôn & tần suất (P2, P3)

### 2.1 User quay lại ôn từ đến hạn (theo ngày chấm đầu tiên)

| Cohort (ngày chấm đầu) | User | Ôn lại cùng ngày* | Ôn lại D1 | Ôn lại D1–3 | Ôn lại bất kỳ ngày sau | Học thêm từ mới ngày sau |
|---|---:|---:|---:|---:|---:|---:|
| 01/10 | 20 | 1 | 2 | 3 | 4 | 3 |
| 02/10 | 53 | 17 | 11 | 17 | 18 | 12 |
| 03/10 | 96 | 19 | 14 | 26 | 26 | 22 |
| 04/10 | 84 | 14 | 10 | 15 | 15 | 10 |
| 05/10 | 74 | 21 | 15 | 15 | 15 | 14 |
| **Tổng** | **327** | **72 (22%)** | **52 (15,9%)** | **76** | **78 (23,9%)** | **61 (18,7%)** |

\* "Cùng ngày" phần lớn là learning step 10 phút (Tốt → gặp lại sau 10 phút), không phải hành vi quay lại.

- Cohort 01–03/10 (đủ 3 ngày theo dõi): **27,2%** quay lại ôn trong D1–3.
- Mức ôn D1 thấp còn có nguyên nhân từ thuật toán: 45% lượt chấm đầu là **Dễ**, có initial stability khoảng 8 ngày (FSRS-6 default w[3] ≈ 8,3). Các từ này **chưa đến hạn** trong cửa sổ 6 ngày. Lượt ôn D1 chủ yếu đến từ các từ được chấm Khó hoặc Tốt.

### 2.2 Phiên ôn (proxy: `theory_vocab_srs_result_scr_view`)

| Chỉ số | Giá trị |
|---|---|
| Lượt màn kết quả | 894 (iOS 608 · Android 286) |
| User | 368 |
| Lượt/user trong 6 ngày | 2,4 |
| Số từ/lượt (`words_reviewed`) | TB 18,3 · P25 = 4 · trung vị = 10 · P75 = 25 · max 202 |
| User có màn kết quả ở ≥2 ngày khác nhau (01–05/10) | 54/299 (18%) |

⚠️ Màn kết quả xuất hiện ở **cả luồng học từ mới** ("Đã thêm vào hàng chờ N từ") **và luồng ôn tập**, và event không có param phân biệt. Vì vậy chưa tính được metric PRD "Số session ôn tập SRS / user / tuần".

---

## 3. Retention tương quan (P4)

User-ngày có vào màn Từ vựng (version ≥2.0.29), từ 01–05/10:

| Nhóm | User-ngày | User | Quay lại app hôm sau | Quay lại trong D1–3 (ngày 01–03/10) |
|---|---:|---:|---:|---:|
| **Có chấm FSRS** | 408 | 324 | **52,2%** | **68,1%** |
| Mở flashcard nhưng không chấm | 136 | 119 | 40,4% | 49,3% |
| Vào Từ vựng, không mở flashcard | 2.979 | 2.498 | 30,2% | 43,5% |

- So với nhóm gần nhất (mở flashcard nhưng không chấm), nhóm FSRS cao hơn **+11,8pp next-day** và **+18,8pp D1–3**. Mức chênh lớn và nhất quán.
- ⚠️ **Selection bias**: user chịu chấm từ vốn là user chăm hơn. Để biết FSRS có thực sự *gây ra* retention hay không, cần A/B test (Remote Config bật/tắt FSRS) hoặc so cohort trước/sau với cùng hành vi flashcard. PRD chưa có kế hoạch A/B.
- D7 và D30 **chưa đo được**. Cohort sớm nhất (01/10) chỉ đủ D7 vào 08/10.

---

## 4. Thuật toán: phân bố rating & tốt nghiệp (M1, M3)

### 4.1 Phân bố rating

| Loại lượt chấm | Lượt | Khó (Hard) | Tốt (Good) | Dễ (Easy) |
|---|---:|---:|---:|---:|
| Chấm lần đầu (vào SRS) | 13.032 | **38,9%** | 16,2% | **45,0%** |
| Ôn lại | 4.583 | **46,1%** | 14,7% | **39,2%** |

Phân bố theo user (01–05/10, 253 user chấm ≥10 lần):
- 48 user (19%) chấm **≥90% Dễ**, trong đó 29 user chấm 100% Dễ
- 38 user (15%) chấm **≥90% Khó**, trong đó 24 user chấm 100% Khó

### 4.2 Vì sao đây là vấn đề với FSRS

FSRS được huấn luyện với giả định **Good là nút mặc định khi nhớ được** (thường chiếm 60–80% lượt ở Anki), Again là "quên", còn Hard là "nhớ nhưng vất vả". Dữ liệu TOPIK cho thấy user đang dùng 3 nút theo cách khác:

| Nút trên UI | Cách user đang dùng (suy ra từ phân bố) | FSRS hiểu là | Hệ quả |
|---|---|---|---|
| **Khó** | "Quên / chưa thuộc" (vì không có nút Quên) | **Nhớ thành công** (Hard = 2, pass) | Stability **vẫn tăng**, interval **vẫn giãn**, không ghi lapse, không bao giờ vào Relearning. Từ user đã quên bị hẹn ôn xa hơn mức cần |
| **Tốt** | Ít dùng, vị trí "ở giữa" không rõ nghĩa | Mặc định khi nhớ | Nút trung tâm của thuật toán gần như không được dùng |
| **Dễ** | "Biết rồi" | Nhớ rất dễ | Initial S khoảng 8 ngày, giãn nhanh. Hợp lý nếu user thật sự biết |

**Kết luận:** với 39–46% lượt chấm là Khó, FSRS đang tính sai phần lớn các lượt "quên". Desired retention 0,9 trên lý thuyết sẽ không đạt được. Lỗi này **không phát hiện được bằng tracking hiện tại** vì không có `word_id` để đo recall ở lần ôn kế tiếp.

> Ở design review 2026-09-15, PRD đã ghi nhận đây là trade-off có chủ đích ("Again ẩn → Relearning không bao giờ trigger"). Dữ liệu thực tế cho thấy cái giá phải trả lớn hơn dự kiến, vì "Khó" đã thành nút phổ biến nhất ở lượt ôn lại.

### 4.3 Tốt nghiệp sớm bất thường

- Có 2 lượt `graduated=1` (Android, trong 6 ngày). Theo PRD, tốt nghiệp cần `review_count ≥ 5`, tức là cần 4 lần Tốt/Dễ sau lần chấm đầu. Với FSRS-6 default (Good ≈ 2,3 ngày, Easy ≈ 8,3 ngày, interval giãn sau mỗi lần), không thể đủ 5 lần ôn **đến hạn** trong 6 ngày.
- Các giả thuyết cần dev kiểm tra:
  - (a) Lượt lặp của learning step 10 phút cũng được +1 `review_count`
  - (b) User có thể ôn từ **chưa đến hạn** (từ bottom sheet "24h / 1 tuần") và vẫn được +1
  - (c) Mỗi lần học lại flashcard trong bài đều được tính như một lượt ôn
- Nếu là (a), (b) hoặc (c), mô hình 5 cấp sẽ **không còn phản ánh đúng mức nhớ**: user có thể "tốt nghiệp" từ chỉ trong vài phút.

### 4.4 Rủi ro thiết kế "tốt nghiệp = rời SRS"

FSRS vốn đã giãn interval theo mức nhớ, nên từ đã thuộc sẽ tự xuất hiện thưa dần (giới hạn 180 ngày). Việc **xoá hẳn khỏi queue** sau 5 lần thành công làm mất bước duy trì dài hạn. Với kỳ thi TOPIK (user học 3–6 tháng), từ tốt nghiệp ở tuần thứ 3–4 có thể bị quên trước ngày thi.

---

## 5. Tracking audit (so với PRD US-07)

| Event PRD yêu cầu | Thực tế | Trạng thái | Hậu quả |
|---|---|---|---|
| `srs_word_rated` (word_id, rating, old/new_level, new_interval, new_stability) | `theory_vocab_srs_rate_click` (rating, is_first_entry, graduated, level) | ⚠️ Thiếu `word_id`, `new_interval`, `new_stability`, `old/new_level` | Không đo được interval distribution, recall rate, phân bố 5 cấp |
| `srs_review_complete` (words_count, duration, ratings_breakdown) | `theory_vocab_srs_result_scr_view` (words_reviewed) | ⚠️ Thiếu duration, ratings_breakdown, và **param phân biệt luồng học mới với luồng ôn** | Không tính được "session ôn / user / tuần" (primary metric) |
| `srs_review_start` | Không có | ❌ | Không đo được completion rate của phiên ôn |
| `srs_word_entered` | Gộp vào rate_click (`is_first_entry=1`) | ✅ (gián tiếp) | — |
| `srs_word_graduated` | Gộp vào rate_click (`graduated=1`) | ✅ (gián tiếp) | — |
| `srs_dashboard_viewed` | Không có | ❌ | Không biết bao nhiêu user mở Tổng quan |
| `srs_onboarding_started/completed` | Không có | ❌ | Không biết onboarding có làm tăng tỷ lệ chấm không |
| Entry card "Ôn tập từ vựng — N từ đến hạn" (view/click + N) | Không có | ❌ | Không đo được entry point, không biết queue size thực tế |
| Param `level` | Bị ghi đè bằng track user (1/2/3) | ⚠️ | Không tách được theo level từ vựng (6 level) |

---

## 6. Đề xuất

| # | Đề xuất | Lý do | Owner | Ưu tiên |
|---|---|---|---|---|
| 1 | **Sửa mapping rating.** Phương án A (khuyến nghị): đổi 3 nút thành **"Chưa nhớ" → Again(1) · "Nhớ" → Good(3) · "Dễ" → Easy(4)**. Phương án B: giữ UI, map nội bộ "Khó" → Again. Cả 2 phương án đều giữ được 3 nút như design đã chốt | 39–46% lượt chấm là "Khó" nhưng FSRS coi là nhớ. Đây là cách làm phổ biến (pass/fail + Easy), giảm phân vân giữa Tốt và Dễ | PO + Dev | **P0** |
| 2 | **Dev check logic `review_count` / tốt nghiệp** (learning step, ôn trước hạn, học lại trong bài) | 2 từ tốt nghiệp ≤6 ngày | Dev | **P0** |
| 3 | **Bổ sung tracking** theo mục 5: `word_id`, `elapsed_days`, `state`, `stability`, `next_interval_days`, `review_count` trên rate_click; `mode=learn/review` trên result; event cho entry card (kèm `due_count`), dashboard, onboarding, review_start; thêm param `vocab_level` riêng | Không có các trường này thì không kiểm chứng được FSRS và không tính được primary metric | BA + Dev | **P0** |
| 4 | Cân nhắc **bỏ "rời SRS khi tốt nghiệp"**. Giữ 5 cấp làm lớp hiển thị, nhưng từ "Đã nhớ" vẫn được FSRS hẹn ôn thưa (hoặc tốt nghiệp theo stability ≥ 60–90 ngày thay vì đếm số lần) | Tránh quên trước ngày thi | PO | P1 |
| 5 | **Đưa notification nhắc ôn (US-06) lên Phase 3.1** | 24% user tự quay lại ôn dù chưa có nhắc. Notification "N từ đến hạn" là đòn bẩy chính của SRS. Phù hợp Trục 0 | PO | P1 |
| 6 | **Mở rộng trigger vào SRS** ngoài flashcard (danh sách từ, kết quả test: từ sai tự vào SRS) | FSRS không làm tăng tỷ lệ mở flashcard (13,2% → 13,6%), nên reach đang bị giới hạn ở khoảng 15% user Từ vựng | PO | P1 |
| 7 | **A/B test qua Remote Config** (bật/tắt FSRS hoặc notification) trước khi chốt target D7/D30 | Retention +12–22pp hiện chỉ là tương quan | PO + Data | P2 |
| 8 | Đánh giá lại **sau ngày 08/11** (đủ D7 cho mọi cohort, gần đủ D30 cho cohort 01–05/10), sau khi fix #1–#3 | 6 ngày quá ngắn cho primary metric | PO | — |

---

## 7. Phương pháp & caveat

- **Kỳ đo**: 01–06/10/2026. Ngày 06/10 lấy từ `events_intraday_20261006` (bảng daily chưa có). Phần retention dùng user-ngày 01–05/10, kiểm tra quay lại đến hết 06/10.
- **Phân biệt chấm lần đầu và ôn lại** dựa vào `is_first_entry`. Lượt ôn lại cùng ngày chủ yếu là learning step 10 phút.
- **"Quay lại app"** = có `user_engagement` vào ngày sau.
- **Kỳ gate ban đầu (24/9→05/10)** đã được thu hẹp xuống 01–06/10 vì trước 01/10 gần như chỉ có test nội bộ.
- Rating dùng giá trị chuỗi `hard/good/easy`. Không có giá trị `again`, xác nhận nút Again đã bị ẩn đúng như PRD.
- Các tham số FSRS-6 default dùng để diễn giải (w[0..3] ≈ 0,21 / 1,29 / 2,31 / 8,30 ngày) lấy theo default của thư viện. Chưa xác minh được app có dùng đúng bộ này không, vì không có param stability.
