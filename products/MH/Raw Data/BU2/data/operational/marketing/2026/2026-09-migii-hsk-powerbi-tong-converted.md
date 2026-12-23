# Migii HSK — Số liệu Power BI tháng 9/2026 (đã điền bù user)

**Nguồn:** Power BI BusMetrics, project "Migii HSK", kéo qua `powerbi_api.py` ngày 02/10/2026 (theo ngày × quốc gia × nền tảng)
**Kỳ:** 01–30/09/2026 · đối chiếu 01–31/08/2026 và 01–30/09/2025
**Dùng cho:** [[2026-09-marketing-migii-hsk]] (báo cáo tháng)

## Xử lý dữ liệu thiếu

Power BI không có số user (Total User / New User / Returning User) cho:
- **Android 24–30/09/2026** (7 ngày) → lấy bằng số của **23/09** (ngày cuối có số), điền theo từng quốc gia
- **iOS 30/09/2026** (1 ngày) → lấy bằng số của **29/09**, điền theo từng quốc gia

User Organic tính lại = User Tổng (đã điền) − User Ads. User Ads, doanh thu, số đơn, ME không thiếu nên giữ nguyên. T8/2026 và T9/2025 không có ngày nào thiếu user.

| | Gốc Power BI | Đã điền | Phần điền thêm |
|---|---|---|---|
| User Tổng | 33.061 | **37.496** | +4.435 |
| — Android | 14.248 | 18.098 | +3.850 |
| — iOS | 18.813 | 19.398 | +585 |
| New User Tổng | 25.494 | **28.754** | +3.260 |
| Returning User | 7.567 | **8.742** | +1.175 |
| User Organic | 16.785 | **21.220** | +4.435 |
| %CR Tổng | 1,273% (sai, bị thổi lên) | **1,123%** | |
| %CR NU | 1,651% (sai) | **1,464%** | |

## Tổng tháng (số đã điền)

| Chỉ số | T9/2026 | T8/2026 | T9/2025 |
|---|---|---|---|
| Re (Total rev) | 272.999.303 | 272.207.222 | 327.803.998 |
| — IAP | 45.098.149 | 43.585.095 | 55.662.169 |
| — Admob | 8.030.929 | 3.150.857 | 7.171.572 |
| — Purchase Mobile | 154.259.665 | 175.060.420 | 243.067.776 |
| — Purchase Web | 65.610.560 | 50.410.850 | 21.902.480 |
| Số đơn | 421 | 494 | 536 |
| User Tổng | 37.496 | 44.784 | 36.804 |
| New User Tổng | 28.754 | 35.406 | 26.482 |
| Returning User | 8.742 | 9.378 | 10.322 |
| User Ads | 16.276 | 20.522 | 12.616 |
| User Organic | 21.220 | 24.262 | 24.188 |
| FO | 40.908 | 45.344 | 35.724 |
| ME Ads Install | 57.703.682 | 60.239.565 | 40.892.945 |
| ME Ads Non-Install | 1.689.488 | 245.000 | 6.135.109 |
| ME Booking | 12.444.445 | 10.220.867 | 3.482.222 |
| ME Branding | 987.233 | 0 | 8.308.525 |
| ME Tool | 0 | 0 | 0 |
| Thuế | 4.675.064 | 4.659.547 | 4.027.592 |
| Lương NS | 17.373.120 | 16.675.334 | 36.645.840 |
| **ME Tổng** | **94.873.032** | 92.040.313 | 99.492.233 |

## Theo nền tảng (T9/2026, đã điền)

| Nền tảng | Re | Số đơn | IAP | Purchase Mobile | Purchase Web | User Tổng | User Ads | User Organic | ME Ads Install |
|---|---|---|---|---|---|---|---|---|---|
| Android | 66.893.420 | 94 | 13.153.407 | 49.891.066 | 0 | 18.098 | 9.500 | 8.598 | 26.437.870 |
| iOS | 140.495.323 | 224 | 31.944.742 | 104.368.599 | 0 | 19.398 | 6.776 | 12.622 | 31.265.812 |
| Web | 65.610.560 | 103 | 0 | 0 | 65.610.560 | — | — | — | 0 |

## Theo thị trường chính (T9/2026)

| Thị trường | Re | Số đơn | User Tổng | User Ads | User Organic | ME Ads Install | ME Booking | ME Branding |
|---|---|---|---|---|---|---|---|---|
| Vietnam | 239.644.096 | 363 | 31.565 | 15.940 | 15.625 | 55.148.190 | 12.444.445 | 987.233 |
| United States | 5.798.651 | 8 | 326 | 0 | 326 | 0 | 0 | 0 |
| Indonesia | 5.645.427 | 9 | 1.868 | 57 | 1.811 | 74.270 | 0 | 0 |
| Japan | 5.140.111 | 10 | 325 | 0 | 325 | 0 | 0 | 0 |
| Thailand | 2.514.818 | 3 | 895 | 279 | 616 | 2.481.222 | 0 | 0 |
| South Korea | 949.456 | 2 | 161 | 0 | 161 | 0 | 0 | 0 |
| Khác | 13.306.744 | 26 | 2.356 | 0 | 2.356 | 0 | 0 | 0 |

## Cơ cấu gói (trang IAP & Transfer, VND)

Doanh thu gói = `IAP Revenue` của trang IAP & Transfer = IAP + chuyển khoản, không gồm Admob. Tổng khớp BusMetrics: T9 264.968.374 = Re 272.999.303 − Admob 8.030.929; số đơn 421 / 494 / 536 khớp `Number transaction`. Nhóm gói gộp theo SKU (SKU `migii_hsk_12months_auto*` nguồn ghi thời hạn "2M" được xếp vào nhóm 12 tháng theo tên gói).

| Nhóm gói | T9/2026 Re | Đơn | Renew User | T8/2026 Re | Đơn | Renew User | T9/2025 Re | Đơn | Renew User |
|---|---|---|---|---|---|---|---|---|---|
| Vĩnh viễn | 213.498.274 | 293 | 8 | 221.367.980 | 313 | 9 | 260.270.465 | 403 | 16 |
| 12 tháng | 17.659.854 | 29 | 8 | 17.378.950 | 31 | 6 | 30.680.256 | 54 | 17 |
| 3 tháng | 31.049.754 | 77 | 11 | 18.577.380 | 47 | 7 | 26.053.456 | 69 | 13 |
| Prediction | 1.547.792 | 16 | 12 | 9.360.293 | 92 | 27 | 0 | 0 | 0 |
| Token | 1.212.699 | 6 | 4 | 2.371.761 | 11 | 7 | 3.461.189 | 9 | 5 |
| 1 tháng | 0 | 0 | 0 | 0 | 0 | 0 | 167.060 | 1 | 1 |
| **Tổng** | **264.968.374** | **421** | **43** | **269.056.365** | **494** | **56** | **320.632.425** | **536** | **52** |

Đơn Prediction T9 theo nền tảng: iOS 10 (VN 8, JP 1, ID 1) · Web 6 (VN) · Android 0. T8: Android 36 · iOS 33 · Web 23.

## Số theo ngày T9/2026

| Ngày | Re (VND) | Số đơn | User Tổng (gốc PBI) | User Tổng (đã điền) | New User (đã điền) | User Ads | User Organic (đã điền) | ME Ads Install | Ghi chú điền |
|---|---|---|---|---|---|---|---|---|---|
| 01/09 | 7.677.279 | 11 | 1.457 | 1.457 | 1.126 | 799 | 658 | 2.791.515 |  |
| 02/09 | 14.668.252 | 20 | 1.339 | 1.339 | 1.030 | 783 | 556 | 2.851.769 |  |
| 03/09 | 13.589.651 | 19 | 1.119 | 1.119 | 851 | 549 | 570 | 2.176.474 |  |
| 04/09 | 7.115.787 | 12 | 1.021 | 1.021 | 785 | 502 | 519 | 2.413.873 |  |
| 05/09 | 6.719.714 | 10 | 1.173 | 1.173 | 893 | 495 | 678 | 2.283.082 |  |
| 06/09 | 10.634.844 | 14 | 1.244 | 1.244 | 965 | 591 | 653 | 2.535.126 |  |
| 07/09 | 10.145.565 | 16 | 1.333 | 1.333 | 1.051 | 575 | 758 | 2.526.429 |  |
| 08/09 | 7.489.435 | 13 | 1.613 | 1.613 | 1.193 | 644 | 969 | 2.504.754 |  |
| 09/09 | 17.370.977 | 32 | 1.172 | 1.172 | 853 | 538 | 634 | 2.459.137 |  |
| 10/09 | 14.830.847 | 27 | 1.357 | 1.357 | 984 | 503 | 854 | 1.612.848 |  |
| 11/09 | 9.938.504 | 16 | 1.441 | 1.441 | 1.095 | 626 | 815 | 1.978.427 |  |
| 12/09 | 6.188.596 | 12 | 1.277 | 1.277 | 949 | 590 | 687 | 1.802.238 |  |
| 13/09 | 5.562.469 | 8 | 1.556 | 1.556 | 1.290 | 661 | 895 | 1.997.925 |  |
| 14/09 | 5.536.538 | 9 | 2.016 | 2.016 | 1.700 | 682 | 1.334 | 2.044.124 |  |
| 15/09 | 10.567.171 | 15 | 1.355 | 1.355 | 1.040 | 644 | 711 | 2.109.903 |  |
| 16/09 | 10.671.401 | 17 | 1.353 | 1.353 | 1.048 | 645 | 708 | 1.968.986 |  |
| 17/09 | 13.296.423 | 20 | 1.306 | 1.306 | 1.004 | 597 | 709 | 1.771.373 |  |
| 18/09 | 5.541.945 | 9 | 1.098 | 1.098 | 826 | 523 | 575 | 1.522.705 |  |
| 19/09 | 5.569.558 | 9 | 1.062 | 1.062 | 814 | 534 | 528 | 1.429.648 |  |
| 20/09 | 11.220.156 | 15 | 1.040 | 1.040 | 762 | 503 | 537 | 1.444.824 |  |
| 21/09 | 4.982.412 | 7 | 1.145 | 1.145 | 832 | 414 | 731 | 962.356 |  |
| 22/09 | 5.683.994 | 9 | 1.143 | 1.143 | 892 | 490 | 653 | 1.704.148 |  |
| 23/09 | 10.572.778 | 16 | 1.265 | 1.265 | 969 | 525 | 740 | 1.720.056 |  |
| 24/09 | 8.367.712 | 11 | 527 | 1.077 | 829 | 466 | 611 | 1.531.660 | Android = số ngày 23/9 |
| 25/09 | 13.133.294 | 20 | 399 | 949 | 729 | 399 | 550 | 1.588.147 | Android = số ngày 23/9 |
| 26/09 | 6.371.981 | 10 | 551 | 1.101 | 846 | 492 | 609 | 1.734.832 | Android = số ngày 23/9 |
| 27/09 | 7.474.783 | 11 | 551 | 1.101 | 868 | 508 | 593 | 1.840.808 | Android = số ngày 23/9 |
| 28/09 | 5.543.963 | 8 | 563 | 1.113 | 846 | 376 | 737 | 1.637.401 | Android = số ngày 23/9 |
| 29/09 | 10.783.472 | 16 | 585 | 1.135 | 842 | 281 | 854 | 1.333.950 | Android = số ngày 23/9 |
| 30/09 | 5.749.801 | 9 | 0 | 1.135 | 842 | 341 | 794 | 1.425.164 | Android = số ngày 23/9. iOS = số ngày 29/9 |

## Lưu ý

- Chi phí chung (ME Booking, ME Branding, ME Tool, Lương NS) bị Power BI lặp trên các nền tảng → lấy MAX theo (ngày × quốc gia), không cộng. Lương NS nằm ở dòng không có quốc gia.
- ME Booking T9 ghi theo ngày thanh toán: 03/09 4,22M · 08/09 3,11M · 14/09 1,56M · 18/09 1,67M · 29/09 1,89M (toàn bộ VN). ME Branding: 07/09 0,17M · 17/09 0,15M · 25/09 0,56M · 29/09 0,11M.
- ME Ads Install Thái Lan chỉ phát sinh 01–08/09 (2,48M), từ 09/09 bằng 0.
- T8/2026 trên Power BI đã được cập nhật lại sau báo cáo tháng 8: Re 272,21M (báo cáo 271,56M); Số đơn 494 (493); User Tổng 44.784 (44.844); **ME 92,04M (báo cáo 82,52M)** do ME Booking T8 nay ghi nhận 10,22M (Thái Lan 8,55M + VN 1,67M; báo cáo T8 ghi 0) và Lương NS 16,68M (báo cáo 17,37M). Me/Re T8 vì vậy là 33,81%, không phải 30,39%.
- Số Power BI theo tuần của team (30/08–05/09: 59,76M · 06–12/09: 76,60M · 13–19/09: 56,75M · 20–26/09: 60,33M) khớp tổng doanh thu báo cáo tuần W36–W39.
- Phân bổ Purchase Mobile (chuyển khoản/affiliate) giữa Android và iOS trên Power BI khác dashboard nội bộ của team (VD tuần 06–12/09: Power BI VN Android 16,87M / iOS 35,66M / Web 17,87M; team ghi Android 29,46M / iOS 23,60M). Tổng VN khớp; phân tách theo nền tảng của doanh thu chuyển khoản không dùng để kết luận.

---
## Related Documents
- [[2026-09-marketing-migii-hsk]] — Báo cáo tháng T9/2026
- [[2026-09-migii-topik-powerbi-tong-converted]] — Số liệu Power BI T9/2026 Migii TOPIK
