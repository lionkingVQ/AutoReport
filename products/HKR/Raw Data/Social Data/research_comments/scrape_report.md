# Báo cáo scrape Facebook — Riki Nihongo

- Thời gian chạy: 2026-08-18T09:10:08.959964+07:00
- Cửa sổ: 2026-05-15 đến 2026-08-17 (inclusive), Asia/Ho_Chi_Minh
- Bài trong cửa sổ: **6**
- Tổng permalink công khai quan sát được: 14
- Coverage có ngày parse được: 2026-08-13T09:09:04.989217+07:00 → 2026-08-17T17:09:04.989217+07:00

## Đánh giá completeness

**Không chứng minh được feed đầy đủ.** Số 0 (nếu có) chỉ có nghĩa là không có bài trong tập bài mà bề mặt công khai trả về; không phải bằng chứng fanpage không đăng bài.
Các feed công khai quan sát được dừng ở login wall/cụm bài gần nhất và không cung cấp cursor để đi tới tháng 1.

## Bài gần cửa sổ

- Trước cửa sổ: không quan sát được
- Sau cửa sổ: không quan sát được

## Capability map

- `mbasic_http` — **blocked** — HTTP 400; final=https://mbasic.facebook.com/heykorea.kr; bytes=3676; title=Error Facebook
- `mbasic_posts_http` — **blocked** — HTTP 400; final=https://mbasic.facebook.com/heykorea.kr/posts; bytes=3676; title=Error Facebook
- `mobile_http` — **blocked** — HTTP 400; final=https://www.facebook.com/heykorea.kr?_rdr; bytes=1542; title=Error
- `mobile_posts_http` — **blocked** — HTTP 400; final=https://www.facebook.com/heykorea.kr/posts?_rdr; bytes=1542; title=Error
- `desktop_http` — **blocked** — HTTP 400; final=https://www.facebook.com/heykorea.kr; bytes=1542; title=Error
- `desktop_posts_http` — **blocked** — HTTP 400; final=https://www.facebook.com/heykorea.kr/posts; bytes=1542; title=Error
- `mbasic_browser` — **blocked** — HTTP 200; final=https://www.facebook.com/login/?next=https%3A%2F%2Fmbasic.facebook.com%2Fheykorea.kr&refsrc=deprecated&__mmr=1&_rdr; cards=0; redirected to public login gate
- `mobile_browser` — **works** — HTTP 200; final=https://www.facebook.com/heykorea.kr/; cards=1; public feed ended at login wall
- `desktop_posts_browser` — **works** — HTTP 200; final=https://www.facebook.com/heykorea.kr/; cards=1; public feed ended at login wall
- `desktop_page_browser` — **works** — HTTP 200; final=https://www.facebook.com/heykorea.kr; cards=1; public feed ended at login wall
- `desktop_videos_browser` — **works** — HTTP 200; final=https://www.facebook.com/heykorea.kr/videos; cards=10
- `page_plugin_browser` — **works** — HTTP 200; final=https://www.facebook.com/plugins/page.php?href=https%3A%2F%2Fwww.facebook.com%2Fheykorea.kr&tabs=timeline&width=500&height=1000&show_facepile=false; cards=4

## Ràng buộc tuân thủ

Chỉ đọc bề mặt public; không đăng nhập, không vượt CAPTCHA/consent, không gọi private API. Request được chạy tuần tự với khoảng nghỉ.
