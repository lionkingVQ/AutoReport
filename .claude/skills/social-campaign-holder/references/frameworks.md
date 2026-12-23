# Universal Marketing Frameworks Library — Social Campaign

> Reference cho Social Campaign Holder — universal frameworks dùng cho mọi product/category. Không chứa product-specific data. Project-specific examples + numbers → đọc `projects/{product}/`.

---

## Cách dùng file này

File này là **library**, không phải checklist. Skill đọc khi cần lookup framework cụ thể tại 1 step trong workflow. Mỗi framework có:
- **Bản chất** (1 đoạn)
- **Apply khi** (use case)
- **Output template** (cấu trúc dùng được)
- **Cross-link** (mode/step nào trong skill caller)

Frameworks chia 6 nhóm.

---

## Nhóm A — Pre-Campaign Strategic

### A1. STP — Segmentation, Targeting, Positioning

**Bản chất:** Phân khúc trước, target sau, position sau cùng. Không bỏ qua segmentation chỉ vì "biết audience".

**Apply khi:** Mode 1 Step 1 (định nghĩa audience). Không apply khi caller đã có positioning lock cứng.

**Output:**
```
S — Segments: list 3-5 segments với trục cut (demographic / psychographic / JTBD / behavioral)
T — Targeting: chọn 1-2 primary segment + lý do (size × fit × winnability)
P — Positioning: 1 câu định vị riêng cho primary segment (claim + differentiator)
```

**Cross-link:** Mode 1 Master Plan, section "Đối tượng mục tiêu".

---

### A2. JTBD — Jobs-To-Be-Done

**Bản chất:** "User hire campaign này để làm gì?" — focus on functional + emotional + social job, không demographic.

**Apply khi:** Khi audience đã saturated với functional messaging. Mode 1 Step A (generative — qua The Dreamer).

**Output:** Đọc `the-dreamer/references/techniques.md` Section 1.

**Cross-link:** Mode 1 Step A (generative input cho The Dreamer).

---

### A3. North Star Metric (NSM)

**Bản chất:** 1 metric duy nhất phản ánh giá trị user nhận. Mọi campaign KPI phải ladder up tới NSM, không drift.

**Apply khi:** Mode 1 Step 2 (KPI tier set). Trước khi set Primary KPI tầng, check NSM của product.

**Output:**
```
NSM: [metric duy nhất] (đọc từ projects/{product}/context.md)
Campaign Primary KPI ladder up tới NSM bằng cách nào? (1 câu)
Nếu không ladder up → flag: "Campaign này KHÔNG move NSM, justify tại sao vẫn run"
```

**Cross-link:** Mode 1 KPI section, Mode 5 Retrospective.

---

### A4. See-Think-Do-Care (Google framework)

**Bản chất:** Phân 4 tầng audience theo intent → content phải match intent của tầng.

**Apply khi:** Mode 1 (content plan), Mode 2 (calendar mapping). FIX vấn đề "viral nhưng không convert".

**Output:**
```
SEE (broad audience, casual interest):    Brand awareness content, no CTA
THINK (researching, comparing):           Educational content, soft CTA
DO (ready to buy/sign up):                 Direct CTA, sale, trial
CARE (existing user):                      Retention content, community
```

**Quy tắc:** Mọi viral post target SEE/THINK phải có **bridge** sang DO bằng:
- Pinned comment với CTA
- Retargeting pixel + custom audience setup
- Lookalike từ engagers cho ads tiếp theo

**Cross-link:** Mode 2 Content Calendar, Mode 3 Order Design Brief, Quality Gate "Viral Bridge SOP".

---

### A5. AARRR + HEART (Pirate metrics + Google UX)

**Bản chất:** Mở rộng KPI 3 tầng truyền thống (Business/Marketing/Comms) bằng 2 layer thiếu:
- **AARRR**: Acquisition / Activation / Retention / Referral / Revenue
- **HEART**: Happiness / Engagement / Adoption / Retention / Task success

**Apply khi:** Mode 1 KPI tier set — bổ sung Activation + Retention vào KPI campaign.

**Output:** Bảng KPI 3-tier (existing) + 2 columns mới:
```
| Tier | KPI | Target | Activation signal | Retention signal |
|------|-----|--------|-------------------|------------------|
| ...  | ... | ...    | (vd: D1 first lesson done) | (vd: D7 still active) |
```

**Cross-link:** Mode 1 KPI section.

---

### A6. Pre-mortem (Gary Klein)

**Bản chất:** Trước launch, giả định "campaign đã thất bại" → list nguyên nhân.

**Apply khi:** Mode 1 Step C/D (sau khi concept lock, trước approval).

**Output:**
```
1. Giả định: 30 ngày sau launch, campaign thất bại 50% KPI primary
2. List ≥5 nguyên nhân plausible (concept fail / execution fail / external / timing / audience mismatch)
3. Cho mỗi nguyên nhân: probability (Low/Med/High) + mitigation pre-launch
4. Top 2 mitigation actionable → add vào pre-launch checklist
```

**Cross-link:** Mode 1 Step "Risk anticipated" — UPGRADE từ list 3 risks ad-hoc thành Pre-mortem session 30 min.

---

## Nhóm B — Concept & Narrative

### B1. StoryBrand SB7 (Donald Miller)

**Bản chất:** User là Hero, brand là Guide. Không tự đóng vai Hero.

**7 beats:**
1. Character (user) wants something
2. Problem they face
3. Meets a Guide (brand)
4. Who gives them a Plan
5. Calls them to Action
6. Help them avoid Failure
7. End in Success

**Apply khi:** Mode 1 Big Idea check, Mode 5 Retrospective Counterfactual (Creative dimension).

**Quy tắc:** Brand KHÔNG bao giờ là Hero. Vi phạm rule này = risk backlash (đã có precedent: brand "fake death" pretend Hero, audience reject).

**Cross-link:** Mode 1 Big Idea sanity check, brand-auditor review.

---

### B2. Big Idea 3-Test

**Bản chất:** Big Idea phải pass 3 test trước khi build:

```
Test 1 — Product linkage: Idea liên quan đến sản phẩm? (không phải entertainment thuần)
Test 2 — Arc qua phases: Idea có chuyển biến phases? (không phải 1 ý cố định)
Test 3 — User participable: User có thể tham gia? (không chỉ đọc passive)
```

Bonus test:
```
Test 4 — Memetic: Idea có viral potential? (làm thread Reddit / TikTok stitch được không?)
```

**Apply khi:** Mode 1 sau khi The Dreamer narrow xuống 2-3 concepts.

---

### B3. Hook Model (Nir Eyal)

**Bản chất:** Trigger → Action → Variable Reward → Investment (loop habit).

**Apply khi:** Thiết kế minigame, retention mechanic, push notification cycle.

**Quy tắc cho minigame:**
- Trigger: external (push) hoặc internal (mood)
- Action: ≤3 actions để complete (xem `execution-rules.md` Minigame Friction Rule)
- Variable Reward: phần thưởng có yếu tố biến động (random, tier, surprise)
- Investment: user bỏ cái gì (data, content, social commitment) tăng switching cost

**Cross-link:** Mode 1 Minigame concept, Mode 3 Minigame brief.

---

### B4. PAS / BAB / 4Ps Copy Formulas

**Bản chất:** Formula chuẩn cho copy (caller copywriter dùng, Campaign Holder ref khi brief direction):

- **PAS**: Problem — Agitate — Solve
- **BAB**: Before — After — Bridge
- **4Ps**: Promise — Picture — Proof — Push

**Apply khi:** Mode 3 Order Design Brief / Sale post copy direction.

**Quy tắc cho sale post:** Sale post organic thường bị FB algo phạt reach. Áp dụng 4Ps + có Paid Boost rule (xem `execution-rules.md`).

---

## Nhóm C — Channel & Distribution

### C1. POE Model (Paid-Owned-Earned)

**Bản chất:** Mọi nội dung có 3 vai trò amplification:
- **Paid**: trả tiền (ads, boost, sponsored)
- **Owned**: kênh sở hữu (page, app, email list)
- **Earned**: media earned (UGC, share, PR organic)

**Apply khi:** Mode 1 Channel mix planning, Mode 3 brief từng asset.

**Quy tắc cứng (xem `execution-rules.md`):** Mọi post organic >X reach (X = project-defined threshold) phải có Paid Boost trong 24h. Lý do: organic algo phạt sale post; Paid boost giúp scale viral content.

---

### C2. Hero-Hub-Hygiene (Google/YouTube)

**Bản chất:** 3 lớp content cadence:
- **Hero**: Big bet 1-2/năm (campaigns lớn)
- **Hub**: Series định kỳ (weekly/monthly themes)
- **Hygiene**: Always-on SEO/utility content

**Apply khi:** Strategic level — Mode 1 nếu campaign là Hero. Inter-campaign cadence (giữa 2 campaigns) check Hub có đang chạy không.

**Quy tắc:** Khoảng trống giữa Hero campaigns phải có Hub layer chạy. Nếu chỉ Hero + Hygiene = audience cool down giữa campaigns → next Hero phải tốn budget warm up lại.

**Cross-link:** Mode 1 Reality check (campaign này Hero/Hub/Hygiene?), Mode 5 Playbook update.

---

### C3. Influencer Tier Matrix

**Bản chất:** 4 tier với metric khác nhau:

| Tier | Follower | Strength | Best for | CPI |
|---|---|---|---|---|
| Nano | <10K | Trust, niche | Conversion, warmed-up | Low |
| Micro | 10-100K | Engagement, community | Conversion + reach | Medium |
| Mid | 100K-1M | Reach, awareness | Awareness, launch | High |
| Macro | 1M+ | Mass reach | Brand awareness, halo | Very high |

**Apply khi:** Mode 3 KOL Booking Brief.

**Quy tắc:**
- Conversion-focus campaign → ưu tiên Nano/Micro warmed-up (xem `execution-rules.md` Booking Warm-up Workflow)
- Reach-focus campaign → có thể Mid/Macro
- KHÔNG mix all-tier không có chiến lược — mỗi tier need brief khác

---

### C4. Channel Mix Matrix Template

**Bản chất:** Mỗi channel có **role cố định + benchmark**. Không add channel mới mà không define role.

**Output template:**
```
| Channel | Role cố định | Benchmark expectation | Project threshold |
|---------|------------|----------------------|-------------------|
| FB Page main | ... | ... | (từ projects/{product}) |
| IG market X | ... | ... | ... |
| In-app banner+popup | ... | ... | ... |
| ...
```

**Cross-link:** Mode 1 Section "Channels", Mode 5 Channel performance breakdown.

---

### C5. Cross-platform Repurposing

**Bản chất:** 1 concept gốc → adapt sang ≥3 formats × ≥2 markets.

**Apply khi:** Mode 2 Content Calendar — team nhỏ không sản xuất riêng cho mỗi market/platform.

**Output:**
```
Concept gốc: [...]
→ FB [Market A] (carousel)
→ IG [Market B] (Reel)
→ TikTok [Market A] (series)
→ In-app popup angle
→ Push noti angle (sync với In-App Marketing skill)
```

Giữ core message, thay cách thể hiện. Cross-market: giữ concept, thay cultural references.

---

## Nhóm D — Persuasion & CTA Design

### D1. Cialdini 6 Principles

**Bản chất:** 6 nguyên tắc influence universal:
- Reciprocity — give before ask
- Scarcity — limited time/quantity
- Authority — expert endorsement
- Consistency — small commitment first
- Liking — similarity, warmth
- Social proof — others doing it

**Apply khi:** Mode 1 sale design, Mode 3 CTA brief.

**Output:** Cho mỗi sale event, force apply ≥3 nguyên tắc explicit:
```
| Element | Principle stack |
|---|---|
| Sale countdown | Scarcity (time) |
| KOL endorse | Authority + Liking |
| "X người đã mua" | Social proof |
| Free chapter trước | Reciprocity |
```

---

### D2. Loss Aversion / Framing

**Bản chất:** "Mất 100K" tâm lý mạnh gấp 2x "được 100K".

**Apply khi:** Sale post copy direction, push notification copy.

**Output:** Test variant:
- Default: "Giảm 50%, tiết kiệm 200K"
- Loss frame: "Bỏ lỡ 200K nếu không đăng ký trước [time]"

A/B nhỏ trước scale.

---

### D3. Decoy Pricing

**Bản chất:** Thêm option "mồi" để option chính trông hấp dẫn.

**Apply khi:** Coordinate với Monetization Specialist khi design package campaign-period.

**Output:** Pricing structure 3 tier với decoy:
```
| Tier | Price | Notes |
|---|---|---|
| 1m  | X | Standalone |
| 6m  | Y (gần Z) | Decoy — không giá trị tốt nhất |
| 12m | Z | Anchor — best value |
```

---

### D4. Peak-End Rule

**Bản chất:** Trải nghiệm được nhớ qua **peak moment + ending**, không phải trung bình.

**Apply khi:** Mode 1 Phase planning. Phase 3 Sustain phải có "ending peak" (final reveal, last day surge, winner announce).

**Output:** Mọi campaign timeline phải có:
- Peak moment (Phase 2 hoặc giữa Phase 2)
- Ending peak (Phase 3 last 1-2 days)

Không kết thúc bằng wrap-up nhạt.

---

## Nhóm E — Measurement & Attribution

### E1. Lock KPI Scope/Window

**Bản chất:** Trước launch lock cứng:
- Scope của Re/Doanh thu: All / Transfer-only / IAP-only — chọn 1
- Window: từ ngày X đến ngày Y — chọn 1
- Cohort attribution: install date / order date — chọn 1

**Apply khi:** Mode 1 KPI tier — đầu tiên trước số target.

**Lý do:** Tránh post-fact reframe (cùng campaign 2 con số RE khác nhau do scope/window khác).

**Output:** Box explicit ở top KPI section:
```
> SCOPE LOCK (không re-frame sau campaign):
> - Re scope: [chọn 1]
> - Window: [DD/MM - DD/MM]
> - Cohort attribution: [install / order date]
```

**Cross-link:** Mode 5 Retrospective verify — actual report dùng đúng scope đã lock.

---

### E2. Incrementality Test (Holdout)

**Bản chất:** Group A (treated) vs Group B (control) → đo lift thực vs counterfactual.

**Apply khi:** Partnership/sale event riêng cần đo incremental contribution. Mode 1 (plan), Mode 5 (compute).

**Output template:**
```
| Element | Group A (treated) | Group B (control) | Lift |
|---|---|---|---|
| KOL collab post | reach treated | reach baseline | +X% |
| Sale partnership | orders treated | orders baseline | +Y% |
```

Lưu ý: cần plan trước khi launch, không thể compute hậu kỳ nếu không có holdout.

---

### E3. Brand Lift Study

**Bản chất:** Survey pre/post campaign → đo nhận diện, ý định mua, sentiment shift.

**Apply khi:** Campaign brand-focus (Awareness/Repositioning), không apply Conversion-focus.

**Output:** Mode 5 Retrospective bonus section nếu có Brand Lift instrument.

---

### E4. Counterfactual 5-Dimension Template

**Bản chất:** Thay "What Worked / What Didn't" superficial bằng 5-dimension structured retrospective.

**5 dimensions:**

```
1. STRATEGIC
   - Concept đúng audience/timing/intent không?
   - Có alternative concept lẽ ra outperform không? (counterfactual)

2. CREATIVE
   - Big Idea + execution có distinct + ownable không?
   - Brand voice phù hợp zone không (🟢/🟡/🔴)?
   - Echo past pattern mà không break? Creative fatigue?

3. LOCALIZATION
   - Per-market: cultural fit? Hook formula validated by data?
   - Có market over-invested vs ROI không? Có market under-invested vs opportunity không?

4. VẬN HÀNH
   - Lead time đủ? Booking warmed-up? KOL deliver rate?
   - Resource estimate vs actual?
   - Approval bottleneck đâu?

5. METRICS
   - Scope/Window có lock đúng pre-launch không?
   - Attribution clear cho sale partnership / KOL?
   - Reach-to-conversion bridge measure được không?
```

**Apply khi:** Mode 5 Retrospective (replace "What Worked / Didn't" với cấu trúc này).

---

### E5. Cohort Retention Curves

**Bản chất:** D1/D7/D30/D90 retention by install cohort. Cohort tách: organic / campaign-driven / channel-X.

**Apply khi:** Mode 5 Retrospective deep — verify campaign-driven cohort retention vs organic baseline.

**Lý do:** "Re-install" / "Returning user" có thể là positive signal (re-install = brand recall), KHÔNG nhất thiết artifact.

---

## Nhóm F — Risk / Crisis

### F1. Brand Safety Pyramid

**Bản chất:** 4 tier:
- Legal (regulatory, IP)
- Policy (community guideline platform)
- Reputation (sentiment, public perception)
- Preference (subjective brand voice)

**Apply khi:** Mode 1 Risk anticipated section.

**Quy tắc:** Mỗi proposed concept check qua 4 tier explicit. Vi phạm Legal/Policy = drop concept. Vi phạm Reputation/Preference = articulate mitigation.

**Cross-link:** `projects/{product}/brand-safety-caps.md` cho project-specific caps.

---

### F2. Issue-Risk-Crisis (IRC) Ladder

**Bản chất:** 3 cấp escalation, mỗi cấp protocol khác:
- **Issue** (nội bộ): team handle, không escalate
- **Risk** (sentiment dậy): cảnh báo leadership, monitor 2x/day
- **Crisis** (báo chí, scale): PR pause campaign + war-room

**Apply khi:** Mode 4 Mid-campaign sentiment monitor. Mode 5 retrospective nếu có incident.

**Threshold project-defined** (trong `execution-thresholds.md`):
- Issue → Risk: spike negative sentiment >X% trong Yh
- Risk → Crisis: media pickup ≥1 outlet hoặc viral negative >Z reach

---

### F3. SCCT (Situational Crisis Communication Theory)

**Bản chất:** Match strategy phản hồi với type khủng hoảng:
- Deny (sai cáo buộc)
- Diminish (giảm severity, có justify)
- Rebuild (thừa nhận, fix, compensate)
- Bolster (highlight quá khứ tốt)

**Apply khi:** CHỈ khi crisis xảy ra. Không pre-empty playbook.

**Cross-link:** Skill `brand-auditor` own SCCT response, Campaign Holder coordinate timeline pause.

---

## Nhóm bonus — Growth / Viral

### G1. Viral Coefficient (k-factor)

**k = invites × conversion rate**. k > 1 = viral self-sustaining.

**Apply khi:** Mode 1 nếu campaign có UGC/share mechanic. Set k-target.

### G2. Growth Loop (vs Funnel)

**Bản chất:** Mỗi user mới tạo X user mới → loop tự sustain. Khác với funnel one-shot.

**Apply khi:** Mode 1 nếu campaign có UGC trẻ em prodigy / share pattern → design loop chính thức thay vì 1-shot content.

### G3. Network Effects 7 types (NfX)

7 types: Direct / 2-sided / Data / Tech / Social / Marketplace / Personal utility.

Edu app thường = "Personal utility" (network effect yếu nhất). Cần thêm Social layer (cộng đồng, leaderboard) để strengthen.

---

## Nhóm khác — Inter-campaign

### H1. Anti-Pattern Detection (Creative Fatigue)

**Bản chất:** Pattern dùng ≥2 campaign liên tiếp = audience fatigue risk.

**Apply khi:** Mode 1 Step A → flag past pattern frequency. The Dreamer Step 3 Variance Check.

**Output:** Bảng pattern frequency:
```
| Pattern | Last used | Frequency last 6m |
|---|---|---|
| Mascot maneki-neko | Camp X (3 tháng trước) | 2 lần liên tiếp — fatigue risk |
| ...
```

Nếu pattern fatigue → ưu tiên break, dù option mới confidence thấp hơn.

---

## Tham chiếu chéo với The Dreamer skill

The Dreamer Step 2 (GENERATE) dùng 5 techniques cốt lõi (JTBD reframe / Assumption reversal / Analogical / White-space / First-principles). Đọc `the-dreamer/references/techniques.md` cho chi tiết.

Frameworks file này KHÔNG duplicate techniques — chỉ link sang.
