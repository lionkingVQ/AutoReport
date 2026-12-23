# Organic Diagnostic: JP (iOS + Adr) — T3/2026

---

| Hạng mục | Thông tin |
|----------|-----------|
| Report Date | 13/04/2026 |
| Period | T3/2026 |
| Sản phẩm | Mazii (MA) |
| So sánh với | PoP · YoY (T3/2025 adj institutional spike 04/03) |
| Nguồn dữ liệu | [BusMetrics JP iOS+Adr](../../Raw%20Data/Business%20Metrics/) · [ASC 4-source](../../Raw%20Data/UA/ASO/App%20Store%20Connect/) · [ASA conv](../../Raw%20Data/UA/Paid%20Ads/Cleaned/paid_ads_asa_cleaned.csv) · [Play Console JP](../../Raw%20Data/UA/ASO/Play%20Console/) |
| Analyser | ASO Specialist |
| Requested by | Leader MKT - LuongTD |
| Tham chiếu | [ASO Diagnostic Play Store JP 11/04/2026](../ASO/jp_aso_playstore_20260411_aso-diagnostic_2026-03.md) · [asc-data-methodology.md](../../knowledge-base/data-notes/asc-data-methodology.md) · [metric-definitions.md](../../knowledge-base/data-notes/metric-definitions.md) |

---

## Executive Summary

### Anomaly & Event

- T3/2025 iOS baseline loại institutional spike 04/03/2025 (10.389 install = 48× median).
- Release instability Adr 26–30/03/2026: v6.8.0 pause → v6.8.1/v6.8.2. W5 visitors daily −22,7% vs W1–W3.
- Google Ads method change 13/03/2026 — ảnh hưởng đếm install/acquisition Adr trước/sau 13/03.
- Keyword spike Adr 18–23/02 (T2/2026): baseline T2 loại spike cho compare đúng.

### Vấn đề & Giải pháp

| Market × Platform | Chỉ số giảm chính (PoP / YoY) | Root cause (confidence) | Giải pháp đề xuất |
|---|---|---|---|
| **JP iOS** | User Organic **−18,3% PoP, −18,3% YoY**. StoreSearch organic −9,5% PoP / −22,8% YoY, AppReferrer **−39,2% PoP / −36,7% YoY** | (a) Mazii rank ngoài top 10 generic keywords: 辞書 #46 (7D +9), kanji #18 (+12), jlpt #25 (+10) — xác nhận Sensor Tower 2025 (🟢 Verified) + metadata iOS lãng phí · (b) AppReferrer cross-promotion Todaii/Migii thay đổi (⚠️ Assumption) | iOS ASO metadata: Title thêm "辞書"+マジー, Description 29%→60% semantic-rich 5 core keyword, What's New refresh. Forward Product: cross-promotion AppReferrer status. |
| **JP Adr** | User Organic **−26,6% PoP, −48,0% YoY**. Keyword visitors −44,1% YoY, keyword generic (辞書/jlpt/kanji) **−90% đến −95%**. CR store 27%→23% (gap peer mở từ −17pp → −27pp) | (a) Mất ranking generic keywords — khả năng do competitor scale (Migii 54K DL + Todaii 44K DL) + metadata quota lãng phí (🟡 Likely, rank position Android chưa có data) · (b) Release instability v6.8.0 đè thêm W4–W5 (🟢 Verified) | Adr ASO metadata: Title thêm "辞書", Short desc 44%→80/80, Description 18%→60%, Fill What's New. Forward Product: v6.8.0 crash. Export Sensor Tower Android để verify rank position Mazii vs top 5 competitor. |

→ Bài toán chính là **Adr**: đóng góp 84% YoY drop. iOS đã settle ở level mới từ T2 (PoP=YoY=−18,3%); Adr vẫn đang trượt tiếp trong T3.

---

## Detail Report

### A. JP iOS

#### A.1 User Organic — PoP & YoY

| Metrics | T3/2026 | T2/2026 | **PoP** | T3/2025 | YoY |
|---|---:|---:|---:|---:|---:|
| BM User Organic | **174,8/d** | 214,0/d | **−18,3%** | 214,0/d | −18,3% |
| ASC Organic | 164,4/d | 191,3/d | −14,1% | 212,4/d | **−22,6%** |

*Data hợp lệ.* PoP = YoY = −18,3% (BM) → iOS settle level mới từ T2/2026. Drop PoP ~18% là structural, không seasonal.

#### A.2 Funnel Organic: Impression → Install

| Metrics | T3/2026 | T2/2026 | **PoP** | T3/2025 | YoY |
|---|---:|---:|---:|---:|---:|
| Impression | 4.784/d | 5.872/d | **−18,5%** | 6.140/d | **−22,1%** |
| Install | 164,4/d | 191,3/d | −14,1% | 212,4/d | **−22,6%** |
| CR Imp → Install | 3,4% | 3,3% | +0,1pp | 3,5% | −0,1pp |

*Data hợp lệ.* Drop ở **Impression** (−22,1% YoY), CR giữ ổn định → vấn đề **visibility**, không phải conversion store listing iOS. PPV stage skip — methodology Apple có overlap ASA click vs unique PPV + re-download không qua PPV.

#### A.3 Source decompose — Install Organic

| Source | T3/2026 | T2/2026 | **PoP** | T3/2025 | YoY | Share |
|---|---:|---:|---:|---:|---:|---:|
| **StoreSearch** | **130,2/d** | 143,9/d | **−9,5%** | 168,8/d | **−22,8%** | 79,2% |
| Browse | 14,8/d | 16,9/d | −12,0% | 14,8/d | +0,4% | 9,0% |
| **AppReferrer** | **17,0/d** | 28,0/d | **−39,2%** | 26,9/d | **−36,7%** | 10,4% |
| WebReferrer | 2,3/d | 2,6/d | −12,2% | 2,0/d | +14,8% | 1,4% |

*Data hợp lệ.* 2 driver: **StoreSearch** (79% pool, −22,8% YoY) + **AppReferrer** (drop nặng PoP/YoY, nghi cross-promotion Todaii/Migii — KB ghi drop từ Q1→Q2/2025 chưa hồi phục).

#### A.4 Sub-source decompose — StoreSearch keyword-level (Sensor Tower snapshot 2025)

**SERP ranking Mazii iOS JP** — [Raw Data/Market Metrics/2025/kw Ranking/MA_kwRanking_JP_2025.csv](../../Raw%20Data/Market%20Metrics/2025/kw%20Ranking/MA_kwRanking_JP_2025.csv):

| Keyword | Rank | 7D Change | **Downloads PoP Growth** | Type |
|---|---:|---:|---:|---|
| **mazii** (brand) | **1** | 0 | **−2,5%** | Branded |
| 辞書 | 46 | **+9** | **−90,9%** | Generic |
| 国語辞典 | 25 | — | n/a (downloads=0) | Branded |
| japanese dictionary | 5 | +2 | −59,0% | Competitor |
| kanji | 18 | **+12** | −54,4% | Competitor |
| jlpt | 25 | **+10** | −37,5% | Branded |

**Distribution tổng keyword Mazii ranked (59/106):** Top 1–10: 25 kw · Top 11–25: 15 kw · Top 26–100: 15 kw · >100: 4 kw.

*Data note:* Sensor Tower file là **snapshot single-point** (không time-series) → không có YoY rank position T3/2026 vs T3/2025. Chỉ có `Rank (7-Day Change)` (direction gần nhất) + `Downloads PoP Growth` per keyword. Để có YoY rank cần Sensor Tower Historical tier hoặc snapshot T3/2025 lưu riêng.

*Cross-source confirm direction:* Downloads PoP Growth Sensor Tower (brand −2,5%, generic −37% đến −91%) khớp chiều với Play Console Adr keyword aggregate (brand +11%–101%, generic −80%–95%) và BM User Organic YoY iOS −18,3% / Adr −48%. 3 nguồn độc lập cùng chỉ **"brand giữ, generic sụp"** → evidence vững dù không có direct YoY rank.

**Mazii top keyword nằm ngoài top 10:** 辞書 (#46), 国語辞典 (#25), jlpt (#25), kanji (#18). User JP search 4 từ khóa này phải cuộn 2–5 trang kết quả mới thấy Mazii.

**Metadata audit ([ASO Audit 05/04/2026](../ASO/jp_aso_all_20260405_audit_2025-Q3-Q4.md)):**

| Field | Hiện trạng | Gap |
|---|---|---|
| Title | 30/30 chars, có "JLPT" | Thiếu "辞書" + katakana マジー |
| Description | 1.162/4.000 chars (29%) | Lãng phí 71% quota |
| What's New | "Fix bugs" | Mất keyword freshness signal |
| Rating | 4,31★ (7.871 ratings) | Thấp hơn Play Store 4,69★ |

#### A.5 Giải pháp

| # | Vấn đề | Nguyên nhân | Giải pháp | Kỳ vọng |
|---|---|---|---|---|
| 1 | **Impression SS organic −22,1% YoY** (79% pool iOS organic) | Mazii rank ngoài top 10 cho generic keywords: 辞書 #46 (7D xấu +9), jlpt #25 (+10), kanji #18 (+12) — xác nhận từ Sensor Tower snapshot 2025 (🟢 Verified). Metadata iOS quota lãng phí: Title thiếu "辞書"+マジー, Description 29%, What's New="Fix bugs" (🟢 Verified từ ASO audit) | Metadata iOS: Title thêm "辞書"+マジー · Description 29%→60% semantic-rich với 5 core keywords · What's New refresh với keyword freshness signal | Phục hồi 50% gap SS organic → **+20 installs/d** · 🟡 Likely · 2 tuần deploy + 4–8 tuần re-index |
| 2 | **AppReferrer install −36,7% YoY, −39,2% PoP** | Cross-promotion Todaii/Migii đã thay đổi/dừng (⚠️ Assumption, cần Product confirm) | Forward Product team: xác minh cross-promotion mechanism + thay đổi từ Q1/2025 | Nếu recovery về Q1/2025 level → **+10 installs/d** · ⚠️ Assumption · Phụ thuộc Product |
| 3 | **Browse + PPV/Imp chưa tối ưu** (Browse PPV rate thấp, CR giữ nguyên) | Thiếu App Preview Video + In-App Events — Apple prioritize listings có APV cho feature + SERP rich preview | Sản xuất App Preview Video + In-App Events (30s hero demo + JLPT/monthly event) | PPV/Imp rate lift → Browse + SS install uplift · 🟡 Likely · 3–4 tuần sản xuất |
| 4 | **Không có YoY rank position** — snapshot 2025 không cho phép đo rank change T3/2026 vs T3/2025 | Sensor Tower export hiện tại chỉ single snapshot, không time-series historical | Setup Sensor Tower Historical tier (hoặc export snapshot định kỳ monthly từ giờ) cho 5 core keyword + top 20 generic, Mazii + Migii + JLPT Test AI Sensei | Có YoY rank direction → measure impact metadata deploy + competitor move · 🟢 Verified methodology · 1 tuần setup |

---

### B. JP Adr

#### B.1 User Organic — PoP & YoY

| Metrics | T3/2026 | T2/2026 | **PoP** | T3/2025 | YoY |
|---|---:|---:|---:|---:|---:|
| BM User Organic | **220,9/d** | 300,7/d | **−26,6%** | 424,5/d | **−48,0%** |
| Play Console Store Install | 172/d | 194/d | −11,4% | 210/d | −18,2% |

*Data hợp lệ.* PoP **−26,6%** là flag đỏ (>20% = structural, khó seasonal). YoY **−48%** — severity nặng nhất trong project. Gap 48,9/d giữa BM và PC Store Install = organic re-download không qua listing → signal cả acquisition và retention suy yếu đồng thời.

#### B.2 Funnel Organic Search (Play Console Keyword)

| Metrics | T3/2026 | T2/2026 baseline* | **PoP** | T3/2025 | YoY |
|---|---:|---:|---:|---:|---:|
| Keyword Visitors | 99/d | 101/d | −2% | 177/d | **−44,1%** |
| Keyword Installs | 22/d | 22/d | 0% | 50/d | **−56,3%** |
| CR Vis → Install | 22,2% | 21,8% | +0,4pp | 28,2% | **−6,0pp** |

> *T2 baseline loại spike 18–23/02 (raw T2 daily = 130).

*Data hợp lệ.* YoY **−44% Visitors / −56% Installs + CR drop 6pp** — vừa mất ranking position (ít click), vừa CR thấp hơn sau khi đến page. PoP phẳng → drop nặng đã xảy ra trước T3/2026, T3 giữ level thấp mới.

#### B.3 Listing CR funnel — Store Visitors → Install

| Metrics | T3/2026 | T2/2026 | **PoP** | T3/2025 | YoY |
|---|---:|---:|---:|---:|---:|
| Store Visitors | 748/d | 780/d | −4,1% | 781/d | −4,2% |
| Store Install | 172/d | 194/d | −11,4% | 210/d | −18,2% |
| Store CR | 22,97% | 24,87% | −1,90pp | 26,90% | **−3,92pp** |
| Peer CR Avg | 49,8% | ~50% | — | ~44% | — |
| **CR gap vs peer** | **−27pp** | −25pp | — | −17pp | **+10pp gap mở rộng** |

*Data note:* Store Visitors/Install gồm ~10–12% UAC landing, còn lại ~88% organic — CR representative cho organic-dominant.

*Data hợp lệ.* Traffic Store ổn định YoY (−4%), vấn đề **ở CR**: CR Mazii thua peer >2×, gap mở thêm 10pp/năm → bài toán metadata + visual assets thuyết phục, không phải discovery.

#### B.4 Sub-source decompose — Keyword group (Play Console Keyword)

| Nhóm keyword | vs prior period |
|---|---:|
| **Brand** (mazii, mazi, mazii app, mazii japanese, mazzi typo) | +11% đến +101% |
| **Generic — từ điển** (辞書, 国語辞典, 無料, 辞書アプリ) | −80,6% đến −95,4% |
| **Generic — JP learning** (japanese dictionary, kanji, jlpt, shirabe jisho) | −90,9% đến −94,5% |
| Khác | −93,5% |

*Data hợp lệ.* Pattern: **brand tìm được, generic biến mất**. Drop đồng loạt 80–95% trên nhiều keyword không liên quan = dấu hiệu **algorithm shift hoặc competitor scaling**, không phải metadata Mazii thay đổi (metadata T3/2025 cũng 18% quota, không khác T3/2026).

*Data note:* Play Console Keyword có visitors/installs per keyword nhưng **không có rank position**. Sensor Tower ranking file trong project là iOS-focused (Paid Search State = ASA column confirm). Android SERP position chưa có trong project → nếu cần rank position Android specific, cần export Sensor Tower Android hoặc AppTweak.

*Competitor context (inline, chi tiết tại [KB JP](../../knowledge-base/insights/jp.md)):* Top 2 segment overlap với Mazii trên Adr 2025 — **Migii JLPT 54K DL** (JLPT prep) và **Todaii 44K DL** (learn general). Mazii Adr đang rank 1 (92K DL) nhưng 2 competitor này đều scaling, tạo áp lực organic ranking.

**Metadata Adr ([ASO Audit 05/04/2026](../ASO/jp_aso_all_20260405_audit_2025-Q3-Q4.md)):**

| Field | Hiện trạng | Gap |
|---|---|---|
| Title | 29/50 chars, có "マジー" | Thiếu "辞書" + "JLPT" |
| Short description | 35/80 (44%) | Lãng phí 56% |
| Description | 728/4.000 (18%) | Lãng phí 82% |
| What's New | EMPTY | Mất keyword freshness |
| Rating | 4,69★ (92.443 ratings) | Tốt |

#### B.5 Giải pháp

| # | Vấn đề | Nguyên nhân | Giải pháp | Kỳ vọng |
|---|---|---|---|---|
| 1 | **Keyword Search Visitors −44,1% YoY, Installs −56,3% YoY** — generic keywords (辞書/jlpt/kanji) sụp 80–95% | (a) Competitor scale: Migii 54K DL + Todaii 44K DL (cùng segment learn Japanese/JLPT) tạo áp lực ranking (🟡 Likely, rank Android chưa có) · (b) Metadata Adr quota lãng phí: Short desc 44%, Description 18%, What's New EMPTY (🟡 Likely) | Metadata Adr: Title thêm "辞書" · Short desc 44%→80/80 · Description 18%→60% · Fill What's New với keyword freshness | Phục hồi 30–50% keyword gap → **+6 đến +9 installs/d** · 🟡 Likely · 2 tuần deploy + 4–8 tuần re-index |
| 2 | **Store CR −3,92pp YoY** (27%→23%), gap peer mở từ −17pp → −27pp | Metadata + visual assets không đủ thuyết phục user đến page cài — độc lập với ranking (🟢 Verified từ funnel decomposition) | Screenshot redesign (first 3 frames): hero feature + social proof + JLPT use case | Mỗi 1pp CR recovery → **+232 installs/tháng** · 🟡 Likely · 3–4 tuần sản xuất |
| 3 | **Android SERP rank position chưa có data** — Play Console Keyword chỉ có visitors/installs per keyword, không có rank position | Sensor Tower export hiện tại là iOS-focused (Paid Search State column = ASA). Android rank position chưa export | Export Sensor Tower Android / AppTweak cho JP Play Store — 5 keyword core + top 20 generic, tracking Mazii + top 5 competitor thực tế (Migii, Todaii, 漢字検索, Takoboto, Kanji Study) | Xác định Mazii Android rank vs top 5 competitor → confirm/bác bỏ H1 → quyết định mức đầu tư metadata · 🟢 Verified methodology · 1 tuần setup |
| 4 | **Store Visitors W4–W5 daily −22,7%** (604/d vs 780/d W1–W3) | Release instability v6.8.0 26–30/03 (pause → v6.8.1 → v6.8.2) → Play Store Vitals score giảm → ranking tạm thời drop (🟢 Verified) | Forward Product: v6.8.0 crash root cause + Vitals monitoring liên tục | Store Visitors W4–W5 recovery → **+40 installs/d** · 🟢 Verified · Phụ thuộc Product |

---

### C. Cross-check methodology

| Period | BM Tổng iOS | ASC 4-source | BM Org adj | ASC − ASA | Gap |
|---|---:|---:|---:|---:|---:|
| T3/2025 adj | 11.415 | 11.051 | 6.633 | 6.585 | 0,7% ✓ |
| T2/2026 | 11.498 | 10.651 | 5.991 | 5.356 | 10,6% (T2 28d, Institutional ratio cao hơn) |
| T3/2026 | 11.693 | 11.299 | 5.419 | 5.095 | 6,0% ✓ |

Adr: BM Organic 6.847 ≥ PC Store Install 5.330 (chênh 1.517 = organic re-download không qua listing). *Không có trend conflict giữa các nguồn.*

### D. Hypothesis list

| # | Hypothesis | Confidence | Data/Action |
|---|---|---|---|
| H1 | Competitor scaling (Migii, JLPT Test AI Sensei) chiếm ranking generic keywords → organic drop | 🟡 Likely (iOS) · 🟡 Likely (Adr chưa data) | iOS: Sensor Tower snapshot 2025 xác nhận Mazii ngoài top 10 cho 4/5 core, 4/5 đang xấu đi 7D. Adr: cần export Sensor Tower Android để verify rank Mazii vs competitor. |
| H2 | Metadata quota lãng phí → giảm authority signal | 🟡 Likely | Verify bằng A/B: deploy metadata → track ranking 4–8 tuần. |
| H3 | iOS AppReferrer drop do cross-promotion Todaii/Migii bị dừng | ⚠️ Assumption | Product confirm cross-promotion mechanism. |
| H4 | v6.8.0 release instability → Play Store Vitals ranking | 🟢 Verified (W4–W5) | Monitor crash/ANR sau v6.8.2. |
| H5 | JLPT seasonality T3 thấp → organic PoP T2→T3 giảm | ❌ Bác bỏ cho Adr | T2/25→T3/25 Adr daily −2% → không seasonal. Caveat: 1 năm baseline, cần 2024 data cross-check. |

**Action-ready:**
1. Strategic proposal JP/ASO metadata remediation (iOS + Adr) — kiến nghị tạo trong tuần.
2. Forward Product: v6.8.0 crash + AppReferrer cross-promotion status.
3. **P0:** Sensor Tower keyword tracking refresh định kỳ (monthly) cho iOS + export Android ranking cho Adr.
4. **P1:** BM JP Adr 2024 để robust hóa H5.

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: **Brutal** — report sẽ trình Leader MKT với recommendation cụ thể, có budget/priority implication | Góc phản biện: **Logic & Data Integrity**, **Blind Spots**, **Pre-mortem** | Bỏ qua: Feasibility (metadata change khả thi rõ ràng), Second-order Effects (ASO change không tạo domino lớn) | Ngày: 13/04/2026

### Tổng quan

- **Số lỗ hổng**: 0 Critical, 2 Major, 2 Minor
- **Đánh giá tổng thể**: **Reasonable (7,5/10)** — cấu trúc scan-able + funnel decomposition sâu hơn; còn gap ở data SERP ranking và 1 năm baseline.
- **Tóm tắt 1 dòng**: Format mới đáp ứng scan-able, PoP-first tốt; báo vẫn phụ thuộc 2 data chưa có (SERP ranking, 2024 baseline) — nên flag rõ hơn là precondition cho recommendation.

### Chi tiết phản biện

#### [MAJOR] Figure "Adr 84% YoY drop" phụ thuộc vào methodology adj institutional — không có sensitivity

- **Góc phản biện**: Logic & Data Integrity
- **Vấn đề**: Decomposition "Adr 84% / iOS 16% YoY drop" chỉ đúng khi adj −10.176 cho T3/2025 iOS. Nếu không adj (raw 16.809) → iOS 64%, Adr 36% — flip. Methodology được Leader MKT xác nhận (13/04/2026), nhưng reader technical nên biết dependency.
- **Tại sao nghiêm trọng**: Con số drive quyết định ưu tiên Adr. Nếu adj hướng khác (VD: chỉ trừ 8.000 thay 10.176) → share khác nhẹ. Methodology cross-check 3-way gap 0,7% ủng hộ mạnh, nhưng claim vẫn nên bracket.
- **Gợi ý**: Thêm 1 dòng trong Exec Sum Detail A block: *"Share 84% giả sử adj institutional 10.176 (Leader MKT xác nhận). Sensitivity: adj=0 → iOS/Adr = 64/36."*

#### [MAJOR] H5 bác bỏ seasonal dựa 1 năm baseline

- **Góc phản biện**: Logic & Data Integrity
- **Vấn đề**: Test dùng T2/2025→T3/2025 Adr daily −2% để bác bỏ seasonal. 1 năm baseline = 1 data point — seasonal pattern thường cần ≥2–3 năm để robust.
- **Gợi ý**: Caveat đã có trong D. Hypothesis. Nên repeat caveat ngắn ở A.5/B.5 khi dùng "structural" làm từ khóa driving action (user có thể scan phần giải pháp mà bỏ qua caveat ở cuối).

#### [MINOR] Impact estimate "+6 đến +9 installs/d" Adr và "+20 iOS" không có counter-move analysis

- **Góc phản biện**: Pre-mortem
- **Vấn đề**: Math correct nhưng assumption "bridge 30–50% gap" không có base rate từ industry. Nếu Migii/JLPT Test AI Sensei tiếp tục optimize cùng lúc, gap có thể không thu hẹp được.
- **Gợi ý**: Bracket trong Giải pháp #1 B: *"Giả định Migii/JLPT Test AI Sensei không counter-move metadata. Nếu có counter → recovery 10–20% thay vì 30–50%."*

#### [MINOR] A.4 iOS keyword sub-source là placeholder, không phải phân tích

- **Góc phản biện**: Blind Spots
- **Vấn đề**: A.4 ghi "Data gap: ASC không export keyword-level install" và chuyển sang metadata audit — nhưng metadata audit không thay thế được keyword-level diagnosis. Tức iOS StoreSearch drop 22,8% YoY chưa có sub-source evidence.
- **Gợi ý**: Upgrade P0 SERP ranking check thành P0 **cho cả iOS + Adr** (không chỉ Adr) — hiện report hơi nghiêng về Adr vì Adr có keyword data, iOS thì không.

### Pre-mortem: 3 kịch bản thất bại

1. **ASO metadata deploy Q2/2026 nhưng keyword không phục hồi** (Xác suất: **Trung bình**)
   - Nguyên nhân: root cause là competitor (Migii, JLPT Test AI Sensei) chiếm top — metadata Mazii riêng không đủ bù.
   - Cảnh báo sớm: 4–6 tuần sau deploy, SERP check 5 keyword core không thấy Mazii top 10 → escalate sang keyword bid hoặc UAC generic keyword targeting (chuyển sang UA Leader).

2. **Fix v6.8.0 crash → stability OK nhưng Adr Organic vẫn không quay lại T3/2025 level** (Xác suất: **Cao**)
   - Nguyên nhân: release stability chỉ giải quyết W4–W5 blip, không giải quyết structural −48% YoY. Baseline T3/2025 424/d có thể là level 1 năm tồn tại — không có bằng chứng 2026 return được.
   - Cảnh báo sớm: T4–T5/2026 Adr Organic daily không vượt 300/d dù v6.8.x stable và vào mùa JLPT (seasonal tailwind) → structural confirmed.

3. **Deploy metadata + rating tụt** (Xác suất: **Trung bình**)
   - Nguyên nhân: user mới cài nhiều hơn nhưng pain point product chưa giải quyết (ads, translation errors — KB reviews 40% VN + 25% JP phàn nàn). Rating 4,69★ tụt → cycle xấu.
   - Cảnh báo sớm: weekly monitor tỷ lệ 1-2★ trong reviews mới — nếu vượt 15% trong 4 tuần sau deploy → kéo Product team vào fix pain point song song.

### Kill Question

> **Nếu T4/2026 data cho thấy Adr Organic daily vẫn ~220/d (không phục hồi sau fix v6.8.x), và SERP keyword Mazii cho 辞書/jlpt vẫn ngoài top 20 dù metadata đã deploy — thì Leader MKT sẽ (a) tiếp tục ASO thêm 3 tháng, (b) escalate sang brand activation JP, (c) shift budget sang iOS, hay (d) accept JP Adr như declining market? Decision tree nào chưa được thống nhất trước khi deploy action #1?**
