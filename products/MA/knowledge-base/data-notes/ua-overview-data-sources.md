# Data Notes — Nguồn số cho báo cáo UA Overview của MA (không cần Power BI)

> **Cập nhật:** 28/10/2026 | **Nguồn:** phiên dựng UA Overview MA ngày 27/10/2026 (Leader MKT – LuongTD), đối chiếu số thật với Business Metrics trên đĩa; chuyển từ memory local vào repo 28/10/2026
> Đọc trước khi dựng lại UA Overview cho MA: định nghĩa số đã đối chiếu khớp, các nguồn đang hỏng ngày 27/10/2026, và cách tách Organic. Định dạng báo cáo: `.claude/skills/ua-leader/references/ua-overview-report-format.md`.

---

## 0. Quyết định phạm vi (27/10/2026)

Báo cáo UA Overview của MA dùng **Play Console + App Store Connect + 4 mạng quảng cáo**, **không dùng Power BI**. Thiếu số Play thì được **ước lượng** (ghi rõ ≈).

## 1. Định nghĩa đã đối chiếu (tuần 11–17/10/2026, 5 market)

- **User tổng iOS** = báo cáo ASC **App Downloads Standard** (First-time + Redownload), khớp TUYỆT ĐỐI Business Metrics (JP 2.349 · VN 2.492 · TW 405 · ID 669 · US 269). Báo cáo "Detailed" bị ngưỡng riêng tư nên thiếu nhiều (TW chỉ 31) — không dùng. Báo cáo ONGOING của Apple chỉ có từ 21/01/2026, nên YoY iOS lấy Business Metrics 2025 trên đĩa.
- **User tổng Android** = Play "Install events" (chênh Business Metrics +8%…+31% theo market). Dữ liệu Play qua MCP `play_get_installs_detail` chỉ tới D−3 → ước lượng cùng thứ 4 tuần trước × tỉ lệ thực/cơ sở các ngày có; sai số thử ngược/ngày: JP 23%, VN 7%, TW 12%, ID 4%, US 14%, Khác 20%.
- **User Ads** = install do mạng báo (ASA + Google + Meta + TikTok, chỉ campaign mục tiêu cài đặt); **Spend** = chi của chúng quy VND. Khớp Business Metrics `User Ads` ±2,3%, `ME Ads Install` ±1,4% (US iOS −4,8%). **User Organic** = User tổng − User Ads.
- **Re, CR:** không có nếu không dùng Business Metrics (báo cáo hiển thị "chưa có").

## 2. Nguồn đang hỏng ngày 27/10/2026 (đã đo)

- **ASC:** chìa `apple-1` (R0PE1MN5CTT6) và `apple-2` trả 401; `apple-3`, `apple-4` ổn. MA thuộc `apple-1`. Chìa dự phòng team key `GU2LH86M24` (issuer `69a6de84-5077-47e3-e053-5b8c7c11a4d1`) đọc được app MA `933081417` và báo cáo analytics; `config/asc-accounts.json` đã đổi `apple-1` sang chìa này (kiểm `git log` của file để biết đã commit chưa) và `asc_pull.py` chạy lại bình thường. MCP `app-store-connect` đọc file này lúc khởi động nên cần restart Claude Code mới hết 401. `apple-2` (S1QEQO8JZOJ2) vẫn 401, chưa có chìa dự phòng.
- **Google Ads:** máy dựng thiếu `config/google-ads-credentials.json` (gitignore) → số Google dừng ở 19/10 (file trên đĩa), phần sau phải ước lượng.
- **Meta:** `meta_ads_pull.py` lỗi Graph code 2 / subcode 1504044 ở chế độ country_only (mọi khoảng 7 ngày) → dùng MCP `meta_get_insights` cấp campaign, khoảng ≤7 ngày, không breakdown; lọc campaign MA bằng `campaign_project_match.matches_project`. `meta_activity_log` lọc `object_id` trả rỗng cho campaign MA.
- **Power BI:** phiên đăng nhập `.secrets/pbi_session_state.json` trống, `--login` cần tương tác — Leader MKT bảo bỏ qua.
- **TikTok:** MA không chi từ 13/08/2026.

## 3. Cách tách Organic cho iOS (đã dùng 27/10/2026)

- **Organic search** = ASC `App Store search` trừ ASA (impressions, taps, installs); phễu Tap/Impression và Install/Tap tính trên phần đó.
- ASC không trả từ khoá tìm kiếm (Source Info trống) và không tách thử nghiệm PPO trong Page Type → không có xếp hạng từ khoá. Thử nghiệm PPO lấy từ API `appStoreVersionExperimentsV2` (VN có "Test SS VN bản mới" 8–21/10 và "SS mới_VN_Default" 3–8/10; sau khi dừng, Tap/Impression và Install/Tap VN không hồi).
- Nhu cầu thương hiệu suy từ ASA Brand impressions.
- Đánh giá sao quá ít mẫu (≤4 lượt/tuần/market) để dùng.

## 4. Android / Play (đã đo 27/10/2026)

- Phễu cửa hàng Play chỉ có đến D−3 (≈18/10), theo nguồn truy cập ở mức toàn cầu; theo nước chỉ có visitors/acquisitions. Từ khoá Play chỉ ở mức toàn cầu.
- Bản xuất GCS của Play trễ ≈5 ngày (ngày 22/10 mới có vào 27/10); kéo bằng `python scripts/play_gcs_pull.py --product MA --period 2026-10 --include store,installs` (file tháng 9 cũ chỉ tới 8/9 nên phải kéo bù).
- Ngày 2/10/2026 Install events toàn cầu vọt 3.594 (thường ≈2.300) làm phồng tuần 27/9 của mọi ô Android → đừng dùng tuần đó làm nền.
- Install events ≈2,1× Daily User Installs (có cài lại, nhiều thiết bị) nên "Organic Android" = Install events − install quảng cáo chỉ là **số dư ồn**: JP Android 21 tuần từ 26/4 trung bình 1.020/tuần (874–1.255); +100 install quảng cáo đi cùng Organic −12, không thấy tín hiệu paid lấn organic → không đề xuất hạ chi vì lý do đó. Search + Explore của Play chỉ ≈15% (16/6–15/7).
- Bảng hợp nhất `paid_unified.pkl` chỉ có Google từ 13/9 — tuần trước đó phải đọc `paid_ads_MA_all_cleaned.csv`.
- Đường chặn: crosstab quốc gia × nguồn (xuất giao diện) cần phiên Brave trong `.secrets/play_console_auto_profile` (máy dựng trống, đường dẫn Brave mặc định là của Windows, Google đòi 2FA); Play Developer Reporting API (crash/ANR) chưa bật cho GCP project; `play_get_reviews` JP trả 0.

## 5. Ví dụ đã loại khỏi "vấn đề" (calibration cho ngưỡng ≥15% + ≥100 user/tuần)

Tuần 18–24/10/2026: JP iOS và Khác iOS organic −25% / −39% chỉ vì tuần liền kỳ 11–17/10 bị Meta JP đẩy cao → ghi "Không có vấn đề".

## 6. Cách dùng

Chạy lại báo cáo MA thì đi thẳng ASC Standard + Play MCP + `asa_pull`/Meta MCP; đối chiếu lại với Business Metrics trên đĩa trước khi tin số; kiểm xem các nguồn ở §2 đã được sửa chưa.
