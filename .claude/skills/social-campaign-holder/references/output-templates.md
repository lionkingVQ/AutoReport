# Output Templates — Social Campaign Holder (dùng chung mọi dự án)

> Reference cho Social Campaign Holder khi xuất bất kỳ mode nào. Đây là **khung output**, không chứa số liệu hay thông tin của một dự án cụ thể.
> Thông tin dự án (sản phẩm, thị trường, benchmark, ngưỡng, hook) → `projects/<mã dự án>/`.
> Tách ra từ file project-context cũ ngày 02/08/2026 (kế hoạch agnostic P7-4): 91% file đó là mẫu output dùng chung, 9% là project context vốn đã có bản riêng trong `projects/mazii/` — hai nguồn sự thật.

---

## Cấu trúc output chuẩn — 5 Modes

### 2.1 Mode 1: Master Plan Template

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
MASTER PLAN — [Tên campaign]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

> Report Date: [DD/MM/YYYY]
> Period (Campaign timeline): [DD/MM/YYYY - DD/MM/YYYY] ([X] ngày)
> Archetype: [...]
> Markets: [VN / JP / ID / TW / EN]
> Platforms: [FB / IG / TikTok / In-app]
> Phân tích bởi: Claude Code (Social Campaign Holder)
> Yêu cầu bởi: [Vị trí - Tên]

## 1. Mục đích chiến dịch
- [Mục đích 1 — ví dụ: "Đẩy mạnh định vị mới của sản phẩm"]
- [Mục đích 2 — ví dụ: "Tăng mức độ tương tác với thương hiệu"]
- [Mục đích 3 — ví dụ: "Thúc đẩy doanh thu"]
- [Mục đích 4 — nếu có, ví dụ: "Tăng gắn kết user"]

## 2. Mục tiêu chiến dịch — KPI 3 tầng

### 2.1 Kinh doanh
| Chỉ số | Kế hoạch | Baseline (YoY hoặc liền kỳ) | Failure threshold |
|--------|----------|----------------------------|-------------------|
| Orders | [X] | [Y] | < [N]% kế hoạch phase 1 |
| ARPU / ARPPU | [X VND] | [Y VND] | |
| RE (Doanh thu) | [X VND] | [Y VND] | |
| CR_Tổng | [X%] | [Y%] | |
| CR_NU | [X%] | [Y%] | |
| Chi phí / Me | [X VND] | [Y VND] | |
| Me/Re | [X%] | [Y%] | |

### 2.2 Marketing
| Chỉ số | Kế hoạch | Baseline |
|--------|----------|----------|
| NU (New Users) | [X] | [Y] |
| Total Users | [X] | [Y] |

### 2.3 Truyền thông
| Chỉ số | Kế hoạch | Baseline |
|--------|----------|----------|
| Mentions | [X] | [Y] |
| Reach | [X] | [Y] |
| Engagement | [X] | [Y] |
| Booking (số post KOL) | [X] | [Y] |

## 3. Đối tượng mục tiêu
| Market | Primary audience | Funnel stage | Messaging angle |
|--------|-----------------|--------------|-----------------|
| VN | [...] | [...] | [...] |
| JP | [...] | [...] | [...] |
| ID | [...] | [...] | [...] |
| TW | [...] | [...] | [...] |
| EN | [...] | [...] | [...] |

## 4. Big Idea & Key Message
- **Big Idea**: [1-2 câu mô tả concept cốt lõi]
- **Key Message VN**: [...]
- **Key Message JP**: [...]
- **Key Message TW**: [...]
- **Key Message ID**: [...]
- **Key Message EN**: [...]

## 5. Phases
| Phase | Duration | Tên phase | Mục tiêu phase | Content count estimate |
|-------|----------|-----------|----------------|------------------------|
| Pre-Launch | [X ngày] | Teaser | [Build hype] | [X posts] |
| Phase 1 | [X ngày] | [Tên] | [...] | [X posts] |
| Phase 2 | [X ngày] | [Tên] | [...] | [X posts] |
| Phase 3 | [X ngày] | [Tên] | [...] | [X posts] |
| Wrap-up | [X ngày] | Closure | [Final CTA] | [X posts] |

## 6. Budget Allocation
| Channel | Budget (VND) | % tổng | Expected output |
|---------|-------------|--------|-----------------|
| KOL Booking | [X] | [Y%] | [Z KOL posts, Z reach] |
| Seeding | [X] | [Y%] | [Z groups, Z reach] |
| Design external (nếu có) | [X] | [Y%] | [Z assets] |
| Minigame prize | [X] | [Y%] | [Z giải thưởng] |
| Other (PR, community) | [X] | [Y%] | [...] |
| **Tổng** | [X] | 100% | |

## 7. Approval Matrix
| Item | Approver | Deadline |
|------|----------|----------|
| Master Plan (file này) | Sếp | Trước Pre-Launch [X] ngày |
| Content Direction (từng bài) | Social Media Leader | Trước post 2 ngày |
| KOL List (final) | Sếp + Leader MKT | Trước Phase 1 [X] ngày |
| Budget Allocation | Sếp | Cùng Master Plan |
| Visual Key Assets | Brand Auditor + Sếp | Trước Launch 3 ngày |
| Copy hoàn chỉnh | Social Media Leader | Trước post 1 ngày |

## 8. Minigame Concept (nếu có)
- **Tên minigame**: [...]
- **Thể lệ**: [cụ thể, ngắn gọn]
- **Thời gian diễn ra**: [DD/MM - DD/MM]
- **Giải thưởng**: [chi tiết — giải nhất / giải nhì / giải khuyến khích]
- **Cách tham gia**: [Step 1, Step 2, Step 3]
- **Kênh publish**: [Social / In-app popup / Cả hai]
- **Metric đo**: [Số người tham gia, UGC tạo ra, CTR từ minigame]
- **Handoff technical**: [Phần nào cần In-App Marketing Specialist làm: popup code, deep link, in-app community...]

## 9. Resource Estimate & Reality Check
- **Tổng content pieces** (all markets × platforms × phases): [X]
- **Thời gian sản xuất ước tính**: [Y tuần]
- **Team capacity hiện tại**: [đọc từ knowledge-base/resources/global.md]
- **Reality check**: [Khả thi / Cần phase / Cần giảm scope] — [lý do cụ thể]
- **Nếu cần giảm scope**: [đề xuất 1 trong 3 option: giảm market, giảm platform, phase approach]
```

### 2.2 Mode 2: Content Calendar Template (per market)

```
## Content Calendar — [Campaign Name] — [Market: VN/JP/ID/TW/EN]

| Phase | Ngày | Giờ | Platform | Format | Content Direction | Brief → | Status |
|-------|------|-----|----------|--------|-------------------|---------|--------|
| Pre-Launch | DD/MM | 8h | FB | Photo | [Angle + key message] | Copywriter | Draft |
| Pre-Launch | DD/MM | 20h | IG | Reel | [...] | Copywriter | Draft |
| Phase 1 | DD/MM | 8h | FB | Carousel | [...] | Copywriter | Draft |
| ... | ... | ... | ... | ... | ... | ... | ... |

**Cross-Platform Adaptation (concept level)**:
| Concept | FB | IG | TikTok |
|---------|-----|-----|--------|
| [Concept 1] | [Photo + caption dài] | [Reel 30s] | [Series ep.1] |
| [Concept 2] | [...] | [...] | [...] |
```

### 2.3 Mode 3: Execution Brief Templates

**Order Design Brief** (theo format "Order des" của team design):
```
## Order Design — [Campaign Name]

| STT | Ngôn ngữ | Kích thước | Tên ảnh | Chính 1 | Chính 2 | Chính 3 | Background/Theme | Element chính | Element phụ | Ref |
|-----|---------|-----------|---------|---------|---------|---------|------------------|---------------|-------------|-----|
| 1 | VN | 1200x1200 | Key visual | [...] | [...] | [...] | [...] | [...] | [...] | [Figma link] |
| 2 | JP | 1200x1200 | Key visual | [...] | [...] | [...] | [...] | [...] | [...] | [...] |
| 3 | TW | 1200x1200 | Key visual | [...] | [...] | [...] | [...] | [...] | [...] | [...] |
| ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |
```

**KOL Booking Brief**:
```
## Booking Brief — [Campaign Name]

Budget: [X VND]
Market: [VN / ID / TW / ...]
Số KOL target: [X]
Phase post: [Phase 1 / 2 / 3]

### Nội dung KOL share
- Angle 1: [...]
- Angle 2: [...]

### Guideline
- Phải có: [brand mention, CTA cụ thể, mã giảm giá]
- Không được: [tránh over-sell, tránh chủ đề sensitive, tránh compare đối thủ]

### Mã giảm giá (coordinate với Monetization Specialist)
- Mã [Code]: [số lượng] — giảm [%] — hạn [DD/MM]

### Tiêu chí chọn KOL
- Niche: [học tiếng Nhật / anime / du học / ...]
- Audience quality: [> X% VN engagement, organic]
- Brand fit: [tone phù hợp, không scandal]

### Metric đánh giá
- Reach target per KOL: [X]
- ER target: [Y%]
- Conversion qua mã: [Z]

### Handoff team
- Booking Team negotiate + payment + tracking
- Campaign Holder review content trước khi KOL post (có đúng direction không)
```

**Seeding Plan**:
```
## Seeding Plan — [Campaign Name] — [Market]

### List groups target
| STT | Tên group | Số thành viên | Tương tác TB | Đặc điểm | Content seed angle | Timing |
|-----|----------|---------------|--------------|----------|-------------------|--------|
| 1 | [...] | [X] | [Y] | [học JLPT N3] | [học thuật] | Phase 1 |
| 2 | [...] | [X] | [Y] | [anime fan] | [fun + culture] | Phase 2 |

### Content seed direction (3 angles)
- **Học thuật**: [direction — tips JLPT, ngữ pháp khó, resources]
- **Emotional**: [direction — câu chuyện người học, thành công, thất bại]
- **Fun**: [direction — meme tiếng Nhật, văn hoá Nhật, anime]

### Seeding guideline
- Không lộ brand trong 3 post đầu
- Tạo thảo luận tự nhiên (câu hỏi, chia sẻ cá nhân)
- Drop sản phẩm như giải pháp khi user comment hỏi
- Mỗi group max 2 post/tuần (tránh spam)
- Nếu admin group hỏi → confirm là user thật, không phải marketing
```

### 2.4 Mode 4: Mid-Campaign Check-in Template

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
MID-CAMPAIGN CHECK-IN — [Tên campaign] — Phase [X]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

> Date: [DD/MM/YYYY]
> Phase review: Phase [X] ([DD/MM - DD/MM])
> Yêu cầu bởi: [Vị trí - Tên]

## 1. Phase [X] — Actual vs Target

### 1.1 Kinh doanh
| Chỉ số | Kế hoạch phase | Thực đạt | % | Delta YoY (nếu có) |
|--------|---------------|----------|---|-------------------|
| Orders | [X] | [Y] | [Z%] | [...] |
| Doanh thu | [X] | [Y] | [Z%] | [...] |
| NU | [X] | [Y] | [Z%] | [...] |

### 1.2 Breakdown per market
| Market | Doanh thu thực | vs Kế hoạch | Vấn đề (nếu có) |
|--------|---------------|-------------|-----------------|
| VN | [...] | [X%] | [...] |
| JP | [...] | [X%] | [...] |
| ID | [...] | [X%] | [...] |
| TW | [...] | [X%] | [...] |

## 2. Variance Analysis
- **Gap gốc**: [Lý do chính — content fail / timing sai / audience sai / external factor]
- **Hypothesis 1**: [cụ thể, có evidence]
- **Hypothesis 2**: [...]
- **Hypothesis 3**: [...]

## 3. Decision Recommendation

### Verdict: [Tiếp tục / Adjust / Stop]
- ≥ 80% Primary KPI → **Tiếp tục plan cũ**
- 50-80% → **Adjust** (đề xuất thay đổi content direction / format / timing)
- < 50% → **Stop** (hỏi user: pivot / kill / tiếp với expectation thấp)

### Nếu Adjust — Adjustment Brief cho Phase [X+1]
- Thay đổi 1: [từ ABC → XYZ — lý do]
- Thay đổi 2: [...]
- KPI adjusted: [new target phase X+1]

### Nếu Stop — Options cho user
- Option A: Pivot concept (chi tiết: concept mới, timeline, budget impact)
- Option B: Kill camp (chi tiết: wrap-up steps, communication)
- Option C: Tiếp với expectation thấp (chi tiết: new target, resource giảm)

## 4. Dấu hiệu cảnh báo (early warning)
[Nếu thấy dấu hiệu này xuất hiện tiếp trong phase X+1 → quay lại Mid-Campaign Check-in]
- [...]
- [...]
```

### 2.5 Mode 5: Retrospective — TỔNG KẾT CAMP Template

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TỔNG KẾT CAMP — [Tên campaign]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

> Campaign: [Tên]
> Period: [DD/MM - DD/MM]
> Report Date: [DD/MM/YYYY]
> Nguồn data: [Raw Data path / KPI Tracking sheet / Social Media Specialist report]
> Phân tích bởi: Claude Code (Social Campaign Holder)
> Yêu cầu bởi: [Vị trí - Tên]

## 1. Kinh doanh

| Hạng mục | All | VN | JP | ID | TW | Others |
|----------|-----|-----|-----|-----|-----|--------|
| Doanh thu Camp | [X] | [X] | [X] | [X] | [X] | [X] |
| % thực đạt | [X%] | [X%] | [X%] | [X%] | [X%] | [X%] |
| Cùng kỳ năm trước | [Y] | [Y] | [Y] | [Y] | [Y] | [Y] |
| % tăng trưởng YoY | [Z%] | [Z%] | [Z%] | [Z%] | [Z%] | [Z%] |
| Số đơn | ... | ... | ... | ... | ... | ... |
| ARPPU | ... | ... | ... | ... | ... | ... |
| CR_Tổng | ... | ... | ... | ... | ... | ... |
| CR_NU | ... | ... | ... | ... | ... | ... |
| Chi phí | ... | ... | ... | ... | ... | ... |

**Đánh giá theo market** (khách quan, không bias):
- VN: [Nhận xét + key learning, tránh từ "đáng kể", "bright spot", "red flag"]
- JP: [...]
- ID: [...]
- TW: [...]

## 2. Marketing

| Hạng mục | All | VN | JP | ID | TW | Others |
|----------|-----|-----|-----|-----|-----|--------|
| NU | [X] | [X] | [X] | [X] | [X] | [X] |
| Total User | ... | ... | ... | ... | ... | ... |

## 3. Truyền thông

| Hạng mục | Thực đạt | Kế hoạch | % |
|----------|----------|----------|---|
| Tổng tiếp cận | [X] | [X] | [X%] |
| - Social | [X] | - | - |
| - Booking | [X] | - | - |
| - Seeding | [X] | - | - |
| Mentions | [X] | [X] | [X%] |
| Engagement | [X] | [X] | [X%] |

## 4. Budget Actual vs Plan

| Channel | Plan | Actual | Variance | Cost efficiency |
|---------|------|--------|----------|-----------------|
| KOL Booking | [X] | [Y] | [Z%] | [Cost/reach hoặc Cost/conversion] |
| Seeding | ... | ... | ... | ... |
| Design external | ... | ... | ... | ... |
| Minigame prize | ... | ... | ... | ... |
| Other | ... | ... | ... | ... |
| **Tổng** | ... | ... | ... | Me/Re = [X%] |

## 5. Chi tiết Booking
- Số KOL thực tế: [X] / [Target Y]
- Budget đã dùng: [X VND] / [Plan Y VND]
- Post hiệu quả nhất: [KOL name] — [Reach], [ER], [Conversion qua mã]
- Post kém: [KOL name] — [lý do: fit không tốt / timing sai / content khác brief]

## 6. Chi tiết Minigame (nếu có)
- Số người tham gia: [X] / [Target Y]
- UGC tạo ra: [X posts]
- Chất lượng UGC: [đánh giá — organic vs forced]
- Market tham gia tốt nhất: [...]
- Market tham gia kém: [...] — [lý do]

## 7. Cross-campaign Comparison (bắt buộc nếu có camp cùng archetype trước)

| Chỉ số | Camp hiện tại | Camp trước ([tên, date]) | % thay đổi |
|--------|---------------|-------------------------|-----------|
| Doanh thu | [X] | [Y] | [Z%] |
| Orders | ... | ... | ... |
| ARPPU | ... | ... | ... |
| NU | ... | ... | ... |
| Me/Re | ... | ... | ... |

**Phân tích variance**:
- [Tại sao doanh thu khác — concept / execution / timing / market condition / competitor action]
- [Tại sao ARPPU khác — pricing change / segment change / cơ cấu gói]
- [Tại sao NU khác — channel mix / creative / budget allocation]

## 8. What Worked / Didn't Work / Key Learnings

### What Worked
[Cụ thể, có data. VD: "Minigame VN đạt 5.6% ER vượt benchmark Engage pillar" không phải "Minigame thành công"]

### What Didn't Work
[Cụ thể, có root cause. VD: "TW booking 5 KOL nhưng chỉ 2 post đạt > 10K reach do chọn KOL niche quá hẹp" không phải "TW fail"]

### Key Learnings
[Actionable, áp dụng được cho camp tiếp theo. Mỗi learning có: Observation → Hypothesis → Action đề xuất]

## 9. Playbook Update

### Update `references/campaign-archetypes.md`
- Archetype [X] — Lessons Learned section:
  - [Learning 1]
  - [Learning 2]

### Update KB
- `knowledge-base/insights/social-media-{market}.md`:
  - [Insight + Type + Confidence + Source]

### Cập nhật `projects/<mã dự án>/benchmarks.md`
- Benchmark numbers per archetype: [update nếu có benchmark mới]
```

---

## 3. Past Campaign Benchmarks (từ 4 file Raw Data/Campaigns/)

Dùng để cross-campaign benchmarking trong Mode 1 (setting target) và Mode 5 (comparison).

### 3.1 JLPT Results archetype

| Camp | Period | Duration | Doanh thu | Orders | ARPPU | NU | Me/Re |
|------|--------|----------|-----------|--------|-------|-----|-------|
| Flex Điểm 0825 | 20-30/08/2025 | 10 ngày | 651M (86% KH 760M) | 1,108 (76% KH 1,455) | 424K (81% KH) | 29K (116% KH 25K) | ~20% |
| Nhả Vía Đỗ Đạt 0126 | 21-31/01/2026 | 11 ngày | 598M (64% KH 936M) | 879 (55% KH 1,600) | 456K | 23K (57% KH 40K) | — |

**Cross-campaign Nhả Vía vs Flex Điểm**: Doanh thu -8.3%, Orders -20.7%, ARPPU +7.6%, NU -21.1% → khách ít hơn nhưng chi nhiều hơn.

### 3.2 Seasonal/Cultural archetype

| Camp | Period | Duration | Markets | Doanh thu | Orders | Me/Re |
|------|--------|----------|---------|-----------|--------|-------|
| New Year Better Me | 05-20/01/2026 | 16 ngày | VN/JP/ID/TW/Others | 522M (72% KH 730M) | 1,170 (67% KH 1,759) | 35% |
| Minicamp Tết 2026 | 10-26/02/2026 | 17 ngày | VN/TW | 450M plan | 900 plan | — |

**Reach benchmark**: New Year plan 7M, actual 4.3M (62%) — reach thường dưới plan 30-40%.

---

## 6. Competitor Campaign Patterns (từ sheet "Research đối thủ")

**Riki** — Campaign "Thợ săn tiền thưởng JLPT" (08/2025):
- Concept: "Thợ săn" + cuộc thi giải thưởng tiền mặt
- Timeline: 18/08 - 05/09 (booming từ 21/08)
- Tuyến bài: Nhận thức → Niềm tin → Chuyển đổi
- Keyword SEO: "học tiếng nhật", "jlpt", "học tiếng nhật online"

**Dũng Mori** — Campaign "Báo điểm thi JLPT - Nhận thưởng nóng" (08/2025):
- Concept: Vinh danh học viên
- Timeline: 20-29/08 (9 bài ngày 24, 11 bài ngày 25)
- Chủ yếu chạy conversion
- Đánh giá: Fail execution — không cập nhật kết quả vinh danh

→ Khi chạy JLPT Results archetype, tránh concept "vinh danh học viên" nếu không có setup execute chắc chắn.

---

## 7. Team capacity notes (tính đến 04/2026)

Đọc live từ `knowledge-base/resources/global.md`. Tóm tắt:
- Team 9+ người, phân chia theo chức năng
- **Chưa có năng lực Reel/Video** — dự kiến T5/2026 mới sản xuất Reel thường xuyên
- Hiện 89% content là Photo
- Budget ME 2025: 310-576M/tháng; 2026 dự kiến +10-20%

**Implication cho Campaign Holder**: Trước T5/2026, mọi plan campaign Reel-heavy cần phase approach (test 1-2 Reel, không scale 5 markets × 3 platforms Reel cùng lúc).

---

## 8. Data file structure (Raw Data/Campaigns/)

Nếu user đưa file Excel campaign cũ để reference:

| Sheet typical | Nội dung | Khi nào đọc |
|--------------|----------|------------|
| Master Plan / Masterplan | Timeline, mục đích, mục tiêu 3 tầng | Mode 1 reference |
| KPI Tracking | Daily KPI by market by phase | Mode 4, 5 |
| TỔNG KẾT CAMP / Tổng kết | Retrospective có sẵn | Mode 5 reference (không lặp lại) |
| Checklist | Gantt task list | Mode 1 reference cho timeline |
| Order des | Brief thiết kế | Mode 3 reference |
| Research đối thủ | Competitive scan | Mode 1, 3 |
| VN_Owned / JP_Owned / ID_Owned / TW_Owned / EN_Owned | Content plan per market | Mode 2 reference |
| VN_Booking / ID_Booking / TW_Booking | KOL booking | Mode 3 reference |
| VN_Seeding | Seeding groups | Mode 3 reference |
| Minigame | Thể lệ, giải thưởng | Mode 1, 3 reference |
| Dự trù chi phí | Budget allocation | Mode 1, 5 reference |
| Idea KV / Idea key visual | Concept visual direction | Mode 1, 3 reference |
