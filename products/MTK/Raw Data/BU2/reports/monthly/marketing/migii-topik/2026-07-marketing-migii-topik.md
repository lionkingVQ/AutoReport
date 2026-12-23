# BÁO CÁO KINH DOANH THÁNG 7/2026 — MIGII TOPIK

**Kỳ báo cáo**: 01/07–31/07/2026 (31 ngày)
**So sánh**: T6/2026 (MoM) · T7/2025 (YoY) · Kế hoạch T7/2026 (vs Plan)
**Nguồn**: `migii topik_tổng_2026.xlsx` (daily, T7/2026) · `migii topik_quốc gia_2026.xlsx` (theo quốc gia, T7/2026) · `migii topik_quốc gia_2025.xlsx` (theo quốc gia, T7/2025) · Weekly Reports W27–W30 (`reports/weekly/2026/`) · Kế hoạch T7 (`operations/quarterly/marketing/migii-topik/2026-Q3-TOPIK-marketing.md`, cột Tháng 7) · T6/2026 report (`reports/monthly/marketing/migii-topik/2026-06-marketing-migii-topik.md`) · Data converted: `data/operational/marketing/2026/2026-07-migii-topik-*-converted.md`

**Ghi chú phương pháp (theo yêu cầu cụ thể):**

1. **Lương NS T7/2025 thiếu hoàn toàn trong file** (mọi quốc gia đều None) → ước tính = 80% × Lương NS T7/2026 thực tế (34.999.992 VNĐ, lấy từ file tổng hàng ngày) = **27.999.994 VNĐ (~28,0M)**. Mọi chỉ số phái sinh từ T7/2025 (ME Tổng, Me/Re, CPI Tổng, CAC, LTV/CAC) trong báo cáo này đã được tính lại với con số ước tính này.
2. **User Tổng/New User/Returning/User Ads/User Organic ngày 30/07 và 31/07 (T7/2026) bị thiếu dữ liệu** — giảm đột ngột 45-50% so với baseline ổn định cả tháng (~1.000-1.400/ngày), trong khi FO (First Open) 2 ngày này vẫn bình thường (982 và 929, cùng nhịp giảm nhẹ tự nhiên như các ngày trước) → xác nhận đây là lỗi ghi nhận, không phải suy giảm thực. Đã sửa: lấy **User Tổng/New/Returning/Ads/Organic của 30/07 và 31/07 = đúng bằng số của 29/07** (1.052 / 792 / 260 / 227 / 825), sau đó **tính lại** %CR_Tổng, %CR_NU, CPI Tổng, CPI Ads cho 2 ngày này và cho toàn bộ tổng tháng, rồi mới đem ra so sánh MoM/YoY/vs Target. Số liệu gốc (chưa sửa) được giữ nguyên trong file converted để bảo toàn nguồn.
3. Toàn bộ so sánh trong báo cáo dùng số **đã sửa**. Ảnh hưởng của việc sửa: User Tổng tháng tăng từ 34.985 (gốc) → **35.971** (đã sửa), %CR_Tổng giảm nhẹ từ 1,42% → **1,38%**, CPI Tổng giảm từ 4.455 → **4.333** VNĐ/install. Đáng chú ý: nếu dùng số gốc chưa sửa, User Tổng T7/2026 sẽ bị đọc nhầm là **giảm YoY** (-2,5%) trong khi thực tế **tăng nhẹ** (+0,2%) — sửa lỗi này đổi chiều kết luận về xu hướng user.

---

## A. EXECUTIVE SUMMARY

- **Revenue T7/2026: 376,9M** — **giảm -8,0% MoM** (T6: 409,7M) nhưng **tăng +3,4% YoY** (T7/2025: 364,7M). **Miss target nghiêm trọng: chỉ đạt 72,2%** (target 521,7M) — mức miss lớn nhất kể từ đầu Q3.
- **Nguyên nhân số 1: Hàn Quốc miss thảm hại mục tiêu peak-season**. Action ưu tiên #1 của báo cáo T6 là "Scale budget KR tối đa cho TOPIK 107, KR Revenue ≥200M/T7" — thực tế KR chỉ đạt **39,9M (20% target)**, thậm chí còn **giảm -13,9% MoM** dù đang vào đúng mùa thi (05/7). Đây không phải vấn đề hiệu quả (ROAS KR vẫn ~1,65x) mà là vấn đề **quy mô đầu tư chưa đủ tương xứng với kỳ vọng**.
- **Việt Nam tiếp tục là điểm nghẽn cấu trúc**: VN giảm **-24,4% YoY** (220,9M vs 292,3M) — miss target 340M chỉ đạt 65,0%. CR VN vẫn ở 1,41% (target ≥2,0% từ tháng 6 chưa đạt) — vấn đề Payment Fail/sale messaging nêu từ T6 **chưa có bằng chứng đã khắc phục**.
- **Điểm sáng thực sự**: (1) User Organic +40,9% YoY (19.376 vs 13.755) — tăng trưởng organic bền vững tiếp diễn từ T6; (2) Taiwan vẫn giữ vùng 51M (đạt 127,5% target, dù giảm so với đỉnh viral T6); (3) Thailand tăng đều 4 tuần liên tiếp (1,53M→2,85M→2,77M→3,21M) nhờ lịch booking đều đặn; (4) Profit T7 = 221,1M vẫn **+19,3% YoY** dù giảm MoM.
- **Vấn đề đáng lo nhất về hiệu quả**: Me/Re = **41,35%** — tệ hơn nhiều so với target 25,2% (miss +16,2pp) và tệ hơn T6 (33,45%, +7,9pp) — chủ yếu do ME Booking tăng vọt từ 0,9M (T6) lên **12,6M** (T7, xây dựng network AFF/KOC theo kế hoạch Q3) cộng với Revenue giảm MoM.
- **Action số 1 T8**: Đánh giá lại nghiêm túc tại sao KR không scale được dù có ROAS tốt — có thể là vấn đề ngân sách/quyết định, không phải thị trường. Đồng thời phải xác nhận CR VN đã được Product/Tech xử lý — đây là data gap tồn đọng 2 tháng liên tiếp.

---

## B. KẾT QUẢ KPI TỔNG THÁNG

### B1. Revenue

| Metric | T7/2026 | T6/2026 | MoM | T7/2025 | YoY | Target T7 | vs Target |
|--------|---------|---------|-----|---------|-----|-----------|-----------|
| **Revenue tổng** | **376,9M** | **409,7M** | **-8,0%** 🔴 | **364,7M** | **+3,4%** ✅ | **521,7M** | **72,2%** 🔴 |
| IAP | 125,8M | 165,7M | -24,1% 🔴 | 64,2M | +96,0% ✅ | — | — |
| Admob | 10,7M | 12,2M | -12,3% | 8,4M | +27,7% ✅ | — | — |
| Purchase Mobile | 205,0M | 187,2M | +9,5% ✅ | 233,0M | -12,0% | — | — |
| Purchase Web | 35,5M | 44,6M | -20,4% 🔴 | 59,1M | -39,9% 🔴 | — | — |
| **Profit (Re–ME)** | **221,1M** | **272,7M** | **-18,9%** 🔴 | **185,3M** | **+19,3%** ✅ | — | — |

**Revenue bridge MoM (T6→T7), theo công thức Revenue = User × CR × ARPU:**

| Driver | Impact (ước tính) | Diễn giải |
|--------|--------|-----------|
| ΔUser giảm (-1.284 users) | **-14,1M** | User Tổng giảm nhẹ MoM |
| ΔCR giảm (1,54%→1,38%) | **-40,6M** | **Driver chính** — CR giảm liên tục 4 tuần (1,85%→1,43%→1,25%→1,24%→1,29%) |
| ΔARPU tăng (~714K→758K) | **+22,2M** | ARPU cải thiện nhẹ, bù lại một phần |
| **Net** | **~-32,5M** (thực tế -32,8M) | |

> *ARPU T6 (~714K) là số suy ngược từ CR% làm tròn 2 chữ số công bố trong báo cáo T6 (không có Số đơn T6 tường minh) — sai số nhỏ chấp nhận được cho mục đích decomposition.*

**Revenue bridge YoY (T7/2025→T7/2026):**

| Driver | Impact (ước tính) | Diễn giải |
|--------|--------|-----------|
| ΔUser tăng nhẹ (+77 users) | **+0,8M** | User Tổng gần như đi ngang YoY |
| ΔCR tăng (1,25%→1,38%) | **+40,0M** | **Driver chính tăng trưởng** — chất lượng chuyển đổi cải thiện thực sự YoY |
| ΔARPU giảm (816K→758K) | **-28,5M** | Mix dịch chuyển sang thị trường ARPU thấp hơn (TW/TH/KR) kéo ARPU xuống |
| **Net** | **~+12,3M** (thực tế +12,2M) | |

> **Insight quan trọng**: Revenue tăng YoY không phải nhờ có thêm user (User Tổng gần như đi ngang, +0,2%) mà nhờ **CR cải thiện thực chất** (+0,14pp YoY) — bất chấp ARPU bị kéo xuống bởi mix thị trường mới. Đây là tín hiệu tích cực về chất lượng chuyển đổi dài hạn, khác với lo ngại "CR giảm do mix" từng nêu ở báo cáo T6.

---

### B2. User Acquisition

| Metric | T7/2026 | T6/2026 | MoM | T7/2025 | YoY | Target T7 | vs Target |
|--------|---------|---------|-----|---------|-----|-----------|-----------|
| **User Tổng** | **35.971** | **37.255** | **-3,4%** | **35.894** | **+0,2%** | **33.242** | **108,2%** ✅ |
| New User | 27.241 | 29.603 | -8,0% | 26.926 | +1,2% | — | — |
| Returning User | 8.730 | 7.652 | +14,1% ✅ | 8.968 | -2,7% | — | — |
| **User Ads** | **16.595** | **17.018** | **-2,5%** | **22.139** | **-25,0%** 🔴 | **15.481** | **107,2%** ✅ |
| **User Organic** | **19.376** | **20.237** | **-4,3%** | **13.755** | **+40,9%** ✅✅ | **17.761** | **109,1%** ✅ |
| CPI Ads | 5.827 | 5.382 | +8,3% 🔴 | 3.393 | +71,7% 🔴 | 4.783 | 121,8% 🔴 |

**Điểm nổi bật**: User Organic +40,9% YoY tiếp nối đà tăng trưởng organic mạnh của T6 (+87,0% YoY) dù tốc độ có chậm lại — vẫn vượt target T7 (17.761) ở mức 109,1%. Ngược lại, User Ads giảm sâu -25,0% YoY dù CPI Ads đã tăng +71,7% YoY (chi nhiều hơn nhưng thu về ít user hơn) — dấu hiệu rõ ràng của **CPI leo thang trên diện rộng** (VN, KR, TH đều được weekly reports ghi nhận CPI tăng liên tục trong T7) chứ không phải một thị trường đơn lẻ.

**Bằng chứng từ weekly reports (Fact, không phải suy diễn):**
- W27 (28/6-4/7): "TSQC TikTok VN đã bão hoà"; "CPI tại Hàn vẫn đang tiếp tục tăng ở các nền tảng quảng cáo"
- W28 (5/7-11/7): "Doanh thu Android KR giảm mạnh (từ 4,87M xuống 920K)"
- W29 (12/7-18/7): "Acquisition KR: thay đổi TSQC mới nhưng vẫn không tối ưu được CPI (CTR giảm); ASA vẫn có xu hướng tăng CPI"
- W30 (19/7-25/7): "NU Ads VN giảm do CPI TikTok tăng, TSQC không có nguồn lực bổ sung test thường xuyên"; "KR: CPI ads cao, FO/NU tăng ngày CPI cao nhưng doanh thu không có nhiều tác động"

**Inference**: CPI tăng đồng loạt ở nhiều thị trường trong khi creative/TSQC không được refresh đủ nhanh (VN: "TSQC mới đợt T6 không đem lại hiệu quả"; KR: "TSQC không còn hiệu quả nhưng thiếu nguồn lực test") → đây là vấn đề **năng lực sản xuất creative**, không chỉ là cạnh tranh thị trường.

---

### B3. Conversion Rate

| Metric | T7/2026 (đã sửa) | T6/2026 | MoM | T7/2025 (đã sửa) | YoY | Target T7 | vs Target |
|--------|---------|---------|-----|---------|-----|-----------|-----------|
| **%CR Tổng** | **1,38%** | **1,54%** | **-0,16pp** 🔴 | **1,25%** | **+0,14pp** ✅ | **1,95%** | **70,9%** 🔴 |
| %CR_NU | 1,82% | 1,94% | -0,12pp | 1,66% | +0,16pp ✅ | — | — |

**CR giảm liên tục trong tháng (theo tuần)**: W27 1,85% → W28 1,43% → W29 1,25% → W30 1,24% → W31(26-31/7) 1,29%. Xu hướng giảm dần đều, không có dấu hiệu phục hồi cuối tháng.

**Bằng chứng cụ thể về nguyên nhân (từ W30, phân tích funnel GA4 VN)**:
- Funnel 3 bước `premium_scr_view → premium_payment_scr_view → premium_payment_click` so 22/7 vs 15/7: Active users vào Step 1 giảm -20,2%; completion rate Step 1→2 giảm từ 24,24% xuống 22,78%... đến Step 3 chỉ còn 7,6% users tiếp cận (giảm từ 9,1%).
- "2 ngày sale doanh thu giảm mạnh, đặc biệt đơn in-app" + "Ngày sale không có đơn người dùng mới, giảm 3 đơn người dùng cũ — tệp người dùng cũ có intent cao đang dần chuyển đổi hết" (W30).
- "Tách sale 2 ngày: ngày sale thứ 2 (24/7) đuối hơn ngày đầu (22/7), doanh thu ngày sale thấp nhất tháng và thấp hơn ngày thường → phương án cắt sale tuần tới" (W30).

**Fact/Inference/Hypothesis**:
- **Fact**: CR giảm đều 4 tuần liên tiếp; Active users vào màn Premium giảm -20% cuối T7; ngày sale liên tục kém hơn ngày thường trong nửa cuối tháng.
- **Inference**: Đây là sự kết hợp của (1) input suy giảm dần về baseline đầu T6 (GA4 xác nhận Active/New users giảm dần từ giữa T6 đến cuối T7) và (2) tệp user cũ có intent cao "đã cạn" sau đợt bùng nổ giữa T7.
- **Hypothesis cần kiểm chứng**: Sale messaging đã fail liên tục 3 tháng (T5, T6, T7 đều ghi nhận "ngày sale kém hơn ngày thường") — đây có thể không còn là vấn đề execution đơn lẻ mà là vấn đề **cấu trúc offer/pricing** cần Product xem xét lại toàn diện, không chỉ đổi thông điệp.

---

### B4. Marketing Efficiency

| Metric | T7/2026 | T6/2026 | MoM | T7/2025 (đã sửa) | YoY | Target T7 | vs Target |
|--------|---------|---------|-----|---------|-----|-----------|-----------|
| ME Tổng | 155,8M | 137,0M | +13,7% 🔴 | ~179,4M (adj) | -13,1% ✅ | 131,5M | 118,5% 🔴 |
| ME Ads Install | 96,7M | 91,6M | +5,6% | 75,1M | +28,7% | — | — |
| ME Ads Non-Install | 2,0M | 1,0M | +100,5% | 0,7M | +171,4% | — | — |
| ME Booking | **12,6M** | **0,9M** | **+1.298%** 🔴 | 68,7M | -81,7% ✅ | — | — |
| ME Branding | 1,8M | 1,25M | +41,3% | 1,4M | +25,0% | — | — |
| Lương NS | 35,0M | 35,0M | 0% | ~28,0M (est) | +25,0% | 40,0M | 87,5% ✅ |
| Thuế | 7,8M | 7,3M | +6,9% | 5,4M | +43,6% | — | — |
| **Me/Re** | **41,35%** | **33,45%** | **+7,90pp** 🔴 | **~49,18%** | **-7,84pp** ✅ | **25,20%** | **miss 16,15pp** 🔴 |
| **Profit (Re–ME)** | **221,1M** | **272,7M** | **-18,9%** 🔴 | **~185,3M** | **+19,3%** ✅ | — | — |

**Me/Re miss target nghiêm trọng vì 2 nguyên nhân cộng hưởng**:
1. **ME Booking tăng đột biến +11,7M MoM** (0,9M→12,6M) — đây là khoản đầu tư **có chủ đích theo kế hoạch Q3** (xây network AFF/KOC tại TH, TW, và outreach publisher VN — Checklist Tuần 1 T7 mục #7 "Lập list 30 AFF publisher, pitch 20+"). Về bản chất là đầu tư dài hạn, không phải lãng phí, nhưng làm xấu Me/Re ngắn hạn.
2. **Revenue giảm MoM** (-8,0%) trong khi ME Ads Install vẫn tăng nhẹ (+5,6%) → hiệu suất trên mỗi đồng chi giảm.

**Tích cực**: Lương NS thực tế (35,0M) thấp hơn kế hoạch (40,0M) 12,5% — tiết kiệm chi phí cố định. ME Tổng vẫn thấp hơn nhiều so với T7/2025 (-13,1% YoY, chủ yếu do ME Booking T7/2025 rất cao 68,7M cho hoạt động khác — xem mục C).

---

### B5. Geo Breakdown T7/2026

| Thị trường | T7/2026 | Share | MoM (T6) | T7/2025 | YoY | Target T7 | vs Target |
|-----------|---------|-------|----------|---------|-----|-----------|-----------|
| **🇻🇳 Vietnam** | **220,9M** | **58,6%** | **+2,4%** | **292,3M** | **-24,4%** 🔴 | **340M** | **65,0%** 🔴 |
| **🇰🇷 South Korea** | **39,9M** | **10,6%** | **-13,9%** 🔴 | **21,3M** | **+87,5%** ✅ | **110M** | **36,2%** 🔴🔴 |
| **🇹🇼 Taiwan** | **51,0M** | **13,5%** | **-24,5%** | **7,2M** | **+605,3%** ✅ | **40M** | **127,5%** ✅ |
| **🇹🇭 Thailand** | **10,4M** | **2,8%** | **-14,4%** | **1,4M** | **+624,0%** ✅ | **15M** | **69,6%** 🔴 |
| **Others (HK+US+JP+...)** | **54,7M** | **14,5%** | **-19,5%** | **42,4M** | **+29,1%** ✅ | **17M** | **322%** ✅ |
| — trong đó 🇭🇰 Hong Kong | 8,6M | 2,3% | -49,2% | 0,6M | +1.279,7% ✅ | — | Lan tỏa từ TW, đang giảm dần |
| — trong đó 🇺🇸 US | 9,3M | 2,5% | -7,4% | 10,1M | -8,6% | — | — |
| — trong đó 🇯🇵 Japan | 3,0M | 0,8% | **-68,2%** 🔴 | 2,1M | +41,2% | — | Rớt mạnh MoM, cần kiểm tra |
| **TỔNG** | **376,9M** | **100%** | **-8,0%** | **364,7M** | **+3,4%** | **521,7M** | **72,2%** |

**KR -13,9% MoM giữa đúng peak season (TOPIK 107 thi 05/7)**: Đây là tín hiệu bất thường nhất tháng — theo weekly reports, doanh thu KR giảm dần đều mỗi tuần suốt T7 (W27: 12,01M → W28: 8,36M → W29: 8,08M → W30: 4,97M) thay vì đạt đỉnh quanh ngày thi rồi giảm dần như hành vi mùa vụ thông thường. ROAS KR vẫn tốt (~1,65x, Me/Re KR ~65%) — vấn đề không phải hiệu suất mà là **quy mô đầu tư chưa tương xứng** với kỳ vọng target ≥200M đề ra từ báo cáo T6.

**TW giảm MoM (-24,5%) nhưng vẫn vượt target (127,5%)**: T6 có đột biến từ 1 bài viral Threads (67,6M); T7 "hạ nhiệt" về vùng 51M — đúng như cảnh báo tại báo cáo T6 ("TW có thể duy trì mức 50-60M T7 nếu seeding tiếp tục, nhưng 1 bài viral không phải sustainable"). **Dự đoán đã đúng** — cần ghi nhận đây là tín hiệu tốt cho việc dự báo, nhưng TW Organic (2.092) vẫn dưới target ≥3.000/tháng.

**TH tăng đều 4 tuần liên tiếp** (1,53M→2,85M→2,77M→3,21M) — mỗi lần booking on-air (17/7, 22/7, 25/7) đều kéo theo NU organic tăng 1-2 ngày sau đó (W29, W30 xác nhận). ROAS TH = 1,22x — vừa đạt target ≥1,2x đề ra từ T6, tín hiệu tích cực rằng đầu tư TH đang bắt đầu có hiệu quả.

**Japan giảm -68,2% MoM** — biến động lớn bất thường, không có giải thích trong weekly reports (JP không được đề cập riêng trong bất kỳ tuần nào của T7) → cần điều tra thêm, xem mục H (Data Gaps).

---

### B5b. Deep-dive: Việt Nam -24,4% YoY — Vấn đề tồn đọng 2 tháng liên tiếp chưa được xử lý

VN tiếp tục là thị trường lớn nhất nhưng suy giảm YoY (dù đã đỡ hơn mức -32,3% của T6). Theo dõi xuyên suốt 4 tuần T7 cho thấy pattern rõ ràng:

**Trend trong tháng (theo tuần)**: W27 57,4M → W28 69,0M (đỉnh, đúng tuần thi 107) → W29 47,0M (**-31,9% WoW**) → W30 36,1M (**-23,1% WoW**) — giảm liên tục 2 tuần sau thi.

**Đối chiếu với action đề ra từ báo cáo T6:**

| Action T6 đề ra | Target | Kết quả thực tế T7 | Đánh giá |
|---|---|---|---|
| Confirm Payment Fail VN đã fix | CR VN ≥2,0% | CR VN = **1,41%** | 🔴 **Chưa đạt — chưa có bằng chứng đã fix trong bất kỳ weekly report nào của T7** |
| Redesign sale messaging | Ngày sale phải tốt hơn ngày thường | W29: "Ngày 15 sale doanh thu bằng ngày thường"; W30: "Ngày sale thấp nhất tháng, thấp hơn ngày thường, phương án cắt sale tuần tới" | 🔴 **Vấn đề lặp lại tháng thứ 3 liên tiếp** (T5, T6, T7) |
| Sản xuất TSQC mới liên tục | Tránh dùng 1 creative >2 tuần | W27: "TSQC mới đợt T6 không hiệu quả"; W30: "TSQC không có nguồn lực bổ sung test thường xuyên" | 🔴 **Chưa cải thiện — vẫn thiếu năng lực sản xuất creative** |

**Fact mới phát hiện từ W30 (đáng chú ý nhất tháng)**: GA4 xác nhận Active Users VN đang giảm dần về **đúng baseline đầu T6** (từ đỉnh ~1.200 New Users/ngày giữa T6 xuống còn ~600-650/ngày cuối T7) — nghĩa là đợt tăng trưởng organic mạnh của T6 (seeding viral) đã **hết hiệu lực hoàn toàn**, VN đang trở về trạng thái nền trước khi có cú hích viral. Đây là **Inference quan trọng nhất tháng**: sự sụt giảm VN không chỉ do off-season sau thi mà còn do **hiệu ứng viral T6 đã tắt** và chưa có động lực organic mới thay thế.

**Kết luận VN**: 3/3 action từ báo cáo T6 đều **chưa giải quyết được** vấn đề gốc rễ. Đây là rủi ro cao nhất cần escalate — nếu tháng 8 tiếp tục không xử lý được CR và sale messaging, VN sẽ khó đạt target các tháng còn lại của Q3 (T8: ~270M, T9: ~265M theo kế hoạch).

---

### B6. Breakdown theo tuần T7/2026

| Tuần | Ngày | Revenue | Target tuần | % vs Target | CR | Điểm nổi bật |
|------|------|---------|--------|-------------|-----|--------------|
| W27 (phần T7) | 01–04/7 | **53,1M** | 65,0M (1-4/7) | 81,7% 🔴 | 1,85% | Cuối GĐ2, trước peak thi 107 |
| W28 | 05–11/7 | **102,9M** | 110,0M | 93,4% 🔴 | 1,43% | **Đỉnh tháng** — TOPIK 107 thi 05/7, kết thúc mở bán Đề dự đoán |
| W29 | 12–18/7 | **80,3M** | 120,0M | 66,7% 🔴 | 1,25% | VN giảm mạnh sau thi; KR giảm liên tục |
| W30 | 19–25/7 | **75,1M** | 120,0M | 62,3% 🔴 | 1,24% | CR thấp nhất tháng; funnel GA4 xác nhận drop-off payment |
| W31 (phần T7) | 26–31/7 | **65,5M** | — | — | 1,29% | Chưa có weekly report riêng; CR nhích nhẹ lên |

**Nhận xét**: Mọi tuần trong T7 đều **miss target tuần**, mức miss tăng dần theo thời gian (81,7% → 93,4% → 66,7% → 62,3%) — cho thấy đà giảm tốc rõ rệt sau đỉnh thi 05/7, không có tuần nào phục hồi.

---

## C. PHÂN TÍCH HIỆU QUẢ TÀI CHÍNH — T7/2025 vs T7/2026

| | T7/2025 | T7/2026 | Δ |
|--|---------|---------|---|
| Revenue | 364,7M | 376,9M | **+12,2M (+3,4%)** ✅ |
| ME Tổng | ~179,4M (adj, gồm Lương NS ước tính) | 155,8M | **-23,6M (-13,1%)** ✅ |
| ME Ads Install | 75,1M | 96,7M | +21,6M (+28,7%) |
| ME Booking | 68,7M | 12,6M | **-56,1M** ✅ (thay đổi cấu trúc chi tiêu) |
| Lương NS (ước tính 2025) | ~28,0M | 35,0M | +7,0M |
| **Profit (Re–ME)** | **~185,3M** | **221,1M** | **+35,8M (+19,3%)** ✅ |
| Me/Re | ~49,18% | 41,35% | **-7,84pp** ✅ |
| User Organic | 13.755 | 19.376 | **+40,9%** ✅ |
| User Ads | 22.139 | 16.595 | -25,0% 🔴 |
| IAP | 64,2M | 125,8M | **+96,0%** ✅ |
| CPI Ads | 3.393 | 5.827 | **+71,7%** 🔴 |

**Kết luận tài chính**: Cấu trúc chi phí đã thay đổi căn bản so với T7/2025 — ME Booking giảm mạnh (-81,7%) trong khi ME Ads Install tăng (+28,7%), phản ánh việc dịch chuyển từ mô hình phụ thuộc booking/KOL diện rộng sang UA có kiểm soát hơn. Profit +19,3% YoY là chỉ số quan trọng nhất — hoạt động kinh doanh thực chất vẫn tốt hơn năm ngoái dù Revenue miss target lớn. Rủi ro cần theo dõi: CPI Ads +71,7% YoY là mức tăng rất lớn, nếu tiếp diễn sẽ ăn mòn lợi thế ME Booking giảm.

---

## D. GHI NHẬN VỀ AFFILIATE & BOOKING — DRIVER KHÔNG ĐO ĐƯỢC ĐẦY ĐỦ TRONG T7

Giống T6, Affiliate tiếp tục là driver doanh thu lớn ở nhiều thị trường nhưng **không có cột dữ liệu riêng** trong 3 file được cung cấp (data gap tồn đọng từ T6, xem mục H):

- **KR**: W27-W30 đều ghi nhận phần lớn hoặc toàn bộ doanh thu KR đến từ Affiliate (W28: "toàn bộ doanh thu đến từ nguồn Affiliate... 4/10 đơn từ 1 mã của bạn Top"; W30: "toàn bộ doanh thu... từ 1 nguồn của bạn Namtrue"). Đây là rủi ro tập trung cao — phụ thuộc 1-2 publisher cá nhân, không phải network bền vững.
- **TW/HK**: Seeding + Affiliate vẫn là driver chính, nhưng W27 ghi nhận "seeding TW ra đơn nhưng giảm 1 nửa, do các bài seeding không còn hiệu quả như trước" — hiệu ứng viral T6 đang suy yếu dần, khớp với nhận định ở mục B5b.
- **TH**: Affiliate + booking là 2 nguồn chính, tỷ trọng dịch chuyển dần sang nguồn tự nhiên khi booking on-air (W30: "gần ⅔ doanh thu TH đến từ nguồn tự nhiên").

**Inference**: ME Booking tăng vọt T7 (12,6M) đang được dùng đúng theo kế hoạch Q3 (xây network AFF outreach 30 publisher, KOC booking TH/TW) nhưng **hiệu quả tại KR đang phụ thuộc rủi ro vào cá nhân** (1-2 publisher) thay vì network đa dạng — cần ưu tiên outreach thêm publisher KR trong T8 để giảm rủi ro tập trung.

---

## E. ĐÁNH GIÁ NGUYÊN NHÂN — FACT / INFERENCE / HYPOTHESIS

| Vấn đề | Fact | Inference | Hypothesis |
|--------|------|-----------|------------|
| Miss revenue target 27,8% | KR chỉ đạt 36,2%/target; VN chỉ đạt 65,0%/target; 4/4 tuần đều miss target tuần | Target T7 (521,7M) được lập kỳ vọng KR bứt phá mạnh nhờ TOPIK 107 — thực tế KR không scale kịp | Target T7 có thể đã được đặt hơi lạc quan cho KR nếu chỉ dựa vào ROAS T6 mà chưa tính đến giới hạn ngân sách thực tế |
| KR miss -13,9% MoM giữa peak season | KR giảm liên tục mỗi tuần (12,01→8,36→8,08→4,97M); ROAS vẫn ~1,65x, Me/Re KR ~65% | ROAS tốt nhưng KHÔNG được scale thêm ngân sách tương xứng — đây là vấn đề quyết định đầu tư, không phải hiệu suất kênh | Cần xác nhận: ngân sách KR T7 thực tế đã tăng theo kế hoạch "x1,5-2x" chưa, hay bị giữ nguyên/cắt do lo ngại rủi ro? |
| VN -24,4% YoY, CR vẫn 1,41% (target 2,0%) | 3/3 action T6 đề ra cho VN đều chưa có bằng chứng hoàn thành; sale liên tục kém hơn ngày thường 3 tháng liên tiếp | Vấn đề sale messaging không còn là lỗi thực thi đơn lẻ mà là vấn đề cấu trúc offer, cần Product tham gia đánh giá lại paywall/pricing | Nếu tái cấu trúc lại logic sale (thay vì lặp lại "đổi thông điệp"), CR VN có thể cải thiện đáng kể — cần A/B test pricing thay vì chỉ đổi banner |
| Active Users VN về baseline đầu T6 | GA4: New Users VN giảm từ ~1.200/ngày (giữa T6) xuống ~600-650/ngày (cuối T7) | Hiệu ứng viral T6 (seeding Threads) đã tắt hoàn toàn, VN không có động lực organic mới thay thế | Nếu không có seeding/content mới đủ mạnh trong T8, VN organic sẽ tiếp tục giảm về mức trước T6 |
| CR tổng cải thiện YoY (+0,14pp) dù ARPU giảm | Revenue bridge YoY: ΔCR +40,0M >> ΔARPU -28,5M | Chất lượng chuyển đổi đang thực sự tốt lên, không phải ảo do mix — khác với lo ngại similar ở T6 | Cần theo dõi CR tách riêng theo từng thị trường mới (TW/TH) để xác nhận cải thiện có bền vững không |
| TW giảm MoM nhưng vẫn vượt target | TW 51,0M vs dự đoán "50-60M nếu seeding tiếp tục" tại báo cáo T6 | Dự đoán từ T6 đã đúng — mô hình seeding-driven của TW có tính dự báo được | TW Organic (2.092) dưới target 3.000 — có thể do seeding giảm tần suất thực tế so với kế hoạch "3 bài/ngày" |
| Japan giảm -68,2% MoM | Không có mention nào về JP trong 4 weekly reports T7 | JP có thể không được theo dõi chủ động — biến động lớn nhưng vô tình bị bỏ sót trong báo cáo | Cần kiểm tra: có sự cố kỹ thuật/ASO/quảng cáo tại JP trong T7 không, hay đơn thuần do volume nhỏ dao động tự nhiên |

---

## F. ĐỐI CHIẾU CHECKLIST HÀNH ĐỘNG T7 (từ báo cáo T6) — KẾT QUẢ THỰC HIỆN

| # | Action đề ra (báo cáo T6, mục G) | KPI Target | Kết quả thực tế | Đánh giá |
|---|---|---|---|---|
| 1 | Scale budget KR tối đa cho TOPIK 107 | KR Revenue ≥200M/T7 | **39,9M** | 🔴 **MISS nặng (20% target)** |
| 2 | Confirm Payment Fail VN đã fix | CR VN ≥2,0%, Payment Fail <30% | CR VN = **1,41%** | 🔴 **MISS, chưa có bằng chứng đã fix** |
| 3 | Duy trì seeding TW + HK | TW+HK ≥70M/T7 | TW+HK = **59,6M** | 🔴 Miss nhẹ (85,2%) |
| 4 | GĐ2 close + Sale event T7 trước TOPIK 107 | Sale day ≥30M/ngày | Ngày cao nhất tháng chỉ **22,5M** (10/7) | 🔴 **MISS — chưa ngày nào chạm 30M** |
| 5 | Audit conversion GĐ1/GĐ2 VN | Attribution report T7 | Không có bằng chứng report này tồn tại trong weekly reports | 🔴 **Chưa thực hiện / Data gap tiếp diễn** |
| 6 | TH tối ưu ROAS | ROAS TH ≥1,2x | ROAS TH = **1,22x** | ✅ **Đạt (sát ngưỡng)** |
| 7 | TW ASO và Paid Ads tối ưu | TW Organic ≥3.000 user/tháng | TW Organic = **2.092** | 🔴 Miss (69,7%) |

**Tổng kết**: **1/7 action đạt mục tiêu** (TH ROAS), **6/7 action miss hoặc không có bằng chứng thực hiện**. Đây là tín hiệu cảnh báo về khoảng cách giữa kế hoạch đề ra và thực thi — đặc biệt action #1 (KR) và #4 (sale event) là 2 action có kỳ vọng impact lớn nhất nhưng miss nặng nhất.

---

## G. HƯỚNG XỬ LÝ ƯU TIÊN — T8/2026

| # | Action | Owner | KPI Target | Timeline |
|---|--------|-------|-----------|---------|
| 1 | **Điều tra root cause vì sao KR không scale được** dù ROAS tốt (~1,65x) — xác nhận ngân sách KR T7 có thực sự tăng theo kế hoạch không, hay bị giữ/cắt | CMO/UA | Trả lời rõ nguyên nhân trước 07/8 | Tuần 1 T8 |
| 2 | **Escalate CR VN lên Product/Tech** — đây là data gap + vấn đề chưa xử lý 2 tháng liên tiếp (T6, T7). Cần xác nhận Payment Fail rate hiện tại và A/B test lại logic sale/paywall thay vì chỉ đổi thông điệp | Product/Tech + Marketing | CR VN ≥1,8% trong 4 tuần | Tuần 1-2 T8 |
| 3 | **Xây thêm publisher AFF KR** để giảm rủi ro phụ thuộc 1-2 cá nhân (hiện phần lớn doanh thu KR Affiliate đến từ 1 nguồn duy nhất) | AFF/Marketing | ≥3 publisher KR active mới | T8 |
| 4 | **Seeding/content mới cho VN** để thay thế hiệu ứng viral T6 đã tắt hoàn toàn (Active Users VN đã về baseline đầu T6) | Social/Content | New Users VN organic tăng trở lại ≥800/ngày | Liên tục T8 |
| 5 | **Điều tra JP giảm -68,2% MoM** — biến động lớn không có giải thích trong dữ liệu tuần | UA/BA | Xác định nguyên nhân trước 10/8 | Tuần 1 T8 |
| 6 | **Refresh creative liên tục cho VN/KR/TH** — nguyên nhân gốc CPI tăng đồng loạt là thiếu TSQC mới, không chỉ cạnh tranh thị trường | Creative/UA | ≥2 TSQC mới/kênh/2 tuần | Liên tục T8 |

---

## H. DATA GAPS / CẦN KIỂM TRA THÊM

| # | Data cần | Nguồn | Lý do cần | Ai cung cấp |
|---|----------|-------|-----------|-------------|
| 1 | **Ngân sách KR T7 thực chi theo ngày/tuần** (so với kế hoạch) | Ads platform / Finance | Xác định KR miss target do thiếu ngân sách hay do platform không tiêu hết | UA |
| 2 | Payment Fail Rate VN T7 (so với T6, T5=54,3%) | GA4 TOPIK | Vấn đề nêu từ T6 vẫn chưa có số liệu xác nhận đã fix — data gap kéo dài 2 tháng | Tech/GA4 |
| 3 | Affiliate revenue T7 theo thị trường (tách riêng khỏi ME Booking cost) | AFF dashboard | Hiểu tỷ trọng thực và rủi ro tập trung (đặc biệt KR phụ thuộc 1-2 publisher) | Marketing/AFF |
| 4 | Attribution đơn từ campaign in-app (Đấu trường từ vựng T7) | Internal tracking | Đánh giá hiệu quả thực của campaign community, action #5 T6 chưa thực hiện | Product/BA |
| 5 | Nguyên nhân Japan giảm -68,2% MoM | GA4/Ads JP | JP không được đề cập trong bất kỳ weekly report nào của T7 dù biến động lớn | UA/BA |
| 6 | Lương NS T7/2025 chính xác (thay vì ước tính 80%) | Finance | Xác nhận giả định ước tính dùng trong báo cáo này | Finance |
| 7 | User Tổng chính xác theo quốc gia ngày 30-31/7 (hiện chỉ sửa được ở mức tổng công ty) | Raw data export theo ngày × quốc gia | Không thể tách phân bổ quốc gia cho phần user bị thiếu | BA/Tech |

---

## I. SCORECARD TỔNG KẾT

| KPI | vs T6/2026 | vs T7/2025 | vs Target | Nhận định |
|-----|-----------|-----------|-----------|----------|
| Revenue | 🔴 -8,0% | 🟢 +3,4% | 🔴 **72,2%** | Miss target nghiêm trọng, chủ yếu do KR |
| **Profit (Re–ME)** | 🔴 -18,9% | 🟢 **+19,3%** | — | Vẫn tốt hơn năm ngoái nhưng giảm mạnh MoM |
| Me/Re | 🔴 +7,90pp | 🟢 -7,84pp | 🔴 miss 16,15pp | ME Booking tăng đột biến (đầu tư network AFF) |
| CR Tổng | 🔴 -0,16pp | 🟢 **+0,14pp** | 🔴 70,9% | Cải thiện thực chất YoY nhưng vẫn xa target |
| User Tổng | 🔴 -3,4% | 🟡 +0,2% | 🟢 108,2% | Sau khi sửa lỗi data — trước đó tưởng giảm YoY |
| User Organic | 🔴 -4,3% | 🟢 **+40,9%** | 🟢 109,1% | Tăng trưởng bền vững tiếp diễn từ T6 |
| User Ads | 🔴 -2,5% | 🔴 **-25,0%** | 🟢 107,2% | CPI tăng mạnh làm giảm hiệu quả thu hút |
| CPI Ads | 🔴 +8,3% | 🔴 **+71,7%** | 🔴 121,8% | Tăng leo thang đa thị trường — vấn đề creative |
| VN Revenue | 🟡 +2,4% | 🔴 **-24,4%** | 🔴 65,0% | Vấn đề tồn đọng, 3/3 action T6 chưa xử lý xong |
| KR Revenue | 🔴 -13,9% | 🟢 +87,5% | 🔴 **36,2%** | **Miss nặng nhất — không scale được dù ROAS tốt** |
| TW Revenue | 🔴 -24,5% | 🟢 +605,3% | 🟢 127,5% | Hạ nhiệt đúng như dự đoán T6, vẫn vượt target |
| TH Revenue | 🔴 -14,4% | 🟢 +624,0% | 🔴 69,6% | Tăng đều theo tuần, ROAS đạt target |
| JP Revenue | 🔴 **-68,2%** | 🟢 +41,2% | — | Biến động bất thường, cần điều tra |

---

**Nhận định cuối cùng**

T7/2026 là tháng **kỳ vọng không gặp được thực thi**: peak season TOPIK 107 (05/7) lẽ ra phải là động lực bứt phá theo kế hoạch Q3, nhưng kết quả cho thấy khoảng cách lớn giữa target và thực tế ở đúng 2 thị trường quan trọng nhất (KR, VN).

> **1. KR là vấn đề số 1 cần giải quyết ngay** — ROAS tốt (~1,65x) chứng minh thị trường vẫn phản hồi tích cực với đầu tư, nhưng quy mô đầu tư chưa đủ để đạt kỳ vọng. Đây là quyết định ngân sách, không phải bài toán tối ưu kênh.
>
> **2. VN cần một cách tiếp cận khác cho vấn đề sale/CR** — 3 tháng liên tiếp (T5, T6, T7) đều ghi nhận "ngày sale kém hơn ngày thường". Tiếp tục lặp lại "đổi thông điệp" sẽ không đủ; cần Product tham gia đánh giá lại paywall/pricing logic.
>
> **3. Profit +19,3% YoY vẫn là tín hiệu tích cực nhất** — dù Revenue miss target, hoạt động kinh doanh cốt lõi (User Organic +40,9% YoY, CR cải thiện thực chất +0,14pp YoY) cho thấy nền tảng đang tốt lên. Vấn đề T7 là **thực thi/phân bổ ngân sách**, không phải chất lượng sản phẩm hay thị trường.
>
> **4. T8-T9 là 86 ngày off-season theo đúng kế hoạch Q3** — target ~500M/tháng sẽ khó đạt nếu VN tiếp tục giảm và KR không được scale kịp thời. AFF network (đang xây bằng ME Booking tăng T7) cần bắt đầu harvest rõ ràng hơn trong T8 để bù đắp.

---

*Nguồn: `migii topik_tổng_2026.xlsx` · `migii topik_quốc gia_2026.xlsx` · `migii topik_quốc gia_2025.xlsx` · Weekly Reports W27–W30 (`BU2_Data/reports/weekly/2026/`) · `reports/monthly/marketing/migii-topik/2026-06-marketing-migii-topik.md` · `operations/quarterly/marketing/migii-topik/2026-Q3-TOPIK-marketing.md` (kế hoạch T7, v2.0) · Data converted: `data/operational/marketing/2026/2026-07-migii-topik-tong-2026-converted.md`, `2026-07-migii-topik-quoc-gia-2026-converted.md`, `2026-07-migii-topik-quoc-gia-2025-converted.md`*


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc