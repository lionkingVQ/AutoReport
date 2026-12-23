---
title: "Migii JLPT — 12 bảng CSV chuẩn hoá T1–T9/2026 (converted)"
date: 2026-10-07
role: product
product: migii-jlpt
tags: [data-review-2026, jlpt, converted]
---

# Migii JLPT — Bảng số liệu chuẩn hoá T1–T9/2026 - Converted Data

**File gốc**: 12 file CSV trong `Data_review_2026/01-Product/JLPT/`
**Ngày convert**: 07/10/2026
**Script**: `scripts/data_review_2026_product_to_md.py`
**Ghi chú**: Gộp nguyên văn mọi dòng của từng CSV, không làm tròn, không đổi số. CSV có nhiều khối (`=== TÊN KHỐI ===`) được tách thành nhiều bảng. Số liệu là data đứng sau báo cáo [[2026-10-07-jlpt-t1-t9-bao-cao]] (file .xlsx và .html cùng tên là bản trình bày khác của báo cáo đó, không convert lại). Đơn vị: `(M)` = triệu VND, `(K)` = nghìn VND, `pct`/`(%)` = phần trăm, `pp` = điểm phần trăm.

## Mục lục

- `outcome-t1-t9.csv` — Kết quả tổng theo tháng: doanh thu vs target, user, đơn, CR, ARPPU, retention, DAU/MAU, CSAT, rating
- `onboarding.csv` — Phễu onboarding theo tháng và các khối phụ
- `d0-action.csv` — D0 core action (% first_open làm bài ngay phiên đầu) 2026 vs 2025, theo platform
- `d0-market.csv` — D0 core action theo thị trường, 9T và Q3, YoY
- `d0-module.csv` — User mới bắt đầu bằng module nào ở D0 (theo tháng, 2025 vs 2026)
- `d0-completion.csv` — Completion bài đầu tiên ở D0 theo loại bài (start → submit)
- `feature-reach-completion.csv` — Reach (% MAU app) và completion theo tính năng × tháng, 2025 vs 2026
- `lp-funnel.csv` — Phễu Hồ sơ học tập / AI dự đoán điểm và các khối liên quan
- `dau-truong.csv` — Funnel tính năng Đấu trường (từ T5)
- `monetization.csv` — Phễu premium, nguồn màn khoá, chọn gói, phương thức thanh toán
- `don-hang-sku.csv` — Số đơn theo nhóm SKU × tháng
- `action-scorecard.csv` — Scorecard 53 action product T1–T9 (KPI, kết quả, trạng thái)

---

## outcome-t1-t9.csv

_Kết quả tổng theo tháng: doanh thu vs target, user, đơn, CR, ARPPU, retention, DAU/MAU, CSAT, rating. 10 dòng gốc._

| Tháng | Doanh thu (M) | Target (M) | % Target | YoY (%) | User | Số đơn | CR (%) | ARPPU (K) | D1 (%) | D7 (%) | D30 (%) | DAU/MAU 2026 (%) | DAU/MAU 2025 (%) | MAU app | TOS (phút) | CSAT | Rating |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | 968.1 | 1330.3 | 72.8 | 5.5 | 91671 | 1300 | 1.42 | 750 | 18.07 | 4.38 | 1.33 | 5.86 | 6.22 | 171444 | 10.13 |  | 4.67 |
| T2 | 1009.4 | 1218.2 | 82.9 | 3.8 | 85719 | 1345 | 1.57 | 750 | 19.15 | 4.66 | 1.54 | 6.73 | 7.24 | 165507 | 11.49 |  | 4.66 |
| T3 | 1317.7 | 1423.0 | 92.6 | 21.4 | 90744 | 1742 | 1.92 | 756 | 19.85 | 5.37 | 1.84 | 6.52 | 6.73 | 179362 | 11.6 |  | 4.66 |
| T4 | 1310.8 | 1471.3 | 89.1 | 20.2 | 93729 | 1810 | 1.93 | 725 | 21.95 | 6.22 | 2.2 | 6.93 | 7.05 | 182577 | 12.77 |  | 4.65 |
| T5 | 1265.4 | 1605.4 | 78.8 | 7.9 | 94127 | 1732 | 1.84 | 732 | 20.43 | 5.78 | 2.31 | 6.8 | 6.26 | 184751 | 13.55 |  | 4.64 |
| T6 | 2263.1 | 2164.2 | 104.6 | 42.9 | 155897 | 4006 | 2.57 | 565 | 22.58 | 6.75 | 2.74 | 7.33 | 7.05 | 253503 | 16.96 |  | 4.63 |
| T7 | 1524.8 | 1508.1 | 101.1 | 22.8 | 123370 | 2196 | 1.78 | 696 | 19.87 | 5.07 | 1.83 | 6.22 | 6.57 | 238114 | 12.98 |  | 4.63 |
| T8 | 1514.6 | 1571.8 | 96.4 | 17.0 | 107415 | 2120 | 1.97 | 692 | 19.51 | 5.26 | 1.77 | 6.1 | 6.36 | 206269 | 11.3 |  | 4.62 |
| T9 | 1527.3 | 1759.8 | 86.8 | 5.4 | 98665 | 2181 | 2.21 | 681 |  |  |  | 6.82 | 6.77 | 204625 |  |  |  |

---

## onboarding.csv

_Phễu onboarding theo tháng và các khối phụ. 66 dòng gốc._

### ONBOARDING THEO THÁNG

| thang | first_open | lfo_scr_view | lfo_scr_view_pct | obd_scr_view | obd_scr_view_pct | obd_source_scr_view | obd_source_scr_view_pct | obd_purpose_scr_view | obd_purpose_scr_view_pct | choose_level_scr_view | choose_level_scr_view_pct | noti_permission | noti_permission_pct | obd_feature_scr_view | obd_feature_scr_view_pct | hoan_thanh_android_pct | hoan_thanh_ios_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01 | 72765 | 76454 | 105.1 | 68472 | 94.1 | 67129 | 92.3 | 65145 | 89.5 | 71271 | 97.9 | 62765 | 86.3 | 64420 | 88.5 | 87.0 | 93.0 |
| 2026-02 | 71369 | 75000 | 105.1 | 66243 | 92.8 | 65081 | 91.2 | 63326 | 88.7 | 69556 | 97.5 | 62711 | 87.9 | 62687 | 87.8 | 84.6 | 96.3 |
| 2026-03 | 74980 | 79937 | 106.6 | 70621 | 94.2 | 69415 | 92.6 | 67630 | 90.2 | 73571 | 98.1 | 69934 | 93.3 | 66980 | 89.3 | 84.6 | 98.1 |
| 2026-04 | 77062 | 82549 | 107.1 | 75130 | 97.5 | 73921 | 95.9 | 72259 | 93.8 | 77935 | 101.1 | 77015 | 99.9 | 71671 | 93.0 | 88.8 | 99.0 |
| 2026-05 | 75737 | 82461 | 108.9 | 74558 | 98.4 | 73453 | 97.0 | 71402 | 94.3 | 77229 | 102.0 | 75509 | 99.7 | 70802 | 93.5 | 89.0 | 102.1 |
| 2026-06 | 127271 | 134867 | 106.0 | 124983 | 98.2 | 123334 | 96.9 | 120690 | 94.8 | 127803 | 100.4 | 122357 | 96.1 | 119566 | 93.9 | 89.7 | 101.9 |
| 2026-07 | 100146 | 108063 | 107.9 | 98196 | 98.1 | 96923 | 96.8 | 94655 | 94.5 | 101431 | 101.3 | 100217 | 100.1 | 93496 | 93.4 | 88.3 | 103.3 |
| 2026-08 | 84929 | 93130 | 109.7 | 83340 | 98.1 | 82041 | 96.6 | 80005 | 94.2 | 86270 | 101.6 | 85463 | 100.6 | 79123 | 93.2 | 88.7 | 101.6 |
| 2026-09 | 80684 | 89137 | 110.5 | 79587 | 98.6 | 78521 | 97.3 | 76769 | 95.1 | 82657 | 102.4 | 82879 | 102.7 | 76249 | 94.5 | 89.3 | 104.6 |
| 2025-09 | 100844 | 101123 | 100.3 | 94442 | 93.7 | 75384 | 74.8 | 73401 | 72.8 | 57610 | 57.1 | 51255 | 50.8 | 74404 | 73.8 | 67.9 | 88.4 |
| 2025-10 | 88772 | 89430 | 100.7 | 82483 | 92.9 | 69806 | 78.6 | 68034 | 76.6 | 84538 | 95.2 | 71539 | 80.6 | 68378 | 77.0 | 70.2 | 94.4 |
| 2025-11 | 100486 | 102277 | 101.8 | 93592 | 93.1 | 86093 | 85.7 | 84025 | 83.6 | 97461 | 97.0 | 84054 | 83.6 | 83711 | 83.3 | 77.7 | 97.1 |
| 2025-12 | 80552 | 85175 | 105.7 | 75845 | 94.2 | 74266 | 92.2 | 72025 | 89.4 | 79483 | 98.7 | 69948 | 86.8 | 71201 | 88.4 | 85.6 | 96.1 |

### ONBOARDING THEO MARKET

| market | first_open_T3 | first_open_T9 | first_open_doi_pct | choose_level_T3_pct | choose_level_T9_pct | hoan_thanh_T3_pct | hoan_thanh_T9_pct |
|---|---|---|---|---|---|---|---|
| Indonesia | 23338 | 30849 | 32.2 | 89.6 | 97.9 | 81.3 | 90.7 |
| Japan | 19323 | 18062 | -6.5 | 106.6 | 113.7 | 97.7 | 104.4 |
| Vietnam | 6942 | 6787 | -2.2 | 97.0 | 98.4 | 90.1 | 91.7 |
| Taiwan | 6181 | 4582 | -25.9 | 100.7 | 100.2 | 94.0 | 92.6 |
| South Korea | 2769 | 1246 | -55.0 | 99.0 | 100.4 | 92.7 | 89.5 |

### MỤC ĐÍCH HỌC

| thang | practice | vocabulary | communicate | challenge | other |
|---|---|---|---|---|---|
| 2026-01 | 35.7 | 27.2 | 15.1 | 12.8 | 9.2 |
| 2026-02 | 38.9 | 26.1 | 14.5 | 12.1 | 8.4 |
| 2026-03 | 42.4 | 24.7 | 14.0 | 11.2 | 7.7 |
| 2026-04 | 45.3 | 23.2 | 13.4 | 10.6 | 7.6 |
| 2026-05 | 43.7 | 23.5 | 13.5 | 11.1 | 8.1 |
| 2026-06 | 45.9 | 22.5 | 12.8 | 11.1 | 7.6 |
| 2026-07 | 39.9 | 24.8 | 14.8 | 11.5 | 8.9 |
| 2026-08 | 41.5 | 24.8 | 13.8 | 11.3 | 8.6 |
| 2026-09 | 42.6 | 25.1 | 13.1 | 10.8 | 8.4 |

### NGUỒN BIẾT APP

| thang | news | friend | tiktok | facebook | instagram | threads | youtube | kockol |
|---|---|---|---|---|---|---|---|---|
| 2026-01 | 29.5 | 22.7 | 18.2 | 15.7 | 6.6 | 6.2 | 1.1 | 0.0 |
| 2026-02 | 29.3 | 22.2 | 17.8 | 15.7 | 7.5 | 6.2 | 1.3 | 0.0 |
| 2026-03 | 29.8 | 22.4 | 18.9 | 14.7 | 6.4 | 6.1 | 1.7 | 0.0 |
| 2026-04 | 28.8 | 21.9 | 19.6 | 15.0 | 6.9 | 6.0 | 1.7 | 0.0 |
| 2026-05 | 29.6 | 22.0 | 19.5 | 13.3 | 7.8 | 4.6 | 1.6 | 1.7 |
| 2026-06 | 26.4 | 20.5 | 21.7 | 11.9 | 11.0 | 3.1 | 2.6 | 2.8 |
| 2026-07 | 26.9 | 19.2 | 20.9 | 11.1 | 11.0 | 2.8 | 5.4 | 2.8 |
| 2026-08 | 29.3 | 21.0 | 19.4 | 9.1 | 9.5 | 2.8 | 5.4 | 3.4 |
| 2026-09 | 29.1 | 22.2 | 18.9 | 8.9 | 9.0 | 2.7 | 5.9 | 3.4 |

### ĐẶT MỤC TIÊU

| thang | set_goal_view | set_goal_next | view_tren_first_open_pct | hoan_thanh_dat_muc_tieu_pct |
|---|---|---|---|---|
| 2026-01 |  |  |  |  |
| 2026-02 |  |  |  |  |
| 2026-03 | 831 | 669 | 1.1 | 80.5 |
| 2026-04 | 8447 | 6964 | 11.0 | 82.4 |
| 2026-05 | 18172 | 15200 | 24.0 | 83.6 |
| 2026-06 | 57000 | 49960 | 44.8 | 87.6 |
| 2026-07 | 40017 | 34754 | 40.0 | 86.8 |
| 2026-08 | 31800 | 27393 | 37.4 | 86.1 |
| 2026-09 | 30916 | 26607 | 38.3 | 86.1 |

### NHẮC HỌC HẰNG NGÀY

| thang | no_score_view | no_score_ctr_pct | below_target_view | below_target_ctr_pct | above_target_view | above_target_ctr_pct |
|---|---|---|---|---|---|---|
| 2026-05 | 12931 | 20.7 | 2720 | 51.5 | 399 | 38.1 |
| 2026-06 | 37239 | 35.0 | 7637 | 42.1 | 1016 | 36.2 |
| 2026-07 | 8363 | 36.7 | 2694 | 35.6 | 509 | 32.6 |

---

## d0-action.csv

_D0 core action (% first_open làm bài ngay phiên đầu) 2026 vs 2025, theo platform. 10 dòng gốc._

| Tháng | D0 core 2025 (%) | D0 core 2026 (%) | YoY (pp) | Android 2026 (%) | iOS 2026 (%) | D0 core + LP 2026 (%) | first_open 2026 | first_open 2025 |
|---|---|---|---|---|---|---|---|---|
| T1 | 39.1 | 44.6 | 5.5 | 42.9 | 49.7 | 44.6 | 72765 | 68805 |
| T2 | 42.8 | 45.7 | 2.9 | 42.3 | 54.6 | 45.7 | 71369 | 66350 |
| T3 | 45.8 | 47.3 | 1.5 | 43.3 | 54.9 | 48.4 | 74980 | 65745 |
| T4 | 44.8 | 50.3 | 5.5 | 47.4 | 54.5 | 52.0 | 77062 | 69449 |
| T5 | 43.7 | 50.0 | 6.3 | 47.7 | 54.6 | 52.5 | 75737 | 93779 |
| T6 | 38.2 | 50.1 | 11.9 | 46.9 | 56.0 | 57.6 | 127271 | 152131 |
| T7 | 46.4 | 50.1 | 3.7 | 47.6 | 55.2 | 56.1 | 100146 | 92588 |
| T8 | 49.8 | 50.8 | 1.0 | 48.8 | 54.5 | 55.7 | 84929 | 79265 |
| T9 | 46.5 | 51.6 | 5.1 | 49.3 | 56.0 | 56.3 | 80684 | 100844 |

---

## d0-market.csv

_D0 core action theo thị trường, 9T và Q3, YoY. 6 dòng gốc._

| Market | Code | 9T/2026 (%) | first_open 9T/2026 | 9T/2025 (%) | first_open 9T/2025 | Q3/2026 (%) | Q3/2025 (%) | YoY 9T (pp) |
|---|---|---|---|---|---|---|---|---|
| Việt Nam | VN | 42.2 | 61625 | 32.1 | 87716 | 44.1 | 40.0 | 10.1 |
| Nhật | JP | 57.2 | 185275 | 58.0 | 153897 | 57.8 | 59.3 | -0.8 |
| Đài Loan | TW | 48.1 | 48975 | 47.5 | 40036 | 47.3 | 49.3 | 0.6 |
| Hàn Quốc | KR | 55.7 | 23924 | 54.3 | 32247 | 54.9 | 55.7 | 1.4 |
| Indonesia | ID | 46.5 | 249663 | 37.2 | 253081 | 51.3 | 42.9 | 9.3 |

---

## d0-module.csv

_User mới bắt đầu bằng module nào ở D0 (theo tháng, 2025 vs 2026). 10 dòng gốc._

| Module | T1 2025 (%) | T1 2026 (%) | T2 2025 (%) | T2 2026 (%) | T3 2025 (%) | T3 2026 (%) | T4 2025 (%) | T4 2026 (%) | T5 2025 (%) | T5 2026 (%) | T6 2025 (%) | T6 2026 (%) | T7 2025 (%) | T7 2026 (%) | T8 2025 (%) | T8 2026 (%) | T9 2025 (%) | T9 2026 (%) | 9T 2025 (%) | 9T 2026 (%) | YoY 9T (pp) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Luyện tập | 32.3 | 23.2 | 33.6 | 23.4 | 34.8 | 23.8 | 34.5 | 24.9 | 33.6 | 24.0 | 25.6 | 23.4 | 23.8 | 25.8 | 26.1 | 25.2 | 26.6 | 26.0 | 29.3 | 24.4 | -4.9 |
| Thi thử | 8.4 | 21.2 | 9.7 | 22.8 | 10.0 | 24.0 | 9.3 | 25.9 | 9.3 | 26.8 | 12.7 | 24.3 | 19.4 | 24.1 | 24.5 | 26.6 | 21.5 | 27.0 | 14.2 | 24.8 | 10.6 |
| Lý thuyết | 4.4 | 6.1 | 6.8 | 6.3 | 9.4 | 6.5 | 9.4 | 6.5 | 8.1 | 6.2 | 4.8 | 5.5 | 5.7 | 6.2 | 6.3 | 6.4 | 5.5 | 7.1 | 6.5 | 6.3 | -0.2 |
| Hồ sơ học tập / dự đoán điểm | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 2.8 | 0.0 | 4.4 | 0.0 | 6.9 | 0.0 | 19.1 | 0.0 | 16.0 | 0.0 | 14.0 | 0.0 | 13.6 | 0.0 | 9.7 | 9.7 |
| Đề dự đoán | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1.1 | 8.8 | 7.4 | 4.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1.1 | 2.0 | 0.9 |
| Đấu trường | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.2 | 0.0 | 0.5 | 0.0 | 0.3 | 0.0 | 0.0 | 0.0 | 0.3 | 0.0 | 0.2 | 0.2 |
| JFT + Đề chính thức | 0.0 | 2.6 | 0.0 | 2.5 | 0.0 | 1.7 | 0.0 | 2.2 | 0.0 | 2.2 | 0.0 | 1.7 | 1.4 | 2.3 | 2.5 | 2.5 | 1.9 | 2.7 | 0.7 | 2.2 | 1.5 |
| Ghi chú | 0.0 | 2.2 | 0.0 | 2.0 | 0.3 | 1.9 | 2.4 | 1.4 | 2.4 | 1.5 | 1.9 | 1.7 | 1.9 | 1.7 | 2.0 | 1.7 | 3.2 | 1.7 | 1.7 | 1.7 | 0.0 |
| Lộ trình (roadmap_day_start_click) | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |

---

## d0-completion.csv

_Completion bài đầu tiên ở D0 theo loại bài (start → submit). 8 dòng gốc._

| Bài | T1 2025 (%) | T1 2026 (%) | T2 2025 (%) | T2 2026 (%) | T3 2025 (%) | T3 2026 (%) | T4 2025 (%) | T4 2026 (%) | T5 2025 (%) | T5 2026 (%) | T6 2025 (%) | T6 2026 (%) | T7 2025 (%) | T7 2026 (%) | T8 2025 (%) | T8 2026 (%) | T9 2025 (%) | T9 2026 (%) | 9T 2025 (%) | 9T 2026 (%) | Start users T9/2026 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Từ vựng (vocab_kind_start_click → vocab_kind_submit_click) | 48.8 | 42.8 | 50.2 | 44.8 | 51.0 | 46.5 | 47.4 | 45.8 | 50.0 | 44.5 | 55.0 | 50.6 | 47.2 | 42.5 | 46.5 | 42.0 | 46.7 | 43.1 | 49.6 | 45.0 | 20492 |
| Ngữ pháp (grammar_kind_start_click → grammar_kind_submit_click) | 38.6 | 31.3 | 38.5 | 33.2 | 40.0 | 34.7 | 37.6 | 34.0 | 38.7 | 35.3 | 43.2 | 40.3 | 40.5 | 33.6 | 35.7 | 30.4 | 35.4 | 34.3 | 39.1 | 34.6 | 4413 |
| Đọc (read_kind_start_click → read_kind_submit_click) | 11.6 | 12.8 | 9.9 | 11.3 | 10.7 | 14.2 | 9.6 | 11.0 | 9.9 | 10.3 | 10.7 | 11.7 | 8.3 | 10.7 | 11.0 | 9.2 | 12.2 | 34.4 | 10.5 | 11.9 | 122 |
| Nghe (listen_kind_start_click → listen_kind_submit_click) | 26.5 | 25.3 | 27.8 | 29.2 | 32.0 | 28.4 | 27.0 | 28.4 | 28.7 | 29.2 | 30.3 | 26.4 | 30.0 | 28.5 | 28.8 | 29.1 | 27.4 | 42.4 | 28.8 | 28.2 | 125 |
| Full Test (trial_exam_jlpt_full_test_start_click → trial_exam_jlpt_full_test_submit_click) | 51.2 | 37.1 | 53.4 | 38.6 | 53.1 | 41.2 | 48.3 | 38.9 | 50.3 | 39.0 | 48.4 | 43.1 | 43.2 | 33.0 | 42.4 | 22.3 | 43.1 | 21.5 | 46.2 | 34.6 | 25864 |
| Mini Test (trial_exam_jlpt_mini_test_start_click → trial_exam_jlpt_mini_test_submit_click) | 59.4 | 38.9 | 49.5 | 40.5 | 58.4 | 41.1 | 43.8 | 41.9 | 48.3 | 42.0 | 51.2 | 45.0 | 44.1 | 38.5 | 40.8 | 25.6 | 40.8 | 26.9 | 46.7 | 38.2 | 1622 |
| Skill Test (trial_exam_jlpt_skill_test_start_click → trial_exam_jlpt_skill_test_submit_click) | 66.6 | 55.3 | 69.2 | 58.5 | 67.9 | 62.8 | 62.2 | 60.6 | 67.9 | 60.8 | 66.1 | 67.1 | 59.8 | 58.1 | 58.1 | 35.4 | 59.3 | 46.0 | 62.4 | 56.3 | 3067 |

---

## feature-reach-completion.csv

_Reach (% MAU app) và completion theo tính năng × tháng, 2025 vs 2026. 26 dòng gốc._

### REACH (% MAU app)

| Tính năng | T1 2025 | T1 2026 | T2 2025 | T2 2026 | T3 2025 | T3 2026 | T4 2025 | T4 2026 | T5 2025 | T5 2026 | T6 2025 | T6 2026 | T7 2025 | T7 2026 | T8 2025 | T8 2026 | T9 2025 | T9 2026 | YoY pp TB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Practice adoption (gộp hoạt động luyện/thi) | 37.7 | 38.5 | 42.8 | 43.1 | 44.5 | 43.7 | 43.9 | 47.3 | 45.0 | 48.5 | 44.0 | 56.4 | 46.7 | 51.4 | 42.9 | 47.7 | 44.5 | 49.3 | 3.8 |
| Luyện tập (vocab/grammar/read/listen_kind_start_click) | 32.9 | 25.7 | 36.2 | 28.5 | 36.7 | 28.2 | 35.8 | 30.2 | 35.7 | 29.3 | 32.4 | 29.9 | 31.3 | 28.1 | 30.3 | 26.9 | 32.3 | 28.4 | -5.4 |
| Thi thử (trial_exam_jlpt_full/mini/skill_test_start_click) | 10.1 | 16.9 | 12.3 | 19.7 | 12.6 | 20.7 | 11.9 | 22.3 | 12.8 | 23.8 | 17.0 | 28.5 | 18.2 | 25.0 | 18.2 | 23.4 | 18.5 | 24.3 | 8.1 |
| Lý thuyết (theory_*_unit/test/flc_click) | 6.7 | 9.1 | 9.3 | 9.8 | 11.3 | 9.4 | 11.5 | 9.3 | 10.5 | 9.0 | 8.2 | 7.9 | 8.6 | 7.8 | 8.7 | 7.9 | 8.7 | 8.9 | -0.5 |
| Lộ trình (basic/express_roadmap_click, roadmap_*_click) | 9.7 | 8.9 | 10.6 | 9.4 | 10.8 | 10.3 | 10.4 | 11.3 | 10.2 | 11.2 | 10.2 | 11.5 | 10.7 | 10.5 | 11.8 | 10.6 | 11.9 | 10.4 | -0.2 |
| Hồ sơ học tập / AI dự đoán điểm (test_start_click, predict_score_result_view_scr) |  |  |  |  |  | 2.4 |  | 3.6 |  | 7.6 |  | 18.6 |  | 14.2 |  | 12.7 |  | 12.5 |  |
| Nhập môn (beginner_*_unit_start) | 14.0 | 9.4 | 14.0 | 8.7 | 12.9 | 7.6 | 13.8 | 7.8 | 14.0 | 8.2 | 10.9 | 7.9 | 11.2 | 6.9 | 10.1 | 4.2 | 9.2 | 4.4 | -5.0 |
| Đề dự đoán (predicted_exam_click, forecast_exam_N*_click) |  | 0.1 |  | 0.0 |  | 0.0 |  | 0.0 |  | 0.1 | 1.8 | 11.9 | 7.8 | 6.0 | 0.2 | 0.2 | 0.1 | 0.2 | 2.1 |
| JFT + Đề chính thức (jft_test_start_click, official_*_test_start_click) |  | 3.0 |  | 3.2 |  | 2.3 |  | 2.7 |  | 2.8 |  | 2.6 | 1.3 | 2.9 | 2.4 | 3.2 | 2.1 | 3.4 | 1.2 |
| Ghi chú (takenote_write/save/add_explanation_click) |  | 2.1 |  | 2.2 | 0.4 | 2.2 | 2.8 | 2.0 | 2.8 | 2.0 | 2.9 | 2.4 | 2.4 | 1.8 | 2.4 | 1.9 | 3.4 | 2.1 | -0.4 |

### COMPLETION (user done / user start)

| Bài | T1 2025 (%) | T1 2026 (%) | T2 2025 (%) | T2 2026 (%) | T3 2025 (%) | T3 2026 (%) | T4 2025 (%) | T4 2026 (%) | T5 2025 (%) | T5 2026 (%) | T6 2025 (%) | T6 2026 (%) | T7 2025 (%) | T7 2026 (%) | T8 2025 (%) | T8 2026 (%) | T9 2025 (%) | T9 2026 (%) | YoY pp TB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Từ vựng | 56.0 | 54.8 | 58.8 | 56.9 | 58.9 | 59.6 | 57.2 | 59.0 | 59.0 | 59.9 | 64.4 | 63.6 | 61.7 | 57.9 | 57.3 | 55.7 | 59.0 | 58.7 | -0.7 |
| Ngữ pháp | 48.1 | 45.1 | 49.6 | 48.5 | 50.8 | 50.4 | 50.3 | 49.8 | 50.7 | 52.3 | 56.7 | 56.2 | 56.3 | 53.4 | 49.8 | 46.8 | 51.0 | 50.2 | -1.2 |
| Đọc | 25.2 | 25.2 | 24.5 | 25.5 | 25.5 | 31.4 | 26.4 | 29.9 | 26.4 | 33.3 | 33.0 | 38.3 | 28.7 | 32.1 | 26.8 | 32.0 | 27.8 | 50.3 | 6.0 |
| Nghe | 44.1 | 43.4 | 43.8 | 46.4 | 48.4 | 50.9 | 46.5 | 50.7 | 46.9 | 52.9 | 52.3 | 55.7 | 52.4 | 51.1 | 48.5 | 48.9 | 47.8 | 67.6 | 4.1 |
| Full Test | 53.5 | 44.7 | 57.1 | 48.6 | 57.2 | 51.6 | 55.3 | 50.0 | 57.3 | 52.2 | 60.6 | 58.4 | 56.6 | 50.6 | 50.8 | 35.1 | 51.8 | 34.8 | -8.2 |
| Mini Test | 60.8 | 51.5 | 59.7 | 53.5 | 59.9 | 54.2 | 58.0 | 55.0 | 60.0 | 56.5 | 65.5 | 63.2 | 64.1 | 60.7 | 53.5 | 40.1 | 54.2 | 42.2 | -6.5 |
| Skill Test | 75.4 | 67.0 | 78.2 | 69.6 | 76.5 | 71.5 | 73.5 | 70.3 | 77.4 | 72.8 | 79.1 | 77.2 | 73.9 | 72.8 | 68.2 | 48.7 | 69.3 | 59.5 | -6.9 |
| JFT test |  | 62.4 |  | 65.6 |  | 66.0 |  | 70.7 |  | 65.9 |  | 67.2 | 50.5 | 62.8 | 55.4 | 53.1 | 59.2 | 55.8 | 2.2 |
| Test Kanji (Lý thuyết) |  | 51.2 | 57.2 | 54.1 | 64.3 | 54.1 | 60.3 | 52.4 | 57.5 | 52.8 | 55.1 | 54.5 | 63.4 | 53.6 | 60.9 | 52.9 | 56.9 | 54.4 | -5.8 |
| Test Từ vựng (Lý thuyết) |  | 39.5 | 43.9 | 42.7 | 45.2 | 44.4 | 44.1 | 44.3 | 43.5 | 41.7 | 46.2 | 42.5 | 46.2 | 39.1 | 47.3 | 41.0 | 45.9 | 43.1 | -2.9 |
| Test Nâng cao (Lý thuyết) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

---

## lp-funnel.csv

_Phễu Hồ sơ học tập / AI dự đoán điểm và các khối liên quan. 22 dòng gốc._

### FUNNEL HỒ SƠ HỌC TẬP

| thang | test_start_click | predict_score_loading_view_scr | test_result_view_scr | predict_score_result_view_scr | resume_exam_practice_click | profile_test_prob_view_scr | profile_prob_practice_click | home_prediction_card_click | profile_set_goal_view | profile_set_goal_next_click | loading_tren_start_pct | result_tren_loading_pct | resume_practice_tren_result_pct | prob_practice_tren_prob_view_pct | goal_next_tren_goal_view_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3 | 4341 | 2026 | 916 | 1352 | 474 | 289 | 361 | 0 | 831 | 669 | 46.7 | 66.7 | 35.1 | 124.9 | 80.5 |
| T4 | 6340 | 2792 | 2873 | 1752 | 962 | 2704 | 1466 | 0 | 8424 | 6941 | 44.0 | 62.8 | 54.9 | 54.2 | 82.4 |
| T5 | 13628 | 5801 | 5962 | 2908 | 1836 | 5683 | 899 | 10326 | 18149 | 15144 | 42.6 | 50.1 | 63.1 | 15.8 | 83.4 |
| T6 | 45966 | 20504 | 21166 | 10171 | 6608 | 20233 | 2917 | 28851 | 56784 | 49851 | 44.6 | 49.6 | 65.0 | 14.4 | 87.8 |
| T7 | 31905 | 11603 | 11941 | 6552 | 3995 | 11428 | 1498 | 18689 | 39917 | 34669 | 36.4 | 56.5 | 61.0 | 13.1 | 86.9 |
| T8 | 25119 | 8600 | 8915 | 4367 | 2472 | 8463 | 1047 | 15386 | 31943 | 27452 | 34.2 | 50.8 | 56.6 | 12.4 | 85.9 |
| T9 | 24222 | 8505 | 8840 | 4669 | 2704 | 8360 | 1142 | 14890 | 30990 | 26549 | 35.1 | 54.9 | 57.9 | 13.7 | 85.7 |

### KPI P1 DỰ ĐOÁN ĐIỂM

| thang | user_predict_score_result_view_scr | user_session_start_all | kpi_p1_all_pct | user_predict_score_result_view_scr_app | user_session_start_app | kpi_p1_app_pct | target_pct |
|---|---|---|---|---|---|---|---|
| T1 | 0 | 234794 | 0.0 | 0 | 171239 | 0.0 | 5.0 |
| T2 | 0 | 230753 | 0.0 | 0 | 165410 | 0.0 | 5.0 |
| T3 | 1352 | 268274 | 0.5 | 1352 | 179332 | 0.75 | 5.0 |
| T4 | 1752 | 262974 | 0.67 | 1752 | 182589 | 0.96 | 5.0 |
| T5 | 2908 | 259384 | 1.12 | 2908 | 184617 | 1.58 | 5.0 |
| T6 | 10115 | 397678 | 2.54 | 10171 | 253671 | 4.01 | 5.0 |
| T7 | 6614 | 337750 | 1.96 | 6552 | 238109 | 2.75 | 5.0 |
| T8 | 4366 | 320840 | 1.36 | 4367 | 206000 | 2.12 | 5.0 |
| T9 | 4669 | 317098 | 1.47 | 4669 | 204636 | 2.28 | 5.0 |

---

## dau-truong.csv

_Funnel tính năng Đấu trường (từ T5). 6 dòng gốc._

| thang | arena_home_view | arena_event_detail_view | arena_exam_start | arena_exam_submit | arena_exam_abandon | arena_season_result_view | arena_leaderboard_view | entry_rate_pct | xem_chi_tiet_pct | hoan_thanh_pct | bo_giua_chung_pct | luot_nop_tren_user | upgrade_card_ctr_pct | het_luot_upgrade_ctr_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T5 | 13912 | 1160 | 1954 | 1226 | 453 | 1528 | 899 | 14.0 | 8.3 | 62.7 | 23.2 | 1.11 | 14.6 | 42.1 |
| T6 | 39653 | 2967 | 5130 | 3218 | 1376 | 4573 | 2558 | 12.9 | 7.5 | 62.7 | 26.8 | 1.17 | 16.2 | 47.5 |
| T7 | 33026 | 1440 | 2503 | 1564 | 620 | 3385 | 1716 | 7.6 | 4.4 | 62.5 | 24.8 | 1.07 | 10.6 | 34.2 |
| T8 | 24604 |  | 1 | 1 | 1 | 2257 | 1065 |  |  |  |  |  |  |  |
| T9 | 28226 | 1002 | 1933 | 862 | 774 | 2853 | 1434 | 6.8 | 3.5 | 44.6 | 40.0 | 1.07 | 16.3 | 38.0 |

---

## monetization.csv

_Phễu premium, nguồn màn khoá, chọn gói, phương thức thanh toán. 57 dòng gốc._

### PHỄU PREMIUM

| thang | checkout_2026 | abandonment_2026_pct | iap_tren_checkout_2026_pct | iap_ios_tren_checkout_ios_2026_pct | checkout_2025 | abandonment_2025_pct | iap_tren_checkout_2025_pct | iap_ios_tren_checkout_ios_2025_pct | premium_scr_view_2026 | ctr_goi_2026_pct | ctr_goi_android_2026_pct | ctr_goi_ios_2026_pct | checkout_yoy_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | 11948 | 67.8 | 5.0 | 9.2 | 7346 | 64.9 | 8.1 | 16.3 | 51663 | 20.5 | 27.6 | 10.2 | 62.6 |
| 02 | 13150 | 66.8 | 4.6 | 9.2 | 8000 | 64.8 | 7.0 | 11.7 | 49981 | 22.8 | 30.3 | 11.6 | 64.4 |
| 03 | 14932 | 68.0 | 5.7 | 9.9 | 9705 | 68.1 | 7.1 | 11.9 | 59472 | 21.4 | 29.9 | 11.5 | 53.9 |
| 04 | 16349 | 66.3 | 5.8 | 10.4 | 8552 | 65.2 | 8.3 | 14.4 | 58460 | 23.6 | 35.0 | 11.5 | 91.2 |
| 05 | 17699 | 66.7 | 5.1 | 10.4 | 10111 | 63.8 | 7.1 | 12.3 | 59108 | 25.5 | 37.2 | 11.1 | 75.0 |
| 06 | 34336 | 61.9 | 6.2 | 12.1 | 20399 | 51.6 | 7.0 | 11.7 | 91253 | 29.3 | 44.5 | 11.3 | 68.3 |
| 07 | 20979 | 67.9 | 5.9 | 10.9 | 21689 | 52.2 | 6.0 | 10.0 | 85870 | 19.8 | 29.1 | 9.1 | -3.3 |
| 08 | 15517 | 70.6 | 6.9 | 12.2 | 15181 | 62.7 | 5.4 | 8.1 | 69181 | 19.0 | 25.3 | 11.4 | 2.2 |
| 09 | 15926 | 70.8 | 6.8 | 11.8 | 17700 | 58.3 | 5.3 | 7.1 | 71497 | 18.7 | 25.2 | 11.2 | -10.0 |

### CTR THEO MARKET

| market | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T9_2025_tham_khao |
|---|---|---|---|---|---|---|---|---|---|---|
| Japan | 16.0 | 19.6 | 19.5 | 21.0 | 21.5 | 23.9 | 17.5 | 19.4 | 17.8 | 27.3 |
| Indonesia | 25.5 | 26.9 | 25.1 | 25.7 | 24.5 | 27.8 | 20.6 | 18.4 | 19.8 | 100.0 |
| Vietnam | 15.1 | 17.8 | 17.0 | 18.1 | 18.5 | 16.6 | 13.6 | 13.0 | 13.9 | 25.9 |
| Taiwan | 14.8 | 14.4 | 15.0 | 17.5 | 17.9 | 19.7 | 15.7 | 16.5 | 14.8 | 21.6 |
| South Korea | 14.9 | 16.1 | 11.6 | 15.3 | 22.4 | 18.3 | 13.5 | 13.9 | 14.4 | 58.1 |

### PHƯƠNG THỨC THANH TOÁN

| thang | store | bank | code | store_pct | bank_pct | code_pct | web_bank_paypal_foreign |
|---|---|---|---|---|---|---|---|
| 01 | 1857 | 792 | 812 | 53.7 | 22.9 | 23.5 | 180 |
| 02 | 2221 | 1282 | 808 | 51.5 | 29.7 | 18.7 | 298 |
| 03 | 2714 | 1660 | 1206 | 48.6 | 29.7 | 21.6 | 362 |
| 04 | 2944 | 1776 | 1339 | 48.6 | 29.3 | 22.1 | 365 |
| 05 | 2737 | 1861 | 1194 | 47.3 | 32.1 | 20.6 | 367 |
| 06 | 5087 | 3067 | 2175 | 49.2 | 29.7 | 21.1 | 816 |
| 07 | 2980 | 1893 | 1153 | 49.5 | 31.4 | 19.1 | 390 |
| 08 | 2854 | 1662 | 1086 | 50.9 | 29.7 | 19.4 | 414 |
| 09 | 2930 | 1829 | 1176 | 49.4 | 30.8 | 19.8 | 528 |

### LÝ DO MUA 9T

| ly_do | user_9T | ty_trong_pct |
|---|---|---|
| openexam | 3293 | 35.0 |
| openpractice | 2272 | 24.1 |
| removeads | 1184 | 12.6 |
| openroadmap | 901 | 9.6 |
| motivation | 573 | 6.1 |
| offline | 567 | 6.0 |
| opentheory | 352 | 3.7 |
| syncdata | 128 | 1.4 |
| lovebrand | 79 | 0.8 |
| other | 68 | 0.7 |

### NGHE / ĐỌC

| thang | nghe_home_click | nghe_start | nghe_unlock_view | nghe_unlock_upgrade_pct | doc_home_click | doc_start | doc_unlock_view | doc_unlock_upgrade_pct |
|---|---|---|---|---|---|---|---|---|
| 01 | 17309 | 3340 | 4992 | 46.3 | 16762 | 3473 | 4035 | 37.5 |
| 02 | 17221 | 3356 | 5655 | 48.8 | 18485 | 3645 | 4839 | 40.1 |
| 03 | 19353 | 3270 | 6912 | 48.8 | 19626 | 3577 | 5619 | 39.2 |
| 04 | 21895 | 3783 | 7451 | 50.8 | 21832 | 4032 | 6319 | 42.5 |
| 05 | 21398 | 3940 | 7435 | 51.8 | 21392 | 4206 | 6397 | 41.2 |
| 06 | 28203 | 5087 | 10288 | 48.9 | 28714 | 5595 | 8845 | 40.8 |
| 07 | 23372 | 4855 | 7481 | 46.6 | 24710 | 4818 | 6107 | 35.8 |
| 08 | 19367 | 3328 | 6728 | 46.8 | 20558 | 3355 | 5641 | 37.4 |
| 09 | 20108 | 2306 | 8422 | 46.0 | 21998 | 2494 | 7975 | 36.4 |

---

## don-hang-sku.csv

_Số đơn theo nhóm SKU × tháng. 11 dòng gốc._

| Nhóm SKU | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| 12M | 859 | 860 | 1156 | 1076 | 986 | 1707 | 1283 | 1485 | 1426 |
| 3M | 180 | 192 | 386 | 492 | 500 | 456 | 181 | 251 | 445 |
| Lifetime | 126 | 126 | 155 | 134 | 143 | 217 | 222 | 173 | 156 |
| 6M | 8 | 9 | 9 | 22 | 14 | 31 | 9 | 8 | 7 |
| 12M + Đề dự đoán | 0 | 0 | 0 | 0 | 0 | 210 | 105 | 1 | 0 |
| Premium Plus | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| Cross-sell: Đề dự đoán lẻ | 0 | 0 | 0 | 1 | 0 | 1302 | 308 | 0 | 0 |
| Cross-sell: JFT | 79 | 78 | 87 | 92 | 79 | 123 | 102 | 93 | 109 |
| Cross-sell: JLCT/JOPT/Full Test | 2 | 5 | 0 | 1 | 0 | 2 | 0 | 0 | 0 |
| Gói tặng (doanh thu 0) | 63 | 166 | 10 | 101 | 96 | 39 | 263 | 18 | 38 |

---

## action-scorecard.csv

_Scorecard 53 action product T1–T9 (KPI, kết quả, trạng thái). 54 dòng gốc._

| Tháng | Action | Trục | KPI | Kết quả | Trạng thái | 🚦 | Nguồn |
|---|---|---|---|---|---|---|---|
| T1 | Kiểm duyệt ~4.000 audio | Content-Quality | Giảm tỉ lệ <4 sao Luyện nghe KR, TW | TW 20,39%→15,09%; KR 27,22%→18,42% | Đạt | 🟢 | 2026-Q1-jlpt-action-converted |
| T1 | Sửa lỗi tồn giải thích KR + TW | Content-Quality | Hoàn thiện | Xong 18/01 (KR), 31/01 (TW) | Hoàn thành (chỉ output) | 🟢 | 2026-Q1-jlpt-action-converted |
| T1 | Cải thiện ngôn ngữ App KR + TW | Market TW-KR-ID | Tăng feature adoption core | CSAT TW 4,27→4,33; KR 4,20→4,23 (không đo adoption) | Đạt | 🟢 | 2026-Q1-jlpt-action-converted |
| T1 | Gán nhãn cá nhân hóa câu hỏi | Trục 1 Depth | Hoàn thiện | Xong 10/3, đã lên DB | Hoàn thành (chỉ output) | 🟢 | 2026-Q1-jlpt-action-converted |
| T1 | Thay đổi FlexZone (luồng chuyển đổi) | Monetization | Tăng CR | Không thấy khác biệt CR | Không đo được | ⚪ | 2026-Q1-jlpt-action-converted |
| T1 | A/B test màn Payment | Monetization | Tăng CR | Android v3 tốt hơn có ý nghĩa; iOS chờ sửa icon | Đạt | 🟢 | 2026-Q1-jlpt-action-converted |
| T1 | A/B test tăng giá 10% | Monetization | Tìm mốc giá | AOV 901.880→1.049.165; JP, KR tăng được | Đạt | 🟢 | 2026-Q1-jlpt-action-converted |
| T1 | Thay ngữ pháp nguồn Bunpro | Content-Quality | Giảm rủi ro pháp lý | Đang trao đổi luật sư | Không đo được | ⚪ | 2026-Q1-jlpt-action-converted |
| T1 | Sự kiện biết điểm | Monetization | Tăng CR | CR 1,11%→0,81%; 1 user áp mã | Không đạt | 🔴 | 2026-Q1-jlpt-action-converted |
| T2 | AI dự đoán điểm | Trục 1 Depth | Tăng tỉ lệ hoàn thành test | Thiếu event | Thiếu event | ⚪ | 2026-Q1-jlpt-action-converted |
| T2 | Hồ sơ học tập v1 | Trục 0 Retention | Tăng Retention | Thiếu event | Thiếu event | ⚪ | 2026-Q1-jlpt-action-converted |
| T2 | Bộ đề JLCT (web) | Market TW-KR-ID | Tăng doanh thu Indo | 1 đơn / 302 traffic | Không đạt | 🔴 | 2026-Q1-jlpt-action-converted |
| T2 | Sửa giải thích KR + TW (đợt 2) | Content-Quality | Hoàn thiện | — | Không đo được | ⚪ | 2026-Q1-jlpt-action-converted |
| T2 | Đánh giá độ chính xác đề dự đoán T12/2025 | Content-Quality | Hoàn thiện | — | Hoàn thành (chỉ output) | 🟢 | 2026-Q1-jlpt-action-converted |
| T2 | Số tài khoản chuyển khoản MM + TW | Monetization | Tăng CR thị trường mục tiêu | TW đã bỏ CK; MM không khác biệt | Không đo được | ⚪ | 2026-Q1-jlpt-action-converted |
| T2 | Event Ramadan Indo | Market TW-KR-ID | Tăng CR Indo | CR +40–50% nhưng doanh thu không tăng, không quy được cho event | Không đo được | ⚪ | 2026-Q1-jlpt-action-converted |
| T3 | Module tạo Đề thi thử | Content-Quality | Hoàn thiện | Đang triển khai (chuyển kỳ) | Đang triển khai | ⚪ | 2026-Q1-jlpt-action-converted |
| T3 | Fine-tune dịch giải thích tiếng Hàn | Content-Quality | Giảm review xấu | Chuyển T4 | Đang triển khai | ⚪ | 2026-Q1-jlpt-action-converted |
| T3 | Module tạo Đề dự đoán | Monetization | Hoàn thiện | Chuyển T5–T6 | Đang triển khai | ⚪ | 2026-Q1-jlpt-action-converted |
| T3 | Cải thiện Hồ sơ học tập (AI xác suất đạt mục tiêu) | Trục 0 Retention | Tăng Retention | Hoàn thành placement 46% < Roadmap ~50% | Không đạt | 🔴 | 2026-Q1-jlpt-action-converted |
| T4 | Đấu trường JLPT (publish 06/05) | Trục 0 Retention | Tăng stickiness WAU/MAU (action log) · +10% Retention (plan Q2) | Log ghi Đạt theo tiến độ. Đo lại: DAU/MAU T5–T9 so cùng kỳ −0,31→+0,21pp; D30 YoY dao động −8,8%→+5,5%; reach arena_home 11–13% MAU; T9 chặng 1 đạt 35,9% KPI lượt thi | Không đạt | 🔴 | 2026-Q2-jlpt-action-converted + tính bổ sung GA4 |
| T4 | Khóa luyện tập MM/KR/TH (A/B) | Monetization | +5% CR KR, TH | Không có ý nghĩa thống kê | Không đạt | 🔴 | 2026-Q2-jlpt-action-converted |
| T4 | Fine-tune tool giải thích tiếng Hàn | Content-Quality | Tăng CSAT KR (trước 4,2) | CSAT tiếng Hàn T8 79,4% (n=68) so với T1–T7 84,7% | Không đạt | 🔴 | 2026-Q2-jlpt-action-converted + 2026-Q4-JLPT-plan |
| T4 | Bỏ Login để Purchase | Monetization | Tăng CR TW, US | — | Chưa triển khai | ⚪ | 2026-Q2-jlpt-action-converted |
| T4 | Khóa giải thích câu khó TW | Monetization | +5% CR TW | Không tăng CR; tracking mất từ 27/4 | Không đạt | 🔴 | 2026-Q2-jlpt-action-converted + tw_explanation_lock_effectiveness_analysis |
| T4 | Responsive Web | Infra-tracking | Hoàn thành | Hoàn thành | Hoàn thành (chỉ output) | 🟢 | 2026-Q2-jlpt-action-converted |
| T5 | Learning Profile thành màn mặc định + gộp placement Roadmap | Trục 0 Retention | Tăng % user có điểm dự đoán | 4,52%→9,63% | Đạt | 🟢 | 2026-Q2-jlpt-action-converted |
| T5 | Công nghệ gen đề thi | Content-Quality | Hoàn thành | Gen được toàn bộ dạng | Đạt | 🟢 | 2026-Q2-jlpt-action-converted |
| T5 | Fine-tune giải thích TW | Content-Quality | Tăng CSAT TW | CSAT TW 4,33→4,48 | Đạt | 🟢 | 2026-Q2-jlpt-action-converted |
| T5 | Dashboard / daily report hành vi user | Infra-tracking | Hoàn thành | Daily report trên repo | Hoàn thành (chỉ output) | 🟢 | 2026-Q2-jlpt-action-converted |
| T5 | Cải thiện giao diện Web JLPT | Infra-tracking | Hoàn thành | Chưa đạt yêu cầu, chuyển cùng đề dự đoán web | Chưa có verdict | ⚪ | 2026-Q2-jlpt-action-converted |
| T5 | Tab Ngữ pháp (thay nội dung bị gỡ) | Content-Quality | Hoàn thành | Đúng hạn | Đạt | 🟢 | 2026-Q2-jlpt-action-converted |
| T6 | Đề dự đoán lên App (combo, bỏ bán lẻ) | Monetization | +25% CR thị trường chính | CR T6 2,57% vs 1,76% (+46% YoY). Cả mùa T6+T7: CR 2,22% vs 1,99% (+11,6%), doanh thu +34%. Đơn đề DĐ ~2.360 (lẻ 2.030 + combo 332) < T12/2025 ~2.700 | Đạt một phần | 🟡 | 2026-Q2-jlpt-action-converted + tính bổ sung |
| T6 | Module ôn lý thuyết | Trục 1 Depth | Hoàn thành | Hoàn thành | Hoàn thành (chỉ output) | 🟢 | 2026-Q2-jlpt-action-converted |
| T6 | Làm + tải đề dự đoán trên Web | Monetization | Hoàn thành | Hoàn thành | Hoàn thành (chỉ output) | 🟢 | 2026-Q2-jlpt-action-converted |
| T6 | Phòng thi ảo | Monetization | +10% CR tuần sát thi | Hủy: không đủ value | Hủy | ⚪ | 2026-Q2-jlpt-action-converted |
| T6 | Thêm điểm chạm paywall Arena/LP, sửa luồng thi | Monetization | — | Không có KPI, không có kết quả | Chưa có verdict | ⚪ | 2026-Q2-jlpt-action-converted |
| T6 | AI Companion (chatbot) | Trục 1 Depth | +10% TOS | — | Chưa triển khai | ⚪ | 2026-Q2-jlpt-action-converted |
| T6 | Zone tăng điểm (luyện câu hay sai) | Trục 0 Retention | Tăng stickiness | — | Chưa triển khai | ⚪ | 2026-Q2-jlpt-action-converted |
| T7 | Event sinh nhật (wrapped + vòng quay) | Trục 0 Retention | Tăng engagement | Tham gia 0,64% (≥30%); sticky 1,75% (≥25%) | Không đạt | 🔴 | 2026-07-product-quarterly-report-q3-converted + 2026-07-birthday-event-tracking |
| T7 | Chuẩn bị đề dự đoán T12 | Monetization | ≥2.700 đơn (Q4) | Đang triển khai | Đang triển khai | ⚪ | 2026-07-product-quarterly-report-q3-converted |
| T7 | Xử lý bản quyền đề thi (gen lại nghe JLPT/JFT, xóa ngữ pháp) | Content-Quality | — | Hoàn thành | Hoàn thành (chỉ output) | 🟢 | 2026-07-product-quarterly-report-q3-converted |
| T7 | UI/UX dạng nhiều câu con, chuyển phần thi thử | Content-Quality | Tăng TOS | Hoàn thành, không đo | Không đo được | ⚪ | 2026-07-product-quarterly-report-q3-converted |
| T7 | Cá nhân hóa lộ trình học/thi dài ngày | Trục 0 Retention | Tăng tỉ lệ luyện tập & làm test | Không có trong action T7 thực tế; T9 ghi "review lại độ ưu tiên"; không thấy event mới | Chưa triển khai | ⚪ | 2026-Q3-jlpt-action-converted + 2026-08-product-quarterly-report-q3-converted |
| T8 | Báo cáo học tập 3 tầng (kèm Flexzone) | Trục 1 Depth | Tăng tỉ lệ luyện tập | View báo cáo 30% lượt submit; CR sang paywall 10,5% (1 đơn); ~400 chứng chỉ duyệt | Đạt | 🟢 | 2026-08-product-quarterly-report-q3-converted |
| T8 | Flexzone (dữ liệu điểm thật, biết điểm) | Monetization | Tăng doanh thu giai đoạn biết điểm | ~400 chứng chỉ (×4 kỳ trước); doanh thu T8 +17,0% YoY chủ yếu sau biết điểm; click paywall trong Flexzone chỉ 1–3 user/tháng | Đạt một phần | 🟡 | 2026-08-product-quarterly-report-q3-converted + tính bổ sung GA4 |
| T8 | Cải thiện chất lượng audio nghe | Content-Quality | Tăng TOS | Thiếu nhân sự AI | Chưa triển khai | ⚪ | 2026-08-product-quarterly-report-q3-converted |
| T8 | Mở free N4/N5 thị trường KR | Market TW-KR-ID | Tăng retention KR | Revenue KR/ngày +70%; D1 user mới N4/N5 13,2%→25,0% (p≈0,06); engagement dưới seasonal | Đạt một phần | 🟡 | 2026-08-27-kr-free-n4n5-tracking (private) |
| T8 | Đấu trường: chế độ phòng thi ảo | Trục 0 Retention | Tăng retention | Mới ở bước Research | Chưa triển khai | ⚪ | 2026-07-product-quarterly-report-q3-converted |
| T9 | Zone tăng điểm (kho lỗi hay sai) | Trục 0 Retention | Cải thiện điểm dự đoán | Không có event mới trong T9 | Chưa triển khai | ⚪ | 2026-08-product-quarterly-report-q3-converted + GA4 |
| T9 | AI Tutor / Migii Sensei | Trục 1 Depth | Tăng engagement | ai_sensei_* ≤8 user (test nội bộ); launch 05/10 | Chưa triển khai | ⚪ | 2026-08-product-quarterly-report-q3-converted + GA4 |
| T9 | Đấu trường chặng 1 (vận hành) | Trục 0 Retention | ≥4.000 lượt thi | 1.436 lượt (35,9%); arena_exam_start 1.933 user, submit 862 (45%) | Không đạt | 🔴 | 2026-09-marketing-migii-jlpt + GA4 |
| T9 | Cải thiện UI/UX theo feedback | Content-Quality | Tăng TOS | Không có bằng chứng triển khai | Chưa có verdict | ⚪ | 2026-Q3-jlpt-action-converted |

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/01-Product/JLPT/2026-10-07-jlpt-t1-t9-bao-cao.md]] — Báo cáo tổng kết Migii JLPT T1–T9/2026
- [[Data_review_2026/05-Khach-hang/2026-10-07-csat-feedback-jlpt-converted.md]] — CSAT feedback JLPT theo chủ đề
- [[knowledge/operational-history/migii-jlpt-operational-history.md]] — Lịch sử vận hành Migii JLPT
- [[reports/yearly/2026-product.md]] — Review Product 2026 — Migii & Thị trường
