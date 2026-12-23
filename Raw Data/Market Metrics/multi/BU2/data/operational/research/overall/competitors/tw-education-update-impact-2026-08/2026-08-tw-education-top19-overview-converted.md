---
date: 2026-08-03
source: Sensor Tower (app.sensortower.com, tài khoản Enterprise)
purpose: Overview + index bộ dữ liệu update history & metrics của top 19 app Education tại Taiwan
period: 2025-01-01 → 2026-08-02
country: TW
---

# Top 19 App Education Taiwan — Bộ dữ liệu Update Impact (crawl 08/2026)

> Bộ dữ liệu phục vụ phân tích: **update nào tác động chỉ số nào** → tìm "update win".
> Kết quả phân tích: xem [[2026-08-tw-education-update-win-analysis]]

## Danh sách 19 app & mapping ID

Danh sách do BO cung cấp (top app Education TW, đã loại app không phải app học).

| # | App | Android package | iOS ID | Ghi chú |
|---|---|---|---|---|
| 1 | Epop (말해보카) | kr.epopsoft.word | 1460766549 | App Hàn, vào TW ~05/2025 |
| 2 | 扇貝單詞 | com.shanbay.sentence | 698013609 | App TQ, gần như chỉ iOS tại TW |
| 3 | 多鄰國 Duolingo | com.duolingo | 570060128 | |
| 4 | 死神單字 | com.grimReaperWords | 1570762449 | App TW bản địa |
| 5 | Santa(升答) | co.riiid.vida | 1148006701 | Riiid/Socra AI, đổi tên 02/2026 |
| 6 | 英文多益知識王 | com.cmoney.englishwidget | 1611674456 | CMoney |
| 7 | 26秒 | com.skimmify.toeic | 6738269475 | App Hàn (Apeiro), launch TW ~08/2025 |
| 8 | 單字庫 | com.EnglishCool.Vocab | 6444397780 | 英文庫 |
| 9 | 刷刷庫 | com.coolenglish.testcool | 6498889068 | Happy Good Education |
| 10 | Toko 英文口說 | com.tokoinc.tokotutor | 1569893279 | AI speaking |
| 11 | Quizlet | com.quizlet.quizletandroid | 546473125 | |
| 12 | 聰明學習 WORD UP | com.wordup.androidapp | 1447838299 | |
| 13 | MARU日文五十音特訓 | – (chỉ iOS) | 1208009110 | Gần như không update |
| 14 | Kaeru 學習日語和漢字 | – (chỉ iOS) | 6740145807 | App mới ~04/2026 |
| 15 | Parroto | com.parroto.learnenglish | 6752111996 | Publisher VN, mới ~04/2026 |
| 16 | 空中美語APP+ | com.amc.english4u | 6753041631 | AMC, app mới ~12/2025 |
| 17 | Tadoku 日語閱讀 | com.brilliantcorp.japanesetube | 6754002097 | Better Learn, mới ~04/2026 |
| 18 | 小安同學 | com.mido9.annapp | 6741045621 | MiDo9, launch ~03/2025 |
| 19 | Chingu Learn Korean | com.brilliantcorp.chingu | 6780079525 | Better Learn, mới ~06/2026 |

## File dữ liệu

**Raw JSON** (`data/raw/sensortower/`, đã gỡ khỏi repo ngày 2026-10-07; số liệu vẫn giữ trong các file converted):
- `2026-08-tw-education-top19-update-history.json` — update history 36 bộ (17 Android + 19 iOS), đã lọc từ 2024-12-01, giữ thay đổi: version/name/description/icon/screenshot/price/events
- `2026-08-tw-education-top19-sales-daily.json` — DL + Rev daily theo app theo OS (đơn vị rev = cent USD)
- `2026-08-tw-education-top19-usage.json` — DAU daily, engagement daily (session count/duration, time spent), retention D1/D7 theo cohort tháng

**Converted per-app** (thư mục này, mỗi file gồm: timeline update + metrics tuần + retention tháng):
[[2026-08-tw-edu-update-impact-epop-converted]] · [[2026-08-tw-edu-update-impact-shanbay-converted]] · [[2026-08-tw-edu-update-impact-duolingo-converted]] · [[2026-08-tw-edu-update-impact-grimreaper-converted]] · [[2026-08-tw-edu-update-impact-santa-converted]] · [[2026-08-tw-edu-update-impact-cmoney_toeic-converted]] · [[2026-08-tw-edu-update-impact-sec26-converted]] · [[2026-08-tw-edu-update-impact-vocab_ku-converted]] · [[2026-08-tw-edu-update-impact-shuashua_ku-converted]] · [[2026-08-tw-edu-update-impact-toko-converted]] · [[2026-08-tw-edu-update-impact-quizlet-converted]] · [[2026-08-tw-edu-update-impact-wordup-converted]] · [[2026-08-tw-edu-update-impact-maru-converted]] · [[2026-08-tw-edu-update-impact-kaeru-converted]] · [[2026-08-tw-edu-update-impact-parroto-converted]] · [[2026-08-tw-edu-update-impact-amc_appplus-converted]] · [[2026-08-tw-edu-update-impact-tadoku-converted]] · [[2026-08-tw-edu-update-impact-xiaoan-converted]] · [[2026-08-tw-edu-update-impact-chingu-converted]]

## Phương pháp crawl & giới hạn dữ liệu

- Nguồn: API nội bộ app.sensortower.com qua phiên đăng nhập Enterprise (update history: `get_app_update_history`; sales: `sales_report_estimates`; DAU: `usage/active_users`; engagement: `apps/timeseries/apps`; retention: `v2/apps/facets` est_retention).
- **Số liệu là ước tính (estimate) của Sensor Tower**, không phải số thực của publisher.
- Engagement (time spent, session duration, session count) dựa trên usage panel — chỉ 22/36 app id có data; app nhỏ không đủ panel.
- Retention **chỉ có granularity tháng** (giới hạn API "Retention facet is supported only for month date granularity") → khó bắt tác động của 1 update đơn lẻ lên retention.
- Retention chỉ có ở 10/19 app; per-user engagement khi gộp 2 OS là trung bình đơn giản (không weight theo DAU từng OS).
- Update history iOS/Android của Sensor Tower ghi nhận theo ngày phát hiện thay đổi trên store (có thể lệch 1 ngày so với ngày release thực).
