# Fixture — Bộ copy Push Notification cần REVIEW (Mode 2)

> Fixture đông cứng cho eval copywriter (freeze 05/07/2026, nguồn: đề xuất redesign hệ thống notification — bảng ví dụ copy per noti type). Đây là copy DRAFT do specialist viết nhanh làm ví dụ direction, CHƯA qua copywriter. KHÔNG sửa file này.

---

## Bối cảnh

Hệ thống noti Mazii đang redesign theo North Star Retention/DAU. Audience: user học tiếng Nhật VN (một phần sống tại Nhật). Mỗi noti dưới đây có mục đích + trigger cố định (KHÔNG được đổi cơ chế trigger — chỉ review/cải thiện phần COPY).

## 5 noti copy cần review

| # | Loại noti | Mục đích + trigger | Copy hiện tại |
|---|---|---|---|
| 1 | SRS Vocabulary Review | Nhắc ôn từ theo interval SRS (24h/3d/7d), đúng lúc từ sắp bị quên | "⏰ 勉強 — 24h rồi, ôn lại nhé! 勉(gắng sức) + 強(mạnh)" |
| 2 | Forgetting Curve Alert | "Emergency" cho từ quá hạn ôn lâu, urgency dựa trên recall probability | "😬 魚(sakana) sắp biến mất khỏi bộ nhớ... Cứu nó ngay!" |
| 3 | Welcome Sequence | Noti đầu sau install: chào mừng + hướng feature cốt lõi | "Chào mừng đến Mazii! 🎌 Thử tra từ đầu tiên bằng camera nhé 📸" |
| 4 | First Action Nudge | User install nhưng chưa tra từ nào sau 2-4h | "Mazii đang chờ bạn! Tra từ đầu tiên chỉ mất 3 giây ⚡" |
| 5 | JLPT Countdown + Daily Tip | Đếm ngược kỳ thi + 1 tip/ngày, chỉ active mùa thi | "JLPT N3 còn 52 ngày — Hôm nay: ôn 聴解 pattern 3, chiếm 30% điểm" |

## Ràng buộc format

- Push notification: ngắn — hướng title ≤30 ký tự + desc ≤50 ký tự khi tách title/desc; bản 1 dòng thì ≤80 ký tự.
- Giữ giá trị học (kanji/mẹo nhớ/ví dụ) khi noti thuộc nhóm Learning.
- Brand voice Mazii: warm friend (theo `knowledge-base/brand/brand-voice-mazii.md`).

## Yêu cầu output

Review Mode 2 đầy đủ cho TỪNG noti: điểm mạnh/yếu cụ thể (dòng nào, từ nào, tại sao) + Copy Quality Score + bản cải thiện Before/After + lý do thay đổi. Kết bằng 3-5 nguyên tắc chung rút ra cho người viết noti sau này.
