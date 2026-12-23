# Manifest — reddit_trends_pull.py

- Chạy lúc: `2026-08-21T16:49:49Z`
- Lệnh tái lập: `python scripts/reddit_trends_pull.py --markets BR`
- Thị trường: BR

## Bản đồ năng lực lần chạy này

| Thị trường | Nguồn | Trạng thái | Số dòng | Ghi chú / lỗi nguyên văn |
|---|---|---|---|---|
| BR | reddit:reddit_rss r/brasil:hot | OK | 100 | vay điểm kho lưu cho 3/100 bài; đã tụt cấp: reddit_json: https://www.reddit.com/r/brasil/hot.json?limit=100&raw_json=1 -> HTTP 403 Blocked; 97/100 dòng chưa có điểm tin được (score_state) |
| BR | reddit:reddit_rss r/brasil:top | OK | 79 | đã tụt cấp: reddit_json: https://www.reddit.com/r/brasil/top.json?limit=100&raw_json=1&t=day -> HTTP 403 Blocked; 79/79 dòng chưa có điểm tin được (score_state) |
| BR | reddit:reddit_rss r/brazil:hot | OK | 100 | vay điểm kho lưu cho 88/100 bài; đã tụt cấp: reddit_json: bỏ qua từ lần thứ 3 (https://www.reddit.com/r/brasil/top.json?limit=100&raw_json=1&t=day -> HTTP 403 Blocked); 12/100 dòng chưa có điểm tin được (score_state) |
| BR | reddit:reddit_rss r/brazil:top | OK | 9 | đã tụt cấp: reddit_json: bỏ qua từ lần thứ 3 (https://www.reddit.com/r/brasil/top.json?limit=100&raw_json=1&t=day -> HTTP 403 Blocked); 9/9 dòng chưa có điểm tin được (score_state) |

## Cảnh báo phương pháp

- Reddit lệch mạnh về người dùng tiếng Anh/đô thị/phương Tây — với thị trường châu Á KHÔNG đại diện. Dùng làm tín hiệu bổ sung, không làm nền kết luận.
- Reddit KHÔNG cắt bảng theo quốc gia. 'Bảng của thị trường X' chỉ là bảng của các subreddit về X khai trong config — người viết phần lớn không phải dân bản địa.
- Sort quyết định mẫu: 'top' thiên vị bài tương tác cao; 'controversial' chọn mẫu BẰNG XUNG ĐỘT nên cấm dùng cho mọi chỉ số cảm xúc/sentiment.
- date_utc = ngày quan sát bảng, KHÔNG phải ngày đăng bài (ngày đăng ở extra_json.created_date).
- Điểm chỉ tin được khi extra_json.score_state = live hoặc recheck. 'ingest_placeholder' là số lúc bài vừa đăng (score=1) → script để volume_value TRỐNG.
- Thứ hạng của pullpush/arctic không phải thứ hạng bảng nóng — xem extra_json.rank_semantics (board | score_desc | recency).
- Đường lấy dùng thực tế lần này: {'reddit_rss': 4}.
- BỘ LUẬT CHỦ ĐỀ PHỦ MỎNG: BR (pt) đang ở mức `partial` trong config/topic_taxonomy_universal.json. Đo thật 21/08/2026 trên 510 tiêu đề Google News Brazil (pt): 65% dòng ra `OTHER`, so với 49% ở VN và 32% ở TW. Bảng tỷ trọng chủ đề của các ô này nói về ĐỘ MỎNG CỦA TỪ ĐIỂN nhiều hơn nói về thị trường — bổ sung nhánh ngôn ngữ vào `topics[].pattern` rồi mới dùng số.
