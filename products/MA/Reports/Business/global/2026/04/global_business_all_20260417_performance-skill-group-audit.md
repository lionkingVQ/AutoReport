# Performance Skill Group — Integration Audit

| | |
|---|---|
| **Report Date** | 17/04/2026 |
| **Period** | Snapshot state — không period cụ thể (audit cấu trúc skill system) |
| **Nguồn dữ liệu** | `.claude/skills/performance-leader/`, `per-funnel-specialist/`, `per-iam-specialist/`, `per-monet-specialist/`, `leader-mkt/`, `ua-leader/`, `knowledge-base/` |
| **Phân tích bởi** | Claude Code (audit session) |
| **Yêu cầu bởi** | Leader MKT - LuongTD |
| **Scope** | (1) Performance group thiếu gì để link với toàn bộ skill system; (2) Performance đã đủ để `leader-mkt` route xuống và có kết quả chưa |

---

## 1. Executive Summary

| Câu hỏi | Kết luận | Mức độ |
|---------|---------|--------|
| Orchestration flow (leader-mkt → performance-leader → 3 specialists → the-evil → em-thu-ky) có đầy đủ không? | **ĐỦ**. Routing contract rõ, handoff format chuẩn hoá (CROSS-DOMAIN INSIGHT, PUSHBACK, PERFORMANCE HYPOTHESIS). | ✅ Verified |
| Performance group chạy ra được **báo cáo có structure** chưa? | **ĐƯỢC**. Scorecard 100 điểm, 4 mode, 2-layer output chuẩn. | ✅ Verified |
| Performance group chạy ra được **action execute ngay** chưa? | **CHƯA**. 3 blocker cứng: thiếu `lifecycle-stages.md`, thiếu `noti-frequency-rules.md`, GA4 tracking gap. | ⚠️ Blocker |
| Performance group link đầy đủ với skill khác chưa? | **CHƯA**. 4 skill downstream (brand-auditor, copywriter, em-thu-ky, researcher) chưa có hook cụ thể cho Performance. | ⚠️ Gap |

**Cross-domain alert:** Cấu trúc skill đã chuẩn, nhưng **dependency KB** (files bị reference nhưng chưa tồn tại) khiến specialists không thể output action cụ thể — chỉ ra được framework/hypothesis.

**Top actions:**
**Sản phẩm:** Mazii (MA)
1. **P0** — Tạo `knowledge-base/strategy/lifecycle-stages.md` (run per-funnel-specialist Mode 3 qua data thật) + `knowledge-base/product/noti-frequency-rules.md` (draft từ `noti-system.md` + industry standard).
2. **P0** — Handoff tech team implement 5 GA4 events (`paywall_cta_tap`, `purchase_complete`, `trial_start`, `aha_event_fired`, push `opened/dismissed` per type).
3. **P1** — Thêm per-iam + per-monet vào Compliance Gate của `brand-auditor`; bổ sung hook Performance trong `copywriter`, `em-thu-ky`, `researcher`.

---

## 2. Kiến trúc hiện tại

### 2.1 Skill structure

```
leader-mkt (entry point, phân rã Business Metrics)
    │
    ├─ ua-leader ──────────── (UA/acquisition)
    │   ├─ ua-aso-specialist
    │   └─ ua-paid-ads-specialist
    │
    └─ performance-leader ─── (post-install) ← SCOPE AUDIT
        ├─ per-funnel-specialist    (Growth — funnel + flow + lifecycle def)
        ├─ per-iam-specialist       (In-App MKT — messaging + retention)
        └─ per-monet-specialist     (Monetization — offer + paywall + pricing)

Quality gate: the-evil
Memory/KB: em-thu-ky
Visual: visualizer
Copy: copywriter
Brand gate: brand-auditor
Research: researcher
```

### 2.2 Routing contract từ leader-mkt

`leader-mkt` route xuống `performance-leader` khi phát hiện thay đổi ở các metrics sau (theo `leader-mkt/SKILL.md` + reference `business-metrics-analytic-v2.md`):

| Metric category | Trigger | Route đến |
|-----------------|---------|-----------|
| CR (CR_Tổng, CR_NU, CR_FO) | CR thay đổi | performance-leader |
| ARPU, ARPPU | ARPPU thay đổi | performance-leader |
| Số đơn | Số đơn không match User × CR | performance-leader |
| User Active, User Paid | Active/Paid funnel drop | performance-leader |
| Re (IAP + Mobile) | Re giảm mà spend ổn | performance-leader |
| paywall_shown (nếu có) | Paywall reach/quality | performance-leader |
| ME Ads Non-Install — Retargeting | Retargeting attribution | performance-leader |

Routing này **đầy đủ ở cấp độ cấu trúc**. Không thiếu metric nào trong BM không được route.

### 2.3 Performance Leader 4 mode

| Mode | Mục đích | Trigger |
|------|---------|---------|
| 1 — Performance Health Review | Scorecard 100 điểm (5 dimensions) | leader-mkt route xuống, hoặc user hỏi "tình hình performance" |
| 2 — Cross-Domain Analysis | Trade-off detection, bidirectional insight | Phát hiện 2+ domain cùng chiều thay đổi |
| 3 — Hypothesis Engine | Test cross-domain hypotheses | User/Sếp đặt giả thuyết |

---

## 3. Gap analysis — 5 gap chặn kết quả

### Gap 1 — KB files bị reference nhưng CHƯA TỒN TẠI (P0 blocker)

| File bị reference | Reference bởi | Vai trò | Trạng thái |
|-------------------|---------------|---------|-----------|
| `knowledge-base/strategy/lifecycle-stages.md` | per-funnel Mode 3 (produce), per-iam (consume segment), per-monet (target segment) | Single source of truth cho segment New/Activated/Engaged/Lapsed/Subscriber/Churned + aha moment | ❌ Không tồn tại |
| `knowledge-base/product/noti-frequency-rules.md` | per-iam Mode 1/2/3 (reference 4 lần) | Priority queue, daily cap, suppression rule | ❌ Không tồn tại |
| `knowledge-base/performance/` folder | per-funnel Bước 0.3 (event tracking map, funnel data, flow snapshot) | Artifacts store cho funnel analysis | ❌ Không tồn tại |

**Tác động:**
- per-iam plan calendar sẽ ghi "Segment: Activated + Engaged" nhưng không có định nghĩa measurable → team execute không biết ai là "Activated".
- per-iam Mode 1 không có daily cap reference → ghi "max 1-2 noti/ngày (thường), 3 (sale)" nhưng rule này hardcode trong SKILL.md, không có suppression rule per noti type.
- per-monet Mode 1 brief segment cho per-iam → per-iam không match được vì định nghĩa không tồn tại.

### Gap 2 — References folder trống cho 2 specialists (P1)

| Skill | Có `references/`? | Thiếu gì |
|-------|-------------------|---------|
| `performance-leader` | ✅ (2 files: cross-domain-framework, performance-scorecard) | Thiếu attribution + trade-off playbook (xem Gap 3) |
| `per-funnel-specialist` | ❌ Không có | Funnel benchmark (D1/D7/D30 per subscription app category), aha moment identification playbook, flow design patterns (onboarding/permission/checkout best practice) |
| `per-iam-specialist` | ❌ Không có | Push psychology (open rate benchmark per category), retention curve benchmark, engagement decay detection framework, opt-out trigger patterns |
| `per-monet-specialist` | ✅ (3 files: pricing-psychology, sale-promotion-framework, subscription-metrics) | Đủ |

**Tác động:**
- per-funnel/per-iam không có benchmark → không đánh giá được "D7 = 15% là tốt hay xấu", "push open rate 8% là fatigue hay bình thường".
- Output hypothesis thiếu reference industry → confidence tối đa chỉ ⚠️ Assumption theo CLAUDE.md rule.

### Gap 3 — Performance Leader thiếu reference vs UA Leader (P2)

So sánh references folder:

| UA Leader (4 files) | Performance Leader (2 files) | Gap |
|---------------------|-----------------------------|-----|
| `attribution-model.md` | — | Thiếu **cross-domain attribution** — khi Re tăng sau khi vừa fix onboarding + vừa chạy sale, ai "ăn công"? |
| `cannibalization-detection.md` | — | Thiếu **trade-off detection playbook** — detect push đè CR paywall, sale hút churned users, paywall sớm kill D7 |
| `cross-channel-framework.md` | `cross-domain-framework.md` | ✅ Tương đương |
| `ua-health-scorecard.md` | `performance-scorecard.md` | ✅ Tương đương |

**Tác động:** Mode 2 (Cross-Domain Analysis) và Mode 3 (Hypothesis Engine) không có framework chuẩn để:
- Attribute % impact per domain khi 2+ domain cùng move
- Detect trade-off pattern chuẩn hoá (hiện chỉ có 4 pattern inline trong SKILL.md)

### Gap 4 — Downstream skills không biết Performance (P1)

| Downstream skill | Gap | Tác động |
|------------------|-----|---------|
| `brand-auditor` | Compliance Gate list chỉ có (social-media-specialist, ua-aso-specialist, ua-paid-ads-specialist, visualizer, em-thu-ky) — **thiếu per-iam + per-monet** | Push/banner/paywall copy không qua brand gate → voice có thể drift |
| `copywriter` | Description không mention brief format từ per-iam (push/banner) hoặc per-monet (paywall/offer) | Khi per-iam/per-monet gửi brief, copywriter không trigger đúng mode |
| `em-thu-ky` | Không có template cho Performance artifacts | Hypothesis lifecycle (PROPOSED→APPROVED→RUNNING→CONCLUDED), lifecycle-stages.md, A/B test results, cross-domain insights → không có format chuẩn để ghi KB |
| `researcher` | per-funnel/per-monet không explicit gọi researcher | Khi hypothesis cần user behavior research (vì sao user không hit aha moment?) → không ai invoke research |

### Gap 5 — GA4 tracking gap (data gap, không phải skill gap)

Tất cả 3 specialists đều note ghi gap:

| Event | Owner | Priority | Blocker gì nếu thiếu |
|-------|-------|----------|---------------------|
| `paywall_cta_tap` | per-monet | P0 | CR paywall chỉ proxy (Số đơn/paywall_shown), không đo tap→purchase |
| `purchase_complete` | per-monet | P0 | CR chính xác không tính được; dùng BusMetrics proxy |
| `trial_start` | per-monet | P1 | Không đo trial conversion funnel |
| `aha_event_fired` (custom per candidate event) | per-funnel | P0 | Không confirm được aha moment → lifecycle Activated không define measurable |
| Push `opened`/`dismissed` per type | per-iam | P1 | Không breakdown open rate per noti type → không biết noti nào fatigue |

**Ghi chú:** Đây không phải gap skill system — đây là **infrastructure/tracking gap** cần handoff dev. Nhưng blocker song song với Gap 1.

---

## 4. Đánh giá khả năng route và output kết quả

### 4.1 Matrix — leader-mkt route scenarios

| Scenario | Route có work? | Output có action execute? | Lý do |
|----------|----------------|--------------------------|-------|
| "CR giảm" → performance-leader Mode 1 → per-monet Mode 2 | ✅ Route work | ⚠️ Action có hypothesis + tracking recommendation, **không có A/B test concrete** vì tracking gap | per-monet Mode 2 ghi "P0 tracking chưa có → CR proxy" |
| "Transfer giảm mà User ổn" → performance-leader → per-monet + per-funnel | ✅ Route work | ⚠️ Như trên + không target được segment cụ thể | Thiếu lifecycle-stages.md |
| "User Active giảm" → performance-leader → per-funnel Mode 1 | ✅ Route work | ⚠️ Funnel decomposition ra được, **aha moment không measurable** | Thiếu aha_event_fired |
| "Retention D7 giảm" → performance-leader → per-iam Mode 3 | ✅ Route work | ⚠️ Hypothesis có, **calendar action chưa có suppression rule chuẩn** | Thiếu noti-frequency-rules.md |
| "Sale camp T3" → performance-leader → per-monet Mode 1 → per-iam Mode 2 | ✅ Route work | ⚠️ Brief gửi được, **per-iam target segment generic** | Thiếu lifecycle-stages.md |
| "A/B test paywall" → per-monet Mode 3 | ✅ Trực tiếp | ⚠️ Test design được, **primary metric proxy** | Thiếu purchase_complete event |
| Hypothesis cross-domain (Mode 3) | ✅ Route work | ⚠️ Block A-B-C output được, **confidence cap ⚠️ Assumption** | Thiếu industry benchmark references |

**Kết luận 4.1:** Mọi route từ leader-mkt đều work ở cấu trúc. Output **luôn ra được framework + hypothesis + recommendation**, nhưng **action execute level** bị cap ở mức generic do 3 blocker KB + tracking.

### 4.2 Cái gì chạy ngay được (không cần fix gap)

| Mode/Scenario | Có thể run ngay | Lý do |
|---------------|-----------------|-------|
| Performance Scorecard Mode 1 | ✅ | Dùng BM data + PoP/YoY, không cần lifecycle segment |
| per-monet Mode 4 — Pricing Review | ✅ | `packages-pricing.md` + `pricing-psychology.md` đủ |
| per-monet Mode 1 — Sale Planning (nhưng target "All free users") | ⚠️ Partial | Target coarse, không fine-grained |
| per-funnel Mode 1 — Funnel Analysis (dùng BM proxy) | ⚠️ Partial | Funnel 3-step proxy (Install → User Active → Số đơn), không có aha step |
| Cross-Domain Analysis Mode 2 (directional only, không quantify) | ⚠️ Partial | Detect pattern được, không attribute % |

### 4.3 Cái gì CHƯA chạy được

- per-funnel Mode 3 — Segmentation Framework (blocker aha_event + session data breakdown)
- per-iam Mode 1/2 — Calendar đầy đủ (blocker noti-frequency-rules.md + segment definition)
- per-iam Mode 3 — Retention Analysis deep (blocker push event breakdown per type)
- per-monet Mode 3 — A/B Test với primary metric chính xác (blocker purchase_complete)
- Hypothesis Engine với confidence ≥ 🟡 Likely (blocker industry benchmark)

---

## 5. Action Plan — Fix gap theo thứ tự

### Phase 1 — P0 (tuần này)

| # | Action | Owner | Effort | Unblock |
|---|--------|-------|--------|---------|
| 1 | Run `per-funnel-specialist` Mode 3 qua data hiện có → tạo `knowledge-base/strategy/lifecycle-stages.md` với best-effort aha moment candidate + size estimate từ BM | Performance Leader + Growth | M (1-2 ngày) | per-iam/per-monet target segment |
| 2 | Draft `knowledge-base/product/noti-frequency-rules.md` từ `noti-system.md` + industry standard (daily cap, suppression per sale/ngày thường, priority queue) | per-iam-specialist | S (0.5 ngày) | per-iam Mode 1/2 calendar |
| 3 | Handoff tech team implement 5 GA4 events (spec trong per-monet SKILL.md "Tracking Setup" section) | Sếp → Dev | L (sprint) | Mọi CR/aha analysis chính xác |
| 4 | Tạo folder `knowledge-base/performance/` + seed file `event-tracking-map.md` | em-thu-ky | S | per-funnel Bước 0.3 |

### Phase 2 — P1 (tuần tới)

| # | Action | Owner | Effort |
|---|--------|-------|--------|
| 5 | Thêm per-iam + per-monet vào `brand-auditor` Compliance Gate list (Mode C description + trigger keywords) | skill-creator / Leader MKT | S |
| 6 | Thêm section "Nhận brief từ per-iam/per-monet/per-funnel" vào `copywriter` SKILL.md với format reference | skill-creator | S |
| 7 | Thêm templates vào `em-thu-ky`: hypothesis-lifecycle.md, lifecycle-stages.md template, A/B-test-result.md, cross-domain-insight.md | em-thu-ky | M |
| 8 | Thêm trigger "per-funnel/per-monet request user behavior research" vào `researcher` description | skill-creator | S |
| 9 | Tạo `per-funnel-specialist/references/` + `per-iam-specialist/references/` — benchmark, framework | Leader MKT + Growth + per-iam | M (2-3 ngày) |

### Phase 3 — P2 (tháng sau)

| # | Action | Owner | Effort |
|---|--------|-------|--------|
| 10 | Tạo `performance-leader/references/attribution-model.md` (cross-domain attribution) | Performance Leader | M |
| 11 | Tạo `performance-leader/references/trade-off-detection.md` (playbook chuẩn cho push × paywall, sale × churn, paywall timing × retention) | Performance Leader | M |
| 12 | Validate lifecycle-stages.md với A/B test + cohort analysis → update confidence | per-funnel | L |

---

## 6. Câu hỏi cần xác nhận

1. **Ưu tiên Phase 1:** Anh muốn em fix trước `lifecycle-stages.md` (cần run per-funnel Mode 3 qua data) hay `noti-frequency-rules.md` (em draft được ngay)?
2. **GA4 tracking:** Handoff dev có kênh riêng (Jira/Notion) không, hay em ghi spec trong KB rồi anh forward?
3. **Scope audit mở rộng:** Có cần audit tương tự cho UA group và Social group không, hay chỉ Performance lần này?

---

## 7. Data Gaps (chỉ thứ không có trong project)

| Gap | Nguyên nhân | Workaround hiện tại |
|-----|-------------|---------------------|
| GA4 events: `paywall_cta_tap`, `purchase_complete`, `trial_start`, `aha_event_fired`, push `opened/dismissed` per type | Chưa implement tracking | CR proxy = Số đơn/paywall_shown; aha_event = session_count proxy |
| Industry benchmark per subscription app category (D1/D7/D30, push open rate, CR paywall) | Chưa có reference file | Ước lượng từ `per-monet-specialist/references/subscription-metrics.md` (partial) |
| Push event breakdown per noti type | GA4 chưa tag noti_type | per-iam Mode 3 chỉ phân tích tổng, không breakdown |

---

*Report này là snapshot cấu trúc skill system tại thời điểm 17/04/2026. Skill system đang evolve — re-audit khi có thêm skill mới hoặc sau khi fix Phase 1.*
