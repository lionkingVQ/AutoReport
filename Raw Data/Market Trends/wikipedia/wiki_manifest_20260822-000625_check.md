# Manifest — wikipedia_trends_pull.py (--check-sources)

- Chạy lúc: `2026-08-21T17:06:25Z`
- Lệnh tái lập: `python scripts/wikipedia_trends_pull.py --check-sources --markets JP,VN`
- Thị trường: JP, VN

## Bản đồ năng lực lần chạy này

| Thị trường | Nguồn | Trạng thái | Số dòng | Ghi chú / lỗi nguyên văn |
|---|---|---|---|---|
| JP | top/ja | OK | 5 | 2026-08-19 · mục đầu: メインページ |
| JP | meta/ja | OK | 1 | api.php trả mô tả bình thường |
| VN | top/vi | OK | 5 | 2026-08-19 · mục đầu: Trang Chính |
| VN | meta/vi | OK | 1 | api.php trả mô tả bình thường |
| JP | top-per-country/JP | OK | 5 | 2026-08-19 |
| VN | top-per-country/VN | FAIL | 0 | https://wikimedia.org/api/rest_v1/metrics/pageviews/top-per-country/VN/all-access/2026/08/19 -> HTTP 404 Not Found · nước này không có trong bộ dữ liệu theo nước |

## Cảnh báo phương pháp

- Chế độ kiểm nguồn: KHÔNG ghi dữ liệu, chỉ dò nguồn còn sống.
