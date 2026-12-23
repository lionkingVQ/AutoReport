# Anti-Patterns — Symptoms cảnh báo The Dreamer output kém

> Reference cho The Dreamer Step 3 (VARIANCE CHECK) — detect ideation theater, low diversity, creative fatigue, fabrication.

---

## Nguyên tắc

Generative ≠ random. Output kém của The Dreamer thường có **dấu hiệu nhận biết được**. Step 3 tự kiểm tra trước khi đưa cho caller.

Phát hiện anti-pattern → **retry Step 2** với technique khác. KHÔNG ship output có anti-pattern không kèm flag.

---

## 1. Low Diversity — "5 options cùng 1 angle"

### Symptom
- 5 options đều cùng category (vd: 5 emotional storytelling, 5 functional tips, 5 minigame)
- 5 options đều cùng format (vd: 5 video, 5 carousel, 5 livestream)
- 5 options đều dùng cùng technique (vd: 5 từ JTBD reframe)
- Caller đọc xong cảm giác "đây là 1 idea với 5 cách diễn đạt"

### Detection check (Step 3)
```
[ ] Categories: ≥3 khác nhau? (emotional / functional / community / utility / disruption)
[ ] Formats: ≥2 khác nhau? (storytelling / interactive / data-driven / UGC / partnership)
[ ] Techniques: ≥3 khác nhau ghi rõ trên từng option?
```

### Fix
Retry Step 2. Force dùng technique chưa dùng. Buộc bản thân ra option ở category chưa cover.

### Example

**LOW DIVERSITY (fail):**
- Option 1: UGC trẻ em flex JLPT score (storytelling, emotional)
- Option 2: UGC du học sinh share thành tích (storytelling, emotional)
- Option 3: UGC sinh viên kể journey (storytelling, emotional)
- Option 4: UGC working professional reveal level (storytelling, emotional)
- Option 5: UGC anime fan show progress (storytelling, emotional)

→ 5 UGC stories. Đây là **1 idea variants**, không phải 5 options.

**HIGH DIVERSITY (pass):**
- Option 1: UGC trẻ em flex (emotional storytelling)
- Option 2: Public commitment to chosen 1 person (community + accountability)
- Option 3: Sale đếm ngược dạng giảm dần (utility + disruption mechanism)
- Option 4: Onboarding rewind push (functional + behavioral)
- Option 5: White-space "casual no-streak" positioning (strategic + repositioning)

→ 5 categories khác nhau, 5 formats khác nhau.

---

## 2. Ideation Theater — "Đi qua motions không có breakthrough"

### Symptom
- Output đầy đủ ≥5 options, đầy đủ format, đầy đủ critique
- Nhưng tất cả options đều trong "comfort zone" của past patterns
- Caller đọc xong cảm giác "ai cũng có thể nghĩ ra được"
- Không option nào pass test "30s-easy-answer"

### Detection check (Step 3)
```
[ ] 30s-easy-answer test: Có ≥3/5 options mà caller KHÔNG tự nghĩ ra trong 30s không?
[ ] Wild card: Có ≥1 option risky (high upside, high risk) không?
[ ] Past pattern echo: Có >2 options echo direct past pattern không?
```

Nếu >2 options echo past pattern liên tiếp → **ideation theater** signal.

### Fix
Force First-principles + Analogical reasoning. Strip past playbook.

### Example

**IDEATION THEATER (fail):**
**Problem:** Campaign Tết.
- Option 1: Lì xì in-app
- Option 2: Minigame thư pháp
- Option 3: Mascot mặc áo dài
- Option 4: Sale Tết 50%
- Option 5: KOL post chúc mừng

→ 5 options nhưng tất cả là "Tết playbook" obvious. Caller có thể tự nghĩ trong 30s.

**BEAT 30s-EASY-ANSWER (pass):**
- Option 1: "Tết tiên tri" — minigame predict 5 từ tiếng Nhật user sẽ tra nhiều nhất năm sau, dựa data search history (white-space + first-principles)
- Option 2: "Lì xì ngược" — user gửi voice message tiếng Nhật chúc Tết cho người thân, app dịch + record, người thân nhận lì xì in-app khi nghe (analogical: gift-giving inverted)
- Option 3: "Bốc thăm chiều ngược" — user "trả nợ" 1 từ tiếng Nhật chưa thuộc bằng cách dạy lại cho cộng đồng (assumption reversal: học → dạy)

→ Vẫn Tết theme nhưng không obvious.

---

## 3. Creative Fatigue — "Past pattern lặp lại nhiều lần"

### Symptom
- Caller đã dùng pattern X trong 2-3 campaigns/contents liên tiếp
- The Dreamer sinh option lại echo pattern X (vì past data toàn pattern X = "validated")
- Audience sẽ fatigue dù pattern X từng work

### Detection check (Step 3)
```
[ ] Past pattern frequency: Caller đã dùng pattern X bao nhiêu lần liên tiếp gần đây?
[ ] Nếu ≥2 lần liên tiếp → CẢNH BÁO: pattern này đang fatigue, ưu tiên break, không reinforce
```

### Fix
- Explicit flag trong critique: "Option này echo pattern X (đã dùng N lần liên tiếp). Risk fatigue audience."
- Sinh ≥1 option ở pattern KHÁC HẲN, ngay cả khi confidence thấp hơn

### Example

**Caller context:** Mazii VN 3 campaign liên tiếp dùng "UGC trẻ em prodigy" (Cậu bé 11 tuổi N3, bé 10 tuổi N4+N3, đứa trẻ 12 tuổi N2). Hit, hit, hit.

**FATIGUE-RISK (fail):**
- Option 1: UGC trẻ em 9 tuổi N5 (đẩy độ tuổi nhỏ hơn nữa)
- Option 2: UGC trẻ em flex multi-language (Nhật + Hàn + Trung)
- Option 3: ...

→ Reinforce pattern đang fatigue.

**BREAK PATTERN (pass):**
- Option 1 (echo, flagged): UGC trẻ em multi-language — **CẢNH BÁO: pattern UGC trẻ em đã dùng 3 camp liên tiếp, cân nhắc fatigue**
- Option 2 (break): UGC senior 60+ tuổi học JLPT — đảo ngược "trẻ em prodigy" thành "ai cũng học được"
- Option 3 (break): Anti-flex content "Tôi chưa qua được N3 sau 3 năm" — vulnerability vs flex
- Option 4 (break): Giáo viên reveal sai lầm dạy — authority vulnerability
- Option 5 (break): No-protagonist format (audio-only series về từ vựng)

---

## 4. Fabrication — "Sinh facts/personas/quotes giả"

### Symptom
- Option có claim cụ thể: "User VN 18-24 nói rằng X"
- Option có quote: "Như chị Lan ở Hà Nội chia sẻ..."
- Option có data: "85% user thích format này"
- KHÔNG có source. Skill tự bịa để justify idea sound credible.

### Detection check (Step 3)
```
[ ] Mọi factual claim có source không? (KB, research report, user quote thật)
[ ] Persona/quote có phải invented không? Nếu invented → flag rõ "illustrative"
[ ] Data point có verified không? Nếu chưa → flag "hypothesis cần test"
```

### Fix
- Strip claim không có source
- Reframe là hypothesis: "Nếu hypothesis user X want Y → option này address" (rõ ràng là giả định)
- Đề xuất test plan để verify hypothesis

### Example

**FABRICATION (fail):**
"Option 2: Campaign 'Sống thật' — research user MFA cho thấy 73% feel pressure phải show off thành tích. Campaign cho phép user share progress thật, không filter."

→ Số "73%" từ đâu? Research nào? Skill tự bịa.

**HONEST (pass):**
"Option 2: Campaign 'Sống thật' — **hypothesis:** một segment user có thể feel pressure phải show off thành tích, content authenticity sẽ resonant. **Cần test:** A/B 1 post 'flex' vs 1 post 'struggle real' đo ER + comment sentiment trước scale. **Confidence:** Hypothesis (Tier B inference từ adjacent data, không phải research direct)."

---

## 5. Constraint Violation — "Idea wild đến mức không khả thi"

### Symptom
- Idea hay nhưng vi phạm hard rules caller đã pass
- Vi phạm brand safety (vd: religion/LGBTQ+ trong persona)
- Vi phạm budget/timeline cap
- Vi phạm scope lock

### Detection check (Step 3)
```
[ ] Mỗi option có pass hard constraints caller pass không?
[ ] Nếu vi phạm → flag rõ "Option này vi phạm constraint X, cần caller decide override hay skip"
```

### Fix
- KHÔNG ship option vi phạm hard rule mà không flag
- Có thể propose option vi phạm soft default (DEFAULT) kèm rationale override

### Example

**Caller passes:** Brand safety = no religion/LGBTQ+/marriage. Budget cap 100M VND.

**VIOLATION (fail):**
"Option 3: Campaign 'Cầu may đỗ JLPT' với KOL đi chùa, làm lễ cầu may, app tài trợ vé thuê thầy."

→ Vi phạm brand safety (religion).

**HONEST (pass — không propose, hoặc flag):**
"Option 3 (skipped — brand safety violation): Religious anchor như cầu may đi chùa từng work cho category này nhưng vi phạm constraint caller pass. Skip."

Hoặc: "Option 3 (flag override): Cultural anchor 'cầu may đỗ đạt' (secular framing — không religious). Border với brand safety, cần caller approve. Risk: nếu execute không khéo có thể slippery slope sang religious."

---

## 6. Echo Past Failure không articulate diff

### Symptom
- Idea echo pattern past failure
- KHÔNG articulate "tại sao lần này khác"
- Caller đọc cảm giác "déjà vu"

### Detection check (Step 3)
```
[ ] Có option nào echo past failure không?
[ ] Nếu có → đã articulate "this time differs because..." chưa?
[ ] Diff có evidence không, hay chỉ wishful thinking?
```

### Fix
- Khi sinh option echo past failure → **bắt buộc** Diff Articulation:
  - Past failure: [...] (concrete summary)
  - This time differs: [...] (concrete diff)
  - Confidence diff sẽ matter: [Verified / Likely / Hypothesis]
- Nếu không articulate được diff → DROP option

### Example

**Past failure:** Mazii Better Me TW Re -57.7% YoY do concept "fake death" (mascot pretend chết). Brand love TW không đủ để concept hoạt động.

**ECHO không articulate (fail):**
"Option 4: Campaign 'Mascot biến mất' cho TW — mascot disappear, user phải đoán đi đâu, sau khi reveal có sale."

→ Echo "fake death" pattern. Không articulate diff.

**HONEST (pass):**
"Option 4: Campaign 'Mascot biến mất' cho TW —
- **Echo past failure**: Better Me TW (fake death) -57.7% YoY
- **This time differs**:
  (a) Reveal trong 6h thay vì 2 tuần (cap brand safety ≤12h)
  (b) Reveal là 'mascot đi học, sẽ mang về tính năng mới' (positive frame, không death)
  (c) Có tease trước 24h '[Mascot] sắp đi đâu đó...' để user prepared
- **Confidence diff matter**: Hypothesis. Cần A/B test với scope nhỏ trước khi full rollout."

→ Vẫn echo nhưng caller có đủ info quyết định.

---

## Variance Check Summary (Step 3 checklist tổng hợp)

```
[ ] Diversity:
    [ ] ≥3 categories khác nhau
    [ ] ≥2 formats khác nhau
    [ ] ≥3 techniques khác nhau ghi rõ
    
[ ] Beat 30s-easy-answer:
    [ ] ≥3/5 options non-obvious
    [ ] ≥1 wild card
    
[ ] Anti-fatigue:
    [ ] Pattern dùng ≥2 lần liên tiếp gần đây — flag explicit
    [ ] Có ≥1 option break pattern dù confidence thấp hơn

[ ] Evidence-respect:
    [ ] Mọi factual claim có source
    [ ] Persona/quote invented flag "illustrative"
    [ ] Hypothesis flag rõ "cần test"
    
[ ] Constraint:
    [ ] Pass hard rules caller pass
    [ ] Nếu vi phạm soft default → rationale override
    
[ ] Past failure:
    [ ] Mọi option echo past failure đã articulate diff
    [ ] Diff có evidence (không wishful)
```

Pass hết = ship Step 4. Fail bất kỳ = retry Step 2.
