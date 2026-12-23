# JLPT: Mapping JTBD x Thời điểm & Cơ hội bán gói

**Ngày phân tích**: 09/09/2026
**Nguồn dữ liệu**: Learning Cycle Analysis v2, JTBD Analysis, Proto-Personas KR/TW/JP, User Interviews, Pain Points Research, Funnel Data, Growth Strategies Research
**Mục đích**: Mapping job-to-be-done theo thời điểm trong hành trình luyện thi JLPT → đề xuất cơ hội bán gói giải quyết đúng job

---

## 1. Khung phân tích: 7 giai đoạn x 8 functional jobs

### 1.1 Bảy giai đoạn trong hành trình luyện thi JLPT

JLPT tổ chức 2 lần/năm (tháng 7 và tháng 12). Hành trình người học chia thành 7 giai đoạn rõ rệt:

| # | Giai đoạn | Thời điểm | Mô tả |
|---|-----------|-----------|-------|
| 1 | **Khám phá** | 12-6 tháng trước thi | Trigger: anime, career, visa, du học. User bắt đầu tìm hiểu |
| 2 | **Mục tiêu & Đánh giá** | 6-4 tháng trước thi | Set target level, diagnostic test, hiểu gap |
| 3 | **Xây nền tảng** | 4-3 tháng trước thi | Systematic learning: vocab, kanji, grammar |
| 4 | **Luyện tập chuyên sâu** | 3-1 tháng trước thi | Targeted practice, mock tests, error review |
| 5 | **Nước rút** | 1 tháng - 1 tuần trước thi | Full mock, readiness check, anxiety management |
| 6 | **Ngày thi** | D-day | Exam strategies, confidence anchoring |
| 7 | **Sau thi** | Post-exam | Result reflection, next goal, cross-sell |

### 1.2 Tám functional jobs (từ [[learning-cycle-analysis-v2-converted]])

| # | Job | Câu hỏi then chốt |
|---|-----|-------------------|
| 1 | **Set Goal & Timeline** | "Tôi cần đạt bao nhiêu điểm, trước khi nào?" |
| 2 | **Assess Baseline** | "Tôi đang ở đâu so với mục tiêu?" |
| 3 | **Diagnose Weakness** | "Tôi yếu cụ thể ở đâu?" |
| 4 | **Prioritize ROI Learning** | "Học gì ROI cao nhất lúc này?" |
| 5 | **Practice & Drill** | "Bài tập có phù hợp trình độ và format đề?" |
| 6 | **Review & Reinforce** | "Lỗi sai có được ôn lại đúng cách?" |
| 7 | **Track Progress** | "Tôi đang tiến bộ hay đứng yên?" |
| 8 | **Build Confidence** | "Tôi đã sẵn sàng thi chưa?" |

---

## 2. Ma trận JTBD x Thời điểm (cường độ job theo giai đoạn)

Thang đo: 0 = không áp dụng, 1 = thấp, 2 = trung bình, 3 = cao, 4 = peak

| Job ↓ \ Giai đoạn → | Khám phá | Mục tiêu | Nền tảng | Luyện sâu | Nước rút | Ngày thi | Sau thi |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Set Goal & Timeline | **4 Peak** | 3 | 1 | 0 | 0 | 0 | **3** |
| Assess Baseline | 1 | **4 Peak** | 1 | 2 | 3 | 0 | 2 |
| Diagnose Weakness | 0 | 3 | 3 | **4 Peak** | 2 | 0 | 1 |
| Prioritize ROI | 0 | 2 | 3 | **4 Peak** | 3 | 0 | 0 |
| Practice & Drill | 1 | 1 | 3 | **4 Peak** | 3 | 0 | 1 |
| Review & Reinforce | 0 | 0 | 2 | **4 Peak** | 3 | 0 | 1 |
| Track Progress | 0 | 2 | 2 | 3 | **4 Peak** | 0 | 2 |
| Build Confidence | 0 | 1 | 1 | 2 | **4 Peak** | **4 Peak** | 1 |
| **Drop-off risk** | TB | **Cao** | **Cao** | **Rất cao** | TB | Thấp | **Cao** |
| **Cảm xúc chủ đạo** | Phấn khích | Sợ hãi + bất an | Kiểm soát + hoài nghi | Thỏa mãn / chán nản | Lo lắng → tự tin | Căng thẳng | Hy vọng / thất vọng |

### 2.1 Insight chính từ ma trận

**Cụm Peak 1 — "Luyện sâu" (3-1 tháng trước thi)**: 5/8 jobs đạt peak cùng lúc → đây là giai đoạn **giá trị cao nhất** cho user và cũng **rủi ro churn cao nhất**. Nếu app không deliver được ở giai đoạn này, user sẽ quay lại sách + hagwon.

**Cụm Peak 2 — "Nước rút + Ngày thi"**: Build Confidence đạt peak → đây là **white space lớn nhất của toàn ngành** (không app nào đạt "Mạnh" ở Confidence Layer — kể cả abceed, Santa, Duolingo). Willingness-to-pay cao nhất vì stakes cao (phí thi $50-100, thời gian 3-6 tháng, cơ hội visa/career).

**Giai đoạn "Sau thi"**: Set Goal quay lại mức Cao → đây là **cross-sell moment** quan trọng nhất nhưng bị hầu hết app bỏ qua (Post-Exam Loop là "retention lever bị bỏ quên").

---

## 3. Emotional jobs theo giai đoạn (bổ sung từ JTBD Analysis)

| Giai đoạn | Cảm xúc tích cực cần tạo | Cảm xúc tiêu cực cần tránh |
|-----------|--------------------------|----------------------------|
| Khám phá | Motivation, possibility | Overwhelm bởi lượng kiến thức |
| Mục tiêu | Kiểm soát lộ trình | "Gap quá lớn, tôi không thể" |
| Nền tảng | Tiến bộ rõ mỗi phiên | "Học mãi không nhớ" — Kanji overload |
| Luyện sâu | Hiệu quả mỗi phút bỏ ra | Chán nản khi sai mãi; cô đơn tự học |
| Nước rút | "Tôi đã sẵn sàng" | Panic khi score drop bất ngờ |
| Ngày thi | Tự tin, bình tĩnh | Quên kiến thức, lúng túng logistics |
| Sau thi | Hoàn thành xứng đáng | "App dự đoán sai" → mất trust |

---

## 4. Mapping theo Persona x Giai đoạn (từ proto-personas)

### 4.1 Persona: Student Soyeon (KR, tự học, anime-fan)

| Giai đoạn đặc trưng | Hành vi | Job ưu tiên |
|---------------------|---------|-------------|
| Khám phá → Nền tảng | 30-60 phút/ngày trên tàu điện | Kanji SRS, vocab micro-bursts |
| Nền tảng → Luyện sâu | Kết hợp sách + app | Grammar pattern, mock test format |
| **Pain đặc biệt** | Kanji cliff tại N3-N2 (KR đã bỏ Hanja) | Anti-plateau engine |

### 4.2 Persona: Cruncher Jiwon (KR, deadline-driven)

| Giai đoạn đặc trưng | Hành vi | Job ưu tiên |
|---------------------|---------|-------------|
| Mục tiêu → Luyện sâu | 2-4 giờ/ngày, 5-6 tháng | Diagnosis TRƯỚC, learn SAU ("현위치 파악") |
| Nước rút | Cường độ tối đa | Full mock + readiness score |
| **Pain đặc biệt** | Deadline cứng (visa/scholarship) — fail = mất cơ hội | Pass Guarantee model |

### 4.3 Persona: Hải (Worker tại Nhật, visa pressure)

| Giai đoạn đặc trưng | Hành vi | Job ưu tiên |
|---------------------|---------|-------------|
| Toàn hành trình | 10-20 phút/lần, xen kẽ ca làm | Micro-learning + JLPT x Work context |
| Nước rút | Áp lực visa — stakes rất cao | Readiness + exam strategy |
| **Pain đặc biệt** | "Thi được mà không dùng được ở công ty" | JLPT + Work Japanese track |

### 4.4 Persona: TW Learner (Đài Loan, Kanji-native)

| Giai đoạn đặc trưng | Hành vi | Job ưu tiên |
|---------------------|---------|-------------|
| Khám phá → Nền tảng | Tiến nhanh nhờ Kanji → ảo giác "dễ" | Engine tối ưu cho Kanji-native |
| Nền tảng → Luyện sâu | Vấp ngữ pháp SOV, nhiều cách đọc | Anti-plateau N3-N2 |
| **Pain đặc biệt** | "Đọc được nhưng không dùng được" — plateau 42% >1 năm | Dashboard plateau tracking |

---

## 5. Đề xuất 6 gói bán theo thời điểm

### Gói 1: Starter Kit (Giai đoạn 1-2: Khám phá → Mục tiêu)

**Job giải quyết**: Set Goal, Assess Baseline
**Trigger mua**: User vừa quyết định thi JLPT, cần biết "mình đang ở đâu"
**Nội dung gói**:
- Adaptive diagnostic test 20 phút (không phải 60-90 phút — giảm abandon)
- Sample roadmap cá nhân theo profile
- Goal wizard (chứng chỉ, ngày thi, mức cam kết)
- Success stories từ user cùng profile và gap tương tự
- Motivational reframe khi gap lớn: "Người như bạn đã đỗ trong X tháng"

**Pricing**: Free tier → $5-10/tháng (freemium gate sau diagnostic)
**Persona target**: Soyeon (khám phá), Arigato (cần lộ trình nhanh)
**KPI**: Diagnostic completion rate, Goal set rate, D7 retention

**Cơ sở dữ liệu**: Onboarding completion 94.4% tại KR (Q1 2026), nhưng roadmap retention collapse -45.9%. Nghĩa là user đến nhưng không được giữ lại → cần value ngay sau onboarding.

---

### Gói 2: Anti-Plateau N3→N2 (Giai đoạn 3-4: Nền tảng → Luyện sâu) ⭐ BIGGEST GAP

**Job giải quyết**: Diagnose Weakness, Prioritize ROI, Practice, Review & Reinforce
**Trigger mua**: User đã có nền tảng N5-N4 nhưng bắt đầu "mắc kẹt" — điểm không tăng, Kanji overload
**Nội dung gói**:
- **Diagnostic tự động** từ kết quả mock test + log làm bài: loại câu sai, Kanji fail, thời gian từng câu
- **Smart Gap Dashboard**: top 3-5 kỹ năng yếu + giải thích "Tại sao học cái này trước — đây sẽ tăng 8 điểm nhanh nhất"
- **Error Notebook + SRS**: lưu lỗi sai tự động, ôn lại 1→3→7→14 ngày
- **Micro-mission hàng ngày**: chia nhỏ thành nhiệm vụ (luyện 1 pattern, 1 nhóm Kanji) với feedback rõ
- **Visual progress**: giảm % lỗi từng chủ đề thay vì chỉ tổng điểm

**Variant theo L1**:
- KR learner: Focus Kanji breakdown (radical, nhiều cách đọc) — bù cho việc KR đã bỏ Hanja
- TW learner: Focus false friends, collocation khác tiếng Trung, ngữ pháp SOV

**Pricing**: $10-15/tháng hoặc $50-70/6 tháng
**Persona target**: TW learner (plateau), KR learner (Kanji cliff), Minh Anh (VN, N3→N2)
**KPI**: D30 retention (target ≥ 2.5%), score improvement velocity, Error mastery rate

**Cơ sở chiến lược**: Đây chính là "Trục 0 — Retention Infrastructure" trong [[STRATEGY_4M_2026-2028]]. D30 1.6% → 4% = mọi bet hiệu quả hơn 2.5x. Error Notebook + SRS là "quick win lớn nhất" (impact rất cao, effort trung bình).

---

### Gói 3: Final Sprint (Giai đoạn 5-6: Nước rút → Ngày thi) ⭐ HIGHEST WTP

**Job giải quyết**: Build Confidence, Track Progress, Assess (final)
**Trigger mua**: 1 tháng trước thi — user đã invest hàng tháng, stakes cao nhất, WTP cao nhất
**Nội dung gói**:
- **Virtual Exam Mode**: thi thử giống phòng thi thực (timing chính xác, không pause, không hint, full-length)
- **Readiness Score**: "87% sẵn sàng cho N2" kèm breakdown từng kỹ năng + confidence interval
- **Sprint Plan 7/14/30 ngày**: micro-learning mỗi ngày 15 phút ôn trọng tâm, tự điều chỉnh
- **Anxiety Management**: mindset, breathing, test-taking strategy
- **Exam-Day Tactics**: logistics, time allocation, guessing strategy
- **Post-Exam Support**: Plan B nếu fail, next level nếu pass

**Pricing**: $15-25 one-time hoặc upsell từ gói tháng
**Persona target**: Cruncher Jiwon (deadline cứng), Hải (visa pressure)
**KPI**: Full mock completion rate, Readiness report view rate, Near-exam conversion rate

**Cơ sở dữ liệu**: Confidence Layer là "white space của toàn ngành" — không một app nào đạt Mạnh (kể cả abceed 7/8, Santa 6/8). Đây là cơ hội differentiation lớn nhất. MoT #6 (1 tuần trước thi): "Tôi đã sẵn sàng chưa?" — decisive moment.

---

### Gói 4: Post-Exam Loop (Giai đoạn 7: Sau thi)

**Job giải quyết**: Set Goal (next), Assess (calibrate), Track Progress (validate)
**Trigger mua**: Ngay sau khi thi xong — user đang trong trạng thái "what's next?"
**Nội dung gói**:
- **Predicted vs Actual**: so sánh điểm dự đoán vs thực tế → calibrate model → tăng trust
- **Celebration + Certificate**: ghi nhận nỗ lực (dù pass hay fail)
- **Next-Goal Recommendation**: N3→N2, N2→N1, hoặc chuyển track (JLPT→TOEIC, JLPT→Work Japanese)
- **Cross-Cert Upsell**: "Bạn đã có N2 — với Japan Track, thêm TOEIC chỉ $X"

**Pricing**: Cross-sell — giảm 20-30% giá gói tiếp theo cho user hiện tại
**Persona target**: Tất cả persona (retention lever)
**KPI**: Post-exam return rate, Next-goal set rate, Cross-sell conversion

**Cơ sở dữ liệu**: Post-Exam Loop là "retention lever bị bỏ quên" — hầu hết app, kể cả abceed, yếu ở bước này. Nếu build tốt, LTV tăng đáng kể. Align với chiến lược Bundle Track (Japan Track, Korea Track, China Track).

---

### Gói 5: JLPT + Work Japanese (Song song: Ongoing)

**Job giải quyết**: Ứng dụng thực tế — job bổ sung ngoài 8 functional jobs exam-prep
**Trigger mua**: User đã có N3+ nhưng "thi được mà không nói/viết tốt ở công ty"
**Nội dung gói**:
- Mỗi grammar/Kanji JLPT kèm 2-3 context: **exam** + **đời sống** + **công việc**
- Track "From N3 to keigo-ready" với milestone rõ ràng
- Simulated conversations: họp, email, báo cáo sự cố, small talk
- Business keigo scenarios có AI feedback
- Optional: Employer dashboard mapping competency

**Pricing**: $12-18/tháng (premium add-on trên gói exam-prep)
**Persona target**: Hải (worker tại Nhật), KR career-oriented
**KPI**: Practice minutes in work-context, Keigo mastery rate

**Cơ sở dữ liệu**: White space lớn nhất cross-persona — "Unified track JLPT + Real-life/Work Japanese". Khoảng cách giữa JLPT score và khả năng dùng thực tế là pain #1 ở cả 3 thị trường KR/TW/JP. Align với Trục 1 chiến lược (Học + Luyện + Ôn + Thi).

---

### Gói 6: Pass Guarantee / 환급반 (Full cycle: 5-6 tháng — KR-specific)

**Job giải quyết**: Combo toàn bộ 8 jobs trong 1 package có cam kết kết quả
**Trigger mua**: User KR deadline-driven, DNA "점수화", sẵn sàng commit cao nếu có guarantee
**Nội dung gói**:
- **All-in-one**: Diagnostic → Plan → Practice → SRS → Sprint → Thi
- **Pass Guarantee**: hoàn 100% nếu đỗ (proven model — 해커스, YBM đã làm)
- **Structured Timeline**: 5-6 tháng với checkpoint hàng tuần
- **Monthly 모의고사**: mock test hàng tháng có scored + ranked (DNA văn hóa thi KR)

**Pricing**: $70-99 one-time (99K KRW) — rẻ hơn 1 kỳ 인강 (70-330K KRW)
**Persona target**: Cruncher Jiwon (KR-specific)
**KPI**: Enrollment rate, Pass rate (phải >80% để model profitable), Refund rate

**Cơ sở dữ liệu**: 환급반 mentality ("0원으로 합격") là trigger mua mạnh nhất tại KR. Princeton Review đã chứng minh "score guarantee" giảm purchase friction mạnh. Phải đạt pass rate >80% để sustainable — đây là thước đo product quality.

---

## 6. Ma trận ưu tiên: Impact x Effort

| Gói | Impact (Revenue + Retention) | Effort | Ưu tiên |
|-----|------------------------------|--------|---------|
| **Anti-Plateau N3→N2** | Rất cao (fix D30 → 2.5x hiệu quả) | Trung bình | **P0 — Build ngay** |
| **Final Sprint** | Cao (highest WTP + differentiation) | Trung bình | **P0 — Build ngay** |
| **Starter Kit** | Cao (activation funnel) | Thấp | **P1 — Q4/2026** |
| **Post-Exam Loop** | Trung bình-Cao (LTV compound) | Thấp | **P1 — Q4/2026** |
| **Pass Guarantee** | Cao (KR-specific, proven model) | Trung bình | **P2 — Q1/2027** |
| **JLPT + Work** | Cao (new revenue stream) | Cao | **P2 — Q1/2027** (align Trục 1) |

---

## 7. Alignment với chiến lược

| Gói | Trục chiến lược | Key Result liên quan |
|-----|-----------------|---------------------|
| Starter Kit | Trục 0 (Retention) | D1 ≥ 22%, Onboarding Fix |
| Anti-Plateau | Trục 0 (Retention) + Trục 1 (Depth) | D30 ≥ 2.5%, DAU/MAU ≥ 9% |
| Final Sprint | Trục 1 (Depth — "Thi" module) | CR tăng, ARPU tăng |
| Post-Exam Loop | Trục 1 (Depth) + Trục 2 (Bundle) | LTV tăng, cross-sell |
| JLPT + Work | Trục 1 (Depth — "Học" module) | Module Học+Luyện live |
| Pass Guarantee | Trục 2 (Market — KR GTM) | KR SOV 2.4% → 8% |

---

## Related Documents
- [[STRATEGY_4M_2026-2028]] — Chiến lược tổng thể
- [[learning-cycle-analysis-v2-converted]] — Learning Cycle framework & JTBD Analysis
- [[Solution to JTBD từng persona]] — White space mapping 3 persona
- [[2026-04-20-kr-jlpt-proto-personas]] — Proto-personas KR
- [[2025-migii-jlpt-user-personas-converted]] — Personas VN/JP/ID
- [[learning-cycle-report-converted]] — 10-step journey với monetization levers
- [[exam-prep-growth-strategies]] — Growth models từ Kaplan, Magoosh, abceed, Riiid
