# JP Android — Chẩn đoán doanh thu giảm (YoY + PoP, 1–8/8/2026)

> **Report Date:** 10/08/2026
> **Period phân tích:** 01–08/08/2026 (8 ngày)
> **So sánh:** **YoY** vs 01–08/08/2025 · **PoP** vs 24–31/07/2026 (8 ngày liền trước)
> **Thị trường / Platform:** Japan (JP) — **Android**
> **Phạm vi (Scope):** chỉ JP Android · **Doanh thu = Transfer only** (IAP + Purchase Mobile), **loại Admob** (theo yêu cầu) · JP Android không có Web trong kỳ
> **Nguồn:** file gói `Date Range 1-8-T8-2026` / `Compare …2025` / `Date Range 24-31-T7-2026` + `data busmetric 1-8-T8-2026` (Power BI, VND) · `Raw Data/Business Metrics/2025/MA_busMetrics_JP_Adr_2025.csv` (User 2025 THẬT) · FX JPY/VND (currency-api)
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** leader-mkt (Claude) · **Đã qua phản biện The Evil** (Brutal — xem §9)
> **Yêu cầu bởi:** Leader MKT - LuongTD

---

## 0. Phương pháp & xử lý data (đọc trước — nhiều đính chính so với bản nháp)

- **Số cứng (không phụ thuộc ước lượng):** Doanh thu, Số đơn, ARPPU (=Re/đơn) — có cho cả 3 kỳ.
- **User Tổng — mức độ chắc khác nhau:**
  - 2025 (1–8/8): **THẬT, đủ 8 ngày** (repo) = 4.985. Transfer khớp tuyệt đối file gói (34,17 tr) → xác nhận scope.
  - 24–31/7/2026 (PoP baseline): suy từ mẫu số CR của file gói = **2.994** (phương pháp đã kiểm khớp 2025). Coi là ~đủ kỳ.
  - 1–8/8/2026 (kỳ hiện tại): **ƯỚC**. `User Ads` thật đủ 8 ngày (tái lập ME/CPI, verify khớp); `User Organic` khuyết 6/8 ngày → điền TB 2 ngày thật = 188,5/ngày → **User Tổng ≈ 2.913**. *Kiểm chéo:* late-July thật 2.994 ≈ early-Aug ước 2.913 → hai phương pháp độc lập khớp, tăng độ tin.
  - **Dải bất định:** nếu điền organic theo tỷ lệ organic/ads của 2025 (cao hơn) → User ≈ 3.584. Vì Số đơn cố định, **User và CR khóa nghịch theo cách điền** → em trình cả hai đầu dải, KHÔNG chốt 1 điểm.
- **Anomaly scan baseline 2025 (bắt buộc):** 05–06/8/2025 = **47,7% doanh thu + 46% số đơn** cả kỳ (23 & 19 đơn vs median 9) → **spike, nhiều khả năng đợt khuyến mãi lifetime**. YoY đầy đủ vì thế bị thổi lên; báo cáo trình cả **YoY đầy đủ và YoY ex-spike**.
- **FX:** JPY yếu −6,0% vs VND YoY (177,25 → 166,68) → ~2,8 điểm của mức giảm VND là tỷ giá. Đã tính bản constant-currency.
- **Chuẩn hoá kỳ:** cả 3 kỳ đều 8 ngày → so trực tiếp. (Lệch nhẹ: 2025 bắt đầu Thứ Sáu / 2026 Thứ Bảy; cửa sổ 1–8/8 nằm TRƯỚC Obon ~13–16/8 nên không dính Obon.)

---

## 0. Chốt (TL;DR — đọc 30 giây)

- **Doanh thu Transfer −55,7% YoY / −34,1% PoP.** Gốc = **CR (chuyển đổi)**, KHÔNG phải mất traffic: PoP User đứng yên (−3%) mà CR −40%.
- **YoY: User −40% và CR −40% ngang nhau**, ARPPU +26% bù một phần. Nhưng User đã ổn định gần đây (PoP) → đòn bẩy hành động = **CR**.
- **ARPPU +26% = bớt chiết khấu sâu** (2025 bán chủ yếu gói giảm-60%; 2026 bán giá "expensive"). Tăng giá thực ↔ CR giảm ở cả YoY & PoP → **nghi giá ép CR (cần A/B chốt nhân quả)**.
- **Ưu tiên: Android** (giảm thật, diện rộng) — gốc nghi **Product** (regression/billing) → route Product, không chỉ ngân sách MKT + **A/B độ chiết khấu**.
- **Chờ Product xác nhận:** spike 05–06/8/2025 là sale theo lịch hay institutional. (Obon 13–16/8 nằm NGOÀI cửa sổ — không phải nguyên nhân PoP.)

---

## 1. Exec Summary — Nguyên nhân chính là CR (chuyển đổi), không phải User

**Doanh thu Transfer giảm ở cả hai chiều: YoY −55,7% (constant-currency −52,9%), PoP −34,1%. Thủ phạm nhất quán ở cả hai là TỶ LỆ CHUYỂN ĐỔI (CR), không phải lượng user.**

- **PoP (rõ nhất):** User gần như **ĐỨNG YÊN** (−3% … +20% tùy cách điền, không giảm), nhưng **CR −40%** → gần **toàn bộ** mức giảm doanh thu PoP là do CR. Đây là bằng chứng sạch nhất: vấn đề nằm ở **chuyển đổi**, không phải traffic.
- **YoY:** cả **User** (−28%…−42%, cấu trúc — thấp hơn hẳn năm ngoái) **và CR** (−40%…−51%) cùng giảm; ARPPU +26% chỉ bù lại một phần.
- **ARPPU tăng KHÔNG phải "nâng giá niêm yết"** — mà là **giảm độ chiết khấu**: đuôi SKU (`forever60` = giảm 60%, `sale30/50/60`…) là **bậc % giảm giá**; giá gốc lifetime ~1,0 tr không đổi cả 2 năm. 2025 bán chủ yếu ở mức **giảm-60% (405K)**, 2026 bán ở mức **"expensive" (566K)**.
- **Trả lời trực tiếp câu hỏi "ARPPU tăng có làm yếu sức mua không":** **Nhiều khả năng CÓ.** ARPPU↑ đi kèm CR↓ ở **cả hai** kỳ độc lập (YoY: +26%/−40…51%; PoP: +13%/−40%), cơ chế rõ = **bớt khuyến mãi sâu → ít người chốt hơn**. Đây là tương quan mạnh + cơ chế hợp lý (🟡 Likely), nhưng cần A/B để chốt nhân quả (chưa phải 🟢).

**Một dòng:** Phần lớn cú giảm gần đây (PoP) là **Mazii bớt khuyến mãi lifetime sâu → giá thực/đơn tăng → CR rớt**; nền user thì đã thấp hơn năm ngoái (YoY) nhưng gần đây ổn định.

---

## 2. Attribution — mỗi yếu tố đóng góp bao nhiêu (log-decomposition Re = User × CR × ARPPU)

| Yếu tố | **YoY** (điểm giữa) | YoY (dải theo cách điền) | **PoP** | PoP (dải) | Vai trò |
|---|--:|--|--:|--|---|
| **User** | −41,6% | −28% … −42% | **−2,7%** | −3% … +20% | Kéo giảm (chỉ YoY); PoP ~đứng yên |
| **CR** | −39,8% | −40% … −51% | **−40,2%** | −40% … −51% | **Kéo giảm chính — nhất quán cả 2 kỳ** |
| **ARPPU** | +26,0% | (số cứng) | **+13,3%** | (số cứng) | Đẩy TĂNG (bù một phần), không phải nguyên nhân giảm |

**Trọng số vào mức giảm net:**
- **PoP:** CR chiếm ~**123%** mức giảm (tức CR kéo xuống nhiều hơn cả mức giảm thực, ARPPU bù ngược ~30%); User ~**7%** (rất nhỏ). → **PoP: gần như 100% do CR.**
- **YoY:** User và CR **cùng cỡ** (mỗi cái kéo ~60% mức giảm net), ARPPU bù ~28%. Tỷ lệ chia User↔CR phụ thuộc cách điền (điểm giữa: mỗi cái ~−40%; đầu kia dải: User −28%/CR −51%). → **YoY: User + CR cùng nặng.**

> **Kết luận attribution:** **CR là yếu tố giảm chính và duy nhất xuất hiện ở CẢ hai kỳ.** User là câu chuyện cấu trúc theo năm (thấp hơn 2025) nhưng đã ổn định gần đây. ARPPU về số học là yếu tố **tăng** (nếu ARPPU không tăng thì doanh thu còn giảm sâu hơn) — nhưng chính việc ARPPU tăng (bớt chiết khấu) là **cơ chế nghi ngờ kéo CR xuống**.

---

## 3. Số cứng — YoY & PoP

| Chỉ số (Transfer) | 1–8/8/2026 | 1–8/8/2025 | **YoY** | 24–31/7/2026 | **PoP** |
|---|--:|--:|--:|--:|--:|
| Doanh thu (VND) | 15.135.479 | 34.165.721 | **−55,7%** | 22.951.783 | **−34,1%** |
| — constant-currency | | | −52,9% | | ~−34% |
| Số đơn | 32 | 91 | −64,8% | 55 | −41,8% |
| ARPPU (Re/đơn) | 472.984 | 375.447 | +26,0% | 417.305 | +13,3% |
| Renew (đơn / doanh thu) | 3 / 0,48tr | 17 / 3,01tr | −82% / −84% | 17 / 4,82tr | −82% / −90% |

**YoY ex-spike (loại 05–06/8/2025):** doanh thu/ngày **−36,5%**, số đơn/ngày −51% — tức ~1/3 khoảng cách YoY là do **đợt spike 2025 không lặp lại**, không phải sập cầu thuần. Mức giảm "nền" thực ≈ −30% … −37% (sau khi trừ cả spike lẫn FX).

---

## 4. Cơ cấu gói & độ chiết khấu (câu chuyện giá thật)

**Đuôi số SKU = bậc % giảm giá** (đơn điệu theo giá, giá gốc suy ra ~1,0 tr cả 2 năm):

| | Gói lifetime bán chủ lực | Giá/đơn | Số đơn |
|---|---|--:|--:|
| 2025 (1–8/8) | `forever60` (giảm 60%) | 405.363 | 43 |
| 24–31/7/2026 | `...expensive.sal` + `sale50` (5 đơn) | 523.776 (blended) | 31 |
| 1–8/8/2026 | `...expensive.sal` (chiết khấu nông) | 565.640 | 22 |

→ Trục thời gian rõ: **càng về sau càng bớt khuyến mãi → giá thực/đơn tăng dần (405K → 524K → 566K) → số đơn lifetime giảm dần (43 → 31 → 22).** Đây là quan hệ **chiết khấu ↔ sản lượng**, không phải "tăng giá niêm yết".

**Số đơn giảm ở nhóm nào:**
- **YoY:** Lifetime −39 đơn (66% mức sụt), tháng/3-tháng −14 (24%), năm −6 (10%).
- **PoP:** tháng/3-tháng −12 đơn (52%), Lifetime −9 (39%), năm −2 (9%).

**Chi tiết từng gói — PoP (24–31/7 → 1–8/8/2026), xếp theo mức giảm đơn:**

| Gói (SKU) | Nhóm | T7 | T8 | Δ đơn |
|---|---|--:|--:|--:|
| `premium.3month.expensive` | 3 tháng | 10 | 3 | **−7** |
| `premium.forever.expensive.sal` | Vĩnh viễn | 23 | 17 | **−6** |
| `premium.forever.expensive.sale50` | Vĩnh viễn | 5 | 1 | **−4** |
| `premium.yearly.expensive.sale50` | Năm | 2 | 0 | −2 |
| `com.mazii.dict.3months` | 3 tháng | 2 | 0 | −2 |
| `com.mazii.dict.1month` | 1 tháng | 2 | 0 | −2 |
| `ai.expensive.yearly50` | Năm | 2 | 1 | −1 |
| `ai.expensive.yearly30` / `maii.expensive.yearly30` | Năm | 1 / 1 | 0 / 0 | −1 / −1 |
| `maii.expensive.monthly` / `ai.expensive.monthly` | 1 tháng | 1 / 1 | 0 / 0 | −1 / −1 |
| `com.mazii.dictionary.forever50` | Vĩnh viễn | 1 | 0 | −1 |
| `premium.forever.expensive.sale30` | Vĩnh viễn | 1 | 2 | +1 |
| 5 SKU khác (`forever60`, `maii.yearly60`, `ai.yearly60`, `premium.yearly50`, `maii.monthly`) | (mix) | 0 mỗi gói | 1 mỗi gói | +1 mỗi gói |
| **Tổng** | | **55** | **32** | **−23** |

→ 2 gói rơi mạnh nhất: `premium.3month.expensive` (−7; cuối T7 có 5 đơn **tái tục**) và lifetime chủ lực `expensive.sal` (−6); cộng `sale50` lifetime (−4). Tầng rẻ/định kỳ co nhiều nhất → kéo MIX (ARPPU) lên.

**Mix-vs-Rate của ARPPU — YoY và PoP NGƯỢC nhau:**
- **YoY (+26%):** RATE ~**89–90%**, MIX ~10% → tăng do **giá thực/đơn lifetime cao hơn (bớt chiết khấu sâu)**. Đây là câu chuyện giá thật.
- **PoP (+13%):** MIX ~**89%**, RATE ~11% → tăng do **đổi cơ cấu** (tầng 3-tháng/tháng sụp 17→5 đơn + renew 17→3, phần còn lại dồn về Vĩnh viễn đắt), **KHÔNG ai tăng giá**. Giá/đơn PoP chỉ Vĩnh viễn +8%; gói năm −28%, gói ngắn −2%.

> **Hệ quả cho quan hệ ARPPU↔CR:** ở **YoY** ARPPU tăng là **nguyên nhân khả dĩ** kéo CR (bớt sale → khó chốt hơn). Ở **PoP** ARPPU tăng là **hệ quả** (mất tầng rẻ/tái tục vừa hạ CR vừa đẩy ARPPU) — KHÔNG đọc là "tăng giá làm yếu mua".

---

## 5. Root cause — xếp theo bằng chứng

**① CR (chuyển đổi) giảm do BỚT KHUYẾN MÃI SÂU — ứng viên chính (🟡 Likely).**
- 📊 PoP: User đứng yên, CR −40% ⇒ vấn đề ở chuyển đổi. ARPPU↑ (bớt chiết khấu) ↔ CR↓ ở cả PoP lẫn YoY. Chuỗi thời gian giá/đơn tăng 405K→524K→566K đi cùng đơn lifetime 43→31→22.
- Falsify: nếu chạy lại đợt giảm-60% mà CR **không** hồi → loại giả thuyết này.

**② User thấp hơn năm ngoái — cấu trúc, chỉ hiện ở YoY (🟡 Likely).**
- 📊 User 4.985 (2025) → ~2.913–3.584 (2026), nhưng PoP ~đứng yên ⇒ nền đã tụt trong năm qua rồi ổn định, KHÔNG phải cú sụp gần đây.
- Falsify: kéo organic daily thật T8 + PoP nhiều kỳ; nếu User thực đi ngang hoặc tăng → giả thuyết "mất user" hạ bậc.

**③ Spike khuyến mãi 2025 không lặp lại — làm YoY trông sâu hơn thực (🟡 Likely).**
- 📊 05–06/8/2025 = 47,7% doanh thu kỳ; ex-spike YoY chỉ −36,5%.

**④ Regression sản phẩm v6.8.0 + user chuyển ChatGPT — MƯỢN từ phân tích iOS 09/07, CHƯA verify cho JP Android kỳ này (⚠️ Assumption).**
- Chưa tái lập bằng crash/ANR + phân bố version + review JP **Android** kỳ này; bằng chứng review "chuyển ChatGPT" trước đó là iOS. **Không dùng để drive action cho tới khi verify riêng cho Android.**

**Về câu hỏi của anh — "ARPPU tăng có làm yếu sức mua không":** Đúng theo hướng ① — nhưng cơ chế là **độ chiết khấu**, không phải giá niêm yết. Bớt sale sâu → ARPPU↑ đồng thời CR↓. Chưa loại hết confound (thời điểm khuyến mãi theo lịch, mix paid/organic ~39%→48% chưa tách CR theo nguồn) → cần A/B để chốt.

---

## 6. Bối cảnh chi phí (tham khảo — KHÔNG kết luận lãi/lỗ)

Trên cơ sở Transfer-only (loại Admob): Me/Re 43,5% (2025) → 121,4% (2026); LTV proxy = CR×ARPPU giảm −24% (điểm giữa; dải −24%…−38% theo cách điền User).

> ⚠️ **KHÔNG đọc là "JP Android lỗ".** Đã loại **Admob** — nguồn LỚN NHẤT của JP Android (2025 = 40,86 tr > Transfer). Kể cả Admob, Re 2025 đầy đủ = 75,03 tr, Me/Re_all ≈ 20% (có lãi). Bức tranh lãi/lỗ đầy đủ cần Admob 2026 (không có trong file) → route Finance.

---

## 7. Đề xuất / Action (kèm điều kiện falsify)

| # | Hành động | Owner | Điều kiện chứng minh SAI |
|---|---|---|---|
| 1 | **Hỏi Product/Monetization change-log khuyến mãi & giá T7–T8**: 05–06/8/2025 có phải sale? Có đợt sale lifetime nào bị dừng đầu T8/2026? | Monetization | Nếu không có thay đổi khuyến mãi nào → giả thuyết ① yếu, chuyển hướng paywall/product |
| 2 | **A/B độ chiết khấu lifetime**: mức giảm-60% (~405K) vs "expensive" (~566K), đo **doanh thu tuyệt đối + CR**, không chỉ ARPPU | Monetization / Performance | Nếu CR không đổi khi giảm giá → giá KHÔNG phải đòn bẩy, giữ ARPPU cao |
| 3 | **Tách CR theo nguồn** (paid vs organic) trước khi kết luận — loại Simpson do mix ~39%→48% | Performance | Nếu CR giảm đều cả 2 nguồn → không phải hiệu ứng mix |
| 4 | **Verify regression cho JP Android** (crash/ANR + phân bố version v6.8.0 + review Android T8) trước khi đụng Product/QA | UA / Product | Nếu crash/rating Android ổn định → loại giả thuyết ④ |
| 5 | **KHÔNG gỡ ads/ép-AI vội** để "cứu Transfer" — vì đó chính là nguồn Admob (54% doanh thu); phải mô hình hóa đánh đổi Admob trước | Monetization / Finance | Nếu bỏ ads làm tổng Re (gồm Admob) giảm → không làm |
| 6 | (Data) Kéo Admob 2026 + organic daily T8 thật + PoP nhiều kỳ để đóng dải bất định | Extractor | — |

---

## 8. Caveat & Data Gap

- ⚠️ **User 1–8/8/2026 là ước** (organic 6/8 ngày). Số cứng: Re/Đơn/ARPPU cả 3 kỳ. Split User↔CR trình theo **dải**, không phải điểm.
- ⚠️ **Mẫu nhỏ** (32 vs 55 vs 91 đơn / 8 ngày) → % có nhiễu; đã bỏ số thập phân giả ở phần diễn giải, giữ ở bảng để tra.
- ⚠️ **Baseline PoP (24–31/7)** chỉ có tổng gói, **chưa scan spike theo ngày** → chưa loại được khả năng kỳ này cũng có ngày bất thường.
- ⚠️ **"Tăng giá" = giảm chiết khấu**, suy từ tên SKU + giá/đơn; **chờ Product xác nhận** lịch khuyến mãi.
- ⚠️ **CR chưa tách theo nguồn** (paid/organic) → phần "CR giảm" có thể lẫn hiệu ứng mix (Simpson).
- ⚠️ **Regression v6.8.0 + AI substitution** là giả thuyết **mượn từ iOS**, chưa verify JP Android kỳ này.
- ⚠️ **Admob loại theo yêu cầu** → không kết luận tổng doanh thu/lãi lỗ; Action #5 cảnh báo đánh đổi.
- ⚠️ **FX** ~2,8 pp của YoY VND; ARPPU tăng còn mạnh hơn ở constant-currency (+34%).
- **Renew** là chỉ báo TRỄ (cohort mua từ trước) → giảm renew phản ánh acquisition quá khứ, không phải phễu hiện tại.

---

## 9. The Evil — Phản biện (Brutal, 3/10 bản nháp) & xử lý

Bản nháp đầu bị The Evil bắt 7 Critical. Đã sửa trong bản này:

| Lỗi The Evil nêu | Xử lý |
|---|---|
| Baseline 2025 chưa scan spike (05–06/8 = 48% kỳ) | ✅ Đã scan; trình cả YoY đầy đủ (−55,7%) và ex-spike (−36,5%) |
| "Nền mua −86%" là artifact thiếu data | ✅ Bỏ; thay bằng User thật (−41,6%) + dải |
| CR −39,8% là số dư của nội suy 2 điểm | ✅ Trình User/CR theo **dải**, không chốt điểm; số cứng = Đơn/Re/ARPPU |
| Đuôi SKU có thể là % giảm giá → đảo narrative | ✅ Xác nhận = bậc chiết khấu; reframe "tăng giá"→"bớt chiết khấu" |
| Root cause mượn từ iOS chưa verify Android | ✅ Hạ ④ xuống ⚠️ Assumption + action verify riêng |
| Admob 54% bị loại, Action gỡ ads tự hại Admob | ✅ Action #5 cấm gỡ ads vội + caveat lãi/lỗ |
| Mẫu nhỏ / false precision / weekday / FX | ✅ Thêm FX constant-currency, weekday, bỏ số thập phân giả ở diễn giải |
| CR chưa tách nguồn (Simpson) | ✅ Action #3 + caveat |
| Double-count (User×CR và giá) | ✅ Gộp về 1 khung; "giá" là cách giải thích thành phần CR, không phải lực thứ 3 |
| Renew 17→3 vs 7→3 lẫn lộn; lagging | ✅ Chuẩn hoá 17→3 đơn / −84% doanh thu; ghi rõ renew là lagging |

**Kill question còn treo (đã đưa vào Action #1/#5):** loại spike 2025 + kéo Admob 2026 → tổng doanh thu JP Android còn giảm sâu hay đi ngang? Chưa trả lời được cho tới khi có Admob 2026.
