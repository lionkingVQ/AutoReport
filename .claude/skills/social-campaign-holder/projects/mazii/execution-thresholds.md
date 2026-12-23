# Mazii Execution Thresholds — Default values fill vào execution-rules.md

> **DEFAULT layer** thresholds cụ thể cho Mazii. Override path articulate trong skill caller per `references/execution-rules.md`.
> Source = past 4 campaigns + Mazii market state Q2/2026.

---

## D-1. KOL Booking Lead Time

**Default:** ≥ **3 tuần** từ brief đến KOL post.

**Source:**
- Nhả Vía deliver rate 19% (>20 contact, 4 deliver) khi lead time <2 tuần
- KOC từ chối hoặc không kịp content quality

**Override path** (Mode 3 KOL Brief):
- KOC pool warm-up đã có sẵn (đọc `knowledge-base/vertical/tiktok-booking-vn-id-japan-life.md` cho pool current)
- Backup KOC nếu primary từ chối
- Risk content quality acknowledged

---

## D-2. Trigger Event Decay Window

**Mazii-specific budget allocation:**

| Time-to-trigger | Urgency | Budget allocation potential | Past evidence |
|---|---|---|---|
| ≤3 tháng | HIGH | 100% | JLPT Flex 0825 (3 mo decay): 115% KPI |
| 3-5 tháng | MEDIUM | 70% | (no Mazii datapoint mid range) |
| ≥5 tháng | LOW | 50% | Nhả Vía 0126 (5 mo decay): 64% KPI |

**Modifier:**
- Cận Tết Lunar (camp launch trong window 14d trước Tết): decay +25%
- Trigger date weekend: sale CR -30% (Nhả Vía 26/1 CN: 14 đơn vs Flex 25/8 T2: 53 đơn)

**Override path:** Hypothesis user segment X chuẩn bị sớm hơn pattern thông thường — articulate data support.

---

## D-3. Brand Safety — Fake-event / Drama Cap

**Default:**
- Concept "fake event" / dramatic reveal cap **≤12h** general
- **TW market: cap chặt hơn ≤6h** (xem `brand-safety-caps.md`)
- Phải có "hint reassure" trước peak hoang mang

**Source:**
- Better Me concept "fake death" half-day pop-up → backlash 2 tuần
- TW Re -57.7% YoY (brand love không đủ)

**Override path:**
- Reveal timeline cụ thể từng cột mốc (trước peak, peak, post-peak)
- Hint reassure đặt ở đâu (vd Phase 1 day 2 có "hint sẽ trở lại")
- Backup truyền thông nếu peak hoang mang vượt kiểm soát
- Brand love metric đo cụ thể (sentiment positive %, brand mention sentiment, NPS proxy)

Fail articulate = drop concept.

---

## D-4. Minigame Friction Rule

**Default:** ≤3 actions để complete (comment + like + tag, hoặc tương đương). NO KYC (CCCD, STK, ảnh điểm public).

**Source:**
- JLPT Flex minigame KYC version: 28 lượt total (ID = 0!)
- Nhả Vía v2 minigame cải thiện soft: 43 lượt (vẫn fail KPI nhưng better)
- Khai bút Tết minigame ≤3 actions: ER 6.25%, ngày 5 đạt 9.99%

**Override path** (Mode 3 Minigame brief):
- Action thứ 4+ tạo giá trị gì cho user (UGC quality, social commitment)?
- Có cơ chế alt cho user không muốn vượt friction?
- A/B test nhỏ trước scale full

---

## D-5. Viral → Conversion Bridge SOP

**Default:** Mọi post target ≥**100K reach** phải có:
- Pinned comment với CTA + link
- Retargeting pixel + custom audience setup pre-publish
- Lookalike từ engagers cho ads tiếp theo

**Source:**
- Punch Monkey 4.45M reach + 68K reactions nhưng iOS revenue ngày đó 3.21M (below avg)
- Cậu bé 11 tuổi 507K reach
- Better Me post tạm biệt 1.01M reach
- Cumulative ~6M reach mất CTA bridge across 4 campaigns

**Override path:**
- Pure brand awareness post (no CTA expected): articulate brand lift study running, lookalike vẫn setup

---

## D-6. Sale Calendar 2-Shot Pattern

**Default:**
- Sale 1 (Phase 1 hoặc đầu Phase 2): test traction, ưu tiên ghép value-add (partnership, free chapter)
- Sale 2 (Phase 3): tận dụng momentum, sustain 3-5d cho JP

**Source (Mazii):**
- Better Me: Sale 06-07/01 + Sale 13-14/01
- JLPT Flex: Sale 25/8 + 26/8
- Nhả Vía: Sale Honya 21-22/1 (83 đơn VN) + Sale 26-27/1 (14 đơn VN — weekend penalty)
- Tết Minicamp: 50% (11-12/2) + 60% Mùng 1 + 60% Thần Tài 24/2

**Cảnh báo:** Sale day rơi cuối tuần khi trigger weekend → CR drop -73%.

**Override path:** 1 sale only (campaign brand-focus pure) — articulate logic.

---

## D-7. Creative Refresh Cadence

**Default:** Key visual không dùng quá **2 campaign liên tiếp** không refresh.

**Source:**
- Maneki-neko key visual: JLPT Flex → Nhả Vía cùng visual (5 tháng cách nhau)
- Top reel Nhả Vía -30% reach vs JLPT Flex top reel
- 2/4 campaigns dùng cùng visual = signal fatigue

**Override path:**
- Audience fatigue đo bằng metric gì (top reel reach, ER decay) → có data support tiếp tục
- Variant nhỏ đủ refresh thay vì re-design full (vd mascot cùng base, costume khác)

---

## D-8. Sentiment Realtime Monitor

**Default:** Trong campaign window, scan 2x/day (sáng + chiều).

**Markers cần track:** ≥50 keyword markers — Mazii pool example:
- Brand: "Mazii", "Maziiko", "@maziivn", "@mazii_jp"
- Negative: "lừa đảo", "scam", "tệ", "fail", "broken", brand sentiment markers per market
- Comparison: "[competitor1]", "[competitor2]" + comparative phrases
- Cultural sensitivity: religion/LGBTQ+/marriage markers (red flag check)

**Threshold escalation:**
- **Issue → Risk**: spike negative sentiment >**30%** trong **4h**
- **Risk → Crisis**: media pickup ≥1 outlet HOẶC viral negative >**500K** reach
- Crisis → war-room (đọc `knowledge-base/brand/brand-safety.md` SCCT)

**Source:**
- Better Me backlash kéo >2 tuần — phát hiện chậm qua post-mortem, không có scan realtime

**Override path:** Skip scan cho campaign ≤7d Awareness-only — articulate no-risk profile.

---

## D-9. Cobra Effect Tracking (Sale Fatigue)

**Default:** ARPPU non-campaign baseline tracked monthly.
- Threshold: nếu ARPPU campaign < **80%** non-camp baseline → price anchor shift, dừng sale chồng

**Source:**
- ARPPU iOS Feb 2026 = 452K vs target 585K (-23%)
- 75% ngày T1+T2/2026 có sale (Better Me + Nhả Vía + Tết liên tiếp) — sale fatigue

**Override path:** Articulate hypothesis ARPPU shift do mix change (segment, package), không phải anchor shift — cần data support.

---

## D-10. Booking KOL Warm-up Workflow

**Default:** Maintain permanent KOC pool 4 stages (Cold / Warm / Hot / Active).
- Cold: chưa contact
- Warm: 1-2 contact điểm chạm 4 tuần qua
- Hot: đã collab 1-2 lần, satisfaction high
- Active: đang trong campaign hiện tại

**Mazii ROI evidence:**
- Mã NHAVIA 17 đơn (warmed) vs MAZII 6 đơn (ad-hoc)
- ROI Hot/Active KOC ~2.8x Cold/Warm

**Conversion-focus campaign:** ưu tiên Hot/Active.
**Reach-focus campaign:** Warm/Cold acceptable.

**Override path:** New market entry chưa có pool — articulate cold outreach plan + lower deliver rate expectation (~20%).

**Pool actual:** Đọc `knowledge-base/insights/booking-{market}.md`.

---

## D-11. Pre-launch Checklist T-21

**Mazii defaults:** Đọc list chuẩn trong `references/execution-rules.md` D-11.

**Mazii-specific additions:**
- [ ] Brand voice zone defined cho key concept (🟢 / 🟡 / 🔴)
- [ ] Cộng đồng in-app: confirm có owner cho campaign này không (nếu không → KPI in-app community = 0, không set target unrealistic)
- [ ] TikTok: confirm KHÔNG include channel này cho đến khi Q4/2026 (channel chưa hoạt động)

---

## Bảng quick-ref thresholds

| Rule | Default Mazii | Override allowed? |
|---|---|---|
| KOL lead time | ≥3 tuần | YES — articulate warm pool |
| Trigger decay 3mo | 100% budget | NO (HIGH urgency) |
| Trigger decay 5mo | 50% budget | YES — hypothesis user prep sớm |
| Weekend trigger | -30% sale CR expected | NO (factual baseline) |
| Fake-event cap general | ≤12h | YES — full articulate |
| Fake-event cap TW | ≤6h | NO (brand safety hard cap) |
| Minigame friction | ≤3 actions | YES — articulate value-add |
| Viral bridge threshold | ≥100K reach | YES — pure brand awareness |
| Creative refresh | ≤2 camp liên tiếp | YES — fatigue measured |
| Sentiment escalate | >30% negative trong 4h | NO (auto escalation rule) |
| ARPPU floor | <80% non-camp baseline | YES — mix change hypothesis |
| KOC pool stage | Hot/Active for conversion | YES — new market entry |

---

## Maintenance

Sau mỗi retrospective Mode 5, update file này nếu:
- Threshold cần tighten (vd campaign mới fail với lead time 3 tuần → cân nhắc tăng lên 4 tuần)
- Threshold cần loose (vd minigame 4-action work tốt → cân nhắc loose default)
- Markers sentiment update (đối thủ đổi tên, market mới, ...)

Update format: ghi date update + rationale + source data.
