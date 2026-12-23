# Rà soát website Migii JLPT: chạy Ads thẳng vào web được không?

> ⚠️ **Đã có bản final thay thế:** [[reports/design-reviews/2026-10-21-migii-website-bao-cao-final-jlpt-topik-hsk.md]]. Một số số liệu và nhận định trong file này đã được đính chính, xem mục 9 của bản final.

> **Bản tổng hợp:** toàn bộ vấn đề trong báo cáo này đã được gộp vào [[reports/design-reviews/2026-10-21-jlpt-website-bao-cao-tong-hop-hien-trang.md]].

> **Ngày tạo:** 2026-10-21
> **Phạm vi:** jlpt.migii.net, xem trên desktop và mobile (375px), các bản vi/en/zh-Hant/ja
> **Nguồn:** duyệt trực tiếp website ngày 21/10/2026 · GA4 JLPT (platform = web, Q3/2026: 01/07–30/09) · Power BI Purchase Web 9T/2026
> **Đi kèm:** [[reports/marketing/2026-10-21-jlpt-web-to-app-danh-gia-va-de-xuat-test.md]]
> **Giới hạn:** không tạo tài khoản và không thanh toán thử, nên các bước sau đăng nhập được suy ra từ mã nguồn JS và event GA4, không quan sát trực tiếp. Tốc độ tải đo từ một phiên trình duyệt, chưa đo bằng PageSpeed với IP JP/TW.

---

## 0. Tóm tắt

**Chạy Ads thẳng vào web là được, và nên làm theo hướng này thay vì web-to-app thuần.** Web JLPT là một sản phẩm học đầy đủ: có thi thử, từ vựng, ngữ pháp, lộ trình, và gói Premium dùng được cả trên web. Người mua không bắt buộc phải tải app. Web-to-app chỉ khác ở chỗ sau khi trả tiền thì gợi ý tải app.

**Tuy nhiên, website hiện tại chưa sẵn sàng nhận traffic trả tiền.** Có 4 lỗi chặn:

1. **Không có Meta Pixel hay TikTok Pixel**, và event `purchase` trên GA4 chỉ ghi được 80 user, trong khi Power BI có 344 đơn web Q3. Không đo được thì Meta không tối ưu được.
2. **Phải đăng nhập trước khi thanh toán.** Trong 19.560 người xem paywall web, chỉ **934 người (4,8%)** vào được màn thanh toán. Trên app Android, tỷ lệ này là 28%.
3. **Thanh toán chỉ có PayPal hoặc chuyển khoản thủ công.** Không có thẻ, Apple Pay/Google Pay hay ví địa phương, và Premium không được kích hoạt tự động.
4. **Trải nghiệm landing kém:** popup sale che màn hình ngay khi vào, kể cả trên trang Nâng cấp. Trang tải mất ~10,6 giây, có chèn quảng cáo AdSense, và không có bản tiếng Nhật.

→ Đề xuất: sửa 4 lỗi trên (khoảng 3–5 tuần dev), sau đó mới chạy test Ads. Phương án test trong báo cáo web-to-app đổi thành **"web-first"**: landing là bài thi thử miễn phí, thanh toán trên web, và trên mobile thì gợi ý tải app sau khi trả tiền.

---

## 1. Hiện trạng web (GA4, Q3/2026)

### 1.1 Traffic

| Chỉ số | Giá trị | Ghi chú |
|---|---:|---|
| Active users | ~317K | Bao gồm cả traffic rác (xem dưới) |
| Desktop / Mobile | 220K / 110K (66% / 33%) | Web chủ yếu được dùng trên desktop. Ads Meta/TikTok thì gần như 100% là mobile |
| Organic Search | 167K user (60% engaged) | Kênh chính: SEO blog và các trang thi thử |
| Direct | 154K user (26% engaged) | Engagement thấp bất thường |
| Paid Social + Paid Search | **36 user** | Hiện gần như chưa có Ads nào chạy về web |

**Traffic rác cần lọc:** China 85,8K user nhưng chỉ 10% engaged, Hong Kong 38,6K user với 26% engaged. Hai nước này chiếm khoảng 39% user web nhưng hầu như không có tương tác. Cần loại ra khỏi baseline và khỏi audience remarketing.

Các thị trường có traffic thật: ID 47K · VN 41K · JP 35K · IN 14K · TW 9,7K (engagement 54–61%).

### 1.2 Phễu mua trên web (GA4 web, Q3/2026)

| Bước | Users | So với bước trước | Ghi chú |
|---|---:|---:|---|
| Truy cập web | ~317K | — | |
| Xem popup sale (`popup_scr_view`) | 68.835 | — | Bấm popup: 7.757 (11%) |
| Xem paywall (`premium_scr_view`) | 19.560 | 6,2% | |
| Bấm chọn gói (`premium_package_click`) | 2.171 | 11,1% | |
| Bấm Nâng cấp (`premium_upgrade_click`) | 1.186 | 54,6% | |
| Hiện popup đăng nhập (`popup_login_scr_view`) | 4.394 | — | Bấm đăng nhập: 2.347 |
| **Vào màn thanh toán** (`premium_payment_scr_view`) | **934** | **4,8% số người xem paywall** | Android app: 30.472 / 107.564 = **28%** |
| Chọn chuyển khoản trong nước / nước ngoài / PayPal | 540 / 440 / 321 | | QR: 10 |
| Bấm "đã chuyển khoản" (`premium_payment_confirmed_click`) | 22 | | |
| `purchase` (GA4 web) | 80 | | |
| **Đơn web thực tế (Power BI, T7–T9)** | **344** | 1,8% số người xem paywall | GA4 ghi thiếu khoảng 77% |

**Nhận định:** người dùng web có nhu cầu thật: 19,5K người xem paywall và 344 đơn trong 3 tháng mà không cần quảng cáo. Nhưng phễu bị rò ở hai chỗ: **bắt đăng nhập** và **thanh toán thủ công**. Đây cũng chính là hai chỗ mà traffic từ Ads, vốn có ý định mua thấp hơn traffic SEO, sẽ rơi nhiều nhất.

---

## 2. Các vấn đề phát hiện khi duyệt website

### 🔴 P0 — Chặn việc chạy Ads

| # | Vấn đề | Bằng chứng | Cần sửa |
|---|---|---|---|
| 1 | **Không có pixel quảng cáo** | Trên site chỉ có GA4, GTM, AdSense, Firebase. Không có `fbq` (Meta), không có `ttq` (TikTok) | Cài Meta Pixel kèm **Conversions API (CAPI) gửi từ server** khi đơn được kích hoạt, cài TikTok Pixel + Events API. Dùng chung `event_id` để không đếm trùng |
| 2 | **Event mua bị ghi thiếu** | GA4 web ghi 80 user `purchase`, Power BI có 344 đơn. Event `premium_payment_confirmed_click` chỉ có 22 | Backend bắn event `purchase` (kèm value, currency, gói, `utm_*`, `fbclid`/`ttclid`) **ngay khi Premium được kích hoạt**, gửi cho GA4 (Measurement Protocol), Meta CAPI và BQ |
| 3 | **Phải đăng nhập trước khi xem bước thanh toán** | Popup "Bạn hãy đăng nhập trước khi nâng cấp tài khoản Premium". Chỉ 4,8% người xem paywall đến được màn thanh toán | Cho phép **checkout bằng email**: nhập email, thanh toán, hệ thống tự tạo tài khoản và gửi magic link. Hoặc đưa Google/Apple sign-in lên thành nút lớn có chữ, đặt ngay trong màn chọn gói |
| 4 | **Đăng nhập khó dùng** | Google và Apple chỉ là icon tròn nhỏ, không có chữ, và tải chậm: vài giây đầu icon còn trống. Form email và mật khẩu nổi bật hơn. *(Sửa lại so với bản trước: web có Apple Sign-in, chỉ là icon tải chậm.)* Xem thêm [[reports/design-reviews/2026-10-21-jlpt-web-ux-ui-luong-mua-hang.md]] | Làm nút "Tiếp tục với Google" và "Tiếp tục với Apple" dạng nút đầy đủ, đặt trên form email |
| 5 | **Phương thức thanh toán** | Mã JS cho thấy chỉ có **PayPal** và **chuyển khoản thủ công**: user copy số tài khoản rồi tự chuyển. Ngân hàng hiển thị theo **ngôn ngữ của trang, không theo quốc gia** (vi → ACB, zh → Alipay, ja → ngân hàng Nhật/PayPay Bank, ru → T.bank) | Tích hợp cổng có **kích hoạt tự động**: VN dùng VietQR động (PayOS/SePay), ID dùng QRIS/e-wallet (Xendit/Midtrans), JP dùng thẻ/PayPay/Konbini (KOMOJU), TW dùng thẻ/LINE Pay/JKOPay. Thêm thẻ quốc tế và Apple Pay/Google Pay. Chọn phương thức theo IP/quốc gia, không theo ngôn ngữ |
| 6 | **Premium không kích hoạt ngay** | Chuyển khoản thủ công nghĩa là phải có người xác nhận. Có các nút "đã chuyển khoản" và "liên hệ hỗ trợ" | Dùng webhook từ cổng thanh toán để tự kích hoạt trong vài giây. Đây cũng là điều kiện để gửi CAPI kịp thời |

### 🟠 P1 — Làm giảm chuyển đổi

| # | Vấn đề | Bằng chứng | Cần sửa |
|---|---|---|---|
| 7 | **Popup sale che màn hình ngay khi vào** | Popup "Bứt tốc 40 ngày cuối — 702K" hiện ngay ở trang chủ và **cả trên trang Nâng cấp**, che mất bảng giá. Trên mobile còn chồng thêm smart banner | Không hiện popup trên landing của Ads và trang `/upgrade`. Chuyển thành banner dính (sticky) ở dưới màn hình. Google Ads và Meta đều đánh giá thấp landing có interstitial |
| 8 | **Tốc độ tải** | Load ~10,6s, DOMContentLoaded ~6,1s, 3,3MB, 140 request. Trang là SPA Angular, có AdSense và nhiều thư viện | Mục tiêu LCP < 2,5s trên 4G. Landing riêng cho Ads nên là trang tĩnh nhẹ (< 500KB) |
| 9 | **AdSense chạy trên web** | Tải `adsbygoogle.js`, có iframe doubleclick | Tắt AdSense trên landing Ads và trang `/upgrade`, để không trả tiền mua traffic rồi lại để nó bấm sang quảng cáo khác |
| 10 | **Không có bản tiếng Nhật** | Có 12 ngôn ngữ (vi, en, id, zh, zh-Hant, ko, my, ru, fr, de, es, pt) nhưng không có `ja`. Vào `/ja/` bị chuyển sang `/vi/ja` và hiện nội dung tiếng Việt | Nếu nhắm người Việt/Indonesia sống ở Nhật thì dùng landing vi/id là đủ. Muốn nhắm người Nhật (định hướng "Push Local" của 4M) thì phải làm bản ja. Đồng thời sửa lỗi redirect |
| 11 | **Giá và đơn vị tiền** | Giá gói 3 tháng gốc hiển thị là **"532,222.222 ₫"** (lỗi làm tròn). Trang en và zh-Hant vẫn hiện giá VND và chữ "Voucher 137k" (chưa rõ có phải do IP Việt Nam của phiên duyệt không) | Sửa lỗi làm tròn. Hiện giá theo tiền tệ của quốc gia user. Kiểm tra lại bằng IP JP/TW |
| 12 | **Link "Mở ứng dụng"** | Smart banner dùng **Firebase Dynamic Links** (`mytestjlpt.page.link`), dịch vụ Google đã thông báo ngừng hỗ trợ. Trên desktop link chuyển sang **Messenger (m.me/Migii.JLPTApp)**, không phải trang store | Thay bằng Universal Links/App Links, hoặc Branch/AppsFlyer OneLink có deferred deep link mang theo token đăng nhập. Đây là khâu quan trọng nhất của web-to-app |

### 🟡 P2 — Nội dung và tín nhiệm

| # | Vấn đề | Cần sửa |
|---|---|---|
| 13 | Trang thi thử vẫn ghi "Bí kíp tăng 30 điểm… kỳ thi JLPT **tháng 12/2025**" | Cập nhật kỳ thi 12/2026, hoặc lấy ngày thi tự động |
| 14 | Testimonial chỉ có 4 nhận xét từ **01/2024**, lặp lại 3–4 lần | Lấy review mới, có điểm thi, chia theo quốc gia và ngôn ngữ |
| 15 | Trang chủ có `<h1>` rỗng. `og:image` là favicon với đường dẫn tương đối | Thêm H1, dùng ảnh OG 1200×630 tuyệt đối. Ảnh preview là thứ hiện ra khi link được chia sẻ hoặc dùng trong Ads |
| 16 | "Video loading…" và "Certificate loading…" hiện ra dưới dạng chữ | Có ảnh tĩnh thay thế hoặc lazy-load đúng cách |
| 17 | Traffic rác từ CN/HK | Lọc bot trong GA4, gắn cờ trước khi lấy audience |

---

## 3. Chạy thẳng web hay web-to-app?

| Tiêu chí | **Web-first** (trả tiền và học trên web, gợi ý tải app) | **Web-to-app thuần** (trả tiền trên web, bắt buộc dùng app) | **App install** (hiện tại) |
|---|---|---|---|
| Số bước đến khi trả tiền | Ít nhất | Như web-first | Store → cài → mở → đăng ký → paywall |
| Rơi user sau khi mua | Thấp, vì học ngay được trên web | Cao (tải app, đăng nhập lại) | — |
| Phí | Phí cổng ~3–5% | Như web-first | IAP 15–30% (JP/TW/US) |
| Đo lường | Pixel + CAPI, chính xác | Như web-first | SKAN/MMP, kém trên iOS |
| Retention | ⚠️ Web không có push. Streak và Daily Mission của Trục 0 chủ yếu nằm trên app | Tốt | Tốt |
| Phù hợp với | Desktop, người đã có mục tiêu thi, thị trường thanh toán bằng QR/ví (VN/ID) | Mobile, JP/TW | Như hiện tại |

**Khuyến nghị:** chạy **web-first có bước gợi ý tải app sau khi mua**. Bước đầu tiên của luồng là một **mini test miễn phí** (đây là thứ người dùng web dùng nhiều nhất: 34,5K user xem trang thi thử full test, 21K user bắt đầu làm bài), sau đó tới kết quả, rồi paywall cá nhân hoá, rồi thanh toán.

Sau khi trả tiền:
- **Trên mobile:** hiện "Tải app để luyện mỗi ngày + nhận nhắc nhở" với deep link đăng nhập sẵn.
- **Trên desktop:** cho học tiếp trên web, gửi email kèm QR để tải app.

Theo dõi D7 riêng cho nhóm chỉ dùng web và nhóm có cài app. Mục tiêu là không làm giảm mục tiêu retention của Trục 0.

---

## 4. Danh sách thay đổi theo thứ tự

| Đợt | Hạng mục | Owner | Ước lượng |
|---|---|---|---|
| **Đợt 1 — Đo lường** (tuần 1–2) | Event `purchase` server-side (GA4 MP + BQ + Meta CAPI + TikTok Events API). Pixel Meta/TikTok. Lưu `utm`/`fbclid` vào đơn hàng. Lọc bot CN/HK | Tech + MKT | 1–2 tuần |
| **Đợt 2 — Thanh toán** (tuần 2–4) | Cổng có webhook tự kích hoạt (bắt đầu với VietQR động và QRIS, sau đó KOMOJU cho JP). Chọn phương thức theo quốc gia. Sửa giá "532,222.222". Hiện tiền tệ theo thị trường | Tech + Finance | 2–3 tuần |
| **Đợt 3 — Funnel** (tuần 3–5) | Checkout bằng email/Google/Apple, không bắt đăng nhập trước. Landing tĩnh nhẹ: mini test → kết quả → paywall → thanh toán. Tắt popup và AdSense trên landing/upgrade. Deep link mới thay Firebase Dynamic Links | Product + Tech | 2–3 tuần |
| **Đợt 4 — Nội dung** (song song) | Cập nhật kỳ thi 12/2026, testimonial mới, H1, OG image. Quyết định có làm bản `ja` hay không | MKT + Content | 1 tuần |
| **Test Ads** (sau Đợt 1–3) | A/B: App install vs Web-first (mục 5 của báo cáo web-to-app), bắt đầu ở VN/ID (thanh toán QR dễ làm), sau đó đến JP | MKT | 6 tuần |

**Lưu ý thay đổi so với báo cáo web-to-app:** thứ tự thị trường test đổi lại. Lý do là hạ tầng thanh toán tự động ở VN/ID (VietQR, QRIS) dễ làm hơn nhiều so với JP. Ngoài ra, VN/ID có lượng traffic web thật lớn nhất (88K user/quý), và ID có engagement cao (54–76% trên landing `/id/mock-test`). Vì vậy:
- **VN/ID dùng để kiểm chứng luồng funnel và đo lường.** Lợi về phí gần như bằng 0.
- **JP/TW dùng để kiểm chứng lợi ích về phí,** khi đã có cổng thanh toán thẻ/PayPay/LINE Pay.

---

## 5. KPI theo dõi sau khi sửa (so với baseline Q3/2026)

| KPI | Baseline Q3/2026 | Mục tiêu sau Đợt 3 |
|---|---:|---:|
| Xem paywall → vào màn thanh toán | 4,8% | ≥ 20% |
| Xem paywall → đơn | 1,8% (344 / 19.560) | ≥ 3% |
| Đơn được kích hoạt tự động trong < 5 phút | ~0% (thủ công) | ≥ 90% |
| GA4/CAPI `purchase` khớp với Power BI | 23% (80 / 344) | ≥ 95% |
| LCP mobile, landing Ads | ~6–10s (ước tính) | < 2,5s |
