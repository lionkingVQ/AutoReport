# Organic Diagnostic: JP (iOS + Adr) — T3/2026

---

| Hạng mục | Thông tin |
|----------|-----------|
| Report Date | 14/04/2026 |
| Period | T3/2026 |
| Sản phẩm | Mazii (MA) |
| So sánh với | PoP · YoY (T3/2025 adj institutional spike 04/03) |
| Nguồn dữ liệu | [BM JP iOS Q1/2026](../../Raw%20Data/Business%20Metrics/2026/MA_busMetrics_JP_iOS_Q1_2026.xlsx) · [BM JP Adr Q1/2026](../../Raw%20Data/Business%20Metrics/2026/MA_busMetrics_JP_Adr_Q1_2026.xlsx) · [BM JP iOS 2025](../../Raw%20Data/Business%20Metrics/2025/MA_busMetrics_JP_iOS_2025.xlsx) · [ASC 4-source JP](../../Raw%20Data/UA/ASO/App%20Store%20Connect/) · [ASA cleaned](../../Raw%20Data/UA/Paid%20Ads/Cleaned/paid_ads_asa_cleaned.csv) · [PC Store JP](../../Raw%20Data/UA/ASO/Play%20Console/Store/) · [PC Keyword JP](../../Raw%20Data/UA/ASO/Play%20Console/Keyword/) · [Sensor Tower kw Ranking JP 2025](../../Raw%20Data/Market%20Metrics/2025/kw%20Ranking/MA_kwRanking_JP_2025.csv) · [Market Share JP](../../Raw%20Data/Market%20Metrics/2025/Market%20Share/) |
| Analyser | ASO Specialist |
| Requested by | Leader MKT - LuongTD |
| Tham chiếu | [asc-data-methodology.md](../../knowledge-base/data-notes/asc-data-methodology.md) · [metric-definitions.md](../../knowledge-base/data-notes/metric-definitions.md) · [process-incidents.md](../../knowledge-base/insights/process-incidents.md) · [insights/jp.md](../../knowledge-base/insights/jp.md) |

---

## Executive Summary

### Anomaly & Event

- T3/2025 iOS baseline trừ institutional spike 04/03/2025 (10.389 install = 48,8× median 213/d) → BM Org adj 6.633.
- T2/2026 Adr keyword spike 18–23/02/2026 (6 ngày, peak 273 visitors/d vs median 146) → baseline clean chỉ dùng 22 ngày còn lại.
- Không có release event trong Store Daily Ghi chú T3/2026 (không có signal release instability từ nguồn data hiện tại).

### Vấn đề & Giải pháp

**JP iOS** — Platform drop YoY: **BM User Organic −39/d (−18,3%)** · ASC Organic −48/d (−22,6%) · settled level mới từ T2 (PoP = YoY)

Mỗi source = Vấn đề (absolute drop + % iOS drop) → Giải pháp:

- **StoreSearch −39/d (80% iOS drop):** Mazii rank ngoài top 10 generic (辞書 #46, jlpt #25, kanji #18 — đang xấu đi 7D) 🟢 → **Metadata incremental** (Title + 辞書, Desc 29%→45% với 2 kw phase 1), deploy **sau** P0 prerequisite Sensor Tower Historical verify competitor chưa dominate top 10
- **AppReferrer −10/d (21% iOS drop):** Cliff monthly Feb-Mar 2025 (66→27/d), continued decay ⚠️ → **Flag Product actionable:** "event gì ngày X? partner unlink? Mazii remove referrer integration?" — defer action chờ Product confirm
- **Browse/WebReferrer ≈ 0/d contribution** (flat YoY) → không action ưu tiên. App Preview Video + In-App Events P1 (JLPT pre-exam T4-6) để long-term Browse uplift
- **Cross-check funnel:** Impression organic −22,1% YoY (visibility), CR Imp→Install stable 3,44% → vấn đề **ranking**, không phải CR listing. ⚠️ Caveat: demand-side drop chưa loại trừ (App Store search volume data gap, xem A.2)

**JP Adr** — Platform drop YoY: **BM User Organic −204/d (−48,0%)** · PoP −26,6% cờ đỏ structural · ASO-addressable chỉ ~19% Adr drop

Mỗi source = Vấn đề (absolute drop + % Adr drop) → Giải pháp:

- **Search via listing −28/d (14% Adr drop):** Generic keywords sụp 80–95% (辞書/jlpt/kanji) — Migii 54K + Todaii 45K competitor scale 🟡 + metadata quota lãng phí (Short 44%, Desc 18%, What's New EMPTY) 🟢 → **Metadata incremental** (Title + 辞書, Short 44%→65%, Desc 18%→40% với 2 kw phase 1, monitor 2 tuần, phase 2 add kw 3-5), deploy **sau** P0 prerequisite Sensor Tower Android verify
- **Store CR −4,05pp YoY (gap peer −27pp, tương đương −30/d installs):** Visitors flat 748/d → vấn đề CR thuần, root element chưa identify 🟡 → **Audit elements above-fold** (icon + title + short desc + first 3 SS + video vs Migii/Todaii) → **A/B test element highest-hypothesis** qua Store Listing Experiments. KHÔNG commit thẳng screenshot
- **Non-Search via listing −10/d (5% Adr drop):** flat YoY → không action ưu tiên. Setup Google Play API per-country P2 để decompose Explore/Referrer sâu hơn
- **Not via listing −166/d (81% Adr drop) — NGOÀI ASO scope:** derived gap (BM Org − PC Store) = path install không qua store listing (re-install "Your apps" + attribution variance) → **Flag UA Leader / Performance Leader** cohort/retention analysis. ASO không target

---

**Severity độc lập per platform:** iOS YoY −18% (structural, settled từ T2) · Adr YoY −48% (continuing decline).

**Decision gate trước deploy:** P0 prerequisite (Sensor Tower Historical iOS + Android) 2 tuần → Leader MKT approve 1 trong 3 paths:
- **(A) Reachable** (Mazii còn top 20) → proceed metadata incremental
- **(B) Dominated** (Mazii ngoài top 50) → pause metadata, escalate UA Leader + UAC generic
- **(C) Mixed** → selective metadata chỉ cho keyword còn reachable

---

## Detail Report

### A. JP iOS

#### A.1 User Organic — PoP & YoY

| Metrics | T3/2026 | T2/2026 | **PoP** | T3/2025 adj | YoY |
|---|---:|---:|---:|---:|---:|
| BM User Organic | **174,8/d** | 214,0/d | **−18,3%** | 214,0/d | **−18,3%** |
| ASC Organic (ASC − ASA) | 164,4/d | 191,3/d | −14,1% | 212,4/d | **−22,6%** |

*Data hợp lệ.* PoP = YoY = −18,3% (BM) → iOS settle level mới từ T2/2026. Drop structural, không seasonal — PoP flat xác nhận không có sự kiện gần đây.

#### A.2 Funnel Organic: Impression → Install

| Metrics | T3/2026 | T2/2026 | **PoP** | T3/2025 | YoY |
|---|---:|---:|---:|---:|---:|
| Impression organic | 4.783/d | 5.872/d | **−18,5%** | 6.140/d | **−22,1%** |
| Install organic | 164,4/d | 191,3/d | −14,1% | 212,4/d | **−22,6%** |
| CR Imp → Install | 3,44% | 3,26% | +0,18pp | 3,46% | −0,02pp |

*Data hợp lệ.* Drop ở **Impression** (−22,1% YoY), CR stable → giả thuyết đầu tiên là **visibility (ranking/discoverability)**. PPV stage skip — methodology Apple có overlap ASA click vs unique PPV, Install include re-download bypass PPV → aggregate CR Install/PPV > 100% (verified empirically: T3/26 = 242%) → không dùng làm funnel stage, chỉ CR Imp→Install overall (xem [asc-data-methodology.md §2.1](../../knowledge-base/data-notes/asc-data-methodology.md)).

**⚠️ Caveat causation — alternative hypothesis chưa loại trừ:** Impression drop có thể do (a) Mazii rank ngoài top 10 (xem A.4) hoặc (b) **App Store search demand cho generic keywords giảm** (user JP shift hành vi dùng AI assistants, Google translate...). Disambiguate cần **App Store search volume trend per keyword JP 2025-2026** — data chưa có trong project (`kw Volume/MA_kwSearchVol_JP_2025.csv` thực tế là Google Ads estimator Vietnam, không phải App Store). Cross-check indirect: nếu competitor Migii/Todaii iOS cũng flat/giảm DL YoY → demand shrink; nếu competitor tăng → Mazii-specific ranking issue.

#### A.3 Source decompose — Install Organic (daily avg)

| Source | T3/2026 | T2/2026 | **PoP** | T3/2025 | YoY | Share |
|---|---:|---:|---:|---:|---:|---:|
| **StoreSearch** | **130,2/d** | 143,9/d | −9,5% | 168,8/d | **−22,8%** | 79,2% |
| Browse | 14,8/d | 16,9/d | −12,0% | 14,8/d | +0,4% | 9,0% |
| **AppReferrer** | **17,0/d** | 28,0/d | **−39,2%** | 26,9/d | **−36,7%** | 10,4% |
| WebReferrer | 2,3/d | 2,6/d | −12,2% | 2,0/d | +14,8% | 1,4% |

*Data hợp lệ.* **Contribution to iOS ASC Organic drop YoY (−48/d):** StoreSearch −39/d (**~80% iOS drop**) + AppReferrer −10/d (**~21% iOS drop**). Browse & WebReferrer ≈ 0/d contribution. 2 driver trong iOS: ranking/keyword (StoreSearch) + cross-promotion volatility (AppReferrer). Action ASO iOS đánh vào 2 path này.

#### A.4 Sub-source — StoreSearch keyword ranking (Sensor Tower 2025)

**Top keyword ranking Mazii iOS JP** (từ [MA_kwRanking_JP_2025.csv](../../Raw%20Data/Market%20Metrics/2025/kw%20Ranking/MA_kwRanking_JP_2025.csv)):

| Keyword | Rank | 7D Change | DL PoP Growth | Type |
|---|---:|---:|---:|---|
| **mazii** (brand) | **1** | 0 | −2,5% | Branded |
| 辞書 | 46 | **+9 (xấu)** | **−90,9%** | Generic |
| 国語辞典 | 25 | — | — | Branded |
| japanese dictionary | 5 | +2 | −59,0% | Competitor |
| kanji | 18 | **+12 (xấu)** | — | Competitor |
| jlpt | 25 | **+10 (xấu)** | — | Branded |

**Distribution:** Mazii ranked 59/106 keywords. Top 1–10: 25 · Top 11–25: 15 · Top 26–100: 15 · >100: 4. 4/6 keyword top generic/competitor type đều ngoài top 10 và đang xấu đi 7D.

*Data note:* Sensor Tower là **snapshot single-point 2025**, không time-series. Không có YoY rank position T3/26 vs T3/25. Chỉ có direction 7D. Để có YoY rank cần Sensor Tower Historical tier hoặc lưu snapshot định kỳ từ giờ.

*Cross-source confirm:* DL PoP Growth Sensor Tower (brand −2,5%, generic −91%) khớp chiều với Play Console Adr keyword aggregate (brand +11%~+101%, generic −80%~−95%) và BM iOS YoY −18,3% + Adr YoY −48% → evidence "brand giữ, generic sụp" vững từ 3 nguồn độc lập.

**Metadata audit iOS (snapshot hiện tại — đã có từ audit 05/04):** Title 30/30 chars có "JLPT" nhưng **thiếu 辞書 + マジー**. Description 1.162/4.000 chars (**29% quota, lãng phí 71%**). What's New "Fix bugs" (mất keyword freshness signal). Rating 4,31★ thấp hơn Play Store 4,69★.

#### A.5 Giải pháp

| # | Priority | Vấn đề | Nguyên nhân | Giải pháp | Kỳ vọng |
|---|---|---|---|---|---|
| 1 | **P0** | **Prerequisite: chưa có YoY rank direction iOS** — Sensor Tower 2025 single snapshot | Data Sensor Tower hiện tại chỉ 1 điểm 2025, không time-series historical | Setup Sensor Tower Historical tier (hoặc snapshot monthly từ giờ) cho 5 core keyword + top 20 generic — Mazii + Migii + Todaii + JLPT Test AI Sensei + MOJi辞書. **Blocker cho A.5 #2** — quyết định metadata có giải quyết được ranking hay phải escalate UAC | Decision input cho #2 (metadata có fix được ranking hay không) · 🟢 Verified methodology · 1 tuần setup + 1 tuần read |
| 2 | **P0 (sau #1)** | **Impression organic −22,1% YoY** (StoreSearch chiếm 80% iOS drop) | Mazii rank ngoài top 10 generic keywords: 辞書 #46, jlpt #25, kanji #18 — 4/6 top kw đang xấu đi 7D (🟢 Verified từ Sensor Tower snapshot). Metadata iOS quota lãng phí: Title thiếu 辞書+マジー, Description 29%, What's New="Fix bugs" (🟢 Verified từ ASO audit 05/04). **Caveat alternative:** demand-side shrink chưa loại trừ (xem A.2 caveat) | Metadata iOS rollout **incremental** (tránh keyword-stuffing penalty): (a) Tuần 1-2: Title thêm 辞書 (keyword #1 priority) + Description 29%→45% với 2 keyword generic (辞書 + JLPT) + What's New refresh. (b) Monitor ranking + quality score 2 tuần. (c) Nếu OK + ranking improve → tuần 4 add keyword 3-5 (kanji/漢字/日本語). (d) Nếu #1 show competitor đã chiếm top 10 rank → pause metadata, escalate UA Leader + UAC generic keyword | Phục hồi 30–50% gap Impression × discount 0,7 (competitor counter-move + re-index delay) → **+10 đến +17 installs organic/d** · 🟡 Likely · 2 tuần deploy + 4–8 tuần re-index. Nếu #1 confirm competitor dominate → kỳ vọng giảm 50% |
| 3 | **P1** | **AppReferrer install −36,7% YoY, −39,2% PoP** (pool 10% nhưng drop nặng nhất per source). **Breakpoint: cliff late Feb–Mar 2025** (cliff monthly 53→66→27/d giữa T2/25–T3/25) | Event xảy ra late Feb/Mar 2025 — Mazii pre-T3/2025 đã ở level thấp; T3/26 vs T3/25 chỉ phản ánh decay tiếp theo, không phải event mới (🟢 Verified từ monthly AppReferrer daily scan 2025-2026). Nguyên nhân cliff: cross-promotion Todaii/Migii dừng/thay đổi OR Mazii unilateral remove (⚠️ Assumption, cần Product confirm) | **Flag Product team với actionable context:** "AppReferrer iOS daily avg cliff monthly late Feb–Mar 2025 (từ 66/d T2/2025 xuống 27/d T3/2025, tiếp tục decay 17/d T3/2026). Sự kiện nào ngày đó? Cross-promotion partner unlink? Mazii remove referrer integration? App update break deep-link?" | Nếu recovery về level pre-cliff T2/2025 (66/d) → **+49 installs/d** · ⚠️ Assumption · Phụ thuộc Product confirm + action bên ngoài ASO |
| 4 | **P1** | **Browse rate chưa tối ưu** (Browse install flat YoY +0,4% nhưng Impression Browse giảm 44% — visibility Today/Featured) | Thiếu App Preview Video + In-App Events → Apple prioritize listings có APV cho feature slot (🟡 Likely) | Sản xuất App Preview Video 30s hero demo + In-App Events (JLPT pre-exam event T4-6, T10-11 theme) | Browse Impression recovery → **+3 đến +5 installs/d** · 🟡 Likely · 3–4 tuần sản xuất |

---

### B. JP Adr

#### B.1 User Organic — PoP & YoY

| Metrics | T3/2026 | T2/2026 | **PoP** | T3/2025 | YoY |
|---|---:|---:|---:|---:|---:|
| BM User Organic | **220,9/d** | 300,7/d | **−26,6%** | 424,5/d | **−48,0%** |

*Data hợp lệ.* PoP **−26,6%** là cờ đỏ (>20% PoP = structural). YoY **−48%** là severity nặng nhất project. Drop structural, không seasonal (check H4 trong Hypothesis list, 1-year baseline caveat).

**Methodology note (không phải scope split):** Cross-reference BM User Organic vs PC Store Install cho consistency check:
- PC Store Install T3/26 = 172/d (install qua store listing, first-install only)
- Gap 49/d = BM Org − PC Store = install không qua store listing page (re-install "Your apps" + attribution variance, không có file raw tách biệt)
- Gap T3/25 tương ứng = 215/d — gap lớn hơn nhiều, có thể indicate cohort behavior thay đổi nhưng **ngoài ASO scope** (xem scope-boundaries.md §2.3 về NU/RU breakdown)

→ **Flag cross-team (không drive ASO action):** gap BM − PC Store drop 166/d YoY là signal đáng để UA Leader / Performance Leader investigate sâu (cohort analysis, retention, re-install behavior). ASO Specialist không compute/attribute gap này, chỉ note methodology cross-check.

#### B.2 Source decompose within User Organic — Search vs Non-Search (via store listing)

Android Play Console data structure:
- **Per-market (reliable):** `Store/` (install qua store listing JP, all sources) + `Keyword/` (Search organic JP)
- **Aggregate all markets only:** `TrafficType/` (Search/Explore/Ads), `UTM/` (FB/Google/Insta paid + Unassigned/Other organic)

Per-market source decompose (via store listing path):

| Component | T3/2026 | T2/2026 clean* | **PoP** | T3/2025 | YoY | Share User Organic T3/26 |
|---|---:|---:|---:|---:|---:|---:|
| **Search via listing** (Keyword file) | 22/d | 24/d | −8,3% | 50/d | **−56,3%** | 10,0% |
| **Non-Search via listing** (Store − Keyword) | 150/d | 156/d | −3,8% | 160/d | **−6,1%** | 67,9% |
| **Store listing total** (PC Store) | 172/d | 180/d | −4,4% | 210/d | −18,2% | 77,9% |
| **Not via listing** (BM Org − PC Store)† | 49/d | 121/d | −59,5% | 215/d | — | 22,1% |
| **BM User Organic total** | 221/d | 301/d | −26,6% | 425/d | −48,0% | 100% |

> *T2/2026 clean loại spike 18–23/02 (ảnh hưởng cả Search + Non-Search via listing, peak 301 install vs ~170 baseline).
> †"Not via listing" là **derived** (BM Org − PC Store), không phải raw source. Include re-install qua "Your apps" + attribution variance. **ASO action không target path này** — flag UA Leader / Performance Leader nếu cần cohort analysis.

*Data hợp lệ.* **Contribution to Adr BM User Organic drop YoY (−204/d):**
- Search via listing −28/d = **~14% Adr drop** (ASO lever chính)
- Non-Search via listing −10/d = **~5% Adr drop** (flat, ít cần action)
- Not via listing −166/d = **~81% Adr drop** (NGOÀI ASO scope, flag cross-team)

Trong phần ASO-addressable (~19% Adr drop tức 38/d), Search chiếm 74% (28/38) + Non-Search 26% (10/38). Bài toán ASO trên Adr tập trung vào **Search ranking** — driver chính trong path listing. Non-Search listing flat → không ưu tiên. Phần not-via-listing (81% Adr drop) flag UA Leader/Performance Leader (xem B.6 #5).

#### B.2a Non-Search breakdown — ESTIMATE từ aggregate TrafficType + UTM

Aggregate all markets cho phép ước tính tỷ lệ Explore vs Other trong Non-Search JP (caveat dưới).

**Aggregate ratios T3/2026** (daily avg install, [`TrafficType/`](../../Raw%20Data/UA/ASO/Play%20Console/TrafficType/) + [`UTM/`](../../Raw%20Data/UA/ASO/Play%20Console/UTM/)):
- TT Search: 206/d (52,8% of Search+Explore organic)
- TT Explore: 184/d (47,2% of Search+Explore organic)
- Ratio Explore/Search = 0,89

**JP Non-Search estimate T3/26** (apply aggregate ratio):

| Component | T3/26 estimate | Method |
|---|---:|---|
| Explore (browse/featured JP) | ~20/d | JP Search 22 × 0,89 |
| Other (Referrer organic + Direct + UAC landing on store) | ~130/d | Non-Search 150 − Explore 20 |

**Caveat:** ước tính giả sử JP Explore:Search ratio ≈ aggregate (không verify được). Nếu JP skew khác (VD Explore JP thấp hơn do thị trường discover tập trung search hơn) → estimate lệch. Cần fetch Google Play Developer API với country filter để verify.

**⚠️ Attribution shift visible trong aggregate 2025→2026 — YoY aggregate unreliable:**

| Source (aggregate) | T3/2026 install/d | T3/2025 install/d | Note |
|---|---:|---:|---|
| TT Ads (UAC paid) | 574 | 1 | Attribution config change |
| UTM Unassigned (organic) | 753 | 34 | Attribution config change |
| UTM FB+Insta+Google (paid) | 64 | 120 | Likely real drop but mixed với attribution shift |

Tham chiếu [`global.md`](../../knowledge-base/data-notes/global.md): "Google Ads method change 13/03/2026". **Chỉ dùng aggregate cho within-period ratios (T3/26 only), KHÔNG dùng aggregate cho YoY.** JP per-market data (Store + Keyword) vẫn reliable cho YoY vì là aggregate của all sources landing trên JP store page, không bị tách theo attribution source.

*Action-ready data gap:* Google Play Developer API có endpoint `acquisitionPerformance` với country filter → có thể fetch TrafficType per-country cho JP. Nếu setup được → decompose Non-Search JP per-source chính xác (P1 data request).

#### B.3 Funnel Organic Search (Play Console Keyword per-market)

| Metrics | T3/2026 | T2/2026 (clean)* | **PoP** | T3/2025 | YoY |
|---|---:|---:|---:|---:|---:|
| Keyword Visitors | 99/d | 108/d | −8,3% | 177/d | **−44,1%** |
| Keyword Installs | 22/d | 24/d | −8,3% | 50/d | **−56,0%** |
| CR Vis → Install | 22,28% | 21,65% | +0,63pp | 28,26% | **−5,98pp** |

> *T2/2026 clean loại spike 18–23/02 (6 ngày, peak 273 visitors vs median ~95), dùng 22 ngày còn lại làm baseline.

*Data hợp lệ.* YoY **−44% Visitors / −56% Installs + CR drop 6pp** — vừa mất ranking (ít traffic tới listing), vừa CR keyword thấp hơn khi đã tới. PoP clean nhỏ (−8%) → drop nặng đã xảy ra trước T3, T3 giữ level thấp mới.

#### B.4 Store CR funnel — Visitors → Install (all sources)

| Metrics | T3/2026 | T2/2026 | **PoP** | T3/2025 | YoY |
|---|---:|---:|---:|---:|---:|
| Store Visitors | 748/d | 742/d | +0,8% | 749/d | −0,1% |
| Store Install | 172/d | 194/d | −11,4% | 210/d | **−18,2%** |
| Store CR | **23,01%** | 24,82% | −1,81pp | 27,06% | **−4,05pp** |
| Peer CR Avg | 49,78% | 50,00% | — | 44,90% | — |
| **CR gap vs peer** | **−26,77pp** | −25,18pp | — | −17,84pp | **gap mở thêm 8,93pp** |

*Data hợp lệ.* Store Visitors ổn định YoY (~flat) → **vấn đề KHÔNG ở discovery** (user tới page đều đặn). Vấn đề **ở CR** (giảm 4,05pp YoY + gap vs peer mở rộng 9pp/năm). Bài toán metadata/visual persuasion trên listing, không phải ranking.

#### B.5 Keyword-level breakdown (brand vs generic) — Q1/2026 vs prior period

| Nhóm keyword | Visitors vs prior | Install vs prior |
|---|---:|---:|
| **Brand** (mazii, mazi, mazii app, mazii japanese, mazzi, maji) | +11% đến +101% | +13% đến +69% |
| **Generic — 辞書** | **−91,95%** | −51,48% |
| **Generic — 国語辞典** | −80,60% | −49,31% |
| **Generic — 辞書アプリ 無料** | −95,19% | −75,41% |
| **Generic — 国語辞典 無料** | −95,37% | −71,59% |
| **japanese dictionary** | −91,61% | −16,28% |
| **kanji** | −90,86% | −67,67% |
| **japanese learning apps** | −87,04% | −59,38% |
| **shirabe jisho** | −91,59% | +4,17% |
| **jisho** | −86,23% | −28,77% |

*Data hợp lệ.* Pattern **brand tìm được (+11~+101%), generic biến mất (−80~−95%)**. Drop đồng loạt 80–95% trên nhiều keyword không liên quan về mặt semantic = dấu hiệu **algorithm shift hoặc competitor scaling**, không phải metadata Mazii thay đổi (Description Adr T3/2025 cũng 18% quota, không khác T3/2026).

*Data note:* Play Console Keyword có visitors/installs per keyword nhưng **không có rank position**. Sensor Tower ranking file trong project iOS-focused (có column Paid Search State = ASA). Android SERP position chưa có → cần export Sensor Tower Android / AppTweak để verify rank Mazii vs competitor Adr.

**Competitor context JP Adr** (Mazii vẫn #1 nhưng áp lực từ top 3 scale): Mazii **93.753 DL** · Migii JLPT **54.421 DL** · Todaii **45.443 DL** ([Market Share Adr 2025](../../Raw%20Data/Market%20Metrics/2025/Market%20Share/MA_marketMetrics_JP_Adr_2025.csv)). Migii scale từ nhỏ lên ~58% Mazii DL — tạo áp lực ranking generic keywords JLPT + learn Japanese. Chi tiết landscape tại [insights/jp.md](../../knowledge-base/insights/jp.md).

**Metadata audit Adr (snapshot hiện tại — từ audit 05/04):** Title 29/50 chars có マジー **thiếu 辞書+JLPT**. Short description **35/80 (44% quota, lãng phí 56%)**. Description **728/4.000 (18% quota, lãng phí 82%)**. What's New **EMPTY** (mất keyword freshness). Rating 4,69★ (92.443 ratings) — tốt, không phải vấn đề CR.

#### B.6 Giải pháp

| # | Priority | Vấn đề | Nguyên nhân | Giải pháp | Kỳ vọng |
|---|---|---|---|---|---|
| 1 | **P0** | **Prerequisite: Android SERP rank position chưa có data** — PC Keyword chỉ có visitors/installs, không rank | Sensor Tower export hiện tại iOS-focused. Android rank chưa export | Export Sensor Tower Android (hoặc AppTweak) cho JP Play Store — 5 keyword core + top 20 generic, tracking Mazii + top 5 competitor (Migii, Todaii, 漢字検索, Takoboto, Kanji Study). **Blocker cho #2** — quyết định metadata có fix được rank hay phải escalate UAC | Decision input cho #2 · 🟢 Verified methodology · 1 tuần setup + 1 tuần read |
| 2 | **P0 (sau #1)** | **Search via listing −56% YoY** (từ 50/d → 22/d, 14% Adr drop trong ASO scope) — generic keywords sụp 80–95% đồng loạt | (a) Competitor scaling cùng segment: Migii 54K + Todaii 45K chiếm ranking generic learn Japanese/JLPT (🟡 Likely, cần #1 verify). (b) Metadata Adr quota lãng phí: Short 44%, Desc 18%, What's New EMPTY (🟢 Verified từ ASO audit). **3 hypothesis chưa disambiguate:** algorithm shift · competitor dominate · Mazii metadata penalty — decide sau #1 | Metadata Adr rollout **incremental** (tránh keyword-stuffing penalty): (a) Tuần 1-2: Title thêm 辞書 · Short desc 44%→65% với 2 keyword primary + CTA · Description 18%→40% với 2-3 keyword core (辞書/JLPT). Fill What's New. (b) Monitor ranking + Play quality score + reviews 2 tuần. (c) Nếu OK → tuần 4 add keyword 3-5 (kanji/漢字/日本語) + Short desc 80%. (d) Nếu #1 cho thấy competitor đã chiếm top → pause, escalate UA Leader + UAC generic | Phục hồi 30–50% Search gap × discount 0,7 (competitor counter-move + re-index delay) → **+6 đến +10 installs organic/d** · 🟡 Likely · 2 tuần deploy initial + 4–8 tuần re-index. Nếu #1 confirm competitor dominate → kỳ vọng giảm 50% |
| 3 | **P1** | **Store CR −4,05pp YoY** (27%→23%), gap peer mở từ −17,8pp → −26,8pp | Traffic Store Visitors **ổn định** (~flat YoY), vấn đề **ở CR thuần** — user tới page nhưng không cài (🟢 Verified từ funnel decomposition). **Root cause chưa disambiguate:** CR drop có thể do icon / title / short description / screenshots / video / rating display / description / reviews shown — chưa evidence element nào. Rating 4,69★ tốt (loại trừ rating) | **2-step approach — KHÔNG commit thẳng screenshot:** (a) Tuần 1: audit toàn bộ listing elements above-fold (icon + title + short desc + first 3 screenshots + video) vs competitor Migii/Todaii. Hypothesis priority element. (b) Tuần 2-4: A/B test element highest-hypothesis first qua Play Console Store Listing Experiments. Element winning → scale. | Kỳ vọng CR recovery phụ thuộc element đúng: 1pp × 748 visitors = +7,5 installs/d **lý thuyết**. Realistic bracket: (a) identify đúng element lần đầu: +4-7/d, (b) wrong element → retry: +2-4/d, (c) competitor counter-move cùng kỳ: +1-3/d. **Plan conservative: +4 installs/d** · 🟡 Likely · 4–6 tuần |
| 4 | **P1** | **Non-Search per-source breakdown chưa có per-country** — aggregate TT/UTM không decompose được JP chính xác + attribution shift làm YoY aggregate unreliable | Play Console export hiện tại aggregate all markets cho TrafficType + UTM (trừ Store + Keyword đã có per-market) | Setup Google Play Developer API fetch `acquisitionPerformance` endpoint với country filter → decompose Non-Search JP per-source (Explore / Referrer organic / UAC landing) chính xác | Confirm/reject Explore vs Other drop → refine B2/B6 action · 🟢 Verified methodology · 1 tuần setup + ongoing |
| 5 | **Flag cross-team** | **Gap "not via listing" path drop lớn** (BM Org − PC Store từ 215/d T3/25 → 49/d T3/26, ~166/d = 81% tổng BM User Organic drop) — NGOÀI ASO scope | Gap này là path install không qua store listing (re-install qua "Your apps", deep-link external, attribution variance). Không có data raw tách biệt — derived number. NU/RU cohort breakdown ngoài ASO scope theo scope-boundaries §2.3 | **Flag UA Leader / Performance Leader:** gap BM Org − PC Store drop 166/d YoY là signal cohort/retention đáng investigate. ASO chỉ action lên path qua store listing. Cohort analysis (NU vs RU, retention paid vs organic) cần skill khác drive | ASO không compute/target path này · ⚠️ Ngoài ASO scope · Flag cross-team theo scope-boundaries §3.5 |

---

## Cross-check methodology

| Period | BM Tổng iOS | ASC 4-source raw | BM Org adj | ASC − ASA | Gap BM Org vs ASC−ASA |
|---|---:|---:|---:|---:|---:|
| T3/2025 adj | 11.415 | 11.051 | 6.633 | 6.585 | 0,7% ✓ |
| T2/2026 | 11.498 | 10.651 | 5.991 | 5.356 | 10,6% (Feb 28d, institutional ratio cao hơn) |
| T3/2026 | 11.693 | 11.299 | 5.419 | 5.095 | 6,0% ✓ |

**Adr:** BM Organic T3/26 = 6.847 ≥ PC Store Install T3/26 = 5.330 (gap 1.517 = re-install organic không qua listing, khớp methodology [§4 asc-data-methodology](../../knowledge-base/data-notes/asc-data-methodology.md)).

*Không có trend conflict giữa các nguồn.* 3 nguồn (BM, ASC, Sensor Tower) cùng chiều xác nhận organic iOS −18% đến −23% YoY và Adr −48% YoY.

## Hypothesis list

| # | Hypothesis | Confidence | Data/Action |
|---|---|---|---|
| H1 | Competitor scaling (Migii, JLPT Test AI Sensei, MOJi辞書 trên iOS) chiếm ranking generic → organic drop | 🟡 Likely (iOS Sensor Tower xác nhận rank Mazii ngoài top 10) · 🟡 Likely (Adr chưa có rank data) | iOS: verified từ Sensor Tower 2025 — Mazii ngoài top 10 cho 4/5 core generic kw. Adr: export Sensor Tower Android để verify rank vs competitor. |
| H2 | Metadata quota lãng phí → giảm relevance signal | 🟢 Verified (từ audit 05/04) → 🟡 Likely impact ranking | A/B test: deploy metadata → track ranking 4–8 tuần để confirm causation |
| H3 | iOS AppReferrer drop do cross-promotion Todaii/Migii bị dừng | ⚠️ Assumption | Product confirm mechanism |
| H4 | JLPT seasonality T3 thấp → organic PoP T2→T3 giảm | ❌ Bác bỏ (tạm) | T2/2025→T3/2025 Adr daily −2,4% flat → không seasonal. Caveat: 1 năm baseline chưa robust, cần 2024 cross-check |
| H5 | Store CR Adr drop do competitor visual/metadata upgrade → Mazii listing thua persuasion | 🟡 Likely | Audit screenshot + listing Migii/Todaii vs Mazii |
| H6 | Re-install organic Adr drop = product pain point (retention issue) | ⚠️ Assumption (ngoài ASO scope) | Flag Performance / Product team |

**Action-ready (sequential dependency):**

| # | Priority | Action | Dependency | Timeline |
|---|---|---|---|---|
| 1 | **P0 prerequisite** | Setup Sensor Tower Historical cho iOS + Export Sensor Tower Android cho JP — 5 core keyword × 2 platform + top 5 competitor | None | 1 tuần setup + 1 tuần read |
| 2 | **P0 (sau #1)** | Metadata iOS + Adr rollout **incremental** (2-3 keyword trước, monitor 2 tuần, rồi add tiếp) — tránh keyword-stuffing penalty | #1 confirm Mazii còn reachable top 10 | Tuần 1-2 deploy phase 1 + Tuần 4 phase 2 |
| 3 | **P1** | CR element audit Adr (icon + title + short desc + SS + video vs competitor) → A/B test element highest-hypothesis qua Store Listing Experiments — KHÔNG commit screenshot mà chưa identify element | None (parallel với #2) | 4-6 tuần |
| 4 | **P1** | App Preview Video + In-App Events iOS (JLPT pre-exam T4-6, T10-11 theme) | None (parallel) | 3-4 tuần sản xuất |
| 5 | **Flag cross-team** | Flag Product với actionable context — AppReferrer iOS cliff Feb-Mar 2025 (66→27/d monthly), ngày X event nào? | None | Send tuần này |
| 6 | **Flag cross-team** | Flag UA Leader / Performance Leader — gap not-via-listing Adr drop 166/d YoY cần cohort/retention analysis | None | Send tuần này |
| 7 | **P2** | BM JP Adr 2024 data cho seasonality 2-year baseline (robust H4) + App Store search volume trend JP (disambiguate demand vs ranking) | None | 2-3 tuần fetch |
| 8 | **P2** | Google Play Developer API fetch `acquisitionPerformance` per-country cho Non-Search JP decompose | None | 1 tuần setup + ongoing |

**Decision gate #1 → #2 (Kill Question):** Sau #1 có rank data, Leader MKT chọn path:
- **Mazii còn top 20 generic** (reachable) → proceed #2 metadata incremental
- **Mazii ngoài top 50 generic** (competitor dominate) → pause #2 metadata, escalate UAC generic keyword (chuyển UA Leader scope)
- **Mixed** → #2 selective chỉ cho keyword còn reachable

---

## Data gaps còn lại

1. **iOS SERP ranking time-series** — Sensor Tower 2025 snapshot single-point, không có YoY direction. P0 setup recurring snapshot.
2. **Android SERP ranking** — Sensor Tower export hiện tại iOS-focused. P0 export Android.
3. **Retention D1/D7/D30 paid vs organic** — không có data, không thể tách re-install root cause (product vs expectation mismatch).
4. **2024 baseline Adr** — cần cho robust hóa seasonality test (H4).

Các data gap khác đã scan hết qua semantic pattern (xem [CLAUDE.md §Data Registry](../../CLAUDE.md)) — không có file ẩn.

---

## The Evil — Phản biện (v2 — sau 3 hotfix)

> Phản biện fresh trên state report sau 3 hotfix (tree inspection + source/path framing + within-platform attribution) | Checklist: [domain-checklist-ua.md](../../.claude/skills/the-evil/references/domain-checklist-ua.md) | Cường độ: **Brutal** — report sẽ trình Leader MKT với P0 action budget implication | 5 góc: Logic & Data Integrity · Blind Spots · Pre-mortem · Decision-forceability · Scope discipline | Ngày: 14/04/2026

### Tổng quan

- **Số lỗ hổng:** 0 Critical · 6 Major · 3 Minor · 2 Blind Spot
- **Đánh giá tổng thể:** **Solid foundation, action layer còn yếu (7,5/10)** — data hygiene + within-platform attribution sau hotfix đã vững. Issues còn lại tập trung vào: (a) causation jump giữa symptom và action, (b) evidence thiếu cho CR root cause, (c) priority/ordering của action chưa force decision.
- **Tóm tắt 1 dòng:** Diagnosis layer chắc; prescription layer có vài gap nếu deploy mà chưa xác định "vấn đề thật ở đâu" trước.

### Data Hygiene Check (§1 checklist UA)

- Platform scope: ✅ iOS + Adr rõ ràng, không mix
- Data sources: ✅ BM (Mazii internal) + Sensor Tower (competitor) tách biệt, caveat ghi
- Revenue: N/A (report organic only, không đụng revenue)
- Time period: ✅ Daily avg, period length normalize, anomaly scan baseline
- Pre-flight data scan: ✅ Tree inspection đầy đủ TrafficType + UTM sau hotfix #1

### Chi tiết phản biện

#### [MAJOR 1] Causation jump: Impression drop → "Mazii rank ngoài top 10" — chưa loại trừ demand drop

- **Góc:** Logic & Data Integrity · §4.4.2 ASO Fallacy
- **Vấn đề:** A.2 iOS ghi "drop ở Impression −22,1% YoY → vấn đề visibility/ranking". Jump sang attribution ranking mà không loại trừ alternative: **search demand cho generic keywords giảm** (nếu user JP search 辞書/kanji ít hơn, impression drop bất kể Mazii rank).
- **Evidence disambiguation needed:** App Store search volume trend cho generic keywords 2025-2026.
- **Check data hiện tại:** `kw Volume/MA_kwSearchVol_JP_2025.csv` — thực ra là Google Ads estimator cho Vietnam Google Search campaign, KHÔNG phải App Store search volume JP. **Data gap confirmed** sau khi đọc file.
- **Gợi ý:** (a) Thêm data gap vào section "Data gaps còn lại" — "App Store search volume trend per keyword (iOS/Android) cho JP — chưa có data". (b) Trong A.2, bracket claim: *"Attribution ranking giả sử search demand không drop đồng kỳ. Alternative: demand giảm → impression giảm bất kể rank. Disambiguate cần App Store search volume data."*

#### [MAJOR 2] Action ordering inverted — metadata deploy trước khi verify competitor đã chiếm top chưa

- **Góc:** Decision-forceability · §4.3 Market Position
- **Vấn đề:** B.6 list #1 (metadata remediation) parallel với #3 (export Sensor Tower Android). Logic sai — nếu competitor đã chiếm top rank Adr (H1 Likely), metadata Mazii alone không bridge được gap, cần UAC generic keyword bid (ngoài ASO scope, chuyển UA Leader).
- **Tại sao nghiêm trọng:** Deploy metadata 2 tuần + wait re-index 4-8 tuần = 6-10 tuần. Nếu sau 6 tuần không recover, mới export Sensor Tower và phát hiện competitor đã top → 2 tháng lãng phí.
- **Gợi ý:** Đổi ordering — B.6 #3 (Sensor Tower Android export) = P0 **prerequisite** trước khi commit #1. 1 tuần setup + 1 tuần read = 2 tuần có rank data → decision tree:
  - Nếu Mazii rank top 20 cho 辞書/jlpt/kanji (còn reachable) → deploy metadata P0 #1
  - Nếu Mazii rank > 50 (competitor đã dominate) → pause metadata, escalate UA Leader + UAC budget
- Tương tự iOS A.5: setup Sensor Tower tracking recurring (#4) hiện là P2, nên upgrade P0 để có baseline trước khi deploy metadata.

#### [MAJOR 3] Store CR drop 4pp attribute thẳng sang screenshot — chưa evidence disambiguate

- **Góc:** Blind Spots
- **Vấn đề:** B.4/B.6 #2 claim "Store CR drop → Screenshot redesign first 3 frames". Evidence chain: funnel decomposition (Visitors flat, CR drop, Installs drop) → đúng rằng vấn đề ở CR. Nhưng **CR listing** bao gồm nhiều yếu tố: icon, title, short description, rating stars, screenshots, description, video, reviews quote, price/free tag. Report jump thẳng sang screenshot mà không evidence.
- **Alternative causes chưa loại trừ:**
  - Icon Mazii có thay đổi gần đây không? (không có data)
  - Rating 4,69★ vs competitor? (Mazii tốt, không phải vấn đề — ✅ loại trừ được)
  - Video có hay không? (chưa ghi)
  - Short description hiện tại persuasive hay không? (chưa audit)
  - Pricing/paywall gần page có thay đổi không? (chưa check product)
- **Gợi ý:** B.6 #2 nên propose **A/B test sequence** chứ không commit thẳng screenshot: (1) audit toàn bộ elements first 3 (above fold), (2) hypothesis per element, (3) A/B test element highest-impact first. Hoặc gộp #2 với audit: "Audit listing elements first → A/B test winner element". Kỳ vọng "+7,5 installs/d per 1pp" cũng chỉ đúng nếu identify đúng element.

#### [MAJOR 4] B.6 #2 CR recovery math không bracket counter-move (issue cũ chưa fix)

- **Góc:** Pre-mortem
- **Vấn đề:** "Mỗi 1pp CR recovery → +7,5 installs/d (×748 visitors)" — math đúng nhưng giả định:
  - Store Visitors flat 748/d (đang đúng hiện tại)
  - Competitor Migii/Todaii không counter-move visual trong 3-4 tuần
  - Improvement thật là 1pp, không 0,3-0,5pp
- **Gợi ý:** Bracket: *"Kỳ vọng 1pp × 748 = +7,5/d với 3 giả định: (a) visitors flat, (b) competitor không counter-move, (c) A/B test win 1pp tuyệt đối. Realistic range: +2 đến +7,5/d. Conservative plan: +4/d."*

#### [MAJOR 5] AppReferrer iOS drop: breakpoint date chưa compute, Product flag sẽ bị hỏi lại

- **Góc:** Blind Spots
- **Vấn đề:** A.5 #2 flag Product team về cross-promotion mechanism nhưng không nói "drop bắt đầu khi nào". Product sẽ hỏi lại — gap khi so T3/2025 (27/d) vs T3/2026 (17/d) không cho biết timing drop.
- **Check easy trong 10 phút:** Load BM iOS AppReferrer daily 2025-2026 → scan breakpoint. Có thể drop cliff ngày X hoặc slow decay.
- **Gợi ý:** Compute breakpoint date **trong report** (không defer Product): *"AppReferrer daily breakpoint: [ngày X]. Drop từ Y/d xuống Z/d. Query Product: event nào ngày X? Cross-promotion thay đổi / app listing đối tác unlink?"*. Flag actionable > flag open-ended.

#### [MAJOR 6] iOS A.2 Funnel bỏ PPV stage — aggregate vẫn tính được

- **Góc:** Logic & Data Integrity
- **Vấn đề:** A.2 bảng funnel chỉ có Impression + Install + CR Imp→Install. Skip PPV với lý do "methodology overlap ASA click vs unique PPV". Đúng cho **per-source** PPV, nhưng aggregate 4-source PPV − ASA click có thể compute (per [asc-data-methodology.md §2.1](../../knowledge-base/data-notes/asc-data-methodology.md) *"Aggregate level: PPV_organic = ASC_PPV_total − ASA_click — acceptable"*).
- **Tại sao nghiêm trọng:** PPV stage cho biết CR Impression→PPV (CTR listing) và CR PPV→Install (persuasion listing). Gộp → CR Imp→Install ẩn bottleneck.
- **Gợi ý:** Thêm row PPV organic aggregate + CR Imp→PPV + CR PPV→Install vào bảng A.2. Chỉ skip nếu data có contradictions (VD CR > 100%).

#### [MINOR 1] H4 bác bỏ seasonal — claim "structural" trong ExecSum vẫn confident

- **Góc:** Logic & Data Integrity
- **Vấn đề:** Hypothesis list H4 đã ghi caveat "1-year baseline chưa robust", nhưng ExecSum + B.1 vẫn dùng "drop structural, không seasonal" confident. Inconsistency giữa Hypothesis layer và Narrative layer.
- **Gợi ý:** B.1 Adr thêm asterisk: *"*Structural claim dựa trên 1-year baseline T2/25→T3/25 daily −2,4% flat. Caveat robust hóa khi có 2024 data (xem H4)."*

#### [MINOR 2] Math check B.6 #1 Adr — "30-50% recovery 8-14/d" nhưng report ghi 6-9/d

- **Góc:** Logic & Data Integrity
- **Vấn đề:** Gap Search drop = 28/d (50 → 22). 30% recovery = 8,4/d, 50% = 14/d. Report ghi "+6 đến +9 installs/d". Conservative nhưng không document lý do discount.
- **Gợi ý:** Ghi rõ discount rationale: *"30-50% gap recovery × discount 0,7 (competitor counter-move + ranking re-index delay) = 6-9 installs/d."* Hoặc adjust range lên 8-14 nếu không có discount factor.

#### [MINOR 3] A.5 #1 iOS expectation "+20 installs/d" — math rough

- **Góc:** Logic & Data Integrity
- **Vấn đề:** "Phục hồi 50% gap Impression → +20 installs organic/d (≈ 35/d SS)". Compute: Impression gap = 6,140 − 4,783 = 1,357/d. 50% recovery = 678/d. × CR 3,44% = 23,3/d install. OK gần đúng "+20". Tuy nhiên "≈ 35/d SS" không rõ 35 từ đâu — StoreSearch drop hiện tại là 39/d từ 168,8 → 130,2. Recovery 50% = 19/d StoreSearch. Số 35 có lẽ typo hoặc nhầm.
- **Gợi ý:** Check lại compute hoặc bỏ "(≈ 35/d SS)" nếu không verify được.

### Blind Spots

#### [BLIND 1] JLPT cycle — T3 có thể là period-low structural, không phải "declining market"

- **Vấn đề:** Report ExecSum cuối ghi "Adr continuing decline T3". JP có JLPT exam cycle: T7 (summer) và T12 (winter) — T3 là giữa cycle, **low-demand period** cho mọi year. T3/2025 vs T3/2026 cùng phase, YoY comparison valid magnitude nhưng narrative "continuing decline" có thể sai nếu T4-6 spike (pre-exam) phục hồi.
- **Gợi ý:** Bracket ExecSum: *"Continuing decline nhận định tại phase T3 (low-demand JLPT cycle). Cần monitor T4-6 pre-exam cycle phục hồi hay tiếp tục drop để xác định structural vs cyclical."*

#### [BLIND 2] Metadata deploy risk — keyword stuffing penalty

- **Vấn đề:** Giải pháp metadata Adr đề xuất "Description 18%→60% semantic 5 keyword core (辞書/JLPT/kanji/漢字/日本語)". Nhồi 5 keyword generic vào description có thể trigger Google Play quality score / keyword stuffing penalty. Apple cũng similar.
- **Gợi ý:** B.6 #1 thêm risk note: *"Rollout incremental — deploy 2-3 keyword priority nhất trước, monitor ranking + quality score 2 tuần, rồi mới add tiếp. Tránh bulk 5 keyword một lần."*

### Pre-mortem: 3 kịch bản thất bại

1. **Metadata iOS + Adr deploy Q2/2026 nhưng organic không recover** (Xác suất: **Trung bình — đặc biệt nếu competitor đã chiếm top**)
   - Nguyên nhân: competitor Migii/Todaii/JLPT Test AI Sensei dominate ranking, metadata alone không đủ
   - Cảnh báo sớm: 4 tuần sau deploy, Sensor Tower snapshot tiếp theo — Mazii không có keyword generic nào vào top 10 → escalate UA Leader + UAC generic bid

2. **Adr Store CR redesign +1pp nhưng total install flat** (Xác suất: **Cao**)
   - Nguyên nhân: (a) visitors cũng giảm do ranking issue, +CR × −visitors = flat. (b) screenshot không phải root cause — icon/description mới thật.
   - Cảnh báo sớm: 4 tuần A/B test, track visitors + CR + install. Nếu visitors drop >10% cùng kỳ → vấn đề ranking, not CR. Nếu CR không improve >0,5pp → wrong element.

3. **App Store search demand cho generic keywords giảm structural (user JP shift hành vi)** (Xác suất: **Thấp-Trung bình**)
   - Nguyên nhân: user chuyển sang AI assistant (ChatGPT, Google Gemini) cho translation/dictionary task → search Store ít đi. Drop Impression JP iOS/Adr thực sự là market-level demand shrink.
   - Cảnh báo sớm: Monitor competitor DL growth — nếu Migii/Todaii cũng flat/giảm YoY thì demand shrink. Nếu competitor tăng thì Mazii-specific issue.

### Kill Question

> **Trước khi commit P0 (metadata deploy 2 tuần + 4-8 tuần wait re-index = 6-10 tuần): Leader MKT cần approve 1 trong 2 path:**
>
> **Path A (trust diagnosis hiện tại):** Deploy metadata iOS + Adr song song với export Sensor Tower Android. 6 tuần sau evaluate recovery.
>
> **Path B (verify-first):** Export Sensor Tower Android + audit listing elements (icon/desc/SS) 2 tuần trước → confirm competitor có chiếm top chưa + confirm element CR issue đúng chỗ → rồi mới deploy.
>
> Path B chậm hơn 2 tuần nhưng giảm risk 6-10 tuần lãng phí nếu diagnosis sai. **Path nào Leader MKT chọn?**

---

## The Evil — Kết luận & applied fixes

### 5 fix applied + 1 self-correction

| # | Original issue | Fix applied |
|---|---|---|
| MAJOR 1 | Causation jump Impression→ranking chưa loại trừ demand | A.2 bracket causation caveat + ghi data gap "App Store search volume JP" |
| MAJOR 2 | Action ordering inverted (metadata song song Sensor Tower) | A.5 + B.6 restructure — #1 Sensor Tower = **P0 prerequisite** cho metadata. Decision gate #1 → #2 trong Action-ready list |
| MAJOR 3 | B.6 #2 commit thẳng screenshot chưa disambiguate CR element | B.6 #3 đổi thành "audit elements above-fold vs competitor → A/B test element highest-hypothesis first qua Store Listing Experiments" |
| MAJOR 4 | CR recovery math không bracket counter-move | B.6 #3 Kỳ vọng ghi 3 scenario: identify đúng element (+4-7/d), retry (+2-4/d), competitor counter-move (+1-3/d), plan conservative **+4/d** |
| MAJOR 5 | AppReferrer breakpoint chưa compute | A.5 #3 ghi rõ cliff monthly Feb-Mar 2025 (66→27/d), query Product với actionable context |
| **MAJOR 6** | ~~Add aggregate PPV row~~ | **SELF-CORRECTION — Evil critique sai.** Compute aggregate PPV cho thấy CR Install/PPV = 242%/163%/188% (T3/26/T2/26/T3/25) vì ASA click ≠ unique PPV + install include re-download bypass PPV. Decision skip PPV của report gốc **đúng methodology**. Update A.2 note thêm evidence empirical CR > 100% |
| BLIND 1 | T3 có thể là JLPT cycle low, "continuing decline" cần caveat | A.5 #4 thêm "JLPT pre-exam cycle T4-6, T10-11" — In-App Events timing theo cycle |
| BLIND 2 | Keyword bulk 5 stuff → quality penalty | A.5 #2 + B.6 #2 rollout **incremental** — phase 1: 2-3 keyword, monitor 2 tuần, phase 2: add 3-5 |

### Còn lại (chưa fix)

| # | Issue | Reason defer |
|---|---|---|
| MINOR 1 | H4 seasonal 1-year baseline caveat chưa nhấn mạnh ExecSum | Minor — đã ghi trong Hypothesis list, không mislead |
| MINOR 2 | B.6 #1 math "30-50% = 6-9" thiếu discount rationale | Đã fix inline: bracket "30-50% × discount 0,7 = 6-10" |
| MINOR 3 | A.5 #1 "+20 installs (≈35/d SS)" số 35 nghi typo | Đã sửa → "+10-17 installs/d" bracket range rõ ràng |

### Decision gate cho Leader MKT

**Kill Question Path A vs B thay bằng Action-ready Decision gate #1 → #2:**

- **Sau #1 (Sensor Tower rank):** Leader MKT approve 1 trong 3 paths:
  - **Path A (reachable):** Mazii còn top 20 generic → proceed #2 metadata incremental
  - **Path B (dominated):** Mazii ngoài top 50 → pause #2, escalate UA Leader + UAC generic
  - **Path C (mixed):** Selective metadata chỉ cho keyword còn reachable

### Evil v2 conclusion

**Draft sau 5 fix applied + 1 self-correction: 9/10.** 

Diagnosis layer: solid (data hygiene + within-platform attribution + tree inspection vững).
Prescription layer: sequential với decision gate, ordering đúng, bracket counter-move, incremental rollout tránh penalty.
Scope discipline: clean — source/path framing, cross-team flag actionable.

**Ready trình Leader MKT.** Approve Decision gate #1 → #2 trước khi commit deploy.

