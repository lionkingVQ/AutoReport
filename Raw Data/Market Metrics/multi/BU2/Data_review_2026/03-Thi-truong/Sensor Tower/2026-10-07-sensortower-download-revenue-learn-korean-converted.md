# Sensor Tower — Downloads & Revenue chi tiết: Learn Korean (SUMMARY)

- **File gốc**: `Data_review_2026/03-Thi-truong/Sensor Tower/download_rev.csv` (Sensor Tower export)
- **Ngày convert**: 07/10/2026
- **Phạm vi thời gian**: 2025-01 → 2026-07 (dữ liệu theo tháng, 19 tháng). **Không có dữ liệu sau 2026-07** (không có T8–T9/2026).
- **Quốc gia** (12): CN (China), DE (Germany), GB (United Kingdom), HK (Hong Kong), ID (Indonesia), IN (India), JP (Japan), KR (South Korea), TH (Thailand), TW (Taiwan), US (United States), VN (Vietnam). Không có dòng tổng WW.
- **Category** (theo nhóm project trên Sensor Tower): Learn Chinese, Learn Japanese, Learn Korean
- **Số dòng gốc**: 17,378 (không có giá trị trống)
- **Loại file**: SUMMARY tổng hợp tự động bằng script `scripts/data_review_2026_sensortower_to_md.py` — mọi số liệu tính trực tiếp từ data gốc, không làm tròn tay. Quy tắc hiển thị: downloads = số nguyên (cộng dồn chính xác); revenue_usd = cộng bằng Decimal, hiển thị 2 chữ số thập phân; % (thị phần, YoY) hiển thị 2 chữ số thập phân.
- **File tổng quan**: `2026-10-07-sensortower-download-revenue-converted.md` (tổng category, thị phần, top 10, platform)
- **Phạm vi file này**: chỉ category `Learn Korean`.

## Định nghĩa cột (file gốc)

| Cột | Ý nghĩa |
|---|---|
| country / country_name | Mã ISO-2 / tên quốc gia của store |
| date | Tháng (ngày đầu tháng, YYYY-MM-01) |
| platform | `ios` hoặc `android` |
| project | Tên app (theo store, có thể khác nhau giữa iOS và Android) |
| project_id | iOS: app ID số; Android: package name |
| category | Nhóm project Sensor Tower (Learn Chinese / Learn Japanese / Learn Korean) — **không phải category store**, xem mục Vấn đề data |
| downloads | Ước tính lượt tải trong tháng (Sensor Tower estimate) |
| revenue_usd | Ước tính doanh thu net USD trong tháng (Sensor Tower estimate) |

## Quy ước dùng trong file

- **App (family)**: gộp iOS + Android của cùng 1 app khi 2 store dùng tên khác nhau (bảng alias trong script `FAMILY_ALIAS`, ví dụ `Mazii - Japanese Dictionary` (android) + `Mazii: Japanese Dictionary` (ios) → `Mazii`). Các app khác giữ nguyên tên gốc (đã cộng 2 platform nếu cùng tên).
- **[Migii]** = app có tên chứa "Migii"; **[eUp]** = app khác cùng hệ eUp (Mazii, HeyJapan, HeyKorea). Luôn được đưa vào các bảng chi tiết dù không lọt top.
- **So sánh cùng kỳ (YoY)**: data 2026 chỉ đến T7 nên YoY = **2026 T1–T7 vs 2025 T1–T7**. YoY% = (kỳ này − kỳ trước) / kỳ trước × 100; `n/a` khi kỳ trước = 0.
- **Thị phần** = tỷ trọng trong **tập app được track trong file này** (không phải toàn thị trường store).
- Quý 2026-Q3 chỉ có 1 tháng (T7) → không so trực tiếp với quý đủ.

## Cách dùng file này

- Mục B: số downloads / revenue **theo tháng** của 20 app chính (top 15 theo downloads toàn kỳ + toàn bộ app eUp/Migii + tối đa 5 app có tên chứa TOPIK/EPS/JLPT/HSK…), cộng 2 platform.
- Mục G: downloads 2026 T1–T7 theo **quốc gia** cho các app chính.
- Mục H: **danh sách đầy đủ 59 app** của category với tổng theo kỳ (không bỏ app nào), kèm tên gốc theo store và platform.

## B. Downloads theo app × tháng — Learn Korean

| App | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **HeyKorea** [eUp] | 30,779 | 37,607 | 44,626 | 32,602 | 32,109 | 37,362 | 44,029 | 31,244 | 29,143 | 25,050 | 24,846 | 26,030 | 27,687 | 23,702 | 25,952 | 25,463 | 35,663 | 38,947 | 36,471 |
| Learn Korean - Beginners | 40,329 | 35,998 | 44,038 | 27,481 | 29,519 | 35,462 | 31,294 | 24,843 | 21,475 | 17,362 | 17,477 | 20,809 | 22,396 | 13,447 | 20,127 | 24,280 | 37,136 | 39,977 | 27,725 |
| **Migii TOPIK** [Migii] | 8,469 | 12,939 | 16,495 | 18,963 | 22,345 | 13,398 | 21,373 | 12,707 | 14,013 | 8,916 | 10,118 | 11,660 | 10,605 | 6,395 | 15,825 | 14,302 | 8,880 | 25,065 | 20,239 |
| FunPik - Learn Korean & TOPIK | 9,634 | 8,495 | 19,868 | 22,549 | 19,634 | 12,309 | 17,698 | 32,937 | 29,569 | 4,355 | 3,687 | 2,926 | 7,364 | 4,763 | 2,516 | 3,053 | 11,697 | 1,345 | 0 |
| Learn Korean Offline | 123 | 0 | 763 | 833 | 70 | 129 | 747 | 2,464 | 6,701 | 22,253 | 19,793 | 19,019 | 6,035 | 2,343 | 21,766 | 19,630 | 29,322 | 29,564 | 17,012 |
| Learn Korean - 11,000 Words | 12,382 | 10,997 | 12,885 | 10,806 | 11,528 | 10,138 | 9,266 | 6,627 | 5,132 | 5,481 | 6,179 | 6,178 | 7,349 | 5,982 | 4,862 | 2,635 | 2,682 | 3,151 | 2,903 |
| Learn Korean language & Hangul | 9,327 | 8,754 | 6,512 | 4,924 | 4,896 | 7,155 | 8,742 | 8,098 | 6,063 | 5,347 | 4,968 | 5,276 | 4,830 | 4,555 | 5,663 | 6,400 | 8,867 | 8,174 | 5,944 |
| Learn Korean & Study Hangul | 10,087 | 5,151 | 6,741 | 4,434 | 4,258 | 7,343 | 16,861 | 10,953 | 4,318 | 3,516 | 4,617 | 5,923 | 6,098 | 3,245 | 4,159 | 4,624 | 4,381 | 5,758 | 3,256 |
| Korean! - Learn Hangul & Speak | 13,549 | 6,547 | 1,064 | 1,264 | 1,365 | 4,090 | 15,036 | 4,826 | 974 | 1,748 | 2,239 | 3,760 | 4,285 | 1,861 | 1,174 | 2,502 | 1,424 | 1,644 | 688 |
| Eggbun: Learn Korean Fun | 7,439 | 5,751 | 5,159 | 3,040 | 3,071 | 4,340 | 6,745 | 5,542 | 2,069 | 2,757 | 2,963 | 3,410 | 2,715 | 1,179 | 1,727 | 481 | 1,112 | 1,244 | 730 |
| Learn Korean! - Hangul | 2,456 | 2,239 | 2,948 | 2,334 | 2,342 | 3,176 | 6,891 | 4,459 | 3,114 | 3,179 | 2,369 | 2,519 | 2,649 | 536 | 1,007 | 428 | 1,507 | 1,557 | 1,249 |
| TOPIK - 한국어능력시험 | 1,488 | 1,373 | 1,785 | 2,508 | 1,696 | 1,731 | 1,553 | 1,514 | 2,173 | 2,317 | 1,817 | 2,571 | 2,725 | 1,449 | 2,675 | 2,538 | 2,504 | 2,156 | 1,574 |
| Learn Korean Offline For Go | 4,797 | 3,923 | 3,929 | 2,867 | 2,640 | 3,015 | 3,004 | 2,236 | 2,515 | 2,135 | 1,654 | 1,508 | 1,482 | 875 | 705 | 0 | 296 | 128 | 92 |
| Learn Korean (Beginners) | 2,133 | 1,213 | 1,095 | 952 | 1,305 | 748 | 2,487 | 2,369 | 1,711 | 1,532 | 1,064 | 1,471 | 1,433 | 946 | 1,457 | 1,466 | 1,258 | 1,236 | 1,255 |
| Edmicro TOPIK | 1,012 | 3,227 | 2,179 | 1,971 | 1,986 | 1,512 | 1,614 | 1,261 | 1,524 | 685 | 794 | 1,641 | 1,077 | 719 | 1,727 | 1,116 | 744 | 806 | 584 |
| Học Tiếng Hàn Giao Tiếp Topik | 704 | 1,749 | 1,548 | 1,567 | 1,615 | 604 | 1,542 | 568 | 1,598 | 911 | 1,369 | 1,385 | 706 | 333 | 1,560 | 1,137 | 698 | 670 | 1,112 |
| TOPIK韓檢初級必備2000單字 | 804 | 2,163 | 799 | 774 | 611 | 725 | 943 | 751 | 714 | 737 | 557 | 562 | 685 | 629 | 793 | 526 | 993 | 498 | 859 |
| EPS TOPIK UBT | 23 | 0 | 0 | 0 | 1,920 | 2,116 | 2,440 | 1,565 | 0 | 145 | 0 | 0 | 528 | 1,216 | 141 | 1,422 | 0 | 517 | 151 |
| EPS Korea Study | 380 | 498 | 338 | 389 | 391 | 599 | 628 | 375 | 598 | 267 | 20 | 22 | 71 | 123 | 83 | 181 | 496 | 1,435 | 2,415 |
| KOKOA | 144 | 0 | 12 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6,337 | 2 | 0 | 154 | 0 | 0 |
| **Tổng category** | 163,550 | 154,891 | 179,057 | 147,810 | 150,520 | 152,647 | 203,021 | 161,579 | 137,859 | 113,673 | 109,765 | 120,366 | 114,609 | 84,689 | 117,736 | 115,972 | 153,979 | 167,958 | 128,868 |

## B. Revenue (USD) theo app × tháng — Learn Korean

Revenue hiển thị 2 chữ số thập phân.

| App | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **HeyKorea** [eUp] | 4,682.10 | 4,793.22 | 5,401.52 | 4,869.92 | 4,257.05 | 3,654.85 | 4,715.53 | 7,724.02 | 6,196.59 | 6,795.78 | 6,161.87 | 5,305.58 | 5,284.64 | 4,324.52 | 4,232.94 | 2,231.91 | 1,356.59 | 2,076.40 | 3,047.86 |
| Learn Korean - Beginners | 149.44 | 104.69 | 56.90 | 60.73 | 119.80 | 146.97 | 153.25 | 369.96 | 264.85 | 226.03 | 253.68 | 202.74 | 459.09 | 333.76 | 360.78 | 134.90 | 93.70 | 68.60 | 173.22 |
| **Migii TOPIK** [Migii] | 3,768.99 | 3,360.59 | 4,679.72 | 2,494.07 | 3,457.88 | 4,321.01 | 3,937.83 | 3,299.21 | 2,665.19 | 2,050.40 | 1,756.43 | 2,830.41 | 2,882.33 | 2,798.98 | 3,433.73 | 2,596.92 | 1,436.14 | 4,713.30 | 3,820.54 |
| FunPik - Learn Korean & TOPIK | 490.69 | 600.95 | 530.20 | 410.30 | 502.11 | 557.92 | 794.15 | 890.85 | 1,010.60 | 1,103.83 | 1,027.60 | 743.10 | 693.65 | 759.30 | 841.62 | 449.15 | 275.32 | 246.19 | 161.88 |
| Learn Korean Offline | 0.75 | 15.46 | 31.50 | 52.40 | 73.40 | 104.09 | 120.54 | 96.42 | 280.09 | 322.02 | 573.79 | 560.42 | 407.37 | 164.11 | 185.76 | 118.55 | 193.73 | 101.05 | 119.61 |
| Learn Korean - 11,000 Words | 317.04 | 516.88 | 420.70 | 507.80 | 439.82 | 467.92 | 355.08 | 352.80 | 399.71 | 640.30 | 610.72 | 526.51 | 453.29 | 424.56 | 294.74 | 213.20 | 257.13 | 220.47 | 150.12 |
| Learn Korean language & Hangul | 3,077.37 | 2,900.53 | 2,438.88 | 2,688.08 | 2,678.00 | 2,045.56 | 2,074.64 | 2,440.92 | 2,059.06 | 1,966.28 | 2,785.11 | 1,894.01 | 2,398.26 | 2,157.28 | 1,742.25 | 1,215.86 | 1,035.08 | 928.10 | 708.82 |
| Learn Korean & Study Hangul | 11,600.85 | 10,107.97 | 10,233.20 | 8,798.93 | 10,053.13 | 9,800.94 | 10,299.98 | 9,870.63 | 9,303.98 | 8,295.62 | 8,212.07 | 8,561.26 | 10,793.98 | 7,544.38 | 7,223.55 | 3,235.30 | 2,622.39 | 3,612.04 | 3,135.93 |
| Korean! - Learn Hangul & Speak | 8.59 | 0.00 | 35.74 | 16.88 | 27.15 | 19.11 | 36.39 | 60.77 | 29.33 | 34.13 | 32.55 | 33.64 | 25.41 | 21.27 | 21.59 | 9.66 | 14.37 | 52.59 | 101.38 |
| Eggbun: Learn Korean Fun | 7,324.95 | 4,684.89 | 4,404.94 | 5,125.90 | 5,018.76 | 6,085.26 | 5,017.66 | 6,166.89 | 5,223.64 | 3,390.60 | 2,273.28 | 3,700.20 | 2,239.57 | 1,459.74 | 655.01 | 62.16 | 611.88 | 166.70 | 123.59 |
| Learn Korean! - Hangul | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| TOPIK - 한국어능력시험 | 170.39 | 259.85 | 392.14 | 165.31 | 345.07 | 344.99 | 356.17 | 479.39 | 654.14 | 559.74 | 209.60 | 344.28 | 383.65 | 109.08 | 162.34 | 75.16 | 44.09 | 184.38 | 596.66 |
| Learn Korean Offline For Go | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Learn Korean (Beginners) | 0.00 | 6.01 | 30.11 | 0.00 | 0.00 | 0.00 | 59.72 | 367.80 | 208.31 | 90.95 | 150.84 | 267.54 | 241.02 | 76.53 | 14.58 | 0.00 | 57.69 | 0.00 | 46.38 |
| Edmicro TOPIK | 0.00 | 0.00 | 104.81 | 313.04 | 389.95 | 294.09 | 695.33 | 377.19 | 318.90 | 225.71 | 0.00 | 67.45 | 0.00 | 0.00 | 124.92 | 147.11 | 0.00 | 0.00 | 82.05 |
| Học Tiếng Hàn Giao Tiếp Topik | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| TOPIK韓檢初級必備2000單字 | 21.42 | 113.64 | 49.97 | 49.56 | 41.63 | 8.59 | 33.52 | 26.86 | 11.56 | 9.06 | 11.76 | 11.73 | 42.16 | 0.00 | 12.02 | 28.20 | 0.00 | 0.00 | 0.00 |
| EPS TOPIK UBT | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| EPS Korea Study | 617.96 | 953.92 | 815.00 | 751.06 | 467.00 | 1,099.46 | 1,304.67 | 714.21 | 1,291.70 | 395.16 | 51.76 | 97.79 | 160.41 | 199.41 | 59.80 | 184.14 | 468.72 | 1,735.53 | 4,293.22 |
| KOKOA | 21.23 | 15.36 | 15.45 | 52.09 | 82.87 | 79.27 | 0.00 | 0.00 | 0.00 | 0.00 | 14.28 | 22.15 | 42.11 | 0.00 | 0.00 | 25.97 | 15.49 | 0.00 | 0.00 |
| **Tổng category** | 48,692.64 | 43,600.28 | 44,498.30 | 40,377.76 | 43,964.70 | 46,330.14 | 46,549.45 | 51,865.17 | 46,540.67 | 43,287.18 | 41,372.69 | 45,432.63 | 49,113.57 | 40,434.89 | 34,166.23 | 21,011.16 | 19,522.78 | 25,412.55 | 25,767.06 |

## G. Downloads 2026 T1–T7 theo app × quốc gia — Learn Korean

| App | CN | DE | GB | HK | ID | IN | JP | KR | TH | TW | US | VN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **HeyKorea** [eUp] | 8,734 | 7,165 | 2,003 | 2,421 | 14,619 | 1,632 | 6,716 | 20 | 1,139 | 16,081 | 14,458 | 138,897 |
| Learn Korean - Beginners | 0 | 9,531 | 4,372 | 780 | 67,554 | 33,962 | 5,177 | 5,255 | 6,862 | 2,933 | 18,653 | 30,009 |
| **Migii TOPIK** [Migii] | 0 | 0 | 0 | 1,483 | 1,912 | 0 | 0 | 9,680 | 6,136 | 10,244 | 0 | 71,856 |
| FunPik - Learn Korean & TOPIK | 0 | 0 | 0 | 0 | 16,299 | 7,425 | 0 | 6,114 | 22 | 0 | 0 | 878 |
| Learn Korean Offline | 0 | 63 | 24 | 47 | 28,913 | 93,034 | 0 | 0 | 846 | 0 | 2,745 | 0 |
| Learn Korean - 11,000 Words | 0 | 2,329 | 0 | 441 | 10,600 | 0 | 1,374 | 206 | 3,000 | 2,378 | 0 | 9,236 |
| Learn Korean language & Hangul | 0 | 4,994 | 1,848 | 438 | 25,762 | 787 | 2,946 | 204 | 1,976 | 1,283 | 731 | 3,464 |
| Learn Korean & Study Hangul | 0 | 3,401 | 2,490 | 1,530 | 3,279 | 201 | 12 | 48 | 2,166 | 8,950 | 6,759 | 2,685 |
| Korean! - Learn Hangul & Speak | 0 | 3,629 | 2,353 | 67 | 41 | 102 | 0 | 0 | 915 | 3 | 6,313 | 155 |
| Eggbun: Learn Korean Fun | 0 | 83 | 203 | 36 | 2,814 | 41 | 34 | 0 | 291 | 11 | 284 | 5,391 |
| Learn Korean! - Hangul | 0 | 829 | 73 | 49 | 5,721 | 0 | 0 | 0 | 428 | 238 | 0 | 1,595 |
| TOPIK - 한국어능력시험 | 0 | 0 | 0 | 310 | 16 | 6 | 0 | 13,161 | 297 | 520 | 0 | 1,311 |
| Learn Korean Offline For Go | 0 | 0 | 0 | 0 | 3,375 | 0 | 0 | 0 | 19 | 0 | 0 | 184 |
| Learn Korean (Beginners) | 0 | 2,847 | 3,021 | 0 | 1,149 | 41 | 0 | 0 | 385 | 0 | 0 | 1,608 |
| Edmicro TOPIK | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6,773 |
| Học Tiếng Hàn Giao Tiếp Topik | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6,216 |
| TOPIK韓檢初級必備2000單字 | 0 | 0 | 0 | 421 | 0 | 0 | 0 | 0 | 0 | 4,562 | 0 | 0 |
| EPS TOPIK UBT | 0 | 0 | 0 | 0 | 3,941 | 0 | 0 | 0 | 34 | 0 | 0 | 0 |
| EPS Korea Study | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4,804 | 0 | 0 | 0 |
| KOKOA | 0 | 0 | 0 | 2 | 152 | 0 | 6,333 | 0 | 2 | 4 | 0 | 0 |
| **Tổng category** | 8,740 | 39,919 | 17,426 | 8,438 | 186,994 | 139,046 | 22,944 | 36,038 | 38,535 | 49,298 | 50,338 | 286,095 |

## G2. Revenue 2026 T1–T7 theo app × quốc gia — Learn Korean (USD)

| App | CN | DE | GB | HK | ID | IN | JP | KR | TH | TW | US | VN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **HeyKorea** [eUp] | 1,075.14 | 3,389.65 | 613.46 | 1,095.62 | 251.74 | 80.31 | 1,522.30 | 1,179.23 | 138.04 | 6,147.51 | 2,247.51 | 4,814.35 |
| Learn Korean - Beginners | 0.00 | 410.10 | 303.96 | 3.30 | 256.05 | 5.18 | 157.29 | 109.49 | 71.65 | 268.72 | 37.67 | 0.64 |
| **Migii TOPIK** [Migii] | 0.00 | 517.98 | 205.80 | 1,473.15 | 346.24 | 117.20 | 1,029.95 | 5,969.82 | 1,008.61 | 5,581.35 | 35.70 | 5,396.14 |
| FunPik - Learn Korean & TOPIK | 0.00 | 0.00 | 0.00 | 342.10 | 437.31 | 47.47 | 95.65 | 2,057.32 | 12.18 | 178.81 | 0.00 | 256.27 |
| Learn Korean Offline | 0.00 | 0.00 | 0.00 | 0.00 | 605.75 | 194.17 | 8.37 | 210.90 | 107.01 | 136.96 | 24.05 | 2.97 |
| Learn Korean - 11,000 Words | 0.00 | 157.45 | 197.56 | 7.38 | 124.68 | 0.00 | 210.86 | 699.03 | 43.19 | 516.16 | 25.47 | 31.73 |
| Learn Korean language & Hangul | 0.00 | 1,945.68 | 864.50 | 25.82 | 470.92 | 18.71 | 1,321.29 | 945.18 | 150.67 | 787.01 | 3,645.35 | 10.52 |
| Learn Korean & Study Hangul | 9,112.83 | 6,173.97 | 6,589.53 | 1,932.58 | 651.39 | 0.00 | 4,414.39 | 816.11 | 1,080.90 | 5,560.60 | 0.00 | 1,835.27 |
| Korean! - Learn Hangul & Speak | 0.00 | 26.40 | 0.00 | 45.85 | 25.13 | 46.57 | 0.00 | 0.00 | 10.33 | 41.80 | 0.00 | 50.19 |
| Eggbun: Learn Korean Fun | 0.00 | 1,051.29 | 261.84 | 30.00 | 890.68 | 67.77 | 1,085.32 | 69.16 | 300.59 | 176.81 | 961.40 | 423.79 |
| Learn Korean! - Hangul | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| TOPIK - 한국어능력시험 | 306.08 | 0.00 | 0.00 | 41.35 | 66.94 | 26.28 | 28.77 | 880.19 | 81.01 | 7.94 | 0.00 | 116.80 |
| Learn Korean Offline For Go | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Learn Korean (Beginners) | 0.00 | 389.82 | 0.00 | 0.00 | 46.38 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Edmicro TOPIK | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 53.43 | 0.00 | 0.00 | 0.00 | 300.65 |
| Học Tiếng Hàn Giao Tiếp Topik | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| TOPIK韓檢初級必備2000單字 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 82.38 | 0.00 | 0.00 |
| EPS TOPIK UBT | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| EPS Korea Study | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 7,101.23 | 0.00 | 0.00 | 0.00 |
| KOKOA | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 73.50 | 0.00 | 10.07 | 0.00 | 0.00 |
| **Tổng category** | 10,557.61 | 33,832.42 | 30,643.85 | 8,381.73 | 5,862.84 | 1,371.30 | 19,316.18 | 21,703.46 | 15,544.69 | 25,076.47 | 26,843.05 | 16,294.64 |

## H. Danh sách đầy đủ app — Learn Korean

| # | App | Tên gốc (platform) | DL toàn kỳ | Rev toàn kỳ | DL 2025 | Rev 2025 | DL 2025 T1–T7 | DL 2026 T1–T7 | Rev 2025 T1–T7 | Rev 2026 T1–T7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | **HeyKorea** [eUp] | Learn Korean, Hangul: HeyKorea (android); Learn Korean, Hangul: HeyKorea (ios) | 609,312 | 87,112.89 | 395,427 | 64,558.03 | 259,114 | 213,885 | 32,374.19 | 22,554.86 |
| 2 | Learn Korean - Beginners | Learn Korean - Beginners (android) | 531,175 | 3,733.09 | 346,087 | 2,109.04 | 244,121 | 185,088 | 791.78 | 1,624.05 |
| 3 | **Migii TOPIK** [Migii] | Migii TOPIK 1-6 & EPS TOPIK (android); Migii TOPIK 1-6 & EPS TOPIK (ios) | 272,707 | 60,303.67 | 171,396 | 38,621.73 | 113,982 | 101,311 | 26,020.09 | 21,681.94 |
| 4 | FunPik - Learn Korean & TOPIK | FunPik - Learn Korean & TOPIK (android); FunPik - Learn Korean & TOPIK (ios) | 214,399 | 12,089.41 | 183,661 | 8,662.30 | 110,187 | 30,738 | 3,886.32 | 3,427.11 |
| 5 | Learn Korean Offline | Learn Korean Offline (android) | 198,567 | 3,521.06 | 72,895 | 2,230.88 | 2,665 | 125,672 | 398.14 | 1,290.18 |
| 6 | Learn Korean - 11,000 Words | Learn Korean - 11,000 Words (android) | 137,163 | 7,568.79 | 107,599 | 5,555.28 | 78,002 | 29,564 | 3,025.24 | 2,013.51 |
| 7 | Learn Korean language & Hangul | Learn Korean language & Hangul (android) | 124,495 | 39,234.09 | 80,062 | 29,048.44 | 50,310 | 44,433 | 17,903.06 | 10,185.65 |
| 8 | Learn Korean & Study Hangul | Learn Korean & Study Hangul (ios) | 115,723 | 153,306.13 | 84,202 | 115,138.56 | 54,875 | 31,521 | 70,895.00 | 38,167.57 |
| 9 | Korean! - Learn Hangul & Speak | Korean! - Learn Hangul & Speak (ios) | 70,040 | 580.55 | 56,462 | 334.28 | 42,915 | 13,578 | 143.86 | 246.27 |
| 10 | Eggbun: Learn Korean Fun | Eggbun: Learn Korean Fun (android); Eggbun: Learn Korean Fun (ios) | 61,474 | 63,735.62 | 52,286 | 58,416.97 | 35,545 | 9,188 | 37,662.36 | 5,318.65 |
| 11 | Learn Korean! - Hangul | Learn Korean! - Hangul (android) | 46,959 | 0.00 | 38,026 | 0.00 | 22,386 | 8,933 | 0.00 | 0.00 |
| 12 | TOPIK - 한국어능력시험 | TOPIK - 한국어능력시험 (android); TOPIK - 한국어능력시험 (ios) | 38,147 | 5,836.43 | 22,526 | 4,281.07 | 12,134 | 15,621 | 2,033.92 | 1,555.36 |
| 13 | Learn Korean Offline For Go | Learn Korean Offline For Go (android) | 37,801 | 0.00 | 34,223 | 0.00 | 24,175 | 3,578 | 0.00 | 0.00 |
| 14 | Learn Korean (Beginners) | Learn Korean (Beginners) (ios) | 27,131 | 1,617.48 | 18,080 | 1,181.28 | 9,933 | 9,051 | 95.84 | 436.20 |
| 15 | Edmicro TOPIK | Edmicro TOPIK (android); Edmicro TOPIK (ios) | 26,179 | 3,140.55 | 19,406 | 2,786.47 | 13,501 | 6,773 | 1,797.22 | 354.08 |
| 16 | Learn Korean for Beginners, A1 | Learn Korean for Beginners, A1 (ios) | 21,502 | 6,049.22 | 14,196 | 3,747.80 | 8,792 | 7,306 | 2,383.27 | 2,301.42 |
| 17 | Học Tiếng Hàn Giao Tiếp Topik | Học Tiếng Hàn Giao Tiếp Topik (ios) | 21,376 | 0.00 | 15,160 | 0.00 | 9,329 | 6,216 | 0.00 | 0.00 |
| 18 | Learn Japanese - Drops | Learn Japanese - Drops (ios) | 19,884 | 70,119.16 | 16,403 | 52,566.09 | 11,613 | 3,481 | 30,192.64 | 17,553.07 |
| 19 | Learn Korean - for Beginners | Learn Korean - for Beginners (ios) | 16,108 | 4,318.00 | 10,847 | 2,998.99 | 7,497 | 5,261 | 1,611.24 | 1,319.01 |
| 20 | TOPIK韓檢初級必備2000單字 | TOPIK韓檢初級必備2000單字 (ios) | 15,123 | 471.68 | 10,140 | 389.30 | 6,819 | 4,983 | 318.33 | 82.38 |
| 21 | EPS TOPIK UBT | EPS TOPIK UBT (android) | 12,184 | 0.00 | 8,209 | 0.00 | 6,499 | 3,975 | 0.00 | 0.00 |
| 22 | EPS Korea Study | EPS Korea Study (ios) | 9,309 | 15,660.92 | 4,505 | 8,559.69 | 3,223 | 4,804 | 6,009.07 | 7,101.23 |
| 23 | Lingory | Lingory (ios); Lingory - Learn Korean (android) | 8,437 | 27,578.57 | 7,471 | 16,738.18 | 6,276 | 966 | 7,552.33 | 10,840.39 |
| 24 | Korea Prep: Learn & Test | Korea Prep: Learn & Test (android) | 6,946 | 4,101.49 | 3,541 | 1,671.82 | 2,501 | 3,405 | 1,174.64 | 2,429.67 |
| 25 | KOKOA | KOKOA - TOPIK & Korean (ios); KOKOA, TOPIK & Korean Learning (android) | 6,653 | 386.27 | 160 | 302.70 | 160 | 6,493 | 266.27 | 83.57 |
| 26 | KoreanーListening and Speaking | KoreanーListening and Speaking (android) | 5,543 | 1,492.75 | 4,998 | 1,231.72 | 3,774 | 545 | 866.55 | 261.03 |
| 27 | Eps Topik App | Eps Topik App (ios) | 4,758 | 346.20 | 4,175 | 179.35 | 2,643 | 583 | 111.14 | 166.85 |
| 28 | TOPIK - Learn Korean | TOPIK - Learn Korean (android); TOPIK - Learn Korean (ios) | 3,110 | 155.43 | 2,881 | 117.89 | 1,996 | 229 | 84.66 | 37.54 |
| 29 | Korean Reading: TTMIK Stories | Korean Reading: TTMIK Stories (android); Korean Reading: TTMIK Stories (ios) | 3,046 | 149,121.53 | 1,394 | 94,565.92 | 1,344 | 1,652 | 51,208.24 | 54,555.61 |
| 30 | Korean Vocab | Korean Vocab (android) | 2,131 | 735.23 | 1,302 | 235.38 | 908 | 829 | 160.69 | 499.85 |
| 31 | Korean Letter - Learn Hangul K | Korean Letter - Learn Hangul K (android) | 1,893 | 3,194.67 | 1,659 | 1,955.71 | 1,293 | 234 | 1,380.14 | 1,238.96 |
| 32 | Korean Games: Infinite | Korean Games: Infinite (android); Korean Games: Infinite (ios) | 1,869 | 1,494.30 | 64 | 838.07 | 27 | 1,805 | 318.10 | 656.23 |
| 33 | Mirinae - Learn Korean with AI | Mirinae - Learn Korean with AI (android); Mirinae - Learn Korean with AI (ios) | 1,715 | 3,515.82 | 573 | 3,211.43 | 389 | 1,142 | 2,331.69 | 304.39 |
| 34 | Korean Flashcards & Vocabulary | Korean Flashcards & Vocabulary (android) | 1,275 | 2,587.74 | 1,275 | 1,961.83 | 44 | 0 | 1,090.64 | 625.91 |
| 35 | Learn Korean - Phrasebook | Learn Korean - Phrasebook (ios) | 1,184 | 3,881.41 | 867 | 2,542.81 | 570 | 317 | 1,299.20 | 1,338.60 |
| 36 | EPS Topik Practice (UBT, CBT) | EPS Topik Practice (UBT, CBT) (ios) | 826 | 0.00 | 812 | 0.00 | 796 | 14 | 0.00 | 0.00 |
| 37 | Learn Korean-learn language | Learn Korean-learn language (ios) | 695 | 0.00 | 563 | 0.00 | 330 | 132 | 0.00 | 0.00 |
| 38 | Ling: Learn Korean Language | Ling: Learn Korean Language (android) | 657 | 2,688.62 | 288 | 2,039.17 | 209 | 369 | 1,530.06 | 649.45 |
| 39 | Learn Korean daily - Awabe | Learn Korean daily - Awabe (android) | 337 | 70.97 | 302 | 40.19 | 302 | 35 | 4.43 | 30.78 |
| 40 | Korean Eps Topik Book 2026 | Korean Eps Topik Book 2026 (android) | 331 | 26.21 | 331 | 23.95 | 199 | 0 | 23.95 | 2.26 |
| 41 | Learn Korean Alphabet - Hangul | Learn Korean Alphabet - Hangul (ios) | 131 | 13.86 | 131 | 13.86 | 9 | 0 | 2.44 | 0.00 |
| 42 | EPS-TOPIK Cambodia | EPS-TOPIK Cambodia (android) | 73 | 0.00 | 0 | 0.00 | 0 | 73 | 0.00 | 0.00 |
| 43 | EPS TOPIK Reading (English) | EPS TOPIK Reading (English) (android) | 63 | 2.38 | 63 | 0.00 | 63 | 0 | 0.00 | 2.38 |
| 44 | Korean vocabulary, TOPIK words | Korean vocabulary, TOPIK words (ios) | 47 | 17.78 | 45 | 17.78 | 3 | 2 | 3.66 | 0.00 |
| 45 | HowToStudyKorean | HowToStudyKorean (android); HowtoStudyKorean App (ios) | 24 | 8,200.39 | 2 | 6,388.41 | 0 | 22 | 2,862.33 | 1,811.98 |
| 46 | Learn Japanese For Beginners! | Learn Japanese For Beginners! (ios) | 21 | 415.54 | 19 | 298.70 | 19 | 2 | 204.72 | 116.84 |
| 47 | Korean Words A1-B1 \| 2Shine | Korean Words A1-B1 \| 2Shine (android); Korean Words A1-B1 \| 2Shine (ios) | 10 | 586.53 | 8 | 371.64 | 8 | 2 | 289.22 | 214.89 |
| 48 | Learn Korean for Beginners! | Learn Korean for Beginners! (android) | 8 | 937.30 | 8 | 779.08 | 8 | 0 | 632.52 | 158.22 |
| 49 | Korean - Lessons+ | Korean - Lessons+ (ios) | 7 | 78.99 | 7 | 74.02 | 7 | 0 | 52.87 | 4.97 |
| 50 | Korean - learn words easily | Korean - learn words easily (ios) | 1 | 0.00 | 1 | 0.00 | 1 | 0 | 0.00 | 0.00 |
| 51 | Korean Grammar ー Lessons・Tests | Korean Grammar ー Lessons・Tests (android) | 0 | 160.56 | 0 | 72.68 | 0 | 0 | 44.13 | 87.88 |
| 52 | Tobo: Learn Turkish Vocabulary | Tobo: Learn Turkish Vocabulary (ios) | 0 | 963.96 | 0 | 509.88 | 0 | 0 | 493.57 | 454.08 |
| 53 | Tobo: Learn Polish Vocabulary | Tobo: Learn Polish Vocabulary (ios) | 0 | 335.60 | 0 | 78.61 | 0 | 0 | 78.61 | 256.99 |
| 54 | Hangul Quest | Hangul Quest (android) | 0 | 29.20 | 0 | 24.84 | 0 | 0 | 24.84 | 4.36 |
| 55 | Podo Korean – Learn Korean | Podo Korean – Learn Korean (android) | 0 | 21.80 | 0 | 17.65 | 0 | 0 | 17.65 | 4.15 |
| 56 | Tobo: Learn Spanish Vocabulary | Tobo: Learn Spanish Vocabulary (ios) | 0 | 115.49 | 0 | 0.00 | 0 | 0 | 0.00 | 115.49 |
| 57 | Ling - Learn Polish Language | Ling - Learn Polish Language (android) | 0 | 788.48 | 0 | 607.50 | 0 | 0 | 458.59 | 180.98 |
| 58 | Ling Learn Malayalam Language | Ling Learn Malayalam Language (android) | 0 | 5,478.50 | 0 | 4,397.10 | 0 | 0 | 1,903.82 | 1,081.40 |
| 59 | TOPIK Kimchi - Learn Korean | TOPIK Kimchi - Learn Korean (ios) | 0 | 17.54 | 0 | 17.54 | 0 | 0 | 0.00 | 0.00 |

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-download-revenue-converted.md]] — Sensor Tower downloads & revenue (tổng quan)
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-update-history-learn-korean-converted.md]] — Lịch sử cập nhật Learn Korean
- [[Data_review_2026/03-Thi-truong/2026-10-08-sensortower-top10-update-timeline-converted.md]] — Top 10 đối thủ + timeline update (bản mới 2025-01 → 2026-09)
