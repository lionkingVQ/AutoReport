---
date: 2026-10-22
owner: Product HSK
type: QC toàn luồng (chỉ nêu vấn đề)
product: migii-hsk
sources:
  - code migii_hsk_flutter origin/develop af04d6b9 (v2.3.53, 21/10/2026); backend migii_hsk_api_v2
  - BigQuery migii-hsk.analytics_283900292, cửa sổ 22/09–20/10/2026 (app iOS + Android)
  - CSAT in-app HSK T1–T10/2026, app store review, research pain point T8–T9/2026
---

# Migii HSK — QC toàn bộ luồng tính năng: vấn đề & điểm drop

> **Phạm vi:** chỉ chỉ ra vấn đề, điểm drop và bằng chứng. **Không đề xuất giải pháp.** Danh sách này là đầu vào để đi research giải pháp trên thị trường.
> **Cách làm:** 8 agent QC song song, mỗi agent một luồng, đọc code bản mới nhất (`origin/develop` v2.3.53, production là v2.3.52) + query BQ 22/09–20/10 + đối chiếu báo cáo cũ và CSAT. Số crash iOS đã được kiểm lại độc lập.
> **Kèm theo:**
> - [[2026-10-22-hsk-full-flow-qc-problems-appendix]] — chi tiết từng luồng (sơ đồ luồng theo code, funnel đầy đủ, toàn bộ bảng vấn đề có `path:line`, câu hỏi mở cho Tech/PO).
> - `2026-10-22-hsk-full-flow-qc-problems.xlsx` — toàn bộ vấn đề dạng bảng lọc được, có sẵn cột để điền hướng research.

## 1. Tóm tắt

**221 vấn đề** từ 8 luồng (**18 P0 · 105 P1 · 98 P2**; chi tiết ở phụ lục và file xlsx), gom thành 10 chủ đề xuyên luồng. Năm điểm nặng nhất:

1. **iOS crash tăng vọt từ bản 2.3.47:** 24,1% thiết bị iOS active ở bản 2.3.52 có crash nặng (bản ≤ 2.3.46: ≤ 0,2%; Android 0,5%). Đã kiểm lại độc lập. (C1)
2. **Popup chặn đường vào học:** 84–86% user mới gặp ≥ 1 popup trước bài học đầu tiên; 77% lần quay lại gặp popup; interstitial và Premium sheet tự bật ngay sau nộp đề. (C2)
3. **Một nửa số bài bị bỏ giữa chừng** ở Luyện tập, Thi thử, test đầu vào, HSKK (tỷ lệ nộp 36–53%), và hiện không có event để biết user rơi ở câu nào, vì sao. (C3)
4. **Không có vòng lặp quay lại:** 60% MAU chỉ vào 1 ngày/28 ngày; 57–64% lần quay lại không học gì; Trục 0 (Daily Mission, streak gắn học) chưa có; Lý thuyết không có ôn tập theo lịch; lộ trình bị bỏ ở ngày 1–2. (C4)
5. **Màn thanh toán là điểm rơi lớn nhất của doanh thu:** 79,5% người mở Premium không vào màn thanh toán, 76% vào màn thanh toán không bấm "Thanh toán"; nút "Khôi phục" không phản hồi gì; nội dung khóa luôn mở tab gói đắt nhất (miA). (C6)

Ngoài ra: chấm phát âm theo mặt chữ (đồng âm bị chấm sai) và chatbot AI trả lời lạc đề là hai điểm có CSAT thấp nhất app (C7); Tài liệu (tính năng có lift người mua cao nhất) mất lối vào trên Home mới, 0 user mở từ v2.3.45 (C9); nhiều con số trong wiki đang sai do lỗi tracking (C10).

**Cảnh báo lệch chiến lược** (theo [[STRATEGY_4M_2026-2028]] và [[migii-hsk-strategy-2026]]):
- **Trục 0 — Retention Infrastructure (P0, Q2/2026) chưa có trong app.** Không có Daily Mission / Quest / HSK Coin / Streak Freeze. Streak có nhưng +1 khi mở app (không cần học), chỉ cho user đăng nhập, không hiện trên Home. DAU/MAU28 hiện 7,0% (mục tiêu ≥ 9–10%).
- **Gate 1 (Q4/2026: D30 ≥ 2,5%) có rủi ro cao:** D7 user mới 6,6% iOS / 4,5% Android; 60% MAU28 chỉ active 1 ngày.
- **Định vị "AI exam coach" đang yếu nhất:** nhóm tính năng AI/giọng nói có CSAT thấp nhất app (HSKK 65,7%, chatbot 64,1%, AI writing 52,4%); lộ trình "cá nhân hóa" không dùng kết quả test đầu vào; không có theo dõi điểm yếu qua nhiều phiên.
- **"Loại bỏ quảng cáo toàn màn hình" (Fix nền tảng Q2) chưa xong:** interstitial vẫn hiện ngay sau nộp đề, khi thoát bài luyện tập, khi rời unit và mỗi lần mở một điểm ngữ pháp.

## 2. Bản đồ drop theo luồng (cửa sổ 22/09–20/10/2026, app)

| Luồng | Bước rơi lớn nhất | Số liệu |
|---|---|---|
| Onboarding → phiên đầu | Cài → tới Home | 80,4% (iOS 85,0% / Android 75,6%); 84–86% user mới gặp ≥1 popup trước bài học đầu |
| | Tới Home → có hành động học 24h | 77,7%; D1 21,2%, D7 5,6% |
| Luyện tập kỹ năng | Bắt đầu bài → nộp | **52,5%** (Đọc HSK5 31%, Đọc HSK3 38,6%) |
| | Bấm dạng Viết → vào được bài | 20% (80% bị paywall) |
| Thi thử | Vào làm đề → nộp | **53,5%** (HSK6 31%); 65% lượt bỏ dở HSK1 rời trong < 5 phút |
| | Bấm đề HSK4–6 → bị popup hết lượt chấm AI | 60% |
| Đề dự đoán | Bấm popup → tới danh sách đề | **33%** |
| Lý thuyết | User active → vào ≥1 unit | 30%; D1 quay lại học unit 11,6%, D7 3,0% |
| | Gặp màn bắt tải dữ liệu → vào được unit | ~79% |
| Lộ trình | Thấy 4 slide giới thiệu → bấm Bắt đầu | **35,6%** |
| | Bắt đầu test đầu vào → nộp | 52,5% |
| | Tạo lộ trình → luyện ≥ 2 ngày | **14%** (≥ 7 ngày: 0,8%) |
| HSKK | Bắt đầu thi → kết quả | **36,5%** (HSK5 15%) |
| Đấu trường (kỳ 12–19/10) | Vào thi → làm đủ bài (app) | 49% (web 82%); có kết quả → quay lại sau 2 ngày 22–23% |
| Bán hàng | User active → thấy điểm chạm bán hàng → mở màn Premium | 50,6% → 27,9% |
| | Màn Premium → màn thanh toán → bấm "Thanh toán" | **20,5% → 24,0%** (72% lượt vào màn thanh toán không có thao tác nào, trung vị 4,9 giây) |
| Thói quen quay lại | MAU28 → active ≥ 2 ngày / 28 | 40% (≥ 5 ngày: 6,7%) |
| | Ngày quay lại → có hành động học | **42,6% iOS / 35,7% Android** |
| Push | Lượt push Android → mở | 0,22–0,40% |

## 3. Vấn đề theo chủ đề xuyên luồng

Mỗi chủ đề gom các vấn đề cùng bản chất ở nhiều luồng. ID trong ngoặc tra chi tiết ở phụ lục / file xlsx.

### C1. Ổn định: iOS crash tăng vọt từ bản 2.3.47 — **P0**
- Tỷ lệ thiết bị iOS active có `app_exception` (fatal) theo bản: ≤ 2.3.46 **≤ 0,2%** → 2.3.47 4,1% → 2.3.49 9,4% → 2.3.50 12,6% → 2.3.51 **22,4%** → 2.3.52 **24,1%**. Android 2.3.52 chỉ 0,5%. (RT-01, ON-05; kiểm lại 22/10)
- Tỷ lệ theo ngày đạt đỉnh 34% (08/10, ngày bật lại popup Đề dự đoán) và 36% (15/10, giữa kỳ Đấu trường). Event cuối trước crash chủ yếu là event lúc vào Home (nút nổi Đấu trường, popup Đề dự đoán, popup sale) → **nghi** gắn với Home/popup, chưa xác nhận.
- 9,5% user iOS mới crash trong 24h đầu (1.210 user / 4 tuần).
- Lỗi Dart/Flutter (màn xám, nút không phản hồi, lỗi API) không được ghi ở đâu: có dependency Crashlytics nhưng không gọi `FlutterError.onError` / `recordError`. Wiki ghi "Crashlytics không bật" là sai một nửa. (RT-02)
- Lag/đơ là phàn nàn #3 trong CSAT (87 lượt), không giảm từ H1 sang Q3. (VC-36)

### C2. Popup và lớp phủ chặn đường vào học — **P0**
- **User mới:** 84–86% gặp ≥ 1 popup/overlay trước bài học đầu tiên, 41–43% gặp ≥ 2 loại. Popup Đề dự đoán, Trung thu, sảnh Đấu trường tự bật 1–6 giây sau khi vào Home. Hàng đợi popup nạp từ lúc khởi động, không phân biệt user mới/cũ. (ON-01)
- **User quay lại:** 77% ngày vào Home có ≥ 1 popup tự hiện, 34% ≥ 2. Ngoài hàng đợi 15 loại còn 5 nguồn hiện ngoài hàng đợi (sảnh Đấu trường tự mở, survey, rating 2 ngày/lần, xin quyền) có thể chồng nhau. (RT-06, RT-25)
- **Popup bán sai đối tượng:** Đề dự đoán (gói HSK3–6) hiện cho ~70% user mới và cho Beginner + HSK1 (65% lượt phủ). Sale New User bật chủ yếu do "resume lần 3" — **nghi** hộp thoại hệ thống (ATT, thông báo, sign-in) bị tính là resume — 63–77% người thấy chưa nộp bài nào. (ON-02, ON-04, EX-23)
- **Sảnh Đấu trường tự mở** ~1 giây sau khi tới Home cho ~50% user mới trong kỳ; 98% lượt vào sảnh app đến từ auto-open. (ON-03, RT-19)
- **Sau nộp đề:** survey hoặc interstitial, rồi Premium sheet tự bật trên trang kết quả (4.402 user) → chỉ 55% đi tiếp tới xem đáp án. (EX-05)
- **Bottom sheet quyền sai nội dung:** từ chối thông báo trên iOS → mỗi lần mở app hiện sheet "không thể nghe bạn nói" với icon micro (nghi, cần test máy). (ON-10)
- Tour 10 bước: < 1% hoàn thành, nội dung lỗi thời so với redesign (trỏ vào widget đã bỏ, tên tab cũ). (ON-09, RT-07)
- Hàng đợi popup có thể kẹt tới khi tắt app khi guest mở Lộ trình. (ON-13)

### C3. Bỏ giữa bài ở mọi luồng "làm bài", và không đo được vì sao — **P0**
- Tỷ lệ nộp: Luyện tập 52,5% · Thi thử 53,5% · Test đầu vào Lộ trình 52,5% · Thi HSKK 36,5% · Đấu trường app 49%. (PR-01, EX-01, RM-02, RM-15, RT-20)
- Người bỏ thường rời rất sớm: Thi thử HSK1 trung vị 2,4 phút; Đấu trường trung vị 2 câu; 88% lượt bỏ dở Đấu trường dừng ở phần Nghe.
- Không có event theo câu, event thoát, mode Practice/Test, lỗi audio/AI → không biết rơi ở câu thứ mấy hay do lỗi kỹ thuật. (PR-12, EX-14, RM-17)
- Back hệ thống / vuốt iOS có thể thoát thẳng không qua hộp thoại xác nhận ở Luyện tập, test đầu vào, thi HSKK (nghi, cần test máy). HSKK: tỷ lệ quit iOS 67,5% so với Android 31,4% dù tỷ lệ tới kết quả bằng nhau. (PR-19, RM-02, RM-16)
- Bài lưu dở chỉ nằm trên máy; "Làm tiếp" đặt lại đồng hồ đủ thời lượng; đề đã từng làm thì mất bài lưu dở. (EX-07, EX-08, EX-09)

### C4. Không có vòng lặp quay lại / thói quen — **P0**
- 60% MAU28 chỉ active 1 ngày trong 28 ngày; mỗi tuần 73–77% user chỉ vào 1 ngày; 83–88% ngày active chỉ 1 phiên. (RT-04)
- **"Phiên rỗng":** 57% (iOS) / 64% (Android) ngày quay lại không có hành động học nào; 23% ngày quay lại ở lại ≥ 10 giây mà vẫn không bắt đầu bài nào. (RT-05)
- Không có Daily Mission / Quest / Coin; streak gắn với mở app chứ không gắn với học. (RT-03, RT-26)
- **Lý thuyết không có ôn tập theo lịch (SRS):** D1 quay lại học unit 11,6% (≈ ½ D1 app), D7 3,0%, 61,8% user chỉ học đúng 1 unit trong 4 tuần. Bộ lọc "Cần nhớ / Học lại" không được dùng khi bấm Luyện tập. (TH-01, TH-11)
- **Lộ trình bị bỏ ngay ngày 1–2:** 55,6% không xong ngày 1, 14% luyện ≥ 2 ngày, 0,8% ≥ 7 ngày — trong khi 71,6% vẫn quay lại app. (RM-03)
- **Push không kéo được user:** ~34 push / thiết bị Android / 29 ngày, mở 0,22–0,40% / lượt; 36–53% phiên sau mở < 10 giây. Bấm thông báo nhắc học hoặc push sale local **không điều hướng đi đâu**. Nhắc học là 1 câu cố định mỗi ngày. 95% thiết bị Android "có mặt" mỗi ngày trên GA là thụ động. (RT-09, RT-10, RT-11, RT-12)
- Đấu trường không tạo thói quen: người thi xong quay lại sau 2 ngày 22–23% (nhóm không thi 14–17%), chỉ 10–12% có hành động học. (RT-18)
- Tiến độ chỉ đồng bộ server khi vừa đăng nhập vừa Premium → user free đổi máy mất tiến độ (nghi). (ON-15)

### C5. Cá nhân hóa chỉ trên danh nghĩa, và các "vùng chết" theo cấp độ — **P1**
- **Test đầu vào không được dùng:** app luôn tạo lộ trình theo `level*1000 + số ngày`; các lộ trình theo điểm có sẵn ở backend không bao giờ được gọi → mọi user cùng cấp + cùng số ngày nhận cùng lộ trình. (RM-04)
- Mốc Kiểm tra trong lộ trình luôn "pass" (gửi `pass: 1`, `maxScore: 300` cố định). (RM-09)
- **Beginner** (35–50% user mới chọn): Home giao diện cũ, không có Kiến thức/Kỹ năng/Đề xuất; 72–76% phải bấm "Bắt đầu chinh phục HSK 1". Không có bài nhập môn pinyin/thanh điệu. KB-18938 (ẩn cấp này) đã merge, chưa phát hành. (ON-06, VC-01, U-07)
- **HSK7-9:** Home gần như trống, Lý thuyết không vào được (8/497 user), không có đề, không có HSKK. Học D0 40–54% so với 75–83% các cấp khác. (ON-07, TH-13, EX-20)
- **HSKK ở HSK1/2/Beginner/HSK7-9:** màn trống, tiêu đề rỗng (472 user). Viết HSK2: màn trống qua các lối vào phụ (154 user). (RM-14, PR-03)
- **HSK 3.0:** toàn bộ dạng `V3_*` bị ẩn khỏi tab Luyện tập; đề 3.0 ở Thi thử cần cờ riêng nên Premium thường vẫn thấy khóa. CSAT: user học 2.0 vào Đấu trường chỉ có đề 3.0. (PR-18, EX-21, VC-13)

### C6. Paywall chặn sớm, sai thông điệp hoặc sai gói — **P0/P1**
- **Viết bị khóa 100%** ở HSK3–6 → 80% user bấm dạng Viết bị chặn; đây là nguyên nhân chính của "completion Viết 9%", không phải user tự bỏ. (PR-04)
- **Toggle "Chấm viết AI" mặc định BẬT** → 60% user bấm đề HSK4–6 (16,5% mọi user bắt đầu đề) bị popup hết lượt chặn trước khi vào đề; "Thêm lượt" kéo user ra khỏi đề sang tab miA; 704 người bấm → 8–18 có tín hiệu mua. (EX-02, RM-25)
- Paywall sai thông điệp: Viết HSK3–5 ra paywall "12.000 câu hỏi" thay vì paywall chấm AI; HSKK "nghe & trả lời" dẫn sang Premium 12 tháng thay vì miA; đề HSK 2.0 khóa chỉ chào gói vĩnh viễn / miA 12 tháng. (PR-05, RM-22, EX-04)
- Tường free: 2 đề mô phỏng/cấp (17,5% user bấm đề chạm đề khóa); Lý thuyết 4 unit Từ vựng / 2 Ngữ pháp / 1 Hán tự (18% user dừng đúng ở unit 4). Paywall `theory480` gộp ≥ 6 điểm khóa, không có `source`. (EX-04, TH-07, TH-08)
- **Lượt chấm AI cuối cùng bị nuốt kết quả:** dùng hết lượt cuối thì app mở paywall thay vì hiện kết quả vừa chấm. (RM-26, PR-16)
- CSAT: phàn nàn "cái gì cũng mất phí" tăng ×2,3 từ H1 sang Q3; user Premium không rõ quyền lợi AI (tưởng gói vĩnh viễn được AI vĩnh viễn, chỉ 3 lượt nhận xét HSKK). (VC-25, VC-21, VC-26)
- **Màn thanh toán là bước rơi lớn nhất của doanh thu:** 17.503 user mở Premium → 3.593 vào màn thanh toán → 863 bấm "Thanh toán". 72% lượt vào màn thanh toán (10.084 lượt) kết thúc không có thao tác, trung vị 4,9 giây; iOS VN chỉ 24% lượt có thao tác. (MON-03) — **P0**
- **Nội dung khóa luôn mở tab miA** (gói đắt nhất, "đã bao gồm Premium") — 100% của 3.410 lượt; ngôn ngữ ja/th thì tab Premium mặc định cũng là miA. Nguồn này có tỷ lệ bấm gói 17% so với 3% của sheet tự bật sau thi thử. (MON-02)
- **Nút "Khôi phục thanh toán" không hiện kết quả gì** (listener bị comment), và chỉ khôi phục được giao dịch store, không có tác dụng với người mua chuyển khoản. iOS 393 user bấm 1.661 lần (4,2 lần/user) — nhiều user bấm khôi phục hơn số user bấm "Thanh toán". (MON-01)
- **Bắt đăng nhập ở bước cuối:** khách bấm Thanh toán bị chuyển sang đăng nhập; 41% không quay lại bước thanh toán trong 24h. (MON-04)
- **Chuyển khoản:** ngoài VN, nút email ở bước gửi hóa đơn không bấm được ở bản đang chạy (bản sửa chưa phát hành) — ID 0/21 user bấm được hỗ trợ; tiền CNY mặc định chọn chuyển khoản nhưng màn trống; "tài khoản nước ngoài" chỉ hiện với tiếng Hàn. VN: hướng dẫn bảo user tự đăng xuất/đăng nhập lại sau 10 phút để nhận Premium; Android sau mở chuyển khoản chỉ 5% có tín hiệu mua so với iOS 33% (chưa rõ drop thật hay lỗi tracking). (MON-06, MON-07, MON-08, MON-09, MON-10)
- **Store:** hủy store sheet có thể làm kẹt lớp loading màn thanh toán (nghi); Android hủy 49% lượt gọi store; gói Đề dự đoán (consumable) bị consume trước khi server xác nhận → mạng lỗi là mất tiền mà không có quyền (nghi). (MON-05, MON-26)
- **Mã giảm giá:** mã hợp lệ nhưng % thấp hơn sale đang chạy bị bỏ qua im lặng; SKU voucher thiếu thì giá đọc ra 0; 723 user bấm áp mã (iOS 4,4 lần/user), không có event thành công/thất bại. (MON-12)
- **Sale và quảng cáo không giới hạn tần suất:** popup sale in-house hiện mỗi lần mở app, ngày campaign 58–70% user active thấy (1,6–1,85 lượt/user/ngày); sale "new user 24h" tới cả user cài > 30 ngày (13,8%) và hiện nhiều ngày; đồng hồ sale có thể đứng 00:00:00 và vẫn bán giá sale sau khi hết hạn (nghi). Interstitial "bắt buộc" bỏ qua mọi giới hạn, có thể hiện ngay ngày 0; banner quảng cáo vẫn hiện trên màn thanh toán. (MON-13, MON-14, MON-15, MON-16, MON-17, MON-27)
- Nội dung paywall ghi "Hủy gói bất cứ lúc nào, hỗ trợ 24/7" trong khi gói là mua 1 lần; Live Activity màn thanh toán iOS viết cứng tiếng Việt. (MON-23, MON-24)

### C7. Chấm điểm và kết quả sai → mất niềm tin — **P0/P1**
- **Nhận diện giọng nói chấm theo mặt chữ:** từ đồng âm (九/久, 男/南) bị chấm sai, mic không thu; HSKK CSAT 65,7% (21% ≤ 2★), 60% lượt chê từ Premium. Bản sửa đồng âm mới có từ v2.3.52, chưa kiểm chứng được vì không có event đúng/sai. (VC-19, VC-15, TH-16) — **P0**
- **AI chatbot trả lời lạc đề**, không đọc ngữ cảnh câu đang làm; CSAT 64,1% (n=92); chatbot không có event nào nên không đo được mức dùng. (VC-20, RM-30) — **P0 (theo CSAT, mẫu nhỏ)**
- Bài Viết được tính đúng 100% chỉ cần ô trả lời không rỗng; câu điền/sắp xếp so khớp bằng `contains` (nghi). (PR-06, PR-07)
- Đề HSK4–6 không bật AI: câu tự luận 0 điểm nhưng vẫn tính vào mẫu số, ảnh hưởng Đạt/Chưa đạt; điểm AI có thể không lưu lại vào lịch sử server. (EX-03, EX-12)
- Ngữ pháp được tính "đã học" chỉ vì mở xem một điểm ngữ pháp. (TH-10)
- Thời gian nộp đề thực tế chỉ 25–50% thời lượng chuẩn (HSK1 trung vị 9 phút / chuẩn ~40); toàn đề dùng 1 đồng hồ, chưa rõ audio Nghe có bỏ qua được không. (EX-06)
- Đáp án/nghĩa sai, ảnh minh họa (AI) không khớp lời nghe. (VC-33, VC-07)

### C8. Nội dung, âm thanh, ngôn ngữ — **P1**
- **Audio Luyện nghe** không đều (to nhỏ, rè, tốc độ thất thường, giọng như máy) — pain point #1 toàn app, 180 lượt chê, không giảm qua 9 tháng. Lỗi tải audio bị nuốt im lặng (không báo, không retry); bản sửa KB-19121 chưa phát hành. (VC-04, PR-14, TH-17)
- **Lẫn tiếng Việt khi chọn ngôn ngữ khác:** chuỗi hardcode ("Thử dạng bài khác", "Mở khóa tất cả bài luyện tập", "statusError"); phản hồi AI chỉ vi/en. CSAT ja 51,4%, km 58,9%, en 75,5% so với vi 83,8%. (VC-32, PR-09, PR-17)
- Giải thích đáp án mỏng, câu lặp, ít đề ở một số cấp/kỹ năng. (VC-06, VC-34)

### C9. Lối vào bị mất hoặc nhiều bước thừa — **P0/P1**
- **Tài liệu (Ebook/PDF) mất lối vào trên Home mới** từ v2.3.45: 0 / 53.564 user mở; báo cáo 06/10 ghi đây là tính năng có lift người mua cao nhất (2,45). (TH-03) — **P0**
- Màn bắt tải dữ liệu lý thuyết: ~21% user gặp (74% user mới) không vào được unit nào; không có event tải thành công/lỗi. (TH-06, ON-08)
- Lộ trình: 4 slide bắt buộc không có nút bỏ qua (64% rơi); nút "Bắt đầu ngay" phải bấm 2 lần; guest bị đẩy popup đăng nhập lặp lại; lỗi lưu kết quả test → kẹt "không có internet"; thoát trước khi chọn số ngày → phải làm lại test. (RM-01, RM-05, RM-06, RM-07, RM-08)
- Đề dự đoán: popup → sub-tab cần đăng nhập → danh sách kỳ → bấm thêm 1 lần mới tới đề (33% đi hết). Ở iOS 2.3.51 popup không mở được đề (0 / 6.164). (EX-24, EX-26)
- 3 dạng luyện từ vựng (Chọn từ, Định nghĩa, Luyện nói — 66% user luyện) làm xong đóng thẳng, không có màn kết quả. (TH-02)
- Force update chặn 350 user iOS **cài mới** ngay ở Splash. Cold start chặn bởi Remote Config (timeout 10s) trước `runApp`; Android 12,2% phiên có splash nhưng không tới Home. (ON-11, RT-16, RT-17)

### C10. Mù đo lường — nhiều số liệu cũ đang sai — **P1**
Không phải vấn đề user thấy, nhưng làm sai kết luận sản phẩm. Các con số trong wiki / báo cáo cũ cần đọc lại:

| Số cũ | Thực tế theo QC này |
|---|---|
| Viết HSK6 completion 0,7% (wiki T4) | Mất tracking: dạng khai `kindType "Writing"` nên không bắn event nào (PR-02) |
| Completion Viết 9–24% | Chủ yếu do 100% dạng Viết bị khóa (PR-04) |
| Thi online completion 6,3% | `online_trial_exam_*` dùng chung với Đấu trường và một số kết quả thi thử → không còn so sánh được; kỳ 12–18/09 là 9,1% (EX-31) |
| Lộ trình completion 22,8% | Định nghĩa cũ không rõ; tab → nộp test hiện 9,5% (RM) |
| HSKK completion 2,9% | Màn HSKK → kết quả hiện 10,7% (RM) |
| "Crashlytics không bật" | Crash native vẫn ghi; lỗi Dart mới là mù (RT-02) |
| "Đề dự đoán không có điểm vào khác ngoài popup" (báo cáo 14/10) | Sub-tab Đề dự đoán không có event; 27% user tới danh sách đề không qua popup (EX-25) |

Lỗ hổng tracking chính: Flashcard kết quả = 0 event trong 60 ngày (TH-09) · card "Kiến thức" trên Home không có event click (ON-17, TH-05, RT-08) · `theory_*_scr_view` bắn khi Home tải số liệu (TH-04) · paywall không log lượt xem, `theory480`/`premium_mia_scr_view` không có `source` (TH-07, RM-29) · không có event chấm AI, chatbot, thoát đề, theo câu (EX-11, RM-30, EX-14, PR-12) · `roadmap_day_scr_view` không còn được log (RM-12) · local notification không có event (RT-11) · CSAT không có trigger ở Onboarding, Lộ trình, Paywall, Thông báo, Đề dự đoán (VC-03, VC-24, VC-31) · **đo mua hàng:** `purchase_completed` iOS bị thổi phồng (203 user so với 29 user `in_app_purchase`, bắn trước khi server xác nhận), `subscription_renewed` bắn mỗi lần mở app, 82% `purchase_initiated` đến từ nút Khôi phục, `premium_package_click` gom mọi gói miA/token vào "3_months", app không log event quảng cáo nào (BQ không có `ad_impression`), survey sau mua lẫn 24% user không có tín hiệu thanh toán (MON-20, MON-21, MON-14, MON-22).

## 4. Nhu cầu người học chưa được đáp ứng (từ research + CSAT)
Chỉ mô tả nhu cầu, chưa xác nhận với PO (grep code `origin/develop` không thấy). Chi tiết: phụ lục mục VC.

| # | Nhu cầu | Tín hiệu |
|---|---|---|
| U-01 | Nhớ lâu chữ Hán/từ: được nhắc ôn đúng lúc sắp quên | Pain point S trong research; phỏng vấn #01 "chỉ nhớ 2–3 ngày rồi quên"; D7 học unit 3% |
| U-02 | Luyện nói cả câu kiểu nhại theo (shadowing), có phản hồi ngữ điệu | Phỏng vấn #01; CSAT xin thêm luyện nói |
| U-03 | Phản hồi theo âm và thanh điệu, hợp lỗi người Việt/Thái | VC-19 đồng âm; root cause L1 trong 5 whys |
| U-04 | Viết tay chữ Hán từ trí nhớ cho HSK 3+ (danh sách chữ HSK 3.0) | Hán tự chỉ có ở HSK1–2 |
| U-05 | Biết mình đang ở đâu khi chuyển 2.0 → 3.0 | Research HSK 3.0 ("câu hỏi trong mọi thread") |
| U-06 | Nguồn tin tin cậy về lịch thi, timeline HSK 3.0 | Research HSK 3.0 ("nhu cầu cấp bách nhất") |
| U-07 | Nhập môn pinyin/thanh điệu trước HSK1 | CSAT G3 161 lượt "mới học"; Beginner 35–50% user mới |
| U-08 | Hội thoại có người/máy sửa lỗi | Research PP-06, PP-20 |
| U-09 | Nghe/đọc nội dung đời thực theo cấp | Research PP-02, PP-15 |
| U-10 | Hán Việt làm điểm tựa nhớ nghĩa | CSAT, research VN |
| U-11 | Thấy điểm yếu và tiến bộ qua nhiều phiên | Research PP-21; định vị "AI coach" |
| U-12 | Học trên iPad/Mac với giao diện vừa màn hình | CSAT (nút Back bị đè trên iPad iOS 26) |

## 5. Top vấn đề ưu tiên research

Xếp theo mức độ × số user bị ảnh hưởng. "Chủ đề" trỏ về mục 3.

| # | Vấn đề | Chủ đề | Mức | Số liệu chính | ID |
|---|---|---|---|---|---|
| 1 | iOS crash nặng từ bản 2.3.47 | C1 | P0 | 24,1% thiết bị iOS active bản 2.3.52; 9,5% user iOS mới trong 24h | RT-01, ON-05 |
| 2 | Popup/overlay chen trước bài học đầu và ở mỗi lần quay lại | C2 | P0 | 84–86% user mới; 77% ngày quay lại | ON-01, RT-06 |
| 3 | Màn thanh toán: vào rồi rời không thao tác | C6 | P0 | 76% không bấm Thanh toán; 72% lượt không thao tác | MON-03 |
| 4 | Không có vòng lặp thói quen (mission, streak gắn học) | C4 | P0 | 60% MAU28 chỉ 1 ngày; DAU/MAU 7,0% | RT-03, RT-04 |
| 5 | "Phiên rỗng" — quay lại mà không học | C4 | P0 | 57% iOS / 64% Android ngày quay lại | RT-05 |
| 6 | Bỏ giữa bài Luyện tập / Thi thử | C3 | P0 | Nộp 52,5% / 53,5%; HSK6 thi 31% | PR-01, EX-01 |
| 7 | Lý thuyết không có ôn tập theo lịch | C4 | P0 | D1 học unit 11,6%, D7 3,0%; 61,8% chỉ 1 unit | TH-01 |
| 8 | Lộ trình: 4 slide bắt buộc, test đầu vào bỏ dở, bỏ lộ trình ngày 1–2 | C4, C9 | P0 | 64% rơi ở slide; 47,5% bỏ test; 14% luyện ≥ 2 ngày | RM-01, RM-02, RM-03 |
| 9 | Thi HSKK đa số bỏ dở | C3 | P0 | 36,5% tới kết quả (HSK5 15%) | RM-15 |
| 10 | Chấm phát âm theo mặt chữ (đồng âm sai, mic) | C7 | P0 | HSKK CSAT 65,7%, 21% ≤ 2★ | VC-19, VC-15 |
| 11 | Viết khóa 100% ở HSK3–6 | C6 | P0 | 80% user bấm dạng Viết bị chặn | PR-04 |
| 12 | Tài liệu mất lối vào trên Home mới | C9 | P0 | 0 / 53.564 user từ v2.3.45 | TH-03 |
| 13 | Chatbot AI trả lời lạc đề, không có event | C7 | P0* | CSAT 64,1% (n=92) | VC-20, RM-30 |
| 14 | Toggle chấm AI mặc định bật chặn vào đề HSK4–6 | C6 | P1 | 60% user bấm đề HSK4–6; 704 bấm "Thêm lượt" → 8–18 mua | EX-02, RM-25 |
| 15 | Nội dung khóa luôn mở tab miA (gói đắt nhất) | C6 | P1 | 100% / 3.410 lượt | MON-02 |
| 16 | Nút Khôi phục không phản hồi | C6 | P1 | 4,2 lần bấm/user iOS; 567 user/tháng | MON-01 |
| 17 | Test đầu vào không dùng để tạo lộ trình | C5 | P1 | 100% user tạo lộ trình nhận lộ trình theo cấp + số ngày | RM-04 |
| 18 | Audio Luyện nghe không đều + lỗi tải bị nuốt | C8 | P1 | 180 lượt chê, #1 toàn app, không giảm 9 tháng | VC-04, PR-14 |
| 19 | Popup Đề dự đoán sai đối tượng và dẫn vào ngõ cụt | C2, C9 | P1 | ~70% user mới thấy; bấm → danh sách đề 33% | ON-02, EX-23, EX-24 |
| 20 | Sale/quảng cáo không giới hạn tần suất, interstitial sau nộp đề | C2, C6 | P1 | Ngày campaign 58–70% user active thấy popup sale; 4.402 user bị sheet tự bật sau thi | MON-13, MON-14, MON-15, EX-05 |
| 21 | Beginner/HSK7-9 là vùng chết | C5 | P1 | Beginner 35–50% user mới; HSK7-9 học D0 40–54% | ON-06, ON-07, TH-13, RM-14 |
| 22 | Màn bắt tải dữ liệu lý thuyết | C9 | P1 | ~21% user gặp không vào được unit | TH-06 |
| 23 | Push không kéo user, nhắc học không điều hướng | C4 | P1 | Mở 0,22–0,40%/lượt; ~34 push/thiết bị/tháng | RT-09, RT-11 |
| 24 | Chấm điểm sai (Viết luôn đúng, tự luận 0 điểm, ngữ pháp "đã học" khi chỉ mở) | C7 | P1 | 235 user nộp Viết/tháng; 5.779 user Ngữ pháp | PR-06, EX-03, TH-10 |
| 25 | Lẫn tiếng Việt ở giao diện ngôn ngữ khác | C8 | P1 | CSAT ja 51,4% vs vi 83,8% | VC-32, PR-09 |

\* P0 theo mức độ cảm xúc trong CSAT, nhưng mẫu nhỏ (n=92) và không đo được mức sử dụng.

## 6. Câu hỏi research thị trường (gợi ý câu hỏi, không phải đáp án)
- C2 · Các app học ngôn ngữ/luyện thi xử lý thứ tự popup, upsell, sự kiện ở phiên đầu và ở lần quay lại ra sao? Có quy tắc giới hạn số popup/ngày hay "không popup trước bài học đầu tiên" không?
- C3 · App luyện thi nào giữ được tỷ lệ hoàn thành đề/bài dài (40–140 phút)? Cách họ chia nhỏ, lưu dở, cho làm tiếp?
- C4 · Daily habit loop của Duolingo, HelloChinese, SuperChinese, Bunpo, Migii JLPT/TOPIK: streak gắn với học hay mở app, mission, nhắc học theo ngữ cảnh?
- C4 · SRS cho chữ Hán (Anki, Skritter, Pleco, Du Chinese): lịch ôn, giới hạn tải ôn, cách đưa vào luồng hằng ngày?
- C5 · Placement test → lộ trình thích ứng ở đối thủ: dùng kết quả test thế nào, xử lý người mới tinh (pinyin) ra sao?
- C6 · Mô hình free/paid cho kỹ năng Viết và chấm AI (thử miễn phí bao nhiêu, bán lượt hay gói, thông điệp paywall theo ngữ cảnh)?
- C7 · Chấm phát âm tiếng Trung theo thanh điệu (ASR so pinyin + tone vs so chữ) ở các app/SDK trên thị trường?
- C8 · Chuẩn hóa audio đề (loudness, tốc độ) và localize đa ngôn ngữ ở đối thủ?

## Related
- [[2026-10-22-hsk-full-flow-qc-problems-appendix]] — chi tiết 8 luồng
- [[2026-10-22-hsk-onboarding-qc]] — QC onboarding 9 màn (cùng ngày, kế thừa)
- [[2026-10-20-hsk-arena-full-flow-funnel-spin]] · [[2026-10-14-hsk-arena-hsk30-midpoint-evaluation]] · [[2026-10-14-hsk-de-du-doan-evaluation]]
- [[2026-10-07-hsk-topik-csat-thematic]] · [[2026-10-06-hsk-feature-effectiveness-t1-t9]] · [[2026-09-18-hsk-event-tracking-audit]]
- [[hsk-overview]] · [[migii-hsk-strategy-2026]] · [[STRATEGY_4M_2026-2028]]
