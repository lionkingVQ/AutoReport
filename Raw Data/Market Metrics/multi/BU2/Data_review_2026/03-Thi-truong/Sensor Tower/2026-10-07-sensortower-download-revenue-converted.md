# Sensor Tower — Downloads & Revenue đối thủ (SUMMARY, 2025-01 → 2026-07)

- **File gốc**: `Data_review_2026/03-Thi-truong/Sensor Tower/download_rev.csv` (Sensor Tower export)
- **Ngày convert**: 07/10/2026
- **Phạm vi thời gian**: 2025-01 → 2026-07 (dữ liệu theo tháng, 19 tháng). **Không có dữ liệu sau 2026-07** (không có T8–T9/2026).
- **Quốc gia** (12): CN (China), DE (Germany), GB (United Kingdom), HK (Hong Kong), ID (Indonesia), IN (India), JP (Japan), KR (South Korea), TH (Thailand), TW (Taiwan), US (United States), VN (Vietnam). Không có dòng tổng WW.
- **Category** (theo nhóm project trên Sensor Tower): Learn Chinese, Learn Japanese, Learn Korean
- **Số dòng gốc**: 17,378 (không có giá trị trống)
- **Loại file**: SUMMARY tổng hợp tự động bằng script `scripts/data_review_2026_sensortower_to_md.py` — mọi số liệu tính trực tiếp từ data gốc, không làm tròn tay. Quy tắc hiển thị: downloads = số nguyên (cộng dồn chính xác); revenue_usd = cộng bằng Decimal, hiển thị 2 chữ số thập phân; % (thị phần, YoY) hiển thị 2 chữ số thập phân.
- **File con chi tiết theo category** (pivot app × tháng, app × quốc gia, danh sách đầy đủ app): `2026-10-07-sensortower-download-revenue-learn-chinese-converted.md`, `2026-10-07-sensortower-download-revenue-learn-japanese-converted.md`, `2026-10-07-sensortower-download-revenue-learn-korean-converted.md`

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

File này trả lời được:
1. Quy mô (downloads, revenue) của từng category theo năm / quý / tháng, tăng trưởng 2026 T1–T7 so với cùng kỳ 2025 T1–T7.
2. Thị phần (trong tập app được track) của Migii TOPIK và các app eUp (Mazii, HeyJapan, HeyKorea) theo category và theo từng quốc gia; thứ hạng của app eUp trong từng quốc gia.
3. Top 10 app theo downloads và theo revenue mỗi category, YoY cùng kỳ.
4. Cơ cấu iOS / Android theo category và theo app eUp.
5. Quy mô thị trường theo quốc gia × category.
→ Cần số theo **app × tháng** hoặc **app × quốc gia** hoặc danh sách **đầy đủ mọi app**: mở file con theo category.

## Vấn đề data phát hiện

- **Không có Migii JLPT và Migii HSK** trong file: app Migii duy nhất là `Migii TOPIK 1-6 & EPS TOPIK` (category Learn Korean). Category Learn Chinese không có app nào của eUp (không có HeyChina/Migii HSK) → không tính được thị phần eUp cho HSK.
- **Data chỉ đến 2026-07** (không có T8–T9/2026). Mọi so sánh năm dùng cùng kỳ T1–T7.
- **Category là nhóm project tự đặt trên Sensor Tower, không khớp nội dung app**: `Learn Chinese` gần như toàn app học **tiếng Anh** / dịch phụ đề / tin tức (English Seekho, SpeakX, TOI Breaking News, Rosetta Stone…), không có app học tiếng Trung/HSK; `Learn Japanese` chứa app EPS TOPIK, Korean Widget, BB: KPOP; `Learn Korean` chứa `Learn Japanese - Drops`, `Ling - Learn Polish/Malayalam`, `Tobo: Learn Polish/Spanish/Turkish Vocabulary`. Cần thận trọng khi gọi tổng category là "thị trường học tiếng X".
- Cùng 1 app có tên khác nhau giữa iOS và Android (Mazii, HeyJapan, Simeji, Tandem, Lancha, Langmate, MOJi, 4English, FluentU, SpeakX, Lingory, KOKOA, Jishokun, HowToStudyKorean) → đã gộp bằng alias (xem Quy ước).
- 21 app có revenue = 0 suốt kỳ (ví dụ English Seekho, Kana - Hiragana and Katakana, 해커스 일본어, 회독JLPT) — có thể là app không có IAP hoặc Sensor Tower không ước tính được.
- Số khóa trùng (country, date, platform, project_id, category): 0 → không có dòng trùng.
- Coverage không đều: nhiều app chỉ có data ở một số quốc gia/tháng (ví dụ Migii TOPIK có 1 dòng US, 10 dòng GB) — tháng/quốc gia không có dòng được hiểu là không có data (không phải 0 chắc chắn).
- Tên app `Video Subtitle Translate` (android) ứng với 2 project_id khác nhau (com.liba.subtitle, com.mg.subtitle.google) → bị cộng chung khi pivot theo tên.

## A. Tổng downloads & revenue theo category

### A1. Theo năm và cùng kỳ

| Category | DL 2025 (cả năm) | Rev 2025 (cả năm, USD) | DL 2025 T1–T7 | DL 2026 T1–T7 | YoY DL | Rev 2025 T1–T7 | Rev 2026 T1–T7 | YoY Rev |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Learn Chinese | 52,272,391 | 9,293,923.88 | 24,806,460 | 21,437,237 | -13.58% | 5,740,823.53 | 4,322,973.09 | -24.70% |
| Learn Japanese | 7,780,425 | 5,578,097.36 | 4,921,027 | 3,926,540 | -20.21% | 3,264,771.94 | 2,944,983.48 | -9.80% |
| Learn Korean | 1,794,738 | 542,511.61 | 1,151,496 | 883,811 | -23.25% | 314,013.27 | 215,428.24 | -31.40% |
| **Tổng 3 category** | 61,847,554 | 15,414,532.85 | 30,878,983 | 26,247,588 | -15.00% | 9,319,608.74 | 7,483,384.81 | -19.70% |

### A2. Theo quý

| Category / chỉ số | 2025-Q1 | 2025-Q2 | 2025-Q3 | 2025-Q4 | 2026-Q1 | 2026-Q2 | 2026-Q3* |
|---|---:|---:|---:|---:|---:|---:|---:|
| Learn Chinese — DL | 7,087,037 | 13,266,888 | 16,134,966 | 15,783,500 | 10,646,246 | 8,248,241 | 2,542,750 |
| Learn Chinese — Rev (USD) | 2,587,263.75 | 2,341,538.57 | 2,345,149.63 | 2,019,971.93 | 2,201,302.49 | 1,615,719.63 | 505,950.97 |
| Learn Japanese — DL | 2,223,737 | 1,984,036 | 1,947,442 | 1,625,210 | 1,690,099 | 1,685,844 | 550,597 |
| Learn Japanese — Rev (USD) | 1,463,001.65 | 1,327,948.00 | 1,412,650.25 | 1,374,497.46 | 1,401,563.49 | 1,156,597.92 | 386,822.07 |
| Learn Korean — DL | 497,498 | 450,977 | 502,459 | 343,804 | 317,034 | 437,909 | 128,868 |
| Learn Korean — Rev (USD) | 136,791.22 | 130,672.60 | 144,955.29 | 130,092.50 | 123,714.69 | 65,946.49 | 25,767.06 |

\* 2026-Q3 chỉ gồm T7/2026.

### A3. Theo tháng

| Tháng | Learn Chinese DL | Learn Chinese Rev | Learn Japanese DL | Learn Japanese Rev | Learn Korean DL | Learn Korean Rev |
|---|---:|---:|---:|---:|---:|---:|
| 2025-01 | 1,880,060 | 958,425.69 | 812,864 | 536,216.64 | 163,550 | 48,692.64 |
| 2025-02 | 2,664,989 | 793,270.89 | 664,357 | 422,498.24 | 154,891 | 43,600.28 |
| 2025-03 | 2,541,988 | 835,567.17 | 746,516 | 504,286.77 | 179,057 | 44,498.30 |
| 2025-04 | 3,010,003 | 739,232.70 | 679,602 | 463,585.54 | 147,810 | 40,377.76 |
| 2025-05 | 4,761,344 | 803,633.70 | 690,944 | 439,230.77 | 150,520 | 43,964.70 |
| 2025-06 | 5,495,541 | 798,672.17 | 613,490 | 425,131.69 | 152,647 | 46,330.14 |
| 2025-07 | 4,452,535 | 812,021.21 | 713,254 | 473,822.29 | 203,021 | 46,549.45 |
| 2025-08 | 6,195,600 | 805,585.02 | 636,919 | 482,466.80 | 161,579 | 51,865.17 |
| 2025-09 | 5,486,831 | 727,543.40 | 597,269 | 456,361.16 | 137,859 | 46,540.67 |
| 2025-10 | 4,880,065 | 687,974.68 | 567,106 | 438,606.57 | 113,673 | 43,287.18 |
| 2025-11 | 5,861,184 | 666,716.35 | 523,752 | 451,933.42 | 109,765 | 41,372.69 |
| 2025-12 | 5,042,251 | 665,280.90 | 534,352 | 483,957.47 | 120,366 | 45,432.63 |
| 2026-01 | 3,612,005 | 795,911.78 | 645,693 | 590,629.45 | 114,609 | 49,113.57 |
| 2026-02 | 3,697,222 | 706,243.36 | 491,535 | 397,171.42 | 84,689 | 40,434.89 |
| 2026-03 | 3,337,019 | 699,147.35 | 552,871 | 413,762.62 | 117,736 | 34,166.23 |
| 2026-04 | 2,873,660 | 630,887.58 | 575,027 | 392,115.77 | 115,972 | 21,011.16 |
| 2026-05 | 3,029,826 | 505,538.59 | 556,569 | 376,300.57 | 153,979 | 19,522.78 |
| 2026-06 | 2,344,755 | 479,293.46 | 554,248 | 388,181.58 | 167,958 | 25,412.55 |
| 2026-07 | 2,542,750 | 505,950.97 | 550,597 | 386,822.07 | 128,868 | 25,767.06 |

## C. Thị phần Migii / eUp vs đối thủ

### C1. Theo category (toàn bộ quốc gia)

| Category | App | DL 2026 T1–T7 | YoY DL | Share DL 2025 T1–T7 | Share DL 2026 T1–T7 | Hạng DL 2026 T1–T7 | Rev 2026 T1–T7 (USD) | Share Rev 2025 T1–T7 | Share Rev 2026 T1–T7 (hạng) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Learn Chinese | — (không có app eUp/Migii trong data) |  |  |  |  |  |  |  |  |
| Learn Japanese | **HeyJapan** [eUp] | 459,420 | -34.87% | 14.33% | 11.70% | #2/50 | 121,224.40 | 5.37% | 4.12% (#9/50) |
| Learn Japanese | **Mazii** [eUp] | 375,396 | -34.84% | 11.71% | 9.56% | #4/50 | 97,333.20 | 3.86% | 3.31% (#10/50) |
| Learn Japanese | Tổng eUp | 834,816 | -34.86% | 26.04% | 21.26% |  | 218,557.60 | 9.23% | 7.42% |
| Learn Korean | **HeyKorea** [eUp] | 213,885 | -17.46% | 22.50% | 24.20% | #1/59 | 22,554.86 | 10.31% | 10.47% (#3/59) |
| Learn Korean | **Migii TOPIK** [Migii] | 101,311 | -11.12% | 9.90% | 11.46% | #4/59 | 21,681.94 | 8.29% | 10.06% (#4/59) |
| Learn Korean | Tổng eUp | 315,196 | -15.52% | 32.40% | 35.66% |  | 44,236.80 | 18.60% | 20.53% |

### C2. Theo quốc gia — 2026 T1–T7 so với 2025 T1–T7

Hạng = thứ hạng downloads của app trong (category × quốc gia) kỳ hiện tại, trên số app có data ở quốc gia đó. `—` = app không có data ở quốc gia đó.

#### Learn Japanese — **HeyJapan** [eUp]

| QG | Tổng DL category 2026 T1–T7 | DL app 2025 T1–T7 | DL app 2026 T1–T7 | Share DL 2025 T1–T7 | Share DL 2026 T1–T7 | Hạng DL | Rev app 2026 T1–T7 | Share Rev 2026 T1–T7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CN | 123,437 | 0 | 0 | 0.00% | 0.00% | #9/9 | 1,978.51 | 2.25% |
| DE | 94,564 | 14,545 | 6,162 | 12.76% | 6.52% | #5/32 | 6,316.63 | 5.35% |
| GB | 94,140 | 6,902 | 3,580 | 6.45% | 3.80% | #4/30 | 3,462.09 | 3.32% |
| HK | 44,735 | 7,636 | 4,051 | 11.78% | 9.06% | #4/32 | 1,903.04 | 4.16% |
| ID | 763,608 | 203,711 | 137,741 | 21.08% | 18.04% | #2/41 | 5,146.43 | 15.00% |
| IN | 21,688 | 15,277 | 6 | 65.41% | 0.03% | #20/27 | 363.54 | 5.47% |
| JP | 1,377,589 | 7,142 | 4,086 | 0.44% | 0.30% | #15/39 | 5,097.72 | 0.40% |
| KR | 391,490 | 207,027 | 133,840 | 41.48% | 34.19% | #1/39 | 53,263.71 | 37.16% |
| TH | 82,945 | 40,492 | 16,043 | 29.79% | 19.34% | #2/41 | 926.27 | 3.74% |
| TW | 246,034 | 62,976 | 69,207 | 21.96% | 28.13% | #1/35 | 32,053.27 | 16.64% |
| US | 521,502 | 55,147 | 41,651 | 8.59% | 7.99% | #3/28 | 9,135.12 | 1.03% |
| VN | 164,808 | 84,535 | 43,053 | 31.36% | 26.12% | #2/36 | 1,578.07 | 5.51% |

#### Learn Japanese — **Mazii** [eUp]

| QG | Tổng DL category 2026 T1–T7 | DL app 2025 T1–T7 | DL app 2026 T1–T7 | Share DL 2025 T1–T7 | Share DL 2026 T1–T7 | Hạng DL | Rev app 2026 T1–T7 | Share Rev 2026 T1–T7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CN | 123,437 | 0 | 5 | 0.00% | 0.00% | #7/9 | 537.17 | 0.61% |
| DE | 94,564 | 510 | 190 | 0.45% | 0.20% | #15/32 | 801.16 | 0.68% |
| GB | 94,140 | 372 | 95 | 0.35% | 0.10% | #17/30 | 415.42 | 0.40% |
| HK | 44,735 | 8,762 | 2,077 | 13.51% | 4.64% | #7/32 | 3,540.23 | 7.74% |
| ID | 763,608 | 273,537 | 215,523 | 28.31% | 28.22% | #1/41 | 3,339.93 | 9.73% |
| IN | 21,688 | 1 | 26 | 0.00% | 0.12% | #16/27 | 165.80 | 2.49% |
| JP | 1,377,589 | 94,677 | 53,806 | 5.80% | 3.91% | #5/39 | 48,346.19 | 3.80% |
| KR | 391,490 | 6,628 | 2,371 | 1.33% | 0.61% | #13/39 | 3,603.08 | 2.51% |
| TH | 82,945 | 5,229 | 2,937 | 3.85% | 3.54% | #9/41 | 1,653.78 | 6.67% |
| TW | 246,034 | 67,993 | 34,485 | 23.71% | 14.02% | #4/35 | 25,299.01 | 13.14% |
| US | 521,502 | 18,514 | 4,405 | 2.88% | 0.84% | #12/28 | 1,958.29 | 0.22% |
| VN | 164,808 | 99,876 | 59,476 | 37.06% | 36.09% | #1/36 | 7,673.14 | 26.80% |

#### Learn Korean — **HeyKorea** [eUp]

| QG | Tổng DL category 2026 T1–T7 | DL app 2025 T1–T7 | DL app 2026 T1–T7 | Share DL 2025 T1–T7 | Share DL 2026 T1–T7 | Hạng DL | Rev app 2026 T1–T7 | Share Rev 2026 T1–T7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CN | 8,740 | 0 | 8,734 | 0.00% | 99.93% | #1/6 | 1,075.14 | 10.18% |
| DE | 39,919 | 13,384 | 7,165 | 17.28% | 17.95% | #2/28 | 3,389.65 | 10.02% |
| GB | 17,426 | 5,224 | 2,003 | 14.93% | 11.49% | #5/24 | 613.46 | 2.00% |
| HK | 8,438 | 2,666 | 2,421 | 30.34% | 28.69% | #1/33 | 1,095.62 | 13.07% |
| ID | 186,994 | 16,111 | 14,619 | 4.79% | 7.82% | #5/37 | 251.74 | 4.29% |
| IN | 139,046 | 1,066 | 1,632 | 1.29% | 1.17% | #5/23 | 80.31 | 5.86% |
| JP | 22,944 | 6,599 | 6,716 | 32.83% | 29.27% | #1/22 | 1,522.30 | 7.88% |
| KR | 36,038 | 1,261 | 20 | 4.77% | 0.06% | #16/31 | 1,179.23 | 5.43% |
| TH | 38,535 | 1,142 | 1,139 | 2.63% | 2.96% | #10/36 | 138.04 | 0.89% |
| TW | 49,298 | 17,271 | 16,081 | 38.48% | 32.62% | #1/30 | 6,147.51 | 24.52% |
| US | 50,338 | 28,038 | 14,458 | 26.95% | 28.72% | #2/18 | 2,247.51 | 8.37% |
| VN | 286,095 | 166,352 | 138,897 | 44.64% | 48.55% | #1/34 | 4,814.35 | 29.55% |

#### Learn Korean — **Migii TOPIK** [Migii]

| QG | Tổng DL category 2026 T1–T7 | DL app 2025 T1–T7 | DL app 2026 T1–T7 | Share DL 2025 T1–T7 | Share DL 2026 T1–T7 | Hạng DL | Rev app 2026 T1–T7 | Share Rev 2026 T1–T7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CN | 8,740 | — | — | — | — | — | — | — |
| DE | 39,919 | 0 | 0 | 0.00% | 0.00% | #20/28 | 517.98 | 1.53% |
| GB | 17,426 | 0 | 0 | 0.00% | 0.00% | #17/24 | 205.80 | 0.67% |
| HK | 8,438 | 98 | 1,483 | 1.12% | 17.58% | #3/33 | 1,473.15 | 17.58% |
| ID | 186,994 | 3,479 | 1,912 | 1.03% | 1.02% | #12/37 | 346.24 | 5.91% |
| IN | 139,046 | 2 | 0 | 0.00% | 0.00% | #18/23 | 117.20 | 8.55% |
| JP | 22,944 | 0 | 0 | 0.00% | 0.00% | #14/22 | 1,029.95 | 5.33% |
| KR | 36,038 | 7,844 | 9,680 | 29.64% | 26.86% | #2/31 | 5,969.82 | 27.51% |
| TH | 38,535 | 152 | 6,136 | 0.35% | 15.92% | #2/36 | 1,008.61 | 6.49% |
| TW | 49,298 | 328 | 10,244 | 0.73% | 20.78% | #2/30 | 5,581.35 | 22.26% |
| US | 50,338 | 0 | 0 | 0.00% | 0.00% | #13/18 | 35.70 | 0.13% |
| VN | 286,095 | 102,079 | 71,856 | 27.40% | 25.12% | #2/34 | 5,396.14 | 33.12% |

## D. Top 10 app theo category — 2026 T1–T7 vs 2025 T1–T7

### Learn Chinese — xếp theo downloads

| Hạng | App | DL 2025 T1–T7 | DL 2026 T1–T7 | YoY DL | Share DL | Rev 2025 T1–T7 | Rev 2026 T1–T7 | YoY Rev | Share Rev |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| #1 | English Seekho : Speaking App | 11,004,688 | 13,937,517 | 26.65% | 65.02% | 0.00 | 0.00 | n/a | 0.00% |
| #2 | SpeakX | 9,027,591 | 4,271,193 | -52.69% | 19.92% | 0.00 | 4,887.82 | n/a | 0.11% |
| #3 | Tandem | 1,045,750 | 935,460 | -10.55% | 4.36% | 1,144,671.32 | 1,044,412.27 | -8.76% | 24.16% |
| #4 | TOI Breaking News App & ePaper | 1,853,444 | 772,928 | -58.30% | 3.61% | 181,779.00 | 163,592.22 | -10.00% | 3.78% |
| #5 | 4English | 363,801 | 342,281 | -5.92% | 1.60% | 53,389.02 | 33,061.81 | -38.07% | 0.76% |
| #6 | Rosetta Stone Classic (2024) | 603,952 | 323,904 | -46.37% | 1.51% | 3,051,681.93 | 1,907,900.95 | -37.48% | 44.13% |
| #7 | 4You: Learn language via video | 0 | 218,370 | n/a | 1.02% | 0.00 | 16,438.20 | n/a | 0.38% |
| #8 | Simpler: English learning app | 419,384 | 170,415 | -59.37% | 0.79% | 387,173.01 | 125,099.90 | -67.69% | 2.89% |
| #9 | LingQ \| Learn Languages | 227,834 | 133,555 | -41.38% | 0.62% | 792,083.08 | 921,167.26 | 16.30% | 21.31% |
| #10 | English Dictionary - Offline | 171,021 | 111,563 | -34.77% | 0.52% | 0.00 | 0.00 | n/a | 0.00% |

### Learn Chinese — xếp theo revenue

| Hạng | App | DL 2025 T1–T7 | DL 2026 T1–T7 | YoY DL | Share DL | Rev 2025 T1–T7 | Rev 2026 T1–T7 | YoY Rev | Share Rev |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| #1 | Rosetta Stone Classic (2024) | 603,952 | 323,904 | -46.37% | 1.51% | 3,051,681.93 | 1,907,900.95 | -37.48% | 44.13% |
| #2 | Tandem | 1,045,750 | 935,460 | -10.55% | 4.36% | 1,144,671.32 | 1,044,412.27 | -8.76% | 24.16% |
| #3 | LingQ \| Learn Languages | 227,834 | 133,555 | -41.38% | 0.62% | 792,083.08 | 921,167.26 | 16.30% | 21.31% |
| #4 | TOI Breaking News App & ePaper | 1,853,444 | 772,928 | -58.30% | 3.61% | 181,779.00 | 163,592.22 | -10.00% | 3.78% |
| #5 | Simpler: English learning app | 419,384 | 170,415 | -59.37% | 0.79% | 387,173.01 | 125,099.90 | -67.69% | 2.89% |
| #6 | FluentU | 2,995 | 32 | -98.93% | 0.00% | 120,655.01 | 79,518.70 | -34.09% | 1.84% |
| #7 | 4English | 363,801 | 342,281 | -5.92% | 1.60% | 53,389.02 | 33,061.81 | -38.07% | 0.76% |
| #8 | 4You: Learn language via video | 0 | 218,370 | n/a | 1.02% | 0.00 | 16,438.20 | n/a | 0.38% |
| #9 | Parroto: Shadowing & Dictation | 0 | 103,996 | n/a | 0.49% | 0.00 | 12,042.65 | n/a | 0.28% |
| #10 | Video Subtitle Translate | 31,532 | 81,858 | 159.60% | 0.38% | 4,020.11 | 10,543.78 | 162.28% | 0.24% |

### Learn Japanese — xếp theo downloads

| Hạng | App | DL 2025 T1–T7 | DL 2026 T1–T7 | YoY DL | Share DL | Rev 2025 T1–T7 | Rev 2026 T1–T7 | YoY Rev | Share Rev |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| #1 | Simeji | 1,191,873 | 965,070 | -19.03% | 24.58% | 709,094.99 | 628,081.70 | -11.42% | 21.33% |
| #2 | **HeyJapan** [eUp] | 705,390 | 459,420 | -34.87% | 11.70% | 175,326.86 | 121,224.40 | -30.86% | 4.12% |
| #3 | Teuida: Learn Languages | 449,887 | 431,618 | -4.06% | 10.99% | 560,306.16 | 675,163.82 | 20.50% | 22.93% |
| #4 | **Mazii** [eUp] | 576,099 | 375,396 | -34.84% | 9.56% | 126,136.91 | 97,333.20 | -22.84% | 3.31% |
| #5 | Todaii: Learn Japanese N5-N1 | 238,395 | 220,584 | -7.47% | 5.62% | 212,357.00 | 174,380.42 | -17.88% | 5.92% |
| #6 | MARU: Learn Japanese Hiragana | 180,454 | 161,618 | -10.44% | 4.12% | 55,743.90 | 52,134.27 | -6.48% | 1.77% |
| #7 | Write It! Japanese | 169,020 | 151,736 | -10.23% | 3.86% | 14,884.06 | 14,769.26 | -0.77% | 0.50% |
| #8 | renshuu - Japanese learning | 128,664 | 150,584 | 17.04% | 3.84% | 164,282.37 | 189,199.05 | 15.17% | 6.42% |
| #9 | MOJisho / MOJi辞書 | 205,302 | 127,962 | -37.67% | 3.26% | 408,985.51 | 173,030.81 | -57.69% | 5.88% |
| #10 | Learn Japanese - Beginners | 134,127 | 119,549 | -10.87% | 3.04% | 944.23 | 655.80 | -30.55% | 0.02% |

### Learn Japanese — xếp theo revenue

| Hạng | App | DL 2025 T1–T7 | DL 2026 T1–T7 | YoY DL | Share DL | Rev 2025 T1–T7 | Rev 2026 T1–T7 | YoY Rev | Share Rev |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| #1 | Teuida: Learn Languages | 449,887 | 431,618 | -4.06% | 10.99% | 560,306.16 | 675,163.82 | 20.50% | 22.93% |
| #2 | Simeji | 1,191,873 | 965,070 | -19.03% | 24.58% | 709,094.99 | 628,081.70 | -11.42% | 21.33% |
| #3 | Lancha | 135,644 | 93,125 | -31.35% | 2.37% | 269,611.89 | 262,956.82 | -2.47% | 8.93% |
| #4 | renshuu - Japanese learning | 128,664 | 150,584 | 17.04% | 3.84% | 164,282.37 | 189,199.05 | 15.17% | 6.42% |
| #5 | Langmate | 62,331 | 69,356 | 11.27% | 1.77% | 187,284.04 | 181,668.81 | -3.00% | 6.17% |
| #6 | Todaii: Learn Japanese N5-N1 | 238,395 | 220,584 | -7.47% | 5.62% | 212,357.00 | 174,380.42 | -17.88% | 5.92% |
| #7 | MOJisho / MOJi辞書 | 205,302 | 127,962 | -37.67% | 3.26% | 408,985.51 | 173,030.81 | -57.69% | 5.88% |
| #8 | Satori Reader | 474 | 8 | -98.31% | 0.00% | 129,837.54 | 138,120.77 | 6.38% | 4.69% |
| #9 | **HeyJapan** [eUp] | 705,390 | 459,420 | -34.87% | 11.70% | 175,326.86 | 121,224.40 | -30.86% | 4.12% |
| #10 | **Mazii** [eUp] | 576,099 | 375,396 | -34.84% | 9.56% | 126,136.91 | 97,333.20 | -22.84% | 3.31% |

### Learn Korean — xếp theo downloads

| Hạng | App | DL 2025 T1–T7 | DL 2026 T1–T7 | YoY DL | Share DL | Rev 2025 T1–T7 | Rev 2026 T1–T7 | YoY Rev | Share Rev |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| #1 | **HeyKorea** [eUp] | 259,114 | 213,885 | -17.46% | 24.20% | 32,374.19 | 22,554.86 | -30.33% | 10.47% |
| #2 | Learn Korean - Beginners | 244,121 | 185,088 | -24.18% | 20.94% | 791.78 | 1,624.05 | 105.11% | 0.75% |
| #3 | Learn Korean Offline | 2,665 | 125,672 | 4615.65% | 14.22% | 398.14 | 1,290.18 | 224.05% | 0.60% |
| #4 | **Migii TOPIK** [Migii] | 113,982 | 101,311 | -11.12% | 11.46% | 26,020.09 | 21,681.94 | -16.67% | 10.06% |
| #5 | Learn Korean language & Hangul | 50,310 | 44,433 | -11.68% | 5.03% | 17,903.06 | 10,185.65 | -43.11% | 4.73% |
| #6 | Learn Korean & Study Hangul | 54,875 | 31,521 | -42.56% | 3.57% | 70,895.00 | 38,167.57 | -46.16% | 17.72% |
| #7 | FunPik - Learn Korean & TOPIK | 110,187 | 30,738 | -72.10% | 3.48% | 3,886.32 | 3,427.11 | -11.82% | 1.59% |
| #8 | Learn Korean - 11,000 Words | 78,002 | 29,564 | -62.10% | 3.35% | 3,025.24 | 2,013.51 | -33.44% | 0.93% |
| #9 | TOPIK - 한국어능력시험 | 12,134 | 15,621 | 28.74% | 1.77% | 2,033.92 | 1,555.36 | -23.53% | 0.72% |
| #10 | Korean! - Learn Hangul & Speak | 42,915 | 13,578 | -68.36% | 1.54% | 143.86 | 246.27 | 71.19% | 0.11% |

### Learn Korean — xếp theo revenue

| Hạng | App | DL 2025 T1–T7 | DL 2026 T1–T7 | YoY DL | Share DL | Rev 2025 T1–T7 | Rev 2026 T1–T7 | YoY Rev | Share Rev |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| #1 | Korean Reading: TTMIK Stories | 1,344 | 1,652 | 22.92% | 0.19% | 51,208.24 | 54,555.61 | 6.54% | 25.32% |
| #2 | Learn Korean & Study Hangul | 54,875 | 31,521 | -42.56% | 3.57% | 70,895.00 | 38,167.57 | -46.16% | 17.72% |
| #3 | **HeyKorea** [eUp] | 259,114 | 213,885 | -17.46% | 24.20% | 32,374.19 | 22,554.86 | -30.33% | 10.47% |
| #4 | **Migii TOPIK** [Migii] | 113,982 | 101,311 | -11.12% | 11.46% | 26,020.09 | 21,681.94 | -16.67% | 10.06% |
| #5 | Learn Japanese - Drops | 11,613 | 3,481 | -70.02% | 0.39% | 30,192.64 | 17,553.07 | -41.86% | 8.15% |
| #6 | Lingory | 6,276 | 966 | -84.61% | 0.11% | 7,552.33 | 10,840.39 | 43.54% | 5.03% |
| #7 | Learn Korean language & Hangul | 50,310 | 44,433 | -11.68% | 5.03% | 17,903.06 | 10,185.65 | -43.11% | 4.73% |
| #8 | EPS Korea Study | 3,223 | 4,804 | 49.05% | 0.54% | 6,009.07 | 7,101.23 | 18.18% | 3.30% |
| #9 | Eggbun: Learn Korean Fun | 35,545 | 9,188 | -74.15% | 1.04% | 37,662.36 | 5,318.65 | -85.88% | 2.47% |
| #10 | FunPik - Learn Korean & TOPIK | 110,187 | 30,738 | -72.10% | 3.48% | 3,886.32 | 3,427.11 | -11.82% | 1.59% |

## E. Breakdown platform iOS / Android

### E1. Theo category

| Category | Platform | DL 2025 | Rev 2025 | DL 2026 T1–T7 | YoY DL | % DL 2026 T1–T7 | Rev 2026 T1–T7 | YoY Rev | % Rev 2026 T1–T7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Learn Chinese | ios | 2,394,839 | 7,285,363.79 | 1,343,074 | -11.40% | 6.27% | 3,397,578.68 | -24.95% | 78.59% |
| Learn Chinese | android | 49,877,552 | 2,008,560.09 | 20,094,163 | -13.72% | 93.73% | 925,394.41 | -23.74% | 21.41% |
| Learn Japanese | ios | 3,727,190 | 4,150,533.67 | 1,792,948 | -21.13% | 45.66% | 2,202,895.68 | -9.71% | 74.80% |
| Learn Japanese | android | 4,053,235 | 1,427,563.69 | 2,133,592 | -19.42% | 54.34% | 742,087.80 | -10.03% | 25.20% |
| Learn Korean | ios | 496,692 | 352,709.80 | 238,126 | -26.61% | 26.94% | 141,274.32 | -30.08% | 65.58% |
| Learn Korean | android | 1,298,046 | 189,801.81 | 645,685 | -21.93% | 73.06% | 74,153.92 | -33.76% | 34.42% |

### E2. App eUp / Migii theo platform

| Category | App | Platform | DL 2025 | Rev 2025 | DL 2025 T1–T7 | DL 2026 T1–T7 | YoY DL | Rev 2025 T1–T7 | Rev 2026 T1–T7 | YoY Rev |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Learn Japanese | **HeyJapan** [eUp] | ios | 121,724 | 96,154.98 | 80,343 | 58,588 | -27.08% | 55,779.03 | 44,092.76 | -20.95% |
| Learn Japanese | **HeyJapan** [eUp] | android | 888,309 | 189,467.61 | 625,047 | 400,832 | -35.87% | 119,547.83 | 77,131.64 | -35.48% |
| Learn Japanese | **Mazii** [eUp] | ios | 252,254 | 135,160.21 | 161,591 | 94,048 | -41.80% | 84,446.00 | 73,901.64 | -12.49% |
| Learn Japanese | **Mazii** [eUp] | android | 644,619 | 66,646.13 | 414,508 | 281,348 | -32.12% | 41,690.91 | 23,431.56 | -43.80% |
| Learn Korean | **HeyKorea** [eUp] | ios | 118,890 | 27,452.35 | 76,147 | 77,815 | 2.19% | 12,441.67 | 13,861.47 | 11.41% |
| Learn Korean | **HeyKorea** [eUp] | android | 276,537 | 37,105.68 | 182,967 | 136,070 | -25.63% | 19,932.52 | 8,693.39 | -56.39% |
| Learn Korean | **Migii TOPIK** [Migii] | ios | 87,506 | 29,803.84 | 52,619 | 56,195 | 6.80% | 19,922.25 | 17,135.59 | -13.99% |
| Learn Korean | **Migii TOPIK** [Migii] | android | 83,890 | 8,817.89 | 61,363 | 45,116 | -26.48% | 6,097.84 | 4,546.35 | -25.44% |

## F. Quy mô theo quốc gia × category (2026 T1–T7 vs 2025 T1–T7)

| Quốc gia | Learn Chinese DL 2026 T1–T7 | YoY DL | Rev 2026 T1–T7 | Learn Japanese DL 2026 T1–T7 | YoY DL | Rev 2026 T1–T7 | Learn Korean DL 2026 T1–T7 | YoY DL | Rev 2026 T1–T7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CN (China) | 195,000 | 35.12% | 262,471.52 | 123,437 | -31.53% | 88,007.47 | 8,740 | 79354.55% | 10,557.61 |
| DE (Germany) | 186,613 | -17.15% | 394,578.14 | 94,564 | -17.03% | 117,993.89 | 39,919 | -48.47% | 33,832.42 |
| GB (United Kingdom) | 82,385 | -30.62% | 277,010.58 | 94,140 | -12.08% | 104,165.55 | 17,426 | -50.20% | 30,643.85 |
| HK (Hong Kong) | 26,527 | 3.56% | 22,128.33 | 44,735 | -31.01% | 45,768.29 | 8,438 | -3.97% | 8,381.73 |
| ID (Indonesia) | 360,977 | -27.02% | 46,486.92 | 763,608 | -20.97% | 34,317.78 | 186,994 | -44.39% | 5,862.84 |
| IN (India) | 19,031,879 | -13.31% | 121,384.24 | 21,688 | -7.14% | 6,649.61 | 139,046 | 68.69% | 1,371.30 |
| JP (Japan) | 101,013 | -47.53% | 263,881.02 | 1,377,589 | -15.60% | 1,273,858.14 | 22,944 | 14.15% | 19,316.18 |
| KR (South Korea) | 63,645 | -38.52% | 115,303.52 | 391,490 | -21.55% | 143,325.25 | 36,038 | 36.19% | 21,703.46 |
| TH (Thailand) | 59,751 | -61.30% | 27,073.88 | 82,945 | -38.97% | 24,789.69 | 38,535 | -11.31% | 15,544.69 |
| TW (Taiwan) | 42,945 | 13.32% | 71,301.48 | 246,034 | -14.19% | 192,593.27 | 49,298 | 9.82% | 25,076.47 |
| US (United States) | 575,564 | -34.68% | 2,635,259.50 | 521,502 | -18.75% | 884,880.36 | 50,338 | -51.61% | 26,843.05 |
| VN (Vietnam) | 710,938 | 49.89% | 86,093.96 | 164,808 | -38.85% | 28,634.18 | 286,095 | -23.22% | 16,294.64 |

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-download-revenue-learn-japanese-converted.md]] — Downloads & revenue Learn Japanese
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-download-revenue-learn-korean-converted.md]] — Downloads & revenue Learn Korean
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-download-revenue-learn-chinese-converted.md]] — Downloads & revenue Learn Chinese
- [[Data_review_2026/03-Thi-truong/2026-10-08-sensortower-top10-update-timeline-converted.md]] — Top 10 đối thủ + timeline update (bản mới 2025-01 → 2026-09)
- [[reports/yearly/2026-product.md]] — Review Product 2026 — Migii & Thị trường
- [[data/02-market-and-competitors.md]] — Thị trường và đối thủ
