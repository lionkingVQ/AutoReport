# Manifest — news_pull.py --check-sources

- Chạy lúc: `2026-10-27T11:40:34Z`
- Lệnh tái lập: `python scripts/news_pull.py --markets MM --check-sources`
- Thị trường: MM

## Bản đồ năng lực lần chạy này

| Thị trường | Nguồn | Trạng thái | Số dòng | Ghi chú / lỗi nguyên văn |
|---|---|---|---|---|
| MM | google_news top | OK | 38 |  |
| MM | news_outlet Myanmar Now | OK | 10 |  |
| MM | news_outlet The Irrawaddy | OK | 10 |  |
| MM | news_outlet DVB (Democratic Voice of Burma) English | OK | 10 |  |

## Cảnh báo phương pháp

- Trần 100 bài/truy vấn tìm-theo-từ-khoá: lát nào `volume_type=censored` thì số đếm để trống, chỉ đọc được là ">=100, không đo được". Chỉ cộng các lát có `volume_type=articles`.
- `rank` = thứ tự Google/feed trả về, KHÔNG phải mức quan tâm hay lượt đọc.
- Số mục mỗi lượt không cố định (25-70 với đường Google, 7-1.000 với feed toà soạn) → tỷ trọng chủ đề phải tính theo NGÀY và luôn in kèm mẫu số tuyệt đối.
- Cấm so số bài giữa hai toà soạn: feed là trang 'mới nhất' của báo đó, độ dài do báo tự chọn.
- Tên toà soạn ở đường Google là nhãn Google gán, có thể khác cách viết giữa các thị trường.
- date_utc = ngày xuất bản theo feed, quy về UTC (lệch tới ±1 ngày so với giờ địa phương).
- 0 dòng = LỖI của phép đo, KHÔNG phải 'thị trường không có tin'.
- Chế độ --check-sources KHÔNG ghi dòng dữ liệu nào.
- BỘ LUẬT CHỦ ĐỀ CHƯA PHỦ NGÔN NGỮ: MM (my) — config/topic_taxonomy_universal.json chỉ khai từ khoá cho de, en, id, ja, ko, pt, th, vi, zh. Các ô này sẽ có tỷ lệ `OTHER` rất cao; đó là THIẾU TỪ KHOÁ, KHÔNG phải 'thị trường không quan tâm gì'. Bổ sung nhánh ngôn ngữ vào `topics[].pattern` (và thêm mã vào `languages`) trước khi đọc bảng tỷ trọng chủ đề.
