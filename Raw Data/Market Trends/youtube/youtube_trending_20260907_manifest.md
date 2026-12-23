# Manifest — youtube_trends_pull.py

- Chạy lúc: `2026-09-07T17:10:22Z`
- Lệnh tái lập: `python scripts/youtube_trends_pull.py --markets JP,VN,TW,ID,US,KR,TH,DE,CN --charts trending,top,shorts --limit 0`
- Thị trường: JP, VN, TW, ID, US, KR, TH, DE, CN

## Bản đồ năng lực lần chạy này

| Thị trường | Nguồn | Trạng thái | Số dòng | Ghi chú / lỗi nguyên văn |
|---|---|---|---|---|
| JP | youtube/charts:trending | OK | 30 | bảng chốt không khai · TRENDING_VIDEOS |
| JP | youtube/charts:top | OK | 100 | bảng chốt 2026-09-06 · VIDEOS/DAILY |
| JP | youtube/charts:shorts | OK | 52 | bảng chốt 2026-09-06 · SHORTS_TRACKS_BY_USAGE/DAILY |
| VN | youtube/charts:trending | OK | 30 | bảng chốt không khai · TRENDING_VIDEOS |
| VN | youtube/charts:top | OK | 100 | bảng chốt 2026-09-06 · VIDEOS/DAILY |
| VN | youtube/charts:shorts | OK | 51 | bảng chốt 2026-09-06 · SHORTS_TRACKS_BY_USAGE/DAILY |
| TW | youtube/charts:trending | OK | 30 | bảng chốt không khai · TRENDING_VIDEOS |
| TW | youtube/charts:top | OK | 100 | bảng chốt 2026-09-06 · VIDEOS/DAILY |
| TW | youtube/charts:shorts | FAIL | 0 | https://charts.youtube.com/youtubei/v1/browse?alt=json -> HTTP 400 Bad Request — { "error": { "code": 400, "message": "Request contains an invalid argument.", "errors": [ { "message": "Request contains an invalid argument.", "domain": "global", "reason": "badRequest" } ], "status" |
| ID | youtube/charts:trending | OK | 30 | bảng chốt không khai · TRENDING_VIDEOS |
| ID | youtube/charts:top | OK | 100 | bảng chốt 2026-09-06 · VIDEOS/DAILY |
| ID | youtube/charts:shorts | OK | 50 | bảng chốt 2026-09-06 · SHORTS_TRACKS_BY_USAGE/DAILY |
| US | youtube/charts:trending | OK | 30 | bảng chốt không khai · TRENDING_VIDEOS |
| US | youtube/charts:top | OK | 99 | bảng chốt 2026-09-06 · VIDEOS/DAILY |
| US | youtube/charts:shorts | OK | 50 | bảng chốt 2026-09-06 · SHORTS_TRACKS_BY_USAGE/DAILY |
| KR | youtube/charts:trending | OK | 30 | bảng chốt không khai · TRENDING_VIDEOS |
| KR | youtube/charts:top | OK | 100 | bảng chốt 2026-09-06 · VIDEOS/DAILY |
| KR | youtube/charts:shorts | OK | 50 | bảng chốt 2026-09-06 · SHORTS_TRACKS_BY_USAGE/DAILY |
| TH | youtube/charts:trending | OK | 30 | bảng chốt không khai · TRENDING_VIDEOS |
| TH | youtube/charts:top | OK | 100 | bảng chốt 2026-09-06 · VIDEOS/DAILY |
| TH | youtube/charts:shorts | OK | 51 | bảng chốt 2026-09-06 · SHORTS_TRACKS_BY_USAGE/DAILY |
| DE | youtube/charts:trending | OK | 30 | bảng chốt không khai · TRENDING_VIDEOS |
| DE | youtube/charts:top | OK | 100 | bảng chốt 2026-09-06 · VIDEOS/DAILY |
| DE | youtube/charts:shorts | OK | 55 | bảng chốt 2026-09-06 · SHORTS_TRACKS_BY_USAGE/DAILY |
| CN | youtube/charts:trending | FAIL | 0 | https://charts.youtube.com/youtubei/v1/browse?alt=json -> HTTP 400 Bad Request — { "error": { "code": 400, "message": "Request contains an invalid argument.", "errors": [ { "message": "Request contains an invalid argument.", "domain": "global", "reason": "badRequest" } ], "status" |
| CN | youtube/charts:top | OK | 99 | bảng chốt 2026-09-06 · VIDEOS/DAILY |
| CN | youtube/charts:shorts | OK | 50 | bảng chốt 2026-09-06 · SHORTS_TRACKS_BY_USAGE/DAILY |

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
- BỘ LUẬT CHỦ ĐỀ PHỦ MỎNG: TH (th) đang ở mức `partial` trong config/topic_taxonomy_universal.json — mức `partial` do cổng đo `taxonomy_script_coverage()` chấm (số nhánh từ khoá trên mỗi nhóm quá thưa). Bảng tỷ trọng chủ đề của các ô này nói về ĐỘ MỎNG CỦA TỪ ĐIỂN nhiều hơn nói về thị trường; tỷ lệ `OTHER` THẬT do bước gộp tự tính và in ngay trong báo cáo — đọc số đó, đừng đoán. Bổ sung nhánh ngôn ngữ vào `topics[].pattern` rồi mới dùng số.
- BỘ LUẬT CHỦ ĐỀ CHƯA PHỦ NGÔN NGỮ: DE (de) — config/topic_taxonomy_universal.json chỉ khai từ khoá cho en, id, ja, ko, th, vi, zh. Các ô này sẽ có tỷ lệ `OTHER` rất cao; đó là THIẾU TỪ KHOÁ, KHÔNG phải 'thị trường không quan tâm gì'. Bổ sung nhánh ngôn ngữ vào `topics[].pattern` (và thêm mã vào `languages`) trước khi đọc bảng tỷ trọng chủ đề.
