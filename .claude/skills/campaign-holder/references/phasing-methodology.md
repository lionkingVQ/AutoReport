# Phasing Methodology — Framework cho Stage 4.1

> Reference cho campaign-holder Stage 4.1 khi build Phasing/Timeline + Phase Objectives + Customer Journey per phase.

---

## Rule #0 — 3 output Stage 4.1 phải CONSISTENT với nhau

Stage 4.1 output 3 element parallel — **BẮT BUỘC internal consistency:**

| Output | Anchor gì |
|--------|-----------|
| **4.1a — Timeline** | Event anchor (exam date / launch / sale end) + duration per phase |
| **4.1b — Phase Objectives** | Sum về Total campaign target (Stage 1) — không được lệch |
| **4.1c — Customer Journey** | Match với Personas behavioral (Stage 2) + Insight tension (Stage 3.1) |

**Test consistency (BẮT BUỘC PASS trước User Gate):**
- Σ phase duration = Total campaign duration
- Σ phase objectives ≈ Total campaign target (±5%)
- Journey per phase per persona = subset của Persona behavioral baseline + emotional shift theo timeline

Nếu 1 test fail → REWORK, không proceed.

---

## Part 1 — Timeline framework

### Bước 1.1 — Xác định Event Anchor

Mỗi campaign có ≥1 **Event Anchor** = fixed date không thay đổi:
- **Feature launch:** ngày launch (public/beta)
- **Sale event:** ngày sale start + end
- **JLPT exam:** ngày thi (06/12 hoặc 07/07)
- **Seasonal:** ngày Tết / Trung thu / Black Friday
- **Product release:** ngày release version

Event Anchor **KHÔNG** movable. Timeline phase build **quanh** anchor này.

### Bước 1.2 — Chọn Structure Timeline

**Common patterns theo campaign type:**

| Campaign type | Structure recommend | Reasoning |
|---------------|---------------------|-----------|
| **Pre-event conversion** (exam/sale) | 4 phase: Teasing / Booming / Peak / Wrap-up | Anticipation build + peak spike + post-event capture |
| **Feature launch** | 3 phase: Teaser / Launch / Sustain | Build hype → launch moment → sustain adoption |
| **Brand campaign long-term** | 3-5 phase: Awareness / Consideration / Preference / (Loyalty) / (Advocacy) | Funnel-based, long timeline |
| **Community engagement** | 3 phase: Warmup / Peak / Extend | Simple, community-first |
| **Re-engagement (churn)** | 3 phase: Trigger / Nurture / Convert | Behavioral trigger-based |

**Rule chọn số phase:**
- Campaign ≤ 14 ngày → 2-3 phase
- Campaign 15-30 ngày → 3-4 phase
- Campaign 31-60 ngày → 4 phase
- Campaign > 60 ngày → 4-5 phase

### Bước 1.3 — Allocate Duration Per Phase

**Anchor-based allocation** (event anchor không movable):

Bước:
1. Peak/Event phase = fixed duration quanh anchor (thường 5-10 ngày cho pre-exam, 3-7 ngày cho sale, 1-3 ngày cho launch moment)
2. Wrap-up = duration reasonable capture post-event (5-10 ngày)
3. Total remaining = Campaign length - Peak - Wrap-up
4. Split remaining giữa Teasing / Booming theo weight (thường 40/60 hoặc 45/55 — Booming dài hơn Teasing vì ramp phase)

**Ví dụ Minicamp T12/2026 (50 ngày, exam 06/12):**
- Peak = 8d (30/11-07/12, include exam 06/12 + surrounding days)
- Wrap-up = 6d (08/12-13/12, post-exam)
- Remaining = 50 - 8 - 6 = 36 ngày → split 40/60 → Teasing 15d + Booming 21d

### Bước 1.4 — Timeline Validation Gate

Trước User Gate, check:
- ✅ Event anchor có date rõ ràng, không movable
- ✅ Σ phase duration = Total campaign duration
- ✅ Peak phase align với event anchor (peak surround anchor)
- ✅ Phase order chronological, không overlap

---

## Part 2 — Phase Objectives framework

### Bước 2.1 — Weight allocation theo campaign type

**Weight table per phase (% of Total campaign target):**

| Campaign type | Teasing | Booming | Peak | Wrap-up |
|---------------|---------|---------|------|---------|
| **Pre-event conversion (exam/sale)** | 15-20% | 35-45% | 30-40% | 5-10% |
| **Feature launch** | 15-20% (Teaser) | 50-60% (Launch) | — | 25-30% (Sustain) |
| **Brand campaign** | 20-25% (Awareness) | 30-35% (Consideration) | 25-30% (Preference) | 15-20% (Loyalty) |
| **Community** | 25% (Warmup) | 50% (Peak) | — | 25% (Extend) |

**Rule ưu tiên spike Peak vs Booming:**

*Cách xác định "spike":* so tuần cao điểm của kỳ tham chiếu với các tuần liền trước trong cùng thị trường + cùng kênh, dùng số recap thật (`Reports/Campaigns/` kỳ trước hoặc `knowledge-base/insights/{market}.md`). Ghi rõ kỳ + nguồn khi dẫn số; **không có số recap thì coi như không có spike data**, đừng tự đặt ngưỡng.

- Nếu có **historical spike data** cho đúng kỳ/sự kiện của campaign → Peak weight cao (35-45%) dù duration ngắn
  - *Mốc độ lớn để hình dung (số của một campaign cụ thể, không phải benchmark chốt):* tuần đầu kỳ thi JLPT tháng 12 ghi Transfer **+42%**, CR **+49%** — nguồn: `projects/minicamp-jlpt-t12-2026-vn/01-campaign-context.md`.
- Nếu KHÔNG có spike data → Booming weight cao (45-50%), Peak vừa phải (20-30%)

**Weight per metric có thể khác nhau** (Reach vs Conversion):
- **Reach/Awareness metric:** distribute broader (Teasing 25% + Booming 40% + Peak 25% + Wrap-up 10%) — cần build reach gradually
- **Conversion metric (Số đơn/Revenue):** concentrate Peak (Peak 40-45% + Booming 35% + Wrap-up 20% + Teasing 5%) — user chưa panic Teasing, spike Peak

### Bước 2.2 — Sub-objectives derivation

Per phase, break-down sub-objectives dựa:
- **Vai trò phase** (Teasing = awareness, Booming = adoption, Peak = conversion, Wrap-up = retention)
- **Constraint** (budget, resource, content capacity)
- **Historical pattern** (post count kênh social chính của sản phẩm ở kỳ tham chiếu — đọc từ `Reports/Social/{market}/` → capacity per phase)

**Sub-objectives phải MEASURABLE** — có KPI proxy verify được:
- Sub-objective "feature discovery" → KPI proxy: post count feature demo, tooltip in-app impression, KOC feature demo view
- Sub-objective "community engagement" → KPI proxy: comment count, share count, ER
- Sub-objective "conversion" → KPI proxy: số đơn, CR, Revenue

### Bước 2.3 — Phase Objectives Validation Gate

Trước User Gate, check:
- ✅ Σ phase Reach ≈ Total campaign Reach target (±5%)
- ✅ Σ phase Số đơn = Total campaign Số đơn target
- ✅ Σ phase Revenue = Total campaign Revenue target
- ✅ Weight allocation trace về campaign type (theo table Bước 2.1)
- ✅ Sub-objectives có KPI proxy measurable

---

## Part 3 — Customer Journey per phase framework

### Bước 3.1 — Chọn Journey Framework

**Common frameworks:**

| Framework | Best for | Structure |
|-----------|----------|-----------|
| **AIDA** | Brand awareness campaign | Attention → Interest → Desire → Action |
| **Buyer journey** | Conversion campaign | Awareness → Consideration → Decision |
| **Emotional arc** | Pre-event campaign (exam/launch) | Calm → Ramp → Peak → Relief |
| **JTBD stages** | Product/feature campaign | Struggle → Push → Habit → Extension |
| **5-stage lifecycle** | Long-term / retention | Discover → Try → Adopt → Advocate → (Churn/Retain) |

**Rule chọn framework:**
- Pre-exam / event-anchored → **Emotional arc** (calm → ramp → peak → relief)
- Feature adoption → **JTBD stages**
- Brand campaign → **AIDA**
- Conversion sale → **Buyer journey**

### Bước 3.2 — Map Journey theo Phase

Per phase, capture 2 element:
1. **Tâm lý (Emotion)** — user cảm gì
2. **Hành vi (Behavior)** — user làm gì

**Emotional arc template cho pre-event campaign 4 phase:**

| Phase | Tâm lý dominant | Hành vi dominant |
|-------|-----------------|-------------------|
| Teasing | Calm / committed / chưa panic | Plan, search, compare — passive info gather |
| Booming | Ramp / panic build / đếm ngày | Test, commit, engage community — active prep |
| Peak | Peak anxiety / cần confidence | Intensive prep, spike conversion, ritual community |
| Wrap-up | Relief / hy vọng / wait result | Share experience, post-event ritual, plan next |

### Bước 3.3 — Persona × Phase Matrix

Mỗi phase, map cho MỖI persona (không generic):

```
        Teasing    Booming    Peak    Wrap-up
Persona 1 |  [tâm lý + hành vi cụ thể per persona per phase]
Persona 2 |  [...]
Persona 3 |  [...]
```

**BẮT BUỘC persona-specific:** không được dùng generic "user cày đêm" — phải specify "Trang cày 3-4h/tối" vs "Hùng 15 phút trước ngủ" vs "Linh weekend 1-3h".

### Bước 3.4 — Journey Validation Gate

Trước User Gate, check:
- ✅ Framework journey chọn phù hợp campaign type
- ✅ Per phase có tâm lý + hành vi CỤ THỂ (không generic)
- ✅ Per phase per persona có behavior match với Persona baseline (Stage 2)
- ✅ Emotional arc transition plausible (calm → ramp → peak → relief) — không jump quá
- ✅ Kỳ vọng brand action per phase → trace về Phase Objectives (Journey ↔ Objectives consistent)

---

## Part 4 — 3 Validation Gates tổng — BẮT BUỘC PASS trước Stage 4.2

Trước khi finalize Stage 4.1 và chuyển Stage 4.2 (Blueprint), check:

### Gate 1 — Timeline consistency
- Event anchor date rõ, không movable
- Σ phase duration = Total campaign duration
- Peak surround anchor

### Gate 2 — Objectives sum check
- Σ phase Reach ≈ Total Reach (±5%)
- Σ phase Số đơn = Total Số đơn
- Σ phase Revenue = Total Revenue
- Weight allocation trace về campaign type

### Gate 3 — Journey ↔ Persona ↔ Objectives triangulation
- Journey per persona per phase match Persona baseline behavioral
- Journey emotional arc plausible
- Kỳ vọng brand action → trace về Phase Objectives

Nếu 1 gate FAIL → REWORK, không proceed Stage 4.2.

---

## Applied case study — Minicamp JLPT T12/2026 VN

### Trace framework applied

**Timeline (Gate 1 check):**
- Event anchor: JLPT exam 06/12/2026 ✅ fixed
- Structure: 4 phase Pre-event conversion (Teasing/Booming/Peak/Wrap-up) ✅ theo table Bước 1.2
- Duration allocation:
  - Peak = 8d (30/11-07/12, include exam 06/12) ✅
  - Wrap-up = 6d (08/12-13/12) ✅
  - Teasing = 15d, Booming = 21d (split 40/60 remaining 36d) ✅
- Σ = 15+21+8+6 = 50 ngày ✅ match Total 50d

**Objectives (Gate 2 check):**

Weight theo Pre-event conversion table (Teasing 15-20% / Booming 35-45% / Peak 30-40% / Wrap-up 5-10%):

| Metric | Teasing | Booming | Peak | Wrap-up | Σ | Total target | Match |
|--------|---------|---------|------|---------|---|--------------|-------|
| Reach 1.8M | 500-600K (30%) | 700-900K (44%) | 300-400K (19%) | 100-150K (7%) | ~1.75M | 1.8M | ✅ |
| Số đơn 1,150 | 50-60 (5%) | 350-400 (33%) | 450-500 (41%) | 250-300 (21%) | ~1,150 | 1,150 | ✅ |
| Revenue 460M | 20M (4%) | 140M (30%) | 180-200M (41%) | 100-120M (25%) | ~460M | 460M | ✅ |

⚠️ **Note:** Reach Teasing 30% cao hơn table (15-20%) — vì campaign feature discovery mạnh cần Teasing đầu tư awareness feature. **Justified deviation** — nhưng cần document.

**Journey (Gate 3 check):**

Framework: **Emotional arc** (pre-exam campaign) ✅
- Teasing: Calm / committed / chưa panic → Plan, search
- Booming: Ramp / panic build → Test, commit, engage
- Peak: Peak anxiety / cần confidence → Intensive, spike convert
- Wrap-up: Relief / hy vọng → Share, plan next

Persona × Phase matrix (Stage 4.1c):
- Trang cày 3-4h/tối vs Hùng 15p/tối vs Linh weekend 1-3h ✅ persona-specific
- Match Personas v4 behavioral baseline ✅

---

## Workflow áp dụng — Stage 4.1

```
1. Đọc 01-campaign-context + 02-personas + 03-insight
2. Xác định Event Anchor (Stage 1 timeline)
3. Chọn Structure Timeline theo campaign type (Part 1 table)
4. Allocate Duration Per Phase (anchor-based)
5. → Timeline (Output 4.1a) → Gate 1 check
6. Weight allocation Phase Objectives (Part 2 table campaign type)
7. Break-down Sub-objectives measurable
8. → Phase Objectives (Output 4.1b) → Gate 2 sum check
9. Chọn Journey Framework (Part 3 table)
10. Map Journey per phase + Persona × Phase matrix
11. → Customer Journey (Output 4.1c) → Gate 3 triangulation
12. 3 Gates PASS → USER GATE 4.1
13. Approve → Stage 4.2 Blueprint (gom 8 element)
```

---

## Anti-patterns Stage 4.1

| Anti-pattern | Ví dụ SAI | Fix |
|--------------|-----------|-----|
| **Timeline không anchor event** | Chia phase equal duration không care exam date | Anchor Peak quanh event, allocate around |
| **Objectives nhẩm weight** | Không trace về campaign type table | Apply weight table (Part 2) explicit |
| **Objectives không sum check** | Σ phase Reach ≠ Total | BẮT BUỘC Gate 2 sum check |
| **Journey generic** | "User panic" without persona-specific behavior | Persona × Phase matrix cụ thể |
| **Journey vs Persona inconsistent** | Journey nói "cày đêm" mà Persona nói "kiệt sức không cày" | Cross-check với Persona baseline |
| **Journey vs Objectives disconnect** | Journey nói "user share" nhưng Objectives không có metric share | Journey action → trace về KPI proxy Objectives |

---

## Meta — Version log

- **v1** (10/2026): First codified sau Stage 4.1 Minicamp JLPT T12/2026. Trigger: chị AnhBTN critique gap methodology tương tự Insight + Big Idea. Root cause: Stage 4.1 empirical (Timeline copy sẵn, Objectives nhẩm weight, Journey không framework).
