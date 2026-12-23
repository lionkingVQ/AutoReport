# [BÁO CÁO TỔNG KẾT THÁNG] — Artasy tháng 10/2026 so với tháng 9: User Ads · User Organic · User behavior

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-02 (cập nhật 2026-11-03)
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** Claude (khung rút gọn do người yêu cầu chốt 02–03/11/2026: 1 User Ads → 2 User Organic → 3 User behavior → 4 Nhận xét và next action; chưa qua The Evil)
**Period so sánh:** PoP — T10 = 01–31/10/2026 so với T9 = 01–30/09/2026 | YoY: không có (AA ra mắt 2026). Ngoại lệ ghi tại bảng: hành vi in-app theo cùng 28 ngày (04–31/10 so với 03–30/09); App Store Connect 19–30/09 so với 01–12/10.
**Nguồn dữ liệu:** `products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_fb_cleaned.csv`, `paid_ads_AA_tiktok_cleaned.csv` · `.../AppLovin/applovin_campaign_daily_usd_AA.csv` · `.../Cleaned/asa_campaign_daily_usd_AA_2026-08-01_2026-10-25.csv` · `.../Google Ads/google_ads_campaign_daily_*` (đến 23/10) · GA4 BigQuery (truy vấn 02/11, khai ở `config/bq_query_registry.json`): `GA4/adhoc/ga4_fo_country_daily_…`, `ga4_fo_source_daily_…`, `ga4_fo_uac_country_daily_…`, `ga4_behavior_usios_vs_app_monthly_AA_2026-09-03_2026-10-31.csv` · `UA/ASO/App Store Connect/{Impression,ProductPageView,Install}/*_api_ongoing_2026-09-01_2026-10-18.csv` · `Business Metrics/ASC Sales`, `Play Sales` (User tổng, Re)
**Scope:** Mọi thị trường, Android + iOS, tiền VND. Install của network là số tổng (TikTok = cột `conversion`). "User tổng" = cài mới GA4 (`first_open`). User Ads = Install Meta + TikTok + AppLovin + ASA + user GA4 `google / cpc` (UAC); User Organic = User tổng − User Ads (phần dư).

---

## 1. User Ads

### 1.1 Tổng quan

| Chỉ số | T9 (01–30/09) | T10 (01–31/10) | Thay đổi |
|---|---:|---:|---:|
| **Tổng Spend (tất cả kênh)** | 100.924.433 | 97.243.770 | −3,6% |
| **Tổng Install (User Ads)** | 4.731 | 4.265 | −9,8% |
| **CPI tổng (tất cả kênh)** | 21.333 | 22.800 | +6,9% |
| **CPI ads (3 network: Meta, TikTok, AppLovin)** | 78.798 | 38.092 | −51,7% |
| **CPI US (3 network)** | 88.487 | 41.297 | −53,3% |
| **Revenue (tất cả nền tảng)** | 154.007.745 | 206.131.312 | +33,8% |
| **Revenue US** | 92.712.361 | 126.382.779 | +36,3% |

Tổng Install giảm 466: 3 network +1.649, UAC −1.667, ASA −448. CPI tổng tăng vì user UAC (CPI 1.162–2.542) và ASA (CPI 56.290) được thay bằng Install Meta, TikTok, AppLovin (CPI 30.440–74.804).

### 1.2 US — từng network (chỉ còn camp US đang chạy)

Trạng thái kiểm 02/11: Meta 4 camp ACTIVE, TikTok 2 camp ENABLE, AppLovin 1 camp (3 nhóm). Số T10 kèm % thay đổi so với T9; AppLovin T9 không chạy. cr = Install ÷ click; CPM = chi ÷ hiển thị × 1.000.

| US · Network | Spend (VND) | CPI (VND) | CPM (VND) | CTR | cr | Install | Revenue US (VND) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Meta** | 40.395.637 (+174,1%) | 44.197 (−1,9%) | 201.719 (+12,4%) | 1,99% (+6,9%) | 22,92% (+7,2%) | 914 (+179,5%) | — |
| **TikTok** | 28.085.553 (−31,4%) | 29.317 (−78,4%) | 99.557 (−60,0%) | 0,93% (−56,3%) | 36,44% (+322,8%) | 958 (+217,2%) | — |
| **AppLovin** | 17.912.808 (mới chạy) | 81.422 | 1.559.263 | 90,02% | 2,13% | 220 | — |
| **US · 3 network** | 86.393.998 (+55,2%) | 41.297 (−53,3%) | — | — | — | 2.092 (+232,6%) | 126.382.779 (+36,3%) |

Revenue US là doanh thu của người dùng ở US (mọi nguồn, gồm cả Organic), không tách được theo network.

AppLovin ghi mỗi lượt hiển thị gần như là một click (CTR ≈ 90%), nên không cộng CTR, cr của AppLovin với Meta, TikTok.

![CPI US theo network](assets/chart_cpi_us.png)

![Spend và Revenue US theo tuần](assets/chart_us_week_rev.png)

Revenue US = Developer Proceeds App Store Connect + Google Play (Item Price × 0,85) của người dùng ở US, quy VND theo tỷ giá ngày.

### 1.3 Ngoài US

Mọi camp ngoài US đã dừng (Meta ID/CA/GB/AU/SG, TikTok CA/GB/AU/SG, AppLovin CA/GB/AU/IE, UAC ID/VN, ASA); 3 network chi ngoài US 11,32 → 8,80 triệu VND, Install 221 → 407, CPI 51.222 → 21.617.

### 1.4 Chỉ số nào làm Install US tăng/giảm

Install = Spend ÷ CPM × 1.000 × CTR × cr. Cách tính: giữ lần lượt từng chỉ số đổi theo thứ tự Chi → CPM → CTR → cr; mỗi bước là số Install tăng/giảm thêm so với bước trước, % là so với Install T9. Mọi thay đổi của CTR, cr tính theo % tương đối (CTR 1,86% → 1,99% là +6,9%).

| Network | Install T9 | Chi | CPM | CTR | cr | Install T10 |
|---|---:|---:|---:|---:|---:|---:|
| **Meta US** — thay đổi chỉ số | 327 | +174,1% | +12,4% | +6,9% | +7,2% | 914 |
| — Install tăng/giảm thêm | | +569 (+174,1%) | −99 (−30,3%) | +55 (+16,9%) | +62 (+18,9%) | +587 (+179,5%) |
| **TikTok US** — thay đổi chỉ số | 302 | −31,4% | −60,0% | −56,3% | +322,8% | 958 |
| — Install tăng/giảm thêm | | −95 (−31,4%) | +311 (+103,1%) | −292 (−96,7%) | +731 (+242,2%) | +656 (+217,2%) |
| **AppLovin US** | 0 | mới chạy từ 14/10 | | | | 220 |

---

## 2. User Organic

### 2.1 User Organic tổng, tách iOS và Android

| Chỉ số | T9 | T10 | Thay đổi |
|---|---:|---:|---:|
| **User Organic (phần dư)** | **14.306** | **13.725** | **−581 (−4,1%)** |
| — Organic Android | 4.703 | 4.244 | −459 (−9,8%) |
| — Organic iOS | 9.603 | 9.481 | −122 (−1,3%) |

User tổng 19.037 → 17.990 (−5,5%), trong đó User Ads 4.731 → 4.265.

### 2.2 iOS: từng nguồn

GA4 iOS: `(direct)` / `(none)` 10.202 → 10.810 (+608), cùng 28 ngày (03–30/09 so với 04–31/10). iOS không trả nguồn quảng cáo về GA4 nên `(direct)` gồm cả user Meta, TikTok, AppLovin, ASA.

| Nguồn App Store (19–30/09 so với 01–12/10) | Chỉ số | T9 | T10 | Δ% |
|---|---|---:|---:|---:|
| Tìm kiếm App Store | Impression | 27.650 | 21.971 | −20,5% |
|  | Product Page View | 518 | 397 | −23,4% |
|  | Install | 796 | 782 | −1,8% |
| Duyệt App Store | Impression | 1.246 | 1.063 | −14,7% |
|  | Product Page View | 142 | 174 | +22,5% |
| Giới thiệu từ app/web khác (AppReferrer) | Product Page View | 1.110 | 1.742 | +57,0% |
|  | Install | 229 | 461 | +101,3% |

### 2.3 Nguồn nào làm User Organic iOS tăng/giảm

- **iOS −122 gộp hai chiều ngược nhau:** Install từ tìm kiếm App Store đi ngang (−1,8%) dù Impression −20,5%; AppReferrer +101,3% (229 → 461) cùng thời điểm Meta, TikTok, AppLovin tăng chi (tương quan, chưa kết luận nhân quả); `(direct)` +608 gồm user quảng cáo nên không tách được Organic iOS.
- **Việt Nam iOS +342 (450 → 792) là nhóm không rõ nguồn:** `(direct)`, không campaign, xong onboarding 18,3%.

---

## 3. User behavior in app

US iOS và toàn app, T10 = 04–31/10 so với T9 = 03–30/09 (cùng 28 ngày), GA4. Thay đổi tính theo % tương đối so với T9.

| Chỉ số | US · iOS T10 | Thay đổi | Toàn app T10 | Thay đổi |
|---|---:|---:|---:|---:|
| Retention D1 | 20,2% (n=4.375) | −13,7% | 21,5% (n=15.480) | −9,0% |
| Retention D3 | 7,4% (n=4.058) | −14,4% | 7,8% (n=14.553) | −7,8% |
| Kích hoạt ngày 0 (vào màn tô) | 74,7% (n=4.533) | −2,6% | 72,6% (n=15.904) | −3,3% |
| Event / user | 587,9 | −4,1% | 419,7 | −11,0% |
| Session / user | 1,28 | −2,5% | 1,00 | −7,0% |
| Phút tương tác / user | 16,9 | −1,7% | 11,6 | −10,0% |
| Lượt tô xong / user | 2,25 | −5,9% | 1,70 | −8,2% |
| Thấy paywall (% user) | 89,0% | −0,2% | 81,3% | −5,3% |
| Mua / thấy paywall | 2,75% | −5,0% | 1,61% | +25,2% |
| Người dùng hoạt động TB/ngày | 422 | +15,8% | 2.037 | +3,9% |
| Cài mới | 4.533 | +22,8% | 15.904 | −11,9% |

Định nghĩa: D1/D3 theo ngày cài, "còn dùng" = có `session_start` đúng ngày d0+1/d0+3 (D1 cohort cài đến 30/10, D3 đến 28/10). Kích hoạt ngày 0 = cài mới có `color_fm_scr_view` cùng ngày. Event, session, phút, lượt tô xong (`color_fm_session_end`) chia theo user-ngày hoạt động. Thấy paywall = user có `paywall_scr_view` ÷ user hoạt động; mua = user có `paywall_payment_complete` ÷ user thấy paywall.

---

## 4. Nhận xét và next action

### 4.1 Nhận xét

- **User Ads:** chi −3,6%, Install −9,8%, CPI tổng +6,9% vì UAC và ASA đã tắt được thay bằng Install US qua Meta, TikTok, AppLovin; CPI ads 3 network −51,7% (US −53,3%). Revenue +33,8% (154,01 → 206,13 triệu VND), Revenue US +36,3% (92,71 → 126,38 triệu VND) trong khi Spend US 3 network +55,2%. Meta US +587 Install nhờ tăng chi (+174,1%, CPI −1,9%); TikTok US +656 Install nhờ cr (+322,8%) và CPM (−60,0%) dù CTR giảm 56,3%; AppLovin US +220 Install với CPI 81.422, gấp 1,8 lần Meta và 2,8 lần TikTok. Revenue US theo tuần cao nhất ở tuần 12/10 và 19/10 (35,5 và 35,6 triệu VND), trùng tuần AppLovin bắt đầu chạy (tương quan, chưa kết luận nhân quả).
- **User Organic:** −581 (−4,1%): Android −459, iOS −122. iOS: tìm kiếm App Store đi ngang (−1,8%) dù Impression −20,5%, AppReferrer +101,3%, Việt Nam +342 không rõ nguồn.
- **User behavior:** US iOS cài mới +22,8% nhưng D1 −13,7% (23,4% → 20,2%), D3 −14,4%, lượt tô xong/user −5,9%; toàn app event/user −11,0%, phút/user −10,0%.

### 4.2 Next action (chưa thực thi, chờ duyệt; chỉ nhắm camp đang chạy)

| Priority | Mảng | Network · camp (trạng thái) | Hành động | Lý do (chỉ số) | Metric kỳ vọng |
|:---:|---|---|---|---|---|
| P1 | User Ads | TikTok · `US_AA_ios_huonglnq_26/10`, `21/10` (ENABLE, 300.000/ngày mỗi camp) | Thay creative để kéo CTR (0,93%) lên ≥ 1,2% (+29%); giữ ngân sách, chưa tăng. | CTR −56,3% (2,13% → 0,93%) là chỉ số trừ nhiều Install nhất (−292, −96,7%); cr 36,44% đã cao. | CTR ≥ 1,2%; CPI ≤ 30.000 |
| P1 | User Ads | TikTok · `US_AA_ios_huonglnq_12/10` (đã tắt) | Bật lại để thêm Install US; đo lại sau 3 ngày. | CPI 22.881, 304 Install, thấp nhất trong các camp US. | CPI ≤ 25.000 sau 3 ngày chạy lại |
| P2 | User Ads | Meta · `US_AA_ios_anhdm_22/9` (ACTIVE, 400.000/ngày) | Chỉ chỉnh ngân sách/bật tắt: giữ nguyên, chưa tăng. | Chi ×8: CPI +53,6%, cr −23,6% (31,08% → 23,75%). | CPI ≤ 44.197 |
| P2 | User Ads | Meta · `US_AA_ios_huonglnq_26/10`, `_IGreel`, `Test creative_…_15/10` (ACTIVE) | Xem cấp ad/creative; tăng ngân sách ad có CPI ≤ 44.197, dừng ad CPI > 55.000. | CPI 49.388–55.043, cao hơn 44.197. | CPI ≤ 50.000 |
| P2 | User Ads | AppLovin · `US_AA_ios_huonglnq_19/10` (ACTIVE, ~7–8 USD/ngày mỗi nhóm) | Đổi creative để giảm CPM, CPI; không giảm ngân sách (đang dưới sàn 10 USD/ngày); chỉ tăng ngân sách khi CPI ≤ 60.000. | CPI 83.804; 20,0% chi cho 10,2% Install 3 network; CPM 1.559.263. | CPI ≤ 60.000 |
| P3 | User Ads | Camp ngoài US, UAC ID/VN, ASA (đã tắt) | Không bật lại; chỉ cân nhắc khi D1 cohort ≥ 22% và mua ≥ 1% lượt xem paywall. | Install ngoài US 407 nhưng Indonesia + Việt Nam chỉ 2,1% Re. | — |
| P1 | User Organic | iOS `(direct)` lẫn user quảng cáo | Gắn nguồn iOS bằng Singular + `ct`/`pt` của dynamic link; báo cáo Organic iOS chỉ dùng số đã trừ user quảng cáo. | `(direct)` +608 gồm user quảng cáo. | Có bảng User theo nguồn iOS × thị trường |
| P1 | User Organic | Việt Nam iOS +342 | Truy nguồn: App Store Connect AppReferrer lãnh thổ VN, Singular VN các ngày 04/10, 09/10, 14/10; nếu không thuộc campaign thì loại khỏi chỉ số chất lượng. | Nhóm xong onboarding 18,3%, không campaign. | Xác định nguồn trong 1 tuần |
| P2 | User Organic | Tìm kiếm App Store | Kiểm thứ hạng từ khoá chính; thử lại tiêu đề/phụ đề. | Impression −20,5%, Product Page View −23,4%. | Impression tìm kiếm ≥ mức T9 |
| P3 | User Organic | AppReferrer +101,3% | Đối chiếu AppReferrer theo ngày với lịch chi Meta, TikTok, AppLovin. | Cùng thời điểm tăng chi. | Có hoặc không có tương quan theo ngày |
| P1 | User behavior | US iOS: D1 −13,7%, lượt tô xong/user −5,9% | Tách D1 và lượt tô xong của user US iOS theo campaign/creative (Singular); giữ ngân sách camp US hiện tại, không tăng cho tới khi biết camp nào D1 thấp. | Cài mới +22,8% nhưng D1 23,4% → 20,2%. | D1 US iOS ≥ 22%; có bảng D1 theo campaign trong 1 tuần |

---

**Note**
- UAC có chi đến 23/10 (máy thiếu chìa Google Ads) trong khi user UAC tính đủ tháng; CPI UAC chỉ để tham khảo. Dòng Meta trùng trong `paid_ads_AA_fb_cleaned.csv` đã bỏ trước khi cộng.
- User Organic là phần dư; iOS Organic gồm user quảng cáo iOS không gắn nguồn. GA4 giữ bảng 60 ngày (mốc xa nhất 03/09). App Store Connect chỉ có phễu từ 19/09.
- Biểu đồ vẽ bằng `matplotlib`, PNG ở `assets/`; tuần 26/10 chỉ gồm 26–31/10.
