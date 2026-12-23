# {Product} Execution Thresholds

> **DEFAULT layer** thresholds cụ thể cho {Product}. Override path articulate trong skill caller per `references/execution-rules.md`.
> Source = past campaigns + market state.

---

## D-1. KOL Booking Lead Time

**Default:** ≥ [X] tuần từ brief đến KOL post.

**Source:** [Past evidence — vd "Camp X deliver rate Y% khi lead time <Z tuần"]

**Override path:**
- KOC pool warm-up đã có sẵn
- Backup KOC nếu primary từ chối
- Risk content quality acknowledged

---

## D-2. Trigger Event Decay Window

**Budget allocation:**

| Time-to-trigger | Urgency | Budget allocation |
|---|---|---|
| ≤ X tháng | HIGH | 100% |
| X-Y tháng | MEDIUM | [%] |
| ≥ Y tháng | LOW | [%] |

**Modifier:**
- [Cận major holiday window]: decay +Z%
- Trigger date weekend: sale CR -W% [evidence]

**Override path:** Hypothesis user prep sớm/muộn pattern thông thường — articulate data support.

---

## D-3. Brand Safety — Fake-event Cap

**Default:**
- Fake-event general cap: ≤ [X]h
- [Market specific tighter]: ≤ [Y]h
- Phải có hint reassure trước peak

**Source:** [Past failure precedent if any]

**Override path:**
- Reveal timeline cụ thể từng cột mốc
- Hint reassure đặt ở đâu
- Backup truyền thông
- Brand love metric đo cụ thể

Fail articulate = drop concept.

---

## D-4. Minigame Friction Rule

**Default:** ≤ 3 actions để complete. NO KYC.

**Source:** [Past evidence — friction level vs participation rate]

**Override path:**
- Action thứ 4+ tạo giá trị gì cho user?
- Cơ chế alt cho user không muốn vượt friction?
- A/B test nhỏ trước scale

---

## D-5. Viral → Conversion Bridge SOP

**Default:** Mọi post target ≥ [X] reach phải có:
- Pinned comment với CTA + link
- Retargeting pixel + custom audience setup
- Lookalike từ engagers cho ads tiếp

**Source:** [Reach-to-conversion gap evidence]

**Override path:**
- Pure brand awareness post (no CTA expected): articulate brand lift study running

---

## D-6. Sale Calendar 2-Shot Pattern

**Default:**
- Sale 1 (Phase 1/2): test traction
- Sale 2 (Phase 3): tận dụng momentum, sustain X-Y ngày

**Cảnh báo:** [Weekend trigger penalty / Other]

**Override path:** 1 sale only — articulate logic.

---

## D-7. Creative Refresh Cadence

**Default:** Key visual không dùng quá [X] campaign liên tiếp không refresh.

**Source:** [Past visual reach decay evidence]

**Override path:**
- Audience fatigue đo bằng metric gì
- Variant nhỏ đủ refresh thay vì re-design full

---

## D-8. Sentiment Realtime Monitor

**Default:** Scan [X]x/day trong campaign window.

**Markers cần track:** [≥50 keyword markers]

**Threshold escalation:**
- Issue → Risk: spike negative >[X]% trong [Y]h
- Risk → Crisis: media pickup ≥1 outlet HOẶC viral negative >[Z] reach

**Override path:** Skip cho campaign ≤7d Awareness-only.

---

## D-9. Cobra Effect Tracking

**Default:** ARPPU non-camp baseline tracked monthly.
- Threshold: ARPPU campaign < [X]% baseline → price anchor shift

**Source:** [Past ARPPU drift evidence]

**Override path:** Articulate ARPPU shift do mix change, không anchor shift.

---

## D-10. Booking KOL Warm-up Workflow

**Default:** Maintain permanent KOC pool 4 stages.

**ROI evidence:** [Hot/Active vs Cold/Warm ratio]

**Conversion-focus:** Hot/Active. **Reach-focus:** Warm/Cold acceptable.

**Override path:** New market entry — cold outreach plan + lower deliver rate (~20%).

**Pool actual:** [path tới KB booking].

---

## D-11. Pre-launch Checklist T-21

**Defaults:** Đọc `references/execution-rules.md` D-11.

**{Product}-specific additions:**
- [ ] [Item project-specific 1]
- [ ] [Item project-specific 2]

---

## Bảng quick-ref thresholds

| Rule | Default {Product} | Override allowed? |
|---|---|---|
| KOL lead time | ≥X tuần | YES — articulate warm pool |
| ... | ... | ... |

---

## Maintenance

Sau mỗi retrospective Mode 5, update file này nếu threshold cần tighten/loose. Format: date update + rationale + source data.
