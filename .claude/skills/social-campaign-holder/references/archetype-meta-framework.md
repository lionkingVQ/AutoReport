# Archetype Meta-Framework — HOW to define archetypes (universal)

> Reference cho Social Campaign Holder — định nghĩa archetype, identify cách xây archetype set cho 1 product. Không chứa archetype cụ thể nào (đó là project-specific).

---

## Bản chất

**Archetype = recurring campaign pattern** với:
- Shared trigger type (event, season, product event, internal goal)
- Shared primary KPI tier (Business / Marketing / Comms)
- Shared timeline shape (duration, phase split)
- Shared mechanic family (sale-driven, UGC-driven, education-driven, ...)

Archetype KHÔNG phải template kê đơn. Archetype = **vocabulary** để mô tả past pattern + scaffolding để plan campaign tương tự nhanh hơn.

**Quan trọng:** Archetype thuộc product/category context, KHÔNG thuộc skill core. App ngành khác có archetype khác (B2B SaaS không có "JLPT Countdown", e-commerce không có "Pre-Event Learning Push").

→ Mỗi project tự định nghĩa archetype set của mình trong `projects/{product}/archetypes.md`. Skill core (file này) chỉ chứa **HOW**.

---

## 7 Archetype Dimensions Universal

Khi audit past campaigns của product, cluster theo **purpose dimension** để identify archetype:

| # | Dimension | Bản chất | Primary KPI tier | Typical duration |
|---|---|---|---|---|
| 1 | **Pre-event push** | Build anticipation trước event lớn (exam, season, launch) | Comms (ER) | 8-12 tuần |
| 2 | **Post-event harvest** | Capture emotion peak sau event | Business (Revenue) | 10-14 ngày |
| 3 | **Cultural moment** | Seasonal/holiday/cultural event | Comms (Reach) | 2-4 tuần |
| 4 | **Product launch** | Feature/repositioning awareness | Comms (Reach) | 1-3 tuần |
| 5 | **Acquisition push** | NU + follower growth | Marketing (NU + Followers) | 2-6 tuần |
| 6 | **Retention/Win-back** | Re-engage churned users | Marketing (Re-engage Rate) | Ongoing review 2 tuần |
| 7 | **Engagement boost** | ER/comment/save recovery | Comms (ER + Comment Rate) | 1-4 tuần |

**Lưu ý:** 7 dimensions là **universal primitives**, không phải archetype cuối cùng. Product instantiate dimension thành archetype cụ thể (vd "Pre-event push" → "JLPT Countdown" ở edu app, → "Black Friday Build-up" ở e-commerce, → "Webinar Lead-in" ở B2B SaaS).

---

## Cách audit past campaigns để identify archetypes của product

### Step 1: Gather

List 6-12 past campaigns của product (3-12 tháng gần nhất). Cho mỗi campaign ghi:
- Tên + period
- Trigger (external event / internal goal)
- Primary KPI focus (revenue / reach / engagement / NU)
- Duration
- Mechanic chính (sale / minigame / UGC / partnership / content series)

### Step 2: Cluster

Group campaigns theo similarity (trigger type + KPI focus + mechanic family). Mỗi cluster = candidate archetype.

Ngưỡng: ≥2 campaigns trong cluster mới qualify thành archetype. Solo campaign = "experiment", không phải archetype.

### Step 3: Map sang dimension universal

Từng cluster → dimension nào trong 7? Có thể 1 dimension có nhiều archetypes (vd "Cultural moment" có Tết + Mid-Autumn + Ramadan = 3 archetypes riêng vì cultural execution khác nhau).

### Step 4: Document từng archetype theo template

Format chuẩn (đầy đủ):

```
## Archetype: [Tên]

### Dimension
[1 trong 7 universal]

### Khi nào dùng
- Trigger: [...]
- Audience state: [motivation cao/thấp, gần/xa quyết định mua, ...]
- Focus: [Business/Marketing/Comms tier]

### Workflow đặc thù
1. [Step 1 - thường liên quan trigger event timing]
2. [Step 2 - content arc theo emotion hoặc info]
3. [Step 3 - mechanic chính]
4. [Step 4 - cross-market adaptation nếu có]

### KPI Framework (3 tầng)

**Primary KPI tier:** [Business / Marketing / Comms]

**Tầng 1 — Kinh doanh:** [Primary or Secondary]
- [Specific metrics + benchmark formula, không hardcode number]

**Tầng 2 — Marketing:** [Primary or Secondary]
- [...]

**Tầng 3 — Truyền thông:** [Primary or Secondary]
- [...]

**Failure threshold:** [Khi nào kill / pivot]

### Timeline mẫu

```
Pre-launch:  [duration] - [activity]
Phase 1:     [duration] - [activity]
Phase 2:     [duration] - [activity]
Phase 3:     [duration] - [activity]
Wrap-up:     [duration] - [activity]
```

### Past examples (project-specific)
- [Camp X] (date) — KPI summary
- [Camp Y] (date) — KPI summary

### Lessons learned (cập nhật sau mỗi retrospective)
- [Lesson 1 — Observation/Hypothesis/Decision + Confidence]
- [Lesson 2 — ...]
```

### Step 5: Maintain

Mỗi retrospective (Mode 5) → update archetype file:
- Add new past example
- Update lessons learned
- Refine workflow nếu pattern shift
- Re-evaluate dimension nếu archetype evolve

---

## Khi nào archetype set của product cần REVISE

- Product launch market mới → có thể cần archetype mới (vd vào ID market → "Ramadan moment" archetype)
- Product launch feature mới → có thể cần "Product launch" archetype riêng
- Past 6 campaigns không fit archetype nào hiện có → audit lại, có archetype emerge
- Retrospective phát hiện 2-3 campaigns trong cùng archetype performance phân tán cao → archetype quá rộng, split

---

## Quy tắc dùng archetype trong workflow

### Mode 1 — Master Plan

**KHÔNG phải:** "Pick 1 trong 7 archetype rồi fill template."

**ĐÚNG là:**
1. The Dreamer Step A sinh ≥5 raw concepts (no archetype constraint)
2. Caller select 2-3 promising
3. **Sau đó** archetype làm vocabulary mô tả selected concept ("concept này gần Post-event harvest, có thể tham khảo timeline 10-14d nhưng break ở chỗ X")
4. Archetype workflow + KPI framework làm scaffolding fill detail (timeline, KPI tier, phases)

→ Archetype dùng **post-concept-selection**, không pre-concept-selection.

### Mode 5 — Retrospective

- Cross-campaign comparison BẮT BUỘC nếu có camp cùng archetype trước đó
- Archetype Lessons Learned section update sau mỗi retro

---

## Khác biệt Archetype vs Concept vs Big Idea

| Term | Bản chất | Example |
|---|---|---|
| **Archetype** | Pattern recurring, vocabulary | "Post-event harvest" |
| **Concept** | Idea cụ thể cho 1 campaign | "Nhả vía đỗ đạt" |
| **Big Idea** | Narrative core xuyên touchpoint | "Cầu may đỗ JLPT cùng cộng đồng học" |

→ 1 archetype có thể có nhiều concepts. 1 concept có 1 Big Idea.

→ The Dreamer sinh **concepts**, không sinh archetypes (archetypes là retrospective, không generative).

---

## Cross-link

- `projects/{product}/archetypes.md` — Archetype set cụ thể của product
- `frameworks.md` — Frameworks support archetype workflow (KPI tier, content frameworks)
- `the-dreamer/SKILL.md` — Generate concept (không phải archetype)
