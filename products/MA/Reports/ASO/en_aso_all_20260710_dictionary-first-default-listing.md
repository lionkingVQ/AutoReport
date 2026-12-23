# ASO Asset Proposal: Mazii — Default Store Listing (English) — App Store + Google Play

> **Report Date:** 10/07/2026
> **Period:** N/A (asset production — không gắn kỳ)
> **Nguồn:** App Store Connect (app id 933081417) + iTunes Lookup API (live fetch), Google Play scraper (live fetch, `com.mazii.dictionary`), web scrape trực tiếp App Store listing (subtitle + IAP), knowledge-base (product/feature-gating, product/packages-pricing, product/global, strategy/positioning-global, strategy/positioning-us), research độc lập (WebSearch/WebFetch 10/07/2026 — đối thủ trực tiếp + landscape AI-positioning)
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** UA & ASO Producer (AI-assisted) — 3 nhánh research song song (iOS competitor+keyword, Android competitor+keyword, AI-positioning landscape) → tổng hợp copy → chờ The Evil phản biện
> **Yêu cầu bởi:** Leader MKT - Lương Thân (LuongTD)

---

## ⭐ BẢNG DUYỆT NHANH — Tổng hợp variant cần thay đổi

> Gom mọi thay đổi copy/asset để duyệt 1 lượt. Copy đã qua 1 vòng verify độc lập (feature-truth + brand voice + char-limit). Cột **Khuyến nghị** = bản đề xuất chốt; **Variant B** = bản A/B test. Chi tiết ở section tương ứng.

**🔑 Quyết định Tên App — ✅ CHỐT giữ A (Leader MKT duyệt 10/07/2026):** **A `Mazii: Japanese Dictionary`** (35/50) > C `Japanese Dictionary - Mazii` (34 — giữ làm A/B test sau, không đổi ngay) > B `Mazii: AI Japanese Dictionary` (24 — loại). Chi tiết §3.2.

### 1. App Store (iOS — English U.S., default)

| # | Field | Hiện tại | ✅ Khuyến nghị | Variant B (A/B) | Ký tự | Review? | § |
|---|-------|----------|----------------|-----------------|:-----:|:-------:|:--:|
| 1 | **App Name** | `Mazii: Japanese Dictionary` | **GIỮ** `Mazii: Japanese Dictionary` | *(test)* `Japanese Dictionary - Mazii` | 26/30 | Không | §3.2 |
| 2 | **Subtitle** | `1M+ Words, Grammar, JLPT & AI` | `Words, Grammar & AI Translator` | `170K+ Words & AI Translator` | 30 · 27 | Có | §3.3 |
| 3 | **Keyword Field** | *(nội bộ)* | `english,kanji,grammar,camera,translate,handwriting,furigana,vocab,srs,jlpt,n5,n4,n3,n2,n1,radical` | — | 97/100 | Có (kèm version) | §3.4 |
| 4 | **Promotional Text** | *(hiện có)* | **Dùng NGAY (evergreen):** `Look up any Japanese word by text, camera, or handwriting. AI Translate handles full sentences in context — not word by word. Your dictionary and translator in one.` | **Swap ~T10–11 (seasonal 12):** `The next JLPT is in December — plenty of time to get ready...` | 164 · 168 | **Không** | §3.5 |
| 5 | **Description** | *(không nhắc AI; "1M entries" sai)* | Viết lại readability-first — mở bằng "moment" → dictionary → 4 cách tra (Handwrite+Camera đầu) → AI Translate → AI luyện nói (gói AI) → Notebook → JLPT → community | — | 3.393/4.000 | Có | §3.6 |

### 2. Google Play (Android — English, default)

| # | Field | Hiện tại | ✅ Khuyến nghị | Variant B (A/B) | Ký tự | § |
|---|-------|----------|----------------|-----------------|:-----:|:--:|
| 6 | **App Title** | `Mazii - Japanese Dictionary` | **GIỮ** `Mazii - Japanese Dictionary` (AI dời sang Short Desc — Title chỉ 30 ký tự) | — | 27/30 | §4.2 |
| 7 | **Short Description** | `Learn Japanese vocabulary better with Japanese - English dictionary & translator` | `Japanese Dictionary & AI Translator. Translate sentences & study for JLPT.` | `Japanese Dictionary & AI Translator. Look up by text, camera, or handwriting.` | 74 · 77 | §4.3 |
| 8 | **Long Description** | *(không nhắc AI, có typo)* | Viết lại SEO+readable — above-fold front-load keyword; AI luyện nói gắn tag "(AI plan)"; **sửa typo** dòng ngôn ngữ | — | 3.266/4.000 | §4.4 |

> 🔴 **Sửa 2 lỗi bản đầu:** (1) Play Title = **30 ký tự** (không phải 50) → title "Mazii: Japanese Dictionary & AI Translator" (42) bản đầu **vượt giới hạn → đã bỏ**, AI dời sang Short Desc. (2) **"1M+ Words" sai** — 1 triệu là số USER cộng đồng, không phải số từ (kho ~170K JA→EN) → sửa thành "170K+".

### 3. Screenshot — 8 ảnh, cấu trúc MỚI (dùng chung iOS + Android)

| # | Caption chính | Nội dung | §5 |
|---|---------------|----------|:--:|
| 1 | `170K+ Words, Your Japanese Dictionary` | Từ điển (hook) | SS1 |
| 2 | `Can't Read a Kanji? Draw It` | Handwriting (yêu thích #1) | SS2 |
| 3 | `Scan Any Sign or Menu Instantly` | Camera (yêu thích #2) | SS3 |
| 4 | `Speak or Type — Find Any Word` | Voice + Text (2 cách còn lại) | SS4 |
| 5 | `AI Translate Full Sentences in Context` | AI Translate | SS5 |
| 6 | `Practice Speaking, AI Scores Your Pronunciation` | AI luyện nói (gói AI) | SS6 |
| 7 | `Turn Any Lookup into a Flashcard` | Notebook | SS7 |
| 8 | `Join 1M+ Learners — Free to Start` | Community + CTA | SS8 |

> **Sản xuất:** Google Play có 7/8 ảnh → thiếu 1. Guard: màn hình KHÔNG show "unlimited free" (OCR/AI/Notebook đều có cap free). SS1 badge chỉ số từ điển, KHÔNG đặt "1M+" (số cộng đồng) lên màn tra từ.

### 4. Điều kiện / gate trước khi publish

- ✅ **GATE AI đã MỞ:** Product xác nhận **hết bug dịch** (Leader MKT 10/07/2026) → đẩy AI mạnh ở Subtitle iOS + Screenshot (SS5-6) + Description thoải mái. Framing §2.2 (AI gắn hành vi cụ thể) vẫn giữ như good practice.
- 📅 **JLPT — đã sửa:** kỳ tháng 7 ĐÃ QUA (05/07); tệp US chỉ có kỳ **tháng 12** → Promo + What's New dùng bản evergreen NGAY, swap seasonal-12 vào ~T10–11.
- ✅ **Community "1M+" đã xác nhận:** Leader MKT xác nhận số cộng đồng thật **>1 triệu** (10/07) → "1M+" ở SS8 + Description hợp lệ.
- ⚠️ **Còn cần Product verify:** (a) 4 cặp ngôn ngữ CN/KR/FR/FIL–JA có thật không (Long Desc Android); (b) *pitch accent* (nếu có → thêm keyword). **Offline: ĐÃ rõ — có, gói Premium**; **URL `terms-of-user.html`: Leader MKT xác nhận ĐÚNG (10/07)**; **Footer chuẩn (Privacy Policy + Terms of user + Support) BẮT BUỘC ở cuối MỌI long description.**
- 📊 **Baseline đo lường** (§9): chưa có keyword-rank US/EN; setup trước publish để đo delta.
- 🔵 **Ngoài scope:** iOS English (U.K.) + VN locale drift (§2.3) — review riêng sau.

**Còn cần Leader MKT chốt:** chọn Variant A/B cho Subtitle (#2), Short Desc (#7), Promo (#4 timing). *(Tên app ✅ đã chốt giữ A; gate AI ✅ mở; community 1M+ ✅ xác nhận.)*

---

## 0. Bối cảnh & phạm vi

**Chỉ đạo từ Leader MKT:** Mazii định vị "từ điển tiếng Nhật hàng đầu/tốt nhất". Trụ cột lõi = **Từ điển + AI dịch**. Mọi tính năng khác (Notebook, Flashcard, JLPT, Community, News...) là **bổ trợ**. Điểm chạm đầu tiên (App Name, Short Description, mở đầu Long Description, screenshot #1) phải nói về Từ điển trước. Trong 8 screenshot: tối thiểu 5 cái đầu nói Từ điển (+AI dịch), 3 cái sau nói tính năng bổ trợ.

**Phạm vi:** Store listing **mặc định** (English) — App Store "English (U.S.)" (locale chính, không phải Mac, không phải các locale khác) + Google Play "Default listing" (en/us). Không đụng iOS English (U.K.)/VN locale hay CPP — chỉ flag drift ở §8, không sửa (ngoài scope yêu cầu).

**Về báo cáo cũ liên quan:** Có 1 execution proposal Play Store (11/04/2026) và 1 metadata set macOS (02/07/2026) trùng phần scope. Theo quyết định của Leader MKT, báo cáo này **phân tích lại độc lập từ đầu** (không tham chiếu 2 báo cáo trên để tránh anchor vào định vị "essential companion/AI ngang hàng" đã lệch với chỉ đạo hôm nay). 2 báo cáo cũ giữ nguyên trong `Reports/ASO/`, không xoá/sửa.

**Ngôn ngữ output:** Copy bằng tiếng Anh (đúng ngôn ngữ listing đang sửa — English default). Phần lý luận/proposal bằng tiếng Việt theo quy định report.

---

## 1. Nguồn dữ liệu & độ tin cậy

| Nguồn | Chi tiết | Độ tin cậy |
|-------|----------|------------|
| iTunes Lookup API (live, 10/07/2026) | Title, description, rating (4.625/352), version 6.8.38 — app id 933081417, US | CONFIRMED |
| Scrape trực tiếp trang App Store US (2 lần độc lập) | Subtitle thật + tên In-App Purchase | CONFIRMED (không có API JSON đối chiếu — xem giới hạn) |
| Google Play scraper (live, 10/07/2026, đã fix lỗi import + pin version trong `requirements.txt`) | Title, short desc, long desc, rating (4.61/92,589), 7 screenshots, video | CONFIRMED |
| `knowledge-base/product/feature-gating.md` (24/04/2026) | Danh sách tính năng AI-exclusive thật (chat, chấm phát âm, sửa ngữ pháp, giải nghĩa từ, model dịch) | CONFIRMED — nguồn Firebase event list nội bộ |
| Research độc lập 3 nhánh (WebSearch, 10/07/2026) | Đối thủ iOS + Android, AI-positioning landscape | CONFIRMED cho phần có URL trích dẫn; phần suy luận đã đánh dấu riêng |
| Raw Data/Market Metrics/kw Ranking | Đã check — **không có** file rank keyword cho US/EN (chỉ có JP/VN/TW/ID) | Data Gap thật, xem §8 |

**Giới hạn đã biết:**
- Subtitle iOS lấy qua scrape HTML (không có trong iTunes Lookup API) — tin cậy cao (2 lần fetch khớp) nhưng chưa đối chiếu bằng JSON thứ 2 độc lập.
- Không có công cụ đo search volume tuyệt đối (Sensor Tower/AppTweak keyword tool không có trong MCP hiện tại) — Keyword relevance dưới đây là **proxy** từ (a) tần suất đối thủ dùng keyword trong Title/Subtitle thật, (b) mức khớp tính năng THẬT của Mazii — không phải volume số liệu tuyệt đối.
- Reddit (r/LearnJapanese) bị chặn ở tầng crawler của WebSearch trong phiên này (lỗi 400/403) — đã dùng nguồn thay thế tương đương (WaniKani Community, Renshuu Forums, bài tổng hợp Reddit của bên thứ 3).

---

## 2. Phát hiện quan trọng — ĐỌC TRƯỚC KHI DUYỆT COPY

### 2.1 Mazii **đã** gắn AI vào iOS, nhưng kiểu tag rời rạc, và **không đồng bộ** với Android

- **Subtitle iOS US hiện tại (chưa từng biết trước report này, lấy qua scrape trực tiếp 2 lần khớp nhau):** `"1M+ Words, Grammar, JLPT & AI"` — "AI" bị nhồi cuối chuỗi, không có framing/context gì.
- **2 gói In-App Purchase trên iOS đặt tên trực tiếp bằng AI:** "Learn with AI" ($15.49), "Premium With AI" ($18.99).
- **Description iOS (đã verify qua API) và toàn bộ Long Description Android hiện tại: KHÔNG nhắc AI một chữ nào.**
- → Đây **không phải case phải tạo claim AI mới từ đầu** — Mazii đã bán AI trên iOS. Vấn đề là **positioning debt giữa 2 nền tảng lẫn giữa Subtitle và Description cùng 1 nền tảng**: nói "AI" ở 1 chỗ (subtitle 30 ký tự, tên IAP), im lặng hoàn toàn ở chỗ khác (description, toàn bộ Android). Việc thêm AI vào Description/Android trong proposal này là **đồng bộ 1 sự thật đã tồn tại**, không phải claim mới.

### 2.2 Rủi ro buzzword "AI-powered" — có evidence thật, đặc biệt nặng ở đúng category dictionary

- App Store 2025 có 557.000 app mới (+24% YoY), phần lớn tự gắn biến thể "AI-powered" — nhãn AI đơn thuần **không còn là lợi thế**, thậm chí bị hoài nghi ([Forbes](https://www.forbes.com/sites/josipamajic/2026/03/24/the-apple-app-store-is-flooded-with-ai-slop-and-legitimate-developers-are-paying-for-it/)).
- **Bằng chứng trực tiếp trong category dictionary:** khi Google thay ô định nghĩa từ điển bằng "AI Overview", phản ứng cực gắt — *"The helpful dictionary box has been replaced by a useless AI overview"* ([Google Chrome Community](https://support.google.com/chrome/thread/427664852)). Oxford Dictionary chủ động định vị **ngược** với AI: *"definitions backed by Oxford Languages' rigorous editorial process, not AI-generated approximations"* — dùng "không phải AI" làm điểm tin cậy.
- Trong nhóm đối thủ dictionary tiếng Nhật (Takoboto 4.8★/51, Yomiwa 4.7★/1.1K, Shirabe Jisho 4.9★/8.6K, Nihongo 4.8★/1.8K, Midori 4.8★/211 trên iOS; Takoboto 4.82★/12.5K, Akebi 4.70★/2.8K trên Android) — **không app rating cao nào dùng chữ "AI"** trong Title/Subtitle. App duy nhất nhồi "AI" (JAccent) có rating/traction nhỏ hơn nhiều (4.6★/197).
- **Pattern app AI sống sót qua soi xét** (Duolingo Max, Google Translate, imiwa?, DeepL, Bunpo, ELSA): luôn **gọi tên hành vi/cơ chế cụ thể** ("Explain My Answer", "Understand"/"Ask", "translate glosses on-device — privately", "AI Tutor") — **không** dùng "AI-powered" như tính từ mô tả cả app.
- **Rủi ro riêng của Mazii:** có review thật (độ tin cậy trung bình, chưa xác định ngày/version) phản hồi bản dịch *"translating gibberish, displaying numbers or dollar signs instead of proper translations"*. → Copy dưới đây **neo AI vào hành vi cụ thể** (dịch theo ngữ cảnh câu, chấm phát âm, sửa ngữ pháp, giải nghĩa từ — đều có trong `feature-gating.md`), **không** claim "chính xác tuyệt đối" cho AI translate.

**Quyết định framing áp dụng cho toàn bộ copy dưới đây:** AI xuất hiện dưới tên **"AI Translator"/"AI Translate"** (danh từ/cụm cụ thể, không dùng "AI-powered"), luôn gắn với 1 hành vi đo được (dịch nguyên câu theo ngữ cảnh, giải thích ngữ pháp, chấm phát âm) — theo đúng khuyến nghị rút ra từ 3 nhánh research.

### 2.3 Locale drift đã phát hiện (flag, không sửa trong scope này)

| Locale | Title/Subtitle hiện tại | Ghi chú |
|--------|------------------------|---------|
| iOS English (U.S.) — **default, scope báo cáo này** | Title "Mazii: Japanese Dictionary" / Subtitle "1M+ Words, Grammar, JLPT & AI" | Baseline sửa trong báo cáo này |
| iOS English (U.K.) | Title cũ **"Mazii: Dict. to learn Japanese"** | Lệch với US, chưa update — đã biết từ báo cáo mac 02/07 |
| iOS Việt Nam | Subtitle **"Learn Japanese, Kanji, JLPT"** (khác hẳn US, không có AI, không có "1M+ Words") | Phát hiện mới trong research này |
| Android en/US | Title "Mazii - Japanese Dictionary" | Baseline sửa trong báo cáo này |

→ Khuyến nghị: sau khi duyệt bộ US/default này, review riêng English (U.K.) và các locale khác để đồng bộ — **không nằm trong scope proposal này**.

---

## 3. PHẦN A — App Store (iOS, English U.S. — default)

### 3.1 Keyword Strategy (Apple: Title + Subtitle + Keyword field = 160 ký tự indexed, không trùng token)

| Keyword | Relevance (1-10) | Lý do | Field |
|---------|-------------------|-------|-------|
| japanese dictionary | 10 | Core category term, mọi đối thủ top rating đều dùng đúng cụm này trong Title | Title (giữ) |
| grammar | 7 | Feature thật (Grammar Search), research xác nhận **không đối thủ dictionary nào claim rõ grammar search** — differentiator thật, ít cạnh tranh | Subtitle |
| ai translator / ai translate | 7 | Feature thật (model dịch AI, verified `feature-gating.md`); Mazii **đã** gắn AI trên iOS (subtitle+IAP) — đồng bộ, không phải claim mới. Tránh dùng "AI" trần (xem §2.2) | Subtitle (dạng cụm cụ thể, không dùng "AI" đơn) |
| jlpt, n5-n1 | 8 | Feature thật (500 mock test), volume nhóm learner nghiêm túc cao, seasonal (kỳ thi 7/2026 đang tới gần) — chuyển từ Subtitle xuống Keyword field để nhường chỗ AI Translator/Grammar (JLPT vẫn còn trong Promotional Text + Description) | Keyword field |
| kanji, english, camera, translate, handwriting, furigana, radical, vocab, srs | 4-7 | Long-tail feature-match thật, phủ semantic cluster | Keyword field |
| pitch accent, offline | 2, 4 | **Chưa verify** Mazii có tính năng này đầy đủ → KHÔNG dùng | Không dùng |

### 3.2 App Name — Đánh giá 3 phương án → ✅ CHỐT GIỮ `Mazii: Japanese Dictionary` (Leader MKT duyệt 10/07/2026)

> **3 phương án cân nhắc** (áp cho CẢ Apple App Name ≤30 VÀ Google Play Title ≤30 — lưu ý Play = **30**, KHÔNG phải 50 như §4.2 bản đầu ghi nhầm):
> - **A.** `Mazii: Japanese Dictionary` (26 ký tự) — hiện tại iOS
> - **B.** `Mazii: AI Japanese Dictionary` (29 ký tự)
> - **C.** `Japanese Dictionary - Mazii` (27 ký tự)

**Bảng điểm (thang 1–10):**

| # | Tiêu chí | A | B | C |
|---|----------|:---:|:---:|:---:|
| 1 | Keyword indexation & vị trí "Japanese Dictionary" | 7 | 6 | **9** |
| 2 | CTR / scannability | 7 | 6 | **8** |
| 3 | Brand equity & recall (US awareness ~0) | **7** | 5 | 5 |
| 4 | Rủi ro (AI scrutiny / index loss / complaint) | **9** | 3 | 5 |
| 5 | Differentiation vs đối thủ | 5 | 4 | **7** |
| | **TỔNG /50** | **35** | **24** | **34** |

**Kết luận: A (35) > C (34) > B (24) → chọn A, giữ nguyên `Mazii: Japanese Dictionary`. ✅ Leader MKT đã CHỐT 10/07/2026: giữ A (C giữ lại làm A/B test sequential sau, không đổi ngay).**

- **B bị loại (24):** đưa "AI" vào tên dính cả 3 rủi ro — (a) Apple/Play siết review app tự claim AI (§2.2), (b) đổi cấu trúc Title, (c) khuếch đại complaint dịch lỗi vào field hiển thị mạnh nhất. Thêm nữa "AI" trong Title **trùng token** với "AI Translator" ở Subtitle → Apple không index trùng, chỉ tốn chỗ. Differentiation của B đi đúng vào pattern JAccent — app duy nhất nhồi "AI" trong tên, traction thấp nhất nhóm (4.6★/197 vs Shirabe 4.9★/8.6K).
- **A thắng C sát nút (35 vs 34) — thắng bằng risk-adjusted:** C (`Japanese Dictionary - Mazii`) mạnh hơn ở vị trí keyword (token 1) + CTR, đúng khuyến nghị `metadata-rules.md`. NHƯNG cả A lẫn C đều đã chứa cụm "Japanese Dictionary" liền mạch, index đầy đủ (exact-phrase ngang nhau) — lợi thế của C chỉ là positional-weighting nhỏ, **chưa verify riêng cho Mazii**; trong khi đổi tên (C) phải trả cost thật: xáo trộn index-history trên field nặng nhất, đúng lúc install iOS US đang giảm. A là incumbent → giữ = downside ~0. **→ C KHÔNG bị loại: là ứng viên A/B test số 1** (validate bằng đo thật rồi mới đổi, không đổi mù).

**Tương tác với Subtitle (vì chọn A — không có AI trong tên → Subtitle phải gánh AI):** giữ đề xuất Subtitle `Words, Grammar & AI Translator` (§3.3). Subtitle 30 ký tự không đủ chỗ spell hành vi AI đầy đủ → hành vi đo được ("dịch nguyên câu theo ngữ cảnh", "grammar check") phải nêu rõ ở Description + Promotional Text (§3.5, §3.6) để "AI Translator" không đứng trần (khép kín framing §2.2).

**Falsification (đã sửa cho khả thi):** App Name KHÔNG A/B test đồng thời được trên App Store (PPO chỉ test icon/screenshot/preview; CPP không đổi được App Name) → phải đo **sequential (trước–sau)** ≥4 tuần mỗi phía, tránh chồng mùa JLPT, đọc theo significance (vài chục nghìn impression/nhánh, KHÔNG phải 1.000), bỏ 2 tuần đầu re-index. Nếu C cho CTR/impression category-search cao hơn A ≥10% mà không sụt ranking kéo dài → "giữ A" là sai, nên đổi sang C. Có thể chạy Google Play Store Listing Experiments song song (nếu còn hỗ trợ test Title ở US) làm cross-check.

**Ký tự — cả 3 đều ≤30 ở CẢ Apple lẫn Play** (A=26, B=29, C=27). ✅

### 3.3 Subtitle — 30/30

> **Hiện tại:** `1M+ Words, Grammar, JLPT & AI` (AI tag rời rạc, không framing)
> **Đề xuất A:** `Words, Grammar & AI Translator` (30/30)

**Lý do thay đổi:**
- **Algorithm:** Title đã có "Japanese Dictionary" → Subtitle không lặp token, dùng "Words/Grammar/AI Translator" làm 3 secondary keyword mới, không trùng Title (đúng luật 30-30-100 của Apple).
- **User:** Đúng chỉ đạo dictionary-first → AI co-equal: "Words" (dictionary depth), "Grammar" (differentiator thật, ít đối thủ dictionary claim), "AI Translator" (cụm cụ thể, không phải "AI" trần — theo khuyến nghị §2.2).
- **Evidence:** Research xác nhận **imiwa? và DeepL** — 2 case AI sống sót qua soi xét trong đúng category này — đều gắn AI với 1 danh từ/hành vi cụ thể, không dùng "AI" như tính từ đứng riêng.

**Variant B (A/B test):** `170K+ Words & AI Translator` (27/30)
- Khác: bỏ "Grammar", thêm số liệu proof-of-depth. **Số ĐÃ SỬA:** dùng `170K+` (số mục từ điển JA→EN thật) — KHÔNG dùng "1M+ Words" như bản trước. "1 triệu" trong data là **số USER cộng đồng**, KHÔNG phải số từ (kho từ thật ~170K JA→EN + 140K EN→JA) → gán "1M+ Words" là sai bản chất, rủi ro số liệu không verify được. Nếu muốn giữ social-proof "1M+" thì phải gắn ĐÚNG danh từ USER: `1M+ Users & AI Translator` (25/30).
- Khi nào chọn: nếu muốn ưu tiên proof-of-depth (số liệu) hơn differentiator (Grammar).

**Trade-off:** Bỏ "JLPT" khỏi Subtitle (chuyển xuống Keyword field) — JLPT vẫn indexed nhưng không còn hiển thị ngay trên search results. Đánh đổi này ưu tiên đúng 2 trụ cột Leader MKT yêu cầu (Từ điển + AI dịch) thay vì nhồi cả 4 khái niệm (Words/Grammar/JLPT/AI) vào 30 ký tự như hiện tại — vốn đang khiến AI bị đọc thành tag phụ cuối câu.

**Falsification:** Nếu sau publish, impression US KHÔNG đổi (nghĩa là vấn đề nằm ở discovery/awareness — đúng như `positioning-us.md` đã flag "0 mention Reddit" — chứ không phải copy) NHƯNG CTR giảm so với baseline §9 sau ≥2 tuần ≥1.000 impression → đổi Subtitle là sai hướng, nên revert về bản cũ hoặc test hướng khác (vd Variant B).

### 3.4 Keyword Field — 97/100

```
english,kanji,grammar,camera,translate,handwriting,furigana,vocab,srs,jlpt,n5,n4,n3,n2,n1,radical
```

Không trùng token với Title/Subtitle. Không dùng "app"/"free"/"dictionary"/"japanese" (đã ở Title). Không dùng "ai" đơn lẻ (đã có "AI Translator" nguyên cụm ở Subtitle — nhồi thêm "ai" 1 từ vào Keyword field không tăng match, chỉ tốn 3 ký tự).

### 3.5 Promotional Text — 170 ký tự (không index, đổi bất cứ lúc nào)

> ⚠️ **Đính chính thời điểm (quan trọng):** kỳ JLPT tháng 7/2026 = **05/07/2026 → ĐÃ QUA** (hôm nay 10/07). Listing default = **US**, mà **Mỹ chỉ tổ chức kỳ tháng 12** (không có kỳ tháng 7). → Bản cũ ("JLPT July is almost here", "500 practice tests") sai kép: sai mùa + khẳng định số đề chưa chốt. Thay bằng 2 biến dưới. (Nguồn: [Japan Foundation — JLPT 05/07/2026](https://jfmo.org.ph/jlpt/) · [AATJ — JLPT ở Mỹ chỉ có kỳ 12](https://aatj.org/jlpt-us/).)

**Biến B — evergreen (DÙNG NGAY, không lệ thuộc mùa):** (164/170)
```
Look up any Japanese word by text, camera, or handwriting. AI Translate handles full sentences in context — not word by word. Your dictionary and translator in one.
```

**Biến A — seasonal, neo kỳ tháng 12 (SWAP VÀO ~T10–T11/2026 khi kỳ tới gần):** (168/170)
```
The next JLPT is in December — plenty of time to get ready. Practice N5–N1 mock tests, translate full sentences with AI, and check grammar as you go. Any word, any way.
```

**Lý do:** Promo không index → chọn theo mùa vụ, không vì keyword. Kỳ 12 còn ~5 tháng, urgency thấp → dùng **evergreen (B) trước**, đóng bằng 2 trụ cột (dictionary + AI Translate gắn hành vi "full sentences in context"). Số đề JLPT đổi thành "N5–N1 mock tests" (không khẳng định "500" — feature-gating chưa chốt con số). Warm, invite, không fear-based ("plenty of time" thay vì dọa trượt).

### 3.6 Description — 3.393/4.000 ký tự (KHÔNG index → viết cho NGƯỜI ĐỌC muốn đọc: narrative, cảm xúc, dictionary + AI đứng đầu)

```
You're standing in front of a kanji you can't read. A word slips past you in a meeting in Tokyo. You're a week out from your JLPT and juggling five apps just to get through one page.

There's a simpler way. Mazii is a Japanese dictionary first — built to hand you the right answer the moment you need it.

A DICTIONARY THAT GOES DEEP
When you look something up, you need the full picture. Mazii covers 170,000+ Japanese–English and 140,000+ English–Japanese entries, each with native pronunciation, clear definitions, usage notes, and real example sentences — so you learn not just what a word means, but how people actually use it. Every one of 12,000+ kanji comes with its readings, meanings, and stroke order.

GRAMMAR, NOT JUST WORDS
Most dictionaries stop at vocabulary. Mazii doesn't. Look up any grammar point the same way you look up a word — from N5 basics to N1, each one explained with clear examples and real usage.

FOUR WAYS TO LOOK ANYTHING UP
Typing Japanese is the hard part — so Mazii lets you skip it. The two our learners reach for most:
- Handwriting: draw a kanji you can't read or type, stroke by stroke, and find it in seconds.
- Camera: point your phone at a sign, a menu, a label, a page of a textbook — and read it on the spot.
And when you'd rather type or talk:
- Voice: say the word out loud and get results.
- Text: type in kanji, hiragana, katakana, or romaji.

AI TRANSLATE THAT READS THE WHOLE SENTENCE
A dictionary gives you one word at a time. Mazii's AI Translate takes a full sentence or conversation and reads it in context — so the translation makes sense, instead of a word-by-word guess. Not sure why a word is used that way? Ask the AI to explain it in plain English.

PRACTICE SPEAKING, GET FEEDBACK
Talk to Mazii's AI in Japanese. It listens to your pronunciation and points out what to work on, checks your grammar when you write, and keeps the conversation going — the kind of coaching you'd usually only get from a tutor. It's part of Mazii's AI plan.

REMEMBER WHAT YOU LOOK UP
Every word you search can become a flashcard in your own notebook. Review with listening, speaking, writing, and matching exercises — so today's lookups become words you keep for good.

READY FOR JLPT
Prepare with N5–N1 mock tests built to match the real exam — vocabulary, grammar, reading, and listening. Track your progress and know where to focus before exam day.

WHEN YOU WANT TO GO FURTHER
Read real Japanese news and tap any word to understand it on the spot, then join a community of over a million learners helping each other every day.

GO PREMIUM
Remove ads, add offline lookup and translation for when you're off the grid, and go unlimited on camera lookups and your notebook. Step up to an AI plan for pronunciation coaching, grammar feedback, and Mazii's full set of AI translation models.

MADE FOR EVERYONE LEARNING JAPANESE
- Living or working in Japan — understand daily life as it happens
- Studying for JLPT — one app for every level
- Teaching yourself — real tools, no more app-switching
- Traveling — signs, menus, and documents, decoded on the go
- Following a textbook (Genki, Minna no Nihongo) — your dictionary and grammar, always open

Start free today. Look up your first word and feel the difference.

Privacy Policy: https://mazii.net/privacy-policy.html
Terms of user: https://mazii.net/terms-of-user.html

Support: support@mazii.net
```

**Thay đổi so với bản trước (5 fix bám feature-truth + brand):**
1. **[Critical] "over 1,000,000 entries" → "170,000+ JA–EN + 140,000+ EN–JA … 12,000+ kanji":** 1 triệu là số USER cộng đồng, KHÔNG phải số mục từ điển → sửa về số thật (đã tách 1M xuống mục community).
2. **Header "THE MOST ACCURATE…" → "A DICTIONARY THAT GOES DEEP":** bỏ superlative vô căn cứ (banned brand pattern + có complaint dịch lỗi thật).
3. **Mục luyện nói: gate đúng gói AI** — thêm "It's part of Mazii's AI plan" + GO PREMIUM nêu rõ AI plan; hạ "GET CORRECTED / tells you exactly what to fix" → "GET FEEDBACK / points out what to work on".
4. **Community "over a million learners":** Leader MKT xác nhận 10/07 số cộng đồng thật >1 triệu → dùng "over a million" (không hedge nữa).
5. **News "instant translation built in" → "tap any word to understand it":** tránh ngụ ý dịch AI vô hạn free.

*Giữ nguyên (đã đạt): mở đầu 3 "moment" show-don't-tell; thứ tự dictionary-first → grammar → 4 cách tra (Handwriting + Camera lên đầu đúng user research) → AI → bổ trợ; offline gắn rõ Premium; JLPT không con số; AI luôn dạng cụm gắn hành vi; CTA invite.*
*📌 **Footer chuẩn (BẮT BUỘC luôn có ở cuối MỌI long description — Leader MKT chốt 10/07):** Privacy Policy + Terms of user (`terms-of-user.html` — Leader MKT xác nhận ĐÚNG, không phải lỗi gõ) + Support. Đã thêm vào cả iOS + Android.*

---

## 4. PHẦN B — Google Play (Android, English default)

### 4.1 Keyword Strategy (Google: Title 30 + Short Desc 80 + Long Desc — cả 3 đều indexed)

| Keyword | Relevance (1-10) | Lý do | Field |
|---------|-------------------|-------|-------|
| japanese dictionary | 10 | Xuất hiện trong Title 6/8 đối thủ khảo sát; Title hiện tại đã có | Title (giữ) |
| ai translator | 7 | Feature thật (đã claim AI trên iOS). **KHÔNG nhét vào Title** — Play Title chỉ 30 ký tự, hết chỗ sau "Mazii: Japanese Dictionary" (xem §4.2); đưa vào Short Desc (indexed) thay thế | Short Desc + Long Desc |
| jlpt | 8 | Feature thật, seasonal, research xác nhận volume learner nghiêm túc cao | Short Desc + Long Desc |
| japanese english dictionary / translator | 8-9 | Baseline đã có "dictionary"/"translator" trong Short Desc — giữ, không mất equity | Short Desc (giữ), Long Desc |
| kanji, grammar, handwriting, camera/OCR, furigana | 5-7 | Feature thật, đã có trong Long Desc baseline — tăng density hợp lý, không nhồi | Long Desc |
| offline dictionary | 6 | USP lặp lại nhiều nhất ở nhóm top-rating Android (Takoboto/Akebi/Jisho/Vidalingua) | **[CẦN XÁC MINH]** Mazii có offline đầy đủ không trước khi claim — KHÔNG dùng cho đến khi Product xác nhận |
| pitch accent | 4 | Niche hiếm, JAccent/Midori có | **[CẦN XÁC MINH]** — không dùng nếu chưa confirm |

### 4.2 App Title — GIỮ `Mazii - Japanese Dictionary` (KHÔNG thêm "& AI Translator")

> **Hiện tại:** `Mazii - Japanese Dictionary` (27 ký tự)
> **Đề xuất:** GIỮ NGUYÊN. Tùy chọn: đổi separator `-` → `:` để đồng bộ iOS (`Mazii: Japanese Dictionary`, 26 ký tự) — thuần cosmetic, lợi ích nhỏ, cân nhắc.

> 🔴 **SỬA LỖI bản đầu:** bản đầu ghi "Play Title = 50 ký tự" và đề xuất `Mazii: Japanese Dictionary & AI Translator` (**42 ký tự**). **Google Play Title chỉ 30 ký tự** (từ 2021) → title 42 ký tự VƯỢT giới hạn, KHÔNG hợp lệ. Bỏ phương án đó.

**Lý do:**
- **Char limit:** Play Title = 30 → sau "Mazii - Japanese Dictionary" (27) không còn chỗ cho "& AI Translator". "AI" không nhét được vào Title Android.
- **Nhất quán app-name decision (§3.2):** phương án đưa AI vào tên (option B) đã bị loại vì rủi ro AI-scrutiny + trùng token — áp cho cả Play.
- **AI Translator chuyển sang Short Desc** (§4.3) — field indexed, above-the-fold, đủ chỗ, đúng vai trò tuyên bố trụ cột thứ 2.

**Trade-off:** Play Title không mang "translator" → mất 1 vị trí index ở Title. Bù lại: Short Desc (indexed, above-the-fold) gánh trọn 2 trụ cột; tránh rủi ro AI-in-name; giữ index-history của title hiện tại (không đổi cấu trúc).

### 4.3 Short Description — field INDEXED + above-the-fold (chỗ tuyên bố 2 trụ cột + gánh AI thay Title)

> **Hiện tại:** `Learn Japanese vocabulary better with Japanese - English dictionary & translator` (80/80 — không có AI, không có JLPT)

**Biến B — hành vi AI Translate + intent JLPT (KHUYẾN NGHỊ mặc định):** (74/80)
```
Japanese Dictionary & AI Translator. Translate sentences & study for JLPT.
```
- 2 trụ cột (Dictionary + AI Translator). AI gắn hành vi đo được ("translate sentences"). Keyword indexed thêm: *translate, sentences, JLPT* (high-intent). Emotional: có mục tiêu, được đồng hành.

**Biến A — nhấn 2 cách tra được yêu thích (camera + handwriting):** (77/80)
```
Japanese Dictionary & AI Translator. Look up by text, camera, or handwriting.
```
- 2 trụ cột + neo điểm khác biệt sản phẩm (viết tay + camera). Keyword indexed: *camera, handwriting*. Emotional: tự tin/nhẹ nhõm.

**Chọn variant:** Short Desc INDEXED → ưu tiên keyword value ⇒ mặc định **Biến B** (bắt cụm search-intent JLPT high-volume). Đổi sang **Biến A** khi muốn nhấn khác biệt sản phẩm (camera/handwriting) thay vì phủ keyword. Cả 2 đặt cụm trụ cột ở đầu chuỗi (Play weight đầu chuỗi mạnh nhất) và phủ 2 nhóm keyword khác nhau. **Đây là field gánh "AI Translator" thay cho Title** (Title 30 ký tự không đủ chỗ — §4.2).

### 4.4 Long Description — ≈3.360/4.000 ký tự (ĐƯỢC Google index → vừa readable vừa SEO; above-fold chứa keyword front-loaded; đã thêm footer chuẩn)

```
Mazii is a Japanese dictionary and AI translator in one app — look up any word by camera, handwriting, or voice, and translate full sentences in context.

Whether you're just starting out or preparing for JLPT, Mazii gives you accurate definitions, native pronunciation, kanji readings, and clear grammar explanations, so you learn and use Japanese the right way.

LOOK UP JAPANESE, ANY WAY YOU CAN
Typing Japanese is hard, so Mazii gives you four ways to search:
- Handwriting: draw a kanji you can't read and Mazii recognizes it on the spot
- Camera: point your camera at signs, menus, manga, or documents for instant lookup and translation
- Voice: say a word out loud and get the meaning
- Text: type in kanji, hiragana, katakana, romaji, or English
Every entry comes with native audio pronunciation, detailed meanings, example sentences, and kanji stroke order. Japanese-to-Japanese lookup is supported too.

AI TRANSLATOR THAT UNDERSTANDS CONTEXT
A dictionary tells you what a single word means. The Mazii AI translator goes further:
- Translate full sentences and conversations at once, reading the context instead of going word by word
- Ask the AI to explain a grammar point or word nuance in plain English
- Break a Japanese sentence into parts to see how the grammar fits together
- Translate anything on your screen while you use another app (Premium)

PRACTICE SPEAKING WITH AI (AI plan)
Talk to the Mazii AI in Japanese. It listens to your pronunciation and tells you what to fix, checks your grammar as you write, and keeps the conversation going — real practice, not just flashcards.

GRAMMAR SEARCH — NOT JUST WORDS
Look up any grammar pattern the same way you look up a word, from N5 basics to N1, each with a clear explanation and natural example sentences.

NOTEBOOK & FLASHCARDS
Turn any word you look up into a flashcard. Save vocabulary, kanji, and grammar into your own notebook, then review with listening, speaking, writing, and word-matching exercises. Sync across your devices.

JLPT PRACTICE TESTS (N5–N1)
Get ready for the exam with JLPT mock tests from N5 to N1, covering vocabulary, kanji, grammar, reading, and listening in the real exam format.

READ JAPANESE NEWS
Learn Japanese by reading daily news, with fast translation built in so you can understand real articles the way they're actually written.

COMMUNITY
Join more than 100,000 active learners helping each other with questions, answers, and study tips.

WHAT'S INSIDE
- 170,000+ Japanese–English dictionary entries
- 140,000+ English–Japanese entries
- 12,000+ kanji with meanings, onyomi and kunyomi readings, and examples
- 500+ grammar structures explained with examples
- A community of more than 1,000,000 users contributing data
- Offline dictionary and translation (Premium)

Mazii also works as a:
- English–Japanese Dictionary & Translator
- Vietnamese–Japanese Dictionary & Translator
- Chinese–Japanese Dictionary & Translator
- Korean–Japanese Dictionary & Translator
- Indonesian–Japanese Dictionary & Translator
- French–Japanese Dictionary & Translator
- Filipino–Japanese Dictionary & Translator

Download Mazii free and start learning Japanese today.

Use the online Mazii dictionary and AI translator at: https://mazii.net

Privacy Policy: https://mazii.net/privacy-policy.html
Terms of user: https://mazii.net/terms-of-user.html

Support: support@mazii.net
```

**Thay đổi so với bản trước:**
1. **Above-fold (câu đầu, 153 ký tự)** front-load `Japanese dictionary` + `AI translator` + 3 cách tra — tối ưu snippet search Android.
2. **Khối luyện nói gắn `(AI plan)`** (mirror cách offline/screen-translate gắn `(Premium)`) — chấm phát âm/sửa ngữ pháp/AI chat đều là gói AI, không để ngụ ý free.
3. **Sửa typo** dòng ngôn ngữ (bản cũ lặp nhầm "Korean … Chinese Japanese Dictionary") → 7 cặp ngôn ngữ đúng, format `X–Japanese Dictionary & Translator`.
4. Spine bám iOS (dictionary → 4 cách tra, nhấn handwriting+camera → AI translate → AI speaking → notebook → JLPT → news → community → data → languages). JLPT không con số. Offline `(Premium)`. Community phân biệt đúng 1M tổng vs 100k active.

**Keyword density (đếm lại từ 502 token — không keyword nào >5%):**

| Keyword | Số lần | Density |
|---------|--------|---------|
| japanese | 20 | 3.98% |
| translator / translate / translation | 17 | 3.39% |
| dictionary | 12 | 2.39% |
| grammar | 9 | 1.79% |
| ai | 8 | 1.59% |
| kanji | 7 | 1.39% |
| jlpt | 3 | 0.60% |

`japanese` (3.98%) và nhóm `translator` (3.39%) là 2 domain keyword chính, đều dưới cap stuffing 5% (`metadata-rules.md`). Bản trước tính `japanese` 7.69% do đếm gộp cả cụm ngôn ngữ lặp — bản này phân bổ đều hơn, tự nhiên hơn.

> ⚠️ **Cần Product verify trước publish:** 4 cặp ngôn ngữ less-obvious (Chinese/Korean/French/Filipino–Japanese) chưa có trong feature spec (spec chỉ xác nhận JA↔EN + có VN); cặp nào app không thực sự dịch → xoá dòng đó. Camera OCR free cap 3 lần/ngày (không nêu daily cap trong long desc — copy trung tính, không ngụ ý unlimited).

---

## 5. Screenshot Proposal — 8 ảnh, dùng chung cho iOS + Android (cấu trúc MỚI theo chỉ đạo Leader MKT)

### Story Angle: Từ điển → 2 cách tra được yêu thích (Handwrite + Camera) → 2 cách còn lại → 2 AI → Notebook → Community

**Cấu trúc (theo đúng chỉ đạo Leader MKT):** SS1 Từ điển (hook) · SS2 Handwriting (cách tra yêu thích #1) · SS3 Camera (yêu thích #2) · SS4 Voice + Text (2 cách còn lại) · SS5 AI Translate · SS6 AI luyện nói · SS7 Notebook · SS8 Community + CTA. Framework: **Statistical Hook** (SS1) + **FAB/PAS** (SS2–6) + **BAB** (SS7) + **Social Proof/CTA** (SS8).

**Khác biệt iOS vs Android (theo touchpoint):**
- **iOS:** SS1–3 hiển thị trong search results → quyết định **CTR**. Caption 3 ảnh đầu phải đọc được ở cỡ thumbnail (≤6 từ), hook mạnh 1–3 giây.
- **Android:** Screenshot chỉ hiển thị trong product page → 8 ảnh chỉ ảnh hưởng **CR**. Khuyến nghị giữ chung 1 bộ để tiết kiệm sản xuất.

---

#### Screenshot 1/8 — HOOK (Từ điển)
**Touchpoint:** iOS Search Results (CTR) / Android Product Page (CR)
**Caption chính:** `170K+ Words, Your Japanese Dictionary` (5 từ) — **ALT:** `Look Up Any Japanese Word`
**Màn hình app:** Kết quả tra 1 từ phổ biến (vd 食べる — *taberu*): nghĩa, âm đọc, ví dụ câu. Badge số liệu **CHỈ số quy mô từ điển**: 170K+ JA→EN · 140K+ EN→JA · 12K+ kanji.
**Lý do:** Statistical hook — số lớn dừng scroll ở thumbnail, khẳng định "đây là từ điển" trước tiên. **ĐÃ gỡ "Most Accurate"** (superlative vô căn cứ — banned brand pattern + có complaint dịch lỗi thật). **KHÔNG đặt "1,000,000+" lên màn tra từ** — đó là số USER cộng đồng, để nhầm sẽ ngụ ý từ điển có >1 triệu mục (số 1M chuyển sang SS8).
**Feature-truth:** Tra văn bản (free ∞) + data thật 170K/140K/12K.

#### Screenshot 2/8 — Handwriting search (cách tra yêu thích #1)
**Touchpoint:** iOS Search Results (CTR) / Android Product Page (CR)
**Caption chính:** `Can't Read a Kanji? Draw It` (6 từ) — **ALT:** `Draw Any Kanji, Get the Reading`
**Màn hình app:** Ô viết tay (canvas) với 1 kanji đang vẽ dở bằng ngón tay → panel kết quả nghĩa + âm đọc bên cạnh.
**Lý do:** PAS/FAB — pain thật (không biết cách đọc thì không gõ được kanji), giải bằng vẽ tay. User research verbatim: *"a function to let you build kanji if you are unsure of a reading"*. Không fear-based — mời giải vướng mắc, không đe doạ.
**Feature-truth:** Tra cứu viết tay — **free ∞** (feature-gating: "đã mở free hoàn toàn"). 1 trong 2 cách tra được ưa nhất.

#### Screenshot 3/8 — Camera search (cách tra yêu thích #2)
**Touchpoint:** iOS Search Results (CTR) / Android Product Page (CR)
**Caption chính:** `Scan Any Sign or Menu Instantly` (6 từ) — **ALT:** `Point Your Camera, Read Japanese`
**Màn hình app:** Camera viewfinder chĩa vào biển hiệu/menu tiếng Nhật, chữ được nhận diện + bubble nghĩa hiện trên chữ.
**Lý do:** FAB — biến chữ Nhật ngoài đời thành nghĩa tức thì. User research: *"the camera tool, it's a really saving time tool"*.
**Feature-truth:** Dịch bằng hình ảnh (OCR) — free 3 lần/ngày, Premium ∞. **Caption + màn hình KHÔNG ngụ ý free vô hạn** ("Any" = any *loại* chữ, không phải any *số lượng*; màn hình không show badge "unlimited").

#### Screenshot 4/8 — 2 cách tra còn lại: Voice + Text
**Touchpoint:** Product Page (CR) — ngoài top-3 iOS, không cần cực mạnh ở thumbnail.
**Caption chính:** `Speak or Type — Find Any Word` (6 từ) — **ALT:** `Speak It, Type It, Find It`
**Màn hình app:** Split: nửa trái mic đang thu giọng (voice), nửa phải ô search đang gõ với gợi ý kana + romaji + kanji.
**Lý do:** FAB — gom nốt 2 input method để bộ "4 cách tra" trọn vẹn: biết từ kiểu nào (nói hay gõ) đều tra được.
**Feature-truth:** Tra/dịch voice (free) + tra cứu văn bản (free ∞).

#### Screenshot 5/8 — AI Translate (trụ cột AI #1)
**Touchpoint:** Product Page (CR)
**Caption chính:** `AI Translate Full Sentences in Context` (6 từ) — **ALT:** `AI Translate Conversations, Not Just Words`
**Màn hình app:** Màn AI Translate: input 1 câu/đoạn hội thoại → output bản dịch tự nhiên theo ngữ cảnh (không ghép nghĩa từng từ). Màn hình **không** show badge free/unlimited.
**Lý do:** FAB (differentiator) — trụ cột thứ 2 ngay sau khối tra cứu. Tuân §2.2: cụm cụ thể "AI Translate" + hành vi đo được ("full sentences in context"); KHÔNG "AI-powered"; KHÔNG claim "100% chính xác".
**Feature-truth:** Model dịch AI (1 free / 1 premium / 3 AI-tier; dịch hội thoại = Premium). Dùng ALT (nhấn Conversations = Premium) → màn hình không ngụ ý free.

#### Screenshot 6/8 — Luyện nói với AI (trụ cột AI #2)
**Touchpoint:** Product Page (CR)
**Caption chính:** `Practice Speaking, AI Scores Your Pronunciation` (6 từ) — **ALT:** `Speak Aloud — AI Corrects Grammar`
**Màn hình app:** Màn luyện nói: user nói 1 câu → AI trả điểm phát âm. Màn hình **không** ngụ ý free.
**Lý do:** FAB (differentiator) — đóng khối AI. Tuân §2.2: "AI" gắn hành vi đo được (scores pronunciation / corrects grammar), KHÔNG "như người bản xứ".
**Feature-truth:** Chấm điểm phát âm AI + sửa ngữ pháp AI — đều **gói AI** (tier cao nhất). Ưu tiên caption chính (một modality nhất quán: nói ↔ chấm phát âm).

#### Screenshot 7/8 — Notebook / Flashcard (bổ trợ)
**Touchpoint:** Product Page (CR)
**Caption chính:** `Turn Any Lookup into a Flashcard` (6 từ) — **ALT:** `Save Any Word, Review It Later`
**Màn hình app:** Notebook/Sổ tay: list từ đã tra lưu thành thẻ flashcard + màn ôn tập (flip / matching / luyện nghe-nói). Không show badge "unlimited".
**Lý do:** BAB — cầu nối từ "tra từ" (các ảnh trước) sang "nhớ lâu".
**Feature-truth:** Notebook/Sổ tay — lưu từ đã tra thành flashcard, luyện nghe/nói/viết/matching (free 500 từ, Premium ∞). **ĐÃ đổi "Every"→"Any"** để không ngụ ý lưu vô hạn ở free tier.

#### Screenshot 8/8 — Community + CTA (bổ trợ + đóng)
**Touchpoint:** Product Page (CR) — ảnh cuối = ACTION.
**Caption chính:** `Join 1M+ Learners — Free to Start` (6 từ) — **ALT:** `1M+ Learners. Start Free Today.`
**Màn hình app:** Community feed (>1M learner) + rating stars + nút "Download / Get Started".
**Lý do:** Social Proof + CTA — số liệu thật làm trust, "Join" là invite (đúng brand: mời, không ép mua). KHÔNG urgency giả.
**Feature-truth:** Community **>1 triệu user** / 100k+ active (free) — ✅ **Leader MKT xác nhận 10/07/2026 số cộng đồng thật >1 triệu** → "1M+" hợp lệ, khoá dùng.

### Tổng kết mapping

| # | Caption chính | Cách/Trụ cột | Framework | Feature-truth |
|---|---------------|--------------|-----------|---------------|
| 1 | 170K+ Words, Your Japanese Dictionary | Từ điển (hook) | Statistical Hook | Tra văn bản free ∞ + 170K+ data |
| 2 | Can't Read a Kanji? Draw It | Handwriting (yêu thích #1) | PAS / FAB | Viết tay — free ∞ |
| 3 | Scan Any Sign or Menu Instantly | Camera (yêu thích #2) | FAB | OCR — free 3/ngày, Premium ∞ |
| 4 | Speak or Type — Find Any Word | Voice + Text | FAB | Voice free + Text free ∞ |
| 5 | AI Translate Full Sentences in Context | AI #1 | FAB (diff) | AI Translate — dịch câu theo ngữ cảnh |
| 6 | Practice Speaking, AI Scores Your Pronunciation | AI #2 | FAB (diff) | Chấm phát âm + sửa ngữ pháp AI (gói AI) |
| 7 | Turn Any Lookup into a Flashcard | Notebook (bổ trợ) | BAB | Sổ tay flashcard (free 500 từ) |
| 8 | Join 1M+ Learners — Free to Start | Community + CTA | Social Proof + CTA | Community ~1M user, app free tải |

**Ghi chú sản xuất cho designer-aso:**
1. **SS1–3 (thumbnail iOS search):** caption đọc được ở ~40% full-size, font đậm contrast cao. SS1 rút còn 5 từ; SS2/SS3 ở trần 6 từ.
2. **Guard free-tier — màn hình KHÔNG hiển thị badge "unlimited free":** SS3 (OCR 3/ngày), SS5 (AI Translate 1 free), SS6 (phát âm/ngữ pháp = gói AI), SS7 (Notebook 500 từ). "Any" trong caption = phạm vi *loại*, không phải *số lượng*.
3. **SS1 badge = CHỈ số từ điển** (170K+/140K+/12K+). KHÔNG đặt "1,000,000+" (số cộng đồng) lên màn tra từ → để ở SS8.
4. **SS8:** số cộng đồng >1.000.000 ✅ đã xác nhận (Leader MKT 10/07) → "1M+" chốt.
5. **Số lượng ảnh:** Google Play hiện có **7/8** (cần thêm 1). App Store chưa fetch được số lượng qua API (giới hạn công cụ, không phải listing thiếu ảnh) — check trực tiếp trong ASC trước khi giao designer.

---

## 6. What's New — Template

```
🆕 What's new in v[X.X]:

- [Feature 1 — cụ thể, 1 dòng]
- [Feature 2 — cụ thể, 1 dòng]
- Performance improvements & bug fixes

Mazii — Japanese Dictionary & AI Translator.
```

**Ví dụ seasonal (JLPT tháng 12 — kỳ kế tiếp cho tệp US; kỳ tháng 7 đã qua 05/07):**
```
🆕 Mazii — get ready for the December JLPT

- New N2 grammar drills added to the JLPT mock test bank
- AI Translate now explains grammar nuance, not just meaning
- Faster kanji camera lookup

Good luck on the exam. Mazii — Japanese Dictionary & AI Translator.
```

---

## 7. A/B Test Recommendations

| # | Test | Variant A | Variant B | Metric | Priority |
|---|------|-----------|-----------|--------|----------|
| 1 | iOS Subtitle | Words, Grammar & AI Translator | 170K+ Words & AI Translator | CTR (iOS Search) | P0 |
| 2 | Android Short Desc | ...Translate sentences & study for JLPT. | ...Look up by text, camera, or handwriting. | CTR (Android Search) | P0 |
| 3 | **App Name (iOS + Play) — sequential, KHÔNG concurrent** | Mazii: Japanese Dictionary (giữ) | Japanese Dictionary - Mazii (keyword-first) | CTR / impression category-search | P1 |
| 4 | Screenshot 1 caption | 170K+ Words, Your Japanese Dictionary | Look Up Any Japanese Word (ALT) | CTR (iOS) / CR (Android) | P1 |
| 5 | Screenshot 5-6 (AI) | Thứ tự Translate → Speaking | Đảo Speaking → Translate | CR | P2 |

**Nguyên tắc:** 1 biến/lần. Test copy field (Subtitle/Short Desc/Screenshot) qua PPO/CPP (iOS) + Store Listing Experiments (Android), đo 2–4 tuần. **Riêng App Name (Test 3): KHÔNG A/B concurrent được trên App Store** (PPO chỉ test icon/screenshot/preview; CPP không đổi App Name) → đo **sequential (trước–sau)** ≥4 tuần mỗi phía, tránh chồng mùa JLPT-12, đọc theo significance (vài chục nghìn impression/nhánh), bỏ 2 tuần đầu re-index. Chi tiết §3.2.

---

## 8. Dependencies & Risks

| # | Loại | Nội dung |
|---|------|----------|
| 1 | [CẦN] | Thiết kế 8 screenshot theo brief §5 — giao `designer-aso` (hoặc `visualizer`/designer skill tương ứng) |
| 2 | [CẦN] | Google Play cần thêm 1 screenshot (hiện có 7/8) |
| 3 | [✅ ĐÃ RÕ] | Offline: **CÓ, là tính năng gói Premium** (`feature-gating.md`). Copy đã nêu rõ "(Premium)" ở Long Description Android + iOS GO PREMIUM — không ngụ ý free. KHÔNG dùng "offline" ở Keyword/Short Desc kiểu USP free. |
| 4 | [CẦN XÁC NHẬN PRODUCT] | Mazii có tính năng **pitch accent** không? — nếu có, nên nâng lên Keyword field (niche hiếm, JAccent/Midori mới có) |
| 5 | [✅ GATE MỞ] | Bug dịch AI "gibberish": **Product đã xác nhận HẾT bug (Leader MKT 10/07/2026)** → gate mở, được đẩy AI mạnh ở Subtitle (§3.3) + Screenshot (§5 SS5-6) + Description. Framing §2.2 (AI gắn hành vi cụ thể, KHÔNG claim "100% chính xác") vẫn giữ như good copy practice, không phải vì bug. |
| 6 | [✅ ĐÃ XỬ LÝ] | Caption "Most Accurate" đã **gỡ khỏi SS1** → thay bằng `170K+ Words, Your Japanese Dictionary` (data-anchored, không superlative). Không còn claim superlative vô căn cứ trong bộ screenshot. |
| 7 | [DATA GAP THẬT] | Không có keyword-rank tracking cho US/EN market (`Raw Data/Market Metrics/kw Ranking/` chỉ có JP/VN/TW/ID) — **không thể** báo baseline rank hiện tại cho "Japanese Dictionary" ở US trước khi launch. Khuyến nghị: thêm US/EN vào scope tracking (qua `extractor` + `bq_query_registry` hoặc công cụ ASO đang dùng cho 4 market khác) để có baseline + đo tác động sau khi publish |
| 8 | [FLAG — ngoài scope] | Locale drift: iOS English (U.K.) còn title cũ, iOS Việt Nam subtitle không đồng bộ US (§2.3) — không sửa trong proposal này, cần review riêng |
| 9 | [FLAG — ngoài scope] | 2 báo cáo cũ (Play v2 11/04, macOS metadata 02/07) không bị xoá/sửa — báo cáo này là bản độc lập, mới nhất cho default listing |

---

## 9. Đo lường thành công (theo yêu cầu Leader MKT)

| Metric | Cách đo | Baseline đã pull (live, 10/07/2026) | Ghi chú |
|--------|---------|---------------------|---------|
| Keyword ranking "Japanese Dictionary" — Top 1 | Cần công cụ keyword-rank cho US/EN (chưa có — xem Risk #7) | **[CHƯA CÓ DATA]** — không có tracking US/EN | Setup tracking TRƯỚC khi publish để đo delta thật |
| CTR (Click/Tap-through rate) | iOS: `asc_get_analytics` (report=discovery_engagement). Android: `play_get_store_performance` | iOS US: **80.466 page views** (Apr–Jun/2026, 3,1% tổng 2.588.446 toàn cầu) — đây là **Page Views theo pageType** (Product page/In-app event/Store sheet...), KHÔNG phải Impressions; endpoint hiện có **không tách được Impressions riêng** để tính CTR=PPV/Impressions chuẩn → đây là giới hạn công cụ, không phải baseline đầy đủ. Android: US **không xuất hiện thành dòng riêng** trong 30 ngày gần nhất (bị gộp vào "Other") — khớp với `positioning-us.md` (Android US ~2.700-6.200 user/tháng, quá nhỏ để nổi lên top country) | Cần `ua-aso-specialist` Mode A pull sâu hơn (tách Impressions qua report type khác, hoặc theo dõi US riêng ≥30 ngày liên tục) mới có CTR% chuẩn |
| CR Install | iOS: Product Page Views → Installs (ASC). Android: Store Listing Visitors → Installs (Play Console) | Chưa tách được do cùng giới hạn trên | Đo cùng cửa sổ với CTR sau khi có baseline đầy đủ |

**Khuyến nghị hành động:** Đã thử pull baseline thật ngay trong phiên này (không chỉ khuyến nghị suông) — kết quả: có volume US thật (không phải 0) nhưng không đủ để tính CTR% chuẩn với công cụ hiện có. Trước khi publish, chạy `ua-aso-specialist` Mode A để tách Impressions riêng (cần gọi thêm report type khác hoặc theo dõi window dài hơn) và chốt baseline đầy đủ cho đúng 2 field vừa sửa (Subtitle iOS, Title+Short Desc Android). Sau 2-4 tuần publish, so sánh lại bằng chính 2 MCP đã dùng ở trên.

---

## 10. Implementation Checklist

- [x] **Chốt tên app: giữ A `Mazii: Japanese Dictionary`** (Leader MKT 10/07/2026)
- [x] **Gate AI: Product xác nhận hết bug dịch** (10/07) → đẩy AI mạnh OK
- [x] **Community "1M+": xác nhận số thật >1 triệu** (10/07)
- [ ] Duyệt copy với Leader MKT (Subtitle iOS, Title + Short Desc Android, Description cả 2, Keyword field, Promotional Text)
- [ ] Chốt Variant A hoặc B cho Subtitle iOS (§3.3), Short Desc Android (§4.3), Promo timing (§3.5)
- [ ] Brief `designer-aso` sản xuất 8 screenshot theo §5 (bao gồm 1 ảnh mới cho Android)
- [x] Offline = Premium (đã rõ). [ ] Pitch accent? + 4 cặp ngôn ngữ CN/KR/FR/FIL–JA + URL terms-of-user (Risk #4, §4.4)
- [ ] Setup baseline CTR/CR trước khi publish (§9)
- [ ] Thêm US/EN vào scope keyword-rank tracking (Risk #7)
- [ ] Publish metadata (ASC + Play Console) — Promotional Text đổi không cần review, Description/Title/Subtitle/Short Desc cần app review (iOS) hoặc review chính sách (Android)
- [ ] Setup PPO (iOS) / Store Listing Experiments (Android) cho các test ở §7
- [ ] Lưu snapshot hiện tại (đã lưu trong §1-2 báo cáo này) để so sánh sau
- [ ] Review sau 2 tuần (CTR/CR) và sau 4-8 tuần (keyword rank, nếu đã setup tracking)
- [ ] Sau khi ổn định US/EN default — review riêng English (U.K.) + Việt Nam locale để đồng bộ (§2.3, ngoài scope hiện tại)

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: **Sharp** — đây là proposal thực thi (sản xuất copy), chưa lên leadership để chốt chiến lược, nhưng có publish thật nên vẫn cần soi feasibility/pre-mortem kỹ | Năng lực dùng: **Cả 2** (Broad Critic + Anti-Rationalization Lens, vì có claim causal về framing AI + trade-off Subtitle/Title) | Góc phản biện: **Logic & Data Integrity, Feasibility, Pre-mortem** | Bỏ qua: Blind Spots (gộp vào Logic & Data — 1 finding halo-effect đã đủ chỗ ở đó), Second-order Effects (task sản xuất asset, chưa đủ leverage cho hệ quả bậc 2 rõ rệt) | Ngày: 10/07/2026
> **Lưu ý độc lập:** Chạy dưới dạng Skill fallback (Workflow tool gặp lỗi kỹ thuật khi resolve script — đã thử 2 lần, báo lỗi "control characters", không phải do content báo cáo) — cùng context với tác giả, độc lập là chỉ dẫn hành vi (đọc lại từ đầu, không mang theo bias lúc viết) chứ không phải kiến trúc tách agent. Vì vậy độ tin cậy phản biện thấp hơn 1 bậc so với the-evil chạy qua Workflow thật.

### Tổng quan

- **Số lỗ hổng phát hiện (trước khi sửa):** 1 Critical, 3 Major, 3 Minor
- **Đã sửa ngay trong phiên này:** 1 Critical (đã hạ mức), 2 Major (đã hạ mức/thêm gate), 3 Minor (đã sửa)
- **Còn mở, cần Leader MKT xử lý:** 1 Major (baseline CTR/CR chưa đầy đủ — giới hạn công cụ, không phải thiếu nỗ lực)
- **Đánh giá tổng thể (sau khi sửa):** **Reasonable — cận Solid (7/10)**
- **Tóm tắt 1 dòng:** Research + reasoning nền tốt (đặc biệt phát hiện AI đã tồn tại rời rạc trên iOS — non-obvious, tự tìm ra chứ không phải user brief cho biết), nhưng bản đầu có xu hướng lạc quan hoá rủi ro chất lượng AI dịch và chưa tự pull baseline đo lường dù có tool sẵn — cả hai đã được xử lý ngay, phần baseline vẫn còn hở do giới hạn công cụ thật (không phải lười).

### Anti-Rationalization Scorecard

| # | Nguyên tắc | Pass/Fail (bản gốc) | Note |
|---|-----------|:---:|------|
| 1 | Sequence Rule | ✓ | Research (3 nhánh) chạy trước khi viết copy; framing AI theo research, không phải "quyết trước tìm data sau" |
| 2 | Evidence Chain | ✓ (sau sửa) | Bản gốc thiếu expected-outcome dạng range cho 1 số recommendation (không quantify được vì chưa có baseline — hợp lý, đã ghi rõ lý do ở §9) |
| 3 | Falsifiability | ✗ → ✓ (đã sửa) | Bản gốc KHÔNG có câu "nếu thấy X thì recommendation sai" cho Subtitle/Title. Đã thêm Falsification cho §3.2, §3.3 |
| 4 | Mechanism | ✓ | Không chỉ "đối thủ làm vậy" — có mechanism riêng (buzzword-fatigue evidence theo category, IAP đã tồn tại) |
| 5 | No Labels | ✓ | Không gán nhãn thị trường rồi tra bảng action |
| 6 | Alternative Paths | ✗ → ✓ (đã sửa) | App Name chỉ có lý do GIỮ, không có alternative path formal với evidence for/against. Đã thêm bảng ở §3.2 |
| 7 | Non-Obvious | ✓ | Phát hiện iOS đã có "& AI" trong subtitle + 2 IAP đặt tên AI — user (Leader MKT) không biết trước khi hỏi; đây là finding tự nghiên cứu ra, add value thật |

### Chi tiết phản biện

#### [CRITICAL → đã hạ mức] Claim AI translate có rủi ro overclaim trên đúng chỗ Mazii có vết complaint thật
- **Nguồn flag:** Domain Fallacy 4.4 (Overpromise in copy) + Pre-mortem Scenario 2 (2 góc độc lập cùng trúng 1 vấn đề → escalate Major→Critical theo quy tắc Phase 3)
- **Vấn đề:** Bản gốc viết "get a translation that reads the way a person would actually say it" — đây là claim SO SÁNH chất lượng (ngang native speaker), trong khi có review thật (độ tin cậy trung bình) phàn nàn dịch ra "gibberish/ký tự lạ", và báo cáo CHƯA xác nhận với Product bug này đã fix hay chưa.
- **Tại sao nghiêm trọng:** Nếu bug còn tồn tại, tăng nhắc AI translate trong Subtitle/Description = dẫn nhiều user hơn vào đúng flow đang lỗi → review 1-2 sao tăng → net negative cho đúng field vừa sửa để cải thiện CTR/CR.
- **Đã xử lý:** Đổi copy sang claim MECHANISM (dịch nguyên câu theo ngữ cảnh, không dịch từng từ) thay vì claim CHẤT LƯỢNG (như người thật). Thêm Risk #5 thành GATE trước publish — yêu cầu xác nhận Product trước khi tăng mạnh AI trong Subtitle/Screenshot, không chỉ "theo dõi sau publish" như bản gốc.

#### [MAJOR → đã hạ mức] Falsifiability thiếu cho các recommendation chính
- **Nguồn flag:** Anti-Rationalization Nguyên tắc 3
- **Vấn đề:** Subtitle mới, quyết định giữ Title — cả 2 không có câu "nếu thấy kết quả X thì quyết định này sai".
- **Đã xử lý:** Thêm Falsification cụ thể, đo được (§3.2, §3.3).

#### [MAJOR → mở, giới hạn công cụ] Baseline CTR/CR/keyword-rank chưa đầy đủ dù đã cố pull thật
- **Nguồn flag:** Feasibility
- **Vấn đề:** User (Leader MKT) explicit đặt 3 metric thành công (keyword rank Top 1, CTR, CR Install). Bản gốc chỉ ghi "[CHƯA CÓ DATA]" mà chưa thử pull gì — trong khi tool (`asc_get_analytics`, `play_get_store_performance`) có sẵn ngay trong phiên.
- **Đã xử lý một phần:** Đã gọi cả 2 tool ngay trong phiên, lấy được volume US thật (iOS 80.466 page views Apr-Jun; Android US quá nhỏ để lên top country list). Nhưng **không đủ để tính CTR% chuẩn** — endpoint iOS hiện có trả "Page Views theo pageType", không tách được Impressions riêng biệt để chia PPV/Impressions; đây là giới hạn thật của tool hiện tại, đã ghi rõ trong §9, không phải bỏ qua.
- **Còn cần:** `ua-aso-specialist` Mode A đầu tư thời gian riêng để tìm cách tách Impressions (report type khác, hoặc theo dõi window dài hơn) trước khi publish — đã đưa vào Implementation Checklist.

#### [MAJOR → judgment call, không phải oversight] Brand voice guideline chưa đọc TRƯỚC khi viết copy
- **Nguồn flag:** Domain Checklist 1.3 (Data Hygiene)
- **Vấn đề:** Quy trình chuẩn yêu cầu đọc brand voice guideline trước khi viết copy. Bản gốc không đọc `knowledge-base/brand/brand-voice-mazii.md` trước khi draft.
- **Đã kiểm tra (post-hoc, ngay trong phản biện này):** Đọc file — đây là brand voice **derive từ social caption** (1.816 bài, 5 platform), không phải ASO metadata. 100% competitor evidence trong báo cáo cho thấy KHÔNG app nào trong category viết Subtitle/Title dạng câu hỏi/invite-style như social caption ("Bạn đọc được kanji này không?") — đúng convention search-intent của ASO. Copy trong báo cáo VẪN tuân Banned Patterns (không "#1 thế giới" vô căn cứ, không fear-based, CTA "Download... start today" là invite-tone không hard-sell) — nên không cần sửa thêm, nhưng đây là **gap quy trình thật** (đọc sau khi bị flag, không phải trước khi viết) cần note lại cho lần sau.

#### [MINOR → đã sửa] Evidence caveat bị rớt khi viết claim Shirabe Jisho "Best"
- **Nguồn flag:** Logic & Data Integrity
- **Vấn đề:** Research gốc ghi "Best Japanese dictionary app (1 số bản US)" — có hedge. Bản đầu report bỏ mất hedge, viết như fact chắc chắn.
- **Đã xử lý:** Thêm lại "một số bản US — research chưa xác nhận đây có phải bản hiện hành duy nhất" (§5, Screenshot 1).

#### [MINOR → đã sửa] Alternative path cho App Name chưa formal
- **Nguồn flag:** Anti-Rationalization Nguyên tắc 6
- **Vấn đề:** Chỉ có lý do GIỮ Title, không có bảng evidence for/against option đổi.
- **Đã xử lý:** Thêm bảng alternative path + falsification ở §3.2.

### Pre-mortem: 3 kịch bản thất bại

1. **AI translate messaging tăng nhưng bug dịch chưa fix → review tiêu cực tăng đúng vào field vừa sửa** (Xác suất: Trung bình — chưa xác nhận được tình trạng bug hiện tại)
   - Nguyên nhân: Product chưa fix bug "gibberish/ký tự lạ" khi dịch, trong khi Subtitle+Description mới đẩy nhiều traffic hơn vào tính năng AI translate
   - Dấu hiệu cảnh báo sớm: Review 1-2 sao mới có từ khoá "translate"/"AI"/"wrong" tăng trong 2 tuần đầu sau publish

2. **Sửa Subtitle/Title không đổi CTR vì vấn đề gốc là awareness, không phải copy** (Xác suất: Cao — `positioning-us.md` đã xác nhận "0 mention r/LearnJapanese", brand awareness ~0)
   - Nguyên nhân: US đang ở giai đoạn GTM, impression tuyệt đối còn nhỏ (80K page views/quý, 3,1% toàn cầu) — vấn đề lớn hơn ASO copy là user chưa tìm thấy app để impression xảy ra
   - Dấu hiệu cảnh báo sớm: Impressions/page views KHÔNG tăng sau 4-8 tuần dù đã publish — nếu vậy, root cause là discovery/distribution (ASO organic + paid + Reddit seeding theo `positioning-us.md`), không phải copy, và Leader MKT không nên tiếp tục iterate riêng Subtitle/Title mà cần route sang UA Leader

3. **Google Play/Apple review reject vì claim "AI" không match hành vi app khi reviewer test** (Xác suất: Thấp-Trung bình — cả 2 platform đang siết review với app tự claim AI theo research §2.2)
   - Nguyên nhân: Reviewer test app không thấy rõ tính năng AI translate như Description mô tả (vd tính năng nằm sâu trong flow, không dễ tìm)
   - Dấu hiệu cảnh báo sớm: App Store/Play Console trả rejection note nhắc "misleading"/"metadata accuracy" khi submit

### Kill Question

> **Nếu 4-8 tuần sau publish, impressions/page views US không tăng dù Subtitle+Title+Description đã đổi — Leader MKT sẽ coi đây là "copy chưa đủ tốt, cần iterate tiếp" hay "copy không phải nút thắt, cần chuyển sang vấn đề discovery/awareness" — và ai là người quyết định chuyển hướng đó?**
