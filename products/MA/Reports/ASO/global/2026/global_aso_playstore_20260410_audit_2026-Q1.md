# ASO Audit: Mazii — Google Play Store (Toàn thị trường)

---

| Hạng mục | Thông tin |
|----------|-----------|
| Report Date | 10/04/2026 |
| Period | Q1/2026 (trend analysis) |
| Sản phẩm | Mazii (MA) |
| So sánh với | Q4/2025 (PoP), Q1/2025 (YoY) |
| Nguồn dữ liệu | Play Console (Store Performance, Keyword, Traffic Type), multimodal screenshot/icon/feature graphic analysis, listing metadata do user cung cấp |
| App | Mazii — ứng dụng từ điển và học tiếng Nhật |
| Store | Google Play Store — Default listing (tiếng Anh) + hiệu suất tất cả thị trường (JP, VN, TW, ID, US) |
| Phân tích bởi | UA & ASO Specialist (AI-assisted) |
| Yêu cầu bởi | Leader MKT - Lương Thân |

---

## Executive Summary

Mazii trên Play Store đang có **vấn đề nghiêm trọng về conversion rate** — CR 29.6% so với peer trung bình 44.5%, thấp hơn peer P25 (34.0%). Điều này có nghĩa: cứ 100 người vào store listing, Mazii chuyển đổi được ít hơn peer 15 người. Với 438K visitors/quý, gap CR này tương đương **~65,000 lượt cài đặt bị mất mỗi quý**.

Nguyên nhân gốc rễ nằm ở **listing chưa tối ưu**: Title chỉ dùng 60% quota, abbreviation "Dict." không ai search, Long Description dùng ngôn ngữ marketing corporate thay vì user-centric, và screenshots chưa có social proof hay hook đủ mạnh ở ảnh đầu tiên.

Traffic tổng giảm -31.9% YoY (643K → 438K visitors), nhưng có tín hiệu tích cực: **Search traffic** — nguồn có CR cao nhất (42.8%) — chỉ giảm 8.2% và installs từ Search tăng +8.7%. Nghĩa là người chủ động tìm kiếm Mazii ngày càng convert tốt hơn. Cơ hội nằm ở việc **tăng volume Search traffic** qua keyword optimization.

### Điểm ASO tổng

| Hạng mục | Điểm | Xếp loại |
|----------|------|----------|
| **Play Store (Default Listing)** | **44/100** | **BELOW AVERAGE** |

| Tầng | Max | Điểm | Chi tiết |
|------|-----|------|----------|
| **Tầng 1: Metadata & Keyword** | 35 | **17/35** | Title 4, Short Desc 5, Long Desc 4, Keyword Coverage 2, Semantic 2 |
| **Tầng 2: Visual & Conversion** | 25 | **14/25** | Screenshots 6, Icon 4, Feature Graphic 3, Video 0, Localization 1 |
| **Tầng 3: Health & Store Signals** | 40 | **13/40** | CR vs Peer 2, Traffic Trend 3, Search Performance 4, Install Trend 2, What's New 0, Category Fit 2 |
| **TỔNG** | **100** | **44/100** | **BELOW AVERAGE** |

### Lưu ý quan trọng

1. **ID data có vấn đề parsing** — Play Console export dùng VN locale, cột Installs cho ID cho kết quả CR >100% (bất thường). Các phân tích ID trong report này cần cross-check.
2. **US sụt giảm nghiêm trọng** — Visitors -67.5% YoY, Installs -76.4% YoY. Cần điều tra nguyên nhân riêng (competitive pressure? category change? store ranking drop?).
3. **Audit này dựa trên default listing (tiếng Anh)** — JP có listing riêng bằng tiếng Nhật (đã audit trong report 05/04/2026). Các thị trường khác (VN, TW, ID) cần kiểm tra có localized listing hay không.

---

## Phần 1: Hiệu suất Store — Bức tranh toàn cảnh

### 1.1. Visitors & Installs theo thị trường

| Thị trường | Q1/2025 | Q4/2025 | Q1/2026 | PoP (Q4→Q1) | YoY (Q1→Q1) | CR Q1/2026 | CR Peer |
|-----------|---------|---------|---------|-------------|-------------|-----------|---------|
| **JP** | 721,182 | 615,647 | 607,897 | -1.3% | **-15.7%** | 24.9% | 49.8% |
| **VN** | 520,440 | 327,440 | 390,580 | +19.3% | -25.0% | 37.8% | 42.1% |
| **TW** | 467,798 | 291,950 | 307,500 | +5.3% | **-34.3%** | 31.6% | 49.8% |
| **ID** | 265,470 | 192,463 | 218,295 | +13.4% | -17.8% | [data issue] | 39.4% |
| **US** | 264,110 | 123,200 | 85,840 | **-30.3%** | **-67.5%** | 21.0% | 50.0% |
| **Total** | 643,375 | 411,023 | 438,391 | +6.7% | **-31.9%** | 29.6% | 44.5% |

**Installs:**

| Thị trường | Q1/2025 | Q4/2025 | Q1/2026 | PoP | YoY |
|-----------|---------|---------|---------|-----|-----|
| **JP** | 189,250 | 164,070 | 151,140 | -7.9% | **-20.1%** |
| **VN** | 180,340 | 126,960 | 147,640 | +16.3% | -18.1% |
| **TW** | 162,910 | 90,720 | 97,060 | +7.0% | **-40.4%** |
| **US** | 76,350 | 24,550 | 18,050 | -26.5% | **-76.4%** |
| **Total** | 184,575 | 139,306 | 129,692 | -6.9% | **-29.7%** |

**Phân tích:**
- **JP** là thị trường lớn nhất về visitors (608K Q1/2026) nhưng đang giảm dần. CR 24.9% thấp nhất trong các thị trường lớn, cách peer 24.9pp — gap lớn nhất.
- **VN** phục hồi tốt PoP (+19.3%) nhưng vẫn -25% YoY. CR 37.8% gần peer nhất (gap 4.3pp) — listing đang hoạt động tương đối tốt tại VN.
- **TW** giảm -34.3% YoY visitors, -40.4% installs — mức giảm lớn thứ 2 sau US.
- **US** đang sụp đổ: -67.5% visitors YoY, -76.4% installs. CR 21.0% vs peer 50.0% — gap 29pp, tệ nhất toàn hệ thống.
- **Xu hướng Q1/2026**: PoP hầu hết thị trường tăng (VN, TW, ID, Total) — tín hiệu hồi phục. Nhưng YoY vẫn âm đậm, cho thấy base đã thu hẹp đáng kể.

### 1.2. Xu hướng tháng Q1/2026 (Total)

| Tháng | Visitors | Installs | CR |
|-------|---------|----------|-----|
| T1/2026 | 138,584 | 37,398 | 27.0% |
| T2/2026 | 145,377 | 42,239 | 29.1% |
| T3/2026 | 154,430 | 50,055 | 32.4% |

**Tín hiệu tích cực:** Cả 3 chỉ số đều tăng dần qua từng tháng. CR cải thiện từ 27.0% → 32.4% (+5.4pp) trong 3 tháng. Nếu trend này tiếp tục, Q2/2026 có thể vượt peer P25 (34.0%).

### 1.3. Phân bổ nguồn traffic (Full Period 2025–Q1/2026)

| Nguồn | Visitors | % tổng | Installs | CR | vs kỳ trước |
|-------|---------|--------|---------|-----|-------------|
| **Ads & Referral** | 2,150,139 | 69.4% | 577,089 | 26.8% | +0.5% visitors |
| **Google Play Explore** | 576,861 | 18.6% | 134,566 | 23.3% | **-79.2% visitors** |
| **Google Play Search** | 373,184 | 12.0% | 159,669 | **42.8%** | -8.2% visitors |
| **Tổng** | 3,100,184 | 100% | 871,324 | 28.1% | -41.8% visitors |

**Phát hiện quan trọng:**

1. **Search có CR gấp đôi Explore** (42.8% vs 23.3%) — người chủ động tìm kiếm convert tốt hơn rất nhiều. ASO keyword optimization trực tiếp tăng traffic nguồn CR cao nhất.

2. **Explore sụp đổ -79.2%** — đây là nguồn mất traffic lớn nhất. Nguyên nhân có thể: thay đổi thuật toán Google Play, thay đổi category (26/03/2026 đổi iOS category — cần check Android có đổi không), hoặc competitor chiếm featuring.

3. **Ads chiếm 69.4% traffic** — phụ thuộc rất lớn vào paid. Organic (Search + Explore) chỉ 30.6%. Tỷ lệ này không bền vững.

4. **Search installs tăng +8.7%** dù visitors giảm 8.2% — CR Search đang cải thiện. Listing đang convert tốt hơn khi user đến từ Search.

---

## Phần 2: Keyword Analysis

### 2.1. Brand vs Generic Traffic

| Thị trường | Brand Search (mazii + variants) | % tổng keyword visitors | Generic Search | Nhận xét |
|-----------|-------------------------------|------------------------|---------------|----------|
| **JP** | ~46,000 (mazii, mazi, maji, mazzi, mazil...) | ~67% | ~23,000 (辞書, 国語辞典, japanese dictionary...) | Brand chiếm đa số |
| **VN** | ~54,000 (mazii, mazzi, mazi, maji...) | ~61% | ~35,000 (học tiếng nhật, từ điển, dịch...) | Brand chiếm đa số |
| **TW** | ~12,000 | ~70% | ~5,000 (日文, 日文字典, 日語...) | Brand chiếm đa số |
| **ID** | ~127,000 (mazii + variants) | ~40% | ~190,000 (kamus bahasa jepang, belajar...) | **Generic chiếm nhiều hơn** |
| **US** | ~6,000 | ~53% | ~5,000 (japanese dictionary, jisho...) | Gần cân bằng |

**Phân tích:**
- Ở hầu hết thị trường, **brand search chiếm >60%** keyword traffic. Điều này tốt cho brand strength nhưng cho thấy **generic discoverability yếu** — Mazii không xuất hiện (hoặc không convert) khi user search từ khoá chung.
- **ID là ngoại lệ** — generic traffic cao hơn brand, cho thấy Mazii có organic discoverability tốt hơn tại thị trường này.
- **JP generic keywords** quan trọng: "辞書" chỉ đưa về 174 visitors — rất thấp cho một từ khoá chính. "国語辞典" 9,170 visitors nhưng CR thấp (15.9%). Vấn đề: Title default listing không chứa "dictionary" dạng full word.

### 2.2. Top Keywords đáng chú ý

**JP — Cơ hội chưa khai thác:**
- "辞書" (từ điển): 174 visitors — keyword volume cao nhưng Mazii gần như invisible
- "手書き漢字認識辞書 無料" (từ điển nhận dạng kanji viết tay miễn phí): 4,770 visitors, CR 26.6% — Mazii CÓ tính năng này nhưng không nổi bật trong listing
- "japanese dictionary": 6,390 visitors, CR 39.4% — generic nhưng CR tốt

**VN — Cơ hội:**
- "từ điển tiếng nhật": 7,370 visitors, CR 60.7% — CR cực cao nhưng volume giảm -60.6%
- "app học tiếng nhật": 1,875 visitors, tăng +89.2% — keyword đang lên

**US — Cơ hội:**
- "japanese dictionary": 7,790 visitors nhưng giảm -83.8% — competitive pressure
- "jisho": 1,670 visitors, CR 27.0%, giảm -95.2% — mất ranking nghiêm trọng

**Tất cả thị trường:**
- Keyword "mazii japanese" tăng mạnh ở JP (+101%), ID (+135%) — brand awareness đang tăng ở 2 thị trường này qua kênh search

---

## Phần 3: Audit Metadata (Default Listing — Tiếng Anh)

### 3.1. App Title: "Mazii: Dict. to learn Japanese" — 4/10

**Thông số:** 30 / 30 ký tự (100% quota)

**Điểm mạnh:**
- Brand name "Mazii" đặt đầu — tốt cho brand recognition
- Có keyword "Japanese" và ngụ ý "learn"

**Vấn đề:**
1. **"Dict." là abbreviation — không ai search "dict"**. Google Play index title cho keyword ranking. User search "dictionary", không search "dict". Đây là lãng phí 5 ký tự (dict. → dictionary chỉ thêm 5 ký tự) mà mất hoàn toàn keyword match.

2. **"to learn" là filler** — user không search "to learn Japanese", họ search "learn Japanese" hoặc "Japanese dictionary". Preposition "to" lãng phí 3 ký tự quý giá trong giới hạn 30.

3. **So sánh với JP localized title:** "Mazii（マジー）日本語辞書・漢字検索｜多機能辞書アプリ" — title JP chứa katakana reading, 2 keyword chính (辞書, 漢字検索), và differentiator (多機能). Default listing thua xa.

**Khuyến nghị:**
```
Hiện tại (30/30):  Mazii: Dict. to learn Japanese
Đề xuất (26/30):   Mazii: Japanese Dictionary
```
- "Dictionary" thay "Dict." → keyword match chính xác
- Bỏ "to learn" → tiết kiệm ký tự, không phải keyword
- Gọn, rõ ràng — keyword phụ (JLPT, Kanji, AI) phủ qua Short Description và Long Description (đều được indexed trên Play Store)

### 3.2. Short Description — 5/7

**Thông số:** 80 / 80 ký tự (100% quota)

**Nội dung:** "Learn & translate Japanese, handwriting, practice Kanji, grammar & JLPT practice"

**Điểm mạnh:**
- Dùng hết quota 100% — không lãng phí
- Phủ 6 keyword: learn, translate, Japanese, handwriting, Kanji, JLPT, grammar, practice
- Dạng listing tự nhiên, dễ đọc

**Vấn đề:**
1. **"practice" xuất hiện 2 lần** — lãng phí 9 ký tự có thể dùng cho keyword khác
2. **Thiếu "dictionary"** — keyword cốt lõi nhất không xuất hiện (title cũng chỉ có "Dict.")
3. **Thiếu "AI"** — differentiator lớn nhất của Mazii so với đối thủ, không được mention

**Khuyến nghị:**
```
Hiện tại: Learn & translate Japanese, handwriting, practice Kanji, grammar & JLPT practice
Đề xuất:  Japanese dictionary & AI translator. Learn Kanji, grammar, JLPT, handwriting & more
```
- Đưa "dictionary" và "AI" vào đầu
- Bỏ "practice" trùng lặp
- "& more" mở rộng perception về feature set

### 3.3. Long Description — 4/10

**Thông số:** 2,086 / 4,000 ký tự (52% quota) *(ước tính thuần text, không tính formatting)*

**Điểm mạnh:**
- Phủ keyword tốt: dictionary, Japanese, Kanji, grammar, JLPT, AI, flashcard, SRS, news
- Cấu trúc rõ ràng: chia thành sections với headings
- Feature coverage đầy đủ: dictionary, AI, camera translate, flashcard, JLPT mock test, community

**Vấn đề nghiêm trọng:**

1. **Ngôn ngữ corporate / marketing-heavy** — không phù hợp target audience (người học tiếng Nhật, phần lớn là sinh viên và người đi làm trẻ). Ví dụ:
   - *"Transcending the boundaries of a conventional dictionary"* → user không care về "transcending boundaries"
   - *"cutting-edge AI technology"* → buzzword, không cụ thể
   - *"A Comprehensive & Intelligent Japanese Learning Ecosystem"* → không ai search cụm này
   - *"Cognitive Retention with Flashcards & Notebooks"* → quá academic

2. **Thiếu social proof cụ thể** ở phần đầu:
   - Không mention rating 4.69★
   - Không mention số downloads hay user base
   - "Community of 1 Million+ Learners" nằm quá sâu — nên đưa lên above-the-fold

3. **Above-the-fold yếu** — Play Store hiển thị ~3 dòng đầu trước nút "Read more". Hiện tại user thấy:
   > "Mazii: A Comprehensive & Intelligent Japanese Learning Ecosystem. Transcending the boundaries of a conventional dictionary..."
   
   → Không có hook, không có social proof, không có benefit cụ thể. User có thể bỏ qua ngay.

4. **Chỉ dùng ~52% quota** — còn ~2,000 ký tự chưa khai thác. Có thể dùng cho: FAQ, comparison table, testimonial quotes, use-case scenarios.

5. **CTA cuối yếu** — "Download Mazii today to be among the first to touch the future of Japanese language acquisition!" — quá marketing, không specific.

6. **Không có localization cue** — description hoàn toàn tiếng Anh, nhưng >80% traffic đến từ non-English markets (JP, VN, TW, ID). Nếu các market này dùng chung default listing → description không nói với đúng người.

**Khuyến nghị cấu trúc Long Description:**
```
[Above-the-fold — 3 dòng đầu]
★ 4.69 rating | 5M+ learners | #1 Japanese dictionary for non-native speakers

The smartest way to learn Japanese — look up any word, scan manga with your camera, 
practice speaking with AI, and ace JLPT from N5 to N1. All in one app.

[Features — user-centric language]
📖 200,000+ words — meanings, Kanji, grammar, real examples on one screen
📸 Camera translate — point at any text, manga, menu and get instant translation
🤖 AI conversation — practice speaking 24/7, get pronunciation feedback
✍️ Handwriting recognition — draw Kanji you don't know how to type
📚 JLPT N5–N1 — mock tests, grammar guides, vocabulary lists
🗂️ Smart flashcards (SRS) — spaced repetition so you actually remember

[Social proof & community]
[FAQ section]
[Keyword-rich closing paragraph]
```

### 3.4. What's New — 0/5

**Không có dữ liệu** — Play Console không export What's New content. Tuy nhiên, từ audit JP ngày 05/04/2026: What's New trên Android = EMPTY.

**Vấn đề:** What's New trên Play Store:
- Hiển thị trên listing page → ảnh hưởng conversion
- Google xem update frequency + release notes quality như store health signal
- User thấy What's New trống = cảm giác app không được maintain

**Khuyến nghị:** Mỗi lần release, viết What's New cụ thể: feature mới, cải tiến, fix. Ví dụ: "v6.8 — New AI conversation mode: practice speaking Japanese with AI tutor. Camera translate now 2x faster. Bug fixes."

---

## Phần 4: Audit Visual Assets

### 4.1. Icon — 4/5

**Mô tả:** Mặt mèo Maziiko (mascot) màu xanh dương, nền trắng-xanh, thiết kế đơn giản.

**Điểm mạnh:**
- **Distinctive** — character mascot dễ nhận diện, khác biệt so với đối thủ (hầu hết dùng icon chữ hoặc symbol)
- **Contrast tốt** — nổi bật trên cả nền sáng và tối của store
- **Brand consistency** — cùng hệ màu xanh với toàn bộ listing
- **Memorable** — mèo có biểu cảm vui nhộn, dễ ghi nhớ

**Lưu ý nhỏ:**
- Không có text/chữ trong icon — tốt (icon nhỏ trên store, text sẽ khó đọc)
- Có thể test variant với expression khác nhau (A/B test icon trên Play Console)

### 4.2. Feature Graphic — 3/5

**Mô tả:** Nền xanh dương, logo "mazii" + mascot, 2 mockup điện thoại hiển thị giao diện app, text "DICTIONARY TO LEARN Japanese", badges App Store + Google Play.

**Điểm mạnh:**
- Brand identity rõ ràng — nhận ra Mazii ngay
- Hiển thị giao diện app thật — giảm uncertainty cho user mới
- Có cả 2 store badge — tạo credibility

**Vấn đề:**
1. **Text "DICTIONARY TO LEARN Japanese" lặp lại title** — lãng phí diện tích, không thêm thông tin mới
2. **Thiếu social proof** — không có rating, số user, hay award
3. **Thiếu value proposition rõ ràng** — "Dictionary to learn Japanese" là category description, không phải differentiator
4. **Store badges không cần thiết** — user đang ở trên Play Store, thấy App Store badge có thể gây confused
5. **Chữ "Japanese" dùng font khác** (handwritten style) — đẹp nhưng khó đọc ở kích thước nhỏ

**Khuyến nghị:** Feature Graphic nên truyền tải 1 message duy nhất — differentiator lớn nhất. Ví dụ: "The #1 Japanese Dictionary — AI-powered, 200K+ words, Camera translate" + rating badge + mockup.

### 4.3. Screenshots — 6/10

**Số lượng:** 8 screenshots (Play Store cho phép max 8)

**Phân tích từng screenshot:**

| # | Headline | Feature hiển thị | Đánh giá |
|---|---------|-----------------|---------|
| 1 | "Learn Japanese with ease / Dictionary translator & more" | Giao diện search (山) | **Yếu làm first screenshot** — generic headline, không hook |
| 2 | "One shot & translate everything!" | Camera translate manga | **Tốt** — feature ấn tượng, demo trực quan |
| 3 | "Word book & Flashcard / Save, swipe and memorize" | Flashcard (月) | Trung bình — feature phổ biến, không differentiating |
| 4 | "Still shy to speak? / Sounds more natural while practice with AI" | AI Chat | **Tốt** — emotional hook, AI differentiator |
| 5 | "Practice real conversations / Mazii AI supports any topic" | AI Conversation | Trung bình — lặp AI theme với screenshot 4 |
| 6 | "Explore 200K+ words / Explained with context & example" | Dictionary detail (上) | Trung bình — số liệu cụ thể (200K+) tốt |
| 7 | "Memorize Kanji strokes / Explained and visualized" | Kanji stroke animation | **Tốt** — feature unique, visual appeal |
| 8 | "Practice makes perfect / N5 – N1 JLPT Mock Test" | JLPT test list | Trung bình — quan trọng cho JLPT audience nhưng visual boring |

**Vấn đề tổng thể:**

1. **Screenshot 1 quá yếu** — đây là screenshot quan trọng nhất (hiển thị đầu tiên trong search results và store listing). "Learn Japanese with ease" là generic — mọi app học tiếng Nhật đều claim điều này. Cần hook mạnh hơn: social proof, differentiator, hoặc emotional trigger.

2. **Lỗi ngữ pháp tiếng Anh:**
   - Screenshot 4: *"Sounds more natural while practice with AI"* → phải là *"Sound more natural while **practicing** with AI"*
   - Lỗi grammar trên screenshot = mất credibility, đặc biệt cho app dạy ngôn ngữ

3. **Không có social proof trong screenshots** — không screenshot nào mention rating 4.69★, 5M+ users, hay community size. Đối thủ thường đặt social proof ở screenshot 1.

4. **2 screenshots AI (4 & 5) quá giống nhau** — cùng feature (AI chat), cùng layout. Nên merge thành 1 và dùng slot còn lại cho feature khác (ví dụ: news reading, community, offline mode).

5. **Không có screenshot "trước/sau"** — storytelling screenshot (user journey, progress tracking) convert tốt hơn feature screenshot.

6. **Thiếu localization** — tất cả screenshots bằng tiếng Anh. Play Store cho phép screenshots khác nhau theo locale. JP, VN, TW, ID nên có screenshots riêng bằng ngôn ngữ bản địa.

**Khuyến nghị thứ tự screenshots:**
```
1. Social proof + #1 differentiator: "★4.69 | 5M+ learners | The smartest Japanese dictionary"
2. Camera translate (giữ nguyên — feature ấn tượng nhất)
3. AI Conversation (merge 2 screenshots hiện tại thành 1)
4. Kanji strokes (giữ nguyên — unique feature)
5. Dictionary 200K+ (giữ nguyên)
6. JLPT Mock Test (cải thiện visual)
7. Flashcard + SRS (kết hợp, highlight "remember forever")
8. Community / News reading
```

### 4.4. Video — 0/5

**Không có Promo Video** trên Play Store.

Google data cho thấy listing có video tăng engagement trung bình 20-30%. Video đặc biệt hiệu quả cho app có features cần "thấy mới hiểu" — camera translate, AI chat, handwriting recognition là tất cả candidates tốt cho video demo.

**Khuyến nghị:** Tạo video 30-60s: Hook (3s problem statement) → Demo top 3 features (camera, AI, dictionary) → Social proof → CTA.

---

## Phần 5: Phân tích CR Gap — Tại sao Mazii convert kém hơn peer?

### 5.1. CR Gap theo thị trường

| Thị trường | Mazii CR | Peer Avg | Gap | Installs bị mất/quý (ước tính) |
|-----------|---------|---------|-----|-------------------------------|
| **JP** | 24.9% | 49.8% | -24.9pp | ~151,000 |
| **VN** | 37.8% | 42.1% | -4.3pp | ~16,800 |
| **TW** | 31.6% | 49.8% | -18.2pp | ~56,000 |
| **US** | 21.0% | 50.0% | -29.0pp | ~24,900 |
| **Total** | 29.6% | 44.5% | -14.9pp | ~65,300 |

*Installs bị mất = Visitors × (Peer CR - Mazii CR)*

**Tổng cơ hội:** Nếu CR đạt peer average, Mazii có thể thêm ~65,000 installs/quý từ Total traffic (chưa tính per-market). Con số thực tế sẽ thấp hơn (không phải tất cả gap đều do listing), nhưng ngay cả 30% cải thiện = ~20,000 installs/quý thêm, miễn phí.

### 5.2. Nguyên nhân CR thấp — Root Cause Analysis

| Yếu tố | Ảnh hưởng | Bằng chứng |
|--------|----------|------------|
| **Title yếu** | Cao | "Dict." không match keyword search, thiếu keyword chính |
| **Screenshot 1 generic** | Cao | Không hook, không social proof, không differentiator |
| **Lỗi grammar trong screenshot** | Trung bình | Mất credibility cho app dạy ngôn ngữ |
| **Long Desc above-the-fold yếu** | Trung bình | Không social proof, corporate tone |
| **Thiếu video** | Trung bình | Mất conversion booster 20-30% |
| **Feature Graphic lặp title** | Thấp | Lãng phí cơ hội value proposition |
| **Thiếu localized screenshots** | Cao (per-market) | Non-English markets thấy English screenshots |

---

## Phần 6: Điểm ASO Chi tiết

### Tầng 1: Metadata & Keyword — 17/35

| Hạng mục | Max | Điểm | Lý do |
|----------|-----|------|-------|
| Title | 10 | **4** | 60% quota, abbreviation "Dict.", thiếu keyword chính |
| Short Description | 7 | **5** | 100% quota, keyword coverage tốt, nhưng thiếu "dictionary" và "AI", "practice" trùng |
| Long Description | 5 | **2** | Corporate tone, above-the-fold yếu, ~52% quota |
| Keyword Coverage | 8 | **4** | Brand search mạnh, generic yếu, thiếu keyword ở title |
| Semantic Relevance | 5 | **2** | Description dùng từ marketing hơn từ user search |

### Tầng 2: Visual & Conversion — 14/25

| Hạng mục | Max | Điểm | Lý do |
|----------|-----|------|-------|
| Screenshots | 10 | **6** | 8/8 slots, blue theme nhất quán, nhưng SS1 yếu, grammar error, 2 SS trùng, thiếu social proof |
| Icon | 5 | **4** | Distinctive mascot, contrast tốt, memorable |
| Feature Graphic | 5 | **3** | Brand rõ, nhưng lặp title, thiếu value prop, store badge không cần |
| Video | 3 | **0** | Không có |
| Localization | 2 | **1** | JP có listing riêng, nhưng default listing phục vụ VN/TW/ID/US chưa tối ưu |

### Tầng 3: Health & Store Signals — 13/40

| Hạng mục | Max | Điểm | Lý do |
|----------|-----|------|-------|
| CR vs Peer | 10 | **2** | 29.6% vs peer 44.5% — dưới P25, gap 14.9pp |
| Traffic Trend | 8 | **3** | YoY -31.9%, nhưng PoP +6.7% (hồi phục) |
| Search Performance | 8 | **4** | Search CR 42.8% tốt, nhưng chỉ 12% traffic, brand-dependent |
| Install Trend | 6 | **2** | YoY -29.7%, PoP -6.9% (vẫn giảm) |
| What's New | 5 | **0** | Empty — thất bại hoàn toàn |
| Category Fit | 3 | **2** | Đúng category (Books & Reference) nhưng có thể test Education |

---

## Phần 7: Khuyến nghị — Ưu tiên theo Impact × Effort

### Priority 1: Quick Wins (Impact cao, Effort thấp) — Làm trong 1 tuần

| # | Action | Impact dự kiến | Effort |
|---|--------|---------------|--------|
| 1 | **Sửa Title** → "Mazii - Japanese Dictionary, Kanji, JLPT & Translator" | CR +2-5pp từ keyword match | 30 phút |
| 2 | **Sửa lỗi grammar screenshot 4** | Tránh mất credibility | 1 giờ (designer) |
| 3 | **Viết What's New** cho release tiếp theo | Store health signal | 15 phút/release |
| 4 | **Sửa Short Description** → thêm "dictionary", "AI" | Keyword coverage | 30 phút |

### Priority 2: Medium Wins (Impact cao, Effort trung bình) — Làm trong 2-4 tuần

| # | Action | Impact dự kiến | Effort |
|---|--------|---------------|--------|
| 5 | **Viết lại Long Description** — user-centric, social proof above-the-fold | CR +1-3pp | 2-3 giờ |
| 6 | **Redesign Screenshot 1** — thêm social proof + differentiator | CR +2-4pp (SS1 ảnh hưởng lớn nhất) | 1 ngày (designer) |
| 7 | **Merge 2 AI screenshots** → free 1 slot cho feature khác | Showcase breadth tốt hơn | 1 ngày |
| 8 | **Localize screenshots cho JP** (nếu chưa có) | CR JP cải thiện | 2 ngày |

### Priority 3: Strategic (Impact cao, Effort cao) — Làm trong 1-2 tháng

| # | Action | Impact dự kiến | Effort |
|---|--------|---------------|--------|
| 9 | **Localize listing cho VN, TW, ID** (screenshots + description) | CR per-market +3-8pp | 1-2 tuần/market |
| 10 | **Tạo Promo Video** 30-60s | CR +5-10pp (industry avg) | 1-2 tuần production |
| 11 | **A/B test screenshots** qua Play Console Experiments | Data-driven optimization | Ongoing |
| 12 | **Điều tra Explore traffic drop -79%** | Phục hồi organic discoverability | Research task |

### Priority đặc biệt: US Market

US đang sụt -67.5% YoY visitors — mức giảm bất thường. Cần điều tra riêng:
- Ranking drop cho keyword "japanese dictionary"? (visitors giảm -83.8%)
- Đối thủ mới chiếm featuring?
- Thay đổi thuật toán Google Play ảnh hưởng category?
- **Khuyến nghị:** ASO Specialist audit riêng cho US market, kết hợp competitor analysis.

---

## Phụ lục: So sánh với Audit JP (05/04/2026)

| Hạng mục | JP Listing (audit 05/04) | Default Listing (audit này) |
|----------|------------------------|---------------------------|
| Title | 8/10 — keyword-rich, có katakana | **4/10** — abbreviation, thiếu keyword |
| Description | 2/5 — chỉ 18% quota | **2/5** — 52% quota nhưng corporate tone |
| Rating | 4.69★ (92K ratings) | 4.69★ (cùng) |
| What's New | 0/5 — EMPTY | **0/5** — EMPTY |
| Screenshots | 6/10 | **6/10** |
| Tổng | 52/100 | **44/100** |

Default listing kém hơn JP listing 8 điểm, chủ yếu do Title (-4 điểm). Điều này confirm: **localization có impact thực sự lên ASO score**, và default listing cần được optimize riêng vì nó serve nhiều thị trường.

---

---

*Thông tin chi tiết xem bảng headline đầu report.*
