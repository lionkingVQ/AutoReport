# Idea Generation Framework — Tư duy sinh option chiến lược sát

> Reference cho Strategic Consultant khi cần **sinh option** (Mode A Bước 5, Mode B Bước 4, Mode C Bước 4, Mode E Bước 2). Đọc khi cần generate options — KHÔNG phải khi evaluate options đã có.

---

## Tại sao cần framework này

Skill này có methodology mạnh về **evaluate** (Evidence FOR/AGAINST/MISSING, Patterns 1-8, Anti-rationalization 6 nguyên tắc) nhưng thiếu layer **generate**. Khi không có generative framework, skill fallback về options generic:

```
❌ Options generic (skill fail):
   - "Giữ nguyên positioning hiện tại"
   - "Shift sang positioning X (copy competitor hàng đầu)"
   - "Layer hybrid: kết hợp X và Y"
```

Các options này user **đã nghĩ ra trong 30 giây đầu** đọc brief. Skill output = không add value.

**Mục tiêu framework:** Buộc skill explore option space trước khi filter, để surface options **non-obvious** — options leverage asymmetric advantage cụ thể, rooted trong market reality, mà user chưa tự nghĩ ra.

---

## 6 Techniques sinh option

Áp dụng ≥3 techniques mỗi lần cần generate. Mỗi technique ít nhất 2 options. Target: **≥5 raw options** trước khi dedupe + filter.

### 1. Jobs-to-be-Done Reframe

**Câu hỏi:** User "hire" app để làm JOB gì, không phải "dùng FEATURE gì"?

**Cách làm:**
1. List jobs user hiện đang hire app làm (evidence: review, UGC, use pattern từ analytics)
2. Derive jobs adjacent — jobs xung quanh mà app chưa serve nhưng same user
3. Mỗi job = 1 potential positioning

**Ví dụ (Mazii JP):**
```
Job hiện tại: "Lookup từ khi đọc manga/document" (reactive, transactional)
Jobs adjacent:
→ Job A: "Prep confidence trước interview/meeting tiếng Nhật" (proactive, pre-event)
→ Job B: "Self-audit level thật trước JLPT exam" (reflective, benchmark)
→ Job C: "Daily 5-min discipline khi commute" (habit, sustained)

→ 3 positioning options, mỗi cái serve 1 job khác, không overlap job lookup hiện tại
```

**Key rule:** Job phải **observable** (có evidence user đang cố làm job này, dù chưa dùng Mazii). Không fabricate job từ competitor marketing.

---

### 2. White-space Mapping

**Câu hỏi:** Competitor chiếm vị trí nào? Cell nào trống có demand?

**Cách làm:**
1. Chọn 2 axes có ý nghĩa strategic (vd: Functional ↔ Emotional, Individual ↔ Community, Beginner ↔ Advanced, Short-session ↔ Deep-session)
2. Plot top 3-5 competitor trên 2 axes (position từ ASO, messaging, feature set)
3. Identify empty cells
4. Cell empty + có demand signal = white-space option

**Ví dụ (Japanese learning apps):**
```
Axes: Functional ↔ Emotional × Individual ↔ Community

                Individual          Community
Functional    [Mazii, Jisho]      [Bunpro, WaniKani]
Emotional     [Duolingo JP]       [EMPTY — white-space?]

→ Option: Community + Emotional positioning cho Mazii 
   (VD: "Học cùng nhau qua câu chuyện", UGC notebook share)
   Evidence demand: notebook-share usage trên Mazii đã có → signal valid
```

**Key rule:** White-space phải có **demand signal** (keyword search, UGC pattern, review complaint). White-space không demand = chỗ trống vì không ai muốn.

---

### 3. Assumption Reversal

**Câu hỏi:** Category này có assumption ngầm nào? Reverse assumption có feasible không?

**Cách làm:**
1. List 3-5 assumption "ai cũng cho là đúng" về category (Japanese learning app = ...)
2. Mỗi assumption, reverse
3. Test feasibility: Có market signal nào support reversed version không?

**Ví dụ:**
```
Assumption 1: "Japanese learning app = dictionary-centric"
  Reverse: "Japanese learning app = conversation-simulation-centric"
  Feasibility: Mazii có AI, có example sentences → khả thi. Evidence demand: interview prep job (từ JTBD)

Assumption 2: "User học một mình"
  Reverse: "User học theo nhóm (pair/small group)"
  Feasibility: UGC notebook share đã có. Evidence: community retention +12% vs solo (Mazii VN data)

Assumption 3: "Positioning 1 cho cả market"
  Reverse: "Positioning per sub-segment (JLPT taker vs expat vs tourist)"
  Feasibility: Mazii đã có listing per language → technical khả thi. Risk: brand fragmentation
```

**Key rule:** Reversal không đủ — phải check **market signal** support reversed assumption. Reversal không signal = novelty theory, không phải option.

---

### 4. Asymmetric Advantage Anchor

**Câu hỏi:** Mazii có điểm gì mà top 2 competitor KHÔNG có? Option nào leverage điểm này?

**Cách làm:**
1. List 3-5 asymmetric advantage của Mazii (feature, data, distribution, cost structure)
2. Cross-check: advantage này competitor có thể copy trong 6 tháng không? Nếu có → không đủ asymmetric
3. Mỗi durable advantage = 1 positioning option xoay quanh advantage đó

**Ví dụ (Mazii):**
```
Advantage 1: UGC Notebook system với JLPT + ngành nghề sẵn có
  Durable? Network effect của user-generated content → hard to copy nhanh
  Option: "Notebook của cộng đồng — học từ người đi trước" (JP, ID)

Advantage 2: OCR speed + offline capability
  Durable? Technical lead 1-2 năm ahead
  Option: "Scan - Tra - Hiểu trong 2 giây" (TW — contrast với MOJi AI slower)

Advantage 3: JLPT coverage depth (N5-N1 full vocab + grammar + practice)
  Durable? Content moat accumulated 5 năm
  Option: "JLPT prep companion end-to-end" (JP, TW, ID)
```

**Key rule:** Asymmetric advantage phải **durable** (không copy được trong 6 tháng). Feature competitor đang build → không asymmetric.

---

### 5. Analogical Reasoning

**Câu hỏi:** Category khác đã solve problem tương tự bằng cách nào? Adapt mechanism (không copy visual/brand).

**Cách làm:**
1. Identify structural problem (vd: "user drop-off sau week 2", "pricing không convert low-income market", "brand awareness = 0 ở market entry")
2. Find analog trong category khác đã solve (fitness apps, meditation apps, language apps khác category, finance apps, gaming)
3. Extract **mechanism** (không copy surface) → adapt cho context Mazii

**Ví dụ:**
```
Problem: User drop-off sau khi pass JLPT (goal achieved → quit)
Analog 1: Duolingo — streak + daily quest keep habit post-achievement
  Mechanism: Daily micro-goal independent của macro-goal
  Adapt: Mazii daily word/grammar challenge post-JLPT, positioning "mỗi ngày 5 phút"

Analog 2: Strava (fitness) — community race after marathon finish
  Mechanism: Post-achievement community challenge, identity-based
  Adapt: Mazii "Sau JLPT — thử thách tiếng Nhật ngành nghề" (positioning shift từ exam-prep → career-prep)

Analog 3: Anki — SRS algorithm maintain vocabulary long-term
  Mechanism: Spaced repetition = habit cho memory retention
  Adapt: Mazii review reminder dựa trên forgetting curve cá nhân
```

**Key rule:** Copy **mechanism**, không copy **surface**. Duolingo streak ≠ Mazii streak (sẽ generic). Extract "daily micro-goal" principle → design Mazii-specific implementation.

---

### 6. First-Principles Decomposition

**Câu hỏi:** Strip positioning hiện tại. User có need cơ bản nhất là gì? Rebuild positioning từ need đó.

**Cách làm:**
1. Ignore brand, history, competitor, current positioning
2. Chỉ nhìn: User target là ai? Họ có need fundamental gì (Maslow, JTBD level cao nhất)?
3. Từ need → rebuild positioning không bị anchor vào status quo

**Ví dụ (Mazii US entry):**
```
Status quo anchor: "Japanese learning companion" (generic, copy positioning JP)

First-principles:
  User target: Pre-departure (sắp đi JP) + Serious learner/JLPT
  Need fundamental: "Reduce uncertainty trước life transition" 
    (đi nước ngoài = high-stakes, ngôn ngữ là unknown lớn nhất)
  
  Rebuild positioning:
  → "Japanese confidence before you go" 
     (frame ngôn ngữ = tool reduce uncertainty, không phải skill học cho biết)
  → Sub-positioning JLPT: "Prove your level, unlock your door"
     (frame JLPT = passport mở cơ hội, không phải exam)
```

**Key rule:** First-principles không bằng "ignore data" — vẫn dựa evidence, chỉ ignore **assumption inherited**. Output phải answerable *"need này là gì, evidence đâu?"*.

---

## Process: Integration vào workflow

### Bước chung khi generate options

```
1. Chọn ≥3 techniques (không làm tất cả 6 — chọn technique phù hợp context):
   - Market entry / rebrand → First-principles + JTBD + Analogical
   - Positioning shift existing market → White-space + Assumption reversal + Asymmetric
   - Channel role creative → Analogical + Asymmetric + Assumption reversal
   - Business strategy (Mode E) → First-principles + JTBD + Asymmetric

2. Mỗi technique sinh ≥2 options với evidence trace:
   Technique → Option → Signal/evidence underpinning

3. Compile raw option list (≥5 options minimum)

4. Dedupe: nhiều technique có thể produce cùng option → merge, ghi multiple evidence sources

5. Filter: loại options fail Non-Obvious Rule (Nguyên tắc 7):
   - Option có xuất hiện trong 30s đầu đọc brief không? → loại
   - Option có leverage asymmetric advantage cụ thể không? → giữ
   - Option có surface từ signal specialist chưa spot không? → ưu tiên

6. Shortlist 2-3 options → Options Assessment evaluation (Evidence FOR/AGAINST)
```

### Apply Mode cụ thể

**Mode A Bước 5 (Strategic Direction):**
- Sau Hypotheses + Evidence Assessment → run Idea Generation trước propose direction
- Techniques: JTBD + Asymmetric + Analogical (business direction cần connect đến customer job + differentiation)

**Mode B Bước 4 (Positioning Options):**
- Split thành 4a (Generate) + 4b (Evaluate)
- 4a: ≥3 techniques → ≥5 raw options → filter 2-3
- 4b: Options Assessment như hiện tại (Pattern 1-8 checks)

**Mode C Bước 4 (Channel Role Assignment):**
- Default: assign role dựa evidence
- Khi psychology gap (không channel nào address barrier từ Bước 3) → force run Assumption Reversal + Analogical để generate non-obvious channel role

**Mode E Bước 2 (Strategic Fit Check):**
- Business option (pricing, market entry, product) cần First-principles + JTBD
- Không default về "giống market hiện tại" hoặc "copy competitor"

---

## Anti-patterns cần tránh

### Anti-pattern 1: Technique-for-show

Chạy technique nhưng output options generic → fail intent. VD: dùng JTBD nhưng list jobs y hệt ones competitor đã serve → không mới.

**Guard:** Option phải có **evidence trace specific** (signal nào, data nào, usage pattern nào). Không evidence → chưa sát.

### Anti-pattern 2: Generate-to-evaluate skip

Skill skip generation step, jump thẳng vào Options Assessment với 2 options sẵn có. → Fail cốt lõi framework.

**Guard:** Quality Gate check: "≥5 raw options generated trước filter?". Nếu không → reject, rerun.

### Anti-pattern 3: Obvious-disguised-as-insight

Option dùng ngôn ngữ fancy để disguise obvious (vd: "holistic learning ecosystem" = "app dạy tiếng Nhật full features"). User sẽ detect ngay.

**Guard:** Nguyên tắc 7 Non-Obvious Rule. Nếu phản ứng user = *"đúng rồi tôi cũng nghĩ vậy"* → option fail.

### Anti-pattern 4: Novelty-without-feasibility

Generate option "rất mới" nhưng không durable advantage, không market signal, không execution path. = Fantasy.

**Guard:** Mỗi option phải pass 3-check: (1) asymmetric advantage có durable không, (2) market signal nào support, (3) execution path trong budget/team constraint.

---

## Checklist khi dùng framework

- [ ] Đã chọn ≥3 techniques phù hợp context
- [ ] Mỗi technique generate ≥2 options
- [ ] Raw option list ≥5 (trước filter)
- [ ] Mỗi option có evidence trace specific (technique + signal)
- [ ] Apply Non-Obvious Rule: options user có thể tự nghĩ ra trong 30s → loại
- [ ] Feasibility check: durable advantage + market signal + execution path
- [ ] Shortlist 2-3 → handoff Options Assessment (Evidence FOR/AGAINST)
- [ ] KHÔNG skip generation jump thẳng evaluation
