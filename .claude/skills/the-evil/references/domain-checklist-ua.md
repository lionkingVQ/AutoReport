# Domain Checklist — User Acquisition (UA)

> Reference cho The Evil khi review output từ: **ua-leader**, **ua-paid-ads-specialist**, **ua-aso-specialist**.

---

Chạy checklist này TRƯỚC 5 Góc Phản Biện. Mỗi item check = 1 câu hỏi cụ thể. Nếu answer = "không" hoặc "không rõ" → flag.

## 1. Data Hygiene — "Data có đúng không?"

Nếu data sai, mọi kết luận đều vô nghĩa. Check TRƯỚC KHI đọc kết luận.

### 1.1 Platform Scope

| # | Check | Flag nếu |
|---|-------|----------|
| 1.1.1 | Output khai báo platform scope rõ ràng (iOS / Android / cả hai)? | Không khai báo hoặc mập mờ |
| 1.1.2 | Mọi data file dùng đúng platform suffix (`_iOS_` / `_Adr_`)? | Mix file iOS và Android |
| 1.1.3 | Có reference nào từ platform khác "lẫn" vào không? (VD: report iOS nhưng nhắc Play Store rating, Android organic) | Có cross-platform reference |
| 1.1.4 | Paid Ads data: channel nào thuộc platform nào? (ASA = iOS only, Google UAC = chủ yếu Android, FB/TikTok = cả hai) | Không phân biệt channel-platform |

**Lỗi thực tế (phiên 08/04/2026):** Report iOS nhưng reference Play Store rating Android (4.69★), Android organic giảm 58%, và kết luận dựa trên mixed data.

### 1.2 Data Sources — Internal vs External

| # | Check | Flag nếu |
|---|-------|----------|
| 1.2.1 | Mazii metrics (Install, Revenue, Users) lấy từ **Business Metrics** (internal, chính xác)? | Lấy từ Sensor Tower / Market Share files (ước lượng) |
| 1.2.2 | Competitor metrics lấy từ **Market Share / Sensor Tower** (nguồn duy nhất cho competitor)? | Claim dùng "internal data" cho competitor |
| 1.2.3 | Khi mix 2 nguồn (BusMetrics + Sensor Tower), có ghi rõ nguồn per metric không? | Gộp chung không phân biệt |
| 1.2.4 | Sensor Tower data ghi caveat "ước lượng ±20%" chưa? | Trình bày như số chính xác |

### 1.3 Revenue Components

| # | Check | Flag nếu |
|---|-------|----------|
| 1.3.1 | Revenue Mazii dùng để so sánh với competitor = **IAP + Purchase Mobile** (loại Admob, loại Web)? | Gộp Admob vào (ad revenue ≠ user-paid revenue) |
| 1.3.2 | Lý do loại từng component có ghi rõ không? | Loại bỏ component mà không giải thích |
| 1.3.3 | Competitor revenue từ Sensor Tower = chỉ IAP. Caveat "competitor có thể có kênh thanh toán ngoài store" ghi chưa? | Trình bày Mazii rev share như definitive |
| 1.3.4 | Revenue comparison ghi rõ "apple-to-apple" hay "apple-to-orange"? | So sánh không ghi caveat |

**Lỗi thực tế:** Revenue ban đầu gộp IAP + Admob + Mobile + Web ($358K JP) so với competitor IAP-only ($351K) → Mazii rev share 50.5% (inflate). Sau fix (IAP + Mobile only): 34.7%.

### 1.4 Time & Aggregation

| # | Check | Flag nếu |
|---|-------|----------|
| 1.4.1 | Period phân tích đủ dài cho kết luận? (Trend cần ≥3 months, seasonal cần ≥12 months, attribution cần ≥12 weeks) | Kết luận trend từ 1-2 data points |
| 1.4.2 | Aggregation level consistent? (daily→weekly→monthly không mix) | Mix granularity trong cùng bảng |
| 1.4.3 | So sánh MoM/YoY dùng cùng calendar period? (T3/2026 vs T3/2025, không vs T2/2026 rồi gọi YoY) | So sánh sai period type |
| 1.4.4 | Seasonal context được note khi so sánh? (JLPT cycle: đỉnh T4-6 + T9-11, đáy T1-2 + T7-8) | So sánh cross-seasonal period không note |

---

## 2. Comparison Rules — "So sánh có hợp lệ không?"

### 2.1 Cross-Market (NGHIÊM CẤM)

| # | Check | Flag nếu |
|---|-------|----------|
| 2.1.1 | Có so sánh CPI giữa markets không? ("CPI ID thấp nhất", "JP đắt nhất") | Có → CRITICAL. CPM, market size, user behavior khác nhau hoàn toàn |
| 2.1.2 | Có gọi market nào là "star" / "best" / "worst" dựa trên absolute metrics không? | Có → MAJOR. Mỗi market đánh giá theo target riêng |
| 2.1.3 | Có so sánh organic volume giữa markets không? ("VN organic nhiều nhất") | Có → MINOR nếu chỉ observation. MAJOR nếu dùng để rút kết luận ("VN organic mạnh hơn JP") |
| 2.1.4 | Budget allocation recommendation có dựa trên cross-market CPI comparison không? | Có → Flag. "Shift budget sang ID vì CPI thấp hơn" = sai logic. Shift dựa trên opportunity size, Market Position, growth potential |

**Cách đánh giá ĐÚNG per market:**
- CPI vs **target của market đó** (KPI file)
- CPI trend **MoM/YoY trong cùng market**
- Install vs **target của market đó**
- Market Position **tương đối với competitors TRONG CÙNG market**

**Khi nào ĐƯỢC đề cập cross-market:**
- Budget allocation (portfolio decision, dựa trên Market Position + growth potential, không dựa trên CPI comparison)
- Priority (dựa trên trend severity, không dựa trên absolute metrics)
- Pattern chung ("cả 4 markets CPI trend tăng YoY" = observation, không phải ranking)

**Lỗi thực tế:** Report gọi ID là "star market" vì CPI thấp nhất — nhưng CPI thấp do CPM thấp (market nhỏ), không phải campaign hiệu quả hơn.

### 2.2 Cross-Channel

| # | Check | Flag nếu |
|---|-------|----------|
| 2.2.1 | Có so sánh CPI Google vs CPI ASA vs CPI Meta để chọn "kênh tốt nhất"? | Có → MAJOR. Mỗi channel có benchmark riêng, audience riêng |
| 2.2.2 | Khi recommend shift budget giữa channels, lý do có dựa trên CPI comparison? | Có → cần context thêm: role trong ecosystem (awareness vs high-intent), marginal contribution |
| 2.2.3 | Channel evaluation dùng benchmark của chính channel đó? | Không → thiếu benchmark |

### 2.3 Revenue Comparison

| # | Check | Flag nếu |
|---|-------|----------|
| 2.3.1 | Mazii revenue (IAP + Mobile) so với competitor revenue (IAP only) có ghi caveat? | Không ghi → MAJOR. Competitor có thể có kênh ngoài store |
| 2.3.2 | Revenue share và download share được trình bày riêng? | Gộp chung không phân biệt |
| 2.3.3 | ARPU/ARPPU comparison: cùng thị trường, cùng platform, cùng time period? | Cross-market ARPPU comparison |

---

## 3. Must-Have Sections — "Output có đủ không?"

### 3.1 UA Leader Report (Mode 1) phải có:

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 3.1.1 | Platform scope declaration (iOS / Android / cả hai) | Không khai báo → CRITICAL |
| 3.1.2 | Market Position Assessment — **từ data** (BusMetrics + Sensor Tower), không ước lượng | Chỉ ước lượng hoặc "cần Sếp confirm" khi data đã có → MAJOR |
| 3.1.3 | Per-market evaluation **ĐỘC LẬP** (không aggregate, không cross-market comparison) | Aggregate cross-market → MAJOR |
| 3.1.4 | Organic funnel per traffic source (Impression → PPV → Install, tách Browse vs StoreSearch) | Chỉ aggregate organic, không tách source → MAJOR |
| 3.1.5 | Mode 3 attribution analysis (nếu data ≥12 tuần VÀ có cả paid + organic data) | Ghi "cần chạy Mode 3" khi data đã đủ → MAJOR |
| 3.1.6 | Competitor landscape (top 3-5 per market, DL rank, revenue rank) | Chỉ có Mazii metrics, không có competitor context → MAJOR |
| 3.1.7 | Keyword position summary (KW tracked, % at risk, branded KW status) | Thiếu khi có keyword data → MINOR |
| 3.1.8 | Caveat section cho MỌI statistical claim (correlation, attribution, trend) | Kết luận causal không ghi caveat → CRITICAL |
| 3.1.9 | Data gaps & limitations section | Thiếu → MINOR |

### 3.2 Paid Ads Report phải có:

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 3.2.1 | Funnel decomposition per channel (Impression → CTR → CR → Install) | Chỉ có CPI, thiếu funnel |
| 3.2.2 | Per-market breakdown (mỗi market đánh giá vs target riêng) | Cross-market ranking |
| 3.2.3 | Action plan: Kill / Scale / Test lists | Chỉ có phân tích, thiếu action |
| 3.2.4 | vs KPI Target comparison | Chỉ MoM, thiếu vs target |

### 3.3 ASO Report phải có:

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 3.3.1 | ASO Score (14 items, 3 tiers) | Thiếu scoring |
| 3.3.2 | Organic funnel per source (Browse PPV Rate, StoreSearch CR) | Chỉ aggregate |
| 3.3.3 | Competitor listing comparison | Chỉ Mazii |
| 3.3.4 | Keyword analysis (ranked, opportunity, threat) | Thiếu keyword |

---

## 4. Domain-Specific Fallacies — "Sai lầm phổ biến trong UA"

### 4.1 Attribution & Causation

| # | Fallacy | Mô tả | Check |
|---|---------|-------|-------|
| 4.1.1 | **Observation → Causation** | KB ghi observation (VD: "40% reach từ JP") → suy ra causal ("organic JP phụ thuộc VN social") | Mọi causal claim có verified bằng data không? Hay chỉ suy từ observation? |
| 4.1.2 | **Correlation = Halo/Cannibalization** | Paid và organic cùng tăng/giảm → kết luận paid drive organic | Đã check seasonal co-movement? Residual correlation? Confounders? |
| 4.1.3 | **Single-period attribution** | "T3 paid tăng → organic tăng → halo effect" từ 1 tháng data | Attribution cần ≥12 tuần data. 1 tháng = observation, không phải conclusion |

**Lỗi thực tế:** KB ghi "40% reach FB VN đến từ JP" → report suy ra "organic JP phụ thuộc VN social spillover". Đây là suy diễn nhân quả từ observation reach decomposition.

### 4.2 CPI & Efficiency

| # | Fallacy | Mô tả | Check |
|---|---------|-------|-------|
| 4.2.1 | **"CPI thấp = market tốt"** | CPI thấp có thể do CPM thấp (market nhỏ), user quality thấp (install nhưng không retain), hoặc audience rộng nhưng không targeted | CPI đánh giá kèm CR, retention, LTV? Hay chỉ CPI standalone? |
| 4.2.2 | **"CPI tăng = vấn đề"** | Ở Dominant market, CPI tăng là tất yếu (diminishing returns at TAM). Ở Challenger, CPI cao chấp nhận được nếu đang grow | CPI trend interpret theo Market Position? |
| 4.2.3 | **"Under-spend = vấn đề"** | Under-spend có thể là quyết định đúng (team tự điều chỉnh khi CPI sắp vượt target) | Under-spend context có được xét? |
| 4.2.4 | **"Over-spend nhưng CPI dưới target = OK"** | Over-spend ở market organic sụt = compensating organic loss bằng paid → không bền vững | Organic trend ở cùng market có được check? |

### 4.3 Market Position & Strategy

| # | Fallacy | Mô tả | Check |
|---|---------|-------|-------|
| 4.3.1 | **"Scale = tăng budget"** | Ở Dominant: scale = waste (TAM ceiling). Ở Challenger: scale = growth. Strategy hoàn toàn khác theo position | Recommendation phù hợp Market Position? |
| 4.3.2 | **"Mở thêm channel = diversification"** | Ở Dominant: mỗi channel mới chỉ re-distribute, không tạo incremental. Ở Challenger: mở channel có ý nghĩa | Channel recommendation check Market Position? |
| 4.3.3 | **"Organic share cao = tốt"** | Ở Dominant: organic share cao là ĐÚNG. Ở Challenger: organic share thấp là bình thường | Organic share interpret theo Position? |
| 4.3.4 | **Market share từ ước lượng thay vì data** | "Sếp nói ~25%" → dùng luôn mà không tính từ data có sẵn | Market Position tính từ raw data (BusMetrics + Market Share files)? |

### 4.4 ASO & Organic

| # | Fallacy | Mô tả | Check |
|---|---------|-------|-------|
| 4.4.1 | **"ASA CR > 100% = performance tốt"** | CR > 100% do attribution counting reinstalls, multi-device, family sharing | CR > 100% có ghi caveat? |
| 4.4.2 | **"Organic giảm = ASO problem"** | Organic có thể giảm do: paid halo effect mất (paid bị cắt), seasonal, competitor, algorithm change — không chỉ ASO | Root cause analysis xét nhiều yếu tố? |
| 4.4.3 | **Aggregate organic thay vì per-source** | Aggregate organic miss vấn đề cụ thể (VD: Browse ok nhưng AppReferrer sụt 70%) | Organic phân tích per traffic source? |
| 4.4.4 | **Browse impression lớn = cơ hội lớn** | Browse có impression lớn nhưng intent thấp nhất. Cải thiện Browse PPV Rate tốn effort nhưng ROI có thể thấp hơn cải thiện StoreSearch | Có prioritize StoreSearch trước Browse? |

### 4.5 Report Completeness

| # | Fallacy | Mô tả | Check |
|---|---------|-------|-------|
| 4.5.1 | **Placeholder thay vì analysis** | Ghi "[Cần chạy Mode 3]" hoặc "[PENDING]" khi data ĐÃ ĐỦ | Mọi placeholder: data có sẵn không? Nếu có → report chưa complete |
| 4.5.2 | **Thiếu data = skip** | Thiếu 1 data point → skip cả dimension thay vì ghi "scored with incomplete data, max X" | Dimension thiếu data có ghi max score cap? |
| 4.5.3 | **Score consistency** | Thiếu cùng loại data ở 2 markets nhưng 1 market chấm cao hơn | Cùng data gap → cùng score cap? |

---

## Cách dùng checklist này

1. **Trước khi đọc kết luận:** Chạy Section 1 (Data Hygiene) + Section 2 (Comparison Rules)
2. **Sau khi đọc kết luận:** Chạy Section 3 (Must-Have) + Section 4 (Fallacies)
3. **Flag items:** Ghi vào phản biện với severity (CRITICAL / MAJOR / MINOR)
4. **Sau đó:** Chạy 2-3 Góc Phản Biện thường (Logic & Data, Blind Spots, Pre-mortem) cho phần KHÔNG cover bởi checklist

Checklist catch lỗi **domain-specific**. 5 Góc catch lỗi **logic chung**. Cả 2 cần chạy.
