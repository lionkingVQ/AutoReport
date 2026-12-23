# Đánh giá Đề dự đoán Migii HSK — đợt 3 (kỳ thi 17/10/2026)

**Ngày:** 2026-10-14, **cập nhật 2026-10-19** (chạy lại dữ liệu tới hết ngày thi 17/10)
**Đối tượng đánh giá:** Đề dự đoán đợt 3. Popup mở trên app từ 06/10, chạy đủ từ 08/10, tắt từ 18/10 (chỉ còn 4 user thấy popup). Trang web vẫn còn nhưng không còn ai làm đề.
**So sánh với:** Đợt 1 (kỳ thi 23/08) trên cùng mốc số ngày trước kỳ thi:
- **D-8 → D-4:** 15–19/08 và 09–13/10 (số chạy ngày 14/10)
- **D-3 → D-0:** 20–23/08 và 14–17/10 (số chạy ngày 19/10)
- Đợt 2 (T9) theo [[2026-09-de-du-doan]]

**Nguồn dữ liệu:**
- BigQuery `migii-hsk.analytics_283900292`: app iOS + Android (event `forecast_*`) và web (event `prediction_*`, `purchase`)
- Power BI theo [[2026-W41-migii-hsk]] (04–10/10)
- [[2026-10-marketing-migii-hsk]]: kế hoạch và KPI T10
- ⚠️ File `purchase-history` vẫn chỉ có dữ liệu tới 05/10, và chưa có báo cáo tuần W42, nên **số đơn đợt 3 vẫn là ước tính** (xem mục 2)

**Tác giả:** BO (thangnd)

> **Lưu ý:** BQ HSK chỉ giữ khoảng 60 ngày gần nhất. Ngày 14/10 bảng sớm nhất là 15/08; ngày 19/10 chỉ còn từ 20/08. Vì vậy cửa sổ D-8 → D-4 của đợt 1 không chạy lại được, báo cáo giữ số đã chạy ngày 14/10. Phần đầu đợt 1 lấy từ [[2026-09-de-du-doan]].

---

## 1. Tóm tắt điều hành

**Đợt 3 kết thúc với khoảng 17–34 đơn đề lẻ (~1,7–3,4M), chỉ đạt 21–43% mức Khả thi (80 đơn) của kế hoạch T10.** Nguyên nhân chính là thiếu lưu lượng: suốt đợt, số user vào danh sách đề chỉ bằng khoảng 1/5 đợt 1. Trong 4 ngày cuối, user tới paywall chuyển sang bấm gói vĩnh viễn thay vì mua đề lẻ, nên số đơn lẻ còn thấp hơn dự báo ngày 14/10.

| Chỉ số | Đợt 1 D-8→D-4 | Đợt 3 D-8→D-4 | Đợt 1 D-3→D-0 | **Đợt 3 D-3→D-0** |
|---|---|---|---|---|
| User active (app) | 18.382 | 15.775 | 16.040 | 13.893 |
| Thấy popup | 13.025 (71%) | 10.359 (66%) | 10.985 (68%) | 7.989 (58%) |
| Vào từ điểm vào khác (tab, card Home) | 2.969 | 14 | 2.457 | **11** |
| Vào danh sách đề | 6.795 (37,0%) | 1.192 (7,6%) | 5.576 (34,8%) | **1.167 (8,4%)** |
| Thấy paywall | 2.263 | 619 | 2.093 | **591** |
| Paywall → bấm chọn gói | 11,9% | 10,8% | 11,7% | 9,6% |
| … user bấm gói đề lẻ A / B | 123 / 176 | 10 / 32 | 122 / 152 | **7 / 14** |
| … user bấm gói vĩnh viễn miA / Premium | — | 29 / 14 | — | **23 / 26** |
| Paywall → xác nhận mua đề lẻ | 3,2% (73) | 2,9% (18) | 3,7% (78) | **1,0% (6)** |
| User bắt đầu làm đề / xem kết quả | 62 / 32 | 29 / 16 | 80 / 39 | 40 / 18 |

**Năm điểm chính:**

1. **Thiếu lưu lượng suốt cả đợt.** Ở cả hai cửa sổ, user vào danh sách đề chỉ bằng 18–21% đợt 1 và user tới paywall chỉ bằng 27–28%. Lỗi v2.3.51 đã hết từ 12/10 nhưng lưu lượng không hồi phục, nên nguyên nhân chính là **chỉ có một điểm vào (popup)**, trong khi đợt 1 còn có ~2.500–3.000 user vào từ tab và card Home.
2. **Lỗi v2.3.51 làm iOS mất 3 ngày D-9 → D-7.** Popup vẫn hiện nhưng bấm vào chỉ quay về Home. Cả đợt có 6.164/18.012 user thấy popup (34%) đang dùng bản này.
3. **Popup thua popup Đấu trường.** Trên v2.3.52, chỉ 20% lượt bấm popup dẫn tới danh sách đề trong 14–17/10 (08–13/10: 15–32%). 25–30% lượt bấm có event tiếp theo là Đấu trường (12–18/10), và 7–9% bị yêu cầu đăng nhập.
4. **4 ngày cuối user chuyển sang gói vĩnh viễn.** User tới paywall bấm gói miA/Premium nhiều gấp đôi đề lẻ (49 so với 21). Kết quả là tỷ lệ xác nhận mua đề lẻ giảm từ ~3% xuống 1,0%. Cả đợt có 80 user bấm gói vĩnh viễn trên paywall Đề dự đoán, và 5–10 user trong số đó có tín hiệu mua gói sau đó (mức sàn). Hướng này đúng với đề xuất ở T9, nhưng chưa rõ đây là do paywall được chỉnh từ 14/10 hay do hành vi gần ngày thi. Cần PO xác nhận.
5. **Các đề xuất từ T9 gần như chưa được áp dụng.** Popup vẫn hiện cho mọi level (Beginner + HSK1 chiếm 65% lượt phủ), chưa có điểm vào trong tab Thi thử, và `premium_scr_view` chưa có `source` cho luồng forecast. Ads Meta cho Đề dự đoán vẫn chạy (W41: CPI ~5.000đ, CTR ~0,5%).

**Đề xuất chính cho kỳ HSK 3.0 tháng 12:** không đặt KPI theo số đơn đề lẻ. Đặt KPI theo số đơn gói vĩnh viễn đi qua Đề dự đoán, đồng thời làm đủ 3 việc nền: điểm vào cố định ở tab Thi thử, chỉ bật popup cho bản app có màn đề, và không chạy chồng với popup sự kiện khác. Xem mục 7.

---

## 2. Kết quả kinh doanh (ước tính)

| Nguồn | Kỳ | Đơn / user | Ghi chú |
|---|---|---|---|
| Power BI ([[2026-W41-migii-hsk]]) | 04–10/10 | **7 đơn** (Android 5, iOS 0, còn lại web) | W41 ghi chú: *"ARPU giảm do có 5 đơn đề dự đoán"* |
| BQ web (`purchase` `prediction_*`) | 06–17/10 | **9 user** | Theo ngày: 06/10 (1), 09/10 (2), 10/10 (1), 11/10 (1), 13/10 (2), 14/10 (1), 16/10 (1) |
| BQ app: xác nhận thanh toán (`forecast_payment_confirm_click`) | 06–17/10 | **25 user** (chuyển khoản 16, IAP 10) | **Mức trần** của đơn app, vì xác nhận chưa chắc đã trả tiền |
| BQ app: có tín hiệu mua sau khi bấm gói A/B* | 06–19/10 | **8 user** (A 2, B 6) | **Mức sàn**, vì không bắt được đơn chuyển khoản |

\* `in_app_purchase` ∪ `purchase_completed` ∪ `survey_after_purchase_*` sau lần bấm gói.

- **Ước tính cả đợt: ~17–34 đơn đề lẻ, ~1,7–3,4M** (mức sàn = 8 app + 9 web; mức trần = 25 app + 9 web). Gần như toàn bộ là gói B (HSK + HSKK).
- **So với kế hoạch T10** ([[2026-10-marketing-migii-hsk]]): Khả thi 80 đơn, Mục tiêu 120 đơn, hạng mục D kỳ vọng +10,7M. Đợt 3 đạt **21–43% số đơn Khả thi** và **~16–32% doanh thu kỳ vọng** của hạng mục D.
- **So với dự báo ngày 14/10 (30–50 đơn):** thấp hơn, vì 4 ngày cuối chỉ có 6 user xác nhận trên app (dự báo 20–25) và 2 đơn web (dự báo 4–6). Lưu lượng tới paywall không giảm (~150–180 user/ngày); phần chênh đến từ việc user chọn gói vĩnh viễn thay vì đề lẻ (mục 5).
- **Chưa xác định được người mua là khách mới hay khách cũ**, vì cần purchase-history sau 05/10. Ở T9, 91% người mua là khách cũ.

---

## 3. Phễu đợt 3 và nguyên nhân thiếu lưu lượng

### 3.1 Phễu theo ngày (user, app)

| Ngày | D-x | Active | Thấy popup | Bấm popup | Danh sách | Paywall | Chọn gói | … gói vĩnh viễn | Xác nhận đề lẻ |
|---|---|---|---|---|---|---|---|---|---|
| 06/10 | D-11 | 6.091 | 364 | 94 | 10 | 1 | 0 | 0 | 0 |
| 07/10 | D-10 | 6.390 | 412 | 112 | 10 | 4 | 1 | 1 | 0 |
| 08/10 | D-9 | 6.734 | 2.777 | 853 | 161 | 87 | 9 | 5 | 1 |
| 09/10 | D-8 | 6.029 | 3.200 | 916 | 170 | 75 | 10 | 4 | 3 |
| 10/10 | D-7 | 6.005 | 3.254 | 893 | 180 | 100 | 7 | 5 | 2 |
| 11/10 | D-6 | 6.133 | 2.349 | 765 | 331 | 163 | 16 | 11 | 1 |
| 12/10 | D-5 | 6.110 | 2.072 | 710 | 298 | 150 | 14 | 8 | 4 |
| 13/10 | D-4 | 6.285 | 3.119 | 1.049 | 315 | 166 | 22 | 9 | 8 |
| 14/10 | D-3 | 6.738 | 2.570 | 785 | 333 | 160 | 21 | **17** | 1 |
| 15/10 | D-2 | 6.772 | 2.531 | 831 | 362 | 177 | 16 | 10 | 1 |
| 16/10 | D-1 | 6.261 | 3.154 | 940 | 376 | 168 | 14 | 8 | 3 |
| 17/10 | D-0 | 6.348 | 2.053 | 661 | 254 | 121 | 8 | 6 | 1 |
| 18/10 | | | 4 | 0 | 7 | 0 | 0 | 0 | 0 |
| *Đợt 1, 20–23/08 (D-3→D-0), TB/ngày* | | | *3.409* | *1.055* | *1.534* | *545* | *62* | *—* | *20* |

- Từ 11/10, khi iOS lên v2.3.52, số user vào danh sách đề tăng gấp đôi lên ~300–380/ngày, nhưng sau đó **đi ngang tới ngày thi**. Đợt 1 giữ ~1.500/ngày.
- Từ 14/10, số user bấm gói vĩnh viễn vượt số user bấm đề lẻ, và số xác nhận mua đề lẻ giảm xuống 1–3/ngày.
- *Số 11–13/10 chênh nhẹ so với bản 14/10, do BQ ghi nhận thêm event đến trễ.*

### 3.2 Lỗi v2.3.51: popup hiện nhưng không mở được đề

| Ngày | iOS thấy popup | … trên v2.3.51 | iOS vào danh sách | Android thấy popup | … trên v2.3.51 | Android vào danh sách |
|---|---|---|---|---|---|---|
| 08/10 | 1.755 | 1.690 (96%) | 17 | 1.022 | 286 | 144 |
| 09/10 | 2.201 | 2.117 (96%) | 16 | 999 | 171 | 154 |
| 10/10 | 2.234 | 2.146 (96%) | 14 | 1.020 | 90 | 166 |
| 11/10 | 1.212 | 911 (75%) | 113 | 1.137 | 48 | 218 |
| 12/10 | 1.234 | 24 | 164 | 838 | 37 | 134 |
| 13/10 | 2.087 | 5 | 181 | 1.032 | 36 | 134 |
| 14–17/10 | 1.397–2.149/ngày | 0–1 | 157–242/ngày | | 13–27/ngày | |

- Trên v2.3.51, **không user nào** vào được danh sách đề (0/6.164 user thấy popup trong cả đợt). Sau khi bấm popup, event tiếp theo là các thao tác ở Home (trung vị ~5 giây). Nhiều khả năng màn đề chỉ có từ v2.3.52.
- **iOS mất trọn 3 ngày D-9 → D-7** (~6.000 user thấy popup nhưng không vào được). Điều này khớp với việc Power BI ghi nhận **0 đơn iOS** trong 04–10/10.

### 3.3 Trên v2.3.52, popup dẫn vào đề kém và thua popup Đấu trường

Lượt bấm popup trên v2.3.52+, phân theo event tiếp theo:

| Kỳ | Nền tảng | Lượt bấm | → Danh sách đề | → Đấu trường (`arena_*`) | → Đăng nhập |
|---|---|---|---|---|---|
| 08–13/10 | Android | 2.031 | 640 (32%) | 159 (8%) | 231 (11%) |
| 08–13/10 | iOS | 1.113 | 168 (15%) | 391 (35%) | 87 (8%) |
| 14–17/10 | Android | 1.222 | 243 (20%) | 309 (25%) | 112 (9%) |
| 14–17/10 | iOS | 1.918 | 375 (20%) | 582 (30%) | 142 (7%) |

- Ở đợt 1, **~99%** lượt bấm popup dẫn tới danh sách đề (5.607/5.650).
- Đấu trường HSK 3.0 chạy 12–18/10, trùng 4 ngày cuối của Đề dự đoán. Phần lượt bấm dẫn sang Đấu trường tăng lên 25–30%. Nhiều khả năng popup Đấu trường hiện liền sau, hoặc hai popup chồng nhau.
- ⚠️ Cần Tech kiểm tra: `forecast_popup_click` trên v2.3.52 có ghi cả nút đóng không, và thứ tự hiển thị giữa popup Đề dự đoán và popup Đấu trường.

---

## 4. Level: popup vẫn chưa nhắm đúng đối tượng

06–17/10, user app, level lấy theo popup:

| Level | Thấy popup | % lượt phủ | Danh sách | Paywall | Chọn gói | … gói vĩnh viễn | Xác nhận đề lẻ |
|---|---|---|---|---|---|---|---|
| Beginner | 3.195 | 17,7% | 371 | 135 | 4 | 4 | 0 |
| HSK1 | 8.484 | **47,1%** | 910 | 398 | 37 | **33** | 3 |
| HSK2 | 1.423 | 7,9% | 187 | 100 | 6 | 4 | 1 |
| HSK3 | 1.840 | 10,2% | 309 | 200 | 15 | 7 | 2 |
| HSK4 | 1.653 | 9,2% | 315 | 226 | 32 | 17 | **9** |
| HSK5 | 986 | 5,5% | 169 | 111 | 31 | 14 | **7** |
| HSK6 | 346 | 1,9% | 59 | 45 | 3 | 0 | 1 |
| HSK7–9 | 85 | 0,5% | 13 | 6 | 0 | 0 | 0 |
| **Tổng** | **18.012** | | **2.383** | **1.245** | **131** | **80** | **25** |

- **Beginner + HSK1 chiếm 65% lượt phủ, nhưng chỉ có 3/25 người xác nhận mua đề lẻ.** HSK3–6 chiếm 27% lượt phủ nhưng có 19/25 người xác nhận. Kết quả này lặp lại đúng pattern của T9.
- **HSK1 chiếm 33/80 (41%) user bấm gói vĩnh viễn trên paywall.** Với mô hình "mua gói tặng đề", nhóm này vẫn có giá trị, nhưng là khách của gói vĩnh viễn chứ không phải của đề lẻ.
- HSK4–5 có tỷ lệ paywall → chọn gói cao nhất (14% và 28%), so với HSK1 là 9%.

---

## 5. Paywall: dẫn sang gói vĩnh viễn

| Gói bấm trên paywall (06–17/10) | User | Tới màn Premium | Xác nhận mua đề lẻ | Có tín hiệu mua trên app* |
|---|---|---|---|---|
| A (HSK) | 18 | 13 | 7 | 2 |
| B (HSK + HSKK) | 48 | 32 | 23 | 6 |
| miA (vĩnh viễn) | 52 | 52 | 2 | 5 |
| Premium (vĩnh viễn) | 46 | 45 | 2 | 5 |

\* `in_app_purchase` ∪ `purchase_completed` ∪ `survey_after_purchase_*` sau lần bấm, tới 19/10. Không bắt được đơn chuyển khoản, nên đây là **mức sàn**.

- **80 user bấm gói vĩnh viễn**, nhiều hơn số user bấm đề lẻ (50–66). Có **5–10 user** có tín hiệu mua sau đó (miA 5, Premium 5, có thể trùng), tương đương ~4–7M nếu tính theo giá TB gói vĩnh viễn T9 (~730K). Đây là mức sàn của giá trị gián tiếp, đã ngang hoặc lớn hơn doanh thu đề lẻ của đợt (1,7–3,4M).
- ⚠️ Đây là **tương quan**: các user này có thể vẫn mua gói dù không có Đề dự đoán.
- **Bước ngoặt từ 14/10:** số user bấm gói vĩnh viễn/ngày tăng từ ~7 (08–13/10) lên 17 ở ngày 14/10, trong khi đề lẻ giảm. Cần PO/MKT xác nhận ngày 14/10 có đổi thứ tự gói, giá hay thông điệp "tặng đề" trên paywall không. Nếu có, đây là thử nghiệm đáng giữ cho kỳ T12.
- Tính theo ngày, lượt bấm gói vĩnh viễn vẫn thấp hơn T9 nhiều: ~8 user/ngày (80 user trong ~10 ngày chạy đủ), so với ~28 user/ngày ở T9. Nguyên nhân giống mục 3: ít user tới paywall hơn.
- `premium_scr_view` / `premium_payment_scr_view` vẫn **không có `source` cho luồng forecast**, nên vẫn phải ghép thủ công.

---

## 6. Web

| Chỉ số web (06–17/10) | Giá trị |
|---|---|
| User xem trang Đề dự đoán | 733 (35–122 user/ngày, cao nhất 14/10) |
| User bắt đầu làm đề (`prediction_start_click`) | **254** |
| Bấm mua / bấm "yêu cầu Premium" | 20 / 53 |
| User mua đề (`purchase` `prediction_*`) | **9** |

- Web có điểm vào cố định ở header trang Thi thử (01–14/10: 385/474 user bấm header, ~81%, vào từ trang Thi thử), nên lượng user vào trang ổn định và tăng dần tới ngày thi.
- **254 user web bắt đầu làm đề, gấp khoảng 4 lần app (65).** Có thể web cho xem thử hoặc cho user Premium làm đề. Cần PO xác nhận quyền truy cập trên web.
- Số đơn web (9) xấp xỉ mức sàn đơn app (8), dù web có ít user hơn app nhiều lần.

---

## 7. Đề xuất cho kỳ HSK 3.0 tháng 12

| # | Hành động | Lý do (số liệu đợt 3) | Owner | Ưu tiên |
|---|---|---|---|---|
| 1 | **Chốt mô hình và KPI:** Đề dự đoán là quà kèm gói vĩnh viễn; đề lẻ chỉ làm mốc giá. KPI = số đơn gói vĩnh viễn đi qua paywall Đề dự đoán | Đề lẻ đạt 21–43% Khả thi; 80 user bấm gói vĩnh viễn, 5–10 có tín hiệu mua (mức sàn ~4–7M, ngang hoặc hơn doanh thu đề lẻ) | BO + PO + MKT | P0 |
| 2 | **Thêm điểm vào cố định trong tab Thi thử của app** (như header Thi thử trên web) | Đợt 1 có ~2.500–3.000 user vào từ tab/card trong 4–5 ngày; đợt 3 gần như 0. Lưu lượng không hồi phục kể cả khi đã hết lỗi version | PO + Dev | P0 |
| 3 | **Chỉ bật popup cho bản app có màn đề** (gate theo `app_version`), QA D-1 có ảnh chụp trên cả iOS và Android | iOS mất 3 ngày D-9 → D-7 vì v2.3.51; 34% user thấy popup không vào được đề | PO + QA | P0 |
| 4 | **Không chạy chồng popup sự kiện** trong 7 ngày trước kỳ thi; nếu buộc phải chạy, Đề dự đoán được ưu tiên hiển thị với HSK3–6 | 25–30% lượt bấm popup dẫn sang Đấu trường trong 14–17/10 | PO + MKT | P1 |
| 5 | **Tách thông điệp theo level:** HSK3–6/HSKK thấy đề lẻ + gói tặng đề; Beginner–HSK2 chỉ thấy "Gói vĩnh viễn tặng đề dự đoán" | Beginner + HSK1: 65% lượt phủ, 3/25 người mua đề lẻ, nhưng 37/80 user bấm gói vĩnh viễn | PO | P1 |
| 6 | **Xác nhận thay đổi paywall ngày 14/10** và giữ lại nếu đó là thay đổi chủ động | Gói vĩnh viễn vượt đề lẻ từ 14/10 | PO + MKT | P1 |
| 7 | **Đối soát đơn đợt 3** (Power BI W42 + purchase-history mới): số đơn, khách mới/cũ, đơn gói vĩnh viễn có tặng đề | Hiện chỉ ước tính được 17–34 đơn | Data/BO | P1 |
| 8 | **Cập nhật kế hoạch T10 tại GATE 20/10:** hạng mục D từ +10,7M xuống ~2–3M (đề lẻ), ghi riêng phần gói vĩnh viễn đi qua forecast | Đợt 3 đã kết thúc ở mức ~16–32% kỳ vọng | MKT + BO | P1 |
| 9 | **Tracking:** thêm `source=forecast` cho `premium_scr_view` / `premium_payment_scr_view`; thêm event mua cho đơn chuyển khoản | Lặp lại đề xuất #6 của T9, vẫn chưa làm | Tech | P1 |
| 10 | **Không chạy Meta cho Đề dự đoán** | W41: CPI ~5.000đ, CTR ~0,5%; T9 đã đánh giá không hiệu quả | Digital | — |

---

## 8. Đối chiếu chiến lược

- **[[migii-hsk-strategy-2026]]:** Q4 là *Monetization Scale* (CR 3% → 6–8%, ARPU +40%). Đề dự đoán phù hợp khi dùng để kéo user lên gói vĩnh viễn. Bán lẻ ~100K làm giảm ARPPU: W41 đã ghi *"ARPU giảm do có 5 đơn đề dự đoán"*. Dữ liệu 4 ngày cuối đợt 3 (user tự chọn gói vĩnh viễn nhiều gấp đôi đề lẻ) ủng hộ hướng này.
- ⚠️ **Xung đột vẫn chưa được chốt:** [[2026-10-marketing-migii-hsk]] vẫn đặt KPI theo số đơn lẻ (80–120 đơn), trong khi [[2026-09-de-du-doan]] và báo cáo này đề xuất đo bằng đơn gói vĩnh viễn. Kế hoạch T10 đã áp dụng một phần ("bán theo hai tệp"), nhưng phần trong app (level targeting, điểm vào, source tracking) chưa có. Vì vậy cả hai hướng đều chưa đo được.
- **Cần chốt trước kỳ HSK 3.0 tháng 12** (kỳ thi HSK 3.0 đầu tiên, theo [[2026-10-marketing-migii-hsk]] mục 2.1): mô hình bán, KPI, và checklist điểm vào + QA version + lịch popup (đề xuất #1–#4).

---

## 9. Giới hạn dữ liệu

1. **Chưa có số đơn chính thức của đợt 3.** purchase-history chỉ tới 05/10; Power BI chỉ có 04–10/10 qua báo cáo tuần. Số đơn ở mục 2 là ước tính.
2. **BQ không bắt được đơn chuyển khoản và phần lớn đơn IAP Android.** Số user xác nhận thanh toán là mức trần của đơn app; tín hiệu mua ở mục 2 và mục 5 là mức sàn.
3. **Đợt 1 chỉ so được từ 15/08** (bản 14/10) và từ 20/08 (bản 19/10), vì BQ HSK xoá dần các bảng cũ. Hai cửa sổ D-8 → D-4 và D-3 → D-0 được chạy ở hai thời điểm, nên định nghĩa active giữ nguyên nhưng không cộng gộp được.
4. **Bối cảnh khác nhau:** đợt 3 chồng với Đấu trường HSK 3.0 (12–18/10) và flashsale 10/10. Đợt 1 là đợt ra mắt, có hiệu ứng mới lạ và 3 điểm vào.
5. Level lấy từ param `level` trên event forecast. User đổi level trong kỳ được gán theo giá trị đầu tiên.
6. Nguyên nhân lỗi v2.3.51 và tương tác với popup Đấu trường suy ra từ chuỗi event, chưa được Tech xác nhận trong code.
7. Mục 5 (gói vĩnh viễn) là tương quan, không phải tác động nhân quả.

---

## Phụ lục: Phương pháp

- **Phạm vi BQ:** app `platform IN ('ANDROID','IOS')`; web `platform='WEB'`. Active ở bảng tóm tắt = có `user_engagement` hoặc `home_scr_view`; active ở bảng theo ngày có thêm `screen_view`.
- **Phễu app:** `forecast_popup_scr_view` → `forecast_popup_click` → `forecast_list_scr_view` → `forecast_item_click` → `forecast_paywall_scr_view` → `forecast_package_click` (`package` ∈ a/b/mia/premium) → `forecast_payment_scr_view` → `forecast_payment_confirm_click` (`payment_method`). Điểm vào khác: `home_tab_forecast_click`, `home_forecast_click`.
- **So cùng mốc:** kỳ thi 23/08 (đợt 1) và 17/10 (đợt 3). D-8 → D-4 = 15–19/08 và 09–13/10; D-3 → D-0 = 20–23/08 và 14–17/10.
- **Event tiếp theo sau bấm popup (mục 3.2–3.3):** `LEAD(event_name)` theo `user_pseudo_id`, bỏ `user_engagement`, `screen_view`, `session_start`, `notification_receive`.
- **Tín hiệu mua (mục 2, 5):** event mua đầu tiên sau lần bấm gói đầu tiên của user, trong 06–19/10.
- **Web:** `prediction_scr_view`, `header_prediction_click` (`source`), `prediction_start_click`, `prediction_buy_click`, `prediction_require_premium_click`, `purchase` (`product_id` LIKE `prediction%`).

## Tài liệu liên quan

- [[2026-09-de-du-doan]] — Báo cáo Đề dự đoán T9 (đợt 2)
- [[2026-08-26-hsk-de-du-doan-evaluation]] — Đánh giá đợt 1
- [[2026-07-01-de-du-doan-hsk-PRD-draft]] — PRD Đề dự đoán HSK
- [[2026-10-marketing-migii-hsk]] — Kế hoạch marketing HSK T10
- [[2026-W41-migii-hsk]] — Báo cáo tuần W41
- [[2026-10-14-topik-de-du-doan-evaluation]] — Đánh giá Đề dự đoán TOPIK kỳ 108
- [[migii-hsk-strategy-2026]] — Chiến lược HSK 2026
