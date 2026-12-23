# Web-to-App cho Migii JLPT — Đánh giá ưu/nhược và đề xuất test

> ⚠️ **Đã có bản final thay thế:** [[reports/design-reviews/2026-10-21-migii-website-bao-cao-final-jlpt-topik-hsk.md]]. Một số số liệu và nhận định trong file này đã được đính chính, xem mục 9 của bản final.

> **Ngày tạo:** 2026-10-21
> **Skill:** market-researcher
> **Phạm vi:** Migii JLPT, các thị trường JP · TW · VN · ID · US
> **Nguồn nội bộ:** [[strategy/STRATEGY_4M_2026-2028.md]], [[reports/product/2026-09-jlpt-vietnam-market-deep-dive.md]], [[data/operational/research/overall/market-research/2026-10-test-prep-global-e-mobile-asia-converted.md]], channel mix Power BI 9T/2026
> **Nguồn ngoài:** FunnelFox State of Web2app 2026, RevenueCat, Airbridge, tin về Luật cạnh tranh phần mềm di động Nhật (MSCA). Link ở cuối file.

---

> **Cập nhật 21/10/2026:** sau khi rà soát website, khuyến nghị đổi thành mô hình **web-first** (học và trả tiền trên web, gợi ý tải app sau khi mua). Thứ tự test cũng đổi thành VN/ID trước, JP sau. Ngoài ra cần sửa 4 lỗi chặn trước khi chạy Ads. Chi tiết xem [[reports/marketing/2026-10-21-jlpt-website-audit-chay-ads-web.md]].

## 0. Tóm tắt

**Kết luận: nên test, nhưng test nhỏ, có nhóm đối chứng, và bắt đầu từ JP.** Không nên coi web-to-app là kênh tăng trưởng lớn cho JLPT.

- **Web-to-app (web2app)** nghĩa là chạy quảng cáo (Meta/TikTok/Google) về **landing web có quiz onboarding**. User trả tiền trên web, sau đó tải app và đăng nhập để dùng Premium. Luồng thông thường hiện nay là quảng cáo → app store → paywall trong app.
- Lợi ích chính ở **thị trường đang trả phí qua store** (JP, TW, US): tiết kiệm 15–30% phí store, và đo được giao dịch mua bằng Pixel/CAPI, không phải dựa vào SKAN trên iOS.
- Ở **VN và ID** gần như không có lợi về phí, vì đơn chuyển khoản đã chiếm 92% (VN) và 84% (ID) doanh thu Transfer, phí 0%. Ở đây web2app chỉ có lợi nếu **funnel web chuyển đổi tốt hơn**, và điều đó chưa được chứng minh.
- **Rủi ro lớn nhất:** ARPU của JLPT thấp (~640–693K VND, khoảng $26). Airbridge khuyến cáo giữ IAP khi ARPU năm dưới ~$60, vì CR thường giảm 25–35% khi chuyển sang web. Mỗi bước thêm (thanh toán web → tải app → đăng nhập) đều làm rơi user.
- **Số Power BI 9T/2026 (mục 1.1):** dù chưa có funnel hay quảng cáo riêng, web đã mang về 703M VND (5,5% doanh thu, 991 đơn). Ở JP, TW, US, AOV trên web cao hơn trong app từ 21–40%. Đây là tín hiệu tốt cho phép test.
- **Chi phí test thấp**, vì JLPT đã có sẵn web (jlpt.migii.net), hệ thống tài khoản dùng chung cho 3 thiết bị kể cả web, trang `/upgrade` bắt đăng nhập trước khi mua, và kênh "Purchase Web" trong Power BI.

---

## 1. Hiện trạng JLPT liên quan đến web2app

| Yếu tố | Hiện trạng | Ý nghĩa với web2app |
|---|---|---|
| Channel mix 9T/2026 | 65% IAP · 31% Transfer · 4% Admob | Đã có hạ tầng bán ngoài store, chủ yếu ở VN/ID/MM |
| Transfer theo thị trường | VN 92% · ID 84% · MM 96% doanh thu là Transfer | VN/ID không tiết kiệm thêm phí khi chuyển sang web |
| Doanh thu theo thị trường (T8/2026) | JP 389M · ID 265M · TW 235M · US 132M · VN 104M | JP/TW/US chủ yếu IAP, nên đây là nơi phí store ảnh hưởng lớn nhất |
| Me/Re (T8) | JP 24,6% · TW 26,6% · US 13,9% · VN 22,9% · ID 15,7% | JP/TW có Me/Re cao, nên cần một kênh rẻ hơn |
| Web JLPT | jlpt.migii.net có trang Nâng cấp, phải đăng nhập, tài khoản dùng chung với app (gói Premium 3 thiết bị, kể cả web) | Đã có sẵn khâu "mua trên web, dùng trên app" |
| Web traffic VN | ~13,8K user/tháng (49% user VN), paywall click 0,51%. GA4 ghi $0, nhưng Power BI ghi **243 đơn web, 141,6M VND** trong 9T/2026 (xem 1.1) | GA4 không bắt được đơn web, nên **web VN thực tế có bán**. Kết luận "web VN không có conversion path" trong báo cáo VN deep dive cần sửa lại |
| Loại gói | Chủ yếu mua 1 lần (6 tháng, 1 năm, Lifetime), không phải subscription tự gia hạn | Lợi thế "web giữ chân người gia hạn tốt hơn" trong các benchmark ít áp dụng cho JLPT |

### 1.1 Purchase Web của JLPT theo quốc gia — 9T/2026 (Power BI)

> Nguồn: Power BI BusMetrics, project Migii JLPT, 01/01–30/09/2026, kéo ngày 21/10/2026. "Đã trả phí" = IAP + Purchase Mobile + Purchase Web (không gồm Admob). AOV = doanh thu ÷ số đơn. "Đơn app" là số đơn trên iOS + Android (IAP + Purchase Mobile). Số Power BI có thể được điều chỉnh sau ngày kéo.

**Tổng JLPT 9T/2026:** Total rev 12.701M VND · IAP 8.255M (65,0%) · Purchase Mobile 3.241M (25,5%) · **Purchase Web 703M (5,5%)** · Admob 502M (4,0%). Web có **991 đơn**, trung bình khoảng 78M VND và 110 đơn mỗi tháng.

| Quốc gia | Purchase Web | Đơn web | AOV web | AOV app | % IAP / đã trả phí | % Purchase Mobile | % Web |
|---|---:|---:|---:|---:|---:|---:|---:|
| 🇮🇩 Indonesia | 145,4M | 349 | 417K | 424K | 14,9% | 76,5% | 8,5% |
| 🇻🇳 Vietnam | 141,6M | 243 | 583K | 765K | 7,5% | 78,5% | 14,0% |
| 🇺🇸 United States | 100,6M | 84 | **1.197K** | 863K | 82,1% | 6,5% | 11,4% |
| 🇯🇵 Japan | 100,0M | 110 | **909K** | 750K | 71,1% | 25,7% | 3,3% |
| 🇹🇼 Taiwan | 21,2M | 22 | **962K** | 685K | **97,0%** | 1,9% | 1,1% |
| 🇨🇳 China | 18,4M | 17 | 1.083K | 750K | 49,6% | 38,6% | 11,9% |
| 🇷🇺 Russia | 17,5M | — | — | — | — | — | — |
| 🇭🇰 Hong Kong | 14,4M | 17 | 846K | 804K | 97,7% | 0,0% | 2,3% |
| 🇬🇧 United Kingdom | 14,4M | 12 | 1.196K | 702K | 92,2% | 0,0% | 7,8% |
| Các nước còn lại | ~130M | — | — | — | — | — | — |
| 🇹🇭 Thailand | 0 | 0 | — | 680K | 100% | 0% | 0% |

Diễn biến theo tháng (doanh thu web, số đơn): T1 72,1M (76) · T2 50,1M (58) · T3 80,1M (88) · T4 76,9M (97) · T5 51,7M (69) · **T6 126,4M (259)** · T7 91,5M (138) · T8 69,5M (105) · T9 85,0M (101). T6 tăng vọt là mùa thi JLPT tháng 7.

**Nhận định:**
1. **Web đã tự bán được dù chưa có funnel hay quảng cáo riêng:** 5,5% doanh thu, gần 1.000 đơn trong 9 tháng. Đây là baseline tự nhiên để so khi chạy test.
2. **Ở JP, TW, US, khách mua trên web trả nhiều hơn khách trong app:** AOV web cao hơn AOV app lần lượt +21% (JP), +40% (TW), +39% (US). Khách web chọn gói dài hơn. Điều này giảm bớt rủi ro "ARPU thấp" ở mục 3. Lưu ý đây là khách tự tìm đến web, có thể có ý định mua cao hơn khách đến từ quảng cáo.
3. **Ở VN và ID, AOV web không cao hơn app** (ID ngang, VN thấp hơn 24%). Ở hai thị trường này, web chỉ là một kênh chuyển khoản khác, không đem lại giá trị đơn cao hơn.
4. **TW là nơi có nhiều dư địa nhất về phí:** 97% doanh thu đã trả phí đi qua IAP, web chỉ 1,1%.
5. **JP đã có 25,7% doanh thu là Purchase Mobile** (thanh toán ngoài store ngay trong app). Nghĩa là eUp có thể đã có cổng thanh toán nội địa cho JP. ⚠️ Cần xác nhận đây là phương thức gì, và sau khi luật MSCA có hiệu lực (12/2025) thì luồng này có bị Apple/Google thu phí hay không.
6. **TH không có đơn web nào**, 100% đi qua IAP.

---

## 2. Ưu điểm

| # | Ưu điểm | Mức áp dụng cho JLPT |
|---|---|---|
| 1 | **Tiết kiệm phí store**: phí cổng thanh toán web ~3–5%, so với phí store 15% (Small Business Program) hoặc 30%. Quảng cáo ngoài app dẫn thẳng ra web thì không chịu phí link-out của Apple | 🟢 Cao ở JP/TW/US. 🔴 Gần 0 ở VN/ID |
| 2 | **Đo lường tốt hơn trên iOS**: sự kiện mua xảy ra trên web, nên Meta tối ưu được theo Purchase thật qua Pixel/CAPI, không bị giới hạn bởi ATT/SKAN | 🟢 Cao. iOS là kênh chính ở JP và chiếm 52% doanh thu toàn dòng |
| 3 | **Onboarding dài hơn trước khi trả tiền**: quiz chọn trình độ N5–N1, ngày thi, mục tiêu, rồi hiện paywall cá nhân hoá ("lộ trình đỗ N3 trong 90 ngày"). Luồng này khớp với Onboarding Fix ở Trục 0 | 🟢 Trung bình–cao. Người thi JLPT có mục tiêu và deadline rõ |
| 4 | **Tự do giá và khuyến mãi**: không phải qua duyệt giá của store, A/B test giá nhanh, bán gói combo/bundle (Japan Track năm 2027), thêm phương thức địa phương (PayPay, Konbini, LINE Pay, JKOPay) | 🟢 Trung bình. Hữu ích cho Bundle Track của Trục 2 |
| 5 | **Thu tiền trước**: tiền về sớm, có email/first-party data để remarketing | 🟡 Trung bình |
| 6 | **Tận dụng tài sản sẵn có**: web, tài khoản, kênh Purchase Web đều đã có, nên chi phí dev ban đầu thấp | 🟢 Cao |

## 3. Nhược điểm và rủi ro

| # | Nhược điểm / rủi ro | Mức độ | Giảm thiểu |
|---|---|---|---|
| 1 | **CR web thường thấp hơn IAP.** Theo test của RevenueCat, web chỉ mang về $0,93 cho mỗi $1 qua IAP, kể cả sau khi đã trừ phí store. Con số "CR gấp 2x" của FunnelFox là số liệu của vendor | 🔴 Cao | Đo bằng ROAS ròng (sau phí) và chia nhóm đối chứng. Không đánh giá chỉ bằng CR |
| 2 | **ARPU thấp (~$26)**, nên khoản tiết kiệm phí mỗi đơn chỉ khoảng $3–8, trong khi CR chỉ cần giảm nhẹ là mất hết phần đó | 🟠 Trung bình (đã hạ từ 🔴) | Power BI cho thấy AOV web ở JP/TW/US đã cao hơn app 21–40% (mục 1.1). Đẩy gói 1 năm/Lifetime làm mặc định trên web |
| 3 | **Rơi user sau khi mua**: đã trả tiền nhưng không tải app/không đăng nhập, dẫn đến refund, chargeback và review xấu | 🟠 Trung bình | Magic link hoặc deep link đăng nhập sẵn, email và SMS hướng dẫn. KPI kích hoạt ≥ 80% trong 48h |
| 4 | **Cổng thanh toán**: Stripe không hỗ trợ pháp nhân VN. Tuy vậy, web hiện đã nhận đơn từ US, UK, FR, DE, SG (mục 1.1), nên đã có cổng nhận thẻ quốc tế. Còn thiếu phương thức địa phương ở TW (LINE Pay, JKOPay) và cần kiểm tra JP (PayPay, Konbini) | 🟡 Thấp–TB | Xác nhận cổng đang dùng cho Purchase Web và Purchase Mobile JP, rồi bổ sung phương thức còn thiếu |
| 5 | **Thuế**: khi bán qua store, Apple/Google kê khai thuế thay. Bán trực tiếp thì eUp phải tự xử lý thuế tiêu dùng Nhật (JCT) cho dịch vụ số của nhà cung cấp nước ngoài (bắt buộc đăng ký khi doanh thu > 10M JPY/năm) và VAT dịch vụ số ở Đài Loan | 🟠 Trung bình | Hỏi Kế toán/Pháp chế trước khi scale. Mức test nhỏ vẫn dưới ngưỡng |
| 6 | **Chính sách store**: Apple (3.1.3b) và Google cho phép app mở khoá nội dung đã mua trên web, miễn app vẫn có IAP. App **không được** quảng bá giá web từ bên trong app, trừ khi theo luật riêng ở US/JP (link-out ở JP vẫn bị thu ~15% trong 7 ngày) | 🟡 Thấp | Chỉ dẫn user ra web từ quảng cáo bên ngoài, không dẫn từ trong app |
| 7 | **Ăn mất doanh thu của luồng khác**: user vốn sẽ cài app và mua IAP lại mua qua web, nên phần tăng thực tế nhỏ hơn số đơn web nhìn thấy | 🟠 Trung bình | Chia tập theo geo hoặc campaign, so tổng doanh thu cả hai nhánh |
| 8 | **Tracking đang yếu**: BQ không bắt được đơn chuyển khoản và phần lớn đơn IAP Android, GA4 ghi web $0 | 🟠 Trung bình | Bắt buộc có event `purchase_success` server-side, kèm `channel` và `utm`, trước khi test |
| 9 | **Retention**: user mua trên web chưa trải nghiệm app, nên D1/D7 có thể thấp hơn, đi ngược mục tiêu Trục 0 | 🟡 Thấp–TB | Theo dõi D7 và DAU/MAU của nhóm web so với nhóm app |

---

## 4. Thị trường nào nên test?

| Thị trường | Có lợi về phí | Đo lường iOS | Thanh toán | Rủi ro | Ưu tiên |
|---|---|---|---|---|---|
| **JP** | 🟢 IAP 71% doanh thu đã trả phí, quy mô IAP lớn nhất (2.183M/9T) | 🟢 iOS chiếm đa số | 🟢 Đã có Purchase Mobile 25,7% và web 110 đơn; AOV web +21% | Thuế JCT; phí MSCA nếu dẫn từ trong app | **1 — test chính** |
| **TW** | 🟢 IAP 97%, nhiều dư địa nhất | 🟢 | 🟠 Luồng bank đang không phù hợp với user TW (xem [[reports/analysis/2026-10-08-topik-taiwan-payment-check.md]]). Web chỉ 22 đơn, AOV +40% | Cổng địa phương | 2 — sau JP, nâng lên ngang JP nếu bổ sung được LINE Pay/JKOPay |
| **VN** | 🔴 Đã là Transfer | 🟡 | 🟢 QR/chuyển khoản có sẵn | Thấp | **0 — chạy trước, để thử luồng funnel** |
| **ID** | 🔴 Đã là Transfer | 🟡 | 🟢 | Kế hoạch 2027 khoá Ads ID ở mức 2026 | Không test |
| **US** | 🟢 | 🟢 | 🟢 Thẻ/PayPal | Đang chủ động cắt ME | Tuỳ chọn |

---

## 5. Đề xuất phương án test

### Giai đoạn 0 — Sửa funnel web tại VN (2–3 tuần, gần như không tốn Ads)

**Mục tiêu:** dựng xong và thử toàn bộ luồng quiz → paywall → thanh toán → đăng nhập app, trên phần traffic web sẵn có (~13,8K user/tháng). Giai đoạn này cũng giải quyết đề xuất #4 trong báo cáo VN deep dive.

1. Event server-side `purchase_success {channel: iap|transfer|web, utm_*, user_id}` đẩy vào BQ. **Đây là điều kiện bắt buộc**, không có thì không làm các bước sau.
2. Landing `jlpt.migii.net/start`: quiz 5–7 câu (trình độ, ngày thi, thời gian học mỗi ngày), mini-test 5 câu để chấm trình độ, paywall cá nhân hoá với gói 1 năm làm mặc định, thanh toán QR/chuyển khoản như hiện tại.
3. Sau khi trả tiền: hiện màn "Tải app" với deep link đăng nhập sẵn, và gửi email.
4. **Đạt nếu:** web paywall CR > 0,3%, tỷ lệ kích hoạt app trong 48h ≥ 80%, không có lỗi cấp quyền Premium.

### Giai đoạn 1 — Test A/B có quảng cáo tại JP (6 tuần, sau khi Giai đoạn 0 đạt)

| Hạng mục | Thiết kế |
|---|---|
| Kênh | Meta Ads (iOS + Android), tệp rộng + tệp nóng, theo đúng quy tắc 2027 (không thêm Ads reach) |
| Nhóm A (đối chứng) | Campaign App Install/App Event như hiện tại |
| Nhóm B (web2app) | Campaign Website Conversion, tối ưu theo Purchase (Pixel + CAPI) → landing quiz → thanh toán web (thẻ/Apple Pay/PayPay/Konbini) → deep link vào app |
| Ngân sách | **Lấy từ ngân sách Ads JP JLPT hiện có, không cộng thêm**: ~10–15% ngân sách Meta JP, chia đều cho A và B. Mức Me/Re JP 24,6% hiện tại tương đương ~96M VND/tháng ME. Cách lấy ngân sách này khớp với quy tắc 2027 "không bù doanh thu bằng thêm Ads" |
| Creative | Cùng bộ creative cho A và B. Chỉ khác điểm đến (store hay web) |
| Cỡ mẫu | Mỗi nhánh tối thiểu ~100 đơn trả phí trước khi kết luận. Nếu sau 6 tuần chưa đủ thì kéo dài thêm, không kết luận sớm |
| Giá | Giai đoạn đầu giữ giá web bằng giá store, để chỉ so sánh luồng funnel. Test giá thấp hơn (−10–15%) ở vòng sau |

**KPI và ngưỡng quyết định**

| KPI | Cách tính | Ngưỡng scale |
|---|---|---|
| **ROAS ròng D7 / D30** (KPI chính) | (Doanh thu − phí store/cổng − refund) ÷ chi phí Ads | B ≥ A × 1,10 |
| Chi phí mỗi đơn (CPA payer) | Chi phí ÷ số đơn | B ≤ A × 1,15 |
| Tỷ lệ kích hoạt | Đơn web có đăng nhập app trong 48h ÷ đơn web | ≥ 80% |
| Refund + chargeback | | ≤ 3% |
| D7 retention của người mua | | B ≥ A × 0,9 |
| Phần tăng thực tế | Tổng doanh thu (A+B) so với kỳ trước, cùng mức chi | Không giảm |

**Ngưỡng hoà vốn để tham khảo:** web có lời khi `CR_web ÷ CR_IAP ≥ (1 − phí store) ÷ (1 − phí web)`.
- Phí store 15%, phí web 4%: CR web được thấp hơn IAP tối đa **~11%**.
- Phí store 30%, phí web 4%: CR web được thấp hơn IAP tối đa **~27%**.

→ Cần xác nhận eUp đang chịu phí store 15% hay 30% (tính theo tổng doanh thu tài khoản developer, không tính riêng từng app).

**Quyết định sau 6 tuần**
- **Scale** (đạt cả ROAS ròng lẫn tỷ lệ kích hoạt): tăng tỷ trọng web lên 30–50% ngân sách Meta JP, sau đó nhân rộng sang TW, và test giá/bundle trên web.
- **Giữ ở mức nhỏ** (ROAS ngang nhau): giữ web2app làm kênh phụ cho remarketing và khuyến mãi theo mùa thi (T5–T6, T10–T11).
- **Dừng** (ROAS kém hơn ≥ 10%, hoặc kích hoạt < 70%): dừng hẳn, chỉ giữ phần sửa funnel web tại VN.

### Lịch dự kiến

| Thời gian | Việc | Owner |
|---|---|---|
| T11/2026 tuần 1–2 | Event server-side, xác nhận cổng thanh toán JP, hỏi kế toán về JCT, xác nhận mức phí store | Tech + Finance |
| T11/2026 tuần 2–4 | Giai đoạn 0 tại VN | Product + Tech |
| T12/2026 – giữa T1/2027 | Giai đoạn 1 tại JP. Lưu ý: tránh trùng đợt cao điểm sau thi JLPT T12 để dữ liệu ít nhiễu | Marketing JP |
| Cuối T1/2027 | Đọc kết quả, quyết định scale/giữ/dừng, đưa vào kế hoạch Q1–Q2/2027 | BO + Marketing |

---

## 6. Đối chiếu với chiến lược

| Điểm | Đánh giá |
|---|---|
| STRATEGY_4M | Không có mục nào về web2app, cũng không mâu thuẫn. Phù hợp với hướng "JLPT Cash Cow — Protect margin": tiết kiệm phí store giúp giữ margin |
| Trục 0 (Retention) | ⚠️ Cần theo dõi D7 của nhóm web. Quiz onboarding có thể tái sử dụng cho mục Onboarding Fix |
| Kế hoạch 2027 | ✅ Ngân sách test lấy từ Ads JP JLPT sẵn có, không thêm. ⚠️ Không test ở ID, vì Ads ID đã bị khoá ở mức 2026 |
| Marketing budget 8.2 | Không thay đổi tỷ trọng giữa các thị trường |

---

## 7. Dữ liệu cần bổ sung trước khi chạy

1. ~~Power BI: tách "Purchase Web" của JLPT theo quốc gia trong 9T/2026~~ → **đã xong, xem mục 1.1.** Còn thiếu: Purchase Web hiện đang đến từ nguồn traffic nào (SEO, link từ app, social, affiliate), để tách baseline tự nhiên ra khỏi kết quả test.
2. Xác nhận "Purchase Mobile" ở JP (25,7%) là phương thức gì, và có bị tính phí theo MSCA không.
3. CR và CPA payer hiện tại của campaign Meta JP JLPT, để làm baseline cho nhóm A.
3. Mức phí store thực tế (15% hay 30%) trên báo cáo tài chính App Store/Play.
4. Cổng thanh toán web đang dùng, và các phương thức đang hỗ trợ cho user ở JP.

---

## Nguồn

- FunnelFox — [State of Web2app 2026](https://funnelfox.com/state-of-web2app-2026)
- Airbridge — [Does web-to-app improve profitability](https://www.airbridge.io/en/blog/does-web-to-app-improve-profitability), [When to try web to app](https://www.airbridge.io/en/blog/when-to-try-web-to-app)
- Data Analysis Journal — [2026 benchmarks](https://dataanalysis.substack.com/p/2026-benchmarks-more-apps-less-quality)
- RocketShip HQ — [web-to-app economics](https://www.rocketshiphq.com/?p=5518)
- Nippon.com — [Japan fully enforces law to regulate major IT firms](https://www.nippon.com/en/news/yjj2025121800904)
- Automaton — [Apple's Japan-specific fees](https://automaton-media.com/en/news/new-japanese-law-meant-to-ensure-fair-competition-for-mobile-game-developers-neutralized-by-apples-new-japan-specific-fees/)
- Neonpay — [Japan's MSCA: what changed](https://www.neonpay.com/blog/japans-mobile-software-competition-act-what-changed-for-mobile-game-developers)
- Paddle — [Fix That Funnel: Duolingo](https://www.paddle.com/studios/shows/fix-that-funnel/duolingo)
- jlpt.migii.net/vi/upgrade (truy cập 21/10/2026)
