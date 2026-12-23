# Manifest — tiktok_trends_pull.py

- Chạy lúc: `2026-08-21T17:24:13Z`
- Lệnh tái lập: `python scripts/tiktok_trends_pull.py --markets VN --kinds hashtag --limit 10`
- Thị trường: VN

## Bản đồ năng lực lần chạy này

| Thị trường | Nguồn | Trạng thái | Số dòng | Ghi chú / lỗi nguyên văn |
|---|---|---|---|---|
| VN | tiktok/hashtag | OK | 3 | route=html-ssr; pagination={'hasMore': False, 'limit': 3, 'page': 1, 'totalCount': 3} |

## Cảnh báo phương pháp

- Khẩu độ anonymous hiện bị TikTok ép tối đa 3 hashtag và 4 video/nước, bất kể --limit lớn hơn.
- vv/videoViews là snapshot TikTok trả; cửa sổ điều khiển bảng, không chứng minh đây là view mới trong kỳ.
- Creator là creator đại diện cho hashtag/tác giả top video; không phải bảng creator độc lập.
- Song là âm thanh xuất hiện trong top video qua oEmbed; không phải Top Songs và không có tổng view sound.
- Cửa sổ 120 hiện không được frontend mới hỗ trợ; script từ chối HTML bị normalize sang 7/30.
- Endpoint/HTML Creative Center không có SLA; chạy --check-sources khi nguồn rỗng hoặc đổi schema.
- File dữ liệu: D:/eUp/Mazii/mazii-strategy/Raw Data/Market Trends/tiktok/tiktok_trends_20260821.csv
- Kinds=hashtag; window=7; industry=all
