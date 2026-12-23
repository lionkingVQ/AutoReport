# Hanzii — Hiệu quả từng kênh quảng cáo theo CR, CAC và LTV, 05/2026 – 16/12/2026

> **Ngày phân tích:** 21/12/2026 · **Phạm vi:** Hanzii, 3 thị trường có chi quảng cáo đáng kể: VN, TH, ID (chiếm 2.738 / 2.906 triệu đ chi quảng cáo cài đặt từ 01/05). JP, KR, TW, US chỉ chạy Apple Search Ads với ngân sách nhỏ, không đưa vào.
> **Nguồn:** số liệu quảng cáo theo ngày của Apple Search Ads, Meta, TikTok, Google Ads (UAC), kéo lại ngày 21/12; Power BI BusMetrics theo ngày × thị trường × nền tảng (`Re`, `IAP`, `Transfer`, `Số đơn`, `User tổng`, `User Ads`, `ME tổng`).
> **Kỳ:** 01/05 – 16/12/2026. Tháng 12 chỉ có 01–16/12 vì Power BI chưa đủ số sau ngày 16. ID dừng toàn bộ quảng cáo từ 11/11.

---

## 0. Chốt

- **Chưa đo được LTV riêng từng kênh.** Hanzii chưa có công cụ gắn doanh thu với kênh mang user về: chưa nối Singular, và GA4 chưa khai cho Hanzii nên không dùng. Power BI chỉ tách doanh thu theo thị trường × nền tảng. `User Ads` trong Power BI cũng chính là số lượt cài các nền tảng quảng cáo tự báo: tổng số cài các kênh báo về bằng 0,99–1,15 lần `User Ads` mỗi tháng. Vì vậy báo cáo dùng **LTV proxy** (`CR` trả phí × `ARPPU`) của từng thị trường × nền tảng, áp chung cho mọi kênh cùng nền tảng. Trong cùng một nền tảng, kênh nào CPI thấp hơn thì CAC ước tính thấp hơn và LTV/CPI cao hơn.
- **VN: mọi kênh đều hoàn vốn theo ước tính** (LTV proxy / CPI từ 1,8 đến 3,5). Rẻ nhất trên Android là Google UAC (CPI 1.212 đ). Trên iOS, TikTok (4.270 đ) và Google UAC (4.879 đ) rẻ hơn Apple Search Ads (6.534 đ). Apple Search Ads vẫn chiếm 59% chi VN (1.098 / 1.872 triệu đ).
- **TH: 3 nhóm không hoàn vốn theo ước tính**, chiếm 573 / 702 triệu đ chi TH. Meta iOS có CPI 11.325 đ và tỷ lệ 0,62; TikTok iOS 10.523 đ và 0,67; Apple Search Ads 7.362 đ và 0,95. CPI Apple Search Ads TH tăng từ 5.000 đ (05) lên 8.600–8.900 đ (11–12), tức +72%. Google UAC Android (1.379 đ, tỷ lệ 2,32) là kênh duy nhất ở TH có dư địa rõ.
- **ID: không kênh nào hoàn vốn** (tỷ lệ 0,48–0,74). Ở ID Android chỉ 0,39% user mua gói và `ARPPU` khoảng 200.000 đ. Với cả thị trường, doanh thu chỉ bằng 0,37–0,43 lần chi marketing trong 08–10/2026. Quảng cáo ID đã dừng từ 11/11.
- **CR (cài/click) không so được giữa các kênh**, vì mỗi nền tảng đếm click và lượt cài khác nhau: Apple Search Ads VN 97%, Meta Android VN 123%. CR chỉ dùng để xem xu hướng trong cùng một kênh. Xu hướng đáng chú ý: CR Apple Search Ads TH giảm từ 115% (05) xuống 70% (12).
- **Giới hạn số liệu:**
  - Google Ads chỉ có tới 04/11, nên tháng 11–12 thiếu kênh này.
  - TikTok từ 17/11 ghi nhận thiếu khoảng 14% chi so với tổng tài khoản, nên CPI TikTok tháng 11–12 đang thấp hơn thực tế.
  - Lượt cài iOS do Meta và TikTok báo là số ước tính của chính nền tảng.

---

## 1. Executive Summary

| Vấn đề | Ưu tiên | Bằng chứng | Giải pháp | Chỉ số kỳ vọng |
|---|---|---|---|---|
| TH iOS: Meta và TikTok có CPI cao gấp ~1,5 lần Apple Search Ads, không hoàn vốn theo ước tính | Cao | 306 triệu đ từ 01/05; CPI 10.523–11.325 đ; LTV proxy iOS TH 6.998 đ/user | Giảm 50% ngân sách Meta iOS + TikTok iOS TH trong 4 tuần, chuyển phần dư sang Google UAC Android TH | `Số đơn` iOS TH giảm không quá 10% trong khi `ME tổng` TH giảm ≥ 20% |
| TH: CPI Apple Search Ads tăng 72% từ tháng 5 | Cao | 5.000 → 8.600–8.900 đ; CR 115% → 70% | Rà nhóm từ khoá và giá thầu Apple Search Ads TH, tách ngân sách từ khoá thương hiệu | CPI Apple Search Ads TH ≤ 7.000 đ |
| ID: không kênh nào hoàn vốn | Trung bình (đã dừng) | Doanh thu / chi 0,37–0,43 (08–10); `CR` trả phí Android 0,39% | Giữ dừng; nếu chạy lại chỉ thử Apple Search Ads iOS với trần CPI 5.800 đ | LTV proxy / CPI ≥ 1 |
| VN: kênh iOS rẻ nhất (TikTok, Google UAC) chỉ chiếm phần nhỏ chi iOS | Trung bình | TikTok iOS 4.270 đ, Google UAC iOS 4.879 đ so với Apple Search Ads 6.534 đ (59% chi VN) | Tăng dần TikTok iOS và Google UAC iOS VN, mỗi bước +20%, theo dõi CPI biên | CPI iOS VN bình quân giảm, `Số đơn` iOS VN không giảm |
| Chưa đo được LTV theo kênh | Cao | Không có nguồn gắn doanh thu với kênh (Singular chưa nối, GA4 chưa khai cho Hanzii) | Khai dataset GA4 của Hanzii (nguồn cài đặt + sự kiện mua) hoặc nối Singular | LTV thật theo kênh ở 7 và 30 ngày |

---

## 2. Cách tính

- **CR** = lượt cài / click do nền tảng quảng cáo báo.
- **CPI** = chi / lượt cài, cùng nguồn.
- **CAC (Power BI)** = `ME tổng` / `Số đơn` của thị trường × nền tảng. Đây là chi marketing cho mỗi đơn, tính trên mọi đơn, kể cả đơn của user tự nhiên và user cũ.
- **CAC ước tính theo kênh** = CPI / `CR` trả phí của thị trường × nền tảng. `CR` trả phí = `Số đơn` / `User tổng`.
- **LTV proxy** = `CR` trả phí × `ARPPU`, theo thị trường × nền tảng, cả kỳ 01/05–16/12. `ARPPU` = (`IAP` + `Transfer`) / `Số đơn`; không gồm `Admob`.
  - Đây là doanh thu gói bình quân trên mỗi user cài mới hoặc cài lại, không phải LTV theo cohort.
  - Số đơn gồm cả đơn của user đã cài từ trước, nên con số không tách được phần do quảng cáo mang về.
- **LTV proxy / CPI** ≥ 1 nghĩa là theo ước tính, mỗi lượt cài mua được mang về nhiều doanh thu hơn tiền mua lượt cài đó.
- **Doanh thu / chi marketing (Power BI)** = `Re` / `ME tổng`. Power BI gọi cột này là `LTV/CAC`, nhưng thực chất là doanh thu chia chi phí trong cùng kỳ.

### LTV proxy theo thị trường × nền tảng (01/05 – 16/12)

| Thị trường | Nền tảng | `CR` trả phí | `ARPPU` | LTV proxy / user |
|---|---|---|---|---|
| VN | iOS | 2,6% | 451.891 đ | 11.744 đ |
| VN | Android | 0,93% | 461.277 đ | 4.267 đ |
| TH | iOS | 2,2% | 317.811 đ | 6.998 đ |
| TH | Android | 1,03% | 311.352 đ | 3.200 đ |
| ID | iOS | 2,9% | 203.450 đ | 5.824 đ |
| ID | Android | 0,39% | 200.144 đ | 778 đ |

---

## 3. VN

Chi từ 01/05: **1.872 triệu đ**. Theo tháng: 233 (05) · 289 · 316 · 302 · 275 · 225 · 158 (11, thiếu Google Ads từ 05/11) · 74 triệu đ (01–16/12).

| Kênh | Nền tảng | Chi (tr) | Lượt cài | CTR | CR | CPI | CAC ước tính | LTV proxy / CPI |
|---|---|---|---|---|---|---|---|---|
| Apple Search Ads | iOS | 1.098 | 167.987 | 14,3% | 97% | 6.534 đ | 251.409 đ | 1,80 |
| Google UAC | Android | 201 | 165.728 | 3,1% | 54% | 1.212 đ | 130.996 đ | 3,52 |
| Google UAC | iOS | 142 | 29.019 | 0,7% | 43% | 4.879 đ | 187.733 đ | 2,41 |
| TikTok | Android | 122 | 71.674 | 1,7% | 37% | 1.708 đ | 184.600 đ | 2,50 |
| TikTok | iOS | 231 | 54.060 | 6,4% | 5% | 4.270 đ | 164.295 đ | 2,75 |
| Meta | Android | 23 | 12.256 | 0,6% | 123% | 1.836 đ | 198.527 đ | 2,32 |
| Meta | iOS | 57 | 8.473 | 1,6% | 16% | 6.672 đ | 256.731 đ | 1,76 |

**CPI theo tháng (nghìn đ):**

| Kênh | Nền tảng | 05 | 06 | 07 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|
| Apple Search Ads | iOS | 6,5 | 6,6 | 6,2 | 6,5 | 7,1 | 7,1 |
| Google UAC | Android | 1,3 | 1,1 | 1,1 | 1,3 | 1,3 | — |
| Google UAC | iOS | 4,9 | 4,2 | 4,6 | 5,3 | 9,3 | — |
| TikTok | Android | 1,6 | 1,3 | 1,7 | 2,1 | 1,4 | 1,7 |
| TikTok | iOS | 4,6 | 3,7 | 4,9 | 3,8 | 4,2 | 2,5 |
| Meta | iOS | 9,2 | 6,6 | 5,4 | 16,1 | 6,4 | 6,1 |

Ô "—" là tháng không có số Google Ads (dữ liệu dừng 04/11). Google UAC tháng 11 chỉ có 4 ngày.

- **CPI Apple Search Ads VN tăng 9%** (6.500 → 7.100 đ), CR giảm từ 103% xuống 92%.
- **Doanh thu / chi marketing VN vẫn cao:** iOS 4,4–6,8 lần và Android 5,0–7,8 lần mỗi tháng. CAC (Power BI) iOS 71.000–117.000 đ/đơn, Android 75.000–114.000 đ/đơn.
- **TikTok iOS tháng 12 có CPI 2.500 đ và CR 28%** (chi 7 triệu đ, 01–16/12), khác hẳn mức 5% các tháng trước. TikTok tháng 11–12 đang ghi thiếu chi, nên con số này chưa dùng để quyết định.

---

## 4. TH

Chi từ 01/05: **702 triệu đ**. Theo tháng: 122 (05) · 122 · 105 · 88 · 81 · 83 · 65 · 36 triệu đ (01–16/12).

| Kênh | Nền tảng | Chi (tr) | Lượt cài | CTR | CR | CPI | CAC ước tính | LTV proxy / CPI |
|---|---|---|---|---|---|---|---|---|
| Apple Search Ads | iOS | 267 | 36.315 | 12,1% | 82% | 7.362 đ | 334.356 đ | 0,95 |
| Meta | iOS | 167 | 14.711 | 1,3% | 14% | 11.325 đ | 514.337 đ | 0,62 |
| TikTok | iOS | 139 | 13.194 | 5,5% | 4% | 10.523 đ | 477.910 đ | 0,67 |
| TikTok | Android | 65 | 18.562 | 3,7% | 12% | 3.511 đ | 341.630 đ | 0,91 |
| Google UAC | Android | 37 | 27.142 | 3,3% | 43% | 1.379 đ | 134.177 đ | 2,32 |
| Meta | Android | 25 | 9.725 | 1,3% | 59% | 2.556 đ | 248.747 đ | 1,25 |
| Google UAC | iOS | 2,1 | 523 | 1,2% | 38% | 4.028 đ | 182.919 đ | 1,74 |

**CPI theo tháng (nghìn đ):**

| Kênh | Nền tảng | 05 | 06 | 07 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|
| Apple Search Ads | iOS | 5,0 | 7,9 | 8,0 | 7,6 | 8,9 | 8,6 |
| Meta | iOS | 12,6 | 7,5 | 7,4 | 11,0 | 18,8 | 16,9 |
| TikTok | iOS | 10,2 | 9,2 | 12,3 | 6,9 | 8,4 | 11,8 |
| Google UAC | Android | 1,2 | 1,2 | 1,3 | 1,6 | 1,8 | — |

- **Kênh iOS ở TH đắt và tiếp tục đắt lên.**
  - Apple Search Ads: CPI tăng 72% từ tháng 5, CR giảm từ 115% xuống 70%.
  - Meta iOS: CPI tháng 11–12 là 16.900–18.800 đ, gấp ~2,4 lần LTV proxy iOS TH.
- **Doanh thu / chi marketing TH iOS ở mức 1,1–2,0 lần mỗi tháng.** Mức này thấp hơn nhiều so với VN (4,4–6,8), dù TH iOS có 2,2% user trả phí, gần bằng VN.
  - CAC (Power BI) TH iOS là 175.000–272.000 đ/đơn, trong khi `ARPPU` khoảng 318.000 đ.
- **TH Android biến động mạnh theo mức chi:** doanh thu / chi là 0,68–0,75 trong 07–08, khi chi Android cao, và lên 4,2–4,8 trong 10–11, khi chi giảm. Đây là tương quan theo tháng, chưa tách được ảnh hưởng của mùa vụ.

---

## 5. ID

Chi 07/07 – 11/11: **163 triệu đ**. Theo tháng: 14 (07) · 33 · 49 · 54 · 12 triệu đ (11). Đã dừng sau 11/11.

| Kênh | Nền tảng | Chi (tr) | Lượt cài | CTR | CR | CPI | CAC ước tính | LTV proxy / CPI |
|---|---|---|---|---|---|---|---|---|
| TikTok | Android | 55 | 35.986 | 1,5% | 36% | 1.522 đ | 391.654 đ | 0,51 |
| Apple Search Ads | iOS | 47 | 5.672 | 12,5% | 61% | 8.251 đ | 288.227 đ | 0,71 |
| Google UAC | Android | 37 | 34.883 | 3,9% | 28% | 1.058 đ | 272.264 đ | 0,74 |
| Meta | Android | 19 | 11.949 | 1,3% | 42% | 1.622 đ | 417.390 đ | 0,48 |
| Meta | iOS | 3,5 | 373 | 1,4% | 12% | 9.422 đ | 329.154 đ | 0,62 |

TikTok iOS (1,3 tr) và Google UAC iOS (0,3 tr) chi quá nhỏ, không đưa vào bảng.

- **CPI Android ở ID rẻ nhất trong 3 thị trường, nhưng chỉ 0,39% user mua gói** (VN 0,93%, TH 1,03%), và `ARPPU` khoảng 200.000 đ.
- **CAC (Power BI) ID Android khoảng 480.000 đ/đơn trong 08–10**, gấp 2,4 lần `ARPPU`.

---

## 6. Đề xuất

1. **TH: giảm 50% ngân sách Meta iOS và TikTok iOS trong 4 tuần.** Hai kênh này đã chi 306 triệu đ từ 01/05.
   - Chuyển phần dư sang Google UAC Android TH. Kênh này có CPI 1.379 đ, nhưng mới chi 37 triệu đ trong cả kỳ.
   - Theo dõi `Số đơn` iOS TH và `ME tổng` TH theo tuần. Đạt nếu đơn giảm không quá 10% trong khi chi giảm ≥ 20%.
   - Đây là phép thử, vì LTV proxy dùng chung cho mọi kênh iOS. Nếu user Meta/TikTok iOS thật ra mua nhiều hơn mặt bằng, `Số đơn` sẽ giảm mạnh hơn mức chi giảm.
2. **TH: rà Apple Search Ads.** Tách CPI theo nhóm từ khoá: thương hiệu, đối thủ, chung. Hạ giá thầu nhóm có CPI > 7.000 đ. Đặt mục tiêu CPI bình quân ≤ 7.000 đ, mức cho LTV proxy / CPI ≈ 1.
3. **VN: tăng dần TikTok iOS và Google UAC iOS**, mỗi lần +20% ngân sách, và dừng tăng khi CPI biên vượt 6.500 đ, ngang Apple Search Ads.
   - Cần nối lại Google Ads trước, vì từ 05/11 đến nay không có số của kênh này.
   - Cũng cần kiểm lại số TikTok tháng 11–12, vì kênh này đang ghi thiếu khoảng 14% chi.
4. **ID: giữ dừng.** Nếu chạy lại, chỉ thử Apple Search Ads iOS với trần CPI 5.800 đ, bằng LTV proxy iOS ID.
5. **Đo LTV thật theo kênh.** Cần một nguồn gắn doanh thu với kênh cài đặt, chọn một trong hai:
   - (a) khai dataset GA4/BigQuery của Hanzii, lấy nguồn của sự kiện cài đặt và sự kiện mua gói;
   - (b) nối Singular cho Hanzii.

   Có nguồn này thì mới tính được LTV 7 và 30 ngày theo kênh, và mới thay được LTV proxy dùng chung hiện nay.

---

## 7. Giới hạn số liệu

- **LTV và CAC theo kênh là ước tính**, dùng chung `CR` trả phí và `ARPPU` của thị trường × nền tảng. Nếu chất lượng user khác nhau giữa các kênh, thứ hạng có thể đổi.
- **Google Ads chỉ có số tới 04/11**, do kết nối Google Ads đang hỏng. Tháng 11 thiếu 26 ngày, tháng 12 thiếu hẳn. Chi VN và TH tháng 11–12 trong báo cáo thấp hơn thực tế.
- **TikTok từ 17/11 ghi thiếu chi:** tổng tài khoản 64,9 triệu đ, file chỉ có 55,7 triệu đ trong 01/11–21/12 (thiếu 14,1%). Phần thiếu có thể là campaign đặt tên không theo quy ước Hanzii. CPI TikTok tháng 11–12 thấp hơn thực tế.
- **Lượt cài iOS do Meta và TikTok báo là số ước tính của nền tảng** (theo cơ chế đo của Apple). Lượt cài Apple Search Ads gồm cả lượt tải lại, nên CR có thể vượt 100%.
- **Tháng 12 chỉ có 01–16/12**, và trùng đợt tăng giá 15/12. `ARPPU` tháng 12 chưa phản ánh giá mới.
- **Tương quan, không phải nhân quả:** số theo tháng của doanh thu / chi marketing chịu ảnh hưởng của mùa vụ, sale và đợt đổi giá 07/2026.
