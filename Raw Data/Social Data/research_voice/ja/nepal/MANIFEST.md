# Nepal Japanese-Learning Public Voice Manifest

> **Cập nhật:** 06/08/2026 | **Nguồn:** Google Play (google-play-scraper), YouTube (yt-dlp), Reddit (Arctic Shift archive), App Store Connect MCP
> Bộ dữ liệu tiếng nói công khai của người Nepal học tiếng Nhật. Chỉ nội dung công khai, không login, không vượt CAPTCHA.

---

## Files

| File | Nội dung | Số dòng |
|---|---|---|
| `np_play_reviews_japanese.csv` | Review Google Play của 20 app học tiếng Nhật (13 app chỉ-cho-Nepal + 7 app quốc tế) | 1.424 |
| `np_youtube_comments.csv` | Bình luận trên video dạy tiếng Nhật bằng tiếng Nepali (8 kênh) | 167 |
| `np_reddit_posts.csv` | Bài đăng r/Nepal + r/NepalSocial nhắc tới Nhật/JLPT/JFT | 132 |
| `np_channels_found.csv` | Kênh YouTube + app phát hiện được | — |
| `np_play_reviews.csv` | (rỗng — bị ghi đè bởi lần chạy `--skip-play`; dùng file `_japanese` thay thế) | 0 |

## Script

```
python scripts/collect_np_japanese_voice.py      # Play + YouTube
python scripts/np_reddit_arctic.py               # Reddit qua Arctic Shift
```

## CẢNH BÁO PHƯƠNG PHÁP (bắt buộc đọc trước khi dùng lại)

1. **Tham số `country` của google-play-scraper KHÔNG lọc review theo nước.** Đã kiểm chứng: `com.mazii.dictionary` với `lang=en,country=np` và `lang=en,country=us` trả về **20/20 review ID trùng nhau**. Chỉ `lang` mới lọc thật.
2. Vì vậy, tiếng nói người Nepal chỉ được nhận diện bằng 2 cách:
   - (a) **App chỉ phục vụ Nepal** (JFT mock test do Nepal làm, "JLPT IN NEPALI", từ điển Nepali–Nhật) → mọi review đều là người Nepal, kể cả viết bằng tiếng Anh;
   - (b) **Chữ Devanagari + từ khoá riêng tiếng Nepali** hoặc **Nepali viết bằng chữ Latin** (roman-Nepali).
3. **KHÔNG dùng `play_get_reviews` (MCP Play Console) để lọc theo nước** — công cụ đó đang hỏng (trả review toàn cầu rồi dán nhãn nước).
4. Reddit: `reddit.com` và `old.reddit.com` trả **HTTP 403** từ môi trường này; PullPush trả **HTTP 429**. Đường đi được là **Arctic Shift** (`arctic-shift.photon-reddit.com`) — nhưng cũng rate-limit nếu gọi dày. `/comments/search` chưa lấy được (treo/timeout) → chỉ có bài đăng, chưa có bình luận.
5. TikTok: yt-dlp lấy được video nhưng **không trả về bình luận** (`comments` rỗng dù `comment_count` > 0) — giống giới hạn đã gặp ở bộ Myanmar.
6. Mẫu Reddit lệch mạnh về người Nepal biết tiếng Anh, đô thị, có mặt trên mạng phương Tây — KHÔNG đại diện cho người học ở trường tiếng.

## Đối chiếu App Store Connect (Mazii iOS, territory NPL)

Toàn bộ lịch sử: **2 review**, cả hai năm 2024, cả hai 5 sao, nội dung gần như trống ("Awesome / Perfect apps to learn Japanese." và một review 2 ký tự).
