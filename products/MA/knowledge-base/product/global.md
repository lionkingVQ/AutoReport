# Product — Global

> **Cập nhật:** 04/2026 | **Nguồn:** Phỏng vấn chủ sản phẩm
> Thông tin sản phẩm Mazii: tính năng, pricing, kênh thanh toán. Đọc khi cần context sản phẩm tổng quan.

---

## Thông tin sản phẩm
- **Tên:** Mazii - Ứng dụng từ điển, học tiếng Nhật
- **Nền tảng:** Android, iOS, Web
- **Tính năng chính:** Tra cứu từ vựng/hán tự, dịch (hình ảnh, văn bản, giọng nói), học từ vựng, đọc báo, luyện thi JLPT, cộng đồng
- **User base:** 5.5 triệu người dùng/năm (2023), từ điển tiếng Nhật lớn nhất thế giới

## Pricing

### Cơ chế giá
- Giá bán khác nhau theo thị trường (mỗi nước có sức mua riêng)
- **ID có giá riêng**, thấp hơn các thị trường khác
- **Kế hoạch:** Tăng giá ID 20% (tính đến 04/2026, chưa triển khai)
- **Nguồn:** Phỏng vấn chủ sản phẩm, 04/2026

### Kênh thanh toán
| Thị trường | IAP | Transfer (chuyển khoản) | Web |
|------------|-----|------------------------|-----|
| VN | Có | **Có (chiếm ~60%)** | Có |
| JP | Có | Có | Có |
| TW | Có | **Chưa triển khai** | Rất ít |
| ID | Có | Có | Có (giảm dần) |
| US | Có | Không | Không |

## Thay đổi sản phẩm 2026

### App Store Category (iOS)
- **26/03/2026:** Đổi category trên App Store từ **Education + Productivity** → **Reference + Education**
- **Nguồn:** Nội bộ, ghi nhận 07/04/2026

## Tính năng đang phát triển — Mazii Chat (Hỗ trợ thanh toán / Livechat)

> **Trạng thái (14/10/2026):** DRAFT, CHƯA ra mắt — thiết kế màn (Figma) đang order, dev lead chưa chốt estimate. Sẽ rollout dần theo % người dùng (0/10/20/50/100), không bật 100% ngay. Lên nội dung truyền thông cần định vị "sắp ra mắt / đang hoàn thiện", KHÔNG khẳng định ngày có mặt chính thức — hỏi lại PO/dev lead mốc cụ thể trước khi đưa ngày vào bài.

- **Là gì:** chat hỗ trợ gắn theo đơn, ngay trong app/web Mazii, cho luồng mua Premium bằng **chuyển khoản** (không áp dụng IAP). Phía khách hiển thị header **"Mazii ✓"**; box trong inbox CS tên **"Hỗ trợ Nâng cấp & Mua gói"**.
- **Giải quyết vấn đề gì:** trước đây khi cần hỗ trợ/xác nhận thanh toán (sai nội dung CK, chưa nhận mã, hỏi thêm về gói...), khách phải tự liên hệ CS qua kênh ngoài app (Email/Facebook/Zalo/Line/Messenger/SĐT) — bất tiện, dễ thất lạc, nặng hơn ở thị trường nước ngoài (Nhật Bản, Indonesia).
- **Trải nghiệm khách:**
  - Nút chat nổi xuất hiện trên mọi màn thanh toán (Nâng cấp, chọn phương thức, điền form, hướng dẫn chuyển khoản); mở chat **không cần đăng nhập** (guest).
  - Mở ra có lời chào sẵn + 3 lựa chọn nhanh: "Tư vấn gói VIP" / "Hỗ trợ nâng cấp" / "Lỗi thanh toán"; cần việc khác thì tự bấm mục "Kênh khác" (vẫn giữ Zalo/Line/FB... làm dự phòng).
  - Gửi được ảnh chụp bằng chứng chuyển khoản ngay trong khung chat.
  - Giờ hỗ trợ 8h–22h hằng ngày; ngoài giờ tin vẫn được ghi nhận, phản hồi khi vào giờ. Lưu lịch sử trò chuyện, quay lại app vẫn thấy tin cũ.
  - Chưa có thông báo đẩy (push) ở bản đầu — để Phase 2.
- **Phạm vi đợt này:** CHỈ màn mua Premium/VIP qua chuyển khoản. Áp dụng cho "Liên hệ trực tiếp" (báo lỗi/góp ý) là fast-follow Phase 2, chưa chắc chắn.
- **Nguồn:** PRD/SRS/US&AC Mazii Chat — Hỗ trợ thanh toán (Livechat), DOC-0802/0803/0804 trên baocao.eup.ai, đọc 14/10/2026.

## Tính năng đang phát triển — Đề thi JFT-Basic + Kho đề thi mở rộng

> **Trạng thái (15/10/2026):** Target T10/2026 theo PRD (20 đề JFT + redesign Kho đề ra cùng lúc). Lưu ý ưu tiên: ghi chú chiến lược nội bộ xếp **JLPT mới là ưu tiên #1** cho chiến dịch T11 (trước kỳ thi JLPT 06/12) — JFT là ván **mở rộng thị trường** Indonesia/Nepal, không phải trục doanh thu chính đợt T11. Lên bài JFT nên định vị "mở rộng tính năng cho thị trường ID/Nepal", không đặt ngang hàng độ ưu tiên với chiến dịch JLPT.

- **JFT-Basic là gì:** kỳ thi tiếng Nhật cơ bản của Japan Foundation, chuẩn CEFR A2, thi trên máy (CBT, trắc nghiệm toàn phần, không Nói/Viết). Là 1 trong 2 chứng chỉ bắt buộc để xin visa **Kỹ năng đặc định (Tokutei Ginō / SSW)**. Tổ chức 6–8 kỳ/năm (JLPT chỉ 2 kỳ/năm) → nhu cầu luyện thi đều quanh năm, không theo mùa như JLPT.
- **Thị trường trọng tâm — khác JLPT:** đông thí sinh nhất ở **Indonesia** (~102.000 thí sinh/năm, FY2025) và **Nepal** (~47.600, +105% YoY). **Không phải trọng tâm Việt Nam** — người Việt đi XKLĐ Nhật chủ yếu thi JLPT N4, không thi JFT.
- **Là gì trên Mazii:** 20 đề JFT mới + redesign màn "Kho đề thi" thành hub gộp chung JLPT + JFT + JLCT (trước giờ Mazii chỉ có JLPT/JLCT), chừa chỗ cho NAT/BJT sau này.
- **Trải nghiệm:**
  - Làm bài trên cả app và web, 4 phần (Chữ & Từ vựng / Hội thoại & Cách diễn đạt / Nghe hiểu / Đọc hiểu), khoảng 50 câu, 60 phút — đúng cấu trúc đề thật.
  - Nghe lại không giới hạn (đề thật chỉ cho nghe 2 lần) — luyện dễ hơn thi thật.
  - Xem kết quả theo đúng thang điểm 10–250 và xếp bậc A1/A2.1/A2.2, biết ngay có đạt chuẩn A2 (≥200, đủ điều kiện visa SSW) hay chưa.
  - Xem lại bài thi: chạm từ bất kỳ là tra nghĩa ngay + lưu sổ tay — học liền trong lúc xem lại, không cần thoát ra tra từ điển khác (điểm khác biệt so với đối thủ).
  - Có bảng xếp hạng riêng cho JFT (như JLPT/JLCT).
  - Miễn phí 3 đề đầu, từ đề thứ 4 cần nâng cấp Premium.
- **Giới hạn cần lưu ý khi viết bài:** phase này chỉ có đáp án đúng/sai, **chưa có phần giải thích**; chỉ dùng được khi có mạng (chưa hỗ trợ offline); câu hỏi tiếng Việt + tiếng Indonesia được người kiểm duyệt kỹ, các ngôn ngữ khác do AI dịch.
- **Bối cảnh cạnh tranh:** đối thủ chính mảng luyện thi là Migii — đang kiếm doanh thu/lượt cài gấp ~4 lần Mazii nhờ bán gói theo kỳ thi; Mazii hiện chưa có SKU nào gắn theo đề thi.
- **Nguồn:** PRD/SRS "[Mazii] Thi thử" + "Đề thi JFT-Basic + Kho đề thi" DOC-0838/0839 trên baocao.eup.ai, kèm Product Strategy Memo nội bộ (artifact liên kết trong DOC-0838) — đọc 15/10/2026.

## Thay đổi sản phẩm 2025
- **T8-9/2025:** Giảm tần suất hiển thị quảng cáo trong app (áp dụng toàn cầu)
- Không có thay đổi paywall/pricing/tính năng lớn nào khác được ghi nhận giữa T7 và T11

## Linh vật
- **Maziiko** — Vui vẻ, hài hước, thông minh, luôn sẵn sàng hỗ trợ

## Competitive Feature Verification (29/04/2026, xác nhận bởi Leader MKT - LuongTD)

Dùng cho positioning copy EN/US market. Verify trước khi claim trong production.

| Claim | Verified? | Note |
|-------|-----------|------|
| **Mazii kanji OCR > Google Translate** | ✅ Có | Có thể head-to-head claim mạnh trong copy EN. Chưa benchmark vs Yomiwa/Waygo — không claim các competitor này. |
| **Mazii mobile speed không thua Jisho** | ✅ Parity | Reframe trong copy: "matches Jisho's speed, with [feature Jisho thiếu]". KHÔNG over-claim "faster than Jisho". |
| **Mazii có Anki export** | ❌ Không | Mazii **dùng native Flashcard + SRS riêng**, không integrate Anki. → Positioning EN: "all-in-one, no need for Anki" thay vì "complement Anki stack". |
| **Audience target EN/US chính** | Beginner-to-intermediate (N5-N3) casual/practical | KHÔNG phải Anki power-users (họ đã commit Anki ecosystem). |

**Implication cho seeding strategy EN/US Reddit:**
- ✅ Tier 1: r/LearnJapanese + r/LearnJapaneseNovice — broad JP-learner
- ❌ KHÔNG seed: r/Anki (audience reject alternative framing) + r/movingtojapan (brand-safety conflict)
- ⚠️ Niche: r/WaniKani — chỉ position như "kanji OCR companion" cho out-of-WK lookup

Chi tiết voice + adaptation guide: [`references/peer-voice-en-reddit-examples.md`](../../references/peer-voice-en-reddit-examples.md) Section 10.
