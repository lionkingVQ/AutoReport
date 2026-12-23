# BÁO CÁO KINH DOANH & MKT — 4English, 01/10–25/10/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-10-28
**Yêu cầu bởi:** Leader MKT - AnhDH
**Phân tích bởi:** leader-mkt (Giai đoạn 1 + 2; số liệu UA và Social tổng hợp trực tiếp từ dữ liệu trên đĩa, không qua workflow fan-out)
**Period so sánh:** PoP 01/09–25/09 (cùng 25 ngày) | YoY: không có (Business Metrics của 4E bắt đầu từ 01/10/2025, kỳ 01–25/10/2025 chưa đủ kênh để so)
**Nguồn dữ liệu:** `Raw Data/Business Metrics/2026/` (Power BI, hạt ngày, kéo lại 28/10, khớp tổng cấp dự án 2/2 tháng) · `Raw Data/UA/Paid Ads/Cleaned/paid_ads_4E_all_cleaned.csv` (ASA, Google Ads, TikTok) · `Raw Data/UA/Paid Ads/Meta/meta_placement_daily_4E_*.csv` · `Raw Data/Social Data/4E_social_organic_posts_2026-10-11_2026-10-25.csv` · `Audited/social/social_posts_labeled_4E_2026-07-30_2026-10-21.csv` · `Raw Data/GA4/ga4_monet_events_daily_4E_2026-09-01_2026-10-25.csv` (GA4 `analytics_542106971`, người dùng/ngày theo sự kiện, kéo 28/10)
**Scope:** Re = IAP + Admob + Web (phạm vi `all` theo `revenue-scope.md`); chi phí = 7 khoản (ME Ads Install, Non-Install, Thuế, Booking, Branding, Tool, Lương NS). Mọi thị trường × nền tảng; VN chiếm 94,6% Re kỳ này. Cột `Transfer` = `Web`, không cộng hai lần. Me/Re hiển thị theo `Me/Re_NoAdmob` (mặc định của danh mục) kèm Me/Re.

---

## 0. Chốt

- **Tình hình:** Re 427,3M VND (+9,0% PoP); Net Profit 76,6M → 107,6M (+40,5%); Me/Re_NoAdmob 80,1% → 74,4% (−5,7 ppt).
- **Nguyên nhân chính:** IAP +29,7M (84% mức tăng Re), riêng VN iOS +25,2M: CR +32,2%, ARPPU +13,3%, User −13,2% (đo 01–23/10). GA4: tỉ lệ user bấm `upgrade_click` nhảy từ ~1% lên 4–9% kể từ bản iOS 10.0.51 (05/10).
- **Cần quyết:** (1) siết/ngưng TikTok `oct8.26` + Meta `oct9.26` (CPI 29.566đ và 24.652đ so với CPI ASA 10.662đ); (2) xác nhận việc ASA giảm chi 32% là chủ đích; (3) giữ và nhân rộng lối vào nâng cấp của bản 10.0.51 — CR iOS tăng sau bản này.
- **Rủi ro lớn nhất:** Me/Re kỳ này là mức sàn — ME Booking và ME Branding tháng 10 chưa có số trong Power BI (tháng 9 cùng kỳ: 9,2M + 1,2M); User/CR của 24–25/10 chưa về BI.

---

## 1. Executive Summary

### VN iOS

| Priority | Vấn đề | Root cause (đã kiểm) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | CPI quảng cáo mới (Meta, TikTok) cao gấp 2,3–2,8 lần ASA: Meta `oct9.26` 24.652đ (659 cài), TikTok `oct8.26` 29.566đ (575 cài); hai campaign tốn 33,2M = 18% chi iOS | Đã kiểm: CPI Ads iOS 10.229đ → 11.719đ (+14,6%) khi tỉ trọng chi chuyển từ ASA (CPI 10.662đ) sang Meta/TikTok. Hai campaign này cùng bắt đầu 8–9/10 | Tắt/giảm `oct9.26` và `oct8.26`; dồn ngân sách về `broad` ASA (CPI 11.845đ) và TikTok `#IOS` (CPI 9.912đ) | CPI Ads iOS ↓ về ≤10.500đ; User Ads iOS ↑ |
| P2 | User Ads iOS 01–23/10 giảm 16,5% (17.359 → 14.494) | Đã kiểm: ASA chi −32,2%, cài −26,8% (11.804 → 8.639). Meta và TikTok cộng thêm ~19M chi nhưng không bù đủ số cài | Xác nhận ASA giảm chi có chủ đích không; nếu không, nâng lại `broad` và `exact2` | Cài ASA ↑ về ≥11.000/kỳ 25 ngày |
| P2 | CR iOS 0,58% → 0,77% (+32%), ARPPU 407K → 461K (+13%) ⇒ IAP +30,1% | Đã kiểm bằng GA4 (iOS, user-ngày): `upgrade_click` 1.940 → 6.931 (+257%) trong khi `first_open` −26,5%. Tỉ lệ user có `upgrade_click` theo bản app: 10.0.47–10.0.50 ~0,9–1,5% → 10.0.51 (từ 05/10) 5,5% → 10.1.1 (từ 10/10) 9,5%. Đơn BI tăng từ 08/10 (10,4 đơn/ngày 10–19/10 so với 6,5 tháng 9). `coupon_success` 612 → 883 (+44%), `in_app_purchase` 134 → 151 (+12,7%). Không phải do tần suất bài DAILY50 (21 bài tháng 9 vs 13 bài 01–21/10). Chưa kiểm được: nội dung thay đổi của bản 10.0.51 (changelog bản phát hành) | Giữ lối vào nâng cấp của 10.0.51/10.1.x; hỏi Product xác nhận thay đổi trong 10.0.51 để nhân rộng sang Android | CR iOS giữ ≥0,75% (hiện 6,2 đơn/ngày từ 20/10 so với 10,4 đơn/ngày 10–19/10) |

### VN Android

| Priority | Vấn đề | Root cause (đã kiểm) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P2 | Google Ads Android CPI 1.671đ → 1.981đ (+18,6%) với chi +13,4% (33,5M → 37,9M), cài −4,4% | Đã kiểm: toàn bộ chi Android trong BI (37,96M) là Google Ads; User Ads Android −4,3%, Organic −29,5% | Giữ ngân sách, rà nhóm quảng cáo/mạng hiển thị có CPI tăng (dữ liệu `google_ads_adgroup_network_daily` có từ 26/09) | CPI Android ↓ về ≤1.700đ |
| P3 | Re Android 14,1M → 13,7M (−2,9%); 26 đơn (so 30) | Đã kiểm: Admob +19,6%, IAP −5,5%; mẫu đơn nhỏ (26–30/kỳ) | Giữ trạng thái | — |

### VN Web

| Priority | Vấn đề | Root cause (đã kiểm) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P2 | Re Web 289,1M → 294,6M (+1,9%), đơn 526 → 516 (−1,9%); chiếm 69% Re kỳ này | Đã kiểm: ARPPU Web 549.570đ → 570.860đ (+3,9%) bù số đơn giảm. Chưa kiểm được lưu lượng/kênh Web: không có dữ liệu kênh Web 4E trên đĩa (nguồn: web analytics + Google Ads chuyển khoản) | Nối dữ liệu kênh Web trước khi đề xuất hành động Marketing cho Web | Số đơn Web ↑ về ≥21/ngày (hiện 20,6) |

### Thị trường khác (US, JP, DE, FR, Other)

| Priority | Vấn đề | Root cause (đã kiểm) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P3 | Re 17,8M → 23,3M (+30,3%); đơn 33 → 43 | Đã kiểm: 100% User Organic (không có chi quảng cáo ở các thị trường này); chiếm 5,4% Re | Không có hành động Marketing; theo dõi | — |

### Hành động hợp nhất (xếp theo trọng số Δ)

| # | Priority | Market × Platform | Action | Metric + Target | Trọng số | Owner/Dept |
|---|:---:|---|---|---|---:|---|
| 1 | P1 | VN iOS | Tắt/giảm Meta `oct9.26` và TikTok `oct8.26`; dồn về ASA `broad` + TikTok `#IOS` | CPI Ads iOS ↓ 11.719đ → ≤10.500đ | 33,2M chi (18% chi iOS) | UA Leader |
| 2 | P2 | VN iOS | Xác nhận ASA giảm chi 135,9M → 92,1M có chủ đích không; nếu không, nâng lại `broad`/`exact2` | Cài ASA ↑ ≥11.000/kỳ | User Ads iOS −2.865 | UA Leader |
| 3 | P2 | VN iOS + Android | Lấy changelog bản 10.0.51 / 10.1.0 / 10.1.1 từ Product; nhân rộng lối vào nâng cấp sang Android (`upgrade_click` Android +143%, đơn Android không tăng) | CR iOS ≥0,75% sau 20/10; CR Android ↑ từ 0,10% | IAP iOS +25,2M (71% Δ Re) | Performance Leader |
| 4 | P2 | VN Android | Rà nhóm quảng cáo Google Ads Android có CPI tăng | CPI ↓ ≤1.700đ | +4,5M chi/kỳ | UA Leader |
| 5 | P2 | VN Web | Nối dữ liệu kênh Web (chiếm 69% Re) | Có dữ liệu kênh để xét hành động | 294,6M Re | Leader MKT |
| 6 | P3 | Toàn sản phẩm | Nhập ME Booking + ME Branding tháng 10 vào Power BI để chốt Me/Re | Me/Re_NoAdmob kỳ 01–25/10 chính thức | 74,4% là mức sàn | Leader MKT |

---

## 2. Bảng số tổng (Headline Metrics)

### 2.1 Doanh thu và chi phí — toàn sản phẩm, 01–25/10 so với 01–25/09 (VND)

| Chỉ số | 01–25/09 | 01–25/10 | PoP |
|---|---:|---:|---:|
| **Re** | 391.861.943 | 427.294.484 | +9,0% |
| IAP | 95.307.895 | 124.975.053 | +31,1% |
| Admob | 7.480.048 | 7.755.432 | +3,7% |
| Web | 289.074.000 | 294.564.000 | +1,9% |
| Số đơn (IAP + Web) | 751 | 782 | +4,1% |
| ME Ads Install | 224.337.425 | 222.672.252 | −0,7% |
| ME Ads Non-Install | 0 | 1.231.142 | — |
| Thuế | 17.138.273 | 15.848.338 | −7,5% |
| ME Booking | 9.166.670 | 0 (chưa có số) | — |
| ME Branding | 1.200.000 | 0 (chưa có số) | — |
| ME Tool | 0 | 0 | — |
| Lương NS | 55.979.918 | 72.194.854 | +29,0% |
| **ME Tổng (7 khoản)** | 307.822.287 | 311.946.587 | +1,3% |
| **Me/Re** | 78,6% | 73,0% | −5,6 ppt |
| **Me/Re_NoAdmob** | 80,1% | 74,4% | −5,7 ppt |
| **Net Profit** (Re − Admob − ME) | 76.559.608 | 107.592.466 | +40,5% |

Đánh giá 3 chiều: Me/Re_NoAdmob ↓, Net Profit ↑, doanh thu mỗi lượt cài ↑ ⇒ tăng trưởng hiệu quả, có điều kiện: Booking/Branding tháng 10 chưa nhập; nếu nhập đủ theo mức tháng 9 (11,1M cùng kỳ) thì Me/Re_NoAdmob khoảng 77%, vẫn thấp hơn kỳ trước.

### 2.2 Phân rã Δ Re (+35,4M) theo nguồn

| Nguồn | Δ Re (VND) | % của Δ Re |
|---|---:|---:|
| IAP VN iOS | +25.173.710 | 71% |
| Web VN | +5.490.000 | 15% |
| IAP thị trường khác (US, JP, DE, FR, Other) | +5.187.898 | 15% |
| IAP VN Android | −694.450 | −2% |
| Admob (mọi nơi) | +275.384 | 1% |

### 2.3 Người dùng, CR, ARPPU — 01–23/10 so với 01–23/09 (24–25/10 chưa có User trên BI, chỉ so ngày đủ dữ liệu)

| Nền tảng VN | Chỉ số | 01–23/09 | 01–23/10 | PoP |
|---|---|---:|---:|---:|
| iOS | User tổng | 26.729 | 23.212 | −13,2% |
| iOS | User Ads | 17.359 | 14.494 | −16,5% |
| iOS | User Organic | 9.370 | 8.718 | −7,0% |
| iOS | Số đơn | 155 | 178 | +14,8% |
| iOS | CR | 0,580% | 0,767% | +32,2% |
| iOS | ARPPU (IAP/đơn) | 407.106 | 461.077 | +13,3% |
| iOS | IAP | 63.101.403 | 82.071.664 | +30,1% |
| iOS | CPI Ads | 10.229 | 11.719 | +14,6% |
| Android | User tổng | 27.479 | 25.832 | −6,0% |
| Android | User Ads | 18.720 | 17.604 | −6,0% |
| Android | User Organic | 8.759 | 8.228 | −6,1% |
| Android | Số đơn | 25 | 26 | +4,0% |
| Android | CR | 0,091% | 0,101% | +10,6% |
| Android | ARPPU (IAP/đơn) | 419.050 | 439.842 | +5,0% |
| Android | CPI Ads | 1.651 | 1.979 | +19,9% |

Phân rã IAP iOS (01–23/10): User ×0,868 · CR ×1,322 · ARPPU ×1,133 = ×1,300 (khớp +30,1%).

### 2.4 Re theo tuần (toàn sản phẩm)

| Tuần | Re | IAP | Web | Số đơn | ME Ads Install |
|---|---:|---:|---:|---:|---:|
| 01–07/10 | 105.214.722 | 27.183.787 | 75.731.000 | 196 | 62.127.964 |
| 08–14/10 | 122.894.071 | 38.956.097 | 81.708.000 | 229 | 62.195.220 |
| 15–21/10 | 138.949.697 | 41.616.089 | 95.147.000 | 248 | 62.508.719 |
| 22–25/10 (4 ngày) | 60.235.994 | 17.219.080 | 41.978.000 | 109 | 35.840.349 |

Chi ME Ads Install gần như phẳng (~8,9M/ngày); Re tuần tăng 01–07 → 15–21/10 (+32%), ngày 22–25/10 trung bình 15,1M/ngày (so 19,8M/ngày tuần 15–21/10).

---

## 3. Detail — Paid Ads theo kênh (01–25/10 so với 01–25/09, VND)

| Kênh × nền tảng | Chi 09 | Chi 10 | Δ chi | Cài 09 | Cài 10 | CPI 09 | CPI 10 | Δ CPI |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Apple Search Ads (iOS) | 135.852.684 | 92.110.546 | −32,2% | 11.804 | 8.639 | 11.509 | 10.662 | −7,4% |
| Google Ads Android | 33.466.671 | 37.946.857 | +13,4% | 20.022 | 19.151 | 1.671 | 1.981 | +18,6% |
| Google Ads iOS | 19.488.023 | 27.458.505 | +40,9% | 3.156 | 2.965 | 6.175 | 9.261 | +50,0% |
| TikTok (iOS) | 15.035.544 | 28.686.618 | +90,8% | 1.896 | 1.754 | 7.930 | 16.355 | +106,3% |
| Meta (iOS, campaign cài) | 19.240.127 | 35.514.110 | +84,6% | 1.785 | 2.330 | 10.779 | 15.241 | +41,4% |
| **Tổng** | **223.083.049** | **221.716.636** | −0,6% | **38.663** | **34.839** | **5.770** | **6.364** | +10,3% |

Chi tiết campaign đáng chú ý (01–25/10):

| Kênh | Campaign | Chi | Cài | CPI |
|---|---|---:|---:|---:|
| TikTok | `VN_4E_tiennt_iOS_install_oct8.26` | 17.000.494 | 575 | 29.566 |
| TikTok | `VN_4E_tiennt_install#IOS` | 11.686.124 | 1.179 | 9.912 |
| Meta | `VN_4E_tiennt_iOS_install_oct9.26` | 16.245.428 | 659 | 24.652 |
| Meta | `VN_4E_ngant_install_ios` | 19.268.682 | 1.671 | 11.532 |
| ASA | `install_broad` | 28.960.792 | 2.445 | 11.845 |
| ASA | `install_exact2` | 20.518.884 | 1.033 | 19.863 |
| ASA | `install_exact3` (mới, tháng 9 không có) | 17.068.049 | 722 | 23.640 |
| ASA | `brand` | 7.899.881 | 3.136 | 2.519 |
| Google Ads | `FO# andr` | 37.946.857 | 19.151 | 1.981 |
| Google Ads | `FO# IOS` | 27.458.505 | 2.965 | 9.261 |

Đối chiếu với BI: tổng chi các kênh 221,7M so với ME Ads Install + Non-Install 223,9M (lệch −1,0%); tổng cài các kênh 34.839 so với User Ads của BI 34.630 (lệch +0,6%). Kỳ 01–25/09: 223,1M so với 224,3M (−0,6%); 38.663 so với 38.639 (+0,1%).

## 3.1 Social (Facebook + Instagram, VN)

| Chỉ số | 01–25/09 | 01–25/10 |
|---|---:|---:|
| Số bài đăng | 58 (FB 52, IG 6) | 57 (đã gộp 48 bài 01–21/10 và 9 bài 22–25/10) |
| Nhóm bài 01–21/10 so với 01–25/09 | GT 39 · KT 10 · SP 9 | GT 11 · KT 20 · SP 16 · X 1 |
| Bài có mã DAILY50 | 21 (đầu tiên 10/09) | 13 (01–21/10) |
| Reach (kỳ 11–25/10, 32 bài) | không có (bảng đã gán nhãn không có cột reach) | 258.368 (11–17/10: 105.815; 18–25/10: 152.553) |
| Tương tác (kỳ 11–25/10) | không có | 4.532 |

Mix bài chuyển từ giải trí (GT 67% → 23%) sang kiến thức/sản phẩm (KT + SP 33% → 75%). Reach 11–25/10 trên Facebook 257.387 từ 28 bài. Chưa ghép được reach với User mới: không có dữ liệu cài theo nguồn organic từng bài.

---

## 4. Note

- **Me/Re là mức sàn:** `ME Booking` và `ME Branding` tháng 10 bằng 0 trong Power BI ở tất cả các ngày; tháng 9 cả tháng có 13,7M và 2,0M. Lương NS tháng 10 tính theo ngày (2,888M/ngày) cao hơn tháng 9 (2,239M/ngày), nên Me/Re không so được dòng-theo-dòng.
- **User/CR/ARPU của 24–25/10 chưa về BI** (User tổng 24/10 = 950 so với ~2.100 các ngày trước; 25/10 = 0). Mọi số User, CR, CPI, ARPPU dùng cửa sổ 01–23/10 so với 01–23/09; Re, đơn, chi phí dùng 01–25.
- **Web 69% Re, không có dữ liệu kênh**; mọi so sánh Web chỉ ở cấp Re/đơn.
- **GA4 kéo được sau khi đổi project tính phí của 4E sang `dotted-axle-442507-n7`** (trước đó dùng `mazii-mkt` — chung với MA — bị hết hạn mức). Phễu `ga4_monet_funnel` chưa có khai báo sự kiện cho 4E (trả toàn số 0), nên số GA4 trong báo cáo lấy trực tiếp từ các sự kiện `upgrade_click`, `paywall_coupon*`, `flashsale_badge_*`, `purchase`, `in_app_purchase`, `first_open`. Đếm theo user-ngày (user duy nhất mỗi ngày, cộng các ngày), mọi thị trường; GA4 `purchase` không khớp 1–1 với `Số đơn` BI. Tương quan ngày iOS 01/09–25/10: `upgrade_click` với đơn BI r = 0,42 (cao nhất trong các sự kiện đo).
- **Nhãn nền tảng của TikTok trong file Cleaned không ổn định** (cùng campaign `#IOS` tháng 9 nhãn Android, tháng 10 nhãn iOS); đã dùng BI (toàn bộ TikTok thuộc iOS, khớp tổng ME Ads Install iOS 184,7M so với 184,3M cộng kênh) và gộp TikTok thành một dòng.
- **Google Ads conversions = chuyển đổi theo cấu hình campaign (tên `FO`)**, chưa đối chiếu với install MMP/ASA; CPI Google đặt cạnh kênh khác chỉ để tham khảo (tổng cài các kênh vẫn khớp User Ads của BI ±0,6%).
- **Meta Android/engagement:** campaign `VN_4E_tiennt_engagement_imc` chi 1,23M (không phải cài) nằm ở `ME Ads Non-Install`, đã tách khỏi CPI.
- **Social:** reach chỉ có từ 11/10 (bảng Graph API đã kéo); bảng đã gán nhãn nhóm bài không có cột reach nên không so được với tháng 9.
- **Phương pháp:** phân rã Δ Re theo nguồn, phân rã IAP = User × CR × ARPPU, đối chiếu chi/cài theo kênh với BI; GA4: so tỉ lệ `upgrade_click` theo bản app (`app_info.version`) 01–12/10 và tổng sự kiện 01–25/10 so với 01–25/09.
