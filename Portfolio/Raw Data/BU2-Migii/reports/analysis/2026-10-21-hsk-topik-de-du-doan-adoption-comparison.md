# So sánh adoption và tỷ lệ hoàn thành Đề dự đoán: Migii HSK và Migii TOPIK, tháng 10/2026

**Ngày:** 2026-10-21
**Phạm vi:** Đề dự đoán của hai app trong đợt thi tháng 10, tính trên toàn bộ thời gian mở bán trong app:
- **HSK đợt 3:** 06–17/10 (thi 17/10, 12 ngày). Popup chạy đủ từ 08/10.
- **TOPIK kỳ 108:** 05–18/10 (thi 18/10, 14 ngày). Thẻ Home hiện suốt kỳ.

**Nguồn:** BigQuery `migii-hsk.analytics_283900292` và `migiitopik.analytics_309406280`, bảng daily (đã có đủ tới 18/10). Phần chính chỉ tính app (iOS + Android). Web tách riêng ở mục 4.
**Tác giả:** BO (thangnd)

> Hai app dùng event khác nhau, nên mỗi bước phễu được ghép theo ý nghĩa. Cách ghép nằm ở Phụ lục. Mọi số là **user duy nhất** trong kỳ.

---

## 1. Tóm tắt

| Chỉ số (app) | HSK | TOPIK | TOPIK / HSK |
|---|---|---|---|
| User active trong kỳ | 34.960 | 31.053 | 0,9× |
| **User bắt đầu làm đề** | **44** | **186** | **4,2×** |
| … trên 1.000 user active | 1,3 | 6,0 | **4,7×** |
| **User hoàn thành đề** | **32** | **79** | 2,5× |
| … trên 1.000 user active | 0,9 | 2,5 | 2,8× |
| **Tỷ lệ hoàn thành** (hoàn thành / bắt đầu) | **73%** | **42%** | — |
| Tỷ lệ hoàn thành đề Full thường cùng kỳ (đối chứng) | 51% | TOPIK I 38% / TOPIK II 15% | — |

1. **Adoption của TOPIK gấp ~4,7 lần HSK** dù hai app có lượng user active tương đương. Phần lớn chênh lệch nằm **sau paywall**. Tỷ lệ user tới màn tính năng gần như bằng nhau (HSK 6,8%, TOPIK 7,6%), nhưng sau paywall TOPIK có 12,3% user vào làm đề, HSK chỉ có 3,5%.
2. **HSK hoàn thành tốt hơn (73% so với 42%)**, nhưng cỡ mẫu nhỏ (44 user) và tập trung ở HSK3–5 (80%). Ở cả hai app, đề dự đoán được làm hết nhiều hơn đề Full thường: HSK cao hơn 22 điểm %, TOPIK I cao hơn 7 điểm %, TOPIK II cao hơn 16 điểm %. Người dùng có động lực hoàn thành đề sát ngày thi.
3. **TOPIK II là điểm yếu về hoàn thành (31%).** Đây là nhóm mua nhiều nhất (2/3 người bấm mua) nhưng chỉ 1/3 làm hết đề.
4. Tính tổng số user làm xong đề, **TOPIK đạt 79 user, HSK đạt 41 user** (app 32 + web 9).

---

## 2. Phễu adoption (app)

| Bước | HSK | % active | TOPIK | % active |
|---|---|---|---|---|
| User active | 34.960 | 100% | 31.053 | 100% |
| Thấy điểm vào (HSK: popup / TOPIK: thẻ Home) | 18.031 | 51,6% | 21.435 | 69,0% |
| Bấm vào | 7.580 | 21,7% | 4.306 | 13,9% |
| Tới màn tính năng (HSK: danh sách đề / TOPIK: chọn TOPIK I/II) | 2.383 | 6,8% | 2.371 | 7,6% |
| Thấy paywall | 1.245 | 3,6% | 1.516 | 4,9% |
| Bấm mua đề lẻ | 55 | 0,16% | 134 | 0,43% |
| **Bắt đầu làm đề** | **44** | **0,13%** | **186** | **0,60%** |
| **Hoàn thành đề** | **32** | **0,09%** | **79** | **0,25%** |

**Tỷ lệ chuyển đổi giữa các bước:**

| Bước → bước | HSK | TOPIK |
|---|---|---|
| Thấy → bấm | 42,0% | 20,1% |
| Bấm → tới màn tính năng | **31,4%** | 55,1% |
| Màn tính năng → paywall | 52,2% | 63,9% |
| Paywall → bấm mua đề lẻ | 4,4% | 8,8% |
| Paywall → bắt đầu làm đề* | **3,5%** | **12,3%** |

\* So với số user thấy paywall, không phải phễu tuần tự. Một phần user TOPIK vào thẳng đề mà không qua paywall.

**Nhận xét:**
- **Đầu phễu:** popup HSK được bấm nhiều gấp đôi thẻ TOPIK, nhưng chỉ 31% lượt bấm dẫn tới danh sách đề. Có hai nguyên nhân, đã nêu trong [[2026-10-14-hsk-de-du-doan-evaluation]]: v2.3.51 có popup nhưng không có màn đề (iOS mất 08–10/10), và popup Đấu trường chen vào 14–17/10. Thẻ Home của TOPIK hiện cố định, được bấm ít hơn nhưng dẫn vào tính năng tốt hơn.
- **Cuối phễu là nơi tạo ra chênh lệch.** TOPIK cho user Premium gói 1 năm / vĩnh viễn làm đề sẵn, nên nhiều user vào đề mà không cần mua lẻ. Kỳ 108 có 112/246 user vào nội dung theo cách này, theo [[2026-10-14-topik-de-du-doan-evaluation]]. HSK thì đề lẻ là đường vào duy nhất. Bấm gói miA / Premium chỉ dẫn sang màn Premium, nên phần lớn user dừng ở paywall.
- **Tỷ lệ mua lẻ trên paywall của TOPIK gấp đôi HSK** (8,8% so với 4,4%). Ở TOPIK, chỉ Premium được mua lẻ, giá 56K. Ở HSK, mọi user đều được mua, giá ~100K.
- **Tỷ lệ người mua vào làm đề:** TOPIK có 81/134 user bấm mua đã mở đề 108 (60%). HSK có 19/25 user xác nhận thanh toán đã mở đề (76%), nhưng xác nhận thanh toán chưa chắc là đã trả tiền.

---

## 3. Tỷ lệ hoàn thành

### 3.1 Theo đề (app)

| Đề | Bắt đầu | Hoàn thành | Tỷ lệ | Đề Full thường cùng kỳ (đối chứng) |
|---|---|---|---|---|
| **HSK** (tất cả level) | 44 | 32 | **73%** | 51% (2.205 / 4.297) |
| … HSK3–5 | 35 | 28 | 80% | |
| … HSK1–2 | 11 | 4 | 36% | |
| **TOPIK I - 108** | 101 | 45 | **45%** | 38% (723 / 1.927) |
| **TOPIK II - 108** | 129 | 40 | **31%** | 15% (154 / 1.020) |
| **TOPIK 108** (user duy nhất) | 186 | 79 | **42%** | |

- HSK cao hơn TOPIK ở mọi so sánh. Tuy vậy mức nền của hai app đã khác nhau: đề Full thường của HSK có 51% user làm hết, TOPIK chỉ 15–38%. Phần lớn chênh lệch là do đặc thù đề và app, không riêng gì đề dự đoán. Đề TOPIK II dài nhất và có phần Viết.
- **So với đề thường của chính app, đề dự đoán TOPIK tăng mạnh hơn:** TOPIK II tăng gấp đôi (15% lên 31%), HSK tăng 1,4 lần (51% lên 73%).
- HSK1–2 hoàn thành thấp (36%). Gói đợt 3 chỉ có đề HSK3–6 + HSKK, nên nhóm này nhiều khả năng đang làm đề cũ hoặc làm thử.
- 32/44 user HSK xem kết quả, và 29 trong số đó bấm xem đáp án. Tất cả kết quả có `ai_graded=0`, tức chưa ai dùng lượt AI chấm.
- TOPIK: 44/186 user (24%) làm cả hai đề TOPIK I và II.

### 3.2 Tổng hợp app + web

| | HSK app | HSK web | TOPIK app | TOPIK web |
|---|---|---|---|---|
| Bắt đầu | 44 | 16 | 186 | không có tracking |
| Hoàn thành | 32 | 9 | 79 | không có tracking |
| Tỷ lệ | 73% | 56% | 42% | — |

---

## 4. Web

- **HSK web:** 254 user bấm "Bắt đầu" trên trang Đề dự đoán (`prediction_start_click`), nhưng **chỉ 16 user thực sự vào làm đề** (6%). Những user còn lại dừng ở yêu cầu mua hoặc yêu cầu Premium. Như vậy kết luận "web có 254 user bắt đầu, gấp 4 lần app" trong [[2026-10-14-hsk-de-du-doan-evaluation]] mục 6 cần đọc lại: 254 là **số lượt bấm**, không phải số user làm đề. Số user làm đề trên web thấp hơn app.
- **TOPIK web:** BQ chỉ ghi 15 đơn `purchase` (75K, chuyển khoản). Không có event làm đề trên web, nên không đo được adoption và hoàn thành.

---

## 5. Hàm ý và đề xuất

| # | Đề xuất | Cơ sở | Owner | Ưu tiên |
|---|---|---|---|---|
| 1 | **HSK: cho Premium vĩnh viễn / miA vào thẳng đề**, theo mô hình TOPIK. Hiện bấm gói này chỉ dẫn sang màn Premium, mua xong không được đưa lại vào đề. | Paywall → làm đề: HSK 3,5%, TOPIK 12,3%. Gần một nửa user vào đề TOPIK 108 không cần mua lẻ. Hướng này khớp đề xuất #1 (gói vĩnh viễn tặng đề) trong báo cáo HSK 14/10 | PO HSK | P0 cho kỳ T12 |
| 2 | **HSK: điểm vào cố định** (thẻ Home / tab Thi thử), giống thẻ Home TOPIK | Popup HSK: bấm → danh sách 31%. Thẻ TOPIK: bấm → màn chọn đề 55% | PO HSK + Dev | P0 |
| 3 | **TOPIK II: cho làm và nộp theo phần** (Nghe / Đọc / Viết), lưu tiến độ để làm tiếp, kèm noti nhắc làm tiếp trước D-3 | Chỉ 31% user làm hết TOPIK II - 108. Đây là nhóm mua chính (66% người bấm mua) | PO TOPIK | P1 |
| 4 | **Nhắc người đã sở hữu đề vào làm** (cả hai app). Mục tiêu là ≥ 80% người mua mở đề | TOPIK: 40% người bấm mua chưa mở đề 108 | PO + MKT | P1 |
| 5 | **Chuẩn hoá tracking để so sánh được giữa hai app:** HSK thêm `forecast_submit_click`; TOPIK thêm `mode=prediction` cho `exam_*_hard_*`; TOPIK web thêm event làm đề; HSK web gắn id đề dự đoán vào event `exam_full_test_*` | Phải ghép tay theo `test_No` / id trang, và không đo được TOPIK web | Tech | P2 |

**Đối chiếu chiến lược:** cả hai hướng đều phù hợp chiến lược. Với HSK, Q4 là *Monetization Scale* ([[migii-hsk-strategy-2026]]), và việc dùng Đề dự đoán để kéo user lên gói vĩnh viễn giúp tăng ARPU. Với TOPIK, Đề dự đoán thuộc trụ cột CR & ARPU ([[topik-overview]]). Không phát hiện xung đột với chiến lược.

---

## 6. Giới hạn dữ liệu

1. **Điều kiện hai đợt khác nhau:** HSK chạy 12 ngày, TOPIK 14 ngày. HSK bị lỗi v2.3.51 và trùng với Đấu trường. Cơ chế mua cũng khác: TOPIK chỉ Premium mua lẻ, Premium 1 năm / vĩnh viễn có sẵn đề; HSK mọi user mua lẻ. So sánh này cho thấy kết quả của từng mô hình, không phải chỉ so nội dung đề.
2. **HSK "bắt đầu" lấy theo `forecast_start_click`.** Với đề thường, event start từng ghi thiếu khi user vào đề không qua danh sách (xem [[2026-08-26-hsk-de-du-doan-evaluation]]). Ở đây cả 32 user có kết quả đều có event start, nên chưa thấy ghi thiếu. Cỡ mẫu nhỏ (44 user), nên tỷ lệ 73% có khoảng dao động rộng (khoảng ±13 điểm %).
3. **TOPIK "hoàn thành"** = có `submit_click` hoặc `result_scr_view` của đề `test_No` 108. **HSK "hoàn thành"** = có `forecast_result_scr_view`, vì HSK không có event nộp bài.
4. Đối chứng HSK là `trial_exam_full_*`. Đối chứng TOPIK là `exam_topikI/II_full_*` (khác `hard`), cùng kỳ.
5. HSK app gồm cả đề của các đợt trước, vì event `forecast_*` không có id đề. TOPIK chỉ tính đề 108. TOPIK 105–107 có thêm 51 user bắt đầu trong kỳ, không tính vào bảng.
6. User active = có `user_engagement` / `screen_view` (HSK có thêm `home_scr_view`) trên app trong kỳ.

---

## Phụ lục: ghép event

| Bước | HSK (`forecast_*`) | TOPIK |
|---|---|---|
| Thấy điểm vào | `forecast_popup_scr_view` | `topik105_home_card_view` |
| Bấm vào | `forecast_popup_click`, `home_tab_forecast_click`, `home_forecast_click` (hoặc đã tới danh sách) | `topik105_home_card_click` |
| Màn tính năng | `forecast_list_scr_view` | `exam_level_click` với `source` = `predict_topik_*` |
| Paywall | `forecast_paywall_scr_view` | `topik105_paywall_view` |
| Bấm mua đề lẻ | `forecast_package_click` với `package` ∈ {a, b} | `topik105_purchase_click` |
| Bắt đầu | `forecast_start_click` | `exam_topikI/II_hard_start_click`, `test_No` LIKE '%108' |
| Hoàn thành | `forecast_result_scr_view` | `exam_topikI/II_hard_submit_click` ∪ `_result_scr_view`, `test_No` 108 |
| Web | `prediction_start_click` → `exam_full_test_start_click` / `_submit_click` / `_result_scr_view` trên trang có id 2748, 2750, 2755–2761 | chỉ có `purchase` |

## Tài liệu liên quan

- [[2026-10-14-hsk-de-du-doan-evaluation]] — Đánh giá Đề dự đoán HSK đợt 3
- [[2026-10-19-topik-de-du-doan-ky-108-data]] — Data Đề dự đoán TOPIK kỳ 108 sau ngày thi
- [[2026-10-14-topik-de-du-doan-evaluation]] — Đánh giá Đề dự đoán TOPIK kỳ 108 tại D-5
- [[migii-hsk-strategy-2026]] — Chiến lược HSK 2026
- [[topik-overview]] — Tổng quan TOPIK
