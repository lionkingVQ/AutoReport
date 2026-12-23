# Mazii In-App Community — Phân tích chủ đề & Tone of Voice

| Field | Value |
|-------|-------|
| **Report Date** | 22/04/2026 |
| **Period** | 01/2025 – 04/2026 (16 tháng) |
| **So sánh với** | Không có (first-time analysis, chưa có baseline lịch sử) |
| **Nguồn dữ liệu** | `Raw Data/post_from_2025(in).csv` — export từ DB Community In-App (221.753 dòng raw, 25.085 posts sau parse) |
| **Phân tích bởi** | Researcher (em-thu-ky assisted) |
| **Yêu cầu bởi** | Leader MKT - LuongTD |
| **Type** | Observation (data-driven) + Hypothesis (strategic implication) |
| **Confidence** | Likely — classifier overlap, mojibake recovery ~85% |

---

## Executive Summary

- **Community In-App KHÔNG phải learning hub** — đây là **"Facebook group người Việt đang sống/làm việc tại Nhật"**. Code-switching Nhật-Việt tự nhiên (seishain, haken, tenshoku, nenkin, zairyuu), địa danh nội địa Nhật, dòng tâm sự "bao giờ về Việt Nam" đều xác nhận chân dung này.
- **Top chủ đề**: Công việc/tenshoku (~30%), Hỏi đáp thủ tục sinh hoạt (~20%), Tâm sự/cô đơn (~15%), Về VN/Tết (~10%), Kết bạn (~8%). **Học tiếng Nhật chỉ xếp thứ 9 (~5%)**.
- **Tone chủ đạo**: thân mật, tự trào, spoken-written, dùng `:v` `=))` thay emoji Unicode, xưng "em/mình/các bác/ae", hỏi-xin-giúp dominant (~93% posts có `?`), negative sentiment phổ biến (~59%) nhưng framing hài hước không drama.
- **Strategic gap**: Mazii chưa own các chủ đề visa/tenshoku/gửi tiền/bảo hiểm — đây là pain point hàng ngày của cohort đã định cư, là lever retention/brand equity chưa khai thác.
- **Sản phẩm:** Mazii (MA)

---

## 1. Data & Methodology

### 1.1. Data Gap
- File source bị **mojibake**: ký tự 2-byte UTF-8 (à/á/ê/ô/ó/è/é/ì/ò/ù/ý + dấu mũ) bị thay bằng `?�`. Ký tự 3-byte (đ/ă/ư/ế/ờ/ệ/ể/ỉ/ứ/ừ/...) vẫn nguyên vẹn → đủ để đọc hiểu ngữ cảnh, không đủ cho semantic embedding/LLM training.
- 165.701/221.753 dòng raw là Excel-padding (trailing `;`) hoặc continuation của post chứa newline trong HTML content → skip được, không mất data.
- Recovery ~85% ý nghĩa. Pipeline: strip `;`+outer-quotes → CSV parse → ftfy.fix_text → strip HTML → normalize whitespace.

### 1.2. Classifier Methodology
- Rule-based keyword matching (12 topic buckets + 9 tone markers).
- Ưu tiên keywords chứa ký tự survive-mojibake (đ/ă/ư/ế/ờ) để tránh false negative.
- **Limitation**: posts match nhiều topic cùng lúc (overlap). Con số % chỉ directional (±5-10%), không phải mutually exclusive.
- Không dùng LLM classifier vì chi phí thời gian cho 25k posts (có thể scale sau nếu cần chính xác).

---

## 2. Chân dung người dùng — Việt Kiều Nhật, không phải learner

Bằng chứng định tính từ sample reading (~50 posts):

| Dấu hiệu | Ví dụ từ data |
|----------|---------------|
| **Code-switching Nhật-Việt không giải thích** | *"đi họp anzentaikai đấy"*, *"延期 :( em đang rơi vào tình trạng có visa rồi nhưng vẫn bị 延期"*, *"Nenshuu 550-900M/năm"*, *"Seishain ở Tokyo"* |
| **Địa danh nội địa Nhật** | Tokyo, Osaka, Saitama, Aichi, Kansai, Narita, Hokuriku, Kanto, Nagoya |
| **Dòng suy nghĩ "về VN/ở lại Nhật"** | *"2025 rồi, ace định bao giờ tạm biệt hẳn Nhật Bản, bản thân mình cảm thấy về càng muộn càng khó bắt nhịp"* |
| **Câu hỏi thủ tục life-in-Japan** | Visa thăm thân cho bố mẹ, gửi hàng về VN uy tín, bãi gửi xe sân bay Narita, thay phanh xe, mua iPhone ở Nhật |
| **Event theo lịch Nhật** | Peak 04/2025 (1.256 posts — tháng hoa anh đào/golden week prep), dip 08/2025 (obon) |

**Hệ quả:** Community In-App là **retention hub cho cohort đã pass JLPT hoặc đã định cư**, không phải acquisition funnel cho learner mới. Học tiếng Nhật không còn là pain point hàng ngày của họ — life-in-Japan mới là.

---

## 3. Topic Distribution

| # | Chủ đề | % ước lượng | Đặc trưng content |
|---|--------|-------------|-------------------|
| 1 | **Công việc / Tenshoku / Đi làm ở Nhật** | ~30% | OT, nghỉ việc, phỏng vấn, haken vs seishain, nenshuu, chuyển việc; xen job board posts (tuyển dụng copy-paste) |
| 2 | **Hỏi đáp thủ tục sinh hoạt** | ~20% | Visa (thăm thân, gia hạn, COE, 延期), my number, nenkin, bảo hiểm y tế, mua đồ ở Nhật, gửi hàng về VN |
| 3 | **Tâm sự / Cô đơn / Tình cảm** | ~15% | Độc thân xa nhà, crush, chia tay, xin tên con, *"thanh niên 7 năm chưa có tình yêu"* |
| 4 | **Về VN / Tết / Gia đình** | ~10% | Nghỉ phép về nước, đón bố mẹ sang Nhật, nhớ nhà, bánh chưng chiên ở Nhật |
| 5 | **Giao lưu / Kết bạn / Nhóm theo vùng** | ~8% | Tìm bạn chơi chung (Kansai lái xe, onsen), lập nhóm Line theo khu vực |
| 6 | **Tài chính / Gửi tiền / "Làm giàu"** | ~7% | Tỷ giá, chuyển tiền, vé số takarakuji, pachinko, crypto, *"ước mộng làm giàu chưa thành công"* |
| 7 | **App Mazii / Góp ý / Admin** | ~7% | Yêu cầu "nút chặn admin/user", báo bug, xin feature, BXH (leaderboard gamification) |
| 8 | **Sức khoẻ / Bệnh / Bảo hiểm y tế** | ~5% | Khám bệnh VN vs Nhật, thuốc, mang thai/sinh con, thủ tục hoken |
| 9 | **Học tiếng Nhật / JLPT** | ~5% | Chia bill Duolingo, mẹo học, hiếm câu hỏi ngữ pháp cụ thể |
| 10 | **Du học / Trường / Học tập** | ~4% | Senmon, daigaku, senpai/kouhai, học phí |
| 11 | **Lifestyle / Du lịch / Anime** | ~3% | Hoa anh đào, onsen, matsuri, Kyoto, USJ |
| 12 | **Spam / Noise / Post rất ngắn** | ~7% | Title-only, chửi thề random, job post copy-paste, ký tự rác |

### 3.1. Temporal Distribution

```
2025-01: 1147  ######################
2025-02:  967  ###################
2025-03: 1063  #####################
2025-04: 1256  #########################  ← peak (golden week / hoa anh đào)
2025-05: 1061  #####################
2025-06: 1118  ######################
2025-07: 1095  #####################
2025-08:  850  #################          ← trough (obon)
2025-09: 1020  ####################
2025-10: 1075  #####################
2025-11:  950  ###################
2025-12:  939  ##################
2026-01:  904  ##################
2026-02:  786  ###############           ← suy giảm YoY so 2025-02 (-19%)
2026-03:  947  ##################        ← suy giảm YoY so 2025-03 (-11%)
2026-04:  439  ########                  ← partial month (data cutoff 22/04)
```

**Observation**: tổng posting 2026 Q1 = 2.637 vs 2025 Q1 = 3.177 → **-17% YoY**. Hypothesis: (a) cohort mature → engagement decay tự nhiên, hoặc (b) competitor stole share (Threads, Facebook group người Việt ở Nhật). Cần verify với retention/DAU data.

---

## 4. Tone of Voice — Dimensions & Evidence

### 4.1. Tổng quan tone markers (% posts chứa ít nhất 1 match)

| Tone dimension | % posts | Ý nghĩa |
|----------------|---------|---------|
| Câu hỏi / xin giúp | 93.9% | Community là hỏi đáp, không phải broadcast |
| Xưng hô thân mật (mn/ae/các bác/anh chị em) | 87.8% | Không formal, giống group chat bạn bè |
| Xưng ngôi 1 non (em/mình/t/tui) | 66.0% | Tự hạ mình, khiêm tốn |
| Tiêu cực / than phiền | 59.1% | Negative-leaning nhưng không drama |
| Cảm thán / kéo dài chữ (aaa, quáaa) | 14.0% | Mức độ trung bình |
| **Emoji text (`:v` `=))` `T_T`)** | **10.3%** | **Dominant over emoji Unicode** |
| Khen / tích cực | 7.2% | Hiếm, thường sáo |
| Slang Gen-Z (khum, hong, heng) | 3.2% | Nhẹ — audience mixed-age |
| Emoji Unicode (😂🥹❤) | 0.1% | **Gần như vắng mặt** |

### 4.2. 8 đặc điểm tone nổi bật

| # | Đặc điểm | Ví dụ |
|---|----------|-------|
| 1 | **Xưng hô gia đình** — "em/mình" cho bản thân, "các bác/anh chị cô bác/ae/mn" cho audience | *"Các bác cho em hỏi"*, *"anh chị em đi làm lại chưa"*, *"cho mình xin review với hi"* |
| 2 | **Spoken-written register** — viết như đang nói, chấm phẩy lơi lỏng | *"ờm, gọi là lưu lại vết tích thanh niên đi làm xuyên tết thôi ớ mờ"* |
| 3 | **Text emoji wins over Unicode** — `:v` `:vvv` `=))` `:))` `T_T` `hic` dày đặc; emoji Unicode chỉ 0.1% | *"buồn ngủ :v"*, *"OT khai xuân có ai ở lại cống hiến ko nhỉ :))"* |
| 4 | **Tự trào / self-deprecating humor** — than mệt/cô đơn/nghèo/thất tình theo cách hài hước | *"dẫu biết ko có ai đi làm để cmt cả, nhưng thanh niên vẫn tự kỷ đăng bài"*, *"ước mộng làm giàu vẫn chưa thành công =)))"* |
| 5 | **Code-switching Nhật-Việt** — chèn tiếng Nhật tự nhiên, không dịch | *"đi họp anzentaikai đấy"*, *"延期 :("*, *"Nenshuu 550-900M/năm"* |
| 6 | **Slang Gen-Z nhẹ** — "khum / hong / heng / nhaaa / iu / vãi / vl" | *"Miuki dau roi"*, nicknames *"Mazoo"*, *"seko"* |
| 7 | **Hỏi-xin-giúp dominant** — 93.9% posts có `?` hoặc cụm hỏi | *"Cho e hỏi để xin visa..."*, *"Xin hỏi nơi gửi hàng uy tín ở Osaka"* |
| 8 | **Negative sentiment phổ biến nhưng framing hài hước** | *"Run quá. Nay tính nộp đơn xin nghỉ việc mà thấy áp lực quá"* (không bi kịch, pha hài) |

### 4.3. Content length

| Metric | Value |
|--------|-------|
| Median | 75 ký tự |
| P75 | 161 ký tự |
| P95 | 444 ký tự |
| Title-only | 0.1% |

**Posts rất ngắn (1-3 câu)**. Không long-form storytelling, không essay. Giống tweet/status hơn blog.

---

## 5. Strategic Implications (Hypothesis)

> **Confidence**: ⚠️ Assumption — chưa verify với user survey/retention data. Dùng làm hypothesis để test, không phải quyết định.

### 5.1. Community ≠ Learning Hub
**Reframe positioning**: Nếu đang marketing Community là "nơi học tiếng Nhật cùng nhau", thực tế user dùng nó như **group người Việt ở Nhật**. Hai lựa chọn:
- **Option A**: Acknowledge reality, reframe marketing message theo đúng use case ("cộng đồng người Việt tại Nhật"), trade-off = mất đi positioning education.
- **Option B**: Tune content/feature để đẩy học tập lên (ví dụ: weekly JLPT challenge threads, gamify), trade-off = đi ngược user behavior hiện tại.

Recommend validate với: survey 200 active posters về motivation dùng Community.

### 5.2. Tone Guideline cho Copywriter/Brand
Khi Mazii post content trong Community (hoặc noti/email target cohort này), nên match peer voice:
- Xưng "mình / em" (không "Mazii" ở ngôi 3)
- Emoji text `:v` `=))` chứ không emoji Unicode
- Code-switch Nhật nhẹ (kaisha, baito, nenkin, tenshoku) — signal "app hiểu người Việt ở Nhật"
- **Tránh**: tone trịnh trọng, brand-official, long-form, khen sáo ("tuyệt vời", "đỉnh cao")

### 5.3. Content Gap — Cơ hội own các topic Mazii chưa khai thác
Top hỏi đáp = visa / tenshoku / gửi tiền / bảo hiểm — Mazii chưa own. Nếu build Help Center / series guide cho các topic này, có thể:
- Drive engagement (user sẽ search các guide này)
- Brand equity: "app không chỉ học tiếng Nhật, còn hiểu cuộc sống người Việt ở Nhật"
- Potential partnership revenue (chuyển tiền, bảo hiểm, visa services)

### 5.4. Moderation Pain Point
User chủ động yêu cầu "**nút chặn admin**" — signal admin moderation hiện tại có conflict với user. Cần check: admin role đang làm gì gây friction? Ban user quá tay? Xoá post không giải thích?

### 5.5. YoY Engagement Decay
2026 Q1 posting -17% vs 2025 Q1. Cần cross-check với:
- DAU Community feature trend (từ BM)
- Active poster count (unique user_id posting/month)
- Thread reply count (không có trong data hiện tại — cần export thêm)

Nếu engagement thực sự decay → là leading indicator cho retention risk cohort mature.

---

## 6. Caveats & Next Steps

### Caveats
1. **Mojibake recovery ~85%** — mất thông tin ở 2-byte Vietnamese chars. Đủ cho topic/tone, không đủ cho semantic embedding.
2. **Classifier overlap** — con số % directional, không mutually exclusive. Đừng quote chính xác.
3. **Không có reply/comment data** — chỉ có posts. Không đo được thread engagement hay toxic ratio.
4. **Không có user_id dimension analysis** — chưa biết power users (top 1% post > 50 bài) có profile khác casual users không.

### Next Steps (nếu cần đào sâu)
1. **Xin export DB sạch UTF-8** + comments/replies → unlock semantic analysis chính xác
2. **LLM classifier trên 500 posts ground truth** → scale lên 25k với confidence ±2-3%
3. **Power user segmentation** — group by user_id, phân tích top 100 posters
4. **Cross với BM retention/DAU data** — verify YoY decay hypothesis
5. **Survey 200 active posters** — verify use case "group người Việt ở Nhật" vs "học tiếng Nhật"

---

## Files liên quan

| File | Mô tả |
|------|-------|
| [scripts/archive/misc/parse_community_posts.py](../../scripts/archive/misc/parse_community_posts.py) | Parser + mojibake recovery (ftfy) |
| [scripts/archive/reddit-voice/analyze_community_posts.py](../../scripts/archive/reddit-voice/analyze_community_posts.py) | Topic classifier + tone marker scanner |
| [Raw Data/_filtered/community_posts_2025_clean.csv](../../Raw%20Data/_filtered/community_posts_2025_clean.csv) | 25.085 posts cleaned (gitignored) |
| [Raw Data/post_from_2025(in).csv](../../Raw%20Data/post_from_2025%28in%29.csv) | Source (mojibake, 221k raw lines) |
