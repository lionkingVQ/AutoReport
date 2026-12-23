---
title: "Migii HSK — Chỉ số tính năng T1–T9/2026 (converted từ xlsx)"
date: 2026-10-07
role: product
product: migii-hsk
tags: [data-review-2026, hsk, feature-effectiveness, converted]
---

# Migii HSK — Chỉ số tính năng T1–T9/2026 - Converted Data

**File gốc**: `Data_review_2026/01-Product/2026-10-07-migii-hsk-feature-data-t1-t9.xlsx` (Excel, 27 sheet)
**Ngày convert**: 07/10/2026
**Script**: `scripts/data_review_2026_product_to_md.py`
**Ghi chú**: Convert đủ mọi sheet, mọi dòng. Không có merged cell, formula hay ảnh/chart nhúng. Ô định dạng % hiển thị dạng `x%` (giá trị gốc × 100, không làm tròn). Data thô và cách tính đứng sau các chỉ số này nằm ở [[2026-10-07-migii-hsk-feature-data-t1-t9-raw-va-cach-tinh]]; báo cáo phân tích: [[2026-10-06-hsk-feature-effectiveness-t1-t9]].

## Cách dùng file này

- Sheet 1–11: chỉ số tính năng theo tháng (nền tảng, reach % MAU, độ sâu, completion, phễu premium, nguồn paywall, đơn hàng SKU, retention/lift/D0/phân khúc từ BigQuery T8–T9).
- Sheet 12–17: scorecard 2026, issue tracking, mapping event, đánh giá Senior PM.
- Sheet 18–21: KPI 2027, gate, roadmap 2027, xung đột chiến lược — dùng khi lập kế hoạch 2027.

## Danh sách sheet

1. `0_README`
2. `1_Nen_tang`
3. `2_Reach_pct_MAU`
4. `2b_Users`
5. `3_Do_sau_ev_user`
6. `4_Completion`
7. `5_Pheu_premium_user`
8. `5b_Nguon_premium_T8_T9`
9. `5c_Unlock_theo_source`
10. `5d_Event_rieng`
11. `6_Ly_do_mua_survey`
12. `7_Don_hang_SKU`
13. `8_Retention_W1_BQ`
14. `8a_BQ_doi_chieu`
15. `9_Lift_nguoi_mua_BQ`
16. `10_User_moi_D0_BQ`
17. `11_Phan_khuc_T9_BQ`
18. `12_Scorecard_2026`
19. `13_Tracking_issues`
20. `14_Mapping_event`
21. `15_PM_Scorecard_2026`
22. `16_PM_Phan_bien`
23. `17_PM_Chi_so_thieu`
24. `18_KPI_2027`
25. `19_Gate_2027`
26. `20_Roadmap_2027`
27. `21_Xung_dot_chien_luoc`

---

## 0_README

| Mục | Nội dung |
|---|---|
| Báo cáo | reports/analysis/2026-10-06-hsk-feature-effectiveness-t1-t9.md |
| Kỳ | 01/01–30/09/2026 |
| Nguồn | GA4 Data API (property HSK, stream app iOS "Migii HSK" + "Migii HSK Android"; loại web) · BigQuery migii-hsk.analytics_283900292 (07/08–30/09) · data/raw/purchase-history-2024-06_2026-10.xlsx sheet HSK · báo cáo marketing tháng |
| MAU chủ động | activeUsers với eventName*=(user_engagement\|screen_view), cộng 2 stream app |
| Reach | user có ≥1 event của tính năng / MAU chủ động (regex ở sheet 14) |
| Retention / lift | BQ, tương quan — chỉ so sánh tương đối giữa tính năng |
| Lưu ý | Không chứa dữ liệu cá nhân; đơn hàng chỉ ở mức tổng theo tháng × nhóm SKU; không tính quà mia_custom |

---

## 1_Nen_tang

> GHI CHÚ DỮ LIỆU
> • T2 thấp nhất (MAU 46K, DAU 2,8K): Tết Nguyên đán, không phải lỗi đo.
> • Practice adoption T9 giảm 6pp: Home mới v2.3.45 (10/9) đẩy entry luyện tập xuống.
> • Đơn hàng không gồm mia_custom: đây là dòng quà/cấp tay lượt AI (admin cấp, dùng thử MiA, giải thi online, vòng quay), không phải đơn bán. Đã xác minh trong code migii_hsk_api_v2.

| Chỉ số | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| MAU chủ động (app) | 60528 | 45997 | 62606 | 61398 | 61128 | 68918 | 67969 | 70774 | 66940 |
| DAU trung bình (app) | 3503 | 2774 | 3681 | 3730 | 3625 | 4204 | 3971 | 4086 | 3963 |
| DAU/MAU (%) | 5.79 | 6.03 | 5.88 | 6.07 | 5.93 | 6.1 | 5.84 | 5.77 | 5.92 |
| New users (app) | 20456 | 17813 | 30153 | 28571 | 26320 | 34361 | 33306 | 37266 | 32020 |
| Phút engagement / MAU | 15.5 | 14 | 17.5 | 18.3 | 18.7 | 17.4 | 16.8 | 16.5 | 16.2 |
| Session / MAU | 2.31 | 2.18 | 2.35 | 2.34 | 2.31 | 2.32 | 2.28 | 2.2 | 2.18 |
| Practice adoption (% MAU) | 34.1 | 36.1 | 44.6 | 43.9 | 42.6 | 46.2 | 46.3 | 44.7 | 38.6 |
| MAU web (tham khảo, không tính) | 3799 | 2058 | 3336 | 3557 | 3673 | 4777 | 5271 | 5730 | 5112 |
| Doanh thu (triệu VND, báo cáo MKT) | 165.2 | 218.7 | 245.5 | 224.2 | 194.5 | 230.1 | 241.9 | 271.6 | 273 |
| Tổng đơn (purchase-history) | 327 | 370 | 397 | 368 | 312 | 395 | 401 | 599 | 498 |

---

## 2_Reach_pct_MAU

> GHI CHÚ DỮ LIỆU
> • Từ vựng, Hán tự, Ngữ pháp đo bằng event cấp bài, không dùng theory_*_scr_view. Từ v2.3.45 các event này bắn ngay khi mở tab Lý thuyết; nếu dùng, reach T9 bị thổi lên (theory_vocab_scr_view T9: 23,8K user so với 7,2K ở T8).
> • Từ vựng T9 ×2 có một phần do đo thêm hành động mới: v2.3.47 thêm event xem chi tiết từ, bấm từ, lọc, đánh dấu trạng thái, Flip card, Shooter. Vẫn là user thật, nhưng không hoàn toàn cùng thước đo với T1–T8.
> • Thi thử không tính trial_exam_scr_view (chỉ là màn landing của tab). Beginner hub T1–T5 ghi "–": 25–68 user/tháng, nhiễu trước khi ra mắt (T6).

| Tính năng | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| Practice adoption | 34.1 | 36.1 | 44.6 | 43.9 | 42.6 | 46.2 | 46.3 | 44.7 | 38.6 |
| Nghe | 25.2 | 27 | 33.7 | 33.3 | 32.4 | 35.9 | 36 | 34.1 | 29.8 |
| Thi thử | 26.2 | 24.9 | 30 | 30.9 | 31 | 30.6 | 30.3 | 31.2 | 21.3 |
| Đọc | 19.8 | 21 | 26.5 | 25.8 | 24.8 | 27.1 | 26.9 | 26.9 | 21.2 |
| Từ vựng | 16 | 16.5 | 19.5 | 18.8 | 18.1 | 15.1 | 12.8 | 11.7 | 24.2 |
| Beginner hub |  |  |  |  |  | 28.6 | 35.8 | 33.3 | 25.8 |
| Đề dự đoán |  |  |  |  |  |  |  | 29.5 | 19.3 |
| Giải thích câu hỏi | 13.4 | 13.3 | 15.5 | 15.1 | 15.2 | 16.3 | 16.3 | 15.6 | 12.2 |
| Hán tự | 10 | 10.3 | 12.2 | 11.8 | 11.6 | 13.3 | 12.4 | 10.3 | 8.8 |
| Lộ trình | 12.5 | 12.4 | 15.1 | 14.6 | 14.3 | 16.4 | 15.9 | 9.9 | 5.5 |
| Tài liệu | 11.8 | 11.3 | 14.3 | 14.1 | 13.4 | 15.4 | 14.9 | 12.3 | 4.6 |
| Đề HSK 3.0 |  | 7.7 | 11.8 | 12.6 | 12.4 | 13.2 | 13.1 | 13.4 | 5.4 |
| Đấu trường / Thi online | 5.7 | 8.8 | 15.8 | 17.9 | 19.8 | 10.7 | 6 | 6 | 6.2 |
| Ngữ pháp | 4.9 | 4.8 | 5.6 | 5.4 | 5.1 | 5.3 | 5.1 | 4.7 | 7.9 |
| Viết | 4.4 | 4.3 | 6.4 | 6.7 | 6.4 | 6.3 | 6.1 | 6.4 | 5.2 |
| HSKK (Nói) | 4.2 | 3.9 | 4.7 | 4.4 | 4.1 | 3.9 | 4 | 4.7 | 5.1 |

---

## 2b_Users

| Tính năng | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| Practice adoption | 20611 | 16605 | 27897 | 26950 | 26024 | 31859 | 31502 | 31618 | 25850 |
| Nghe | 15282 | 12412 | 21096 | 20469 | 19779 | 24721 | 24476 | 24156 | 19976 |
| Thi thử | 15832 | 11463 | 18761 | 18979 | 18929 | 21099 | 20615 | 22088 | 14244 |
| Đọc | 11990 | 9682 | 16581 | 15868 | 15161 | 18661 | 18261 | 19053 | 14180 |
| Từ vựng | 9704 | 7604 | 12190 | 11546 | 11072 | 10432 | 8695 | 8311 | 16185 |
| Beginner hub | 68 | 56 | 38 | 25 | 32 | 19690 | 24321 | 23587 | 17287 |
| Đề dự đoán | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20902 | 12936 |
| Giải thích câu hỏi | 8131 | 6111 | 9674 | 9269 | 9270 | 11254 | 11080 | 11014 | 8176 |
| Hán tự | 6050 | 4750 | 7631 | 7264 | 7080 | 9159 | 8441 | 7302 | 5872 |
| Lộ trình | 7587 | 5687 | 9463 | 8945 | 8716 | 11286 | 10809 | 7015 | 3700 |
| Tài liệu | 7144 | 5189 | 8933 | 8668 | 8219 | 10592 | 10142 | 8692 | 3069 |
| Đề HSK 3.0 | 4 | 3538 | 7361 | 7718 | 7596 | 9065 | 8919 | 9496 | 3590 |
| Đấu trường / Thi online | 3446 | 4061 | 9890 | 11016 | 12115 | 7364 | 4091 | 4242 | 4183 |
| Ngữ pháp | 2940 | 2204 | 3494 | 3323 | 3140 | 3641 | 3481 | 3348 | 5303 |
| Viết | 2650 | 1997 | 3993 | 4135 | 3886 | 4357 | 4163 | 4557 | 3455 |
| HSKK (Nói) | 2518 | 1787 | 2972 | 2701 | 2478 | 2704 | 2741 | 3322 | 3442 |

---

## 3_Do_sau_ev_user

> GHI CHÚ DỮ LIỆU
> • Vì sao Thi thử giảm từ T7, Ngữ pháp giảm từ T6: do sửa lỗi tracking, không phải user dùng ít đi. Event "xem màn hình" từng được ghi trong hàm vẽ lại giao diện build(), nên mỗi lần màn hình vẽ lại (chuyển câu, đồng hồ đếm giờ, cuộn) app bắn thêm 1 event. Hai event lỗi chiếm 90–95% số event: trial_exam_full_doing_scr_view (exam_question_page.dart) và theory_gram_unit_scr_view (theory_grammar_detail_page.dart).
> • Bản sửa: commit 9c5d4d65 "KB-3199 event tracking" (repo migii_hsk_flutter) chuyển log sang initState(). Theo GA4: Ngữ pháp từ 75 (iOS) / 30 (Android) event/user ở v2.3.29 còn 3–4 từ v2.3.30 (lên T6); Thi thử từ 83 / 21 còn ~2 từ v2.3.34 (phủ rộng T7). Ngày commit trên develop (07/07) muộn hơn ngày phát hành, cần Tech xác nhận nhánh sửa.
> • Hành vi thật gần như không đổi: Thi thử reach ~30% MAU, nộp đề 55–58%, 1,9–2,0 lần nộp/user; Ngữ pháp reach ~5%. Kể cả bỏ event lỗi vẫn không so được vì T6 thêm event mới, nên đánh giá bằng reach và completion.
> • Thi thử T1 còn bị đội bởi trial_exam_full_result_scr_view (~15 event/user ở v2.3.20–2.3.23, cũng log trong build()). Từ vựng T9 (46,9): màn Shooter (v2.3.47–2.3.50) log trong build(), animation bàn phím làm vẽ lại mỗi ~16ms.

| Tính năng | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| Nghe | 12.6 | 12.1 | 11.8 | 11.6 | 12 | 11.6 | 11.5 | 11.7 | 11.1 |
| Thi thử | 58.4 | 45.3 | 48.2 | 46 | 49.9 | 40.7 | 15.4 | 13.5 | 13.4 |
| Đọc | 13.3 | 12.1 | 12.2 | 12.1 | 12.4 | 12.1 | 12 | 12.8 | 11.9 |
| Từ vựng | 12.8 | 12.7 | 12.9 | 13.2 | 12.8 | 11.7 | 11.9 | 12 | 46.9 |
| Beginner hub |  |  |  |  |  | 2.6 | 2.5 | 2.4 | 2 |
| Đề dự đoán |  |  |  |  |  |  |  | 5.1 | 4.6 |
| Giải thích câu hỏi | 13.9 | 11.2 | 11.1 | 10.7 | 11.1 | 9.6 | 9.3 | 9.9 | 10.1 |
| Hán tự | 11.7 | 11.6 | 12.2 | 12 | 12.4 | 13.2 | 10.8 | 10.4 | 10 |
| Lộ trình | 13.1 | 12.9 | 12.1 | 12.1 | 11.9 | 10.6 | 10.2 | 11.1 | 11.6 |
| Tài liệu | 4.8 | 5.4 | 4.5 | 4.8 | 4.3 | 4.3 | 4.8 | 5.2 | 5.2 |
| Đề HSK 3.0 |  | 1.8 | 2.2 | 2.3 | 2.2 | 2.2 | 2.4 | 2.5 | 2.3 |
| Đấu trường / Thi online | 24 | 22.6 | 19.7 | 14.7 | 7.9 | 6.9 | 10.3 | 11.5 | 10.8 |
| Ngữ pháp | 47.7 | 44 | 52.8 | 55.3 | 44.6 | 12.7 | 4.7 | 5.8 | 4.4 |
| Viết | 9.1 | 8.6 | 7.6 | 7.4 | 8 | 6.6 | 6.7 | 7.1 | 7.5 |
| HSKK (Nói) | 28.9 | 27.1 | 31 | 30.6 | 33.3 | 30.3 | 28.4 | 27.8 | 22.7 |

---

## 4_Completion

> GHI CHÚ DỮ LIỆU
> • Completion tính theo số user, nên lỗi bắn lặp event không làm sai bảng này.
> • Đề full dùng doing → submit, không dùng màn kết quả: trial_exam_full_result_scr_view bắn ~15 lần/user ở v2.3.20–2.3.23; chỉ 20–60% user nộp đề có event này ở v2.3.24–2.3.30 (trùng commit de91b270, 03/02, cập nhật màn kết quả); ổn định từ v2.3.31.
> • Từ vựng test T9: event kết quả mất ở v2.3.47. HSKK thi thử tăng từ ~20% lên 32–35% từ v2.3.38: trùng commit 6cb0fa51 (31/07, chấm AI và đồng bộ bài thi HSKK); chưa tách được phần do hành vi thật. hskk_trial_exam_result_scr_view vẫn log trong build() (số event phóng đại, số user không ảnh hưởng).
> • Chưa rõ nguyên nhân: HSKK T3 8,9% (1.035 user bắt đầu, 92 có kết quả); Viết → AI chấm T1 72,8% (mẫu nhỏ, 190 user).

| Tính năng | Cặp event | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|---|
| Nghe | listen_kind_start_click → listen_kind_submit_click | 54.5 | 50.6 | 51.2 | 52.5 | 52 | 48.7 | 49 | 49 | 48.9 |
| user bắt đầu |  | 10837 | 9141 | 15421 | 14835 | 14300 | 18444 | 18114 | 17711 | 14302 |
| user hoàn thành |  | 5903 | 4623 | 7892 | 7794 | 7434 | 8978 | 8876 | 8683 | 6994 |
| Đọc | read_kind_start_click → read_kind_submit_click | 57 | 55.7 | 56.6 | 56.7 | 57.5 | 56.2 | 55.7 | 55.2 | 54.8 |
| user bắt đầu |  | 7952 | 6643 | 11427 | 11000 | 10422 | 12928 | 12769 | 13570 | 10083 |
| user hoàn thành |  | 4534 | 3700 | 6465 | 6240 | 5994 | 7268 | 7114 | 7489 | 5528 |
| Viết | write_kind_start_click → write_kind_submit_click | 65.7 | 66.7 | 66.2 | 68.8 | 68 | 69.7 | 63.9 | 63.1 | 66.4 |
| user bắt đầu |  | 397 | 333 | 515 | 481 | 463 | 436 | 435 | 463 | 459 |
| user hoàn thành |  | 261 | 222 | 341 | 331 | 315 | 304 | 278 | 292 | 305 |
| Đề full | trial_exam_full_doing_scr_view → trial_exam_full_submit_click | 56.6 | 54.3 | 54.9 | 57.5 | 58.6 | 58 | 57.3 | 54.7 | 54.6 |
| user bắt đầu |  | 11427 | 8357 | 13865 | 14242 | 14406 | 15359 | 14923 | 15557 | 10251 |
| user hoàn thành |  | 6473 | 4542 | 7616 | 8194 | 8435 | 8909 | 8548 | 8514 | 5602 |
| Đề kỹ năng | trial_exam_skill_doing_scr_view → trial_exam_skill_submit_click | 51.5 | 58.3 | 63.2 | 53.1 | 58.1 | 62 | 60.2 | 59.2 | 59.9 |
| user bắt đầu |  | 99 | 72 | 114 | 81 | 93 | 1529 | 2056 | 2194 | 1875 |
| user hoàn thành |  | 51 | 42 | 72 | 43 | 54 | 948 | 1238 | 1298 | 1124 |
| Đề nâng cao | trial_exam_adv_doing_scr_view → trial_exam_adv_submit_click |  |  |  |  |  | 27.2 | 25.9 | 28.1 | 25.8 |
| user bắt đầu |  | 0 | 0 | 0 | 0 | 0 | 147 | 205 | 242 | 97 |
| user hoàn thành |  | 0 | 0 | 0 | 0 | 0 | 40 | 53 | 68 | 25 |
| HSKK thi thử | hskk_trial_exam_start_click → hskk_trial_exam_result_scr_view | 23.3 | 18.7 | 8.9 | 18.7 | 22 | 21.8 | 20.4 | 32.5 | 34.7 |
| user bắt đầu |  | 711 | 508 | 1035 | 930 | 831 | 925 | 927 | 1104 | 1012 |
| user hoàn thành |  | 166 | 95 | 92 | 174 | 183 | 202 | 189 | 359 | 351 |
| Lộ trình | roadmap_get_started_click → roadmap_get_submit_click | 35 | 35.2 | 35.2 | 36.9 | 37.2 | 38.2 | 36.3 | 38 | 37.6 |
| user bắt đầu |  | 7571 | 5675 | 9503 | 8961 | 8639 | 11219 | 10881 | 7027 | 3341 |
| user hoàn thành |  | 2651 | 1999 | 3348 | 3304 | 3216 | 4282 | 3951 | 2670 | 1255 |
| Thi online | online_trial_exam_start_click → online_trial_exam_finish_click | 39.5 | 34.5 | 34.3 | 40.8 | 41.4 | 41.1 | 41.7 | 39.7 | 34.8 |
| user bắt đầu |  | 3385 | 2195 | 3657 | 3912 | 3587 | 4059 | 3806 | 4031 | 4042 |
| user hoàn thành |  | 1338 | 758 | 1254 | 1597 | 1486 | 1669 | 1587 | 1600 | 1405 |
| Từ vựng test | theory_vocab_test_doing_scr_view → theory_vocab_test_result_scr_view | 53.6 | 52.5 | 52.8 | 54.4 | 52.6 | 50.3 | 48.1 | 48.7 | 32.7 |
| user bắt đầu |  | 2593 | 1984 | 3171 | 2920 | 2807 | 3275 | 3156 | 2832 | 8299 |
| user hoàn thành |  | 1391 | 1041 | 1673 | 1589 | 1476 | 1647 | 1518 | 1378 | 2711 |
| Hán tự test | theory_character_test_doing_scr_view → theory_character_test_result_scr_view | 32 | 32.3 | 30.3 | 30.6 | 32.8 | 31.5 | 29.8 | 31.8 | 28.2 |
| user bắt đầu |  | 2340 | 1788 | 2988 | 2926 | 2863 | 3707 | 3217 | 2623 | 2157 |
| user hoàn thành |  | 748 | 577 | 906 | 894 | 938 | 1167 | 960 | 833 | 609 |
| Viết → AI chấm | write_kind_submit_click → write_kind_pra_AI_review_click | 72.8 | 37.4 | 28.4 | 48.6 | 49.5 | 48.4 | 51.1 | 42.8 | 25.6 |
| user bắt đầu |  | 261 | 222 | 341 | 331 | 315 | 304 | 278 | 292 | 305 |
| user hoàn thành |  | 190 | 83 | 97 | 161 | 156 | 147 | 142 | 125 | 78 |

---

## 5_Pheu_premium_user

> GHI CHÚ DỮ LIỆU
> • Màn Premium T8 gần gấp đôi do có thêm điểm vào mới (paywall Đề dự đoán, paywall sau Thi online, màn Premium MIA, popup paywall mới từ v2.3.35+). Traffic thật, không phải lỗi đo.
> • Unlock T9 còn 881 user: trùng v2.3.45 làm Tài liệu (nguồn unlock lớn nhất) mất 63% reach. CTR auto-sale giảm: popup hiện nhiều hơn (12K → 17K user) nhưng lượt bấm giảm; từ T8 chồng lấn Đề dự đoán, Đấu trường, Trung thu.

| Event | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| home_popup_premium_scr_view | 17322 | 15561 | 23603 | 26007 | 25243 | 31980 | 29604 | 29131 | 27143 |
| home_popup_premium_click | 1322 | 1715 | 1904 | 2121 | 2232 | 2910 | 2191 | 1973 | 2018 |
| dialog_popup_auto_sale_scr_view | 7813 | 6221 | 12339 | 10420 | 9746 | 12585 | 13353 | 17267 | 14685 |
| dialog_popup_auto_sale_click | 1895 | 1522 | 2965 | 2477 | 2228 | 2057 | 2195 | 1661 | 1442 |
| unlock_scr_view | 1703 | 1238 | 2203 | 2036 | 1940 | 2532 | 2405 | 1936 | 881 |
| unlock_upgrade_click | 800 | 666 | 1057 | 1039 | 893 | 1180 | 1121 | 901 | 385 |
| trial_exam_hsk3_premium_click | 2 | 87 | 545 | 739 | 663 | 778 | 924 | 1077 | 376 |
| forecast_paywall_scr_view | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7557 | 4595 |
| result_upgrade_button_click | 0 | 0 | 0 | 0 | 0 | 0 | 268 | 2197 | 2006 |
| premium_scr_view | 12676 | 7079 | 10640 | 10135 | 9784 | 11763 | 13078 | 24651 | 20353 |
| premium_mia_scr_view | 0 | 0 | 0 | 0 | 0 | 0 | 1900 | 7686 | 7042 |
| premium_payment_scr_view | 4299 | 3143 | 4750 | 4638 | 4231 | 5645 | 5604 | 5899 | 4301 |
| premium_payment_click | 1124 | 767 | 1014 | 896 | 814 | 1028 | 986 | 1103 | 1018 |
| purchase_initiated | 821 | 516 | 740 | 660 | 608 | 756 | 701 | 891 | 833 |
| in_app_purchase | 62 | 54 | 71 | 75 | 44 | 78 | 63 | 88 | 71 |
| subscription_renewed | 537 | 464 | 518 | 542 | 486 | 500 | 507 | 560 | 611 |

---

## 5b_Nguon_premium_T8_T9

> source chỉ có từ cuối T8. premium_payment_scr_view (màn thanh toán) vẫn 100% (not set) đến hết T9 nên không có bảng nguồn thanh toán

| Source (premium_scr_view) | T8 user | T9 user |
|---|---|---|
| tab (tab Premium) | 1445 | 10530 |
| exam_online_result_paywall | 792 | 5303 |
| paywall | 339 | 2752 |
| practice_result | 377 | 1872 |
| home_popup_sale_ads_in_house | 25 | 1784 |
| home_widget_premium | 364 | 1546 |
| midautumn_event |  | 1445 |
| home_popup_sale_new_user | 163 | 1395 |
| ads_banner_mia | 38 | 704 |
| setting_payment_gate | 75 | 591 |
| ads_banner_premium | 38 | 503 |
| question_ai_explain |  | 25 |
| (not set) | 22230 | 1169 |

---

## 5c_Unlock_theo_source

| Source | T8 unlock_scr_view | T8 unlock_upgrade_click | T9 unlock_scr_view | T9 unlock_upgrade_click | T9 tỷ lệ % |
|---|---|---|---|---|---|
| document (Tài liệu) | 113 | 50 | 452 | 176 | 38.9 |
| HSKK_practice_ans | 38 | 13 | 339 | 75 | 22.1 |
| mock-test (Thi thử) | 25 | 25 | 239 | 113 | 47.3 |
| HSKK_trial_exam | 13 |  | 88 | 50 | 56.8 |
| practice-listening | 13 |  | 38 | 13 | 34.2 |
| practice-writing |  |  | 13 |  |  |
| (not set) | 1985 | 842 |  |  |  |

---

## 5d_Event_rieng

> User/tháng, 2 stream app

| Nhóm | Event | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|---|
| Đề dự đoán | forecast_popup_scr_view | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 32633 | 23135 |
| Đề dự đoán | forecast_popup_click | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 15322 | 9815 |
| Đề dự đoán | forecast_list_scr_view | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20441 | 11919 |
| Đề dự đoán | forecast_item_click | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7619 | 4630 |
| Đề dự đoán | forecast_paywall_scr_view | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7557 | 4595 |
| Đề dự đoán | forecast_package_click | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 906 | 414 |
| Đề dự đoán | forecast_payment_scr_view | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 856 | 111 |
| Đề dự đoán | forecast_payment_confirm_click | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 266 | 22 |
| Thi online / Đấu trường | online_trial_exam_scr_view | 15232 | 10891 | 17750 | 17918 | 16644 | 20243 | 19041 | 18822 | 15962 |
| Thi online / Đấu trường | online_trial_exam_start_click | 3385 | 2195 | 3657 | 3912 | 3587 | 4059 | 3806 | 4031 | 4042 |
| Thi online / Đấu trường | online_trial_exam_finish_click | 1338 | 758 | 1254 | 1597 | 1486 | 1669 | 1587 | 1600 | 1405 |
| Thi online / Đấu trường | online_trial_exam_result | 1320 | 2780 | 7983 | 8773 | 9011 | 4733 | 1808 | 1777 | 1511 |
| Đấu trường Minh Kinh Bác Học | click_special_arena | 0 | 0 | 0 | 1299 | 3010 | 639 | 89 | 35 | 32 |
| Đề HSK 3.0 | trial_exam_hsk3_src_view | 3 | 3463 | 7027 | 7380 | 7139 | 8585 | 8432 | 9108 | 3334 |
| Đề HSK 3.0 | trial_exam_hsk3_premium_click | 2 | 87 | 545 | 739 | 663 | 778 | 924 | 1077 | 376 |
| Đề HSK 3.0 | trial_exam_hsk3_package_click | 2 | 99 | 282 | 317 | 296 | 349 | 414 | 446 | 263 |
| AI | write_kind_pra_AI_review_click | 190 | 83 | 97 | 161 | 156 | 147 | 142 | 125 | 78 |
| AI | HSKK_speaking_test_src_view | 0 | 21 | 53 | 149 | 160 | 174 | 155 | 127 | 107 |
| AI | HSKK_speaking_test_cmt_click | 0 | 78 | 247 | 520 | 527 | 561 | 516 | 588 | 372 |
| AI | forecast_ai_credit_popup_scr_view | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1758 | 1659 |
| Trung thu | midautumn_popup_view | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7042 |
| Trung thu | midautumn_upgrade_tap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1413 |
| Trung thu | midautumn_spin | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 65 |

---

## 6_Ly_do_mua_survey

> Survey cho chọn nhiều đáp án; đơn vị = user chọn lý do trong tháng

| Lý do (survey_after_purchase_*) | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | Tổng | % lượt chọn |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Đề thi / Thi thử | 318 | 249 | 271 | 224 | 201 | 230 | 225 | 254 | 241 | 2213 | 29.6 |
| Luyện tập | 253 | 185 | 207 | 200 | 162 | 185 | 171 | 202 | 197 | 1762 | 23.6 |
| Tính năng AI | 97 | 93 | 90 | 82 | 52 | 70 | 66 | 67 | 57 | 674 | 9 |
| Lộ trình | 85 | 86 | 76 | 72 | 61 | 67 | 69 | 72 | 53 | 641 | 8.6 |
| Lý thuyết | 75 | 69 | 67 | 57 | 39 | 56 | 61 | 61 | 54 | 539 | 7.2 |
| Gỡ quảng cáo | 84 | 61 | 51 | 63 | 38 | 57 | 47 | 43 | 54 | 498 | 6.7 |
| Ebook | 72 | 50 | 42 | 51 | 38 | 43 | 44 | 39 | 48 | 427 | 5.7 |
| Dùng offline | 54 | 42 | 37 | 43 | 25 | 42 | 37 | 28 | 35 | 343 | 4.6 |
| PDF | 38 | 29 | 17 | 25 | 15 | 21 | 38 | 18 | 30 | 231 | 3.1 |
| Khác | 21 | 11 | 21 | 19 | 12 | 10 | 18 | 14 | 20 | 146 | 2 |

---

## 7_Don_hang_SKU

> Taxonomy theo 2026-10-06-hsk-upsell-renewal: Premium thường = pre3/6/12/forever; Premium kèm MIA = mia_3months/12months/lifetime; MIA/AI add-on = mia_token*, hskk_ai*; mia_custom là quà/cấp tay lượt AI (đã xác minh trong code migii_hsk_api_v2) nên tách khỏi tổng đơn; loại manual_grant

| Nhóm SKU | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | Tổng |
|---|---|---|---|---|---|---|---|---|---|---|
| Premium thường | 181 | 216 | 254 | 252 | 203 | 277 | 263 | 306 | 293 | 2245 |
| Premium kèm MIA | 96 | 134 | 125 | 103 | 98 | 101 | 117 | 137 | 164 | 1075 |
| MIA/AI add-on | 17 | 18 | 9 | 6 | 8 | 8 | 7 | 19 | 10 | 102 |
| Đề dự đoán | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 119 | 23 | 142 |
| Premium ngắn/tặng | 33 | 2 | 9 | 7 | 3 | 9 | 14 | 18 | 8 | 103 |
| Tổng đơn | 327 | 370 | 397 | 368 | 312 | 395 | 401 | 599 | 498 | 3667 |
| Quà lượt AI mia_custom (không phải đơn bán, không tính vào tổng) | 64 | 54 | 54 | 65 | 68 | 68 | 55 | 58 | 100 | 586 |

---

## 8_Retention_W1_BQ

| Tính năng | User (d0 07/08–23/09) | D1 % | W1 % |
|---|---|---|---|
| Toàn app | 126988 | 19 | 36.1 |
| Ngữ pháp | 6422 | 34.1 | 56.9 |
| Đấu trường / Thi online | 7964 | 32.9 | 56.3 |
| HSKK (Nói) | 5146 | 33.5 | 56 |
| Lộ trình | 7970 | 33.4 | 55.3 |
| Viết | 6734 | 31.8 | 55.3 |
| Giải thích câu hỏi | 15280 | 30.4 | 52.3 |
| Từ vựng | 18006 | 29.5 | 50.8 |
| Đề HSK 3.0 | 11095 | 29.2 | 50.7 |
| Hán tự | 10384 | 29.1 | 50.1 |
| Tài liệu | 9937 | 27.8 | 48.7 |
| Thi thử | 28821 | 27.4 | 48.1 |
| Đọc | 27461 | 26.3 | 46.9 |
| Đề dự đoán | 31531 | 24.8 | 44.9 |
| Nghe | 37687 | 24.9 | 44.4 |
| Beginner hub | 33773 | 23.9 | 42.6 |

---

## 8a_BQ_doi_chieu

> BQ export HSK bắt đầu 07/08/2026. Thụ động = chỉ có notification_*, app_remove, app_update, os_update, app_clear_data, app_exception, firebase_campaign, session_start, first_open

| Kỳ | Nền tảng | BQ user thô | BQ user chủ động | % thụ động | GA4 MAU chủ động |
|---|---|---|---|---|---|
| T8 (07–31/8) | Android | 62820 | 29598 | 52.9 | 32.204 (cả tháng) |
| T8 (07–31/8) | iOS | 38362 | 38249 | 0.3 | 38.570 (cả tháng) |
| T9 | Android | 63707 | 29751 | 53.3 | 27933 |
| T9 | iOS | 44275 | 44101 | 0.4 | 39007 |
| T9 | App | 107982 | 73852 | 31.6 | 66940 |

---

## 9_Lift_nguoi_mua_BQ

> 665 người mua (proxy) và 138.028 user không mua, 07/08–30/09

| Tính năng | % người mua đã dùng (trước khi mua) | % không mua đã dùng | Lift |
|---|---|---|---|
| Lộ trình | 20.5 | 6 | 3.41 |
| HSKK (Nói) | 13.5 | 4.1 | 3.29 |
| Đề HSK 3.0 | 24.7 | 7.9 | 3.12 |
| Viết | 13.4 | 5.1 | 2.62 |
| Ngữ pháp | 13.5 | 5.5 | 2.47 |
| Tài liệu | 17.3 | 7.1 | 2.45 |
| Đấu trường / Thi online | 10.5 | 5.6 | 1.87 |
| Đề dự đoán | 39.5 | 22.7 | 1.74 |
| Giải thích câu hỏi | 19.7 | 11.9 | 1.66 |
| Thi thử | 34.3 | 21.9 | 1.57 |
| Từ vựng | 24.8 | 15.8 | 1.57 |
| Hán tự | 12.6 | 8.2 | 1.54 |
| Đọc | 27.7 | 21.4 | 1.29 |
| Nghe | 37 | 29.9 | 1.24 |
| Beginner hub | 24.5 | 26.3 | 0.93 |

---

## 10_User_moi_D0_BQ

> User mới first_open 07/08–22/09, có home_scr_view ngày 0

| Dùng ở ngày cài (D0) | User | D1 % (có dùng) | D7 % (có dùng) | D1 % (không dùng) | D7 % (không dùng) |
|---|---|---|---|---|---|
| Toàn bộ user mới (có Home ngày 0) | 44386 | 20.3 | 4.7 |  |  |
| Thi thử: nộp đề full | 4475 | 30.8 | 6.9 | 19.1 | 4.5 |
| Đề kỹ năng | 1148 | 30.1 | 6.8 | 20 | 4.7 |
| Ngữ pháp (bài) | 1949 | 28.4 | 6.7 | 19.9 | 4.6 |
| Lộ trình: làm bài | 1969 | 28.1 | 5.8 | 19.9 | 4.7 |
| HSKK | 1817 | 27 | 7.7 | 20 | 4.6 |
| Từ vựng (bài) | 6787 | 26.4 | 5.7 | 19.2 | 4.6 |
| Nghe: nộp bài | 5998 | 25.8 | 6.4 | 19.4 | 4.5 |
| Đọc: nộp bài | 4775 | 25.1 | 5.8 | 19.7 | 4.6 |
| Hán tự (bài) | 4983 | 24.8 | 5.7 | 19.7 | 4.6 |
| Lộ trình: xem | 8635 | 24 | 5.6 | 19.4 | 4.5 |
| Đấu trường / Thi online | 12263 | 23.4 | 5.5 | 19.1 | 4.4 |
| Viết | 2130 | 23.8 | 6.1 | 20.1 | 4.7 |
| Premium (xem màn) | 18002 | 22.7 | 5.5 | 18.6 | 4.2 |
| Thi thử: xem tab | 18962 | 22.3 | 5.2 | 18.8 | 4.4 |
| Tài liệu | 3842 | 22.2 | 5 | 20.1 | 4.7 |
| Đề dự đoán | 17171 | 20.3 | 4.7 | 20.3 | 4.7 |
| Nghe: xem | 16844 | 20.4 | 4.7 | 20.2 | 4.8 |
| Beginner hub | 18739 | 18.9 | 4.1 | 21.3 | 5.2 |

---

## 11_Phan_khuc_T9_BQ

> % user của phân khúc dùng tính năng trong T9. Premium = is_premium=true hoặc có event mua (proxy)

| Tính năng | Free | Premium | Beginner | HSK1 | HSK2 | HSK3 | HSK4 | HSK5+ |
|---|---|---|---|---|---|---|---|---|
| Nghe | 26.8 | 33.4 | 28.2 | 38.9 | 35.5 | 33.3 | 34.3 | 30.8 |
| Từ vựng | 21.8 | 27.4 | 29 | 32.1 | 23.3 | 23.1 | 23.1 | 27.7 |
| Thi thử | 19.1 | 24.5 | 14.5 | 26.2 | 31.3 | 31.7 | 29.2 | 25.3 |
| Đọc | 19 | 24.8 | 13.9 | 26.3 | 28.3 | 30.6 | 28.8 | 28.9 |
| Đề dự đoán | 17.4 | 22.2 | 18.8 | 21.8 | 23.3 | 26 | 32.2 | 29.6 |
| Beginner hub | 23.7 | 16.8 | 71.4 | 33.3 | 6.8 | 6.1 | 5.6 | 4.9 |
| Giải thích câu hỏi | 10.9 | 20 | 9.3 | 15.2 | 14.8 | 15.3 | 17.8 | 19.6 |
| Hán tự | 7.9 | 10 | 7.4 | 16.1 | 11.5 | 0.9 | 0.3 | 0.4 |
| Ngữ pháp | 7 | 16.2 | 4.7 | 10.7 | 10 | 9.3 | 9.9 | 11.5 |
| Lộ trình | 4.7 | 18.6 | 2.4 | 6.7 | 7.3 | 8.8 | 8.6 | 10.6 |
| Đề HSK 3.0 | 4.7 | 11.1 | 3.6 | 6 | 9 | 9.2 | 7.8 | 7.8 |
| HSKK (Nói) | 4.5 | 13.5 | 0.9 | 1.4 | 2.4 | 21.8 | 22.6 | 17.9 |
| Viết | 4.5 | 15.2 | 0.1 | 0.7 | 12 | 20.6 | 20.5 | 17.8 |
| Đấu trường / Thi online | 5.6 | 10.7 | 1.2 | 7.7 | 10.6 | 11.3 | 10.3 | 9.6 |
| Tài liệu | 4 | 10.3 | 2 | 6.1 | 5.8 | 6.5 | 6.2 | 7.6 |
| N (mẫu số) | 72354 | 1498 | 9598 | 28270 | 4553 | 5614 | 4421 | 3522 |

---

## 12_Scorecard_2026

| Tháng | Tính năng | KPI | Kết quả | Verdict | Ghi chú |
|---|---|---|---|---|---|
| T1–T5 | Đấu trường HSK 3.0 (mã ARENA60) | CR từ mã ARENA60 ≥3% | CR 2,01% (Q1 log). Reach 5,7% (T1) → đỉnh 19,8% (T5) → ~6% (T7–T9). W1 56,3% (top 2), lift 1,87 | Tối ưu | Giữ chạy theo mùa thi; tách khỏi popup sale (W38 ghi nhận chồng lấn) |
| T4–T5 | Đấu trường "Minh Kinh Bác Học" (Yangdexin) | Tăng engagement | click_special_arena 1.299 (T4) → 3.010 (T5) → ~0 từ T7 | Một phần | Chiến dịch ngắn hạn, đã kết thúc |
| T1–T3 | AI chấm nói HSKK | Doanh thu MIA +10M/tháng | User dùng AI HSKK ~500–590/tháng (T4–T8). Đơn có MIA (kèm premium + add-on, không gồm quà mia_custom) giảm từ 152 (T2) xuống 106–124/tháng (T4–T7). Gói hskk_ai: 6 đơn cả 9 tháng | Không đạt | Tăng MIA T8–T9 (156, 174 đơn) trùng mùa Đề dự đoán + Trung thu, không phải từ HSKK |
| T1–T7 | Màn kết quả mới + AI nhận xét + nút nâng cấp | Doanh thu MIA +10M/tháng | Xem đáp án sau thi 4,5–6,4K user/tháng (từ T6). Nút nâng cấp ở màn kết quả 2,0–2,2K user/tháng (từ T7) | Tối ưu | Chưa gắn được doanh thu vì source paywall chỉ có từ cuối T8 |
| T2 | Đề thi HSK 3.0 (H1–H2, mở rộng dần) | Tăng CR | Reach 7,7% → 13,4% (T8). View → bấm premium 2,5% → 11,8%. Lift người mua 3,12 (top 3). T9 còn 5,4% sau v2.3.45 | Giữ | Bright spot monetization; cần đưa lại entry trên Home |
| T2 | Tổng hợp đề HSKK | CR từ điểm chạm HSKK 4% | Không đo được (chưa có source). Reach HSKK 3,9–5,1% đi ngang. W1 56%, lift 3,29 | Tối ưu | HSKK chỉ phủ HSK3+ (22% HSK3–4) |
| T3 | Lý thuyết Từ vựng + Ngữ pháp HSK 3.0 | TOS | Reach Từ vựng 16,5% (T2) → 19,5% (T3), sau đó giảm về 11,7% (T8). Ngữ pháp đi ngang 4,7–5,6%. Phút/MAU 14,0 → 17,5 | Một phần | Tăng T3 trùng mùa thi; không giữ được |
| T6 | Beginner hub + onboarding mới (v2.3.30–34) | Giữ chân người mới | Reach 26–36% MAU (51–62% user onboarding chọn Beginner). W1 42,6% (thấp nhất). Lift người mua 0,93. User mới dùng hub ngày 0: D1 18,9% vs 21,3% | Không đạt | Khớp hướng Q4 (tool-first cho Beginner–HSK3) |
| T6 | Luồng Thi thử mới (đề kỹ năng, đề nâng cao, xem đáp án) | Completion | Doing → submit giữ 55–58%. Đề kỹ năng 1,7K → 2,4K user/tháng, completion 59–62%. Đề nâng cao 150–350 user, completion 26–28% | Giữ | Đề nâng cao cần xem lại độ khó/độ dài |
| T7 | Màn Premium MIA + paywall mới | CR | premium_mia_scr_view 7–7,7K user/tháng. Lượt xem Premium gấp đôi (13K → 24,7K) nhưng user tới màn thanh toán giữ 4,3–5,9K | Tối ưu | Tăng traffic premium chưa chuyển thành tăng thanh toán |
| T8 | Đề dự đoán (06/08 → tắt 14/09) | Doanh thu Prediction ≥12M/tháng | Reach 29,5% (T8). 142 đơn (119 T8, 23 T9); doanh thu Prediction T9 1,55M (12,9% KPI). W1 44,9%, lift 1,74. 70–81% user chỉ làm 1 đề | Dừng | Kéo ARPU xuống (T8 −17,6%); đơn chủ yếu từ user cũ |
| T9 | Home mới v2.3.45 (10/09) | D0→D1, CR | D0→D1 +5,3pp (báo cáo 15/9). Reach Thi thử 31,2 → 21,3%, Lộ trình 9,9 → 5,5%, Đề HSK 3.0 13,4 → 5,4%, Tài liệu 12,3 → 4,6%; Từ vựng 11,7 → 24,2%, Ngữ pháp 4,7 → 7,9% | Cần audit | Chuyển traffic từ nhóm lift cao sang nhóm lift thấp |
| T9 | Module Từ vựng v2.3.47 (Flip card, Shooter) | Adoption, retention | Adoption +5,3pp trên engaged user; D1 user mới không đổi (24,1 → 23,0%). User chuyển từ Test sang Flashcard | Tối ưu | Sửa 2 lỗi tracking trước khi đánh giá lại |
| T9 | Vòng quay Trung thu (22–27/09) | Đơn trong sự kiện | 7.599 user thấy popup, 1.403 bấm nâng cấp, 57 lượt quay (≈ đơn). Doanh thu T9 +0,3% MoM | Không đạt | Ăn traffic popup sale in-house |

---

## 13_Tracking_issues

| Ưu tiên | Vấn đề | Ảnh hưởng |
|---|---|---|
| P0 | Tham số source trên premium_scr_view, unlock_scr_view chỉ có từ cuối T8 (T1–T7: 100% (not set)) | Không gán được paywall cho tính năng trong 7/9 tháng |
| P0 | premium_payment_scr_view vẫn 100% (not set) đến hết T9 | Chưa biết tính năng nào đưa user tới màn thanh toán |
| P0 | User property is_premium chỉ có trên ~9% event; không có premium_status | Phân khúc Premium chỉ là proxy (n=1.498 trong T9) |
| P0 | purchase_success_click chết từ v2.3.45; purchase_completed = 0 trên iOS; in_app_purchase chỉ bắt giao dịch store | Người mua trên BQ dùng proxy (in_app_purchase ∪ purchase_completed ∪ survey_after_purchase_* ∪ midautumn_spin) |
| P1 | theory_vocab_test_result_scr_view mất ở v2.3.47; theory_vocab_shooter_scr_view spam mỗi frame (log trong build(), animation bàn phím làm vẽ lại mỗi ~16ms) | Completion TV test T9 (32,7%) bị đánh giá thấp; độ sâu Từ vựng T9 (46,9) bị thổi phồng |
| P1 | trial_exam_full_result_scr_view: ~15 event/user ở v2.3.20–2.3.23 (log trong build()); chỉ 20–60% user nộp đề có event ở v2.3.24–2.3.30 (trùng commit de91b270, 03/02); ổn định từ v2.3.31 | Không dùng màn kết quả để đo completion Thi thử T2–T5 |
| P1 | trial_exam_full_doing_scr_view và theory_gram_unit_scr_view log trong build() → 40–80 event/user. Đã sửa ở commit 9c5d4d65 (KB-3199); hết lỗi từ v2.3.30 (Ngữ pháp) và v2.3.34 (Thi thử). hskk_trial_exam_result_scr_view vẫn log trong build() | Độ sâu Thi thử/Ngữ pháp không so được trước/sau T6–T7; nên sửa nốt HSKK |
| P1 | theory_*_scr_view ở v2.3.45 bắn khi mở tab Lý thuyết (không cần vào bài) | Reach Lý thuyết dùng event cấp bài (unit/test/flc), không dùng scr_view |
| P2 | ~24% user app trong T9 không có level (không tới Home) | Bảng phân khúc theo level tính trên user có level |
| P2 | BigQuery chỉ có từ 07/08/2026; BQ T9 73.852 user app chủ động so với GA4 66.940 (+10%) | Retention/lift chỉ cho T8–T9; dùng GA4 cho xu hướng |
| P2 | Ngày 14/01 DAU vọt lên 13,8K (bình thường ~3,5K) | Có thể push/campaign; không ảnh hưởng xu hướng tháng |

---

## 14_Mapping_event

| Tính năng | Regex eventName (GA4 full-match) |
|---|---|
| Practice adoption | listen_.*\|read_.*\|write_.*\|hskk_.*\|HSKK_.* |
| Nghe | listen_.*\|listening_.* |
| Thi thử | trial_exam_(level_click\|full_.*\|skill_.*\|adv_.*) |
| Đọc | read_.*\|reading_.* |
| Từ vựng | theory_vocab_(unit_scr_view\|unit_click\|kind_click\|test_.*\|flc_.*\|flip_card_.*\|shooter_.*\|word_click\|detail_scr_view\|practice_btn_click\|all_words_scr_view\|search_click\|status_click\|filter_click)\|home_saved_vocabulary_click |
| Beginner hub | beginner_.* |
| Đề dự đoán | forecast_(list_scr_view\|item_click\|detail_scr_view\|start_click\|result_scr_view\|view_answer_click\|paywall_scr_view\|package_click\|payment_.*\|ai_.*) |
| Giải thích câu hỏi | explain_question_.* |
| Hán tự | theory_character_(unit_.*\|kind_click\|flc_.*\|test_.*\|writing_click\|choose_word_click\|type_word_click\|search_click)\|theory_hanzi_.* |
| Lộ trình | roadmap_(get_started_click\|doing_scr_view\|day_scr_view\|practice_.*\|assessment_.*\|exam_.*\|result_.*\|get_submit_click\|accomplishment_.*) |
| Tài liệu | document_scr_view\|home_document_click |
| Đề HSK 3.0 | trial_exam_hsk3_.* |
| Đấu trường / Thi online | online_trial_exam_(start_click\|doing_scr_view\|finish_click\|result)\|online_exem_scr_view\|click_special_arena |
| Ngữ pháp | theory_gram_(unit_.*\|search_click)\|theory_grammar_.*\|home_saved_grammar_click |
| Viết | write_.*\|writing_.* |
| HSKK (Nói) | hskk_.*\|HSKK_.* |

---

## 15_PM_Scorecard_2026

> Nguồn: mục G (đánh giá Senior PM, 06/10/2026) trong báo cáo .md. Mục tiêu 2027 là đề xuất, chưa được BO duyệt.

| Tầng | Chỉ số | Thực tế 2026 (kỳ) | Mục tiêu (nguồn) | Benchmark | Đánh giá |
|---|---|---|---|---|---|
| Acquisition | New users (GA4) | 20,5K (T1) → 32–37K/tháng (T6–T9) | – | TOPIK 24–41K | 🟢 tăng +57% T1→T9 |
| Acquisition | User tổng (PBI) | 37.496 (T9), −16,3% MoM | ~51.000 (KH T9) | – | 🔴 73,5% KH |
| Acquisition | Organic share | 56,6% (T9) so với 65,7% (T9/25). Organic VN −20,6% YoY | 61,8% (KH T9) | – | 🔴 |
| Acquisition | CPI Ads | 3.545đ (T9) | ≤2.700đ | – | 🔴 vượt 31% |
| Acquisition | Me/Re | 34,75% (T9) | trần 33% | – | 🔴 |
| Acquisition | Cơ cấu thị trường | VN 87,8% doanh thu. TH: Me/Re 108,5%. ID đạt 102,6% KH với ME ≈0 | Q4 plan: VN+TH | – | 🟡 VN phụ thuộc 1 thị trường |
| Activation | first_open → Home | 80,4%. Gỡ app ngay D0 12,9% (T8) | – | – | 🔴 |
| Activation | Beginner trong NU | 44–49% NU chọn Beginner (T8–T9) | – | – | ⚪ đặc điểm tệp |
| Activation | D1 theo level (T8) | Beginner 7,1%, HSK1 22,9%, HSK2–3 ~28% | – | – | 🔴 Beginner |
| Activation | Hoàn thành bài/đề ngày 0 | Nghe nộp bài 13,5%, nộp đề full 10,1% NU (10_User_moi_D0_BQ). Nhóm hoàn thành có D1 cao hơn ~+11pp | – | – | 🟡 đòn bẩy chưa khai thác |
| Activation | Skip đăng ký | 62% (Q1) | <40% (Q1 health) | – | 🔴 |
| Engagement | DAU/MAU | 5,8–6,1% cả 9 tháng (GA4) | ≥10% NSM; ≥9% cuối Q3 (Trục 0); 15→25% (HSK strategy) | TOPIK 8,8% (BQ, khác nguồn đo) | 🔴 |
| Engagement | Phút engagement/MAU/tháng | 14,0–18,7, T9 16,2 | TOS 12 phút (Q2 plan) | TOPIK 23,0 (T9) | 🔴 |
| Engagement | Ngày dùng/tháng; phút/phiên | ~1,95 ngày; 5,4–5,9 phút/phiên (BQ) | – | Q1 health: 5–8 phiên/user | 🔴 |
| Engagement | Practice adoption | 34% (T1) → 46% (T7) → 38,6% (T9) | – | TOPIK 35,6% | 🟡 tốt hơn TOPIK, giảm ở T9 |
| Retention | D1 (internal) | 15,8% → 18,4% (T1→T6) | 20% (Q2 plan); 22% (Trục 0) | TOPIK D1 cohort tính năng 16,4% | 🟡 |
| Retention | D7 (internal) | 3,7–4,3% | 7% (internal); 35% (HSK strategy) | – | 🔴 |
| Retention | D30 (internal) | 1,19–1,54%, −39% YoY (T6). Không có số cho T7–T9 | 2,0% (Q2); ≥2,5% Gate 1 | TOPIK cohort T8 2,06%; ngành 8–12% (STRATEGY) | 🔴 |
| Retention | W1 toàn app (BQ, T8–T9) | 36,1%; tính năng ngách 55–57% | – | TOPIK 33,8% | 🟢 nhỉnh hơn TOPIK |
| Monetization | CR tổng (PBI) | 1,123% (T9) so với 1,456% (T9/25) | 1,40% (KH T9); 2% (HSK strategy); 6–8% Q4 (HSK strategy) | iOS CR dòng Migii 2,4% (STRATEGY) | 🔴 −0,33pp YoY |
| Monetization | CR theo level (GA4, thiếu web) | Beginner 0,10% · HSK1 0,13% · HSK2–3 0,33–0,34% · HSK4 0,39% | – | – | 🔴 Beginner/HSK1 |
| Monetization | ARPU / ARPPU CORE | 648K / 650K (T9), ARPPU CORE +8,7% YoY | ~542K (KH T9) | – | 🟢 |
| Monetization | Cơ cấu gói | Gói vĩnh viễn 80,6% doanh thu; 71% kỳ premium là vĩnh viễn | – | – | 🟡 rủi ro mô hình |
| Monetization | Renewal (số sạch) | 8,6% (30/350). Renew CORE PBI 7,7% | Renew CORE ≥8% | TOPIK 5,9% | 🟡 |
| Monetization | Upsell (số sạch) | 2,4% (73/3.079) | ARPU +40% (HSK strategy) | TOPIK 6,1% | 🔴 |
| Monetization | Doanh thu | T1–T9 2.064,7M (33% của 700M×9). T9 273M (39%). Đi ngang YoY | 700M/tháng; ≥220M/tháng Q2 | TOPIK đạt 72% mục tiêu năm | 🔴 |
| Monetization | Đề dự đoán | 142 đơn/9 tháng; T9 1,55M | ≥12M/tháng | – | 🔴 12,9% |
| Monetization | Premium "ngủ" | 44% Premium dormant (data brief) | – | – | 🔴 |
| Quality/đo lường | Tracking | 10 lỗi đang mở, 4 lỗi P0 (source thanh toán, is_premium, event mua) | – | – | 🔴 |
| Quality/đo lường | CSAT | 84,3% (Q1); HSKK 57,9%. Sau Q1 không còn theo dõi | – | – | 🟡 thiếu |
| Quality/đo lường | Personas | n=1 phỏng vấn (09/2026) | n≥10, 3–5 personas trước 25/04 | – | 🔴 |

---

## 16_PM_Phan_bien

> Nguồn: mục G (đánh giá Senior PM, 06/10/2026) trong báo cáo .md. Mục tiêu 2027 là đề xuất, chưa được BO duyệt.

| Kết luận trong báo cáo | Vấn đề | Cần làm |
|---|---|---|
| "Lộ trình/HSKK/Đề 3.0 lift >3x → tính năng ra tiền" | Nhiễu do level. HSKK reach HSK3–4 21,8–22,6% so với HSK1 1,4%; CR HSK3–4 cao gấp ~2,6–3 lần HSK1. Phần lớn lift có thể chỉ phản ánh tệp HSK3+ | Tính lift trong cùng level. Đo nhân quả bằng A/B entry trên Home |
| Mẫu người mua 665 (proxy) | Proxy gồm midautumn_spin và survey; thiếu web (24% doanh thu T9) và iOS (purchase_completed = 0). So với 1.097 đơn T8–T9, proxy có thể sót ~40% | Join đơn backend theo userId vào BQ |
| BQ T8–T9 đại diện cho cả năm | Hai tháng này trùng FOMO HSK 3.0, Đề dự đoán, Thi online, Trung thu, tức là không phải trạng thái nền | Chỉ dùng để xếp hạng tương đối; chờ 1 quý "sạch" |
| "Home v2.3.45 đẩy traffic khỏi nhóm ra tiền" 🔴 | Reach dịch chuyển là thật, nhưng CR PBI T9 đi ngang MoM (1,103 → 1,123%), đơn CORE 402 → 405. v2.3.45 có D0→D1 +5,3pp, Beginner +102% phút. Chưa chứng minh được thiệt hại doanh thu | A/B theo level, không revert toàn bộ |
| "Beginner hub giữ chân kém nhất, tương quan âm" | W1 Beginner hub 42,6% vẫn cao hơn toàn app (36,1%). So D1 18,9% với 21,3% là so tệp Beginner với tệp lẫn HSK2–4 | So trong nội bộ Beginner (dùng hub và không dùng) |
| HSK 5,9% so với TOPIK 8,8% DAU/MAU | Khác nguồn đo (GA4 so với BQ). BQ HSK cao hơn GA4 ~10%. W1 HSK lại cao hơn TOPIK | Chuẩn hóa một định nghĩa DAU/MAU cho toàn dòng Migii |
| "Retention System chưa làm nên D30 đứng yên" | Hợp lý nhưng chưa kiểm chứng. TOPIK có Wrong drill (W1 57,6%) mà DAU/MAU cũng chưa đạt 9% | Đặt kỳ vọng thận trọng cho Streak/SRS |

---

## 17_PM_Chi_so_thieu

> Nguồn: mục G (đánh giá Senior PM, 06/10/2026) trong báo cáo .md. Mục tiêu 2027 là đề xuất, chưa được BO duyệt.

| Chỉ số | Vì sao cần | Trạng thái |
|---|---|---|
| Exam-readiness (NSM lagging của STRATEGY) | Là North Star chính thức nhưng chưa từng được định nghĩa hay đo | Không có |
| Pass rate / điểm thi thật | Cơ sở cho "Cam kết thi đỗ" và marketing kết quả | Không có |
| Ngày thi mục tiêu + phiên bản (2.0/3.0) của user | Cá nhân hóa, win-back theo lịch thi | Không thu thập |
| D30 theo cohort tháng × level × platform × version | Gate 1 | Dừng ở T6 |
| NPS; CSAT định kỳ | Đo chất lượng | Chỉ có CSAT Q1 |
| Usage AI 30 ngày sau mua MIA | Xác định giá trị thật của MIA | Không có |
| CR theo level trên mọi kênh (gồm web, chuyển khoản) | GA4 chỉ bắt giao dịch store | Không có |

---

## 18_KPI_2027

> Nguồn: mục G (đánh giá Senior PM, 06/10/2026) trong báo cáo .md. Mục tiêu 2027 là đề xuất, chưa được BO duyệt.

| Cấp | Chỉ số | Định nghĩa / cách đo | Baseline 2026 | Mục tiêu 2027 |
|---|---|---|---|---|
| NSM lagging | Exam-Ready Learners/tháng | User có ngày thi + level mục tiêu, trong 30 ngày đạt điểm thi thử ≥ ngưỡng đỗ ở level đó (ví dụ HSK3 3.0 pilot 180/300) và đã luyện cả Nghe, Đọc, Nói/Viết. Đo bằng BQ + user property mới | Chưa có | Q1: chốt định nghĩa và baseline. Q4: +50% so với baseline Q2 |
| NSM leading | Weekly Learning Days | Số ngày/tuần có ≥1 bài hoàn thành (không tính notification/landing) trên WAU | Chưa có; proxy ~1,95 ngày/tháng | ≥2,0 ngày/tuần với WAU |
| Leading (STRATEGY) | DAU/MAU | Một định nghĩa thống nhất toàn dòng (đề xuất BQ, user chủ động) | 5,9% (GA4) | 8% Q4/2027 ⚠️ |
| Activation | % NU hoàn thành ≥1 bài/đề ngày 0 | BQ, NU có Home ngày 0 | Thành phần: Nghe 13,5%, đề 10,1% | ≥30% |
| Activation | Gỡ app D0 | app_remove D0 / first_open | 12,9% | ≤9% |
| Retention | D1 / D7 / D30 NU | Một định nghĩa, cohort tháng × level × platform | 18,4% / 4,3% / 1,3–1,5% | 24% / 6% / 2,0% (Q2) → 2,5% (Q4) |
| Retention | D1 Beginner | Như trên | 7,1% | ≥15% |
| Monetization | CR tổng (PBI) | Đơn / user | 1,123% (T9) | ≥1,5% TB năm ⚠️ |
| Monetization | Renewal sạch / Renew CORE | hsk-upsell-renewal / PBI | 8,6% / 7,7% | 12% / ≥10% |
| Monetization | Upsell sạch | Như trên | 2,4% | ≥5% (gần TOPIK 6,1%) |
| Monetization | ARPPU CORE | PBI | 650K | ≥650K, không mua tăng trưởng bằng sale sâu |
| Business | Doanh thu năm | PBI | ~2,88B (ước: T1–T9 2.064,7M + Q4 giữ mức T9) | ~3,9B (+36%, giữ thị phần); stretch 4,5B ⚠️ |
| Business | Me/Re | PBI | 34,75% (T9) | ≤30% |
| Quality | NPS quý; CSAT HSKK | Survey in-app | CSAT HSKK 57,9% (Q1) | NPS baseline Q1; CSAT HSKK ≥75% |

---

## 19_Gate_2027

> Nguồn: mục G (đánh giá Senior PM, 06/10/2026) trong báo cáo .md. Mục tiêu 2027 là đề xuất, chưa được BO duyệt.

| Kết quả Gate 1 | Điều kiện | Quyết định 2027 |
|---|---|---|
| Pass | D30 ≥2,5%, margin đạt, Học+Luyện live | Scale theo STRATEGY; rollout sang TOPIK theo Gate 1a. Khả năng thấp |
| Fail mềm (dự kiến) | D30 1,5–2,5%, contribution dương, có Habit MVP/AI Output ship trong Q4–Q1 | Gia hạn pilot đến Gate 1b cuối Q2/2027: D30 ≥2,0%, DAU/MAU ≥7%, Me/Re ≤30%. Không rollout Học+Luyện sang TOPIK/JLPT trước Gate 1b |
| Fail cứng | D30 <1,5% sau Q2/2027 hoặc contribution âm 2 quý liền | Harvest: dừng đầu tư Depth, giữ dev ≤5% cho HSK 3.0 exam-prep, Me/Re ≤25%. Gate 3 (Q4/2027) quyết định kill |
| Kill | Chỉ khi contribution âm kéo dài | Không khuyến nghị hiện tại, vì Re–ME T9 vẫn 178M |

---

## 20_Roadmap_2027

> Nguồn: mục G (đánh giá Senior PM, 06/10/2026) trong báo cáo .md. Mục tiêu 2027 là đề xuất, chưa được BO duyệt.

| Quý | Hành động | Vấn đề | KPI (baseline → mục tiêu) | Owner | Ưu tiên |
|---|---|---|---|---|---|
| Q1/2027 | Hoàn tất nội dung + đề thi thử 3.0 cấp 1–6 theo syllabus 11/2025 (sách chính thức mới đến cấp 3) | #6 | Phủ 3.0 cấp 1–6: 4/6 → 6/6 cấp | Content + PO | P0 |
| Q1/2027 | Onboarding v2: hỏi level 3.0 + ngày thi; dời đăng ký; ẩn popup Premium tới sau bài đầu; dẫn vào 1 bài ngắn đúng level | #2 | % NU hoàn thành bài D0 ~10–14% → 25%; gỡ D0 12,9% → 11% | PO + UIUX | P0 |
| Q1/2027 | Habit MVP: SRS chữ Hán/từ vựng + streak + "Hôm nay ôn gì" + push deep-link (Q4 plan P0) | #1 | D7 4,3% → 5%; DAU/MAU 5,9% → 6,5% | PO + Tech | P0 |
| Q1/2027 | Dashboard cohort thống nhất + khung A/B (Remote Config, holdout 10%) | #4 | 100% release lớn có A/B/holdout | Data + Tech | P0 |
| Q1/2027 | Pricing test (H-05 trễ từ Q2/2026): vĩnh viễn, 12M, Starter cho Beginner/HSK1 | #5, #7 | Có dữ liệu CR × ARPPU cho ≥2 tier | PO + BO | P1 |
| Q2/2027 | AI chấm Nói 3.0 (4 bài Nói cấp 3–6) theo rubric; sửa ghi âm trước khi tăng độ chính xác | #6, #10 | CSAT HSKK 57,9% → 70%; reach HSKK HSK3–4 ~22% → 35% | PO + Tech (AI) | P0 |
| Q2/2027 | AI chấm Viết 3.0 cho HSK2+ (đoạn 80 chữ ở cấp 4, …); bán token trong ngữ cảnh khi hết lượt | #6, #7 | Viết → bấm AI 25,6% → 45%; upsell 2,4% → 3,5% | PO + Tech | P0 |
| Q2/2027 | Entry ôn thi theo level trên Home (theo kết quả A/B Q4) | #3, #5 | Tỷ lệ user thật tới màn thanh toán ~5,3% → ≥6,5% (premium-entry-flow) | PO + UIUX | P1 |
| Q2/2027 | Win-back theo lịch thi cho user hết hạn và user vĩnh viễn đang "ngủ" | #7, #10 | Renew CORE 7,7% → 9% | MKT + PO | P1 |
| Q2/2027 | Chấm Gate 1b | – | D30 ≥2,0%, DAU/MAU ≥7%, Me/Re ≤30% | BO | P0 |
| Q3/2027 | Exam-Readiness Score + kế hoạch tới ngày thi (dùng tag kỹ năng, chưa cần "Smart Weakness Engine" đầy đủ) | NSM | Exam-Ready Learners: +25% so với baseline Q2 | PO + Data | P0 |
| Q3/2027 | Khảo sát kết quả thi sau mỗi kỳ (pass rate tự báo) | Thiếu NSM | ≥500 phản hồi/kỳ | PO + MKT | P1 |
| Q3/2027 | Pricing tiers chính thức (nếu test Q1 dương) | #7 | ARPPU CORE ≥650K; upsell → 5% | PO + BO | P1 |
| Q3/2027 | Pronunciation Lab (tone drill VN) cho Beginner/HSK1 | #2, #5 | D1 Beginner 7,1% → 12% | PO + Tech | P2 |
| Q4/2027 | Nếu đạt Gate 1b: tăng UA VN có gate theo tuần; mở thị trường thứ hai qua organic/affiliate (ID có tín hiệu) | #8 | Doanh thu năm ~3,9B; organic share 56,6% → 62% | MKT | P1 |
| Q4/2027 | Chỉ cân nhắc "Cam kết thi đỗ" nếu đã có pass rate ≥2 kỳ thi | NSM | Pass rate có dữ liệu | BO + PO | P2 |
| Q4/2027 | Chấm Gate 3 (STRATEGY): HSK profitable hay harvest/kill | – | D30 2,5%; DAU/MAU 8%; Me/Re ≤30% | BO | P0 |

---

## 21_Xung_dot_chien_luoc

> Nguồn: mục G (đánh giá Senior PM, 06/10/2026) trong báo cáo .md. Mục tiêu 2027 là đề xuất, chưa được BO duyệt.

| Đề xuất | Xung đột | Lý do vẫn đề xuất |
|---|---|---|
| D30 ≥2,5% dời sang Q4/2027, thêm Gate 1b | Gate 1 STRATEGY đặt ở Q4/2026 | Không có sản phẩm retention nào ship trong 2026, nên không có gì để chấm |
| DAU/MAU 8% (2027) | NSM ≥10%; Trục 0 ≥9% | 9 tháng đứng yên ở 5,9%. TOPIK chưa đạt 9% dù có Wrong drill |
| CR ≥1,5%; doanh thu ~3,9B | HSK strategy: 700M/tháng, CR 2% → 6–8%. Lộ trình $400K/2028 (≈10B VND theo tỷ giá ngầm định 23,05B = $920K) cần ~+86%/năm | Mục tiêu cũ không có baseline. +36% là mức giữ được thị phần |
| "Học" = tools (SRS, Pronunciation) + kỹ năng đầu ra, không xây Learning Path bài bản | STRATEGY Trục 1 định nghĩa "Học = Learning Path"; Q4 plan đã chọn tool-first | Persona và dữ liệu cho thấy user dùng app bổ trợ trung tâm. Cần BO chốt định nghĩa "Học+Luyện live" cho Gate |
| Không rollout Học+Luyện sang TOPIK trước Gate 1b | Đúng với Gate 1 STRATEGY | – |
| Thị trường VN-first, ID organic, dừng TH paid | Q4 plan chọn VN + TH | TH lỗ nặng nhất T8–T9 |

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[strategy/migii-hsk-strategy-2026.md]] — Chiến lược Migii HSK 2026
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/01-Product/2026-10-07-migii-hsk-feature-data-t1-t9-raw-va-cach-tinh.md]] — Data raw và cách tính HSK
- [[reports/analysis/2026-10-06-hsk-feature-effectiveness-t1-t9.md]] — Đánh giá tính năng HSK T1–T9
- [[Data_review_2026/05-Khach-hang/2026-10-07-csat-feedback-hsk-converted.md]] — CSAT feedback HSK theo chủ đề
- [[reports/yearly/2026-product.md]] — Review Product 2026 — Migii & Thị trường
