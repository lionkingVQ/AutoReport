# Sensor Tower — Lịch sử cập nhật: Learn Korean — đối thủ chính + eUp (SUMMARY)

- **File gốc**: `Data_review_2026/03-Thi-truong/Sensor Tower/update_history (2).csv` (Sensor Tower — App Update History)
- **Ngày convert**: 07/10/2026
- **Phạm vi thời gian**: 2025-01-01 → 2026-07-31 (theo ngày ghi nhận thay đổi). Không có data sau 2026-07-31.
- **Category**: Learn Chinese, Learn Japanese, Learn Korean — **App**: 126 app (sau khi gộp iOS/Android), 176 project_id
- **Platform**: ios 5,724 dòng, android 1,762 dòng
- **Số dòng gốc**: 7,486
- **Loại file**: SUMMARY tổng hợp tự động bằng script `scripts/data_review_2026_sensortower_to_md.py` — số liệu đếm trực tiếp từ data gốc. version_summary được rút gọn ~150 ký tự (ký tự `…` = đã cắt).
- **File tổng quan**: `2026-10-07-sensortower-update-history-converted.md`
- **App trong file này**: top 8 theo downloads toàn kỳ (download_rev.csv) + toàn bộ app eUp/Migii + tối đa 5 app có tên chứa TOPIK/EPS/JLPT/HSK (top N tự giảm từ 8 để file ≤80KB). App khác chỉ có số đếm ở file tổng quan.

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

App chính: **HeyKorea** [eUp], Learn Korean - Beginners, **Migii TOPIK** [Migii], FunPik - Learn Korean & TOPIK, Learn Korean - 11,000 Words, Learn Korean language & Hangul, Learn Korean & Study Hangul, TOPIK - 한국어능력시험, Edmicro TOPIK, EPS TOPIK UBT. Không có trong update_history: Learn Korean Offline, Học Tiếng Hàn Giao Tiếp Topik, TOPIK韓檢初級必備2000單字.

## **HeyKorea** [eUp]

Downloads toàn kỳ (download_rev): 609,312 — Revenue: 87,112.89 USD. Tên gốc: Learn Korean, Hangul: HeyKorea (android); Learn Korean, Hangul: HeyKorea (ios)

### Version (74 lần: iOS 41, Android 33)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-03→2025-01-23 | android | 2.1.7→2.1.9 | 2 | (trống) |
| 2025-01-03 | ios | 2.0.9→2.1.0 | 1 | Happy New Year! Thank you for using HeyKorea! We have fixed bugs , update UI, improved and new future (Vocabulary) the app to make it even better. Do… |
| 2025-01-23 | ios | 2.1.0→2.1.1 | 1 | Happy New Year 2025! Thank you for using HeyKorea! We have fixed bugs , update UI, improved and new future (Vocabulary) the app to make it even bette… |
| 2025-02-11→2025-03-22 | ios | 2.1.1→2.1.5 | 4 | Thank you for using HeyKorea! We have fixed bugs , update UI, improved and new future (Vocabulary) the app to make it even better. Do you enjoy learn… |
| 2025-02-19 | android | 2.1.9→2.2.0 | 1 | (trống) |
| 2025-03-23→2025-03-28 | android | 2.2.0→2.3.3 | 2 | (trống) |
| 2025-03-24 | ios | 2.1.5→2.1.6 | 1 | Thank you for using HeyKorea! We have fixed bugs , update UI, improved and new future (HeySpeak-AI) the app to make it even better. Do you enjoy lear… |
| 2025-04-06 | android | 2.3.3→2.3.4 | 1 | (trống) |
| 2025-04-15→2025-06-05 | ios | 2.1.6→2.1.9 | 3 | Thank you for using HeyKorea! We have fixed bugs , update UI, improved and new future (Vocabulary) the app to make it even better. Do you enjoy learn… |
| 2025-06-04→2025-06-14 | android | 2.3.4→2.3.94 | 2 | (trống) |
| 2025-06-09 | ios | 2.1.9→2.1.10 | 1 | Thank you for using HeyKorea! We have hot-fixed bugs , update UI, improved and new future (Vocabulary) the app to make it even better. Do you enjoy l… |
| 2025-06-15→2025-10-16 | ios | 2.1.10→2.1.19 | 9 | Thank you for using HeyKorea! We have fixed bugs , update UI, improved and new future (Vocabulary) the app to make it even better. Do you enjoy learn… |
| 2025-07-27 | android | 2.3.94→2.3.95 | 1 | (trống) |
| 2025-08-07→2025-08-30 | android | 2.3.97→2.4.1 | 3 | (trống) |
| 2025-10-04→2025-10-30 | android | 2.4.1→2.4.52 | 4 | (trống) |
| 2025-10-28→2025-10-30 | ios | 2.1.19→2.1.22 | 3 | HeyKorea has a spooky Halloween vibe. New icon & splash screen — update now! Thank you for using HeyKorea! We have fixed bugs , update UI, improved a… |
| 2025-11-05 | ios | 2.1.22→2.1.23 | 1 | Thank you for using HeyKorea! We have fixed bugs , update UI, improved and new future (Vocabulary) the app to make it even better. Do you enjoy learn… |
| 2025-11-17→2025-11-19 | android | 2.4.52→2.4.55 | 2 | (trống) |
| 2025-12-19 | android | 2.4.55→2.4.56 | 1 | (trống) |
| 2025-12-21 | ios | 2.1.23→2.4.58 | 1 | Christmas Update Discover HeyKorea’s special Christmas event: Decorate your Christmas tree with cute, festive items Unlock exclusive holiday rewards… |
| 2026-01-01→2026-01-29 | android | 2.4.58→2.4.62 | 3 | (trống) |
| 2026-01-09→2026-01-14 | ios | 2.4.58→2.4.60 | 2 | Thank you for using HeyKorea! We have fixed bugs , update UI, improved and new future (Vocabulary) the app to make it even better. Do you enjoy learn… |
| 2026-02-07 | android | 2.4.62→2.4.63 | 1 | (trống) |
| 2026-02-09 | android | 2.4.63→2.5.0 | 1 | Learn Korean while unlocking good luck.<br>Spring fortune draw: Discover your Korean learning journey today.<br>Festive interface: A fresh seasonal l… |
| 2026-02-25 | ios | 2.4.60→2.5.0 | 1 | Learn Korean while unlocking good luck. Spring fortune draw: Discover your Korean learning journey today. Festive interface: A fresh seasonal look to… |
| 2026-02-28 | android | 2.5.0→2.5.1 | 1 | (trống) |
| 2026-03-03→2026-04-09 | ios | 2.5.0→2.5.4 | 4 | Thank you for using HeyKorea! We have fixed bugs , update UI, improved and new future (Vocabulary) the app to make it even better. Do you enjoy learn… |
| 2026-03-30 | android | 2.5.1→2.5.2 | 1 | <br>We update the app regularly to provide you with the best learning experience. Please upgrade to the new version with new improvements. Thank you… |
| 2026-04-26→2026-07-31 | android | 2.5.2→2.6.3 | 7 | HeyKorea – New Version is here!<br>EXO Concert Fever Event: Complete fun K-pop lessons, fill out the form, and receive gifts to support your idols!<b… |
| 2026-04-26 | ios | 2.5.4→2.5.5 | 1 | HeyKorea – New Version is here! EXO Concert Fever Event: Complete interesting K-pop lessons, fill in the form, and get gifts to support your idols! M… |
| 2026-05-12→2026-07-10 | ios | 2.5.5→2.6.2 | 8 | HeyKorea – New Version is here! EXO Concert Fever Event: Complete fun K-pop lessons, fill out the form, and receive gifts to support your idols! Majo… |

### Đổi tên / subtitle / category

| Ngày | Platform | Field | Trước | Sau |
|---|---|---|---|---|
| 2025-03-24 | ios | subtitle | Learn Korean for beginners! | Hangeul & Korean vocabulary |
| 2025-09-04 | android | name | Learn basic Korean - HeyKorea | Learn Korean, Hangul: HeyKorea |
| 2025-10-16 | ios | name | Learn basic Korean - HeyKorea | Learn Korean, Hangul: HeyKorea |

### Top IAP iOS mới nhất (snapshot 2026-07-28, 10 IAP)

Forever Premium Welcome — $42.99; Forever Premium Holiday — $39.99; HeyKorea Lifetime Standard — $45.99; HeyKorea 3-months Standard — $29.99 (P3M); 6-months Premium Standard — $29.99 (P6M); HeyKorea 3-months Subscription — $16.99 (P3M); 12-month Subscription Holiday — $33.99 (P1Y); 12-month Subscription Standard — $35.99 (P1Y); HeySpeak 12months Subscription — $39.99 (P1Y); HeyKorea Lifetime Special — $36.99

Snapshot IAP: 126 (chỉ đổi thứ tự: 106, có đổi giá: 8, có vào/ra top: 13).

#### Thay đổi giá / vào-ra top IAP (20 lần)

| Ngày | Thay đổi |
|---|---|
| 2025-01-03 | Thêm vào top: HeyKorea 3-months Standard $16.99 |
| 2025-02-14 | Thêm vào top: HeyCombo 12months Subscription $29.99; HeyCombo 12months Subscription $39.99; HeyCombo 12months Subscription $22.99; HeyCombo 12months Subscription $79.99 · Rời top: Forever Premium Welcome $19.99 |
| 2025-03-12 | Đổi giá: Forever Premium Holiday $27.99→$32.99; HeyKorea Lifetime Standard $32.99→$39.99; 12-month Subscription Holiday $21.99→$25.99; HeyKorea 3-months Standard $16.99→$21.99 · Thêm vào top: HeyCombo 6-months Subscription $69.99; HeySpeak 6-months Subscription $51.99; HeyCombo 3months Subscription $36.99; HeySpeak 3-months Subscription $24.99 · Rời top: HeyCombo 12months Subscription $29.99; Hey… |
| 2025-04-02 | Thêm vào top: HeySpeak 12months Subscription $24.99 · Rời top: HeySpeak 3-months Subscription $24.99 |
| 2025-06-20 | Thêm vào top: 12-month Subscription Standard $29.99 · Rời top: HeyCombo 3months Subscription $36.99 |
| 2025-07-11 | Thêm vào top: Forever Premium Welcome $35.99 · Rời top: HeySpeak 6-months Subscription $51.99 |
| 2025-08-06 | Đổi giá: Forever Premium Holiday $32.99→$36.99; HeyKorea Lifetime Standard $39.99→$41.99; Forever Premium Welcome $35.99→$38.99 |
| 2025-08-08 | Đổi giá: 12-month Subscription Holiday $25.99→$32.99; 12-month Subscription Standard $29.99→$34.99; HeyKorea 3-months Standard $21.99→$25.99; HeySpeak 12months Subscription $24.99→$31.99 |
| 2025-10-02 | Thêm vào top: HeyKorea Lifetime Special $27.99 · Rời top: HeyCombo 6-months Subscription $69.99 |
| 2025-10-16 | Thêm vào top: HeyCombo 6-months Subscription $69.99; HeySpeak 6-months Subscription $51.99; HeyCombo 3months Subscription $36.99; HeySpeak 3-months Subscription $24.99; HeyCombo 12months Subscription $49.99; HeyCombo 12months Subscription $59.99; HeyCombo 12months Subscription $39.99; HeyCombo 12months Subscription $79.99; HeyCombo 6-months Subscription $36.99; HeyCombo 6-months Subscription $34.… |
| 2025-10-17 | Thêm vào top: Forever Premium Welcome $38.99; Forever Premium Holiday $36.99; HeyKorea Lifetime Standard $41.99; HeyKorea 3-months Standard $25.99; 6-months Premium Standard $22.99; HeyKorea 3-months Subscription $16.99; 12-month Subscription Standard $34.99; HeySpeak 12months Subscription $31.99; 12-month Subscription Holiday $32.99; HeyKorea Lifetime Special $27.99 · Rời top: HeyCombo 6-months… |
| 2025-11-27 | Đổi giá: HeyKorea Lifetime Special $27.99→$35.99 |
| 2025-12-04 | Đổi giá: Forever Premium Holiday $36.99→$42.99; HeyKorea Lifetime Standard $41.99→$47.99; Forever Premium Welcome $38.99→$44.99; 6-months Premium Standard $22.99→$29.99; HeyKorea 3-months Standard $25.99→$29.99; 12-month Subscription Holiday $32.99→$37.99; 12-month Subscription Standard $34.99→$39.99; HeySpeak 12months Subscription $31.99→$45.99; HeyKorea Lifetime Special $35.99→$37.99 |
| 2025-12-18 | Đổi giá: Forever Premium Holiday $42.99→$38.99; HeyKorea Lifetime Standard $47.99→$43.99; Forever Premium Welcome $44.99→$40.99; HeyKorea 3-months Standard $29.99→$27.99; 12-month Subscription Holiday $37.99→$34.99; 12-month Subscription Standard $39.99→$36.99; HeySpeak 12months Subscription $45.99→$38.99; HeyKorea Lifetime Special $37.99→$34.99 |
| 2026-04-02 | Đổi giá: Forever Premium Holiday $38.99→$39.99; HeyKorea Lifetime Standard $43.99→$45.99; Forever Premium Welcome $40.99→$42.99; HeyKorea Lifetime Special $34.99→$36.99 |
| 2026-04-05 | Đổi giá: HeyKorea 3-months Standard $27.99→$29.99; HeySpeak 12months Subscription $38.99→$39.99; 12-month Subscription Standard $36.99→$35.99; 12-month Subscription Holiday $34.99→$33.99 |
| 2026-04-11 | Thêm vào top: HeyCombo 6-months Subscription $69.99 · Rời top: HeyKorea 3-months Subscription $16.99 |
| 2026-04-15 | Thêm vào top: HeyKorea 3-months Subscription $16.99 · Rời top: HeyCombo 6-months Subscription $69.99 |
| 2026-04-20 | Thêm vào top: HeyCombo 6-months Subscription $69.99; HeySpeak 6-months Subscription $51.99; HeyCombo 3months Subscription $36.99; HeySpeak 3-months Subscription $24.99; HeyCombo 12months Subscription $49.99; HeyCombo 12months Subscription $59.99; HeyCombo 12months Subscription $39.99; HeyCombo 12months Subscription $79.99; HeyCombo 6-months Subscription $36.99; HeyCombo 6-months Subscription $34.… |
| 2026-04-21 | Thêm vào top: Forever Premium Welcome $42.99; Forever Premium Holiday $39.99; HeyKorea Lifetime Standard $45.99; HeyKorea 3-months Standard $29.99; 6-months Premium Standard $29.99; HeyKorea 3-months Subscription $16.99; HeySpeak 12months Subscription $39.99; 12-month Subscription Holiday $33.99; 12-month Subscription Standard $35.99; HeyKorea Lifetime Special $36.99 · Rời top: HeyCombo 6-months… |

### In-App Events iOS (18 event)

| Bắt đầu | Kết thúc | Loại | Tên | Subtitle |
|---|---|---|---|---|
| 2025-01-17 | 2025-02-13 | SPECIAL EVENT | HeyKorea's Lunar New Year Gift | Learn Korean & Explore Lunar New Year culture |
| 2025-03-14 | 2025-04-14 | MAJOR UPDATE | New! HeySpeak AI Course! | 15 minutes/day: Smart communication with AI |
| 2025-03-20 | 2025-04-20 | MAJOR UPDATE | Special! HeySpeak AI Gift | Upgrade your Korean communication with AI |
| 2025-06-04 | 2025-07-05 | MAJOR UPDATE | Comprehensive Korean Alphabet! | Learn deeply, remember longer – Korean alphabet! |
| 2025-07-11 | 2025-07-30 | SPECIAL EVENT | Idol’s Call – Speak Korean Now | Learn Korean to understand your idol |
| 2025-08-16 | 2025-09-16 | SPECIAL EVENT | Back to School with HeyKorea | Level Up Your Korean This Semester |
| 2025-09-20 | 2025-10-21 | SPECIAL EVENT | HeyKorea’s 5th Birthday Party | Birthday – gifts galore |
| 2025-10-01 | 2025-10-30 | SPECIAL EVENT | Happy Moon Festival | The vibrant Mid-Autumn season has arrived |
| 2025-10-21 | 2025-11-21 | SPECIAL EVENT | Halloween Candy Hunt | Trick or Treat – Collect candy, win rewards |
| 2025-11-25 | 2025-12-07 | SPECIAL EVENT | Get Your Black Friday Gift | Black Friday – Unlock Your Big Reward |
| 2025-12-13 | 2025-12-30 | SPECIAL EVENT | Christmas Magic with HeyKorea | Decorate the Tree, Get Your Gift Fast |
| 2025-12-29 | 2026-01-18 | SPECIAL EVENT | New Learning Goal 2026 | A Joyful Start to a New Journey |
| 2026-02-09 | 2026-03-01 | SPECIAL EVENT | Explore Lunar New Year | New Year Fortune Culture & Good Luck |
| 2026-03-14 | 2026-04-14 | SPECIAL EVENT | Korea in Cherry Blossom Season | Learn Korean Fast for Travel |
| 2026-05-21 | 2026-06-21 | MAJOR UPDATE | Kpop Korean Course | Learn with your favorite culture |
| 2026-06-13 | 2026-07-14 | SPECIAL EVENT | Try New Lessons | Level Up Your Korean |
| 2026-06-20 | 2026-07-21 | SPECIAL EVENT | Get Jindo's Summer Gift | Level Up Your Korean |
| 2026-07-10 | 2026-08-10 | SPECIAL EVENT | Learn Korean Through Sports | Turn Your Passion into Motivation |

## Learn Korean - Beginners

Downloads toàn kỳ (download_rev): 531,175 — Revenue: 3,733.09 USD. Tên gốc: Learn Korean - Beginners (android)

### Version (16 lần: iOS 0, Android 16)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-02-08→2025-02-14 | android | 5.8.10→5.9.1 | 2 | (trống) |
| 2025-03-31 | android | 5.9.1→5.9.2 | 1 | (trống) |
| 2025-06-08 | android | 5.9.2→5.9.6 | 1 | (trống) |
| 2025-07-26 | android | 5.9.6→5.9.22 | 1 | (trống) |
| 2025-08-22 | android | 5.9.22→5.9.23 | 1 | (trống) |
| 2025-09-12 | android | 5.9.23→5.9.24 | 1 | (trống) |
| 2025-11-12 | android | 5.9.24→5.9.30 | 1 | (trống) |
| 2025-12-08→2025-12-19 | android | 5.9.30→5.9.35 | 2 | (trống) |
| 2026-02-12 | android | 5.9.35→5.9.37 | 1 | (trống) |
| 2026-03-06 | android | 5.9.37→5.9.39 | 1 | (trống) |
| 2026-04-14→2026-04-23 | android | 5.9.39→6.0.5 | 2 | (trống) |
| 2026-05-12→2026-05-30 | android | 6.0.5→6.0.15 | 2 | (trống) |

## **Migii TOPIK** [Migii]

Downloads toàn kỳ (download_rev): 272,707 — Revenue: 60,303.67 USD. Tên gốc: Migii TOPIK 1-6 & EPS TOPIK (android); Migii TOPIK 1-6 & EPS TOPIK (ios)

### Version (140 lần: iOS 82, Android 58)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-02→2025-01-10 | ios | 1.9.32→1.9.34 | 2 | We have fixed bugs and updated the interface to provide a better experience for users. |
| 2025-01-10→2025-01-21 | android | 1.9.32→1.9.34 | 2 | (trống) |
| 2025-01-21 | ios | 1.9.34→1.9.40 | 1 | We have updated the interface, added the Lunar New Year event, and fixed bugs to provide a better experience for users. |
| 2025-01-22 | ios | 1.9.40→1.9.41 | 1 | We have updated the Lunar New Year event, and fixed bugs to provide a better experience for users. |
| 2025-02-05→2025-02-13 | android | 1.9.34→1.9.43 | 2 | (trống) |
| 2025-02-05 | ios | 1.9.41→1.9.42 | 1 | We have updated UI, and fixed bugs to provide a better experience for users. |
| 2025-02-10 | ios | 1.9.42→1.9.43 | 1 | We have fixed bugs to provide a better experience for users. |
| 2025-02-13 | ios | 1.9.43→1.9.44 | 1 | We have changed screenshots and fixed bugs to provide a better experience for users. |
| 2025-02-18 | ios | 1.9.44→1.9.45 | 1 | We have updated the exam schedule information, added official exams, and fixed bugs to provide a better experience for users. |
| 2025-03-10→2025-03-12 | ios | 1.9.45→1.9.47 | 2 | We have fixed bugs to provide a better experience for users. |
| 2025-03-12→2025-03-26 | android | 1.9.43→1.9.48 | 2 | (trống) |
| 2025-03-13 | ios | 1.9.47→1.9.48 | 1 | We have updated the exam questions and fixed bugs to provide a better experience for users. |
| 2025-03-26 | ios | 1.9.48→1.9.49 | 1 | We have fixed bugs to provide a better experience for users. |
| 2025-04-09→2025-04-29 | android | 1.9.48→1.9.53 | 3 | (trống) |
| 2025-04-17 | ios | 1.9.49→1.9.51 | 1 | We have just updated the interface and fixed some bugs to provide a better user experience. |
| 2025-04-22→2025-05-12 | ios | 1.9.51→1.9.54 | 3 | We have just fixed some bugs to provide a better user experience. |
| 2025-05-15→2025-05-30 | android | 1.9.53→1.9.61 | 4 | (trống) |
| 2025-05-19 | ios | 1.9.54→1.9.55 | 1 | We have just updated the app interface and fixed some bugs to provide a better user experience. |
| 2025-05-22 | ios | 1.9.55→1.9.57 | 1 | We have just updated the screenshots. |
| 2025-05-23 | ios | 1.9.57→1.9.60 | 1 | We have just fixed some bugs and added a chat feature to the app to provide users with a better experience. |
| 2025-05-31 | ios | 1.9.60→1.9.61 | 1 | We have just fixed some bugs to provide users with a better experience. |
| 2025-06-06→2025-06-25 | android | 1.9.61→1.9.66 | 3 | (trống) |
| 2025-06-06 | ios | 1.9.61→1.9.63 | 1 | We have just updated some new exam questions and fixed bugs to provide a better experience for our users. |
| 2025-06-09 | ios | 1.9.63→1.9.64 | 1 | We have just added some new TOPIK EPS exam questions. |
| 2025-06-18→2025-06-25 | ios | 1.9.64→1.9.66 | 2 | We have just fixed some bugs to provide a better experience for our users. |
| 2025-07-04→2025-07-24 | android | 1.9.66→1.9.75 | 2 | (trống) |
| 2025-07-05 | ios | 1.9.66→1.9.67 | 1 | We’ve just added the writing evaluation feature for question 53. |
| 2025-07-11 | ios | 1.9.67→1.9.68 | 1 | We have just introduced a new online mock test function to make the user experience even better. |
| 2025-07-15 | ios | 1.9.68→1.9.69 | 1 | We have just updated the scoring for writing question 54. |
| 2025-07-16→2025-07-21 | ios | 1.9.69→1.9.73 | 2 | We have just fixed some issues to provide a better experience for our users. |
| 2025-07-24 | ios | 1.9.73→1.9.74 | 1 | We have just updated the exam questions to provide a better experience for our users. |
| 2025-07-26→2025-08-05 | ios | 1.9.74→1.9.76 | 2 | We have just fixed some bugs to provide a better experience for our users. |
| 2025-08-04→2025-08-26 | android | 1.9.75→1.9.81 | 5 | (trống) |
| 2025-08-10 | ios | 1.9.76→1.9.77 | 1 | We have just updated the Online Mock Test feature. |
| 2025-08-12 | ios | 1.9.77→1.9.78 | 1 | We have just fixed some bugs to provide a better experience for our users. |
| 2025-08-21→2025-08-24 | ios | 1.9.78→1.9.80 | 2 | We have just fixed some bugs and added some new features to provide a better experience for our users. |
| 2025-08-28 | ios | 1.9.80→1.9.81 | 1 | We have just updated the online mock test event. |
| 2025-09-04→2025-09-29 | android | 1.9.81→1.9.87 | 6 | (trống) |
| 2025-09-04→2025-09-10 | ios | 1.9.81→1.9.83 | 2 | We have just fixed bugs to provide a better user experience. |
| 2025-09-15 | ios | 1.9.83→1.9.84 | 1 | We have just updated the interface to give users a better experience. |
| 2025-09-17 | ios | 1.9.84→1.9.85 | 1 | We have just fixed some bugs to give users a better experience. |
| 2025-09-19 | ios | 1.9.85→1.9.86 | 1 | We have just updated some features to bring a better experience to users. |
| 2025-09-28 | ios | 1.9.86→1.9.87 | 1 | We have just fixed some bugs to provide a better experience for our users. |
| 2025-10-02→2025-10-24 | android | 1.9.87→1.9.91 | 4 | (trống) |
| 2025-10-02 | ios | 1.9.87→1.9.88 | 1 | We have just added the online mock test event and fixed bugs to provide users with a better experience. |
| 2025-10-09 | ios | 1.9.88→1.9.89 | 1 | We have just updated the event and fixed some bugs to bring users a better experience. |
| 2025-10-15 | ios | 1.9.89→1.9.90 | 1 | We have just added a new feature to bring a more enjoyable experience to our users. |
| 2025-10-26→2026-04-26 | ios | 1.9.90→2.0.3 | 20 | We have just updated the interface to make it more engaging for users. |
| 2025-11-10 | android | 1.9.91→1.9.92 | 1 | (trống) |
| 2025-12-19→2025-12-22 | android | 1.9.92→1.9.95 | 2 | (trống) |
| 2026-01-05→2026-01-26 | android | 1.9.95→1.9.101 | 4 | (trống) |
| 2026-02-04→2026-02-13 | android | 1.9.101→1.9.103 | 2 | (trống) |
| 2026-03-12→2026-03-23 | android | 1.9.103→1.10.3 | 3 | (trống) |
| 2026-04-03→2026-04-27 | android | 1.10.3→2.0.3 | 3 | (trống) |
| 2026-05-08→2026-05-26 | android | 2.0.3→2.0.7 | 2 | (trống) |
| 2026-05-09→2026-07-27 | ios | 2.0.3→2.0.19 | 16 | We have just fixed bugs to provide a better user experience. |
| 2026-06-02→2026-06-27 | android | 2.0.7→2.0.13 | 5 | (trống) |
| 2026-07-06→2026-07-22 | android | 2.0.13→2.0.19 | 3 | (trống) |

### Đổi tên / subtitle / category

| Ngày | Platform | Field | Trước | Sau |
|---|---|---|---|---|
| 2025-08-12 | ios | subtitle | Voca, grammar, and mock tests | Vocab, grammar, and mock tests |

### Top IAP iOS mới nhất (snapshot 2026-07-27, 10 IAP)

Migii TOPIK practice TOPIK — $59.99; Migii TOPIK practice TOPIK (6 Month) — $23.99 (P6M); Migii TOPIK practice TOPIK (Annual) — $26.99 (P1Y); Migii TOPIK premium (Annual) — $32.99 (P1Y); Migii TOPIK practice TOPIK (Annual) — $35.99 (P1Y); Migii TOPIK practice TOPIK (Annual) — $30.99 (P1Y); Migii TOPIK premium — $44.99; Migii TOPIK practice TOPIK — $44.99; Migii TOPIK practice TOPIK (Quarterly) — $14.99 (P3M); Migii TOPIK mia 100 turns — $22.99

Snapshot IAP: 88 (chỉ đổi thứ tự: 76, có đổi giá: 4, có vào/ra top: 8).

#### Thay đổi giá / vào-ra top IAP (12 lần)

| Ngày | Thay đổi |
|---|---|
| 2025-07-16 | Đổi giá: Migii TOPIK AI - miA 25 uses $19.99→$13.99 |
| 2025-09-08 | Đổi giá: Migii TOPIK practice TOPIK $59.99→$49.99 |
| 2025-11-24 | Thêm vào top: Migii TOPIK miA Pro Holiday $20.99; Migii TOPIK miA Holiday $14.99 · Rời top: Migii TOPIK AI - miA 25 uses $13.99 |
| 2026-02-09 | Thêm vào top: Migii Video Learning - 50 $5.99; Migii Video Learning - 25 $2.99 · Rời top: Migii TOPIK miA Pro Holiday $20.99; Migii TOPIK miA Holiday $14.99 |
| 2026-03-09 | Thêm vào top: Migii TOPIK practice TOPIK $44.99 · Rời top: Migii Video Learning - 25 $2.99 |
| 2026-03-16 | Thêm vào top: TOPIK 105 Prediction - Exam Test $2.99 · Rời top: Migii Video Learning - 50 $5.99 |
| 2026-04-05 | Đổi giá: TOPIK 105 Prediction - Exam Test $2.99→$3.99 |
| 2026-04-14 | Thêm vào top: Migii TOPIK EPS 1 Year $17.00; Migii TOPIK EPS 1 Year $14.00; Migii TOPIK EPS Half Year $12.00; Migii TOPIK EPS $33.99 · Rời top: Migii TOPIK practice TOPIK (Annual) $30.99; Migii TOPIK premium $44.99; Migii TOPIK practice TOPIK (Quarterly) $14.99; TOPIK 105 Prediction - Exam Test $3.99 |
| 2026-04-20 | Thêm vào top: Migii TOPIK practice TOPIK (Annual) $30.99; Migii TOPIK premium $44.99; Migii TOPIK practice TOPIK (Quarterly) $14.99 · Rời top: Migii TOPIK EPS 1 Year $14.00; Migii TOPIK EPS Half Year $12.00; Migii TOPIK EPS $33.99 |
| 2026-04-27 | Thêm vào top: TOPIK Prediction - Exam Test $2.99 · Rời top: Migii TOPIK EPS 1 Year $17.00 |
| 2026-05-18 | Thêm vào top: Migii TOPIK mia 100 turns $22.99 · Rời top: TOPIK Prediction - Exam Test $2.99 |
| 2026-06-09 | Đổi giá: Migii TOPIK practice TOPIK $49.99→$59.99 |

### In-App Events iOS (4 event)

| Bắt đầu | Kết thúc | Loại | Tên | Subtitle |
|---|---|---|---|---|
| 2024-12-23 | 2025-01-01 | SPECIAL EVENT | RECAP 2024 | Looking Back on 2024 |
| 2025-05-22 | 2025-05-27 | SPECIAL EVENT | MIGII’S 3RD BIRTHDAY | Migii’s birthday – Gifts for my love! |
| 2026-02-15 | 2026-02-26 | SPECIAL EVENT | Happy Lunar New Year! | Wishing you energy & progress in Korean! |
| 2026-03-18 | 2026-03-25 | SPECIAL EVENT | TOPIK Arena: Season 1 | Mar 20–22: Real exam simulation! |

## FunPik - Learn Korean & TOPIK

Downloads toàn kỳ (download_rev): 214,399 — Revenue: 12,089.41 USD. Tên gốc: FunPik - Learn Korean & TOPIK (android); FunPik - Learn Korean & TOPIK (ios)

### Version (119 lần: iOS 69, Android 50)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-04→2025-01-10 | ios | 2.22.7→2.23.22 | 2 | [V2.23] - Please link your account when logging in as a guest! - We’ve made the Challenge Mode screen even more fun! - App performance has been upgra… |
| 2025-01-10 | android | 2.22.7→2.23.22 | 1 | [V2.23]<br>- Please link your account when logging in as a guest!<br>- We’ve made the Challenge Mode screen even more fun!<br>- App performance has b… |
| 2025-02-17→2025-02-21 | ios | 2.23.22→3.0.66 | 2 | [3.0] Update!! - Main UI overhaul - Learning analytics - Learning assistant to aid learning - Added rewards for all quests |
| 2025-02-21 | android | 2.23.22→3.0.66 | 1 | [3.0] Update!!<br>- Main UI overhaul<br>- Learning analytics<br>- Learning assistant to aid learning<br>- Added rewards for all quests |
| 2025-02-27→2025-02-28 | ios | 3.0.66→3.1.31 | 2 | [V3.1] Update!! - Global Chat Added Check out what your FunPik friends are up to! (Or: See what's happening with your FunPik friends!) - Premium Disc… |
| 2025-02-28 | android | 3.0.66→3.1.32 | 1 | (trống) |
| 2025-03-08 | ios | 3.1.31→3.2.18 | 1 | [V3.2] Update!! - Guild Revamp! - Two New Games Updated! - Share Your Skills! - Easily Check FAQs! - Skin Upgrade! |
| 2025-03-11 | ios | 3.2.18→3.2.25 | 1 | [V3.2] Update!! - Guild Revamp! - Two New Games Updated! - Share Your Skills! - Easily Check FAQs! - Skin Upgrade! - Minor Bugfix |
| 2025-03-12 | android | 3.1.32→3.2.32 | 1 | [V3.2.32] Update!!<br>- Store<br> - Added 10 new skins<br>- Limited Edition Skins<br>- Guild Market<br> - Added items based on Market Level:<br>- Dai… |
| 2025-03-13 | ios | 3.2.25→3.2.32 | 1 | [V3.2.32] Update!! - Store - Added 10 new skins - Limited Edition Skins - Guild Market - Added items based on Market Level: - Daily Ranking Rewards C… |
| 2025-03-14 | ios | 3.2.32→3.3.6 | 1 | [3.3] Update!! - Learning pattern revamp - Beginner vocabulary - Treasure learning point change - Before change (Having all treasures at max level: 2… |
| 2025-03-17 | ios | 3.3.6→3.3.8 | 1 | [3.3.8] Update - All quest rewards and daily content are now accessible for free after watching an advertisement. - Added tiered rewards for completi… |
| 2025-03-21 | android | 3.2.32→3.4.14 | 1 | [3.4] Update!!!<br>- Nickname change available<br>- Friend feature added<br>- New game added<br>- Gold bar purchase 1+1 event<br>- Level-up reward po… |
| 2025-03-21 | ios | 3.3.8→3.4.14 | 1 | [3.4] Update!!! - Nickname change available - Friend feature added - New game added - Gold bar purchase 1+1 event - Level-up reward policy changed -… |
| 2025-03-24 | ios | 3.4.14→3.4.17 | 1 | [3.4.17] Update!!! - Start Study Dialog UI Update - Added Achievements 12 - Minor Bugfix |
| 2025-03-26 | android | 3.4.14→3.4.19 | 1 | [3.4.19] Update!!!<br>- Quest UI Update<br>- Minor UI Update |
| 2025-03-26 | ios | 3.4.17→3.4.19 | 1 | [3.4.19] Update!!! - Quest UI Update - Minor UI Update |
| 2025-03-29 | ios | 3.4.19→3.5.9 | 1 | [3.5.9] Update!!! ■ Learning Analysis Learning Assistant is Available ■ Added Intimacy Information ■ VOD, SHOP Location Moved ■ Friend Awakening Feat… |
| 2025-04-01 | ios | 3.5.9→3.5.21 | 1 | [3.5.21] Update!!! ■ Added new game patterns. ■ Added first purchase reward for the first cash item purchase. ■ App stabilization. |
| 2025-04-04 | android | 3.4.19→3.6.8 | 1 | [Update] 3.6.8!!!<br>Spring has arrived and FunPik is refreshed with a new look!<br><br>■ Main / Game UI changes and improvements<br>■ New games: Ass… |
| 2025-04-04 | ios | 3.5.21→3.6.8 | 1 | [Update] 3.6.8!!! Spring has arrived and FunPik is refreshed with a new look! ■ Main / Game UI changes and improvements ■ New games: Associative Quiz… |
| 2025-04-09 | android | 3.6.8→3.6.16 | 1 | ■ Changed game selection screen<br>■ Event quests<br>■ Applied experience upon game completion |
| 2025-04-09 | ios | 3.6.8→3.6.15 | 1 | [3.6.15] Update!!! ■ Changed game selection screen ■ Event quests ■ Applied experience upon game completion |
| 2025-04-14 | ios | 3.6.15→3.7.23 | 1 | ■ Add Conversation Quiz ■ Change VOD Screen ■ Adjust Game Balance ■ Check Event on Main Screen |
| 2025-04-15 | android | 3.6.16→3.7.27 | 1 | ■ New Conversation Quiz <br> Learn real Korean through fun comic-style games!<br>■ Updated VOD Screen <br> Find the VOD you want faster. Not sure wha… |
| 2025-04-15 | ios | 3.7.23→3.7.27 | 1 | ■ New Conversation Quiz Learn real Korean through fun comic-style games! ■ Updated VOD Screen Find the VOD you want faster. Not sure what to watch? C… |
| 2025-04-18 | android | 3.7.27→3.8.8 | 1 | ■ Learning Hangeul more easily and quickly!<br>Will be able to learn quickly without speaking steps in Hangeul learning.<br>Upgrade speaking lessons… |
| 2025-04-18 | ios | 3.7.27→3.8.8 | 1 | ■ Learning Hangeul more easily and quickly! Will be able to learn quickly without speaking steps in Hangeul learning. Upgrade speaking lessons will b… |
| 2025-04-25 | android | 3.8.8→3.9.7 | 1 | ■ New Reward for First-Time Users <br>Get a special gift when you start FunPik — including learning boosts and ginseng!<br><br>■ &quot;Completed&quot… |
| 2025-04-25 | ios | 3.8.8→3.9.7 | 1 | ■ New Reward for First-Time Users Get a special gift when you start FunPik — including learning boosts and ginseng! ■ "Completed" Study Mark Easily c… |
| 2025-05-02 | android | 3.9.7→3.10.2 | 1 | ■ New Level-Up Bonus! <br>Earn special rewards every 5 levels. <br>Let’s keep leveling up!<br><br>■ New Skins Added! <br>Unlock new skins by reaching… |
| 2025-05-02 | ios | 3.9.7→3.10.2 | 1 | ■ New Level-Up Bonus! Earn special rewards every 5 levels. Let’s keep leveling up! ■ New Skins Added! Unlock new skins by reaching levels. Collect sk… |
| 2025-05-19 | android | 3.10.2→3.11.6 | 1 | ■ Multilingual Expansion!<br>4 new languages have been added!<br>More languages are coming soon—stay tuned!<br>You can change your language in Settin… |
| 2025-05-20 | ios | 3.10.2→3.11.6 | 1 | ■ Multilingual Expansion! 4 new languages have been added! More languages are coming soon—stay tuned! You can change your language in Settings. ■ Mor… |
| 2025-05-30 | android | 3.11.6→3.12.9 | 1 | ■ Smarter, friendlier alerts!<br>Level-ups, rewards, and other important notifications<br>are now clearer and easier to see.<br>Don’t miss a thing wi… |
| 2025-05-31 | ios | 3.11.6→3.12.9 | 1 | ■ Smarter, friendlier alerts! Level-ups, rewards, and other important notifications are now clearer and easier to see. Don’t miss a thing with our im… |
| 2025-06-05 | android | 3.12.9→3.12.18 | 1 | ■ We’ve improved the app’s usability. We’ll continue working to provide a more stable experience. |
| 2025-06-05 | ios | 3.12.9→3.12.18 | 1 | ■ We’ve improved the app’s usability. We’ll continue working to provide a more stable experience. |
| 2025-06-17 | android | 3.12.18→3.13.10 | 1 | ■ FunPik has transitioned to a membership-based service.<br>7-day free trial for all users!<br>Experience high-quality learning content and various f… |
| 2025-06-17 | ios | 3.12.18→3.13.10 | 1 | ■ FunPik has transitioned to a membership-based service. 7-day free trial for all users! Experience high-quality learning content and various feature… |
| 2025-06-21 | ios | 3.13.10→3.13.22 | 1 | ■ 7 Days Free for All Users As a thank-you to our FunPik users, we're giving everyone 7 days of free membership! Enjoy all features for learning and… |
| 2025-06-27 | android | 3.13.10→3.14.3 | 1 | ■ The main screen has been updated!<br>You can now check your learning progress right away.<br>Features like Learning Analysis, TEST, and Study Helpe… |
| 2025-06-27 | ios | 3.13.22→3.14.3 | 1 | ■ The main screen has been updated! You can now check your learning progress right away. Features like Learning Analysis, TEST, and Study Helper are… |
| 2025-06-30 | ios | 3.14.3→3.14.6 | 1 | ■ We’ve improved the app’s usability. We’ll continue working to provide a more stable experience. |
| 2025-07-04 | android | 3.14.3→3.14.13 | 1 | ■ TEST Feature Upgraded!<br>∙ Experience a more realistic TOPIK mock test.<br>∙ Writing section now includes scoring and feedback from real teachers!… |
| 2025-07-07 | ios | 3.14.6→3.14.13 | 1 | ■ TEST Feature Upgraded! ∙ Experience a more realistic TOPIK mock test. ∙ Writing section now includes scoring and feedback from real teachers! ■ Enh… |
| 2025-07-12 | ios | 3.14.13→3.15.6 | 1 | ■ Push Notifications Now Available! ∙ Get helpful learning tips and updates via push notifications. ■ K-info Launched! ∙ Practical guides for living… |
| 2025-07-15 | ios | 3.15.6→3.16.2 | 1 | ■ We’ve improved the app’s usability. We’ll continue working to provide a more stable experience. |
| 2025-07-18 | android | 3.14.13→3.16.8 | 1 | ■ New Learning Challenge Feature!<br>∙ A new challenge feature is now in the Study Helper.<br>∙ Choose a challenge and complete it within 7 days to e… |
| 2025-07-18 | ios | 3.16.2→3.16.8 | 1 | ■ New Learning Challenge Feature! ∙ A new challenge feature is now in the Study Helper. ∙ Choose a challenge and complete it within 7 days to earn a… |
| 2025-07-23 | ios | 3.16.8→3.16.10 | 1 | ■ We’ve improved the app’s usability. We’ll continue working to provide a more stable experience. |
| 2025-07-25 | android | 3.16.8→3.17.4 | 1 | ■ K-Life Community Hub Open!<br>∙ You can now browse and join K-Life gatherings both in Korea and abroad.<br><br>■ Enhanced Learning Analysis<br>∙ Ch… |
| 2025-07-25 | ios | 3.16.10→3.17.4 | 1 | ■ K-Life Community Hub Open! ∙ You can now browse and join K-Life gatherings both in Korea and abroad. ■ Enhanced Learning Analysis ∙ Check your TOPI… |
| 2025-07-30 | ios | 3.17.4→3.17.13 | 1 | ■ Friend Invitation System Launched! ∙ Share the joy of learning Korean with your friends. ∙ Invite friends and receive special rewards! ■ We’ve impr… |
| 2025-08-01 | android | 3.17.4→3.18.5 | 1 | ■ New Learning/VOD List Design!<br>∙ Easily check your progress and ownership for each course.<br>∙ VODs are now categorized by type!<br>∙ Select the… |
| 2025-08-02 | ios | 3.17.13→3.18.5 | 1 | ■ New Learning/VOD List Design! ∙ Easily check your progress and ownership for each course. ∙ VODs are now categorized by type! ∙ Select the course y… |
| 2025-08-07→2025-08-08 | ios | 3.18.5→3.19.8 | 2 | ■ We’ve improved the app’s usability. We’ll continue working to provide a more stable experience. |
| 2025-08-08 | android | 3.18.5→3.19.8 | 1 | ■ We’ve improved the app’s usability. We’ll continue working to provide a more stable experience. |
| 2025-08-18 | android | 3.19.8→3.20.5 | 1 | <br>■ Wallet feature is now available!<br>∙ Check your wallet from the main screen.<br>∙ Complete quests to earn cash.<br><br>■ Cash Shop feature is… |
| 2025-08-18 | ios | 3.19.8→3.20.5 | 1 | ■ Wallet feature is now available! ∙ Check your wallet from the main screen. ∙ Complete quests to earn cash. ■ Cash Shop feature is now available! ∙… |
| 2025-08-22 | android | 3.20.5→3.21.4 | 1 | <br>■ 5 more languages!<br>∙ Learn Korean in your native language.<br>∙ Now available in Chinese (Simplified), Uzbek, Russian, Thai, and Kazakh.<br><… |
| 2025-08-23 | ios | 3.20.5→3.21.4 | 1 | ■ 5 more languages! ∙ Learn Korean in your native language. ∙ Now available in Chinese (Simplified), Uzbek, Russian, Thai, and Kazakh. ■ TOPIK study… |
| 2025-08-29 | ios | 3.21.4→3.23.5 | 1 | ■ The entire chat has been renewed! ∙ Experience real Korean learning with real-time translation chat, speech input support, and new features like re… |
| 2025-08-30 | android | 3.21.4→3.23.6 | 1 | ■ The entire chat has been renewed!<br>∙ Experience real Korean learning with real-time translation chat, speech input support, and new features like… |
| 2025-08-31 | ios | 3.23.5→3.23.6 | 1 | ■ Guild Shop and Guild Donation restored ■ The entire chat has been renewed! ■ Achievement reward feature added! ■ Special title feature updated! |
| 2025-09-05 | android | 3.23.6→3.24.4 | 1 | <br>■ New dictation game!<br>∙ Listen to words and write them down.<br>∙ Practice listening and writing together to improve your Korean faster.<br><b… |
| 2025-09-08 | ios | 3.23.6→3.24.4 | 1 | ■ New dictation game! ∙ Listen to words and write them down. ∙ Practice listening and writing together to improve your Korean faster. ■ Membership re… |
| 2025-09-16 | android | 3.24.4→3.25.1 | 1 | <br>■ Follower Boost feature added<br>∙ Register your SNS account and increase your followers. Get exposure, push notifications, and rewards.<br><br>… |
| 2025-09-17 | ios | 3.24.4→3.25.1 | 1 | ■ Follower Boost feature added ∙ Register your SNS account and increase your followers. Get exposure, push notifications, and rewards. ■ Cash recharg… |
| 2025-09-22 | android | 3.25.1→3.26.1 | 1 | <br>■ Post Boost feature added!<br>∙ Publish your social media posts and get more engagement.<br>∙ You can use top exposure, push notifications, and… |
| 2025-09-22 | ios | 3.25.1→3.26.0 | 1 | ■ Post Boost feature added! ∙ Publish your social media posts and get more engagement. ∙ You can use top exposure, push notifications, and certified… |
| 2025-09-29 | android | 3.26.1→3.27.0 | 1 | <br>■ Study Abroad Menu Opened<br>∙ If you are interested in studying in Korea, you can find necessary information from admission to preparation proc… |
| 2025-09-30 | ios | 3.26.0→3.27.0 | 1 | ■ Study Abroad Menu Opened ∙ If you are interested in studying in Korea, you can find necessary information from admission to preparation procedures… |
| 2025-10-31 | android | 3.27.0→3.28.2 | 1 | <br>■ App usability has been improved.<br>∙ We will continue to strive for more stable service in the future. |
| 2025-10-31 | ios | 3.27.0→3.28.2 | 1 | ■ App usability has been improved. ∙ We will continue to strive for more stable service in the future. |
| 2025-11-05 | android | 3.28.2→3.29.9 | 1 | <br>■ The 8th Anniversary Event is here!<br>∙ Enjoy our 80% off special offer (12-month membership, 10,000 Gold Bars, and 50 Test Tickets).<br>∙ SNS… |
| 2025-11-07 | ios | 3.28.2→3.29.91 | 1 | ■ The 8th Anniversary Event is here! ∙ Enjoy our 80% off special offer (12-month membership, 10,000 Gold Bars, and 50 Test Tickets). ∙ SNS and campai… |
| 2025-11-11→2025-11-20 | android | 3.29.9→3.31.5 | 2 | <br>■ App usability has been improved.<br>∙ We will continue to strive for more stable service in the future. |
| 2025-11-11→2025-11-20 | ios | 3.29.91→3.31.5 | 2 | ■ App usability has been improved. ∙ We will continue to strive for more stable service in the future. |
| 2025-11-29 | android | 3.31.5→3.32.1 | 1 | <br>■ 8th Anniversary Event extended by 2 weeks! <br>∙ A 80% discount event is ready. (12-month membership, 10,000 Gold Bars, 50 Test Vouchers) <br>∙… |
| 2025-11-29 | ios | 3.31.5→3.32.1 | 1 | ■ 8th Anniversary Event extended by 2 weeks! ∙ A 80% discount event is ready. (12-month membership, 10,000 Gold Bars, 50 Test Vouchers) ∙ Don't miss… |
| 2025-12-15→2025-12-23 | android | 3.32.1→3.35.2 | 2 | <br>■ App usability has been improved.<br>∙ We will continue to strive for more stable service in the future. |
| 2025-12-16→2025-12-24 | ios | 3.32.1→3.35.2 | 2 | ■ App usability has been improved. ∙ We will continue to strive for more stable service in the future. |
| 2026-01-01 | android | 3.35.2→3.36.1 | 1 | <br>■ Learning Method Has Changed!<br>∙ Join Membership to enjoy unlimited access to all FunPik lessons, VODs, and games.<br>∙ Free users can now try… |
| 2026-01-02 | ios | 3.35.2→3.36.1 | 1 | ■ Learning Method Has Changed! ∙ Join Membership to enjoy unlimited access to all FunPik lessons, VODs, and games. ∙ Free users can now try out conte… |
| 2026-01-06 | android | 3.36.1→3.37.7 | 1 | <br>■ App usability has been improved.<br>∙ We will continue to strive for more stable service in the future. |
| 2026-01-06 | ios | 3.36.1→3.37.7 | 1 | ■ App usability has been improved. ∙ We will continue to strive for more stable service in the future. |
| 2026-01-09 | android | 3.37.7→3.38.2 | 1 | <br>■ K-Food Tournament Game is now open!<br>∙ Learn about Korean food culture in a fun way through the game.<br>∙ To celebrate the launch, you can e… |
| 2026-01-10 | ios | 3.37.7→3.38.2 | 1 | ■ K-Food Tournament Game is now open! ∙ Learn about Korean food culture in a fun way through the game. ∙ To celebrate the launch, you can enjoy the K… |
| 2026-01-17→2026-02-02 | android | 3.38.2→3.71.4 | 3 | <br>■ App usability has been improved.<br>∙ We will continue to strive for more stable service in the future. |
| 2026-01-19→2026-02-02 | ios | 3.38.2→3.71.2 | 3 | ■ App usability has been improved. ∙ We will continue to strive for more stable service in the future. |
| 2026-02-11 | android | 3.71.4→3.72.1 | 1 | <br>■ Improved Learning Environment<br>∙ You can now focus better on your studies.<br><br>■ Revamped Onboarding<br>∙ Setting goals and getting starte… |
| 2026-02-11 | ios | 3.71.2→3.72.1 | 1 | ■ Improved Learning Environment ∙ You can now focus better on your studies. ■ Revamped Onboarding ∙ Setting goals and getting started is now easier.… |
| 2026-02-13→2026-02-23 | android | 3.72.1→3.75.0 | 3 | <br>■ App usability has been improved.<br>∙ We will continue to strive for more stable service in the future. |
| 2026-02-14→2026-02-23 | ios | 3.72.1→3.75.0 | 3 | ■ App usability has been improved. ∙ We will continue to strive for more stable service in the future. |
| 2026-02-27 | android | 3.75.0→5.0.07 | 1 | <br>■ The main screen is now more convenient.<br>■ Select your tier to get recommended lessons tailored to your level.<br>■ Improved so you can see y… |
| 2026-02-27 | ios | 3.75.0→5.0.07 | 1 | ■ The main screen is now more convenient. ■ Select your tier to get recommended lessons tailored to your level. ■ Improved so you can see your learni… |
| 2026-03-10 | android | 5.0.07→5.1.0 | 1 | <br>■ App usability has been improved.<br>∙ We will continue to strive for more stable service in the future. |
| 2026-03-10 | ios | 5.0.07→5.1.0 | 1 | ■ App usability has been improved. ∙ We will continue to strive for more stable service in the future. |
| 2026-04-15 | android | 5.1.0→5.1.4 | 1 | <br>■ Founder Limited Theme Released<br>∙ You can now see the Founder limited theme in chat and rankings.<br>■ Learning progress check feature added<… |
| 2026-04-16 | ios | 5.1.0→5.1.4 | 1 | ■ Founder Limited Theme Released ∙ You can now see the Founder limited theme in chat and rankings. ■ Learning progress check feature added ∙ You can… |
| 2026-06-21 | ios | 5.1.4→5.2.0 | 1 | ■ App usability has been improved. ∙ We will continue to strive for more stable service in the future. |
| 2026-06-23 | android | 5.1.4→5.2.1 | 1 | <br>■ App usability has been improved.<br>∙ We will continue to strive for more stable service in the future. |

### Top IAP iOS mới nhất (snapshot 2026-07-26, 10 IAP)

Premium Pass (1 Month) — $12.00 (P1M); premium_pass_1month_30%_sale — $17.49 (P1M); Premium Pass (1 Year) — $72.00 (P1Y); Premium Subscription(50% off) (Monthly) — $7.69 (P1M); 프리미엄 구독권 (Monthly) — $9.99 (P1M); 5,000 gold — $4.99; Test Tickets 20ea — $2.99; Premium Subscription v4 - 1year — $72.00 (P1Y); Premium Subscription v4 - 1month — $12.00 (P1M); 95_off_mock_test_pass_5ea — $0.99

Snapshot IAP: 42 (chỉ đổi thứ tự: 25, có đổi giá: 5, có vào/ra top: 14).

#### Thay đổi giá / vào-ra top IAP (17 lần)

| Ngày | Thay đổi |
|---|---|
| 2025-02-17 | Thêm vào top: ads_pass (Monthly) $9.99; premium_pass_v3_1 (Monthly) $24.99; gold_pass (Monthly) $16.99 · Rời top: reservation one on one study $9.90; reservation topik study $75.00; reservation small group study $6.90 |
| 2025-02-27 | Thêm vào top: premium_pass_12months_50%_sale $149.99; premium_pass_6months_40%_sale $89.99; premium_pass_1month_30%_sale $17.49 · Rời top: ads_pass (Monthly) $9.99; premium_pass_v3_1 (Monthly) $24.99; gold_pass (Monthly) $16.99 |
| 2025-03-18 | Đổi giá: 1,100 gold $14.99→$4.99 |
| 2025-04-09 | Thêm vào top: Premium One-day Ticket $0.99 · Rời top: premium_pass_6months_40%_sale $89.99 |
| 2025-06-18 | Đổi giá: Mock Test Pass 15ea $6.39→$2.99; Mock Test Pass 3ea $2.99→$0.99 · Thêm vào top: Premium Pass (1 Year) $71.99; Premium Pass (1 Month) $11.99 · Rời top: Premium One-day Ticket $0.99; premium_pass_12months_50%_sale $149.99 |
| 2025-06-20 | Đổi giá: Premium Pass (1 Year) $71.99→$72.00; Premium Pass (1 Month) $11.99→$12.00 |
| 2025-07-18 | Thêm vào top: Premium Pass (1 Year) $100.99; Premium One-day Ticket $0.99; premium_pass_12months_50%_sale $149.99; premium_pass_6months_40%_sale $89.99; ad_pass_12months $119.99; gold_pass_12months $204.99; ad_pass_6months $59.99 · Rời top: Premium Subscription(50% off) (Monthly) $7.69; 프리미엄 구독권 (Monthly) $9.99; 5,000 gold $4.99; Test Tickets 15ea $2.99; 95_off_mock_test_pass_5ea $0.99; Premium S… |
| 2025-07-19 | Đổi giá: Premium Pass (1 Year) $100.99→$99.99 · Thêm vào top: Premium Subscription(50% off) (Monthly) $7.69; 프리미엄 구독권 (Monthly) $9.99; 5,000 gold $4.99; Test Tickets 15ea $2.99; 95_off_mock_test_pass_5ea $0.99; Premium Subscription (Annual) $71.90; Test Tickets 3ea $0.99 · Rời top: Premium Pass (1 Month) $12.00; Premium One-day Ticket $0.99; premium_pass_12months_50%_sale $149.99; premium_pass_6m… |
| 2025-08-04 | Thêm vào top: Premium Pass (1 Month) $12.00 · Rời top: Premium Pass (1 Year) $72.00 |
| 2025-09-11 | Thêm vào top: Cash recharge 50000 $39.99 · Rời top: Premium Pass (1 Year) $99.99 |
| 2025-11-07 | Thêm vào top: Premium Pass(1 year) 80% Off $28.90 · Rời top: Cash recharge 50000 $39.99 |
| 2025-12-14 | Thêm vào top: Premium Pass (1 Year) $28.90 · Rời top: Premium Pass(1 year) 80% Off $28.90 |
| 2025-12-16 | Đổi giá: Premium Pass (1 Year) $28.90→$72.00 |
| 2026-02-22 | Thêm vào top: Premium Subscription v4 - 1month $12.00 · Rời top: Test Tickets 3ea $0.99 |
| 2026-02-28 | Thêm vào top: Premium Subscription v4 - 1year $72.00 · Rời top: Premium Subscription (Annual) $71.90 |
| 2026-04-13 | Thêm vào top: Premium Pass(1 year) 80% Off $28.90; Cash recharge 50000 $39.99; Cash recharge 5000 $3.99; Cash recharge 10000 $8.99; Premium Pass (1 Year) $100.00 · Rời top: Premium Subscription(50% off) (Monthly) $7.69; 프리미엄 구독권 (Monthly) $9.99; 5,000 gold $4.99; Test Tickets 15ea $2.99; 95_off_mock_test_pass_5ea $0.99 |
| 2026-04-16 | Thêm vào top: Premium Subscription(50% off) (Monthly) $7.69; 프리미엄 구독권 (Monthly) $9.99; 5,000 gold $4.99; Test Tickets 20ea $2.99; 95_off_mock_test_pass_5ea $0.99 · Rời top: Premium Pass(1 year) 80% Off $28.90; Cash recharge 50000 $39.99; Cash recharge 5000 $3.99; Cash recharge 10000 $8.99; Premium Pass (1 Year) $100.00 |

## Learn Korean - 11,000 Words

Downloads toàn kỳ (download_rev): 137,163 — Revenue: 7,568.79 USD. Tên gốc: Learn Korean - 11,000 Words (android)

### Version (34 lần: iOS 0, Android 34)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-10→2025-05-14 | android | 7.7.7→8.0.0 | 6 | 🎉BRAND-NEW, intuitive user interface that&#39;s designed to dazzle &amp; delight! 🌟<br>👨‍👩‍👧‍👦 Introduced the Family Plan: one subscription covers yo… |
| 2025-06-12→2025-09-22 | android | 8.0.0→8.1.7 | 6 | 👋 New guided onboarding—goals set, competencies evaluated, individual plan generated<br>🎨 Fresh, intuitive UI—learn quicker<br>👨‍👩‍👧‍👦 Family Plan—1… |
| 2025-10-07 | android | 8.1.7→8.2.0 | 1 | 🎉BRAND-NEW, intuitive user interface that&#39;s designed to dazzle &amp; delight! 🌟<br>👨‍👩‍👧‍👦 Introduced the Family Plan: one subscription covers yo… |
| 2025-10-13→2025-10-31 | android | 8.2.0→8.3.1 | 4 | 👋 New guided onboarding—goals set, competencies evaluated, individual plan generated<br>🎨 Fresh, intuitive UI—learn quicker<br>👨‍👩‍👧‍👦 Family Plan—1… |
| 2025-12-18→2026-04-02 | android | 8.3.1→8.4.9 | 11 | 🎉BRAND-NEW, intuitive user interface that&#39;s designed to dazzle &amp; delight! 🌟<br>👨‍👩‍👧‍👦 Introduced the Family Plan: one subscription covers yo… |
| 2026-05-08→2026-06-29 | android | 8.4.9→8.6.3 | 6 | 🔥 Brand-new STREAK flow: so fun and motivating, you’ll want to come back every day &amp; keep your streak alive!<br>🚀 A more dazzling user interface<… |

## Learn Korean language & Hangul

Downloads toàn kỳ (download_rev): 124,495 — Revenue: 39,234.09 USD. Tên gốc: Learn Korean language & Hangul (android)

### Version (50 lần: iOS 0, Android 50)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-17→2026-07-08 | android | 38.56→39.16 | 50 | This update has squashed some bugs to make learning easier. Have fun learning languages! |

## Learn Korean & Study Hangul

Downloads toàn kỳ (download_rev): 115,723 — Revenue: 153,306.13 USD. Tên gốc: Learn Korean & Study Hangul (ios)

### Version (0 lần: iOS 0, Android 0)

### Top IAP iOS mới nhất (snapshot 2026-07-27, 10 IAP)

Premium (Monthly) — $9.99 (P1M); Unlimited time! (Monthly) — $7.99 (P1M); Premium (Annual) — $39.99 (P1Y); Premium (Annual) — $79.99 (P1Y); Premium (Annual) — $69.99 (P1Y); Daily 10 minutes bonus (Monthly) — $22.99 (P1M); Premium (Monthly) — $11.99 (P1M); Premium (Annual) — $89.99 (P1Y); Premium (Annual) — $89.99 (P1Y); Korean Language - Free trial (Monthly) — $7.99 (P1M)

Snapshot IAP: 82 (chỉ đổi thứ tự: 53, có đổi giá: 0, có vào/ra top: 29).

#### Thay đổi giá / vào-ra top IAP (29 lần; hiển thị 25 lần gần nhất)

| Ngày | Thay đổi |
|---|---|
| 2026-01-01 | Thêm vào top: Premium (Annual) $89.99 · Rời top: Premium (Monthly) $12.99 |
| 2026-01-02 | Thêm vào top: Premium (Monthly) $12.99 · Rời top: Premium (Annual) $89.99 |
| 2026-01-07 | Thêm vào top: Premium (Annual) $89.99 · Rời top: Premium (Monthly) $12.99 |
| 2026-01-12 | Thêm vào top: Premium (Monthly) $12.99 · Rời top: Premium (Annual) $89.99 |
| 2026-01-13 | Thêm vào top: Premium (Annual) $89.99 · Rời top: Premium (Monthly) $12.99 |
| 2026-01-26 | Thêm vào top: Premium $47.99; Premium $55.99; Premium $79.99; Premium $63.99; Premium $53.99; Premium $62.99; Premium $71.99; Premium $89.99; Premium $79.99; Premium $89.99 · Rời top: Premium (Monthly) $9.99; Unlimited time! (Monthly) $7.99; Premium (Annual) $39.99; Premium (Annual) $79.99; Premium (Annual) $69.99; Daily 10 minutes bonus (Monthly) $22.99; Premium (Monthly) $11.99; Premium (Annual… |
| 2026-01-27 | Thêm vào top: Premium (Monthly) $9.99; Unlimited time! (Monthly) $7.99; Premium (Annual) $39.99; Premium (Annual) $79.99; Premium (Annual) $69.99; Daily 10 minutes bonus (Monthly) $22.99; Premium (Monthly) $11.99; Premium (Annual) $89.99; Premium (Annual) $89.99; Korean Language - Free trial (Monthly) $7.99 · Rời top: Premium $47.99; Premium $55.99; Premium $79.99; Premium $63.99; Premium $53.99;… |
| 2026-02-01 | Thêm vào top: Premium $47.99; Premium $55.99; Premium $79.99; Premium $63.99; Premium $53.99; Premium $62.99; Premium $71.99; Premium $89.99; Premium $79.99; Premium $89.99 · Rời top: Premium (Monthly) $9.99; Unlimited time! (Monthly) $7.99; Premium (Annual) $39.99; Premium (Annual) $79.99; Premium (Annual) $69.99; Daily 10 minutes bonus (Monthly) $22.99; Premium (Monthly) $11.99; Premium (Annual… |
| 2026-02-02 | Thêm vào top: Premium (Monthly) $9.99; Unlimited time! (Monthly) $7.99; Premium (Annual) $39.99; Premium (Annual) $79.99; Premium (Annual) $69.99; Daily 10 minutes bonus (Monthly) $22.99; Premium (Monthly) $11.99; Premium (Annual) $89.99; Premium (Annual) $89.99; Korean Language - Free trial (Monthly) $7.99 · Rời top: Premium $47.99; Premium $55.99; Premium $79.99; Premium $63.99; Premium $53.99;… |
| 2026-02-07 | Thêm vào top: Premium (Monthly) $12.99 · Rời top: Premium (Annual) $89.99 |
| 2026-02-12 | Thêm vào top: Premium (Annual) $89.99 · Rời top: Premium (Monthly) $12.99 |
| 2026-02-14 | Thêm vào top: Premium (Monthly) $12.99 · Rời top: Premium (Annual) $89.99 |
| 2026-02-18 | Thêm vào top: Premium (Annual) $89.99 · Rời top: Premium (Monthly) $12.99 |
| 2026-02-20 | Thêm vào top: Premium (Monthly) $12.99 · Rời top: Premium (Annual) $89.99 |
| 2026-03-21 | Thêm vào top: Premium (Annual) $89.99 · Rời top: Premium (Monthly) $12.99 |
| 2026-03-26 | Thêm vào top: Premium (Monthly) $12.99 · Rời top: Premium (Annual) $89.99 |
| 2026-03-27 | Thêm vào top: Premium (Annual) $89.99 · Rời top: Premium (Monthly) $12.99 |
| 2026-03-28 | Thêm vào top: Premium (Monthly) $12.99 · Rời top: Premium (Annual) $89.99 |
| 2026-04-01 | Thêm vào top: Premium (Annual) $89.99 · Rời top: Premium (Monthly) $12.99 |
| 2026-04-10 | Thêm vào top: Premium (Monthly) $12.99 · Rời top: Daily 10 minutes bonus (Monthly) $22.99 |
| 2026-04-15 | Thêm vào top: Daily 10 minutes bonus (Monthly) $22.99 · Rời top: Premium (Monthly) $12.99 |
| 2026-05-17 | Thêm vào top: Premium (Monthly) $12.99 · Rời top: Premium (Annual) $89.99 |
| 2026-05-23 | Thêm vào top: Premium (Annual) $89.99 · Rời top: Premium (Monthly) $12.99 |
| 2026-06-17 | Thêm vào top: Premium (Monthly) $12.99 · Rời top: Premium (Annual) $89.99 |
| 2026-06-19 | Thêm vào top: Premium (Annual) $89.99 · Rời top: Premium (Monthly) $12.99 |

### In-App Events iOS (2 event)

| Bắt đầu | Kết thúc | Loại | Tên | Subtitle |
|---|---|---|---|---|
| 2025-01-01 | 2025-01-31 | SPECIAL EVENT | Learn Korean in 2025 | Achieve your New Year's resolution with Drops |
| 2025-03-27 | 2025-04-27 | SPECIAL EVENT | Learn Korean on Drops | Improve with daily game-based lessons |

## TOPIK - 한국어능력시험

Downloads toàn kỳ (download_rev): 38,147 — Revenue: 5,836.43 USD. Tên gốc: TOPIK - 한국어능력시험 (android); TOPIK - 한국어능력시험 (ios)

### Version (40 lần: iOS 23, Android 17)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-30 | ios | 6.1.4→6.1.5 | 1 | bug fixes and performance improvements |
| 2025-02-11 | android | 6.1.4→6.2.0 | 1 | + Add Translation, New Words and Grammar of each question |
| 2025-02-11 | ios | 6.1.5→6.2.0 | 1 | Add Translation, New words and Grammar of each question |
| 2025-02-14 | android | 6.2.0→6.2.1 | 1 | + fix write section <br>+ fix sometimes missing translation |
| 2025-02-14 | ios | 6.2.0→6.2.1 | 1 | + fix write section + fix sometimes missing translation |
| 2025-04-06 | android | 6.2.1→6.2.2 | 1 | bug fixes and performance improvements |
| 2025-04-07 | ios | 6.2.1→6.2.2 | 1 | bug fixes and performance improvements |
| 2025-04-18 | android | 6.2.2→6.2.3 | 1 | + Add Bookmark Question<br>+ Word List By Questions |
| 2025-04-19 | ios | 6.2.2→6.2.3 | 1 | bug fixes and performance improvements add word list |
| 2025-04-21→2025-04-28 | ios | 6.2.3→6.2.5 | 2 | fix bug |
| 2025-05-04 | android | 6.2.3→6.2.4 | 1 | fix bookmark |
| 2025-06-17 | ios | 6.2.5→6.2.6 | 1 | Add Bookmark Question |
| 2025-06-18 | ios | 6.2.6→6.2.7 | 1 | fix bug & bookmark |
| 2025-06-22 | android | 6.2.4→6.2.5 | 1 | + fix bug |
| 2025-07-05 | ios | 6.2.7→6.2.8 | 1 | fix bug |
| 2025-08-08 | android | 6.2.5→6.2.6 | 1 | + fix grammar marked <br>+ add expression for writing |
| 2025-08-10 | ios | 6.2.8→6.2.9 | 1 | Add Expression For Writing |
| 2025-08-28 | android | 6.2.6→6.2.7 | 1 | Fix bookmark &amp; Add Save Button |
| 2025-09-01 | android | 6.2.7→6.2.8 | 1 | Fix bug<br>Update Grammar |
| 2025-09-03 | ios | 6.2.9→6.3.0 | 1 | fix bug |
| 2025-09-23 | android | 6.2.8→6.2.9 | 1 | bug fixes and performance improvements |
| 2025-09-24 | ios | 6.3.0→6.3.1 | 1 | bug fixes and performance improvements |
| 2025-10-14 | android | 6.2.9→6.3.0 | 1 | fix loading behavior when entering a test screen. |
| 2025-10-15 | ios | 6.3.1→6.3.2 | 1 | Update Vocabulary List |
| 2025-10-21 | android | 6.3.0→6.3.1 | 1 | update vocabulary list |
| 2025-10-29 | ios | 6.3.2→6.3.3 | 1 | bug fixes and performance improvements |
| 2025-11-23 | android | 6.3.1→6.3.2 | 1 | bug fixes and performance improvements |
| 2025-12-02→2026-01-09 | ios | 6.3.3→6.3.5 | 2 | bug fixes |
| 2026-01-15 | android | 6.3.2→6.4.0 | 1 | Update Vocabulary |
| 2026-01-20 | ios | 6.3.5→6.4.0 | 1 | Vocabulary Add Card View |
| 2026-05-13 | android | 6.4.0→6.4.1 | 1 | Add Flashcard Feature<br>Add Note to question<br>Add Mark as done in Grammar and Expression |
| 2026-05-29 | ios | 6.4.0→6.5.0 | 1 | Add Flashcard Feature Add New Language Uzbek, Vietnamese and Chinese |
| 2026-06-02 | android | 6.4.1→6.5.0 | 1 | Improve Flashcard Feature<br>Add New Languages: Chinese, Uzbek, Vietnamese |
| 2026-06-05 | ios | 6.5.0→6.5.1 | 1 | bug fixes and performance improvements |
| 2026-06-10 | ios | 6.5.1→6.5.2 | 1 | improve flashcard feature. |
| 2026-06-18 | ios | 6.5.2→6.5.3 | 1 | Add an Import to Flashcards button in the Words tab. |
| 2026-06-21 | ios | 6.5.3→6.5.4 | 1 | fix mock test |
| 2026-06-29 | android | 6.5.0→6.5.1 | 1 | Added the ability to import words from tests into flashcards. |

### Đổi tên / subtitle / category

| Ngày | Platform | Field | Trước | Sau |
|---|---|---|---|---|
| 2026-01-20 | ios | subtitle | Test of Proficiency in Korean | TOPIK Words, Grammar & Quizzes |

### Top IAP iOS mới nhất (snapshot 2026-07-12, 3 IAP)

One-Time Purchase — $49.99; Monthly Plan — $4.99 (P1M); Yearly Plan — $29.99 (P1Y)

Snapshot IAP: 10 (chỉ đổi thứ tự: 7, có đổi giá: 2, có vào/ra top: 1).

#### Thay đổi giá / vào-ra top IAP (3 lần)

| Ngày | Thay đổi |
|---|---|
| 2025-05-26 | Đổi giá: Purchase Topik Application $14.99→$19.99 |
| 2026-01-18 | Đổi giá: Purchase Topik Application $19.99→$49.99 |
| 2026-01-25 | Thêm vào top: Yearly Plan $29.99 |

## Edmicro TOPIK

Downloads toàn kỳ (download_rev): 26,179 — Revenue: 3,140.55 USD. Tên gốc: Edmicro TOPIK (android); Edmicro TOPIK (ios)

### Version (59 lần: iOS 28, Android 31)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-18→2025-02-06 | android | 1.2.2→1.2.5 | 2 | chỉnh sửa một số lỗi nhỏ và cải thiện hiệu năng ứng dụng |
| 2025-01-19→2025-03-24 | ios | 1.2.2→1.3.2 | 6 | chỉnh sửa một số lỗi nhỏ và cải thiện hiệu năng |
| 2025-02-25 | android | 1.2.5→1.2.6 | 1 | (trống) |
| 2025-03-02 | android | 1.2.6→1.2.7 | 1 | chỉnh sửa một số lỗi nhỏ và cải thiện hiệu năng ứng dụng |
| 2025-03-10→2025-03-21 | android | 1.2.7→1.3.2 | 2 | (trống) |
| 2025-05-06→2025-05-13 | android | 1.3.2→1.3.7 | 2 | chỉnh sửa một số lỗi nhỏ và cải thiện hiệu năng ứng dụng |
| 2025-05-09 | ios | 1.3.5→1.3.6 | 1 | chỉnh sửa app luôn hiển thị cập nhật |
| 2025-05-14→2026-07-21 | ios | 1.3.6→1.7.1 | 21 | Chỉnh sửa lỗi và cải thiện hiệu năng ứng dụng |
| 2025-05-28 | android | 1.3.7→1.3.8 | 1 | (trống) |
| 2025-06-10 | android | 1.3.8→1.4.0 | 1 | (trống) |
| 2025-07-01→2026-02-11 | android | 1.4.0→157 | 11 | Chỉnh sửa lỗi và cải thiện hiệu năng ứng dụng |
| 2026-03-17→2026-03-31 | android | 157→165 | 4 | (trống) |
| 2026-04-13 | android | 165→167 | 1 | (trống) |
| 2026-05-30 | android | 167→1.6.8 | 1 | (trống) |
| 2026-07-06→2026-07-22 | android | 1.6.8→1.7.2 | 4 | (trống) |

### Top IAP iOS mới nhất (snapshot 2026-04-06, 10 IAP)

TP-1NAM (Annual) — $99.99 (P1Y); TP-3THANG (Quarterly) — $59.99 (P3M); Luyện đề Topik Master I — $9.99; Luyện đề Topik Master II — $9.99; Trung cấp 1 — $59.99; Topik I — $24.99; Sơ cấp 2 — $49.99; Topik II — $39.99; Sơ cấp 1 — $39.99; Trung cấp 2 — $79.99

Snapshot IAP: 2 (chỉ đổi thứ tự: 0, có đổi giá: 1, có vào/ra top: 1).

#### Thay đổi giá / vào-ra top IAP (2 lần)

| Ngày | Thay đổi |
|---|---|
| 2025-09-08 | Đổi giá: Trung cấp 1 $69.99→$59.99; Topik I $29.99→$24.99; Sơ cấp 2 $59.99→$49.99; Topik II $49.99→$39.99; Sơ cấp 1 $49.99→$39.99; Trung cấp 2 $89.99→$79.99 |
| 2026-04-06 | Thêm vào top: TP-1NAM (Annual) $99.99; TP-3THANG (Quarterly) $59.99 |

## EPS TOPIK UBT

Downloads toàn kỳ (download_rev): 12,184 — Revenue: 0.00 USD. Tên gốc: EPS TOPIK UBT (android); EPS TOPIK UBT (ios)

### Version (29 lần: iOS 2, Android 27)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-25 | android | 1.3.3→1.3.4 | 1 | ui fixes |
| 2025-01-26→2025-02-08 | android | 1.0.4→1.3.5 | 2 | update ui |
| 2025-02-15 | android | 1.0.5→1.0.6 | 1 | add free exam section |
| 2025-02-17 | android | 1.3.5→1.3.8 | 1 | update free exam |
| 2025-02-23 | android | 1.3.8→1.3.9 | 1 | color vision test |
| 2025-03-10 | android | 1.3.9→1.3.12 | 1 | bug fixes |
| 2025-03-29 | android | 1.0.6→1.0.8 | 1 | rotation |
| 2025-03-29 | android | 1.3.12→1.3.13 | 1 | bug fixes |
| 2025-04-27 | android | 1.0.8→1.0.9 | 1 | book download |
| 2025-04-27 | android | 1.3.13→1.3.14 | 1 | fix ads |
| 2025-05-21 | android | 1.3.14→1.3.15 | 1 | update watermark |
| 2025-05-26 | android | 1.3.15→1.3.16 | 1 | Book Audio fix |
| 2025-07-29 | android | 1.3.16→1.3.18 | 1 | update UI |
| 2025-08-25 | android | 1.3.18→1.4.0 | 1 | add pending task |
| 2025-08-31 | android | 1.0.9→1.1.4 | 1 | update signup |
| 2025-09-10 | ios | N/A→1.0 | 1 | (trống) |
| 2025-10-08 | android | 1.1.4→1.1.5 | 1 | fix bugs |
| 2025-10-08 | android | 1.4.0→1.4.1 | 1 | big fix |
| 2025-10-14 | android | 1.4.1→1.4.2 | 1 | improvements and bug fix |
| 2025-10-20 | android | 1.4.2→1.4.5 | 1 | fix bug |
| 2025-11-06 | android | 1.1.5→1.1.6 | 1 | update UI |
| 2025-11-06 | android | 1.4.5→1.4.6 | 1 | update ui |
| 2025-12-09→2025-12-13 | android | 1.4.6→2.0.3-free | 2 | bug fixes |
| 2026-02-27 | android | 2.0.3-free→2.0.4-free | 1 | fix bugs |
| 2026-05-28 | ios | 1.0→1.0.1 | 1 | add copyright protection |
| 2026-06-10→2026-07-09 | android | 2.0.4-free→2.1.3-free | 2 | bug fixes |

### Đổi tên / subtitle / category

| Ngày | Platform | Field | Trước | Sau |
|---|---|---|---|---|
| 2025-05-30 | android | name | EPS TOPIK Exam Practice | EPS TOPIK Exam Practice UBT |
| 2025-10-23 | android | name | EPS TOPIK Exam Practice UBT | EPS TOPIK UBT |

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-update-history-converted.md]] — Lịch sử cập nhật đối thủ (tổng quan)
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-download-revenue-learn-korean-converted.md]] — Downloads & revenue Learn Korean
- [[Data_review_2026/03-Thi-truong/2026-10-08-sensortower-top10-update-timeline-converted.md]] — Top 10 đối thủ + timeline update (bản mới 2025-01 → 2026-09)
