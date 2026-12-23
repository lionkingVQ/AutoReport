# Thị trường và thị phần Migii JLPT · TOPIK · HSK — 9T/2026

**Ngày lập:** 08/10/2026
**Kỳ so sánh:** 9T/2025 (T1–T9/2025) và 9T/2026 (T1–T9/2026)
**Phạm vi:** 3 app Migii JLPT, Migii TOPIK, Migii HSK. App eUp khác (HeyJapan, HeyKorea, HeyChina, Mazii, Todaii, Hanzii, Jaemy) chỉ nhắc khi ảnh hưởng tới thị phần.

| Nguồn | Nội dung | Dùng cho |
|---|---|---|
| Power BI BusMetrics, qua [[2026-Q3-9M-MIGII-tong-ket-kinh-doanh]] | Doanh thu, đơn, User, New User theo dự án và thị trường | Phần 1, 2, 3a, C2 |
| Sensor Tower, 3 file export category Learn Japanese / Learn Korean / Learn Chinese (theo tháng × nước × platform, 01/2025–09/2026) | Download, doanh thu store (IAP) của Migii và toàn bộ app trong category | Phần 1, 2, 3b |
| [[2026-10-06-jlpt-toan-cau-2016-2025-top10-chan-dung-thi-sinh]], [[2026-10-07-migii-jlpt-thi-phan-9T-2026]] | Thí sinh JLPT 2025 theo địa bàn; thị phần JLPT theo nhóm app tuyển chọn | Phần 3a |
| Nguồn chính thức TOPIK / HSK / người học (tra cứu 08/10/2026, link ở Phụ lục C) | Số thí sinh TOPIK, HSK; số người học tiếng Nhật, Hàn, Trung | Phần 3a |
| [[2026-10-google-trends-jlpt-topik-hsk-ielts-9-countries-converted]], [[2026-10-naver-datalab-kr-5exams-converted]] | Chỉ số tìm kiếm kỳ thi theo nước | Phần 2 |

Số liệu Sensor Tower tính bằng `scripts/data_review_2026_market_share_by_product.py` (chạy lại được). Quy đổi 26.000 VND/USD như báo cáo thị phần JLPT.

---

## Tóm tắt

| | Migii JLPT | Migii TOPIK | Migii HSK |
|---|---|---|---|
| Doanh thu 9T/2026 (tỷ trọng dòng) | 12.701M (68%) | 3.919M (21%) | 2.064M (11%) |
| Tăng trưởng doanh thu | **+17,5%** | **+10,5%** | **−0,4%** |
| Category Sensor Tower: download / doanh thu store | −2,9% / −6,5% | −23,8% / −10,7% | **+9,1% / +21,3%** |
| Thị phần download trong phân khúc luyện thi | 41,6% → 44,2% (#1) | 16,4% → 27,6% (#1) | 15,8% → 21,4% (#2) |
| Thị phần doanh thu phân khúc: store (C1) → gồm chuyển khoản (C2) | 28,3% → 40,3% (#2) | 41,5% → 77,4% (#1) | **2,6% → 13,3%** (#4) |
| Đơn ÷ thí sinh (năm, ước tính) | 1,36% | ~1,19% | ~0,57% |
| New User ÷ thí sinh | 48,8% | ~42,6% | ~40,7% |

1. **Hai sản phẩm tăng trong thị trường không tăng, sản phẩm còn lại đứng yên trong thị trường tăng nhanh nhất.**
   - JLPT và TOPIK tăng doanh thu dù category app học tiếng Nhật, tiếng Hàn đi ngang hoặc co lại. Hai app đang lấy thêm thị phần.
   - HSK đi ngang trong khi category học tiếng Trung tăng 21% doanh thu và Google Trends HSK tăng ở mọi nước có số liệu. Mức tăng chảy vào SuperChinese và HelloChinese (app học tổng quát), không vào phân khúc luyện thi.
2. **Thị phần download cao, thị phần doanh thu thấp hơn nhiều ở HSK và ở các thị trường bản địa mạnh.** Migii dẫn download phân khúc luyện thi ở VN (cả 3 sản phẩm), ID, JP, PH, TW. Doanh thu store (C1) chỉ dẫn ở JP, HK, PH (JLPT) và KR, TW, HK (TOPIK). Ở VN, Migii bán chủ yếu qua chuyển khoản nên C1 đánh giá thấp; tính cả chuyển khoản (C2) Migii chiếm 68–89% doanh thu phân khúc VN.
3. **Tăng trưởng đến từ thị trường ngoài VN, VN co lại ở cả category.** Download category tại VN giảm ở cả 3 ngôn ngữ (Nhật −32%, Hàn −20%, Trung −4%). Migii giảm ít hơn category nên thị phần VN tăng, nhưng doanh thu VN của JLPT và TOPIK vẫn giảm.
4. **Migii chạm tới tệp thi rộng nhưng ít người trả tiền:** New User mỗi app bằng 40–49% số thí sinh của kỳ thi, nhưng số đơn chỉ bằng 0,6–1,4% số thí sinh, thấp hơn mức SOM ~4% của chiến lược. HSK thấp nhất (0,57%) dù thí sinh HSK nhiều hơn TOPIK và tăng nhanh nhất.
5. **Hai điểm yếu rõ nhất:** JLPT tại KR (thị phần doanh thu phân khúc 17,5% → 4,7%, app bản địa 이로이로 mới ra chiếm 63%) và HSK ngoài VN (thị phần doanh thu phân khúc tại JP, KR, ID, TH đều dưới 8%; SuperTest chiếm 53–94%).

---

## 1. Tỷ trọng và tăng trưởng của các app Migii theo thị trường

### 1.1 Tỷ trọng dòng Migii

| Dự án | Doanh thu 9T/25 → 9T/26 (M VND) | YoY | Tỷ trọng 25 → 26 | Đóng góp vào mức tăng dòng |
|---|---|---|---|---|
| Migii JLPT | 10.807 → 12.701 | +17,5% | 65,8% → 68,0% | 84% |
| Migii TOPIK | 3.548 → 3.919 | +10,5% | 21,6% → 21,0% | 16% |
| Migii HSK | 2.073 → 2.064 | −0,4% | 12,6% → 11,0% | 0% |
| **Dòng Migii** | **16.429 → 18.685** | **+13,7%** | | |

Nguồn: Power BI, [[2026-Q3-9M-MIGII-tong-ket-kinh-doanh]] §2.1.

### 1.2 Migii JLPT

| Thị trường | Doanh thu nội bộ 9T/25 → 9T/26 (M) | YoY | Tỷ trọng DT 25 → 26 | Đóng góp mức tăng | Download ST 9T/26 | YoY DL | Tỷ trọng DL 26 |
|---|---|---|---|---|---|---|---|
| 🇯🇵 JP | 2.511,5 → 3.409,8 | +35,8% | 23,2% → **26,8%** | +47% | 113.865 | +24,7% | 18,1% |
| 🇹🇼 TW | 1.238,7 → 1.993,5 | **+60,9%** | 11,5% → 15,7% | +40% | 44.278 | +37,3% | 7,0% |
| 🇮🇩 ID | 1.176,2 → 1.736,4 | +47,6% | 10,9% → 13,7% | +30% | 294.372 | +16,5% | **46,8%** |
| 🇻🇳 VN | 1.236,1 → 1.022,4 | −17,3% | 11,4% → 8,0% | −11% | 53.629 | −18,2% | 8,5% |
| 🇺🇸 US | 1.086,3 → 892,0 | −17,9% | 10,1% → 7,0% | −10% | 648* | — | 0,1% |
| 🇭🇰 HK | 583,9 → 631,1 | +8,1% | 5,4% → 5,0% | +2% | 7.141 | −26,1% | 1,1% |
| 🇹🇭 TH | 166,5 → 342,9 | +105,9% | 1,5% → 2,7% | +9% | 21.844 | +104,5% | 3,5% |
| 🇰🇷 KR | 370,8 → 338,9 | −8,6% | 3,4% → 2,7% | −2% | 21.891 | −25,2% | 3,5% |
| 🇲🇲 MM | — | — | — | — | 34.590 | +23,6% | 5,5% |
| UK, FR, DE | 686 → 561 | −18,2% | 6,3% → 4,4% | −7% | — | — | — |
| Khác | 1.751 → 1.773 | +1,3% | 16,2% → 14,0% | +1% | | | |

\* Sensor Tower ghi nhận download Migii tại US rất thấp so với New User nội bộ (đã nêu ở báo cáo thị phần JLPT), không dùng.

- **Doanh thu tập trung JP + TW + ID (56%, từ 46%)**, ba thị trường này tạo 117% mức tăng; VN, US, châu Âu kéo lùi.
- **Download và doanh thu lệch nhau:** ID chiếm 47% download nhưng 14% doanh thu; TW chiếm 7% download nhưng 16% doanh thu. MM có 5,5% download nhưng gần như không có doanh thu.

### 1.3 Migii TOPIK

| Thị trường | Doanh thu nội bộ 9T/25 → 9T/26 (M) | YoY | Tỷ trọng DT 25 → 26 | Đóng góp mức tăng | Download ST 9T/26 | YoY DL | Tỷ trọng DL 26 |
|---|---|---|---|---|---|---|---|
| 🇻🇳 VN | 2.780,0 → 2.543,7 | −8,5% | 78,3% → **64,9%** | −64% | 85.613 | −32,4% | 68,4% |
| 🇰🇷 KR | 375,5 → 736,0 | **+96,0%** | 10,6% → 18,8% | +97% | 10.077 | +3,0% | 8,1% |
| 🇹🇼 TW | 27,5 → 192,2 | ×7 | 0,8% → 4,9% | +44% | 12.729 | ×34 | 10,2% |
| 🇭🇰 HK | 14,0 → 51,0 | ×3,6 | 0,4% → 1,3% | +10% | 1.920 | ×17 | 1,5% |
| 🇹🇭 TH | 10,4 → 41,2 | ×4 | 0,3% → 1,1% | +8% | 6.898 | ×37 | 5,5% |
| ID + JP + US | 167,1 → 150,9 | −9,7% | 4,7% → 3,9% | −4% | — | | — |
| Khác | 173,7 → 204,3 | +17,6% | 4,9% → 5,2% | +8% | | | |

- **Phụ thuộc VN giảm từ 78% xuống 65% doanh thu**, nhưng là do VN giảm và KR, TW tăng, chưa phải do đa dạng hoá bền vững: TW, HK tăng nhờ viral Threads từ T6 và đang giảm dần từ T7 (theo báo cáo kinh doanh).
- KR tăng doanh thu gấp đôi trong khi download chỉ +3%: tăng nhờ chuyển đổi (CR KR 1,61% → 3,59%), không nhờ thêm người dùng.

### 1.4 Migii HSK

| Thị trường | Doanh thu nội bộ 9T/25 → 9T/26 (M) | YoY | Tỷ trọng DT 25 → 26 | Download ST 9T/26 | YoY DL | Tỷ trọng DL 26 |
|---|---|---|---|---|---|---|
| 🇻🇳 VN | 1.790,5 → 1.807,9 | +1,0% | 86,4% → **87,6%** | 194.191 | +9,4% | **94,5%** |
| 🇯🇵 JP | 61,1 → 62,7 | +2,6% | 2,9% → 3,0% | ~0 | | 0,0% |
| 🇰🇷 KR | 17,9 → 24,3 | +35,8% | 0,9% → 1,2% | ~0 | | 0,0% |
| 🇺🇸 US | 31,2 → 20,9 | −33,0% | 1,5% → 1,0% | ~0 | | 0,0% |
| 🇮🇩 ID | 18,0 → 20,0 | +11,1% | 0,9% → 1,0% | 6.357 | (55 → 6.357) | 3,1% |
| 🇹🇭 TH | 16,6 → 18,9 | +13,9% | 0,8% → 0,9% | 3.418 | +97,3% | 1,7% |
| Khác | 138,0 → 109,6 | −20,6% | 6,7% → 5,3% | | | |

- **HSK là sản phẩm một thị trường:** VN chiếm 88% doanh thu và 95% download. Các pilot ID, TH mới tạo thêm ~10K download, chưa tạo doanh thu đáng kể.
- Download VN tăng 9,4% nhưng doanh thu VN chỉ +1%: người dùng mới không chuyển thành người mua (ARPPU −5,8%, CR chỉ +0,15pp).

### 1.5 Đối chiếu Sensor Tower với số nội bộ

| App | Download ST ÷ New User nội bộ (9T/26) | Doanh thu store ST ÷ doanh thu nội bộ (9T/26) | Ghi chú |
|---|---|---|---|
| Migii JLPT | 629K ÷ 672K = **94%** | $285K ÷ $489K = 58% (≈ 90% doanh thu IAP) | Đo download tốt; doanh thu store chỉ là phần IAP |
| Migii TOPIK | 125K ÷ 181K = 69% | $31K ÷ $151K = **21%** | VN và KR bán nhiều qua chuyển khoản/web: ST/nội bộ chỉ 7% (VN), 25% (KR); TW, HK ~100% |
| Migii HSK | 205K ÷ 229K = 90% | $14K ÷ $79K = **18%** | VN chủ yếu chuyển khoản: ST/nội bộ 10% |

→ Với TOPIK và HSK, **thị phần doanh thu tính thuần bằng Sensor Tower (C1) đánh giá thấp Migii rất nhiều ở VN**; phải đọc cùng C2 (mục 3.2). Ngoài ra Sensor Tower ước tính doanh thu Migii JLPT 9T/2025 cao hơn IAP nội bộ (~113%), nên YoY doanh thu Migii theo Sensor Tower (−10%) không phản ánh đúng; tăng trưởng của Migii dùng số nội bộ, Sensor Tower chỉ dùng để so với đối thủ.

---

## 2. Tăng trưởng theo thị trường so với bối cảnh category

**Cách đọc:** Category = toàn bộ app trong file Sensor Tower của ngôn ngữ đó (đã loại app bàn phím, kết bạn, học tiếng Anh nằm lẫn). Phân khúc luyện thi = app có tên chứa từ khoá kỳ thi (JLPT/N1–N5, TOPIK/EPS, HSK…). Google Trends: trung bình chỉ số tháng 9T/2026 so với 9T/2025, thang chung giữa các nước của từng kỳ thi (đo mức quan tâm tương đối, không phải số người).

### 2.1 Toàn cầu

| Chỉ số 9T/26 vs 9T/25 | Learn Japanese | Learn Korean | Learn Chinese |
|---|---|---|---|
| Category: download | 9,58M (−2,9%) | 5,96M (**−23,8%**) | 8,64M (+9,1%) |
| Category: doanh thu store | $6,57M (−6,5%) | $3,44M (−10,7%) | $7,40M (**+21,3%**) |
| Phân khúc luyện thi: download | 1,42M (+2,7%) | 0,45M (**−47,6%**) | 0,96M (−19,4%) |
| Phân khúc luyện thi: doanh thu store | $1,01M (−7,3%) | $0,08M (−12,2%) | $0,53M (+4,9%) |
| Migii: download (ST) | +9,0% | −12,0% | +9,0% |
| Migii: doanh thu nội bộ | **+17,5%** | **+10,5%** | **−0,4%** |
| Vị trí tương đối | Tăng nhanh hơn thị trường | Tăng ngược chiều thị trường | **Chậm hơn thị trường** |

- **Learn Korean co lại mạnh** (download −24%), phân khúc TOPIK còn giảm mạnh hơn (−48%, chủ yếu FunPik 277K → 40K và nhiều app nhỏ). Migii TOPIK giảm download ít hơn nên thị phần download tăng, và vẫn tăng doanh thu nhờ CR.
- **Learn Chinese là category duy nhất tăng**, doanh thu +21%. Mức tăng tập trung ở SuperChinese (doanh thu VN +$254K, ID +$73K, TH +$60K) — app học tổng quát cùng publisher với SuperTest. Phân khúc luyện thi HSK giảm download 19%.
- **Learn Japanese đi ngang**; phân khúc luyện thi JLPT tăng nhẹ download, giảm doanh thu do CN (−29%) và US.

### 2.2 Migii JLPT theo thị trường

| Thị trường | Category DL | Phân khúc DL | Phân khúc DT store | Migii DL | Migii DT nội bộ | Google Trends JLPT | Đánh giá |
|---|---|---|---|---|---|---|---|
| 🇯🇵 JP | +5,3% | +18,5% | +10,5% | +24,7% | +35,8% | +25% | **Thắng thị trường đang tăng** |
| 🇹🇼 TW | −11,5% | +14,7% | +11,9% | +37,3% | +60,9% | +26% | **Thắng mạnh**; category co, nhu cầu thi tăng |
| 🇮🇩 ID | −3,2% | +5,6% | −24,2% | +16,5% | +47,6% | +33% | Thắng; nhu cầu tìm kiếm tăng mạnh nhất |
| 🇹🇭 TH | −19,2% | −10,9% | −16,3% | +104,5% | +105,9% | −4% | Tăng nhờ mua UA, ngược thị trường |
| 🇲🇲 MM | −23,7% | −3,2% | — | +23,6% | (chưa ra tiền) | −6% | Lấy user, chưa có doanh thu |
| 🇭🇰 HK | −30,9% | −16,1% | −17,0% | −26,1% | +8,1% | — | Thị trường co; Migii giữ doanh thu |
| 🇻🇳 VN | **−31,7%** | −22,9% | −17,2% | −18,2% | −17,3% | −3% | **Thị trường co lại**, Migii giảm ít hơn thị trường |
| 🇰🇷 KR | −4,1% | **+46,5%** | **+162%** | −25,2% | −8,6% | +15% (Naver −10%) | **Thua**: phân khúc tăng mạnh, Migii giảm |

- JP, TW, ID là nơi cả ba lớp đều tăng (nhu cầu thi, phân khúc luyện thi, Migii), và Migii tăng nhanh nhất trong ba lớp → đang giành thị phần.
- VN: nhu cầu tìm kiếm JLPT đi ngang, category học tiếng Nhật giảm 32% (Mazii, HeyJapan, Migii đều giảm). Đây là thị trường thu hẹp, không phải Migii thua đối thủ.
- KR: phân khúc luyện thi tăng gấp 2,6 lần doanh thu nhờ app bản địa mới 이로이로 일본어 공부 JLPT 단어장 (0 → $116K) và 일단공부 (+55%). Migii đi ngược chiều.

### 2.3 Migii TOPIK theo thị trường

| Thị trường | Category DL | Phân khúc DL | Phân khúc DT store | Migii DL | Migii DT nội bộ | Google Trends TOPIK | Đánh giá |
|---|---|---|---|---|---|---|---|
| 🇻🇳 VN | −20,2% | **−39,8%** | −21,8% | −32,4% | −8,5% | −0,3% | Nhu cầu thi giữ nguyên, kênh app co lại; Migii giảm ít hơn phân khúc |
| 🇰🇷 KR | −11,7% | +10,5% | −34,3% | +3,0% | **+96,0%** | +14% (Naver −15%) | **Thắng**: tăng doanh thu khi phân khúc giảm |
| 🇹🇼 TW | −10,1% | +115,9% | +131,9% | ×34 | ×7 | +12% | Migii tạo ra phần lớn mức tăng của phân khúc (viral) |
| 🇹🇭 TH | −11,6% | +39,1% | +50,9% | ×37 | ×4 | +28% | Phân khúc tăng nhờ EPS-TOPIK (86% doanh thu) |
| 🇭🇰 HK | −5,2% | +98,8% | +69,1% | ×17 | ×3,6 | — | Theo đà TW |
| 🇮🇩 ID | −41,9% | −75,4% | −23,2% | −39,5% | (nhỏ) | −9% | Thị trường co mạnh |
| 🇲🇲 MM, 🇳🇵 NP | — | — | — | ~0 | — | +25%, +20% | Nhu cầu thi tăng (EPS), Migii chưa có mặt |

- VN: Google Trends TOPIK không giảm nhưng download cả phân khúc TOPIK giảm 40%. Người học vẫn thi, nhưng ít cài app luyện thi mới hơn; với Migii còn thêm yếu tố mất ranking keyword "topik" và tài khoản ASA bị khoá (báo cáo kinh doanh).
- Naver (người Hàn) giảm 15% không phản ánh tệp người nước ngoài tại Hàn — tệp chính của TOPIK KR.
- MM và NP có nhu cầu tìm kiếm TOPIK cao và đang tăng (chủ yếu EPS-TOPIK cho lao động), Migii chưa khai thác.

### 2.4 Migii HSK theo thị trường

| Thị trường | Category DL | Category DT store | Phân khúc DL | Phân khúc DT store | Migii DL | Migii DT nội bộ | Google Trends HSK | Đánh giá |
|---|---|---|---|---|---|---|---|---|
| 🇻🇳 VN | −4,3% | **+38,2%** | −15,3% | −7,0% | +9,4% | +1,0% | **+27%** | Lấy thêm download nhưng không theo kịp doanh thu thị trường |
| 🇮🇩 ID | +5,6% | **+52,7%** | −36,8% | −16,2% | 55 → 6.357 | +11% | +38% | Thị trường tăng nhanh, Migii mới thử nghiệm |
| 🇹🇭 TH | +25,4% | **+51,7%** | −40,0% | −21,6% | +97,3% | +14% | +22% | Thị trường tăng nhanh, Migii nhỏ |
| 🇰🇷 KR | −1,4% | +21,8% | +12,5% | −17,1% | ~0 | +36% | +49% | Nhu cầu thi tăng mạnh nhất; Migii không có mặt |
| 🇯🇵 JP | −11,8% | −7,5% | −1,8% | −32,1% | ~0 | +3% | +13% | SuperTest chiếm 94% doanh thu phân khúc |
| 🇲🇲 MM | +19,7% | −43,8% | −33,1% | −44,4% | ~0 | — | +29% | Nhu cầu cao (chỉ số 64, sau VN) |

- **Nhu cầu HSK đang tăng ở mọi nước có số liệu** (Google Trends +13% đến +49% so với cùng kỳ ở 8 nước, Nepal từ nền 0; VN đạt đỉnh 5 năm vào 09/2026, trùng giai đoạn chuyển sang HSK 3.0). Doanh thu category tăng 38–53% ở VN, ID, TH.
- **Nhưng tiền đi vào app học tổng quát**, không vào app luyện thi: phân khúc HSK giảm download ở VN, ID, TH (−15% đến −40%). SuperChinese (+$254K tại VN) và HelloChinese hưởng lợi; Speak Chinese (đã tái định vị AI + HSK) tăng ở VN, ID, TH.
- Migii HSK là app luyện thi duy nhất tăng download ở VN (+9,4%), nhưng doanh thu đi ngang: vấn đề là kiếm tiền, không phải thu hút.

### 2.5 Ma trận vị thế tăng trưởng

| | Thị trường (category/nhu cầu) tăng | Thị trường đi ngang/co lại |
|---|---|---|
| **Migii tăng nhanh hơn thị trường** | JLPT: JP, TW, ID · TOPIK: TW, TH, HK | JLPT: TH, MM · TOPIK: KR |
| **Migii giảm ít hơn thị trường** | — | JLPT: VN, HK · TOPIK: VN, ID |
| **Migii chậm hơn / ngược thị trường** | **HSK: VN, ID, TH, KR** · **JLPT: KR** | JLPT: US, châu Âu (giảm đầu tư) |

Ô đỏ của ma trận là **HSK (cả 4 thị trường nhu cầu tăng) và JLPT KR**: thị trường lớn lên nhưng Migii không lớn theo.

---

## 3. Thị phần

### 3.1 Thị phần trên tổng thí sinh và tổng người học

**Cách tính:**
- **Tử số (Migii, năm 2026 ước tính):** JLPT lấy số ước tính cả năm 2026 của [[2026-10-07-migii-jlpt-thi-phan-9T-2026]] (T10–T12 = T5–T7 theo từng nước). TOPIK, HSK chưa có ước tính theo mùa vụ nên lấy số 9T × 12/9. "Người mua" = **số đơn**, gồm cả gia hạn và mua thêm nên cao hơn số người mua thật. "Tổng user" = **New User** (Total User trên Power BI cộng theo tháng nên bị trùng lặp, không dùng).
- **Mẫu số:** số thí sinh năm 2025 (năm gần nhất có số cả năm), số người học mới nhất có nguồn chính thức. JLPT, TOPIK là số **lượt đăng ký**; HSK là số **thí sinh HSK trả phí** (không gồm HSKK, YCT, BCT).

| | Migii JLPT | Migii TOPIK | Migii HSK |
|---|---|---|---|
| **Tử số** | | | |
| New User 9T/2026 | 671.795 | ~181.000 | ~229.000 |
| New User 2026e | 946.264 | ~241.000 | ~305.000 |
| Số đơn 9T/2026 | 18.415 | 5.078 | 3.192 |
| Số đơn 2026e | 26.341 | ~6.770 | ~4.260 |
| **Mẫu số: thí sinh** | 1.940.852 lượt đăng ký 2025 (1.645.713 lượt dự thi) | 566.665 lượt đăng ký 2025 (2026 đến T9: 564.606, +10,2%) | ~750.000 thí sinh HSK trả phí 2025 (dự báo của 语合中心; 2024: 719.000) |
| **Mẫu số: người học** | 4.000.750 người học tiếng Nhật ở nước ngoài (JF 2024, không gồm người học tại Nhật) | Không có số chính thức toàn cầu. Tham chiếu: 236.089 học sinh phổ thông ở nước ngoài (2025), 216.226 học viên King Sejong (2023) | >30 triệu người nước ngoài đang học tiếng Trung (Bộ GD Trung Quốc, 12/2023) |
| **Thị phần trên thí sinh** | | | |
| Đơn ÷ thí sinh | **1,36%** | **~1,19%** | **~0,57%** |
| New User ÷ thí sinh | 48,8% | ~42,6% | ~40,7% |
| **Thị phần trên người học** | | | |
| Đơn ÷ người học | 0,66% | — | ~0,014% |
| New User ÷ người học | 23,7% | — | ~1,0% |

**Cách đọc:**
- **Người mua Migii chỉ chiếm khoảng 0,6–1,4% số thí sinh**, thấp hơn nhiều mức SOM ~4% (người trả phí ÷ thí sinh) mà `STRATEGY_4M` §3.2 đặt cho 2028. Tử số đã là cận trên (đơn ≥ người mua).
- **New User bằng 40–49% số thí sinh** ở cả 3 sản phẩm: Migii chạm tới một phần rất lớn tệp thi (dù New User gồm cả người chưa thi, người học không thi, và người dùng ngoài nước có kỳ thi). **Khoảng cách nằm ở chuyển đổi thành người mua**, không ở độ phủ — khớp với kết luận ở phần 3.2 (thị phần download cao hơn thị phần doanh thu).
- **HSK có thị phần trên thí sinh thấp nhất (0,57%)**, bằng ~40% mức JLPT, trong khi quy mô thí sinh HSK (~750K) lớn hơn TOPIK và đang tăng nhanh nhất (H1/2025 +19,6%). Trên người học, Migii HSK chỉ chạm ~1% trong >30 triệu người học tiếng Trung.
- **TOPIK:** thí sinh tăng nhanh (2023: 421.812 → 2025: 566.665, +16%/năm; 2026 đến T9 +10,2%), nhưng số đơn Migii TOPIK chỉ +17% trong 9T. Thị trường thí sinh tăng trong khi category app học tiếng Hàn co lại (mục 2.1): người thi TOPIK tăng nhưng ít dùng app luyện thi trả phí hơn, hoặc dùng kênh khác.

**Theo thị trường** (chỉ những nơi có mẫu số theo nước):

| Sản phẩm · thị trường | Thí sinh (năm) | Đơn Migii (năm) | Đơn ÷ thí sinh | Ghi chú |
|---|---|---|---|---|
| JLPT · 🇹🇼 TW | 73.314 (2025) | 4.167 (2026e) | **5,68%** | Thị trường duy nhất vượt SOM 4% |
| JLPT · 🇮🇩 ID | 63.646 | 5.724 | 8,99%* | \*Thổi phồng do tệp JFT-Basic |
| JLPT · 🇻🇳 VN | 70.345 | 1.884 | 2,68% | Giảm từ 3,88% (2025) |
| JLPT · 🇹🇭 TH | 36.512 | 740 | 2,03% | |
| JLPT · 🇯🇵 JP | 798.895 | 5.755 | 0,72% | Tệp thí sinh lớn nhất, thâm nhập thấp |
| JLPT · 🇰🇷 KR | 169.401 | 750 | 0,44% | |
| JLPT · 🇨🇳 CN + HK | 357.047 | 1.504 | 0,42% | |
| JLPT · 🇲🇲 MM | 178.518 | 291 | 0,16% | |
| TOPIK · 🇻🇳 VN | ~35.400 (có lẽ 2024, chưa kiểm chứng) | ~4.400 (ước tính = doanh thu VN ÷ ARPPU dự án) | ~12% | Chỉ tham khảo: mẫu số chưa kiểm chứng; tệp Migii TOPIK VN gồm cả người luyện EPS-TOPIK |
| TOPIK · 🇰🇷 KR | ~179.000 thí sinh trong nước (2023, tự tính = tổng − nước ngoài) | ~1.270 (ước tính) | ~0,7% | Chỉ tham khảo |
| HSK · các nước | Không có số chính thức theo nước | | | — |

Nguồn số JLPT theo nước: [[2026-10-07-migii-jlpt-thi-phan-9T-2026]] §3.2. Số TOPIK theo nước chính thức có trong bộ dữ liệu "TOPIK 지원자 현황" (data.go.kr, cập nhật 28/11/2025), chưa tải về — nên bổ sung để tính chính xác TOPIK VN, JP, TW, TH.

### 3.2 Thị phần download và doanh thu trên Sensor Tower

**Thước đo** (cùng phương pháp với [[2026-10-07-migii-jlpt-thi-phan-9T-2026]] §2):

| Thước đo | Công thức | Ghi chú |
|---|---|---|
| **B. Download** | Download Migii ÷ download (category hoặc phân khúc luyện thi) | Độ tin cậy cao (ST = 69–94% New User nội bộ) |
| **C1. Doanh thu store** | Doanh thu store Migii ÷ doanh thu store category/phân khúc | Cận dưới: Sensor Tower chỉ đo IAP |
| **C2. Doanh thu trả phí** | Doanh thu nội bộ Migii (IAP + chuyển khoản + web) ÷ (đó + doanh thu store đối thủ trong phân khúc) | Cận trên: không đo được chuyển khoản của đối thủ. Thị phần thật nằm giữa C1 và C2 |

#### Toàn cầu, 9T/2025 → 9T/2026

| | Migii JLPT | Migii TOPIK | Migii HSK |
|---|---|---|---|
| **B. Download / category** | 5,9% → 6,6% (#4) | 1,8% → 2,1% (#8) | 2,4% → 2,4% (#7) |
| **B. Download / phân khúc luyện thi** | 41,6% → **44,2%** (#1) | 16,4% → **27,6%** (#1) | 15,8% → **21,4%** (#2) |
| **C1. Doanh thu store / category** | 4,5% → 4,3% (#6) | 1,0% → 0,9% (#8) | 0,3% → 0,2% (#14) |
| **C1. Doanh thu store / phân khúc** | 29,2% → 28,3% (#2) | 43,6% → 41,5% (#1) | 4,0% → **2,6%** (#4) |
| **C2. Doanh thu trả phí / phân khúc** | 35,0% → **40,3%** | 73,9% → **77,4%** | 14,1% → **13,3%** |
| C2 nếu coi app eUp khác (Todaii, Jaemy) là "cùng nhà" | 52,9% | 78,0% | 13,3% |
| Đối thủ dẫn đầu phân khúc (doanh thu store) | Todaii N5–N1 (eUp) 28,7%, MOJiTest 18,6% | EPS-TOPIK 23,6%, Topik Test 17,4% | **SuperTest 44,7%**, Chinesimple HSK5 28,0%, Laoshi 23,9% |

- JLPT: số C1 phân khúc (28,3%) thấp hơn báo cáo thị phần JLPT (36,6%) vì phân khúc ở đây tính cả Todaii N5–N1 (app eUp) và 이로이로 (app mới ở KR). Nếu loại app eUp khác khỏi đối thủ, C2 Migii JLPT ≈ 53%.
- TOPIK: phân khúc luyện thi TOPIK rất nhỏ ($75K doanh thu store/9 tháng, 2% category). Migii dẫn đầu nhưng "miếng bánh" app luyện thi TOPIK nhỏ; phần lớn tiền học tiếng Hàn nằm ở LingoDeer, Teuida (app học tổng quát, 82% doanh thu category).
- HSK: **thị phần doanh thu thấp nhất dòng ở mọi thước đo**, và C1, C2 đều giảm. Khớp với STRATEGY_4M ("HSK niche share 3,6%, #5").

#### Theo thị trường — Migii JLPT

| Thị trường | B. DL / phân khúc 25 → 26 | C1. DT store / phân khúc 25 → 26 | C2 26 | Hạng phân khúc (DL · DT) | Đối thủ chính (DT store phân khúc 26) |
|---|---|---|---|---|---|
| 🇯🇵 JP | 44,8% → 47,1% | 43,0% → **48,7%** | 65,2% | #1 · #1 | Todaii 33,0%, MOJiTest 10,9% |
| 🇹🇼 TW | 27,9% → 33,4% | 31,6% → 41,2% | 49,2% | #2 · #2 | Todaii 42,7%, MOJiTest 12,2% |
| 🇮🇩 ID | 75,8% → **83,7%** | 42,7% → 43,8% | 86,2% | #1 · #2 | Todaii 47,6% |
| 🇻🇳 VN | 70,6% → 74,8% | 38,8% → 43,0% | 86,2% | #1 · #2 | Todaii 48,8% |
| 🇹🇭 TH | 19,5% → **44,7%** | 19,2% → 42,7% | 53,4% | #2 · #2 | Todaii 52,0% |
| 🇭🇰 HK | 29,4% → 25,9% | 41,1% → 46,1% | 53,9% | #2 · #1 | Todaii 39,9%, MOJiTest 10,8% |
| 🇵🇭 PH | 52,4% → 55,7% | 58,7% → 62,7% | — | #1 · #1 | Todaii 30,5% |
| 🇲🇲 MM | 35,9% → 45,8% | ~0 | — | #1 · — | (cả phân khúc gần như không có doanh thu store) |
| 🇰🇷 KR | 13,7% → **7,0%** | 17,5% → **4,7%** | 6,9% | #5 · #4 | 이로이로 62,9%, 일단공부 18,3% |
| 🇨🇳 CN | — | 7,0% → 2,7% | — | — · #3 | MOJiTest 71,0%, 烧饼日语 26,2% |

#### Theo thị trường — Migii TOPIK

| Thị trường | B. DL / phân khúc 25 → 26 | C1. DT store / phân khúc 25 → 26 | C2 26 | Hạng phân khúc (DL · DT) | Đối thủ chính (DT store phân khúc 26) |
|---|---|---|---|---|---|
| 🇻🇳 VN | 73,3% → **82,3%** | 32,6% → 38,4% | **89,4%** | #1 · #2 | Topik Test 51,3% ($9,99 trọn đời) |
| 🇰🇷 KR | 31,6% → 29,5% | 59,1% → 63,1% | 87,1% | #2 · #1 | FunPik 18,7%, TOPIK 한국어능력시험 9,5% |
| 🇹🇼 TW | 4,3% → **68,6%** | 72,7% → 95,2% | 95,1% | #1 · #1 | — |
| 🇭🇰 HK | 8,1% → 70,4% | 52,9% → 78,1% | 78,5% | #1 · #1 | FunPik 13,9% |
| 🇹🇭 TH | 1,1% → 29,6% | 2,9% → 6,7% | 7,9% | #2 · #2 | **EPS-TOPIK 86,1%** |
| 🇮🇩 ID | 3,3% → 8,2% | 23,7% → 12,8% | — | #3 · #4 | Topik Practice 30,6%, Topik Test 27,4% |
| 🇯🇵 JP | 0,0% → 2,9% | 87,4% → 68,6% | — | #4 · #1 | (phân khúc rất nhỏ, $1,6K) |

#### Theo thị trường — Migii HSK

| Thị trường | B. DL / phân khúc 25 → 26 | C1. DT store / phân khúc 25 → 26 | C2 26 | Hạng phân khúc (DL · DT) | Đối thủ chính (DT store phân khúc 26) |
|---|---|---|---|---|---|
| 🇻🇳 VN | 44,0% → **56,8%** | 21,3% → **18,1%** | 68,1% | #1 · #3 | **SuperTest 53,2%**, Laoshi 20,7% |
| 🇮🇩 ID | 0,0% → 3,2% | 1,8% → 2,2% | 3,6% | #4 · #5 | SuperTest 52,7%, Chinesimple 35,4% |
| 🇹🇭 TH | 1,2% → 4,1% | 1,5% → 2,5% | 2,3% | #5 · #4 | SuperTest 70,5% |
| 🇰🇷 KR | 0,1% → 0,1% | 6,8% → 6,8% | 5,4% | #3 · #2 | SuperTest 90,8% |
| 🇯🇵 JP | 0,8% → 0,1% | 8,1% → 4,6% | 8,1% | #2 · #2 | SuperTest 93,9% |
| 🇹🇼 TW | 0,0% → 0,8% | 8,9% → 7,4% | — | #5 · #3 | SuperTest 60,8% (TW thi TOCFL, không phải HSK) |

- **Ở VN, Migii HSK dẫn download phân khúc (57%) nhưng chỉ đứng #3 doanh thu store (18%).** Doanh thu/download: Migii HSK VN $0,04 store (≈ $0,36 tính cả chuyển khoản) so với SuperTest VN ≈ $0,48 store. Tính cả chuyển khoản, Migii vẫn chiếm ~68% doanh thu phân khúc VN, nên khoảng cách nằm ở mức chi trả trên mỗi người dùng, không phải số người dùng.
- Ngoài VN, Migii HSK gần như chưa có thị phần; SuperTest giữ 53–94% doanh thu phân khúc ở mọi nước còn lại.

---

## 4. Hàm ý theo sản phẩm

Đối chiếu với `STRATEGY_4M_2026-2028` §2.5 (BCG) và §7 (Gate).

| Sản phẩm | Định vị chiến lược | Dữ liệu thị trường 9T/2026 nói gì | Hàm ý |
|---|---|---|---|
| **JLPT** | Cash Cow — Protect, mở rộng niche | Category đi ngang; Migii #1 phân khúc, tăng thị phần ở JP, TW, ID, TH; mất KR; VN co lại | **Khớp.** Giữ đà JP/TW/ID; KR cần chiến lược sản phẩm/ASO riêng (app bản địa mới lấy 63% doanh thu phân khúc chỉ trong 1 năm); MM có user, chưa có tiền |
| **TOPIK** | Star — Scale aggressively | Category Learn Korean −24% download; phân khúc TOPIK nhỏ và co; Migii #1, thị phần tăng | **Lệch một phần.** Migii đúng là dẫn đầu thị phần cao, nhưng thị trường không tăng cao như giả định "Star". Dư địa nằm ở mở thị trường mới (TW, HK, TH đã chứng minh; MM, NP có nhu cầu EPS cao) và ở chuyển đổi, không ở đà tăng tự nhiên của thị trường |
| **HSK** | Question Mark — Depth Pilot, Gate 1 (Q4/2026), Gate 1a cần niche share ≥ 20% | Nhu cầu và doanh thu category tăng mạnh nhất; Migii thị phần doanh thu phân khúc 2,6% (store) – 13% (gồm chuyển khoản) và đang giảm | **Khớp với "thị trường tăng, share thấp".** Gate 1a "niche share ≥ 20%" hiện chỉ đạt nếu đo bằng download VN (57%) hoặc C2 VN (68%); đo theo doanh thu toàn cầu thì xa ngưỡng. Cần chốt định nghĩa niche share cho Gate 1a trước Q1/2027 |

**Cảnh báo xung đột với chiến lược:**
1. **TOPIK "thị trường tăng cao" (BCG Star) không khớp dữ liệu Sensor Tower 2026**: category Learn Korean −24% download, −11% doanh thu; phân khúc luyện thi TOPIK −48% download. Nhu cầu thi (Google Trends) tăng ở KR, TW, TH, MM, NP nhưng đi ngang ở VN — thị trường chiếm 65% doanh thu TOPIK.
2. **Gate 1a HSK (niche share ≥ 20%) chưa có định nghĩa đo**: theo download phân khúc toàn cầu 21,4% (đạt), theo doanh thu store 2,6% (không đạt), theo C2 13,3% (không đạt), theo đơn ÷ thí sinh 0,57% (không đạt).
3. **TAM trong §3.2 cần cập nhật**: chiến lược ghi JLPT ~700K, HSK ~545K, TOPIK ~495K thí sinh/năm (2024). Số chính thức: JLPT 1,94 triệu lượt đăng ký (2025, gấp 2,8 lần); HSK 719K thí sinh trả phí 2024, ~750K 2025 (cao hơn 32–38%); TOPIK 493.287 (2024, khớp) và 566.665 (2025). SOM ~4% hiện mới đạt ở JLPT TW.

---

## 5. Giới hạn

- **Category Sensor Tower do team tự chọn khi export** (94 / 107 / 56 app sau khi loại app ngoài ngành). Category có app đa ngôn ngữ (Teuida, Bunpo, YuSpeak, Readle) nằm ở nhiều category. Phân khúc luyện thi xác định theo từ khoá tên app nên có thể sót app luyện thi không ghi tên kỳ thi, hoặc tính nhầm app học từ vựng có chữ "N5–N1" (Todaii).
- **Sensor Tower là số ước lượng và chỉ đo IAP**; không đo chuyển khoản, web, Admob của đối thủ. Một số app có doanh thu không gắn với download trong file (ví dụ 회독JLPT có download nhưng doanh thu = 0 trong export Learn Japanese, khác với group "JLPT Competitors" của báo cáo thị phần JLPT).
- **Doanh thu nội bộ theo thị trường** lấy từ báo cáo kinh doanh 9T (gồm cả Admob ~4% ở JLPT); với TOPIK và HSK không tách được Admob, nên C2 hơi cao.
- **Thị phần trên thí sinh:** số đơn không phải số người mua; lượt đăng ký không phải số người; nước của store khác nơi thi. TOPIK và HSK nhân 9T × 12/9, chưa tính mùa vụ Q4. Mẫu số HSK chỉ là HSK trả phí; nếu dùng tổng >800K các kỳ thi, tỷ lệ đơn ÷ thí sinh còn ~0,53%.
- **Google Trends** là chỉ số tương đối, đo mức quan tâm, không đo số người. Naver chỉ phản ánh người dùng Hàn.

---

## Phụ lục A. Phương pháp chọn phân khúc luyện thi

| Category | Regex tên app | Số app | App lớn nhất (DT store 9T/26) |
|---|---|---|---|
| Learn Japanese | `JLPT\|N5\|N1\|MOJiTest\|MOJi N1\|烧饼\|회독\|일단공부\|能力\|試験\|考` | 19 | Todaii N5–N1 $290K, Migii JLPT $285K, MOJiTest $188K, 이로이로 $121K, 烧饼日语 $64K |
| Learn Korean | `TOPIK\|EPS\|토픽` | 40 | Migii TOPIK $31K, EPS-TOPIK $18K, Topik Test $13K, FunPik $5K |
| Learn Chinese | `HSK\|SuperTest\|汉语水平` | 12 | SuperTest $237K, Chinesimple HSK5 $149K, Laoshi $127K, Migii HSK $14K |

App loại khỏi category: Simeji (bàn phím), ランチャ, Langmate (kết bạn), Learn English – Studycat, MochiVocab (học tiếng Anh).

## Phụ lục B. Google Trends — chỉ số TB tháng 9T/2025 → 9T/2026

| Kỳ thi | VN | JP | TW | ID | TH | KR | PH | MM | NP |
|---|---|---|---|---|---|---|---|---|---|
| JLPT | 0,7 → 0,7 (−3%) | 1,2 → 1,5 (+25%) | 0,6 → 0,7 (+26%) | 0,4 → 0,5 (+33%) | 0,4 → 0,4 (−4%) | 1,8 → 2,0 (+15%) | 0,2 → 0,3 (+21%) | 13,9 → 13,0 (−6%) | 1,6 → 1,2 (−27%) |
| TOPIK | 25,8 → 25,8 (0%) | 4,6 → 4,4 (−4%) | 4,0 → 4,5 (+12%) | 3,2 → 2,9 (−9%) | 2,5 → 3,2 (+28%) | 49,2 → 56,3 (+14%) | 4,0 → 2,8 (−30%) | 30,1 → 37,5 (+25%) | 14,7 → 17,7 (+20%) |
| HSK | 62,8 → 79,9 (+27%) | 3,9 → 4,4 (+13%) | 3,3 → 4,3 (+31%) | 10,7 → 14,7 (+38%) | 21,0 → 25,7 (+22%) | 11,5 → 17,1 (+49%) | 1,9 → 2,5 (+37%) | 50,1 → 64,4 (+29%) | 0,0 → 1,4 |

Mỗi kỳ thi một thang riêng (100 = tháng cao nhất của nước cao nhất trong 5 năm); so được giữa các nước trong cùng một hàng, không so giữa các hàng. Naver (Hàn Quốc, người Hàn): JLPT −10%, TOPIK −15%, HSK −1%.

## Phụ lục C. Nguồn số thí sinh và người học

| Số liệu | Giá trị | Nguồn | Mức tin cậy |
|---|---|---|---|
| JLPT lượt đăng ký / dự thi 2025 | 1.940.852 / 1.645.713 | JLPT, qua [[2026-10-06-jlpt-toan-cau-2016-2025-top10-chan-dung-thi-sinh]] | Chính thức |
| Người học tiếng Nhật ở nước ngoài 2024 | 4.000.750 (CN 1.019.197, ID 732.914, KR 555.396, TH 194.366, VN 164.495, TW 124.149, MM 100.315) | [Japan Foundation](https://www.jpf.go.jp/e/project/japanese/survey/result/information.html) | Chính thức |
| TOPIK lượt đăng ký | 2023: 421.812 · 2024: 493.287 · 2025: 566.665 (báo khác ghi 573.089) · 2026 đến T9: 564.606 (+10,2%) | [Aju News 29/09/2026](https://www.ajunews.com/view/20260929155038060), [Daejeon Ilbo](https://www.daejonilbo.com/news/articleView.html?idxno=2305114) | Báo chí trích Bộ GD Hàn; hai báo lệch nhau ~1% cho 2025 |
| TOPIK nước ngoài 2023 | 242.648 (châu Á 93,6%) | [Seoul Shinmun](https://www.seoul.co.kr/news/life/scholaship/2024/10/09/20241009500070) | Báo chí trích NIIED |
| TOPIK theo nước | VN ~35.427, JP ~32.993, CN ~60.834, UZ ~19.570 (năm chưa rõ, có lẽ 2024) | Bộ dữ liệu gốc: [data.go.kr](https://www.data.go.kr/data/3059526/fileData.do) | Chưa kiểm chứng |
| HSK thí sinh trả phí | 2024: 719.000 · H1/2025: 414.000 (+19,6%) · 2025 dự báo ~750.000 | [Bộ GD Trung Quốc 11/2025](http://www.moe.gov.cn/jyb_xwfb/s5147/202511/t20251117_1420566.html) | Chính thức |
| Thí sinh các kỳ thi tiếng Trung (gồm HSKK, YCT, BCT…) | 2024: >810.000 · 2025: >800.000 lượt | [Chinanews](https://www.chinanews.com.cn/gj/2025/04-18/10401481.shtml), [Guangming](https://m.gmw.cn/2026-01/23/content_1304315677.htm) | Báo chí trích CTI |
| Người nước ngoài đang học tiếng Trung | >30 triệu; lũy kế học và dùng >200 triệu | [Bộ GD Trung Quốc 12/2023](http://www.moe.gov.cn/jyb_xwfb/s5147/202312/t20231211_1094074.html) | Chính thức |
| Người học tiếng Hàn | Không có số toàn cầu. Học sinh phổ thông ở nước ngoài 236.089 (2025, 47 nước; VN 34.315); học viên King Sejong 216.226 (2023) | [Daum](https://v.daum.net/v/20260510203500867), [Etoday](https://www.etoday.co.kr/news/view/2372832), [FN News](https://www.fnnews.com/news/202605311807428100) | Báo chí trích Bộ GD / Bộ VH Hàn |
| HSK 3.0 | Đề cương công bố 11/2025; thi thử từ 31/01/2026 tại một số điểm thi | Guangming, như trên | Báo chí |
| EPS-TOPIK | Không tìm thấy số đăng ký hằng năm chính thức | — | — |

---

*Related: [[2026-Q3-9M-MIGII-tong-ket-kinh-doanh]] · [[2026-10-07-migii-jlpt-thi-phan-9T-2026]] · [[2026-10-06-jlpt-toan-cau-2016-2025-top10-chan-dung-thi-sinh]] · [[2026-10-google-trends-jlpt-topik-hsk-ielts-9-countries-converted]] · [[2026-10-naver-datalab-kr-5exams-converted]] · [[STRATEGY_4M_2026-2028]] · [[migii-hsk-strategy-2026]]*

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[strategy/migii-hsk-strategy-2026.md]] — Chiến lược HSK 2026
- [[reports/yearly/2026-product.md]] — Review Product 2026
- [[reports/quarterly/2026-Q3-bo-tong-ket-q3-t9-ke-hoach-q4-t10.md]] — Tổng kết Q3, kế hoạch Q4/2026
- [[Data_review_2026/03-Thi-truong/2026-10-08-sensortower-top10-update-timeline-converted.md]] — Timeline update top 10 (Sensor Tower)
- [[reports/yearly/2026-bo-migii-hsk-thai-lan-2027-kich-ban.md]] — Kịch bản HSK Thái Lan 2027
- [[reports/README.md]] — Mục lục báo cáo
