# Nghiên Cứu Toàn Diện: Yomiwa — Japanese Dictionary & OCR

> Cập nhật: 06/04/2026 | Nguồn: App Store, Google Play, FoxData, Apptopia, SimilarWeb, Aptoide, The World In Japanese, AppStor.io, nomadai.org, GitHub

---

## I. EXECUTIVE SUMMARY

- **Yomiwa** là ứng dụng từ điển Nhật ngữ + OCR ngoại tuyến hàng đầu, nổi bật với engine nhận diện ký tự **hoạt động hoàn toàn offline** — điểm khác biệt hiếm có trên thị trường
- Phát triển bởi **Nomad AI OU** — thực chất là **solopreneur**: chỉ một người — **Vivien Seguy**, Tiến sĩ Machine Learning Đại học Kyoto
- Hệ sản phẩm gồm 4 app: Yomiwa (Nhật), HanYou (Trung), Chord AI (âm nhạc), Yomi Browser
- Mô hình kinh doanh thuần **one-time purchase** (không subscription): Yomiwa Pro $29.99, Outlier Expert $59.99
- Tổng downloads: ~760K (tất cả platforms) | iOS rating: **4.7/5** | Android rating: **4.62–4.68/5**
- Điểm mạnh cốt lõi: OCR offline cực mạnh, từ điển đa ngôn ngữ (20+ ngôn ngữ đích), pitch accent, tích hợp Outlier Kanji — phục vụ serious learners
- **Hạn chế lớn nhất**: quy mô cực nhỏ (solo developer), Android tụt hậu xa so với iOS, social media gần như không có presence
- **Sản phẩm:** Mazii (MA)

---

## II. THÔNG TIN CÔNG TY & FOUNDER

### 2.1 Nomad AI OU

| Hạng mục | Chi tiết |
|----------|---------|
| **Tên pháp nhân** | Nomad AI OU |
| **Quốc gia đăng ký** | Estonia (thông qua chính sách e-Residency) |
| **Website** | nomadai.org |
| **Mô hình vận hành** | Solopreneur (1 người) |
| **Sứ mệnh** | "Building Apps that are fast, offline and deliver best AI technologies" |

### 2.2 Vivien Seguy — Founder & CEO

| | |
|--|--|
| **Quốc tịch** | Pháp |
| **Học vấn** | Cử nhân Toán & KHMT — École Polytechnique (Pháp) |
| | Thạc sĩ Applied Mathematics — Imperial College London (Anh) |
| | **Tiến sĩ Machine Learning** — Đại học Kyoto (Nhật), 2014–2018 |
| | Hướng dẫn bởi Marco Cuturi (chuyên gia Optimal Transport) |
| **Nghiên cứu** | Optimal Transport, Riemannian Geometry, Deep Learning |
| **CEO Nomad AI** | Từ tháng 9/2018 |
| **Twitter/X** | @VivienSeguy |
| **GitHub** | vivienseguy |

**Lịch sử khởi đầu:**
- **Tháng 2/2013**: Vivien bắt đầu dự án Yomiwa — một trong những app OCR Nhật ngữ đầu tiên trên thị trường
- **2013**: Yomiwa ra mắt chính thức trên iOS
- **2014**: HanYou (từ điển Trung) ra mắt, đồng phát triển với **Antoine Rolet** (đồng nghiệp tại Kyoto)
- **2018**: Tốt nghiệp PhD → thành lập Nomad AI OU, tập trung full-time phát triển apps
- **Hiện tại**: Vivien vận hành toàn bộ 4 sản phẩm một mình — không có funding/investor đã biết

**Nhận xét:** Mô hình solopreneur với background PhD Machine Learning giải thích tại sao Yomiwa có OCR engine tự xây dựng (in-house), chạy offline được — đây là lợi thế kỹ thuật khó sao chép.

---

## III. HỆ SINH THÁI SẢN PHẨM NOMAD AI

```
Nomad AI OU (Vivien Seguy)
    ├── Yomiwa           — Từ điển Nhật + OCR (flagship)
    ├── HanYou           — Từ điển Trung + OCR (sibling)
    ├── Chord AI         — Nhận diện hợp âm nhạc cụ (co-founded với Guillaume Bellec)
    └── Yomi Browser     — Trình duyệt web Nhật (furigana, tap-to-define)
```

---

## IV. SẢN PHẨM: YOMIWA

### 4.1 Thông tin kỹ thuật

| | **iOS** | **Android** |
|--|---------|-------------|
| **App ID** | 670931120 | com.yomiwa.yomiwa |
| **Version hiện tại** | **5.7.3** (Feb/Mar 2026) | **4.4.1** (Aug 2025) |
| **Kích thước** | 188.7 MB | — |
| **OS tối thiểu** | iOS 13.0+ | Android (không rõ min) |
| **Hỗ trợ đặc biệt** | Mac M1+, Apple Vision Pro | — |
| **Ngôn ngữ UI** | 19 ngôn ngữ | — |
| **Danh mục** | Reference | Education |
| **Rating** | **4.7/5** (~1,089 ratings US) | **4.62–4.68/5** (~5,400–5,800 ratings) |
| **Giá** | Free + IAP | Free + IAP |

> ⚠️ **Khoảng cách version nghiêm trọng**: iOS 5.7.3 vs Android 4.4.1 — Android tụt hậu ít nhất 1 major version. iOS là platform ưu tiên tuyệt đối.

### 4.2 Tính năng chi tiết

**Nhóm 1 — OCR & Nhận diện ký tự (Core Differentiator):**
- Engine OCR **tự phát triển in-house**, chạy **hoàn toàn offline**
- Nhận diện **4,000+ ký tự Nhật** từ ảnh tĩnh (thư viện) hoặc camera live
- Đọc được cả văn bản **ngang và dọc** (truyện manga, sách)
- Xử lý và phân tích trong **tích tắc**
- Nhận diện **chữ viết tay** (handwriting recognition) qua màn hình cảm ứng
- Tìm kiếm theo **bộ thủ** (radical search)

**Nhóm 2 — Từ điển (Dictionary Engine):**
- **~200,000 entries** với thông tin chi tiết
- **250,000+ ví dụ câu** từ nhiều nguồn
- Kanji chi tiết: stroke order, on-yomi, kun-yomi, ý nghĩa, tần suất sử dụng
- **Pitch accents** cho **60,000+ từ** (có audio)
- **Chia động từ** (verb conjugation/inflections) tự động
- Từ điển **Nhật-Nhật** (Japanese-Japanese) — dành cho người học nâng cao
- Tích hợp **Outlier Kanji Dictionary**: phân tích thành phần bộ thủ, giải thích ý nghĩa gốc, lịch sử tiến hóa chữ Hán
- Hỗ trợ **20+ ngôn ngữ đích**: Anh, Pháp, Đức, Tây Ban Nha, Bồ Đào Nha, Nga, Trung, và nhiều hơn

**Nhóm 3 — Phương thức tìm kiếm:**
- Kanji, Hiragana, Katakana, Romaji
- Chữ viết tay (draw)
- OCR từ ảnh/camera
- Tìm kiếm 2 chiều: Nhật→Nước ngoài và Nước ngoài→Nhật
- Nhập cả câu (sentence analysis)

**Nhóm 4 — Học từ vựng:**
- **Flashcard system** với AI-tailored daily review deck (dựa trên learning statistics cá nhân)
- **64 danh sách từ** có sẵn phân theo chủ đề: sinh học, âm nhạc, tin học, du lịch, v.v.
- Danh sách từ theo cấp **JLPT N5 đến N1**
- **"History" list** tự động lưu mọi từ đã tra
- Tạo danh sách từ tùy chỉnh; iCloud sync trên các thiết bị iOS

**Nhóm 5 — Phân tích văn bản (Text Analyzer):**
- Paste văn bản → tự động phân tích từng từ + hiển thị furigana
- Hiển thị định nghĩa cho mỗi từ trong văn bản

**Nhóm 6 — Tích hợp & Tiện ích:**
- **Safari Extension**: Thêm furigana lên mọi trang web Nhật ngữ trong Safari
- **"Yomiwa Wall"**: Cộng đồng hỏi đáp, đăng ảnh hỏi nghĩa, chia sẻ tài liệu học
- **Daily News Keywords**: Từ xuất hiện trong tin tức Nhật mỗi ngày
- Audio pronunciation
- Outlier Kanji integration (IAP premium)

---

## V. MÔ HÌNH KINH DOANH & PRICING

### 5.1 Cấu trúc — Thuần One-Time Purchase (Không Subscription)

**Base App (Free):**
- Tra từ cơ bản
- OCR: **8 lần/tuần** (giới hạn, có 3 ngày trial không giới hạn)
- Flashcard, danh sách từ

**In-App Purchases (One-Time):**

| Gói | Giá (USD) | Nội dung |
|-----|-----------|---------|
| **Yomiwa Pro** | **$29.99** | Mở khóa OCR không giới hạn + toàn bộ premium features |
| **Outlier Essentials** | **$29.99** | Từ điển Outlier Kanji (Essentials) — phân tích bộ thủ |
| **Outlier Expert** | **$59.99** | Từ điển Outlier Kanji (Expert) — đầy đủ etymology |
| **Outlier Expert Upgrade** | **$29.99** | Nâng cấp Essentials → Expert |
| **Yomi Browser Lifetime** | **$14.99** | App riêng biệt — Yomi Browser |

> **Về Outlier Linguistics:** Đây là công ty riêng biệt chuyên nghiên cứu hệ thống chữ Hán. Yomiwa là đối tác tích hợp — add-on học thuật cao cấp hiếm có.

**Nhận xét mô hình:** One-time purchase không có recurring revenue → phụ thuộc vào new user acquisition. Với solopreneur không có overhead lớn, mô hình này có thể bền vững. Một nguồn cũ đề cập **$19.99** cho OCR — pricing đã điều chỉnh lên $29.99.

---

## VI. ASO & APP STORE PRESENCE

### 6.1 Metadata iOS (US App Store)

| Yếu tố ASO | Nội dung |
|-----------|---------|
| **Title** | Yomiwa - Japanese Dictionary |
| **Subtitle** | with Optical Recognition |
| **Category** | Reference |
| **Rating** | 4.7/5 |
| **Reviews** | ~1,089 ratings (US) |
| **Visibility Score** | **90/100** (FoxData) |
| **Languages** | 19 |
| **Screenshots** | 10 iPhone + 10 iPad + 1 video preview |
| **Size** | 188.7 MB |
| **Last Update** | Feb/Mar 2026 (v5.7.3) |
| **Privacy** | **Không thu thập dữ liệu người dùng** |

### 6.2 Metadata Android (Google Play)

| Yếu tố | Nội dung |
|-------|---------|
| **Category** | Education |
| **Rating** | 4.62–4.68/5 |
| **Reviews** | ~5,400–5,800 |
| **Downloads (Google Play)** | **500K+** |
| **Total downloads (all platforms)** | ~**760K** |
| **Monthly downloads (30 ngày gần nhất)** | ~**5,800** (~190/ngày) |
| **Last update** | Aug 2025 (v4.4.1) |

### 6.3 Phân tích ASO

**Điểm mạnh:**
- Visibility Score 90/100
- Subtitle "with Optical Recognition" captures OCR searchers trực tiếp
- Rating cao cả 2 platforms
- Privacy "no data collection" là selling point mạnh

**Điểm yếu ASO:**
- Title generic — "Japanese Dictionary" không có differentiator
- Android chỉ 500K+ downloads sau 10+ năm — dấu hiệu underoptimized
- Update frequency thấp, đặc biệt Android

### 6.4 Lịch sử cập nhật (iOS)

| Version | Ngày | Nội dung |
|---------|------|---------|
| **5.7.3** | Feb/Mar 2026 | Bug fixes, stability |
| **5.6.5** | 2025 | Fixed pitch accents, improved list saving |
| **5.6.4** | Mar 2025 | Hiển thị nhiều conjugation hơn |
| **5.6.3** | Feb 2025 | Cải thiện romaji search (long vowels, apostrophes) |
| **5.6.2** | Jul 2024 | Bug fixes |
| **5.6.1** | May 2024 | Safari furigana fix |

**Pattern:** Chủ yếu maintenance + bug fix. Thiếu major feature releases. Phản ánh giới hạn solopreneur.

---

## VII. THỊ TRƯỜNG MỤC TIÊU

### 7.1 Địa lý

| Thị trường | Mức độ | Bằng chứng |
|-----------|--------|-----------|
| **US / English Global** | ★★★★★ Chính | App Store US listing, English UI, đa số review tiếng Anh |
| **Nhật Bản** | ★★★☆☆ Đáng kể | Daily news feature, Japanese content |
| **Pháp / Châu Âu** | ★★★☆☆ Có | Founder người Pháp; FR language support |
| **Indonesia** | ★★★☆☆ Có | Indonesian là 1 trong 20+ target languages |
| **Global** | ★★★☆☆ Rải rác | 20+ ngôn ngữ đích phục vụ nhiều quốc tịch |

### 7.2 Đối tượng người dùng

- **Serious Japanese learners** — trung cấp đến nâng cao, cần tra từ sâu
- **Manga / Visual Novel readers** — dùng OCR tra Kanji khi đọc
- **Du khách Nhật Bản** — OCR camera đọc biển hiệu, menu, tài liệu
- **Học giả / Nghiên cứu sinh** — đọc tài liệu học thuật tiếng Nhật
- **Giáo viên tiếng Nhật** — cần từ điển sâu về kanji
- **Người học đa ngôn ngữ** — 20+ ngôn ngữ đích phục vụ người không nói tiếng Anh

---

## VIII. MARKETING & SOCIAL MEDIA

### 8.1 Kênh Social Media

| Kênh | Handle | Followers |
|------|--------|-----------|
| **Instagram** | @yomiwa | **1,242** |
| **Facebook** | @yomiwaapp | **4,900** |
| **Twitter/X** | @YomiwaApp | Có mặt (số liệu không rõ) |
| **GitHub** | github.com/Yomiwa | Repo public |
| **Founder Twitter** | @VivienSeguy | Cá nhân |

**Nhận xét:** Social media presence cực kỳ nhỏ — không có chiến lược marketing có chủ đích. Phản ánh bản chất solopreneur: tập trung product, không có bandwidth cho marketing.

### 8.2 Organic Marketing

Sức mạnh marketing đến từ **organic word-of-mouth**:
- Được đề cập thường xuyên trên Reddit (r/LearnJapanese, r/movingtojapan)
- Được review trên các blog Japanese learning
- **"Yomiwa Wall"** community tạo engagement trong app
- Vivien được user khen ngợi vì **phản hồi bug reports nhanh**

---

## IX. BRAND & POSITIONING

### 9.1 Tên thương hiệu

**"Yomiwa"** = 読む (*yomu* = đọc) + わ (*wa*, trợ từ Nhật) → "về việc đọc". Tên ngắn gọn, có âm Nhật, dễ nhớ với người học.

### 9.2 Positioning

*"The most advanced Japanese dictionary, translator and optical recognizer"*

Trụ cột:
1. **Offline-first** — không cần mạng, nhanh, riêng tư
2. **AI/ML quality** — engine tự xây dựng bởi PhD AI
3. **Depth over breadth** — pitch accent, Outlier kanji, etymology
4. **Privacy** — không thu thập dữ liệu người dùng

### 9.3 Tone of Voice

- Technical, academic
- Quality-focused — emphasis vào accuracy và depth
- Low-key — để product speak for itself
- Responsive developer (trực tiếp respond user feedback)

---

## X. ĐÁNH GIÁ CỦA NGƯỜI DÙNG

### 10.1 Điểm mạnh được ghi nhận

1. OCR "works like magic" — nhận diện kanji ngay cả ánh sáng kém
2. **Offline hoàn toàn** — được nhắc nhiều nhất, đặc biệt khi du lịch Nhật
3. Kanji data sâu — stroke order, on/kun-yomi, ví dụ câu
4. Outlier Kanji integration — unique cho serious learners
5. Pitch accent (60K+ từ)
6. **Developer responsive** — Vivien fixes bugs rất nhanh, nhiều user khen đích danh
7. Privacy — không thu thập data
8. Build & export word lists — workflow học từ vựng linh hoạt
9. "God send" cho học thuật — user báo cáo 99% accuracy với tài liệu academic
10. Yomiwa Wall community

### 10.2 Điểm yếu / Phàn nàn

1. OCR giới hạn trong điều kiện khó — sách bẩn/có dấu, font lạ, màu chữ bất thường
2. App crashes
3. UI cluttered — quá nhiều shortcut button trên home screen
4. Image translation messy — khó đọc kết quả
5. Thiếu slang & loan words
6. **Android tụt hậu nghiêm trọng** — 4.4.1 vs iOS 5.7.3
7. Flashcard kém linh hoạt hơn Anki
8. Translation quality thấp — user khuyến nghị Google Translate thay thế
9. OCR free tier chỉ 8 lần/tuần

---

## XI. SẢN PHẨM PHỤ: YOMI BROWSER

| Hạng mục | Chi tiết |
|---------|---------|
| **Tên** | Japanese Browser — by Yomiwa |
| **App ID** | 1492326021 |
| **Mô tả** | Trình duyệt web hiển thị furigana tự động + tap-to-define |
| **Rating** | 4.8/5 (72 ratings) |
| **Version** | 2.0.3 (Feb 2026) |
| **Pricing** | Free + $14.99 lifetime (3 ngày trial) |
| **Tính năng** | Multi-tab, iCloud sync, ad-blocking (premium), bookmarks, offline dictionary |

---

## XII. OPEN QUESTIONS

1. Revenue tổng — không có số liệu công khai
2. iOS total downloads — chỉ có Android ~760K
3. Antoine Rolet (co-developer HanYou) — hiện có còn contribute không?
4. Chord AI revenue/downloads — tỉ trọng vs Yomiwa?
5. Kế hoạch tương lai — có scaling plan không?
6. Android roadmap — liệu có đạt feature parity với iOS không?
7. Outlier partnership terms — revenue share với Outlier Linguistics?

---

## XIII. TÓM TẮT CHIẾN LƯỢC

Yomiwa là sản phẩm của **một nhà khoa học AI** xây dựng thứ mình cần khi còn là sinh viên tiến sĩ tại Nhật. Toàn bộ product DNA phản ánh điều đó: **offline-first, technically deep, privacy-respecting, no marketing fluff**. OCR engine tự xây dựng và chạy offline là moat kỹ thuật thực sự — khó sao chép vì đòi hỏi ML expertise chuyên sâu.

Mô hình solopreneur có trade-off rõ: **chất lượng kỹ thuật cao nhưng scale bị giới hạn** — social media gần như không có, Android bị bỏ lại, feature velocity chậm. Với ~760K downloads sau 10+ năm, Yomiwa là sản phẩm được yêu mến trong niche nhỏ trung thành hơn là app mass-market.

---

## Nguồn

- [Yomiwa — App Store US](https://apps.apple.com/us/app/yomiwa-japanese-dictionary/id670931120)
- [Yomiwa — Google Play](https://play.google.com/store/apps/details?id=com.yomiwa.yomiwa&hl=en)
- [Yomiwa — Official Website](https://www.yomiwa.net/)
- [Nomad AI — Company site](https://www.nomadai.org/)
- [Vivien Seguy — Personal homepage](https://vivienseguy.github.io/)
- [Yomiwa — FoxData ASO](https://foxdata.com/en/app-marketing-analytics/670931120/as/US/yomiwa-japanese-dictionary/)
- [Yomiwa — SimilarWeb Android](https://www.similarweb.com/app/google-play/com.yomiwa.yomiwa/statistics)
- [Yomiwa — Apptopia Android](https://apptopia.com/google-play/app/com.yomiwa.yomiwa/about)
- [Yomiwa review — The World In Japanese](https://www.theworldinjapanese.com/yomiwa-a-must-have-app-for-japanese-learners/)
- [Yomiwa user reviews — AppStor.io](https://yomiwa-offline-ocr-dictionary-translator-translate-japanese.appstor.io/app-reviews)
- [Yomiwa — Instagram](https://www.instagram.com/yomiwa/)
- [Yomiwa — Facebook](https://www.facebook.com/yomiwaapp/)
