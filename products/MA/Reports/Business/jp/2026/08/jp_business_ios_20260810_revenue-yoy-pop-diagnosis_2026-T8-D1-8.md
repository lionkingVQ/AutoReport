# JP iOS — Chẩn đoán doanh thu (YoY + PoP, 1–8/8/2026)

> **Report Date:** 10/08/2026
> **Period phân tích:** 01–08/08/2026 (8 ngày) · **YoY** vs 01–08/08/2025 · **PoP** vs 24–31/07/2026
> **Thị trường / Platform:** Japan (JP) — **iOS**
> **Phạm vi (Scope):** chỉ JP iOS · **Doanh thu = Transfer only** (IAP + Purchase Mobile), **loại Admob** · không có Web
> **Nguồn:** `data busmetrics 1-8-T8-2026 ios` + `Date Range 1-8-T8-2026 ios` + `Compare Date 1-8-T8-2026 ios` (=2025) + `Date Range 24-31-T7-2026 ios` (Power BI, VND) · `MA_busMetrics_JP_iOS_2025.csv` (User 2025 THẬT) · FX JPY/VND
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** leader-mkt (Claude)
> **Yêu cầu bởi:** Leader MKT - LuongTD
> **Đã qua The Evil (Brutal, bản 1 = 3/10 → sửa 8 Critical, xem §9)**

---

## 0. Phương pháp & xử lý data

- **Số CỨNG (không phụ thuộc ước lượng):** Doanh thu, Số đơn (tách new/renew), ARPPU — đủ 3 kỳ. iOS 2026 (1–8/8): Re = 65.194.546đ / 149 đơn.
- **User Tổng — mức chắc khác nhau, và là ƯỚC ở kỳ hiện tại:**
  - 2025 (1–8/8): **THẬT, đủ 8 ngày** (repo) = 2.243. Transfer 77.386.991đ khớp file 2025.
  - 1–8/8/2026: **ƯỚC** — chỉ 4/8 ngày có User (1–4/8: 277/339/315/326); điền ngày 5–8 = TB 314/ngày → **≈2.514** *(ngày 6–8 thiếu cả User Ads lẫn ME)*.
  - 24–31/7/2026: suy từ mẫu số CR (làm tròn) ≈ **2.800 ± (2.500–3.200)**.
  - ⚠️ **Vì User là ước, CR = Đơn/User là SỐ DƯ suy ra, không phải đo độc lập.** Mọi phát biểu về User/CR trình theo **dải**; kết luận cứng chỉ dựa **Đơn** và **Re**.
- **Anomaly scan (áp CẢ hai kỳ):** 2025 có tuần sale **05–06/8** (CR 14,9%/12,6% vs ~5% ngày thường; 48% số đơn kỳ). 2026 KHÔNG có ngày CR bất thường tương tự (đơn/ngày 10–31). ⚠️ Bản chất spike 2025 (**sale** hay **institutional purchase**) **CẦN Product xác nhận**.
- **Admob loại theo yêu cầu** — iOS 2025 Admob = **70,7 tr ≈ Transfer (~½ doanh thu iOS)**, YoY chưa biết → **KHÔNG kết luận ở tầng tổng doanh thu iOS.**
- **FX:** JPY −6% vs VND YoY → có bản constant-currency.

---

## 0. Chốt (TL;DR — đọc 30 giây)

- **Transfer iOS: YoY −15,8% / PoP +2,3% (tổng đơn 149=149).** Nhưng "phẳng" là ảo: **đơn mới +5% che renew −16% (PoP).**
- **CR iOS ~PHẲNG YoY** (ex-sale 5,69%→5,93%) — con số thô "−25%" chỉ do đáy 2025 có tuần Sale60. → iOS **không** có vấn đề chuyển đổi như Android.
- **ARPPU đi ngang (+0,6%) dù giá tăng:** giá/đơn tăng mọi nhóm (RATE +45K) nhưng user dịch xuống gói ngắn rẻ + VV-share 71%→58% (MIX −42K) → triệt tiêu.
- **Tín hiệu THẬT của iOS = RENEW rụng** (−14% YoY / −16% PoP) — khớp giả thuyết substitution (ChatGPT/AI tác động retention/renew, không phải install). **KHÔNG dùng install để loại giả thuyết Product.**
- **Hành động:** iOS **theo dõi retention/renew, KHÔNG buông**; chỉ nói ở tầng **Transfer** (Admob ½ doanh thu, chưa kéo). Ưu tiên nguồn lực vẫn là **Android**.

---

## 1. Exec Summary — iOS: acquisition ổn, nhưng RENEW của tệp cũ đang rụng (cảnh báo), KHÔNG phải "iOS vô sự"

**Transfer iOS: YoY −15,8% (cc −10,4%); PoP +2,3% (tổng số đơn 149 = 149).** Nhưng đọc kỹ thì bức tranh KHÔNG phải "ổn":

- **YoY "giảm" phần lớn do đáy so sánh = tuần sale 2025.** Bỏ 05–06/8/2025, CR 2025 = **5,69%** ≈ 2026 **5,93%** → **CR gần như phẳng YoY** (con số thô "−25%" là ảo do sale). *(chờ Product xác nhận spike = sale)*
- **NHƯNG renew đang rụng — dấu hiệu thật, không do sale:** PoP **đơn mới +5% mà renew −16%** (37→31); YoY new −17% / renew −14%. Tổng phẳng chỉ vì **đơn mới che renew rụng**. Renew là chỉ báo **dẫn** của retention/LTV.
- **Đây lại KHỚP giả thuyết substitution (ChatGPT/AI) — không bị bác.** User = install (cài mới) tăng nhẹ, nhưng substitution tác động ở **retention/renew của base cũ**, đúng chỗ iOS đang yếu. **Không dùng install để loại giả thuyết sản phẩm.**
- **Giá hiệu dụng Lifetime CÓ tăng** (bỏ mức giảm-60%) + **user dịch xuống gói ngắn rẻ** — cả hai là tín hiệu cầu yếu, không trung tính (xem §4).

**Một dòng:** iOS **không có cú sập doanh thu như Android**, nhưng **renew/tệp trả tiền cũ đang bào mòn** dưới lớp vỏ "tổng đơn phẳng" — cần theo dõi retention + kéo Admob, KHÔNG kết luận "iOS vô sự" chỉ trên Transfer 8 ngày.

---

## 2. Daily User & CR + Attribution (User/CR là dải)

| Ngày (2026) | User | Số đơn | CR |
|---|--:|--:|--:|
| 01/08 | 277 *(thật)* | 13 | 4,69% |
| 02/08 | 339 *(thật)* | 18 | 5,31% |
| 03/08 | 315 *(thật)* | 20 | 6,35% |
| 04/08 | 326 *(thật)* | 31 | 9,51% |
| 05–08/08 | 314 *(ước, mỗi ngày)* | 20/23/10/14 | 3,2–7,3% |
| **Tổng** | **≈2.514 (ước)** | **149** | **≈5,93% (ước)** |

**Attribution (số cứng in đậm; User/CR là dải do User ước):**

| Yếu tố | YoY | PoP | Ghi chú |
|---|--:|--:|---|
| **Số đơn** | **−16,3%** (new −17%, renew −14%) | **0%** (new +5%, renew −16%) | Số cứng |
| **Doanh thu** | **−15,8%** (cc −10,4%) | **+2,3%** | Số cứng |
| ARPPU | +0,6% | +2,3% | Số cứng — PHẲNG |
| User | ~+12% *(ước, dải −0…+20%)* | ~phẳng…−10% *(imprecise)* | Ước |
| CR | ~−25% thô / **~phẳng ex-sale** | ~phẳng…+11% | Số dư; ex-sale mới là thước đúng |

> **CR ex-sale (thước đúng):** 2025 bỏ tuần sale = **5,69%** vs 2026 **5,93%** → **CR phẳng YoY**. Con số "−25%" chỉ vì 2025 gộp 2 ngày sale CR 13–15%.

---

## 3. Số cứng — YoY & PoP

| Chỉ số (Transfer) | 1–8/8/2026 | 1–8/8/2025 | **YoY** | 24–31/7/2026 | **PoP** |
|---|--:|--:|--:|--:|--:|
| Doanh thu (VND) | 65.194.546 | 77.386.991 | **−15,8%** | 63.703.256 | **+2,3%** |
| — constant-currency | | | −10,4% | | ~+2% |
| Số đơn (tổng) | 149 | 178 | −16,3% | 149 | 0% |
| — đơn MỚI | 118 | 142 | −16,9% | 112 | **+5,4%** |
| — đơn RENEW | 31 | 36 | −13,9% | 37 | **−16,2%** |
| ARPPU | 437.547 | 434.758 | +0,6% | 427.539 | +2,3% |
| Renew doanh thu | 6,70tr | 8,05tr | −16,6% | 7,83tr | −14,4% |

**⚠️ Renew rụng cả 2 chiều** (đơn & doanh thu) — bị "tổng đơn 149=149" che. Đây là tín hiệu retention/LTV, không phải sale-artifact.

---

## 4. Cơ cấu gói & chiết khấu (chi tiết)

### 4.1 Theo nhóm (rev / đơn / giá/đơn / share đơn)

| Nhóm | 2025 (1–8/8) | 2026 (1–8/8) | 24–31/7/2026 |
|---|---|---|---|
| **Vĩnh viễn** | 64,45tr / 126 / 511.520 / **70,8%** | 47,73tr / 86 / 554.986 / **58,1%** | 46,89tr / 86 / 545.288 / 57,7% |
| Gói năm | 9,07tr / 22 / 412.216 / 12,4% | 9,16tr / 21 / 436.293 / 14,2% | 10,65tr / 25 / 426.174 / 16,8% |
| Tháng/ngắn | 3,87tr / 30 / 128.889 / 16,9% | 7,83tr / 41 / 190.941 / **27,7%** | 6,15tr / 38 / 161.950 / 25,5% |

### 4.2 Vĩnh viễn theo bậc chiết khấu — YoY (mấu chốt)

| Bậc giảm | 2025 (đơn / giá/đơn) | 2026 (đơn / giá/đơn) |
|---|--:|--:|
| **Giảm 60%** | **72 / 444.912** | 3 / 386.777 |
| Giảm 50% | 30 / 523.314 | 29 / 519.060 |
| Giảm 40% | 6 / 573.701 | 3 / 590.820 |
| Giảm 30% | 17 / 718.695 | 6 / 706.862 |
| **Không giảm ("sal")** | 1 / 1.058.475 | **45 / 566.713** |

→ 2025: 57% đơn lifetime ở **giảm-60% (445K)**. 2026: 52% ở **không-giảm (567K)**, chỉ 3 đơn ở 60%. **Giá hiệu dụng Lifetime CÓ tăng** (445K → 567K ở SKU chủ lực; blended +8,5%).

### 4.3 ARPPU: RATE (tăng giá) vs MIX (downtrading) — vì sao ARPPU không lên dù giá tăng

ΔARPPU YoY (434.758 → 437.294 = **+0,6%**):

| Nhóm | RATE (giá/đơn) | MIX (đổi cơ cấu) |
|---|--:|--:|
| Vĩnh viễn | +28.013 (giá +8,5%) | **−67.608** (share 71%→58%) |
| Tháng/ngắn | +13.824 (giá +48%) | +17.349 (share 17%→28%) |
| Gói năm | +3.196 (+5,8%) | +7.762 |
| **TỔNG** | **RATE +45.033** | **MIX −42.497** |

> **Giải nghịch lý "giá tăng nhưng ARPPU không lên":** giá/đơn tăng ở mọi nhóm → nếu giữ cơ cấu, ARPPU đã +~10% (RATE). Nhưng cơ cấu **dịch khỏi Vĩnh viễn đắt (71%→58%) sang gói ngắn rẻ (17%→28%)** → −~10% (MIX). Hai lực gần triệt tiêu → ARPPU +0,6%. **Downtrading xuống gói rẻ = LTV/user thấp hơn = tín hiệu cầu/cam kết yếu**, KHÔNG trung tính. (Cùng chuẩn đọc với Android.)

### 4.4 Per-SKU đổi nhiều nhất

**YoY:** `forever.global.sale60` 67→1 (−66), `global.sale50` 26→4 (−22), `global.sale30` 15→1 (−14), `ai.monthly` 8→1 (−7) · lên: `expensive.sal` 0→45, `expensive.sale50` 0→23, `premium.3month.expensive` 0→21.
**PoP (đều nhỏ):** `3month.expensive` 15→21 (+6), `expensive.sal` 51→45 (−6), `ai.expensive.yearly50` 7→3 (−4) → dịch lặt vặt.

---

## 5. Root cause

**① YoY "giảm" phần lớn do đáy 2025 chứa tuần sale (05–06/8) (🟡 Likely — chờ Product xác nhận spike).**
- 📊 Tuần sale CR 13–15% (User không spike, đơn spike) → CR 2025 full 7,9% bị bơm. Ex-sale CR 2025 = 5,69% ≈ 2026 5,93% → **CR phẳng YoY**. Nếu spike là institutional purchase (không phải sale) thì −16% là thật → **cần Product xác nhận**.

**② RENEW của tệp cũ đang rụng — tín hiệu THẬT (🟡 Likely).**
- 📊 Renew đơn −16% PoP / −14% YoY; renew doanh thu −14…−17%. Không giải thích được bằng sale. Là early-warning retention/churn.

**③ Downtrading + giá hiệu dụng Lifetime tăng (🟡 Likely).**
- 📊 Share Vĩnh viễn 71%→58%, gói ngắn 17%→28%; giá Lifetime 445K→567K. Cầu ở mức giá cao yếu đi.

**④ Giả thuyết product/AI substitution — KHÔNG bị loại (giữ mở, ⚠️).**
- Install (User) tăng KHÔNG bác được substitution (substitution tác động ở retention/renew — đúng chỗ iOS đang yếu ở ②). Cần đo retention/engagement + Admob của cohort cũ. Route Product.

**Trả lời "ARPPU tăng làm yếu mua?" (iOS):** ARPPU blended phẳng, nhưng **giá hiệu dụng Lifetime CÓ tăng** (bỏ sale-60%) và **user dịch xuống gói rẻ** — nhất quán với "giá cao hơn → cầu/CR ở phân khúc cao yếu đi". Cần A/B để chốt nhân quả.

---

## 6. So sánh Android vs iOS (JP)

| | **Android** | **iOS** |
|---|--:|--:|
| Transfer 2026 (8d) | 15,1 tr | **65,2 tr** |
| YoY Re | −55,7% | −15,8% (phần lớn do sale 2025) |
| PoP Re | −34,1% (giảm thật) | +2,3% (tổng phẳng) |
| Đơn mới YoY | — | −17% |
| Renew | giảm | **giảm (−14% YoY, −16% PoP)** |
| CR ex-sale YoY | giảm thật | ~phẳng |
| ARPPU | +26% (rate) | +0,6% (rate + = mix −) |

- **Chung:** cả 2 nền có tuần sale 2025 (05–06/8) làm đáy YoY; cả 2 có renew rụng.
- **Khác:** Android **giảm thật diện rộng** (PoP −34%, cả user & CR & giá); iOS **acquisition/CR ổn hơn** nhưng **renew đang bào mòn**. → Android là ưu tiên cấp bách; iOS là **theo dõi retention**, KHÔNG "buông".

---

## 7. Đề xuất / Action (kèm cơ chế + điều kiện falsify)

| # | Hành động | Owner | Cơ chế / điều kiện falsify |
|---|---|---|---|
| 1 | **Ưu tiên Android** (giảm thật, diện rộng) — nhưng gốc Android nghi Product (regression/billing) → route **Product/Monetization**, không chỉ ngân sách MKT | Leader MKT + Product | Falsify: nếu Android suy giảm do acquisition MKT (CPI/mix) chứ không phải product → đổi hướng |
| 2 | **iOS: theo dõi RENEW/retention hàng tuần** (không buông); điều tra vì sao renew −16% PoP | Performance / Product | Falsify: nếu renew hồi ở kỳ ≥30 ngày → hạ mức cảnh báo |
| 3 | **Kéo Admob iOS YoY** (½ doanh thu, đang mù) + retention/engagement cohort cũ để kiểm giả thuyết substitution ④ | Extractor / Product | Nếu Admob + retention iOS ổn → loại ④ |
| 4 | **Xác nhận bản chất spike 05–06/8/2025** (sale theo lịch? institutional? pull-forward?) — quyết định "−16% là ảo hay thật" | Monetization / Product | Nếu institutional → −16% YoY là thật, xem lại toàn bộ §1 |
| 5 | **Kéo đủ 8/8 ngày User iOS T8 thật** để đóng dải User/CR (đang ước 4/8 ngày) | Extractor | — |

---

## 8. Caveat & Data Gap

- ⚠️ **User iOS 2026 ước (4/8 ngày)** → CR là số dư; User/CR trình theo dải. Đơn & Re là số cứng.
- ⚠️ **User 24–31/7 imprecise** (CR làm tròn) → PoP User/CR không chốt được; chỉ chắc "tổng đơn 149=149, Re +2%".
- ⚠️ **Ex-spike/ex-sale áp CHO CẢ 2 kỳ** để không bất đối xứng; nhưng bản chất spike 2025 **chưa Product xác nhận**.
- ⚠️ **Admob loại** (½ doanh thu iOS, YoY chưa biết) → mọi phát biểu chỉ ở tầng **Transfer**, KHÔNG tầng tổng doanh thu iOS.
- ⚠️ **Mẫu nhỏ 8 ngày** (149–178 đơn; sub-metric renew 31–37, package mix chênh ~10 đơn) → % là chỉ báo, chưa phải xu hướng; **không ra quyết định reallocation cứng trên 8 ngày**. Cần cửa sổ ≥30 ngày / theo chu kỳ JLPT (đầu T8 là vùng trũng).
- ⚠️ **"CR" trộn đơn mới + renew** ở tử số / install ở mẫu số → nên tách "CR mới" khi có funnel install→mua.
- ⚠️ **Discount% suy từ tên SKU**, chờ Product xác nhận.

---

## 9. The Evil — Phản biện (Brutal, bản 1 = Flawed 3/10) & xử lý

| Lỗi Critical/Major The Evil nêu | Xử lý bản này |
|---|---|
| Dùng install (+12%) để bác product/AI = sai tầng (substitution ở retention/renew) | ✅ Gỡ; giữ ④ mở, route Product |
| Renew giảm (−16% PoP/−14% YoY) bị che sau "149=149" | ✅ Đưa new/renew lên §1/§3; renew = tín hiệu chính |
| User +12%/CR −25% là ước, trình như số cứng | ✅ Trình dải; chốt cứng chỉ Đơn/Re |
| Ex-spike bất đối xứng (loại 2025, không quét 2026); "spike=sale" chưa verify | ✅ Áp cả 2 kỳ; đưa ex-sale CR; flag chờ Product |
| CR −25% là số dư/tautology | ✅ Thay bằng CR ex-sale (5,69% vs 5,93% phẳng) |
| Admob ½ doanh thu, Exec claim tầng tổng (vi phạm Rule 4) | ✅ Hạ claim xuống "Transfer iOS", route Admob |
| Reallocation trên 8 ngày / n nhỏ / bỏ mùa vụ JLPT | ✅ Action #2 hạ xuống "theo dõi"; caveat cửa sổ ≥30 ngày |
| Simpson: blended che tăng giá Lifetime + downtrading; đọc lệch với Android | ✅ §4.3 đọc theo tier; downtrading = tín hiệu cầu yếu |
| Action #1 thiếu cơ chế + falsify lệch mục tiêu | ✅ Gắn cơ chế + route Product + falsify trúng hành động |
| Mâu thuẫn "3 yếu tố phẳng PoP" vs User −10% | ✅ Bỏ "3 phẳng"; chỉ chốt Đơn/Re phẳng |
| "Sale bơm CR" chưa decompose | ✅ Đã kiểm: User 5–6/8 KHÔNG spike, chỉ đơn → sale bơm CR đúng |

**Kill question còn treo (Action #4):** spike 05–06/8/2025 là sale hay institutional? — quyết định "−16% YoY là ảo hay thật".
