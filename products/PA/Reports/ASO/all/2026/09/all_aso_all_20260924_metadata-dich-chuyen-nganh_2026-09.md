# Metadata store — Panji: dịch chuyên ngành tiếng Trung Đài Loan cho người nước ngoài làm việc tại Đài Loan (iOS + Android, 8 ngôn ngữ)

**Sản phẩm:** Panji (PA) · iOS `asc_app_id` 6793432787 (nhà `apple-2`) · Android `com.eup.bamii`
**Ngày báo cáo:** 2026-09-24 (bản 5 — thêm tiếng Indonesia, Thái, Tagalog theo Leader MKT)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** ua-aso-specialist (Mode B — sản xuất) + copywriter · brand-auditor (Mode C) · the-evil (Sharp)
**Nguồn dữ liệu:** listing đang bán đọc thẳng từ App Store Connect + Google Play Developer API (24/09/2026) · kênh phát hành Play: production = 2.10.8 (versionCode 69) · gợi ý tìm kiếm App Store 5 gian hàng TW/US/VN/KR/JP (24/09/2026) · thứ hạng tìm kiếm App Store (iTunes Search API, 24/09/2026) · lượt tìm AppTweak gian hàng TW (05/09/2026) · tỉ trọng lượt hiển thị iOS theo gian hàng và theo nguồn, App Store Connect 24/08–22/09/2026 · ranh giới miễn phí/trả phí: `products/PA/Raw Data/docs/release/APPSTORE_IAP_SKUS.md`, `features/v1.2_ocr_tts_paywall.md` · `product/ROADMAP.md` (chu kỳ 2.10.4) · hai tài liệu PA 24/09/2026: báo cáo kho mục từ, so sánh 15 công cụ dịch Nhật ↔ Trung phồn thể
**Period so sánh:** không có — lượt viết lại chữ; mốc đo trước khi đổi ở mục 4.2
**Scope:** 8 ngôn ngữ — iOS `zh-Hant` `en-US` `vi` `zh-Hans` `ko` `id` `th` · Play `zh-TW` `en-US` `vi` `zh-CN` `ko-KR` `id` `th` `fil`. Chỉ chữ; không đụng ảnh. `id`, `th`, `fil` là ngôn ngữ mở mới 24/09; App Store không có Tagalog. **[KHÔNG CÓ AUDIT]** — chạy thẳng Mode B theo yêu cầu
**Brief đẩy từng ngôn ngữ:** `all_aso_all_20260924_metadata-dich-chuyen-nganh-<locale>_2026-09.md` cùng thư mục

---

## 0. Chốt

**Đối tượng (Leader MKT chốt 24/09/2026, bản 4):** người nước ngoài làm việc tại Đài Loan. Panji là app **dịch chuyên ngành tiếng Trung phồn thể (Đài Loan) ↔ tiếng Việt, tiếng Anh**; chưa nhắm tiếng Nhật; nhãn "chuyên ngành / 專業 / 专业 / 전문 / Pro" vào tên hoặc phụ đề; mọi ngôn ngữ kể cùng một câu chuyện.

**Sửa so với bản 3:** bản 3 (đẩy chiều 24/09) hiểu nhầm đối tượng thành người ở Đài Loan dùng tiếng Nhật trong công việc, lấy cặp Nhật ↔ Trung phồn thể làm trọng tâm. Bản 4 thay toàn bộ: cặp chính là Trung phồn thể ↔ Việt/Anh; mọi dòng về tiếng Nhật đã gỡ. Bản 3 nằm trên Google Play khoảng một giờ và chưa bao giờ lên kệ iOS.

- **Người Việt tại Đài Loan là nhóm chính mà app phục vụ được** — app dịch được tiếng Trung ↔ tiếng Việt, tiếng Anh; chưa dịch được tiếng Indonesia, Thái, Tagalog (ba nhóm lao động nước ngoài đông khác ở Đài Loan).
- **Bản `vi` bám cụm người Việt thật sự gõ:** `dịch tiếng đài loan (sang tiếng việt)`, `app dịch tiếng đài loan`, `phiên dịch tiếng đài loan`, `tiếng trung công xưởng`, `tiếng trung phồn thể`, `dịch tiếng hoa`.
- **Bản `zh-Hant` / `zh-Hans`** nói với phía Đài Loan của cùng tình huống — đồng nghiệp, đội nhóm làm việc với người nước ngoài — và bám `越南文翻譯`, `越南語翻譯`, `中越翻譯`, `中英翻譯`.
- **Vẫn chỉ nói thứ bản đang bán làm được;** mọi tính năng trả phí ghi rõ là trả phí (Apple 2.3.2).
- **Android đã lên kệ bản 4; iOS bản 4 nằm trong bản nháp 2.10.9**, lên kệ khi Product gửi duyệt.
- **Bản 5 — thêm tiếng Indonesia, Thái, Tagalog** (Leader MKT: "đẩy ngay, nhưng chỉ nói rõ dịch sang tiếng Anh"): app CHƯA dịch được ba tiếng này, nên ba listing nói rõ ngôn ngữ dịch là **tiếng Trung phồn thể ↔ tiếng Anh**, nghĩa từ hiện bằng tiếng Anh; không nhắc tiếng Việt. Máy dịch eUp đã thử 24/09: Indonesia và Tagalog dịch tốt, Thái còn lẫn chữ Hán — khi Product mở thêm ba ngôn ngữ đích thì sửa ba listing.

---

## 1. Căn cứ

### 1.1 App đang làm được gì — và phần nào phải trả phí (bản 2.10.8, đang bán trên cả iOS và Android)

| Nói trên store | Miễn phí? | Có thật ở đâu |
|---|---|---|
| Dịch Nhật → Trung (phồn/giản) và Trung → Nhật | ✓ (20 lượt/ngày) | ROADMAP v3.6 "SHIPPED code-side 2.10.4" — `jaToZh`, `zhToJa`, chọn script phồn/giản · `kFreeTranslationsPerDay=20` |
| Nghĩa từ tiếng Nhật ra tiếng Trung đúng script | ✓ | ROADMAP v3.6 — từ điển Mazii `jacn`/`jatw` |
| Dịch qua lại Nhật/Trung ↔ Việt/Anh | ✓ | FEATURES_INDEX — 8 cặp `ja/zh↔vi/en` |
| Gõ, dán, giọng nói | ✓ | FEATURES_INDEX v1.4 clipboard, v1.4b voice |
| Chụp ảnh dịch, camera trực tiếp | **Premium** | APPSTORE_IAP_SKUS.md: "Premium mở khoá … OCR camera … AR Camera Live" |
| Chạm từ để xem cách đọc, từ loại, các nghĩa, ví dụ, tách chữ Hán, cấp JLPT/HSK | ✓ | ROADMAP v1.8 Dictionary Depth "DONE"; mô tả 2.10.8 do đội Product viết: "Tap any word for its meaning, reading … and JLPT / HSK level" |
| Âm Hán Việt (chỉ bản `vi`) | ✓ | ROADMAP Kanji-Delta Tier A "SHIPPED 2026-08-16" |
| Lưu từ một chạm, câu gốc đi kèm từ | ✓ (1 sổ × 50 từ) | v1.0 Save to Deck · v2.5 `card_examples` · `kFreeMaxDecks=1`, `kFreeMaxCardsPerDeck=50` |
| Nhiều sổ từ | **Premium** | PRD_Bamii_Product.md: "Premium … deck/thẻ không giới hạn" |
| Lịch sử dịch tự lưu | ✓ | v1.7 Translate History & Auto-Save |
| Ôn thẻ: lật, trắc nghiệm, gõ lại, nghe | ✓ | mô tả đang bán 2.10.8 (en-US) |
| Đọc văn bản dài | **Premium** | v2.0 Content Mode (Premium) |

### 1.2 Từ khoá — gợi ý tìm kiếm App Store ngày 24/09/2026 (đối tượng mới)

| Gian hàng | Có trong gợi ý | Không có trong gợi ý |
|---|---|---|
| VN | `dịch tiếng đài loan sang tiếng việt` · `app dịch tiếng đài loan` · `dịch tiếng đài loan` · `phiên dịch tiếng đài loan` · `tiếng đài loan` · `tiếng trung công xưởng` · `tiếng trung phồn thể` · `từ điển tiếng trung phồn thể` · `phiên dịch tiếng trung sang tiếng việt` · `dịch tiếng hoa` | `tiếng trung đài loan` · `dịch tiếng trung sang tiếng việt` (dạng dài) |
| TW | `越南文翻譯` · `越南語翻譯` · `越南翻譯中文` · `中越翻譯` · `英文翻譯中文` · `中英翻譯` · `印尼文翻譯` · `泰文翻譯` · `菲律賓翻譯` | `移工` |
| US | `chinese translator` · `english to chinese translator` · `traditional chinese dictionary` · `taiwanese mandarin` · `translate chinese to english` | `work in taiwan` |
| KR | `중국어 번역기` · `대만 중국어` · `번체 중국어 사전` | `대만 취업` |

**Cách dùng:** tên app giữ cụm có cầu (`dịch tiếng đài loan`, `中越翻譯` / `中英翻譯`, `chinese translator`, `대만 중국어`) cộng nhãn chuyên ngành; phụ đề nói cặp ngôn ngữ. Cụm tiếng Indonesia / Thái / Tagalog có cầu ở TW nhưng app không dịch được — không dùng. Từ khoá từ điển trùng Hanzii (`từ điển trung việt`) không dùng.

---

## 2. Cố ý chưa nói — chờ app có

Apple (mục 2.3.1) và Google Play (chính sách metadata) coi mô tả tính năng chưa có là vi phạm; `brand-voice-panji.md` khoá nguyên tắc "Giữ lời". Có trong hai tài liệu PA nhưng **chưa có trong bản đang bán**:

| Chưa nói | Vì sao chưa | Khi nào thêm |
|---|---|---|
| Kho thuật ngữ chuyên ngành (kho 125.234 mục) | chỉ 18.930 mục (15%) lên app được; thuật ngữ tiếng Nhật đủ điều kiện 679/15.898, tiếng Trung 0/36.508; JMdict và 教育部 chờ pháp chế | khi kho lên app, kèm số mục thật. Nhãn "chuyên ngành" đã vào tên theo quyết định 24/09, nên mô tả không được hứa độ phủ thuật ngữ |
| Kiểm chứng bằng hai AI, tô chỗ hai bản lệch nhau | engine chốt sau 2–3 tuần test | bản phát hành có tính năng |
| Đánh dấu đoạn đáng nghi, hiện chủ ngữ AI đã đoán | mới là đề xuất tính năng | như trên |
| Chọn cấp kính ngữ 尊敬語 / 謙譲語 / 丁寧語 | đề xuất | như trên |
| Kiểm từ vựng Đài Loan / Đại Lục | đề xuất; chính tài liệu nói chưa LLM nào làm tốt | như trên |
| Chế độ dịch theo lĩnh vực (kỹ thuật, pháp lý, văn học, ACG) | đề xuất | như trên |
| Chú âm (注音), giọng đọc Đài Loan, TOCFL | ROADMAP v3.5 "Gói Đài" còn khoá: chưa có Zhuyin, giọng đọc tiếng Trung đang là giọng Đại Lục, tách từ chưa phân biệt phồn/giản | khi v3.5 lên app |
| Dịch tiếng Indonesia, Thái, Tagalog | app chỉ dịch tiếng Trung/Nhật ↔ tiếng Việt/Anh | khi Product mở thêm ngôn ngữ đích |
| Câu ví dụ (mọi ngôn ngữ) | app còn trả câu ví dụ giản thể khi đã chọn phồn thể (ghi 09/09) — với định vị phồn thể, mọi bản đều bỏ dòng này | khi Product sửa lỗi này |

**Câu "bản dịch trôi chảy chưa chắc đã đúng" là nhận xét, không phải số đo** — store không dẫn con số khảo sát nào.

---

## 3. Metadata từng ngôn ngữ

Mô tả dài hiện dưới đây là **bản Android** (có thẻ `<b>` in đậm, `<i>` in nghiêng). **Bản iOS là cùng chữ, bỏ thẻ và đổi `▍` thành `◆`** — App Store không hiển thị định dạng và từ chối ký tự `▍`. Số ký tự đếm theo code point, đúng cách Apple và Google đếm.

### 3.1 Tiếng Trung phồn thể (Đài Loan, Hồng Kông) — iOS `zh-Hant` · Play `zh-TW`

| Trường | Giá trị | Ký tự |
|---|---|---|
| Tên iOS | Panji 專業中越翻譯・中英翻譯 | 17/30 |
| Tên Android | Panji 專業中越翻譯與中英翻譯 | 17/30 |
| Phụ đề iOS | 繁體中文與越南文、英文互譯 | 13/30 |
| Mô tả ngắn Android | 給在台灣工作的外籍人士：中文↔越南文、英文專業翻譯，點一下就能查詞義。 | 35/80 |
| Promotional Text iOS | 給在台灣工作的外籍同事：公司公告、工作說明、訊息，貼上就能翻成越南文或英文；中文詞點一下，就能看拼音和意思。 | 54/170 |
| Từ khoá iOS | 越南文翻譯,越南語翻譯,越南翻譯中文,越南語,英文翻譯中文,翻譯軟體,翻譯app,翻譯器,AI翻譯,即時翻譯,語音翻譯,外籍,同事,公告,工作,術語,拼音,字典 | 80/100 |
| Mô tả dài | Android 787/4000 (tính cả thẻ) · iOS 724/4000 | |

**Nghĩa tiếng Việt để duyệt:** tên — Panji · Dịch chuyên ngành Trung–Việt · Dịch Trung–Anh · phụ đề — Dịch qua lại tiếng Việt, tiếng Anh với tiếng Trung phồn thể · mô tả ngắn — Cho người nước ngoài làm việc tại Đài Loan: dịch chuyên ngành Trung ↔ Việt, Anh; chạm là tra nghĩa từ. · promo — Cho đồng nghiệp nước ngoài làm việc tại Đài Loan: thông báo công ty, hướng dẫn công việc, tin nhắn — dán vào là dịch sang tiếng Việt hoặc tiếng Anh; chạm vào từ tiếng Trung là xem pinyin và nghĩa.

**Khung mô tả dài:** Mở bằng câu định vị (người nước ngoài làm việc tại Đài Loan) → Trung ↔ Việt, Anh hai chiều, dán cả đoạn thông báo/tin nhắn/hướng dẫn công việc/tài liệu kỹ thuật → Chạm từ tiếng Trung xem pinyin + nghĩa Việt/Anh, nhiều nghĩa tách riêng, tách chữ Hán → Bảng thuật ngữ công việc, lịch sử dịch → Ôn thuật ngữ → Miễn phí (20 lượt/ngày, 1 bảng × 50 từ) → Premium (bỏ hạn mức, chụp ảnh giấy tờ/thông báo, camera, đọc dài) → Dành cho ai (người nước ngoài làm việc ở Đài; nhóm làm việc cùng đồng nghiệp nước ngoài).

```
<b>給在台灣工作的外籍人士：中文 ↔ 越南文、英文專業翻譯。</b>

公司公告、主管的訊息、工作說明，貼上就能翻成越南文或英文；外籍同事用越南文或英文寫好回覆，也能翻回繁體中文。中文詞點一下，就能看拼音，以及越南文或英文的意思。<i>先核對，再照做。</i>

<b>▍中文 ↔ 越南文、英文</b>
・繁體中文翻越南文、英文，越南文、英文翻繁體中文
・打字、貼上、語音輸入都可以
・公告、工作訊息、作業說明、技術文件，整段貼上就能翻
・翻完可以複製、朗讀、收藏

<b>▍譯完，逐詞查證</b>
・點一下中文詞就能查，不必另開字典
・每個詞附拼音，以及越南文或英文的意思
・一個詞有幾個意思，就分開列出，對照上下文選出對的那一個
・漢字可以單獨拆開查

<b>▍整理自己的用語表</b>
・工作上常遇到的詞，點一下就收進用語表
・收藏的詞會留下當時翻譯的句子，回頭查得到上下文
・翻譯紀錄自動保存

<b>▍常用術語，記得住</b>
・用語卡一次一張：記得了，或還沒
・複習時間由 App 安排，不用自己排
・翻卡、選擇、輸入、聽力四種方式

<b>▍免費版</b>
・每天可翻譯 20 次
・查字典、收藏單字：可建立 1 個用語表，最多 50 個詞

<b>▍進階功能（訂閱）</b>
・取消每日翻譯次數上限，用語表可建多個
・拍照翻譯文件與公告，即時相機翻譯
・長文閱讀：貼上整篇文章，點任何一個詞就看得到意思；整段翻譯、逐句朗讀
・價格與期間依商店顯示

<b>▍適合誰</b>
・在台灣的工廠、辦公室工作的外籍人士
・需要看懂中文公告、表單、工作文件的外籍員工
・和外籍同事一起工作，需要把說明翻成越南文或英文的團隊

有建議請從 App 內的意見回饋告訴我們——真的會有人讀。

使用條款：https://heywrite.euplabs.net/terms
```

### 3.2 Tiếng Anh (mặc định — hiện ở Mỹ, Đài Loan cho máy tiếng Anh, và mọi nơi chưa có bản ngữ riêng) — iOS `en-US` · Play `en-US`

| Trường | Giá trị | Ký tự |
|---|---|---|
| Tên iOS | Panji: Pro Chinese Translator | 29/30 |
| Tên Android | Panji: Pro Chinese Translator | 29/30 |
| Phụ đề iOS | Traditional Chinese for Taiwan | 30/30 |
| Mô tả ngắn Android | Pro Traditional Chinese ↔ English translator for people working in Taiwan. | 74/80 |
| Promotional Text iOS | Working in Taiwan? Paste a notice, a message or work instructions in Traditional Chinese and read them in English. Tap any word for its pinyin and meaning. | 155/170 |
| Từ khoá iOS | translate,english,mandarin,taiwanese,hanzi,pinyin,dictionary,work,expat,business,terms,vietnamese | 97/100 |
| Mô tả dài | Android 2264/4000 (tính cả thẻ) · iOS 2201/4000 | |

**Nghĩa tiếng Việt để duyệt:** tên — Panji: Trình dịch tiếng Trung chuyên nghiệp · phụ đề — Tiếng Trung phồn thể cho Đài Loan · mô tả ngắn — Dịch chuyên nghiệp Trung phồn thể ↔ Anh cho người làm việc tại Đài Loan. · promo — Làm việc tại Đài Loan? Dán thông báo, tin nhắn, hướng dẫn công việc bằng tiếng Trung phồn thể để đọc bằng tiếng Anh; chạm vào từ là xem pinyin và nghĩa.

**Khung mô tả dài:** Cùng khung với bản tiếng Việt, cặp chính là Trung phồn thể ↔ Anh; một dòng phụ nói có tiếng Việt.

```
<b>Working in Taiwan? Read the Chinese at work, and check the terms.</b>

Panji is a professional Traditional Chinese ↔ English translator for people who work in Taiwan. Paste a company notice, a message from your manager or a set of work instructions and get the whole text in English. Tap any Chinese word to see its pinyin and meaning. <i>A fluent translation isn't always a correct one, so check the terms before you act on them.</i>

<b>TRADITIONAL CHINESE ↔ ENGLISH</b>
• Traditional Chinese → English, and English → Traditional Chinese
• Write your reply in English and send it back in Traditional Chinese
• Type, paste or speak
• Notices, work messages, operating instructions, technical documents: paste the whole paragraph
• Copy, listen to, or save the result
• Vietnamese is supported too

<b>CHECK THE TERMS</b>
• Tap a Chinese word to look it up, no separate dictionary app needed
• Pinyin and English meaning for each word
• Words with several meanings show each sense separately, so you can pick the one that fits the context
• Break down any character

<b>BUILD YOUR OWN TERM LIST</b>
• Save the words you meet at work with one tap, no typing
• Every saved word keeps the sentence you translated, so the context is one tap away
• Your translation history is saved automatically

<b>REMEMBER THE TERMS YOU USE</b>
• Review one card at a time: Got it, or Not yet
• Panji schedules your reviews for you
• Flip cards, multiple choice, typed recall or listening

<b>FREE</b>
• 20 translations a day
• Look up words, and save up to 50 of them in one list

<b>PREMIUM (subscription)</b>
• Removes the daily translation cap, and lets you keep more than one term list
• Translate photos of documents and notices, or use the live camera
• Read long texts: paste a full article, tap any word to look it up, translate the whole passage or listen sentence by sentence
• Price and period are shown in the store

<b>WHO IT'S FOR</b>
• People from abroad working in factories and offices in Taiwan
• Anyone who needs to read notices, forms and work documents in Traditional Chinese
• International students working part-time in Taiwan

Suggestions? Send them through Feedback in the app. A real person reads them.

Terms of Use: https://heywrite.euplabs.net/terms
```

### 3.3 Tiếng Việt — iOS `vi` · Play `vi`

| Trường | Giá trị | Ký tự |
|---|---|---|
| Tên iOS | Panji: Dịch tiếng Đài Loan | 26/30 |
| Tên Android | Panji: Dịch tiếng Đài Loan | 26/30 |
| Phụ đề iOS | Dịch chuyên ngành Trung - Việt | 30/30 |
| Mô tả ngắn Android | Dịch chuyên ngành tiếng Đài Loan ↔ tiếng Việt cho người làm việc tại Đài Loan. | 78/80 |
| Promotional Text iOS | Làm việc tại Đài Loan? Dán thông báo, tin nhắn, hướng dẫn công việc bằng tiếng Trung phồn thể, Panji dịch sang tiếng Việt; chạm từ là ra pinyin, nghĩa và âm Hán Việt. | 166/170 |
| Từ khoá iOS | hoa,phồn thể,phiên,sang,công xưởng,thuật ngữ,văn bản,tài liệu,hán việt,pinyin,đi làm,thông báo | 94/100 |
| Mô tả dài | Android 2059/4000 (tính cả thẻ) · iOS 1996/4000 | |


```
<b>Dịch tiếng Đài Loan cho người Việt đi làm tại Đài Loan.</b>

Panji dịch chuyên ngành tiếng Trung phồn thể (tiếng Hoa dùng ở Đài Loan) ↔ tiếng Việt. Dán thông báo công ty, tin nhắn của quản lý hay hướng dẫn công việc, Panji dịch cả đoạn; chạm vào từ tiếng Trung nào là xem pinyin, nghĩa tiếng Việt và âm Hán Việt. <i>Bản dịch trôi chảy chưa chắc đã đúng — tra lại thuật ngữ rồi mới làm theo.</i>

<b>TRUNG PHỒN THỂ ↔ VIỆT</b>
• Tiếng Trung phồn thể → tiếng Việt, và tiếng Việt → tiếng Trung phồn thể
• Viết câu trả lời bằng tiếng Việt, Panji dịch sang tiếng Trung phồn thể để gửi lại
• Gõ, dán hoặc nói
• Thông báo, tin nhắn công việc, hướng dẫn thao tác, tài liệu kỹ thuật: dán cả đoạn là dịch được
• Sao chép, nghe đọc hoặc lưu kết quả
• Dịch được cả tiếng Anh

<b>TRA TỪNG THUẬT NGỮ</b>
• Chạm vào từ tiếng Trung là tra, không cần mở app từ điển khác
• Pinyin, nghĩa tiếng Việt và âm Hán Việt cho từng từ
• Từ nhiều nghĩa được tách từng nghĩa riêng, để bạn chọn nghĩa đúng ngữ cảnh
• Tách nghĩa từng chữ Hán

<b>BẢNG THUẬT NGỮ CỦA RIÊNG BẠN</b>
• Chạm một lần để lưu từ hay gặp ở chỗ làm, không phải gõ lại
• Mỗi từ đã lưu giữ lại câu bạn đã dịch, tra lại là thấy ngữ cảnh
• Lịch sử dịch được lưu tự động

<b>NHỚ THUẬT NGỮ HAY DÙNG</b>
• Ôn từng thẻ một: Nhớ rồi, hoặc Chưa nhớ
• Panji tự xếp lịch ôn cho bạn
• Lật thẻ, trắc nghiệm, gõ lại hoặc nghe

<b>BẢN MIỄN PHÍ</b>
• Dịch 20 lượt mỗi ngày
• Tra từ, lưu tối đa 50 từ trong 1 bảng thuật ngữ

<b>PREMIUM (gói đăng ký)</b>
• Bỏ mức 20 lượt dịch mỗi ngày, tạo được nhiều bảng thuật ngữ
• Chụp ảnh giấy tờ, bảng thông báo để dịch, và dịch bằng camera trực tiếp
• Đọc văn bản dài: dán cả bài, chạm từ nào tra từ đó, dịch cả đoạn hoặc nghe từng câu
• Giá và thời hạn hiển thị trên cửa hàng

<b>DÀNH CHO AI</b>
• Người Việt đang làm việc ở nhà máy, văn phòng tại Đài Loan
• Người cần đọc thông báo, giấy tờ, tài liệu công việc bằng tiếng Trung phồn thể
• Du học sinh vừa học vừa làm tại Đài Loan

Góp ý cho Panji qua mục Góp ý trong app. Sẽ có người đọc thật.

Điều khoản: https://heywrite.euplabs.net/terms
```

### 3.4 Tiếng Trung giản thể — iOS `zh-Hans` · Play `zh-CN`

| Trường | Giá trị | Ký tự |
|---|---|---|
| Tên iOS | Panji 专业中越翻译・中英翻译 | 17/30 |
| Tên Android | Panji 专业中越翻译与中英翻译 | 17/30 |
| Phụ đề iOS | 繁体中文与越南语、英语互译 | 13/30 |
| Mô tả ngắn Android | 给在台湾工作的外籍人士：中文↔越南语、英语专业翻译，点一下就能查词义。 | 35/80 |
| Promotional Text iOS | 给在台湾工作的外籍同事：公司公告、工作说明、主管发来的消息，粘贴就能译成越南语或英语；中文词点一下，就能看拼音和意思。 | 59/170 |
| Từ khoá iOS | 越南语翻译,越南文翻译,越南翻译中文,越南语,英语翻译中文,翻译软件,翻译器,AI翻译,实时翻译,语音翻译,台湾,外籍,同事,公告,工作,术语,拼音,词典 | 77/100 |
| Mô tả dài | Android 792/4000 (tính cả thẻ) · iOS 729/4000 | |

**Nghĩa tiếng Việt để duyệt:** tên — Panji · Dịch chuyên ngành Trung–Việt · Dịch Trung–Anh · phụ đề — Dịch qua lại tiếng Việt, tiếng Anh với tiếng Trung phồn thể · mô tả ngắn — Như bản phồn thể. · promo — Như bản phồn thể, viết bằng từ ngữ Đại Lục.

**Khung mô tả dài:** Cùng khung với bản phồn thể, viết bằng tiếng Trung giản thể.

```
<b>给在台湾工作的外籍人士：中文 ↔ 越南语、英语专业翻译。</b>

公司公告、主管发来的消息、工作说明，粘贴就能译成越南语或英语；外籍同事用越南语或英语写好回复，也能译回繁体中文。中文词点一下，就能看拼音，以及越南语或英语的意思。<i>先核对，再照做。</i>

<b>▍中文 ↔ 越南语、英语</b>
・繁体中文译成越南语、英语，越南语、英语译成繁体中文
・打字、粘贴、语音输入都可以
・公告、工作消息、操作说明、技术文档，整段粘贴就能译
・译完可以复制、朗读、收藏

<b>▍译完，逐词核对</b>
・点一下中文词就能查，不用另开词典
・每个词附拼音，以及越南语或英语的意思
・一个词有几个意思，就分开列出，对照上下文选出正确的那一个
・汉字可以单独拆开查

<b>▍整理自己的术语表</b>
・工作中常遇到的词，点一下就收进术语表
・收藏的词会保留当时翻译的句子，回头查得到上下文
・翻译记录自动保存

<b>▍常用术语，记得住</b>
・术语卡一次一张：已记住，或还没记住
・复习时间由 App 自动安排
・翻卡、选择、输入、听力四种方式

<b>▍免费版</b>
・每天可翻译 20 次
・查词典、收藏单词：可建立 1 个术语表，最多 50 个词

<b>▍高级功能（订阅）</b>
・取消每日翻译次数上限，术语表可建多个
・拍照翻译文件与公告，实时相机翻译
・长文阅读：粘贴整篇文章，点任何一个词就能看到意思；整段翻译、逐句朗读
・价格与期限以商店显示为准

<b>▍适合谁</b>
・在台湾工厂、办公室工作的外籍人士
・需要看懂中文公告、表格、工作文件的外籍员工
・与外籍同事一起工作，需要把说明译成越南语或英语的团队

有建议请通过 App 内的意见反馈告诉我们——真的会有人看。

使用条款：https://heywrite.euplabs.net/terms
```

### 3.5 Tiếng Hàn — iOS `ko` · Play `ko-KR`

| Trường | Giá trị | Ký tự |
|---|---|---|
| Tên iOS | Panji: 대만 중국어 전문 번역 | 19/30 |
| Tên Android | Panji: 대만 중국어 전문 번역 | 19/30 |
| Phụ đề iOS | 번체 중국어·영어·베트남어 번역 | 17/30 |
| Mô tả ngắn Android | 대만에서 일하는 분을 위한 번체 중국어 전문 번역: 영어·베트남어로 번역하고 단어마다 확인. | 51/80 |
| Promotional Text iOS | 대만에서 일하시나요? 번체 중국어 공지, 메시지, 업무 지시를 붙여넣으면 영어나 베트남어로 번역하고, 단어를 탭하면 병음과 뜻을 보여 줍니다. | 79/170 |
| Từ khoá iOS | 번역기,중국어 번역기,번체자,한자사전,한자,병음,사전,음성,용어,업무,비즈니스,이메일,취업,유학,워홀,어플,번역앱,음성번역,공지 | 71/100 |
| Mô tả dài | Android 1147/4000 (tính cả thẻ) · iOS 1077/4000 | |

**Nghĩa tiếng Việt để duyệt:** tên — Panji: Dịch chuyên ngành tiếng Trung Đài Loan · phụ đề — Dịch tiếng Trung phồn thể · Anh · Việt · mô tả ngắn — Dịch chuyên ngành tiếng Trung phồn thể cho người làm việc tại Đài Loan: dịch sang Anh, Việt và tra từng từ. · promo — Làm việc tại Đài Loan? Dán thông báo, tin nhắn, hướng dẫn công việc bằng tiếng Trung phồn thể để dịch sang tiếng Anh hoặc Việt; chạm từ là xem pinyin và nghĩa.

**Khung mô tả dài:** Cùng khung với bản tiếng Anh, viết bằng tiếng Hàn; có dòng nói rõ không dịch sang tiếng Hàn, nghĩa từ hiện bằng tiếng Anh hoặc Việt.

```
<b>대만에서 일하시나요? 번체 중국어를 읽고, 용어를 확인하세요.</b>

Panji는 대만에서 일하는 분을 위한 번체 중국어 전문 번역 앱입니다. 회사 공지, 관리자의 메시지, 업무 지시를 붙여넣으면 전체를 영어 또는 베트남어로 번역하고, 중국어 단어를 탭하면 병음과 뜻을 보여 줍니다. <i>매끄러운 번역이 늘 정확한 번역은 아니니, 용어를 확인한 뒤에 따르세요.</i>

<b>▍번역 언어</b>
• 번체 중국어 ↔ 영어, 베트남어
• 한국어로의 번역은 지원하지 않습니다
• 단어 뜻은 영어 또는 베트남어로 표시됩니다

<b>▍번역</b>
• 입력, 붙여넣기, 음성으로 번역
• 공지, 업무 메시지, 작업 지시, 기술 문서를 통째로 붙여넣어 번역
• 영어로 쓴 답장을 번체 중국어로 옮겨 보내기
• 번역 결과를 복사하고, 듣고, 저장

<b>▍용어 하나하나 확인</b>
• 중국어 단어를 탭하면 바로 찾아볼 수 있어 사전 앱을 따로 열 필요가 없습니다
• 단어마다 병음과 뜻
• 뜻이 여러 개인 단어는 뜻별로 나누어 보여 주므로 문맥에 맞는 뜻을 고를 수 있습니다
• 한자를 한 글자씩 풀어 보기

<b>▍나만의 용어집</b>
• 직장에서 자주 만나는 단어를 탭 한 번으로 저장
• 저장한 단어에는 번역했던 문장이 함께 남아 문맥을 다시 찾을 수 있습니다
• 번역 기록 자동 저장

<b>▍자주 쓰는 용어 기억하기</b>
• 카드를 한 장씩 넘기며 복습
• 복습 일정은 앱이 알아서 잡아 줍니다
• 카드 뒤집기, 객관식, 입력, 듣기

<b>▍무료</b>
• 하루 20회 번역
• 단어 찾기, 용어집 1개에 최대 50개 저장

<b>▍프리미엄 (구독)</b>
• 하루 번역 횟수 제한 해제, 용어집 여러 개 만들기
• 공지·안내문 사진 번역, 실시간 카메라 번역
• 긴 글 읽기: 기사 전체를 붙여넣고 단어를 탭해 바로 찾아보기, 전체 번역 또는 문장별 듣기
• 가격과 기간은 스토어에 표시됩니다

<b>▍이런 분께 맞습니다</b>
• 대만의 공장·사무실에서 일하는 외국인 직장인
• 번체 중국어로 된 공지, 서류, 업무 문서를 읽어야 하는 분
• 대만에서 공부하며 일하는 유학생·워킹홀리데이 참가자

의견은 앱 안의 피드백으로 보내 주세요. 실제로 사람이 읽습니다.

이용약관: https://heywrite.euplabs.net/terms
```

### 3.6 Tiếng Indonesia — iOS `id` · Play `id`

| Trường | Giá trị | Ký tự |
|---|---|---|
| Tên iOS | Panji: Penerjemah Mandarin Pro | 30/30 |
| Tên Android | Panji: Penerjemah Mandarin Pro | 30/30 |
| Phụ đề iOS | Mandarin Taiwan - Inggris | 25/30 |
| Mô tả ngắn Android | Penerjemah profesional Mandarin Taiwan ↔ Inggris untuk yang bekerja di Taiwan. | 78/80 |
| Promotional Text iOS | Bekerja di Taiwan? Tempel pengumuman, pesan, atau instruksi kerja berbahasa Mandarin tradisional, lalu baca dalam bahasa Inggris. Ketuk kata untuk pinyin dan artinya. | 166/170 |
| Từ khoá iOS | terjemahan,terjemah,tionghoa,cina,english,translate,kerja,pabrik,kantor,pinyin,hanzi,kamus,bahasa | 97/100 |
| Mô tả dài | Android 2367/4000 (tính cả thẻ) · iOS 2297/4000 | |

**Nghĩa tiếng Việt để duyệt:** tên — Panji: Trình dịch tiếng Trung chuyên nghiệp · phụ đề — Tiếng Trung Đài Loan - tiếng Anh · mô tả ngắn — Dịch chuyên nghiệp tiếng Trung Đài Loan ↔ tiếng Anh cho người làm việc tại Đài Loan. · promo — Làm việc tại Đài Loan? Dán thông báo, tin nhắn, hướng dẫn công việc bằng tiếng Trung phồn thể để đọc bằng tiếng Anh; chạm từ để xem pinyin và nghĩa.

**Khung mô tả dài:** Cùng khung với bản tiếng Anh, viết bằng tiếng Indonesia; mục đầu nói rõ ngôn ngữ dịch là Trung phồn thể ↔ Anh, nghĩa từ hiện bằng tiếng Anh.

```
<b>Bekerja di Taiwan? Pahami bahasa Mandarin di tempat kerja, lalu cek istilahnya.</b>

Panji adalah penerjemah profesional Mandarin tradisional (Taiwan) ↔ bahasa Inggris untuk orang yang bekerja di Taiwan. Tempel pengumuman perusahaan, pesan dari atasan, atau instruksi kerja, lalu baca seluruh teksnya dalam bahasa Inggris. Ketuk kata Mandarin mana pun untuk melihat pinyin dan artinya dalam bahasa Inggris. <i>Terjemahan yang lancar belum tentu benar, jadi cek istilahnya sebelum mengikutinya.</i>

<b>BAHASA TERJEMAHAN</b>
• Mandarin tradisional → Inggris, dan Inggris → Mandarin tradisional
• Arti kata ditampilkan dalam bahasa Inggris

<b>TERJEMAHKAN</b>
• Ketik, tempel, atau ucapkan
• Pengumuman, pesan kerja, instruksi operasional, dokumen teknis: tempel satu paragraf sekaligus
• Tulis balasan dalam bahasa Inggris, lalu kirim dalam bahasa Mandarin tradisional
• Salin, dengarkan, atau simpan hasilnya

<b>CEK ISTILAH</b>
• Ketuk kata Mandarin untuk mencarinya, tanpa aplikasi kamus lain
• Pinyin dan arti dalam bahasa Inggris untuk setiap kata
• Beberapa arti dipisahkan agar Anda bisa memilih yang sesuai konteks
• Lihat uraian setiap karakter Hanzi

<b>DAFTAR ISTILAH ANDA</b>
• Simpan kata yang sering Anda temui di tempat kerja dengan satu ketukan
• Setiap kata yang disimpan ikut menyimpan kalimat yang Anda terjemahkan
• Riwayat terjemahan tersimpan otomatis

<b>INGAT ISTILAH YANG SERING DIPAKAI</b>
• Ulas satu kartu setiap kali
• Panji menjadwalkan ulasan untuk Anda
• Balik kartu, pilihan ganda, ketik, atau dengarkan

<b>GRATIS</b>
• 20 terjemahan per hari
• Cari kata dan simpan hingga 50 kata dalam satu daftar

<b>PREMIUM (langganan)</b>
• Menghapus batas terjemahan harian dan bisa membuat lebih dari satu daftar istilah
• Terjemahkan foto dokumen dan pengumuman, atau gunakan kamera langsung
• Baca teks panjang: tempel artikel, ketuk kata untuk mencarinya, terjemahkan seluruh bagian atau dengarkan per kalimat
• Harga dan periode ditampilkan di toko

<b>UNTUK SIAPA</b>
• Pekerja dari luar negeri di pabrik dan kantor di Taiwan
• Siapa pun yang perlu membaca pengumuman, formulir, dan dokumen kerja berbahasa Mandarin tradisional
• Mahasiswa internasional yang bekerja paruh waktu di Taiwan

Punya saran? Kirim lewat fitur Masukan di aplikasi. Ada orang sungguhan yang membacanya.

Ketentuan Penggunaan: https://heywrite.euplabs.net/terms
```

### 3.7 Tiếng Thái — iOS `th` · Play `th`

| Trường | Giá trị | Ký tự |
|---|---|---|
| Tên iOS | Panji: แปลจีนไต้หวันมืออาชีพ | 28/30 |
| Tên Android | Panji: แปลจีนไต้หวันมืออาชีพ | 28/30 |
| Phụ đề iOS | จีนไต้หวัน - อังกฤษ | 19/30 |
| Mô tả ngắn Android | แปลภาษาจีนไต้หวัน ↔ อังกฤษแบบมืออาชีพ สำหรับคนที่ทำงานในไต้หวัน | 63/80 |
| Promotional Text iOS | ทำงานที่ไต้หวันใช่ไหม วางข้อความประกาศ ข้อความ หรือคำสั่งงานภาษาจีนตัวเต็ม แล้วอ่านเป็นภาษาอังกฤษ แตะคำเพื่อดูพินอินและความหมาย | 127/170 |
| Từ khoá iOS | แปล,ภาษาจีน,จีนตัวเต็ม,english,พินอิน,พจนานุกรม,ทำงาน,โรงงาน,คำศัพท์,แปลภาษา,จีนกลาง | 84/100 |
| Mô tả dài | Android 1783/4000 (tính cả thẻ) · iOS 1713/4000 | |

**Nghĩa tiếng Việt để duyệt:** tên — Panji: Dịch tiếng Trung Đài Loan chuyên nghiệp · phụ đề — Tiếng Trung Đài Loan - tiếng Anh · mô tả ngắn — Dịch chuyên nghiệp tiếng Trung Đài Loan ↔ tiếng Anh cho người làm việc tại Đài Loan. · promo — Làm việc tại Đài Loan? Dán thông báo, tin nhắn, hướng dẫn công việc bằng tiếng Trung phồn thể để đọc bằng tiếng Anh; chạm từ để xem pinyin và nghĩa.

**Khung mô tả dài:** Cùng khung với bản tiếng Anh, viết bằng tiếng Thái; mục đầu nói rõ ngôn ngữ dịch là Trung phồn thể ↔ Anh, nghĩa từ hiện bằng tiếng Anh.

```
<b>ทำงานที่ไต้หวันใช่ไหม อ่านภาษาจีนที่ทำงานให้เข้าใจ แล้วตรวจคำศัพท์ให้มั่นใจ</b>

Panji คือแอปแปลภาษาจีนตัวเต็ม (ไต้หวัน) ↔ ภาษาอังกฤษแบบมืออาชีพ สำหรับคนที่ทำงานในไต้หวัน วางประกาศของบริษัท ข้อความจากหัวหน้า หรือคำสั่งงาน แล้วอ่านทั้งข้อความเป็นภาษาอังกฤษ แตะคำภาษาจีนคำไหนก็ได้เพื่อดูพินอินและความหมายภาษาอังกฤษ <i>คำแปลที่อ่านลื่นไม่ได้แปลว่าถูกเสมอ ตรวจคำศัพท์ก่อนทำตาม</i>

<b>▍ภาษาที่แปล</b>
• ภาษาจีนตัวเต็ม → ภาษาอังกฤษ และภาษาอังกฤษ → ภาษาจีนตัวเต็ม
• ความหมายของคำแสดงเป็นภาษาอังกฤษ

<b>▍แปล</b>
• พิมพ์ วาง หรือพูด
• ประกาศ ข้อความงาน คู่มือการทำงาน เอกสารเทคนิค: วางทั้งย่อหน้าได้เลย
• เขียนคำตอบเป็นภาษาอังกฤษ แล้วส่งกลับเป็นภาษาจีนตัวเต็ม
• คัดลอก ฟังเสียง หรือบันทึกผลแปล

<b>▍ตรวจคำศัพท์</b>
• แตะคำภาษาจีนเพื่อค้นหา ไม่ต้องเปิดแอปพจนานุกรมอื่น
• พินอินและความหมายภาษาอังกฤษของแต่ละคำ
• คำที่มีหลายความหมายจะแยกแสดงทีละความหมาย เลือกให้ตรงกับบริบทได้
• แยกดูตัวอักษรจีนทีละตัว

<b>▍รายการคำศัพท์ของคุณ</b>
• แตะครั้งเดียวเพื่อบันทึกคำที่เจอบ่อยในที่ทำงาน
• คำที่บันทึกจะเก็บประโยคที่คุณแปลไว้ด้วย
• ประวัติการแปลบันทึกอัตโนมัติ

<b>▍จำคำศัพท์ที่ใช้บ่อย</b>
• ทบทวนคำศัพท์ทีละการ์ด
• Panji จัดตารางทบทวนให้
• พลิกการ์ด ตัวเลือก พิมพ์ตอบ หรือฟัง

<b>▍ใช้ฟรี</b>
• แปลได้วันละ 20 ครั้ง
• ค้นหาคำ และบันทึกได้สูงสุด 50 คำใน 1 รายการ

<b>▍พรีเมียม (สมัครสมาชิก)</b>
• ยกเลิกเพดานการแปลรายวัน และสร้างรายการคำศัพท์ได้หลายรายการ
• แปลจากรูปถ่ายเอกสารและประกาศ หรือใช้กล้องแบบเรียลไทม์
• อ่านข้อความยาว: วางบทความ แตะคำเพื่อค้นหา แปลทั้งตอน หรือฟังทีละประโยค
• ราคาและระยะเวลาแสดงในสโตร์

<b>▍เหมาะกับใคร</b>
• คนต่างชาติที่ทำงานในโรงงานและสำนักงานในไต้หวัน
• คนที่ต้องอ่านประกาศ แบบฟอร์ม และเอกสารงานภาษาจีนตัวเต็ม
• นักศึกษาต่างชาติที่ทำงานพาร์ตไทม์ในไต้หวัน

มีคำแนะนำ ส่งมาทางเมนูข้อเสนอแนะในแอปได้เลย มีคนอ่านจริง

ข้อกำหนดการใช้งาน: https://heywrite.euplabs.net/terms
```

### 3.8 Tiếng Tagalog (Filipino) — chỉ Google Play, App Store không có ngôn ngữ này — iOS `fil` · Play `fil`

| Trường | Giá trị | Ký tự |
|---|---|---|
| Tên iOS | Panji: Tagasalin ng Mandarin | 28/30 |
| Tên Android | Panji: Tagasalin ng Mandarin | 28/30 |
| Phụ đề iOS | Traditional Chinese at English | 30/30 |
| Mô tả ngắn Android | Propesyonal na tagasalin ng Chinese ↔ English para sa trabaho sa Taiwan. | 72/80 |
| Promotional Text iOS | Nagtatrabaho sa Taiwan? I-paste ang anunsyo, mensahe, o tagubilin sa trabaho na nasa Traditional Chinese at basahin ito sa English. | 131/170 |
| Từ khoá iOS | salin,tagasalin,chinese,english,taiwan,trabaho,pinyin,diksyunaryo | 65/100 |
| Mô tả dài | Android 2504/4000 (tính cả thẻ) · iOS 2434/4000 | |

**Nghĩa tiếng Việt để duyệt:** tên — Panji: Trình dịch tiếng Trung (tên Google Play) · phụ đề — (không dùng — App Store không có tiếng Tagalog) · mô tả ngắn — Trình dịch chuyên nghiệp Trung ↔ Anh cho công việc tại Đài Loan. · promo — (không dùng — App Store không có tiếng Tagalog)

**Khung mô tả dài:** Cùng khung với bản tiếng Anh, viết bằng tiếng Tagalog; mục đầu nói rõ ngôn ngữ dịch là Trung phồn thể ↔ Anh, nghĩa từ hiện bằng tiếng Anh.

```
<b>Nagtatrabaho sa Taiwan? Unawain ang Chinese sa trabaho at suriin ang mga termino.</b>

Ang Panji ay propesyonal na tagasalin ng Traditional Chinese (Taiwan) ↔ English para sa mga nagtatrabaho sa Taiwan. I-paste ang anunsyo ng kumpanya, mensahe ng iyong supervisor, o mga tagubilin sa trabaho, at basahin ang buong teksto sa English. I-tap ang anumang salitang Chinese para makita ang pinyin at kahulugan nito sa English. <i>Hindi laging tama ang salin kahit mukhang maayos, kaya suriin muna ang mga termino bago sundin.</i>

<b>WIKA NG SALIN</b>
• Traditional Chinese → English, at English → Traditional Chinese
• Nasa English ang kahulugan ng mga salita

<b>MAGSALIN</b>
• Mag-type, mag-paste, o magsalita
• Mga anunsyo, mensahe sa trabaho, tagubilin sa proseso, teknikal na dokumento: i-paste ang buong talata
• Isulat ang sagot mo sa English at ipadala ito sa Traditional Chinese
• Kopyahin, pakinggan, o i-save ang resulta

<b>SURIIN ANG MGA TERMINO</b>
• I-tap ang salitang Chinese para hanapin ito, hindi na kailangan ng ibang dictionary app
• Pinyin at kahulugan sa English ng bawat salita
• Hiwalay na ipinapakita ang bawat kahulugan ng salitang maraming ibig sabihin, para mapili mo ang angkop
• Tingnan ang breakdown ng bawat karakter

<b>SARILI MONG LISTAHAN NG TERMINO</b>
• I-save sa isang tap ang mga salitang madalas mong makita sa trabaho
• Kasama ng bawat na-save na salita ang pangungusap na isinalin mo
• Awtomatikong nase-save ang history ng pagsasalin

<b>TANDAAN ANG MGA TERMINONG MADALAS GAMITIN</b>
• Mag-review ng tig-isang card
• Ang Panji ang mag-iiskedyul ng mga review mo
• Flip card, multiple choice, pagta-type, o pakikinig

<b>LIBRE</b>
• 20 salin bawat araw
• Maghanap ng salita, at mag-save ng hanggang 50 sa isang listahan

<b>PREMIUM (subscription)</b>
• Inaalis ang limitasyon sa salin bawat araw, at puwedeng gumawa ng higit sa isang listahan
• Isalin ang litrato ng dokumento at anunsyo, o gamitin ang live camera
• Magbasa ng mahabang teksto: i-paste ang artikulo, i-tap ang salita para hanapin, isalin ang buong bahagi o pakinggan bawat pangungusap
• Makikita sa store ang presyo at tagal

<b>PARA KANINO</b>
• Mga dayuhang nagtatrabaho sa pabrika at opisina sa Taiwan
• Sinumang kailangang magbasa ng anunsyo, form, at dokumento sa trabaho na nasa Traditional Chinese
• Mga international student na nagpa-part-time sa Taiwan

May mungkahi? Ipadala sa Feedback sa loob ng app. May totoong taong nagbabasa nito.

Mga Tuntunin: https://heywrite.euplabs.net/terms
```

---

## 4. Đẩy lên store và đo — sau khi duyệt

### 4.1 Thứ tự đẩy

| Bước | Lên kệ khi nào | Công cụ |
|---|---|---|
| 1. Lưu mốc đo trước khi đổi (mục 4.2) | — | thứ hạng tìm kiếm + lượt hiển thị iOS theo gian hàng, ghi vào `Finalized/aso/_logs/` |
| 2. Android: tên, mô tả ngắn, mô tả dài — các ngôn ngữ được duyệt | **ngay** khi commit (Google còn duyệt chữ, thường trong vài giờ) | `play_push_screenshots.mjs --mode push --metadata-only` — chỉ ghi chữ, không đụng ảnh; log giữ chữ trước khi ghi |
| 3. iOS: mở bản nháp 2.10.9 | — | `asc_ensure_editable_version.mjs --version 2.10.9` (Product đã tải build 71 và 72 của 2.10.9, mới nhất 23/09) |
| 4. iOS: tên + phụ đề, từ khoá, mô tả, Promotional Text vào bản nháp 2.10.9 | **cùng lúc**, khi Product gắn build, viết What's New, gửi duyệt và Apple duyệt | `asc_push_appinfo_name_subtitle.mjs` · `asc_push_version_metadata.mjs` |

**Cần Product chốt:** ngày gửi duyệt 2.10.9 và người chịu trách nhiệm; What's New của build 72 (chỉ Product biết build có gì).

### 4.2 Đo — chỉ số, mốc, ngưỡng, ngày đọc

| | iOS | Android |
|---|---|---|
| Chỉ số sớm (đọc được ngay) | thứ hạng tìm kiếm của cụm trong tên/phụ đề ở từng gian hàng | như iOS (cùng cụm) |
| Chỉ số chính | Impression → Product Page View → lượt tải lần đầu, theo gian hàng | store listing visitors → acquisitions, theo quốc gia |
| Đọc được chưa | Impression/PPV: được. Lượt tải theo gian hàng: đường đọc hiện có chưa ra dòng nào | **chưa** — `com.eup.bamii` không có file báo cáo trong kho Play đang nối |
| Ngày đọc | 28 ngày sau khi 2.10.9 lên kệ | 28 ngày sau ngày đẩy |

**Mốc thứ hạng cho đối tượng mới, 24/09/2026 (App Store, top 200):** VN — `phiên dịch tiếng trung` #69 · `dịch tiếng trung` #177 · `dịch tiếng đài loan`, `tiếng đài loan`, `tiếng trung phồn thể`, `dịch tiếng hoa` ngoài top ~185 · TW — `越南文翻譯`, `越南語翻譯`, `中越翻譯`, `中英翻譯`, `英文翻譯` ngoài top ~170 · US — `chinese translator`, `traditional chinese`, `taiwanese mandarin` ngoài top ~150 · KR — `중국어 번역기` ngoài top ~180.

**Ngưỡng coi là hỏng:** sau 28 ngày, Panji vẫn chưa vào top 100 ở `dịch tiếng đài loan` (VN) hoặc `中越翻譯` (TW); hoặc xuất hiện đánh giá phàn nàn về tường trả phí, mặt chữ giản thể, hay thiếu thuật ngữ.

**Giới hạn phải biết:** lượt xem trang sản phẩm iOS rất nhỏ (vài chục lượt mỗi 15 ngày, cộng mọi gian hàng) nên tỉ lệ chuyển đổi 28 ngày không đủ để kết luận; thứ hạng là chỉ số dùng được sớm nhất. Tên zh-Hant bỏ `日文翻譯` và `單字庫` — mất hai thứ hạng đang có (#41, #18) vì hai cụm đó thuộc nhóm người Đài học tiếng Nhật, không phải đối tượng mới; lượt đo TW ngày 09/09 vì vậy không còn đọc được.

---

## 5. Rủi ro và việc cho đội khác

| # | Việc | Ai | Vì sao |
|---|---|---|---|
| R1 | Đọc soát bản ngữ `zh-Hant`, `zh-Hans`, `ko` | người bản ngữ | chữ do AI viết; `config/team-roster.md` chưa có ai khai năng lực ba tiếng này |
| R11 | Gian hàng VN (khoảng 80% lượt hiển thị iOS) nay đọc bản `vi` viết cho người Việt đi làm ở Đài Loan | Leader MKT · UA | người ở Việt Nam đang học tiếng Nhật/Trung sẽ không còn thấy mình trong listing; theo dõi thứ hạng VN và đánh giá mới trong 28 ngày |
| R12 | Người Việt ở Đài Loan dùng Apple ID Đài Loan thì tìm trong gian hàng TW — nơi chỉ bản phồn thể và tiếng Anh được lập chỉ mục | UA | cụm tiếng Việt chỉ kéo người dùng Apple ID Việt Nam; nhóm dùng Apple ID Đài Loan cần quảng cáo tìm kiếm hoặc trang sản phẩm riêng ở TW |
| R13 | Mở thêm ngôn ngữ đích tiếng Indonesia, Thái, Tagalog trong app | Product | listing ba tiếng đã lên (bản 5) nhưng chỉ hứa Trung ↔ Anh; máy dịch eUp đã dịch được Indonesia và Tagalog, Thái còn lẫn chữ Hán; nghĩa từ trong từ điển vẫn chỉ có tiếng Anh/Việt |
| R14 | Soát bản ngữ `id`, `th`, `fil` | người bản ngữ | chữ do AI viết; Thái và Tagalog chưa có ai trong đội đọc được |
| R2 | Đồng bộ `fastlane/metadata/**` trong mã nguồn app với bản đã duyệt, hoặc bỏ bước upload metadata khỏi lane | Product | `STORE_LISTING_Panji.md` ghi fastlane là "nguồn áp dụng thật"; lane `upload_ios_metadata` / `upload_android_metadata` ở lần phát hành kế sẽ ghi đè cả 5 ngôn ngữ về chữ người học cũ, và Play không lưu lịch sử chữ |
| R3 | Ảnh cửa hàng vẫn nói "收藏單字 / 適時複習" (lưu từ, ôn đúng lúc) | designer-aso | chữ mới nói dịch và tra lại từ, ảnh vẫn kể chuyện học từ |
| R4 | Chưa có chú âm, giọng đọc Đài Loan; tách từ chưa phân biệt phồn/giản | Product | người đọc ở Đài Loan gặp đúng ba chỗ này đầu tiên (ROADMAP v3.5 còn khoá) |
| R5 | Câu ví dụ trả giản thể dù đã chọn phồn thể | Product | lỗi đã ghi 09/09; với người Đài, sai mặt chữ là mất uy tín |
| R6 | Màn hình giấy phép thiếu dòng ghi công JMdict | dev | tài liệu kho mục từ 24/09 ghi đang vi phạm giấy phép trên bản đã phát hành |
| R7 | Người đi làm soi quyền riêng tư trước khi dán tài liệu: nhãn quyền riêng tư khai theo dõi (Device ID), tên người bán là tên cá nhân, onboarding mở bằng vòng học từ | Product | nhóm đích mới xét bảo mật và độ chuyên nghiệp trước khi thử; chữ store đã bỏ lời mời dán "tài liệu họp" |
| R8 | `brand-voice-panji.md` còn thứ bậc thông điệp cũ, điều kiện 05/09 "không gọi cả app là app phồn thể", và `brand-safety.md` còn ghi "không nhắm người Nhật học tiếng Trung" | em-thu-ky | quyết định 24/09 thay các dòng này; KB phải theo, không thì lượt viết sau lại theo chuẩn cũ |
| R9 | Nối nguồn lượt tải: báo cáo lượt tải App Store Connect theo gian hàng + kho báo cáo Play cho `com.eup.bamii` | UA + quản trị Play Console | thiếu hai nguồn này thì 28 ngày sau vẫn không trả lời được định vị mới thắng hay thua |
| R10 | Blocker F — Panji và Mazii/Hanzii cùng nhà giành chung từ khoá từ điển | chủ sản phẩm | lượt này đã gỡ từ khoá từ điển trùng; cần chốt ranh giới để lượt sau không lặp lại |

**Danh mục iOS: giữ `Education`, tạm thời.** Chưa có bằng chứng lượt duyệt (khoảng 78% lượt hiển thị) đến từ ô nào — bảng xếp hạng danh mục, Today hay "Có thể bạn cũng thích" — nên chưa biết đổi danh mục tác động thế nào. Xét lại khi có thứ hạng trong danh mục và tỉ trọng duyệt theo gian hàng sau 28 ngày. Danh mục Android không đổi được qua API.

---

## 6. Brand Compliance Check (brand-auditor Mode C)

**Verdict:** PASS kèm FLAG · **Score:** 90/100

| Hạng mục | Kết quả | Ghi chú |
|---|---|---|
| Brand Voice | PASS | Điềm (không thúc, không đếm nợ) · Thật (không tên thuật toán; gỡ `srs`, `anki` khỏi từ khoá en-US đang bán; gỡ câu "biển hiệu, thực đơn" và "bánh mì ghi nhớ" của bản đang bán) · Giữ lời (bảng 1.1 có cột miễn phí/trả phí) |
| Visual Identity | — | lượt này chỉ chữ |
| Messaging | FLAG | thông điệp mới nhất quán, nhưng lệch thứ bậc thông điệp đang ghi trong KB (R8) |
| Market Localization | PASS | TW: 軟體 · 專案 · 上班族 · 意見回饋 · ngoặc 「」; Đại Lục: 软件 · 文档 · 职场人士 · 意见反馈; phồn/giản nói như hai hệ chữ, không đặt tên gọi chính trị |

- [FLAG] Định vị "app dịch tiếng Trung Đài Loan cho người nước ngoài" thay điều kiện 05/09 "không gọi cả app là app phồn thể" — theo quyết định của Leader MKT ngày 24/09; vẫn không nói 注音, TOCFL, không hứa giọng đọc Đài Loan.
- [PASS] Người lao động nước ngoài: chỉ nói việc đọc hiểu thông báo, giấy tờ, tài liệu công việc; không kể hoàn cảnh lao động để gây thương cảm (brand-safety.md).
- [FLAG] Chữ bản ngữ AI viết (R1).

---

## 7. Phản biện The Evil (Sharp, 24/09/2026) — đã xử lý thế nào

Bản 1 bị chấm Flawed (3/10). Bản 2 sửa như bảng dưới; bản 3 giữ mọi sửa đổi về độ chính xác và trả phí, riêng hai dòng đầu và dòng bản vi được Leader MKT quyết khác (mục 0).

| Phản biện | Xử lý |
|---|---|
| Nhãn "chuyên ngành / 專業 / 전문" trong tên và phụ đề vượt quá thứ app làm được | Gỡ khỏi mọi tên và phụ đề; giữ ở câu mở và phần "dành cho ai" như mô tả đối tượng; ghi điều kiện đưa lại vào tên (mục 2) |
| Tên zh-Hant đi ngược luật "tên giữ cụm có cầu thật", bỏ `單字庫` (đo 63) | Giữ nguyên tên đang bán — đã có thứ hạng 18/41/45 đo 24/09 |
| Ba trụ lời hứa rơi vào chỗ bản miễn phí chặn | Chụp ảnh dịch rời khỏi phụ đề; thêm mục Miễn phí / Premium ghi đủ 20 lượt/ngày, 1 sổ × 50 từ, chụp ảnh và camera là Premium; gỡ từ khoá chỉ dẫn tới tính năng trả phí |
| Bản vi viết ngược bằng chứng người học | Bản vi mở bằng câu người dùng thật, giữ cụm người học, thêm người tự học vào "dành cho ai", không dùng nhãn chuyên ngành |
| Câu mở dựa khảo sát 209 nhân viên Nhật áp cho mọi ngôn ngữ | Ghi rõ là giả thuyết (mục 2); vi đổi sang câu mở có bằng chứng; store không dẫn số 81% |
| iOS đổi lẻ Promotional Text trước → hai thông điệp trên một trang | Mọi ô iOS đổi cùng lúc với 2.10.9 |
| Không có điều kiện đúng/sai; số mốc cộng trùng | Thêm mục 4.2 (chỉ số, mốc thứ hạng, ngưỡng, ngày đọc); bỏ mọi số lượt hiển thị tuyệt đối, chỉ giữ tỉ trọng (VN khoảng 80%, cả hai cách đếm đều ra như vậy) |
| fastlane có thể ghi đè | Thêm R2 cho Product |
| Mời dán tài liệu họp trong khi quyền riêng tư chưa rõ | Gỡ "tài liệu họp / biên bản họp / meeting notes"; thêm R7 |
| Tỉ trọng gian hàng VN ≠ người xem bản vi | Viết lại theo "gian hàng"; bản en-US cũng tới người xem VN và JP |
| Từ khoá trùng Mazii/Hanzii | Gỡ từ khoá từ điển trùng; thêm R10 |
| Bản Android đang bán có thể cũ hơn (2.4.5) | **Không đúng** — kênh production của Play là 2.10.8 (versionCode 69), cùng bản với iOS |
| Chạy thử ≥20 đoạn chuyên ngành trước khi dùng nhãn | Chưa chạy được (cần máy thật cài app); nhãn đã gỡ khỏi tên/phụ đề nên lượt này không phụ thuộc phép thử — phép thử là điều kiện để đưa nhãn trở lại |

---

## 8. Đã đẩy — 24/09/2026

| Lượt | Store | Ngôn ngữ | Trạng thái | Log |
|---|---|---|---|---|
| Bản 3 (nhầm đối tượng) | Google Play | 5 ngôn ngữ | đã thay bằng bản 4 sau khoảng 1 giờ | `play-metadata-dich-chuyen-nganh-<locale>_20260924.json` |
| Bản 3 | App Store | 5 ngôn ngữ | chỉ nằm trong bản nháp, đã ghi đè bằng bản 4 | `ios-*-dich-chuyen-nganh*_20260924.json` |
| **Bản 4** | Google Play | `zh-TW` `en-US` `vi` `zh-CN` `ko-KR` | **đang bán**, đọc lại khớp từng chữ, ảnh không đổi | `play-metadata-nguoi-nuoc-ngoai-tw-<locale>_20260924.json` |
| **Bản 4** | App Store | `zh-Hant` `en-US` `vi` `zh-Hans` `ko` | **bản nháp 2.10.9**, đọc lại khớp từng chữ | `ios-appinfo-nguoi-nuoc-ngoai-tw_20260924.json` · `ios-version-metadata-nguoi-nuoc-ngoai-tw-<locale>_20260924.json` |
| **Bản 5** | Google Play | `id` `th` `fil` (mở mới) | **đang bán**, đọc lại khớp từng chữ; chưa có ảnh riêng nên Play hiện ảnh của en-US | `play-metadata-nguoi-nuoc-ngoai-tw-{id,th,fil}_20260924.json` |
| **Bản 5** | App Store | `id` `th` (mở mới) | **bản nháp 2.10.9**, đọc lại khớp; đã điền supportUrl/marketingUrl từ en-US | `ios-appinfo-nguoi-nuoc-ngoai-tw-id-th_20260924.json` · `ios-version-metadata-nguoi-nuoc-ngoai-tw-{id,th}_20260924.json` · `ios-version-urls-nguoi-nuoc-ngoai-tw-{id,th}_20260924.json` |
| Mốc trước khi đổi | cả hai | 5 ngôn ngữ | chữ đang bán trước 24/09 + thứ hạng + tỉ trọng lượt hiển thị | `pa-metadata-dich-chuyen-nganh-baseline_20260924.json` |

**Bản iOS chỉ lên kệ khi Product:** đồng bộ `fastlane/metadata/**` với bản 5 (R2) — nay 7 ngôn ngữ iOS, gồm hai ngôn ngữ mới `id` và `th`; gắn build mới nhất của 2.10.9; viết What's New cho cả 7 ngôn ngữ (Apple đòi đủ khi gửi bản cập nhật); gửi duyệt.

**Phản biện:** The Evil chạy trên bản 1; bản 4 đổi đối tượng theo chỉ đạo trực tiếp của Leader MKT và giữ nguyên mọi sửa đổi về độ chính xác, trả phí, đo lường của bản 2 — chưa chạy lại toàn bộ vòng phản biện.

---

## 9. Kiểm lại toàn bộ — 24/09/2026 (sau bản 5)

| Hạng mục | Kết quả |
|---|---|
| Chữ trên store so với bản duyệt | Google Play 8/8 ngôn ngữ, App Store 7/7 ngôn ngữ (bản nháp 2.10.9) khớp từng ký tự — đọc thẳng qua API sau lần đẩy cuối |
| Trang Google Play công khai | cả 8 ngôn ngữ đã hiện tên và mô tả ngắn mới (Google đã duyệt) |
| Trần ký tự, thẻ định dạng, ký tự Apple từ chối, từ khoá trùng | không có lỗi |
| Soát ngôn ngữ độc lập (GPT-5.5, vai người bản ngữ) cho phồn thể, giản thể, Hàn, Indonesia, Thái, Tagalog | 6/6 kết luận "sửa nhỏ"; đã sửa và đẩy lại cả hai store |

**Đã sửa sau lượt soát:**
- Phụ đề phồn thể / giản thể đổi thành `繁體中文與越南文、英文互譯` / `繁体中文与越南语、英语互译`, vì bản cũ đọc như app dịch cả Việt ↔ Anh.
- Bỏ cụm "dùng tiếng mẹ đẻ" (母語 / 母语). Bản mới ghi rõ: đồng nghiệp viết bằng tiếng Việt hoặc tiếng Anh.
- Bản giản thể: 主管发来的消息, 已记住 / 还没记住, 复习时间由 App 自动安排.
- Bản Hàn: bỏ `간체`, đổi `통역` thành `음성번역` (vì 통역 ngụ ý phiên dịch trực tiếp), đổi `문서 사진` thành `공지·안내문 사진` (tránh hiểu là dịch file).
- Bản Indonesia: sửa 6 chỗ ngữ pháp và độ tự nhiên.
- Bản Thái: sửa 4 chỗ, gồm bỏ từ lóng ชัวร์.
- Bản Tagalog: sửa 5 chỗ, gồm `operasyon` → `proseso` (vì operasyon dễ hiểu là phẫu thuật).
- Mọi ngôn ngữ: "nhà máy, văn phòng, công ty" gộp thành "nhà máy, văn phòng", vì hai mục sau trùng nhau.

**Chưa chuẩn — ngoài phần chữ:**
- Ảnh cửa hàng vẫn kể chuyện học từ. Các ngôn ngữ zh-CN, ko-KR, id, th, fil chưa có ảnh riêng nên hiện ảnh của bản tiếng Anh.
- Bản nháp iOS 2.10.9 chưa có What's New ở cả 7 ngôn ngữ; Apple đòi đủ trước khi gửi duyệt.
- Trang iOS đang bán vẫn là chữ cũ cho tới khi 2.10.9 được duyệt.
- Chữ ở ba ngôn ngữ Thái, Tagalog, Indonesia chưa qua người bản ngữ thật.
