# Manifest — youtube_trends_pull.py

- Chạy lúc: `2026-08-21T18:00:17Z`
- Lệnh tái lập: `python scripts/youtube_trends_pull.py --markets ID --charts trending`
- Thị trường: ID

## Bản đồ năng lực lần chạy này

| Thị trường | Nguồn | Trạng thái | Số dòng | Ghi chú / lỗi nguyên văn |
|---|---|---|---|---|
| ID | youtube/charts:trending | OK | 30 | bảng chốt không khai · TRENDING_VIDEOS |

## Cảnh báo phương pháp

- Bảng còn sống là YouTube Charts = bảng ÂM NHẠC → đọc như 'văn hoá đại chúng đang tiêu thụ gì', KHÔNG phải 'xã hội đang lo gì'. Muốn biết xã hội lo gì thì đọc nguồn tin báo / Wikipedia / GDELT của cùng bộ công cụ.
- YouTube đã BỎ trang thịnh hành chung: /feed/trending nay trả feed trang chủ (browse_id=FEwhat_to_watch, 0 khối video); browseId=FEtrending trả HTTP 400 INVALID_ARGUMENT trên cả 5 loại client; yt-dlp trả 'ERROR: [youtube:tab] trending: The channel/playlist does not exist and the URL redirected to youtube.com home page'; youtube/v3 chart=mostPopular trả HTTP 403 vì cần khoá API riêng.
- charts:top → volume_value là lượt xem TRONG KỲ CHỐT BẢNG, không phải tổng lượt xem của video; cộng dồn nhiều kỳ sẽ ra số vô nghĩa.
- charts:trending KHÔNG có số lượt xem (volume_type=none) — xếp hạng bằng cột rank.
- date_utc = ngày CHỐT BẢNG do Charts khai, KHÔNG phải ngày chạy script (bảng DAILY trễ 2-3 ngày, WEEKLY trễ tới 1 tuần). Riêng charts:trending không khai ngày chốt → date_utc là ngày QUAN SÁT và chart_end_date trong extra_json để rỗng.
- Đây là ĐỌC TRANG CÔNG KHAI, không đăng nhập. Charts đổi cấu trúc → parser trả 0 dòng; 0 dòng là LỖI (mã thoát 1), không phải 'nước đó không có video thịnh hành'.
- Nguồn piped là bản sao bên thứ ba (~15 dòng, phần lớn livestream) — đừng so số của nó với số của Charts.
- Bảng 'global' của Charts không lấy được (country_code=global và zz đều HTTP 400).
- Cột lang để trống có chủ ý: bảng là của NƯỚC, ngôn ngữ video thì Charts không nói.
