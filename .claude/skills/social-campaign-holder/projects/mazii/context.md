# Mazii Context — Project Info cho Social Campaign Holder

> Project-specific context cho Mazii. File này là entry point cho skill khi run cho Mazii.
> Đổi product: copy `projects/_template/` thành `projects/{new-product}/`, fill 6 files tương tự.

---

## 1. Sản phẩm cơ bản

- **Tên app**: Mazii — Ứng dụng từ điển, học tiếng Nhật
- **Nền tảng**: Android, iOS, Web
- **Định vị 2026**: "Siêu ứng dụng học tiếng Nhật" (tái định vị từ Q4/2025)
- **Linh vật**: Maziiko (vui vẻ, hài hước, thông minh)
- **Pricing**: Khác nhau theo market; ID có giá riêng thấp hơn (đang plan tăng 20%)

---

## 2. Markets

5 markets chính (cộng cột "Others" trong reports gộp market nhỏ):

| Market | Status | Me/Re chấp nhận | Ưu tiên 2026 |
|---|---|---|---|
| JP | Mature | < 30% | Tối ưu hiệu suất |
| VN | Mature | < 30% | Scale partnership |
| TW | Growth | < 60% | Mở rộng payment + tối ưu CPI |
| ID | Growth | < 50% | Tăng giá + scale volume |
| US (EN) | GTM | < 120% | Build brand + tối ưu CPI |

**Đọc chi tiết:** `knowledge-base/strategy/global.md`, `knowledge-base/strategy/positioning-{market}.md`.

---

## 3. North Star Metric (NSM)

**Hiện chưa có NSM official.** Candidate (cần leadership confirm):
- "Số ngày học liên tục/user/tháng" (đo cả engagement + retention + revenue indirect)
- "Lessons completed/user/tháng" (Activation + Adoption proxy)

→ Mode 1 Step 2 (KPI tier set) flag rõ "Campaign này KHÔNG move NSM official (chưa lock), justify gián tiếp qua proxy metric X".

---

## 4. Brand Voice & Positioning

- Đọc `knowledge-base/brand/brand-voice-mazii.md` cho brand voice
- Đọc `knowledge-base/brand/content-playbook-mazii.md` cho 4 validated content formulas
- Đọc `knowledge-base/brand/voice-zones.md` cho 🟢/🟡/🔴 zones

**Linh vật Maziiko:** Mèo cosplay anime characters (Gojo, Sukuna...) — reference sheet "Order 20 mascot" trong camp New Year Better Me.

---

## 5. Team Capacity (cập nhật 04/2026)

- Team 9+ người, phân chia theo chức năng
- **Chưa có năng lực Reel/Video** — dự kiến T5/2026 mới sản xuất Reel thường xuyên
- Hiện 89% content là Photo
- Budget ME 2025: 310-576M/tháng; 2026 dự kiến +10-20%

**Implication:** Trước T5/2026, mọi plan campaign Reel-heavy cần phase approach (test 1-2 Reel, không scale 5 markets × 3 platforms Reel cùng lúc).

**Đọc live:** `knowledge-base/resources/global.md`.

---

## 6. Channel Mix Matrix — Mazii validated

| Channel | Role cố định | Benchmark | Notes |
|---|---|---|---|
| FB Page VN main | Money post emotional + UGC | 1 viral / camp = 30-50% reach | Pareto cực đoan |
| TW IG Reels | Stable money channel | 30+ reels/tháng aggregate viral 網絡 | 55-63% reach cross-market |
| ID IG | UGC user-share-score | Low friction, authentic | Văn hoá Hồi giáo cần check brand safety |
| EN IG | Anime/meme viral | Reach lớn nhưng KHÔNG follower growth | Cảnh báo Growth/Viral archetype |
| In-app banner+popup | Direct conversion | Always-on | Coordinate In-App Marketing skill |
| Booking KOL warmed-up | Conversion proof | 17 đơn/mã (vs 6 ad-hoc) | Pool warm-up ngày càng quan trọng |
| Minigame social | UGC catalyst | Comment+like only, NO KYC | Friction rule D-4 |
| Push notification | Reminder | Phase 2 + 3 trigger | Coordinate In-App |
| Cộng đồng in-app | UGC + retention | RECURRING FAIL 3 camp liên tiếp | Cần owner full-time, đề xuất move sang In-App skill |
| TikTok | (CHƯA HOẠT ĐỘNG) | Zero presence | Build channel pre-Q4/2026 |

---

## 7. Cross-references trong project

| Cần gì | Đọc file |
|---|---|
| Archetypes Mazii (7 archetypes) | `archetypes.md` (cùng folder) |
| Hook formula đã validated by market | `hooks-by-market.md` |
| Threshold cụ thể cho execution rules | `execution-thresholds.md` |
| Past campaign benchmarks (4 campaigns) | `benchmarks.md` |
| Brand safety caps Mazii precedents | `brand-safety-caps.md` |
| Insights cross-campaign | `Reports/Campaigns/*` (raw deep-dives) |
| Brand voice + content playbook | `knowledge-base/brand/` |
| Market positioning per market | `knowledge-base/strategy/positioning-{market}.md` |
| Team resources, budget | `knowledge-base/resources/global.md` |
| Competitor info | `knowledge-base/vertical/competitors.md` |

---

## 8. Output format Mazii — Header chuẩn

Mọi output (Master Plan / Calendar / Brief / Mid-check / Retro) header:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[OUTPUT TYPE] — [Campaign Name]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

> Report Date: [DD/MM/YYYY]
> Period: [DD/MM/YYYY - DD/MM/YYYY]
> Archetype: [...]
> Markets: [VN / JP / ID / TW / EN]
> Platforms: [FB / IG / TikTok / In-app]
> Phân tích bởi: Claude Code (Social Campaign Holder)
> Yêu cầu bởi: [Vị trí - Tên]
```

**Templates chi tiết per mode** đã chuyển vào `archetypes.md` workflow section.

---

## 9. Ngôn ngữ

- Output Vietnamese có dấu (theo CLAUDE.md rule)
- Thuật ngữ chuyên ngành (CPI, ROAS, CR, ASO, ER...) giữ tiếng Anh
- Brief KOL/Designer: tiếng Việt + reference visual nếu cần

---

## 10. Data file structure (`Raw Data/Campaigns/`)

Sheet typical trong xlsx campaign cũ:

| Sheet | Nội dung | Khi nào đọc |
|---|---|---|
| Master Plan / Masterplan | Timeline, mục đích, mục tiêu 3 tầng | Mode 1 reference |
| KPI Tracking | Daily KPI by market by phase | Mode 4, 5 |
| TỔNG KẾT CAMP | Retrospective có sẵn | Mode 5 reference (không lặp lại) |
| Checklist | Gantt task list | Mode 1 reference timeline |
| Order des | Brief thiết kế | Mode 3 reference |
| Research đối thủ | Competitive scan | Mode 1, 3 |
| {Market}_Owned | Content plan per market | Mode 2 reference |
| {Market}_Booking | KOL booking | Mode 3 reference |
| {Market}_Seeding | Seeding groups | Mode 3 reference |
| Minigame | Thể lệ, giải thưởng | Mode 1, 3 reference |
| Dự trù chi phí | Budget allocation | Mode 1, 5 reference |
| Idea KV | Concept visual direction | Mode 1, 3 reference |

**4 campaign files hiện có:**
- `[Mazii] Campaign - New Year Help ___ Better Me.xlsx` — Cultural moment + Brand repositioning
- `[Mazii] JLPT Flex Điểm Campaign 0825.xlsx` — Post-event harvest (kỳ T7/2025)
- `[Mazii] Campaign Nhả vía đỗ đạt 0126.xlsx` — Post-event harvest (kỳ T12/2025)
- `[Mazii] Minicamp Tết Nguyên đán 2026.xlsx` — Cultural moment

**Phân tích chi tiết 4 file:** `Reports/Campaigns/all_campaigns_all_*deep-dive*.md`.
