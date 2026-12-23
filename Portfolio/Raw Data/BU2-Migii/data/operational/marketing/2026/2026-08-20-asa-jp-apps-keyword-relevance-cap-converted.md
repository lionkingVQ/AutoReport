# ASA — Phân tích mức độ phù hợp từ khóa & CPA cap (Mazii / Migii JLPT / HeyJapan / Todaii)

> ⚠️ **Đã thay thế** — dùng `2026-08-20-asa-jp-keyword-recommendation-final-converted.md` thay cho file này.

- **Nguồn**: `eUp_bid.xlsx` + `eUp_SOV(all position).xlsx`, Apple Search Ads, 2026-07-21 → 2026-08-19
- **Phương pháp tier**: xem `reports/analysis/2026-08-20-asa-jp-keyword-relevance-cpa-cap-audit.md` mục 3.1
- **Cap** = Blended CPA thực tế của app đó trên đúng tier đó (toàn bộ 7 thị trường) × 1.25
- **Tổng số dòng**: 149

## Data

| Country | Keyword | Spend | Cost leader (CPA rẻ nhất) | Fit leader (ưu tiên tier) | Conflict? | App | Tier | CPA | Cap (tier) | Trong cap? | Installs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Taiwan | jlpt | 477.67 | Migii JLPT | Migii JLPT |  | HeyJapan | Low fit | 1.083 | 1.313 | ✓ | 20 |
|  |  |  |  |  |  | Migii JLPT | Core fit | 0.732 | 0.390 | ✗ | 610 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.955 | 0.753 | ✗ | 10 |
| Japan | mazii | 473.17 | Mazii | Mazii |  | Mazii | Brand | 0.182 | 0.156 | ✗ | 2567 |
|  |  |  |  |  |  | Migii JLPT | Cross-brand (nội bộ) | 0.688 | 0.849 | ✓ | 7 |
| Taiwan | 日文 | 436.30 | Mazii | Todaii | CÓ | HeyJapan | Adjacent fit | 0.785 | 0.881 | ✓ | 68 |
|  |  |  |  |  |  | Mazii | Low fit | 0.377 | 0.643 | ✓ | 6 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.966 | 0.338 | ✗ | 106 |
|  |  |  |  |  |  | Todaii | Core fit | 0.943 | 0.844 | ✗ | 295 |
| Taiwan | 日文學習 | 407.57 | HeyJapan | Todaii | CÓ | HeyJapan | Adjacent fit | 0.741 | 0.881 | ✓ | 48 |
|  |  |  |  |  |  | Migii JLPT | Low fit |  | 0.338 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Core fit | 0.988 | 0.844 | ✗ | 376 |
| Taiwan | 日文單字 | 297.63 | HeyJapan | Mazii | CÓ | HeyJapan | Adjacent fit | 0.570 | 0.881 | ✓ | 71 |
|  |  |  |  |  |  | Mazii | Core fit | 0.939 | 0.677 | ✗ | 96 |
|  |  |  |  |  |  | Migii JLPT | Adjacent fit | 0.633 | 0.515 | ✗ | 211 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.883 | 0.753 | ✗ | 38 |
| Taiwan | 學日文 | 197.96 | Todaii | Todaii |  | HeyJapan | Adjacent fit | 0.918 | 0.881 | ✗ | 161 |
|  |  |  |  |  |  | Todaii | Core fit | 0.660 | 0.844 | ✓ | 76 |
| Hong Kong | 日文 | 164.96 | Mazii | Todaii | CÓ | Mazii | Low fit | 0.131 | 0.643 | ✓ | 4 |
|  |  |  |  |  |  | Todaii | Core fit | 0.682 | 0.844 | ✓ | 241 |
| United States | japanese | 160.35 | Mazii | Todaii | CÓ | Mazii | Low fit | 0.267 | 0.643 | ✓ | 30 |
|  |  |  |  |  |  | Todaii | Core fit | 1.104 | 0.844 | ✗ | 138 |
| Taiwan | mazii | 153.03 | Mazii | Mazii |  | Mazii | Brand | 0.193 | 0.156 | ✗ | 768 |
|  |  |  |  |  |  | Migii JLPT | Cross-brand (nội bộ) | 0.486 | 0.849 | ✓ | 4 |
|  |  |  |  |  |  | Todaii | Cross-brand (nội bộ) | 1.007 | 0.665 | ✗ | 3 |
| Thailand | japanese hiragana | 136.65 | Todaii | Todaii |  | Migii JLPT | Low fit | 0.365 | 0.338 | ✗ | 279 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.281 | 0.753 | ✓ | 124 |
| Taiwan | 日語 | 125.12 | HeyJapan | Todaii | CÓ | HeyJapan | Adjacent fit | 0.388 | 0.881 | ✓ | 26 |
|  |  |  |  |  |  | Mazii | Low fit | 0.433 | 0.643 | ✓ | 8 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 1.173 | 0.338 | ✗ | 35 |
|  |  |  |  |  |  | Todaii | Core fit | 0.801 | 0.844 | ✓ | 88 |
| Taiwan | tadoku | 123.30 | Todaii | Todaii |  | Mazii | Low fit | 0.940 | 0.643 | ✗ | 10 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.816 | 0.338 | ✗ | 51 |
|  |  |  |  |  |  | Todaii | Core fit | 0.786 | 0.844 | ✓ | 92 |
| Vietnam | mazii | 123.16 | Mazii | Mazii |  | Mazii | Brand | 0.048 | 0.156 | ✓ | 2470 |
|  |  |  |  |  |  | Migii JLPT | Cross-brand (nội bộ) | 0.265 | 0.849 | ✓ | 18 |
| Japan | học tiếng nhật | 123.14 | Mazii | Mazii |  | Mazii | Low fit | 0.555 | 0.643 | ✓ | 221 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.251 | 0.338 | ✓ | 2 |
| Korea | 일본어 | 107.76 | Migii JLPT | Todaii | CÓ | Migii JLPT | Low fit | 0.252 | 0.338 | ✓ | 18 |
|  |  |  |  |  |  | Todaii | Core fit | 0.759 | 0.844 | ✓ | 136 |
| Taiwan | japanese | 100.04 | HeyJapan | Todaii | CÓ | HeyJapan | Adjacent fit | 0.419 | 0.881 | ✓ | 74 |
|  |  |  |  |  |  | Mazii | Low fit | 0.685 | 0.643 | ✗ | 17 |
|  |  |  |  |  |  | Todaii | Core fit | 0.624 | 0.844 | ✓ | 92 |
| Thailand | japanese | 84.58 | Todaii | Todaii |  | Migii JLPT | Low fit | 0.555 | 0.338 | ✗ | 12 |
|  |  |  |  |  |  | Todaii | Core fit | 0.299 | 0.844 | ✓ | 261 |
| Taiwan | moji | 78.77 | Migii JLPT | Migii JLPT |  | Mazii | Conquesting | 0.659 | 0.577 | ✗ | 98 |
|  |  |  |  |  |  | Migii JLPT | Conquesting | 0.442 | 0.358 | ✗ | 22 |
|  |  |  |  |  |  | Todaii | Conquesting | 0.633 | 0.731 | ✓ | 7 |
| Taiwan | 日語學習 | 77.10 | Todaii | Todaii |  | HeyJapan | Adjacent fit | 1.171 | 0.881 | ✗ | 8 |
|  |  |  |  |  |  | Mazii | Low fit | 1.512 | 0.643 | ✗ | 3 |
|  |  |  |  |  |  | Todaii | Core fit | 0.916 | 0.844 | ✗ | 69 |
| Japan | kanji | 76.03 | Migii JLPT | Mazii | CÓ | Mazii | Core fit | 0.858 | 0.677 | ✗ | 87 |
|  |  |  |  |  |  | Migii JLPT | Adjacent fit | 0.350 | 0.515 | ✓ | 4 |
| Taiwan | 五十音輕鬆學 | 70.61 | Migii JLPT | HeyJapan | CÓ | HeyJapan | Core fit | 0.937 | 0.929 | ✗ | 49 |
|  |  |  |  |  |  | Mazii | Adjacent fit | 0.887 | 0.241 | ✗ | 15 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.461 | 0.338 | ✗ | 6 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.509 | 0.753 | ✓ | 17 |
| Taiwan | moji辭書: 日文學習字典 | 67.22 | Todaii | Todaii |  | HeyJapan | Conquesting |  | 0.905 | ✗ | 0 |
|  |  |  |  |  |  | Mazii | Conquesting | 0.635 | 0.577 | ✗ | 64 |
|  |  |  |  |  |  | Migii JLPT | Conquesting | 0.600 | 0.358 | ✗ | 11 |
|  |  |  |  |  |  | Todaii | Conquesting | 0.592 | 0.731 | ✓ | 33 |
| Taiwan | mazii 辞書: 日語學習詞典 | 66.33 | Mazii | Mazii |  | Mazii | Brand | 0.184 | 0.156 | ✗ | 358 |
|  |  |  |  |  |  | Migii JLPT | Cross-brand (nội bộ) | 0.426 | 0.849 | ✓ | 1 |
| Taiwan | 五十音 | 65.87 | Migii JLPT | HeyJapan | CÓ | HeyJapan | Core fit | 0.698 | 0.929 | ✓ | 56 |
|  |  |  |  |  |  | Mazii | Adjacent fit | 1.372 | 0.241 | ✗ | 7 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.260 | 0.338 | ✓ | 66 |
|  |  |  |  |  |  | Todaii | Adjacent fit |  | 0.753 | ✗ | 0 |
| Taiwan | kana | 62.63 | Migii JLPT | HeyJapan | CÓ | HeyJapan | Core fit | 0.438 | 0.929 | ✓ | 115 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.299 | 0.338 | ✓ | 41 |
| Korea | jlpt | 58.52 | Migii JLPT | Migii JLPT |  | Migii JLPT | Core fit | 0.402 | 0.390 | ✗ | 85 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.762 | 0.753 | ✗ | 32 |
| United States | jlpt test | 58.32 | Migii JLPT | Migii JLPT |  | Migii JLPT | Core fit | 0.644 | 0.390 | ✗ | 63 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.806 | 0.753 | ✗ | 22 |
| United States | todaii | 58.02 | Todaii | Todaii |  | Migii JLPT | Cross-brand (nội bộ) | 0.675 | 0.849 | ✓ | 1 |
|  |  |  |  |  |  | Todaii | Brand | 0.141 | 0.152 | ✓ | 407 |
| Taiwan | 50音 | 56.75 | Migii JLPT | HeyJapan | CÓ | HeyJapan | Core fit | 1.054 | 0.929 | ✗ | 38 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.489 | 0.338 | ✗ | 18 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 1.312 | 0.753 | ✗ | 6 |
| United States | jlpt | 55.39 | Migii JLPT | Migii JLPT |  | Migii JLPT | Core fit | 0.532 | 0.390 | ✗ | 102 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 1.159 | 0.753 | ✗ | 1 |
| Hong Kong | moji | 55.35 | Todaii | Todaii |  | Migii JLPT | Conquesting | 1.062 | 0.358 | ✗ | 40 |
|  |  |  |  |  |  | Todaii | Conquesting | 0.804 | 0.731 | ✗ | 16 |
| Japan | nihongo | 52.50 | Migii JLPT | Migii JLPT |  | Mazii | Low fit | 0.499 | 0.643 | ✓ | 95 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.422 | 0.338 | ✗ | 12 |
| United States | japanese dictionary | 50.02 | Mazii | Mazii |  | Mazii | Core fit | 0.592 | 0.677 | ✓ | 26 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.805 | 0.753 | ✗ | 43 |
| Taiwan | 大家的日本語 | 45.46 | HeyJapan | HeyJapan |  | HeyJapan | Core fit | 0.626 | 0.929 | ✓ | 50 |
|  |  |  |  |  |  | Mazii | Adjacent fit |  | 0.241 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.798 | 0.338 | ✗ | 12 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.760 | 0.753 | ✗ | 6 |
| Taiwan | moji test | 39.36 | Migii JLPT | Migii JLPT |  | Mazii | Conquesting | 0.759 | 0.577 | ✗ | 3 |
|  |  |  |  |  |  | Migii JLPT | Conquesting | 0.475 | 0.358 | ✗ | 78 |
| Taiwan | anki 日文 | 38.50 | Todaii | Todaii |  | Mazii | Conquesting | 9.122 | 0.577 | ✗ | 1 |
|  |  |  |  |  |  | Migii JLPT | Conquesting | 1.159 | 0.358 | ✗ | 15 |
|  |  |  |  |  |  | Todaii | Conquesting | 0.705 | 0.731 | ✓ | 17 |
| United States | moji | 38.48 | Todaii | Todaii |  | Mazii | Conquesting | 1.288 | 0.577 | ✗ | 29 |
|  |  |  |  |  |  | Todaii | Conquesting | 0.380 | 0.731 | ✓ | 3 |
| Vietnam | học kanji tiếng nhật | 32.95 | Mazii | Mazii |  | Mazii | Core fit | 0.135 | 0.677 | ✓ | 230 |
|  |  |  |  |  |  | Migii JLPT | Adjacent fit | 0.264 | 0.515 | ✓ | 7 |
| Thailand | tadoku | 30.56 | Todaii | Todaii |  | Migii JLPT | Low fit | 0.463 | 0.338 | ✗ | 2 |
|  |  |  |  |  |  | Todaii | Core fit | 0.272 | 0.844 | ✓ | 109 |
| Vietnam | học tiếng nhật | 29.37 | Mazii | Mazii |  | Mazii | Low fit | 0.240 | 0.643 | ✓ | 109 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.637 | 0.338 | ✗ | 5 |
| Taiwan | sensei japanese | 28.89 | Todaii | Todaii |  | HeyJapan | Conquesting |  | 0.905 | ✗ | 0 |
|  |  |  |  |  |  | Mazii | Conquesting | 1.297 | 0.577 | ✗ | 6 |
|  |  |  |  |  |  | Migii JLPT | Conquesting |  | 0.358 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Conquesting | 0.674 | 0.731 | ✓ | 27 |
| Vietnam | kanji | 28.42 | Mazii | Mazii |  | Mazii | Core fit | 0.188 | 0.677 | ✓ | 47 |
|  |  |  |  |  |  | Migii JLPT | Adjacent fit | 0.206 | 0.515 | ✓ | 95 |
| Vietnam | maji | 26.59 | Mazii | Mazii |  | Mazii | Brand | 0.052 | 0.156 | ✓ | 459 |
|  |  |  |  |  |  | Migii JLPT | Cross-brand (nội bộ) | 0.142 | 0.849 | ✓ | 19 |
| Thailand | jlpt | 25.35 | Todaii | Migii JLPT | CÓ | Migii JLPT | Core fit | 0.282 | 0.390 | ✓ | 41 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.276 | 0.753 | ✓ | 50 |
| Korea | japanese | 24.76 | Migii JLPT | Todaii | CÓ | Migii JLPT | Low fit | 0.330 | 0.338 | ✓ | 16 |
|  |  |  |  |  |  | Todaii | Core fit | 0.415 | 0.844 | ✓ | 47 |
| Taiwan | 日本語 | 24.33 | Mazii | Todaii | CÓ | Mazii | Low fit | 0.560 | 0.643 | ✓ | 8 |
|  |  |  |  |  |  | Todaii | Core fit | 0.827 | 0.844 | ✓ | 24 |
| Korea | 일본어 한자 | 24.33 | Todaii | Todaii |  | Migii JLPT | Low fit | 1.931 | 0.338 | ✗ | 1 |
|  |  |  |  |  |  | Todaii | Core fit | 0.546 | 0.844 | ✓ | 41 |
| Taiwan | nihongo | 24.23 | Migii JLPT | Migii JLPT |  | Mazii | Low fit |  | 0.643 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.229 | 0.338 | ✓ | 106 |
| Taiwan | migii jlpt | 23.45 | Migii JLPT | Migii JLPT |  | Mazii | Cross-brand (nội bộ) | 0.488 | 0.304 | ✗ | 15 |
|  |  |  |  |  |  | Migii JLPT | Brand | 0.112 | 0.100 | ✗ | 144 |
| United States | migii jlpt | 23.14 | Migii JLPT | Migii JLPT |  | Mazii | Cross-brand (nội bộ) |  | 0.304 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Brand | 0.173 | 0.100 | ✗ | 130 |
| Taiwan | 學日語 | 21.97 | HeyJapan | Todaii | CÓ | HeyJapan | Adjacent fit | 0.775 | 0.881 | ✓ | 25 |
|  |  |  |  |  |  | Todaii | Core fit | 0.863 | 0.844 | ✗ | 3 |
| Vietnam | minna no nihongo | 20.85 | Mazii | Mazii |  | Mazii | Adjacent fit | 0.114 | 0.241 | ✓ | 4 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.240 | 0.338 | ✓ | 85 |
| Hong Kong | moji辭書: 日文實用字典 | 20.37 | Todaii | Todaii |  | Migii JLPT | Conquesting | 0.998 | 0.358 | ✗ | 16 |
|  |  |  |  |  |  | Todaii | Conquesting | 0.629 | 0.731 | ✓ | 7 |
| Taiwan | 日语 | 20.35 | HeyJapan | Todaii | CÓ | HeyJapan | Adjacent fit | 0.469 | 0.881 | ✓ | 31 |
|  |  |  |  |  |  | Todaii | Core fit | 0.528 | 0.844 | ✓ | 11 |
| Taiwan | 學習日文 | 19.87 | Todaii | Todaii |  | HeyJapan | Adjacent fit | 1.268 | 0.881 | ✗ | 6 |
|  |  |  |  |  |  | Todaii | Core fit | 0.721 | 0.844 | ✓ | 17 |
| Hong Kong | 日語 | 17.94 | Mazii | Todaii | CÓ | Mazii | Low fit | 0.187 | 0.643 | ✓ | 4 |
|  |  |  |  |  |  | Todaii | Core fit | 0.781 | 0.844 | ✓ | 22 |
| Thailand | kanji | 16.93 | Todaii | Todaii |  | Migii JLPT | Adjacent fit | 0.477 | 0.515 | ✓ | 24 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.274 | 0.753 | ✓ | 20 |
| Hong Kong | 日文單字 | 16.36 | Todaii | Todaii |  | Migii JLPT | Adjacent fit | 1.828 | 0.515 | ✗ | 3 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.639 | 0.753 | ✓ | 17 |
| Taiwan | 日語達人 | 16.33 | HeyJapan | HeyJapan |  | HeyJapan | Adjacent fit | 0.809 | 0.881 | ✓ | 14 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.835 | 0.338 | ✗ | 6 |
| United States | takoboto | 15.24 | Mazii | Mazii |  | Mazii | Conquesting | 0.211 | 0.577 | ✓ | 27 |
|  |  |  |  |  |  | Todaii | Conquesting | 0.734 | 0.731 | ✗ | 13 |
| Japan | riki nihongo | 14.97 | Migii JLPT | Migii JLPT |  | Mazii | Conquesting |  | 0.577 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Conquesting | 0.517 | 0.358 | ✗ | 28 |
| Thailand | ภาษาญี่ปุ่น | 14.59 | Todaii | Todaii |  | Migii JLPT | Low fit | 0.541 | 0.338 | ✗ | 1 |
|  |  |  |  |  |  | Todaii | Core fit | 0.287 | 0.844 | ✓ | 49 |
| Korea | jlpt n4 | 14.21 | Migii JLPT | Migii JLPT |  | Migii JLPT | Core fit | 0.251 | 0.390 | ✓ | 21 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.993 | 0.753 | ✗ | 9 |
| Japan | kanji lookup | 13.28 | Migii JLPT | Mazii | CÓ | Mazii | Core fit | 0.703 | 0.677 | ✗ | 4 |
|  |  |  |  |  |  | Migii JLPT | Adjacent fit | 0.476 | 0.515 | ✓ | 22 |
| United States | bunpo | 12.87 | Todaii | Todaii |  | Mazii | Conquesting | 1.117 | 0.577 | ✗ | 1 |
|  |  |  |  |  |  | Migii JLPT | Conquesting | 0.464 | 0.358 | ✗ | 1 |
|  |  |  |  |  |  | Todaii | Conquesting | 0.537 | 0.731 | ✓ | 21 |
| Taiwan | migii | 12.05 | Migii JLPT | Todaii | CÓ | Mazii | Low fit |  | 0.643 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.200 | 0.338 | ✓ | 51 |
|  |  |  |  |  |  | Todaii | Core fit | 0.609 | 0.844 | ✓ | 3 |
| Taiwan | 簡單日語 | 11.15 | Todaii | Todaii |  | HeyJapan | Adjacent fit | 0.764 | 0.881 | ✓ | 8 |
|  |  |  |  |  |  | Todaii | Core fit | 0.560 | 0.844 | ✓ | 9 |
| Korea | jlpt 단어 | 11.08 | Migii JLPT | Migii JLPT |  | Migii JLPT | Core fit | 0.156 | 0.390 | ✓ | 16 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.613 | 0.753 | ✓ | 14 |
| Vietnam | mazzi | 10.64 | Mazii | Mazii |  | Mazii | Brand | 0.027 | 0.156 | ✓ | 100 |
|  |  |  |  |  |  | Migii JLPT | Cross-brand (nội bộ) | 0.138 | 0.849 | ✓ | 58 |
| Vietnam | app học tiếng nhật | 10.64 | Mazii | Mazii |  | Mazii | Low fit | 0.207 | 0.643 | ✓ | 3 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.209 | 0.338 | ✓ | 48 |
| Hong Kong | jlpt | 10.24 | Migii JLPT | Migii JLPT |  | Migii JLPT | Core fit | 0.571 | 0.390 | ✗ | 4 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.612 | 0.753 | ✓ | 13 |
| Korea | 회독jlpt | 9.87 | Todaii | Migii JLPT | CÓ | Migii JLPT | Core fit | 0.880 | 0.390 | ✗ | 4 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.454 | 0.753 | ✓ | 14 |
| Korea | jlpt n3 | 9.79 | Migii JLPT | Migii JLPT |  | Migii JLPT | Core fit | 0.258 | 0.390 | ✓ | 17 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.415 | 0.753 | ✓ | 13 |
| Thailand | bunpo | 9.28 | Migii JLPT | Migii JLPT |  | Migii JLPT | Conquesting | 0.134 | 0.358 | ✓ | 47 |
|  |  |  |  |  |  | Todaii | Conquesting | 0.499 | 0.731 | ✓ | 6 |
| Taiwan | jlpt n1 | 9.09 | Migii JLPT | Migii JLPT |  | Migii JLPT | Core fit | 0.429 | 0.390 | ✗ | 3 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.650 | 0.753 | ✓ | 12 |
| Hong Kong | 日本語 | 7.46 | Mazii | Todaii | CÓ | Mazii | Low fit | 0.166 | 0.643 | ✓ | 4 |
|  |  |  |  |  |  | Todaii | Core fit | 0.485 | 0.844 | ✓ | 14 |
| Korea | jlpt n2 | 7.25 | Migii JLPT | Migii JLPT |  | Migii JLPT | Core fit | 0.253 | 0.390 | ✓ | 13 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.566 | 0.753 | ✓ | 7 |
| Thailand | shirabe jisho | 7.24 | Todaii | Todaii |  | Migii JLPT | Conquesting | 0.318 | 0.358 | ✓ | 3 |
|  |  |  |  |  |  | Todaii | Conquesting | 0.190 | 0.731 | ✓ | 33 |
| Korea | jlpt n1 | 7.24 | Migii JLPT | Migii JLPT |  | Migii JLPT | Core fit | 0.284 | 0.390 | ✓ | 12 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.548 | 0.753 | ✓ | 7 |
| Taiwan | chopin jlpt | 7.16 | Migii JLPT | Migii JLPT |  | Migii JLPT | Conquesting | 0.521 | 0.358 | ✗ | 11 |
|  |  |  |  |  |  | Todaii | Conquesting | 1.424 | 0.731 | ✗ | 1 |
| Japan | kanji study | 7.08 | Migii JLPT | Migii JLPT |  | Mazii | Conquesting |  | 0.577 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Conquesting | 0.544 | 0.358 | ✗ | 13 |
| United States | nihongo | 7.05 | Mazii | Mazii |  | Mazii | Low fit | 0.227 | 0.643 | ✓ | 31 |
|  |  |  |  |  |  | Todaii | Core fit |  | 0.844 | ✗ | 0 |
| Korea | 듀오링고 일본어 | 6.84 | Todaii | Todaii |  | Migii JLPT | Low fit | 0.673 | 0.338 | ✗ | 1 |
|  |  |  |  |  |  | Todaii | Core fit | 1.234 | 0.844 | ✗ | 5 |
| Korea | 이로이로 jlpt | 6.75 | Todaii | Todaii |  | Migii JLPT | Core fit |  | 0.390 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.965 | 0.753 | ✗ | 7 |
| Taiwan | todaii | 6.74 | Todaii | Todaii |  | Mazii | Cross-brand (nội bộ) | 1.118 | 0.304 | ✗ | 2 |
|  |  |  |  |  |  | Todaii | Brand | 0.067 | 0.152 | ✓ | 67 |
| Japan | hiragana and katakana | 6.72 | Migii JLPT | Mazii | CÓ | Mazii | Adjacent fit | 0.861 | 0.241 | ✗ | 7 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.231 | 0.338 | ✓ | 3 |
| Vietnam | app tiếng nhật | 6.60 | Migii JLPT | Migii JLPT |  | Mazii | Low fit | 0.195 | 0.643 | ✓ | 26 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.140 | 0.338 | ✓ | 11 |
| Vietnam | tiếng nhật | 6.57 | Mazii | Mazii |  | Mazii | Low fit | 0.187 | 0.643 | ✓ | 32 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.192 | 0.338 | ✓ | 3 |
| Korea | jlpt 시험 | 6.17 | Migii JLPT | Migii JLPT |  | Migii JLPT | Core fit | 0.140 | 0.390 | ✓ | 13 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.870 | 0.753 | ✗ | 5 |
| Thailand | hiragana | 5.86 | Todaii | Todaii |  | Migii JLPT | Low fit | 0.769 | 0.338 | ✗ | 6 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.416 | 0.753 | ✓ | 3 |
| Thailand | jsho | 5.67 | Migii JLPT | Migii JLPT |  | Migii JLPT | Conquesting | 0.440 | 0.358 | ✗ | 12 |
|  |  |  |  |  |  | Todaii | Conquesting |  | 0.731 | ✗ | 0 |
| Vietnam | từ vựng tiếng nhật | 5.06 | Mazii | Mazii |  | Mazii | Core fit | 0.142 | 0.677 | ✓ | 9 |
|  |  |  |  |  |  | Migii JLPT | Adjacent fit | 0.252 | 0.515 | ✓ | 15 |
| Taiwan | nhk easy japanese news | 5.02 | Todaii | Todaii |  | Migii JLPT | Conquesting |  | 0.358 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Conquesting | 0.267 | 0.731 | ✓ | 18 |
| Hong Kong | jlpt n4 | 4.81 | Todaii | Todaii |  | Migii JLPT | Core fit |  | 0.390 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.541 | 0.753 | ✓ | 8 |
| Taiwan | easy japanese | 4.72 | Todaii | Todaii |  | Mazii | Low fit |  | 0.643 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Core fit | 0.472 | 0.844 | ✓ | 10 |
| Japan | 日本語能力試験 | 4.54 | Migii JLPT | Migii JLPT |  | Mazii | Low fit |  | 0.643 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.324 | 0.338 | ✓ | 14 |
| Korea | jlpt plus | 4.48 | Todaii | Todaii |  | Migii JLPT | Core fit | 0.328 | 0.390 | ✓ | 1 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.377 | 0.753 | ✓ | 11 |
| United States | todaii japanese | 4.43 | Todaii | Todaii |  | Migii JLPT | Cross-brand (nội bộ) | 0.767 | 0.849 | ✓ | 4 |
|  |  |  |  |  |  | Todaii | Brand | 0.085 | 0.152 | ✓ | 16 |
| Japan | migii | 4.37 | Migii JLPT | Migii JLPT |  | Mazii | Low fit |  | 0.643 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.155 | 0.338 | ✓ | 22 |
| Hong Kong | jlpt n2 | 4.30 | Todaii | Todaii |  | Migii JLPT | Core fit | 0.234 | 0.390 | ✓ | 1 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 1.018 | 0.753 | ✗ | 4 |
| United States | tofugu | 4.08 | Todaii | Todaii |  | Migii JLPT | Low fit |  | 0.338 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Core fit | 0.908 | 0.844 | ✗ | 4 |
| Taiwan | moji閱讀 | 3.98 | Mazii | Mazii |  | Mazii | Conquesting | 0.189 | 0.577 | ✓ | 17 |
|  |  |  |  |  |  | Migii JLPT | Conquesting | 0.193 | 0.358 | ✓ | 4 |
| United States | kanji | 3.96 | None | None |  | Migii JLPT | Adjacent fit |  | 0.515 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 3.959 | 0.753 | ✗ | 1 |
| Japan | 日本語 | 3.86 | Migii JLPT | Migii JLPT |  | Mazii | Low fit | 0.333 | 0.643 | ✓ | 1 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.706 | 0.338 | ✗ | 5 |
| Korea | 한자 | 3.82 | None | None |  | Migii JLPT | Low fit |  | 0.338 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Core fit | 1.910 | 0.844 | ✗ | 2 |
| United States | japanese grammar | 3.81 | Todaii | Todaii |  | Migii JLPT | Low fit | 0.480 | 0.338 | ✗ | 1 |
|  |  |  |  |  |  | Todaii | Core fit | 0.666 | 0.844 | ✓ | 5 |
| Japan | my jlpt | 3.78 | Migii JLPT | Migii JLPT |  | Mazii | Adjacent fit |  | 0.241 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Core fit | 0.197 | 0.390 | ✓ | 14 |
| Taiwan | scriptpad: japanese writing | 3.54 | None | None |  | Mazii | Low fit |  | 0.643 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 2.766 | 0.338 | ✗ | 1 |
| Japan | kana | 3.54 | Mazii | Mazii |  | Mazii | Adjacent fit | 1.178 | 0.241 | ✗ | 3 |
|  |  |  |  |  |  | Migii JLPT | Low fit |  | 0.338 | ✗ | 0 |
| Japan | migi jlpt | 3.30 | Migii JLPT | Migii JLPT |  | Mazii | Adjacent fit |  | 0.241 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Core fit | 0.409 | 0.390 | ✗ | 7 |
| Japan | mimikara | 3.18 | Migii JLPT | Migii JLPT |  | Mazii | Conquesting |  | 0.577 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Conquesting | 0.636 | 0.358 | ✗ | 5 |
| United States | jisho | 3.18 | None | None |  | Mazii | Conquesting | 0.025 | 0.577 | ✓ | 2 |
|  |  |  |  |  |  | Todaii | Conquesting | 1.563 | 0.731 | ✗ | 2 |
| United States | jlpt n5 | 3.13 | Migii JLPT | Migii JLPT |  | Migii JLPT | Core fit | 0.537 | 0.390 | ✗ | 4 |
|  |  |  |  |  |  | Todaii | Adjacent fit |  | 0.753 | ✗ | 0 |
| Japan | myjlpt | 2.85 | Migii JLPT | Migii JLPT |  | Mazii | Adjacent fit |  | 0.241 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Core fit | 0.338 | 0.390 | ✓ | 6 |
| Vietnam | từ điển tiếng nhật | 2.53 | Mazii | Mazii |  | Mazii | Core fit | 0.186 | 0.677 | ✓ | 13 |
|  |  |  |  |  |  | Migii JLPT | Adjacent fit | 0.105 | 0.515 | ✓ | 1 |
| Hong Kong | jlpt n5 | 2.48 | Todaii | Todaii |  | Migii JLPT | Core fit |  | 0.390 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.195 | 0.753 | ✓ | 8 |
| Japan | micii | 2.42 | Migii JLPT | Migii JLPT |  | Mazii | Low fit |  | 0.643 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.235 | 0.338 | ✓ | 7 |
| Thailand | mazii | 2.41 | Migii JLPT | Migii JLPT |  | Migii JLPT | Cross-brand (nội bộ) | 0.493 | 0.849 | ✓ | 4 |
|  |  |  |  |  |  | Todaii | Cross-brand (nội bộ) | 0.436 | 0.665 | ✓ | 1 |
| Taiwan | 壽司日檢 - 5 分鐘 n5 n4 n3 n2 n1 單字 | 2.35 | None | None |  | HeyJapan | Low fit |  | 1.313 | ✗ | 0 |
|  |  |  |  |  |  | Mazii | Adjacent fit |  | 0.241 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Core fit | 0.285 | 0.390 | ✓ | 2 |
|  |  |  |  |  |  | Todaii | Adjacent fit |  | 0.753 | ✗ | 0 |
| Japan | 日本語の森 | 2.14 | Migii JLPT | Migii JLPT |  | Mazii | Low fit | 0.827 | 0.643 | ✗ | 2 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.122 | 0.338 | ✓ | 4 |
| Taiwan | maru日文五十音特訓：零基礎自學平假名、片假名、初級單字 | 1.97 | None | None |  | HeyJapan | Core fit |  | 0.929 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.648 | 0.753 | ✓ | 2 |
| Vietnam | vnjpclub | 1.79 | Migii JLPT | Migii JLPT |  | Mazii | Low fit | 0.181 | 0.643 | ✓ | 1 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.323 | 0.338 | ✓ | 5 |
| Thailand | sensei japanese | 1.78 | None | None |  | Migii JLPT | Conquesting | 0.307 | 0.358 | ✓ | 1 |
|  |  |  |  |  |  | Todaii | Conquesting | 0.736 | 0.731 | ✗ | 2 |
| Japan | anki n2 | 1.73 | Migii JLPT | Migii JLPT |  | Mazii | Conquesting |  | 0.577 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Conquesting | 0.433 | 0.358 | ✗ | 4 |
| Thailand | jlpt test | 1.71 | Migii JLPT | Migii JLPT |  | Migii JLPT | Core fit | 0.135 | 0.390 | ✓ | 9 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.244 | 0.753 | ✓ | 2 |
| United States | wagotabi | 1.58 | None | None |  | Mazii | Low fit |  | 0.643 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Core fit | 0.763 | 0.844 | ✓ | 2 |
| Japan | n2 kanji | 1.47 | None | None |  | Mazii | Adjacent fit | 0.923 | 0.241 | ✗ | 1 |
|  |  |  |  |  |  | Migii JLPT | Core fit | 0.550 | 0.390 | ✗ | 1 |
| Hong Kong | mojisho | 1.45 | None | None |  | Migii JLPT | Conquesting |  | 0.358 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Conquesting | 0.486 | 0.731 | ✓ | 2 |
| Vietnam | hey japan | 1.43 | Migii JLPT | Migii JLPT |  | Mazii | Cross-brand (nội bộ) |  | 0.304 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Cross-brand (nội bộ) | 0.313 | 0.849 | ✓ | 4 |
| Japan | nepali kanji | 1.43 | None | None |  | Mazii | Core fit |  | 0.677 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Adjacent fit | 0.639 | 0.515 | ✗ | 1 |
| Japan | ringotan | 1.34 | None | None |  | Mazii | Low fit |  | 0.643 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.351 | 0.338 | ✗ | 2 |
| Thailand | n3 | 1.28 | None | None |  | Migii JLPT | Core fit | 0.566 | 0.390 | ✗ | 2 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.150 | 0.753 | ✓ | 1 |
| Thailand | japanese language | 1.26 | Todaii | Todaii |  | Migii JLPT | Low fit | 0.547 | 0.338 | ✗ | 1 |
|  |  |  |  |  |  | Todaii | Core fit | 0.144 | 0.844 | ✓ | 5 |
| Japan | 日本語勉強 | 1.21 | Migii JLPT | Migii JLPT |  | Mazii | Low fit |  | 0.643 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.148 | 0.338 | ✓ | 7 |
| Japan | jmina | 1.20 | None | None |  | Mazii | Conquesting | 0.997 | 0.577 | ✗ | 1 |
|  |  |  |  |  |  | Migii JLPT | Conquesting |  | 0.358 | ✗ | 0 |
| Vietnam | bucha học tiếng nhật | 1.17 | None | None |  | Mazii | Low fit |  | 0.643 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.196 | 0.338 | ✓ | 1 |
| Japan | nihongonomori | 1.17 | None | None |  | Mazii | Low fit |  | 0.643 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.475 | 0.338 | ✗ | 1 |
| United States | oto navi | 1.17 | None | None |  | Migii JLPT | Low fit |  | 0.338 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Core fit | 1.174 | 0.844 | ✗ | 1 |
| Thailand | ภาษาญี่ปุ่น ประโยค | 0.97 | None | None |  | Migii JLPT | Low fit |  | 0.338 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Core fit |  | 0.844 | ✗ | 0 |
| Thailand | sensei: learn japanese jlpt | 0.89 | None | None |  | Migii JLPT | Core fit |  | 0.390 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Adjacent fit | 0.322 | 0.753 | ✓ | 2 |
| Thailand | renshuu | 0.63 | None | None |  | Migii JLPT | Low fit | 0.331 | 0.338 | ✓ | 1 |
|  |  |  |  |  |  | Todaii | Core fit | 0.150 | 0.844 | ✓ | 2 |
| Korea | japan | 0.56 | Todaii | Todaii |  | Migii JLPT | Low fit |  | 0.338 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Core fit | 0.186 | 0.844 | ✓ | 3 |
| Taiwan | japanese writing | 0.54 | None | None |  | Mazii | Low fit |  | 0.643 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Core fit |  | 0.844 | ✗ | 0 |
| Vietnam | irodori | 0.47 | Migii JLPT | Migii JLPT |  | Mazii | Low fit |  | 0.643 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Low fit | 0.118 | 0.338 | ✓ | 4 |
| Vietnam | poro | 0.33 | None | None |  | Mazii | Conquesting | 0.103 | 0.577 | ✓ | 1 |
|  |  |  |  |  |  | Migii JLPT | Conquesting | 0.114 | 0.358 | ✓ | 2 |
| Vietnam | todaii japanese | 0.25 | None | None |  | Mazii | Cross-brand (nội bộ) |  | 0.304 | ✗ | 0 |
|  |  |  |  |  |  | Migii JLPT | Cross-brand (nội bộ) | 0.249 | 0.849 | ✓ | 1 |
| Taiwan | bunpo | 0.00 | None | None |  | HeyJapan | Conquesting |  | 0.905 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Conquesting |  | 0.731 | ✗ | 0 |
| Thailand | japanese writing practice | 0.00 | None | None |  | Migii JLPT | Low fit |  | 0.338 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Core fit |  | 0.844 | ✗ | 0 |
| United States | n1 | 0.00 | None | None |  | Migii JLPT | Core fit |  | 0.390 | ✗ | 0 |
|  |  |  |  |  |  | Todaii | Adjacent fit |  | 0.753 | ✗ | 0 |