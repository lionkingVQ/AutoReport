# Execution Rules — Hard Rules + Defaults

> Reference cho Social Campaign Holder — rule shapes universal với threshold project-defined. Threshold cụ thể đọc từ `projects/{product}/execution-thresholds.md`.

---

## Triết lý — 3 layer

Skill phân biệt 3 layer rule rõ ràng:

| Layer | Bản chất | Override path |
|---|---|---|
| **HARD RULE** | Vi phạm = thất bại process integrity hoặc brand safety. | Không override — block output. |
| **DEFAULT** | Best guess heuristic dựa trên data. | Override với rationale + risk acknowledgment. |
| **DATA POINT** | Evidence từ past để stress-test, KHÔNG kê đơn. | Caller đọc làm input judgment, không bị bind. |

File này chỉ list **HARD RULES + DEFAULTS**. Data points (hooks by market, archetypes, benchmarks) đọc `projects/{product}/`.

---

## HARD RULES — Vi phạm = block output

### HR-1. Lock KPI Scope/Window TRƯỚC launch

**Rule:** Trước Mode 1 finalize, lock cứng:
- Scope của Re/Doanh thu (All / Transfer-only / IAP-only)
- Window (DD/MM - DD/MM)
- Cohort attribution (install date / order date)

**Vi phạm = block:** Mode 1 không finalize nếu thiếu scope lock box.

**Lý do:** Tránh post-fact reframe — cùng campaign 2 con số khác nhau do scope/window khác sẽ làm leadership mất trust.

**Format trong Master Plan:**
```
> SCOPE LOCK (immutable):
> - Re scope: [chọn 1]
> - Window: [DD/MM - DD/MM]
> - Cohort attribution: [install / order date]
> - Locked at: [DD/MM/YYYY by Yêu cầu bởi]
```

---

### HR-2. Brand Safety — No Religion / LGBTQ+ / Marriage trong personas, content angle

**Rule:** KHÔNG đưa religion (hijab/sholat/halal/Ramadan beyond cultural calendar mention), LGBTQ+, hoặc marriage timeline (ép cưới, delay marriage) vào persona/pain point/content angle.

**Vi phạm = block:** Output từ Mode 1/2/3 chứa concept vi phạm = drop, không ship.

**Áp dụng:** Mọi market (đã có ở CLAUDE.md). 

**Cross-link:** `knowledge-base/brand/brand-safety.md` cho chi tiết.

---

### HR-3. No Fabrication

**Rule:** KHÔNG fabricate persona/quote/data point để justify idea/concept. Hypothesis = flag rõ "cần test", không claim verified.

**Vi phạm = block:** Output có claim factual không source = drop, retry.

**Cross-link:** Existing rule trong CLAUDE.md.

---

### HR-4. Pre-mortem TRƯỚC Launch

**Rule:** Mode 1 phải có Pre-mortem session output (≥5 nguyên nhân plausible thất bại + top 2 mitigation actionable) trước khi finalize Master Plan.

**Vi phạm = block:** Master Plan thiếu Pre-mortem section = chưa finalize.

**Format:** Đọc `frameworks.md` Section A6.

---

### HR-5. Retrospective SAU Campaign

**Rule:** Mọi campaign kết thúc PHẢI có Retrospective Mode 5 với Counterfactual 5D, không chỉ "What Worked/Didn't".

**Vi phạm = block:** Skill caller (em-thu-ky, leadership) reject report.

**Format:** Đọc `frameworks.md` Section E4 (Counterfactual 5-Dimension Template).

---

### HR-6. Counterfactual Honest

**Rule:** Counterfactual 5D không được rationalize sau (post-hoc justification). Phải honest về:
- Concept lựa chọn nào lẽ ra outperform (alternative)
- Pattern echo failure không articulate diff
- Scope/Window mismatch nếu có

**Vi phạm = block:** Retrospective đọc bias = leadership reject.

---

## DEFAULTS — Override với rationale

### D-1. KOL Booking Lead Time

**Default threshold:** ≥3 tuần lead time từ brief đến KOL post.

**Source:** Project-defined data — đọc `projects/{product}/execution-thresholds.md` cho rationale.

**Override path:**
```
Articulate trong Mode 3 KOL Brief:
(a) KOC pool nào đã warm sẵn (link warm-up workflow projects/{product}/)
(b) Risk content quality nếu rush — concrete
(c) Backup nếu KOC từ chối — concrete plan
```

Fail articulate = retry hoặc dùng default.

---

### D-2. Trigger Event Decay Window

**Default formula:**
```
Time-to-trigger ↔ Budget allocation:
- ≤3 tháng (HIGH urgency)   = 100% budget potential
- 3-5 tháng (MEDIUM)        = ~70% budget
- ≥5 tháng (LOW urgency)    = ~50% budget potential
+ Trigger cận major holiday = decay +25%
+ Trigger date weekend      = sale CR -30%
```

**Override path:** Articulate hypothesis tại sao window này khác (vd "user segment X chuẩn bị sớm hơn pattern thông thường, có data support").

**Cross-link:** Mode 1 budget allocation.

---

### D-3. Brand Safety Cap — Fake-event / Drama

**Default:** Concept "fake event" / dramatic reveal cap ≤12h. Phải có "hint reassure" trước peak hoang mang.

**Source:** Past failure precedents (project-specific — đọc `projects/{product}/brand-safety-caps.md`).

**Override path:**
```
Articulate:
(a) Reveal timeline cụ thể từng cột mốc
(b) Hint reassure đặt ở đâu
(c) Backup truyền thông nếu peak hoang mang ngoài kiểm soát
(d) Brand love metric đủ chịu đựng (đo cụ thể)
```

Fail articulate = drop concept, không override.

**Cross-link:** Mode 1 Risk anticipated.

---

### D-4. Minigame Friction Rule

**Default:** ≤3 actions để complete (comment + like + tag, hoặc tương đương). NO KYC (CCCD, STK, ảnh điểm public).

**Source:** Hook Model (`frameworks.md` B3) — friction tăng = participation rate drop drastically.

**Override path:**
```
Articulate:
(a) Action thứ 4+ tạo giá trị gì cho user (UGC quality, social commitment)?
(b) Có cơ chế alt cho user không muốn vượt friction?
(c) Test nhỏ trước scale full.
```

**Cross-link:** Mode 1 Minigame concept, Mode 3 Minigame brief.

---

### D-5. Viral → Conversion Bridge SOP

**Default:** Mọi post target ≥X reach (X = `projects/{product}/execution-thresholds.md`) phải có:
- Pinned comment với CTA + link
- Retargeting pixel + custom audience setup pre-publish
- Lookalike từ engagers cho ads tiếp theo

**Source:** Reach-to-conversion bridge gap recurring.

**Override path:**
```
Pure-brand awareness post (no CTA expected) — articulate:
(a) Tại sao không cần bridge (vd brand lift study running, không tracking conversion)
(b) Lookalike vẫn setup để dùng campaign sau
```

**Cross-link:** Mode 2 Calendar (per-post checklist), Mode 3 Order Design Brief.

---

### D-6. Sale Calendar 2-Shot Pattern

**Default:** Trong campaign window, 2 sale events:
- Sale 1 (Phase 1/2): Test traction, ưu tiên ghép value-add (partnership, free chapter)
- Sale 2 (Phase 3): Tận dụng momentum, sustain 3-5d cho long-decision markets

**Cảnh báo:** Sale day rơi cuối tuần khi trigger event là weekend → CR drop.

**Override path:** 1 sale only (vd campaign brand-focus pure) — articulate logic.

---

### D-7. Creative Refresh Cadence

**Default:** Key visual không dùng quá **2 campaign liên tiếp** không refresh (mascot pose, costume, concept đổi).

**Source:** Creative fatigue pattern — top reel reach tụt mỗi lần re-use.

**Override path:**
```
Articulate:
(a) Audience fatigue đo bằng metric gì (top reel reach, ER decay)
(b) Có A/B test nào support tiếp tục dùng key visual cũ
(c) Variant nhỏ đủ refresh thay vì re-design full
```

**Cross-link:** Mode 1 Visual concept, brand-auditor review.

---

### D-8. Sentiment Realtime Monitor 2x/Day

**Default:** Trong campaign window, scan sentiment 2x/day (sáng + chiều), 50+ keyword markers (đọc setup từ `projects/{product}/`).

**Threshold escalation:**
- Spike negative sentiment >X% trong Yh → escalate Risk
- Media pickup ≥1 outlet → escalate Crisis

**X, Y project-defined.**

**Override path:** Skip monitor cho campaign ≤7d Awareness-only — articulate no-risk.

**Cross-link:** Mode 4 Mid-campaign check-in.

---

### D-9. Cobra Effect Tracking (Sale Fatigue)

**Default:** Track ARPPU non-campaign baseline. Threshold project-defined.
- Nếu ARPPU campaign < X% baseline → price anchor shift, dừng sale chồng

**Source:** Sale chồng sale → user delay purchase, ARPPU drop permanent.

**Override path:** Articulate hypothesis ARPPU shift do mix change (segment, package), không phải anchor shift.

**Cross-link:** Mode 4 mid-campaign check, Mode 5 retrospective.

---

### D-10. Booking KOL Warm-up Workflow

**Default:** Maintain permanent KOC pool với lifecycle stage:
- **Cold**: chưa contact
- **Warm**: 1-2 contact điểm chạm 4 tuần qua
- **Hot**: đã collab 1-2 lần, satisfaction high
- **Active**: đang trong campaign hiện tại

Conversion-focus campaign → ưu tiên Hot/Active. Reach-focus campaign → có thể Warm/Cold acceptable.

**Override path:** Mới enter market chưa có pool — articulate cold outreach plan + lower deliver rate expectation.

**Cross-link:** Mode 3 KOL Booking Brief, `projects/{product}/` cho KOC pool actual.

---

### D-11. Lead-time Pre-launch Checklist (T-21)

**Default:** 3 tuần trước launch phải có:
- [ ] Strategic intent doc
- [ ] Big Idea sheet (đã pass The Dreamer + Big Idea 3-Test)
- [ ] Risk anticipated (Pre-mortem ≥5 nguyên nhân)
- [ ] Content plan multi-market
- [ ] KOL booking guideline (≥3 tuần lead time — D-1)
- [ ] In-app text multi-language
- [ ] Minigame thể lệ + giải (≤3 actions friction — D-4)
- [ ] Key visual concept (refresh check — D-7)
- [ ] Sale calendar + UTM tracking riêng partnership
- [ ] KPI scope/window LOCKED (HR-1)

**Override path:** Rush campaign <2 tuần — articulate scope cắt giảm + risk acknowledgment.

---

## Bảng tổng hợp rules + threshold pointer

| Rule | Layer | Threshold pointer |
|---|---|---|
| HR-1 Lock KPI Scope | HARD | universal — block if missing |
| HR-2 Brand Safety persona | HARD | universal — drop concept |
| HR-3 No Fabrication | HARD | universal — drop output |
| HR-4 Pre-mortem before launch | HARD | universal — block Master Plan |
| HR-5 Retrospective after | HARD | universal — block close-out |
| HR-6 Counterfactual honest | HARD | universal — block report |
| D-1 KOL lead time | DEFAULT | `projects/{p}/execution-thresholds.md` |
| D-2 Trigger event decay | DEFAULT | `projects/{p}/execution-thresholds.md` |
| D-3 Fake-event cap | DEFAULT | `projects/{p}/brand-safety-caps.md` |
| D-4 Minigame friction | DEFAULT | universal default ≤3, project may tighten |
| D-5 Viral bridge SOP | DEFAULT | `projects/{p}/execution-thresholds.md` (X reach) |
| D-6 Sale 2-shot | DEFAULT | universal pattern |
| D-7 Creative refresh | DEFAULT | universal default ≤2, project may tighten |
| D-8 Sentiment monitor | DEFAULT | `projects/{p}/execution-thresholds.md` (escalation thresholds) |
| D-9 Cobra effect | DEFAULT | `projects/{p}/execution-thresholds.md` (ARPPU floor) |
| D-10 KOL warm-up | DEFAULT | `projects/{p}/` for actual KOC pool |
| D-11 Pre-launch T-21 | DEFAULT | universal checklist |

---

## Cách caller skill apply rules

**Mode 1 — Master Plan:**
- Apply HR-1 (scope lock), HR-4 (pre-mortem), HR-2 (brand safety check)
- Apply DEFAULT D-2, D-3, D-4, D-6, D-7, D-11

**Mode 2 — Content Calendar:**
- Apply DEFAULT D-5 (per-post viral bridge check), D-7

**Mode 3 — Execution Briefs:**
- Apply DEFAULT D-1 (KOL lead time), D-4 (minigame friction), D-5 (viral bridge), D-10 (warm-up)

**Mode 4 — Mid-campaign Check:**
- Apply DEFAULT D-8 (sentiment monitor), D-9 (cobra effect)

**Mode 5 — Retrospective:**
- Apply HR-5 (must do retro), HR-6 (counterfactual honest)
- Verify HR-1 lock đã không bị reframe
