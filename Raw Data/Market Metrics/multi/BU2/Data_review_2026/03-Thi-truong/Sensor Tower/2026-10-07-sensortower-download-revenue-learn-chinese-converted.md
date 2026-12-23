# Sensor Tower — Downloads & Revenue chi tiết: Learn Chinese (SUMMARY)

- **File gốc**: `Data_review_2026/03-Thi-truong/Sensor Tower/download_rev.csv` (Sensor Tower export)
- **Ngày convert**: 07/10/2026
- **Phạm vi thời gian**: 2025-01 → 2026-07 (dữ liệu theo tháng, 19 tháng). **Không có dữ liệu sau 2026-07** (không có T8–T9/2026).
- **Quốc gia** (12): CN (China), DE (Germany), GB (United Kingdom), HK (Hong Kong), ID (Indonesia), IN (India), JP (Japan), KR (South Korea), TH (Thailand), TW (Taiwan), US (United States), VN (Vietnam). Không có dòng tổng WW.
- **Category** (theo nhóm project trên Sensor Tower): Learn Chinese, Learn Japanese, Learn Korean
- **Số dòng gốc**: 17,378 (không có giá trị trống)
- **Loại file**: SUMMARY tổng hợp tự động bằng script `scripts/data_review_2026_sensortower_to_md.py` — mọi số liệu tính trực tiếp từ data gốc, không làm tròn tay. Quy tắc hiển thị: downloads = số nguyên (cộng dồn chính xác); revenue_usd = cộng bằng Decimal, hiển thị 2 chữ số thập phân; % (thị phần, YoY) hiển thị 2 chữ số thập phân.
- **File tổng quan**: `2026-10-07-sensortower-download-revenue-converted.md` (tổng category, thị phần, top 10, platform)
- **Phạm vi file này**: chỉ category `Learn Chinese`.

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

- Mục B: số downloads / revenue **theo tháng** của 15 app chính (top 15 theo downloads toàn kỳ + toàn bộ app eUp/Migii + tối đa 5 app có tên chứa TOPIK/EPS/JLPT/HSK…), cộng 2 platform.
- Mục G: downloads 2026 T1–T7 theo **quốc gia** cho các app chính.
- Mục H: **danh sách đầy đủ 20 app** của category với tổng theo kỳ (không bỏ app nào), kèm tên gốc theo store và platform.

## B. Downloads theo app × tháng — Learn Chinese

| App | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| English Seekho : Speaking App | 20,430 | 897,908 | 889,766 | 1,300,757 | 2,827,581 | 3,089,096 | 1,979,150 | 4,402,960 | 4,006,887 | 3,502,724 | 4,157,190 | 3,655,536 | 2,331,368 | 2,600,200 | 2,142,038 | 1,847,010 | 1,985,837 | 1,446,603 | 1,584,461 |
| SpeakX | 1,273,185 | 1,252,018 | 1,087,885 | 1,102,470 | 1,253,420 | 1,615,979 | 1,442,634 | 986,169 | 759,489 | 639,209 | 1,236,391 | 1,048,636 | 799,201 | 696,381 | 786,568 | 621,083 | 624,362 | 406,947 | 336,651 |
| TOI Breaking News App & ePaper | 164,580 | 125,917 | 167,373 | 222,267 | 301,458 | 323,732 | 548,117 | 377,299 | 338,282 | 421,248 | 156,980 | 46,432 | 180,889 | 107,335 | 79,852 | 95,718 | 73,113 | 78,684 | 157,337 |
| Tandem | 151,757 | 132,128 | 148,384 | 159,884 | 145,892 | 148,777 | 158,928 | 145,262 | 134,692 | 122,505 | 107,457 | 105,362 | 123,179 | 113,016 | 132,227 | 136,988 | 141,461 | 149,620 | 138,969 |
| Rosetta Stone Classic (2024) | 94,734 | 69,286 | 75,855 | 58,593 | 72,126 | 145,108 | 88,250 | 78,949 | 66,500 | 59,703 | 69,174 | 69,610 | 67,354 | 59,166 | 55,129 | 47,166 | 34,076 | 32,535 | 28,478 |
| 4English | 34,614 | 51,963 | 61,466 | 51,623 | 48,804 | 51,752 | 63,579 | 70,621 | 78,838 | 49,849 | 54,178 | 46,392 | 40,360 | 39,699 | 51,260 | 48,698 | 53,293 | 57,042 | 51,929 |
| Simpler: English learning app | 77,814 | 85,154 | 59,699 | 53,329 | 44,572 | 48,346 | 50,470 | 52,456 | 29,093 | 27,490 | 25,120 | 21,166 | 20,946 | 20,345 | 20,083 | 22,997 | 28,335 | 29,540 | 28,169 |
| LingQ \| Learn Languages | 24,748 | 17,826 | 21,297 | 23,331 | 32,600 | 34,648 | 73,384 | 41,491 | 30,865 | 19,825 | 19,869 | 18,877 | 18,247 | 18,719 | 17,638 | 14,448 | 19,391 | 25,180 | 19,932 |
| English Dictionary - Offline | 28,162 | 24,228 | 21,911 | 23,090 | 25,305 | 23,896 | 24,429 | 23,798 | 24,387 | 23,099 | 18,202 | 16,223 | 17,884 | 15,323 | 16,383 | 16,022 | 14,899 | 14,501 | 16,551 |
| 4You: Learn language via video | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2,385 | 6,263 | 31,532 | 76,025 | 102,165 |
| Parroto: Shadowing & Dictation | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4,330 | 7,473 | 10,378 | 6,033 | 3,774 | 2,515 | 7,283 | 6,329 | 6,055 | 13,963 | 64,077 |
| Video Subtitle Translate | 382 | 386 | 536 | 5,168 | 2,361 | 7,013 | 15,686 | 9,610 | 6,890 | 650 | 164 | 1,255 | 1,222 | 18,738 | 20,469 | 7,239 | 13,912 | 9,823 | 10,455 |
| VOA Learning English - Practic | 3,031 | 2,455 | 2,394 | 2,168 | 2,673 | 2,293 | 2,644 | 3,097 | 2,625 | 2,535 | 2,428 | 2,278 | 3,340 | 2,509 | 2,095 | 1,320 | 1,454 | 2,076 | 2,400 |
| Translate subtitles for videos | 4,001 | 3,104 | 2,834 | 2,531 | 2,137 | 2,600 | 3,940 | 2,817 | 2,839 | 2,601 | 1,619 | 2,245 | 2,059 | 1,457 | 1,642 | 632 | 1,060 | 1,553 | 703 |
| Rosetta Stone: Fluency Builder | 1,472 | 1,246 | 1,105 | 639 | 848 | 1,483 | 847 | 888 | 889 | 933 | 1,598 | 1,860 | 1,783 | 1,532 | 1,515 | 1,449 | 830 | 603 | 456 |
| **Tổng category** | 1,880,060 | 2,664,989 | 2,541,988 | 3,010,003 | 4,761,344 | 5,495,541 | 4,452,535 | 6,195,600 | 5,486,831 | 4,880,065 | 5,861,184 | 5,042,251 | 3,612,005 | 3,697,222 | 3,337,019 | 2,873,660 | 3,029,826 | 2,344,755 | 2,542,750 |

## B. Revenue (USD) theo app × tháng — Learn Chinese

Revenue hiển thị 2 chữ số thập phân.

| App | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| English Seekho : Speaking App | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| SpeakX | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.29 | 383.51 | 1,233.23 | 1,090.12 | 913.28 | 678.72 | 588.67 |
| TOI Breaking News App & ePaper | 24,996.84 | 19,626.13 | 23,219.65 | 24,145.00 | 38,138.07 | 27,131.00 | 24,522.31 | 35,865.16 | 21,997.04 | 25,364.55 | 24,327.12 | 24,381.47 | 28,512.02 | 21,476.82 | 24,692.51 | 21,150.68 | 27,847.02 | 20,859.15 | 19,054.02 |
| Tandem | 161,875.98 | 155,122.37 | 161,530.47 | 163,845.00 | 170,168.17 | 161,458.69 | 170,670.64 | 169,814.65 | 169,538.76 | 152,183.57 | 157,680.18 | 148,640.46 | 148,736.49 | 152,047.32 | 145,263.36 | 152,371.50 | 146,271.54 | 145,568.63 | 154,153.43 |
| Rosetta Stone Classic (2024) | 556,544.44 | 434,728.51 | 457,114.45 | 381,315.74 | 403,538.86 | 412,205.64 | 406,234.29 | 388,954.18 | 353,249.07 | 340,878.32 | 312,429.26 | 323,406.33 | 412,407.61 | 370,262.24 | 348,749.16 | 311,705.11 | 178,234.12 | 141,482.36 | 145,060.35 |
| 4English | 6,947.02 | 11,842.13 | 9,196.23 | 5,770.62 | 6,261.90 | 6,419.86 | 6,951.26 | 8,428.03 | 9,055.71 | 8,237.09 | 5,807.37 | 4,866.14 | 4,770.17 | 5,686.18 | 6,602.90 | 4,534.46 | 4,758.63 | 3,405.73 | 3,303.74 |
| Simpler: English learning app | 62,724.87 | 59,534.54 | 57,879.20 | 50,166.41 | 57,780.17 | 52,069.95 | 47,017.87 | 45,416.15 | 39,029.14 | 36,115.86 | 35,170.84 | 33,907.91 | 35,379.56 | 29,249.02 | 22,931.05 | 9,670.39 | 10,684.54 | 9,185.73 | 7,999.61 |
| LingQ \| Learn Languages | 112,171.53 | 101,004.06 | 108,312.06 | 96,727.10 | 109,171.76 | 125,365.19 | 139,331.38 | 138,465.45 | 118,454.10 | 112,351.89 | 118,327.72 | 119,466.98 | 151,464.47 | 108,139.58 | 131,650.13 | 115,535.35 | 119,527.59 | 142,409.28 | 152,440.86 |
| English Dictionary - Offline | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4You: Learn language via video | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 51.70 | 32.44 | 37.47 | 458.70 | 1,933.31 | 3,997.61 | 9,926.97 |
| Parroto: Shadowing & Dictation | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 108.63 | 1,046.79 | 1,946.34 | 1,644.33 | 1,711.38 | 1,914.26 | 3,670.92 |
| Video Subtitle Translate | 538.13 | 680.95 | 564.81 | 515.77 | 590.97 | 577.70 | 551.78 | 535.26 | 435.31 | 759.66 | 783.00 | 655.72 | 792.66 | 1,467.93 | 1,815.60 | 1,464.28 | 1,518.91 | 1,781.86 | 1,702.54 |
| VOA Learning English - Practic | 245.67 | 278.94 | 283.18 | 114.95 | 146.01 | 264.14 | 105.80 | 214.99 | 84.90 | 87.95 | 89.91 | 113.65 | 156.63 | 83.56 | 101.99 | 5.20 | 9.12 | 20.14 | 50.63 |
| Translate subtitles for videos | 771.19 | 436.49 | 288.75 | 289.41 | 600.98 | 585.07 | 585.98 | 737.87 | 837.75 | 922.71 | 601.34 | 512.74 | 706.95 | 769.13 | 585.08 | 246.77 | 294.01 | 183.82 | 344.77 |
| Rosetta Stone: Fluency Builder | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| **Tổng category** | 958,425.69 | 793,270.89 | 835,567.17 | 739,232.70 | 803,633.70 | 798,672.17 | 812,021.21 | 805,585.02 | 727,543.40 | 687,974.68 | 666,716.35 | 665,280.90 | 795,911.78 | 706,243.36 | 699,147.35 | 630,887.58 | 505,538.59 | 479,293.46 | 505,950.97 |

## G. Downloads 2026 T1–T7 theo app × quốc gia — Learn Chinese

| App | CN | DE | GB | HK | ID | IN | JP | KR | TH | TW | US | VN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| English Seekho : Speaking App | 0 | 0 | 0 | 0 | 0 | 13,937,517 | 0 | 0 | 0 | 0 | 0 | 0 |
| SpeakX | 0 | 0 | 820 | 6 | 0 | 4,270,367 | 0 | 0 | 0 | 0 | 0 | 0 |
| TOI Breaking News App & ePaper | 0 | 474 | 3,221 | 180 | 164 | 754,899 | 339 | 134 | 187 | 16 | 13,272 | 42 |
| Tandem | 194,284 | 112,667 | 29,830 | 17,594 | 204,796 | 0 | 58,652 | 41,956 | 36,393 | 26,542 | 185,185 | 27,561 |
| Rosetta Stone Classic (2024) | 716 | 36,230 | 22,580 | 1,063 | 310 | 36 | 344 | 54 | 5,523 | 223 | 256,754 | 71 |
| 4English | 0 | 0 | 0 | 5 | 4,705 | 1 | 0 | 0 | 242 | 19 | 0 | 337,309 |
| Simpler: English learning app | 0 | 5,769 | 4,291 | 278 | 39,649 | 870 | 21,348 | 10,959 | 1,814 | 200 | 25,636 | 59,601 |
| LingQ \| Learn Languages | 0 | 26,184 | 14,495 | 2,126 | 206 | 33 | 10,987 | 2,129 | 396 | 5,962 | 69,287 | 1,750 |
| English Dictionary - Offline | 0 | 4,099 | 6,855 | 1,065 | 5,639 | 68,010 | 1,834 | 1,602 | 1,545 | 1,032 | 17,294 | 2,588 |
| 4You: Learn language via video | 0 | 287 | 0 | 4 | 0 | 0 | 1,507 | 1,133 | 123 | 604 | 0 | 214,712 |
| Parroto: Shadowing & Dictation | 0 | 0 | 279 | 3,724 | 17,030 | 0 | 503 | 45 | 12,902 | 7,181 | 0 | 62,332 |
| Video Subtitle Translate | 0 | 0 | 0 | 26 | 80,787 | 0 | 3 | 7 | 302 | 26 | 0 | 707 |
| VOA Learning English - Practic | 0 | 0 | 0 | 296 | 0 | 0 | 5,493 | 4,327 | 18 | 994 | 0 | 4,066 |
| Translate subtitles for videos | 0 | 900 | 12 | 132 | 7,685 | 146 | 0 | 16 | 157 | 58 | 0 | 0 |
| Rosetta Stone: Fluency Builder | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 30 | 8,136 | 0 |
| **Tổng category** | 195,000 | 186,613 | 82,385 | 26,527 | 360,977 | 19,031,879 | 101,013 | 63,645 | 59,751 | 42,945 | 575,564 | 710,938 |

## G2. Revenue 2026 T1–T7 theo app × quốc gia — Learn Chinese (USD)

| App | CN | DE | GB | HK | ID | IN | JP | KR | TH | TW | US | VN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| English Seekho : Speaking App | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| SpeakX | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 4,877.75 | 0.00 | 0.00 | 10.07 | 0.00 | 0.00 | 0.00 |
| TOI Breaking News App & ePaper | 0.00 | 2,676.09 | 9,426.72 | 802.35 | 1,874.64 | 110,791.62 | 1,767.06 | 504.56 | 513.55 | 69.30 | 34,658.45 | 507.88 |
| Tandem | 166,777.75 | 195,820.53 | 66,751.14 | 8,152.62 | 21,683.53 | 0.00 | 139,675.00 | 76,255.30 | 9,336.88 | 36,738.32 | 313,645.96 | 9,575.24 |
| Rosetta Stone Classic (2024) | 57,662.24 | 88,219.25 | 97,062.02 | 3,171.68 | 2,785.92 | 2,594.09 | 15,916.50 | 11,992.73 | 9,477.24 | 3,006.33 | 1,613,507.87 | 2,505.08 |
| 4English | 0.00 | 33.93 | 0.00 | 2.40 | 712.21 | 2.14 | 195.07 | 246.61 | 757.10 | 144.60 | 0.00 | 30,967.75 |
| Simpler: English learning app | 2,612.92 | 4,245.42 | 662.13 | 525.37 | 6,335.21 | 30.77 | 40,506.81 | 8,180.35 | 909.89 | 2,347.27 | 47,267.98 | 11,475.78 |
| LingQ \| Learn Languages | 28,415.87 | 93,071.69 | 85,198.73 | 6,766.76 | 3,356.88 | 2,420.90 | 58,671.87 | 13,535.22 | 3,560.89 | 25,872.55 | 595,025.29 | 5,270.61 |
| English Dictionary - Offline | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4You: Learn language via video | 0.00 | 0.00 | 0.00 | 0.00 | 6.59 | 16.78 | 325.00 | 1,072.69 | 94.44 | 675.50 | 0.00 | 14,247.20 |
| Parroto: Shadowing & Dictation | 0.00 | 6.68 | 0.00 | 236.69 | 422.96 | 57.37 | 196.54 | 65.26 | 582.84 | 559.59 | 0.00 | 9,914.72 |
| Video Subtitle Translate | 0.00 | 285.40 | 15.08 | 200.79 | 7,734.87 | 44.48 | 558.01 | 566.53 | 672.34 | 248.89 | 70.71 | 146.68 |
| VOA Learning English - Practic | 0.00 | 0.00 | 0.00 | 0.00 | 10.59 | 0.00 | 14.96 | 233.20 | 0.27 | 167.15 | 0.00 | 1.10 |
| Translate subtitles for videos | 0.00 | 915.42 | 197.66 | 11.47 | 311.89 | 61.45 | 311.41 | 779.89 | 49.54 | 431.34 | 44.49 | 15.97 |
| Rosetta Stone: Fluency Builder | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| **Tổng category** | 262,471.52 | 394,578.14 | 277,010.58 | 22,128.33 | 46,486.92 | 121,384.24 | 263,881.02 | 115,303.52 | 27,073.88 | 71,301.48 | 2,635,259.50 | 86,093.96 |

## H. Danh sách đầy đủ app — Learn Chinese

| # | App | Tên gốc (platform) | DL toàn kỳ | Rev toàn kỳ | DL 2025 | Rev 2025 | DL 2025 T1–T7 | DL 2026 T1–T7 | Rev 2025 T1–T7 | Rev 2026 T1–T7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | English Seekho : Speaking App | English Seekho : Speaking App (android) | 44,667,502 | 0.00 | 30,729,985 | 0.00 | 11,004,688 | 13,937,517 | 0.00 | 0.00 |
| 2 | SpeakX | SpeakX: English Listening App (android); SpeakX: English Speaking App (ios) | 17,968,678 | 4,887.82 | 13,697,485 | 0.00 | 9,027,591 | 4,271,193 | 0.00 | 4,887.82 |
| 3 | TOI Breaking News App & ePaper | TOI Breaking News App & ePaper (android); TOI Breaking News App & ePaper (ios) | 3,966,613 | 477,306.56 | 3,193,685 | 313,714.34 | 1,853,444 | 772,928 | 181,779.00 | 163,592.22 |
| 4 | Tandem | Tandem: Language exchange (android); Tandem: Practice Languages (ios) | 2,596,488 | 2,986,941.21 | 1,661,028 | 1,942,528.94 | 1,045,750 | 935,460 | 1,144,671.32 | 1,044,412.27 |
| 5 | Rosetta Stone Classic (2024) | Rosetta Stone Classic (2024) (android); Rosetta Stone Classic (2024) (ios) | 1,271,792 | 6,678,500.04 | 947,888 | 4,770,599.09 | 603,952 | 323,904 | 3,051,681.93 | 1,907,900.95 |
| 6 | 4English | 4English - Learn English (ios); 4English - Learn English Daily (android) | 1,005,960 | 122,845.17 | 663,679 | 89,783.36 | 363,801 | 342,281 | 53,389.02 | 33,061.81 |
| 7 | Simpler: English learning app | Simpler: English learning app (android); Simpler: English learning app (ios) | 745,124 | 701,912.81 | 574,709 | 576,812.91 | 419,384 | 170,415 | 387,173.01 | 125,099.90 |
| 8 | LingQ \| Learn Languages | LingQ \| Learn Languages (android); LingQ \| Learn Languages (ios) | 492,316 | 2,320,316.48 | 358,761 | 1,399,149.22 | 227,834 | 133,555 | 792,083.08 | 921,167.26 |
| 9 | English Dictionary - Offline | English Dictionary - Offline (android) | 388,293 | 0.00 | 276,730 | 0.00 | 171,021 | 111,563 | 0.00 | 0.00 |
| 10 | 4You: Learn language via video | 4You: Learn language via video (android); 4You: Learn language via video (ios) | 218,370 | 16,438.20 | 0 | 0.00 | 0 | 218,370 | 0.00 | 16,438.20 |
| 11 | Parroto: Shadowing & Dictation | Parroto: Shadowing & Dictation (android); Parroto: Shadowing & Dictation (ios) | 132,210 | 12,042.65 | 28,214 | 0.00 | 0 | 103,996 | 0.00 | 12,042.65 |
| 12 | Video Subtitle Translate | Video Subtitle Translate (android) | 131,959 | 17,732.84 | 50,101 | 7,189.06 | 31,532 | 81,858 | 4,020.11 | 10,543.78 |
| 13 | VOA Learning English - Practic | VOA Learning English - Practic (android) | 45,815 | 2,457.36 | 30,621 | 2,030.09 | 17,658 | 15,194 | 1,438.69 | 427.27 |
| 14 | Translate subtitles for videos | Translate subtitles for videos (android) | 42,374 | 10,300.81 | 33,268 | 7,170.28 | 21,147 | 9,106 | 3,557.87 | 3,130.53 |
| 15 | Rosetta Stone: Fluency Builder | Rosetta Stone: Fluency Builder (android); Rosetta Stone: Fluency Builder (ios) | 21,976 | 0.00 | 13,808 | 0.00 | 7,640 | 8,168 | 0.00 | 0.00 |
| 16 | Learn American English Podcast | Learn American English Podcast (ios) | 10,994 | 819.08 | 9,359 | 700.46 | 8,023 | 1,635 | 371.41 | 118.62 |
| 17 | FluentU | FluentU: Learn Language Videos (ios); FluentU: Learn Language videos (android) | 3,101 | 263,759.13 | 3,069 | 184,240.43 | 2,995 | 32 | 120,655.01 | 79,518.70 |
| 18 | Video Translate: Subtitles | Video Translate: Subtitles (ios) | 57 | 596.20 | 0 | 0.00 | 0 | 57 | 0.00 | 596.20 |
| 19 | SubTune: Dual Subtitles | SubTune: Dual Subtitles (ios) | 6 | 30.18 | 1 | 5.70 | 0 | 5 | 3.08 | 24.48 |
| 20 | LingoTok: Learn English Videos | LingoTok: Learn English Videos (ios) | 0 | 10.43 | 0 | 0.00 | 0 | 0 | 0.00 | 10.43 |

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[strategy/migii-hsk-strategy-2026.md]] — Chiến lược Migii HSK 2026
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-download-revenue-converted.md]] — Sensor Tower downloads & revenue (tổng quan)
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-update-history-learn-chinese-converted.md]] — Lịch sử cập nhật Learn Chinese
- [[Data_review_2026/03-Thi-truong/2026-10-08-sensortower-top10-update-timeline-converted.md]] — Top 10 đối thủ + timeline update (bản mới 2025-01 → 2026-09)
