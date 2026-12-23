# Sensor Tower — Lịch sử cập nhật: Learn Chinese — đối thủ chính + eUp (SUMMARY)

- **File gốc**: `Data_review_2026/03-Thi-truong/Sensor Tower/update_history (2).csv` (Sensor Tower — App Update History)
- **Ngày convert**: 07/10/2026
- **Phạm vi thời gian**: 2025-01-01 → 2026-07-31 (theo ngày ghi nhận thay đổi). Không có data sau 2026-07-31.
- **Category**: Learn Chinese, Learn Japanese, Learn Korean — **App**: 126 app (sau khi gộp iOS/Android), 176 project_id
- **Platform**: ios 5,724 dòng, android 1,762 dòng
- **Số dòng gốc**: 7,486
- **Loại file**: SUMMARY tổng hợp tự động bằng script `scripts/data_review_2026_sensortower_to_md.py` — số liệu đếm trực tiếp từ data gốc. version_summary được rút gọn ~150 ký tự (ký tự `…` = đã cắt).
- **File tổng quan**: `2026-10-07-sensortower-update-history-converted.md`
- **App trong file này**: top 7 theo downloads toàn kỳ (download_rev.csv) + toàn bộ app eUp/Migii + tối đa 5 app có tên chứa TOPIK/EPS/JLPT/HSK (top N tự giảm từ 8 để file ≤80KB). App khác chỉ có số đếm ở file tổng quan.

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

Xem từng app: (1) timeline version kèm release note rút gọn, (2) bảng giá top IAP iOS mới nhất, (3) các lần đổi giá / IAP vào-ra top, (4) In-App Events. Dùng để đối chiếu nhịp release, chiến lược giá và hoạt động sự kiện của đối thủ với Migii/eUp.

App chính: English Seekho : Speaking App, SpeakX, TOI Breaking News App & ePaper, Tandem, Rosetta Stone Classic (2024), 4English, Simpler: English learning app.

## English Seekho : Speaking App

Downloads toàn kỳ (download_rev): 44,667,502 — Revenue: 0.00 USD. Tên gốc: English Seekho : Speaking App (android)

### Version (26 lần: iOS 0, Android 26)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-07-13 | android | 1.0.08→1.0.11 | 1 | Launching Bolo!! <br><br>Bolo is an English-Speaking app that offers short, engaging videos on daily English tips, vocabulary, grammar, fluency, and… |
| 2025-07-16 | android | 1.0.11→1.0.18 | 1 | Launching English Seekho!!<br><br>English Seekho is an English language learning app that offers short, engaging videos on daily English tips, vocabu… |
| 2025-07-19→2025-07-21 | android | 1.0.02→1.0.15 | 2 | Launching Bolo!! <br><br>Bolo is an English-Speaking app that offers short, engaging videos on daily English tips, vocabulary, grammar, fluency, and… |
| 2025-07-30 | android | 1.0.15→1.0.21 | 1 | (trống) |
| 2025-10-08 | android | 1.0.21→1.0.22 | 1 | (trống) |
| 2025-11-19→2026-02-12 | android | 1.0.22→1.0.28 | 5 | Launching English Seekho!!<br><br>English Seekho is an English language learning app that offers short, engaging videos on daily English tips, vocabu… |
| 2026-04-02→2026-07-23 | android | 1.0.28→1.1.33 | 15 | - We have introduced structured learning journeys to help users learn better |

## SpeakX

Downloads toàn kỳ (download_rev): 17,968,678 — Revenue: 4,887.82 USD. Tên gốc: SpeakX: English Listening App (android); SpeakX: English Speaking App (ios)

### Version (49 lần: iOS 5, Android 44)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-11 | android | 4.3.4→5.0.0 | 1 | What’s New<br><br>Our biggest update yet! Practice English speaking with a completely new, gamified experience:<br><br>🏆 Interactive speaking challen… |
| 2025-01-24→2025-02-27 | android | 5.0.0→5.0.4 | 4 | What’s New<br><br>Practice English speaking with a completely new, gamified experience:<br><br>🏆 Interactive speaking challenges to boost your fluenc… |
| 2025-03-06→2025-03-28 | android | 5.0.4→5.0.7 | 2 | What’s New<br><br>💰 Earn Scratch Cards by completing lessons and win exciting rewards like <br> Cashback 💰 or Coins 🏵️ – the more you learn, the more… |
| 2025-04-08→2025-04-29 | android | 5.0.7→5.1.0 | 3 | What’s New<br><br>🔥 New Streak Feature<br>Keep your streak alive by completing lessons daily!<br><br>🎮 Revamped Game Page<br>Discover new Clips 🎞️ an… |
| 2025-05-07→2025-08-14 | android | 5.1.0→5.2.3 | 9 | <br>We made a few quiet changes — cleaned things up, smoothed things out, and gave the app a little extra polish. Nothing flashy, just the kind of up… |
| 2025-09-04 | android | 5.2.4→5.2.5 | 1 | <br>✨ Smoother practice &amp; progress pages for faster learning.<br>🗣️ Improved “Read With Me” accuracy &amp; audio.<br>🚀 Bug fixes + performance im… |
| 2025-09-10→2025-11-20 | android | 5.2.5→5.3.5 | 8 | <br>✅ Improved English lessons for a better learning experience<br>✨ Smarter AI chat, improved voice recording &amp; more personalized learning.<br>📚… |
| 2025-12-09→2026-03-25 | android | 5.3.5→5.4.5 | 8 | <br>✅ Improved English lessons for a better learning experience<br>✨ Smarter AI chat, improved voice recognition &amp; more personalised learning.<br… |
| 2026-01-26 | ios | N/A→5.4.0 | 1 | (trống) |
| 2026-01-29 | ios | 5.4.0→5.4.1 | 1 | Bug fixes and improvements. |
| 2026-01-30→2026-07-08 | ios | 5.4.1→5.5.3 | 3 | Bug fixes and Improvements. |
| 2026-05-12→2026-07-28 | android | 5.4.6→5.5.5 | 8 | ✅ Improved English lessons for a better learning experience<br>✨ Smarter AI chat, improved voice recognition &amp; more personalised learning.<br>🚀 B… |

### Đổi tên / subtitle / category

| Ngày | Platform | Field | Trước | Sau |
|---|---|---|---|---|
| 2025-02-13 | android | name | speakX: Learn to Speak English | Learn & Speak English : SpeakX |
| 2025-02-24 | android | name | Learn & Speak English : SpeakX | speakX: Learn to Speak English |
| 2025-10-23 | android | name | speakX: Learn to Speak English | SpeakX - English Speaking App |
| 2026-02-27 | android | name | SpeakX - English Speaking App | SpeakX: English Listening App |

## TOI Breaking News App & ePaper

Downloads toàn kỳ (download_rev): 3,966,613 — Revenue: 477,306.56 USD. Tên gốc: TOI Breaking News App & ePaper (android); TOI Breaking News App & ePaper (ios)

### Version (152 lần: iOS 95, Android 57)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-02→2025-01-30 | ios | 14.7.1→15.0.1 | 4 | - Challenge yourself with news headline-themed crosswords and other engaging games - Enjoy an enhanced Live TV experience with the latest update - Cu… |
| 2025-01-03→2025-01-24 | android | 8.5.5.1→8.5.8.1 | 4 | - Revamped TOI+ for subscribers: new layouts, ad-free browsing, premium fonts, and enhanced content sections for a richer news experience<br>- Challe… |
| 2025-02-21→2025-02-25 | android | 8.5.8.1→8.5.9.4 | 2 | - Upgraded TOI+ for subscribers: Ad-free news, eNewspaper, new layouts, premium fonts, and enhanced content.<br>- Champions Trophy latest updates, cr… |
| 2025-02-21 | ios | 15.0.1→15.1.0 | 1 | - Upgraded TOI+ for subscribers: Ad-free news, eNewspaper, new layouts, premium fonts, and enhanced content - Champions Trophy latest updates, cricke… |
| 2025-02-28→2025-03-13 | android | 8.5.9.4→8.6.0.1 | 2 | - Ad-free news – Non-intrusive instant news reading experience with a TOI+ subscription<br>- ePaper – Access the daily newspaper for the latest news… |
| 2025-03-03→2025-03-07 | ios | 15.1.0→15.1.2 | 2 | - Ad-free news – Non-intrusive instant news reading experience with a TOI+ subscription - ePaper – Access the daily newspaper for the latest news upd… |
| 2025-03-26→2026-06-09 | ios | 15.1.2→17.7.3 | 78 | - Ad-free news – Non-intrusive instant news reading experience with a TOI+ subscription - ePaper – Read the daily newspaper for the latest news updat… |
| 2025-04-03→2026-02-21 | android | 8.6.0.1→8.8.0.0 | 32 | - Ad-free news – Non-intrusive instant news reading experience with a TOI+ subscription<br>- ePaper – Read the daily newspaper for the latest news up… |
| 2026-03-03→2026-07-23 | android | 8.8.0.0→8.9.0.3 | 17 | Big update! Your news, smarter:<br>✦ TOI + ET stories, unified in one feed<br>✦ Personalized For You at the heart of the app<br>✦ Breaking News widge… |
| 2026-06-12→2026-07-30 | ios | 17.7.3→18.2.2 | 10 | Introducing Explore: handpicked courses, memberships, and experiences. Learn a new skill, plan your money better, or book your next masterclass. Beyo… |

### Đổi tên / subtitle / category

| Ngày | Platform | Field | Trước | Sau |
|---|---|---|---|---|
| 2025-01-23 | android | name | Times Of India - News Updates | Times of India Daily News App |
| 2025-02-12 | android | name | Times of India Daily News App | TOI Daily English News Cricket |
| 2025-03-11 | android | name | TOI Daily English News Cricket | TOI English News, Daily ePaper |
| 2026-06-03 | android | name | TOI English News, Daily ePaper | TOI English Breaking News App |
| 2026-06-09 | android | name | TOI English Breaking News App | TOI Breaking News App & ePaper |
| 2026-06-25 | ios | name | The Times of India - News App | TOI Breaking News App & ePaper |
| 2026-06-25 | ios | subtitle | TOI English News App Online | TOI Daily ePaper & Live News |

### Top IAP iOS mới nhất (snapshot 2026-07-30, 10 IAP)

TOI+ (Annual) — $29.99 (P1Y); TOI+ & ePaper Plan (Annual) — $49.99 (P1Y); TOI+ (Annual) — $19.99 (P1Y); TOI+ (Annual) — $19.99 (P1Y); TOI+ ePaper - 1 Year — $24.99 (P1Y); toi-yearly — $24.99 (P1Y); Yearly — $29.99 (P1Y); TOI+ (Annual) — $19.99 (P1Y); TOI+ ePaper & ETPrime 1 Year — $39.99 (P1Y); TOI+ ePaper - 1 Year — $24.99 (P1Y)

Snapshot IAP: 325 (chỉ đổi thứ tự: 97, có đổi giá: 0, có vào/ra top: 228).

#### Thay đổi giá / vào-ra top IAP (228 lần; hiển thị 25 lần gần nhất)

| Ngày | Thay đổi |
|---|---|
| 2026-05-31 | Thêm vào top: TOI+ (Annual) $34.99; TOI+ ePaper - 1 Year $24.99 · Rời top: TOI+ ePaper - 1 Year $14.99; TOI+ (Annual) $34.99 |
| 2026-06-07 | Thêm vào top: TOI+ & ePaper - 1 Year $24.99; Yearly $24.99 · Rời top: TOI+ ePaper - 1 Year $24.99; TOI+ ePaper & ETPrime 1 Year $39.99 |
| 2026-06-09 | Thêm vào top: TOI+ ePaper & ETPrime 1 Year $39.99 · Rời top: Yearly $24.99 |
| 2026-06-12 | Thêm vào top: TOI+ ePaper - 1 Year $24.99; Yearly $24.99 · Rời top: TOI+ ePaper & ETPrime 1 Year $39.99; TOI+ & ePaper - 1 Year $24.99 |
| 2026-06-13 | Thêm vào top: TOI+ ePaper & ETPrime 1 Year $39.99 · Rời top: TOI+ (Annual) $34.99 |
| 2026-06-18 | Thêm vào top: TOI+ ePaper - 1 Year $14.99 · Rời top: TOI+ ePaper - 1 Year $24.99 |
| 2026-06-19 | Thêm vào top: TOI+ (Annual) $34.99 · Rời top: TOI+ ePaper - 1 Year $14.99 |
| 2026-06-20 | Thêm vào top: TOI+ ePaper - 1 Year $24.99 · Rời top: TOI+ (Annual) $19.99 |
| 2026-06-22 | Thêm vào top: TOI+ (Annual) $19.99 · Rời top: TOI+ (Annual) $34.99 |
| 2026-06-29 | Thêm vào top: TOI+ ePaper - 1 Year $14.99 · Rời top: TOI+ ePaper - 1 Year $24.99 |
| 2026-06-30 | Thêm vào top: TOI+ ePaper - 1 Year $24.99 · Rời top: Yearly $24.99 |
| 2026-07-02 | Thêm vào top: six-months $19.99 · Rời top: TOI+ ePaper - 1 Year $14.99 |
| 2026-07-04 | Thêm vào top: TOI+ (Annual) $34.99 · Rời top: six-months $19.99 |
| 2026-07-06 | Thêm vào top: TOI+ (Annual) $39.99 · Rời top: TOI+ (Annual) $34.99 |
| 2026-07-08 | Thêm vào top: TOI+ ePaper - 1 Year $14.99 · Rời top: TOI+ (Annual) $39.99 |
| 2026-07-13 | Thêm vào top: TOI+ & ePaper - 1 Year $24.99 · Rời top: TOI+ ePaper - 1 Year $24.99 |
| 2026-07-16 | Thêm vào top: TOI+ ePaper - 1 Year $14.99 · Rời top: TOI+ ePaper - 1 Year $14.99 |
| 2026-07-17 | Thêm vào top: Yearly $29.99 · Rời top: TOI+ ePaper - 1 Year $14.99 |
| 2026-07-19 | Thêm vào top: Two months $6.99 · Rời top: TOI+ & ePaper - 1 Year $24.99 |
| 2026-07-21 | Thêm vào top: TOI+ ePaper - 1 Year $24.99 · Rời top: Yearly $29.99 |
| 2026-07-25 | Thêm vào top: TOI+ (Annual) $14.99 · Rời top: Two months $6.99 |
| 2026-07-26 | Thêm vào top: TOI+ (Annual) $34.99 · Rời top: TOI+ (Annual) $19.99 |
| 2026-07-27 | Thêm vào top: TOI+ (Annual) $19.99 · Rời top: TOI+ (Annual) $14.99 |
| 2026-07-28 | Thêm vào top: Yearly $29.99; Two months $6.99 · Rời top: TOI+ (Annual) $19.99; TOI+ (Annual) $34.99 |
| 2026-07-29 | Thêm vào top: TOI+ (Annual) $19.99 · Rời top: Two months $6.99 |

### In-App Events iOS (2 event)

| Bắt đầu | Kết thúc | Loại | Tên | Subtitle |
|---|---|---|---|---|
| 2025-03-28 | 2025-04-28 | SPECIAL EVENT | Exclusive IPL News on TOI | Times of India: IPL 2025 Live Scores and News |
| 2025-04-03 | 2025-05-04 | CHALLENGE | Fun Puzzles and Games on TOI | Play Location Guesser, Crossword, Sudoku & more. |

## Tandem

Downloads toàn kỳ (download_rev): 2,596,488 — Revenue: 2,986,941.21 USD. Tên gốc: Tandem: Language exchange (android); Tandem: Practice Languages (ios)

### Version (101 lần: iOS 59, Android 42)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-06→2025-01-29 | ios | 6.48.0→6.53.0 | 7 | Thank you for downloading Tandem, a place to connect to native speakers worldwide and practice the language you are learning. Some cheeky bugs were t… |
| 2025-01-07→2025-02-21 | android | 5.45.0→5.52.1 | 6 | Bye bye bugs! We have hunted down some bugs in this version to make it even better for you to easily connect with native speakers. Update to the late… |
| 2025-02-13 | ios | 6.53.0→6.54.0 | 1 | Bye bye bugs! We have hunted down some bugs in this version to make it even better for you to easily connect with native speakers. Update to the late… |
| 2025-02-27→2025-07-23 | android | 5.52.1→5.63.0 | 11 | A better Tandem, just for you! This update brings a more seamless and reliable experience, so you can focus on what really matters—connecting with na… |
| 2025-03-01→2025-03-12 | ios | 6.54.0→6.56.0 | 2 | A better Tandem, just for you! This update brings a more seamless and reliable experience, so you can focus on what really matters—connecting with na… |
| 2025-04-18→2025-05-01 | ios | 6.56.0→6.58.0 | 2 | Bugs? Not on our watch! We’ve made some behind-the-scenes improvements to keep everything running smoothly. Keep your conversations flowing and your… |
| 2025-05-09→2025-07-24 | ios | 6.58.0→6.61.0 | 3 | Small tweaks, big improvements! We've fine-tuned Tandem to make your language learning experience even smoother. A few pesky bugs tried to get in the… |
| 2025-09-01→2026-07-30 | android | 5.63.0→6.32.0 | 25 | New on Tandem: our next-gen chat experience. <br><br>We’ve integrated a whole bunch of AI features to help improve you and your language partner’s co… |
| 2025-09-25→2025-11-10 | ios | 6.61.0→7.0.6 | 7 | New on Tandem: our next-gen chat experience. We’ve integrated a whole bunch of AI features to help improve you and your language partner’s conversati… |
| 2025-11-26 | ios | 7.0.6→7.1.0 | 1 | Nobody likes bugs, so we've squashed a few in this release to make your language learning run more smoothly! Most changes happened below the surface,… |
| 2025-11-28→2025-12-03 | ios | 7.1.0→7.2.0 | 2 | Bye bye bugs! We have hunted down some bugs in this version to make it even better for you to easily connect with native speakers. Update to the late… |
| 2025-12-10 | ios | 7.2.0→7.2.1 | 1 | Small tweaks, big improvements! We've fine-tuned Tandem to make your language learning experience even smoother. A few pesky bugs tried to get in the… |
| 2025-12-14→2026-01-09 | ios | 7.2.1→7.4.0 | 2 | Nobody likes bugs, so we've squashed a few in this release to make your language learning run more smoothly! Most changes happened below the surface,… |
| 2026-01-18 | ios | 7.4.0→7.5.0 | 1 | Thank you for downloading Tandem, a place to connect to native speakers worldwide and practice the language you are learning. Some cheeky bugs were t… |
| 2026-01-24 | ios | 7.5.0→7.6.0 | 1 | A better Tandem, just for you! This update brings a more seamless and reliable experience, so you can focus on what really matters—connecting with na… |
| 2026-01-28 | ios | 7.6.0→7.6.1 | 1 | Bye bye bugs! We have hunted down some bugs in this version to make it even better for you to easily connect with native speakers. Update to the late… |
| 2026-02-04 | ios | 7.6.1→7.7.0 | 1 | A better Tandem, just for you! This update brings a more seamless and reliable experience, so you can focus on what really matters—connecting with na… |
| 2026-02-14 | ios | 7.7.0→7.8.0 | 1 | Nobody likes bugs, so we've squashed a few in this release to make your language learning run more smoothly! Most changes happened below the surface,… |
| 2026-02-21 | ios | 7.8.0→7.9.0 | 1 | Bugs? Not on our watch! We've made some behind-the-scenes improvements to keep everything running smoothly. Keep your conversations flowing and your… |
| 2026-03-10 | ios | 7.9.0→7.10.0 | 1 | Bye bye bugs! We have hunted down some bugs in this version to make it even better for you to easily connect with native speakers. Update to the late… |
| 2026-03-14 | ios | 7.10.0→7.11.0 | 1 | Bugs? Not on our watch! We've made some behind-the-scenes improvements to keep everything running smoothly. Keep your conversations flowing and your… |
| 2026-03-18 | ios | 7.11.0→7.12.0 | 1 | Thank you for downloading Tandem, a place to connect to native speakers worldwide and practice the language you are learning. Some cheeky bugs were t… |
| 2026-03-25→2026-04-10 | ios | 7.12.0→7.14.0 | 2 | Bugs? Not on our watch! We've made some behind-the-scenes improvements to keep everything running smoothly. Keep your conversations flowing and your… |
| 2026-04-17 | ios | 7.14.0→7.15.0 | 1 | Bye bye bugs! We have hunted down some bugs in this version to make it even better for you to easily connect with native speakers. Update to the late… |
| 2026-04-23→2026-04-27 | ios | 7.15.0→7.16.1 | 2 | Small tweaks, big improvements! We've fine-tuned Tandem to make your language learning experience even smoother. A few pesky bugs tried to get in the… |
| 2026-04-29 | ios | 7.16.1→7.16.2 | 1 | Bugs? Not on our watch! We've made some behind-the-scenes improvements to keep everything running smoothly. Keep your conversations flowing and your… |
| 2026-05-07→2026-05-12 | ios | 7.16.2→7.17.1 | 2 | A better Tandem, just for you! This update brings a more seamless and reliable experience, so you can focus on what really matters—connecting with na… |
| 2026-05-26 | ios | 7.17.1→7.18.0 | 1 | Bugs? Not on our watch! We've made some behind-the-scenes improvements to keep everything running smoothly. Keep your conversations flowing and your… |
| 2026-06-02 | ios | 7.18.0→7.18.1 | 1 | A better Tandem, just for you! This update brings a more seamless and reliable experience, so you can focus on what really matters—connecting with na… |
| 2026-06-08 | ios | 7.18.1→7.19.0 | 1 | Nobody likes bugs, so we've squashed a few in this release to make your language learning run more smoothly! Most changes happened below the surface,… |
| 2026-06-09 | ios | 7.19.0→7.19.1 | 1 | A better Tandem, just for you! This update brings a more seamless and reliable experience, so you can focus on what really matters—connecting with na… |
| 2026-06-12 | ios | 7.19.1→7.19.2 | 1 | Thank you for downloading Tandem, a place to connect to native speakers worldwide and practice the language you are learning. Some cheeky bugs were t… |
| 2026-06-16 | ios | 7.19.2→7.20.0 | 1 | Bugs? Not on our watch! We've made some behind-the-scenes improvements to keep everything running smoothly. Keep your conversations flowing and your… |
| 2026-06-19→2026-06-24 | ios | 7.20.0→7.20.2 | 2 | Thank you for downloading Tandem, a place to connect to native speakers worldwide and practice the language you are learning. Some cheeky bugs were t… |
| 2026-06-25 | ios | 7.20.2→7.20.3 | 1 | A better Tandem, just for you! This update brings a more seamless and reliable experience, so you can focus on what really matters—connecting with na… |
| 2026-07-01 | ios | 7.20.3→7.20.4 | 1 | Bugs? Not on our watch! We've made some behind-the-scenes improvements to keep everything running smoothly. Keep your conversations flowing and your… |
| 2026-07-09→2026-07-21 | ios | 7.20.4→7.22.0 | 2 | A better Tandem, just for you! This update brings a more seamless and reliable experience, so you can focus on what really matters—connecting with na… |
| 2026-07-22 | ios | 7.22.0→7.22.1 | 1 | Nobody likes bugs, so we've squashed a few in this release to make your language learning run more smoothly! Most changes happened below the surface,… |
| 2026-07-30 | ios | 7.22.1→7.22.2 | 1 | A better Tandem, just for you! This update brings a more seamless and reliable experience, so you can focus on what really matters—connecting with na… |

### Đổi tên / subtitle / category

| Ngày | Platform | Field | Trước | Sau |
|---|---|---|---|---|
| 2026-03-10 | ios | name | Tandem: Conversation exchange | Tandem: Practice Languages |
| 2026-03-10 | ios | subtitle | Practice 300+ languages | Learn with native speakers |

### Top IAP iOS mới nhất (snapshot 2026-07-23, 10 IAP)

Tandem Pro (Annual) — $69.90 (P1Y); Tandem Pro (Monthly) — $14.99 (P1M); Tandem Pro (Monthly) — $14.99 (P1M); Tandem Pro (Quarterly) — $26.90 (P3M); Tandem Pro (Quarterly) — $26.90 (P3M); Tandem Pro Intro - 12 months — $39.99 (P1Y); Tandem Pro (Annual) — $69.99 (P1Y); Tandem Pro Intro - 12 months — $80.00 (P1Y); Tandem Pro (Annual) — $69.90 (P1Y); Tandem Pro Plus - 12 months — $64.99 (P1Y)

Snapshot IAP: 182 (chỉ đổi thứ tự: 121, có đổi giá: 1, có vào/ra top: 60).

#### Thay đổi giá / vào-ra top IAP (61 lần; hiển thị 25 lần gần nhất)

| Ngày | Thay đổi |
|---|---|
| 2025-10-29 | Thêm vào top: Tandem Pro (Annual) $38.99 · Rời top: Tandem Pro (Annual) $69.90 |
| 2025-10-30 | Thêm vào top: Tandem Pro Plus - 1 month $14.99 · Rời top: Tandem Pro (Annual) $38.99 |
| 2025-10-31 | Thêm vào top: Tandem Pro (Annual) $38.99 · Rời top: Tandem Pro Plus - 1 month $14.99 |
| 2025-11-01 | Thêm vào top: Tandem Pro Plus - 1 month $14.99 · Rời top: Tandem Pro (Annual) $38.99 |
| 2025-11-03 | Thêm vào top: Tandem Pro (Annual) $69.90 · Rời top: Tandem Pro Plus - 1 month $14.99 |
| 2025-11-07 | Thêm vào top: Tandem Pro (Annual) $38.99 · Rời top: Tandem Pro (Annual) $69.90 |
| 2025-11-08 | Thêm vào top: Tandem Pro (Annual) $69.90 · Rời top: Tandem Pro (Annual) $38.99 |
| 2025-11-09 | Thêm vào top: Tandem Pro (Annual) $38.99 · Rời top: Tandem Pro (Annual) $69.90 |
| 2025-11-10 | Thêm vào top: Tandem Pro (Annual) $69.90 · Rời top: Tandem Pro (Annual) $38.99 |
| 2025-11-11 | Thêm vào top: Tandem Pro (Annual) $38.99 · Rời top: Tandem Pro (Annual) $69.90 |
| 2025-11-12 | Thêm vào top: Tandem Pro (Annual) $69.90 · Rời top: Tandem Pro (Annual) $38.99 |
| 2025-11-16 | Thêm vào top: Tandem Pro (Annual) $38.99 · Rời top: Tandem Pro (Annual) $69.90 |
| 2025-11-17 | Thêm vào top: Tandem Pro (Annual) $69.90 · Rời top: Tandem Pro (Annual) $38.99 |
| 2025-11-25 | Thêm vào top: Tandem Pro (Annual) $38.99 · Rời top: Tandem Pro (Annual) $69.90 |
| 2025-12-08 | Thêm vào top: Tandem Pro (Annual) $69.90 · Rời top: Tandem Pro (Annual) $38.99 |
| 2025-12-15 | Thêm vào top: Tandem Pro (Annual) $38.99 · Rời top: Tandem Pro (Annual) $69.90 |
| 2025-12-18 | Thêm vào top: Tandem Pro (Annual) $69.90 · Rời top: Tandem Pro (Annual) $38.99 |
| 2025-12-24 | Thêm vào top: Tandem Pro (Annual) $38.99 · Rời top: Tandem Pro (Annual) $69.90 |
| 2025-12-25 | Thêm vào top: Tandem Pro (Annual) $69.90 · Rời top: Tandem Pro (Annual) $38.99 |
| 2025-12-28 | Thêm vào top: Tandem Pro (Annual) $38.99 · Rời top: Tandem Pro (Annual) $69.90 |
| 2026-01-02 | Thêm vào top: Tandem Pro (Annual) $69.90 · Rời top: Tandem Pro (Annual) $38.99 |
| 2026-05-01 | Thêm vào top: Tandem Pro (Annual) $38.99 · Rời top: Tandem Pro (Annual) $69.90 |
| 2026-05-08 | Thêm vào top: Tandem Pro (Annual) $69.90 · Rời top: Tandem Pro (Annual) $38.99 |
| 2026-07-08 | Thêm vào top: Tandem Pro Special (Annual) $25.99; Tandem Pro Intro - Unlimited $124.99; Tandem Pro Intro - Unlimited $179.99; Tandem Pro Sales Intro (Annual) $54.99; Tandem Pro Sales (Annual) $64.99; Tandem Pro (Annual) $64.99; Certificate - English C1 $1.99; Certificate - English B2 $1.99; Certificate - English A2 $1.99 · Rời top: Tandem Pro (Annual) $69.90; Tandem Pro (Monthly) $14.99; Tandem P… |
| 2026-07-09 | Thêm vào top: Tandem Pro (Annual) $69.90; Tandem Pro (Monthly) $14.99; Tandem Pro (Monthly) $14.99; Tandem Pro (Quarterly) $26.90; Tandem Pro (Quarterly) $26.90; Tandem Pro Intro - 12 months $39.99; Tandem Pro (Annual) $69.99; Tandem Pro Intro - 12 months $80.00; Tandem Pro Plus - 12 months $64.99 · Rời top: Tandem Pro Special (Annual) $25.99; Tandem Pro Intro - Unlimited $124.99; Tandem Pro Intr… |

### In-App Events iOS (62 event)

| Bắt đầu | Kết thúc | Loại | Tên | Subtitle |
|---|---|---|---|---|
| 2024-12-29 | 2025-01-05 | SPECIAL EVENT | New Year, New Language | Master a language with Tandem in 2025 |
| 2025-01-05 | 2025-01-12 | SPECIAL EVENT | Coffee + Language Exchange? | Find local language partners to practice with |
| 2025-01-12 | 2025-01-19 | SPECIAL EVENT | Discover Tandem’s Rewrite Tool | Use AI to rewrite your messages on Tandem |
| 2025-01-19 | 2025-01-26 | SPECIAL EVENT | International Day of Education | Celebrate International Education Day on Tandem |
| 2025-01-28 | 2025-02-06 | SPECIAL EVENT | Lunar New Year Celebration | Tandem’s spinning wheel awaits! |
| 2025-02-02 | 2025-02-09 | SPECIAL EVENT | Discover Tandem’s Inspire Tool | Struggling to start the chat? Let AI inspire you |
| 2025-02-09 | 2025-02-16 | SPECIAL EVENT | Highlight Your Profile | Get more visibility by highlighting your profile. |
| 2025-02-23 | 2025-03-02 | SPECIAL EVENT | Practice in Video Calls | Connect and learn through your camera phone! |
| 2025-03-02 | 2025-03-09 | SPECIAL EVENT | It’s Brazilian Carnival time! | Feel the rhythm of samba on Tandem |
| 2025-03-09 | 2025-03-16 | SPECIAL EVENT | Enjoy Private Parties | Host Language Parties with just your friends |
| 2025-03-16 | 2025-03-23 | SPECIAL EVENT | World Poetry Day | Celebrate the power of poetry on Tandem |
| 2025-03-23 | 2025-03-30 | SPECIAL EVENT | Meet New Friends — Globally | Chat and practice languages on Tandem. |
| 2025-03-30 | 2025-04-06 | SPECIAL EVENT | Cherry Blossom Season | Usher in the iconic season in Japan |
| 2025-04-19 | 2025-04-27 | SPECIAL EVENT | International Language Days | Celebrate Chinese, English and Spanish Days |
| 2025-04-27 | 2025-05-04 | SPECIAL EVENT | Explore the world on Tandem | Find language partners all around the world |
| 2025-05-04 | 2025-05-11 | SPECIAL EVENT | Correct your friends | Use the correction feature to help others learn |
| 2025-05-11 | 2025-05-18 | SPECIAL EVENT | All about Cannes! | Come together to celebrate global cinema. |
| 2025-06-02 | 2025-06-08 | SPECIAL EVENT | World Oceans Day | Let’s protect our oceans. |
| 2025-06-15 | 2025-06-22 | SPECIAL EVENT | World Refugee Day | Help raise awareness for refugees. |
| 2025-06-29 | 2025-07-06 | SPECIAL EVENT | Bali Arts Festival | Discover Balinese culture and traditions |
| 2025-07-06 | 2025-07-13 | SPECIAL EVENT | Grammar? Check. | Use Tandem’s Grammar Check tool |
| 2025-07-13 | 2025-07-20 | SPECIAL EVENT | World Youth Skills Day | Celebrate with young people on Tandem |
| 2025-07-20 | 2025-07-27 | SPECIAL EVENT | Discover Tandem’s Rewrite Tool | Use AI to rewrite your messages on Tandem |
| 2025-07-27 | 2025-08-03 | SPECIAL EVENT | International Friendship Day | Celebrate friendship without borders |
| 2025-08-03 | 2025-08-10 | SPECIAL EVENT | Indigenous Peoples’ Day | Learn the history of indigenous peoples on Tandem |
| 2025-08-10 | 2025-08-17 | SPECIAL EVENT | Celebrate Obon Festival | Honour ancestors in Language Parties |
| 2025-08-17 | 2025-08-24 | SPECIAL EVENT | World Humanitarian Day | Connect nearby for humanitarian awareness |
| 2025-08-24 | 2025-08-31 | SPECIAL EVENT | Notting Hill Carnival | Celebrate Caribbean culture with locals on Tandem |
| 2025-09-06 | 2025-09-14 | NEW SEASON | The teacher said WHAT?! | Get insider tips from real teachers on Tandem |
| 2025-09-07 | 2025-09-14 | SPECIAL EVENT | Ethiopian New Year | Inspire hope and renewal on Tandem |
| 2025-09-14 | 2025-09-21 | SPECIAL EVENT | It’s Book Festival week! | Share in the joy of print, pages, and publishing |
| 2025-09-21 | 2025-09-28 | SPECIAL EVENT | Sign Languages Day | Celebrating visual language diversity worldwide |
| 2025-09-28 | 2025-10-05 | SPECIAL EVENT | International Translation Day | Celebrating translators and bridging cultures |
| 2025-10-05 | 2025-10-12 | SPECIAL EVENT | World Mental Health Day | Support mental wellbeing in our global community |
| 2025-10-12 | 2025-10-19 | SPECIAL EVENT | World Food Day | Fighting hunger through global connections |
| 2025-10-19 | 2025-10-26 | SPECIAL EVENT | United Nations Day | Celebrate global unity and cooperation on Tandem |
| 2025-10-26 | 2025-11-02 | SPECIAL EVENT | Audiovisual Heritage Day | Share your culture through video calls |
| 2025-11-02 | 2025-11-09 | SPECIAL EVENT | Japanese Culture Day | Celebrate Japanese arts and traditions on Tandem |
| 2025-11-09 | 2025-11-16 | SPECIAL EVENT | World Kindness Day | Spreading compassion across Tandem |
| 2025-11-16 | 2025-11-23 | SPECIAL EVENT | International Students' Day | Connecting learners across borders |
| 2025-11-23 | 2025-11-30 | SPECIAL EVENT | Labor Thanksgiving Day | Celebrating hard work around the world |
| 2025-11-23 | 2025-11-30 | SPECIAL EVENT | Spin into Black Friday! | Unlock the wheel’s mysteries this season! |
| 2025-11-30 | 2025-12-07 | SPECIAL EVENT | Saint Nicholas Day | Learn about European winter traditions |
| 2025-12-07 | 2025-12-14 | SPECIAL EVENT | International Mountain Day | Peaks that shape cultures |
| 2025-12-14 | 2025-12-21 | SPECIAL EVENT | World Arabic Language Day | Celebrate the global influence of Arabic |
| 2025-12-21 | 2025-12-28 | SPECIAL EVENT | Detty December | Africa's festival season is here! |
| 2025-12-28 | 2026-01-04 | SPECIAL EVENT | It’s time for 2026! | New year, new conversations on Tandem |
| 2026-01-04 | 2026-01-11 | SPECIAL EVENT | Three Kings' Day | Celebrate Epiphany on Tandem |
| 2026-01-11 | 2026-01-18 | SPECIAL EVENT | World Logic Day | Explore how logic shapes language |
| 2026-01-18 | 2026-01-25 | SPECIAL EVENT | Endangered Writing Day | Discover the world’s rare scripts |
| 2026-02-04 | 2026-02-08 | SPECIAL EVENT | World Read Aloud Day | Share your voice on Tandem |
| 2026-02-08 | 2026-02-15 | SPECIAL EVENT | World Radio Day | Tune in to voices worldwide |
| 2026-02-14 | 2026-02-21 | SPECIAL EVENT | Lunar New Year Celebration | Tandem’s spinning wheel awaits! |
| 2026-02-22 | 2026-03-01 | SPECIAL EVENT | Kalevala Day | Explore Finnish myths on Tandem |
| 2026-03-01 | 2026-03-08 | SPECIAL EVENT | Hinamatsuri Festival | Discover Japan’s doll festival on Tandem |
| 2026-03-08 | 2026-03-15 | SPECIAL EVENT | Digital learning, real talk | Learn languages online & practice with real people |
| 2026-03-22 | 2026-04-05 | SPECIAL EVENT | Come join our party? | Celebrate parties in every language on Tandem |
| 2026-04-05 | 2026-04-19 | SPECIAL EVENT | Learn to speak in signs | Explore languages beyond speech on Tandem |
| 2026-04-18 | 2026-04-26 | SPECIAL EVENT | International Language Days | Celebrate Chinese, English and Spanish Days |
| 2026-04-26 | 2026-05-02 | SPECIAL EVENT | From tones to characters | Explore Chinese languages on Tandem |
| 2026-06-18 | 2026-07-19 | MAJOR UPDATE | The summer of football begins! | Enter the Fanzone and connect with fans worldwide. |
| 2026-07-03 | 2026-07-19 | MAJOR UPDATE | The summer of football begins! | Enter the Fanzone, connect with fans worldwide. |

## Rosetta Stone Classic (2024)

Downloads toàn kỳ (download_rev): 1,271,792 — Revenue: 6,678,500.04 USD. Tên gốc: Rosetta Stone Classic (2024) (android); Rosetta Stone Classic (2024) (ios)

### Version (30 lần: iOS 15, Android 15)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-07→2026-03-17 | android | 8.29.0→9.0.1 | 13 | • Includes various fixes and enhancements to improve your experience with Rosetta Stone. |
| 2025-01-24 | ios | 8.38.0→8.39.0 | 1 | We've updated the app store screenshots to give you a clearer view of the app's features and experience. |
| 2025-02-24→2025-08-06 | ios | 8.39.0→8.43.0 | 6 | • Includes various fixes and enhancements to improve your experience with Rosetta Stone. |
| 2025-11-10→2026-07-28 | ios | 8.43.0→9.2.1 | 8 | Includes various fixes and enhancements to improve your experience with Rosetta Stone. |
| 2026-04-23 | android | 9.0.1→9.1.1 | 1 | • App icon update |
| 2026-05-28 | android | 9.1.1→9.2.0 | 1 | • Includes various fixes and enhancements to improve your experience with Rosetta Stone.<br>• SSO conditional access support<br>• Edge-to-edge layout… |

### Đổi tên / subtitle / category

| Ngày | Platform | Field | Trước | Sau |
|---|---|---|---|---|
| 2025-11-21 | android | name | Rosetta Stone: Learn, Practice | Rosetta Stone: Learn Languages |
| 2026-05-05 | ios | name | Rosetta Stone: Learn Languages | Rosetta Stone Classic (2024) |
| 2026-05-06 | android | name | Rosetta Stone: Learn Languages | Rosetta Stone Classic (2024) |

### Top IAP iOS mới nhất (snapshot 2026-06-25, 9 IAP)

Unlimited Languages - 1 Year — $109.99 (P1Y); Spanish (Lat. Am.) – 3 Months — $44.99 (P3M); Unlimited Languages - 1 Year — $109.99 (P1Y); Spanish 12 Months Access — $109.99 (P1Y); English (American) – 3 Months — $44.99 (P3M); Spanish (Lat. Am.) – 3 Months — $54.99 (P3M); French – 3 Months — $44.99 (P3M); Spanish (Lat. Am.) – 12 Months — $119.99 (P1Y); Spanish (Latin America) (5 Levels) — $199.99

Snapshot IAP: 27 (chỉ đổi thứ tự: 20, có đổi giá: 0, có vào/ra top: 7).

#### Thay đổi giá / vào-ra top IAP (7 lần)

| Ngày | Thay đổi |
|---|---|
| 2025-10-15 | Thêm vào top: Japanese - 12 Months $167.99; Japanese - 3 Months $47.99; Japanese Lifetime $99.00; Chinese (Mandarin) Lifetime $99.00; Chinese (Mandarin) - 12 Months $167.99; Chinese (Mandarin) - 3 Months $47.99; Japanese Lifetime $99.00; Korean Lifetime $99.00; Korean - 12 Months $167.99; Korean - 3 Months $47.99 · Rời top: Unlimited Languages - 1 Year $109.99; Spanish (Lat. Am.) – 3 Months $44.9… |
| 2025-10-16 | Thêm vào top: Unlimited Languages - 1 Year $109.99; Spanish (Lat. Am.) – 3 Months $44.99; Unlimited Languages - 1 Year $109.99; Unlimited Languages - Lifetime $199.99; Spanish 12 Months Access $109.99; Spanish (Lat. Am.) – 3 Months $54.99; English (American) – 3 Months $44.99; French – 3 Months $44.99; Spanish (Lat. Am.) – 12 Months $119.99; Spanish (Latin America) (5 Levels) $199.99 · Rời top: J… |
| 2026-04-10 | Thêm vào top: Italian – 3 Months $44.99 · Rời top: Spanish (Latin America) (5 Levels) $199.99 |
| 2026-04-17 | Thêm vào top: Spanish (Latin America) (5 Levels) $199.99 · Rời top: Italian – 3 Months $44.99 |
| 2026-05-05 | Rời top: Unlimited Languages - Lifetime $199.99 |
| 2026-06-01 | Thêm vào top: Japanese - 12 Months $167.99; Japanese - 3 Months $47.99; Japanese Lifetime $99.00; Chinese (Mandarin) Lifetime $99.00; Chinese (Mandarin) - 12 Months $167.99; Chinese (Mandarin) - 3 Months $47.99; Japanese Lifetime $99.00; Korean Lifetime $99.00; Korean - 12 Months $167.99; Korean - 3 Months $47.99 · Rời top: Unlimited Languages - 1 Year $109.99; Spanish (Lat. Am.) – 3 Months $44.9… |
| 2026-06-03 | Thêm vào top: Unlimited Languages - 1 Year $109.99; Spanish (Lat. Am.) – 3 Months $44.99; Unlimited Languages - 1 Year $109.99; Spanish 12 Months Access $109.99; English (American) – 3 Months $44.99; Spanish (Lat. Am.) – 3 Months $54.99; French – 3 Months $44.99; Spanish (Lat. Am.) – 12 Months $119.99; Spanish (Latin America) (5 Levels) $199.99 · Rời top: Japanese - 12 Months $167.99; Japanese -… |

### In-App Events iOS (5 event)

| Bắt đầu | Kết thúc | Loại | Tên | Subtitle |
|---|---|---|---|---|
| 2025-02-12 | 2025-03-15 | CHALLENGE | Perfect Your Pronunciation | Start sounding like a local in no time. |
| 2025-04-01 | 2025-05-01 | MAJOR UPDATE | Try a Live Lesson! | Learn the language and the culture. |
| 2025-04-15 | 2025-05-16 | CHALLENGE | Get immersed in a new language | It’s the fastest, most effective way to learn. |
| 2025-05-01 | 2025-06-01 | CHALLENGE | Use your downtime to learn! | Squeeze in a 5-minute, immersive lesson. |
| 2025-06-25 | 2025-07-26 | CHALLENGE | Essential vacation phrases | Say hello, order food, and get around confidently. |

## 4English

Downloads toàn kỳ (download_rev): 1,005,960 — Revenue: 122,845.17 USD. Tên gốc: 4English - Learn English (ios); 4English - Learn English Daily (android)

### Version (115 lần: iOS 56, Android 59)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-13 | android | 9.6.10→9.6.11 | 1 | **Version 9.6.11**<br>- Fixbug Android 14<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-01-17→2025-08-12 | ios | 9.6.11→9.6.29 | 16 | Bug fixes and performance improvements. |
| 2025-02-12 | android | 9.6.11→9.6.12 | 1 | **Version 9.6.12**<br>- Fixbug Android 14<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-02-19 | android | 9.6.12→9.6.15 | 1 | **Version 9.6.15**<br>- Fixbug Android 14<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-02-21 | android | 9.6.15→9.6.16 | 1 | **Version 9.6.16**<br>- Fixbug Android 14<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-02-25 | android | 9.6.16→9.6.17 | 1 | **Version 9.6.17**<br>- Fixbug Android 14<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-03-17 | android | 9.6.17→9.6.19 | 1 | **Version 9.6.19**<br>- Fixbug Android 14<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-04-04 | android | 9.6.19→9.6.20 | 1 | **Version 9.6.20**<br>- Fixbug Android 14<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-04-12 | android | 9.6.20→9.6.21 | 1 | **Version 9.6.21**<br>- Fixbug Android 14<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-05-08 | android | 9.6.21→9.6.22 | 1 | **Version 9.6.22**<br>- Fixbug Android 14<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-06-04 | android | 9.6.22→9.6.23 | 1 | **Version 9.6.23**<br>- Fixbug Android 14<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-06-24 | android | 9.6.23→9.6.24 | 1 | **Version 9.6.24**<br>- Fixbug Android 14<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-07-09 | android | 9.6.24→9.6.25 | 1 | **Version 9.6.25**<br>- Fixbug Android 14<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-07-24 | android | 9.6.25→9.6.26 | 1 | **Version 9.6.26**<br>- Fixbug Android 14<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-07-25 | android | 9.6.26→9.6.27 | 1 | **Version 9.6.27**<br>- Fixbug Android 14<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-08-06 | android | 9.6.27→9.6.28 | 1 | **Version 9.6.28**<br>- Fixbug Android 15<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-08-10 | android | 9.6.28→9.6.29 | 1 | **Version 9.6.29**<br>- Fixbug Android 15<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-08-11 | android | 9.6.29→9.6.31 | 1 | **Version 9.6.31**<br>- Sữa lỗi Android 15<br>- Video truyện Chêm<br>- Chia sẻ bộ từ cá nhân<br>- Sửa lỗi video<br>- Ôn luyện từ bằng Spaced Repetiti… |
| 2025-08-26 | android | 9.6.31→9.6.32 | 1 | **Version 9.6.32**<br>- Fixbug Android 15<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced Repetition<br>**Version 2.4.5**<br>- Fixbug login… |
| 2025-10-07 | ios | 9.6.29→9.6.30 | 1 | Fixed minor bugs and improved performance. |
| 2025-10-15 | android | 9.6.32→9.6.35 | 1 | (trống) |
| 2025-10-15 | ios | 9.6.30→9.6.31 | 1 | Improved responsive home screen for a better user experience |
| 2025-10-30 | android | 9.6.35→9.6.37 | 1 | **Version 9.6.36**<br>- Fixbug Youtube video<br>**Version 9.6.32**<br>- Fixbug Android 15<br>- Share vocab pack<br>- Fix bug play video<br>- Spaced R… |
| 2025-10-31 | ios | 9.6.31→9.6.32 | 1 | Improved app performance for a smoother experience. |
| 2025-11-17 | android | 9.6.37→9.6.38 | 1 | **Version 9.6.38**<br>- Refresh paywall screen for better experience |
| 2025-11-17 | ios | 9.6.32→9.6.33 | 1 | Updated the payment screen interface for a smoother and more seamless experience. |
| 2025-11-19 | ios | 9.6.33→9.6.34 | 1 | Fix some small bug |
| 2025-11-21 | ios | 9.6.34→9.6.35 | 1 | Fix some issues |
| 2025-11-26→2025-11-29 | android | 9.6.38→9.6.51 | 2 | (trống) |
| 2025-11-26 | ios | 9.6.35→9.6.36 | 1 | Fix payment error |
| 2025-11-30 | android | 9.6.51→9.6.52 | 1 | **Version 9.6.38**<br>- Refresh paywall screen for better experience |
| 2025-12-01 | ios | 9.6.36→9.6.37 | 1 | Fixed a small bug |
| 2025-12-02 | ios | 9.6.37→9.6.38 | 1 | Fix advertising errors |
| 2025-12-12→2025-12-25 | android | 9.6.52→9.6.60 | 2 | **Version 9.6.56**<br>- We&#39;ve updated our logo to celebrate the festive Christmas season |
| 2026-01-02 | android | 9.6.60→9.6.67 | 1 | (trống) |
| 2026-01-05→2026-01-06 | android | 9.6.67→9.6.69 | 2 | **Version 9.6.56**<br>- We&#39;ve updated our logo to celebrate the festive Christmas season |
| 2026-01-07→2026-01-14 | android | 9.6.69→9.6.80 | 6 | (trống) |
| 2026-01-13 | ios | 9.6.38→9.6.39 | 1 | We've updated our logo to celebrate the festive Christmas season! |
| 2026-01-16 | android | 9.6.80→9.6.82 | 1 | <br>**Version 9.6.82**<br>- Fixed a bug when viewing videos.<br>- Fixed a bug displaying the meaning when learning English vocabulary. |
| 2026-01-19 | ios | 9.6.39→9.6.40 | 1 | Bug fixes and performance improvements. |
| 2026-01-27 | android | 9.6.82→9.6.85 | 1 | <br>**Version 9.6.85**<br>- Fixed missing vi - en dictionary. |
| 2026-01-27 | ios | 9.6.40→9.6.41 | 1 | Bug fixes and performance improvements |
| 2026-02-04 | ios | 9.6.41→9.6.42 | 1 | - Fixed several minor bugs to improve overall performance - Updated content for the **Tet 2026** event Enjoy learning English with 4English? Leave us… |
| 2026-02-07→2026-02-09 | android | 9.6.85→9.6.97 | 2 | (trống) |
| 2026-02-14 | android | 9.6.97→10.0.3 | 1 | Fixed some minor bugs.<br>Updated the interface.<br>Enjoy the update and keep learning strong! |
| 2026-02-16 | ios | 9.6.42→9.6.43 | 1 | - Updated the app with a brand-new interface - Fixed several performance-related bugs Enjoy learning English with 4English? Leave us a review — wishi… |
| 2026-03-01 | android | 10.0.3→10.0.4 | 1 | <br>Version 10.0.4 includes important fixes and improvements to make your learning smoother:<br>- Fixed incorrect counting of review words.<br>- Adde… |
| 2026-03-06 | ios | 9.6.43→10.0.02 | 1 | **Version 10.0.02** We’ve made some important improvements to give you a smoother and more effective learning experience: - Fixed reminder issue for… |
| 2026-03-10 | android | 10.0.4→10.0.6 | 1 | Version 10.0.5<br>- Updated dictionary lookup flow for better performance and usability.<br>- Fixed some issues when saving words.<br>- Fixed an issu… |
| 2026-03-13 | android | 10.0.6→10.0.7 | 1 | Version 10.0.7<br>- Added a widget to help you learn vocabulary passively from the lock screen.<br>- Fixed some crashes that could occur when opening… |
| 2026-03-13 | ios | 10.0.02→10.0.03 | 1 | We’ve improved performance and fixed some minor bugs to make the app run smoother. |
| 2026-03-16 | ios | 10.0.03→10.0.04 | 1 | **Version 10.0.04** We’ve made several improvements to enhance your learning experience: - Updated the widget feature, allowing you to learn vocabula… |
| 2026-03-18 | ios | 10.0.04→10.0.05 | 1 | Version 10.0.5 - Fixed minor issues to improve app stability. - Updated the login and logout flow for a smoother experience. - Updated the Vietnamese… |
| 2026-03-23 | android | 10.0.7→10.0.8 | 1 | Version 10.0.08<br>- Fixed issues when updating vocabulary set lists after adding or removing items.<br>- Fixed issues when updating vocabulary withi… |
| 2026-03-23 | ios | 10.0.05→10.0.06 | 1 | Version 10.0.06 - Fixed dictionary-related issues to improve lookup and learning experience - Resolved several issues to improve app stability and ov… |
| 2026-03-24 | ios | 10.0.06→10.0.07 | 1 | Version 10.0.07 - Updated the message for error code 10 related to device limit usage. - Fixed an issue where images were not displayed when saving w… |
| 2026-03-25 | android | 10.0.8→10.0.9 | 1 | Version 10.0.9<br>- Fixed error messages related to exceeding the device limit.<br>- Fixed error display issues during gameplay.<br>- Fixed slow audi… |
| 2026-03-28 | ios | 10.0.07→10.0.08 | 1 | Version 10.0.08 - Fixed slow loading issues when opening screens. - Updated error messages for invalid names. - Improved overall app performance. Kee… |
| 2026-03-29 | android | 10.0.9→10.0.10 | 1 | Version 10.0.10<br>- Improvements to content locking logic in version 2<br>- Enhanced device limit handling<br>Keep leveling up—just 1% better every… |
| 2026-04-01 | ios | 10.0.08→10.0.09 | 1 | Version 10.0.09 - Fixed minor issues to improve app stability. - Improved overall app performance. Keep learning with 4English — stay consistent, pra… |
| 2026-04-03 | android | 10.0.10→10.0.11 | 1 | Version 10.0.11<br>- Fixed some issues with the dictionary and word meanings.<br>- Enhanced overall app performance.<br>Keep improving with 4English… |
| 2026-04-08 | ios | 10.0.09→10.0.10 | 1 | Version 10.0.10 - Fixed some minor issues. - Improved overall app performance. - Added more beginner-friendly English vocabulary sets. Have an effect… |
| 2026-04-09 | ios | 10.0.10→10.0.11 | 1 | - Fixed some minor issues. - Improved overall app performance. - Added more beginner-friendly English vocabulary sets. Have an effective day of learn… |
| 2026-04-14 | ios | 10.0.12→10.0.13 | 1 | Fixed an issue where vocabulary set names could not be renamed. |
| 2026-04-15 | android | 10.0.11→10.0.12 | 1 | Version 10.0.12<br>- Fixed issues with native language definitions and examples in downloaded vocabulary sets.<br>- Improved overall app performance.… |
| 2026-04-15 | ios | 10.0.13→10.0.14 | 1 | UI enhancements for a better and more polished user experience. |
| 2026-04-17 | ios | 10.0.14→10.0.15 | 1 | Fixed an issue with image display on the home screen. |
| 2026-05-04 | ios | 10.0.15→10.0.16 | 1 | • Fixed crashes in Flashcard and Quiz study screens • Dictionary: fixed auto-play audio — no more wrong language pronunciation or double audio • Fixe… |
| 2026-05-29 | ios | 10.0.16→10.0.18 | 1 | • Fixed the learning streak not being recorded — your study time is now counted across all screens, not just the Home screen. • Fixed several crashes… |
| 2026-06-03 | android | 10.0.12→10.2.5 | 1 | Version 10.2.5<br>- Added the new SPEAK feature to help users practice shadowing and speaking through conversations based on their learning needs.<br… |
| 2026-06-04 | ios | 10.0.18→10.0.19 | 1 | This update brings powerful new ways to learn English: • NEW: Speak — practice real-life conversations with AI for natural fluency. • Vocab Master up… |
| 2026-06-05 | android | 10.2.5→10.2.6 | 1 | - Enhanced quiz configurations: Ensure at least one exercise type is active, or customize configurations down to 0.<br>- Fixed bugs and optimized the… |
| 2026-06-05 | ios | 10.0.20→10.0.21 | 1 | • Fixed an issue where the Vocabulary tab could get stuck on "Loading…" and show 0/0. |
| 2026-06-07 | ios | 10.0.21→10.0.22 | 1 | This update improves performance and fixes several issues for a smoother, more stable learning experience. Thank you for using 4English! |
| 2026-06-08 | ios | 10.0.22→10.0.23 | 1 | This update focuses on speed and a smoother learning experience: • Faster vocabulary loading on Home and the Vocabulary tab — less waiting. • Fixed a… |
| 2026-06-09 | android | 10.2.6→10.2.7 | 1 | Version 10.2.7<br>- New &quot;Listen &amp; Write&quot; lessons with hints, voice input, and &quot;Don&#39;t know&quot; option.<br>- Updated Quiz: eac… |
| 2026-06-10 | android | 10.2.7→10.2.8 | 1 | Version 10.2.8<br>- New &quot;Write first&quot; lesson shows word, meaning, and example before writing.<br>- Writing options: context-based or defini… |
| 2026-06-11 | android | 10.2.8→10.2.10 | 1 | Version 10.2.10<br>- Localization backfill for Quiz &amp; AI flashcards synced; English fallback removed.<br>- Deeplink &amp; notification navigation… |
| 2026-06-13 | ios | 10.0.23→10.0.24 | 1 | Learn more words: words that were previously hidden from your review list now appear in full, with an accurate count of words due for review. Thank y… |
| 2026-06-18 | android | 10.2.10→10.2.12 | 1 | Version 10.2.12<br>- Bug fixes and performance improvements.<br>- Added translations in Quiz.<br>Enjoy learning with 4English with smoother and more… |
| 2026-06-19 | ios | 10.0.24→10.0.25 | 1 | This update includes performance improvements and behind-the-scenes upgrades for faster, more reliable vocabulary syncing and a smoother experience.… |
| 2026-06-22 | android | 10.2.24→10.2.25 | 1 | Version 10.2.25<br>- Bug fixes and performance improvements.<br>Enjoy learning with 4English with smoother and more complete experience! |
| 2026-06-23 | ios | 10.0.25→10.0.26 | 1 | This update makes learning smoother: • Your own words now show meaning, example translation and audio in quizzes • "Create Conversation" unlocks righ… |
| 2026-06-25 | android | 10.2.25→10.2.26 | 1 | Version 10.2.13<br>- Fixed 100-word limit issue in word set details.<br>- Improved Quiz word info dialog to prevent overflow on screen.<br>Enjoy a sm… |
| 2026-06-29 | android | 10.2.26→10.2.28 | 1 | - Fix Facebook login via browser<br>- Update the interface for word set sharing cards |
| 2026-06-29 | ios | 10.0.27→10.0.28 | 1 | • Quizzes now show the definition you edited yourself — review words your way. • Sharing a word set is easier: save it as an image or copy its conten… |
| 2026-07-03 | android | 10.2.28→10.2.32 | 1 | - Bug fixes and performance improvements.<br>Enjoy learning with 4English with smoother and more complete experience! |
| 2026-07-06 | ios | 10.0.28→10.0.29 | 1 | This update improves your vocabulary review experience: • Fixed the "words due for review" count on Home and My Words • Faster app startup • Word set… |
| 2026-07-13 | ios | 10.0.29→10.0.30 | 1 | This update focuses on fixes and improvements: • Fixed the vocabulary screen showing 0 learned words for some accounts. • Fixed words due for review… |
| 2026-07-14 | android | 10.2.32→10.2.33 | 1 | What&#39;s new in 10.2.33<br><br>• Edit a word during Quiz without losing your learning progress — your box level and review schedule stay intact.<br… |
| 2026-07-31 | ios | 10.0.30→10.0.32 | 1 | - Revamped notification system for faster, more reliable push notifications. - Fixed an issue where tapping some notifications didn't open the right… |

### Đổi tên / subtitle / category

| Ngày | Platform | Field | Trước | Sau |
|---|---|---|---|---|
| 2025-01-17 | ios | name | 4English - Learn English Daily | 4English - Learn English Vocab |
| 2025-01-20 | ios | subtitle | Vocabulary, Listening, Reading | Daily Words, Listening&Reading |
| 2025-03-03 | ios | name | 4English - Learn English Vocab | 4English - Daily English Vocab |
| 2025-03-03 | ios | subtitle | Daily Words, Listening&Reading | Grammar Game & IELTS Listening |
| 2026-05-29 | ios | name | 4English - Daily English Vocab | 4English - Learn English |

### Top IAP iOS mới nhất (snapshot 2026-07-31, 10 IAP)

4English PRO (Annual) — $14.99 (P1Y); 4English PRO — $29.99; 4English PRO (Quarterly) — $9.99 (P3M); 4English PRO — $49.99; 3 months — $22.99 (P3M); Lifetime — $84.99; 4English PRO (Annual) — $19.99 (P1Y); 1 year — $43.99 (P1Y); 4English PRO — $49.99; 1 year — $39.99 (P1Y)

Snapshot IAP: 149 (chỉ đổi thứ tự: 111, có đổi giá: 7, có vào/ra top: 31).

#### Thay đổi giá / vào-ra top IAP (38 lần; hiển thị 25 lần gần nhất)

| Ngày | Thay đổi |
|---|---|
| 2026-02-28 | Đổi giá: Lifetime $39.99→$49.99; 3 months $21.49→$17.99 |
| 2026-03-03 | Thêm vào top: 1 year $36.99; Lifetime $32.99; 1 year $43.99; 1 year $59.99; 1 month $14.99; 1 year $42.49; 3 months $13.90; 1 year $31.90 · Rời top: 4English PRO (Annual) $59.99; 4English PRO $39.99; Lifetime $49.99; 4English PRO (Quarterly) $21.49; 4English PRO $89.99; 4English PRO (Annual) $59.99; 4English PRO $89.99; Lifetime $44.99 |
| 2026-03-06 | Thêm vào top: 4English PRO (Annual) $59.99; 4English PRO $39.99; 4English PRO (Quarterly) $21.49; Lifetime $49.99; 4English PRO $89.99; 4English PRO (Annual) $59.99; 4English PRO $89.99; Lifetime $44.99 · Rời top: 1 year $36.99; Lifetime $32.99; 1 year $43.99; 1 year $59.99; 1 month $14.99; 1 year $42.49; 3 months $13.90; 1 year $31.90 |
| 2026-04-10 | Thêm vào top: 3 months $13.90; 1 year $36.99 · Rời top: 4English PRO $89.99; 4English PRO $89.99 |
| 2026-04-15 | Thêm vào top: 4English PRO $89.99; 4English PRO $89.99 · Rời top: 3 months $13.90; 1 year $36.99 |
| 2026-04-17 | Thêm vào top: 3 months $13.90 · Rời top: Lifetime $35.99 |
| 2026-04-25 | Thêm vào top: 1 year $31.90 · Rời top: Lifetime $44.99 |
| 2026-05-03 | Thêm vào top: Lifetime $35.99 · Rời top: 1 year $31.90 |
| 2026-05-12 | Đổi giá: 4English PRO $39.99→$29.99; 4English PRO $89.99→$49.99; Lifetime $49.99→$29.99; Lifetime $44.99→$24.99; 4English PRO $89.99→$49.99; Lifetime $35.99→$19.99 |
| 2026-05-13 | Đổi giá: 4English PRO (Annual) $59.99→$14.99; 4English PRO (Quarterly) $21.49→$9.99; 3 months $17.99→$9.99; 4English PRO (Annual) $59.99→$19.99 |
| 2026-05-14 | Thêm vào top: 3 months $8.99 · Rời top: Lifetime $19.99 |
| 2026-05-24 | Thêm vào top: 1 year $34.99 · Rời top: Lifetime $24.99 |
| 2026-05-26 | Thêm vào top: Lifetime $24.99 · Rời top: 3 months $8.99 |
| 2026-05-29 | Thêm vào top: 1 year $29.99 · Rời top: Lifetime $24.99 |
| 2026-05-31 | Đổi giá: 1 year $34.99→$39.99; 1 year $29.99→$33.99; 3 months $9.99→$22.99 |
| 2026-06-13 | Đổi giá: Lifetime $29.99→$84.99 |
| 2026-06-19 | Thêm vào top: Lifetime $74.99 · Rời top: 1 year $33.99 |
| 2026-06-22 | Thêm vào top: 1 year $43.99 · Rời top: Lifetime $74.99 |
| 2026-07-04 | Thêm vào top: 3 months $21.99 · Rời top: 1 year $43.99 |
| 2026-07-06 | Thêm vào top: 1 month $9.99 · Rời top: 1 year $39.99 |
| 2026-07-15 | Thêm vào top: 1 year $39.99 · Rời top: 3 months $21.99 |
| 2026-07-16 | Thêm vào top: Lifetime $74.99 · Rời top: 1 month $9.99 |
| 2026-07-18 | Thêm vào top: 1 month $9.99 · Rời top: Lifetime $74.99 |
| 2026-07-25 | Thêm vào top: 1 year $43.99 · Rời top: 1 year $39.99 |
| 2026-07-31 | Thêm vào top: 1 year $39.99 · Rời top: 1 month $9.99 |

### In-App Events iOS (27 event)

| Bắt đầu | Kết thúc | Loại | Tên | Subtitle |
|---|---|---|---|---|
| 2024-12-30 | 2025-01-02 | SPECIAL EVENT | 40+ Words for 'New Year' 2025 | New Year by learning and remembering new words! |
| 2025-01-01 | 2025-01-10 | SPECIAL EVENT | 50 từ vựng Học sinh, Sinh viên | Ngày Truyền thống Học sinh Sinh viên Việt Nam 9/01 |
| 2025-01-16 | 2025-01-23 | SPECIAL EVENT | 40+ Từ vựng Ông Công Ông Táo | Bỏ túi thần tài bộ từ vựng cực CHẤT của 4English |
| 2025-01-20 | 2025-01-29 | SPECIAL EVENT | 30+ từ vựng về "Đêm Giao Thừa" | Dọn nhà đón Tết - Từ vựng thuộc hết |
| 2025-01-21 | 2025-01-30 | SPECIAL EVENT | 50 từ vựng về "Tết Nguyên Đán" | Học từ mới - Tết vui phơi phới |
| 2025-02-06 | 2025-02-15 | SPECIAL EVENT | 50 Từ vựng Valentine lãng mạn | Thả thính Crush ngọt ngào ngày Lễ Tình Yêu 14/02 |
| 2025-02-19 | 2025-02-28 | SPECIAL EVENT | 50+ từ vựng về Ngày Thầy Thuốc | Tôn vinh và cảm ơn những người trong ngành Y tế! |
| 2025-03-05 | 2025-03-09 | SPECIAL EVENT | 40+ từ vựng về "Vẻ đẹp Phụ nữ" | Happy Women's Day - Yêu thương "Một Nửa Thế Giới" |
| 2025-03-24 | 2025-04-02 | SPECIAL EVENT | 40+ từ vựng ngày Cá tháng Tư | Học vui - Vui học với Bộ từ vựng ngày Cá tháng Tư |
| 2025-03-30 | 2025-04-08 | SPECIAL EVENT | 30+ từ vựng về chủ đề Sức Khỏe | Bí kíp "Sống Khỏe" qua các bài kiểm tra từ vựng. |
| 2025-04-10 | 2025-04-19 | SPECIAL EVENT | 30+ từ vựng về ngày "Giỗ Tổ" | Tưởng nhớ và Biết ơn các vua Hùng! |
| 2025-04-14 | 2025-04-23 | SPECIAL EVENT | 40 từ vựng Ngày Trái Đất 22/4 | Học từ vựng, nâng cao nhận thức bảo vệ môi trường |
| 2025-04-22 | 2025-05-01 | SPECIAL EVENT | 30+ từ vựng về Ngày Giải Phóng | Tự hào Dân tộc Việt Nam anh hùng! |
| 2025-04-23 | 2025-05-02 | SPECIAL EVENT | 40+ từ vựng về "Ngày Lao Động" | Chủ đề hay - Rinh bộ từ vựng liền tay! |
| 2025-05-06 | 2025-05-15 | SPECIAL EVENT | 40+ từ vựng ý nghĩa về "Mẹ" | Thể hiện tình yêu thương nhân "Ngày của Mẹ" 14/5 |
| 2025-05-07 | 2025-05-16 | SPECIAL EVENT | 40+ từ vựng hay về "Gia đình" | Gia đình là tổ ấm, là một món quà vô cùng ý nghĩa! |
| 2025-05-11 | 2025-05-20 | SPECIAL EVENT | 30 từ vựng ý nghĩa về "Bác Hồ" | Kỷ Niệm Ngày Sinh Của Chủ Tịch Hồ Chí Minh (19/5) |
| 2025-05-31 | 2025-06-14 | SPECIAL EVENT | 70+ từ vựng về "Summer Vibe" | Sunny Days_Beach waves_Let's learn vocabulary yay |
| 2025-10-29 | 2025-10-31 | SPECIAL EVENT | Halloween Vocabulary Magic | Learn spooky English words in the Halloween vibe! |
| 2025-11-14 | 2025-11-20 | CHALLENGE | Teacher Day Vocab Pack | A special vocab pack for Teachers Day |
| 2025-11-15 | 2025-11-21 | CHALLENGE | Teacher Day Vocab Pack | A special vocab pack for Teachers Day |
| 2025-11-17 | 2025-11-30 | CHALLENGE | Teacher's Day Vocab Pack | A special vocab pack for Teachers Day |
| 2025-11-27 | 2025-12-10 | SPECIAL EVENT | Shopping Vocabulary Festival | Learn must-know shopping words—fast! |
| 2025-12-17 | 2025-12-30 | CHALLENGE | Santa’s Message Hunt | Write a wish and receive gifts from Santa! |
| 2026-02-01 | 2026-02-27 | SPECIAL EVENT | Lucky Spring Spin & Win | Join the lucky wheel to get gifts every day |
| 2026-06-11 | 2026-06-29 | SPECIAL EVENT | SPEAK: Talk, Not Just Vocab | New: Learn vocab, then actually speak it |
| 2026-07-01 | 2026-07-13 | COMPETITION | My Professional Dictionary | Join the challenge & unlock PRO perks! |

## Simpler: English learning app

Downloads toàn kỳ (download_rev): 745,124 — Revenue: 701,912.81 USD. Tên gốc: Simpler: English learning app (android); Simpler: English learning app (ios)

### Version (42 lần: iOS 24, Android 18)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-02-18 | android | 6.2.14→6.2.15 | 1 | More free English lessons for all levels – from beginners to pros! |
| 2025-02-19 | ios | 6.2.14→6.2.15 | 1 | More free English lessons for all levels – from beginners to pros! |
| 2025-03-03 | ios | 6.2.15→6.2.16 | 1 | Small tweaks, big impact! We've optimized performance so nothing slows down your journey to fluency." |
| 2025-04-02 | android | 6.2.15→6.2.17 | 1 | In this update, we made the app even faster, smoother, and more reliable. Under the hood, we’ve introduced important technical improvements you won’t… |
| 2025-04-03 | ios | 6.2.16→6.2.17 | 1 | In this update, we made the app even faster, smoother, and more reliable. Under the hood, we’ve introduced important technical improvements you won’t… |
| 2025-04-11 | android | 6.2.17→6.3.0 | 1 | Simpler no longer just shows where you went wrong — it now explains why. Each lesson gives you a personalized error breakdown with clear explanations… |
| 2025-04-13 | ios | 6.2.17→6.3.0 | 1 | Simpler no longer just shows where you went wrong — it now explains why. Each lesson gives you a personalized error breakdown with clear explanations… |
| 2025-04-17 | android | 6.3.0→6.3.1 | 1 | Improved speaking practice: more topics, more realistic dialogues, more accurate recognition. Boost your English! |
| 2025-04-18 | ios | 6.3.0→6.3.1 | 1 | Improved speaking practice: more topics, more realistic dialogues, more accurate recognition. Boost your English! |
| 2025-05-01 | android | 6.3.1→6.4.0 | 1 | New widget! Watch your streak grow and enjoy your progress! |
| 2025-05-02 | ios | 6.3.1→6.4.0 | 1 | New widget! Watch your streak grow and enjoy your progress! |
| 2025-05-30 | android | 6.4.0→6.5.0 | 1 | We’ve added a daily goal in minutes! Set your target, reach it every day, and learn the language even faster. |
| 2025-06-02 | ios | 6.4.0→6.5.0 | 1 | We’ve added a daily goal in minutes! Set your target, reach it every day, and learn the language even faster. |
| 2025-07-10 | android | 6.5.0→6.5.1 | 1 | Take the new test to assess your knowledge level! Find out your level and get a personalized study plan. |
| 2025-07-12 | ios | 6.5.0→6.5.1 | 1 | Take the new test to assess your knowledge level! Find out your level and get a personalized study plan. |
| 2025-08-05 | android | 6.5.1→6.5.3 | 1 | We improved the learning algorithms — now your learning will be faster and more effective. Try it! |
| 2025-08-07 | ios | 6.5.1→6.5.3 | 1 | We improved the learning algorithms — now your learning will be faster and more effective. Try it! |
| 2025-08-12 | android | 6.5.3→6.5.5 | 1 | We’ve fixed the issue with task audio. Please install the update. |
| 2025-08-20 | ios | 6.5.3→6.5.8 | 1 | We’ve fixed the issue with task audio. Please install the update. |
| 2025-08-26 | ios | 6.5.8→6.5.9 | 1 | We fixed some issues in learning. Please update to the latest version. |
| 2025-09-12 | android | 6.5.5→6.5.10 | 1 | We made Simpler even more reliable: fixed the stats block and improved performance with unstable internet, so nothing stops you from learning English… |
| 2025-09-16 | ios | 6.5.9→6.5.10 | 1 | We made Simpler even more reliable: fixed the stats block and improved performance with unstable internet, so nothing stops you from learning English… |
| 2025-09-29 | android | 6.5.10→6.5.11 | 1 | We’ve boosted app performance — now it launches faster than ever! |
| 2025-10-02 | ios | 6.5.10→6.5.11 | 1 | We’ve boosted app performance — now it launches faster than ever! |
| 2026-01-05 | ios | 6.5.11→6.5.14 | 1 | Happy New Year, Simpler users! In this update, we improved performance and fixed bugs. We wish you success in learning English this year. |
| 2026-01-21 | ios | 6.5.14→6.5.16 | 1 | We fixed an issue with Premium subscription activation and resolved several annoying bugs affecting some users. Please update the app. |
| 2026-02-13 | android | 6.5.11→6.5.17 | 1 | We updated the behavior of our alien visitors on the AI planet in the User Ratings section and fixed content issues that users reported. Please insta… |
| 2026-02-17 | ios | 6.5.16→6.5.17 | 1 | We updated the behavior of our alien visitors on the AI planet in the User Ratings section and fixed content issues that users reported. Please insta… |
| 2026-03-11 | ios | 6.5.17→6.5.18 | 1 | We fixed certificate download issues for users in some countries and resolved several bugs. |
| 2026-03-20→2026-04-17 | android | 6.5.17→6.5.21 | 2 | We fixed an issue with Premium subscription activation and resolved several annoying bugs affecting some users. Please update the app. |
| 2026-04-21 | ios | 6.5.18→6.5.21 | 1 | We fixed an issue with Premium subscription activation and resolved several annoying bugs affecting some users. Please update the app. |
| 2026-05-25→2026-05-31 | ios | 6.5.21→6.5.24 | 2 | While you were sleeping, the developers were heroically pulling an all-nighter to get this update ready. They fixed certificate claiming for complete… |
| 2026-05-28 | android | 6.5.23→6.5.24 | 1 | While you were sleeping, the developers were heroically pulling an all-nighter to get this update ready. They fixed certificate claiming for complete… |
| 2026-06-04 | android | 6.5.24→6.5.25 | 1 | At the request of our favorite users, we updated the sentence typing exercises. Now there will be fewer mistakes. |
| 2026-06-04 | ios | 6.5.24→6.5.25 | 1 | At the request of our favorite users, we updated the sentence typing exercises. Now there will be fewer mistakes. |
| 2026-06-26→2026-07-10 | android | 6.5.25→6.5.28 | 2 | We updated content for users from different countries and fixed some issues based on user requests. |
| 2026-06-28 | ios | 6.5.25→6.5.27 | 1 | We updated content for users from different countries and fixed some issues based on user requests. |
| 2026-07-15 | ios | 6.5.27→6.5.28 | 1 | We fixed a few minor, non-critical bugs that didn’t affect learning overall but could occasionally be distracting. |
| 2026-07-19 | ios | 6.5.28→6.5.29 | 1 | We fixed several minor bugs and improved app stability. Update now and keep learning with ease! |

### Top IAP iOS mới nhất (snapshot 2026-07-18, 10 IAP)

Apprendre l'anglais en 1 an (Annual) — $59.99 (P1Y); Premium Membership (Weekly) — $7.99 (P7D); Акция! Premium со скидкой (Annual) — $29.99 (P1Y); Anglais en un mois (Monthly) — $12.99 (P1M); Apprendre l'anglais en 1 an (Annual) — $59.99 (P1Y); Вечные Premium - инструменты — $49.99; Cours d'anglais 3 mois (Quarterly) — $19.99 (P3M); Premium инструменты на 12 мес (Annual) — $35.99 (P1Y); Premium membership (Weekly) — $7.99 (P7D); Lifetime Premium — $32.99

Snapshot IAP: 97 (chỉ đổi thứ tự: 51, có đổi giá: 4, có vào/ra top: 43).

#### Thay đổi giá / vào-ra top IAP (46 lần; hiển thị 25 lần gần nhất)

| Ngày | Thay đổi |
|---|---|
| 2025-09-22 | Thêm vào top: Premium Membership (Weekly) $7.99 · Rời top: Lifetime Premium $32.99 |
| 2025-09-25 | Thêm vào top: Lifetime Premium $32.99 · Rời top: Premium Membership (Weekly) $7.99 |
| 2025-09-29 | Thêm vào top: ¡Oferta! Premium para 12 meses (Annual) $29.99 · Rời top: Lifetime Premium $32.99 |
| 2025-10-02 | Thêm vào top: Lifetime Premium $32.99 · Rời top: ¡Oferta! Premium para 12 meses (Annual) $29.99 |
| 2025-10-06 | Thêm vào top: ¡Oferta! Premium para 12 meses (Annual) $29.99 · Rời top: Lifetime Premium $32.99 |
| 2025-10-08 | Thêm vào top: Premium Membership (Weekly) $7.99; Premium 6 months $26.99; Lifetime Premium $32.99; Curso de inglés 3 mes (Quarterly) $47.99; Aprender ingles durante 1 año (Annual) $77.99; Premium pour 12 mois (Annual) $47.99; Anglais en un mois (Monthly) $19.99 · Rời top: Apprendre l'anglais en 1 an (Annual) $59.99; Акция! Premium со скидкой (Annual) $29.99; Anglais en un mois (Monthly) $12.99; A… |
| 2025-10-09 | Thêm vào top: Apprendre l'anglais en 1 an (Annual) $59.99; Акция! Premium со скидкой (Annual) $29.99; Anglais en un mois (Monthly) $12.99; Apprendre l'anglais en 1 an (Annual) $59.99; Вечные Premium - инструменты $49.99; Cours d'anglais 3 mois (Quarterly) $19.99; Premium инструменты на 12 мес (Annual) $35.99 · Rời top: Premium Membership (Weekly) $7.99; Premium 6 months $26.99; Lifetime Premium $… |
| 2025-10-16 | Thêm vào top: Lifetime Premium $32.99 · Rời top: ¡Oferta! Premium para 12 meses (Annual) $29.99 |
| 2025-10-25 | Thêm vào top: ¡Oferta! Premium para 12 meses (Annual) $29.99 · Rời top: Lifetime Premium $32.99 |
| 2025-10-29 | Thêm vào top: Lifetime Premium $32.99 · Rời top: ¡Oferta! Premium para 12 meses (Annual) $29.99 |
| 2025-11-07 | Thêm vào top: ¡Oferta! Premium para 12 meses (Annual) $29.99 · Rời top: Lifetime Premium $32.99 |
| 2025-11-12 | Thêm vào top: Lifetime Premium $32.99 · Rời top: ¡Oferta! Premium para 12 meses (Annual) $29.99 |
| 2025-11-18 | Thêm vào top: ¡Oferta! Premium para 12 meses (Annual) $29.99 · Rời top: Lifetime Premium $32.99 |
| 2025-11-20 | Thêm vào top: Lifetime Premium $32.99 · Rời top: ¡Oferta! Premium para 12 meses (Annual) $29.99 |
| 2026-02-02 | Thêm vào top: Premium Membership (Weekly) $7.99; Premium 6 months $26.99; Curso de inglés 3 mes (Quarterly) $47.99; Aprender ingles durante 1 año (Annual) $77.99; ¡Oferta! Premium para 12 meses (Annual) $29.99; Premium pour 12 mois (Annual) $47.99; Anglais en un mois (Monthly) $19.99 · Rời top: Apprendre l'anglais en 1 an (Annual) $59.99; Акция! Premium со скидкой (Annual) $29.99; Anglais en un m… |
| 2026-02-03 | Thêm vào top: Apprendre l'anglais en 1 an (Annual) $59.99; Акция! Premium со скидкой (Annual) $29.99; Anglais en un mois (Monthly) $12.99; Apprendre l'anglais en 1 an (Annual) $59.99; Вечные Premium - инструменты $49.99; Cours d'anglais 3 mois (Quarterly) $19.99; Premium инструменты на 12 мес (Annual) $35.99 · Rời top: Premium Membership (Weekly) $7.99; Premium 6 months $26.99; Lifetime Premium $… |
| 2026-02-05 | Thêm vào top: Lifetime Premium $32.99 · Rời top: ¡Oferta! Premium para 12 meses (Annual) $29.99 |
| 2026-04-04 | Thêm vào top: ¡Oferta! Premium para 12 meses (Annual) $29.99 · Rời top: Lifetime Premium $32.99 |
| 2026-04-11 | Thêm vào top: Lifetime Premium $32.99 · Rời top: ¡Oferta! Premium para 12 meses (Annual) $29.99 |
| 2026-04-15 | Thêm vào top: ¡Oferta! Premium para 12 meses (Annual) $29.99 · Rời top: Lifetime Premium $32.99 |
| 2026-04-17 | Thêm vào top: Lifetime Premium $32.99 · Rời top: ¡Oferta! Premium para 12 meses (Annual) $29.99 |
| 2026-06-20 | Thêm vào top: ¡Oferta! Premium para 12 meses (Annual) $29.99 · Rời top: Lifetime Premium $32.99 |
| 2026-06-22 | Thêm vào top: Lifetime Premium $32.99 · Rời top: ¡Oferta! Premium para 12 meses (Annual) $29.99 |
| 2026-07-12 | Thêm vào top: ¡Oferta! Premium para 12 meses (Annual) $29.99 · Rời top: Lifetime Premium $32.99 |
| 2026-07-13 | Thêm vào top: Lifetime Premium $32.99 · Rời top: ¡Oferta! Premium para 12 meses (Annual) $29.99 |

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[strategy/migii-hsk-strategy-2026.md]] — Chiến lược Migii HSK 2026
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-update-history-converted.md]] — Lịch sử cập nhật đối thủ (tổng quan)
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-download-revenue-learn-chinese-converted.md]] — Downloads & revenue Learn Chinese
- [[Data_review_2026/03-Thi-truong/2026-10-08-sensortower-top10-update-timeline-converted.md]] — Top 10 đối thủ + timeline update (bản mới 2025-01 → 2026-09)
- [[Data_review_2026/03-Thi-truong/2026-10-08-appstore-version-history-top10-bo-sung-converted.md]] — Version history App Store bổ sung
