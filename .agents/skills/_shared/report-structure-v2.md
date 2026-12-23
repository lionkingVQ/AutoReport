# Cấu trúc báo cáo chuẩn v2 — 5 khối, quyết định trước số sau

> Canonical reference cho tất cả skill produce analytical report.
>
> **Apply cho:** leader-mkt, ua-leader, ua-paid-ads-specialist, ua-aso-specialist, performance-leader, per-monet-specialist, social-media-leader, social-media-specialist.
>
> **Thứ tự v2.1 (đổi 29/07/2026):** Chốt → Executive Summary → Bảng số → Detail → Note. Lý do: người ra quyết định đọc kết luận trước, số chứng minh sau — bản cũ (số trước, quyết định ở dòng ~86) làm người đọc chìm trước khi chạm bảng P1.

---

## Nguyên tắc cốt lõi

| # | Nguyên tắc | Áp dụng |
|---|---|---|
| 1 | **Quyết định trước, số sau** | Thứ tự khối: Chốt (≤5 dòng) → Exec Summary → Bảng số → Detail. Người đọc nắm được "cần làm gì" trong 1 màn hình đầu. |
| 2 | **Report chính gọn** | Detail analysis (correlation, cross-check) làm "trong đầu" — không ghi vào report. Chỉ note 1 dòng/phương pháp ở Section 4. |
| 3 | **Headline dạng bảng** | Section 1, 2, 3 đều dùng bảng. Không văn xuôi liền câu cho metric/finding. |
| 4 | **Ngân sách độ dài** | Single-market ≤ ~150 dòng; multi-market ≤ ~250 dòng. Vượt → phần vượt chuyển xuống Phụ lục / Section 3.5 (mở theo trigger), KHÔNG nở report chính. |
| 5 | **Detail mở rộng theo yêu cầu** | Chỉ mở full correlation breakdown khi user nói "report chi tiết" / "deep-dive" / "full analysis" / "phân tích sâu". |
| 6 | **Root cause = ĐÃ KIỂM bằng số, giả thuyết là phương án cuối** | Cross-check data trong đầu trước khi ghi. **Trước khi ghi "giả thuyết / có thể / cần kiểm tra / cần xác nhận": dữ liệu trên đĩa có kiểm được không? Có → kiểm rồi ghi nguyên nhân kèm số, KHÔNG ghi giả thuyết.** Còn dư → giả thuyết phải nêu **trường dữ liệu còn thiếu + nguồn lấy nó**; "cần kiểm tra thêm" trơ trọi = việc chưa làm xong. Ghi ngắn, không ghi chuỗi suy luận. Cổng 3 của [`analysis-integrity.md`](analysis-integrity.md). |
| 7 | **Ownership metric rõ ràng** | Specialist chỉ report metric domain mình. Leader aggregate toàn bộ specialists dưới quyền. Không chồng chéo. |
| 8 | **Ngôn ngữ trung tính** | Không dùng từ bias ("vấn đề lớn/nhỏ", "nghiêm trọng", "mạnh/yếu"). Dùng **priority** ("P1/P2/P3") thay cho severity. Không ghi filler. Từ cần quét: mạnh, đáng kể, hy sinh, nghiêm trọng, bất chấp, red flag, bright spot, healthy, rất… (checklist ở `.claude/skills/leader-mkt/SKILL.md`). |
| 9 | **Tầng bằng chứng dán nhãn** | Phát biểu về một THAY ĐỔI phải phân biệt **bản ghi cài đặt** (T1: có giá trị cũ→mới) · **quan sát từ chỉ số** (T2: suy từ chuỗi chi/lượt theo ngày) · **lời kể** (T3) · **suy diễn có nhãn** (T4). Bảng "đã triển khai" chỉ nhận T1 — T2 xuống khối riêng ghi rõ *không phải hành động*. Cổng 2 của [`analysis-integrity.md`](analysis-integrity.md). |
| 10 | **Phạm vi khớp mục đích** | Chỉ đưa vào bảng chỉ số những đơn vị **cùng mục tiêu** với chỉ số đang tối ưu; đơn vị mục tiêu khác → khối riêng + route bộ phận sở hữu. Độ hạt số phải khớp Scope ở header (số cấp toàn cầu không làm proxy cho lát 1 thị trường). Cổng 5 của [`analysis-integrity.md`](analysis-integrity.md). |
| 11 | **Bàn giao Sheet/kế hoạch: gọn, đúng thứ người nhận mô tả** | Khi sản phẩm là Google Sheet / workbook / kế hoạch (không phải report `.md`): chỉ dựng **đúng các tab người nhận mô tả** (hoặc ngầm hiểu từ thứ tự họ kể), mỗi tab đọc được trong **~1 màn**. Bố cục **bảng NGANG** (cột = phase/thị trường; hàng = thời gian, mục tiêu, người thực hiện; ngưỡng qua phase = ma trận chỉ số × phase), **ô ≤ ~2 dòng**, ký hiệu màu (✔ ⚠ ◐ ✘) thay đoạn văn/gạch đầu dòng, ẩn lưới + viền mảnh, chiều cao hàng đều; ghi chú kỹ thuật dài → dòng chú thích nhỏ cuối tab. Chi tiết khác (rủi ro, RACI, KPI dài, Gantt, bằng chứng, phụ lục) **ẩn hoặc chỉ dựng khi được hỏi**. Chưa chắc họ cần gì → bắt đầu bằng bản NGẮN để họ xin thêm. Kỷ luật số liệu giữ (ngày dữ liệu, nhãn "đề xuất"/"đã kiểm") nhưng nén 1 dòng. Nguồn: Leader MKT - LuongTD, 21/10/2026 — workbook 19 tab bị chê "quá bừa bãi và nhiều thông tin thừa"; bản 2 tab sau đó vẫn bị chê vì phase xếp theo hàng + đoạn văn/gạch đầu dòng dài trong ô. |

---

## Mục lục báo cáo (đúng thứ tự render)

| # | Section | Mục đích | Format |
|---|---|---|---|
| 0 | **Chốt (TL;DR)** | Verdict + quyết định cần gật — đọc 30 giây là đủ hành động | ≤5 dòng bullet |
| 1 | **Executive Summary** | Vấn đề / Root cause / Giải pháp per Market × Platform + bảng hành động hợp nhất | 1 bảng per M×P (+1 bảng gộp) |
| 2 | **Bảng số tổng (Headline Metrics)** | Số chứng minh cho Section 0-1 + so sánh | 1-3 bảng |
| 3 | **Detail Report** | Chi tiết số liệu + actions đã làm + yếu tố chính + next steps | 4 bảng per M×P |
| 4 | **Note** | Methodology / caveats / nguồn data | 5-10 dòng |

---

## Header bắt buộc đầu report

```markdown
# [BÁO CÁO X] — [Market/Scope] [Period]

**Sản phẩm:** [Tên sản phẩm] ([MÃ])
**Ngày báo cáo:** YYYY-MM-DD
**Yêu cầu bởi:** [Vị trí] - [Tên]
**Phân tích bởi:** [Skill name]
**Period so sánh:** PoP [...] | YoY [...]
**Nguồn dữ liệu:** [list file]
**Scope:** [ví dụ: Re = Transfer+Web loại Admob, Me/Re default = Me/Re_NoAdmob]
```

**`Sản phẩm:` là trường BẮT BUỘC** (repo quản lý một danh mục nhiều sản phẩm). Vị trí thư mục đã nói sản phẩm nào, nhưng report bị copy/gửi ra ngoài thì mất thông tin đó — nên phải ghi trong header. Báo cáo so ngang nhiều sản phẩm: ghi `**Sản phẩm:** So sánh danh mục — MA, MJ, HA` và đặt ở `Portfolio/Reports/`. Cách xác định sản phẩm đang xét: [`product-scope-protocol.md`](product-scope-protocol.md).

---

## Section 0: Chốt (TL;DR) — ngay sau header, TRƯỚC mọi bảng

Khối duy nhất được đứng trước Exec Summary. **≤5 dòng bullet, không bảng:**

```markdown
## 0. Chốt

- **Tình hình:** [1 câu + số key, ví dụ: "Install iOS JP +15.7% PoP, CPA +2.7%"]
- **Nguyên nhân chính:** [1 câu, hypothesis đã cross-check]
- **Cần quyết:** [1-3 gạch — quyết định cần user gật HOẶC action P1 sẽ làm nếu không ai phản đối]
- **Rủi ro lớn nhất:** [1 câu caveat ảnh hưởng kết luận — bỏ dòng này nếu không có]
```

Quy tắc: mỗi dòng ≤25 từ; số trong Chốt phải khớp Section 2; KHÔNG đưa finding dưới cổng materiality vào Chốt. Report không có quyết định nào cần gật → dòng "Cần quyết" ghi "Không — giữ trạng thái, theo dõi [metric] đến [mốc]".

---

## Section 1: Executive Summary

### Format bắt buộc

Per **Market × Platform** (không gộp platform), mỗi block 1 bảng:

```markdown
### [MARKET] [PLATFORM]

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | [1 câu + số key] | [hypothesis từ data] | [action cụ thể] | [metric + target direction] |
```

**Giới hạn:** ≤5 dòng P per Market × Platform. Finding thứ 6 trở đi → Section 3 hoặc phụ lục, không nở Exec Summary.

### Quy tắc nội dung

| Cột | Quy tắc |
|---|---|
| **Priority** | P1 / P2 / P3 — ưu tiên xử lý trước/sau. P1 = xử lý trước. |
| **Vấn đề** | 1 câu. Kèm số key (ví dụ: "iOS Số đơn PoP -6.7%, User -9.6%"). Mô tả trung tính. |
| **Root cause** | Hypothesis có evidence từ data (cross-check trong đầu). Nếu chưa chắc → "Likely: [X]" hoặc "Assumption: [X]". |
| **Giải pháp** | Action cụ thể, không phải "audit/verify/investigate". Nếu thông tin chưa đủ → 2 nhánh (if X → A, else → B). |
| **Cải thiện metric** | Metric đo lường được + direction (↑/↓) + target nếu có (ví dụ: "ARPPU ↑ từ 462K → 500K trong 2 tháng"). |

### Bảng hành động hợp nhất (BẮT BUỘC khi ≥2 Market × Platform)

Cuối Section 1, gộp MỌI action P1/P2 từ các block trên vào MỘT bảng — người đọc thấy toàn bộ việc cần làm ở 1 chỗ, không phải nhặt từ từng market:

```markdown
### Hành động hợp nhất (xếp theo tiền)

| # | Priority | Market × Platform | Action | Metric + Target | Money at stake / Trọng số Δ | Owner/Dept |
|---|:---:|---|---|---|---:|---|
```

- **Xếp theo money at stake** (khi có, từ engine decomp) hoặc **trọng số đóng góp Δ metric tổng** — KHÔNG xếp theo mức "trông xấu" của tỉ lệ.
- Chỉ P1/P2. P3 ở lại block per-market.
- Single market × single platform: bỏ bảng này (block per-market đã đủ).

### Trường hợp đặc biệt

- **Platform Re < 5% market**: 1 dòng, không cần bảng.
- **Không phát hiện vấn đề** cho 1 platform: 1 dòng "Không phát hiện vấn đề trong period, giữ trạng thái."
- **Aggregate market row:** Nếu multi-market, thêm 1 bảng "Tổng toàn report" ở cuối Section 1.

---

## Section 2: Bảng số tổng (Headline Metrics)

### Bảng headline

**Template single-market:**

| Metric | Current | PoP (abs) | Δ PoP (%) | YoY (abs) | Δ YoY (%) | KPI target | Đạt KPI? |
|---|---:|---:|---:|---:|---:|---:|:---:|

**Template multi-market** (thêm cột "Trọng số"):

| Market | Metric | Current | Δ PoP | Δ YoY | Trọng số đóng góp Δ tổng |
|---|---|---:|---:|---:|---:|

**Normalize period:** Luôn normalize daily avg khi PoP period length khác nhau. Ghi trong header.

### Domain metric catalog per skill

**Nguyên tắc:** Specialist chỉ include metric của domain mình trong Section 2. Leader aggregate toàn bộ specialists dưới quyền.

| Skill | Level | Domain metrics BẮT BUỘC |
|---|---|---|
| **leader-mkt** | Top aggregator | Re (Tổng + NoAdmob), IAP, Admob, Mobile, Web, ME tổng, Me/Re_NoAdmob, Số đơn, ARPPU, User tổng, CPI blended |
| **ua-leader** | Aggregator UA | User Tổng (= User Ads + User Organic), Impression Tổng, CR Install blended, CPI blended — aggregate của paid-ads + aso |
| **ua-paid-ads-specialist** | Specialist | User Ads, Impression Ads, CR Install Ads, CPI Ads, Spend, Conversion. Không đụng organic. |
| **ua-aso-specialist** | Specialist | **User Organic (organic-real)** — iOS loại ASA (file API organic-only), Android chỉ Search+Explore (loại UAC). Decompose theo source type. iOS funnel: Impression→PPV→Install, CR Install ghi CẢ /PPV và /Impression. Android funnel: PPV→Install→CR (không có Impression). Không đụng paid. Cấu trúc riêng: `ua-aso-specialist/references/report-templates.md` Template 4. |
| **social-media-leader** | Aggregator Social | Owned + Earned + Booking aggregate. Posts (owned/earned/booking), Reach (owned/earned/booking), Engagement, ER, Follower Δ, Số video booked, Số KOL/KOC. Aggregate của social-specialist + booking-specialist. |
| **social-media-specialist** | Specialist | Owned + Earned only — Posts owned, Reach owned, Engagement owned, ER owned, Seeding posts, Seeding reach, Seeding engagement. Không đụng Booking. |
| **social-booking-specialist** | Specialist | Booking only — Số video booked, Số KOL/KOC booked, Reach booking, Engagement booking, ROI booking. |
| **performance-leader** | Aggregator Performance | Aggregate 3 specialists: CR paywall, ARPPU, Số đơn, Re/user, Retention D7/D30, Activation rate, Push open rate |
| **per-monet-specialist** | Specialist | CR paywall, ARPPU, Số đơn, Re/user, Pricing elasticity. Không đụng retention/activation. |
| **per-funnel-specialist** | Specialist | Activation rate, Install→Active CR, Drop-off per stage funnel. |
| **per-iam-specialist** | Specialist | Retention D7/D30, Push open rate, Session frequency, Banner CTR. |

**Ownership test:** Nếu 1 metric xuất hiện trong bảng Section 2 của 2 specialist khác nhau → vi phạm nguyên tắc, phải move về Leader hoặc chọn 1 specialist owner.

### Khung đánh giá chi phí 3 chiều (BẮT BUỘC cho skill có Re/ME metrics)

Áp dụng cho: **leader-mkt, ua-leader, performance-leader, per-monet-specialist**. Không judge Me/Re một chiều — luôn kết hợp 3 dimensions:

| # | Dimension | Công thức | Ý nghĩa |
|---|---|---|---|
| 1 | **Me/Re_NoAdmob** (ratio) | ME Tổng / (Re - Admob) | MKT spend efficiency — denominator là Re MKT tạo ra, loại Admob |
| 2 | **Net Profit** (absolute) | Re_NoAdmob - ME Tổng | Tiền thực lãi sau MKT cost |
| 3 | **LTV proxy** (per-user) | Transfer / User Tổng | Per-user value trend — user chất hay số |

**Bảng pattern judgment (dùng để kết luận hiệu quả chi phí):**

| Me/Re | Net Profit | LTV proxy | Kết luận |
|:---:|:---:|:---:|---|
| ↑ | ↑ | ↑ | Growth investment profitable — scale đang sinh lãi thật |
| ↑ | ↑ | flat/↓ | Caution — scale sinh lãi nhưng per-user value không tăng, dựa volume |
| ↑ | ↓ | — | Thực sự kém hiệu quả — spend tăng nhưng profit giảm |
| ↓ | ↑ | ↑ | Efficient growth (ideal) — ít spend hơn, profit + value đều tăng |
| ↓ | ↓ | — | Contraction — cắt spend quá đà hoặc market shrink |

**Quy tắc output:** Bảng Section 2 (cho leader-mkt / aggregator) thêm 3 cột cuối: Me/Re_NoAdmob | Net Profit | LTV proxy. Ghi kết luận pattern 1 dòng dưới bảng headline.

### Re scope disambiguation (BẮT BUỘC đầu phân tích)

Dùng AskUserQuestion hỏi Re scope trước khi phân tích:
- Re = All (Transfer + Admob + Web)
- Re = Transfer + Web (loại Admob)
- Re = Transfer only (loại cả Admob và Web — MKT core, default khuyến nghị)

**Me/Re mặc định = Me/Re_NoAdmob.** Admob ở Caveat, route Product (report only). Chi tiết (cơ cấu doanh thu, công thức, ngưỡng): `knowledge-base/data-notes/revenue-scope.md` của sản phẩm đang xét (PHÉP ĐỔI GỐC — [`product-scope-protocol.md`](product-scope-protocol.md)).

---

## Section 3: Detail Report

### Template per Market × Platform

```markdown
## [MARKET] [PLATFORM]

### 1. Bảng số liệu

| Metric | Current | PoP (abs) | Δ PoP | YoY (abs) | Δ YoY |
|---|---:|---:|---:|---:|---:|

### 2. Actions đã triển khai trong kỳ

| Action | Triển khai | Period | Nguồn bản ghi | Kết quả đo được | Ghi chú |
|---|---|---|---|---|---|

*(Nếu có mục suy từ chỉ số — chi tiêu đổi, ngừng chi, thứ hạng đổi — tách xuống bảng riêng ngay dưới, tiêu đề "Quan sát từ số liệu — KHÔNG phải hành động".)*

### 3. Yếu tố chính gây thay đổi + trọng số

| Yếu tố | Δ metric | Trọng số ước tính | Note ngắn |
|---|---|---:|---|

### 4. Next Steps

| Priority | Action | Lý do (1 câu) | Metric cải thiện | Target + Timeline | Dept route |
|:---:|---|---|---|---|---|
```

### Quy tắc nội dung

| Phần | Quy tắc |
|---|---|
| **Bảng số liệu** | Full metrics của skill domain (per Section 1 catalog). Cột Δ có emoji flag nếu cần (🟢/🔴/⚠️). Không từ bias. |
| **Actions đã triển khai** | **Chỉ nhận bản ghi cài đặt (T1)** — lịch sử thay đổi của kênh/store (có giá trị cũ → mới), cột giá thầu/`*Modified` trong bản xuất, log đẩy store, ghi chú phát hành của store, entry `knowledge-base/actions/` có mô tả việc đã làm. **Cột "Nguồn bản ghi" bắt buộc điền** — không điền được thì dòng đó KHÔNG thuộc bảng này. Thứ suy từ chỉ số (chi = 0 → "đã tắt", chi giảm → "đã giảm ngân sách") là **quan sát**, xuống bảng riêng: kênh tìm kiếm thường không tiêu hết ngân sách, chi giảm không phải hành động (Leader MKT chỉnh 22/08/2026). Lời kể của user/PIC ghi rõ "theo [vai] xác nhận", KHÔNG thăng cấp thành bản ghi khi còn nguồn T1 chưa dò. Nếu chưa đo được kết quả → "Timeline đo sau X tuần". |
| **Đối chiếu hành động theo Ô** | Mọi ô Δ ≥ 15% (PoP hoặc YoY) ở BẤT KỲ bảng nào phải có kết quả đối chiếu hành động, điền **sau khi đã dò đủ 3 nguồn**: lịch sử thay đổi cài đặt · chuỗi theo ngày ở tầng dưới · sổ hành động + mùa vụ đã verify. Dò xong không thấy gì → ghi "không có thao tác ghi nhận", KHÔNG bỏ trống và KHÔNG chuyển thành câu hỏi cho người đọc. |
| **Yếu tố chính** | Liệt kê tất cả yếu tố drive Δ, ước tính % contribution. Dừng ở đây — không viết correlation analysis chi tiết. |
| **Next Steps** | Action cụ thể (không audit, không verify). Lý do 1 câu. Metric + target rõ. Route dept nếu không phải scope skill này. |

### Quy tắc Actions (Next Steps) — BẮT BUỘC

Actions phải là **phương án cải thiện chỉ số**, KHÔNG phải bước thu thập thông tin.

| Sai | Đúng |
|---|---|
| "Audit ASO listing" | "Cải thiện Store Listing TW: refresh metadata + screenshots → target PPV Rate >8%" |
| "Đo ROI Campaign" | "Apply campaign concept Nhả vía vào JLPT cycle T6 + T12 → target Số đơn daily +10% vs T3 baseline" |
| "Verify CR sustainability" | "Optimize paywall CTA layer 2 (test removed premium-only badge) → target CR paywall +1.5pts" |
| "Investigate AppReferrer" | "Set up campaign tracking UTM per channel → target attribution coverage ≥80% MoM" |

**Quy trình xử lý khi thông tin thiếu:**
1. Tự tìm data trước (Raw Data, KB) hoặc hỏi user TRƯỚC khi đề xuất. Không để "audit/verify" thành action cuối.
2. Nếu user xác nhận không có data → đặt Hypothesis + phương án kiểm tra.
3. Nếu chưa biết điều kiện → ghi cả 2 nhánh: `Nếu [X]: action A. Nếu không: action B.`

### Không viết trong Section 3

- Correlation analysis chi tiết (Ads↔Organic, Social↔User, Ads↔CR, Admob derivative...) → làm "trong đầu", note ở Section 4.
- Campaign impact per-metric breakdown chi tiết → gộp vào "Yếu tố chính" với trọng số.
- Hypothesis alternatives deep-dive → gộp ngắn ở "Yếu tố chính" hoặc note Section 4.
- Pre-mortem scenarios → thuộc The Evil review, không vào report chính.

---

## Section 4: Note

### Format

```markdown
## Note

### Phương pháp phân tích (đã thực hiện trong đầu)
- [Checklist 1 dòng per phương pháp]
- Ví dụ: "Đã check correlation Paid Ads spend × User Organic T1T2 VN → không detect cannibalization (r < 0.3)"
- Ví dụ: "Đã normalize PoP daily avg: T1T2 59d vs T11T12 61d"
- Ví dụ: "Đã apply 3-dimension cost eval: Me/Re ↑ + Net flat + LTV ↑ = Caution"

### Caveats
- [Data gap / seasonal / methodology limit]
- Ví dụ: "Tet Minicamp KPI file còn #REF!, cần team Campaign chốt số cuối"

### Nguồn dữ liệu
- [list files + path]
```

### Quy tắc nội dung

- **Phương pháp phân tích:** Mỗi dòng ≤ 15 từ. Document cross-check đã làm.
- **Caveats:** Chỉ caveat ảnh hưởng kết luận. Không list caveat generic.
- **Nguồn dữ liệu:** Path ngắn, đủ để trace lại.

---

## Trigger mở detail report

Mặc định theo 5 khối trên. Mở rộng sub-section correlation chi tiết vào Section 3 chỉ khi user nói:

- "report chi tiết"
- "deep-dive [topic]"
- "full analysis"
- "phân tích sâu [topic]"
- "bóc tách chi tiết [metric]"
- "cho anh xem chi tiết correlation X với Y"

Khi có trigger, thêm **Section 3.5: Correlation Analysis** với sub-heading per correlation:

```markdown
### 3.5 Correlation analysis (mở theo yêu cầu)

#### [Metric A] × [Metric B]
- Data points: [number]
- Correlation r: [value]
- Mechanism hypothesis: [...]
- Evidence FOR / AGAINST: [...]
```

---

## Checklist pre-output (self-check trước khi export file)

- [ ] Section 0 Chốt ≤5 dòng ngay sau header, có dòng "Cần quyết", số khớp Section 2
- [ ] Thứ tự khối đúng: Chốt → Exec Summary → Bảng số → Detail → Note
- [ ] Section 1 là bảng (Priority/Vấn đề/Root cause/Giải pháp/Metric), không văn xuôi; ≤5 dòng P per M×P
- [ ] Multi-market (≥2 M×P): có bảng Hành động hợp nhất cuối Section 1, xếp theo money at stake / trọng số Δ
- [ ] Section 2 bảng đủ metric domain của skill này (per catalog), không metric ngoài domain
- [ ] 3-dimension cost eval (Me/Re + Net Profit + LTV proxy) áp dụng nếu skill có Re/ME metrics
- [ ] Re scope + Me/Re_NoAdmob default confirmed đầu phân tích
- [ ] Section 3 Next Steps là action cải thiện (không audit/verify)
- [ ] Không còn câu "cần kiểm tra thêm / cần xác nhận / có thể do X" mà dữ liệu trên đĩa kiểm được — đã kiểm và ghi nguyên nhân kèm số (cổng 3 `analysis-integrity.md`)
- [ ] Bảng "đã triển khai" chỉ có bản ghi cài đặt + cột Nguồn bản ghi; thứ suy từ chỉ số nằm ở bảng "Quan sát từ số liệu" riêng (cổng 2)
- [ ] Mọi ô Δ ≥15% đã đối chiếu đủ 3 nguồn hành động (lịch sử cài đặt · chuỗi theo ngày · sổ hành động + mùa vụ)
- [ ] Không có phát biểu "không có dữ liệu / không tách được" nào chưa qua cổng 1 (đọc header thật + hỏi suy-ra-được + vét 4 đường lấy)
- [ ] Trước khi cộng/gộp: đã khai độ hạt · snapshot · đơn vị tiền · phạm vi · trạng thái đã-xử-lý cho từng file nguồn; phân bổ theo tỉ trọng (không chia đều) (cổng 4)
- [ ] Đơn vị tiền giữ nguyên tệ nguồn; nếu quy đổi thì có tỷ giá + ngày + nguồn tỷ giá
- [ ] Mốc lịch/mùa vụ dùng làm neo đã verify từ nguồn CÓ NGÀY + kiểm thứ trong tuần (cổng 6)
- [ ] Đơn vị có mục tiêu khác chỉ số đang tối ưu KHÔNG nằm trong bảng chỉ số chính / Chốt / Exec (cổng 5)
- [ ] Mọi câu "đã kiểm" về thứ có hình là ĐO đầu ra người đọc thấy, không suy từ dấu hiệu gián tiếp (cổng 7)
- [ ] Section 3 không có correlation analysis chi tiết (trừ khi user trigger detail)
- [ ] Section 4 có note methodology đã làm trong đầu
- [ ] Ngân sách độ dài: single-market ≤ ~150 dòng, multi-market ≤ ~250 dòng — vượt thì cắt xuống phụ lục
- [ ] Header đủ: Ngày, Yêu cầu bởi, Period, Scope, Nguồn data
- [ ] PoP normalize daily nếu period length khác nhau
- [ ] Double compare (PoP + YoY) có cả số tuyệt đối và %
- [ ] Naming convention đúng: `{market}_{dept}_{platform}_{YYYYMMDD}_{topic}_{period}.md`
- [ ] Export vào `Reports/{dept}/` đúng folder
- [ ] Scan ngôn ngữ: không "vấn đề lớn/nhỏ", "nghiêm trọng", "mạnh/yếu", filler

---

## Ví dụ Section 0 (Chốt)

```markdown
## 0. Chốt

- **Tình hình:** Re VN -5.7% PoP (daily), YoY vẫn +32.8%; drop tập trung Adr (-10.2%) + Web (-12.8%).
- **Nguyên nhân chính:** ~45% drop từ Admob -53% (Product giảm ad placement — ngoài scope MKT); Web drop chưa có action giải thích.
- **Cần quyết:** (1) Duyệt reallocate budget Adr→iOS theo bảng Hành động hợp nhất; (2) Web: gật phương án A (UTM tracking) trước 05/08.
- **Rủi ro lớn nhất:** Số Web chưa reconcile với nguồn thanh toán — kết luận Web có thể đổi sau đối soát.
```

---

## Ví dụ Section 2 (BM report multi-market)

```markdown
## 2. Bảng số tổng

| Market | Platform | Re (M VND) | Δ PoP (daily) | Δ YoY | Me/Re_NoAdmob | Net Profit (M) | LTV proxy (K/user) | Trọng số Re drop |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| VN | iOS | 383.6 | +3.8% 🟢 | +64.3% 🟢 | 17.85% | 293.9 | 15.3 | — |
| VN | Adr | 186.4 | -10.2% 🔴 | +47.9% 🟢 | 36.88% | 103.1 | 8.2 | ~45% (từ Admob -53%) |
| VN | Web | 59.3 | -12.8% 🔴 | -48.2% 🔴 | 76.9% | 13.7 | 0.8 | ~20% |
| VN | **Tổng** | **629.3** | **-5.7%** | **+32.8%** | 29.2% | 410.7 | — | — |

**Pattern judgment (3-dim eval):**
- VN iOS: Me/Re +1.2 ppt + Net ↑ + LTV ↑ = Growth profitable (scale đúng hướng)
- VN Adr: Me/Re +14.2 ppt + Net ↓ = Kém hiệu quả (spend tăng, profit giảm)
- VN Web: Me/Re +40.1 ppt + Net ↓ = Kém hiệu quả (cần verify allocation)

> Lưu ý wording: pattern judgment ghi delta khách quan `+X ppt`, KHÔNG dùng "mạnh/yếu/rất mạnh" (nhất quán nguyên tắc 6 — bản trước của ví dụ này từng dùng "↑ mạnh" gây mâu thuẫn spec).
```

---

## Đề xuất nằm trong báo cáo — KHÔNG có file proposal riêng

KHÔNG tạo file đề xuất riêng, KHÔNG có thư mục `proposals/`, KHÔNG có cổng "chờ duyệt" tách rời.

| Thứ | Ở đâu |
|---|---|
| Đề xuất | section "Đề xuất / Action" trong CHÍNH file report |
| Quyết định của user | trong phiên, ngay sau khi đọc report |
| Task sau khi chốt | `knowledge-base/actions/[thị-trường]/[bộ-phận].md` |

Report → user đọc → chốt → triển khai tiếp **trong cùng phiên**.
