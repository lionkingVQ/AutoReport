# Hanzii — Hiệu quả Apple Search Ads và ASO, 05/2026 – 11/2026

> **Ngày phân tích:** 30/11/2026 · **Kỳ:** 01/05 – 27/11/2026 (ASA tới 27/11, App Store Connect tới 28/11, Google Play tới 23/11, Power BI tới 29/11) · **So sánh:** cùng kỳ 2025 (YoY) và tháng liền trước. Trung bình theo ngày để khử chênh độ dài tháng.
> **Phạm vi:** ASA — mọi thị trường đang chạy, trọng tâm VN và TH. ASO — iOS VN, iOS TH (App Store Connect), Android VN (Google Play). Tiền ASA giữ USD; quy VND theo tỷ giá ngày khi so với doanh thu.
> **Quy ước dữ liệu:** số App Store Connect lấy qua API là **lượt tự nhiên, đã loại sẵn ASA** (quy chuẩn `knowledge-base/methodology/asc-data-methodology.md`) → không trừ ASA thêm. Ngày 29/11/2025 VN có 23.523 lượt cài từ tìm kiếm (gấp ~15 lần ngày thường) → loại khỏi kỳ nền.

---

## 0. Chốt

- **ASA VN hiệu quả và chưa bão hoà ở mức 210–220 USD/ngày** (06–09/2026: CPA tải mới 0,32–0,34 USD, rẻ hơn cùng kỳ 2025 ~11%). Từ tháng 10, ngân sách giảm còn 134–150 USD/ngày nhưng CPA tải mới lại **tăng** lên 0,39 USD (T11) và tỷ lệ bấm giảm 15,8% → 11,9% → hiệu quả tháng 11 xấu đi vì thị trường, không vì chi nhiều.
- **ASA TH đắt lên rõ sau khi dừng campaign thương hiệu (01/06/2026):** campaign Brand TH chạy 29/09/2025 – 01/06/2026, 444 USD cho 8.424 lượt cài (CPA 0,05 USD). Sau khi dừng, CPA tải mới toàn TH từ 0,19–0,24 USD (03–05/2026) lên 0,38–0,40 (06–10) và 0,46 (T11); Sensor Tower cho thấy SureChinese đang chiếm 71% quảng cáo trên "hanzii dict" ở Thái. **Bật lại Brand TH là việc rẻ nhất, nhanh nhất.**
- **ASO VN (iOS) tăng trong hè rồi giảm từ tháng 9:** lượt cài tự nhiên từ tìm kiếm T6 +26%, T7 +10%, T8 +3% so với cùng kỳ; T11 (01–28) **−20%**. Tỷ lệ cài trên lượt hiển thị 10,5% (T6) → 8,2% (T11).
- **ASO Android VN giảm liên tục từ tháng 7:** lượt cài từ Google Play search (toàn cầu) −21% (T7) → −44% (T10) → −55% (T11) so với cùng kỳ; tỷ lệ cài từ tìm kiếm 55% → 36%.
- **Không thấy ASA lấn lượt tự nhiên ở VN:** tuần chi ASA cao cũng là tuần lượt cài tự nhiên cao (tương quan +0,81 trên 26 tuần) — hai chuỗi cùng đi theo nhu cầu chung. Không đủ dữ liệu để khẳng định có hiệu ứng lan toả.
- **Đánh giá từng đợt thay đổi (mục 3.9–3.10):** ASA có 4 đợt tốt / 8 đợt xấu / 7 trung tính trên 20 đợt VN + TH. Tốt: mở rộng từ khoá + tăng bid lúc mùa lên (VN 09/05, TH 13/05), cắt phần chi biên đắt (VN 19/06), chuyển campaign TH 16/10. **Xấu nặng nhất: tắt Brand TH 01/06** (lượt cài ASA TH −38%, CPA +54%); kế đến là **tăng ngân sách lúc mùa xuống** (VN 25/10: chi +7% nhưng lượt cài −9%; TH MaxConv 11/11: mỗi lượt cài thêm tốn 0,66 $). ASO: không thay đổi metadata nào cho kết quả tốt rõ ở VN; đảo ảnh 27/08 trùng tỷ lệ cài giảm ~20% (mức tin thấp vì trùng lễ 2/9).

---

## 1. Executive Summary

| Thị trường × kênh | Ưu tiên | Vấn đề | Nguyên nhân (mức bằng chứng) | Giải pháp | Chỉ số kỳ vọng |
|---|---|---|---|---|---|
| ASA TH | **P1** | CPA tải mới 0,24 → 0,46 USD (05 → 11/2026) | Dừng Brand 01/06 (bản ghi thay đổi + chi theo ngày: chi cuối cùng 01/06); đối thủ chiếm quảng cáo trên tên Hanzii (Sensor Tower); campaign MaxConv mới 11/11 có CPA tải mới 0,485 — cao nhất TH | Bật lại Brand TH (exact: hanzii, hanzii dict, hanzi); giảm ngân sách MaxConv về mức thử nghiệm | CPA tải mới TH ≤ 0,35 USD |
| ASA VN | P2 | T11 CPA tải mới 0,39 USD (+16% so với T10), TTR 11,9% | Nhu cầu ngách giảm (Sensor Tower −44% tải ngách); tỷ lệ cài lại 30% (người đã có app) | Giữ ngân sách ~150 USD/ngày; thêm campaign Brand VN nhỏ; cắt từ khoá có tỷ lệ cài lại cao | CPA tải mới ≤ 0,35 USD; TTR ≥ 13% |
| ASO iOS VN | **P1** | Cài tự nhiên từ tìm kiếm −20% YoY (T11), tỷ lệ cài trên hiển thị 10,5% → 8,2% | Nhu cầu chuyển sang từ khoá "học tiếng Trung / HSK" nơi Hanzii hạng 4–5; tỷ lệ người đã có app tăng | Đổi subtitle + ô từ khoá ẩn, thử 3 ảnh đầu (đã đề xuất trong báo cáo ASO VN) | Cài tự nhiên ≥ 1.300/ngày; tỷ lệ ≥ 10% |
| ASO Android VN | **P1** | Cài từ Play search −55% YoY (T11), tỷ lệ cài 55% → 36% | Gần như toàn bộ lượt tìm là thương hiệu; người tìm đã có app nhiều hơn (suy luận) | Store Listing Experiments, cân lại mật độ từ khoá (đã đề xuất) | Tỷ lệ cài từ tìm kiếm ≥ 45% |
| Quy trình ASA | P2 | 161/172 thay đổi không đo được | Nhiều thay đổi cùng campaign trong 14 ngày | Mỗi campaign tối đa 1 thay đổi / 14 ngày; ghi nhật ký mục tiêu từng thay đổi | ≥ 50% thay đổi đo được |

---

## 2. Bảng số tổng — Apple Search Ads

**01/05 – 27/11, trung bình/ngày:**

| Thị trường | Năm | Chi/ngày | Lượt cài/ngày | Tải mới/ngày | TTR | CPT | CPA | CPA tải mới | Tỷ lệ cài lại |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **VN** | 2025 | 150,0 $ | 517 | 395 | 12,8% | 0,255 $ | 0,290 $ | 0,380 $ | 23,4% |
| | **2026** | **185,9 $** (+24%) | **749** (+45%) | **550** (+39%) | 14,5% | 0,242 $ | **0,248 $** (−14%) | **0,338 $** (−11%) | 26,2% |
| **TH** | 2025 | 23,6 $ | 82 | 72 | 12,1% | 0,214 $ | 0,286 $ | 0,328 $ | 12,5% |
| | **2026** | **45,3 $** (+92%) | **163** (+97%) | **125** (+74%) | 12,3% | 0,231 $ | 0,278 $ (−3%) | **0,362 $** (+10%) | 23,5% |
| JP | 2026 | 12,6 $ | 21 | 17 | 7,9% | 0,429 $ | 0,589 $ | 0,755 $ | 20,8% |
| TW | 2026 | 5,2 $ | 10 | 7 | 9,6% | 0,376 $ | 0,515 $ | 0,756 $ | 28,2% |
| ID (07–11/11) | 2026 | 13,3 $ | 42 | 38 | 12,5% | 0,192 $ | 0,316 $ | 0,349 $ | 8,2% |
| KR (từ 22/09) | 2026 | 5,2 $ | 8 | 6 | 5,6% | 0,386 $ | 0,683 $ | 0,809 $ | 14,5% |

Tổng chi ASA 01/05–27/11/2026: VN 39.227 $, TH 9.552 $, JP 2.641 $, ID 1.798 $, US 1.480 $, TW 1.073 $, KR 350 $.

**Theo tháng — VN và TH:**

| Tháng 2026 | VN chi/ngày | VN tải mới/ngày | VN CPA tải mới | VN TTR | TH chi/ngày | TH tải mới/ngày | TH CPA tải mới | TH TTR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| T5 | 150 $ | 444 | 0,339 $ | 15,8% | 47 $ | 195 | 0,243 $ | 14,0% |
| T6 | 212 $ | 636 | 0,334 $ | 16,6% | 55 $ | 144 | 0,385 $ | 12,6% |
| T7 | 209 $ | 661 | 0,317 $ | 15,1% | 43 $ | 111 | 0,390 $ | 12,6% |
| T8 | 221 $ | 654 | 0,338 $ | 14,6% | 40 $ | 99 | 0,398 $ | 12,2% |
| T9 | 220 $ | 658 | 0,334 $ | 13,4% | 41 $ | 108 | 0,383 $ | 12,4% |
| T10 | 150 $ | 433 | 0,346 $ | 14,0% | 47 $ | 121 | 0,388 $ | 12,7% |
| T11 (01–27) | 134 $ | 340 | **0,393 $** | **11,9%** | 43 $ | 92 | **0,462 $** | **9,7%** |

**Đóng góp và giá trị (proxy, không phải LTV):**

| | T6 | T7 | T8 | T9 | T10 | T11 |
|---|---:|---:|---:|---:|---:|---:|
| VN: tải mới ASA / `User Ads` iOS (Power BI) | 50% | 47% | 53% | 53% | 47% | 39% |
| VN: CPA tải mới (VND) / doanh thu iOS trên mỗi NU | 0,38 | 0,48 | 0,46 | 0,45 | 0,40 | 0,44 |
| TH: CPA tải mới (VND) / doanh thu iOS trên mỗi NU | 1,53 | 2,13 | 1,31 | 0,92 | 0,99 | 0,85 |

- "Doanh thu iOS trên mỗi NU" = doanh thu iOS cả tháng / NU cả tháng (gồm doanh thu từ người dùng cũ) → chỉ dùng để thấy xu hướng; TH tỷ lệ ≥ 1 ở T6–T8 nghĩa là mỗi lượt tải mới từ ASA tốn nhiều hơn doanh thu bình quân của một người dùng mới tháng đó.

---

## 3. Chi tiết

### 3.1. ASA Việt Nam

**Theo loại campaign (TB/ngày):**

| Tháng 2026 | Discovery: chi / cài / CPA tải mới / TTR | Competitor: chi / cài / CPA tải mới / TTR |
|---|---|---|
| T5 | 95 $ / 346 / 0,364 $ / 17,9% | 55 $ / 263 / 0,303 $ / 13,9% |
| T6 | 141 $ / 525 / 0,346 $ / 18,9% | 71 $ / 323 / 0,311 $ / 13,9% |
| T7 | 132 $ / 546 / 0,314 $ / 17,6% | 77 $ / 341 / 0,322 $ / 12,4% |
| T8 | 137 $ / 540 / 0,331 $ / 17,1% | 84 $ / 348 / 0,349 $ / 12,1% |
| T9 | 125 $ / 486 / 0,339 $ / 16,3% | 95 $ / 411 / 0,328 $ / 11,3% |
| T10 | 96 $ / 377 / 0,344 $ / 16,0% | 54 $ / 223 / 0,350 $ / 11,7% |
| T11 | 79 $ / 268 / **0,412 $** / 13,6% | 55 $ / 222 / 0,369 $ / 10,4% |

- **Mức chi 210–220 USD/ngày (T6–T9) không làm CPA tăng** (0,317–0,338 $) → chưa thấy giảm hiệu quả biên ở mức này. Giảm chi T10–T11 không làm CPA rẻ hơn → mức CPA đang do thị trường quyết định.
- **Không có campaign thương hiệu VN** (chỉ 6 USD thử trong tháng 5/2026). Từ khoá thương hiệu trong file keyword: < 2 USD mỗi kỳ.
- **Từ khoá chi nhiều nhất (27/05–31/07 → 01–27/11):** "app học tiếng trung" (CPA 0,33 → 0,36 $), tên đối thủ "super chinese" (0,23 → 0,24 $), "hello chinese" (0,28 → 0,32 $), "mochi chinese" (0,23 → 0,30 $), "pleco chinese dictionary" (0,19 → 0,20 $), "từ điển chữ hán" (0,29 → 0,31 $). Chi cho từ khoá 0 lượt cài hoặc CPA > 2 lần trung bình: ~0% → không có lãng phí rõ rệt ở cấp từ khoá.
- Tỷ lệ cài lại tăng 23–25% (2025) → 30% (T11/2026): ngày càng nhiều người bấm quảng cáo đã từng có Hanzii.

### 3.2. ASA Thái Lan

| Mốc | Bản ghi | CPA tải mới TH (tháng) |
|---|---|---|
| 29/09/2025 – 01/06/2026 | Campaign `TH_HA_ios_Thaintt_Brand_29.09.25`: 444 $ → 8.424 lượt cài, 6.786 tải mới (0,065 $/tải mới) | T3–T5/2026: 0,19–0,24 $ |
| 01/06/2026 | Brand dừng (bản ghi thay đổi 01/06; từ 02/06 chi 0 $) | T6–T10: 0,38–0,40 $ |
| 11/11/2026 | Mở `TH_HA_Vanpt_MaxConv_11.11` (661 $ tới 27/11, CPA tải mới 0,485 $) và `TH_HA_Vanpt_Exact_11.11` (108 $, 0,479 $) | T11: 0,46 $ |

- **Evidence-supported inference:** CPA tải mới TH tăng gần gấp đôi đúng lúc dừng Brand; campaign Brand từng mua lượt cài rẻ gấp ~6 lần các campaign khác. Không có nhóm đối chứng nên không tách được hoàn toàn khỏi yếu tố thị trường, nhưng chi phí để kiểm lại rất nhỏ (Brand TH chi ~5 $/ngày trong 05/2026).
- Báo cáo Share of Voice Sensor Tower (23/11) cho thấy SureChinese chiếm 71% quảng cáo trên "hanzii dict" và 42% trên "hanzii", Hanzii chỉ 1,5% và 2,9%.
- Từ khoá chi nhiều: "pleco", "hsk", "เขียนภาษาจีน", "superchinese", "แอปเรียนภาษาจีน" (CPA 0,24–0,42 $).

### 3.3. ASA thị trường khác

- **JP:** tăng chi T3–T6/2026 (lên 24 $/ngày) với CPA tải mới 0,74–0,84 $, rồi giảm về 8–10 $ từ T7 (CPA tải mới 0,65–0,78 $). TTR 7–9%, thấp hơn cùng kỳ 2025 (10–13%).
- **TW:** CPA tải mới tăng 0,46 $ (T1) → 0,83 $ (T10–T11), TTR 12–14% → 7,8%.
- **KR:** chạy từ 22/09; CPA tải mới 0,61 → 0,95 $, TTR 5,5%.
- **ID:** CPA tải mới 0,28–0,42 $; dừng giữa T11.

### 3.4. Thay đổi ASA đã triển khai (bản ghi)

| Nguồn bản ghi | Kỳ | Số thay đổi | Đo được | Không đo được |
|---|---|---:|---:|---|
| `asa_change_history_173550_HA_2026-05-09_2026-10-29.csv` (ledger `insights/loops/change--asa--all`) | 09/05 – 23/10/2026 | 172 (TH 78, VN 58, JP 22, ID 12) | 4 (OK) | 161 chồng lấn với thay đổi khác trong 14 ngày; 5 thiếu dữ liệu; 2 không có dữ liệu |

Chủ yếu là tăng/giảm giá thầu (VN 22, TH 41) và thêm từ khoá (VN 26, TH 26). Ở cấp từng campaign, vì chồng lấn nên không tách được tác dụng; mục 3.9 gộp thành **đợt thay đổi** và đo ở cấp thị trường (bản ghi mở rộng tới 25/11: 2.883 dòng, sau khi bỏ dòng hệ thống còn 191 lượt thay đổi theo campaign × ngày).

### 3.5. ASO iOS Việt Nam (App Store Connect, lượt tự nhiên)

| TB/ngày | T6 | T7 | T8 | T9* | T10* | T11 (01–28) |
|---|---:|---:|---:|---:|---:|---:|
| Hiển thị tìm kiếm 2026 | 17.969 | 18.873 | 17.532 | 16.178 | 13.032 | 13.313 |
| — 2025 | 15.730 | 17.033 | 16.425 | 20.303 | 15.104 | 13.882 |
| Cài từ tìm kiếm 2026 | 1.888 | 1.884 | 1.629 | 1.238 | 1.248 | 1.088 |
| — 2025 | 1.503 | 1.707 | 1.576 | 2.527 | 1.617 | 1.367** |
| **YoY cài từ tìm kiếm** | **+26%** | **+10%** | **+3%** | — | **−23%** | **−20%** |
| Cài / hiển thị 2026 | 10,5% | 10,0% | 9,3% | 7,7% | 9,6% | 8,2% |
| Hiển thị Browse 2026 | 11.765 | 14.014 | 13.692 | 9.075 | 18.026 | 13.550 |
| Cài từ liên kết (App/Web referrer) | 124 | 139 | 105 | 85 | 83 | 74 |

\* T9 chỉ có 01–05/09, T10 chỉ có 16–31/10 (Apple chưa sinh xong bản lịch sử cho khoảng 06/09–15/10). \*\* 01–28/11/2025, đã loại ngày bất thường 29/11/2025.

- **In-App Events đã chạy (bản ghi App Store Connect):** Halloween (VN, 23/10–05/11), Hanzii Hunter (VN, 06–30/11). Hiển thị Browse VN T10 cao nhất kỳ (18.026/ngày) trùng Halloween; App Store Connect không tách lượt cài theo event nên chưa đo được event tạo bao nhiêu lượt cài.
- Lượt cài từ liên kết web/app giảm 124 → 74/ngày (−40%).

### 3.6. ASO iOS Thái Lan

| TB/ngày | T8 | T9 (01–05) | T10 (16–31) | T11 (01–28) |
|---|---:|---:|---:|---:|
| Hiển thị tìm kiếm | 3.205 | 3.220 | 4.306 | 4.285 |
| Cài từ tìm kiếm | 124 | 173 | 132 | 102 |
| Cài / hiển thị | 3,9% | 5,4% | 3,1% | 2,4% |
| Hiển thị Browse | 1.449 | 754 | 7.766 | **17.301** |

- Không có số TH trước tháng 8/2026 trong dữ liệu API.
- **In-App Event Loy Krathong Lucky Spin (TH, 16–30/11)** trùng thời điểm hiển thị Browse TH tăng lên 17.301/ngày (gấp ~12 lần T8); lượt cài từ Browse vẫn ~0,5/ngày → event tăng lượt thấy nhưng không thấy tăng lượt cài theo số App Store Connect ghi nhận.
- Tỷ lệ cài trên hiển thị tìm kiếm giảm 3,9% → 2,4% trong khi hiển thị tăng → khớp với việc quảng cáo của app khác chiếm ô đầu trên từ khoá của Hanzii.

### 3.7. ASO Android Việt Nam (Google Play)

| TB/ngày | T6 | T7 | T8 | T9 | T10 | T11 (01–23) |
|---|---:|---:|---:|---:|---:|---:|
| VN lượt cài từ trang (mọi nguồn) 2026 | 2.088 | 1.883 | 1.535 | 1.211 | 1.117 | 1.008 |
| — 2025 | 1.727 | 1.766 | 1.645 | 1.457 | 1.232 | 1.168 |
| Cài từ Play search (toàn cầu) 2026 | 516 | 390 | 317 | 306 | 245 | 175 |
| — 2025 | 513 | 493 | 455 | 491 | 441 | 393 |
| **YoY Play search** | +1% | **−21%** | **−30%** | **−38%** | **−44%** | **−55%** |
| Tỷ lệ cài từ Play search 2026 | 55% | 48% | 46% | 43% | 38% | 36% |
| Cài từ Play explore (toàn cầu) 2026 / 2025 | 479 / 305 | 396 / 346 | 323 / 342 | 233 / 313 | 223 / 307 | 148 / 293 |

- Lượt cài không qua quảng cáo trên Android VN (Power BI, NU − `User Ads`): 226/ngày (T6) → 79 (T10) → 13 (T11).
- Google Play chỉ báo từ khoá thương hiệu ("hanzii dict", "hanzii") → giảm chủ yếu nằm ở người tìm tên Hanzii: vẫn vào trang nhưng ít cài hơn.

### 3.8. Đánh giá (rating)

| Rating trung bình đánh giá có chữ | T5 | T6 | T7 | T8 | T9 | T10 | T11 |
|---|---:|---:|---:|---:|---:|---:|---:|
| iOS VN | 3,18 | 4,44 | 4,43 | 3,63 | 3,92 | 4,26 | 4,20 |
| iOS TH | 4,86 | 5,00 | 4,92 | 4,90 | 5,00 | 4,71 | 4,20 |

Rating tổng không đổi đáng kể (iOS VN 4,73★, Android 4,8★). Tháng thấp (T5, T8) không trùng với tháng lượt cài tự nhiên giảm.

### 3.9. Hiệu quả từng đợt thay đổi ASA (09/05 – 25/11/2026)

**Cách đo:** gộp các thay đổi cùng mục đích trong vài ngày thành một đợt; so 14 ngày trước với 14 ngày sau, ở **cấp toàn thị trường** (để thấy cả lượt bị chuyển giữa các campaign). Cột "cùng kỳ 2025" là thay đổi của chính khung ngày đó năm trước, dùng làm mốc mùa vụ. "Chi phí lượt cài thêm" = chênh chi / chênh lượt cài: cho biết lượt tăng thêm (hoặc mất đi) đắt hay rẻ so với CPA trung bình. Nguồn bản ghi: `asa_change_history_173550_HA_*.csv` (Apple Ads, 09/05 – 25/11).

**Việt Nam (CPA trung bình kỳ ~0,25 $):**

| Ngày | Thay đổi (bản ghi) | Chi/ngày | Lượt cài/ngày | CPA | Cùng kỳ 2025: cài / CPA | Chi phí lượt cài thêm | Đánh giá |
|---|---|---|---|---|---|---:|---|
| 09/05 | Thêm 43 từ khoá + tăng bid (Competitor, Discovery Broad) | 140 → 159 $ | 551 → 658 (+20%) | 0,255 → 0,242 $ (−5%) | +50% / +12% | 0,18 $ | **Tốt** — thêm lượt mà CPA giảm; một phần nhờ mùa lên |
| 17–21/05 | Nâng CPA goal Discovery Broad 0,45 → 0,50 $; chỉnh Competitor | 148 → 157 $ | 626 → 621 (−1%) | 0,237 → 0,253 $ (+7%) | +8% / +12% | — | Trung tính — Broad +55% lượt so với đối chứng, Competitor −30%: **Broad lấy lượt của Competitor**, toàn VN không tăng |
| 19/06 | Discovery Broad: đổi chiến lược bid + budget | 236 → 200 $ | 924 → 844 (−9%) | 0,256 → 0,237 $ (−7%) | +12% / +4% | 0,45 $ | **Tốt** — bỏ đúng phần lượt đắt (0,45 $/lượt, gần gấp đôi trung bình) |
| 16/07 | Đổi chiến lược bid 2 campaign chính | 231 → 195 $ | 957 → 839 (−12%) | 0,241 → 0,232 $ (−4%) | +6% / −3% | 0,30 $ | Trung tính |
| 29–31/07 | Tắt 2 campaign chính 2 ngày | 224 → 184 $ | 966 → 781 (−19%) | 0,232 → 0,236 $ (+2%) | −1% / +4% | 0,22 $ | **Xấu** — mất lượt rẻ (0,22 $), cài tự nhiên không tăng bù (1.841 → 1.684/ngày) |
| 25–26/08 | Dọn từ khoá (bớt 23, thêm 11) + tăng bid | 232 → 215 $ | 934 → 811 (−13%) | 0,248 → 0,265 $ (+7%) | −2% / +3% | 0,14 $ | **Xấu** — TTR 14,9% → 12,9%; mất lượt rẻ nhất |
| 19–21/09 | Giảm budget Discovery Broad 148 → ~98 $/ngày + đổi ad/CPP | 255 → 193 $ | 1.056 → 763 (−28%) | 0,241 → 0,252 $ (+5%) | −10% / +3% | 0,21 $ | **Xấu** — cắt chi nhưng CPA không giảm: phần cắt là lượt rẻ |
| 02–09/10 | Tạo Discovery Exact; giảm budget Broad & Competitor | 196 → 160 $ | 798 → 645 (−19%) | 0,245 → 0,248 $ (+1%) | −19% / −9% | 0,24 $ | Trung tính — giảm theo mùa; năm trước CPA giảm 9% lúc này, năm nay không |
| 16–19/10 | Chuyển sang `Discovery Broad_16/10`, `Competitor_16/10`, `Discovery Exact_19/10`; tắt Broad cũ | 167 → 135 $ | 673 → 544 (−19%) | 0,249 → 0,247 $ (−1%) | −11% / −7% | 0,26 $ | Trung tính |
| 25–26/10 | Tăng budget + bid các campaign mới | 129 → 138 $ | 559 → 510 (−9%) | 0,230 → **0,270 $ (+18%)** | +1% / −2% | — | **Xấu** — chi thêm 7% nhưng lượt cài giảm; CPA tải mới 0,318 → 0,384 $ |
| 10–20/11 | Thêm negative + tăng bid nhỏ | 135 → 141 $ | 501 → 517 (+3%) | 0,270 → 0,273 $ (+1%) | −20% / +1% | 0,37 $ | Trung tính — giữ được lượt trong khi cùng kỳ 2025 giảm 20% |

**Thái Lan (CPA trung bình kỳ ~0,28 $):**

| Ngày | Thay đổi (bản ghi) | Chi/ngày | Lượt cài/ngày | CPA | Chi phí lượt cài thêm | Đánh giá |
|---|---|---|---|---|---:|---|
| 13–22/05 | Thêm ~80 từ khoá + tăng bid Competitor, Discovery | 31 → 55 $ | 191 → 278 (+46%) | 0,161 → 0,198 $ (+23%) | 0,28 $ | **Tốt** — lượt thêm có giá bằng CPA campaign thường |
| 29/05 | Giảm bid 21 từ khoá + hạ CPA goal | 58 → 64 $ | 288 → 229 (−21%) | 0,203 → 0,278 $ | — | Không tách được — trùng ngày tắt Brand (01/06) |
| **01/06** | **Tắt campaign Brand** (chi cuối 01/06; Brand đang mang ~150 lượt cài/ngày với CPA 0,04 $) | 65 → 62 $ | 320 → 199 **(−38%)** | 0,203 → **0,312 $ (+54%)** | — | **Xấu — rõ nhất trong kỳ.** CPA tải mới 0,256 → 0,401 $ |
| 18–24/06 | Thêm 30 từ khoá + tăng bid | 60 → 49 $ | 196 → 161 (−18%) | 0,305 → 0,305 $ | 0,30 $ | Trung tính — thêm từ khoá không thêm lượt |
| 16/07 | Đổi chiến lược bid | 49 → 39 $ | 157 → 132 (−16%) | 0,313 → 0,295 $ (−6%) | 0,41 $ | Trung tính — bớt được phần đắt |
| 29–31/07 | Tắt 2 campaign 2 ngày | 45 → 33 $ | 153 → 113 (−27%) | 0,293 → 0,292 $ | 0,30 $ | **Xấu** — mất lượt, CPA không đổi |
| 07–16/10 | Bớt từ khoá Discovery rồi chuyển sang campaign `_16/10` | 48 → 44 $ | 159 → 161 (+1%) | 0,303 → 0,276 $ (−9%) | — | **Tốt** — giữ lượt, rẻ hơn 9% (cùng kỳ 2025 CPA tăng 26%) |
| 11/11 | Thay bằng `MaxConv_11.11` + `Exact_11.11` | 38 → 51 $ | 121 → 142 (+17%) | 0,312 → 0,361 $ (+16%) | **0,66 $** | **Xấu** — mỗi lượt cài thêm tốn 0,66 $ (gấp 2,1 lần CPA); TTR 11,4% → 9,2% |
| 17–20/11 | Thêm ~180 negative + tăng budget MaxConv, tăng bid Exact | 41 → 45 $ | 130 → 118 (−9%) | 0,317 → 0,380 $ (+20%) | — | **Xấu (sơ bộ, mới 10 ngày sau)** — chi thêm, lượt giảm |

**Brand TH có lấn lượt tự nhiên không?** App Store Connect không có số TH trước 08/2026, nên đối chiếu Power BI (`New User Tổng` − `User Ads`, iOS TH): trung vị 20–31/05 ~60/ngày → 02–25/06 ~137/ngày (đã bỏ 5 ngày tăng đột biến 05, 09, 12, 16, 18/06 với 1.300–4.300 user/ngày, không liên quan tìm kiếm). Lượt tự nhiên tăng ~77/ngày ≈ **một nửa** ~150 lượt Brand mất đi → Brand có lấn một phần, nhưng phần còn lại (~70 lượt/ngày) là lượt thật bị mất, mua lại với giá ~5 $/ngày (**~0,07 $/lượt thật**, rẻ hơn 4 lần campaign thường). Mức tin: trung bình (Power BI có nhiễu theo ngày).

**Rút ra (kiểm được trên 20 đợt):**

- **Tốt khi:** mở rộng từ khoá/bid lúc nhu cầu đang lên (VN 09/05, TH 13/05); cắt phần chi có giá lượt biên cao gấp ~2 lần trung bình (VN 19/06).
- **Xấu khi:** tăng chi lúc nhu cầu đang xuống (VN 25/10, TH 11/11, 17/11); cắt chi/tắt campaign khi giá lượt biên **thấp hơn** trung bình (VN 29/07, 25/08, 19/09; TH 29/07) — tức là cắt nhầm phần rẻ; tắt Brand.
- **Discovery Broad và Competitor VN tranh cùng truy vấn:** nâng một bên thì bên kia mất lượt (17–21/05). Cần negative chéo giữa hai campaign trước khi chỉnh bid.
- Bảng đầy đủ theo campaign × ngày (191 dòng): `hanzii-asa-aso-2026-05-11/09_asa_change_effects.csv`; theo đợt: `11_asa_change_episodes.csv`.

### 3.10. Hiệu quả từng thay đổi ASO iOS (03/2026 – 11/2026)

**Nguồn bản ghi:** metadata từng phiên bản app trên App Store Connect (`Metadata/HA_ios_version_metadata_2026-03_2026-11.json`) + In-App Events (`HA_ios_events_cpp_2026-11-30.json`). Đo: lượt hiển thị và lượt cài tự nhiên từ tìm kiếm, 14 ngày trước/sau; "đã khử mùa" = chia cho thay đổi cùng khung ngày năm 2025 (chỉ có từ 06/2025).

| Ngày | Thị trường | Thay đổi (bản ghi) | Hiển thị/ngày | Cài/ngày | Tỷ lệ cài | Đã khử mùa (cài) | Đánh giá |
|---|---|---|---|---|---|---:|---|
| 19/03 | VN | 4.8.8: thay cả ô từ khoá (bỏ "learn, chinese, dictionary, viết, dịch, online, từ vựng"; thêm "hoa, tra, phiên, vựng, luyện thi, nghe nói, phát âm, hội thoại") + mô tả 2.450 → 1.766 ký tự | 15.176 → 16.205 (+7%) | 1.628 → 1.679 (+3%) | 10,7% → 10,4% | — | Trung tính — không có số 2025 để khử mùa; các tuần sau Tết đang hồi phục |
| 02/04 | VN | 4.9.3: thay 6/8 ảnh chụp màn hình | 16.084 → 16.212 (+1%) | 1.684 → 1.605 (−5%) | 10,5% → 9,9% | — | Trung tính / hơi xấu — tỷ lệ cài −5,5%, không có đối chứng |
| 27/07 – 02/08 | VN | Thêm rồi gỡ promotional text | 19.377 → 16.204 | 1.856 → 1.676 | 9,6% → 10,3% | −5% | Không đánh giá — promotional text không ảnh hưởng tìm kiếm; khung này trùng ASA tắt 29–31/07 |
| 17/08 | VN | 5.2.3: thay ô từ khoá (thêm lại "dịch, chinese, học, luyện, nghe, nói, viết, tiếng trung, dictionary"; bỏ "hoa, tra, phiên, giao tiếp, phát âm, hội thoại, luyện thi") + mô tả 1.766 → 2.820 ký tự (HANZII AI, HSK 3.0) | 17.251 → 17.743 (+3%) | 1.701 → 1.563 (−8%) | 9,9% → 8,8% | −3% | Trung tính — hiển thị +4,5% sau khử mùa; 5 ngày đầu lượt cài ~1.900/ngày rồi giảm từ 22/08 |
| 27/08 | VN | 5.2.6: đảo thứ tự ảnh từ ảnh #2 | 18.054 → 16.180 (−10%) | 1.705 → 1.221 (−28%) | 9,4% → 7,5% | — | **Xấu (mức tin thấp)** — tỷ lệ cài −20%; trùng nghỉ lễ 30/08–02/09; sau lễ (03–05/09) vẫn 8,2–8,5% so với ~9,5% trước đó. Không khử mùa được (cùng kỳ 2025 có đợt tăng đột biến đầu năm học) |
| 18/09 | VN | 5.3.0: đảo thứ tự ảnh từ ảnh #3 | — | — | — | — | Không đo được (App Store Connect trống 06/09–15/10). Cuối tháng 10 tỷ lệ cài về lại 9,8–10,3% |
| 23/10 | VN | In-App Event Halloween | 12.557 → 13.513 (+8%) | 1.322 → 1.309 (−1%) | 10,5% → 9,7% | +11% | Tốt nhẹ (mức tin thấp — 14 ngày trước chỉ có 7 ngày số liệu) |
| 06/11 | VN | In-App Event Hanzii Hunter | 13.563 → 13.293 (−2%) | 1.330 → 1.051 (−21%) | 9,8% → 7,9% | −14% | Không thấy tác dụng — tỷ lệ cài giảm suốt thời gian event (9,8% → 7,7%), trong khi cùng kỳ 2025 giữ ~10%. Event không đổi trang app nên không phải nguyên nhân, nhưng cũng không bù được |
| 17/08 | TH | 5.2.3: thay ô từ khoá + mô tả 1.537 → 2.294 ký tự | 3.164 → 3.218 (+2%) | 118 → 133 (+13%) | 3,7% → 4,1% | — | Tốt (sơ bộ — chỉ có 5 ngày số liệu trước) |
| 27/08 | TH | 5.2.6: đảo thứ tự ảnh | 3.210 → 3.259 (+2%) | 136 → 151 (+11%) | 4,2% → 4,6% | — | Tốt (sơ bộ) — ngược chiều VN |
| 16/11 | TH | In-App Event Loy Krathong | 3.841 → 4.859 (+27%) | 89 → 116 (+30%) | 2,3% → 2,4% | — | Tốt (nhiễu) — trùng ASA TH đổi campaign 11/11 và 14 ngày trước là đáy |

**Rút ra:**

- **VN: chưa có thay đổi metadata nào đẩy được lượt cài tự nhiên lên rõ.** Hai lần thay ô từ khoá (19/03, 17/08) chỉ làm hiển thị nhích 3–7%, lượt cài không đổi. Lần 17/08 thực chất **đảo ngược** lần 19/03 (thêm lại "dịch, chinese, dictionary, viết") → 5 tháng giữa hai lần thiếu các từ đó.
- **Thay đổi đáng ngờ nhất là đảo ảnh 27/08** (tỷ lệ cài 9,4% → 7,5%). Bằng chứng còn yếu vì trùng lễ; muốn chắc phải thử bằng Product Page Optimization (A/B) thay vì đổi thẳng trên trang chính.
- Ở TH, cùng bộ thay đổi 17/08 và 27/08 cho kết quả tốt (sơ bộ) → ảnh/từ khoá không chép từ thị trường này sang thị trường kia rồi kỳ vọng cùng kết quả.
- Tên app và subtitle không có lịch sử theo phiên bản qua API → chưa đánh giá được; Google Play không có lịch sử listing.
- Bảng số: `hanzii-asa-aso-2026-05-11/10_aso_change_effects.csv`.

---

## 4. Next steps

| # | Thị trường | Hành động | Mục tiêu | Thời hạn | Bộ phận |
|---|---|---|---|---|---|
| 1 | TH | Bật lại campaign Brand TH (exact: hanzii, hanzii dict, hanzi), giá thầu đủ vượt SureChinese | Share of Voice Hanzii trên tên mình ≥ 70%; CPA tải mới TH ≤ 0,35 $ | 1 tuần | UA |
| 2 | TH | Giảm `MaxConv_11.11` về ≤ 10 $/ngày cho tới khi CPA tải mới ≤ 0,40 $ | CPA tải mới campaign ≤ 0,40 $ | 1 tuần | UA |
| 3 | VN | Mở campaign Brand VN nhỏ (~5 $/ngày) để đo Impression Share thương hiệu | Có số Impression Share | 2 tuần | UA |
| 4 | VN | Giữ ASA VN 130–150 $/ngày tới hết mùa thấp điểm (T12–T2); tăng lại từ T3 khi CPA tải mới ≤ 0,34 $ | CPA tải mới ≤ 0,35 $ | T12–T2 | UA |
| 5 | VN, TH | Lọc từ khoá có tỷ lệ cài lại > 35% hoặc đẩy sang campaign riêng | Tỷ lệ cài lại ≤ 25% | 2 tuần | UA |
| 6 | iOS VN | Áp đề xuất ASO đã có: subtitle "Học tiếng Trung, Luyện thi HSK", ô từ khoá mới, thử 3 ảnh đầu | Cài tự nhiên ≥ 1.300/ngày | 2–4 tuần | ASO |
| 7 | Android VN | Store Listing Experiments mô tả ngắn + 3 ảnh đầu; cân mật độ từ khoá | Tỷ lệ cài từ Play search ≥ 45% | 2–4 tuần | ASO |
| 8 | Mọi | Quy tắc 1 thay đổi / campaign / 14 ngày; ghi mục tiêu từng thay đổi | ≥ 50% thay đổi đo được | Ngay | UA |
| 9 | Mọi | Đo In-App Event bằng Custom Product Page hoặc link riêng để biết event tạo bao nhiêu lượt cài | Có số cài theo event | Event kế tiếp | ASO |
| 10 | VN | Thêm negative chéo giữa Discovery Broad và Competitor trước khi chỉnh bid | Không còn từ khoá chạy ở cả hai campaign | 1 tuần | UA |
| 11 | Mọi | Trước khi cắt/tăng chi: tính giá lượt cài biên 14 ngày gần nhất; chỉ cắt khi giá biên > 1,5 × CPA, chỉ tăng khi hiển thị tìm kiếm đang lên | Không còn đợt cắt nhầm lượt rẻ | Ngay | UA |
| 12 | iOS VN | Thử lại thứ tự ảnh trước 27/08 bằng Product Page Optimization (A/B 50/50, ≥ 14 ngày) thay vì đổi thẳng | Tỷ lệ cài từ tìm kiếm ≥ 9,5% | 2–4 tuần | ASO |

---

## 5. Note

**Đã kiểm:** tương quan ASA × lượt tự nhiên VN theo tuần (26 tuần, r = +0,81; theo % thay đổi tuần r = +0,59; tuần chi cao: 1.737 cài tự nhiên/ngày, tuần chi thấp: 1.275) → **không có dấu hiệu ASA lấn lượt tự nhiên**; cũng **không chứng minh được hiệu ứng lan toả** vì hai chuỗi cùng chịu mùa vụ. TH: r = +0,49 (11 tuần, ít điểm).

**Giới hạn:**
- App Store Connect thiếu 06/09 – 15/10/2026 (Apple chưa sinh xong bản lịch sử; đã thử lại 30/11). TH, KR chỉ có từ 08/2026.
- File từ khoá ASA chỉ có 27/05–31/07, 16/08–15/09, 01–27/11.
- Báo cáo nguồn Google Play là toàn cầu (VN ~67% lượt cài từ store listing).
- Proxy "CPA / doanh thu trên mỗi NU" không phải LTV; chưa có doanh thu theo nguồn cài.
- Nhật ký metadata ASO lấy theo **phiên bản app** trên App Store Connect (ngày tạo phiên bản, không phải giờ lên store); tên app và subtitle không trả về theo phiên bản; Google Play không có lịch sử listing qua API.

**Đính chính các báo cáo trước (23/11):** ở các báo cáo trước, tôi đã trừ lượt ASA khỏi số App Store Connect, trong khi số API đã loại sẵn ASA. Số đúng cho VN 01–20/11: hiển thị tìm kiếm tự nhiên **13.384/ngày (−4% YoY)**, lượt cài tự nhiên **1.121/ngày (−20% YoY)**, tỷ lệ cài trên hiển thị **10,0% → 8,4%**. Kết luận chính (lượt tìm giữ, lượt cài giảm) không đổi; con số "hiển thị tự nhiên −13%" và "cài tự nhiên −28%" là sai. Ngoài ra, VN có In-App Event đang chạy (Hanzii Hunter, 06–30/11), không phải "0 event" như báo cáo ASO trước ghi. Các báo cáo đó đã được sửa.

**Nguồn dữ liệu:** `docs/analysis/hanzii-asa-aso-2026-05-11/` (CSV từng bảng + `_script_asa_aso.py`); ASA `Raw Data/UA/Paid Ads/Cleaned/asa_campaign_daily_usd_HA_*`, keyword `asa_api_keywords_HA_*`; ASC `Raw Data/UA/ASO/App Store Connect/` (API organic); In-App Events `.../Metadata/HA_ios_events_cpp_2026-11-30.json`; Google Play `Raw Data/UA/ASO/Play Console/GCS/`; Power BI BusMetrics; Sensor Tower TH (Share of Voice).
