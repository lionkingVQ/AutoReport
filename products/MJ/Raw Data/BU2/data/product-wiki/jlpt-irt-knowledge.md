# IRT tại Migii JLPT — Nghiên cứu, Triển khai & Ứng dụng

> **Cập nhật:** 2026-07-23
> **Phạm vi:** Toàn bộ quá trình từ nghiên cứu thuật toán IRT đến triển khai production — bao gồm: chấm điểm IRT trong Arena, bài test đầu vào adaptive (Placement Test), dự đoán điểm thi, và phân loại độ khó câu hỏi.
> **Nguồn:** eUp Docs (5 trang IRT), source code backend (`migii-jlpt-api`), local IRT research folder, data khảo sát 50 mẫu, production CSV, Google Drive.

---

## Mục lục

1. [Bối cảnh & Động lực](#1-bối-cảnh--động-lực)
2. [Nền tảng lý thuyết IRT](#2-nền-tảng-lý-thuyết-irt)
3. [Quá trình nghiên cứu](#3-quá-trình-nghiên-cứu)
4. [Ứng dụng 1: Bài Test đầu vào Adaptive (Placement Test)](#4-ứng-dụng-1-bài-test-đầu-vào-adaptive-placement-test)
5. [Ứng dụng 2: Dự đoán điểm thi (Score Prediction)](#5-ứng-dụng-2-dự-đoán-điểm-thi-score-prediction)
6. [Ứng dụng 3: Chấm điểm IRT trong Arena](#6-ứng-dụng-3-chấm-điểm-irt-trong-arena)
7. [Ứng dụng 4: Phân loại độ khó câu hỏi](#7-ứng-dụng-4-phân-loại-độ-khó-câu-hỏi)
8. [Kiến trúc kỹ thuật & Database](#8-kiến-trúc-kỹ-thuật--database)
9. [Kết quả thực nghiệm](#9-kết-quả-thực-nghiệm)
10. [Vấn đề & Hướng phát triển](#10-vấn-đề--hướng-phát-triển)
11. [Phụ lục: Tài liệu tham chiếu](#11-phụ-lục-tài-liệu-tham-chiếu)

---

## 1. Bối cảnh & Động lực

### 1.1 Vấn đề

Người dùng Migii JLPT không biết trình độ hiện tại của mình. Bài minitest hiện tại chỉ tính điểm cơ học (fixed scoring) — đếm số câu đúng rồi nhân hệ số — không phản ánh chính xác năng lực thực sự. Bài thi cố định không cá nhân hóa, không phân biệt được user giỏi và user yếu khi cả hai cùng làm một đề.

### 1.2 Mục tiêu

- User làm 1 bài test ngắn (15–25 câu) nhưng đánh giá được năng lực toàn diện
- Xác định trình độ (N5–N1) và dự đoán khoảng điểm (thang 180 điểm JLPT)
- Sai số chấp nhận: không quá 10 điểm so với năng lực thực
- Chấm điểm Arena event theo chuẩn quốc tế (IRT scoring thay vì fixed scoring)
- Phân loại độ khó câu hỏi để hỗ trợ monetization (lock giải thích câu khó = Premium)

### 1.3 Tham chiếu thị trường

| Sản phẩm | Cách tiếp cận | Kết quả |
|---|---|---|
| **Santa TOEIC** (Riiid AI) | IRT + Deep Learning, Kaggle competition dự đoán câu trả lời | RPD $9.60, 3M+ users |
| **abceed** (TOEIC) | AI Score Prediction, sai số 6% | RPD $9.60 |
| **ELSA** | CEFR prediction từ speaking data | Mô hình khác (speech) |
| **Quizlet** | Adaptive Learn mode | Không dùng IRT thuần |

→ Thị trường đang chuyển từ "trả tiền cho nội dung" sang "trả tiền cho score movement". Migii cần IRT + Score Prediction để cạnh tranh.

---

## 2. Nền tảng lý thuyết IRT

### 2.1 Nguyên lý cốt lõi

> "Một người có năng lực cao hơn thì xác suất trả lời đúng một câu hỏi bất kỳ phải lớn hơn; một câu hỏi khó hơn thì xác suất trả lời đúng phải bé hơn." — Rasch, 1960

IRT (Item Response Theory — Lý thuyết ứng đáp câu hỏi) mô hình hóa xác suất user trả lời đúng một câu hỏi dựa trên 2 yếu tố chính: **năng lực cá nhân (θ)** và **đặc tính câu hỏi (b, a, c)**.

### 2.2 Ba mô hình IRT

#### Mô hình 1PL (Rasch) — Chỉ xét độ khó

```
P(θ) = 1 / (1 + e^(-(θ - b)))
```

- `θ`: năng lực thí sinh
- `b`: độ khó câu hỏi
- **Ưu điểm:** Đơn giản, dễ tính toán. Phù hợp MVP.
- **Nhược điểm:** Giả định mọi câu hỏi phân biệt giỏi/yếu như nhau.

#### Mô hình 2PL — Thêm độ phân biệt

```
P(θ) = 1 / (1 + e^(-a(θ - b)))
```

- `a`: độ phân biệt (discrimination) — câu hỏi phân loại user giỏi/yếu tốt đến đâu
- **Ưu điểm:** Linh hoạt hơn, xác định câu hỏi chất lượng cao.
- **Nhược điểm:** Cần dữ liệu lớn hơn để ước lượng chính xác.

#### Mô hình 3PL — Thêm yếu tố đoán mò ← **Migii đang dùng**

```
P(θ) = c + (1 - c) / (1 + e^(-a(θ - b)))
```

- `c`: xác suất đoán mò (guessing) = **0.25** cho câu hỏi 4 lựa chọn
- `a`: độ phân biệt
- `b`: độ khó
- `θ`: năng lực thí sinh
- **Ưu điểm:** Phù hợp nhất cho bài thi trắc nghiệm (MCQ), tính đến yếu tố user đoán bừa.
- **Nhược điểm:** Phức tạp nhất, cần nhiều dữ liệu nhất.

### 2.3 Tham số then chốt

| Tham số | Ý nghĩa | Range thực tế (Migii) | Ứng dụng trong product |
|---|---|---|---|
| **θ (theta)** | Năng lực ước lượng của user | Biến thiên | Score prediction, placement, adaptive difficulty |
| **b (difficulty)** | Độ khó câu hỏi | -10.8 – 4.8 | Item bank calibration, balanced test assembly |
| **a (discrimination)** | Câu hỏi phân biệt giỏi/yếu tốt không | > 0 | Quality filter — `a` thấp = câu hỏi kém, cần loại bỏ |
| **c (guessing)** | Xác suất đoán đúng do may mắn | 0.25 (4 options) | Cố định trong mô hình 3PL |

### 2.4 Hàm thông tin Fisher (Fisher Information Function)

Hàm thông tin cho biết câu hỏi cung cấp bao nhiêu thông tin tại mức năng lực θ:

```
1PL: I(θ) = P(θ) × (1 - P(θ))
2PL: I(θ) = a² × P(θ) × (1 - P(θ)) / (1 - c)²
```

→ Câu hỏi tối ưu là câu mà **P(đúng) ≈ 50%** tại θ hiện tại — tức là câu hỏi vừa sức, không quá dễ cũng không quá khó. Đây là nguyên lý cốt lõi cho việc chọn câu hỏi trong adaptive test.

### 2.5 Ứng dụng IRT tổng quát

IRT được sử dụng rộng rãi trong:

1. **Testing & Assessment:** TOEFL, SAT, GRE, JLPT chính thức — phát triển kỳ thi chuẩn hóa
2. **Computerized Adaptive Testing (CAT):** Điều chỉnh độ khó câu hỏi theo phản hồi thí sinh
3. **Ability Estimation:** Dự đoán năng lực, phân tích tiến bộ học sinh
4. **Adaptive Learning:** Cá nhân hóa nội dung học tập theo trình độ
5. **Educational Games:** Đánh giá người chơi, điều chỉnh độ khó trò chơi

---

## 3. Quá trình nghiên cứu

### 3.1 Timeline

| Thời điểm | Milestone |
|---|---|
| **01/2025** | Bắt đầu nghiên cứu IRT. Phụ trách: Thu Hương, Minh Vương |
| **02/2025** | Khảo sát 50 mẫu N5 (Google Forms). Tham khảo Santa TOEIC (Kaggle Riiid) |
| **02–03/2025** | Tham vấn chuyên gia (cô Nguyễn Thị Hoa Lý — TOEIC Building, 990 TOEIC) |
| **03–06/2025** | Xây dựng ngân hàng câu hỏi IRT, tính difficulty score N1–N5 |
| **07/2025** | Thiết kế đề thi Full N5 (63 câu), thực nghiệm dự đoán lần 2 |
| **Q3–Q4/2025** | Phát triển API chấm điểm IRT (3rd party), tích hợp vào Arena events |
| **16/03/2026** | **Launch Phase 1**: AI Dự đoán điểm (Ensemble model + Placement Test IRT) |
| **26/03/2026** | **Launch Phase 2**: AI Dự đoán xác suất đạt mục tiêu |
| **04/2026** | So sánh fixed scoring vs IRT scoring trên Arena production data |
| **04/2026** | Xây dựng Question Difficulty Classifier 5 tier (5,528 câu) |
| **05–06/2026** | Post-launch evaluation Learning Profile v3 (3 lần đánh giá) |

### 3.2 Nghiên cứu ban đầu

**Tham khảo Santa TOEIC (Riiid):**
- Kaggle competition: `riiid-test-answer-prediction`
- Mô hình: dự đoán khả năng user trả lời đúng câu tiếp theo dựa vào lịch sử
- Team đã thử nghiệm với 12 câu (Part 2 và Part 5) để hiểu cơ chế adaptive testing

**Tham vấn ChatGPT về 2 hướng tiếp cận:**
- **Machine Learning:** Linear Regression, Random Forests, Neural Networks — dự đoán trình độ dựa trên lịch sử
- **Adaptive Testing (IRT):** Điều chỉnh độ khó câu hỏi theo thời gian thực

→ **Kết luận:** Kết hợp cả hai — IRT cho placement test, ML/Ensemble cho cá nhân hóa dự đoán điểm.

**Tham vấn chuyên gia thực tiễn:**
- Phỏng vấn cô Nguyễn Thị Hoa Lý (Founder TOEIC Building, đạt 990 TOEIC)
- Tiêu chí dự đoán: khoảng điểm min–max, mức chênh lệch, xu hướng tăng điểm
- Yếu tố con người: mức độ chăm chỉ, điểm yếu cụ thể
- Thu thập mẫu 27 học viên so sánh điểm kỳ vọng vs điểm thi thực tế

### 3.3 Xây dựng mô hình — Lộ trình kỹ thuật

**Bước 1: Thu thập dữ liệu**
```
Input: [{user_id, question_id, rate_correct}, ...]
```
- Lấy lịch sử làm bài của user
- Bổ sung dữ liệu từ fulltest và thi thử event (lọc user có thành tích > 1/3 tổng điểm)

**Bước 2: Lọc dữ liệu hợp lệ**
- User làm nhiều hơn 30 câu
- User làm nhiều hơn 5 dạng bài
- Câu hỏi được ít hơn 10 người làm → loại bỏ

**Bước 3: Chọn mô hình và khởi tạo**
- Mô hình: IRT 1PL ban đầu → nâng lên 3PL cho production
- Khởi tạo ngẫu nhiên (θ, b)
- Loss function: Negative Log Likelihood / Binary Cross-Entropy

**Bước 4: Tối ưu hóa tham số**
- Calibration: **MMLE-EM** (Marginal Maximum Likelihood Estimation - Expectation Maximization)
- Quality control: **Outfit MNSQ** (Mean Square Outfit statistic) — loại câu hỏi fit kém

### 3.4 Khó khăn thực tế

1. **Dữ liệu mất cân bằng:** App chỉ mở khóa 2 dạng bài đầu → user thường không tiếp cận dạng khác → data bias
2. **Dữ liệu nhiễu:** User khoanh bừa đáp án → cần lọc (giải pháp: chỉ lấy user có thành tích > 1/3 tổng điểm)
3. **IRT outlier:** 53 câu có IRT difficulty < -5 (model không hội tụ do sample size nhỏ) → xử lý bằng percentile rank (ép về 0.0)

---

## 4. Ứng dụng 1: Bài Test đầu vào Adaptive (Placement Test)

### 4.1 Mục đích

Đánh giá năng lực user một cách cá nhân hóa — câu hỏi được chọn dựa vào phản hồi trước đó, thay vì bài thi cố định cho tất cả.

### 4.2 Quy trình Adaptive Test

```
┌─────────────────────────────────────────────────────┐
│ 1. KHỞI TẠO                                        │
│    θ₀ = 0 (hoặc prior từ exam level user chọn)     │
│                                                     │
│ 2. CHỌN CÂU HỎI                                   │
│    Fisher Information → câu có P(đúng) ≈ 50%       │
│    Ràng buộc: thuộc đúng dạng bài, chưa hỏi       │
│                                                     │
│ 3. GỬI CÂU HỎI → NHẬN KẾT QUẢ                    │
│                                                     │
│ 4. CẬP NHẬT θ                                      │
│    Phương pháp: EAP (Expected A Posteriori)         │
│                                                     │
│ 5. LẶP LẠI (15–25 câu)                            │
│    Stopping: SE(θ) < 0.3 HOẶC max 25 câu          │
│                                                     │
│ 6. KẾT THÚC                                        │
│    Linear scaling: Score = A·θ + B → JLPT scale     │
│    Output: 0–60/skill, /180 total                   │
└─────────────────────────────────────────────────────┘
```

### 4.3 Phương pháp ước lượng năng lực (θ)

| Phương pháp | Đặc điểm | Phù hợp? |
|---|---|---|
| MLE (Maximum Likelihood) | Không ổn định khi ít mẫu | ❌ |
| WLE (Weighted Likelihood) | Cải tiến MLE, giảm bias | ⚠️ |
| MAP (Maximum a Posteriori) | Ổn định, dùng prior | ✅ |
| **EAP (Expected a Posteriori)** | Chính xác nhất, tính toán phức tạp | ✅ ← Đang dùng |

### 4.4 Thông số Production

| Tham số | Giá trị |
|---|---|
| Mô hình IRT | 3PL |
| Số câu | 15–25 câu |
| Thời gian | 26–29 phút |
| θ estimation | EAP (Expected A Posteriori) |
| Item selection | Fisher Information Function |
| Stopping rule | SE(θ) < 0.3 hoặc max 25 items |
| Calibration | MMLE-EM |
| Quality control | Outfit MNSQ |
| Guessing parameter | c = 0.25 (4 options MCQ) |
| Coverage | Level 1–5, Skills: word, read, grammar, listen |
| Scoring output | Linear scaling → JLPT scale (0–60/skill, /180 total) |

### 4.5 Cold-start & Edge Cases

- **User mới, không có data:** Dùng exam level user chọn làm prior
- **Sau 1 diagnostic:** Có θ per skill
- **Sau 5 practice sessions:** Refine θ bằng practice data
- **User abandon mid-test:** Lưu partial θ, recommend retake

### 4.6 Cấu trúc dạng bài JLPT

| Kỹ năng | Các dạng bài chính |
|---|---|
| Từ vựng (Word) | Cách đọc kanji, cách viết từ, điền từ theo văn cảnh, đồng nghĩa, ứng dụng từ, hình thành từ |
| Ngữ pháp (Grammar) | Lựa chọn ngữ pháp, lắp ghép câu, ngữ pháp theo đoạn văn |
| Đọc hiểu (Reading) | Đoạn văn ngắn/vừa/dài, đọc hiểu tổng hợp/chủ đề, tìm thông tin |
| Nghe hiểu (Listening) | Nghe chủ đề, điểm chính, khái quát, diễn đạt, trả lời nhanh, tổng hợp |

### 4.7 Phương pháp phân ban

1. Bắt đầu từ N3 (giữa) với 5–7 câu/level
2. Không làm được → giảm level; làm tốt → tăng level
3. Sau khi xác định level → 15 câu mức khó 3–5 để xác định khoảng điểm

### 4.8 Đánh giá năng lực theo 3 cách

Sau khi tính θ cho từng dạng bài/kỹ năng/level, tính tỷ lệ đúng dự kiến:

```
Cách 1: 1/(1+e^(-(θ-b_median)))    — b_median là trung vị độ khó câu hỏi
Cách 2: 1/(1+e^(-(θ-b_mean)))      — b_mean là trung bình độ khó câu hỏi
Cách 3: ∑1/(1+e^(-(θ-b)))/N        — tỷ lệ trung bình nếu làm toàn bộ câu hỏi
```

### 4.9 Phân loại kỹ năng

- **A:** trên 67% (≥40 điểm/kỹ năng)
- **B:** 34–66% (20–39 điểm)
- **C:** dưới 34% (<20 điểm)
- Đỗ = ít nhất 2A, không có C nào

### 4.10 Backend API & Source Code

**Controller:** `src/modules/v1/adaptive-testing/` (migii-jlpt-api)

```
adaptive-testing/
├── survey/
│   ├── survey.controller.ts          ← POST survey results
│   └── entities/
│       ├── survey.entity.ts          ← adaptive_testing_survey
│       └── question.entity.ts        ← adaptive_testing_survey_question
```

**API Endpoints liên quan:**
- `POST /adaptive-testing/survey`: Nộp câu trả lời khảo sát CAT
- `GET /roadmap-evaluate/...`: API đánh giá đầu vào cho roadmap (roadmap-evaluate.controller.ts)

---

## 5. Ứng dụng 2: Dự đoán điểm thi (Score Prediction)

### 5.1 Kiến trúc

Score prediction **KHÔNG dùng IRT thuần** mà dùng **Ensemble model** — IRT cung cấp input (placement test → θ estimation), còn model dự đoán kết hợp thêm lịch sử luyện tập.

```
┌──────────────────┐     ┌───────────────────┐
│  Placement Test  │────▶│  θ per skill      │──┐
│  (IRT 3PL)       │     │  (ability est.)   │  │
└──────────────────┘     └───────────────────┘  │
                                                 │
┌──────────────────┐     ┌───────────────────┐  │   ┌──────────────┐
│  Full Test /     │────▶│  FeatureBuilder   │──┼──▶│  Ensemble    │──▶ Score xxx/180
│  Mini Test       │     │  (last 10 tests,  │  │   │  (Statistical │    + per-skill
└──────────────────┘     │   time-weighted)  │  │   │  + Ridge)    │    0-60 × 4
                         └───────────────────┘  │   └──────────────┘
                                                │
┌──────────────────┐     ┌───────────────────┐  │
│  Practice        │────▶│  Accuracy trends, │──┘
│  History         │     │  coverage, span   │
└──────────────────┘     └───────────────────┘
```

### 5.2 Prediction Model — Ensemble

- **Architecture:** StatisticalModel + Ridge Regression, blended ensemble
- **FeatureBuilder:** Sử dụng last 10 test history, time-weighted (test gần đây = trọng số cao hơn)
- **Confidence heuristic:**
  ```
  c = f_tests × f_coverage × f_span × f_quality    (max 0.95)
  ```
- **Output:** Tổng điểm xxx/180 + per-skill breakdown 0–60 (word, read, grammar, listen)

### 5.3 Confidence Level

| Số test hoàn thành | Confidence Level | Ý nghĩa |
|---|---|---|
| 1–3 tests | **Đang cải thiện** | Dữ liệu ít, dự đoán chưa ổn định |
| 4–8 tests | **Trung bình** | Đủ data, dự đoán đáng tin |
| 9+ tests | **Cao** | Nhiều data, dự đoán chính xác |

> **Lưu ý:** Chỉ đếm Placement Test + Full Test + Mini Test. **Skill Test KHÔNG được tính.**

### 5.4 Phase 2 — Xác suất đạt mục tiêu (launched 26/03/2026)

```
pass% = round(100 × min(0.9999, 1/(1 + e^(-((p-t)/t)(4+6c)))))
```

- `p` = predicted score
- `t` = target score (mục tiêu user chọn)
- `c` = confidence level (0–0.95)
- Hiển thị: ≥70% = xanh (khả quan), <70% = đỏ (cần cố gắng)

### 5.5 Prediction cập nhật khi

1. Hoàn thành **Placement Test** (lần đầu tiên)
2. Hoàn thành **Full Test** (đề thi thử đầy đủ)
3. Hoàn thành **Mini Test** (đề thi rút gọn)

### 5.6 Module dự đoán — 4 mục tiêu

1. Thí sinh ở level nào (N5–N1)
2. Đỗ được level đó không (≥70% trong thời gian quy định)
3. Khoảng điểm dự đoán (0–180)
4. Mức độ từng kỹ năng (A/B/C)

---

## 6. Ứng dụng 3: Chấm điểm IRT trong Arena

### 6.1 Cơ chế

Arena là event thi thử online định kỳ. Trước đây dùng **fixed scoring** (đếm câu đúng × hệ số). Từ Q3/2025, Arena hỗ trợ **IRT scoring** — cùng số câu đúng nhưng điểm IRT khác nhau tùy độ khó câu hỏi user trả lời đúng.

### 6.2 Luồng kỹ thuật (Production)

```
┌─────────────────────────────────────────────────────────────────────┐
│ 1. TẠO EVENT                                                       │
│    Admin tạo event với flag is_irt = 1 (mặc định cho event mới)    │
│                                                                     │
│ 2. USER LÀM BÀI                                                   │
│    Kết quả → events_jlpt_result.result_score_total (fixed score)   │
│    score_irt = NULL (chưa chấm)                                    │
│                                                                     │
│ 3. EVENT KẾT THÚC (events.end < NOW())                            │
│    Cron eventEndIrt chạy → quét events có is_irt=1, irt_computed=0 │
│                                                                     │
│ 4. GỌI 3RD PARTY IRT API                                          │
│    Per-event batch → API trả về IRT score cho từng user            │
│                                                                     │
│ 5. CẬP NHẬT KẾT QUẢ                                              │
│    events_jlpt_result.score_irt = IRT score                        │
│    events.irt_computed = 1                                          │
│                                                                     │
│ 6. XẾP HẠNG & TRAO GIẢI                                           │
│    Cron termEndPrize: xếp hạng theo score_irt (fallback fixed)     │
│    Telegram notify: summary kết quả chấm IRT                       │
└─────────────────────────────────────────────────────────────────────┘
```

### 6.3 Cron Job: `eventEndIrt`

**Source:** `src/modules/v1/term/term.controller.ts`

```typescript
@Get('eventEndIrt')
@UseGuards(AdminKeyGuard)
async termEventEndIrt() {
    const result = await this.termService.eventEndIrt();
    return { Term: result };
}
```

**Luồng xử lý:**
1. Quét `events` có `is_irt = 1`, `irt_computed = 0`, `end < NOW()`
2. Lock bằng Redis key `cron:term:eventEndIrt:running` (tránh chạy trùng)
3. Gọi IRT API cho từng event → recompute score
4. Thành công → `UPDATE events SET irt_computed = 1 WHERE id = ?`
5. Thất bại/partial → revert `irt_computed = 0` (cron pick lại lần sau)
6. Gửi Telegram notify: summary count + danh sách lỗi

**API liên quan:**
- `GET /term/eventEndIrt`: Trigger cron chấm IRT (AdminKeyGuard)
- `GET /term/termEndPrize`: Trao giải sau khi IRT chấm xong
- `POST /term/resetPrizeFlags`: Admin reset cờ IRT/prize để re-run

**Telegram Notify statuses:**

| Status | Emoji | Ý nghĩa | `irt_computed` |
|---|---|---|---|
| completed | ✅ | Chấm xong | 1 |
| waiting_irt | ⏳ | Có event nhưng chưa đủ score_irt | giữ 0 (retry) |
| no_event | 💤 | Kỳ end nhưng không có event active | 1 (vĩnh viễn) |
| skipped_lock | 🔒 | Cron đang chạy (locked) | giữ nguyên |
| error | ❌ | Lỗi xử lý | revert 0 |

### 6.4 Database Fields

```sql
-- Bảng events
is_irt          TINYINT(1) NOT NULL DEFAULT 1
    -- Event mới mặc định dùng IRT, 0 = event cũ (cron skip)
irt_computed    TINYINT(1) NOT NULL DEFAULT 0
    -- 0 = chưa chấm, 1 = IRT đã chạy xong cho event này
term_id         BIGINT(20) UNSIGNED NULL
    -- FK → terms.id, NULL = event chưa thuộc kỳ nào

-- Bảng events_jlpt_result
result_score_total  FLOAT   DEFAULT 0      -- Fixed score (cơ học)
score_irt           FLOAT   NULL           -- IRT score (NULL = chưa chấm)
other_data          TEXT                   -- JSON: {skill_scores: {...}, ...}

-- Bảng events_cat_session
score_irt           FLOAT   NULL           -- IRT score cho CAT session
result_score_total  INT(11) NULL           -- Tổng điểm user đạt được

-- Bảng events_test_result
score_irt           FLOAT   NULL           -- IRT score cho test result
```

### 6.5 Edge Cases & Quirks

- `irt_computed = 1` **KHÔNG** đảm bảo mọi `score_irt != NULL` — skip check chỉ verify user MAX. Có thể bị set qua endpoint backfill `POST /term/resetPrizeFlags` mà chưa chạy IRT.
- `events.end` lưu dạng `bigint` (Unix ms) — đổi ngày → ms trong SQL bằng `UNIX_TIMESTAMP(?) * 1000` để tránh bug timezone phía JS.
- `score_irt = NULL` toàn bộ → fallback `result_score_total` cho xếp hạng: `ORDER BY score_irt DESC, result_score_total DESC`.
- 1 user nộp nhiều lần cùng event → lấy 1 bản ghi tốt nhất: `ROW_NUMBER() OVER (PARTITION BY id_event, id_user ORDER BY score_irt DESC, result_score_total DESC)`.

### 6.6 So sánh Fixed vs IRT — Data Production (T4/2026)

4 file CSV production so sánh kết quả:

| File | Mô tả |
|---|---|
| `[MJ-IRT] - So sánh điểm giữa fix cứng và IRT - 7_5.csv` | Per-skill: irt_GRAMMAR, raw_GRAMMAR, irt_LISTENING, raw_LISTENING... |
| `[MJ-IRT] - Chiều 24_4 - logic mới.csv` | Logic mới: thêm attempt_rate, irt_reliable |
| `[MJ-IRT] - ...backup_before_ar_fix.csv` | Backup trước khi fix attempt_rate |
| `[MJ-IRT] - ...Trang tính1.csv` | Simplified: fixed_score, fixed_pass, irt_score, irt_pass |

**Nhận xét:** IRT Score column ~95%+ rows rỗng cho April 2026 → cần tích hợp IRT scoring pipeline tự động hơn.

### 6.7 Ứng dụng trong Marketing & Xếp hạng

**Marketing differentiator:**
- KOC content: "Tôi thi Arena JLPT — xem điểm IRT thật của tôi"
- Messaging: "AI chấm điểm IRT (cùng chuẩn đề thi thật)"
- Multi-market: VN "Điểm IRT thật", KR "AI IRT 채점", TW "AI IRT 精準備考"

**Prize Allocation:**
- Bảng `terms` (~100 rows) định nghĩa các kỳ thi competition
- `events.term_id` liên kết event với term
- IRT score dùng để xếp hạng và phân bổ giải thưởng — công bằng hơn raw score

---

## 7. Ứng dụng 4: Phân loại độ khó câu hỏi

### 7.1 Mục đích

Phân loại 5,528+ câu hỏi JLPT (N5–N1) thành 5 mức độ khó để hỗ trợ tính năng **khóa giải thích câu khó** tại thị trường TW (Taiwan) — Premium lock.

### 7.2 Hai chỉ số đầu vào

| Chỉ số | Ý nghĩa | Range | Hướng |
|---|---|---|---|
| `score_difficult` | Điểm độ khó từ model dựa trên phản hồi user | 0.01 – 0.88 | Cao = khó |
| `irt_difficulty_level` | Tham số b từ IRT, chuẩn hóa theo năng lực user | -10.8 – 4.8 | Cao = khó |

**Correlation giữa 2 chỉ số (within-level):**

| Level | Pearson r | Spearman ρ |
|---|---|---|
| N5 | +0.91 | +0.91 |
| N4 | +0.89 | +0.87 |
| N3 | +0.92 | +0.91 |
| N2 | +0.84 | +0.94 |
| N1 | +0.80 | +0.94 |

→ Đồng chiều mạnh — kết hợp sẽ giảm noise và tăng độ chính xác.

### 7.3 Logic phân loại 4 bước

**Bước 1: Tách theo JLPT Level** — Tính riêng trong từng level (N5/N4/N3/N2/N1). Câu "khó" ở N5 khác câu "khó" ở N1 — phân loại luôn tương đối.

**Bước 2: Percentile Rank** — Trong mỗi level, tính PR cho từng chỉ số
```
PR(x_i) = (số câu có giá trị ≤ x_i) / (tổng số câu - 1)
```
Tại sao dùng Percentile Rank: robust với outlier, chuẩn hóa về cùng thang [0, 1], scalable khi thêm câu mới.

**Bước 3: Composite Score** — Kết hợp 2 PR
```
composite = 0.5 × PR(score_difficult) + 0.5 × PR(irt_difficulty_level)
```
Trọng số 0.5/0.5 vì cả hai có predictive power tương đương (correlation ~0.80–0.92).

**Bước 4: Phân tier bằng equal-frequency cutoff**
```
Tier 1 (Very Easy)  : composite < P20   (bottom 20%)
Tier 2 (Easy)       : P20 ≤ composite < P40
Tier 3 (Medium)     : P40 ≤ composite < P60
Tier 4 (Hard)       : P60 ≤ composite < P80
Tier 5 (Very Hard)  : composite ≥ P80   (top 20%)
```

### 7.4 Kết quả (5,528 câu)

| Level | Tổng câu | Tier 5 (Very Hard) | Avg score_difficult | Avg IRT |
|---|---|---|---|---|
| N5 | 372 | 75 | 0.487 | 0.64 |
| N4 | 1,288 | 258 | 0.534 | 0.97 |
| N3 | 1,657 | 332 | 0.536 | 1.36 |
| N2 | 1,257 | 252 | 0.460 | 2.63 |
| N1 | 954 | 193 | 0.433 | 3.00 |
| **Tổng** | **5,528** | **1,110 (20.1%)** | | |

**Chất lượng phân tách (Cohen's d giữa Tier 1 vs Tier 5):**

| Level | Cohen's d |
|---|---|
| N5 | 5.67 |
| N4 | 4.81 |
| N3 | 5.83 |
| N2 | 7.24 |
| N1 | 6.84 |

Cohen's d > 0.8 là "large effect". d > 4.0 = sự khác biệt cực kỳ rõ ràng.

### 7.5 Validation theo loại câu hỏi

**Dạng khó nhất** (>60% câu thuộc Tier 4+5 within level):
- Đoạn văn vừa/dài: 65–92% → reading comprehension dài, nhiều bẫy
- Ứng dụng từ: 54–75% → đòi hỏi vốn từ vựng active
- Lựa chọn ngữ pháp N2–N1: 71–75% → grammar phức tạp ở level cao

**Dạng dễ nhất** (<15% câu thuộc Tier 4+5 within level):
- Cách viết từ N2–N1: 2–7% → nhận dạng trực tiếp
- Cách đọc kanji N2–N1: 11–12% → pattern matching đơn giản

→ Kết quả consistent với trải nghiệm thực tế của user.

### 7.6 Hành vi đề xuất theo Tier

| Tier | Label | % câu/level | Hành vi |
|---|---|---|---|
| 1 | Very Easy | ~20% | ✅ Giải thích FREE |
| 2 | Easy | ~20% | ✅ Giải thích FREE |
| 3 | Medium | ~20% | ✅ Giải thích FREE |
| 4 | Hard | ~20% | 🔒 hoặc ✅ tùy strategy |
| 5 | Very Hard | ~20% | 🔒 Khóa giải thích (Premium) |

### 7.7 Script Python

File: `question_difficulty_classifier.py`

```bash
# Default: 5 tiers, composite score
python3 question_difficulty_classifier.py input.csv --output output.csv

# 3 tiers
python3 question_difficulty_classifier.py input.csv --tiers 3

# Chỉ dùng score_difficult (không dùng IRT)
python3 question_difficulty_classifier.py input.csv --mode sd_only

# Custom weight (60% score_difficult, 40% IRT)
python3 question_difficulty_classifier.py input.csv --w-sd 0.6 --w-irt 0.4
```

**Output CSV bổ sung các cột:**

| Cột | Mô tả |
|---|---|
| `composite_score` | Composite difficulty score (0–1, higher = harder) |
| `pr_score_difficult` | Percentile rank của score_difficult within level |
| `pr_irt` | Percentile rank của IRT within level |
| `difficulty_tier` | Tier number (1–5) |
| `tier_label` | Label (Very Easy / Easy / Medium / Hard / Very Hard) |

### 7.8 Hạn chế & Lưu ý

1. **Percentile-based = relative ranking:** Luôn có đúng 20% câu mỗi tier. Thêm/xóa câu → tier có thể thay đổi cho câu biên.
2. **IRT outlier:** 53 câu có IRT < -5 (model không hội tụ do sample size nhỏ). Composite score xử lý tốt nhờ percentile rank.
3. **Column `level_of_difficult`** trong DB hiện = 0.0 cho tất cả câu → có thể dùng để store kết quả tier mới.
4. **`score_difficult` không phải accuracy/error rate:** Đây là difficulty score từ model riêng, không map trực tiếp thành `(1 - accuracy)`.
5. **Khi mở rộng lên 16k+ câu:** Chạy lại script, percentile rank tự tính lại per level → thresholds tự thích nghi, không cần config.

---

## 8. Kiến trúc kỹ thuật & Database

### 8.1 Domain: Adaptive Testing / CAT — 8 bảng

```
┌──────────────────────────┐     ┌─────────────────────────┐
│ adaptive_testing_sessions│     │ adaptive_testing_results │
│ (~0 rows)                │ 1─M │ (~0 rows)               │
│ - id (PK)                │────▶│ - session_id (FK)       │
│ - user_id                │     │ - question_id           │
│ - status                 │     │ - sq_correct            │
│ - total_questions        │     │ - sq_incorrect          │
│ - level                  │     └─────────────────────────┘
│ - question_distribution  │
└──────────────────────────┘

┌──────────────────────────┐     ┌─────────────────────────┐
│ events_cat_session       │     │ events_cat_process      │
│ (~2 rows)                │ 1─M │ (~4 rows)               │
│ - id (PK)                │────▶│ - session_id (FK)       │
│ - event_id               │     │ - question_id           │
│ - user_id                │     │ - theta                 │
│ - level, status          │     │ - answer                │
│ - score_irt (FLOAT)      │     │ - is_correct            │
│ - result_score_total     │     └─────────────────────────┘
│ - other_data (JSON)      │
└──────────────────────────┘

┌──────────────────────────┐     ┌─────────────────────────┐
│ cat_session (~0 rows)    │ 1─M │ cat_process (~0 rows)   │
│ - id, user_id, level     │────▶│ - session_id            │
│ - status, score_irt      │     │ - question_id, theta    │
└──────────────────────────┘     └─────────────────────────┘

┌──────────────────────────┐     ┌───────────────────────────────┐
│ adaptive_testing_survey  │     │ adaptive_testing_survey_question│
│ (~0 rows)                │     │ (~0 rows)                     │
└──────────────────────────┘     └───────────────────────────────┘
```

### 8.2 IRT Fields trong các bảng khác

```sql
-- questions (ngân hàng câu hỏi)
irt_difficulty_level   DOUBLE NULL   -- Tham số b từ IRT model

-- events (Arena events)
is_irt                 TINYINT(1) NOT NULL DEFAULT 1
    -- Event mới mặc định dùng IRT, 0 = event cũ (cron skip)
irt_computed           TINYINT(1) NOT NULL DEFAULT 0
    -- 0 = chưa chấm, 1 = IRT đã chạy xong

-- events_jlpt_result, events_test_result, events_cat_session
score_irt              FLOAT NULL    -- Điểm IRT từ 3rd party API
```

### 8.3 FK Constraints (chỉ 2 explicit)

```
adaptive_testing_results.session_id → adaptive_testing_sessions.id
events_cat_process.session_id → events_cat_session.id
```

### 8.4 IRT Scoring Lifecycle — Chi tiết

```
1. User nộp bài
   → ghi result_score_total vào events_jlpt_result / events_test_result / events_cat_session
   → score_irt = NULL

2. Event end (events.end < NOW())
   → Cron eventEndIrt quét events có is_irt=1, irt_computed=0
   → Gọi 3rd party IRT API per-event
   → Cập nhật score_irt cho từng user
   → Set irt_computed = 1

3. Term end (tất cả events trong term đã end + irt_computed)
   → Cron termEndPrize xếp hạng theo MAX(score_irt)
   → Fallback result_score_total khi score_irt = NULL
   → Set terms.is_prized = 1

4. Export kết quả
   → ROW_NUMBER() OVER (PARTITION BY id_event, id_user
       ORDER BY score_irt DESC, result_score_total DESC)
   → Mỗi cặp (user × event) chỉ lấy 1 bản ghi tốt nhất
```

### 8.5 Source Code Reference

| Platform | Module / File | Repo |
|---|---|---|
| **Backend API** | `src/modules/v1/term/term.controller.ts` | eup/migii-jlpt-api |
| **Backend API** | `src/modules/v1/term/term.service.ts` | eup/migii-jlpt-api |
| **Backend API** | `src/modules/v1/adaptive-testing/survey/` | eup/migii-jlpt-api |
| **Backend Docs** | `docs_database/DB_README.md` (IRT lifecycle) | eup/migii-jlpt-api |
| **Backend Docs** | `docs_database/SCHEMA.md` (column defs) | eup/migii-jlpt-api |
| **Backend Docs** | `docs/features/jlpt-results-export.md` | eup/migii-jlpt-api |
| **Backend Docs** | `docs/features/telegram-notify-term-end-prize.md` | eup/migii-jlpt-api |
| **iOS** | `LearningProfileVC.swift` (1,570 lines) | eup/migii-jlpt-ios |
| **Android** | `PersonalLearningProfileFragment.kt` (736 lines) | eup/migii-jlpt-android |

> **Tracking Bug:** Android fire `btnStartPlacementTest`, iOS fire `start_placement_test_click` → cần unify event name.

---

## 9. Kết quả thực nghiệm

### 9.1 Khảo sát 50 mẫu N5

- **Đối tượng:** 50 người đã thi JLPT N5 thực tế (T7 hoặc T12/2024)
- **Phương pháp:** Test trên Google Forms (16 câu tiếng Nhật + câu tổng hợp)
- **Phân bố điểm thực tế:** 80–170 điểm (thang 180)
- **Đề thi Full N5:** 63 câu đầy đủ các dạng, chọn theo difficulty

**Kết quả dự đoán mẫu:**

| Thí sinh | Điểm test | Dự đoán | Thực tế | Chênh lệch |
|---|---|---|---|---|
| Dương Minh Tuấn | 18/32 | 98 | 98 | **0** |
| Tạ Bảo Long | 28/32 | 141 | 141 | **0** |
| Chu Thanh Hải | 12/32 | 79 | 82 | -3 |
| Trần Anh Thư | 30/32 | 143 | 156 | -13 |
| Nguyễn Minh Anh | 24/32 | 119 | 141 | -22 |
| Hoàng Bảo Yến | 30/32 | 143 | 170 | -27 |

**Nhận xét:**
- Phần lớn dự đoán **thiên bảo thủ** (thấp hơn thực tế)
- Sai số tăng ở nhóm điểm cao (>130)
- Có trường hợp chính xác tuyệt đối (chênh lệch = 0)

### 9.2 Thống kê tỷ lệ đúng theo dạng bài (data thực từ user Migii)

**Ví dụ N5:**

| Dạng bài | Tỷ lệ đúng | Số users |
|---|---|---|
| Cách viết từ | 89.1% | 1,033 |
| Cách đọc kanji | 72.3% | 52,253 |
| Lựa chọn ngữ pháp | 52.6% | 29,528 |
| Trả lời nhanh (nghe) | 46.4% | 14,662 |
| Đoạn văn ngắn (đọc) | 33.6% | 13,347 |

→ Đọc hiểu luôn có tỷ lệ đúng thấp nhất — consistent với thực tế JLPT.

### 9.3 Thời gian làm bài chuẩn (theo dạng × level)

Ví dụ N5:

| Dạng bài | Thời gian chuẩn |
|---|---|
| Cách đọc kanji | 45s |
| Lựa chọn ngữ pháp | 33s |
| Đoạn văn vừa | 395s |
| Nghe hiểu chủ đề | 95s |
| Trả lời nhanh | 50s |

### 9.4 Post-launch Evaluation — Learning Profile v3

| Metric | Target | Actual | Status |
|---|---|---|---|
| % active có predicted score (P1) | 5% | 1.31% | 🔴 |
| Placement Test starts/tuần (P2) | — | Exceeded 2.8× | 🟢 |

→ Placement Test được nhiều user thử, nhưng tỷ lệ user hoàn thành để có predicted score còn thấp.

---

## 10. Vấn đề & Hướng phát triển

### 10.1 Đã hoàn thành ✅

- Nghiên cứu lý thuyết IRT (1PL, 2PL, 3PL)
- Thiết kế logic adaptive test (Fisher Information → EAP → stopping rule)
- Tính difficulty score cho ngân hàng câu hỏi N1–N5
- Khảo sát 50 mẫu N5, thiết kế đề thi Full N5 (63 câu)
- Launch AI Dự đoán điểm (Phase 1: 16/3/2026) + Xác suất (Phase 2: 26/3/2026)
- IRT scoring integration cho Arena events (cron `eventEndIrt`)
- Question Difficulty Classifier 5 tier (5,528 câu)
- 3 lần post-launch evaluation (05–06/2026)

### 10.2 Vấn đề cần giải quyết ⚠️

| Vấn đề | Mức độ | Chi tiết |
|---|---|---|
| Sai số ở nhóm điểm cao | High | >130 điểm: chênh lệch dự đoán có thể >20 |
| Mẫu chỉ có N5 | High | Chưa mở rộng validation cho N4/N3/N2/N1 |
| Pipeline IRT chưa tự động | Medium | Arena T4/2026: ~95% rows IRT rỗng — cần auto-trigger pipeline |
| Chưa tính thời gian làm bài | Medium | Yếu tố thời gian chưa vào mô hình dự đoán |
| `irt_computed=1` nhưng `score_irt=NULL` | Medium | Edge case: cờ bị set qua backfill nhưng chưa chạy IRT thực |
| Tracking event không thống nhất | Low | iOS: `start_placement_test_click` vs Android: `btnStartPlacementTest` |
| Skill Test chưa tích hợp | Low | Skill Test không trigger prediction recalculation |

### 10.3 Hướng phát triển

1. **Mở rộng sang các sản phẩm khác:** HSK, TOPIK, TOEIC (đã ghi trong strategy)
2. **Accuracy target:** ±10% (hiện tại) → ±6–8% (2028) → ±5% (2030)
3. **Adaptive trong-phiên (in-session adaptive):** Điều chỉnh độ khó trong khi user đang luyện tập, không chỉ trong placement test
4. **Auto-calibrate pipeline:** Tự động recalibrate IRT parameters từ dữ liệu production khi có thêm user data
5. **Tích hợp yếu tố thời gian:** Thời gian làm bài ảnh hưởng đến θ estimation
6. **Scale item bank:** Từ 5,528 → 16,000+ câu hỏi — script classifier tự thích nghi nhờ percentile rank
7. **Tối ưu IRT batch processing:** Cron `eventEndIrt` cần batch API calls hiệu quả hơn, không block event loop

---

## 11. Phụ lục: Tài liệu tham chiếu

### 11.1 eUp Docs (baocao.eup.ai)

| Page ID | URL | Nội dung |
|---|---|---|
| 255 | `migii-jlpt?page=nghien-cuu-cham-diem-irt` | Nghiên cứu chấm điểm IRT — 3PL, calibration |
| 378 | `migii-jlpt?page=tai-lieu-ban-giao-api-cham-diem-irt` | Bàn giao API chấm điểm IRT |
| 321 | `migii-jlpt?page=du-doan-diem-thi` | Dự đoán điểm thi |
| 369 | `migii-jlpt?page=logic-bai-test-dau-vao-jlpt-vuong-nm-ban-giao` | Logic bài test đầu vào (Vương NM bàn giao) |
| 374 | `migii-jlpt?page=tai-lieu-du-doan-diem-an` | Tài liệu dự đoán điểm (Ân) — AI Engineer guide |
| 320 | `migii-jlpt?page=...adaptive-testing.controller` | API adaptive-testing controller |

### 11.2 Backend Source Code (eup/migii-jlpt-api)

| Path | Nội dung |
|---|---|
| `src/modules/v1/term/term.controller.ts` | Endpoints: eventEndIrt, termEndPrize, resetPrizeFlags |
| `src/modules/v1/term/term.service.ts` | Business logic IRT scoring + prize allocation |
| `src/modules/v1/adaptive-testing/survey/` | CAT survey entities + controller |
| `docs_database/DB_README.md` | IRT lifecycle, 142 bảng documentation |
| `docs_database/SCHEMA.md` | Full column definitions (score_irt, is_irt, irt_computed...) |
| `docs/features/jlpt-results-export.md` | Export CSV logic: ROW_NUMBER, fallback scoring |
| `docs/features/telegram-notify-term-end-prize.md` | Telegram notify statuses cho IRT cron |
| `docs/phases/phase-06-performance.md` | TASK-06-02: Tối ưu IRT batch processing |

### 11.3 Local Files (IRT Research Folder)

| File | Nội dung |
|---|---|
| `Lý thuyết ứng đáp câu hỏi (IRT)` | 3 mô hình 1PL/2PL/3PL — lý thuyết nền tảng |
| `Ứng dụng IRT` | CAT, assessment, ability estimation — ứng dụng tổng quát |
| `Ứng dụng IRT với EUP` | Todo list + 6 ứng dụng cụ thể cho Migii |
| `Logic tạo đề thi thích ứng` | Quy trình adaptive 7 bước chi tiết |
| `difficulty-classification-method.md` | Phương pháp phân loại 5 tier — chi tiết từng bước |
| `question_difficulty_classifier.py` | Python script phân loại (~240 lines) |
| `questions_classified_5tier.csv` | Output: 5,528 câu đã phân loại |
| `Migii - Dự đoán điểm thi.xlsx` | 36 sheets nghiên cứu, khảo sát, thực nghiệm |
| `research_report_20260622_irt_ezami 1.pdf` | Báo cáo nghiên cứu IRT (Ezami) |

### 11.4 Google Drive

| Folder / File | Nội dung |
|---|---|
| `20240720_Dự đoán điểm thi/IRT/` | 7 files: lý thuyết, logic, classifier, output CSV |
| `Migii - Dự đoán điểm thi.xlsx` | Khảo sát 50 mẫu N5, note họp, ref Riiid |

### 11.5 Related Documents

- [[jlpt-overview]] — Tổng quan sản phẩm Migii JLPT
- [[learning-profile-knowledge]] — Knowledge hub Learning Profile (shared-migii-product)
- [[2026-04-feature-effectiveness-ho-so-hoc-tap]] — Phân tích hiệu quả tính năng Hồ sơ học tập
