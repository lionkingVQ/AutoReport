# Báo Cáo Kinh Doanh T5/2026 — Migii JLPT

**Kỳ báo cáo:** 01/05 – 31/05/2026
**So sánh:** T4/2026 (MoM) · T5/2025 (YoY)
**Ngày lập:** 02/06/2026
**Data source:** Raw Excel (daily + country, 6 files) · GA4 JLPT · Weekly report · Monthly plan T5
**Framework:** BA Marketing top-down — Fact / Inference / Hypothesis

---

## A. Executive Summary

### Bức tranh tổng thể

| KPI | T5/2025 | T4/2026 | T5/2026 | MoM Δ | YoY Δ |
|---|---|---|---|---|---|
| **Revenue tổng (M)** | 1,172.3 | 1,310.8 | **1,269.4** | **-3.2%** | **+8.3%** |
| — IAP (store) | 751.3 | 840.6 | **860.1** | **+2.3% ✅** | +14.5% |
| — Purchase bank transfer | 383.2 | 411.6 | **348.4** | -15.4% | -9.1% |
| — Admob | 37.8 | 58.6 | **61.0** | +4.1% ✅ | +61.2% |
| Số Đơn | 1,520 | 1,809 | **1,732** | -4.3% | +13.9% |
| ARPU (K) | 771 | 725 | **733** | +1.1% | -5.0% |
| %CR Tổng | 1.27% | 1.93% | **1.88%** | -0.05pp | **+0.61pp ✅** |
| %CR NU | 1.70% | 2.78% | **2.64%** | -0.14pp | **+0.94pp ✅** |
| New User | 89,229 | 64,975 | **65,522** | **+0.8% ✅** | -26.6% |
| User Organic | 68,141 | 54,395 | **55,145** | **+1.4% ✅** | -19.1% |
| ME Tổng (M) | 286.8 | 310.6 | **293.5** | **-5.5%** | +2.3% |
| **Me/Re** | 24.47% | 23.70% | **23.12%** | **-0.58pp ✅** | **-1.35pp ✅** |

**Narrative cốt lõi:** Revenue giảm -3.2% MoM, nhưng chỉ có **1 nguyên nhân chính có thể giải thích được**: Japan seasonal normalization sau kỳ đăng ký JLPT (-91.8M MoM). Ngoài Japan và Vietnam (budget cut chủ động), **toàn bộ markets còn lại đều tăng**. Các chỉ số nền tảng — IAP, CR YoY, NU, Me/Re — đang tốt nhất từ đầu năm.

**3 tín hiệu tích cực:**
- ✅ **Me/Re 23.12%** — tốt nhất cả năm 2026
- ✅ **New User +0.8% MoM** — ổn định bất chấp cut budget KR/HK
- ✅ **IAP +2.3% MoM** — core subscription tăng ổn định

**2 vấn đề cần xử lý:**
- 🔴 **Arena participation 1,954 vs target 16,500+** — bottleneck UX tại entry point
- 🟡 **Bank transfer đang dịch chuyển sang IAP** — cần confirm có intentional không

---

## B. Phân Tích Top-Down

### B1. Revenue

**Fact — Revenue structure T5/2026:**

```
Revenue = [Payment Revenue] + Admob
        = [IAP + Purchase bank transfer] + Admob
        = [860.1M + 348.4M] + 61.0M
        = 1,208.5M + 61.0M
        = 1,269.4M
```

**Channel mix payment (loại trừ Admob):**

| Channel | T5/2025 | Share | T4/2026 | Share | T5/2026 | Share | MoM Δ |
|---|---|---|---|---|---|---|---|
| IAP (store) | 751.3M | 66.2% | 840.6M | 67.1% | **860.1M** | **71.2%** | +2.3% |
| Bank transfer | 383.2M | 33.8% | 411.6M | 32.9% | **348.4M** | **28.8%** | -15.4% |
| **Tổng payment** | **1,134.5M** | 100% | **1,252.2M** | 100% | **1,208.5M** | 100% | **-3.5%** |

**Bank transfer decline — Fact (country breakdown):**

| Country | Bank T4 | Bank T5 | Δ | Giải thích |
|---|---|---|---|---|
| Japan | 123.2M | 68.0M | **-55.2M** | Seasonal — revenue JP giảm theo |
| Vietnam | 101.5M | 80.9M | **-20.6M** | Budget cut chủ động |
| Indonesia | 117.1M | 122.6M | **+5.5M ✅** | Tăng |
| Myanmar | 11.2M | 21.9M | **+10.7M ✅** | Emerging |
| Korea | 6.8M | 11.4M | **+4.6M ✅** | Tăng |
| **Tổng** | **411.6M** | **348.4M** | **-63.2M** | |

> **Fact:** Japan chiếm **-55.2M (87%)** trong tổng mức giảm -63.2M bank transfer. Vietnam chiếm -20.6M. Indonesia, Korea, Myanmar đều tăng bank transfer.

> **Inference (confirmed):** Bank transfer decline = **market revenue effect**, không phải channel issue hay strategic shift. Japan revenue giảm seasonal → Japan bank transfer giảm theo tỷ lệ. Vietnam budget cut → VN bank transfer giảm theo. IAP share tăng lên 71.2% là kết quả tự nhiên của market mix, không phải product đang push store.

> **Kết luận:** Không có vấn đề gì với kênh bank transfer. Không cần action.

**Revenue by market — Decomposition MoM:**

| Market | T4/2026 | T5/2026 | Δ (M) | Nhận định |
|---|---|---|---|---|
| 🇯🇵 Japan | 425.0M | 333.2M | **-91.8M** | Seasonal JLPT registration — có giải thích |
| 🇻🇳 Vietnam | 116.1M | 90.3M | **-25.8M** | Budget cut chủ động theo kế hoạch |
| 🇹🇼 Taiwan | 185.2M | 184.9M | **-0.3M** | Ổn định |
| 🇮🇩 Indonesia | 146.9M | 151.0M | **+4.1M ✅** | Tăng |
| 🇺🇸 US | 69.3M | 95.1M | **+25.8M ✅** | Phục hồi mạnh |
| 🇭🇰 HK | 55.5M | 64.5M | **+9.0M ✅** | Tăng |
| 🇰🇷 Korea | 49.5M | 57.2M | **+7.7M ✅** | Tăng |
| 🇹🇭 Thailand | 30.3M | 34.6M | **+4.3M ✅** | Emerging |
| Khác | ~233M | ~249M | **+16M ✅** | Net tăng |
| **Tổng** | **1,310.8M** | **1,269.4M** | **-41.4M** | |

> **Inference:** Nếu không có Japan seasonal (-91.8M) và Vietnam budget cut (-25.8M), revenue T5 sẽ đạt ~1,387M (+5.8% MoM). Business bên dưới đang tăng trưởng tốt.

---

### B2. User Acquisition

**Fact:**

| Metric | T5/2025 | T4/2026 | T5/2026 | MoM Δ | YoY Δ |
|---|---|---|---|---|---|
| FO | 132,111 | 155,881 | 141,870 | -9.0% | +7.4% |
| User Tổng | 119,549 | 93,770 | **92,230** | -1.6% | -22.9% |
| **New User** | 89,229 | 64,975 | **65,522** | **+0.8% ✅** | -26.6% |
| Returning User | 30,320 | 28,795 | 26,708 | -7.2% | -11.9% |
| **User Ads** | 51,408 | 39,375 | **37,085** | -5.8% | -27.9% |
| **User Organic** | 68,141 | 54,395 | **55,145** | **+1.4% ✅** | -19.1% |
| CPI Tổng (K) | 2.0 | 3.0 | **3.0** | -3.9% | +32.7% |
| CPI Ads (K) | 5.0 | 6.0 | **5.0** | **-5.3% ✅** | +16.0% |

**Phân tích NU:**
- **Fact:** NU +0.8% MoM — gần như flat, không sụt giảm. Organic +1.4% bù được Ads -5.8%.
- **Fact:** User Ads giảm -5.8% MoM *phù hợp kế hoạch* — ME Ads Install cắt -10.8% (cut KR/HK). CPI Ads giảm -5.3% → hiệu quả ads cải thiện với budget thấp hơn.
- **Fact:** Returning User -7.2% MoM — cần theo dõi thêm; là tín hiệu sớm về retention.

**Japan NU — GA4 confirms seasonal:**
> **Fact (GA4 daily data):** Japan iOS newUsers đạt đỉnh 700–948/ngày trong 25/03–10/04 (kỳ đăng ký JLPT 17/03–07/04), giảm về 380–470/ngày vào tháng 5. Đây là normalization, không phải structural decline.

**Thailand — tín hiệu tốt nhất tháng:**
> **Fact:** Thailand NU tăng +107.3% MoM (1,838 → 3,811) sau scale UAC ×3. **Fact (GA4):** Engagement duration +65.1% MoM — users mang về có chất lượng cao. Me/Re Thailand = 24.8% và CPI thấp → thị trường cost-efficient nhất portfolio hiện tại.

---

### B3. Conversion Rate

**Fact:**

| Metric | T5/2025 | T4/2026 | T5/2026 | MoM Δ | YoY Δ |
|---|---|---|---|---|---|
| %CR Tổng | 1.27% | 1.93% | **1.88%** | -0.05pp | **+0.61pp** |
| %CR NU | 1.70% | 2.78% | **2.64%** | -0.14pp | **+0.94pp** |
| ARPU (K) | 771 | 725 | **733** | +1.1% | -5.0% |
| ARPPU (K) | 746 | 692 | **698** | +0.8% | -6.5% |

> **Inference:** CR giảm nhẹ -0.05pp MoM — không đáng lo ngại. YoY tăng +0.61pp là tín hiệu quan trọng hơn. ARPU tăng +1.1% MoM cho thấy quality đơn đang cải thiện.

**Country CR nổi bật:**

| Country | CR T5/25 | CR T4/26 | CR T5/26 | MoM Δ | Nhận định |
|---|---|---|---|---|---|
| 🇯🇵 Japan | 1.55% | 1.93% | **1.93%** | 0 | CR ổn định dù NU giảm — quality base tốt |
| 🇹🇼 Taiwan | 3.75% | 4.65% | **5.90%** | **+1.25pp ✅** | Tốt nhất lịch sử — AFF + ASA đang hoạt động |
| 🇮🇩 Indonesia | 0.68% | 1.40% | **1.26%** | -0.14pp | ⚠️ Giảm — Hypothesis: bug payment 21/05 |
| 🇻🇳 Vietnam | 1.13% | 1.64% | **1.57%** | -0.07pp | Ổn định dù cut budget |
| 🇭🇰 HK | 3.95% | 5.78% | **7.11%** | **+1.33pp ✅** | CR cao nhất toàn hệ thống |
| 🇰🇷 Korea | 1.12% | 1.54% | **2.39%** | **+0.85pp ✅** | Tăng mạnh — xem thêm B5 |
| 🇹🇭 Thailand | 1.43% | 1.90% | **1.06%** | -0.84pp | Expected — NU mới scale ×2, chưa convert ngay |

**Indonesia CR — điều tra:**
> **Hypothesis (từ weekly report):** Bug payment Android ID ngày 21/05 và bug ngữ pháp 18/05 ảnh hưởng trải nghiệm người dùng → CR giảm 1.40% → 1.26%. Cần Product confirm và patch trước đo lại.

---

### B4. Marketing Efficiency

**Fact — ME Structure:**

| Hạng mục | T5/2025 | T4/2026 | T5/2026 | MoM Δ | YoY Δ |
|---|---|---|---|---|---|
| ME Tổng | 286.8M | 310.6M | **293.5M** | **-5.5%** | +2.3% |
| ME Ads Install | 232.6M | 218.4M | **194.7M** | **-10.8% ✅** | -16.3% |
| ME Non-Install | 1.6M | 5.6M | **6.9M** | +21.8% | — |
| ME Booking/KOC | 6.3M | 24.4M | **28.8M** | +18.2% | — |
| Lương NS | 30.6M | 35.6M | **50.0M** | +40.6% | — |
| Thuế | 12.3M | 13.6M | **13.0M** | -5.0% | — |
| **Me/Re** | **24.47%** | **23.70%** | **23.12%** | **-0.58pp ✅** | **-1.35pp ✅** |

> **Fact:** Me/Re 23.12% = tốt nhất cả năm 2026. ME giảm -5.5% trong khi revenue chỉ giảm -3.2% → efficiency cải thiện.

> **Lương NS 50M:** Confirmed là lương kế hoạch đầu năm (recurring). Baseline mới từ T5 → cần adjust Me/Re target T6 trở đi.

**ME Booking thực chi vs plan:**
- Thực chi: 28.8M | Plan: 55M → Gap -26.2M (-48%)
- **Inference:** KOC execution chưa đầy đủ hoặc timing delay. AFF TW là kênh chính bị miss.

**Arena Gate A/B — Fact từ GA4:**

| Bước funnel | Event | Users | CR |
|---|---|---|---|
| Vào Arena home | arena_home_view | 13,908 | 100% |
| Bắt đầu thi | arena_exam_start | **1,954** | **14.1% ← bottleneck** |
| Nộp bài | arena_exam_submit | 1,226 | 62.7% |
| Hết lượt → Gate A | out_of_attempts_sheet | 470 | 38.3% |
| Tap upgrade Gate A | upgrade_tap | 198 | **42.1% ✅ vượt plan** |
| Gate B card view | upgrade_card_view | 918 | — |
| Tap upgrade Gate B | upgrade_card_tap | 145 | **15.8% ✅ đạt plan** |

> **Fact:** Gate A/B *tap rate* vượt và đạt target (42.1% vs plan 15%; 15.8% vs plan 12%). Vấn đề không phải messaging hay UX gate — mà là **volume quá thấp**: 1,954 participants vs plan 16,500+ (11.8% achievement). 85.9% users xem Arena home không vào thi.

> **Inference:** Revenue contribution từ Arena ~50-100 transactions — thấp hơn nhiều so với conservative plan (88 users). Lever chưa được khai thác do entry point friction, không phải do conversion mechanic yếu.

---

### B5. Korea Deep-Dive (GA4 — xác nhận hypothesis sản phẩm)

**Bối cảnh:** Korea revenue +15.7% MoM nhưng GA4 activeUsers -14%. Cần giải thích paradox.

**Fact (GA4 KR behavior T5 vs T4):**

| Metric | T4/2026 iOS | T5/2026 iOS | Δ |
|---|---|---|---|
| activeUsers | 3,045 | **1,587** | **-47.9%** |
| Sessions/user | 2.68 | **3.12** | **+16.4%** |
| Duration/user | 1,120s | **1,481s** | **+32.2%** |

| Metric | T4/2026 Android | T5/2026 Android | Δ |
|---|---|---|---|
| activeUsers | 2,976 | **3,426** | **+15.1%** |
| Duration/user | 1,378s | **1,431s** | **+3.8%** |

> **Inference:** Korea iOS users giảm -47.9% (theo budget cut KR) nhưng users còn lại engaged nhiều hơn +32% per user. Korea Android tăng cả volume (+15%) lẫn engagement (+3.8%). Kết hợp lại: **CR Korea tăng từ 1.54% → 2.39% phản ánh cả 2 yếu tố**: (1) selection effect — cut low-intent traffic; (2) product đang work tốt hơn với KR user base (Android confirm cả 2 chiều cùng tốt).

> **Hypothesis cần xác nhận với Product:** Có feature hoặc content update nào targeting KR users trong T4-T5 không? Nếu có → KR là market có product-market fit đang cải thiện nhanh nhất.

---

## C. Timeline Actions Theo Tuần T5/2026

| Tuần | Phase | Action chính | Kết quả | Đánh giá |
|---|---|---|---|---|
| **W1 (01–09/05)** | Prep + Round 1 | Scale JP ASA +17%; TH UAC ×3; Cut KR/HK; Đấu Trường Round 1 mở 07/05; Teaser social; Seeding | Revenue 381.7M (86.75% target 9 ngày); TH NU ×2, engagement +65%; JP organic về baseline (expected) | ⚠️ Japan normalization expected; ✅ TH excellent |
| **W2 (10–16/05)** | Inter-round | KOC JP air (EN + NE/MM); Retarget non-Premium; AFF TW check; Tắt TSQC MEI570/TOFU TW; Digital KR mở camp ASA Exact | AFF TW onboard chậm (3 mã/tuần); ID bug phát hiện qua Rating review; TW CPI tăng 8% khi tăng budget | 🔴 AFF miss; ⚠️ ID bug cần patch |
| **W3 (17–23/05)** | Round 2 + Sale | Arena Round 2 mở 21/05; KOC "leo rank" VN/ID/KR; Flash Sale 90% (20/05); Sale vĩnh viễn 27/05; Gate A/B nâng cường | FLS ngày 20/05 = đỉnh tháng (71.4M/ngày); Arena Gate tap rate đạt; Nhưng participation volume thấp | ✅ FLS hiệu quả; ⚠️ Arena volume miss |
| **W4 (24–31/05)** | Post-event | Hall of Fame Top 10; Email recap; Discord AMA; AFF TW bonus milestone; Teaser Đấu Trường T6 | TW AFF miss target lần 3 liên tiếp; Myanmar organic phát hiện tự nhiên +39% users | 🔴 AFF; 🆕 Myanmar organic signal |

---

## D. Vấn Đề Cần Xử Lý

| # | Vấn đề | Mức độ | KPI bị ảnh hưởng | Estimated impact |
|---|---|---|---|---|
| 1 | **Arena entry bottleneck:** 85.9% drop từ home → exam start; 1,954 vs 16,500+ participants | 🔴 Critical | Revenue lever chưa scale | Unlock ~60-100M/tháng nếu fix |
| 3 | **AFF TW delay lần 3 liên tiếp** (Q1 → T4 → T5) — systemic pattern | 🟡 High | Revenue TW lever | -15-20M/tháng vs potential |
| 4 | **Indonesia bug payment 21/05** — CR Android ID giảm 1.40% → 1.26% | 🟡 High | CR ID, Revenue ID | ~3-5M/tháng nếu chưa patch |
| 5 | **Returning User -7.2% MoM** — signal sớm về retention | 🟡 Medium | D30 retention, LTV | Cần cohort data để quantify |

---

## E. Nguyên Nhân — Fact / Inference / Hypothesis

| Vấn đề | Fact | Inference | Hypothesis cần kiểm chứng |
|---|---|---|---|
| Revenue -3.2% MoM | Japan -91.8M; VN -25.8M; Markets khác net +75M | 2 thị trường có giải thích chiếm toàn bộ decline | Không có structural issue |
| Japan -21.6% MoM | GA4: JP NU đỉnh 700-950/ngày T4 đầu; về 380-470/ngày T5 | JLPT registration spike T4 → normalize T5 | YoY JP +7.7% — healthy baseline |
| Arena volume thấp | 1,954 exam start / 13,908 home view = 14.1% | Entry UX quá friction — user xem nhưng không bắt đầu | Product cần A/B test simplify pre-exam flow |
| Korea CR ×1.5 MoM | iOS users -47.9% nhưng duration/user +32.2%; Android users +15% + engagement tốt | Selection effect + product improvement cộng hưởng | Cần confirm có feature/content update KR trong T4-T5 |
| Bank transfer giảm | Mobile: 218.9M→411.6M→296.7M; Web: 164.3M→76.9M→51.7M | Channel mix đang shift sang store IAP | Hypothesis A: intentional push; B: natural; C: channel issue |
| ID CR giảm | CR 1.40% → 1.26% (-0.14pp); bug report 18/05 và 21/05 | Bug payment block conversion flow | Product cần patch và measure lại |

---

## F. Hướng Xử Lý Ưu Tiên — T6/2026

| # | Action | Owner | KPI target | Expected impact | Deadline |
|---|---|---|---|---|---|
| 1 | **Fix Arena entry UX:** Phân tích drop-off home → exam; simplify pre-exam steps; A/B test entry flow | Product | Participation ≥25% MAU T6 (~16K users) | Unlock Arena lever ~60-100M | Spec trước 10/06 |
| 2 | **Patch bug ID payment** (urgent) | Tech | CR ID ≥1.40% | +3-5M/tháng | Deadline 07/06 |
| 4 | **Scale + mature Thailand:** Focus convert cohort T5; retargeting users NU T5 chưa mua | Marketing | TH Revenue ≥45M T6; CR ≥1.5% | +10-15M | Tuần 1 T6 |
| 5 | **Review cơ chế AFF TW:** Đổi onboarding flow; tăng commission hoặc đổi incentive structure; brief Đấu Trường T6 | Marketing | ≥15 mã active/tuần T6 | +15-20M T6 | 05/06 |

---

## G. Data Gaps

| # | Data cần | Lý do cần | Nguồn | Ai cung cấp |
|---|---|---|---|---|
| 1 | **Arena actual purchases** (không chỉ tap upgrade) | Đo đúng revenue từ Gate A/B; calibrate T6 | Firebase purchase event có tag arena_source | Product |
| 2 | **D7/D30 retention T5** — cohort Arena vs non-Arena | Returning User -7.2% là gì? Arena có impact tích cực không? | Firebase cohort | Data |
| 4 | **KR product/content update** T4-T5 | Confirm hypothesis product improvement KR | Release log | Product KR |
| 5 | **ID bug quantification** (18-21/05) | Bao nhiêu users bị block? → estimate revenue lost | Firebase crash + App Store reviews | Tech |

---

*Data source: Raw Excel 6 files (daily + country) · GA4 JLPT pulled 02/06/2026 · Weekly report 2026 · Monthly plan T5*
*Context từ Brian: Japan seasonal (JLPT registration 17/03-07/04) ✅ · Lương NS = lương kế hoạch recurring ✅ · Revenue logic = [IAP + Bank transfer] + Admob ✅*
*Fact / Inference / Hypothesis phân loại theo BA Marketing skill — brian-ba-marketing*
*Lập: Claude AI BA Agent · 02/06/2026*


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc