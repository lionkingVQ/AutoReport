# Báo cáo hiện trạng website Migii — JLPT · TOPIK · HSK (bản final)

> **Ngày:** 2026-10-21
> **Phạm vi:**
> - jlpt.migii.net, topik.migii.net, hsk.migii.net
> - Các site phụ: migii.net/blog (blog JLPT), hsk-vocab.migii.net (Hangen)
> - Mobile 375px và desktop
>
> **Thay thế các bản trước.** Bản này gộp và rà lại 4 báo cáo dưới đây. Khi số liệu hoặc nhận định khác nhau, **lấy theo bản này** (xem mục 9 "Đính chính").
> - [[reports/marketing/2026-10-21-jlpt-website-audit-chay-ads-web.md]]
> - [[reports/design-reviews/2026-10-21-jlpt-web-ux-ui-luong-mua-hang.md]]
> - [[reports/design-reviews/2026-10-21-jlpt-website-bao-cao-tong-hop-hien-trang.md]]
> - [[reports/design-reviews/2026-10-21-topik-hsk-website-bao-cao-tong-hop-hien-trang.md]]
>
> **Liên quan:** [[reports/marketing/2026-10-21-jlpt-web-to-app-danh-gia-va-de-xuat-test.md]] · review trước đó [[reports/design-reviews/2026-04-11-jlpt-web-landing-review.md]]
>
> **Nguồn số liệu:**
> - Duyệt trực tiếp ngày 21/10/2026
> - GA4 của 3 property, Q3/2026 (01/07–30/09)
> - Power BI BusMetrics 9T/2026 và Q3/2026, kéo ngày 21/10
> - Mã nguồn JS công khai của các trang

---

## 0. Tóm tắt cho lãnh đạo

**Kết luận:** cả ba website đều có **sản phẩm lõi tốt** (kho đề lớn, chấm theo kỹ năng, dùng chung tài khoản với app), và **đã bán được hàng dù không chạy quảng cáo**. Tuy vậy, **chưa site nào sẵn sàng nhận traffic quảng cáo trả tiền.**

- Ba site dùng **chung một nền tảng** (Angular, chung component đăng nhập, paywall, popup, smart banner). Vì vậy **13 lỗi nền tảng có ở cả ba site**, và sửa một lần là áp dụng được cho cả ba.
- Mỗi site có thêm những điểm nghẽn riêng: TOPIK bắt đăng nhập trước khi thi, HSK chỉ phục vụ người Việt, JLPT bỏ phí màn kết quả thi.

### 0.1 Bảng so sánh

| | **JLPT** | **TOPIK** | **HSK** |
|---|---|---|---|
| Điểm UX (10 heuristic, /50) | 26 | 24 ⚠️ *chấm một phần* | **29** |
| User web thật Q3 | ~83K (jlpt.migii.net, đã trừ ~122K bot CN/HK) + 144K đọc blog | ~22K | ~17,7K + 11,5K Hangen |
| Doanh thu web 9T/2026 | **703M · 991 đơn** | 461M · 587 đơn | 167M · 246 đơn |
| % web / tổng doanh thu sản phẩm | 5,5% | **11,8%** | 8,1% |
| Doanh thu web Q3 / user web thật | ~3,0K VND | **~6,0K VND** | ~3,6K VND (site chính) |
| Khách thi thử không cần tài khoản | ✅ | ❌ (các đề đã thử, kể cả mini test) | ✅ (có nút "Tiếp tục không cần đăng nhập") |
| Paywall → màn thanh toán | 4,8% (~6% nếu bỏ bot) | **16,3%** | 10,7% |
| Paywall → đơn *(proxy)* | 1,8% | **3,8%** | 3,3% |
| Popup sale tiếp cận | ~49% user thật | 20% | **58%** |
| Event `purchase` GA4 so với đơn thật | 23% (thiếu) | 73% (thiếu) | **412% (thừa)** |
| Ngôn ngữ | 12, **không có `ja`** | 12, có `ja`/`th`/`zh-TW`/`ko` | **chỉ `vi` và `en`** (`en` chưa khai báo hreflang) |
| Meta/TikTok Pixel | ❌ | ❌ | ❌ |
| AdSense trên site | Có | Có | Không |
| Đăng nhập | Icon nhỏ, 2 modal riêng | Giống JLPT | ✅ Gộp một màn, nút Google có chữ, nhập email trước |

### 0.2 Năm vấn đề lớn nhất

1. **Không đo được giao dịch** (cả 3 site): không có pixel quảng cáo. Event mua trên GA4 được gửi từ server nhưng không gắn với phiên của user, và số đếm thì lệch (thiếu 27–77%, hoặc thừa 4 lần).
2. **Bắt đăng nhập trước khi thanh toán** (cả 3 site). Riêng **TOPIK còn bắt đăng nhập trước khi được thi**, nên chỉ ~4,8% user web bắt đầu một bài thi.
3. **Thanh toán thủ công** (cả 3 site): chủ yếu là PayPal hoặc chuyển khoản tự copy số tài khoản, Premium không kích hoạt ngay. **TOPIK ở Đài Loan bán được 0 đơn web.**
4. **Popup và paywall làm hỏng trải nghiệm:** popup sale hiện ngay khi vào trang, kể cả trên trang giá (JLPT, HSK). Màn kết quả JLPT có giấy báo điểm giả ghi ngày 2024, bị thẻ upsell chung chung che lên.
5. **Chưa sẵn sàng cho thị trường quốc tế:** HSK chỉ có `vi`/`en` (239/246 đơn web là VN), JLPT không có `ja`, tiền tệ và phương thức thanh toán chưa bản địa hoá.

### 0.3 Khuyến nghị

- **Một đội web chung** sửa 13 lỗi nền tảng theo 4 đợt (~5 tuần), lấy **luồng đăng nhập của HSK làm chuẩn** cho cả ba site.
- **Hai thay đổi nhỏ có tác động lớn nhất:**
  - TOPIK: gỡ bắt đăng nhập ở mini test và đề miễn phí.
  - JLPT và HSK: bỏ popup trên trang giá và màn kết quả.
- **Chỉ chạy quảng cáo về web** sau khi xong Đợt 1–3, theo mô hình **web-first** (chi tiết ở mục 7).

---

## 1. Phương pháp và mức độ tin cậy

| Hạng mục | Cách làm | Độ tin cậy |
|---|---|---|
| Luồng UX | Đi thử như một khách chưa có tài khoản trên mobile và desktop: trang chủ, danh sách đề, làm bài, kết quả, đề khoá, paywall, đăng nhập/đăng ký, blog | Cao với JLPT. **TOPIK chưa xem được màn làm bài và kết quả** (bị chặn đăng nhập). HSK vào được màn bắt đầu thi nhưng chưa làm hết bài |
| Sau đăng nhập và thanh toán | **Không tạo tài khoản, không thanh toán.** Phương thức thanh toán được suy ra từ mã JS và event GA4 | Trung bình |
| Traffic và phễu | GA4 theo `platform = web` và `hostName` | Trung bình. Event `purchase` không có hostname và thiết bị (gửi từ server). Bot CN/HK làm méo số của JLPT |
| Doanh thu | Power BI, chiều `Platform = Web` (`Purchase Web`) | Cao. Power BI không tách theo thiết bị |
| Tốc độ | Đo trong phiên trình duyệt và bằng curl. **PageSpeed API bị hết quota trong ngày** | **Thấp.** Không so sánh được giữa các site (xem P14) |
| Heuristic | Chấm 0–5 cho 10 tiêu chí Nielsen | Chủ quan. TOPIK chấm một phần |

---

## 2. Hiện trạng theo số liệu

### 2.1 Traffic web (GA4, Q3/2026)

| | JLPT | TOPIK | HSK |
|---|---|---|---|
| Host chính | jlpt.migii.net 205K user, **trong đó ~122K từ CN/HK, gần như toàn desktop, engagement 10–25%** → còn ~83K thật | topik.migii.net 22K | hsk.migii.net 17,7K |
| Site phụ | migii.net/blog 144K (mobile 73K, desktop 69K) | — | hsk-vocab.migii.net 11,5K (90% mobile, 75% engaged) |
| Thiết bị (host chính, không tính bot) | ~45K desktop · ~40K mobile | 14,2K desktop · 7,3K mobile | 14K desktop · 3,6K mobile |
| Kênh | Organic Search 167K · Direct 154K · Paid 36 | Direct 11,5K · Organic 8,2K · Paid ~0 | Direct 15,9K · Organic 11,2K · Paid 0 |
| Quốc gia (thật) | ID · VN · JP · IN · TW | **VN 13,3K · KR 3,3K** · TW 1,2K | **VN 26,5K (~90%)** · ID 707 |
| Host dev lẫn vào dữ liệu | jlpt-web-dev, localhost, translate.goog | topik-web-dev, localhost, 192.168.x | localhost, hsk-vocab-dev |

**Nhận định:**
- **Không có paid traffic vào web.** Toàn bộ doanh thu web có được mà không có quảng cáo trả tiền dẫn vào (có thể có link từ social hoặc affiliate, chưa tách được).
- Quảng cáo Meta/TikTok gần như toàn bộ là mobile. Trong khi đó **TOPIK và HSK có 64–79% user web dùng desktop**, nên trải nghiệm mobile của hai site này chưa được kiểm chứng với lượng traffic lớn.

### 2.2 Doanh thu web (Power BI, 9T/2026)

| | JLPT | TOPIK | HSK |
|---|---|---|---|
| Tổng doanh thu sản phẩm | 12.701M | 3.919M | 2.064M |
| Purchase Web | **703M (5,5%)** · 991 đơn | **461M (11,8%)** · 587 đơn | **167M (8,1%)** · 246 đơn |
| Riêng Q3 | 246M · 344 đơn | 132M · 159 đơn | 64M · 104 đơn |
| Thị trường web chính | ID 145M · VN 142M · US 101M · JP 100M · TW 21M | VN 358M · KR 73M · US 12M | VN 163M (239 đơn) |
| Thị trường **0 đơn web** | TH | **TW**, TH | ID, TH, UK, DE |
| AOV web so với app | JP **+21%**, TW **+40%**, US **+39%** · VN −24% · ID ngang | Ngang hoặc cao hơn một chút (VN 796K so với 790K, KR 759K so với 685K) | Cao hơn một chút (VN 680K so với 642K) |
| Mùa cao điểm | T6: 126M / 259 đơn (trước kỳ thi T7) | — | — |

**Nhận định:**
- **TOPIK phụ thuộc vào web nhiều nhất** (11,8%) và có tệp user web giá trị nhất (~6K VND/user, gấp đôi JLPT).
- **JLPT ở JP/TW/US là nơi khách web chọn gói dài hơn,** đây là tín hiệu tốt cho web-first.
- **TOPIK TW** (thị trường "Dominance" theo 4M) và **HSK ngoài VN** gần như không có đơn web.

### 2.3 Phễu mua hàng trên web (GA4 + Power BI, Q3/2026)

| Bước | JLPT | TOPIK | HSK |
|---|---:|---:|---:|
| User host chính | 205K (~83K thật) | 22K | 17,7K |
| Popup sale hiện ra | 68,8K (trong đó CN/HK ~28K) | 4,4K | 16,9K (toàn property) |
| Bắt đầu một bài thi full test | 21,4K | ~1,05K | 3,6K |
| Xem kết quả thi | 10,3K (48%) | ~0,2K (TOPIK I full) | 1,8K (49%) |
| Xem paywall | 19,4K | 4,1K | 3,2K |
| Bấm chọn gói | 2,2K (11%) | 774 (19%) | 476 (15%) |
| Popup bắt đăng nhập | 4,4K | 3,6K | 4,2K lời mời (2,3K bỏ qua) |
| **Vào màn thanh toán** | **934 (4,8%)** | **676 (16,3%)** | **340 (10,7%)** |
| **Đơn thật (Power BI)** | **344 (1,8%)** | **159 (3,8%)** | **104 (3,3%)** |
| `purchase` GA4 | 80 user (không có host) | 116 event, 0 user | 429 event, 0 user |

*Tỷ lệ "→ đơn" là proxy: số đơn web chia cho số người xem paywall. Không phải đơn nào cũng đi qua paywall web.*

**Nhận định:**
- **Điểm rơi user lớn nhất của cả ba site là bước paywall → thanh toán,** do phải đăng nhập trước.
- JLPT tệ nhất ở bước này (4,8%) vì luồng đăng nhập kém nhất và popup che trang giá.
- TOPIK chuyển đổi tốt nhất sau paywall, nhưng **mất user ngay từ đầu phễu** (chỉ ~4,8% user bắt đầu thi, so với ~20–26% ở HSK và JLPT).

---

## 3. Vấn đề chung của nền tảng (cả 3 site)

Mức độ:
- 🔴 chặn chuyển đổi, hoặc chặn việc chạy Ads
- 🟠 làm giảm chuyển đổi rõ rệt
- 🟡 ảnh hưởng đến lòng tin, SEO hoặc chất lượng

Công sức: S = dưới 3 ngày dev · M = 1–2 tuần · L = 2–4 tuần

| ID | Vấn đề | Có ở | Bằng chứng | Hướng sửa | Mức | Công sức |
|---|---|---|---|---|:-:|:-:|
| **P1** | Không có pixel quảng cáo | J · T · H | Không có `fbq` hay `ttq`, kể cả trên blog | Meta Pixel + CAPI, TikTok Pixel + Events API, chung `event_id` | 🔴 | S |
| **P2** | Event `purchase` sai và không gắn với user | J · T · H | GA4 so với Power BI: J 23% · T 73% · H 412%. `hostName` không có, `activeUsers` = 0 (gửi từ server không mang `client_id`) | Gửi từ server khi kích hoạt Premium, mang `client_id`/`user_id`, `transaction_id` chống trùng, kèm value, currency, gói, utm, fbclid/ttclid | 🔴 | M |
| **P3** | Bắt đăng nhập trước khi xem bước thanh toán | J · T · H | Popup "đăng nhập trước khi nâng cấp" ở cả 3 site | Checkout bằng email (thanh toán xong tự tạo tài khoản, gửi magic link), hoặc đăng nhập 1 chạm ngay trong paywall. Sau đăng nhập đưa user về đúng gói đã chọn | 🔴 | M |
| **P4** | Thanh toán thủ công, Premium không kích hoạt ngay | J · T · H | Mã JS: PayPal + danh sách tài khoản ngân hàng theo **ngôn ngữ của trang** (vi→ACB, ja→ngân hàng Nhật/PayPay Bank, zh→Alipay, ru→T.bank). Có nút "đã chuyển khoản" và "liên hệ hỗ trợ". HSK còn khuyến khích chuyển khoản bằng ưu đãi "-5%" | Cổng có webhook tự kích hoạt: VietQR động (VN), QRIS/e-wallet (ID), thẻ/PayPay/Konbini (JP), thẻ/LINE Pay/JKOPay (TW), thẻ quốc tế, Apple Pay/Google Pay. Chọn phương thức theo quốc gia, không theo ngôn ngữ | 🔴 | L |
| **P5** | Popup sale hiện ngay khi vào trang, cả trên `/upgrade` | J · H · (T: có popup theo GA4 nhưng không thấy trên `/upgrade` khi duyệt) | J: popup che bảng giá. H: popup với 58% user, không đóng được bằng Esc | Không hiện popup ở `/upgrade`, màn kết quả và landing. Mỗi phiên tối đa 1 popup, ưu tiên banner dính dưới màn hình | 🔴 | S |
| **P6** | Nội dung bị khoá dẫn tới **đăng nhập**, không dẫn tới **paywall** | J · T | "Đăng nhập để tham gia luyện thi" / "Đăng nhập để sử dụng tính năng này" | Nội dung Premium dẫn tới paywall với nhãn rõ ràng. Chỉ yêu cầu đăng nhập khi lưu tiến trình hoặc xem giải thích | 🟠 | S |
| **P7** | Đăng nhập khó dùng | J · T (H đã làm tốt) | Google và Apple chỉ là icon 40px không có chữ, tải chậm (vài giây đầu còn trống). Đăng nhập và đăng ký là 2 modal riêng, chuyển qua lại bằng link "tại đây" nhỏ. Form đăng ký 5 trường + checkbox (nhãn "Phone number" còn tiếng Anh) | **Dùng component của HSK**: một màn, nút Google/Apple có chữ, nhập email trước, đăng ký chỉ cần email + mật khẩu | 🟠 | S |
| **P8** | Smart banner và CTA dùng Firebase Dynamic Links (`*.page.link`), Google đã thông báo ngừng hỗ trợ. Link vẫn còn chạy nhưng là rủi ro. JLPT trên desktop chuyển sang Messenger | J · T · H | Kiểm tra bằng curl | Universal Links/App Links hoặc Branch/OneLink có deferred deep link mang token đăng nhập | 🟠 | M |
| **P9** | Không có bước sau khi mua *(chưa kiểm chứng)* | J · T · H | Không thấy trang "bắt đầu học" hay email xác nhận | Trang "Ngày 1", email xác nhận, trên mobile gợi ý tải app | 🟠 | S |
| **P10** | Gạch giá −50% thường trực, nhãn "Voucher xxk" khó hiểu | J · T · H | Trang `/upgrade` | Ghi "Đã giảm xxK", sale có hạn thật, hiện giá/tháng | 🟠 | S |
| **P11** | Testimonial cũ và lặp | J · T · H | J 01/2024 (4 người lặp 3–4 lần) · T 01/2024 (3 người lặp 3 lần) · H **2022** | Review mới có điểm thi, chia theo thị trường | 🟡 | S |
| **P12** | SEO on-page | J · T · H | `<h1>` rỗng hoặc không có, `og:image` là favicon. Tiêu đề trang không đổi theo route (J, T) | H1, title/meta riêng cho từng route, OG 1200×630 | 🟡 | S |
| **P13** | Dữ liệu GA4 bẩn | J · T · H | Host dev/localhost gửi vào property production. J: ~122K bot CN/HK | Chặn hostname dev, lọc bot | 🟡 | S |
| **P14** | Tốc độ tải **chưa đo chuẩn được** | J · T · H | Load trong phiên duyệt: J ~10,6s · T ~7,2s · H ~2,2s (**H có thể đã có cache**). TTFB HTML: J/T ~0,87s, H ~1,6s. J và T tải AdSense cùng nhiều script bên thứ ba | Đo bằng PageSpeed/CrUX theo IP từng thị trường. Mục tiêu LCP < 2,5s trên 4G. Tắt AdSense ở landing, paywall và màn kết quả (J, T) | 🟠 | M |

---

## 4. Vấn đề riêng của Migii JLPT

| ID | Vấn đề | Bằng chứng | Hướng sửa | Mức | Công sức |
|---|---|---|---|:-:|:-:|
| **J1** | **Màn kết quả: giấy báo điểm giả** mô phỏng tờ 合否結果通知書 có QR và dấu "CERTIFIED", ghi ngày **29/08/2024**, ô tên trống. Rủi ro thương hiệu JLPT (JF/JEES) | Nộp bài Test 1 N3 | Thay bằng thẻ kết quả mang thương hiệu Migii, ghi ngày thực tế | 🔴 | S |
| **J2** | **Thẻ "Nâng cấp premium" che kết quả** (mobile che điểm, desktop che thẻ kỹ năng). Bấm X không đóng được trong lần thử *(cần QA xác nhận)* | Ảnh chụp mobile và desktop | Đặt thẻ dưới phần kết quả, đóng được | 🔴 | S |
| **J3** | **Upsell chung chung:** "đạt được mục tiêu nhanh hơn gấp 4,6 lần!" (không có nguồn), không dùng kết quả của user | Màn kết quả | "Bạn còn thiếu X điểm để đỗ N3 · yếu nhất: Đọc hiểu · còn N ngày → lộ trình N ngày" | 🔴 | M |
| **J4** | Lỗi hiển thị số: "0/60.0000000000001" (kết quả), "532,222.222 ₫" (giá gói 3 tháng) | Màn kết quả, trang chủ, `/upgrade` | Làm tròn khi hiển thị | 🟠 | S |
| **J5** | **Trang chủ không có tiêu đề giá trị và CTA ở màn hình đầu** *(chưa sửa từ 04/2026)*. CTA đầu tiên ở y = 1.938px (~2,4 màn hình). 5 thẻ cấp độ dài ~2,5 màn hình không có nút | Mobile 375px | Tiêu đề kiểu "Bạn còn cách N3 bao nhiêu điểm?" + dải chọn cấp + "Thi thử 15 phút" | 🔴 | S |
| **J6** | Danh sách đề mặc định là **full test 140 phút**. Mini test và Skill test bị giấu trong bộ lọc. 20 thẻ đề giống hệt nhau, chỉ có icon ổ khoá nhỏ | `/mock-test/jlpt-n3` | Người mới mặc định mini test, nhãn "Miễn phí/Premium" rõ ràng | 🔴 *(với Ads)* | S |
| **J7** | Màn làm bài: bấm vào chữ của đáp án không chọn được (phải bấm nút tròn nhỏ). Đồng hồ và nút "Nộp bài" giấu trong menu ☰ | Thao tác thử | Bấm cả dòng để chọn, đồng hồ dính trên đầu | 🟠 | S |
| **J8** | Giải thích đáp án bị khoá hoàn toàn sau đăng nhập | "Vui lòng đăng nhập để xem giải thích" ở mọi câu | Cho xem miễn phí 2–3 câu, sau đó mới yêu cầu đăng nhập (giữ đăng nhập ở chỗ này là hợp lý) | 🟡 | S |
| **J9** | **Không có bản tiếng Nhật.** `/ja/` chuyển sang `/vi/ja` và hiện tiếng Việt (soft-404). `/en/blog/...` trên jlpt.migii.net cũng hiện trang chủ | curl | Sửa redirect. Làm bản `ja` nếu nhắm người Nhật bản địa ("Push Local" theo 4M) | 🟠 | L |
| **J10** | Blog (migii.net, 144K user/quý, nguồn vào lớn nhất): bài dài ~12.900px, **CTA sản phẩm đầu tiên ở y ≈ 8.000px**. Tiêu đề "[2025]". Traffic landing blog giảm: T6 83K → T9 53K session | Bài "Nihongo So Matome N3" | CTA ở đầu, giữa và dính cuối bài. Gắn UTM, cài pixel, bật theo dõi xuyên domain. Cập nhật bài | 🔴 | S |
| **J11** | Blog "**PDF Free Download**" sách So Matome (của NXB ASK) | Tiêu đề và nội dung bài | Pháp chế xem lại rủi ro bản quyền | 🟠 | — |
| **J12** | "Video loading…" và "Certificate loading…" *(chưa sửa từ 04/2026)*. Trang thi thử ghi "kỳ thi **12/2025**" | Trang chủ, `/upgrade`, `/mock-test` | Ảnh thay thế, cập nhật kỳ thi 12/2026 | 🟡 | S |
| **J13** | Tiền tệ và nhãn chưa bản địa hoá: trang `en`/`zh-Hant` hiện VND và "Voucher 137k" *(có thể do IP VN của phiên duyệt)* | `/en/upgrade`, `/zh-Hant/upgrade` | Hiện giá theo tiền tệ thị trường, kiểm tra lại bằng IP JP/TW | 🟠 | S |
| **J14** | Menu mobile giấu "Thi thử" trong "Tính năng ▾" | Menu | Đưa "Thi thử" ra cấp đầu | 🟡 | S |

## 5. Vấn đề riêng của Migii TOPIK

| ID | Vấn đề | Bằng chứng | Hướng sửa | Mức | Công sức |
|---|---|---|---|:-:|:-:|
| **T1** | **Bắt đăng nhập trước khi được thi,** kể cả mini test 30 phút và đề không có khoá | "Topik I – 1" (mini), "Topik II – 1" (full): "Đăng nhập để sử dụng tính năng này". Chỉ ~1.050 user bắt đầu full test trên 22K | Cho khách thi mini test và đề miễn phí không cần tài khoản | 🔴 | S |
| **T2** | **TW: 0 đơn web**, 100% doanh thu TW qua IAP. TW là thị trường "Dominance" | Power BI 9T. Luồng "bank" thiết kế cho VN/KR (xem [[reports/analysis/2026-10-08-topik-taiwan-payment-check.md]]) | Thẻ, LINE Pay, JKOPay cho TW. Ẩn thông tin chuyển khoản VN/KR với user TW | 🔴 | M |
| **T3** | **CTA duy nhất ở trang chủ dẫn sang app** (`migiitopik.page.link`), ở y = 2.339px | DOM | CTA ở màn hình đầu, dẫn vào mini test trên web | 🔴 | S |
| **T4** | Smart banner "Mở" trỏ tới **App Store bản US** với mọi user, kể cả Android và VN | href | Phân luồng theo hệ điều hành và quốc gia | 🟠 | S |
| **T5** | Tiêu đề lẫn ngôn ngữ: "Lộ trình nhanh 3 tháng để học ngôn ngữ **mastery**!". Banner hero bị cắt chữ trên mobile | Trang chủ | Viết lại tiêu đề giá trị, có CTA | 🟠 | S |
| **T6** | **Paywall mở đầu bằng "Tính năng sắp ra mắt"** (Chatlive, Động từ bất quy tắc, Quét phiếu…) | `/upgrade` | Mở đầu bằng giá trị đang có và kết quả học | 🟠 | S |
| **T7** | **Tràn ngang trên mobile** ở trang đề (trang rộng 438px trên màn 375px). Tab Full/Mini/Hard bị xuống dòng, popup đăng nhập bị lệch khung | `scrollWidth` | Sửa responsive | 🟠 | S |
| **T8** | 3 đề tham khảo chính thức (102A/96A/91A) bị khoá nhưng nằm đầu danh sách, vẫn có nút "Bắt đầu" như đề miễn phí | `/mock-test/topik-i`, `/topik-ii` | Nhãn Premium rõ ràng, đề miễn phí lên đầu, hoặc mở một phần đề tham khảo làm mồi | 🟡 | S |
| **T9** | Bản `ko` có title chung chung "Migii TOPIK". Chưa kiểm tra nội dung | curl `/ko/` | Kiểm tra lại nội dung | 🟡 | S |

*Điểm tốt của TOPIK:* danh sách đề có tab Full/Mini/Hard nhìn thấy ngay. Menu desktop đầy đủ (Lý thuyết, Lộ trình, Luyện tập, Đề thi). Lý thuyết từ vựng và ngữ pháp được dùng nhiều (6,2K user).

## 6. Vấn đề riêng của Migii HSK

| ID | Vấn đề | Bằng chứng | Hướng sửa | Mức | Công sức |
|---|---|---|---|:-:|:-:|
| **H1** | **Chỉ có `vi` và `en`.** `en` chưa khai báo hreflang. `/id/`, `/zh-Hant/`, `/th/`, `/ko/`, `/ja/` vẫn hiện tiếng Việt. 239/246 đơn web là VN | curl. Power BI | Khai báo hreflang cho `en`, làm `id`, thanh toán quốc tế. **Điều kiện trước** cho "HSK push quốc tế 2027" (4M §5.2) | 🔴 | L |
| **H2** | **Popup và banner quá dày:** popup tiếp cận 58% user. Trang đề thi xếp chồng 2 banner ("−50% −5% chuyển khoản" và "Tăng 86% khả năng đỗ HSK" (không có nguồn)) | GA4. Ảnh chụp | Mỗi phiên tối đa 1 popup, gộp banner, bỏ con số không có nguồn | 🔴 | S |
| **H3** | **Nút "Trải nghiệm ngay!" bị ẩn trên mobile.** Trang chủ mobile không có CTA nào trong nội dung trước footer (y ≈ 5.069px) | DOM: `offsetParent = null` | Hiện CTA trên mobile, đưa lên màn hình đầu | 🔴 | S |
| **H4** | **Paywall có 6 thẻ giá** (Premium ×3, miA ×3), tab khó nhận ra. **Gói Trọn đời 629K chỉ hơn gói 1 năm 559K có 70K.** Header cột miA trong bảng so sánh bị trống. Danh sách quyền lợi của gói miễn phí không rõ ✓/✗ | `/upgrade` | Một gói "neo" rõ ràng, giải thích miA (AI chấm viết) bằng một câu, xem lại khoảng cách giá giữa các gói, dùng ✓/✗ rõ ràng | 🟠 | M |
| **H5** | **Tràn ngang trên mobile** (trang rộng 395px trên 375px): chữ hướng dẫn thi và link "Tiếp tục không cần đăng nhập" bị cắt | `scrollWidth` | Sửa responsive | 🟠 | S |
| **H6** | Số liệu không nhất quán trên trang đề: "0/100", "Hơn 1,000 đề", "12 / 80". Dòng "Hơn 1,000" bị vỡ cột | `/hsk-3/mock-test` | Thống nhất số liệu | 🟡 | S |
| **H7** | Hangen (hsk-vocab, 11,5K user, 75% engaged) là site tách rời, không dẫn sang thi thử hay paywall HSK | GA4 hostName | CTA chéo giữa hai site, dùng chung tài khoản, đo phễu chéo | 🟠 | M |
| **H8** | Footer: link YouTube trỏ tới kênh **@migii-luyenthijlpt** | Danh sách link | Sửa thành kênh của HSK | 🟡 | S |

*Điểm tốt của HSK (nên đưa sang JLPT và TOPIK):*
- Màn đăng nhập/đăng ký gộp một, nút "Đăng nhập bằng Google" có chữ, nhập email trước.
- Lời mời đăng nhập mềm **"Tiếp tục không cần đăng nhập"**: 2,3K user chọn bỏ qua và vẫn được làm bài.
- Nhãn "Premium – Chưa mở khoá" rõ ràng.
- Công tắc "Thi thử như thi thật".
- Không có AdSense.
- Footer đầy đủ chính sách (thanh toán, hoàn tiền, bảo mật, vận chuyển), có đăng ký Bộ Công Thương và DMCA.

---

## 7. Chạy quảng cáo về web: kết luận thống nhất

| Câu hỏi | Kết luận |
|---|---|
| Chạy quảng cáo thẳng vào web hay web-to-app? | **Web-first**: thi thử ngắn → kết quả cá nhân hoá → paywall → thanh toán tự kích hoạt. Sau khi mua, trên mobile thì gợi ý tải app. Web-to-app thuần (bắt buộc dùng app sau khi mua) có thêm một bước rơi user mà không mang lại thêm lợi ích |
| Khi nào bắt đầu? | **Sau Đợt 1–3** (mục 8). Trước đó chưa đo được giao dịch (P1, P2), và phễu rơi mạnh ở bước đăng nhập và thanh toán (P3, P4) |
| Sản phẩm nào trước? | **JLPT:** traffic tự nhiên lớn nhất, kho đề và màn kết quả là chất liệu sẵn có. **TOPIK** chỉ chạy sau khi sửa T1–T3. **HSK** ngoài VN chỉ chạy sau khi xong H1 |
| Thị trường nào trước? | **VN trước** để kiểm chứng luồng funnel và đo lường (VietQR tự động dễ làm, lợi về phí store gần như bằng 0). **JP/TW sau**, khi đã có thẻ/PayPay/LINE Pay, để kiểm chứng lợi ích về phí store (IAP chiếm 71–97% doanh thu đã trả phí ở đây). **ID:** kế hoạch 2027 khoá Ads JLPT ID ở mức 2026, nên chỉ test bằng cách **chuyển ngân sách nội bộ** trong ID, không cộng thêm |
| Ngân sách? | Lấy từ ngân sách Ads hiện có của thị trường test (~10–15% ngân sách Meta), chia A/B giữa App install và Web-first. **Không cộng thêm**, đúng quy tắc 2027 "không bù doanh thu bằng thêm Ads" |
| Rủi ro với chiến lược? | ⚠️ Trục 0 (Retention): web không có push và streak như app. Cần theo dõi D7 riêng của nhóm chỉ dùng web. Thuế JCT/VAT khi bán trực tiếp ở JP/TW (Kế toán xác nhận trước khi scale) |
| Chỉ số quyết định | ROAS ròng (sau phí và refund) D7/D30 của nhánh Web-first ≥ 1,1 lần nhánh App install · kích hoạt Premium tự động ≥ 90% · refund ≤ 3% |

---

## 8. Lộ trình sửa

| Đợt | Thời gian | Nền tảng chung | JLPT | TOPIK | HSK |
|---|---|---|---|---|---|
| **0 — Sửa nhanh** | Tuần 1 | P5 bỏ popup ở `/upgrade` và màn kết quả | J1, J2, J4, J7, J12 | **T1**, T3, T7 | H2, H3, H5, H8 |
| **1 — Đo lường** | Tuần 1–2 | P1, P2, P13 | J10 (UTM, pixel cho blog) | — | — |
| **2 — Thanh toán** | Tuần 2–4 | P4, P9 | J13 | **T2** (TW) | Bỏ ưu đãi "-5% chuyển khoản" khi đã có QR tự động |
| **3 — Funnel** | Tuần 3–5 | P3, P6, **P7 (dùng component HSK)**, P8, P10, P14 | J3, J5, J6, J8, J10 (CTA), J14 | T4, T5, T6, T8 | H4, H6, H7 |
| **4 — Nội dung và quốc tế hoá** | Q4/2026–Q1/2027 | P11, P12 | J9 (quyết định bản `ja`), J11 | T9 | **H1** (`en` hreflang, `id`, thanh toán quốc tế) |
| **Test quảng cáo web-first** | Sau Đợt 1–3 | — | VN → JP/TW | Sau khi xong T1–T3 | Chỉ VN cho đến khi xong H1 |

---

## 9. Đính chính so với các bản trước

| # | Bản trước ghi | Đính chính | Lý do |
|---|---|---|---|
| 1 | "92% lượt mua web đến từ desktop. Mobile web gần như không bán được" | **Không kết luận được.** Event `purchase` gửi từ server không có hostname và thiết bị, nên GA4 xếp mặc định vào "desktop". Power BI không tách theo thiết bị | Kiểm tra `hostName` của event `purchase` = (not set) |
| 2 | JLPT web có "~317K user, ~190K thật, 66% desktop" | jlpt.migii.net có **205K user, trong đó ~122K từ CN/HK (gần như toàn desktop)**, còn ~83K thật, tỷ lệ ~53% desktop. Con số 317K có gộp cả blog migii.net (144K) | Tách số liệu theo hostName và country |
| 3 | "Doanh thu web/user TOPIK gấp 4,6 lần JLPT" | **Khoảng gấp 2 lần** (TOPIK ~6,0K so với JLPT ~3,0K VND/user thật) | Mẫu số JLPT đã được sửa (đính chính #2) |
| 4 | Phễu desktop JLPT (191K lượt truy cập → 74 purchase) | **Bỏ.** Mẫu số có bot, tử số là event gửi từ server | Như #1, #2 |
| 5 | "Popup tiếp cận 22% user JLPT" | **~49% user thật** (~41K / 83K, sau khi trừ ~28K lượt từ CN/HK) | Tách theo country |
| 6 | "HSK chỉ có tiếng Việt" | **Có `vi` và `en`**, nhưng `en` chưa khai báo hreflang. Các ngôn ngữ khác hiện tiếng Việt | curl `/en/` có `lang="en"` và title tiếng Anh |
| 7 | "JLPT không có Apple Sign-in" | **Có**, chỉ là icon nhỏ và tải chậm | Đã sửa trong bản audit JLPT |
| 8 | "TOPIK không có Apple Sign-in hiển thị rõ" | Có icon Apple. Vấn đề là icon nhỏ, không có chữ (P7) | Ảnh chụp modal |
| 9 | "Tốc độ: HSK nhanh nhất (~2,2s)" | **Chưa so sánh được.** Phép đo HSK có thể đã có cache. Cần PageSpeed/CrUX | Lượng dữ liệu tải về chỉ 14KB, dấu hiệu của cache |
| 10 | Báo cáo web-to-app ghi "test JP trước, không test ID". Bản audit ghi "VN/ID trước" | **VN trước, JP/TW sau. ID chỉ test bằng ngân sách nội bộ đã khoá** (mục 7) | Thống nhất với quy tắc kế hoạch 2027 |
| 11 | "JLPT: bấm X không đóng được thẻ upsell" | Giữ nguyên, nhưng ghi **"cần QA xác nhận"**, vì có thể do vị trí bấm trong phiên duyệt | Chỉ thử 1 lần |
| 12 | "703M doanh thu web hoàn toàn từ traffic tự nhiên" | **"Không có quảng cáo trả tiền dẫn vào web".** Có thể có link từ social hoặc affiliate, chưa tách được | Channel GA4 không phân biệt được link affiliate |
| 13 | "Popup không hiện ở TOPIK" | TOPIK **có popup** (GA4: 4,4K user), chỉ không thấy trên `/upgrade` trong phiên duyệt | GA4 `popup_scr_view` |

---

## 10. KPI theo dõi

| KPI | JLPT (Q3) | TOPIK (Q3) | HSK (Q3) | Mục tiêu sau Đợt 3 |
|---|---:|---:|---:|---:|
| Bắt đầu thi / user web thật | ~26% | ~4,8% | ~20% | ≥ 20% ở cả 3 site |
| Paywall → màn thanh toán | 4,8% | 16,3% | 10,7% | ≥ 25% |
| Paywall → đơn (proxy) | 1,8% | 3,8% | 3,3% | ≥ 5% |
| Tỷ lệ user thấy popup | ~49% | 20% | 58% | ≤ 15% |
| `purchase` GA4/CAPI so với Power BI | 23% | 73% | 412% | 95–105% |
| Đơn được kích hoạt tự động < 5 phút | ~0% | ~0% | ~0% | ≥ 90% |
| Đơn web ở thị trường đang 0 đơn | TH 0 | **TW 0** | ngoài VN 7 / 9 tháng | TW ≥ 20 đơn/quý · HSK ngoài VN ≥ 30 đơn/quý (sau H1) |
| Event cần bổ sung | `result_view {level, score, gap_to_pass}` · `paywall_view {source}` · `checkout_start` · `purchase` gửi từ server có `client_id` và thiết bị | | | |

---

## 11. Việc cần làm để khép lại các điểm chưa kiểm chứng

1. Chạy **PageSpeed/CrUX** cho 3 trang chủ và 3 trang `/upgrade` theo IP VN/JP/TW (P14).
2. **Tạo tài khoản test** (do team tạo) để đi hết luồng: TOPIK làm bài và xem kết quả, màn thanh toán của cả 3 site, trang sau khi mua, đăng nhập xong có quay về đúng chỗ không (P3, P9).
3. Backend **tách đơn web theo thiết bị và nguồn** (utm/referrer), để biết mobile web đang bán được bao nhiêu (đính chính #1).
4. QA xác nhận J2 (nút X của thẻ upsell) và J13 (tiền tệ theo IP).
5. Pháp chế xem J11 (blog PDF sách có bản quyền) và J1 (mô phỏng giấy chứng nhận JLPT).
