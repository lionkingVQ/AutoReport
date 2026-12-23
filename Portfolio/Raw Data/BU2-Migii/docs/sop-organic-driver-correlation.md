# SOP: Đánh giá tương quan các yếu tố ảnh hưởng đến User Organic

**Ngày tạo:** 15/10/2026 · **Phạm vi:** dòng Migii (JLPT / TOPIK / HSK), mở rộng được cho app eUp khác
**Khung yếu tố:** Causal Framework §4.1 (skill BA Marketing) + phễu/mùa vụ/evidence (skill CMO EdTech)
**Kế thừa:** [[2026-10-13-migii-social-impact-business-metrics]] (đã làm 4 lớp L1–L4 cho riêng yếu tố social). SOP này mở rộng ra **mọi yếu tố** và chạy chúng **cùng lúc trong một mô hình**.
**Đối chiếu chiến lược:** [[STRATEGY_4M_2026-2028]]: điểm yếu #4 "Organic installs giảm −30%" và quyết định **D9: ID tạm dừng paid ads 2 tuần để đo organic baseline**. SOP này là công cụ đo cho D9.

> Nhãn: `[DATA]` số đo được · `[INSIGHT]` diễn giải · `[ĐỀ XUẤT]` việc cần làm.
> Đây là phương pháp **quan sát + thí nghiệm**. Tương quan ≠ nhân quả. Mỗi kết luận phải ghi rõ tầng bằng chứng (mục 4.6).

---

## 1. Câu hỏi cần trả lời

1. Organic của **sản phẩm × thị trường × platform** đang thay đổi vì **yếu tố nào**, và mỗi yếu tố đóng góp **bao nhiêu %**?
2. Mỗi yếu tố tác động **sau bao lâu** (độ trễ) và **bao nhiêu** (độ co giãn: yếu tố tăng 10% thì organic tăng bao nhiêu %)?
3. Yếu tố nào **chủ động điều khiển được** (ASO, social, booking, release, rating) và yếu tố nào **chỉ cần kiểm soát** (mùa thi, trend, đối thủ)?

---

## 2. Biến phụ thuộc: định nghĩa lại "organic" trước khi đo

Organic theo định nghĩa eUp (`User Tổng − User Ads`) là **phần dư**. Mọi sai số của ads attribution đều dồn vào đây. Vì vậy phải đo organic theo **3 lớp song song**:

| Lớp | Định nghĩa | Nguồn | Dùng để |
|---|---|---|---|
| **Y1: Organic kinh doanh** | `User Organic` Power BI "MKT — Business Metrics" = `Total User − User Ads` (đã đối soát 15/10: khớp 100%, **gồm cả lượt cài lại**, 22–44% Total User). Nên tách thêm `NU − Ads` (organic cài mới) | Power BI (`powerbi_api.py`) | Khớp báo cáo tuần/tháng |
| **Y2: Organic store Android** | Acquisitions của `Google Play search` + `Google Play explore`. **Không** tính `Ads and referrals`, vì nhóm này chứa cả cài từ UAC search (xem 5.2) | GCS Play `store_performance_*_traffic_source` | Biến chính để mô hình hóa |
| **Y3: Organic store iOS** | First-time download, nguồn `App Store search` + `App Store browse`, trừ install ASA (nếu có chạy) | ASC Analytics `App Downloads Detailed` | Biến chính để mô hình hóa iOS |

**Tách nhỏ Y2/Y3 theo nguồn để biết organic đến từ đâu:**
- **Brand search:** search term chứa "migii" / "migi". Đây là chỉ báo sức mạnh thương hiệu, chịu tác động của social, booking, WOM và halo từ ads.
- **Generic search:** "jlpt", "belajar bahasa jepang", "hiragana"… Phụ thuộc ranking và ASO.
- **Explore/browse:** đề xuất, danh mục, featured. Phụ thuộc chất lượng app (vitals, retention, rating) và editorial.
- **Referral:** web và app khác (UTM). Phụ thuộc social, web luyện thi, đối tác.

**Đơn vị phân tích:** sản phẩm × thị trường × platform × **tuần ISO** (theo ngày khi làm event study).
**Độ dài tối thiểu:** 52 tuần, để có đủ một vòng mùa thi.

**Quy tắc L0, đối soát trước khi phân tích:**
- So Y1 với Y2 + Y3 theo tuần. Nếu lệch hơn 15% thì **ghi chú, không gộp**.
- **Không so NU 2024 với 2025 trong Power BI.** Năm 2024 chỉ có Android, nên cách đếm đã thay đổi (theo báo cáo 13/10).
- Đánh dấu tuần bất thường: data lỗi, BQ thiếu ngày, store trễ số.

---

## 3. Cây yếu tố → biến đo → nguồn dữ liệu (đã kiểm tra kết nối 15/10/2026)

Trạng thái: ✅ kéo được tự động · 🟡 có nhưng thủ công/hạn chế · ❌ chưa có

### 3.1 Nhóm A: Store & ASO (điều khiển được)

| Yếu tố | Biến đo | Nguồn | Trạng thái |
|---|---|---|---|
| Ranking từ khóa | Rank + traffic score **hằng ngày** theo keyword × nước × platform | **Sensor Tower ASO → Performance Tracking** (API `aso_performance_tracking_chart`, xem 3.6) | ✅ Android từ 01/2024, iOS từ 01/2025 |
| Proxy ranking (đối chiếu) | Visitors và acquisitions theo **search term** (toàn cầu) | Play `store_performance` traffic_source | ✅ (chỉ keyword vượt ngưỡng; keyword nhỏ gộp vào "Other") |
| Impression store iOS | Impressions/page view theo `App Store search` / `browse` | ASC `discovery_engagement` (account `apple-2`) | ✅ |
| CR trang store | Store listing conversion rate theo nguồn và theo nước | Play `store_performance` (traffic_source / country) | ✅ |
| Thay đổi metadata/visual | Ngày đổi name, subtitle, promo text, short/long description, icon, screenshot, feature graphic (dạng sự kiện, có before/after) | **Sensor Tower `get_app_update_history`** theo app × nước (xem 3.6) | ✅ (thiếu iOS keyword field ẩn, cần team ASO bổ sung) |
| Thay đổi của đối thủ | Ngày đối thủ đổi metadata hoặc release (cùng endpoint) | Sensor Tower `get_app_update_history` | ✅ |
| Thí nghiệm listing | Kết quả Store Listing Experiment / Product Page Optimization | Play Console UI · ASC `asc_list_pp_experiments` | 🟡 |
| Featured / editorial | Ngày được feature | Play/ASC UI, Sensor Tower featuring | 🟡 |

### 3.2 Nhóm B: Thương hiệu, social, WOM (điều khiển được một phần)

| Yếu tố | Biến đo | Nguồn | Trạng thái |
|---|---|---|---|
| Social organic | Reach, engagement, follower mới, số bài theo fanpage | Power BI "Dashboard Social" (script `social_impact_migii_fetch.py`) | ✅ (FB từ 04/2025; TikTok, Threads, IG TOPIK chưa đủ) |
| Booking KOL/KOC, seeding | Từng bài booking: **ngày đăng**, kênh, KOL (`owner`), follower, project, nước, spend, view, like, comment, share, link | Power BI "Dashboard Social", trang **Booking Performance**, bảng `all_booking` (xem 3.7) | ✅ từ 01/2026 |
| Booking (tổng chi phí, đối soát) | `ME Booking` theo ngày × nước | Power BI Business Metrics | ✅ |
| Click từ social vào store | Acquisitions có `UTM source` | Play `store_performance` (đang thấy `apps.facebook.com`, `apps.instagram.com`) · GA4 `firstUserSource` | 🟡 phần lớn link chưa gắn UTM |
| Nhu cầu thương hiệu | Brand search (Y2 nhánh brand) · Google Trends "migii" | Play search term · Google Trends | ✅ |
| WOM / referral | Cài từ referral, mời bạn bè (nếu app có event) | GA4 event · Play UTM | 🟡 |

### 3.3 Nhóm C: Thị trường & mùa vụ (chỉ kiểm soát)

| Yếu tố | Biến đo | Nguồn | Trạng thái |
|---|---|---|---|
| Mùa thi | Dummy theo tuần: T−8 đến T0 trước kỳ thi JLPT (7, 12), TOPIK, HSK theo nước; tuần công bố kết quả | Lịch thi chính thức (lập bảng 1 lần) | 🟡 cần lập bảng |
| Nhu cầu chung của thị trường | Google Trends theo chủ đề × nước · Naver DataLab (KR) | `Data_review_2026/03-Thi-truong/google-trends/` · `scripts/data_review_2026_naver_datalab.py` | ✅ (cần chuyển sang chuỗi theo tuần) |
| Lễ Tết, back-to-school | Dummy theo nước | Lịch | 🟡 |
| Chính sách bên ngoài | Sự kiện: visa, xuất khẩu lao động, đổi format thi | Log thủ công | ❌ |
| Đối thủ | Download, doanh thu ước tính, ngày update của top đối thủ | Sensor Tower qua Chrome (xem memory) · `data_review_2026_appstore_version_history.py` | 🟡 |

### 3.4 Nhóm D: Ads spillover & sale (kiểm soát bắt buộc)

| Yếu tố | Biến đo | Nguồn | Trạng thái |
|---|---|---|---|
| Ngân sách ads theo kênh | Spend, impression, install theo ngày × nước | Meta (`act_275799364` là account eUp dùng chung, phải lọc campaign theo app) · TikTok · Google UAC (Power BI) · ASA | ✅ Meta, TikTok · 🟡 UAC, ASA qua Power BI |
| Ads trong store | Acquisitions `Ads and referrals` có search term | Play `store_performance` | ✅ |
| Sale / khuyến mãi | Tỷ lệ ngày sale trong tuần × nước (có phạm vi thị trường) | `scripts/sale_calendar_parse.py` (xlsx "Lịch Sale [CS-MKT]", sheet "Lịch sale YYYY"); `scripts/parse_jlpt_sale_calendar.py` cho bản CSV của riêng JLPT | ✅ |

### 3.5 Nhóm E: Chất lượng sản phẩm (gián tiếp qua thuật toán store)

| Yếu tố | Biến đo | Nguồn | Trạng thái |
|---|---|---|---|
| Rating | Rating trung bình theo ngày, phân bố sao | Play `play_get_ratings_detail` · ASC `asc_get_review_stats` | ✅ |
| Crash / ANR | Crash rate, ANR rate theo ngày | `playstore_vitals_overview` (MCP `playstore`) | ✅ · ❌ `play-console` (Reporting API chưa bật trên GCP) |
| Retention | D1/D7 cohort theo tuần cài | GA4 / BigQuery | ✅ |
| Release | Ngày phát hành version (dạng sự kiện) | Store version history · Jira | 🟡 |
| Uninstall | Uninstall theo ngày | GCS Play `stats/installs` (`fetch_store_play.py`) | ✅ |

### 3.6 Sensor Tower cho nhóm A (đã kiểm chứng 15/10/2026)

> **Quy tắc từ 22/10/2026:** Vẫn kéo dữ liệu qua phiên Chrome đã đăng nhập như bình thường, nhưng **không tạo tải bất thường**. Ngày 21/10 một tài khoản bị khoá sau một vòng lặp khoảng 50 request.
> - Mỗi lần chạy chỉ gồm **ít request**, khoảng 10–15. Giữa các request nghỉ vài giây. Thà chia thành nhiều lần chạy nhỏ, cách nhau một quãng, còn hơn một vòng lặp dài.
> - **Không** chạy vòng lặp hàng chục hay hàng trăm request liên tục.
> - **Không** chạy script headless, **không** tự đăng nhập (`sensortower_login.py`), **không** dùng file cookie lưu sẵn.
> - Báo user trước khi kéo. Nếu gặp trang access-restricted thì dừng ngay, không thử lại.

Kéo qua phiên Chrome đã đăng nhập Sensor Tower (fetch same-origin trên `app.sensortower.com`, kèm header `X-CSRF-Token`). Cách này giống các script crawl có sẵn trong `data/raw/sensortower/`.

**a. Keyword ranking theo ngày**
- `POST /api/v2/apps/facets?query_identifier=aso_performance_tracking_chart`
- Body: `breakdowns [["keyword","date"]]`; facets `keyword`, `keyword_rank`, `keyword_traffic`, `date` (granularity `day` / `week`); filters `keyword_view_id`, `start_date`, `end_date`, `regions`, `devices` (`iphone` / `android`), `os`, `keywords[]`.
- Kết quả: mỗi dòng = keyword × ngày × rank × traffic score.
- `keyword_view_id` lấy từ `GET /api/app_intel/user_apps`. Mỗi app Migii (JLPT, TOPIK, HSK × iOS/Android) có 1 view, và **một view dùng được cho mọi nước** (ví dụ view JLPT iOS gốc ID vẫn truy vấn được VN).
- `[DATA]` Test JLPT: iOS VN, 5 keyword, 01/2025 → 10/2026: 3.260 dòng, ~99% ngày có rank. Android ID, 3 keyword, 01/2024 → 10/2026: 2.114 dòng.
- **Lưu ý:** cần một bộ keyword lõi cố định theo nước (20–30 keyword: brand, generic, đối thủ). Lấy từ danh sách đã nghiên cứu trong `data/operational/marketing/2025/ua-keywords/` và từ search term thật trên Play. Biến đưa vào mô hình L3:
  - **Rank trung bình có trọng số traffic** của nhóm generic.
  - **Số keyword ở top 3 / top 10.**

**b. ASO change log (Migii và đối thủ)**
- `GET /api/{android|ios}/app_update/get_app_update_history?app_id=…&country=…` → `update_data` = [[ngày, {field: before/after}]].
- Field có: `name`, `subtitle`, `promo_text`, `short_description`, `description`, `icon`, `screenshot`, `feature_graphic`, `version`, `featured_user_feedback`, `related_app`.
- `[DATA]` JLPT Android VN: 846 bản ghi từ 2019, mới nhất 11/10/2026. Trong đó đổi name 12 lần, short description 14, description 13, screenshot 36, icon 29.
- **Không có:** iOS keyword field (100 ký tự, ẩn với bên ngoài). Team ASO cần bổ sung ngày đổi keyword field vào log riêng.
- Cách dùng trong L4: mỗi lần đổi `name`, `subtitle`, `short_description` hoặc `screenshot` là một sự kiện. Đo rank (a) và Y2/Y3 trong 14 ngày trước so với 14–28 ngày sau, có đối chứng là platform hoặc nước không đổi.

**c. Nguồn download ước tính (Migii và đối thủ)**
- `GET /api/unified/downloads_by_sources?app_ids[]={unified_id}&countries[]=VN&date_granularity=daily|monthly&start_date=&end_date=`
- Mỗi ngày (hoặc tháng) trả về: `organic_search`, `organic_browse`, `paid`, `paid_search`, `browser`, ở dạng số tuyệt đối (`_abs`) và tỷ trọng (`_frac`).
- `[DATA]` JLPT VN T9/2026: organic 3.659 (search 2.029, browse 1.630), paid 411, paid search 683. Có số liệu từ 2023.
- Dùng làm:
  1. ~~Đối chứng thị trường~~: **không dùng được.** Pilot 15/10 cho thấy endpoint chỉ trả số cho 1–2 trong 100 đối thủ JLPT. Đối chứng thị trường thay bằng **tổng download (units) theo ngày của nhóm đối thủ** qua `POST /api/apps/timeseries/unified_apps` (body có `date_granularity: 'daily'`, `timeseries: ['date','units']`, `entities.app_ids` = id platform; timestamp trả về dạng epoch giây). Lưu ý: nhóm "JLPT Competitors" **không phủ VN**.
  2. **Benchmark tỷ trọng organic** của Migii so với đối thủ.
  3. **Kiểm tra chéo Y2/Y3.** Đây là số ước tính, nên chỉ dùng để so sánh tương đối, không thay số store.
- Unified id lấy qua `POST /api/unified/internal_entities` với `{ios_app_ids, android_app_ids}`. Migii: JLPT `5cdbb67e67dfca263eee2822`, TOPIK `62903489d8ea907ef500ec5e`, HSK `63bfb876426d5c025d238691`.

**d. Thứ hạng category (proxy cho nhánh Explore/Browse)**
- `GET /api/{os}/category/app_category_ranking_summary?app_ids[]=` cho biết category và chart có số liệu.
- `GET /api/{os}/category/category_history?app_ids[]=&categories[]=&chart_type_ids[]=&countries[]=&start_date=&end_date=&is_hourly=false` trả về rank theo ngày.
- `[DATA]` JLPT Android VN, Education / Top Free, 07–09/2026: 92 điểm, rank khoảng 140–170.

**e. Danh sách keyword đang track (để không phải nhập tay)**
- `POST facets?query_identifier=aso_keywords_management_table` với `keyword_view_id` × nước, trong khoảng 14 ngày.
- `[DATA]` JLPT Android: VN 36 keyword, ID 20 keyword. Số keyword đang track theo view: JLPT iOS 299, JLPT Android 262, TOPIK iOS 137, TOPIK Android 247, HSK iOS 285, HSK Android 272.

**f. Kéo một lần: `scripts/sensortower_organic_pull.js`**
- Một script chạy trong tab Sensor Tower đã đăng nhập, kéo cả 4 nhóm (a, b, c, d) cho 3 app Migii × 5 nước (thêm đối thủ trong `CONFIG.competitors`), rồi tải về một file `YYYY-MM-DD-st-organic-pull.json` để đặt vào `data/raw/sensortower/`.
- Theo dõi tiến độ qua `window.__stOrganic`. Lỗi từng bước được ghi vào `meta.errors`, script không dừng giữa chừng.
- Đã chạy thử cho JLPT, VN + ID, 08–09/2026: 3.947 bản ghi update, 427 điểm category rank, không lỗi. Phần keyword và sources được kiểm chứng riêng.

**g. Vì sao phải "kết nối lại" và cách tránh** `[DATA]`
- Cookie `sensor_tower_session` **hết hạn sau 30 phút không dùng**: file session của repo marketing lưu lúc 14:07 thì cookie hết hạn 14:37 ngày 07/10. Vì vậy mọi file cookie lưu sẵn đều chết rất nhanh. Chrome của bạn vẫn dùng được vì trình duyệt giữ phiên đăng nhập dài hạn.
- Tài khoản là **Sensor Tower Enterprise nhưng không có API chính thức**: trang tài liệu API trả 403, nên không có token cố định.
- **Cách làm (chốt 22/10/2026):**
  1. **Dùng Chrome làm "cổng" (đang áp dụng).** Kéo trong tab đã đăng nhập (Claude chạy được qua Claude in Chrome), tuân theo giới hạn ở đầu mục 3.6. Với `sensortower_organic_pull.js`, mỗi lần chỉ để `CONFIG` hẹp (1 app × 1–2 nước) và tăng `sleepMs`. Không chạy cả 3 app × 5 nước trong một lần.
  2. ~~Tự động hoàn toàn bằng headless login (`sensortower_login.py`)~~: **ngừng dùng**. Tự đăng nhập và chạy theo lịch dễ bị Sensor Tower coi là bot.
  3. **Về lâu dài:** hỏi account manager Sensor Tower về gói **API token** hoặc Data Feeds chính thức. Cần BO duyệt chi phí.

### 3.7 Booking KOL/KOC từ Power BI (đã kiểm chứng 15/10/2026)

- **Nguồn:** report "Dashboard Social", trang **Booking Performance**, bảng `all_booking`. Truy vấn bằng hàm `q_social()` trong `scripts/social_impact_migii_fetch.py`, dùng chung token Power BI.
- **Cột:** `created_date`, `date`, `channel` (Instagram / Tiktok / Facebook), `media_type`, `owner` (KOL), `follower_count`, `project`, `country`, `currency`, `spend`, `view_count`, `like_count`, `comment_count`, `share_count`, `repost_count`, `save_count`, `link`, `text_content`.
- Có thêm bảng measure `measure_booking` / `compare_booking` (Total Cost, Cost per View, View/Post…) nếu cần khớp với số trên dashboard.
- `[DATA]` Toàn bảng có 637 bài. Migii có 115 bài từ **31/01/2026 đến 08/10/2026**:

| Sản phẩm · thị trường | Số bài | Spend | Kênh |
|---|---|---|---|
| JLPT · Indonesia | 28 | 58,0 tr | Instagram |
| TOPIK · Vietnam | 24 | 21,0 tr | Instagram, TikTok |
| JLPT · Vietnam | 12 | 15,2 tr | TikTok |
| HSK · Vietnam | 10 | 14,4 tr | TikTok |
| JLPT · Taiwan | 11 | 45,3 tr | Instagram |
| JLPT · Other / JP / KR / TH | 23 | 68,3 tr | Facebook, Instagram, TikTok |

- **Cần xác nhận trước khi dùng:**
  - Đơn vị `spend`: cột `currency` ghi IDR/USD/JPY nhưng giá trị có vẻ đã quy đổi sang VND (ví dụ JLPT ID ~2 triệu/bài). Cần đối soát với `ME Booking` của Business Metrics.
  - Chuỗi chỉ có **từ 01/2026** (khoảng 9 tháng). Đủ cho L4 (event study theo từng bài). Với L3, chỉ đủ khi gộp nhiều thị trường thành panel.
  - Một số bài có `spend = 0` hoặc `currency` trống, cần loại hoặc hỏi lại team.
- **Cách dùng:**
  - **L4:** mỗi bài là một sự kiện tại ngày `created_date` × nước. Đo **brand search** (Play search term chứa "migii"), Y2/Y3 của nước đó, và `organic_search` từ Sensor Tower (3.6c), so 7 ngày sau với 14 ngày trước. Đối chứng là nước không có booking.
  - **L3:** cộng `spend` và `view_count` theo tuần × nước làm biến nhóm B.

---

## 4. Phương pháp: 6 lớp, đi từ đơn giản đến chặt chẽ

Mỗi lớp trả lời một câu hỏi. Không bỏ qua L0 và L1, vì hai lớp này loại được khoảng 50% "kết luận sai" trước khi chạy thống kê.

### L0. Đối soát dữ liệu
Xem mục 2. Output: bảng **"tuần đáng tin"** và ghi chú lệch nguồn.

### L1. Phân rã kế toán: organic thay đổi ở nguồn nào?
Đây là bước không cần thống kê, chỉ cộng trừ:

```
ΔOrganic = Δ(Brand search) + Δ(Generic search) + Δ(Explore/Browse) + Δ(Referral)
Mỗi nhánh = Visitors (hoặc Impressions) × Store CR
→ Δnhánh = ΔVisitors_effect + ΔCR_effect  (dùng cùng công thức decomposition với Revenue ở skill BA §8)
```

**Cách đọc:**
- Brand search giảm: nghi nhóm B (social, booking, WOM) hoặc nhóm D (giảm ads làm mất halo).
- Generic search giảm mà CR giữ nguyên: nghi ranking (nhóm A) hoặc trend thị trường (nhóm C).
- Visitors giữ nguyên nhưng CR giảm: nghi trang store (screenshot, rating) hoặc đối thủ.
- Explore giảm: nghi chất lượng app (nhóm E) hoặc mất featured.

Output: bảng waterfall theo tuần/tháng cho từng sản phẩm × thị trường × platform.

### L2. Tương quan có độ trễ, từng yếu tố một
- Biến đổi chuỗi theo **% thay đổi tuần (Δlog)** để khử xu hướng. Làm thêm phiên bản **YoY theo tuần** để khử mùa vụ.
- **Spearman** giữa Δlog(yếu tố) và Δlog(nhánh organic tương ứng), độ trễ **−1 đến +4 tuần**. Độ trễ −1 là phép thử chiều ngược: nếu tương quan ở −1 mạnh thì yếu tố đang chạy theo organic, không phải ngược lại.
- Ghép **đúng nhánh**: social ↔ brand search, ranking ↔ generic search, vitals ↔ explore. Không ghép mọi yếu tố với tổng organic.
- **Chỉ dùng để sàng lọc.** Yếu tố có |ρ| < 0,15 hoặc không ổn định giữa các thị trường thì xếp ưu tiên thấp.

### L3. Hồi quy đa biến: tách đóng góp khi các yếu tố cùng chạy
Mô hình chuẩn (theo tuần, cho từng sản phẩm × thị trường × platform, hoặc panel gộp các thị trường):

```
log(Organic_t) = α
   + β1·log(Social reach)_t…t−k + β2·log(Booking spend)_t…t−k        ← nhóm B
   + β3·log(Paid spend hoặc Paid installs)_t                          ← nhóm D (spillover)
   + β4·Proxy ranking / ASO event dummies                              ← nhóm A
   + β5·Rating_t−1 + β6·ANR/Crash_t−1                                  ← nhóm E
   + β7·log(Google Trends)_t + Σ Exam_window + Σ Sale_dummy            ← nhóm C, D
   + γ·log(Organic thị trường đối chứng)_t + trend + dummy tháng + ε
```

- **β = độ co giãn.** Ví dụ β1 = 0,05 nghĩa là reach tăng gấp đôi thì organic tăng khoảng 3,5% (2^0,05 − 1).
- **Đóng góp tương đối:** dùng **dominance analysis / Shapley R²** để chia phần biến động organic được giải thích cho từng nhóm A–E. Đây là con số trả lời câu hỏi "mỗi yếu tố chiếm bao nhiêu %".
- **Kiểm tra bắt buộc:** VIF < 5 (ads và booking thường đi cùng nhau, nếu vượt thì gộp lại); sai số chuẩn HAC (Newey-West); hồi quy lại trên 2 nửa thời gian để xem hệ số có ổn định.
- Nếu có ≥ 104 tuần và nhiều thị trường, dùng thêm **panel fixed-effects** (thị trường × tuần) để tăng độ chính xác.

### L4. Event study / DiD: tác động của các sự kiện rời rạc
Dùng cho yếu tố là **sự kiện**: đổi ASO, release version, bài KOL lớn, được featured, rating sụt, đối thủ launch, ngày tắt/bật ads.
- Cửa sổ: 14 ngày trước, 7–28 ngày sau tùy yếu tố (ASO cần 14–28 ngày để ranking ổn định).
- **DiD:** so với thị trường hoặc platform không có sự kiện. Ví dụ đổi ASO trên Android VN thì đối chứng là iOS VN hoặc Android ID.
- Có **bootstrap CI** và **placebo** (ngày ngẫu nhiên). Tái dùng code trong `scripts/social_impact_migii_analysis.py`.

### L5. Thí nghiệm: nâng lên mức nhân quả
| Thí nghiệm | Yếu tố đo | Cách làm |
|---|---|---|
| **Geo holdout ads** (D9) | Ads spillover (nhóm D) | Tắt paid ở ID 2 tuần, giữ JP/VN làm đối chứng. Đo Y2 brand + generic. Đề xuất mở rộng thành 2 tuần tắt → 2 tuần bật để đo cả 2 chiều |
| **Store Listing Experiment / PPO** | Visual, metadata (nhóm A) | Play Console experiment · ASC Product Page Optimization. Chạy tới khi đạt ý nghĩa thống kê |
| **Bật/tắt social theo thị trường** | Social (nhóm B) | Theo mục 7 của báo cáo social 13/10 |
| **UTM/deeplink cho mọi link social, KOL** | Booking, social (nhóm B) | Đo trực tiếp lượt cài, không phải suy luận |

### L6. Tổng hợp: Scorecard yếu tố
Mỗi lần chạy phân tích (đề xuất **mỗi quý**, hoặc khi organic biến động > 10% MoM) phải ra bảng sau:

| Yếu tố | Nhánh organic | Độ trễ | Độ co giãn (CI95) | % đóng góp (Shapley) | Tầng bằng chứng | Điều khiển được? | Hành động |
|---|---|---|---|---|---|---|---|
| … | Brand / Generic / Explore / Referral | tuần | β [lo, hi] | % | L2 / L3 / L4 / L5 | Có / Không | … |

**Tầng bằng chứng (ghi đúng nhãn Fact / Inference / Hypothesis của skill BA):**
- L5 thí nghiệm → **Fact** (nhân quả).
- L4 DiD có placebo đạt và L3 ổn định → **Inference** mạnh.
- Chỉ có L3 → **Inference**.
- Chỉ có L2 → **Hypothesis**.

---

## 5. Bẫy cần tránh (từ kinh nghiệm dữ liệu eUp)

1. **Mùa thi kéo mọi thứ đi cùng.** Social, ads, booking và organic đều tăng trước kỳ thi, nên tương quan thô luôn bị thổi phồng. Bắt buộc có dummy mùa thi + đối chứng. Báo cáo 13/10: tương quan thô cao, nhưng sau kiểm soát còn rất nhỏ.
2. **"Ads and referrals" trên Play chứa cả search term** (ví dụ `migii jlpt`, `belajar bahasa jepang`). Đó là cài từ UAC search. Nếu tính vào organic thì organic bị thổi phồng; nếu tính brand search mà bỏ qua nhóm này thì halo từ ads bị giấu.
3. **Ngưỡng ẩn danh của Play:** keyword và thị trường nhỏ dồn vào "Other" (thị trường cần ≥ 50 visitors/ngày). Không có bảng chéo country × traffic_source. Search term chỉ có ở cấp **toàn cầu**, nên brand search của từng nước phải suy gián tiếp.
4. **GA4 `firstUserSource` của app** chủ yếu là `(direct)` và gộp cả web (`google/organic` phần lớn là web). Không dùng GA4 làm nguồn chính cho organic app. Chỉ dùng để đo retention và chất lượng user.
5. **Power BI User Organic ≠ NU − Ads** ở một số tháng, và có giá trị âm (JLPT-ID T6/2025). Luôn qua L0.
6. **Meta account `act_275799364` là account chung của eUp.** Phải lọc campaign theo app và nước trước khi dùng spend làm biến.
7. **Tự tương quan theo thời gian:** đừng dùng p-value OLS thường. Dùng HAC và kiểm tra trên nhiều thị trường.

---

## 6. Kết quả test kết nối nguồn (15/10/2026) `[DATA]`

| Nguồn | Tool | Kết quả test (Migii JLPT) |
|---|---|---|
| Play store performance | `play_get_store_performance` (project `MJ`) | ✅ Theo ngày, có Traffic source × Search term × UTM. Ví dụ 01/09/2026: Explore 720 acquisitions / 5.245 visitors (CR 13,7%); Play search "migii jlpt" 286 / 544 (CR 52,6%). `last-7` trả rỗng do GCS trễ số, nên kéo theo khoảng ngày đã đóng |
| App Store Analytics | `asc_get_analytics`, **account `apple-2`**, appId `1463267540` | ✅ First-time download 21–28/09: 6.057 (search 77,3%, app referrer 22,5%). Discovery: 235.722 impressions (search 63,6%, browse 31,1%) |
| GA4 | `ga4_run_report` (jlpt/hsk/topik) | ✅ Chủ yếu `(direct)` (xem bẫy 4) |
| Play ratings | `play_get_ratings_detail` | ✅ Rating theo ngày (JLPT tổng 4,667) |
| Android Vitals | `playstore_vitals_overview` | ✅ JLPT 01–10/10: crash 0,11%, **ANR 0,57%, vượt ngưỡng 0,49%** của Google, có thể làm giảm hiển thị Explore |
| Android Vitals | `play_get_crash_rate` (MCP play-console) | ❌ Play Developer Reporting API chưa bật cho GCP project |
| Meta Ads | `meta_get_insights` | ✅ Account chung, cần lọc campaign theo app |
| TikTok Ads | `tiktok_get_report` | ✅ |
| Power BI (Business Metrics, Social) | `powerbi_api.py` (repo eUp-Marketing-Agents-main) | ✅ đã dùng trong báo cáo 13/10 |
| Sale calendar | `sale_calendar_parse.py` (xlsx, mọi app) · `parse_jlpt_sale_calendar.py` (CSV, JLPT) | ✅ |
| Google Trends / Naver | file trong `Data_review_2026/03-Thi-truong/` | 🟡 đang là snapshot theo tháng, cần kéo theo tuần |
| Keyword ranking hằng ngày | Sensor Tower `aso_performance_tracking_chart` (Chrome) | ✅ Android từ 01/2024, iOS từ 01/2025, theo nước |
| ASO change log | Sensor Tower `get_app_update_history` (Chrome) | ✅ JLPT Android VN 846 bản ghi; thiếu iOS keyword field |
| Nguồn download ước tính (Migii + đối thủ) | Sensor Tower `downloads_by_sources` (Chrome) | ✅ daily/monthly từ 2023 |
| Category rank | Sensor Tower `category_history` (Chrome) | ✅ |
| Booking KOL/KOC từng bài | Power BI Dashboard Social `all_booking` | ✅ Migii 115 bài từ 01/2026 |
| Sensor Tower API chính thức | `app.sensortower.com/api/docs` | ❌ 403, tài khoản chưa có gói API |

---

## 7. Khoảng trống dữ liệu & việc cần làm `[ĐỀ XUẤT]`

| # | Việc | Owner | Ưu tiên | Lý do |
|---|---|---|---|---|
| 1 | Viết script kéo **ASO change log** từ Sensor Tower cho Migii + top đối thủ × 5 nước. Team ASO chỉ cần ghi thêm ngày đổi **iOS keyword field** | BA (script) + ASO | Cao | Đầu vào sự kiện cho L4 nhóm A |
| 2 | Chốt **bộ 20–30 keyword lõi/nước** và viết script kéo rank theo ngày từ Sensor Tower | UA/ASO (chọn keyword) + BA (script) | Cao | Đã có nguồn, không phát sinh chi phí tool mới |
| 3 | Đã có `all_booking` (Power BI). Còn lại: **xác nhận đơn vị `spend`**, và gắn **UTM vào `link`** của các bài booking mới | Marketing + BA | Cao | Để đo trực tiếp lượt cài từ từng KOL |
| 3b | User tự chạy thử `sensortower_login.py` headless trên Mac (hoặc hỏi Sensor Tower về gói API) | Marketing / BO | Trung bình | Bỏ hẳn phụ thuộc vào Chrome khi muốn chạy theo lịch |
| 4 | Gắn **UTM/deeplink** cho mọi link social, KOL → store | Marketing | Cao | Chuyển từ suy luận sang đo trực tiếp |
| 5 | Bật **Play Developer Reporting API** trên GCP project của service account | Tech | Trung bình | Lấy vitals theo nước từ MCP play-console |
| 6 | Lập **bảng lịch thi + lịch lễ** theo nước (2023–2027) | BA | Trung bình | Biến kiểm soát bắt buộc |
| 7 | Script kéo **Google Trends theo tuần** cho chủ đề thi × nước | BA | Trung bình | Biến nhu cầu thị trường |
| 8 | Thiết kế **D9 holdout ID** theo L5 (có đối chứng, đo cả lúc bật lại) | UA + BA | Cao | Đúng quyết định chiến lược đã duyệt |

---

## 8. Lộ trình triển khai

1. **Pilot: Migii JLPT, VN + ID, Android + iOS, 10/2025–09/2026.** Chạy L0 → L1 → L2 → L3, và L4 cho các sự kiện ASO, với dữ liệu đang có, gồm cả ranking và ASO log từ Sensor Tower.
2. Song song: làm việc #1, #3, #4, #6 ở mục 7.
3. Khi D9 chạy: đo L5 holdout, dùng kết quả để **hiệu chỉnh hệ số β3** (spillover ads) trong L3.
4. Mở rộng sang TOPIK, HSK. Từ đó chạy **Scorecard mỗi quý**, đưa vào báo cáo quý marketing.

### 8.1 Quy tắc bắt buộc khi chạy cho danh mục

Bản chạy đầy đủ: [[2026-10-16-organic-driver-portfolio-14-du-an]] (14 app × top 3 thị trường doanh thu); bản tương tác là artifact Organic Driver Atlas.

**Đơn vị phân tích:** dự án × thị trường, gộp Android + iOS (`--combine-platforms`). Power BI cộng theo ngày; rank keyword là trung bình hai platform theo tỷ trọng organic; đổi listing và bản mới tính khi xảy ra ở bất kỳ platform nào. Chỉ tách platform khi cần xem khác biệt Android/iOS. **ASO phải đánh giá theo từng platform**: chỉ số rank gộp trộn hai bộ keyword khác nhau.

**Mười yếu tố:** xu hướng, mùa vụ (2 cặp Fourier, không dùng dummy tháng), biến động chung của app, mùa thi, ASO & keyword, phát hành bản mới, social (reach fanpage), booking KOL/KOC, ads, sale. Social và booking là hai nhóm riêng.

**Sale lấy từ lịch sale CS-MKT, không suy từ số giao dịch.** `python scripts/sale_calendar_parse.py <file.xlsx> <sale_calendar.csv>` đọc sheet "Lịch sale YYYY" → date, app, scope (ALL / ONLY / EXCEPT), markets, partial_day; bỏ ô "Không sale, chỉ hướng dẫn áp mã". Chỉ số "ngày giao dịch tăng vọt" bị nhân quả ngược (ngày đông user thì giao dịch cũng tăng), nên không dùng. Không copy file lịch sale gốc vào repo vì workbook có sheet số tài khoản và mã code.

**Ba mức bằng chứng** (`scripts/organic_driver_evidence.py`, `scripts/organic_driver_scorecard.py`):
- **Đã kiểm chứng:** mô hình tuần vượt mức ngẫu nhiên trong kiểm định hoán vị (mọi độ dịch thời gian từ 8 tuần trở lên, ~75 lần, không bốc ngẫu nhiên để kết quả tái lập được), hệ số có ý nghĩa (HAC), cùng dấu hai nửa kỳ; và phép thử độc lập thứ hai (nếu có) có ý nghĩa cùng chiều: ads → chênh lệch tổng user theo tuần; sale → `scripts/organic_driver_sale_daily.py`; booking → `scripts/organic_driver_social_booking_daily.py` (3 ngày sau bài, kèm phép thử giả 3 ngày trước bài).
- **Có dấu hiệu:** đạt một phần, không phép thử nào trái chiều.
- **Chưa đủ bằng chứng:** không đạt phép thử nào.

**Chi tiết kỹ thuật:**
- Ngưỡng ngẫu nhiên hiển thị là mức R² riêng phải vượt để p hoán vị < 0,05 (không dùng percentile 95 nội suy), để con số và kết luận luôn khớp.
- Biến chỉ có dữ liệu từ giữa kỳ (booking có từ 29/12/2025): phép thử hai nửa kỳ chia đôi trong giai đoạn có dữ liệu.
- Mùa vụ phải qua 3 phép thử: lặp lại hai năm, dự báo ngoài mẫu, đỉnh trùng thời điểm. Với dưới hai năm dữ liệu, sóng Fourier bắt cả biến động chậm không lặp lại, nên không gọi là "mùa vụ" khi chưa qua các phép thử này.
- Xu hướng dùng để kết luận là xu hướng sau kiểm soát (hệ số thời gian trong mô hình đầy đủ), không dùng độ dốc thô.
- Social chỉ kết luận bằng mô hình tuần; reach theo ngày chỉ để tham khảo vì reach tác động theo đợt nội dung kéo dài.
- Khi Chrome chặn tải nhiều file từ `scripts/sensortower_organic_pull.js`: dữ liệu vẫn ở `window.__stOrganicData`; gắn handler `click` ghi vào clipboard (`navigator.clipboard.writeText`), click một lần vào trang, đọc bằng `LANG=en_US.UTF-8 pbpaste`.

**Chuỗi chạy:** fetch Power BI → Sensor Tower → lịch sale → `organic_driver_portfolio.py` → `organic_driver_evidence.py` → hai phép thử theo ngày → `organic_driver_export_dash.py` → `organic_driver_scorecard.py` → `organic_driver_report.py`. Lệnh cụ thể ở phụ lục của báo cáo.

**Pilot đã chạy (15/10/2026):** [[2026-10-15-jlpt-organic-driver-pilot-vn-id]], gồm `scripts/organic_driver_fetch.py` và `scripts/organic_driver_pilot_jlpt.py`. Bài học về phương pháp: (1) category rank là **biến kết quả** (tương quan mạnh nhất ở độ trễ −1), không đưa vào L3; (2) đo cannibalization bằng **chênh lệch tuyệt đối theo tuần** (ΔTotal theo ΔAds), không dùng Δlog; (3) placebo của DiD có thể lệch khỏi 0 (xu hướng tương đối với JP), nên phải so với placebo, không so với 0.

**Output chuẩn:**
- Báo cáo: `reports/analysis/YYYY-MM-DD-[product]-organic-driver-scorecard.md` (+ xlsx đi kèm).
- Script: `scripts/organic_driver_[fetch|analysis].py`. Tái dùng hàm của `social_impact_migii_*.py`, `fetch_store_play.py`, `fetch_store_appstore.py`.
