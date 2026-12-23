# Phân Tích CSAT Q1 2026 — Migii JLPT (So Sánh Với FY 2025)

> **Ngày phân tích:** 2026-04-13
> **Nguồn dữ liệu 2026:** 11,714 CSAT entries, Q1/2026 (T1–T3/2026)
> **Nguồn dữ liệu 2025:** 62,438 entries, T4–T12/2025 (từ [[2025-FY-jlpt-csat-analysis]])
> **File gốc 2026:** `data/operational/product/feedback/2026-jlpt-csat-feedback-converted.md`

---

## 1. Executive Summary — So Sánh Tổng Thể

| Chỉ số | FY 2025 (T4–T12) | Q1 2026 (T1–T3) | Δ | Đánh giá |
|--------|-----------------|-----------------|---|----------|
| **Tổng entries** | 62,438 | 11,714 | — | — |
| **CSAT trung bình** | 4.21 | **4.21** | = 0.00 | 🟡 Không đổi |
| **% hài lòng (4-5 sao)** | 88.0% | **87.9%** | −0.1% | 🟡 Giữ nguyên |
| **% không hài lòng (1-2 sao)** | 5.6% | **5.8%** | +0.2% | 🟡 Tăng nhẹ |
| **Median** | 4.0 | 4.0 | = | — |

**Nhận định tổng quan:** CSAT Q1 2026 **không thay đổi so với cả năm 2025** (4.21 = 4.21). Sau 9 tháng dữ liệu 2025, product chưa có cải thiện rõ ràng về trải nghiệm tổng thể. Điểm tích cực: không có sụt giảm. Điểm đáng lo: các pain point đã xác định từ 2025 vẫn còn hiện diện trong feedback Q1 2026.

> **Lưu ý về sample size:** Q1 2026 có 11,714 entries (~19% so với FY 2025). Các feature có volume nhỏ (document, pdf) cần thận trọng khi so sánh.

---

## 2. Phân Bố Rating — So Sánh

| Rating | FY 2025 | % | Q1 2026 | % | Δ % |
|--------|---------|---|---------|---|-----|
| ⭐ 1 sao | 2,488 | 4.0% | 468 | 4.0% | = |
| ⭐ 2 sao | 1,030 | 1.6% | 217 | 1.9% | +0.2% |
| ⭐ 3 sao | 3,986 | 6.4% | 734 | 6.3% | −0.1% |
| ⭐ 4 sao | 28,294 | 45.3% | 5,242 | 44.8% | −0.5% |
| ⭐ 5 sao | 26,640 | 42.7% | 5,053 | 43.1% | +0.4% |

**Nhận xét:** Phân bố cực kỳ ổn định. Không có shift đáng kể ở bất kỳ rating nào. 2-sao tăng nhẹ (+0.2%) — cần theo dõi.

---

## 3. Phân Tích Theo Feature — So Sánh

| Feature | CSAT 2025 | CSAT Q1 2026 | Δ | % Total 2025 | % Total 2026 | Trend |
|---------|-----------|-------------|---|-------------|-------------|-------|
| **practice_word_grammar_read** | 4.26 | 4.23 | −0.03 | 58.9% | 65.5% | 🟡 Giảm nhẹ, share tăng |
| **exam** | 4.11 | 4.18 | **+0.07** | 26.6% | 19.2% | 🟢 Cải thiện |
| **theory** | 4.32 | 4.26 | −0.06 | 5.0% | 3.6% | 🟡 Giảm nhẹ |
| **roadmap** | 4.16 | **4.23** | **+0.07** | 4.1% | 4.8% | 🟢 Cải thiện rõ |
| **listen_practice** | 4.02 | 4.08 | **+0.06** | 3.1% | 3.8% | 🟢 Cải thiện |
| **takenote** | 3.97 | **4.01** | **+0.04** | 1.4% | 2.2% | 🟢 Hồi phục nhẹ |
| **pdf** | 4.42 | 4.44 | +0.02 | 0.7% | 0.8% | 🟢 Ổn định tốt |
| **document** | 3.92 | 4.00 | +0.08 | 0.3% | 0.1% | ⚠️ Volume quá nhỏ |

### Key Insights — Feature:

**Tín hiệu tích cực:**
1. **exam** (+0.07): Feature quan trọng thứ 2 (26.6% responses 2025) cải thiện rõ trong Q1 2026. Nhưng dissatisfied vẫn cao nhất trong các feature lớn (8.7% vs 7.9% năm 2025 — xấu hơn!). Nghịch lý: mean score tăng nhưng % dissatisfied cũng tăng → có thể do phân cực: user hài lòng hơn ở nhóm 5 sao, nhưng nhóm 1 sao vẫn còn (user mới confused).
2. **roadmap** (+0.07): Cải thiện liên tục từ Q3/2025 (4.32 tháng 9/2025 → 4.23 trung bình Q1/2026). Qualitative feedback 2026 cho thấy ít complaint về bugs hơn, roadmap feature đang hoạt động tốt hơn.
3. **listen_practice** (+0.06): Dấu hiệu audio quality đang được cải thiện — nhưng vẫn còn complaint về âm thanh trong Q1/2026 ("tôi muốn giọng nói trong audio chuẩn như jlpt", "Bài tự thu âm nên không rõ").
4. **takenote** (+0.04, hồi phục): Sau trend giảm 4.12→3.80 trong 2025, Q1/2026 hồi phục lên 4.01. Tuy nhiên dissatisfied tăng từ 10.8% → 9.0% (tốt hơn).

**Điểm cần chú ý:**
5. **practice_word_grammar_read** (−0.03): Core feature chiếm 65.5% Q1/2026 (tăng từ 58.9%) nhưng score giảm nhẹ. Volume share tăng mạnh — cần monitor xem có phải user đang converge vào feature này nhiều hơn không.

---

## 4. Trend Theo Tháng — Chuỗi Thời Gian Đầy Đủ

| Tháng | Volume | CSAT TB |
|-------|--------|---------|
| T4/2025 | 4,476 | 4.29 |
| T5/2025 | 8,716 | 4.22 |
| T6/2025 | 13,394 | 4.19 ← Mùa thi, volume peak |
| T7/2025 | 7,290 | 4.23 |
| T8/2025 | 3,844 | 4.23 |
| T9/2025 | 6,497 | 4.19 |
| T10/2025 | 5,843 | 4.17 ← Thấp nhất |
| T11/2025 | 7,283 | 4.21 |
| T12/2025 | 5,095 | 4.20 |
| **T1/2026** | **3,284** | **4.20** |
| **T2/2026** | **3,824** | **4.21** |
| **T3/2026** | **4,606** | **4.22** |

**Nhận xét xu hướng 12 tháng:**
- CSAT dao động trong biên độ hẹp **4.17–4.29** — cực kỳ ổn định.
- **Không có recovery hay deterioration rõ ràng** sau khi qua T10/2025 (điểm thấp).
- T3/2026 (4.22) tốt hơn T12/2025 (4.20) — tín hiệu nhỏ nhưng hướng đúng.
- Volume Q1/2026 thấp hơn nhiều so với mùa thi 2025 (T6: 13,394) — bình thường vì Q1 là off-peak trước mùa thi T7/2026.

---

## 5. Feature × Month — Trend Chi Tiết

### exam
| Tháng | Count | CSAT |
|-------|-------|------|
| T6/2025 (đáy) | 3,491 | 4.10 |
| T9/2025 (đáy 2) | 2,583 | 4.01 |
| T12/2025 | 1,074 | 4.20 |
| T1/2026 | 626 | 4.12 |
| T2/2026 | 726 | 4.22 |
| T3/2026 | 897 | 4.20 |

→ Exam phục hồi sau đáy T9/2025. Q1/2026 ổn định hơn 2025. **Tuy nhiên dissatisfied Q1/2026 (8.7%) vẫn cao hơn cả năm 2025 (7.9%)** — exam vẫn là feature có nhiều user không hài lòng nhất.

### roadmap
| Tháng | CSAT | Trend |
|-------|------|-------|
| T4/2025 | 4.04 | Điểm khởi đầu |
| T9/2025 | 4.32 | Cải thiện mạnh |
| T12/2025 | 4.21 | Ổn định |
| T1/2026 | 4.28 | Ổn định cao |
| T2/2026 | 4.20 | — |
| T3/2026 | 4.22 | — |

→ Roadmap improvement từ T4→T9/2025 rõ ràng, giữ mức 4.2+ trong Q1/2026. **Trend tích cực nhất trong tất cả features.**

### takenote
| Tháng | CSAT | Trend |
|-------|------|-------|
| T4/2025 | 4.12 | Bắt đầu cao |
| T10/2025 | 3.80 | Đáy |
| T12/2025 | 3.80 | Vẫn thấp |
| T1/2026 | 4.00 | Hồi phục |
| T2/2026 | 3.96 | Dao động |
| T3/2026 | 4.08 | Tăng nhẹ |

→ **Takenote hồi phục từ đáy 3.80 lên ~4.01 trung bình Q1/2026**. Đây là tín hiệu tích cực nhưng chưa trở về baseline 4.12 của đầu 2025.

### listen_practice
| Tháng | CSAT |
|-------|------|
| TB 2025 | 4.02 |
| T1/2026 | 4.06 |
| T2/2026 | 4.08 |
| T3/2026 | 4.09 |

→ **Cải thiện liên tục qua 3 tháng Q1/2026.** Audio quality đang được cải thiện dần dần.

---

## 6. Thị Trường — So Sánh

| Country | CSAT 2025 | CSAT Q1 2026 | Δ | Đánh giá |
|---------|-----------|-------------|---|----------|
| 🇻🇳 vn | 4.42 | 4.37 | −0.05 | 🟡 Giảm nhẹ |
| 🇨🇳 cn | 4.38 | — | — | ⚠️ Không có data Q1 |
| 🇵🇭 ph | 4.37 | 4.28 | −0.09 | 🟡 Giảm |
| 🇹🇭 th | 4.34 | 4.40 | **+0.06** | 🟢 Cải thiện |
| 🇹🇼 tw | 4.33 | 4.36 | +0.03 | 🟢 Ổn định tốt |
| 🇯🇵 jp | 4.24 | 4.24 | = 0 | 🟡 Không đổi |
| 🇸🇬 sg | — | 4.39 | — | 🟢 Xuất hiện mới |
| 🇰🇷 kr | 4.23 | 4.25 | +0.02 | 🟢 Ổn định |
| 🇮🇩 id | 4.16 | 4.16 | = 0 | 🟡 Không đổi |
| 🇺🇸 us | 4.12 | 4.03 | −0.09 | 🔴 Giảm |
| 🇧🇩 bd | 3.99 | 4.02 | +0.03 | 🟢 Cải thiện nhẹ |
| 🇳🇵 np | 3.96 | 3.99 | +0.03 | 🟢 Cải thiện nhẹ |
| 🇲🇲 mm | 3.90 | 3.87 | −0.03 | 🔴 Tiếp tục thấp |

**Key market insights:**
- **JP (28% entries)**: ổn định 4.24, không đổi — thị trường lõi vững.
- **TW**: cải thiện nhẹ, consistent tốt.
- **VN** giảm nhẹ (4.42→4.37) nhưng vẫn top 2 hài lòng nhất.
- **MM** tiếp tục thấp nhất (3.87) và còn giảm — cần localization attention.
- **US** giảm đáng kể (4.12→4.03) — volume nhỏ nhưng đáng chú ý.

---

## 7. Ngôn Ngữ — So Sánh

| Language | CSAT 2025 | CSAT Q1 2026 | Δ |
|----------|-----------|-------------|---|
| vi | 4.41 | 4.37 | −0.04 |
| th | 4.40 | **4.47** | **+0.07** |
| ru | 4.33 | — | — |
| zh-tw | 4.33 | 4.33 | = |
| id | 4.31 | 4.28 | −0.03 |
| zh-cn | 4.28 | 4.33 | +0.05 |
| ko | 4.21 | 4.24 | +0.03 |
| in | 4.11 | 4.08 | −0.03 |
| en | 4.09 | 4.11 | +0.02 |
| my | 3.85 | **3.75** | **−0.10** |
| ne (Nepali) | — | 3.92 | — |

**Highlights:** Thai (th) cải thiện mạnh (+0.07). Myanmar (my) tiếp tục giảm (3.85→3.75) — báo động đỏ về localization. Nepali xuất hiện lần đầu với 202 entries (3.92).

---

## 8. Premium vs Free — So Sánh

| Segment | 2025 Count | 2025 CSAT | Q1 2026 Count | Q1 2026 CSAT | Δ |
|---------|-----------|-----------|-------------|-------------|---|
| **Premium** | 10,764 | 4.24 | 1,817 | **4.27** | **+0.03** |
| **Free** | 51,674 | 4.20 | 9,897 | 4.20 | = 0 |
| **Gap** | — | 0.04 | — | **0.07** | Tăng |

**Nhận xét:** Premium-Free gap tăng từ 0.04 → 0.07. Premium user ngày càng hài lòng hơn free user. Đây là tín hiệu tốt cho retention premium — nhưng cũng là dấu hiệu free experience chưa cải thiện.

---

## 9. Phản Hồi Định Tính — Tín Hiệu Mới Từ Q1/2026

### Vấn đề mới xuất hiện (không có trong 2025):

**1. Quảng cáo quá nhiều** (xuất hiện nhiều lần trong Q1/2026, gần như không có trong 2025):
- "nhiều quảng cáo" (practice, 1 sao)
- "terlalu banyak iklan" (practice, 1 sao)
- "廣告要跳到google play才能關掉" (practice, 1 sao — quảng cáo redirect sang Play Store)
- "Âpp quảng cáo quá nhiều" (exam, 3 sao)
- "Quá lắm quảng cáo" (theory, 4 sao)

→ **Đây là pain point MỚI** chưa xuất hiện đáng kể trong FY 2025. Có thể do ad density tăng từ cuối 2025/đầu 2026. Cần check ad frequency setting.

**2. Không xem được kết quả/câu sai sau exam:**
- "Không được xem lại câu hỏi nên không biết mình sai như thế nào" (exam)
- "cannot access the sample test if not subscribed to premium" (exam)
- "Không thể xem lại câu hỏi..." — xuất hiện cả 2025 nhưng tăng frequency trong 2026

**3. Localization gaps tiếng Hàn:**
- "정답 설명이 한글로 엉망입니다. 무슨 말인지 알수가 없다" (roadmap — "explanation Korean rất lộn xộn")
- "한글 해석이 엉망입니다." (theory — "bản dịch Hàn rất lộn xộn")

### Vấn đề cũ vẫn tồn tại (persistence từ 2025):
- **Audio quality** listen_practice: "Bài tự thu âm nên không rõ và không giống đi thi", "tôi muốn giọng nói trong audio chuẩn như jlpt" — cải thiện chậm
- **Takenote UX**: "ko dùng được bút cảm ứng để ghi chú nhanh hơn" — vẫn còn UX gap
- **Grammar explanation** không đủ chi tiết: tồn tại ở cả 2025 và 2026

---

## 10. Scorecard So Sánh Tổng Hợp

| Dimension | 2025 | Q1 2026 | Trend | Priority |
|-----------|------|---------|-------|----------|
| CSAT Overall | 4.21 | 4.21 | → | Monitor |
| Core feature (practice) | 4.26 | 4.23 | 📉 | Watch |
| Exam experience | 4.11 | 4.18 | 📈 | Good |
| Roadmap | 4.16 | 4.23 | 📈📈 | Good |
| Listen audio quality | 4.02 | 4.08 | 📈 | Continue |
| Takenote UX | 3.97 | 4.01 | 📈 | Continue |
| JP market | 4.24 | 4.24 | → | Stable |
| MM market | 3.90 | 3.87 | 📉 | Action needed |
| Premium satisfaction | 4.24 | 4.27 | 📈 | Good |
| **Ad experience** | N/A | ⚠️ | 🆕 New issue | **P1 Action** |
| Korean localization | OK | 📉 Poor | 🆕 Worsening | Action |

---

## 11. Khuyến Nghị Hành Động (Q2 2026)

### P0 — Mới phát hiện từ Q1/2026:
1. **Audit ad frequency** — Kiểm tra xem ad density tăng từ bao giờ, có correlation với CSAT drop ở free segment không. Nếu có → giảm ad frequency hoặc improve ad experience (no-redirect, closeable).

### P1 — Kế thừa từ 2025, chưa giải quyết:
2. **Korean localization audit** — grammar/vocabulary explanation tiếng Hàn bị lỗi nhiều. Review và fix Q2/2026.
3. **Myanmar localization** — CSAT 3.87, giảm liên tục. Cần action cụ thể: thêm translation, review content.
4. **Exam: kết quả sau bài thi** — User vẫn không xem được câu sai. Feature đang behind paywall gây frustration cho free user.

### P2 — Tiếp tục cải thiện:
5. **Audio quality** — Tiếp tục, đang có progress (+0.06). Target: đạt 4.15 trong Q2/2026.
6. **Takenote UX** — Hồi phục về 4.01, target 4.12 (baseline 2025). Thêm stylus support.

---

## Appendix: Methodology

- **Script phân tích:** `workspace/analyze_csat_2026.py`
- **Schema 2026 vs 2025:** 2026 có thêm `country_device`, `premium_created_at` — không ảnh hưởng phân tích core
- **2025 baseline:** Từ `workspace/analyze_csat_2025.py` (62,438 valid entries)
- **Các con số 2025 trong report này** lấy từ [[2025-FY-jlpt-csat-analysis]] — không tính lại

---

## Related Documents
- [[2025-FY-jlpt-csat-analysis]] — Phân tích CSAT FY 2025 đầy đủ (62,438 entries)
- [[2025-product-health-user-insights]] — Product health tổng hợp
- [[strategy/STRATEGY_4M_2026-2028]] — Strategy alignment

---

*Script phân tích: `workspace/analyze_csat_2026.py`. File gốc giữ nguyên tại `data/operational/product/feedback/2026-jlpt-csat-feedback-converted.md`. Số liệu không làm tròn ngoài 2 chữ số thập phân.*
