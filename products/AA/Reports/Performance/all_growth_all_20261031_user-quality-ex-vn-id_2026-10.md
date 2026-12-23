# BÁO CÁO USER QUALITY — AA, loại trừ VN và ID — Tháng 10/2026 (1–29/10)

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-10-31
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** Claude (phân tích trực tiếp từ GA4 BigQuery; chưa qua skill specialist)
**Period so sánh:** liền kỳ theo tuần 15–21/10 → 22–28/10 | YoY: N/A (GA4 của AA chỉ có từ 14/05/2026) | tham chiếu Power BI T8, T9
**Nguồn dữ liệu:** `Raw Data/GA4/adhoc/` (5 file ngày 31/10), `Raw Data/UA/Paid Ads/` (Meta, TikTok, AppLovin kéo 31/10), nhật ký thay đổi Meta, lịch sử phiên bản App Store
**Scope:** user mới (first_open) cài 1–29/10, loại Vietnam và Indonesia, cả iOS và Android. R1 / R3 = có `session_start` đúng ngày cài +1 / +3; R1 đủ dữ liệu tới nhóm cài 28/10, R3 tới 26/10. AU = user có `engagement_time_msec` > 0.

---

## 0. Chốt (TL;DR — đọc 30 giây)

- **Tình hình:** 13.663 user mới, R1 22,4%, R3 8,2%; R1 tuần 22–28/10 là 20,3%, thấp hơn tuần 15–21/10 (23,7%).
- **Nguyên nhân chính:** Chưa xác định. Mức giảm nằm ở user mới; hành vi ngày cài, user cũ, phiên bản app, quyền thông báo đều không đổi.
- **Cần quyết:** Không có quyết định cần gật. Đề xuất đọc lại R1 nhóm cài 29/10–04/11 rồi chọn nhánh A hoặc B ở Section 1.
- **Rủi ro lớn nhất:** GA4 không tách được nguồn user iOS; R1 tuần 8–14/10 đã là 22,0%, nên mức giảm có thể gồm dao động.

---

## 1. Executive Summary

### iOS — US

| Priority | Vấn đề | Root cause | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | User mới 965 → 1.401 (+45%); R1 21,7% → 19,8% (chưa đủ mức ý nghĩa, z=1,07) | Paid iOS Mỹ báo cáo 296 → 618 install (Meta, TikTok, AppLovin). R1 theo kênh chưa tách được | Gắn nhãn theo kênh cho campaign paid iOS Mỹ để đọc R1 từng kênh | Tỷ lệ install paid iOS Mỹ có nguồn gắn nhãn ↑ ≥80% |
| P2 | iOS tablet chiếm 76% user mới iOS, R1 25,4% so với 18,9% ở iOS điện thoại (nhóm cài 1–21/10) | Tablet: trung vị 9,9 phút ngày cài (điện thoại 3,7), có mua 3,4% (1,2%). Tablet và điện thoại khác nhau cả về đối tượng, nên chưa là quan hệ nhân quả | Thử ưu tiên thiết bị tablet trên một campaign paid iOS Mỹ trong 2 tuần | R1 ↑, CPI trên install tablet |

### iOS — ngoài US

| Priority | Vấn đề | Root cause | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | R1 26,8% → 22,7% (−4,1 điểm) với số user mới gần như đồng đều (1.320 → 1.283); đóng góp −1,6 điểm vào mức giảm chung, lớn nhất | Chưa xác định. Paid ngoài US khoảng 58 install (CA, AU) trên 1.283 user mới; hành vi ngày cài không đổi | Nhánh A: R1 nhóm cài 29/10–04/11 ≥22% thì coi là dao động, giữ nguyên. Nhánh B: dưới 21% thì tách R1 theo từng thị trường iOS ngoài US | R1 iOS ngoài US ↑ về ≥25% |

### Android — ngoài VN/ID

| Priority | Vấn đề | Root cause | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | R1 21,2% → 17,7% (−3,5 điểm; n=850 / 827, chưa đủ mức ý nghĩa); đóng góp −0,9 điểm | Chưa xác định. Google Ads chạy ID/VN; Meta, TikTok không chạy Android | Áp cùng nhánh A / B như iOS ngoài US | R1 Android ↑ về ≥20% |
| P3 | US Android R1 11,9%, R3 3,1% (n=528) | Mẫu nhỏ; 8,7 phút/session so với 13,2 ở US iOS | Không đổi mức đầu tư; theo dõi khi n ≥ 1.000 | R1 US Android |

### Hành động hợp nhất (xếp theo trọng số Δ R1)

| # | Priority | Market × Platform | Action | Metric + Target | Trọng số Δ tổng | Owner/Dept |
|---|:---:|---|---|---|---:|---|
| 1 | P1 | iOS ngoài US | Nhánh A / B sau khi đọc R1 nhóm cài 29/10–04/11 | R1 ≥25% | −1,6 điểm | Growth |
| 2 | P1 | Android ngoài VN/ID | Nhánh A / B như trên | R1 ≥20% | −0,9 điểm | Growth |
| 3 | P1 | iOS US | Gắn nhãn theo kênh cho paid iOS Mỹ | ≥80% install có nguồn | −0,6 điểm | UA |
| 4 | P2 | Toàn bộ | A/B luồng dẫn vào tô ngay sau onboarding | Tỷ lệ phiên thao tác ngày cài 61,5% → 64,5% | n/a | Product |

Mọi target trong báo cáo là đề xuất, chưa qua Leader MKT chốt.

---

## 2. Bảng số tổng

### 2.1 Chỉ số chính (đã loại VN, ID)

| Metric | Cả tháng 1–29/10 | 15–21/10 | 22–28/10 | Δ (abs) | Δ (%) | Gồm VN+ID (đối chiếu) |
|---|---:|---:|---:|---:|---:|---:|
| User mới | 13.663 | 3.135 | 3.510 | +375 | +12,0% | 17.096 |
| R1 | 22,4% | 23,7% | 20,3% 🔴 | −3,4 điểm | −14,3% | 21,9% |
| R3 (nhóm cài ≤26/10) | 8,2% | 8,7% | 7,4% | −1,3 điểm | −14,9% | 7,9% |
| Event/AU | 574 | 580 | 574 | −6 | −1,0% | 566 |
| Phút/session | 12,0 | 12,0 | 12,3 | +0,3 | +2,5% | 11,8 |
| Phút/AU | 15,8 | 15,9 | 15,9 | 0,0 | 0,0% | 15,6 |
| Phút ngày cài (user mới) | 16,4 | 16,2 | 16,1 | −0,1 | −0,6% | 15,9 |
| Session/AU | 1,31 | 1,33 | 1,30 | −0,03 | −2,3% | 1,32 |

Tham chiếu Power BI (Total, mọi thị trường): R1 T8 23,2%, T9 24,0%. R1 của Power BI gán theo ngày quay lại, GA4 gán theo ngày cài, nên chỉ so mức tổng.

### 2.2 Theo nền tảng

| Nền tảng | Kỳ | User mới | R1 | R3 | Event/AU | Phút/session |
|---|---|---:|---:|---:|---:|---:|
| iOS | Cả tháng | 10.172 | 23,2% | 8,6% | 607 | 12,7 |
| iOS | 15–21/10 | 2.285 | 24,6% | 9,4% | 620 | 12,8 |
| iOS | 22–28/10 | 2.683 | 21,2% 🔴 | 7,6% | 615 | 13,0 |
| Android | Cả tháng | 3.491 | 20,1% | 6,8% | 471 | 9,9 |
| Android | 15–21/10 | 850 | 21,2% | 6,8% | 454 | 9,4 |
| Android | 22–28/10 | 827 | 17,7% 🔴 | 6,4% | 442 | 10,0 |

### 2.3 Theo thị trường (thị trường từ 250 user mới)

| Thị trường | User mới | Tỷ trọng | R1 (khoảng tin cậy 95%) | R3 | Event/AU | Phút/session | Phút ngày cài |
|---|---:|---:|---:|---:|---:|---:|---:|
| United States | 5.196 | 38,0% | 20,0% (18,9–21,1) | 7,2% | 585 | 12,9 | 14,6 |
| Philippines | 699 | 5,1% | 26,6% (23,4–30,0) | 9,0% | 538 | 10,6 | 16,8 |
| United Kingdom | 555 | 4,1% | 18,3% (15,3–21,7) | 6,6% | 618 | 12,7 | 15,4 |
| Hungary | 516 | 3,8% | 29,7% (25,9–33,8) | 9,0% | 620 | 11,1 | 20,1 |
| Canada | 410 | 3,0% | 22,6% (18,8–27,0) | 6,7% | 500 | 11,6 | 14,5 |
| Germany | 397 | 2,9% | 20,0% (16,3–24,3) | 6,3% | 558 | 13,1 | 16,8 |
| Italy | 380 | 2,8% | 21,3% (17,4–25,7) | 7,2% | 639 | 12,5 | 21,3 |
| Malaysia | 348 | 2,5% | 30,7% (26,0–35,8) | 14,4% | 656 | 13,4 | 23,8 |
| France | 326 | 2,4% | 22,3% (18,1–27,2) | 12,1% | 695 | 13,6 | 17,5 |
| Mexico | 267 | 2,0% | 19,4% (15,0–24,6) | 9,2% | 427 | 9,0 | 16,3 |
| 181 thị trường còn lại | 4.569 | 33,4% | 23,9% (22,7–25,2) | 8,7% | 554 | 11,4 | 17,2 |

R1 cao hơn US vượt khoảng tin cậy: Philippines, Hungary, Malaysia. UK, Canada, Germany, Italy, France, Mexico chưa phân biệt được với US. US Android: R1 11,9% (9,4–15,0), R3 3,1%, n=528.

### 2.4 Theo loại máy (nhóm cài 1–21/10, theo từng user, n=9.730)

| Nhóm | User mới | R1 | R3 | R7 | Trung vị phút ngày cài | Có mua* | Gỡ app ngày cài |
|---|---:|---:|---:|---:|---:|---:|---:|
| iOS tablet | 5.438 | 25,4% | 9,6% | 5,6% | 9,9 | 3,4% | không ghi nhận |
| Android tablet | 1.142 | 25,6% | 8,9% | 4,8% | 8,8 | 0,7% | 33,2% |
| iOS điện thoại | 1.730 | 18,9% | 6,1% | 2,8% | 3,7 | 1,2% | không ghi nhận |
| Android điện thoại | 1.420 | 16,6% | 5,6% | 3,6% | 4,6 | 0,4% | 45,3% |

*Cờ `paid_any` của file cohort; khoảng thời gian tính chưa xác minh. iOS không ghi sự kiện gỡ app nên không so được.

---

## 3. Detail Report

### 3.1 Actions đã triển khai trong kỳ (T1 — bản ghi cài đặt, liên quan nhóm user mới iOS Mỹ và ngoài VN/ID)

| Action | Triển khai | Period | Nguồn bản ghi | Kết quả đo được | Ghi chú |
|---|---|---|---|---|---|
| Chuyển 2 ad set Test creative US sang chỉ Instagram | Leader MKT - LuongTD | 20/10 | `knowledge-base/actions/us/paid-ads.md` | CPI chưa kết luận (mẫu nhỏ) | Chưa đối chiếu với R1 |
| Bật campaign `CA_AA_ios_huonglnq_23/10`, tạo 9 quảng cáo | Lê Ngọc Quỳnh Hương | 23/10 03:47 UTC | Nhật ký thay đổi Meta `act_2284374015311688` | Meta CA/AU iOS khoảng 58 install tuần 22–28/10 (cùng TikTok) | |
| Bật 4 campaign `US_AA_ios_huonglnq_26/10` (gồm `_CuteAnimalNight`, `_IGreel`), ngân sách 1 campaign 100.000 đ/ngày | Lê Ngọc Quỳnh Hương | 26/10 10:28–10:35 UTC | Nhật ký thay đổi Meta | Meta US iOS install 20 → 44 mỗi ngày (22–25/10) rồi 26–34 (26–28/10) | Số liệu Meta còn cập nhật muộn |
| Bật lại `US_AA_ios_claude_27/10` (nhóm Day ver, Night ver) | `mazii_ads_manager` | 27/10 09:05–09:26 UTC | Nhật ký thay đổi Meta | Chưa đo | Tài khoản chạy công cụ |
| Nâng ngân sách nhóm `Christmas` 200.000 → 300.000 đ/ngày; tắt `AU_AA_ios_huonglnq_22/10` | Lê Ngọc Quỳnh Hương | 28/10 02:11–02:21 UTC | Nhật ký thay đổi Meta | Chưa đo | |

Nhật ký Meta đã đọc hai lát: 19–25/10 (lọc chiến dịch, ngân sách, tạo mới; 12 dòng, đều ngày 23/10) và 12–30/10 (114 dòng đầu, từ 26/10 trở đi). Bản ghi tạo `US_AA_ios_huonglnq_22/10` không có trong hai lát này.

#### Quan sát từ số liệu — KHÔNG phải hành động

| Kênh (US iOS) | Install 15–21/10 | Install 22–28/10 | Thay đổi | Chi 15–21/10 | Chi 22–28/10 | Bản ghi cài đặt |
|---|---:|---:|---:|---:|---:|---|
| Meta | 147 | 222 | +51% | 6,80 triệu đ | 9,97 triệu đ | Có (bảng trên, từ 23/10) |
| TikTok | 109 | 253 | +132% | 3,87 triệu* | 8,54 triệu* | Chưa có; sổ hành động dừng ở 21/09 |
| AppLovin | 40 | 143 | +258% | 173 USD | 411 USD | Chưa có |
| **Tổng paid báo cáo** | **296** | **618** | **+109%** | | | |
| GA4: user mới US iOS | 965 | 1.401 | +45% | | | |

*Bảng nguồn TikTok không có cột tệ. Chi TikTok tăng từ 19/10 (715 nghìn so với 300 nghìn ngày 18/10) và giảm từ 27/10 (694 nghìn so với 1,58 triệu ngày 26/10). Install do nền tảng báo cáo và user mới do GA4 đo khác nhau, nên chỉ khớp xấp xỉ: paid tăng +322, user mới US iOS tăng +436.

### 3.2 Yếu tố chính gây thay đổi R1 + trọng số (nhóm cài 15–21/10 → 22–28/10)

| Yếu tố | Δ R1 | Trọng số | Note ngắn |
|---|---:|---:|---|
| Đổi tỷ trọng giữa 3 nhóm (iOS US, iOS ngoài US, Android) | −0,2 điểm | 5% | Paid iOS Mỹ tăng không làm đổi tỷ trọng đủ để kéo R1 |
| R1 trong chính từng nhóm giảm | −3,2 điểm | 95% | Tổng −3,3 điểm (23,7% → 20,4% theo bảng cohort) |
| — iOS ngoài US (1.320 → 1.283 user) | −1,6 điểm | 49% | 26,8% → 22,7% |
| — Android (849 → 826 user) | −0,9 điểm | 27% | 21,2% → 17,7% |
| — iOS US (965 → 1.401 user) | −0,6 điểm | 19% | 21,7% → 19,8% |

Tách theo nhóm bằng công thức trung bình hai kỳ cho trọng số và tỷ lệ; hai số cuối cùng khớp tổng theo bảng cohort (20,4%) chứ không theo bảng ngày (20,3%) do chênh 1 user.

### 3.3 Hành vi ngày cài và giữ chân

**Phút tương tác ngày cài so với R1 (nhóm cài 1–21/10, ngoài VN/ID):**

| Phút ngày cài | Tỷ lệ user | R1 | R3 | R7 |
|---|---:|---:|---:|---:|
| Dưới 0,5 | 5,0% | 11,3% | 4,8% | 0,9% |
| 0,5–2 | 14,6% | 9,4% | 3,0% | 1,7% |
| 2–5 | 20,8% | 11,8% | 2,8% | 2,3% |
| 5–15 | 26,5% | 19,8% | 6,6% | 4,3% |
| Từ 15 | 33,1% | 40,3% | 15,8% | 8,4% |

Phân bố phút ngày cài: 10% dưới 1,1; 25% dưới 2,6; trung vị 7,4; 75% dưới 20,6; 90% dưới 41,6.

**Các bước ngày cài (nhóm cài 1–20/10, n=9.329):**

| Bước | Tỷ lệ user đạt | R1 nếu có | R1 nếu không |
|---|---:|---:|---:|
| Hoàn thành onboarding | 93,6% | 23,6% | 14,3% |
| Vào màn tô tranh | 75,4% | 27,2% | 10,0% |
| Có phiên thao tác tô | 61,5% | 31,1% | 10,1% |
| Tô xong tranh | 25,4% | 38,2% | 17,8% |
| Lưu bảng màu | 17,1% | 35,4% | 20,4% |
| Bấm nâng cấp | 11,7% | 31,3% | 21,9% |

Tên bước theo cột của file cohort; builder của file này không còn trong repo nên định nghĩa "phiên thao tác", "tô xong" chưa đối chiếu được. 93,7% user thấy paywall ngay ngày cài.

**Nguồn user (nhóm cài 1–21/10):** ngoài VN/ID gần như không còn Google cpc (1 user; 916 trong 917 user Google cpc thuộc VN và ID). Android organic (Play): 2.339 user, R1 21,1%. iOS: 7.168 user, R1 23,8%, không tách được nguồn.

### 3.4 Phép kiểm cho mức giảm R1 tuần 22–28/10

| Giả thuyết | Phép kiểm | Kết quả | Kết luận |
|---|---|---|---|
| Đổi phiên bản app | Tỷ trọng bản 2.1.7 trong user mới | 97,6% (15–21/10) → 99,8% (22–28/10); bản 2.1.7 phát hành iOS 14/10 | Loại |
| Đổi tỷ trọng tablet | Tablet / tổng user mới | 69,3% → 66,4%; R1 giảm cả ở tablet và điện thoại (bảng dưới) | Loại |
| Đổi hành vi ngày cài | Onboarding, vào màn tô, phút, dùng dưới 2 phút, nâng cấp | Không đổi (bảng dưới) | Loại |
| Đổi quyền thông báo | Tỷ lệ cho phép; R1 theo nhóm | 30,0% → 30,0%; R1 nhóm cho phép 25,7% → 22,5%, không cho phép 22,8% → 19,5% | Loại |
| Lỗi app hoặc lệch số đo | R1 theo thời điểm cài | User cài 1–13 ngày trước 29,7% → 29,1%; user cài trước 1/10 17,6% → 17,6%; chỉ user mới giảm 23,5% → 20,4% | Loại |
| Apple Search Ads, Google Ads | Chi theo ngày | ASA chi 0 cả tháng 10; Google Ads chỉ chạy ID, VN Android | Loại |
| Paid iOS Mỹ tăng | Tách theo nhóm (mục 3.2) | Giải thích lượng user mới, không giải thích R1 (−0,2 so với −3,2 điểm) | Loại một phần |
| Thay đổi nguồn user iOS | Cần source/medium của user iOS | GA4 không ghi (ATT) | Chưa xác định |

**Hành vi ngày cài, 15–21/10 so với 22–28/10 (ngoài VN/ID):**

| Chỉ số | 15–21/10 | 22–28/10 |
|---|---:|---:|
| User mới | 3.134 | 3.511 |
| Hoàn thành onboarding | 93,1% | 94,4% |
| Vào màn tô tranh | 74,1% | 75,3% |
| Phút ngày cài | 16,2 | 16,1 |
| Dùng dưới 2 phút ngày cài | 19,5% | 18,3% |
| Bấm nâng cấp | 13,3% | 14,6% |
| R1 (dùng từ 2 phút) | 26,7% | 23,1% |
| R1 (dùng dưới 2 phút) | 11,5% | 8,6% |

**R1 theo nền tảng × loại máy:**

| Nhóm | User mới 15–21/10 | R1 | User mới 22–28/10 | R1 |
|---|---:|---:|---:|---:|
| iOS tablet | 1.783 | 26,2% | 1.930 | 23,9% |
| iOS điện thoại | 502 | 18,9% | 754 | 14,3% |
| Android tablet | 389 | 25,2% | 401 | 20,9% |
| Android điện thoại | 460 | 17,8% | 425 | 14,6% |

### 3.5 Correlation analysis (mở theo yêu cầu "report chi tiết")

#### Phút ngày cài trung bình × R1, theo thị trường
- Data points: 17 thị trường từ 150 user mới.
- Correlation r: 0,74 (event/AU × R1: 0,36).
- Mechanism hypothesis: thị trường có người dùng ở lại lâu hơn trong ngày cài có R1 cao hơn.
- Evidence FOR: Hungary (20,1 phút, R1 29,7%), Malaysia (23,8; 30,7%). Evidence AGAINST: Italy (21,3 phút, R1 21,3%).

#### Tỷ trọng paid × R1 US iOS theo ngày
- Data points: 14 ngày (15–28/10).
- Correlation r: khoảng −0,3 (tỷ trọng = install paid báo cáo / user mới GA4).
- Mechanism hypothesis: user từ paid quay lại ít hơn user organic.
- Evidence FOR: ngày có tỷ trọng paid cao có R1 thấp hơn. Evidence AGAINST: n=14, khoảng tin cậy rộng; R1 US iOS giảm 21,7% → 19,8% chưa đủ mức ý nghĩa.

### 3.6 Đối chiếu hành động cho ô Δ ≥ 15%

| Ô | Δ | Lịch sử cài đặt | Chuỗi theo ngày | Sổ hành động + mùa vụ | Kết quả |
|---|---:|---|---|---|---|
| User mới US iOS 22–28/10 | +45% | Meta: bản ghi 23/10, 26/10, 27/10, 28/10 | Chi Meta, TikTok, AppLovin tăng từ 19–22/10 | `actions/us/paid-ads.md`: 3 campaign Meta mới có chi từ 22–23/10 | Phù hợp với paid tăng; TikTok, AppLovin chưa có bản ghi |
| R1 iOS điện thoại (18,9% → 14,3%) | −24% | Không có thao tác app, onboarding, thông báo trong nguồn đã dò | Hành vi ngày cài không đổi | Không có mục liên quan | Không có thao tác ghi nhận |
| R1 Android điện thoại, Android tablet | −18%, −17% | Như trên | Như trên | Như trên | Không có thao tác ghi nhận |

Chưa dò được: cấu hình thông báo đẩy, Remote Config. Nguồn lấy: lịch sử thay đổi cấu hình của AA từ Product / Engineering.

### 3.7 Next Steps

| Priority | Action | Lý do | Metric cải thiện | Target + Timeline | Dept route |
|:---:|---|---|---|---|---|
| P1 | Đọc R1 nhóm cài 29/10–04/11. Nhánh A: ≥22% thì giữ nguyên. Nhánh B: dưới 21% thì giữ khối lượng paid iOS Mỹ ở mức tuần 15–21/10 (Meta 147, TikTok 109, AppLovin 40 install/tuần) trong lúc tách R1 theo kênh | Phân biệt dao động với suy giảm thật | R1 nhóm cài 29/10–04/11 | Chốt nhánh ngày 11/11 | Growth, UA |
| P1 | Gắn nhãn theo kênh cho campaign paid iOS Mỹ (Meta, TikTok, AppLovin) | GA4 không tách nguồn iOS; paid là 44% user mới iOS Mỹ | % install paid iOS Mỹ có nguồn gắn nhãn | ≥80% trong 2 tuần | UA |
| P2 | A/B luồng dẫn vào tô ngay sau onboarding | User có phiên thao tác tô: R1 31,1%; không có: 10,1% (tương quan) | Tỷ lệ phiên thao tác ngày cài; R1 | 61,5% → 64,5%; đọc R1 sau 2 tuần | Product |
| P2 | Thử ưu tiên tablet trên một campaign paid iOS Mỹ | iOS tablet R1 25,4%, có mua 3,4%; điện thoại 18,9%, 1,2% | R1 và CPI trên install tablet | Chạy 2 tuần | UA |
| P3 | Ghi bản ghi cài đặt TikTok và AppLovin cho đợt tăng chi từ 19/10 vào `knowledge-base/actions/us/paid-ads.md` | Hai kênh có chuỗi chi nhưng không có bản ghi cài đặt | Số kênh có bản ghi cài đặt | 3/3 kênh trong tuần tới | UA |

---

## Note

### Phương pháp phân tích (đã thực hiện)
- Gộp user mới theo ngày cài từ GA4; R1 / R3 tính trên số đếm, không trung bình tỷ lệ.
- Khoảng tin cậy Wilson 95% cho R1; kiểm z hai tỷ lệ cho so sánh tuần.
- Tách mức giảm R1 thành đổi tỷ trọng và đổi tỷ lệ trong từng nhóm.
- So R1 trong cùng nhóm hành vi ngày cài giữa hai tuần.
- So tỷ lệ quay lại hôm sau theo thâm niên user để loại lỗi app và lệch số đo.
- Chỉ đọc nhật ký thay đổi Meta; TikTok và AppLovin chỉ có chuỗi chi theo ngày.

### Caveats
- Dữ liệu GA4 tới 29/10; R1 chỉ đủ tới nhóm cài 28/10, R3 tới 26/10 (cột chưa đủ để trống).
- R1 tuần 22–28/10 là 20,3% ở bảng ngày và 20,4% ở bảng cohort do chênh 1 user giữa hai lần kéo.
- Mẫu nhỏ: nhiều thị trường dưới 500 user, khoảng tin cậy ±3–5 điểm; Android 22–28/10 chưa đủ mức ý nghĩa.
- Session/AU của GA4 (1,30) thấp hơn Power BI (1,38); Event/AU và Phút/AU của GA4 chênh Power BI khoảng 1%.
- Install do Meta, TikTok, AppLovin tự báo cáo; AppLovin US iOS đếm theo mã thị trường của dòng dữ liệu.
- Số liệu Meta ngày 27/10 thiếu 2,8% chi so với nền tảng (độ phủ kiểm khi kéo).

### Nguồn dữ liệu
- `products/AA/Raw Data/GA4/adhoc/ga4_usage_quality_daily_AA_2026-10-01_2026-10-31.csv`
- `products/AA/Raw Data/GA4/adhoc/ga4_newuser_cohort_device_version_AA_2026-10-01_2026-10-31.csv`
- `products/AA/Raw Data/GA4/adhoc/ga4_newuser_d0_behavior_daily_AA_2026-10-01_2026-10-31.csv`
- `products/AA/Raw Data/GA4/adhoc/ga4_nextday_return_by_tenure_AA_2026-10-01_2026-10-31.csv`
- `products/AA/Raw Data/GA4/adhoc/ga4_newuser_noti_permission_daily_AA_2026-10-01_2026-10-31.csv`
- `products/AA/Raw Data/GA4/adhoc/ga4_all_markets_newuser_d0_funnel_retention_AA_2026-09-17_2026-10-21.csv`
- `products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_fb_cleaned.csv`, `paid_ads_AA_tiktok_cleaned.csv`, `AppLovin/applovin_campaign_daily_usd_AA.csv`
- `products/AA/Raw Data/UA/Paid Ads/Cleaned/asa_campaign_daily_usd_AA_2026-08-01_2026-10-25.csv`
- `products/AA/Raw Data/UA/ASO/App Store Connect/Version History/AA_iosVersionHistory_2026-10-20.csv`
- `products/AA/Raw Data/Product Performance Metrics/2026/AA_productPerf_daily_2026.csv` (đối chiếu)
- Truy vấn: `scripts/sql/aa_usage_quality_daily.sql`, `aa_newuser_cohort_device_version.sql`, `aa_newuser_d0_behavior_daily.sql`, `aa_nextday_return_by_tenure.sql`, `aa_newuser_noti_permission_daily.sql`

---

## Phụ lục A — Bảng daily (đã loại VN, ID)

| Ngày | User mới | R1 | R3 | Event/AU | Phút/session | Phút/AU | Phút ngày cài |
|---|---:|---:|---:|---:|---:|---:|---:|
| 01/10 | 410 | 24,9% | 10,0% | 513 | 11,0 | 14,1 | 14,2 |
| 02/10 | 485 | 22,3% | 9,1% | 590 | 11,4 | 15,5 | 16,7 |
| 03/10 | 554 | 26,5% | 8,3% | 610 | 11,8 | 15,7 | 17,2 |
| 04/10 | 603 | 21,1% | 7,3% | 591 | 12,3 | 16,1 | 18,5 |
| 05/10 | 563 | 21,8% | 7,1% | 599 | 12,5 | 16,2 | 16,7 |
| 06/10 | 433 | 23,6% | 8,3% | 563 | 11,9 | 15,6 | 15,3 |
| 07/10 | 418 | 26,1% | 6,9% | 559 | 11,7 | 15,6 | 17,2 |
| 08/10 | 432 | 22,0% | 7,6% | 551 | 11,7 | 14,9 | 16,2 |
| 09/10 | 425 | 22,6% | 7,1% | 583 | 12,1 | 15,8 | 17,6 |
| 10/10 | 473 | 22,4% | 8,7% | 557 | 11,8 | 15,4 | 18,0 |
| 11/10 | 503 | 24,3% | 8,9% | 622 | 11,8 | 16,2 | 17,3 |
| 12/10 | 462 | 20,3% | 7,4% | 525 | 11,5 | 14,9 | 14,9 |
| 13/10 | 421 | 21,1% | 9,3% | 543 | 12,5 | 16,0 | 16,9 |
| 14/10 | 425 | 20,9% | 9,6% | 569 | 12,5 | 16,5 | 16,6 |
| 15/10 | 409 | 25,7% | 8,3% | 546 | 11,5 | 15,3 | 15,6 |
| 16/10 | 394 | 22,1% | 6,6% | 569 | 11,7 | 15,6 | 16,3 |
| 17/10 | 556 | 25,9% | 8,5% | 603 | 12,4 | 16,5 | 17,0 |
| 18/10 | 510 | 25,3% | 11,0% | 563 | 11,8 | 15,5 | 16,3 |
| 19/10 | 443 | 20,1% | 7,2% | 614 | 12,1 | 16,4 | 15,3 |
| 20/10 | 417 | 21,6% | 9,1% | 584 | 12,4 | 16,3 | 16,6 |
| 21/10 | 406 | 24,4% | 9,9% | 575 | 12,0 | 15,9 | 16,1 |
| 22/10 | 422 | 20,9% | 7,3% | 592 | 12,6 | 16,6 | 15,8 |
| 23/10 | 456 | 22,8% | 7,2% | 589 | 12,6 | 16,5 | 17,5 |
| 24/10 | 551 | 20,9% | 7,1% | 560 | 12,0 | 15,5 | 16,1 |
| 25/10 | 603 | 21,4% | 7,8% | 605 | 12,6 | 16,2 | 16,9 |
| 26/10 | 551 | 19,6% | 7,3% | 541 | 12,2 | 15,6 | 16,3 |
| 27/10 | 505 | 18,0% | chưa đủ | 577 | 12,2 | 15,7 | 15,8 |
| 28/10 | 422 | 18,7% | chưa đủ | 555 | 11,7 | 15,4 | 14,1 |
| 29/10 | 411 | chưa đủ | chưa đủ | 578 | 12,3 | 16,1 | 15,8 |
