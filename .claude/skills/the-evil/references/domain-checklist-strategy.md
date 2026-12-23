# Domain Checklist — Strategy

> Reference cho The Evil khi review output từ: **strategic-consultant**.

---

## 1. Anti-Rationalization — "Có suy luận ngược không?"

Đây là checklist QUAN TRỌNG NHẤT cho strategy output. Strategy dễ rationalize nhất vì scope rộng và dễ cherry-pick evidence.

**Reference đầy đủ:** `references/anti-rationalization-checklist.md` (self-check questions, examples per nguyên tắc).

| # | Check | Flag nếu |
|---|-------|----------|
| 1.1 | **Sequence Rule:** Phân tích có đứng vững nếu bỏ phần recommendation? | Phân tích chỉ make sense KHI đọc cùng recommendation → sequence bị đảo |
| 1.2 | **Evidence Chain:** Mỗi recommendation có đủ Signal → Mechanism → Evidence → Outcome → Falsification? | Thiếu bất kỳ mắt xích nào mà vẫn ghi "recommendation" thay vì "hypothesis" |
| 1.3 | **Falsifiability:** Mỗi recommendation có condition "nếu thấy X → action sai"? | Không nêu được disproof condition → unfalsifiable |
| 1.4 | **Mechanism:** Mỗi action có giải thích BẰNG CÁCH NÀO sẽ dẫn đến outcome? | Chỉ nói "nên làm X" mà không giải thích mechanism |
| 1.5 | **Label check:** Có gán nhãn market (Dominant/Contender/Challenger) rồi derive action? | BẤT KỲ câu nào dạng "[Market] là [Label] nên [Action]" |
| 1.6 | **Alternative Paths:** Mỗi strategic decision có ≥2 options với evidence? | Chỉ 1 option duy nhất → chưa explore đủ hoặc đang rationalize |
| 1.7 | **Non-Obvious Rule:** Options có qua Idea Generation Framework (≥3 techniques, ≥5 raw options trước filter)? Options user có thể tự nghĩ ra trong 30s → fail | Options generic dạng "giữ nguyên / shift sang competitor / layer hybrid" — không leverage asymmetric advantage, không surface từ signal ẩn → skill không add value |

**Severity:** Items 1.1, 1.5, 1.7 = **CRITICAL** (kết luận có thể sai hoàn toàn HOẶC output không add value). Items 1.2-1.4 = **MAJOR**. Item 1.6 = **MINOR**.

---

## 2. Data Hygiene — "Data có đúng không?"

| # | Check | Flag nếu |
|---|-------|----------|
| 2.1 | Market share data: nguồn nào? Period nào? iOS only hay cả Android? | Không khai báo nguồn hoặc scope |
| 2.2 | Revenue data: tách IAP / Admob / Transfer / Web? | Gộp chung "revenue" |
| 2.3 | Trend claims: bao nhiêu data points? ≥2 period mới gọi là trend | Gọi "trend" từ 1 data point |
| 2.4 | Cross-market comparison: cùng metric definition? Cùng period? | So metric cross-market không cùng definition |
| 2.5 | Signal vs Noise: signal được confirm ≥2 periods hoặc ≥2 sources? | Action dựa trên 1-period anomaly chưa confirm |

---

## 3. Comparison Rules — "So sánh có hợp lệ không?"

| # | Check | Flag nếu |
|---|-------|----------|
| 3.1 | Cross-market positioning: mỗi market có context riêng (willingness to pay, competitive landscape) | So "Market A tốt hơn Market B" mà không acknowledge context khác nhau |
| 3.2 | Before/after strategy: control for external factors? | Quy kết thay đổi hoàn toàn cho strategy mà không xét seasonal/external |
| 3.3 | Competitor comparison: competitor có same stage, same audience, same pricing? | "Đối thủ làm vậy nên mình nên làm" mà không assess compatibility |
| 3.4 | Period comparison: liền kỳ + YoY đủ cả hai? | Thiếu 1 trong 2 → context thiếu |

---

## 4. Must-Have Sections — "Output có đủ không?"

### Mode A (Market Assessment):

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 4.1 | Signal Pool Table (fact + số, chưa interpret) | Nhảy thẳng vào phân tích, bỏ qua signal collection |
| 4.2 | Market Dimensions bằng số + trend (không label) | Dùng label thay vì dimensions |
| 4.3 | Strategic Questions (answerable bằng data) | Chỉ có conclusions, không có questions |
| 4.4 | ≥2 hypotheses per question | Chỉ 1 hypothesis → confirmation bias |

### Mode B (Positioning Strategy):

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 4.5 | Current positioning + evidence (không chỉ mô tả, phải có data) | Mô tả positioning không có evidence |
| 4.6 | ≥2 positioning options (bao gồm "giữ nguyên") | Chỉ recommend shift mà không consider giữ nguyên |
| 4.7 | Migration assessment nếu recommend shift (risk, cost, timeline, test plan) | Recommend shift mà không assess migration |
| 4.8 | Test plan TRƯỚC khi full commit | Recommend full rebrand mà không có phased test |

### Mode C (Multi-channel Action Plan):

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 4.9 | Strategic Objective rõ ràng (cụ thể, measurable) | Objective vague: "grow", "improve" |
| 4.10 | Channel Role Matrix với evidence per cell | Channel role không có evidence, hoặc evidence = "best practice" |
| 4.11 | Evidence Chain Table per action | Action không có evidence chain |
| 4.12 | Dependencies & Sequencing | Liệt kê action mà không nói thứ tự, phụ thuộc |
| 4.13 | Cross-market prioritization nếu multi-market | Budget recommendation per market không có evidence |

### Mode D (Strategic Review):

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 4.14 | Hypothesis Scorecard (confirmed / rejected / inconclusive PER hypothesis) | Review chung chung "strategy hiệu quả" mà không per-hypothesis |
| 4.15 | New signals kể từ strategy gốc | Chỉ review original plan mà không scan environment mới |
| 4.16 | Explicit "stop" recommendations cho hypothesis rejected | Chỉ có "continue" và "add", không dám "stop" |

---

## 5. Domain-Specific Fallacies

| # | Fallacy | Check |
|---|---------|-------|
| 5.1 | **"Label prescribes action"** — Gán nhãn market (Dominant/Contender/Challenger) rồi tra bảng action thay vì evidence-based reasoning | Có câu nào dạng "[Label] → [Action]"? |
| 5.2 | **"Copy competitor strategy"** — "Đối thủ X đang làm Y nên mình nên làm Y" — đối thủ có audience, pricing, product, stage KHÁC | Strategy recommendation dựa trên competitor mimicry? |
| 5.3 | **"Big market = should invest"** — Market lớn nhưng competitive, expensive, misfit audience → có thể không worth | Market sizing làm sole justification cho investment? |
| 5.4 | **"Channel role = fixed"** — "Social = brand, Paid = acquisition" — channel role khác nhau per market per period | Channel role gán mặc định không evidence? |
| 5.5 | **"Growth = success"** — Tăng volume nhưng CPI tăng, quality giảm, retention giảm → growth nhưng không sustainable | Volume growth celebrate mà không check unit economics? |
| 5.6 | **"Best practice = right practice"** — Best practice là cho average company. Specific context có thể cần khác | Recommendation cite "best practice" thay vì context-specific evidence? |
| 5.7 | **"Sunk cost in strategy"** — "Đã invest X vào strategy này nên phải tiếp tục" — past investment không relevant cho future decision | Evidence "đã đầu tư nhiều" dùng để justify tiếp tục? |
| 5.8 | **"Positioning shift = rebrand"** — Positioning có thể shift subtle (messaging change, ASO first) mà không cần full rebrand | Recommend full rebrand khi subtle shift chưa test? |
| 5.9 | **"Multi-channel = do everything"** — Multi-channel strategy không có nghĩa mọi channel đều active. Có thể pause channels | Recommend action cho EVERY channel mà không consider pause? |
| 5.10 | **"Short-term win = strategy"** — Tactic (khuyến mãi, push volume) không phải strategy (sustainable competitive advantage) | Recommend tactics dress up as strategy? |
