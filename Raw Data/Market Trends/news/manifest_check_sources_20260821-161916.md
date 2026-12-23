# Manifest — news_pull.py --check-sources

- Chạy lúc: `2026-08-21T16:19:16Z`
- Lệnh tái lập: `python scripts/news_pull.py --markets BR --check-sources`
- Thị trường: BR

## Bản đồ năng lực lần chạy này

| Thị trường | Nguồn | Trạng thái | Số dòng | Ghi chú / lỗi nguyên văn |
|---|---|---|---|---|
| BR | google_news top | OK | 34 |  |
| BR | news_outlet G1 | OK | 100 |  |
| BR | news_outlet Folha de S.Paulo | OK | 100 |  |
| BR | news_outlet UOL | OK | 15 |  |
| BR | news_outlet CNN Brasil | OK | 60 |  |
| BR | news_outlet Estadao | FAIL | 0 | https://www.estadao.com.br/rss/ultimas.xml -> HTTP 404 Not Found |

## Cảnh báo phương pháp

- Trần 100 bài/truy vấn tìm-theo-từ-khoá: lát nào `volume_type=censored` thì số đếm để trống, chỉ đọc được là ">=100, không đo được". Chỉ cộng các lát có `volume_type=articles`.
- `rank` = thứ tự Google/feed trả về, KHÔNG phải mức quan tâm hay lượt đọc.
- Số mục mỗi lượt không cố định (25-70 với đường Google, 7-1.000 với feed toà soạn) → tỷ trọng chủ đề phải tính theo NGÀY và luôn in kèm mẫu số tuyệt đối.
- Cấm so số bài giữa hai toà soạn: feed là trang 'mới nhất' của báo đó, độ dài do báo tự chọn.
- Tên toà soạn ở đường Google là nhãn Google gán, có thể khác cách viết giữa các thị trường.
- date_utc = ngày xuất bản theo feed, quy về UTC (lệch tới ±1 ngày so với giờ địa phương).
- 0 dòng = LỖI của phép đo, KHÔNG phải 'thị trường không có tin'.
- Chế độ --check-sources KHÔNG ghi dòng dữ liệu nào.
