# BU2 (dòng Migii) — Tổng quan lịch sử vận hành (đến hết T9/2026)

> **Loại tài liệu:** Knowledge base lịch sử vận hành **có kiểm chứng** cho toàn BU2, dùng làm nền cho mentor (CEO/CFO/CMO/CPO/Brand). Đây không phải báo cáo phân tích mới.
> **Phạm vi:**
> - FY2025 đầy đủ (12 tháng) và 2026 theo tháng đến **hết T9/2026**.
> - Số của T10/2026 chỉ ghi là "đầu T10, chưa đủ tháng".
> - Chi tiết từng app nằm trong 4 doc: [[migii-jlpt-operational-history]] · [[migii-topik-operational-history]] · [[migii-hsk-operational-history]] · [[migii-toeic-operational-history]].
>
> **Lập:** 2026-10-07. Bản đồ nguồn là `DATA_INVENTORY.md` (kiểm kê 2026-10-07). Mọi số liệu được lấy bằng cách mở file thật (Python cho xlsx/csv/json).
>
> **Đơn vị:** VND; M = triệu VND. "Re" = doanh thu PowerBI. Re là gross hay net phí store: **chưa xác nhận**.
>
> ⚠ **P&L thật (margin, lợi nhuận) nằm ở private zone của BO, không có trong repo.** `data/2026-BU2-target-pl.md` chỉ là stub. Vì vậy doc này **không có margin/lợi nhuận**; mọi mục ghi `[BO-only]` trong chiến lược đều không kiểm được.

**Nhãn độ tin cậy**
- `[Fact]`: số đọc trực tiếp từ data đã qua gate, kèm (nguồn · kỳ).
- `[Suy luận]`: diễn giải hoặc tính thêm, có nêu căn cứ.
- `[Cần xác nhận]`: mơ hồ, chỉ ghi nhận, **không dùng làm căn cứ kết luận**.

**Viết tắt nguồn**

| Mã | File |
|---|---|
| BIZ25 | `data/operational/marketing/2025/2025-FY-marketing-biz-{ios,android,web}-{total,by-product,by-country}.md` (PowerBI FY2025, 5 SP) |
| UA25 | `data/operational/marketing/2025/2025-FY-ua-report-*.md` (kênh × quốc gia × tháng, 2025) |
| PRD25 | `data/operational/product/2025/2025-FY-product-powerbi-*.md` (retention/funnel 2025) |
| PERF25 | `data/operational/marketing/2025/2025-FY-marketing-performance-*.md` (renew/refund theo SKU) |
| AFF25 | `data/operational/marketing/2025/2025-FY-marketing-affiliate-report.md` |
| TGT | `data/2026-Marketing-target-2026.md` (actual 2025 cho 3 SP + target 2026) |
| 9T | `reports/quarterly/marketing/chung/2026-Q3-9M-MIGII-tong-ket-kinh-doanh.md` (PowerBI, chốt 06/10/2026; chỉ JLPT/TOPIK/HSK) |
| ORD | `order_data.zip` (local, gitignored): purchase-history + JSON backend 3 app |
| CSAT | `Data_review_2026/05-Khach-hang/CSAT.xlsx` |
| ST | `Data_review_2026/03-Thi-truong/Sensor Tower/*.csv` |
| 4M | `strategy/STRATEGY_4M_2026-2028.md` (v2.4) |

---

## 1. Tổng quan portfolio & tình trạng 4 app

| App | Quy mô (Re) | Tăng trưởng | Monetization | Vai trò chiến lược (4M) | Rủi ro chính |
|---|---|---|---|---|---|
| **Migii JLPT** | FY2025 15.094M (**65,5%** BU2) · 9T/26 12.701M | **+17,5%** 9T YoY; T6/26 kỷ lục 2.263M | ARPU ~690K; CR 1,64 → 1,95%; ~68% Re qua IAP store; CAC 2025 thấp nhất (155,5K) | Cash Cow — Protect | Acquisition co lại (T9 User −19%, Organic −24%); phụ thuộc mùa thi, sale, AFF TW; KR do app bản địa chiếm |
| **Migii TOPIK** (+EPS) | FY2025 4.541M (**19,7%**) · 9T/26 3.919M | **+10,5%** 9T YoY (hoặc +3,0% nếu dùng baseline khác `[Cần xác nhận]`) | ARPPU 772K (−5,6%); CR 1,55 → 2,04%; ~78% Re ngoài store; CAC 2025 cao nhất (296,4K) | STAR — Scale | VN (65% Re) co lại; KR giảm sau giảm giá; TW chỉ là cú hích viral; chi phí/user Ads +42%; CSAT thấp nhất |
| **Migii HSK** | FY2025 2.885M (**12,5%**) · 9T/26 2.064M | **−0,4%** 9T YoY; Q3 −2,9%; T9 −16,7% | ARPPU 647K (−5,8%); CR 0,90 → 1,05%; ~71% Re từ chuyển khoản; Me/Re 2025 cao nhất (40,6%) | Depth Pilot (Gate 1: D30 ≥ 2,5%) | ~87% Re ở VN; phụ thuộc ngày sale và gói vĩnh viễn; D30 1,25–1,54% còn xa ngưỡng Gate 1 |
| **Migii TOEIC** | FY2025 527M (**2,3%**) | **Không có actual 2026** | ARPU 664K; CR Android 0,45%; 100% organic, ME = 0 | Expand (theo 4M), nhưng văn bản khác ghi "chưa bắt đầu dev" / "maintenance" | App thiếu data nhất; định vị chưa thống nhất |
| Skool | FY2025 5,1M (0,02%) | — | — | Maintain | — |

Nguồn: BIZ25 (FY2025); 9T §2.1, §2.4 (9T/2026); TGT (CAC, Me/Re 2025); 4M §2.2, §2.5 `[Fact]`. Cột "Rủi ro" là `[Suy luận]`; chi tiết có trong doc từng app.

**Đối chiếu số trong 4M:**
- **Tỷ trọng % khớp data.** Data cho 65,5 / 19,7 / 12,5 / 2,3%, khớp với 4M `[Fact]`.
- **Số USD theo SP trong 4M (§2.2) mâu thuẫn nội tại.** Cộng $548K + $56K + $36K + $25K chỉ được $665K, trong khi tổng ghi là $920K. Theo data, TOPIK ≈ $181K và HSK ≈ $115K `[Suy luận]`.
  - → **Dùng % và VND; không dùng số USD theo SP của 4M.**

---

## 2. Doanh thu tổng BU2 theo tháng

### 2.1 FY2025: 5 SP, tách platform

| Tháng 2025 | iOS | Android | Web* | **Tổng BU2** | Số đơn |
|---|---|---|---|---|---|
| T1 | 771,1 | 595,2 | 82,1 | **1.448,4** | 1.818 |
| T2 | 947,3 | 650,4 | 166,3 | **1.764,0** | 2.201 |
| T3 | 971,4 | 652,7 | 243,5 | **1.867,6** | 2.398 |
| T4 | 947,2 | 575,9 | 221,3 | **1.744,3** | 2.315 |
| T5 | 960,5 | 573,3 | 246,7 | **1.780,5** | 2.299 |
| T6 | 1.198,1 | 730,5 | 291,0 | **2.219,6** | 3.526 |
| T7 | 989,5 | 661,2 | 227,5 | **1.878,2** | 3.326 |
| T8 | 1.035,6 | 665,0 | 255,0 | **1.955,5** | 2.626 |
| T9 | 1.087,3 | 808,7 | 294,4 | **2.190,5** | 3.041 |
| T10 | 971,9 | 695,4 | 243,3 | **1.910,7** | 2.700 |
| T11 | 1.195,4 | 898,3 | 278,5 | **2.372,1** | 4.652 |
| T12 | 1.009,9 | 701,5 | 209,3 | **1.920,7** | 3.366 |
| **FY2025** | **12.085,3 (52,4%)** | **8.208,2 (35,6%)** | **2.758,8 (12,0%)** | **23.052,3** | **34.268** |

Nguồn: BIZ25-total (3 file platform). Tổng khớp BIZ25-by-product và by-country. Khớp 4M ("$920K ~ 23,05B VND", iOS 52,3% / Android 35,5% / Web 12%) `[Fact]`.
- \* Web trước 01/2026 lẫn một phần doanh thu Android → **tỷ trọng và YoY theo platform chỉ dùng tham khảo** (gate).
- **Cấu trúc Re FY2025** `[Fact]`:
  - iOS: IAP 6.831M · Admob 576M · chuyển khoản trên app 4.679M.
  - Android: IAP 5.243M · Admob 241M · chuyển khoản 2.725M.
- **Mùa vụ:** đỉnh rơi vào T6 (mùa thi JLPT T7) và T11 (mùa thi T12; Re 2.372M là đỉnh năm, ARPU iOS thấp → nghi có đợt sale lớn) `[Suy luận]`.

### 2.2 2026 T1–T9: JLPT + TOPIK + HSK (PowerBI, nguồn 9T)

| | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | **9T** |
|---|---|---|---|---|---|---|---|---|---|---|
| JLPT | 968,1 | 1.009,4 | 1.317,7 | 1.310,8 | 1.265,4 | 2.263,1 | 1.524,8 | 1.514,6 | 1.527,3 | **12.701,1** |
| TOPIK | 405,1 | 363,0 | 644,0 | 503,9 | 336,3 | 410,2 | 375,5 | 468,3 | 413,2 | **3.919,3** |
| HSK | 165,2 | 218,7 | 245,5 | 224,2 | 194,4 | 230,0 | 241,9 | 272,2 | 272,2* | **2.064,3** |
| **Dòng (3 SP)** | 1.538 | 1.591 | 2.207 | 2.039 | 1.796 | **2.903** | 2.142 | 2.255 | 2.213 | **18.685** |
| YoY | +9,3% | −6,3% | +22,1% | +19,5% | +3,3% | **+33,1%** | +16,7% | +17,9% | +3,4% | **+13,7%** |

`[Fact]` (9T §2.3, Phụ lục A).
- **Kết quả 9T:** đạt 88,4% target 9T (21.138M). Theo quý: Q1 +8,6% · Q2 +19,8% · Q3 +12,2%.
- **Lưu ý về số liệu:**
  - \* HSK T9 trong 9T trùng số T8. File PowerBI tháng ghi T9 = 273,0M `[Fact lệch]`.
  - Báo cáo 9T **không gồm TOEIC/Skool**. TOEIC 2026 chỉ có target (519,1M/năm) `[Fact]`.
  - **Tách platform 2026 cấp BU2: không có bảng tổng hợp.** Chỉ có rời rạc theo app/tháng (xem doc từng app). Platform không gán ổn định được vì doanh thu chuyển khoản được phân bổ khác nhau giữa các nguồn `[Cần xác nhận]`.
- **Đơn & user (9T §2.4)** `[Fact]`: đơn 22.926 → 26.685 (+16,4%) · User 1,567M → 1,498M (−4,4%) · New User −5,2% · CR 1,46% → 1,78% · ARPPU 717K → 700K (−2,3%).

**`[Suy luận]` Cơ chế tăng trưởng 2026 của BU2:** doanh thu tăng hoàn toàn nhờ chuyển đổi (CR) và mùa thi, trong khi lượng người dùng co lại. Đây là rủi ro lớn nhất bước vào Q4/2026, và báo cáo 9T cũng tự nhận định như vậy.

**Đối chiếu số 2025 giữa các nguồn:**
- TGT ("actual 2025", 3 SP) = 22.253,7M, thấp hơn BIZ25 3 SP (22.520,0M) chủ yếu ở Q4/2025. Riêng JLPT T12: TGT 1.052,1M so với PowerBI tháng 1.243,1M.
- → **TGT không tin cậy cho Q4/2025**; dùng BIZ25 và file PowerBI tháng `[Fact lệch]`.

---

## 3. So sánh chéo 4 app

### 3.1 Hiệu quả kênh & chi phí

| Chỉ số | JLPT | TOPIK | HSK | TOEIC | Nguồn · nhãn |
|---|---|---|---|---|---|
| Me/Re FY2025 | 23,3% | 36,0% | 40,6% | 0 | TGT; BIZ25 · `[Fact]` |
| CAC FY2025 (ME ÷ đơn) | 155,5K | 296,4K | 274,3K | — | TGT · `[Fact]` |
| CAC FY2025 (khử chi phí chung nhân 3) | 138,8K | 269,2K | 263,8K | — | BIZ25 · `[Suy luận]` |
| ARPU ÷ CAC 2025 ("LTV/CAC", **không phải LTV**) | 4,14 | 2,70 | 2,38 | — | TGT · `[Fact]` |
| Share user từ Ads 2025 | 40,3% | 56,0% | 45,6% | ~0% | TGT; BIZ25 · `[Fact]` |
| ME Ads 9T/2026 (share BU2) | 1.800M (64,4%) | 680M (24,3%) | 316M (11,3%) | — | 9T · `[Fact]`; % `[Suy luận]` |
| Re / ME Ads 9T 2025 → 2026 | 7,56 → 7,06 | 5,54 → 5,76 | 4,96 → 6,54 | — | 9T · `[Fact]` |
| Chi phí / user Ads 9T 2025 → 2026 | 3.979 → 4.420đ | 4.111 → **5.845đ** | 2.592 → 2.428đ | — | 9T · `[Fact]` |
| Refund rate FY2025 | 1,17% | 0,94% | 0,75% | 1,01% | PERF25 · `[Fact]` |
| Renew/Total FY2025 | 23,2% | 11,6% | 10,7% | 13,4% | PERF25 · `[Fact]`; định nghĩa Renew `[Cần xác nhận]` |
| D30 FY2025 iOS / Android | 2,52 / 1,76% | 2,37 / 1,44% | 2,01 / 1,51% | **2,86** / 1,61% | PRD25 · `[Fact]` |
| CSAT TB 2026 (T1–T9) | 4,20 | **4,09** | 4,42 (4,35 nếu bỏ survey sau mua) | — | CSAT · `[Fact]` |

### 3.2 Đầu tư đúng / over / under

Phần này là `[Suy luận]`, dựa trên kế hoạch 4M và chi Ads thực tế. **Không có chi phí dev/P&L thực tế trong repo** nên không kết luận được.

- **Phân bổ dev 2026 theo 4M §8.1 (kế hoạch, không phải chi thực tế):** JLPT 20% · HSK 15% · TOEIC 15% · IELTS 15% · TOPIK 10% · Retention 15% `[Fact]`.
- **TOPIK — có dấu hiệu under-invest so với vai trò.** TOPIK là "STAR" nhưng nhận phần dev nhỏ nhất (10%). Thực tế 2026 tăng nhờ CR và viral, trong khi user −10,8% và chi phí/user Ads +42%.
- **HSK — over-invest so với kết quả hiện tại.** Doanh thu chiếm 12,5% nhưng nhận 15% dev cho Depth Pilot. Me/Re 2025 cao nhất. Đến T9/2026 chưa thấy tín hiệu đạt Gate 1.
- **TOEIC — kế hoạch và thực tế lệch nhau.** Doanh thu 2,3% nhưng 4M dành 15% dev. Báo cáo BO Q2 lại ghi "dev chưa bắt đầu". → Cần BO chốt `[Cần xác nhận]`.
- **JLPT — chi Ads tương xứng.** ME Ads gần đúng tỷ trọng doanh thu (64% vs 68%). Tuy vậy Re/ME Ads giảm vì ngân sách dồn vào JP và TW, hai thị trường có Re/ME thấp hơn trung bình (9T §3.1) `[Fact]`.

### 3.3 Ai dẫn, ai tụt (9T/2026)

`[Fact]` (9T §2.1).
- **Dẫn:** JLPT (+17,5%, đóng góp 84% phần tăng).
- **Tăng vừa:** TOPIK (+10,5%).
- **Tụt:** HSK (−0,4%; đạt 72,5% target, thấp nhất). TOEIC không có số.

---

## 4. Bản đồ thị trường chéo

### 4.1 Theo quốc gia (cả dòng)

| Thị trường | FY2025 (5 SP) | Share FY25 | Re 9T/25 (3 SP) | Re 9T/26 | YoY 9T | Đóng góp theo app 9T (9T §4) |
|---|---|---|---|---|---|---|
| 🇻🇳 VN | 7.860,2 | **34,1%** | 5.807 | 5.374 | **−7,5%** | JLPT −214 · TOPIK −236 · HSK +17 |
| 🇯🇵 JP | 3.707,6 | 16,1% | 2.621 | 3.516 | +34,1% | JLPT +898 |
| 🇹🇼 TW | 1.987,4 | 8,6% | 1.274 | 2.189 | **+71,8%** | JLPT +755 · TOPIK +165 |
| 🇮🇩 ID | 1.735,7 | 7,5% | 1.237 | 1.791 | +44,8% | JLPT +560 |
| 🇺🇸 US | 1.658,0 | 7,2% | 1.194 | 986 | −17,4% | JLPT −194 |
| 🇰🇷 KR | 1.118,3 | 4,9% | 764 | 1.099 | +43,8% | TOPIK +360 · JLPT −32 |
| 🇭🇰 HK | 773,6 | 3,4% | 600 | 683 | +13,9% | JLPT +47 · TOPIK +37 |
| 🇹🇭 TH | 308,6 | 1,3% | 193 | 403 | +108% | JLPT +176 · TOPIK +31 |

Nguồn: BIZ25-by-country (FY2025, cộng 3 platform, tổng khớp 23.052,3M); 9T §4 `[Fact]`.

### 4.2 Tier 1 vs Tier 2

| Nhóm | FY2025 share | 9T/2025 share | 9T/2026 share | YoY 9T |
|---|---|---|---|---|
| **Tier 1 (JP + KR + TW)** | 29,6% | 28,4% (4.659M) | **36,4%** (6.804M) | **+46,0%** |
| **Tier 2 (VN + ID + TH)** | 43,0% | 44,1% (7.237M) | 40,5% (7.568M) | +4,6% |
| Còn lại (US, HK, EU…) | 27,4% | ~27,5% | ~23,1% | — |

`[Suy luận]` (cộng từ bảng 4.1).
- **Tier 1 là động lực tăng 2026.**
- **Tier 2 đi ngang:** VN giảm, bù lại nhờ ID và TH.
- **Ngoài VN:** 65,9% Re (FY2025) → 71,2% (9T/2026) `[Fact]`.

### 4.3 Diaspora (~70% revenue): nhận định chưa có số đo trực tiếp

- **Không có trường dữ liệu quốc tịch người mua** trong PowerBI, backend hay CSAT. PowerBI chỉ có quốc gia store/IP. Cột `country` của HSK thực chất là mã ngôn ngữ.
- Số **~70% hiện có là "doanh thu ngoài VN" (địa lý), không phải "diaspora" (quốc tịch)** → con số "~70% diaspora" là `[Cần xác nhận]`.
- **Số đỡ gián tiếp (chỉ JLPT):**
  - User CSAT có country = JP dùng UI vi 32%, en 32%, id 21%.
  - Chỉ ~2% MAU dùng tiếng Nhật.
  - Creative tiếng Anh giảm CPI ở JP.
  - → `[Suy luận]` Phần lớn khách JLPT tại JP là người nước ngoài sống ở Nhật (chi tiết trong [[migii-jlpt-operational-history]] §5).
- **TOPIK và HSK:** không có số đỡ. HSK ~87% doanh thu là VN nội địa, nên không phải mô hình diaspora `[Suy luận]`.

---

## 5. Dòng thời gian sự kiện chung BU2

| Kỳ | Sự kiện | App | Nguồn · nhãn |
|---|---|---|---|
| 2019–2022 | Mốc giao dịch backend sớm nhất: JLPT 2019-06 · HSK 2021-09 · TOPIK 2022-06. **Không có data vận hành tin cậy trước 2025** | 3 app | DATA_INVENTORY 1.1 · `[Fact]` |
| T1–T3/2025 | Re 1,45–1,87 tỷ/tháng; UA iOS chủ yếu Meta, sau đó ASA thành kênh lớn nhất | BU2 | BIZ25; UA25 · `[Fact]` |
| T3/2025 | **Bắt đầu affiliate** (1 đơn, 11 mã mới) → 218M/tháng vào T11/2025 | BU2 | AFF25 · `[Fact]` |
| T4/2025 | Funnel Android Payment CR gãy bậc (14,6% → 4,7%) | BU2 | PRD25 · `[Fact]`, nghi artifact |
| T5–T6/2025 | Đỉnh chi UA 2025 (iOS 243–250M, Android 150–175M/tháng); Ads chiếm 48–52% user; T6 Re 2.220M | BU2 | UA25; BIZ25 · `[Fact]` |
| T7–T10/2025 | iOS Payment/Success CR biến động bất thường | BU2 | PRD25 · `[Fact]`, nghi đổi định nghĩa event |
| T8/2025 | TikTok Android gần như dừng | BU2 | UA25 · `[Fact]` |
| T11/2025 | **Re BU2 2.372M, đỉnh năm 2025**; 4.652 đơn; affiliate 218M | BU2 | BIZ25; AFF25 · `[Fact]` |
| T1/2026 | Tăng giá JLPT JP/KR (A/B); AFF TOPIK kỷ lục; JLPT sự kiện biết điểm thất bại | JLPT, TOPIK | 9T; doc JLPT · `[Fact]` |
| T2/2026 | Tháng duy nhất YoY âm (−6,3%; TOPIK −22%, HSK −16%) | TOPIK, HSK | 9T · `[Fact]` |
| T3/2026 | Đề dự đoán TOPIK kỳ 105 (TOPIK 644M); Hồ sơ học tập JLPT | TOPIK, JLPT | 9T · `[Fact]` |
| 04/2026 | Chiến lược 4M v2.2–v2.4 duyệt: HSK chuyển sang Depth Pilot, TOEIC chuyển sang Expand, EPS không tách app | BU2 | 4M · `[Fact]` |
| T4/2026 | HSK đổi giá Android (W14); TOPIK tái cấu trúc ASA, tách gói EPS; JLPT iOS KR gián đoạn | 3 app | 9T; doc app · `[Fact]` |
| T5/2026 | TOPIK cắt Ads; TOPIK UI v2; JLPT dừng TikTok, UAC TH ×3 | TOPIK, JLPT | 9T · `[Fact]` |
| **T6/2026** | **Kỷ lục BU2 2.903M (+33,1%)**: JLPT 2.263M (sale 70% 9–10/6, đề dự đoán, Combo, AFF ~256M); viral Threads TW (JLPT + TOPIK); TOPIK vào TH, giảm giá KR; HSK gói MiA | 3 app | 9T · `[Fact]` |
| T7/2026 | BOD hạ target H2; JLPT gen lại câu nghe và xoá ngữ pháp vì bản quyền; HSK TikTok → Meta | BU2 | TGT; doc app · `[Fact]` |
| T8/2026 | JLPT bỏ sale 50% gói tự gia hạn; HSK Prediction và FOMO HSK 3.0; TOPIK UAC iOS KR; BigQuery HSK/TOPIK bắt đầu (06–07/08) | 3 app | 9T; doc app · `[Fact]` |
| T9/2026 | HSK bỏ sale 70% gói vĩnh viễn (Android HSK −47%); dừng Ads JLPT KR, TOPIK TH, HSK TH; booking JLPT giải ngân 36%; **PowerBI thiếu user Android 24–30/09 (điền bù)** | 3 app | 9T; PowerBI T9 · `[Fact]` |
| Đầu T10/2026 | Migii Sensei (AI, JLPT) launch 05/10; TOPIK FSRS rollout | JLPT, TOPIK | **đầu T10, chưa đủ tháng** |

---

## 6. Bản đồ độ tin cậy data (data confidence map)

**Mức độ:**
- **Fact vững:** nhiều nguồn khớp, dùng được làm căn cứ.
- **Partial:** dùng được nhưng có giới hạn, phải kèm caveat.
- **Missing:** không có data.
- **Nghi lỗi:** không dùng như sự thật.

| Chủ đề | Mức | Ghi chú / nguồn |
|---|---|---|
| Re BU2 FY2025 (tổng, theo tháng, theo SP %) | **Fact vững** | BIZ25 total = by-product = by-country = 23.052,3M; khớp 4M |
| Re 2026 T1–T9 theo SP (JLPT/TOPIK/HSK) | **Fact vững (±1%)** | 9T; lệch nhỏ với file PowerBI tháng |
| Re TOEIC/Skool 2026 | **Missing** | Chỉ có target |
| Re theo SP × tháng 2025 | **Partial** | TGT lệch Q4/2025 → dùng PowerBI tháng (MBD/PBI) |
| Tách iOS / Android / Web | **Partial** | Web trước 2026 lẫn Android; chuyển khoản gán platform không ổn định (HSK) |
| Doanh thu GA4 (đặc biệt Android) | **Nghi lỗi → loại** | JP Android $94M ảo; Android ≈ $27/purchaser vs iOS $73 |
| Doanh thu/ARPPU theo user từ backend | **Nghi lỗi → loại** | `price_sale = 0` với 100% IAP JLPT/TOPIK, ~80% Android HSK; tiền tệ hỗn hợp |
| Số đơn theo tháng 2026 (PowerBI) | **Fact vững** | Backend khớp PowerBI: JLPT +0,8%, TOPIK +1,5% (sau khi loại admin/add-on); **HSK lệch +33% / −25%** → `[Cần xác nhận]` |
| Số đơn backend 2024–2025 | **Nghi lỗi (thiên lệch chọn mẫu)** | Cú nhảy T1/2026 là artifact |
| Quốc gia (Re, đơn) FY2025 & 9T/2026 | **Fact vững** | BIZ25-by-country; 9T §4 |
| Diaspora / quốc tịch | **Missing** | Chỉ có địa lý + ngôn ngữ UI (JLPT) |
| User/NU/Ads/Organic PowerBI | **Partial** | "User Tổng" là tổng user-ngày (không unique); Organic = Tổng − Ads; ngày thiếu được điền bù (30–31/07, 31/08, 24–30/09) |
| MAU/DAU GA4 | **Partial** | Định nghĩa khác PowerBI; daily funnel chỉ 5 thị trường, thiếu 74/114 ngày; iOS analytics từng tắt `[Cần xác nhận]` |
| Kênh × quốc gia × tháng (spend/install/CPI) | **Partial: chỉ 2025** | UA25 (ad platform tự báo, chưa qua MMP); không chẻ theo SP; 2026 chỉ có Ads/Organic |
| ME tổng / CAC | **Partial** | Chi phí chung nhân 3 qua platform (đã khử); CAC tính trên đơn, không trên payer mới |
| "LTV" / "LTV/CAC" | **Nghi lỗi (định nghĩa)** | = ARPU ÷ CAC; **không có LTV/payback thật** |
| Retention D1/D7/D30 (gộp theo tháng) | **Partial** | q-metrics nhập tay (T1–T7/2026, T8 JLPT); PowerBI 2025 theo platform; BigQuery cohort chỉ T8–T9/2026 (HSK, TOPIK) |
| Retention D90; cohort × thị trường × platform | **Missing** | Sensor Tower retention không có app Migii |
| Funnel install → trial → pay → renew | **Partial (rời rạc)** | Không nối được theo user; không có install 2026; trial gần như không được ghi |
| Funnel purchase-success (GA4/BQ) | **Nghi lỗi → loại** | HSK `purchase_completed` = 0 iOS; TOPIK spam ở TW; JLPT GA4 thiếu ~47% đơn |
| Funnel PowerBI 2025 (Payment/Success CR) | **Nghi lỗi** | Đổi định nghĩa event giữa năm; Web Success CR > 100% |
| Renewal / upsell | **Partial** | Chỉ số "từ 2026" (HSK 8,6%, TOPIK 5,9%); định nghĩa premium khác nhau; JLPT chỉ có chỉ báo thô |
| Refund | **Partial** | Chỉ theo SKU (FY2025, T8 TOPIK, T8–T9 JLPT); không có theo cohort; export 2026 không có `active=0` |
| Affiliate | **Partial** | 2025 chỉ có tổng tháng 3 SP; 2026 đếm được đơn theo mã, doanh thu chỉ có cho đơn web; **không có commission** |
| CSAT 2026 (3 app) | **Fact (survey)** | CSAT.xlsx đã dedup; HSK survey lệch iOS; trigger CSAT T6 JLPT `[Cần xác nhận]` |
| Review store | **Partial** | File Sensor Tower lỗi encoding; JLPT có VOC riêng |
| Cạnh tranh (Sensor Tower thô) | **Partial: chỉ TOPIK** | download_rev không có Migii JLPT/HSK; category "Learn Chinese" là app tiếng Anh |
| Thị phần JLPT/HSK | **Partial (thứ cấp)** | Chỉ có trong báo cáo dùng Sensor Tower pull riêng; khác kỳ, khác tập app |
| P&L / margin | **Missing trong repo** | Nằm ở private zone của BO |

---

## 7. Danh sách câu hỏi mở `[Cần xác nhận]` (hợp nhất)

**Định nghĩa metric**
1. **"User Tổng" PowerBI:** là tổng user-ngày (có trùng) hay NU/FO/AU? Vì sao q-metrics, MBD và báo cáo tháng ghi khác nhau? (JLPT T1 = 91.671 vs GA4 AU 237K.)
2. **ARPU / ARPPU:** JLPT gọi ARPU, HSK/TOPIK gọi ARPPU. Có phải đều là Re ÷ đơn (có/không Admob)? File monthly-business-data dùng "ARPU" = Re ÷ User.
3. **CAC:** đang tính trên đơn. Có cần thêm CAC trên payer mới?
4. **"LTV/CAC":** hiện bằng ARPU ÷ CAC. Có nên đổi tên để tránh hiểu là LTV?
5. **Re:** gross hay net phí store? Có trừ refund không?
6. **`price_sale`, `exchange`, `currency` (backend):** đơn vị tiền nào? Vì sao IAP = 0?
7. **"Conversion" trong UA report:** do ad platform tự báo hay qua MMP?
8. **Organic** = tổng − ads ở mọi kỳ?
9. **"Renew Order" PowerBI:** vì sao Renew/Total > 100% ở SKU auto-renew? "Freetrial Order", "Compare" nghĩa là gì?
10. **"Premium hợp lệ":** HSK ≥3 tháng, TOPIK ≥6 tháng. Có thống nhất để so sánh không?
11. **Cách PowerBI đếm đơn HSK:** có gồm add-on MiA/AI và quà `mia_custom` không?

**Số liệu & phiên bản**
12. **Baseline 2025 chính thức theo SP:** TGT, BIZ25 hay PowerBI tháng? TOPIK 9T/2025 = 3.548M hay 3.779,6M (YoY +10,5% hay +3,0%)? TGT T10–T12/2025 là actual hay forecast?
13. **Bản target 2026 đang hiệu lực:** BOD (09/08/2026) hay bản trong báo cáo tháng? (HSK T7 270,5M vs 418,6M.) Target D1 15% / 22% / 35%?
14. **Số user thật** Android 24–30/09 và iOS 30/09/2026 (để chốt CR T9 cả dòng).
15. **4M:** số USD theo SP ($56K TOPIK, $36K HSK) lấy từ đâu? "ASA = $0" (data 2025: ASA 1.296,5M VND, kênh chi lớn nhất iOS)? "HSK PE/RE 62%" (khử trùng ≈ 35,9%)?
16. **"Diaspora ~70%":** dựa trên dữ liệu nào? Có thể export quốc tịch hoặc ngôn ngữ thiết bị × quốc gia không?
17. **Định vị TOEIC 2026:** Expand (4M) / chưa bắt đầu dev (BO Q2) / maintenance (Marketing Q2)?
18. **T6/2026 JLPT:** trigger CSAT có đổi không? (Đơn đã được giải thích bằng mùa thi.)
19. **iOS `IS_ANALYTICS_ENABLED=false`** (JLPT, audit 11/04): sửa khi nào, ảnh hưởng số GA4 iOS ra sao?
20. **File nguồn được trích dẫn nhưng không có trong repo:** `data/raw/purchase-history-…xlsx`, `data/raw/migii-hsk/`, `data/raw/migii-topik/`, `data/raw/MJ_05.26/`, các file PowerBI xlsx gốc 2026.

---

## 8. ⚠ Cảnh báo PII / bảo mật (để BO báo team xử lý: rotate token, gỡ PII)

> Doc này **không chứa** email, token hay user_id. Dưới đây chỉ liệt kê **đường dẫn + loại + số lượng**, không có giá trị. Không file nào bị xoá hay sửa trong quá trình làm task.

**Đã có trong `DATA_INVENTORY` 3.5 (vẫn còn):**

| File (đã commit) | Loại | Số lượng |
|---|---|---|
| `Data_review_2026/05-Khach-hang/CSAT.xlsx` | Email user | ~75.800 unique |
| `data/operational/product/feedback/2026-jlpt-csat-feedback-converted.md` | Email user | ~8.850 unique |
| `data/converted/feedback-csat-2025.md`, `data/converted/feedback-csat-2026.md` | Email user | ~435 + ~388 unique |
| `data/operational/product/2026-07-khao-sat-kh-doi-tac-aff-converted.md` | Email (đối tác/khách) | 72 |
| `docs/migii-review-bot/Migii-JLPT-Review-Bot.xlsx` | Google OAuth client ID thật | 1 |
| `order_data.zip` (local, gitignored) | `raw/jlpt-history/*.json`: **84/84 file chứa Google OAuth Bearer token (`ya29.`)** + purchase token trong `appStoreReceipt`. HSK/TOPIK JSON có purchase token. Mọi file order có email | Chưa từng vào git history; thư mục `Data_review_2026/04-San-pham/` đã bị gỡ khỏi máy local trong ngày 07/10 |

**MỚI phát hiện (chưa có trong inventory):**

| File (đã commit) | Loại | Số lượng | Mức rủi ro |
|---|---|---|---|
| `data/operational/research/japanese/user-research/2026-jlpt-taiwan-user-research-converted.md` | Email người trả lời khảo sát | **~4.500 unique** | **Cao** |
| `data/converted/user-research-migiijlpt-nghien-cuu-nguoi-dung-tai-tw.md` | Email người trả lời khảo sát | ~530 unique | Cao |
| `operations/migii-hsk-roadmap-2026.md` | Email (phần lớn domain cá nhân) | 31 unique | Trung bình |
| `data/operational/research/japanese/market-research/2025-japanese-indonesia-market-converted.md` | Email | 14 unique | Trung bình |
| `mcp-servers/mcp-email/forwarding_rules.json`, `mcp-servers/mcp-email/server.py` | Email cá nhân trong cấu hình forward | 2–3 unique | Trung bình |
| `data/operational/research/japanese/market-research/jlpt-report-converted.md`, `…/2025-japanese-learners-global-converted.md`, `docs/migii-review-bot/DESIGN.md`, `docs/migii-review-bot/demo-dashboard.html`, `reports/code-reviews/2026-04-11-firebase-audit-cross-app.md`, `review-bot-web/.env.example`, 2 file kế hoạch marketing năm, `…/tw-education-update-impact-2026-08/2026-08-tw-edu-update-impact-toko-converted.md` | Email lẻ | 1–4 unique mỗi file | Thấp–trung bình |
| `Data_review_2026/03-Thi-truong/Sensor Tower/update_history (2).csv` | Email liên hệ developer công khai trên store | 7 unique | Thấp |
| Một số file weekly/plan/HR/mcp-server | Email nội bộ eUp | 1–2 mỗi file | Thấp |

**Không tìm thấy** trong file đã commit: token `ya29.`, Bearer token, private key, AWS key, Google API key, GitHub/Slack token, client secret dạng `GOCSPX` (đã quét 1.038 file tracked, kể cả xlsx/docx).

**Đề xuất cho BO** `[Suy luận]`:
1. Báo team backend: rotate service account Google dùng cho export JLPT; bỏ trường `appStoreReceipt` khỏi bản export.
2. Gỡ hoặc ẩn danh cột email trong các file khảo sát/CSAT đã commit. Lưu ý: xoá khỏi bản hiện tại chưa xoá khỏi git history.
3. Xem lại cấu hình `mcp-email/forwarding_rules.json`.

---

*Liên quan:* [[migii-jlpt-operational-history]] · [[migii-topik-operational-history]] · [[migii-hsk-operational-history]] · [[migii-toeic-operational-history]] · [[STRATEGY_4M_2026-2028]] · [[migii-overview]] · [[01-business-overview]] · [[2026-Q3-9M-MIGII-tong-ket-kinh-doanh]] · [[2026-Marketing-target-2026]]

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/02-Marketing/2026-Q3-9M-MIGII-tong-ket-kinh-doanh.md]] — Tổng kết kinh doanh 9T/2026 dòng Migii
- [[reports/yearly/2026-product.md]] — Review Product 2026 — Migii & Thị trường
- [[data/01-business-overview.md]] — Tổng quan kinh doanh
