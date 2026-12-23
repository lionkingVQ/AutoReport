# Input Contracts — growth-strategist fan-out (Stage 1 analyzer)

> Reference cho `growth-strategist` khi chạy Input Readiness Gate trước khi dispatch `.claude/workflows/growth-fanout.js`. Single source of truth: (a) "input đủ là gì" để `growth-analyzer` KHÔNG phải hỏi user, (b) **output schema** analyzer trả về (`GROWTH_DIAG_SCHEMA`). Cùng schema được `leader-mkt-fanout` (nhánh Performance) tái dùng.
>
> **Kiến trúc (redesign 29/06):** gom hệ Performance về **1 skill** `growth-strategist`. Stage 1 = **1 analyzer** `growth-analyzer` (fan-out per market × platform). **KHÔNG có Stage 2 synthesizer agent** — vòng điều phối (SKILL main loop) tự tổng hợp cross-market + AskUserQuestion (needs_confirmation) + đề xuất + report.

---

## Cách dùng (Input Readiness Gate — chạy ở main loop)

```
1. Phân tích đề bài → scope (market(s) × platform × period) + metric bị flag (nếu có)
2. Mỗi required field: check args (leader route) → KB → scan Raw Data → (cuối) AskUserQuestion
3. Field auto-resolve (period_pop tự tính, period_yoy cho BM, data_paths glob, actions_log đọc KB) → tự điền, KHÔNG hỏi
4. Đủ required → build scope → **check CSV Raw Data đã phủ window chưa; thiếu → call skill `extractor` với {source, scope, window} (chạy ở main loop, TRƯỚC fan-out) → land Raw Data → đọc lại từ CSV; extractor vẫn không tới window → AskUserQuestion (chờ / phân tích phần có)** → dispatch growth-fanout.js
5. Field cứng (market/platform/period) không resolve + user không cấp → KHÔNG dispatch, ghi blocker
```

**Quy ước "Nguồn":** `args` (leader route) · `KB` · `scan` (glob Raw Data/**) · `ASK` (AskUserQuestion nếu 3 nguồn trên miss).

## Contract field

| Field | Bắt buộc | Nguồn | Ghi chú |
|-------|:--------:|-------|---------|
| `market(s)` | ✅ | args → ASK | Mỗi market × platform = 1 đơn vị fan-out |
| `platform` | ✅ | args → ASK | ios / android / cả hai (cả hai → tách 2 đơn vị) |
| `period` | ✅ | args → ASK | Tháng/tuần/range |
| `period_pop` | ✅ | tự tính | Liền kỳ cùng độ dài |
| `period_yoy` | ⬜ | tự tính | Chỉ cho BM (CR_business + ARPPU). Funnel/paywall/retention/churn-app/aha = N/A tới ~2027 |
| `data_paths` | ✅ | scan | Theo Data Registry; analyzer tự glob nếu thiếu |
| `actions_log` | ✅ | KB actions | Phân biệt anomaly chủ đích (sale/app update/IAM campaign) vs cần điều tra |
| `kb_context` | ✅ | KB | lifecycle-stages, packages-pricing, noti-system, positioning |
| `flagged_metrics` | ⬜ | args | Metric Leader flag (vd CR↓) → analyzer focus; thiếu → quét cả 4 Bắc Đẩu |

**Fail-safe:** field ✅ không auto-resolve + user skip → KHÔNG dispatch, ghi "Thiếu [field] từ [nguồn]". Workflow JS assert lại market/platform/period (defense-in-depth).

---

## Output schema — `GROWTH_DIAG_SCHEMA` (DỮ LIỆU trả về, KHÔNG report)

> Workflow cấp schema này trong prompt task. Mọi bảng số có cột PoP (+ YoY khi có). No-bias.

```
{
  market, platform, period,
  north_star: {
    cr:        { outcome_business, source, pop_pct, yoy_pct, behavioral_buyclick, trend_daily, direction, note },
    arppu:     { value, source(BM), pop_pct, yoy_pct, direction, package_mix_status(PENDING), note },
    retention: { r1, r7, r30, source, pop_pct, yoy_pct(N/A), trend_daily, direction, note },
    churn_app: { rate, source(app_remove Adr | proxy iOS), pop_pct, trend_daily, direction, note }
  },
  funnels: [{ funnel_id, funnel_name,
    table: [{ step, users, step_cr, anchor_cr, pop_pct, yoy_pct, flag }],
    bottlenecks: [{ step, drop_pct, note }] }],            // funnel role onboarding + payment (registry)
  aha: { definition, rate, pop_pct, trend_daily, note },
  paywall_mix: [{ type, shows, share_pct, share_delta_pop, intent_cr, intent_cr_delta_pop, note }],
  cr_decomposition: { volume_control: { active_user_delta_pop, classification(rate_drop|volume_drop|mixed) }, mix_effect, rate_effect, interaction, summary },   // volume-control TRƯỚC; shift-share trên CR-ý-định
  arppu_decomposition: { status(PENDING|done), mix_effect, rate_effect, note },
  iam_activity: [{ channel(banner|noti|popup), name, sale_type, type, shows, clicks, new_in_period(bool), note }],
  app_health: [{ metric(crash|anr|rating|refund), value, pop_pct, verified(bool), note }],  // chỉ khi Retention↓/Churn↑
  correlation: [{ feature, usage_delta_pop, direction_vs_retention, direction_vs_cr, note }], // quét hết + ĐƯA paywall-type-share vào tập biến (tỉ trọng feature gated × retention). correlation≠causation
  hypotheses: [{ metric(CR|ARPPU|Retention|Churn), hypothesis, evidence, decomposition(mix|rate), observable_cause(found:[..]|none), confidence, test }],
  needs_confirmation: [{ metric, observed_shift, candidate_cause, question }],   // dịch tỉ trọng KHÔNG có nguyên nhân quan sát được
  recommendations: [{ priority(P0|P1|P2), action, target_metric, guardrail, timeline }],  // candidate; vòng điều phối finalize
  caveats: [string]
}
```

---

## Fail-loud (workflow trả `status`)
- `ok` → đủ analyzer trả data → vòng điều phối tổng hợp + AskUserQuestion + report.
- `partial` → chỉ tổng hợp scope có data; ghi `failed_units` + nguyên nhân. KHÔNG fabricate phần null.
- `failed` → KHÔNG tổng hợp từ data rỗng. Báo cause (session/usage limit, terminal error, data gap) + retry/escalate.

## Nợ kỹ thuật (BLOCKER cho G6 live-verify — đọc trước khi chạy)

1. **Event-counts pipeline** — ✅ `ga4_event_counts.py` BUILD + ✅ allowlist `ga4_single_pass_extract.py` ĐÃ FIX (29/06, Codex): single-pass giờ đọc `growth_config.json` → union `app_remove` + IAM (banner/popup/noti) + aha + paywall events vào allowlist (dry-run size=42, additive-only, UQS giữ nguyên); event-counts đánh dấu `__event_absent_from_cache__` (phân biệt event-vắng vs count=0 thật). ⛔ **CÒN LẠI = GAP-FILL** — vòng điều phối (SKILL main loop) **call skill `extractor`** với {source: ga4, scope: events_slim — registry `ga4_events_slim`, window: period+market cần verify} TRƯỚC khi fan-out để populate cache (extractor tự lo ask-first qua bq_query_guard). Analyzer KHÔNG tự re-extract. Trước re-extract, các event growth trả `__event_absent_from_cache__`, analyzer áp Quy tắc 10 (caveat cache-scope, không kết luận 0).
2. **Cache funnel onboarding** — hiện **platform-only, THIẾU cột market** (build trước khi market thêm vào config). ⛔ **BLOCKER:** gap-fill — vòng điều phối (SKILL main loop) **call skill `extractor`** với {source: ga4, scope: funnels — registry `ga4_funnels`, window: market+platform cần verify} TRƯỚC khi fan-out để có market khớp breakdowns (extractor tự lo ask-first qua bq_query_guard). Analyzer KHÔNG tự re-extract.
3. **Churn iOS** — PENDING-tool: `ga4_event_counts.py` chỉ aggregate, không recency per-user. Cần script cohort-inactivity riêng đọc `events_slim` (user_pseudo_id + event_date + first_open). → giao Codex trước khi bật iOS churn.
4. **`package_mix`** — PENDING nguồn nội bộ (transfer không lên store). ARPPU-theo-gói bật khi có nguồn.
5. **Retention CSV** — export tĩnh (phủ ~2026-02 → 2026-03). Period mới cần refresh → vòng điều phối **call skill `extractor`** với {source: ga4, scope: retention daily, window: period} TRƯỚC khi fan-out (extractor land vào Raw Data → đọc lại từ CSV). Period ngoài range → analyzer ghi N/A, không null im lặng. ASC retention/cohort: thử lúc build; 403 → giữ CSV.
6. **Cache coverage** — `events_slim` mới phủ market=TW; funnel cache cửa sổ hẹp. Live-verify đầu tiên nên giới hạn scope có cache (TW) làm smoke-test, hoặc gap-fill qua skill `extractor` (call ở vòng điều phối, TRƯỚC fan-out) cho market×platform cần verify.
