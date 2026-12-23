# ASO Audit: Migii JLPT — Google Play Store Japan

---

## Executive Summary

- **Người yêu cầu:** Sếp (Marketing Team Lead)
- **Sản phẩm:** Mazii (MA)
- **Người phân tích:** UA & ASO Specialist (AI-assisted)
- **Ngày phân tích:** 05/04/2026
- **Store:** Google Play Store | **Thị trường:** JP
- **App:** Migii JLPT (com.eup.mytest) | Category: 教育
- **Developer:** Language Skills Studio (eupgroup.net)
- **Quan hệ với Mazii:** Cùng tổ chức eUp Group, nhưng không có cơ chế chống cạnh tranh nội bộ → coi là đối thủ cạnh tranh
- **Nguồn dữ liệu:** Google Play Scraper API (metadata, reviews), screenshot multimodal analysis, project KB

**Tóm tắt:** Migii JLPT trên Play Store là đối thủ mạnh trong segment JLPT với 1M+ installs, rating 4.67★ (34K ratings), metadata localized tiếng Nhật chất lượng cao. Short description seasonal ("12月のJLPT"), long description dùng HTML formatting + emoji hiệu quả. 24 screenshots là con số rất lớn (vượt gấp 3 tối đa 8 hiển thị). Tuy nhiên, What's New hoàn toàn trống, không có video, và có chứa quảng cáo.

**Đánh giá tổng quan:** Migii JLPT mạnh hơn trên Play Store so với App Store — nhiều ratings hơn (34K vs 4.8K), installs lớn (1M+), description sử dụng HTML formatting tốt. Đây là đối thủ cạnh tranh trực tiếp cần theo dõi sát.

**Lưu ý quan trọng:**
1. Data so sánh Mazii Play Store JP đã được fetch thực tế (không ước tính)
2. Chỉ verify được 3 screenshots đầu qua multimodal — 21 screenshots còn lại chưa xem
3. Play Store short description ghi "12月のJLPT" nhưng thời điểm hiện tại là T4/2026 → **OUTDATED** (kỳ tiếp theo là T7/2026)

---

## First Impression Assessment

**Giả định:** User JP search "JLPT 対策" trên Google Play Store → thấy Migii JLPT.

**Ấn tượng trên search results (trước khi tap):**
- Title "Migii JLPT: JLPT N5-N1 の試験対策" → Rõ ràng: app luyện thi JLPT, phủ tất cả levels
- Rating 4.7★ với 34K ratings → Rất tin cậy, social proof mạnh
- Developer "Language Skills Studio" → Tên chuyên nghiệp, gợi chuyên về ngôn ngữ
- **Trên Play Store, short description KHÔNG hiển thị trong search results** (khác iOS) → user chỉ thấy title + rating + icon

**Ấn tượng sau khi tap vào Product Page:**
- **Screenshot 1:** Mascot hoạt hình dễ thương, text lớn "JLPT試験に備えよう" (Hãy chuẩn bị cho kỳ thi JLPT), hiển thị điểm 105/180 → User hiểu ngay: app dự đoán điểm JLPT, có tracking tiến độ. **Hook tốt — tạo cảm giác "app này đo được level mình"**
- **Screenshot 2:** "本試験に似た模擬試験を受ける" (Làm đề thi thử giống thi thật), hiển thị danh sách Full Test / Mini Test / Quick Test → User thấy: nhiều dạng test, có tracking progress. **Clarity tốt — feature chính rõ ràng**
- **Screenshot 3:** "間違った問題を改善する" (Cải thiện câu hỏi sai), hiển thị giao diện xem lại đáp án với giải thích → User thấy: có giải thích chi tiết, không chỉ chấm đúng/sai. **Differentiation — không chỉ test mà còn dạy**
- Short description "12月のJLPT試験に備えて..." → ⚠️ Đang hiển thị "12月" (tháng 12) nhưng bây giờ là T4/2026. Kỳ thi tiếp theo là T7. **Outdated → giảm trust**
- **Cảm nhận tổng:** "App chuyên luyện thi JLPT, có nhiều đề thi thử, tracking tiến độ, giải thích đáp án. Rating cao, nhiều người dùng. Mascot dễ thương. Nhưng short description hơi cũ."

**So sánh nếu Mazii cũng xuất hiện:**
- Mazii title: "Mazii（マジー）日本語辞書・漢字検索｜多機能辞書アプリ" → User mường tượng: từ điển đa năng, không phải app luyện thi
- Migii thắng rõ ràng cho intent "JLPT luyện thi". Mazii thắng cho intent "tra từ điển"

---

## Điểm ASO tổng: 65/100 *(Tầng 2 chỉ verify 3/24 screenshots, biên dao động ±3 điểm)*

| Tầng | Điểm | Nhận xét nhanh |
|------|------|----------------|
| Tầng 1: Metadata & Keyword | 28/35 | Title tốt, description dùng HTML formatting + emoji. Short description seasonal nhưng OUTDATED |
| Tầng 2: Visual & Conversion | 15/25 | 3 screenshots đầu tốt (caption JP, hook rõ), 24 screenshots tổng. Không có video |
| Tầng 3: Health & Product Fit | 22/40 | Rating 4.67★ xuất sắc (34K ratings), reply rate 100%. Nhưng What's New trống, chứa ads |

---

## 1. Metadata Audit

### 1.1 Title — 8/10

| | Migii JLPT (Play Store) | Mazii (Play Store) |
|-|-------------------------|---------------------|
| Title | "Migii JLPT: JLPT N5-N1 の試験対策" (28/50) | "Mazii（マジー）日本語辞書・漢字検索｜多機能辞書アプリ" (29/50) |
| Dùng quota | 56% | 58% |
| Primary keyword | "JLPT" x2 + "試験対策" | "日本語辞書" + "漢字検索" |
| Đánh giá | ✅ JLPT dominant, nhưng chỉ dùng 56% quota | ✅ Dictionary dominant |

**Trade-off:** Title Migii tập trung 100% JLPT → mạnh cho segment này nhưng mất cơ hội rank cho "日本語学習" (general learning). Cả 2 app đều dùng khoảng 56-58% title quota — còn room tối ưu.

### 1.2 Short Description — 5/7

| | Hiện tại | Đánh giá |
|-|----------|----------|
| Short desc | "12月のJLPT試験に備えて、Migii JLPT N5–N1でしっかり準備しよう！" (42/80) | ⚠️ Seasonal nhưng **OUTDATED** — "12月" trong khi hiện tại T4/2026, kỳ tiếp theo T7 |
| Dùng quota | 53% | Chỉ dùng hơn nửa — lãng phí 38 ký tự |
| CTA | ✅ "しっかり準備しよう！" (Hãy chuẩn bị kỹ!) | Tốt |
| Keyword | ✅ "JLPT試験", "N5–N1" | Phủ đúng |

**Trade-off của seasonal short description:** Giống subtitle iOS — khi đúng mùa thì rất hiệu quả (urgency, relevant). Nhưng khi lệch mùa (như bây giờ) → phản tác dụng, cho thấy app không được maintain. Migii cần update thành "7月のJLPT..." ngay.

**So sánh Mazii:** Mazii short desc "漢字検索・OCR・音声・手書き対応｜外国人向け日本語辞書アプリ（無料）" (35/80, 44%) — cũng chưa dùng hết quota nhưng không bị outdated.

### 1.3 Long Description — 5/5

| Tiêu chí | Đánh giá |
|----------|----------|
| Chiều dài | 1,324 ký tự / 4,000 max (33%) — còn room mở rộng |
| **HTML formatting** | ✅ Dùng `<h3>`, `<b>`, bullet points — Play Store hỗ trợ, tăng readability |
| **Emoji** | ✅ 🔥 cho mỗi section heading — nổi bật, scannable |
| Above-the-fold | ✅ "JLPTスコアを確実にアップ！" + "最低30点確実にアップ" — hook mạnh |
| Keyword density | "JLPT" xuất hiện 15+ lần trong 1,324 ký tự → density ~3-4% — hơi cao nhưng vẫn tự nhiên nhờ context |
| Social proof | ✅ "世界中の何百万人ものユーザー" |
| Mazii mention | ⚠️ "Mazii日本語辞書がシームレスに連携" — cross-promotion |
| CTA | ✅ "迷うことなく...お選びください" |

**Điểm đặc biệt:** Description Play Store ĐƯỢC indexed → keyword density rất quan trọng. Migii làm tốt: "JLPT" xuất hiện tự nhiên trong context, không stuffing. HTML formatting (`<h3>`, `<b>`) giúp description dễ đọc — nhiều app bỏ qua tính năng này.

**Trade-off:** Chỉ dùng 33% quota — thiếu cơ hội mở rộng semantic coverage. Có thể thêm sections về: testimonials, detailed feature breakdown, comparison với thi thật.

**So sánh Mazii:** Mazii description JP chỉ 728 ký tự (18% quota) — ít hơn Migii đáng kể. Cả 2 đều chưa tận dụng hết 4,000 ký tự.

### 1.4 Semantic Relevance — 2/3

| Semantic cluster | Phủ trong metadata? (indexed fields) |
|------------------|--------------------------------------|
| JLPT test prep | ✅ Title + Short desc + Description — dominant |
| Mock exam (模擬試験) | ✅ Description (nhiều lần) |
| Vocabulary (語彙) | ✅ Description |
| Grammar (文法) | ✅ Description |
| Kanji (漢字) | ✅ Description |
| Reading (読解) | ✅ Description |
| Listening (聴解) | ✅ Description |
| Flashcard | ✅ Description |
| Japanese dictionary | ⚠️ Chỉ nhắc Mazii — không phải core |
| Learn Japanese general | ⚠️ Thiếu trong indexed fields |
| Study plan / Roadmap | ✅ Description |

**Play Store advantage:** Vì description ĐƯỢC indexed, semantic coverage rộng hơn App Store (nơi chỉ có 100 ký tự keyword field). Migii tận dụng tốt — phủ 9/11 cluster chính.

---

## 2. Visual Assets Audit

### 2.1 Screenshots — 8/10

**Tổng:** 24 screenshots (rất nhiều — Play Store hiển thị tối đa 8 nhưng có thể upload nhiều hơn cho device types khác)

**First 3 (đã verify bằng multimodal):**

| # | Nội dung | Caption | Đánh giá |
|---|----------|---------|----------|
| 1 | Mascot + "JLPT試験に備えよう" + điểm 105/180 | ✅ Tiếng Nhật, text lớn, đọc được thumbnail | ✅ **Hook mạnh:** User hiểu ngay app đo level JLPT, có tracking điểm |
| 2 | "本試験に似た模擬試験を受ける" + list Full/Mini/Quick Test | ✅ Tiếng Nhật, highlight feature chính | ✅ **Clarity:** Nhiều dạng test, có progress tracking |
| 3 | "間違った問題を改善する" + giao diện giải thích đáp án | ✅ Tiếng Nhật, show app UI thật | ✅ **Differentiation:** Không chỉ test mà còn giải thích |

**Đánh giá copywriting 3 screenshots đầu:**
- **Hook:** ✅ Screenshot 1 tạo curiosity ("điểm mình bao nhiêu?") + emotional trigger (mascot cute)
- **Clarity:** ✅ Screenshot 2 cho thấy rõ app có GÌ (mock tests)
- **Differentiation:** ✅ Screenshot 3 cho thấy app KHÁC GÌ (giải thích đáp án, không chỉ chấm điểm)
- **CTA/Urgency:** ⚠️ Chưa có screenshot nào tạo urgency download ngay
- **Caption readability:** ✅ Font lớn, contrast tốt (chữ đậm trên nền nhạt), đọc được trên thumbnail
- **Localized:** ✅ Hoàn toàn tiếng Nhật
- **Brand consistency:** ✅ Đồng nhất tone xanh lá (brand color Migii), mascot xuất hiện

**[HYPOTHESIS] 21 screenshots còn lại:** Chưa verify. Dựa trên 3 screenshots đầu (chất lượng đồng đều), ước tính quality tương đương. Biên dao động: ±1 điểm.

### 2.2 Icon — 3/5

- Mascot Migii (nhân vật hoạt hình ninja/samurai xanh lá) — cute, memorable
- Khác biệt rõ vs Mazii (chữ "M" xanh dương)
- Nổi bật trong search results nhờ character design
- **Trade-off:** Character icon thu hút người trẻ nhưng có thể kém "chuyên nghiệp" cho segment professional learner

### 2.3 Feature Graphic — 3/5

- Có feature graphic (headerImage confirmed từ API)
- Chưa xem chi tiết — [HYPOTHESIS] có brand consistency với screenshots

### 2.4 Video — 0/5

- ❌ Không có video
- Đối thủ cùng category có video → competitive disadvantage
- JLPT mock test rất phù hợp demo video (show giao diện test, countdown, kết quả)

---

## 3. Rating & Reviews Health

### 3.1 Rating Overview — 8/8

| Chỉ số | Migii JLPT | Mazii | So sánh |
|--------|-----------|-------|---------|
| Rating | **4.67 ★** | **4.69 ★** | Gần tương đương |
| Tổng ratings | **34,159** | **92,443** | Mazii gấp 2.7x |
| Reviews (có text) | 817 | 4,007 | Mazii gấp 4.9x |
| Installs | 1,000,000+ | 1,000,000+ | Ngang nhau |

**Phân bố sao (Migii):**
- 5★: 27,334 (80%) ✅ Rất tốt
- 4★: 4,334 (13%)
- 3★: 1,215 (4%)
- 2★: 422 (1%)
- 1★: 845 (2%)

**Đánh giá:** Rating xuất sắc. 80% là 5★ → user hài lòng cao. Tỷ lệ 1★ chỉ 2% — rất thấp.

**So sánh:** Mazii có advantage về volume (92K vs 34K ratings) nhưng rating gần tương đương. Migii có rating velocity thấp hơn (34K cho 1M+ installs vs Mazii 92K cho 1M+).

### 3.2 Review Management — 5/5

- **Reply rate: 100%** ✅ Tất cả 30 reviews checked đều có reply từ developer
- Reply cả reviews tích cực lẫn tiêu cực
- **Đáng chú ý:** Nhiều reviews từ JP store nhưng viết bằng tiếng Anh, Trung, Việt, Indonesia → user base đa quốc gia

### 3.3 Review Sentiment Analysis (30 reviews gần nhất)

| Sentiment | Số reviews | Topics |
|-----------|-----------|--------|
| Positive | 20 (67%) | "使い便利" (dễ dùng), "good", "役に立つ" (hữu ích), "brilliant app", "見やすいUI" (UI dễ nhìn) |
| Neutral | 4 (13%) | Feature requests, minor complaints |
| Negative | 6 (20%) | "聴解の録音品質問題" (chất lượng audio listening kém), "圖片錯" (hình sai), premium payment issues, "phần thi nghe thật sự rất tệ" |

**Pain points chính:**
1. **Listening audio quality** — 3 reviews kêu listening recordings kém, giọng không tự nhiên → **đây là pattern rõ**
2. **Premium payment issues** — 1 review kêu trả tiền rồi vẫn bị hỏi thanh toán lại
3. **Nội dung chưa chuẩn** — 1 review kêu đáp án không khớp answer key

**Star-vs-sentiment check:** Không phát hiện mismatch rõ (review 5★ text negative). Phần lớn 5★ reviews ngắn ("good", "すごい") — thiếu depth.

---

## 4. Localization Audit — 3/5

| Tiêu chí | Đánh giá |
|----------|----------|
| Title | ✅ Tiếng Nhật, localized tốt |
| Short description | ✅ Tiếng Nhật, seasonal (nhưng outdated) |
| Long description | ✅ Tiếng Nhật, native-level quality |
| Screenshots | ✅ Caption tiếng Nhật (verified 3 screenshots đầu) |
| **Review language diversity** | ⚠️ Nhiều reviews từ JP store viết bằng EN/ZH/VI/ID → user base đa quốc gia nhưng không phải JP-dominant |

**Quality verified:** JP locale — native-level. Các locale khác chưa verify.

**Trade-off:** Review đa ngôn ngữ cho thấy app thu hút expats/foreigners ở Nhật hơn là người Nhật bản xứ. Điều này match với product (JLPT = kỳ thi cho người nước ngoài).

---

## 5. Product-Listing Fit

### 5.1 Expectation Audit

| Metadata hứa | Data | Match? |
|---------------|------|--------|
| "JLPTスコアを最低30点アップ" (Tăng ≥30 điểm) | Không có data verify | ⚠️ Bold claim — rủi ro mismatch. Chưa thấy reviews phàn nàn "không tăng 30 điểm" → có thể OK hoặc user chưa verify |
| Mock test giống thật | Reviews: "本試験に似た" (giống thi thật) — positive | ✅ Match |
| Listening practice | **3 reviews negative về audio quality** | ❌ **Mismatch rõ** — hứa luyện nghe nhưng audio kém chất lượng |
| Free download | Free + ads + IAP ¥700-¥25,800 | ⚠️ Contains ads + IAP range rộng |
| "12月のJLPT" (seasonal) | Hiện tại T4/2026, kỳ tiếp T7 | ❌ **Outdated** — chưa update seasonal |

### 5.2 CR vs In-app Health Matrix

```
                    In-app Health: TRUNG BÌNH
                    (Rating 4.67★ tốt, nhưng listening complaints, ads)

Store CR: [CẦN DATA]     →  Ước tính: 🔧 CẦN TỐI ƯU SHORT DESC (outdated)
```

### 5.3 Keyword-Product Relevance

| Keyword | Relevance | Ghi chú |
|---------|-----------|---------|
| JLPT, 日本語能力試験 | 10/10 | Core product |
| 模擬試験, mock test | 10/10 | Core feature |
| 語彙, 文法, 漢字 | 9/10 | Strong features |
| 読解 (reading) | 8/10 | Có, với giải thích |
| 聴解 (listening) | 6/10 | ⚠️ **Có nhưng quality bị complaint** → relevance giảm vì product chưa match promise |
| 日本語辞書 | 3/10 | Chỉ tích hợp Mazii — không phải core |

**Trung bình: 7.7/10** — Tốt. Điểm rủi ro chính là listening (聴解) — metadata highlight nhưng product chưa đáp ứng quality.

### 5.4 Post-install Signals — [HYPOTHESIS] 5/10

| Signal | Giá trị | Đánh giá |
|--------|---------|----------|
| Installs | 1,000,000+ | ✅ Lớn |
| Rating stability | 4.67 (current = overall) | ✅ Ổn định |
| Contains ads | ✅ Có ads | ⚠️ Ads có thể ảnh hưởng retention |
| Update | 25/03/2026 (11 ngày trước) | ✅ Active |
| What's New | **TRỐNG** | ❌ Hoàn toàn trống — lãng phí opportunity |
| Crash rate / Retention | Không có data | [CẦN DATA] |

---

## 6. What's New Audit — 0/5

| Tiêu chí | Đánh giá |
|----------|----------|
| Nội dung | **(TRỐNG)** — hoàn toàn không có gì |
| Đánh giá | ❌ Tệ nhất có thể. App update 11 ngày trước nhưng What's New trống → user không biết update cải thiện gì |
| So sánh App Store | App Store version có What's New (dù generic). Play Store hoàn toàn trống — tệ hơn |

**Trade-off:** What's New trống = zero keyword opportunity, zero re-engagement signal. Đây là "low-hanging fruit" Migii đang bỏ lỡ hoàn toàn.

---

## 7. Đối chiếu Knowledge Base

### Từ KB:
- Migii và Mazii cùng eUp Group nhưng cạnh tranh trực tiếp (Sếp xác nhận)
- JP là **Mature market** cho Mazii → cạnh tranh keyword JLPT trực tiếp
- JLPT season T5-T7 (kỳ T7) và T10-T12 (kỳ T12) → Migii short desc "12月" đang outdated, cần update "7月"

### Cross-platform comparison (App Store vs Play Store):

| Yếu tố | App Store JP | Play Store JP |
|---------|-------------|---------------|
| Ratings | 4.63★ (4,860) | 4.67★ (34,159) — **gấp 7x ratings** |
| Subtitle/Short desc | "7月のJLPTに向けて" (đúng mùa) | "12月のJLPT" (**outdated**) |
| Description | 1,295 ký tự, native JP | 1,324 ký tự, native JP + HTML + emoji |
| Screenshots verified | 0 (API issue) | 3/24 verified — chất lượng tốt |
| What's New | Generic nhưng có nội dung | **TRỐNG** |
| Video | Không | Không |

**Insight:** Migii quản lý App Store tốt hơn Play Store ở seasonal messaging (subtitle updated vs short desc outdated). Nhưng Play Store có nhiều ratings hơn rất nhiều — user base Android lớn hơn.

---

## 8. So sánh trực tiếp Migii vs Mazii trên Play Store JP

| Yếu tố | Migii JLPT | Mazii | Ai hơn? |
|---------|-----------|-------|---------|
| **Title** | "Migii JLPT: JLPT N5-N1 の試験対策" (28/50) | "Mazii（マジー）日本語辞書・漢字検索｜多機能辞書アプリ" (29/50) | Mỗi app phủ segment riêng |
| **Short desc** | "12月のJLPT..." (42/80) — outdated | "漢字検索・OCR・音声・手書き..." (35/80) | **Mazii** (không bị outdated) |
| **Description length** | 1,324 / 4,000 (33%) | 728 / 4,000 (18%) | **Migii** (dài hơn 82%) |
| **HTML formatting** | ✅ `<h3>`, `<b>`, emoji | [CẦN CHECK] | Migii |
| **Rating** | 4.67★ | 4.69★ | Gần bằng |
| **Rating count** | 34,159 | **92,443** | **Mazii** (gấp 2.7x) |
| **Installs** | 1,000,000+ | 1,000,000+ | Ngang |
| **Screenshots** | 24 | 16 | Migii nhiều hơn |
| **Video** | Không | Không | Ngang |
| **Last update** | 25/03/2026 | **01/04/2026** | **Mazii** (mới hơn) |
| **What's New** | TRỐNG | [CẦN CHECK] | [CẦN DATA Mazii] |
| **Contains ads** | ✅ Có | [CẦN CHECK] | — |
| **IAP range** | ¥700-¥25,800 | [CẦN CHECK] | — |
| **Developer** | Language Skills Studio | Mastering Japanese | Khác tên dù cùng eUp |

---

## 9. Recommendations

| # | Action | Evidence | Impact | Effort | Priority |
|---|--------|----------|--------|--------|----------|
| 1 | **[Cho Mazii]** Mở rộng long description JP — hiện chỉ 728 ký tự (18%), Migii đã 1,324 (33%). Thêm HTML formatting + emoji | Play Store index description → nhiều ký tự = nhiều keyword coverage | CAO | THẤP | **P0** |
| 2 | **[Cho Mazii]** Thêm keyword "JLPT" vào title hoặc short description Play Store JP | Migii dominant "JLPT" trong title. Mazii không có | CAO | THẤP | **P0** |
| 3 | **[Insight]** Migii short desc outdated "12月" → đây là lỗ hổng hiện tại của đối thủ. Mazii có thể tận dụng thời điểm này (T4-T6) khi Migii seasonal messaging bị lệch | Short desc outdated = giảm CTR cho Migii | CAO | — | **Thời điểm tốt** |
| 4 | **[Cho Mazii]** Tạo Play Store Listing Experiment: test short desc có "JLPT T7" seasonal vs static | Migii seasonal approach hiệu quả khi đúng mùa | TRUNG BÌNH | THẤP | **P1** |
| 5 | **[Cho Mazii]** Tận dụng lợi thế: Migii không có video → Mazii tạo video trước = first-mover trong segment | Cả 2 đều không có video | CAO | TRUNG BÌNH | **P1** |
| 6 | **[Cho Mazii]** Highlight listening quality trong description/screenshots (nếu Mazii có JLPT listening tốt) | Migii bị complaint listening quality — competitive gap | TRUNG BÌNH | THẤP | **P1** |
| 7 | **[Cho Mazii]** Review What's New section — không để trống như Migii | Migii What's New trống = cơ hội differentiation | THẤP | THẤP | **P1** |

**Mỗi action chi tiết:**

### Action #1: Mở rộng Description Play Store JP (P0)
- **Tại sao:** Mazii 728 ký tự, Migii 1,324. Cả 2 đều dưới 50%. Play Store INDEX description → mỗi keyword thêm = thêm cơ hội rank
- **Làm gì:** Thêm sections: JLPT prep features, dictionary features, OCR features, testimonials. Dùng `<b>` cho headings, emoji 🔍📚 cho scannable
- **Kỳ vọng:** Tăng impressions cho long-tail keywords trong 2-4 tuần
- **Rủi ro:** Thấp — chỉ thêm content, không thay đổi existing
- **Cách đo:** Track keyword ranking cho keywords mới thêm sau 2-4 tuần
- **Deadline:** Trong tuần

---

## Phụ lục

### A. Raw Metadata Snapshot

```json
{
  "fetch_date": "2026-04-05",
  "store": "google_play_store",
  "country": "JP",
  "app_id": "com.eup.mytest",
  "title": "Migii JLPT: JLPT N5-N1 の試験対策",
  "short_description": "12月のJLPT試験に備えて、Migii JLPT N5–N1でしっかり準備しよう！",
  "description_length": 1324,
  "rating": 4.67,
  "rating_count": 34159,
  "review_count": 817,
  "installs": "1,000,000+",
  "price": "Free (IAP ¥700-¥25,800)",
  "version": "5.4.0",
  "last_updated": "2026-03-25",
  "screenshot_count": 24,
  "has_video": false,
  "has_feature_graphic": true,
  "contains_ads": true,
  "developer": "Language Skills Studio (eupgroup.net)",
  "histogram": [845, 422, 1215, 4334, 27334]
}
```

Đề xuất lưu: `Raw Data/ASO Snapshots/migii_jlpt_playstore_jp_20260405.json`

### B. So sánh Mazii Play Store JP (data thật, không ước tính)

```json
{
  "app_id": "com.mazii.dictionary",
  "title": "Mazii（マジー）日本語辞書・漢字検索｜多機能辞書アプリ",
  "rating": 4.69,
  "rating_count": 92443,
  "review_count": 4007,
  "installs": "1,000,000+",
  "description_length": 728,
  "screenshot_count": 16,
  "has_video": false,
  "last_updated": "2026-04-01",
  "developer": "Mastering Japanese"
}
```

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: **Standard** (báo cáo nghiên cứu đối thủ, nội bộ) | Ngày: 05/04/2026

### Tổng quan
- **Số lỗ hổng**: 0 Critical, 2 Major, 3 Minor
- **Đánh giá tổng thể**: **Solid** (7.5/10)
- **Tóm tắt 1 dòng**: Report cải thiện rõ rệt so với bản App Store — có Executive Summary, First Impression, data Mazii thật, trade-off cho mỗi điểm mạnh. Còn vài điểm cần chỉnh nhưng không ảnh hưởng kết luận chính.

### Điểm mạnh ghi nhận
- ✅ Executive Summary đầy đủ: người yêu cầu, nguồn, lưu ý, quan hệ ecosystem
- ✅ First Impression mô tả trải nghiệm user rất cụ thể, kèm so sánh Mazii
- ✅ Data Mazii Play Store JP được fetch thật (92K ratings, 728 ký tự description) — không ước tính
- ✅ Mỗi điểm mạnh có trade-off (subtitle seasonal, character icon, description quota)
- ✅ Điểm ASO ghi rõ biên dao động (±3 điểm)
- ✅ Phát hiện tốt: short description outdated "12月" — insight actionable cho Mazii
- ✅ Cross-platform comparison (App Store vs Play Store) — thêm depth

### Chi tiết phản biện

#### [MAJOR] 1. Bảng so sánh Mazii (Section 8) có 5 mục ghi [CẦN CHECK] — vi phạm nguyên tắc "không dang dở"
- **Góc phản biện**: Logic & Data Integrity
- **Vấn đề**: Bảng so sánh trực tiếp Migii vs Mazii có 5 ô ghi "[CẦN CHECK]" hoặc "[CẦN DATA Mazii]": HTML formatting, What's New, Contains ads, IAP range. Đây là data có thể fetch được từ cùng API call đã dùng cho Mazii (đã fetch thành công ở Phụ lục B). Vậy tại sao không lấy luôn?
- **Tại sao nghiêm trọng**: Bảng so sánh là phần hay được đọc nhanh nhất. 5/14 ô ghi "CẦN CHECK" = 36% bảng chưa hoàn chỉnh → giảm giá trị so sánh.
- **Gợi ý**: Fetch thêm fields: `recentChanges`, `containsAds`, `inAppProductPrice`, `descriptionHTML` cho Mazii từ cùng API — hoặc nếu đã có data, điền luôn vào bảng thay vì ghi "CẦN CHECK".

#### [MAJOR] 2. Long Description chấm 5/5 nhưng chỉ dùng 33% quota — lặp lỗi cũ
- **Góc phản biện**: Logic & Data Integrity
- **Vấn đề**: Lần trước The Evil đã flag vấn đề này trên report App Store (description 32% → giảm xuống 4/5). Lần này Play Store description 33% nhưng vẫn chấm 5/5. Play Store có thêm yếu tố: description ĐƯỢC indexed → dùng ít quota = mất keyword coverage thật sự (không chỉ semantic signals như iOS).
- **Gợi ý**: Giảm xuống 4/5, ghi nhận: "Chất lượng nội dung tốt, formatting xuất sắc. Nhưng chỉ dùng 33% quota trên platform INDEX description → mất cơ hội keyword coverage đáng kể."

#### [MINOR] 3. "24 screenshots" cần giải thích rõ hơn
- **Góc phản biện**: Blind Spots
- **Vấn đề**: Report ghi "24 screenshots (rất nhiều — Play Store hiển thị tối đa 8 nhưng có thể upload nhiều hơn cho device types khác)". Đúng, nhưng cần phân tách: bao nhiêu cho phone, bao nhiêu cho tablet, bao nhiêu cho Chromebook? 24 screenshots có thể là 8 phone + 8 tablet + 8 Chromebook = bình thường, không phải "rất nhiều".
- **Gợi ý**: Phân tách 24 screenshots theo device type nếu API cung cấp.

#### [MINOR] 4. Review sample chỉ 30 reviews — đại diện cho 817 reviews?
- **Góc phản biện**: Logic & Data Integrity
- **Vấn đề**: Sentiment analysis dựa trên 30 reviews gần nhất (3.7% của 817). Kết luận "listening audio quality là pain point chính" dựa trên 3/30 reviews. Đây là sample nhỏ — 3 reviews có thể là outlier.
- **Gợi ý**: Ghi rõ caveat "Sentiment dựa trên 30 reviews gần nhất (3.7% tổng). Pattern 'listening quality' cần verify với sample lớn hơn trước khi kết luận."

#### [MINOR] 5. Recommendation #6 giả định Mazii có JLPT listening tốt — chưa verify
- **Góc phản biện**: Feasibility
- **Vấn đề**: Action #6 ghi "Highlight listening quality trong description/screenshots (nếu Mazii có JLPT listening tốt)". Chữ "nếu" cho thấy chưa biết Mazii có feature này không. Đây đúng là conditional recommendation — nhưng nên verify trước khi đưa vào action plan, hoặc đánh dấu rõ hơn là "cần kiểm tra trước".
- **Gợi ý**: Đổi thành: "[CẦN VERIFY] Kiểm tra Mazii có JLPT listening feature không. Nếu có và quality tốt → highlight trong description/screenshots."

### Pre-mortem: 3 kịch bản nếu Mazii hành động theo report

1. **"Description expansion mất thời gian hơn dự kiến"** (Xác suất: TRUNG BÌNH)
   - Nguyên nhân: Viết 2,000+ ký tự description tiếng Nhật native-level cần người biết tiếng Nhật + hiểu ASO. Machine translation sẽ bị phạt semantic quality.
   - Dấu hiệu cảnh báo sớm: Draft description đọc không tự nhiên, hoặc keyword stuffed.

2. **"JLPT keyword thêm vào title nhưng không tăng rank"** (Xác suất: TRUNG BÌNH)
   - Nguyên nhân: Google personalization — Mazii đã được algorithm categorize là "dictionary app". Thêm "JLPT" vào title không đủ để thay đổi semantic understanding nếu description, reviews, và user behavior vẫn chủ yếu dictionary-related.
   - Dấu hiệu cảnh báo sớm: Sau 4 tuần, keyword "JLPT" vẫn không xếp hạng dù đã thêm vào title.

3. **"Seasonal short desc copy Migii nhưng quên update"** (Xác suất: CAO)
   - Nguyên nhân: Giống Migii đang bị — viết "7月のJLPT" rồi quên đổi sau T7. Đặc biệt nếu không có process reminder.
   - Dấu hiệu cảnh báo sớm: T8/2026 vẫn thấy "7月" trong short desc.

### Cognitive Bias Check
- ✅ Không phát hiện anchoring bias rõ — report phân tích đều các mặt
- ⚠️ **Nhẹ — Availability Heuristic**: "Listening quality" nổi bật vì 3 reviews negative — nhưng 3/30 (10%) có thể không đại diện. Nếu fetch 200 reviews, pattern có thể khác.

### Kill Question

> **Mazii description JP hiện chỉ 728 ký tự (18%) trên platform INDEX description. Nếu mở rộng lên 3,000+ ký tự với keyword JLPT, thì Mazii có risk bị Google coi là "dictionary app giả vờ làm JLPT app" (semantic mismatch) — và liệu điều đó có làm giảm rank cho keyword dictionary core không?**
