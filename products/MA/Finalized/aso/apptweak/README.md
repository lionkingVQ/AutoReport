# ASO Keyword Lists — AppTweak (JP · VN · TW · ID · US)

> **Cập nhật:** 11/08/2026 | **Nguồn:** Play Console search terms thật (`Raw Data/UA/ASO/Play Console/Keyword/`, 2025-Q1→T7/2026) + Keyword Traffic search volume (`Raw Data/UA/ASO/Keyword Traffic/`, 03/2025–02/2026) + listing đã chốt (`Reports/ASO/all_aso_all_20260710_localized-listings-jp-vn-tw-id.md`, `Reports/ASO/en_aso_all_20260710_dictionary-first-default-listing.md`) + `knowledge-base/insights/competitors.md`
> Danh sách keyword để add vào AppTweak — mỗi thị trường 1 file, tối đa 100 keyword/thị trường.

---

## Cách add lên AppTweak

AppTweak track keyword theo **app × country × store** → mỗi thị trường phải add riêng, và nếu theo dõi cả iOS + Android thì add 2 lần cùng danh sách (list per store).

| Cách | File dùng | Thao tác |
|---|---|---|
| Dán cột (nhanh nhất) | `*_apptweak_keywords_20260811.csv` | Mở file → copy toàn bộ cột → dán vào input bar của keyword list. AppTweak tự chèn dấu phẩy khi nhận dạng cột spreadsheet. |
| Dán chuỗi | `*_apptweak_keywords_20260811_paste.txt` | Copy cả dòng → dán vào input bar. Đã phân tách bằng `, ` đúng yêu cầu của AppTweak. |

File CSV: 1 keyword/dòng, **không có header**, **không có cột phụ**, UTF-8 không BOM (thêm header hay cột thứ 2 sẽ bị AppTweak hiểu thành keyword).

Lưu ý quota: keyword trùng giữa nhiều list của **cùng app + cùng country + cùng store** chỉ tính 1 lần; nhưng cùng keyword ở 5 thị trường = 5 lần tính. Tổng 5 file ≈ 459 keyword/store.

---

## Cơ cấu danh sách

| Thị trường | Tổng | brand | generic-dictionary | generic-translate | generic-input-ocr | generic-learning | generic-vocab-grammar | generic-kana | generic-kana-kanji | generic-jlpt | generic-ai | resident-foreign-language | competitor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **JP** — Nhật Bản | 94 | 10 | 20 | 8 | — | 16 | — | — | 7 | 8 | — | 10 | 15 |
| **VN** — Việt Nam | 92 | 12 | 14 | 8 | — | 19 | 10 | — | — | 14 | — | — | 15 |
| **TW** — Đài Loan | 89 | 8 | 15 | 7 | — | 25 | — | 8 | — | 12 | — | — | 14 |
| **ID** — Indonesia | 93 | 9 | 15 | 8 | — | 20 | — | — | 13 | 12 | — | — | 16 |
| **US** — Mỹ (English) | 91 | 7 | 11 | 5 | 8 | 18 | — | 7 | — | 10 | 3 | — | 22 |

- **JP:** Tiếng Nhật + lát cắt ngôn ngữ người nước ngoài tại Nhật (VI/ID/ZH/KO/EN) — có bằng chứng traffic thật trong search terms Play Console JP.
- **VN:** Tiếng Việt có dấu (Play/App Store index cả bản có dấu và không dấu; giữ bản có dấu làm chuẩn).
- **TW:** Tiếng Trung phồn thể. Cầu TW nghiêng về luyện thi 日檢 + 五十音, không phải tra từ.
- **ID:** Tiếng Indonesia. Cầu head lớn nhất trong 5 thị trường (kamus/belajar bahasa jepang).
- **US:** English. Bài toán là discovery — non-brand generic chiếm phần lớn danh sách.

---

## Danh sách đầy đủ theo nhóm

### JP — Nhật Bản (94 keyword)

**brand** (10): `mazii`, `mazii 辞書`, `mazii app`, `マジー`, `mazii japanese`, `mazii japanese dictionary`, `mazi`, `mazzi`, `maji`, `mazil`

**generic-dictionary** (20): `日本語辞書`, `国語辞典`, `辞書`, `辞書アプリ`, `辞書アプリ 無料`, `辞典`, `漢字辞典`, `漢字検索`, `手書き 漢字 辞書`, `手書き入力 辞書`, `読み方 検索`, `部首 検索`, `四字熟語`, `熟語`, `ことわざ`, `例文`, `語彙`, `和英辞典`, `英和辞典`, `日本語辞書 オフライン`

**generic-translate** (8): `翻訳`, `翻訳アプリ`, `カメラ翻訳`, `写真 翻訳`, `音声翻訳`, `日本語 翻訳`, `ベトナム語 翻訳`, `ai 翻訳`

**generic-learning** (16): `日本語 勉強`, `日本語 学習`, `日本語 学習 アプリ`, `日本語 アプリ`, `日本語 単語`, `単語帳`, `単語 暗記`, `文法`, `発音`, `ピッチアクセント`, `会話`, `敬語`, `ふりがな`, `五十音`, `にほんご`, `外国人 日本語`

**generic-kana-kanji** (7): `ひらがな`, `カタカナ`, `漢字`, `漢字 アプリ`, `漢字 練習`, `漢字 読み方`, `漢検`

**generic-jlpt** (8): `jlpt`, `jlpt n1`, `jlpt n2`, `jlpt n3`, `jlpt n4`, `jlpt n5`, `日本語能力試験`, `jlpt 単語`

**resident-foreign-language** (10): `japanese dictionary`, `japanese english dictionary`, `learn japanese`, `từ điển nhật việt`, `học tiếng nhật`, `từ điển tiếng nhật`, `kamus bahasa jepang`, `belajar bahasa jepang`, `日语词典`, `일본어 사전`

**competitor** (15): `shirabe jisho`, `jisho`, `takoboto`, `imiwa`, `yomiwa`, `weblio`, `moji`, `moji辞書`, `wanikani`, `anki`, `duolingo`, `migii jlpt`, `todaii`, `kanji study`, `obenkyo`

### VN — Việt Nam (92 keyword)

**brand** (12): `mazii`, `mazii từ điển`, `mazii dict`, `mazii dictionary`, `từ điển mazii`, `mazii tiếng nhật`, `mazii nhật việt`, `mazii app`, `mazii jlpt`, `mazi`, `mazzi`, `maji`

**generic-dictionary** (14): `từ điển tiếng nhật`, `từ điển nhật việt`, `từ điển việt nhật`, `từ điển nhật bản`, `tra từ tiếng nhật`, `tra từ điển nhật việt`, `từ điển nhật việt offline`, `từ điển tiếng nhật offline`, `app từ điển tiếng nhật`, `tra hán tự`, `tra kanji`, `hán tự`, `nhật việt`, `việt nhật`

**generic-translate** (8): `dịch tiếng nhật`, `dịch nhật việt`, `dịch việt nhật`, `app dịch tiếng nhật`, `dịch tiếng nhật bằng camera`, `quét chữ tiếng nhật`, `viết tay kanji`, `dịch giọng nói tiếng nhật`

**generic-learning** (19): `học tiếng nhật`, `app học tiếng nhật`, `ứng dụng học tiếng nhật`, `tự học tiếng nhật`, `học tiếng nhật cho người mới bắt đầu`, `học tiếng nhật miễn phí`, `học tiếng nhật online`, `tiếng nhật`, `tiếng nhật cơ bản`, `tiếng nhật giao tiếp`, `giao tiếp tiếng nhật`, `luyện nghe tiếng nhật`, `luyện nói tiếng nhật`, `phát âm tiếng nhật`, `bảng chữ cái tiếng nhật`, `hiragana`, `katakana`, `học kanji`, `kanji`

**generic-vocab-grammar** (10): `từ vựng tiếng nhật`, `học từ vựng tiếng nhật`, `sổ tay từ vựng tiếng nhật`, `từ vựng tiếng nhật n5`, `ngữ pháp tiếng nhật`, `ngữ pháp n5`, `ngữ pháp n3`, `flashcard tiếng nhật`, `minna no nihongo`, `kanji n5`

**generic-jlpt** (14): `jlpt`, `luyện thi jlpt`, `thi jlpt`, `đề thi jlpt`, `jlpt n5`, `jlpt n4`, `jlpt n3`, `jlpt n2`, `jlpt n1`, `luyện thi n3`, `luyện thi n2`, `tiếng nhật n5`, `tiếng nhật n4`, `tiếng nhật n3`

**competitor** (15): `migii jlpt`, `migii`, `todaii`, `todaii japanese`, `jdict`, `heyjapan`, `duolingo`, `lingodeer`, `bunpo`, `obenkyo`, `takoboto`, `anki`, `jisho`, `mochikanji`, `dungmori`

### TW — Đài Loan (89 keyword)

**brand** (8): `mazii`, `mazii app`, `mazii 日語辭典`, `mazii japanese dictionary`, `mazii japanese`, `mazi`, `mazzi`, `mazil`

**generic-dictionary** (15): `日文字典`, `日語字典`, `日文辭典`, `日語辭典`, `字典`, `查日文`, `查日文單字`, `日文單字`, `日語單字`, `日語 單字 app`, `日文 漢字 查詢`, `日文 例句`, `日文字典 免費`, `手寫 日文`, `日文 輸入法`

**generic-translate** (7): `日文翻譯`, `日語翻譯`, `日文翻譯軟體`, `拍照翻譯 日文`, `相機 翻譯 日文`, `語音翻譯 日文`, `ai 翻譯`

**generic-learning** (25): `學日文`, `學日語`, `日文 學習`, `日語 學習`, `日文 學習 app`, `自學日語`, `日語 自學`, `日語 初學`, `日文 app`, `日語 app`, `日文 文法`, `日語 文法`, `日語 助詞`, `日語 動詞 變化`, `日文 發音`, `日語 會話`, `生活 日語`, `旅遊 日語`, `常用 日語`, `背單字`, `日文 教學`, `日語 課程`, `日語 線上 學習`, `免費 日語`, `日語 新聞`

**generic-kana** (8): `五十音`, `五十音 學習`, `五十音 表`, `日文 五十音`, `平假名`, `片假名`, `漢字`, `日文 漢字 發音`

**generic-jlpt** (12): `日檢`, `日檢 n1`, `日檢 n2`, `日檢 n3`, `日檢 n4`, `日檢 n5`, `jlpt`, `日語 檢定`, `日文 檢定`, `日檢 單字`, `日檢 考古題`, `日檢 模擬 試題`

**competitor** (14): `moji辞書`, `moji`, `mojisho`, `duolingo`, `lingodeer`, `migii jlpt`, `todaii`, `anki`, `hellotalk`, `wanikani`, `memrise`, `王可樂日語`, `音速日語`, `大家的日本語`

### ID — Indonesia (93 keyword)

**brand** (9): `mazii`, `mazii japanese`, `mazii kamus`, `mazii app`, `mazii japanese dictionary`, `mazi`, `mazzi`, `maazi`, `mozii`

**generic-dictionary** (15): `kamus bahasa jepang`, `kamus jepang`, `kamus jepang indonesia`, `kamus jepang ke indonesia`, `kamus bahasa jepang offline`, `kamus bahasa jepang lengkap`, `kamus bahasa jepang terlengkap`, `kamus jepang offline`, `kamus bahasa jepang gratis`, `aplikasi kamus jepang`, `kamus kanji`, `kosakata bahasa jepang`, `kosa kata bahasa jepang`, `kotoba bahasa jepang`, `arti bahasa jepang`

**generic-translate** (8): `translate jepang indonesia`, `translate indonesia jepang`, `translate bahasa jepang`, `terjemahan bahasa jepang`, `penerjemah bahasa jepang`, `translate kamera jepang`, `scan tulisan jepang`, `translate suara jepang`

**generic-learning** (20): `belajar bahasa jepang`, `aplikasi belajar bahasa jepang`, `aplikasi bahasa jepang`, `apk belajar bahasa jepang`, `apk bahasa jepang`, `belajar bahasa jepang pemula`, `belajar bahasa jepang lengkap`, `belajar bahasa jepang offline`, `belajar bahasa jepang gratis`, `bahasa jepang`, `bahasa jepang offline`, `bahasa jepang sehari hari`, `percakapan bahasa jepang`, `tata bahasa jepang`, `kursus bahasa jepang`, `bahasa jepang dasar`, `buku bahasa jepang`, `minna no nihongo`, `nihongo`, `jepang`

**generic-kana-kanji** (13): `hiragana`, `katakana`, `hiragana katakana`, `belajar hiragana`, `huruf jepang`, `belajar huruf jepang`, `tulisan jepang`, `kanji`, `kanji jepang`, `belajar kanji`, `latihan kanji`, `cara baca kanji`, `furigana`

**generic-jlpt** (12): `jlpt`, `jlpt n5`, `jlpt n4`, `jlpt n3`, `jlpt n2`, `jlpt n1`, `tes jlpt`, `latihan jlpt`, `soal jlpt`, `kosakata jlpt`, `aplikasi jlpt`, `bahasa jepang n5`

**competitor** (16): `obenkyo`, `takoboto`, `shirabe jisho`, `migii jlpt`, `todaii`, `saku japan`, `pintar jepang`, `irodori`, `hiragana pro`, `katakana pro`, `write it japanese`, `kanji study`, `duolingo`, `memory hint`, `jisho`, `yomiwa`

### US — Mỹ (English) (91 keyword)

**brand** (7): `mazii`, `mazii app`, `mazii japanese`, `mazii japanese dictionary`, `mazii dictionary`, `mazi`, `mazzi`

**generic-dictionary** (11): `japanese dictionary`, `japanese english dictionary`, `english japanese dictionary`, `kanji dictionary`, `offline japanese dictionary`, `japanese dictionary offline`, `kanji lookup`, `kanji reader`, `japanese word lookup`, `japanese name dictionary`, `japanese example sentences`

**generic-translate** (5): `japanese translator`, `japanese translator app`, `translate japanese`, `japanese translate`, `ai japanese translator`

**generic-input-ocr** (8): `japanese handwriting`, `draw kanji`, `handwriting kanji`, `japanese ocr`, `scan japanese text`, `camera translate japanese`, `japanese keyboard`, `radical search kanji`

**generic-learning** (18): `learn japanese`, `japanese learning app`, `study japanese`, `japanese for beginners`, `japanese vocabulary`, `japanese grammar`, `japanese words`, `japanese phrases`, `japanese conversation`, `japanese pronunciation`, `japanese reading practice`, `japanese verb conjugation`, `kanji stroke order`, `japanese flashcards`, `japanese srs`, `japanese practice`, `japanese kanji`, `nihongo`

**generic-kana** (7): `hiragana`, `katakana`, `kana`, `hiragana katakana`, `furigana`, `romaji`, `japanese alphabet`

**generic-jlpt** (10): `jlpt`, `jlpt n5`, `jlpt n4`, `jlpt n3`, `jlpt n2`, `jlpt n1`, `jlpt test`, `jlpt prep`, `jlpt vocabulary`, `jlpt practice`

**generic-ai** (3): `ai japanese tutor`, `japanese speaking practice`, `pronunciation practice japanese`

**competitor** (22): `jisho`, `shirabe jisho`, `takoboto`, `imiwa`, `yomiwa`, `wanikani`, `anki`, `duolingo`, `lingodeer`, `bunpo`, `busuu`, `memrise`, `renshuu`, `kanji study`, `migii jlpt`, `todaii japanese`, `obenkyo`, `human japanese`, `satori reader`, `hellotalk`, `drops`, `lingq`

---

## Cờ cần biết

1. **Biến thể sai chính tả brand** (`mazi`, `mazzi`, `maji`, `mazil`, `maazi`, `mozii`) giữ trong list vì có traffic + install thật trong Play Console search terms — dùng để theo dõi đối thủ có chen vào truy vấn brand không. Nếu quota AppTweak căng, đây là nhóm cắt trước.
2. **Keyword tiếng nước ngoài trong list JP** (VI/ID/ZH/KO) không phải nhầm — search terms Play Console JP cho thấy lượng truy vấn thật từ người nước ngoài đang ở Nhật.
3. **TW:** nhóm tra từ/dịch có cầu gần bằng 0 so với luyện thi (`日檢` 27,1k/tháng vs `日文字典` 1k) — list vẫn giữ cả hai để đo được lát cắt nào lên rank, nhưng khi đọc số đừng kỳ vọng volume trục từ điển.
4. **`mazii net`** (14,8k/tháng ở VN) là truy vấn web, không phải store → đã loại khỏi list.
5. **2 keyword đối thủ VN chưa verify** (`mochikanji`, `dungmori`) đưa vào theo hiểu biết thị trường, chưa có bằng chứng trong data nội bộ — giữ để dò, bỏ nếu AppTweak trả volume 0.
