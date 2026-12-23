# Manifest — news_pull.py --check-sources

- Chạy lúc: `2026-08-21T16:59:19Z`
- Lệnh tái lập: `python scripts/news_pull.py --check-sources --markets JP,VN --pause 0.5`
- Thị trường: JP, VN

## Bản đồ năng lực lần chạy này

| Thị trường | Nguồn | Trạng thái | Số dòng | Ghi chú / lỗi nguyên văn |
|---|---|---|---|---|
| JP | google_news top | OK | 30 |  |
| JP | news_outlet NHK | OK | 7 |  |
| JP | news_outlet Yahoo! News JP | OK | 8 |  |
| JP | news_outlet ITmedia | OK | 50 |  |
| VN | google_news top | OK | 26 |  |
| VN | news_outlet VnExpress | OK | 58 |  |
| VN | news_outlet Tuoi Tre | OK | 50 |  |
| VN | news_outlet Thanh Nien | OK | 60 |  |
| VN | news_outlet Dan Tri | OK | 100 |  |
| VN | news_outlet VietnamNet | OK | 1000 |  |

## Cảnh báo phương pháp

- Trần 100 bài/truy vấn tìm-theo-từ-khoá: lát nào `volume_type=censored` thì số đếm để trống, chỉ đọc được là ">=100, không đo được". Chỉ cộng các lát có `volume_type=articles`.
- `rank` = thứ tự Google/feed trả về, KHÔNG phải mức quan tâm hay lượt đọc.
- Số mục mỗi lượt không cố định (25-70 với đường Google, 7-1.000 với feed toà soạn) → tỷ trọng chủ đề phải tính theo NGÀY và luôn in kèm mẫu số tuyệt đối.
- Cấm so số bài giữa hai toà soạn: feed là trang 'mới nhất' của báo đó, độ dài do báo tự chọn.
- Tên toà soạn ở đường Google là nhãn Google gán, có thể khác cách viết giữa các thị trường.
- date_utc = ngày xuất bản theo feed, quy về UTC (lệch tới ±1 ngày so với giờ địa phương).
- 0 dòng = LỖI của phép đo, KHÔNG phải 'thị trường không có tin'.
- Chế độ --check-sources KHÔNG ghi dòng dữ liệu nào.
