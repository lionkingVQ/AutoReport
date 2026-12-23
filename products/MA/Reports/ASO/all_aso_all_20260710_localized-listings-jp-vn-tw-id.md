# ASO Localized Listings: Mazii — Dictionary-first (JP · VN · TW · ID) — App Store + Google Play

> **Report Date:** 10/07/2026
> **Period:** N/A (asset production — không gắn kỳ)
> **Scope:** Localize (adapt, không dịch máy) bản listing English default sang 4 thị trường JP/VN/TW/ID, cả App Store + Google Play. Nguồn gốc: [`en_aso_all_20260710_dictionary-first-default-listing.md`](en_aso_all_20260710_dictionary-first-default-listing.md).
> **Nguồn:** Bản English FINAL (§3–§5) + `knowledge-base/product/feature-gating.md` + `knowledge-base/brand/brand-voice-mazii.md` + `knowledge-base/strategy/positioning-{jp,vn,tw,id}.md` + `knowledge-base/actions/jp/aso.md` + `knowledge-base/data-notes/tw-aso-metadata-state.md`.
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** UA & ASO Producer (AI-assisted) — 4 nhánh localize song song (mỗi market 1 agent) → verify native-quality + feature-truth + char-limit per market.
> **Yêu cầu bởi:** Leader MKT - Lương Thân (LuongTD)

---

## ⭐ ĐỌC TRƯỚC — Nguyên tắc localize + cờ chung 4 market

**Đây là LOCALIZE, không phải dịch máy:** mỗi market có keyword bản địa riêng + tone riêng, cùng message + cùng feature-truth. Cả 4 bản đã qua verify độc lập native-quality — **PASS, 0 critical/major**.

**5 quy tắc feature-truth áp cho cả 4 market (giống English):**
1. **Không bịa số mục từ điển theo cặp ngôn ngữ.** Chỉ cặp JA↔EN có số verify (170K/140K). Từ điển mỗi market là cặp khác (JP-VI cho VN, JP-ZH cho TW, JP-ID cho ID) → **dùng mô tả định tính** ("kho từ lớn") + số dùng-chung đã verify (12K kanji, 500 grammar, >1 triệu user). Cờ `[VERIFY số cặp]` nếu Product cấp số thật.
2. **Offline = gói Premium** (ghi rõ "(Premium)"/tương đương, không ngụ ý free).
3. **AI chấm phát âm/sửa ngữ pháp = gói AI** (gắn "(AI plan)"/"AIプラン"/"AI 方案"/"paket AI").
4. **JLPT không khẳng định số đề.** Seasonal neo **kỳ tháng 12** (kỳ tháng 7 đã qua 05/07; cả 4 market đều có kỳ 12).
5. **Framing AI:** danh từ cụ thể + hành vi đo được; CẤM "AI-powered" tính từ + CẤM claim "100% chính xác/như bản xứ".

**Footer chuẩn** ở cuối mọi long description: nhãn dịch sang ngôn ngữ market, **giữ nguyên 3 URL/email** (`privacy-policy.html`, `terms-of-user.html`, `support@mazii.net`).

**✅ Product đã verify (10/07/2026):** app đáp ứng các cặp ngôn ngữ (Trung/Hàn/Pháp/Filipino–Nhật) → giữ trong Long Desc JP/ID; có mục kana/五十音; tra được 四字熟語; có pitch accent. → đã áp SEO tweak tương ứng. Còn lại (không chặn): số mục từ điển theo cặp (định tính, chờ số thật) + validate rank/CR in-store sau publish.

**Điểm khác biệt cần Leader MKT lưu ý:**
- **JP** cập nhật & **sửa 2 lỗi** của bản ASO JP T4/2026 (`actions/jp/aso.md`): Title cũ 36 ký tự (vượt limit 30) → rút còn 23; bỏ "100万語収録" (100万 là số user, không phải số từ). Bổ sung trụ cột AI翻訳 (bản T4 chưa có).
- **ID** có 1 lựa chọn cần chốt: App Name/Title `Mazii: Kamus Jepang` (default, mirror English) **hay** `Mazii: Kamus Jepang & JLPT` (26/30 — theo `positioning-id` vì 90% user ID là học sinh cần JLPT year-round). Khuyến nghị A/B test.

**🔎 Cập nhật SEO (10/07/2026) — dựa [keyword-market-demand](global/2026/07/global_aso_all_20260710_keyword-market-demand.md); Product đã verify app đáp ứng (kana/五十音 + tra 四字熟語 + các cặp ngôn ngữ + pitch accent):** GIỮ NGUYÊN hero (Từ điển + AI dịch), chỉ tối ưu **field phụ** để hứng cầu cao lân cận:
- **VN keyword field:** +`katakana` (14,8k) thay `flashcard`.
- **ID keyword field:** +`belajar` (27,1k) thay `furigana` ("bahasa" đã phủ head 27,1k qua ghép cross-field; JLPT đã ở Subtitle).
- **JP keyword field:** +`四字熟語` (201k — tra cứu từ điển thuần, on-hero).
- **TW Subtitle:** thêm **variant B** đôn `日檢` (27,1k) lên field weight cao (cầu TW = luyện thi/kana, từ điển/dịch ≈0), giữ hero → A/B test.
- **KHÔNG đuổi** dịch/GT generic (ít addressable, Mazii thua GT/ChatGPT trục dịch) — hero "AI dịch nguyên câu theo ngữ cảnh" là lát cắt khác biệt. **KHÔNG** đổi US (bài toán discovery, không phải copy). Mọi thay đổi field phụ = reversible → validate rank/CR in-store sau publish.

---

## 📋 Bảng tổng hợp nhanh — 3 field then chốt/market

| Market | App Name (Play Title = giống) | iOS Subtitle | Play Short Desc (khuyến nghị) |
|--------|-------------------------------|--------------|-------------------------------|
| 🇯🇵 **JP** | `Mazii（マジー）日本語辞書・漢字検索・翻訳` (23/30) | `単語・文法・AI翻訳｜手書き＆カメラ検索` (20/30) | `日本語辞書＆AI翻訳。単語も文法も、文章まるごと文脈翻訳。手書き・カメラ・音声で瞬時に検索、JLPT対策まで。` (55/80) |
| 🇻🇳 **VN** | `Mazii: Từ điển tiếng Nhật` (25/30) | `Nhật Việt, ngữ pháp & AI dịch` (29/30) | `Từ điển Nhật–Việt & AI dịch câu. Tra từ, ngữ pháp và luyện thi JLPT.` (68/80) |
| 🇹🇼 **TW** | `Mazii 日語辭典` (10/30) | `查日文單字、學文法、AI整句翻譯` (16/30) | `日語辭典 × AI 翻譯。手寫、拍照、打字都能查，還能翻譯整句、準備日檢。` (37/80) |
| 🇮🇩 **ID** | `Mazii: Kamus Jepang` (19/30) | `Kosakata, JLPT & Penerjemah AI` (30/30) | `Kamus Jepang & Penerjemah AI. Terjemahkan kalimat & siapkan diri untuk JLPT.` (76/80) |

→ Chi tiết đầy đủ (Keyword field, Promotional Text evergreen + seasonal, Description, Long Description, 8 screenshot caption, ghi chú keyword/tone) ở từng market bên dưới.

---
---

## 🇯🇵 JP — NHẬT BẢN (日本語)

> Đối chiếu bản EN FINAL + `actions/jp/aso.md` (ASO JP T4/2026) + feature-gating + tone JP 2.5–3. Re-count char (CJK = 1) → mọi field PASS. Feature-truth/AI framing/footer/tone PASS.
> Định vị: dictionary-first, 2 trụ cột = 日本語辞書 + AI翻訳; 単語帳/JLPT/コミュニティ/ニュース = bổ trợ.

### (1) App Name — iOS (＝ Play Title, cả hai limit 30) — **23/30**
```
Mazii（マジー）日本語辞書・漢字検索・翻訳
```
Keyword: 日本語辞書 (core) → 漢字検索 → 翻訳 (evergreen high-volume). AI KHÔNG đưa vào tên (mirror EN §3.2: rủi ro AI-scrutiny + trùng token với AI翻訳 ở Subtitle) → AI gánh ở Subtitle.

### (2) iOS Subtitle — **20/30**
```
単語・文法・AI翻訳｜手書き＆カメラ検索
```
3 khối ≈ EN "Words, Grammar & AI Translator" (単語・文法・AI翻訳) + 2 cách tra yêu thích nhất (手書き＆カメラ). Token mới: 単語, 文法, AI, 手書き, カメラ.

### (3) iOS Keyword field — **81/100**
```
JLPT,N5,N4,N3,N2,N1,オフライン,音声,発音,ふりがな,単語帳,例文,部首,読み方,四字熟語,熟語,語彙,会話,敬語,カタカナ,ひらがな,漢検,留学,辞典
```
**(Cập nhật SEO 10/07):** +`四字熟語` (201k/tháng — tra cứu từ điển thuần, on-hero; Product xác nhận app tra được). Toàn token MỚI (không lặp Name/Subtitle). Phủ JLPT N5–N1, オフライン, 音声/発音, ふりがな, 単語帳, 部首, 四字熟語/熟語, 漢検/留学 (intent người học/expat), 辞典 (synonym 辞書).

### (4) iOS Promotional Text (170, không index)
**Evergreen — DÙNG NGAY (74/170):**
```
文字・音声・カメラ・手書きで、どんな日本語もすぐ調べられます。AI翻訳は単語ではなく、文章や会話を文脈を読んで翻訳。辞書とAI翻訳が、これひとつに。
```
**Seasonal — neo kỳ JLPT tháng 12 (SWAP ~T10–11/2026) (85/170):**
```
次のJLPTは12月。準備の時間はまだたっぷりあります。N5〜N1の模擬試験で実力チェック、AI翻訳で文章まるごと理解、文法もその場で確認。どんな言葉も、どんな方法でも。
```

### (5) iOS Description (full) — **≈1.431/4.000**
```
目の前の漢字が読めない。会議で飛び交う言葉の意味がわからない。JLPTの直前なのに、1ページ進めるだけでアプリを5つも行ったり来たり。

もっとシンプルな方法があります。Maziiは、まず「日本語辞書」。必要なときに、必要な答えをすぐ手渡すために作られました。

■ 深く引ける日本語辞書
言葉を調べるなら、全体像がほしいはず。Maziiは12,000以上の漢字を、読み方・意味・書き順つきで収録。一つひとつの言葉に、意味・使い方・例文がそろっています。日英17万語以上、英日14万語以上をはじめ、多言語に対応。意味だけでなく「実際にどう使うか」まで学べます。

■ 単語だけじゃない、文法も
多くの辞書は単語で終わります。Maziiは違います。文法も、単語と同じように調べられます。N5の基礎からN1まで、わかりやすい例文つきで一つずつ解説。

■ 4つの調べ方
日本語は入力が大変。だからMaziiは、入力しなくても引けます。よく使われるのはこの2つ:
・手書き:読めない漢字も、書けば数秒で見つかる。
・カメラ:看板・メニュー・ラベル・教科書にかざすだけで、その場で読める。
打ちたい・話したいときは:
・音声:声に出せば、そのまま検索。
・文字:漢字・ひらがな・カタカナ・ローマ字で入力。

■ 文章を文脈ごと読むAI翻訳
辞書は一語ずつ。MaziiのAI翻訳は、文章や会話をまるごと受け取り、文脈を読んで訳します。だから一語ずつのつぎはぎではなく、意味の通る訳に。なぜその言葉が使われるのか、AIにやさしく説明してもらうこともできます。

■ 話す練習に、AIがフィードバック
MaziiのAIと日本語で会話。発音を聞き取り、直したいところを教えてくれます。書けば文法をチェックし、会話も続けてくれる——本来は先生から受けるようなコーチングを。※AIプランの機能です。

■ 調べた言葉を、覚える言葉に
調べた言葉は、自分の単語帳にカードとして保存。聞く・話す・書く・マッチングの練習で復習できます。今日調べた言葉が、ずっと使える言葉に。

■ JLPT対策
本番形式に合わせたN5〜N1の模擬試験で準備。語彙・文法・読解・聴解をカバー。進み具合を記録して、試験前にどこを固めるべきかがわかります。

■ もっと使いこなす
日本語のニュースを読みながら、わからない言葉はタップしてその場で理解。100万人を超える学習者のコミュニティで、毎日おたがいに助け合えます。

■ Premiumでさらに
広告を非表示にし、オフラインでも辞書と翻訳が使え、カメラ検索と単語帳も無制限に。AIプランなら、発音コーチング・文法フィードバック・複数のAI翻訳モデルまで。

■ 日本語を学ぶ、すべての人へ
・日本で暮らす・働く方——日々の生活をその場で理解
・JLPT対策——どのレベルもこれひとつ
・独学の方——アプリを行き来しない、本物の道具
・旅行中——看板・メニュー・書類をその場で解読
・教科書派(げんき・みんなの日本語)——辞書と文法をいつでも開いたまま

まずは無料で。最初の一語を調べて、その違いを感じてください。

プライバシーポリシー: https://mazii.net/privacy-policy.html
利用規約: https://mazii.net/terms-of-user.html

サポート: support@mazii.net
```

### (6) Play Title — **23/30**
```
Mazii（マジー）日本語辞書・漢字検索・翻訳
```

### (7) Play Short Description (80)
**Khuyến nghị (B — intent JLPT + hành vi AI) (55/80):**
```
日本語辞書＆AI翻訳。単語も文法も、文章まるごと文脈翻訳。手書き・カメラ・音声で瞬時に検索、JLPT対策まで。
```
**Variant A (nhấn cách tra yêu thích) (47/80):**
```
日本語辞書＆AI翻訳。手書き・カメラ・音声で、どんな日本語もすぐ検索。文章はまるごと文脈翻訳。
```

### (8) Play Long Description (full) — **≈1.381/4.000**
```
Maziiは「日本語辞書」と「AI翻訳」がひとつになったアプリ。カメラ・手書き・音声でどんな言葉もすぐ調べられ、文章はまるごと文脈で翻訳します。

はじめての方も、JLPT対策の方も。正確な意味・ネイティブ音声・漢字の読み方・わかりやすい文法解説で、日本語を正しく学び、使えるようになります。

■ どんな方法でも、日本語を調べる
日本語は入力が大変。だからMaziiには4つの調べ方があります。
・手書き:読めない漢字を書けば、その場で認識
・カメラ:看板・メニュー・マンガ・書類にかざして、すぐに検索と翻訳
・音声:声に出すだけで意味がわかる
・文字:漢字・ひらがな・カタカナ・ローマ字・英語で入力
どの言葉にも、ネイティブ音声・くわしい意味・例文・漢字の書き順つき。日本語⇄日本語の辞書引きにも対応しています。

■ 文脈を読むAI翻訳
辞書は一語の意味を教えてくれます。MaziiのAI翻訳はその先へ。
・文章や会話をまるごと、文脈を読んで一度に翻訳
・文法や言葉のニュアンスを、AIにやさしく説明してもらう
・日本語の文を要素に分けて、文法の組み立てを確認
・別のアプリを使いながら、画面上の文をそのまま翻訳(Premium)

■ AIと話す練習(AIプラン)
MaziiのAIと日本語で会話。発音を聞き取って直すところを教え、書けば文法をチェックし、会話を続けてくれます。単語カードだけではない、本物の練習を。

■ 文法検索——単語だけじゃない
文法も、単語と同じように調べられます。N5の基礎からN1まで、わかりやすい解説と自然な例文つき。

■ 単語帳＆フラッシュカード
調べた言葉はワンタップで単語帳へ。単語・漢字・文法を保存し、聞く・話す・書く・マッチングの練習で復習。端末間で同期できます。

■ JLPT模擬試験(N5〜N1)
本番形式のN5〜N1模擬試験で試験対策。語彙・漢字・文法・読解・聴解をカバーします。

■ 日本語ニュースを読む
毎日のニュースを読みながら翻訳もすぐに。実際に書かれた日本語で学べます。

■ コミュニティ
10万人を超えるアクティブな学習者と、質問・回答・勉強のコツを共有。

■ 収録内容
・日英17万語以上の辞書データ
・英日14万語以上
・12,000以上の漢字(意味・音読み・訓読み・例つき)
・500以上の文法解説(例文つき)
・100万人を超えるユーザーが参加するコミュニティ
・オフライン辞書・翻訳(Premium)

Maziiは次の辞書＆翻訳としても使えます:
・英語⇄日本語 辞書＆翻訳
・ベトナム語⇄日本語 辞書＆翻訳
・中国語⇄日本語 辞書＆翻訳
・韓国語⇄日本語 辞書＆翻訳
・インドネシア語⇄日本語 辞書＆翻訳
・フランス語⇄日本語 辞書＆翻訳
・フィリピン語⇄日本語 辞書＆翻訳

Maziiを無料でダウンロードして、今日から日本語を始めましょう。

オンライン版のMazii辞書・AI翻訳はこちら: https://mazii.net

プライバシーポリシー: https://mazii.net/privacy-policy.html
利用規約: https://mazii.net/terms-of-user.html

サポート: support@mazii.net
```
⚠️ **[VERIFY với Product]** 4 cặp 中国語/韓国語/フランス語/フィリピン語⇄日本語 — cặp nào app không dịch thật → xoá dòng đó trước publish.

### (9) 8 Screenshot Captions (chung iOS + Android)
| # | Caption JP | Ký tự | Trụ cột / ghi chú |
|---|-----------|:---:|---|
| SS1 | `どんな日本語も、すぐ引ける` | 13 | Từ điển (hook). KHÔNG đặt "100万" (số user) lên màn tra từ. |
| SS2 | `読めない漢字は、手書きで` | 12 | Handwriting (yêu thích #1, free ∞). |
| SS3 | `看板もメニューも、かざすだけ` | 14 | Camera (yêu thích #2). OCR free 3/ngày → không show badge unlimited. |
| SS4 | `話しても打っても、すぐ見つかる` | 15 | Voice + Text. |
| SS5 | `AI翻訳が、文章を文脈ごと理解` | 15 | AI Translate (danh từ + hành vi). |
| SS6 | `話す練習、AIが発音を採点` | 13 | AI luyện nói (gói AI). |
| SS7 | `調べた言葉が、そのまま単語帳に` | 15 | Notebook (free 500 từ). |
| SS8 | `100万人＋の仲間と、無料ではじめよう` | 19 | Community (>1M user, verified) + CTA. |

### Ghi chú localization (JP) — quan trọng
- **Update so với bản ASO JP T4/2026 (`actions/jp/aso.md`):** 🔴 sửa Title T4 (`…翻訳｜オフライン対応辞書アプリ` = **36 ký tự → VƯỢT limit 30**, bản T4 tưởng limit 50) → rút còn **23/30**, dời オフライン xuống Keyword field. 🔴 Sửa "100万語収録" (SAI — 100万 là số USER, không phải số từ) → bỏ; chuyển 100万 về đúng danh từ 人 ở Long Desc + SS8; bỏ số chưa verify 550万人/47カ国. 🟢 Bổ sung trụ cột **AI翻訳** (T4 chưa có framing AI).
- Số: chỉ dùng số ĐÃ VERIFY (漢字12,000+, 日英17万/英日14万 = cặp JA↔EN, 100万人 = USER). KHÔNG "100万語".
- Tone JP 2.5–3 (です/ます, header punchy có kiểm soát). Đối tượng listing JP: người nước ngoài + Việt Kiều tại Nhật + người học.

---
---

## 🇻🇳 VN — VIỆT NAM (tiếng Việt)

> Nguồn EN FINAL + feature-gating + positioning-vn. Char count theo NFC (mỗi ký tự có dấu = 1). Verify PASS — publish-ready.
> Định vị: dictionary-first, 2 trụ cột = Từ điển (Nhật–Việt) + AI dịch. VN là home market → brand awareness cao → App Name brand-first tự tin.

### (1) App Name — iOS + Play — **25/30**
```
Mazii: Từ điển tiếng Nhật
```
Brand-first + core keyword volume cao nhất "từ điển tiếng Nhật". Giữ "Nhật Việt" cho Subtitle/Short Desc để không lặp token.

### (2) iOS Subtitle — **29/30**
```
Nhật Việt, ngữ pháp & AI dịch
```
3 keyword phụ không trùng App Name: "Nhật Việt" (thế mạnh lõi Mazii), "ngữ pháp" (differentiator), "AI dịch" (trụ cột 2). Hành vi AI ("dịch trọn câu theo ngữ cảnh") spell rõ ở Promo + Description.

### (3) iOS Keyword field — **100/100**
```
kanji,viết,tay,camera,ảnh,jlpt,n5,n4,n3,n2,n1,hiragana,katakana,hán,tự,phát,âm,luyện,thi,sổ,học,tra
```
**(Cập nhật SEO 10/07):** +`katakana` (14,8k/tháng, top-6 VN) thay `flashcard` (loan-word, cầu thấp; flashcard vẫn ở Description). Tách từ đơn để Apple tự ghép cụm (viết+tay, dịch[Subtitle]+ảnh, phát+âm, sổ+tay, luyện+thi). Không lặp token Name/Subtitle. *Post-launch: A/B thêm biến KHÔNG dấu ("tu dien","viet tay","phat am") — user VN hay gõ không dấu; và cân nhắc "bảng chữ cái" (22,2k nhưng HIGH competition + intent học kana, không phải từ điển).*

### (4) iOS Promotional Text (170)
**Evergreen — DÙNG NGAY (152/170):**
```
Tra mọi từ tiếng Nhật bằng gõ, camera hay viết tay. AI dịch trọn câu theo ngữ cảnh — không ghép nghĩa từng từ. Từ điển và trình dịch, gộp trong một app.
```
**Seasonal-Tháng 12 — SWAP ~T10–11/2026 (158/170):**
```
Kỳ JLPT tháng 12 đang tới — vẫn còn nhiều thời gian ôn. Luyện đề thử N5–N1, dịch trọn câu bằng AI và tra ngữ pháp ngay khi cần. Từ nào, kiểu gì cũng tra được.
```

### (5) iOS Description (full) — **3.149/4.000**
```
Bạn đứng trước một chữ kanji mà không biết đọc thế nào. Một từ vừa lướt qua trong cuộc họp ở Tokyo. Còn một tuần nữa là tới kỳ JLPT mà bạn vẫn đang xoay xở với năm sáu app chỉ để đọc xong một trang.

Có một cách nhẹ nhàng hơn. Mazii trước hết là một cuốn từ điển tiếng Nhật — làm ra để đưa cho bạn đúng câu trả lời ngay lúc bạn cần.

TỪ ĐIỂN NHẬT–VIỆT ĐÀO SÂU
Khi tra một từ, bạn cần thấy trọn bức tranh. Mazii có kho từ vựng Nhật–Việt lớn, mỗi từ đi kèm cách đọc, nghĩa rõ ràng, ghi chú cách dùng và câu ví dụ thật — để bạn không chỉ biết từ đó nghĩa gì, mà còn biết người Nhật dùng nó ra sao. Hơn 12.000 kanji, mỗi chữ đủ âm đọc, ý nghĩa và thứ tự nét viết.

NGỮ PHÁP, KHÔNG CHỈ TỪ VỰNG
Phần lớn từ điển dừng ở từ vựng. Mazii thì không. Tra một mẫu ngữ pháp dễ như tra một từ — từ N5 cơ bản đến N1, mỗi mẫu đều có ví dụ rõ ràng và cách dùng thực tế.

4 CÁCH TRA BẤT KỲ TỪ NÀO
Gõ tiếng Nhật mới là phần khó — nên Mazii cho bạn bỏ qua bước đó. Hai cách người dùng chuộng nhất:
- Viết tay: vẽ chữ kanji bạn không đọc được, từng nét một, tìm ra trong vài giây.
- Camera: chĩa máy vào biển hiệu, thực đơn, nhãn hàng hay một trang giáo trình — và đọc được ngay tại chỗ.
Còn khi bạn muốn gõ hay nói:
- Giọng nói: đọc to từ đó lên và nhận kết quả.
- Văn bản: gõ kanji, hiragana, katakana hay romaji.

AI DỊCH ĐỌC HIỂU CẢ CÂU
Từ điển cho bạn từng từ một. AI dịch của Mazii nhận nguyên câu hoặc cả đoạn hội thoại và đọc theo ngữ cảnh — để bản dịch có nghĩa, thay vì ghép máy móc từng từ. Không hiểu vì sao từ này lại dùng như vậy? Nhờ AI giải thích bằng tiếng Việt dễ hiểu.

LUYỆN NÓI, ĐƯỢC AI CHẤM
Nói chuyện với AI của Mazii bằng tiếng Nhật. AI nghe cách bạn phát âm và chỉ ra chỗ cần sửa, kiểm tra ngữ pháp khi bạn viết, và giữ mạch hội thoại — kiểu kèm cặp bạn thường chỉ có được từ một gia sư. Đây là phần thuộc gói AI của Mazii.

NHỚ NHỮNG TỪ BẠN ĐÃ TRA
Mỗi từ bạn tra đều có thể thành một thẻ ghi nhớ trong sổ tay của riêng bạn. Ôn lại bằng bài tập nghe, nói, viết và nối từ — để những gì tra hôm nay thành vốn từ bạn giữ lâu dài.

SẴN SÀNG CHO JLPT
Ôn với đề thi thử N5–N1 bám sát đề thật — từ vựng, ngữ pháp, đọc hiểu và nghe. Theo dõi tiến độ và biết cần tập trung vào đâu trước ngày thi.

KHI BẠN MUỐN ĐI XA HƠN
Đọc tin tức tiếng Nhật thật và chạm vào từ nào để hiểu nghĩa ngay, rồi tham gia cộng đồng hơn một triệu người học đang giúp nhau mỗi ngày.

NÂNG CẤP PREMIUM
Tắt quảng cáo, thêm tra cứu và dịch offline cho lúc không có mạng, dùng camera cùng sổ tay không giới hạn. Lên gói AI để có chấm phát âm, sửa ngữ pháp và trọn bộ model dịch AI của Mazii.

DÀNH CHO MỌI NGƯỜI HỌC TIẾNG NHẬT
- Đang sống hay làm việc ở Nhật — hiểu cuộc sống hằng ngày ngay khi nó diễn ra
- Đang ôn JLPT — một app cho mọi cấp độ
- Tự học — công cụ thật, không phải nhảy qua nhảy lại nhiều app
- Đi du lịch — biển hiệu, thực đơn, giấy tờ, giải mã ngay trên đường
- Học theo giáo trình (Genki, Minna no Nihongo) — từ điển và ngữ pháp luôn mở sẵn bên bạn

Tải Mazii miễn phí hôm nay. Tra từ đầu tiên và cảm nhận sự khác biệt.

Chính sách bảo mật: https://mazii.net/privacy-policy.html
Điều khoản sử dụng: https://mazii.net/terms-of-user.html

Hỗ trợ: support@mazii.net
```

### (6) Play Title — **25/30**
```
Mazii: Từ điển tiếng Nhật
```

### (7) Play Short Description (80)
**Khuyến nghị (68/80):**
```
Từ điển Nhật–Việt & AI dịch câu. Tra từ, ngữ pháp và luyện thi JLPT.
```
**Variant (nhấn công cụ tra, 71/80):**
```
Từ điển Nhật–Việt & AI dịch câu. Tra bằng camera, viết tay & giọng nói.
```

### (8) Play Long Description (full) — **2.760/4.000**
```
Mazii là từ điển tiếng Nhật và trình dịch AI trong cùng một app — tra bất kỳ từ nào bằng camera, viết tay hay giọng nói, và dịch trọn câu theo ngữ cảnh.

Dù bạn mới bắt đầu hay đang ôn JLPT, Mazii đưa cho bạn nghĩa chính xác, cách đọc bản ngữ, âm đọc kanji và giải thích ngữ pháp rõ ràng, để bạn học và dùng tiếng Nhật đúng cách.

TRA TIẾNG NHẬT THEO MỌI CÁCH BẠN MUỐN
Gõ tiếng Nhật vốn khó, nên Mazii cho bạn bốn cách tra:
- Viết tay: vẽ chữ kanji bạn không đọc được và Mazii nhận ra ngay
- Camera: chĩa máy vào biển hiệu, thực đơn, manga hay tài liệu để tra và dịch tức thì
- Giọng nói: đọc to một từ và nhận nghĩa
- Văn bản: gõ kanji, hiragana, katakana, romaji hay tiếng Việt
Mỗi mục từ đều có âm đọc bản ngữ, nghĩa chi tiết, câu ví dụ và thứ tự nét viết kanji. Hỗ trợ cả tra Nhật–Nhật.

AI DỊCH HIỂU ĐƯỢC NGỮ CẢNH
Từ điển cho bạn biết một từ nghĩa gì. Trình dịch AI của Mazii đi xa hơn:
- Dịch trọn câu và cả đoạn hội thoại cùng lúc, đọc theo ngữ cảnh thay vì ghép từng từ
- Nhờ AI giải thích một điểm ngữ pháp hay sắc thái của từ bằng tiếng Việt dễ hiểu
- Tách một câu tiếng Nhật thành từng phần để thấy ngữ pháp ghép lại thế nào
- Dịch mọi thứ trên màn hình trong khi bạn dùng app khác (Premium)

LUYỆN NÓI VỚI AI (gói AI)
Nói chuyện với AI của Mazii bằng tiếng Nhật. AI nghe cách bạn phát âm và báo chỗ cần sửa, kiểm tra ngữ pháp khi bạn viết, và giữ mạch hội thoại — luyện thật, không chỉ là thẻ ghi nhớ.

TRA NGỮ PHÁP — KHÔNG CHỈ TỪ VỰNG
Tra một mẫu ngữ pháp dễ như tra một từ, từ N5 cơ bản đến N1, mỗi mẫu có giải thích rõ ràng và câu ví dụ tự nhiên.

SỔ TAY & THẺ GHI NHỚ
Biến từ nào bạn tra thành một thẻ ghi nhớ. Lưu từ vựng, kanji và ngữ pháp vào sổ tay của riêng bạn, rồi ôn lại bằng bài tập nghe, nói, viết và nối từ. Đồng bộ trên các thiết bị.

ĐỀ THI THỬ JLPT (N5–N1)
Sẵn sàng cho kỳ thi với đề thử JLPT từ N5 đến N1, gồm từ vựng, kanji, ngữ pháp, đọc hiểu và nghe theo đúng định dạng đề thật.

ĐỌC BÁO TIẾNG NHẬT
Học tiếng Nhật bằng cách đọc tin tức mỗi ngày, có dịch nhanh đi kèm để bạn hiểu bài viết thật theo đúng cách người Nhật viết.

CỘNG ĐỒNG
Tham gia hơn 100.000 người học đang hoạt động, cùng giúp nhau bằng câu hỏi, câu trả lời và mẹo học.

CÓ GÌ BÊN TRONG
- Kho từ vựng Nhật–Việt lớn, đầy đủ cách đọc và câu ví dụ
- 12.000+ kanji kèm nghĩa, âm on – âm kun và ví dụ
- 500+ cấu trúc ngữ pháp giải thích bằng ví dụ
- Cộng đồng hơn 1.000.000 người dùng cùng đóng góp dữ liệu
- Tra cứu và dịch offline (Premium)

Mazii cũng là từ điển & trình dịch Nhật–Anh và Anh–Nhật.

Tải Mazii miễn phí và bắt đầu học tiếng Nhật hôm nay.

Dùng từ điển và trình dịch AI Mazii online tại: https://mazii.net

Chính sách bảo mật: https://mazii.net/privacy-policy.html
Điều khoản sử dụng: https://mazii.net/terms-of-user.html

Hỗ trợ: support@mazii.net
```
*VN đã tự lọc: danh sách cặp ngôn ngữ chỉ giữ Nhật–Anh/Anh–Nhật (verified), bỏ 4 cặp chưa verify.*

### (9) 8 Screenshot Captions
| # | Caption VN | Ký tự | Feature-truth / touchpoint |
|---|-----------|:-----:|---|
| SS1 | `Từ Điển Nhật–Việt Trong Tầm Tay` | 31 | Hook từ điển (badge chỉ số verify; không đặt số mục/1M lên màn tra) |
| SS2 | `Không Đọc Được Kanji? Cứ Viết Tay` | 33 | Viết tay (free ∞) |
| SS3 | `Quét Biển Hiệu, Thực Đơn Tức Thì` | 32 | Camera/OCR (free 3/ngày, Premium ∞) |
| SS4 | `Nói Hoặc Gõ — Tra Được Mọi Từ` | 29 | Voice (free) + Text (free ∞) |
| SS5 | `AI Dịch Trọn Câu Theo Ngữ Cảnh` | 30 | AI dịch (cụm cụ thể + hành vi) |
| SS6 | `Luyện Nói, AI Chấm Phát Âm` | 26 | Chấm phát âm = gói AI |
| SS7 | `Tra Xong, Lưu Thành Thẻ Ghi Nhớ` | 31 | Sổ tay/flashcard (free 500 từ) |
| SS8 | `Hơn 1 Triệu Người Học — Miễn Phí` | 32 | Community >1M user + CTA |

*(Casing: để Title Case đồng bộ bộ English; render sang sentence case tự nhiên hơn tiếng Việt là quyết định typography của designer-aso.)*

### Ghi chú localization (VN)
- App Name brand-first (VN awareness cao). Cặp Nhật–Việt là CORE của Mazii → nhấn "từ điển Nhật–Việt" nhưng **không bịa số mục** (định tính "kho từ vựng lớn").
- `[VERIFY nếu muốn nêu số cặp Nhật–Việt]`: Mazii gốc là JA-VI, kho có thể lớn hơn JA↔EN — nếu Product cấp số, chèn "[X]+ mục Nhật–Việt" vào §5/§8.

---
---

## 🇹🇼 TW — ĐÀI LOAN (繁體中文 · 日中辭典)

> Nguồn EN FINAL + positioning-tw + tw-aso-metadata-state + feature-gating. Toàn bộ 繁體中文 (không giản thể). Verify PASS.

### (1) App Name — **10/30**
```
Mazii 日語辭典
```
Brand-first + trụ cột từ điển, mirror EN (không đưa AI vào tên). Subtitle/Keyword phủ biến thể 日文/字典/辞書 để không trùng token.

### (2) iOS Subtitle — **16/30**
```
查日文單字、學文法、AI整句翻譯
```
Dictionary-first (查日文單字) → 文法 → AI整句翻譯 (danh từ + hành vi 整句 = dịch nguyên câu). Không lặp token App Name (日文≠日語).

**Variant B (SEO — đôn 日檢 lên field weight cao, giữ hero) (15/30):**
```
查日文單字、AI整句翻譯、日檢
```
**(Cập nhật SEO 10/07):** cầu TW lớn nhất là **luyện thi + kana** (五十音 33,1k, 日檢 27,1k), từ điển/dịch ≈0 (§3 keyword-market-demand). Variant B giữ hero (từ điển 查日文單字 + AI整句翻譯) nhưng thêm `日檢` thay 文法 để hứng đúng cầu TW; 文法 vẫn ở Long Desc + keyword field. 五十音/日檢/考古題 đã có sẵn ở keyword field. → **A/B test A (文法) vs B (日檢)** cho TW.

### (3) iOS Keyword field — **95/100**
```
字典,辞書,漢字,手寫,拍照,掃描,相機,日檢,jlpt,n5,n4,n3,n2,n1,例句,發音,五十音,部首,離線,背單字,學日文,日本語,檢定,字卡,筆記,羅馬拼音,會話,考古題,假名
```
Phủ CẢ 辞書 (dạng kanji Nhật — user TW vẫn search, rank #147) + 字典 (#184) + 辭典 (ở Name). 考古題 = "đề luyện thi" (thuật ngữ TW); 日檢 = JLPT; 手寫 = handwriting. **⚠️ QA lưu ý:** 辞書 (chữ 辞, không phải phồn thể 辭) là CHỦ ĐÍCH — đừng "sửa".

### (4) iOS Promotional Text (170)
**Evergreen — DÙNG NGAY (54/170):**
```
打字、拍照、手寫，都能查日文單字。AI翻譯讀懂整句與對話的語境，而不是逐字硬翻。字典與翻譯，一個App就夠。
```
**Seasonal — neo kỳ 日檢 tháng 12 (SWAP ~T10–11/2026) (74/170):**
```
12月日檢還有時間準備。用 N5–N1 模擬試題練習，邊查文法邊用 AI 翻譯整句，打字、拍照、手寫都能查。日文字典與 AI 翻譯，一個App就夠。
```
*"一個App就夠" bắt nhịp core message TW. Không "最佳/最好" (anti-message sân nhà MOJi), không "日檢必過".*

### (5) iOS Description (full) — **1.244/4.000**
```
看著一個漢字，卻不知道怎麼唸。在日劇裡聽到一個單字，卻一閃就過。日檢只剩一週，手機裡開了五個App才勉強讀完一頁。

其實有更簡單的方法。Mazii 首先是一本日語辭典——在你需要的那一刻，立刻給你正確答案。

【查得夠深的日語辭典】
查一個詞，你要的是完整的樣貌。Mazii 收錄龐大的日語詞庫，每個詞都附上道地發音、清楚的解釋、用法說明與真實例句——讓你不只知道意思，更知道日本人實際怎麼用。超過 12,000 個漢字，都有讀音、字義與筆順。

【不只單字，還有文法】
多數辭典查到單字就停了，Mazii 不會。文法也能像查單字一樣查——從 N5 基礎到 N1，每一條都用清楚的例句與實際用法解說。

【四種查詢方式，總有一種順手】
打日文最麻煩，所以 Mazii 讓你可以跳過它。學習者最常用的兩種：
- 手寫：不會唸、也打不出來的漢字，一筆一畫寫下來，幾秒就查到。
- 拍照：把鏡頭對準招牌、菜單、標籤或課本，當場就能讀懂。
想用打的或用說的也可以：
- 語音：把詞唸出來，直接查到結果。
- 文字輸入：輸入漢字、平假名、片假名或羅馬拼音都行。

【讀懂整句的 AI 翻譯】
辭典一次給你一個詞，Mazii 的 AI 翻譯則能讀完整句話或整段對話，依語境翻譯——讓譯文說得通，而不是逐字硬湊。不懂某個詞為什麼這樣用？讓 AI 用中文說明給你聽。

【開口練習，即時回饋（AI 方案）】
用日語和 Mazii 的 AI 對話。它會聽你的發音、指出可以加強的地方，寫作時幫你檢查文法，也能陪你一直聊下去——像家教一樣的陪練。此功能屬於 Mazii 的 AI 方案。

【查過的詞，記得牢】
每個查過的詞，都能變成你筆記本裡的單字卡。用聽、說、寫與配對練習複習——讓今天查的詞，成為真正記住的詞。

【為日檢做好準備】
用 N5–N1 模擬試題準備，題型貼近正式考試——單字、文法、閱讀與聽力都涵蓋。追蹤進度，考前就知道該加強哪裡。

【想走得更遠】
閱讀真實的日語新聞，點一下任何單字就能當場理解；再加入超過一百萬名學習者的社群，每天互相幫忙。

【升級 Premium】
去除廣告，加入離線查詢與離線翻譯（沒有網路時也能用），拍照查詢與筆記本也不再受限。再升級到 AI 方案，享有發音陪練、文法回饋，以及 Mazii 完整的 AI 翻譯模型。

【為每一位學日語的人打造】
- 在日本生活或工作——即時看懂日常大小事
- 準備日檢——一個App應付每個級別
- 自學日語——工具齊全，不必再切換App
- 到日本旅行——招牌、菜單與文件當場看懂
- 跟著課本學（大家的日本語、GENKI）——辭典與文法隨時都在

今天就免費開始，查詢你的第一個單字，感受不一樣。

隱私政策：https://mazii.net/privacy-policy.html
使用條款：https://mazii.net/terms-of-user.html

客服支援：support@mazii.net
```

### (6) Play Title — **10/30**
```
Mazii 日語辭典
```

### (7) Play Short Description — **37/80**
```
日語辭典 × AI 翻譯。手寫、拍照、打字都能查，還能翻譯整句、準備日檢。
```

### (8) Play Long Description (full) — **1.169/4.000**
```
Mazii 是一款結合日語辭典與 AI 翻譯的App——用拍照、手寫或語音查任何單字，還能依語境翻譯整句日文。

不論你才剛開始，還是正在準備日檢，Mazii 都能提供準確的解釋、道地發音、漢字讀音與清楚的文法說明，讓你用對的方式學會、也用得出來。

【日文，怎麼查都行】
打日文很麻煩，所以 Mazii 給你四種查詢方式：
- 手寫：不會唸的漢字，直接寫下來，Mazii 當場辨識
- 拍照：對準招牌、菜單、漫畫或文件，即時查詢與翻譯
- 語音：把單字唸出來，馬上聽到意思
- 文字輸入：輸入漢字、平假名、片假名、羅馬拼音或中文
每個詞都附上道地發音、詳細釋義、例句與漢字筆順，也支援日日辭典查詢。

【讀懂語境的 AI 翻譯】
辭典告訴你單一個詞的意思，Mazii 的 AI 翻譯更進一步：
- 一次翻譯整句或整段對話，依語境理解，而不是逐字硬翻
- 讓 AI 用中文解釋某個文法或詞語的細微差別
- 把一句日文拆解開來，看清楚文法怎麼組合
- 使用其他App時，也能即時翻譯畫面上的內容（Premium）

【和 AI 開口練習（AI 方案）】
用日語和 Mazii 的 AI 對話。它會聽你的發音、告訴你哪裡要修正，寫作時幫你檢查文法，還能一直陪你聊下去——是真正的練習，不只是背單字卡。

【文法查詢——不只是單字】
文法也能像查單字一樣查，從 N5 基礎到 N1，每一條都附清楚的解說與自然的例句。

【筆記本與單字卡】
把查過的任何單字變成單字卡。將單字、漢字與文法存進你的筆記本，再用聽、說、寫與配對練習複習，還能跨裝置同步。

【日檢模擬試題（N5–N1）】
用 N5 到 N1 的日檢模擬試題準備考試，題型貼近正式考試，涵蓋單字、漢字、文法、閱讀與聽力。

【閱讀日語新聞】
每天閱讀日語新聞學日文，內建快速翻譯，讓你讀懂道地的日文文章。

【學習者社群】
加入超過 100,000 名活躍學習者，一起問答、分享讀書心得，互相幫忙。

【內容一覽】
- 龐大的日中辭典詞庫：單字、片語與例句
- 超過 12,000 個漢字，含音讀、訓讀與例句
- 超過 500 種文法結構，皆附例句解說
- 超過 1,000,000 名使用者共同貢獻資料的社群
- 離線辭典與離線翻譯（Premium）

Mazii 同時也是：
- 日中辭典與翻譯
- 日英辭典與翻譯
- 日越辭典與翻譯

免費下載 Mazii，今天就開始學日文。

線上版 Mazii 日語辭典與 AI 翻譯：https://mazii.net

隱私政策：https://mazii.net/privacy-policy.html
使用條款：https://mazii.net/terms-of-user.html

客服支援：support@mazii.net
```
*TW đã tự lọc còn 日中/日英/日越 (verified), bỏ KR/ID/FR/FIL.*

### (9) 8 Screenshot captions
| # | Caption (繁中) | Ký tự | Trụ cột / ghi chú |
|---|---|:--:|---|
| SS1 | `龐大詞庫，你的日語辭典` | 11 | Từ điển (hook). BỎ "170K+" (số cặp 日中 chưa verify) → 龐大詞庫 |
| SS2 | `不會唸的漢字，手寫就能查` | 12 | Handwriting (free ∞) |
| SS3 | `招牌菜單，拍照立即讀懂` | 11 | Camera (yêu thích #2) |
| SS4 | `用說的、用打的，都能查到` | 12 | Voice + Text |
| SS5 | `AI 翻譯，讀懂整句語境` | 12 | AI Translate (danh từ + hành vi) |
| SS6 | `開口練習，AI 為你的發音評分` | 15 | AI luyện nói (gói AI) |
| SS7 | `查過的字，一鍵存成單字卡` | 12 | Notebook/單字卡 |
| SS8 | `加入百萬學習者，免費開始` | 12 | Community (>1M user) + CTA |

### Ghi chú localization (TW)
- **Số mục:** BỎ 170K/140K (cặp JA↔EN) khỏi SS1 + Description + 內容一覽; cặp JA↔中 CHƯA verify → định tính "龐大詞庫". Giữ số dùng-chung (12,000 漢字, 500+ 文法, >100萬 user).
- Anti-message positioning-tw: không "最佳/最好辭典", không "日檢必過"; 學日文 chỉ ở keyword field.

---
---

## 🇮🇩 ID — INDONESIA (Bahasa Indonesia)

> Nguồn EN FINAL + positioning-id + feature-gating. Tone 3.5–4 (teman belajar). Verify PASS (3 minor native-quality đã sửa trong bản này).
> Cặp từ điển: Jepang–Indonesia. **KHÔNG số verify cho cặp JA↔ID** → định tính + số dùng-chung.

### (1) App Name — iOS + Play — **19/30**
```
Mazii: Kamus Jepang
```
Giữ cụm lõi "Kamus Jepang" (mirror EN). Không nhét AI vào tên. **Xem Ghi chú #1 — option +JLPT cho ID.**

### (2) iOS Subtitle — **30/30**
```
Kosakata, JLPT & Penerjemah AI
```
Không lặp token Kamus/Jepang → thêm kosakata + JLPT (điểm nóng ID, 90% user là học sinh SMA/SMK) + Penerjemah AI. **ID nâng JLPT lên Subtitle** (khác EN đẩy JLPT xuống keyword field) vì market ID cần JLPT year-round.
*Alt (dictionary-pure): `Kanji & Terjemahan Kalimat AI` (29/30).*

### (3) iOS Keyword field — **97/100**
```
terjemahan,kanji,tata,bahasa,belajar,kamera,scan,tulisan,tangan,hiragana,katakana,n5,n4,n3,n2,n1
```
**(Cập nhật SEO 10/07):** +`belajar` (27,1k/tháng "belajar bahasa jepang", top-5 ID) thay `furigana`. Không trùng token Title/Subtitle. Tách "tata"+"bahasa"+"belajar" (Apple ghép "tata bahasa" + "bahasa Jepang" + "belajar bahasa jepang" nhờ "jepang" ở Title). "bahasa" đã phủ head "kamus bahasa jepang" 27,1k qua ghép cross-field.

### (4) iOS Promotional Text (170)
**Evergreen — DÙNG NGAY (161/170):**
```
Cari kata Jepang lewat teks, kamera, atau tulisan tangan. Penerjemah AI membaca kalimat utuh sesuai konteks, bukan kata per kata. Kamus dan penerjemah jadi satu.
```
**Seasonal — neo kỳ JLPT tháng 12 (SWAP ~T10–11/2026) (161/170):**
```
JLPT Desember masih cukup waktu buat siap-siap. Latihan tryout N5–N1, terjemahkan kalimat utuh dengan AI, dan cek tata bahasa sambil belajar. Cari kata sesukamu.
```
*"tryout" = từ học sinh ID hay dùng cho đề thi thử.*

### (5) iOS Description (full) — **3.621/4.000**
```
Kamu berdiri di depan satu kanji yang tidak bisa kamu baca. Sebuah kata lewat begitu saja di kelas atau di jalanan Jepang. Seminggu lagi JLPT, tapi kamu masih buka lima aplikasi cuma buat paham satu halaman.

Ada cara yang lebih simpel. Mazii pada dasarnya adalah kamus Jepang — dibuat untuk memberi kamu jawaban yang tepat begitu kamu butuh.

KAMUS JEPANG–INDONESIA YANG MENDALAM
Waktu mencari sebuah kata, kamu butuh gambaran lengkapnya. Mazii memberi arti yang jelas, cara baca asli, catatan penggunaan, dan contoh kalimat nyata — jadi kamu paham bukan cuma arti kata, tapi cara orang Jepang benar-benar memakainya. Semua 12.000+ kanji dilengkapi cara baca, arti, dan urutan guratan.

TATA BAHASA, BUKAN CUMA KATA
Kebanyakan kamus berhenti di kosakata. Mazii tidak. Cari poin tata bahasa apa pun sama seperti mencari kata — dari dasar N5 sampai N1, masing-masing dijelaskan dengan contoh yang jelas dan penggunaan nyata.

EMPAT CARA MENCARI APA SAJA
Mengetik huruf Jepang itu bagian yang susah — jadi Mazii membuatnya bisa kamu lewati. Dua cara yang paling sering dipakai pelajar kami:
- Tulisan tangan: gambar kanji yang tidak bisa kamu baca atau ketik, guratan demi guratan, dan temukan dalam hitungan detik.
- Kamera: arahkan ponsel ke papan nama, menu, label, atau halaman buku — dan baca artinya saat itu juga.
Dan kalau kamu lebih suka mengetik atau bicara:
- Suara: ucapkan katanya dan langsung dapat hasilnya.
- Teks: ketik dalam kanji, hiragana, katakana, atau romaji.

PENERJEMAH AI YANG MEMBACA SATU KALIMAT PENUH
Kamus memberi satu kata dalam satu waktu. Penerjemah AI Mazii mengambil satu kalimat atau percakapan penuh dan membacanya sesuai konteks — jadi terjemahannya masuk akal, bukan tebakan kata per kata. Bingung kenapa sebuah kata dipakai begitu? Minta AI menjelaskannya dengan bahasa yang sederhana.

LATIHAN BICARA, DAPAT MASUKAN
Ngobrol dengan AI Mazii dalam bahasa Jepang. AI mendengarkan pelafalanmu dan menunjukkan yang perlu diperbaiki, mengecek tata bahasamu saat kamu menulis, dan melanjutkan obrolan — seperti bimbingan yang biasanya cuma kamu dapat dari tutor. Ini bagian dari paket AI Mazii.

INGAT SEMUA YANG KAMU CARI
Setiap kata yang kamu cari bisa jadi flashcard di buku catatanmu sendiri. Ulangi dengan latihan mendengar, berbicara, menulis, dan mencocokkan — jadi hasil pencarian hari ini jadi kosakata yang kamu ingat terus.

SIAP UNTUK JLPT
Persiapkan diri dengan tryout N5–N1 yang dibuat menyerupai ujian asli — kosakata, tata bahasa, membaca, dan mendengar. Pantau kemajuanmu dan tahu harus fokus di mana sebelum hari ujian.

KALAU MAU MELANGKAH LEBIH JAUH
Baca berita Jepang asli dan ketuk kata mana pun untuk langsung memahaminya, lalu gabung dengan komunitas lebih dari satu juta pelajar yang saling bantu setiap hari.

PAKET PREMIUM
Hapus iklan, tambahkan pencarian dan terjemahan offline untuk saat kamu tanpa koneksi, dan pakai kamera serta buku catatan tanpa batas. Naik ke paket AI untuk bimbingan pelafalan, masukan tata bahasa, dan semua model terjemahan AI Mazii.

DIBUAT UNTUK SEMUA YANG BELAJAR BAHASA JEPANG
- Tinggal atau kerja di Jepang — pahami kehidupan sehari-hari saat itu terjadi
- Persiapan JLPT — satu aplikasi untuk semua level
- Belajar mandiri — alat yang nyata, tanpa gonta-ganti aplikasi
- Traveling — papan nama, menu, dan dokumen, langsung terbaca
- Ikut buku pelajaran (Minna no Nihongo, Genki) — kamus dan tata bahasamu selalu terbuka

Mulai gratis hari ini. Cari kata pertamamu dan rasakan bedanya.

Kebijakan Privasi: https://mazii.net/privacy-policy.html
Ketentuan Penggunaan: https://mazii.net/terms-of-user.html

Bantuan: support@mazii.net
```

### (6) Play Title — **19/30**
```
Mazii: Kamus Jepang
```

### (7) Play Short Description (80)
**Khuyến nghị (B — JLPT intent) (76/80):**
```
Kamus Jepang & Penerjemah AI. Terjemahkan kalimat & siapkan diri untuk JLPT.
```
**Variant A (camera + tulisan tangan) (75/80):**
```
Kamus Jepang & Penerjemah AI. Cari lewat teks, kamera, atau tulisan tangan.
```

### (8) Play Long Description (full) — **3.375/4.000**
```
Mazii adalah kamus Jepang dan penerjemah AI dalam satu aplikasi — cari kata apa pun lewat kamera, tulisan tangan, atau suara, dan terjemahkan kalimat utuh sesuai konteks.

Baik kamu baru mulai atau lagi persiapan JLPT, Mazii memberi arti yang akurat, cara baca asli, bacaan kanji, dan penjelasan tata bahasa yang jelas, supaya kamu belajar dan memakai bahasa Jepang dengan benar.

CARI KATA JEPANG DENGAN CARA APA PUN
Mengetik huruf Jepang itu susah, jadi Mazii memberi empat cara mencari:
- Tulisan tangan: gambar kanji yang tidak bisa kamu baca dan Mazii langsung mengenalinya
- Kamera: arahkan kamera ke papan nama, menu, manga, atau dokumen untuk pencarian dan terjemahan instan
- Suara: ucapkan sebuah kata dan dapatkan artinya
- Teks: ketik dalam kanji, hiragana, katakana, romaji, atau bahasa Indonesia
Setiap entri dilengkapi pelafalan audio asli, arti detail, contoh kalimat, dan urutan guratan kanji. Pencarian Jepang–Jepang juga didukung.

PENERJEMAH AI YANG PAHAM KONTEKS
Kamus memberitahu arti satu kata. Penerjemah AI Mazii melangkah lebih jauh:
- Terjemahkan kalimat dan percakapan penuh sekaligus, membaca konteks bukan kata per kata
- Minta AI menjelaskan poin tata bahasa atau nuansa kata dengan bahasa sederhana
- Pecah kalimat Jepang jadi bagian-bagian untuk melihat susunan tata bahasanya
- Terjemahkan apa pun di layarmu sambil memakai aplikasi lain (Premium)

LATIHAN BICARA DENGAN AI (paket AI)
Ngobrol dengan AI Mazii dalam bahasa Jepang. AI mendengarkan pelafalanmu dan memberitahu yang perlu diperbaiki, mengecek tata bahasamu saat kamu menulis, dan melanjutkan obrolan — latihan nyata, bukan cuma flashcard.

CARI TATA BAHASA — BUKAN CUMA KATA
Cari pola tata bahasa apa pun sama seperti mencari kata, dari dasar N5 sampai N1, masing-masing dengan penjelasan jelas dan contoh kalimat alami.

BUKU CATATAN & FLASHCARD
Ubah kata apa pun yang kamu cari jadi flashcard. Simpan kosakata, kanji, dan tata bahasa ke buku catatanmu sendiri, lalu ulangi dengan latihan mendengar, berbicara, menulis, dan mencocokkan kata. Sinkron di semua perangkatmu.

TRYOUT JLPT (N5–N1)
Siapkan diri untuk ujian dengan tryout JLPT dari N5 sampai N1, mencakup kosakata, kanji, tata bahasa, membaca, dan mendengar dalam format ujian asli.

BACA BERITA JEPANG
Belajar bahasa Jepang dengan membaca berita harian, dengan terjemahan cepat di dalamnya supaya kamu paham artikel nyata sebagaimana ditulis aslinya.

KOMUNITAS
Gabung dengan lebih dari 100.000 pelajar aktif yang saling bantu lewat pertanyaan, jawaban, dan tips belajar.

ISI APLIKASI
- Kamus Jepang–Indonesia yang lengkap dengan arti, contoh, dan cara baca
- 12.000+ kanji dengan arti, cara baca onyomi dan kunyomi, serta contoh
- 500+ struktur tata bahasa dengan penjelasan dan contoh
- Komunitas lebih dari 1.000.000 pengguna yang ikut menyumbang data
- Kamus dan terjemahan offline (Premium)

Mazii juga berfungsi sebagai:
- Kamus & Penerjemah Jepang–Inggris
- Kamus & Penerjemah Jepang–Vietnam
- Kamus & Penerjemah Jepang–Mandarin
- Kamus & Penerjemah Jepang–Korea
- Kamus & Penerjemah Jepang–Prancis
- Kamus & Penerjemah Jepang–Filipino

Unduh Mazii gratis dan mulai belajar bahasa Jepang hari ini.

Pakai kamus dan penerjemah AI Mazii online di: https://mazii.net

Kebijakan Privasi: https://mazii.net/privacy-policy.html
Ketentuan Penggunaan: https://mazii.net/terms-of-user.html

Bantuan: support@mazii.net
```
⚠️ **[VERIFY với Product]** 4 cặp Mandarin/Korea/Prancis/Filipino–Jepang — cặp nào app không dịch thật → xoá dòng đó.

### (9) 8 Screenshot Captions
| # | Caption ID (khuyến nghị) | Ký tự | ALT | Ghi chú |
|---|--------------------------|:----:|-----|---------|
| SS1 | `Kamus Jepang Andalanmu` | 22 | `Cari Kata Jepang Apa Pun` | Hook. Badge không đặt số mục JA-ID (chưa verify) |
| SS2 | `Nggak Bisa Baca Kanji? Tulis Aja` | 32 | `Gambar Kanji yang Tak Terbaca` | Handwriting (free ∞) |
| SS3 | `Scan Menu atau Papan, Langsung Terbaca` | 38 | `Arahkan Kamera, Baca Huruf Jepang` | Camera (OCR 3/ngày free) |
| SS4 | `Ucapkan atau Ketik — Temukan Katanya` | 36 | `Sebut, Ketik, Ketemu` | Voice + Text |
| SS5 | `Penerjemah AI: Baca Kalimat Utuh` | 32 | `Terjemah Sesuai Konteks, Bukan Kata per Kata` | AI #1 (danh từ + hành vi) |
| SS6 | `Latihan Bicara, AI Nilai Pelafalanmu` | 36 | `Ngomong, AI Koreksi Tata Bahasamu` | AI #2 (gói AI) |
| SS7 | `Ubah Kata yang Dicari Jadi Flashcard` | 36 | `Simpan Kata, Ulangi Nanti` | Notebook (free 500 từ) |
| SS8 | `Gabung 1 Juta+ Pelajar — Mulai Gratis` | 37 | `1 Juta+ Pelajar. Mulai Gratis Sekarang` | Community >1 juta + CTA |

### Ghi chú localization (ID)
1. **App Name — option JLPT (cần chốt):** default `Mazii: Kamus Jepang` (mirror EN). NHƯNG `positioning-id` (M1, P0) chỉ định ID: `Mazii - Kamus Jepang & JLPT` (26/30) vì 90% user ID là học sinh SMA/SMK cần JLPT year-round. **→ Đề xuất A/B test 2 title này trên Play.**
2. **Số mục cặp JA↔ID CHƯA VERIFY** → định tính ("yang mendalam/lengkap") + số dùng-chung (12.000+ kanji, 500+ tata bahasa, >1.000.000 user). Bỏ 170K/140K. `[VERIFY số cặp JA↔ID]` nếu Product cấp số.
3. Khác EN: JLPT nâng lên Subtitle + Short Desc; text input "English"→"bahasa Indonesia"; textbook Minna no Nihongo trước Genki.

---
---

## Tổng kết & bước tiếp

**Trạng thái:** cả 4 bản (JP/VN/TW/ID) đã localize + verify native-quality — **PASS, publish-ready** sau khi Product xác nhận các cặp ngôn ngữ.

**✅ Product đã verify (10/07/2026) — app đáp ứng:** các cặp ngôn ngữ (Trung/Hàn/Pháp/Filipino–Nhật) → giữ trong Long Desc JP/ID · có mục kana/五十音 · tra được 四字熟語 (đã thêm keyword JP) · có pitch accent. → SEO tweak đã áp.

**Còn lại (không chặn publish):**
| Market | Cần |
|--------|-----|
| Chung | Số mục từ điển theo cặp (JA↔VI, JA↔ZH, JA↔ID) — nếu Product cấp số thật → chèn vào Description/Long Desc tăng proof-of-depth (hiện để định tính) |
| Chung | Validate rank/CR in-store sau publish cho các keyword-field vừa tối ưu (web demand ≠ install-intent) |

**Cần Leader MKT chốt:**
- **ID:** App Name default `Mazii: Kamus Jepang` hay A/B test thêm `Mazii: Kamus Jepang & JLPT` (JLPT-forward theo positioning-id).
- **JP:** xác nhận bản mới này thay/đồng bộ với `actions/jp/aso.md` T4/2026 (bản mới đã sửa 2 lỗi + thêm AI).
- Chọn Variant A/B cho Short Desc (VN/TW/ID có 2 biến).

**Ngoài scope đợt này:** US/EN default (bản gốc — đã có report riêng). iOS English (U.K.) chưa đồng bộ.
