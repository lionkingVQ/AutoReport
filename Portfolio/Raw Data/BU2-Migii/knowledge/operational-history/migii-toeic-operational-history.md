# Migii TOEIC — Lịch sử vận hành (đến hết T9/2026)

> **Loại tài liệu:** Knowledge base lịch sử vận hành có kiểm chứng (bản gọn).
> ⚠ **TOEIC là app thiếu data chi tiết nhất trong BU2.** Toàn bộ số định lượng chỉ có ở PowerBI **FY2025 theo sản phẩm** (cộng dồn cả năm, không theo tháng). **Không có actual 2026.**
> **Phạm vi:** FY2025 → hết T9/2026. **Lập:** 2026-10-07. Bản đồ nguồn: `DATA_INVENTORY.md`.
> **Đơn vị:** VND; M = triệu VND.
> **Nhãn:** `[Fact]` = đọc trực tiếp từ data, kèm nguồn · kỳ. `[Suy luận]` = diễn giải. `[Cần xác nhận]` = mơ hồ, không dùng làm căn cứ.

**Nguồn**

| Mã | File |
|---|---|
| BP25 | `data/operational/marketing/2025/2025-FY-marketing-biz-{ios,android,web}-by-product.md` (PowerBI FY2025) |
| PP25 | `data/operational/product/2025/2025-FY-product-powerbi-{ios,android,web}-by-product.md` |
| PERF25 | `data/operational/marketing/2025/2025-FY-marketing-performance-{all,ios,android,web}.md` |
| TGT | `data/2026-Marketing-target-2026.md` (target 2026, bản BOD 09/08/2026) |
| WIKI | `data/product-wiki/toeic-overview.md` (snapshot code 2026-04-22) |
| 4M | `strategy/STRATEGY_4M_2026-2028.md` (v2.4) |

---

## 1. TL;DR vận hành

- **Quy mô rất nhỏ.** Re FY2025 = **527,3M**, bằng **2,3%** doanh thu BU2, với 794 đơn (nguồn: BP25 · FY2025) `[Fact]`. `[Suy luận]` Quy đổi khoảng $21K theo tỷ giá ngầm của 4M; 4M ghi "$25K".
- **100% organic, không có chi marketing được phân bổ.** User Ads ≈ 0 và ME = 0 trong FY2025 (nguồn: BP25) `[Fact]`.
- **Retention iOS cao nhất danh mục, nhưng chuyển đổi thấp.**
  - iOS D1 / D7 / D30 = 24,6 / **7,55** / 2,86%, cao nhất 4 app.
  - Android D7 chỉ 4,51%, thấp hơn JLPT.
  - CR Android 0,45%, thấp nhất trong 4 app chính (nguồn: PP25 · FY2025) `[Fact]`.
- **Định vị 2026 mâu thuẫn giữa các văn bản.**
  - 4M: "Expand — TOEIC Full live" (Gate 1, Q4/2026).
  - Báo cáo BO Q2: hạng mục "TOEIC/IELTS dev started" = NOT STARTED.
  - Phân tích marketing Q2: "maintenance only… review exit Q4/26" `[Fact — văn bản lệch nhau]`.
- **Không có actual 2026.** Báo cáo 9T/2026 chỉ gồm JLPT/TOPIK/HSK. TOEIC 2026 chỉ có target 519,1M/năm (TGT) `[Fact]`.

---

## 2. Dòng thời gian vận hành

| Kỳ | Sự kiện | Nguồn · nhãn |
|---|---|---|
| FY2025 | Vận hành ở chế độ maintain, không chạy Ads; 794 đơn | BP25 · `[Fact]` |
| 04/2026 | 4M v2.2–v2.4: TOEIC chuyển từ "maintain" sang "**Expand** — growth product"; Trục 2 (Breadth) dành 15% dev resource 2026 cho "TOEIC Full" | 4M §2.2, §4, §8.1 · `[Fact]` |
| 22/04/2026 | Snapshot code: Android v1.7.7 (build 102) và iOS; 11–12 ngôn ngữ UI; 9 nhóm tính năng; 8 SKU; repo chưa migrate sang GitHub eup-repo | WIKI · `[Fact]` |
| Q2/2026 | Gate 0, hạng mục "TOEIC/IELTS dev started": **NOT STARTED** | `operations/quarterly/2026-Q2-bo.md` · `[Fact]` |
| 2026 | Không có ghi nhận ra tính năng lớn, sale hay sự kiện nào trong repo | — · **Không có data tin cậy** |

---

## 3. Quy mô & tăng trưởng

| Chỉ số FY2025 | iOS | Android | Tổng | Nguồn · nhãn |
|---|---|---|---|---|
| User Tổng (PowerBI) | 25.561 | 75.443 | 101.004 | BP25 · `[Fact]` |
| New User | 20.364 | 43.219 | 63.583 | BP25 · `[Fact]` |
| First Open | 23.705 | 49.868 | 73.573 | PP25 · `[Fact]` |
| MAU TB / DAU TB | 5.595 / 410 | 8.876 / 556 | — | PP25 · `[Fact]` (không cộng được giữa platform) |
| Thời gian dùng (phút/AU) | 15,45 | 14,01 | — | PP25 · `[Fact]` |

- Định nghĩa "User Tổng" (NU, FO hay AU) `[Cần xác nhận]` (DATA_INVENTORY 3.6).
- **Theo tháng, YoY, 2026: Không có data tin cậy.** File biz-total theo tháng gộp cả 5 SP; repo không có PowerBI TOEIC 2026.

---

## 4. Doanh thu & monetization

| Chỉ số FY2025 | iOS | Android | Web | Tổng | Nguồn · nhãn |
|---|---|---|---|---|---|
| Re | 270,4M | 217,2M | 39,7M | **527,3M** | BP25 · `[Fact]` |
| — IAP / Admob / chuyển khoản | 133,5 / 17,9 / 119,0 | 205,2 / 12,0 / — | web 39,7 | | BP25 · `[Fact]` |
| Số đơn | 394 | 340 | 60 | **794** | BP25 · `[Fact]` |
| ARPU (Re ÷ đơn, không phải LTV) | 686K | 639K | 662K | 664K | BP25 · `[Fact]` |
| CR (đơn ÷ User Tổng) | 1,54% | 0,45% | — | ~0,79% | PP25 · `[Fact]`; tổng `[Suy luận]` |
| Renew / Refund | 43 (10,9%) / 4 (1,02%) | 61 (17,9%) / 4 (1,18%) | 2 / — | **106 đơn (13,4%) / 8 đơn (1,01%)** | PERF25 · `[Fact]` |

- **Re theo tháng 2025: không có.**
- **Re 2026: không có actual.**
  - Target 2026 (TGT): **519,1M** cả năm. T1–T6 chia đều 39,5M/tháng; T7–T12 dao động 37–57M. Me = 0 `[Fact]`.
  - `reports/monthly/2026-07-BO-constraint-synthesis-BU2.md` ghi "RE phẳng 39–57tr/tháng" và "biên 82%". Dải 39–57M **trùng đúng dải target**, còn số biên lấy từ P&L không có trong repo → `[Cần xác nhận]`. Không dùng như actual.
- **Cơ cấu gói:** wiki liệt kê 8 SKU (Lifetime / 12m / 6m / 3m / 1m / 15d / 7d / Trial) (WIKI) `[Fact]`. Không có số đơn theo SKU ở mức tóm tắt được → **Không có data tin cậy**.
- **Upsell/renewal theo cohort: Không có data** (TOEIC không có trong order backend export).
- **Nhận định "undermonetized / conversion thấp":** `[Cần xác nhận]`.
  - Số đỡ duy nhất: CR Android 0,45% và CR iOS 1,54% so với JLPT 1,02% / 3,50% (FY2025, PP25).
  - Không có benchmark TOEIC hay dữ liệu 2026 để kết luận.

---

## 5. Thị trường

**Không có data tin cậy.** File PowerBI by-country 2025 không chẻ theo sản phẩm, và TOEIC không có trong order backend hay CSAT. Ngôn ngữ UI hỗ trợ 11–12 ngôn ngữ (WIKI) `[Fact]`, nhưng không có số phân bổ theo quốc gia.

---

## 6. Kênh & CAC

- **FY2025: 100% organic.** User Ads ≈ 0 (iOS trống, Android 2) và ME = 0 (BP25) `[Fact]`. TOEIC không xuất hiện trong UA report 2025 `[Fact]`.
- **CAC: không áp dụng** (không có chi phí phân bổ). Chi phí sản phẩm FY2025 tính một lần ≈ 42,3M → PE/RE ≈ 8,0% `[Suy luận]` (PP25, chi phí bị lặp ở 3 file platform nên đã khử trùng).
- **2026: Không có data.**

---

## 7. Retention & funnel

| FY2025 | D1 | D7 | D30 | Nguồn · nhãn |
|---|---|---|---|---|
| iOS | **24,61%** | **7,55%** | **2,86%** | PP25 · `[Fact]` (cao nhất 4 app) |
| Android | 18,52% | 4,51% | 1,61% | PP25 · `[Fact]` |

- 4M ghi "D7 retention TOEIC 7,6% (cao nhất)". Con số này **chỉ đúng với iOS** `[Fact]`.
- Retention là số gộp năm, không phải cohort.
- **MISSING:** D90; retention theo tháng; cohort × thị trường × platform; mọi số 2026.
- **Funnel: Không có data tin cậy.** Funnel PowerBI 2025 có artifact đổi định nghĩa event, áp dụng chung cho mọi SP.

---

## 8. Khách hàng

- Rating store FY2025: iOS 4,61, Android 4,74 (PP25) `[Fact]`.
- **CSAT, review, feedback: Không có data tin cậy.** TOEIC không có trong `CSAT.xlsx`, không có trong bộ review Sensor Tower, không có survey.

---

## 9. Cạnh tranh

**Không có data tin cậy.** TOEIC không có trong `Sensor Tower/download_rev.csv`. Nhận định thứ cấp: "share 0,7%, 44K DL" (`reports/marketing/2026-Q2-marketing-analysis.md` §5.4), nguồn và kỳ không rõ → `[Cần xác nhận]`.

`[Suy luận]` Theo 4M, TAM TOEIC/IELTS lớn nhất trong các chứng chỉ (~3,2 triệu thí sinh/năm). Khoảng cách giữa TAM này và quy mô thực tế (~800 đơn/năm) là câu hỏi chiến lược, chưa phải dữ liệu vận hành.

---

## 10. Khoảng trống & cảnh báo data

**Thiếu (theo mức ưu tiên):**
1. Mọi actual 2026: Re, đơn, user, retention.
2. Re, đơn, user theo **tháng** năm 2025.
3. Phân bổ quốc gia.
4. Cơ cấu gói theo đơn.
5. Order backend (không có trong `order_data.zip`).
6. CSAT, review.
7. Số cạnh tranh.
8. Data Web user.

**Lệch / `[Cần xác nhận]`:**
- 4M "Revenue $25K" so với data 527,3M VND ≈ $21K. Chênh nhỏ, có thể do tỷ giá.
- "D7 7,6% cao nhất" chỉ đúng với iOS.
- "RE 39–57tr/tháng, biên 82%" (BO synthesis T7) là dải target, không phải actual đã kiểm.
- Định vị 2026: Expand (4M) / chưa bắt đầu dev (BO Q2) / maintenance–review exit (Marketing Q2). Cần BO chốt văn bản nào đang hiệu lực.

**Đã loại:** không có số TOEIC nào bị loại vì gate, vì không có nguồn GA4/backend cho TOEIC. Chi phí sản phẩm (PE) theo từng platform bị lặp ×3 nên chỉ dùng số đã khử trùng.

---

*Liên quan:* [[BU2-operational-history-overview]] · [[migii-jlpt-operational-history]] · [[migii-hsk-operational-history]] · [[migii-topik-operational-history]] · [[toeic-overview]] · [[STRATEGY_4M_2026-2028]]

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/02-Marketing/2026-Q3-9M-MIGII-tong-ket-kinh-doanh.md]] — Tổng kết kinh doanh 9T/2026 dòng Migii
