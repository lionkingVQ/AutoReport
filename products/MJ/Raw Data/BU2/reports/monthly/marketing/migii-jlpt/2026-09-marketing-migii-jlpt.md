# Báo Cáo Kinh Doanh T9/2026 — Migii JLPT

**Kỳ báo cáo:** 01 – 30/09/2026
**So sánh:** T8/2026 (MoM) · T9/2025 (YoY) · Kế hoạch T9/2026 (vs Target)
**Ngày lập:** 02/10/2026 · **Phiên bản:** Final

**Nguồn số:**
- Power BI BusMetrics, kéo ngày 02/10/2026 → [[2026-09-migii-jlpt-powerbi-tong-converted]]
- Booking thực tế: file [Campaign Biết điểm Scorebook v2](https://docs.google.com/spreadsheets/d/1e1gx8Epc62d4hfXQvcZHGwlzOYFiQR8O1vzWfV2jnxo/edit?gid=1249759407#gid=1249759407&range=G33) (T8) và file [Thi thử tháng 9](https://docs.google.com/spreadsheets/d/1Niz8gvbfPfDQYDX3HmHI5JIW6TTpRgMUyGEs9xoHALk/edit?gid=774292934#gid=774292934&range=H26) (T9)
- Báo cáo tuần W36–W39 · Kế hoạch [[2026-09-marketing-migii-jlpt]]

> **Ghi chú dữ liệu — đọc trước khi dùng số**
> 1. **User thiếu:** Power BI chưa có user Android 24–30/09 và iOS 30/09. Số thiếu lấy bằng số ngày gần nhất có dữ liệu (Android: 23/09, iOS: 29/09), điền theo từng quốc gia. User Tổng 81.750 → **98.665**. Mọi chỉ số dẫn xuất (Organic, %CR, %CR NU, phân rã Re) tính trên số đã điền. Dùng số gốc thì CR bị thổi lên 2,67% thay vì 2,21%.
> 2. **Booking lấy theo file thực tế**, không theo Power BI, vì Power BI ghi theo ngày thanh toán (Booking PBI T9 = 92,1M, gồm cả job T8):
>    - T8: tab 11. Booking, ô G33 = **76.143.229đ**
>    - T9: tab Chi phí booking T9, ô H26 = **25.489.590đ**
> 3. **ME Tổng T9** = ME Power BI 343,7M − Booking Power BI 92,1M + Booking thực tế 25,5M = **277,1M**.
> 4. **Số T8:** doanh thu, user, đơn lấy theo Power BI hiện tại (đã được sửa sau báo cáo tháng 8: Re 1.514,6M so với 1.508,9M). ME T8 và Me/Re T8 giữ theo báo cáo tháng 8 (333,9M · 22,13%).
> 5. **Kết quả Đấu trường chặng 1** lấy theo tab "Tổng kết camp" và "7. Booking" của file T9.

---

## A. Executive Summary

### Bảng chỉ số tổng hợp

| KPI | T9/2025 | T8/2026 | **T9/2026** | MoM Δ | YoY Δ | vs Target T9 |
|---|---|---|---|---|---|---|
| **Revenue tổng (M)** | 1.449,2 | 1.514,6 | **1.537,6** | +1,5% | **+6,1%** | Target 1.759,8M → **87,37% 🔴** (thiếu 222,2M) |
| Số Đơn | 1.979 | 2.120 | **2.181** | +2,9% | **+10,2% ✅** | Target ≥2.400 → 90,9% 🔴 |
| ARPU (K, có Admob) | 732 | 714 | **705** | -1,3% | -3,7% | — |
| ARPPU (K, không Admob) | 705 | 692 | **681** | -1,7% | -3,4% | Target ≥700K → 🔴 |
| **%CR Tổng** | 1,62% | 1,97% | **2,21%** | +0,24pp | **+0,59pp ✅** | Target ≥2,0% → **vượt ✅** |
| %CR NU | 2,23% | 2,76% | **3,15%** | +0,39pp | **+0,92pp ✅** | — |
| New User Tổng | 88.708 | 76.836 | **69.322** | -9,8% | **-21,9% 🔴** | Target ~87.000 → 79,7% |
| User Tổng | 122.422 | 107.415 | **98.665** | -8,1% | **-19,4% 🔴** | Target ~121.000 → **81,5% 🔴** |
| User Ads | 49.246 | 45.362 | **43.094** | -5,0% | -12,5% | Target ~45.600 → 94,5% |
| **User Organic** | 73.176 | 62.053 | **55.571** | -10,4% | **-24,1% 🔴** | Target ~75.000 → **74,1% 🔴** |
| ME Tổng (M) | 252,1* | 333,9 | **277,1** | -17,0% | — | Target 378,6M → 73,2% |
| ME Booking (M) | 0 | 76,1 | **25,5** | -66,5% | — | Target 70,0M → **36,4% 🔴** |
| **Me/Re** | 17,40%* | 22,13% | **18,02%** | -4,11pp | — | Target 21,52% → thấp hơn 3,50pp (xem lưu ý) |
| Me/Re — chỉ Ads | 13,66% | 12,72% | **12,21%** | -0,51pp | **-1,45pp ✅** | Target 11,68% → cao hơn 0,53pp |
| CPI Ads (VND) | 3.846 | 4.181 | **4.221** | +1,0% | +9,8% | Target ≤4.200 → sát ngưỡng 🟡 |
| Refund Rate | 1,061% | 0,566% | **1,330%** | +0,76pp | +0,27pp | Target <0,7% → **🔴** |
| Renew Ratio (Renew User/Đơn) | 24,41% | 26,23% | **24,53%** | -1,70pp | +0,12pp | Target ≥26,0% → 🔴 |
| **Đấu trường — lượt thi chặng 1** | — | — | **1.436** | — | — | Target ≥4.000 → **35,9% 🔴** |

\* *T9/2025 trên Power BI có Lương NS 38,5M nhưng chưa có Booking, nên ME Tổng và Me/Re không so YoY được. Dòng "Me/Re — chỉ Ads" là cơ sở so sánh đúng.*

### Kết luận điều hành

**1. Kết quả: T9 đạt 87,37% target** (1.537,6M/1.759,8M), thiếu 222,2M. Doanh thu +6,1% YoY so với mức +21,4% kế hoạch cam kết, rơi vào **sát đáy dải Bear** (1.520–1.640M) của kế hoạch.

**2. Nguyên nhân: kế hoạch đúng ở CR, sai ở User.** Kế hoạch đặt toàn bộ tăng trưởng vào CR với giả định user đi ngang. CR vượt target (2,21% so với ≥2,0%) nhưng **user giảm -19,4% YoY** (kế hoạch: -1,1%). Phân rã khoảng thiếu so với kế hoạch:

| Hiệu ứng | Tác động |
|---|---|
| Hụt user | **-324,9M** |
| Vượt CR | +164,2M |
| ARPU thấp | -61,6M |

**87% phần hụt user đến từ Organic** (thiếu 19.429 so với target, Ads chỉ thiếu 2.506). Đây chính là "giả định lớn nhất" mà kế hoạch đã cảnh báo ở Rủi ro #3.

**3. Vì sao Organic không lên: hai campaign không vận hành.** Kế hoạch giao Đấu trường và Talkshow vai trò công cụ owned/organic, nhưng cả hai đều không chạy được:
- **Đấu trường chặng 1:**
  - 1.436 lượt thi (35,9% KPI tháng). NU trong campaign đạt 38% mục tiêu.
  - Minigame có 3/80 lượt tham gia.
  - 7/18 KOL huỷ job.
  - ROI mã KOL khoảng 0,3x (KPI ≥2,0x).
- **Talkshow 26/9 không diễn ra.**

Hệ quả là tháng có hình dạng ngược với kế hoạch:
- GĐ1 vượt target 117%, nhưng đây là nhờ đuôi biết điểm T8.
- GĐ2 chỉ đạt 81,6% và GĐ3 đạt 72,0%. Cả hai giai đoạn đều **đi ngang YoY** (+0,6% và +0,2%), tức có campaign cũng không tạo thêm doanh thu so với năm ngoái.

**4. Me/Re 18,02% thấp hơn kế hoạch, nhưng không phải thành tích.** ME chỉ giải ngân 73,2% kế hoạch. Phần không chi được nằm đúng ở các hạng mục kế hoạch trông vào để kéo doanh thu:

| Hạng mục | Giải ngân |
|---|---|
| Booking | 36,4% |
| Ads Non-Install | 41% |
| Branding | 0% |

Tiết kiệm chi phí và thiếu doanh thu có **cùng một nguyên nhân**. Phần Ads Install (giải ngân 95%) vẫn giữ hiệu quả tốt: Me/Re chỉ Ads giảm 1,45pp YoY.

**3 vấn đề ưu tiên T10** (chi tiết ở Mục C):
- 🔴🔴 **Organic giảm thật, lan rộng các thị trường lõi:**
  - ID -39,6%, TW -36,9%, US -36,4%, HK -36,0% YoY. Chỉ JP tăng.
  - Đây là bài toán discoverability (người tìm thấy app), không phải demand (CR vẫn tăng).
- 🔴 **Taiwan gãy đà:**
  - Đạt 70,3% target, thiếu 85,6M, chiếm **38,5% khoảng thiếu**.
  - Re -14,1% MoM, CPI Ads +28,0% MoM.
  - Mục tiêu chiến lược KR4 (doanh thu TW x2 vào Q4/2026) có rủi ro.
- 🔴 **Năng lực thực thi campaign và booking:**
  - Booking giải ngân 36,4%, ROI mã KOL ~0,3x.
  - Branding bằng 0 tháng thứ 2 liên tiếp.
  - Chặng 2–3 Đấu trường (T10) sẽ lặp lại kết quả này nếu không đổi cơ chế.

**3 điểm sáng:**
- **CR tăng ở hầu hết thị trường lõi:** JP +31,2%, TW +90,2%, HK +94,1% YoY. Người có nhu cầu thi vẫn mua. Lưu ý: một phần mức tăng là hiệu ứng chọn lọc do user giảm (xem B3).
- **Kỷ luật ở 3 thị trường đang sửa có kết quả:**
  - KR tắt Ads hoàn toàn mà vẫn đạt 113,7% target (+22,8% MoM). Đây là xác nhận rõ nhất rằng Ads KR T8 không tạo doanh thu.
  - VN đạt 100,1% target, CR tăng 1,40% → 1,61%.
  - TH đạt 112,2% target, không phát sinh booking.
- **Hiệu quả Ads cải thiện YoY:** ME Ads -5,2%, Me/Re chỉ Ads 13,66% → 12,21%. Phù hợp định vị Cash Cow của JLPT trong chiến lược (bảo vệ biên).

---

## B. Phân Tích Top-Down

### B1. Revenue

| Nguồn | T9/2025 | T9/2026 | YoY |
|---|---|---|---|
| IAP | 941,5M (65,0%) | 945,5M (61,5%) | +0,4% |
| Purchase Mobile | 240,3M (16,6%) | **454,3M (29,5%)** | **+89,1%** |
| Purchase Web | 212,9M (14,7%) | 85,0M (5,5%) | **-60,1%** |
| Admob | 54,5M (3,8%) | 52,8M (3,4%) | -3,0% |
| **Tổng** | **1.449,2M** | **1.537,6M** | **+6,1%** |

- **Doanh thu ngoài store** (Purchase Mobile + Web) chiếm 35,0% (T9/2025: 31,3%). Tốt cho biên lợi nhuận.
  - Purchase Web -60,1% vì T9/2025 có sự kiện web/affiliate outlier (đã nêu trong kế hoạch).
  - Purchase Mobile tăng gần gấp đôi.
- **Theo nền tảng:** iOS 895,3M (+25,3% YoY) · Android 557,3M (+6,8%) · Web 85,0M (-60,1%). **Tăng trưởng YoY tập trung ở iOS.**

**Phân rã ΔRe YoY (+88,4M)**, theo công thức Re = User × CR × ARPU:

| Hiệu ứng | Giá trị | Đọc số |
|---|---|---|
| User (122.422 → 98.665) | **-281,2M** | Mất ~384 đơn chỉ vì ít user hơn |
| CR (1,62% → 2,21%) | **+429,1M** | Động cơ duy nhất của tăng trưởng |
| ARPU (732K → 705K) | -59,5M | Sale sâu hơn, gói 3 tháng tăng |
| **Tổng** | **+88,4M** | |

**Phân rã khoảng thiếu so với kế hoạch (-222,2M)**, cơ sở kế hoạch: User 121.000 × CR 1,98% × ARPU 733K:

| Hiệu ứng | Giá trị |
|---|---|
| User (121.000 → 98.665) | **-324,9M** |
| CR (1,98% → 2,21%) | **+164,2M** |
| ARPU (733K → 705K) | -61,6M |
| **Tổng** | **-222,2M** |

### B1a. Breakdown theo thị trường

| Market | T9/2025 Re | T8/2026 Re | **T9/2026 Re** | Target | **% Target** | Δ vs Target | YoY | MoM | ME Ads | Booking thực tế | **Me/Re (Ads+Booking)** |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 🇯🇵 Japan | 386,3M | 395,3M | **433,3M** | 460,0M | **94,2%** 🟡 | -26,7 | +12,2% | +9,6% | 57,7M | 3,4M | 14,09% ✅ |
| 🇮🇩 Indonesia | 152,3M | 265,3M | **269,1M** | 325,0M | **82,8%** 🔴 | -55,9 | +76,6% | +1,4% | 36,7M | 2,4M | 14,51% ✅ |
| 🇹🇼 Taiwan | 170,2M | 235,7M | **202,4M** | 288,0M | **70,3%** 🔴🔴 | **-85,6** | +18,9% | **-14,1%** | 32,7M | 11,9M | **22,04%** 🟡 |
| 🇻🇳 Vietnam | 180,2M | 104,5M | **118,2M** | 118,0M | **100,1%** ✅ | +0,2 | -34,4%* | +13,1% | 19,4M | 2,6M | 18,55% ✅ |
| 🇺🇸 US | 141,7M | 131,3M | **101,5M** | 142,0M | **71,4%** 🔴 | -40,5 | -28,4% | -22,7% | 17,1M | 0 | 16,84% 🟡 |
| 🇭🇰 HK | 74,4M | 70,3M | **58,2M** | 82,0M | **71,0%** 🔴 | -23,8 | -21,7% | -17,2% | 1,3M | 0 | 2,16% |
| 🇹🇭 Thailand | 19,2M | 42,0M | **51,6M** | 46,0M | **112,2%** ✅ | +5,6 | +169,0% | +22,9% | 9,2M | 0 | 17,80% ✅ |
| 🇰🇷 Korea | 36,6M | 19,5M | **23,9M** | 21,0M | **113,7%** ✅ | +2,9 | -34,8%* | +22,8% | **0** | 4,4M** | 18,61% ✅ |
| Khác | 288,3M | 250,7M | **279,6M** | 277,8M | **100,6%** ✅ | +1,7 | -3,0% | +11,5% | 13,8M | 0,8M | 5,22% |
| **Tổng** | **1.449,2M** | **1.514,6M** | **1.537,6M** | **1.759,8M** | **87,37%** | **-222,2** | **+6,1%** | **+1,5%** | **187,7M** | **25,5M** | **13,86%** |

\* *Baseline T9/2025 của VN và KR là outlier (đã nêu trong kế hoạch T9). Hai thị trường này đọc theo MoM.*
\*\* *KR 4,4M là KOC chặng 2 Đấu trường (test mở free N4–N5, air 27/9). Chi tiết ở B1c.*

**Khoảng thiếu 222,2M dồn vào 5 thị trường** (tổng thiếu 232,5M, bù lại +10,4M):

| Thị trường | Thiếu | % khoảng thiếu | Vai trò trong kế hoạch |
|---|---|---|---|
| TW | 85,6M | **38,5%** | Scale |
| ID | 55,9M | 25,1% | Scale |
| US | 40,5M | 18,2% | Thăm dò |
| JP | 26,7M | 12,0% | Scale |
| HK | 23,8M | 10,7% | Scale (bet tỷ lệ thắng cao nhất) |

Ngược lại, **3 thị trường diện "fix" (VN, TH, KR) và nhóm Khác đều đạt hoặc vượt target.** Nhóm được kỳ vọng scale thì miss, nhóm được kỳ vọng sửa thì đạt.

**Ma trận chất lượng 6 thị trường chính (YoY):**

| Thị trường | Re | User | User Ads | User Organic | ME Ads | CPI Ads | ARPU | CR | Đọc số |
|---|---|---|---|---|---|---|---|---|---|
| **JP** | +12,2% | -20,1% | **-44,4%** | **+16,9%** ✅ | -19,0% | **+56,8%** 🔴 | +7,0% | +31,2% | Ads mua user rất đắt (CPI 8.433đ). Đối thủ "刷题怪" phủ keyword ASA (W37). Organic là điểm sáng duy nhất của nhóm lõi |
| **ID** | +76,6% | -17,8% | +5,7% | **-39,6%** 🔴 | **+56,0%** | **+46,5%** | +5,9% | +103,0% | Bơm thêm 56% ngân sách Ads chỉ giữ được lượng user Ads. MoM gần như đứng (+1,4%) |
| **TW** | +18,9% | **-32,4%** | -27,4% | **-36,9%** 🔴 | -1,5% | **+39,8%** | -7,5% | +90,2% | Phễu teo cả 2 đầu. CPI +28,0% MoM, creative Meta iOS bão hoà (CPI 30.216đ ở W39) |
| **US** | -28,4% | -31,2% | -24,7% | -36,4% | -44,9% | -24,1% | -8,7% | +13,9% | ME Ads vẫn cắt sâu. ARPU giảm do user dịch sang gói 3 tháng (W36) |
| **VN** | -34,4%* | -19,1% | -15,8% | -23,4% | -21,6% | -3,3% | +4,9% | -22,7%* | **MoM:** Re +13,1%, CR 1,40% → 1,61%. Lần đầu sau 3 tháng VN cải thiện cả CR lẫn ARPU |
| **HK** | -21,7% | **-56,1%** | **-86,5%** | -36,0% | **-87,2%** | -5,5% | -8,1% | +94,1% | Kế hoạch: Ads +47,7%. Thực tế: Ads -70% MoM (4,3M → 1,3M). **Thực thi đi ngược kế hoạch** |

### B1b. Revenue theo giai đoạn và theo tuần

| Giai đoạn | Ngày | Target Re | **Actual Re** | **% Re** | Δ M | T9/2025 cùng ngày | YoY | ME Actual | **Me/Re** | Me/Re chỉ Ads |
|---|---|---|---|---|---|---|---|---|---|---|
| **GĐ1 — Nối đà & Mở đăng ký** | 01–07/9 | 422,0M | **495,2M** | **117,3% ✅** | +73,2 | 411,3M | +20,4% | 64,5M | 13,03% | 9,91% |
| **GĐ2 — Đấu trường & Đăng ký cao điểm** | 08–21/9 | 827,0M | **674,6M** | **81,6% 🔴** | **-152,5** | 670,5M | **+0,6%** | 127,0M | 18,83% | 11,61% |
| **GĐ3 — Talkshow, chốt đăng ký** | 22–30/9 | 510,8M | **367,9M** | **72,0% 🔴** | **-142,9** | 367,3M | **+0,2%** | 85,6M | 23,26% | 16,40% |
| **TỔNG** | | **1.759,8M** | **1.537,6M** | **87,37%** | **-222,2** | 1.449,2M | +6,1% | **277,1M** | **18,02%** | 12,21% |

| Tuần (theo kế hoạch) | Ngày | Target | **Actual** | **%** | YoY | ME Plan | ME Actual | Me/Re plan | **Me/Re actual** |
|---|---|---|---|---|---|---|---|---|---|
| W36 | 01–07/9 | 422,0M | **495,2M** | **117,3%** ✅ | +20,4% | 73,5M | 64,5M | 17,42% | 13,03% |
| W37 | 08–14/9 | 466,0M | **342,1M** | **73,4%** 🔴 | **-6,5%** | 99,6M | 60,1M | 21,37% | 17,55% |
| W38 | 15–21/9 | 361,0M | **332,4M** | 92,1% 🟡 | +9,2% | 87,8M | 67,0M | 24,32% | 20,15% |
| W39 | 22–28/9 | 405,0M | **268,8M** | **66,4%** 🔴 | **-11,1%** | 92,8M | 66,5M | 22,91% | **24,74%** 🔴 |
| W40 | 29–30/9 | 105,8M | **99,1M** | 93,7% 🟡 | +52,2% | 24,9M | 19,1M | 23,56% | 19,26% |
| **TỔNG** | | **1.759,8M** | **1.537,6M** | **87,37%** | +6,1% | **378,6M** | **277,1M** | 21,52% | **18,02%** |

*Booking xếp theo ngày air trong file thực tế:*

| Tuần | Booking | Chi tiết |
|---|---|---|
| W36 | 0 | |
| W37 | 4,1M | 3 KOL ID + 1 KOL TW, air 14/9 |
| W38 | 15,6M | 7 KOL, air 15–16/9 |
| W39 | 4,4M | KR, air 27/9 |
| W40 | 1,3M | EN đợt 2, air 03/10 nhưng ghi vào chi phí T9 |

*Báo cáo tuần chia kỳ khác kế hoạch: W36 = 01–05/9, W37 = 06–12/9, W38 = 13–19/9, W39 = 20–26/9. Cộng dồn 4 tuần đạt khoảng 87,3% target tuần, khớp với kết quả tháng.*

**Đọc số:**
- **GĐ1 vượt là nhờ đuôi biết điểm T8**, không phải nhờ hoạt động T9.
  - Doanh thu 01/09 là 106,3M, 02/09 là 96,1M, nối tiếp đỉnh 27–31/8.
  - Toàn bộ +6,1% YoY của tháng nằm ở GĐ1.
- **Hai đỉnh "Đấu trường" (W37) và "Talkshow + sale" (W39) không xuất hiện.**
  - W37 -6,5% YoY: booking air trễ sang 14–16/9 thay vì 12–18/9 theo plan, nhiều KOL huỷ.
  - W39 là tuần tệ nhất, -11,1% YoY và Me/Re 24,74%. Các yếu tố trong tuần:
    - Sale 70% (25–26/9) diễn ra mà không có Talkshow đi kèm.
    - ASA mất ngân sách 20–21/9 trên 6 thị trường.
    - Ads Install bị dồn vào đúng tuần này (45,9M).
  - Báo cáo W39 ghi nhận tỷ lệ giữ doanh thu sau đỉnh W35 **rơi dốc hơn năm ngoái ở 6/8 thị trường** (TW 29,1% so với 68,6%; US 26,5% so với 68,0%).

**GATE 14/9 — đọc lại theo số thực tế:**
- Re luỹ kế W36–W37 là **837,3M** (94,3% của 888M). Me/Re luỹ kế là **14,88%** (ngưỡng ≤21,7%).
- Theo luật kế hoạch, kết quả này rơi vào nhánh **"không mở flex, dồn 24M evergreen sang ID/TW/HK"**.
- Báo cáo tuần không ghi lại quyết định gate.
- Thực tế HK lại bị **cắt** Ads, ngược với nhánh gate (Data Gap #4).

### B1c. Booking — thực tế vs kế hoạch

Nguồn: file "Thi thử tháng 9", tab "Chi phí booking T9" (chi phí) và tab "7. Booking" (đơn, doanh thu theo mã).

| Market | Plan T9 | **Thực tế T9** | **Utilization** | KPI | KOL air | Huỷ job | Đơn từ mã | Doanh thu mã |
|---|---|---|---|---|---|---|---|---|
| JP (EN + PH) | 23,0M | **3,4M** | **15%** 🔴 | ≥90% | aya_japan_iroha (16/9); miho (đợt 2, air 3/10) | mecchajapanese, johnreydesu | 1 | 0,79M |
| TW | 19,0M | **11,9M** | **63%** 🔴 | ≥85% | jun_sharejp, meime, touentoufu | seven7_japanese | 5 | 5,41M |
| ID | 12,5M | **2,4M** | **19%** 🔴 | ≥85% | ahgymartin, fuyuciii, al_ranggata, sucinmr | keisensei_guru, rahmatrandiii | 1 | 0,79M |
| VN | 9,0M | **2,6M** | **28%** 🔴 | ≥85% | tiengnhatcaca, datto3108 | maioicolen | 0 | 0 |
| MM + NE | 5,0M | **0,8M** | **16%** 🔴 | ≥90% | felixthewise2 (MM) | himani0824 (NE) | 0 | 0 |
| TH | 1,0M | **0** | 0% ✅ | cap cứng | — (kanoava chốt kịch bản 30/9 → T10) | — | — | — |
| KR | 0,5M | **4,4M** | 889% ⚠️ | cap cứng | sakurasensei_japanese (đợt 2, air 27/9) | — | — | — |
| **Tổng** | **70,0M** | **25,5M** | **36,4%** 🔴 | ≥85% | **12/15 video chặng 1** + 2 đợt 2 | **7** | **7** | **6,19M** |

*KOL PH honey_yongco (1,14M, air 16/9, KOL thay thế) có trong danh sách nhưng không nằm trong tổng H26. Nếu cộng vào, Booking T9 là 26,6M.*

**Đọc số:**
- **Booking chỉ giải ngân 36,4%**, dưới ngưỡng khủng hoảng (<70%) trong bảng early warning của kế hoạch.
  - Kế hoạch quy định khi đỏ thì chuyển phần dư sang Ads Non-Install.
  - Thực tế Non-Install cũng chỉ chi 41%, nên phần dư không được dùng.
- **Nguyên nhân là KOL huỷ job:** 7/18 KOL đợt 1 huỷ (bận đột xuất, tai nạn, không phản hồi, trung tâm không cho nhận booking). Team chỉ thay được 1 KOL nên video air chậm. Kết quả: 12/15 video (80%), 260,5K view (88,4% mục tiêu).
- **ROI Booking chặng 1 ≈ 0,3x** (6,19M doanh thu từ mã / ~20,9M chi đợt 1), so với KPI ≥2,0x.
  - 4 KOL không gắn mã hoặc chưa chạy ads được, nên chuyển đổi bị đo thiếu.
  - Dù vậy, khoảng cách tới KPI vẫn rất xa.
- **Hiệu quả theo loại KOL** (đánh giá của team trong file):
  - TW touentoufu (KOL vừa) tốt nhất: 4 đơn, 4,6M doanh thu từ 3,2M chi. Nên book lại.
  - TikTok VN và MM (tiengnhatcaca 85K view, felixthewise2 49,4K view): tác động rõ lên NU organic trong ngày air nhưng chưa ra đơn. Phù hợp vai trò branding.
  - KOL nhỏ trên IG cho lượt hiển thị gần bằng KOL vừa với giá thấp hơn nhiều.
- **KR 4,4M vượt cap evergreen 0,5M**, nhưng đây là booking chặng 2 Đấu trường.
  - Được phép theo gate liên thông: Me/Re KR W37 ≈ 0% vì đã tắt Ads.
  - Kế hoạch xếp khoản này vào ngân sách T10, nhưng file ghi vào chi phí T9 (Data Gap #1).
- **TH tuân thủ cap:** T9 không phát sinh booking.

---

### B2. User Acquisition

| Metric | T9/2025 | T8/2026 | **T9/2026** | MoM | YoY | Target |
|---|---|---|---|---|---|---|
| New User Tổng | 88.708 | 76.836 | **69.322** | -9,8% | **-21,9%** | ~87.000 |
| User Tổng | 122.422 | 107.415 | **98.665** | -8,1% | **-19,4%** | ~121.000 |
| User Ads | 49.246 | 45.362 | **43.094** | -5,0% | -12,5% | ~45.600 |
| User Organic | 73.176 | 62.053 | **55.571** | -10,4% | **-24,1%** | ~75.000 |
| ME Ads Install | 189,4M | 189,7M | **181,9M** | -4,1% | -3,9% | 191,5M |
| CPI Ads (VND) | 3.846 | 4.181 | **4.221** | +1,0% | +9,8% | ≤4.200 |
| Tỷ trọng Ads/Tổng | 40,2% | 42,2% | 43,7% | | | |

**Theo nền tảng:**
- Android 69.024 user, -23,5% YoY. Phần lớn user Android là ID, nơi Organic -39,6%. *Lưu ý: số Android 24–30/9 là số điền, nên con số thật có thể còn thấp hơn.*
- iOS 29.641 user, -7,8% YoY.

**Organic giảm là thật, không phải "hiệu ứng mẫu số":**
- **Fact:**
  - T8: organic -16,2% YoY, chủ yếu do paid tăng gấp đôi.
  - T9: **cả Ads (-12,5%) lẫn Organic (-24,1%) cùng giảm**, và organic giảm nhanh gấp đôi.
  - Organic giảm ở ID (-39,6%), TW (-36,9%), US (-36,4%), HK (-36,0%), VN (-23,4%), Khác (-20,8%). **Chỉ JP tăng (+16,9%).**
- **Inference:** Cửa sổ đăng ký JLPT T12 không tự tạo được organic search intent như kế hoạch giả định. Công cụ owned được kỳ vọng khuếch đại organic là Đấu trường, nhưng chỉ đạt 1.436 lượt thi và NU campaign bằng 38% mục tiêu. Có một tín hiệu tích cực: các video TikTok booking (VN, MM) làm NU organic tăng rõ trong ngày air. Kênh này đúng hướng nhưng quy mô quá nhỏ.
- **Hypothesis cần kiểm:**
  - (a) Mất ranking/SOV keyword trên store. Tool ranking hết hạn từ W38, nên **tháng này không có dữ liệu ranking**.
  - (b) Đối thủ phủ keyword (JP "刷题怪", W37).
  - (c) T9/2025 có trigger organic riêng (featuring/editorial) không lặp lại năm nay.

**CPI Ads tăng ở các thị trường lớn:**

| Thị trường | CPI Ads T9 | MoM | YoY |
|---|---|---|---|
| JP | 8.433đ | +4,3% | +56,8% |
| ID | 1.430đ | **+19,6%** | +46,5% |
| TW | 13.351đ | **+28,0%** | +39,8% |
| VN | 3.597đ | +15,0% | -3,3% |

- Gate CPI JP (±0% YoY) và gate CAC ID (≤ mức T8) đều **đỏ**.
- CPI tổng chỉ +1,0% MoM, vì Ads dịch sang nhóm Khác (User Ads Khác +114,5% YoY sau khi test EU/Canada).

---

### B3. Conversion Rate

| Metric | T9/2025 | T8/2026 | **T9/2026** | YoY |
|---|---|---|---|---|
| %CR Tổng | 1,62% | 1,97% | **2,21%** | **+0,59pp ✅** |
| %CR NU | 2,23% | 2,76% | **3,15%** | **+0,92pp ✅** |
| Số Đơn | 1.979 | 2.120 | **2.181** | **+10,2%** |
| ARPU (K) | 732 | 714 | **705** | -3,7% |
| ARPPU (K) | 705 | 692 | **681** | -3,4% |

**CR theo nền tảng:** iOS 3,99% (2025: 2,90%) · Android 1,30% (2025: 0,85%).

**CR theo thị trường (T9/2026 · T9/2025):**

| HK | TW | US | JP | KR | TH | VN | ID |
|---|---|---|---|---|---|---|---|
| 8,90% · 4,59% | 5,63% · 2,96% | 4,88% · 4,28% | 2,95% · 2,25% | 2,48% · 1,91% | 2,22% · 1,53% | 1,61% · 2,08% | 1,47% · 0,72% |

- **Inference: CR tăng mạnh nhất ở những thị trường mất user nhiều nhất** (HK, TW, ID). Một phần mức tăng là **hiệu ứng chọn lọc**: ít user hơn thì chỉ còn tệp intent cao (đã đăng ký thi, user cũ quay lại). Nghĩa là CR và User không độc lập. Không thể kỳ vọng giữ CR 2,21% nếu user hồi phục về mức kế hoạch.
- **Độ nhạy với số điền:** Nếu user Android thật 24–30/9 thấp hơn ngày 23/9, CR thật sẽ cao hơn 2,21% một chút. Chiều kết luận không đổi.

### B3b. Cơ cấu gói SKU

Nguồn: IAP & Transfer, Power BI, VND, toàn cầu.

| Nhóm gói | T9/2025 Re (share) | T9/2025 Đơn | T8/2026 Đơn | **T9/2026 Re (share)** | **T9/2026 Đơn** | Δ Đơn YoY |
|---|---|---|---|---|---|---|
| **Premium 1 năm** | 770,5M (55,2%) | 1.142 | 1.571 | **938,6M (63,2%)** | **1.465** | **+28,3% ✅** |
| Premium vĩnh viễn | 319,4M (22,9%) | 148 | 167 | 301,9M (20,3%) | 151 | +2,0% |
| **Premium 3 tháng** | 268,4M (19,2%) | 583 | 277 | **213,2M (14,4%)** | **448** | -23,2% (MoM **+61,7%**) |
| JFT-Basic (1Y + Lifetime) | 22,1M (1,6%) | 74 | 95 | 24,3M (1,6%) | **105** | **+41,9%** |
| Premium 6 tháng | 12,0M | 24 | 4 | 4,5M | 9 | -62,5% |
| Combo + đề dự đoán | 0,2M | 3 | 5 | 2,3M | 3 | — |
| **TỔNG (IAP + Transfer)** | **1.394,7M** | **1.979** | **2.120** | **1.484,8M** | **2.181** | **+10,2%** |

| Mức sale (share Re) | T9/2025 | T8/2026 | **T9/2026** |
|---|---|---|---|
| Giá gốc | 33,2% | 33,4% | **36,7%** |
| Sale 10% | 12,7% | 6,8% | 9,6% |
| Sale 50% | 28,6% | 21,2% | 19,9% |
| Sale 70% | 22,9% | 23,1% | **27,2%** |
| Sale 90% | 1,8% | 15,4% | 6,2% |
| **Sale 70 + 90** | **24,7%** | **38,5%** | **33,4%** |
| Auto-renew (% đơn) | 15,5% | 9,9% | **8,1%** 🔴 |

**Ba dịch chuyển:**
1. **Premium 1 năm tiếp tục là động cơ chính** (+28,3% đơn YoY). Sale 70% 1 năm là SKU tăng mạnh nhất (402 đơn so với 269).
2. **Gói 3 tháng hồi mạnh MoM** (277 → 448 đơn), kéo ARPU xuống. Phù hợp hành vi "mua ngắn hạn cho kỳ thi T12".
3. **Auto-renew tiếp tục co lại** (15,5% → 8,1% số đơn). Đây là rủi ro LTV dài hạn.

Combo + đề dự đoán vẫn ở mức ~0 (3 đơn), đúng kế hoạch T9 (chờ bung T10–T11).

---

### B4. Marketing Efficiency — ME Structure

| Hạng mục | Plan T9 | **Actual T9** | % | Ghi chú |
|---|---|---|---|---|
| ME Ads Install | 191,5M | **181,9M** | 95,0% | |
| ME Ads Non-Install (retarget) | 14,0M | **5,8M** | **41,3% 🔴** | Retarget tệp nộp chứng chỉ chưa triển khai đủ |
| ME Booking | 70,0M | **25,5M** | **36,4% 🔴** | File thực tế. Xem B1c |
| ME Branding | 15,7M | **0** | **0% 🔴** | Talkshow không diễn ra. Tháng thứ 2 liên tiếp = 0 |
| ME Tool *(fix cứng)* | 5,0M | **0** | 0% | Chưa hạch toán trên Power BI |
| Lương NS *(fix cứng)* | 60,0M | **50,0M** | 83,3% | |
| Thuế | 22,4M | **13,9M** | 62,2% | |
| **TỔNG** | **378,6M** | **277,1M** | **73,2%** | |
| **Me/Re** | 21,52% | **18,02%** | -3,50pp | |

**Đọc số:**
- Ads Install giải ngân 95%, sát kế hoạch. Me/Re chỉ Ads 12,21% tốt hơn cùng kỳ (13,66%) nhưng cao hơn kế hoạch (11,68%), vì doanh thu thiếu.
- Trong 101,5M chưa giải ngân, **73,4M (72%) nằm ở các hạng mục owned/campaign**: Booking 44,5M, Branding 15,7M, Non-Install 8,2M, Tool 5,0M. Đây đúng là những khoản kế hoạch dùng để kéo doanh thu GĐ2–GĐ3. Phần còn lại là Lương NS (10,0M), Ads Install (9,6M) và Thuế (8,5M).
- **Me/Re 18,02% phản ánh "không chi được", không phải "chi hiệu quả".** Cần đọc cùng B6.

---

### B5. Retention / Chất lượng đơn

| Metric | T9/2025 | T8/2026 | **T9/2026** | Target |
|---|---|---|---|---|
| Refund Rate (đơn) | 1,061% | 0,566% | **1,330%** 🔴 | <0,7% |
| Refund Rev | -14,3M | -7,6M | **-16,0M** | |
| Renew User / Đơn | 24,41% | 26,23% | **24,53%** | ≥26,0% |
| Renew Rev | 284,0M | 334,2M | 323,5M | |
| Free-trial | 2.413 | 181 | 558 | |

- **Fact:** Refund Rate tăng hơn gấp đôi MoM (12 → 29 đơn), cao hơn cả T9/2025.
- **Hypothesis:** Liên quan đến lịch sale dày (W37–W38 mỗi tuần có "1 ngày 70% + 1 ngày 90%"). User mua theo sale rồi hoàn, hoặc mua trùng gói. Nếu đúng, kết luận T8 "sale sâu không hại chất lượng đơn" không còn đứng được (Data Gap #3).

---

### B6. Kết quả 2 campaign T9

| Campaign | KPI | Target kế hoạch tháng | Target file campaign | **Actual** | Đánh giá |
|---|---|---|---|---|---|
| **Đấu trường chặng 1** | Lượt tham gia thi thử | ≥4.000 | 1.000 | **1.436** | 35,9% KPI tháng · 143,6% KPI campaign 🟡 |
| | NU trong campaign | — | 51.768 | **19.755** | **38%** 🔴 |
| | Video booking | 15 KOC air 12–18/9 | 15 | **12** (air 14–16/9) | 80% 🟡 · 7 KOL huỷ, 1 KOL thay |
| | View booking | — | 294,7K | **260,5K** | 88,4% 🟡 |
| | Đơn / doanh thu từ mã KOL | ROI ≥2,0x | — | **7 đơn / 6,19M** | ROI ~0,3x 🔴 |
| | Minigame | ≥100 | 80 | **3** | **3,75%** 🔴 |
| | Owned media (đến 22/9) | — | 8 bài/thị trường | 7 bài/thị trường · reach VN 210,9K, TW 93,0K | Bài campaign reach thấp hơn bài thường |
| **Talkshow WaGoMu (26/9)** | Đăng ký / tham gia | ≥150 / ≥70 | — | **Không diễn ra.** Đến 29/9 đối tác mới họp phản hồi | 🔴 |
| | Branding giải ngân | ≥90% | — | **0%** | 🔴 |
| Revenue attributed 2 campaign | | ≥802,7M | — | Chỉ đo được 6,19M từ mã KOL | — |

**Tự đánh giá của team** (tab "Tổng kết camp"):
- Số bài để chạy ads ít. Bài cơ cấu giải thưởng không được air vì cơ chế trận 1 fail.
- Thumbnail bài thể lệ chưa có điểm thu hút. Thông điệp truyền thông chưa đủ mạnh.
- Bài bổ trợ có lúc quên lên lịch.
- Minigame quá nhiều bước chuyển giữa in-app và out-app.

**Lưu ý về target:** File campaign đặt 1.000 lượt thi, còn kế hoạch tháng (đã chốt với BO) đặt ≥4.000, lệch nhau 4 lần. Chặng 2 cần thống nhất một con số.

**Inference:**
- Đấu trường hỏng ở **phễu tham gia và độ tin cậy của booking**, không phải ở ý tưởng.
- Bằng chứng: lượt thi trong app vượt mục tiêu của chính campaign, nhưng mọi bước nằm ngoài app đều sụp (minigame, booking, social ads).
- Từ góc học viên (khung CMO EdTech): người vừa đăng ký thi T12 cần **một bài thi thử đáng tin, làm ngay trong app, có điểm ngay**. Họ không cần comment điểm lên fanpage để nhận quà.

---

## C. Vấn Đề Cần Xử Lý

| # | Vấn đề | Mức độ | Metric cốt lõi | Ảnh hưởng ước tính |
|---|---|---|---|---|
| 1 | **Organic giảm -24,1% YoY**, lan rộng ID/TW/US/HK/VN. Không có dữ liệu ranking (tool hết hạn) | 🔴🔴 Critical | User Organic 55.571 so với target 75.000 (74,1%) | ~-283M so với kế hoạch (87% phần hụt user) |
| 2 | **Taiwan gãy đà:** -14,1% MoM, user -32,4% YoY, CPI +28% MoM, creative Meta iOS bão hoà. Me/Re (Ads+Booking) 22,04%, cao nhất nhóm lõi | 🔴 High | Re 70,3% target, thiếu 85,6M | 38,5% khoảng thiếu · rủi ro KR4 chiến lược |
| 3 | **Thực thi campaign và booking:** Booking giải ngân 36,4% (JP 15%, ID 19%, VN 28%), 7/18 KOL huỷ, ROI mã KOL ~0,3x, minigame 3/80, Talkshow không diễn ra, Branding 0 tháng thứ 2 | 🔴 High | GĐ2 + GĐ3 chỉ +0,4% YoY | -295,4M so với target GĐ2 + GĐ3 |
| 4 | **ID tăng tiền, không tăng doanh thu:** ME Ads +56% YoY, CPI +19,6% MoM, Organic -39,6%, Re +1,4% MoM | 🟡 Medium-High | Gate CAC ID đỏ | Thiếu 55,9M target |
| 5 | **HK và US thực thi ngược kế hoạch:** HK được kế hoạch scale Ads +47,7% nhưng thực tế cắt -70% MoM. US -22,7% MoM | 🟡 Medium-High | HK 71,0%, US 71,4% target | Thiếu 64,3M |
| 6 | **Chất lượng đơn xấu đi:** Refund Rate 1,33% (gấp 2,3 lần T8), auto-renew còn 8,1% đơn | 🟡 Medium | Refund Rev -16,0M · Renew ratio 24,53% | Rủi ro LTV và đánh giá store |
| 7 | **Vận hành Ads gián đoạn:** ASA mất ngân sách 20–21/9 (6 thị trường), JP mất SOV ngay sau khi lấy lại (W38), Non-Install chỉ chi 41% | 🟡 Medium | W39 Me/Re 24,74% | Trùng tuần doanh thu thấp nhất tháng |

---

## D. Phân Tích Fact / Inference / Hypothesis

**Vấn đề #1 — Organic giảm: do thị trường hay do vận hành?**
- **Fact:** Organic -24,1% YoY, chỉ JP tăng (+16,9%). TW NU Organic -60% (W39). Tool ranking hết hạn từ W38.
- **Inference:** Nếu demand JLPT giảm thì CR cũng phải giảm. Thực tế CR tăng ở mọi nơi trừ VN. Nghĩa là **người cần mua vẫn mua**, chỉ là **ít người tìm thấy app hơn**. Vấn đề nằm ở discoverability (ASO, SOV keyword, social, booking), không phải demand.
- **Hypothesis:**
  - (a) Ranking keyword JLPT chính tại ID/TW giảm.
  - (b) Social organic yếu: W37 reels VN ~1k view, unfollow cao.
  - (c) T9/2025 có featuring/editorial không lặp lại.

**Vấn đề #2 — Taiwan: vì sao từ +70,7% YoY (T8) xuống +18,9% (T9)?**
- **Fact:**
  - User TW -30,8% MoM, CPI +28,0% MoM.
  - Booking TW 11,9M (lớn nhất hệ thống) mang về 5 đơn / 5,41M từ mã, ROI ~0,45x. Riêng touentoufu tốt (4 đơn / 4,6M).
  - W39: Meta TW iOS CPI 30.216đ. TW Android mở Meta cho doanh thu +122,3%. TW chỉ giữ 29,1% doanh thu đỉnh W35 (2025: 68,6%).
- **Inference:** T8 TW tăng nhờ mùa biết điểm và AFF. Sang T9 không có trigger mới, creative Meta iOS bão hoà, và booking chỉ có 1/3 KOL chuyển đổi tốt.
- **Hypothesis:** AFF TW chiếm 60–70% tổng AFF (rủi ro tập trung đã nêu trong kế hoạch). Nếu vài partner lớn ngừng đẩy sau mùa biết điểm, doanh thu TW sẽ rơi đúng như quan sát.

**Vấn đề #3 — Campaign: hỏng ở ý tưởng hay ở thực thi?**
- **Fact:**
  - Lượt thi 1.436, vượt target campaign 1.000.
  - Minigame 3/80. 7/18 KOL huỷ. ROI mã KOL ~0,3x.
  - Talkshow không diễn ra. Branding 0đ.
- **Inference:** Phần nằm trong app chạy được. Phần phụ thuộc bên ngoài (KOL, đối tác WaGoMu, minigame out-app) đều hỏng. Lỗi Branding 0đ của T8 lặp lại, dù T9 đã cố khoá bằng "cam kết với đối tác bên ngoài".
- **Hypothesis:** Bỏ minigame out-app, đẩy bài thi thử thẳng vào noti/banner cho tệp đã đăng ký thi, và chốt KOL kèm phương án dự phòng trước release. Khi đó lượt thi chặng 2 sẽ tăng mạnh. Đo lượt thi/ngày để kiểm chứng.

**Vấn đề #5 — HK: vì sao thực thi ngược kế hoạch?**
- **Fact:**
  - Kế hoạch ghi HK Ads 6,5M, gọi là "bet có tỷ lệ thắng cao nhất tháng". Thực tế ME Ads HK 1,3M.
  - W39: "HK: Ads giảm 85,5% từ đầu T8".
  - HK CR 8,90% (cao nhất hệ thống) nhưng user -56,1% YoY.
- **Inference:** HK đang thiếu user, không thiếu khả năng convert. Mỗi user thêm có xác suất mua cao nhất hệ thống.
- **Hypothesis:** Ads HK bị cắt do vấn đề vận hành (mất ngân sách ASA, tài khoản), không phải quyết định chủ đích.

---

## E. Hướng Xử Lý Ưu Tiên T10/2026

| # | Action | Owner | KPI target | Expected impact | Deadline |
|---|---|---|---|---|---|
| 1 | **Chẩn đoán và khôi phục Organic:** gia hạn tool ranking ngay, ASO audit ID/TW/HK (keyword JLPT chính, SOV so với "刷题怪" và đối thủ local), khắc phục NU Organic iOS. Nhân rộng booking TikTok vai trò branding (VN, MM đã chứng minh kéo NU organic ngày air) | Marketing (ASO + Social) | User Organic T10 ≥ T10/2025 -10% | Mỗi +10% organic (~5.600 user) ≈ +87M Re | Audit xong 10/10 |
| 2 | **Sửa cơ chế Đấu trường chặng 2–3:** bỏ minigame out-app; đẩy thi thử in-app qua noti/banner cho tệp đã nộp chứng chỉ + đã đăng ký thi; chốt KOL và quay xong trước release, mỗi thị trường có 1 KOL dự phòng; 100% KOL gắn mã AFF; thống nhất 1 target lượt thi | Marketing + Product | Chặng 2 ≥2.000 lượt thi; Booking utilization ≥85%; ROI mã KOL ≥1,0x | Kích hoạt trục owned/organic cho mùa ôn T10–T11 | Chặng 2: 02–08/10 · Chặng 3: 23–29/10 |
| 3 | **Taiwan recovery:** làm mới creative Meta iOS; mở rộng Meta Android TW (+122% doanh thu W39); booking TW ưu tiên book lại KOL chuyển đổi tốt (touentoufu) thay vì KOL vừa giá cao; onboard AFF ngoài nhóm partner lớn | Marketing (Digital + Booking TW) | CPI Ads TW ≤ mức T8 (10.428đ); Re T10 ≥ T9 +15% | Giữ KR4 chiến lược (TW x2 Q4) | Creative mới 07/10 |
| 4 | **Khôi phục Ads HK + chốt định mức ID:** HK mở lại Ads ≥6,5M/tháng, gate Me/Re ≤10%; ID freeze tăng spend đến khi CPI ≤1.200đ, chuyển phần tiết kiệm sang retarget tệp intent (Non-Install) | Marketing (Digital) | HK user T10 ≥ T8; ID CPI ≤1.200đ | HK: mỗi 1.000 user ≈ 75M Re (CR 8,9%, ARPU 844K) | 05/10 |
| 5 | **Bung Combo Premium + đề dự đoán cho mùa ôn T10–T11** gắn với Đấu trường. Đồng thời Product rà Refund theo SKU sale 70/90 trước khi lặp lại lịch sale dày | Product + Marketing | Combo ≥10% share Re T10 (baseline T7: 15,5%); Refund <0,7% | Baseline T7: +228M/tháng | Combo live trước 15/10 |

*KR, TH, VN giữ nguyên mô hình T9 (đều đạt target). KR giữ ME Ads = 0, chỉ đo kết quả KOC test N4–N5 đã air 27/9 trước khi book thêm.*

---

## F. Data Gaps

| # | Data cần | Lý do | Ai cung cấp |
|---|---|---|---|
| 1 | **Chuẩn hoá file chi phí booking:** (a) cộng KOL PH honey_yongco (1,14M) vào tổng; (b) xác định đợt 2 (KR 4,4M, EN 1,3M) tính vào T9 hay T10 theo kế hoạch | Booking T9 đang là 25,5M; nếu điều chỉnh có thể thành 20,9–26,6M, và Me/Re thay đổi tương ứng | Marketing (Booking) |
| 2 | **User Android 24–30/9 và iOS 30/9 thật**, khi Power BI cập nhật | Báo cáo đang dùng số điền. Cần chạy lại CR và Organic | Data / BI |
| 3 | **Refund T9 theo SKU/kênh/thị trường** | Refund 1,33% (gấp 2,3 lần T8). Cần biết có phải do sale 90% không | Product |
| 4 | **Quyết định GATE 14/9 và lý do cắt Ads HK** | Báo cáo tuần không ghi lại. HK đi ngược kế hoạch | Marketing (Strategy + Digital) |
| 5 | **Ranking keyword và SOV ID/TW/HK, T8–T9** | Tool ranking hết hạn từ W38. Không chẩn đoán được organic | Marketing (ASO) |
| 6 | **AFF-attributed revenue theo partner (đặc biệt TW)** | Tháng thứ 3 liên tiếp thiếu. Không đọc được ROI AFF và gate Tranche A | Marketing (Booking/Digital) |
| 7 | **Đấu trường chặng 1: unique user và chuyển đổi Premium** của người thi | Mới có tổng lượt thi (1.436). Chưa biết campaign tạo ra bao nhiêu đơn | Product |

---

## Related Documents
- Tháng trước: [[2026-08-marketing-migii-jlpt]]
- Weekly reports: [[2026-W36-migii-jlpt]] · [[2026-W37-migii-jlpt]] · [[2026-W38-migii-jlpt]] · [[2026-W39-migii-jlpt]]
- Kế hoạch tháng: [[2026-09-marketing-migii-jlpt]] (operations/monthly/marketing/migii-jlpt/)
- Data Power BI: [[2026-09-migii-jlpt-powerbi-tong-converted]]
- Kế hoạch quý: [[2026-Q3-JLPT-marketing]]
- Chiến lược: [[STRATEGY_4M_2026-2028]] (JLPT Cash Cow · KR4 Dominance TW)
