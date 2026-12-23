# Phân Tích CSAT FY 2025 — Migii JLPT

> **Ngày phân tích:** 2026-04-12
> **Nguồn dữ liệu:** 62,438 CSAT entries từ survey in-app, FY 2025 (Tháng 4 → Tháng 12/2025)
> **File gốc:** `data/raw/feedback_analysis/Migii JLPT - Phản hồi người dùng CSAT - 2025 - Data.csv`
> **Sample 500 rows:** `data/converted/feedback-csat-2025.md`

---

## 1. Executive Summary

| Chỉ số | Giá trị | Đánh giá |
|--------|---------|----------|
| **Tổng entries** | 62,438 | — |
| **CSAT trung bình** | **4.21 / 5.00** | 🟢 Tốt |
| **% hài lòng (4-5 sao)** | **88.0%** | 🟢 Trên benchmark ngành 75-85% |
| **% không hài lòng (1-2 sao)** | **5.6%** | 🟢 Thấp |
| **Median** | 4.0 | — |

**Tóm tắt:** CSAT tổng thể của Migii JLPT ở mức tốt (4.21/5). Tuy nhiên, một số feature cụ thể cần cải thiện: **takenote** (3.97), **document** (3.92), và **listen_practice** (4.02) có score thấp nhất. Feature chiếm tỷ trọng lớn nhất — **practice_word_grammar_read** (58.9% responses) — đạt 4.26, cho thấy core learning experience khá vững.

---

## 2. Phân Bố Rating Tổng Thể

| Rating | Số lượng | % |
|--------|----------|---|
| ⭐ 1 sao | 2,488 | 4.0% |
| ⭐ 2 sao | 1,030 | 1.6% |
| ⭐ 3 sao | 3,986 | 6.4% |
| ⭐ 4 sao | 28,294 | 45.3% |
| ⭐ 5 sao | 26,640 | 42.7% |

**Nhận xét:** Phân bố lệch mạnh về phía positive (88% cho 4-5 sao). Rating 1 sao (4.0%) chủ yếu đến từ user mới chưa hiểu app hoặc gặp lỗi kỹ thuật (xem phần Qualitative).

---

## 3. Phân Tích Theo Feature

| Feature | Entries | % tổng | CSAT TB | % hài lòng | % không hài lòng | Đánh giá |
|---------|---------|--------|---------|------------|------------------|----------|
| **practice_word_grammar_read** | 36,776 | 58.9% | 4.26 | 89.4% | 4.6% | 🟢 Core feature, vững |
| **exam** | 16,592 | 26.6% | 4.11 | 87.7% | 7.9% | 🟡 Tốt nhưng % dissatisfied cao nhất |
| **theory** | 3,110 | 5.0% | 4.32 | 82.9% | 5.3% | 🟢 Score cao nhất nhóm lớn |
| **roadmap** | 2,543 | 4.1% | 4.16 | 85.7% | 2.9% | 🟡 Rating trung bình, feedback qualitative tiêu cực đáng chú ý |
| **listen_practice** | 1,960 | 3.1% | 4.02 | 79.6% | 7.4% | 🟡 Score thấp, audio quality là vấn đề |
| **takenote** | 848 | 1.4% | 3.97 | 77.4% | 10.8% | 🔴 Score thấp nhất, dissatisfied 10.8% |
| **pdf** | 412 | 0.7% | 4.42 | 91.7% | 3.2% | 🟢 Nhỏ nhưng rất hài lòng |
| **document** | 197 | 0.3% | 3.92 | 75.1% | 19.3% | 🔴 Dissatisfied cao nhất (19.3%) |

### Key Insights — Feature:
1. **practice_word_grammar_read** chiếm gần 59% toàn bộ feedback — đây là feature user dùng nhiều nhất và cũng được đánh giá tốt (4.26). Core value proposition vững.
2. **exam** có % dissatisfied 7.9% — cao nhất trong các feature lớn. Feedback chỉ ra: user mới không hiểu flow, listening audio quality kém, đề khó hơn mong đợi.
3. **takenote** và **document** là 2 feature cần ưu tiên cải thiện: UX "not user friendly", bàn phím không ẩn được, khó navigate.
4. **listen_practice** bị ảnh hưởng bởi audio quality: tạp âm, âm lượng không đều, tốc độ nhanh — consistent với pain point #4 trong [[2025-product-health-user-insights]].

---

## 4. Trend Theo Tháng

| Tháng | Entries | CSAT TB |
|-------|---------|---------|
| T4 | 4,476 | 4.29 |
| T5 | 8,716 | 4.22 |
| T6 | 13,394 | 4.19 |
| T7 | 7,290 | 4.23 |
| T8 | 3,844 | 4.23 |
| T9 | 6,497 | 4.19 |
| T10 | 5,843 | 4.17 |
| T11 | 7,283 | 4.21 |
| T12 | 5,095 | 4.20 |

**Nhận xét:**
- **Không có data T1–T3** (survey bắt đầu từ T4/2025).
- CSAT **ổn định quanh 4.17–4.29**, không có sụt giảm nghiêm trọng.
- **T6 có volume cao nhất** (13,394 entries) — mùa thi JLPT, CSAT hơi thấp (4.19) do áp lực user tăng.
- **T4 cao nhất** (4.29) — ít user hơn nhưng chất lượng trải nghiệm tốt (early adopters).
- **T10 thấp nhất** (4.17) — post-exam season, user có thể thất vọng với kết quả.

### Feature × Month Trend (đáng chú ý):

| Feature | T4 | T6 | T9 | T12 | Xu hướng |
|---------|-----|-----|-----|------|---------|
| exam | 4.24 | 4.10 | 4.01 | 4.20 | 📉 Giảm giữa năm, hồi phục cuối năm |
| practice | 4.33 | 4.24 | 4.33 | 4.22 | → Ổn định |
| roadmap | 4.04 | 4.15 | 4.32 | 4.21 | 📈 Cải thiện rõ từ T4→T9 |
| takenote | 4.12 | 4.20 | 3.89 | 3.80 | 📉 Giảm dần — cần hành động |
| listen | 3.99 | 4.01 | 4.05 | 4.01 | → Ổn định ở mức thấp |
| theory | 4.40 | 4.25 | 4.34 | 4.23 | → Ổn định tốt |

**Tín hiệu quan trọng:** **takenote** đang giảm dần (4.12 → 3.80) — nếu không cải thiện sẽ tiếp tục xấu đi trong 2026.

---

## 5. Phân Tích Theo Thị Trường (Top 15 Country)

| Country | Entries | CSAT TB | Đánh giá |
|---------|---------|---------|----------|
| 🇻🇳 vn | 4,599 | **4.42** | 🟢 Hài lòng nhất |
| 🇨🇳 cn | 417 | **4.38** | 🟢 |
| 🇵🇭 ph | 909 | **4.37** | 🟢 |
| 🇹🇭 th | 1,036 | **4.34** | 🟢 |
| 🇹🇼 tw | 4,172 | **4.33** | 🟢 |
| 🇭🇰 hk | 983 | **4.25** | 🟢 |
| 🇯🇵 jp | 17,705 | **4.24** | 🟢 Top volume |
| 🇰🇷 kr | 1,501 | **4.23** | 🟢 |
| 🇮🇩 id | 9,097 | **4.16** | 🟡 Volume lớn, score trung bình |
| 🇮🇳 in | 728 | **4.15** | 🟡 |
| 🇺🇸 us | 981 | **4.12** | 🟡 |
| 🇧🇩 bd | 1,239 | **3.99** | 🟡 Dưới trung bình |
| 🇳🇵 np | 1,125 | **3.96** | 🟡 |
| 🇬🇧 en | 560 | **3.92** | 🟡 |
| 🇲🇲 mm | 2,555 | **3.90** | 🟡 Volume đáng kể, score thấp nhất |

### Key Insights — Market:
1. **Nhật Bản (jp)** chiếm 28% responses — CSAT 4.24, vững. Đây là thị trường lõi.
2. **Việt Nam (vn)** hài lòng nhất (4.42) — user hiểu app tốt nhất, có explanation tiếng Việt.
3. **Indonesia (id)** volume lớn thứ 2 (9,097) nhưng CSAT chỉ 4.16 — gap giữa volume và satisfaction.
4. **Myanmar (mm)** có 2,555 entries nhưng score thấp nhất (3.90) — có thể do thiếu localization hoặc nội dung chưa phù hợp.
5. **Bangladesh (bd), Nepal (np)** cũng score thấp — thị trường South Asia cần attention nếu muốn grow.

---

## 6. Phân Tích Theo Ngôn Ngữ

| Ngôn ngữ | Entries | CSAT TB |
|----------|---------|---------|
| vi (Việt) | 11,889 | **4.41** |
| th (Thái) | 1,045 | **4.40** |
| ru (Nga) | 502 | **4.33** |
| zh-tw (Trung phồn) | 6,443 | **4.33** |
| id (Indo) | 7,168 | **4.31** |
| zh-cn (Trung giản) | 1,680 | **4.28** |
| ko (Hàn) | 2,066 | **4.21** |
| in (Hindi/India) | 6,966 | **4.11** |
| en (Anh) | 19,317 | **4.09** |
| my (Myanmar) | 3,323 | **3.85** |

**Nhận xét:** User dùng tiếng Việt hài lòng nhất (4.41) — explanation/translation tiếng Việt đầy đủ hơn. User dùng English (4.09) và Myanmar (3.85) thấp nhất — có thể do thiếu localization sâu.

---

## 7. Premium vs Free

| Segment | Entries | CSAT TB |
|---------|---------|---------|
| **Premium** | 10,764 | **4.24** |
| **Free** | 51,674 | **4.20** |

**Nhận xét:** Chênh lệch nhỏ (0.04). Premium user hài lòng hơn một chút — hợp lý vì được unlock đầy đủ features. Tuy nhiên gap không đáng kể — cho thấy free experience cũng tốt (tốt cho acquisition, nhưng cũng có nghĩa premium chưa tạo được WOW factor rõ ràng).

---

## 8. Phản Hồi Định Tính — Top Themes

> Tổng entries có comment text (≥3 ký tự): khoảng 7,000+ entries.
> Phân loại: Negative (1-2 sao) | Neutral (3 sao) | Positive (4-5 sao)

### 8.1 listen_practice — Vấn đề #1: Audio Quality (68 negative)
- "Audio người đọc thì tạp âm quá nhiều, có vẻ là người Việt Nam đọc nên phát âm không tròn"
- "Some recordings are very unclear and some are way too fast for N5"
- "有些講得很小聲模糊不清楚"
- "The sound quality is inconsistent with sometimes little to no break between the intro and the dialogue"
- "Half of the recordings are indiscernible"

**→ Action:** Audit toàn bộ audio files, ưu tiên re-record N5 content. Normalize volume levels.

### 8.2 exam — Vấn đề #2: Confused New Users (292 negative)
- "There were no explanations for the tasks and also no explanation how to proceed to the next stage"
- "Exam was not up to JLPT Standards"
- "Saya masih pemula tolong jangan kasih yang susah"
- "I can't find listening test"
- "Terlalu banyak kanji sedangkan N5 kanjinya sedikit"

**→ Action:** Onboarding flow cho mock test — hướng dẫn user chọn đúng level, giải thích flow trước khi bắt đầu.

### 8.3 takenote — Vấn đề #3: UX Kém (18 negative, trend giảm)
- "Not user friendly"
- "Giao diện không thân thiện, sau khi gõ thì không ẩn bàn phím đi được"
- "Too many things to key in before I can confirm the note"
- "我有用打字，但不讓我保存"
- "筆記不是很好使用"

**→ Action:** Redesign takenote UX — simplify flow, auto-hide keyboard, quick-save.

### 8.4 roadmap — Vấn đề #4: Content Mismatch & Bugs (28 negative)
- "I can't finish 1 day of kanji reading in weeks. The sheer amount is outright discouraging"
- "Vào phát bắt làm luyện tập luôn trong khi còn chưa biết mẹ gì"
- "Selected N2 gets N1 kanji and vocab"
- "Quá nhiều lỗi, cả giao diện và nội dung"
- "Lộ trình nên chia đều các kĩ năng, kanji, từ vựng, ngữ pháp, đọc nghe"

**→ Action:** Fix level mismatch (N2 user nhận N1 content). Cân bằng daily workload giữa các skill categories.

### 8.5 practice_word_grammar_read — Positive nhưng có gaps (207 negative)
- "UI is a little annoying to navigate: showing explanation, seeing vocabularies"
- "Giải thích hơi dài dòng khó nhớ"
- "文法解釋不是太全面"
- "Phần đọc hiểu có giao diện khó đọc"
- "免费的只有几个 其他都要付费 而且还不便宜" (Ít content free)

**→ Action:** Cải thiện reading UI cho bài dài. Review grammar explanation quality.

### 8.6 Top Positive Themes (across features)
- **Tiện lợi để ôn thi cấp tốc** — "rất thích hợp với những người không có thời gian học"
- **Đề thi phong phú** — "sangat membantu saat ujian JLPT nanti"
- **Giải thích chi tiết** — "Đề hay và giải thích rất chi tiết dễ hiểu"
- **Đa ngôn ngữ** — user từ 15+ quốc gia đánh giá cao

---

## 9. Pain Points Tổng Hợp — Xếp Hạng Theo Impact

| # | Pain Point | CSAT Impact | Volume | Liên kết |
|---|-----------|-------------|--------|----------|
| 1 | **Audio quality không đều** (listen_practice) | −0.19 vs TB | 1,960 entries | [[2025-product-health-user-insights]] Pain #4 |
| 2 | **Takenote UX kém** — trend giảm 4.12→3.80 | −0.24 vs TB | 848 entries | [[2025-product-health-user-insights]] Pain #9 |
| 3 | **Exam: user mới confused** — thiếu onboarding | −0.10 vs TB | 16,592 entries | Volume cao, ảnh hưởng D1 retention |
| 4 | **Document feature** — dissatisfied 19.3% | −0.29 vs TB | 197 entries | Volume nhỏ nhưng severity cao |
| 5 | **Roadmap: level mismatch + workload** | −0.05 vs TB | 2,543 entries | [[2025-product-health-user-insights]] Pain #3 |
| 6 | **Localization gaps** — mm/bd/np score thấp | −0.25 vs TB | 4,919 entries | Growth market concern |

---

## 10. Khuyến Nghị Hành Động

### Quick Wins (Effort thấp, Impact rõ)
1. **Normalize audio levels** cho listen_practice — đã xác định rõ vấn đề từ feedback
2. **Add onboarding overlay** cho mock exam — giải thích flow + cách chọn level
3. **Fix N2/N1 content mismatch** trong roadmap

### Strategic Actions (Effort trung bình-cao)
4. **Redesign takenote UX** — feature đang deteriorate, cần intervention trước khi 2026 CSAT drop thêm
5. **Improve localization** cho Myanmar, Bangladesh, Nepal — dịch explanation, thêm native language support
6. **Review & enhance grammar explanations** cho practice_word_grammar_read — user muốn chi tiết hơn nhưng ngắn gọn hơn

---

## Appendix A: Methodology

- **Data source:** In-app CSAT survey, triggered sau khi user hoàn thành activity
- **Period:** Tháng 4/2025 — Tháng 12/2025 (không có data T1-T3)
- **Fields:** email, country, feature, rating (1-5), language, content, created_at, is_premium, product_id, purchase_created_at, Month, Language
- **Parsing:** Python script (`workspace/analyze_csat_2025.py`) parse markdown table từ file converted
- **Rows parsed:** 62,438 (valid ratings) từ 62,892 total rows (454 rows bị skip do thiếu rating)
- **PII:** Email addresses KHÔNG được include trong report — chỉ aggregate statistics

## Appendix B: So Sánh Với Benchmark

| Metric | Migii JLPT | EdTech Benchmark | Đánh giá |
|--------|-----------|------------------|----------|
| CSAT overall | 4.21 | 3.8-4.2 | 🟢 Trên/ngang |
| % satisfied (4-5) | 88.0% | 75-85% | 🟢 Trên |
| % dissatisfied (1-2) | 5.6% | 8-15% | 🟢 Tốt |

> **Lưu ý:** Benchmark EdTech là ước tính từ industry reports (Duolingo, Babbel, abceed). Không phải so sánh 1:1 vì survey methodology khác nhau.

---

## Related Documents
- [[2025-product-health-user-insights]] — Product health report tổng hợp (sử dụng CSAT data này)
- [[strategy/STRATEGY_4M_2026-2028]] — Strategy alignment
- [[data/converted/feedback-csat-2025]] — Sample 500 rows raw data (reference)

---

*Report được generate từ 62,438 CSAT entries FY 2025. Script phân tích: `workspace/analyze_csat_2025.py`. Tất cả số liệu giữ nguyên từ nguồn gốc, không làm tròn ngoài 2 chữ số thập phân.*
