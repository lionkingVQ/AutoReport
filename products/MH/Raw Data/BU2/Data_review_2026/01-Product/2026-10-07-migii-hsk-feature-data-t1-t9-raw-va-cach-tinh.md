---
title: "Migii HSK — Data raw & cách tính: đánh giá hiệu quả tính năng T1–T9/2026"
date: 2026-10-07
role: product
product: migii-hsk
tags: [data-review-2026, hsk, feature-effectiveness, raw-data, methodology]
---

# Migii HSK — Data raw & cách tính (T1–T9/2026)

File này lưu **số liệu thô** và **cách tính** đứng sau báo cáo [[2026-10-06-hsk-feature-effectiveness-t1-t9]]. Mục đích: người khác có thể kiểm tra lại hoặc tính lại mọi chỉ số trong báo cáo mà không cần query lại.

- **Kỳ:** 01/01 → 30/09/2026. Query ngày 06/10/2026.
- **File đi kèm:** `2026-10-07-migii-hsk-feature-data-t1-t9.xlsx` (cùng folder, 27 sheet: chỉ số đã tính theo tháng, mục G đánh giá Senior PM).
- **Báo cáo phân tích:** `reports/analysis/2026-10-06-hsk-feature-effectiveness-t1-t9.md`. Dashboard: `.html` cùng tên.
- **Không có dữ liệu cá nhân.** Đơn hàng chỉ ở mức tổng theo tháng × SKU.

---

## 1. Nguồn dữ liệu

| Nguồn | Phạm vi | Cách truy cập | Dùng cho |
|---|---|---|---|
| GA4 Data API, property Migii HSK | 01/01–30/09/2026. 3 stream: `Migii HSK` (iOS), `Migii HSK Android`, web | MCP `ga4_run_report`, `product=hsk` | Xu hướng T1–T9: MAU, DAU, reach, độ sâu, completion, phễu, survey |
| BigQuery `migii-hsk.analytics_283900292.events_*` | **07/08–30/09/2026** (bảng sớm nhất `events_20260807`) | MCP `ga4_bq_query`, `product=hsk` | Retention, lift người mua, user mới D0, phân khúc T9, đối chiếu |
| `data/raw/purchase-history-2024-06_2026-10.xlsx`, sheet HSK | Giao dịch tạo 01/01–30/09/2026 | Python (openpyxl) | Đơn hàng theo tháng × SKU |
| Báo cáo marketing tháng (`reports/monthly/marketing/migii-hsk/`, `reports/quarterly/marketing/migii-hsk/2026-Q1-HSK-marketing.md`) | T1–T9 | Đọc file | Doanh thu tháng |
| Code app `migii_hsk_flutter` (nhánh `origin/develop`) | – | `git grep`, `git log -S` | Xác minh nguyên nhân lỗi tracking |

---

## 2. Data raw
### 2.1 Nền tảng theo tháng × stream (GA4)

| Chỉ số | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| activeUsers chủ động – iOS | 36.757 | 25.467 | 36.373 | 34.485 | 34.582 | 38.185 | 37.884 | 38.570 | 39.007 |
| activeUsers chủ động – Android | 23.771 | 20.530 | 26.233 | 26.913 | 26.546 | 30.733 | 30.085 | 32.204 | 27.933 |
| **MAU chủ động app (iOS + Android)** | 60.528 | 45.997 | 62.606 | 61.398 | 61.128 | 68.918 | 67.969 | 70.774 | 66.940 |
| activeUsers thô (không filter) – iOS | 36.757 | 25.467 | 36.373 | 34.485 | 34.582 | 38.192 | 37.884 | 38.571 | 39.012 |
| activeUsers thô – Android | 24.032 | 20.858 | 26.663 | 27.288 | 26.927 | 31.236 | 30.495 | 32.785 | 28.594 |
| newUsers – iOS | 10.405 | 7.690 | 15.540 | 13.983 | 12.863 | 17.202 | 16.494 | 17.900 | 17.467 |
| newUsers – Android | 10.051 | 10.123 | 14.613 | 14.588 | 13.457 | 17.159 | 16.812 | 19.366 | 14.553 |
| **newUsers app** | 20.456 | 17.813 | 30.153 | 28.571 | 26.320 | 34.361 | 33.306 | 37.266 | 32.020 |
| userEngagementDuration (giây) – iOS | 35.353.689 | 23.297.078 | 43.021.000 | 43.750.957 | 43.801.836 | 46.125.584 | 44.366.761 | 44.626.340 | 44.173.476 |
| userEngagementDuration (giây) – Android | 20.917.126 | 15.312.566 | 22.817.298 | 23.786.105 | 24.609.270 | 25.708.704 | 24.278.091 | 25.615.284 | 20.754.624 |
| sessions chủ động – iOS | 82.606 | 56.383 | 85.686 | 81.155 | 80.144 | 87.974 | 88.316 | 87.471 | 91.236 |
| sessions chủ động – Android | 57.039 | 44.090 | 61.665 | 62.369 | 60.861 | 71.987 | 66.614 | 68.530 | 54.758 |
| activeUsers chủ động – web (không tính) | 3.799 | 2.058 | 3.336 | 3.557 | 3.673 | 4.777 | 5.271 | 5.730 | 5.112 |
| newUsers – web (không tính) | 5.790 | 2.241 | 3.902 | 4.471 | 4.387 | 6.298 | 7.357 | 9.719 | 8.895 |
| DAU trung bình app | 3.503 | 2.774 | 3.681 | 3.730 | 3.625 | 4.204 | 3.971 | 4.086 | 3.963 |

### 2.2 DAU app theo ngày (GA4, iOS + Android, user chủ động)

Mỗi dòng là một ngày trong tháng; cột là tháng.

| Ngày | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.143 | 2.649 | 3.520 | 4.601 | 3.589 | 3.606 | 4.333 | 3.619 | 3.844 |
| 2 | 2.844 | 2.703 | 3.437 | 3.587 | 3.828 | 3.740 | 4.261 | 3.646 | 4.262 |
| 3 | 2.785 | 2.747 | 3.594 | 3.417 | 3.790 | 4.198 | 4.075 | 3.876 | 4.135 |
| 4 | 3.171 | 3.297 | 3.953 | 3.706 | 3.418 | 4.566 | 3.808 | 3.763 | 3.813 |
| 5 | 3.639 | 2.643 | 3.570 | 3.698 | 3.742 | 4.115 | 4.016 | 4.027 | 3.762 |
| 6 | 3.742 | 2.520 | 3.602 | 3.577 | 3.846 | 3.721 | 4.076 | 4.252 | 3.435 |
| 7 | 3.158 | 2.608 | 3.302 | 3.900 | 3.905 | 3.651 | 4.231 | 3.996 | 3.930 |
| 8 | 3.374 | 2.536 | 3.155 | 4.489 | 3.631 | 3.904 | 4.434 | 3.461 | 4.082 |
| 9 | 3.013 | 2.404 | 3.361 | 3.599 | 3.631 | 3.850 | 4.397 | 3.862 | 4.408 |
| 10 | 3.262 | 2.526 | 3.540 | 3.619 | 3.801 | 4.384 | 4.007 | 3.902 | 4.338 |
| 11 | 3.357 | 3.044 | 4.096 | 3.390 | 3.550 | 4.751 | 3.687 | 4.018 | 4.083 |
| 12 | 3.361 | 2.724 | 3.379 | 3.615 | 3.679 | 4.315 | 3.782 | 4.369 | 3.900 |
| 13 | 3.905 | 2.470 | 3.155 | 3.213 | 3.911 | 4.021 | 3.843 | 4.594 | 3.960 |
| 14 | 13.812 | 2.545 | 3.165 | 3.229 | 3.753 | 4.136 | 3.888 | 4.221 | 4.745 |
| 15 | 3.978 | 2.180 | 3.496 | 3.912 | 3.443 | 4.433 | 4.065 | 3.852 | 4.308 |
| 16 | 3.171 | 1.977 | 3.932 | 4.368 | 3.326 | 4.548 | 4.260 | 4.169 | 4.523 |
| 17 | 2.923 | 2.337 | 3.936 | 3.533 | 3.439 | 4.999 | 3.822 | 4.248 | 4.312 |
| 18 | 3.107 | 2.451 | 4.260 | 3.539 | 3.342 | 4.822 | 3.730 | 4.216 | 4.232 |
| 19 | 3.260 | 2.815 | 4.270 | 3.998 | 3.810 | 4.071 | 3.624 | 4.647 | 3.719 |
| 20 | 3.428 | 2.423 | 3.707 | 3.425 | 3.645 | 4.057 | 3.634 | 4.691 | 3.612 |
| 21 | 3.537 | 2.722 | 3.787 | 3.675 | 3.641 | 3.939 | 3.698 | 4.327 | 3.634 |
| 22 | 3.103 | 2.918 | 4.296 | 4.283 | 3.601 | 4.025 | 3.878 | 4.069 | 3.693 |
| 23 | 2.842 | 3.103 | 3.983 | 3.668 | 3.594 | 4.235 | 3.970 | 4.164 | 3.965 |
| 24 | 2.743 | 3.489 | 3.761 | 3.590 | 3.655 | 4.482 | 3.432 | 3.965 | 3.735 |
| 25 | 2.832 | 3.970 | 4.503 | 3.561 | 3.337 | 4.318 | 3.690 | 4.100 | 3.684 |
| 26 | 2.712 | 3.412 | 3.689 | 3.856 | 3.367 | 4.121 | 3.774 | 4.152 | 3.773 |
| 27 | 2.996 | 3.288 | 3.472 | 3.759 | 3.664 | 4.205 | 3.974 | 4.267 | 3.376 |
| 28 | 3.387 | 3.175 | 3.616 | 3.434 | 3.696 | 4.085 | 4.067 | 4.054 | 3.775 |
| 29 | 2.814 | – | 3.615 | 3.963 | 3.603 | 4.278 | 4.437 | 4.154 | 3.793 |
| 30 | 2.759 | – | 3.458 | 3.691 | 3.605 | 4.554 | 4.450 | 4.210 | 4.058 |
| 31 | 2.426 | – | 3.488 | – | 3.522 | – | 3.772 | 3.783 | – |

Ghi chú: 14/01 DAU vọt lên 13.812 (iOS 9.600), có thể do push/campaign.

### 2.3 Tính năng × tháng × stream (GA4): user và eventCount

| Tính năng / chỉ số | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| Practice adoption (Nghe/Đọc/Viết/HSKK) – user iOS | 12.006 | 8.818 | 16.288 | 15.067 | 14.542 | 17.509 | 17.518 | 17.317 | 15.451 |
|   user Android | 8.605 | 7.787 | 11.609 | 11.883 | 11.482 | 14.350 | 13.984 | 14.301 | 10.399 |
| Luyện Nghe – user iOS | 8.741 | 6.418 | 12.097 | 11.156 | 10.806 | 13.240 | 13.231 | 12.967 | 11.788 |
|   user Android | 6.541 | 5.994 | 8.999 | 9.313 | 8.973 | 11.481 | 11.245 | 11.189 | 8.188 |
|   eventCount iOS | 109.102 | 78.563 | 143.858 | 129.718 | 127.970 | 150.568 | 156.076 | 153.164 | 132.337 |
|   eventCount Android | 84.202 | 71.829 | 104.474 | 106.833 | 109.259 | 135.400 | 126.472 | 129.863 | 89.223 |
| Luyện Đọc – user iOS | 6.754 | 5.019 | 9.568 | 8.681 | 8.375 | 10.139 | 10.137 | 10.269 | 8.502 |
|   user Android | 5.236 | 4.663 | 7.013 | 7.187 | 6.786 | 8.522 | 8.124 | 8.784 | 5.678 |
|   eventCount iOS | 91.435 | 60.260 | 115.632 | 105.290 | 103.488 | 121.980 | 124.685 | 133.915 | 103.576 |
|   eventCount Android | 68.015 | 57.238 | 86.105 | 86.047 | 84.991 | 102.936 | 93.968 | 110.370 | 64.782 |
| Luyện Viết – user iOS | 1.668 | 1.224 | 2.554 | 2.617 | 2.469 | 2.851 | 2.772 | 2.919 | 2.306 |
|   user Android | 982 | 773 | 1.439 | 1.518 | 1.417 | 1.506 | 1.391 | 1.638 | 1.149 |
|   eventCount iOS | 15.550 | 10.826 | 20.514 | 20.489 | 20.364 | 19.819 | 19.222 | 20.906 | 18.244 |
|   eventCount Android | 8.449 | 6.282 | 9.974 | 9.924 | 10.738 | 8.956 | 8.657 | 11.287 | 7.799 |
| HSKK (Nói) – user iOS | 1.606 | 1.102 | 1.903 | 1.717 | 1.592 | 1.768 | 1.823 | 2.184 | 2.199 |
|   user Android | 912 | 685 | 1.069 | 984 | 886 | 936 | 918 | 1.138 | 1.243 |
|   eventCount iOS | 45.604 | 30.746 | 61.317 | 52.816 | 53.697 | 53.103 | 53.543 | 58.977 | 49.250 |
|   eventCount Android | 27.147 | 17.685 | 30.691 | 29.923 | 28.792 | 28.780 | 24.236 | 33.424 | 28.859 |
| Thi thử (đề full/kỹ năng/nâng cao) – user iOS | 9.313 | 6.167 | 11.150 | 11.087 | 11.047 | 12.076 | 12.089 | 12.716 | 9.159 |
|   user Android | 6.519 | 5.296 | 7.611 | 7.892 | 7.882 | 9.023 | 8.526 | 9.372 | 5.085 |
|   eventCount iOS | 762.099 | 422.792 | 756.595 | 717.431 | 765.938 | 686.886 | 212.906 | 189.385 | 138.096 |
|   eventCount Android | 163.009 | 97.042 | 148.575 | 155.121 | 179.114 | 172.314 | 105.250 | 109.276 | 53.097 |
| Đề HSK 3.0 – user iOS | 3 | 2.281 | 4.544 | 4.529 | 4.487 | 5.353 | 5.277 | 5.600 | 2.271 |
|   user Android | 1 | 1.257 | 2.817 | 3.189 | 3.109 | 3.712 | 3.642 | 3.896 | 1.319 |
|   eventCount iOS | 30 | 4.188 | 9.707 | 10.392 | 10.005 | 11.896 | 12.849 | 14.184 | 5.187 |
|   eventCount Android | 9 | 2.283 | 6.273 | 7.177 | 6.942 | 8.195 | 8.770 | 9.347 | 3.042 |
| Đấu trường / Thi online – user iOS | 2.035 | 2.137 | 6.049 | 6.601 | 7.373 | 4.381 | 2.371 | 2.464 | 2.667 |
|   user Android | 1.411 | 1.924 | 3.841 | 4.415 | 4.742 | 2.983 | 1.720 | 1.778 | 1.516 |
|   eventCount iOS | 66.231 | 72.260 | 156.642 | 127.588 | 65.844 | 35.167 | 29.216 | 34.786 | 33.924 |
|   eventCount Android | 16.361 | 19.396 | 38.000 | 34.771 | 29.702 | 15.782 | 12.784 | 14.078 | 11.338 |
| Đề dự đoán – user iOS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10.361 | 7.955 |
|   user Android | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10.541 | 4.981 |
|   eventCount iOS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 57.992 | 38.646 |
|   eventCount Android | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 49.524 | 20.426 |
| Lộ trình – user iOS | 4.476 | 3.060 | 5.742 | 5.110 | 4.947 | 6.304 | 5.924 | 4.236 | 2.229 |
|   user Android | 3.111 | 2.627 | 3.721 | 3.835 | 3.769 | 4.982 | 4.885 | 2.779 | 1.471 |
|   eventCount iOS | 63.295 | 46.845 | 74.714 | 69.885 | 59.638 | 72.121 | 64.534 | 51.486 | 29.491 |
|   eventCount Android | 36.285 | 26.647 | 39.337 | 38.334 | 43.995 | 47.858 | 46.208 | 26.609 | 13.424 |
| Từ vựng – user iOS | 5.508 | 3.957 | 7.034 | 6.323 | 6.043 | 5.663 | 4.772 | 4.631 | 9.643 |
|   user Android | 4.196 | 3.647 | 5.156 | 5.223 | 5.029 | 4.769 | 3.923 | 3.680 | 6.542 |
|   eventCount iOS | 77.833 | 54.579 | 99.609 | 92.347 | 84.363 | 75.897 | 62.598 | 59.048 | 531.982 |
|   eventCount Android | 46.305 | 42.036 | 57.894 | 60.126 | 57.213 | 46.161 | 40.670 | 40.875 | 226.814 |
| Hán tự – user iOS | 3.296 | 2.308 | 4.298 | 3.851 | 3.751 | 4.755 | 4.295 | 3.785 | 3.361 |
|   user Android | 2.754 | 2.442 | 3.333 | 3.413 | 3.329 | 4.404 | 4.146 | 3.517 | 2.511 |
|   eventCount iOS | 39.311 | 26.215 | 54.683 | 48.229 | 46.914 | 59.675 | 44.741 | 39.516 | 34.274 |
|   eventCount Android | 31.489 | 29.027 | 38.654 | 38.619 | 40.531 | 60.925 | 46.515 | 36.509 | 24.458 |
| Ngữ pháp – user iOS | 1.669 | 1.159 | 2.062 | 1.868 | 1.748 | 1.916 | 1.902 | 1.883 | 3.262 |
|   user Android | 1.271 | 1.045 | 1.432 | 1.455 | 1.392 | 1.725 | 1.579 | 1.465 | 2.041 |
|   eventCount iOS | 119.237 | 73.652 | 154.657 | 154.651 | 107.743 | 31.825 | 9.703 | 12.359 | 13.988 |
|   eventCount Android | 20.891 | 23.353 | 29.958 | 29.072 | 32.416 | 14.468 | 6.803 | 7.043 | 9.231 |
| Giải thích câu hỏi – user iOS | 5.001 | 3.395 | 5.729 | 5.298 | 5.255 | 6.313 | 6.360 | 6.310 | 5.040 |
|   user Android | 3.130 | 2.716 | 3.945 | 3.971 | 4.015 | 4.941 | 4.720 | 4.704 | 3.136 |
|   eventCount iOS | 69.927 | 40.181 | 66.430 | 62.167 | 61.078 | 63.180 | 60.697 | 65.361 | 51.217 |
|   eventCount Android | 43.419 | 28.335 | 40.733 | 37.077 | 41.939 | 45.100 | 42.492 | 44.099 | 31.671 |
| Tài liệu – user iOS | 4.039 | 2.689 | 5.293 | 4.890 | 4.531 | 5.809 | 5.563 | 4.844 | 1.968 |
|   user Android | 3.105 | 2.500 | 3.640 | 3.778 | 3.688 | 4.783 | 4.579 | 3.848 | 1.101 |
|   eventCount iOS | 21.374 | 17.104 | 25.163 | 26.761 | 20.916 | 26.838 | 28.585 | 29.311 | 11.600 |
|   eventCount Android | 12.740 | 10.768 | 15.044 | 14.689 | 14.624 | 19.131 | 19.716 | 15.589 | 4.253 |
| Beginner hub (HSK1 cho người mới) – user iOS | 0 | 0 | 0 | 0 | 1 | 10.102 | 11.751 | 11.267 | 9.299 |
|   user Android | 68 | 56 | 38 | 25 | 31 | 9.588 | 12.570 | 12.320 | 7.988 |
|   eventCount iOS | 0 | 0 | 0 | 0 | 10 | 25.137 | 28.361 | 26.194 | 18.638 |
|   eventCount Android | 97 | 67 | 48 | 28 | 48 | 26.328 | 33.600 | 31.254 | 16.286 |
| Hangen banner click – user (app) | 0 | 0 | 0 | 0 | 0 | 0 | 1.571 | 4.594 | 1.817 |

### 2.4 Event × tháng (GA4, app): user | eventCount

Các event dùng cho completion, phễu premium, survey và event riêng. Ô = `user / eventCount`.

| Event | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| `listen_kind_start_click` | 10.837 / 22.490 | 9.141 / 18.867 | 15.421 / 32.892 | 14.835 / 31.339 | 14.300 / 31.948 | 18.444 / 38.147 | 18.114 / 37.875 | 17.711 / 37.524 | 14.302 / 29.566 |
| `listen_kind_submit_click` | 5.903 / 21.510 | 4.623 / 15.969 | 7.892 / 25.226 | 7.794 / 23.256 | 7.434 / 23.564 | 8.978 / 26.126 | 8.876 / 26.212 | 8.683 / 24.042 | 6.994 / 17.825 |
| `read_kind_start_click` | 7.952 / 16.769 | 6.643 / 13.817 | 11.427 / 25.936 | 11.000 / 24.682 | 10.422 / 24.361 | 12.928 / 28.828 | 12.769 / 28.252 | 13.570 / 31.516 | 10.083 / 22.223 |
| `read_kind_submit_click` | 4.534 / 13.862 | 3.700 / 9.683 | 6.465 / 15.553 | 6.240 / 14.726 | 5.994 / 14.913 | 7.268 / 16.716 | 7.114 / 16.791 | 7.489 / 18.550 | 5.528 / 12.806 |
| `write_kind_start_click` | 397 / 1.967 | 333 / 1.455 | 515 / 3.038 | 481 / 2.959 | 463 / 3.088 | 436 / 2.611 | 435 / 2.602 | 463 / 3.113 | 459 / 2.482 |
| `write_kind_submit_click` | 261 / 1.755 | 222 / 1.149 | 341 / 2.152 | 331 / 2.149 | 315 / 2.279 | 304 / 1.837 | 278 / 1.854 | 292 / 2.063 | 305 / 1.842 |
| `write_kind_pra_AI_review_click` | 190 / 507 | 83 / 321 | 97 / 424 | 161 / 442 | 156 / 793 | 147 / 519 | 142 / 462 | 125 / 493 | 78 / 316 |
| `trial_exam_level_click` | 15.645 / 39.818 | 11.329 / 26.394 | 18.394 / 45.370 | 18.746 / 46.743 | 18.696 / 47.505 | 20.813 / 52.644 | 20.324 / 50.822 | 21.782 / 54.593 | 8.573 / 18.693 |
| `trial_exam_full_click` | 12.573 / 39.717 | 9.131 / 26.192 | 14.964 / 46.015 | 15.404 / 49.281 | 15.550 / 51.420 | 16.757 / 51.908 | 16.301 / 47.723 | 17.258 / 48.097 | 11.917 / 31.211 |
| `trial_exam_full_start_click` | 10 / 49 | 3 / 37 | 8 / 69 | 7 / 64 | 6 / 25 | 3.889 / 6.877 | 14.255 / 29.206 | 15.075 / 29.093 | 9.907 / 17.883 |
| `trial_exam_full_doing_scr_view` | 11.427 / 668.291 | 8.357 / 394.518 | 13.865 / 766.647 | 14.242 / 722.644 | 14.406 / 795.180 | 15.359 / 591.893 | 14.923 / 76.665 | 15.557 / 57.847 | 10.251 / 45.306 |
| `trial_exam_full_submit_click` | 6.473 / 13.142 | 4.542 / 8.867 | 7.616 / 14.409 | 8.194 / 16.145 | 8.435 / 17.328 | 8.909 / 16.619 | 8.548 / 15.984 | 8.514 / 15.178 | 5.602 / 9.335 |
| `trial_exam_full_result_scr_view` | 6.643 / 109.391 | 2.938 / 38.720 | 1.867 / 11.607 | 1.938 / 11.039 | 2.023 / 10.321 | 6.863 / 19.548 | 8.600 / 24.363 | 8.690 / 23.805 | 5.787 / 15.843 |
| `trial_exam_skill_doing_scr_view` | 99 / 6.203 | 72 / 4.926 | 114 / 4.747 | 81 / 10.861 | 93 / 6.841 | 1.529 / 63.879 | 2.056 / 6.739 | 2.194 / 6.034 | 1.875 / 10.091 |
| `trial_exam_skill_submit_click` | 51 / 156 | 42 / 111 | 72 / 153 | 43 / 149 | 54 / 167 | 948 / 1.900 | 1.238 / 2.402 | 1.298 / 2.448 | 1.124 / 2.169 |
| `trial_exam_adv_doing_scr_view` | – | – | – | – | – | 147 / 7.858 | 205 / 1.177 | 242 / 621 | 97 / 125 |
| `trial_exam_adv_submit_click` | – | – | – | – | – | 40 / 55 | 53 / 65 | 68 / 101 | 25 / 26 |
| `hskk_trial_exam_start_click` | 711 / 1.143 | 508 / 815 | 1.035 / 1.808 | 930 / 1.442 | 831 / 1.349 | 925 / 1.488 | 927 / 1.357 | 1.104 / 1.928 | 1.012 / 1.700 |
| `hskk_trial_exam_result_scr_view` | 166 / 417 | 95 / 770 | 92 / 233 | 174 / 1.400 | 183 / 781 | 202 / 2.377 | 189 / 682 | 359 / 1.392 | 351 / 2.884 |
| `hskk_trial_exam_quit_click` | 411 / 576 | 290 / 412 | 695 / 1.118 | 588 / 778 | 492 / 662 | 544 / 771 | 562 / 708 | 622 / 889 | 561 / 793 |
| `HSKK_speaking_test_src_view` | – | 21 / 32 | 53 / 110 | 149 / 222 | 160 / 255 | 174 / 280 | 155 / 226 | 127 / 175 | 107 / 151 |
| `HSKK_speaking_test_cmt_click` | – | 78 / 198 | 247 / 799 | 520 / 1.193 | 527 / 1.172 | 561 / 1.291 | 516 / 1.223 | 588 / 1.498 | 372 / 812 |
| `roadmap_get_started_click` | 7.571 / 11.749 | 5.675 / 8.669 | 9.503 / 14.452 | 8.961 / 13.687 | 8.639 / 13.418 | 11.219 / 16.355 | 10.881 / 15.470 | 7.027 / 10.553 | 3.341 / 4.254 |
| `roadmap_get_submit_click` | 2.651 / 3.078 | 1.999 / 2.321 | 3.348 / 3.863 | 3.304 / 3.844 | 3.216 / 3.758 | 4.282 / 4.957 | 3.951 / 4.539 | 2.670 / 3.082 | 1.255 / 1.471 |
| `home_tab_roadmap_click` | 10.640 / 22.179 | 6.825 / 14.247 | 11.403 / 22.882 | 10.907 / 21.707 | 10.545 / 21.704 | 13.437 / 26.301 | 13.236 / 25.889 | 6.941 / 13.322 | 7.760 / 17.478 |
| `home_tab_forecast_click` | – | – | – | – | – | – | – | 6.100 / 11.552 | 3.089 / 5.341 |
| `online_trial_exam_scr_view` | 15.232 / 129.625 | 10.891 / 119.235 | 17.750 / 237.986 | 17.918 / 185.698 | 16.644 / 87.336 | 20.243 / 54.633 | 19.041 / 46.559 | 18.822 / 44.029 | 15.962 / 44.416 |
| `online_trial_exam_start_click` | 3.385 / 6.531 | 2.195 / 3.268 | 3.657 / 5.436 | 3.912 / 7.268 | 3.587 / 5.863 | 4.059 / 6.335 | 3.806 / 5.677 | 4.031 / 6.031 | 4.042 / 5.822 |
| `online_trial_exam_finish_click` | 1.338 / 1.633 | 758 / 891 | 1.254 / 1.443 | 1.597 / 1.928 | 1.486 / 1.767 | 1.669 / 1.916 | 1.587 / 1.789 | 1.600 / 1.797 | 1.405 / 1.489 |
| `online_trial_exam_result` | 1.320 / 1.587 | 2.780 / 4.906 | 7.983 / 15.195 | 8.773 / 17.613 | 9.011 / 18.712 | 4.733 / 7.937 | 1.808 / 2.229 | 1.777 / 2.111 | 1.511 / 1.668 |
| `click_special_arena` | – | – | – | 1.299 / 15.151 | 3.010 / 38.248 | 639 / 3.460 | 89 / 1.272 | 35 / 265 | 32 / 179 |
| `theory_vocab_scr_view` | 6.611 / 46.978 | 5.038 / 37.635 | 7.646 / 56.714 | 7.176 / 53.649 | 6.798 / 48.499 | 8.300 / 54.852 | 7.908 / 51.215 | 7.182 / 46.716 | 23.756 / 523.676 |
| `theory_vocab_test_doing_scr_view` | 2.593 / 13.707 | 1.984 / 11.412 | 3.171 / 17.957 | 2.920 / 16.963 | 2.807 / 15.676 | 3.275 / 15.632 | 3.156 / 14.669 | 2.832 / 14.518 | 8.299 / 32.583 |
| `theory_vocab_test_result_scr_view` | 1.391 / 9.037 | 1.041 / 7.074 | 1.673 / 11.049 | 1.589 / 10.499 | 1.476 / 9.828 | 1.647 / 10.015 | 1.518 / 10.069 | 1.378 / 8.331 | 2.711 / 19.088 |
| `theory_character_test_doing_scr_view` | 2.340 / 13.225 | 1.788 / 10.287 | 2.988 / 16.623 | 2.926 / 14.986 | 2.863 / 16.660 | 3.707 / 19.202 | 3.217 / 12.652 | 2.623 / 9.907 | 2.157 / 8.767 |
| `theory_character_test_result_scr_view` | 748 / 2.714 | 577 / 2.000 | 906 / 3.212 | 894 / 2.903 | 938 / 3.391 | 1.167 / 3.227 | 960 / 2.015 | 833 / 1.729 | 609 / 1.171 |
| `theory_gram_unit_scr_view` | 2.388 / 139.030 | 1.720 / 96.101 | 2.716 / 183.210 | 2.600 / 182.276 | 2.457 / 138.946 | 2.851 / 39.773 | 2.661 / 8.690 | 2.497 / 10.983 | 5.005 / 11.458 |
| `theory_gram_unit_click` | – | – | – | – | – | 1.905 / 4.851 | 2.554 / 6.434 | 2.431 / 6.637 | 4.956 / 11.160 |
| `forecast_popup_scr_view` | – | – | – | – | – | – | – | 32.633 / 56.349 | 23.135 / 40.651 |
| `forecast_popup_click` | – | – | – | – | – | – | – | 15.322 / 18.235 | 9.815 / 11.483 |
| `forecast_list_scr_view` | – | – | – | – | – | – | – | 20.441 / 57.925 | 11.919 / 31.127 |
| `forecast_item_click` | – | – | – | – | – | – | – | 7.619 / 13.030 | 4.630 / 6.909 |
| `forecast_paywall_scr_view` | – | – | – | – | – | – | – | 7.557 / 27.167 | 4.595 / 16.148 |
| `forecast_package_click` | – | – | – | – | – | – | – | 906 / 1.402 | 414 / 600 |
| `trial_exam_hsk3_src_view` | 3 / 13 | 3.463 / 4.971 | 7.027 / 10.068 | 7.380 / 10.225 | 7.139 / 10.005 | 8.585 / 12.036 | 8.432 / 12.194 | 9.108 / 13.362 | 3.334 / 4.581 |
| `trial_exam_hsk3_premium_click` | 2 / 2 | 87 / 139 | 545 / 661 | 739 / 939 | 663 / 791 | 778 / 951 | 924 / 1.153 | 1.077 / 1.348 | 376 / 439 |
| `migii_hangen_entry_banner_scr_view` | – | – | – | – | – | – | 16.999 / 82.141 | 46.520 / 291.450 | 27.767 / 115.281 |
| `migii_hangen_entry_banner_click` | – | – | – | – | – | – | 1.571 / 2.350 | 4.594 / 6.605 | 1.817 / 2.553 |
| `home_popup_premium_scr_view` | 17.322 / 45.439 | 15.561 / 39.079 | 23.603 / 57.723 | 26.007 / 63.609 | 25.243 / 63.211 | 31.980 / 80.793 | 29.604 / 71.375 | 29.131 / 63.473 | 27.143 / 58.807 |
| `home_popup_premium_click` | 1.322 / 1.589 | 1.715 / 2.182 | 1.904 / 2.238 | 2.121 / 2.632 | 2.232 / 2.703 | 2.910 / 3.563 | 2.191 / 2.677 | 1.973 / 2.367 | 2.018 / 2.390 |
| `dialog_popup_auto_sale_scr_view` | 7.813 / 15.754 | 6.221 / 11.586 | 12.339 / 25.033 | 10.420 / 19.992 | 9.746 / 16.735 | 12.585 / 21.188 | 13.353 / 23.471 | 17.267 / 50.476 | 14.685 / 44.176 |
| `dialog_popup_auto_sale_click` | 1.895 / 2.137 | 1.522 / 1.734 | 2.965 / 3.310 | 2.477 / 2.682 | 2.228 / 2.452 | 2.057 / 2.243 | 2.195 / 2.361 | 1.661 / 1.775 | 1.442 / 1.510 |
| `unlock_scr_view` | 1.703 / 2.036 | 1.238 / 1.469 | 2.203 / 2.518 | 2.036 / 2.356 | 1.940 / 2.227 | 2.532 / 2.885 | 2.405 / 2.775 | 1.936 / 2.261 | 881 / 1.080 |
| `unlock_upgrade_click` | 800 / 888 | 666 / 728 | 1.057 / 1.147 | 1.039 / 1.125 | 893 / 979 | 1.180 / 1.272 | 1.121 / 1.210 | 901 / 989 | 385 / 448 |
| `result_upgrade_button_click` | – | – | – | – | – | – | 268 / 353 | 2.197 / 2.888 | 2.006 / 2.643 |
| `paywall_premium_scr_view` | – | – | – | – | – | – | 534 / 655 | 4.135 / 5.344 | 3.844 / 4.866 |
| `premium_scr_view` | 12.676 / 25.095 | 7.079 / 15.946 | 10.640 / 21.507 | 10.135 / 20.409 | 9.784 / 19.392 | 11.763 / 23.021 | 13.078 / 25.531 | 24.651 / 51.709 | 20.353 / 45.975 |
| `premium_mia_scr_view` | – | – | – | – | – | – | 1.900 / 3.348 | 7.686 / 14.581 | 7.042 / 13.594 |
| `premium_payment_scr_view` | 4.299 / 135.310 | 3.143 / 134.529 | 4.750 / 155.707 | 4.638 / 152.980 | 4.231 / 122.988 | 5.645 / 131.814 | 5.604 / 18.210 | 5.899 / 17.947 | 4.301 / 13.357 |
| `premium_payment_click` | 1.124 / 2.923 | 767 / 2.017 | 1.014 / 2.677 | 896 / 2.482 | 814 / 2.154 | 1.028 / 2.719 | 986 / 2.382 | 1.103 / 2.318 | 1.018 / 2.078 |
| `purchase_initiated` | 821 / 3.818 | 516 / 2.603 | 740 / 3.472 | 660 / 3.122 | 608 / 2.726 | 756 / 3.347 | 701 / 2.913 | 891 / 3.155 | 833 / 3.158 |
| `in_app_purchase` | 62 / 68 | 54 / 62 | 71 / 74 | 75 / 76 | 44 / 47 | 78 / 78 | 63 / 64 | 88 / 89 | 71 / 74 |
| `subscription_renewed` | 537 / 7.743 | 464 / 6.504 | 518 / 6.059 | 542 / 6.197 | 486 / 6.337 | 500 / 7.975 | 507 / 7.634 | 560 / 10.073 | 611 / 10.071 |
| `subscription_cancelled` | 111 / 212 | 56 / 121 | 65 / 107 | 79 / 201 | 73 / 165 | 76 / 158 | 57 / 100 | 89 / 151 | 77 / 110 |
| `survey_after_purchase_exam` | 318 / 378 | 249 / 308 | 271 / 330 | 224 / 291 | 201 / 276 | 230 / 301 | 225 / 299 | 254 / 342 | 241 / 353 |
| `survey_after_purchase_practice` | 253 / 315 | 185 / 225 | 207 / 265 | 200 / 248 | 162 / 244 | 185 / 238 | 171 / 230 | 202 / 274 | 197 / 287 |
| `survey_after_purchase_ai` | 97 / 106 | 93 / 97 | 90 / 98 | 82 / 88 | 52 / 60 | 70 / 82 | 66 / 75 | 67 / 88 | 57 / 61 |
| `survey_after_purchase_roadmap` | 85 / 96 | 86 / 93 | 76 / 87 | 72 / 82 | 61 / 68 | 67 / 76 | 69 / 76 | 72 / 92 | 53 / 67 |
| `survey_after_purchase_theory` | 75 / 93 | 69 / 75 | 67 / 74 | 57 / 64 | 39 / 47 | 56 / 65 | 61 / 68 | 61 / 77 | 54 / 67 |
| `survey_after_purchase_removeads` | 84 / 92 | 61 / 66 | 51 / 57 | 63 / 69 | 38 / 41 | 57 / 60 | 47 / 50 | 43 / 60 | 54 / 72 |
| `survey_after_purchase_ebook` | 72 / 84 | 50 / 55 | 42 / 50 | 51 / 64 | 38 / 45 | 43 / 50 | 44 / 49 | 39 / 45 | 48 / 52 |
| `survey_after_purchase_offline` | 54 / 67 | 42 / 46 | 37 / 40 | 43 / 46 | 25 / 26 | 42 / 48 | 37 / 38 | 28 / 32 | 35 / 41 |
| `survey_after_purchase_pdf` | 38 / 43 | 29 / 33 | 17 / 18 | 25 / 29 | 15 / 15 | 21 / 24 | 38 / 42 | 18 / 22 | 30 / 35 |
| `survey_after_purchase_other` | 21 / 21 | 11 / 13 | 21 / 25 | 19 / 22 | 12 / 12 | 10 / 12 | 18 / 19 | 14 / 18 | 20 / 22 |
| `midautumn_popup_view` | – | – | – | – | – | – | – | – | 7.042 / 13.304 |
| `midautumn_upgrade_tap` | – | – | – | – | – | – | – | – | 1.413 / 2.025 |
| `midautumn_spin` | – | – | – | – | – | – | – | – | 65 / 72 |
| `first_open` | 20.546 / 20.456 | 17.885 / 17.813 | 29.840 / 30.153 | 28.301 / 28.571 | 26.384 / 26.320 | 34.428 / 34.361 | 33.185 / 33.306 | 37.386 / 37.266 | 32.132 / 32.020 |
| `choose_level_continue_click` | 23.668 / 35.154 | 17.976 / 26.658 | 30.101 / 44.306 | 28.591 / 42.018 | 26.904 / 38.683 | 33.990 / 48.660 | 32.708 / 46.956 | 35.656 / 49.261 | 29.394 / 37.958 |
| `choose_level_beginner_click` | 12.055 / 15.001 | 10.195 / 12.698 | 17.834 / 22.407 | 16.436 / 20.585 | 15.529 / 19.186 | 21.159 / 26.888 | 19.828 / 25.169 | 20.503 / 25.670 | 16.671 / 19.732 |
| `beginner_start_conquering_HSK1_click` | – | – | – | – | 1 / 1 | 13.917 / 15.881 | 16.231 / 18.295 | 15.529 / 17.143 | 12.681 / 13.520 |

### 2.5 Nguồn paywall theo `source` (GA4, user)

T1–T7 toàn bộ là `(not set)`. Bảng dưới là T8–T9.

| Source (`premium_scr_view`) | T8 | T9 |
|---|---|---|
| `tab (tab Premium)` | 1.445 | 10.530 |
| `exam_online_result_paywall` | 792 | 5.303 |
| `paywall` | 339 | 2.752 |
| `practice_result` | 377 | 1.872 |
| `home_popup_sale_ads_in_house` | 25 | 1.784 |
| `home_widget_premium` | 364 | 1.546 |
| `midautumn_event` | – | 1.445 |
| `home_popup_sale_new_user` | 163 | 1.395 |
| `ads_banner_mia` | 38 | 704 |
| `setting_payment_gate` | 75 | 591 |
| `ads_banner_premium` | 38 | 503 |
| `question_ai_explain` | – | 25 |
| `(not set)` | 22.230 | 1.169 |

| Source (unlock) | T8 `unlock_scr_view` | T8 `unlock_upgrade_click` | T9 `unlock_scr_view` | T9 `unlock_upgrade_click` |
|---|---|---|---|---|
| `document (Tài liệu)` | 113 | 50 | 452 | 176 |
| `HSKK_practice_ans` | 38 | 13 | 339 | 75 |
| `mock-test (Thi thử)` | 25 | 25 | 239 | 113 |
| `HSKK_trial_exam` | 13 | – | 88 | 50 |
| `practice-listening` | 13 | – | 38 | 13 |
| `practice-writing` | – | – | 13 | – |
| `(not set)` | 1.985 | 842 | – | – |

`premium_payment_scr_view` theo source: 100% `(not set)` cả 9 tháng (user: 4.323 · 3.192 · 4.700 · 4.725 · 4.335 · 5.391 · 5.165 · 5.542 · 4.034).

### 2.6 Doanh thu tháng (triệu VND)

|  | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | Tổng |
|---|---|---|---|---|---|---|---|---|---|---|
| Doanh thu | 165,2 | 218,7 | 245,5 | 224,2 | 194,5 | 230,1 | 241,9 | 271,6 | 273,0 | 2064,7 |

Nguồn: T1–T3 `2026-Q1-HSK-marketing`; T4–T9 báo cáo marketing tháng tương ứng. Mục tiêu chiến lược: 700M/tháng.

### 2.7 Đơn hàng theo SKU × tháng (purchase-history, dedupe `order_id`)

| SKU | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | Tổng |
|---|---|---|---|---|---|---|---|---|---|---|
| `preforevermonths` | 133 | 170 | 191 | 194 | 151 | 208 | 209 | 241 | 214 | 1.711 |
| `migii_hsk_mia_lifetime` | 56 | 81 | 78 | 66 | 69 | 74 | 81 | 85 | 97 | 687 |
| `migii_hsk_mia_custom` | 64 | 54 | 54 | 65 | 68 | 68 | 55 | 58 | 100 | 586 |
| `pre3months` | 20 | 31 | 49 | 45 | 34 | 42 | 30 | 42 | 61 | 354 |
| `migii_hsk_mia_3months` | 25 | 30 | 28 | 27 | 23 | 17 | 25 | 30 | 53 | 258 |
| `pre12months` | 27 | 15 | 14 | 13 | 18 | 27 | 24 | 22 | 18 | 178 |
| `migii_hsk_mia_12months` | 15 | 23 | 19 | 10 | 6 | 10 | 11 | 22 | 14 | 130 |
| `prediction_hsk_hskk` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 21 | 121 |
| `migii_hsk_mia_token` | 10 | 14 | 7 | 4 | 6 | 6 | 6 | 11 | 4 | 68 |
| `pre7days` | 6 | 0 | 6 | 5 | 3 | 7 | 5 | 6 | 1 | 39 |
| `pre15days` | 25 | 2 | 1 | 1 | 0 | 0 | 0 | 4 | 4 | 37 |
| `pre1months` | 0 | 0 | 1 | 1 | 0 | 2 | 9 | 7 | 2 | 22 |
| `prediction_hsk` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 2 | 21 |
| `migii_hsk_mia_token_writing` | 5 | 1 | 0 | 1 | 1 | 2 | 1 | 6 | 4 | 21 |
| `migii_hsk_mia_token_chatbot` | 2 | 0 | 2 | 0 | 1 | 0 | 0 | 1 | 1 | 7 |
| `pre5days` | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 5 |
| `migii_hskk_ai_25times_10` | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 4 |
| `migii_hskk_ai_50times_10` | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `pre6months` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 2 |
| `manual_grant_ai_quota_10` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |

|  | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | Tổng |
|---|---|---|---|---|---|---|---|---|---|---|
| **Tổng đơn (bỏ `mia_custom`, `manual_grant`)** | 327 | 370 | 397 | 368 | 312 | 395 | 401 | 599 | 498 | 3.667 |

### 2.8 Kết quả BigQuery (T8–T9)

**Đối chiếu user thô / chủ động:**

| Kỳ | Nền tảng | BQ user thô | BQ user chủ động | % thụ động | GA4 MAU chủ động |
|---|---|---|---|---|---|
| T8 (07–31/8) | Android | 62.820 | 29.598 | 52,9% | 32.204 (cả tháng) |
| T8 (07–31/8) | iOS | 38.362 | 38.249 | 0,3% | 38.570 (cả tháng) |
| T9 | Android | 63.707 | 29.751 | 53,3% | 27.933 |
| T9 | iOS | 44.275 | 44.101 | 0,4% | 39.007 |
| T9 | App | 107.982 | 73.852 | 31,6% | 66.940 |

**Retention theo tính năng** (d0 07/08–23/09):

| Tính năng | User | D1 % | W1 % |
|---|---|---|---|
| Toàn app | 126.988 | 19,0 | 36,1 |
| Ngữ pháp | 6.422 | 34,1 | 56,9 |
| Đấu trường / Thi online | 7.964 | 32,9 | 56,3 |
| HSKK (Nói) | 5.146 | 33,5 | 56,0 |
| Lộ trình | 7.970 | 33,4 | 55,3 |
| Viết | 6.734 | 31,8 | 55,3 |
| Giải thích câu hỏi | 15.280 | 30,4 | 52,3 |
| Từ vựng | 18.006 | 29,5 | 50,8 |
| Đề HSK 3.0 | 11.095 | 29,2 | 50,7 |
| Hán tự | 10.384 | 29,1 | 50,1 |
| Tài liệu | 9.937 | 27,8 | 48,7 |
| Thi thử | 28.821 | 27,4 | 48,1 |
| Đọc | 27.461 | 26,3 | 46,9 |
| Đề dự đoán | 31.531 | 24,8 | 44,9 |
| Nghe | 37.687 | 24,9 | 44,4 |
| Beginner hub | 33.773 | 23,9 | 42,6 |

**Lift người mua** (665 người mua proxy, 138.028 user không mua, 07/08–30/09):

| Tính năng | % người mua đã dùng | % không mua đã dùng | Lift |
|---|---|---|---|
| Lộ trình | 20,5 | 6,0 | 3,41 |
| HSKK (Nói) | 13,5 | 4,1 | 3,29 |
| Đề HSK 3.0 | 24,7 | 7,9 | 3,12 |
| Viết | 13,4 | 5,1 | 2,62 |
| Ngữ pháp | 13,5 | 5,5 | 2,47 |
| Tài liệu | 17,3 | 7,1 | 2,45 |
| Đấu trường / Thi online | 10,5 | 5,6 | 1,87 |
| Đề dự đoán | 39,5 | 22,7 | 1,74 |
| Giải thích câu hỏi | 19,7 | 11,9 | 1,66 |
| Thi thử | 34,3 | 21,9 | 1,57 |
| Từ vựng | 24,8 | 15,8 | 1,57 |
| Hán tự | 12,6 | 8,2 | 1,54 |
| Đọc | 27,7 | 21,4 | 1,29 |
| Nghe | 37,0 | 29,9 | 1,24 |
| Beginner hub | 24,5 | 26,3 | 0,93 |

**User mới: dùng ở D0 → D1/D7** (`first_open` 07/08–22/09, có Home ngày 0):

| Dùng ở ngày 0 | User | D1 % (dùng) | D7 % (dùng) | D1 % (không dùng) | D7 % (không dùng) |
|---|---|---|---|---|---|
| Toàn bộ user mới (có Home ngày 0) | 44.386 | 20,3 | 4,7 | – | – |
| Thi thử: nộp đề full | 4.475 | 30,8 | 6,9 | 19,1 | 4,5 |
| Đề kỹ năng | 1.148 | 30,1 | 6,8 | 20,0 | 4,7 |
| Ngữ pháp (bài) | 1.949 | 28,4 | 6,7 | 19,9 | 4,6 |
| Lộ trình: làm bài | 1.969 | 28,1 | 5,8 | 19,9 | 4,7 |
| HSKK | 1.817 | 27,0 | 7,7 | 20,0 | 4,6 |
| Từ vựng (bài) | 6.787 | 26,4 | 5,7 | 19,2 | 4,6 |
| Nghe: nộp bài | 5.998 | 25,8 | 6,4 | 19,4 | 4,5 |
| Đọc: nộp bài | 4.775 | 25,1 | 5,8 | 19,7 | 4,6 |
| Hán tự (bài) | 4.983 | 24,8 | 5,7 | 19,7 | 4,6 |
| Lộ trình: xem | 8.635 | 24,0 | 5,6 | 19,4 | 4,5 |
| Đấu trường / Thi online | 12.263 | 23,4 | 5,5 | 19,1 | 4,4 |
| Viết | 2.130 | 23,8 | 6,1 | 20,1 | 4,7 |
| Premium (xem màn) | 18.002 | 22,7 | 5,5 | 18,6 | 4,2 |
| Thi thử: xem tab | 18.962 | 22,3 | 5,2 | 18,8 | 4,4 |
| Tài liệu | 3.842 | 22,2 | 5,0 | 20,1 | 4,7 |
| Đề dự đoán | 17.171 | 20,3 | 4,7 | 20,3 | 4,7 |
| Nghe: xem | 16.844 | 20,4 | 4,7 | 20,2 | 4,8 |
| Beginner hub | 18.739 | 18,9 | 4,1 | 21,3 | 5,2 |

**Phân khúc T9: số user dùng tính năng theo phân khúc** (mẫu số ở dòng cuối):

| Tính năng | Free | Premium | Beginner | HSK1 | HSK2 | HSK3 | HSK4 | HSK5+ |
|---|---|---|---|---|---|---|---|---|
| Nghe | 26,8 | 33,4 | 28,2 | 38,9 | 35,5 | 33,3 | 34,3 | 30,8 |
| Từ vựng | 21,8 | 27,4 | 29,0 | 32,1 | 23,3 | 23,1 | 23,1 | 27,7 |
| Thi thử | 19,1 | 24,5 | 14,5 | 26,2 | 31,3 | 31,7 | 29,2 | 25,3 |
| Đọc | 19,0 | 24,8 | 13,9 | 26,3 | 28,3 | 30,6 | 28,8 | 28,9 |
| Đề dự đoán | 17,4 | 22,2 | 18,8 | 21,8 | 23,3 | 26,0 | 32,2 | 29,6 |
| Beginner hub | 23,7 | 16,8 | 71,4 | 33,3 | 6,8 | 6,1 | 5,6 | 4,9 |
| Giải thích câu hỏi | 10,9 | 20,0 | 9,3 | 15,2 | 14,8 | 15,3 | 17,8 | 19,6 |
| Hán tự | 7,9 | 10,0 | 7,4 | 16,1 | 11,5 | 0,9 | 0,3 | 0,4 |
| Ngữ pháp | 7,0 | 16,2 | 4,7 | 10,7 | 10,0 | 9,3 | 9,9 | 11,5 |
| Lộ trình | 4,7 | 18,6 | 2,4 | 6,7 | 7,3 | 8,8 | 8,6 | 10,6 |
| Đề HSK 3.0 | 4,7 | 11,1 | 3,6 | 6,0 | 9,0 | 9,2 | 7,8 | 7,8 |
| HSKK (Nói) | 4,5 | 13,5 | 0,9 | 1,4 | 2,4 | 21,8 | 22,6 | 17,9 |
| Viết | 4,5 | 15,2 | 0,1 | 0,7 | 12,0 | 20,6 | 20,5 | 17,8 |
| Đấu trường / Thi online | 5,6 | 10,7 | 1,2 | 7,7 | 10,6 | 11,3 | 10,3 | 9,6 |
| Tài liệu | 4,0 | 10,3 | 2,0 | 6,1 | 5,8 | 6,5 | 6,2 | 7,6 |
| N (mẫu số, user) | 72.354 | 1.498 | 9.598 | 28.270 | 4.553 | 5.614 | 4.421 | 3.522 |

Ghi chú: bảng phân khúc ghi % user của phân khúc. ~24% user app T9 không có level (chưa tới Home), không có trong các cột level.

---

## 3. Cách tính

### 3.1 Phạm vi và lọc user thụ động
- **Chỉ tính app** (cộng 2 stream `Migii HSK` + `Migii HSK Android`). Stream web có số riêng ở mục 2.1 để tham khảo, không cộng vào.
- **GA4 – MAU/DAU chủ động** = `activeUsers` với `dimension_filter = eventName*=(user_engagement|screen_view)`, theo `month` (hoặc `date`) × `streamName`, rồi cộng 2 stream app.
- **BigQuery – user chủ động** = user/ngày có ≥1 event **ngoài** danh sách thụ động: `notification_*`, `app_remove`, `app_update`, `os_update`, `app_clear_data`, `app_exception`, `firebase_campaign`, `session_start`, `first_open`. Phần phân khúc lọc thêm `platform IN ('ANDROID','IOS')`.
- Toán tử `*=` của GA4 API là regex **full-match** (phải viết `listen_.*`, không viết `listen_`).
- **Không trộn mẫu số GA4 và BQ** trong cùng một chỉ số (BQ T9 cao hơn GA4 ~10%).

### 3.2 Công thức

| Chỉ số | Công thức | Nguồn |
|---|---|---|
| MAU chủ động | iOS + Android `activeUsers` (filter user_engagement/screen_view) | GA4 |
| DAU trung bình tháng | Trung bình theo ngày của DAU app (cùng filter) | GA4 |
| DAU/MAU | DAU trung bình tháng / MAU chủ động. **Không dùng** metric `dauPerMau` của GA4 (ra số vô nghĩa ~0,6) | GA4 |
| Phút engagement/MAU | `userEngagementDuration` (giây, iOS + Android) / 60 / MAU | GA4 |
| Session/MAU | `sessions` (iOS + Android) / MAU | GA4 |
| Reach tính năng | User có ≥1 event khớp regex tính năng (iOS + Android) / MAU chủ động. Regex ở mục 3.3 | GA4 |
| Độ sâu | `eventCount` / user của tính năng (iOS + Android) | GA4 |
| Practice adoption | Reach của regex `listen_.*|read_.*|write_.*|hskk_.*|HSKK_.*` | GA4 |
| Completion | User có event "done" / user có event "start", cùng tháng (đếm user, không đếm event). Cặp event ở mục 3.4 | GA4 |
| Tỷ lệ unlock → upgrade | User `unlock_upgrade_click` / user `unlock_scr_view`, cùng tháng (cùng `source` nếu có) | GA4 |
| Tần suất tính năng | Tổng DAU theo ngày của event / user tháng của event = số ngày dùng trung bình/user | GA4 |
| W1 retention | d0 = ngày đầu user dùng tính năng (07/08–23/09). W1 = active ≥1 ngày trong d0+1…d0+7. D1 = active đúng d0+1 | BQ |
| Lift người mua | (% người mua đã dùng tính năng **trước** lần mua đầu) / (% user không mua đã dùng). Người mua (proxy) = MIN timestamp của `in_app_purchase` ∪ `purchase_completed` ∪ `survey_after_purchase_*` ∪ `midautumn_spin` | BQ |
| User mới D0 → D1/D7 | `first_open` 07/08–22/09, có `home_scr_view` ngày 0. D1/D7 = có `session_start`/`user_engagement` đúng ngày d0+1 / d0+7 | BQ |
| Phân khúc T9 | Level = giá trị `level` xuất hiện nhiều nhất trên `home_scr_view` của user trong T9. Premium = `is_premium='true'` hoặc có event mua (proxy) | BQ |
| Đơn hàng | Unpivot `goi_mua_i / order_id_i / thoi_gian_tao_i` (`%d/%m/%Y %H:%M`), dedupe `order_id`, lọc 01/01–30/09/2026, bỏ `manual_grant_ai_quota_10`. **`migii_hsk_mia_custom` là quà/cấp tay lượt AI, không tính là đơn** | xlsx |

### 3.3 Mapping tính năng → regex `eventName`
| Tính năng | Regex (GA4 full-match) |
|---|---|
| Practice adoption | `listen_.*\|read_.*\|write_.*\|hskk_.*\|HSKK_.*` |
| Nghe | `listen_.*\|listening_.*` |
| Thi thử | `trial_exam_(level_click\|full_.*\|skill_.*\|adv_.*)` |
| Đọc | `read_.*\|reading_.*` |
| Từ vựng | `theory_vocab_(unit_scr_view\|unit_click\|kind_click\|test_.*\|flc_.*\|flip_card_.*\|shooter_.*\|word_click\|detail_scr_view\|practice_btn_click\|all_words_scr_view\|search_click\|status_click\|filter_click)\|home_saved_vocabulary_click` |
| Beginner hub | `beginner_.*` |
| Đề dự đoán | `forecast_(list_scr_view\|item_click\|detail_scr_view\|start_click\|result_scr_view\|view_answer_click\|paywall_scr_view\|package_click\|payment_.*\|ai_.*)` |
| Giải thích câu hỏi | `explain_question_.*` |
| Hán tự | `theory_character_(unit_.*\|kind_click\|flc_.*\|test_.*\|writing_click\|choose_word_click\|type_word_click\|search_click)\|theory_hanzi_.*` |
| Lộ trình | `roadmap_(get_started_click\|doing_scr_view\|day_scr_view\|practice_.*\|assessment_.*\|exam_.*\|result_.*\|get_submit_click\|accomplishment_.*)` |
| Tài liệu | `document_scr_view\|home_document_click` |
| Đề HSK 3.0 | `trial_exam_hsk3_.*` |
| Đấu trường / Thi online | `online_trial_exam_(start_click\|doing_scr_view\|finish_click\|result)\|online_exem_scr_view\|click_special_arena` |
| Ngữ pháp | `theory_gram_(unit_.*\|search_click)\|theory_grammar_.*\|home_saved_grammar_click` |
| Viết | `write_.*\|writing_.*` |
| HSKK (Nói) | `hskk_.*\|HSKK_.*` |

Loại khỏi reach: `trial_exam_scr_view` (landing tab Thi thử), `roadmap_scr_view` / `roadmap_start_scr_view` (landing tab Lộ trình), `forecast_popup_*` (popup tự hiện), `theory_*_scr_view` (từ v2.3.45 bắn khi mở tab Lý thuyết).

### 3.4 Cặp event completion
| Chỉ số | Event start → event done |
|---|---|
| Nghe | `listen_kind_start_click → listen_kind_submit_click` |
| Đọc | `read_kind_start_click → read_kind_submit_click` |
| Viết | `write_kind_start_click → write_kind_submit_click` |
| Đề full | `trial_exam_full_doing_scr_view → trial_exam_full_submit_click` |
| Đề kỹ năng | `trial_exam_skill_doing_scr_view → trial_exam_skill_submit_click` |
| Đề nâng cao | `trial_exam_adv_doing_scr_view → trial_exam_adv_submit_click` |
| HSKK thi thử | `hskk_trial_exam_start_click → hskk_trial_exam_result_scr_view` |
| Lộ trình | `roadmap_get_started_click → roadmap_get_submit_click` |
| Thi online | `online_trial_exam_start_click → online_trial_exam_finish_click` |
| Từ vựng test | `theory_vocab_test_doing_scr_view → theory_vocab_test_result_scr_view` |
| Hán tự test | `theory_character_test_doing_scr_view → theory_character_test_result_scr_view` |
| Viết → AI chấm | `write_kind_submit_click → write_kind_pra_AI_review_click` |

### 3.5 Nhóm SKU

| Nhóm | SKU |
|---|---|
| Premium thường | `pre3months`, `pre6months`, `pre12months`, `preforevermonths` |
| Premium kèm MIA | `migii_hsk_mia_3months`, `migii_hsk_mia_12months`, `migii_hsk_mia_lifetime` |
| MIA/AI add-on (bán) | `migii_hsk_mia_token*`, `migii_hskk_ai_*` |
| Đề dự đoán | `prediction_hsk`, `prediction_hsk_hskk` |
| Premium ngắn/tặng | `pre5days`, `pre7days`, `pre15days`, `pre1months` |
| **Không tính là đơn** | `migii_hsk_mia_custom` (quà/cấp tay lượt AI, đã xác minh trong code `migii_hsk_api_v2`), `manual_grant_ai_quota_10` |

### 3.6 Lỗi tracking cần biết khi tính lại
- `trial_exam_full_doing_scr_view` và `theory_gram_unit_scr_view` từng log trong `build()` (40–80 event/user). Commit `9c5d4d65` (KB-3199) sửa; hết lỗi từ **v2.3.30** (Ngữ pháp) và **v2.3.34** (Thi thử). Không so độ sâu qua mốc này.
- `trial_exam_full_result_scr_view`: ~15 event/user ở v2.3.20–2.3.23; chỉ 20–60% người nộp đề có event ở v2.3.24–2.3.30. Đo completion đề full bằng doing → submit.
- `theory_vocab_test_result_scr_view` mất từ v2.3.47; `theory_vocab_shooter_scr_view` spam mỗi frame.
- `source` trên màn premium/unlock chỉ có từ cuối T8; `premium_payment_scr_view` vẫn 100% `(not set)` đến hết T9.
- `is_premium` chỉ có trên ~9% event. `purchase_success_click` chết từ v2.3.45; `purchase_completed` = 0 trên iOS.

---

## 4. Kiểm tra chéo đã làm
- MAU chủ động BQ T9 (73.852) so với GA4 (66.940): BQ cao hơn 10,3%, do user thụ động Android (~53%) được lọc khác nhau giữa hai nguồn.
- Truy vấn mẫu "User mới D0 → D1/D7" chạy lại và khớp (4.475 user, D1 30,8% / 19,1%).
- Đơn hàng: tổng 3.667 đơn (không tính quà) cao hơn số đơn IAP + chuyển khoản trong báo cáo marketing (T9: 498 so với 421), vì purchase-history gồm mọi kênh. Dùng để so cơ cấu, không đối soát doanh thu.
- Truy vấn SQL đầy đủ: phụ lục dashboard `reports/analysis/2026-10-06-hsk-feature-effectiveness-t1-t9.html`, mục "Truy vấn mẫu".

## Related
- [[2026-10-06-hsk-feature-effectiveness-t1-t9]] · [[sop-feature-effectiveness-ytd]] · [[hsk-bq-purchase-tracking-gotchas]] · [[2026-10-06-hsk-upsell-renewal]]
