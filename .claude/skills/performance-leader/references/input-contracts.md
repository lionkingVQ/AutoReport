# Input Contracts — Performance Leader fan-out (Stage 1 analyzers + Stage 2 synthesizer)

> Reference cho Performance Leader khi chạy Input Readiness Gate trước khi dispatch `performance-specialist-fanout.js`. Single source of truth cho: (a) "input đủ là gì" để sub-agent KHÔNG phải hỏi user, (b) **output schema** mỗi analyzer trả về, (c) build spec cho **2 Stage-1 analyzer (per-growth + per-monet)** + Stage-2 synthesizer. Cùng schema này được leader-mkt-fanout (Stage 1 nhánh Performance) tái dùng.
>
> **Tái thiết kế 28/06 (`docs/performance-3skill-architecture.md`):** Stage 1 còn **2 analyzer**. `per-growth-analyzer` = funnel journey + retention + churn (gộp vai per-funnel-analyzer + per-iam-analyzer cũ — 2 cái này ĐÃ retire). `per-iam` giờ là executor (push/banner/email) — KHÔNG còn analyzer Stage-1.

---

## Cách dùng (Input Readiness Gate — chạy ở main loop)

```
1. Phân tích đề bài → xác định domain nào bị flag (growth [funnel+retention+churn] / monet [CR+revenue])
2. Với mỗi domain bị flag → load contract tương ứng dưới đây
3. Mỗi required field: check theo thứ tự nguồn
   args (leader route) → KB → data scan → nếu vẫn thiếu → AskUserQuestion (ở main loop)
4. Field auto-resolve được (period_pop tự tính, data_paths glob, actions_log đọc KB) → tự điền, KHÔNG hỏi
5. Đủ required → build scope → dispatch performance-specialist-fanout.js
6. Field bắt buộc không resolve được + user không cấp → KHÔNG dispatch, ghi blocker cụ thể
```

**Quy ước cột "Nguồn":** `args` (leader route) · `KB` (`knowledge-base/`) · `scan` (glob `Raw Data/**`) · `ASK` (AskUserQuestion nếu 3 nguồn trên miss).

---

## Nguyên tắc chung cho cả 2 analyzer (BẮT BUỘC — đưa vào agent `.md`)

1. **Đơn vị ĐỘC LẬP** — KHÔNG tham chiếu output analyzer khác. Synthesizer/leader tổng hợp sau.
2. **Scope ĐÃ ĐỦ** — KHÔNG AskUserQuestion, KHÔNG hỏi lại. Field "[không cấp]" → ghi vào `caveats`.
3. **KHÔNG gọi** the-evil, brand-auditor, visualizer, em-thu-ky. **KHÔNG ghi file report.** Trả DỮ LIỆU theo schema.
4. **Mode read-only theo bảng** (per-growth: Mode 1 Funnel + Mode 2 Retention&Churn; per-monet: Mode 2 CR). KHÔNG chạy mode execution/decision/design.
5. **BẮT BUỘC so PoP (liền kỳ).** YoY: data GA4 funnel từ 27/04/2026 + retention từ 02/2026 → **YoY chưa đủ baseline → ghi N/A** (KHÔNG bịa số), tự bật ~2027. Normalize daily-avg nếu period khác độ dài.
6. **Ngôn ngữ no-bias** trong phần số liệu (cấm: mạnh, đáng kể, nghiêm trọng, bất chấp, red flag, bright spot, healthy, rất…).
7. **Đọc trước khi phân tích:** `knowledge-base/data-notes/metric-definitions.md` (định nghĩa metric + bẫy Returning≠retention + §8 churn boundary) + SKILL.md của specialist (single source of truth, đúng Mode chỉ định).
8. **Tách market × platform** — mọi funnel/retention/churn tách iOS/Adr + từng market. Churn: iOS từ ASC, Adr từ GA4 (`subscription_cancelled` chỉ bắn Android).

| Analyzer | SKILL nguồn (đọc) | Mode | Data chính |
|---|---|---|---|
| `per-growth-analyzer` | `per-growth/SKILL.md` | **Mode 1 (Funnel Health Scan) + Mode 2 (Retention & Churn)** | GA4 funnels (`ga4_extract_funnels.py`, mọi funnel TRỪ monetization_feature) + Retention CSV (Product Performance Metrics) + GA4 feature events + churn (GA4 Adr / ASC iOS) |
| `per-monet-analyzer` | `per-monet-specialist/SKILL.md` | **Mode 2 — CR Audit** | GA4 funnel `monetization_feature` (`ga4_monet_funnel.py`) + `extract_bm_period.py` (Re/ARPPU/Số đơn) |

> **TRANSITIONAL (28/06):** per-growth quét MỌI funnel TRỪ `monetization_feature` (B/payment); per-monet phụ trách B (CR) để tránh overlap runtime. **Target:** B + CR về per-growth khi refactor per-monet (session per-monet) → khi đó strip CR khỏi `per-monet-analyzer`, chuyển sang Revenue Quality (ARPPU/LTV/offer/pricing).
>
> **Mode LOẠI khỏi fan-out** (execution/decision/design, sub-agent KHÔNG chạy): per-growth Mode 3 (Flow Design) + Mode 4 (Segmentation); per-monet Mode 1 (Sale Planning) + Mode 3 (A/B Design) + Mode 4 (Pricing Review). Push/banner/email + Channel Health = `per-iam-specialist` (executor, KHÔNG ở fan-out này). Các mode này chỉ chạy khi specialist được gọi standalone.

---

## Contract chung (cả 2 analyzer)

| Field | Bắt buộc | Nguồn | Ghi chú |
|-------|:--------:|-------|---------|
| `market(s)` | ✅ | args → ASK | Mỗi market 1 đơn vị (hoặc list, analyzer tách trong output) |
| `platform` | ✅ | args → ASK | iOS / Android / cả hai |
| `period` | ✅ | args → ASK | Tháng/tuần/range |
| `period_pop` | ✅ | tự tính | Liền kỳ cùng độ dài (CLAUDE.md mandatory) |
| `period_yoy` | ⬜ | tự tính | Cùng kỳ năm trước — **N/A tới ~2027** (data từ 2026); điền khi đủ baseline |
| `data_paths` | ✅ | scan | Theo Data Registry; analyzer tự glob nếu thiếu |
| `actions_log` | ✅ | KB actions | Để phân biệt anomaly chủ đích (sale/app update) vs cần điều tra |
| `kb_context` | ✅ | KB strategy/product/insights | Positioning, pricing, seasonal, lifecycle-stages |
| `flagged_metrics` | ⬜ | args | Metric Performance Leader flag → analyzer focus; thiếu → phân tích tổng |

### Field riêng theo domain

| Analyzer | Field thêm | Nguồn |
|---|---|---|
| per-growth | `aha_definition` (Submit≥3); `funnel_registry = config/ga4_funnels.json`; `retention_csv_path`; `lifecycle_stages` | KB `lifecycle-stages.md` + `event-tracking.md` → SKILL |
| per-monet | `ga4_funnel_id = monetization_feature`; `pricing_context` | config → KB `packages-pricing.md` |

**Fail-safe:** field `✅` không auto-resolve + user skip → KHÔNG dispatch, ghi "Thiếu [field] từ [nguồn] — cần Sếp cấp". KHÔNG đoán bừa (vi phạm no-input-bias). Workflow JS assert lại market/platform/period (defense-in-depth).

---

## Output schema — Stage 1 (DỮ LIỆU trả về, KHÔNG report)

> Workflow cấp schema này trong prompt task. Mọi bảng số có cột PoP (+ YoY khi có).

### `per-growth-analyzer` (Funnel Health + Retention & Churn)
```
{
  market, platform, period,
  funnels: [{                                  // mỗi funnel trong registry TRỪ monetization_feature
    funnel_id, funnel_name,
    table: [{ step, users, step_cr, anchor_cr, pop_pct, yoy_pct, flag }],
    bottlenecks: [{ step, drop_pct, note }]
  }],
  activation: { activated_new_user, activation_rate, aha_definition(Submit≥3), pop_pct, yoy_pct },
  retention: {
    curve: [{ cohort, r1, r7, r30, pop_pct, yoy_pct, trend_daily(↗/↘/→), note }],   // Product Performance Metrics, KHÔNG BM Returning
    correlation: [{ feature, usage_delta_pop, direction_vs_retention, note }],       // quét hết feature, data-driven, correlation≠causation
    engagement: { session_freq_per_user_week, daily_active, decay_note, pop_pct, yoy_pct }
  },
  churn: { rate, pop_pct, source(GA4 Adr / ASC iOS), voluntary_note, note },
  hypotheses: [{ hypothesis, evidence, confidence, test }],
  recommendations: [{ priority, action, target_metric, guardrail, timeline }],       // CHỈ khi yêu cầu "đề xuất"; mặc định []
  caveats: [string]
}
```

### `per-monet-analyzer` (CR Audit — transitional giữ payment funnel B)
```
{
  market, platform, period,
  paywall_funnel: [{ step, users, step_cr, anchor_cr, breakdown(type|platform|market), pop_pct, yoy_pct }],  // PaywallScr_Show→Buy_Click→PreOrder→Order→purchased
  cr_core: { cr_funnel, cr_financial, note },     // cr_funnel = purchased/PaywallScr_Show (GA4); cr_financial = Số đơn/paywall_shown (BM)
  revenue: { re, arppu, so_don, pop_pct, yoy_pct },
  offer_findings: [{ dimension(paywall_type|ab_variant|sale_type), finding }],
  hypotheses: [{ hypothesis, evidence, confidence, test }],
  recommendations: [{ priority, action, target_metric, timeline }],
  caveats: [string]   // vd "trial start rate N/A — chưa có trial_start"
}
```

---

## Output schema — Stage 2 `performance-leader-synthesizer`

> Đọc `references/performance-scorecard.md` (rubric + quy tắc chấm-khi-thiếu-data) + `references/cross-domain-framework.md` (signal-to-action + trade-off). NHẬN output 2 analyzer làm input. KHÔNG re-fanout.
> Nguồn cấp dimension: Funnel/Activation + Retention&Churn + Conversion(CR) từ `per-growth` (CR transitional từ `per-monet`); Revenue Quality từ `per-monet`. (Rebalance trọng số — O3, session per-monet.)

```
{
  scorecard: {
    dimensions: [{ name, score, max, available_max, tier, note }],   // available_max < max khi thiếu data (quy tắc chấm-khi-thiếu-data)
    total, total_max, tier, confidence                                // confidence: "Full" | "Partial (thiếu …)"
  },
  cross_domain_signals: [{ direction(A|B|C|D), signal, action, guardrail, priority }],
  trade_offs: [{ pattern, diagnosis, evidence }],                     // push↔paywall, sale↔sustainability, early-paywall↔retention…
  synthesis_summary: string,
  caveats: [string]
}
```

---

## Fail-loud (workflow trả `status`)

- `status: 'ok'` → đủ analyzer trả data → synthesizer + leader synthesize bình thường.
- `status: 'partial'` → chỉ synthesize domain có data; ghi `failed_agents` + nguyên nhân. KHÔNG fabricate phần null. Scorecard dùng quy tắc chấm-khi-thiếu-data.
- `status: 'failed'` → KHÔNG chấm scorecard từ data rỗng. Báo cause (session/usage limit, terminal error, data gap) + retry/escalate.

---

## Nợ kỹ thuật

- `knowledge-base/strategy/lifecycle-stages.md` — ✅ ĐÃ TẠO (28/06, seed bởi per-growth). Threshold stage còn `[validate]` qua cohort → tới khi xác nhận, analyzer ghi "segment = cohort/market proxy".
- `knowledge-base/product/noti-system.md` — CHƯA tồn tại (per-iam executor trỏ tới; per-iam dùng `noti-system.md` thay). Xử lý ở session per-iam.
- **Payment funnel B / CR** — transitional ở per-monet; chuyển sang per-growth + rebalance scorecard (O3) ở session per-monet.
