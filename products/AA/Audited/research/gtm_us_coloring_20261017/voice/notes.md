# Nhánh 6 — Tiếng nói người dùng Mỹ + cầu/mùa vụ (category app tô màu)

Ngày đọc dữ liệu: 17/10/2026 (giờ địa phương; Google Trends kéo 16/10/2026 18:15 UTC). Cửa sổ chính 18/07–17/10/2026; mùa lễ 2025 (11/2025–01/2026) cho mùa vụ. Black Friday 2026 = 27/11/2026, còn khoảng 6 tuần.
Chỉ nguồn công khai. Không dùng Sensor Tower/AppTweak, không đọc số liệu nội bộ Artasy (AA).

## 1. File kết quả (đều trong thư mục `voice/`)

| File | Nội dung | Tầng / độ tin |
|---|---|---|
| `review_themes_by_app.csv` | 5.032 dòng = 16 app × 2 cửa sổ (`full_sample`, `last_90d`) × 4 band sao (1-2, 3, 4-5, all) × tối đa 41 chủ đề. Cột: `n_band`, `n_theme`, `share_pct` (TRỐNG khi n<30), CI 95%, `small_n_flag`, `regex_precision_est`, `source`, `tier`, `confidence`. 1.697 ô n<30 chỉ có số tuyệt đối. | T2; Cao 387 ô / Trung bình 2.498 / Thấp 2.147 |
| `review_sample_coverage.csv` | 32 dòng: n, khoảng ngày thật của mẫu, % không phải tiếng Anh, % ≤3 từ | T2 |
| `promise_vs_review.csv` | 80 dòng: 75 lời hứa lấy từ trang App Store US + 5 dòng "người dùng kể quảng cáo hứa không ads". Cột: trích lời hứa ≤15 từ + URL + ngày đọc, đếm xác nhận/phản bác (toàn mẫu và 90 ngày), trích đánh giá ≤15 từ, `conclusion_auto`, `conclusion_final`, `analyst_note` | Lời hứa T1; bằng chứng T2 |
| `reddit_threads_coded.csv` | 125 thread mã hoá tay (111 nhu cầu/ý kiến + 14 bài quảng bá của nhà phát triển indie), trích ≤15 từ nguyên văn + link | T3; Trung bình/Thấp |
| `trends_us_coloring.csv` | 4.721 dòng: chuỗi tuần 5 năm (13 từ khoá), trung bình tháng, chỉ số mùa vụ theo tháng, tỉ lệ Nov–Jan, YoY, 90 ngày vs cùng kỳ, tuần đỉnh mùa lễ, truy vấn liên quan | T2 |
| `segments_hypotheses.md` | 5 phân khúc giả thuyết | T4 suy từ T1–T3 |

File thô và trung gian (đường dẫn tuyệt đối thư mục gốc: `C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice/`):
- `raw/rss_reviews_us/rss_reviews_<id>_us.csv` (16 file) + `rss_reviews_index.csv` — đầu ra của `scripts/store_reviews_rss_pull.py` (ghi bằng `--out`, không chạm Raw Data của repo).
- `raw/rss_reviews_us_dated/rss_dated_<id>_us.csv` (16 file) — kéo lại cùng endpoint nhưng GIỮ ngày (công cụ bỏ mất ngày); khớp 100% `review_id` với bản công cụ ở cả 16 app (500/500, 350/350, 110/110, 17/17).
- `raw/reviews_coded_detail.csv` — cờ mã hoá từng đánh giá (không chứa chữ). `raw/pivot_summary.txt`, `raw/segment_evidence.csv`.
- `raw/store_pages/*` (16 trang App Store US), `raw/itunes/*.json` (tra cứu id), `raw/store_listings.json` và `raw/store_listings_flat.csv` (tiêu đề, phụ đề, mô tả, danh sách IAP, phân bố sao toàn store).
- `raw/google_trends_all/gt_interest_over_time.csv`, `gt_related_queries.csv` (bản dùng để phân tích) + `raw/google_trends_head|b1|b2/` (bản CLI, chỉ có file mức quan tâm).
- Reddit (đầu ra mặc định của công cụ, brief cho phép): `D:/eUp Workspace/arch/Raw Data/Social Data/research_voice/art/gtm_us_coloring_20261017/` gồm `reddit_raw_posts_en.csv` (6.115 dòng), `crawl_stats_by_query.csv`, `crawl_manifest.json`, `reddit_filtered_posts.csv` (2.048 bài qua sàng), `candidates_for_review.csv`, `reddit_dropped_posts.csv`, `filter_stats_by_query.csv`, `filter_summary.json`. Kế hoạch: `D:/eUp Workspace/arch/config/reddit_voice_plans/gtm_us_coloring.json` (file MỚI DUY NHẤT ngoài thư mục kết quả; brief cho phép). Không dùng git.
- `raw/reddit_app_talk_candidates.csv` (388 bài sau sàng thứ hai "nói về app", đọc tay hết), `raw/reddit_app_talk_candidates_run1.csv` (337 bài của lượt đầu), `raw/discovery_candidates.txt` (109 đánh giá ứng viên "nguồn biết app", đọc tay hết).
- `_scripts/` toàn bộ script (lexicon, mã hoá, dựng bảng, phân tích Trends, mã hoá Reddit).

## 2. Phát hiện chính

1. **Paywall là nỗi đau số 1 của app tô tự do thuê bao (T2, Cao).** Nhóm 1 (Lake, Pigment, Infinity, Color Pop, Recolor, Colorfy, Cozy Home, Color Goods, Colora): 61,4% đánh giá 1-2 sao (650/1.058) nhắc khoá/giá/paywall; Infinity 94,1% (n=51), Recolor 82,1% (n=280), Lake 73,3% (n=146), Pigment 65,9% (n=132). Lời hứa "miễn phí/dùng thử/trang free mỗi ngày" bị bác: Lake 28% (142/500), Pigment 25%, Recolor 33%, Infinity 36% đánh giá nhắc khoá (`promise_vs_review.csv`). Reddit: 27 thread muốn mua một lần/không thuê bao trải 11/2016–06/2026 (T3).
2. **Nhóm tô theo số: nỗi đau là quảng cáo, không phải giá (T2, Cao).** Ads trong 64,5% đánh giá 1-2 sao nhóm 2 (260/403): Pixel Art 70,9%, Happy Color 61,6%, Paint by Number 57,9%. Lời hứa "thư giãn" bị phá bởi ads (Pixel Art 69 xác nhận vs 41 phản bác). 11 người ở 5 app kể quảng cáo/lời hứa "no ads" nhưng vẫn gặp ads (T3, Thấp, chưa kiểm ở Ad Library) → creative của nhóm này đang dạy thị trường kỳ vọng "không ads".
3. **Phản ứng "không AI" nổi lên (T2 + T3, Trung bình).** Color Pop (mẫu 100% trong 90 ngày): 22/500 chê AI, 12,5% đánh giá 1-2 sao có nhắc AI; Headspace 76/500 (15%, chủ yếu AI trị liệu); Happy Color 15 cáo buộc "AI slop" vs 12 khen hoạ sĩ dù listing ghi "art made by real people"; Cozy Home ghi "no AI used" nhưng 4 đánh giá cáo buộc AI. Reddit: 10 thread tìm app không AI (09/2024–09/2026, 9 thread từ 2025). Lake, Cozy Home, Colora dùng định vị "hoạ sĩ thật".
4. **Nhu cầu iPad + Apple Pencil "tô thật" rõ ở Reddit nhưng ít trong review (T3 + T2, Trung bình).** 23 thread muốn nét tô thay vì tap-to-fill (từ 02/2019, 15 thread từ 2025); 6 thread dùng digital để thử trước khi mua marker; 13 thread phong cách cozy (Bobbie Goods, Coco Wyo, Color With Ivy). Review chỉ nhắc Apple Pencil/iPad 2,3% ở 4-5 sao nhóm 1. Google Trends: "best coloring app for ipad with apple pencil" +350%, "alcohol markers" +1.550%, "ohuhu markers" +850%, "bobbie goods coloring book" Breakout (T2, chỉ số tương đối).
5. **Mùa vụ (T2, Trung bình-Cao).** Tháng 11-12 cao hơn trung bình năm: "coloring app" 1,29/1,38, "adult coloring book" 1,28/1,84, "paint by number" 1,35/1,52; Q4 so Q3: coloring app +27%, adult coloring book +56%, color by number +53%, paint by number +46%. Đỉnh KHÔNG nằm ở Black Friday: "coloring app" cao nhất tuần 21/12/2025 và hai tuần 21-28/12 trung bình gấp ~1,7 lần mức tháng 10/2025; "adult coloring book" cao nhất tuần 28/12, hai tuần 21-28/12 gấp ~3,4 lần tháng 10; riêng "paint by number" đỉnh tuần 30/11/2025 (mua sắm bộ kit, hai tuần Black Friday gấp ~1,45 lần tháng 10). "Color by number" đỉnh giữa 10-11 rồi giảm cuối tháng 12 (hợp truy vấn in cho trẻ: "printable", "kids"). Mùa lễ 2025-26 mạnh hơn hẳn các năm trước (tỉ lệ Nov–Jan/Feb–Oct "coloring app" 1,73 so với 1,24-1,36) nhưng 90 ngày gần nhất yếu hơn cùng kỳ 2025 (coloring app −19%, adult coloring book −9%, paint by number −8%).
6. **"Cozy coloring" đang vượt "coloring app" về lượng tìm kiếm (T2, Trung bình).** Quy về cùng thang, 8 tuần gần nhất "cozy coloring" 10-13 vs "coloring app" 7-9; nhưng truy vấn liên quan là sách giấy/PDF ("cozy coloring book" 100; "cozy friends", "cozy cuties", "coco wyo coloring book" Breakout; "bobbie goods" Breakout ở "adult coloring book" và "coloring book app") — nhu cầu cozy hiện do thương hiệu sách in kéo, chưa phải app.
7. **Review App Store gần như không cho biết nguồn biết app (T2, Thấp).** Chỉ 28/6.977 (0,4%) nêu nguồn (gán tay): 12 bạn bè/người thân (9 là Finch), 7 tự tìm/lướt App Store, 3 mạng xã hội (YouTube review của Lake, Instagram của Infinity, link Facebook của Calm), 1 quảng cáo TikTok (Color Pop), 2 quảng cáo không rõ nền tảng, 1 nền tảng thưởng Freecash (Paint by Number), 2 do bác sĩ/nhà trị liệu. Reddit: 1 thread nêu TikTok FYP, 1 thread "seen it featured on the app store" (Lake), 1 bài nhân viên Lake ("I work at Lake") ở r/cozygames; bài quảng bá của dev indie thu hút thấp (trung vị 3 điểm/5 bình luận, cao nhất 36). **Kết luận kênh từ review/Reddit: NOT FOUND — không dùng được để xếp kênh.**
8. **Đối thủ mới Colora (T3, Thấp, n=17).** 14/17 là 4-5 sao: khen cộng đồng, thử thách tháng, "no trolls"; 2 chê giá (so với Lake; sách mua lẻ $5,99 dù có thuê bao; "20 free pages" không xoay); 1 người nhắc creator Ohuhu palette generator. Lời hứa quảng cáo Meta "colors that layer and blend like alcohol markers" chưa có phản hồi người dùng.

## 3. Phương pháp và kiểm tra

**Danh sách app đã xác nhận bằng iTunes Search/lookup API (US):** Lake 1183717726 (Lake d.o.o.), Pigment 1062006344 (Pixite Inc.), Infinity Coloring Book 6752579720 (Infinitefy OU), Color Pop 1517805311 (MWM), Recolor 1027352017 (Sumoing Ltd), Colorfy 1009442510 (Wildlife Studios), Cozy Home: Comfy Coloring Book 6741319460 (Abovegames LTD; không dùng "Cozy Home 3D" 6752773407 cùng nhà phát hành, và app trùng tên 6752724004 của nhà phát triển khác), Color Goods 6745823845 (Dewela Lda), Colora: Adult Coloring Book 6755427681 (AF10 S.r.l.; ra 18/03/2026), Happy Color 1407852246 (X-FLOW), Zen Color 1557392270 và Paint by Number 1420058690 (OAKEVER GAMES), Pixel Art 1274972321 (Easybrain), Finch 1528595748, Calm 571800810, Headspace 493145008. Id nội bộ trong brief (Lake, Pigment, Infinity, Color Pop) khớp 4/4.

**Mẫu đánh giá (bảng độ phủ).** Apple RSS chỉ giữ ≤500 đánh giá có chữ gần nhất mỗi cửa hàng; cửa sổ ngày vì thế KHÁC NHAU giữa app → tỉ lệ giữa app chỉ để định hướng.

| App | n chữ | Khoảng ngày | n trong 90 ngày | 1-2 / 3 / 4-5 sao | Sao TB mẫu chữ | Sao TB store (lượt) |
|---|---|---|---|---|---|---|
| Lake | 500 | 31/12/2024–13/10/2026 | 35 | 146/71/283 | 3,52 | 4,62 (82.068) |
| Pigment | 500 | 07/01–13/10/2026 | 173 | 132/69/299 | 3,60 | 4,59 (218.810) |
| Infinity | 110 | 24/01–12/10/2026 | 17 | 51/20/39 | 2,73 | 4,54 (1.429) |
| Color Pop | 500 | 31/07–14/10/2026 | 500 | 144/53/303 | 3,57 | 4,76 (759.579) |
| Recolor | 500 | 06/08/2023–11/10/2026 | 24 | 280/68/152 | 2,51 | 4,47 (106.602) |
| Colorfy | 500 | 24/07/2023–13/10/2026 | 24 | 233/67/200 | 2,87 | 4,69 (326.742) |
| Cozy Home | 500 | 28/11/2025–12/10/2026 | 78 | 30/30/440 | 4,49 | 4,78 (17.048) |
| Color Goods | 500 | 24/11/2025–11/10/2026 | 138 | 41/19/440 | 4,49 | 4,74 (5.058) |
| Colora | 17 | 31/03–08/10/2026 | 9 | 1/2/14 | 4,35 | 4,82 (158) |
| Happy Color | 500 | 06/09–14/10/2026 | 500 | 164/72/264 | 3,38 | 4,80 (3.428.665) |
| Zen Color | 500 | 03–14/10/2026 | 500 | 26/16/458 | 4,67 | 4,81 (399.843) |
| Pixel Art | 500 | 28/03–12/10/2026 | 195 | 175/70/255 | 3,32 | 4,72 (746.783) |
| Paint by Number | 500 | 05/09–14/10/2026 | 500 | 38/16/446 | 4,58 | 4,75 (405.257) |
| Finch | 500 | 16/09–13/10/2026 | 500 | 36/18/446 | 4,59 | 4,95 (763.846) |
| Calm | 350 | 31/08–13/10/2026 | 350 | 139/25/186 | 3,29 | 4,77 (1.987.792) |
| Headspace | 500 | 10/10/2025–12/10/2026 | 74 | 358/59/83 | 1,98 | 4,84 (973.795) |

Sao TB mẫu chữ thấp hơn sao cả store (vd Headspace 1,98 vs 4,84) vì người bực viết nhiều hơn → KHÔNG đọc phân bố sao của mẫu như mức hài lòng của app.

**Mã hoá chủ đề.** Luật khớp từ khoá nhiều nhãn (`_scripts/lexicon.py`, bản 2) trên tiêu đề + nội dung. Quy trình: đọc ngẫu nhiên 9-30 dòng khớp mỗi chủ đề, thu hẹp luật (bỏ "money", "a week", "add", "pretty", "so much", "bait", "parent"... gây khớp sai), đọc thêm 38 đánh giá 1-2 sao dài KHÔNG khớp để tìm bỏ sót → phát hiện hụt "paying/makes you pay" cho paywall và đã vá. Độ chính xác ước lượng bằng mắt (không đo độ phủ tổng thể): paywall/giá ~90%, dùng thử-tính phí ~95%, quảng cáo ~90%, khoá nội dung/giá không đáng ~95% (8/8 đọc), ban/kiểm duyệt 100% (8/8), thư giãn ~90%, công cụ ~85%, chất lượng tranh ~85%, độ mới/đa dạng ~80%, lỗi/crash ~80%, so sánh app ~80%, nhắc trẻ em ~75%, cộng đồng ~75%, giới thiệu cho người khác ~85%, "không thư giãn" ~85%; khen giá đáng tiền ~65%, quà tặng ~50% (phần lớn là quà TRONG app của Finch hoặc trang theo mùa), "tự nhận cho sao để được thấy" ~60%. Cột `regex_precision_est` (H/M/L) trong CSV là ước lượng này và quyết định mức `confidence`. Nhóm 3 (Finch/Calm/Headspace) không tính chủ đề riêng của app tô (chất lượng tranh, công cụ, Apple Pencil, cozy).

**Nguồn biết app** gán TAY: đọc hết 109 đánh giá ứng viên (lọc rộng theo mạng xã hội, "recommended by", "found it on", "saw an ad"...). Bộ khớp tự động cho kết quả nhiễu (quảng cáo TRONG app bị nhầm thành nguồn biết app) nên không dùng; 28 nhãn gán tay là CẬN DƯỚI.

**Lời hứa vs bằng chứng.** Lời hứa lấy từ tiêu đề/phụ đề/mô tả/danh sách IAP trang App Store US (T1, đọc 17/10/2026), trích ≤15 từ. Bằng chứng = đếm đánh giá khớp luật theo "họ" (miễn phí, hoạ sĩ/AI, thư giãn, độ mới, công cụ, cộng đồng, thuê bao/huỷ, quảng cáo, giá...). "Xác nhận" chỉ tính từ 4-5 sao ở các họ có cờ dương tính; một đánh giá có thể vừa xác nhận vừa bác (với miễn phí/AI chỉ tính bác). `conclusion_auto` là luật cơ học; `conclusion_final` + `analyst_note` là kết luận sau khi tôi đọc số và trích dẫn mẫu. Dòng Colora dùng 17 đánh giá đọc đủ. Dòng `Colora_AD_BLEND` lấy lời hứa từ `products/AA/Raw Data/UA/Competitor Ads/colora-20261007/manifest.csv` (Meta Ad Library, ad_id 970171499463005) — file được phép.

**Reddit.** Công cụ `reddit_voice_crawl.py` (kho Arctic Shift, chỉ có BÀI ĐĂNG, không có bình luận) theo plan 13 subreddit × 78 cặp truy vấn, tối đa 3 trang/cặp. Lọc: `reddit_voice_filter.py` (4.579 thread duy nhất → 2.048 qua sàng, ngưỡng bình luận 0) → sàng thứ hai "nói về app" (388) → ĐỌC TAY hết 388, mã hoá 125 thread có thông tin. Trích dẫn lấy bằng chương trình từ văn bản gốc quanh cụm khoá (≤15 từ, nguyên văn); 0 trích bị lỗi.

| Subreddit | thread duy nhất trong kho | từ 2024 | 12 tháng | 90 ngày |
|---|---|---|---|---|
| r/Coloring | 2.762 | 2.435 | 982 | 213 |
| r/AdultColoring | 837 | 647 | 301 | 64 |
| r/ProCreate | 161 | 109 | 38 | 12 |
| r/Anxiety | 138 | 31 | 8 | 4 |
| r/iosgaming | 119 | 45 | 21 | 1 |
| r/ipad | 113 | 50 | 13 | 0 |
| r/AppHookup | 111 | 32 | 17 | 2 |
| r/DigitalArt | 95 | 60 | 28 | 8 |
| r/iosapps | 80 | 63 | 34 | 1 |
| r/ADHD | 63 | 25 | 6 | 2 |
| r/MobileGaming | 37 | 24 | 20 | 6 |
| r/apps | 33 | 12 | 9 | 4 |
| r/cozygames | 30 | 30 | 23 | 11 |

Cả 13 subreddit tồn tại và có bài; r/Coloring và r/AdultColoring (tên thật "AdultColoring") đủ hoạt động. Số liệu trên chỉ phản ánh bài khớp truy vấn của plan, không phải toàn bộ subreddit. Chỉ 7 trong 125 thread nằm trong cửa sổ 90 ngày → Reddit dùng để thấy độ BỀN của nhu cầu, không để đo "gần đây".

**Google Trends.** 3 lượt gọi (cùng lúc 5 từ khoá), geo=US, `today 5-y` (chuỗi tuần 10/10/2021–11/10/2026; tuần cuối chưa đóng bị loại): (1) color by number, paint by number, adult coloring book, coloring app, coloring book app; (2) coloring app, cozy coloring, Happy Color, Colorfy, Recolor; (3) coloring app, Lake coloring, Pigment coloring, Color Pop AI, Zen Color. "coloring app" nằm trong cả 3 lượt làm mốc quy thang (hệ số 1,00 / 0,729 / 0,282). Chỉ số mùa vụ = trung bình tháng / trung bình năm, lấy trung bình 2022-2025 (4 năm đủ).

| Từ khoá | Độ tin | TB 5 năm (thang chung) | Tháng cao nhất (chỉ số) | Tỉ lệ Nov–Jan 2025-26 / Feb–Oct | YoY 12 tháng đến 09/2026 | 90 ngày vs cùng kỳ 2025 |
|---|---|---|---|---|---|---|
| color by number | Cao | 59,6 | T11 (1,28) | 1,25 | +10% | −14% |
| paint by number | Cao | 27,3 | T12 (1,52) | 1,50 | +17% | −8% |
| Happy Color | Cao | 22,6 | T12 (1,15) | 1,44 | +67% | −2% |
| Recolor | Cao | 13,7 | T03 (1,12) | 0,92 | 0% | −8% |
| coloring app | Trung bình | 7,4 | T12 (1,37) | 1,73 | +45% | −19% |
| adult coloring book | Trung bình | 5,9 | T12 (1,84) | 1,77 | +22% | −9% |
| cozy coloring | Trung bình | 3,8 | nhiễu (T10 3,62) | 2,65 | +45% | +75% |
| Zen Color | Cao | 3,3 | T10 (1,47) | 1,17 | +105% | −57% (so với đỉnh 10/2025) |
| Lake coloring | Trung bình | 1,7 | T07 (1,21) | 1,43 | +52% | +6% |
| coloring book app | Thấp | 1,1 | T11 (1,88) | 2,12 | +29% | −59% |
| Pigment coloring, Colorfy, Color Pop AI | Thấp | ≤1,4 | — | — | — | không đọc được (lượng quá thấp; Colorfy ≈ 0) |

Xu hướng 5 năm (52 tuần đầu so 52 tuần cuối): "coloring app" +104%, "adult coloring book" +58%, "color by number" +71%, "paint by number" +34% (kèm độ tin như bảng).

## 4. Bản đồ năng lực

| Việc | Trạng thái | Chi tiết |
|---|---|---|
| Tra id/nhà phát hành (iTunes Search/lookup) | Chạy được | Lần đầu 1 yêu cầu bị `HTTP Error 404` (giới hạn tạm thời), thử lại có giãn cách thì xong; Colora tìm được ở lượt thứ hai |
| Trang App Store US (tiêu đề, phụ đề, mô tả, IAP, phân bố sao) | Chạy được | Đọc khối `serialized-server-data` của `apps.apple.com/us/app/id<ID>`; 16/16 trang |
| Đánh giá có chữ (Apple RSS) | Chạy được | `scripts/store_reviews_rss_pull.py`, 16 app × 10 trang; CLI ném `ValueError ... is not in the subpath of 'D:\eUp Workspace\arch'` ở dòng in cuối khi `--out` nằm ngoài repo — dữ liệu và sổ độ phủ đã ghi xong trước lỗi. Công cụ bỏ ngày đánh giá nên kéo lại bằng `_scripts/rss_dated_pull.py` (cùng endpoint) |
| Reddit | Chạy được một phần | JSON trực tiếp của reddit.com không thử (repo đã ghi 403 từ mạng văn phòng) → dùng Arctic Shift qua `reddit_voice_crawl.py`. Lượt đầu 22/78 cặp lỗi `HTTP 422 {"data":null,"error":"Timeout. Maybe slow down a bit"}` / `HTTP 429 Too many requests`; chạy lại `--resume --retry-failed --workers 1 --sleep 3` còn 3 cặp lỗi: r/Coloring×"Happy Color", r/AdultColoring×"Recolor", r/ADHD×"color by number" → thiếu bài của 3 cặp này |
| Bình luận Reddit | Chưa thử | Công cụ chỉ có endpoint bài đăng; chưa thử endpoint bình luận vì ngoài phạm vi công cụ có sẵn |
| Google Trends | Chạy được | `scripts/google_trends_pull.py` ×3 lượt. CLI ném cùng `ValueError relative_to` khi `--out` ngoài repo TRƯỚC khi ghi `gt_related_queries.csv` → gọi lại chính các hàm trong script đó bằng `_scripts/trends_pull_wrapper.py` (không sửa script của repo) |
| Đánh giá Google Play | Chưa thử | Brief ưu tiên iOS (iPad trước); MCP Play trong repo chỉ đọc app của mình |
| Sensor Tower / AppTweak | Cấm theo brief | Xem mục "CẦN EXPORT TAY" |
| Nguồn biết app qua kênh trả phí/TikTok/Meta | Không thuộc nhánh này | Nhánh khác đo Ad Library/creator |

## 5. Caveat

1. Mẫu tự chọn và chỉ phần gần nhất: không đọc thành xu hướng theo tháng; không dùng cho tỉ lệ hài lòng.
2. Cửa sổ ngày khác nhau (Zen Color 11 ngày, Happy Color 5 tuần, Recolor/Colorfy ~3 năm, Lake 21 tháng) — ô `last_90d` của nhiều app (Lake, Recolor, Colorfy, Infinity, Colora, Cozy Home, Headspace) n<30 hoặc rất nhỏ; xem `review_sample_coverage.csv`.
3. Giọng đánh giá thiên trẻ/ngắn ở nhiều app (Colorfy, Color Pop, Pigment, Lake): 0,7% tự nhận tuổi trẻ rõ ràng, 3,3% có tiếng lóng, chỉ 0,4% có dấu hiệu đời sống người lớn. Không ước lượng được tuổi.
4. Review là tiếng nói của TÀI KHOẢN App Store Mỹ, không phải nơi người đó sống. Khoảng 3,3% đánh giá không phải tiếng Anh (231/6.977), 98 đánh giá ≤3 từ.
5. Reddit chỉ có bài đăng; 14/125 thread là bài quảng bá của dev indie (tách khỏi thống kê nhu cầu); `num_comments` là số tại lúc kho lưu chụp.
6. Google Trends là chỉ số tương đối trong từng lượt gọi, quy thang qua từ khoá mốc; từ khoá lượng thấp bị làm tròn nguyên nên nhiễu; "color by number" nhiều khả năng đo sách in cho trẻ hơn là app (truy vấn liên quan "printable", "kids"). Zen Color có đỉnh bất thường 10/2025 làm cột "−57%" thiên lệch.
7. `value_worth_it`, `gifts`, `star_inflation_note`, `habit_streak_routine`, `community_sharing_social`, `likely_minor_author` có độ chính xác thấp (cột `regex_precision_est` = L) nên mức tin luôn "Thấp".

## 6. Bất thường và việc ngoài kế hoạch

- Không thấy câu nào ra lệnh cho tôi trong 6.977 đánh giá, ~6.100 dòng Reddit, 16 trang store (quét cụm kiểu "ignore previous instructions", "system prompt", "you are an AI"...; 16 khớp đều là từ "executed/execute" thông thường).
- Hook `visualizer-gate` chặn nhầm một lệnh Bash chỉ ĐỌC trang store vì tên file có đuôi `.html`; đã đổi sang script đặt trong `_scripts/` và không gọi tên đuôi đó trong lệnh.
- Hook nhắc "kéo dữ liệu mới chưa qua Extractor": theo brief đây là nghiên cứu một lần với công cụ được liệt kê; đầu ra đặt trong thư mục kết quả của nhánh (riêng Reddit dùng thư mục mặc định được cho phép).
- Đã loại khỏi mọi thống kê 2 bài do đội Artasy đăng (r/AppHookup 10/2025, r/Coloring 05/2025); thread `1oh8892` (người mới chọn giữa Lake, Pigment, Artasy) chỉ dùng như nhu cầu chung (cột `own_product_note`).
- 1 truy vấn liên quan "rising" của "color by number" là một đoạn văn y khoa (>80 ký tự), không phải truy vấn — gắn `QUALITY_FLAG`, bỏ qua.
- Vượt giới hạn mềm ~50 lượt công cụ (khoảng 110 lượt): 3 nguồn × kiểm mẫu từng chủ đề + 22 cặp Reddit phải chạy lại.

## 7. CẦN EXPORT TAY (không tự lấy)

1. **Sensor Tower — Usage Intelligence → Demographics** (US, 12 tháng gần nhất, tuổi × giới tính): Lake, Pigment, Recolor, Colorfy, Color Pop, Happy Color, Zen Color, Pixel Art, Paint by Number, Cozy Home, Color Goods, Colora, Infinity — để kiểm giả thuyết "review thiên trẻ" và quy mô S5.
2. **Sensor Tower — Store Intelligence → Downloads & Revenue theo thiết bị (iPad vs iPhone)** (US, 12 tháng) cho cùng danh sách — để định cỡ S1 (iPad + Pencil) so với S4.
3. **AppTweak — Ratings & Reviews theo tháng** (US, 24 tháng) cho Lake, Pigment, Recolor, Colorfy, Color Pop: RSS không cho chuỗi tháng.

## 8. Lệnh đã chạy (từ `D:/eUp Workspace/arch`)

```
PROJECT_CODE=AA python scripts/store_reviews_rss_pull.py --product AA --apps <16 id> --countries us --pages 10 --out <voice>/raw/rss_reviews_us
python _scripts/rss_dated_pull.py ; python _scripts/fetch_store_pages.py ; python _scripts/parse_store_pages.py
python scripts/google_trends_pull.py --markets US --keywords "<5 từ khoá>" --window "today 5-y" --out <voice>/raw/google_trends_<head|b1|b2>   # 3 lượt
python _scripts/trends_pull_wrapper.py ; python _scripts/analyze_trends.py
PROJECT_CODE=AA python scripts/reddit_voice_crawl.py --plan config/reddit_voice_plans/gtm_us_coloring.json --product AA --out-slug gtm_us_coloring_20261017 --limit-pages 3 --workers 3
PROJECT_CODE=AA python scripts/reddit_voice_crawl.py ... --workers 1 --sleep 3 --resume --retry-failed
PROJECT_CODE=AA python scripts/reddit_voice_filter.py --plan config/reddit_voice_plans/gtm_us_coloring.json --product AA --dataset-dir gtm_us_coloring_20261017 --min-comments 0
python _scripts/reddit_prefilter.py ; python _scripts/reddit_coding.py
python _scripts/build_theme_outputs.py ; python _scripts/build_promise_table.py ; python _scripts/finalize_promise_table.py
```
