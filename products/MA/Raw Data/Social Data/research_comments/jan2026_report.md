# Facebook comments JAN 2026 — public/no login

- Thời điểm cập nhật: 2026-08-13T14:19:55+07:00
- Đã xử lý: **17 of 17 URLs**
- Tổng comment hiện có trong CSV: **1024**
- De-dup: `(post_id, commenter_name, comment_text)`.

## Kết quả theo URL

- https://www.facebook.com/1115234413954614/posts/1338836498261070 — got **272 of 210 announced**; 73.0s; count stopped growing for 3 consecutive tries; expand clicks=12.
- https://www.facebook.com/1115234413954614/posts/1344508477693872 — got **173 of 123 announced**; 117.0s; count stopped growing for 3 consecutive tries; expand clicks=38.
- https://www.facebook.com/1115234413954614/posts/1343391534472233 — got **98 of 85 announced**; 32.2s; count stopped growing for 3 consecutive tries; expand clicks=9.
- https://www.facebook.com/1115234413954614/posts/1343752061102847 — got **0 of 58 announced**; **blocked on public/no-login surface** after initial attempt + retry. Chrome/Playwright resolved the requested URL but Facebook displayed `This content isn't available`; no public comment count, comment DOM, or caption. Fallbacks: `mbasic` blocked (HTTP 400), `m` blocked (HTTP 400), post embed blocked (HTTP 400).
- https://www.facebook.com/1115234413954614/posts/1343881134423273 — got **62 of 41 announced**; 35.6s; count stopped growing for 3 consecutive tries; expand clicks=14.
- https://www.facebook.com/1115234413954614/posts/1340650581412995 — got **44 of 37 announced**; 19.5s; count stopped growing for 3 consecutive tries; expand clicks=3.
- https://www.facebook.com/1115234413954614/posts/1343919257752794 — got **32 of 33 announced**; 19.9s; count stopped growing for 3 consecutive tries; expand clicks=5.
- https://www.facebook.com/1115234413954614/posts/1337519071726146 — got **41 of 31 announced**; 25.5s; count stopped growing for 3 consecutive tries; expand clicks=8.
- https://www.facebook.com/1115234413954614/posts/1344234537721266 — got **58 of 28 announced**; 35.1s; count stopped growing for 3 consecutive tries; expand clicks=13.
- https://www.facebook.com/1115234413954614/posts/1343356964475690 — got **29 of 26 announced**; 15.9s; count stopped growing for 3 consecutive tries; expand clicks=2.
- https://www.facebook.com/1115234413954614/posts/1341951017949618 — got **34 of 25 announced**; 19.6s; count stopped growing for 3 consecutive tries; expand clicks=7.
- https://www.facebook.com/1115234413954614/posts/1343913841086669 — got **39 of 25 announced**; 19.4s; count stopped growing for 3 consecutive tries; expand clicks=5.
- https://www.facebook.com/1115234413954614/posts/1336335841844469 — got **45 of 23 announced**; 26.0s; count stopped growing for 3 consecutive tries; expand clicks=11.
- https://www.facebook.com/1115234413954614/posts/1341761911301862 — got **27 of 20 announced**; 16.7s; count stopped growing for 3 consecutive tries; expand clicks=5.
- https://www.facebook.com/1115234413954614/posts/1343450571132996 — got **42 of 19 announced**; 33.6s; count stopped growing for 3 consecutive tries; expand clicks=12.
- https://www.facebook.com/1115234413954614/posts/1342676917877028 — got **22 of 16 announced**; 18.6s; count stopped growing for 3 consecutive tries; expand clicks=6.
- https://www.facebook.com/122113911560818981/posts/122150854094818981 — got **6 of 6 announced**; 11.8s; count stopped growing for 3 consecutive tries; expand clicks=0.

**Total comments scraped: 1024.**

## Blocked / unavailable

- `1343752061102847`: blocked as documented above. Authenticated browser/API paths were not tried because this pass explicitly prohibits login; no CAPTCHA, signing protection, or authentication was bypassed.
