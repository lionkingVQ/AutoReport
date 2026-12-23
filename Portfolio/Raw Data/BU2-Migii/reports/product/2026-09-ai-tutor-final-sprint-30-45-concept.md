# AI Tutor: Lò Luyện Thi 30 Ngày — Product Concept

> **Version**: 3.0 — Focused v1.0 scope (4 mắt)  
> **Ngày tạo**: 2026-09-09 | **Cập nhật**: 2026-09-11  
> **JTBD trọng tâm**: (1) Chẩn đoán điểm yếu chính xác, (2) Đầu tư đúng kỹ năng để tối đa ROI  
> **Liên kết chiến lược**: [[STRATEGY_4M_2026-2028]] Trục 0 (Retention) + Phase 3 (Confidence Layer)  
> **Benchmark**: Mô hình "Lò luyện thi tích hợp" Riki Nihongo  

---

## Nguyên tắc thiết kế v1.0

Sản phẩm hoàn chỉnh tối thiểu là **4 mắt xích**, không phải danh sách tính năng:

```
Thấy khoảng cách → Có phác đồ → Làm mỗi ngày → Nhìn khoảng cách đóng lại
     Mắt 1              Mắt 2          Mắt 3              Mắt 4
   Gap Reveal        Prescription    Daily Brief     Readiness Update
   (miễn phí)        (trả tiền)     (giữ chân)     (chính đáng hóa)
```

4 mắt = 1 vòng kín. Thiếu 1 mắt thì sản phẩm hở. Thêm bất cứ gì ngoài 4 mắt vào v1 = loãng focus. Mọi thứ khác (Pass Guarantee, Exam Tactics, Virtual Exam Mode, AI kèm 6-in-1, Học 1 ôn 5 đầy đủ, Anxiety Management...) để ở §8 "Tầm nhìn" — chỉ ship khi 4 mắt đã chạy và có data.

---

## 1. Vấn đề & Luận điểm

### 1.1 Hai bẫy 30 ngày trước thi

**Bẫy 1: "Tôi không biết mình yếu ở đâu thật sự"**
- Mock test cho điểm tổng nhưng không phân tích sâu pattern lỗi
- User biết "yếu đọc hiểu" nhưng không biết yếu dạng nào (inference? detail? flow?)
- **Data point**: Pain #1 JTBD Analysis — "Không biết mình đang ở đâu"

**Bẫy 2: "Tôi biết yếu ở đâu, nhưng không biết học gì cho hiệu quả nhất"**
- 30 ngày = ~450 phút (15'/ngày) hoặc ~1800 phút (60'/ngày)
- Logic sai phổ biến: "học cái yếu nhất" ≠ "học cái tăng điểm nhanh nhất"
- **Data point**: Unmet Need #3 — "biết yếu nhưng chưa chọn được cái đáng học nhất dựa trên ROI và thời gian còn lại"

### 1.2 Tuyên bố giá trị

> **AI Tutor không nói "bạn yếu đọc hiểu". AI Tutor nói "bạn đang ở 82/180, cần 90 để đỗ, thiếu 8 điểm, 8 điểm này nằm ở 3 chỗ — và đây là thứ tự bạn nên sửa."**

Toàn ngành dừng ở **diagnosis** (chẩn đoán). Migii sẽ làm **prescription** (kê đơn).

### 1.3 Tại sao đây là white space

| Layer | abceed | Santa/Riiid | Duolingo | Migii hiện tại | **AI Tutor v1** |
|-------|--------|-------------|----------|-----------------|-----------------|
| Diagnosis (Mắt 1) | Mạnh | Mạnh | Yếu | Yếu | **Mạnh** |
| Prescription (Mắt 2) | Trung bình | Trung bình | Không | Không | **Mạnh** |
| Daily Engine (Mắt 3) | Yếu | Trung bình | Không | Không | **Mạnh** |
| Readiness Tracking (Mắt 4) | Yếu | Yếu | Không | Không | **Mạnh** |

Không app nào chạy cả 4 mắt trong 1 vòng kín.

### 1.4 Tại sao Migii làm được ngay

Engine gần như đã có:

| Thành phần cần | Migii đã có | Cần thêm |
|---|---|---|
| Adaptive diagnostic | Placement Test IRT 3PL (15–25 câu, production) | Extend thêm 10–15 câu per-skill |
| Score prediction | Ensemble model (Statistical + Ridge), launched 16/3 | Trigger update thường xuyên hơn |
| Question bank | 5.528 câu đã calibrate IRT (a, b, c params) | Tag sub-skill + exam frequency |
| Error data | PracticeWrongDB + response time per question | Classification logic |
| Push system | Push notification đã có | Sprint notification templates |
| Hồ sơ HT UI | Tab 5, radar 4 KN, mục tiêu, xác suất | Thêm Sprint widget |

Sprint không build engine mới. Sprint **nối các engine hiện có thành 1 vòng kín** và đặt vào tay user dưới dạng 4 mắt.

---

## 2. Benchmark: Riki Nihongo — "Lò luyện thi tích hợp"

Riki Nihongo (11 cơ sở, 18.000+ học viên, 98% pass rate claim) là trung tâm offline lớn nhất VN đã chứng minh mô hình "lò luyện thi tích hợp" hoạt động. Không phải đối thủ trực tiếp, nhưng là **blueprint sư phạm**.

### 4 bài học Riki mà v1.0 phải có

| Bài học Riki | Mắt nào trong v1 | Cách translate |
|---|---|---|
| **"Biểu đồ đánh giá khoa học"** — chẩn đoán rõ ràng, không nói chung chung | Mắt 1 — Gap Reveal | Diagnostic 15' adaptive → output bằng số cụ thể: "thiếu X điểm ở Y chỗ" |
| **"Dự đoán tỉ lệ đỗ + cải thiện điểm yếu SAU MỖI BUỔI"** — cam kết outcome bằng số | Mắt 2 + 4 | Prescription kèm số: "+15 điểm nếu master cái này". Readiness update mỗi ngày |
| **"Đốc thúc sát sao 1:1 hàng ngày, nhắc nhở 24/7"** — không ai tự học một mình | Mắt 3 — Daily Brief | Push sáng + nhắc tối + summary cuối ngày = AI tracker |
| **"50 ngày tăng 20 điểm"** — khoảng cách nhìn thấy đang đóng lại | Mắt 4 — Readiness | Progress visible: "tuần trước 52% → giờ 66%". Bằng chứng tiền sinh kết quả |

### Riki bị giới hạn, AI Tutor vượt qua

| Riki (offline) | AI Tutor (v1) |
|---|---|
| Chẩn đoán chung cho cả lớp | Diagnostic cá nhân hóa tuyệt đối |
| "Biểu đồ" update chậm (monthly) | Readiness update sau MỖI SESSION |
| Lịch cố định 18h30 | Micro-sessions 10–60', bất cứ lúc nào |
| 6 người kèm 1 → không scale | AI scale vô hạn, 24/7, marginal cost → 0 |

### Bài học Riki để DÀNH cho sau v1

| Bài học Riki | Tại sao chưa cần v1 | Khi nào |
|---|---|---|
| 3 giai đoạn sư phạm (Junbi→Taisaku→Luyện đề) | v1 ưu tiên ROI-first hơn timeline-first. Giai đoạn sư phạm cần content architecture nặng | v2 |
| "Học 1 ôn 5" (5-touch) | Cần 5 variant per concept → content cost. v1 dùng SRS cơ bản | v2 |
| "6 kèm 1" đầy đủ | v1 chỉ cần Coach (Mắt 2) + Tracker (Mắt 3). Tutor/Reviewer/Cheerleader/Strategist = v2+ | v2 |
| Cam kết đỗ (Pass Guarantee) | Cần prediction accuracy ≥85% → calibrate sau ≥1 kỳ thi thực | v2 |
| Exam Tactics / Trúng tủ | Content-heavy module. v1 drill bài tập ROI, không dạy chiến thuật riêng | v2 |

---

## 3. Bốn mắt — Chi tiết

---

### MẮT 1: GAP REVEAL — "Thấy khoảng cách" (Miễn phí — Hook)

#### Tuyên bố

> User không biết mình yếu gì → AI chỉ ra chính xác: "Bạn đang ở 82/180. Cần 90. Thiếu 8. 8 điểm nằm ở 3 chỗ."

#### Đây là cái hook

Miễn phí. Hoàn toàn. User phải THẤY vấn đề trước khi sẵn sàng trả tiền cho giải pháp.

#### Engine

Tận dụng Placement Test IRT 3PL hiện có (production, 15–25 câu adaptive, EAP estimation, Fisher Information selection). Extend:
- Nếu user đã làm Placement gần đây (<30 ngày): skip sàng lọc, bổ sung 10–15 câu per-skill để khoan sâu
- Nếu user mới: full adaptive 30–40 câu, 15 phút

#### Output (3 thứ, không hơn)

**1. Con số khoảng cách**
```
Điểm dự đoán: 82/180
Điểm cần đỗ:  90/180
━━━━━━━━━━━━━━━━━━━━
Thiếu:         8 điểm
```
Một con số. Rõ ràng. Không radar 8 trục gây analysis paralysis.

**2. 8 điểm nằm ở đâu**
```
1. 聴解 即時応答    thiếu ~4 điểm   ← có thể bù được
2. 文法 条件表現    thiếu ~3 điểm   ← có thể bù được
3. 読解 情報検索    thiếu ~2 điểm   ← có thể bù được
   (và 6 sub-skill khác ổn — không cần đụng)
```
Chỉ list chỗ thiếu, chỉ list chỗ bù được. Không show toàn bộ map.

**3. Một câu hứa hẹn**
> "8 điểm này có thể bù trong 30 ngày. AI Tutor có phác đồ."

CTA duy nhất: **"Xem phác đồ →"** → dẫn vào Mắt 2 (paywall).

#### Kết nối Score Prediction

Diagnostic hoàn thành → trigger Ensemble prediction update → số mới hiện trên Hồ sơ HT (Tab 5).

Đây là lần đầu nhiều user thấy Score Prediction "sống" — vì trước đây không có lý do đủ mạnh để làm test. Gap Reveal tạo lý do đó.

#### Conversion logic

Gap Reveal miễn phí không phải vì hào phóng — vì **thấy khoảng cách MÀ KHÔNG CÓ phác đồ = khó chịu hơn không biết gì**. Cái khó chịu đó chính là conversion pressure tự nhiên. Không cần hard-sell.

---

### MẮT 2: PRESCRIPTION — "Có phác đồ" (Trả tiền — Trái tim sản phẩm)

#### Tuyên bố

> Gap Reveal chỉ ra 3 chỗ thiếu. Prescription xếp hạng: "Sửa cái này trước, cái kia sau, cái kia bỏ qua — và đây là lý do."

#### Tại sao đây là thứ defensible

Mọi app đều có thể show "bạn yếu Listening". Không app nào nói: "trong 30 ngày còn lại, với 15 phút/ngày, đầu tư vào 即時応答 trước vì ROI Score 19.1, tức +15 điểm nếu master, trong khi 類義語 dù gap lớn hơn nhưng ROI chỉ 2.4 — đừng đụng vào."

Prescription = **courage nói KHÔNG**. "30 ngày không đủ cho Kanji — đừng ôn." Đó là giá trị không thể copy bằng UI.

#### ROI Score Engine — Trái tim

```
ROI Score = (Score Impact × Improvability × Exam Weight) ÷ Time Cost
```

| Factor | Ý nghĩa | Nguồn data |
|---|---|---|
| **Score Impact** | Nếu master, điểm tổng tăng bao nhiêu? | Gap × question frequency từ IRT item bank |
| **Improvability** | Bù được trong 30 ngày không? | Rule-based v1: "reflex" skills (Listening Instant Response) = 0.8–0.9, "deep knowledge" (Long Reading) = 0.2–0.4 |
| **Exam Weight** | Chiếm bao nhiêu % đề thi? | Question bank tags (cần bổ sung sub-skill + frequency) |
| **Time Cost** | Cần bao nhiêu giờ? | Rule-based v1 theo skill type × user available time |

#### Ví dụ: Jiwon, N2, còn 30 ngày

| Sub-skill | Gap | Impact | Improv. | Weight | Time | **ROI** | Rank |
|---|---|---|---|---|---|---|---|
| 聴解: 即時応答 | -18 | 15 | 0.85 | 12% | 8h | **19.1** | #1 |
| 文法: 条件表現 | -12 | 10 | 0.80 | 8% | 6h | **10.7** | #2 |
| 読解: 情報検索 | -15 | 12 | 0.70 | 10% | 10h | **8.4** | #3 |
| 語彙: 類義語 | -20 | 8 | 0.60 | 6% | 12h | **2.4** | #7 |
| 読解: 長文 | -25 | 18 | 0.30 | 15% | 25h | **3.2** | #5 |

**Insight**: 語彙: 類義語 gap lớn nhất (-20) nhưng ROI thấp nhất vì improvability thấp + time cost cao. Logic "học cái yếu nhất" → ưu tiên cao → **SAI**. Logic ROI → đẩy xuống #7 → **ĐÚNG**.

#### Output Prescription

**Card 1: Xếp hạng ROI — "3 việc cần làm, theo thứ tự này"**
```
#1  聴解 即時応答         ROI 19.1
    "Ước tính +15 điểm trong 2 tuần"
    8 giờ tổng · 25 phút/ngày

#2  文法 条件表現          ROI 10.7
    "Ước tính +10 điểm trong 10 ngày"
    6 giờ tổng · 20 phút/ngày

#3  読解 情報検索          ROI 8.4
    "Ước tính +8 điểm trong 2 tuần"
    10 giờ tổng · 30 phút/ngày
```

**Card 2: Transparent Reasoning — "Tại sao thứ tự này"**
> "Tại sao 即時応答 trước?
> 1. **Hiệu quả cao**: 12% đề thi N2. Bạn sai 30% → giảm xuống 10% = +15 điểm.
> 2. **Cải thiện nhanh**: Dạng này = phản xạ + pattern. User tương tự cải thiện 50–60% trong 2 tuần.
> 3. **Đòn bẩy**: Listening tốt hơn → Reading dễ hơn (nhiều bài N2 Reading dựa trên Listening pattern).
>
> Tại sao KHÔNG ôn 類義語?
> Gap lớn (-20) nhưng improvability thấp (0.6), time cost cao (12h). 30 ngày không đủ để tăng đáng kể. Dồn vào 3 skill trên hiệu quả hơn."

Transparent Reasoning giải quyết **Unmet Need #2: Predictive Transparency** — user tin recommendation vì hiểu logic. Đây cũng là thứ tạo WoM: "app này giải thích cho mình tại sao nên học cái này trước".

**Card 3: Phân bổ thời gian (70-20-10)**
- **70%** → Top 3 ROI sub-skills (Strike Zone)
- **20%** → Duy trì Buffer Zone (skill gần ngưỡng đỗ — không để trượt)
- **10%** → Checkpoint tests (để cập nhật Readiness — Mắt 4)

#### Paywall nằm ở đây

```
Gap Reveal (miễn phí) 
  → "Bạn thiếu 8 điểm ở 3 chỗ"
    → "AI Tutor có phác đồ 30 ngày: 3 việc, theo thứ tự, kèm lý do"
      → [Xem phác đồ — $15-25]
```

User thấy VẤN ĐỀ (miễn phí) nhưng chỉ thấy PREVIEW giải pháp. Muốn full prescription + daily engine + readiness tracking → Sprint Pass.

---

### MẮT 3: DAILY BRIEF — "Làm mỗi ngày" (Engine giữ chân — Trục 0)

#### Tuyên bố

> Prescription nói "3 việc, thứ tự này". Daily Brief nói "hôm nay, đúng lúc này, làm CÁI NÀY. Tap là chạy."

#### Tại sao Mắt 3 quan trọng ngang Mắt 2

Mắt 2 (Prescription) tạo ra người MUA. Mắt 3 (Daily Brief) tạo ra người DÙNG 22/30 ngày. Không có Mắt 3, Sprint Pass = PDF kế hoạch đẹp mà user quên sau 3 ngày. Có Mắt 3, Sprint Pass = engine chạy mỗi ngày, kéo D30 retention lên.

#### UI: Khi mở app

```
┌─────────────────────────────────────┐
│  Day 12/30 — Lò Luyện N2            │
│                                     │
│  Hôm nay: 聴解 即時応答 Drill #9     │
│  ⏱ 25 phút  ·  🎯 75% accuracy     │
│                                     │
│  Hôm qua: +3% accuracy             │
│  Readiness: 64% → 66% ↑            │
│                                     │
│  [ Bắt đầu ngay ]                   │
│                                     │
│  "Giữ nhịp 5 ngày nữa để đạt       │
│   75% target ở 即時応答."           │
└─────────────────────────────────────┘
```

**Zero decision cost**: User không chọn "học gì". AI đã quyết dựa trên ROI + progress. User chỉ tap "Bắt đầu".

#### Cấu trúc session

Session phải ngắn, focused, có mở và đóng rõ ràng:

| Block | Thời gian (30'/ngày) | Nội dung |
|---|---|---|
| **Warm-up** | 3' | 5 câu review lỗi sai gần nhất (SRS cơ bản) |
| **Main Drill** | 20' | Drill tập trung vào ROI skill #1 (hoặc #2 nếu #1 đã đạt target) |
| **Reflection** | 2' | AI feedback: "+X% accuracy hôm nay. Readiness: Y% → Z%." |

Không có Exam Tactics riêng biệt ở v1. Không có Buffer Touch. Không có 5-touch SRS. **Chỉ drill ROI skill + SRS warm-up cơ bản + feedback**. Đơn giản nhưng hoàn chỉnh.

#### Accountability Loop (AI Tracker)

| Timing | Message |
|---|---|
| Sáng (7:00) | "Day 12/30. Hôm nay: 聴解 drill 25 phút. Khi nào bắt đầu?" |
| Tối (20:00, nếu chưa học) | "Còn 4 giờ. 10 phút cũng được — bài hôm nay có thể rút gọn." |
| Sau session | "+2% accuracy. Streak: 8 ngày. Readiness: 64% → 66%." |
| Miss 1 ngày | "Không sao — plan tự điều chỉnh." |
| Miss 2+ ngày | "Bạn chậm hơn plan. Rút gọn từ 3 skill xuống 2 skill trọng tâm?" |

#### Re-planning cơ bản (v1)

| Trigger | Hành động |
|---|---|
| Miss 2+ ngày liên tiếp | Compress: giảm số skill, giữ top ROI |
| Accuracy vượt target sớm | Chuyển sang ROI #2 sớm hơn |
| Enter Sprint muộn (<20 ngày) | Compress plan: focus 2 skill thay vì 3 |

#### Tại sao Mắt 3 = Trục 0

Daily Brief không chỉ là tính năng Sprint — nó là **prototype của Daily Mission + Streak cho Trục 0 Retention**. Nếu Daily Brief chứng minh D30 Sprint cohort ≥25%, cùng mechanic sẽ được tách ra thành standalone Daily Mission cho toàn bộ app.

---

### MẮT 4: READINESS UPDATE — "Nhìn khoảng cách đóng lại" (Chính đáng hóa)

#### Tuyên bố

> User trả $15–25. Mỗi ngày họ thấy: "Tuần trước 52% → giờ 66% ↑. Khoảng cách đang đóng." Đó là bằng chứng tiền mình bỏ ra đang sinh kết quả.

#### Tại sao Mắt 4 không phải "nice to have"

Không có Mắt 4, user làm 10 ngày rồi tự hỏi: "Đang tiến bộ thật không? Hay đang lãng phí thời gian?" → bỏ Sprint. Readiness Update giải quyết câu hỏi đó MỖI NGÀY. Nó là lý do user quay lại ngày thứ 11, thứ 15, thứ 22.

#### Readiness Score

```
Readiness = f(Predicted Score, Pass Threshold, Completion Rate, Accuracy Trend)
```

| Component | Giải thích |
|---|---|
| **Predicted Score** | Từ Ensemble model (cập nhật mỗi khi hoàn thành test: Placement, Mini Checkpoint, Mock) |
| **Pass Threshold** | Điểm đỗ level user chọn (N2 = 90/180) |
| **Completion Rate** | % Sprint Plan đã hoàn thành (engagement signal) |
| **Accuracy Trend** | Xu hướng accuracy 7 ngày gần nhất ở ROI skills (học có hiệu quả không) |

#### Hiển thị — Mỗi ngày sau session

```
Readiness: 66% ↑
━━━━━━━━━━━━━━━━━━━━━━━━━░░░░░░░░░░
"Tuần trước: 52%. Khoảng cách đang đóng."

Từng kỹ năng:
  聴解  ████████░░  72% ↑+15% 
  文法  ██████░░░░  58% ↑+8%
  読解  █████░░░░░  52% ↑+4%
```

#### Honest, not optimistic

| Readiness | Verdict |
|---|---|
| ≥80% | "Bạn sẵn sàng. Tự tin bước vào phòng thi." |
| 60–79% | "Có thể đỗ. Tập trung [X] trong [Y] ngày còn lại." |
| <60% | "Xác suất chưa cao. [Chiến lược cụ thể]. Cân nhắc dời thi nếu có thể." |

Nếu user chưa sẵn sàng, AI phải dám nói thật. Trust builder.

#### Kết nối Score Prediction + Hồ sơ HT

Readiness Update là **lý do user quay lại Hồ sơ HT mỗi tuần**. Trước Sprint: 56K viewers nhưng chỉ 939 served (1,7%). Sau Sprint:

| Điểm trigger | User hành động |
|---|---|
| Cuối mỗi session → Readiness update | "Xem Hồ sơ HT ↗" → check Prediction chi tiết |
| Mini Checkpoint (Day 8, 15) → Prediction update | Push: "Prediction mới: 95/180 (↑+7). Xem chi tiết →" → Hồ sơ HT |
| Mock Test → Major prediction update | "Mock #1: 105/180. Readiness 72%. Xem breakdown →" → Hồ sơ HT |
| Weekly report (Chủ nhật) | Tổng kết: prediction delta, readiness delta, tuần so sánh |

Sprint biến Score Prediction từ "số nằm yên 1 lần check rồi quên" thành "số sống, cập nhật, có lý do quay lại xem".

#### Prediction update schedule trong Sprint

| Event | Update prediction? | Update Readiness? |
|---|---|---|
| Daily drill session | ❌ (drill ≠ test) | ✅ (accuracy + completion) |
| Mini Checkpoint (Day 8, 15) | ✅ (Mini Test → Ensemble) | ✅ |
| Mock Test (Day 23, 26) | ✅ (Full Test → Ensemble) | ✅ |

---

## 4. Conversion Flow

```
User bình thường (dùng Migii)
  │
  ├── 30–45 ngày trước thi: trigger
  │   Banner Home / Push / Sau test / Hồ sơ HT
  │
  ▼
MẮT 1 — Gap Reveal (MIỄN PHÍ)
  │  Diagnostic 15 phút
  │  → "82/180. Cần 90. Thiếu 8. Ở 3 chỗ."
  │
  ▼
PAYWALL
  │  "AI Tutor có phác đồ 30 ngày"
  │  Sprint Pass: $15–25 one-time
  │  Framing: "Phí thi JLPT = $50–65.
  │   Đỗ lần đầu = tiết kiệm $50 + 6 tháng."
  │
  ▼
MẮT 2 — Prescription (TRẢ TIỀN)
  │  ROI ranking + 3 việc + lý do
  │  → Sprint Plan 30 ngày cá nhân hóa
  │
  ▼
MẮT 3 — Daily Brief (MỖI NGÀY, 30 ngày)
  │  "Hôm nay: cái này. Tap → chạy."
  │  Push sáng + nhắc tối + summary
  │
  ▼
MẮT 4 — Readiness Update (SAU MỖI SESSION)
  │  "52% → 66% ↑. Khoảng cách đang đóng."
  │  → Dẫn về Hồ sơ HT → Score Prediction sống
  │
  └── Vòng lại Mắt 3 ngày hôm sau
```

---

## 5. User Flow theo Persona

### 5.1 Hải — JP worker, 30, visa pressure, 15'/ngày

**Day 1:**
1. Hải mở app 22:30 sau ca → Banner: "Còn 28 ngày. Kiểm tra điểm →"
2. **Mắt 1**: Diagnostic 15' → "86/180. Cần 90. Thiếu 4 điểm ở 2 chỗ."
3. "4 điểm — vừa đủ bù trong 28 ngày. Xem phác đồ →"
4. **Paywall** → Sprint Pass $15
5. **Mắt 2**: "#1: 聴解 即時応答 (+3đ, 6h) → #2: 文法 条件 (+2đ, 4h). Không cần đụng gì khác."
6. Hải: "15 phút/ngày mà vẫn có plan rõ ràng. App duy nhất respect thời gian của tôi."

**Day 12:**
1. **Mắt 3**: "Day 12. Hôm nay: 聴解 drill 10 phút. [Bắt đầu]"
2. Session 15': Warm-up 2' + Drill 10' + Reflection 3'
3. **Mắt 4**: "Readiness: 58% → 62%. Tuần trước: 42%. +20% trong 12 ngày."

**Day 14 — miss 3 ngày vì tăng ca:**
1. Push: "Bạn bỏ lỡ 3 ngày. Plan tự điều chỉnh: focus 1 skill thay vì 2."
2. "Còn 14 ngày. Xác suất đỗ vẫn 60% nếu giữ nhịp từ hôm nay."

### 5.2 Cruncher Jiwon — KR, 24, 2h/ngày, N2

**Day 1:**
1. Banner (tiếng Hàn): "30일 남았습니다. AI 진단 →"
2. **Mắt 1**: Diagnostic → "92/180. 합격 90. 2점 모자라지만 margin 너무 얇아요. 3곳에서 +20점 가능."
3. **Mắt 2**: ROI ranking 3 skills + reasoning. Mục tiêu: 110/180 (margin an toàn trên mức đỗ 90).
4. Jiwon: "이 앱은 구체적이야" (app này cụ thể hơn mọi app khác) → Convert

**Day 23:**
1. **Mắt 3**: Mock Test #1 → 112/180
2. **Mắt 4**: "Readiness: 76%. 52% → 76% trong 23 ngày. Gap 8 điểm đã bù, đang surplus 22."
3. Jiwon check Hồ sơ HT → Prediction cập nhật → Confidence Level "Cao" (9 tests hoàn thành trong Sprint)

---

## 6. Monetization

### 6.1 Chỉ 2 tier ở v1

| Tier | Giá | Nội dung |
|---|---|---|
| **Free** | $0 | Mắt 1 hoàn chỉnh: Diagnostic 15' + Gap Reveal + Readiness Score 1 lần + Sprint Plan PREVIEW (list 3 skill, không có daily plan) |
| **Sprint Pass** | $15–25 one-time | Mắt 2 + 3 + 4 hoàn chỉnh: Full Prescription + Daily Brief 30 ngày + Readiness tracking + SRS warm-up + Re-planning + Accountability push |

Không có Guarantee tier ở v1. Không có AI Chat. Không có Exam Tactics bundle. Clean.

### 6.2 Revenue Projection (v1 only, không Guarantee)

| Metric | Conservative | Moderate | Optimistic |
|---|---|---|---|
| MAU JLPT (30 ngày trước thi) | 15.000 | 15.000 | 15.000 |
| Diagnostic completion (miễn phí) | 40% = 6.000 | 50% = 7.500 | 60% = 9.000 |
| Sprint Pass conversion | 8% = 480 | 12% = 900 | 18% = 1.620 |
| Average ticket | $18 | $20 | $22 |
| **Net/cycle** | **$8.640** | **$18.000** | **$35.640** |
| **Annual (2 kỳ × 2 tháng)** | **$34.560** | **$72.000** | **$142.560** |

v1 revenue thấp hơn v2 (thiếu Guarantee tier nâng ticket). Nhưng v1 mục tiêu chính = **validate 4 mắt + thu data calibration**, không phải maximize revenue ngay.

---

## 7. KPIs

### 7.1 North Star

> **Readiness Lift**: Readiness Score trung bình Day 28 − Day 1 cho Sprint users.
> Target: ≥ +20 percentage points.

### 7.2 Funnel

| Stage | Metric | Target |
|---|---|---|
| **Gap Reveal** | Banner/Push → Diagnostic start | 30% |
| **Diagnostic** | Start → Complete (15') | 80% |
| **Paywall** | Diagnostic done → Sprint Pass | 8–15% |
| **Mắt 3** | Active days / 30 | ≥ 73% (22/30) |
| **Mắt 4** | Readiness Score Day 28 − Day 1 | ≥ +20pp |
| **Post-exam** | Return next cycle or next level | ≥ 25% |

### 7.3 Score Prediction Activation (KR-G)

| Metric | Before Sprint | After Sprint (target) |
|---|---|---|
| Hồ sơ HT served rate | 1,7% | ≥15% (Q3) → ≥30% (Q4) |
| Prediction update frequency | ~1 test/user/tháng | ≥4 tests/user/Sprint |
| Confidence Level "Cao" | <5% | ≥30% Sprint users |
| Hồ sơ HT return visits | ~1/user/tháng | ≥8/user/Sprint |

### 7.4 Product Health

| Metric | Baseline app | Sprint cohort target |
|---|---|---|
| D30 Retention | 1,84% | ≥ 25% |
| TOS | 11,6 phút | ≥ 20 phút |
| DAU/MAU | ~6,4% | ≥ 50% |

---

## 8. Tầm nhìn dài hạn — Sau khi 4 mắt đã chạy

Chỉ build khi v1 đã ship, có data, và validate được giả thuyết cốt lõi (Readiness Lift ≥+20pp, Sprint active days ≥22/30).

### v2: Chiều sâu sư phạm (sau kỳ thi đầu tiên có data)

| Feature | Prerequisite | Giá trị thêm |
|---|---|---|
| **Pass Guarantee** ($30–50 tier) | Prediction accuracy ≥85% sau calibration kỳ 1 | Conversion boost 2–3×, nâng average ticket |
| **3 giai đoạn sư phạm** (Junbi→Taisaku→Luyện đề) | Content architecture cho mỗi giai đoạn | Sprint có cấu trúc sư phạm, không chỉ ROI-first |
| **"Học 1 ôn 5"** (5-touch SRS) | 5 variant per concept | Ôn tập bài bản thay vì SRS cơ bản |
| **Error Autopsy** (4 loại lỗi) | Classification model trained trên Sprint data v1 | Drill chính xác hơn: speed drill cho Time Pressure, teach cho Knowledge Gap |
| **Exam Tactics module** | Content 5 dạng × 3–5 tactics | Dạy cách thi, không chỉ kiến thức |
| **Exam Trend Prediction** | 5+ năm đề thi frequency analysis | "Dự đoán trúng tủ" bằng data |
| **Virtual Exam Mode** | Full mock, proctoring lite | Mô phỏng phòng thi thực |
| **AI Chat Tutor** | LLM integration | Hỏi giải thích bất cứ lúc nào |

### v3: Chiều rộng cảm xúc + xã hội

| Feature | Giá trị |
|---|---|
| **Anxiety Thermometer** | Quản lý tâm lý, score drop buffer |
| **Sprint Buddy** | Match 2 user cùng target → mutual accountability |
| **Target Tier System** (Survival/Comfortable/Excellence) | 3 mức intensity khác nhau |
| **AI kèm 6-in-1 đầy đủ** | Coach + Tutor + Tracker + Reviewer + Cheerleader + Strategist |

### v4: Scale

| Feature | Giá trị |
|---|---|
| **Cross-cert Sprint** | TOPIK Sprint, HSK Sprint (cùng engine, khác content) |
| **Prep Sprint 60 ngày** | Mở rộng cho user bắt đầu sớm |
| **L1-specific tuning** | KR Kanji focus, TW grammar, JP micro-sessions |
| **Partnership** | Riki hoặc trung tâm offline → referral/white-label |

---

## 9. Build Plan — v1 (4 mắt)

### Phase 0: Foundation (3–4 tuần)

| Task | Effort | Owner |
|---|---|---|
| Question bank tagging (sub-skill + exam frequency) — N2 first | 2w | Content + PM |
| ROI Score algorithm v1 (rule-based improvability) | 1w | Backend |
| Sprint DB schema + core APIs (plan, session, progress, readiness) | 1w | Backend |
| Rapid Diagnostic extension (Placement + per-skill deep-dive) | 1w | Backend |

### Phase 1: Ship (5–6 tuần)

| Task | Effort | Owner | Mắt |
|---|---|---|---|
| Diagnostic flow + Gap Reveal UI | 1w | FE | Mắt 1 |
| Prescription UI (ROI ranking + reasoning cards) | 1w | FE | Mắt 2 |
| Sprint Plan generator (ROI → 30-day schedule) | 2w | Backend | Mắt 2 |
| Daily Brief UI + session player (warm-up + drill + reflection) | 2w | FE + Backend | Mắt 3 |
| Readiness Score engine + update triggers | 1w | Backend | Mắt 4 |
| Readiness UI (progress + trend + Hồ sơ HT widget) | 1w | FE | Mắt 4 |
| Accountability push (morning + evening + miss + weekly) | 1w | Backend | Mắt 3 |
| Sprint Paywall + payment integration | 1w | FE + Backend | — |
| Entry points (Home banner, Hồ sơ HT card, post-test CTA) | 1w | FE | — |
| SRS warm-up cơ bản (PracticeWrongDB → scheduling) | 1w | Backend | Mắt 3 |
| Re-planning logic (miss days, ahead of schedule) | 1w | Backend | Mắt 3 |
| Event tracking Sprint-specific | 1w | PM + Backend | — |

**Total**: ~8–10 tuần (Phase 0 + 1). Ship target: **T10/2026** → kịp Sprint window cho kỳ thi T12 (30 ngày trước = bắt đầu ~6/11).

---

## 10. Rủi ro

| Rủi ro | Impact | Giảm thiểu |
|---|---|---|
| **ROI Score không chính xác** (improvability rule-based sai) | Prescription sai → user mất tin | v1 = rule-based + disclaimer. Calibrate từ data Sprint kỳ 1. Nếu ROI #1 thực tế không tăng nhiều nhất → adjust weights |
| **Question bank chưa tag đủ** sub-skill + frequency | ROI Score thiếu data | Tag N2 trước (40% users), mở rộng N1/N3 sau |
| **Daily Brief completion drop** (user bỏ sau tuần 1) | Mắt 3 không hoạt động → cả vòng hở | Accountability push (AI Tracker). Re-planning khi miss. Session ngắn (15–30'). Data sẽ cho thấy drop-off point chính xác → fix |
| **Dev resource conflict** với WS1/WS2 H2 | Ship trễ → miss kỳ T12 | Sprint tận dụng 70%+ hạ tầng hiện có. Sprint = implementation vehicle cho WS1 retention components |
| **Cannibalize subscription** | Revenue giảm | Sprint = one-time add-on mùa thi, sub = quanh năm. Monitor Sprint buyer churn sub |
| **WS0 Foundation chưa xong** (iOS Analytics) | Không đo được Sprint impact | WS0 phải xong T7–T8 (đã lên plan). Sprint ship T10 = buffer 2–3 tháng |

---

## 11. Alignment chiến lược

| Trục | v1 Sprint (4 mắt) đóng góp |
|---|---|
| **Trục 0: Retention** | Daily Brief = prototype Daily Mission. Sprint cohort D30 ≥25% (vs 1,84% app). Nếu chứng minh → tách mechanic thành standalone |
| **Trục 1: Confidence Layer** | 4 mắt = Confidence Layer MVP: Gap → Prescription → Daily → Readiness. White space toàn ngành |
| **Cash Cow Protect** | $34K–142K/năm add-on. Đúng mùa T10–T11 peak |
| **KR-G: Hồ sơ HT served rate** | Sprint bắt buộc dùng Score Prediction → served rate 1,7% → ≥15% |
| **Học+Luyện JLPT** | Sprint KHÔNG phải Học+Luyện (Sprint = exam prep, chờ HSK Gate 1a). Nhưng Sprint data = input tốt cho Học+Luyện spec sau |

---

## Phụ lục

### A. Benchmark Riki — 7 nguyên tắc đầy đủ

*(Giữ lại cho reference, không phải scope v1)*

| # | Nguyên tắc Riki | v1 áp dụng? | Khi nào |
|---|---|---|---|
| 1 | 3 giai đoạn sư phạm (Junbi→Taisaku→Luyện đề) | ❌ | v2 |
| 2 | "Học 1 ôn 5" (5-touch) | Partial (SRS cơ bản) | v2 full |
| 3 | "6 kèm 1" | Partial (Coach + Tracker) | v2 full 6 vai |
| 4 | Cam kết đỗ (Pass Guarantee) | ❌ | v2 (sau calibration) |
| 5 | "50 ngày tăng 20 điểm" — cam kết bằng số | ✅ (ROI estimate + Readiness) | v1 |
| 6 | Chiến thuật thi + trúng tủ | ❌ | v2 |
| 7 | Target tiers (đỗ sát nút / đỗ chắc / đỗ cao) | ❌ (v1 = 1 plan per user) | v3 |

### B. Liên kết nội bộ

- [[2026-09-prd-lo-luyen-ai-tutor]] — PRD chi tiết (cần cập nhật theo v3 concept)
- [[2026-09-jlpt-jtbd-timing-package-opportunities]] — Gói 3: Final Sprint
- [[STRATEGY_4M_2026-2028]] — Chiến lược tổng thể
- [[2026-H2-JLPT-product-roadmap]] — Roadmap H2
- [[jlpt-overview]] — Product overview
- [[jlpt-irt-knowledge]] — IRT & Score Prediction technical doc
- [[learning-cycle-analysis-v2-converted]] — 4-Layer Benchmark, JTBD, Journey Map
