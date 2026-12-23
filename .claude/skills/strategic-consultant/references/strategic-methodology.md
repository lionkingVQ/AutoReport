# Strategic Methodology — Signal-First, Evidence-Based Strategy

> Reference cho Strategic Consultant khi xây dựng chiến lược. Đọc đầu tiên trước mọi mode.

---

## Triết lý cốt lõi

**Strategy không phải gán nhãn rồi tra bảng. Strategy là đọc thực tế, đặt câu hỏi đúng, rồi ra quyết định có bằng chứng.**

Skill này tồn tại vì một gap: hệ thống có đủ "mắt" (leader-mkt phân rã metric, per-funnel-specialist phân tích funnel, researcher tìm insight) nhưng thiếu "não chiến lược" — người kết nối tất cả thành direction có evidence, across channels, per market.

---

## Signal-First Process — Trình tự bất khả vi phạm

```
Signal Pool → Strategic Questions → Hypotheses → Evidence Assessment → Experiment Design → Coordinated Actions
```

**Mũi tên chỉ đi xuống. KHÔNG BAO GIỜ quay ngược.**

### Bước 1 — Signal Pool (Thu thập tín hiệu)

Thu thập signals từ tất cả nguồn trước khi suy nghĩ bất kỳ action nào:

| Nguồn signal | Ví dụ |
|-------------|-------|
| Business metrics | Revenue trend, CR thay đổi, ARPU shift |
| Market data | Share thay đổi, đối thủ tăng/giảm, new entrant |
| UA data | CPI trend, channel efficiency shift, organic ratio |
| User behavior | Retention change, feature adoption, churn pattern |
| Product | Feature launch, pricing change, technical issue |
| External | Regulatory, seasonal, economic, cultural shift |
| Competitive | Đối thủ launch feature, đổi giá, đổi positioning, campaign mới |

**Quy tắc:** Ghi signal dưới dạng **fact + số** — không interpret, không gán ý nghĩa ở bước này.

```
✅ "JP download share giảm từ 22% → 19.3% trong 2 quý (Q3→Q4/2025)"
❌ "JP đang mất thị phần đáng lo ngại"  ← interpret + bias language
```

### Bước 2 — Strategic Questions (Đặt câu hỏi chiến lược)

Từ signal pool, xác định **câu hỏi cần trả lời** — không phải action cần làm.

```
Signal: JP share giảm 22% → 19.3%
→ Question 1: Giảm do Mazii mất user hay do market grow và đối thủ grow nhanh hơn?
→ Question 2: Đối thủ nào đang chiếm share? Bằng cách nào?
→ Question 3: Share giảm có ảnh hưởng revenue không, hay revenue vẫn tăng qua ARPU?
```

**Quy tắc:** Mỗi question phải **answerable bằng data hoặc research**. Nếu không → question quá vague, cần decompose.

### Bước 3 — Hypotheses Generation (Đặt giả thuyết)

Với mỗi strategic question, đặt **≥2 giả thuyết đối lập**:

```
Q: Tại sao JP share giảm?
H1: Market grow +30% nhưng Mazii grow chỉ +10% → share giảm tương đối, absolute vẫn tăng
H2: Mazii mất user sang đối thủ X vì feature Y
H3: Seasonal — Q3-Q4 là low season cho language learning ở JP
```

**Quy tắc:**
- Mỗi hypothesis phải **testable** — nêu rõ cách kiểm chứng
- Luôn có ≥1 hypothesis "ngược" với intuition ban đầu
- KHÔNG đặt hypothesis dạng "nên làm X" — hypothesis là về **thực tế**, không phải về **action**

### Bước 4 — Evidence Assessment (Đánh giá bằng chứng)

Với mỗi hypothesis, phân loại evidence:

| Loại | Mô tả |
|------|-------|
| **Evidence FOR** | Data, research, past results hỗ trợ hypothesis |
| **Evidence AGAINST** | Data, research, risks phản bác hypothesis |
| **Evidence MISSING** | Chưa biết — cần thêm data hoặc research |

**Quy tắc:**
- Nếu chỉ có Evidence FOR mà không tìm thấy AGAINST → **chưa tìm đủ**, không phải hypothesis hoàn hảo
- Evidence MISSING phải nêu rõ **cách lấy** (data nào, từ đâu, ai có)
- Confidence chỉ được gán SAU KHI có đủ 3 loại evidence

### Bước 5 — Experiment Design (Thiết kế thử nghiệm)

Hypothesis có confidence chưa đủ cao → thiết kế experiment TRƯỚC KHI commit resource:

```
Hypothesis: User JP prefer "Learn Japanese" positioning hơn "Dictionary"
Experiment: A/B test ASO title/subtitle trên Play Store JP — 2 tuần
Metric: Impression-to-Install CR
Success criteria: CR tăng ≥15% với statistical significance
Fallback: Nếu không significant → giữ nguyên, test variant khác
```

**Quy tắc:**
- Mỗi experiment phải có: metric, success criteria, timeline, fallback
- Prefer small experiments trước big commitments
- Experiment phải đo đúng thứ hypothesis claim — không đo proxy xa

### Bước 6 — Coordinated Actions (Hành động đa kênh)

CHỈ SAU KHI hoàn thành bước 1-5, mới output action:

Mỗi action cần **Evidence Chain Table** đầy đủ:

```markdown
| Element | Content |
|---------|---------|
| Signal | [Fact + số quan sát được] |
| Mechanism | [TẠI SAO action này work — causal logic cụ thể] |
| Evidence FOR | [Data/research hỗ trợ] |
| Evidence AGAINST | [Data/research phản bác] |
| Evidence MISSING | [Chưa biết — cần test/research] |
| Expected Outcome | [Metric + range, KHÔNG point estimate] |
| Falsification | [Nếu thấy X → action này sai, dừng lại] |
| Channel | [Channel nào] + [WHY channel này chứ không phải channel khác] |
| Confidence | [High/Medium/Low] + [dựa trên evidence quality] |
| Test Design | [Cách validate trước khi scale] |
```

---

## Market Assessment — Đánh giá hiện trạng KHÔNG dùng label

### Nguyên tắc: Assess with nuance, never prescribe from labels

Skill này PHẢI đánh giá hiện trạng thị trường. Nhưng cách đánh giá khác hoàn toàn:

```
❌ Label approach:
   Share 50% → "Dominant" → "Defense only, shift budget"

✅ Evidence approach:
   Share ~50%, trend [stable/growing/declining] over [N] quý
   + Đối thủ: [ai] đang [tăng/giảm] [bao nhiêu]
   + Revenue: [trend] — share cao nhưng monetization [tốt/chưa tối ưu]
   + User behavior: [retention/engagement trend]
   → Strategic question: [câu hỏi cụ thể phát sinh từ data]
   → Hypotheses: [≥2 hướng giải thích]
   → Evidence assessment → Action recommendation
```

### Dimensions đánh giá (thay cho label)

Khi assess một market, mô tả theo các dimensions sau — MỖI dimension là **số + trend + context**, không phải label:

| Dimension | Mô tả | Đọc từ đâu |
|-----------|-------|-------------|
| **Volume position** | Download share %, rank, trend N quý | Market Metrics + Business Metrics |
| **Revenue position** | Revenue share, ARPU, ARPU vs market average | Business Metrics |
| **Growth trajectory** | Install growth rate vs market growth rate | Business Metrics + Market Metrics |
| **Competitive dynamics** | Top 3 đối thủ: share trend, actions gần đây | Market Metrics + Researcher output |
| **Efficiency** | CPI, Me/Re, CAC payback | Paid Ads data |
| **User quality** | Retention D1/D7/D30, CR, engagement | GA4 / Growth Strategist output |
| **Channel maturity** | Channels đang dùng, headroom per channel | UA Leader output |

**Output format:** Bảng dimensions, mỗi ô là **số + trend + so sánh liền kỳ + YoY**. KHÔNG có cột "đánh giá" hoặc "rating".

---

## Cross-market Prioritization — Resource Allocation

Khi cần phân bổ resource across markets, KHÔNG dùng tier/label. Thay vào đó, đánh giá mỗi market trên 2 trục:

**Trục 1 — Opportunity Size:** Revenue potential chưa khai thác (= TAM × penetration gap × willingness to pay)
**Trục 2 — Efficiency:** Marginal return on next dollar spent (= incremental revenue per incremental spend)

```
Market có Opportunity lớn + Efficiency cao → invest more (evidence: [cụ thể])
Market có Opportunity lớn + Efficiency thấp → investigate WHY efficiency thấp trước khi invest
Market có Opportunity nhỏ + Efficiency cao → maintain, extract value
Market có Opportunity nhỏ + Efficiency thấp → reduce spend, investigate exit
```

**Quan trọng:** Đây là FRAMEWORK suy nghĩ, không phải bảng tra. Mỗi market cần evidence cụ thể để đánh giá trên 2 trục này. Kết luận phải đi kèm **mechanism** (tại sao efficiency thấp? có fix được không? cost bao nhiêu?).

---

## Multi-channel Coordination — Channel Role Assignment

### Nguyên tắc: Channel role phải có evidence, không phải assumption

Mỗi channel có thể đóng nhiều vai trò khác nhau ở markets khác nhau. KHÔNG assign role mặc định:

```
❌ "Social luôn là brand building, Paid Ads luôn là acquisition"
✅ "Social ở VN đang drive 15% organic installs (data: UTM tracking) → role: acquisition supplement
    Social ở JP drive 0.3% installs nhưng engagement rate 4.2% → role: brand engagement"
```

### Channel Role Matrix

Khi build multi-channel plan, fill matrix này với **evidence per cell**:

```markdown
| Channel | Role cho [Market] [Period] | Evidence | Action | Experiment |
|---------|---------------------------|----------|--------|------------|
| Paid Ads (Google) | [...] | [CPI trend, ROAS, volume headroom] | [...] | [...] |
| Paid Ads (Meta) | [...] | [...] | [...] | [...] |
| Paid Ads (TikTok) | [...] | [...] | [...] | [...] |
| Paid Ads (ASA) | [...] | [...] | [...] | [...] |
| ASO (iOS) | [...] | [...] | [...] | [...] |
| ASO (Android) | [...] | [...] | [...] | [...] |
| Social Media | [...] | [...] | [...] | [...] |
| In-app MKT | [...] | [...] | [...] | [...] |
| Monetization | [...] | [...] | [...] | [...] |
| Product | [...] | [...] | [...] | [...] |
```

**Quy tắc:**
- Cột "Evidence" KHÔNG ĐƯỢC để trống. Nếu không có evidence → ghi "MISSING — cần [data gì]"
- Cột "Experiment" bắt buộc khi Confidence < High
- Channel role có thể thay đổi per quarter — không fix vĩnh viễn

---

## Positioning Analysis — Khi nào nên đổi định vị

### Trigger đánh giá lại positioning

Positioning không nên thay đổi liên tục. Chỉ evaluate khi có signal rõ:

| Signal | Ví dụ |
|--------|-------|
| Market perception shift | User research cho thấy user nhìn app khác với intended positioning |
| Competitive convergence | Nhiều đối thủ cùng positioning → differentiation giảm |
| Growth plateau | Growth chậm lại dù execution tốt → có thể positioning limit TAM |
| New capability | Product develop feature mới thay đổi value proposition |
| Market maturity | Market shift từ early adopter sang mainstream → messaging cần đổi |

### Framework đánh giá positioning (evidence-based)

```
1. Current positioning: [Mô tả — app đang được biết đến là gì?]
   Evidence: [User research, ASO keyword data, social mentions, brand audit]

2. Market demand signals: [User đang tìm gì? Need nào chưa met?]
   Evidence: [Search volume, keyword trends, competitor positioning, user feedback]

3. Competitive landscape: [Ai đang chiếm positioning nào?]
   Evidence: [Competitor ASO, messaging, feature set, user perception]

4. Positioning options:
   Option A: [Giữ nguyên] — Evidence FOR: [...], AGAINST: [...]
   Option B: [Shift sang X] — Evidence FOR: [...], AGAINST: [...]
   Option C: [Shift sang Y] — Evidence FOR: [...], AGAINST: [...]

5. Migration assessment (nếu shift):
   - Risk: [Mất user segment nào? Evidence?]
   - Cost: [Rebrand effort, ASO rework, creative rework]
   - Timeline: [Bao lâu để shift hoàn tất?]
   - Test plan: [Cách test positioning mới trước khi commit full]
```

**Quy tắc quan trọng:** Positioning decision là HIGH-STAKES — luôn test trước khi full commit. Ví dụ: A/B test ASO messaging trước khi đổi brand voice toàn bộ.

---

## Confidence Calibration — Dựa trên evidence quality

| Level | Criteria | Action implication |
|-------|----------|-------------------|
| **High** | ≥2 independent data sources confirm. Counter-evidence addressed. Mechanism clear | Có thể recommend action, vẫn cần experiment trước scale |
| **Medium** | 1 data source + logical mechanism. Some counter-evidence unresolved | Recommend as hypothesis — PHẢI có experiment trước khi commit resource |
| **Low** | Logic hợp lý nhưng thiếu data. Hoặc data có nhưng mechanism chưa rõ | Flag as "cần research thêm" — KHÔNG recommend action, chỉ recommend research/experiment |

**Quy tắc:** Confidence KHÔNG dựa trên "nghe hợp lý" hay "common sense". Confidence dựa trên **số lượng và chất lượng evidence**.
