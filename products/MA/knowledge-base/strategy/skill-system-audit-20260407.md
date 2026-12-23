# Audit Hệ thống Skill — Hiện trạng & Checklist hành động

> **Cập nhật:** 07/04/2026 | **Nguồn:** The Evil audit toàn hệ thống
> Verdict: Reasonable 5.5/10 — nền tảng tốt, coordination fragile, một số skill tồn tại trên giấy.

---

## PHẦN 1 — HIỆN TRẠNG HỆ THỐNG

### 1.1 Map trạng thái từng Skill

| Skill | Trạng thái | Vấn đề cốt lõi |
|-------|-----------|----------------|
| **copywriter** | Hoạt động tốt | Vừa nâng cấp. Không nhận performance data từ Paid Ads |
| **the-evil** | Hoạt động tốt | Vừa nâng cấp. Pattern Alert phụ thuộc KB reliability |
| **ua-aso-specialist** | Hoạt động, có giám sát thủ công | Sếp check trước khi cho Producer chạy — đúng nhưng không có checklist |
| **ua-aso-producer** | Hoạt động, phụ thuộc upstream | Tốt khi Specialist đúng. Không có feedback loop ngược |
| **ua-paid-ads-specialist** | Hoạt động nhưng shallow | 330 dòng — thiếu depth: creative fatigue, attribution, A/B test protocol |
| **social-media-auditer** | Hoạt động | Chưa stress test dataset lớn. Không có error signal về data quality |
| **social-media-specialist** | Hoạt động | Output quality phụ thuộc Auditer. Không có pre-flight hypothesis check |
| **social-media-leader** | Tồn tại, chưa tối ưu | 96 dòng. Orchestration chưa được stress test. Không có error handling |
| **brand-auditor** | Tồn tại, không hoạt động | 0 lần được dùng đúng vai trò. MODE C không được enforce bởi skill nào |
| **em-thu-ky** | Manual, không phải automatic | Thiết kế sai — tuyên bố "chạy ngầm" nhưng thực tế phải gọi thủ công |
| **visualizer** | Hoạt động | Output HTML chỉ. Không có path đến slide/PDF cho leadership |
| **skill-creator** | Hoạt động | Không có tiêu chí retire/deprecate skill cũ |
| **business_metrics_analytic_v2.md** | Framework tốt, invisible với hệ thống | Nằm ngoài `.claude/skills/`, không tự kích hoạt, không được enforce |

---

### 1.2 Coordination thực tế giữa các Skill

| Cặp skill | Phối hợp thực tế | Vấn đề |
|-----------|-----------------|--------|
| Auditer → Specialist | Có, nhưng fragile | Không có error signal về data quality từ Specialist ngược về Auditer |
| Specialist → The Evil | Aspirational | "Gọi The Evil" ghi trong skill nhưng không định nghĩa input format |
| ASO Specialist → ASO Producer | Tách 2 phiên (có chủ ý) | Sếp là QA thủ công giữa 2 phiên, không có handoff checklist |
| Copywriter → Brand Auditor | Không tồn tại | Copywriter không mention Brand Auditor ở bất kỳ bước nào |
| Paid Ads → Copywriter | Không tồn tại | Performance data không feed ngược về Copywriter |
| Em thư ký → Tất cả | One-directional, không reliable | Ghi KB khi được gọi, nhưng không đảm bảo được gọi sau mỗi phiên |
| The Evil → Em thư ký | Informal | Kill Questions không có dedicated storage, lẫn vào KB chung |
| Brand Auditor → Tất cả | Tuyên bố một chiều | Brand Auditor khai báo được gọi tự động nhưng không skill nào gọi nó |

---

### 1.3 Gap kiến trúc — Thứ còn thiếu hoàn toàn

| Gap | Mức độ cần | Ghi chú |
|-----|-----------|---------|
| Full-funnel attribution (Paid + Organic + ASO + IAM) | **Cao** | Dự kiến có Leader skill — chưa build |
| A/B Test protocol có tiêu chí win | **Cao** | Confirmed chưa có. Test đang chạy bằng cảm quan |
| Competitor Intelligence có hệ thống | **Trung bình** | Mỗi skill nhìn đối thủ theo góc riêng, không tổng hợp |
| Retention / Cohort Analyst | **Trung bình** | Liên quan IAM chưa build |
| Campaign Orchestrator xuyên kênh | **Trung bình** | Không ai quản lý campaign lifecycle end-to-end |
| Brief Writer / Campaign Planner | **Thấp** | Brief đang do Sếp viết thủ công trong chat |

---

### 1.4 Vấn đề hệ thống cần nhớ

- **Hệ thống xây bottom-up**: Mỗi skill tốt độc lập nhưng loose coupling giữa các skill
- **Coordination là convention, không phải protocol**: Không có enforcement mechanism
- **KB reliability thấp hơn thiết kế**: Em thư ký không chạy ngầm thật sự
- **business_metrics_analytic_v2.md invisible**: Framework tốt nhất trong project đang không được hệ thống skill biết đến
- **Brand gate chưa một lần hoạt động**: Content external-facing chưa qua brand compliance check

---

## PHẦN 2 — CHECKLIST HÀNH ĐỘNG (theo thứ tự priority)

---

### NHÓM A — Sửa ngay (Critical, ảnh hưởng mọi phiên làm việc)

#### A1. Sửa em-thu-ky SKILL.md — xóa "chạy ngầm"
- [ ] Mở `.claude/skills/em-thu-ky/SKILL.md`
- [ ] Xóa tuyên bố "LUÔN LUÔN kích hoạt trong MỌI phiên làm việc, chạy ngầm background"
- [ ] Thay bằng: "Checkpoint tường minh — được gọi tường minh cuối mỗi phiên có output đáng kể"
- [ ] Thêm instruction: Skill chủ hoặc Sếp explicit trigger sau khi task chính hoàn thành
- [ ] Thêm trigger phrase rõ: "lưu KB", "ghi lại", "checkpoint", "kết thúc phiên"
- [ ] Xóa language "background", "ngầm", "tự động" khỏi toàn bộ SKILL.md

#### A2. KB Hygiene — lần đầu tiên
- [ ] Gọi em-thu-ky thực hiện KB hygiene scan
- [ ] Audit `knowledge-base/insights/` — flag entries không có date hoặc >3 tháng chưa verify
- [ ] Audit `knowledge-base/strategy/` — tương tự
- [ ] Audit `knowledge-base/product/` — tương tự
- [ ] Audit `knowledge-base/actions/` — đánh dấu actions đã Done vs còn Processing
- [ ] Merge entries trùng lặp cùng topic
- [ ] Archive (không xóa) entries đã lỗi thời — tạo `knowledge-base/archive/` nếu cần
- [ ] Sau hygiene: thêm date stamp cho tất cả entries còn lại

#### A3. Convert business_metrics_analytic_v2.md thành Skill
- [ ] Tạo thư mục `.claude/skills/business-metrics-analyst/`
- [ ] Tạo `SKILL.md` minimal với frontmatter đúng format
  - name: `business-metrics-analyst`
  - description: Kích hoạt khi phân tích business metrics, doanh thu, CR, CPI, user, chi phí — bất kỳ câu hỏi nào liên quan đến số liệu kinh doanh tổng thể
  - Body: pointer đến `references/business_metrics_analytic_v2.md` + instruction "đọc toàn bộ trước khi phân tích"
- [ ] Move `Non-Human Resource/business_metrics_analytic_v2.md` → `.claude/skills/business-metrics-analyst/references/`
- [ ] Thêm date stamp "Cập nhật lần cuối: 07/04/2026" vào đầu file
- [ ] Test: hỏi một câu về doanh thu và verify skill kích hoạt đúng

---

### NHÓM B — Sửa trong tuần này (Critical/Major, ảnh hưởng output quality)

#### B1. Brand Auditor — quyết định rõ hướng enforce

Chọn 1 trong 2, không bỏ ngỏ:

**Hướng A (nếu muốn Brand Auditor là separate step):**
- [ ] Thêm vào SKILL.md của **copywriter**: bước cuối "Brand compliance check — đọc `knowledge-base/brand/` và verify copy theo brand guideline trước khi output"
- [ ] Thêm vào SKILL.md của **ua-aso-producer**: tương tự
- [ ] Thêm vào SKILL.md của **ua-paid-ads-specialist**: tương tự
- [ ] Cập nhật Brand Auditor SKILL.md: xóa "được gọi tự động bởi skill khác" nếu không đúng thực tế

**Hướng B (nếu muốn inline check, không gọi skill riêng):**
- [ ] Embed brand checklist ngắn (5-7 điểm) vào Bước cuối của mỗi skill external-facing
- [ ] Brand Auditor vẫn giữ nguyên cho full audit riêng khi cần

#### B2. Thêm Handoff Checklist: ASO Specialist → ASO Producer
- [ ] Mở `.claude/skills/ua-aso-specialist/SKILL.md`
- [ ] Thêm section cuối: **"Trước khi Sếp approve cho Producer"** — checklist 5-7 điểm:
  - [ ] Keyword list có source không (ranking data, search volume)?
  - [ ] Competitor analysis dựa trên data ngày nào?
  - [ ] Recommendation có contradict KB insight hiện tại không?
  - [ ] Có assumption nào chưa verified?
  - [ ] Risk nào nếu Producer implement sai?
- [ ] Mở `.claude/skills/ua-aso-producer/SKILL.md`
- [ ] Thêm section: "Nếu phát hiện gap/conflict trong quá trình sản xuất → document trong proposal và flag để Specialist review trước khi finalize"

#### B3. Expand ua-paid-ads-specialist (330 → 500+ dòng)
- [ ] Thêm section: **Creative Health Check**
  - Dấu hiệu creative fatigue (frequency, CTR decay, VTR drop)
  - Khi nào rotate vs khi nào kill creative
  - Cách đọc creative performance report để ra quyết định
- [ ] Thêm section: **A/B Test Protocol**
  - Minimum sample size (gợi ý: ≥1000 installs per variant)
  - Minimum test duration (gợi ý: ≥2 tuần để tránh day-of-week bias)
  - Primary metric: CPI. Secondary: D7 retention (nếu có data)
  - Significance threshold: chênh lệch >20% sustained >1 tuần
  - Win declaration process: document vào KB, không chỉ report miệng
- [ ] Thêm section: **Audience Saturation Signals**
  - CPM tăng >30% trong 2 tuần → audience saturating
  - Frequency >7 trong 7 ngày → cần expand audience hoặc rotate creative
  - CTR giảm >40% từ peak → creative die, không phải audience die
- [ ] Thêm section: **Budget Pacing**
  - Check daily spend vs. daily budget target
  - Dấu hiệu underpacing vs overpacing
  - Khi nào điều chỉnh bid vs. khi nào điều chỉnh budget

#### B4. Thêm Pre-flight check cho Social Media Specialist
- [ ] Mở `.claude/skills/social-media-specialist/SKILL.md`
- [ ] Thêm **Bước 0: Data Sanity Check** trước khi phân tích
  - Kiểm tra phân phối Pillar: nếu 1 Pillar >70% hoặc 0% → flag anomaly, có thể Auditer sai
  - Kiểm tra date range: data có đủ không (thiếu tuần/tháng nào)?
  - Kiểm tra outlier: 1-2 bài chiếm >50% reach của cả period → note để không overfit
  - Nếu phát hiện anomaly → raise với Sếp trước khi phân tích sâu, không tiếp tục trên data lỗi
- [ ] Thêm **Bước 1.5: Hypothesis Pre-flight** — document top 3 hypotheses trước khi drill down, để The Evil có thể review assumptions trước khi conclusions được build

---

### NHÓM C — Sửa trong tháng này (Major, ảnh hưởng dài hạn)

#### C1. Performance feedback loop: Paid Ads → Copywriter
- [ ] Sau mỗi phiên Paid Ads có A/B test result → em thư ký ghi vào `knowledge-base/insights/[market].md` section mới: **Creative Performance Log**
  - Format: `[Date] Angle: [X] | Platform: [Y] | CTR: [Z]% | Winner/Loser | Lý do ngắn`
- [ ] Thêm vào Copywriter Bước 0: "Đọc Creative Performance Log trong `knowledge-base/insights/[market].md` nếu có — extract winning angles và failing patterns trước khi viết"
- [ ] Tạo `knowledge-base/insights/creative-performance-log.md` với format chuẩn

#### C2. Social Media Leader — Stress test và thêm error handling
- [ ] Chạy thử SML với dataset nhỏ (1 tháng, 1 market) và document failure points
- [ ] Thêm vào SKILL.md:
  - Checkpoint sau Auditer: hiển thị row count + Pillar distribution → Sếp confirm trước khi Specialist chạy
  - Nếu dataset >150 posts → warn về context window risk, suggest chạy market riêng lẻ
  - Nếu Auditer flag >15% uncertain posts → stop, raise với Sếp, không tiếp tục

#### C3. Dedicated Kill Question tracking file cho The Evil
- [ ] Tạo `knowledge-base/the-evil-patterns.md` với format:
  ```
  ## Kill Questions chưa được trả lời
  | Date | Report | Kill Question | Phiên lặp lại |
  
  ## Pattern Alert — Lỗi lặp lại ≥3 lần
  | Pattern | Số lần | Severity | Status |
  ```
- [ ] Thêm vào The Evil SKILL.md: "Bước đầu tiên mỗi phiên — đọc `knowledge-base/the-evil-patterns.md` nếu tồn tại"
- [ ] Thêm vào The Evil SKILL.md: "Sau mỗi phiên — gọi em-thu-ky update file này với Kill Question và error patterns của phiên vừa xong"

#### C4. Skill versioning — Changelog cơ bản
- [ ] Tạo `knowledge-base/strategy/skill-changelog.md`
  - Format: `| Date | Skill | Thay đổi | Lý do |`
  - Backfill: ghi lại các thay đổi đã làm hôm nay (copywriter, the-evil)
- [ ] Thêm instruction vào skill-creator: "Sau mỗi lần update skill → ghi vào skill-changelog.md"

#### C5. Competitor Intelligence — thiết lập minimum viable tracking
- [ ] Tạo `knowledge-base/insights/competitor-intel.md` với sections:
  - App Store (ranking changes, listing updates theo market)
  - Paid Ads (creative angles đang thấy từ competitor)
  - Pricing (thay đổi giá, promo đối thủ)
  - Feature (tính năng mới đối thủ launch)
- [ ] Assign: ai trong team sẽ update file này và tần suất bao nhiêu?
- [ ] Thêm vào ua-aso-specialist và ua-paid-ads-specialist: "Đọc `knowledge-base/insights/competitor-intel.md` trước khi phân tích"

---

### NHÓM D — Build mới (Gap kiến trúc, triển khai theo capacity)

#### D1. A/B Test Manager — Skill hoặc Protocol document
*Có thể embed vào paid-ads-specialist (B3) hoặc tạo standalone nếu scope rộng hơn*
- [ ] Quyết định: embed vào Paid Ads Specialist (B3) hay tạo skill riêng?
- [ ] Nếu tạo riêng: scope bao gồm Social A/B (content format, posting time) + Paid Ads A/B (creative, audience) + ASO A/B (screenshot, metadata)
- [ ] Define win criteria cho từng loại test (xem B3 cho Paid Ads làm mẫu)

#### D2. In-App Marketing Skill — Khi build, bắt buộc define handoff với:
- [ ] Copywriter: ai viết push notification copy? paywall copy? → quy tắc: Copywriter viết, IAM brief
- [ ] The Evil: IAM campaign phải qua The Evil review trước khi launch
- [ ] Paid Ads: segment sharing protocol (churn users → exclude từ paid, hoặc retarget?)
- [ ] Em thư ký: IAM performance data phải được capture vào KB section riêng
- [ ] Brand Auditor: push notification và in-app message phải qua brand voice check

#### D3. Full-funnel Leader Skill — Khi build, phải cover:
- [ ] Cross-channel view: Paid + Organic + ASO + Social + IAM cùng một report
- [ ] Attribution model: install từ channel nào → CR/ARPPU/retention khác nhau thế nào?
- [ ] Budget allocation recommendation: dựa trên LTV per channel, không chỉ CPI
- [ ] business_metrics_analytic_v2.md là core framework của skill này — đảm bảo tích hợp

#### D4. KB Hygiene — Đặt lịch định kỳ
- [ ] Sau A2 hoàn thành, thiết lập: mỗi tháng đầu tháng → gọi em-thu-ky KB hygiene
- [ ] Thêm vào em-thu-ky SKILL.md: "Monthly KB Hygiene — scan toàn bộ KB, flag entries >60 ngày chưa verify, propose update hoặc archive"

---

### NHÓM E — Quyết định cần Sếp trả lời (chặn các nhóm khác)

#### E1. Brand Auditor enforcement — chọn Hướng A hay B (xem B1)
> Chặn: B1, và toàn bộ brand compliance downstream

#### E2. business_metrics_analytic_v2.md — có muốn move file không?
> Nếu move sang `.claude/skills/`: original file trong Non-Human Resource sẽ không còn ở đó
> Nếu giữ nguyên: tạo symlink reference hoặc pointer trong SKILL.md
> Chặn: A3

#### E3. Full-funnel Leader Skill — timeline và scope
> Khi nào build? Ai lead? Phạm vi: chỉ analytics hay cả orchestration campaign?
> Chặn: D3

#### E4. In-App Marketing Skill — timeline build và ai sở hữu paywall copy?
> Hiện tại paywall copy do ai viết? Copywriter hay trong app trực tiếp?
> Chặn: D2

---

## PHẦN 3 — TỔNG HỢP THEO THỨ TỰ THỰC HIỆN

```
TUẦN NÀY — Làm ngay, không cần quyết định thêm:
├── A1: Sửa em-thu-ky SKILL.md (xóa "chạy ngầm")
├── A2: KB Hygiene lần đầu
├── A3: Convert business_metrics_analytic_v2.md → Skill [cần trả lời E2 trước]
├── B2: Handoff Checklist ASO Specialist → Producer
└── B4: Pre-flight check cho Social Media Specialist

TUẦN NÀY — Sau khi quyết định B1:
└── B1: Brand Auditor enforcement (Hướng A hoặc B)

THÁNG NÀY — Khi có thời gian:
├── B3: Expand ua-paid-ads-specialist
├── C1: Performance feedback loop Paid Ads → Copywriter
├── C2: Social Media Leader stress test + error handling
├── C3: Kill Question tracking file cho The Evil
├── C4: Skill versioning changelog
└── C5: Competitor Intelligence minimum viable tracking

KHI CÓ CAPACITY — Theo thứ tự:
├── D1: A/B Test Manager
├── D2: In-App Marketing Skill [cần trả lời E4]
├── D3: Full-funnel Leader Skill [cần trả lời E3]
└── D4: KB Hygiene định kỳ hàng tháng
```

---

## PHẦN 4 — METRICS ĐO LƯỜNG SAU KHI HOÀN THÀNH

*Dùng để đánh giá hệ thống đã improve chưa sau 30-60 ngày*

| Metric | Baseline hiện tại | Target |
|--------|-----------------|--------|
| % phiên có em-thu-ky checkpoint | ~50% (estimate) | >90% |
| Số lần Brand Auditor được dùng đúng vai trò | 0 | ≥1/tháng |
| % A/B test có tiêu chí win documented trước khi chạy | 0% | >80% |
| KB entries có date stamp | ~50% (estimate) | >95% |
| % phiên business metrics dùng đúng 7-bước framework | Unknown | >80% |
| Số lần SML orchestrate end-to-end không cần Sếp can thiệp | 0 | TBD sau stress test |

---

*Audit by The Evil — 07/04/2026*
*File này cần được review lại sau 60 ngày*
