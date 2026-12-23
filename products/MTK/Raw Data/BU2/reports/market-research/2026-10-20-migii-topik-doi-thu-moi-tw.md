# Nhóm đối thủ mới của Migii TOPIK tại Đài Loan: tính năng, marketing và Google Trends (07–10/2026)

**Sản phẩm:** Migii TOPIK (MT)
**Ngày báo cáo:** 2026-10-20
**Phân tích bởi:** Claude Code (agent-reach: Exa, Jina Reader, yt-dlp, built-in browser) — 2 agent crawl song song + Google Trends
**Period:** 21/07–18/10/2026 (khớp kỳ Sensor Tower), bối cảnh từ khi các app ra mắt
**Nguồn dữ liệu:** Sensor Tower (Revenue by Unified Apps, TW, 90 ngày — ảnh chụp người yêu cầu cung cấp) · App Store TW (listing, version history, IAP, review) · iTunes Lookup/Search/RSS `country=tw` · Google Play TW · Meta Ad Library `country=TW` · Google Ads Transparency (region TW) · website/blog dev (topik-note.com, mizuvt.com, dailyhangul.app) · Threads, Dcard, PTT HANGUKMAL · YouTube (yt-dlp) · LTTC (topik.com.tw) · báo TW (TVBS, UDN, ETtoday) · Google Trends (geo=TW)
**Scope:** TOPIK Note, TOPIK Plus, Daily Hangul, Hourly Hangul, Hanja Hero, Topik Test; điểm nhanh LingoDeer, Teuida

Quy ước: **[TT]** = thấy trực tiếp trên nguồn (có URL/ngày) · **[SL]** = suy luận.

---

## 0. Chốt

- **Tình hình:** TOPIK Note (dev Hàn Jihoon LEE, ra mắt iOS 22/04/2026) đã thành app luyện TOPIK có doanh thu store cao nhất TW trong nhóm theo dõi. Theo Sensor Tower, app tăng **+488,5%** so kỳ trước, vượt LingoDeer từ khoảng 19/09 và lên đỉnh **~$950/ngày ngày 13–15/10**. Migii TOPIK chỉ ở mức **~$0–130/ngày** và **−58,1%**, tức khoảng 1/10 TOPIK Note giai đoạn 09–10. Ngày 20/10, TOPIK Note đứng **#10 Top Grossing Education** App Store TW, **4,9★ (236 rating)**. Migii TOPIK đứng #100, **2,3★ (14 rating)**.
- **TOPIK Note thắng nhờ 4 thứ cùng lúc:**
  1. **Sản phẩm ship rất nhanh** (25 bản iOS trong 03/07–15/10), từ app từ vựng thành app ôn thi trọn gói: đề thật, thi thử tính giờ, chấm 200 điểm, giải thích 繁中.
  2. **Bản địa hoá 繁中 sâu**: Hán tự, onboarding tiếng Trung, soát lại hàng nghìn bản dịch.
  3. **Meta ads 繁中 từ 01/09** bám kỳ thi 108, đánh trực diện mô hình thuê bao ("還在月月繳學費？… 買一次就夠").
  4. **Giá mua đứt và promo sát ngày thi**: lifetime NT$1.990 giảm còn NT$990 từ 13/10, trùng ngày doanh thu bắt đầu lên đỉnh.

  Không thấy KOL, không thấy word-of-mouth trên Threads/Dcard.
- **Đòn nhắm thẳng vào Migii** [TT]: blog 繁中 của TOPIK Note "2026 韓檢 TOPIK App 比較" (13/07, cập nhật 19/10) đứng #1 Exa cho "韓檢 app 推薦 2026". Bài nêu tên Migii TOPIK cùng giá TW và chê "核心功能要訂閱、方案多、翻譯不一". Sau đó bài tự định vị là app bổ sung cho Migii ("TOPIK Note + Migii").
- **Thị trường:** nhu cầu tìm kiếm tiếng Hàn ở TW đi ngang đến tăng nhẹ. Từ khoá thi "TOPIK" ở TW tăng đều 5 năm: trung bình 1,7 (2021) → 2,6 (2026), cửa sổ 21/07–18/10 năm 2026 cao nhất 5 năm. Tìm kiếm có **5 đỉnh/năm gắn lịch thi**: đăng ký (01, 06–07), tuần thi (04, 10), công bố điểm (05–06, 12). TW chỉ có **2 kỳ PBT/năm**: kỳ 105 thi 12/04, kỳ 108 thi 18/10. Kỳ tiếp theo là tháng 04/2027, đăng ký dự kiến cuối 12/2026 – giữa 01/2027.
- **⚠️ Xung đột với chiến lược:** STRATEGY_4M đặt **KR4 "Dominance TW — #1 app JLPT/TOPIK tại Taiwan" (Q4/2026)**, còn Q4 marketing TOPIK đặt TW doanh thu ×2. Ở mảng TOPIK, Migii hiện **không còn #1 doanh thu store TW**, và khoảng cách với TOPIK Note đang nới rộng. Thêm nữa, kế hoạch Q4 gắn T11 với "kỳ 109" và T12 với "kỳ 110", nhưng **TW không tổ chức hai kỳ này**. Vì vậy phần doanh thu TW đặt cho T11–T12 (flashsale 11/11, Black Friday, gói vĩnh viễn ngày có điểm) cần gắn lại theo lịch TW: điểm kỳ 108 công bố 10/12, đăng ký kỳ 04/2027.
- **Cần quyết (Migii TOPIK — TW):**
  - **(P0)** Sửa nền tảng niềm tin trước khi chi UA: crash/mất tiến độ iOS, release notes 繁中 cụ thể, trả lời review TW.
  - **(P1)** Thêm gói **mua đứt / "tới hết kỳ thi"** và gom 10 IAP TW còn 2–3 lựa chọn.
  - **(P1)** Định vị Migii vào khoảng trống TOPIK Note tự thừa nhận: **AI chấm viết 51–54, thi thử full, dự đoán điểm**. Kèm landing/blog 繁中 so sánh ngược để lấy lại SERP "韓檢 app 推薦".
  - **(P1)** Lên lịch UA TW theo kỳ 04/2027 (12/2026 → 04/2027), không theo kỳ 109/110.

---

## 1. Executive Summary

| Priority | Đối thủ làm gì (thấy được) | Vì sao hiệu quả (suy luận) | Migii TOPIK nên làm | Chỉ số theo dõi |
|---|---|---|---|---|
| P0 | TOPIK Note giữ **4,9★ (236)**, dev trả lời mọi review bằng 繁中 trong 3–10 ngày, release notes 繁中 viết theo lợi ích. Migii: **2,3★ (14)**; review 08–10 toàn 1–3★ (crash, màn xám, mất tiến độ, trả phí vẫn có quảng cáo); ~20 bản liền ghi "fixed some bugs" | Rating và release notes là thứ người dùng thấy đầu tiên khi bấm vào từ ads hoặc từ bài so sánh. Rating 2,3★ làm hỏng CVR store của mọi kênh (kế hoạch T10 đã chặn booking TW vì rating) | Ưu tiên sửa ổn định iOS. Viết release notes 繁中 nêu tính năng cụ thể. Trả lời 100% review TW trong 7 ngày. Có in-app prompt rating sau khi user đạt mốc (làm xong đề, lên điểm) | Rating TW, số rating mới/tuần, CVR store TW |
| P1 | **Giá mua đứt:** TOPIK Note lifetime NT$1.990, giảm NT$1.290/990/790; ads "還在月月繳學費？… 買一次就夠"; promo **NT$990 từ 13/10** trùng ngày doanh thu lên ~$950/ngày. TOPIK Plus chỉ bán lifetime NT$499–670 | Người ôn thi ngắn hạn ngại thuê bao. Mua một lần với giá vé cao biến người ôn gấp T-7 thành doanh thu lớn | Thêm gói **"一次買到考試結束" / lifetime TOPIK cho TW**. Gom 10 gói (NT$90–2.490, nhiều gói trùng tên) còn 2–3 lựa chọn. Flash sale cửa sổ **T-7 → T-2** trước ngày thi | ARPPU TW, CR trang gói, tỷ trọng gói mua đứt |
| P1 | TOPIK Note tự viết trong blog là chưa có "完整計時模擬考、寫作批改" (nay đã thêm thi thử tính giờ). User TW xin **chấm bài viết** (review 04–05/10) | Đây là giá trị cốt lõi Migii đang có mà app từ vựng chưa làm được | Đưa **AI chấm 쓰기 51–54 + thi thử + dự đoán điểm** lên subtitle, 3 screenshot đầu và hook ads TW. Cho dùng thử miễn phí 1 lần chấm viết | CTR ads theo góc "chấm viết", CR trial → paid |
| P1 | **SEO so sánh 繁中** của TOPIK Note đứng #1 cho "韓檢 app 推薦 2026" và mô tả Migii là "方案多、要看清楚". Bài "2027 TOPIK考試時程" (10/10) đón đầu nhu cầu tra lịch | Bài so sánh chặn người đang chọn app ở bước cuối, dùng Migii làm mốc tham chiếu | Viết landing/blog 繁中: "TOPIK 寫作 AI 批改", "TOPIK App 比較 (góc thi thử + chấm viết)", "2027 TW 韓檢 時程 + lộ trình". Sửa các điểm bài đối thủ nêu (giá rối, dịch lẫn EN/KR) | Thứ hạng Google TW cho "韓檢 app 推薦", traffic web → store |
| P1 | **Meta ads 繁中** (page "TOPIK NOTE TW", 7 ads đang chạy từ 01/09, 18/09, 13/10): đếm ngược kỳ 108, "留學韓國，先考 TOPIK 3", "2027 年要考 TOPIK", giảm giá 50%. TOPIK Plus: 6 ads video 繁中 từ 04–05/09 | Thông điệp bám động cơ thi/du học, landing thẳng App Store. Page chỉ 5 follower, tức là đây thuần ads chuyển đổi | Lên lịch UA TW cho **kỳ 04/2027**: pha đăng ký (cuối 12 – giữa 01), pha ôn (02–03), pha nước rút (28/03–11/04). Dùng khung hook đếm ngược + du học + chấm viết | CPI TW (gate ≤12.000đ như kế hoạch), CR install → paid |
| P2 | Hourly Hangul / Daily Hangul / TOPIK Plus thêm **widget màn hình khoá** (streak, từ vựng). Daily Hangul hard paywall NT$990/năm, +62% dù không có tiếng Trung | Học thụ động là nhu cầu thật, retention rẻ | Khớp với C3 "Widget học mỗi ngày" (T11) trong kế hoạch Q4. Ưu tiên widget từ vựng TOPIK + D-day kỳ thi TW | D7/D30 retention user có widget |
| P2 | Threads là nơi sôi động nhất: thread "推薦韓文 App" đạt 10–86K view. Dev indie (Malmoi, 水豚學韓文, Tomaru) vào reply tự giới thiệu app. TOPIK Note/TOPIK Plus không có mặt | Người dùng TW chủ động xin app 繁中, chấp nhận trả phí, ghét 简体 | Có tài khoản chính chủ "Migii TOPIK 台灣" vào trả lời công khai. Chuyển seeding ẩn danh sang KOC có gắn nhãn hợp tác | Lượt nhắc Migii trên Threads, traffic từ link |

---

## 2. Bối cảnh: doanh thu store và lịch thi tại TW

### 2.1 Doanh thu store TW, 21/07–18/10/2026 (Sensor Tower, Unified, Daily)

| App | Dev (Sensor Tower) | Δ so kỳ trước | Mức doanh thu/ngày đọc từ chart | Ghi chú |
|---|---|---|---|---|
| **TOPIK Note** | Jihoon LEE | **+488,5%** | ~$80–450 (07–08) → ~$400–550 (cuối 09) → **đỉnh ~$950 (13–15/10)** | Vượt LingoDeer ổn định từ ~19/09 |
| LingoDeer | LingoDeer | +21,4% | ~$150–500, dao động | App học tiếng Hàn chung |
| **Migii TOPIK** | Linh Nguyen | **−58,1%** | **~$0–130**: đỉnh ~10/08, ~31/08, ~09/10 | Khớp số nội bộ T9 TW 27,08M VNĐ (~$35/ngày) |
| Teuida | TEUIDA | −100% | ~$0–50, về 0 cuối kỳ | Tắt toàn bộ Meta ads TW từ 01/09 [TT] |
| TOPIK Plus | JONGHO PARK | +14,7% | ~$10–40, xuất hiện từ ~28/08 | Nhiều khả năng là app của mizu/Mizu Labs (ra mắt GP 21/08, iOS 30/08); cần đối chiếu package ID |
| Daily Hangul | ZELOS | +62,0% | ~$0–40 | Dev App Store: ALEX XINWEI LIU (cũng làm "Zelos: Calisthenics") |
| Hanja Hero, Topik Test, Hourly Hangul | — | — | ~$0–20 | |

- [TT] Đỉnh của TOPIK Note bắt đầu đúng ngày **13/10**, ngày ad "新用戶優惠價NT$990" lên. Đỉnh kéo dài tới 15/10, tuần cuối trước kỳ thi 108 (18/10).
- [TT] Thứ hạng App Store TW (20/10): TOPIK Note **#10 Top Grossing / #25 Free** Education. LingoDeer #31 Grossing. Migii TOPIK #100 Grossing.
- [TT] Số rating TOPIK Note theo quốc gia: JP 379, TW 236, HK 52, KR 50, US 49. Thị trường chính của họ là người nói tiếng Trung và tiếng Nhật.
- [SL] Báo cáo thị phần 10/10 ([[reports/analysis/2026-10-10-migii-topik-thi-phan-9T-2026.md]]) ghi Migii #1 doanh thu TW 9T/2026 (37–72%). Nhóm 38 app trong báo cáo đó **nhiều khả năng chưa có TOPIK Note**, vì báo cáo nêu Easy6 là #2 TW. Cần thêm TOPIK Note (và TOPIK Plus) vào group Sensor Tower "TOPIK + EPS" để cập nhật thị phần.

### 2.2 Lịch thi TOPIK tại TW (LTTC — đơn vị tổ chức chính thức)

| Kỳ | Ngày thi | Điểm thi | Đăng ký | In phiếu | Công bố điểm |
|---|---|---|---|---|---|
| 105 (PBT) | 12/04/2026 | Taipei, Taichung, Kaohsiung | 26/12/2025 – 12/01/2026 | 30/03 | 29/05 |
| **108** (PBT) | **18/10/2026** | Taipei, Taichung, Kaohsiung | 26/06 – 13/07/2026 | 05/10 | **10/12/2026** |
| 04/2027 (dự kiến) | ~10–11/04/2027 (kỳ 111 theo lịch chung) | — | [SL] cuối 12/2026 – giữa 01/2027 | — | — |

- Lệ phí: TOPIK I NT$1.100, TOPIK II NT$1.400. TW **chỉ có 2 kỳ PBT/năm**; không thấy kỳ 106/107/109/110 hay IBT trên trang LTTC.
- **Sự cố 18/10** [TT]: điểm thi 台大普通教學館 mất điện khi đang thi TOPIK II. Kỳ thi tại điểm này bị huỷ, khoảng 700 thí sinh bị ảnh hưởng. Thi lại/hoàn phí do phía Hàn quyết định.
  - Nguồn: [LTTC nID=213](https://www.topik.com.tw/news_ii.html?nID=213), [TVBS](https://news.tvbs.com.tw/life/4038096), [UDN](https://udn.com/news/story/6885/9822579)
  - Post Threads @1mc0s về sự cố: 2,3K like, 970 share.
- Nguồn lịch: https://www.topik.com.tw/about.html?cID=2 (xem 20/10/2026).

---

## 3. Bảng so sánh đối thủ

| App (tên/subtitle TW) | Ra mắt | Rating TW | Chart Edu TW | Ngôn ngữ listing | Giá TW (NT$) | Ads Meta TW | Social / KOL | Cập nhật 07–10/2026 |
|---|---|---|---|---|---|---|---|---|
| **TOPIK Note** — "韓檢單字測驗與發音" | iOS 22/04/26 · GP 06/05/26 | **4,9★ (236)**; GP 4,7★, 5K+ | **#10 Grossing**, #25 Free | zh-Hant (mô tả, release notes, onboarding) | Tháng 290 · năm 1.590 · lifetime 1.990 (giảm 1.290/990/790) | **7 ads đang chạy** (ảnh tĩnh, FB/IG/Messenger), từ 01/09 | FB page 5 follower (chỉ chạy ads); blog 繁中 14 bài; không thấy KOL | **25 bản iOS** (03/07–15/10), 5.14 trên GP ngày 20/10 |
| **TOPIK Plus** (mizu) — "TOPIK Plus：韓檢單字・韓文學習" | GP 21/08 · iOS 30/08 | 4,7★ (14); GP 1K+ | #124 | **zh-Hant là chính** | Chỉ lifetime 499 / 670 | **6 ads video 14s** 繁中, từ 04–05/09 | FB 0 follower; không thấy KOL | 13 bản: widget streak, liên kết từ ↔ đề thật, xếp theo giai đoạn ghi nhớ |
| **Daily Hangul** | 13/05/26 | 3,3★ (10); GP 10K+ | ngoài top 100 | **Chỉ EN** | Hard paywall: năm 990, tháng 150 | **~65 ads** (13 đang chạy) EN toàn cầu, có reach TW, từ 29/07 | FB 26, IG @dailyhangul.app | Daily paragraph (20/07), widget màn hình khoá (03/09), voice model (12/09) |
| **Hourly Hangul** — "學韓文：韓語字母、TOPIK單字與鎖定畫面小工具" | iOS 02/07/26 | 5★ (1) | ngoài top 100 | zh-Hant + 11 ngôn ngữ | Pro 150 / 290 / 1.190 | 0 | Không thấy | >25 bản: luyện viết theo nét (16/07), import Anki (28/07), v3.0 (24/08), 360 bài (11/09), v4.0 (11/10) |
| **Hanja Hero** | 12/01/26 | 0 rating | — | **Tiếng Việt** | 30 / 60 / 390 | 0 | Không thấy ở TW | Không có bản nào (bản cuối 19/06: AI chatbot) |
| **Topik Test** (Topik 测试) | 2021 | 3,9★ (9) | — | 简体, danh mục Sách | Tuần 60 → lifetime 390 | 0 | Không thấy | Bỏ từ 12/2021 |
| LingoDeer | 2017 | 4,8★ (3.094) | #31 Grossing | zh-Hant | 490 – 15.000 | 0 | Không thấy hoạt động TW mới | 2 bản (SRS đa dạng, Tell Me Why) |
| Teuida | 2019 | 4,9★ (201) | ngoài top 100 | Listing zh, app không có tiếng Trung | 250 – 1.990 | ~42 ads EN, **tắt hết từ 01/09** | Không thấy mới | ~20 bản "minor bugs" |
| *Migii TOPIK* — "真題模擬・預測分數・升TOPIK 4" | 2023 | **2,3★ (14)**; GP 4,4★ (5.494) | #100 Grossing | zh-Hant | **10 gói**: 90–2.490, nhiều gói trùng tên | Không thấy ads nhắc "Migii TOPIK" (xem §8) | Kênh YT "Migii TOPIK 1-6" (video 12 view); Threads có tài khoản nhắc Migii TOPIK kèm mã giảm giá | ~20 bản, release notes "fixed some bugs" |

Nguồn listing: `https://apps.apple.com/tw/app/id<ID>`, crawl 20/10/2026. ID: TOPIK Note 6761920888 · TOPIK Plus 6760462336 · Daily Hangul 6767769904 · Hourly Hangul 6778228989 · Hanja Hero 6757141950 · Topik Test 1570146540 · LingoDeer 1261193709 · Teuida 1457532562 · Migii TOPIK 6445801713.

---

## 4. Hồ sơ chi tiết

### 4.1 TOPIK Note (Jihoon LEE / LJH Holdings — iOS 6761920888, Android com.nomoreviolence.kil)

**Định vị** [TT]
- Website 繁中: https://topik-note.com/zh-Hant/index.html
- Từ vựng lấy từ 韓國國立國語院 krdict, "韓國人編寫，韓國人審校".
- 9.000+ từ theo cấp, SRS SM-2 8 bậc, 242 ngữ pháp.
- Đề thật: 24 đề / 2.014 câu (bản 5.13), giải thích 繁中, học offline.
- Giá trị cốt lõi trong ads là **"買一次，用到合格 / 付一次，永久使用"**.

**Tính năng — từ app từ vựng thành app ôn thi trọn gói** [TT]

| Ngày | Bản | Thay đổi |
|---|---|---|
| 06/07 | 4.4 | Học theo cấp, streak freeze |
| 09/07 | 4.5 | Thêm ngữ pháp |
| 20/07 | 4.8 | D-day kỳ thi, sổ từ sai |
| 23/07 / 27/07 | — | Chú thích Hán tự; soát lại hàng nghìn bản dịch tiếng Trung |
| 03/08 | — | Giải thích cả phương án sai trong đề |
| 06/08 | — | Backup (Premium) |
| 12/08 | 5.0 | Làm lại toàn bộ UX |
| 17/08 | — | Luyện nghe (dùng thử 1 lần rồi Premium) |
| 24/08 | — | Danh sách từ riêng, +1.265 từ |
| 02/09 | — | +987 từ, nghe lại từ sai |
| 04/09 | 5.6 | **Thi thử tính giờ chính thức + chấm 200 điểm** (lần đầu miễn phí) |
| 07/09 | — | Luyện theo dạng câu |
| 23–25/09 | — | Hán tự ở mọi ngôn ngữ; **onboarding tiếng Trung ngay từ màn đầu** |
| 10/10 | 5.12 | Quiz nghe, lịch 2027, tự chọn số từ mới mỗi buổi |
| 15/10 | 5.13 | 24 đề / 2.014 câu; thẻ từ hiện "xuất hiện N lần trong đề" |
| 20/10 | 5.14 (GP) | — |

Mô hình paywall: mỗi tính năng mới cho **dùng thử 1 lần**, sau đó yêu cầu Premium. Từ giữa tháng 8, họ liên tục thêm điểm chạm Premium (backup, nghe, danh sách riêng, nghe lại từ sai, thi thử full, nghe ngẫu nhiên).

**Quảng cáo trả phí** (Meta Ad Library, country=TW, xem 20/10/2026) [TT]

| Library ID | Bắt đầu | Hook | Tiêu đề |
|---|---|---|---|
| 1109349191430462 | 01/09 | 還在月月繳學費？TOPIK 準備，買一次就夠：9,000+ 單字、12屆歷屆試題… 終身使用 | 買一次，用到合格 |
| 970570316059552 | 01/09 | 距離第 108 期 TOPIK，還剩幾天？… 每天 10 個 | 第 108 期 TOPIK，一個 App 就夠 |
| 1621477472882093 | 01/09 | 想去韓國留學？多數韓國大學要求 TOPIK 3 級以上… | 留學韓國，先考 TOPIK |
| 1339076768076773 | 18/09 | 2027 年要考 TOPIK，準備從今天開始… | 2027 年 TOPIK，一個 App 就夠 |
| 1767471794293555 | 18/09 | 每天3分鐘，一題 TOPIK 測驗… 付一次，永久使用 | 我的韓文，就是這樣變好的 |
| 2125716471633677 | 18/09 | (lặp hook du học Hàn) | 留學韓國，先考 TOPIK |
| 1716272077174277 | **13/10** | 原價NT$1,990的Premium永久版，**新用戶優惠價NT$990**。免訂閱… | 新用戶優惠價 NT$990，半價入手 |

- Tất cả đăng từ page chính hãng (không có Partnership ads/KOL), creative ảnh tĩnh, landing App Store.
- Review TW 04–05/10 viết "看到廣告就下載".
- Google Ads Transparency (domain topik-note.com) ra 0 kết quả. Chưa kết luận được, vì app campaign thường không gắn domain.

**SEO / content** [TT]
- Blog 繁中 có 14 bài:
  - [2026 韓檢 TOPIK App 比較](https://topik-note.com/zh-Hant/blog/topik-app-comparison.html) (13/07, cập nhật 19/10): so 5 app gồm TOPIK Note, **Migii TOPIK**, 2000單字, một app Nhật và Anki. Bài ghi giá TW của Migii (gói luyện NT$490–1.490, Premium NT$990, Premium+AI 1 năm NT$2.490) và các điểm yếu (tính năng cốt lõi phải trả phí, nhiều gói, dịch giao diện chưa đều; một số màn còn EN/KR).
  - [2027 TOPIK考試時程](https://topik-note.com/zh-Hant/blog/topik-2027-schedule.html) (10/10).
  - Các bài chiến thuật đọc/viết câu 51–53, "考前兩週".
- Link tải trên web gắn campaign token (`ct=web-zh-hant-home`), tức là họ đo được hiệu quả kênh web.

**Cộng đồng** [TT]
- Review TW: khen rõ ràng, ví dụ và phát âm tốt, cập nhật nhanh. Xin thêm **chấm bài viết** (04–05/10) và thêm dạng quiz. Chê bài nghe trong đề lỗi/crash (09/2026), streak freeze làm câu dễ đi. Có 1 review 1★ "強迫付費" (06/2026).
- Không thấy trên YouTube (9 truy vấn), Dcard, hay các reply Threads xem được.

**Giải thích tăng trưởng TW** [SL, dựa trên các TT ở trên]
1. Meta ads 繁中 bám động cơ thi là kênh kéo user chính: page chỉ 5 follower, review nói "看到廣告就下載".
2. Giá mua đứt cùng promo NT$990 từ 13/10 biến tuần nước rút thành đỉnh doanh thu.
3. SEO so sánh chặn truy vấn "韓檢 app 推薦", lấy Migii làm mốc tham chiếu.
4. Sản phẩm ship khoảng 1,7 bản/tuần và CSKH bằng 繁中 giữ 4,9★, giúp CVR store cao.
5. Chưa có bằng chứng app được Apple feature (Appfigures bị chặn với app đối thủ, trang store không có shelf featured). Chưa kiểm tra được Apple Search Ads.

### 4.2 TOPIK Plus (mizu / Mizu Labs — iOS 6760462336, Android com.mizuvt.topikplus)

- **Định vị** [TT]: "韓文自動學習 App". Từ vựng gắn với đề thật, tự lên lịch ôn theo đường cong quên. Subtitle TW: "歷屆閱讀試題、文法與自動複習".
- **Ads** [TT]: page "TOPIK Plus tw" (id 61593953519682) chạy 6 ads video 14s 繁中 từ 04–05/09. Copy: "從例句中的單字，到實際出現過這個單字的 TOPIK 歷屆試題，輕觸一下就能查看完整資訊。你忘了哪些單字，TOPIK Plus 都知道". Library ID tiêu biểu: 1351795536758890, 2327700844700668.
- **Giá** [TT]: chỉ bán lifetime NT$499 / NT$670.
- **ASO** [TT]: mới ra 7 tuần đã vào top 3–15 iTunes TW cho 韓文 (#10), 學韓文 (#15), 韓文考試 (#3), 韓文檢定 (#10), TOPIK (#5), nhờ listing thuần 繁中.
- **Rủi ro đa sản phẩm** [TT]: https://mizuvt.com/ liệt kê **JLPT Plus, HSK Plus, TOPIK Plus**, 수능영어 Plus. [SL] Đây là một template (từ vựng + đề thật + SRS + lifetime rẻ) được nhân sang nhiều kỳ thi, có thể chạm cả Migii JLPT và Migii HSK ở TW.
- **Định danh**: Sensor Tower ghi dev "JONGHO PARK". App duy nhất khớp tên ở TW là app của mizu, và đường doanh thu trên chart xuất hiện từ ~28/08, khớp ngày ra mắt iOS 30/08. Mức "+14,7% so kỳ trước" thì chưa khớp với một app mới. Cần đối chiếu package ID trên Sensor Tower.

### 4.3 Daily Hangul (Sensor Tower: ZELOS · App Store: ALEX XINWEI LIU / Joywise Labs — iOS 6767769904)

- **Định vị** [TT]: "#1 Korean lock screen learning app… Join 70K+ learners" (https://dailyhangul.app/). Listing TW chỉ có tiếng Anh, hard paywall.
- **Ads** [TT]: page "Daily Hangul" (id 61592336822160) có ~65 ads có reach TW (13 đang chạy), bắt đầu 29/07, 30/08, 20/09, 26/09. Creative là video UGC-style tiếng Anh 8–14s ("Learn Korean from your lockscreen…").
- **Cộng đồng** [TT]: 3,3★. Review chê không tạo được tài khoản (22/08) và "沒有中文介面" (28/09).
- [SL] Mức +62% đến từ ads toàn cầu và trend widget màn hình khoá. Đây là mảng thói quen học hằng ngày, không phải luyện thi, nên không đe doạ trực tiếp Migii mà gợi ý một tính năng retention.

### 4.4 Các app còn lại

- **Hourly Hangul** (Radish Retail): listing đã bản địa hoá 繁中, ship rất dày (v3.0 24/08, 360 bài 11/09, v4.0 11/10), có import Anki và luyện viết theo nét. Không chạy ads, chỉ 1 rating TW. [SL] Sản phẩm mạnh lên nhưng chưa có kênh phân phối ở TW.
- **Hanja Hero** (Cong Hoang Thanh, VN; anh em của Kanji Hero): listing tiếng Việt, không cập nhật từ 19/06, không chạy ads TW. [SL] Doanh thu TW nhiều khả năng đến từ người Việt sống tại Đài Loan.
- **Topik Test** (Cao Hung Le): listing 简体, bỏ từ 12/2021, có review cũ chê mua lifetime xong lại bị đòi trả tiền.
- **LingoDeer**: không ads TW, không hoạt động TW mới. Vẫn #31 Grossing nhờ thương hiệu sẵn có.
- **Teuida**: ~42 ads Meta EN có reach TW (11/2025 – 01/09/2026), **hiện 0 ads**. [SL] Tắt UA giải thích mức −100% doanh thu.

---

## 5. Timeline 07–10/2026

| Ngày | Sự kiện |
|---|---|
| 26/06 – 13/07 | Đăng ký kỳ 108 tại TW |
| 03/07 | Hourly Hangul ra mắt |
| 06–09/07 | TOPIK Note 4.4–4.5: học theo cấp, ngữ pháp |
| 13/07 | Blog so sánh app (nhắm Migii) của TOPIK Note lên sóng |
| 20/07 | TOPIK Note 4.8: D-day, sổ từ sai · Daily Hangul: daily paragraph |
| 23–27/07 | TOPIK Note: Hán tự, soát lại bản dịch tiếng Trung |
| 29/07 | Daily Hangul bắt đầu Meta ads có reach TW |
| 06–17/08 | TOPIK Note: backup, 5.0 làm lại UX, luyện nghe (Premium) |
| 21/08 · 30/08 | TOPIK Plus ra mắt GP · iOS |
| **01/09** | **TOPIK Note bắt đầu Meta ads TW** · Teuida tắt toàn bộ ads TW |
| 04/09 | TOPIK Note 5.6: thi thử tính giờ + chấm 200 điểm · TOPIK Plus bắt đầu ads video |
| 18/09 | TOPIK Note thêm ads "2027" |
| ~19/09 | Doanh thu TOPIK Note vượt LingoDeer, giữ #1 nhóm tới cuối kỳ |
| 23–25/09 | TOPIK Note: onboarding tiếng Trung |
| 05/10 | Mở in phiếu dự thi kỳ 108 |
| 10/10 | TOPIK Note 5.12 + blog lịch 2027 |
| **13/10** | **TOPIK Note promo lifetime NT$990** → doanh thu lên ~$950/ngày (13–15/10) |
| 18/10 | Thi kỳ 108; điểm 台大 mất điện, huỷ thi (~700 thí sinh) |
| 20/10 | TOPIK Note 5.14 (GP) |
| Cả kỳ | Migii TOPIK có ~20 bản, release notes "fixed some bugs" |

---

## 6. ASO: thứ hạng tìm kiếm proxy (iTunes Search API, country=tw, 20/10/2026, limit=200)

| App | 韓文 | 學韓文 | 韓語 | 韓檢 | TOPIK | 韓文單字 | 韓文檢定 |
|---|---|---|---|---|---|---|---|
| TOPIK Note | 63 | — | — | **1** | **1** | **1** | **1** |
| **Migii TOPIK** | — | 62 | — | 8 | 4 | — | — |
| TOPIK Plus (mizu) | 10 | 15 | — | 22 | 5 | — | 10 |
| Topik Test | — | — | — | 24 | 33 | — | — |
| Hourly Hangul | — | — | 123 | — | — | — | — |
| LingoDeer | 5 | 3 | 4 | 18 | 69 | 11 | 7 |
| Teuida | 22 | 17 | 40 | — | 67 | 30 | — |
| HeyKorea (eUp, tham chiếu) | 15 | 10 | 12 | — | 23 | 14 | — |

"—" = không có trong 200 kết quả. Daily Hangul và Hanja Hero không xuất hiện ở từ khoá nào.

- Từ khoá bổ sung: TOPIK Note #2 "TOPIK考古題", #5 "韓語單字", #6 "韓文學習"; TOPIK Plus #3 "韓文考試", #12 "學韓語". **Migii TOPIK không xuất hiện ở từ khoá bổ sung nào.**
- Đây chỉ là proxy, không phải thứ tự thật trong App Store. Appfigures không cho keyword TW (400) nên chưa có popularity/difficulty.

---

## 7. Google Trends (geo = TW)

Chỉ số Google Trends là tương đối (0–100) trong **từng truy vấn**, nên không so trực tiếp giữa các bảng khác nhau.

### 7.1 Nhóm từ khoá ngành: 韓文 · 韓語 · 學韓文 · 韓檢 · TOPIK

**Trung bình năm (5 năm, theo tuần):**

| Năm | 韓文 | 韓語 | 學韓文 | 韓檢 | TOPIK |
|---|---|---|---|---|---|
| 2021 (từ 10/2021) | 66,5 | 9,1 | 0,2 | 0,5 | 1,7 |
| 2022 | 72,1 | 10,0 | 0,9 | 1,0 | 2,0 |
| 2023 | 78,4 | 10,3 | 1,0 | 0,9 | 1,9 |
| 2024 | 86,2 | 10,7 | 0,9 | 1,2 | 2,2 |
| 2025 | 85,5 | 10,8 | 0,9 | 1,1 | 2,4 |
| 2026 (tới 18/10) | 86,7 | 10,4 | 1,0 | 1,1 | **2,6** |

**Cùng cửa sổ 21/07–18/10 qua các năm:**

| Cửa sổ | 韓文 | 韓語 | 學韓文 | 韓檢 | TOPIK |
|---|---|---|---|---|---|
| 2022 | 68,4 | 9,8 | 0,8 | 1,0 | 1,8 |
| 2023 | 76,9 | 9,9 | 1,1 | 0,8 | 1,8 |
| 2024 | 86,0 | 10,5 | 1,0 | 1,2 | 1,9 |
| 2025 | 83,9 | 10,5 | 0,8 | 1,1 | 2,3 |
| **2026** | **88,1** | 10,3 | 1,1 | 1,2 | **2,8** |

- "韓文" là từ khoá chung lớn nhất, khoảng 8 lần "韓語" và khoảng 30 lần "TOPIK". Nó gồm cả nhu cầu dịch/tra từ, không phải chỉ học.
- "韓文" tăng +30% từ 2021 tới 2024, rồi đi ngang 2024–2026.
- "TOPIK" tăng đều (1,7 → 2,6, khoảng +50% trong 5 năm). Cửa sổ 07–10/2026 cao nhất 5 năm (+22% so cùng kỳ 2025). Nhóm người học có mục tiêu thi đang lớn lên nhanh hơn nhu cầu tiếng Hàn chung.
- "學韓文" và "韓檢" nhỏ, đi ngang. Người Đài tìm bằng "TOPIK" nhiều hơn "韓檢" (khoảng 2:1).

**So sánh với ngôn ngữ khác (5 năm, trung bình năm):**

| Năm | 韓文 | 日文 | 英文 | 泰文 | 越南文 |
|---|---|---|---|---|---|
| 2021 | 2,1 | 11,2 | 82,6 | 0,0 | 0,0 |
| 2022 | 2,4 | 12,5 | 89,9 | 0,0 | 0,0 |
| 2023 | 2,9 | 13,5 | 86,2 | 0,8 | 0,0 |
| 2024 | 3,0 | 13,8 | 83,5 | 0,8 | 0,0 |
| 2025 | 3,0 | 13,4 | 78,1 | 1,0 | 0,0 |
| 2026 | 3,0 | 12,9 | 70,0 | 1,0 | 0,0 |

- Nhu cầu "日文" ở TW gấp khoảng **4,3 lần** "韓文". "韓文" tăng +43% (2021 → 2024) rồi đi ngang. Cả "日文" và "英文" đều giảm từ 2023.

### 7.2 Mùa vụ từ khoá thi: TOPIK · 韓檢 · 韓檢報名 · 韓檢考試 · 韓語檢定 (12 tháng, theo tuần)

| Tuần bắt đầu | TOPIK | 韓檢 | Sự kiện tại TW |
|---|---|---|---|
| 07/12/2025 | **100** | 46 | Công bố điểm kỳ 10/2025 |
| 04/01/2026 | 42 | 27 | Đăng ký kỳ 105 ("韓檢報名" = 10) |
| 05/04/2026 | 75 | 34 | Tuần thi kỳ 105 (12/04) |
| 24/05/2026 | 93 | 46 | Công bố điểm kỳ 105 (29/05) |
| 21/06 – 12/07/2026 | 35–46 | 17–23 | Đăng ký kỳ 108 |
| 11/10/2026 | 74 | 38 | Tuần trước thi kỳ 108 |
| 18/10/2026 (dở dang) | 95 | **57** | Thi kỳ 108 + sự cố mất điện 台大 |
| Các tuần còn lại | 16–35 | 0–20 | Nền |

- **Đỉnh lớn nhất trong năm là các tuần công bố điểm** (12 và 05–06), cao hơn cả tuần thi. Thí sinh tìm tra điểm, rồi tìm bước tiếp theo (đăng ký kỳ sau, lên cấp). Đây là cửa sổ bán lộ trình kỳ sau, và đối thủ chưa khai thác (TOPIK Note mới chạy ads "2027" từ 18/09).
- Theo trung bình tháng 5 năm, "TOPIK" cao ở các tháng 04–05 và 10–11, thấp nhất tháng 08.
- [SL] Với Migii TOPIK ở TW, các mốc đáng chi trong 6 tháng tới: **10/12** (điểm kỳ 108), **cuối 12 – giữa 01** (đăng ký kỳ 04/2027), **28/03 – 11/04/2027** (nước rút).

### 7.3 Related queries (12 tháng)

- "TOPIK" — top: topik 考古題 (100), topik 報名 (77–90), topik 分級 (73–77), topik 考試 (68–88).
- "學韓文" — chủ yếu là 韓文 và 學 韓文; có 韓文 40 音 (bảng chữ cái).
- Nhu cầu "TOPIK考古題" (đề cũ) dẫn đầu, và TOPIK Note đang đứng #2 iTunes TW cho chính từ này. Đây là ngách Migii (đề thật + đề dự đoán) nên giành lại.

### 7.4 Từ khoá thương hiệu

**Chưa lấy được.** Ngày 20/10/2026, Google Trends trả HTTP 429 (giới hạn tần suất) liên tục cho các truy vấn thương hiệu, cả qua pytrends lẫn API widget trong trình duyệt. Các nhóm đã thử: `TOPIK · Migii · LingoDeer · Teuida · Duolingo` và `TOPIK · TOPIK Note · Daily Hangul · TOPIK Plus · Migii TOPIK` (12 tháng và 5 năm). Cần chạy lại khi hết giới hạn, hoặc từ một trình duyệt đã đăng nhập Google.

Tín hiệu thay thế [TT]:
- Dcard có từ khoá gợi ý "migii topik", tức là có người tìm tên thương hiệu trên Dcard.
- TOPIK Note không có social owned (FB 5 follower) và không có KOL, nên lượng tìm kiếm thương hiệu của họ nhiều khả năng còn thấp [SL]. Tăng trưởng của họ đến từ ads, App Store search ("韓檢", "TOPIK", "韓文單字" đều #1) và SEO bài so sánh, không đến từ người tìm tên app.

---

## 8. Đối chiếu với kế hoạch và chiến lược của Migii TOPIK

| Kế hoạch hiện tại | Quan sát | Đề xuất |
|---|---|---|
| STRATEGY_4M **KR4: Dominance TW — #1 app JLPT/TOPIK tại Taiwan (Q4/2026)**; Q4 marketing TOPIK: TW ×2 doanh thu (66,0M) | Mảng TOPIK: TOPIK Note có doanh thu store TW gấp khoảng 10 lần Migii giai đoạn 09–10; Migii −58,1% / 90 ngày | ⚠️ **Xung đột**: mục tiêu "#1 TOPIK TW" Q4/2026 khó đạt nếu chỉ giữ cách làm hiện tại. BO cần quyết: (a) giữ mục tiêu và chi cho P0/P1 ở §1, hay (b) hạ KR4 ở mảng TOPIK TW xuống mục tiêu doanh thu thực tế |
| Q4: T11 "Chốt kỳ 109" (flashsale 11/11, Black Friday có phần TW 0,5M mỗi đợt); T12 "Kỳ 110", gói vĩnh viễn ngày có điểm (TW 1M) | TW **không tổ chức kỳ 109/110**. Điểm kỳ 108 công bố **10/12**; đăng ký kỳ tiếp theo khoảng cuối 12 – giữa 01 | Gắn TW vào lịch riêng: gói vĩnh viễn/lộ trình ngày **10/12** + chiến dịch đăng ký kỳ 04/2027 |
| T10: TW Meta video AI 2,0M + ASA MAX 2,0M (01–17/10), dừng ads TW 17/10 | Meta Ad Library (20/10) **không thấy ads nào nhắc "Migii TOPIK"** cho TW; page Migii Taiwan chỉ hiện ads JLPT | Team UA kiểm lại: ads TOPIK có chạy dưới page khác, hoặc text không chứa "Migii" không. Tìm theo từ khoá có thể bỏ sót |
| T10: Booking TW = 0 cho tới khi rating store cải thiện; seeding 7 bài/tuần | Rating iOS TW vẫn 2,3★ (14). Threads có tài khoản @qingyuu_811 nhắc Migii TOPIK kèm mã giảm giá DAT386 (02/10, 14/10: 17,8K view, ~17/10) | Chưa xác nhận tài khoản này có phải seeding của team không. Nếu phải: cộng đồng TW dễ nhận ra seeding ẩn danh, nên chuyển dần sang tài khoản chính chủ + KOC có gắn nhãn |
| Q4 T11: C3 "Widget học mỗi ngày" | Hourly Hangul, Daily Hangul, TOPIK Plus đều ship widget màn hình khoá trong 07–10 | Giữ C3; thêm widget D-day theo kỳ thi TW |

---

## 9. Đề xuất cho Migii TOPIK ở TW

1. **P0 — Niềm tin store trước UA.**
   - Sửa crash/mất tiến độ iOS. Bỏ quảng cáo với user đã trả phí.
   - Release notes 繁中 nêu tính năng cụ thể, không ghi "fixed some bugs".
   - Trả lời 100% review TW trong 7 ngày. Thêm prompt rating ở khoảnh khắc tích cực.
   - Rà UI và phần giải thích sang 繁中 chuẩn Đài Loan (không lẫn EN/KR/简体).
2. **P1 — Giá TW.** Gom 10 gói còn 2–3 lựa chọn. Thêm gói mua đứt hoặc "tới hết kỳ thi" để đối lại thông điệp "還在月月繳學費？". Flash sale T-7 → T-2 trước ngày thi và tại mốc công bố điểm (10/12).
3. **P1 — Định vị "thi đỗ có chấm điểm".** AI chấm 쓰기 51–54 + thi thử full + dự đoán điểm lên subtitle, screenshot và hook ads. Cho dùng thử 1 lần chấm viết miễn phí. TOPIK Note chưa có chấm viết, và user của họ đang xin.
4. **P1 — SEO/landing 繁中.** Viết các trang "TOPIK 寫作 AI 批改", "TOPIK App 比較" (góc thi thử + chấm viết), "2027 台灣韓檢時程與準備計畫" để lấy lại SERP "韓檢 app 推薦" và "topik 考古題".
5. **P1 — ASO TW.** Đưa 韓檢 / TOPIK考古題 / 韓文單字 / 韓文檢定 vào tên, subtitle và keyword field (Migii hiện vắng mặt ở 5/7 từ khoá chính). Kiểm lại bằng công cụ có dữ liệu keyword TW.
6. **P1 — Lịch UA theo kỳ TW.** Pha công bố điểm (10/12), pha đăng ký (cuối 12 – giữa 01), pha ôn (02–03), pha nước rút (28/03–11/04). Ngay bây giờ: thông điệp cho nhóm bị huỷ thi tại 台大 khi LTTC công bố thi lại.
7. **P2 — Watchlist.** Đưa TOPIK Note và TOPIK Plus vào group Sensor Tower để theo dõi thị phần hằng tháng. Theo dõi mizuvt "Plus" (JLPT Plus, HSK Plus) cho cả Migii JLPT và Migii HSK ở TW.

---

## 10. Note

- **Phương pháp:** store listing, version history và IAP đọc trực tiếp từ App Store/Google Play TW. Ads xem trên Meta Ad Library bằng trình duyệt không đăng nhập. Social qua Jina Reader và built-in browser. Google Trends lấy bằng pytrends và API widget của trends.google.com.
- **Không lấy được:**
  - Appfigures với app đối thủ (403 Partner API; keyword TW 400), nên không có lịch sử rank theo ngày, lịch sử featured hay keyword popularity.
  - Wayback (429), nên không có lịch sử giá để biết ngày áp dụng các mức giảm lifetime.
  - Version history TOPIK Note trước 03/07.
  - Spend/reach của Meta ads TW.
  - Instagram (chặn ẩn danh); Threads khi chưa đăng nhập chỉ hiện một phần reply.
  - Apple Search Ads của đối thủ.
- **Mức doanh thu/ngày** ở §2.1 đọc bằng mắt từ ảnh chart Sensor Tower, sai số khoảng ±$30. Cần CSV để có số chính xác.
- **Mâu thuẫn định danh:** "TOPIK Plus: Learn Korean (JONGHO PARK)" trên Sensor Tower và app TOPIK Plus của mizu trên store chưa đối chiếu được 100%.
- **Google Trends** với các từ khoá nhỏ (韓檢報名, tên thương hiệu) có nhiều tuần bằng 0 do dưới ngưỡng hiển thị. Không đọc 0 là "không có ai tìm".

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc (KR4 Dominance TW)
- [[reports/analysis/2026-10-10-migii-topik-thi-phan-9T-2026.md]] — Thị phần Migii TOPIK 9T/2026
- [[reports/analysis/2026-10-08-topik-taiwan-payment-check.md]] — Kiểm tra thanh toán TOPIK TW
- [[operations/monthly/marketing/migii-topik/2026-10-marketing-migii-topik.md]] — Kế hoạch marketing TOPIK T10/2026
- [[operations/quarterly/marketing/migii-topik/2026-Q4-TOPIK-marketing.md]] — Kế hoạch marketing TOPIK Q4/2026
- [[reports/market-research/2026-10-08-migii-jlpt-doi-thu-marketing-tw.md]] — Quan sát marketing đối thủ JLPT tại TW
- [[reports/market-research/2026-10-21-topik-note-review-sentiment.md]] — Review TOPIK Note theo thị trường và sentiment
