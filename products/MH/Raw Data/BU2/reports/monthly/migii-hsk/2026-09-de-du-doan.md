# Báo cáo Đề dự đoán Migii HSK — Tháng 9/2026

**Ngày:** 2026-10-07
**Kỳ báo cáo:** 01/09–30/09/2026. Tính năng chỉ chạy **01/09–13/09** (13 ngày), tắt cho mọi version từ 14/09.
**So sánh với:** Đợt bán 1 (04/08–23/08, kỳ thi 23/08)
**Nguồn dữ liệu:** BigQuery GA4 `migii-hsk.analytics_283900292` (app iOS + Android); `data/raw/purchase-history-2024-06_2026-10.xlsx` (sheet HSK); Power BI theo [[2026-09-marketing-migii-hsk]]
**Tác giả:** BO (thangnd)

---

## Tóm tắt

| Chỉ số T9 | Giá trị | So với đợt 1 / KPI |
|---|---|---|
| Doanh thu Prediction (Power BI) | **1,55M** / 16 đơn | T8: 9,36M / 92 đơn. KPI ≥12M/tháng → đạt **12,9%** 🔴 |
| Đơn đề lẻ (purchase-history) | **23 đơn** trong 13 ngày (1,8 đơn/ngày) | Đợt 1: 109 đơn / 20 ngày (5,5 đơn/ngày) |
| Người mua đã từng mua trước đó | **21/23 (91%)**, trong đó 13 người đã có gói vĩnh viễn | Đợt 1: 39/109 (36%) |
| User thấy popup Đề dự đoán | 24.943 (62% user active) | Đợt 1: 59,5% |
| Paywall → xác nhận thanh toán đề lẻ | **0,48%** (22/4.607) | Đợt 1: 3,7% (245/6.677) |
| Popup rơi vào Beginner + HSK1 | **67%** lượt phủ, nhưng chỉ 1/22 người xác nhận thanh toán | Gói chỉ có đề HSK 3–6 + HSKK |
| Đơn gói thường có bấm gói miA/Premium trên paywall Đề dự đoán ≤7 ngày trước khi mua | 19/247 đơn (7,7%), ~12,9M | Đây là mức trần, không phải tác động nhân quả |

**Kết luận:**
1. **Đề dự đoán bán lẻ ở T9 gần như không có sức bán mới.** Đơn/ngày chỉ bằng một phần ba đợt 1, và 91% người mua là khách cũ. Từ 04/09 đề lẻ đã mở bán cho mọi tài khoản, nhưng trong 20 đơn sau mốc này vẫn chỉ có 2 người mua lần đầu.
2. **Tính năng hiển thị sai đối tượng.** 67% lượt phủ popup rơi vào Beginner và HSK1, trong khi gói chỉ có đề HSK 3–6 và HSKK. Nhóm HSK3–6 chỉ chiếm 24% lượt phủ nhưng có 20/22 người xác nhận thanh toán.
3. **Giá trị lớn hơn nằm ở vai trò dẫn sang gói vĩnh viễn.** Ở đợt 2, paywall có thêm lựa chọn miA/Premium. Số user bấm 2 gói này (192 và 167) gấp khoảng 3 lần số user bấm gói lẻ A/B (42 và 79). Có 19 đơn gói thường đã bấm gói miA/Premium trên paywall Đề dự đoán trong 7 ngày trước khi mua (~12,9M), lớn hơn nhiều so với 1,55M doanh thu đề lẻ.
4. **Người đã sở hữu đề dùng rất ít.** Trong T9 chỉ có 64 user bắt đầu làm đề và 23 user xem kết quả.

**Đề xuất chính:** Với kỳ thi T12, không đặt KPI theo số đơn đề lẻ. Dùng Đề dự đoán làm quà kèm gói vĩnh viễn và đo bằng số đơn gói vĩnh viễn đi qua paywall Đề dự đoán. Chỉ hiển thị cho user HSK3–6/HSKK, và cần có điểm vào trong tab Thi thử của bản v2.3.45+. Kế hoạch marketing T10 đang mâu thuẫn với đề xuất này, xem mục 8.

---

## 1. Bối cảnh: hai đợt bán

| Mốc | Đợt 1 | Đợt 2 (vắt qua T8–T9) |
|---|---|---|
| Thời gian chạy trên app | 04–07/08 → 23/08 (ngày thi) | ~27–28/08 → 13/09; tắt mọi version từ 14/09 |
| Lựa chọn trên paywall (`forecast_package_click.package`) | Gói A (HSK), Gói B (HSK + HSKK) | A, B, **miA**, **Premium** (thêm 2 gói vĩnh viễn) |
| Điều kiện mua đề lẻ | Mở cho mọi user | Đến 04/09 chỉ bán cho tài khoản vĩnh viễn, hoặc tặng kèm khi mua gói vĩnh viễn (theo [[2026-W36-migii-hsk]]) |
| Điểm vào | Popup Home, tab Đề dự đoán thay nút Lộ trình, card trên Home | Như đợt 1. Từ v2.3.45 (rollout 10–13/09) chỉ còn popup |
| Ads | — | Meta Đề dự đoán từ 01/09 (RET, sau chuyển Broad). W39 đánh giá không hiệu quả |

Phần còn lại so sánh **T9 (01–13/09)** với **đợt 1 (07–23/08 trên BQ, vì BQ chỉ có dữ liệu từ 07/08)**.

---

## 2. Kết quả kinh doanh

### 2.1 Doanh thu (Power BI)

| | T9/2026 | T8/2026 |
|---|---|---|
| Doanh thu Prediction | **1,55M** | 9,36M |
| Số đơn | 16 | 92 |
| Giá TB | 96.737đ | 101.742đ |
| Tỷ trọng đơn trong tổng gói | 3,8% | 18,6% |
| Đơn Android / iOS / Web | **0** / 10 / 6 | 36 / 33 / 23 |
| Renew (đơn của người đã từng mua) | 12/16 (75%) | 29,3% |

- KPI ≥12M/tháng chỉ đạt 12,9%. Cộng T8–T9 được 10,9M. Mục tiêu trong PRD cho riêng đợt 1 là 300 đơn / ~31M; thực tế đợt 1 đạt 109 đơn (36%).
- Android không có đơn Prediction nào trong T9. Đây cũng là nền tảng chịu hạn chế "chỉ bán cho tài khoản vĩnh viễn đến 04/09".

### 2.2 Đơn hàng theo purchase-history

> File purchase-history (`active=1`, theo `thoi_gian_tao`) đếm được 23 đơn, nhiều hơn Power BI (16). Lệch có thể do cách ghi nhận đơn chuyển khoản/web. Cột `platform` của HSK là nền tảng của giao dịch gần nhất của user, không phải của từng đơn, nên **không dùng file này để tách theo nền tảng**. Đã loại `ios-sandbox` (đơn test) và `migii_hsk_mia_custom`.

| | Đợt 1 (04–23/08) | Đợt 2 (27/08–13/09) | T9 (01–13/09) |
|---|---|---|---|
| Số đơn đề lẻ | 109 | 26 | **23** |
| Số ngày bán | 20 | ~17 | 13 |
| Đơn/ngày | **5,5** | 1,5 | 1,8 |
| Gói B (HSK + HSKK) / Gói A (HSK) | 94 / 15 | 24 / 2 | 21 / 2 |
| Người mua đã từng mua trước đó | 39 (36%) | 24 (92%) | **21 (91%)** |
| … trong đó đã có gói vĩnh viễn | 25 | 16 | 13 |
| Người mua lần đầu | 70 | 2 | **2** |

Đơn theo ngày trong T9: 01/09 (2), 03/09 (2), 04/09 (2), 06/09 (1), 07/09 (2), 08/09 (2), 09/09 (2), **10/09 (5)**, 11/09 (2), 12/09 (2), 13/09 (1).

**Nhận xét:**
- Đợt 2 bán gần như chỉ cho tệp khách cũ. Điều này khớp với ghi nhận của Power BI (renew 75%) và với W39 ("không chạy RET do tệp quá bé").
- Việc mở bán đề lẻ cho mọi tài khoản từ 04/09 không tạo thêm người mua mới: 20 đơn sau mốc này chỉ có 2 người mua lần đầu.
- Gói B chiếm 91%. Người mua gần như luôn chọn combo có HSKK.

---

## 3. Phễu sử dụng: T9 so với đợt 1

User iOS + Android, BQ, đếm user distinct trong kỳ. Lưu ý T9 có 13 ngày, đợt 1 có 17 ngày.

| Bước | Đợt 1 (07–23/08) | T9 (01–13/09) | Ghi chú |
|---|---|---|---|
| User active | 50.257 | 40.224 | `user_engagement`/`screen_view`/`home_scr_view` |
| Thấy popup Đề dự đoán | 29.883 (59,5%) | 24.943 (62,0%) | Độ phủ không giảm |
| Bấm popup | 13.073 (43,7%) | 9.911 (39,7%) | |
| Vào danh sách đề | 17.621 (35,1% active) | 11.983 (29,8%) | Giảm 11–13/09 do v2.3.45 (mục 7) |
| Bấm 1 đề | 6.730 | 4.641 | 99% là đề đang khóa |
| Thấy paywall | 6.677 (37,9% danh sách) | 4.607 (38,4%) | Tỷ lệ giữ nguyên |
| Bấm chọn gói | 818 (12,3% paywall) | 414 (9,0%) | |
| … gói lẻ A / B | 394 / 528 | **42 / 79** | |
| … gói miA / Premium | — | **192 / 167** | Chỉ có ở đợt 2 |
| Màn thanh toán đề lẻ | 818 | 111 | Bấm miA/Premium sẽ sang màn Premium |
| Xác nhận thanh toán đề lẻ | 245 (**3,7%** paywall) | 22 (**0,48%**) | |
| … chuyển khoản / IAP (user) | 176 / 100 | 18 / 7 | Chuyển khoản chiếm phần lớn |

**Nhận xét:**
- **Phần đầu phễu vẫn khỏe.** Độ phủ popup (62%) và tỷ lệ danh sách → paywall (~38%) gần như không đổi so với đợt 1. User vẫn tò mò và vẫn tới paywall.
- **Phễu đứt ở bước chọn gói.** Tỷ lệ paywall → xác nhận đề lẻ giảm từ 3,7% xuống 0,48% (khoảng 8 lần). Có hai lý do: (1) đến 04/09, user chưa có gói vĩnh viễn không mua được đề lẻ; (2) paywall có thêm miA/Premium, nên phần lớn lượt bấm chuyển sang gói vĩnh viễn (xem mục 5).

### Theo ngày (user)

| Ngày | Active | Popup | Danh sách | Paywall | Chọn gói | TT đề lẻ | Xác nhận |
|---|---|---|---|---|---|---|---|
| 01/09 | 5.307 | 3.434 | 1.276 | 451 | 41 | 6 | 2 |
| 03/09 | 5.683 | 2.685 | 1.226 | 437 | 43 | 9 | 0 |
| 06/09 | 4.796 | 3.142 | 1.180 | 418 | 45 | 17 | 2 |
| 08/09 | 5.567 | 3.743 | 1.406 | 502 | 39 | 9 | 2 |
| 10/09 | 6.004 | 2.790 | 1.292 | 437 | 42 | 12 | 5 |
| 11/09 | 5.532 | 3.562 | 977 | 364 | 31 | 11 | 1 |
| 12/09 | 5.443 | 3.501 | 630 | 225 | 14 | 5 | 2 |
| 13/09 | 5.362 | 2.149 | 302 | 115 | 8 | 6 | 1 |
| 14/09 → | ~6.000 | ~0 | ~0 | ~0 | 0 | 0 | 0 |

---

## 4. Lệch đối tượng theo level

Gói Đề dự đoán chỉ gồm **đề HSK 3–6 và HSKK**, nhưng popup hiện cho mọi level.

| Level (T9) | Thấy popup | % lượt phủ | Danh sách | Paywall | Chọn gói | Paywall → chọn gói | Xác nhận TT |
|---|---|---|---|---|---|---|---|
| Beginner | 6.778 | 25,2% | 2.674 | 734 | 41 | 5,6% | 0 |
| HSK1 | 11.173 | **41,6%** | 5.876 | 1.747 | 120 | 6,9% | 1 |
| HSK2 | 2.238 | 8,3% | 1.061 | 399 | 27 | 6,8% | 1 |
| HSK3 | 2.761 | 10,3% | 1.368 | 726 | 86 | 11,8% | 5 |
| HSK4 | 2.152 | 8,0% | 1.087 | 633 | 72 | 11,4% | 4 |
| HSK5 | 1.188 | 4,4% | 607 | 329 | 48 | 14,6% | 6 |
| HSK6 | 433 | 1,6% | 214 | 119 | 22 | 18,5% | 5 |
| HSK7–9 | 128 | 0,5% | 47 | 21 | 1 | 4,8% | 0 |

**Nhận xét:**
- **Beginner + HSK1 chiếm 67% lượt phủ popup, nhưng chỉ có 1/22 người xác nhận thanh toán.** Với nhóm này, popup gần như chỉ là nhiễu, và còn chồng lấn với popup sale/Đấu trường (popup fatigue, xem [[2026-10-06-hsk-feature-effectiveness-t1-t9]]).
- **HSK3–6 là nhóm mua thật.** Nhóm này chiếm 24% lượt phủ, nhưng có 20/22 người xác nhận thanh toán. Tỷ lệ paywall → chọn gói (11–19%) cao gấp khoảng 2 lần nhóm HSK1.
- Pattern này không đổi so với đợt 1: Beginner + HSK1 chiếm 68% lượt phủ có level (8.792 user thiếu level), nhưng chỉ có 40/175 người xác nhận (trong số có level).

---

## 5. Paywall đợt 2: Đề dự đoán dẫn sang gói vĩnh viễn

### 5.1 Lựa chọn trên paywall (T9, user)

| Gói được bấm | User (T9) | Tới màn thanh toán trong 7 ngày (tính trên cả đợt 2) |
|---|---|---|
| miA (vĩnh viễn) | 192 | ~99% |
| Premium (vĩnh viễn) | 167 | 100% |
| Gói B (HSK + HSKK) | 79 | 100% |
| Gói A (HSK) | 42 | 100% |

Số user bấm gói vĩnh viễn gấp khoảng **3 lần** số user bấm đề lẻ. Khi đặt hai loại gói cạnh nhau, đa số chọn gói vĩnh viễn, nhất là khi gói này đã tặng kèm đề dự đoán. Điều này khớp với nhận định trong W37: Đề dự đoán là *"conversion trigger"*, không phải sản phẩm bán lẻ.

### 5.2 Đơn gói thường có đi qua Đề dự đoán không

Ghép 247 đơn gói thường (không tính đề lẻ, quà tặng, sandbox) tạo trong **28/08–13/09** với event Đề dự đoán của cùng `userId` trong 7 ngày trước khi mua:

| Gói | Đơn | Có tương tác Đề dự đoán* | Thấy paywall Đề dự đoán | **Bấm miA/Premium trên paywall Đề dự đoán** | … trong vòng 1h trước khi mua |
|---|---|---|---|---|---|
| Vĩnh viễn | 177 | 104 (59%) | 38 | **16** | 8 |
| 3 tháng | 49 | 28 | 11 | **3** | 2 |
| 12 tháng | 14 | 2 | 0 | 0 | 0 |
| Khác | 7 | 4 | 2 | 0 | 0 |
| **Tổng** | **247** | **138 (56%)** | **51 (21%)** | **19 (7,7%)** | **10** |

\* Bấm popup, xem danh sách đề hoặc thấy paywall.

- Có **19 đơn** đi thẳng từ nút gói miA/Premium trên paywall Đề dự đoán. Theo giá TB T9 (vĩnh viễn 728.663đ, 3 tháng 403.244đ), giá trị khoảng **12,9M**, gấp khoảng 8 lần doanh thu đề lẻ T9.
- ⚠️ Đây là **mức trần**: các user này có thể vẫn mua dù không có Đề dự đoán. Số thật có thể cao hơn một chút, vì `userId` thiếu trên ~15–20% event forecast.
- 56% người mua gói thường có chạm vào Đề dự đoán. Con số này chủ yếu phản ánh độ phủ rộng của popup (62% user active), không chứng minh tác động.

---

## 6. Mức sử dụng của người sở hữu đề

| | Đợt 1 (07–23/08) | T9 (01–13/09) |
|---|---|---|
| User mở đề đã mở khóa (`item_click status=unlocked`) | 169 | 73 |
| User vào chi tiết / bấm bắt đầu | 154 | 64 |
| User xem kết quả (`forecast_result_scr_view`) | 84 | 23 |
| User bật/tắt AI chấm | 43 | 6 |

- Trong 23 người mua đề lẻ T9 (khớp `userId`), có 20 người mở đề, 19 người bắt đầu làm và **13 người xem kết quả**.
- Số người sở hữu đề thực tế lớn hơn nhiều so với số người dùng: ngoài người mua đề lẻ còn có toàn bộ người mua gói vĩnh viễn trong đợt (được tặng). Có thể người được tặng không biết mình có đề, hoặc không có nhu cầu.
- `forecast_result_scr_view` trong T9 đều có `ai_graded=0` → chưa thấy dấu hiệu dùng lượt AI chấm viết được tặng.

---

## 7. Tác động của v2.3.45 và việc tắt tính năng ngày 14/09

**v2.3.45 bỏ 2/3 điểm vào.** `home_tab_forecast_click` và `home_forecast_click` = 0 trên v2.3.45+, chỉ còn popup. So cùng ngày 12–13/09:

| | v2.3.44 trở xuống | v2.3.45+ |
|---|---|---|
| User vào Home | 2.718 | 5.851 |
| Vào danh sách đề | 475 (**17,5%**) | 460 (**7,9%**) |
| Thấy paywall | 134 (4,9%) | 206 (3,5%) |

- Khi chỉ còn popup, tỷ lệ vào danh sách đề giảm hơn một nửa. Do đó, nếu mở lại cho kỳ T12 trên v2.3.45+, cần thêm điểm vào trong tab Thi thử.
- **Sau khi tắt ngày 14/09**, luồng Đề dự đoán mất gần hết: lượt chạm Premium giảm từ 32,4 xuống 1,2 / 1.000 user-day. Luồng này chiếm khoảng 40% phần sụt ở màn thanh toán cuối T9 ([[2026-09-28-hsk-premium-entry-flow-by-feature-level]]). Kết quả này nhất quán với mục 5: giá trị thật của Đề dự đoán là đưa user tới màn thanh toán gói vĩnh viễn.

---

## 8. Đối chiếu chiến lược và kế hoạch T10

- **Chiến lược HSK 2026** ([[migii-hsk-strategy-2026]]): Q4 là *Monetization Scale* (CR 3% → 6–8%, ARPU +40%). Sứ mệnh là chuyển từ "ngân hàng đề thi dùng trước kỳ thi" sang "người bạn đồng hành hàng ngày".
  - Đề dự đoán phù hợp với Q4 nếu dùng để **kéo user lên gói vĩnh viễn** (tăng ARPU).
  - Bán lẻ ~100K thì ngược lại: pha loãng ARPPU (T8 ARPPU giảm do SKU này, theo [[2026-09-21-hsk-q4-planning-data-brief]]) và không giúp giữ chân (D1/D7 của user dùng Đề dự đoán ngày đầu bằng đúng mức nền: 20,3% / 4,7%).
- ⚠️ **Xung đột giữa hai tài liệu cần chốt trước kỳ thi T12:**
  - [[2026-09-marketing-migii-hsk]] (mục T10, hành động 4): *"Đề dự đoán kỳ thi T12 mở bán lẻ trên cả 3 nền tảng… Prediction ≥50 đơn/tháng"*.
  - [[2026-10-06-hsk-feature-effectiveness-t1-t9]] (đề xuất 7): *"không bán lẻ nữa, dùng làm quà kèm gói Premium/Lifetime"*.
  - Dữ liệu T9 nghiêng về hướng thứ hai. Muốn đạt ≥50 đơn/tháng thì phải lặp lại tốc độ của đợt ra mắt (5,5 đơn/ngày, 64% người mua mới). Đợt 2 chỉ đạt 1,5 đơn/ngày và gần như toàn khách cũ, trong khi giá trị qua gói vĩnh viễn (~12,9M, mức trần) lớn hơn doanh thu đề lẻ khoảng 8 lần.

---

## 9. Đề xuất

| # | Đề xuất | Lý do (số liệu) | Owner | Ưu tiên |
|---|---|---|---|---|
| 1 | **Chốt mô hình cho kỳ T12:** Đề dự đoán là quà kèm gói vĩnh viễn/3 tháng. Đề lẻ chỉ để làm mốc giá (anchor), không đặt KPI theo số đơn lẻ | Đề lẻ T9 1,55M (12,9% KPI); 91% người mua là khách cũ; số user bấm gói vĩnh viễn gấp 3 lần đề lẻ | BO + PO + MKT | P0 |
| 2 | **Đổi KPI:** số đơn gói vĩnh viễn/3 tháng có `source=forecast` (mục tiêu tham chiếu ≥19 đơn/đợt 17 ngày) và tỷ lệ paywall → thanh toán của nhóm HSK3–6 | Hiện chỉ đo được qua ghép `userId` (mục 5.2) | PO + Data | P0 |
| 3 | **Chỉ hiện popup/điểm vào cho HSK3–6 và HSKK** (theo level onboarding). Beginner–HSK2 thấy nội dung khác hoặc không thấy | 67% lượt phủ ở Beginner + HSK1 nhưng chỉ 1/22 xác nhận thanh toán; giảm popup fatigue | PO | P1 |
| 4 | **Thêm điểm vào trong tab Thi thử của v2.3.45+** nếu mở lại cho kỳ T12 | Chỉ còn popup thì tỷ lệ vào danh sách giảm từ 17,5% xuống 7,9% | PO + Dev | P1 |
| 5 | **Nhắc người sở hữu dùng đề** (noti/banner "Bạn có đề dự đoán chưa làm", nhắc dùng lượt AI chấm) trước ngày thi 7–10 ngày | T9 chỉ 64 user bắt đầu làm, 23 user xem kết quả; chưa thấy lượt AI chấm nào | PO + MKT | P2 |
| 6 | **Bổ sung tracking:** `source` cho `premium_scr_view`/`premium_payment_scr_view` khi đi từ paywall forecast; `userId` trên mọi event forecast; event mua cho đơn chuyển khoản | Không gán được đơn theo nguồn, phải ghép thủ công; chuyển khoản chiếm phần lớn lượt xác nhận | Tech | P1 |
| 7 | **Không chạy lại Meta cho Đề dự đoán** | W39: Me/Re cao, không hiệu quả; tệp RET quá nhỏ | Digital | — |
| 8 | Làm rõ vì sao Android có 0 đơn Prediction trong T9 (Power BI) | T8 Android có 36 đơn; có thể do hạn chế "chỉ tài khoản vĩnh viễn" đến 04/09 | Product | P2 |

---

## 10. Giới hạn dữ liệu

1. **Số đơn lệch giữa hai nguồn:** Power BI 16 đơn, purchase-history 23 đơn. Doanh thu lấy theo Power BI; chân dung người mua lấy theo purchase-history.
2. **`platform` trong purchase-history HSK** là nền tảng giao dịch gần nhất của user, không phải của từng đơn.
3. **Không có event mua đáng tin trên BQ:** `purchase_completed` = 0 trên iOS, chuyển khoản không bắn `in_app_purchase` ([[hsk-bq-purchase-tracking-gotchas]]). Vì vậy dùng `forecast_payment_confirm_click` + đơn từ purchase-history.
4. **Mục 5.2 là tương quan / mức trần**, không phải tác động nhân quả. Việc ghép theo `userId` bỏ sót ~15–20% event không có `userId`.
5. **Hai kỳ khác độ dài và bối cảnh:** đợt 1 là đợt ra mắt (hiệu ứng mới lạ, không giới hạn đối tượng mua). T9 có hạn chế mua đến 04/09, có rollout v2.3.45 và có Thi online 12–18/09 chồng lấn.
6. `forecast_start_click` / `forecast_detail_scr_view` có thể không phủ hết đường vào đề (tương tự lỗi `trial_exam_full_start_click` trong [[2026-08-26-hsk-de-du-doan-evaluation]]), nên số user làm đề có thể bị đếm thiếu.
7. Level lấy từ param `level` trên event forecast. Đợt 1 có 8.792 user không có level.

---

## Phụ lục: Phương pháp

- **Phạm vi BQ:** `platform IN ('ANDROID','IOS')`, `_TABLE_SUFFIX` 20260807–20260823 (đợt 1), 20260828–20260913 (đợt 2), 20260901–20260913 (T9). User active = có `user_engagement` / `screen_view` / `home_scr_view`.
- **Phễu:** `forecast_popup_scr_view` → `forecast_popup_click` → `forecast_list_scr_view` → `forecast_item_click` (param `status`) → `forecast_paywall_scr_view` → `forecast_package_click` (param `package` ∈ a/b/mia/premium) → `forecast_payment_scr_view` → `forecast_payment_confirm_click` (param `payment_method`).
- **Đơn hàng:** unpivot `goi_mua_i / order_id_i / thoi_gian_tao_i` (GMT+7), dedupe `order_id`, bỏ `migii_hsk_mia_custom` và `ios-sandbox`. Đề lẻ = `prediction_hsk` (Gói A), `prediction_hsk_hskk` (Gói B). "Đã từng mua" = có đơn không phải đề lẻ trước thời điểm mua đề.
- **Ghép đơn ↔ event (mục 5.2):** đơn gói thường 28/08–13/09, ghép `user_id` với param `userId` của event `forecast_*` trong [t − 7 ngày, t].
- **So version (mục 7):** `app_info.version` ≥ '2.3.45' và < '2.3.45', cùng ngày 12–13/09.

## Tài liệu liên quan

- [[2026-08-26-hsk-de-du-doan-evaluation]] — Đánh giá đợt 1 (T8)
- [[2026-07-01-de-du-doan-hsk-PRD-draft]] — PRD Đề dự đoán HSK
- [[2026-09-marketing-migii-hsk]] — Báo cáo marketing HSK T9 (Power BI, kế hoạch T10)
- [[2026-10-06-hsk-feature-effectiveness-t1-t9]] — Hiệu quả tính năng T1–T9
- [[2026-09-28-hsk-premium-entry-flow-by-feature-level]] — Luồng vào Premium theo tính năng
- [[2026-09-28-hsk-cr-drop-v2345-root-cause]] — Nguyên nhân CR giảm v2.3.45
- [[migii-hsk-strategy-2026]] — Chiến lược HSK 2026
