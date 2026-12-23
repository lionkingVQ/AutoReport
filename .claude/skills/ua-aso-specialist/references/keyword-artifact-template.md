# Keyword Strategy Artifact — Template

> Reference cho ua-aso-specialist khi tạo Keyword Strategy artifact trong Mode A §A.6. Artifact này nhúng trong audit report — Mode B đọc trực tiếp từ đây để viết metadata (không research keyword lại).

---

## Cấu trúc artifact

Artifact có 3 phần: Keyword Map (chi tiết từng keyword), Semantic Cluster Coverage (tổng hợp theo cluster), Keyword Distribution by Field (phân bổ vào metadata field).

---

## Template markdown

```markdown
## Keyword Strategy — [App Name] [Store] [Market]

> Output của Mode A §A.6. Mode B dùng để map keyword vào metadata field.
> Research date: [dd/mm/yyyy] | Nguồn: [KB insights, store search suggest, review sentiment, đối thủ metadata, manual research]

### Keyword Map

| Keyword | Type | Relevance | Volume | Difficulty | Recommended Field | Lý do |
|---------|------|-----------|--------|------------|-------------------|-------|
| [kw1] | Primary | 10/10 | Cao | TB | Title | [lý do: core feature, top search term] |
| [kw2] | Secondary | 8/10 | TB | Thấp | Subtitle | [lý do: differentiation] |
| [kw3] | Branded | 9/10 | Thấp | Thấp | Title | Brand keyword |
| [kw4] | Long-tail | 7/10 | Thấp | Thấp | Keyword Field (iOS) | Semantic expansion |
| [kw5] | Generic | 8/10 | Cao | Cao | Long Desc (Android) | Volume cao nhưng difficult, dùng body |
| ... | | | | | | |

**Type values:**
- `Primary`: keyword chính, must-have trong Title
- `Secondary`: keyword phụ, đi vào Subtitle / Short Desc
- `Branded`: keyword brand name + variant
- `Long-tail`: keyword dài, volume thấp nhưng intent cao
- `Generic`: keyword category, volume cao nhưng difficult
- `Competitor`: keyword đối thủ (nếu có strategy bidding competitor)

**Relevance scoring (1-10):**
- `9-10`: App thực sự là chuyên về keyword này
- `7-8`: App cover feature này nhưng không phải core
- `5-6`: App có partial coverage, risk expectation mismatch
- `<5`: KHÔNG dùng — user search keyword này sẽ thất vọng

### Semantic Cluster Coverage

| Cluster | Keywords | Coverage hiện tại | Target sau proposal |
|---------|----------|-------------------|---------------------|
| Core (feature chính) | [kw1, kw2, ...] | 85% | 90% |
| [Category-specific cluster 1] | [list] | 40% → gap | 70% |
| [Category-specific cluster 2] | [list] | 60% | 80% |
| Branded + variant | [brand kw list] | 100% | 100% |
| Long-tail seasonal | [seasonal kw] | 20% | 50% (focus ở Long Desc) |

**Coverage calculation:** Tỷ lệ keyword trong cluster đã xuất hiện trong metadata hiện tại. Gap > 30% = missed opportunity cần Mode B address.

### Keyword Distribution by Field

**iOS Fields:**

| Field | Limit | Recommended keywords | Keyword density target |
|---|---|---|---|
| Title | 30 chars | [primary + branded] | Primary đầu tiên |
| Subtitle | 30 chars | [secondary + benefit CTA] | Secondary, không trùng Title |
| Keyword Field | 100 chars | [long-tail + synonyms + secondary variants] | Comma-separated, KHÔNG trùng Title/Subtitle |

**Android Fields:**

| Field | Limit | Recommended keywords | Keyword density target |
|---|---|---|---|
| Title | 50 chars | [primary + branded + benefit] | Primary đầu + brand cuối |
| Short Description | 80 chars | [primary + CTA] | Natural sentence, primary ít nhất 1 lần |
| Long Description | 4000 chars | [all keywords] | Primary 2-3% density, secondary 1-2%, synonyms |

### Keyword Gap Analysis (optional — khi có competitor data)

| Keyword | Volume | App hiện tại | [Competitor 1] | [Competitor 2] | Gap | Action |
|---|---|---|---|---|---|---|
| [kw] | Cao | Rank 25 | Rank 3 | Rank 8 | Competitor chiếm top | [Bid ASA, optimize metadata] |
| [kw] | TB | Không rank | Rank 5 | Không rank | Competitor-only | [Add vào Keyword Field iOS, Long Desc Android] |

### Localization Notes

| Market | Keyword bản địa (không dịch!) | Lý do chọn |
|---|---|---|
| [Market 1] | [kw bản địa] | User search suggest cho thấy user địa phương gõ thế này, không phải transliterate từ English |
| [Market 2] | [kw bản địa] | Review sentiment cho thấy user dùng từ này |

---

## Guidelines khi fill template

1. **KHÔNG để field trống.** Nếu không có data, ghi `[CẦN RESEARCH]` hoặc `[HYPOTHESIS]`.
2. **Relevance 1-10 phải justify** — không chấm cao cho keyword mà app không thực sự deliver.
3. **Recommended Field phải realistic với quota** — keyword 20 chars không thể đẩy vào Subtitle 30 chars nếu đã có primary keyword.
4. **Coverage % tính trên metadata HIỆN TẠI** — baseline cho so sánh sau proposal.
5. **Localization: KHÔNG dịch keyword** — research keyword bản địa qua store search suggest của market đó.
```

---

## Khi nào artifact là "complete"?

Mode A output artifact CHỈ khi 3 điều kiện:

- [ ] Keyword Map có ít nhất 8-12 keywords, phủ cả Primary + Secondary + Long-tail
- [ ] Semantic Cluster Coverage có ít nhất 3 clusters với % coverage
- [ ] Keyword Distribution by Field có đủ field của store target (iOS full 3 fields HOẶC Android full 3 fields)

Nếu thiếu 1/3 → Mode A chưa đủ, quay lại A.6 research thêm.

---

## Mode B sử dụng artifact như thế nào

Mode B đọc artifact để:
1. **Map keyword vào metadata field** — dùng cột "Recommended Field"
2. **Validate keyword density** — khi Copywriter craft xong, check density match target
3. **Check semantic coverage** — metadata set mới phủ đủ cluster chưa
4. **Localization check** — caption screenshot + metadata match keyword bản địa

Mode B **KHÔNG research keyword lại** — nếu thấy thiếu keyword cho market, ghi rõ "cần add keyword X (lý do)" và quay lại hỏi Mode A output lại artifact.

---

## Anti-patterns

**❌ Artifact chỉ list keyword không có relevance score**
- Đúng: mọi keyword phải có relevance. Keyword relevance < 5 → bỏ, expectation mismatch.

**❌ Recommended Field trùng nhau cho quá nhiều keyword**
- Đúng: balance — Title 2-3 keyword max, Subtitle 1-2, Keyword Field long-tail nhiều.

**❌ Dịch keyword từ English sang market language**
- Đúng: research keyword bản địa qua store search suggest.

**❌ Volume/Difficulty bỏ trống "chưa có data"**
- Đúng: research qua store search suggest ordering (suggestion cao = volume cao), đối thủ ranking, 3rd-party tool nếu có.

**❌ Artifact dài nhưng không có Gap Analysis khi report là competitor audit**
- Đúng: competitor audit → Keyword Gap section bắt buộc.
