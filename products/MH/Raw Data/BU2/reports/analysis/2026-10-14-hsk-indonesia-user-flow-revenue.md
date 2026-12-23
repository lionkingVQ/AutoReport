# Migii HSK: user Indonesia vào nhiều nhưng doanh thu không tăng

**Ngày:** 2026-10-14 (bản 4, đi sâu theo góp ý: QR không phải nguyên nhân vì JLPT Indonesia cũng không có QR)
**Kỳ phân tích:** 14/09 → 13/10/2026. BQ JLPT chỉ có tới 09/10.
**Câu hỏi:** Luồng user Indonesia (ID) của Migii HSK rơi ở bước nào, họ dùng từng tính năng bao lâu, và vì sao user vào nhiều mà doanh thu không tăng?
**Chuẩn so sánh:** **Migii JLPT ở Indonesia**. Cùng thị trường, cùng luồng chuyển khoản Mandiri, không có QR, thu khoảng 50tr/tuần. Tham chiếu thêm: HSK VN.
**Nguồn dữ liệu:**
- BigQuery HSK `migii-hsk.analytics_283900292` và JLPT `mytest-1cbde.analytics_217236032`
- Power BI theo weekly [[2026-W41-migii-hsk]], [[2026-W41-migii-jlpt]]
- Thị phần: [[2026-10-10-migii-hsk-thi-phan-9T-2026]], [[2026-10-07-migii-jlpt-thi-phan-9T-2026]]
- `data/raw/purchase-history-2024-06_2026-10.xlsx` (tới 05/10)
- Code app `migii_hsk_flutter` (`origin/develop`, v2.3.52)

**Tác giả:** BO (thangnd)

---

## 1. Tóm tắt

**Đính chính bản trước:** bản trước kết luận nguyên nhân chính là "không có QR" và "nhóm tiếng Indonesia 0 người mua". Cả hai không đứng vững:
- JLPT ID cũng không có QR nhưng vẫn thu khoảng 50tr/tuần.
- BigQuery gần như không ghi nhận đơn chuyển khoản ở ID, ở cả hai app. JLPT ID thu khoảng 200tr/tháng nhưng BQ chỉ thấy khoảng 50 người mua.
- Backend HSK cho thấy user dùng app tiếng Indonesia có mua: T7 2 đơn, T8 3 đơn, T9 0 đơn.

**Kết luận mới: user HSK ID hành xử gần như giống hệt user JLPT ID ở mọi bước đo được.** Doanh thu không tăng theo user vì ba lý do:

1. **Quy mô quá nhỏ so với giá trị mỗi user.**
   - Mỗi user mới ở ID mang về khoảng 1.800–3.500đ doanh thu/tháng. Một đơn khoảng 600k.
   - Thêm vài trăm user chỉ tương đương 1–2 đơn. Mức này chìm trong dao động ±3 đơn/tháng của một thị trường chỉ có khoảng 10 đơn/tháng.
   - JLPT ID có khoảng **19 lần** số user active và chiếm 76% download ngách. HSK ID chiếm 3,5%.
2. **Thị trường HSK ở ID nhỏ.** Khoảng 30.000 thí sinh/năm. Toàn bộ app luyện thi HSK ở ID chỉ thu $22,2K trên store trong 9 tháng. JLPT ID có 63.600 người đăng ký JLPT, cộng thêm JFT.
3. **Doanh thu mỗi user active của HSK ID bằng khoảng 1/2 JLPT ID.** Phần chênh nằm ở **bước cuối, sau khi đã chọn cách thanh toán**. JLPT có 3 thứ giúp chốt đơn mà HSK không có:
   - Nút hỗ trợ WhatsApp/email bấm được: 24% user chuyển khoản có dùng.
   - Ô voucher kèm mã affiliate/KOC: 42% thử mã, 10% áp mã thành công.
   - Video KOC trên paywall.

   HSK thì không có kênh hỗ trợ, không có mã cho ID, và nút email ở bước gửi hoá đơn không bấm được.

**Luồng rơi ở đâu** (user mới Android, 7 ngày):
- Rơi lớn nhất nằm ở các bước **chung cho mọi thị trường**: học thử → hoàn thành bài (−60%), thấy Premium → vào màn thanh toán (−77%), vào màn thanh toán → chọn cách trả (−85%). JLPT ID rơi y hệt.
- Riêng HSK (cả VN lẫn ID) mất thêm khoảng **8 điểm % user ở onboarding** so với JLPT. Nguyên nhân: splash mất trung vị khoảng 6 giây (JLPT dưới 1 giây), và 70% user mới bị đưa qua màn đăng nhập (JLPT 15%).

**Thời gian dùng:** user ID tiếng Indonesia dùng HSK 5,2 phút/tháng, JLPT ID 5,7 phút, HSK VN 9,6 phút. Thời gian của họ đổ vào **Từ vựng (23%)**, onboarding/đăng nhập (14%), Home, Nghe, Thi thử, Đọc. Họ dành cho Giải thích đáp án 1,8 phút/người, VN 8,1 phút.

---

## 2. HSK ID so với JLPT ID: hành vi gần như giống nhau

### 2.1 User mới 7 ngày (Android, cài 14/09–06/10)

| Bước | HSK ID tiếng Indonesia | JLPT ID tiếng Indonesia | HSK VN |
|---|---|---|---|
| Cohort | 419 | 8.808 | 8.266 |
| Có học thử | 59,9% | 59,0% | 62,2% |
| Hoàn thành ≥ 1 bài (nộp bài/xem kết quả) | **24,1%** | 16,9% | 22,7% |
| Quay lại D1 | 15,8% | 16,0% | 19,6% |
| Quay lại ngày 2–7 | **22,2%** | 16,3% | 26,8% |
| Thấy màn Premium | 26,7% | 25,3% | 29,2% |
| Vào màn thanh toán | 6,21% | 6,06% | 5,13% |
| Bấm chọn cách thanh toán | **0,95%** | **0,95%** | 1,43% |
| Gỡ app trong 7 ngày | 23,6% | 29,0% | 34,6% |
| Phút dùng trong 7 ngày (trung vị / trung bình) | 1,8 / 5,4 | 1,0 / 4,6 | 2,5 / 7,7 |

*Lưu ý: định nghĩa "học thử" và "hoàn thành" dùng event tương đương của mỗi app nên chỉ so được gần đúng. Các bước Premium và thanh toán dùng event cùng tên.*

### 2.2 Giữ chân dài hạn (Android, cài 19/08–08/09)

| | HSK ID tiếng Indonesia | JLPT ID tiếng Indonesia | HSK VN |
|---|---|---|---|
| Cohort | 2.229 | 9.006 | 9.043 |
| D1 | 13,7% | 15,7% | 17,6% |
| Ngày 7–13 | 12,3% | 7,7% | 16,2% |
| Ngày 14–20 | 7,6% | 9,4% | 10,9% |
| Ngày 21–30 | **7,9%** | **8,1%** | 11,1% |

### 2.3 Mức dùng trong tháng (Android, user có `user_engagement`, 14/09–09/10)

| | HSK ID tiếng Indonesia | JLPT ID tiếng Indonesia | HSK ID máy tiếng Anh | HSK VN |
|---|---|---|---|---|
| User active | 1.034 | 25.382 | 484 | 18.749 |
| Phút/user | 5,2 | 5,7 | 7,0 | 9,6 |
| Ngày dùng/user | 1,42 | 1,46 | 1,66 | 1,71 |

**Đọc:** từ khi cài tới lúc bấm chọn cách thanh toán, user HSK ID **không kém JLPT ID**. Có bước còn tốt hơn: tỷ lệ hoàn thành bài, quay lại ngày 2–7 và tỷ lệ gỡ app. So với HSK VN thì ID kém hơn một chút về giữ chân và thời gian dùng.

---

## 3. Bản đồ rơi của luồng HSK ID

### 3.1 Onboarding, 24 giờ đầu (Android, cài 14/09–12/10)

| Bước | HSK ID tiếng Indonesia (993) | HSK VN (10.385) | JLPT ID tiếng Indonesia (10.253) |
|---|---|---|---|
| Splash | 86,2% | 88,9% | không có màn splash riêng |
| Màn chọn ngôn ngữ (màn đầu tiên) | **82,5%** | 84,1% | **94,4%** |
| Thời gian tới màn đầu tiên (trung vị) | **6,2 giây** | 5,6 giây | **0,9 giây** |
| Bấm bắt đầu | 80,2% | 80,4% | 83,1% |
| Đặt giờ nhắc học | 66,2% | 63,1% | — |
| Thấy màn đăng nhập | **69,6%** | 66,3% | **14,9%** |
| … chọn đăng nhập Google / bỏ qua | 60,6% / 26,3% | 55,0% / 29,5% | — |
| Chọn level | 75,0% | 76,1% | 84,8% (thấy màn) |
| Vào Home | **75,9%** | 76,6% | **84,0%** |
| Thời gian tới Home (trung vị) | 61 giây | 52 giây | 49 giây |
| Gỡ app trong 24 giờ | 24,5% | 24,4% | 22,3% |
| `app_exception` | 0,1% | 0,2% | 0,1% |

- **HSK mất 8 điểm % user mới trước khi vào Home so với JLPT** (76% so với 84%). Phần lớn mất ở ngay đầu: 16–18% user cài app nhưng không bao giờ tới được màn đầu tiên.
- Splash HSK mất khoảng 6 giây. Thiết bị của nhóm này rẻ: 58% là Infinix, Vivo, OPPO, Realme, Tecno, itel.
- Đây là vấn đề của **cả app HSK**, VN cũng bị. Không riêng ID.

### 3.2 Toàn luồng 7 ngày: tỷ lệ còn lại sau mỗi bước

| Bước | HSK ID tiếng Indonesia | Mất so với bước trước | JLPT ID tiếng Indonesia | Mất so với bước trước |
|---|---|---|---|---|
| Cài app | 100% | | 100% | |
| Vào Home | 74,0% | −26% | 85,2% | −15% |
| Học thử | 59,9% | −19% | 59,0% | −31% |
| Hoàn thành bài | 24,1% | **−60%** | 16,9% | −71% |
| Thấy Premium | 26,7% | | 25,3% | |
| Vào màn thanh toán | 6,2% | **−77%** | 6,1% | −76% |
| Bấm chọn cách trả | 0,95% | **−85%** | 0,95% | −84% |
| Đơn (ước tính từ doanh thu) | ~0,4% user active/tháng | | ~0,8–1,2% user active/tháng | |

**Ba điểm rơi lớn nhất, giống nhau ở cả hai app:**
1. **Học thử → hoàn thành bài (−60%).** Mở bài nhưng không làm xong.
2. **Thấy Premium → vào màn thanh toán (−77%).** Phần lớn vào Premium từ tab (tò mò xem), không phải vì bị khoá nội dung. Ở HSK chỉ 5,7% user mới gặp màn khoá, JLPT 16,4%.
3. **Màn thanh toán → chọn cách trả (−85%).** Xem giá rồi thoát, trung vị 9 giây.

---

## 4. Thời gian dùng từng tính năng (14/09–13/10, Android + iOS)

Cách tính:
- App Flutter không ghi tên màn hình (`firebase_screen` = `MainActivity`/`FlutterViewController`), nên thời gian được ước tính bằng **khoảng cách tới event kế tiếp trong cùng phiên**, giới hạn 180 giây, rồi gán cho tính năng của event đó.
- Bỏ event nền (notification, `user_engagement`, `screen_view`) và event bắn khi mở tab (`theory_*_scr_view`).
- Event cuối của mỗi phiên không tính được thời gian, nên số thực tế có thể cao hơn.

| Tính năng | ID tiếng Indonesia (1.203 user): % thời gian · phút/người dùng | ID máy tiếng Anh (762) | VN (42.750) |
|---|---|---|---|
| **Từ vựng** | **23,0% · 4,0** | 20,8% · 4,5 | 24,7% · 8,0 |
| Onboarding / đăng nhập | **13,7% · 1,3** | 11,6% · 1,4 | 5,3% · 1,2 |
| Màn Home | 11,0% · 0,8 | 16,9% · 1,7 | 11,8% · 1,5 |
| Luyện nghe | 9,2% · 1,8 | 7,3% · 2,0 | 5,9% · 2,2 |
| Thi thử | 8,2% · 1,6 | 8,5% · 2,7 | 11,1% · 3,5 |
| Luyện đọc | 8,0% · 2,2 | 6,4% · 2,5 | 5,0% · 2,8 |
| Paywall / popup bán hàng | 5,6% · 0,7 | 7,6% · 1,0 | 5,7% · 1,0 |
| Giải thích đáp án | 2,9% · **1,8** | 3,3% · 2,8 | 8,0% · **8,1** |
| Tải dữ liệu | 2,3% · 0,4 | 1,4% · 0,3 | 0,7% · 0,2 |
| Đề dự đoán | 2,0% · 0,3 | 0,4% · 0,4 | 0,7% · 0,4 |
| Lộ trình | 2,0% · 0,7 | 1,4% · 0,8 | 3,5% · 2,1 |
| Hán tự | 1,9% · 1,8 | 1,9% · 1,7 | 2,2% · 2,6 |
| HSKK | 1,5% · 2,5 | 2,5% · 4,6 | 2,6% · 4,4 |
| Khu Beginner | 1,3% · 0,3 | 0,9% · 0,2 | 0,4% · 0,2 |
| Ngữ pháp | 1,2% · 0,8 | 1,9% · 1,5 | 1,7% · 1,7 |
| Thi online | 1,1% · 1,7 | 1,7% · 1,3 | 1,2% · 1,9 |
| Đấu trường | 0 | 0 | 1,5% · 2,3 |
| Tổng thời gian ước tính / user / tháng | **~6,4 phút** | ~9,5 phút | ~11,5 phút |

Đọc bảng:

1. **Từ vựng là nơi user ID dành nhiều thời gian nhất.** Nhưng mỗi người chỉ dùng 4 phút/tháng, bằng một nửa VN.
2. **14% thời gian của user ID tiếng Indonesia nằm ở onboarding và đăng nhập**, gấp 2,6 lần VN. Với một user chỉ dùng 6 phút/tháng, gần 1 phút là ở màn chọn ngôn ngữ, nhắc học, đăng nhập và chọn level.
3. **Họ dùng ít tính năng ăn tiền nhất.** Giải thích đáp án là chỗ VN dùng sâu nhất (8,1 phút/người), ID chỉ 1,8 phút. Thi thử: 1,6 phút so với 3,5 phút.
4. Độ phủ theo user và tỷ lệ quay lại theo tính năng xem ở phụ lục A.

---

## 5. Bước cuối: sau khi chọn cách thanh toán

BigQuery không đo được đơn chuyển khoản ở ID cho cả hai app, vì kích hoạt làm tay. Vì vậy so bằng hành vi trong bước cuối và bằng doanh thu.

| User đã mở chuyển khoản (14/09–09/10 JLPT, 14/09–13/10 HSK) | HSK ID | JLPT ID |
|---|---|---|
| Số user | 33 | 414 |
| Bấm **hỗ trợ** (WhatsApp/email) | **0%**. Không có nút hoạt động; nút "email migii" không bấm được | **24%** (`payment_popup_support_click` Kind=email, `premium_support_click` Kind=whats_app) |
| Thử mã voucher | 18% | **42%** |
| Áp **mã affiliate** thành công | **0** (HSK ID không có affiliate) | **10%** (`affiliate_apply_success`) |
| Copy số tài khoản / nội dung | 30% | ~0% (JLPT có luồng xác nhận riêng: `purchased_trasfer`) |
| Người mua ghi được trên BQ | 4 (12%) | 56 (13,5%) |
| Video KOC trên paywall | Không có | 133 user bấm xem (`premium_video_KOC_click`) |

| Doanh thu trên mỗi user | HSK ID | JLPT ID |
|---|---|---|
| Doanh thu khoảng 4 tuần | ~6,5tr (W38–W41) | ~200tr (khoảng 50tr/tuần) |
| User active app trong tháng | 2.635 | 38.547 |
| **Doanh thu / user active / tháng** | **~2.500đ** | **~5.000đ** |
| Đơn ước tính / tháng | ~10 (ARPPU ~600k) | ~300–480 (đơn 2026e: 5.724/năm) |
| Thị phần download ngách ở ID | **3,5%** | **76,2%** |

**Đọc:**
- Tới lúc chọn cách thanh toán, hai app như nhau. Sau đó JLPT chốt được đơn tốt hơn khoảng 2 lần.
- JLPT có nhiều "người đẩy" ở bước cuối: hỗ trợ trực tiếp để xác nhận chuyển khoản, mã affiliate/KOC tạo lý do mua ngay, video KOC tạo niềm tin.
- HSK ID ở bước cuối chỉ có một số tài khoản cá nhân, và hướng dẫn "gửi hoá đơn qua email" mà không có email.

---

## 6. Vì sao user vào nhiều mà doanh thu không tăng: phép tính

| | HSK ID | JLPT ID |
|---|---|---|
| Thí sinh / năm | ~30.000 (HSK) | 63.646 (JLPT), chưa kể JFT/SSW |
| Doanh thu store toàn ngách app luyện thi ở ID, 9T/2026 | $22,2K (tất cả đối thủ) | đối thủ $0,05/download, Migii $0,22/download |
| User mới app / tháng | ~1.800 | ~13.500 (26 ngày) |
| CPI Android | 2.909đ (đợt 04–10/10) | 923đ |
| Doanh thu / user mới | ~1.800–3.500đ/tháng (T8: 6,07tr / 3.453 user; T9: 5,65tr / 1.604 user) | ~5.500đ ($0,22/download) |

- **Một đơn HSK khoảng 600k, bằng doanh thu của 170–330 user mới.** Đợt Ads 04–13/10 kéo về 575 user. Kỳ vọng tốt nhất là 1–3 đơn, và các đơn này đến rải rác trong nhiều tuần. Trong khi đó tháng nào ID cũng dao động ±3 đơn. Vì vậy doanh thu "không tăng" là điều dự đoán được ở quy mô này, không phải bằng chứng luồng bị gãy.
- **Ads cài app ở ID đang lỗ.** CPI 2.909đ, cao hơn doanh thu trên mỗi user mới. JLPT ID có lãi nhờ CPI 923đ, doanh thu/download $0,22 và thị phần 76%.
- Muốn HSK ID đạt 30–40tr/tháng (mục tiêu 2027 trong [[2026-10-09-hsk-topik-growth-drivers-2027]]) với doanh thu/user như hiện nay thì cần khoảng **12.000–16.000 user active/tháng, gấp 5–6 lần hiện tại**, hoặc nâng doanh thu/user lên mức JLPT.

---

## 7. Điểm chặn trong code (v2.3.52) xếp lại theo mức ảnh hưởng

| # | Vấn đề | Bằng chứng | Ảnh hưởng |
|---|---|---|---|
| 1 | 🔴 Bước gửi hoá đơn chuyển khoản không có địa chỉ email: nút là `Container`, không có `onTap`. Không có WhatsApp/chat. JLPT có cả email lẫn WhatsApp | `banking_transfer_bottom_sheet.dart:917-930` | Người đã quyết định chuyển khoản không có ai để xác nhận |
| 2 | 🔴 Splash khoảng 6 giây trước màn đầu tiên. 16–18% user cài app không bao giờ tới màn đầu tiên (JLPT 6%). JLPT dưới 1 giây | BQ: `splash_scr_view` → `lfo_scr_view` | Mất khoảng 8 điểm % user mới so với JLPT (cả VN và ID) |
| 3 | 🟡 70% user mới gặp màn đăng nhập trong onboarding (JLPT 15%). Thanh toán cũng bắt đăng nhập | `onboarding_page.dart`, `payment_page.dart:292-300` | 14% thời gian của user ID nằm ở onboarding/đăng nhập |
| 4 | 🟡 Không có mã affiliate/KOC cho ID. Ô voucher có, nhưng 18% user chuyển khoản thử mã đều không có mã để nhập | Event `premium_payment_code_click` | Thiếu lý do mua ngay |
| 5 | 🟡 Chuyển khoản là lựa chọn mặc định với IDR. Tài khoản Mandiri đứng tên cá nhân, dùng chung với JLPT/TOPIK | `payment_cubit.dart:328-342` | JLPT dùng cùng tài khoản vẫn bán được. Không phải nguyên nhân chính, nhưng cần trấn an (tên công ty, thời gian kích hoạt) |
| 6 | 🟡 Hỗ trợ chỉ có hotline VN. Dịch sai ("Kurir"). Popup sale không có ảnh `_id`. AI chỉ trả lời vi/en | `app_values.dart`, `app_id.arb`, `home_page.dart:418-425`, `question_ai_cubit.dart:172` | |
| 7 | ⚪ Tracking: BQ không ghi đơn chuyển khoản. `purchase_initiated` bắn cả khi bấm Khôi phục. `dialog_payment_transfer_src_view` log trong `build()` | `payment_cubit.dart:424-460` | Không đo được bước cuối |

---

## 8. Đối chiếu chiến lược

- [[STRATEGY_4M_2026-2028]], Gate 1a: cần "GTM ≥ 1 thị trường". Kế hoạch 2027 chọn ID soft launch Q1/2027. Kế hoạch này đặt điều kiện **không chạy quảng cáo install ở ID** và có **thanh toán nội địa**. Số liệu trong báo cáo này ủng hộ điều kiện thứ nhất: CPI cao hơn doanh thu/user mới.
- ⚠️ Đợt Ads 04–13/10 đi ngược điều kiện này. Team đã tạm dừng. Đề xuất giữ dừng.
- [[migii-hsk-strategy-2026]] Q4 "Monetization Scale": ID chỉ chiếm khoảng 2% doanh thu HSK. Ưu tiên ID nên đặt sau VN trong Q4, trừ các việc rẻ ở mục 9.

---

## 9. Đề xuất

| Ưu tiên | Việc | Vì sao (theo số liệu) | Owner | Đo bằng |
|---|---|---|---|---|
| **P0** | **Bộ chốt đơn kiểu JLPT ID** cho HSK: nút WhatsApp + email bấm được trong dialog chuyển khoản, sửa nút "email migii", gửi xác nhận khi kích hoạt | JLPT: 24% user chuyển khoản dùng hỗ trợ. HSK: 0% vì không có nút | Tech + CS | % user chuyển khoản bấm hỗ trợ; đơn chuyển khoản ID/tháng |
| **P0** | **Mã affiliate/KOC riêng cho ID** (nhập ở ô voucher), gắn theo nguồn | JLPT: 42% user chuyển khoản thử voucher, 10% áp mã thành công | Marketing | Đơn có mã |
| **P0** | Giữ dừng Ads install ID | CPI 2.909đ, cao hơn doanh thu/user mới (1.800–3.500đ) | Marketing | — |
| P1 | Rút ngắn splash (mục tiêu < 2 giây) và dời màn đăng nhập ra sau lúc học bài đầu tiên. Áp dụng **toàn app**, có lợi cho cả VN | Mất 8 điểm % user mới so với JLPT; 14% thời gian user ID nằm ở onboarding | Tech + Product | % user mới tới Home; D1 |
| P1 | Đưa user mới vào thẳng một bài Từ vựng ngắn có kết quả ngay | Từ vựng là nơi user ID dành nhiều thời gian nhất; 60% mở bài nhưng không làm xong | Product | % hoàn thành bài đầu, D1 |
| P1 | Tăng lý do bấm từ Premium sang thanh toán: video KOC tiếng Indonesia trên paywall; khoá nội dung đúng chỗ (sau bài thứ N của Từ vựng) thay vì để user tò mò vào từ tab | JLPT: 16% user mới gặp màn khoá, HSK 6%. JLPT có video KOC | Product + Marketing | Premium → màn thanh toán |
| P2 | Tracking đơn chuyển khoản: event khi CS kích hoạt, gắn `user_id`, đẩy về BQ | Hiện không đo được bước cuối ở cả HSK và JLPT | Tech | — |
| P2 | Bản địa hoá còn sót (hotline, "Kurir", ảnh popup `_id`, AI trả lời tiếng Indonesia) | | Tech | — |

**Mốc kiểm tra:** sau 4 tuần làm P0, đơn ID/tháng ≥ 15 (hiện khoảng 10) và tỷ lệ bấm hỗ trợ trong nhóm user chuyển khoản ≥ 15%. Chỉ cân nhắc lại Ads khi doanh thu/user mới vượt CPI.

---

## 10. Giới hạn dữ liệu

- **BQ không ghi nhận phần lớn đơn chuyển khoản ở ID**, ở cả HSK và JLPT. Vì vậy tỷ lệ chốt đơn ở bước cuối là ước tính từ doanh thu Power BI chia ARPPU giả định khoảng 600k. JLPT ID đơn/tháng là khoảng (300–480).
- BQ JLPT chỉ có tới 09/10. BQ HSK chỉ có từ 15/08.
- "Học thử" và "hoàn thành bài" dùng các event tương đương nhưng khác tên giữa hai app, nên chỉ so được gần đúng.
- Thời gian theo tính năng là ước tính bằng khoảng cách giữa các event, không phải thời gian thật trên màn. Đây là do app không ghi tên màn hình.
- Ngôn ngữ máy (`device.language`) chỉ là proxy cho người bản xứ. Quốc gia lấy theo IP.
- Purchase-history HSK chỉ tới 05/10. T9 có 6 đơn ID, tất cả là user dùng app tiếng Anh.

---

## Phụ lục A. Độ phủ và quay lại theo tính năng (14/09–13/10)

Định dạng: phủ = % user active có dùng · lượt/người · % quay lại ≥ 2 ngày.

| Tính năng | ID tiếng Indonesia (1.671) | ID máy tiếng Anh (964) | VN (56.354) |
|---|---|---|---|
| Từ vựng | 30,2% · 9,0 · 18,1% | 37,7% · 7,8 · 23,7% | 29,3% · 16,3 · 26,3% |
| Khu Beginner | 25,3% · 1,1 · 1,4% | 31,8% · 1,1 · 0,7% | 17,1% · 1,1 · 1,7% |
| Luyện nghe | 23,4% · 1,9 · 10,2% | 23,0% · 1,8 · 12,2% | 19,4% · 2,1 · 15,6% |
| Luyện đọc | 14,4% · 2,0 · 9,1% | 17,2% · 1,9 · 12,7% | 12,5% · 2,2 · 14,9% |
| Thi thử full | 12,7% · 1,5 · 6,6% | 8,2% · 2,0 · 21,5% | 13,6% · 1,8 · 19,0% |
| Giải thích đáp án | 9,3% · 3,6 · 3,8% | 11,2% · 4,0 · 11,1% | 10,4% · 8,2 · 16,7% |
| Ngữ pháp | 7,9% · 1,4 · 9,8% | 10,3% · 1,7 · 13,1% | 9,5% · 2,2 · 14,8% |
| Hán tự | 5,6% · 2,7 · 16,1% | 9,0% · 2,7 · 14,9% | 8,1% · 3,4 · 15,5% |
| Thi online | 3,5% · 1,4 · 10,3% | 10,7% · 1,3 · 7,8% | 5,8% · 1,4 · 7,1% |
| Lộ trình | 3,4% · 2,6 · 1,8% | 2,8% · 2,1 · 7,4% | 4,9% · 2,8 · 7,2% |
| HSKK | 1,9% · 2,1 · 12,5% | 3,0% · 2,9 · 17,2% | 3,4% · 3,1 · 18,3% |
| Đấu trường | ~0% | 0,1% | 6,2% · 9,1 · 14,0% |
