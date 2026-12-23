# Chẩn đoán CR thị trường Indonesia — nguyên nhân, cơ chế, và tiền

> **Ngày báo cáo:** 06/08/2026
> **Phạm vi:** Indonesia · tách iOS / Android / Web · T7/2026 so T6/2026 (PoP) và T7/2025 (YoY) · chuỗi nền 01/2025–07/2026
> **Nguồn dữ liệu:** BusMetrics (Power BI, kéo lại 06/08/2026 — số T7 không đổi so bản 05/08) · Sales Package Structure (giao dịch theo ngày × gói × nền tảng, đã có T7–T8/2026) · GA4/BigQuery pull mới `ga4_buyer_profile_ID_2026-07` (57,58 GiB, chạy 06/08/2026) · GA4 funnel 23–25/06/2026 · UQS theo adgroup T6/2026 · Google Ads adgroup daily · Play Console Store/rating/review · Sensor Tower · knowledge-base · Finalized/Q2-2026-Action-Plan-Mazii-ID.md
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** Claude — 8 hướng phân tích song song + 2 vòng kiểm số + phản biện The Evil (3 góc, cường độ Brutal, 59 phát hiện; bản này đã sửa theo 16 phát hiện CRITICAL/MAJOR)
> **Yêu cầu bởi:** Leader MKT - LuongTD
> **Quy ước:** %CR = Số đơn / User tổng (thang BusMetrics, cả 3 nền tảng) · gộp kỳ theo pooled · PoP chuẩn hoá theo ngày (T7 31d vs T6 30d) · ARPPU = (Re − Admob)/Số đơn · Transfer = IAP + Purchase Mobile + Purchase Web · Net = Transfer − ME tổng · Admob chỉ ở Caveat
> **Ngưỡng mẫu:** ô n < 30 đơn được ghi kèm n và không dùng làm cơ sở kết luận

---

## 1. Kết luận: đọc ở ba lớp, và ba lớp nói ba chuyện khác nhau

| Lớp | Chỉ số | T7/2026 | MoM | YoY | Đọc thế nào |
|---|---|---|---|---|---|
| **Tiền** | **Net (Transfer − ME)** | **23,8tr** | **−42,6%** | **−40,5%** | ✅ **T7 là tháng lợi nhuận thấp nhất của 2026 ngoài hai tháng có chi phí đột biến.** Thiệt hại **chưa** dừng ở lớp này |
| | Transfer | 49,1tr | −21,1% | −31,7% | |
| | Me/Re NoAdmob | **51,4%** | 33,2% (T6) | 44,3% (T7/25) | |
| **Đơn hàng** | Số đơn | 164 | −22,6% | −44,2% | ✅ Mặt bằng đơn/ngày vỡ **hai lần trong T10 và T12/2025** (§2.1b), rồi giữ ở mức mới. Tỉ lệ đơn/ngày YoY chỉ *lộ ra* ở T2/2026 vì kỳ nền T2/2025 cao: 1,04 · **0,60** · 0,70 · 0,63 · 0,53 · 0,54 · 0,56 |
| **Tỉ số** | %CR | 0,345% | −29,1% | −42,7% | ⚠️ Xấu đi nhanh hơn cả hai lớp trên vì **mẫu số** đổi chiều — đây là lớp dễ đọc sai nhất |

**Phát biểu chuẩn:** *mặt bằng đơn hàng vỡ hai lần trong T10 và T12/2025 rồi giữ ở mức mới, nhưng lợi nhuận thì vẫn đang xuống — tháng 7 là tháng thấp nhất, vì cùng lúc doanh thu ở mặt bằng mới thấp hơn thì chi phí quảng cáo lại tăng 22,4% MoM.* Câu "thiệt hại đã dừng" chỉ đúng cho **tốc độ hụt đơn**, không đúng cho **tiền**.

⚠️ **Sửa so với bản nháp:** bản nháp ghi mốc tác động là **T2/2026** vì đọc bằng tổng tháng. Phép thử ở mức nửa tháng (§2.1b — do phản biện The Evil yêu cầu) cho thấy mốc thật là **T10/2025 và T12/2025**, còn đợt tăng giá T2/2026 **không** tạo bậc gãy nào. Kết luận về nguyên nhân đổi theo: phần quy được cho giá tăng từ 21,5% lên **60,7%** mức mất đơn.

### Ba cơ chế cạnh tranh nhau — không phải một

Việc tăng giá ~30% (anh xác nhận, và dữ liệu giao dịch xác nhận độ lớn: ARPPU 248.744đ T12/2025 → 324.803đ T3/2026 = **+30,6%**, 95% là giá thật) **là một trong ba cơ chế**, không phải toàn bộ:

| | Cơ chế | Bằng chứng trung tâm | Tin cậy |
|---|---|---|---|
| **M1** | **Bậc giá bước lên và lượng đơn rơi trong CÙNG nửa tháng** — xảy ra hai lần, ở hai gói khác nhau (xem §2.1 bản đã sửa ở mức ngày) | 3M: bậc mới 154.608đ xuất hiện 22/10/2025 → đơn/ngày 3,40 (01–15/10) → **1,81** (16–31/10) = −46,8%. Lifetime: giá thực thu 326,8k (01–15/12) → **361,2k** (16–31/12) → đơn/ngày 5,50 → **2,94** = −46,5%. Cộng lại: tổng đơn/ngày của ID 11,67 → 9,12 (−21,9%) ở nửa sau T10, rồi 10,36 → 5,44 ở nửa sau T12 | 🟡 Likely |
| **M2** | **Dòng sản phẩm Core mất giá trị trong khi dòng AI giữ được** — đây là bài toán *giá trị*, không phải bài toán *giá* | ID T7 YoY: **Core (1M/3M/1Y/Lifetime) đơn 260 → 136 (−47,7%), doanh thu 66,3 → 43,3tr (−34,7%)**; **AI (1M_AI/3M_AI/1Y_AI) đơn 34 → 28 (−17,6%) nhưng doanh thu 5,54 → 5,72tr (+3,3%)**. Riêng 1Y_AI đứng y nguyên 16 → 16 đơn ở giá 267.167 → 281.798đ — tức **gói đắt nhất nhóm lại là gói duy nhất không giảm** | ✅ Verified |
| **M3** | **Cơ cấu chỉ số + mẫu số** — iOS mất tỉ trọng install, kênh Web sụp, UA đổ thêm install | Phân rã đồng nhất ΔCR = −0,2570 ppt: mix nền tảng −0,0437 (17,0%) + đơn Web −0,0326 (12,7%) = **29,7%** không đến từ hành vi mua | ✅ Verified |

**M2 là phản chứng trực tiếp cho việc coi M1 là nguyên nhân duy nhất.** Nếu cơ chế thật chỉ là "không còn nấc giá để bước vào", gói đắt nhất trong nhóm AI (~281.798đ ≈ 1,6–2,1 lần ngưỡng Rp100k) không thể là gói duy nhất bán phẳng. Hai chẩn đoán dẫn tới hai hành động khác nhau, nên §7 phải test cả hai.

---

## 2. Cú tăng giá: đo chính xác trong giao dịch

### 2.1 Hai đợt

| Đợt | Ngày bậc giá mới xuất hiện lần đầu | Phạm vi |
|---|---|---|
| Đợt 1 | **22/10 – 18/11/2025** | Chủ yếu gói 3 tháng: 3M/Android bậc 154.608đ ngày 22/10 (n=32) · 3M/iOS 156.984đ ngày 27/10 · 3M/Web 151.411đ ngày 04/11 |
| Đợt 2 | **05 – 28/02/2026**, lõi **14–22/02** | Toàn bộ gói × toàn bộ nền tảng: Lifetime/Android 527.040đ ngày 14/02 · 1M_AI/Android 114.868đ ngày 15/02 (n=14) · 3M/Android 181.440đ ngày 22/02 (n=27) |

### 2.1b Phép thử ở MỨC NGÀY — đảo kết luận của bản trước

> Bản trước đọc bằng **tổng tháng** và kết luận *"đợt 1 không gây hụt đơn, đợt 2 thì có"*, kèm suy ra ngưỡng vỡ 139k–151k. **Kết luận đó sai** — nó là artifact của việc gộp tháng (T2 chỉ 28 ngày và mốc giá nằm giữa tháng). Chạy lại ở mức nửa tháng trên dữ liệu giao dịch theo ngày:

**Tổng đơn/ngày của ID theo nửa tháng** (bậc gãy in đậm):

| | 09a | 09b | 10a | **10b** | 11a | 11b | 12a | **12b** | 01a | 01b | 02a | 02b | 03a | 03b | 04a | 04b |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Đơn/ngày | 11,60 | 11,07 | 11,67 | **9,12** | 9,40 | 9,67 | 10,36 | **5,44** | 7,07 | 7,75 | 6,60 | 5,77 | 8,93 | 7,38 | 8,33 | 5,87 |

Hai bậc gãy, và mỗi bậc trùng đúng nửa tháng có một gói bước giá:

| Bậc gãy | Gói bước giá | Giá thực thu | Đơn/ngày của gói đó |
|---|---|---|---|
| **16–31/10/2025** (tổng 11,67 → 9,12) | **3 tháng** — bậc 154.608đ xuất hiện 22/10 | ~107k → ~139k | 3,40 → **1,81** (−46,8%) |
| **16–31/12/2025** (tổng 10,36 → 5,44) | **Lifetime** (60% số đơn) | 326,8k → **361,2k** (+10,5%) | 5,50 → **2,94** (−46,5%) |

**Còn đợt 2 (14–22/02/2026) KHÔNG tạo bậc gãy nào:** đơn/ngày trước mốc (01/01–13/02) = **7,20**, sau mốc (23/02–31/03) = **8,05** — tức **cao hơn 11,8%**. Cửa sổ rộng hơn cũng vậy (7,32 → 7,63). Giá Lifetime tiếp tục lên tới đỉnh 423,6k ở nửa sau T2 mà lượng đơn hồi về 8,93/ngày trong nửa đầu T3.

**Ba hệ quả:**
1. **Ngưỡng vỡ thấp hơn con số bản trước** — nó nằm ở **bước đầu tiên** (3M từ ~107k lên ~139k), không phải giữa 139k và 151k.
2. **Khối Lifetime không còn "chưa có nguyên nhân".** Ở mức nửa tháng, giá Lifetime đi 326,8k → 423,6k = **+29,6%** và lượng đơn/ngày rơi gần một nửa trong cùng nửa tháng bước giá. So YoY theo tháng (+10,4%) đã **che mất** bước này vì nó so hai điểm ở hai phía của một đường đã hồi một phần.
3. **Mức tăng thêm sau khi đã vượt ngưỡng thì không làm tụt thêm.** Đợt 2 đẩy giá cao hơn nữa mà lượng không rơi thêm — dấu hiệu tệp còn lại đã là nhóm ít nhạy giá.

⚠️ **Đây là trùng khớp thời điểm ở mức nửa tháng, chưa phải nhân quả đã chứng minh:** không có nhóm đối chứng, và hai mốc đều có nhiễu mùa vụ (nửa sau T12 là nghỉ cuối năm; nửa sau T2/2026 là đầu Ramadan ~18/02). Điểm chống lại cách đọc mùa vụ: mức đơn/ngày **không hồi về 11** ở bất kỳ tháng nào sau đó — bậc gãy là dịch mặt bằng, không phải trũng theo lễ.

### 2.2 Bốn con số "tăng giá Lifetime" — hoà giải

Bốn giá trị đã lưu hành, **tất cả đều đúng nhưng khác cơ sở**. Dùng đúng con số cho đúng câu:

| Con số | Cơ sở | Dùng khi nào |
|---|---|---|
| **+16,3%** | Bậc giá **cao nhất** quan sát được, Android: 456.607 → 530.942đ | Nói về mức giá niêm yết trần |
| **+25,1%** | Chuyển bậc khuyến mãi: từ −60% (Rp239.000) lên −50% (Rp299.000) | Nói về cơ chế: **giá gốc Rp599.000 không đổi**, thứ đổi là bậc sale |
| **+23,8%** | Giá thực thu bình quân Android, Q2/2025 → Q2/2026: 315.300 → 390.200đ | So kỳ dài, giảm nhiễu |
| **+10,4%** | Giá thực thu bình quân T7/2025 → T7/2026: 334.510 → 369.371đ | So đúng tháng đang xét |

⚠️ Giá thực thu (Revenue/Orders) là **bình quân của một phân phối chiết khấu**, và nó chỉ đọc được từ **những đơn đã xảy ra** — dùng nó để suy "người mua chịu được mức nào" là thiên lệch người-sống-sót. Trong T6/2026, 22 đơn Lifetime đơn-lẻ cho 22 mức VND khác nhau, tụ ~334–337k / ~367k / ~418–422k = biên **26% trong cùng một tháng**, lớn hơn cả mức tăng YoY.

### 2.3 Sàn giá bị rút — nhưng phần lớn xảy ra TRƯỚC cú tăng giá

| Chỉ báo | T7/2025 | Q2/2026 | T7/2026 |
|---|---|---|---|
| Tỉ trọng đơn dưới 131.750đ net (≈Rp100k theo tỉ giá quy đổi nội bộ, xem Caveat 3) | **34,4%** | 11,3–14,4% | **11,0%** |
| Giá vé phân vị 25% | 107.764–128.697đ | — | **168.698đ** |

**Nhưng gói 1 tháng — bậc rẻ nhất — tắt từ T10–T11/2025, tức trước đợt giá thứ hai 3 tháng, và tắt trong lúc giá của chính nó đi xuống:**

| Tháng | T6/25 | T7 | T8 | T9 | **T10** | **T11** | T12 | T1/26 | T2 | T3 | T4 | T5 | T6 | T7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Đơn 1M | 46 | 39 | 31 | 33 | **24** | **19** | 11 | 9 | 8 | 10 | 5 | 4 | 3 | 1 |
| Giá thực thu (nghìn đ) | 101,2 | 105,6 | 100,7 | 102,7 | 98,1 | **90,9** | 84,7 | 86,7 | 94,1 | 95,2 | 90,1 | 87,4 | 82,0 | 47,0 (n=1) |

Cùng lúc **gói 3 tháng nhảy từ 26 đơn (T8) lên 64 (T9) lên 80 (T10)** — dấu hiệu thay chỗ trên paywall, không phải phản ứng giá.

Và đường tắt của gói 1 tháng xảy ra ở **cả 5 thị trường** theo hệ số tháng trung bình hình học **0,898** (toàn cầu 353 đơn T6/2025 → 101 đơn T6/2026) trong khi **giá thực thu gói này giảm** (79,9k → 68,9k). Hình dạng đó khớp **đường tắt dần dòng gia hạn của một gói đã ngừng bán**, không khớp phản ứng giá.

→ **Sửa lại phân bổ:** 29,2% mức mất đơn YoY thuộc gói 1 tháng **không** được tính cho cú tăng giá của ID. Nó là quyết định cấp portfolio (ngừng bán / hạ ưu tiên gói tháng) và phần lớn là đuôi gia hạn tắt dần.

---

## 3. Phân bổ mức mất đơn — bản đã sửa trùng đếm

**Cơ sở: −130 đơn YoY (294 → 164).** Có dòng tổng và phần bù, không còn cộng ra 103%.

| Nhóm | Đơn | % của −130 | Quy cho | Tin cậy |
|---|---|---|---|---|
| Lifetime | −51 | 39,2% | **Giá** — bước ở nửa sau T12/2025, đơn/ngày rơi 46,5% cùng nửa tháng (§2.1b). Bản trước ghi "chưa xác lập" vì chỉ đọc ASP theo tháng (+10,4% YoY) | 🟡 Likely |
| Gói 1 tháng | −38 | 29,2% | **Portfolio: ngừng bán / hạ ưu tiên gói tháng + đuôi gia hạn** (không phải giá ID) | ✅ Verified |
| 3M | −18 | 13,8% | **Giá** (ASP +37,5%) | 🟡 Likely |
| 1Y | −17 | 13,1% | **Chưa xác lập** — ASP −2,5% | ⚠️ Assumption |
| 1M_AI | −10 | 7,7% | **Giá** (ASP +43,3%) | 🟡 Likely |
| 3M_AI | +4 | −3,1% | (bù ngược) | — |
| **Tổng** | **−130** | **100,0%** | | |

**Đọc lại cho gọn (bản đã cập nhật sau phép thử mức ngày §2.1b):** phần quy được cho **giá của ID** là **60,7%** (Lifetime 39,2% + 3M 13,8% + 1M_AI 7,7%). Phần thuộc **quyết định portfolio về gói tháng** là **29,2%**. Phần **chưa có nguyên nhân** thu về **13,1%** (chỉ còn gói 1 năm, n=6).

> Bản trước ghi 21,5% cho giá và 52,3% chưa có nguyên nhân. Phép thử mức ngày đã chuyển khối Lifetime (39,2% — khối lớn nhất) từ *chưa có nguyên nhân* sang *giá*, vì ở mức nửa tháng giá Lifetime bước lên +29,6% và lượng đơn/ngày rơi 46,5% trong **cùng nửa tháng**. Đây là ví dụ của việc gộp tháng che mất bước giá.

Con số 50,7% ở bản trước đã bị bỏ: nó gộp gói 1 tháng vào nhóm "kiến trúc gói của ID" trong khi cùng gói đó đã được tính ở nền chung portfolio — trùng đếm trên cùng một cơ sở.

⚠️ Bốn trong sáu ô trên **dưới ngưỡng mẫu**: 1Y n=6 · 1M_AI n=7 · 3M_AI n=5 · 1M n=1. Chỉ Lifetime (n=102) và 3M (n=27) đủ hoặc sát ngưỡng. Mọi % ở bảng này phải đọc như **thứ tự độ lớn**, không phải như số đo chính xác tới 0,1 điểm.

---

## 4. Kinh tế biên của quyết định UA — phần tiền của mẫu số

Bản trước xét chuyện "đổ thêm install" bằng %CR. Xét bằng tiền thì kết luận rõ hơn:

T7 thêm **4.763 install trả tiền** (Android User Ads 22.622 → 27.385), chi phí quảng cáo thêm **+4,62tr** (20,61 → 25,22tr).

| Giả định tỉ lệ mua của phần install thêm | Đơn thêm | Doanh thu thêm (ARPPU 299.105đ) | Net |
|---|---|---|---|
| 0,128% (UQS đo trên cohort có gán nguồn) | 6,1 | 1,82tr | **−2,79tr** |
| 0,266% (bình quân Android T7) | 12,7 | 3,79tr | **−0,83tr** |
| 0,340% (CR Android T6, kịch bản lạc quan nhất) | 16,2 | 4,84tr | +0,23tr |

→ **Ở mọi giả định hợp lý, phần install đổ thêm của T7 hoà tới âm về tiền trong tháng.** Đây không phải lập luận "cắt ads để cứu %CR" (đã loại ở §6) mà là lập luận biên: **đồng cuối cùng bỏ vào install trong T7 không sinh lời trong tháng**. Nếu ước lượng LTV nhiều tháng thì kết luận có thể đổi — nhưng LTV theo cohort cho ID hiện không đo được (retention dừng 31/03/2026).

---

## 5. Người mua khác người không mua ở đâu — dữ liệu mới, T7/2026

Nguồn: pull BigQuery mới `Raw Data/GA4/buyer_profile/ga4_buyer_profile_ID_2026-07.csv` (57,58 GiB, 160.261 user ID trong T7/2026).

**Sửa trước hai hiểu nhầm:** (a) cột `premium_type` trong survey in-app **không phải cờ premium** mà là **mã loại survey** (0 = app chung · 1 = Premium sau mua · 2 = Mazii AI) — chứng minh 100% qua bộ chip trả lời và 37 ca cùng user cùng ngày mang 2 giá trị; (b) **GA4 không có cờ premium** (quét 1.520 event). Vì vậy cohort ở đây định nghĩa bằng **hành vi mua quan sát được trong kỳ** — gọi đúng là *"người mua quan sát được qua app"* (145 user), không phải "premium". Doanh thu chuyển khoản không lên store nên nhóm này phủ một phần người mua thật.

### 5.1 Khác biệt là ĐỘ SÂU dùng sản phẩm, không phải số ngày mở app

So cùng tuổi cohort, cùng đã thấy paywall, Android, T7/2026:

| Chỉ số (bình quân/user) | Người mua (n=44) | Người không mua (n=17.900) | Chênh |
|---|---|---|---|
| Số ngày hoạt động | 9,71 | 7,19 | **1,3×** |
| Lượt hiện paywall | 4,34 | 3,44 | **1,3×** |
| Tổng event | 1.278 | 174 | 7,3× |
| **Tra từ điển** | **383,3** | **28,0** | **13,7×** |
| Hội thoại/AI | 27,05 | 1,50 | **18,0×** |
| Sổ tay | 58,07 | 5,05 | 11,5× |
| Dịch/camera | 65,20 | 7,25 | 9,0× |
| Màn Học | 32,57 | 3,63 | 9,0× |
| Đề thi | 78,20 | 10,68 | 7,3× |
| Luyện viết | 57,05 | 8,64 | 6,6× |

**Người không mua nhìn thấy paywall gần như ngang người mua (1,3×) nhưng dùng sản phẩm ở mức 1/10.** Nghĩa là: **phơi nhiễm paywall không phải biến phân biệt — độ sâu sử dụng mới là.** Tăng số lần hiện paywall sẽ không chuyển hoá nhóm này; đưa họ tới lần tra từ thứ 10–20 thì mới có.

Với nhóm **existing** (đã dùng app từ trước) khác biệt hẹp hơn ở tra từ (1,6×) nhưng rộng ở **Cộng đồng 17,6×**, đề thi 6,2×, màn Học 6,1× — tức với người dùng lâu, thứ phân biệt là **mức độ gắn kết với nội dung và cộng đồng**, không phải tra cứu.

### 5.2 Khoảnh khắc mua có hai đỉnh, gần như không có ở giữa

| Nhóm | n | Ngày mua (median sau install) | Số lần mở app / tra từ trước khi mua (median) |
|---|---|---|---|
| Android — mới trong kỳ | 44 | **0** | 1 lượt tra |
| iOS — mới trong kỳ | 11 | **0** | 11 lượt mở app |
| Android — đã dùng từ trước | 33 | **139** | 8 lượt tra |
| iOS — đã dùng từ trước | 13 | **210** | **224 lượt mở app** |

→ **Hai loại người mua khác nhau về bản chất:** (1) mua **ngay ngày cài** — quyết định gần như không dựa vào trải nghiệm sản phẩm, nên phụ thuộc mạnh vào bậc giá và cách trình bày gói; (2) mua sau **4,5–7 tháng** và hàng trăm lần mở app — quyết định dựa vào giá trị đã tích luỹ. Khoảng giữa (ngày 7–90) gần như trống.

Hệ quả cho hành động: một nấc giá thấp đánh vào nhóm (1); nội dung/đề thi đánh vào nhóm (2). Không có đòn nào phục vụ cả hai.

### 5.3 Gỡ app tập trung ở nhóm mới thấy paywall mà không mua

| Nhóm (Android) | n user | Lượt gỡ app | Tỉ lệ |
|---|---|---|---|
| Không mua · mới · **đã thấy paywall** | 17.900 | 9.146 | **51,1%** |
| Không mua · mới · chưa thấy paywall | 18.900 | 8.024 | 42,5% |
| Không mua · đã dùng từ trước | 96.639 | 12.274 | 12,7% |
| **Người mua** (mọi nhóm) | 109 | 7 | **6,4%** |

Nhóm mới thấy paywall gỡ app **nhiều hơn** nhóm mới chưa thấy paywall (51,1% vs 42,5%). Chênh 8,6 điểm này 🟡 **chưa phải nhân quả** (người dùng nhiều hơn thì cũng chạm paywall nhiều hơn), nhưng nó đặt một câu hỏi cần test: paywall hiện quá sớm có đang đẩy người mới đi không.

### 5.4 Ba thứ đã đóng sổ bằng dữ liệu mới

| Giả thuyết | Kết quả |
|---|---|
| "User chọn đường thoát xem quảng cáo thay vì trả tiền" | ✅ **Loại.** Lượt bấm xem quảng cáo để mở khoá: bình quân 0,03–0,09/user ở mọi nhóm |
| "Nhận diện premium bằng việc không có event quảng cáo" | ✅ **Loại.** Event quảng cáo gần như không được ghi cho ID (0,000–0,113/user) |
| "Đo phơi nhiễm khuyến mãi qua param `sale_type`" | ✅ **Loại.** Trường này rỗng toàn bộ cho ID → không đo được lịch sale từ GA4, phải xin từ người |

**Một tín hiệu mới cần theo:** ngôn ngữ paywall của **người mua** hầu như chỉ là `id` (+`en`), còn của **người không mua** trải rộng `id, en, zh-CN, zh-TW, th, ko, my-MM, vi, ms, fr` → một phần lưu lượng "Indonesia" là người dùng không nói tiếng Indonesia. Chưa lượng hoá được tỉ trọng (cần cắt theo từng ngôn ngữ), nhưng nếu tỉ trọng này lớn thì một phần "CR thấp" là **cơ cấu lưu lượng**, không phải hành vi mua.

### 5.5 Bước cuối của phễu: 325 người tới màn đặt hàng và không hoàn tất

Android, T7/2026: nhóm không mua có **236 lượt tới màn đặt hàng** (nhóm mới) + **89 lượt** (nhóm cũ) mà **0 đơn hoàn tất trong kỳ**. Cùng kỳ nhóm người mua tạo 289 lượt màn đặt hàng → 85 đơn.

⚠️ Không kết luận đây là "lỗi thanh toán": người mua qua chuyển khoản cần CSKH xác nhận tay nên đơn có thể được ghi nhận ở kỳ sau, và `purchased` bị đánh dấu không đáng tin cho ID. Nhưng **325 người tới bước cuối rồi dừng** là con số đáng để đối chiếu với log CSKH (§9).

---

## 6. Những gì KHÔNG phải nguyên nhân

| Giả thuyết | Bị loại vì |
|---|---|
| **Chất lượng user quảng cáo xấu đi** | Mix adgroup T7 dịch theo hướng **có lợi**: giữ CR-theo-adgroup cố định, mix T7 dự báo CR **+7,8%** so mix T6. ⚠️ Trọng số chỉ từ 1 tháng/Android/~22 lượt mua nên đây là **hướng**, không phải số cam kết |
| **Mua install rẻ nên user kém** | CPI **tăng** 779đ → 921đ (+18,2% YoY); chi phí trên mỗi đơn 124.657đ → 215.611đ (+73,0%) |
| **Cửa store hỏng** | Store CR của ID **ổn định nhất portfolio** T6→T7 (cùng cửa sổ ngày 1–15, chỉ ngày thường): ID −3,2% vs VN −49,0% · JP −26,6% · TW −9,4%. ⚠️ Caveat: Play **đổi định nghĩa lượt thu nạp từ 13/03/2026** nên mọi so sánh store vắt qua mốc này có nhiễu phương pháp — áp caveat này cho **cả hai chiều**, không chỉ chiều bất lợi |
| **Sức khoẻ app / rating** | Rating ID T6–T7 phẳng 4,20–4,40 (56 ngày). Bậc tụt đã biết ở T1/2026, ngoài cửa sổ |
| **Cắt ads để cứu %CR** | Chỉ lấy lại ~1/5 mức giảm tháng, gần 0 mức giảm năm, đổi lại mất ~21% khối lượng install. Lập luận đúng để dùng là **kinh tế biên** (§4), không phải %CR |
| **Đường thoát xem quảng cáo** | ✅ Loại bằng dữ liệu mới (§5.4) |

**Về tiền đề "thị trường ID không chịu nổi giá":** dữ liệu **không** ủng hộ dạng mạnh của phát biểu này — sau khi tăng, ARPPU ID vẫn thấp nhất trong 5 thị trường (≈11,40 USD vs VN 14,69 · JP 17,14 · TW 19,42 · US 23,12); ý định mua tại paywall của ID cao hơn VN và ngang JP (Buy_Click 6,72% vs 2,97% / 6,97%); review 19 tháng có 3 lượt nói đắt vs 6 lượt nói hợp lý.

⚠️ **Nhưng cả ba bằng chứng này đều đo trên người còn ở lại trong app** — chúng không thể loại giả thuyết "người nhạy giá đã rời trước khi kịp nói gì". Và chính báo cáo này đo được độ co giãn **−2,89** ở gói 3M/iOS, tức ở gói đó mức tăng giá làm **giảm** doanh thu. Phát biểu an toàn: *thị trường ID chịu được mức giá hiện tại ở nhóm gói dài (Lifetime, 1Y_AI), nhưng ở bậc vào thì mức mới đã vượt ngưỡng.* ⚠️ Độ co giãn −2,89 chưa trừ phần lưu lượng iOS đã mất 26% trong cùng ô, nên là **chặn trên** của tác động giá, không phải hệ số giá thuần.

---

## 7. Đề xuất — mỗi đòn kèm một test có thể sai

⚠️ **Sửa một lỗi lập luận của bản trước:** con số "hoàn lại vùng dưới Rp100k đưa CR Q2 từ 0,505% lên 0,668%, đóng 71% khoảng cách" **không phải bằng chứng dự báo** — vùng dưới Rp100k được định nghĩa chính là nơi chứa phần đơn đã mất, nên cộng lại tất yếu đóng phần lớn khoảng cách. Đó là **phân bổ kế toán**, và nó giả định 100% người mua vùng rẻ của 2025 vẫn còn trong app và sẽ mua lại. §2.3 nói ngược: tập này đang tự tiêu biến theo hệ số 0,898/tháng.

### A. Mở lại một nấc vào — chạy như thí nghiệm, không như quyết định
**Việc:** mở **một** nấc dưới ngưỡng vỡ (Season Bundle Rp99K/3 tháng ≈ Rp33K/tháng — đã được duyệt trong `Finalized/Q2-2026-Action-Plan-Mazii-ID.md` mà chưa có dấu vết đã chạy), **chỉ trên Android**, 3–4 tuần. Trần giá Lifetime giữ nguyên.
**Ba số công bố TRƯỚC khi chạy:** (1) đơn nấc mới/ngày; (2) **% đơn nấc mới đến từ người CHƯA từng xem 3M hoặc Lifetime** — đo mức mở rộng tệp thật; (3) **Transfer/ngày và Net/ngày toàn ID** — không dùng %CR làm chỉ số chính.
**Ngưỡng thất bại công bố trước:** >40% đơn nấc mới là người vốn sẽ mua gói cao hơn (downgrade), **hoặc** Net/ngày toàn ID không tăng sau 3 tuần → đóng nấc, kết luận cầu ở vùng rẻ đã tiêu biến chứ không bị chặn bởi giá.

### B. Test cơ chế M2 trước khi chi cho M1
**Việc:** đối chiếu dòng Core vs AI ở cấp gói và cấp nội dung: vì sao 1Y_AI ở ~281.798đ bán phẳng 16 → 16 đơn trong khi Core cùng vùng giá mất 47,7% đơn. Nếu M2 đúng thì đòn phải là **giá trị của dòng Premium cổ điển** (nội dung + đề thi — đúng thứ người mua ID nói họ trả tiền cho: content 60,0% vs VN 40,7%, đề thi 20,0% vs VN 0,0%), không phải bậc giá.
**Chi phí:** 0 đồng — dữ liệu đã có trên đĩa.
**Vì sao đứng trước A:** nếu M2 là cơ chế chính thì mở nấc rẻ chỉ pha loãng ARPPU mà không hồi đơn.

### C. Đưa độ sâu sử dụng lên trước khi đưa paywall ra
**Việc:** người không mua thấy paywall ngang người mua (1,3×) nhưng dùng sản phẩm ở mức 1/10 (§5.1) → đòn không phải "hiện paywall nhiều hơn" mà **đưa người mới tới lần tra từ thứ 10–20**. Đồng thời test giả thuyết paywall-quá-sớm: nhóm mới thấy paywall gỡ app 51,1% vs 42,5%.
**Đo:** lượt tra từ/user ở D0–D3 · tỉ lệ đạt mốc 10 lượt tra trong 7 ngày · tỉ lệ gỡ app D7.
**Không đo bằng:** activation 12,3% → 18% (mốc 18% là mức của thị trường khác, chưa có cơ chế nối "đổi cửa paywall" với con số đó).

### D. Hai khoảnh khắc mua, hai đòn riêng
Nhóm mua **ngày 0** (median 1 lượt tra): quyết định trước khi có trải nghiệm → phụ thuộc bậc giá + cách trình bày gói ở onboarding. Nhóm mua **ngày 139–210** (median 224 lượt mở app ở iOS): phụ thuộc giá trị tích luỹ → nội dung, đề thi, cộng đồng. **Khoảng giữa (ngày 7–90) gần như trống — đây là khoảng trắng lớn nhất và chưa có đòn nào nhắm vào nó.**

### E. Đối chiếu bước cuối phễu với log CSKH
325 người tới màn đặt hàng và không hoàn tất trong kỳ (§5.5). Cần log xác nhận chuyển khoản để biết đây là đơn ghi nhận trễ hay là mất thật.

### F. Đổi cách báo cáo để không tự tạo báo động sai
Mọi bảng CR của ID báo song song **%CR · đơn/ngày · Net/ngày**; tách iOS/Android/Web; ghi rõ đơn Web không có mẫu số. **KPI chính nên là Net và đơn/ngày, không phải %CR** — vì đặt KPI trên %CR thì cắt ads là cách rẻ nhất để "đạt".

### G. Hai khối chưa có nguyên nhân — phải điều tra, không được để trống
- **13,1% mức mất đơn còn lại ở gói 1 năm** (n=6, dưới ngưỡng mẫu). Cần: lịch khuyến mãi theo ngày + tách mua mới / gia hạn để xác nhận khối Lifetime (đã quy cho giá ở mức 🟡) và đóng nốt khối 1 năm.
- **Nền chung 5 thị trường** ở Q2/2026 (ID −43,5% · VN −43,2% · TW −42,4% · US −50,0% · JP −31,4%). ID là thị trường **duy nhất không hồi phục** đến T7. Đây là câu hỏi cấp portfolio.

### H. Phương án đối lập cho quyết định lớn nhất (để không khoá tập lựa chọn)
Bản này mặc định "giữ trần giá, thêm nấc dưới". Phương án đối lập cần được tính chi phí ít nhất một lần: **nhả một phần mức tăng ở gói 3 tháng về vùng 130–140k VND thực thu** (dưới ngưỡng vỡ quan sát được ở §2.1, trên nền 2025). Nếu M1 đúng thì đây là đòn trực tiếp nhất; nếu M2 đúng thì nó không hiệu quả. Hai phương án loại trừ nhau nên phải chọn sau khi có kết quả test B.

---

## 8. Vì sao mức CR nền của ID vốn đã thấp

Phần này giải thích **mức**, không giải thích **mức tụt** (chỉ có một cửa sổ funnel 23–25/06/2026, `window_complete = FALSE`, nên không so trước/sau).

| | ID | VN | JP | TW |
|---|---|---|---|---|
| Chạm paywall (cohort install) | **55,8%** | 49,5% | 29,8% | 24,0% |
| Onboarding hoàn tất | **92,9%** | — | — | — |
| Activation (tra ≥3 từ trong 3 ngày) | **12,3%** | 21,8% | 20,2% | 18,2% |
| Retention D7 | **4,2%** | 9,3% | 10,4% | — |
| Mở màn Từ điển / active user | **4,64%** | 21,89% | 35,24% | — |

⚠️ Các so sánh chéo thị trường này **chưa hiệu chỉnh cơ cấu nguồn install** — ID có tỉ trọng install trả tiền cao nhất, nên một phần chênh lệch là cơ cấu nguồn, không phải chất lượng sản phẩm.

**59,4% lượt hiện paywall của ID đến từ tính năng khoá cứng** (cao nhất portfolio), riêng cửa **Luyện viết Kanji 47,3%** và Sổ tay 20,0%. Nhưng người ID lại sống ở **màn Học** (dùng gấp 2,8 lần VN) và **Cộng đồng** (cường độ 6,35 event/user = 2,4 lần JP) — hai bề mặt gần như không bắn paywall (2 và 4 lượt trong 3 ngày).

⚠️ Cửa **offline** có Buy CR 22,87% (cao nhất) nhưng **n=2 lượt mua trên 177 lượt hiện** — không đủ mẫu để làm cơ sở cho việc dịch paywall sang đó. Ghi lại như tín hiệu cần đo thêm, **không** phải hành động.

---

## 9. Caveat và giới hạn

1. **Hai hệ cơ sở không cộng chéo:** % theo "mức mất đơn" (cơ sở −130 đơn) và % theo "ppt %CR" (cơ sở −0,2570 ppt).
2. **Ba thang CR không đặt cạnh nhau:** BM %CR (đơn tháng / install tháng) = 0,3452% · UQS paid_cr (mua trong D0–D7 / cohort có gán nguồn) = 0,1279%, thấp hơn 2,66 lần · CR paywall của GA4 (đơn / người thấy paywall). **Mọi kết luận dùng 0,1279% như tỉ lệ tháng đều phải đọc là chặn dưới**, gồm cả bảng §4.
3. **Ngưỡng "Rp100k"** trong báo cáo được quy đổi sang **131.750đ net** theo tỉ giá nội bộ dùng cho đơn chuyển khoản. Repo **không có chuỗi tỉ giá IDR** (chỉ có USD/VND) → ngưỡng này là xấp xỉ, và mọi phát biểu "vượt ngưỡng Rp100k" phải đọc kèm biên độ tỉ giá.
4. **"Đơn" là đơn vị đo bị nhiễu**: file giao dịch không tách **mua mới** với **gia hạn**, và gói có thời hạn khác nhau. Mọi phân rã theo gói mang giới hạn này.
5. **Ô dưới ngưỡng n ≥ 30 ở T7/2026:** 1Y n=6 · 1M_AI n=7 · 3M_AI n=5 · 1M n=1 · cửa offline n=2 · UQS ~22 lượt mua · funnel 1 cửa sổ 3 ngày.
6. **Không có YoY hành vi** cho ID: bảng ngày BigQuery còn sống 20260606–20260804, funnel `data_start` 27/04/2026 → YoY hành vi chỉ khả dụng ~2027. Mọi giải thích cho −42,7% YoY chỉ dựa trên BusMetrics.
7. **Play đổi định nghĩa lượt thu nạp và lượt cài đặt từ 13/03/2026** — áp caveat này cho **mọi** so sánh install/store vắt qua mốc, kể cả những so sánh có lợi cho kết luận.
8. **Cột User Ads và ME Ads Install của ID iOS trong Q2/Q3 2026 là TRỐNG, không phải 0** → phát biểu "iOS không có paid" ở mức 🟡 Likely.
9. **BM ID Android T2 và T3/2026 có User Ads > New User Tổng** (organic-new âm) → loại hai tháng này khỏi mọi ước lượng theo phân khúc.
10. **Mùa vụ dựng trên đúng một năm đối chứng.** Ramadan/Eid không chồng T6–T7 (Eid 2025 = 31/03, Eid 2026 = 21–22/03). JLPT rơi gần cùng ngày hai năm. Nhưng "T7 giảm đơn là nhịp mùa vụ" chỉ có **một** năm để đối chứng — không đủ để gọi là quy luật.
11. **Sensor Tower không dùng được cho tiền ở ID.** Cột doanh thu gốc là **cent**, không phải đô — mọi số doanh thu ST từng lưu hành trong các bản nháp bị sai nhãn 100 lần. Chỉ so tương đối trong cùng một file/năm.
12. **Đối thủ chưa được loại bằng giá.** Bunpo tăng lượt tải ID 43.641 → 241.847 (+454%) đúng kỳ Mazii giảm — nhưng **giá bản địa hoá IDR của đối thủ chưa lấy được**, nên không so được giá-với-giá. Đây là nhánh còn mở, không phải nhánh đã loại.
13. **Việc tăng giá đi ngược văn bản đã chốt.** `Finalized/Q2-2026-Action-Plan-Mazii-ID.md` ghi *"KHÔNG tăng giá… KHÔNG test Rp79K hay higher. KHÔNG phased 20% increase"*; `positioning-id.md` (17/04/2026) đặt cổng *"tăng giá SAU khi CR > 0,8%"* và đã **hết hạn 30/06/2026**. Ghi lại như sự kiện hồ sơ để KB được cập nhật.
14. **Chưa có `knowledge-base/actions/id/`** trước báo cáo này — ID là thị trường chính duy nhất không có sổ hành động. Đã tạo cùng lượt này.

---

## 10. Cần từ người khác

| # | Cần gì | Vì sao |
|---|---|---|
| 1 | **Lịch khuyến mãi ID theo ngày** cho T9/2025–T8/2026 (mở rộng cửa sổ vì hai bậc gãy nằm ở T10 và T12/2025) + log đổi giá niêm yết IDR kèm ngày hiệu lực | Nâng khối Lifetime từ 🟡 lên ✅ và đóng khối 1 năm (§7.G). GA4 không đo được: param `sale_type` rỗng toàn bộ cho ID |
| 2 | **Log CSKH xác nhận chuyển khoản T5–T8** | Đối chiếu 325 người tới màn đặt hàng mà không hoàn tất (§5.5); kênh này chiếm 55–68% doanh thu ID |
| 3 | **Gói 1 tháng và 3 tháng còn hiển thị trên paywall ID không, và từ ngày nào** | Gói 1 tháng tắt từ T10–T11/2025 trong khi giá đi xuống → cần biết nó bị rút khỏi paywall hay bị 3M thay chỗ |
| 4 | **Tách mua mới / gia hạn** trong dữ liệu giao dịch | Caveat 4 — hiện vô hiệu hoá một phần mọi phân rã theo gói |
| 5 | **Xác nhận T4–T7/2026 ID iOS có chi quảng cáo không** | Cột đang TRỐNG (Caveat 8) |
| 6 | **Export "Monthly Performance — Event CR"** cho ID T4–T8/2026, tách FO vs RU | Bảng đã đặc tả trong `feature-gating.md` nhưng chưa từng được điền |
| 7 | **Giá bản địa hoá IDR của Migii / Bunpo / Todaii / HeyJapan tại ID** | Caveat 12 — chưa so được giá-với-giá |
