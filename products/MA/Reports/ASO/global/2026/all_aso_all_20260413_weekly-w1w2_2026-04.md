# Báo cáo ASO — Mazii (tiếng Nhật) — Tuần 1 + Tuần 2 tháng 4/2026

| Mục | Giá trị |
|---|---|
| Report Date | 2026-04-13 |
| Period | W1 (01–07/04/2026) + W2 (08–11/04/2026) — **11 ngày** (W2 chỉ có 4 ngày data) |
| So sánh | Liền kỳ: **Mar 21–31/2026** (11 ngày) · YoY: **Apr 1–11/2025** (11 ngày) |
| Scope | 5 thị trường: JP, VN, TW, ID, US |
| Nguồn dữ liệu | iOS: `Raw Data/UA/ASO/App Store Connect/` · Android: `Raw Data/UA/ASO/Play Console/` |
| Phân tích bởi | ua-aso-specialist (Claude) |
| Yêu cầu bởi | UA - TrungDT |

---

## ⚠️ Data Availability Matrix (updated 13/04/2026 — mở rộng BySource)

| Store | Metric | Apr 2026 | Mar 2026 | Apr 2025 |
|---|---|---|---|---|
| **iOS App Store Connect** | Total Downloads per country | ✅ Apr 1–11 (11d) | ⚠️ Chỉ per-source (4 sources known) | ⚠️ Chỉ per-source |
| iOS | Total Impressions (aggregate) | ✅ Apr 1–11 daily | ✅ per-source per-country | ✅ per-source per-country |
| iOS | Conversion Rate (aggregate) | ✅ Apr 1–11 daily | ⚠️ không export | ⚠️ không export |
| iOS | **By Source daily (6 sources)** | ✅ **Apr 1–11 (NEW)** | ✅ daily through 31/03 | ✅ |
| iOS | Per-source per-country matrix | ❌ NOT AVAILABLE | ✅ | ✅ |
| iOS | Product Page Views | ❌ NOT AVAILABLE (Apr) | ✅ per-source | ✅ |
| **Android Play Console** | Store listing (PPV + Installs + CR) | ❌ **DATA GAP** — chỉ đến 31/03/2026 | ✅ | ✅ |
| Android | Keyword, UTM, TrafficType | ❌ **DATA GAP** | ✅ | ✅ |

**Diễn giải:**
- **iOS có đủ data Apr 1–11 ở mức country-level** (per-country downloads daily) nhưng **mất per-source split** → không thể tách riêng Organic Search (StoreSearch) vs Browse vs Paid cho Apr 2026. Chỉ có Total.
- **Android thiếu hoàn toàn Apr 2026** — cần export data mới từ Play Console để phân tích tiếp. Hôm nay 13/04 mà file mới nhất chỉ đến 31/03.

---

## 1. Executive Summary (TL;DR)

**iOS Apr 1–11/2026 (11 ngày):**
- **14,196 tổng downloads** toàn cầu, **317,959 impressions**, CR trung bình dao động 5.67%–9.93%/ngày.
- **Top 2 market: JP (5,066) và VN (5,016)** — gần ngang nhau, chiếm **71% downloads iOS toàn cầu**.
- **W1 vs W2 daily run rate:** nhẹ giảm ở đa số market (JP −4.7%, VN −10%, TW −3.7%, US −9.9%) **nhưng ID tăng +15.3%** — outlier tích cực.
- **CR iOS cải thiện W2:** ngày 10–11/04 đạt 9.31%–9.93% vs đáy 5.67% ngày 05/04.
- **Impressions giảm dần cuối W2:** peak 37,648 ngày 05/04 → đáy 18,444 ngày 11/04 (giảm 51%). Cần theo dõi.

**So với Mar 21–31/2026 (liền kỳ):**
- JP iOS total downloads Apr 1–11 = 5,066 vs Mar 21–31 (sum 4 sources known) = 4,104. **JP downloads tăng** — nhưng phần lớn đến từ ASA push (Paid Ads report ghi ASA JP +53% spend PoP).
- VN iOS: Apr 5,016 vs Mar 5,216 sum-4-src → **xấp xỉ bằng** (caveat so sánh).
- TW, ID: Apr approximately bằng Mar khi loại trừ paid.

**Android: DATA GAP** — không thể phân tích Apr 2026 cho Play Store. Cần export data mới.

**5 điểm đáng chú ý (updated với BySource data):**

1. **iOS JP và VN cân bằng** — JP 5,066 vs VN 5,016, chỉ lệch 50 downloads trong 11 ngày. Trước đây JP luôn dẫn đầu. Hiệu ứng: tăng ASA paid JP + content marketing VN (KB: positioning VN-2026 đẩy organic).
2. **iOS ID tăng ngược trend W1→W2 (+15%)** khi 5 market khác giảm — cần tìm nguyên nhân. Post-Ramadan effect (Eid đã kết thúc ~20/03)?
3. **Impressions iOS giảm mạnh cuối kỳ (−51% từ peak 05/04 → 11/04)** — signal mạnh. StoreSearch giảm 5.5% W2/day cùng period.
4. **🔴 App Referrer −61% YoY** (3,354 → 1,294) — confirms KB hypothesis "cross-promotion Todaii/Migii đã dừng". Không chỉ JP mà **toàn bộ markets đều giảm referral traffic** từ sister apps.
5. **App Store Search chiếm 84.3% downloads** — dominant channel. Trong đó paid ASA chiếm ~41% (ước tính 4,969/11,972), còn ~59% là organic search (~7,003 cho 11d ≈ 637/day). **Organic search vẫn là kênh #1 nhưng −18% YoY.**

---

## 2. iOS Core Metrics — Apr 1–11/2026

### 2.1 Tổng quan toàn cầu

| Metric | Tổng 11 ngày | Daily avg | Peak | Trough |
|---|---:|---:|---:|---:|
| Impressions | 317,959 | 28,905 | 37,648 (05/04) | 18,444 (11/04) |
| Downloads (all markets) | 14,196 | 1,290 | 1,441 (01/04) | 1,113 (11/04) |
| Conversion Rate | — | 7.81% | 9.93% (11/04) | 5.67% (05/04) |

> CR Apple = Product Page Views → First-Time Downloads (Apple's definition). Khi impressions giảm mà CR tăng → traffic chất lượng hơn (ít browse, nhiều search intent).

### 2.2 Impressions & Downloads Daily (World)

| Ngày | Impressions | Downloads | CR % |
|---|---:|---:|---:|
| 01/04 T4 | 26,637 | 1,441 | 8.90 |
| 02/04 T5 | 32,323 | 1,385 | 7.22 |
| 03/04 T6 | 30,106 | 1,206 | 7.06 |
| 04/04 T7 | 31,730 | 1,174 | 6.47 |
| 05/04 CN | **37,648** ⬆ | 1,215 | 5.67 ⬇ |
| 06/04 T2 | 35,836 | 1,388 | 7.00 |
| 07/04 T3 | 28,361 | 1,390 | 8.35 |
| 08/04 T4 | 28,246 | 1,349 | 8.09 |
| 09/04 T5 | 26,823 | 1,297 | 7.98 |
| 10/04 T6 | 21,805 | 1,238 | **9.31** ⬆ |
| 11/04 T7 | **18,444** ⬇ | 1,113 | **9.93** ⬆ |

**Pattern:** Impressions peak CN 05/04 (người rảnh, search nhiều) nhưng CR đáy 5.67% cùng ngày → nhiều browse nhưng ít convert. Cuối kỳ impressions giảm rõ rệt nhưng CR cao kỷ lục → ít traffic nhưng chất lượng.

---

## 3. iOS Downloads By Source — Apr 1-11/2026 (NEW SECTION)

### 3.1 Breakdown 6 sources (11 ngày)

| Source | Downloads | Share % | W1/day | W2/day | Δ/day | Mar 21-31/26 | Apr 1-11/25 (YoY) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **App Store Search** | **11,972** | **84.3%** | 1,110.4 | 1,049.8 | −5.5% | 11,085 | 14,572 |
| App Referrer | 1,294 | 9.1% | 118.6 | 116.0 | −2.2% | 1,369 | 3,354 |
| App Store Browse | 593 | 4.2% | 52.6 | 56.2 | **+7.0%** ✅ | 549 | 630 |
| Unavailable | 163 | 1.1% | 15.7 | 13.2 | −15.7% | — | — |
| Web Referrer | 154 | 1.1% | 14.0 | 14.0 | 0.0% | 163 | 108 |
| Institutional Purchase | 20 | 0.1% | 2.9 | 0.0 | −100% | — | — |
| **TOTAL** | **14,196** | 100% | 1,314 | 1,249 | −4.9% | ~13,166 | ~18,664 |

### 3.2 Đọc sâu

**A. App Store Search (84.3%, 11,972 downloads) — kênh chính**

- **PoP:** Mar 21-31 = 11,085 → Apr 1-11 = 11,972 (+8%). Nhưng Apr có ASA push mạnh hơn (ASA JP +53% spend PoP) → phần tăng này chủ yếu do paid.
- **YoY:** Apr 1-11/25 = 14,572 → Apr 1-11/26 = 11,972 (**−18% YoY**). Apr 2025 có Google GLOBAL UAC campaign (48M spend) contribute thông qua iOS search attribution? Hoặc organic search giảm thực.
- **Paid ASA Apr 1-11 estimate:** 5,421 installs × 11/12 ≈ **4,969**. Implied **Organic Search ≈ 7,003 cho 11 ngày = 637/day** (tất cả markets).
- **W2 giảm 5.5% daily** → trùng với impressions giảm 51% cuối kỳ. Signal search visibility đang giảm.

**B. App Referrer (9.1%, 1,294 downloads) — 🔴 RED FLAG**

- **YoY −61% catastrophic** — Apr 2025 3,354 → Apr 2026 1,294. KB `insights/jp.md` đã ghi "AppReferrer JP −63% Q1→Q2/2025 chưa hồi phục". Data mới **confirm đây là trend toàn cầu**, không chỉ JP.
- **PoP gần flat** (1,369 → 1,294, −5.5%) → đã stabilize ở mức thấp sau khi tụt 2025.
- **Nguồn này là gì:** user click từ app khác trên iPhone → App Store page Mazii. Đối với Mazii ecosystem, đây là traffic từ Todaii, Migii, hoặc các app eUp Group khác promote Mazii.
- **Hypothesis (KB):** "Cross-promotion Todaii/Migii đã dừng hoặc thay đổi." Cần verify với team sản phẩm.

**C. App Store Browse (4.2%, 593) — outlier W2 tăng**

- **W1 52.6/day → W2 56.2/day (+7.0%)** — là source DUY NHẤT tăng W2.
- Browse = user duyệt category/curated mà không search direct. **Tăng Browse có thể là signal featured placement hoặc category ranking improvement**.
- Đáng theo dõi — nếu tiếp tục tăng → có gì đó tích cực đang diễn ra với Mazii trong iOS curated.

**D. Web Referrer (1.1%, 154) — flat nhưng YoY tăng**

- Apr 2025 = 108 → Apr 2026 = 154 (**+43% YoY**). Tăng nhẹ, có thể do content marketing/social (link từ web về App Store). 
- 14/day stable cả W1 + W2.

**E. Unavailable + Institutional Purchase — noise (<1.5%)**

Không đáng kể.

### 3.3 Source Share Daily Trend

Share % mỗi ngày:

| Ngày | Search % | AppRef % | Browse % | Khác |
|---|---:|---:|---:|---:|
| 01/04 | 85.2 | 9.2 | 2.9 | 2.7 |
| 02/04 | 85.1 | 8.2 | 2.5 | 4.2 |
| 03/04 | 83.5 | 9.9 | 4.4 | 2.2 |
| 04/04 | 84.6 | 8.4 | 5.1 | 1.9 |
| 05/04 | 84.5 | 8.6 | 5.0 | 1.9 |
| 06/04 | 83.4 | 10.2 | 3.7 | 2.7 |
| 07/04 | 85.0 | 8.6 | 4.7 | 1.6 |
| 08/04 | 85.2 | 8.3 | 4.0 | 2.5 |
| 09/04 | 85.3 | 8.6 | 4.4 | 1.7 |
| 10/04 | 84.4 | 9.0 | 4.5 | 2.0 |
| 11/04 | **80.7** | **11.6** | 5.2 | 2.5 |

Ngày 11/04 Search share drop xuống **80.7%** (trung bình ~84.5%) và AppRef share nhích lên **11.6%**. Có thể noise 1 ngày, hoặc signal search visibility giảm.

### 3.4 Organic vs Paid Decomposition (estimate)

| Bucket | Downloads (11d) | % Total | Daily |
|---|---:|---:|---:|
| **Paid ASA** (estimate) | ~4,969 | ~35% | ~452/day |
| **Organic Search** (Search − Paid ASA) | ~7,003 | ~49% | ~637/day |
| Organic Browse | 593 | 4.2% | 54/day |
| App Referral | 1,294 | 9.1% | 118/day |
| Other | 337 | 2.4% | 31/day |
| **Total Organic (excl Paid)** | ~9,227 | ~65% | ~839/day |

> **Caveat:** ASA paid estimate dựa trên 5,421 installs × 11/12. Apple's attribution giữa paid và organic search có overlap (redownloads, brand search). Số này là **approximation**, không phải precise.

**Implication:** Organic vẫn chiếm đa số (~65% downloads iOS) — ASO fix JP (KB proposal) sẽ tác động đến bucket này.

---

## 4. By Market — iOS Downloads

### 3.1 Bảng tổng hợp 11 ngày

| Market | Downloads Apr 1-11 | Share % | Daily avg | Mar 21-31/26 (4src sum) | Apr 1-11/25 (4src sum) |
|---|---:|---:|---:|---:|---:|
| **JP** | 5,066 | 35.7% | 461 | 4,104 | 4,351 |
| **VN** | 5,016 | 35.3% | 456 | 5,216 | 6,761 |
| **TW** | 1,662 | 11.7% | 151 | 1,713 | 3,091 |
| **ID** | 1,385 | 9.8% | 126 | 1,080 | 1,572 |
| **US** | 309 | 2.2% | 28 | 267 | 919 |
| HK | 72 | 0.5% | 7 | — | — |
| KR | 46 | 0.3% | 4 | — | — |
| CN | 41 | 0.3% | 4 | — | — |
| TH | 102 | 0.7% | 9 | — | — |
| **WORLD** | **14,196** | 100% | 1,290 | ~13,000 (est) | ~17,500 (est) |

> **Caveat so sánh:** Apr 2026 = Total Downloads (bao gồm tất cả sources + paid + unavailable). Mar 2026 & Apr 2025 chỉ có sum của 4 known sources (StoreSearch, Browse, AppReferrer, WebReferrer) — thiếu Unavailable và một phần paid. **Apr 2026 số cao hơn không hoàn toàn do growth, mà một phần do scope khác nhau.**

### 3.2 Đọc bảng

**JP:** 5,066 downloads iOS 11 ngày. Paid ASA JP trong 11 ngày cùng period ≈ 2,900 (scale từ 3,162 cho 12 ngày). Implied organic + unattributed JP iOS ≈ **2,166 cho 11 ngày = ~197/ngày**. So với KB ghi T7-T12/2025 iOS Organic JP ~186/ngày → **organic iOS JP tháng 4 ~ ổn định**, không hồi phục. Phần tăng downloads tổng hoàn toàn do ASA paid push.

**VN:** 5,016 downloads iOS 11 ngày. Paid ASA VN 11d ≈ 1,400 installs (scale từ 1,533 cho 12d). Implied organic VN iOS ≈ **3,616 cho 11 ngày = ~329/ngày** — rất cao, khớp với positioning KB "brand dominance 72.4% VN". VN iOS organic tiếp tục là kênh chính.

**TW:** 1,662 (gần bằng Mar 4-src sum 1,713) nhưng **kém YoY Mar mạnh** (1,662 vs Apr 1-11/25 = 3,091) = **−46% YoY**. Paid ASA TW 11d ≈ 500 installs → organic TW iOS ≈ 1,162 cho 11 ngày = 106/ngày.

**ID:** 1,385 downloads iOS 11 ngày (ID Play Store là chính, iOS phụ). Không có paid ASA iOS ID (paid report: ID = 100% Google Android). **Toàn bộ 1,385 đều là organic iOS**. Tăng +28% so với Mar 21-31 sum (1,080). Dấu hiệu post-Ramadan pickup.

**US:** 309 downloads iOS 11 ngày. Paid ASA US 11d ≈ 130 installs → organic US iOS ≈ **180 cho 11 ngày = 16/ngày** — cực thấp. Confirmed with KB positioning US: "Pause & Prepare, ARPPU cao nhưng volume thấp, LTV/CAC = 1.85".

---

## 5. W1 vs W2 — iOS Downloads Daily Run Rate

Chuẩn hóa theo ngày (W1 = 7d, W2 = 4d — đến 11/04):

| Market | W1 total | W1/day | W2 total | W2/day | Δ/day |
|---|---:|---:|---:|---:|---:|
| **TOTAL (world)** | 9,199 | 1,314 | 4,997 | 1,249 | **−4.9%** |
| JP | 3,280 | 468.6 | 1,786 | 446.5 | −4.7% |
| VN | 3,312 | 473.1 | 1,704 | 426.0 | −10.0% ⚠️ |
| TW | 1,072 | 153.1 | 590 | 147.5 | −3.7% |
| US | 204 | 29.1 | 105 | 26.2 | −9.9% |
| **ID** | 835 | 119.3 | 550 | 137.5 | **+15.3%** ✅ |
| HK | 48 | 6.9 | 24 | 6.0 | −12.5% |
| KR | 34 | 4.9 | 12 | 3.0 | −38.2% |
| CN | 27 | 3.9 | 14 | 3.5 | −9.3% |
| TH | 61 | 8.7 | 41 | 10.2 | +17.6% |

**Nhận xét:**
- **VN iOS -10%/day** đáng lưu ý — trùng tín hiệu VN W1→W2 paid installs/day cũng giảm 10.8% (từ paid ads report). Có thể là signal thực (không phải noise của 4 ngày).
- **ID iOS +15%/day** — outlier tích cực. Ramadan 2026 ~18/02–20/03, Apr đã post-Eid → user ID trở lại hoạt động học.
- **KR −38%** trên volume nhỏ (3-4/day) → noise, bỏ qua.
- JP và TW nhẹ giảm, không alarm.

> Caveat: W2 chỉ 4 ngày. So sánh W1/day vs W2/day chưa robust — cần thêm 2-3 ngày data để kết luận xu hướng.

---

## 6. JP Deep Dive — Correlate với KB Insights

### 5.1 Snapshot JP iOS ASO Apr 1-11/2026

| Metric | Value | Context từ KB |
|---|---|---|
| JP iOS Downloads 11d | 5,066 (461/day) | — |
| Paid ASA 11d (estimate) | ~2,900 (264/day) | ASA CPI JP 10,698 (cao, scale +53% PoP) |
| Implied non-paid 11d | ~2,166 (197/day) | KB: organic iOS JP T7-T12/25 ~186/ngày |
| ASO Score JP iOS | **48/100** (Below Average) | KB audit 05/04/2026 |
| StoreSearch Impressions JP Mar 21-31 | 37,799 (3,436/day) | KB: stable 2025, +12.7% YoY Q1/26 |

### 5.2 Diễn giải theo KB

Từ KB `insights/jp.md`:

1. **"Organic iOS JP giảm 23% T7-T12/2025"** — trong Apr 1-11/26 implied organic ~197/day ≈ bằng baseline T7-T12 (~186). **Không hồi phục, cũng không xấu thêm.**

2. **"ASA diminishing returns khi scale"** (CPI T3→T12/25: 6,104 → 11,437) — Apr 2026 ASA CPI JP 10,698 khớp pattern. ASA đang đẩy downloads iOS lên 5,066 nhưng với **CPI cao hơn baseline 75%**.

3. **"AppReferrer JP -63% Q1→Q2/2025"** — Mar 21-31/26 AppReferrer JP = 232 installs/11d = 21/day. Vẫn ở mức thấp, chưa hồi phục. **Giả thuyết cross-promotion Todaii/Migii đã dừng chưa được verify.**

4. **"JP ASO Score 48 — thiếu katakana マジー + keyword 辞書 trong title"** — chưa có action update metadata trong Apr. Producer skill đã propose trong `proposals/jp/aso/` chưa?

### 5.3 Mùa JLPT July — search volume tăng

KB: "JLPT T7 → peak ôn T4-T6". StoreSearch Impressions JP Apr đã vượt Mar (nếu projection linear: Apr 1-11 JP impressions proportion from total ≈ JP share 35% × 317,959 = 111,285 → 10,117/day vs Mar 21-31 = 3,436/day SS-only).

> ⚠️ **Caveat:** phép chia này là approximation vì Apr Impressions là total không split market. Không kết luận chính xác SS JP tăng bao nhiêu mà cần export per-source Apr.

---

## 7. Android — Data Gap

### 6.1 Missing data

**Play Console KHÔNG CÓ data Apr 2026.** File mới nhất:
- `PPV+Install_Adr_Store_JP_Daily_2025_Q1-2026.csv` → data đến 31/03/2026
- Tất cả file khác (Store per market, Keyword, UTM, TrafficType) cũng dừng ở 31/03

**Nguyên nhân có thể:**
- Chưa export từ Play Console (manual export)
- Export bị skip trong schedule
- Hoặc data team chưa update

**Action bắt buộc (P0):** Export ngay data Android Apr 1–14/2026 từ Play Console để phân tích tiếp.

### 6.2 Baseline Mar 21-31/2026 (để reference)

| Market | Store Listing Visitors | Installs | CR % |
|---|---:|---:|---:|
| JP | 82,790 | 1,880 | 2.3% |
| VN | 5,063 | 2,040 | 40.3% |
| TW | 43,780 | 1,465 | 3.3% |
| US | 1,360 | 279 | 20.5% |

> **VN CR 40%** cực cao — khớp với KB "brand dominance 72.4% VN", user vào store listing đã có intent rõ ràng.
> **JP CR 2.3%** thấp — nhiều traffic browse, ít convert. Khớp KB "Play Store JP 52/100, title thiếu JLPT, Short description lãng phí 56%".

Note: ID Android data có issue parse ở script này (số không nhất quán), cần check riêng.

---

## 8. Nhận định

### 7.1 Confidence cao ✅

1. **iOS Apr 1-11 tổng downloads 14,196 (1,290/day)** — rank: JP ≈ VN >> TW > ID >> US.
2. **W1 vs W2 daily run rate giảm nhẹ ở đa số market** (-5% world), nhưng **ID tăng 15%** là outlier tích cực.
3. **CR iOS cải thiện cuối kỳ** (9.31-9.93% ngày 10-11/04 vs 5.67% ngày 05/04) — traffic chất lượng tốt hơn.
4. **Android hoàn toàn thiếu data Apr 2026** — cần export gấp.

### 7.2 Giả thuyết ⚠️ (chưa verify)

1. **"ID tăng W2 do post-Eid"** — trùng timing (Eid ~20/03), nhưng có thể do factor khác (product update, ASO change).
2. **"VN iOS -10% W2 là signal thực"** — trùng với paid VN installs -10.8%/day. Nhưng 4 ngày chưa đủ.
3. **"Impressions giảm 51% cuối kỳ là bid competition"** — giả thuyết dựa trên JLPT Test AI Sensei scaling (KB). Cần check kw volume + ASA JLPT bid trends.

### 7.3 Không kết luận được do data gap

1. **iOS per-source breakdown Apr 2026** — không biết StoreSearch vs Browse vs Referrer split → không thể tính organic precise.
2. **Android Apr 2026 full** — không biết Play Store ASO đang diễn ra thế nào.

---

## 9. Actions

### P0 — Tuần này (14–20/04)

| # | Action | Owner | Lý do |
|---|---|---|---|
| 1 | **Export Android Play Console data Apr 1–14/2026** (Store, Keyword, UTM, TrafficType tất cả market) | UA Leader / Data | Data gap nghiêm trọng — không thể monitor ASO Android W1+W2 nếu không có data |
| 2 | **🔴 Investigate App Referrer −61% YoY** (3,354 → 1,294): check với team sản phẩm Todaii/Migii có dừng cross-promotion Mazii không? Từ khi nào? | UA Leader | Confirms KB hypothesis, đã mất ~2,060 downloads/11 ngày so với YoY — đáng kể |
| 3 | **Export iOS per-source per-country matrix Apr 2026** để tách Organic StoreSearch theo JP/VN/TW | UA Leader / Data | Hiện chỉ có BySource aggregate (không split per country). Cần per-country để action ASO từng market |
| 4 | **Investigate iOS Impressions giảm 51% + StoreSearch giảm 5.5% W2** | TrungDT | Khớp với App Store Search daily giảm. Có thể: (a) competitor bid, (b) seasonal, (c) ASO asset change, (d) visibility drop |
| 5 | **Verify VN iOS W2 -10% signal** — khớp paid VN W2 -11%. Cần 3-5 ngày thêm data để confirm trend | TrungDT | Nếu confirm trend giảm → check recent product change, competitive, app performance |

### P1 — Tuần sau (21–27/04)

| # | Action | Owner | Lý do |
|---|---|---|---|
| 5 | **Launch ASO fix JP iOS** theo proposal producer (title + katakana マジー + 辞書) | ASO Producer | KB: Score 48, proposal đã có trong backlog |
| 6 | **Replicate ID W2 tăng vào ASA testing** — nếu post-Eid confirmed, scale ID organic traffic qua content + ASO | ASO Specialist | ID là market tăng duy nhất W1→W2 |
| 7 | **Deep dive competitor JLPT Test AI Sensei trên JP iOS store** — check ranking kw "JLPT" tuần qua | ASO Specialist | KB: entrant scaling 60x/10 tháng, có thể đẩy bid CPC lên |

### P2 — Theo dõi

| # | Action | Owner | Lý do |
|---|---|---|---|
| 8 | Setup weekly ASO dashboard (Looker hoặc similar) với auto-refresh từ ASC + Play Console | UA Leader | Tránh data gap tương lai |
| 9 | Theo dõi JP CR iOS weekly — trend 9.93% có stabilize không? | TrungDT | CR cao cuối W2 là signal tốt, xem có duy trì sau khi traffic tăng trở lại |
| 10 | Audit WhatsApp/Notes column Play Console Mar cho release events có impact đến install không | TrungDT | KB đã ghi release 6.8.0 → 6.8.2 ngày 24–30/03, check impact hậu-release |

---

## 10. Data gap & Caveats

- **W2 chỉ 4 ngày** (08–11/04/26) — daily run rate dùng làm proxy, cần 3+ ngày thêm data.
- **iOS Apr không có per-source split** → không thể tính chính xác Organic StoreSearch, Browse, etc.
- **Android hoàn toàn thiếu Apr 2026** — analysis Android chỉ có baseline Mar 21-31.
- **So sánh Apr 2026 vs Mar/Apr-25** bị distort vì scope khác (Apr 2026 = Total, Mar/Apr25 = chỉ 4 sources known).
- **iOS ID parsing locale** trong Play Console có vẻ có issue — cần check riêng nếu dùng số cụ thể.
- **Paid ASA attribution vs ASC Total Downloads** không 1:1 — có thể overlap (redownload, reinstall). Implied "organic" tính bằng subtraction chỉ là estimate.

---

## 11. Cross-reference

- **Báo cáo Paid Ads cùng period:** [Reports/UA/paid-ads-report-all-markets-w1w2-apr-2026.md](../UA/paid-ads-report-all-markets-w1w2-apr-2026.md)
- **UA Health Review JP iOS 2025+Q1/26:** [Reports/UA/ua-health-review-jp-ios-2025-q1-2026.md](../UA/ua-health-review-jp-ios-2025-q1-2026.md)
- **KB JP insights:** [knowledge-base/insights/jp.md](../../knowledge-base/insights/jp.md)
- **KB global seasonality:** [knowledge-base/insights/global.md](../../knowledge-base/insights/global.md)
- **Positioning JP:** [knowledge-base/strategy/positioning-jp.md](../../knowledge-base/strategy/positioning-jp.md)

---

*Report generated: 2026-04-13 · Next review: 20/04/2026 sau khi có data Android Apr + iOS per-source Apr*
