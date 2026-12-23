---
paths:
  - "scripts/**"
  - "Raw Data/**"
  - "products/*/Raw Data/**"
---

# Commands Cookbook — cú pháp script + ETL khi nhận data mới

> Path-scoped rule — tự nạp khi Claude đụng `scripts/**` hoặc `Raw Data/**`. Tách cú pháp lệnh ra khỏi CLAUDE.md core để giữ core gọn + tránh drift khi script đổi flag. Guardrail hành vi (BẮT BUỘC chạy `extract_bm_period`, luôn `filter_data` trước) vẫn sống ở `CLAUDE.md §Dữ liệu & chất lượng đầu ra` + `.claude/skills/_shared/data-sourcing-contract.md`.
>
> **`{PROJECT}` trong mọi tên file dưới đây** = mã dự án đang chạy, đọc từ `config/projects.json` (`default_project`) hoặc biến môi trường `PROJECT_CODE`. Script tự thay; khi gõ tay thì thay bằng mã thật.

---

## Common Commands

```bash
# Chìa khoá / ID tài khoản THEO SẢN PHẨM — đọc TRƯỚC khi pull hoặc gọi MCP nền tảng, đừng dò chìa
python scripts/data_access.py --product <MÃ>                 # từng nguồn: chìa nào, ID nào, lệnh nào, data tới ngày nào
python scripts/data_access.py --product <MÃ> --source asc    # một nguồn, đủ bẫy + danh sách tài khoản mà token thấy
python scripts/data_access.py --products active              # bảng sản phẩm × nguồn: OK · sẵn · KEY? · — · !! · n/a
python scripts/data_access.py --product <MÃ> --write         # sinh lại products/<MÃ>/product-info/data-access.md (sau khi sửa projects.json)
python scripts/data_access.py --check                        # cổng: khai báo ↔ chìa (orgId, ID có trong token, đường dẫn file) ↔ thẻ chữ
# Công thức từng nguồn: config/data_access.json. ID/chìa RIÊNG sản phẩm khai ở config/projects.json (asc_account, asa_credentials,
# ga4_sa_key, meta_ad_account, tiktok_advertiser_id, google_ads_accounts, singular_apps, admin_db_credentials…).
# `CHƯA NỐI` = sản phẩm không có nguồn đó → báo bản đồ năng lực, KHÔNG thử chìa của sản phẩm khác. Biết thêm chìa/ID/bẫy
# → khai vào projects.json (trường định danh hoặc `_note_<nguồn>`) rồi `--write`, cùng lượt commit.

# Retention offer / retention message iOS (quy tắc: knowledge-base/methodology/store-pricing-operations.md §7)
# "giảm X%" LUÔN là so với GIÁ GỐC (gói base_ cùng chu kỳ), không phải giá hiện hành. Mã + tên offer KHÔNG dùng lại được sau khi xoá → chạy thử trước.
python scripts/asc_retention_offers.py --product <MÃ> list --period yearly
python scripts/asc_retention_offers.py --product <MÃ> create --period yearly --mode pay_up_front --duration ONE_YEAR --offer-id <mã> --reference-name "<tên>" --discount-pct 30 [--apply]
python scripts/asc_retention_offers.py --product <MÃ> message --period yearly --name "1Y retention offer" --copy-from "1M retention offer" [--apply]

# ASO store push iOS/Android
node scripts/play_push_screenshots.mjs --mode push --shots-root Finalized/aso/play --locales th,ko-KR --metadata-locale th --metadata-brief "Reports/ASO/th/2026/07/th_aso_all_YYYYMMDD_production-brief_2026-07.md" --json
node scripts/asc_push_version_screenshots.mjs --version 6.8.42 --locales th,ko --shots-root Finalized/aso/apple --probe-locales my,my-MM,ne,ne-NP --log Finalized/aso/_logs/ios-mainlisting-screenshots_YYYYMMDD-HHMMSS.json
node scripts/asc_push_appinfo_name_subtitle.mjs --version 6.8.42 --locales th,ko --from-brief "Reports/ASO/*/2026/*/*_production-brief_*.md" --log Finalized/aso/_logs/ios-appinfo-name-subtitle_YYYYMMDD-HHMMSS.json

# Paid ads — cây phân rã funnel 1 lệnh (KHÔNG gõ python tay khi phân tích)
python scripts/google_ads_funnel_decomp.py --market JP --period 2026-06 --compare both --by-network
python scripts/meta_ads_funnel_decomp.py --market JP --period 2026-06 --compare both --by-placement --by-campaign
python scripts/meta_ads_funnel_decomp.py --market VN --period 2026-07-01:2026-07-22 --compare pop --non-install
# Meta: period = YYYY-MM | YYYY-Qn | YYYY | YYYY-MM-DD:YYYY-MM-DD; IPM-first (CPI = CPM ÷ IPM), đơn vị VND

python scripts/tiktok_ads_funnel_decomp.py --market all --period 2026-07-01:2026-07-22 --compare pop --by-placement --by-objective
# TikTok: tách install vs non-install (conversion = event của objective), hook 2s thật, Pangle tách riêng

python scripts/asa_funnel_decomp.py --market JP --period 2026-06 --compare both --by-type --by-campaign
python scripts/asa_funnel_decomp.py --market JP --period 2026-06-15:2026-07-12 --by-keyword
# ASA: phễu Impression→Tap→Install, yield chuẩn = Install/Impr (KHÔNG dùng tap→install — có thể >100%), đơn vị USD

# ASA cấp DANH MỤC nhiều app cùng tài khoản (SOV + chồng lấn keyword giữa các app cùng nhà)
python scripts/asa_portfolio_pull.py --apps MJ,TJ,MA,HJ --start 2026-04-01 --end 2026-08-16
python scripts/asa_portfolio_pull.py --apps MJ,TJ,MA,HJ --start 2025-04-01 --end 2025-08-16 --stages campaign_daily,keywords --label yoy
python scripts/asa_portfolio_analyze.py --apps MJ,TJ,MA,HJ --window 2026-04-01_2026-08-16 --compare-window 2025-11-14_2026-03-31 --yoy-window 2025-04-01_2025-08-16
python scripts/asa_category_sov.py --product MA --apps MJ,TJ,MA,HJ --window 2026-05-25_2026-08-22 \n    --compare-window 2026-02-24_2026-05-24 --yoy-window 2025-05-25_2025-08-22
# SOV + hành động bid theo NHÓM TỪ KHOÁ (nhóm ngôn ngữ của truy vấn × nhóm ý định). Bộ luật gom nhóm ở
# config/keyword_taxonomy.json → portfolio_categories (3 bước gán ngôn ngữ: gọi tên → thuật ngữ riêng → brand).
# Ghi Portfolio/Audited/asa-category/: sov_by_{category,popularity,market} · overlap_by_{keyword,searchterm}
# · whitespace · bid_actions. So kỳ CHỈ tính trên tập truy vấn có ở CẢ HAI kỳ (Apple chỉ trả truy vấn mình
# có hiển thị ⇒ hai kỳ hai rổ khác nhau; bình quân mỗi kỳ trên rổ riêng rồi so là so hai thứ khác nhau).
# Bậc phổ biến 1-5 KHÔNG phải lượt tìm → xuất riêng từng bậc, không trộn thành trọng số.
python scripts/asa_category_report.py --window 2026-05-25_2026-08-22 --new   # tạo file chữ của kỳ
python scripts/asa_category_report.py --window 2026-05-25_2026-08-22          # dựng trang nội bộ
python scripts/asa_category_report.py --window 2026-05-25_2026-08-22 --artifact  # bản phát hành artifact
# Trang định kỳ: CẤU TRÚC KHOÁ trong code (7 tab), chữ của từng kỳ ở Portfolio/Reports/Visual/_notes/.
# Muốn ra kỳ mới: chạy asa_category_sov.py cho kỳ đó rồi chạy lệnh này — KHÔNG dựng lại bảng/biểu.
# Nghiệm thu: python scripts/visual_lint.py --html <file> [--shots <dir>] (0 FAIL mới giao).
# Lọc theo MÃ APP APPLE (adamId đọc từ config/projects.json), KHÔNG theo tên campaign → không lọt
# campaign đặt tên cũ. Thêm 2 nguồn asa_pull.py chưa có: search term thực tế + bid hiện hành.
# Impression Share gộp nhiều app × nhiều thị trường trong 1 báo cáo (granularity DAILY, chunk 30 ngày;
# MONTHLY bị Apple từ chối cho custom-report). Ghi Raw Data/UA/Paid Ads/ASA Portfolio/ + Audited/asa-portfolio/
# Stage `searchterms`/`keywords` với --granularity MONTHLY đòi --start ĐÚNG NGÀY 1 của tháng, không thì
# mọi campaign trả HTTP 400 và file ra 0 dòng. Cửa sổ lệch ngày → dùng DAILY rồi tự gộp (granularity chỉ
# đổi cách chia thời gian, tổng cả cửa sổ vẫn đúng bằng nhau).
# — KHÔNG đụng file do asa_pull.py sở hữu. Nhãn brand nội bộ/đối thủ khai ở config/asa_portfolio.json.
# Cạm bẫy khi đọc: so CPI giữa 2 app trên cùng keyword CHỈ hợp lệ khi cả hai ≥$50 chi và ≥20 tải mới
# VÀ app nhỏ ≥20% chi của keyword — app chi lẻ chỉ nhặt phần hiển thị rẻ nên CPI của nó thấp giả tạo.

# Báo cáo DANH MỤC UA (cấp Manager/CMO) — 3 tab + bộ chọn nhóm ngôn ngữ, khuôn KHOÁ CỨNG
python scripts/ua_portfolio/run.py --period 2026-07 --new        # tạo sổ chữ của kỳ rồi điền
python scripts/ua_portfolio/run.py --period 2026-07 --artifact   # dựng trang + bản artifact + cổng 3 tầng
python scripts/ua_portfolio/run.py --period 2026-07-01:2026-07-31 --fast   # cổng bỏ tầng mở trình duyệt
python scripts/ua_portfolio/gate.py --period 2026-07             # chạy lại cổng trên trang đã dựng
python scripts/ua_portfolio/selftest.py --period 2026-07         # 82 phép đục lỗ, cổng phải đỏ ĐÚNG CHỖ
# TRANG BỔ TƯƠNG TÁC (file riêng, artifact riêng — trang tĩnh giữ luật "tắt JS vẫn đọc được"):
python scripts/ua_portfolio/run.py --period 2026-07 --interactive --artifact
python scripts/ua_portfolio/explore.py --period 2026-07 --check          # chỉ đối soát số, không dựng trang
python scripts/ua_portfolio/explore_gate.py --period 2026-07             # 39 phép (đường bổ bấm thật, mọi sân của trang)
python scripts/ua_portfolio/run.py --period 2026-07 --interactive --artifact --stages arppu  # trang MỘT sân (ua|biz|arppu)
python scripts/ua_portfolio/explore_selftest.py --period 2026-07         # 219 phép đục lỗ (--fast: 63, bỏ tầng mở trình duyệt)
# Kỷ luật chạy: `--no-dom` (cổng, 7–11 giây) và `--fast` (đục lỗ, 50–57 giây) khi ĐANG SỬA; bản đủ chỉ ở
# cuối pha, và bộ đục lỗ đầy đủ chỉ MỘT lần mỗi pha. Cả hai có `--jobs` (mặc định theo lõi, trần 6).
# KHÔNG có đường ống dữ liệu riêng: đọc ba file lát của scripts/ua_weekly/ cho kỳ đó rồi gộp lên
# (nền tảng × thị trường × nhóm ngôn ngữ × sản phẩm) — chưa có lát thì tự chạy bộ tuần trước.
# Chữ của kỳ: Portfolio/Reports/Visual/_notes/ua-portfolio_<kỳ>.json — mỗi mục quyet_dinh/canh_bao/
# data_gaps BẮT BUỘC có trường `cate` (list mã nhóm hoặc ["ALL"]), thiếu là cổng đỏ · số giả định (chờ
# Market Intelligence): Portfolio/Reports/Visual/_mock/market-intel_<kỳ>.json — có số thật thì XOÁ rồi chạy lại.
# Ghi ra: all_visual_ua_<YYYYMM>_portfolio_<kỳ>.html + artifact_ua_portfolio_* (trang tĩnh) và
# all_visual_ua_<YYYYMM>_portfolio-explore_<kỳ>.html + artifact_ua_portfolio_explore_* (trang bổ).
# Mọi phần trăm tính TRÊN TẬP LÁT GHÉP và kèm mẫu số; cộng thô hai kỳ cho iOS ra "+317% cùng kỳ" (số sai).
# Chặn % còn theo ĐỘ PHỦ (<60% thì in mức tuyệt đối, không in %) — không chặn theo n, vì ở tầng sản phẩm
# 156/156 ô có n<5 và ngưỡng n sẽ xoá sạch đúng tầng đó.
# Quy trình dựng đầy đủ: docs/how-to-build-ua-portfolio-report.md
# Luật khi sửa bộ dựng: .claude/rules/ua-portfolio-report.md

# Meta — 2 file phụ ngoài spine (placement breakdown + kết quả objective non-install)
python scripts/meta_ads_pull.py --extras placement,engagement --start 2026-04-01 --end <today>
# → Raw Data/UA/Paid Ads/Meta/meta_{placement,engagement}_daily_{PROJECT}_<start>_<end>.csv (spine KHÔNG bị đụng)

# TikTok — 3 file breakdown (mỗi lần TikTok chỉ cho 1 chiều: placement | country | platform) + full video metrics
python scripts/tiktok_ads_pull.py --extras placement,geo,platform --start 2026-04-01 --end <today>
# → Raw Data/UA/Paid Ads/TikTok/tiktok_{placement,geo,platform}_daily_{PROJECT}_<start>_<end>.csv
# market/platform trong spine TikTok là SUY TỪ TÊN campaign (platform default Android) → cut platform phải dùng file này

# Trending của X (Twitter) theo thị trường — miễn phí, không tài khoản, không phí API
python scripts/x_trends_pull.py                                   # auto: x → trends24 → getdaytrends
python scripts/x_trends_pull.py --check-sources                   # nguồn nào còn sống (chạy khi nghi số liệu)
python scripts/x_trends_pull.py --source x --markets JP,VN        # ép lấy thẳng từ X
python scripts/x_trends_pull.py --source x,trends24               # số gốc + 24h lịch sử trong 1 lượt
python scripts/x_trends_pull.py --source getdaytrends --from 2026-08-10 --to 2026-08-19   # lấp ngày cũ
python scripts/x_trends_pull.py --list-places                     # 467 vùng X phát hành trend (khai x_woeid)
# → Raw Data/Social Data/x_trends/x_trends_{snapshots,daily}.csv (khử trùng lặp, chạy lại nhiều lần vẫn sạch)
# Nguồn `x` = đường khách của chính x.com (khoá công khai gắn sẵn trong trang web, không gắn tài khoản nào).
#   Cho ảnh chụp HIỆN TẠI, không có lịch sử → muốn dày lịch sử thì chạy theo giờ, hoặc lấy 24 mốc từ trends24.
# X KHÔNG phát hành trend cho Đài Loan (không có trong danh sách 467 vùng) → khai null, script báo ra.
# Mốc giờ là UTC — quy sang giờ địa phương trước khi đối chiếu với lịch đăng bài.

# ═══ XU HƯỚNG THỊ TRƯỜNG (bộ market-trends) — đo THỊ TRƯỜNG đang quan tâm gì, KHÔNG lọc theo sản phẩm ═══
# Lõi dùng chung: scripts/trendkit.py (lược đồ tín hiệu + phân loại chủ đề phổ quát + ghi CSV/manifest).
# Khai báo nguồn theo thị trường: config/market_sources.json · bộ luật chủ đề: config/topic_taxonomy_universal.json
# Mọi puller dùng chung cờ: --markets --out --dry-run --check-sources --pause
python scripts/trendkit.py                                   # tự kiểm lõi (không chạm mạng)

python scripts/news_pull.py --markets <MÃ1,MÃ2>              # tin đầu bảng + RSS từng toà soạn
python scripts/news_pull.py --markets VN --topics WORLD,BUSINESS,SPORTS
python scripts/news_pull.py --markets JP --query "..." --from 2026-08-01 --to 2026-08-20
python scripts/news_pull.py --check-sources                  # feed nào sống/chết, kèm lỗi nguyên văn
# Trần cứng 100 bài/truy vấn — truy vấn 1 NGÀY cũng trả 100. Chạm trần thì script tự cắt lát nhỏ hơn;
# vẫn 100 thì ghi ">=100, không đo được", KHÔNG báo 100 như số thật.

python scripts/wikipedia_trends_pull.py --markets <MÃ1,MÃ2>  # top bài xem nhiều nhất theo NGÀY
python scripts/wikipedia_trends_pull.py --markets JP --articles "A,B" --from 2026-01-01 --to 2026-08-01
# Cắt theo NGÔN NGỮ, không theo NƯỚC. Chuỗi theo bài BẮT BUỘC agent=user — all-agents thổi +27..44% vì bot.

python scripts/youtube_trends_pull.py --markets VN,JP        # bảng video thịnh hành theo nước
python scripts/reddit_trends_pull.py --markets VN,US         # bảng nóng cộng đồng theo subreddit khai trong config
python scripts/reddit_trends_pull.py --world-only --sorts hot # nền toàn cầu r/popular + r/all
# Đường lấy: JSON của reddit.com bị 403 → chạy bằng RSS của chính reddit.com (giữ ĐÚNG thứ tự bảng)
#   nhưng hạn mức chỉ ~1 lượt/20-50 giây nên script CHỜ (20s/45s/75s, --rss-patience) → lượt 10 ô mất 5-10 phút.
# PullPush đã ĐỨNG ở ~19/05/2025 (mọi cửa sổ 24-48h trả 0 bài) → thực tế tụt xuống Arctic Shift.
# Đọc số: điểm chỉ tin khi extra_json.score_state = live|recheck; ingest_placeholder để TRỐNG (không phải 0).
#   date_utc = ngày QUAN SÁT bảng (ngày đăng ở extra_json.created_date); trừ dòng pinned_guess=1 (bài ghim) khi đọc top-N.
#   'controversial' chọn mẫu bằng xung đột → cấm dùng cho mọi chỉ số cảm xúc.
python scripts/tiktok_trends_pull.py --markets JP,VN --kinds hashtag,video
# TikTok: khẩu độ khách ẩn danh bị ép còn 3 hashtag + 4 video/nước; creator/song là tập DẪN XUẤT.

python scripts/gdelt_pull.py --markets VN,JP --mode topics --timespan 7d   # tỷ trọng chủ đề trên báo chí (CÓ mẫu số)
python scripts/gdelt_pull.py --markets VN --mode topics --with-raw          # + mẫu số THẬT của nước (nên dùng)
python scripts/gdelt_pull.py --query "..." --mode timeline --from 2026-06-01 --to 2026-08-20
python scripts/gdelt_pull.py --query "..." --mode artlist --markets JP --maxrecords 50  # bài mẫu để đọc chữ
python scripts/gdelt_pull.py --check-sources --markets JP,VN   # mã nước có ra bài không (1 lượt/thị trường)
# Mã nước KHÔNG phải ISO-2: JP→JA, VN→VM, PH→RP, KR→KS. Script tự tra bảng chính thức của GDELT
#   (data.gdeltproject.org/api/v2/guides/LOOKUP-COUNTRIES.TXT, host này không bị giới hạn) — đừng khai tay.
# BẪY MẪU SỐ: % của timelinevol chia cho TỔNG KHO TOÀN CẦU, không phải tổng bài của nước đang cắt
#   (đo: `norm` giống nhau ở `typhoon` và `typhoon sourcecountry:JA`) → chỉ dùng để XẾP HẠNG trong
#   CÙNG một thị trường; muốn so giữa các nước thì bật --with-raw rồi đọc share_in_country_pct.
# Truy vấn TIẾNG ANH vẫn ra báo bản địa (GDELT khớp trên bản dịch máy) → dùng latin, đừng dùng chữ bản địa:
#   `台風` bị trả "keyword that was too short", `容疑者` hợp lệ nhưng 0 mốc dữ liệu.
# 429 của GDELT là XỔ SỐ THEO TẢI (cùng URL lúc 200 lúc 429) → script tự thử lại thưa thớt; cứ để nó chạy.
# GDELT giới hạn 1 truy vấn/5 giây → lượt quét chủ đề chạy vài phút, cứ để nó chạy.

# GỘP TẤT CẢ → bảng xu hướng + báo cáo từng thị trường (bước cuối, chạy sau khi các puller xong)
python scripts/market_trends_build.py --days 7
python scripts/market_trends_build.py --markets VN,JP --days 3 --top 15
python scripts/market_trends_build.py --date 2026-08-21 --no-report
# → Audited/market-trends/{signals_classified,topic_share}_<kỳ>.csv
# → Reports/Research/<market>/<YYYY>/<MM>/..._market-trends_<kỳ>.md  + bản global
# Luật đọc số: tỷ trọng tính RIÊNG từng nguồn (không cộng chung hai bảng khác dân số); mọi tỷ lệ kèm
# mẫu số; mẫu số <30 chỉ ghi số tuyệt đối; hội tụ đa nguồn xét ở TẦNG CHỦ ĐỀ, không ở tầng tên mục.

# FX USD/VND cho quy đổi paid ads (nguồn public keyless, cache Raw Data/FX/)
python scripts/fx_rate.py --date 2026-07-15
python scripts/fx_rate.py --from 2026-07-01 --to 2026-07-15 --avg

# Audit tất cả social platforms
python scripts/audit_all_social.py

# Audit từng platform/market
python scripts/audit_en_fb.py
python scripts/audit_ig_en.py
python scripts/audit_ig_tw.py
python scripts/audit_ig_id.py

# Phân tích chuyên sâu
python scripts/analyze_tw.py
python scripts/analyze_ig_en_v2.py

# Reclassify khi cần chỉnh phân loại
python scripts/reclassify_vn_fb_mazii.py

# Extract BM aggregates per period (BẮT BUỘC dùng cho Leader-MKT decomposition)
# Output TẤT CẢ 32 columns — loại bỏ risk bỏ sót ME columns
# strict_product_scope đang BẬT → mọi lệnh dưới thêm `--product <MÃ>` (hoặc PROJECT_CODE=<MÃ>).
python scripts/extract_bm_period.py --market JP --platform iOS --period 2026-01:2026-02
python scripts/extract_bm_period.py --market VN --all-platforms --period 2026-Q1      # side-by-side iOS/Adr/Web
python scripts/extract_bm_period.py --market JP --platform Adr --period 2025-11:2026-02  # cross-year OK
python scripts/extract_bm_period.py --all-markets --all-platforms --period 2026-01 --format csv --out /tmp/bm.csv
python scripts/extract_bm_period.py --market JP --all-platforms --period 2026-07            # + khối chi phí chung
python scripts/extract_bm_period.py --market JP --platform Adr --period 2026-07 --with-overhead
python scripts/extract_bm_period.py --market JP --all-platforms --period 2026-07 --no-overhead  # tắt khối đó
# Period formats: 2026-01 | 2026-Q1 | 2026 | 2025-11:2026-02
# Derived metrics (Me/Re, CPI, ARPPU, %CR) compute từ sum-aggregate (đúng formula Quality Gate)
#
# CHI PHÍ CHUNG LÀ KHOẢN CẤP THỊ TRƯỜNG — đọc kỹ trước khi cộng:
# `ME Booking` · `ME Branding` · `ME Tool` · `Lương NS` KHÔNG còn nằm trong file thị trường ×
# nền tảng; chúng ở `{PROJECT}_busMetrics_Overhead_<năm>.csv` theo (ngày × thị trường). Vì vậy
# ô của bốn khoản đó trong bảng nền tảng in `— (cấp thị trường)`, KHÔNG in `0`: số 0 đọc thành
# "đo được bằng 0", đúng lớp lỗi đã làm báo cáo mất 20–38% chi phí mà không ai thấy bằng mắt.
# `ME tổng` theo nền tảng = phần quảng cáo (Ads Install + Ads Non-Install + Thuế).
# `--with-overhead` (TỰ BẬT khi `--all-platforms`, tắt bằng `--no-overhead`) in thêm khối
# "Chi phí chung cấp thị trường" + dòng `Me/Re combined`. Đo thật MA·JP·T7/2026: Me/Re ads-only
# 22,43% → combined 24,71%. **Cộng chi phí chung xuống từng nền tảng là nhân ba** (nguồn phát
# cùng một giá trị cho cả 3 nền tảng) — đúng lỗi mà lượt tách file đã gỡ, đừng dựng lại.

# Convert legacy xlsx → CSV in-place (only for Group A pure-data files; doc-style multi-sheet stays xlsx)
# Run when receiving a new xlsx export that needs to enter the CSV-based pipeline.
python scripts/xlsx_to_csv_inplace.py
python scripts/xlsx_cleanup_after_csv.py    # retry deletions if file lock blocked first pass

# Normalize Business Metrics CSVs to 27-col schema + recompute ARPPU=(Re-Admob)/Số đơn
# Also splits {PROJECT}_busMetrics_All_*.csv into per-market × per-platform CSVs (5 core markets + Other).
python scripts/normalize_business_metrics.py

# ═══ BusMetrics: ĐƯỜNG CHUẨN là endpoint (hạt NGÀY) — đường giao diện chỉ còn là ĐƯỜNG LUI ═══
# 1) ĐƯỜNG CHUẨN — powerbi_api_pull.py: hạt do mình khai (luôn NGÀY), kéo cả danh mục trong vài
#    phút, có đối chiếu bắt buộc với tổng cấp dự án của chính Power BI từng tháng (lệch = BÁO ĐỎ).
python scripts/powerbi_api_pull.py --product <MÃ> --start 2026-07-01 --end 2026-07-31
python scripts/powerbi_api_pull.py --product <MÃ> --start 2026-08-01 --end 2026-08-15 --dry-run
python scripts/for_each_product.py --products active -- \
    python scripts/powerbi_api_pull.py --start 2025-06-01 --end 2026-08-15
# → per-market×platform (hạt NGÀY) + {PROJECT}_busMetrics_Overhead_<năm>.csv với BỐN khoản TÁCH
#   RỜI: Date · Thị trường · ME Booking · ME Branding · ME Tool · Lương NS. Ghi là GỘP (upsert)
#   theo Date nên lượt kéo hẹp chỉ thay đúng khoảng --start..--end.
#
# 2) ĐƯỜNG LUI — chỉ khi endpoint hỏng hoặc cần đúng bản xuất giao diện (powerbi_pull.py lái
#    trình duyệt rồi bấm Export; cờ `--parse` của nó gọi thẳng parse_busmetrics_v2.py). `--parse`
#    KHÔNG phải một tuỳ chọn bình thường: nó là bộ ghi hạt THÁNG, xem cảnh báo ngay dưới.
python scripts/parse_busmetrics_v2.py --product <MÃ> --input "Raw Data/Business Metrics/2026/<file>.xlsx" --dry-run
python scripts/parse_busmetrics_v2.py --product <MÃ> --input "Raw Data/Business Metrics/2026/<file>.xlsx"
# Bộ này ghi hạt THÁNG (Month_Year = mùng 1) vào CÙNG tên file mà endpoint ghi hạt NGÀY. Trộn hai
# hạt = dòng tổng-tháng đè lên dòng ngày mùng 1: doanh thu tháng phồng ~1,9× mà SỐ DÒNG KHÔNG ĐỔI
# (đo thật MA·JP·iOS·T7/2026: 563.970.622 → 1.090.835.013), và các cột mới của endpoint (Transfer,
# FO) bị cắt mất. Vì vậy có CỔNG HẠT DỮ LIỆU ở CẢ HAI ĐẦU, và cây BusMetrics hiện nay do đường
# endpoint sinh nên mặc định là cổng SẼ TỪ CHỐI:
#   · `parse_busmetrics_v2.py` — cổng chạy trước khi ghi byte đầu tiên (chạy cả khi --dry-run):
#     cây đích đang ở hạt NGÀY → DỪNG SẠCH, exit 2, không ghi gì.
#   · `powerbi_pull.py ... --parse` — cổng chạy TRƯỚC khi mở phiên trình duyệt, dùng lại đúng hàm
#     soi của parse_busmetrics_v2.py: bị chặn thì biết ngay, không mất công đăng nhập rồi mới biết.
#     Vẫn cần đúng file xlsx bản xuất giao diện → bỏ `--parse`, chỉ tải xlsx, không land.
# Bị cổng chặn thì đổi sang lệnh ở nhóm (1), ĐỪNG tìm cách đi vòng.
# Đường lui tự: bucket country theo view `bm_parse` trong config/markets.json (phần dư → Other);
# tách overhead thành MỘT cột gộp `ME Overhead (Booking+Branding gộp)` — KHÁC schema 4 khoản của
# endpoint, Booking vs Branding không tách được từ bản xuất v2; tính Me/Re, Me/Re NoAdmob, CAC,
# LTV/CAC, LTV/CAC NoAdmob; upsert vào file quý {PROJECT}_busMetrics_{m}_{p}_Q{q}_{year}.csv.

# ═══ CƠ CẤU GÓI BÁN: cũng đi endpoint (hạt NGÀY × SKU, phủ MỌI thị trường) ═══
python scripts/powerbi_api_pkgmix.py --product <MÃ> --start 2025-06-01 --end 2026-08-15
python scripts/powerbi_api_pkgmix.py --product <MÃ> --start 2026-08-01 --end 2026-08-15 --dry-run
python scripts/powerbi_api_pkgmix.py --product <MÃ> --start 2025-06-01 --end 2026-08-15 --verify
python scripts/for_each_product.py --products active -- \n    python scripts/powerbi_api_pkgmix.py --start 2025-06-01 --end 2026-08-15
# → Business Metrics/Sales Package Structure/<năm>/{PROJECT}_salesPkgMix_daily_<năm>.csv
#   Date · Market · Platform · SKU · SubDuration · SubType + 7 chỉ số GIỮ NGUYÊN TÊN NGUỒN:
#   IAP Revenue · Order number · Renew Rev · Refund Rev · Number Refund · Freetrial · Renew User
# HAI CÁI BẪY của nguồn này — sai là số lệch mà KHÔNG có cảnh báo:
#   1. Không lọc dim_currency thì mọi số ra USD (đo T7/2026: 33.675,80 so với 881.770.059,67).
#      Script luôn ép Currency=VND; ai tự gọi endpoint thì phải tự ép.
#   2. `IAP Revenue` của trang "IAP & Transfer" = IAP + TRANSFER, không phải riêng IAP
#      (404.119.361,54 + 477.650.698,13 = 881.770.059,67). Cần tổng doanh thu gồm Admob →
#      đọc `Re` bên BusMetrics, ĐỪNG cộng thêm ở đây.
# Bản xuất giao diện (powerbi_sales_pkg_mix.py) chỉ có 5 thị trường lõi → hụt ~5% doanh thu
# mà bảng không báo (đo T5/2026: 880.226.698 so với 932.234.223 toàn cầu). Chỉ còn là đường lui.

# ═══ GHI THEO CỬA SỔ — cơ cấu gói + product-perf GỘP, không ghi đè (ĐÃ VÁ 28/10/2026) ═══
# `powerbi_api_pkgmix.py` và `powerbi_api_productperf.py` (hạt ngày lẫn `--monthly`) chỉ THAY dòng nằm TRONG cửa sổ
# `--start..--end`; dòng cũ có `Date` (hạt tháng: `Month`) NGOÀI cửa sổ giữ nguyên. Khuôn dùng chung
# `merge_keep_outside` + `note_shrink` nằm ở `scripts/powerbi_api.py`, cùng hành vi với `_merge_keep_outside` /
# `_note_shrink` của `powerbi_api_pull.py`. Trước vá, hai script ghi đè file năm bằng đúng dòng của cửa sổ: tháng
# ngoài cửa sổ biến khỏi file mà sổ `_pull_coverage.json` vẫn ghi `complete:true` (sự cố #15: AA product-perf
# 14.480 → 1.611 dòng, cơ cấu gói AA 2.007 → 253 rồi chỉ còn tháng 07–10).
#   · cổng CO FILE: file mới ít ngày (hạt tháng: ít tháng) hơn bản cũ → `[ĐỎ] … CO LẠI` và thoát mã 1; `--dry-run`
#     cũng in (“sẽ CO LẠI”), kèm `+ N dòng giữ nguyên ngoài cửa sổ` (N > 0 khi cửa sổ hẹp hơn file);
#   · bản cũ được cất trước khi ghi vào `Raw Data/Business Metrics/_archive/<yyyymmdd-HHMMSS>/…` (gitignore — chỉ
#     có trên máy đã chạy lệnh): cơ cấu gói ở `…/Sales Package Structure/<năm>/`, product-perf ở
#     `…/Product Performance Metrics/<năm>/`;
#   · hạt tháng: nhãn `Month` là mùng 1 nên cửa sổ giữa tháng vẫn THAY trọn nhãn của tháng đó (không để dòng trùng);
#   · `refresh_data.py --include powerbi` gọi cơ cấu gói với cửa sổ MỘT THÁNG (tháng đã đóng gần nhất) → nay chỉ
#     thay tháng đó, không còn làm co file.
# CÁCH KIỂM — offline, cây giả + Power BI giả, không mạng, không chạm dữ liệu thật (exit 0 = đạt):
python scripts/powerbi_api_pkgmix.py --selftest
python scripts/powerbi_api_productperf.py --selftest
# Trên dữ liệu thật: chạy `--dry-run` trước khi ghi; không được có dòng `[ĐỎ] … CO LẠI`.
# VẪN NÊN: đếm số dòng theo tháng của ba file (`salesPkgMix_daily` · `productPerf_daily` · `productPerf_monthly`)
#   khi nghi ngờ — phép duy nhất bắt được mất mát không đi qua script (chép tay, `git checkout`, merge). File thiếu
#   tháng → lấy dòng tháng thiếu từ `git show <commit>:<đường dẫn>` hoặc `_archive/<stamp>/…`, GIỮ dòng mới của
#   tháng đã có (ghi LF như HEAD), rồi đếm lại theo tháng và đối chiếu nguồn.
# Sự cố + cách khôi phục đã làm cho file AA: `knowledge-base/methodology/process-incidents.md` #15.

# ═══ RETENTION + ENGAGEMENT + Onboarding CR: report KHÁC, cùng endpoint ═══
python scripts/powerbi_api_productperf.py --product <MÃ> --start 2025-06-01 --end 2026-08-15
python scripts/powerbi_api_productperf.py --product <MÃ> --start 2026-08-01 --end 2026-08-15 --dry-run
python scripts/powerbi_api_productperf.py --product <MÃ> --start 2025-06-01 --end 2026-08-15 --verify
# → Raw Data/Product Performance Metrics/<năm>/{PROJECT}_productPerf_daily_<năm>.csv
#   Date · Market · Platform + 13 chỉ số GIỮ NGUYÊN TÊN NGUỒN:
#   R1 Rate1 · R7 Rate1 · R30 Rate1 · New User1 · DAU1 · WAU1 · MAU1 · DAU/WAU1 · DAU/MAU1
#   · Duration/AU · Session/AU1 · Onboarding CR1 · All User1
# Nguồn = report "Product Performance - New Ver" (model 453354), KHÁC model BusMetrics.
# BA CÁI BẪY — sai một cái là số vẫn ra, vẫn trông như tỉ lệ hợp lệ:
#   1. Mỗi chiều có một DÒNG TỔNG GIẢ (`_All` ở country/platform, `All` ở version) nằm lẫn
#      dòng chi tiết. Không lọc thì gộp nhân chồng: đo T7/2026 một sản phẩm, New User phồng
#      96.541 → 6.685.302 (69 LẦN), R1 tụt 19,8% → 2,6%.
#   2. TỈ LỆ KHÔNG CỘNG ĐƯỢC. Mọi ô trong file do chính BI tính ở ĐÚNG độ cắt ghi trong dòng
#      (kể cả rổ `Other` dùng lọc LOẠI TRỪ, và dòng `Total`). Đọc thì chọn MỘT độ cắt —
#      cộng các dòng lại là ra một con số không đối chiếu được với đâu.
#   3. `Web` là giống khác, không phải nền tảng thứ ba (Web: 1.017.676 "user mới" và R1 0,7%
#      so với app 96.541 và 19,8%). `Platform=App` = Android + iOS, KHÔNG gồm Web.
# Neo hai nguồn: `All User1` của (Total, App) = `User tổng` của BusMetrics, khớp từng người.
#   Nhưng `New User1` KHÁC `New User Tổng` của BusMetrics — hai hệ đếm, đừng sửa cho bằng.
# KHÔNG kéo `Payment CR` / `Success Payment CR`: bản không hậu tố trả 0 ở mọi sản phẩm, bản
#   `…CR1` cho ra 297% ở một sản phẩm — vượt 100% là đo hỏng, không phải kết quả tốt.

# ═══ HẠT THÁNG: hạt DUY NHẤT đọc được cho MỘT KỲ BÁO CÁO (Prod Usage) ═══
python scripts/powerbi_api_productperf.py --product <MÃ> --start 2025-01-01 --end 2026-08-31 --monthly
python scripts/for_each_product.py --products active -- \
    python scripts/powerbi_api_productperf.py --start 2025-01-01 --end 2026-08-31 --monthly
# Ghi GỘP như hạt ngày (đã vá 28/10/2026): chỉ nhãn `Month` trong cửa sổ bị thay — xem khối "GHI THEO CỬA SỔ" phía trên.
# → Raw Data/Product Performance Metrics/<năm>/{PROJECT}_productPerf_monthly_<năm>.csv
#   Month · Market · Platform + cùng bộ 13 chỉ số, nhưng mỗi ô do CHÍNH Power BI tính ở đúng
#   độ cắt ghi trong dòng: từng thị trường lẻ × {Android · iOS · App} · rổ `Other` · rổ
#   `OtherCore` · dòng `Total`.
# VÌ SAO PHẢI CÓ HẠT NÀY — file NGÀY không dựng được con số của một kỳ, và đây là số đo:
#   · mẫu số thật KHÔNG có trong file. Suy ngược phân số một ô thật T8/2026: mẫu số của
#     `R7 Rate1` ra 2 trong khi `New User1` của đúng ô ấy là 162 — nguồn đếm đoàn hệ theo
#     một định nghĩa riêng mà nó không phơi ra cột nào ⇒ cộng các ngày lại là phỏng đoán;
#   · cộng ANDROID + iOS cũng sai: một ngày thật Android 11,54% (đoàn hệ 470) + iOS 50,00%
#     (162) ra 21,46%, còn dòng `App` của CHÍNH nguồn ngày đó là 12,03% — lệch +78%;
#   · cộng ngang THỊ TRƯỜNG: 13 sản phẩm T8/2026, `Retention D1` lệch +2,5%..+316%,
#     `Retention D7` lệch +5,7%..+1.310% (bốn chỉ số này đếm NGƯỜI DUY NHẤT).
#   File ngày VẪN GIỮ — nó là nguồn cho đường xu hướng và mọi phép soi theo ngày.
# HAI RỔ, HAI BỘ MÃ, KHÔNG SUY RA ĐƯỢC CỦA NHAU: `Other` = phần bù của 15 mã (view
#   `product_perf`), `OtherCore` = phần bù của 11 mã (view `core`). `{15 mã + Other}` và
#   `{11 mã + OtherCore}` là hai bộ ĐỦ VÀ KHÔNG GIAO NHAU — trộn hai bộ là đếm hai lần.
#   Phạm vi kéo lẻ đọc view `product_perf` (15 mã), rộng hơn `core` đúng IN·MM·MX·PH.

# Lát Prod Usage cho trang danh mục UA (đọc file THÁNG ở trên, KHÔNG gọi mạng)
python scripts/ua_weekly/build_usage.py --period <tháng>          # vd 2026-08
python scripts/ua_weekly/build_usage.py --week 2026-08-01:2026-08-31 --out <thư mục>
# → Portfolio/Reports/UA/weekly/<kỳ>/usage_slices.json — Retention D1 · Retention D7
#   · DAU/MAU · Session/AU. KHÔNG có một phép cộng nào trong chặng: nó chỉ CHỌN ô.
# Kỳ phải PHỦ TRỌN một tháng dương lịch, nếu không cổng 1 dừng chặng — đó là ĐÚNG, không
#   phải lỗi cần gỡ: chặng nằm trong `run.SOFT_STAGES` nên bộ tuần vẫn chạy tiếp, và trang
#   danh mục khoá chiều `Prod Usage` kèm lý do thay vì in một con số không đối chiếu được.

# Anomaly scan BM daily (bắt buộc trước YoY analysis)
python scripts/anomaly_scan.py --product <MÃ> --year 2025 --metric User_Organic  # list days >5x median
python scripts/anomaly_scan.py --product <MÃ> --year 2025 --metric User_Ads --threshold 3
python scripts/anomaly_scan.py --product <MÃ> --year 2026 --metric User_Organic  # cả năm, KHÔNG còn dừng ở Q1
# Cửa sổ quét = trọn năm: dùng chung bộ giải file của extract_bm_period (file cả-năm THẮNG file
# quý; mỗi quý resolve theo STEM, không glob — có cặp .csv/.xlsx cùng stem lệch số dòng).
# ĐỌC DÒNG "Cửa sổ thực đã đọc: <đầu> → <cuối> | N quý" — đây mới là lát thật, đừng tin tên năm.
# Bản trước khoá cứng `..._Q1_2026.csv` nên `--year 2026` chỉ đọc T1–T3 mà vẫn in "22/22 ô có
# dữ liệu"; cửa sổ hẹp còn kéo lệch MEDIAN nên sai HAI chiều (ô TH/iOS: 3 "bất thường" là dương
# tính giả). Có cảnh báo `⚠️ THỦNG GIỮA` khi tập quý thiếu ở giữa (có Q2, thiếu Q3).

# Filter data lớn theo period (tiết kiệm token)
python scripts/filter_data.py paid_ads 2025-Q1                    # Q1/2025 tất cả market
python scripts/filter_data.py paid_ads 2025-03 --market JP --channel gg  # tháng 3, JP, Google Ads
python scripts/filter_data.py market_metrics 2025-03 --market JP  # market share tháng 3 JP
python scripts/filter_data.py app_reviews 2025-Q1                 # reviews Q1/2025
python scripts/filter_data.py paid_ads 2025-01:2025-06 --market TW  # range 6 tháng
python scripts/filter_data.py aso_ios 2026-03 --market JP         # iOS ASO tháng 3 JP (--market bắt buộc)
python scripts/filter_data.py aso_android 2026-03                 # Android ASO tháng 3 tất cả
python scripts/filter_data.py aso_android 2026-03 --market JP --type keyword  # Android keyword JP
python scripts/filter_data.py aso_android 2026-Q1 --type store    # Android store Q1 tất cả market
# Output: Raw Data/_filtered/ (tự tạo, gitignored)
# Period formats: 2025-03 (tháng), 2025-Q1 (quý), 2025 (năm), 2025-01:2025-06 (range)
# ASO --type: keyword, utm, traffictype, store (aso_android only)

# Push notification qua Firebase Cloud Messaging — chỉ chạy được khi project đã cấp quyền firebase.messaging
python scripts/fcm_send.py --product AA --validate-only --topic <topic> --title "..." --body "..."  # kiem dinh dang/quyen, KHONG gui that
python scripts/fcm_send.py --product AA --topic <topic> --title "..." --body "..."                   # gui that toi ai da subscribe topic do
python scripts/fcm_send.py --product AA --token <device_token> --title "..." --body "..." --data k=v  # gui that toi 1 may
# Dung CHUNG khoa + project GCP voi GA4/BigQuery cua san pham (ga4_sa_key trong config/projects.json)
# vi GA4 cho app dung Firebase. Chua cap quyen gui cho san pham nao thi script bao loi HTTP tu Google,
# khong phai loi script — xem config/credentials-registry.md muc "Push notification".

# DB admin nội bộ của sản phẩm (MySQL) — read-only (kho tranh, hành vi user, mua)
python scripts/admin_db_query.py --product <MÃ> --schema                      # liệt kê DB + bảng + số dòng
python scripts/admin_db_query.py --product <MÃ> --db <db> --sql "SELECT ... LIMIT 50"
python scripts/admin_db_query.py --product <MÃ> --db <db> --sql-file scripts/sql/x.sql \n    --format csv --out "products/<MÃ>/Raw Data/AdminDB/x.csv"
# Creds: config/admin-db-<MÃ>-credentials.json (gitignored, có mật khẩu). Chỉ SELECT/SHOW/DESCRIBE/EXPLAIN/WITH;
# mọi lệnh GHI bị chặn. Cần allow rule Bash(python scripts/admin_db_query.py:*) vì creds có mật khẩu.
# Mạng nội bộ có thể chập chờn → script tự thử lại kết nối (5 lần, backoff). Land CSV vào products/<MÃ>/Raw Data/AdminDB/.

# Nghiệm thu HTML dashboard/report của visualizer (craft + a11y, KHÔNG kiểm brand)
python scripts/visual_lint.py --html Reports/Visual/<file>.html            # soi code, 0 FAIL mới qua
python scripts/visual_lint.py --html Reports/Visual/<file>.html --shots <dir>  # + chụp full-page 1440/1024/390
python scripts/visual_lint.py --html Reports/Visual/<file>.html --json     # output máy đọc
# Exit 1 nếu còn FAIL. Sau khi lint sạch: soi các LÁT (1400px, tỉ lệ gốc) bằng Read → art-director Gate.

```

Yêu cầu: Python 3 + Node.js LTS. Deps Python khai báo trong `requirements.txt`; chạy `python setup.py` để tự kiểm tra + cài (xem `.claude/rules/portability-dev.md`).

---

## Refresh data định kỳ — CỔNG CHUẨN, đừng gõ tay từng lệnh

```bash
python scripts/refresh_data.py --product <MÃ> --check        # soi độ phủ mọi nguồn (exit≠0 nếu có hạng mục tụt) — chạy trước tiên
python scripts/refresh_data.py --product <MÃ>                # kéo nhóm nhanh: paid ads (4 kênh + bước GỘP) + ASO iOS + ASO Android + review + FX
python scripts/refresh_data.py --product <MÃ> --include all  # kèm Power BI (chậm, mở browser)
python scripts/refresh_data.py --product <MÃ> --end 2026-07-31
python scripts/for_each_product.py --products active -- python scripts/refresh_data.py --check   # cả danh mục (chỉ soi)
python scripts/for_each_product.py --products active --jobs 4 -- python scripts/refresh_data.py     # kéo nhiều sản phẩm SONG SONG (lặp từng sản phẩm bị hook chặn)
python scripts/par_run.py "python scripts/meta_ads_pull.py --product <MÃ> --end <ngày>" "python scripts/tiktok_ads_pull.py --product <MÃ> --end <ngày>"   # ≥2 nguồn trong MỘT lệnh, đồng thời
# nhóm powerbi (--include powerbi / all) kéo cơ cấu gói với cửa sổ MỘT THÁNG — từ 28/10/2026 chỉ thay tháng đó
#   (khối "GHI THEO CỬA SỔ" ở nhóm lệnh powerbi_api_pkgmix.py, phía trên); thấy `[ĐỎ] … CO LẠI` là file co.
# strict_product_scope đang BẬT: thiếu --product là script báo lỗi đòi mã, không lùi về focus_project.
```

Ngân sách trễ riêng từng nền tảng (paid ads 2d · ASO iOS 4d · ASO Android 10d · review 3d · nhịp-tháng 40d) nên chỉ báo TỤT khi thật sự trễ. Một bước fail KHÔNG dừng cả mẻ; cuối cùng in lại độ phủ + việc cần người (Play Console UI) / cần duyệt (GA4).

**ME Booking / Branding / Tool / Lương NS — 3 cơ chế ĐỘC LẬP, đừng gộp:**

| Cơ chế | Quyết định | Luật |
|---|---|---|
| **Bộ chỉ số `option_bs1`** | bản xuất mang cột nào | **Caption dòng 1 của file xuất ghi nguyên văn bộ đang chọn** → cột vắng vì bị bỏ chọn hay vì nguồn không có, đọc caption là biết. `powerbi_pull.py` tự cảnh báo khi 4 khoản trên không được chọn. Bản 2026 KHÔNG chọn cả 4; bản 2025 CÓ Booking/Branding |
| **Độ gán theo thị trường** | có cắt theo market được không | `ME Booking`/`ME Branding` **CÓ** (T7/2025: JP 36,7tr · VN 1,5tr · ID 2,96tr). `ME Tool`/`Lương NS` **KHÔNG** — chỉ có cấp công ty, lọc từng nước vẫn ra số tổng |
| **Lặp trên nền tảng** | cộng hay lấy max | Giá trị cấp thị trường được copy nguyên giá sang từng dòng nền tảng (đo 2025: 35 ca lặp 3 nền tảng, 12 ca 1 nền tảng, 0 ca lặp 2) → **luôn lấy `max`, không `sum`**. Đã biết quirk này thì không có rủi ro; quên thì đội chi phí lên 3× |

Không lọc market + không lọc platform ⇒ thẻ tổng đủ 8 thành phần, tự cân `ME tổng = Ads Install + Ads Non-Install + Booking + Branding + Tool + Lương NS + Thuế`. Kéo bằng:

```bash
python scripts/powerbi_me_totals.py --months 2026-07          # 1 tháng
python scripts/powerbi_me_totals.py --period 2025-01:2026-07  # dải tháng, upsert theo năm
python scripts/powerbi_me_totals.py --months 2026-07 --dry-run
# → Raw Data/Business Metrics/<year>/{PROJECT}_busMetrics_MeTotals_<year>.csv
# Tự kiểm: in Σ thành phần vs ME tổng mỗi tháng; lệch >0,1% là báo LỆCH, đừng dùng số đó.
```

**Cột vắng trong bản xuất ≠ nguồn không có.** Đây là phát biểu về *bản xuất*, không phải về *BI*. Trước khi ghi "BI không có chỉ số X": (1) đọc caption dòng 1 xem chỉ số đó có được chọn không, (2) đổi độ cắt (bỏ lọc market/platform) rồi kiểm lại. Sự cố 05/08/2026 → `knowledge-base/methodology/process-incidents.md` #12.

**BusMetrics: tháng CỤT trông giống tháng ĐỦ.** Grid BI là nhịp THÁNG (1 dòng cho cả tháng, không có cột nào nói tháng đó gồm mấy ngày) → tháng kéo giữa tháng vẫn hiện ra như tháng trọn, và mọi so sánh PoP/YoY sau đó lệch im lặng. Bằng chứng duy nhất là sổ `Raw Data/Business Metrics/_pull_coverage.json` — `powerbi_pull.py` tự ghi mỗi lượt `--month` (`complete` = kéo SAU khi tháng đóng), `refresh_data.py --check` bỏ qua tháng bị đánh dấu cụt và in dòng `↳` nói rõ đã bỏ tháng nào. **Trước khi dùng một tháng cho so sánh kỳ: tra sổ này, đừng tin tên tháng.** Sự cố 05/08/2026 (T6 chỉ có 01–20/06, T7 chỉ tới 24/07) → `knowledge-base/methodology/process-incidents.md` #12.

**Paid ads: pull xong PHẢI gộp.** `python scripts/clean_paid_ads.py` dựng lại `paid_ads_{PROJECT}_all_cleaned.csv` — file mà `filter_data.py paid_ads` đọc. Bỏ bước này = phân tích ra số cũ mà không báo lỗi. Quyền ghi: `meta_ads_pull.py` sở hữu spine fb, `tiktok_ads_pull.py` sở hữu spine tiktok, `asa_pull.py` sở hữu 3 file asa_*, `clean_paid_ads.py` chỉ sở hữu `paid_ads_{PROJECT}_{gg,all}_cleaned.csv` — **không script nào ghi file của script khác** (sự cố 05/08/2026: bộ gộp ghi đè spine làm Meta tụt 04/08→31/03). Chi tiết: `.claude/skills/extractor/references/source-registry.md` §4z.

## Quy tắc khi nhận data mới

1. Copy file mới vào `Raw Data/{category}/{year}/`.
2. Nếu là xlsx pure-data (single-sheet hoặc Group A) → chạy `xlsx_to_csv_inplace.py` + `xlsx_cleanup_after_csv.py` để convert sang CSV và xoá xlsx. Pipeline phân tích chỉ đọc CSV.
3. Nếu là Business Metrics — **đi đường endpoint trước, đừng mở bằng tay**:
   - **Đường CHUẨN (hạt NGÀY)** → `python scripts/powerbi_api_pull.py --product <MÃ> --start <YYYY-MM-DD> --end <YYYY-MM-DD>`. Không cần file xlsx nào: script kéo thẳng, land per-market×platform, và tự đối chiếu với tổng cấp dự án từng tháng (lệch = báo đỏ). Chi phí chung ra `{PROJECT}_busMetrics_Overhead_{year}.csv` với **bốn khoản tách rời** `ME Booking · ME Branding · ME Tool · Lương NS` theo (ngày × thị trường).
   - **Đường LUI — Format v2 (monthly, 1 sheet "Export" all-countries)**, chỉ khi endpoint hỏng → `parse_busmetrics_v2.py --input <file>`. Script tự bucket country theo view `bm_parse` trong `config/markets.json` (phần dư → Other), tách overhead thành **một cột gộp** `ME Overhead (Booking+Branding gộp)` (overhead bị export LẶP NGUYÊN GIÁ trên cả 3 platform → phải khử để không đếm 3 lần), và ghi per-market×platform vào file quý `_Q{q}_{year}.csv`. **Booking vs Branding KHÔNG tách được từ v2.** Bộ này ghi **hạt THÁNG** nên có **cổng chặn**: cây đích đang ở hạt NGÀY thì nó DỪNG SẠCH (exit 2), không ghi byte nào — bị chặn thì quay lại đường chuẩn, đừng đi vòng.
   - **Format cũ (per-market files)** → chạy `normalize_business_metrics.py` để chuẩn hoá về 27-col schema (drop %CR_NU/%CR_FO/FO/ME Tool/Lương NS, recompute ARPPU).
   - **Đọc số sau khi land — cả hai đường đều thế:** per-platform `ME tổng` = phần quảng cáo (AdsInstall + AdsNonInstall + Thuế), **không** gồm chi phí chung. Chi phí chung là khoản **cấp thị trường**, lấy MỘT LẦN theo (ngày × thị trường) — cộng xuống từng nền tảng là nhân ba. Công thức: `Me/Re combined = (Σ ME tổng các nền tảng + ME Booking + ME Branding của thị trường) / Σ Re các nền tảng`. `ME Tool`/`Lương NS` chỉ tồn tại ở **cấp công ty** (nguồn dồn vào một thị trường) nên KHÔNG vào công thức này. Không tự cộng tay: chạy `extract_bm_period.py --market <MÃ> --all-platforms --period <kỳ>` — nó in sẵn khối "Chi phí chung cấp thị trường" + dòng `Me/Re combined`.
4. Chạy `anomaly_scan.py --product <MÃ> --year <year> --metric <key>` — scan baseline cho YoY comparisons sau; đọc dòng "Cửa sổ thực đã đọc" để biết lát thật gồm những quý nào.
5. Với BM: chạy `extract_bm_period.py --all-markets --all-platforms --period <new>` để verify data load OK.
6. **Ngoại lệ giữ xlsx:** 11 file Group B (interview, campaign masterplan, brand guideline, research multi-sheet, event tracking) — đây là docs/planning multi-sheet, KHÔNG convert. Chỉ đọc 1 lần rồi key insights vào KB.

---

## Parsing notes (data registry)

- Play Console CSV: dấu `.` = thousands separator. `2.760` = 2,760. Dùng `scripts/parse_vn_number.py`. Dấu hiệu parse sai: cột Visitors ~100 nhưng Installs ~20.000.
- ASC CSV: skip 4 header rows, columns = countries French (Japon, Vietnam, Taïwan, Indonésie, États-Unis). Sum cột market cần. Chi tiết cấu trúc folder ASO: `.claude/rules/aso-raw-data.md`.
- Paid Ads: filter `type == 'install'` khi tính ME Ads Install. ASA (pull trực tiếp qua API, `scripts/asa_pull.py`): dùng `asa_campaign_daily_usd_{PROJECT}_*.csv` / `asa_adgroup_daily_usd_{PROJECT}_*.csv` (cột `market` + `loai_campaign` đã phân loại sẵn theo bảng khai trong `config/paid_ads_engines.json` — không cần tự parse campaign_name) hoặc `asa_api_keywords_{PROJECT}_*.csv` cho keyword-level; đơn vị USD. `paid_ads_asa_cleaned.csv` (VND, campaign_name string-match) đã archive vào `_archive_vnd/` — không dùng cho phân tích mới.
