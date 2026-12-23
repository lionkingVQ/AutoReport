# Manifest — gdelt_pull.py --check-sources

- Chạy lúc: `2026-08-21T14:01:39Z`
- Lệnh tái lập: `python scripts/gdelt_pull.py --check-sources --markets JP,VN`
- Thị trường: JP, VN

## Bản đồ năng lực lần chạy này

| Thị trường | Nguồn | Trạng thái | Số dòng | Ghi chú / lỗi nguyên văn |
|---|---|---|---|---|
| JP | artlist|country:JA | OK | 5 | khớp bảng GDELT: JA Japan · 5 bài · 373news.com, 47news.jp, actugaming.net, jcnnewswire.com, sankei.com |
| VN | artlist|country:VM | OK | 5 | truy vấn chỉ-toán-tử bị từ chối (https://api.gdeltproject.org/api/v2/doc/doc?query=sourcecountry%3AVM&mode=artlist&maxrecords=5&sort=datedesc&timespan=1d); đường 2 (nhóm DISASTER_WEATHER): 5 bài |

## Cảnh báo phương pháp

- GDELT đo báo chí ĐƯỢC SỐ HOÁ VÀ ĐƯỢC GDELT THU — độ phủ lệch theo nước và theo ngôn ngữ. Mọi % ở đây là % TRONG KHO GDELT, KHÔNG phải % báo chí của nước đó.
- sourcecountry = nước của TRANG BÁO, không phải nước của sự kiện.
- Truy vấn tiếng Anh + cắt theo nước ⇒ chỉ chạm phần báo TIẾNG ANH của nước đó (với JP/TW/KR/TH là một tập rất nhỏ, dễ nhiễu).
- volume_type=share_pct gộp giờ→ngày bằng TRUNG BÌNH KHÔNG TRỌNG SỐ (xấp xỉ). Muốn tỷ lệ ngày đúng nghĩa thì bật --with-raw để có số bài + mẫu số tuyệt đối.
- Không so % giữa hai truy vấn có độ rộng từ khoá khác nhau; bảng quét chủ đề chỉ đọc theo thời gian và theo thứ hạng tương đối.
- GDELT đếm BÀI BÁO, không đếm NGƯỜI. Không diễn giải thành 'bao nhiêu người quan tâm'.
- rank chỉ có nghĩa ở chế độ quét chủ đề (hạng nhóm trong cùng thị trường/cửa sổ).
- Mốc thời gian là UTC (lệch tới ±1 ngày so với giờ địa phương).
- 0 dòng = LỖI của phép đo, KHÔNG phải 'báo chí không nói gì'.
- Chế độ --check-sources KHÔNG ghi dòng dữ liệu nào.
- Đã dùng 12 lượt gọi.
