# Sensor Tower — Lịch sử cập nhật: Learn Japanese — đối thủ chính + eUp (SUMMARY)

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

App chính: Simeji, **HeyJapan** [eUp], **Mazii** [eUp], Teuida: Learn Languages, Todaii: Learn Japanese N5-N1, MARU: Learn Japanese Hiragana, MOJisho / MOJi辞書, Write It! Japanese, 회독JLPT(AD), EPS Topik - 고용허가제, EPS TOPIK - Prep Master, EPS TOPIK 1, EPS TOPIK (UBT&CBT) 2026.

## Simeji

Downloads toàn kỳ (download_rev): 2,799,301 — Revenue: 1,793,054.67 USD. Tên gốc: Simeji (ios); Simeji Japanese keyboard+Emoji (android)

### Version (65 lần: iOS 43, Android 22)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-18→2025-04-23 | ios | 14.9→15.3 | 7 | Bugs fixes and improvement. |
| 2025-01-26→2026-07-24 | android | 21.4→23.3.3 | 22 | 1、“The moments” feature for friends is now available! Images shared with friends can be displayed as keyboard skins to share every moment with the pe… |
| 2025-04-29→2025-05-07 | ios | 15.3→15.3.2 | 2 | Support iOS 18.4 emoji |
| 2025-05-26 | ios | 15.3.2→15.4 | 1 | Simeji Exclusive Emoji、Emoji Creator Feature Now Available! · A large collection of cute emojis in soothing pink and macaron colors has been added ·… |
| 2025-06-12→2026-07-31 | ios | 15.4→17.1 | 33 | Bugs fixes and improvement. |

### Top IAP iOS mới nhất (snapshot 2026-07-31, 10 IAP)

Simeji月間 VIP  (Monthly) — $2.99 (P1M); 月額会員 (Monthly) — $3.49 (P1M); 年間会員 (Annual) — $21.99 (P1Y); Simeji 月間VIP (Monthly) — $2.99 (P1M); Simeji VIP Lv1 1ヶ月コース（初月半額） (Monthly) — $2.99 (P1M); [有料]まふまふきせかえ — $2.99; プレミアムサービス (6 Month) — $9.99 (P6M); 月間会員 (Monthly) — $1.99 (P1M); Simeji VIP年間会員 (Annual) — $30.99 (P1Y); ユリ — $1.99

Snapshot IAP: 109 (chỉ đổi thứ tự: 77, có đổi giá: 0, có vào/ra top: 32).

#### Thay đổi giá / vào-ra top IAP (32 lần; hiển thị 25 lần gần nhất)

| Ngày | Thay đổi |
|---|---|
| 2025-07-18 | Thêm vào top: ゆめかわユニコーン $1.99 · Rời top: Simeji VIP Lv2 年額コース (Annual) $99.99 |
| 2025-08-14 | Thêm vào top: Simeji VIP Lv2 月間コース (Monthly) $19.99; Simeji VIP Lv2 3ヶ月コース (Quarterly) $49.99; Simeji VIP Lv2 年間コース (Annual) $199.99; Simeji月間 VIP (Monthly) $4.99; Simeji年間 VIP (Annual) $59.99; Simeji VIP Lv2 年額コース (Annual) $99.99; Simeji VIP Lv2 3ヶ月コース (Quarterly) $29.99; Simeji VIP Lv2 月額コース (Monthly) $9.99; Simeji VIP Lv2 年額コース (Annual) $99.99 · Rời top: Simeji月間 VIP (Monthly) $2.99; 月額会員 (Mon… |
| 2025-08-15 | Thêm vào top: 月額会員 (Monthly) $3.49; Simeji月間 VIP (Monthly) $2.99; 年間会員 (Annual) $21.99; Simeji 月間VIP (Monthly) $2.99; [有料]まふまふきせかえ $2.99; プレミアムサービス (6 Month) $9.99; 月間会員 (Monthly) $1.99; クールブルー $1.99; ゆめかわユニコーン $1.99 · Rời top: Simeji VIP Lv2 月間コース (Monthly) $19.99; Simeji VIP Lv2 3ヶ月コース (Quarterly) $49.99; Simeji VIP Lv2 年間コース (Annual) $199.99; Simeji月間 VIP (Monthly) $4.99; Simeji年間 VIP (Annual)… |
| 2025-09-08 | Thêm vào top: Simeji VIP年間会員 (Annual) $30.99 · Rời top: ゆめかわユニコーン $1.99 |
| 2025-10-21 | Thêm vào top: Simeji VIP Lv2 月間コース (Monthly) $19.99; Simeji VIP Lv2 3ヶ月コース (Quarterly) $49.99; Simeji VIP Lv2 年間コース (Annual) $199.99; Simeji月間 VIP (Monthly) $4.99; Simeji年間 VIP (Annual) $59.99; Simeji VIP Lv2 年額コース (Annual) $99.99; Simeji VIP Lv2 3ヶ月コース (Quarterly) $29.99; Simeji VIP Lv2 月額コース (Monthly) $9.99; Simeji VIP Lv2 年額コース (Annual) $99.99 · Rời top: Simeji月間 VIP (Monthly) $2.99; 月額会員 (Mon… |
| 2025-10-27 | Thêm vào top: Simeji月間 VIP (Monthly) $2.99; 月額会員 (Monthly) $3.49; 年間会員 (Annual) $21.99; Simeji 月間VIP (Monthly) $2.99; [有料]まふまふきせかえ $2.99; プレミアムサービス (6 Month) $9.99; 月間会員 (Monthly) $1.99; クールブルー $1.99; Simeji VIP年間会員 (Annual) $30.99 · Rời top: Simeji VIP Lv2 月間コース (Monthly) $19.99; Simeji VIP Lv2 3ヶ月コース (Quarterly) $49.99; Simeji VIP Lv2 年間コース (Annual) $199.99; Simeji月間 VIP (Monthly) $4.99; Simeji… |
| 2025-11-17 | Thêm vào top: 白薔薇切り絵 $1.99 · Rời top: Simeji VIP年間会員 (Annual) $30.99 |
| 2025-11-24 | Thêm vào top: きらきらジュエリー シルバー $1.99 · Rời top: クールブルー $1.99 |
| 2025-12-01 | Thêm vào top: クールブルー $1.99; Simeji VIP年間会員 (Annual) $30.99 · Rời top: きらきらジュエリー シルバー $1.99; 白薔薇切り絵 $1.99 |
| 2026-01-26 | Thêm vào top: ガーリーうさぎ $1.99 · Rời top: Simeji VIP年間会員 (Annual) $30.99 |
| 2026-02-09 | Thêm vào top: Simeji VIP Lv2 月額コース (Monthly) $9.99 · Rời top: ガーリーうさぎ $1.99 |
| 2026-02-23 | Thêm vào top: ガーリーうさぎ $1.99 · Rời top: Simeji VIP Lv2 月額コース (Monthly) $9.99 |
| 2026-03-09 | Thêm vào top: きらきらジュエリー シルバー $1.99 · Rời top: ガーリーうさぎ $1.99 |
| 2026-03-14 | Thêm vào top: クラシックピアノ $1.99 · Rời top: クールブルー $1.99 |
| 2026-03-16 | Thêm vào top: クールブルー $1.99 · Rời top: きらきらジュエリー シルバー $1.99 |
| 2026-03-23 | Thêm vào top: ガーリーうさぎ $1.99 · Rời top: クラシックピアノ $1.99 |
| 2026-04-06 | Thêm vào top: Simeji VIP Lv2 月額コース (Monthly) $9.99 · Rời top: ガーリーうさぎ $1.99 |
| 2026-04-14 | Thêm vào top: Simeji キノコイン $0.99; ガーリーうさぎ $1.99; Simeji VIP年間会員 (Annual) $30.99 · Rời top: [有料]まふまふきせかえ $2.99; 月間会員 (Monthly) $1.99; クールブルー $1.99 |
| 2026-04-20 | Thêm vào top: [有料]まふまふきせかえ $2.99; 月間会員 (Monthly) $1.99; クールブルー $1.99 · Rời top: Simeji VIP Lv2 月額コース (Monthly) $9.99; ガーリーうさぎ $1.99; Simeji VIP年間会員 (Annual) $30.99 |
| 2026-04-27 | Thêm vào top: ガーリーうさぎ $1.99 · Rời top: Simeji キノコイン $0.99 |
| 2026-05-18 | Thêm vào top: 白薔薇切り絵 $1.99 · Rời top: ガーリーうさぎ $1.99 |
| 2026-06-01 | Thêm vào top: ガーリーうさぎ $1.99 · Rời top: 白薔薇切り絵 $1.99 |
| 2026-06-20 | Thêm vào top: Simeji VIP年間会員 (Annual) $30.99; Simeji VIP Lv2 年間コース (Annual) $199.99 · Rời top: クールブルー $1.99; ガーリーうさぎ $1.99 |
| 2026-07-06 | Thêm vào top: クールブルー $1.99 · Rời top: Simeji VIP Lv2 年間コース (Annual) $199.99 |
| 2026-07-20 | Thêm vào top: ユリ $1.99 · Rời top: クールブルー $1.99 |

### In-App Events iOS (8 event)

| Bắt đầu | Kết thúc | Loại | Tên | Subtitle |
|---|---|---|---|---|
| 2025-12-02 | 2026-01-02 | NEW SEASON | 12/3 19時~トレンドアワード初のライブ配信開催！ | 今年のトレンドの顔文字は？バズったワードは？Z世代に大人気のSimeijが体調査！ |
| 2025-12-26 | 2025-12-31 | PREMIERE | 忍たま映画コラボ【第三弾】 | きせかえパーツ全79種のガチャが登場！！ |
| 2025-12-31 | 2026-01-30 | PREMIERE | 迎春2026 ！Simeji新年きせかえ登場 | 新年限定きせかえで2026年のスタートしよう！お正月デザインで気分一新！ |
| 2026-01-05 | 2026-01-31 | PREMIERE | 忍たま映画コラボ【第三弾】 | きせかえパーツ全79種のガチャが登場！！ |
| 2026-01-06 | 2026-01-31 | PREMIERE | Simejiの新機能「AIライブラリ」！ | ＼\おもしろ動画が“選ぶだけ”で作れる/／ |
| 2026-01-26 | 2026-02-26 | PREMIERE | 恋と深空コラボ | 二周年記念 限定きせかえ配布！ |
| 2026-07-18 | 2026-08-07 | PREMIERE | 未定事件簿×Simejiコラボ開催中 | 5周年記念！限定きせかえ配布中 |
| 2026-07-31 | 2026-08-31 | PREMIERE | アイドリッシュセブンきせかえ投票 | 投票で選ばれたコラボ限定きせかえを配布！ |

## **HeyJapan** [eUp]

Downloads toàn kỳ (download_rev): 1,469,453 — Revenue: 406,846.99 USD. Tên gốc: Learn Japanese - HeyJapan (ios); Learn Japanese: HeyJapan (android)

### Version (116 lần: iOS 56, Android 60)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-01→2025-01-07 | android | 2.7.8→2.8.0 | 2 | Happy New Year 2025! 🎉<br>✨ Let’s start a year full of excitement! ✨<br><br>New Update: Send your New Year wishes to your loved ones and spread the j… |
| 2025-01-07 | ios | 1.9.0→1.9.1 | 1 | New Update: HeyJapan Birthday We update the app regularly to bring you the best learning experience. Please upgrade to the latest version with new im… |
| 2025-01-12 | ios | 1.9.1→1.9.2 | 1 | New Update: Improved app performance We regularly update the app to provide you with the best learning experience. Please upgrade to the latest versi… |
| 2025-01-16→2025-01-20 | ios | 1.9.2→1.9.4 | 2 | Happy Lunar New Year New Update: Send your New Year wishes to your loved ones and spread the joy of the New Year! We regularly update the app to prov… |
| 2025-01-19 | android | 2.8.0→2.8.1 | 1 | New Update: HeyJapan Birthday<br>We update the app regularly to bring you the best learning experience. Please upgrade to the latest version with new… |
| 2025-01-25→2025-01-27 | android | 2.8.1→2.8.5 | 2 | Happy Lunar New Year <br>New Update: NEW YEAR&#39;S FORTUNE - LUCK IN FULL BLOOM <br>We regularly update the app to provide you with the best learnin… |
| 2025-01-25 | ios | 1.9.4→1.9.5 | 1 | Happy Lunar New Year New Update: NEW YEAR'S FORTUNE - LUCK IN FULL BLOOM We regularly update the app to provide you with the best learning experience… |
| 2025-02-03→2025-02-21 | android | 2.8.6→2.8.8 | 2 | Start 2025 with HeyJapan and set ambitious goals. <br>We regularly update the app to provide you with the best learning experience. Please upgrade to… |
| 2025-02-13 | ios | 1.9.5→1.9.6 | 1 | We regularly update the app to provide you with the best learning experience. Please upgrade to the latest version with new improvements. Thank you f… |
| 2025-02-20→2025-03-16 | ios | 1.9.6→2.0.1 | 5 | New: Communication Pathway We regularly update the app to provide you with the best learning experience. Please upgrade to the latest version with ne… |
| 2025-02-24→2025-03-06 | android | 2.8.8→2.9.2 | 3 | New update: Learn with the Communication Pathway <br>We regularly update the app to provide you with the best learning experience. Please upgrade to… |
| 2025-03-20 | ios | 2.0.1→2.0.2 | 1 | New: Anime Course We regularly update the app to provide you with the best learning experience. Upgrade to the latest version with new improvements.… |
| 2025-03-30 | android | 2.9.2→2.9.4 | 1 | New: Anime Course<br>We regularly update the app to bring you the best learning experience. Please upgrade to the latest version with new improvement… |
| 2025-04-01→2025-04-03 | ios | 2.0.2→2.0.4 | 2 | New: Fixed some bugs related to speaking practice We regularly update the app to provide you with the best learning experience. Upgrade to the latest… |
| 2025-04-03 | android | 2.9.4→2.9.5 | 1 | New: Improved data download speed<br>We frequently update the app to provide you with the best learning experience. Upgrade to the latest version wit… |
| 2025-04-16→2025-05-06 | android | 2.9.6→2.9.8 | 2 | New: Easter Event <br><br>We frequently update the app to provide you with the best learning experience. Upgrade to the latest version with new impro… |
| 2025-05-10 | android | 2.9.8→2.9.9 | 1 | New: Improved data download speed<br>We frequently update the app to provide you with the best learning experience. Upgrade to the latest version wit… |
| 2025-05-15→2025-05-21 | android | 2.9.9→3.0.1 | 2 | New: Practice Japanese Speaking through Videos with HeyJapan<br>We frequently update the app to provide you with the best learning experience. Upgrad… |
| 2025-05-25 | android | 3.0.1→3.0.2 | 1 | (trống) |
| 2025-06-03 | android | 3.0.2→3.0.3 | 1 | New: Practice Japanese Speaking through Videos with HeyJapan<br>We frequently update the app to provide you with the best learning experience. Upgrad… |
| 2025-06-05 | android | 3.0.3→3.0.4 | 1 | (trống) |
| 2025-06-09→2025-06-18 | android | 3.0.4→3.0.6 | 2 | New: Practice Japanese Speaking through Videos with HeyJapan<br>We frequently update the app to provide you with the best learning experience. Upgrad… |
| 2025-06-28→2025-06-30 | android | 3.0.6→3.0.8 | 2 | (trống) |
| 2025-06-29→2025-07-22 | ios | 2.0.4→2.1.1 | 3 | New: Fixed some app issues We regularly update the app to bring you the best learning experience. Upgrade to the latest version to enjoy the improvem… |
| 2025-07-16 | android | 3.0.8→3.0.11 | 1 | New: Practice Japanese Speaking through Videos with HeyJapan<br>We frequently update the app to provide you with the best learning experience. Upgrad… |
| 2025-07-29→2025-07-31 | ios | 2.1.1→2.1.3 | 2 | New: Japanese speaking practice via video We regularly update the app to give you the best learning experience. Please upgrade to the latest version… |
| 2025-08-08→2025-10-15 | android | 3.0.11→3.2.1 | 9 | We update the app regularly to provide you with the best learning experience. Please upgrade to the new version with new improvements. Thank you for… |
| 2025-08-17→2025-10-20 | ios | 2.1.3→2.2.0 | 10 | We regularly update the app to give you the best learning experience. Please upgrade to the latest version with the new improvements. Thank you for s… |
| 2025-10-22→2025-10-27 | android | 3.2.1→3.2.5 | 2 | **New:** Halloween Event.<br><br>We update the app regularly to provide you with the best learning experience. Please upgrade to the new version with… |
| 2025-10-23→2025-10-30 | ios | 2.2.0→2.2.4 | 4 | New: Halloween Event. We update the app regularly to provide you with the best learning experience. Please upgrade to the new version with new improv… |
| 2025-11-05→2025-11-11 | ios | 2.2.4→2.2.6 | 2 | We update the app regularly to provide you with the best learning experience. Please upgrade to the new version with new improvements. Thank you for… |
| 2025-11-07 | android | 3.2.5→3.2.7 | 1 | We update the app regularly to provide you with the best learning experience. Please upgrade to the new version with new improvements. Thank you for… |
| 2025-11-18→2025-11-29 | ios | 2.2.6→2.2.9 | 3 | New: Black Friday Event. We update the app regularly to provide you with the best learning experience. Please upgrade to the new version with new imp… |
| 2025-11-22→2025-12-02 | android | 3.2.7→3.2.10 | 3 | **New:** Black Friday Event.<br>We update the app regularly to bring you the best learning experience. Please upgrade to the latest version for new i… |
| 2025-12-07→2025-12-09 | ios | 2.2.9→2.2.11 | 2 | We update the app regularly to provide you with the best learning experience. Please upgrade to the new version with new improvements. Thank you for… |
| 2025-12-11 | android | 3.2.10→3.3.0 | 1 | 🎄 Christmas Update:<br>Discover HeyJapan’s special Christmas event:<br><br>• Decorate your Christmas tree with cute, festive items <br>• Unlock exclu… |
| 2025-12-12→2025-12-16 | ios | 2.2.11→2.3.1 | 2 | Christmas Update: Discover HeyJapan’s special Christmas event: • Decorate your Christmas tree with cute, festive items • Unlock exclusive holiday rew… |
| 2025-12-30 | ios | 2.3.1→2.3.2 | 1 | Pour your heart into every stroke to welcome 2026. Our new version introduces the Calligraphy Writing feature: Relax your mind: Find “Zen” in every g… |
| 2026-01-04 | android | 3.3.0→3.3.3 | 1 | 🌸 Pour your heart into every stroke to welcome 2026.<br><br>Our new version introduces the Calligraphy Writing feature:<br>Relax your mind: Find &quo… |
| 2026-01-09→2026-01-13 | android | 3.3.3→3.3.5 | 2 | Happy Birthday, Shibi! 🎈 <br>Shibi is embracing the &quot;New Year, New Me&quot; energy — and so is the app! We’ve made general performance improveme… |
| 2026-01-11→2026-02-03 | ios | 2.3.2→2.3.4 | 2 | Happy Birthday, Shibi! Shibi is embracing the “New Year, New Me” energy — and so is the app. We’ve made general performance improvements and bug fixe… |
| 2026-02-03→2026-02-12 | android | 3.4.0→3.4.3 | 3 | 🧧 Boost Your Luck &amp; Your Japanese with our latest update!<br>✨ Spring Lucky Fortune: Discover what the universe says about your Japanese learning… |
| 2026-02-04 | ios | 2.3.4→2.3.5 | 1 | Boost your luck and your Japanese with our latest update! Spring Lucky Fortune: See what the universe says about your Japanese learning journey. Fest… |
| 2026-02-25→2026-03-16 | android | 3.4.3→3.4.6 | 3 | We update the app regularly to provide you with the best learning experience. Please upgrade to the new version with new improvements. Thank you for… |
| 2026-03-04 | ios | 2.3.5→2.3.6 | 1 | We update the app regularly to provide you with the best learning experience. Please upgrade to the new version with new improvements. Thank you for… |
| 2026-03-16→2026-04-08 | ios | 2.3.6→2.3.9 | 3 | New: Japan Readiness Quiz Are you ready for your trip to Japan? Try our fun mini quiz to see how well you can handle real-life situations in Japan. I… |
| 2026-03-19→2026-05-05 | android | 3.4.6→3.5.2 | 5 | ✈️ New: Japan Readiness Quiz<br>Are you ready for your trip to Japan? Try our fun mini quiz to see how well you can handle real-life situations in Ja… |
| 2026-04-14→2026-04-22 | ios | 2.3.9→2.3.11 | 2 | Are you ready for your trip to Japan? Try our fun mini quiz to see how well you can handle real-life situations in Japan. It only takes 60 seconds. W… |
| 2026-05-10→2026-06-03 | android | 3.5.2→3.5.7 | 3 | 🚀 BIG UPDATE: Learn Japanese with topics you love!<br>Travel, work, anime, or JLPT? With our new personalized AI lessons, HeyJapan creates Japanese l… |
| 2026-06-12→2026-06-27 | ios | 2.3.11→2.4.2 | 3 | We've made HeyJapan better for you! This update is about Lesson+ - our new feature that readily creates lessons for ANY topic you love. Your Japanese… |
| 2026-06-20 | android | 3.5.7→3.5.8 | 1 | 🌟 Welcome summer with the new HeyJapan update!<br>Anime Theme: A cool new look to ignite your learning inspiration.<br>Smart Learning: Optimized lear… |
| 2026-07-12 | android | 3.5.8→3.5.9 | 1 | 🌟 The new HeyJapan update is here!<br>Speak with Video: Practice speaking Japanese along with real videos and get instant pronunciation feedback.<br>… |
| 2026-07-27 | ios | 2.4.2→2.4.3 | 1 | The new HeyJapan update is here! Speak with Video: Practice speaking Japanese along with real videos and get instant pronunciation feedback. Smoother… |

### Đổi tên / subtitle / category

| Ngày | Platform | Field | Trước | Sau |
|---|---|---|---|---|
| 2025-09-11 | android | name | HeyJapan: Learn Japanese | Learn Japanese: HeyJapan |

### Top IAP iOS mới nhất (snapshot 2026-07-26, 10 IAP)

Forever Premium Holiday — $47.99; Forever Premium Standard — $54.99; Forever Premium Special — $47.99; HeyJapan Premium 12 months — $43.99 (P1Y); Premium 6 months Standard — $38.99 (P6M); HeyJapan Premium Forever — $49.99; Premium 6 months — $23.99 (P6M); HeyJapan Premium forever — $39.99; HeyJapan Platinum 3M Standard Upg (Quarterly) — $10.99 (P3M); HeyJapan Platinum 12M Special Upg (Annual) — $15.99 (P1Y)

Snapshot IAP: 80 (chỉ đổi thứ tự: 59, có đổi giá: 15, có vào/ra top: 7).

#### Thay đổi giá / vào-ra top IAP (21 lần)

| Ngày | Thay đổi |
|---|---|
| 2025-01-08 | Đổi giá: Forever Premium Holiday $36.99→$34.99 |
| 2025-01-21 | Thêm vào top: HeyJapan Premium Forever $36.99 |
| 2025-07-21 | Đổi giá: Forever Premium Standard $39.99→$45.99; Forever Premium Special $34.99→$39.99; HeyJapan Premium Forever $36.99→$41.99 |
| 2025-07-23 | Đổi giá: HeyJapan Premium 12 months $29.99→$34.99; Premium 6 months Standard $25.99→$29.99 |
| 2025-07-29 | Đổi giá: Forever Premium Standard $45.99→$39.99; Forever Premium Special $39.99→$34.99; HeyJapan Premium Forever $41.99→$36.99 |
| 2025-07-30 | Đổi giá: HeyJapan Premium 12 months $34.99→$29.99; Premium 6 months Standard $29.99→$25.99 |
| 2025-08-18 | Thêm vào top: HeyJapan Premium 12 months $27.99 · Rời top: Forever Premium Holiday $34.99; Forever Premium Standard $39.99; Premium 6 months Standard $25.99; HeyJapan Premium 12 months $29.99; HeyJapan Premium forever $39.99 |
| 2025-08-21 | Thêm vào top: Forever Premium Holiday $34.99; Forever Premium Standard $39.99; Premium 6 months Standard $25.99; HeyJapan Premium 12 months $29.99; HeyJapan Premium forever $39.99 · Rời top: HeyJapan Premium 12 months $27.99 |
| 2025-09-08 | Đổi giá: Forever Premium Standard $39.99→$45.99; Forever Premium Special $34.99→$39.99; HeyJapan Premium Forever $36.99→$42.99 |
| 2025-09-09 | Đổi giá: Premium 6 months Standard $25.99→$31.99; HeyJapan Premium 12 months $29.99→$36.99 |
| 2025-11-23 | Đổi giá: Forever Premium Holiday $34.99→$47.99; Forever Premium Standard $45.99→$54.99; Forever Premium Special $39.99→$47.99; Premium 6 months Standard $31.99→$38.99; HeyJapan Premium 12 months $36.99→$43.99; HeyJapan Premium Forever $42.99→$49.99 |
| 2025-11-25 | Đổi giá: Forever Premium Holiday $47.99→$49.99; Forever Premium Special $47.99→$49.99; Forever Premium Standard $54.99→$56.99; HeyJapan Premium Forever $49.99→$51.99 |
| 2025-11-30 | Đổi giá: Premium 6 months Standard $38.99→$39.99; HeyJapan Premium 12 months $43.99→$45.99 |
| 2025-12-07 | Đổi giá: Forever Premium Holiday $49.99→$47.99; Forever Premium Standard $56.99→$54.99; Forever Premium Special $49.99→$47.99; Premium 6 months Standard $39.99→$38.99; HeyJapan Premium 12 months $45.99→$43.99; HeyJapan Premium Forever $51.99→$49.99 |
| 2026-02-08 | Đổi giá: Forever Premium Holiday $47.99→$52.99; Forever Premium Standard $54.99→$59.99; Forever Premium Special $47.99→$52.99; Premium 6 months Standard $38.99→$42.99; HeyJapan Premium 12 months $43.99→$47.99; HeyJapan Premium Forever $49.99→$54.99 |
| 2026-02-15 | Đổi giá: Forever Premium Holiday $52.99→$47.99; Forever Premium Standard $59.99→$54.99; Forever Premium Special $52.99→$47.99; HeyJapan Premium 12 months $47.99→$43.99; HeyJapan Premium Forever $54.99→$49.99 |
| 2026-03-15 | Đổi giá: Premium 6 months Standard $42.99→$38.99 · Thêm vào top: Premium 6 months $23.99 |
| 2026-04-13 | Rời top: Forever Premium Holiday $47.99; HeyJapan Premium forever $39.99 |
| 2026-04-15 | Thêm vào top: Forever Premium Holiday $47.99; HeyJapan Premium forever $39.99 |
| 2026-06-01 | Thêm vào top: HeyJapan Platinum 3M Standard Upg (Quarterly) $4.99; HeyJapan Platinum 12M Special Upg (Annual) $14.99 |
| 2026-06-21 | Đổi giá: HeyJapan Platinum 3M Standard Upg (Quarterly) $4.99→$10.99; HeyJapan Platinum 12M Special Upg (Annual) $14.99→$15.99 |

### In-App Events iOS (19 event)

| Bắt đầu | Kết thúc | Loại | Tên | Subtitle |
|---|---|---|---|---|
| 2024-12-25 | 2025-01-25 | SPECIAL EVENT | New year, new Japanese path | The best time to start your Japanese journey 2025! |
| 2025-01-08 | 2025-01-20 | SPECIAL EVENT | HeyJapan's 5th birthday party | 5-Year Recap with Gifts is Ready |
| 2025-01-17 | 2025-02-13 | SPECIAL EVENT | Japanese Spring Festival Party | Explore the Lunar New Year culture |
| 2025-02-20 | 2025-03-20 | MAJOR UPDATE | Travel Conversation Course! | 15 min a day: Confident travel communication |
| 2025-03-20 | 2025-04-20 | MAJOR UPDATE | Hot! Anime Course is out! | Learn Japanese the fun Anime way! |
| 2025-09-13 | 2025-10-14 | SPECIAL EVENT | Learn Japanese Conversation | Practice Conversation with Anime Videos |
| 2025-10-01 | 2025-10-30 | SPECIAL EVENT | Tsukimi with HeyJapan | The vibrant Tsukimi season has arrived |
| 2025-10-12 | 2025-11-12 | SPECIAL EVENT | Big Update - HeyJapan | Learn fast, remember long – new interface |
| 2025-10-21 | 2025-11-21 | SPECIAL EVENT | Halloween Candy Hunt | Trick or Treat – Collect candy, win rewards |
| 2025-11-18 | 2025-12-07 | SPECIAL EVENT | Black Friday Hunt | Play & Win Big |
| 2025-12-13 | 2025-12-30 | SPECIAL EVENT | Christmas Magic with HeyJapan | Decorate the Tree, Get Your Gift Fast |
| 2025-12-29 | 2026-01-17 | SPECIAL EVENT | New Learning Goal 2026 | A Joyful Start to a New Journey |
| 2026-01-10 | 2026-01-30 | SPECIAL EVENT | Get Shibi’s Birthday Gifts | Shibi’s 6th Birthday Party |
| 2026-02-04 | 2026-03-04 | SPECIAL EVENT | Discover Lunar New Year | New Year Fortune Culture |
| 2026-02-14 | 2026-03-07 | SPECIAL EVENT | Lucky Red Envelope 2026 | Gather Spring Blessings – Receive New Year Gifts |
| 2026-02-16 | 2026-03-08 | SPECIAL EVENT | Japanese New Year Festival | A second chance to begin |
| 2026-03-14 | 2026-04-14 | SPECIAL EVENT | Travel Japan in Sakura Season | Learn Japanese Fast for Travel |
| 2026-06-20 | 2026-07-21 | SPECIAL EVENT | Get Shibi's Summer Gift | Level Up Your Japanese |
| 2026-07-10 | 2026-08-10 | SPECIAL EVENT | Learn Japanese Through Sports | Turn Your Passion into Motivation |

## **Mazii** [eUp]

Downloads toàn kỳ (download_rev): 1,272,269 — Revenue: 299,139.54 USD. Tên gốc: Mazii - Japanese Dictionary (android); Mazii: Japanese Dictionary (ios)

### Version (199 lần: iOS 113, Android 86)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-03→2025-02-15 | android | 6.0.3→6.1.4 | 5 | - Fixed some minor bugs<br>- We always strive to improve the experience as well as improve the application better. So please update to the latest ver… |
| 2025-01-03→2025-02-10 | ios | 5.3.2→5.4.0 | 6 | - Fixed some minor bugs - If you have any questions or suggestions, please contact mazii via email: [email-an] for support. |
| 2025-02-24→2025-03-01 | ios | 5.4.0→5.4.4 | 3 | - Talk, interpret words, check grammar, converse with AI |
| 2025-02-25→2025-03-14 | android | 6.1.4→6.2.1 | 4 | - Mazii AI<br>- Fixed some minor bugs<br>- We always strive to improve the experience as well as improve the application better. So please update to… |
| 2025-03-06→2025-11-19 | ios | 5.4.4→6.5.23 | 48 | - Fixed some minor bugs - If you encounter any problems when using the app or have any ideas to help improve the app, please contact us via email: su… |
| 2025-03-16→2026-01-07 | android | 6.2.1→6.6.0 | 44 | - Fixed some minor bugs<br>- We always strive to improve the experience as well as improve the application better. So please update to the latest ver… |
| 2025-11-29 | ios | 6.5.23→6.5.24 | 1 | - Update new interface for homepage, profile, settings - Fixed some minor bugs - If you encounter any problems when using the app or have any ideas t… |
| 2025-12-09→2025-12-19 | ios | 6.5.24→6.5.27 | 3 | - Fixed some minor bugs - If you encounter any problems when using the app or have any ideas to help improve the app, please contact us via email: su… |
| 2025-12-26 | ios | 6.5.27→6.6.0 | 1 | - Camp checkin 2026 - Fixed some minor bugs - If you encounter any problems when using the app or have any ideas to help improve the app, please cont… |
| 2025-12-28→2026-01-08 | ios | 6.6.0→6.7.1 | 4 | - Fixed some minor bugs - If you encounter any problems when using the app or have any ideas to help improve the app, please contact us via email: su… |
| 2026-01-10 | android | 6.6.0→6.7.1 | 1 | - Introducing new mascot and new home<br>- Fixed some minor bugs<br>- We always strive to improve the experience as well as improve the application b… |
| 2026-01-10→2026-01-15 | ios | 6.7.1→6.7.3 | 2 | - Introducing new mascot and new home - Fixed some minor bugs - If you encounter any problems when using the app or have any ideas to help improve th… |
| 2026-01-14→2026-05-13 | android | 6.7.2→6.8.20 | 19 | - Fixed some minor bugs<br>- We always strive to improve the experience as well as improve the application better. So please update to the latest ver… |
| 2026-01-20→2026-02-25 | ios | 6.7.3→6.7.9 | 6 | - Fixed some minor bugs - If you encounter any problems when using the app or have any ideas to help improve the app, please contact us via email: su… |
| 2026-03-26→2026-03-29 | ios | 6.8.0→6.8.2 | 2 | - Fix bugs. - Update the UI/UX of the search screen. |
| 2026-03-30→2026-04-05 | ios | 6.8.2→6.8.8 | 5 | - Fix bugs |
| 2026-04-13 | ios | 6.8.10→6.8.9 | 1 | - Fix bugs. |
| 2026-04-18→2026-05-21 | ios | 6.8.9→6.8.22 | 11 | - Fix bugs |
| 2026-05-16 | android | 6.8.20→6.8.21 | 1 | (trống) |
| 2026-05-17→2026-05-24 | android | 6.8.21→6.8.24 | 2 | - Fixed some minor bugs<br>- We always strive to improve the experience as well as improve the application better. So please update to the latest ver… |
| 2026-05-25→2026-05-26 | ios | 6.8.22→6.8.25 | 2 | A smoother translation flow, a smarter grammar glow Fresh UI, cleaner view — every sentence feels brand new. Update now and let your words shine thro… |
| 2026-05-27 | android | 6.8.24→6.8.26 | 1 | A smoother translation flow, a smarter grammar glow ✨<br>Fresh UI, cleaner view — every sentence feels brand new.<br>Update now and let your words sh… |
| 2026-05-28→2026-07-29 | ios | 6.8.25→6.8.43 | 18 | Hey there! We've squashed some bugs and made the app even better thanks to your awesome feedback. Update to the latest version now and enjoy a smooth… |
| 2026-05-29→2026-07-24 | android | 6.8.26→6.8.41 | 9 | Hey there! We&#39;ve squashed some bugs and made the app even better thanks to your awesome feedback. Update to the latest version now and enjoy a sm… |

### Đổi tên / subtitle / category

| Ngày | Platform | Field | Trước | Sau |
|---|---|---|---|---|
| 2025-08-14 | ios | subtitle | Learn Japanese, Kanji, JLPT | Translate Japanese, Kanji |
| 2026-02-06 | android | name | Mazii Jisho, Translator, Kanji | Mazii - Japanese Dictionary |
| 2026-03-17 | android | category | ['education'] | ['books_and_reference'] |
| 2026-03-26 | ios | category | [6007, 6017] | [6006, 6017] |
| 2026-03-30 | ios | subtitle | Translate Japanese, Kanji | Translate Japanese,Kanji,JLPT |
| 2026-04-01 | ios | subtitle | Translate Japanese,Kanji,JLPT | Grammar & Flashcard, JLPT Test |
| 2026-04-22 | ios | name | Mazii: Dict. to learn Japanese | Mazii Japanese Dictionary JLPT |
| 2026-04-22 | ios | subtitle | Grammar & Flashcard, JLPT Test | Grammar & Flashcard, Vocab |
| 2026-07-02 | ios | name | Mazii Japanese Dictionary JLPT | Mazii: Japanese Dictionary |
| 2026-07-02 | ios | subtitle | Grammar & Flashcard, Vocab | 1M+ Words, Grammar, JLPT & AI |
| 2026-07-13 | ios | subtitle | 1M+ Words, Grammar, JLPT & AI | Words, Grammar & AI Translator |

### Top IAP iOS mới nhất (snapshot 2026-07-30, 10 IAP)

Lifetime premium version — $39.99; Premium With AI (Monthly) — $18.99 (P1M); Lifetime premium version — $49.99; Lifetime premium version — $59.99; Premium — $3.99; Mazii Premium 3 months — $24.99 (P3M); Mazii Premium 1 year — $49.99 (P1Y); Mazii Premium 1 month — $6.49 (P1M); Lifetime premium version -70% — $29.99; Mazii Premium 1 year — $49.99 (P1Y)

Snapshot IAP: 219 (chỉ đổi thứ tự: 130, có đổi giá: 7, có vào/ra top: 83).

#### Thay đổi giá / vào-ra top IAP (89 lần; hiển thị 25 lần gần nhất)

| Ngày | Thay đổi |
|---|---|
| 2026-03-10 | Thêm vào top: Lifetime premium version -70% $29.99; Mazii Premium 1 year $49.99 · Rời top: Lifetime premium version $29.99; Learn Japanese With AI (Annual) $39.99 |
| 2026-03-24 | Đổi giá: Premium With AI (Monthly) $18.99→$9.49; Mazii Premium 3 months $24.99→$14.49; Mazii Premium 1 month $3.99→$6.49 · Thêm vào top: Learn with AI (Annual) $33.99; Learn Japanese With AI (Annual) $39.99 · Rời top: Lifetime premium version -70% $29.99; Mazii Premium 1 year $49.99 |
| 2026-03-26 | Đổi giá: Learn with AI (Annual) $33.99→$19.49; Learn Japanese With AI (Annual) $39.99→$23.49 |
| 2026-03-30 | Thêm vào top: Lifetime premium version -70% $29.99 · Rời top: Learn Japanese With AI (Annual) $23.49 |
| 2026-03-31 | Thêm vào top: Learn with AI (Annual) $27.49 · Rời top: Learn with AI (Annual) $19.49 |
| 2026-04-13 | Thêm vào top: Lifetime premium version $69.99; Lifetime premium version $99.99 · Rời top: Premium $3.99; Learn with AI (Annual) $27.49 |
| 2026-04-19 | Thêm vào top: Learn with AI (Monthly) $3.99; Premium $3.99; Learn with AI (Annual) $15.49 · Rời top: Premium With AI (Monthly) $9.49; Lifetime premium version $69.99; Lifetime premium version $99.99 |
| 2026-04-20 | Thêm vào top: Learn with AI (Annual) $34.49 · Rời top: Lifetime premium version -70% $29.99 |
| 2026-04-23 | Thêm vào top: Learn with AI (Quarterly) $8.99; Learn with AI (Annual) $0.99; Learn with AI (Quarterly) $11.99; Learn with AI (Annual) $11.99; Learn with AI (Annual) $14.99; Learn with AI (Annual) $17.99; Learn with AI (Annual) $20.99; Learn with AI (Annual) $29.99; Learn with AI (Quarterly) $17.49 · Rời top: Lifetime premium version $39.99; Lifetime premium version $49.99; Lifetime premium versio… |
| 2026-04-28 | Thêm vào top: Lifetime premium version $39.99; Lifetime premium version $29.99; Lifetime premium version $49.99; Lifetime premium version $59.99; Premium $3.99; Mazii Premium 1 year $49.99; Premium With AI (Monthly) $9.49; Mazii Premium 3 months $14.49; Mazii Premium 1 month $6.49; Lifetime premium version -70% $29.99 · Rời top: Learn with AI (Monthly) $3.99; Learn with AI (Quarterly) $8.99; Lear… |
| 2026-05-05 | Thêm vào top: Lifetime premium version $24.99; Learn with AI (Annual) $19.49 · Rời top: Lifetime premium version $29.99; Lifetime premium version -70% $29.99 |
| 2026-05-07 | Đổi giá: Mazii Premium 3 months $14.49→$24.99 |
| 2026-05-12 | Thêm vào top: Learn Japanese AI (Annual) $29.49 · Rời top: Lifetime premium version $24.99 |
| 2026-05-18 | Thêm vào top: Learn with AI (Monthly) $3.99; Lifetime premium version -70% $29.99 · Rời top: Learn Japanese AI (Annual) $29.49; Learn with AI (Annual) $19.49 |
| 2026-05-25 | Thêm vào top: Learn Japanese With AI (Annual) $23.49 · Rời top: Learn with AI (Monthly) $3.99 |
| 2026-05-29 | Đổi giá: Premium With AI (Monthly) $9.49→$18.99 |
| 2026-06-04 | Thêm vào top: Mazii Premium 1 year $49.99 · Rời top: Learn Japanese With AI (Annual) $23.49 |
| 2026-06-12 | Thêm vào top: Learn with AI (Annual) $19.49; Learn with AI (Annual) $15.49 · Rời top: Lifetime premium version -70% $29.99; Mazii Premium 1 year $49.99 |
| 2026-06-16 | Thêm vào top: Mazii Premium 1 year $49.99 · Rời top: Learn with AI (Annual) $15.49 |
| 2026-06-21 | Thêm vào top: Learn Japanese With AI (Annual) $23.49; Learn with AI (Monthly) $3.99 · Rời top: Learn with AI (Annual) $19.49; Premium With AI (Monthly) $18.99 |
| 2026-06-23 | Thêm vào top: Premium With AI (Monthly) $18.99 · Rời top: Learn with AI (Monthly) $3.99 |
| 2026-06-30 | Thêm vào top: Lifetime premium version -70% $29.99 · Rời top: Learn Japanese With AI (Annual) $23.49 |
| 2026-07-07 | Thêm vào top: Lifetime premium version $24.99; Learn with AI (Annual) $15.49 · Rời top: Lifetime premium version -70% $29.99; Mazii Premium 1 year $49.99 |
| 2026-07-14 | Thêm vào top: Lifetime premium version -70% $29.99 · Rời top: Learn with AI (Annual) $15.49 |
| 2026-07-21 | Thêm vào top: Mazii Premium 1 year $49.99 · Rời top: Lifetime premium version $24.99 |

### In-App Events iOS (10 event)

| Bắt đầu | Kết thúc | Loại | Tên | Subtitle |
|---|---|---|---|---|
| 2025-02-27 | 2025-03-20 | MAJOR UPDATE | Mazii Launches AI Version | Practice conversation, grammar, and pronunciation |
| 2025-08-27 | 2025-09-02 | SPECIAL EVENT | 80 Years: Proud & Knowledge | Celebrate Independence Day with Mazii |
| 2025-11-26 | 2025-12-06 | SPECIAL EVENT | Freaking out about JLPT test? | Get knowledge structured and organized with Mazii |
| 2025-12-22 | 2026-01-01 | SPECIAL EVENT | Stay And Acompany with Mazii | Check Mark Your Learning Journey |
| 2026-01-14 | 2026-01-20 | MAJOR UPDATE | A New Refined Experience | Discover our sophisticated, modern interface |
| 2026-01-26 | 2026-02-05 | SPECIAL EVENT | Flex JLPT score | Flex Your Scores - Prove Your Skills |
| 2026-03-26 | 2026-04-08 | MAJOR UPDATE | New Smooth Search Flow | Clean interface, smarter search experience. |
| 2026-05-05 | 2026-05-31 | MAJOR UPDATE | New Vocabulary Learning Look | Boost Your Vocabulary, Reach Your Goals |
| 2026-06-20 | 2026-07-09 | SPECIAL EVENT | Pass Japanese Exam Get Reward | High score wins a Reward |
| 2026-07-28 | 2026-08-16 | SPECIAL EVENT | Easy start in Japan with Mazii | Practical Japanese for daily life and work |

## Teuida: Learn Languages

Downloads toàn kỳ (download_rev): 1,175,921 — Revenue: 1,707,249.60 USD. Tên gốc: Teuida: Learn Languages (android); Teuida: Learn Languages (ios)

### Version (153 lần: iOS 84, Android 69)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-06→2025-02-26 | ios | 1.19.8→1.19.10 | 2 | Minor bugs have been fixed and the stability has been improved. |
| 2025-01-10→2025-02-25 | android | 1.19.14→1.19.22 | 8 | Before we saying goodbye to 2024, Teuida Recap is here to celebrate your wonderful achievements with Teuida app!<br>Look back on how much effort you’… |
| 2025-03-04 | ios | 1.19.11→1.19.12 | 1 | Fix the bug that passing unit test does not take you to the next unit. |
| 2025-03-07 | ios | 1.19.12→1.19.13 | 1 | Minor bugs have been fixed |
| 2025-03-19→2025-04-08 | android | 1.19.22→1.20.4 | 4 | 3 weeks ago, we read a comment that said &quot;the app needs a review tab to quickly go over vocab/expression we learned&quot;. our team agreed and g… |
| 2025-03-20 | ios | 1.20.0→1.20.1 | 1 | Minor bugs have been fixed [1.20.0] 3 weeks ago, we read a comment that said "the app needs a review tab to quickly go over vocab/expression we learn… |
| 2025-03-21 | ios | 1.20.1→1.20.2 | 1 | Fix the crash when your system language is not English and Japanese [1.20.0] 3 weeks ago, we read a comment that said "the app needs a review tab to… |
| 2025-03-23→2025-04-01 | ios | 1.20.2→1.20.5 | 3 | The stability has been improved. |
| 2025-04-05→2025-04-09 | ios | 1.20.5→1.20.7 | 2 | Minor bugs have been fixed |
| 2025-04-18→2025-05-20 | android | 1.20.4→1.20.7 | 3 | &quot;What! Another update?&quot; You ask?<br>To which we say: YES!<br>A lot of you asked for a quick way to review everything.<br>So we&#39;re added… |
| 2025-04-23 | ios | 1.21.0→1.21.1 | 1 | [1.21.1] The stability has improved [1.21.0] "What! Another update?" You ask? To which we say: YES! A lot of you asked for a quick way to review ever… |
| 2025-04-29 | ios | 1.21.1→1.21.2 | 1 | Minor bugs have been fixed |
| 2025-05-02 | ios | 1.21.2→1.21.3 | 1 | This update is for improving stability. |
| 2025-05-28→2025-06-24 | ios | 1.21.3→1.21.10 | 7 | Minor bugs have been fixed. |
| 2025-05-29→2025-06-20 | android | 1.20.7→1.20.11 | 4 | Quick Review, Part 2 is here!<br> After vocab, we&#39;ve added a new Expression Quick Review 🎉<br> Now you can quickly review both vocab and expressi… |
| 2025-07-10→2026-07-31 | android | 1.20.11→1.22.5 | 50 | We’ve got some fun updates:<br>Streak plant widget<br>New voice recognition system<br>More lessons!<br>Update the app to check it out :)<br> - Team T… |
| 2025-07-11 | ios | 1.21.10→1.22.0 | 1 | Now, you can add a widget! |
| 2025-07-15 | ios | 1.22.0→1.22.1 | 1 | Minor bugs have been fixed |
| 2025-07-16 | ios | 1.22.1→1.22.2 | 1 | This update is for improving stability and optimization. |
| 2025-07-19 | ios | 1.22.3→1.22.4 | 1 | Minor bus have been fixed. |
| 2025-07-22→2025-08-02 | ios | 1.22.4→1.22.7 | 3 | Minor bugs have been fixed. |
| 2025-08-19 | ios | 1.22.7→1.22.8 | 1 | Minor bugs have been fixed. You can now adjust the video speed faster in lessons. |
| 2025-08-21→2025-09-11 | ios | 1.22.8→1.22.15 | 7 | Minor bugs have been fixed. |
| 2025-09-19 | ios | 1.22.15→1.23.0 | 1 | Minor bugs have been fixed |
| 2025-09-20 | ios | 1.23.0→1.23.1 | 1 | Fixed an issue where some lessons wouldn’t progress on iOS 26. Minor bugs have been fixed. |
| 2025-09-22 | ios | 1.23.1→1.23.2 | 1 | Fixed minor bugs |
| 2025-09-23→2025-10-01 | ios | 1.23.2→1.23.4 | 2 | Minor bugs have been fixed. |
| 2025-10-02 | ios | 1.23.4→1.23.5 | 1 | Happy Chuseok! We have a surprise update for the Korean learners! We’ve made a summary note of the units in one place so you won’t have to go back an… |
| 2025-10-06 | ios | 1.23.5→1.23.6 | 1 | Fixed minor bugs |
| 2025-10-14→2025-10-22 | ios | 1.23.6→1.23.9 | 3 | Fixed minor bugs. |
| 2025-10-29 | ios | 1.23.9→1.23.10 | 1 | Fix the bug that the vocab cards becomes disable when you taps hint on quick review. |
| 2025-11-04 | ios | 1.23.10→1.24.0 | 1 | Fixed minor bugs |
| 2025-11-06→2025-11-18 | ios | 1.24.0→1.24.4 | 4 | Minor bugs have been fixed. |
| 2025-11-21 | ios | 1.24.4→1.24.5 | 1 | Minor bugs have been fixed |
| 2025-12-04→2025-12-13 | ios | 1.24.6→1.24.10 | 4 | Fixed minor bugs. |
| 2025-12-21 | ios | 1.24.10→1.24.11 | 1 | Fixed minor bugs |
| 2025-12-27 | ios | 1.24.11→1.24.12 | 1 | We have fixed minor bugs. |
| 2026-02-14 | ios | 1.25.0→1.25.1 | 1 | Fixed minor bugs. |
| 2026-02-20→2026-02-24 | ios | 1.25.1→1.25.3 | 2 | Minor bugs have been fixed. |
| 2026-02-26 | ios | 1.25.3→1.25.4 | 1 | We added French Course, enjoy! Thank you for using Teuida. |
| 2026-03-11 | ios | 1.25.4→1.25.5 | 1 | We’ve released a French course—enjoy! Thank you for using Teuida. |
| 2026-03-13→2026-07-30 | ios | 1.25.5→1.27.10 | 20 | Minor bugs have been fixed. |

### Top IAP iOS mới nhất (snapshot 2026-07-09, 10 IAP)

1 month — $14.99 (P1M); 12 months — $79.99 (P1Y); 1 month — $17.99 (P1M); 12 months — $89.99 (P1Y); 12 months — $59.99 (P1Y); 1 month — $14.99 (P1M); 1 month — $17.99 (P1M); 12 months — $89.99 (P1Y); 12 months — $59.99 (P1Y); Heather — Plant Character — $1.99

Snapshot IAP: 62 (chỉ đổi thứ tự: 58, có đổi giá: 0, có vào/ra top: 4).

#### Thay đổi giá / vào-ra top IAP (4 lần)

| Ngày | Thay đổi |
|---|---|
| 2026-03-07 | Rời top: 1 month $14.99; 1 month $17.99; 12 months $89.99; 12 months $59.99 |
| 2026-03-08 | Thêm vào top: 1 month $14.99; 1 month $17.99; 12 months $89.99; 12 months $59.99 |
| 2026-04-16 | Thêm vào top: 1 month $17.99; 12 months $89.99 |
| 2026-07-09 | Thêm vào top: Heather — Plant Character $1.99 |

## Todaii: Learn Japanese N5-N1

Downloads toàn kỳ (download_rev): 619,088 — Revenue: 547,071.62 USD. Tên gốc: Todaii: Learn Japanese N5-N1 (android); Todaii: Learn Japanese N5-N1 (ios)

### Version (60 lần: iOS 33, Android 27)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-13 | android | 5.0.5→5.0.6 | 1 | Latest updates from Todaii Japanese:<br>1. Bug fixes, performance optimization, and improved user experience.<br>If you need further assistance, plea… |
| 2025-01-14 | ios | 4.1.3→4.1.4 | 1 | Latest update of Todaii Japanese: - Review search history using flashcards - Add voice lookup - Fix offline lookup error If you need any further assi… |
| 2025-02-05 | ios | 4.1.4→4.1.5 | 1 | Todaii Japanese launches new feature: Analysis, scoring reading practice. During the use, if you need support or have any suggestions for the app, pl… |
| 2025-02-06 | ios | 4.1.5→4.1.6 | 1 | Fix dictionary lookup error |
| 2025-02-07 | ios | 4.1.6→4.1.7 | 1 | Fixed scoring bugs, reading analysis |
| 2025-02-13 | android | 5.0.6→5.0.7 | 1 | Introducing a new feature: Reading Practice Scoring Analysis. Improve your reading skills with real-time feedback and detailed scoring insights. |
| 2025-02-14 | android | 5.0.7→5.0.8 | 1 | Bug fixes and user experience improvements. <br>If you need support or have any feedback while using the app, feel free to contact us via email at to… |
| 2025-03-05 | ios | 4.1.7→4.1.8 | 1 | Added a new feature: Reading Recommendations. If you need support or have any feedback while using the app, feel free to message us via Gmail at toda… |
| 2025-03-06 | android | 5.0.8→5.0.9 | 1 | Todaii Japanese introduces a new feature: News Suggestions. <br>If you need support or have any feedback while using the app, feel free to contact us… |
| 2025-03-27 | ios | 4.1.8→4.1.9 | 1 | - Add bilingual translation. - Correct some mistakes in the reading passage. |
| 2025-04-03→2025-05-23 | android | 5.0.9→5.1.6 | 3 | We&#39;ve squashed some bugs to make the app smoother than ever! 🐞✨ |
| 2025-04-10 | ios | 4.1.9→4.2.0 | 1 | Added JLPT reading feature: includes audio, vocabulary, and grammar. |
| 2025-04-13 | ios | 4.2.0→4.2.1 | 1 | - Added new languages. - Added bilingual translation. |
| 2025-05-13 | ios | 4.2.1→4.2.2 | 1 | - Add comments to the article. - Fix some bugs. |
| 2025-05-25 | android | 5.1.6→5.1.8 | 1 | Added bilingual news translations<br>Updated news filter<br>Bug fixes and performance improvements |
| 2025-06-20 | ios | 4.2.2→4.2.3 | 1 | New Features: - Sentence Analysis - Chat with Tomo |
| 2025-06-22 | ios | 4.2.3→4.2.4 | 1 | New feature: Chat with Tomo and analyze sentences |
| 2025-07-07 | ios | 4.2.4→4.2.5 | 1 | Upgrade chat feature with Tomo. |
| 2025-07-11 | android | 5.1.8→5.2.0 | 1 | Bug fixes and performance improvements |
| 2025-07-12 | android | 5.2.0→5.2.2 | 1 | Added reading comprehension result screen <br>Updated Furigana display settings by level <br>Bug fixes and performance improvements |
| 2025-07-25 | ios | 4.2.5→4.2.6 | 1 | Fix bugs and optimize the experience |
| 2025-08-18 | ios | 4.2.6→4.2.7 | 1 | Optimize feature: Chat with Tomo. Fix some minor bugs. |
| 2025-09-09 | ios | 4.2.7→4.2.8 | 1 | Optimize, enhance experience. Fix some minor bugs. |
| 2025-09-17 | ios | 4.2.8→4.2.9 | 1 | Bug fixes and user experience optimization. |
| 2025-09-24 | ios | 4.2.9→4.3.0 | 1 | Fix bugs, optimize user experience. |
| 2025-09-25 | android | 5.2.4→5.2.5 | 1 | Added latest lesson<br>Bug fixes and performance improvements |
| 2025-09-28 | ios | 4.3.0→4.3.1 | 1 | Fix bugs, improve app performance |
| 2025-10-13 | ios | 4.3.1→4.3.2 | 1 | Add feature: Allow removing vocabulary from the notebook |
| 2025-10-29 | android | 5.2.6→5.2.7 | 1 | Bug fixes and performance improvements |
| 2025-10-29 | ios | 4.3.2→4.3.3 | 1 | - Added JLPT vocabulary packages - Optimized user experience |
| 2025-11-07 | ios | 4.3.3→4.3.4 | 1 | Error handling, optimizing the experience |
| 2025-11-25 | ios | 4.3.4→4.3.5 | 1 | New feature: Allow setting a timer to turn off audio. Fix interface issues on the iPad screen. |
| 2025-12-03 | ios | 4.3.5→4.3.6 | 1 | - Added vocabulary learning game. - Improved user experience. |
| 2025-12-16 | android | 5.2.7→5.2.9 | 1 | Update news vocabulary<br>Bug fixes and performance improvements |
| 2025-12-23 | ios | 4.3.6→4.3.7 | 1 | Todaii says Merry Christmas 2025 |
| 2026-01-05 | android | 5.2.9→5.3.0 | 1 | Added a vocabulary mini game<br>Added a timer for audio and podcasts<br>Bug fixes and performance improvements |
| 2026-01-15→2026-02-03 | android | 5.3.0→5.3.2 | 2 | Bug fixes and performance improvements |
| 2026-01-29 | ios | 4.3.7→4.3.8 | 1 | - Add vocabulary learning games. - Improve translation quality. |
| 2026-02-26 | android | 5.3.4→5.3.5 | 1 | Added autoplay for lesson audio<br>Bug fixes and performance improvements |
| 2026-03-18 | ios | 4.3.8→4.3.9 | 1 | Launching our new Premium plan: Tomo Plus |
| 2026-03-19 | android | 5.3.6→5.3.7 | 1 | Launch of the Plus package<br>Bug fixes and performance improvements |
| 2026-03-26 | ios | 4.3.9→4.4.0 | 1 | Fix minor bugs and improve the app experience. |
| 2026-03-31 | android | 5.3.7→5.3.9 | 1 | Chat with Tomo v2<br>Bug fixes and performance improvements |
| 2026-04-11 | android | 5.3.9→5.4.0 | 1 | Added Todaii Gift Pack<br>Bug fixes and performance improvements |
| 2026-04-14 | ios | 4.4.0→4.4.1 | 1 | Optimize and improve performance |
| 2026-05-08 | android | 5.4.0→5.4.1 | 1 | Bug fixes and performance improvements |
| 2026-05-11 | ios | 4.4.1→4.4.2 | 1 | Bug fixes and performance improvements |
| 2026-05-21 | ios | 4.4.2→4.4.3 | 1 | - A brand-new Tomo chat experience: natural, opinionated, and expressive. - Suggestions, expression support, and error correction while practicing co… |
| 2026-05-30 | android | 5.4.1→5.4.2 | 1 | Added Premium upgrade via code redemption<br>Bug fixes and performance improvements |
| 2026-06-08 | ios | 4.4.3→4.4.4 | 1 | Optimize interface, experience. |
| 2026-06-20 | android | 5.4.2→5.4.4 | 1 | Bug fixes and performance improvements |
| 2026-07-04 | android | 5.4.4→5.4.6 | 1 | Added a list of readings containing looked-up vocabulary<br>Bug fixes and performance improvements |
| 2026-07-11 | android | 5.4.6→5.4.7 | 1 | New feature: Learning Result Report<br>Updated offline dictionary data<br>Bug fixes and performance improvements |
| 2026-07-16 | ios | 4.4.4→4.4.5 | 1 | Upgrade to Premium to receive Todaii’s new gift set |
| 2026-07-17→2026-07-24 | android | 5.4.7→5.4.9 | 2 | Bug fixes and performance improvements |
| 2026-07-22 | ios | 4.4.5→4.4.6 | 1 | New Feature: Learning Report |

### Đổi tên / subtitle / category

| Ngày | Platform | Field | Trước | Sau |
|---|---|---|---|---|
| 2025-03-05 | ios | name | Todaii: Learn Japanese N5-N1 | Todaii: Learn Japanese - Kanji |
| 2025-03-05 | ios | subtitle | Learn by Reading & Listening | Read & Listen - Japanese Kanji |
| 2025-03-27 | ios | name | Todaii: Learn Japanese - Kanji | Todaii: Japanese learning |
| 2025-03-27 | ios | subtitle | Read & Listen - Japanese Kanji | Learn Japanese fun & effective |
| 2025-04-10 | ios | name | Todaii: Japanese learning | Todaii: Learn Japanese N5-N1 |
| 2025-04-10 | ios | subtitle | Learn Japanese fun & effective | Understand Japanese in context |
| 2025-09-09 | ios | subtitle | Understand Japanese in context | Read Japanese news daily N5-N1 |

### Top IAP iOS mới nhất (snapshot 2026-07-31, 10 IAP)

Premium version — $35.00; Premium version — $39.99; Premium version — $19.99; Premium version: forever — $69.99; Free Trial 1 month — $12.99 (P1M); Basic version: 3 months — $45.49 (P3M); Standard version: 1 year — $54.99 (P1Y); AI Pro Version (Annual) — $45.00 (P1Y); Premium version — $48.99; Standard version: 1 year — $27.49 (P1Y)

Snapshot IAP: 229 (chỉ đổi thứ tự: 114, có đổi giá: 8, có vào/ra top: 111).

#### Thay đổi giá / vào-ra top IAP (115 lần; hiển thị 25 lần gần nhất)

| Ngày | Thay đổi |
|---|---|
| 2026-02-21 | Thêm vào top: Basic version: 3 months $21.00 · Rời top: Standard version: 1 year $27.49 |
| 2026-02-24 | Thêm vào top: Standard version: 1 year $27.49 · Rời top: AI Pro Version (Annual) $45.00 |
| 2026-02-26 | Thêm vào top: AI Pro Version (Annual) $45.00 · Rời top: Standard version: 1 year $27.49 |
| 2026-03-06 | Thêm vào top: Standard version: 1 year $27.49 · Rời top: AI Pro Version (Annual) $45.00 |
| 2026-03-13 | Thêm vào top: AI Pro Version (Annual) $45.00 · Rời top: Standard version: 1 year $27.49 |
| 2026-03-17 | Thêm vào top: Free Trial 7 days $7.99 · Rời top: Basic version: 3 months $21.00 |
| 2026-03-18 | Thêm vào top: Basic version: 3 months $21.00 · Rời top: Free Trial 7 days $7.99 |
| 2026-03-20 | Thêm vào top: Free Trial 7 days $7.99 · Rời top: AI Pro Version (Annual) $45.00 |
| 2026-03-26 | Thêm vào top: Standard version: 1 year $27.49 · Rời top: Free Trial 7 days $7.99 |
| 2026-04-02 | Thêm vào top: AI Pro Version (Annual) $45.00 · Rời top: Standard version: 1 year $27.49 |
| 2026-04-13 | Thêm vào top: AI Explore Version (Monthly) $25.99 · Rời top: AI Pro Version (Annual) $45.00 |
| 2026-04-17 | Thêm vào top: Standard version: 1 year $27.49 · Rời top: AI Explore Version (Monthly) $25.99 |
| 2026-04-18 | Thêm vào top: AI Pro Version (Annual) $45.00 · Rời top: Standard version: 1 year $27.49 |
| 2026-04-30 | Thêm vào top: Standard version: 1 year $27.49 · Rời top: AI Pro Version (Annual) $45.00 |
| 2026-05-07 | Thêm vào top: AI Pro Version (Annual) $45.00 · Rời top: Standard version: 1 year $27.49 |
| 2026-05-15 | Thêm vào top: Standard version: 1 year $27.49 · Rời top: AI Pro Version (Annual) $45.00 |
| 2026-05-22 | Thêm vào top: AI Pro Version (Annual) $45.00 · Rời top: Standard version: 1 year $27.49 |
| 2026-06-06 | Đổi giá: Basic version: 3 months $42.49→$45.49 |
| 2026-06-15 | Thêm vào top: Standard version: 1 year $27.49 · Rời top: AI Pro Version (Annual) $45.00 |
| 2026-06-18 | Thêm vào top: AI Pro Version (Annual) $45.00 · Rời top: Standard version: 1 year $27.49 |
| 2026-07-07 | Thêm vào top: AI Pro Version (Annual) $62.99 · Rời top: Basic version: 3 months $21.00 |
| 2026-07-10 | Thêm vào top: Basic version: 3 months $21.00 · Rời top: AI Pro Version (Annual) $62.99 |
| 2026-07-11 | Thêm vào top: AI Pro Version (Annual) $62.99 · Rời top: Basic version: 3 months $21.00 |
| 2026-07-13 | Thêm vào top: Basic version: 3 months $21.00 · Rời top: AI Pro Version (Annual) $62.99 |
| 2026-07-31 | Thêm vào top: Standard version: 1 year $27.49 · Rời top: Basic version: 3 months $21.00 |

### In-App Events iOS (1 event)

| Bắt đầu | Kết thúc | Loại | Tên | Subtitle |
|---|---|---|---|---|
| 2025-06-23 | 2025-07-24 | MAJOR UPDATE | Interactive Japanese Chat | Practice speaking Japanese with your AI partner |

## MARU: Learn Japanese Hiragana

Downloads toàn kỳ (download_rev): 480,291 — Revenue: 148,113.46 USD. Tên gốc: MARU: Learn Japanese Hiragana (ios)

### Version (0 lần: iOS 0, Android 0)

### Top IAP iOS mới nhất (snapshot 2025-01-01, 1 IAP)

Pro Upgrade (Lifetime) — $19.99

Snapshot IAP: 1 (chỉ đổi thứ tự: 0, có đổi giá: 1, có vào/ra top: 0).

#### Thay đổi giá / vào-ra top IAP (1 lần)

| Ngày | Thay đổi |
|---|---|
| 2025-01-01 | Đổi giá: Pro Upgrade (Lifetime) $14.99→$19.99 |

## MOJisho / MOJi辞書

Downloads toàn kỳ (download_rev): 468,044 — Revenue: 812,327.83 USD. Tên gốc: MOJisho: Japanese Dictionary (ios); MOJi辞書: 日语学习词典｜能力考JLPT｜翻译查单词 (android)

### Version (124 lần: iOS 73, Android 51)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-03 | ios | 8.11.0→8.11.1 | 1 | MOJi Circle Festival Edition is here—embrace the festive vibes and celebrate the New Year with us! Recent Updates: New Photo Recognition Feature: Tak… |
| 2025-01-09 | android | 8.11.2→8.11.3 | 1 | 1. 菜单焕新颜，一触即发：App内长按选择文本支持调用快捷功能<br>2. 修复已知Bug<br><br>MOJi圈节日版上线，浓浓年味，陪你闹新年！ |
| 2025-01-10 | ios | 8.11.1→8.11.2 | 1 | Fix known issues! Recent updates: • The festive edition of MOJi Circle is live! Embrace the holiday spirit and celebrate the New Year with us! • New… |
| 2025-01-17 | ios | 8.11.2→8.12.0 | 1 | Fixed some known bugs~ |
| 2025-01-21→2025-03-10 | android | 8.11.3→8.14.2 | 5 | 1. 修复了一些已知问题 |
| 2025-01-21 | ios | 8.12.0→8.12.1 | 1 | Fixed several bugs! |
| 2025-01-24 | ios | 8.12.1→8.12.2 | 1 | Fixed known bugs! |
| 2025-02-11 | ios | 8.12.2→8.12.3 | 1 | Fixed some bugs! |
| 2025-02-27 | ios | 8.12.3→8.13.0 | 1 | 1. Now you can view all shadow reading records in the Shadow Reading section. 2. Sharing shadow reading records is more convenient! 3. Fixed known is… |
| 2025-03-06 | ios | 8.13.0→8.14.0 | 1 | Optimize and fix known issues. |
| 2025-03-14 | android | 8.14.2→8.15.0 | 1 | 1. 优化跟读功能，支持分享视频<br>2. 修复了一些已知问题 |
| 2025-03-15 | ios | 8.14.0→8.15.0 | 1 | Update the concise definition of the entry! |
| 2025-03-20 | ios | 8.15.0→8.15.1 | 1 | Update the concise definition of the entry. |
| 2025-03-28→2025-04-02 | android | 8.15.0→8.16.2 | 2 | 1. 创建背词计划支持查看背词任务量分布啦<br>2. 背词日历显示效果优化 |
| 2025-04-10 | android | 8.16.2→8.16.3 | 1 | 1. 搜索界面优化，支持查看MOJi圈有趣帖子~ |
| 2025-04-10 | ios | 8.15.1→8.16.0 | 1 | Optimized the search UI. |
| 2025-04-16 | ios | 8.16.0→8.17.0 | 1 | The check-in feature has been upgraded! It now supports Japanese expression polishing for learning. |
| 2025-04-17→2025-04-28 | android | 8.16.3→8.17.3 | 4 | 1.打卡功能升级！<br>2.新增文法板块 |
| 2025-04-19 | ios | 8.17.0→8.17.1 | 1 | Fixed known bugs~ |
| 2025-04-22 | ios | 8.17.1→8.18.0 | 1 | 1. Shadow reading launches the "Sentence of the Day" check-in, free to follow along! 2. The entry detail page supports switching modules by clicking… |
| 2025-04-24 | ios | 8.18.0→8.18.1 | 1 | Fixed known experience issues~ |
| 2025-05-09→2025-05-30 | android | 8.17.3→8.19.1 | 3 | 1. 五十音页面新增假名问答讲解<br>2. MOJi圈支持看分类查看帖子<br>3. 影子跟读上线「每日一句」打卡，免费跟读～ |
| 2025-05-11 | ios | 8.18.1→8.19.0 | 1 | MOJi Circle supports viewing posts by category. |
| 2025-05-16 | ios | 8.19.0→8.19.1 | 1 | Fixed known bugs~ |
| 2025-05-20 | ios | 8.19.1→8.19.2 | 1 | Made some improvements to the user experience. |
| 2025-05-23 | ios | 8.19.2→8.20.0 | 1 | Optimized the logic of vocabulary reviewing and collecting! |
| 2025-05-29 | ios | 8.20.0→8.21.0 | 1 | 1. Shadow reading now supports viewing past sentences and listening to fellow learners' reading audio. 2. You can also share shadow reading audio in… |
| 2025-06-05 | ios | 8.21.0→8.21.1 | 1 | Bug fixed. Recent updates: 1. Shadow reading now supports viewing past sentences and listening to fellow learners' reading audio. 2. You can also sha… |
| 2025-06-07 | ios | 8.21.1→8.21.2 | 1 | Bugs fixed~ Recent updates: 1. Shadow reading now supports viewing past sentences and listening to fellow learners' reading audio. 2. You can also sh… |
| 2025-06-09→2025-06-23 | android | 8.19.1→8.22.0 | 2 | 1. 修复已知bug |
| 2025-06-10 | ios | 8.21.2→8.21.3 | 1 | Optimized product experience~ |
| 2025-06-13 | ios | 8.21.3→8.21.4 | 1 | Fixed crashes on some devices and occasional blank screen issues~ |
| 2025-06-22 | ios | 8.21.4→8.22.0 | 1 | Fixed known issues and improved the experience~ |
| 2025-06-26 | ios | 8.22.0→8.22.1 | 1 | Fixed known issues~ |
| 2025-07-02 | android | 8.22.0→8.23.0 | 1 | 1. 词条详情支持调整字体大小 |
| 2025-07-02 | ios | 8.22.1→8.23.0 | 1 | You can now adjust the font size in entry details! (Tap the top-right “More” button to set it) |
| 2025-07-04 | android | 8.23.0→8.24.0 | 1 | 1. 影子跟读支持查看往期句子和船友跟读音频啦<br>2. 影子跟读音频还可以分享MOJi圈噢<br>3. MOJi圈新增单词消消乐游戏，快来边玩边背N1~N5单词吧 |
| 2025-07-06 | ios | 8.23.0→8.24.0 | 1 | MOJi Circle has a new Word Match game! Come have fun while memorizing N1–N5 vocabulary! |
| 2025-07-10 | ios | 8.24.0→8.24.1 | 1 | Fixed several bugs~ |
| 2025-07-16→2025-08-01 | android | 8.24.0→8.25.2 | 3 | 1. 背词功能提供生词相关文章，看文章记忆更深刻～ |
| 2025-07-16 | ios | 8.24.1→8.25.0 | 1 | The vocabulary feature provides related articles for new words, making it easier to remember them through reading. |
| 2025-08-01 | ios | 8.25.0→8.25.2 | 1 | Improved the details — now it’s even easier to use! |
| 2025-08-07 | ios | 8.25.2→8.25.3 | 1 | Refined the user experience details~ |
| 2025-08-21 | android | 8.25.2→8.25.3 | 1 | (trống) |
| 2025-08-21 | ios | 8.25.3→8.25.4 | 1 | Fixed known bugs~ Enjoy a smoother experience~ |
| 2025-09-01→2025-09-09 | android | 8.25.3→8.26.1 | 2 | 1. 优化了背词测试体验，背词更流畅～ |
| 2025-09-03 | ios | 8.25.4→8.26.0 | 1 | Optimized the word-memorization test experience for smoother learning~ |
| 2025-09-11 | ios | 8.26.0→8.26.1 | 1 | Fixed known issues for a smoother experience~ |
| 2025-09-17 | ios | 8.26.1→8.26.2 | 1 | Fixed the issue where the app would crash in certain cases when opening entries. |
| 2025-09-25 | android | 8.26.1→8.27.0 | 1 | 1. 修复已知问题 |
| 2025-09-25 | ios | 8.26.2→8.27.0 | 1 | AI Search is here! Let AI help you get words in a snap~ We chased away some pesky bugs! |
| 2025-09-30 | android | 8.27.0→8.28.0 | 1 | 1. 产品体验优化。 |
| 2025-09-30 | ios | 8.27.0→8.28.0 | 1 | Fixed some known issues, now it’s even smoother to use! |
| 2025-10-15 | ios | 8.28.0→8.28.1 | 1 | Fixed some bugs! Niceee~ |
| 2025-10-30 | android | 8.28.0→8.29.0 | 1 | - MOJi圈发帖支持同时分享至多个圈子。<br>- 背词可以一键重置学习进度啦。<br>- 词汇量测试上线，来测测看吧！ |
| 2025-10-31 | ios | 8.28.1→8.29.0 | 1 | Hey hey! Now you can post to multiple tags at once in MOJi Circles! Forgot what you’ve studied? No worries — just one tap to reset your vocab progres… |
| 2025-11-05 | ios | 8.29.0→8.30.0 | 1 | Look up words faster — just one tap away! Take notes effortlessly — and never lose your knowledge again! |
| 2025-11-06→2025-11-11 | android | 8.29.0→8.30.2 | 2 | - 查词更快，一点就知道！<br>- 记笔记更顺手，知识不再溜走！ |
| 2025-11-10 | ios | 8.30.0→8.30.1 | 1 | Hi, we’ve made some UX improvements~ |
| 2025-11-20 | android | 8.30.2→8.31.0 | 1 | - 单词跟读模式上线！<br>- 秀出你的地道发音，让大家耳朵一亮吧！<br>- 还可以把心仪的发音设置为默认发音哦！ |
| 2025-11-21 | ios | 8.30.1→8.31.0 | 1 | Word shadowing mode is now live! Show off your authentic pronunciation and impress everyone! You can also set your favorite pronunciation as the defa… |
| 2025-11-26 | ios | 8.31.0→8.31.1 | 1 | Fixed known issues — step by step, keep working to improve every corner. |
| 2025-12-04 | ios | 8.31.1→8.31.2 | 1 | The linking-word display has been updated — I’m back! |
| 2025-12-16 | android | 8.31.0→8.32.0 | 1 | - 更清爽的布局，更直观的操作，更自然的表达。<br>- 全新翻译体验，等你来试！ |
| 2025-12-16 | ios | 8.31.2→8.32.0 | 1 | A brand-new translation experience—come and try it! A cleaner layout, more intuitive controls, and more natural expressions. |
| 2025-12-22 | ios | 8.32.0→8.32.1 | 1 | Bug fixes and performance improvements. |
| 2025-12-24 | ios | 8.32.1→8.32.2 | 1 | Fixed some bugs~ |
| 2025-12-26 | android | 8.32.0→8.32.2 | 1 | 1. 修复了一些小问题~ |
| 2026-01-18 | ios | 8.32.2→8.32.3 | 1 | Fixed a few minor but cute issues~ |
| 2026-01-21 | ios | 8.32.3→8.33.0 | 1 | The user experience has been improved again. |
| 2026-01-22 | android | 8.32.2→8.33.0 | 1 | 1. 做了一些使用体验上的优化~ |
| 2026-01-22 | ios | 8.33.0→8.33.1 | 1 | Fixed serveral bugs~ |
| 2026-01-28 | ios | 8.33.1→8.33.2 | 1 | Fixed a few carefully selected small issues~ |
| 2026-02-11 | android | 8.33.0→8.33.4 | 1 | 1. 修复了几个小问题~ |
| 2026-02-11 | ios | 8.33.2→8.33.3 | 1 | Optimized a few experience issues~ |
| 2026-02-14 | ios | 8.33.3→8.33.4 | 1 | Resolved a few minor issues in the vocabulary review feature~ |
| 2026-02-28 | android | 8.33.4→8.33.5 | 1 | 1. 词汇水平测试2.0全新上线，快来测一下你的词汇量吧~<br>2. 我们还优化了一些词条相关的体验~ |
| 2026-03-03 | ios | 8.33.4→8.33.5 | 1 | 1. Vocabulary Level Test 2.0 is now live — come check your vocabulary size! 2. We’ve also improved several word entry experiences. |
| 2026-03-12 | android | 8.33.5→8.33.7 | 1 | 1. 修复已知bug~ |
| 2026-03-13 | ios | 8.33.5→8.33.6 | 1 | Fixed a few more pesky little bugs. |
| 2026-03-17 | ios | 8.33.6→8.33.7 | 1 | Improved a few minor user experience issues. |
| 2026-03-24 | android | 8.33.7→8.34.0 | 1 | 1. 翻译体验升级，逐字逐句实时呈现~ |
| 2026-03-27 | ios | 8.33.7→8.34.0 | 1 | Upgraded translation experience with real-time, word-by-word display — wow! |
| 2026-04-02 | ios | 8.34.0→8.34.1 | 1 | Minor improvements to the favorites feature~ Recent updates: Enhanced translation experience with support for typewriter mode. |
| 2026-04-03 | ios | 8.34.1→8.34.2 | 1 | Oops—there was a small issue with the followers & following list, now fixed! Recent update: Faster translation. |
| 2026-04-15 | ios | 8.34.2→8.35.0 | 1 | Notes and vocabulary mnemonics now support images! |
| 2026-04-16 | android | 8.34.0→8.35.0 | 1 | 1. 笔记能发图片啦！ |
| 2026-04-16 | ios | 8.35.0→8.35.1 | 1 | Fixed several newly discovered user experience issues! |
| 2026-04-22 | android | 8.35.0→8.35.1 | 1 | 1. 修复了一些小问题～ |
| 2026-04-24 | ios | 8.35.1→8.36.0 | 1 | Optimize your vocabulary learning. Boost efficiency! Listening practice upgraded—customize your personal audio companion! |
| 2026-04-28 | ios | 8.36.0→8.36.1 | 1 | Improved pronunciation experience! |
| 2026-05-13 | android | 8.35.1→8.37.1 | 1 | 1. 「优化了用户体验，让交互不断点」 |
| 2026-05-13 | ios | 8.36.1→8.37.0 | 1 | Optimized the user experience for smoother interactions! |
| 2026-05-18 | ios | 8.37.0→8.37.1 | 1 | Fixed several known bugs! |
| 2026-05-22 | ios | 8.37.1→8.38.0 | 1 | Added more linking words~ |
| 2026-05-23 | android | 8.37.1→8.38.0 | 1 | 1.「给常用词增补了韩语关联词和英语关联词，给多语种学习者提供一些便利～」 |
| 2026-05-30 | android | 8.38.0→8.39.0 | 1 | - 收藏焕新，使用更加流畅！<br>- 日语人格测试上线，拉上朋友一起来测！<br>- 背词优化，效率提升！<br>- 听词更新，定制你的专属随身听！ |
| 2026-06-03 | ios | 8.38.0→8.39.0 | 1 | Significantly improved overall performance! |
| 2026-06-16→2026-06-22 | android | 8.39.0→8.40.1 | 2 | 1.「丝滑登录，咻～」 |
| 2026-06-16 | ios | 8.39.0→8.40.0 | 1 | Yeah, improved login experience! |
| 2026-07-01 | ios | 8.40.0→8.40.2 | 1 | Fixed several bugs~ |
| 2026-07-02 | android | 8.40.1→8.40.3 | 1 | 1.「丝滑登录」。 |
| 2026-07-02 | ios | 8.40.2→8.40.3 | 1 | Improved startup animation! |
| 2026-07-17 | android | 8.40.3→8.41.0 | 1 | 1. 例句跟读功能大升级！支持将喜爱音频设置为默认音频、删除跟读音频啦~<br>2. 新增教学例句模块，为你个性化推荐例句，再也不怕看不懂例句啦~ |
| 2026-07-21 | ios | 8.40.3→8.41.0 | 1 | Improved translation feature. |
| 2026-07-23 | android | 8.41.0→8.43.0 | 1 | 1. 翻译功能升级，支持多场景精准翻译，翻译更地道。 |
| 2026-07-24 | ios | 8.41.0→8.42.0 | 1 | Snap a photo, instantly turn it into flashcards! |
| 2026-07-31 | android | 8.43.0→8.44.0 | 1 | 1. 批改润色焕新，词条页深挖单词内涵，配上多场景例句，查一个词顺便吃透它！ |

### Top IAP iOS mới nhất (snapshot 2026-07-30, 10 IAP)

Annual Membership — $7.99 (P1Y); Lifetime — $39.99; Monthly Membership — $1.99 (P1M); Bi-Annual Membership — $6.99 (P6M); 一年 (Annual) — $7.99 (P1Y); 400 MoCoin — $1.99; Mecha Style Widget (2 Sets) — $0.99; 4400 MoCoin — $21.99; 1个月 (Monthly) — $1.99 (P1M); 600 MoCoin — $2.99

Snapshot IAP: 69 (chỉ đổi thứ tự: 52, có đổi giá: 2, có vào/ra top: 15).

#### Thay đổi giá / vào-ra top IAP (17 lần)

| Ngày | Thay đổi |
|---|---|
| 2025-05-05 | Thêm vào top: 600 MoCoin $2.99 · Rời top: 4400 MoCoin $21.99 |
| 2025-06-08 | Thêm vào top: 一年 (Annual) $7.99 · Rời top: 8400 MoCoin $41.99 |
| 2025-07-23 | Thêm vào top: 1个月 (Monthly) $1.99 · Rời top: 600 MoCoin $2.99 |
| 2025-07-25 | Thêm vào top: 600 MoCoin $2.99 · Rời top: 1400 MoCoin $6.99 |
| 2025-07-28 | Thêm vào top: 半年 (6 Month) $4.99 · Rời top: 2400 MoCoin $11.99 |
| 2025-08-04 | Thêm vào top: 2400 MoCoin $11.99 · Rời top: 1个月 (Monthly) $1.99 |
| 2025-08-08 | Thêm vào top: 1400 MoCoin $6.99 · Rời top: 600 MoCoin $2.99 |
| 2025-08-11 | Thêm vào top: 600 MoCoin $2.99 · Rời top: 半年 (6 Month) $4.99 |
| 2025-08-13 | Thêm vào top: 1个月 (Monthly) $1.99 · Rời top: 600 MoCoin $2.99 |
| 2025-09-05 | Đổi giá: Annual Membership $5.99→$7.99; Lifetime $29.99→$31.90; Bi-Annual Membership $3.99→$6.99 |
| 2025-09-19 | Đổi giá: Lifetime $31.90→$39.99 |
| 2025-10-18 | Thêm vào top: 半年 (6 Month) $4.99; 半年 (6 Month) $6.99; 8400 MoCoin $41.99; 4400 MoCoin $21.99; 600 MoCoin $2.99 · Rời top: Annual Membership $7.99; Lifetime $39.99; Monthly Membership $1.99; Bi-Annual Membership $6.99; Mecha Style Widget (2 Sets) $0.99 |
| 2025-10-27 | Thêm vào top: Annual Membership $7.99; Lifetime $39.99; Monthly Membership $1.99; Bi-Annual Membership $6.99; Mecha Style Widget (2 Sets) $0.99 · Rời top: 半年 (6 Month) $4.99; 半年 (6 Month) $6.99; 8400 MoCoin $41.99; 4400 MoCoin $21.99; 600 MoCoin $2.99 |
| 2026-02-12 | Thêm vào top: 半年 (6 Month) $4.99 · Rời top: 1400 MoCoin $6.99 |
| 2026-02-26 | Thêm vào top: 600 MoCoin $2.99 · Rời top: 2400 MoCoin $11.99 |
| 2026-05-29 | Thêm vào top: 1400 MoCoin $6.99 · Rời top: 半年 (6 Month) $4.99 |
| 2026-07-25 | Thêm vào top: 4400 MoCoin $21.99 · Rời top: 1400 MoCoin $6.99 |

## Write It! Japanese

Downloads toàn kỳ (download_rev): 424,056 — Revenue: 43,355.54 USD. Tên gốc: Write It! Japanese (android); Write It! Japanese (ios)

### Version (46 lần: iOS 24, Android 22)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-06→2025-03-20 | android | 4.4.6→4.5.2 | 4 | - Added several interface localization options<br>- Bug fixes and stability improvements |
| 2025-01-07→2025-03-21 | ios | 4.4.6→4.5.2 | 4 | - Added several interface localization options - Bug fixes and stability improvements |
| 2025-03-23→2025-05-18 | android | 4.5.2→4.5.8 | 5 | - New tab for viewing and practicing characters<br>- Bug fixes and stability improvements |
| 2025-03-24→2025-05-19 | ios | 4.5.2→4.5.8 | 6 | - New tab for viewing and practicing characters - Bug fixes and stability improvements |
| 2025-05-31→2026-06-28 | android | 4.5.8→4.6.5 | 13 | - Bug fixes and stability improvements |
| 2025-06-02→2026-07-01 | ios | 4.5.8→4.6.5 | 14 | - Bug fixes and stability improvements |

### Top IAP iOS mới nhất (snapshot 2025-05-18, 3 IAP)

Full Unlock — $6.99; Full Unlock — $8.99; Full Unlock — $9.99

Snapshot IAP: 2 (chỉ đổi thứ tự: 1, có đổi giá: 0, có vào/ra top: 1).

#### Thay đổi giá / vào-ra top IAP (1 lần)

| Ngày | Thay đổi |
|---|---|
| 2025-05-12 | Thêm vào top: Full Unlock $8.99 |

## 회독JLPT(AD)

Downloads toàn kỳ (download_rev): 133,606 — Revenue: 0.00 USD. Tên gốc: 회독JLPT(AD) (android); 회독JLPT(AD) (ios)

### Version (10 lần: iOS 4, Android 6)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-03-06 | android | 47→48 | 1 | 검수 및 내용보강 |
| 2025-03-06 | ios | 3.9→4.0 | 1 | 검수 및 내용보강 |
| 2025-03-26 | android | 48→49 | 1 | 마이너 버그 수정 |
| 2025-04-06 | ios | 4.0→4.1 | 1 | -마이너 버그 수정 -검수 및 내용보강 |
| 2025-07-06 | android | 49→50 | 1 | ・검수및 내용보강<br>・마이너 버그 수정 |
| 2025-09-20 | android | 50→51 | 1 | -검수 및 내용보강 |
| 2026-04-12 | android | 51→52 | 1 | 앱 안정성 개선 |
| 2026-06-06 | ios | 4.1→4.2 | 1 | -검수 및 내용보강 |
| 2026-06-23 | android | 52→53 | 1 | 검수 및 내용보강 |
| 2026-06-23 | ios | 4.2→4.3 | 1 | -검수 및 내용 보강 |

## EPS Topik - 고용허가제

Downloads toàn kỳ (download_rev): 4,776 — Revenue: 196.80 USD. Tên gốc: EPS Topik - 고용허가제 (ios)

### Version (11 lần: iOS 11, Android 0)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-10 | ios | 1.3.8→1.3.9 | 1 | bug fixes and performance improvements |
| 2025-02-25 | ios | 1.3.9→1.4.0 | 1 | + add vocabulary, grammar and explanation |
| 2025-04-14 | ios | 1.4.0→1.4.1 | 1 | bug fixes and performance improvements |
| 2025-05-02 | ios | 1.4.1→1.4.2 | 1 | Add Word List |
| 2025-06-26 | ios | 1.4.2→1.4.3 | 1 | fix bug |
| 2025-08-06 | ios | 1.4.3→1.4.4 | 1 | add New EPS 2025 |
| 2025-09-09 | ios | 1.4.4→1.4.5 | 1 | fix bug |
| 2025-09-21 | ios | 1.4.5→1.4.6 | 1 | bug fixes and performance improvements |
| 2025-11-17 | ios | 1.4.6→1.4.7 | 1 | update vocabulary list |
| 2026-04-29 | ios | 1.4.7→1.5.1 | 1 | + Add Grammar + Add Overall Analytic |
| 2026-06-23 | ios | 1.5.1→1.5.2 | 1 | Add Flashcard |

### Top IAP iOS mới nhất (snapshot 2026-04-29, 3 IAP)

EPS Topik + — $49.99; Yearly Plan — $29.99 (P1Y); Monthly Plan — $4.99 (P1M)

Snapshot IAP: 3 (chỉ đổi thứ tự: 0, có đổi giá: 2, có vào/ra top: 1).

#### Thay đổi giá / vào-ra top IAP (3 lần)

| Ngày | Thay đổi |
|---|---|
| 2025-06-27 | Đổi giá: EPS Topik + $9.99→$19.99; Monthly Plan $2.99→$4.99 |
| 2026-02-08 | Đổi giá: EPS Topik + $19.99→$49.99 |
| 2026-04-29 | Thêm vào top: Yearly Plan $29.99 |

## EPS TOPIK - Prep Master

Downloads toàn kỳ (download_rev): 1,325 — Revenue: 141.52 USD. Tên gốc: EPS TOPIK - Prep Master (android)

### Version (13 lần: iOS 0, Android 13)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-01-07 | android | 1.3.8→1.3.9 | 1 | bug fixes and performance improvements |
| 2025-03-04 | android | 1.3.9→1.4.1 | 1 | + Bug fixes<br>+ Add New Vocabulary List |
| 2025-04-13 | android | 1.4.1→1.4.2 | 1 | bug fixes and performance improvements |
| 2025-04-24 | android | 1.4.2→1.4.3 | 1 | + add word list |
| 2025-05-22→2025-05-28 | android | 1.4.3→1.4.5 | 2 | fix bug |
| 2025-07-11 | android | 1.4.5→1.4.6 | 1 | + fix bug |
| 2025-08-06 | android | 1.4.6→1.4.7 | 1 | Add New EPS 2025 |
| 2025-09-16 | android | 1.4.7→1.4.9 | 1 | Fixed an issue where ads appeared for users who purchased |
| 2025-11-15 | android | 1.4.9→1.5.0 | 1 | fix bugs |
| 2025-12-11 | android | 1.5.0→1.5.1 | 1 | bug fixes minor improvements and more |
| 2026-04-29 | android | 1.5.1→1.5.2 | 1 | Add Grammar<br>Add Overall analytic |
| 2026-05-14 | android | 1.5.2→1.5.3 | 1 | Add Flashcard |

### Đổi tên / subtitle / category

| Ngày | Platform | Field | Trước | Sau |
|---|---|---|---|---|
| 2025-03-07 | android | name | EPS Topik - 고용허가제 | EPS TOPIK - Prep Master |

## EPS TOPIK 1

Downloads toàn kỳ (download_rev): 134 — Revenue: 0.00 USD. Tên gốc: EPS TOPIK 1 (android)

### Version (3 lần: iOS 0, Android 3)

| Ngày | Platform | Version | Số bản | version_summary (rút gọn) |
|---|---|---|---:|---|
| 2025-06-30 | android | 1.4→1.6.2 | 1 | ကြော်ငြာကြည့်ခြင်းဖြင့် အခန်းများအားလုံး လေ့လာဖတ်ရှုနိုင်ပါပြီ |
| 2025-10-04 | android | 1.6.2→1.6.3 | 1 | Android 15 ဖုန်းတွေ အတွက် ပြင်ပေးထားတာပါ။ |
| 2025-11-10 | android | 1.6.3→1.6.4 | 1 | အနည်းငယ် ပြင်ဆင်ထားပါတယ်။ |

## EPS TOPIK (UBT&CBT) 2026

Downloads toàn kỳ (download_rev): 0 — Revenue: 88.08 USD. Tên gốc: EPS TOPIK (UBT&CBT) 2026 (android)

### Version (0 lần: iOS 0, Android 0)

### Đổi tên / subtitle / category

| Ngày | Platform | Field | Trước | Sau |
|---|---|---|---|---|
| 2025-01-17 | android | name | Eps Topik 2025 | EPS TOPIK (UBT&CBT) 2025 |
| 2025-11-29 | android | name | EPS TOPIK (UBT&CBT) 2025 | EPS TOPIK (UBT&CBT) 2026 |

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-update-history-converted.md]] — Lịch sử cập nhật đối thủ (tổng quan)
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-download-revenue-learn-japanese-converted.md]] — Downloads & revenue Learn Japanese
- [[Data_review_2026/03-Thi-truong/2026-10-08-sensortower-top10-update-timeline-converted.md]] — Top 10 đối thủ + timeline update (bản mới 2025-01 → 2026-09)
