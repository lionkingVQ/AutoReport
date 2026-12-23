# Domain Checklist — Content Production

> Reference cho The Evil khi review output từ: **copywriter**, **ua-aso-specialist (Mode B)**, **brand-auditor**.

---

## 1. Data Hygiene — "Data có đúng không?"

| # | Check | Flag nếu |
|---|-------|----------|
| 1.1 | Copy/metadata đúng character limits per platform? (App Store title 30 chars, subtitle 30, Play Store title 50, short desc 80) | Vượt limit mà không note |
| 1.2 | Market/language đúng? (Copy JP phải bằng Japanese, không mix English trừ khi có lý do) | Copy sai ngôn ngữ target market |
| 1.3 | Brand voice guidelines đã đọc trước khi viết? | Copy không align brand voice (check `knowledge-base/brand/`) |
| 1.4 | Evidence linking: mỗi recommendation có dẫn nguồn (user insight, data point, A/B test result)? | Recommendation không có evidence |
| 1.5 | Product features referenced đúng? (Feature có tồn tại trong app?) | Quảng cáo feature chưa launch hoặc đã deprecated |

## 2. Comparison Rules — "So sánh có hợp lệ không?"

| # | Check | Flag nếu |
|---|-------|----------|
| 2.1 | Copy frameworks (AIDA, PAS) có phù hợp context? (Store listing ≠ ad copy ≠ push notification) | Framework cho advertising áp dụng cho store listing không giải thích |
| 2.2 | Competitor copy comparison: cùng market, cùng platform, cùng segment? | So copy JP competitor với VN Mazii |
| 2.3 | A/B test reference: test có đủ sample size và duration? | Cite A/B test với <1,000 impressions hoặc <7 ngày |
| 2.4 | Peer Voice vs Brand Voice: đã chọn đúng cho segment? (VN audience cần peer voice khác JP audience) | Voice mismatch với target segment |

## 3. Must-Have Sections — "Output có đủ không?"

### Copywriter Output:

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 3.1 | Voice selection rationale (tại sao Brand Voice hay Peer Voice cho context này) | Không giải thích voice choice |
| 3.2 | Format selection rationale (tại sao carousel vs video vs image) | Format chọn không có lý do |
| 3.3 | A/B variants (ít nhất 2 variants cho headline/CTA) | Chỉ 1 version, không có variants |
| 3.4 | Target segment specification | Copy cho "ai đó" chung chung |

### ASO Producer Output:

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 3.5 | Metadata proposal kèm reasoning per element (tại sao keyword này ở title vs subtitle vs keyword field) | Metadata không có lý do placement |
| 3.6 | Screenshot brief kèm user intent per screen (screen 1 = hook, screen 2 = key feature, ...) | Screenshots liệt kê features mà không có storytelling arc |
| 3.7 | Competitive metadata analysis (top 3 competitor titles/subtitles) | Proposal không reference competitor |
| 3.8 | Character count per field (title X/30, subtitle X/30, ...) | Không ghi character usage |

### Brand Auditor Output:

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 3.9 | Brand voice consistency score across touchpoints | Audit chỉ 1 touchpoint |
| 3.10 | Visual identity consistency check | Chỉ audit copy, bỏ visual |
| 3.11 | Brand perception vs brand intention gap | Chỉ audit output, không check user perception |

## 4. Domain-Specific Fallacies

| # | Fallacy | Check |
|---|---------|-------|
| 4.1 | **"Winning ad hook = winning store listing"** — Ad copy (interrupt attention) khác store listing (search intent, trust building). Hook ads có thể mislead trên store | Cross-channel copy recommendation có adjust cho context? |
| 4.2 | **"More keywords = better ASO"** — Keyword stuffing giảm readability → giảm CR. Title phải balance keyword + brand + clarity | Keyword density có hy sinh readability? |
| 4.3 | **"Copy framework = quality copy"** — Áp dụng AIDA/PAS mechanically không tạo copy tốt. Framework là scaffold, không phải formula | Copy đọc lên tự nhiên hay forced theo framework? |
| 4.4 | **"Overpromise in copy"** — Promise lớn → install tăng → nhưng expectation mismatch → uninstall tăng → rating giảm → net negative | Copy có promise nào product không deliver? |
| 4.5 | **"Copy-paste across markets"** — Dịch literal không phải localization. Cultural context, pain points, formality level khác nhau per market | Copy localized hay chỉ translated? |
| 4.6 | **"Screenshot = feature list"** — Screenshots hiệu quả kể story, không liệt kê features. User lướt 2 giây, không đọc chi tiết | Screenshot brief có storytelling arc hay feature dump? |
