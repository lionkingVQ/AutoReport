# Báo cáo Paid Ads — Mazii (tiếng Nhật) — Tuần 1 + Tuần 2 tháng 4/2026

| Mục | Giá trị |
|---|---|
| Report Date | 2026-04-13 |
| Period | W1 (01–07/04/2026) + W2 (08–12/04/2026) — **12 ngày** (W2 thiếu 2 ngày do data đến 12/04) |
| So sánh | Liền kỳ: **Mar 20–31/2026** (12 ngày) · YoY: **Apr 1–12/2025** (12 ngày) |
| Nguồn dữ liệu | `Raw Data/UA/Paid Ads/Cleaned/paid_ads_all_cleaned.csv` |
| Phân tích bởi | ua-paid-ads-specialist (Claude) |
| Yêu cầu bởi | UA - TrungDT |

**Caveat về period:** W2 chỉ có 5 ngày data (08–12/04). Khi so sánh W1 vs W2 dùng **daily run rate**, không dùng tổng tuyệt đối.

---

## 1. Executive Summary (TL;DR)

**3 điểm đáng chú ý nhất:**

1. **Toàn cảnh 12 ngày đầu T4 đi ngang so với 12 ngày cuối T3:** Spend 83.4M (−4.7% PoP), installs 17,160 (−9.2% PoP), CPI tăng từ 4,630 → **4,861 (+5%)**. Không có cú sốc cấp báo động trong 2 tuần.
2. **Dịch chuyển kênh rõ rệt PoP:** ASA tăng share 39.5% → **55.4%** (+33% spend absolute), Google giảm 42.9% → 34.6% (−23%), Facebook giảm 17.6% → 10.1% (−45%). TikTok = 0 (tạm dừng từ 16/03). **Ngân sách đang đổ vào ASA iOS.**
3. **JP gánh 51.4% budget (42.9M) với CPI 9,976** — cao nhất trong nhóm "có quy mô". ASA JP scale +53% PoP nhưng CPI +16% → **diminishing returns đang tái diễn** giống pattern T3–T12/2025 đã ghi trong KB. Google Android JP bị cắt một nửa (19M → 9.1M) — cần xác minh đây có phải chủ đích không.

**YoY cảnh báo:** Spend Apr 1–12/2026 chỉ bằng **20.6%** cùng kỳ 2025 (83.4M vs 404.9M), installs chỉ bằng **10.7%** (17,160 vs 160,986), CPI **+93%** (2,515 → 4,861). Nguyên nhân cấu trúc: 2025 có Google GLOBAL campaign (48M, 29,785 inst) và TikTok active (5.6M); 2026 đã tắt hoàn toàn. **Cần confirm với UA Leader đây có phải chủ đích budget cut hay bất thường.**

**W1 vs W2** không có khác biệt lớn: daily run rate W1 = 6.86M/day (1,439 inst), W2 = 7.08M/day (1,417 inst). Spend nhích +3.2%, installs −1.5%, CPI +4.8%. Không trigger rule >20% PoP.

---

## 2. Bảng tổng quan — So sánh 3 kỳ

### 2.1 Tổng thể

| Kỳ | Spend (VND) | Installs | CPI | Kênh mix (Spend%) |
|---|---:|---:|---:|---|
| **Apr 1–12/2026 (current)** | 83,422,670 | 17,160 | 4,861 | ASA 55.4% · GG 34.6% · FB 10.1% |
| Mar 20–31/2026 (liền kỳ) | 87,543,065 | 18,907 | 4,630 | ASA 39.5% · GG 42.9% · FB 17.6% |
| Apr 1–12/2025 (YoY) | 404,928,340 | 160,986 | 2,515 | GG 85.2% · FB 6.8% · ASA 6.6% · TT 1.4% |
| Δ PoP | −4.7% | −9.2% | +5.0% | ASA ↑ · GG ↓ · FB ↓ |
| Δ YoY | −79.4% | −89.3% | +93.3% | Cắt GG + TT, đẩy ASA |

### 2.2 Theo thị trường (install only)

| Market | Spend W1+W2 | Inst | CPI | Share% | Spend PoP | CPI PoP |
|---|---:|---:|---:|---:|---:|---:|
| **JP** | 42,915,417 | 4,302 | **9,976** | 51.4% | +1.0% | +13.3% |
| **TW** | 20,461,211 | 1,678 | **12,194** | 24.5% | −24.2% | +25.7% |
| **ID** | 8,578,584 | 8,100 | **1,059** | 10.3% | +5.3% | +4.1% |
| **US** | 6,645,246 | 428 | **15,526** | 8.0% | +28.8% | +24.0% |
| **VN** | 4,758,972 | 2,625 | **1,813** | 5.7% | +0.9% | +10.4% |
| HK | 63,240 | 27 | 2,342 | 0.1% | +186% | −68% |

**Đọc bảng:**
- **ID + VN** là 2 market rẻ nhất (CPI < 2,000) — 16% spend nhưng **62% installs (10,725/17,160)**.
- **JP + TW + US** = 83.9% spend nhưng chỉ 38% installs. CPI cao gấp 6–15x so với ID.
- TW là market duy nhất **co spend −24% PoP VÀ CPI tăng 26%** → đang cắt đồng thời hiệu suất xấu.

### 2.3 Theo kênh (tất cả market)

| Kênh | Spend | Inst | CPI | Share% |
|---|---:|---:|---:|---:|
| Apple Search Ads | 46,187,895 | 5,421 | 8,520 | 55.4% |
| Google Ads | 28,837,944 | 11,268 | **2,559** | 34.6% |
| Facebook Ads | 8,396,831 | 471 | 17,828 | 10.1% |

**Google vẫn là kênh hiệu quả nhất về CPI** (2,559) nhưng đã giảm 23% spend so với Mar. ASA đang được đẩy mạnh dù CPI cao gấp 3.3x Google. Facebook chỉ còn chạy ở TW.

---

## 3. So sánh Tuần 1 vs Tuần 2

### 3.1 Daily run rate (để tương đương số ngày)

| Metric | W1 (7d) | W2 (5d) | Δ (%) |
|---|---:|---:|---:|
| Spend / day | 6,858,517 | 7,082,610 | **+3.3%** |
| Installs / day | 1,439 | 1,417 | −1.5% |
| CPI | 4,766 | 4,997 | **+4.8%** |

**Daily trend raw:**
| Ngày | Spend | Inst | CPI |
|---|---:|---:|---:|
| 01/04 | 6.94M | 1,551 | 4,474 |
| 02/04 | 6.89M | 1,419 | 4,858 |
| 03/04 | 6.29M | 1,347 | 4,667 |
| 04/04 (T7) | 6.44M | 1,388 | 4,640 |
| 05/04 (CN) | 6.59M | 1,409 | 4,680 |
| 06/04 | 7.01M | 1,467 | 4,779 |
| 07/04 | **7.84M** | 1,492 | 5,257 |
| 08/04 | 7.46M | 1,426 | 5,230 |
| 09/04 | 7.37M | 1,449 | 5,083 |
| 10/04 | 7.08M | 1,431 | 4,948 |
| 11/04 (T7) | 6.48M | 1,364 | 4,750 |
| 12/04 (CN) | 7.03M | 1,417 | 4,961 |

**Nhận xét:**
- Không có ngày outlier (spend dao động ±10%, installs ±8%).
- Không thấy hiệu ứng cuối tuần rõ rệt.
- 07/04 là peak spend, 03/04 là đáy — không phải pattern có chu kỳ.

### 3.2 W1 vs W2 theo market (daily run rate)

| Market | W1 spend/day | W2 spend/day | Δ spend/day | W1 inst/day | W2 inst/day | Δ inst/day |
|---|---:|---:|---:|---:|---:|---:|
| JP | 3.50M | 3.68M | +5.1% | 360 | 356 | −1.2% |
| TW | 1.67M | 1.76M | +5.6% | 135 | 146 | +8.2% |
| ID | 0.72M | 0.71M | −1.0% | 675 | 675 | ±0% |
| US | 0.56M | 0.54M | −3.8% | 37 | 34 | −8.6% |
| VN | 0.40M | 0.39M | −4.6% | 229 | 204 | −10.8% |

**Flag:** VN installs/day giảm 11% W1→W2 dù spend chỉ giảm 4.6% → hiệu suất VN W2 xấu đi. Cần theo dõi nếu tuần tới tiếp tục.

---

## 4. Deep-dive theo thị trường

### 4.1 JP — 51.4% budget, CPI 9,976

**Theo platform × kênh (Apr 1–12):**
| Platform | Kênh | Spend | Inst | CPI | CTR% |
|---|---|---:|---:|---:|---:|
| iOS | ASA | 33,826,005 | 3,162 | **10,698** | 15.15 |
| Android | Google | 9,089,412 | 1,140 | 7,973 | 1.86 |

**So sánh với liền kỳ (Mar 20–31):**
| Bucket | Mar spend | Apr spend | Δ spend | Mar CPI | Apr CPI | Δ CPI |
|---|---:|---:|---:|---:|---:|---:|
| iOS ASA | 22.2M | 33.8M | **+52.6%** | 9,258 | 10,698 | +15.6% |
| Android GG | 19.0M | 9.1M | **−52.1%** | 7,916 | 7,973 | +0.7% |
| iOS FB | 1.4M | 0 | −100% | 35,220 | — | — |

**ASA JP — breakdown theo bucket từ campaign_name:**
| Bucket | Spend | Inst | CPI | Share% |
|---|---:|---:|---:|---:|
| **Category** | 11.71M | 533 | **21,961** | 34.6% |
| **Brand** | 11.32M | 1,883 | 6,009 | 33.5% |
| JLPT | 7.48M | 504 | 14,836 | 22.1% |
| Discovery MAX | 3.33M | 242 | 13,752 | 9.8% |

**Đọc sâu:**
- **Brand JP** (campaign `JP_MA_brand 7/3`) là bucket hiệu quả nhất: CPI 6,009, CTR 46.3% — chiếm 33.5% spend nhưng tạo ra 59.5% installs ASA JP. Brand keyword thường cannibalize organic, cần check ratio theo KB `ua-health-review-jp-ios`.
- **Category JP** (campaign `JP_MA_Trungdt_Category 6/4`) mới launch đầu T4, đã chi 11.7M nhưng CPI 21,961 (gấp 2x trung bình ASA JP). CTR chỉ 9.26%. Campaign mới → chưa qua learning phase nhưng cần đặt ngưỡng dừng nếu không cải thiện.
- **JLPT JP** CPI 14,836 vẫn đắt hơn kỳ T9–T11/2025 (theo KB ua-health-review). Lưu ý: JP tháng 4 là **bắt đầu mùa JLPT July prep** (peak T4–T6 theo KB), search volume tăng → có thể CPC bid tăng theo.
- **Google Android JP** cắt 52% spend PoP, CPI không cải thiện (7,973 vs 7,916). Không rõ đây là chủ đích giảm budget hay một campaign đã end.

> **⚠️ Observation confidence ✅, Hypothesis confidence ⚠️:** Pattern "ASA scale up → CPI degrade" trùng với finding từ KB (`insights/jp.md`: ASA CPI từ 6,104 → 11,437 khi scale x2.4 trong 2025). **Chưa đủ data 2 tuần để kết luận quy luật lặp lại** — nhưng signal đang bật.

### 4.2 TW — 24.5% budget, CPI 12,194 xấu đi

**Theo kênh:**
| Kênh | Spend | Inst | CPI | CTR% |
|---|---:|---:|---:|---:|
| FB | 8,396,831 | 471 | **17,828** | 1.48 |
| ASA | 6,988,020 | 559 | 12,501 | 11.09 |
| Google | 5,076,360 | 648 | 7,834 | 2.12 |

**So với liền kỳ:**
- Tổng TW spend: 27.0M → 20.5M (−24%), inst 2,784 → 1,678 (−40%), CPI 9,698 → 12,194 (+26%).
- FB TW: 14.0M → 8.4M (−40% spend), CPI 9,963 → 17,828 (**+79%** — xấu đi rõ rệt). Chỉ còn 1 adgroup "New App promotion Ad set" đang chạy.
- ASA TW bucket: Brand chỉ 9.5% spend (CPI 4,171), 90.5% còn lại là "Other" — campaign name chưa tag brand/comp/cat rõ. CPI "Other" = 15,812.
- Google TW: 5.5M → 5.1M (ổn), CPI 6,882 → 7,834 (+14%).

**Nghi ngờ:** FB TW creative có thể đã fatigue. KB chưa có note về creative refresh TW. Cần check với team TW.

### 4.3 ID — 10.3% budget, CPI 1,059 ổn định

- 100% Google Ads (iOS only), không chạy ASA/FB/TikTok.
- Spend 8.58M (+5% PoP), CPI 1,059 (gần như không đổi 1,017 → 1,059).
- CTR 4.08% — cao cho Google Ads.
- Lưu ý KB `insights/global.md`: ID có **Ramadan + Eid** di động. Ramadan 2026 bắt đầu ~18/02, Eid khoảng 20/03. Tháng 4/2026 đã qua Ramadan → không còn seasonality negative.

### 4.4 US — 8.0% budget, CPI 15,526 (cao nhất)

- Google: 4.8M, 288 inst, CPI **16,800**.
- ASA: 1.8M, 140 inst, CPI 12,907, 100% "Other" bucket (không có Brand tagging).
- PoP: Spend +29% nhưng CPI +24% — scale up mà hiệu suất xấu đi đồng thời.
- Không có channel nào ở US đạt CPI dưới 10,000 VND ($0.40).

**Hỏi:** Mục tiêu của US market là gì? Test localization? Brand presence? Acquisition volume? CPI này không bền vững nếu là acquisition target thuần.

### 4.5 VN — 5.7% budget, CPI 1,813 (ASA CTR 22.5%!)

| Kênh | Spend | Inst | CPI | CTR% |
|---|---|---:|---:|---:|---:|
| ASA | 3.50M | 1,533 | 2,286 | **22.53** |
| Google | 1.26M | 1,092 | 1,150 | 4.85 |

- ASA VN Brand bucket: spend 1.59M, **1,128 inst, CPI 1,411** — cực kỳ hiệu quả.
- Google VN: CPI 1,150 — hiệu quả nhất tất cả Google campaign.
- PoP: Spend flat, CPI +10% (1,642 → 1,813) — nhẹ.
- VN W1→W2: installs/day −11% dù spend giảm ít → cần theo dõi.

### 4.6 HK — noise, bỏ qua

63K spend, 27 installs. Không đủ quy mô để phân tích.

---

## 5. Nhận định

### 5.1 Những gì dữ liệu nói rõ (✅ Observation, confidence cao)

1. **Chiến lược kênh đã dịch chuyển từ Mar → Apr:** ASA +33% spend, Google −23%, FB −45%. Không rõ đây có phải chủ đích hay do bid/budget settings.
2. **Hiệu quả tổng đi ngang PoP**, không sốc. CPI +5% là dao động bình thường.
3. **JP và TW đang gánh CPI cao nhất** trong nhóm market có quy mô. Cả 2 đều có CPI tăng PoP.
4. **ID và VN tiếp tục là 2 market ROI tốt nhất**, không cần can thiệp.
5. **ASA Category JP mới launch 06/04 chi tới 11.7M nhưng CPI 21,961** — gấp đôi trung bình ASA JP. Cần learning thêm nhưng phải đặt threshold.

### 5.2 Những gì chỉ là giả thuyết (⚠️ Assumption, chưa verify)

1. **ASA JP scale up → CPI degrade** — trùng pattern 2025 từ KB nhưng 12 ngày data chưa đủ kết luận chu kỳ lặp lại. Cần theo dõi 2–4 tuần tới.
2. **FB TW creative fatigue** — CPI +79% PoP là rất mạnh, nhưng cũng có thể do audience/bid change không phải creative.
3. **VN installs/day giảm W2** — 5 ngày chưa đủ kết luận xu hướng.
4. **YoY spend −79% là chủ đích** — chưa confirm với UA Leader. Có thể là: (a) budget cut do Re giảm, (b) tạm dừng Google GLOBAL + TikTok để optimize, (c) bất thường cần xử lý.

### 5.3 Bối cảnh seasonal (từ KB)

- **JLPT July prep season bắt đầu T4** — search volume cho JLPT kw tăng → CPC có thể đẩy CPI lên.
- **JP Golden Week cuối T4–đầu T5** — Edu app AU giảm trong kỳ nghỉ. Nếu đang push spend nặng, hiệu suất có thể xấu đi thêm từ tuần 4 T4.
- **JLPT Test AI Sensei** (KB ghi) đang scale trên JP — nếu app này bắt đầu ASA aggressively sẽ đẩy competition keyword JLPT lên cao.

---

## 6. Action đề xuất

> Phân loại theo priority: **P0** = làm trong tuần này · **P1** = tuần sau · **P2** = theo dõi tiếp.

### P0 — Tuần này (14–20/04)

| # | Action | Market | Owner | Lý do |
|---|---|---|---|---|
| 1 | **Verify YoY spend −79%**: chủ đích budget cut hay bất thường? | Global | UA Leader | 405M → 83M là structural change, cần context trước khi đánh giá performance |
| 2 | **Set threshold cho ASA Category JP** `JP_MA_Trungdt_Category 6/4`: nếu CPI không xuống dưới 15,000 trong 5 ngày tới → pause hoặc giảm bid 30% | JP | TrungDT | CPI 21,961 đang gấp đôi trung bình ASA JP, chi 11.7M/12 ngày |
| 3 | **Review FB TW** `New App promotion Ad set`: check creative age + CTR trend 14 ngày. Nếu CTR < 1.5% + fatigue signal → refresh creative | TW | TrungDT | CPI +79% PoP, CTR 1.48% — tín hiệu fatigue rõ |
| 4 | **Xác nhận Google Android JP −52% spend**: chủ đích hay campaign đã end/budget exhausted? | JP | TrungDT | Spend cắt 52% mà CPI không cải thiện → có lý do cần biết |

### P1 — Tuần sau (21–27/04)

| # | Action | Market | Owner | Lý do |
|---|---|---|---|---|
| 5 | **Reallocate budget US → ID+VN nếu US không có strategic reason**: 8% budget ở CPI 15,526, ID+VN CPI < 2,000 | Cross-market | UA Leader | US acquisition không bền về CPI; ID/VN có runway để scale |
| 6 | **Test scale ID Google +20%** trong 1 tuần: CPI 1,059 đang rất thấp, có thể có headroom | ID | TrungDT | Rẻ nhất trong các market có quy mô, 100% Google — room để test |
| 7 | **Standardize campaign_name tagging TW + US**: hiện TW ASA 90% là "Other", US 100% "Other" — không thể phân tích Brand/Cat/Comp | TW, US | TrungDT | Blind spot cho analytics; áp convention JP_MA_brand / _category_ / _comp_ |
| 8 | **Preview Golden Week JP (29/04–05/05)**: chuẩn bị giảm bid aggressive hoặc chuyển sang brand awareness format trong kỳ nghỉ | JP | TrungDT | KB ghi AU giảm trong kỳ nghỉ edu app; push hard lúc này lãng phí |

### P2 — Theo dõi

| # | Action | Market | Owner | Lý do |
|---|---|---|---|---|
| 9 | Theo dõi **ASA JP 4 tuần**: nếu CPI tiếp tục tăng khi scale → replicate pattern 2025 → quyết định cap spend ASA JP | JP | TrungDT | Hypothesis ⚠️ cần thêm data để verify |
| 10 | Theo dõi **VN installs/day** 2 tuần tới: nếu trend giảm tiếp → investigate | VN | TrungDT | W1→W2 −11%, 5 ngày chưa đủ kết luận |
| 11 | Theo dõi **JLPT Test AI Sensei**: check weekly rank JP JLPT keywords | JP | ASO Specialist | KB flag entrant đang scale 60x/10 tháng |
| 12 | Reconnect với finding KB **AppReferrer JP −63% Q1→Q2/2025**: nếu cross-promotion Todaii/Migii đã dừng → paid phải gánh thêm → ảnh hưởng CPI trend | JP | UA Leader | KB gợi ý referral source đã mất — cần điều tra |

---

## 7. Data gap & caveat

- **W2 chỉ có 5 ngày** (08–12/04). Phân tích W1 vs W2 dùng daily run rate, không phải tổng.
- **Revenue/ROAS chưa đưa vào**: report này chỉ đo CPI và install volume. Để đánh giá ROI thật cần match với ARPPU và Transfer per source — data ở `Business Metrics/`, chưa join vào.
- **Campaign name tagging không đồng nhất**: TW + US ASA chưa tag brand/comp/cat → không thể phân tích bucket.
- **YoY bị distort cấu trúc**: 2025 có Google GLOBAL campaign (48M, 30K inst) và TikTok active — 2026 đã tắt. So sánh YoY tổng không apples-to-apples cho channel level.
- **Độ nhiễu cuối tháng**: data 13/04 (hôm nay) có thể chưa complete khi xuất → không lấy vào. 12/04 dùng làm cutoff.

---

*Report generated: 2026-04-13 · Next review: 20/04/2026 sau khi có full W3 data*
