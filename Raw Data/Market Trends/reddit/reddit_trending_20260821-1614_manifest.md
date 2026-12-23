# Manifest — reddit_trends_pull.py

- Chạy lúc: `2026-08-21T16:14:57Z`
- Lệnh tái lập: `python scripts/reddit_trends_pull.py --markets BR`
- Thị trường: BR

## Bản đồ năng lực lần chạy này

| Thị trường | Nguồn | Trạng thái | Số dòng | Ghi chú / lỗi nguyên văn |
|---|---|---|---|---|
| BR | reddit:- | EMPTY | 0 | chưa khai reddit_subs trong config/market_sources.json → Reddit không cắt bảng theo quốc gia, phải khai tay subreddit |

## Cảnh báo phương pháp

- Reddit lệch mạnh về người dùng tiếng Anh/đô thị/phương Tây — với thị trường châu Á KHÔNG đại diện. Dùng làm tín hiệu bổ sung, không làm nền kết luận.
- Reddit KHÔNG cắt bảng theo quốc gia. 'Bảng của thị trường X' chỉ là bảng của các subreddit về X khai trong config — người viết phần lớn không phải dân bản địa.
- Sort quyết định mẫu: 'top' thiên vị bài tương tác cao; 'controversial' chọn mẫu BẰNG XUNG ĐỘT nên cấm dùng cho mọi chỉ số cảm xúc/sentiment.
- date_utc = ngày quan sát bảng, KHÔNG phải ngày đăng bài (ngày đăng ở extra_json.created_date).
- Điểm chỉ tin được khi extra_json.score_state = live hoặc recheck. 'ingest_placeholder' là số lúc bài vừa đăng (score=1) → script để volume_value TRỐNG.
- Thứ hạng của pullpush/arctic không phải thứ hạng bảng nóng — xem extra_json.rank_semantics (board | score_desc | recency).
- Đường lấy dùng thực tế lần này: không có.
