# Manifest — news_pull.py --check-sources

- Chạy lúc: `2026-09-08T06:46:45Z`
- Lệnh tái lập: `python scripts/news_pull.py --check-sources --markets JP`
- Thị trường: JP

## Bản đồ năng lực lần chạy này

| Thị trường | Nguồn | Trạng thái | Số dòng | Ghi chú / lỗi nguyên văn |
|---|---|---|---|---|
| JP | google_news top | OK | 30 |  |
| JP | news_outlet NHK 主要 | OK | 7 |  |
| JP | news_outlet NHK 社会 | OK | 264 |  |
| JP | news_outlet NHK 文化・エンタメ | OK | 30 |  |
| JP | news_outlet NHK 科学・医療 | OK | 12 |  |
| JP | news_outlet NHK 政治 | OK | 72 |  |
| JP | news_outlet NHK 経済 | OK | 86 |  |
| JP | news_outlet NHK 国際 | OK | 98 |  |
| JP | news_outlet NHK スポーツ | OK | 88 |  |
| JP | news_outlet Yahoo! News JP 主要 | OK | 8 |  |
| JP | news_outlet Yahoo! News JP 国内 | OK | 8 |  |
| JP | news_outlet Yahoo! News JP 国際 | OK | 8 |  |
| JP | news_outlet Yahoo! News JP 経済 | OK | 8 |  |
| JP | news_outlet Yahoo! News JP IT | OK | 8 |  |
| JP | news_outlet Yahoo! News JP 科学 | OK | 8 |  |
| JP | news_outlet Yahoo! News JP 地域 | OK | 8 |  |
| JP | news_outlet Yahoo! News JP エンタメ | OK | 8 |  |
| JP | news_outlet Yahoo! News JP スポーツ | OK | 8 |  |
| JP | news_outlet ITmedia | OK | 50 |  |

## Cảnh báo phương pháp

- Trần 100 bài/truy vấn tìm-theo-từ-khoá: lát nào `volume_type=censored` thì số đếm để trống, chỉ đọc được là ">=100, không đo được". Chỉ cộng các lát có `volume_type=articles`.
- `rank` = thứ tự Google/feed trả về, KHÔNG phải mức quan tâm hay lượt đọc.
- Số mục mỗi lượt không cố định (25-70 với đường Google, 7-1.000 với feed toà soạn) → tỷ trọng chủ đề phải tính theo NGÀY và luôn in kèm mẫu số tuyệt đối.
- Cấm so số bài giữa hai toà soạn: feed là trang 'mới nhất' của báo đó, độ dài do báo tự chọn.
- Tên toà soạn ở đường Google là nhãn Google gán, có thể khác cách viết giữa các thị trường.
- date_utc = ngày xuất bản theo feed, quy về UTC (lệch tới ±1 ngày so với giờ địa phương).
- 0 dòng = LỖI của phép đo, KHÔNG phải 'thị trường không có tin'.
- Chế độ --check-sources KHÔNG ghi dòng dữ liệu nào.
