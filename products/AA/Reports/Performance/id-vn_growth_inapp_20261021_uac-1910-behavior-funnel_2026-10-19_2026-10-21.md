# Hành vi user UAC 19/10 — Funnel OB, thời gian tô màu, Paid user — ID × VN (Android)

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-10-21
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** per-growth (chạy trực tiếp từ GA4, chưa qua The Evil)
**Period so sánh:** Kỳ xét 19/10 → 21/10/2026 (đọc đến ~14h ngày 21/10) · so với camp ID cũ `ID_AA_and_anhdm_17/9 #2` (17/09–19/10, n=3.824) và Organic Play cùng thị trường (17/09–18/10) · YoY N/A (GA4 AA từ 14/05/2026)
**Nguồn dữ liệu:** GA4 `artasy-68fd4.analytics_479360879` (bảng ngày 17/09–20/10 + bảng intraday 21/10); Play Sales 10/2026 (đối chiếu đơn). Số theo user: `Raw Data/GA4/adhoc/ga4_vn_id_newuser_d0_funnel_AA_2026-09-17_2026-10-20.csv`; bảng tổng hợp: `Audited/ua/uac_vn_id_funnel_d0_2026-10-19_2026-10-21.csv`
**Scope:** User mới (first_open) Android gắn nhãn `google / cpc` + tên camp `ID_AA_and_huonglnq_19/10` hoặc `VN_AA_and_huonglnq_19/10`. Hành vi đo trong **ngày cài (D0, giờ VN)**. iOS ID/VN: 86 user mới trong kỳ, 0 user gắn UAC → không đưa vào.

---

## 0. Chốt

- **Tình hình:** UAC 19/10 mang về **360 user mới có nhãn** (ID 212, VN 148 — gần như trọn trong ngày 20/10) + 169 user Android chưa gắn nhãn của 21/10 (ước tính gần hết là UAC). **Paid user = 0** (0/360).
- **Hành vi:** ID hoàn tất ≥1 tranh **13,7%** (camp ID cũ 23,1%); người đã tô dành trung vị **5,8 phút** ngày đầu (camp cũ 9,3 phút). OB hoàn tất ID 82,5% / VN 88,5%.
- **Nguyên nhân (đã kiểm):** không phải do tỉ lệ máy phone; số liệu khớp mẫu giai đoạn học của camp ID cũ (ngày 17/9: 45,8% có tô → 65% sau ~1 tuần).
- **Cần quyết:** Giữ ngân sách thử, **chưa scale**; đọc lại cohort 22–24/10 với mốc tham chiếu bên dưới.
- **Rủi ro lớn nhất:** n nhỏ (ID 212, VN 148), chưa có chi phí/CPI của 2 camp (máy này không có chìa Google Ads), paid chỉ quan sát ≤1,6 ngày.

---

## 1. Executive Summary

### ID Android

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Hoàn tất ≥1 tranh 13,7% (KTC 9,7–19,0) so camp ID cũ 23,1%; có thao tác tô 54,7% so 63,1% | Likely: giai đoạn học của camp mới — camp cũ ngày 17/9 cũng 45,8% / 15,7% rồi lên 65% / 24,7% sau 3–9 ngày. Loại trừ máy phone: chuẩn hoá theo cơ cấu máy chỉ giải thích 0,5/8,4 điểm | Giữ ngân sách thử đến hết 24/10; nếu camp đang tối ưu theo cài đặt thuần → đổi sang sự kiện in-app (hoàn tất OB hoặc phiên tô), nếu đã tối ưu in-app → xem lại creative/đối tượng | Có thao tác tô ↑ ≥ 60%, hoàn tất tranh ↑ ≥ 20% (mức ổn định camp cũ) |
| P2 | OB: 87,1% người xem OB hoàn tất (camp cũ 92,5%); 44,3% gỡ app ngay ngày cài (camp cũ 38,8%) | Likely: cùng nguồn traffic học-chưa-xong; chưa tách được riêng bước nào | Theo dõi tỉ lệ này theo ngày cài 22–24/10 | OB hoàn tất ↑ ≥ 87% |
| P3 | Paid user 0/360; bấm Upgrade 17,1% số người thấy paywall (camp cũ 24,5%) | Không kết luận được: baseline camp cũ 3/3.824 (0,08%) → kỳ vọng 0,28 người cho 360 user | Không đổi gì; đo lại khi n ≥ 1.300 | Paid user (GA4 + Play Sales) |

### VN Android

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Hoàn tất ≥1 tranh 12,8% (KTC 8,4–19,2) vs Organic VN 26,9% (n=67); 52,0% gỡ app ngày cài (Organic VN 41,8%) | Assumption: cùng giai đoạn học như ID; baseline VN nhỏ nên chưa chắc | Đọc lại khi VN ≥ 400 user; so với Organic VN gộp 17/09–nay | Hoàn tất tranh ↑, gỡ app D0 ↓ |
| P2 | OB hoàn tất 88,5% (KTC 82,4–92,7), thấp hơn Organic VN 97,0% (n=67) | Chưa tách được: KTC chồng nhau | Như trên | OB hoàn tất ↑ ≥ 92% |
| P3 | Paid user 0/148; Upgrade 19,8% số người thấy paywall (Organic VN 20,0%) | Không có baseline paid VN cho UAC | Đo lại khi n lớn hơn | Paid user |

### Hành động hợp nhất

| # | Priority | Market × Platform | Action | Metric + mốc tham chiếu | Trọng số | Owner |
|---|:---:|---|---|---|---:|---|
| 1 | P1 | ID Android | Xác nhận camp đang tối ưu theo sự kiện nào (Google Ads UI); giữ ngân sách thử đến 24/10 | Có thao tác tô ≥ 60%, hoàn tất tranh ≥ 20% (mức ổn định camp ID cũ, không phải KPI đã duyệt) | 212 user (59% cohort có nhãn) | UA |
| 2 | P1 | VN Android | Đọc lại khi đủ ≥ 400 user, so với Organic VN | Hoàn tất tranh, gỡ app D0 | 148 user (41%) | UA |

---

## 2. Bảng số tổng

**Khối lượng user mới có nhãn UAC (theo ngày cài, giờ VN)**

| Ngày | ID | VN | Ghi chú |
|---|---:|---:|---|
| 19/10 | 0 | 1 | Camp tạo ngày 19/10; 2 user ID ngày này thuộc camp cũ 17/9 → loại |
| 20/10 | 212 | 147 | Bảng ngày đã kết sổ |
| 21/10 (đến ~14h) | 103 | 66 | **Chưa gắn nhãn nguồn** (bảng intraday) — nền Organic Android khoảng 12/ngày ID, 2/ngày VN nên phần lớn là UAC; không đưa vào số chính |

**OB và tô màu trong ngày cài (D0)**

| Chỉ số (% user mới) | UAC 19/10 ID | UAC 19/10 VN | Camp ID cũ 17/9 | Organic Play ID | Organic Play VN |
|---|---:|---:|---:|---:|---:|
| User mới (n) | 212 | 148 | 3.824 | 391 | 67 |
| Vào màn OB | 94,8 | 95,3 | 94,0 | 96,9 | 100,0 |
| Hoàn tất OB | **82,5** | **88,5** | 87,0 | 92,8 | 97,0 |
| Hoàn tất OB / người xem OB | 87,1 | 92,9 | 92,5 | 95,8 | 97,0 |
| Vào màn tô | 65,6 | 70,9 | 68,7 | 77,5 | 82,1 |
| Có ≥1 phiên tô có thao tác | 54,7 | 64,2 | 63,1 | 74,4 | 77,6 |
| Hoàn tất ≥1 tranh | **13,7** | **12,8** | 23,1 | 31,7 | 26,9 |
| Gỡ app trong ngày cài | 44,3 | 52,0 | 38,8 | 40,4 | 41,8 |

**Thời gian tô màu** (chỉ tính phiên tô có thao tác, D0)

| Chỉ số | UAC ID | UAC VN | Camp ID cũ | Organic ID | Organic VN |
|---|---:|---:|---:|---:|---:|
| User đã tô (n) | 116 | 95 | 2.412 | 291 | 52 |
| Tổng thời gian tô / người — trung vị (giây) | **346** | **332** | 555 | 612 | 481 |
| Tổng thời gian tô / người — trung bình (giây) | 692 | 574 | 938 | 1.153 | 1.020 |
| Phiên tô đầu — trung vị (giây) | 116 | 112 | 174 | 142 | 88 |
| Số phiên tô / người | 2,7 | 2,8 | 3,2 | 3,4 | 3,4 |
| % user tô ≥ 60 giây / ≥ 300 giây | 48,6 / 28,3 | 59,5 / 32,4 | 59,3 / 41,9 | 69,8 / 50,1 | 71,6 / 44,8 |

**Paid user**

| Chỉ số | UAC ID | UAC VN | Camp ID cũ | Organic ID | Organic VN |
|---|---:|---:|---:|---:|---:|
| Thấy paywall (% user mới) | 82,5 | 88,5 | 86,5 | 92,3 | 97,0 |
| Bấm Upgrade / người thấy paywall (%) | 17,1 | 19,8 | 24,5 | 20,8 | 20,0 |
| **Paid user** (mua đến hết 21/10 ~14h) | **0** | **0** | 3 (0,08%) | 1 | 3 |

Đã kiểm → Play Sales (đến 20/10) không có đơn VN/ID nào ngày 19–20/10, khớp GA4; sổ Play trễ vài ngày nên chỉ là đối chiếu một chiều.

---

## 3. Detail

### 3.1 OB — bước nào user bỏ qua (UAC có nhãn, sự kiện tính đến 21/10 ~14h)

| Bước OB | ID bỏ qua / (bấm + bỏ qua) | VN bỏ qua / (bấm + bỏ qua) |
|---|---:|---:|
| Quote | 65 / 194 = 33,5% | 52 / 140 = 37,1% |
| Theme (chọn thể loại) | 69 / 188 = 36,7% | 54 / 129 = 41,9% |
| Brush (thử cọ) | 75 / 180 = 41,7% | 67 / 133 = 50,4% |
| Sign (chữ ký) | 68 / 163 = 41,7% | 64 / 128 = 50,0% |

- Hoàn tất OB trung vị **61 giây** sau first_open. Các bước đều có nút bỏ qua; VN bỏ qua nhiều hơn ID ở brush và sign (~50% so ~42%). Chưa có baseline bỏ qua của camp cũ nên chỉ ghi nhận mô tả.
- Đã kiểm theo từng user: ai hoàn tất OB đều thấy paywall và không ai thấy paywall mà chưa hoàn tất OB (ID 175/175, VN 131/131; 37 và 17 user chưa hoàn tất OB không thấy paywall) → OB nối thẳng vào paywall.

### 3.2 Vì sao thấp hơn camp ID cũ — đã kiểm

| Giả thuyết | Kiểm bằng | Kết quả |
|---|---|---|
| Cơ cấu máy (phone nhiều hơn tablet) | Cơ cấu máy UAC ID mới 85,8% phone vs camp cũ 73,7% (Organic ID 52,9%); chuẩn hoá theo tỉ lệ từng loại máy của camp cũ | Kỳ vọng có thao tác tô 62,6% (thực 54,7%) và hoàn tất tranh 22,7% (thực 13,7%) → **cơ cấu máy chỉ giải thích 0,5 và 0,4 điểm**. Trong riêng phone: có thao tác 52,7% vs 62,1%; hoàn tất 12,6% vs 22,3% |
| Giai đoạn học của camp | Camp ID cũ theo ngày cài (bảng dưới) | Ngày đầu camp cũ cũng thấp, rồi lên sau 3–9 ngày → **khớp** |
| Ngôn ngữ máy | `device.language` | ID mới `in-id` 53% / `id-id` 37%, VN `vi-vn` 99% — tương đồng camp cũ → loại |

| Camp ID cũ theo ngày cài | n | Hoàn tất OB | Có thao tác tô | Hoàn tất tranh |
|---|---:|---:|---:|---:|
| 17/9 (ngày lên camp) | 83 | 69,9 | 45,8 | 15,7 |
| 18–20/9 | 659 | 86,5 | 60,8 | 18,8 |
| 21/9–2/10 | 2.982 | 88,3 | 65,1 | 24,7 |
| **UAC mới ID 20/10** | 212 | 82,5 | 54,7 | 13,7 |

UAC mới ID nằm giữa ngày lên camp và nhóm 18–20/9 ở OB và có thao tác tô, nhưng **hoàn tất tranh (13,7%) thấp hơn cả ngày lên camp cũ (15,7%)** — chỉ số này cần theo dõi riêng. Đây là so sánh theo thời gian trên cùng thị trường, không phải thử nghiệm đối chứng.

### 3.3 Paywall và Paid user

- Bấm Upgrade tập trung ở **paywall sau OB** (`paywall_source = onboarding`): 24/30 user bấm ở ID, 23/26 ở VN. Phần còn lại rải ở `app_launch`, `premium_palette`, `home_banner`, `demo_brush` (mỗi nguồn ≤5 user).
- Paid 0/360. Khoảng tin cậy trên của tỉ lệ mua khi quan sát 0/360 là ~0,83% (quy tắc ba) — không phân biệt được với baseline camp cũ 0,08%. Cần ~1.300 user mới để kỳ vọng 1 người mua theo mức camp cũ.
- Cohort 20/10 mới quan sát ≤1,6 ngày; camp cũ có 3 người mua trong 33 ngày quan sát.

### 3.4 Cohort 21/10 (tạm tính, chưa có nhãn nguồn, cửa sổ ngắn)

| | ID (n=103) | VN (n=66) |
|---|---:|---:|
| Hoàn tất OB | 86,4% | 80,3% |
| Vào màn tô | 65,0% | 60,6% |
| Có ≥1 phiên tô có thao tác | 60,2% | 59,1% |
| Hoàn tất ≥1 tranh | 17,5% | 15,2% |
| Gỡ app | 36,9% | 39,4% |
| Paid | 0 | 0 |

Chỉ dùng để xem hướng: cửa sổ quan sát ngắn hơn D0 trọn ngày nên không so được với bảng chính.

---

## 4. Note

- **Định nghĩa UAC:** user có `first_open` Android, nguồn `google / cpc`, tên camp ghi trên user (GA4 `traffic_source.name`). Chưa đối chiếu được với số cài của Google Ads vì máy này chưa có chìa Google Ads (`config/google-ads-credentials.json` không có) → **không có chi phí, CPI, hay đối chiếu độ phủ nhận diện** của 2 camp. Camp ID cũ để tham chiếu: GA4 nhận 3.724 user cài tới 02/10 so với 3.757 lượt chuyển đổi Google Ads cùng kỳ (khớp 99%), nên cách nhận diện này dùng được cho camp ID.
- **Ngày = ngày VN** (GA4 property UTC+7). D0 = cùng ngày lịch với first_open. Bảng ngày 20/10 đã kết sổ; 21/10 là intraday, thiếu nhãn nguồn.
- **Event dùng:** OB = `splash_scr_view` → `obd_scr_view` → `obd_*_click/skip` → `obd_complete_click` → `home_scr_view`; vào màn tô = `color_fm_scr_view`; phiên tô = `color_fm_session_end` (`duration_seconds`, `has_action = TRUE` là phiên có thao tác, `is_completed` = hoàn tất tranh); thấy paywall = `paywall_scr_view`; bấm Upgrade = `paywall_upgrade_click`; Paid = `paywall_payment_complete` hoặc `in_app_purchase`.
- **KTC** là Wilson 95%. Organic VN n=67 nên mọi so sánh với nhóm này là hướng, không kết luận.
- **Chưa đo:** retention D1+ (chưa đủ ngày), doanh thu, CPI/chi phí/Paid user theo chi phí. Dữ liệu cohort ID/VN iOS không có UAC trong kỳ.
- Script truy vấn: `scripts/ga4_bq_query.py` (tổng ~19 GiB quét ≈ 0,12 USD, dưới ngưỡng cổng chi phí).
