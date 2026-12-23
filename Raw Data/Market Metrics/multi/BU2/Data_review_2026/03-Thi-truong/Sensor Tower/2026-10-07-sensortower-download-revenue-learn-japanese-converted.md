# Sensor Tower — Downloads & Revenue chi tiết: Learn Japanese (SUMMARY)

- **File gốc**: `Data_review_2026/03-Thi-truong/Sensor Tower/download_rev.csv` (Sensor Tower export)
- **Ngày convert**: 07/10/2026
- **Phạm vi thời gian**: 2025-01 → 2026-07 (dữ liệu theo tháng, 19 tháng). **Không có dữ liệu sau 2026-07** (không có T8–T9/2026).
- **Quốc gia** (12): CN (China), DE (Germany), GB (United Kingdom), HK (Hong Kong), ID (Indonesia), IN (India), JP (Japan), KR (South Korea), TH (Thailand), TW (Taiwan), US (United States), VN (Vietnam). Không có dòng tổng WW.
- **Category** (theo nhóm project trên Sensor Tower): Learn Chinese, Learn Japanese, Learn Korean
- **Số dòng gốc**: 17,378 (không có giá trị trống)
- **Loại file**: SUMMARY tổng hợp tự động bằng script `scripts/data_review_2026_sensortower_to_md.py` — mọi số liệu tính trực tiếp từ data gốc, không làm tròn tay. Quy tắc hiển thị: downloads = số nguyên (cộng dồn chính xác); revenue_usd = cộng bằng Decimal, hiển thị 2 chữ số thập phân; % (thị phần, YoY) hiển thị 2 chữ số thập phân.
- **File tổng quan**: `2026-10-07-sensortower-download-revenue-converted.md` (tổng category, thị phần, top 10, platform)
- **Phạm vi file này**: chỉ category `Learn Japanese`.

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
- Mục H: **danh sách đầy đủ 50 app** của category với tổng theo kỳ (không bỏ app nào), kèm tên gốc theo store và platform.

## B. Downloads theo app × tháng — Learn Japanese

| App | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Simeji | 221,392 | 157,359 | 195,063 | 174,614 | 173,444 | 127,642 | 142,359 | 148,891 | 120,547 | 116,693 | 114,419 | 141,808 | 138,628 | 109,276 | 158,395 | 153,727 | 141,026 | 125,159 | 138,859 |
| **HeyJapan** [eUp] | 108,253 | 93,527 | 126,838 | 92,680 | 114,437 | 92,307 | 77,348 | 59,541 | 56,857 | 69,641 | 59,611 | 58,993 | 84,366 | 61,686 | 59,637 | 50,826 | 61,909 | 67,820 | 73,176 |
| **Mazii** [eUp] | 74,502 | 80,541 | 86,618 | 93,178 | 91,898 | 77,652 | 71,710 | 65,403 | 76,814 | 66,135 | 61,088 | 51,334 | 57,219 | 53,168 | 53,536 | 51,303 | 50,705 | 52,723 | 56,742 |
| Teuida: Learn Languages | 108,033 | 53,771 | 40,692 | 41,061 | 43,092 | 47,633 | 115,605 | 81,587 | 61,062 | 55,627 | 48,378 | 47,762 | 92,493 | 44,348 | 46,912 | 71,722 | 62,091 | 60,432 | 53,620 |
| Todaii: Learn Japanese N5-N1 | 34,907 | 30,295 | 32,393 | 32,255 | 35,515 | 41,575 | 31,455 | 29,340 | 40,946 | 33,572 | 29,076 | 27,175 | 27,992 | 29,536 | 30,273 | 32,629 | 32,471 | 37,426 | 30,257 |
| MARU: Learn Japanese Hiragana | 27,179 | 28,203 | 25,620 | 19,163 | 20,812 | 22,256 | 37,221 | 30,615 | 29,656 | 28,371 | 25,309 | 24,268 | 29,524 | 24,947 | 27,140 | 23,174 | 20,162 | 18,254 | 18,417 |
| MOJisho / MOJi辞書 | 24,882 | 29,345 | 37,330 | 30,384 | 27,163 | 27,224 | 28,974 | 27,445 | 30,220 | 29,195 | 25,720 | 22,200 | 19,576 | 14,752 | 23,680 | 18,790 | 16,501 | 17,190 | 17,473 |
| Write It! Japanese | 18,945 | 22,747 | 25,039 | 28,936 | 24,526 | 22,322 | 26,505 | 28,945 | 28,261 | 17,832 | 14,245 | 14,017 | 24,569 | 18,171 | 16,309 | 22,758 | 24,121 | 24,072 | 21,736 |
| renshuu - Japanese learning | 21,580 | 17,012 | 17,281 | 17,985 | 19,884 | 16,481 | 18,441 | 16,639 | 15,717 | 18,864 | 19,096 | 21,062 | 28,806 | 19,354 | 16,576 | 16,698 | 21,060 | 25,403 | 22,687 |
| Lancha | 21,566 | 17,839 | 19,656 | 18,834 | 22,201 | 18,342 | 17,206 | 19,275 | 16,395 | 17,187 | 14,303 | 13,100 | 14,442 | 13,399 | 14,531 | 12,804 | 13,375 | 11,750 | 12,824 |
| Learn Japanese - Beginners | 27,248 | 23,936 | 25,067 | 20,647 | 14,723 | 10,090 | 12,416 | 11,162 | 11,261 | 8,723 | 8,164 | 9,084 | 12,651 | 8,956 | 11,214 | 17,413 | 19,081 | 23,193 | 27,041 |
| Shinobi: Read & Learn Japanese | 469 | 2,828 | 5,472 | 2,312 | 306 | 7,798 | 15,758 | 11,024 | 12,675 | 10,528 | 11,577 | 14,384 | 8,400 | 10,026 | 12,770 | 22,182 | 20,160 | 15,305 | 7,622 |
| Langmate | 7,020 | 6,557 | 9,123 | 9,756 | 8,578 | 8,672 | 12,625 | 9,492 | 8,243 | 9,968 | 10,300 | 10,764 | 11,448 | 9,069 | 10,804 | 11,129 | 10,129 | 8,630 | 8,147 |
| Kana - Hiragana and Katakana | 16,403 | 10,497 | 9,016 | 8,921 | 8,369 | 9,182 | 15,164 | 8,526 | 8,244 | 8,694 | 9,075 | 8,542 | 11,813 | 8,029 | 6,033 | 7,007 | 5,210 | 7,959 | 3,043 |
| YuSpeak: Learn Japanese/Korean | 11,418 | 11,688 | 10,923 | 6,398 | 6,804 | 8,084 | 8,757 | 8,823 | 8,836 | 9,465 | 9,535 | 9,152 | 10,764 | 8,394 | 6,818 | 6,537 | 6,294 | 7,608 | 7,477 |
| 회독JLPT(AD) | 5,549 | 6,049 | 7,612 | 5,511 | 5,202 | 6,020 | 5,924 | 6,214 | 9,345 | 6,886 | 8,718 | 7,558 | 7,562 | 6,695 | 8,604 | 8,433 | 7,438 | 7,282 | 7,004 |
| EPS Topik - 고용허가제 | 391 | 591 | 581 | 534 | 543 | 555 | 281 | 86 | 231 | 35 | 15 | 16 | 67 | 37 | 18 | 3 | 100 | 382 | 310 |
| EPS TOPIK - Prep Master | 133 | 218 | 118 | 136 | 238 | 138 | 63 | 0 | 87 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 124 | 70 |
| EPS TOPIK 1 | 11 | 2 | 0 | 0 | 1 | 13 | 15 | 18 | 2 | 4 | 5 | 14 | 3 | 3 | 10 | 13 | 7 | 8 | 5 |
| EPS TOPIK (UBT&CBT) 2026 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Tổng category** | 812,864 | 664,357 | 746,516 | 679,602 | 690,944 | 613,490 | 713,254 | 636,919 | 597,269 | 567,106 | 523,752 | 534,352 | 645,693 | 491,535 | 552,871 | 575,027 | 556,569 | 554,248 | 550,597 |

## B. Revenue (USD) theo app × tháng — Learn Japanese

Revenue hiển thị 2 chữ số thập phân.

| App | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Simeji | 95,313.72 | 90,603.44 | 108,021.67 | 103,741.82 | 105,400.57 | 101,939.00 | 104,074.77 | 99,089.91 | 91,724.77 | 90,678.50 | 85,703.32 | 88,681.48 | 89,634.31 | 88,038.98 | 96,295.00 | 91,778.62 | 88,590.35 | 85,403.60 | 88,340.84 |
| **HeyJapan** [eUp] | 32,065.66 | 28,600.91 | 27,425.84 | 23,452.68 | 20,979.67 | 23,932.04 | 18,870.06 | 17,827.23 | 21,857.36 | 22,861.88 | 23,972.34 | 23,776.92 | 32,452.62 | 19,205.02 | 16,909.05 | 14,353.00 | 11,500.86 | 13,200.81 | 13,603.04 |
| **Mazii** [eUp] | 16,351.77 | 18,442.09 | 19,683.21 | 18,916.70 | 19,337.15 | 17,891.98 | 15,514.01 | 15,834.94 | 17,226.93 | 14,941.17 | 13,420.66 | 14,245.73 | 13,883.06 | 12,120.60 | 12,722.04 | 15,661.47 | 14,575.37 | 14,960.59 | 13,410.07 |
| Teuida: Learn Languages | 163,967.13 | 62,631.85 | 65,038.49 | 57,765.71 | 58,144.13 | 57,863.24 | 94,895.61 | 95,179.60 | 83,490.50 | 77,645.80 | 102,895.70 | 112,568.02 | 209,198.56 | 75,924.29 | 78,453.33 | 75,096.92 | 73,280.16 | 74,630.75 | 88,579.81 |
| Todaii: Learn Japanese N5-N1 | 24,842.17 | 30,713.00 | 30,049.47 | 31,221.11 | 33,043.96 | 32,335.95 | 30,151.34 | 28,345.29 | 32,982.45 | 30,628.42 | 31,789.28 | 36,588.76 | 32,089.79 | 32,100.39 | 26,339.58 | 20,825.74 | 20,013.26 | 23,260.50 | 19,751.16 |
| MARU: Learn Japanese Hiragana | 7,744.38 | 9,082.07 | 9,148.59 | 7,486.32 | 7,063.06 | 6,976.53 | 8,242.95 | 8,714.73 | 8,974.04 | 8,386.67 | 7,073.17 | 7,086.68 | 8,644.73 | 7,144.70 | 9,291.85 | 7,954.96 | 6,130.51 | 5,810.07 | 7,157.45 |
| MOJisho / MOJi辞書 | 40,747.30 | 51,885.30 | 91,062.53 | 71,658.21 | 48,474.98 | 49,445.75 | 55,711.44 | 53,152.88 | 62,954.59 | 55,306.69 | 33,164.13 | 25,733.22 | 27,694.16 | 23,465.43 | 28,135.14 | 26,361.60 | 22,920.69 | 21,078.01 | 23,375.78 |
| Write It! Japanese | 1,735.57 | 1,384.41 | 1,454.46 | 2,205.04 | 2,187.30 | 2,758.70 | 3,158.58 | 3,680.86 | 2,444.44 | 2,612.59 | 2,422.42 | 2,541.91 | 2,883.60 | 2,680.91 | 2,539.54 | 1,498.02 | 1,816.99 | 1,666.78 | 1,683.42 |
| renshuu - Japanese learning | 21,331.45 | 15,314.96 | 29,582.58 | 25,763.85 | 24,608.54 | 19,762.72 | 27,918.27 | 28,408.79 | 20,099.08 | 18,494.46 | 30,350.02 | 40,576.49 | 34,677.22 | 23,648.55 | 31,707.47 | 28,967.09 | 24,171.43 | 19,066.41 | 26,960.88 |
| Lancha | 45,390.03 | 40,121.81 | 37,985.98 | 35,134.41 | 37,336.41 | 37,215.11 | 36,428.14 | 32,126.57 | 31,244.08 | 31,572.71 | 31,761.85 | 36,957.52 | 35,726.38 | 32,988.22 | 33,375.57 | 37,361.72 | 39,877.24 | 41,017.01 | 42,610.68 |
| Learn Japanese - Beginners | 189.61 | 168.08 | 129.47 | 89.96 | 109.59 | 99.53 | 157.99 | 270.34 | 174.68 | 30.10 | 125.32 | 208.72 | 187.82 | 185.56 | 61.24 | 54.61 | 45.42 | 39.29 | 81.86 |
| Shinobi: Read & Learn Japanese | 150.80 | 1,956.92 | 2,133.29 | 1,362.18 | 983.30 | 1,669.49 | 2,265.39 | 3,437.48 | 2,885.19 | 4,869.00 | 7,315.39 | 11,432.68 | 8,775.73 | 8,215.31 | 6,258.21 | 6,696.49 | 9,565.06 | 10,213.29 | 5,470.34 |
| Langmate | 24,623.94 | 22,752.56 | 27,221.67 | 27,661.87 | 29,568.66 | 27,099.76 | 28,355.58 | 29,450.08 | 27,298.16 | 28,799.46 | 25,775.36 | 26,158.50 | 27,225.41 | 23,803.47 | 25,684.52 | 25,834.02 | 28,559.98 | 25,552.85 | 25,008.56 |
| Kana - Hiragana and Katakana | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| YuSpeak: Learn Japanese/Korean | 13,133.90 | 11,555.65 | 11,803.28 | 11,293.31 | 10,032.91 | 9,663.13 | 8,448.74 | 8,938.80 | 9,099.68 | 9,647.05 | 9,252.64 | 9,767.87 | 10,727.76 | 8,943.25 | 7,185.98 | 6,284.14 | 5,755.30 | 4,470.52 | 4,270.27 |
| 회독JLPT(AD) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| EPS Topik - 고용허가제 | 0.00 | 0.00 | 34.84 | 0.00 | 0.00 | 0.00 | 0.00 | 10.65 | 6.83 | 33.33 | 30.92 | 57.98 | 15.69 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 6.56 |
| EPS TOPIK - Prep Master | 29.85 | 38.10 | 0.00 | 0.37 | 18.62 | 0.00 | 6.10 | 0.23 | 0.17 | 0.26 | 12.86 | 26.54 | 0.00 | 0.00 | 0.00 | 3.63 | 0.00 | 4.79 | 0.00 |
| EPS TOPIK 1 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| EPS TOPIK (UBT&CBT) 2026 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 15.75 | 26.08 | 0.00 | 0.00 | 1.04 | 0.00 | 0.00 | 8.03 | 0.00 | 0.00 | 0.00 | 0.00 | 37.18 | 0.00 |
| **Tổng category** | 536,216.64 | 422,498.24 | 504,286.77 | 463,585.54 | 439,230.77 | 425,131.69 | 473,822.29 | 482,466.80 | 456,361.16 | 438,606.57 | 451,933.42 | 483,957.47 | 590,629.45 | 397,171.42 | 413,762.62 | 392,115.77 | 376,300.57 | 388,181.58 | 386,822.07 |

## G. Downloads 2026 T1–T7 theo app × quốc gia — Learn Japanese

| App | CN | DE | GB | HK | ID | IN | JP | KR | TH | TW | US | VN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Simeji | 0 | 0 | 0 | 3,113 | 9 | 1 | 935,040 | 9,105 | 98 | 17,700 | 0 | 4 |
| **HeyJapan** [eUp] | 0 | 6,162 | 3,580 | 4,051 | 137,741 | 6 | 4,086 | 133,840 | 16,043 | 69,207 | 41,651 | 43,053 |
| **Mazii** [eUp] | 5 | 190 | 95 | 2,077 | 215,523 | 26 | 53,806 | 2,371 | 2,937 | 34,485 | 4,405 | 59,476 |
| Teuida: Learn Languages | 0 | 42,184 | 55,488 | 1,226 | 14,557 | 6,180 | 35,918 | 3,920 | 3,273 | 2,458 | 259,349 | 7,065 |
| Todaii: Learn Japanese N5-N1 | 0 | 24 | 130 | 11,191 | 36,514 | 811 | 63,592 | 32,794 | 19,653 | 38,500 | 3,241 | 14,134 |
| MARU: Learn Japanese Hiragana | 159 | 774 | 5,185 | 9,112 | 21,756 | 28 | 4 | 38,848 | 6,674 | 48,900 | 29,941 | 237 |
| MOJisho / MOJi辞書 | 90,535 | 75 | 98 | 6,518 | 5 | 2 | 14,712 | 255 | 51 | 14,844 | 798 | 69 |
| Write It! Japanese | 0 | 6,788 | 2,260 | 211 | 100,729 | 10,556 | 1,239 | 2,290 | 5,429 | 347 | 16,348 | 5,539 |
| renshuu - Japanese learning | 0 | 13,659 | 15,555 | 830 | 22,821 | 413 | 9,014 | 4 | 3,201 | 763 | 82,428 | 1,896 |
| Lancha | 9,571 | 0 | 0 | 187 | 2 | 0 | 77,521 | 2,436 | 538 | 2,708 | 0 | 162 |
| Learn Japanese - Beginners | 0 | 3,541 | 158 | 261 | 96,143 | 0 | 1,179 | 7,299 | 4,265 | 1,650 | 613 | 4,440 |
| Shinobi: Read & Learn Japanese | 0 | 7,145 | 1,877 | 44 | 15,397 | 1 | 54,251 | 273 | 832 | 23 | 15,785 | 837 |
| Langmate | 0 | 0 | 9 | 2,220 | 3,061 | 131 | 33,757 | 14,791 | 2,881 | 4,378 | 7,944 | 184 |
| Kana - Hiragana and Katakana | 0 | 4,790 | 3,181 | 202 | 17,387 | 452 | 72 | 415 | 706 | 85 | 21,242 | 562 |
| YuSpeak: Learn Japanese/Korean | 0 | 0 | 0 | 0 | 0 | 0 | 12,764 | 20,480 | 0 | 0 | 7,623 | 13,025 |
| 회독JLPT(AD) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 53,018 | 0 | 0 | 0 | 0 |
| EPS Topik - 고용허가제 | 0 | 0 | 0 | 0 | 90 | 0 | 0 | 0 | 827 | 0 | 0 | 0 |
| EPS TOPIK - Prep Master | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 194 | 0 | 0 | 0 |
| EPS TOPIK 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 45 | 0 | 0 | 0 |
| EPS TOPIK (UBT&CBT) 2026 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Tổng category** | 123,437 | 94,564 | 94,140 | 44,735 | 763,608 | 21,688 | 1,377,589 | 391,490 | 82,945 | 246,034 | 521,502 | 164,808 |

## G2. Revenue 2026 T1–T7 theo app × quốc gia — Learn Japanese (USD)

| App | CN | DE | GB | HK | ID | IN | JP | KR | TH | TW | US | VN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Simeji | 0.00 | 0.00 | 0.00 | 744.26 | 0.00 | 0.00 | 625,149.22 | 914.56 | 9.53 | 1,264.13 | 0.00 | 0.00 |
| **HeyJapan** [eUp] | 1,978.51 | 6,316.63 | 3,462.09 | 1,903.04 | 5,146.43 | 363.54 | 5,097.72 | 53,263.71 | 926.27 | 32,053.27 | 9,135.12 | 1,578.07 |
| **Mazii** [eUp] | 537.17 | 801.16 | 415.42 | 3,540.23 | 3,339.93 | 165.80 | 48,346.19 | 3,603.08 | 1,653.78 | 25,299.01 | 1,958.29 | 7,673.14 |
| Teuida: Learn Languages | 0.00 | 41,681.62 | 51,884.04 | 2,564.36 | 2,822.14 | 1,883.80 | 44,087.67 | 3,824.27 | 2,438.28 | 3,327.52 | 516,586.32 | 4,063.80 |
| Todaii: Learn Japanese N5-N1 | 0.00 | 6,534.67 | 2,705.20 | 12,132.64 | 7,793.35 | 1,599.18 | 37,333.58 | 20,225.90 | 8,329.78 | 46,953.40 | 26,548.95 | 4,223.77 |
| MARU: Learn Japanese Hiragana | 0.00 | 234.24 | 0.00 | 7,442.14 | 670.89 | 55.71 | 155.59 | 8,950.05 | 1,500.98 | 32,794.53 | 0.00 | 330.14 |
| MOJisho / MOJi辞書 | 84,216.62 | 427.14 | 434.48 | 7,748.12 | 11.70 | 5.75 | 45,801.24 | 572.66 | 227.69 | 32,741.34 | 808.14 | 35.93 |
| Write It! Japanese | 0.00 | 2,507.32 | 980.58 | 240.21 | 733.68 | 164.86 | 1,364.78 | 3,265.05 | 1,077.37 | 1,363.79 | 2,338.91 | 732.71 |
| renshuu - Japanese learning | 0.00 | 17,127.37 | 11,559.53 | 556.69 | 1,829.35 | 151.11 | 6,506.30 | 263.51 | 317.82 | 622.61 | 149,259.27 | 1,005.49 |
| Lancha | 0.00 | 0.00 | 0.00 | 319.89 | 65.19 | 0.00 | 258,388.28 | 3,374.78 | 0.00 | 808.68 | 0.00 | 0.00 |
| Learn Japanese - Beginners | 0.00 | 155.66 | 0.00 | 9.43 | 85.01 | 0.00 | 35.57 | 57.76 | 24.28 | 287.89 | 0.00 | 0.20 |
| Shinobi: Read & Learn Japanese | 0.00 | 9,303.37 | 8,064.01 | 627.97 | 3,298.76 | 422.87 | 19,789.82 | 737.04 | 1,022.81 | 512.50 | 10,169.28 | 1,246.00 |
| Langmate | 0.00 | 6,941.77 | 1,376.96 | 2,505.63 | 1,333.24 | 780.21 | 143,710.53 | 9,940.20 | 1,732.73 | 5,904.23 | 6,264.61 | 1,178.70 |
| Kana - Hiragana and Katakana | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| YuSpeak: Learn Japanese/Korean | 0.00 | 586.24 | 901.65 | 377.91 | 129.72 | 88.42 | 9,163.10 | 27,103.62 | 304.49 | 840.37 | 7,257.31 | 884.39 |
| 회독JLPT(AD) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| EPS Topik - 고용허가제 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 22.25 | 0.00 | 0.00 | 0.00 |
| EPS TOPIK - Prep Master | 0.00 | 0.00 | 0.00 | 0.00 | 3.63 | 0.00 | 0.00 | 0.00 | 4.79 | 0.00 | 0.00 | 0.00 |
| EPS TOPIK 1 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| EPS TOPIK (UBT&CBT) 2026 | 0.00 | 0.00 | 0.00 | 0.00 | 36.70 | 0.00 | 0.00 | 0.00 | 8.03 | 0.00 | 0.00 | 0.48 |
| **Tổng category** | 88,007.47 | 117,993.89 | 104,165.55 | 45,768.29 | 34,317.78 | 6,649.61 | 1,273,858.14 | 143,325.25 | 24,789.69 | 192,593.27 | 884,880.36 | 28,634.18 |

## H. Danh sách đầy đủ app — Learn Japanese

| # | App | Tên gốc (platform) | DL toàn kỳ | Rev toàn kỳ | DL 2025 | Rev 2025 | DL 2025 T1–T7 | DL 2026 T1–T7 | Rev 2025 T1–T7 | Rev 2026 T1–T7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Simeji | Simeji (ios); Simeji Japanese keyboard+Emoji (android) | 2,799,301 | 1,793,054.67 | 1,834,231 | 1,164,972.97 | 1,191,873 | 965,070 | 709,094.99 | 628,081.70 |
| 2 | **HeyJapan** [eUp] | Learn Japanese - HeyJapan (ios); Learn Japanese: HeyJapan (android) | 1,469,453 | 406,846.99 | 1,010,033 | 285,622.59 | 705,390 | 459,420 | 175,326.86 | 121,224.40 |
| 3 | **Mazii** [eUp] | Mazii - Japanese Dictionary (android); Mazii: Japanese Dictionary (ios) | 1,272,269 | 299,139.54 | 896,873 | 201,806.34 | 576,099 | 375,396 | 126,136.91 | 97,333.20 |
| 4 | Teuida: Learn Languages | Teuida: Learn Languages (android); Teuida: Learn Languages (ios) | 1,175,921 | 1,707,249.60 | 744,303 | 1,032,085.78 | 449,887 | 431,618 | 560,306.16 | 675,163.82 |
| 5 | Todaii: Learn Japanese N5-N1 | Todaii: Learn Japanese N5-N1 (android); Todaii: Learn Japanese N5-N1 (ios) | 619,088 | 547,071.62 | 398,504 | 372,691.20 | 238,395 | 220,584 | 212,357.00 | 174,380.42 |
| 6 | MARU: Learn Japanese Hiragana | MARU: Learn Japanese Hiragana (ios) | 480,291 | 148,113.46 | 318,673 | 95,979.19 | 180,454 | 161,618 | 55,743.90 | 52,134.27 |
| 7 | MOJisho / MOJi辞書 | MOJisho: Japanese Dictionary (ios); MOJi辞書: 日语学习词典｜能力考JLPT｜翻译查单词 (android) | 468,044 | 812,327.83 | 340,082 | 639,297.02 | 205,302 | 127,962 | 408,985.51 | 173,030.81 |
| 8 | Write It! Japanese | Write It! Japanese (android); Write It! Japanese (ios) | 424,056 | 43,355.54 | 272,320 | 28,586.28 | 169,020 | 151,736 | 14,884.06 | 14,769.26 |
| 9 | renshuu - Japanese learning | renshuu - Japanese learning (android); renshuu - Japanese learning (ios) | 370,626 | 491,410.26 | 220,042 | 302,211.21 | 128,664 | 150,584 | 164,282.37 | 189,199.05 |
| 10 | Lancha | Lancha - Chat with Japanese (ios); Lancha - Japanese Chat & Live (android) | 309,029 | 696,231.44 | 215,904 | 433,274.62 | 135,644 | 93,125 | 269,611.89 | 262,956.82 |
| 11 | Learn Japanese - Beginners | Learn Japanese - Beginners (android) | 302,070 | 2,409.19 | 182,521 | 1,753.39 | 134,127 | 119,549 | 944.23 | 655.80 |
| 12 | Shinobi: Read & Learn Japanese | Shinobi: Read & Learn Japanese (android); Shinobi: Read & Learn Japanese (ios) | 191,596 | 95,655.54 | 95,131 | 40,461.11 | 34,943 | 96,465 | 10,521.37 | 55,194.43 |
| 13 | Langmate | Japanese Friends: Langmate (android); Langmate: Japanese Friends (ios) | 180,454 | 506,434.41 | 111,098 | 324,765.60 | 62,331 | 69,356 | 187,284.04 | 181,668.81 |
| 14 | Kana - Hiragana and Katakana | Kana - Hiragana and Katakana (ios) | 169,727 | 0.00 | 120,633 | 0.00 | 77,552 | 49,094 | 0.00 | 0.00 |
| 15 | YuSpeak: Learn Japanese/Korean | YuSpeak: Learn Japanese/Korean (android); YuSpeak: Learn Japanese/Korean (ios) | 163,775 | 170,274.18 | 109,883 | 122,636.96 | 64,072 | 53,892 | 75,930.92 | 47,637.22 |
| 16 | 해커스 일본어 첫걸음 - 히라가나/가타가나/단어학습 | 해커스 일본어 첫걸음 - 히라가나/가타가나/단어학습 (android); 해커스 일본어 첫걸음 - 히라가나/가타가나/단어학습 (ios) | 156,237 | 0.00 | 101,849 | 0.00 | 59,313 | 54,388 | 0.00 | 0.00 |
| 17 | 회독JLPT(AD) | 회독JLPT(AD) (android); 회독JLPT(AD) (ios) | 133,606 | 0.00 | 80,588 | 0.00 | 41,867 | 53,018 | 0.00 | 0.00 |
| 18 | Japanese Dictionary Takoboto | Japanese Dictionary Takoboto (android); Japanese Dictionary Takoboto (ios) | 115,237 | 36,602.02 | 71,581 | 26,361.88 | 39,906 | 43,656 | 15,823.85 | 10,240.14 |
| 19 | Japanese!! Learn Kana & Kanji | Japanese!! Learn Kana & Kanji (ios) | 101,600 | 17,124.37 | 81,222 | 11,677.78 | 59,784 | 20,378 | 6,716.46 | 5,446.59 |
| 20 | MOJiKana | MOJiKana: Hiragana & Katakana (ios); MOJiKana：日语五十音学习 (android) | 94,883 | 0.00 | 64,064 | 0.00 | 35,516 | 30,819 | 0.00 | 0.00 |
| 21 | Learn Japanese Speak Language | Learn Japanese Speak Language (android) | 91,878 | 4,643.07 | 65,801 | 3,267.81 | 43,472 | 26,077 | 2,018.55 | 1,375.26 |
| 22 | Learn Japanese! - Hiragana | Learn Japanese! - Hiragana (android) | 89,932 | 10,902.38 | 61,164 | 8,624.62 | 35,293 | 28,768 | 4,525.03 | 2,277.76 |
| 23 | Yomiwa - Japanese Dictionary | Yomiwa - Japanese Dictionary (android); Yomiwa - Japanese Dictionary (ios) | 74,849 | 20,781.63 | 56,412 | 14,912.68 | 34,870 | 18,437 | 10,009.42 | 5,868.95 |
| 24 | Fun! Hiragana | Fun! Hiragana (android); Fun! Hiragana (ios) | 74,444 | 11,606.06 | 47,575 | 8,011.88 | 31,058 | 26,869 | 4,808.72 | 3,594.18 |
| 25 | Learn Japanese - 11,000 Words | Learn Japanese - 11,000 Words (android) | 73,662 | 8,469.85 | 48,665 | 5,406.99 | 37,482 | 24,997 | 3,321.70 | 3,062.86 |
| 26 | Katakana Pro (Retired) | Katakana Pro (Retired) (android) | 66,026 | 179.63 | 58,907 | 179.58 | 44,520 | 7,119 | 146.19 | 0.05 |
| 27 | Wagotabi: Learn Japanese | Wagotabi: Learn Japanese (android); Wagotabi: Learn Japanese (ios) | 57,270 | 111,563.58 | 35,440 | 71,740.46 | 17,245 | 21,830 | 28,475.29 | 39,823.12 |
| 28 | Jsho - Japanese Dictionary | Jsho - Japanese Dictionary (android) | 36,096 | 0.00 | 28,434 | 0.00 | 20,864 | 7,662 | 0.00 | 0.00 |
| 29 | Japanese Dictionary - Nihongo | Japanese Dictionary - Nihongo (ios) | 33,698 | 105,524.52 | 25,871 | 77,789.01 | 17,838 | 7,827 | 46,065.11 | 27,735.51 |
| 30 | Japanese Dictionary - Easy | Japanese Dictionary - Easy (ios) | 23,918 | 37.46 | 17,780 | 0.00 | 12,089 | 6,138 | 0.00 | 37.46 |
| 31 | vietnamese japanese jdict | vietnamese japanese jdict (ios) | 20,905 | 13,019.55 | 14,869 | 9,982.85 | 8,669 | 6,036 | 6,924.11 | 3,036.70 |
| 32 | Jishokun | Jishokun (ios); Jishokun - Japanese Dictionary (android) | 11,812 | 631.39 | 8,098 | 421.36 | 5,207 | 3,714 | 277.15 | 210.03 |
| 33 | Korean Widget - Learn Korean | Korean Widget - Learn Korean (ios) | 9,861 | 0.00 | 6,032 | 0.00 | 3,065 | 3,829 | 0.00 | 0.00 |
| 34 | Learn Japanese (Beginners) | Learn Japanese (Beginners) (ios) | 9,765 | 378.77 | 7,393 | 280.98 | 4,554 | 2,372 | 88.79 | 97.79 |
| 35 | Wagotabi Lite: Learn Japanese | Wagotabi Lite: Learn Japanese (ios) | 5,875 | 0.00 | 4,219 | 0.00 | 254 | 1,656 | 0.00 | 0.00 |
| 36 | Yomu Yomu: Read&Learn Japanese | Yomu Yomu: Read&Learn Japanese (android); Yomu Yomu: Read&Learn Japanese (ios) | 5,651 | 47,971.98 | 5,639 | 34,930.81 | 1,541 | 12 | 18,756.76 | 13,041.17 |
| 37 | EPS Topik - 고용허가제 | EPS Topik - 고용허가제 (ios) | 4,776 | 196.80 | 3,859 | 174.55 | 3,476 | 917 | 34.84 | 22.25 |
| 38 | Midori (Japanese Dictionary) | Midori (Japanese Dictionary) (ios) | 4,588 | 685.72 | 3,513 | 579.10 | 2,189 | 1,075 | 349.17 | 106.62 |
| 39 | Japanese-hiragana | Japanese-hiragana (ios) | 4,085 | 0.00 | 2,376 | 0.00 | 1,256 | 1,709 | 0.00 | 0.00 |
| 40 | Japanese Dictionary | Japanese Dictionary (android) | 3,114 | 0.00 | 3,114 | 0.00 | 3,069 | 0 | 0.00 | 0.00 |
| 41 | Learn Japanese - Phrasebook | Learn Japanese - Phrasebook (ios) | 1,758 | 31,941.79 | 998 | 19,113.45 | 519 | 760 | 9,207.02 | 12,828.34 |
| 42 | EPS TOPIK - Prep Master | EPS TOPIK - Prep Master (android) | 1,325 | 141.52 | 1,131 | 133.10 | 1,044 | 194 | 93.04 | 8.42 |
| 43 | Fun! Hiragana(VPP,FamilyShare) | Fun! Hiragana(VPP,FamilyShare) (ios) | 1,300 | 6,056.67 | 867 | 4,930.23 | 515 | 433 | 2,817.87 | 1,126.44 |
| 44 | Avocards | Avocards (ios) | 1,287 | 287.78 | 1,273 | 173.34 | 17 | 14 | 66.58 | 114.44 |
| 45 | Satori Reader | Satori Reader (android); Satori Reader (ios) | 883 | 366,109.27 | 875 | 227,988.50 | 474 | 8 | 129,837.54 | 138,120.77 |
| 46 | Simeji Pro | Simeji Pro (ios) | 627 | 7,391.56 | 437 | 4,394.54 | 266 | 190 | 2,376.37 | 2,997.02 |
| 47 | Japanese Games: Infinite | Japanese Games: Infinite (android) | 182 | 1,146.18 | 63 | 809.79 | 0 | 119 | 555.40 | 336.39 |
| 48 | EPS TOPIK 1 | EPS TOPIK 1 (android) | 134 | 0.00 | 85 | 0.00 | 42 | 49 | 0.00 | 0.00 |
| 49 | BB: KPOP & Korean Learning | BB: KPOP & Korean Learning (android); BB: KPOP & Korean Learning (ios) | 1 | 24.94 | 0 | 24.94 | 0 | 1 | 24.94 | 0.00 |
| 50 | EPS TOPIK (UBT&CBT) 2026 | EPS TOPIK (UBT&CBT) 2026 (android) | 0 | 88.08 | 0 | 42.87 | 0 | 0 | 41.83 | 45.21 |

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-download-revenue-converted.md]] — Sensor Tower downloads & revenue (tổng quan)
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-update-history-learn-japanese-converted.md]] — Lịch sử cập nhật Learn Japanese
- [[Data_review_2026/03-Thi-truong/2026-10-08-sensortower-top10-update-timeline-converted.md]] — Top 10 đối thủ + timeline update (bản mới 2025-01 → 2026-09)
- [[Data_review_2026/03-Thi-truong/2026-10-07-migii-jlpt-thi-phan-9T-2026.md]] — Thị phần Migii JLPT 9T/2026
