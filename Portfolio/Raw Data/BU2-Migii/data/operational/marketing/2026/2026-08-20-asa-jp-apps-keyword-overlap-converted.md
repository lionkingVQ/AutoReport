# ASA — Từ khóa trùng lặp nội bộ giữa 4 app tiếng Nhật (Mazii / Migii JLPT / HeyJapan / Todaii)

> ⚠️ **Đã thay thế** — dùng `2026-08-20-asa-jp-keyword-recommendation-final-converted.md` thay cho file này.

- **Nguồn**: `eUp_bid.xlsx` (Performance report theo Keyword) + `eUp_SOV(all position).xlsx` (Impression Share theo Search Term), Apple Search Ads
- **Khoảng thời gian**: 2026-07-21 → 2026-08-19 (30 ngày)
- **Phạm vi**: chỉ các cặp Country+Keyword có ≥2 trong 4 app {Mazii, Migii JLPT, HeyJapan, Todaii} cùng xuất hiện (spend>0 hoặc có đo Impression Share)
- **Lưu ý convert**: Impression Share gốc của Apple là dải băng cho các mốc cao (vd `91%-100%`) — quy ước lấy trung điểm dải (vd 95.5%) để tính combined_is; số Spend/CPA giữ nguyên không làm tròn quá 2 chữ số thập phân. `combined_is` có thể >100% do cách Apple đo Impression Share độc lập theo từng app (không phải luôn loại trừ lẫn nhau).
- **Tổng số cặp Country+Keyword trùng lặp nội bộ**: 149

## Data

| Country | Keyword | Apps (n) | Popularity | Combined IS% | Total Spend | App | Spend | Installs | CPA | IS% | Rank | Max Bid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hong Kong | moji | 2 | 3 | 158.8 | 55.35 | Migii JLPT | 42.48 | 40 | 1.06 | 90 | 1 | 4.00 |
|  |  |  |  |  |  | Todaii | 12.87 | 16 | 0.80 | 68 | 1 | 6.00 |
| Hong Kong | 日文 | 2 | 2 | 89.7 | 164.96 | Mazii | 0.53 | 4 | 0.13 |  |  | 1.24 |
|  |  |  |  |  |  | Todaii | 164.43 | 241 | 0.68 | 90 | 1 | 8.00 |
| Hong Kong | moji辭書: 日文實用字典 | 2 | 2 | 173.0 | 20.37 | Migii JLPT | 15.96 | 16 | 1.00 | 91 | 1 |  |
|  |  |  |  |  |  | Todaii | 4.40 | 7 | 0.63 | 82 | 1 |  |
| Hong Kong | 日語 | 2 | 2 | 91.3 | 17.94 | Mazii | 0.75 | 4 | 0.19 |  |  | 1.30 |
|  |  |  |  |  |  | Todaii | 17.19 | 22 | 0.78 | 91 | 1 | 6.00 |
| Hong Kong | jlpt | 2 | 2 | 89.0 | 10.24 | Migii JLPT | 2.28 | 4 | 0.57 | 89 | 1 | 7.00 |
|  |  |  |  |  |  | Todaii | 7.95 | 13 | 0.61 |  |  | 6.00 |
| Hong Kong | 日本語 | 2 | 2 | 95.5 | 7.46 | Mazii | 0.66 | 4 | 0.17 |  |  | 1.30 |
|  |  |  |  |  |  | Todaii | 6.79 | 14 | 0.49 | 96 | 1 | 6.00 |
| Hong Kong | mojisho | 2 | 2 | 126.0 | 1.45 | Migii JLPT | 0.48 | 0 |  | 58 | 2 |  |
|  |  |  |  |  |  | Todaii | 0.97 | 2 | 0.49 | 68 | 1 |  |
| Hong Kong | 日文單字 | 2 |  | 0.0 | 16.36 | Migii JLPT | 5.48 | 3 | 1.83 |  |  | 7.00 |
|  |  |  |  |  |  | Todaii | 10.87 | 17 | 0.64 |  |  | 6.00 |
| Hong Kong | jlpt n4 | 2 |  | 0.0 | 4.81 | Migii JLPT | 0.49 | 0 |  |  |  | 7.00 |
|  |  |  |  |  |  | Todaii | 4.33 | 8 | 0.54 |  |  | 6.00 |
| Hong Kong | jlpt n2 | 2 |  | 0.0 | 4.30 | Migii JLPT | 0.23 | 1 | 0.23 |  |  | 7.00 |
|  |  |  |  |  |  | Todaii | 4.07 | 4 | 1.02 |  |  | 6.00 |
| Hong Kong | jlpt n5 | 2 |  | 0.0 | 2.48 | Migii JLPT | 0.92 | 0 |  |  |  | 7.00 |
|  |  |  |  |  |  | Todaii | 1.56 | 8 | 0.19 |  |  | 6.00 |
| Japan | mazii | 2 | 3 | 82.2 | 473.17 | Mazii | 468.35 | 2567 | 0.18 | 72 | 1 | 10.00 |
|  |  |  |  |  |  | Migii JLPT | 4.81 | 7 | 0.69 | 11 | 2 |  |
| Japan | kanji study | 2 | 3 | 65.7 | 7.08 | Mazii | 0.00 | 0 |  | 38 | 1 | 34.00 |
|  |  |  |  |  |  | Migii JLPT | 7.08 | 13 | 0.54 | 28 | 1 | 19.20 |
| Japan | học tiếng nhật | 2 | 2 | 167.4 | 123.14 | Mazii | 122.64 | 221 | 0.55 | 94 | 1 | 35.00 |
|  |  |  |  |  |  | Migii JLPT | 0.50 | 2 | 0.25 | 73 | 2 |  |
| Japan | kanji | 2 | 2 | 99.2 | 76.03 | Mazii | 74.63 | 87 | 0.86 | 62 | 1 | 48.00 |
|  |  |  |  |  |  | Migii JLPT | 1.40 | 4 | 0.35 | 37 | 1 | 16.00 |
| Japan | nihongo | 2 | 2 | 41.0 | 52.50 | Mazii | 47.44 | 95 | 0.50 |  |  | 50.00 |
|  |  |  |  |  |  | Migii JLPT | 5.07 | 12 | 0.42 | 41 | 2 | 0.80 |
| Japan | riki nihongo | 2 | 2 | 147.9 | 14.97 | Mazii | 0.48 | 0 |  | 56 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 14.49 | 28 | 0.52 | 92 | 1 |  |
| Japan | 日本語能力試験 | 2 | 2 | 160.8 | 4.54 | Mazii | 0.00 | 0 |  | 76 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 4.54 | 14 | 0.32 | 85 | 1 | 22.00 |
| Japan | migii | 2 | 2 | 163.8 | 4.37 | Mazii | 0.96 | 0 |  | 68 | 2 |  |
|  |  |  |  |  |  | Migii JLPT | 3.41 | 22 | 0.15 | 96 | 1 |  |
| Japan | my jlpt | 2 | 2 | 134.8 | 3.78 | Mazii | 1.02 | 0 |  | 43 | 2 |  |
|  |  |  |  |  |  | Migii JLPT | 2.76 | 14 | 0.20 | 92 | 1 | 15.50 |
| Japan | kana | 2 | 2 | 95.5 | 3.54 | Mazii | 3.54 | 3 | 1.18 |  |  | 32.00 |
|  |  |  |  |  |  | Migii JLPT | 0.00 | 0 |  | 96 | 1 | 15.00 |
| Japan | migi jlpt | 2 | 2 | 95.5 | 3.30 | Mazii | 0.44 | 0 |  | 96 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 2.86 | 7 | 0.41 |  |  | 10.00 |
| Japan | mimikara | 2 | 2 | 144.2 | 3.18 | Mazii | 0.00 | 0 |  | 58 | 2 |  |
|  |  |  |  |  |  | Migii JLPT | 3.18 | 5 | 0.64 | 86 | 1 | 15.50 |
| Japan | myjlpt | 2 | 2 | 168.7 | 2.85 | Mazii | 0.82 | 0 |  | 79 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 2.03 | 6 | 0.34 | 90 | 1 |  |
| Japan | micii | 2 | 2 | 148.5 | 2.42 | Mazii | 0.77 | 0 |  | 53 | 2 |  |
|  |  |  |  |  |  | Migii JLPT | 1.65 | 7 | 0.24 | 96 | 1 |  |
| Japan | 日本語の森 | 2 | 2 | 119.7 | 2.14 | Mazii | 1.65 | 2 | 0.83 | 75 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 0.49 | 4 | 0.12 | 45 | 2 | 11.23 |
| Japan | anki n2 | 2 | 2 | 140.8 | 1.73 | Mazii | 0.00 | 0 |  | 53 | 2 |  |
|  |  |  |  |  |  | Migii JLPT | 1.73 | 4 | 0.43 | 88 | 1 | 15.00 |
| Japan | n2 kanji | 2 | 2 | 141.4 | 1.47 | Mazii | 0.92 | 1 | 0.92 | 80 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 0.55 | 1 | 0.55 | 61 | 2 |  |
| Japan | nepali kanji | 2 | 2 | 104.0 | 1.43 | Mazii | 0.79 | 0 |  | 31 | 3 |  |
|  |  |  |  |  |  | Migii JLPT | 0.64 | 1 | 0.64 | 73 | 1 |  |
| Japan | ringotan | 2 | 2 | 100.0 | 1.34 | Mazii | 0.64 | 0 |  | 56 | 2 |  |
|  |  |  |  |  |  | Migii JLPT | 0.70 | 2 | 0.35 | 44 | 3 |  |
| Japan | jmina | 2 | 2 | 157.0 | 1.20 | Mazii | 1.00 | 1 | 1.00 | 86 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 0.21 | 0 |  | 71 | 1 |  |
| Japan | nihongonomori | 2 | 2 | 74.2 | 1.17 | Mazii | 0.69 | 0 |  | 39 | 2 |  |
|  |  |  |  |  |  | Migii JLPT | 0.47 | 1 | 0.47 | 35 | 2 | 2.00 |
| Japan | kanji lookup | 2 |  | 0.0 | 13.28 | Mazii | 2.81 | 4 | 0.70 |  |  | 48.00 |
|  |  |  |  |  |  | Migii JLPT | 10.47 | 22 | 0.48 |  |  | 1.50 |
| Japan | hiragana and katakana | 2 |  | 0.0 | 6.72 | Mazii | 6.03 | 7 | 0.86 |  |  | 40.00 |
|  |  |  |  |  |  | Migii JLPT | 0.69 | 3 | 0.23 |  |  | 0.80 |
| Japan | 日本語 | 2 |  | 0.0 | 3.86 | Mazii | 0.33 | 1 | 0.33 |  |  | 41.55 |
|  |  |  |  |  |  | Migii JLPT | 3.53 | 5 | 0.71 |  |  | 0.80 |
| Japan | 日本語勉強 | 2 |  | 0.0 | 1.21 | Mazii | 0.18 | 0 |  |  |  | 25.00 |
|  |  |  |  |  |  | Migii JLPT | 1.04 | 7 | 0.15 |  |  | 0.80 |
| Korea | 일본어 | 2 | 4 | 8.6 | 107.76 | Migii JLPT | 4.54 | 18 | 0.25 |  |  | 5.00 |
|  |  |  |  |  |  | Todaii | 103.22 | 136 | 0.76 | 9 | 3 | 10.00 |
| Korea | jlpt | 2 | 3 | 38.7 | 58.52 | Migii JLPT | 34.15 | 85 | 0.40 | 23 | 1 | 5.50 |
|  |  |  |  |  |  | Todaii | 24.37 | 32 | 0.76 | 16 | 2 | 10.00 |
| Korea | jlpt 단어 | 2 | 3 | 18.0 | 11.08 | Migii JLPT | 2.50 | 16 | 0.16 |  |  | 4.46 |
|  |  |  |  |  |  | Todaii | 8.58 | 14 | 0.61 | 18 | 3 | 10.00 |
| Korea | 회독jlpt | 2 | 3 | 53.9 | 9.87 | Migii JLPT | 3.52 | 4 | 0.88 | 39 | 1 | 5.00 |
|  |  |  |  |  |  | Todaii | 6.36 | 14 | 0.45 | 15 | 2 | 10.00 |
| Korea | 듀오링고 일본어 | 2 | 3 | 15.8 | 6.84 | Migii JLPT | 0.67 | 1 | 0.67 | 8 | 4 |  |
|  |  |  |  |  |  | Todaii | 6.17 | 5 | 1.23 | 8 | 3 |  |
| Korea | 이로이로 jlpt | 2 | 3 | 36.4 | 6.75 | Migii JLPT | 0.00 | 0 |  | 14 | 3 |  |
|  |  |  |  |  |  | Todaii | 6.75 | 7 | 0.96 | 22 | 2 |  |
| Korea | jlpt plus | 2 | 3 | 52.7 | 4.48 | Migii JLPT | 0.33 | 1 | 0.33 | 21 | 2 |  |
|  |  |  |  |  |  | Todaii | 4.15 | 11 | 0.38 | 31 | 1 |  |
| Korea | 한자 | 2 | 3 | 37.0 | 3.82 | Migii JLPT | 0.00 | 0 |  | 16 | 4 |  |
|  |  |  |  |  |  | Todaii | 3.82 | 2 | 1.91 | 21 | 1 |  |
| Korea | japanese | 2 | 2 | 95.5 | 24.76 | Migii JLPT | 5.28 | 16 | 0.33 |  |  | 5.00 |
|  |  |  |  |  |  | Todaii | 19.48 | 47 | 0.41 | 96 | 1 | 10.00 |
| Korea | 일본어 한자 | 2 | 2 | 100.2 | 24.33 | Migii JLPT | 1.93 | 1 | 1.93 | 45 | 1 |  |
|  |  |  |  |  |  | Todaii | 22.40 | 41 | 0.55 | 55 | 1 | 10.00 |
| Korea | japan | 2 | 2 | 75.9 | 0.56 | Migii JLPT | 0.00 | 0 |  | 33 | 2 |  |
|  |  |  |  |  |  | Todaii | 0.56 | 3 | 0.19 | 43 | 1 |  |
| Korea | jlpt n4 | 2 |  | 0.0 | 14.21 | Migii JLPT | 5.27 | 21 | 0.25 |  |  | 5.00 |
|  |  |  |  |  |  | Todaii | 8.94 | 9 | 0.99 |  |  | 10.00 |
| Korea | jlpt n3 | 2 |  | 0.0 | 9.79 | Migii JLPT | 4.39 | 17 | 0.26 |  |  | 5.00 |
|  |  |  |  |  |  | Todaii | 5.40 | 13 | 0.42 |  |  | 10.00 |
| Korea | jlpt n2 | 2 |  | 0.0 | 7.25 | Migii JLPT | 3.29 | 13 | 0.25 |  |  | 5.00 |
|  |  |  |  |  |  | Todaii | 3.96 | 7 | 0.57 |  |  | 10.00 |
| Korea | jlpt n1 | 2 |  | 0.0 | 7.24 | Migii JLPT | 3.41 | 12 | 0.28 |  |  | 5.00 |
|  |  |  |  |  |  | Todaii | 3.83 | 7 | 0.55 |  |  | 10.00 |
| Korea | jlpt 시험 | 2 |  | 0.0 | 6.17 | Migii JLPT | 1.82 | 13 | 0.14 |  |  | 5.00 |
|  |  |  |  |  |  | Todaii | 4.35 | 5 | 0.87 |  |  | 10.00 |
| Taiwan | tadoku | 3 | 4 | 73.1 | 123.30 | Mazii | 9.40 | 10 | 0.94 | 12 | 3 |  |
|  |  |  |  |  |  | Migii JLPT | 41.60 | 51 | 0.82 | 25 | 1 |  |
|  |  |  |  |  |  | Todaii | 72.30 | 92 | 0.79 | 36 | 1 |  |
| Taiwan | 日文 | 4 | 3 | 130.2 | 436.30 | HeyJapan | 53.39 | 68 | 0.79 | 41 | 1 |  |
|  |  |  |  |  |  | Mazii | 2.26 | 6 | 0.38 | 10 | 4 | 40.00 |
|  |  |  |  |  |  | Migii JLPT | 102.42 | 106 | 0.97 | 34 | 1 |  |
|  |  |  |  |  |  | Todaii | 278.23 | 295 | 0.94 | 44 | 1 | 12.50 |
| Taiwan | 日文學習 | 3 | 3 | 105.4 | 407.57 | HeyJapan | 35.58 | 48 | 0.74 | 52 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 0.33 | 0 |  | 10 | 4 | 12.00 |
|  |  |  |  |  |  | Todaii | 371.65 | 376 | 0.99 | 44 | 1 | 12.50 |
| Taiwan | mazii | 3 | 3 | 134.7 | 153.03 | Mazii | 148.07 | 768 | 0.19 | 93 | 1 | 15.00 |
|  |  |  |  |  |  | Migii JLPT | 1.94 | 4 | 0.49 | 30 | 2 |  |
|  |  |  |  |  |  | Todaii | 3.02 | 3 | 1.01 | 12 | 3 |  |
| Taiwan | 日語 | 4 | 3 | 124.8 | 125.12 | HeyJapan | 10.08 | 26 | 0.39 | 27 | 1 |  |
|  |  |  |  |  |  | Mazii | 3.47 | 8 | 0.43 | 16 | 5 | 40.00 |
|  |  |  |  |  |  | Migii JLPT | 41.06 | 35 | 1.17 | 37 | 1 |  |
|  |  |  |  |  |  | Todaii | 70.51 | 88 | 0.80 | 44 | 1 | 15.00 |
| Taiwan | moji | 3 | 3 | 136.7 | 78.77 | Mazii | 64.61 | 98 | 0.66 | 81 | 1 | 40.00 |
|  |  |  |  |  |  | Migii JLPT | 9.73 | 22 | 0.44 | 31 | 2 |  |
|  |  |  |  |  |  | Todaii | 4.43 | 7 | 0.63 | 24 | 2 | 10.00 |
| Taiwan | 日語學習 | 3 | 3 | 154.2 | 77.10 | HeyJapan | 9.36 | 8 | 1.17 | 64 | 1 |  |
|  |  |  |  |  |  | Mazii | 4.54 | 3 | 1.51 | 40 | 2 |  |
|  |  |  |  |  |  | Todaii | 63.20 | 69 | 0.92 | 50 | 1 | 12.50 |
| Taiwan | 五十音輕鬆學 | 4 | 3 | 162.0 | 70.61 | HeyJapan | 45.89 | 49 | 0.94 | 70 | 1 | 10.00 |
|  |  |  |  |  |  | Mazii | 13.30 | 15 | 0.89 | 33 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 2.76 | 6 | 0.46 | 31 | 1 | 13.00 |
|  |  |  |  |  |  | Todaii | 8.65 | 17 | 0.51 | 28 | 1 |  |
| Taiwan | moji辭書: 日文學習字典 | 4 | 3 | 203.9 | 67.22 | HeyJapan | 0.46 | 0 |  | 18 | 3 |  |
|  |  |  |  |  |  | Mazii | 40.63 | 64 | 0.63 | 93 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 6.60 | 11 | 0.60 | 66 | 1 | 15.00 |
|  |  |  |  |  |  | Todaii | 19.53 | 33 | 0.59 | 27 | 1 | 10.00 |
| Taiwan | 五十音 | 4 | 3 | 161.9 | 65.87 | HeyJapan | 39.11 | 56 | 0.70 | 90 | 1 | 10.00 |
|  |  |  |  |  |  | Mazii | 9.61 | 7 | 1.37 | 45 | 2 |  |
|  |  |  |  |  |  | Migii JLPT | 17.15 | 66 | 0.26 |  |  | 10.60 |
|  |  |  |  |  |  | Todaii | 0.00 | 0 |  | 27 | 2 |  |
| Taiwan | 50音 | 3 | 3 | 155.8 | 56.75 | HeyJapan | 40.07 | 38 | 1.05 | 89 | 1 | 10.00 |
|  |  |  |  |  |  | Migii JLPT | 8.80 | 18 | 0.49 | 37 | 2 | 10.67 |
|  |  |  |  |  |  | Todaii | 7.87 | 6 | 1.31 | 30 | 2 |  |
| Taiwan | 大家的日本語 | 4 | 3 | 165.8 | 45.46 | HeyJapan | 31.32 | 50 | 0.63 |  |  |  |
|  |  |  |  |  |  | Mazii | 0.00 | 0 |  | 58 | 2 |  |
|  |  |  |  |  |  | Migii JLPT | 9.58 | 12 | 0.80 | 62 | 1 | 10.53 |
|  |  |  |  |  |  | Todaii | 4.56 | 6 | 0.76 | 46 | 1 | 10.00 |
| Taiwan | sensei japanese | 4 | 3 | 160.4 | 28.89 | HeyJapan | 0.73 | 0 |  | 26 | 1 |  |
|  |  |  |  |  |  | Mazii | 7.78 | 6 | 1.30 | 40 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 2.17 | 0 |  | 43 | 1 |  |
|  |  |  |  |  |  | Todaii | 18.21 | 27 | 0.67 | 51 | 1 |  |
| Taiwan | migii jlpt | 2 | 3 | 124.0 | 23.45 | Mazii | 7.32 | 15 | 0.49 | 31 | 2 |  |
|  |  |  |  |  |  | Migii JLPT | 16.13 | 144 | 0.11 | 93 | 1 | 2.00 |
| Taiwan | migii | 3 | 3 | 96.5 | 12.05 | Mazii | 0.00 | 0 |  | 25 | 3 |  |
|  |  |  |  |  |  | Migii JLPT | 10.22 | 51 | 0.20 | 52 | 1 | 2.00 |
|  |  |  |  |  |  | Todaii | 1.83 | 3 | 0.61 | 20 | 3 |  |
| Taiwan | todaii | 2 | 3 | 108.6 | 6.74 | Mazii | 2.24 | 2 | 1.12 | 27 | 2 |  |
|  |  |  |  |  |  | Todaii | 4.51 | 67 | 0.07 | 82 | 1 | 15.00 |
| Taiwan | moji閱讀 | 2 | 3 | 90.0 | 3.98 | Mazii | 3.21 | 17 | 0.19 | 70 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 0.77 | 4 | 0.19 | 20 | 2 |  |
| Taiwan | 壽司日檢 - 5 分鐘 n5 n4 n3 n2 n1 單字 | 4 | 3 | 110.5 | 2.35 | HeyJapan | 0.28 | 0 |  | 62 | 1 |  |
|  |  |  |  |  |  | Mazii | 1.50 | 0 |  | 14 | 3 |  |
|  |  |  |  |  |  | Migii JLPT | 0.57 | 2 | 0.29 | 16 | 4 |  |
|  |  |  |  |  |  | Todaii | 0.00 | 0 |  | 20 | 3 |  |
| Taiwan | bunpo | 2 | 3 | 37.0 | 0.00 | HeyJapan | 0.00 | 0 |  | 15 | 3 |  |
|  |  |  |  |  |  | Todaii | 0.00 | 0 |  | 22 | 2 |  |
| Taiwan | jlpt | 3 | 2 | 132.8 | 477.67 | HeyJapan | 21.65 | 20 | 1.08 |  |  | 10.00 |
|  |  |  |  |  |  | Migii JLPT | 446.46 | 610 | 0.73 | 93 | 1 | 26.50 |
|  |  |  |  |  |  | Todaii | 9.55 | 10 | 0.95 | 40 | 2 | 10.00 |
| Taiwan | 日文單字 | 4 | 2 | 114.3 | 297.63 | HeyJapan | 40.47 | 71 | 0.57 |  |  | 10.00 |
|  |  |  |  |  |  | Mazii | 90.16 | 96 | 0.94 | 39 | 2 | 50.00 |
|  |  |  |  |  |  | Migii JLPT | 133.46 | 211 | 0.63 | 75 | 1 | 12.64 |
|  |  |  |  |  |  | Todaii | 33.54 | 38 | 0.88 |  |  | 10.00 |
| Taiwan | 學日文 | 2 | 2 | 109.5 | 197.96 | HeyJapan | 147.83 | 161 | 0.92 | 84 | 1 |  |
|  |  |  |  |  |  | Todaii | 50.13 | 76 | 0.66 | 25 | 2 | 10.00 |
| Taiwan | japanese | 3 | 2 | 85.0 | 100.04 | HeyJapan | 31.02 | 74 | 0.42 |  |  |  |
|  |  |  |  |  |  | Mazii | 11.64 | 17 | 0.68 |  |  | 40.00 |
|  |  |  |  |  |  | Todaii | 57.39 | 92 | 0.62 | 85 | 1 | 12.50 |
| Taiwan | mazii 辞書: 日語學習詞典 | 2 | 2 | 116.2 | 66.33 | Mazii | 65.90 | 358 | 0.18 | 94 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 0.43 | 1 | 0.43 | 22 | 3 |  |
| Taiwan | kana | 2 | 2 | 95.5 | 62.63 | HeyJapan | 50.37 | 115 | 0.44 | 96 | 1 | 10.00 |
|  |  |  |  |  |  | Migii JLPT | 12.27 | 41 | 0.30 |  |  | 10.00 |
| Taiwan | moji test | 2 | 2 | 138.6 | 39.36 | Mazii | 2.28 | 3 | 0.76 | 46 | 2 |  |
|  |  |  |  |  |  | Migii JLPT | 37.08 | 78 | 0.48 | 92 | 1 | 15.00 |
| Taiwan | anki 日文 | 3 | 2 | 175.3 | 38.50 | Mazii | 9.12 | 1 | 9.12 | 60 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 17.39 | 15 | 1.16 | 64 | 1 |  |
|  |  |  |  |  |  | Todaii | 11.99 | 17 | 0.71 | 51 | 1 |  |
| Taiwan | 日本語 | 2 | 2 | 150.2 | 24.33 | Mazii | 4.48 | 8 | 0.56 | 83 | 1 | 40.00 |
|  |  |  |  |  |  | Todaii | 19.86 | 24 | 0.83 | 67 | 1 | 12.50 |
| Taiwan | nihongo | 2 | 2 | 95.5 | 24.23 | Mazii | 0.00 | 0 |  | 96 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 24.23 | 106 | 0.23 |  |  | 10.00 |
| Taiwan | 學日語 | 2 | 2 | 95.5 | 21.97 | HeyJapan | 19.38 | 25 | 0.78 | 96 | 1 |  |
|  |  |  |  |  |  | Todaii | 2.59 | 3 | 0.86 |  |  | 15.00 |
| Taiwan | 學習日文 | 2 | 2 | 95.5 | 19.87 | HeyJapan | 7.61 | 6 | 1.27 | 96 | 1 |  |
|  |  |  |  |  |  | Todaii | 12.26 | 17 | 0.72 |  |  | 10.00 |
| Taiwan | 日語達人 | 2 | 2 | 85.7 | 16.33 | HeyJapan | 11.32 | 14 | 0.81 |  |  |  |
|  |  |  |  |  |  | Migii JLPT | 5.01 | 6 | 0.83 | 86 | 1 |  |
| Taiwan | chopin jlpt | 2 | 2 | 126.5 | 7.16 | Migii JLPT | 5.73 | 11 | 0.52 | 70 | 1 | 15.71 |
|  |  |  |  |  |  | Todaii | 1.42 | 1 | 1.42 | 56 | 1 |  |
| Taiwan | easy japanese | 2 | 2 | 85.2 | 4.72 | Mazii | 0.00 | 0 |  | 85 | 1 |  |
|  |  |  |  |  |  | Todaii | 4.72 | 10 | 0.47 |  |  | 15.00 |
| Taiwan | scriptpad: japanese writing | 2 | 2 | 191.0 | 3.54 | Mazii | 0.77 | 0 |  | 96 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 2.77 | 1 | 2.77 | 96 | 1 |  |
| Taiwan | maru日文五十音特訓：零基礎自學平假名、片假名、初級單字 | 2 | 2 | 84.6 | 1.97 | HeyJapan | 0.67 | 0 |  | 52 | 1 |  |
|  |  |  |  |  |  | Todaii | 1.30 | 2 | 0.65 | 33 | 2 |  |
| Taiwan | japanese writing | 2 | 2 | 136.5 | 0.54 | Mazii | 0.00 | 0 |  | 96 | 1 |  |
|  |  |  |  |  |  | Todaii | 0.54 | 0 |  | 41 | 2 |  |
| Taiwan | 日语 | 2 |  | 0.0 | 20.35 | HeyJapan | 14.54 | 31 | 0.47 |  |  |  |
|  |  |  |  |  |  | Todaii | 5.81 | 11 | 0.53 |  |  | 10.00 |
| Taiwan | 簡單日語 | 2 |  | 0.0 | 11.15 | HeyJapan | 6.12 | 8 | 0.76 |  |  |  |
|  |  |  |  |  |  | Todaii | 5.04 | 9 | 0.56 |  |  | 11.78 |
| Taiwan | jlpt n1 | 2 |  | 0.0 | 9.09 | Migii JLPT | 1.29 | 3 | 0.43 |  |  | 14.64 |
|  |  |  |  |  |  | Todaii | 7.80 | 12 | 0.65 |  |  | 10.00 |
| Taiwan | nhk easy japanese news | 2 |  | 0.0 | 5.02 | Migii JLPT | 0.22 | 0 |  |  |  | 15.00 |
|  |  |  |  |  |  | Todaii | 4.80 | 18 | 0.27 |  |  | 10.00 |
| Thailand | tadoku | 2 | 3 | 50.5 | 30.56 | Migii JLPT | 0.93 | 2 | 0.46 | 6 | 4 |  |
|  |  |  |  |  |  | Todaii | 29.64 | 109 | 0.27 | 44 | 1 |  |
| Thailand | japanese | 2 | 2 | 123.3 | 84.58 | Migii JLPT | 6.66 | 12 | 0.56 | 44 | 2 | 2.00 |
|  |  |  |  |  |  | Todaii | 77.92 | 261 | 0.30 | 79 | 1 | 11.81 |
| Thailand | jlpt | 2 | 2 | 88.2 | 25.35 | Migii JLPT | 11.55 | 41 | 0.28 | 88 | 1 | 3.00 |
|  |  |  |  |  |  | Todaii | 13.81 | 50 | 0.28 |  |  | 2.49 |
| Thailand | kanji | 2 | 2 | 137.6 | 16.93 | Migii JLPT | 11.45 | 24 | 0.48 | 84 | 1 | 2.00 |
|  |  |  |  |  |  | Todaii | 5.47 | 20 | 0.27 | 54 | 1 | 2.62 |
| Thailand | ภาษาญี่ปุ่น | 2 | 2 | 88.9 | 14.59 | Migii JLPT | 0.54 | 1 | 0.54 |  |  | 2.00 |
|  |  |  |  |  |  | Todaii | 14.05 | 49 | 0.29 | 89 | 1 | 10.55 |
| Thailand | bunpo | 2 | 2 | 66.8 | 9.28 | Migii JLPT | 6.29 | 47 | 0.13 | 30 | 1 | 2.00 |
|  |  |  |  |  |  | Todaii | 2.99 | 6 | 0.50 | 36 | 1 |  |
| Thailand | shirabe jisho | 2 | 2 | 148.4 | 7.24 | Migii JLPT | 0.95 | 3 | 0.32 | 86 | 1 | 0.60 |
|  |  |  |  |  |  | Todaii | 6.28 | 33 | 0.19 | 63 | 1 | 1.71 |
| Thailand | hiragana | 2 | 2 | 133.2 | 5.86 | Migii JLPT | 4.61 | 6 | 0.77 | 68 | 1 | 2.00 |
|  |  |  |  |  |  | Todaii | 1.25 | 3 | 0.42 | 66 | 1 | 2.62 |
| Thailand | jsho | 2 | 2 | 150.0 | 5.67 | Migii JLPT | 5.28 | 12 | 0.44 | 91 | 1 |  |
|  |  |  |  |  |  | Todaii | 0.39 | 0 |  | 59 | 2 |  |
| Thailand | mazii | 2 | 2 | 171.5 | 2.41 | Migii JLPT | 1.97 | 4 | 0.49 | 96 | 1 |  |
|  |  |  |  |  |  | Todaii | 0.44 | 1 | 0.44 | 76 | 1 |  |
| Thailand | sensei japanese | 2 | 2 | 153.2 | 1.78 | Migii JLPT | 0.31 | 1 | 0.31 | 72 | 1 |  |
|  |  |  |  |  |  | Todaii | 1.47 | 2 | 0.74 | 82 | 1 |  |
| Thailand | jlpt test | 2 | 2 | 191.0 | 1.71 | Migii JLPT | 1.22 | 9 | 0.14 | 96 | 1 |  |
|  |  |  |  |  |  | Todaii | 0.49 | 2 | 0.24 | 96 | 1 |  |
| Thailand | n3 | 2 | 2 | 171.3 | 1.28 | Migii JLPT | 1.13 | 2 | 0.57 | 96 | 1 | 3.00 |
|  |  |  |  |  |  | Todaii | 0.15 | 1 | 0.15 | 76 | 1 | 1.91 |
| Thailand | sensei: learn japanese jlpt | 2 | 2 | 142.0 | 0.89 | Migii JLPT | 0.24 | 0 |  | 71 | 2 |  |
|  |  |  |  |  |  | Todaii | 0.64 | 2 | 0.32 | 71 | 1 |  |
| Thailand | renshuu | 2 | 2 | 173.4 | 0.63 | Migii JLPT | 0.33 | 1 | 0.33 | 86 | 1 |  |
|  |  |  |  |  |  | Todaii | 0.30 | 2 | 0.15 | 87 | 1 |  |
| Thailand | japanese writing practice | 2 | 2 | 178.5 | 0.00 | Migii JLPT | 0.00 | 0 |  | 83 | 2 |  |
|  |  |  |  |  |  | Todaii | 0.00 | 0 |  | 96 | 1 |  |
| Thailand | japanese hiragana | 2 |  | 0.0 | 136.65 | Migii JLPT | 101.76 | 279 | 0.36 |  |  | 2.50 |
|  |  |  |  |  |  | Todaii | 34.89 | 124 | 0.28 |  |  | 9.52 |
| Thailand | japanese language | 2 |  | 0.0 | 1.26 | Migii JLPT | 0.55 | 1 | 0.55 |  |  | 1.50 |
|  |  |  |  |  |  | Todaii | 0.72 | 5 | 0.14 |  |  | 2.87 |
| Thailand | ภาษาญี่ปุ่น ประโยค | 2 |  | 0.0 | 0.97 | Migii JLPT | 0.46 | 0 |  |  |  | 2.00 |
|  |  |  |  |  |  | Todaii | 0.51 | 0 |  |  |  | 2.11 |
| United States | japanese | 2 | 3 | 5.5 | 160.35 | Mazii | 8.01 | 30 | 0.27 |  |  | 48.00 |
|  |  |  |  |  |  | Todaii | 152.34 | 138 | 1.10 | 6 | 5 | 10.00 |
| United States | moji | 2 | 3 | 39.5 | 38.48 | Mazii | 37.34 | 29 | 1.29 | 36 | 1 | 18.00 |
|  |  |  |  |  |  | Todaii | 1.14 | 3 | 0.38 | 4 | 4 | 21.67 |
| United States | bunpo | 3 | 3 | 15.8 | 12.87 | Mazii | 1.12 | 1 | 1.12 |  |  | 18.00 |
|  |  |  |  |  |  | Migii JLPT | 0.46 | 1 | 0.46 | 11 | 2 |  |
|  |  |  |  |  |  | Todaii | 11.29 | 21 | 0.54 | 5 | 3 | 21.67 |
| United States | todaii | 2 | 2 | 143.0 | 58.02 | Migii JLPT | 0.68 | 1 | 0.68 | 63 | 2 |  |
|  |  |  |  |  |  | Todaii | 57.35 | 407 | 0.14 | 80 | 1 | 7.88 |
| United States | jlpt | 2 | 2 | 68.8 | 55.39 | Migii JLPT | 54.23 | 102 | 0.53 | 69 | 1 | 9.33 |
|  |  |  |  |  |  | Todaii | 1.16 | 1 | 1.16 |  |  | 9.49 |
| United States | migii jlpt | 2 | 2 | 177.2 | 23.14 | Mazii | 0.61 | 0 |  | 86 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 22.53 | 130 | 0.17 | 91 | 1 |  |
| United States | takoboto | 2 | 2 | 71.9 | 15.24 | Mazii | 5.69 | 27 | 0.21 |  |  | 28.00 |
|  |  |  |  |  |  | Todaii | 9.54 | 13 | 0.73 | 72 | 1 | 21.67 |
| United States | nihongo | 2 | 2 | 50.0 | 7.05 | Mazii | 7.05 | 31 | 0.23 |  |  | 48.00 |
|  |  |  |  |  |  | Todaii | 0.00 | 0 |  | 50 | 2 | 3.61 |
| United States | todaii japanese | 2 | 2 | 94.3 | 4.43 | Migii JLPT | 3.07 | 4 | 0.77 | 42 | 1 |  |
|  |  |  |  |  |  | Todaii | 1.36 | 16 | 0.09 | 53 | 1 | 7.88 |
| United States | tofugu | 2 | 2 | 126.2 | 4.08 | Migii JLPT | 0.45 | 0 |  | 62 | 2 |  |
|  |  |  |  |  |  | Todaii | 3.63 | 4 | 0.91 | 64 | 1 |  |
| United States | kanji | 2 | 2 | 30.0 | 3.96 | Migii JLPT | 0.00 | 0 |  | 15 | 3 | 2.00 |
|  |  |  |  |  |  | Todaii | 3.96 | 1 | 3.96 | 15 | 3 |  |
| United States | jisho | 2 | 2 | 50.0 | 3.18 | Mazii | 0.05 | 2 | 0.03 | 50 | 1 | 57.73 |
|  |  |  |  |  |  | Todaii | 3.13 | 2 | 1.56 |  |  | 21.67 |
| United States | wagotabi | 2 | 2 | 40.5 | 1.58 | Mazii | 0.05 | 0 |  | 18 | 2 | 18.00 |
|  |  |  |  |  |  | Todaii | 1.53 | 2 | 0.76 | 22 | 2 |  |
| United States | oto navi | 2 | 2 | 45.0 | 1.17 | Migii JLPT | 0.00 | 0 |  | 14 | 2 |  |
|  |  |  |  |  |  | Todaii | 1.17 | 1 | 1.17 | 31 | 1 |  |
| United States | n1 | 2 | 2 | 38.6 | 0.00 | Migii JLPT | 0.00 | 0 |  | 27 | 2 | 5.00 |
|  |  |  |  |  |  | Todaii | 0.00 | 0 |  | 12 | 6 |  |
| United States | jlpt test | 2 | 1 | 91.9 | 58.32 | Migii JLPT | 40.57 | 63 | 0.64 | 92 | 1 | 7.46 |
|  |  |  |  |  |  | Todaii | 17.74 | 22 | 0.81 |  |  | 13.20 |
| United States | japanese dictionary | 2 |  | 0.0 | 50.02 | Mazii | 15.39 | 26 | 0.59 |  |  | 70.00 |
|  |  |  |  |  |  | Todaii | 34.63 | 43 | 0.81 |  |  | 15.00 |
| United States | japanese grammar | 2 |  | 0.0 | 3.81 | Migii JLPT | 0.48 | 1 | 0.48 |  |  | 2.00 |
|  |  |  |  |  |  | Todaii | 3.33 | 5 | 0.67 |  |  | 1.50 |
| United States | jlpt n5 | 2 |  | 0.0 | 3.13 | Migii JLPT | 2.15 | 4 | 0.54 |  |  | 8.00 |
|  |  |  |  |  |  | Todaii | 0.99 | 0 |  |  |  | 9.49 |
| Vietnam | mazii | 2 | 3 | 78.3 | 123.16 | Mazii | 118.39 | 2470 | 0.05 | 67 | 1 | 4.00 |
|  |  |  |  |  |  | Migii JLPT | 4.77 | 18 | 0.27 | 11 | 2 |  |
| Vietnam | học tiếng nhật | 2 | 3 | 59.5 | 29.37 | Mazii | 26.19 | 109 | 0.24 | 26 | 1 | 1.00 |
|  |  |  |  |  |  | Migii JLPT | 3.19 | 5 | 0.64 | 34 | 1 | 3.00 |
| Vietnam | bucha học tiếng nhật | 2 | 3 | 64.8 | 1.17 | Mazii | 0.97 | 0 |  | 22 | 2 |  |
|  |  |  |  |  |  | Migii JLPT | 0.20 | 1 | 0.20 | 42 | 2 |  |
| Vietnam | kanji | 2 | 2 | 69.2 | 28.42 | Mazii | 8.83 | 47 | 0.19 |  |  | 4.00 |
|  |  |  |  |  |  | Migii JLPT | 19.59 | 95 | 0.21 | 69 | 1 | 5.79 |
| Vietnam | maji | 2 | 2 | 106.8 | 26.59 | Mazii | 23.89 | 459 | 0.05 | 68 | 1 | 2.00 |
|  |  |  |  |  |  | Migii JLPT | 2.70 | 19 | 0.14 | 39 | 1 |  |
| Vietnam | minna no nihongo | 2 | 2 | 124.7 | 20.85 | Mazii | 0.46 | 4 | 0.11 | 49 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 20.39 | 85 | 0.24 | 76 | 1 | 4.74 |
| Vietnam | app học tiếng nhật | 2 | 2 | 37.4 | 10.64 | Mazii | 0.62 | 3 | 0.21 |  |  | 0.70 |
|  |  |  |  |  |  | Migii JLPT | 10.02 | 48 | 0.21 | 37 | 1 |  |
| Vietnam | mazzi | 2 | 2 | 109.0 | 10.64 | Mazii | 2.65 | 100 | 0.03 | 40 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 7.99 | 58 | 0.14 | 69 | 1 |  |
| Vietnam | app tiếng nhật | 2 | 2 | 76.4 | 6.60 | Mazii | 5.07 | 26 | 0.19 |  |  | 0.80 |
|  |  |  |  |  |  | Migii JLPT | 1.54 | 11 | 0.14 | 76 | 1 |  |
| Vietnam | tiếng nhật | 2 | 2 | 88.3 | 6.57 | Mazii | 6.00 | 32 | 0.19 | 32 | 1 | 1.09 |
|  |  |  |  |  |  | Migii JLPT | 0.58 | 3 | 0.19 | 57 | 1 | 3.00 |
| Vietnam | từ vựng tiếng nhật | 2 | 2 | 91.6 | 5.06 | Mazii | 1.28 | 9 | 0.14 |  |  | 5.00 |
|  |  |  |  |  |  | Migii JLPT | 3.78 | 15 | 0.25 | 92 | 1 | 6.50 |
| Vietnam | từ điển tiếng nhật | 2 | 2 | 72.0 | 2.53 | Mazii | 2.42 | 13 | 0.19 |  |  | 5.00 |
|  |  |  |  |  |  | Migii JLPT | 0.10 | 1 | 0.10 | 72 | 1 |  |
| Vietnam | vnjpclub | 2 | 2 | 110.4 | 1.79 | Mazii | 0.18 | 1 | 0.18 | 42 | 2 |  |
|  |  |  |  |  |  | Migii JLPT | 1.61 | 5 | 0.32 | 68 | 1 |  |
| Vietnam | hey japan | 2 | 2 | 116.2 | 1.43 | Mazii | 0.17 | 0 |  | 57 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 1.25 | 4 | 0.31 | 59 | 1 |  |
| Vietnam | irodori | 2 | 2 | 86.5 | 0.47 | Mazii | 0.00 | 0 |  | 30 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 0.47 | 4 | 0.12 | 56 | 1 |  |
| Vietnam | poro | 2 | 2 | 95.0 | 0.33 | Mazii | 0.10 | 1 | 0.10 | 34 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 0.23 | 2 | 0.11 | 61 | 1 |  |
| Vietnam | todaii japanese | 2 | 2 | 60.0 | 0.25 | Mazii | 0.00 | 0 |  | 33 | 1 |  |
|  |  |  |  |  |  | Migii JLPT | 0.25 | 1 | 0.25 | 27 | 1 |  |
| Vietnam | học kanji tiếng nhật | 2 |  | 0.0 | 32.95 | Mazii | 31.10 | 230 | 0.14 |  |  | 0.87 |
|  |  |  |  |  |  | Migii JLPT | 1.85 | 7 | 0.26 |  |  | 6.00 |