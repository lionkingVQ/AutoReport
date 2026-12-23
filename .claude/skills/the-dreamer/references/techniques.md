# Generative Techniques — Library cốt lõi cho The Dreamer

> Reference cho The Dreamer Step 2 (GENERATE) — 5 techniques cốt lõi để sinh raw options non-obvious.

---

## Nguyên tắc dùng techniques

- **1 technique → tối đa 2 options**. Không dùng 1 technique sinh hết 5 options (sẽ similar nhau).
- **≥3 techniques khác nhau** cho ≥5 options total.
- **Match technique với problem**: vài techniques mạnh cho campaign concept, vài cái mạnh cho positioning. Bảng "Khi nào dùng" cuối mỗi technique.
- **Honest về technique**: ghi rõ technique nào sinh ra option nào. Caller có thể thấy diversity.

---

## 1. JTBD Reframe (Jobs-To-Be-Done)

### Bản chất
"User hire idea này để làm việc gì?" — focus on **functional job + emotional job + social job**, không focus on demographic.

Idea sinh ra từ JTBD reframe = idea **address user motivation tầng sâu** thay vì surface need.

### Workflow

```
Step 1: List 3 functional jobs (hành động cụ thể user muốn làm)
Step 2: List 3 emotional jobs (cảm xúc user muốn có hoặc tránh)
Step 3: List 3 social jobs (user muốn được nhìn nhận thế nào)
Step 4: Pick combination ít obvious nhất → reframe problem
Step 5: Sinh 1-2 options addressing combination đó
```

### Example

**Problem:** Campaign cho app học tiếng Nhật mùa thi JLPT.

**Surface JTBD:** "Học để qua thi" (functional only) → idea obvious là "tip học JLPT".

**Reframed JTBD:**
- Functional: vượt qua bài thi
- Emotional: giảm anxiety + tự hào sau khi qua
- Social: được công nhận giỏi tiếng Nhật trong gia đình/bạn bè/sếp

**Combination ít obvious:** Social job (được công nhận) + Emotional job (giảm anxiety trước thi).

**Option sinh ra:** Campaign "Tự công bố level cho người thân" — user gửi thiệp/voice message có level mục tiêu cho cha mẹ/sếp/bạn thân **trước khi thi**, nhận lại lời chúc. App support voice template multi-language. Social commitment giảm anxiety + tăng follow-through.

→ Khác hẳn "tip học JLPT" obvious.

### Khi nào dùng (mạnh)
- Campaign concept (sub-mode `campaign-concept`)
- Positioning angle (sub-mode `brand-positioning`)
- Khi audience đã saturated với functional messaging

### Khi nào KHÔNG nên dùng (yếu)
- Product naming (quá indirect)
- Copy hook đơn lẻ (cần tighter)

---

## 2. Assumption Reversal

### Bản chất
"Convention nói gì? Làm ngược lại sẽ ra sao?"

Mỗi industry/category có **invisible assumptions** — không ai chất vấn vì coi là default. Đảo ngược = tạo white-space.

### Workflow

```
Step 1: List 5 assumptions của category/problem hiện tại
        ("Mọi campaign JLPT đều...", "Mọi sale đều...", "Mọi minigame đều...")
Step 2: Đảo ngược từng assumption thành đối nghịch
Step 3: Pick reversal nào KHẢ THI thực tế (không phải absurd)
Step 4: Sinh 1-2 options dựa trên reversal đó
```

### Example

**Problem:** Sale event campaign edu app.

**Assumptions hiện tại:**
1. Sale = giảm giá Premium
2. Sale = ngắn hạn (2-3 ngày tạo urgency)
3. Sale = công bố trước
4. Sale = áp dụng all users
5. Sale = giảm % flat

**Reversals khả thi:**
- Reversal #2: Sale = sustained 1 tháng nhưng giảm dần (mỗi tuần giảm 5%) — user phải cân nhắc "mua sớm rẻ hơn nhưng có cần ngay không"
- Reversal #4: Sale = chỉ user có streak ≥30 ngày — gắn sale với engagement metric, lock out non-engaged
- Reversal #1: Sale = không giảm giá, thay vào đó tặng tính năng/nội dung mới chỉ khả dụng trong window

**Option sinh ra (Reversal #2):** "Sale đếm ngược" — Premium giảm 50% tuần 1, 40% tuần 2, 30% tuần 3, 20% tuần 4. User quyết định trade-off thời gian vs tiền. Tạo conversion sớm + revenue cuối tháng.

### Khi nào dùng (mạnh)
- Strategic option (sub-mode `strategic-option`)
- Campaign concept khi market đã saturated
- Brand positioning khi đối thủ đồng nhất

### Khi nào KHÔNG nên dùng (yếu)
- Khi có hard regulatory constraint (vd financial app, không reverse được compliance)
- Product naming (reversal naming dễ confuse)

---

## 3. Analogical Reasoning

### Bản chất
"Ngành/lĩnh vực khác đối mặt problem tương tự xử lý thế nào?"

Borrow mechanic/idea từ domain xa, transplant vào domain hiện tại. Idea sinh ra **non-obvious vì caller không có background domain xa**.

### Workflow

```
Step 1: Define core problem dạng abstract ("tăng commitment", "giảm churn", "tạo viral loop"...)
Step 2: List 5 domains xa có problem tương tự (gym/healthcare/finance/gaming/dating/religion...)
Step 3: Cho mỗi domain → mechanic họ dùng là gì?
Step 4: Pick 1-2 mechanics có thể transplant
Step 5: Sinh option = transplanted mechanic + product context
```

### Example

**Problem:** Tăng D7 retention cho app học tiếng.

**Abstract:** "Tăng commitment trong 7 ngày đầu khi motivation chưa stable."

**Domains xa + mechanic:**
- Gym (Equinox): "Buddy commitment" — sign up cùng bạn, 1 trong 2 bỏ thì cả 2 mất quyền lợi
- Religion (Catholic Lent): "Public declaration" — declare giảm gì trong 40 ngày trước cộng đồng
- Gaming (Duolingo): Streak shame + leaderboard — user không học bị visible trên leaderboard
- Finance (forced savings): Lock-in — đặt tiền vào tài khoản không rút trong X ngày
- Dating (Hinge): "Most likely to" prompts — user phải articulate goal ngay từ profile

**Transplanted mechanic (Religion):** "Public declaration to chosen 1 person" — user chọn 1 người (cha/bạn/sếp) → app gửi notification cho người đó "X đang học tiếng Nhật, target N3 trong 90 ngày" → người đó được hỏi "muốn nhận update tuần không?" → user nhận social pressure không cần leaderboard.

→ Khác hẳn copy "Học streak" obvious.

### Khi nào dùng (mạnh)
- Strategic option, content angle, campaign concept
- Khi caller cảm giác "đã thử hết rồi"

### Khi nào KHÔNG nên dùng (yếu)
- Naming (analogical naming dễ thành cliche, vd "Uber for X")
- Khi domain xa quá khác (cultural mismatch)

---

## 4. White-space Mapping

### Bản chất
"Đối thủ KHÔNG làm gì? User wish nhưng chưa ai cho?"

Map landscape hiện tại → identify GAP. Idea = chiếm gap đó.

### Workflow

```
Step 1: List 3-5 đối thủ chính + những gì họ ĐANG làm
        (positioning, content pillar, format, audience addressed)
Step 2: List user complaints/wishes từ reviews, comments, social listening
Step 3: Cross-reference: complaint nào CHƯA AI đáp ứng?
Step 4: Identify white-space (gap không ai chiếm)
Step 5: Sinh 1-2 options chiếm gap
```

### Example

**Problem:** Brand positioning cho edu app trong market saturated.

**Đối thủ đang làm:**
- App A: AI tutor 1-1 (premium pricing, target serious learners)
- App B: Gamification streak (target casual, daily habit)
- App C: Course-based (target structured learners)
- App D: Native speaker chat (target conversation-focus)
- App E: JLPT-specific (target exam-takers)

**User wishes (từ reviews):**
- "Học theo content mình thích (anime, drama) không có structured course"
- "Học vào lúc rảnh chứ không có time daily streak"
- "Không cần tiến nhanh, chỉ cần phù hợp lifestyle"

**White-space:** Casual learners không muốn streak/course nhưng muốn structure mềm — chưa ai chiếm.

**Option sinh ra:** Positioning "App học tiếng theo nhịp sống" — không có streak penalty, không có course rigid, thay vào đó là "weekly themes" matched với mood/interest user khai báo. User input "tuần này mood: anime, available: 20 min/day" → app sinh playlist content phù hợp.

→ White-space giữa 5 đối thủ.

### Khi nào dùng (mạnh)
- Brand positioning, strategic option
- Khi market đã có nhiều player và caller cần differentiate

### Khi nào KHÔNG nên dùng (yếu)
- Khi data về đối thủ không đủ (output sẽ generic)
- Campaign concept tactical (white-space là chiến lược level)

---

## 5. First-principles

### Bản chất
"Nếu xoá hết playbook, từ user need cơ bản nhất build lên ý gì?"

Bypass past patterns. Reduce problem về **fundamental constraint** (vật lý, tâm lý, kinh tế) → rebuild from scratch.

### Workflow

```
Step 1: Strip away past playbooks: "Quên hết campaign past. Quên hết format hiện có."
Step 2: Identify fundamental need (1 câu): "User cần gì cơ bản nhất ở thời điểm này?"
Step 3: Identify fundamental constraint: thời gian, tiền, cognitive load, social risk...
Step 4: Build idea từ need + constraint, không từ "campaign template"
Step 5: Check idea có vi phạm constraint không, refine
```

### Example

**Problem:** Campaign cho user đã install nhưng chưa mở app trong 7 ngày.

**Past playbook:** Push notification "Quay lại học!" / Email reminder / Sale push.

**Strip away.**

**Fundamental need:** User install vì có motivation A. Sau 7 ngày motivation A đã giảm/quên/replaced. Cần re-establish motivation A hoặc shift sang motivation B.

**Fundamental constraint:**
- Cognitive load: user không nhớ tại sao install
- Social risk: bị notification "shame" có thể uninstall
- Thời gian: 1 tap để decide (mở app vs swipe away)

**Build từ scratch:**
- Need: re-establish motivation
- Constraint: 1-tap decision, không shame, low cognitive load

**Option sinh ra:** "Onboarding rewind" — push noti **không** nhắc học. Thay vào đó: "X ngày trước anh nói muốn [goal user khai onboarding]. Tap để xem checkpoint sao." → user tap → app show 1 stat về ngôn ngữ học liên quan goal đó (vd goal "đi du lịch Nhật" → "anh đã biết 12/50 từ ordering food"). Re-anchor motivation, không shame.

→ Bypass "Quay lại học!" obvious.

### Khi nào dùng (mạnh)
- Mọi sub-mode khi caller stuck với past playbook
- Khi caller nói "đã thử hết format hiện có"
- Strategic option re-positioning

### Khi nào KHÔNG nên dùng (yếu)
- Khi cần idea triển khai trong 1 tuần (first-principles thường lớn, cần xây mới)
- Khi caller chỉ cần variant nhẹ của idea hiện có

---

## Bonus techniques (Phase 2 — không bắt buộc dùng ngay)

### 6. SCAMPER
Substitute / Combine / Adapt / Modify / Put to other use / Eliminate / Reverse — 7 prompts cho variant idea từ idea hiện có. Mạnh cho product naming + copy hook variants. **Phase 2.**

### 7. Opposite Day
Tương tự Assumption reversal nhưng **systematic**: list mọi attribute của idea hiện có → đảo ngược từng attribute → check khả thi. Mạnh cho format experiment. **Phase 2.**

---

## Bảng matchmaking technique × sub-mode

| Sub-mode | Mạnh nhất | Yếu nhất |
|---|---|---|
| `campaign-concept` | JTBD reframe + Analogical + First-principles | (none specifically weak) |
| `copy-hook` | Assumption reversal + JTBD | First-principles (overkill) |
| `brand-positioning` | White-space + JTBD + Assumption reversal | First-principles (cần grounding) |
| `strategic-option` | Assumption reversal + Analogical + First-principles | (none specifically weak) |
| `content-angle` | Analogical + JTBD + White-space | First-principles (overkill) |
| `product-naming` | Analogical + SCAMPER (Phase 2) | First-principles + JTBD |

→ The Dreamer **MUST mix ≥3 techniques** trong Step 2, ưu tiên technique mạnh nhất cho sub-mode + ≥1 technique unexpected.
