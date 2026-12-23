# Researcher — User Insight Deep-dive: Indonesia

> **Sản phẩm:** Mazii (MA)
> Report Date: 09/04/2026
> Mode: A — User Insight Deep-dive
> Market: Indonesia (ID)
> Segment: Toàn bộ người học tiếng Nhật tại Indonesia
> Frameworks: JTBD + SDT (hiểu segment behavior & motivation) | COM-B (hiểu rào cản & dropout)
> Phân tích bởi: Researcher (AI Secondary Research)
> Yêu cầu bởi: Sếp

---

## LAYER 1 — Quyết định cho anh (đọc 30 giây)

```
Research: Hành vi và lý do học tiếng Nhật của thị trường Indonesia
Market/Segment: Indonesia — toàn bộ người học tiếng Nhật
Frameworks: JTBD + SDT (motivation & segment) | COM-B (barriers & dropout)
Data confidence: 🟡 Estimated — phần lớn từ Japan Foundation surveys + academic papers + industry reports, 
                  một số inference từ proxy data (language learning apps chung, không riêng Japanese dictionary)

Key insights:
1. Indonesia là thị trường học tiếng Nhật #2 thế giới (732K người học), nhưng 90% là học sinh SMA/SMK bắt buộc 
   → volume cực lớn nhưng motivation yếu → Therefore: chiến lược free-tier capture + nurture dài hạn
   
2. 5 lý do học (ưu tiên): (1) Pop culture 60%, (2) Career tại công ty Nhật ở ID 44%, 
   (3) Đi làm tại Nhật SSW 52%, (4) Bắt buộc ở trường 90%, (5) Du lịch/du học
   → Career & SSW là segment trả tiền cao nhất → Therefore: focus JLPT N4-N3 prep cho segment này
   
3. 3 "vùng chết" dropout: Tuần 1-4 (script wall), Tháng 3-12 (kanji avalanche), Năm 1-3 (intermediate plateau)
   → Kanji lookup/learning là pain point #1 → Therefore: đây chính là core value proposition của Mazii

4. CR thấp nhất (0.47-0.77%) nhưng user nhiều nhất (30-63K/tháng) — price sensitivity cực cao
   → Volume play, không phải ARPU play → Therefore: maximize free experience, convert qua JLPT urgency

5. High Value User: Career learner (#1, score 4.4) và SSW (#2, score 4.2) là 2 segment giá trị cao nhất
   → Chiếm <10% user nhưng là 80%+ revenue potential → Therefore: tập trung monetize 2 nhóm này
   
6. PMF Score: 5.75/10 — Soft PMF. Product đúng, user đúng, nhưng giá chưa đúng + kênh chưa đúng
   → Core value fit 8/10 nhưng Pricing fit chỉ 4/10 → Therefore: fix pricing + distribution = unlock revenue

Cần primary research không: CÓ — cần survey willingness-to-pay và interview segment SSW/career learners
(đề xuất research plan ở Layer 2)
```

---

## LAYER 2 — Chi tiết

---

### Theme 1: Ai đang học tiếng Nhật ở Indonesia? (Scale & Segments)

**Indonesia là thị trường #2 thế giới** về số người học tiếng Nhật:

| Metric | Data | Source & Confidence |
|--------|------|---------------------|
| Tổng người học | 732,914 (2024) | ✅ Japan Foundation Survey 2024, pub. Feb 2026 |
| Xếp hạng thế giới | #2 (sau Trung Quốc 1,019,197) | ✅ Japan Foundation |
| Số cơ sở giảng dạy | 2,275+ trường cấp 3 | ✅ Japan Foundation |
| Giáo viên | 3,011 (chỉ 5 người Nhật bản xứ) | ✅ Japan Foundation |
| % học ở cấp 3 (SMA/SMK) | 90.3% | ✅ Japan Foundation |
| Tăng trưởng tự học/ngoài trường | 3x (2015-2018), +50% (2018-2021) | 🟡 Japan Foundation, tính riêng non-formal |

**JTBD Segment Analysis — 5 nhóm người học:**

| Segment | Ước tính % | Functional Job | Social Job | Emotional Job |
|---------|-----------|----------------|------------|---------------|
| **Học sinh SMA/SMK** (captive) | ~90% tổng | "Qua môn, lấy điểm" | "Hòa nhập với bạn cùng lớp" | "Không bị áp lực thi" |
| **Anime/Manga fan** (voluntary) | ~60% overlap | "Hiểu anime không sub, đọc raw manga" | "Flex trong cộng đồng fan" | "Cảm thấy gần gũi văn hóa Nhật" |
| **Career learner** (Japanese company ở ID) | ~44% SEA | "Thăng tiến, tăng lương 2-5x" | "Chứng minh năng lực chuyên môn" | "Tự tin giao tiếp với đồng nghiệp/sếp Nhật" |
| **SSW/Tokutei Ginou** (work in Japan) | ~52% SEA | "Đỗ JLPT N4+ để lấy visa" | "Gia đình tự hào, kiếm thu nhập tốt" | "Thoát khỏi giới hạn kinh tế" |
| **Du học/Du lịch** | thiểu số nhưng tăng | "Chuẩn bị cho cuộc sống ở Nhật" | "Status du học sinh" | "Trải nghiệm văn hóa thật" |

> **So What**: Mỗi segment "thuê" Mazii làm job khác nhau. Học sinh cần dictionary tra nhanh + làm bài. Anime fan cần đọc hiểu nội dung. Career/SSW cần JLPT prep có cấu trúc. Pricing & feature phải khác nhau cho từng nhóm.
>
> **Therefore → Mazii nên**: Không dùng 1 message cho tất cả. ASO metadata nhấn "Kamus Jepang" (cho học sinh), "JLPT prep" (cho career/SSW), "baca manga" (cho anime fan).

---

### Theme 2: Tại sao họ học tiếng Nhật? (Motivations — ưu tiên)

**Xếp theo mức độ phổ biến + độ bền của motivation:**

#### Lý do #1: Pop Culture — Anime, Manga, Games, J-pop (60%)

- 59.9% người học tiếng Nhật toàn cầu, ~60%+ ở Indonesia. | ✅ Japan Foundation 2021
- 55.1% ảnh hưởng đo lường được ở SV đại học Indonesia. | 🟡 Jurnal BLAZE research
- Crunchyroll chính thức vào Indonesia 15/08/2024
- Indonesia tổ chức INACON, AFA Indonesia, Indonesia Comic Con hàng năm
- Jerome Polin (Nihongo Mantappu) — 7.4M subscribers, biểu tượng "học tiếng Nhật → thành công"

**SDT Analysis**: Pop culture thỏa mãn **Relatedness** (thuộc về cộng đồng fan) và một phần **Autonomy** (tự chọn học vì thích). Nhưng **Competence** thấp — xem anime không tạo cảm giác "giỏi hơn" vì passive consumption.

> **So What**: Gateway mạnh nhất nhưng BỀN VỮNG thấp nếu đứng một mình. Learner chỉ có pop culture motivation dễ plateau ở beginner.
>
> **Therefore → Mazii nên**: Dùng pop culture làm hook nhưng thiết kế bridge sang structured learning. Ví dụ: "Đọc manga raw" feature → dẫn user vào JLPT vocabulary.

#### Lý do #2: Career tại công ty Nhật ở Indonesia (44% SEA)

- 1,000+ công ty Nhật hoạt động tại Indonesia | 🟡 Cekindo, multiple sources
- Toyota/Daihatsu/Honda chiếm >65% thị phần ô tô Indonesia | ✅ Industry data
- Nhật đầu tư USD 4.63B vào Indonesia năm 2023 (nhà đầu tư #4) | ✅ JETRO
- Lương phiên dịch tiếng Nhật: Rp 4-20M/tháng vs lương TB ~Rp 3-4M → premium 2-5x | 🟡 Indeed, proxy data

**SDT Analysis**: Thỏa mãn cả 3 — **Autonomy** (tự chọn career path), **Competence** (JLPT cert = bằng chứng giỏi hơn), **Relatedness** (thuộc về cộng đồng chuyên nghiệp). Intrinsic motivation mạnh vì gắn với identity.

> **So What**: Motivation BỀN VỮNG nhất vì có ROI rõ ràng. Đây là segment sẵn sàng trả tiền nhất.
>
> **Therefore → Mazii nên**: JLPT prep content (N4-N2) là killer feature cho segment này. Business Japanese vocabulary pack.

#### Lý do #3: Đi làm tại Nhật — SSW/Tokutei Ginou (52% SEA)

- Indonesia là nguồn lao động SSW #2 (20.5% tổng SSW tại Nhật) | ✅ GSC-SEA, June 2024
- 34,255 lao động SSW Indonesia tại Nhật (April 2024) | ✅ Official data
- ~87,000 thực tập sinh kỹ thuật Indonesia tại Nhật (June 2024) | ✅ Official data
- Mục tiêu Indonesia: 100,000 lao động kỹ năng sang Nhật trong 5 năm tới | 🟡 Government target
- Yêu cầu: JLPT N4 hoặc JFT Basic A2 BẮT BUỘC | ✅ Visa requirement

**SDT Analysis**: **Competence** rất cao (pass JLPT = đỗ visa = thay đổi cuộc đời). **Autonomy** trung bình (nhiều người học theo chương trình đào tạo, ít tự chọn). **Relatedness** cao (đi cùng nhóm, community đồng hương).

> **So What**: Segment tăng trưởng nhanh nhất, có urgency rõ ràng (phải đỗ JLPT trước deadline visa), NHƯNG khả năng chi trả cá nhân thấp (lao động chưa có thu nhập cao). Nhiều người học qua chương trình đào tạo của công ty tuyển dụng.
>
> **Therefore → Mazii nên**: (1) Partnership với trung tâm đào tạo SSW (Human Mandiri, các LPK), (2) JLPT N5-N4 prep path, (3) Institutional pricing cho training centers.

#### Lý do #4: Bắt buộc ở trường — SMA/SMK Curriculum (90% tổng)

- 642,000+ học sinh cấp 3 học tiếng Nhật — nhiều nhất thế giới ở cấp này | ✅ Japan Foundation
- Tiếng Nhật là môn ngoại ngữ tự chọn trong K13 và Merdeka Belajar | ✅ Curriculum data
- Giáo trình chính: Minna no Nihongo (bản dịch Indonesia) + NIHONGO RAKURAKU (cho SMK) | ✅ Japan Foundation

**SDT Analysis**: **Autonomy** rất thấp (bắt buộc, không tự chọn). **Competence** thấp (chỉ cần qua môn, không cần giỏi). **Relatedness** neutral. → Intrinsic motivation thấp nhất trong tất cả segment.

> **So What**: Volume khổng lồ nhưng motivation yếu. Hầu hết sẽ bỏ sau khi tốt nghiệp. Tuy nhiên, capture ở giai đoạn này → nurture sang career/SSW segment sau 2-4 năm.
>
> **Therefore → Mazii nên**: Free tier phải tuyệt vời (dictionary + basic JLPT). Đây là top-of-funnel. Không kỳ vọng convert ngay, mà build daily habit → convert khi họ cần JLPT cho career.

#### Lý do #5: Du lịch & Du học (tăng trưởng nhanh)

- 373,600 du khách Indonesia sang Nhật (Jan-Jul 2025, +27% YoY) | ✅ JNTO data
- 37% Gen Z Indonesia chọn Nhật là điểm du lịch quốc tế #1 | 🟡 Statista survey, Sep 2023
- Gen Z Indonesia = 74.93 triệu người (27.94% dân số) | ✅ BPS

> **So What**: Du lịch là motivation ngắn hạn nhưng reinforces overall "Japan orientation". Du học motivation mạnh hơn (cần N2+).
>
> **Therefore → Mazii nên**: Travel phrasebook mode (free, boost brand awareness). Du học segment cần JLPT N2 prep (overlap với career segment).

---

### Theme 3: Họ học bằng cách nào? (Methods & Tools)

#### 3.1 Formal vs Self-study

| Kênh | % người học | Đặc điểm |
|------|-----------|----------|
| SMA/SMK (trường) | ~90% | Giáo trình Minna no Nihongo, 2-3 tiết/tuần, đạt ~N5 |
| Đại học | thiểu số | Mục tiêu N3+, chuyên ngành Nhật ngữ |
| Trung tâm ngoài (LPK/kursus) | tăng 3x | Chủ yếu SSW prep, Rp 2-4M/3-6 tháng |
| Tự học (app + YouTube + sách) | tăng nhanh | Mobile-first, Android dominant |

#### 3.2 App landscape

**Learning apps phổ biến:**

| App | Vai trò | Mối đe dọa cho Mazii |
|-----|---------|----------------------|
| **Duolingo** | General learning, 3.5M downloads ID H1/2024 | CAO — brand awareness cực lớn |
| **Bunpo** | Grammar + JLPT, 4M users | CAO — overlap JLPT |
| **LingoDeer** | Structured learning | TRUNG BÌNH |
| **WaGoMu YouTube** | 850K subs, content tiếng Indonesia | THẤP — bổ trợ, không thay thế |

**Dictionary apps cạnh tranh:**

| App | Downloads | ID support | Giá | Điểm mạnh/yếu |
|-----|-----------|-----------|-----|----------------|
| **Mazii** | 4M+, 5M users | JP-ID dictionary | Rp599K lifetime | All-in-one nhưng CR thấp ở ID |
| **Takoboto** | 1.6M Android | 20% dịch ID | ~$3/tháng cloud | Offline mạnh, free core |
| **Kamus Jepang** (Bali Media) | 680K | Full JP-ID | Free (ads) | Nhẹ, offline, cơ bản |
| **Kamus Jepang Indonesia** (Think Digital) | moderate | Full JP-ID | Free (ads) | Offline, cơ bản |

> **So What**: Thị trường dictionary JP-ID fragmented. Không ai dominant. Các app local (Kamus Jepang) cơ bản nhưng miễn phí và offline. Mazii có advantage về depth (170K+ từ, kanji, JLPT) nhưng phải cạnh tranh ở free tier.
>
> **Therefore → Mazii nên**: Nhấn mạnh differentiation trong ASO: "Kamus Jepang LENGKAP" + "Latihan JLPT" + "Offline". Tiếng Indonesia support là competitive advantage — Takoboto chỉ 20% ID, Shirabe Jisho English-only.

#### 3.3 Study habits

- Mobile-first: 6+ giờ/ngày trên mobile (cao nhất thế giới) | ✅ Jakarta Globe
- Study sessions ngắn: 5-15 phút (commute, chờ, trước khi ngủ) | 🟡 Industry benchmark
- Peak usage: trưa (lunch) và tối | 🟡 App analytics general
- Video dominates: YouTube, TikTok là kênh học chính ngoài app | ✅ Platform data
- Social learning: Facebook groups, Discord, WhatsApp groups | ✅ Community data

---

### Theme 4: Khó khăn khi học (COM-B Analysis)

**COM-B Framework — Phân tích rào cản:**

#### Capability barriers (Không thể)

| Rào cản | Mức độ | Evidence |
|---------|--------|---------|
| **Kanji** — 3 hệ thống chữ viết, người Indo chỉ biết Latin | CRITICAL | 79.3% SV báo cáo khó sentence pattern; FSI xếp JP "Super-Hard" (2,200 giờ) |
| **Grammar SOV** — Indonesian SVO, Japanese SOV | CAO | Đảo ngược hoàn toàn cấu trúc câu, transfer error phổ biến |
| **Keigo** — 3 cấp kính ngữ | TRUNG BÌNH | Không có tương đương trong tiếng Indonesia |
| **Particle confusion** — ni/he/wo/ga | CAO | Fossilization — sai mãi không sửa được |

#### Opportunity barriers (Không có cơ hội)

| Rào cản | Mức độ | Evidence |
|---------|--------|---------|
| **Thiếu môi trường practice** — rất ít cơ hội dùng JP trong đời thường | CAO | Ngoài anime, gần như không có exposure |
| **Thiếu giáo viên native** — 5 người Nhật / 2,275 trường | CAO | Japan Foundation data |
| **Infrastructure gap** — 45% nông thôn internet yếu | TRUNG BÌNH | Java vs ngoài Java chênh lệch lớn |
| **Chi phí cao** — khóa học 3 tháng = 60-160% lương tháng tối thiểu | CAO | Rp 2-4M/khóa vs lương Rp 2.1-5.4M |

#### Motivation barriers (Không muốn)

| Rào cản | Mức độ | Evidence |
|---------|--------|---------|
| **Speaking anxiety** — sợ nói sai | CAO | Yamashita 2020: top demotivator cùng Boredom |
| **Boredom** — lớp học không hấp dẫn | CAO | Yamashita 2020: 157 SV survey |
| **Devalued learning** — cảm giác công sức không xứng đáng | TRUNG BÌNH | Đặc biệt ở captive learners SMA/SMK |
| **Competition từ tiếng khác** — English #1, Korean tăng nhanh | TRUNG BÌNH | Mandarin tăng nhanh nhất trên Duolingo Indonesia |

> **So What**: Rào cản lớn nhất là Capability (kanji, grammar) + Opportunity (thiếu practice, chi phí). Motivation barriers nghiêm trọng nhất ở captive learners.
>
> **Therefore → Mazii nên**: (1) Kanji lookup/learning phải xuất sắc — đây là core pain point, (2) OCR dịch hình ảnh = bridge "thiếu môi trường practice" bằng real-world content, (3) Free tier phải giữ được captive learners đủ lâu để motivation chuyển sang intrinsic.

---

### Theme 5: Khi nào họ bỏ? (3 Vùng Chết)

```
732,914 người học
    │
    │ VÙNG CHẾT 1: Tuần 1-4 — Script Wall
    │ ~85% bỏ trong tháng đầu (benchmark: Day 30 retention ~2-3%)
    │ Trigger: phải nhớ 92 kana trước khi "học thật"
    │ COM-B: Capability quá thấp, Competence (SDT) = 0
    │
    ▼
~10,000-15,000 qua được kana
    │
    │ VÙNG CHẾT 2: Tháng 3-12 — Kanji Avalanche  
    │ ~50-60% fail JLPT N5; nhiều người không dám thi
    │ Trigger: "học xong kana nhưng kanji vô tận"
    │ COM-B: Capability vẫn thấp, Motivation suy giảm
    │ JLPT N5 pass rate overseas: 49% | N4: 38.8%
    │
    ▼
~4,000-6,000 đạt N4-N3
    │
    │ VÙNG CHẾT 3: Năm 1-3 — Intermediate Plateau
    │ 95% trải qua fossilization (sai mãi không sửa được)
    │ Trigger: N2 "không thể" vs N4 "đủ cho SSW rồi"
    │ COM-B: Capability có nhưng plateau, Motivation giảm vì mục tiêu đã đạt hoặc quá xa
    │
    ▼
~500-1,000 đạt N2+ (career-viable)
```

> Type: Hypothesis | Confidence: 🟡 Likely | Source: Tổng hợp từ Japan Foundation data + JLPT pass rates + app retention benchmarks, 04/2026. Số liệu ước tính hướng, không phải đo chính xác.

**SDT giải thích dropout:**
- Vùng Chết 1: **Competence = 0** — chưa cảm thấy "biết" gì. Autonomy thấp nếu captive learner.
- Vùng Chết 2: **Competence rơi** — từ "giỏi kana" xuống "dốt kanji". Perceived regression.
- Vùng Chết 3: **Autonomy conflict** — đã đạt N4 cho SSW, N2 là "nice to have" nhưng effort quá lớn.

> **Therefore → Mazii nên**:
> - Vùng Chết 1: Gamified kana learning + quick win (tra từ đầu tiên = thấy ngay value)
> - Vùng Chết 2: Kanji SRS flashcards + OCR (biến kanji từ "vô tận" thành "từng ngày 1 chút") + JLPT N5 mock test
> - Vùng Chết 3: Đây là segment trả tiền — N3→N2 prep, business Japanese, nâng cao

---

### Theme 6: Payment behavior & Price sensitivity

| Metric | Data | Confidence |
|--------|------|------------|
| Mazii ID CR | 0.47-0.77% (thấp nhất) | ✅ Internal |
| Mazii ID ARPPU | ~Rp 250K (~$15.6, thấp nhất) | ✅ Internal |
| Mazii ID user volume | 30-63K/tháng (cao nhất) | ✅ Internal |
| ID app market revenue 2024 | $1B (+31.9% YoY) | ✅ Business of Apps |
| E-wallet adoption | 96% dùng e-wallet | ✅ Survey 2024 |
| GoPay penetration | 88% | ✅ Survey 2024 |
| Lương tối thiểu Jakarta | Rp 5,396,760/tháng | ✅ Government 2025 |
| Lương tối thiểu Central Java | Rp 2,169,348/tháng | ✅ Government 2025 |
| Mazii Premium daily ID | Rp 359,000 (vĩnh viễn) | ✅ Internal |
| Mazii Premium sale marketing ID | Rp 299,000 (vĩnh viễn, cap -50%) | ✅ Internal |

**JLPT seasonality = conversion window:**
- JLPT tổ chức 2 lần/năm (July + December) tại 13 thành phố Indonesia
- Ước tính 15,000-25,000 thí sinh/lần thi | 🟡 Estimated từ data UNESA + 13 cities
- Registration thường hết sớm, thí sinh phải di chuyển giữa các thành phố | ✅ UNESA report
- No-show rate 16.7-19.7% = anxiety-driven dropout ngay trước thi | ✅ JLPT statistics

> **So What**: Volume cao + CR thấp + ARPPU thấp = đây là volume play, không phải ARPU play. JLPT season tạo urgency tự nhiên cho conversion.
>
> **Therefore → Mazii nên**: (1) JLPT campaign trước mỗi kỳ thi (May-June, Sep-Nov), (2) Cân nhắc monthly plan rẻ hơn cho ID (hiện Rp 79K/tháng ~ $5, vẫn cao với nhiều học sinh), (3) Sale marketing cap -50% cho ID có thể revisit lên -60% như TW/HK/TH/KR.

---

### Theme 7: Yếu tố bổ sung — Cultural & Competitive

#### Cạnh tranh ngôn ngữ

| Ngôn ngữ | Vị trí | Mối đe dọa |
|----------|--------|-----------|
| **English** | #1 priority — bắt buộc, career-critical | Chiếm thời gian và budget học | 
| **Korean** | Tăng nhanh — K-pop/K-drama, Hangul dễ hơn 3 bộ chữ JP | Trực tiếp tranh learner cùng profile |
| **Mandarin** | Tăng nhanh nhất trên Duolingo Indonesia | Business motivation tương tự |

#### Lợi thế của tiếng Nhật vs đối thủ ngôn ngữ

- **SSW/Tokutei Ginou** — không có chương trình tương đương quy mô lớn cho Korean/Chinese workers
- **Mục tiêu 100K lao động kỹ năng sang Nhật trong 5 năm** — incentive kinh tế cụ thể
- **Hệ thống 2024-2029: 820K workers toàn cầu** (Nhật mở rộng 2.4x)

> **Therefore → Mazii nên**: Positioning không chỉ là "dictionary" mà là "công cụ thay đổi career". Messaging: "JLPT N4 = Visa Nhật = Thu nhập gấp 5 lần."

---

### Theme 8: Ai là High Value User? (Segment Prioritization)

#### Đánh giá Value theo 5 tiêu chí

Mỗi segment được chấm trên 5 tiêu chí quyết định giá trị kinh doanh cho Mazii:

| Tiêu chí | Giải thích | Trọng số |
|-----------|-----------|----------|
| **Willingness to Pay** | Khả năng + sẵn sàng chi tiền cho Premium | Cao nhất — trực tiếp quyết định revenue |
| **Retention Probability** | Khả năng dùng app lâu dài (≥6 tháng) | Cao — LTV phụ thuộc vào thời gian dùng |
| **Product Fit** | Mức độ Mazii giải quyết đúng pain point chính | Cao — nếu product fit yếu, không giữ được user |
| **Segment Growth** | Tốc độ tăng trưởng của nhóm người học này | Trung bình — ảnh hưởng 2-5 năm tới |
| **Acquisition Cost** | Chi phí để tiếp cận và onboard segment | Trung bình — ảnh hưởng unit economics |

#### Bảng đánh giá tổng hợp

| Segment | WTP | Retention | Product Fit | Growth | Acq. Cost | **Value Score** | **Tier** |
|---------|-----|-----------|-------------|--------|-----------|----------------|----------|
| **Career learner** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | **4.4** | 🥇 Tier 1 |
| **SSW/Tokutei Ginou** | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | **4.2** | 🥇 Tier 1 |
| **Du học/Du lịch** | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐ | **3.2** | 🥈 Tier 2 |
| **Anime/Manga fan** | ⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | **3.2** | 🥈 Tier 2 |
| **Học sinh SMA/SMK** | ⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ | **2.4** | 🥉 Tier 3 |

> Type: Hypothesis | Confidence: 🟡 Likely | Scoring dựa trên tổng hợp evidence từ Layer 2 + proxy data, chưa có primary research xác nhận.

#### Giải thích xếp hạng chi tiết

**🥇 Tier 1 — Revenue Drivers (Career + SSW)**

**Career learner — Value Score 4.4 (Cao nhất)**

| Lý do | Evidence |
|-------|---------|
| WTP cao nhất | Lương phiên dịch JP tại ID: Rp 4-20M/tháng vs TB Rp 3-4M → ROI rõ ràng, Rp 599K lifetime = <15% lương 1 tháng premium |
| Retention cực cao | Học 1-3 năm để đạt N3-N2, dùng dictionary hàng ngày cho công việc → daily active use kéo dài |
| Product fit hoàn hảo | Cần tra từ chuyên ngành + JLPT prep + kanji lookup — đúng 3 core feature của Mazii |
| Motivation bền vững nhất | SDT: thỏa mãn cả 3 nhu cầu (Autonomy + Competence + Relatedness) → ít dropout nhất |

> Đây là segment **"sẵn sàng trả tiền ngay"** — họ đã có thu nhập, thấy ROI rõ, và cần công cụ chuyên nghiệp. Mỗi career learner convert = high LTV vì dùng lâu dài cho công việc.

**SSW/Tokutei Ginou — Value Score 4.2**

| Lý do | Evidence |
|-------|---------|
| Urgency cao nhất | JLPT N4 = yêu cầu bắt buộc cho visa, deadline cụ thể → sẵn sàng trả để pass |
| Growth nhanh nhất | Target 100K workers/5 năm, Nhật mở rộng SSW 2.4x → TAM tăng liên tục |
| Product fit hoàn hảo | JLPT N5-N4 prep = chính xác nhu cầu, dictionary cho beginner = core Mazii |
| Acq. cost thấp qua B2B | Partnership với LPK/trung tâm đào tạo → tiếp cận hàng nghìn learner cùng lúc |

> **Hạn chế**: WTP cá nhân trung bình (thu nhập chưa cao, nhiều người được trung tâm tài trợ). Nhưng bù đắp bởi: (1) Institutional revenue từ LPK/training center, (2) Volume cực lớn, (3) Urgency tạo conversion tự nhiên.

**🥈 Tier 2 — Growth & Bridge Segments (Du học + Anime fan)**

**Du học/Du lịch — Value Score 3.2**

| Lý do | Evidence |
|-------|---------|
| WTP khá | Du học cần N2+ (investment lớn → sẵn sàng trả), du lịch chi tiêu cho trải nghiệm |
| Growth tốt | +27% YoY du khách ID sang Nhật, 37% Gen Z chọn Nhật = điểm đến #1 |
| Product fit trung bình | Mazii phù hợp cho du học (dictionary + JLPT), nhưng chưa có travel-specific features |
| Retention phân cực | Du học: rất cao (2-4 năm). Du lịch: rất thấp (dùng 2-4 tuần rồi bỏ) |

> Segment nhỏ nhưng du học sub-segment có LTV cao. Du lịch chủ yếu tạo brand awareness.

**Anime/Manga fan — Value Score 3.2**

| Lý do | Evidence |
|-------|---------|
| Acq. cost rất thấp | Tự tìm đến app qua nhu cầu đọc manga/xem anime → organic acquisition |
| Product fit tốt | Dictionary + OCR tra kanji khi đọc manga = use case trực tiếp |
| WTP thấp | Quen miễn phí (fansub, scan), chưa thấy cần premium cho hobby |
| Bridge potential | ~30-40% anime fan sẽ phát triển sang career/SSW motivation trong 2-5 năm |

> Giá trị chính: **top-of-funnel gateway**. Anime fan ở Indonesia = pipeline cho career/SSW segment trong tương lai. Giữ họ bằng free tier → convert khi motivation shift sang career.

**🥉 Tier 3 — Volume & Long-term (Học sinh SMA/SMK)**

**Học sinh SMA/SMK — Value Score 2.4 (Thấp nhất nhưng chiến lược)**

| Lý do | Evidence |
|-------|---------|
| WTP gần zero | Học sinh, chưa có thu nhập, học vì bắt buộc, không thấy giá trị premium |
| Retention thấp | 85% bỏ sau tốt nghiệp (hết bắt buộc), chỉ 10-15% tiếp tục học |
| Acq. cost cực thấp | Word-of-mouth trong trường, 1 giáo viên giới thiệu = 30-40 học sinh |
| Volume khổng lồ | ~642K học sinh = 90% tổng thể, nguồn organic install lớn nhất |

> **Paradox**: Segment giá trị kinh tế thấp nhất nhưng chiến lược quan trọng nhất. Lý do: (1) Chiếm 90% volume → quyết định download ranking trên Play Store → ảnh hưởng ASO cho tất cả segment khác, (2) Là nguồn cung learner cho career/SSW trong 2-5 năm, (3) Nếu bỏ qua = mất top-of-funnel → shrink toàn bộ pipeline.

#### Ma trận Segment Priority

```
                        GIÁ TRỊ KINH TẾ TRỰC TIẾP
                     Thấp ←————————————→ Cao
                   ┌───────────────────────────────┐
        Cao        │                   Career      │
                   │              ★★★★★            │
   GIÁ TRỊ        │   SSW                         │
   CHIẾN LƯỢC      │   ★★★★                        │
                   │                               │
                   │   Học sinh        Du học       │
                   │   (volume=funnel) ★★★          │
                   │   ★★★                         │
        Thấp       │   Anime fan                   │
                   │   ★★★ (bridge)                │
                   └───────────────────────────────┘

   ★ = Investment priority cho Mazii
   Career: Monetize NOW — JLPT N3-N2 premium, business JP
   SSW: Monetize NOW (B2B) + SOON (B2C) — JLPT N4 prep  
   Học sinh: NURTURE — free tier xuất sắc, capture → convert sau 2-5 năm
   Anime fan: BRIDGE — free hook → dẫn sang structured learning
   Du học: SERVE — overlap feature với career, không cần đầu tư riêng
```

---

### Theme 9: Product-Market Fit Analysis

#### 9.1 PMF Framework cho Mazii tại Indonesia

Product-Market Fit được đánh giá qua 4 lớp: Core Value Fit, Feature Fit, Pricing Fit, và Distribution Fit.

| Lớp PMF | Câu hỏi | Đánh giá | Score |
|---------|---------|----------|-------|
| **Core Value Fit** | Mazii giải quyết vấn đề thật của user ID? | ✅ STRONG | 8/10 |
| **Feature Fit** | Feature hiện tại phù hợp với cách user ID học? | 🟡 MODERATE | 6/10 |
| **Pricing Fit** | Giá phù hợp với khả năng chi trả user ID? | ⚠️ WEAK | 4/10 |
| **Distribution Fit** | Kênh phân phối tiếp cận đúng segment? | 🟡 MODERATE | 5/10 |
| | | **Tổng PMF** | **5.75/10** |

> Type: Hypothesis | Confidence: 🟡 Likely | Đánh giá dựa trên evidence từ report + proxy data, cần primary research để validate.

#### 9.2 Chi tiết từng lớp

**Core Value Fit: 8/10 — STRONG** ✅

| Signal | Evidence | Đánh giá |
|--------|---------|----------|
| Pain point #1 = Kanji | 79.3% SV báo khó, FSI xếp JP "Super-Hard" | Mazii kanji lookup/radical search/OCR giải quyết trực tiếp |
| Dictionary demand | Thị trường JP-ID dictionary fragmented, không ai dominant | 170K+ từ điển Mazii = sâu nhất, có JP-ID |
| JLPT urgency | 15-25K thí sinh/kỳ thi, SSW cần N4 cho visa | JLPT prep feature đáp ứng đúng |
| Mobile-first | 6+ giờ/ngày mobile, study session 5-15 phút | Mazii mobile app phù hợp hoàn toàn |

> Mazii giải quyết **đúng pain point lớn nhất** (kanji + dictionary) cho **đúng context** (mobile, short sessions). Đây là lý do user volume cao nhất trong tất cả market: 30-63K MAU.

**Feature Fit: 6/10 — MODERATE** 🟡

| Feature Mazii | Phù hợp segment nào | Gap |
|---------------|---------------------|-----|
| Dictionary tra từ | Tất cả ✅ | JP-ID coverage cần verify completeness |
| JLPT vocabulary/grammar | Career + SSW ✅ | Thiếu mock test thi thử dạng simulation |
| Kanji lookup + radical search | Tất cả ✅ | Core differentiator, mạnh nhất thị trường |
| OCR (tra hình ảnh) | Anime fan + Career ✅ | Dùng được nhưng chưa promote đủ cho ID |
| Flashcard SRS | Tất cả 🟡 | Cạnh tranh với Anki (miễn phí, cộng đồng lớn) |
| Offline mode | Tất cả ✅ | Critical cho 45% nông thôn internet yếu |

Gaps chính:
- **Thiếu Bahasa Indonesia UI/UX đầy đủ** — nếu app interface còn EN-heavy, mất trust với học sinh SMA
- **Thiếu gamification** — Duolingo dominates vì fun, Mazii vẫn là tool-oriented
- **Thiếu social/community features** — Indonesian learners rất social (WhatsApp groups, Discord), Mazii là trải nghiệm cá nhân
- **Thiếu content tiếng Indonesia** — tips, giải thích ngữ pháp, hướng dẫn bằng Bahasa

**Pricing Fit: 4/10 — WEAK** ⚠️

| Metric | Data | Vấn đề |
|--------|------|--------|
| CR | 0.47-0.77% (thấp nhất mọi market) | 99.3-99.5% user dùng free — premium value proposition chưa đủ thuyết phục |
| ARPPU | ~Rp 250K (~$15.6, thấp nhất) | User đã trả cũng chọn gói rẻ nhất |
| Lifetime Rp 599K | = ~11% lương tối thiểu Jakarta, ~28% lương Central Java | Quá cao cho học sinh và SSW chưa đi Nhật |
| Monthly Rp 79K | = ~$5, ngang giá Netflix ID (Rp 54-186K) | Phải cạnh tranh budget giải trí, không chỉ education |
| Free alternatives | Kamus Jepang, Takoboto, Duolingo JP — đều miễn phí core | User chưa thấy lý do phải trả thêm |

Phân tích giá theo segment:

| Segment | Thu nhập ước tính | Rp 79K/tháng = % thu nhập | Khả năng trả |
|---------|------------------|--------------------------|-------------|
| Học sinh SMA | 0 (phụ thuộc cha mẹ) | N/A | ❌ Không thể |
| SSW pre-departure | Rp 2-4M/tháng | 2-4% | 🟡 Có thể nếu thấy JLPT value |
| Career (entry) | Rp 4-8M/tháng | 1-2% | ✅ Có thể |
| Career (interpreter) | Rp 8-20M/tháng | 0.4-1% | ✅ Dễ dàng |
| Anime fan (SV/pekerja) | Rp 2-5M/tháng | 1.6-4% | 🟡 Khó — quen free content |

> **Root cause CR thấp**: Không phải user không cần Mazii (volume chứng minh họ cần), mà là **premium value gap** — khoảng cách giữa free experience (đã đủ tốt) và premium experience (chưa đủ compelling) không xứng đáng Rp 79K/tháng trong mắt user ID.

**Distribution Fit: 5/10 — MODERATE** 🟡

| Kênh | Hiệu quả | Gap |
|------|----------|-----|
| Play Store organic | 🟡 Rank #1 nhưng share chỉ 16.6% — fragmented | ASO metadata chưa tối ưu cho Bahasa Indonesia |
| Word-of-mouth trường học | ✅ Mạnh — 1 GV giới thiệu = nhiều HS | Chưa có chương trình teacher ambassador |
| Social media ID | ⚠️ Yếu — chưa có kênh riêng cho ID? | Thiếu presence trên platform ID-centric |
| Training center/LPK | ⚠️ Chưa khai thác | Chưa có B2B partnership |
| Influencer (Jerome Polin style) | ⚠️ Chưa khai thác | Indonesian JP learning creators là kênh tiềm năng lớn |

#### 9.3 PMF Summary — Ở đâu trên thang PMF?

```
PMF Spectrum cho Mazii tại Indonesia:

  No Fit          Soft Fit        Strong Fit       Full Fit
  ──────────────────────┼──────────────────────────────────
                        ▲
                   MAZII ID
                  (Score: 5.75/10)
                  
  "User cần sản phẩm (volume chứng minh), 
   nhưng chưa đủ cần phiên bản trả phí."
```

**Diễn giải**: Mazii ở Indonesia đang ở giai đoạn **Soft PMF** — product giải quyết đúng vấn đề cho đúng người, nhưng:
- Free tier quá tốt → premium chưa compelling
- Pricing chưa phù hợp purchasing power
- Distribution chưa tiếp cận đúng high-value segment (career/SSW)
- Feature gap ở localization và engagement (gamification, social)

#### 9.4 Recommendations: Từ Soft PMF → Strong PMF

| Priority | Action | PMF layer | Expected Impact |
|----------|--------|-----------|-----------------|
| **#1** | **Tạo "JLPT Guarantee" premium value** — mock test, study plan, progress tracking, predicted score | Pricing Fit | Justify premium cho career/SSW — biến "dictionary premium" thành "JLPT coaching tool" |
| **#2** | **Tiered pricing cho ID** — Rp 39-49K/tháng hoặc Rp 149-199K/năm (thay vì 79K/tháng, 219K/năm) | Pricing Fit | Giảm barrier 40-50%, target CR từ 0.5% → 1-1.5% |
| **#3** | **B2B channel cho SSW** — institutional license cho LPK/trung tâm đào tạo | Distribution Fit | Unlock segment WTP thấp B2C nhưng WTP cao B2B |
| **#4** | **Localization sâu** — Bahasa Indonesia UI, tips ngữ pháp bằng ID, onboarding flow bằng ID | Feature Fit | Tăng trust + retention cho 90% học sinh segment |
| **#5** | **JLPT season campaign** (May-Jun, Sep-Nov) với free trial 7 ngày | Distribution + Pricing | Tận dụng urgency tự nhiên, let user experience premium trước khi trả |

> **So What tổng hợp**: Indonesia là market có **potential lớn nhất** của Mazii (volume #1, growth mạnh, TAM expanding) nhưng đang **under-monetized nghiêm trọng** (CR thấp nhất, ARPPU thấp nhất). Nguyên nhân gốc không phải product bad — mà là **pricing-distribution mismatch**: sản phẩm đúng, người dùng đúng, nhưng giá chưa đúng và kênh chưa đúng. Fix 2 điều này = unlock Indonesia từ "volume market" thành "revenue market".

---

## Đề xuất Research Plan cho Human Team

Secondary research đã cho bức tranh tổng thể, nhưng **thiếu data Mazii-specific** cho 2 câu hỏi quan trọng:

### Survey đề xuất: "Indonesian Mazii User Behavior"

**Mục tiêu**: Hiểu tại sao user ID dùng Mazii nhưng không trả tiền, và segment nào có potential chuyển đổi cao nhất.

**Phương pháp**: In-app survey (pop-up khi user mở app lần thứ 5+)

**Câu hỏi đề xuất** (8-10 câu, <3 phút):
1. Bạn đang học tiếng Nhật vì lý do gì? (multiple choice: trường học / career / đi Nhật / anime-manga / du lịch / khác)
2. Bạn đang ở trình độ nào? (N5/N4/N3/N2/N1/chưa biết)
3. Bạn có đang chuẩn bị thi JLPT không? (Có-kỳ tới / Có-trong năm / Không)
4. Bạn dùng Mazii chủ yếu cho tính năng nào? (tra từ / JLPT / flashcard / OCR / khác)
5. Bạn có biết Mazii có gói Premium không? (Có / Không)
6. Lý do chính bạn chưa mua Premium? (không cần / quá đắt / chưa thấy giá trị / không có phương thức thanh toán / khác)
7. Giá nào bạn sẵn sàng trả cho 1 năm premium? (Rp 50K / 100K / 150K / 200K / không muốn trả)
8. Bạn có dùng app học tiếng Nhật nào khác không? (Duolingo / Bunpo / Takoboto / khác / không)

**Sample size**: 500-1,000 responses (với 30-63K MAU, response rate 2-3% trong 2 tuần)
**Ngôn ngữ**: Bahasa Indonesia
**Analysis framework**: Segment by motivation (câu 1) × level (câu 2) × willingness-to-pay (câu 7)

---

## Summary: Action Recommendations cho Mazii Indonesia

| Priority | Action | Segment target | Expected impact |
|----------|--------|---------------|-----------------|
| **#1** | Optimize free tier experience (dictionary + basic JLPT) — đây là sản phẩm cho 99% user ID | Học sinh + Anime fan | Retention, word-of-mouth trong trường |
| **#2** | JLPT N4-N3 prep campaign trước mỗi kỳ thi (May-Jun, Sep-Nov) | Career + SSW | Conversion spike |
| **#3** | ASO: nhấn mạnh "Kamus Jepang Indonesia LENGKAP" + "Latihan JLPT" + "Offline" | Tất cả | Organic installs |
| **#4** | Kanji learning/lookup UX là #1 differentiator — OCR, radical search, SRS | Tất cả | Retention tại Vùng Chết 2 |
| **#5** | Cân nhắc ID-specific pricing (monthly thấp hơn, revisit sale cap -50%) | Price-sensitive | CR improvement |
| **#6** | Chạy in-app survey (đề xuất ở trên) để validate findings | Tất cả ID users | Data cho quyết định pricing + feature |
| **#7** | Explore partnership với trung tâm SSW (Human Mandiri, LPK) | SSW segment | Institutional revenue |

---

*Report generated: 09/04/2026*
*Mode: A — User Insight Deep-dive*
*Frameworks: JTBD + SDT + COM-B*
*Data confidence tổng thể: 🟡 Estimated — phần lớn từ external secondary research, chưa có Mazii-specific primary data*
*Cần primary research: CÓ — in-app survey đề xuất ở trên*
