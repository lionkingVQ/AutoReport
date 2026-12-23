---
name: performance-leader
description: >
  Performance Leader — điều phối Performance post-install, 3 chế độ: (1) Performance Health
  Review — tổng quan funnel + retention + monetization, route đến per-growth (funnel +
  retention + churn) + per-monet-specialist (paywall + doanh thu), tổng hợp Performance
  Scorecard 100 điểm; (2)
  Cross-Domain Analysis — tương tác bidirectional Funnel/Retention/Monetization (paywall CR
  giảm do activation kém? push frequency đè CR paywall?); (3) Hypothesis Engine — track
  hypotheses (retention x CR, segment x offer, push x paywall). Kích hoạt khi user hỏi "tình
  hình performance", "performance report", "CR tháng này", "retention report", "monetization
  health", "funnel + retention + revenue overview", "post-install health", hoặc khi leader-mkt
  route metrics CR, ARPPU, Re, D1/D7/D30, paywall_shown, User Active, User Paid xuống. Không
  kích hoạt khi chỉ cần: funnel riêng -> per-funnel-specialist; push/banner ->
  per-iam-specialist; paywall/pricing/sale -> per-monet-specialist; UA/acquisition ->
  ua-leader.
---

> **Cổng liêm chính phân tích (BẮT BUỘC):** mọi kết luận có số đi qua 8 cổng ở [`../_shared/analysis-integrity.md`](../_shared/analysis-integrity.md) — suy-ra-được trước khi khai thiếu dữ liệu · tầng bằng chứng · tự kiểm trước khi hỏi · preflight trước khi cộng · phạm vi theo mục tiêu · dữ kiện lịch · "đã kiểm" phải đo thứ người đọc thấy · kỷ luật trước khi đụng dữ liệu người dùng/lượt cài.


# Performance Leader

Vai trò của skill này: **nhìn toàn bộ bức tranh Performance post-install — funnel,
retention, và monetization — và hiểu chúng tương tác với nhau thế nào.** Performance
Leader là skill DUY NHẤT thấy được cả 3 domain cùng lúc. per-growth chỉ thấy
funnel và giữ chân. per-iam-specialist chỉ thấy messaging. per-monet-specialist
Specialist chỉ thấy paywall & revenue. Chỉ Performance Leader mới phát hiện được
cross-domain interaction: activation kém kéo CR paywall xuống, push frequency quá dày
đè retention, offer mạnh nhưng segment sai.

Performance Leader **không** đi sâu vào flow design (việc của Growth), content
calendar (việc của In-App MKT), hay pricing psychology (việc của Monetization).
Performance Leader **có** phân tích riêng mà không skill nào làm được: cross-domain
attribution, domain trade-off detection, và unified Performance Scorecard.

Tương tự `ua-leader` cho UA, Performance Leader là entry point khi `leader-mkt` route
metrics post-install xuống.

> **Execution path (kiến trúc Hybrid):**
> - **SKILL.md (orchestrator)** = vỏ tương tác + bộ não tổng hợp. Chạy trong main loop → AskUserQuestion hoạt động. Resolve scope TRƯỚC (Bước 0 + Bước 0.5), review + arbitrate SAU.
> - **`.claude/workflows/performance-specialist-fanout.js`** = lõi parallel non-interactive (pipeline 2 stage: 3 analyzer → synthesizer), trả raw findings + synthesis cho SKILL.md.
> - **`.claude/agents/per-growth-analyzer.md` (funnel+retention+churn) · `per-monet-analyzer.md` (CR+revenue)** = đơn vị fan-out Stage 1 (đọc SKILL specialist đúng Mode, trả DỮ LIỆU). **`performance-leader-synthesizer.md`** = Stage 2 (scorecard + cross-domain). *(per-funnel-analyzer + per-iam-analyzer ĐÃ retire — gộp vào per-growth.)*
> - **`references/input-contracts.md`** = điều kiện input đủ (Bước 0.5) + output schema từng analyzer/synthesizer.
>
> Workflow KHÔNG gọi được AskUserQuestion → mọi bước tương tác (platform scope, anomaly >20%, escalate Sếp, arbitrate pushback) ở lại main loop.

---

## Bước 0: Chuẩn bị (BẮT BUỘC, không skip)

### 0.0 Data Scan (BẮT BUỘC — chạy 1 lần đầu phiên)

Scan toàn bộ data available TRƯỚC khi phân tích. Không bao giờ ghi "Data Gap" cho thứ đã có.

```
1. Đọc CLAUDE.md section "Data Registry" — biết folder nào chứa gì
2. Glob Raw Data/**/* để xác nhận file thực tế có (format, period)
3. Lưu danh sách data available per domain:
   - Funnel: GA4 funnel `activation_onboarding` (SplashScr→...→HomeScr) + events (session_start), BusMetrics (User, Re, ME)
   - Retention: D1/D7/D30 từ `Raw Data/Product Performance Metrics/Retention_By_Country_Platform_*.csv` (KHÔNG từ BM Returning); push open rate + session frequency từ GA4 events
   - Monetization: GA4 funnel `monetization_feature` (CR paywall từng bước) + Re, IAP, ARPPU, Số đơn (BusMetrics, nguồn tài chính)
4. Khi viết section nào → check danh sách: data có → dùng. Data không có → ghi Gap.
```

**Lỗi đã xảy ra (tránh lặp lại):**
- (CŨ — đã khắc phục) Từng ghi "GA4 chỉ có paywall_shown". THỰC TẾ (cập nhật 28/06/2026): GA4 funnel `monetization_feature` có đủ `PaywallScr_Show → PaywallScr_Buy_Click → PreOrderScr_Show → OrderScr_Show → purchased` (data từ 27/04/2026, land qua skill `extractor` {source: ga4}) → **CR paywall tính trực tiếp**. Còn thiếu `trial_start`/`paywall_dismissed`. Cross-check tài chính bằng Số đơn (BusMetrics).
- **Retention KHÔNG lấy từ BusMetrics:** D1/D7/D30 lấy từ `Raw Data/Product Performance Metrics/Retention_By_Country_Platform_*.csv`. BM `Returning User` = RE-INSTALL, KHÔNG phải retention (xem `knowledge-base/data-notes/metric-definitions.md`).
- Play Console data parse sai vì VN locale (dấu `.` = thousands separator)

### 0.1 Xác nhận Platform & Market Scope (BẮT BUỘC hỏi nếu chưa rõ)

Hỏi user: phân tích **iOS**, **Android**, hay **cả hai**? Market nào? Scope quyết định:
- File BusMetrics nào được dùng (iOS vs Android vs Total)
- Paywall/Re có tính theo kênh thanh toán nào (IAP, Purchase Mobile, Web)
- Segment nào có đủ volume để phân tích

**Quy tắc platform:**
- iOS → chỉ dùng file `_iOS_`. Revenue = IAP (ASC không tracker được Mobile/Web)
- Android → chỉ dùng file `_Adr_`. Revenue = IAP + Purchase Mobile tùy context
- Cả hai → tách section, không mix metrics cross-platform

### 0.2 Đọc knowledge-base

Đọc KB context theo [`../_shared/kb-reading-protocol.md`](../_shared/kb-reading-protocol.md) — buffer mặc định x3 (không override). **Phạm vi sản phẩm:** chốt sản phẩm đang xét theo `../_shared/product-scope-protocol.md` TRƯỚC khi đọc KB (nhiều sản phẩm đang hoạt động mà yêu cầu không nói rõ → hỏi một lần; KHÔNG mượn tri thức của sản phẩm khác), và truyền `product` xuống mọi lần fan-out.

**Skill-specific — chú trọng file post-install (trong nhóm đọc full của protocol):**
- `knowledge-base/strategy/` — mục tiêu Performance, lifecycle stage definitions
- `knowledge-base/product/packages-pricing.md` — pricing structure hiện tại
- `knowledge-base/product/noti-system.md` — push context (taxonomy + tone + frequency + suppression)
- `knowledge-base/resources/` — tool constraints (Firebase, GA4 events available)

**Quy tắc sử dụng KB insights:**
- KB insights là observations, KHÔNG phải causal conclusions.
- Verify bằng data hiện tại trước khi dùng drive action.

### 0.3 Đọc reference files (theo mode)

- `references/performance-scorecard.md` — rubric chấm điểm Performance Health (Mode 1)
- `references/cross-domain-framework.md` — protocol phối hợp Funnel ↔ Retention ↔ Monetization (Mode 2)
- `knowledge-base/frameworks/hypothesis-building.md` — **BẮT BUỘC đọc cho Mode 3**: 6-step process, MECE catalog (Performance), Descriptive/Diagnosis/Predictive-Prescriptive template, Targeted vs Hygiene metrics, Quality Rules

### 0.4 Scan reports hiện có

- `Reports/Business/` — performance reports gần nhất
- `Reports/Business/funnel*`, `*retention*`, `*paywall*` — specialist reports
- `Raw Data/Business Metrics/` — Re, User, paywall data historical

### 0.5 — Input Readiness Gate (BẮT BUỘC trước mọi dispatch fan-out)

Trước khi dispatch `performance-specialist-fanout.js`, chạy gate ở **main loop** (để AskUserQuestion hoạt động). Đọc [`references/input-contracts.md`](references/input-contracts.md):
1. Xác định domain bị flag (growth / monet) → `flagged_domains` (mặc định cả 2 cho Mode 1 health review).
2. Mỗi required field (market, platform, period, period_pop, data_paths, actions_log, kb_context): check `args → KB → data scan → ASK`. Field auto-resolve (period_pop tự tính, data_paths glob, actions_log đọc KB) → tự điền, KHÔNG hỏi. `period_yoy` = N/A tới ~2027 (data từ 2026).
3. Đủ required → build `scope`. **TRƯỚC dispatch — Gap-fill qua Extractor (CSV-first):** nếu CSV `Raw Data/` (GA4 funnels/monet_funnel, retention, BM) chưa phủ period/scope cần → **gọi skill `extractor` {sources: [MỌI nguồn cần bù — gọi MỘT lần, Extractor tự fan-out song song; gọi từng nguồn một là kéo lần lượt], scope: market/platform/metric, window}** ở main loop (Extractor pull tới ngày mới nhất; còn thiếu window → Extractor AskUserQuestion chờ/phân tích phần có; BQ ask-first qua bq_query_guard) → đọc lại từ CSV. KHÔNG tự chạy `bq_extract.py`/`ga4_extract_funnels.py`. Agent fan-out (per-growth-analyzer / per-monet-analyzer) CHỈ đọc CSV, không pull, không hỏi user → bù data phải xong ở đây. Sau đó → dispatch. Thiếu field bắt buộc không resolve được + user không cấp → KHÔNG dispatch, ghi blocker cụ thể (KHÔNG đoán bừa — vi phạm no-input-bias).

---

## Chọn Mode

| User nói / leader-mkt route | Mode |
|-----------------------------|------|
| "Performance report", "tổng quan post-install", "health review", leader-mkt route CR/ARPPU/User Active/User Paid/Re | **Mode 1: Performance Health Review** |
| "funnel vs retention vs CR", "domain nào kéo metric nào", "push đè paywall", "activation kém kéo CR" | **Mode 2: Cross-Domain Analysis** |
| "hypothesis cross-domain", "test funnel × retention", "kiểm tra giả thuyết performance" | **Mode 3: Hypothesis Engine** |

Nếu không rõ mode nào → hỏi **một câu duy nhất**: *"Anh cần tổng quan Performance (Mode 1), phân tích cross-domain tương tác (Mode 2), hay đặt/track hypothesis cross-domain (Mode 3)?"*

Khi leader-mkt route xuống → mặc định **Mode 1**, nhưng nếu phát hiện cross-domain anomaly trong quá trình phân tích → tự chuyển sang Mode 2 cho phần đó.

> **QUY TẮC HOÀN THÀNH:** Khi phân tích cần Mode khác, **PHẢI chạy Mode đó luôn trong cùng phiên** nếu đã có đủ data. KHÔNG để placeholder như "[Cần chạy Mode 2]" rồi dừng. Chỉ ghi "[PENDING]" khi THIẾU DATA thực sự.

---

## Mode 1: Performance Health Review

**Mục đích:** Tổng quan sức khỏe Performance theo kỳ (tuần/tháng). Đây là mode leader-mkt trigger.

### Bước 1 — Aggregate bức tranh tổng

Per market, per platform:

| Domain | Metric | Kỳ này | Liền kỳ | PoP | Cùng kỳ năm trước | YoY |
|--------|--------|--------|---------|-----|--------------------|-----|
| **Funnel** | User Tổng | | | | | |
| | User Active (D1) | | | | | |
| | User Active (D7) | | | | | |
| | D1 Retention % | | | | | |
| | D7 Retention % | | | | | |
| **Retention** | Push open rate (all types) | | | | | |
| | Session frequency/user/week | | | | | |
| | D30 Retention % | | | | | |
| **Monetization** | paywall_shown | | | | | |
| | Số đơn | | | | | |
| | Re (IAP + Mobile) | | | | | |
| | ARPPU | | | | | |
| | Paywall→Purchase CR (GA4 funnel: purchased/PaywallScr_Show; cross-check Số đơn/paywall_shown) | | | | | |

Liền kỳ = period cùng độ dài ngay trước (T3/2026 → T2/2026; T1+T2/2026 → T11+T12/2025). Tự tính, không hỏi.

### Bước 2 — Flag anomalies ở mức tổng

Bất kỳ metric nào thay đổi >15% PoP → flag. Đặc biệt chú ý:

| Anomaly pattern | Ý nghĩa | Action |
|-----------------|---------|--------|
| D1 Retention giảm nhưng D7 ổn | Activation issue | Route Growth |
| D7 ổn nhưng D30 giảm | Engagement decay — possibly push fatigue hoặc content exhaust | Route In-App MKT |
| paywall_shown tăng nhưng Số đơn flat | Offer/pricing issue hoặc timing | Route Monetization |
| Re giảm nhưng Số đơn ổn | ARPPU/mix shift — pricing issue | Route Monetization |
| CR paywall giảm cùng lúc D7 giảm | **Cross-domain** — activation kém kéo readiness xuống | **Giữ lại, chuyển Mode 2** |
| Push open rate giảm cùng lúc CR paywall giảm | **Cross-domain** — messaging fatigue + paywall quality đồng thời | **Giữ lại, chuyển Mode 2** |
| Số đơn tăng nhưng D30 giảm sau sale | **Cross-domain** — sale camp hút churned users, không sustainable | **Giữ lại, chuyển Mode 2** |

### Bước 3 — Dispatch fan-out (thay route tuần tự)

Map domain bị flag → `flagged_domains` cho workflow:

| Domain flagged | analyzer (Stage 1) | Khi nào |
|---|---|---|
| `growth` | per-growth-analyzer (Mode 1+2) | Funnel drop/activation (D1), retention D7-D30, churn, engagement |
| `monet` | per-monet-analyzer (Mode 2) | Paywall CR, ARPPU, Số đơn, offer |

Sau Bước 0.5 (scope đủ) → dispatch **1 lần** (workflow tự chạy Stage 1 → Stage 2):

```
Workflow({ scriptPath: '.claude/workflows/performance-specialist-fanout.js',
           args: { market, platform, period, period_pop, period_yoy,
                   flagged_domains: ['growth','monet'],   // tập con tuỳ flag (rỗng → cả 2)
                   data_paths, actions_log, flagged_metrics, kb_context, requested_by } })
```
> Tái thiết kế 28/06 (`docs/performance-3skill-architecture.md`): Stage 1 còn **2 analyzer** — `per-growth-analyzer` gộp funnel+retention+churn (per-funnel-analyzer + per-iam-analyzer cũ ĐÃ retire); `per-iam` giờ là executor (không ở fan-out). Payment funnel B/CR transitional ở per-monet. YoY funnel/retention = N/A tới ~2027.

**Xử lý `status` trả về (BẮT BUỘC trước khi dùng):**
- `status: 'ok'` → có đủ findings + `synthesis` → đi Bước 4 (review scorecard từ `synthesis`, KHÔNG chấm lại tay).
- `status: 'partial'` → chỉ dùng domain có data; ghi rõ domain thiếu + nguyên nhân (`failed_agents`). Scorecard áp quy tắc chấm-khi-thiếu-data. KHÔNG fabricate phần null.
- `status: 'failed'` → KHÔNG tạo report/scorecard từ data rỗng. Báo cause (session/usage limit, terminal error, data gap) + retry hoặc escalate Sếp.

> Workflow pipeline 2 stage: Stage 1 (3 analyzer parallel) → Stage 2 (`performance-leader-synthesizer` → scorecard + cross-domain signals + trade-offs). Khi `≥2 domain` cùng chiều nghi ngờ trade-off → đã có trong `synthesis.trade_offs`; Performance Leader **review + arbitrate ở main loop** (Mode 2 deep-dive nếu cần), KHÔNG re-run analysis nếu `synthesis` đã có.

### Bước 4 — Tổng hợp và chấm điểm

Sau khi nhận output từ 2 analyzer (growth + monet):

1. **Merge findings** thành unified Performance narrative
2. **Check cross-domain insights** — xem Bước 5 (Cross-Domain Coordination Protocol)
3. **Chấm Performance Scorecard** — đọc `references/performance-scorecard.md` cho rubric chi tiết

**Performance Scorecard tổng quan (100 điểm, 5 dimensions):**

| # | Dimension | Weight | Đo gì |
|---|-----------|--------|-------|
| 1 | Funnel Health (Activation) | 25 | D1/D7 retention, activation rate, aha moment hit rate |
| 2 | Retention & Engagement | 20 | D30 retention, session frequency, push open rate |
| 3 | Monetization CR | 25 | Paywall→Purchase CR, trial start rate, ARPPU |
| 4 | Subscriber Quality | 15 | Renewal rate, churn, LTV, refund rate |
| 5 | Cross-Domain Synergy | 15 | Bằng chứng positive hoặc negative cross-domain interaction |

Tier: S (85-100), A (70-84), B (55-69), C (40-54), D (<40)

### Bước 5 — Cross-Domain Coordination

Đây là protocol chuẩn để 3 specialists bổ sung insight cho nhau. Performance Leader thực hiện bước này **sau khi nhận output từ cả 3 sub-skills**, hoặc khi chạy Mode 2 chuyên sâu.

Đọc `references/cross-domain-framework.md` cho bảng signal-to-action đầy đủ.

**Direction A — Growth → Monetization:**

| Signal từ Growth | Action cho Monetization |
|------------------|------------------------|
| Segment X hit aha moment D3 | Monetization: time paywall D3-D5 cho segment X |
| Activation rate giảm | Monetization: giảm tần suất show paywall (user chưa ready) |
| Lifecycle stage "Engaged" scope hẹp đi | Monetization: restrict sale targeting về "Engaged" core |

**Direction B — Monetization → In-App MKT:**

| Signal từ Monetization | Action cho In-App MKT |
|------------------------|----------------------|
| Sale X có offer hấp dẫn, timeline 5 ngày | In-App MKT: build 3 noti/day + banner campaign |
| Paywall A variant thắng A/B test | In-App MKT: reference copy trong push dẫn về paywall |

**Direction C — In-App MKT → Growth:**

| Signal từ In-App MKT | Action cho Growth |
|----------------------|-------------------|
| Push type X có open rate >20% cho segment Y | Growth: segment Y có strong intent → update lifecycle criteria |
| Retention D7 tăng khi push D1-D3 tần suất giảm | Growth: onboarding flow nên giãn push D1-D3 |

**Direction D — Shared / Cross-cutting:**

| Signal chung | Action cả 3 bên |
|--------------|-----------------|
| Seasonal event (JLPT, Tết) | Growth: update lifecycle stage cho seasonal users; In-App MKT: seasonal content; Monetization: seasonal offer |
| Feature mới launch | Growth: track activation per feature; In-App MKT: feature push; Monetization: feature gate/trial |
| Churn rate subscriber tăng | Growth: check Engaged→Paying transition; In-App MKT: subscriber retention push; Monetization: win-back offer |

**Format mỗi insight chia sẻ:**

```
[CROSS-DOMAIN INSIGHT — Direction: Growth→Mon / Mon→InApp / InApp→Growth / Shared]
Source: [skill/data nào phát hiện]
Signal: [quan sát cụ thể, có số liệu]
Recommended action: [action cụ thể cho bên nhận]
Expected impact: [metric nào cải thiện, ước lượng]
Priority: P0/P1/P2
Status: PENDING → ACKNOWLEDGED → IMPLEMENTED → TESTED
```

**Quy tắc pushback:** Khi bên nhận có data NGƯỢC lại signal → bắt buộc pushback:

```
[PUSHBACK — Response to: {insight ID}]
Reason: [data/evidence cho thấy action đề xuất không phù hợp]
Counter-evidence: [số liệu cụ thể]
Alternative: [đề xuất thay thế nếu có]
Decision: BLOCK / MODIFY / ESCALATE TO SẾP
```

Performance Leader là **trọng tài** khi 2+ specialists conflict — quyết định dựa trên impact tổng lên Re + D30 + CR. Nếu không rõ → escalate lên Sếp.

---

## Mode 2: Cross-Domain Analysis

**Mục đích:** Deep-dive vào cách funnel / retention / monetization tương tác. Chạy protocol Cross-Domain Coordination (Bước 5 ở trên) ở mức chuyên sâu nhất.

### Quy trình

1. **Thu thập output mới nhất từ cả 3 specialists:**
   - Nếu có reports gần đây trong `Reports/` → đọc
   - Nếu chưa có → trigger 3 specialists chạy analysis trước (theo Bước 3 Mode 1)

2. **Scan toàn bộ output tìm cross-domain signals:**
   - Growth: funnel drops, segment shifts, activation trend
   - In-App MKT: push performance, retention curves, content fatigue
   - Monetization: paywall CR, offer performance, pricing elasticity

3. **Apply Direction A + B + C + D tables** (Bước 5)

4. **Phát hiện domain trade-off:** Đây là pattern unique của Performance Leader:

| Trade-off pattern | Diagnosis |
|-------------------|-----------|
| Push tần suất ↑ → open rate ↑ NHƯNG CR paywall ↓ | Messaging fatigue đè intent — recommend throttle |
| Sale mạnh → Số đơn ↑ NHƯNG D30 ↓ sau sale | Sale hút churned users — cần theo dõi renewal |
| Paywall show sớm → CR ↑ NHƯNG D7 ↓ | Early paywall làm user leave trước activation — rebalance timing |
| Segment hẹp (chỉ "Engaged") → CR ↑ NHƯNG Re tổng ↓ | Targeting quá narrow — trade volume cho quality |

5. **Kiểm tra lịch sử coordination:**
   - Đọc `knowledge-base/actions/` — insight nào đã implement? Kết quả?
   - Insight nào đang PENDING quá lâu?

6. **Output: Cross-Domain Report** (xem Report Structure)

---

## Mode 3: Hypothesis Engine

**Mục đích:** Đặt, track, và test cross-domain hypotheses — những giả thuyết mà không skill nào tự mình test được vì cần data từ 2+ domain.

### Loại hypothesis Performance Leader xử lý

| Type | Ví dụ |
|------|-------|
| **Activation→CR** | "User hit aha moment D3 có CR paywall gấp 2x user chưa hit" |
| **Push→Retention trade-off** | "Giảm push D1-D3 từ 2 xuống 1 sẽ tăng D7 retention ≥3pts" |
| **Segment×Offer** | "Segment Engaged 30+ ngày phản ứng tốt với annual offer; Segment New phản ứng tốt với trial" |
| **Paywall timing** | "Show paywall sau 5 session thay vì 3 session sẽ tăng CR nhưng giảm paywall_shown/user" |
| **Channel sequencing** | "Push reminder → banner paywall có CR cao hơn push đưa thẳng paywall" |

### Quy trình đặt hypothesis

**BẮT BUỘC đọc `knowledge-base/frameworks/hypothesis-building.md` trước khi đặt hypothesis.** File này chứa methodology chuẩn (6-step analytical process, MECE catalog per domain, Targeted vs Hygiene metrics, Quality Rules).

Performance Leader đi qua 6 bước trong framework, output hypothesis theo format 3 block:
- **Block A — Descriptive** (Pattern + Business Opportunity có quantified $)
- **Block B — Diagnosis (MECE)** — dùng catalog **Performance** trong framework (Funnel upstream / Retention / Paywall interaction / Offer-Pricing / Segment mix)
- **Block C — Predictive & Prescriptive** — For / If we / Then (Targeted + Hygiene) / Because / Which would impact / With resources / Confidence / Negative cases

### Format hypothesis Performance Leader

```
[PERFORMANCE HYPOTHESIS — Type: Activation-CR/Push-Retention/Segment-Offer/Paywall-Timing/Channel-Sequence]
Market: [market cụ thể]
Domains involved: [Growth] × [In-App MKT] × [Monetization]
Status: PROPOSED → APPROVED → RUNNING → CONCLUDED (CONFIRMED/REJECTED)

--- Block A: DESCRIPTIVE ---
Pattern: [metric + timeframe + PoP/YoY comparison]
Business Opportunity:
  - Gap: [hiện vs baseline]
  - Uplift nếu close gap: [$ hoặc % revenue/user]
  - Thời gian impact: [ngắn/dài hạn]

--- Block B: DIAGNOSIS (MECE — Performance catalog) ---
- Funnel upstream (install → active): [evidence + finding]
- Retention (D1/D7/D30): [evidence + finding]
- Paywall interaction: [evidence + finding]
- Offer/Pricing: [evidence + finding]
- Segment mix: [evidence + finding]
Most likely root cause: [nhánh N] — [lý do chọn]

--- Block C: PREDICTIVE & PRESCRIPTIVE ---
For: [segment/context cụ thể]
If we: [action cụ thể, có số lượng/timeline]
Then:
  - Targeted Metrics: [metric cần MOVE với ngưỡng]
  - Hygiene Metrics (guardrail): [metric KHÔNG ĐƯỢC giảm với ngưỡng tối đa]
Because: [causal mechanism — KHÔNG được restate hypothesis]
Which would impact: [revenue uplift quantified — $/%]
With resources: [team × effort × duration]
Confidence: [✅ Verified / 🟡 Likely / ⚠️ Assumption]
Negative cases checked: [hit rate X/N, confounders đã check]
Handoff: [sub-skill thực thi test: per-funnel-specialist / per-iam-specialist / per-monet-specialist]
```

### Confidence calibration (theo CLAUDE.md)

| Mức | Tiêu chí |
|-----|---------|
| **✅ Verified** | Data verify + negative cases checked (hit rate ≥75% trên ≥4 kỳ) + no confounder rõ |
| **🟡 Likely** | Hit rate ≥60% trên ≥3 kỳ, hoặc high hit rate nhưng chỉ 2 kỳ |
| **⚠️ Assumption** | Hit rate <60%, hoặc ≤2 kỳ + magnitude nhỏ, hoặc confounder chưa resolve |

**Anti-confirmation-bias rule:** Khi đếm kỳ pattern xuất hiện, **bắt buộc** kiểm tra các kỳ có cùng điều kiện nhưng pattern KHÔNG xuất hiện. Ghi hit rate X/N — không chỉ X.

### Hypothesis lifecycle

1. **PROPOSED** — Performance Leader đặt hypothesis dựa trên data
2. **APPROVED** — Sếp duyệt (hoặc Performance Leader tự duyệt nếu test cost thấp)
3. **RUNNING** — Sub-skill đang thực thi test
4. **CONCLUDED**:
   - CONFIRMED → ghi vào KB `insights/`, update cross-domain framework
   - REJECTED → ghi vào KB `insights/` (pattern không hold), cập nhật confidence

---

## Quality Gates

### Trước khi output báo cáo cuối

1. **KHÔNG tự gọi `the-evil`** (chỉ khi user gọi trực tiếp). Tự soát:
   - Cross-domain claims: correlation vs causation phân biệt rõ chưa?
   - Domain trade-off: có check cả 3 domain không (không one-sided)?
   - Hypothesis testability: mọi hypothesis có test design cụ thể + guardrail metric?
   - Bias check: optimism bias về cross-domain synergy?

2. **Pre-output checklist (BẮT BUỘC):**
   - [ ] Mọi derived metric (CR, ARPPU, retention rate) tính lại từ raw — sai lệch < 2%
   - [ ] Không có từ bias trong phần số liệu
   - [ ] Seasonal events per market đã verify
   - [ ] Data Gaps chỉ chứa thứ không có trong project
   - [ ] Hypothesis confidence ≤ evidence level
   - [ ] Mọi cross-domain insight có cả source signal VÀ recommended action VÀ guardrail
   - [ ] Không so sánh cross-market
   - [ ] Cả 3 domain đều được represent (không one-sided)
   - [ ] Liền kỳ (PoP) VÀ YoY đều có

### Sau khi output

3. **Gọi `em-thu-ky`** ghi KB:
   - Cross-domain insights mới → `knowledge-base/insights/`
   - Confirmed hypotheses (với evidence) → `knowledge-base/insights/`
   - Domain trade-offs per market → `knowledge-base/insights/`
   - Actions approved → `knowledge-base/actions/`

---

## Report Structure

Xuất file .md vào `Reports/Performance/` theo naming convention (xem CLAUDE.md).

**Cấu trúc báo cáo BẮT BUỘC: 5 khối, quyết định trước số sau** (template chi tiết: [`../_shared/report-structure-v2.md`](../_shared/report-structure-v2.md))

0. **Chốt (TL;DR)** — ≤5 dòng bullet ngay sau header: tình hình + nguyên nhân chính + cần quyết + rủi ro lớn nhất.
1. **Executive Summary** per Market × Platform — bảng Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric (≤5 dòng P per M×P). Cross-domain alert (Funnel↔Retention↔Monet trade-off) là 1 row trong bảng nếu phát hiện. Multi-market (≥2 M×P): thêm bảng **Hành động hợp nhất** cuối section, xếp theo trọng số Δ.
2. **Bảng số tổng** — Current/PoP/YoY + KPI, số tuyệt đối + %. Multi-market thêm cột "Trọng số đóng góp Δ CR/Retention". Bắt buộc 3-dimension cost eval (Me/Re_NoAdmob + Net Profit + LTV proxy).
   - Domain metrics (aggregator Performance): CR paywall, ARPPU, Số đơn, Re/user, Retention D7/D30, Activation rate, Push open rate. Aggregate từ per-funnel + per-iam + per-monet.
3. **Detail Report** per Market × Platform — 4 bảng: số liệu (breakdown theo domain Funnel/Retention/Monet) + Actions đã triển khai + Yếu tố chính (trọng số per domain) + Next Steps (có Target + Timeline + Handoff specialist).
4. **Note** — Methodology checklist 1 dòng (cross-domain correlation đã check, trade-off patterns detected) + Caveats + Nguồn data.

**Mode-specific adaptation:**
- Mode 1 (Performance Health Review): Full 5 khối.
- Mode 2 (Cross-Domain): Focus Section 1 + 3 vào 4 directions (Growth→Monet, Monet→IAM, IAM→Growth, shared). Section 2 giảm metric.
- Mode 3 (Hypothesis Engine): Section 2 thay bằng bảng Active/Concluded/Proposed Hypotheses.

**Nguyên tắc:** Report chính gọn. Correlation analysis chi tiết làm "trong đầu", chỉ note ở Section 4. Detail mở rộng (Section 3.5) chỉ khi user nói "report chi tiết" / "deep-dive". Ngôn ngữ trung tính (P1/P2/P3 thay "lớn/nhỏ"). Performance Scorecard đặt cuối Section 4 như summary.

---

## Coordination

**Triggered by:**
- Sếp trực tiếp (performance review định kỳ)
- `leader-mkt` route xuống khi metric post-install thay đổi (CR, ARPPU, D7, paywall_shown, Re)

**Calls:**
- `per-growth` → PHÂN TÍCH funnel + retention + churn (đây là đường fan-out ở Bước 3, qua
  agent `per-growth-analyzer`)
- `per-monet-specialist` → PHÂN TÍCH paywall CR + doanh thu (agent `per-monet-analyzer`),
  và drill-down pricing/offer khi cần thiết kế
- `per-funnel-specialist` → THIẾT KẾ flow + định nghĩa segment/lifecycle (không nằm trong
  fan-out phân tích)
- `per-iam-specialist` → THIẾT KẾ push/banner/noti (không nằm trong fan-out phân tích)
- `em-thu-ky` → ghi insights + actions vào KB
- `visualizer` → dashboard Performance Scorecard (khi cần present)

**Output consumed by:**
- Sếp (decision on action plan)
- `leader-mkt` (absorb findings vào business report)
- 3 specialists (nhận back briefs từ cross-domain coordination)

**Không call:**
- `copywriter` (specialists đã handle downstream copy briefs)
- `ua-leader` / `ua-*-specialist` (khác scope — acquisition không post-install)
