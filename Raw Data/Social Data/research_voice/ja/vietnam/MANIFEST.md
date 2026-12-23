# Vietnam Japanese-Labor-Migration YouTube Voice Manifest

- Generated at: 2026-10-27
- Scope: public YouTube comments only; no login; no CAPTCHA/security bypass.
- Output directory: `Raw Data/Social Data/research_voice/ja/vietnam/`

## Method

- Tool: `yt-dlp` (PATH), public `ytsearch` + `--write-comments --skip-download --ignore-no-formats-error`, `extractor-args "youtube:max_comments=80,80,all,1;player_client=web"`.
- Search queries: "cuộc sống thực tập sinh Nhật Bản", "du học sinh Nhật Bản cuộc sống thật", "xuất khẩu lao động Nhật Bản", "kỹ năng đặc định Nhật Bản", "học tiếng Nhật thực tập sinh" (8 kết quả/truy vấn).
- Lọc kênh: loại agency/consultancy/trung tâm rõ ràng (vd kênh tên "JOBNHATBAN.COM", "Nhân Lực Akane", "Văn phòng luật hành chính", "Ikigai Jsc", các kênh dạy online thương hiệu) theo quy tắc exclusion ở `knowledge-base/vertical/ja/tiktok-booking-vn-id-japan-life.md`; giữ kênh vlog cá nhân/đời sống thật.
- Lọc comment: có ký tự tiếng Việt có dấu + có dấu hiệu lời kể cá nhân (mình/tôi/em/hỏi/cảm ơn...) + loại pattern rao vặt/liên hệ (zalo, sdt, inbox, link...).

## Re-run

```bash
yt-dlp "https://www.youtube.com/watch?v=<ID>" --write-comments --skip-download --ignore-no-formats-error \
  --extractor-args "youtube:max_comments=80,80,all,1;player_client=web" -o "%(id)s.%(ext)s"
```

## Kết quả

- 15 video chọn (vlog cá nhân, loại brand/agency), 14/15 ra comment (1 video 0 comment do tắt bình luận hoặc không công khai).
- Raw comments tải về: 817 (trước lọc).
- Sau lọc tiếng Việt + firsthand + loại spam: **300 dòng** → `vn_youtube_comments.csv`.
- Cột: `channel, video_title, video_url, comment_vi, comment_en, likes, date` (comment_en để trống — chưa dịch máy, khác Myanmar manifest có máy dịch sẵn).

## Known gaps

- `comment_en` chưa được dịch máy (khác Myanmar — nếu cần bản tiếng Anh song song, chạy dịch riêng).
- Bộ lọc spam dùng chuỗi `"0"` hơi rộng (loại cả comment có số 0 bất kỳ, ví dụ năm "2026") — thiên về loại bỏ quá tay (an toàn hơn lọt rác), không gây sai lệch nội dung giữ lại.
- 1 video (`LgxSXx3I2MU`, kênh "aoi") không trích được comment nào.
