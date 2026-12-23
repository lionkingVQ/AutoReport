# Sensor Tower — Lịch sử cập nhật app đối thủ (SUMMARY, 2025-01 → 2026-07)

- **File gốc**: `Data_review_2026/03-Thi-truong/Sensor Tower/update_history (2).csv` (Sensor Tower — App Update History)
- **Ngày convert**: 07/10/2026
- **Phạm vi thời gian**: 2025-01-01 → 2026-07-31 (theo ngày ghi nhận thay đổi). Không có data sau 2026-07-31.
- **Category**: Learn Chinese, Learn Japanese, Learn Korean — **App**: 126 app (sau khi gộp iOS/Android), 176 project_id
- **Platform**: ios 5,724 dòng, android 1,762 dòng
- **Số dòng gốc**: 7,486
- **Loại file**: SUMMARY tổng hợp tự động bằng script `scripts/data_review_2026_sensortower_to_md.py` — số liệu đếm trực tiếp từ data gốc. version_summary được rút gọn ~150 ký tự (ký tự `…` = đã cắt).
- **File con theo category** (timeline version, IAP, events của app chính): `2026-10-07-sensortower-update-history-learn-chinese-converted.md`, `2026-10-07-sensortower-update-history-learn-japanese-converted.md`, `2026-10-07-sensortower-update-history-learn-korean-converted.md`

## Định nghĩa cột (file gốc)

| Cột | Ý nghĩa |
|---|---|
| project_id | iOS app ID / Android package |
| prroject | Tên app (**tên cột sai chính tả** của `project` trong file gốc) |
| platform | ios / android |
| category | Nhóm project Sensor Tower |
| date | Ngày ghi nhận thay đổi (ISO, UTC) |
| field | Loại thay đổi: `version`, `name`, `subtitle`, `top_in_app_purchase`, `events`, `category` |
| value | JSON: `version` → before/after/version_summary; `name`, `subtitle` → before/after/diff(HTML); `top_in_app_purchase` → before/after/diff (danh sách IAP top: iap_id, name, price, duration); `events` → before/after (In-App Events: event_id, kind, name, subtitle, description, start/end, image); `category` → before/after/removed/added/common (mã category store) |

## Đã bỏ / rút gọn khi tóm tắt

- Bỏ: trường `diff` dạng HTML (trùng nội dung before/after), URL ảnh event (`image`), `description` của event, `before_index/after_index` của IAP.
- `top_in_app_purchase`: phần lớn snapshot chỉ là **đổi thứ tự** top IAP (không đổi giá/không thêm bớt) → chỉ đếm, không liệt kê; chỉ liệt kê thay đổi giá / IAP vào-ra top.
- Timeline version: các bản **liên tiếp cùng platform có version_summary giống hệt** được gộp 1 dòng (khoảng ngày, version đầu→cuối, số bản); các bản **trống version_summary** (chủ yếu Android) được gộp theo platform × tháng.

## Cách dùng file này

- Biết mỗi app cập nhật version bao nhiêu lần theo năm/quý (nhịp release) — mục B.
- Thay đổi **tên app / subtitle (ASO)** và **category store** của mọi app — mục C, D.
- Tổng quan thay đổi bảng giá IAP và In-App Events theo app — mục E.
- Chi tiết timeline version, thay đổi giá IAP, bảng giá IAP mới nhất, danh sách event của các đối thủ chính + app eUp → file con theo category.

## Vấn đề data phát hiện

- Tên cột `prroject` sai chính tả (đúng ra là `project`).
- **Migii chỉ có Migii TOPIK** (`Migii TOPIK 1-6 & EPS TOPIK`, iOS + Android); không có Migii JLPT / Migii HSK.
- version_summary trống ở 296/3,666 dòng version (Android: 287/1,716 dòng Android trống; ví dụ Migii TOPIK Android trống toàn bộ) → với các bản này chỉ biết ngày + số version.
- `top_in_app_purchase` (3,306 dòng) và `events` (353 dòng) **chỉ có iOS**; giá IAP ghi dạng `$` (USD, nhiều khả năng store US — file không ghi rõ store).
- 9 project_id không có trong download_rev.csv (không map được downloads): Korean Vocab Hangul Hero (ios, 1498769225); SinhalaSensei: JLPT & TOPIK (ios, 6739587070); EPS TOPIK UBT (ios, 6752215639); Learn Korean (android, com.appcool.learnkorean); EPS TOPIK UBT (android, com.bipin.examkorean_institute); Eps Topik UBT Practice 2026 (android, com.coderebornx.ubt); Basic Korean Speaking (android, com.ebzits.learningkoreanbasiclite); SinhalaSensei: JLPT & TOPIK (android, com.sinhalasensei.testapp); Korean Eps-Topik Book (android, com.topik.kiranchhetri.myapplication).
- Tên app trùng nhau giữa các app khác nhau: `EPS TOPIK UBT` → 6752215639 (ios), com.bipin.examkorean_institute (android), com.quantumctech.eps_topik_exam_practice (android); `Video Subtitle Translate` → com.liba.subtitle (android), com.mg.subtitle.google (android).
- Chuỗi version bất thường: Korean Words A1-B1 \| 2Shine (ios) 2025-01-30:  1.4.6→1.4.8; Japanese Dictionary Takoboto (android) 2026-05-29: 2.1.5→Varies with device; Japanese Dictionary Takoboto (android) 2025-11-13: Varies with device→2.1.5; Japanese Dictionary Takoboto (android) 2025-10-20: Varies with device→Varies with device; Japanese Dictionary Takoboto (android) 2025-08-07: Varies with device→Varies with device; Japanese Dictionary Takoboto (android) 2025-07-24: Varies with device→Varies with device; Migii TOPIK 1-6 & EPS TOPIK (ios) 2026-07-27: fff→2.0.19; Migii TOPIK 1-6 & EPS TOPIK (ios) 2026-07-15: 2.0.17→fff.

## A. Số dòng theo loại field

| field | Tổng | ios 2025 | ios 2026 | android 2025 | android 2026 |
|---|---:|---:|---:|---:|---:|
| `version` | 3,666 | 1,138 | 812 | 1,023 | 693 |
| `top_in_app_purchase` | 3,306 | 1,994 | 1,312 | 0 | 0 |
| `events` | 353 | 243 | 110 | 0 | 0 |
| `name` | 95 | 21 | 29 | 28 | 17 |
| `subtitle` | 59 | 30 | 29 | 0 | 0 |
| `category` | 7 | 2 | 4 | 0 | 1 |

## B. Tần suất cập nhật version theo app × quý

Đếm số dòng `field=version` (mỗi dòng = 1 lần đổi version ghi nhận). Cột i/a = iOS/Android. Sắp xếp theo tổng giảm dần trong từng category. Hai năm: tổng theo năm.

### Learn Chinese

| App | Tổng | 2025 | 2026 | 2025-Q1 (i/a) | 2025-Q2 (i/a) | 2025-Q3 (i/a) | 2025-Q4 (i/a) | 2026-Q1 (i/a) | 2026-Q2 (i/a) | 2026-Q3 (i/a) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4You: Learn language via video | 161 | 0 | 161 |  |  |  |  | 24/6 | 51/46 | 18/16 |
| TOI Breaking News App & ePaper | 152 | 91 | 61 | 9/8 | 17/10 | 17/9 | 13/8 | 17/8 | 16/12 | 6/2 |
| 4English | 115 | 51 | 64 | 8/6 | 5/5 | 3/7 | 9/8 | 12/20 | 16/11 | 3/2 |
| Tandem | 101 | 54 | 47 | 10/10 | 3/5 | 4/6 | 10/6 | 11/4 | 16/8 | 5/3 |
| LingQ \| Learn Languages | 99 | 69 | 30 | 14/3 | 9/5 | 13/8 | 7/10 | 9/4 | 12/3 | 2/0 |
| FluentU | 57 | 30 | 27 | 5/0 | 4/1 | 7/4 | 4/5 | 6/4 | 6/6 | 3/2 |
| SpeakX | 49 | 31 | 18 | 0/7 | 0/8 | 0/8 | 0/8 | 4/5 | 0/6 | 1/2 |
| Parroto: Shadowing & Dictation | 44 | 15 | 29 |  |  | 4/0 | 11/0 | 10/0 | 6/7 | 2/4 |
| Simpler: English learning app | 42 | 24 | 18 | 2/1 | 5/5 | 5/5 | 1/0 | 4/2 | 5/4 | 2/1 |
| Translate subtitles for videos | 33 | 24 | 9 | 0/3 | 0/9 | 0/7 | 0/5 | 0/6 | 0/3 |  |
| Rosetta Stone Classic (2024) | 30 | 18 | 12 | 4/4 | 2/0 | 1/4 | 1/2 | 3/3 | 3/2 | 1/0 |
| English Seekho : Speaking App | 26 | 9 | 17 |  |  | 0/5 | 0/4 | 0/2 | 0/10 | 0/5 |
| Video Translate: Subtitles | 23 | 10 | 13 |  | 2/0 | 5/0 | 3/0 | 4/0 | 7/0 | 2/0 |
| Video Subtitle Translate | 21 | 16 | 5 | 0/4 | 0/4 | 0/2 | 0/6 | 0/3 | 0/2 |  |
| Rosetta Stone: Fluency Builder | 12 | 5 | 7 | 1/0 | 1/1 |  | 0/2 |  | 2/3 | 2/0 |
| SubTune: Dual Subtitles | 5 | 4 | 1 |  | 2/0 | 1/0 | 1/0 |  | 1/0 |  |
| English Dictionary - Offline | 5 | 3 | 2 | 0/1 | 0/1 |  | 0/1 |  | 0/2 |  |
| VOA Learning English - Practic | 4 | 1 | 3 |  |  | 0/1 |  | 0/1 |  | 0/2 |
| Learn American English Podcast | 2 | 0 | 2 |  |  |  |  | 1/0 |  | 1/0 |
| LingoTok: Learn English Videos | 1 | 0 | 1 |  |  |  |  |  | 1/0 |  |

### Learn Japanese

| App | Tổng | 2025 | 2026 | 2025-Q1 (i/a) | 2025-Q2 (i/a) | 2025-Q3 (i/a) | 2025-Q4 (i/a) | 2026-Q1 (i/a) | 2026-Q2 (i/a) | 2026-Q3 (i/a) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Mazii** [eUp] | 199 | 116 | 83 | 15/13 | 15/12 | 20/17 | 14/10 | 13/10 | 28/19 | 8/5 |
| Teuida: Learn Languages | 153 | 103 | 50 | 8/10 | 13/9 | 19/12 | 19/13 | 9/13 | 11/8 | 5/4 |
| MOJisho / MOJi辞書 | 124 | 83 | 41 | 10/8 | 16/11 | 12/10 | 10/6 | 10/5 | 11/7 | 4/4 |
| **HeyJapan** [eUp] | 116 | 84 | 32 | 12/11 | 3/13 | 9/7 | 19/10 | 5/11 | 7/7 | 1/1 |
| Wagotabi: Learn Japanese | 102 | 69 | 33 | 6/7 | 9/9 | 11/11 | 8/8 | 9/5 | 10/6 | 1/2 |
| Langmate | 73 | 40 | 33 | 6/7 | 4/4 | 7/5 | 4/3 | 8/4 | 8/5 | 4/4 |
| Shinobi: Read & Learn Japanese | 65 | 32 | 33 | 4/4 | 4/3 | 5/4 | 4/4 | 7/7 | 9/8 | 1/1 |
| Simeji | 65 | 43 | 22 | 5/3 | 6/5 | 9/3 | 9/3 | 3/4 | 9/3 | 2/1 |
| Todaii: Learn Japanese N5-N1 | 60 | 37 | 23 | 6/4 | 5/4 | 7/3 | 6/2 | 3/6 | 4/4 | 2/4 |
| Write It! Japanese | 46 | 34 | 12 | 5/6 | 6/4 | 4/4 | 3/2 | 4/4 | 1/2 | 1/0 |
| Lancha | 45 | 30 | 15 | 3/3 | 4/5 | 3/2 | 5/5 | 4/2 | 3/4 | 1/1 |
| Wagotabi Lite: Learn Japanese | 38 | 23 | 15 | 3/0 | 6/0 | 8/0 | 6/0 | 2/0 | 10/0 | 3/0 |
| Learn Japanese - 11,000 Words | 35 | 20 | 15 | 0/4 | 0/3 | 0/5 | 0/8 | 0/8 | 0/7 |  |
| Simeji Pro | 31 | 20 | 11 | 4/0 | 6/0 | 5/0 | 5/0 | 4/0 | 6/0 | 1/0 |
| MOJiKana | 29 | 21 | 8 | 2/3 | 3/2 | 4/4 | 2/1 | 1/2 | 2/2 | 1/0 |
| YuSpeak: Learn Japanese/Korean | 27 | 15 | 12 | 0/1 | 4/2 | 2/3 | 1/2 | 1/1 | 3/5 | 1/1 |
| Yomiwa - Japanese Dictionary | 25 | 6 | 19 | 2/0 | 0/1 | 0/2 | 1/0 | 7/0 | 5/2 | 4/1 |
| Yomu Yomu: Read&Learn Japanese | 19 | 9 | 10 |  | 2/0 |  | 4/3 | 2/3 | 3/2 |  |
| Learn Japanese (Beginners) | 18 | 11 | 7 | 2/0 | 4/0 | 3/0 | 2/0 | 3/0 | 4/0 |  |
| renshuu - Japanese learning | 18 | 11 | 7 | 3/3 | 1/1 | 1/2 |  | 3/4 |  |  |
| Japanese Dictionary - Nihongo | 17 | 9 | 8 |  |  | 1/0 | 8/0 | 1/0 | 6/0 | 1/0 |
| Learn Japanese - Beginners | 17 | 11 | 6 | 0/3 | 0/2 | 0/3 | 0/3 | 0/2 | 0/4 |  |
| Japanese Dictionary - Easy | 16 | 16 | 0 | 4/0 | 6/0 | 4/0 | 2/0 |  |  |  |
| BB: KPOP & Korean Learning | 14 | 8 | 6 | 4/2 |  |  | 1/1 | 1/1 | 1/1 | 1/1 |
| EPS TOPIK - Prep Master | 13 | 11 | 2 | 0/2 | 0/4 | 0/3 | 0/2 |  | 0/2 |  |
| Japanese Dictionary Takoboto | 12 | 11 | 1 | 3/0 | 1/0 | 1/2 | 2/2 |  | 0/1 |  |
| Japanese!! Learn Kana & Kanji | 11 | 0 | 11 |  |  |  |  |  | 10/0 | 1/0 |
| EPS Topik - 고용허가제 | 11 | 9 | 2 | 2/0 | 3/0 | 3/0 | 1/0 |  | 2/0 |  |
| 해커스 일본어 첫걸음 - 히라가나/가타가나/단어학습 | 10 | 8 | 2 |  | 1/1 | 3/3 |  |  | 1/1 |  |
| 회독JLPT(AD) | 10 | 6 | 4 | 1/2 | 1/0 | 0/2 |  |  | 2/2 |  |
| Basic Korean Speaking | 5 | 4 | 1 | 0/1 |  | 0/1 | 0/2 |  |  | 0/1 |
| Japanese Games: Infinite | 5 | 4 | 1 | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 |  |  |
| Learn Japanese - Phrasebook | 4 | 2 | 2 |  |  | 2/0 |  |  | 2/0 |  |
| Learn Japanese! - Hiragana | 4 | 2 | 2 |  |  |  | 0/2 | 0/2 |  |  |
| Fun! Hiragana | 3 | 2 | 1 |  |  | 1/0 | 0/1 | 0/1 |  |  |
| Learn Japanese Speak Language | 3 | 2 | 1 | 0/1 |  | 0/1 |  |  | 0/1 |  |
| EPS TOPIK 1 | 3 | 3 | 0 |  | 0/1 |  | 0/2 |  |  |  |
| Jishokun | 2 | 2 | 0 | 1/0 |  |  | 1/0 |  |  |  |
| Jsho - Japanese Dictionary | 2 | 2 | 0 |  |  | 0/1 | 0/1 |  |  |  |
| Satori Reader | 1 | 1 | 0 |  |  |  | 0/1 |  |  |  |
| Kana - Hiragana and Katakana | 1 | 1 | 0 |  |  | 1/0 |  |  |  |  |
| Japanese Dictionary | 1 | 1 | 0 |  | 0/1 |  |  |  |  |  |
| Japanese-hiragana | 1 | 0 | 1 |  |  |  |  | 1/0 |  |  |

### Learn Korean

| App | Tổng | 2025 | 2026 | 2025-Q1 (i/a) | 2025-Q2 (i/a) | 2025-Q3 (i/a) | 2025-Q4 (i/a) | 2026-Q1 (i/a) | 2026-Q2 (i/a) | 2026-Q3 (i/a) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Migii TOPIK** [Migii] | 140 | 87 | 53 | 12/6 | 12/10 | 19/13 | 8/7 | 11/9 | 15/10 | 5/3 |
| FunPik - Learn Korean & TOPIK | 119 | 91 | 28 | 15/6 | 15/11 | 18/12 | 7/7 | 12/12 | 2/2 |  |
| **HeyKorea** [eUp] | 74 | 44 | 30 | 7/5 | 5/3 | 7/4 | 6/7 | 5/7 | 8/4 | 3/3 |
| Korean vocabulary, TOPIK words | 71 | 42 | 29 | 12/0 | 12/0 | 8/0 | 10/0 | 21/0 | 6/0 | 2/0 |
| Edmicro TOPIK | 59 | 42 | 17 | 6/6 | 5/4 | 6/7 | 5/3 | 0/5 | 3/2 | 3/4 |
| Korea Prep: Learn & Test | 56 | 23 | 33 | 0/8 |  | 0/9 | 0/6 | 0/2 | 0/15 | 0/16 |
| Learn Korean language & Hangul | 50 | 31 | 19 | 0/7 | 0/8 | 0/8 | 0/8 | 0/9 | 0/9 | 0/1 |
| Korean Reading: TTMIK Stories | 49 | 30 | 19 | 6/5 | 2/2 | 5/4 | 3/3 | 3/4 | 5/3 | 2/2 |
| EPS Korea Study | 48 | 21 | 27 | 9/0 | 1/0 | 6/0 | 5/0 | 2/0 | 15/0 | 10/0 |
| TOPIK - 한국어능력시험 | 40 | 29 | 11 | 3/2 | 6/4 | 4/4 | 3/3 | 2/1 | 5/3 |  |
| TOPIK - Learn Korean | 36 | 31 | 5 | 2/4 | 12/6 | 3/3 | 1/0 | 3/2 |  |  |
| Korean Eps Topik Book 2026 | 34 | 21 | 13 | 0/3 | 0/5 | 0/9 | 0/4 | 0/1 | 0/6 | 0/6 |
| Learn Korean - 11,000 Words | 34 | 19 | 15 | 0/4 | 0/3 | 0/5 | 0/7 | 0/8 | 0/7 |  |
| EPS TOPIK UBT | 29 | 25 | 4 | 0/9 | 0/4 | 1/3 | 0/8 | 0/1 | 1/1 | 0/1 |
| EPS Topik Practice (UBT, CBT) | 27 | 18 | 9 | 1/0 | 8/0 | 5/0 | 4/0 | 2/0 | 2/0 | 5/0 |
| Ling: Learn Korean Language | 24 | 10 | 14 | 0/4 | 0/3 | 0/1 | 0/2 | 0/4 | 0/5 | 0/5 |
| Lingory | 24 | 24 | 0 | 7/5 | 2/3 | 2/3 | 1/1 |  |  |  |
| Korean! - Learn Hangul & Speak | 22 | 10 | 12 | 3/0 | 7/0 |  |  | 6/0 | 5/0 | 1/0 |
| Ling - Learn Polish Language | 22 | 7 | 15 | 0/2 | 0/1 | 0/1 | 0/3 | 0/5 | 0/5 | 0/5 |
| Korean Games: Infinite | 18 | 16 | 2 | 2/0 | 3/1 | 6/2 | 1/1 | 1/1 |  |  |
| Learn Korean (Beginners) | 18 | 11 | 7 | 2/0 | 4/0 | 3/0 | 2/0 | 3/0 | 4/0 |  |
| Learn Korean - for Beginners | 18 | 8 | 10 | 4/0 | 2/0 |  | 2/0 | 1/0 | 7/0 | 2/0 |
| Ling Learn Malayalam Language | 18 | 5 | 13 |  | 0/2 | 0/1 | 0/2 | 0/3 | 0/5 | 0/5 |
| Learn Korean daily - Awabe | 17 | 16 | 1 | 0/2 | 0/5 | 0/6 | 0/3 | 0/1 |  |  |
| Learn Korean - Beginners | 16 | 10 | 6 | 0/3 | 0/1 | 0/3 | 0/3 | 0/2 | 0/4 |  |
| Korean Words A1-B1 \| 2Shine | 16 | 8 | 8 | 2/0 | 2/0 | 1/1 | 1/1 |  | 4/4 |  |
| TOPIK Kimchi - Learn Korean | 16 | 10 | 6 | 4/0 | 1/0 | 1/0 | 4/0 |  | 2/0 | 4/0 |
| Learn Korean Alphabet - Hangul | 15 | 12 | 3 | 2/0 | 4/0 | 6/0 |  | 1/0 | 1/0 | 1/0 |
| KOKOA | 15 | 11 | 4 |  | 2/2 |  | 4/3 | 1/1 | 1/1 |  |
| Eps Topik UBT Practice 2026 | 11 | 8 | 3 | 0/2 | 0/2 | 0/2 | 0/2 |  | 0/1 | 0/2 |
| Tobo: Learn Turkish Vocabulary | 9 | 6 | 3 |  | 1/0 | 4/0 | 1/0 | 1/0 | 2/0 |  |
| Tobo: Learn Polish Vocabulary | 7 | 4 | 3 |  | 1/0 | 2/0 | 1/0 | 1/0 | 2/0 |  |
| SinhalaSensei: JLPT & TOPIK | 7 | 5 | 2 | 1/0 |  | 0/1 | 0/3 | 0/1 |  | 0/1 |
| Tobo: Learn Spanish Vocabulary | 7 | 4 | 3 |  | 1/0 | 2/0 | 1/0 | 1/0 | 2/0 |  |
| Podo Korean – Learn Korean | 6 | 6 | 0 | 0/2 | 0/2 | 0/1 | 0/1 |  |  |  |
| EPS TOPIK Reading (English) | 5 | 4 | 1 | 0/1 |  | 0/1 | 0/2 |  | 0/1 |  |
| Korean Letter - Learn Hangul K | 5 | 0 | 5 |  |  |  |  | 0/2 | 0/2 | 0/1 |
| Korean - Lessons+ | 4 | 1 | 3 |  | 1/0 |  |  | 3/0 |  |  |
| Eps Topik App | 4 | 2 | 2 | 1/0 | 1/0 |  |  | 1/0 |  | 1/0 |
| Learn Korean for Beginners! | 4 | 3 | 1 | 0/2 |  |  | 0/1 |  |  | 0/1 |
| KoreanーListening and Speaking | 4 | 4 | 0 |  |  |  | 0/4 |  |  |  |
| Learn Korean! - Hangul | 4 | 4 | 0 |  |  | 0/4 |  |  |  |  |
| Eggbun: Learn Korean Fun | 4 | 2 | 2 |  | 1/1 |  |  | 0/1 | 0/1 |  |
| HowToStudyKorean | 4 | 4 | 0 |  |  | 1/1 | 1/1 |  |  |  |
| Learn Korean for Beginners, A1 | 3 | 2 | 1 | 2/0 |  |  |  |  |  | 1/0 |
| Learn Japanese For Beginners! | 3 | 2 | 1 | 2/0 |  |  |  |  |  | 1/0 |
| Learn Korean | 2 | 1 | 1 |  |  | 0/1 |  |  |  | 0/1 |
| EPS-TOPIK Cambodia | 2 | 2 | 0 | 0/1 |  | 0/1 |  |  |  |  |
| Hangul Quest | 2 | 2 | 0 |  |  |  | 0/2 |  |  |  |
| Korean Vocab | 2 | 1 | 1 |  |  | 0/1 |  |  | 0/1 |  |
| Learn Korean - Phrasebook | 2 | 1 | 1 |  |  | 1/0 |  |  | 1/0 |  |
| Learn Korean Offline For Go | 1 | 1 | 0 |  |  |  | 0/1 |  |  |  |
| Korean Flashcards & Vocabulary | 1 | 1 | 0 |  |  |  | 0/1 |  |  |  |
| Korean Eps-Topik Book | 1 | 1 | 0 |  |  | 0/1 |  |  |  |  |
| Korean Vocab Hangul Hero | 1 | 1 | 0 | 1/0 |  |  |  |  |  |  |

## C. Thay đổi tên app (`name`) và subtitle (`subtitle`) — đầy đủ

### `name` (95 thay đổi)

| Category | App | Platform | Ngày | Trước | Sau |
|---|---|---|---|---|---|
| Learn Chinese | 4English | ios | 2025-01-17 | 4English - Learn English Daily | 4English - Learn English Vocab |
| Learn Chinese | 4English | ios | 2025-03-03 | 4English - Learn English Vocab | 4English - Daily English Vocab |
| Learn Chinese | 4English | ios | 2026-05-29 | 4English - Daily English Vocab | 4English - Learn English |
| Learn Chinese | 4You: Learn language via video | android | 2026-03-25 | Learn English via Video - 4You | Learn English via video - 4You |
| Learn Chinese | 4You: Learn language via video | ios | 2026-05-22 | Learn English via video - 4You | 4You: Learn language via video |
| Learn Chinese | 4You: Learn language via video | android | 2026-05-23 | Learn English via video - 4You | 4You: Learn language via video |
| Learn Chinese | LingQ \| Learn Languages | ios | 2025-03-25 | LingQ: Language Learning | Language Learning \| LingQ |
| Learn Chinese | LingQ \| Learn Languages | ios | 2026-04-03 | Language Learning \| LingQ | Learn Languages \| LingQ |
| Learn Chinese | LingQ \| Learn Languages | ios | 2026-04-10 | Learn Languages \| LingQ | Language Learning \| LingQ |
| Learn Chinese | LingQ \| Learn Languages | ios | 2026-04-15 | Language Learning \| LingQ | Learn Languages \| LingQ |
| Learn Chinese | LingQ \| Learn Languages | android | 2026-04-15 | LingQ - Language Learning | LingQ: Learn Languages Fast |
| Learn Chinese | LingQ \| Learn Languages | android | 2026-06-11 | LingQ: Learn Languages Fast | LingQ \| Learn Languages |
| Learn Chinese | LingQ \| Learn Languages | ios | 2026-06-19 | Learn Languages \| LingQ | LingQ \| Learn Languages |
| Learn Chinese | Parroto: Shadowing & Dictation | ios | 2026-01-28 | Parroto: English Shadowing | Parroto: Shadowing & Dictation |
| Learn Chinese | Rosetta Stone Classic (2024) | android | 2025-11-21 | Rosetta Stone: Learn, Practice | Rosetta Stone: Learn Languages |
| Learn Chinese | Rosetta Stone Classic (2024) | ios | 2026-05-05 | Rosetta Stone: Learn Languages | Rosetta Stone Classic (2024) |
| Learn Chinese | Rosetta Stone Classic (2024) | android | 2026-05-06 | Rosetta Stone: Learn Languages | Rosetta Stone Classic (2024) |
| Learn Chinese | SpeakX | android | 2025-02-13 | speakX: Learn to Speak English | Learn & Speak English : SpeakX |
| Learn Chinese | SpeakX | android | 2025-02-24 | Learn & Speak English : SpeakX | speakX: Learn to Speak English |
| Learn Chinese | SpeakX | android | 2025-10-23 | speakX: Learn to Speak English | SpeakX - English Speaking App |
| Learn Chinese | SpeakX | android | 2026-02-27 | SpeakX - English Speaking App | SpeakX: English Listening App |
| Learn Chinese | SubTune: Dual Subtitles | ios | 2025-09-21 | SubTune: Language Learning | Dual Subtitles: Easy Learning |
| Learn Chinese | SubTune: Dual Subtitles | ios | 2025-12-26 | Dual Subtitles: Easy Learning | SubTube: Dual Subs for YouTube |
| Learn Chinese | SubTune: Dual Subtitles | ios | 2026-01-04 | SubTube: Dual Subs for YouTube | SubTube: YouTube Dual Subtitle |
| Learn Chinese | SubTune: Dual Subtitles | ios | 2026-05-15 | SubTube: YouTube Dual Subtitle | SubTube: YouTube Sum/Dual Subs |
| Learn Chinese | SubTune: Dual Subtitles | ios | 2026-06-06 | SubTube: YouTube Sum/Dual Subs | SubTune: Dual Subtitles |
| Learn Chinese | TOI Breaking News App & ePaper | android | 2025-01-23 | Times Of India - News Updates | Times of India Daily News App |
| Learn Chinese | TOI Breaking News App & ePaper | android | 2025-02-12 | Times of India Daily News App | TOI Daily English News Cricket |
| Learn Chinese | TOI Breaking News App & ePaper | android | 2025-03-11 | TOI Daily English News Cricket | TOI English News, Daily ePaper |
| Learn Chinese | TOI Breaking News App & ePaper | android | 2026-06-03 | TOI English News, Daily ePaper | TOI English Breaking News App |
| Learn Chinese | TOI Breaking News App & ePaper | android | 2026-06-09 | TOI English Breaking News App | TOI Breaking News App & ePaper |
| Learn Chinese | TOI Breaking News App & ePaper | ios | 2026-06-25 | The Times of India - News App | TOI Breaking News App & ePaper |
| Learn Chinese | Tandem | ios | 2026-03-10 | Tandem: Conversation exchange | Tandem: Practice Languages |
| Learn Chinese | Video Subtitle Translate | android | 2026-01-12 | Video subtitle translate | Video Subtitle Translate |
| Learn Chinese | Video Subtitle Translate | android | 2026-01-21 | Video Subtitle Translator | Video Subtitle Translate |
| Learn Chinese | Video Translate: Subtitles | ios | 2025-11-19 | Translate for Youtube Videos | Translator for Videos |
| Learn Chinese | Video Translate: Subtitles | ios | 2026-01-01 | Translator for Videos | Video Translate & Summarize |
| Learn Chinese | Video Translate: Subtitles | ios | 2026-05-13 | Video Translate & Summarize | Video Translate: Subtitles |
| Learn Japanese | EPS TOPIK (UBT&CBT) 2026 | android | 2025-01-17 | Eps Topik 2025 | EPS TOPIK (UBT&CBT) 2025 |
| Learn Japanese | EPS TOPIK (UBT&CBT) 2026 | android | 2025-11-29 | EPS TOPIK (UBT&CBT) 2025 | EPS TOPIK (UBT&CBT) 2026 |
| Learn Japanese | EPS TOPIK - Prep Master | android | 2025-03-07 | EPS Topik - 고용허가제 | EPS TOPIK - Prep Master |
| Learn Japanese | **HeyJapan** [eUp] | android | 2025-09-11 | HeyJapan: Learn Japanese | Learn Japanese: HeyJapan |
| Learn Japanese | Japanese Dictionary - Easy | ios | 2025-01-08 | जापानी शब्दकोष | Japanese Dictionary - Easy |
| Learn Japanese | Japanese Dictionary - Nihongo | ios | 2026-05-27 | Nihongo - Japanese Dictionary | Japanese Dictionary - Nihongo |
| Learn Japanese | Japanese Games: Infinite | android | 2025-09-19 | Infinite Japanese | Japanese Games: Infinite |
| Learn Japanese | Japanese!! Learn Kana & Kanji | ios | 2026-05-09 | Learn Japanese!! - Hiragana | Japanese!! Learn Kana & Kanji |
| Learn Japanese | Katakana Pro (Retired) | android | 2026-02-24 | Katakana Pro | Katakana Pro \| Legacy Edition |
| Learn Japanese | Katakana Pro (Retired) | android | 2026-06-01 | Katakana Pro \| Legacy Edition | Katakana Pro (Retired) |
| Learn Japanese | Lancha | ios | 2025-07-09 | RandomChat - Chat right away | Lancha - Chat right away |
| Learn Japanese | Lancha | ios | 2026-02-18 | Lancha - Chat right away | Orchid - Talk with Japanese |
| Learn Japanese | Lancha | ios | 2026-03-21 | Orchid - Talk with Japanese | Lancha - Chat with Japanese |
| Learn Japanese | Lancha | android | 2026-03-23 | 暇つぶし・ひまトーク・ランダム通話アプリ：ランダムチャット | Lancha - Japanese Chat & Live |
| Learn Japanese | Langmate | ios | 2025-10-05 | Make Japanese Friends−Langmate | Langmate - Japan & World Chat |
| Learn Japanese | Langmate | ios | 2026-02-11 | Langmate - Japan & World Chat | Langmate: Japan Friends & Chat |
| Learn Japanese | Langmate | ios | 2026-06-17 | Langmate: Japan Friends & Chat | Langmate: Japanese Friends |
| Learn Japanese | Langmate | android | 2026-06-20 | Make Japanese Friends−Langmate | Japanese Friends: Langmate |
| Learn Japanese | **Mazii** [eUp] | android | 2026-02-06 | Mazii Jisho, Translator, Kanji | Mazii - Japanese Dictionary |
| Learn Japanese | **Mazii** [eUp] | ios | 2026-04-22 | Mazii: Dict. to learn Japanese | Mazii Japanese Dictionary JLPT |
| Learn Japanese | **Mazii** [eUp] | ios | 2026-07-02 | Mazii Japanese Dictionary JLPT | Mazii: Japanese Dictionary |
| Learn Japanese | Shinobi: Read & Learn Japanese | ios | 2025-03-01 | Shinobi: Learn Japanese | Shinobi: Read Japanese Stories |
| Learn Japanese | Shinobi: Read & Learn Japanese | android | 2025-03-07 | Shinobi: Learn Japanese | Shinobi: Read Japanese Stories |
| Learn Japanese | Shinobi: Read & Learn Japanese | android | 2025-08-08 | Shinobi: Read Japanese Stories | Shinobi: Read & Learn Japanese |
| Learn Japanese | Shinobi: Read & Learn Japanese | ios | 2025-08-11 | Shinobi: Read Japanese Stories | Shinobi: Read & Learn Japanese |
| Learn Japanese | Todaii: Learn Japanese N5-N1 | ios | 2025-03-05 | Todaii: Learn Japanese N5-N1 | Todaii: Learn Japanese - Kanji |
| Learn Japanese | Todaii: Learn Japanese N5-N1 | ios | 2025-03-27 | Todaii: Learn Japanese - Kanji | Todaii: Japanese learning |
| Learn Japanese | Todaii: Learn Japanese N5-N1 | ios | 2025-04-10 | Todaii: Japanese learning | Todaii: Learn Japanese N5-N1 |
| Learn Japanese | Yomu Yomu: Read&Learn Japanese | ios | 2025-10-27 | Yomu Yomu – Read Japanese 日本語 | Yomu Yomu: Read&Learn Japanese |
| Learn Japanese | Yomu Yomu: Read&Learn Japanese | android | 2025-10-29 | Yomu Yomu – Read Japanese 日本語 | Yomu Yomu: Read&Learn Japanese |
| Learn Korean | EPS TOPIK UBT | android | 2025-05-30 | EPS TOPIK Exam Practice | EPS TOPIK Exam Practice UBT |
| Learn Korean | EPS TOPIK UBT | android | 2025-10-23 | EPS TOPIK Exam Practice UBT | EPS TOPIK UBT |
| Learn Korean | Eps Topik UBT Practice 2026 | android | 2025-01-03 | Eps Topik UBT Practice 2024 | Eps Topik UBT Practice 2025 |
| Learn Korean | Eps Topik UBT Practice 2026 | android | 2025-12-15 | Eps Topik UBT Practice 2025 | Eps Topik UBT Practice 2026 |
| Learn Korean | **HeyKorea** [eUp] | android | 2025-09-04 | Learn basic Korean - HeyKorea | Learn Korean, Hangul: HeyKorea |
| Learn Korean | **HeyKorea** [eUp] | ios | 2025-10-16 | Learn basic Korean - HeyKorea | Learn Korean, Hangul: HeyKorea |
| Learn Korean | KOKOA | android | 2025-09-20 | KOKOA - TOPIK & Korean | KOKOA, TOPIK & Korean Learning |
| Learn Korean | Korea Prep: Learn & Test | android | 2025-01-07 | EPS Korea Study | ฝึกสอบเกาหลี EPS-TOPIK |
| Learn Korean | Korea Prep: Learn & Test | android | 2025-02-07 | ฝึกสอบเกาหลี EPS-TOPIK | Korea Prep: Learn & Test |
| Learn Korean | Korean Eps Topik Book 2026 | android | 2025-12-10 | Korean Eps Topik Book 2025 | Korean Eps Topik Book 2026 |
| Learn Korean | Korean Games: Infinite | ios | 2025-07-24 | Infinite Korean | Infinite: Learn Korean |
| Learn Korean | Korean Games: Infinite | android | 2025-08-15 | Infinite Korean | Infinite: Learn Korean |
| Learn Korean | Korean Games: Infinite | ios | 2025-09-11 | Infinite: Learn Korean | Korean Games: Infinite |
| Learn Korean | Korean Games: Infinite | android | 2025-10-04 | Infinite: Learn Korean | Korean Games: Infinite |
| Learn Korean | Korean Reading: TTMIK Stories | android | 2025-07-04 | TTMIK Stories - Learn Korean | TTMIK Stories: Read Korean |
| Learn Korean | Korean Reading: TTMIK Stories | ios | 2025-07-09 | TTMIK Stories - Learn Korean | TTMIK Stories: Read Korean |
| Learn Korean | Korean Reading: TTMIK Stories | ios | 2026-03-17 | TTMIK Stories: Read Korean | TTMIK Stories: Korean Reading |
| Learn Korean | Korean Reading: TTMIK Stories | android | 2026-03-19 | TTMIK Stories: Read Korean | TTMIK Stories: Korean Reading |
| Learn Korean | Korean Reading: TTMIK Stories | ios | 2026-04-01 | TTMIK Stories: Korean Reading | Korean Reading: TTMIK Stories |
| Learn Korean | Korean Reading: TTMIK Stories | android | 2026-04-02 | TTMIK Stories: Korean Reading | Korean Reading: TTMIK Stories |
| Learn Korean | Korean! - Learn Hangul & Speak | ios | 2026-06-05 | Learn Korean! - Hangul | Korean! - Learn Hangul & Speak |
| Learn Korean | Learn Korean - for Beginners | ios | 2026-05-20 | Learn Korean with LENGO | Learn Korean - for Beginners |
| Learn Korean | Learn Korean Alphabet - Hangul | ios | 2025-08-08 | Learn Korean! Fast! - Hangul | Hangul -  Korean Learning App |
| Learn Korean | Learn Korean Alphabet - Hangul | ios | 2026-01-05 | Hangul -  Korean Learning App | HangulTree - Korean Learning |
| Learn Korean | Learn Korean Alphabet - Hangul | ios | 2026-05-28 | HangulTree - Korean Learning | Learn Korean Alphabet - Hangul |
| Learn Korean | Podo Korean – Learn Korean | android | 2025-07-04 | Podo Korean | Podo Korean – Learn Korean |
| Learn Korean | TOPIK Kimchi - Learn Korean | ios | 2025-01-21 | Kimchi - Learn Korean | TOPIK Kimchi - Learn Korean |

### `subtitle` (59 thay đổi)

| Category | App | Platform | Ngày | Trước | Sau |
|---|---|---|---|---|---|
| Learn Chinese | 4English | ios | 2025-01-20 | Vocabulary, Listening, Reading | Daily Words, Listening&Reading |
| Learn Chinese | 4English | ios | 2025-03-03 | Daily Words, Listening&Reading | Grammar Game & IELTS Listening |
| Learn Chinese | 4You: Learn language via video | ios | 2026-05-22 | Master listening & speaking | English, Chinese, Japanese |
| Learn Chinese | LingQ \| Learn Languages | ios | 2025-03-25 | English Spanish French & More | French Japanese korean & More |
| Learn Chinese | LingQ \| Learn Languages | ios | 2025-05-31 | French Japanese korean & More | French Japanese Korean & More |
| Learn Chinese | LingQ \| Learn Languages | ios | 2026-04-15 | French Japanese Korean & More | Learn Spanish, French & More |
| Learn Chinese | LingQ \| Learn Languages | ios | 2026-06-19 | Learn Spanish, French & More | A Better Path to Fluency |
| Learn Chinese | Parroto: Shadowing & Dictation | ios | 2026-01-28 | Dictation & shadowing practice | English Speaking & Listening |
| Learn Chinese | SubTune: Dual Subtitles | ios | 2025-09-21 | Subtitles – Language Learning | Any lang with Double Subtitles |
| Learn Chinese | SubTune: Dual Subtitles | ios | 2025-12-23 | Any lang with Double Subtitles | Translate Subs to Any Language |
| Learn Chinese | SubTune: Dual Subtitles | ios | 2026-01-12 | Translate Subs to Any Language | Translate Subs Words in Videos |
| Learn Chinese | SubTune: Dual Subtitles | ios | 2026-05-15 | Translate Subs Words in Videos | Translate Subtitles, TLDW Quiz |
| Learn Chinese | SubTune: Dual Subtitles | ios | 2026-06-12 | Translate Subtitles, TLDW Quiz | Bilingual subs in browser |
| Learn Chinese | TOI Breaking News App & ePaper | ios | 2026-06-25 | TOI English News App Online | TOI Daily ePaper & Live News |
| Learn Chinese | Tandem | ios | 2026-03-10 | Practice 300+ languages | Learn with native speakers |
| Learn Chinese | Video Translate: Subtitles | ios | 2025-11-19 | Instantly Youtube Translations | AI Video Summary & Captions |
| Learn Chinese | Video Translate: Subtitles | ios | 2026-01-01 | AI Video Summary & Captions | YouTube Transcribe & Captions |
| Learn Chinese | Video Translate: Subtitles | ios | 2026-03-11 | YouTube Transcribe & Captions | Generate Subtitles Transcripts |
| Learn Chinese | Video Translate: Subtitles | ios | 2026-05-13 | Generate Subtitles Transcripts | Summarize Transcripts with AI |
| Learn Japanese | Fun! Hiragana | ios | 2025-09-22 | Kids learn to write Japanese | Learn with cute art & voice |
| Learn Japanese | Japanese Dictionary - Easy | ios | 2025-01-08 |  | Japanese Dictionary |
| Learn Japanese | Japanese Dictionary - Nihongo | ios | 2025-12-10 | Kanji, kana, vocab and grammar | Offline Japanese study tool |
| Learn Japanese | Japanese Dictionary - Nihongo | ios | 2026-07-13 | Offline Japanese study tool | Kanji, kana, vocab and grammar |
| Learn Japanese | Japanese!! Learn Kana & Kanji | ios | 2026-05-08 | Hiragana, Kanji, and Grammar | Hiragana, Katakana & Grammar |
| Learn Japanese | Lancha | ios | 2026-02-18 | Chat, Talk, Stream, and Play | 98% Japanese. Voice Community. |
| Learn Japanese | Lancha | ios | 2026-03-21 | 98% Japanese. Voice Community. | Japanese voice Community |
| Learn Japanese | Langmate | ios | 2025-10-05 | App for Japan lovers | Conversations - Japan & World |
| Learn Japanese | Langmate | ios | 2026-02-11 | Conversations - Japan & World | Meet Japanese locals & fans |
| Learn Japanese | Langmate | ios | 2026-06-17 | Meet Japanese locals & fans | Chat with people in Japan |
| Learn Japanese | Learn Japanese (Beginners) | ios | 2025-04-22 |  | Quick and Easy to Learn |
| Learn Japanese | Learn Japanese (Beginners) | ios | 2026-02-13 | Quick and Easy to Learn | Quick and easy to learn |
| Learn Japanese | **Mazii** [eUp] | ios | 2025-08-14 | Learn Japanese, Kanji, JLPT | Translate Japanese, Kanji |
| Learn Japanese | **Mazii** [eUp] | ios | 2026-03-30 | Translate Japanese, Kanji | Translate Japanese,Kanji,JLPT |
| Learn Japanese | **Mazii** [eUp] | ios | 2026-04-01 | Translate Japanese,Kanji,JLPT | Grammar & Flashcard, JLPT Test |
| Learn Japanese | **Mazii** [eUp] | ios | 2026-04-22 | Grammar & Flashcard, JLPT Test | Grammar & Flashcard, Vocab |
| Learn Japanese | **Mazii** [eUp] | ios | 2026-07-02 | Grammar & Flashcard, Vocab | 1M+ Words, Grammar, JLPT & AI |
| Learn Japanese | **Mazii** [eUp] | ios | 2026-07-13 | 1M+ Words, Grammar, JLPT & AI | Words, Grammar & AI Translator |
| Learn Japanese | Shinobi: Read & Learn Japanese | ios | 2025-03-01 | Learn Japanese with Stories | Japanese Illustrated Stories |
| Learn Japanese | Shinobi: Read & Learn Japanese | ios | 2025-08-11 | Japanese Illustrated Stories | Japanese Story Reader |
| Learn Japanese | Todaii: Learn Japanese N5-N1 | ios | 2025-03-05 | Learn by Reading & Listening | Read & Listen - Japanese Kanji |
| Learn Japanese | Todaii: Learn Japanese N5-N1 | ios | 2025-03-27 | Read & Listen - Japanese Kanji | Learn Japanese fun & effective |
| Learn Japanese | Todaii: Learn Japanese N5-N1 | ios | 2025-04-10 | Learn Japanese fun & effective | Understand Japanese in context |
| Learn Japanese | Todaii: Learn Japanese N5-N1 | ios | 2025-09-09 | Understand Japanese in context | Read Japanese news daily N5-N1 |
| Learn Japanese | Wagotabi: Learn Japanese | ios | 2025-06-30 | RPG Japanese Learning | Immersive Japanese Learning |
| Learn Korean | EPS Topik Practice (UBT, CBT) | ios | 2025-01-08 | Grow Korean language knowledge | Learn Korean & EPS exam tips |
| Learn Korean | **HeyKorea** [eUp] | ios | 2025-03-24 | Learn Korean for beginners! | Hangeul & Korean vocabulary |
| Learn Korean | KOKOA | ios | 2025-10-15 |  | 내 한국어 실력은? 한국선생님 & AI와 함께 해요! |
| Learn Korean | Korean Games: Infinite | ios | 2025-07-24 | Beginner Hangul learning game | Fun Language Flashcard Game |
| Learn Korean | Korean Games: Infinite | ios | 2025-09-11 | Fun Language Flashcard Game | Learn vocabulary the fun way! |
| Learn Korean | Korean Reading: TTMIK Stories | ios | 2026-03-17 | Korean Graded Reading Practice | Real Korean, graded stories |
| Learn Korean | Korean Vocab Hangul Hero | ios | 2025-02-28 | Learn 5000 TOPIK 1, 2 Words | Study & Practice TOPIK Words |
| Learn Korean | Korean! - Learn Hangul & Speak | ios | 2026-06-05 | Read and write Hangul! | Conversation, reading & vocab |
| Learn Korean | Learn Korean (Beginners) | ios | 2025-04-22 |  | Quick and Easy to Learn |
| Learn Korean | Learn Korean (Beginners) | ios | 2026-02-14 | Quick and Easy to Learn | Quick and easy to learn |
| Learn Korean | Learn Korean Alphabet - Hangul | ios | 2025-08-08 | Speak, Read, and Write Korean | Language learning tool |
| Learn Korean | Learn Korean Alphabet - Hangul | ios | 2026-05-28 | Language learning tool | Read & write Korean fast |
| Learn Korean | **Migii TOPIK** [Migii] | ios | 2025-08-12 | Voca, grammar, and mock tests | Vocab, grammar, and mock tests |
| Learn Korean | TOPIK - 한국어능력시험 | ios | 2026-01-20 | Test of Proficiency in Korean | TOPIK Words, Grammar & Quizzes |
| Learn Korean | TOPIK Kimchi - Learn Korean | ios | 2025-01-21 |  | Prepare for TOPIK |

## D. Thay đổi category store (7 thay đổi)

Mã iOS: 6000 Business, 6002 Utilities, 6003 Travel, 6006 Reference, 6007 Productivity, 6012 Lifestyle, 6016 Entertainment, 6017 Education (mã chuẩn App Store). Android dùng tên category.

| Ngày | App | Platform | Trước | Sau |
|---|---|---|---|---|
| 2025-09-24 | Parroto: Shadowing & Dictation | ios | [6002, 6017] | [6000, 6017] |
| 2025-12-26 | SubTune: Dual Subtitles | ios | [6016, 6017] | [6007, 6017] |
| 2026-01-04 | SubTune: Dual Subtitles | ios | [6007, 6017] | [6016, 6017] |
| 2026-03-17 | **Mazii** [eUp] | android | ['education'] | ['books_and_reference'] |
| 2026-03-26 | **Mazii** [eUp] | ios | [6007, 6017] | [6006, 6017] |
| 2026-05-13 | Video Translate: Subtitles | ios | [6002, 6012] | [6002, 6007] |
| 2026-05-28 | Learn Korean Alphabet - Hangul | ios | [6003, 6017] | [6006, 6017] |

## E. Tổng quan thay đổi IAP (iOS) và In-App Events theo app

Snapshot = số dòng `top_in_app_purchase`; Chỉ đổi thứ tự = snapshot không đổi giá/không thêm bớt; Đổi giá = snapshot có ≥1 IAP đổi giá; Vào/ra top = có IAP mới vào hoặc rời danh sách top. Events = số In-App Event khác nhau (theo event_id).

| Category | App | Snapshot IAP | Chỉ đổi thứ tự | Đổi giá | Vào/ra top | Events |
|---|---:|---:|---:|---:|---:|---:|
| Learn Chinese | TOI Breaking News App & ePaper | 325 | 97 | 0 | 228 | 2 |
| Learn Chinese | Tandem | 182 | 121 | 1 | 60 | 62 |
| Learn Chinese | LingQ \| Learn Languages | 158 | 130 | 1 | 28 | 41 |
| Learn Chinese | 4English | 149 | 111 | 7 | 31 | 27 |
| Learn Chinese | Simpler: English learning app | 97 | 51 | 4 | 43 | 0 |
| Learn Chinese | 4You: Learn language via video | 28 | 18 | 5 | 6 | 0 |
| Learn Chinese | Rosetta Stone Classic (2024) | 27 | 20 | 0 | 7 | 5 |
| Learn Chinese | Parroto: Shadowing & Dictation | 19 | 15 | 0 | 4 | 0 |
| Learn Chinese | FluentU | 16 | 10 | 0 | 6 | 0 |
| Learn Chinese | SubTune: Dual Subtitles | 8 | 4 | 1 | 3 | 0 |
| Learn Chinese | Video Translate: Subtitles | 6 | 2 | 3 | 2 | 10 |
| Learn Chinese | Learn American English Podcast | 2 | 0 | 0 | 2 | 0 |
| Learn Japanese | Todaii: Learn Japanese N5-N1 | 229 | 114 | 8 | 111 | 1 |
| Learn Japanese | Langmate | 224 | 215 | 0 | 9 | 0 |
| Learn Japanese | **Mazii** [eUp] | 219 | 130 | 7 | 83 | 10 |
| Learn Japanese | renshuu - Japanese learning | 151 | 141 | 3 | 7 | 0 |
| Learn Japanese | Simeji | 109 | 77 | 0 | 32 | 8 |
| Learn Japanese | Satori Reader | 90 | 90 | 0 | 0 | 0 |
| Learn Japanese | **HeyJapan** [eUp] | 80 | 59 | 15 | 7 | 19 |
| Learn Japanese | MOJisho / MOJi辞書 | 69 | 52 | 2 | 15 | 0 |
| Learn Japanese | Teuida: Learn Languages | 62 | 58 | 0 | 4 | 0 |
| Learn Japanese | Shinobi: Read & Learn Japanese | 60 | 53 | 2 | 7 | 0 |
| Learn Japanese | Lancha | 55 | 55 | 0 | 0 | 0 |
| Learn Japanese | Avocards | 41 | 41 | 0 | 0 | 0 |
| Learn Japanese | Yomiwa - Japanese Dictionary | 18 | 17 | 0 | 1 | 0 |
| Learn Japanese | Learn Japanese (Beginners) | 8 | 2 | 1 | 5 | 0 |
| Learn Japanese | Learn Japanese - Phrasebook | 7 | 3 | 3 | 1 | 0 |
| Learn Japanese | Japanese!! Learn Kana & Kanji | 6 | 3 | 2 | 1 | 0 |
| Learn Japanese | EPS Topik - 고용허가제 | 3 | 0 | 2 | 1 | 0 |
| Learn Japanese | Japanese Dictionary - Nihongo | 2 | 0 | 2 | 0 | 0 |
| Learn Japanese | vietnamese japanese jdict | 2 | 1 | 0 | 1 | 0 |
| Learn Japanese | Write It! Japanese | 2 | 1 | 0 | 1 | 0 |
| Learn Japanese | Jishokun | 2 | 2 | 0 | 0 | 0 |
| Learn Japanese | MARU: Learn Japanese Hiragana | 1 | 0 | 1 | 0 | 0 |
| Learn Japanese | Yomu Yomu: Read&Learn Japanese | 1 | 0 | 1 | 0 | 0 |
| Learn Korean | **HeyKorea** [eUp] | 126 | 106 | 8 | 13 | 18 |
| Learn Korean | Learn Japanese - Drops | 123 | 80 | 0 | 43 | 1 |
| Learn Korean | Korean Reading: TTMIK Stories | 93 | 89 | 0 | 4 | 2 |
| Learn Korean | **Migii TOPIK** [Migii] | 88 | 76 | 4 | 8 | 4 |
| Learn Korean | Learn Korean & Study Hangul | 82 | 53 | 0 | 29 | 2 |
| Learn Korean | Eggbun: Learn Korean Fun | 52 | 46 | 0 | 6 | 0 |
| Learn Korean | Learn Korean (Beginners) | 48 | 42 | 1 | 5 | 0 |
| Learn Korean | FunPik - Learn Korean & TOPIK | 42 | 25 | 5 | 14 | 0 |
| Learn Korean | Tobo: Learn Polish Vocabulary | 30 | 30 | 0 | 0 | 0 |
| Learn Korean | Learn Korean Alphabet - Hangul | 29 | 16 | 12 | 2 | 1 |
| Learn Korean | Learn Japanese For Beginners! | 25 | 24 | 0 | 1 | 0 |
| Learn Korean | Learn Korean for Beginners, A1 | 23 | 19 | 0 | 4 | 0 |
| Learn Korean | Korean! - Learn Hangul & Speak | 15 | 6 | 3 | 7 | 0 |
| Learn Korean | Tobo: Learn Spanish Vocabulary | 13 | 13 | 0 | 0 | 0 |
| Learn Korean | TOPIK - 한국어능력시험 | 10 | 7 | 2 | 1 | 0 |
| Learn Korean | Learn Korean - Phrasebook | 8 | 6 | 1 | 1 | 0 |
| Learn Korean | Mirinae - Learn Korean with AI | 7 | 5 | 0 | 2 | 0 |
| Learn Korean | Korean Words A1-B1 \| 2Shine | 6 | 2 | 2 | 2 | 0 |
| Learn Korean | Tobo: Learn Turkish Vocabulary | 5 | 5 | 0 | 0 | 0 |
| Learn Korean | TOPIK - Learn Korean | 5 | 0 | 5 | 0 | 0 |
| Learn Korean | KOKOA | 4 | 2 | 1 | 2 | 0 |
| Learn Korean | Eps Topik App | 4 | 0 | 2 | 2 | 0 |
| Learn Korean | Korean Games: Infinite | 3 | 2 | 0 | 1 | 0 |
| Learn Korean | TOPIK Kimchi - Learn Korean | 3 | 2 | 0 | 1 | 0 |
| Learn Korean | Edmicro TOPIK | 2 | 0 | 1 | 1 | 0 |
| Learn Korean | Learn Korean - for Beginners | 1 | 0 | 0 | 1 | 0 |
| Learn Korean | HowToStudyKorean | 1 | 1 | 0 | 0 | 0 |

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-update-history-learn-japanese-converted.md]] — Lịch sử cập nhật Learn Japanese
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-update-history-learn-korean-converted.md]] — Lịch sử cập nhật Learn Korean
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-update-history-learn-chinese-converted.md]] — Lịch sử cập nhật Learn Chinese
- [[Data_review_2026/03-Thi-truong/2026-10-08-appstore-version-history-top10-bo-sung-converted.md]] — Version history App Store bổ sung
- [[Data_review_2026/03-Thi-truong/2026-10-08-sensortower-top10-update-timeline-converted.md]] — Top 10 đối thủ + timeline update (bản mới 2025-01 → 2026-09)
- [[reports/yearly/2026-product.md]] — Review Product 2026 — Migii & Thị trường
