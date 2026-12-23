# Google Ads UAC — 4 app tiếng Nhật (01/07/2025 → 21/08/2026)

*File gốc: `data/raw/eup-google-uac-2025-07-01_2026-08-21.csv` (UTF-16LE, tab-separated, export cấp Quảng cáo × Ngày).*

## Ghi chú convert

- 39.519 dòng dữ liệu (mỗi dòng = 1 quảng cáo × 1 ngày), 43 chiến dịch, 50 cột. Tiền tệ: VND (toàn bộ).
- Quy ước tên campaign: `THỊTRƯỜNG_APP_owner_ngày`. Mã app tiếng Nhật: **MJ** = Migii JLPT, **MA** = Mazii, **TJ** = Todaii Japanese, **HJ** = HeyJapan.
- Đã loại khỏi phạm vi: HA (Hanzii), TG (Todaii German), MH (Migii HSK), MTK (Migii TOPIK), HC (HeyChina), HK (HeyKorea), HW, AA — không phải app tiếng Nhật.
- Định dạng số gốc: lượt hiển thị dùng `.` ngăn nghìn; lượt chuyển đổi dùng `,` thập phân; chi phí là số nguyên VND. Đã giữ nguyên, không làm tròn.
- **Không có cột từ khoá.** Đây là bản chất của UAC: không đấu từ khoá thủ công. Tín hiệu định hướng nằm ở text asset (16 trường tiêu đề/mô tả + 6 trường CTA).
- Quy đổi tham chiếu trong file này: **$1 = 26.000 VND**.

## 1. Tổng hợp theo Thị trường × App

| Thị trường | App | Lượt hiển thị | Chi phí (VND) | Chi phí ($) | Lượt chuyển đổi | CPM (VND) | CTR | CPC (VND) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| HK | Todaii JP | 1,625,207 | 61,479,188 | 2,365 | 8,448 | 37,829 | 1.70% | 2,228 |
| ID | Mazii | 15,185,773 | 234,924,550 | 9,036 | 278,620 | 15,470 | 4.75% | 326 |
| ID | Migii JLPT | 3,231,006 | 34,176,448 | 1,314 | 55,022 | 10,578 | 4.65% | 227 |
| JP | Todaii JP | 6,483,680 | 211,419,876 | 8,132 | 46,926 | 32,608 | 1.68% | 1,943 |
| JP | Mazii | 1,982,683 | 166,746,381 | 6,413 | 18,412 | 84,101 | 2.16% | 3,895 |
| JP | Migii JLPT | 2,284,253 | 134,240,569 | 5,163 | 20,711 | 58,768 | 1.88% | 3,121 |
| KR | Todaii JP | 3,444,372 | 251,066,545 | 9,656 | 27,290 | 72,892 | 2.27% | 3,213 |
| KR | HeyJapan | 2,500,848 | 167,429,946 | 6,440 | 24,630 | 66,949 | 2.62% | 2,556 |
| KR | Migii JLPT | 141,643 | 5,676,374 | 218 | 2,331 | 40,075 | 6.55% | 612 |
| TH | Todaii JP | 1,249,242 | 23,423,153 | 901 | 10,126 | 18,750 | 2.79% | 672 |
| TW | Todaii JP | 2,365,046 | 151,310,132 | 5,820 | 18,611 | 63,978 | 2.17% | 2,945 |
| TW | Mazii | 2,264,397 | 114,728,549 | 4,413 | 13,746 | 50,666 | 2.06% | 2,455 |
| TW | HeyJapan | 1,930,012 | 89,441,956 | 3,440 | 14,160 | 46,343 | 2.23% | 2,083 |
| TW | Migii JLPT | 1,005,270 | 89,120,732 | 3,428 | 12,989 | 88,654 | 3.16% | 2,807 |
| US | HeyJapan | 1,740,337 | 181,196,339 | 6,969 | 29,969 | 104,116 | 3.11% | 3,344 |
| US | Mazii | 1,350,340 | 123,624,978 | 4,755 | 9,134 | 91,551 | 2.30% | 3,982 |
| US | Todaii JP | 1,101,912 | 76,439,325 | 2,940 | 6,980 | 69,370 | 2.12% | 3,275 |
| US | Migii JLPT | 683,335 | 72,656,588 | 2,794 | 5,191 | 106,326 | 2.55% | 4,164 |
| VN | Mazii | 1,881,170 | 51,891,935 | 1,996 | 47,589 | 27,585 | 4.95% | 558 |
| VN | Migii JLPT | 1,144,997 | 39,999,148 | 1,538 | 21,099 | 34,934 | 5.46% | 639 |
| **TỔNG** | **4 app** | **53,595,523** | **2,280,992,712** | **87,730** | **671,984** | **42,559** | **3.24%** | **1,314** |

## 2. Cảnh báo dữ liệu — cột "Lượt chuyển đổi" KHÔNG so sánh được giữa các app

Suy ngược số click theo 2 đường (từ CTR × Lượt hiển thị, và từ Lượt chuyển đổi ÷ Tỷ lệ chuyển đổi) cho kết quả lệch nhau rất lớn, và mức lệch khác nhau theo từng app:

| Thị trường/App | Click suy từ CTR | Click suy từ CVR | Tỷ lệ lệch |
|---|---:|---:|---:|
| TW/HeyJapan | 42,946 | 554,892 | **12.92x** |
| KR/HeyJapan | 65,499 | 579,632 | **8.85x** |
| US/HeyJapan | 54,193 | 397,919 | **7.34x** |
| TW/Mazii | 46,727 | 248,735 | **5.32x** |
| TW/Todaii JP | 51,387 | 236,062 | **4.59x** |
| KR/Todaii JP | 78,136 | 326,649 | **4.18x** |
| ID/Migii JLPT | 150,293 | 607,352 | **4.04x** |
| JP/Todaii JP | 108,817 | 424,411 | **3.90x** |
| JP/Migii JLPT | 43,010 | 142,438 | **3.31x** |
| ID/Mazii | 720,985 | 1,686,166 | **2.34x** |
| US/Todaii JP | 23,343 | 50,803 | **2.18x** |
| TW/Migii JLPT | 31,744 | 63,882 | **2.01x** |
| VN/Mazii | 93,057 | 155,920 | **1.68x** |
| US/Migii JLPT | 17,450 | 25,563 | **1.46x** |
| HK/Todaii JP | 27,594 | 39,055 | **1.42x** |
| JP/Mazii | 42,815 | 58,038 | **1.36x** |
| TH/Todaii JP | 34,870 | 40,897 | **1.17x** |
| US/Mazii | 31,047 | 35,151 | **1.13x** |
| KR/Migii JLPT | 9,280 | 9,827 | **1.06x** |
| VN/Migii JLPT | 62,564 | 65,494 | **1.05x** |

Mức lệch dao động từ 1,05x (VN/Migii JLPT) đến 12,92x (TW/HeyJapan) → cột "Lượt chuyển đổi" của mỗi app đang đếm tập hành động chuyển đổi khác nhau (install + các in-app event khác nhau tuỳ cấu hình). 

**Hệ quả bắt buộc:** CPI/CPA trong file này **chỉ so sánh được trong nội bộ một app** (theo thời gian, theo theme). **Không được dùng để xếp hạng app này rẻ hơn app kia.** Mọi so sánh chéo app trong báo cáo phân tích dùng CPM / CTR / CPC — ba chỉ số chỉ phụ thuộc hiển thị-click-chi phí, không phụ thuộc cấu hình conversion.

## 3. Số asset text riêng biệt theo Thị trường × App

| Thị trường | App | Số asset text riêng biệt |
|---|---|---:|
| HK | Todaii JP | 40 |
| ID | Mazii | 40 |
| ID | Migii JLPT | 20 |
| JP | Mazii | 70 |
| JP | Migii JLPT | 27 |
| JP | Todaii JP | 79 |
| KR | HeyJapan | 71 |
| KR | Migii JLPT | 20 |
| KR | Todaii JP | 60 |
| TH | Todaii JP | 30 |
| TW | HeyJapan | 80 |
| TW | Mazii | 64 |
| TW | Migii JLPT | 40 |
| TW | Todaii JP | 58 |
| US | HeyJapan | 40 |
| US | Mazii | 30 |
| US | Migii JLPT | 30 |
| US | Todaii JP | 49 |
| VN | Mazii | 79 |
| VN | Migii JLPT | 40 |
| **TỔNG** | | **947** |

## 4. Danh sách chiến dịch

| Chiến dịch | App | Thị trường | Số dòng |
|---|---|---|---:|
| HK_TJ_ngant_FO | Todaii JP | HK | 1606 |
| ID_MA_Trungdt_install_25/3 | Mazii | ID | 1355 |
| ID_MJ_ngocnq_3/4/2026 | Migii JLPT | ID | 282 |
| JP_MA_And_Trungdt 3/4 | Mazii | JP | 637 |
| JP_MJ_ngoclm_en_20/8 | Migii JLPT | JP | 1038 |
| JP_TJ_ngant_FO | Todaii JP | JP | 2532 |
| KR_HJ_IOS_huongttm_11/8 | HeyJapan | KR | 55 |
| KR_HJ_Khoá học_huongttm_18/6 | HeyJapan | KR | 189 |
| KR_HJ_Tính năng_huongttm_18/6 | HeyJapan | KR | 254 |
| KR_MJ_chintq_1705 | Migii JLPT | KR | 66 |
| KR_TJ_ngant_FO | Todaii JP | KR | 2027 |
| TH_TJ_ngant_FO | Todaii JP | TH | 396 |
| TW_HJ_Khoá học_huongttm_10/6 | HeyJapan | TW | 292 |
| TW_HJ_Tính năng_huongttm_20/5 | HeyJapan | TW | 376 |
| TW_MA_Trungdt_T4 ( Từ điển & dịch ) | Mazii | TW | 1114 |
| TW_MJ_ngoclm_9/8 | Migii JLPT | TW | 1481 |
| TW_TJ_ngant_FO | Todaii JP | TW | 2012 |
| US_HJ_huongttm_23/12 | HeyJapan | US | 968 |
| US_MA_Trungdt_Install_1/4 | Mazii | US | 642 |
| US_MJ_ngoclm_12/8_vocab | Migii JLPT | US | 913 |
| US_TJ_minhdn_FO | Todaii JP | US | 1309 |
| VN_MA_Trungdt_T4 | Mazii | VN | 1483 |
| VN_MA_iOS_LuongTD_Install | Mazii | VN | 110 |
| VN_MJ_ngoclm_9/12 | Migii JLPT | VN | 984 |

---

Liên quan: [[2026-08-22-uac-cannibalization-japan-4-apps]], [[2026-08-20-ua-campaign-review-japan-4-apps]]
