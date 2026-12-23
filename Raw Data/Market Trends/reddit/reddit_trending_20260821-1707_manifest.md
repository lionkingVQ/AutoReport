# Manifest — reddit_trends_pull.py

- Chạy lúc: `2026-08-21T17:08:18Z`
- Lệnh tái lập: `python scripts/reddit_trends_pull.py --markets JP --sorts hot --limit 15`
- Thị trường: JP

## Bản đồ năng lực lần chạy này

| Thị trường | Nguồn | Trạng thái | Số dòng | Ghi chú / lỗi nguyên văn |
|---|---|---|---|---|
| JP | reddit:reddit_rss r/japan:hot | OK | 15 | vay điểm kho lưu cho 5/15 bài; đã tụt cấp: reddit_json: https://www.reddit.com/r/japan/hot.json?limit=15&raw_json=1 -> HTTP 403 Blocked; 10/15 dòng chưa có điểm tin được (score_state) |
| JP | reddit:reddit_rss r/japanlife:hot | OK | 15 | vay điểm kho lưu cho 1/15 bài; đã tụt cấp: reddit_json: https://www.reddit.com/r/japanlife/hot.json?limit=15&raw_json=1 -> HTTP 403 Blocked; 14/15 dòng chưa có điểm tin được (score_state) |

## Cảnh báo phương pháp

- Reddit lệch mạnh về người dùng tiếng Anh/đô thị/phương Tây — với thị trường châu Á KHÔNG đại diện. Dùng làm tín hiệu bổ sung, không làm nền kết luận.
- Reddit KHÔNG cắt bảng theo quốc gia. 'Bảng của thị trường X' chỉ là bảng của các subreddit về X khai trong config — người viết phần lớn không phải dân bản địa.
- Sort quyết định mẫu: 'top' thiên vị bài tương tác cao; 'controversial' chọn mẫu BẰNG XUNG ĐỘT nên cấm dùng cho mọi chỉ số cảm xúc/sentiment.
- date_utc = ngày quan sát bảng, KHÔNG phải ngày đăng bài (ngày đăng ở extra_json.created_date).
- Điểm chỉ tin được khi extra_json.score_state = live hoặc recheck. 'ingest_placeholder' là số lúc bài vừa đăng (score=1) → script để volume_value TRỐNG.
- Thứ hạng của pullpush/arctic không phải thứ hạng bảng nóng — xem extra_json.rank_semantics (board | score_desc | recency).
- Đường lấy dùng thực tế lần này: {'reddit_rss': 2}.
