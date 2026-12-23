# JP — Chẩn đoán CR & Thiết kế Sale NU (cả Android + iOS, 2025-01 → 2026-07)

**Ngày báo cáo:** 2026-08-17
**Sản phẩm:** Mazii (MA)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** leader-mkt (Claude) · kiểm chứng số độc lập bởi Codex · phản biện đa lăng kính The Evil (9 agent) + The Evil trên report
**Period so sánh:** YoY Jan–Jul 2026 vs Jan–Jul 2025 (7 tháng comparable) · theo tháng full 2025-01 → 2026-07 · run-rate May–Jul 2026
**Nguồn dữ liệu:** `Raw Data/Business Metrics/2026/MA_busMetrics_JP_{Adr,iOS}_2025-01_2026-08-08.csv` (2 file Leader vừa cấp, đã parse + land) · `Sales Package Structure/MA_salesPkgMix_*` · `Price History/MA_iosPriceHistory_*` · KB: positioning-jp, insights/jp, packages-pricing, revenue-scope, intro-offer strategy T5, ID CR diagnosis
**Scope:** Re = **Transfer only** (IAP + Purchase Mobile), loại Admob & Web · iOS 2025-03-04 đã cap artifact (10.389 organic ảo) · giá trị số đã Codex tính lại độc lập, khớp <1%

---

## 0. Chốt (đọc 30 giây)

- **Doanh thu JP Transfer giảm thật −18,6% YoY (blended, Jan–Jul), nhưng thủ phạm chính KHÔNG phải CR — mà là USER (−21,0%), tập trung ở Android (User −33%, Organic −41%).** CR blended gần như phẳng (−2,1%).
- **CR blended "phẳng" che 2 câu chuyện ngược nhau:** Android CR +6% (nhưng phần lớn là **ảo** do mất user organic rác) · **iOS CR −20% (giảm thật, dai dẳng cả năm)**.
- **Giả thuyết của anh ĐÚNG MỘT PHẦN:** cú tăng giá 21/01/2026 CÓ bóp CR đầu 2026 (Feb–Mar Android −25%, iOS −42%), và newcomer đúng là Android-heavy. Nhưng đó là cú sốc đầu năm; vấn đề CR **hiện tại nằm ở iOS**, và gốc iOS là **mix paid + lỗi sản phẩm v6.8.0 + user chuyển ChatGPT**, không phải chỉ giá.
- **Sale NU 70% của anh: hướng ĐÚNG (discount sâu trên hero Lifetime là cấu trúc tối ưu cho guardrail ARPPU), nhưng phải sửa cách làm** — gate ẩn theo hành vi (không theo nền tảng/quốc tịch), A/B độ sâu **−60% (an toàn) vs −70%**, cỡ vừa (~180 đơn/tháng, KHÔNG phải trần +336), đo bằng A/B đồng thời. **+31% CR chỉ là TRẦN hấp thụ ARPPU, KHÔNG phải dự báo.**
- **⚠️ Đọc đúng tỷ lệ tiền (quan trọng nhất):** trần offer ~**+180 đơn/tháng ≈ 78tr VND** trên nền ~500tr/tháng (~15%). Lỗ doanh thu thật ≈ **User −21% ~ −110tr/tháng** → nằm ở **traffic Android + product iOS**, KHÔNG ở offer. Đừng dồn nguồn lực mài offer mà bỏ 2 nhánh lớn hơn.
- **Cần quyết:** (1) **Ưu tiên #1 = phục hồi traffic Android + fix product iOS** (route UA/ASO + Product/QA, chạy TRƯỚC); (2) Duyệt lộ trình offer 4 lớp (Layer 1 zero-risk song song). Offer một mình KHÔNG cứu được doanh thu.
- **Rủi ro lớn nhất:** (a) elasticity giá KHÔNG ước lượng được (Codex) → **bắt buộc A/B đồng thời**, cấm before/after (iOS CR vốn đang tự hồi → ghi công nhầm cho offer); (b) **tỷ lệ cannibalization** — input quyết định an toàn guardrail — CHÍNH là elasticity chưa đo, chỉ đổi tên → kịch bản §3.5 là sensitivity, không phải dự báo; (c) offer convert user đang xem ads → **mất Admob** của họ (~44% Re JP) → net phải trừ, route Finance.

---

## 1. Executive Summary — Vấn đề / Gốc / Giải pháp

### JP Android

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Transfer −22,5% YoY do **User −32,7%** (Organic −40,6%, Ads −19,6%) | **TRAFFIC collapse** — ASO organic sụt (score Adr 52/100), ASA CPI +87%, AppReferrer −63%. KHÔNG phải CR (CR ratio +6% nhưng phần lớn ảo do mẫu số user rác co lại) | **Route UA/ASO** (không phải offer). Phục hồi organic + hiệu suất paid | User Organic ↑, User Tổng ↑ |
| P2 | CR ratio +6% nhưng đầu năm bị bóp (Feb/Mar −25%) | Cú tăng giá 21/01/2026 (+50% bậc sale) — đã dịu, ARPPU về ~435k | Không hạ giá công khai. Offer NU gated (Layer 2) chỉ chạm phần incremental | CR incremental ↑ (đo qua A/B) |

### JP iOS

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | **CR −19,7% YoY, giảm dai dẳng cả năm** (Apr–Jul vẫn âm: −18/−24/−22/−3) | (a) **Mix shift** Ads +25%/Org −22% → nhiều user paid CR thấp hơn; (b) **product regression v6.8.0** (dịch câu hỏng, crash) + **user chuyển ChatGPT** | (a) Route **UA** (chất lượng nguồn paid); (b) Route **Product/QA**; (c) Offer NU gated = lever CR bổ trợ | CR iOS ↑, rev/eligible-install ↑ |
| P2 | Renew đang bào mòn (tệp trả tiền cũ) | Retention/substitution | Exam-cycle Annual (Layer 3) xây tệp tái tục | Renewal rate ↑ |

### Hành động hợp nhất (xếp theo tác động doanh thu)

| # | Priority | Scope | Action | Metric + Target | Owner/Dept |
|---|:---:|---|---|---|---|
| 1 | P1 | Android | Phục hồi organic + paid efficiency (ASO overhaul đã làm T7 → đo; ASA bid) | User Organic ↑, User Tổng ↑ | **UA Leader** |
| 2 | P1 | iOS | Fix regression v6.8.0 (dịch câu/crash) + xem lại ép AI/ads cho user đã trả | iOS CR ↑, review sentiment ↑ | **Product/QA** |
| 3 | P1 | iOS | Nâng chất lượng nguồn paid (mix Ads +25% CR thấp) | CR iOS theo source ↑ | **UA Leader** |
| 4 | P2 | Cả 2 nền | **Layer 1 (zero-ARPPU):** source-aware paywall sequencing + contextual feature-lock trigger | CR ↑ không chạm ARPPU | Performance/Product |
| 5 | P2 | Cả 2 nền | **Layer 2 (offer):** gated deep Lifetime ẩn, A/B −60% vs −70%, đo qua A/B đồng thời | CR incremental ↑, ARPPU ≥430k | Monetization/Product |
| 6 | P3 | Cả 2 nền | **Layer 3:** Exam-cycle Annual (Oct–Nov JLPT), cap volume, tách khỏi Config5 | Renewal rate ↑ | Monetization |

> **Nguyên tắc phân vai:** Action #1–3 (traffic + product) là **đòn bẩy doanh thu lớn hơn** mọi offer. Offer (#4–6) chỉ là lever CR bổ trợ, mạnh nhất trên iOS conversion. Offer một mình KHÔNG đảo được User −21% hay Android −33%.

---

## 2. Bảng số tổng (Headline Metrics) — verified

### 2.1 YoY Jan–Jul (7 tháng comparable, Transfer only)

| Scope | Transfer | User | Orders | **CR** | ARPPU |
|---|--:|--:|--:|--:|--:|
| **Android** | −22,5% | **−32,7%** (Org −40,6% · Ads −19,6%) | −28,6% | **+6,1%** ⚠️ | +8,6% |
| **iOS** | −17,4% | −1,3% (Ads **+25,0%** · Org −21,7%) | −20,7% | **−19,7%** 🔴 | +4,2% |
| **BLENDED** | **−18,6%** | **−21,0%** 🔴 | −22,7% | **−2,1%** (≈phẳng) | **+5,3%** |

⚠️ Android CR +6% **không đọc là "conversion khỏe"** — xem §3.1 (phần lớn là artifact mẫu số + mùa vụ).

### 2.2 Phân rã CR blended phẳng (Codex tính độc lập)

| Thành phần | Giá trị | Ý nghĩa |
|---|--:|---|
| Within-platform effect | **−0,53 pp** | CR THỰC giảm (iOS kéo, vì iOS chiếm phần lớn đơn) |
| Mix effect | **+0,45 pp** | User dịch sang iOS (CR cao hơn) → kéo blended lên |
| Net | −0,09 pp (= −2,1%) | Phẳng là do 2 lực triệt tiêu, KHÔNG phải "CR ổn" |

> User share iOS: 37,3% → 46,6%. CR "phẳng" = iOS-CR-giảm bị che bởi việc nhiều user iOS hơn (nền CR cao).

### 2.3 ARPPU guardrail — baseline run-rate May–Jul 2026 (đã gồm Config5)

| Metric | Blended | Android | iOS |
|---|--:|--:|--:|
| Đơn/tháng | 1.127 | 284 | 843 |
| **ARPPU** | **444k** | 435k | 448k |
| CR | 4,95% | 2,45% | 7,53% |

> ARPPU blended hiện ~444k, **đã nằm trong band 430–450k**. Sàn 430k → chỉ còn ~15,8tr VND/tháng "ngân sách pha loãng" = **trần ~336 đơn Lifetime −70% incremental** (đây là TRẦN hấp thụ, KHÔNG phải dự báo CR).

---

## 3. Detail — chẩn đoán đã qua phản biện

### 3.1 Vì sao Android CR +6% KHÔNG phải tin tốt (đã sửa sau The Evil)

Bản nháp đầu của em kết luận "Android CR khỏe, giả thuyết giá của anh sai". **The Evil bác (đúng), đã sửa:**

- **Theo tháng, Android CR YoY:** Jan +9, **Feb −25, Mar −25** (ngay sau tăng giá 21/01), Apr +12, May +30, Jun +41, Jul +47. → Cú sốc giá đầu năm CÓ THẬT (đúng như anh nói); +6% cả kỳ là do nửa cuối kéo lên.
- **+47% tháng 7 phần lớn là ARTIFACT:** Android mất −40,6% organic (user rác/low-intent). Mất mẫu số low-intent → CR ratio tự tăng cơ học (Orders −28,6% / User −32,7% = +6%). Đây là **triệu chứng của khủng hoảng traffic**, không phải conversion khỏe lên.
- **Trùng mùa JLPT** (prep Apr–Jun, thi Jul) → CR cao theo mùa, có thể relapse Jul–Aug.
- **Kết luận đúng:** Android = bài toán **TRAFFIC** (route UA/ASO). Giả thuyết giá của anh đúng cho cú sốc đầu năm; nhưng "giá bóp CR" KHÔNG mở rộng thành câu chuyện Android cả năm.

### 3.2 iOS — CR giảm thật, dai dẳng, gốc KHÔNG chỉ là giá

- iOS CR YoY âm **mọi tháng** Apr–Jul (−18/−24/−22/−3) → **không tự hồi** như Android.
- **Gốc 3 lớp:** (a) mix shift Ads +25%/Org −22% → nhiều user paid, CR thấp hơn organic (một phần là **acquisition-mix**, lever UA — không phải thuần product); (b) **regression v6.8.0** — ⚠️ mức Hypothesis, bằng chứng định tính (review JP iOS + KB insights/jp), **CHƯA verify bằng crash/ANR + phân bố version**; cần verify riêng trước khi hành động; (c) **substitution ChatGPT/Gemini** (user nói thẳng trong review).
- **Giá không phải gốc DUY NHẤT của iOS (đã sửa sau The Evil — bỏ lập luận elasticity mâu thuẫn):** cú sốc giá newcomer thực tế là bậc **Annual +50%** (¥800→1900, 21/01), KHÔNG phải Lifetime (+3,5%). ⇒ **phương án đơn giản đáng cân nhắc song song: hạ/đảo lại bậc Annual +50%** — rẻ hơn, ít rủi ro hơn offer ẩn. NHƯNG iOS CR −20% đa nguyên nhân (mix + product + substitution) nên **giá một mình không hồi CR** — không dùng implied-elasticity để bác/khẳng định (report tự nhận elasticity không đo được); phải A/B để tách.

### 3.3 "Tăng giá khủng khiếp" — thực tế đo được

- Mốc thật: **21/01/2026** bậc sale Premium 1 năm +50% (¥800→1900 ở bậc −50%) + kích hoạt pack JP-audience (Dec 2025–Jan 2026). Verified từ App Store price history.
- Nhưng ở ARPPU thực thu cả năm chỉ **+5,3% blended** — modest, không "khủng khiếp". ARPPU đỉnh Jan–Feb 2026 (480k) → đã dịu về ~444k.
- **Quan hệ ARPPU↔CR nghịch CÓ THẬT** (đỉnh ARPPU = đáy CR đầu 2026) — ủng hộ độ nhạy giá. Nhưng **elasticity KHÔNG ước lượng được** từ data hiện có (Codex: thiếu price-tier/exposure/holdout, cửa sổ pack trùng mốc tăng giá, 2 control cho dấu trái ngược) → **phải A/B, cấm mô hình hoá thành dự báo.**

### 3.4 Cơ cấu gói & guardrail model (Codex build script mô phỏng, chạy thật 48 kịch bản)

- Lifetime = **60–70% đơn** (hero). Realized ~528k (Android) / 548k (iOS). Ladder JP: −60%=500k, **−70%=383k**.
- **Nghịch lý hữu ích (đã sửa nhãn):** để CR↑ mà giữ ARPPU, discount SÂU trên hero Lifetime (383k gần sàn → thêm được nhiều) tốt hơn gói ngắn rẻ (3M 220k phá sàn sau +77 đơn). NHƯNG:
  - **−60% (500k) nằm TRÊN sàn 430k → headroom vô hạn, cannibalization ~0**; **−70% (383k) headroom HỮU HẠN (~336)** + rủi ro cannibalization cao. → A/B cả hai, KHÔNG cố định 70%.
  - Trần **+336** (Codex tính lại; +346 trong nháp là ~3% lạc quan) = **TRẦN hấp thụ ARPPU nếu 100% incremental**, KHÔNG phải dự báo CR.
- **Cannibalization là failure mode**, không phải volume: nếu cannibalize 1:1, trần sập còn ~82 đơn. Người vốn mua full-price 528k lọt xuống 383k = pha loãng ARPPU, 0 CR gain.

### 3.5 Kịch bản kinh tế (Codex sim, baseline 1127 đơn/ARPPU 444k)

| Kịch bản | Incremental | Cannibalized | ARPPU mới | CR mới | Guardrail |
|---|--:|--:|--:|--:|:---:|
| Conservative (gate chặt, cannib ~17%) | +100 | 20 | 436,7k | 5,39% (+8,9%) | ✅ giữ |
| **Base (khuyến nghị, cannib ~18%)** | **+180** | 40 | **431,2k** | **5,74% (+16%)** | ✅ (mỏng) |
| Aggressive (gate lỏng, cannib ~23%) | +300 | 90 | 422,0k | 6,27% (+26,6%) | 🔴 **THỦNG** |

> Chạy ở **Base sizing, cap 300 đơn/tháng**. Aggressive thủng sàn thuần do 90 đơn cannibalized (12% hero base) — **CR thắng mà thủng guardrail KHÔNG phải thắng**.

---

## 4. Giải pháp — lộ trình 4 lớp (sắp theo rủi ro tăng dần)

> **Triết lý:** offer là lever CR bổ trợ (mạnh nhất trên iOS conversion). Đòn bẩy doanh thu LỚN hơn là traffic (Android) + product (iOS) — chạy SONG SONG.

### Layer 0 — Fix gốc (route, song song, tác động lớn nhất)
- **Android traffic/organic −41% → UA/ASO** (owner UA Leader) — lever doanh thu #1.
- **iOS regression v6.8.0 + AI substitution → Product/QA.** iOS CR không hồi bằng giá.
- **iOS acquisition-mix (Ads +25% CR thấp) → UA** (chất lượng nguồn).

### Layer 1 — Lever CR ZERO-ARPPU (chạy TRƯỚC, không rủi ro guardrail, reversible)
- **Source-aware paywall sequencing:** cold paid install → hoãn paywall tới sau aha; organic → giữ sớm. Đánh trực diện phần CR iOS tụt do mix Ads (+25% nguồn paid CR thấp). **Không đổi giá.**
- **Contextual feature-lock trigger:** bật paywall tại điểm chạm intent (Dict lookup-streak / JLPT quiz — **KHÔNG dùng OCR**: OCR chỉ 0,5% views, hero hypothesis đã bị bác). **Không đổi giá.**
- Hai lever này còn dựng sẵn hạ tầng aha-event mà Layer 2 cần.

### Layer 2 — Offer NU (ý tưởng của anh, đã sửa & kỷ luật)
**Cơ chế:** deep Lifetime giao dạng **promo cá nhân ẩn, có hạn** (paywall app-controlled chọn SKU bậc-giá tạo sẵn; logic + catalog SKU **byte-identical 2 store**; parity trên **điểm giá ¥**, không phải VND). Giá Lifetime công khai giữ nguyên làm neo.

| Tham số | Khuyến nghị |
|---|---|
| Độ sâu | **A/B −60% (500k, base an toàn) vs −70% (383k, deep)** — KHÔNG cố định 70% |
| Gate | Triple: (1) NU/chưa từng mua; (2) first-weeks window; (3) sau aha (Dict streak/JLPT quiz — **KHÔNG theo quốc tịch, KHÔNG theo nền tảng**) |
| Urgency | Đếm ngược cá nhân 48–72h, **không public** |
| Nhắm iOS | Tự động (gate hành vi → incidence lệch iOS) → **giữ giá identical, giải bài toán "iOS cần nhất" mà không chia giá theo OS** |
| Sizing | **Base ~180 đơn/tháng, cap 300** (KHÔNG dùng trần +336) |

**Kill-switch (bắt buộc arm):**
- ARPPU blended tuần < 435k → pause; < 430k → hard kill ngay.
- Cannibalization > 20% redemptions HOẶC > 60 đơn/tháng → siết gate.
- Redemption Android > 35% → siết (Android là pha loãng thuần, CR đã hồi).
- Full-price Lifetime giảm >10% MoM → deal-training tripwire → kill.
- Sau 4 tuần CR lift < +5% mà ARPPU pha loãng → kill (route Product).

### Layer 3 — LTV counterweight (thứ cấp, mùa vụ)
- **Exam-cycle Annual** (Annual −50% ~325k PayUpfront) tại JLPT prep **Oct–Nov**, **cap volume**, **mutually exclusive với Config5 Annual −30%** (reconcile, KHÔNG stack), đo bằng **renewal rate**. Xây tệp tái tục cho iOS renew erosion.

---

## 5. Đo lường — firewall bắt buộc (nếu bỏ qua, kết luận vô nghĩa)

- **Concurrent randomized holdout**, KHÔNG before/after (iOS CR vốn đang hồi Mar −42→Jul −3 → before/after ghi công nhầm cho offer).
- Treatment = **Config5 + offer mới** · Control = **Config5 alone** (baseline đã gồm Config5).
- Randomize new user tại first-open bằng hash id ổn định, **logic hash identical 2 nền tảng**, gán TRƯỚC khi reveal gate.
- Pre-register split: **PLATFORM × SOURCE** (không pool — chống Simpson). Kỳ vọng lift dồn iOS + paid-cold; Android arm ~0 lift (nếu Android tăng = cảnh báo cannibalization).
- **Primary metric = rev-per-eligible-install (CR × ARPPU) + blended ARPPU ≥ 430k. CR-up một mình KHÔNG đạt.**
- Đo tại **receipt/store level** (routing IAP/Mobile net-zero; iOS Transfer bị cap từ 2025-03-04).
- Giữ **holdout deal-training bền** (không bao giờ thấy deep offer) để bắt xói mòn full-price theo cohort.
- Offer arbitration: **1 offer/user/moment** (chống stacked-deal soup với Config5).
- **⚠️ Power/khả thi thống kê (The Evil):** segment iOS-newcomer là phần nhỏ của ~1.127 đơn/tháng → A/B dễ **thiếu power** để detect uplift nhỏ. Pre-compute MDE + n cần trước khi chạy; dùng horizon cố định nhiều tuần hoặc sequential test (alpha-spending); nếu underpowered → quyết định offer chỉ ở mức **directional**, không claim significance.
- **⚠️ Trừ Admob khi tính net:** offer convert user vốn xem ads → xoá phần Admob của họ. Metric net phải là `Δ(Transfer) − Δ(Admob mất)`; thêm kill-switch nếu tổng Re (gồm Admob) giảm. Route Finance mô hình hoá đánh đổi.

---

## 6. Note

### Phương pháp (đã thực hiện)
- Parse 2 file BM JP full 585 ngày/nền, land `Raw Data/`, verify 0 gap/0 trùng; cap iOS 2025-03-04 (artifact 10.389 organic).
- Codex tính lại độc lập toàn bộ YoY/blended/baseline → **khớp <1%** (2 "flag" chỉ do chia cho target làm tròn gần 0).
- Codex build `scripts/offer_economics_sim.py` + sweep 48 kịch bản; 22/48 giữ guardrail; frontier CR-max verified.
- Codex thử elasticity quanh 21/01/2026 → **không nhận diện causal** (data thiếu tier/exposure/holdout) → chốt "phải A/B".
- The Evil workflow 9 agent (3 refute + 4 generate + 2 stress) → bác 2 luận điểm nháp (Android-CR-ổn; +346 là dự báo), đã sửa toàn bộ.
- The Evil workflow lần 2 trên report (6/7 critic, synthesis fail vì org spend limit) → tự tổng hợp, vá 6 điểm: rebalance trọng số về traffic+product, bỏ lập luận elasticity mâu thuẫn, Admob displacement, A/B power, v6.8.0 hạ xuống Hypothesis, cannibalization=assumption.

### Caveats
- **Trọng số tiền:** trần offer ~78tr/tháng (~15% nền) « lỗ do User −21% (~110tr/tháng). Đòn bẩy chính = traffic Android + product iOS, KHÔNG phải offer.
- **Elasticity giá không ước lượng được** → mọi con số CR lift là kịch bản, không dự báo; A/B là cổng attribution bắt buộc. **Tỷ lệ cannibalization trong §3.5 = assumption (chính là elasticity chưa đo), không phải input đã biết.**
- **+336/+31% = TRẦN hấp thụ ARPPU, không phải dự báo CR** (đã relabel theo The Evil).
- Headroom là **1 ngân sách chung gồm cả Config5** — +336 (Lifetime) và +155 (Annual) KHÔNG cộng dồn.
- **Re-anchor phải trung thực:** verify ¥7.700 từng thực thu trước khi dùng làm giá gạch ngang (Daily thực thu = ¥5.300) — nếu chưa từng thu, vi phạm chính sách "misleading reference price" của Apple/Google.
- **Bỏ điều kiện quốc tịch** (app-language ∈ {VN,ID}) khỏi điều kiện GIẢM GIÁ — rủi ro PR/đạo đức dữ liệu; chỉ gate theo hành vi.
- Admob (~41–47% doanh thu JP) loại theo scope → route Product/Finance, không kết luận tổng lãi/lỗ.
- Aha-trigger dùng Dict/JLPT (nơi usage thật 43%/11%), **không OCR** (0,5%, hero hypothesis đã bác).

### Nguồn dữ liệu
- `Raw Data/Business Metrics/2026/MA_busMetrics_JP_{Adr,iOS}_2025-01_2026-08-08.csv`
- `Raw Data/Business Metrics/Sales Package Structure/MA_salesPkgMix_byMarketPlatform_*.csv`
- `Raw Data/Business Metrics/Price History/MA_iosPriceHistory_JP-VN-TW-ID-US_20260814.csv`
- `scripts/offer_economics_sim.py` (Codex build) + sweep output scratchpad
- KB: `knowledge-base/strategy/positioning-jp.md`, `insights/jp.md`, `product/packages-pricing.md`, `data-notes/revenue-scope.md`, `Reports/Business/global/2026/05/...introductory-winback-offer-strategy...md`
