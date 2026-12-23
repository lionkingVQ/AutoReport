# Hypothesis Building Framework — Methodology chuẩn cho phân tích & đề xuất giả thuyết

> **Cập nhật:** 04/2026 | **Nguồn:** Tổng hợp từ Data Analytics methodology (Career Prep framework)
> Framework chuẩn để đặt, đánh giá, và test hypothesis trong mọi domain (Performance, UA, Social, Business).
> Đọc file này khi cần đề xuất hypothesis có cấu trúc, hoặc review hypothesis đã đặt.
>
> File này là framework generic — áp dụng cho mọi skill có nhiệm vụ đặt giả thuyết:
> `performance-leader`, `leader-mkt`, `ua-leader`, `per-funnel-specialist`,
> `per-iam-specialist`, `per-monet-specialist`, `social-media-specialist`.

---

## Cách dùng file này

**Skill dùng file này để TỰ ĐỀ XUẤT hypothesis**, không phải user tự điền.

- **Phần I – Analytical Process:** 6 bước skill phải đi qua từ xác định vấn đề đến đo lường. Đây là process guide.
- **Phần II – Hypothesis Template:** format output skill phải điền đủ field. Skill đọc data → fill template → trả hypothesis đã điền sẵn cho user review.
- **Phần III – MECE Catalog:** danh mục phân rã diagnosis theo domain. Skill chọn bộ phù hợp domain của mình.
- **Phần IV – Quality Rules:** rule validation trước khi output hypothesis.
- **Phần V – User Review Guide:** checklist user dùng để đánh giá hypothesis skill trả về.

---

## Phần I — Analytical Process (6 bước)

Skill BẮT BUỘC đi qua 6 bước này theo thứ tự khi đặt hypothesis:

### Bước 1 — Xác định vấn đề
- Vấn đề cụ thể là gì? (metric nào thay đổi, market nào, kỳ nào)
- Tại sao vấn đề này quan trọng? (link tới business goal)
- Scope: in-scope / out-of-scope rõ ràng
- **Output:** 1 câu problem statement. Ví dụ: *"CR paywall tại JP iOS giảm 15% trong T3/2026 so với T2/2026, kéo theo mất khoảng $Xk revenue."*

### Bước 2 — Thu thập & làm sạch dữ liệu
- Data source: từ đâu (Raw Data path cụ thể)
- Data quality: null/missing, outlier, locale parse (VN thousands separator)
- Cross-check: derived metric tính lại từ raw (<2% sai lệch)
- **Output:** bảng data đã clean, note data gap rõ ràng

### Bước 3 — Descriptive Analysis (tìm pattern)
- Trends: hướng thay đổi theo thời gian
- Patterns: lặp lại theo chu kỳ (weekly, seasonal)
- Anomalies: bất thường (spike, drop >20%)
- **Comparison bắt buộc:** PoP (liền kỳ) + YoY
- **Output:** Descriptive block (xem Phần II)

### Bước 4 — Diagnosis & Hypothesis Building
- Tại sao pattern xảy ra? — phân rã theo MECE (Phần III)
- Đặt hypothesis: với mỗi nhánh MECE có evidence → đề xuất causal mechanism
- **Output:** Hypothesis block đầy đủ format Phần II

### Bước 5 — Strategy, Communicate, Test
- Strategy: action cụ thể để test hypothesis
- Communicate: trình bày cho stakeholder (Sếp/team) ở format hiểu được
- Test design: A/B, holdout, before-after, với guardrail metric
- **Output:** Predictive & Prescriptive block (xem Phần II)

### Bước 6 — Đo lường & Tối ưu
- Measure: thu thập data sau test
- Conclude: CONFIRMED / REJECTED / INCONCLUSIVE
- Feedback loop: update KB `insights/`, cập nhật framework per market nếu có pattern mới
- **Output:** Test result + KB update

---

## Phần II — Hypothesis Template (format chuẩn)

Mọi hypothesis skill đề xuất phải điền đủ 3 block sau:

### Block A — DESCRIPTIVE (mô tả pattern + cơ hội)

```
**Pattern:** [Mô tả pattern với số liệu cụ thể, kỳ cụ thể, market cụ thể]

**Business Opportunity:** [Lượng hóa cơ hội bằng tiền hoặc metric]
- Gap hiện tại: [metric hiện vs baseline/benchmark]
- Uplift nếu close gap: [$ hoặc % revenue/user]
- Thời gian impact: [ngắn hạn/dài hạn]
```

**Ví dụ điền:**
```
Pattern: CR paywall JP iOS giảm từ 8% (T2/2026) → 6.8% (T3/2026), -15% PoP.
         Trùng thời điểm tăng tần suất push D3 từ 1 lên 3 push/user.
         YoY: T3/2025 CR = 7.5% → T3/2026 thấp hơn 9% so với cùng kỳ năm trước.

Business Opportunity:
- Gap: CR hiện 6.8% vs baseline 8% → thiếu 1.2pts
- Uplift nếu close gap: +500 đơn/tháng × $15 ARPPU = +$7.5k/tháng
- Thời gian impact: ngắn hạn (1-2 tuần setup test, thấy kết quả sau 3 tuần)
```

### Block B — DIAGNOSIS (MECE decomposition)

```
**User Problems — phân rã MECE theo [domain]:**

- **[Nhánh 1]:** [Evidence + finding + likely root cause]
- **[Nhánh 2]:** [Evidence + finding + likely root cause]
- **[Nhánh 3]:** [Evidence + finding + likely root cause]
- ...

**Most likely root cause:** [Nhánh N] — [Lý do chọn nhánh này]
```

MECE catalog per domain xem **Phần III**. Skill chọn catalog tương ứng domain mình.

**Ví dụ điền (Performance domain):**
```
User Problems — phân rã MECE theo Performance funnel:

- Funnel upstream (install → active): D1 activation ổn định 45%, không đổi → KHÔNG phải nguyên nhân.
- Retention (D1 → D7): D7 tăng 3pts (pattern hỗ trợ). Không phải drop → KHÔNG phải nguyên nhân.
- Paywall interaction: paywall_shown/user TĂNG 25% (do push D3), nhưng purchase/paywall_shown GIẢM 30% → ĐÂY LÀ NGUỒN.
- Offer/Pricing: không đổi trong kỳ → KHÔNG phải nguyên nhân.
- Segment mix: New user share không đổi → KHÔNG phải nguyên nhân.

Most likely root cause: Paywall interaction. Push D3 tần suất cao đẩy user vào
paywall trước khi user đủ "cam kết" → mass paywall_shown nhưng conversion kém.
```

### Block C — PREDICTIVE & PRESCRIPTIVE (giả thuyết + đề xuất hành động)

```
**If... Then...** hypothesis:

- **For:** [Segment/context cụ thể — ai, ở đâu, khi nào]
- **If we:** [Action cụ thể, có số lượng/ngân sách/timeline]
- **Then:**
  - **Targeted Metrics:** [Metric cần MOVE, với ngưỡng cụ thể]
  - **Hygiene Metrics (guardrail):** [Metric KHÔNG ĐƯỢC giảm, với ngưỡng tối đa]
- **Because:** [Causal mechanism — tại sao action sẽ đạt targeted, không phá hygiene]
- **Which would impact:** [Revenue uplift quantified — $/% trong timeframe]
- **With resources:** [Team × effort × duration]
- **Confidence:** [✅ Verified / 🟡 Likely / ⚠️ Assumption] — theo rule CLAUDE.md
- **Negative cases checked:** [Hit rate X/N — đã kiểm tra kỳ có điều kiện tương tự nhưng effect không xảy ra]
```

**Ví dụ điền:**
```
For: User Engaged 7-14 ngày JP iOS (segment "Decision-window")
If we: Giảm push D3 từ 3 xuống 1 push/user, giữ content & timing, test 3 tuần
Then:
  - Targeted: CR paywall về ≥7.5% (recover 90% gap)
  - Hygiene: D7 retention không giảm >2pts (hiện 42%, không <40%)
              paywall_shown/user không giảm >20%
              ARPPU không thay đổi >5%
Because: Push D3 tần suất cao đẩy user vào paywall trước khi đạt "aha moment".
         Giảm tần suất → user consume value app đủ lâu → CR cao hơn per view.
         Không phá D7 vì D3 không phải critical retention trigger.
Which would impact: +$7.5k/tháng nếu close full gap; +$4k/tháng nếu close 60%
With resources: In-app MKT 2 ngày setup split test; Growth 1 ngày validate segment;
                Data 1 ngày monitor guardrail daily
Confidence: 🟡 Likely — pattern xuất hiện 3/4 kỳ tương tự (T11/2025, T1/2026, T3/2026);
           T12/2025 không xuất hiện vì có Tết seasonal (confounder đã check)
Negative cases checked: Hit rate 3/4 kỳ độc lập, T12 confounded không tính
```

---

## Phần III — MECE Catalog per Domain

Skill chọn catalog tương ứng domain của mình. MECE phải **Mutually Exclusive** (không overlap) + **Collectively Exhaustive** (đủ bao phủ).

### Performance (post-install funnel)
- Funnel upstream (install → active)
- Retention (D1 / D7 / D30)
- Paywall interaction (paywall_shown, flow tới paywall, timing)
- Offer/Pricing
- Segment mix (New / Returning / Engaged / Power)

### UA (acquisition)
- Ad spend & budget allocation
- Targeting & audience
- Creative & copy
- Bid & auction dynamics
- Placement & channel
- Seasonality / external (competitor, platform algo)

### Social Media (content performance)
- Pillar (Fun / Useful / Engage / Campaign / Sale / Product)
- Topic (chủ đề cụ thể trong Pillar)
- Angle (góc tiếp cận)
- Format (carousel / video / image / text)
- Timing (ngày, giờ, tần suất)
- Platform algo (reach, engagement mechanic)

### Business Metric (revenue decomposition)
- User volume (New User / Returning User / FO)
- Monetization intensity (CR × ARPPU)
- Cost (ME Ads / ME Non-Install / Operating)
- Product/Offer mix
- Market/Channel mix

### ASO
- Metadata (title, subtitle, keyword, description)
- Visual (icon, screenshot, preview video)
- Ratings & reviews
- Traffic source (Search / Browse / Referrer)
- Localization

### Monetization
- Offer (sale %, trial, bundle)
- Pricing/Packaging (tier, duration)
- Paywall UI/UX (layout, copy, CTA)
- Timing (when to show)
- Segment targeting (who sees what)

**Nguyên tắc chọn MECE:**
- Check overlap: 1 evidence chỉ fit đúng 1 nhánh (nếu fit 2 → gộp hoặc chia lại)
- Check exhaustive: có nhánh nào cover không? Nếu có "other" lớn → thiếu nhánh
- Cross-domain: nếu hypothesis liên quan 2 domain → phân rã theo DOMAIN trước, rồi mỗi domain dùng catalog riêng

---

## Phần IV — Quality Rules (validation trước output)

Skill BẮT BUỘC self-check trước khi trả hypothesis cho user:

### Rule 1 — Descriptive phải có cả PoP và YoY
Thiếu 1 trong 2 = chưa đủ context. PoP = momentum gần, YoY = loại seasonality.

### Rule 2 — Business Opportunity phải quantified
Không chấp nhận "sẽ tăng revenue đáng kể" — phải có số `$X/tháng` hoặc `+X pts`.

### Rule 3 — MECE phải pass cả 2 check
- Mutually Exclusive: mỗi evidence chỉ fit 1 nhánh
- Collectively Exhaustive: tất cả nhánh liệt kê cover đủ vấn đề (không có "other" lớn)

### Rule 4 — Targeted vs Hygiene tách rõ
- Targeted = metric muốn MOVE (đo hypothesis đúng hay sai)
- Hygiene = metric không được giảm (đo không phá domain khác)
- **Không được dùng cùng 1 metric cho cả 2 vai trò.**

### Rule 5 — Because phải là causal mechanism, không phải mô tả
❌ "Because CR sẽ tăng nếu giảm push" — đây là restate, không phải mechanism.
✅ "Because push D3 đẩy user vào paywall trước aha moment → giảm tần suất cho user consume value → CR cao hơn per view."

### Rule 6 — Confidence theo CLAUDE.md
- **✅ Verified:** data verify + negative cases checked (hit rate ≥75% trên ≥4 kỳ) + no confounder
- **🟡 Likely:** hit rate ≥60% trên ≥3 kỳ, hoặc high hit rate 2 kỳ
- **⚠️ Assumption:** không đủ evidence, hit rate <60% hoặc ≤2 kỳ hoặc confounder chưa resolve

**Anti-confirmation-bias:** đếm `X/N` — cả positive cases và negative cases.

### Rule 7 — Resources phải realistic
- Team: skill nào thực thi (không ghi "cần hire", skill phải thuộc team hiện có)
- Effort: ngày/người-ngày cụ thể
- Duration: thời gian test tối thiểu đủ statistical significance

---

## Phần V — User Review Checklist

User dùng checklist sau để đánh giá hypothesis skill trả về:

### Checklist cơ bản (5 câu)
1. **Pattern có cụ thể không?** — Có số liệu + market + kỳ + so sánh (PoP/YoY)?
2. **Opportunity có lượng hóa?** — Có $ hoặc % cụ thể, không mơ hồ?
3. **MECE có pass?** — Phân rã đủ các nhánh tiềm năng, không chồng chéo?
4. **If → Then có testable?** — Action đủ cụ thể để làm, metric đủ cụ thể để đo?
5. **Because có mechanism?** — Giải thích được "tại sao" action dẫn tới result, không chỉ restate?

### Red flag — hypothesis kém
- 🚩 Pattern chung chung ("CR giảm") không có số liệu + timeframe
- 🚩 Opportunity không có $/% ("sẽ cải thiện revenue")
- 🚩 MECE có nhánh "other" >20% (thiếu phân rã)
- 🚩 Targeted và Hygiene trùng metric (không biết thắng/thua)
- 🚩 Because = restate hypothesis ("giảm push thì CR tăng vì push ít hơn")
- 🚩 Confidence cao nhưng chỉ 1-2 kỳ data
- 🚩 Không có Negative cases checked / Confounders

### Green flag — hypothesis tốt
- ✅ Pattern có 3 dimension: metric + timeframe + comparison
- ✅ Opportunity có range ($X best case, $Y realistic, $Z worst)
- ✅ MECE có 4-6 nhánh, "other" <10%
- ✅ Guardrail có ≥2 metric khác nhau
- ✅ Because có cơ chế giải thích + tham chiếu insight/framework hiện có
- ✅ Confidence match evidence level
- ✅ Có Negative cases + Confounders rõ

---

## Phần VI — Tích hợp với format hypothesis hiện có

Các skill đang có format hypothesis riêng → **không thay mới, chỉ bổ sung field còn thiếu**:

| Skill | Format hiện có | Field cần thêm (theo framework này) |
|-------|---------------|-------------------------------------|
| `leader-mkt` `[HYPOTHESIS]` | Observation, Logic, Confounders, Confidence | Business Opportunity, MECE diagnosis, For, Which would impact, With resources, Targeted vs Hygiene |
| `ua-leader` `[HYPOTHESIS]` | Tương tự leader-mkt | Tương tự |
| `performance-leader` `[PERFORMANCE HYPOTHESIS]` | Observation, Logic, Test design, Guardrail, Confidence | Business Opportunity, For, Which would impact, With resources, Targeted vs Hygiene tách rõ |
| `social-media-specialist` | Dạng tự do | Full 3 block (Descriptive / Diagnosis MECE / Predictive & Prescriptive) |
| `per-funnel-specialist`, `per-iam-specialist`, `per-monet-specialist` | Chưa có format | Áp dụng full framework khi đặt hypothesis chính thức |

**Confidence scale:** GIỮ NGUYÊN scale CLAUDE.md (✅ / 🟡 / ⚠️). Không đổi tên `Cao / Trung bình / Thấp` sang scale khác.

---

## Phần VII — Khi nào dùng framework này

**Dùng:**
- Mode đặt hypothesis chính thức của các leader/specialist
- Report Performance/Business/UA/Social cần đề xuất hành động có test design
- Cross-domain analysis cần link nhiều signal
- Pre-flight check trước khi trình hypothesis (và trước khi user gọi `the-evil`, nếu có)

**Không cần dùng (hoặc chỉ dùng phần Descriptive):**
- Mô tả data đơn thuần (status report, scorecard)
- Execution task (sale camp, push copy — đã có strategy)
- Audit task (brand audit, ASO audit — không đặt hypothesis về tương lai)
- Content production (copywriter, visualizer)

**Khi cross-domain:** skill orchestrator (leader-mkt, ua-leader, performance-leader) dùng framework này làm chuẩn. Specialist handoff evidence về leader, leader tổng hợp thành hypothesis theo framework.

---

## Ghi chú lifecycle hypothesis

```
PROPOSED (framework này generate)
  ↓
REVIEWED (user check theo Phần V; the-evil chỉ khi user gọi)
  ↓
APPROVED (Sếp duyệt hoặc Leader tự duyệt nếu test cost thấp)
  ↓
RUNNING (specialist thực thi test)
  ↓
CONCLUDED: CONFIRMED / REJECTED / INCONCLUSIVE
  ↓
KB UPDATE:
  - CONFIRMED → knowledge-base/insights/ (pattern hold)
  - REJECTED → knowledge-base/insights/ (pattern not hold, document để không lặp lại)
  - INCONCLUSIVE → knowledge-base/data-notes/ (cần test lại với điều kiện khác)
```
