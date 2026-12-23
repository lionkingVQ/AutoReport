# Time on site và điểm churn của user UAC 19/10 — ID × VN (Android)

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-10-22
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** per-growth (chạy trực tiếp từ GA4, chưa qua The Evil)
**Period so sánh:** Cohort cài 19–21/10/2026, đọc đến ~09h ngày 22/10 (giờ VN) · so với camp ID cũ `ID_AA_and_anhdm_17/9 #2`, Organic Play ID/VN và Android ngoài ID/VN · YoY N/A (GA4 AA từ 14/05/2026)
**Nguồn dữ liệu:** GA4 `artasy-68fd4.analytics_479360879` (bảng ngày 17/09–20/10 + bảng intraday 21/10, 22/10). Số theo user: `Raw Data/GA4/adhoc/ga4_all_markets_newuser_timeonsite_churnpoint_AA_2026-09-17_2026-10-21.csv`, `ga4_all_markets_newuser_ads_d0_AA_2026-09-25_2026-10-21.csv`; bảng tổng hợp: `Audited/ua/uac_vn_id_time_on_site_*`, `uac_vn_id_churn_depth_*`, `uac_vn_id_churn_last_stage_*`
**Scope:** User mới (first_open), hành vi trong ngày cài (D0, giờ VN) trừ khi ghi khác. UAC = Android, nguồn `google / cpc`, camp `ID_AA_and_huonglnq_19/10` hoặc `VN_AA_and_huonglnq_19/10`. "UAC có nhãn" = cài 19–20/10 (360 user); "21/10 ước tính" = Android ID/VN cài 21/10 chưa gắn nhãn (325 user). Bổ sung cho báo cáo `..._20261022_uac-1910-behavior-retention-vs-other-markets_...`.

**Định nghĩa:** *Time on site* = tổng thời gian user mở app ở màn hình chính theo GA4 (`engagement_time_msec`) trong ngày cài. *Điểm churn* theo hai cách: (1) **độ sâu sử dụng** — chặng xa nhất user đạt được; (2) **điểm dừng cuối** — hoạt động cuối cùng của user trong ngày cài, tách người gỡ app và người không quay lại D1.

---

## 0. Chốt

- **Time on site:** UAC dùng app trung vị **4,4 phút (ID) / 5,1 phút (VN)** ngày cài, thấp hơn camp ID cũ (6,5 phút), ngang Android khác (5,3 phút; khoảng tin cậy chồng nhau). Dùng ≥10 phút: 30,2% / 30,4% (camp cũ 39,6%).
- **Churn không nằm ở OB hay paywall:** không hoàn tất OB 15,0% (camp cũ 13,0%), paywall là điểm dừng cuối của 6,6% user (camp cũ 9,8%). **Mất ở chặng tô:** tô dưới 3 phút 20,8% (camp cũ 13,7%), tô từ 10 phút chỉ 18,9% (camp cũ 30,0%).
- **Gỡ app cao hơn ở hai điểm:** user dừng ở Home (gỡ 54,8% so 38,4% camp cũ) và user vừa kết thúc phiên tô (45,3% so 34,0%); user tô từ 10 phút gỡ ngang nhau (22,1% so 23,3%).
- **Quảng cáo hiện ngay ngày cài ở ID/VN:** user mới ở ID/VN thấy quảng cáo từ ngày cài, các thị trường khác chỉ thấy từ ngày thứ hai; 55,7% (ID) và 65,5% (VN) user UAC thấy ≥1 quảng cáo ngày cài, 4,2% dừng ngay sau quảng cáo. Chưa thấy quảng cáo làm tăng gỡ app.
- **Cần quyết:** Giữ ngân sách thử; đọc lại D3 (24/10) cùng mốc "tô ≥3 phút" bên dưới; thử A/B tắt quảng cáo xen giữa tranh cho một nhánh user ID/VN mới để tách tác động.

---

## 1. Executive Summary

### ID Android

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Time on site trung vị 4,4 phút (KTC 3,6–5,5) so camp ID cũ 6,5 (6,2–6,9); dùng ≥10 phút 30,2% so 39,6%. Tô dưới 3 phút 20,8%, tô từ 10 phút 18,9% | Likely: giai đoạn học của camp (camp cũ cũng thấp ngày lên camp); cơ cấu máy đã loại trừ ở báo cáo trước. Chưa tách được tác động của quảng cáo vì camp cũ chạy bản không có quảng cáo | Giữ ngân sách thử đến 24/10; nếu tô ≥3 phút ngày cài chưa đạt 49% sau 24/10 → đổi sự kiện tối ưu camp sang sự kiện in-app; A/B quảng cáo (hàng dưới) | Tô ≥3 phút ngày cài ↑ ≥ 49,3% (mức camp cũ); dùng ≥10 phút ↑ ≥ 39,6% |
| P2 | 55,7% user thấy quảng cáo ngày cài (trung vị 3 lần, lần đầu sau ~3,6 phút); 4,2% dừng ngay sau quảng cáo (nhóm chung ID+VN) | Quảng cáo hiện ngay ngày cài ở ID/VN (bản 2.1.7): cùng mức tô, user có và không có quảng cáo gỡ app ngang nhau (ví dụ tô <3 phút: 51,9% / 52,0%) | A/B: một nhánh user ID/VN mới không có quảng cáo xen giữa tranh trong 10 phút đầu; đo D1 và tô ≥10 phút | D1 và tô ≥10 phút ngày cài |
| P3 | User quay lại D1 dùng trung vị 2,7 phút ngày D1 (n=45) so 8,4 phút camp cũ (n=834) | Mẫu nhỏ, chưa kết luận | Đọc lại khi cohort 21–22/10 đủ D1 | Time on site D1 |

### VN Android

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Time on site trung vị 5,1 phút (KTC 3,8–6,1); dùng ≥10 phút 30,4%. 65,5% thấy quảng cáo ngày cài (cao nhất); người đã tô gỡ app 49,5% (báo cáo trước) | Chưa tách được: mẫu 148 user, không có baseline UAC VN; không phải loại máy | Đọc lại khi VN ≥ 400 user; A/B quảng cáo như ID | Gỡ app của người đã tô ↓ ≤ 35% |
| P2 | Time on site D1 trung vị 8,0 phút (n=25) | Mẫu nhỏ | Đo lại | Time on site D1 |

### Hành động hợp nhất

| # | Priority | Market × Platform | Action | Metric + mốc tham chiếu | Trọng số | Owner |
|---|:---:|---|---|---|---:|---|
| 1 | P1 | ID + VN Android | Đọc D3 (24/10) và tô ≥3 phút ngày cài của cohort 20–22/10 | Tô ≥3 phút ≥ 49% (mức camp ID cũ, không phải KPI đã duyệt) | 360 user có nhãn | Growth |
| 2 | P2 | ID + VN Android | A/B quảng cáo xen giữa tranh cho user mới | D1, tô ≥10 phút ngày cài | 685 user (ước tính, cả 21/10) | Product + Monetization |
| 3 | P2 | ID Android | Xác nhận camp tối ưu theo sự kiện nào (Google Ads UI) | Tô ≥3 phút ngày cài | 212 user (59%) | UA |

---

## 2. Bảng số tổng

**Time on site ngày cài**

| Nhóm | n | Trung vị, phút (KTC 95%) | Trung bình | Dùng ≥10 phút | Dùng ≥30 phút | Dưới 1 phút | Phiên / user |
|---|---:|---|---:|---:|---:|---:|---:|
| **UAC ID** (20/10) | 212 | **4,4** (3,6–5,5) | 10,8 | 30,2% | 9,4% | 12,7% | 1,3 |
| **UAC VN** (19–20/10) | 148 | **5,1** (3,8–6,1) | 9,9 | 30,4% | 7,4% | 10,1% | 1,2 |
| ID 21/10 ước tính | 185 | 4,8 (3,9–6,8) | 12,3 | 32,4% | 9,7% | 13,0% | 1,2 |
| VN 21/10 ước tính | 140 | 5,4 (4,0–7,0) | 11,2 | 34,3% | 7,9% | 16,4% | 1,3 |
| Camp ID cũ 17/9 | 3.824 | 6,5 (6,2–6,9) | 14,2 | 39,6% | 13,9% | 13,6% | 1,2 |
| Khác – Android (19–21/10) | 312 | 5,3 (4,1–6,4) | 12,8 | 34,9% | 13,1% | 14,4% | 1,3 |
| Khác – iOS (19–21/10) | 942 | 7,0 (6,1–8,1) | 16,6 | 40,9% | 17,1% | 10,1% | 1,3 |

| Mốc thời gian sau khi cài (trung vị, giây) | UAC ID | UAC VN | Camp ID cũ | Khác Android |
|---|---:|---:|---:|---:|
| Hoàn tất OB | 67 | 51 | 60 | 76 |
| Vào màn tô lần đầu | 124 | 105 | 116 | 142 |

| Time on site ngày D1, user đã quay lại (trung vị / trung bình, phút) | n | Giá trị |
|---|---:|---|
| UAC ID | 45 | 2,7 / 17,2 |
| UAC VN | 25 | 8,0 / 10,6 |
| Camp ID cũ | 834 | 8,4 / 16,3 |
| Khác Android | 33 | 8,3 / 18,4 |

**Điểm churn theo độ sâu sử dụng** (mỗi user vào đúng một dòng, theo chặng xa nhất trong ngày cài)

| Chặng xa nhất | UAC có nhãn: % user (KTC) | Camp ID cũ | Khác Android | UAC: gỡ app | UAC: D1 |
|---|---|---:|---:|---:|---:|
| Chưa hoàn tất OB | 15,0% (11,7–19,1) | 13,0% | 12,5% | 38,9% | 13,0% |
| Xong OB, không vào màn tô | 17,2% (13,7–21,5) | 18,3% | 24,4% | 66,1% | 6,5% |
| Vào màn tô, chưa có phiên tô thật | 9,2% (6,6–12,6) | 5,7% | 6,7% | 63,6% | 15,2% |
| **Tô dưới 3 phút** | **20,8%** (17,0–25,3) | 13,7% | 15,7% | 50,7% | 16,0% |
| Tô 3–10 phút | 18,9% (15,2–23,3) | 19,3% | 14,7% | 51,5% | 14,7% |
| **Tô từ 10 phút** | **18,9%** (15,2–23,3) | 30,0% | 26,0% | 22,1% | 47,1% |
| n | 360 | 3.824 | 312 | | |

**Điểm dừng cuối trong ngày cài** (% user mới)

| Hoạt động cuối cùng | UAC 19–21/10 (n=685) | Camp ID cũ 25/9–19/10 (n=2.133) | Khác Android (n=312) | Gỡ app của UAC sau điểm dừng này |
|---|---:|---:|---:|---:|
| Splash / màn OB đầu | 4,4% | 5,5% | 2,9% | 33,3% |
| Giữa OB (quote, theme, brush, sign) | 6,0% | 4,5% | 5,4% | 43,9% |
| Paywall | 6,6% | 9,8% | 11,2% | 44,4% |
| Home, duyệt tranh | 29,1% | 33,4% | 35,9% | **54,8%** (camp cũ 38,4%) |
| Đang tô, dừng giữa chừng | 8,6% | 6,9% | 4,2% | 50,8% |
| Rời sau khi kết thúc phiên tô | 33,9% | 34,6% | 35,9% | **45,3%** (camp cũ 34,0%) |
| Ngay sau quảng cáo | 4,2% | 0,0% | 0,0% | 41,4% (n=29) |
| Khác (đăng nhập, vừa mở màn tô, không có sự kiện) | 7,3% | 5,3% | 4,5% | – |

**Quảng cáo trong app (bản 2.1.7)**

| Nhóm | n | Thấy ≥1 quảng cáo ngày cài | Số quảng cáo, trung vị (người thấy) | Lần đầu sau cài (giây, trung vị) |
|---|---:|---:|---:|---:|
| UAC ID 20/10 | 212 | 55,7% | 3 | 215 |
| UAC VN 19–20/10 | 148 | 65,5% | 3 | 183 |
| ID 21/10 ước tính | 185 | 53,0% | 4 | 199 |
| VN 21/10 ước tính | 140 | 57,9% | 3 | 195 |
| Organic ID/VN chạy bản 2.1.7 | 101 | 72,3% | – | – |
| Android ngoài ID/VN, user mới ngày cài, bản 2.1.7 | 959 | **0%** | – | – |
| Camp ID cũ (chạy bản 2.1.5) | 2.133 | 0,1% | – | – |

---

## 3. Detail

### 3.1 UAC mất ở chặng tô, không phải ở OB hay paywall

- Chặng vào app khớp nhóm khác: không hoàn tất OB 15,0% (11,7–19,1) so 13,0% camp cũ; xong OB nhưng không vào màn tô 17,2% so 18,3%. Thời gian hoàn tất OB và vào màn tô lần đầu cũng ngang camp cũ (bảng mốc thời gian).
- Chênh lệch nằm sau khi vào tô: **tô dưới 3 phút 20,8%** (camp cũ 13,7%, KTC 12,7–14,9) và **tô từ 10 phút 18,9%** (camp cũ 30,0%, KTC 28,6–31,5). Người đã tô từ 10 phút thì giữ ngang camp cũ (D1 47,1% so 41,6%; gỡ app 22,1% so 23,3%), nên vấn đề là tỉ lệ user đi tới mốc đó.
- Paywall là điểm dừng cuối của 6,6% user UAC, thấp hơn nhóm khác (9,8–11,2%).
- Gỡ app trong ngày cao nhất ở user chưa vào tô thật (xong OB không vào màn tô: 66,1%; vào màn tô chưa có phiên tô: 63,6%) và ở tô 3–10 phút (UAC 51,5% so camp cũ 38,4%).

### 3.2 Quảng cáo — đã kiểm

| Giả thuyết | Kiểm bằng | Kết quả |
|---|---|---|
| Quảng cáo làm user gỡ app | UAC gộp 685 user, tách theo mức tô, so có và không thấy quảng cáo | Không tô: 62,3% (n=53) / 52,2% (n=224); tô <3 phút: 51,9% / 52,0%; 3–10 phút: 48,3% / 46,2% (n=13); từ 10 phút: 26,4% / 50,0% (n=4). Không có chênh khi n đủ lớn |
| Quảng cáo làm giảm D1 và độ sâu | Organic ID/VN trước và sau bản 2.1.7 | Bản 2.1.5–2.1.6 (n=261) so 2.1.7 (n=101): D1 26,1% → 28,7%; gỡ app 39,8% → 36,6%; hoàn tất tranh 29,5% → 24,8%; tô ≥10 phút 41,0% → 32,7% |
| Mức giảm do bản 2.1.7, không do quảng cáo | Android ngoài ID/VN (user mới không thấy quảng cáo ngày cài), bản 2.1.7 so ≤2.1.6 | Hoàn tất tranh 22,4% so 26,9%; tô ≥10 phút 27,4% so 33,1% — giảm tương tự dù không có quảng cáo |

- Thời gian xem quảng cáo (màn `AdActivity`) khoảng 5% time on site của UAC ngày 20/10 (193 phút trên 3.755 phút).
- Kết luận có giới hạn: dữ liệu không cho thấy quảng cáo làm tăng gỡ app, nhưng user thấy quảng cáo chủ yếu là user tô nhiều (4+ quảng cáo ứng với tô trung vị 878 giây; 0 quảng cáo ứng với 1,8 phút dùng app), nên so có/không có quảng cáo chưa tách được nhân quả. Cách tách đúng là A/B.
- Camp ID cũ chạy bản không có quảng cáo, nên mọi chênh lệch UAC so camp cũ gồm cả yếu tố quảng cáo và bản app.
- Hiệu chỉnh 22/10: quảng cáo không chỉ có ở ID/VN. Ở các thị trường khác quảng cáo vẫn hiện nhưng chỉ cho user từ ngày sau ngày cài trở đi (D0: 3 lượt, D1–D6: 539, từ D7: 798), còn ở ID/VN hiện ngay ngày cài (D0: 3.908 lượt). Tổng số lượt hiển thị 12–22/10: 7.856, ID và VN chiếm 82,9%.

### 3.3 Điểm dừng cuối và khoảng thời gian trước khi rời

- Dừng sau khi kết thúc phiên tô và dừng ở Home là hai điểm cuối phổ biến nhất ở mọi nhóm (63–72% user). UAC giống nhóm khác về tỉ lệ dừng, khác ở tỉ lệ **gỡ app sau điểm dừng đó**: 45,3% sau phiên tô (camp cũ 34,0%, Android khác 25,9%) và 54,8% ở Home (camp cũ 38,4%, Android khác 53,6%).
- Người không quay lại D1 hoạt động cuối trung vị 5,3 phút sau khi cài (camp cũ 7,2; Android khác 5,2); người quay lại D1 có hoạt động cuối ngày cài sau 30,5 phút (camp cũ 41,0; Android khác 59,5). Phân bố thời điểm rời: dưới 1 phút 8,7%, 1–3 phút 25,5%, 3–10 phút 29,5%, 10–30 phút 17,8%, từ 30 phút 18,5%.
- Gỡ app: hoạt động cuối của người gỡ trong ngày cài ở UAC là Home 34,1%, sau phiên tô 32,8%, đang tô giữa chừng 9,4%, paywall 6,2%, giữa OB 5,6%, quảng cáo 3,8%.

---

## 4. Note

- **Time on site** là thời gian engagement GA4 gom theo user trong ngày cài; không phải thời gian giữa sự kiện đầu và cuối. KTC của trung vị tính bằng bootstrap 2.000 lần; KTC của tỉ lệ là Wilson 95%.
- **Chưa chia được thời gian theo màn:** 33% thời gian dùng của UAC không gán được tên màn trong GA4 (nhóm khác 3–4%), nên không đưa phân bổ thời gian theo màn. Độ dài phiên theo `ga_session_id` chỉ đáng tin từ khoảng 08/10, nên không so với camp ID cũ.
- **Gỡ app** (`app_remove`) chỉ có ở Android; thời điểm ghi nhận là lúc GA4 phát hiện, không phải lúc user gỡ, nên không dùng để đo thời gian đến lúc gỡ.
- **Điểm dừng cuối** lấy từ sự kiện cuối cùng trong ngày cài, loại sự kiện hệ thống (`app_remove`, `user_engagement`, `session_start`, `screen_view`, `firebase_campaign`, `app_exception`). Home gồm cả sự kiện thụ động (hiển thị banner), nên đọc là "đang ở Home".
- **Cohort 21/10** chưa có nhãn nguồn (chọn theo Android + ID/VN); D1 chỉ tính cho cohort cài ≤20/10 (360 user). Camp ID cũ ở bảng điểm dừng cuối và quảng cáo tính từ cohort cài 25/9 (n=2.133).
- **Chưa đo:** D3 (đọc từ sáng 24/10), chi phí/CPI của hai camp (không có chìa Google Ads trên máy này), doanh thu.
- Truy vấn: `scripts/ga4_bq_query.py`, ~21 GiB quét cho báo cáo này (≈0,13 USD), dưới ngưỡng cổng chi phí.
