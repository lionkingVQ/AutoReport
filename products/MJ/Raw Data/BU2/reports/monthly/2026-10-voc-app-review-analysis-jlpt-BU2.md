# Báo cáo VOC — Phân tích Review người dùng Migii JLPT (2 store)

> **Loại báo cáo:** Voice of Customer (VOC) — Phân tích review người dùng
> **Sản phẩm:** Migii JLPT · **Store:** CH Play (Android) + App Store (iOS)
> **Phạm vi:** ~600 review · 12 bộ dữ liệu · 12 thị trường
> **Khung thời gian dữ liệu:** 10/2025 – 10/2026 · **Ngày tổng hợp:** 06/10/2026

---

## 1. Tóm tắt điều hành

Sản phẩm có **lõi nội dung mạnh và được yêu thích** (nhiều 5★ khen nội dung sát đề, giải thích chi tiết, lộ trình theo ngày), nhưng niềm tin đang bị bào mòn bởi **2 nhóm vấn đề trọng yếu**:

1. **Vận hành thanh toán thủ công** — user chuyển khoản, gửi bằng chứng qua email nhưng Premium không được kích hoạt, không ai phản hồi. Gây mất tiền thật và mang tiếng *scam/lừa đảo*. Tập trung ở **Indonesia** (áp đảo), lan sang **Hàn, Trung/Đài, Nhật**.
2. **Regression từ một bản update (~Q2–Q3/2026)** — mất mục **Ngữ pháp/Theory (bunpo)** và nhiều **lỗi nội dung** (đáp án sai, câu hỏi sai cấp độ, nghi nội dung do AI tạo). Đánh trúng cả user đã trả phí.

**3 ưu tiên khẩn (chi tiết ở Mục 9):**

1. **P0** — Tự động hoá kích hoạt Premium + SLA phản hồi CSKH.
2. **P0** — Khôi phục mục Ngữ pháp/Theory đã bị gỡ.
3. **P1** — Audit chất lượng nội dung (đáp án sai, sai cấp độ, rà soát nội dung AI) + gỡ ads cho user Premium.

---

## 2. Tổng quan dữ liệu

| Store | Thị trường | Số review (xấp xỉ) | Ghi chú |
|---|---|---|---|
| **Android** | US / English (toàn cầu) | ~185 | Lớn nhất; đa quốc tịch (Myanmar, Nepal, Ấn...) |
| Android | Indonesia | ~200 | Lớn nhất về khối lượng |
| Android | Vietnam | ~44 | |
| Android | China (ZH) | ~43 | Review phê bình sâu |
| Android | Korea | 15 | |
| Android | Japan | 6 | |
| **iOS** | Taiwan | ~30 | Review dài, phê bình sâu |
| iOS | Japan | ~30 | Chủ yếu người học nước ngoài tại Nhật |
| iOS | Vietnam | ~20 | |
| iOS | Indonesia | 10 | |
| iOS | Hong Kong | 6 | |
| iOS | Korea | 5 | |

> ⚠️ **Lưu ý chất lượng dữ liệu:** một số dòng có Rating lệch Sentiment (5★ nhưng Unhappy, 1★ nhưng Happy) nên tín hiệu hành động được lấy từ **Tags + nội dung**, không dựa thuần vào số sao. Review 5★ phần lớn là khen chung chung; tín hiệu cải tiến nằm ở các review tiêu cực chi tiết.

---

## 3. Nhóm tính năng bị phàn nàn nhiều nhất (xếp hạng)

| Hạng | Nhóm lỗi | Mức độ | Mô tả & ví dụ | Thị trường tập trung |
|---|---|---|---|---|
| **#1** | Thanh toán / kích hoạt Premium thủ công | 🔴 Rất cao | "Đã chuyển khoản + gửi bằng chứng qua email nhưng chưa lên Premium, không ai phản hồi". Gốc rễ: quy trình xác nhận thủ công (TK → email → chờ admin duyệt). | ID (áp đảo), KR, CN/TW, JP |
| **#2** | Lỗi nội dung: đáp án sai / sai cấp độ / nghi AI | 🔴 Rất cao | Đáp án chấm sai, giải thích mâu thuẫn đáp án; đề N5 hiện kanji N4–N1; nghi nội dung/giải thích do AI tạo. | Mọi thị trường; AI → CN/TW/JP |
| **#3** | Mất mục Ngữ pháp / Theory (bunpo) | 🟠 Cao | "Grammar under Theory gone/empty 0/0", "where is bunpo", "teori tata bahasa tidak bisa diakses", "文法不見了". Regression sau update; user Premium bức xúc. | US/EN, JP, CN, ID, VN |
| **#4** | Monetization / Paywall / Giá | 🟠 Cao | "Everything is premium", "All services locked", "Premium quá đắt"; VN có cáo buộc "lừa đảo điểm thi". | US, VN, CN/TW, ID, KR |
| **#5** | Quảng cáo (kể cả sau khi mua Premium) | 🟠 Cao | "So many ads", "quảng cáo quá nhiều", "廣告多到噁心"; nhức nhối nhất là còn ads sau khi mua Premium. | US, ID, VN, TW |
| **#6** | Localization / Dịch thuật / thiếu ngôn ngữ | 🟠 Cao | "English translations garbage", dịch Indo kém/thiếu, đòi phồn thể thay giản thể, dịch máy; thiếu Bangla/Khmer/Myanmar/phiên âm tiếng Việt. | CN/TW, ID, JP, VN, US |
| **#7** | Chất lượng Listening / Audio | 🟡 Trung bình | Echo, âm lượng chênh giữa các bài, giọng N1 kém chuyên nghiệp, gap dài. | HK, JP, ID, US |
| **#8** | Login / tài khoản + Bug kỹ thuật | 🟡 Trung bình | Không đăng nhập được, bắt tạo tài khoản mới, error 400/500, màn hình trắng, mất tiến độ khi tạm dừng, đáp án tự nhảy chọn sai, app bị clone. | Mọi thị trường |

---

## 4. Ma trận Nhóm lỗi × Quý

> Thang mức độ: **●●● nhiều · ●● vừa · ● ít · – không đáng kể**.
> Quý: Q4/25 = 10–12/2025 · Q1/26 = 01–03/2026 · Q2/26 = 04–06/2026 · Q3/26 = 07–09/2026 · Q4/26 = 10/2026 (đầu kỳ).

| Nhóm lỗi | Q4/25 | Q1/26 | Q2/26 | Q3/26 | Q4/26 | Thị trường tập trung |
|---|:--:|:--:|:--:|:--:|:--:|---|
| Thanh toán / kích hoạt Premium | ●● | ●● | ●●● | ●●● | ● | ID (áp đảo), KR, CN/TW, JP |
| Lỗi nội dung / đáp án sai / sai cấp độ / AI | ●● | ●● | ●●● | ●●● | ● | Mọi thị trường; AI → CN/TW/JP |
| Mất mục Ngữ pháp / Theory | – | ● | ●● | ●●● | ● | US/EN, JP, CN, ID, VN |
| Paywall / Giá | ● | ● | ●● | ●● | ● | US, VN, CN/TW, ID, KR |
| Quảng cáo | ● | ● | ●● | ●● | – | US, ID, VN, TW |
| Localization / Dịch thuật | ●● | ●● | ●● | ●● | ● | CN/TW, ID, JP, VN, US |
| Bug kỹ thuật (crash/blank/reset/error) | ●● | ● | ●● | ●● | ● | Mọi thị trường |
| Đăng nhập / tài khoản | ●● | ● | ● | ● | – | CN, US (spike Q4/25), JP, VN |
| Chất lượng Listening / Audio | – | ● | ●● | ●● | – | HK, JP, ID, US |
| Design / điều hướng (UX) | ● | ● | ● | ● | – | US, TW, ID |

---

## 5. Ma trận Quốc gia × Quý (lỗi nổi trội nhất mỗi ô)

| Thị trường | Q4/25 | Q1/26 | Q2/26 | Q3/26 | Q4/26 |
|---|---|---|---|---|---|
| **Indonesia** | Thanh toán + Bug | Thanh toán + Dịch Indo | Thanh toán (đỉnh) + Mất ngữ pháp | Thanh toán (đỉnh) + Lỗi đáp án | Bug |
| **US / English** | Login + Lỗi nội dung | Mất ngữ pháp (chớm) + Dịch | Ads sau Premium + Thanh toán | Mất ngữ pháp (đỉnh) + Lỗi nội dung | Ít |
| **Vietnam** | Lỗi đáp án + Login | Cáo buộc lừa đảo/paywall + Bug reset | Giá + Bug + Mất ngữ pháp | Ads + Lỗi đáp án | Feature request |
| **Japan** | Nội dung quá khó / sai cấp độ | Còn nhiều lỗi (4★ mixed) | Thanh toán scam + Listening | Mất ngữ pháp + Dịch kém (AI) | — |
| **Korea** | Nội dung + Giá + Thanh toán | — | Thanh toán + Nội dung | Thanh toán (không CSKH) | — |
| **China / Taiwan / HK** | Login + Localization + Ads | Nội dung + Thanh toán | Nội dung + AI + Thanh toán | Nội dung nghi AI + Giá + Mất ngữ pháp | Nội dung / Bug |

---

## 6. Phân loại đặc trưng theo quốc gia

- **Indonesia** (lớn nhất): ① Thanh toán/kích hoạt Premium thủ công ② Dịch tiếng Indo kém/thiếu ③ Ads ④ Lỗi đáp án ⑤ Mất ngữ pháp. Nhiều 5★ "sangat membantu" nhưng khiếu nại to nhất là thanh toán.
- **US / English** (toàn cầu): ① Paywall/Ads ② Mất Grammar Theory ③ Lỗi nội dung (đáp án sai, sai cấp độ, OCR/AI) ④ Ads sau Premium ⑤ Login.
- **Vietnam**: ① Giá/paywall + cáo buộc "lừa đảo" ② Lỗi đáp án (1 đề ra nhiều kết quả) ③ Ads ④ Mất ngữ pháp ⑤ Đề xuất tính năng. Có cả review spam mã giảm giá.
- **Japan** (chủ yếu học viên nước ngoài tại Nhật): ① Chất lượng dịch/nội dung (AI, dịch máy) ② Mất Grammar Theory ③ Premium không kích hoạt (sợ scam) ④ Listening kém ⑤ Sai cấp độ kanji ⑥ Bug khi thi.
- **Korea**: ① Thanh toán không kích hoạt + không có CSKH ② Giá đắt ③ Thiếu giải thích tiếng Hàn / nội dung AI ④ Ads ⑤ Bug.
- **China / Taiwan / HK**: ① Nội dung + nghi AI tạo đáp án/giải thích ② Giá/paywall ③ Payment không kích hoạt ④ Phồn thể vs giản thể / dịch máy ⑤ Bug (login, câu hỏi trắng) ⑥ Mất ngữ pháp ⑦ Ads.

---

## 7. Phát hiện theo trục thời gian

1. **"Mất mục Ngữ pháp/Theory" là regression theo update — leo thang Q1 → Q3/26.** Gần như vắng mặt ở Q4/25 → chớm Q1/26 (US) → lan rộng Q2/26 (ID, VN, CN) → **đỉnh Q3/26** (US, JP, CN). Lỗi tự gây ra bởi một bản cập nhật (~6–7/2026), đánh trúng cả user đã trả phí.
2. **Thanh toán thủ công là lỗi mãn tính, nặng dần ở Q2–Q3/26 — gần như đặc sản Indonesia.** Xuất hiện đều mọi quý, bùng ở Q2–Q3/26. Lan sang KR, CN/TW, JP (kèm từ "scam/lừa đảo"). Đây là vấn đề quy trình vận hành, không phải bug code.
3. **Phàn nàn "nội dung do AI / dịch máy" là xu hướng mới nổi ở Q2–Q3/26, tập trung Đông Á (CN/TW/JP).** Q4/25–Q1/26 hầu như không có; từ Q2/26 user bắt đầu chỉ đích danh nội dung/đáp án/giải thích nghi do AI, chất lượng kém.
4. **Login là cụm lỗi của quá khứ (spike Q4/25), đã hạ nhiệt.** Ngược lại, **Ads và Audio là cụm lỗi đang lên** ở Q2–Q3/26. Tổng khối lượng phàn nàn tăng dần từ Q4/25, **đạt đỉnh Q2–Q3/26**.

---

## 8. Đề xuất của user cho sản phẩm

**Thanh toán & vận hành (ưu tiên cao nhất):**
- Tự động xác nhận thanh toán / mở Premium ngay — bỏ gửi email + bằng chứng thủ công (ID iOS nêu nguyên tiêu đề "KONFIRMASI PEMBAYARAN OTOMATIS").
- Cải thiện tốc độ phản hồi CSKH (KR/ID/CN: "không ai trả lời email").

**Nội dung & tính năng:**
- Khôi phục mục Ngữ pháp/Theory (bunpo).
- Cải thiện flashcard học từ vựng; thêm phần luyện viết lại câu.
- Đọc to câu ví dụ / TTS.
- Test kanji theo từ ghép 2 chữ thay vì từng kanji đơn; đa dạng ví dụ hơn.
- Cho làm lại/ôn câu sai không ảnh hưởng điểm; xem lại bài các ngày trước.
- Tải PDF tài liệu để học offline.
- Sửa cấp độ câu hỏi đúng theo level (không trộn N1 vào đề N2/N5).

**Trải nghiệm & tiếp cận:**
- Chế độ ngang (landscape) cho máy nhỏ.
- Đồng bộ iPhone–iPad / đa thiết bị.
- Không bắt tạo tài khoản/nhập mật khẩu mới cho dùng thử.
- Sửa lỗi chọn-để-dịch che mất chữ đang chọn.
- Hỗ trợ người khiếm thính: tập trung đọc/viết/từ vựng, bớt phụ thuộc listening.

**Ngôn ngữ:** thêm Bangla (US), full tiếng Indonesia (ID), phiên âm tiếng Việt (VN), phồn thể (TW), Khmer/Myanmar (JP); nâng chất lượng dịch EN/ID/ZH (bỏ dịch máy).

**Giá & ads:** có ít nhất 1 bài luyện/đề free mỗi ngày; gỡ sạch ads cho user đã trả Premium.

---

## 9. Khuyến nghị ưu tiên

| Ưu tiên | Vấn đề | Vì sao | Thị trường ảnh hưởng |
|---|---|---|---|
| **P0 — Khẩn** | Tự động hoá kích hoạt Premium + SLA CSKH | Mất tiền thật, mang tiếng scam, ảnh hưởng trực tiếp doanh thu & rating | ID, KR, CN/TW, JP |
| **P0 — Khẩn** | Khôi phục mục Grammar / Theory | Regression sau update, đánh vào user đã trả tiền | US, JP, ID, VN, CN |
| **P1 — Cao** | Audit chất lượng nội dung: đáp án sai, sai cấp độ, rà soát nội dung AI | Phá vỡ niềm tin ở mọi thị trường | Toàn bộ |
| **P1 — Cao** | Gỡ ads cho Premium + nới free tier (1 bài/ngày) | Chặn khiếu nại "trả tiền vẫn có ads" & "khoá sạch paywall" | US, VN, TW, ID |
| **P2 — TB** | Nâng chất lượng localization theo vùng (ID, ZH phồn thể, EN) | Rào cản học tập, dễ sửa dần | ID, CN/TW, JP |
| **P2 — TB** | Nâng chất lượng audio listening + sync đa thiết bị | Cụ thể, ảnh hưởng trải nghiệm học | HK, JP, ID, US |

---

## 10. Điểm mạnh (được khen ở mọi thị trường)

- Nội dung bao phủ đầy đủ N5–N1, sát đề thi thật.
- Giải thích chi tiết từng từ/câu.
- Có lộ trình học theo ngày, tạo động lực duy trì.
- Tốt cho người mới bắt đầu; giao diện dễ nhìn.

---

## 11. Ghi chú phương pháp & giới hạn

- Nguồn: review đọc được từ 12 bộ dữ liệu (CH Play + App Store), 12 thị trường, giai đoạn 10/2025–10/2026.
- Phân loại dựa trên cột **Tags** đã gán sẵn + nội dung review; phần chữ CJK bị vỡ font (lỗi mã hoá UTF-16) nên Tags là nguồn chính cho các thị trường Đông Á.
- Mức độ thể hiện bằng thang định tính (●●●/●●/●/–) từ đọc thủ công, **không phải số đếm tuyệt đối** — để tránh "chính xác giả". Có thể dựng bảng đếm số nguyên chính xác từng ô (category × country × quarter) nếu có file CSV ở định dạng đọc được.
- Một số dòng có Rating lệch Sentiment; ưu tiên Tags + nội dung làm tín hiệu.
