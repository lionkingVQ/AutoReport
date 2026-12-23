# BÁO CÁO KINH DOANH & MKT TUẦN — 4English, 18/10–24/10/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-10-26
**Yêu cầu bởi:** Leader MKT - AnhDH
**Phân tích bởi:** leader-mkt (Giai đoạn 1 + 2; dữ liệu Social có ở báo cáo Social cùng kỳ; Performance chưa route)
**Period so sánh:** PoP 11/10–17/10 (cùng 7 ngày; thêm 04/10–10/10 làm mốc xu hướng) | YoY: không có (Business Metrics của 4E bắt đầu từ 01/10/2025)
**Nguồn dữ liệu:** `Raw Data/Business Metrics/2026/` (Power BI, hạt ngày, kéo 26/10, khớp tổng cấp dự án) · `Raw Data/UA/Paid Ads/` · GA4 `analytics_542106971` · báo cáo paid ads cùng kỳ `Reports/UA/vn_ua_all_20261026_paid-ads-weekly_2026-10-18_2026-10-24.md`
**Scope:** Re = IAP + Admob + Web (phạm vi `all` theo `revenue-scope.md`); chi phí = 7 khoản (ME Ads Install, Non-Install, Thuế, Booking, Branding, Tool, Lương NS). Mọi thị trường × nền tảng; VN chiếm 96,2% Re. Cột `Transfer` = `Web`, không cộng hai lần.

---

## 0. Chốt

- **Tình hình:** Re 121,9M VND (−7,3% PoP); Net Profit 32,3M → 23,6M (−26,9%); Me/Re_NoAdmob 75,0% → 80,3% (+5,3 ppt).
- **Nguyên nhân chính:** IAP giảm 7,8M (81% mức giảm Re), riêng iOS −6,7M: User iOS −14,3% và CR −11,6%, ARPPU +4,3%. User Ads iOS −18,8% đồng chiều với Meta `oct9.26` cài −40% và TikTok `oct8.26` CPI +28%.
- **Cần quyết:** (1) chỉnh vị trí hiển thị Meta `oct9.26` + chuyển ngân sách TikTok sang `#IOS`; (2) xác nhận việc ASA giảm chi ~50% từ 27/09; (3) cho phép nối nguồn dữ liệu Web (chiếm 71% Re, chưa có dữ liệu kênh).
- **Rủi ro lớn nhất:** Google Ads (≈60% user mới Android) chưa có dữ liệu chi; Web là 71% Re nhưng không có dữ liệu nào về lưu lượng/kênh Web trên đĩa; Web 21–24/10 chạy thấp hơn nhịp tuần (17,8 đơn/ngày so với 21,4).

---

## 1. Executive Summary

### VN iOS

| Priority | Vấn đề | Root cause (đã kiểm) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Re iOS 33,4M → 26,5M (−20,8%); số đơn 70 → 53 | Đã kiểm: User tổng −14,3% (User Ads −18,8%, Organic −6,9%), CR −11,6% (0,95% → 0,84%), ARPPU +4,3% (458K → 478K). Nguồn cài: Meta `oct9.26` cài −40%, TikTok −24%, ASA −9% (chi tiết ở báo cáo paid ads). GA4 first_open iOS VN −12,2% | Làm theo P1 của báo cáo paid ads: bỏ Audience Network/Feed ở Meta `oct9.26`; chuyển ≥50% ngân sách TikTok `oct8.26` sang `#IOS` | User Ads iOS ↑ ≥4.500/tuần; số đơn iOS ↑ ≥65/tuần |
| P2 | CR iOS giảm trong khi ARPPU tăng | Đã kiểm bằng GA4 (user mới VN, trong ngày đầu): onboarding không đổi (làm xong bước thông báo 89,8% → 89,1% user bắt đầu), mất ở sau onboarding: tỉ lệ thấy màn paywall 23,3% → 21,2%, mua 0,54% → 0,43% (48 → 34 người — mẫu nhỏ, 🟡). Apple Search (kênh duy nhất gắn được trên iOS): paywall 29,9% → 28,5%, mua 22 → 14 | Rà bản phát hành/điều kiện hiện paywall tuần 18–24/10 (Android giảm nhiều hơn, xem 3.4); route Performance Leader | CR iOS ↑ từ 0,84% về ≥0,95% |
| P3 | iOS tuần 11–17/10 là mốc cao nhất (Re 33,4M, 70 đơn) so với 04–10/10 (23,2M, 48 đơn) | Tuần 18–24/10 vẫn cao hơn 04–10/10 +14% Re, +10% đơn | Theo dõi 2 tuần tiếp trước khi coi tuần 18–24/10 là xu hướng giảm | — |

### VN Android

| Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P3 | Re Android 4,73M → 4,07M (−14,0%), IAP −13,3%; số đơn 9 → 8 | Đã kiểm: User Ads −5,2%, Organic −0,6% (so sánh 6 ngày 11–16 với 18–23/10; BI chưa có số User của 24/10 — xem Note). GA4 first_open Android VN −1,5% | Giữ trạng thái; mẫu đơn quá nhỏ (8–9/tuần) | — |

### VN Web

| Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P2 | Re Web 88,25M → 86,66M (−1,8%), đơn 150 → 149; nhưng 21–24/10 chỉ 17,8 đơn/ngày (18–20/10: 26,0; 11–17/10: 21,4) | Không kiểm được: thiếu dữ liệu kênh Web (lưu lượng, quảng cáo Google Ads/web của 4E, nguồn giới thiệu) | Nối dữ liệu Web (xem Hành động hợp nhất #4); chưa đưa hành động Marketing cho Web khi chưa có dữ liệu | Số đơn Web ↑ về ≥21/ngày |

### Hành động hợp nhất (xếp theo trọng số Δ Re)

| # | Priority | Market × Platform | Action | Metric + Target | Trọng số Δ Re | Owner/Dept |
|---|:---:|---|---|---|---:|---|
| 1 | P1 | VN iOS | Bỏ Audience Network + Feed ở Meta `oct9.26`; chuyển ≥50% ngân sách TikTok `oct8.26` → `#IOS` | CPI Meta `oct9.26` ↓ từ 30.824đ về ≤18.000đ; CPI TikTok ↓ từ 19.910đ về ≤14.000đ | −6,7M (70% Δ Re) | UA Leader |
| 2 | P2 | VN iOS | Xác nhận ASA giảm chi từ 1.659 → 815 USD/tuần có chủ đích không; nếu không, nâng lại `broad`/`exact`, giảm `exact3` (CPI 0,96 USD) | Cài ASA ↑ về ~3.500/tuần với CPI ≤0,47 USD | gián tiếp (User iOS) | UA Leader |
| 3 | P2 | VN iOS + Android | Rà điều kiện hiện paywall (Android: tỉ lệ thấy paywall của user mới 18,6% → 12,7% ở mọi nguồn) và đối chiếu số đơn Power BI với sự kiện `purchase` của GA4 | CR iOS ≥0,95% | — | Performance Leader |
| 4 | P2 | VN Web | Nối dữ liệu Web (Google Ads của 4E — khoá hiện chỉ có ở máy khác — và lưu lượng website `4englishapp.com`) | Có dữ liệu kênh Web để phân rã Re Web | −1,6M | leader-mkt / Data |

---

## 2. Bảng số tổng (Headline Metrics)

Toàn bộ thị trường × nền tảng, VND, 18–24/10 so với 11–17/10:

| Metric | Current | PoP (abs) | Δ PoP (%) | Trọng số đóng góp Δ Re |
|---|---:|---:|---:|---:|
| **Re (IAP + Admob + Web)** | **121.857.076** | −9.611.397 | **−7,3%** | 100% |
| IAP | 33.160.148 | −7.789.995 | −19,0% | 81,0% |
| Web (= Transfer) | 86.661.000 | −1.589.000 | −1,8% | 16,5% |
| Admob | 2.035.928 | −232.402 | −10,2% | 2,4% |
| Số đơn | 218 | −23 | −9,5% | — |
| ME Ads Install | 62.335.888 | −1.617.326 | −2,5% | — |
| ME Ads Non-Install | 698.094 | +274.693 | +64,9% | — |
| Thuế | 4.402.233 | −89.087 | −2,0% | — |
| ME Booking | 7.555.555 | +722.219 | +10,6% | — |
| ME Branding | 1.000.000 | +19.000 | +1,9% | — |
| Lương NS | 20.214.559 | 0 | 0% | — |
| **Tổng chi phí (7 khoản)** | **96.206.328** | −690.502 | −0,7% | — |

(Giữ nguyên số trên cả hai tuần: ME Tool không có số.)

### Đánh giá chi phí 3 chiều

| Dimension | 18–24/10 | 11–17/10 | Δ |
|---|---:|---:|---:|
| Me/Re_NoAdmob = chi phí 7 khoản / (Re − Admob) | 80,3% | 75,0% | +5,3 ppt |
| Net Profit = (Re − Admob) − chi phí 7 khoản | 23.614.820 | 32.303.313 | −26,9% |
| LTV proxy = Web / User tổng (so sánh 6 ngày, loại 24/10) | 5.841 | 5.723 | +2,1% |

Pattern: Me/Re ↑ · Net Profit ↓ · LTV proxy đi ngang → chi phí gần như không đổi trong khi doanh thu mất ở iOS (kết luận: doanh thu iOS giảm, chưa phải tăng chi). Me/Re (trên Re đầy đủ gồm Admob): 78,9% so với 73,7%.

### User và chuyển đổi (so sánh 6 ngày 11–16/10 với 18–23/10, vì BI chưa có số User Android ngày 24/10)

| Metric | 18–23/10 | 11–16/10 | Δ |
|---|---:|---:|---:|
| User tổng | 12.777 | 14.165 | −9,8% |
| User Ads | 7.639 | 8.692 | −12,1% |
| User Organic | 5.138 | 5.473 | −6,1% |
| Số đơn | 190 | 220 | −13,6% |

### VN iOS — phân rã `Re = User × CR × ARPPU` (7 ngày đầy đủ)

| Chỉ số | 18–24/10 | 11–17/10 | 04–10/10 | Δ PoP |
|---|---:|---:|---:|---:|
| User tổng | 6.318 | 7.372 | 7.097 | −14,3% |
| CR (đơn / User tổng) | 0,84% | 0,95% | 0,68% | −11,6% |
| ARPPU (IAP / đơn, VND) | 478.064 | 458.345 | 456.718 | +4,3% |
| IAP | 25.337.396 | 32.084.147 | 21.922.454 | −21,0% |

---

## 3. Detail

### 3.1 Marketing — kênh trả phí (từ báo cáo paid ads cùng kỳ)

| Kênh | Chi (VND) | Δ chi | Cài | Δ cài | CPI (VND) | Δ CPI |
|---|---:|---:|---:|---:|---:|---:|
| Apple Search Ads | 21.054.102 | −2,7% | 2.073 | −8,9% | 10.157 | +6,8% |
| Meta | 12.387.238 | −0,0% | 641 | −24,4% | 19.325 | +32,3% |
| TikTok | 9.696.545 | −5,0% | 487 | −23,9% | 19.910 | +24,8% |

Cài tổng của 3 kênh −562 (−14,9%) so với User Ads iOS trong BI −861: đồng chiều, không cùng độ lớn vì hai nguồn đếm khác nhau.

### 3.2 Quan sát từ số liệu (suy ra từ chuỗi chi/lượt theo ngày — KHÔNG phải bản ghi hành động)

| Quan sát | Nguồn | Tầng bằng chứng |
|---|---|---|
| ASA chi hàng tuần giảm 1.659 → 1.081 → 838 → 815 USD (27/09 → 24/10) | `asa_campaign_daily_usd_4E_*.csv` | T2 — không có bản ghi cài đặt |
| Meta `oct9.26` cài tụt từ 21/10 (10–34/ngày so với ~50) trong khi chi giữ nguyên | `meta_placement_daily_4E_*.csv`; nhật ký thay đổi Meta không ghi chỉnh sửa nào ở campaign này | T2 |

Bảng "hành động đã triển khai" (bản ghi cài đặt): không có hành động nào được ghi trong `knowledge-base/actions/` kỳ này.

### 3.3 Chi phí chung và nhóm Social

Facebook VN tuần 18–24/10: 10 bài, reach 148.950 (+41,1%), tương tác 2.748 (+58,1%); 3 bài chiếm 85,8% reach. Chi tiết ở báo cáo Social cùng kỳ.

| Khoản | 18–24/10 | 11–17/10 | Route |
|---|---:|---:|---|
| ME Booking | 7.555.555 (một khoản ngày 20/10) | 6.833.336 | Social Leader — dữ liệu bài đăng có ở `Reports/Social/vn_social_all_20261027_weekly-performance_2026-10-18_2026-10-24.md`; chưa gắn được khoản booking vào bài nào (không có bảng booking/KOL của 4E) |
| ME Branding | 1.000.000 | 981.000 | Social Leader — xem báo cáo Social cùng kỳ |
| ME Ads Non-Install | 698.094 | 423.401 | Meta `engagement_imc` (0 lượt cài); nhóm Brand/Engagement — Social Leader |

### 3.4 Funnel user mới VN (GA4, 27/10) — trong ngày đầu, 11–17/10 so với 18–24/10

Tên màn hình lấy từ tham số `firebase_screen` (khớp các tên `onb_*` của file event tracking; paywall thực tế là `paywall_pro`/`paywall_master`/`paywall_coupon`… chứ không phải `paywall_main`). Bước "thông báo" chỉ có ở iOS.

| Nền tảng | Tuần | User mới | Chọn ngôn ngữ | Chọn chủ đề | Thông báo | Vào Home | Thấy paywall | Mua (ngày đầu) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| iOS | 11–17/10 | 8.902 | 6.734 (75,6%) | 6.105 (68,6%) | 6.044 (67,9%) | 8.206 (92,2%) | 2.070 (23,3%) | 48 (0,54%) |
| iOS | 18–24/10 | 7.818 | 5.795 (74,1%) | 5.234 (66,9%) | 5.162 (66,0%) | 7.202 (92,1%) | 1.655 (21,2%) | 34 (0,43%) |
| Android | 11–17/10 | 5.743 | 4.648 (80,9%) | 4.013 (69,9%) | — | 4.203 (73,2%) | 1.067 (18,6%) | 11 (0,19%) |
| Android | 18–24/10 | 5.661 | 4.616 (81,5%) | 3.944 (69,7%) | — | 4.113 (72,7%) | 720 (12,7%) | 7 (0,12%) |

Theo nguồn (first-touch GA4) — chỉ ASA và Google Ads gắn được; cài từ TikTok/Meta trên iOS rơi vào `direct` vì không có định danh:

| Nền tảng | Nguồn | User mới 11–17 → 18–24/10 | Thấy paywall | Mua |
|---|---|---:|---:|---:|
| iOS | Apple Search | 1.973 → 1.824 (−7,6%) | 29,9% → 28,5% | 22 → 14 |
| iOS | direct (gồm organic + TikTok + Meta) | 6.526 → 5.973 (−8,5%) | 21,4% → 18,9% | 26 → 20 |
| iOS | google / cpc | 347 → 13 | 20,7% → 7,7% | 0 → 0 |
| Android | google / cpc | 3.469 → 3.418 (−1,5%) | 20,6% → 13,6% | 5 → 2 |
| Android | google-play organic | 1.769 → 1.779 (+0,6%) | 17,3% → 13,0% | 5 → 5 |
| Android | direct | 504 → 464 | 8,9% → 5,2% | 1 → 0 |

Đọc kết quả:
- **Onboarding không đổi** ở cả hai nền tảng và mọi nguồn; chỗ thay đổi là sau onboarding.
- **Android:** tỉ lệ thấy paywall giảm ở cả ba nguồn cùng lúc (cpc, organic, direct) trong khi lượng user mới gần như đi ngang → thay đổi ở phía sản phẩm/điều kiện hiện paywall, không phải chất lượng kênh. Chưa kiểm được: bản phát hành nào lên tuần 18–24/10 (chưa có lịch phát hành Android).
- **iOS:** giảm user mới 1.084 (từ 8.902 xuống 7.818): direct −553, google/cpc −334 (campaign Google Ads iOS gần như dừng), Apple Search −149, nguồn khác −48.
- **Màn `paywall_pro` có đỉnh người xem 14–16/10 và 20/10** (iOS 990–1.363 người/ngày so với ~500; Android 638–765 so với ~180) mà số người mua không tăng theo → tuần 11–17/10 có nhiều lượt xem paywall hơn tuần sau, chưa rõ lý do (chưa có lịch sale/push của 4E).
- **Giới hạn:** số người mua ngày đầu chỉ 34–48 (iOS) và 7–11 (Android) nên chênh lệch chưa đủ để kết luận. Sự kiện `purchase` của GA4 (người dùng có mua, mọi user) iOS đi ngang 93 → 95 trong khi Số đơn Power BI iOS 70 → 53 — hai nguồn đo khác nhau, chưa đối chiếu được.

### 3.5 Thị trường ngoài VN

VN = 117,2M / 121,9M Re (96,2%). Các thị trường còn lại tổng 4,7M (JP 1,57M, US 1,47M, Other 1,20M); không có chi phí quảng cáo riêng — không phân tích.

---

## 4. Note

- **Phương pháp:** phân rã Re = IAP + Admob + Web; iOS tách `User × CR × ARPPU`; kiểm lại tổng ME từ các thành phần (khớp từng đồng); so PoP cùng 7 ngày; không có YoY.
- **Dữ liệu thiếu ngày 24/10:** BI chưa có số User tổng/New/Organic của Android VN ngày 24/10 (ô trống; User Organic hiện −728 do nguồn tính Tổng − Ads). Vì vậy mọi so sánh User tổng/Organic dùng 6 ngày; số liệu Re, IAP, Web, Số đơn đã đủ 7 ngày.
- **FO của BI không dùng:** FO VN nhảy từ ~440/ngày lên ~1.800/ngày từ 20/10 (×4,2). GA4 first_open VN đi ngang (khoảng 1.700–2.100/ngày cả hai tuần) nên bước nhảy nằm ở nguồn FO của BI, không phải lượng người dùng mới. GA4 first_open VN: 14.652 → 13.483 (−8,0%; iOS −12,2%, Android −1,5%).
- **Chi phí ads trong BI cao hơn chi 3 kênh:** ME Ads Install iOS (51,3M) = 1,17× tổng chi ASA + Meta + TikTok của 4E (43,8M); tuần trước cũng 1,18× → phần chênh ổn định, không phải khoản chi mới nhưng chưa biết thành phần (thuế, phí hay nguồn khác). ME Ads Install Android 11,0M/tuần không có dữ liệu kênh nào trên đĩa (Google Ads của 4E chưa kéo được).
- **Google Ads (đã xác định từ GA4):** Android có 3.410–3.470 user mới/tuần từ `google / cpc` (≈60% user mới Android) nên ME Ads Install Android 11,0M/tuần rất có thể là Google Ads — dữ liệu chi của 4E chưa kéo được (khoá chỉ có ở máy khác). Đây là kênh trả phí lớn thứ ba chưa có trong báo cáo.
- **Giới hạn kết luận:** số đơn iOS 53–70/tuần, Android 8–9/tuần — mẫu nhỏ; CR iOS −11,6% chưa gắn được kênh nào. KPI/target của 4E chưa khai trong repo nên không có cột "Đạt KPI".
- **Hạn chế đã biết:** tỷ giá USD→VND dùng 25.827,67 (17/10) cho phần ASA; Meta chưa có đối chiếu độ phủ theo ngày trong sổ (bước kéo tổng hợp thất bại), nhưng số khớp tuyệt đối với truy vấn trực tiếp tài khoản.
- **Journey Health Review (Giai đoạn 3):** chưa chạy — chưa đến kỳ tháng, D1/D7 từ Product Performance trống (funnel ngày đầu đã dựng ở 3.5).
