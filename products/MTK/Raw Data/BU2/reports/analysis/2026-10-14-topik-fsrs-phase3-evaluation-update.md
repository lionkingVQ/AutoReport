# Post-Launch Evaluation (cập nhật D7): Module Từ vựng TOPIK Phase 3 — Space Repetition (FSRS-6)

**Feature**: module-tu-vung-phase3. Ôn từ vựng theo lịch FSRS-6, flashcard với 3 nút tự chấm (Khó/Tốt/Dễ, ẩn Again), mô hình 5 cấp (Ôn lần 1→4, Đã nhớ)
**Product**: Migii TOPIK | **Version**: 2.0.29 → 2.0.33 (2.0.32 chiếm đa số từ 09/10, 2.0.33 bắt đầu từ 12/10)
**Evaluation period**: 01/10 → 12/10/2026 (12 ngày). Retention được theo dõi đến hết 13/10. Cohort D7: user có ngày đầu tiên trong khoảng 01–06/10
**Baseline / đối chứng**: (1) user mở flashcard trong **17–22/9**, tức là trước FSRS (so sánh trước/sau, không bị selection bias do việc chấm); (2) user cùng version mở flashcard hoặc vào Từ vựng nhưng không chấm
**Source**: BigQuery `migiitopik.analytics_309406280`
**Kế thừa**: [[2026-10-07-topik-fsrs-phase3-evaluation]] (bản đánh giá sớm, dữ liệu 01–06/10) · **PRD**: [[2026-08-module-tu-vung-phase3-PRD-draft]] · **Widget**: [[2026-10-12-topik-widget-flow-evaluation]]
**Strategy**: phục vụ **Trục 0 — Retention Infrastructure** ([[STRATEGY_4M_2026-2028]]), không có xung đột. ⚠️ Xem lưu ý ở mục 7
**Generated**: 2026-10-14

---

## 0. TL;DR

| # | Hạng mục | Kết quả | So với bản 07/10 | 🚦 |
|---|---|---|---|---|
| R1 | **D7 nhóm flashcard (trước/sau FSRS)** | Trước FSRS (17–22/9): **21,4%**. Sau FSRS (01–06/10): **19,1%**. D1 tăng từ 37,5% lên 42,1% | Mới (trước đây chưa đo được D7) | 🔴 Chưa kéo được D7 |
| R2 | D7 user dùng FSRS và nhóm không dùng | 22,4% / 9,6% (mở flashcard, không chấm) / 11,9% (chỉ vào Từ vựng) | Mức chênh vẫn còn, nhưng R1 cho thấy chủ yếu đến từ **selection bias** | 🟡 |
| P1 | Adoption | 806 user chấm ≥1 từ, bằng **11,5%** user vào Từ vựng. Số user chấm mỗi ngày **đi ngang ~110–125** từ 03/10 | Không tăng | 🟡 Bị giới hạn bởi flashcard |
| P2 | Quay lại ôn | **29,2%** user (cohort 01–06/10) có ôn lại từ đã vào SRS trong D1–7. **65%** trong 806 user chưa từng ôn lại lần nào | Tương đương | 🟡 Cần notification |
| M1 | Phân bố rating | **Khó 40,6% · Tốt 15,0% · Dễ 44,4%** (47.689 lượt). Tuần 2 không đổi. Ở phiên ôn, Khó chiếm **46–50%** | Xác nhận lại | 🔴 |
| M3 | Tốt nghiệp | **120 lượt tốt nghiệp**, trong đó **85% xảy ra khi học lại flashcard trong bài**, không nằm trong phiên ôn. ≥31 lượt tốt nghiệp **trong vòng <1 ngày** kể từ lần chấm đầu tiên của user. Có 1 lượt tốt nghiệp bằng nút **Khó** | **Đã xác nhận lỗi** (giả thuyết c) | 🔴 |
| T | Tracking | Từ **v2.0.32**, `is_first_entry` và `graduated` đổi kiểu **int 0/1 → chuỗi 'true'/'false'**. Query hoặc dashboard lọc `=1` sẽ ra **0 lượt ôn** từ 09/10 | Mới | 🔴 Cần sửa query |

**Verdict:**
1. **FSRS chưa tạo ra tác động retention đo được ở D7.** Trước khi có FSRS, user mở flashcard đã có D7 21,4%. Đây cũng chính là mức D7 của user dùng FSRS hiện nay (22,2–22,4%). Vì vậy mức chênh "dùng FSRS gấp đôi không dùng" chủ yếu do user chăm tự chọn chấm từ, chưa phải do FSRS. D1 có nhích lên (+4,6pp) nhưng chưa có ý nghĩa thống kê (p ≈ 0,1).
2. **Logic tốt nghiệp đang sai.** Khi học lại flashcard trong bài, một từ đã có trong SRS vẫn được +1 `review_count`, nên user có thể "tốt nghiệp" từ chỉ trong vài phút mà không qua lịch FSRS. Mô hình 5 cấp hiện không phản ánh đúng mức nhớ.
3. **Mapping rating vẫn là vấn đề thuật toán lớn nhất.** Nút Khó đang được dùng với nghĩa "quên" (gần 50% lượt chấm trong phiên ôn) nhưng FSRS tính là nhớ thành công.
4. **Nút thắt retention nằm ở việc kéo user quay lại ôn.** 2/3 user dùng FSRS chưa từng ôn lại lần nào, trong khi Phase 3 không có notification. Nếu không có lời nhắc thì lịch ôn tốt đến đâu cũng không phát huy được.

> **Đính chính bản 07/10:** (a) Màn onboarding, dashboard và phiên ôn **có được track** qua `screen_view` (`firebase_screen` = `theory_vocab_srs_onboarding/dashboard/session/result_scr_view`). Bản trước ghi "không có event" là chưa chính xác. (b) Giả thuyết (c) về tốt nghiệp sớm đã được xác nhận (xem mục 4).

---

## 1. Adoption & xu hướng (P1)

### 1.1 Theo ngày (version ≥2.0.29)

| Ngày | Active | Vào Từ vựng | Mở flashcard | **User chấm** | User ôn lại* | Lượt ôn lại* | User chấm / Từ vựng |
|---|---:|---:|---:|---:|---:|---:|---:|
| 01/10 | 713 | 283 | 33 | 20 | 1 | 14 | 7,1% |
| 02/10 | 1.625 | 575 | 72 | 55 | 19 | 203 | 9,6% |
| 03/10 | 2.339 | 847 | 123 | 110 | 31 | 601 | 13,0% |
| 04/10 | 2.633 | 890 | 131 | 112 | 39 | 775 | 12,6% |
| 05/10 | 2.830 | 946 | 130 | 116 | 52 | 1.431 | 12,3% |
| 06/10 | 3.244 | 1.035 | 131 | 121 | 53 | 1.632 | 11,7% |
| 07/10 | 3.038 | 1.022 | 137 | 115 | 48 | 2.405 | 11,3% |
| 08/10 | 3.046 | 1.018 | 130 | 125 | 63 | 2.197 | 12,3% |
| 09/10 | 2.870 | 929 | 118 | 111 | 55 | 1.989 | 11,9% |
| 10/10 | 2.957 | 883 | 123 | 119 | 48 | 1.964 | 13,5% |
| 11/10 | 2.867 | 911 | 119 | 123 | 59 | 1.744 | 13,5% |
| 12/10 | 3.203 | 1.028 | 112 | 111 | 63 | 2.254 | 10,8% |

\* Lượt chấm có `is_first_entry` = 0/'false', tức là từ đã có trong SRS. Đã chuẩn hoá theo cả 2 kiểu dữ liệu (xem mục 5).

- Từ 03/10, số user chấm mỗi ngày **đi ngang ở mức ~110–125**, tức là khoảng **12% user Từ vựng**. Số user ôn lại mỗi ngày đi ngang ở ~50–63, tương đương ~45–55% số user chấm trong ngày.
- Tỷ lệ mở flashcard trên user Từ vựng vẫn ở mức **~12–14%/ngày**, không khác giai đoạn 15–30/9 (13,2%). FSRS vẫn **chưa kéo thêm người vào flashcard**.

### 1.2 Funnel 01–12/10

| Bước | User | Ghi chú |
|---|---:|---|
| Active (≥2.0.29) | 18.921 | |
| Vào Từ vựng | 6.994 | 37,0% |
| Xem onboarding SRS | 931 | |
| Mở flashcard | 1.063 | 15,2% user Từ vựng |
| Mở phiên SRS (`srs_session`) | 1.099 | |
| Mở Tổng quan (`srs_dashboard`) | 378 | |
| **Chấm ≥1 từ** | **806** | 11,5% user Từ vựng |

- **Onboarding chuyển đổi thấp:** trong 01–13/10 có 1.016 user xem onboarding SRS, nhưng chỉ **215 user (21%) chấm từ sau đó**. Ngược lại, **71%** user chấm (614/867) **chưa từng xem onboarding**, tức là họ đi thẳng từ flashcard trong bài. Như vậy có 2 đường vào: (1) flashcard trong bài, chiếm đa số và chuyển đổi tốt; (2) entry SRS → onboarding, nơi khoảng 80% user rời đi. Giả thuyết: sau onboarding, queue của user còn trống và user bị yêu cầu quay về bài học để thêm từ. Cần xác nhận lại flow với PO/Design.

---

## 2. Retention (R1, R2)

### 2.1 So sánh trước/sau FSRS (cùng hành vi mở flashcard, không lọc theo việc chấm)

Mỗi user được tính từ ngày đầu tiên mở flashcard trong cửa sổ 6 ngày. "Quay lại" = có `user_engagement`.

| Nhóm | User | D1 | **D7** | Quay lại trong D1–7 | Số ngày active TB trong D1–7 |
|---|---:|---:|---:|---:|---:|
| **Mở flashcard, trước FSRS (17–22/9)** | 714 | 37,5% | **21,4%** | 66,9% | 1,85 |
| **Mở flashcard, sau FSRS (01–06/10, ≥2.0.29)** | 534 | 42,1% | **19,1%** | 67,8% | 1,88 |
| — trong đó chấm từ ngay ngày đầu | 378 | 45,2% | 22,2% | 71,7% | 2,03 |
| — trong đó không chấm | 156 | 34,6% | 11,5% | 58,3% | 1,49 |
| Vào Từ vựng, trước FSRS (17–22/9) | 5.048 | 26,3% | 12,2% | 50,1% | 1,15 |
| Vào Từ vựng, sau FSRS (01–06/10, ≥2.0.29) | 3.546 | 27,8% | 14,0% | 51,6% | 1,23 |

**Đọc kết quả:**
- Ở cấp **toàn bộ user mở flashcard**, D7 **không tăng** (21,4% → 19,1%, −2,3pp; sai số chuẩn ≈ 2,3pp nên không có ý nghĩa thống kê). Tỷ lệ quay lại trong D1–7 và số ngày active gần như không đổi. D1 tăng +4,6pp (≈1,6 sai số chuẩn, p ≈ 0,1), đây là tín hiệu nhẹ cần theo dõi thêm.
- FSRS **tách nhóm flashcard thành 2 phần**: user chịu chấm (D7 22,2%, bằng mức cũ) và user không chấm (D7 11,5%). Vì vậy mức chênh "FSRS vs không FSRS" ở bản 07/10 **chủ yếu là selection bias**.
- Nhóm sau FSRS còn có 2 yếu tố **đẩy số lên**: (1) chỉ gồm user đã cập nhật ≥2.0.29, vốn là nhóm năng động hơn; (2) widget cho user free cũng ra mắt ở v2.0.29. Dù có 2 yếu tố thuận lợi này, D7 vẫn không tăng, nên kết luận "chưa có tác động D7" khá chắc.
- Ở cấp Từ vựng có cải thiện nhẹ (D7 +1,8pp), nhưng phần này nhiều khả năng do bias version và widget, chưa thể gán cho FSRS.

### 2.2 Cohort theo nhóm hành vi (01–06/10)

| Nhóm (ngày index) | User | D1 | D7 | D1–7 | Ngày active TB D1–7 | Ôn lại trong D1–7 | Mở phiên SRS trong D1–7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Dùng FSRS** (ngày chấm đầu tiên) | 401 | 46,4% | **22,4%** | 72,8% | 2,09 | **29,2%** | 35,4% |
| Mở flashcard, không bao giờ chấm (đến 13/10) | 146 | 32,2% | 9,6% | 55,5% | 1,29 | — | 13,7% |
| Chỉ vào Từ vựng | 2.870 | 22,9% | 11,9% | 46,0% | 0,99 | — | 0,1% |

---

## 3. Thói quen ôn (P2, P3)

**Số ngày có ôn lại** (01–12/10, 806 user chấm):

| Số ngày có ôn lại | User | % |
|---|---:|---:|
| 0 (chưa từng ôn lại) | 524 | **65,0%** |
| 1 ngày | 161 | 20,0% |
| 2 ngày | 66 | 8,2% |
| 3 ngày | 27 | 3,3% |
| 4 ngày | 10 | 1,2% |
| ≥5 ngày | 18 | 2,2% |

- Chỉ **15%** user hình thành nhịp ôn ≥2 ngày, và **2,2%** ôn ≥5 ngày trong 12 ngày. Trong khi đó, giá trị của SRS đến từ việc ôn đều đặn.
- Phần 65% chưa ôn lại bao gồm cả user chấm phần lớn là Dễ. Các từ Dễ có initial stability ~8 ngày nên chưa đến hạn trong cửa sổ đo. Tuy vậy, user chấm Khó/Tốt cũng chỉ quay lại ở mức thấp.
- Metric PRD "session ôn / user / tuần" vẫn chưa tính chuẩn được, vì `theory_vocab_srs_result_scr_view` không phân biệt luồng học mới với luồng ôn.

---

## 4. Thuật toán (M1, M3)

### 4.1 Phân bố rating theo tuần và ngữ cảnh

`firebase_screen` trên `theory_vocab_srs_rate_click` cho biết lượt chấm diễn ra ở **phiên SRS** (`srs_session`) hay ở **flashcard trong bài**.

| Tuần | Loại | Ngữ cảnh | Lượt | Khó | Tốt | Dễ |
|---|---|---|---:|---:|---:|---:|
| 01–06/10 | Chấm lần đầu | Flashcard | 9.946 | 39,4% | 15,9% | 44,8% |
| 01–06/10 | Ôn lại | **Phiên SRS** | 2.563 | **49,9%** | 17,3% | 32,7% |
| 01–06/10 | Ôn lại | Flashcard trong bài | 1.626 | 40,3% | 10,1% | 49,6% |
| 07–12/10 | Chấm lần đầu | Flashcard | 13.993 | 39,0% | 14,1% | 46,8% |
| 07–12/10 | Ôn lại | **Phiên SRS** | 6.939 | **46,5%** | 18,9% | 34,6% |
| 07–12/10 | Ôn lại | Flashcard trong bài | 4.796 | 40,0% | 6,8% | 53,1% |
| **Tổng 01–12/10** | | | **47.689** | **40,6%** | **15,0%** | **44,4%** |

- Phân bố **không đổi giữa 2 tuần**, nên đây không phải hiệu ứng "mới làm quen". Ở phiên ôn đúng hạn, **gần một nửa lượt chấm là Khó**. Đây là dấu hiệu user đang dùng Khó với nghĩa "quên", trong khi FSRS vẫn tăng stability và giãn interval cho các lượt này (phân tích chi tiết ở bản 07/10, mục 4.2).
- Theo user (609 user chấm ≥10 lần): **111 user (18%)** chấm ≥90% Dễ, **76 user (12%)** chấm ≥90% Khó.
- Nút Tốt, vốn là nút mặc định trong FSRS, vẫn chỉ chiếm **15%**.

### 4.2 Tốt nghiệp sớm: đã xác nhận nguyên nhân

Dữ liệu 22/9–13/10 có **120 lượt `graduated`**:

| Ngữ cảnh khi tốt nghiệp | Lượt | % |
|---|---:|---:|
| **Flashcard trong bài** (học lại bài, từ đã có trong SRS) | 102 | **85%** |
| Phiên SRS | 16 | 13% |
| Khác (màn kết quả) | 2 | 2% |

- **≥31 lượt tốt nghiệp xảy ra trong vòng <1 ngày** kể từ lần chấm đầu tiên của user. Có trường hợp chỉ sau ~15 phút (0,01 ngày). Theo FSRS-6 default, cần ít nhất vài tuần mới đủ 5 lần ôn đến hạn thành công.
- Có **1 lượt tốt nghiệp với rating Khó**, trái với PRD ("Khó không tăng review_count").
- Ngay cả 16 lượt tốt nghiệp trong phiên SRS (1 user, đúng ngày thứ 7) cũng khó đạt được nếu chỉ ôn từ đến hạn. Cần dev kiểm tra thêm khả năng ôn trước hạn hoặc learning step được +1.
- **Kết luận:** giả thuyết (c) trong bản 07/10 **đúng**. Mỗi lần user học lại flashcard trong bài và chấm một từ đã có trong SRS, lượt đó được tính là một lần ôn thành công, **bỏ qua lịch FSRS**. Có ~6.400 lượt "ôn lại" kiểu này (13% tổng lượt chấm), và trong luồng này Tốt chỉ chiếm 7–10%, Dễ chiếm 50–53%. User học lại bài và bấm Dễ liên tục, nên từ "tốt nghiệp" và **rời khỏi SRS** dù chưa được ôn giãn cách lần nào.

---

## 5. Tracking

| Vấn đề | Chi tiết | Hậu quả | Mức |
|---|---|---|---|
| **Đổi kiểu param từ v2.0.32** | `is_first_entry`, `graduated`: ≤2.0.31 là `int_value` 0/1, ≥2.0.32 là `string_value` 'true'/'false' | Query hoặc dashboard lọc `int_value = 1/0` sẽ thấy **số user ôn lại giảm từ ~50 xuống 3–7/ngày** từ 09/10 (giả) và **tốt nghiệp = 0** | 🔴 |
| Thiếu `word_id`, `interval`, `stability`, `elapsed_days` | Như bản 07/10, chưa bổ sung ở 2.0.32/2.0.33 | Không đo được recall thực tế và interval distribution, nên không kiểm chứng được FSRS | 🔴 |
| Màn kết quả không phân biệt học mới / ôn | Như bản 07/10 | Không tính được primary metric "session ôn / user / tuần" | 🟠 |
| Màn onboarding, dashboard, phiên SRS | **Đã có** qua `screen_view.firebase_screen` (`theory_vocab_srs_onboarding/dashboard/session/result_scr_view`) | Đo được funnel entry. Chưa có `due_count` của entry card | 🟢 (đính chính) |
| Ngữ cảnh chấm | `firebase_screen` trên `rate_click` phân biệt được phiên SRS và flashcard trong bài | Dùng được để tách "ôn đúng lịch" và "học lại" | 🟢 |

Query chuẩn hoá đề xuất:
```sql
(SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING))
 FROM UNNEST(event_params) WHERE key='is_first_entry') IN ('1','true')
```

---

## 6. Đề xuất (cập nhật)

| # | Đề xuất | Lý do | Owner | Ưu tiên |
|---|---|---|---|---|
| 1 | **Sửa logic `review_count`**: chỉ tính +1 khi user chấm từ **đến hạn** trong **phiên SRS**. Học lại flashcard trong bài vẫn có thể gửi rating vào FSRS (nếu muốn), nhưng **không được +1 cấp và không được tốt nghiệp**. Khó không bao giờ +1 | 85% lượt tốt nghiệp đến từ học lại bài, ≥31 lượt trong <1 ngày, có lượt tốt nghiệp bằng Khó | Dev | **P0** |
| 2 | **Sửa mapping rating** (giữ nguyên đề xuất ngày 07/10): "Chưa nhớ" → Again · "Nhớ" → Good · "Dễ" → Easy, hoặc giữ UI và map Khó → Again | Khó chiếm 46–50% lượt chấm trong phiên ôn và không giảm ở tuần 2 | PO + Dev | **P0** |
| 3 | **Cập nhật mọi query/dashboard** dùng `is_first_entry`/`graduated` theo cách chuẩn hoá ở mục 5. Thống nhất kiểu param cho các event mới (BA ghi vào event spec) | Từ 09/10 số liệu bị sai nếu chỉ đọc `int_value` | Data + BA | **P0** |
| 4 | **Notification nhắc ôn "N từ đến hạn"** (US-06), kết hợp **widget "từ cần ôn hôm nay"** (đề xuất #5 của [[2026-10-12-topik-widget-flow-evaluation]]) | 65% user chưa từng ôn lại, D7 nhóm flashcard không tăng. Lịch ôn chỉ có giá trị khi user được nhắc quay lại | PO | **P1 (nâng lên)** |
| 5 | **Sửa đường vào từ onboarding**: sau onboarding, đưa user vào ngay một phiên học có sẵn từ gợi ý (vd 10 từ đầu tiên của level đang học) thay vì để queue trống | 1.016 user xem onboarding, chỉ 21% chấm từ sau đó | PO + Design | P1 |
| 6 | Bổ sung tracking: `word_id`, `elapsed_days`, `stability`, `next_interval_days`, `review_count` trên rate_click; `mode=learn/review` trên result; `due_count` trên entry card | Giữ nguyên từ bản 07/10, vẫn chưa làm | BA + Dev | P1 |
| 7 | Mở rộng trigger vào SRS (từ sai trong test/luyện tập tự động vào SRS) | Reach vẫn dừng ở ~12% user Từ vựng/ngày, không tăng | PO | P1 |
| 8 | **A/B test** (Remote Config bật/tắt notification SRS) khi triển khai #4 | So sánh trước/sau cho thấy chưa có lift D7. Cần A/B để đo lift thực tế của bước tiếp theo | PO + Data | P2 |
| 9 | Đánh giá lại D30 **sau 08/11**. Nếu #1–#2 được ship trước đó, tách cohort trước/sau bản fix | | PO + Data | — |

---

## 7. Alignment chiến lược

- FSRS (SRS) nằm trong **Retention Bundle của Trục 0** ([[STRATEGY_4M_2026-2028]]), nên hướng đi đúng chiến lược.
- ⚠️ **Cảnh báo:** Target Trục 0 là D30 Android ≥2,5%, D1 ≥22%, DAU/MAU ≥9% vào cuối Q3/2026. Sau 12 ngày, FSRS **chưa tạo được lift D7** ở nhóm user mục tiêu, và TOPIK vẫn chưa có Streak/Daily Mission. Trong trạng thái hiện tại (không có notification, reach ~12% user Từ vựng), không nên kỳ vọng FSRS đóng góp đáng kể vào target D30 của Trục 0. Ưu tiên #1, #2 và #4 là điều kiện cần để SRS thực sự trở thành hạ tầng retention.

---

## 8. Phương pháp & caveat

- **Kỳ đo**: 01–12/10/2026 dùng bảng daily. Retention theo dõi đến hết 13/10 (bảng daily 13/10 đã có nhưng có thể chưa chốt hẳn). Không dùng intraday.
- **Trước/sau FSRS**: nhóm trước gồm mọi version trong 17–22/9, nhóm sau chỉ gồm ≥2.0.29 trong 01–06/10. Nhóm sau có bias thuận lợi (user cập nhật sớm, có widget free). D7 của cohort 22/9 rơi vào 29/9, của cohort 03/10 rơi vào 10/10 (Quốc khánh Đài Loan). Ảnh hưởng của 2 mốc này nhỏ nhưng nên lưu ý.
- **Ôn lại** = lượt chấm có `is_first_entry` ∈ {0, 'false'}. **Ngữ cảnh** = `firebase_screen` của event (session / flashcard / khác).
- **Tốt nghiệp** = `graduated` ∈ {1, 'true'}. "Ngày kể từ lần chấm đầu" được tính theo **lần chấm đầu tiên của user**, không phải của từ (vì không có `word_id`), nên đây là cận trên. Thực tế từ có thể tốt nghiệp còn nhanh hơn.
- Có 91 user-ngày ôn lại ở phiên SRS dù user chưa có lượt chấm nào trong 01–12/10. Khả năng là từ được đồng bộ qua server (đổi thiết bị/cài lại) hoặc chấm từ trước 01/10. Lượng này không ảnh hưởng kết luận.
- Ý nghĩa của màn `srs_session` được suy ra từ tên và hành vi. Mọi user chấm đều đi qua màn này trước lần chấm đầu, nên đây có thể là màn bao ngoài flashcard. Cần dev xác nhận để chốt cách đọc funnel ở mục 1.2.
