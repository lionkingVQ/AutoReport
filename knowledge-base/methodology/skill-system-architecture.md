# Architecture Doc — Hệ thống Skill Marketing

> **Cập nhật:** 11/07/2026 | **Nguồn:** Audit KB staleness — đối chiếu `.claude/skills/` thực tế + `docs/handoff-growth-strategist-consolidation.md`
> Phiên bản: 1.2 (v1.1 → v1.2: cập nhật danh sách + trạng thái skill, giữ nguyên triết lý/nguyên tắc kiến trúc gốc)
> Blueprint toàn hệ thống — dùng làm spec khi build skill mới, làm tài liệu tham chiếu khi debug coordination.
> Cập nhật khi: thêm/xóa/thay đổi vai trò skill bất kỳ.
> **Lưu ý staleness:** bản v1.1 (12/04/2026) đứng yên trong khi hệ thống trải qua nhiều đợt tái cấu trúc (Performance dept: 2 lần redesign 28-29/06/2026 + 1 cặp skill mồ côi từ 21/06/2026 chưa dọn; ASO producer/specialist trùng vai trò; thêm Creative/Brand-strategy/Booking/Campaign/Platform-tool skills...). Đợt audit này cập nhật lại Mục 3, 4.1, 4.2 cho khớp thực tế; các mục triết lý (1, 2, 5-10) giữ nguyên nội dung gốc.

---

## 1. Mục tiêu hệ thống

Hệ thống skill là **nhân sự AI** của Marketing Team — thay thế phần lớn công việc phân tích lặp lại, đảm bảo chất lượng output đồng nhất, và giải phóng thời gian Sếp cho quyết định chiến lược.

**Hệ thống không thay thế Sếp ở:**
- Quyết định cuối (approve/reject proposal)
- Điều chỉnh chiến lược khi context thay đổi
- QA thủ công giữa các phiên quan trọng (ví dụ: ASO Specialist → Producer)

**Hệ thống thay thế Sếp ở:**
- Phân tích dữ liệu có khuôn mẫu lặp lại
- Sản xuất content/copy theo brief
- Phản biện output trước khi trình leadership
- Ghi chép và tổng hợp KB

---

## 2. Nguyên tắc thiết kế

**P1. Specialist trước, Leader sau**
Không viết Leader skill cho đến khi Specialist đã chạy thật và output format đã ổn định.

**P2. Contract tường minh**
Mỗi cặp skill phối hợp phải define rõ: ai trigger ai, input format là gì, output format là gì, checkpoint ở đâu. Convention không có enforcement = không tồn tại.

**P3. Cross-cutting tools không phải Specialist**
`the-evil`, `em-thu-ky`, `visualizer` không thuộc department nào. Chúng là platform tools — được gọi bởi mọi skill khi cần, không có "sở hữu" bởi ai.

**P4. Sếp là QA gate giữa Specialist và Producer**
Mọi luồng Specialist → Producer đều có Sếp review giữa. Không skip. Handoff checklist là bắt buộc.

**P5. The Evil chỉ chạy khi user gọi trực tiếp**
Không skill nào tự gọi The Evil, không có cổng "phải qua phản biện trước khi trình leader" (CLAUDE.md §Dữ liệu & chất lượng đầu ra, quyết định 24/10/2026).

**P6. KB là bộ nhớ tập thể, không phải log cá nhân**
KB chỉ chứa thông tin có giá trị cross-session và cross-skill. Không ghi log tạm, không ghi output có thể tái tạo từ code/data.

---

## 3. Kiến trúc phân tầng

```
┌─────────────────────────────────────────────────────────────────┐
│  TẦNG 4 — STRATEGIC LAYER                                        │
│  strategic-consultant                                            │
│  Evidence-based strategy, multi-channel direction, positioning  │
│  Signal-first methodology, anti-rationalization framework       │
│  6 modes: Assessment / Positioning / Multi-channel / Review /   │
│  Business Strategy / Quick Strategic Answer                     │
└───────────────────────────┬─────────────────────────────────────┘
                            │ strategic direction
┌───────────────────────────▼─────────────────────────────────────┐
│  TẦNG 3 — TOP-LEVEL LEADER                                      │
│  leader-mkt                                                      │
│  Phân rã business metrics → route dept leaders → tổng hợp       │
│  (Roadmap gốc: thêm attribution + budget allocation khi dept    │
│   leaders stable — chưa xác nhận đã làm hay chưa, xem 4.2)      │
└───────────────────────────┬─────────────────────────────────────┘
                            │ route + synthesize
┌───────────────────────────▼─────────────────────────────────────┐
│  TẦNG 2 — DEPARTMENT LEADERS                                    │
│                                                                  │
│  social-media-leader [EXISTS]                                   │
│  ua-leader           [EXISTS, 4 modes]                          │
│  growth-strategist   [EXISTS — Leader+Specialist GỘP LÀM 1 cho  │
│                       Performance, kiến trúc khác các dept khác;│
│                       xem cảnh báo xung đột ở 4.1]              │
│  analytics-leader    [CHƯA BUILD]                               │
│  content-leader      [CHƯA BUILD — dept Content/Brand nay có    │
│                       nhiều specialist hơn (brand-strategist,   │
│                       designer, designer-aso, art-director) mà  │
│                       vẫn chưa có leader điều phối chung]       │
└──────┬──────────────────────┬───────────────────────────────────┘
       │ orchestrate          │
┌──────▼──────────────────────▼───────────────────────────────────┐
│  TẦNG 1 — SPECIALIST SKILLS (Execution)                         │
│                                                                  │
│  [Dept: Social]              [Dept: UA]                         │
│  social-media-auditer        ua-aso-specialist (Mode A/B)       │
│  social-media-specialist                                        │
│  social-booking-specialist   ua-paid-ads-specialist             │
│  social-campaign-holder                                         │
│                                                                  │
│  [Dept: Content/Brand]       [Dept: Performance — ⚠️ 3 lớp      │
│  copywriter                   kiến trúc chồng lấn, xem 4.1]      │
│  brand-auditor (tactical)    performance-leader   [SUPERSEDED]  │
│  brand-strategist (strategic) per-growth          [SUPERSEDED]  │
│  designer                    per-monet-specialist [SUPERSEDED]  │
│  designer-aso                per-iam-specialist   [SUPERSEDED]  │
│  art-director                per-funnel-specialist[SUPERSEDED,  │
│                                tiền thân của per-growth]        │
│                               in-app-marketing-specialist        │
│                                [MỒ CÔI, trùng per-iam-specialist]│
│                               monetization-specialist            │
│                                [MỒ CÔI, trùng per-monet-spec.]  │
│  [Dept: Research]                                                │
│  researcher                  [Dept: Analytics]                  │
│                               [ab-test-manager, retention-       │
│                                analyst — CHƯA BUILD, xem 4.2]   │
└──────────────────────────────────────────────────────────────────┘
                            ▲
                            │ gọi khi cần (bất kỳ skill nào)
┌───────────────────────────┴─────────────────────────────────────┐
│  TẦNG 0 — PLATFORM TOOLS (Infrastructure, cross-cutting)        │
│                                                                  │
│  the-evil       Phản biện output — chỉ khi user gọi trực tiếp  │
│  em-thu-ky      Ghi KB, checkpoint cuối phiên — explicit call  │
│  visualizer     HTML dashboard/chart — on-demand               │
│  skill-creator  Meta: tạo, đánh giá, retire skill              │
│  extractor      Cổng vào kéo data thô từ nguồn live vào Raw Data│
│  learning-loop  Orchestrator generic cho mọi vòng eval-loop     │
│  the-dreamer    Divergent thinking — sinh idea non-obvious      │
│                 (được gọi bởi social-campaign-holder,           │
│                 strategic-consultant, copywriter, brand-auditor)│
└─────────────────────────────────────────────────────────────────┘
```

> **Ghi chú kiến trúc (11/04/2026):** `leader-mkt` được promote từ Tầng 2 lên Tầng 3. Lý do: skill này phân rã business metrics top-level (Re, ME, Users) rồi route xuống dept leaders — đây là chức năng **trên** dept leaders, không phải ngang hàng. Concept `full-funnel-leader` riêng biệt đã được merge vào roadmap của leader-mkt: attribution model và budget allocation recommendation sẽ được thêm vào leader-mkt khi tất cả dept leaders stable.
>
> **Ghi chú kiến trúc (11/07/2026 — audit):** Dept Performance hiện có **3 lớp kiến trúc cùng tồn tại vật lý** (7 skill phủ chồng lên đúng 1 domain) trong `.claude/skills/` chưa được dọn dẹp — chi tiết đầy đủ ở Mục 4.1. `growth-strategist` GỘP cả vai trò Leader lẫn Specialist vào 1 skill (khác pattern Leader→route→Specialist của Social/UA) — đây là quyết định kiến trúc có chủ đích (29/06/2026, xem `docs/handoff-growth-strategist-consolidation.md`), không phải sai lệch cần sửa; 2 lớp còn lại (`performance-leader`/`per-*`, và `in-app-marketing-specialist`/`monetization-specialist`) là tồn đọng chưa retire.

---

## 4. Map toàn bộ Skill — Hiện tại & Dự kiến

### 4.1 Skills hiện tại

> Nguồn: Glob `.claude/skills/*/SKILL.md` (11/07/2026) — 33 skill vật lý. Cột "Trạng thái" của các skill có mặt từ v1.1 (12/04/2026) giữ nguyên ghi chú lịch sử gốc (chưa re-verify từng dòng); skill mới thêm vào bảng lần này chỉ ghi mô tả vai trò rút từ SKILL.md, không suy đoán vấn đề chưa quan sát được.

| Skill | Tầng | Dept | Trạng thái | Vấn đề cốt lõi / Ghi chú |
|-------|------|------|-----------|----------------|
| `strategic-consultant` | **Strategic** | — | Hoạt động | Build 12/04/2026. Nay 6 mode (thêm E: Business Strategy, Q: Quick Strategic Answer so với 3 mode gốc) |
| `leader-mkt` | **Top Leader** | — | Hoạt động | Promote lên Tầng 3 (11/04/2026). Roadmap: thêm attribution + budget allocation modes — chưa xác nhận đã triển khai |
| `social-media-leader` | Leader | Social | Hoạt động | 2 mode: Weekly Report Orchestrator (Auditer→Specialist) + Information Provisioning cho Leader MKT |
| `social-media-auditer` | Specialist | Social | Hoạt động | Phân loại Pillar/Topic/Angle, có fan-out (`social-content-auditor`/`social-csv-validator` agent) |
| `social-media-specialist` | Specialist | Social | Hoạt động | Root-cause hiệu suất content (Pareto, Variance Decomposition, 5 Whys), có fan-out `social-content-analyzer` |
| `social-booking-specialist` | Specialist | Social | **MỚI** (chưa có trong bảng cũ) | KOL/KOC full-funnel 4 mode (Discovery/Evaluation/Shortlist/Competitor Intel), mọi kênh |
| `social-campaign-holder` | Specialist | Social | **MỚI** (chưa có trong bảng cũ) | Khởi tạo/brief/điều phối/đánh giá social campaign, 5 mode (Master Plan qua the-dreamer, Content Calendar, Execution Briefs, Mid-Campaign Check-in, Retrospective) |
| `ua-leader` | Leader | UA | Hoạt động | 4 mode: UA Health Review, Cross-Channel, Attribution, Hypothesis Engine. Có fan-out (`ua-specialist-fanout`, `ua-attribution-fanout`) |
| `ua-aso-specialist` | Specialist | UA | Hoạt động | 2-mode skill (Mode A: Audit & Strategy, Mode B: Production). **Đã gộp `ua-aso-producer` vào Mode B + xoá folder producer (21/07/2026)** — hoàn tất quyết định 11/04/2026; production đi qua Mode B (gọi `copywriter` craft + giao brief cho `designer-aso` render). Có fan-out `ua-aso-analyzer` (chỉ Mode A) |
| `ua-paid-ads-specialist` | Specialist | UA | Hoạt động | Expanded 11/04/2026: audience strategy, attribution, traffic quality, tactical monitoring. Có fan-out `ua-paid-ads-analyzer` |
| `copywriter` | Specialist | Content | Hoạt động | Nhận Creative Performance Brief từ Paid Ads (11/04/2026) |
| `brand-auditor` | Specialist | Content | Hoạt động | Tactical: brand voice/visual/compliance, 5 mode (A Audit, B Guideline, C Compliance Gate, D Mission/Vision, E Sentiment Scan) |
| `brand-strategist` | Specialist | Content/Brand | **MỚI** (chưa có trong bảng cũ) | Strategic-level (tự nhận "không phải tactical" trong SKILL.md): Brand Health Funnel, Brand Equity Aaker, positioning statement, perceptual map, repositioning — khác `brand-auditor` (tactical/compliance) |
| `designer` | Specialist | Content/Creative | **MỚI** (chưa có trong bảng cũ) | Điều phối tạo creative quảng bá (social post/banner/in-app event/popup), mô hình 3 lớp AI-gen nền + HTML/CSS chữ + mascot asset |
| `designer-aso` | Specialist | Content/Creative | **MỚI** (chưa có trong bảng cũ) | Điều phối RENDER screenshot ASO (PNG đúng spec store) từ brief chữ của `ua-aso-specialist` Mode B. Fan-out agent `aso-screenshot-builder` |
| `art-director` | Specialist | Content/Creative | **MỚI** (chưa có trong bảng cũ) | Kiểm duyệt thẩm mỹ định lượng (harmony, WCAG, ΔE palette...) cho output của `designer`/`designer-aso`/`visualizer`, khác `brand-auditor` (compliance luật, không phải taste). Fan-out agent `creative-aesthetic-reviewer` |
| `researcher` | Specialist | Research | Hoạt động | External-first research, user behavior/market intelligence. Có fan-out `research-scout` |
| `the-evil` | Platform | — | Hoạt động | Phản biện — chỉ khi user gọi trực tiếp. Có workflow fan-out 3-phase (Scope→Independent Analysis→Synthesis) |
| `em-thu-ky` | Platform | — | Hoạt động (manual) | Explicit trigger only — không tự "chạy ngầm". Nay quản lý thêm lịch team (Google Calendar) |
| `visualizer` | Platform | — | Hoạt động | HTML dashboard/editorial report chuẩn cao cấp (NYT/FT style) |
| `skill-creator` | Platform | — | Hoạt động | Tạo/sửa/eval skill. Chưa có tiêu chí retire skill cũ — liên quan trực tiếp tới cụm skill Performance dưới đây đang cần dọn |
| `extractor` | Platform | — | **MỚI** (chưa có trong bảng cũ) | Cổng vào duy nhất kéo data thô (BusMetrics, ASO iOS/Android, Paid Ads Google/ASA, GA4, Drive) vào `Raw Data/`. Fan-out `source-extractor` qua workflow `extractor-fanout.js` |
| `learning-loop` | Platform | — | **MỚI** (chưa có trong bảng cũ) | Orchestrator generic cho mọi vòng lặp tự cải thiện (content/aso/social/paid-pacing), eval-driven, registry-based |
| `the-dreamer` | Platform | — | **MỚI** (chưa có trong bảng cũ) | Divergent thinking, sinh ≥5 option non-obvious. Được gọi tự động bởi `social-campaign-holder`, `strategic-consultant`, `copywriter`, `brand-auditor` |
| **Dept Performance — ⚠️ 3 lớp kiến trúc cùng tồn tại vật lý, chưa dọn** | | | | |
| `growth-strategist` | Leader+Specialist gộp | Performance | **Kiến trúc HIỆN HÀNH** (quyết định 29/06/2026) | 1 skill phủ toàn bộ In-App Performance (4 Bắc Đẩu CR/ARPPU/Retention/Churn), thay thế cụm 4 skill dưới. Core đã build + smoke-test PASS theo `docs/handoff-growth-strategist-consolidation.md`; doc đó tự ghi "còn lại: retire hệ cũ" — CHƯA làm. Có fan-out `growth-analyzer` qua workflow `growth-fanout.js` |
| `performance-leader` | Leader | Performance | **SUPERSEDED, chưa retire** | Kiến trúc 28/06/2026 (`docs/performance-3skill-architecture.md`) — Leader điều phối 3 specialist dưới. Bị `growth-strategist` supersede 1 ngày sau (29/06/2026). Có fan-out riêng `performance-specialist-fanout` (2 stage) vẫn còn trong `.claude/agents/` |
| `per-growth` | Specialist | Performance | **SUPERSEDED, chưa retire** | Kiến trúc 28/06/2026 — 1 trong 3 mảnh MECE (DIAGNOSE/DESIGN hành vi & hành trình user). Bị `growth-strategist` supersede. Có fan-out `per-growth-analyzer` |
| `per-monet-specialist` | Specialist | Performance | **SUPERSEDED, chưa retire** | Kiến trúc 28/06/2026 — mảnh DECIDE kinh tế doanh thu (offer/pricing/paywall CR). Bị `growth-strategist` supersede. Có fan-out `per-monet-analyzer`. Được 16 file khác trong `.claude/skills/` tham chiếu (routing graph hiện tại vẫn trỏ vào tên này) |
| `per-iam-specialist` | Specialist | Performance | **SUPERSEDED, chưa retire** | Kiến trúc 28/06/2026 — mảnh EXECUTE kênh giao tiếp (push/banner/popup) + retention analysis. Bị `growth-strategist` supersede. Cũng nằm trong cụm 16 file tham chiếu ở trên |
| `per-funnel-specialist` | Specialist | Performance | **SUPERSEDED, chưa retire — tiền thân của `per-growth`** | Kiến trúc gốc (thời điểm v1.1, 12/04/2026): funnel analysis + flow design + segmentation. Bị thay bởi `per-growth` trong đợt tái cấu trúc 28/06/2026, rồi cụm đó lại bị `growth-strategist` supersede 29/06/2026 — supersede 2 lớp |
| `in-app-marketing-specialist` | Specialist | Performance | **MỚI trong bảng — thư mục riêng biệt trùng vai trò `per-iam-specialist`, có vẻ mồ côi** | File `SKILL.md` (21/06/2026, không có mode đánh số) mô tả CÙNG phạm vi push notification + in-app banner/popup + retention/engagement như `per-iam-specialist` (28/06/2026, 4 mode). KHÔNG được skill nào khác tham chiếu ngoại trừ `social-campaign-holder` (routing cũ, xem ghi chú dưới) — routing graph hiện tại (growth-strategist, per-growth, per-funnel-specialist...) đều trỏ vào `per-iam-specialist`, không phải tên này |
| `monetization-specialist` | Specialist | Performance | **MỚI trong bảng — thư mục riêng biệt trùng vai trò `per-monet-specialist`, có vẻ mồ côi** | File `SKILL.md` (21/06/2026, không có mode đánh số) mô tả CÙNG phạm vi sale promotion/CR paywall/pricing như `per-monet-specialist` (28/06/2026, 4 mode). KHÔNG được skill nào khác tham chiếu ngoại trừ `social-campaign-holder` (routing cũ, xem ghi chú dưới) |

> **Về cụm Performance (3 lớp):** đây KHÔNG phải lỗi cần Claude tự quyết xoá — chỉ ghi nhận đúng tình trạng để Leader MKT tự quyết dọn dẹp.
> 1. **Lớp hiện hành:** `growth-strategist` (29/06/2026) — `docs/handoff-growth-strategist-consolidation.md` (dòng đầu file) tự xác nhận nó SUPERSEDE `docs/performance-3skill-architecture.md` + `docs/handoff-growth-sow-redesign.md`, và cùng doc đó liệt kê "retire hệ cũ" là việc còn lại chưa xong.
> 2. **Lớp bị supersede (28/06/2026):** `performance-leader`, `per-growth`, `per-monet-specialist`, `per-iam-specialist` — vẫn được 16 file khác trong hệ thống (`ua-paid-ads-specialist`, `ua-leader`, `the-evil`, `strategic-consultant`, `brand-auditor`, `copywriter`...) tham chiếu bằng tên, nghĩa là routing graph hiện tại CHƯA cập nhật để trỏ hết về `growth-strategist`.
> 3. **Lớp mồ côi (21/06/2026, cũ hơn cả lớp 28/06):** `in-app-marketing-specialist`, `monetization-specialist` — cùng phạm vi với `per-iam-specialist`/`per-monet-specialist` nhưng bản không đánh mode, chỉ còn `social-campaign-holder` trỏ tới (dòng "push->in-app-marketing-specialist, sale/pricing->monetization-specialist" trong description của `social-campaign-holder`) — một cross-reference khả năng đã lạc hậu so với routing hiện tại.
>
> Tổng cộng **7 skill vật lý** đang phủ chồng lấn lên đúng 1 domain (Performance post-install) mà kiến trúc hiện hành chỉ cần 1 (`growth-strategist`). Rủi ro: cả 7 đều có YAML frontmatter hợp lệ nên đều CÓ THỂ tự trigger nếu mô tả khớp câu hỏi user, dẫn tới lẫn lộn routing cho tới khi retire.

### 4.2 Skills cần build (theo thứ tự priority)

| Skill | Tầng | Dept | Trigger build | Dependency |
|-------|------|------|--------------|------------|
| `ab-test-manager` | Specialist | Performance | Chưa build — chức năng A/B test design phần nào đã được phủ bởi `per-monet-specialist` Mode 3 (A/B Test Design, paywall/pricing/CTA qua Firebase Remote Config, thuộc cụm SUPERSEDED) và định hướng "đề xuất test giả thuyết" trong `growth-strategist`. Cân nhắc còn cần skill riêng không sau khi cụm Performance được dọn | Paid Ads A/B protocol đã define (11/04/2026) |
| `retention-analyst` | Specialist | Analytics | Chưa build — retention D1/D7/D30 nay được `growth-strategist` (Bắc Đẩu Retention) và `per-iam-specialist` Mode 3 (cụm SUPERSEDED) phủ, không còn là concept đứng riêng | Cần data pipeline Admob + IAP + DAU per market |
| `analytics-leader` | Leader | Analytics | Chưa build | Vai trò cross-metric phần nào được `leader-mkt` (hub theo Rule 5) đảm nhiệm — cân nhắc lại mức độ cần thiết sau khi dept leaders ổn định |
| `content-leader` | Leader | Content | Chưa build | Dept Content/Brand nay có nhiều specialist hơn (`brand-strategist`, `designer`, `designer-aso`, `art-director`, `copywriter`, `brand-auditor`) nhưng chưa có leader điều phối chung như `ua-leader`/`social-media-leader` — có thể merge vai trò vào `brand-auditor` hoặc build riêng |

> **Skills đã build (moved from this table so với v1.1):** `leader-mkt`, `ua-leader`, `per-iam-specialist`, `per-funnel-specialist`, `per-monet-specialist`, `researcher` (đã ghi ở bảng 4.1 từ trước). **Đợt audit 11/07/2026 bổ sung:** `growth-strategist`, `performance-leader`, `per-growth` (build 28-29/06/2026, xem cảnh báo xung đột 4.1); `brand-strategist`, `designer`, `designer-aso`, `art-director`, `social-booking-specialist`, `social-campaign-holder`, `extractor`, `learning-loop`, `the-dreamer` (build rải rác trong giai đoạn 12/04–02/07/2026, chưa từng được thêm vào bảng này).
>
> **Concept retired:** `full-funnel-leader` — merged into `leader-mkt` roadmap (11/04/2026). Attribution model + budget allocation recommendation sẽ thêm vào leader-mkt khi dept leaders stable. Không build thành skill riêng.

---

## 5. Luồng dữ liệu (Data Flow)

### 5.1 Luồng chính: Data → Report → Proposal → Action

```
RAW DATA
(Excel/CSV platform export, manual input)
    │
    ▼
SPECIALIST ANALYSIS
(Auditer phân loại / Analyst drill-down / ASO research)
    │
    ├── [nếu phát hiện data anomaly] → raise với Sếp, STOP
    │
    ▼
SẾP REVIEW
(Quyết định tiếp tục / yêu cầu thêm data / adjust scope)
    │
    ▼
LEADER SYNTHESIS (nếu có)
(Tổng hợp cross-specialist, cross-market)
    │
    ▼
PROPOSAL (Specialist → Strategic / Producer → Execution)
    │
    ├── Strategic Proposal: "Nên làm gì, tại sao"
    └── Execution Proposal: "Làm thế nào, copy sẵn dùng"
    │
    ▼
SẾP APPROVE
    │
    ▼
EM THƯ KÝ → KB ACTIONS
(Bẻ nhỏ thành task, ghi knowledge-base/actions/)
```

### 5.2 Luồng phản hồi ngược (Feedback Loops)

```
Paid Ads performance data
    └──→ Creative Performance Log (knowledge-base/insights/)
              └──→ Copywriter đọc khi brief mới

ASO ranking changes
    └──→ ua-aso-specialist đọc trước mỗi audit

The Evil Kill Questions
    └──→ knowledge-base/the-evil-patterns.md
              └──→ The Evil đọc đầu mỗi phiên

Competitor Intelligence
    └──→ knowledge-base/insights/competitor-intel.md
              └──→ ua-aso-specialist + ua-paid-ads-specialist đọc
```

---

## 6. Contract chuẩn giữa Skills

### 6.1 Template contract cho mỗi cặp phối hợp

Mỗi cặp skill phối hợp phải document rõ trong SKILL.md của cả hai:

```
Upstream Skill → Downstream Skill

TRIGGER: [Điều kiện nào upstream call downstream]
INPUT FORMAT: [Downstream expect nhận gì — plain text, structured MD, CSV?]
OUTPUT FORMAT: [Upstream sẽ trả về định dạng nào]
HANDOFF CHECKPOINT: [Sếp review hay tự động?]
ERROR SIGNAL: [Nếu downstream phát hiện vấn đề với upstream output → làm gì?]
```

### 6.2 Contracts đã được define

| Cặp | Trigger | Checkpoint | Error Signal |
|-----|---------|-----------|-------------|
| Auditer → Specialist | Specialist gọi trực tiếp | Không | Specialist flag anomaly → raise Sếp |
| ua-aso-specialist Mode A → Mode B | Sếp duyệt report PHẦN A | **Sếp là gate** | Mode B append PHẦN B vào cùng report. Flag gap → Sếp quyết |
| Any Skill → em-thu-ky | Explicit call cuối phiên | Không | N/A |
| Any Skill → visualizer | Khi có structured data cần visual | Không | N/A |
| **Paid Ads → Copywriter** | Report có creative analysis | Không | Creative Performance Brief trong report (top 3 win/fail patterns + audience responding). Copywriter đọc từ report |
| **Paid Ads → Brand Auditor** | Report có creative recommendations mới | Không | Gọi brand-auditor MODE C. Nếu flag → sửa trước finalize |
| **Paid Ads ← per-funnel-specialist** | Khi có retention by source | Không | Paid-ads dùng làm traffic quality signal. Nếu chưa có → dùng proxy (trial start rate) |
| **Paid Ads ← per-monet-specialist** | Khi có LTV by source | Không | Paid-ads dùng tính LTV:CAC. Nếu chưa có → dùng ARPPU proxy |
| **leader-mkt → dept leaders** | Giai đoạn 2 sau decomposition | Sếp review Giai đoạn 1 | Dept leader chưa build → ghi `[CHƯA BUILD]`, dừng |

| **strategic-consultant → researcher** | Khi cần intelligence bổ sung (market data, user behavior, competitive) | Không | Researcher flag nếu data insufficient cho assessment |
| **strategic-consultant → dept leaders** | Output consumed by: ua-leader, social-media-leader, per-monet-specialist, per-funnel-specialist | Sếp review strategic direction trước | Dept leaders flag nếu direction conflict với operational reality |
| **leader-mkt → strategic-consultant** | Khi metric decomposition phát hiện vấn đề chiến lược (VD: revenue structure shift cần strategic response) | Sếp quyết định route | N/A |

### 6.3 Contracts chưa define (cần build)

| Cặp | Vấn đề |
|-----|--------|
| Copywriter → Brand Auditor | Copywriter chưa mention Brand Auditor — cần update copywriter SKILL.md |
| per-iam-specialist → Copywriter | Handoff format chưa define |

> **Contracts đã resolved (11/04/2026):**
> - ~~Paid Ads → Copywriter~~ → Defined: Creative Performance Brief trong report
> - ~~business-metrics-analyst → Full-funnel Leader~~ → Retired: leader-mkt (Tầng 3) thay thế cả hai

---

## 7. Giao thức Platform Tools

### 7.1 The Evil — chỉ khi user gọi trực tiếp

Không có trường hợp "bắt buộc": report trình leadership, proposal, recommendation P0/P1 đều KHÔNG tự qua The Evil. Yêu cầu chung ("review giúp", "làm báo cáo") không tính là lời gọi.

**Input The Evil nhận:** Full output của skill trước + context (market, period, KB relevant)
**Output The Evil trả:** Kill questions, Pattern alerts, Risk flags — không phải final verdict
**Quyết định cuối:** Luôn thuộc về Sếp

### 7.2 em-thu-ky — khi nào và ai trigger

```
TRIGGER CONDITIONS (explicit call):
- Cuối phiên có output đáng kể (report, proposal, recommendation)
- Sau khi Sếp approve proposal → tạo actions
- Sau khi phát hiện insight mới không có trong KB

TRIGGER PHRASES: "lưu KB", "ghi lại", "checkpoint", "kết thúc phiên"

KHÔNG tự trigger, KHÔNG "chạy ngầm"
```

### 7.3 visualizer — khi nào gọi

```
GỌI KHI:
- Data đã analyzed, cần present cho leadership
- Report cần chart để dễ đọc hơn

KHÔNG GỌI KHI:
- Data chưa analyzed (visualizer không phải analyst)
- Output chỉ dùng nội bộ trong phiên
```

### 7.4 brand-auditor — Hướng A (đã quyết định 07/04/2026)

**Brand Auditor là separate step bắt buộc** với mọi skill tạo ra content external-facing:
- `copywriter` gọi Brand Auditor ở bước cuối trước khi output
- `ua-aso-specialist (Mode B)` gọi Brand Auditor trước khi finalize metadata/copy
- `ua-paid-ads-specialist` gọi Brand Auditor khi tạo ad copy

Brand Auditor nhận full draft output + context → trả về compliance check trước khi đến The Evil gate.

---

## 8. Knowledge Base — Quy tắc cập nhật

### 8.1 Ai được ghi gì

| KB Section | Ai ghi | Trigger |
|------------|--------|---------|
| `actions/` | em-thu-ky | Sau khi Sếp approve proposal |
| `insights/` | em-thu-ky, hoặc Specialist trực tiếp | Sau phân tích có insight mới |
| `insights/creative-performance-log.md` | em-thu-ky | Sau mỗi A/B test có kết quả |
| `insights/competitor-intel.md` | Team member hoặc Specialist | Khi phát hiện competitor move |
| `strategy/` | em-thu-ky sau Sếp confirm | Sau quyết định chiến lược lớn |
| `product/` | em-thu-ky | Sau update pricing/feature |
| `the-evil-patterns.md` | The Evil + em-thu-ky | Cuối mỗi phiên The Evil có hoạt động |
| `strategy/skill-changelog.md` | skill-creator | Sau mỗi lần update skill |

### 8.2 Quy tắc chất lượng entry

- Mỗi entry phải có: **date, source, thị trường nếu applicable**
- Entry >60 ngày chưa verify → flag trong KB Hygiene hàng tháng
- Không ghi thông tin có thể tái tạo từ code hoặc data thô
- Không ghi log tạm thời hoặc in-progress work

### 8.3 KB Time-Based Reading Policy (Quyết định 11/04/2026)

Khi skill có **period phân tích cụ thể**, KB được chia thành 2 nhóm đọc:

**Nhóm "nền" — LUÔN đọc full (không filter theo thời gian):**
- `strategy/` — mục tiêu, positioning, trạng thái thị trường
- `product/` — pricing, features, paywall
- `brand/` — brand voice, content playbook
- `resources/` — team, budget, constraints
- `frameworks/` — chỉ `examples/` (marketing-psychology.md luôn skip trừ khi cần)

**Nhóm "sống" — đọc theo time range + buffer:**
- `actions/` — đọc entries trong buffer HOẶC status = 🔄 Processing (bất kể thời gian)
- `insights/` — đọc entries có date trong buffer
- `data-notes/` — đọc entries trong buffer

**Buffer mặc định: x3** (yêu cầu T3 → đọc từ T1). Mỗi skill có thể override:

| Skill | Buffer | Override | Lý do |
|-------|--------|----------|-------|
| em-thu-ky | **Full** | Luôn đọc toàn bộ KB | Observer toàn phiên, cần biết hết |
| leader-mkt | x3 + YoY ± 1T | Thêm cùng period năm trước | Report bắt buộc so sánh YoY |
| ua-leader | x3 + YoY ± 1T | Thêm cùng period năm trước + mọi 🔄 | Campaign cycle dài, cần YoY |
| ua-aso-specialist | x3 | Whitelist `competitors.md` full | Competitor history không gắn period |
| ua-paid-ads-specialist | x3 | Mở rộng nếu campaign cycle chưa đủ context | Campaign cycle dài |
| social-media-specialist | x3 + YoY | Thêm cùng period năm trước | So sánh content seasonal |
| social-media-auditer | **x1** | Chỉ cần nhóm "nền" + insight gần nhất | Chỉ classify, không cần history |
| social-media-leader | Kế thừa | Theo social-media-specialist | Orchestrator |
| copywriter | **x2** | Buffer thấp hơn | Chỉ cần context gần nhất |
| brand-auditor | **x1** | Chỉ actions brand/content-related | Không gắn period, focus brand |
| per-monet-specialist | x3 | Mặc định đủ | Pricing history nằm trong nhóm "nền" |
| per-funnel-specialist | x3 | Mặc định đủ | Funnel analysis thường nhìn quarter gần |
| per-iam-specialist | x3 | Mặc định đủ | Planning cần context vừa phải |
| researcher | x3 | Whitelist `competitors.md` full | Competitor landscape cần full |
| strategic-consultant | x3 + YoY ± 1T | Thêm cùng period năm trước. Positioning files luôn full | Strategy cần cả historical trend và YoY context |
| the-evil | Kế thừa | Nhận context từ skill gọi nó | Không tự đọc KB |
| visualizer | Kế thừa | Đọc KB qua report data | Không tự đọc KB trực tiếp |

**Fallback:** Khi không có period rõ ràng → đọc full tất cả (hành vi cũ).

**Cách filter entries theo date:** Mỗi KB entry có metadata date (format `Updated:`, `Thời gian:`, hoặc date trong heading). Skill đọc file, scan date metadata, skip entries ngoài time range. Entries không có date → luôn đọc (an toàn hơn skip).

---

## 9. Roadmap build — Theo thứ tự

```
ĐỢT 0 — Strategic Layer (DONE 12/04/2026):
├── ✅ Build strategic-consultant (4 modes: Assessment / Positioning / Multi-channel / Review)
├── ✅ Thêm domain-checklist-strategy.md cho The Evil
├── ✅ Eval qualitative 3 modes (A/B/C) — PASSED
└── Methodology: Signal-first, 6 anti-rationalization principles, no label prescriptions

ĐỢT 1 — Stabilize hiện tại (Tuần này):
├── ✅ Convert business_metrics_analytic_v2.md → leader-mkt skill (DONE 11/04/2026)
├── ✅ Gộp ua-aso-specialist + ua-aso-producer → 1 skill 2 modes (DONE 11/04/2026)
├── Fix em-thu-ky: xóa "chạy ngầm", thêm explicit trigger
├── Thêm handoff checklist: ASO Specialist Mode A → Mode B
├── Thêm pre-flight check: Social Media Specialist
└── Quyết định Brand Auditor enforcement (Hướng A: separate step — đã chọn)

ĐỢT 2 — Deepen specialists (Tháng này):
├── ✅ Expand ua-paid-ads-specialist (DONE 11/04/2026)
│   Thêm: audience strategy, attribution, traffic quality signals, tactical ad
│   monitoring, creative fatigue protocol, portfolio optimization, statistical
│   guardrails, handoffs & contracts, Creative Performance Brief cho Copywriter
├── Performance feedback loop Paid Ads → Copywriter: phía paid-ads DONE,
│   cần update copywriter SKILL.md để consume Creative Performance Brief
├── Stress test + error handling: Social Media Leader
├── Kill Question tracking: The Evil
├── Skill versioning: skill-changelog.md
└── Competitor Intel minimum viable: competitor-intel.md

ĐỢT 3 — Build gap skills (Khi có capacity):
├── ab-test-manager (paid-ads A/B protocol đã define)
├── retention-analyst (khi có cohort data)
└── Update copywriter SKILL.md: consume Creative Performance Brief + gọi Brand Auditor

ĐỢT 4 — Leaders & Advanced (Sau Specialists ổn):
├── analytics-leader (sau leader-mkt chạy thật vài tháng)
├── content-leader (đánh giá lại sau brand-auditor enforce)
└── Thêm attribution + budget allocation modes vào leader-mkt
    (thay thế concept full-funnel-leader riêng biệt)
```

---

## 10. Tiêu chí đánh giá hệ thống

Đánh giá lại sau mỗi 60 ngày. Hệ thống "hoạt động tốt" khi:

| Metric | Target |
|--------|--------|
| % phiên có em-thu-ky checkpoint | > 90% |
| % A/B test có tiêu chí win documented | > 80% |
| KB entries có date stamp | > 95% |
| Brand Auditor được dùng đúng vai trò | ≥ 1 lần/tháng |
| Số lần Sếp phải can thiệp do coordination failure | < 2 lần/tháng |

---

## Phụ lục — Câu hỏi mở chưa quyết định

| Câu hỏi | Chặn gì | Priority |
|---------|---------|---------|
| ~~Full-funnel Leader: timeline và scope?~~ | ~~Đợt 4 roadmap~~ | ~~Trung bình~~ — **RESOLVED 11/04/2026**: merged into leader-mkt roadmap |
| In-App Marketing: paywall copy do ai viết? | Handoff IAM → Copywriter | Trung bình |
| leader-mkt attribution mode: khi nào thêm? | Đợt 4, sau dept leaders stable | Thấp (phụ thuộc dept leaders) |
| content-leader: build riêng hay merge vào brand-auditor? | Đợt 4 roadmap | Thấp |
| **[MỚI 11/07/2026]** Retire cụm Performance cũ (`performance-leader`, `per-growth`, `per-monet-specialist`, `per-iam-specialist`, `per-funnel-specialist`) — xoá hẳn hay giữ làm tham chiếu? | Routing có thể trùng/xung đột với `growth-strategist` cho tới khi quyết | Cao — chặn dọn dẹp kiến trúc Performance |
| **[MỚI 11/07/2026]** `in-app-marketing-specialist` + `monetization-specialist` (bản 21/06/2026, không đánh mode) trùng phạm vi với `per-iam-specialist`/`per-monet-specialist` (bản 28/06/2026, có mode) — retire luôn cùng đợt, hay đây là 2 skill có chủ đích khác nhau chưa ai giải thích? | `social-campaign-holder` đang trỏ vào tên cũ — routing có thể lệch khỏi cụm `per-*`/`growth-strategist` | Trung bình — cùng gốc với dòng trên |
| **[RESOLVED 21/07/2026]** `ua-aso-producer` và Mode B của `ua-aso-specialist` trùng vai trò production → **đã gộp: xoá `ua-aso-producer`, production về `ua-aso-specialist` Mode B** (hoàn tất quyết định 11/04/2026); ref riêng `copywriting-frameworks.md` đã chuyển sang specialist. | — | Đã xử lý |

## Phụ lục — Quyết định đã chốt

| Quyết định | Nội dung | Ngày |
|-----------|---------|------|
| Brand Auditor enforcement | Hướng A — separate step, gọi cuối bởi copywriter/aso-specialist (Mode B)/paid-ads | 07/04/2026 |
| Business metrics skill | Build thành skill `leader-mkt`, dựa trên business_metrics_analytic_v2.md | 07/04/2026 |
| Gộp ASO Specialist + Producer | Gộp `ua-aso-specialist` + `ua-aso-producer` thành 1 skill 2-mode (Mode A: Audit & Strategy, Mode B: Production). Keyword research làm 1 lần ở Mode A, Mode B dùng lại. QA gate (Sếp duyệt) giữ nguyên giữa 2 mode. Xóa thư mục `ua-aso-producer/`. | 11/04/2026 |
| KB Time-Based Reading | Skills đọc KB theo time range thay vì full. Nhóm "nền" (strategy, product, brand, resources) luôn full. Nhóm "sống" (actions, insights, data-notes) filter theo buffer (mặc định x3). Mỗi skill có buffer riêng. Fallback: không có period → full read. Chi tiết: mục 8.3. | 11/04/2026 |
| Build strategic-consultant | Skill mới Tầng 4 (Strategic Layer) — evidence-based strategy, multi-channel direction, positioning analysis. 4 modes: Market Assessment, Positioning Strategy, Multi-channel Action Plan, Strategic Review. Tên do LuongTD chọn (từ `market-strategist` → `strategic-consultant`). Methodology: Signal-first process (6 bước), 6 nguyên tắc anti-rationalization, "Assess with nuance, never prescribe from labels". Positioning analysis nằm trong skill này (Mode B), không tách riêng. The Evil bắt buộc review Mode B + C. | 12/04/2026 |
| Performance dept → bộ 3 skill MECE | `docs/performance-3skill-architecture.md`: tách Performance thành `per-growth` (hành vi/hành trình), `per-monet-specialist` (kinh tế doanh thu), `per-iam-specialist` (kênh giao tiếp) + `performance-leader` điều phối. Kiến trúc Hybrid agents (Leader → route → Specialist analyzer). | 28/06/2026 |
| Performance dept → gộp 1 skill `growth-strategist` | **PIVOT khỏi quyết định 1 ngày trước.** Gộp toàn bộ Leader + 3 Specialist ở trên vào 1 skill `growth-strategist` — "bộ não In-App Performance" phủ 4 Bắc Đẩu (CR/ARPPU/Retention/Churn) tách market×platform, tự thám tử truy WHY. Lý do (theo `docs/handoff-growth-strategist-consolidation.md`): 1 skill tự synthesize mọi thay đổi thay vì cắt 3 mảnh phải phối hợp. Core đã build + smoke-test PASS; **retire 5 skill cũ (`performance-leader`, `per-growth`, `per-monet-specialist`, `per-iam-specialist`, `per-funnel-specialist`) còn PENDING** — chưa xoá khỏi `.claude/skills/` tại thời điểm audit 11/07/2026. | 29/06/2026 |
| Audit staleness skill-system-architecture.md | v1.1 (12/04/2026) đứng yên 3 tháng trong khi hệ thống thêm ~17 skill (Creative: designer/designer-aso/art-director; Brand: brand-strategist; Social: social-booking-specialist/social-campaign-holder; Platform: extractor/learning-loop/the-dreamer; Performance: growth-strategist + cụm 28/06 + cặp mồ côi 21/06) và trải qua 1 lần pivot kiến trúc Performance chưa được phản ánh. Cập nhật lại Mục 3/4.1/4.2 khớp `.claude/skills/` thực tế (33 skill vật lý); phát hiện thêm 2 khu vực xung đột kiến trúc chưa retire: (1) Dept Performance có 3 lớp chồng lấn — `growth-strategist` (hiện hành, 29/06) / `performance-leader`+`per-growth`+`per-monet-specialist`+`per-iam-specialist`+`per-funnel-specialist` (supersede 28/06, vẫn được 16 file khác tham chiếu) / `in-app-marketing-specialist`+`monetization-specialist` (bản mồ côi 21/06, chỉ còn `social-campaign-holder` trỏ tới); (2) `ua-aso-producer` tưởng đã xoá theo quyết định 11/04/2026 nhưng vẫn tồn tại, trùng vai trò production với Mode B của `ua-aso-specialist`. Ghi nhận đầy đủ vào bảng + phụ lục câu hỏi mở, KHÔNG tự quyết xoá skill nào. | 11/07/2026 |

---

*Cập nhật lần cuối: 11/07/2026*
*Tài liệu liên quan: `knowledge-base/strategy/skill-system-audit-20260407.md`, `docs/handoff-growth-strategist-consolidation.md`, `docs/performance-3skill-architecture.md`*
