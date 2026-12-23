# Domain Checklist — Data Visualization & Documentation

> Reference cho The Evil khi review output từ: **visualizer**, **em-thu-ky**.

---

## 1. Data Hygiene — "Data có đúng không?"

| # | Check | Flag nếu |
|---|-------|----------|
| 1.1 | Chart data matches source report? (Số trong chart = số trong bảng phân tích gốc) | Discrepancy giữa chart và source |
| 1.2 | Axes labels đúng unit? (VND vs USD, % vs absolute, daily vs monthly) | Axis mập mờ hoặc sai unit |
| 1.3 | Time axis consistent? (Tất cả charts cùng period, cùng granularity) | Mix monthly vs weekly trong cùng dashboard |
| 1.4 | KB entry có source + date? (Mỗi entry ghi "Nguồn: X, Ngày: Y") | KB entry không ghi nguồn |
| 1.5 | KB entry là observation hay conclusion? (Thư ký ghi facts, không interpret) | KB entry chứa causal claims |

## 2. Comparison Rules — "So sánh có hợp lệ không?"

| # | Check | Flag nếu |
|---|-------|----------|
| 2.1 | Y-axis bắt đầu từ 0? (Non-zero baseline exaggerate trends) | Y-axis truncated không note |
| 2.2 | Dual axis charts: 2 scales có mislead comparison không? | Dual axis tạo false correlation visual |
| 2.3 | Color coding consistent? (Xanh = tốt, đỏ = xấu throughout) | Color meaning thay đổi giữa charts |
| 2.4 | Comparison period fair? (So sánh T12 vs T6 khi T12 có seasonal effect) | Unfair comparison period |

## 3. Must-Have Sections — "Output có đủ không?"

### Visualizer Dashboard:

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 3.1 | Executive summary text (chart không tự nói, cần narrative) | Chart-only, thiếu text interpretation |
| 3.2 | Annotations cho anomalies/events (spike → "do campaign X", dip → "do seasonal") | Unexplained anomalies trong chart |
| 3.3 | Filter/drill-down cho per-market (nếu multi-market) | Aggregate only, không per-market |
| 3.4 | Data source attribution ("Nguồn: BusMetrics iOS 2025") | Chart không ghi source |

### Em Thư Ký KB Entry:

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 3.5 | Source + date per entry | Entry không ghi nguồn |
| 3.6 | Status ghi rõ: confirmed vs hypothesis vs observation | Trộn facts với opinions |
| 3.7 | Cross-reference related entries | Isolated entries không link nhau |

## 4. Domain-Specific Fallacies

| # | Fallacy | Check |
|---|---------|-------|
| 4.1 | **"Chart speaks for itself"** — Chart KHÔNG tự nói. Cùng chart, 2 người rút 2 kết luận khác nhau. Cần narrative + annotation | Chart có narrative text đi kèm? |
| 4.2 | **"More charts = better report"** — Cognitive overload. 6-8 charts cho overview đã đủ. Deep dive mới cần nhiều hơn | Số lượng charts phù hợp audience (executive vs analyst)? |
| 4.3 | **"Average tells the story"** — Average có thể hide bimodal distribution, outliers, segment differences | Average-only hay có distribution/breakdown? |
| 4.4 | **"Correlation line = causation"** — Trend line trên scatter plot không chứng minh causation | Trend line có caveat? |
| 4.5 | **"KB = source of truth"** — KB entries có thể outdated. Cần date + review cycle | KB entries có "last verified" date? |
| 4.6 | **"Observation → conclusion trong KB"** — Thư ký ghi "Reach giảm 20% → content kém" — đây là conclusion, không phải observation. KB nên ghi "Reach giảm 20% (T3 vs T2)" — facts only, conclusion để cho analyst | KB entries phân biệt rõ fact vs inference? |
