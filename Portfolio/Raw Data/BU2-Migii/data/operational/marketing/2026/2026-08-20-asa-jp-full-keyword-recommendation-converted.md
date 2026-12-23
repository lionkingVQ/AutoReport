# ASA — Toàn bộ khuyến nghị theo từ khóa (Mazii / Migii JLPT / HeyJapan / Todaii), v2

> ⚠️ **Đã thay thế** — dùng `2026-08-20-asa-jp-keyword-recommendation-final-converted.md` (thêm cột đề xuất bid cụ thể) thay cho file này.

- **Nguồn Spend/Install/CPA**: `eUp_bid.xlsx` (báo cáo Performance theo Keyword) — nguồn DUY NHẤT cho chi phí.
- **Nguồn Impression Share/Rank**: `eUp_SOV(all position).xlsx` — chỉ dùng cho mức độ cạnh tranh ngoài, không dùng cho chi phí.
- **Giai đoạn**: 2026-07-21 → 2026-08-19 (30 ngày), 8 thị trường (Đài Loan, Nhật, Mỹ, Việt Nam, Hong Kong, Hàn Quốc, Thái Lan, Indonesia)
- **Phương pháp đầy đủ**: xem `reports/analysis/2026-08-20-asa-jp-full-keyword-audit-v2.md`
- **Tổng số dòng**: 581, tổng chi tiêu $10,154.14

## Data

| Thị trường | Từ khóa | App | Tier | Cạnh tranh nội bộ (vs) | SOV ngoài | Chi tiêu | Installs | CPA | Cap | Trong cap? | Độ tin cậy cap | Hành động | Lý do |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Japan | mazii | Mazii | Brand |  | B | 468.35 | 2567 | 0.182 | 0.232 | ✓ | high | Tăng bid — bảo vệ brand | Từ khóa thương hiệu của chính app nhưng SOV chưa áp đảo — có đối thủ (kể cả ngoài) đang giành khách tìm đúng tên mình. |
| Taiwan | jlpt | Migii JLPT | Core fit | HeyJapan, Todaii | A | 446.46 | 610 | 0.732 | 0.776 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Taiwan | 日文學習 | Todaii | Core fit | HeyJapan, Migii JLPT | A | 371.65 | 376 | 0.988 | 1.062 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Taiwan | 日文 | Todaii | Core fit | HeyJapan, Mazii | A | 278.23 | 295 | 0.943 | 1.062 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Japan | jlpt | Migii JLPT | Core fit |  | B | 235.50 | 650 | 0.362 | 0.497 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Japan | japanese dictionary | Mazii | Core fit |  | B | 188.56 | 192 | 0.982 | 1.175 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Japan | jlpt test | Migii JLPT | Core fit |  | B | 185.01 | 489 | 0.378 | 0.497 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Hong Kong | 日文 | Todaii | Core fit | Mazii | B | 164.43 | 241 | 0.682 | 0.840 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| United States | japanese | Todaii | Core fit | Mazii | C | 152.34 | 138 | 1.104 | 1.248 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Taiwan | mazii | Mazii | Brand |  | A | 148.07 | 768 | 0.193 | 0.241 | ✓ | high | Giữ nguyên | Từ khóa brand, SOV đã tốt. |
| Taiwan | 學日文 | HeyJapan | Adjacent fit | Todaii | A | 147.83 | 161 | 0.918 | 0.881 | ✗ | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Indonesia | jlpt n5 | Migii JLPT | Core fit |  | D | 141.17 | 943 | 0.150 | 0.177 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 日文單字 | Migii JLPT | Adjacent fit | HeyJapan, Mazii, Todaii | A | 133.46 | 211 | 0.633 | 0.730 | ✓ | high | Giảm mạnh / rút | App khác (Mazii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Japan | jlpt n3 | Migii JLPT | Core fit |  | B | 130.19 | 237 | 0.549 | 0.497 | ✗ | high | Giữ nguyên, không tăng | CPA đã vượt mức bình thường của app trên tier này — chưa nên đổ thêm ngân sách dù đúng hướng. |
| Taiwan | 日文字典 | Mazii | Low fit |  | A | 124.23 | 272 | 0.457 | 0.683 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Japan | học tiếng nhật | Mazii | Low fit |  | A | 122.64 | 221 | 0.555 | 0.798 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Vietnam | mazii | Mazii | Brand |  | B | 118.39 | 2470 | 0.048 | 0.059 | ✓ | high | Tăng bid — bảo vệ brand | Từ khóa thương hiệu của chính app nhưng SOV chưa áp đảo — có đối thủ (kể cả ngoài) đang giành khách tìm đúng tên mình. |
| United States | japanese learning | Todaii | Core fit |  | C | 106.81 | 104 | 1.027 | 1.248 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Korea | 일본어 | Todaii | Core fit | Migii JLPT | C | 103.22 | 136 | 0.759 | 0.592 | ✗ | high | Giữ dẫn đầu, siết cap | Đúng tier phù hợp nhất nhưng CPA ($0.759 nếu có) đang vượt mức bình thường của chính app trên tier này. |
| Taiwan | 學習 日語 | HeyJapan | Adjacent fit |  | D | 102.96 | 121 | 0.851 | 0.881 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Thailand | japanese hiragana | Migii JLPT | Low fit | Todaii | D | 101.76 | 279 | 0.365 | 0.377 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Japan | maji | Mazii | Brand |  | B | 99.25 | 370 | 0.268 | 0.232 | ✗ | high | Tăng bid — bảo vệ brand | Từ khóa thương hiệu của chính app nhưng SOV chưa áp đảo — có đối thủ (kể cả ngoài) đang giành khách tìm đúng tên mình. |
| Indonesia | jlpt | Migii JLPT | Core fit |  | A | 96.52 | 700 | 0.138 | 0.177 | ✓ | high | Giữ nguyên | Đúng hướng sản phẩm, SOV đã cao — duy trì. |
| Vietnam | jlpt | Migii JLPT | Core fit |  | A | 93.74 | 702 | 0.134 | 0.186 | ✓ | high | Giữ nguyên | Đúng hướng sản phẩm, SOV đã cao — duy trì. |
| Taiwan | 日文單字 | Mazii | Core fit | HeyJapan, Migii JLPT, Todaii | A | 90.16 | 96 | 0.939 | 1.174 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| United States | learn japanese | Todaii | Core fit |  | D | 89.98 | 80 | 1.125 | 1.248 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| United States | jlpt exam | Migii JLPT | Core fit |  | D | 83.82 | 229 | 0.366 | 0.574 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | todaii easy japanese | Todaii | Brand |  | D | 79.20 | 558 | 0.142 | 0.139 | ✗ | high | Giữ nguyên | Từ khóa brand, SOV đã tốt. |
| Thailand | เรียนภาษาญี่ปุ่น | Todaii | Core fit |  | B | 78.89 | 247 | 0.319 | 0.384 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Thailand | japanese | Todaii | Core fit | Migii JLPT | A | 77.92 | 261 | 0.299 | 0.384 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| United States | 日语 | Todaii | Core fit |  | B | 74.64 | 67 | 1.114 | 1.248 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Japan | kanji | Mazii | Core fit | Migii JLPT | A | 74.63 | 87 | 0.858 | 1.175 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Japan | japanese grammar | Mazii | Low fit |  | D | 71.25 | 69 | 1.033 | 0.798 | ✗ | high | Giảm / dừng | Ít liên quan sản phẩm và CPA đã vượt mức bình thường — ưu tiên cắt trước. |
| Taiwan | 日語 | Todaii | Core fit | HeyJapan, Mazii | B | 70.51 | 88 | 0.801 | 1.062 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Taiwan | moji | Mazii | Conquesting | Todaii | A | 64.61 | 98 | 0.659 | 0.678 | ✓ | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Taiwan | 日語學習 | Todaii | Core fit | HeyJapan | A | 63.20 | 69 | 0.916 | 1.062 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| United States | jlpt n5 benkyo | Migii JLPT | Core fit |  | D | 62.57 | 129 | 0.485 | 0.574 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 日語 的 | Mazii | Low fit |  | D | 61.76 | 80 | 0.772 | 0.683 | ✗ | high | Giảm / dừng | Ít liên quan sản phẩm và CPA đã vượt mức bình thường — ưu tiên cắt trước. |
| Taiwan | japanese | Todaii | Core fit | HeyJapan, Mazii | B | 57.39 | 92 | 0.624 | 1.062 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| United States | todaii | Todaii | Brand |  | B | 57.35 | 407 | 0.141 | 0.180 | ✓ | high | Tăng bid — bảo vệ brand | Từ khóa thương hiệu của chính app nhưng SOV chưa áp đảo — có đối thủ (kể cả ngoài) đang giành khách tìm đúng tên mình. |
| United States | jlpt | Migii JLPT | Core fit | Todaii | B | 54.23 | 102 | 0.532 | 0.574 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Taiwan | 日文 | HeyJapan | Adjacent fit | Mazii, Todaii | A | 53.39 | 68 | 0.785 | 0.881 | ✓ | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| United States | jisho japanese dictionary | Mazii | Conquesting |  | B | 52.92 | 178 | 0.297 | 0.513 | ✓ | high | Giữ ngân sách test | Conquesting hiệu quả trong cap — duy trì ngân sách riêng, không trộn vào ngân sách chính. |
| Japan | learn japanese | Mazii | Low fit |  | C | 52.46 | 98 | 0.535 | 0.798 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Japan | nihongo dictionary | Mazii | Core fit |  | D | 50.39 | 46 | 1.095 | 1.175 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | kana | HeyJapan | Core fit | Migii JLPT | A | 50.37 | 115 | 0.438 | 0.929 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Taiwan | 學日文 | Todaii | Core fit | HeyJapan | A | 50.13 | 76 | 0.660 | 1.062 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Vietnam | đề thi jlpt | Migii JLPT | Core fit |  | D | 50.10 | 304 | 0.165 | 0.186 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| United States | 日语学习 | Todaii | Core fit |  | D | 48.94 | 62 | 0.789 | 1.248 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Vietnam | từ điển hiragana | Mazii | Adjacent fit |  | D | 48.61 | 321 | 0.151 | 0.189 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Japan | nihongo | Mazii | Low fit | Migii JLPT | B | 47.44 | 95 | 0.499 | 0.798 | ✓ | high | Giảm dần có kiểm soát | App khác (Migii JLPT) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| Japan | japanese learning | Mazii | Low fit |  | D | 47.15 | 79 | 0.597 | 0.798 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Taiwan | 五十音輕鬆學 | HeyJapan | Core fit | Migii JLPT | A | 45.89 | 49 | 0.937 | 0.929 | ✗ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Taiwan | 日語五十音 | HeyJapan | Core fit |  | D | 45.45 | 51 | 0.891 | 0.929 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Hong Kong | japanese | Todaii | Core fit |  | A | 43.95 | 63 | 0.698 | 0.840 | ✓ | high | Giữ nguyên | Đúng hướng sản phẩm, SOV đã cao — duy trì. |
| Japan | jlpt n4 | Migii JLPT | Core fit |  | A | 43.43 | 100 | 0.434 | 0.497 | ✓ | high | Giữ nguyên | Đúng hướng sản phẩm, SOV đã cao — duy trì. |
| Hong Kong | moji | Migii JLPT | Conquesting | Todaii | A | 42.48 | 40 | 1.062 | 1.170 | ✓ | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Taiwan | 日語字典 | Mazii | Low fit |  | D | 41.70 | 63 | 0.662 | 0.683 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| United States | jlpt test | Migii JLPT | Core fit | Todaii | A | 40.57 | 63 | 0.644 | 0.574 | ✗ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Taiwan | jlpt n2 vocab | Migii JLPT | Core fit |  | D | 40.56 | 96 | 0.422 | 0.776 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 日文單字 | HeyJapan | Adjacent fit | Mazii, Migii JLPT, Todaii | A | 40.47 | 71 | 0.570 | 0.881 | ✓ | high | Giảm mạnh / rút | App khác (Mazii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Taiwan | 50音 | HeyJapan | Core fit | Migii JLPT | A | 40.07 | 38 | 1.054 | 0.929 | ✗ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Taiwan | 日語 單字 | Todaii | Adjacent fit |  | D | 39.53 | 49 | 0.807 | 0.970 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 五十音 | HeyJapan | Core fit | Migii JLPT | A | 39.11 | 56 | 0.698 | 0.929 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Japan | jlpt learn | Migii JLPT | Core fit |  | D | 38.18 | 81 | 0.471 | 0.497 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 日文單字卡 | HeyJapan | Adjacent fit |  | D | 37.75 | 71 | 0.532 | 0.881 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 50音輕鬆學 | HeyJapan | Core fit |  | A | 37.38 | 38 | 0.984 | 0.929 | ✗ | high | Giữ nguyên, không tăng | CPA đã vượt mức bình thường của app trên tier này — chưa nên đổ thêm ngân sách dù đúng hướng. |
| United States | moji | Mazii | Conquesting | Todaii | C | 37.34 | 29 | 1.288 | 0.513 | ✗ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Taiwan | moji test | Migii JLPT | Conquesting |  | A | 37.08 | 78 | 0.475 | 0.693 | ✓ | high | Giữ ngân sách test | Conquesting hiệu quả trong cap — duy trì ngân sách riêng, không trộn vào ngân sách chính. |
| Vietnam | migii jlpt | Migii JLPT | Brand |  | A | 37.04 | 562 | 0.066 | 0.082 | ✓ | high | Giữ nguyên | Từ khóa brand, SOV đã tốt. |
| Japan | jlpt kotoba | Migii JLPT | Core fit |  | D | 35.90 | 119 | 0.302 | 0.497 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 五十音特訓 | HeyJapan | Core fit |  | D | 35.73 | 43 | 0.831 | 0.929 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| United States | jlpt kotoba | Todaii | Adjacent fit |  | D | 35.64 | 35 | 1.018 | 1.130 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 日文學習 | HeyJapan | Adjacent fit | Migii JLPT, Todaii | A | 35.58 | 48 | 0.741 | 0.881 | ✓ | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Vietnam | mikun | Migii JLPT | Conquesting |  | B | 35.37 | 247 | 0.143 | 0.184 | ✓ | high | Giữ ngân sách test | Conquesting hiệu quả trong cap — duy trì ngân sách riêng, không trộn vào ngân sách chính. |
| Thailand | japanese hiragana | Todaii | Adjacent fit | Migii JLPT | D | 34.89 | 124 | 0.281 | 0.352 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Japan | learn japanese easily | Mazii | Low fit |  | D | 34.71 | 80 | 0.434 | 0.798 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| United States | japanese dictionary | Todaii | Adjacent fit | Mazii | D | 34.63 | 43 | 0.805 | 1.130 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Korea | jlpt | Migii JLPT | Core fit | Todaii | C | 34.15 | 85 | 0.402 | 0.381 | ✗ | high | Giữ dẫn đầu, siết cap | Đúng tier phù hợp nhất nhưng CPA ($0.402 nếu có) đang vượt mức bình thường của chính app trên tier này. |
| Korea | 일본어 공부 | Todaii | Core fit |  | C | 33.61 | 57 | 0.590 | 0.592 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 日文單字 | Todaii | Adjacent fit | HeyJapan, Mazii, Migii JLPT | A | 33.54 | 38 | 0.883 | 0.970 | ✓ | high | Giảm mạnh / rút | App khác (Mazii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Japan | mazi | Mazii | Brand |  | B | 33.43 | 303 | 0.110 | 0.232 | ✓ | high | Tăng bid — bảo vệ brand | Từ khóa thương hiệu của chính app nhưng SOV chưa áp đảo — có đối thủ (kể cả ngoài) đang giành khách tìm đúng tên mình. |
| Taiwan | 日文50音 | HeyJapan | Core fit |  | A | 33.29 | 44 | 0.757 | 0.929 | ✓ | high | Giữ nguyên | Đúng hướng sản phẩm, SOV đã cao — duy trì. |
| Hong Kong | 日語學習 | Todaii | Core fit |  | B | 32.33 | 45 | 0.718 | 0.840 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 大家的日本語 | HeyJapan | Core fit | Migii JLPT, Todaii | A | 31.32 | 50 | 0.626 | 0.929 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Vietnam | học kanji tiếng nhật | Mazii | Core fit | Migii JLPT | D | 31.10 | 230 | 0.135 | 0.158 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Taiwan | japanese | HeyJapan | Adjacent fit | Mazii, Todaii | B | 31.02 | 74 | 0.419 | 0.881 | ✓ | high | Giảm dần có kiểm soát | App khác (Todaii) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| Taiwan | 日文單字測驗 | HeyJapan | Adjacent fit |  | D | 30.17 | 72 | 0.419 | 0.881 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Hong Kong | easy japanese | Todaii | Core fit |  | D | 29.14 | 58 | 0.502 | 0.840 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Japan | translate japan | Mazii | Low fit |  | D | 28.02 | 43 | 0.652 | 0.798 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Japan | japanese english | Mazii | Low fit |  | D | 27.37 | 21 | 1.303 | 0.798 | ✗ | high | Giảm / dừng | Ít liên quan sản phẩm và CPA đã vượt mức bình thường — ưu tiên cắt trước. |
| Hong Kong | 日语 | Todaii | Core fit |  | B | 27.17 | 39 | 0.697 | 0.840 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Japan | japanese translator | Mazii | Low fit |  | D | 26.67 | 37 | 0.721 | 0.798 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Vietnam | học tiếng nhật | Mazii | Low fit | Migii JLPT | B | 26.19 | 109 | 0.240 | 0.249 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Taiwan | todaii japanese | Todaii | Brand |  | B | 25.35 | 363 | 0.070 | 0.139 | ✓ | high | Tăng bid — bảo vệ brand | Từ khóa thương hiệu của chính app nhưng SOV chưa áp đảo — có đối thủ (kể cả ngoài) đang giành khách tìm đúng tên mình. |
| Korea | jlpt | Todaii | Adjacent fit | Migii JLPT | C | 24.37 | 32 | 0.762 | 0.776 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Japan | japan dictionary | Mazii | Core fit |  | D | 24.31 | 29 | 0.838 | 1.175 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | nihongo | Migii JLPT | Low fit |  | D | 24.23 | 106 | 0.229 | 0.336 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Taiwan | 日文單字遊戲 | HeyJapan | Adjacent fit |  | D | 24.22 | 27 | 0.897 | 0.881 | ✗ | high | Giữ nguyên, không tăng | CPA đã vượt mức bình thường của app trên tier này — chưa nên đổ thêm ngân sách dù đúng hướng. |
| Vietnam | maji | Mazii | Brand |  | B | 23.89 | 459 | 0.052 | 0.059 | ✓ | high | Tăng bid — bảo vệ brand | Từ khóa thương hiệu của chính app nhưng SOV chưa áp đảo — có đối thủ (kể cả ngoài) đang giành khách tìm đúng tên mình. |
| Japan | translate japanese | Mazii | Low fit |  | D | 23.85 | 33 | 0.723 | 0.798 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Taiwan | 日本 語 單字 | Todaii | Adjacent fit |  | D | 23.48 | 34 | 0.691 | 0.970 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Hong Kong | jlpt plus | Migii JLPT | Core fit |  | D | 22.86 | 31 | 0.737 | 0.898 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| United States | kanji study | Todaii | Conquesting |  | C | 22.82 | 19 | 1.201 | 1.000 | ✗ | high | Giảm | Conquesting đang vượt cap — giảm bid. |
| Vietnam | bunpo | Migii JLPT | Conquesting |  | C | 22.78 | 149 | 0.153 | 0.184 | ✓ | high | Giữ ngân sách test | Conquesting hiệu quả trong cap — duy trì ngân sách riêng, không trộn vào ngân sách chính. |
| Japan | japanese flashcards | Mazii | Low fit |  | D | 22.53 | 20 | 1.126 | 0.798 | ✗ | high | Giảm / dừng | Ít liên quan sản phẩm và CPA đã vượt mức bình thường — ưu tiên cắt trước. |
| Korea | 일본어 한자 | Todaii | Core fit |  | B | 22.40 | 41 | 0.546 | 0.592 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | jlpt | HeyJapan | Low fit | Migii JLPT, Todaii | A | 21.65 | 20 | 1.083 | 1.313 | ✓ | high | Giảm mạnh / rút | App khác (Migii JLPT) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Vietnam | dũng mori | Migii JLPT | Conquesting |  | B | 21.55 | 165 | 0.131 | 0.184 | ✓ | high | Giữ ngân sách test | Conquesting hiệu quả trong cap — duy trì ngân sách riêng, không trộn vào ngân sách chính. |
| Taiwan | 日語會話 | HeyJapan | Adjacent fit |  | D | 21.36 | 23 | 0.929 | 0.881 | ✗ | high | Giữ nguyên, không tăng | CPA đã vượt mức bình thường của app trên tier này — chưa nên đổ thêm ngân sách dù đúng hướng. |
| Thailand | nihongo | Migii JLPT | Low fit |  | D | 21.31 | 93 | 0.229 | 0.377 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Vietnam | từ điển kanji | Mazii | Core fit |  | D | 20.77 | 197 | 0.105 | 0.158 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Vietnam | minna no nihongo | Migii JLPT | Low fit |  | B | 20.39 | 85 | 0.240 | 0.375 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Taiwan | 日本語 | Todaii | Core fit | Mazii | A | 19.86 | 24 | 0.827 | 1.062 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| United States | mochikanji | Todaii | Adjacent fit |  | C | 19.79 | 21 | 0.942 | 1.130 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Vietnam | kanji | Migii JLPT | Adjacent fit | Mazii | B | 19.59 | 95 | 0.206 | 0.280 | ✓ | high | Giảm dần có kiểm soát | App khác (Mazii) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| United States | japanese word | Todaii | Core fit |  | D | 19.57 | 20 | 0.979 | 1.248 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | moji辭書: 日文學習字典 | Todaii | Conquesting | Migii JLPT | A | 19.53 | 33 | 0.592 | 0.620 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Korea | japanese | Todaii | Core fit | Migii JLPT | A | 19.48 | 47 | 0.415 | 0.592 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Taiwan | 學日語 | HeyJapan | Adjacent fit | Todaii | A | 19.38 | 25 | 0.775 | 0.881 | ✓ | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| United States | japan dictionary | Mazii | Core fit |  | D | 18.92 | 21 | 0.901 | 0.996 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Hong Kong | learn japanese | Todaii | Core fit |  | D | 18.01 | 27 | 0.667 | 0.840 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Korea | 일본어 문법 | Todaii | Core fit |  | D | 17.89 | 31 | 0.577 | 0.592 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| United States | jlpt test | Todaii | Adjacent fit | Migii JLPT | A | 17.74 | 22 | 0.806 | 1.130 | ✓ | high | Giảm mạnh / rút | App khác (Migii JLPT) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Japan | vocabulary japanese | Mazii | Core fit |  | D | 17.37 | 23 | 0.755 | 1.175 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Hong Kong | 日語 | Todaii | Core fit | Mazii | A | 17.19 | 22 | 0.781 | 0.840 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Taiwan | 五十音 | Migii JLPT | Low fit | HeyJapan | A | 17.15 | 66 | 0.260 | 0.336 | ✓ | high | Giảm mạnh / rút | App khác (HeyJapan) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Korea | nhk easy news | Todaii | Core fit |  | D | 17.15 | 62 | 0.277 | 0.592 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 單字 | HeyJapan | Adjacent fit |  | D | 16.83 | 26 | 0.647 | 0.881 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Japan | jlpt n2 | Migii JLPT | Core fit |  | A | 16.79 | 45 | 0.373 | 0.497 | ✓ | high | Giữ nguyên | Đúng hướng sản phẩm, SOV đã cao — duy trì. |
| Korea | japanese vocabulary | Todaii | Adjacent fit |  | D | 16.70 | 39 | 0.428 | 0.776 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Korea | 일본어 읽기 | Todaii | Core fit |  | D | 16.40 | 50 | 0.328 | 0.592 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| United States | japanese reading | Todaii | Core fit |  | D | 16.31 | 15 | 1.087 | 1.248 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Japan | mojitest | Migii JLPT | Conquesting |  | B | 16.23 | 27 | 0.601 | 0.648 | ✓ | high | Giữ ngân sách test | Conquesting hiệu quả trong cap — duy trì ngân sách riêng, không trộn vào ngân sách chính. |
| Japan | n2 | Migii JLPT | Core fit |  | A | 16.20 | 33 | 0.491 | 0.497 | ✓ | high | Giữ nguyên | Đúng hướng sản phẩm, SOV đã cao — duy trì. |
| Taiwan | migii jlpt | Migii JLPT | Brand |  | A | 16.13 | 144 | 0.112 | 0.140 | ✓ | high | Giữ nguyên | Từ khóa brand, SOV đã tốt. |
| Vietnam | luyện thi jlpt | Migii JLPT | Core fit |  | D | 16.07 | 80 | 0.201 | 0.186 | ✗ | high | Giữ nguyên, không tăng | CPA đã vượt mức bình thường của app trên tier này — chưa nên đổ thêm ngân sách dù đúng hướng. |
| Taiwan | katakana | Migii JLPT | Low fit |  | D | 16.00 | 83 | 0.193 | 0.336 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Taiwan | nhk 日語 新聞 | Todaii | Core fit |  | D | 15.43 | 29 | 0.532 | 1.062 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Hong Kong | 五十音 | Todaii | Adjacent fit |  | B | 15.42 | 20 | 0.771 | 0.724 | ✗ | high | Giữ nguyên, không tăng | CPA đã vượt mức bình thường của app trên tier này — chưa nên đổ thêm ngân sách dù đúng hướng. |
| United States | japanese dictionary | Mazii | Core fit | Todaii | D | 15.39 | 26 | 0.592 | 0.996 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Japan | jlpt n1 テスト | Migii JLPT | Core fit |  | D | 15.23 | 36 | 0.423 | 0.497 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | jlpt plus日語單字學習 | Migii JLPT | Core fit |  | D | 15.14 | 30 | 0.505 | 0.776 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | jlpt plus | Migii JLPT | Core fit |  | D | 14.91 | 24 | 0.621 | 0.776 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| United States | 日本 | Todaii | Core fit |  | D | 14.76 | 13 | 1.135 | 1.248 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 日语 | HeyJapan | Adjacent fit | Todaii | D | 14.54 | 31 | 0.469 | 0.881 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Japan | n1 | Migii JLPT | Core fit |  | B | 14.29 | 40 | 0.357 | 0.497 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Korea | japanese grammar | Todaii | Core fit |  | D | 14.20 | 29 | 0.490 | 0.592 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Thailand | ภาษาญี่ปุ่น | Todaii | Core fit | Migii JLPT | B | 14.05 | 49 | 0.287 | 0.384 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Korea | 일본어 리딩 | Todaii | Core fit |  | D | 14.00 | 34 | 0.412 | 0.592 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| United States | nihongo dictionary | Mazii | Core fit |  | D | 13.83 | 6 | 2.305 | 0.996 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Thailand | jlpt | Todaii | Adjacent fit | Migii JLPT | B | 13.81 | 50 | 0.276 | 0.352 | ✓ | high | Giảm dần có kiểm soát | App khác (Migii JLPT) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| Taiwan | 日檢 | Migii JLPT | Low fit |  | B | 13.74 | 35 | 0.393 | 0.336 | ✗ | high | Giảm / dừng | Ít liên quan sản phẩm và CPA đã vượt mức bình thường — ưu tiên cắt trước. |
| Taiwan | 日文漢字 | Todaii | Adjacent fit |  | D | 13.45 | 16 | 0.841 | 0.970 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | takoboto | Mazii | Conquesting |  | D | 13.43 | 45 | 0.298 | 0.678 | ✓ | high | Giữ ngân sách test | Conquesting hiệu quả trong cap — duy trì ngân sách riêng, không trộn vào ngân sách chính. |
| Indonesia | kanji n4 jlpt | Migii JLPT | Core fit |  | D | 13.26 | 68 | 0.195 | 0.177 | ✗ | high | Giữ nguyên, không tăng | CPA đã vượt mức bình thường của app trên tier này — chưa nên đổ thêm ngân sách dù đúng hướng. |
| Hong Kong | moji | Todaii | Conquesting | Migii JLPT | A | 12.87 | 16 | 0.804 | 0.996 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Taiwan | 日語 漢字 | Todaii | Adjacent fit |  | D | 12.63 | 17 | 0.743 | 0.970 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Japan | japanese keyboard | Mazii | Low fit |  | B | 12.44 | 18 | 0.691 | 0.798 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Korea | 일본어 단어장 | Todaii | Adjacent fit |  | C | 12.41 | 17 | 0.730 | 0.776 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | kana | Migii JLPT | Low fit | HeyJapan | A | 12.27 | 41 | 0.299 | 0.336 | ✓ | high | Giảm mạnh / rút | App khác (HeyJapan) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Taiwan | 學習日文 | Todaii | Core fit | HeyJapan | A | 12.26 | 17 | 0.721 | 1.062 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Japan | n2 jlpt | Migii JLPT | Core fit |  | D | 12.15 | 24 | 0.506 | 0.497 | ✗ | high | Giữ nguyên, không tăng | CPA đã vượt mức bình thường của app trên tier này — chưa nên đổ thêm ngân sách dù đúng hướng. |
| Taiwan | kanji | Migii JLPT | Adjacent fit |  | D | 12.00 | 38 | 0.316 | 0.730 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Thailand | 5ส ภาษาญี่ปุ่น | Todaii | Core fit |  | D | 11.70 | 40 | 0.293 | 0.384 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | japanese | Mazii | Low fit | HeyJapan, Todaii | B | 11.64 | 17 | 0.685 | 0.683 | ✗ | high | Giảm dần có kiểm soát | App khác (Todaii) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| Thailand | jlpt n4 | Migii JLPT | Core fit |  | D | 11.60 | 38 | 0.305 | 0.388 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Indonesia | jlpt test | Migii JLPT | Core fit |  | A | 11.57 | 149 | 0.078 | 0.177 | ✓ | high | Giữ nguyên | Đúng hướng sản phẩm, SOV đã cao — duy trì. |
| Thailand | jlpt | Migii JLPT | Core fit | Todaii | B | 11.55 | 41 | 0.282 | 0.388 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Korea | 일본어 독해 | Todaii | Core fit |  | D | 11.55 | 26 | 0.444 | 0.592 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Hong Kong | 日語檢定 | Todaii | Core fit |  | D | 11.47 | 17 | 0.675 | 0.840 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Thailand | kanji | Migii JLPT | Adjacent fit | Todaii | A | 11.45 | 24 | 0.477 | 0.244 | ✗ | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Taiwan | nhk | Todaii | Core fit |  | B | 11.44 | 18 | 0.636 | 1.062 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 日語達人 | HeyJapan | Adjacent fit |  | D | 11.32 | 14 | 0.809 | 0.881 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| United States | bunpo | Todaii | Conquesting | Mazii | C | 11.29 | 21 | 0.537 | 1.000 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Taiwan | mojitest: jlpt日本語能力試驗備考記單字 | Migii JLPT | Conquesting |  | D | 11.00 | 15 | 0.733 | 0.693 | ✗ | high | Giảm | Conquesting đang vượt cap — giảm bid. |
| Korea | 일본어 회화 | Todaii | Core fit |  | D | 10.96 | 32 | 0.342 | 0.592 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Japan | 漢字 | Mazii | Core fit |  | D | 10.95 | 7 | 1.564 | 1.175 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Hong Kong | 日文單字 | Todaii | Adjacent fit | Migii JLPT | D | 10.87 | 17 | 0.639 | 0.724 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Korea | japanese learning | Todaii | Core fit |  | D | 10.71 | 26 | 0.412 | 0.592 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Japan | kanji lookup | Migii JLPT | Adjacent fit | Mazii | D | 10.47 | 22 | 0.476 | 0.592 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Hong Kong | moji辭書日文實用字典 | Todaii | Conquesting |  | D | 10.25 | 13 | 0.788 | 0.996 | ✓ | high | Giữ ngân sách test | Conquesting hiệu quả trong cap — duy trì ngân sách riêng, không trộn vào ngân sách chính. |
| Taiwan | migii | Migii JLPT | Low fit |  | B | 10.22 | 51 | 0.200 | 0.336 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| United States | satori reader | Todaii | Core fit |  | B | 10.17 | 18 | 0.565 | 1.248 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 日語 | HeyJapan | Adjacent fit | Mazii, Todaii | B | 10.08 | 26 | 0.388 | 0.881 | ✓ | high | Giảm dần có kiểm soát | App khác (Todaii) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| Indonesia | mondly | Migii JLPT | Low fit |  | D | 9.81 | 190 | 0.052 | 0.139 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Thailand | kanji n5 | Migii JLPT | Core fit |  | D | 9.69 | 21 | 0.462 | 0.388 | ✗ | high | Giữ nguyên, không tăng | CPA đã vượt mức bình thường của app trên tier này — chưa nên đổ thêm ngân sách dù đúng hướng. |
| Thailand | jlpt n5 | Migii JLPT | Core fit |  | D | 9.59 | 32 | 0.300 | 0.388 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 大家的日本語 | Migii JLPT | Low fit | HeyJapan, Todaii | A | 9.58 | 12 | 0.798 | 0.336 | ✗ | high | Giảm mạnh / rút | App khác (HeyJapan) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Taiwan | jlpt | Todaii | Adjacent fit | HeyJapan, Migii JLPT | A | 9.55 | 10 | 0.955 | 0.970 | ✓ | high | Giảm mạnh / rút | App khác (Migii JLPT) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| United States | takoboto | Todaii | Conquesting | Mazii | B | 9.54 | 13 | 0.734 | 1.000 | ✓ | high | Giảm dần có kiểm soát | App khác (Mazii) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| Taiwan | miggi jlpt | Migii JLPT | Core fit |  | D | 9.53 | 79 | 0.121 | 0.776 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Hong Kong | jlpt n5-n1 | Todaii | Adjacent fit |  | D | 9.48 | 13 | 0.729 | 0.724 | ✗ | high | Giữ nguyên, không tăng | CPA đã vượt mức bình thường của app trên tier này — chưa nên đổ thêm ngân sách dù đúng hướng. |
| Taiwan | 日語學習 | HeyJapan | Adjacent fit | Todaii | A | 9.36 | 8 | 1.171 | 0.881 | ✗ | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Hong Kong | 日文學習 | Todaii | Core fit |  | D | 9.32 | 11 | 0.847 | 0.840 | ✗ | high | Giữ nguyên, không tăng | CPA đã vượt mức bình thường của app trên tier này — chưa nên đổ thêm ngân sách dù đúng hướng. |
| Korea | 일본 문화 | Todaii | Core fit |  | D | 9.25 | 19 | 0.487 | 0.592 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| United States | dictionary japanese | Mazii | Core fit |  | D | 9.21 | 19 | 0.485 | 0.996 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Vietnam | thi jlpt | Migii JLPT | Core fit |  | D | 9.20 | 51 | 0.180 | 0.186 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Korea | 일본어 기초 | Todaii | Core fit |  | D | 9.11 | 29 | 0.314 | 0.592 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| United States | japanese test | Migii JLPT | Low fit |  | D | 9.10 | 6 | 1.517 | 0.336 | ✗ | medium | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Thailand | learn japanese | Todaii | Core fit |  | D | 9.05 | 24 | 0.377 | 0.384 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Hong Kong | mojitest | Migii JLPT | Conquesting |  | A | 9.01 | 15 | 0.601 | 1.170 | ✓ | high | Giữ ngân sách test | Conquesting hiệu quả trong cap — duy trì ngân sách riêng, không trộn vào ngân sách chính. |
| Korea | jlpt n4 | Todaii | Adjacent fit | Migii JLPT | D | 8.94 | 9 | 0.993 | 0.776 | ✗ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Taiwan | 簡單日文 | Todaii | Core fit |  | D | 8.84 | 11 | 0.804 | 1.062 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Vietnam | kanji | Mazii | Core fit | Migii JLPT | B | 8.83 | 47 | 0.188 | 0.158 | ✗ | high | Giữ dẫn đầu, siết cap | Đúng tier phù hợp nhất nhưng CPA ($0.188 nếu có) đang vượt mức bình thường của chính app trên tier này. |
| Taiwan | 50音 | Migii JLPT | Low fit | HeyJapan | A | 8.80 | 18 | 0.489 | 0.336 | ✗ | high | Giảm mạnh / rút | App khác (HeyJapan) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Korea | jlpt 단어 | Todaii | Adjacent fit | Migii JLPT | C | 8.58 | 14 | 0.613 | 0.776 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| United States | japanese exam | Migii JLPT | Low fit |  | D | 8.25 | 11 | 0.750 | 0.336 | ✗ | medium | Giảm / dừng | Ít liên quan sản phẩm và CPA đã vượt mức bình thường — ưu tiên cắt trước. |
| Japan | n3 | Migii JLPT | Core fit |  | B | 8.10 | 25 | 0.324 | 0.497 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| United States | japanese | Mazii | Low fit | Todaii | C | 8.01 | 30 | 0.267 | 0.309 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Hong Kong | jlpt | Todaii | Adjacent fit | Migii JLPT | B | 7.95 | 13 | 0.612 | 0.724 | ✓ | high | Giảm dần có kiểm soát | App khác (Migii JLPT) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| Indonesia | jepang | Migii JLPT | Low fit |  | B | 7.93 | 38 | 0.209 | 0.139 | ✗ | high | Giảm / dừng | Ít liên quan sản phẩm và CPA đã vượt mức bình thường — ưu tiên cắt trước. |
| Vietnam | jlpt n5 | Migii JLPT | Core fit |  | D | 7.91 | 51 | 0.155 | 0.186 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Japan | dictionary | Mazii | Core fit |  | D | 7.88 | 7 | 1.125 | 1.175 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Hong Kong | nhk | Todaii | Core fit |  | B | 7.83 | 15 | 0.522 | 0.840 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | jlpt n1 | Todaii | Adjacent fit | Migii JLPT | D | 7.80 | 12 | 0.650 | 0.970 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Vietnam | jlpt test | Migii JLPT | Core fit |  | B | 7.76 | 63 | 0.123 | 0.186 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| United States | todaii easy japanese | Todaii | Brand |  | D | 7.73 | 38 | 0.203 | 0.180 | ✗ | high | Giữ nguyên | Từ khóa brand, SOV đã tốt. |
| Indonesia | belajar bahasa jepang | Migii JLPT | Low fit |  | C | 7.72 | 33 | 0.234 | 0.139 | ✗ | high | Giảm / dừng | Ít liên quan sản phẩm và CPA đã vượt mức bình thường — ưu tiên cắt trước. |
| Thailand | ข้อสอบ jlpt | Todaii | Adjacent fit |  | D | 7.71 | 28 | 0.275 | 0.352 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | learn hiragana | HeyJapan | Core fit |  | D | 7.68 | 9 | 0.853 | 0.929 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Taiwan | 學習日文 | HeyJapan | Adjacent fit | Todaii | A | 7.61 | 6 | 1.268 | 0.881 | ✗ | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Vietnam | japanese | Mazii | Low fit |  | B | 7.56 | 29 | 0.261 | 0.249 | ✗ | high | Giảm / dừng | Ít liên quan sản phẩm và CPA đã vượt mức bình thường — ưu tiên cắt trước. |
| Hong Kong | todaii japanese | Migii JLPT | Cross-brand (nội bộ) |  | B | 7.47 | 11 | 0.679 | 1.077 | ✓ | low | Rút | Đang bid brand của app eUp khác — không có lý do sản phẩm chính đáng, bất kể CPA. |
| Korea | 일본어 사전 | Todaii | Core fit |  | B | 7.46 | 8 | 0.932 | 0.592 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Taiwan | moji辭書日文學習字典 | Migii JLPT | Conquesting |  | D | 7.27 | 7 | 1.038 | 0.693 | ✗ | high | Test thêm | Từ khóa tên đối thủ ngoài — nên giữ ngân sách test riêng, chưa mở rộng khi mẫu còn nhỏ. |
| Japan | tiếng nhật | Mazii | Low fit |  | A | 7.26 | 9 | 0.806 | 0.798 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| United States | mazii | Mazii | Brand |  | A | 7.26 | 22 | 0.330 | 0.319 | ✗ | high | Giữ nguyên | Từ khóa brand, SOV đã tốt. |
| Taiwan | jlpt vocab | Migii JLPT | Core fit |  | D | 7.18 | 16 | 0.449 | 0.776 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Korea | japanese reading | Todaii | Core fit |  | D | 7.14 | 34 | 0.210 | 0.592 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Japan | kanji study | Migii JLPT | Conquesting |  | C | 7.08 | 13 | 0.544 | 0.648 | ✓ | high | Giữ ngân sách test | Conquesting hiệu quả trong cap — duy trì ngân sách riêng, không trộn vào ngân sách chính. |
| Vietnam | đề jlpt | Migii JLPT | Core fit |  | D | 7.07 | 48 | 0.147 | 0.186 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| United States | nihongo | Mazii | Low fit |  | D | 7.05 | 31 | 0.227 | 0.309 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Taiwan | n5 | Migii JLPT | Core fit |  | A | 7.05 | 12 | 0.588 | 0.776 | ✓ | high | Giữ nguyên | Đúng hướng sản phẩm, SOV đã cao — duy trì. |
| Japan | migii jlpt | Migii JLPT | Brand |  | D | 7.00 | 44 | 0.159 | 0.199 | ✓ | high | Giữ nguyên | Từ khóa brand, SOV đã tốt. |
| Thailand | mochikana learn hiragana | Migii JLPT | Low fit |  | D | 6.87 | 64 | 0.107 | 0.377 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Hong Kong | 日本語 | Todaii | Core fit | Mazii | A | 6.79 | 14 | 0.485 | 0.840 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Japan | kanji to hiragana | Mazii | Adjacent fit |  | D | 6.70 | 6 | 1.116 | 0.241 | ✗ | medium | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Hong Kong | 學日語 | Todaii | Core fit |  | D | 6.68 | 6 | 1.114 | 0.840 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | từ điển nhật việt | Mazii | Core fit |  | D | 6.67 | 10 | 0.667 | 1.175 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Korea | jlpt 모의고사 | Todaii | Adjacent fit |  | D | 6.67 | 9 | 0.741 | 0.776 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Thailand | japanese | Migii JLPT | Low fit | Todaii | A | 6.66 | 12 | 0.555 | 0.377 | ✗ | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Taiwan | moji辭書: 日文學習字典 | Migii JLPT | Conquesting | Todaii | A | 6.60 | 11 | 0.600 | 0.693 | ✓ | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Japan | luyện thi jlpt | Migii JLPT | Core fit |  | D | 6.59 | 12 | 0.549 | 0.497 | ✗ | high | Giữ nguyên, không tăng | CPA đã vượt mức bình thường của app trên tier này — chưa nên đổ thêm ngân sách dù đúng hướng. |
| Vietnam | ứng dụng tiếng nhật | Mazii | Low fit |  | D | 6.58 | 52 | 0.127 | 0.249 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Indonesia | kanji | Migii JLPT | Adjacent fit |  | C | 6.55 | 32 | 0.205 | 0.256 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Korea | jlpt n5 | Migii JLPT | Core fit |  | D | 6.52 | 27 | 0.242 | 0.381 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| United States | renshuu learn japanese | Todaii | Core fit |  | D | 6.48 | 7 | 0.926 | 1.248 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | 漢字検索 | Mazii | Core fit |  | D | 6.38 | 9 | 0.709 | 1.175 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Korea | 회독jlpt | Todaii | Adjacent fit | Migii JLPT | B | 6.36 | 14 | 0.454 | 0.776 | ✓ | high | Giảm dần có kiểm soát | App khác (Migii JLPT) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| Thailand | bunpo | Migii JLPT | Conquesting |  | C | 6.29 | 47 | 0.134 | 0.181 | ✓ | high | Giữ ngân sách test | Conquesting hiệu quả trong cap — duy trì ngân sách riêng, không trộn vào ngân sách chính. |
| Thailand | shirabe jisho | Todaii | Conquesting | Migii JLPT | A | 6.28 | 33 | 0.190 | 0.238 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Vietnam | minano nihongo 50 bài | Migii JLPT | Low fit |  | B | 6.26 | 13 | 0.482 | 0.375 | ✗ | high | Giảm / dừng | Ít liên quan sản phẩm và CPA đã vượt mức bình thường — ưu tiên cắt trước. |
| Japan | jlptn1 | Migii JLPT | Core fit |  | D | 6.18 | 14 | 0.442 | 0.497 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 簡單日語 | HeyJapan | Adjacent fit | Todaii | D | 6.12 | 8 | 0.764 | 0.881 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| United States | japanese vocabulary | Todaii | Adjacent fit |  | D | 6.06 | 5 | 1.212 | 1.130 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | hiragana and katakana | Mazii | Adjacent fit | Migii JLPT | D | 6.03 | 7 | 0.861 | 0.241 | ✗ | medium | Giữ dẫn đầu, siết cap | Đúng tier phù hợp nhất nhưng CPA ($0.861 nếu có) đang vượt mức bình thường của chính app trên tier này. |
| Vietnam | tiếng nhật | Mazii | Low fit | Migii JLPT | B | 6.00 | 32 | 0.187 | 0.249 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Japan | riki | Migii JLPT | Conquesting |  | A | 5.90 | 13 | 0.454 | 0.648 | ✓ | high | Giữ ngân sách test | Conquesting hiệu quả trong cap — duy trì ngân sách riêng, không trộn vào ngân sách chính. |
| Taiwan | 日语 | Todaii | Core fit | HeyJapan | D | 5.81 | 11 | 0.528 | 1.062 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Japan | minna no nihongo | Migii JLPT | Low fit |  | B | 5.79 | 13 | 0.445 | 0.526 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Taiwan | chopin jlpt | Migii JLPT | Conquesting |  | B | 5.73 | 11 | 0.521 | 0.693 | ✓ | high | Giữ ngân sách test | Conquesting hiệu quả trong cap — duy trì ngân sách riêng, không trộn vào ngân sách chính. |
| United States | takoboto | Mazii | Conquesting | Todaii | B | 5.69 | 27 | 0.211 | 0.513 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Hong Kong | 日文單字 | Migii JLPT | Adjacent fit | Todaii | D | 5.48 | 3 | 1.828 | 0.515 | ✗ | medium | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Thailand | kanji | Todaii | Adjacent fit | Migii JLPT | A | 5.47 | 20 | 0.274 | 0.352 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Vietnam | hiragana | Migii JLPT | Low fit |  | B | 5.46 | 15 | 0.364 | 0.375 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Taiwan | todai japanese | Todaii | Core fit |  | D | 5.44 | 18 | 0.302 | 1.062 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Korea | jlpt n3 | Todaii | Adjacent fit | Migii JLPT | D | 5.40 | 13 | 0.415 | 0.776 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Hong Kong | jlpt practice | Todaii | Adjacent fit |  | D | 5.31 | 8 | 0.664 | 0.724 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | read japanese | Todaii | Core fit |  | D | 5.29 | 4 | 1.323 | 1.248 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Korea | japanese | Migii JLPT | Low fit | Todaii | A | 5.28 | 16 | 0.330 | 0.361 | ✓ | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Korea | jlpt n4 | Migii JLPT | Core fit | Todaii | D | 5.27 | 21 | 0.251 | 0.381 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Korea | 일본어 단어 | Todaii | Adjacent fit |  | D | 5.27 | 6 | 0.878 | 0.776 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Hong Kong | jlpt n3 | Todaii | Adjacent fit |  | D | 5.20 | 10 | 0.520 | 0.724 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Japan | jlpt in nepali | Migii JLPT | Core fit |  | C | 5.19 | 8 | 0.649 | 0.497 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | app tiếng nhật | Mazii | Low fit |  | D | 5.07 | 26 | 0.195 | 0.249 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Japan | nihongo | Migii JLPT | Low fit | Mazii | B | 5.07 | 12 | 0.422 | 0.526 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Taiwan | 簡單日語 | Todaii | Core fit | HeyJapan | D | 5.04 | 9 | 0.560 | 1.062 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Hong Kong | jlpt n1 | Todaii | Adjacent fit |  | D | 4.90 | 6 | 0.817 | 0.724 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | jlpt n1 | Migii JLPT | Core fit |  | D | 4.81 | 11 | 0.438 | 0.497 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | nhk easy japanese news | Todaii | Conquesting | Migii JLPT | D | 4.80 | 18 | 0.267 | 0.620 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Korea | jlpt 앱 | Migii JLPT | Core fit |  | D | 4.72 | 17 | 0.278 | 0.381 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | easy japanese | Todaii | Core fit |  | D | 4.72 | 10 | 0.472 | 1.062 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Thailand | n5 | Migii JLPT | Core fit |  | D | 4.68 | 19 | 0.247 | 0.388 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Japan | jlpt n5 | Migii JLPT | Core fit |  | D | 4.67 | 13 | 0.359 | 0.497 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Thailand | พื้นฐานภาษาญี่ปุ่น | Todaii | Core fit |  | D | 4.64 | 12 | 0.387 | 0.384 | ✗ | high | Giữ nguyên, không tăng | CPA đã vượt mức bình thường của app trên tier này — chưa nên đổ thêm ngân sách dù đúng hướng. |
| Thailand | hiragana | Migii JLPT | Low fit | Todaii | A | 4.61 | 6 | 0.769 | 0.377 | ✗ | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Japan | n5 | Migii JLPT | Core fit |  | D | 4.57 | 11 | 0.415 | 0.497 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 大家的日本語 | Todaii | Adjacent fit | HeyJapan, Migii JLPT | A | 4.56 | 6 | 0.760 | 0.970 | ✓ | high | Giảm mạnh / rút | App khác (HeyJapan) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Japan | 日本語能力試験 | Migii JLPT | Low fit |  | B | 4.54 | 14 | 0.324 | 0.526 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Korea | 일본어 | Migii JLPT | Low fit | Todaii | C | 4.54 | 18 | 0.252 | 0.361 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Thailand | mochikanji | Migii JLPT | Adjacent fit |  | D | 4.54 | 58 | 0.078 | 0.244 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | todaii | Todaii | Brand |  | B | 4.51 | 67 | 0.067 | 0.139 | ✓ | high | Tăng bid — bảo vệ brand | Từ khóa thương hiệu của chính app nhưng SOV chưa áp đảo — có đối thủ (kể cả ngoài) đang giành khách tìm đúng tên mình. |
| Taiwan | 日本語 | Mazii | Low fit | Todaii | A | 4.48 | 8 | 0.560 | 0.683 | ✓ | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Hong Kong | jlpt prep | Todaii | Adjacent fit |  | D | 4.46 | 8 | 0.557 | 0.724 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Korea | 일본 | Todaii | Core fit |  | D | 4.46 | 15 | 0.297 | 0.592 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | moji | Todaii | Conquesting | Mazii | A | 4.43 | 7 | 0.633 | 0.620 | ✗ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Korea | japanese learning app | Todaii | Core fit |  | D | 4.42 | 15 | 0.294 | 0.592 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | hiragana | Migii JLPT | Low fit |  | D | 4.41 | 25 | 0.176 | 0.336 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Korea | jlpt n3 | Migii JLPT | Core fit | Todaii | D | 4.39 | 17 | 0.258 | 0.381 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Taiwan | jlpt n2 | Todaii | Adjacent fit |  | D | 4.39 | 8 | 0.549 | 0.970 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Korea | jlpt 시험 | Todaii | Adjacent fit | Migii JLPT | D | 4.35 | 5 | 0.870 | 0.776 | ✗ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Hong Kong | jlpt n4 | Todaii | Adjacent fit | Migii JLPT | D | 4.33 | 8 | 0.541 | 0.724 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Korea | 일본 뉴스 | Todaii | Core fit |  | D | 4.32 | 19 | 0.227 | 0.592 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Hong Kong | 日本 | Todaii | Core fit |  | D | 4.28 | 6 | 0.714 | 0.840 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | 日本語検定 | Migii JLPT | Low fit |  | B | 4.27 | 4 | 1.068 | 0.526 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| United States | learning language japanese | Todaii | Core fit |  | D | 4.16 | 6 | 0.694 | 1.248 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | kanji study | Migii JLPT | Conquesting |  | B | 4.08 | 8 | 0.510 | 0.184 | ✗ | high | Test thêm | Từ khóa tên đối thủ ngoài — nên giữ ngân sách test riêng, chưa mở rộng khi mẫu còn nhỏ. |
| Hong Kong | jlpt n2 | Todaii | Adjacent fit | Migii JLPT | D | 4.07 | 4 | 1.018 | 0.724 | ✗ | high | Giữ dẫn đầu, siết cap | Đúng tier phù hợp nhất nhưng CPA ($1.018 nếu có) đang vượt mức bình thường của chính app trên tier này. |
| Hong Kong | 學習日語 | Todaii | Core fit |  | D | 4.05 | 3 | 1.352 | 0.840 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Thailand | nhk | Todaii | Core fit |  | A | 4.00 | 15 | 0.267 | 0.384 | ✓ | high | Giữ nguyên | Đúng hướng sản phẩm, SOV đã cao — duy trì. |
| Taiwan | jlpt n5 | Migii JLPT | Core fit |  | D | 3.96 | 6 | 0.660 | 0.776 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Korea | jlpt n2 | Todaii | Adjacent fit | Migii JLPT | D | 3.96 | 7 | 0.566 | 0.776 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| United States | japan news | Todaii | Core fit |  | D | 3.94 | 4 | 0.985 | 1.248 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | renshuu | Migii JLPT | Low fit |  | C | 3.88 | 9 | 0.431 | 0.526 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Vietnam | mazi | Mazii | Brand |  | B | 3.86 | 174 | 0.022 | 0.059 | ✓ | high | Tăng bid — bảo vệ brand | Từ khóa thương hiệu của chính app nhưng SOV chưa áp đảo — có đối thủ (kể cả ngoài) đang giành khách tìm đúng tên mình. |
| Japan | hackkanji | Migii JLPT | Adjacent fit |  | D | 3.86 | 8 | 0.482 | 0.592 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Korea | jlpt n1 | Todaii | Adjacent fit | Migii JLPT | D | 3.83 | 7 | 0.548 | 0.776 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Vietnam | từ vựng tiếng nhật | Migii JLPT | Adjacent fit | Mazii | A | 3.78 | 15 | 0.252 | 0.280 | ✓ | high | Giảm mạnh / rút | App khác (Mazii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Japan | mochi kanji | Migii JLPT | Adjacent fit |  | D | 3.69 | 7 | 0.528 | 0.592 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | translate | Mazii | Low fit |  | D | 3.63 | 3 | 1.211 | 0.798 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Vietnam | học kanji | Migii JLPT | Adjacent fit |  | D | 3.56 | 12 | 0.297 | 0.280 | ✗ | high | Giữ nguyên, không tăng | CPA đã vượt mức bình thường của app trên tier này — chưa nên đổ thêm ngân sách dù đúng hướng. |
| Taiwan | jlpt單字 | HeyJapan | Low fit |  | D | 3.55 | 4 | 0.886 | 1.313 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Japan | kana | Mazii | Adjacent fit |  | D | 3.54 | 3 | 1.178 | 0.241 | ✗ | medium | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | 日本語 | Migii JLPT | Low fit | Mazii | D | 3.53 | 5 | 0.706 | 0.526 | ✗ | high | Giữ dẫn đầu, siết cap | Đúng tier phù hợp nhất nhưng CPA ($0.706 nếu có) đang vượt mức bình thường của chính app trên tier này. |
| Korea | 회독jlpt | Migii JLPT | Core fit | Todaii | B | 3.52 | 4 | 0.880 | 0.381 | ✗ | high | Giữ dẫn đầu, siết cap | Đúng tier phù hợp nhất nhưng CPA ($0.880 nếu có) đang vượt mức bình thường của chính app trên tier này. |
| Taiwan | 日語 | Mazii | Low fit | HeyJapan, Todaii | B | 3.47 | 8 | 0.433 | 0.683 | ✓ | high | Giảm dần có kiểm soát | App khác (Todaii) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| United States | japanese flashcards | Todaii | Core fit |  | B | 3.45 | 3 | 1.150 | 1.248 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Korea | jlpt n1 | Migii JLPT | Core fit | Todaii | D | 3.41 | 12 | 0.284 | 0.381 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| United States | japanese grammar | Todaii | Core fit | Migii JLPT | D | 3.33 | 5 | 0.666 | 1.248 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Korea | jlpt n2 | Migii JLPT | Core fit | Todaii | D | 3.29 | 13 | 0.253 | 0.381 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Vietnam | học tiếng nhật | Migii JLPT | Low fit | Mazii | B | 3.19 | 5 | 0.637 | 0.375 | ✗ | high | Giảm dần có kiểm soát | App khác (Mazii) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| Japan | mimikara | Migii JLPT | Conquesting |  | B | 3.18 | 5 | 0.636 | 0.648 | ✓ | high | Test thêm | Từ khóa tên đối thủ ngoài — nên giữ ngân sách test riêng, chưa mở rộng khi mẫu còn nhỏ. |
| Japan | kanji n3 | Migii JLPT | Core fit |  | D | 3.17 | 5 | 0.634 | 0.497 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Taiwan | maru日文五十音特訓零基礎自學平假名片假名初級單字 | Todaii | Adjacent fit |  | D | 3.13 | 6 | 0.522 | 0.970 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | jisho | Todaii | Conquesting | Mazii | B | 3.13 | 2 | 1.563 | 1.000 | ✗ | high | Giảm dần có kiểm soát | App khác (None) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| Japan | vocabulary | Mazii | Core fit |  | D | 3.11 | 4 | 0.777 | 1.175 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | việt nhật | Mazii | Low fit |  | D | 3.09 | 16 | 0.193 | 0.249 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Thailand | คำศัพท์ภาษาญี่ปุ่น | Migii JLPT | Low fit |  | D | 2.92 | 6 | 0.487 | 0.377 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| United States | language learning app | Todaii | Core fit |  | D | 2.92 | 3 | 0.973 | 1.248 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | n4 | Migii JLPT | Core fit |  | B | 2.89 | 2 | 1.447 | 0.574 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | migi jlpt | Migii JLPT | Core fit |  | D | 2.86 | 7 | 0.409 | 0.497 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Hong Kong | jlpt考試 | Todaii | Adjacent fit |  | D | 2.86 | 2 | 1.431 | 0.724 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Hong Kong | jlpt vocabulary | Todaii | Adjacent fit |  | D | 2.85 | 6 | 0.474 | 0.724 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | kanji lookup | Mazii | Core fit | Migii JLPT | D | 2.81 | 4 | 0.703 | 1.175 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Japan | belajar bahasa jepang | Migii JLPT | Low fit |  | D | 2.78 | 7 | 0.397 | 0.526 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Vietnam | áp học tiếng nhật | Mazii | Low fit |  | D | 2.77 | 13 | 0.213 | 0.249 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Japan | my jlpt | Migii JLPT | Core fit |  | A | 2.76 | 14 | 0.197 | 0.497 | ✓ | high | Giữ nguyên | Đúng hướng sản phẩm, SOV đã cao — duy trì. |
| Taiwan | 五十音輕鬆學 | Migii JLPT | Low fit | HeyJapan | A | 2.76 | 6 | 0.461 | 0.336 | ✗ | high | Giảm mạnh / rút | App khác (HeyJapan) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Taiwan | jisho japanese dictionary | Mazii | Conquesting |  | D | 2.73 | 6 | 0.455 | 0.678 | ✓ | high | Test thêm | Từ khóa tên đối thủ ngoài — nên giữ ngân sách test riêng, chưa mở rộng khi mẫu còn nhỏ. |
| Japan | japanese jlpt | Migii JLPT | Core fit |  | D | 2.69 | 13 | 0.207 | 0.497 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Hong Kong | jlpt listening | Todaii | Adjacent fit |  | D | 2.68 | 7 | 0.383 | 0.724 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Taiwan | yomiwa | Mazii | Low fit |  | D | 2.67 | 3 | 0.890 | 0.683 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Vietnam | jlpt n1 | Migii JLPT | Core fit |  | D | 2.59 | 16 | 0.162 | 0.186 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Taiwan | 學日語 | Todaii | Core fit | HeyJapan | A | 2.59 | 3 | 0.863 | 1.062 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Japan | ngữ pháp tiếng nhật | Mazii | Low fit |  | D | 2.57 | 2 | 1.286 | 0.798 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Hong Kong | jlpt vocab | Todaii | Adjacent fit |  | D | 2.52 | 8 | 0.315 | 0.724 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Korea | jlpt 단어 | Migii JLPT | Core fit | Todaii | C | 2.50 | 16 | 0.156 | 0.381 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Vietnam | kanji n5 | Migii JLPT | Core fit |  | D | 2.50 | 8 | 0.312 | 0.186 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Taiwan | renshuu | Migii JLPT | Low fit |  | B | 2.46 | 1 | 2.462 | 0.336 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Vietnam | từ điển tiếng nhật | Mazii | Core fit |  | D | 2.42 | 13 | 0.186 | 0.158 | ✗ | high | Giữ nguyên, không tăng | CPA đã vượt mức bình thường của app trên tier này — chưa nên đổ thêm ngân sách dù đúng hướng. |
| Vietnam | từ điển nhật việt | Mazii | Core fit |  | D | 2.37 | 32 | 0.074 | 0.158 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Hong Kong | jlpt | Migii JLPT | Core fit | Todaii | B | 2.28 | 4 | 0.571 | 0.898 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Taiwan | 日文 | Mazii | Low fit | HeyJapan, Todaii | A | 2.26 | 6 | 0.377 | 0.683 | ✓ | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Indonesia | kanji n5 | Migii JLPT | Core fit |  | B | 2.26 | 10 | 0.226 | 0.177 | ✗ | high | Giữ nguyên, không tăng | CPA đã vượt mức bình thường của app trên tier này — chưa nên đổ thêm ngân sách dù đúng hướng. |
| Thailand | hiragana memory hint thai | Migii JLPT | Low fit |  | D | 2.21 | 28 | 0.079 | 0.377 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Japan | mikun | Migii JLPT | Conquesting |  | B | 2.19 | 8 | 0.274 | 0.648 | ✓ | high | Test thêm | Từ khóa tên đối thủ ngoài — nên giữ ngân sách test riêng, chưa mở rộng khi mẫu còn nhỏ. |
| Taiwan | 日語閱讀 | Todaii | Core fit |  | D | 2.18 | 2 | 1.090 | 1.062 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Taiwan | todai easy japanese | Todaii | Core fit |  | D | 2.17 | 7 | 0.310 | 1.062 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | jlpt n5 | Migii JLPT | Core fit | Todaii | D | 2.15 | 4 | 0.537 | 0.574 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Vietnam | japan | Mazii | Low fit |  | D | 2.14 | 7 | 0.306 | 0.249 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Indonesia | japanese | Migii JLPT | Low fit |  | B | 2.12 | 11 | 0.192 | 0.139 | ✗ | high | Giảm / dừng | Ít liên quan sản phẩm và CPA đã vượt mức bình thường — ưu tiên cắt trước. |
| United States | japanese quiz | Todaii | Core fit |  | D | 2.10 | 4 | 0.525 | 1.248 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | jlpt 練習 | Migii JLPT | Core fit |  | D | 2.09 | 1 | 2.085 | 0.497 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Hong Kong | mazii | Mazii | Brand |  | B | 2.07 | 49 | 0.042 | 0.065 | ✓ | high | Tăng bid — bảo vệ brand | Từ khóa thương hiệu của chính app nhưng SOV chưa áp đảo — có đối thủ (kể cả ngoài) đang giành khách tìm đúng tên mình. |
| Taiwan | n1 | Migii JLPT | Core fit |  | D | 2.06 | 3 | 0.686 | 0.776 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | jlpt n2 | Todaii | Adjacent fit |  | D | 2.06 | 2 | 1.030 | 1.130 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | jpt | Migii JLPT | Low fit |  | B | 2.04 | 3 | 0.679 | 0.526 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Thailand | japanese dictionary | Todaii | Adjacent fit |  | D | 2.03 | 5 | 0.407 | 0.352 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | n4 | Migii JLPT | Core fit |  | D | 2.00 | 11 | 0.182 | 0.497 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Thailand | write it! japanese | Migii JLPT | Low fit |  | D | 1.98 | 4 | 0.495 | 0.377 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Korea | jlpt 문제 | Migii JLPT | Core fit |  | D | 1.96 | 10 | 0.196 | 0.381 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Vietnam | tiếng nhật n5 | Migii JLPT | Core fit |  | A | 1.96 | 8 | 0.245 | 0.186 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | 日文字典 | Mazii | Low fit |  | D | 1.92 | 1 | 1.920 | 0.798 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Indonesia | hiragana katakana | Migii JLPT | Low fit |  | C | 1.92 | 9 | 0.213 | 0.139 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Taiwan | 日語文章閱讀 | Todaii | Core fit |  | D | 1.91 | 1 | 1.912 | 1.062 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Indonesia | kamus bahasa jepang | Migii JLPT | Low fit |  | B | 1.87 | 6 | 0.312 | 0.139 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| United States | nhk world japan | Todaii | Core fit |  | D | 1.87 | 3 | 0.624 | 1.248 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Taiwan | 日語檢定 | Migii JLPT | Low fit |  | D | 1.86 | 2 | 0.929 | 0.336 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Vietnam | học kanji tiếng nhật | Migii JLPT | Adjacent fit | Mazii | D | 1.85 | 7 | 0.264 | 0.280 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Korea | jlpt 시험 | Migii JLPT | Core fit | Todaii | D | 1.82 | 13 | 0.140 | 0.381 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Vietnam | jlpt n4 | Migii JLPT | Core fit |  | D | 1.82 | 15 | 0.121 | 0.186 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Hong Kong | mazii辞書日語學習詞典 | Mazii | Brand |  | D | 1.75 | 22 | 0.079 | 0.065 | ✗ | high | Giữ nguyên | Từ khóa brand, SOV đã tốt. |
| Japan | anki n2 | Migii JLPT | Conquesting |  | B | 1.73 | 4 | 0.433 | 0.648 | ✓ | high | Test thêm | Từ khóa tên đối thủ ngoài — nên giữ ngân sách test riêng, chưa mở rộng khi mẫu còn nhỏ. |
| Japan | jlptn2 | Migii JLPT | Core fit |  | D | 1.72 | 5 | 0.343 | 0.497 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | mazill | Mazii | Brand |  | D | 1.68 | 34 | 0.049 | 0.059 | ✓ | high | Giữ nguyên | Từ khóa brand, SOV đã tốt. |
| United States | wanikani | Todaii | Core fit |  | C | 1.63 | 1 | 1.633 | 1.248 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | human japanese | Mazii | Low fit |  | D | 1.60 | 1 | 1.596 | 0.309 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Taiwan | n2 | Migii JLPT | Core fit |  | A | 1.59 | 7 | 0.227 | 0.776 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | luyện nghe tiếng nhật | Migii JLPT | Low fit |  | D | 1.59 | 4 | 0.396 | 0.375 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Korea | jlpt 기출 문제 | Todaii | Adjacent fit |  | D | 1.59 | 0 |  | 0.776 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Taiwan | 日語閱讀練習 | Todaii | Core fit |  | D | 1.59 | 1 | 1.587 | 1.062 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Hong Kong | jlpt n5 | Todaii | Adjacent fit | Migii JLPT | D | 1.56 | 8 | 0.195 | 0.724 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Japan | app học tiếng nhật | Mazii | Low fit |  | A | 1.48 | 2 | 0.739 | 0.798 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| United States | n3 jlpt | Migii JLPT | Core fit |  | D | 1.44 | 4 | 0.360 | 0.574 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | learn kanji | Migii JLPT | Adjacent fit |  | A | 1.43 | 6 | 0.238 | 0.280 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | kanji | Migii JLPT | Adjacent fit | Mazii | A | 1.40 | 4 | 0.350 | 0.592 | ✓ | high | Giảm mạnh / rút | App khác (Mazii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Korea | jlpt 회독 | Migii JLPT | Core fit |  | D | 1.39 | 2 | 0.694 | 0.381 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | japanese | Mazii | Low fit |  | C | 1.38 | 1 | 1.379 | 0.798 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Vietnam | jlpt n3 | Migii JLPT | Core fit |  | D | 1.37 | 10 | 0.137 | 0.186 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Japan | dịch nhật việt | Mazii | Low fit |  | D | 1.36 | 2 | 0.682 | 0.798 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| United States | todaii japanese | Todaii | Brand |  | B | 1.36 | 16 | 0.085 | 0.180 | ✓ | high | Tăng bid — bảo vệ brand | Từ khóa thương hiệu của chính app nhưng SOV chưa áp đảo — có đối thủ (kể cả ngoài) đang giành khách tìm đúng tên mình. |
| Taiwan | jlpt n1 | Migii JLPT | Core fit | Todaii | D | 1.29 | 3 | 0.429 | 0.776 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Vietnam | từ vựng tiếng nhật | Mazii | Core fit | Migii JLPT | A | 1.28 | 9 | 0.143 | 0.158 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Taiwan | todaii: easy japanese | Todaii | Brand |  | D | 1.26 | 4 | 0.315 | 0.139 | ✗ | high | Giữ nguyên | Từ khóa brand, SOV đã tốt. |
| Thailand | hiragana | Todaii | Adjacent fit | Migii JLPT | A | 1.25 | 3 | 0.416 | 0.352 | ✗ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm và gần như không còn thị phần cho đối thủ ngoài — hấp thụ SOV các app kia nhường lại. |
| Vietnam | từ điển | Mazii | Core fit |  | D | 1.23 | 10 | 0.123 | 0.158 | ✓ | high | Tăng bid | Đúng hướng sản phẩm, CPA trong ngưỡng bình thường, còn dư địa SOV trước đối thủ ngoài. |
| Vietnam | jlpt learn | Migii JLPT | Core fit |  | D | 1.22 | 7 | 0.174 | 0.186 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Taiwan | 辞書アプリ コトバンク | Mazii | Low fit |  | D | 1.20 | 3 | 0.399 | 0.683 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Japan | tiếng nhật jlpt | Migii JLPT | Core fit |  | D | 1.20 | 3 | 0.401 | 0.497 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | 国語辞典 | Mazii | Low fit |  | D | 1.19 | 0 |  | 0.798 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Hong Kong | nhk新聞 | Todaii | Core fit |  | D | 1.19 | 4 | 0.297 | 0.840 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | language learning | Todaii | Core fit |  | D | 1.17 | 3 | 0.390 | 1.248 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | jlpt | Todaii | Adjacent fit | Migii JLPT | B | 1.16 | 1 | 1.159 | 1.130 | ✗ | high | Giảm dần có kiểm soát | App khác (Migii JLPT) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| Hong Kong | jlpt test | Migii JLPT | Core fit |  | D | 1.14 | 1 | 1.140 | 0.898 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | moji | Todaii | Conquesting | Mazii | C | 1.14 | 3 | 0.380 | 1.000 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Thailand | n3 | Migii JLPT | Core fit | Todaii | A | 1.13 | 2 | 0.566 | 0.388 | ✗ | high | Giảm mạnh / rút | App khác (None) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| United States | bunpo | Mazii | Conquesting | Todaii | C | 1.12 | 1 | 1.117 | 0.513 | ✗ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Taiwan | jpt n3 | Todaii | Adjacent fit |  | D | 1.12 | 1 | 1.118 | 0.970 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Taiwan | jlpt 考古題 | Todaii | Adjacent fit |  | D | 1.11 | 0 |  | 0.970 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | hiragana practice | Mazii | Adjacent fit |  | D | 1.10 | 2 | 0.549 | 0.241 | ✗ | medium | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | jlpt n2 | Migii JLPT | Core fit |  | D | 1.10 | 8 | 0.138 | 0.186 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | mirai japanese | Mazii | Low fit |  | D | 1.08 | 1 | 1.085 | 0.309 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| United States | lingodeer | Todaii | Core fit |  | D | 1.07 | 0 |  | 1.248 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | ひらがな | Mazii | Low fit |  | D | 1.05 | 0 |  | 0.798 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| United States | n5 | Migii JLPT | Core fit |  | D | 1.05 | 1 | 1.047 | 0.574 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | japanese language learning app | Todaii | Core fit |  | D | 1.05 | 2 | 0.524 | 1.248 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | 日本語勉強 | Migii JLPT | Low fit | Mazii | D | 1.04 | 7 | 0.148 | 0.526 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Vietnam | ap tiếng nhật | Mazii | Low fit |  | D | 1.02 | 18 | 0.057 | 0.249 | ✓ | high | Giữ mức thấp | Ít liên quan sản phẩm nhưng CPA vẫn trong ngưỡng — có thể giữ ở mức test thấp. |
| Taiwan | weblio | Mazii | Low fit |  | D | 1.00 | 4 | 0.250 | 0.683 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Vietnam | mazil | Mazii | Brand |  | D | 1.00 | 27 | 0.037 | 0.059 | ✓ | high | Giữ nguyên | Từ khóa brand, SOV đã tốt. |
| United States | jlpt n5 | Todaii | Adjacent fit | Migii JLPT | D | 0.99 | 0 |  | 1.130 |  | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Japan | jlpt-n2 | Migii JLPT | Core fit |  | D | 0.97 | 3 | 0.324 | 0.497 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | học tiếng nhật n5 n1 | Migii JLPT | Core fit |  | D | 0.96 | 2 | 0.478 | 0.186 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | jlpt n1 | Todaii | Adjacent fit |  | D | 0.96 | 2 | 0.482 | 1.130 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Hong Kong | 日語字典 | Mazii | Low fit |  | D | 0.95 | 6 | 0.158 | 0.640 | ✓ | medium | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Thailand | shirabe jisho | Migii JLPT | Conquesting | Todaii | A | 0.95 | 3 | 0.318 | 0.181 | ✗ | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Korea | 일단공부 | Todaii | Core fit |  | C | 0.95 | 2 | 0.476 | 0.592 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | dịch tiếng nhật | Mazii | Low fit |  | C | 0.94 | 1 | 0.943 | 0.798 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Japan | 辞書 | Mazii | Low fit |  | C | 0.92 | 2 | 0.462 | 0.798 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Hong Kong | jlpt n5 | Migii JLPT | Core fit | Todaii | D | 0.92 | 0 |  | 0.898 |  | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| United States | nhk | Todaii | Core fit |  | C | 0.88 | 4 | 0.219 | 1.248 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Taiwan | mazi | Mazii | Brand |  | D | 0.85 | 5 | 0.170 | 0.241 | ✓ | high | Giữ nguyên | Từ khóa brand, SOV đã tốt. |
| Indonesia | hiragana | Migii JLPT | Low fit |  | C | 0.85 | 3 | 0.285 | 0.139 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Vietnam | dịch tiếng nhật | Mazii | Low fit |  | D | 0.84 | 5 | 0.168 | 0.249 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Japan | n3 practice | Migii JLPT | Core fit |  | D | 0.78 | 1 | 0.775 | 0.497 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | easy japanese | Todaii | Core fit |  | D | 0.78 | 8 | 0.098 | 1.248 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | kanji n5 | Migii JLPT | Core fit |  | D | 0.77 | 1 | 0.774 | 0.497 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Indonesia | kanji study | Migii JLPT | Conquesting |  | C | 0.76 | 3 | 0.254 | 0.356 | ✓ | medium | Test thêm | Từ khóa tên đối thủ ngoài — nên giữ ngân sách test riêng, chưa mở rộng khi mẫu còn nhỏ. |
| Hong Kong | 日語 | Mazii | Low fit | Todaii | A | 0.75 | 4 | 0.187 | 0.640 | ✓ | medium | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Taiwan | todai | Todaii | Core fit |  | D | 0.75 | 7 | 0.107 | 1.062 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Thailand | japanese language | Todaii | Core fit | Migii JLPT | D | 0.72 | 5 | 0.144 | 0.384 | ✓ | high | Giữ dẫn đầu | Đúng tier phù hợp nhất trong nhóm, CPA trong ngưỡng bình thường. |
| Taiwan | n4 | Migii JLPT | Core fit |  | D | 0.70 | 2 | 0.352 | 0.776 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | learning japanese | Mazii | Low fit |  | D | 0.69 | 0 |  | 0.798 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Japan | hiragana and katakana | Migii JLPT | Low fit | Mazii | D | 0.69 | 3 | 0.231 | 0.526 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Japan | jlpt 対策 | Migii JLPT | Core fit |  | D | 0.68 | 1 | 0.679 | 0.497 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | todaii easy japanese news | Migii JLPT | Cross-brand (nội bộ) |  | D | 0.68 | 2 | 0.341 | 0.499 | ✓ | low | Rút | Đang bid brand của app eUp khác — không có lý do sản phẩm chính đáng, bất kể CPA. |
| Japan | jlpt prep | Migii JLPT | Core fit |  | D | 0.67 | 2 | 0.334 | 0.497 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Thailand | การฝึกสอบ jlpt | Migii JLPT | Core fit |  | D | 0.67 | 3 | 0.223 | 0.388 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Korea | read japanese | Todaii | Core fit |  | D | 0.67 | 5 | 0.134 | 0.592 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Hong Kong | 日本語 | Mazii | Low fit | Todaii | A | 0.66 | 4 | 0.166 | 0.640 | ✓ | medium | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Japan | 日本語入力 | Mazii | Low fit |  | C | 0.66 | 0 |  | 0.798 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Taiwan | n3 | Migii JLPT | Core fit |  | D | 0.66 | 1 | 0.657 | 0.776 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Hong Kong | jlpt grammar | Todaii | Adjacent fit |  | D | 0.66 | 6 | 0.110 | 0.724 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | mazil | Mazii | Brand |  | D | 0.65 | 9 | 0.072 | 0.319 | ✓ | high | Giữ nguyên | Từ khóa brand, SOV đã tốt. |
| Taiwan | 日语 翻译 中文 | Mazii | Low fit |  | D | 0.64 | 3 | 0.213 | 0.683 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Japan | anki n1 | Migii JLPT | Conquesting |  | A | 0.63 | 0 |  | 0.648 |  | high | Test thêm | Từ khóa tên đối thủ ngoài — nên giữ ngân sách test riêng, chưa mở rộng khi mẫu còn nhỏ. |
| Japan | moji | Migii JLPT | Conquesting |  | C | 0.63 | 0 |  | 0.648 |  | high | Test thêm | Từ khóa tên đối thủ ngoài — nên giữ ngân sách test riêng, chưa mở rộng khi mẫu còn nhỏ. |
| Vietnam | app học tiếng nhật | Mazii | Low fit |  | D | 0.62 | 3 | 0.207 | 0.249 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Indonesia | n5 | Migii JLPT | Core fit |  | D | 0.62 | 4 | 0.154 | 0.177 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Taiwan | kanji study | Migii JLPT | Conquesting |  | D | 0.61 | 0 |  | 0.693 |  | high | Test thêm | Từ khóa tên đối thủ ngoài — nên giữ ngân sách test riêng, chưa mở rộng khi mẫu còn nhỏ. |
| Japan | vacab japanese | Mazii | Low fit |  | D | 0.59 | 0 |  | 0.798 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Thailand | คันจิ | Migii JLPT | Low fit |  | D | 0.59 | 2 | 0.297 | 0.377 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| United States | imiwa | Todaii | Core fit |  | D | 0.59 | 1 | 0.586 | 1.248 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | tiếng nhật | Migii JLPT | Low fit | Mazii | B | 0.58 | 3 | 0.192 | 0.375 | ✓ | high | Giảm dần có kiểm soát | App khác (Mazii) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| Taiwan | satori reader | Todaii | Core fit |  | D | 0.58 | 0 |  | 1.062 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | đề thi jlpt | Migii JLPT | Core fit |  | D | 0.56 | 0 |  | 0.497 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | từ vựng tiếng nhật | Mazii | Core fit |  | D | 0.55 | 0 |  | 1.175 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | jlpt n3 vocabulary | Migii JLPT | Core fit |  | D | 0.55 | 0 |  | 0.497 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Thailand | japanese language | Migii JLPT | Low fit | Todaii | D | 0.55 | 1 | 0.547 | 0.377 | ✗ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Thailand | ภาษาญี่ปุ่น | Migii JLPT | Low fit | Todaii | B | 0.54 | 1 | 0.541 | 0.377 | ✗ | high | Giảm dần có kiểm soát | App khác (Todaii) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| Hong Kong | 日文 | Mazii | Low fit | Todaii | B | 0.53 | 4 | 0.131 | 0.640 | ✓ | medium | Giảm dần có kiểm soát | App khác (Todaii) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| Thailand | japan | Todaii | Core fit |  | B | 0.53 | 3 | 0.176 | 0.384 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Hong Kong | mazii dict to learn japanese | Mazii | Brand |  | D | 0.52 | 1 | 0.522 | 0.065 | ✗ | high | Giữ nguyên | Từ khóa brand, SOV đã tốt. |
| Thailand | japanese vocabulary | Todaii | Adjacent fit |  | D | 0.51 | 3 | 0.168 | 0.352 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Thailand | ภาษาญี่ปุ่น ประโยค | Todaii | Core fit | Migii JLPT | D | 0.51 | 0 |  | 0.384 |  | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Taiwan | miggi | Migii JLPT | Low fit |  | A | 0.50 | 1 | 0.497 | 0.336 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Hong Kong | jlpt n4 | Migii JLPT | Core fit | Todaii | D | 0.49 | 0 |  | 0.898 |  | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Indonesia | jlpt n2 | Migii JLPT | Core fit |  | D | 0.49 | 1 | 0.488 | 0.177 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | 日本語の森 | Migii JLPT | Low fit |  | B | 0.49 | 4 | 0.122 | 0.526 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| United States | jlpt n3 | Todaii | Adjacent fit |  | D | 0.49 | 0 |  | 1.130 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | japan | Mazii | Low fit |  | D | 0.48 | 0 |  | 0.798 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| United States | japanese grammar | Migii JLPT | Low fit | Todaii | D | 0.48 | 1 | 0.481 | 0.336 | ✗ | medium | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| United States | jlpt n4 | Migii JLPT | Core fit |  | D | 0.48 | 1 | 0.483 | 0.574 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | japanese learning app | Todaii | Core fit |  | D | 0.48 | 1 | 0.479 | 1.248 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Taiwan | moji辞書: 日语学习词典 | Mazii | Conquesting |  | D | 0.47 | 1 | 0.473 | 0.678 | ✓ | high | Test thêm | Từ khóa tên đối thủ ngoài — nên giữ ngân sách test riêng, chưa mở rộng khi mẫu còn nhỏ. |
| Japan | nihongonomori | Migii JLPT | Low fit |  | C | 0.47 | 1 | 0.475 | 0.526 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Thailand | ภาษาญี่ปุ่น ประโยค | Migii JLPT | Low fit | Todaii | D | 0.46 | 0 |  | 0.377 |  | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Korea | japanese news app | Todaii | Core fit |  | D | 0.46 | 1 | 0.456 | 0.592 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | katakana | Migii JLPT | Low fit |  | C | 0.44 | 1 | 0.441 | 0.336 | ✗ | medium | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Indonesia | hiragana pro | Migii JLPT | Low fit |  | C | 0.43 | 2 | 0.215 | 0.139 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Japan | bunpo | Migii JLPT | Conquesting |  | D | 0.43 | 1 | 0.427 | 0.648 | ✓ | high | Test thêm | Từ khóa tên đối thủ ngoài — nên giữ ngân sách test riêng, chưa mở rộng khi mẫu còn nhỏ. |
| Taiwan | jlpt test | Migii JLPT | Core fit |  | D | 0.43 | 0 |  | 0.776 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | nihongo | Migii JLPT | Low fit |  | B | 0.41 | 1 | 0.413 | 0.375 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Thailand | japanese english | Todaii | Core fit |  | D | 0.40 | 2 | 0.198 | 0.384 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | katakana | Migii JLPT | Low fit |  | D | 0.39 | 1 | 0.391 | 0.375 | ✗ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| United States | nhk world | Todaii | Core fit |  | D | 0.39 | 0 |  | 1.248 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | jlpt n2 study | Migii JLPT | Core fit |  | D | 0.38 | 1 | 0.380 | 0.497 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | 翻译 | Mazii | Low fit |  | D | 0.37 | 0 |  | 0.798 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Indonesia | kanji n3 | Migii JLPT | Core fit |  | D | 0.37 | 1 | 0.374 | 0.177 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | jlptn4 | Migii JLPT | Core fit |  | D | 0.37 | 1 | 0.366 | 0.497 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Korea | japan news | Todaii | Core fit |  | D | 0.37 | 1 | 0.367 | 0.592 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | 日文 | Mazii | Low fit |  | D | 0.36 | 0 |  | 0.798 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| United States | jlpt n3 kanji | Migii JLPT | Core fit |  | D | 0.35 | 0 |  | 0.574 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | từ vựng n5 | Migii JLPT | Core fit |  | D | 0.35 | 1 | 0.351 | 0.186 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Taiwan | kotobank | Mazii | Low fit |  | D | 0.34 | 0 |  | 0.683 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Vietnam | hoc tieng nhat | Mazii | Low fit |  | D | 0.34 | 3 | 0.114 | 0.249 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Taiwan | jlpt n3 | Migii JLPT | Core fit |  | D | 0.34 | 1 | 0.339 | 0.776 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | 日本語 | Mazii | Low fit | Migii JLPT | D | 0.33 | 1 | 0.333 | 0.798 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Japan | 辞書無料 | Mazii | Low fit |  | D | 0.33 | 0 |  | 0.798 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Taiwan | 日文學習 | Migii JLPT | Low fit | HeyJapan, Todaii | A | 0.33 | 0 |  | 0.336 |  | high | Giảm mạnh / rút | App khác (Todaii) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Japan | ひらがな 無料 | Mazii | Low fit |  | D | 0.32 | 1 | 0.317 | 0.798 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Japan | riki online | Migii JLPT | Conquesting |  | B | 0.31 | 2 | 0.156 | 0.648 | ✓ | high | Test thêm | Từ khóa tên đối thủ ngoài — nên giữ ngân sách test riêng, chưa mở rộng khi mẫu còn nhỏ. |
| United States | jlpt practice | Migii JLPT | Core fit |  | D | 0.30 | 3 | 0.101 | 0.574 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | kanji n2 | Migii JLPT | Core fit |  | D | 0.30 | 1 | 0.300 | 0.186 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Indonesia | kanji n4 | Migii JLPT | Core fit |  | D | 0.29 | 2 | 0.146 | 0.177 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | todai easy japanese | Todaii | Core fit |  | D | 0.29 | 0 |  | 1.248 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | 国語辞典無料 | Mazii | Low fit |  | D | 0.28 | 0 |  | 0.798 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Japan | 辞書 無料 | Mazii | Low fit |  | D | 0.26 | 0 |  | 0.798 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Vietnam | kanji n1 | Migii JLPT | Core fit |  | D | 0.26 | 1 | 0.257 | 0.186 | ✗ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | jlpt n1 语法 lite | Migii JLPT | Core fit |  | D | 0.25 | 2 | 0.127 | 0.186 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Thailand | ไวยากรณ์ภาษาญี่ปุ่น | Migii JLPT | Low fit |  | D | 0.24 | 0 |  | 0.377 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Hong Kong | jlpt n2 | Migii JLPT | Core fit | Todaii | D | 0.23 | 1 | 0.234 | 0.898 | ✓ | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Japan | jlpt exam | Migii JLPT | Core fit |  | D | 0.23 | 3 | 0.075 | 0.497 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | jlptn3 | Migii JLPT | Core fit |  | D | 0.23 | 2 | 0.117 | 0.497 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Taiwan | nhk easy japanese news | Migii JLPT | Conquesting | Todaii | D | 0.22 | 0 |  | 0.693 |  | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Thailand | practice japanese | Todaii | Core fit |  | D | 0.22 | 0 |  | 0.384 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | japanese vocabulary | Migii JLPT | Adjacent fit |  | D | 0.21 | 0 |  | 0.280 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | kanji look and learn | Migii JLPT | Adjacent fit |  | D | 0.20 | 1 | 0.196 | 0.280 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | 日本語勉強 | Mazii | Low fit | Migii JLPT | D | 0.18 | 0 |  | 0.798 |  | high | Giữ tạm, theo dõi | Đối thủ ngoài đang chiếm phần lớn — ưu tiên xử lý external trước khi động tới phân bổ nội bộ. |
| Vietnam | từ điển hỗ trợ tiếng nhật | Mazii | Core fit |  | D | 0.15 | 0 |  | 0.158 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Thailand | n3 | Todaii | Adjacent fit | Migii JLPT | A | 0.15 | 1 | 0.150 | 0.352 | ✓ | high | Giảm mạnh / rút | App khác (None) đúng tier phù hợp hơn và không còn thị phần ngoài để mất — nhường hẳn. |
| Japan | 日本語を学ぶ | Mazii | Low fit |  | D | 0.14 | 1 | 0.144 | 0.798 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Taiwan | 平假名 | Migii JLPT | Low fit |  | D | 0.14 | 1 | 0.141 | 0.336 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Thailand | japanese learning | Todaii | Core fit |  | D | 0.12 | 1 | 0.123 | 0.384 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | tra từ điển tiếng nhật | Mazii | Core fit |  | D | 0.11 | 1 | 0.107 | 0.158 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Indonesia | bunpo | Migii JLPT | Conquesting |  | C | 0.11 | 0 |  | 0.356 |  | medium | Test thêm | Từ khóa tên đối thủ ngoài — nên giữ ngân sách test riêng, chưa mở rộng khi mẫu còn nhỏ. |
| Indonesia | kosakata jepang | Migii JLPT | Low fit |  | D | 0.11 | 0 |  | 0.139 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Indonesia | n4 | Migii JLPT | Core fit |  | D | 0.11 | 4 | 0.029 | 0.177 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | từ vựng n5 n1 tiếng nhật jlpt | Migii JLPT | Core fit |  | D | 0.11 | 0 |  | 0.186 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Indonesia | test jlpt | Migii JLPT | Core fit |  | D | 0.10 | 1 | 0.104 | 0.177 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Indonesia | n3 | Migii JLPT | Core fit |  | D | 0.09 | 1 | 0.094 | 0.177 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Indonesia | obodon: tes kanji jlpt | Migii JLPT | Core fit |  | D | 0.09 | 1 | 0.092 | 0.177 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| United States | n2 | Migii JLPT | Core fit |  | D | 0.08 | 0 |  | 0.574 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Thailand | ข่าวญี่ปุ่น | Todaii | Core fit |  | D | 0.08 | 1 | 0.084 | 0.384 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Indonesia | test n5 | Migii JLPT | Core fit |  | D | 0.07 | 1 | 0.075 | 0.177 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Indonesia | jlpt goi | Migii JLPT | Core fit |  | D | 0.06 | 0 |  | 0.177 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Indonesia | jlptn5 | Migii JLPT | Core fit |  | D | 0.06 | 0 |  | 0.177 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Hong Kong | mazi | Mazii | Brand |  | D | 0.05 | 3 | 0.017 | 0.065 | ✓ | high | Giữ nguyên | Từ khóa brand, SOV đã tốt. |
| Japan | 日 本 語 | Mazii | Low fit |  | D | 0.05 | 1 | 0.050 | 0.798 | ✓ | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| United States | japanese games | Mazii | Low fit |  | D | 0.05 | 0 |  | 0.309 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| United States | jisho | Mazii | Conquesting | Todaii | B | 0.05 | 2 | 0.025 | 0.513 | ✓ | high | Giảm dần có kiểm soát | App khác (None) đúng tier phù hợp hơn, nhưng còn đối thủ ngoài đáng kể — chuyển bid từ từ, không rút đột ngột. |
| United States | mirra | Mazii | Low fit |  | D | 0.05 | 0 |  | 0.309 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| United States | wagotabi | Mazii | Low fit |  | C | 0.05 | 0 |  | 0.309 |  | high | Theo dõi | Ít liên quan sản phẩm, mẫu nhỏ — chưa cần hành động, theo dõi thêm. |
| Indonesia | belajar bahasa jepang n5 ~ n1 | Migii JLPT | Core fit |  | D | 0.05 | 0 |  | 0.177 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Indonesia | jlptn4 | Migii JLPT | Core fit |  | D | 0.05 | 1 | 0.050 | 0.177 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Japan | jlpt 模擬試験 | Migii JLPT | Core fit |  | D | 0.05 | 0 |  | 0.497 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | migi jlpt | Migii JLPT | Core fit |  | D | 0.05 | 2 | 0.025 | 0.186 | ✓ | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Vietnam | ôn thi jlpt | Migii JLPT | Core fit |  | D | 0.05 | 0 |  | 0.186 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Korea | n2 | Todaii | Adjacent fit |  | D | 0.05 | 0 |  | 0.776 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |
| Korea | n3 | Todaii | Adjacent fit |  | D | 0.05 | 0 |  | 0.776 |  | high | Test thêm | Đúng hướng sản phẩm nhưng mẫu còn nhỏ (installs <10) — chưa đủ để tăng ngân sách lớn. |