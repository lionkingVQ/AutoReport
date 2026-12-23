# Domain Checklist — Social Media

> Reference cho The Evil khi review output từ: **social-media-specialist**, **social-media-auditer**, **social-media-leader**.

---

## 1. Data Hygiene — "Data có đúng không?"

| # | Check | Flag nếu |
|---|-------|----------|
| 1.1 | Platform đúng? (FB data không mix IG, TikTok data riêng) | Mix data cross-platform trong cùng bảng |
| 1.2 | Period export đủ dài? (Trend cần ≥3 tháng, seasonal cần ≥6 tháng) | Kết luận trend từ 1-2 tháng |
| 1.3 | Audit CSV đủ bài? (≥30 bài cho phân tích Pillar/Topic, ≥50 cho pattern) | Kết luận "angle này hiệu quả" từ <10 bài |
| 1.4 | Pillar/Topic/Angle classification đã verified? (Đặc biệt platform visual — IG/TikTok caption-only không đủ) | Classification chưa qua visual check cho visual platforms |
| 1.5 | Metrics đúng platform? (Views là metric TikTok/IG Reels, không phải FB. Reach là FB, không phải TikTok) | Metric không match platform |
| 1.6 | Dữ liệu có missing values >10%? (Caption trống, metrics = 0 bất thường) | Missing values không được note |

## 2. Comparison Rules — "So sánh có hợp lệ không?"

| # | Check | Flag nếu |
|---|-------|----------|
| 2.1 | So sánh ER giữa các Pillar: base reach khác nhau? (Pillar reach cao → ER tự nhiên thấp hơn do denominator lớn) | So ER không normalize cho reach level |
| 2.2 | So sánh MoM: có event bất thường trong 1 tháng? (Viral post, holiday, campaign) | So MoM mà 1 tháng có outlier event không note |
| 2.3 | So sánh cross-market social performance: audience size khác nhau | "IG EN reach thấp hơn FB VN" = vô nghĩa |
| 2.4 | So sánh format (carousel vs video vs image): organic reach allocation khác nhau per format per platform | So reach/ER cross-format không note platform bias |
| 2.5 | Absolute vs percentage: "tăng 100% ER" từ 0.5% lên 1% (base thấp) vs từ 5% lên 10% (base cao) | % change không kèm base absolute |
| 2.6 | Content volume effect: Pillar A có 5 bài vs Pillar B có 50 bài → ER Pillar A không statistically significant | Kết luận từ sample size nhỏ không ghi caveat |

## 3. Must-Have Sections — "Output có đủ không?"

### Social Media Specialist Report:

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 3.1 | Pareto analysis (top 20% content = bao nhiêu % reach/engagement) | Chỉ list top posts, không Pareto |
| 3.2 | Volume Effect vs Rate Effect decomposition | Chỉ nhìn ER (rate), thiếu xét content volume thay đổi |
| 3.3 | Fail analysis — content thất bại cùng loại với content thành công | Chỉ phân tích winners, bỏ qua losers |
| 3.4 | Platform algorithm context (Facebook reach allocation thay đổi? IG algorithm update?) | Kết luận "content kém" mà không xét platform changes |
| 3.5 | Competitor benchmarking (nếu có data) | Chỉ nhìn Mazii, không so competitor |
| 3.6 | Audience overlap / spillover note (VN page reach đến JP ~40%) | Không note cross-market audience |

### Social Media Auditer Output:

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 3.7 | Data quality report (missing captions %, outlier flags) | Trả CSV mà không note quality |
| 3.8 | Classification confidence (bài nào uncertain, cần verify) | Classify 100% confident khi có visual-only platforms |
| 3.9 | Anomaly flags (reach = 0, ER > 50%, duplicate posts) | Không flag anomalies |

## 4. Domain-Specific Fallacies

| # | Fallacy | Check |
|---|---------|-------|
| 4.1 | **"Viral post = repeatable strategy"** — 1 bài viral không chứng minh angle hoạt động. Cần ≥3 bài cùng angle có performance trên median | Recommendation dựa trên 1-2 viral posts? |
| 4.2 | **"ER cao = content tốt"** — ER cao có thể do reach thấp (denominator nhỏ), controversy, hoặc platform đẩy niche content | ER cao có được qualify bằng absolute reach/engagement? |
| 4.3 | **"Reach giảm = content kém"** — Reach giảm có thể do: platform algorithm, budget cut (paid social), posting frequency giảm, competitor activity, seasonal | Root cause xét nhiều yếu tố ngoài content quality? |
| 4.4 | **"Tăng % Pillar X = tăng overall performance"** — Mix effect: thay đổi content mix có thể tăng 1 metric nhưng giảm metric khác (tăng Engage → ER tăng nhưng reach giảm) | Recommendation thay đổi mix có xét trade-off? |
| 4.5 | **"Follower tăng = thành công"** — Follower mà không engage = vanity metric. Follower fake/ghost cũng count | Follower growth đánh giá kèm engagement per follower? |
| 4.6 | **Platform algorithm confusion** — Attribute performance thay đổi cho content thay đổi, trong khi platform algorithm mới triển khai | Đã check platform updates trong cùng period? |
| 4.7 | **Survivorship bias trong audit** — Chỉ export bài có metrics > 0 hoặc bài đã published (bỏ qua bài bị xóa, bài pending) | Dataset có ghi "excluded posts" count? |
| 4.8 | **Social spillover ≠ dependency** — "40% reach từ JP" là reach decomposition, KHÔNG có nghĩa page VN "drive" organic JP hoặc organic JP "phụ thuộc" VN social | Spillover data dùng đúng (observation) hay sai (causal claim)? |
