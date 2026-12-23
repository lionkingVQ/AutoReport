# BÁO CÁO KINH DOANH THÁNG 7/2026 — MIGII HSK

**Kỳ báo cáo**: 01/07–31/07/2026 (31 ngày)
**So sánh**: T6/2026 (MoM) · T7/2025 (YoY) · Kế hoạch T7/2026 (vs Plan, `operations/quarterly/marketing/migii-hsk/2026-Q3-HSK-marketing.md`)
**Nguồn**: `migii hsk_tổng_2026.xlsx` (daily, T7/2026) · `migii hsk_thị trường_2026.xlsx` (theo quốc gia, T7/2026) · `migii hsk_thị trường_2025.xlsx` (theo quốc gia, T7/2025) · Weekly Reports W27–W30 (`reports/weekly/2026/`) · [[2026-06-marketing-migii-hsk]] · Kế hoạch Q3 [[2026-Q3-HSK-marketing]] · Data converted: `data/operational/marketing/2026/2026-07-migii-hsk-*-converted.md`
**Skill áp dụng**: BA Marketing top-down (Fact / Inference / Hypothesis, `brian-ba-marketing`) kết hợp lăng kính mùa vụ EdTech (`cmo-edtech`)

**Ghi chú phương pháp (theo yêu cầu cụ thể):**

1. **Lương NS T7/2025 thiếu hoàn toàn** — không có file tổng-ngày cho T7/2025 (chỉ có file thị trường/quốc gia, và cột Lương NS trong file đó cũng None ở mọi quốc gia) → ước tính = 80% × Lương NS T7/2026 thực tế (17.373.113 VNĐ, lấy từ file tổng-ngày) = **13.898.490 VNĐ (~13,9M)**. Mọi chỉ số phái sinh từ T7/2025 (ME Tổng công ty, Me/Re, CPI Tổng) trong báo cáo này đã được tính lại với số ước tính này.
2. **User Tổng/New User/Returning/User Ads/User Organic ngày 30/07 và 31/07 (T7/2026, file tổng-ngày) bị thiếu dữ liệu** — giảm đột ngột ~60% so với baseline ổn định cả tháng (User Tổng rơi từ 1.529 (29/7) xuống còn 604 (30/7) và 624 (31/7); User Organic thậm chí ÂM (-6) ngày 30/7), trong khi FO (First Open) hai ngày này vẫn ở mức bình thường (1.559 và 1.366, cùng nhịp giảm nhẹ tự nhiên như các ngày trước) → xác nhận đây là lỗi ghi nhận, không phải suy giảm thực. Đáng chú ý: ngày 30/7 cũng là ngày có Revenue cao thứ nhì tháng (16,9M) — nếu dùng User gốc (604), CR ngày đó sẽ bị đọc thành đột biến 4,14% (ngoại lệ vô lý), càng củng cố đây là lỗi data chứ không phải hành vi user thật.
   Đã sửa: lấy **User Tổng/New/Returning/Ads/Organic của 30/07 và 31/07 = đúng bằng số của 29/07** (1.529 / 1.124 / 405 / 554 / 975), sau đó **tính lại** %CR_Tổng, %CR_NU, CPI Tổng, CPI Ads cho 2 ngày này và cho toàn bộ tổng tháng, rồi mới đem ra so sánh MoM/YoY/vs Target. Số liệu gốc (chưa sửa) được giữ nguyên trong file converted để bảo toàn nguồn.
3. **Ảnh hưởng của việc sửa**: User Tổng tháng tăng từ 38.220 (gốc) → **40.050** (đã sửa, +4,8%), %CR_Tổng giảm nhẹ từ 0,9471% (gốc) → **0,9039%** (đã sửa). Toàn bộ so sánh trong báo cáo dùng số **đã sửa**.
4. **Không có file tổng-ngày cho T7/2025** (chỉ có file thị trường/quốc gia) → số liệu công ty T7/2025 được tổng hợp bằng cách sum toàn bộ quốc gia trong file thị trường_2025. Đối chiếu nội bộ: Revenue và Số Đơn giữa file tổng-ngày và file thị trường **khớp chính xác 100%** ở năm 2026 (241.929.577đ cả hai nguồn), nhưng **User Tổng** giữa 2 nguồn lệch ~5% (40.050 theo file tổng-ngày vs 38.065 theo sum file thị trường — do khác phương pháp export: theo ngày vs theo quốc gia). Vì vậy các so sánh YoY dựa trên **User** (User Tổng, New User, User Organic) mang sai số ước tính ±5%, trong khi so sánh dựa trên **Revenue/Số Đơn** (ARPU, Me/Re) đáng tin cậy hơn.
5. Cột **ME Tổng/ME Ads Install/ME Booking/ME Branding/CPI Ads** trong file thị trường chỉ có giá trị ở dòng **Vietnam** — các quốc gia khác (JP, KR, ID...) không có ngân sách Ads/Booking/Branding theo dõi riêng (gần như 100% organic, nhất quán với nhận định các báo cáo T4–T6).

---

## A. EXECUTIVE SUMMARY

- **Revenue T7/2026: 241,9M** — tăng nhẹ **+5,1% MoM** (T6: 230,1M) và **+5,6% YoY** (T7/2025: 229,2M), nhưng **miss target nghiêm trọng: chỉ đạt 57,8%** (target Q3 plan 418,6M) — mức tăng trưởng MoM/YoY quá khiêm tốn so với kỳ vọng "+119% vs Q2 avg" mà kế hoạch Q3 đề ra cho cả 3 tháng.
- **Nguyên nhân số 1: CR sụp đổ, không phải thiếu user.** User Tổng (40.050), User Ads (17.868) và User Organic (22.182) đều **vượt target tháng** (112–131%), nhưng %CR_Tổng chỉ đạt **0,90%** — chưa bằng phân nửa target (1,82%, đạt 49,7%). Phễu đang "đầy nước ở đầu vào nhưng thủng ở giữa": funnel `premium_scr_view → premium_payment_scr_view` tiếp tục rò rỉ nặng qua các tuần (W29: completion rate bước 2 giảm từ 34,62%→15,63%; W30: CTR popup giảm 29–34% cả 2 nền tảng) — đúng vấn đề đã nêu từ báo cáo T5 nhưng chưa được xử lý dứt điểm.
- **Me/Re 26,68% — trong ngưỡng target (≤27,22%) nhưng KHÔNG phải nhờ hiệu quả marketing tốt lên**: cả Revenue (57,8% target) lẫn ME (56,7% target chi phí vận hành) đều under-plan theo tỷ lệ tương đương nhau — hệ quả của việc **ME Booking/KOC chỉ giải ngân 833K/tháng, tương đương 4,0% kế hoạch (20,6M)** — mức underrun tệ nhất kể từ Q2, dù đây là trục ưu tiên #3 của chiến lược Q3 ("Booking/KOC — Scale thực sự").
- **Quốc tế phân hoá mạnh**: 🇰🇷 Hàn Quốc tăng tốc bền vững 3 kỳ liên tiếp (1,67M T7/25 → 2,91M T6/26 → **5,13M T7/26**, +207,7% YoY, +76,0% MoM) — vượt xa dự kiến ban đầu của kế hoạch Q3 (chỉ coi T7 là giai đoạn research). Ngược lại 🇯🇵 Nhật Bản **giảm liên tục 3 kỳ** (9,55M → 6,97M → **5,98M**, -37,4% YoY) dù được gắn nhãn "maintain, ổn định" ở các báo cáo trước — miss target T7 (≥7M, đạt 85,4%).
- **Action ưu tiên T8**: (1) Không mở rộng thêm ngân sách Ads cho đến khi funnel payment được vá — CPI Ads hiện đã rất hiệu quả (2.093đ, giảm -16,3% YoY) nên vấn đề nằm ở conversion, không phải acquisition; (2) Giải ngân đúng kế hoạch Booking/KOC T8 (~18-20M) thay vì tiếp tục để dưới 5% kế hoạch; (3) Điều tra nguyên nhân JP giảm liên tục — không còn là biến động ngẫu nhiên mà là xu hướng 3 tháng.

---

## B. KẾT QUẢ KPI TỔNG THÁNG

### B1. Revenue

| Metric | T7/2026 | T6/2026 | MoM | T7/2025 | YoY | Target T7 | vs Target |
|--------|---------|---------|-----|---------|-----|-----------|-----------|
| **Revenue tổng** | **241,93M** | **230,09M** | **+5,1%** | **229,19M** | **+5,6% ✅** | **418,63M** | **57,8% 🔴** |
| IAP | 39,34M | 44,51M | -11,6% 🔴 | 58,32M | **-32,5% 🔴** | — | — |
| Admob | 7,01M | 6,90M | +1,6% | 3,71M | +89,0% ✅ | — | — |
| Mobile (CK/Affiliate) | 182,05M | 162,58M | +12,0% ✅ | 154,59M | +17,8% ✅ | — | — |
| Web | 13,53M | 16,10M | -15,9% 🔴 | 12,57M | +7,7% | — | — |
| Số đơn | 362 | 352 | +2,8% | 339 | +6,8% | ≥649 | **55,8% 🔴** |
| ARPU | 668.314 | 653.656 | +2,2% | 676.072 | -1,1% | — | — |
| ARPPU | 648.957 | 634.064 | +2,3% | 665.133 | -2,4% | ≥638.000 | 101,7% ✅ |

> **Fact**: IAP là nguồn duy nhất giảm cả MoM (-11,6%) lẫn YoY (-32,5%) — sâu hơn nhiều so với đà "phục hồi" ghi nhận ở báo cáo T6 (+36,7% MoM lúc đó). Mobile (CK/Affiliate) tiếp tục là trụ cột chính, tăng đều cả hai chiều so sánh và chiếm **75,3%** tổng Revenue T7.
> **Fact**: Admob +89,0% YoY dù NU không tăng tương xứng — có thể do thay đổi ad slot/fill rate hoặc cấu trúc DAU, cần xác nhận thêm (xem Data Gaps).

**Revenue bridge MoM (T6→T7), theo công thức Revenue = User × CR × ARPU:**

| Driver | Impact (ước tính) | Diễn giải |
|--------|--------|-----------|
| ΔUser tăng (+3.634 users) | **+23,0M** | User Tổng tăng mạnh nhất trong các driver |
| ΔCR giảm (0,967%→0,904%) | **-16,4M** | CR_Tổng giảm liên tục, ăn gần hết phần tăng từ User |
| ΔARPU tăng (653.656→668.314) | **+5,3M** | ARPU cải thiện nhẹ, bù thêm một phần |
| **Net** | **~+11,8M** (thực tế +11,84M) | |

**Revenue bridge YoY (T7/2025→T7/2026):**

| Driver | Impact (ước tính) | Diễn giải |
|--------|--------|-----------|
| ΔUser tăng (+5.076 users, *xem lưu ý ①*) | **+33,3M** | **Driver chính tăng trưởng** — quy mô user lớn hơn hẳn |
| ΔCR giảm (0,969%→0,904%) | **-17,7M** | CR giảm kéo lùi phần lớn lợi ích từ User tăng |
| ΔARPU giảm (676.072→668.314) | **-2,8M** | ARPU giảm nhẹ, đóng góp âm nhỏ |
| **Net** | **~+12,7M** (thực tế +12,74M) | |

*① ΔUser YoY dùng số User Tổng theo 2 nguồn khác nhau (xem Ghi chú phương pháp #4) — chiều hướng (User tăng là driver chính) đáng tin cậy nhưng độ lớn chính xác có sai số ước tính ±5%.*

> **Insight quan trọng**: Cả MoM và YoY đều cho thấy cùng một pattern — **User tăng đang bị CR giảm "ăn" gần hết**, giống hệt vấn đề đã nêu liên tục từ báo cáo T5 (funnel payment) và T6 (CR phụ thuộc ngày sale). Đây không phải vấn đề mới mà là vấn đề **chưa được giải quyết dứt điểm qua 3 tháng liên tiếp**.

---

### B2. User Acquisition

| Metric | T7/2026 | T6/2026 | MoM | T7/2025 | YoY | Target T7 | vs Target |
|--------|---------|---------|-----|---------|-----|-----------|-----------|
| **User Tổng** | **40.050** | **36.416** | **+10,0%** | **34.974** | **+14,5%*** | **35.612** | **112,5% ✅** |
| New User Tổng | 29.898 | 27.712 | +7,9% | 24.483 | +22,1%* | — | — |
| Returning User | 10.152 | 8.704* | +16,6% | 10.491 | -3,2%* | — | — |
| **User Ads** | **17.868** | **16.595** | **+7,7%** | **12.415** | **+43,9%*** | **13.679** | **130,6% ✅** |
| **User Organic** | **22.182** | **19.821** | **+11,9%** | **22.559** | **-1,7%*** | **21.933** | **101,1% ✅** |
| CPI Ads | 2.093 | 2.095 | -0,1% | 2.499 | **-16,3% ✅** | ≤3.004 | 69,7% ✅ |

*\* Chịu sai số cross-source ±5% — xem Ghi chú phương pháp #4. Returning User T6 suy ngược từ User Tổng − New User theo báo cáo T6.*

> **Fact**: Cả 3 chỉ số User (Tổng, Ads, Organic) đều **vượt target tháng** — đây là KPI duy nhất trong nhóm "đầu vào" đạt/vượt kế hoạch toàn diện. CPI Ads 2.093đ tiếp tục hiệu quả, thấp hơn nhiều so với ngưỡng target (3.004đ) và giảm -16,3% YoY dù volume User Ads tăng mạnh (+43,9%) — không phải "tăng user nhờ chi nhiều tiền hơn" mà là **tăng cả volume lẫn hiệu suất cùng lúc**.
> **Inference**: Vấn đề T7 hoàn toàn nằm ở khâu **chuyển đổi (CR)**, không phải khâu **thu hút (Acquisition)**. Điều này khớp với khuyến nghị trong kế hoạch Q3 ("GG Ads H1 đang ở đỉnh hiệu quả, ASA giữ SOV") — phần Acquisition đang làm đúng, chỉ có phần Conversion đang là nút thắt.
> **Bằng chứng cụ thể từ weekly reports (Fact)**:
> - W29 (12-18/7, iOS ASA): "Camp đang phân phối nhiều hơn vào KW 'hsk online', và cắt nguồn spend từ KW 'hsk' — KW chính đem lại nhiều traffic nhất... KW này đang có sự cạnh tranh rất lớn."
> - W30 (19-25/7, AND): "Meta giảm do cắt giảm ngân sách Ads, cụ thể là tắt Campaign Boost Sales... GG Ads giảm do CPI tăng ở cả 2 ad group 'Lý thuyết' và 'Luyện thi cấp tốc'."
> - W30 (iOS): "ASA giảm do CPI tăng → nguyên nhân là do ngân sách phân bổ vào KW 'hsk online' kém hiệu quả (CPI cao), mất ngân sách ở KW chính 'hsk'."
> **Hypothesis cần kiểm chứng**: Việc ASA liên tục lệch ngân sách khỏi keyword chính "hsk" sang "hsk online" (kém hiệu quả hơn) lặp lại ở cả W29 và W30 — có thể là vấn đề cấu hình campaign mang tính hệ thống (auto-bidding tự dịch chuyển), không chỉ là quyết định thủ công đơn lẻ. Cần Digital team xác nhận logic bidding ASA.

---

### B3. Conversion Rate

| Metric | T7/2026 (đã sửa) | T6/2026 | MoM | T7/2025 (đã sửa) | YoY | Target T7 | vs Target |
|--------|---------|---------|-----|---------|-----|-----------|-----------|
| **%CR_Tổng** | **0,904%** | **0,967%** | **-0,063pp 🔴** | **0,969%** | **-0,065pp 🔴** | **1,82%** | **49,7% 🔴🔴** |
| %CR_NU | 1,211% | 1,270% | -0,059pp | 1,385% | -0,174pp 🔴 | — | — |

**CR theo tuần (trích weekly reports — CR_Tổng target tuần: W27 1,59%, W28-W30 1,61%)**:

| Tuần | Ngày | CR thực đạt | % vs Target tuần | Ghi chú |
|---|---|---|---|---|
| W27 (phần T7) | 01-04/7 | 0,73% | 45,9% 🔴 | Tiếp nối hậu Q2, chưa vào nhịp sale |
| W28 | 05-11/7 | 0,86% | 53,3% 🔴 | Campaign Meta Boost Sales test — CPI cao, CR thấp do learning phase 3 ngày |
| W29 | 12-18/7 | 1,01% | 62,5% 🔴 | Cao nhất tháng nhưng vẫn miss xa target; "SALE 2 bị fail" |
| W30 | 19-25/7 | 0,83% | 81,7%* | Funnel payment rò rỉ nặng, review 1-2 sao về logic paywall |

*\* Cột "% vs Target" của W30 lấy nguyên văn từ weekly report gốc (81,72%) nhưng không khớp phép tính đơn giản 0,83%/1,61%=51,6% — nghi ngờ có sai lệch trong báo cáo tuần gốc; nếu tính lại theo target chuẩn 1,61% thì W30 chỉ đạt ~51,6%, không phải 81,7%.*

> **Fact**: CR_Tổng **không tuần nào đạt 50% target tuần** trong suốt tháng — đây là vấn đề xuyên suốt, không phải một tuần đột biến xấu.

**Bằng chứng cụ thể về funnel drop-off (Fact, trích weekly reports):**

- **W28 (Android, 8-9/7 vs 30/6-1/7)**: Completion rate bước 2 (`premium_payment_scr_view`) **tăng từ 24,14%→37,29%** — một điểm sáng hiếm hoi trong tháng, cho thấy funnel Android có cải thiện khi banner/thông điệp đúng.
- **W29 (16/7 vs 9/7)**: Ngược lại hoàn toàn — completion rate bước 2 **giảm mạnh từ 34,62%→15,63%** (-54,9%), abandonment bước 2 tăng +58,8%. Nguyên nhân trong báo cáo: "NU đi ngang nhưng không chuyển đổi được (mất đơn người dùng mới ngày 14 và ngày 16)".
- **W30 (Android, sale 23/7)**: "Click banner tăng nhưng CTR popup giảm mạnh (-34,12%)... User đã nhìn thấy creative quá nhiều lần" — dấu hiệu sale fatigue.
- **W30 (iOS, 21/7 vs 14/7)**: Completion rate bước 1 giảm -33,84%, funnel bước 2 chỉ còn 30 user (từ 48) — "Ngày có new user thấp nhất trong tuần" + "Luồng thanh toán drop từ màn premium → user không được thuyết phục bởi thông tin trong màn premium".
- **Review 1 sao (25/7, iOS, App Store)**: *"...ấn vào có 3 phần. Mình muốn học thử nên đã ấn phần premium 3 tháng xong h quay ra app bảo phải đăng kí phần pre 1 năm mới được thi phần đó. Trong khi tiêu đề ko hề ghi phải nâng cấp pre 1 năn..."* — bằng chứng trực tiếp về **UX/thông tin gói premium gây hiểu lầm**, không chỉ là vấn đề "chưa đủ hấp dẫn" như các giả thuyết sale trước đây.

> **Fact/Inference/Hypothesis**:
> - **Fact**: CR giảm cả MoM lẫn YoY; funnel completion rate bước 2 biến động thất thường giữa các tuần (tăng W28, giảm mạnh W29-W30) — không có xu hướng cải thiện bền vững.
> - **Inference**: Vấn đề không đơn thuần là "thông điệp sale chưa đủ hấp dẫn" (giả thuyết đã lặp lại từ T5-T6) — review 1 sao ngày 25/7 cho thấy có **vấn đề UX/thông tin cụ thể về logic gói premium** (user hiểu nhầm giữa gói 3 tháng và gói 1 năm khi cố truy cập tính năng thi thử HSK 3.0) gây mất niềm tin, không chỉ là sale kém hấp dẫn.
> - **Hypothesis cần kiểm chứng**: Nếu đây là vấn đề mang tính hệ thống (không chỉ 1 review đơn lẻ), cần Product audit lại toàn bộ copy/logic hiển thị gói premium ở màn `premium_scr_view`, đặc biệt liên quan đến tính năng HSK 3.0 mới ra mắt trong tháng — đây có thể là nguyên nhân gốc rễ khiến completion rate bất ổn định giữa các tuần.

---

### B4. Marketing Efficiency

| Metric | T7/2026 | T6/2026 | MoM | T7/2025 (est) | YoY | Target T7 | vs Target |
|--------|---------|---------|-----|---------|-----|-----------|-----------|
| **ME Tổng** | **64,56M** | **58,49M** | **+10,4%** | **57,32M** | **+12,6%** | **113,93M** | **56,7% (under-spend)** |
| — Vận hành (Ads+Booking+Branding+Tool+Thuế) | 47,18M | ~41,12M* | — | ~43,42M | +8,7% | 94,82M | **49,8%** |
| ME Ads Install | 37,39M | 34,76M | +7,6% | 31,02M | +20,5% | 41,09M | 91,0% |
| ME Ads Non-Install | 2,04M | 1,32M | +54,5% | ~2,12M | -3,8% | — | — |
| **ME Booking/KOC** | **0,83M** | 2,44M | -65,9% | 7,42M | -88,8% | **20,56M** | **4,0% 🔴🔴🔴** |
| **ME Branding** | **3,89M** | ~0** | — | ~0 | — | **20,00M** | **19,4% 🔴** |
| ME Tool | 0 | — | — | 0 | — | 5,00M | 0% 🔴 |
| Lương NS | 17,37M | 17,37M | 0,0% | ~13,90M (est) | +25,0% | 19,11M | 90,9% ✅ |
| Thuế | 3,03M | 2,60M | +16,7% | 2,86M | +6,0% | 8,17M | 37,1% |
| **Me/Re** | **26,68%** | **25,42%** | **+1,26pp** | **~25,01%** | **+1,68pp** | **≤27,22%** | **ĐẠT ✅** |

*\* T6/2026 không tách riêng "vận hành" trong báo cáo gốc, ước tính = ME Tổng − Lương NS.*
*\*\* T6/2026 báo cáo gộp Booking/Creator = 2,44M, không tách Branding riêng — không so sánh MoM trực tiếp được cho dòng này.*

> **Fact**: Me/Re **26,68% nằm trong ngưỡng target** (≤27,22%) — nhưng đây **không phải tín hiệu hiệu quả marketing cải thiện**. Cả Revenue (57,8% target) và Chi phí vận hành (49,8% target) đều under-plan ở mức tỷ lệ tương đương → Me/Re "đạt" target một phần vì mẫu số (Revenue) và tử số (ME) cùng nhỏ hơn kế hoạch theo tỷ lệ gần bằng nhau, không phải vì hiệu suất chi tiêu tốt lên thực chất.
> **Fact nghiêm trọng nhất tháng**: **ME Booking/KOC chỉ giải ngân 833K, tương đương 4,0% kế hoạch (20,56M)** — đây là mức underrun tệ nhất được ghi nhận, tệ hơn cả T6 (2,44M, cũng đã bị flag là "chưa triển khai" trong báo cáo T6). Trục 3 của chiến lược Q3 ("Booking/KOC — Scale thực sự... Q2 chỉ chi 2,4M vs kế hoạch 8M → Q3 phải triển khai đúng mức 18-20M/tháng") **hoàn toàn chưa được thực thi** — vấn đề đã được nêu rõ trong kế hoạch nhưng 2 tháng liên tiếp (T6, T7) đều miss nặng.
> **Đối chiếu weekly reports**: Hoạt động booking THỰC TẾ có diễn ra (W29: "Booking chốt được 1 bạn"; W30: "1 số bạn đang trong giai đoạn thảo luận chốt giá" — Thái Lan) nhưng quy mô quá nhỏ so với kế hoạch 3-4 KOC/tháng x 18-20M ngân sách. **Inference**: Vấn đề không phải "không làm gì" mà là **tốc độ chốt hợp tác quá chậm** so với timeline kế hoạch — cần đẩy nhanh outreach và có ngân sách sẵn sàng giải ngân ngay khi KOC chốt, thay vì chờ đàm phán kéo dài.
> **Fact**: ME Branding 3,89M xuất hiện lần đầu (không có dòng riêng ở T6) — có thể liên quan IMC campaign T7 "Hè Này Tôi Nghiêm Túc" theo kế hoạch Q3, nhưng chỉ đạt 19,4% ngân sách kế hoạch (20,00M) và **không thấy bằng chứng campaign "Cày Hè"/hashtag `#hènàycàyhsk`** xuất hiện trong bất kỳ ghi chú Social nào của 4 weekly reports T7 — xem thêm mục D.

---

### B5. Geo Breakdown T7/2026 (theo file thị trường)

| Thị trường | T7/2026 | Share | MoM (T6) | T7/2025 | YoY | Target T7 | vs Target |
|-----------|---------|-------|----------|---------|-----|-----------|-----------|
| **🇻🇳 Vietnam** | **217,56M** | **89,9%** | **+7,2%** | **193,76M** | **+12,3% ✅** | **≥370M** | **58,8% 🔴** |
| **🇯🇵 Japan** | **5,98M** | **2,5%** | **-14,2% 🔴** | **9,55M** | **-37,4% 🔴** | **≥7M** | **85,4% 🔴** |
| **🇰🇷 South Korea** | **5,13M** | **2,1%** | **+76,0% ✅** | **1,67M** | **+207,7% ✅✅** | **≥3M** | **170,9% ✅✅** |
| Indonesia | 1,74M | 0,7% | — | 3,25M | -46,3% 🔴 | — | — |
| China | 1,40M | 0,6% | — | 0,77M | +83,1% | — | — |
| United States | 1,18M | 0,5% | — | 3,36M | -65,0% 🔴 | — | — |
| Malaysia | 1,04M | 0,4% | — | 0,35M | +193,6% | — | — |
| Cambodia | 1,03M | 0,4% | — | 0,01M | n/a | — | — |
| Thailand | 0,95M | 0,4% | — | 0,71M | +33,8% | — | — |
| Khác (~160 thị trường) | 5,84M | 2,4% | — | 14,27M | -59,1% 🔴 | — | — |
| **TỔNG** | **241,93M** | **100%** | **+5,1%** | **229,19M** | **+5,6%** | **418,63M** | **57,8%** |

> **Fact**: VN chiếm 89,9% Revenue — tăng cả MoM (+7,2%) lẫn YoY (+12,3%) nhưng vẫn miss target riêng VN (≥370M, chỉ đạt 58,8%) — cùng mức độ miss với target công ty, xác nhận đây là vấn đề toàn cục chứ không phải VN kéo lùi các thị trường khác.
> **Fact — 🇰🇷 Hàn Quốc là điểm sáng rõ ràng nhất tháng**: tăng tốc liên tục 3 kỳ đo (1,67M T7/25 → 2,91M T6/26 → **5,13M T7/26**), vượt xa target T7 (≥3M, đạt 170,9%) và đã **vượt luôn ngưỡng gate T9** mà kế hoạch Q3 đặt ra cho việc "đưa KR vào kế hoạch scale Q4" (≥8M/tháng — KR mới đạt 5,13M nên chưa đạt gate, nhưng đà tăng rất tốt). Đáng chú ý: mức tăng này đến hoàn toàn từ organic (theo dữ liệu, KR không có ME Ads Install/Booking riêng trong file thị trường) — **sớm hơn 2 tháng so với kế hoạch Q3** (kế hoạch dự kiến chỉ mới "research" ở T7, test paid ở T8).
> **Fact — 🇯🇵 Nhật Bản giảm liên tục, không còn là "ổn định"**: 9,55M (T7/25) → 6,97M (T6/26) → **5,98M (T7/26)** — giảm đều 3 kỳ liên tiếp, miss target T7 (≥7M, đạt 85,4%). Các báo cáo T5-T6 đều mô tả JP là "gần như 100% organic, ổn định, ARPU tốt" — dữ liệu T7 mâu thuẫn với nhận định này, cần điều tra thêm (xem Data Gaps).
> **Fact**: Nhóm "Khác" (thị trường ngoài VN/JP/KR) giảm mạnh nhất YoY (-59,1%, từ 14,27M xuống 5,84M) — chủ yếu do Indonesia (-46,3%) và United States (-65,0%) sụt giảm sâu, dù một số thị trường nhỏ mới (Malaysia, Cambodia, China) tăng trưởng % rất cao nhưng base quá nhỏ để bù đắp.

---

### B6. Breakdown theo tuần T7/2026 (nguồn: file tổng-ngày, đã sửa)

| Tuần | Ngày | Revenue | Số đơn | User Tổng | Điểm nổi bật |
|------|------|---------|--------|-----------|--------------|
| W27 (phần T7) | 01–04/7 | **25,67M** | 41 | 5.509 | Hậu Q2, TikTok tắt hẳn chuyển sang Meta 01/7 |
| W28 | 05–11/7 | **56,41M** | 80 | 9.208 | Campaign Meta Boost Sales test; sale 8-9/7 |
| W29 | 12–18/7 | **58,62M** | 85 | 8.459 | **Đỉnh tháng**; ASA lệch budget khỏi KW "hsk"; SALE 2 fail |
| W30 | 19–25/7 | **44,20M** | 67 | 8.261 | Funnel payment rò rỉ nặng; review 1-2 sao; cắt Meta 24-25/7 |
| W31 (phần T7) | 26–31/7 | **57,03M** | 89 | 8.613 | **⚠️ Chưa có weekly report** — xem Data Gaps |

**Nhận xét**: W31 (26-31/7) là tuần có Revenue cao nhất tháng (57,03M, chỉ trong 6 ngày) — cao hơn cả W29 (58,62M/7 ngày) tính theo revenue/ngày, nhưng **không có weekly report giải thích nguyên nhân**. Ngày 30/7 riêng lẻ đạt 16,9M — cao thứ nhì cả tháng — trùng đúng ngày dữ liệu User bị lỗi (mục Ghi chú phương pháp #2), khiến việc diễn giải định tính cho giai đoạn này gặp khó khăn nếu không có ghi chú action từ team.

---

## C. VẤN ĐỀ CẦN XỬ LÝ

| # | Vấn đề | Mức độ | KPI bị ảnh hưởng | Estimated impact |
|---|---|---|---|---|
| 1 | **Revenue miss target 42,2%** (241,9M/418,6M) dù User Acquisition vượt target toàn diện — nút thắt hoàn toàn ở CR (49,7% target) | 🔴 Critical | Revenue, CR | -176,7M so với target |
| 2 | **ME Booking/KOC chỉ giải ngân 4,0% kế hoạch** (833K/20,56M) — trục chiến lược Q3 #3 chưa thực thi 2 tháng liên tiếp | 🔴 Critical | ME allocation, Revenue dài hạn (AFF/KOC) | Thiếu ~19,7M đầu tư chưa giải ngân |
| 3 | **Funnel payment (`premium_scr_view→payment_click`) bất ổn định giữa các tuần**, có bằng chứng UX gây hiểu lầm về logic gói (review 1 sao 25/7) | 🔴 High | CR, Số đơn, Brand trust | CR chỉ đạt 49,7% target |
| 4 | **🇯🇵 Japan giảm liên tục 3 kỳ đo** (-37,4% YoY), mâu thuẫn với nhận định "ổn định" các báo cáo trước | 🟡 Medium | Revenue JP | Miss target JP ~1,02M |
| 5 | **Thiếu weekly report W31** (26/7-01/8) — đúng tuần có Revenue cao nhất tháng, không rõ nguyên nhân đột biến | 🟡 Medium | Bối cảnh action tuần cuối tháng | Không đo được ~57M revenue có driver gì |
| 6 | **ASA iOS lệch ngân sách khỏi KW chính "hsk" sang "hsk online"** lặp lại ở cả W29 và W30 — có dấu hiệu vấn đề cấu hình hệ thống | 🟡 Medium | User Organic iOS, CPI Ads | Ảnh hưởng hiển thị organic gián tiếp |
| 7 | **IAP giảm sâu YoY (-32,5%)** — ngược chiều với đà "phục hồi" ghi nhận ở T6 | 🟢 Đã có xu hướng theo dõi | Cơ cấu Revenue | -19,0M so T7/2025 |

---

## D. NGUYÊN NHÂN — FACT / INFERENCE / HYPOTHESIS

| Vấn đề | Fact | Inference | Hypothesis cần kiểm chứng |
|--------|------|-----------|------------|
| CR chỉ đạt 49,7% target dù User vượt target | User Tổng 112,5%, User Ads 130,6%, User Organic 101,1% target — nhưng CR_Tổng chỉ 0,90%/1,82% target | Vấn đề không nằm ở acquisition mà ở conversion — funnel payment rò rỉ (W29, W30) và có khả năng liên quan UX gói premium (review 1 sao) | Cần Product audit toàn bộ copy/logic hiển thị premium ở màn `premium_scr_view`, đặc biệt sau khi ra mắt HSK 3.0 Prep Hub (theo kế hoạch Q3, trùng đúng T7) |
| Me/Re "đạt" target (26,68%) | Revenue đạt 57,8% target, Chi phí vận hành đạt 49,8% target — cùng under-plan | Me/Re đạt ngưỡng phần lớn do cả tử/mẫu cùng nhỏ hơn kế hoạch theo tỷ lệ gần nhau, không phải hiệu suất chi tiêu cải thiện thực chất | Nếu ME được giải ngân đúng kế hoạch (đặc biệt Booking) mà CR không cải thiện tương ứng, Me/Re thực tế sẽ xấu đi đáng kể trong T8 |
| ME Booking/KOC chỉ 4,0% kế hoạch | Weekly reports xác nhận có hoạt động outreach thực tế (W29, W30 — Thái Lan) nhưng volume rất nhỏ, chưa chốt được hợp đồng quy mô | Tốc độ chốt hợp tác chậm hơn nhiều so với timeline ngân sách kế hoạch (18-20M/tháng, 3-4 KOC/tháng) | Cần xác nhận với Social/Booking team: bottleneck ở đâu — tìm KOC, đàm phán giá, hay quy trình duyệt ngân sách? |
| JP giảm liên tục 3 kỳ | Revenue JP: 9,55M→6,97M→5,98M qua 3 kỳ đo gần nhất; không có mention chi tiết về JP trong bất kỳ weekly report T7 nào | JP có thể đang bị bỏ quên trong theo dõi chủ động (tương tự pattern JP từng bị bỏ sót ở báo cáo TOPIK T7) — biến động thực nhưng không ai theo dõi sát | Cần kiểm tra: có thay đổi ASO/ranking/đối thủ tại JP trong T7 không, hay đơn thuần do market nhỏ dao động tự nhiên |
| ASA iOS lệch khỏi KW "hsk" 2 tuần liên tiếp | W29: "phân phối nhiều hơn vào KW 'hsk online'... cắt nguồn spend từ KW 'hsk'"; W30: cùng pattern lặp lại, đã "chỉnh sửa campaign ASA" | Có thể là auto-bidding tự động dịch chuyển ngân sách theo tín hiệu cạnh tranh, không phải quyết định thủ công lặp lại 2 lần | Cần Digital xác nhận cấu hình bidding ASA — có đang set auto-optimize theo CPA không, và có cần khoá cứng tỷ trọng KW chính không |
| Revenue W31 đột biến cao nhất tháng | 57,03M/6 ngày, ngày 30/7 riêng lẻ đạt 16,9M (cao thứ nhì tháng) — không có weekly report | Có thể liên quan hoạt động renewal cuối tháng, hoặc 1 booking/campaign không được ghi log kịp | Cần Marketing bổ sung weekly report W31 hoặc ít nhất ghi chú action đã triển khai 26-31/7 |

---

## E. HƯỚNG XỬ LÝ ƯU TIÊN — T8/2026

| # | Action | Owner | KPI Target | Expected impact | Deadline |
|---|--------|-------|-----------|------------------|---------|
| 1 | **Audit toàn diện funnel `premium_scr_view → premium_payment_click`** — đối chiếu logic hiển thị gói Premium 3 tháng/1 năm với tính năng HSK 3.0 (nghi ngờ gây hiểu lầm theo review 1 sao 25/7); A/B test lại copy màn premium | Product + Performance | Completion rate bước 2 ổn định ≥30% (thay vì dao động 15,6%-37,3% thất thường) | CR_Tổng có thể cải thiện về vùng 1,2-1,5% nếu funnel ổn định | Tuần 1-2 T8 |
| 2 | **Giải ngân đúng kế hoạch ME Booking/KOC T8 (~18-20M)** — chốt nhanh các thảo luận KOC Thái Lan đang dang dở (W30), ưu tiên tốc độ hơn là chờ điều kiện tối ưu | Social/Booking | ME Booking T8 ≥15M (từ 833K) | Bắt đầu xây network AFF/KOC bền vững theo đúng trục 3 chiến lược Q3 | Trước 15/8 |
| 3 | **Điều tra nguyên nhân JP giảm liên tục 3 kỳ** — kiểm tra ASO ranking, đối thủ, hoặc thay đổi hành vi user JP; không tiếp tục coi JP là "ổn định, không cần theo dõi" | UA/BA | Xác định nguyên nhân trước 15/8; JP Revenue T8 ổn định ≥6M | Tránh JP tiếp tục xói mòn âm thầm như đã xảy ra 3 tháng | Trước 15/8 |
| 4 | **Không mở rộng thêm budget Ads cho đến khi CR cải thiện** — CPI Ads hiện đã rất hiệu quả (2.093đ, dưới target 3.004đ nhiều), tăng thêm Ads lúc này sẽ chỉ làm trầm trọng thêm gap "nhiều user, ít đơn" | Digital/UA | Giữ nguyên hoặc giảm nhẹ ME Ads Install, ưu tiên vốn cho Booking (action #2) | Tránh lãng phí ngân sách Ads khi bottleneck nằm ở conversion | Ngay đầu T8 |
| 5 | **Khoá cứng tỷ trọng ngân sách ASA cho KW chính "hsk"** (iOS) — không để auto-bidding tự dịch chuyển sang "hsk online" như đã xảy ra 2 tuần liên tiếp (W29, W30) | Digital | ASA giữ ≥70% budget cho KW "hsk"; NU Organic iOS ổn định | Ổn định lại nguồn organic iOS đang bị ảnh hưởng gián tiếp | Ngay đầu T8 |
| 6 | **Bổ sung weekly report W31 (26/7-01/8)** hoặc ít nhất ghi chú action đã triển khai — để hiểu driver đằng sau tuần Revenue cao nhất tháng (57M) trước khi lên kế hoạch nhân rộng | Marketing | Weekly report/ghi chú hoàn chỉnh | Xác định có công thức nào lặp lại được cho T8 không | Trước 10/8 |

---

## F. DATA GAPS

| # | Data cần | Lý do cần | Nguồn | Ai cung cấp |
|---|----------|-----------|-------|-------------|
| 1 | **Weekly report W31 (26/7-01/8)** — chưa có trong repo `reports/weekly/2026/` | Đúng tuần Revenue cao nhất tháng (57M) nhưng không có bối cảnh action/nhận định | Team Marketing | Marketing |
| 2 | **Xác nhận IMC campaign "Hè Này Tôi Nghiêm Túc" đã triển khai đến đâu** — không thấy hashtag `#hènàycàyhsk` hay nhắc đến thử thách "45 ngày cày hè" trong bất kỳ ghi chú Social nào của 4 weekly reports T7, dù ME Branding có phát sinh 3,89M | Đối chiếu execution thực tế vs kế hoạch Q3 | Social team | Social/Content |
| 3 | **Nguyên nhân Admob +89,0% YoY** dù NU không tăng tương xứng | Thay đổi ad slot/fill rate hay cấu trúc DAU? | AdMob Dashboard | Product/Tech |
| 4 | **Nguyên nhân Japan giảm liên tục 3 kỳ** (-37,4% YoY, -14,2% MoM) | Không thị trường nào theo dõi chủ động JP trong weekly reports T7 | GA4/ASO JP | UA/BA |
| 5 | **Lương NS T7/2025 chính xác** (thay vì ước tính 80%) | Xác nhận giả định dùng trong báo cáo này | Finance | Finance |
| 6 | **Doanh thu Affiliate T7 chính xác theo dashboard AFF** — weekly reports chỉ có VN AFF theo tuần (không đủ 5 tuần), chưa rõ tổng tháng có đạt target ≥60M không | So target AFF ≥60M/tháng theo kế hoạch Q3 | Dashboard AFF | Marketing/AFF |
| 7 | **Tiến độ KOC Thái Lan đang thảo luận (W30)** — đã chốt được bao nhiêu, ngân sách dự kiến giải ngân khi nào | Đánh giá tốc độ thực thi trục 3 chiến lược Q3 | Social/Booking team | Social |

---

## G. SCORECARD TỔNG KẾT

| KPI | vs T6/2026 | vs T7/2025 | vs Target | Nhận định |
|-----|-----------|-----------|-----------|----------|
| Revenue | 🟢 +5,1% | 🟢 +5,6% | 🔴 **57,8%** | Tăng nhẹ 2 chiều nhưng miss target rất xa |
| Số đơn | 🟢 +2,8% | 🟢 +6,8% | 🔴 55,8% | Tăng chậm hơn nhiều so với User |
| User Tổng | 🟢 +10,0% | 🟢 +14,5%* | 🟢 **112,5%** | Vượt target — acquisition không phải vấn đề |
| User Ads | 🟢 +7,7% | 🟢 +43,9%* | 🟢 **130,6%** | Vượt target mạnh, CPI vẫn tốt |
| User Organic | 🟢 +11,9% | 🟡 -1,7%* | 🟢 101,1% | Vừa đạt target, gần như đi ngang YoY |
| CPI Ads | 🟡 -0,1% | 🟢 **-16,3%** | 🟢 69,7% | Hiệu quả — không phải nút thắt |
| CR Tổng | 🔴 -0,063pp | 🔴 -0,065pp | 🔴 **49,7%** | **Nút thắt lớn nhất tháng** |
| ARPU | 🟢 +2,2% | 🟡 -1,1% | 🟢 104,8% | Ổn định, vượt nhẹ target |
| ME Tổng | 🔴 +10,4% | 🔴 +12,6% | 🟢 56,7% (dưới ngân sách) | Under-spend, chủ yếu do Booking/Branding |
| ME Booking/KOC | 🔴 -65,9% | 🔴 -88,8% | 🔴 **4,0%** | **Vấn đề nghiêm trọng nhất về thực thi ngân sách** |
| Me/Re | 🔴 +1,26pp | 🔴 +1,68pp | 🟢 Đạt (≤27,22%) | Đạt target nhưng không phản ánh hiệu quả thực chất |
| VN Revenue | 🟢 +7,2% | 🟢 +12,3% | 🔴 58,8% | Cùng mức miss với công ty |
| KR Revenue | 🟢 **+76,0%** | 🟢 **+207,7%** | 🟢 **170,9%** | **Điểm sáng rõ nhất tháng**, vượt xa kế hoạch |
| JP Revenue | 🔴 **-14,2%** | 🔴 **-37,4%** | 🔴 85,4% | Giảm liên tục 3 kỳ, cần điều tra |

*\* Chịu sai số cross-source ±5%, xem Ghi chú phương pháp #4.*

---

**Nhận định cuối cùng**

T7/2026 là tháng **"đủ nước, thủng ống"**: mọi chỉ số đầu vào (User Tổng, User Ads, User Organic, CPI Ads) đều đạt hoặc vượt target, nhưng Revenue vẫn miss 42,2% vì toàn bộ giá trị đó không chuyển hoá được thành đơn hàng — CR chỉ đạt chưa đến phân nửa kế hoạch. Đây không phải vấn đề mới của tháng này mà là **vấn đề đã tồn tại xuyên suốt từ T5** (funnel payment 13%→25% target chưa đạt) và vẫn chưa được giải quyết dứt điểm, nay có thêm bằng chứng cụ thể (review 1 sao) chỉ ra khả năng gốc rễ nằm ở **UX/logic hiển thị gói premium**, không đơn thuần là "sale chưa đủ hấp dẫn" như các giả thuyết trước.

> **1. Ngừng đổ thêm tiền vào Acquisition — vấn đề nằm ở Conversion.** CPI Ads đang ở mức rất hiệu quả (2.093đ, thấp hơn nhiều target), scale thêm Ads lúc này sẽ chỉ khuếch đại vấn đề "nhiều user, ít đơn" thay vì giải quyết nó.
>
> **2. ME Booking/KOC 4,0% kế hoạch là vấn đề thực thi nghiêm trọng nhất**, không phải vấn đề chiến lược — chiến lược Q3 đã đúng hướng (network AFF/KOC), nhưng tốc độ triển khai quá chậm 2 tháng liên tiếp. Đây là "low-hanging fruit" nếu đẩy nhanh outreach/duyệt ngân sách.
>
> **3. Hàn Quốc đang vượt kế hoạch một cách hữu cơ** (+207,7% YoY hoàn toàn organic) — đáng để CMO cân nhắc đẩy sớm giai đoạn test paid từ T8 thay vì chờ đúng lịch trình research-only đã đặt ra, tận dụng đà tăng đang có sẵn.
>
> **4. Nhật Bản cần được đưa trở lại vào radar theo dõi chủ động** — 3 tháng giảm liên tục không còn là nhiễu ngẫu nhiên, và im lặng trong các weekly reports không có nghĩa là không có vấn đề.

---

*Nguồn: `migii hsk_tổng_2026.xlsx` · `migii hsk_thị trường_2026.xlsx` · `migii hsk_thị trường_2025.xlsx` · Weekly Reports W27-W30 (`reports/weekly/2026/`) · [[2026-06-marketing-migii-hsk]] · [[2026-Q3-HSK-marketing]] (kế hoạch T7) · Data converted: `data/operational/marketing/2026/2026-07-migii-hsk-tong-2026-converted.md`, `2026-07-migii-hsk-thi-truong-2026-converted.md`, `2026-07-migii-hsk-thi-truong-2025-converted.md`*
*Fact / Inference / Hypothesis phân loại theo BA Marketing skill — `brian-ba-marketing`, kết hợp lăng kính mùa vụ EdTech — `cmo-edtech`*
*Lập: Claude AI BA Agent · 03/08/2026*

---

## Related Documents
- Tháng trước: [[2026-06-marketing-migii-hsk]]
- Weekly reports: [[2026-W27-migii-hsk]] · [[2026-W28-migii-hsk]] · [[2026-W29-migii-hsk]] · [[2026-W30-migii-hsk]]
- Kế hoạch: [[2026-Q3-HSK-marketing]]
- Chiến lược: [[migii-hsk-strategy-2026]]
