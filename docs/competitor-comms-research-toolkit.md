# Nghiên cứu truyền thông đối thủ bằng ảnh/video thật — chuỗi lệnh, công cụ tự dựng, bẫy đã đo

> **Loại:** Vận hành (bản đồ công cụ + bẫy đã đo)
> **Cập nhật:** 29/10/2026 | **Nguồn:** ghi chú phiên làm việc của LuongTD (15/10/2026), đối chiếu với repo 28–29/10/2026; báo cáo mẫu `products/AA/Reports/Competitors/all/2026/10/all_competitors_all_20261015_comms-lake-pigment-colora-colorpop_2026-04_2026-10.md` | **Yêu cầu bởi:** Leader MKT - LuongTD
> Đọc khi: làm nghiên cứu kênh, nội dung, quảng cáo của đối thủ mà phải XEM ảnh và video thật, hoặc sắp viết lại công cụ kéo Instagram, Meta Ad Library, video.

---

## 1. Nguyên tắc

- **Xem thật, không đoán từ caption** (Leader MKT - LuongTD yêu cầu trong nghiên cứu 13–15/10/2026): mỗi nhận định về nội dung, thông điệp, quảng cáo của đối thủ dựa trên ảnh / khung hình video đã mở xem, chữ trên màn hình (OCR) và lời thoại (whisper); caption và số tương tác chỉ là lớp phụ. Báo cáo mẫu dán nhãn bằng chứng theo thang riêng của loại báo cáo này: T1 = tự xem hình/video · T2 = số liệu/caption lấy từ nền tảng · T3 = bên thứ ba · T4 = suy luận (mọi câu “hãng nhắm ai” là T4). Thang này KHÁC Cổng 2 của `.claude/skills/_shared/analysis-integrity.md` (bản ghi cài đặt / chỉ số / lời kể / suy diễn) — ghi rõ thang nào khi viết báo cáo.
- **Không dùng Sensor Tower / AppTweak** (CLAUDE.md §Dữ liệu & chất lượng đầu ra). Báo cáo mẫu cũng không có số tải, doanh thu, chi tiêu quảng cáo; huy hiệu số tải do chính hãng hiển thị (ví dụ “10M+” trên Google Play) không dùng làm số liệu.
- **Chỉ nguồn công khai, không đăng nhập**: Graph API `business_discovery` (chỉ đọc), yt-dlp, Meta Ad Library, trang web và trang App Store công khai.

## 2. Chuỗi lệnh đã có trong repo

| Việc | Lệnh | Giới hạn so với bản tự dựng ở mục 3 |
|---|---|---|
| Số công khai + bài gần nhất của account IG đối thủ | `python scripts/meta_organic_voice.py compet --usernames a,b --media 12` (`--probe`: chỉ kiểm username đọc được) | một trang `--media N`; không phân trang, không `--since`, không tải ảnh |
| Một bài TikTok / Instagram / Facebook / Threads công khai → chữ + ảnh | `python scripts/social_extract.py <URL> --download-dir <thư mục>` | từng URL một; không liệt kê cả profile |
| Quảng cáo đối thủ đang chạy (Meta Ad Library + TikTok Creative Center) | `python scripts/competitor_ads_library_pull.py --product <MÃ> --meta "từ khoá:US" --must-match "<regex>"` | chỉ video, chỉ đang chạy, cuộn cố định 5 lần |
| Một video → khung hình 1 fps + OCR + lời thoại (faster-whisper `small`, CPU) | `python scripts/meta_ads_creative_extract.py --video <file> --market US` (hoặc `--permalink <URL>`) | một video mỗi lệnh, nạp lại model mỗi lần, không có bảng khung hình |
| Bảng ảnh để mở xem | `python scripts/social_contact_sheet.py --mode read` | đọc manifest do `meta_organic_harvest.py` sinh cho kênh của mình; chưa có bước tạo manifest cho ảnh đối thủ |

yt-dlp, ffmpeg, Tesseract và model whisper do `python setup.py` dựng sẵn ở `tools/` (không bước thủ công).

## 3. Chỉ có ở máy LuongTD — bộ `_tk` trong scratchpad

Thư mục `products/AA/scratchpad/comms-research-20261013/_tk/` bị `.gitignore` (dòng `scratchpad/`) và chưa từng vào lịch sử git nên máy khác không có. Báo cáo IMC 17/10/2026 (`products/AA/Reports/Competitors/all/2026/10/all_competitors_all_20261017_imc-blue-ocean-lake-pigment-colora-colorpop_2026-04_2026-10.md`, dòng 1531 và 1602) đã viện dẫn `web_shot`, người đọc ở máy khác không tìm thấy công cụ đó. Đọc 28–29/10/2026: còn đủ 9 công cụ dưới đây.

| Công cụ | Làm gì | Repo đã có |
|---|---|---|
| `ig_pull.py` | Graph API `business_discovery` cho một username: hồ sơ + bài (phân trang tới `--max`, lọc `--since`) → `profile.json`, `posts.json`, `posts.csv`, `reel_urls.txt`; tải ảnh bài mới nhất (`--download-recent`, mặc định 80), bài tương tác cao nhất (`--download-top`, mặc định 30), từng slide carousel, ảnh bìa reel; `--light` bỏ `children{}`; gặp mã 4/17/32/613 thì chờ 75 giây rồi thử lại, tối đa 14 lần | Một phần: `meta_organic_voice.py compet` (một trang, chỉ chỉ số) |
| `ig_stats.py` | Thống kê bằng code từ `posts.json`: nhịp đăng theo tháng, cơ cấu loại bài, like/comment trung vị, top 15 bài, top hashtag, số bài chứa từng nhóm từ khoá trong caption (cờ thô, không thay việc nhìn ảnh) | Chưa có cho feed đối thủ |
| `img_sheets.py` | Ghép ảnh thành bảng có đánh số (12 bài mỗi tờ) kèm `index.csv` tra ngược ngày, loại, like, permalink; hoặc bảng từ danh sách ảnh bất kỳ | Một phần: `social_contact_sheet.py` (kênh mình) |
| `vid_pull.py` | yt-dlp không đăng nhập: một URL, một danh sách, hoặc `--profile` (liệt kê N video mới nhất rồi tải, ≤ 720p) → `<id>.mp4`, `<id>.info.json`, `index.csv`; lỗi in nguyên văn | Một phần: `meta_ads_creative_extract.py --permalink` tải một video; chưa có danh sách/profile |
| `vid_digest.py` | Mỗi video → bảng khung hình 4×3 có mốc giây (khung đầu ≈0,3 giây và khung gần cuối), OCR từng khung (Tesseract `eng`), lời thoại faster-whisper `small` CPU int8 có lọc VAD → `digest.md`, `digest.json`; `--videos` chạy theo lô, nạp model một lần | Một phần: `meta_ads_creative_extract.py` |
| `adlib_pull.py` | Meta Ad Library theo `--fb-page` (tự dò page id), `--page-id` hoặc `--q`; `--status` (all, active, inactive), `--media` (all, video, image); cuộn tới khi hết thẻ hoặc `--max-cards`; đọc banner số kết quả, nhà quảng cáo, ngày bắt đầu, trạng thái, chữ quảng cáo, CTA, link; tải mp4/ảnh → `ads.csv`, `ads.json`, `page_header.txt` | Một phần: `competitor_ads_library_pull.py` |
| `web_shot.py` | Playwright chụp trang web công khai, cắt lát dọc ≈1.600 px (tối đa `--max-slices`, mặc định 6; `--mobile`), lưu `text.txt` và `links.json` | Chưa có |
| `appstore_assets.py` | iTunes Lookup chính thức của Apple (không phải Sensor Tower/AppTweak): mô tả, ghi chú phiên bản, icon, toàn bộ ảnh iPad + iPhone, bảng ảnh | Chưa có công cụ chung (chỉ script riêng của một nghiên cứu GTM) |
| `ig_usage.py` | Đo mức dùng hạn mức app Meta qua header `X-App-Usage`: thoát 0 nếu cả `call_count`, `total_time`, `total_cputime` dưới ngưỡng (mặc định 70), thoát 1 nếu cao hoặc không đọc được số đo | Chưa có (chưa có mã nào trong `scripts/` đọc header `X-App-Usage`) |

Đừng chép nguyên sang `scripts/`: các file ghi cứng đường dẫn tuyệt đối ổ D (vi phạm `.claude/rules/portability-dev.md` mục 2) và ghi ra thư mục scratchpad. Xem mục 5.

## 4. Bẫy đã đo

- **yt-dlp không đăng nhập** — **Loại:** Observation | **Độ tin:** 🟡 Likely. Lượt 13–15/10/2026 tải được video TikTok, YouTube (kể cả Shorts) và reel Instagram công khai của đối thủ: báo cáo mẫu ghi 94–167 video đã xử lý (khung hình + OCR + lời thoại) cho mỗi hãng, 4 hãng. Không ổn định: 14/09/2026 permalink Instagram của creative quảng cáo bị trả “login required / rate-limit reached” (đầu file `scripts/meta_ad_videos_pull.py`); liệt kê profile TikTok không đủ (một hãng: 16/51 video không liệt kê được). Chưa chạy lại 29/10/2026 vì cần mạng — kiểm bằng cách tải thử một reel công khai bằng `tools/bin/yt-dlp.exe`. Gặp lỗi thì ghi lý do nguyên văn rồi thử đường khác, không kết luận “không tải được” (CLAUDE.md §Cổng BLOCKED).
- **Hạn mức Meta khi kéo Instagram**: xem `.claude/skills/extractor/references/source-registry.md` mục 8, gotcha “Hạn mức theo giờ của CẢ APP Meta”.
- **Meta Ad Library qua giao diện web**: xem mục `competitor_ads_library_pull.py` trong `scripts/README.md` (page id → 0 thẻ; truy vấn mã khuyến mãi → nhiễu; 0 thẻ chưa chứng minh không có quảng cáo).

## 5. Việc còn mở

- Bộ ở mục 3 chưa vào `scripts/` nên máy khác không dùng được. Muốn dùng lại thì chuyển có kiểm soát, đừng chép nguyên: (1) bỏ đường dẫn tuyệt đối ổ D (`.claude/rules/portability-dev.md` mục 2) — dùng `Path(__file__)`, `tools/bin/` và bộ giải `scripts/product.py` cho thư mục ra; (2) thêm `--product` (strict_product_scope đang bật) và ghi vào `products/<MÃ>/Raw Data/…` thay vì thư mục scratchpad; (3) đăng ký vào `scripts/README.md` (và `config/pull_tools.json` nếu kéo định kỳ).
- Thứ tự đề xuất theo khoảng trống so với repo: đo hạn mức `X-App-Usage` (ngắn nhất, chặn lỗi đã xảy ra 14/10) → Ad Library theo nhà quảng cáo / ảnh / cuộn tới hết, kèm nhà quảng cáo đối chứng → kéo feed IG có phân trang + tải ảnh → digest video theo lô kèm bảng khung hình → `web_shot`. Quyết định đưa vào `scripts/` thuộc Leader MKT - LuongTD (người duy trì repo).
