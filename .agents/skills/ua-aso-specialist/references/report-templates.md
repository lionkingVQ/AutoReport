# Report Templates — ASO Specialist (Mode A)

> Reference cho ua-aso-specialist khi xuất report cuối cùng. Chọn template phù hợp với mục đích phân tích.

---

## Template selector

| Mục đích | Template |
|---|---|
| Full audit hiện trạng (chấm 100 điểm 14 hạng mục) | **Template 1** |
| So sánh 2 thời điểm / snapshot | **Template 2** |
| Nghiên cứu đối thủ chi tiết | **Template 3** |
| Health review organic (weekly/monthly) + diagnostic khi User Organic giảm | **Template 4** ⭐ (ASO Organic, cập nhật 15/07/2026) |

---

## Nguyên tắc cốt lõi cho mọi template — BẮT BUỘC tuân thủ

1. **Executive Summary = scan-able, ít text, nhiều bảng.** Leadership đọc ExecSum để thấy ngay *vấn đề ở đâu + giải pháp gì*. Không narrative dài, không giải thích context trong ExecSum (đẩy xuống Detail).
2. **PoP TRƯỚC YoY** trong mọi bảng chỉ số. Chênh lệch >20% PoP = structural. YoY bổ sung context loại seasonality, đặt sau.
3. **Detail = per market × platform, top-down funnel decomposition.** Mỗi market-platform là block độc lập: metric tổng → funnel → source → sub-source → root cause → giải pháp.
4. **Giải pháp đi kèm root cause** per block, không gom vào ExecSum hay section cuối.
5. **Ngắn gọn, cắt text thừa.** Mọi dòng narrative không thêm thông tin → cắt. Dùng *Data hợp lệ* (italic 1 dòng) thay cho "đọc số" lặp lại những gì bảng đã nói.
6. **Không giải thích công thức/methodology trong report.** Methodology là default (đọc từ KB `data-notes/`). Nếu user hỏi → trả lời trong chat, không ghi vào report.
7. **Confidence tag BẮT BUỘC** cho mọi root cause + giải pháp: 🟢 Verified / 🟡 Likely / ⚠️ Assumption.

---

## Template 1: Audit hiện trạng

```
# ASO Audit: [App] — [Store] [Market]

| | |
|---|---|
| **Report Date** | [dd/mm/yyyy] |
| **Period** | [Snapshot hiện tại, so sánh với snapshot trước nếu có] |
| **Platform** | iOS / Android / Both |
| **Category** | [Category] > [Sub-category] (→ áp dụng Category Intelligence) |
| **Market** | [Countries] |
| **Nguồn dữ liệu** | [liệt kê: iTunes API, WebFetch, project KB, ...] |
| **Đối thủ benchmark** | [List] |
| **Phân tích bởi** | UA & ASO Specialist |
| **Yêu cầu bởi** | [Tên người yêu cầu — hỏi nếu chưa biết] |

---

## Executive Summary

### ASO Health Score: XX/100 — Hạng [S/A/B/C/D]
(Nếu thiếu data: ghi "ước tính, biên dao động ±X")

[Score bar cho từng tầng — visual overview]

TẦNG 1: Metadata & Keyword (___/35)
  Title:              [██████████░░░░░] X/10
  Subtitle:           [████████░░░░░░░] X/7
  Keyword Coverage:   [████████████░░░] X/10
  Description:        [██████░░░░░░░░░] X/5
  Semantic Relevance: [████████████████] X/3

TẦNG 2: Visual & Conversion (___/25)
  Screenshots:        [████████████░░░] X/10
  Icon & Graphic:     [██████████░░░░░] X/5
  Video & Conversion: [████░░░░░░░░░░░] X/5
  Localization:       [████████░░░░░░░] X/5

TẦNG 3: Health & Product Fit (___/40)
  Rating Health:      [████████████░░░] X/8
  Review Management:  [██████░░░░░░░░░] X/5
  Update Frequency:   [████████████████] X/5
  Product-Listing Fit:[████████░░░░░░░] X/12
  Post-install:       [██████████░░░░░] X/10

**Nhận định tổng thể:** [2-3 câu]
**Lưu ý:** [thiếu data gì? giả định nào?]

**Top 3 vấn đề:**
1. [Issue + impact]
2. [Issue + impact]
3. [Issue + impact]

**Top 3 quick wins:**
1. [Action + expected impact]
2. [Action + expected impact]
3. [Action + expected impact]

---

## First Impression Assessment
Mô tả trải nghiệm user khi nhìn thấy listing lần đầu:
- User search keyword gì để đến đây?
- Ấn tượng đầu tiên: app này là app gì?
- User mường tượng app giải quyết vấn đề gì?
- Có gì khiến user muốn tap vào xem thêm? Hoặc scroll qua?
- So sánh cảm nhận ban đầu vs đối thủ cùng search results

---

## Bảng điểm chi tiết

| # | Hạng mục | Điểm | Mức | Tóm tắt |
|---|----------|------|-----|---------|
| 1 | Title | X/10 | 🟢🔵🟡🟠🔴 | [1-line] |
| ... |

---

## 1. Metadata Audit [chi tiết từng field]
## 2. Visual Assets Audit [screenshots, icon, video]
## 3. Rating & Reviews Health
## 4. Localization Audit
## 5. Semantic Relevance
## 6. Product-Listing Fit
## 7. Đối chiếu KB (nếu có)

---

## 8. Recommendations [action plan với priority]

### 🔴 P0 — Ngay lập tức (tuần này)
1. [Action cụ thể]

### 🟡 P1 — Ngắn hạn (2-4 tuần)
1. [Action cụ thể]

### 🔵 P2 — Trung hạn (1-3 tháng)
1. [Action cụ thể]

---

## 9. A/B Test Roadmap

| Tuần | Test | Yếu tố | Hypothesis | Metric | Priority |
|------|------|---------|-----------|--------|----------|

---

## 10. KPI Tracking

| Metric | Hiện tại | Target 30d | Target 90d |
|--------|---------|-----------|-----------|
| ASO Health Score | /100 | /100 | /100 |

---

## Phụ lục: Raw data, snapshot đề xuất lưu

--- END PHẦN A ---

(Sau khi Sếp duyệt PHẦN A, Mode B append PHẦN B bên dưới)

---

# PHẦN B: EXECUTION PROPOSAL

> Phần này được thêm sau khi Sếp duyệt PHẦN A (Audit & Strategy).
> Ngày sản xuất: [dd/mm/yyyy]
> Sản xuất bởi: UA & ASO Specialist (Mode B)

## B1. Executive Summary — Execution
- Scope sản xuất: [metadata / screenshots / full]
- Dựa trên: PHẦN A audit + Keyword Strategy artifact
- [KHÔNG CÓ AUDIT] nếu chạy Mode B trực tiếp

## B2. Metadata Proposal
[Từng field theo format trong SKILL.md B.1]

## B3. Screenshot Proposal
[Từng screenshot theo format trong SKILL.md B.2]

## B4. Localization Notes

## B5. A/B Test Recommendations

## B6. Dependencies & Risks
- [CẦN]: thiết kế screenshots theo brief này
- [RỦI RO]: keyword [X] có relevance thấp
- [HYPOTHESIS]: [X] chưa verify

## B7. Implementation Checklist
[ ] Duyệt metadata với team
[ ] Thiết kế screenshots theo brief
[ ] Setup A/B test (PPO hoặc Store Listing Experiments)
[ ] Schedule What's New cho update tiếp theo
[ ] Lưu snapshot cho so sánh sau này
```

---

## Template 2: So sánh 2 thời điểm

```
# ASO Comparison: [App] — [Kỳ A] vs [Kỳ B]

## Executive Summary
[Tương tự: người yêu cầu, người phân tích, ngày, nguồn, tóm tắt, lưu ý]

## Tổng quan biến động [bảng delta]
## 1. Metadata Changes
## 2. Keyword Ranking Changes
## 3. Visual Changes
## 4. Rating & Review Trend
## 5. Post-install Signal Changes
## 6. Root Cause Analysis [5 Whys + metric decomposition]
## 7. Đối chiếu KB actions
## 8. Recommendations + Timeline
```

---

## Template 3: Nghiên cứu đối thủ

```
# Competitor Analysis: [App] vs [Đối thủ A] vs [Đối thủ B]

| | |
|---|---|
| **Report Date** | [dd/mm/yyyy] |
| **Category** | [Category] (→ áp dụng Category Intelligence) |
| **Nguồn dữ liệu** | [liệt kê] |
| **Phân tích bởi** | UA & ASO Specialist |
| **Yêu cầu bởi** | [Tên người yêu cầu] |
| **Lưu ý** | [thiếu data gì, giả định nào, quan hệ đặc biệt] |

---

## Executive Summary
- Tóm tắt phân tích: [2-3 câu]
- Đánh giá tổng quan: [1 câu nhận xét chung về vị thế cạnh tranh]

---

## Competitive Benchmark (bảng tổng hợp)

| Hạng mục | [App] | [ĐT1] | [ĐT2] | [ĐT3] | Ghi chú |
|----------|-------|--------|--------|--------|---------|
| Tầng 1: Metadata & Keyword | /35 | /35 | /35 | /35 | |
| Tầng 2: Visual & Conversion | /25 | /25 | /25 | /25 | |
| Tầng 3: Health & Product Fit | /40 | /40 | /40 | /40 | |
| **TỔNG** | **/100** | **/100** | **/100** | **/100** | |

---

## First Impression Assessment
Nếu là user, khi vào Product Page của [đối thủ]:
- Ấn tượng đầu tiên là gì?
- App này giải quyết vấn đề gì?
- Khác gì so với app mình?
- Điều gì khiến user chọn app này thay vì app mình?

---

## Gap Analysis (cho mỗi hạng mục app thấp hơn ĐT tốt nhất >=2 điểm)

Với mỗi gap:
- Gap: [App] = [X], [ĐT tốt nhất] = [Y]
- ĐT làm gì tốt hơn: [Cụ thể]
- Cách bắt kịp: [Action]
- Cách vượt qua: [Điều ĐT chưa làm]

## Cross-Industry Inspiration (nếu phát hiện cơ hội)
- App tham khảo: [App name] — Category: [category]
- Insight: [Họ làm gì hay mà category hiện tại chưa ai làm]
- Áp dụng thế nào: [Cách adapt]

---

## 1. Metadata Comparison
## 2. Visual Benchmark
## 3. Keyword Gap Analysis [+ overlap matrix]

| Keyword | Volume | [App] Rank | [ĐT1] | [ĐT2] | [ĐT3] | Gap? | Action |
|---------|--------|-----------|--------|--------|--------|------|--------|

## 4. Semantic Relevance Comparison
## 5. Advanced Features Comparison [CPP, events, video]
## 6. Product-Listing Fit Comparison
## 7. Recommendations [học gì từ đối thủ + A/B test plan]
```

---

## Template 4: ASO Organic Health Review ⭐ (chuẩn từ 15/07/2026)

Dùng cho: health review organic định kỳ (weekly/monthly) + diagnostic khi User Organic giảm. **Scope: CHỈ User Organic** (iOS = ASC organic-only, đã loại ASA; Android = Search + Explore, loại UAC/Ads). Scan-able, per market × platform, decompose theo source type.

**Cấu trúc 3 phần:** ExecSum (1 dòng/cell: chỉ số User → driver chính) → Detail (journey tổng + theo source type + đề xuất) → Note.

```markdown
# ASO Organic — [App] — [Market(s)] [Period]

| Hạng mục | Thông tin |
|----------|-----------|
| Report Date | dd/mm/yyyy |
| Period | [window] |
| So sánh với | PoP · YoY |
| Data có đến | ASC iOS: [ngày] · Play Adr: [ngày] |
| Nguồn dữ liệu | [markdown links] |
| Analyser | ASO Specialist |
| Requested by | [Vị trí] - [Tên] |
| Scope | Chỉ User Organic (iOS loại ASA; Android Search+Explore, loại UAC) |

---

## Executive Summary

**1 dòng / Market × Platform** — chỉ số User trước, rồi driver chính:

`**[Market] [Platform]:** [±X%] User Organic (PoP) [· YoY ±Y%] — do [driver]`

- **Driver** = chỉ số đóng góp lớn nhất vào Δ User Organic (source type HOẶC funnel stage).
- **1 driver** nếu 1 chỉ số vượt trội (chiếm phần lớn Δ User). **Liệt kê hết** nếu nhiều chỉ số đóng góp gần ngang nhau.
- KHÔNG giải thích chi tiết ở ExecSum — đẩy xuống Detail.

VD:
- `JP iOS: −7,7% User Organic (PoP) · YoY −5,7% — do CR Install −9,7% (Impression đi ngang)`
- `JP Adr: −20,3% User Organic Search (PoP) — do visitors −11,3% và CR −10,1% (đóng góp gần ngang)`

---

## Detail Report

Mỗi Market × Platform 1 block độc lập. Attribution % tính **within-platform** (không gộp pool cross-platform).

### [Market] [Platform] — User Organic [±X% PoP · ±Y% YoY]

**1. Journey tổng**

iOS (4 tầng — CR Install ghi CẢ 2 cách /PPV và /Impression):

| Stage | Cur | PoP | Δ PoP | YoY | Δ YoY |
|---|---:|---:|---:|---:|---:|
| Impression | ... | ... | ... | ... | ... |
| PPV | ... | ... | ... | ... | ... |
| Install (organic) | ... | ... | ... | ... | ... |
| CR Install / PPV | ...% | ...% | ... | ...% | ... |
| CR Install / Impression | ...% | ...% | ... | ...% | ... |

Android (3 tầng — Play không có tầng Impression ở store):

| Stage | Cur | PoP | Δ PoP | YoY | Δ YoY |
|---|---:|---:|---:|---:|---:|
| PPV (visitors) | ... | ... | ... | ... | ... |
| Install (organic) | ... | ... | ... | ... | ... |
| CR Install / PPV | ...% | ...% | ... | ...% | ... |

*Data hợp lệ.* [1 câu: Δ User do stage nào?]

**2. Theo Source Type**

iOS: StoreSearch / Browse / AppReferrer / WebReferrer · Android: Search / Explore

| Source | Install cur | Δ PoP | Δ YoY | Impr·PPV cur | CR | Share |
|---|---:|---:|---:|---:|---:|---:|
| ... | ... | ... | ... | ... | ...% | ...% |

*Data hợp lệ.* [driver chính: source nào + 1 câu].

**3. Đề xuất cải thiện** (ASO lever — logic chain 4 bước)

| # | Vấn đề (chỉ số User/funnel giảm bao nhiêu) | Nguyên nhân (🟢/🟡/⚠️) | Giải pháp (action ASO cụ thể) | Kỳ vọng (chỉ số + target + timeline) |
|---|---|---|---|---|
| 1 | ... | ... | ... | ... |
```

### Note (cuối report)

- **Data freshness:** ghi ngày data mới nhất mỗi platform ở header. Window user yêu cầu vượt ngày có data → ĐÃ báo user + xác nhận window trước khi phân tích (KHÔNG tự lùi window im lặng).
- **Scope:** organic-real — iOS = file API organic-only (`*_api_*.csv`, KHÔNG trừ ASA; file Pháp cũ chỉ archive); Android chỉ Search+Explore (loại UAC "Ads and referrals").
- **Caveat CR (iOS):** nếu Install/PPV > 100% (re-download bỏ qua PPV) → đọc CR theo Install/Impression; vẫn ghi cả 2 để đối chiếu.
- **Caveat data:** anomaly (institutional spike, Browse 0-install, PPV nhiễu...) flag riêng.

### Data sourcing — CSV-first (BẮT BUỘC) + freshness gate

**Thứ tự BẮT BUỘC — chỉ extract data KHÔNG có sẵn trong project:**
1. **Đọc CSV trong `Raw Data/` TRƯỚC.** Check file đã phủ window yêu cầu chưa (ngày min/max trong file).
2. CSV **đã phủ** window → đọc CSV phân tích luôn. **KHÔNG extract, KHÔNG gọi MCP/tool.**
3. CSV **chưa phủ** (thiếu ngày trong window) → **gọi skill `extractor`** với `{source, scope (market/platform/metric), window}` để bù phần thiếu (bảng dưới = nguồn Extractor dùng) → Extractor pull → đổ vào `Raw Data/` → đọc lại từ CSV. Skill phân tích KHÔNG tự chạy script pull — Extractor là puller duy nhất.
4. Extractor pull xong vẫn **không tới được window** (platform chưa cập nhật tới ngày đó) → **freshness gate do Extractor xử lý:** Extractor dùng AskUserQuestion báo "ASC iOS có đến [X], Play Adr có đến [Y]" + hỏi (phân tích window sẵn có / chờ) rồi trả coverage report về skill phân tích. Skill phân tích chỉ nhận kết quả (KHÔNG tự pull, KHÔNG tự AskUserQuestion) — vì việc bù data + hỏi phải xảy ra ở tầng điều phối TRƯỚC khi fan-out. Không tự lùi window im lặng.

> **CSV-first là policy toàn dự án** (`.claude/skills/_shared/data-sourcing-contract.md`). Với ASO càng quan trọng: organic-real cần file 4-source CSV; MCP trả số thô (gồm ASA/UAC) KHÔNG dùng được cho organic funnel → CSV là nguồn chính, extract chỉ bù khi thiếu.

| Platform | Metric | Nguồn Extractor pull bằng (skill phân tích gọi `extractor {source, scope, window}`, KHÔNG tự chạy) | Lưu ý |
|---|---|---|---|
| iOS | Impression/PPV/Install organic per-source (organic-only, đã loại ASA) | `scripts/asc_pull.py` → `Raw Data/UA/ASO/App Store Connect/{Impression,ProductPageView,Install}/*_api_*.csv` | Snapshot pin ngày tạo → cap = ngày snapshot. Muốn mới hơn: pull lại snapshot. MCP `asc_get_analytics` chỉ để xem nhanh (gộp impr+PPV, GỒM ASA — KHÔNG dùng cho organic funnel). |
| Android | Search + Explore per-market (organic) + keyword | `scripts/play_console_export.py --markets <M> --date-range YYYY_MM_DD-YYYY_MM_DD` | Auto-export Play Console UI (country×source + keyword), date-range BẤT KỲ (tuần/tháng). Cần Brave profile còn login: hết hạn → operator chạy `scripts/play_console_login.py --browser brave` 1 lần. |

### Formatting rules (giữ kỷ luật cũ)

- **PoP luôn trước YoY** trong mọi bảng. Số daily avg khi period khác độ dài.
- **Confidence tag** mọi nguyên nhân + giải pháp: 🟢 Verified / 🟡 Likely / ⚠️ Assumption.
- **Within-platform attribution:** % đóng góp tính trong Δ của chính platform đó, KHÔNG gộp iOS+Adr thành 1 pool. So sánh severity giữa platform = ghi magnitude độc lập (VD iOS −8% · Adr −20%).
- **Giải pháp = ASO lever** (metadata/keyword/screenshot/icon/rating), KHÔNG "audit/verify" chung chung, KHÔNG paid/product action (ngoài scope — chỉ được flag cross-team nếu block ASO).
- Narrative dùng *Data hợp lệ.* + 1 câu insight non-obvious. Không paraphrase bảng, không giải thích công thức.

### Khi nào dùng Template 4 vs Template 1

| Trường hợp | Template |
|---|---|
| Audit ASO full 14 hạng mục, 100 điểm (new listing / quarterly full review) | **Template 1** |
| Health review organic định kỳ (weekly/monthly) + diagnostic khi User Organic giảm | **Template 4** |
| Competitor landscape audit | **Template 3** |
| Period-over-period metadata + keyword snapshot | **Template 2** |
