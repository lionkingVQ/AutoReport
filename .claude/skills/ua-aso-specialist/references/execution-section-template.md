# ASO Asset Proposal Template — PHẦN B Execution (Mode B)

> Reference cho ua-aso-specialist Mode B khi sản xuất ASO assets (metadata + screenshots).
> Template này là KHUNG đề xuất output. Mỗi section đều yêu cầu EVIDENCE.

---

## Cách dùng — APPEND vào report Mode A

Mode B **KHÔNG tạo file mới**. Mở report Mode A đã được Sếp duyệt trong `Reports/ASO/` → append PHẦN B vào cuối.

**Kết quả cuối:** 1 file report duy nhất chứa PHẦN A (Audit & Strategy) + PHẦN B (Execution — đề xuất + copy sẵn dùng).

### Cấu trúc skeleton khi append

```markdown
[... PHẦN A đã có ...]

---

# PHẦN B: EXECUTION PROPOSAL

> Phần này được thêm sau khi Sếp duyệt PHẦN A (Audit & Strategy).
> Ngày sản xuất: [dd/mm/yyyy]
> Sản xuất bởi: ASO Specialist (Mode B)

## B1. Executive Summary — Execution
- Scope sản xuất: [metadata / screenshots / full]
- Dựa trên: PHẦN A audit + Keyword Strategy artifact (§A.6 trong PHẦN A)
- [KHÔNG CÓ AUDIT] nếu chạy Mode B trực tiếp (không có report Mode A)

## B2. Metadata Proposal
[Từng field theo format "Metadata Field Template" bên dưới]

## B3. Screenshot Proposal
[Từng screenshot theo format "Screenshot Template" bên dưới]

## B4. Localization Notes
[Per market — keyword bản địa, tone, cultural]

## B5. A/B Test Recommendations
[Bảng test plan — variable, variant A/B, metric, priority]

## B6. Dependencies & Risks
- [CẦN]: thiết kế screenshots theo brief này
- [RỦI RO]: keyword [X] có relevance thấp
- [HYPOTHESIS]: [X] chưa verify

## B7. Implementation Checklist
[ ] Duyệt metadata với team
[ ] Thiết kế screenshots theo brief
[ ] Setup A/B test (PPO iOS / Store Listing Experiments Android)
[ ] Schedule What's New cho update tiếp theo
[ ] Lưu snapshot hiện tại (trước update) để so sánh sau
```

---

## Template: Full ASO Asset Proposal (chi tiết cho mỗi section B2-B7)

```markdown
# ASO Asset Proposal: [App Name] — [Store(s)] [Market(s)]

**Ngày:** [dd/mm/yyyy]
**Người yêu cầu:** [Tên/Role]
**Người thực hiện:** ASO Asset Producer (AI-assisted)
**Scope:** [Full proposal / Chỉ metadata / Chỉ screenshots]
**Ngôn ngữ output:** [Tiếng Việt / English / ngôn ngữ bản địa của thị trường / ...]

---

## 1. Executive Summary

### Bối cảnh
[2-3 câu mô tả tình huống hiện tại — từ audit report hoặc store data]

### Mục tiêu Proposal
[Proposal này giải quyết vấn đề gì? Tối ưu metric nào? CTR? CR? Cả 2?]

### Nguồn dữ liệu sử dụng
| Nguồn | Chi tiết | Độ tin cậy |
|-------|----------|------------|
| Knowledge Base | [files nào đã đọc] | CONFIRMED |
| Store API data | [fetch ngày nào] | CONFIRMED |
| User cung cấp | [thông tin gì] | CONFIRMED |
| Audit report | [file nào, ngày nào] | CONFIRMED |
| [HYPOTHESIS] | [giả định gì] | CẦN VERIFY |

### Tóm tắt đề xuất
- **Metadata:** [1 câu tóm tắt thay đổi chính]
- **Screenshots:** [1 câu tóm tắt story angle và lý do]
- **Kỳ vọng:** [metric nào sẽ cải thiện, ước tính bao nhiêu]

---

## 2. Evidence Base — Dữ liệu làm căn cứ

### 2.1 User Insights
| Insight | Nguồn | Độ tin cậy |
|---------|-------|------------|
| [vd: User TW dùng Voice Search nhiều] | KB insights/tw.md | CONFIRMED |
| [vd: 72% user search "[từ khoá tính năng lõi]" trước] | Review analysis | CONFIRMED |
| [vd: User trẻ (18-25) chiếm 60%] | [CẦN DATA] | HYPOTHESIS |

### 2.2 Đối thủ Analysis
| Đối thủ | Điểm mạnh | Điểm yếu | Cơ hội cho mình |
|---------|-----------|----------|-----------------|
| [App A] | [X] | [Y] | [Z] |
| [App B] | [X] | [Y] | [Z] |

### 2.3 Market Data
| Data point | Giá trị | Nguồn |
|------------|---------|-------|
| [vd: Top keyword volume] | [X] | Store search suggest |
| [vd: Seasonal peak] | [tháng X] | KB/đối thủ pattern |

### 2.4 Current Listing Performance (Baseline)
| Metric | Giá trị hiện tại | Benchmark | Gap |
|--------|-----------------|-----------|-----|
| Title | "[hiện tại]" | [best practice] | [gap] |
| Subtitle/Short Desc | "[hiện tại]" | [best practice] | [gap] |
| Screenshots | [số lượng, chất lượng] | [8/8, hook mạnh] | [gap] |
| Rating | [X] ★ | >=4.5 | [gap] |

---

## 3. Keyword Strategy

### 3.1 Keyword Map

| Keyword | Type | Relevance | Volume | Difficulty | Field | Lý do |
|---------|------|-----------|--------|------------|-------|-------|
| [kw1] | Primary | 10/10 | Cao | Trung bình | Title | Core feature, top search term |
| [kw2] | Secondary | 8/10 | Trung bình | Thấp | Subtitle | Differentiation keyword |
| [kw3] | Long-tail | 7/10 | Thấp | Thấp | Keyword Field | Semantic expansion |
| ... | | | | | | |

### 3.2 Semantic Cluster Coverage

| Cluster | Keywords | Status hiện tại | Status sau proposal |
|---------|----------|-----------------|---------------------|
| [Core cluster] | [kw1, kw2, ...] | ✅ Covered | ✅ Enhanced |
| [Cluster nhu cầu theo mùa vụ] | [kw3, kw4, ...] | ❌ Missing | ✅ Added |
| [Cluster tính năng chuyên sâu] | [kw5, kw6, ...] | ⚠️ Partial | ✅ Full |

### 3.3 Keyword-Product Relevance Check

| Keyword | Relevance | Risk | Mitigation |
|---------|-----------|------|------------|
| [kw với relevance <8] | [X]/10 | Expectation mismatch | [strategy] |

---

## 4. Metadata Proposal

### 4.1 Title — [Store] [Market]

**Hiện tại:** "[copy hiện tại]" ([X]/[limit] ký tự, [Y]% quota)
**Đề xuất A:** "[copy mới]" ([X]/[limit] ký tự, [Y]% quota)

**Lý do thay đổi:**
- **Algorithm:** [tại sao ranking tốt hơn — keyword placement, semantic]
- **User:** [tại sao user hiểu/click hơn — clarity, benefit]
- **Evidence:** [data cụ thể từ KB, reviews, đối thủ]

**Keywords:** [keyword] (Primary, [X]/10) + [keyword] (Secondary, [X]/10)
**Framework:** [tên framework — lý do chọn]

**Đề xuất B (A/B test):** "[variant B]"
- Khác: [điểm khác]
- Khi nào B tốt hơn: [tình huống]

**Trade-off:** [rủi ro, điều cần lưu ý]

---

[LẶP LẠI TƯƠNG TỰ CHO:]

### 4.2 Subtitle (iOS) / Short Description (Android)
### 4.3 Keyword Field (iOS only)
### 4.4 Long Description
### 4.5 What's New
### 4.6 Promotional Text (iOS)

---

## 5. Screenshot Proposal

### 5.0 Story Angle & Framework

**Story Angle:** [tên angle — vd: "Problem → Solution Journey"]
**Lý do chọn angle này:**
- User insight: [data]
- Đối thủ: [gap]
- Market: [behavior]

**Framework tổng thể:** [vd: AIDA — với PAS cho first 3]
**Lý do:** [tại sao framework này, không phải framework khác]

### 5.1 Screenshot 1 of 8 — [Vai trò: "HOOK"]

**Vị trí:** 1/8
**Touchpoint:** [iOS Search Results → CTR] [Product Page → CR]
**Caption:** "[headline text]"
**Màn hình app:** [mô tả màn hình cụ thể, trạng thái nào, dữ liệu mẫu gì]

**Lý do chi tiết:**
- **User insight:** [data cụ thể — vd "72% user search từ khoá thuộc cluster tính năng lõi"]
- **Algorithm:** [tại sao — vd "caption chứa primary keyword của cluster lõi"]
- **Đối thủ:** [context — vd "đối thủ A không có bold stat trên SS1"]
- **Framework:** [tên + lý do — vd "Statistical Hook — tạo credibility ngay"]
- **Painpoint giải quyết:** [painpoint cụ thể] (hoặc "Hook — chưa giải quyết painpoint, tạo curiosity")

**Ghi chú thiết kế:**
- Layout: [A/B/C/D — lý do]
- Focal point: [element nào nổi bật nhất]
- Caption style: [font size, position, contrast]
- Brand elements: [màu, logo, consistency]

---

[LẶP LẠI CHO SCREENSHOT 2-8]

---

### 5.9 Tổng kết Screenshot Mapping

| # | Caption | Vai trò | Painpoint/Feature | Evidence | Framework |
|---|---------|---------|-------------------|----------|-----------|
| 1 | "..." | Hook | — | [nguồn] | HSO |
| 2 | "..." | Clarity | [painpoint A] | [nguồn] | PAS |
| 3 | "..." | Differentiation | [feature X] | [nguồn] | FAB |
| 4 | "..." | Depth | [painpoint B] | [nguồn] | FAB |
| 5 | "..." | Depth | [painpoint A+B] | [nguồn] | BAB |
| 6 | "..." | Transformation | [result] | [nguồn] | BAB |
| 7 | "..." | Trust | Social proof | [nguồn] | Social Proof |
| 8 | "..." | CTA | — | — | CTA |

### 5.10 Painpoint → Screenshot Mapping

| Painpoint | Evidence | Screenshots | Cách giải quyết |
|-----------|----------|-------------|-----------------|
| [Painpoint A] | [KB/review data] | #2, #5 | SS2: giới thiệu, SS5: chứng minh kết quả |
| [Painpoint B] | [User input] | #4 | SS4: show feature giải quyết |
| [Painpoint C] | [Đối thủ gap] | #3 | SS3: differentiation |

---

## 6. Localization Notes

### [Market 1]
- **Keyword differences:** [keyword bản địa vs English]
- **Tone adjustment:** [lý do]
- **Cultural notes:** [màu sắc, hình ảnh, reference]
- **Screenshot caption:** [VIẾT LẠI, không dịch — ghi lý do]

---

## 7. A/B Test Recommendations

| Test | Variable | Variant A | Variant B | Metric | Priority |
|------|----------|-----------|-----------|--------|----------|
| 1 | [vd: First 3 screenshots] | [current] | [proposed] | CTR (iOS) | P0 |
| 2 | [vd: Short Description] | [current] | [proposed] | CTR (Android) | P1 |
| 3 | [vd: Icon] | [current] | [new concept] | CTR | P2 |

---

## 8. Dependencies & Risks

### Dependencies
| Item | Chi tiết | Người/Team chịu trách nhiệm |
|------|----------|----------------------------|
| Screenshot design | Cần designer thực hiện theo brief | Design team |
| App screenshot captures | Cần bản build mới nhất | Dev team |
| A/B test setup | PPO (iOS) / Store Listing Experiments (Android) | ASO team |

### Risks
| Risk | Mức độ | Mitigation |
|------|--------|------------|
| [vd: Keyword X relevance 7/10] | MEDIUM | Theo dõi CR + reviews 2 tuần đầu |
| [vd: Bold claim chưa verify] | HIGH | A/B test trước khi roll out |
| [HYPOTHESIS] items | MEDIUM | Verify trước khi implement |

---

## 9. Implementation Checklist

- [ ] Duyệt proposal với stakeholders
- [ ] Finalize metadata copy
- [ ] Brief designer cho screenshots
- [ ] Review screenshots draft
- [ ] Capture app screenshots (real data)
- [ ] Setup A/B test
- [ ] Submit metadata update
- [ ] Upload screenshots mới
- [ ] Lưu snapshot hiện tại (trước khi update) để so sánh sau
- [ ] Schedule review sau 2 tuần (CTR/CR changes)
- [ ] Schedule review sau 1 tháng (ranking + retention impact)
```

---

## Notes khi dùng template

1. **KHÔNG để bất kỳ field nào trống** — nếu không có data, ghi [CẦN DATA] hoặc [HYPOTHESIS]
2. **Mỗi [HYPOTHESIS] phải có cách verify** — "Check bằng cách: ..."
3. **Evidence phải cụ thể** — "KB cho thấy" (file nào, dòng nào), không phải "data cho thấy"
4. **Trade-off cho mỗi đề xuất** — không chỉ nói "tốt" mà nói "tốt NHƯNG cần lưu ý X"
5. **Luôn có Variant B** cho assets quan trọng (Title, Subtitle, First 3 Screenshots)
