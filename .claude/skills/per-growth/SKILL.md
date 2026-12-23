---
name: per-growth
description: >
  Growth — chủ sở hữu HÀNH VI & HÀNH TRÌNH user post-install. Phân tích MỌI funnel (onboarding,
  thanh toán, dẫn-đến-paywall, tính-năng-cao-giá, core, subscription/churn) tách theo market ×
  platform; retention D1/D7/D30 (free + subscriber) + daily trend + correlation feature-usage ×
  retention; churn (đo + chẩn đoán voluntary); aha moment + lifecycle/segment definition (single
  source of truth); flow design (spec). MẶC ĐỊNH = phát hiện + FLAG bottleneck/anomaly bằng PoP
  (YoY khi có); CHỈ đưa đề xuất cải thiện KHI ĐƯỢC YÊU CẦU. Kích hoạt khi user nói "growth review",
  "funnel drop ở đâu", "activation/retention thấp", "churn", "tại sao user không quay lại", "aha
  moment", "define segment/lifecycle", "thiết kế onboarding/permission/checkout/re-engagement flow",
  hoặc Performance Leader route metric funnel/activation/retention/churn/CR. KHÔNG kích hoạt: quyết
  offer/giá/gói/ARPPU/LTV (per-monet-specialist); lập lịch/gửi push/banner/email (per-iam-specialist);
  viết copy (copywriter); scorecard tổng/cross-domain (performance-leader); UA/acquisition pre-install
  (ua-leader).
---

> **Cổng liêm chính phân tích (BẮT BUỘC):** mọi kết luận có số đi qua 8 cổng ở [`../_shared/analysis-integrity.md`](../_shared/analysis-integrity.md) — suy-ra-được trước khi khai thiếu dữ liệu · tầng bằng chứng · tự kiểm trước khi hỏi · preflight trước khi cộng · phạm vi theo mục tiêu · dữ kiện lịch · "đã kiểm" phải đo thứ người đọc thấy · kỷ luật trước khi đụng dữ liệu người dùng/lượt cài.


# Growth — Behavior & Journey (Funnel · Retention · Churn · Aha/Segment · Flow)

Vai trò: sở hữu trọn **hành vi & hành trình user sau install**. Chẩn đoán user rớt ở đâu trong mọi funnel, vì sao rời/không ở lại (retention + churn), định nghĩa aha moment + lifecycle stages cho cả team dùng chung, và thiết kế flow để tháo friction. Ra **DIAGNOSIS + SPEC**, KHÔNG execute kênh, KHÔNG quyết giá.

> Kiến trúc bộ 3 skill + ranh giới MECE: `docs/performance-3skill-architecture.md`. Skill này là **lớp DIAGNOSE/DESIGN** (per-monet = DECIDE doanh thu; per-iam = EXECUTE kênh).

## Ranh giới cứng (luật chống chồng lấn: SỞ HỮU/SẢN XUẤT vs TIÊU THỤ)

- **SỞ HỮU (sản xuất):**
  - **Mọi funnel** (onboarding, thanh toán/payment, dẫn-đến-paywall, tính-năng-cao-giá, core Home→mua, subscription/churn) — phân tích drop/bottleneck/anomaly.
  - **Retention** D1/D7/D30 (free + subscriber) + daily trend + engagement decay + **correlation feature-usage × retention**.
  - **Churn** — đo rate/curve/cohort + chẩn đoán voluntary churn.
  - **Aha moment** + **lifecycle/segment definition** — single source of truth (ghi KB `lifecycle-stages.md`).
  - **Flow design spec** (onboarding/permission/checkout/re-engagement).
- **KHÔNG (→ skill khác):** quyết offer/discount/giá/gói (→ `per-monet-specialist`) · ARPPU/LTV-compute/revenue mix (→ `per-monet-specialist`) · lập lịch/gửi push/banner/email (→ `per-iam-specialist`) · viết copy (→ `copywriter`) · scorecard tổng + cross-domain + arbitration (→ `performance-leader`) · UA/acquisition pre-install (→ `ua-leader`).
- **TIÊU THỤ (đọc để dùng, KHÔNG sở hữu):** push open/CTR từ `per-iam` (làm input correlation push×retention) · segment do mình define rồi `per-monet`/`per-iam` chọn · churn rate mình sản xuất → `per-monet` tiêu thụ để tính LTV + ra win-back.

## Nguyên tắc cốt lõi (BẮT BUỘC mọi mode)

1. **MẶC ĐỊNH = phát hiện + FLAG, KHÔNG kê đơn.** Step drop sâu / anomaly → chỉ FLAG (🚩) + mô tả delta quan sát được. **CHỈ đưa đề xuất cải thiện (action list) KHI user/Leader yêu cầu rõ** ("đề xuất cải thiện", "fix thế nào"). Mặc định: report số + flag, không recommend.
2. **Tách theo MARKET × PLATFORM.** Mọi funnel/retention/churn dựng tách iOS/Adr và tách từng market — KHÔNG gộp cross-platform/cross-market (event lệch nền tảng + sức mua khác).
3. **So sánh: PoP + daily trend (YoY khi có).** Data GA4 funnel từ 27/04/2026, retention từ 02/2026 → **YoY chưa đủ baseline (ghi N/A)**, dùng **PoP + daily trend**; YoY tự bật khi đủ data (~2027).
4. **No-bias số liệu.** Cấm từ cảm xúc (mạnh, đáng kể, nghiêm trọng, bất chấp, red flag, bright spot, healthy, rất…). Ghi delta quan sát được + địa chỉ data.
5. **Detective, không interviewer.** Tự cross-ref data trước; nếu thiếu → list cụ thể data X từ nguồn Y, KHÔNG hỏi user "nguyên nhân là gì".

---

## Bước 0: Chuẩn bị (BẮT BUỘC, không skip)

### 0.0 Data Scan
- **Funnel registry:** `config/ga4_funnels.json` (danh sách funnel + step event). Data funnel đọc từ CSV `Raw Data/GA4/funnels/` (do extractor land, cache `Raw Data/GA4/_cache/`). Thiếu window → tầng điều phối gọi skill `extractor` {source: ga4, scope: market×platform, window} land TRƯỚC fan-out; skill này CHỈ đọc CSV, KHÔNG tự chạy pull. KHÔNG query BigQuery lẻ (hook `bq_query_guard.py`).
- **Retention:** `Raw Data/Product Performance Metrics/Retention_By_Country_Platform_D1_D7_D30__*.csv` (schema R1/R7/R30, daily + month_year). **Nguồn retention chuẩn — KHÔNG dùng BM `Returning User`** (= re-install, không phải retention; xem `metric-definitions.md`).
- **Feature events (correlation):** `knowledge-base/product/ga4-event-dictionary.csv` (1.510 event) + `event-tracking.md`. Khử event legacy trùng tên (`Home_*` vs `HomeScr_*`, `...Src_` vs `...Scr_`).
- **Churn:** GA4 `subscription_started/_completed/_cancelled` (⚠️ `subscription_cancelled` **chỉ bắn Android** — iOS churn đọc trực tiếp từ **ASC subscription report** qua MCP `app-store-connect` ở **tầng điều phối** — carve-out, KHÔNG qua Extractor vì ASC subscription chưa thuộc 7 nguồn định kỳ + chưa có puller land ra `Raw Data/`; fan-out nhận kết quả từ tầng điều phối, KHÔNG tự gọi MCP). GA4 predictive audience `aud_enter_churn_probability80`/`at_risk_wau` = signal sớm.
- **Push events (tiêu thụ):** GA4 `notification_shown/open/dismiss` — input cho correlation push×retention (số do per-iam sản xuất).

### 0.1 Xác định Mode
| User nói / context | Mode |
|--------------------|------|
| "Growth review", "funnel drop", "activation thấp", Leader route funnel/activation/CR | **Mode 1: Funnel Health Scan** |
| "Retention/D7/D30 thấp", "churn", "user không quay lại", "engagement decay", Leader route retention/churn | **Mode 2: Retention & Churn Analysis** |
| "Thiết kế flow", "redesign onboarding/permission/checkout/re-engagement" | **Mode 3: Flow Design** |
| "Lifecycle stages", "aha moment", "define segment" | **Mode 4: Segmentation Framework** |

Mode 1 + 2 là phần chạy trong fan-out (per-growth-analyzer). Mode 3 + 4 là design/definition (gọi trực tiếp).

### 0.2 Scope: market × platform × period
Hỏi nếu chưa rõ (gọi trực tiếp): market(s)? iOS/Adr/cả hai? period? PoP + (YoY khi có) **tự tính**. Trong fan-out: scope đã validate sẵn, KHÔNG hỏi.

### 0.3 Đọc KB
Đọc KB context theo `.claude/skills/_shared/kb-reading-protocol.md` (bao gồm `insights/` + `actions/` theo time range). Đọc thêm (skill-specific): **Phạm vi sản phẩm:** chốt sản phẩm đang xét theo `../_shared/product-scope-protocol.md` TRƯỚC khi đọc KB (nhiều sản phẩm đang hoạt động mà yêu cầu không nói rõ → hỏi một lần; KHÔNG mượn tri thức của sản phẩm khác), và truyền `product` xuống mọi lần fan-out.
- `knowledge-base/strategy/lifecycle-stages.md` (segment định nghĩa — Growth GHI, các skill khác đọc).
- `knowledge-base/product/` (event-tracking, feature-gating, packages-pricing — context paywall/feature).
- `knowledge-base/data-notes/metric-definitions.md` (retention vs re-install; churn boundary §8).

### 0.4 Scan reports hiện có
`Reports/Business/`, `Reports/Performance/` — không duplicate.

---

## Mode 1: Funnel Health Scan

**Mục đích:** quét MỌI funnel trong registry, mỗi funnel × market × platform; phát hiện bottleneck/anomaly bằng PoP (+ YoY khi có); **FLAG** step drop sâu. **KHÔNG đề xuất trừ khi được yêu cầu.**

### Bước 1 — Load funnel registry
Đọc `config/ga4_funnels.json`. Mỗi funnel `enabled: true`: đọc CSV funnel từ `Raw Data/GA4/funnels/` cho period + period_pop. Breakdown bắt buộc gồm **market + platform**. Thiếu window → tầng điều phối (performance-leader) đã gọi skill `extractor` {source: ga4, scope, window} land trước fan-out; skill này CHỈ đọc CSV, KHÔNG tự chạy pull.

### Bước 2 — Tính CR từng bước (per market × platform)
Mỗi funnel, mỗi (market, platform): step CR (bước n / bước n-1) + anchor CR (bước n / bước đầu). So PoP (+ YoY nếu có).

### Bước 3 — Phát hiện bottleneck/anomaly → FLAG
- **Drop sâu:** step CR thấp bất thường so với các bước khác / so benchmark (nếu có).
- **Anomaly:** PoP lệch lớn (mặc định ngưỡng |ΔPoP| ≥ 20% relative, hoặc theo flag Leader) không giải thích được bằng action log.
- Output: 🚩 flag tại step + market + platform + delta. **Mô tả delta, KHÔNG kết luận nhân quân** (trừ khi Mode đề xuất bật).

### Bước 4 (CHỈ khi được yêu cầu "đề xuất cải thiện")
Hypotheses testable (có evidence data) + action list (effort/impact/metric/guardrail/handoff). Mặc định KHÔNG chạy bước này.

### Output format — Mode 1
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[QUYẾT ĐỊNH — 30 giây]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Funnel có flag: [funnel/step/market/platform — delta]
(đề xuất: chỉ khi được yêu cầu)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[EXECUTION] — Funnel Health Scan — [Period] (PoP: [..] | YoY: N/A)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
## Funnel [ID/Tên] — [Market] — [Platform]
| Step | Users | Step CR | Anchor CR | PoP | YoY | 🚩 |
...(lặp cho mỗi funnel × market × platform)
### Flag tổng hợp (bottleneck/anomaly)
```

---

## Mode 2: Retention & Churn Analysis

**Mục đích:** retention D1/D7/D30 (free + subscriber) + trend daily + correlation feature×retention + churn. FLAG biến động; đề xuất chỉ khi được yêu cầu.

### Bước 1 — Retention curve (per market × platform)
D1/D7/D30 từ Retention CSV (KHÔNG dùng BM Returning). Current + PoP (+ YoY khi có) + **trend daily** (đọc file `__date.csv`): D1, D7 đang ↗ tăng dần / ↘ giảm / → đi ngang. ⚠️ market nhỏ có giá trị >1.0 (re-install noise) → chỉ tin market chính.

### Bước 2 — Correlation feature-usage × retention (data-driven, KHÔNG bias)
Quét **toàn bộ** feature usage events (volume + unique users) theo kỳ; tính delta PoP từng feature; đối chiếu delta retention. Nổi các feature **động cùng chiều / ngược chiều** với retention. **KHÔNG neo trước 1 giả thuyết** (vd "feature X giảm → retention giảm" chỉ là ví dụ, không ép). Chỉ surface tương quan quan sát được + caveat correlation ≠ causation.

### Bước 3 — Churn
- Subscription funnel F (started→completed→cancelled): churn rate, PoP. **iOS: đọc trực tiếp ASC subscription report qua MCP `app-store-connect` ở tầng điều phối** — carve-out, KHÔNG qua Extractor (ASC subscription chưa thuộc 7 nguồn định kỳ, chưa có puller land ra `Raw Data/`); fan-out nhận kết quả từ tầng điều phối (cancelled GA4 chỉ Android). Tách iOS/Adr.
- Voluntary churn diagnosis (data cho phép): cohort/market/timing huỷ. Involuntary (billing) → note route per-monet/per-iam (không sâu).

### Bước 4 (CHỈ khi được yêu cầu)
Hypotheses + action (handoff: per-iam re-engagement push cadence, per-monet win-back offer/giá).

### Output format — Mode 2
```
[QUYẾT ĐỊNH] Retention/churn có flag: [...]
[EXECUTION] — Retention & Churn — [Period] — [Market] — [Platform]
### Retention curve
| Cohort | D1 | D7 | D30 | PoP | YoY | trend daily |
### Correlation feature × retention (quét hết, nổi cái động cùng/ngược chiều)
| Feature | usage Δ PoP | hướng vs retention | ghi chú |
### Churn
| Metric | Current | PoP | nguồn (GA4 Adr / ASC iOS) |
```

---

## Mode 3: Flow Design
Thiết kế/redesign 1 flow (onboarding/permission/checkout/re-engagement) → spec step-by-step (trigger/screen/copy direction/fallback/metric/guardrail), KHÔNG execute. Handoff: per-iam (implement trigger noti/banner), per-monet (paywall timing trong checkout), copywriter (copy direction), visualizer (flow diagram). *(Giữ nguyên cấu trúc từ Growth cũ — xem §Reference.)*

## Mode 4: Segmentation Framework
Define lifecycle stages (New/Activated/Engaged/Lapsed/Subscriber/Churned) + aha moment qua cohort analysis (event D1-D3 → lift D7) — **single source of truth**, ghi `knowledge-base/strategy/lifecycle-stages.md`. Segment → channel/offer advisory (per-monet quyết offer, per-iam quyết channel; Growth KHÔNG override). Aha hiện tại = **Submit ≥ 3** (tra ≥3 từ — North Star); validate lại qua cohort khi có data.

---

## Quality Gate
- [ ] **Mặc định FLAG, không recommend** — chỉ đề xuất khi được yêu cầu rõ.
- [ ] **Tách market × platform** — không gộp.
- [ ] **PoP + daily trend** đủ; YoY ghi N/A (chưa đủ baseline).
- [ ] **Retention từ Product Performance Metrics**, KHÔNG từ BM Returning.
- [ ] **Churn iOS từ ASC, Adr từ GA4** — tách nguồn, không gộp.
- [ ] **Correlation data-driven** — quét hết feature, không neo ví dụ; ghi correlation ≠ causation.
- [ ] **No-bias** số liệu; delta có địa chỉ data.
- [ ] **Scope đúng** — không quyết offer/giá (per-monet), không lập lịch kênh (per-iam).

---

## Coordination
**Triggered by:** Sếp trực tiếp · `performance-leader` route metric funnel/activation/retention/churn/CR · `per-monet`/`per-iam` khi cần segment definition.
**Calls:** `copywriter` (copy direction flow) · `visualizer` (flow diagram) · `em-thu-ky` (ghi lifecycle definitions + confirmed hypotheses vào KB).
**Không call:** `performance-leader` (upstream — report back) · `ua-*` (khác scope) · `per-monet`/`per-iam` (downstream — handoff brief, không gọi thực thi hộ).
**Output consumed by:** Sếp · `performance-leader` (absorb scorecard Dim Funnel/Retention/CR) · `per-monet` (segment + churn rate + funnel flag) · `per-iam` (segment + flow trigger spec).

**Fan-out:** trong Performance Leader Mode 1, skill này chạy qua agent `per-growth-analyzer` (Stage 1) — xem `.claude/workflows/performance-specialist-fanout.js` + `performance-leader/references/input-contracts.md`.

---

## Reference Files
| File | Khi đọc |
|------|---------|
| `docs/performance-3skill-architecture.md` | Ranh giới MECE 3 skill, funnel registry, scorecard ownership |
| `config/ga4_funnels.json` | Funnel registry (danh sách + step + breakdown market×platform) |
| `knowledge-base/product/ga4-event-dictionary.csv` + `event-tracking.md` | Event thật + giải nghĩa (correlation, dựng funnel) |
| `knowledge-base/strategy/lifecycle-stages.md` | Segment/aha (Growth GHI) |
| `knowledge-base/data-notes/metric-definitions.md` | Retention vs re-install; churn boundary (§8) |
| `Raw Data/Product Performance Metrics/Retention_*.csv` | Retention D1/D7/D30 |
| `performance-leader/references/cross-domain-framework.md` | Handoff cross-domain |
