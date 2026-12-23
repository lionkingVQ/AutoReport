# ASO Audit: Migii JLPT — App Store Japan

---

## Executive Summary

- **Người yêu cầu:** Sếp (Marketing Team Lead)
- **Sản phẩm:** Mazii (MA)
- **Người phân tích:** UA & ASO Specialist (AI-assisted)
- **Ngày phân tích:** 05/04/2026
- **Store:** Apple App Store | **Thị trường:** JP
- **App:** Migii JLPT (ID: 1463267540) | Category: Education
- **Developer:** Linh Nguyen (eupgroup.net)
- **Nguồn dữ liệu:** iTunes Search API, App Store listing (WebFetch), project Knowledge Base

**Tóm tắt:** Migii JLPT có metadata xuất sắc cho segment JLPT (title chứa "JLPT" 2 lần, subtitle seasonal theo mùa thi). Description tiếng Nhật chất lượng native. Rating 4.63★ ổn định. Tuy nhiên, app nặng 256MB (gấp đôi trung bình), không có App Preview Video, và What's New generic.

**Đánh giá tổng quan:** Migii JLPT là đối thủ mạnh trong niche JLPT nhờ metadata tập trung và localization tốt. Tuy nhiên, Migii và Mazii cùng thuộc eUp Group — mối quan hệ này cần được làm rõ trước khi đưa ra chiến lược cạnh tranh.

**Lưu ý quan trọng:**
1. ⚠️ Screenshots không fetch được qua API — phần Visual Audit ghi [HYPOTHESIS], cần verify thủ công
2. ⚠️ Migii cùng ecosystem eUp Group với Mazii — actions đề xuất cần xem xét góc "phân vai ecosystem" bên cạnh "cạnh tranh"
3. ⚠️ Mazii JP app size chưa được verify chính xác (ước tính ~85MB, cần fetch từ API)
4. ⚠️ Mazii JP pricing chưa có con số cụ thể để so sánh

---

## First Impression Assessment

**Giả định:** User JP search "JLPT 対策" trên App Store → thấy Migii JLPT trong search results.

**Ấn tượng đầu tiên (search results — trước khi tap):**
- Title "Migii JLPT: JLPT N5-N1 の試験対策" → User hiểu ngay: đây là app luyện thi JLPT, phủ tất cả cấp độ N5 đến N1
- Subtitle "7月のJLPTに向けて今からスタート" → Urgency: kỳ thi tháng 7 sắp đến, bắt đầu ngay. User cảm thấy app **đang nói với mình**, đúng thời điểm
- Rating 4.6★ → Đủ tin cậy
- **Cảm nhận:** "Đây là app chuyên luyện thi JLPT, đang cập nhật cho kỳ thi sắp tới — có vẻ đúng thứ mình cần"

**Ấn tượng sau khi tap vào Product Page:**
- Description mở đầu: "JLPTスコアを確実にアップ" (Chắc chắn tăng điểm JLPT) → Hook mạnh
- "最低30点確実にアップ" (Tối thiểu 30 điểm) → Tạo kỳ vọng cụ thể, nhưng cũng là rủi ro nếu không đạt
- 6 features liệt kê rõ: mock test, thi online, practice từng phần, lý thuyết, lộ trình, tools → Toàn diện
- "Mazii日本語辞書がシームレスに連携" → User biết có dictionary tích hợp → giá trị thêm
- **Cảm nhận:** "App này tập trung 100% vào JLPT, có đủ mọi thứ để luyện thi. Con số 30 điểm khá tự tin, nhưng nếu đúng thì rất đáng thử."

**So sánh nếu Mazii cũng xuất hiện cùng search results:**
- Mazii title (ước tính): "Mazii - 日本語辞書" → User mường tượng: app từ điển, không phải app luyện thi
- User tìm "JLPT" sẽ **chọn Migii** vì messaging đúng intent hơn
- Mazii chỉ thắng nếu user tìm "辞書" hoặc "翻訳"

---

## Điểm ASO tổng: 60/100 *(ước tính — Tầng 2 thiếu data visual, biên dao động ±6 điểm)*

| Tầng | Điểm | Nhận xét nhanh |
|------|------|----------------|
| Tầng 1: Metadata & Keyword | 26/35 | Title tốt, subtitle seasonal, description localized nhưng chỉ dùng 32% quota |
| Tầng 2: Visual & Conversion | 12/25 | [HYPOTHESIS] Không verify được screenshots. Không có video. Thiếu dữ liệu visual |
| Tầng 3: Health & Product Fit | 22/40 | Rating 4.6 tốt, nhưng What's New generic, app size quá nặng (256MB) |

---

## 1. Metadata Audit

### 1.1 Title — 8/10

| | Hiện tại | Đánh giá |
|-|----------|----------|
| Title | "Migii JLPT: JLPT N5-N1 の試験対策" (28/30 ký tự) | ✅ Tốt: dùng 93% quota, chứa "JLPT" 2 lần + "N5-N1" + "試験対策" (exam prep) |
| Keyword placement | "JLPT" ở vị trí thứ 2 (sau brand) | ✅ Tốt cho cả brand recognition và keyword ranking |
| So sánh Mazii | Mazii JP không có "JLPT" trong title | Migii có advantage rõ ràng cho keyword "JLPT" |

**Điểm mạnh:** Title phủ semantic cluster "JLPT test prep" cực tốt — brand + JLPT + level range + exam prep trong 1 title.

**Cải thiện:** Đã gần max quota — ít space để tối ưu thêm.

### 1.2 Subtitle — 7/7

| | Hiện tại | Đánh giá |
|-|----------|----------|
| Subtitle | "7月のJLPTに向けて今からスタート" | ✅ Xuất sắc: Seasonal CTA ("Bắt đầu ngay cho JLPT tháng 7"), chứa "JLPT", tạo urgency |

**Điểm mạnh đặc biệt:** Subtitle được cập nhật theo mùa JLPT — đây là chiến thuật ASO rất thông minh vì:
1. Tạo urgency ("bắt đầu ngay")
2. Relevant keyword ("7月のJLPT")
3. Cho thấy app đang active/maintained
4. Promotional Text cập nhật không cần app review mới

**Ghi nhận cho Mazii:** Tactic subtitle seasonal rất hiệu quả — nhưng đòi hỏi cập nhật ít nhất 2 lần/năm (trước kỳ T7 và T12). Nếu áp dụng mà quên update → subtitle outdated sẽ phản tác dụng. Cần process đảm bảo update đúng hạn.

### 1.3 Keyword Field — 6/10

| | Đánh giá |
|-|----------|
| Không thể xem keyword field (ẩn) | Suy luận từ search ranking: App rank cho "JLPT", "N5", "N1", "日本語能力試験" — coverage tốt |
| Ước tính coverage | Dựa trên description keywords: phủ JLPT, 模擬試験, 語彙, 文法, 漢字, 読解, 聴解 |

**[HYPOTHESIS]** Keyword field có khả năng đã được tối ưu tốt dựa trên search visibility. Cần dùng ASO tool (AppTweak, MobileAction) để verify chính xác.

### 1.4 Description — 4/5

| Tiêu chí | Đánh giá |
|----------|----------|
| Ngôn ngữ | ✅ Hoàn toàn tiếng Nhật (localized, không phải machine translation) |
| Chiều dài | 1,295 ký tự / 4,000 max (32%) — có room mở rộng |
| Cấu trúc | ✅ Numbered sections (1-6), bullet points, rõ ràng |
| Above-the-fold | ✅ "JLPTスコアを確実にアップ！" + "最低30点確実にアップ" — hook mạnh với con số cụ thể |
| CTA | ✅ "迷うことなくMigii...をお選びください" (Hãy chọn Migii không cần do dự) |
| Features highlight | ✅ 6 features rõ: Mock test, Online competition, Section practice, Theory, Roadmap, Tools |
| Social proof | ✅ "世界中の何百万人ものユーザー" (Hàng triệu user trên toàn thế giới) |
| Mazii mention | ⚠️ Description nhắc "Mazii日本語辞書がシームレスに連携" — Mazii dictionary tích hợp. Đáng chú ý |

**Lưu ý:** Apple KHÔNG index description cho search, nhưng description tốt vẫn ảnh hưởng: (1) CR khi user đọc, (2) AI App Store Tags, (3) Semantic understanding.

**Điểm đặc biệt:** Chất lượng nội dung xuất sắc, nhưng chỉ tận dụng 32% quota — thiếu cơ hội mở rộng semantic coverage cho AI Tags. Giảm 1 điểm vì chưa tối ưu hoàn toàn.

### 1.5 Semantic Relevance — 1/3

| Semantic cluster | Phủ trong metadata? |
|------------------|---------------------|
| JLPT test prep | ✅ Title + Subtitle + Description — dominant |
| Japanese mock exam (模擬試験) | ✅ Description |
| Japanese vocabulary (語彙) | ✅ Description |
| Japanese grammar (文法) | ✅ Description |
| Kanji learning (漢字) | ✅ Description |
| Japanese reading (読解) | ✅ Description |
| Japanese listening (聴解) | ✅ Description |
| Japanese dictionary | ⚠️ Chỉ nhắc qua Mazii dictionary — không phải core |
| Learn Japanese (general) | ⚠️ Metadata tập trung JLPT, không phủ "learn Japanese" chung |
| Japanese translation | ❌ Không có |

**Đánh giá:** Semantic coverage cho JLPT cluster: **xuất sắc** (phủ gần 100%). Nhưng bỏ qua hoàn toàn cluster "learn Japanese general" và "translation" — đây là trade-off hợp lý vì app chuyên JLPT.

**App Store Tags [HYPOTHESIS]:** Dự đoán Tags: `Language Learning`, `Test Prep`, `Education`. Có khả năng có tag `Test Prep` mà Mazii không có — competitive advantage.

---

## 2. Visual Assets Audit

### 2.1 Screenshots — [HYPOTHESIS] ?/10

| Tiêu chí | Đánh giá |
|----------|----------|
| Số lượng | **[HYPOTHESIS]** iTunes API trả về 0 screenshots cho JP locale — có thể do settings hoặc API limitation. Store page có screenshots (confirmed qua WebFetch thấy reference đến product_media_phone_). Cần verify thủ công |
| First 3 | **[CẦN VERIFY]** Không đánh giá được |
| Caption | **[CẦN VERIFY]** |
| Localization | **[HYPOTHESIS]** Dựa trên mức độ localization tổng thể (description hoàn toàn JP), screenshots có khả năng đã localized |

### 2.2 Icon — 3/5

| Tiêu chí | Đánh giá |
|----------|----------|
| Icon URL | Có icon (fetch được từ API) |
| Design | Biểu tượng Migii — cần xem trực tiếp để đánh giá chi tiết |
| Brand consistency | Liên quan đến eUp Group ecosystem |

### 2.3 Video — 0/5

- ❌ Không phát hiện App Preview Video
- Đây là cơ hội bỏ lỡ — JLPT mock test rất phù hợp demo bằng video

---

## 3. Rating & Reviews Health

### 3.1 Rating Overview — 7/8

| Chỉ số | Giá trị | Benchmark | Đánh giá |
|--------|---------|-----------|----------|
| Rating hiện tại | **4.63 ★** | ≥4.5 = tốt | ✅ Tốt |
| Tổng ratings | 4,860 | | Khá lớn cho niche JLPT |
| Rating current version | 4.63 ★ | | Ổn định, không giảm |

**So sánh với Mazii:** Mazii JP rating 4.6 (8,200+ reviews) — Mazii có nhiều reviews hơn nhưng rating tương đương. Migii có advantage trong niche JLPT.

### 3.2 Review Management — [HYPOTHESIS] 3/5

- Không có data chi tiết về reply rate (cần App Store Connect hoặc manual check)
- **[HYPOTHESIS]** Dựa trên app quality và active development (update 6 ngày trước), ước tính reply rate trung bình

### 3.3 Rating Velocity

- **[CẦN DATA]** Không có data review velocity từ API. Cần ASO tool hoặc manual tracking

---

## 4. Localization Audit

### 4.1 Locale Coverage — 5/5

| Tiêu chí | Đánh giá |
|----------|----------|
| Số ngôn ngữ | **16 ngôn ngữ** (MY, EN, FR, DE, HI, ID, KO, NE, PL, PT, RU, ZH, ES, TH, ZH, VI) |
| JP localization | ✅ Description hoàn toàn tiếng Nhật, chất lượng native-level |
| Subtitle localized | ✅ Tiếng Nhật, seasonal CTA |
| Keyword localized | **[HYPOTHESIS]** Có khả năng keyword field localized cho JP (dựa trên search visibility) |

**Điểm mạnh:** 16 ngôn ngữ là coverage rất rộng cho app JLPT. Bao gồm cả ngôn ngữ ít phổ biến (Nepali, Burmese, Polish) — cho thấy chiến lược multi-market.

**So sánh Mazii:** Cần kiểm tra Mazii có bao nhiêu locale được localize.

---

## 5. Product-Listing Fit

### 5.1 Expectation Audit

| Metadata hứa gì | Phân tích |
|------------------|-----------|
| "JLPTスコアを最低30点アップ" (Tăng tối thiểu 30 điểm) | ⚠️ Bold claim — có thể tạo expectation quá cao. Nếu user không tăng 30 điểm → negative review |
| "世界中の何百万人" (Hàng triệu user) | ✅ Social proof tốt |
| Mock test + practice | ✅ Core feature, likely matches reality |
| "Mazii日本語辞書がシームレスに連携" (Tích hợp Mazii dictionary) | 🔍 Đáng chú ý: quảng cáo tích hợp Mazii trong app đối thủ |
| Free (無料) | ⚠️ Free download nhưng Premium ¥4,080-¥18,800. Nếu free content hạn chế → "thought it was free" reviews |

### 5.2 Pricing Analysis

| Gói | Giá (JPY) | Đánh giá |
|-----|-----------|----------|
| 3 tháng Standard | ¥4,080 (~$27) | Hợp lý cho JLPT prep |
| 6 tháng Standard | ¥6,000 (~$40) | Discount vs 2x 3-tháng |
| 12 tháng | ¥5,780-¥6,280 | Giá tốt nhất per month |
| Lifetime Standard | ¥18,800 (~$125) | Cao — nhưng lifetime value |
| Premium Forecast | ¥790 (~$5) | Entry-level upsell |

**So sánh Mazii JP pricing:** Cần đối chiếu từ `knowledge-base/product/global.md`.

### 5.3 Post-install Signals — [HYPOTHESIS] 5/10

| Signal | Ước tính | Cơ sở |
|--------|----------|-------|
| App size | **256.4 MB** — RẤT NẶNG | ⚠️ Có thể gây uninstall trên thiết bị ít storage |
| Update frequency | 6 ngày trước (29/03/2026) | ✅ Rất tích cực |
| Rating stability | 4.63 current = 4.63 overall | ✅ Ổn định |
| Crash rate | Không có data | [CẦN DATA] |
| Retention | Không có data | [CẦN DATA] |

**App size 256MB là điểm yếu đáng kể.** So sánh:
- Mazii: ~85MB (ước tính)
- Trung bình app Education: 100-150MB
- Migii gấp ~2x trung bình → rủi ro uninstall cao trên thiết bị cũ

---

## 6. Đối chiếu Knowledge Base

### Từ `knowledge-base/product/global.md`:
- Mazii và Migii cùng thuộc **eUp Group** (developer email: migii@eupgroup.net)
- Migii description ghi rõ tích hợp "Mazii日本語辞書" — đây là cross-promotion trong ecosystem
- JP là **Mature market** cho Mazii (theo KB strategy)

### Từ `knowledge-base/strategy/global.md`:
- Mục tiêu 2026: Revenue growth
- JP market: Mature → cần tối ưu, không mở rộng ồ ạt
- Migii JLPT tập trung segment JLPT — có thể bổ sung cho Mazii (dictionary) thay vì cạnh tranh trực tiếp?

### Từ `knowledge-base/insights/`:
- JLPT season: T5-T7 (thi T7) và T10-T12 (thi T12) → peak demand
- Migii subtitle đang capitalize seasonal: "7月のJLPTに向けて" — Mazii chưa làm điều này

---

## 7. What's New Audit

| Tiêu chí | Đánh giá |
|----------|----------|
| Nội dung | "新機能をリリースし、バグを修正して、ユーザーにより良い体験を提供します。" |
| Dịch | "Phát hành tính năng mới, sửa lỗi, cải thiện trải nghiệm" |
| Đánh giá | ❌ Generic — không highlight feature cụ thể nào. Lãng phí cơ hội keyword + re-engagement |
| Đề xuất | Nên viết: "JLPT 7月対策: 新しいN2模擬試験を追加。読解問題にAI解説機能を搭載。" (cụ thể + keyword) |

---

## 8. Phân tích SWOT (góc nhìn ASO)

### Strengths (Điểm mạnh)
- **Title tối ưu tuyệt vời** — JLPT xuất hiện 2 lần, phủ đầy semantic cluster
- **Subtitle seasonal** — Cập nhật theo JLPT cycle, tạo urgency
- **Description chất lượng cao** — Native Japanese, cấu trúc rõ, social proof, CTA mạnh
- **Localization rộng** — 16 ngôn ngữ
- **Update rất tích cực** — 6 ngày trước
- **Rating tốt** — 4.63★ với 4,860 reviews
- **Cross-ecosystem** — Tích hợp Mazii dictionary

### Weaknesses (Điểm yếu)
- **App size 256MB** — Gấp 2x trung bình → rủi ro uninstall
- **Không có App Preview Video** — Bỏ lỡ conversion element
- **What's New generic** — Lãng phí keyword + engagement opportunity
- **Description chỉ dùng 32%** — Có room mở rộng
- **Bold claim "30 điểm"** — Rủi ro expectation mismatch
- **Pricing range rộng** — ¥790 đến ¥18,800 có thể gây confusion

### Opportunities (Cơ hội cho Migii)
- Thêm App Preview Video demo mock test
- Tạo CPP cho từng level (N5, N3, N1)
- In-App Event cho JLPT 7月
- Mở rộng description cho semantic coverage rộng hơn

### Threats (cho Migii, = cơ hội cho Mazii)
- **App size** có thể bị Store penalty trong tương lai (trend lightweight)
- **JLPT-only focus** — nếu user cần general learning → sẽ rời
- **Bold claim** tạo rủi ro negative reviews nếu không đạt

---

## 9. Insight cho Mazii (đối thủ analysis)

### Migii đang làm tốt hơn Mazii ở đâu (ASO)?

| Yếu tố | Migii | Mazii (ước tính từ KB) | Gap |
|---------|-------|------------------------|-----|
| Title có "JLPT" | ✅ 2 lần | ❌ Không có | **Mazii mất keyword JLPT trong title** |
| Subtitle seasonal | ✅ "7月のJLPTに向けて" | [CẦN CHECK] | Nếu Mazii chưa có → nên học |
| Description JP quality | ✅ Native-level, 6 sections | [CẦN CHECK] | |
| Localization breadth | ✅ 16 ngôn ngữ | [CẦN CHECK] | |
| Update frequency | ✅ 6 ngày trước | [CẦN CHECK] | |

### Mazii có advantage gì hơn Migii (từ KB)?

| Yếu tố | Mazii | Migii | Advantage |
|---------|-------|-------|-----------|
| User base | 5.5M/năm | "Hàng triệu" (ít cụ thể hơn) | Mazii lớn hơn |
| Rating count JP | ~8,200 reviews | 4,860 reviews | Mazii nhiều hơn |
| Core function | Dictionary + đa năng | JLPT-only | Mazii phủ rộng hơn |
| App size | ~85MB (ước tính) | 256MB | **Mazii nhẹ hơn 3x** |
| Ecosystem | Core product | Satellite product | Mazii là hub |

### Actions đề xuất cho Mazii dựa trên Migii analysis

| # | Action | Học từ Migii | Impact | Effort | Priority |
|---|--------|-------------|--------|--------|----------|
| 1 | Thêm "JLPT" vào title hoặc subtitle Mazii JP | Migii có "JLPT" 2 lần trong title → rank cao hơn cho JLPT keywords | CAO | THẤP | **P0** |
| 2 | Cập nhật subtitle theo mùa JLPT | Migii dùng "7月のJLPTに向けて" — seasonal urgency | CAO | THẤP | **P0** |
| 3 | Highlight lợi thế app size nhẹ trong description/screenshots | Migii 256MB vs Mazii ~85MB — differentiator rõ | TRUNG BÌNH | THẤP | **P1** |
| 4 | Tạo CPP "JLPT Prep" riêng trên App Store JP | Migii chiếm segment JLPT → Mazii cần CPP riêng để cạnh tranh | CAO | TRUNG BÌNH | **P1** |
| 5 | Tạo In-App Event cho JLPT T7/2026 trước Migii | Migii chưa có In-App Event (chỉ subtitle seasonal) → first-mover advantage | CAO | TRUNG BÌNH | **P1** |
| 6 | Review cross-promotion: Migii quảng cáo Mazii dictionary | Migii nhắc "Mazii日本語辞書" trong description → tận dụng? Hay rủi ro? | THẤP | THẤP | **P2 (đánh giá)** |

---

## Phụ lục

### A. Raw Metadata Snapshot

```json
{
  "fetch_date": "2026-04-05",
  "store": "apple_app_store",
  "country": "JP",
  "app_id": 1463267540,
  "title": "Migii JLPT: JLPT N5-N1 の試験対策",
  "subtitle": "7月のJLPTに向けて今からスタート",
  "rating": 4.63,
  "rating_count": 4860,
  "price": "Free (IAP ¥790-¥18,800)",
  "version": "5.9.4",
  "last_updated": "2026-03-29",
  "size_mb": 256.4,
  "category": "Education",
  "languages": 16,
  "has_video": false,
  "developer": "Linh Nguyen (eupgroup.net)"
}
```

Đề xuất lưu snapshot: `Raw Data/ASO Snapshots/migii_jlpt_appstore_jp_20260405.json`

### B. Các điểm cần verify thủ công

1. ❓ Screenshots JP: số lượng, có caption, first 3 quality
2. ❓ Keyword field: dùng bao nhiêu ký tự, có trùng title/subtitle
3. ❓ Review reply rate: có reply negative reviews không
4. ❓ CPP: Migii có Custom Product Pages không
5. ❓ In-App Events: có event active không

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: **Standard** (báo cáo nghiên cứu đối thủ, nội bộ) | Ngày: 05/04/2026

### Tổng quan
- **Số lỗ hổng**: 2 Critical, 3 Major, 3 Minor
- **Đánh giá tổng thể**: **Reasonable** (6/10)
- **Tóm tắt 1 dòng**: Metadata audit chất lượng tốt, nhưng quá nhiều [HYPOTHESIS] chưa verify khiến điểm ASO 61/100 không đáng tin cậy — và report bỏ sót vấn đề lớn nhất: Migii cùng ecosystem eUp Group thì phân tích "đối thủ" có ý nghĩa gì?

### Chi tiết phản biện

#### [CRITICAL] 1. Định nghĩa "đối thủ" chưa rõ — Migii và Mazii cùng eUp Group
- **Góc phản biện**: Blind Spots
- **Vấn đề**: Report phát hiện Migii thuộc cùng eUp Group với Mazii (developer email: migii@eupgroup.net), và Migii description quảng cáo tích hợp "Mazii日本語辞書". Nhưng sau phát hiện này, report vẫn xử lý Migii như "đối thủ cạnh tranh" thuần túy — đề xuất "cạnh tranh keyword JLPT với Migii", "tạo CPP riêng để cạnh tranh". Đây là mâu thuẫn logic: nếu cùng ecosystem, thì chiến lược đúng có thể là **phân vai** (Mazii = dictionary, Migii = JLPT) thay vì cạnh tranh chính mình.
- **Tại sao nghiêm trọng**: Nếu leadership phê duyệt actions "cạnh tranh Migii", có thể đang tự cannibalize ecosystem. Budget và effort cạnh tranh nội bộ = lãng phí.
- **Gợi ý**: (1) Hỏi user/Sếp: quan hệ chính xác giữa Mazii và Migii là gì? Cùng team? Cùng company nhưng khác team? (2) Nếu cùng ecosystem → chuyển frame từ "competitive analysis" sang "ecosystem positioning analysis". (3) Actions nên focus vào: phân vai hợp lý, cross-promotion tối ưu, tránh cannibalization — không phải "đánh nhau keyword".

#### [CRITICAL] 2. Điểm ASO 61/100 không đáng tin khi Tầng 2 gần như không có data
- **Góc phản biện**: Logic & Data Integrity
- **Vấn đề**: Tầng 2 (Visual & Conversion) chiếm 25/100 điểm. Report chấm 12/25 nhưng thực tế:
  - Screenshots: không có data → chấm "?" — nhưng vẫn tính vào tổng
  - Icon: "cần xem trực tiếp" — chấm 3/5 không có cơ sở
  - Video: 0/5 — đây là con số chính xác duy nhất

  Vậy 12/25 đến từ đâu? Nếu screenshot không đánh giá được (chiếm 10/25), thì điểm Tầng 2 thực tế chỉ dựa trên 15 điểm khả dụng, và đang chấm 12/15. Tổng điểm 61/100 bị sai lệch vì đang trộn data thật với data giả định.
- **Tại sao nghiêm trọng**: Điểm tổng 61 xuất hiện ngay đầu report, tạo "anchor" cho tất cả nhận xét sau. Nếu screenshots thực tế tốt (8/10), tổng tăng lên 67. Nếu xấu (2/10), tổng giảm xuống 55. Biên dao động ±6 điểm là rất lớn.
- **Gợi ý**: (1) Ghi rõ "Điểm tổng 61/100 là ước tính sơ bộ — Tầng 2 thiếu data visual, biên dao động ±6 điểm". (2) Tách riêng: "Điểm các hạng mục có data: 49/75 (65%). Điểm hạng mục thiếu data: [CẦN VERIFY]".

#### [MAJOR] 3. Subtitle chấm 7/7 (full) nhưng chưa xét rủi ro
- **Góc phản biện**: Second-order Effects
- **Vấn đề**: Subtitle "7月のJLPTに向けて今からスタート" được chấm full 7/7. Đúng là seasonal CTA rất hay. Nhưng report không xét:
  - Subtitle này hết hạn sau T7/2026. Nếu không update kịp → "7月のJLPT" vẫn hiện sau kỳ thi → outdated, giảm trust
  - Subtitle seasonal nghĩa là phải cập nhật ít nhất 2 lần/năm (T5 cho kỳ T7, T10 cho kỳ T12). Đây là effort recurring
  - Subtitle bỏ mất cơ hội secondary keyword vĩnh viễn (vd: "JLPT模擬試験で実力を試そう") vì dùng cho seasonal CTA
- **Tại sao nghiêm trọng**: Nếu Mazii copy tactic này mà không plan recurring update, subtitle sẽ outdated và phản tác dụng.
- **Gợi ý**: Ghi nhận subtitle seasonal là điểm mạnh nhưng thêm caveat: "Đòi hỏi cập nhật ít nhất 2 lần/năm. Nếu Mazii áp dụng, cần process đảm bảo update đúng hạn."

#### [MAJOR] 4. "Mazii ~85MB (ước tính)" — con số này đến từ đâu?
- **Góc phản biện**: Logic & Data Integrity
- **Vấn đề**: Report so sánh "Migii 256MB vs Mazii ~85MB" và kết luận "Mazii nhẹ hơn 3x". Nhưng 85MB là "ước tính" — không có nguồn. Nếu Mazii thực tế 150MB thì advantage chỉ còn 1.7x, narrative thay đổi đáng kể.
- **Gợi ý**: Fetch chính xác Mazii app size qua iTunes API: `fetch_itunes.py lookup [MAZII_ID] --country JP` — thay vì ước tính.

#### [MAJOR] 5. Localization 5/5 — chưa verify chất lượng 16 ngôn ngữ
- **Góc phản biện**: Blind Spots
- **Vấn đề**: Report chấm 5/5 localization vì "16 ngôn ngữ". Nhưng số lượng ngôn ngữ ≠ chất lượng localization. Có thể 14/16 ngôn ngữ chỉ là machine translation chất lượng thấp. Report chỉ verify JP (tốt) — còn 15 ngôn ngữ khác thì sao? Và quan trọng hơn: "MY" (Burmese/Malay?) có phải thị trường JLPT lớn không? Localize cho Nepali có ý nghĩa ASO gì nếu volume search ở Nepal gần 0?
- **Gợi ý**: (1) Chấm localization dựa trên chất lượng JP (đã verify) + coverage % markets có volume — không phải tổng số ngôn ngữ. (2) Ghi rõ "5/5 chỉ dựa trên JP locale, chưa verify 15 ngôn ngữ còn lại".

#### [MINOR] 6. Description chấm 5/5 nhưng chỉ dùng 32% quota
- **Góc phản biện**: Logic & Data Integrity
- **Vấn đề**: Chấm full 5/5 cho description nhưng ngay sau đó ghi "chỉ dùng 32% quota — có room mở rộng". Nếu có room mở rộng, nghĩa là chưa tối ưu hoàn toàn — sao lại full điểm? Mặc dù Apple không index description, description ngắn vẫn thiếu cơ hội cho semantic signals mà AI Tags dựa vào.
- **Gợi ý**: Giảm xuống 4/5, ghi "Chất lượng nội dung xuất sắc, nhưng chỉ tận dụng 32% quota — thiếu cơ hội mở rộng semantic coverage cho AI Tags".

#### [MINOR] 7. Report thiếu phần Executive Summary và First Impression
- **Góc phản biện**: Blind Spots
- **Vấn đề**: Report nhảy thẳng vào điểm số mà không có:
  - Executive Summary: ai phân tích, ai yêu cầu, tóm tắt nhanh, lưu ý chính
  - First Impression: nếu là user JP search "JLPT" và thấy Migii, ấn tượng đầu tiên là gì? Họ mường tượng app này giải quyết vấn đề gì?

  Thiếu 2 phần này khiến report kém thực tế — chỉ đánh giá kỹ thuật ASO mà quên góc nhìn user.
- **Gợi ý**: Thêm Executive Summary đầu report và phần "First Impression Assessment" — mô tả trải nghiệm user khi nhìn thấy listing lần đầu.

#### [MINOR] 8. Pricing analysis thiếu so sánh direct
- **Góc phản biện**: Blind Spots
- **Vấn đề**: Report liệt kê pricing Migii (¥4,080-¥18,800) và ghi "cần đối chiếu Mazii JP pricing từ KB" nhưng KB không có con số cụ thể cho JP. Vậy so sánh pricing đang dang dở — vi phạm nguyên tắc "không báo cáo thông tin dang dở".
- **Gợi ý**: Đánh lẽ ra phải AskUserQuestion: "Mazii JP pricing cụ thể là bao nhiêu?" trước khi viết section này.

### Pre-mortem: 3 kịch bản nếu Mazii hành động theo report này

1. **"Cannibalization nội bộ"** (Xác suất: CAO nếu cùng ecosystem)
   - Nguyên nhân: Mazii tối ưu keyword JLPT, tạo CPP JLPT → tranh ranking với Migii JLPT → cả 2 app cùng eUp Group giảm ranking vì split audience
   - Dấu hiệu cảnh báo sớm: Sau khi Mazii thêm "JLPT" vào title, Migii JLPT mất rank cho cùng keyword

2. **"Subtitle outdated"** (Xác suất: TRUNG BÌNH)
   - Nguyên nhân: Mazii copy tactic subtitle seasonal nhưng quên update sau T7/2026. Subtitle "7月のJLPTに向けて" vẫn hiện tháng 8 → user thấy outdated → giảm trust
   - Dấu hiệu cảnh báo sớm: Tháng 8 vẫn thấy subtitle "7月" trên listing

3. **"Đầu tư sai hướng vì thiếu visual data"** (Xác suất: TRUNG BÌNH)
   - Nguyên nhân: Report kết luận Migii ASO "trung bình" (61/100) nhưng thực tế screenshots có thể rất tốt. Mazii đánh giá thấp Migii → không đầu tư đủ vào cạnh tranh visual → mất CTR
   - Dấu hiệu cảnh báo sớm: Sau khi verify screenshots, điểm Tầng 2 tăng đáng kể (>18/25)

### Cognitive Bias Check
- **Anchoring Bias**: Điểm 61/100 neo toàn bộ nhận xét — nhưng con số này thiếu data Tầng 2 nên unreliable
- **Fundamental Attribution Error**: Report quy "Migii rank cao cho JLPT" cho metadata tốt — nhưng có thể do paid ads, brand recognition, hoặc cross-promotion từ Mazii app
- **Confirmation Bias**: Report có xu hướng tìm điểm yếu của Migii (size nặng, What's New generic) nhiều hơn điểm mạnh — có thể vì frame "đối thủ" thay vì "đồng minh ecosystem"

### Kill Question

> **Nếu Mazii và Migii cùng thuộc eUp Group, thì chiến lược ASO tối ưu là "hai app cạnh tranh cùng keyword" hay "hai app phân vai bổ sung nhau" — và actions nào trong report này sẽ thay đổi hoàn toàn nếu đáp án là phương án thứ 2?**
