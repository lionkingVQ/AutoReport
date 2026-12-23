# Hành vi user UAC 19/10 — Retention D1/D3 và so sánh với thị trường khác — ID × VN (Android)

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-10-22
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** per-growth (chạy trực tiếp từ GA4, chưa qua The Evil)
**Period so sánh:** Cohort cài 19–21/10/2026, đọc đến ~09h ngày 22/10 (giờ VN) · so cùng kỳ (cài 19–20/10) và nền 17/09–18/10 của camp ID cũ `ID_AA_and_anhdm_17/9 #2`, Organic Play ID/VN, mọi thị trường ngoài ID/VN · YoY N/A (GA4 AA từ 14/05/2026)
**Nguồn dữ liệu:** GA4 `artasy-68fd4.analytics_479360879` (bảng ngày 17/09–20/10 + bảng intraday 21/10, 22/10); Play Sales 10/2026. Số theo user: `Raw Data/GA4/adhoc/ga4_all_markets_newuser_d0_funnel_retention_AA_2026-09-17_2026-10-21.csv`; bảng tổng hợp: `Audited/ua/uac_vn_id_retention_vs_other_markets_2026-10-19_2026-10-21.csv`, `Audited/ua/uac_vn_id_vs_other_markets_d0_behavior_2026-10-19_2026-10-21.csv`
**Scope:** User mới (first_open). UAC = Android, nguồn `google / cpc`, camp `ID_AA_and_huonglnq_19/10` hoặc `VN_AA_and_huonglnq_19/10`. Retention Dk = có `session_start` đúng ngày cài + k (giờ VN). "Thị trường khác" = mọi nước ngoài ID/VN. Mở rộng báo cáo 21/10 (`id-vn_growth_inapp_20261021_uac-1910-behavior-funnel_...`); số cohort 21/10 trong báo cáo này thay cho bảng tạm tính 14h của bản đó.

---

## 0. Chốt

- **Retention:** D1 UAC ID **21,2%** (KTC 16,3–27,2), VN **16,9%** (11,7–23,7) — ngang thị trường khác cùng kỳ (20,2%, KTC 17,6–23,0) và camp ID cũ (21,8%). **D3 chưa đo được**: cohort 20/10 chạm D3 vào 23/10, đọc được từ sáng 24/10; nền D3: camp ID cũ 6,9%, thị trường khác 8,6%.
- **Hành vi ngày cài:** hoàn tất ≥1 tranh UAC 12,8–18,9% so 22,8% thị trường khác; tô ≥10 phút chỉ 17,6–26,5% user mới (khác 26,0–28,3%, camp ID cũ 30,0%). Hoàn tất OB 82,5–88,5% (khác 92,3%; Android khác 87,5%).
- **Đã kiểm vì sao D1 vẫn ngang:** user nào tô ≥10 phút thì D1 ~41–57% ở mọi nhóm; UAC thiếu nhóm này, bù lại người giữ app quay lại đúng mức (ID 38,1%, VN 35,2% so 36,0%). VN: người đã tô vẫn **gỡ app trong ngày 49,5%** (nhóm khác 28,5–35%).
- **Cần quyết:** Giữ ngân sách thử, chưa scale; đọc D3 ngày 24/10.
- **Rủi ro lớn nhất:** n nhỏ (ID 212, VN 148); cohort 21/10 chưa gắn nhãn nguồn; nhóm iOS ngoài ID/VN lẫn user từ Meta/TikTok/ASA.

---

## 1. Executive Summary

### ID Android

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | D3 chưa đo; D1 21,2% ngang camp ID cũ (21,8%) và thị trường khác (20,2%) | Chưa đủ ngày quan sát | Đọc D3 cohort 20/10 sáng 24/10, so nền 6,9% (camp cũ) / 7,6% (Android khác) | D3 ≥ 6,9% |
| P1 | Tô ≥10 phút chỉ 19,8% user mới (20/10) → 26,5% (21/10, ước tính); Android khác cùng kỳ 26,0%; camp cũ 30,0%. Hoàn tất tranh 13,7% → 18,9% so 22,8% (khác tất cả) | Likely: giai đoạn học của camp (cải thiện theo ngày, cùng hướng camp cũ) | Giữ ngân sách thử đến hết 24/10; nếu hoàn tất tranh ngày cài < 20% sau 24/10 → đổi sự kiện tối ưu camp sang sự kiện in-app (hoàn tất phiên tô); nếu đã in-app → xem lại creative/đối tượng | Tô ≥10 phút ↑ ≥ 30%, hoàn tất tranh ↑ ≥ 20% |
| P2 | Gỡ app ngày cài 44,3% so 38,6% (Android khác) | Đã kiểm: người đã tô gỡ 35,3% ≈ camp cũ 34,7%; chênh đến từ tỉ lệ user không tô (45% so 37%) | Theo dõi cùng giải pháp P1 | Gỡ app ngày cài ↓ ≤ 40% |
| P3 | Paid 0/397 (ID có nhãn + 21/10) | Không kết luận: baseline camp cũ 3/3.824 (0,08%) | Đo lại khi n ≥ 1.300 | Paid user |

### VN Android

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Người đã tô gỡ app trong ngày 49,5% (KTC 39,6–59,4) so 34,7% camp ID cũ, 28,5% Android khác; D1 của người đã tô 18,9% so 28–31% | Chưa tách được: không phải loại máy (phone 50,0% n=78 / tablet 47,1% n=17); mẫu 95 người, chưa có baseline UAC VN | Đo lại khi VN ≥ 400 user; theo dõi gỡ app của người tô ≥10 phút (nhóm này ở ID chỉ gỡ 24%) | Gỡ app của người tô ↓ ≤ 35% |
| P2 | D1 16,9% (KTC 11,7–23,7), thấp hơn Android khác nền 22,4% nhưng khoảng tin cậy chồng nhau | Hệ quả của P1 | Như trên | D1 ↑ ≥ 22% |
| P2 | Hoàn tất tranh 12,8% / 18,6% (21/10) so 22,8%; tô ≥10 phút 17,6% / 22,1% | Likely: giai đoạn học | Như ID | Hoàn tất tranh ↑ ≥ 20% |
| P3 | Paid 0/288 (VN có nhãn + 21/10) | Không có baseline paid VN cho UAC | Đo lại khi n lớn hơn | Paid user |

### Hành động hợp nhất

| # | Priority | Market × Platform | Action | Metric + mốc tham chiếu | Trọng số | Owner |
|---|:---:|---|---|---|---:|---|
| 1 | P1 | ID + VN Android | Đọc D3 cohort 20/10 và D1 chính thức cohort 21/10 (sáng 23–24/10) | D3 ≥ 6,9% (camp ID cũ, không phải KPI đã duyệt) | 360 user có nhãn | Growth |
| 2 | P1 | ID Android | Xác nhận camp đang tối ưu theo sự kiện nào (Google Ads UI); giữ ngân sách thử | Hoàn tất tranh ≥ 20%, tô ≥10 phút ≥ 30% | 212 user (59%) | UA |
| 3 | P1 | VN Android | Đo lại gỡ app của người đã tô khi đủ ≥ 400 user | Gỡ app của người tô ≤ 35% | 148 user (41%) | UA + Product |

---

## 2. Bảng số tổng

**Khối lượng (theo ngày cài, giờ VN)**

| Ngày cài | ID | VN | Ghi chú |
|---|---:|---:|---|
| 20/10 (có nhãn) | 212 | 147 | VN thêm 1 user ngày 19/10 → 148 |
| 21/10 (chưa gắn nhãn) | 185 | 140 | Bảng ngày chưa kết sổ nên thiếu nhãn nguồn; nền Organic Android khoảng 12/ngày ID, 2/ngày VN → ≥93% (ID), ≥98% (VN) là UAC. Gọi là "21/10 ước tính" |
| 22/10 (đến ~09h) | 43 | 14 | Chưa đưa vào |

**Hành vi ngày cài (D0) — UAC so với thị trường khác (cùng kỳ cài 19–21/10)**

| Chỉ số (% user mới) | UAC ID 20/10 | ID 21/10 ước tính | UAC VN 19–20/10 | VN 21/10 ước tính | Khác Android | Khác iOS | Camp ID cũ |
|---|---:|---:|---:|---:|---:|---:|---:|
| User mới (n) | 212 | 185 | 148 | 140 | 312 | 942 | 3.824 |
| Hoàn tất OB | 82,5 | 87,0 | 88,5 | 83,6 | 87,5 | 93,8 | 87,0 |
| Vào màn tô | 65,6 | 65,9 | 70,9 | 70,0 | 63,1 | 74,6 | 68,8 |
| Có ≥1 phiên tô có thao tác | 54,7 | 62,2 | 64,2 | 63,6 | 56,4 | 56,8 | 63,1 |
| Hoàn tất ≥1 tranh | **13,7** | 18,9 | **12,8** | 18,6 | 22,1 | 23,0 | 23,1 |
| Tô ≥10 phút ngày cài | **19,8** | 26,5 | **17,6** | 22,1 | 26,0 | 28,3 | 30,0 |
| Tổng thời gian tô, trung vị người đã tô (giây) | 346 | 405 | 332 | 416 | 496 | 598 | 555 |
| Phiên tô đầu, trung vị (giây) | 116 | 104 | 112 | 103 | 138 | 160 | 174 |
| Bấm Upgrade / người thấy paywall | 17,1 | 14,9 | 19,8 | 17,8 | 20,4 | 13,1 | 24,5 |
| Gỡ app trong ngày cài (Android) | 44,3 | 42,2 | 52,0 | 50,7 | 40,7 | n/a | 38,8 |

KTC 95% của hoàn tất tranh: ID 20/10 9,7–19,0 · VN 8,4–19,2 · Khác Android 17,9–27,0 · Khác tất cả 20,6–25,2. Hoàn tất OB: ID 20/10 76,9–87,1 · VN 82,4–92,7 · Khác Android 83,4–90,7.

**Retention**

| Nhóm | Cohort | n | D1 % (KTC 95%) | D3 % | D7 % |
|---|---|---:|---|---:|---:|
| **UAC ID** | cài 20/10 | 212 | **21,2** (16,3–27,2) | chưa đo (đọc 24/10) | – |
| **UAC VN** | cài 19–20/10 | 148 | **16,9** (11,7–23,7) | chưa đo (đọc 24/10) | – |
| Camp ID cũ 17/9 | nền 17/9–18/10 | 3.822 | 21,8 (20,5–23,1) | 6,9 | 3,5 |
| Organic Play ID | nền | 391 | 26,1 (22,0–30,7) | 8,2 | 4,4 |
| Organic Play VN | nền | 67 | 26,9 (17,7–38,5) | 6,0 | 7,4 |
| Khác Android (ngoài ID/VN) | cùng kỳ 19–20/10 | 217 | 15,2 (11,0–20,6) | – | – |
| Khác Android | nền | 4.349 | 22,4 (21,2–23,7) | 7,6 | 4,2 |
| Khác iOS | cùng kỳ 19–20/10 | 636 | 21,9 (18,8–25,2) | – | – |
| Khác iOS | nền | 11.172 | 24,4 (23,6–25,2) | 9,0 | 5,0 |
| **Khác tất cả** | cùng kỳ 19–20/10 | 853 | **20,2** (17,6–23,0) | – | – |
| Khác tất cả | nền | 15.521 | 23,8 (23,2–24,5) | 8,6 | 4,8 |
| US Android / US iOS | nền | 601 / 4.527 | 12,8 / 22,3 | 3,2 / 8,5 | 3,4 / 4,5 |

**Paid user (mua đến ~09h 22/10)**

| Nhóm | Paid / user mới | Tỉ lệ |
|---|---:|---:|
| UAC ID + VN có nhãn (20/10) | 0 / 360 | 0% |
| ID + VN Android 21/10 ước tính | 0 / 325 | 0% |
| Camp ID cũ | 3 / 3.824 | 0,08% |
| Khác Android (19–21/10) | 2 / 312 | 0,64% |
| Khác iOS (19–21/10) | 29 / 942 | 3,1% |

Với tỉ lệ camp ID cũ, 685 user kỳ vọng 0,5 người mua; với tỉ lệ Android khác kỳ vọng 4,4. Không đủ để kết luận hướng nào.

---

## 3. Detail

### 3.1 D1 ngang thị trường khác dù hành vi ngày cài thấp hơn — đã kiểm

D1 = (1 − tỉ lệ gỡ app ngày cài) × D1 của người giữ app. Người gỡ app trong ngày cài có D1 = 0%.

| Nhóm (cài ≤20/10) | Gỡ app ngày cài | D1 của người giữ app | D1 chung |
|---|---:|---:|---:|
| UAC ID | 44,3% | 38,1% | 21,2% |
| UAC VN | 52,0% (KTC 44,0–59,9) | 35,2% | 16,9% |
| Camp ID cũ | 38,8% | 35,6% | 21,8% |
| Khác Android | 38,6% | 36,0% | 22,1% |

- D1 của người giữ app ở UAC ngang nhóm khác; chênh nằm ở tỉ lệ gỡ app (VN 52,0% so 38,6%).
- Gỡ app ngày cài tách theo hành vi: **ID** người đã tô gỡ 35,3% (camp cũ 34,7%, Android khác 28,5%), người không tô gỡ 55,2% (Android khác 55,8%) → tổng ID cao hơn vì **45% user không tô** (Android khác 37%). **VN** người đã tô gỡ **49,5%** (KTC 39,6–59,4), người không tô gỡ 56,6% (n=53).

### 3.2 Thời gian tô ngày cài → D1 (người đã có phiên tô có thao tác)

| Thời gian tô ngày cài | UAC ID: % người tô / D1 / gỡ | UAC VN | Camp ID cũ | Khác Android | Khác iOS (% / D1) |
|---|---|---|---|---|---|
| < 1 phút | 11% / 30,8% / 38% (n=13) | 7% / 14,3% / 86% (n=7) | 6% / 13,9% / 60% | 8% / 15,3% / 48% | 10% / 14,4% |
| 1–3 phút | 24% / 14,3% / 46% | 28% / 11,1% / 52% | 16% / 13,1% / 53% | 17% / 14,1% / 49% | 14% / 21,5% |
| 3–10 phút | 28% / 12,1% / 39% | 37% / 17,1% / 63% | 31% / 17,7% / 39% | 28% / 21,7% / 34% | 26% / 25,4% |
| **≥ 10 phút** | **36% / 57,1% / 24%** | **27% / 30,8% / 19%** | **48% / 41,6% / 23%** | **48% / 42,2% / 15%** | **51% / 43,2%** |

- Tô ≥10 phút ngày cài ứng với D1 41–57% ở 4/5 nhóm (VN 30,8%, n=26) và gỡ app 15–24% ở cả 5 nhóm; dưới 10 phút D1 chỉ 11–25% (trừ ID dưới 1 phút 30,8%, n=13).
- UAC có ít người tô ≥10 phút hơn (ID 36%, VN 27% số người tô; nhóm khác 47–51%). Đây là khác biệt chính của UAC so với nhóm khác, không phải D1 trong từng mức thời gian.
- Người không tô ngày cài: D1 9,4% (ID), 13,2% (VN), 11,1% (camp cũ), 8,8% (Android khác), 9,4% (iOS khác).

### 3.3 Diễn tiến ngày 20 → 21/10 và tín hiệu sớm D1 cohort 21/10

| Chỉ số D0 | ID 20/10 | ID 21/10 ước tính | VN 19–20/10 | VN 21/10 ước tính |
|---|---:|---:|---:|---:|
| Hoàn tất OB | 82,5 | 87,0 | 88,5 | 83,6 |
| Có thao tác tô | 54,7 | 62,2 | 64,2 | 63,6 |
| Hoàn tất tranh | 13,7 | 18,9 | 12,8 | 18,6 |
| Tô ≥10 phút | 19,8 | 26,5 | 17,6 | 22,1 |

- Hoàn tất tranh và tô ≥10 phút tăng ở cả hai thị trường từ 20/10 sang 21/10 (ID 13,7→18,9 và 19,8→26,5; VN 12,8→18,6 và 17,6→22,1); thao tác tô và OB ở VN không đổi rõ (64,2→63,6; 88,5→83,6). ID 21/10 (26,5%) đạt mức Android khác cùng kỳ (26,0%). Hai ngày liên tiếp, KTC chồng nhau — chưa phải xu hướng đã chứng minh. Camp ID cũ cũng thấp ở ngày lên camp rồi lên sau 3–9 ngày (báo cáo 21/10).
- **D1 "sớm"** (có `session_start` trong 00–09h ngày 22/10; đã kiểm: số user mở app theo giờ của 22/10 ngang các ngày 19–21/10, 59–96 so 56–115 người/giờ):

| Nhóm | D1 sớm |
|---|---:|
| ID 21/10 ước tính (n=185) / VN (n=140) | 3,2% / 3,6% |
| UAC ID 20/10 / VN (cùng cửa sổ 00–09h ngày 21/10) | 8,0% / 6,8% |
| Camp ID cũ (nền) | 5,2% |
| Khác tất cả, cài 21/10 (n=401) / nền | 15,5% / 15,5% |

  Cùng cửa sổ giờ, cohort 21/10 nằm ở mức camp ID cũ, thấp hơn thị trường khác. Hạn chế theo giờ cài (chỉ tính user cài trước 18h): 21/10 ID 3,6%, VN 3,6%; 20/10 ID 7,7%, VN 4,5%; camp cũ 4,9%; khác 13,2%. D1 chính thức cohort 21/10 đọc được sáng 23/10.
- **D3:** nếu giữ tỉ lệ D3/D1 của camp ID cũ (6,9/21,8 = 0,32) thì D3 cohort ID 20/10 ≈ 6,7%. Đây là suy diễn (tầng T4), không dùng làm số báo cáo; VN chưa có cơ sở suy.

### 3.4 Độ tin của nhóm so sánh

- **Khác Android** (n=312 cùng kỳ) là Play organic; sạch nhất để so với UAC Android. **Khác iOS** không tách được paid/organic vì GA4 ghi nguồn iOS là `direct`; trong kỳ có Meta (US iOS, ID iOS từ 14/10) và TikTok (US iOS) đang chạy, nên nhóm này lẫn user trả phí.
- Cùng kỳ 19–21/10, mọi nhóm đều thấp hơn nền 17/9–18/10 (D1 khác tất cả 20,2% so 23,8%; tô ≥10 phút Android khác 26,0% so 30,9%). So UAC với **cùng kỳ** thay vì nền để không lẫn yếu tố tuần/mùa vụ.
- iOS VN (83 user) bất thường: chỉ 50,6% vào màn OB và 34,9% hoàn tất OB nhưng 75,9% vào Home — không dùng làm nhóm so sánh; chưa tìm nguyên nhân.

---

## 4. Note

- **Định nghĩa Dk:** `session_start` đúng ngày cài + k, theo ngày GA4 (UTC+7), cùng định nghĩa `aa_ga4_retention_d1d3_us_ios`. D1 đo cho cohort cài ≤20/10 (ngày 21/10 trong bảng intraday đã đủ 24 giờ); D3 cho cohort ≤18/10; D7 cho cohort ≤14/10.
- **Cohort 21/10:** trong bảng intraday GA4 chưa có nhãn nguồn nên chọn theo Android + ID/VN; D1 sớm của nhóm này đo trên bảng intraday 22/10 (00–09h).
- **Chưa đo:** D3 UAC (sớm nhất sáng 24/10), chi phí/CPI của 2 camp (máy này không có chìa Google Ads, `config/google-ads-credentials.json`), doanh thu.
- **KTC** là Wilson 95%; nhóm n < 100 đọc là hướng. Số theo nhãn nguồn khớp 99% với Google Ads cho camp ID cũ (3.724 user GA4 so 3.757 lượt chuyển đổi tới 02/10).
- **Event dùng:** OB = `obd_complete_click`; phiên tô = `color_fm_session_end` (`duration_seconds`, `has_action = TRUE`, `is_completed`); thấy paywall = `paywall_scr_view`; Upgrade = `paywall_upgrade_click`; Paid = `paywall_payment_complete` hoặc `in_app_purchase`; gỡ app = `app_remove` (chỉ Android).
- Truy vấn: `scripts/ga4_bq_query.py`, ~15 GiB quét thêm so với báo cáo 21/10 (≈0,10 USD).
