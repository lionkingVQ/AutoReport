# Projects — How to Onboard New Product

> Skill `social-campaign-holder` product-agnostic. Đổi sang product mới = copy `_template/` thành `{new-product}/` và fill 6 files.

---

## Cấu trúc

```
projects/
├── README.md                   # File này
├── _template/                  # Empty template, copy khi onboard product
│   ├── context.md
│   ├── archetypes.md
│   ├── hooks-by-market.md
│   ├── execution-thresholds.md
│   ├── benchmarks.md
│   └── brand-safety-caps.md
└── mazii/                      # Mazii project — example đầy đủ
    └── (6 files filled)
```

---

## Onboard product mới — 6 steps

### Step 1: Copy template

```bash
cp -r projects/_template/ projects/{new-product-name}/
```

Naming convention: lowercase, kebab-case. Ví dụ: `loship`, `getfit-app`, `study-buddy`.

### Step 2: Fill `context.md` (~30 min)

Sections cần fill:
1. Sản phẩm cơ bản (tên, nền tảng, định vị, linh vật, pricing)
2. Markets (list + status + Me/Re acceptable + ưu tiên)
3. North Star Metric (NSM official hoặc candidate)
4. Brand Voice & Positioning (link tới KB)
5. Team Capacity (link tới KB resources)
6. Channel Mix Matrix (role + benchmark per channel)
7. Cross-references trong project (link tới 5 files khác)
8. Output format header chuẩn
9. Ngôn ngữ
10. Data file structure (raw data folder)

**Source:** Đọc từ KB của product, hỏi leadership cho NSM, audit channel hiện có.

### Step 3: Fill `archetypes.md` (~2-4h)

**Workflow audit archetype:**
1. Gather 6-12 past campaigns của product (3-12 tháng gần)
2. Cluster theo similarity (trigger + KPI focus + mechanic)
3. Map sang 7 universal dimensions trong `references/archetype-meta-framework.md`
4. Document từng archetype theo template (Dimension / Khi nào dùng / Workflow / KPI / Timeline / Past examples / Lessons)

**Lưu ý:** Solo campaign = "experiment", không phải archetype. Cần ≥2 datapoints trong cluster.

### Step 4: Fill `hooks-by-market.md` (~1-2h)

Per market:
- Pattern đã work (≥2 datapoints)
- Pattern đã FAIL hoặc cảnh báo
- Cảnh báo creative fatigue (pattern dùng ≥2 lần liên tiếp)
- Chưa thử / nên test
- Brand safety cap đặc biệt (nếu có precedent market này)

**Source:** Past campaign reports, retrospectives, social media audits.

**Lưu ý:** File này là DATA POINT layer (evidence), KHÔNG phải prescription "market X must do Y".

### Step 5: Fill `execution-thresholds.md` (~1h)

Fill thresholds cho 11 default rules trong `references/execution-rules.md`:
- D-1 KOL Booking Lead Time
- D-2 Trigger Event Decay Window
- D-3 Brand Safety Fake-event Cap
- D-4 Minigame Friction Rule
- D-5 Viral → Conversion Bridge SOP threshold
- D-6 Sale Calendar 2-Shot Pattern
- D-7 Creative Refresh Cadence
- D-8 Sentiment Realtime Monitor
- D-9 Cobra Effect Tracking
- D-10 Booking KOL Warm-up Workflow
- D-11 Pre-launch Checklist T-21

**Source:** Past campaign data + market characteristic. Format: threshold value + source data + override path.

### Step 6: Fill `benchmarks.md` + `brand-safety-caps.md` (~1h)

**`benchmarks.md`:** Bảng past 4-6 campaigns với metrics chính (Re/Orders/ARPPU/NU/Me/Re), cross-camp comparison, channel performance benchmark, failure pattern verified.

**`brand-safety-caps.md`:** HARD CAPS (vi phạm = drop concept) + DEFAULT CAPS (override với articulation), cultural sensitivity per market, creative fatigue patterns.

**Source:** Past campaign retrospectives, brand incidents nếu có.

---

## Total effort onboard: ~5-9h

- Phase 1 (Step 1-2): 30 min — quick start với context
- Phase 2 (Step 3-4): 3-6h — deep audit past campaigns
- Phase 3 (Step 5-6): 2-3h — fill thresholds + benchmarks + caps

Sau onboard, skill `social-campaign-holder` work cho product mới ngay. Không cần sửa SKILL.md hay `references/` (L1 + L2 universal).

---

## Test scaleable

Sau khi fill 6 files, run mental test:
1. Mở Mode 1 Master Plan cho product mới
2. Skill có đọc đúng `projects/{new-product}/context.md` không?
3. Mode 1 Step A auto-call `the-dreamer` với input từ project mới — output có context phù hợp không?
4. HR-1 Scope Lock có template từ frameworks.md universal — pass cho product mới không?
5. Stress-test concepts với hooks-by-market.md project mới — output có meaningful không?

Nếu pass = product onboarded thành công.

---

## Maintenance

**Sau mỗi retrospective Mode 5 cho product:**
- Update `archetypes.md` Lessons Learned
- Update `hooks-by-market.md` (pattern verified mới)
- Update `execution-thresholds.md` (threshold tighten/loose)
- Update `brand-safety-caps.md` (precedent mới nếu có incident)
- Add row mới vào `benchmarks.md`

**Sau mỗi campaign launch market mới:**
- Update `context.md` market table
- Update `archetypes.md` thêm archetype nếu cần (vd vào ID market → Ramadan Moment archetype)
- Update `brand-safety-caps.md` cultural sensitivity per market

---

## Examples

### Edu app (Mazii) — implemented
- 7 archetypes: JLPT Countdown / JLPT Results / Cultural Moment Tết / Cultural Moment Ramadan / Product Launch / Growth-Viral / Engagement Boost
- 5 markets: VN/JP/ID/TW/EN
- Hook patterns validated từ 4 past campaigns

### E-commerce app (hypothetical)
- 5 archetypes có thể có: Flash Sale / Member's Day / Brand Day / Live Commerce / Seasonal (11.11, Black Friday)
- Markets: VN/HCM/HN cities + tier 2
- Hook patterns: deal hunters / impulse buyers / loyalty members

### B2B SaaS (hypothetical)
- 4 archetypes có thể có: Webinar / Whitepaper download / Free trial drive / Customer story
- Markets: enterprise tier / SMB tier / startup tier
- Hook patterns: thought leadership / case study / ROI calculator
