---
title: "Migii TOPIK — Data raw & cách tính: đánh giá hiệu quả tính năng T1–T9/2026"
date: 2026-10-07
role: product
product: migii-topik
source: GA4 Data API (property TOPIK) · BigQuery migiitopik.analytics_309406280 · data/raw/purchase-history-2024-06_2026-10.xlsx · báo cáo marketing tháng
tags: [topik, data-review-2026, feature-effectiveness, raw-data]
---

# Migii TOPIK — Data raw & cách tính (T1–T9/2026)

File này chứa **toàn bộ số liệu thô** dùng trong báo cáo [[2026-10-06-topik-feature-effectiveness-t1-t9]], kèm **định nghĩa, công thức và truy vấn** để kiểm tra lại hoặc tái lập. Bản bảng tính nằm cạnh file này: `2026-10-07-migii-topik-feature-data-t1-t9.xlsx` (15 sheet, nội dung giống mục 2).

## 1. Tóm tắt nguồn & quy ước

| Hạng mục | Quy ước |
|---|---|
| Kỳ dữ liệu | 01/01–30/09/2026. Chạy query ngày 06–07/10/2026 |
| Xu hướng T1–T9 | GA4 Data API (`ga4_run_report`, product=topik). Toán tử filter `*=` là **full-match regex** |
| Phân tích sâu | BigQuery `migiitopik.analytics_309406280.events_*`, **chỉ có dữ liệu từ 06/08/2026** |
| User chủ động | GA4: `activeUsers` với `eventName*=(user_engagement\|screen_view)`. BQ: user có ≥1 event ngoài `notification_*`, `app_remove`, `app_update`, `os_update`, `app_clear_data`, `app_exception`, `firebase_campaign`, `session_start`, **`EPS`** (event tự động), `first_open` |
| Đơn hàng | Sheet TOPIK của `data/raw/purchase-history-2024-06_2026-10.xlsx`, giao dịch active=1, dedupe theo `order_id`, theo `thoi_gian_tao` (GMT+7) |
| Doanh thu | Báo cáo marketing tháng (Power BI): T1 405,1 · T2 363,0 · T3 618,3 · T4 503,9 · T5 336,5 · T6 409,7 · T7 376,9 · T8 468,04 · T9 413,36 (triệu VND) |
| Số đã QC lại (06/10) | DAU/MAU T9 = **7,75%** (BQ) / 6,86% (GA4), không phải 8,8% (do event `EPS`). Tỷ lệ bấm nâng cấp Luyện tập phải gộp `practice_unclock_click` (từ v1.9.99), ra ~25–29% từ T2 |

## 2. Bảng số liệu thô

### 1. Nền tảng theo tháng (MAU, NU, engagement, practice adoption, doanh thu)

Sheet xlsx: `1_Nen_tang`

> Nguồn: GA4 Data API, product=topik, 01/01–30/09/2026. Doanh thu: báo cáo marketing tháng (reports/monthly/marketing/migii-topik, Q1 report).

| Chỉ số | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| MAU chủ động (GA4, user_engagement\|screen_view) | 56.277 | 46.472 | 63.412 | 61.727 | 52.541 | 68.101 | 66.934 | 60.951 | 53.520 |
| activeUsers thô (mọi event) | 59.213 | 48.383 | 67.101 | 65.518 | 55.967 | 72.322 | 69.863 | 64.372 | 56.624 |
| % loại bỏ (thô → chủ động) | 5 | 3,9 | 5,5 | 5,8 | 6,1 | 5,8 | 4,2 | 5,3 | 5,5 |
| New users | 27.375 | 18.998 | 34.446 | 32.117 | 24.013 | 40.993 | 36.072 | 30.697 | 24.441 |
| Phút engagement / MAU / tháng | 22,5 | 21,1 | 29,3 | 28 | 24 | 20,8 | 21 | 21,8 | 23 |
| Session / MAU | 2,59 | 2,41 | 2,9 | 2,81 | 2,78 | 2,49 | 2,61 | 2,63 | 2,65 |
| Practice adoption (Nghe∪Đọc∪Viết∪Nói) % MAU | 33,1 | 28,4 | 36,9 | 37,2 | 34 | 37,1 | 36,9 | 37,3 | 35,6 |
| Doanh thu (triệu VND, BC marketing) | 405,1 | 363 | 618,3 | 503,9 | 336,5 | 409,7 | 376,9 | 468,04 | 413,36 |

### 2. Reach tính năng (% MAU chủ động) + regex event

Sheet xlsx: `2_Reach_%MAU`

> Reach = user có ≥1 event khớp regex (full-match) / MAU chủ động. Ô trống = tính năng chưa có.

| Tính năng | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | Regex eventName |
|---|---|---|---|---|---|---|---|---|---|---|
| Từ vựng | 40,7 | 35,9 | 44,5 | 42,9 | 41,9 | 43,8 | 44,1 | 42,6 | 40,5 | theory_vocab_.*\|vocab_.*\|theory_(custom\|all_custom\|create_custom\|unlearned)_notebook.* |
| Ngữ pháp | 27,3 | 22,7 | 29,5 | 28,2 | 25,9 | 24,7 | 25,6 | 24,8 | 22 | theory_gram_.* |
| Nghe | 23,1 | 20,2 | 25,4 | 25,6 | 23,6 | 27,1 | 27,2 | 27,5 | 25,2 | listen_topik.* |
| Đọc | 21,7 | 18,6 | 24,7 | 25,1 | 22,2 | 23,8 | 23,4 | 23,9 | 23,5 | read_topik.* |
| Lộ trình | 13,6 | 11,5 | 16,1 | 16,5 | 15,9 | 19,1 | 19,4 | 18,9 | 17,3 | roadmap_(started_click\|continue_click\|start_click\|doing_scr_view\|day_scr_view\|practice_.*\|assessment_.*\|exam_.*\|result_scr_view\|submit_click)\|RoadmapEvaluatePrepareScreen |
| Đề thi TOPIK | 17,8 | 15,3 | 19,3 | 17,7 | 14,1 | 13,9 | 14,3 | 14,8 | 15,8 | exam_topik.*\|exam_full_doing_scr_view |
| Video | 11,1 | 9,8 | 16,6 | 15,5 | 14,7 | 15,5 | 15 | 13,2 | 12,1 | video_.* |
| Đấu trường TV |  |  |  |  |  | 0,6 | 7,9 | 14,5 | 13 | arena_vocab_(overview\|mission\|mode\|prepare\|level\|start\|xp\|result\|answer\|kimbap\|paywall\|leaderboard\|practice\|no_more\|home_banner_click).* |
| Đấu trường TOPIK |  |  | 11,5 | 18,6 | 14,7 | 16,6 | 15,2 | 12,2 | 11,9 | topik_(arena\|lucky).* |
| TV nâng cao | 12,7 | 9,8 | 12,9 | 12,2 | 11,2 | 11,2 | 11,4 | 10,6 | 9,5 | theory_advance_.* |
| Làm lại câu sai | 2,7 | 2,2 | 3,3 | 3,3 | 3,4 | 3,8 | 7,3 | 7,5 | 7,3 | redo_wrong.*\|wrong_drill.* |
| Viết | 5 | 3,8 | 5,8 | 5,8 | 4,7 | 4,2 | 4,2 | 4,3 | 4,9 | write_.* |
| EPS | 4 | 3,7 | 4,8 | 6,5 | 4,6 | 4,7 | 4,5 | 3,8 | 3,1 | eps_(feature_click\|learn_click\|section_click\|review.*\|spec.*\|practice_start\|interview.*\|registration.*\|physical.*\|work.*\|competency.*\|specialization.*)\|listen_eps.*\|read_eps.*\|exam_eps.* |
| Tra cứu | 3,3 | 2,5 | 3,1 | 3,3 | 3,4 | 4,1 | 4,7 | 4,7 | 4,3 | search_verb_.*\|home_dictionary_.*\|theory_dictionary_.* |
| Nói | 2,9 | 2,3 | 3,2 | 3,3 | 2,7 | 2,7 | 2,8 | 3 | 2,9 | speak_.* |
| Phát âm | 1,5 | 1,2 | 1,2 | 1,7 | 1,9 | 2,9 | 2,8 | 2,6 | 2,2 | pron_lesson.* |
| Tài liệu | 14,5 | 11,6 | 15,7 | 14,9 | 12,1 | 12,6 | 6,3 | 0,4 | 0,4 | document_.* |

### 3. Số user theo tính năng (tử số của reach)

Sheet xlsx: `3_Users_tinh_nang`

| Tính năng | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| Từ vựng | 22.888 | 16.702 | 28.221 | 26.507 | 21.993 | 29.848 | 29.548 | 25.944 | 21.682 |
| Ngữ pháp | 15.354 | 10.568 | 18.706 | 17.383 | 13.593 | 16.832 | 17.119 | 15.102 | 11.776 |
| Nghe | 12.999 | 9.365 | 16.097 | 15.821 | 12.381 | 18.476 | 18.236 | 16.752 | 13.490 |
| Đọc | 12.217 | 8.649 | 15.682 | 15.507 | 11.651 | 16.227 | 15.646 | 14.578 | 12.589 |
| Lộ trình | 7.629 | 5.358 | 10.211 | 10.195 | 8.340 | 13.014 | 12.953 | 11.533 | 9.243 |
| Đề thi TOPIK | 10.043 | 7.114 | 12.207 | 10.920 | 7.409 | 9.480 | 9.575 | 9.040 | 8.480 |
| Video | 6.244 | 4.540 | 10.554 | 9.598 | 7.718 | 10.579 | 10.035 | 8.069 | 6.501 |
| Đấu trường TV | 0 | 0 | 0 | 0 | 0 | 429 | 5.297 | 8.808 | 6.945 |
| Đấu trường TOPIK | 0 | 0 | 7.321 | 11.503 | 7.742 | 11.335 | 10.189 | 7.454 | 6.372 |
| TV nâng cao | 7.167 | 4.547 | 8.176 | 7.552 | 5.874 | 7.630 | 7.661 | 6.464 | 5.100 |
| Làm lại câu sai | 1.495 | 1.034 | 2.077 | 2.013 | 1.797 | 2.580 | 4.903 | 4.572 | 3.921 |
| Viết | 2.818 | 1.787 | 3.670 | 3.609 | 2.481 | 2.855 | 2.818 | 2.644 | 2.607 |
| EPS | 2.231 | 1.717 | 3.036 | 4.024 | 2.393 | 3.224 | 3.040 | 2.303 | 1.671 |
| Tra cứu | 1.857 | 1.177 | 1.989 | 2.013 | 1.795 | 2.812 | 3.162 | 2.843 | 2.321 |
| Nói | 1.657 | 1.092 | 2.002 | 2.029 | 1.395 | 1.809 | 1.843 | 1.849 | 1.578 |
| Phát âm | 866 | 577 | 782 | 1.031 | 993 | 1.978 | 1.892 | 1.569 | 1.154 |
| Tài liệu | 8.151 | 5.385 | 9.949 | 9.167 | 6.353 | 8.566 | 4.212 | 259 | 208 |

### 4. Độ sâu (event/user/tháng)

Sheet xlsx: `4_Do_sau_ev_per_user`

> Độ sâu = eventCount / users của tính năng trong tháng.

| Tính năng | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| Từ vựng | 19,2 | 17,7 | 19,7 | 19 | 18,3 | 19,3 | 20,1 | 20,4 | 23,1 |
| Ngữ pháp | 15,4 | 11,5 | 12 | 12,6 | 12,4 | 10 | 9,8 | 9,9 | 10,7 |
| Nghe | 7,4 | 7,4 | 8 | 8,2 | 7,9 | 7,3 | 7,5 | 8,6 | 9,8 |
| Đọc | 8,2 | 9,3 | 10,4 | 10,5 | 10,5 | 8,5 | 9 | 10,9 | 12,8 |
| Lộ trình | 7,4 | 7,4 | 7,4 | 7,4 | 7,1 | 6,7 | 7 | 7,4 | 7,4 |
| Đề thi TOPIK | 11,4 | 10,5 | 13,2 | 12,9 | 12,3 | 10,8 | 9,6 | 9,8 | 10,9 |
| Video | 5,2 | 4,4 | 4,3 | 4,4 | 4,3 | 4,1 | 4,5 | 4,4 | 4,3 |
| Đấu trường TV |  |  |  |  |  | 2,7 | 9,7 | 7,6 | 6,4 |
| Đấu trường TOPIK |  |  | 1,9 | 1,9 | 1,5 | 1,5 | 1,5 | 1,5 | 1,4 |
| TV nâng cao | 10,8 | 10,6 | 10,2 | 11,2 | 12 | 10,5 | 10,9 | 12,9 | 11,1 |
| Làm lại câu sai | 1,2 | 1,3 | 1,3 | 1,3 | 1,3 | 2,2 | 3,6 | 3,9 | 3,9 |
| Viết | 8,6 | 7,9 | 10 | 10,2 | 9,8 | 8,6 | 8,2 | 9 | 10,1 |
| EPS | 11,3 | 12,3 | 14,8 | 13,2 | 20,4 | 20 | 22 | 20,6 | 18,3 |
| Tra cứu | 3,6 | 3,4 | 3,7 | 3,6 | 3,6 | 3,4 | 3,5 | 3,4 | 3,5 |
| Nói | 6,4 | 6,1 | 6,1 | 6,2 | 6,2 | 6 | 6,1 | 6,2 | 6,1 |
| Phát âm | 6,7 | 6,5 | 7 | 7,2 | 7,1 | 7,3 | 7,1 | 7,5 | 6,5 |
| Tài liệu | 6,3 | 5,9 | 6,2 | 6,3 | 6,9 | 6,4 | 6,1 | 8,2 | 4,9 |

### 5. Completion: user start / user done / %

Sheet xlsx: `5_Completion`

> Completion (user-level) = user done / user start trong cùng tháng.

| Tính năng | Cặp event | Dòng | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Nghe TOPIK I | listen_topikI_part_start_click → listen_topikI_part_submit_click | Start | 5.343 | 3.797 | 6.766 | 6.652 | 5.231 | 8.531 | 8.519 | 7.458 | 5.636 |
|  |  | Done | 2.212 | 1.591 | 2.847 | 2.964 | 2.093 | 3.493 | 3.468 | 3.099 | 2.605 |
|  |  | % Completion | 41,4 | 41,9 | 42,1 | 44,6 | 40 | 40,9 | 40,7 | 41,6 | 46,2 |
| Nghe TOPIK II | listen_topikII_part_start_click → listen_topikII_part_submit_click | Start | 2.403 | 1.789 | 3.042 | 2.913 | 2.058 | 2.878 | 2.737 | 2.591 | 2.281 |
|  |  | Done | 979 | 690 | 1.235 | 1.180 | 799 | 1.115 | 1.125 | 1.094 | 997 |
|  |  | % Completion | 40,7 | 38,6 | 40,6 | 40,5 | 38,8 | 38,7 | 41,1 | 42,2 | 43,7 |
| Đọc TOPIK I | read_topikI_part_start_click → read_topikI_part_submit_click | Start | 4.127 | 2.812 | 5.149 | 5.133 | 3.802 | 5.491 | 5.545 | 4.991 | 4.158 |
|  |  | Done | 1.989 | 1.357 | 2.537 | 2.673 | 1.831 | 2.552 | 2.529 | 2.389 | 2.178 |
|  |  | % Completion | 48,2 | 48,3 | 49,3 | 52,1 | 48,2 | 46,5 | 45,6 | 47,9 | 52,4 |
| Đọc TOPIK II | read_topikII_part_start_click → read_topikII_part_submit_click | Start | 2.801 | 2.019 | 3.985 | 3.885 | 2.763 | 3.109 | 2.995 | 2.835 | 2.861 |
|  |  | Done | 839 | 1.109 | 2.466 | 2.329 | 1.701 | 1.838 | 1.793 | 1.701 | 1.780 |
|  |  | % Completion | 30 | 54,9 | 61,9 | 59,9 | 61,6 | 59,1 | 59,9 | 60 | 62,2 |
| Viết (luyện tập) | write_topikII_part_start_click → write_topikII_part_submit_click | Start | 634 | 476 | 1.206 | 1.298 | 852 | 891 | 837 | 806 | 947 |
|  |  | Done | 118 | 87 | 297 | 304 | 221 | 203 | 209 | 157 | 228 |
|  |  | % Completion | 18,6 | 18,3 | 24,6 | 23,4 | 25,9 | 22,8 | 25 | 19,5 | 24,1 |
| AI chấm Viết | write_AI_click → write_AI_grade_click | Start | 435 | 343 | 858 | 920 | 605 | 545 | 513 | 501 | 595 |
|  |  | Done | 253 | 172 | 510 | 570 | 331 | 261 | 274 | 250 | 294 |
|  |  | % Completion | 58,2 | 50,1 | 59,4 | 62 | 54,7 | 47,9 | 53,4 | 49,9 | 49,4 |
| Nói | speak_topikII_part_start_click → speak_topikII_part_submit_click | Start | 244 | 244 | 441 | 532 | 318 | 456 | 481 | 482 | 391 |
|  |  | Done | 75 | 76 | 131 | 150 | 96 | 177 | 149 | 135 | 100 |
|  |  | % Completion | 30,7 | 31,1 | 29,7 | 28,2 | 30,2 | 38,8 | 31 | 28 | 25,6 |
| Đề Full TOPIK I | exam_topikI_full_start_click → exam_topikI_full_submit_click | Start | 1.984 | 1.385 | 3.049 | 2.936 | 2.435 | 3.427 | 3.692 | 3.342 | 2.948 |
|  |  | Done | 770 | 558 | 1.209 | 1.209 | 826 | 970 | 984 | 877 | 778 |
|  |  | % Completion | 38,8 | 40,3 | 39,7 | 41,2 | 33,9 | 28,3 | 26,7 | 26,2 | 26,4 |
| Đề Full TOPIK II | exam_topikII_full_start_click → exam_topikII_full_submit_click | Start | 1.566 | 1.045 | 2.465 | 2.128 | 1.467 | 1.701 | 1.670 | 1.589 | 1.710 |
|  |  | Done | 360 | 246 | 575 | 488 | 334 | 259 | 266 | 227 | 246 |
|  |  | % Completion | 23 | 23,5 | 23,3 | 22,9 | 22,8 | 15,2 | 15,9 | 14,3 | 14,4 |
| Đề Mini TOPIK I | exam_topikI_mini_start_click → exam_topikI_mini_submit_click | Start | 1.960 | 1.321 | 2.037 | 1.644 | 801 | 842 | 820 | 793 | 740 |
|  |  | Done | 464 | 318 | 535 | 462 | 274 | 261 | 247 | 218 | 205 |
|  |  | % Completion | 23,7 | 24,1 | 26,3 | 28,1 | 34,2 | 31 | 30,1 | 27,5 | 27,7 |
| Đề Mini TOPIK II | exam_topikII_mini_start_click → exam_topikII_mini_submit_click | Start | 888 | 564 | 1.072 | 904 | 501 | 472 | 411 | 442 | 537 |
|  |  | Done | 116 | 90 | 162 | 154 | 93 | 73 | 66 | 51 | 75 |
|  |  | % Completion | 13,1 | 16 | 15,1 | 17 | 18,6 | 15,5 | 16,1 | 11,5 | 14 |
| Đề Full EPS | exam_eps_full_start_click → exam_eps_full_submit_click | Start | 215 | 170 | 391 | 447 | 390 | 488 | 534 | 415 | 275 |
|  |  | Done | 83 | 62 | 142 | 177 | 171 | 213 | 257 | 180 | 95 |
|  |  | % Completion | 38,6 | 36,5 | 36,3 | 39,6 | 43,8 | 43,6 | 48,1 | 43,4 | 34,5 |
| Lộ trình | roadmap_started_click → roadmap_result_scr_view | Start | 4.724 | 3.030 | 6.480 | 6.701 | 5.187 | 9.651 | 9.324 | 7.858 | 6.120 |
|  |  | Done | 1.821 | 1.208 | 2.407 | 2.479 | 1.777 | 3.180 | 3.099 | 2.951 | 2.332 |
|  |  | % Completion | 38,5 | 39,9 | 37,1 | 37 | 34,3 | 32,9 | 33,2 | 37,6 | 38,1 |
| Phát âm | pron_lesson_kind_click → pron_lesson_result_scr_view | Start | 866 | 577 | 782 | 1.031 | 993 | 1.978 | 1.892 | 1.569 | 1.154 |
|  |  | Done | 199 | 119 | 182 | 211 | 208 | 487 | 456 | 361 | 246 |
|  |  | % Completion | 23 | 20,6 | 23,3 | 20,5 | 20,9 | 24,6 | 24,1 | 23 | 21,3 |
| Đấu trường TV | arena_vocab_start_click → arena_vocab_result_scr_view | Start | 0 | 0 | 0 | 0 | 0 | 22 | 2.516 | 2.468 | 791 |
|  |  | Done | 0 | 0 | 0 | 0 | 0 | 13 | 1.093 | 950 | 383 |
|  |  | % Completion |  |  |  |  |  | 59,1 | 43,4 | 38,5 | 48,4 |
| Video học | video_learn_list_src_view → video_learn_detail_src_view | Start | 6.012 | 4.398 | 10.359 | 9.414 | 7.560 | 10.356 | 9.958 | 7.985 | 6.401 |
|  |  | Done | 3.418 | 2.130 | 4.815 | 4.429 | 3.431 | 4.615 | 4.743 | 3.945 | 3.156 |
|  |  | % Completion | 56,9 | 48,4 | 46,5 | 47 | 45,4 | 44,6 | 47,6 | 49,4 | 49,3 |

### 6. Phễu premium (user)

Sheet xlsx: `6_Pheu_Premium`

> premium_screen_view (Premium V2) và purchase_initiated xuất hiện từ cuối T5 → không so sánh phễu trước/sau T5 trực tiếp.

| Event (users) | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| unlock_scr_view | 8.964 | 6.035 | 10.681 | 9.678 | 5.624 | 6.419 | 6.419 | 5.934 | 5.710 |
| unlock_upgrade_click | 6.339 | 3.909 | 7.002 | 6.184 | 3.735 | 4.790 | 4.858 | 4.436 | 3.840 |
| premium_payment_scr_view | 6.884 | 4.417 | 7.718 | 6.780 | 4.225 | 6.892 | 5.903 | 5.556 | 4.515 |
| premium_screen_view (V2) | 0 | 0 | 0 | 0 | 1.637 | 18.179 | 12.363 | 11.253 | 10.043 |
| premium_mia_scr_view | 1.588 | 1.276 | 2.444 | 1.818 | 1.174 | 196 | 187 | 148 | 113 |
| purchase_initiated | 53 | 42 | 82 | 56 | 202 | 950 | 872 | 946 | 866 |
| popup_after_premium | 626 | 453 | 938 | 708 | 469 | 562 | 507 | 587 | 561 |

### 7. Nguồn vào màn thanh toán (premium_payment_scr_view × source, user)

Sheet xlsx: `7_Nguon_thanh_toan`

| source (premium_payment_scr_view) | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| theory_vocab | 2.886 | 1.922 | 3.695 | 3.324 | 2.185 | 2.870 | 3.178 | 2.839 | 2.154 |
| full_test | 2.081 | 1.389 | 2.164 | 1.500 | 464 | 295 | 251 | 371 | 320 |
| theory_grammar | 0 | 0 | 0 | 0 | 81 | 452 | 454 | 402 | 327 |
| pdf_ebook_preview | 538 | 335 | 675 | 582 | 359 | 450 | 210 | 39 | 19 |
| theory_advance | 192 | 117 | 252 | 218 | 181 | 123 | 147 | 99 | 71 |
| practice_pronun | 55 | 38 | 54 | 83 | 89 | 183 | 170 | 162 | 105 |
| practice_* (nghe/đọc/viết/nói) | 787 | 107 | 153 | 140 | 87 | 98 | 92 | 116 | 78 |
| mini/hard_test | 67 | 50 | 69 | 65 | 63 | 45 | 45 | 52 | 46 |
| (not set) | 1.237 | 990 | 1.696 | 1.616 | 1.231 | 3.164 | 2.011 | 2.123 | 1.906 |

### 8. Unlock → upgrade theo source

Sheet xlsx: `8_Unlock_by_source`

> ⚠️ Từ v1.9.99 (cuối T1/2026) nút nâng cấp của Luyện tập log bằng practice_unclock_click (không có source) thay cho unlock_upgrade_click. Dòng practice_listening/practice_reading riêng lẻ từ T2 vì vậy bị thiếu tử số; dùng dòng "practice_* (đã gộp practice_unclock_click)".

| source | Dòng | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|---|
| full_test | unlock_scr_view | 5.030 | 3.394 | 5.583 | 4.391 | 1.503 | 1.048 | 1.078 | 1.214 | 1.125 |
|  | unlock_upgrade_click | 2.170 | 1.450 | 2.286 | 1.707 | 572 | 420 | 361 | 489 | 437 |
|  | % upgrade | 43,1 | 42,7 | 40,9 | 38,9 | 38,1 | 40,1 | 33,5 | 40,3 | 38,8 |
| Luyện tập gộp (có practice_unclock_click) ✅ | unlock_scr_view | 2.686 | 1.913 | 3.803 | 3.957 | 2.670 | 3.191 | 3.658 | 3.681 | 3.121 |
|  | unlock_upgrade_click + practice_unclock_click | 925 | 522 | 1.003 | 993 | 693 | 860 | 941 | 1.079 | 901 |
|  | % upgrade | 34,4 | 27,3 | 26,4 | 25,1 | 26 | 27 | 25,7 | 29,3 | 28,9 |
| practice_listening ⚠️ chỉ event cũ, thiếu từ T2 | unlock_scr_view | 1.231 | 963 | 1.753 | 1.859 | 1.244 | 1.619 | 1.934 | 1.848 | 1.508 |
|  | unlock_upgrade_click | 417 | 100 | 159 | 172 | 101 | 106 | 125 | 142 | 116 |
|  | % upgrade | 33,9 | 10,4 | 9,1 | 9,3 | 8,1 | 6,5 | 6,5 | 7,7 | 7,7 |
| practice_reading ⚠️ chỉ event cũ, thiếu từ T2 | unlock_scr_view | 1.016 | 793 | 1.712 | 1.763 | 1.233 | 1.326 | 1.476 | 1.591 | 1.402 |
|  | unlock_upgrade_click | 242 | 43 | 84 | 102 | 66 | 71 | 53 | 67 | 54 |
|  | % upgrade | 23,8 | 5,4 | 4,9 | 5,8 | 5,4 | 5,4 | 3,6 | 4,2 | 3,9 |
| document | unlock_scr_view | 1.009 | 612 | 1.170 | 1.088 | 781 | 1.089 | 496 | 36 | 20 |
|  | unlock_upgrade_click | 536 | 334 | 670 | 582 | 358 | 450 | 210 | 38 | 18 |
|  | % upgrade | 53,1 | 54,6 | 57,3 | 53,5 | 45,8 | 41,3 | 42,3 | 105,6 | 90 |
| theory_advance | unlock_scr_view | 929 | 586 | 1.061 | 1.044 | 745 | 702 | 685 | 550 | 361 |
|  | unlock_upgrade_click | 291 | 170 | 356 | 349 | 251 | 187 | 225 | 140 | 109 |
|  | % upgrade | 31,3 | 29 | 33,6 | 33,4 | 33,7 | 26,6 | 32,8 | 25,5 | 30,2 |
| pronunciation | unlock_scr_view | 214 | 142 | 200 | 269 | 271 | 528 | 535 | 432 | 306 |
|  | unlock_upgrade_click | 54 | 36 | 54 | 83 | 89 | 182 | 170 | 162 | 105 |
|  | % upgrade | 25,2 | 25,4 | 27 | 30,9 | 32,8 | 34,5 | 31,8 | 37,5 | 34,3 |
| theory_vocab_cap | unlock_scr_view | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 163 | 1.035 |
|  | unlock_upgrade_click | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 28 | 118 |
|  | % upgrade |  |  |  |  |  |  |  | 17,2 | 11,4 |
| theory_vocab | unlock_upgrade_click (đi thẳng, không qua unlock_scr_view) | 3.043 | 2.014 | 3.866 | 3.475 | 2.346 | 3.067 | 3.418 | 3.103 | 2.351 |
| theory_vocab_gift | unlock_upgrade_click | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 49 | 438 |
| practice (mọi kỹ năng) | practice_unclock_click (nút nâng cấp mới từ v1.9.99, không có source → paywall_topik_view_scr) | 122 | 336 | 683 | 641 | 473 | 629 | 710 | 810 | 688 |

### 9. Đơn hàng theo nhóm SKU

Sheet xlsx: `9_Don_hang_SKU`

> Nguồn: data/raw/purchase-history-2024-06_2026-10.xlsx sheet TOPIK, giao dịch active=1, dedupe order_id, theo thoi_gian_tao (GMT+7).

| Nhóm SKU | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | Tổng |
|---|---|---|---|---|---|---|---|---|---|---|
| Premium TOPIK | 519 | 449 | 877 | 705 | 424 | 524 | 437 | 524 | 538 | 4.997 |
| Đề dự đoán | 0 | 0 | 95 | 101 | 50 | 69 | 29 | 1 | 6 | 351 |
| EPS | 0 | 1 | 0 | 18 | 39 | 26 | 40 | 21 | 33 | 178 |
| MIA/AI | 12 | 8 | 10 | 3 | 19 | 38 | 44 | 79 | 210 | 423 |
| Video | 0 | 0 | 0 | 3 | 9 | 0 | 1 | 2 | 3 | 18 |
| Tổng đơn | 531 | 458 | 982 | 830 | 541 | 657 | 551 | 627 | 790 | 5.967 |
|   trong đó migii_topik_mia_25uses | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 9 | 151 | 163 |

### 10. Event riêng (Đề dự đoán, Lý thuyết dạng bài, Thi thử online, AI chấm Viết)

Sheet xlsx: `10_Su_kien_rieng`

| Event (users) | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| click_explain_of_kind (Lý thuyết dạng bài) | 6.256 | 4.602 | 8.692 | 8.909 | 5.994 | 3.124 | 4.036 | 3.549 | 2.962 |
| view_full_explain_of_kind | 2.920 | 2.275 | 4.555 | 4.498 | 3.029 | 1.561 | 1.139 | 501 | 495 |
| topik105_home_card_view (Đề dự đoán) | 0 | 0 | 16.695 | 33.355 | 23.464 | 27.793 | 13.135 | 1.048 | 1.861 |
| topik105_home_card_click | 0 | 0 | 3.353 | 6.300 | 3.601 | 4.497 | 1.994 | 149 | 307 |
| topik105_paywall_view | 0 | 0 | 897 | 1.452 | 1.018 | 1.216 | 485 | 0 | 33 |
| topik105_purchase_click | 0 | 0 | 169 | 215 | 131 | 70 | 25 | 0 | 2 |
| topik108_home_card_view | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 138 |
| online_trial_exam_scr_view | 6.727 | 4.856 | 11.369 | 11.195 | 5.828 | 8.370 | 7.873 | 6.226 | 5.399 |
| write_AI_grade_click | 253 | 172 | 510 | 570 | 331 | 261 | 274 | 250 | 294 |

### 11. BigQuery: đối chiếu user thô / chủ động

Sheet xlsx: `11_BQ_xcheck_user`

> BQ: user chủ động = có ≥1 event ngoài notification_*, app_remove, app_update, os_update, app_clear_data, app_exception, firebase_campaign, session_start, EPS (event tự động, không kèm user_engagement), first_open. T8 trên BQ thiếu 01–05/8 nên không đối chiếu.

| Kỳ | User thô BQ | User chủ động | User thụ động | % thụ động | GA4 MAU chủ động |
|---|---|---|---|---|---|
| T8 (06–31/8) | 72.924 |  |  |  | n/a (BQ thiếu 1–5/8) |
| T9 | 72.505 | 52.360 | 20.145 | 27,8 | 53.520 |

### 12. BigQuery: retention D1/W1 theo tính năng (T8–T9)

Sheet xlsx: `12_BQ_Retention`

> BQ 06/08–30/09, active loại cả EPS/first_open. d0 = ngày đầu dùng tính năng (≤23/09). Tương quan, không phải nhân quả (user dùng tính năng vốn tích cực hơn).

| Tính năng | Users (cohort) | D1 % | W1 % (quay lại ngày 1–7) | Chênh W1 vs toàn app (pp) |
|---|---|---|---|---|
| Tất cả user chủ động | 76.909 | 15,6 | 33,3 | 0 |
| Từ vựng | 31.570 | 23,1 | 44,1 | 10,8 |
| Nghe | 19.877 | 23,7 | 44,1 | 10,8 |
| Đọc | 19.111 | 24,6 | 45,6 | 12,3 |
| Ngữ pháp | 18.483 | 26,5 | 49,5 | 16,2 |
| Lộ trình | 14.201 | 25,3 | 46,3 | 13 |
| Đấu trường TV | 12.060 | 25,7 | 48,5 | 15,2 |
| Đề thi TOPIK | 11.417 | 26,7 | 49,2 | 15,9 |
| Video | 11.047 | 26,6 | 49,6 | 16,3 |
| Đấu trường TOPIK | 10.649 | 26,4 | 49,2 | 15,9 |
| Thi thử online | 8.963 | 27,7 | 51,3 | 18 |
| TV nâng cao | 8.056 | 31 | 55,2 | 21,9 |
| Làm lại câu sai | 6.438 | 32,7 | 57,4 | 24,1 |
| Tra cứu | 4.027 | 28 | 50,1 | 16,8 |
| Viết | 3.467 | 29 | 52,5 | 19,2 |
| EPS | 2.473 | 19,7 | 38,1 | 4,8 |
| Nói | 2.297 | 28,6 | 51,7 | 18,4 |
| Phát âm | 2.110 | 27,2 | 48,3 | 15 |

### 13. BigQuery: tính năng người mua dùng trước khi mua (lift)

Sheet xlsx: `13_BQ_Nguoi_mua`

> Buyer = user chủ động có popup_after_premium (06/08–30/09, n=1.037; chỉ luồng mua in-app). Non-buyer = user chủ động còn lại (n=82.935). Lift toàn app bị nhiễu theo level: xem mục G (Q-10) cho lift trong cùng level.

| Tính năng | Buyer dùng trước khi mua | % buyer | Non-buyer dùng | % non-buyer | Lift |
|---|---|---|---|---|---|
| Viết | 162 | 15,6 | 3.546 | 4,3 | 3,65 |
| Nói | 94 | 9,1 | 2.332 | 2,8 | 3,22 |
| TV nâng cao | 314 | 30,3 | 8.198 | 9,9 | 3,06 |
| Thi thử online | 305 | 29,4 | 9.373 | 11,3 | 2,6 |
| Đề thi TOPIK | 386 | 37,2 | 12.024 | 14,5 | 2,57 |
| Lộ trình | 479 | 46,2 | 15.003 | 18,1 | 2,55 |
| Video | 332 | 32 | 11.648 | 14 | 2,28 |
| Đấu trường TOPIK | 322 | 31,1 | 11.277 | 13,6 | 2,28 |
| Đấu trường TV | 337 | 32,5 | 12.640 | 15,2 | 2,13 |
| Làm lại câu sai | 178 | 17,2 | 6.717 | 8,1 | 2,12 |
| Ngữ pháp | 471 | 45,4 | 19.427 | 23,4 | 1,94 |
| Tra cứu | 88 | 8,5 | 4.180 | 5 | 1,68 |
| Đọc | 410 | 39,5 | 20.421 | 24,6 | 1,61 |
| Nghe | 416 | 40,1 | 21.309 | 25,7 | 1,56 |
| Từ vựng | 629 | 60,7 | 33.600 | 40,5 | 1,5 |
| Phát âm | 39 | 3,8 | 2.227 | 2,7 | 1,4 |
| EPS | 23 | 2,2 | 2.639 | 3,2 | 0,7 |

### 14. BigQuery: reach theo phân khúc T9 (Free/Premium/level)

Sheet xlsx: `14_BQ_Segment_T9`

> BQ T9/2026. Premium = user_premium=true ở bất kỳ event nào. Level = giá trị level (1/2/3) phổ biến nhất của user; 8.033 user không xác định level bị loại khỏi cột level. User chủ động loại cả EPS/first_open.

| Tính năng | Free % | Premium % | TOPIK I % | TOPIK II % | EPS % |
|---|---|---|---|---|---|
| Từ vựng | 34,2 | 58,8 | 43,9 | 43,8 | 22,1 |
| Nghe | 21,6 | 26,3 | 27 | 25,2 | 1,9 |
| Đọc | 20,8 | 35 | 22,1 | 39,2 | 1,7 |
| Ngữ pháp | 18,2 | 40,1 | 23,8 | 27,3 | 9,7 |
| Lộ trình | 14,6 | 24,4 | 18,4 | 17,3 | 23,4 |
| Đề thi TOPIK | 12,3 | 25,6 | 14,3 | 22,2 | 4,9 |
| Đấu trường TV | 11,8 | 24,1 | 16,1 | 15,9 | 1,4 |
| Đấu trường TOPIK | 11,3 | 19,6 | 13,7 | 16,5 | 10,8 |
| Video | 11 | 22,3 | 14,9 | 14,2 | 6,5 |
| Thi thử online | 9,1 | 20,1 | 11,2 | 14,8 | 9,1 |
| TV nâng cao | 7 | 23,3 | 9,4 | 13,3 | 6,1 |
| Làm lại câu sai | 6,4 | 15,9 | 7,8 | 10,2 | 16,1 |
| Tra cứu | 3,9 | 8,5 | 4,9 | 3,2 | 22,5 |
| Viết | 3,3 | 11,5 | 0,4 | 17,6 | 0,2 |
| EPS | 2,6 | 2,6 | 0,6 | 0,6 | 65,1 |
| Nói | 2 | 7 | 0,3 | 10,4 | 0,2 |
| Phát âm | 2 | 3,6 | 2,4 | 0,8 | 17,3 |
| N (mẫu số) | 46.594 | 5.767 | 31.088 | 11.545 | 1.695 |

### 15. Scorecard tính năng ra mắt 2026

Sheet xlsx: `15_Scorecard_2026`

| Tháng | Tính năng | KPI | Kết quả | Verdict | Ghi chú / khuyến nghị |
|---|---|---|---|---|---|
| T1 | Lý thuyết từng dạng bài | Adoption 60% user luyện tập | Q1 review: 25%. User click_explain đạt đỉnh 8,9K (T4), sau UI mới (T5) còn khoảng 3,0K/tháng; view_full giảm từ 4,5K xuống 0,5K (−89%) | Tối ưu | UI v2 làm giảm khả năng tìm thấy tính năng. Cần đưa lại entry point ở màn làm bài |
| T1 | Giảm số câu luyện tập free từ 30 xuống 10 | CR từ luyện tập ≥1% | Luyện tập tạo ~2,7–4,0K user/tháng chạm màn unlock. Tỷ lệ bấm nâng cấp (gộp event mới practice_unclock_click) ~25–29% từ T2, so với ~34–36% ở T11/2025–T1/2026. Không đo được CR riêng vì paywall mới không có source | Tối ưu | Gắn source cho practice_unclock_click và paywall_topik_view_scr để đo đúng; sau đó A/B cap 10 câu so với offer theo ngữ cảnh |
| T2 | Học qua video v2 + gói video | Doanh thu gói đạt 10 triệu trong tháng đầu | Gói Video: 18 đơn trong cả T1–T9; gói AI video (T4) có 1 đơn. Nội dung vẫn có reach 12% MAU và W1 49,8% | Dừng bán gói | Giữ video như nội dung engagement, không phát triển thêm SKU riêng |
| T1–T2 | AI chấm Viết câu 53 (51–52) | ARPPU +5%; tăng số gói AI | Số user chấm AI mỗi tháng từ 172 đến 570 (đỉnh T3–T4). Đơn MIA/AI tăng từ khoảng 10/tháng (Q1) lên 38–79/tháng (T6–T8) | Giữ | Lift người mua ở Viết 3,65x toàn app, nhưng chỉ 1,61x khi so trong cùng tệp TOPIK II (mục G). Vẫn là tính năng then chốt của TOPIK II |
| T2 | Event "Lời nhắn từ năm trước" | 500 lời nhắn | 497/500 lời nhắn | Đạt | — |
| T3 | Đề dự đoán kỳ 105 | Đơn lẻ; tăng trưởng doanh thu so với cùng kỳ | 165 đơn (T3–T4), doanh thu T3 đạt 618M (đỉnh năm), +32% so với cùng kỳ | Giữ | Sản phẩm upsell chủ lực (304/430 user upsell) |
| T3–T4 | Đấu trường TOPIK P1/P2 (thay thi thử online) | CR từ mã đấu trường | Lượt tham gia 1.000 rồi 1.300, 0 chuyển đổi. Reach vẫn 6,4–11,5K/tháng (12% MAU T9) | Dừng / tái định vị | Reach có nhưng không ra doanh thu. Nên gộp vào Đấu trường TV hoặc dùng làm kênh phát đề dự đoán |
| T3 | Chuẩn hoá format đề thi / kind id | Completion phần thi TOPIK II lên 40% (baseline 24%) | Đọc TOPIK II: 30% (T1) lên 62% (T3), giữ ở 59–62% 🟢. Nhưng Đề Full TOPIK II: 23% (T1) xuống 14% (T9) 🔴 | Một phần | Phần luyện tập đã cải thiện, nhưng phần làm đề Full TOPIK II vẫn rơi rụng nặng |
| T4 | Đề dự đoán kỳ 106 | Đơn lẻ ≥ kỳ 105 | Khoảng 81 đơn (T4–T5), tăng trưởng 19% so với 32% của kỳ 105 | Không đạt | Do tính mùa vụ (kỳ 106 nhỏ hơn) |
| T4 | Tách gói EPS riêng | Số đơn và doanh thu EPS | 178 đơn T4–T9 (khoảng 30/tháng). Reach EPS giảm từ 6,5% (T4) xuống 3,1% (T9) sau mùa thi | Giữ | Cần luồng renewal trước kỳ thi EPS 04/2027 |
| T4–T5 | UI mới P1 (Pro5/Theory) + P2 (Premium/Exam/Practice, 25/5) | Retention (RR) | D30 Q2 1,72%; cohort T8 2,06%. Tác dụng phụ: traffic paywall từ full_test giảm từ 2,1K xuống 0,3K/tháng (−85%); Tài liệu gần như mất tracking từ T8; Lý thuyết dạng bài −67% so với đỉnh | Cần audit | Kiểm tra lại gating Đề thi và entry point Tài liệu, Lý thuyết sau UI v2 |
| T5 | Premium+ (gộp gói AI vào Premium) | Số đơn Premium+ | Đơn MIA/AI: 19 (T5) → 38 → 44 → 79 (T8). T9 có 210 đơn, trong đó 151 là mia_25uses (cần xác minh có phải đơn tặng không) | Giữ | Tăng trưởng gấp 2–4 lần. Theo dõi ARPPU |
| T6 | Đề dự đoán kỳ 107 | Số đơn | 98 đơn (T6–T7) | Giữ | — |
| T6–T7 | Đấu trường Từ vựng | Số đơn từ đấu trường | 10 đơn (T6). Reach 13–14,5% MAU (T8–T9), W1 48,5%, completion 38–44%. Chỉ 74 user bấm nâng cấp ở popup paywall | Tối ưu | Engagement tốt, monetization yếu. Gắn mission với gói premium thử |
| T6–T7 | Làm lại câu sai / Wrong drill | — | Reach tăng từ 2,7% (T1) lên 7,3% (T9); W1 57,4%, cao nhất trong các tính năng | Giữ (bright spot) | Mở rộng sang Error Breakdown (plan T9) |
| T8 (24/8) | Module Từ vựng P1 (gift box, slider, gating) | Guardrail: số lượt luyện tập/user không giảm | Lượt luyện tập/user +11,7%. T9 có 438 user bấm nâng cấp từ gift và 1.035 user chạm cap | Giữ | Set target cho CTR gift box |
| T9 (11/9) | Module Từ vựng P2 (chip level, widget, sổ tay) | Tỷ lệ chọn level ≠1; % premium dùng widget; % mở sổ tay | Sổ tay 71,5% 🟢; widget 7,3% premium; chip level chưa thấy tác động | Tối ưu | Sửa 5 lỗi tracking (P0/P1) |
| T9 (21–27/9) | Sự kiện Thỏ Ngọc | DAU +10%; ≥20 đơn TRUNGTHU | DAU −3,7%; 0 đơn | Không đạt | Bỏ format này hoặc làm lại kèm SRS tracking |
| T9 | Đề dự đoán kỳ 108 | Số đơn (so với kỳ 105/107) | Chỉ 6 đơn trong T9; topik108_home_card_view có 138 user | Rủi ro 🔴 | Kỳ thi 108 vào T10. Cần kiểm tra ngay luồng mở bán |

## 3. Cách tính

### A. Mapping tính năng → event (GA4 Data API, `eventName` full-match regex)

| Tính năng | Regex |
|---|---|
| Từ vựng | `theory_vocab_.*\|vocab_.*\|theory_(custom\|all_custom\|create_custom\|unlearned)_notebook.*` |
| Ngữ pháp | `theory_gram_.*` |
| TV nâng cao | `theory_advance_.*` |
| Nghe | `listen_topik.*` |
| Đọc | `read_topik.*` |
| Viết | `write_.*` |
| Nói | `speak_.*` |
| Đề thi TOPIK | `exam_topik.*\|exam_full_doing_scr_view` (không gồm `exam_scr_view`, `exam_level_click`: tab landing) |
| EPS | `eps_(feature_click\|learn_click\|section_click\|review.*\|spec.*\|practice_start\|interview.*\|registration.*\|physical.*\|work.*\|competency.*\|specialization.*)\|listen_eps.*\|read_eps.*\|exam_eps.*` (không gồm `eps_home_view`, `eps_session_end`, `eps_hidden_feature_suppressed`: tự động) |
| Lộ trình | `roadmap_(started_click\|continue_click\|start_click\|doing_scr_view\|day_scr_view\|practice_.*\|assessment_.*\|exam_.*\|result_scr_view\|submit_click)\|RoadmapEvaluatePrepareScreen` (không gồm `roadmap_1..4_scr_view`: onboarding) |
| Video | `video_.*` |
| Phát âm | `pron_lesson.*` |
| Làm lại câu sai | `redo_wrong.*\|wrong_drill.*` |
| Đấu trường TV | `arena_vocab_(overview\|mission\|mode\|prepare\|level\|start\|xp\|result\|answer\|kimbap\|paywall\|leaderboard\|practice\|no_more\|home_banner_click).*` (không gồm impression banner/icon, popup nhắc) |
| Đấu trường TOPIK | `topik_(arena\|lucky).*` |
| Tra cứu | `search_verb_.*\|home_dictionary_.*\|theory_dictionary_.*` |
| Tài liệu | `document_.*` |

Cặp completion được ghi trong sheet `5_Completion` của file xlsx. BigQuery dùng cùng mapping, viết bằng `REGEXP_CONTAINS` / `STARTS_WITH`.

### B. Phương pháp & cách lấy dữ liệu

**1. Loại user thụ động (áp dụng cho mọi chỉ số)**
- **Event thụ động:** `notification_*` (receive/dismiss/open/foreground/remind_receive), `app_remove`, `app_update`, `os_update`, `app_clear_data`, `app_exception`, `firebase_campaign`, `session_start` (khi không có event khác). Trên BQ loại thêm event tự động `EPS` và `first_open`.
- **GA4 API:** MAU chủ động = `activeUsers` với `dimension_filter = eventName*=(user_engagement|screen_view)`, `dimensions=month`. Tử số của tính năng là event click/screen của tính năng, nên vốn đã là user chủ động.
- **BigQuery:** CTE giữ user có ≥1 event ngoài danh sách thụ động. Kết quả T9: 72.505 thô → 52.360 chủ động (−27,8%), lệch 2,2% so với GA4 (53.520).

**2. Các truy vấn GA4 Data API** (`ga4_run_report`, `product=topik`, `start_date=2026-01-01`, `end_date=2026-09-30`)

| Nhóm chỉ số | dimensions | metrics | dimension_filter |
|---|---|---|---|
| MAU chủ động | `month` | `activeUsers,newUsers,userEngagementDuration,sessions` | `eventName*=(user_engagement\|screen_view)` |
| MAU thô, new users | `month` | `activeUsers,newUsers,eventCount` | – |
| Reach và độ sâu tính năng | `month` | `activeUsers,eventCount` | `eventName*=<regex tính năng>` (Phụ lục A) |
| Completion | `month,eventName` | `activeUsers,eventCount` | `eventName*=(<các event start/submit>)` |
| Phễu premium | `month,eventName` | `activeUsers,eventCount` | `eventName*=(unlock_scr_view\|unlock_upgrade_click\|premium_payment_scr_view\|…\|popup_after_premium)` |
| Nguồn paywall | `month,customEvent:source` | `activeUsers,eventCount` | `eventName==premium_payment_scr_view` / `unlock_scr_view` / `unlock_upgrade_click` |
| Practice adoption | `month` | `activeUsers` | `eventName*=(listen_topik.*\|read_topik.*\|write_.*\|speak_.*)` |
| Sự kiện riêng | `month,eventName` | `activeUsers,eventCount` | `eventName*=(topik10[5-8]_.*\|click_explain_of_kind\|view_full_explain_of_kind\|online_trial_exam_(scr_view\|start_click))` |

**3. Truy vấn BigQuery** (`ga4_bq_query`, `product=topik`, `_TABLE_SUFFIX BETWEEN '20260806' AND '20260930'`)
- **Retention theo tính năng:** `first_f` = MIN(ngày) user dùng tính năng (≤23/09). Join với bảng ngày active (đã loại user thụ động). D1 = active đúng ngày d0+1; W1 = active ít nhất một ngày trong d0+1…d0+7.
- **Người mua:** buyer = user có `popup_after_premium` (lấy MIN timestamp). Tính năng "dùng trước khi mua" = event của tính năng có `event_timestamp` < thời điểm mua. Lift = %buyer / %non-buyer.
- **Phân khúc (T9):** premium = `user_premium='true'` ở bất kỳ event nào. Level = `APPROX_TOP_COUNT` của param `level` (int 1/2/3, chuẩn hóa `topikI/topikII/eps`).

**4. Đơn hàng:** sheet TOPIK được unpivot từ `goi_mua_i / order_id_i / thoi_gian_tao_i`, dedupe theo `order_id`, lọc 01/01–30/09/2026, rồi nhóm SKU:
- `eps` → EPS
- `prediction` → Đề dự đoán
- `mia|ai_|grammar_ana` → MIA/AI
- `video` → Video
- còn lại → Premium TOPIK

Script tổng hợp và tạo xlsx do Claude chạy cục bộ. Toàn bộ số raw được chép nguyên từ kết quả query.

**5. Caveat**
- GA4 Data API không cho union ở mức user giữa các nhóm event khác nhau. Mỗi reach tính năng là union của các event khớp regex của tính năng đó.
- GA4 và BQ lệch nhẹ ở event `*_scr_view`, vì một số screen chỉ được log thành `screen_view` + `firebase_screen` trong BQ. Ví dụ practice adoption T9 là 35,6% (GA4) so với 32,5% (BQ).
- Retention và lift là **tương quan**, không phải nhân quả.
- `popup_after_premium` chỉ bắt luồng mua in-app (~60% đơn VN), không gồm web/AFF/chuyển khoản.
- Tháng 8 trên BQ chỉ có từ 06/08.

### C. Lỗi tracking ảnh hưởng tới số liệu

> **Tóm tắt**
> - 4 lỗi P0 làm sai lệch quyết định: event `EPS` làm phồng DAU/MAU; nút nâng cấp Luyện tập đổi event không có `source`; Premium V2 không gắn `source`; Tài liệu mất tracking.
> - Các lỗi còn lại giới hạn phạm vi phân tích: `level` không dùng được trên GA4, phễu mua đổi từ T5, BQ chỉ có từ 06/08.

| # | Vấn đề | Ảnh hưởng | Ưu tiên |
|

### D. Số liệu tự query bổ sung (đánh giá Senior PM, mục G của báo cáo)

GA4 Data API `product=topik` và BQ `migiitopik.analytics_309406280`, chạy read-only ngày 06/10/2026. Trừ khi ghi khác, "user chủ động" trên BQ = có ≥1 event ngoài `notification_*`, `app_remove`, `app_update`, `os_update`, `app_clear_data`, `app_exception`, `firebase_campaign`, `session_start`, `EPS`, `first_open`.

| Mã | Nội dung | Khung / định nghĩa | Kết quả chính |
|

## Related
- Báo cáo đầy đủ: [[2026-10-06-topik-feature-effectiveness-t1-t9]] (md, xlsx, html dashboard trong `reports/analysis/`)
- SOP: [[sop-feature-effectiveness-ytd]]
