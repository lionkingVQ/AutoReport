# Bản đồ năng lực — Meta Developer App & TikTok Developer App

> **Loại:** Reference
> **Cập nhật:** 20/08/2026 | **Nguồn:** tài liệu chính thức Meta for Developers (docs index + permissions reference) và TikTok (developers.tiktok.com/products, business-api portal) tra ngày 20/08/2026; scope token thực tế đọc từ `config/meta-credentials.json` + `config/tiktok-credentials.json`.
> Trả lời câu hỏi: **một app dev trên hai nền tảng này làm được TẤT CẢ những gì** — không chỉ phần hệ thống đang nối. Ba trạng thái dùng xuyên file: ✅ đang dùng · 🟡 token/app đã có quyền, chưa nối · 🔴 cần xin duyệt hoặc bị giới hạn.

---

## 1. Meta — một app có thể bật những "sản phẩm" nào

Meta gom mọi thứ vào **một app**, bật thêm sản phẩm là bật thêm quyền (scope). Bốn nhóm lớn:

### 1.1 Quảng cáo (Marketing API)

| Làm được gì | Trạng thái |
|---|---|
| Tạo/sửa/tạm dừng campaign–adset–ad, đổi ngân sách/bid, đặt luật tự động (ad rules) | ✅ (đang khoá chỉ-đọc) |
| Số liệu + cắt lớp: tuổi, giới, vùng, vị trí hiển thị, giờ, thiết bị, hành động, cửa sổ attribution | ✅ |
| Creative: tải ảnh/video, dynamic creative, xem trước ad, hiệu quả từng asset, đường cong giữ chân từng giây | ✅ |
| Tệp đối tượng: custom audience (upload CRM đã băm, web, app, tương tác), lookalike, lookalike theo giá trị | 🟡 |
| Tra targeting: sở thích/hành vi/nhân khẩu + ước lượng kích cỡ tệp, ước lượng phân phối | 🟡 |
| Mua theo Reach & Frequency, reserved buying | 🟡 |
| Đo lường nhân quả: Brand Lift / Conversion Lift study, A/B test | ✅ (2 lệnh đọc study) |
| Conversions API (event server-side cho web), App Events, Offline Conversions, CAPI Gateway | 🟡 (chưa dựng đường event) |
| Lead ads: nhận lead realtime qua webhook + kéo lead từ form | 🟡 (đã có quyền `leads_retrieval`) |
| Catalog / Commerce: quản lý danh mục sản phẩm, Advantage+ catalog ads | 🟡 (đã có `catalog_management`) |
| Business Manager: thêm/xoá người, phân quyền asset, hạn mức chi, đọc thông tin thanh toán | 🟡 |
| Partnership Ads (chạy ads trên bài của KOL, whitelisting) | 🟡 (đã có 3 scope branded content) |
| Audience Network insights (nếu app có bán inventory quảng cáo) | 🟡 |
| App Ads: cấu hình app event, SKAdNetwork, App Links / deep link | 🟡 |
| **Ad Library API** (xem quảng cáo đối thủ) | 🔴 phải xác minh danh tính; **ngoài EU/UK chỉ trả quảng cáo chính trị/xã hội** → không dùng để soi creative đối thủ ở thị trường mình |
| **Creator Discovery / Creator Marketplace API** (tìm + chấm KOL, gửi brief) | 🔴 allowlist đối tác |
| MCP server chính chủ của Meta cho ads (`ads_mcp_management`) | 🔴 chưa xin scope |

### 1.2 Kênh sở hữu (organic)

| Làm được gì | Trạng thái |
|---|---|
| Facebook Page: đăng/xoá bài (ảnh, video, Reels, link), livestream, Stories | 🟡 (`pages_manage_posts`, `publish_video`) |
| Page insights: reach, impression, tương tác, giữ chân video, follow, nhân khẩu người theo dõi; insights từng bài | 🟡 (`pages_read_engagement`, `read_insights`) |
| Comment Page: đọc, ẩn, xoá, trả lời | ✅ đọc (`meta_organic_voice.py comments`) |
| Instagram: publish feed/carousel/Reels/Stories | 🟡 (`instagram_content_publish`) |
| Instagram insights account + từng bài + Story | 🟡 (`instagram_manage_insights`) |
| Comment + mention Instagram | ✅ đọc (`meta_organic_voice.py comments` / `mentions`) |
| **Hashtag Search**: lấy bài công khai theo hashtag (giới hạn 30 hashtag/7 ngày) | ✅ (`meta_organic_voice.py hashtag`, có sổ hạn mức) |
| **Business Discovery**: đọc số công khai của account đối thủ (follower, số bài, like/comment từng bài) | ✅ (`meta_organic_voice.py compet`, 13 account đã verify) — đường chính thống duy nhất để benchmark đối thủ IG |
| Product tagging trên bài IG | 🔴 cần scope shopping |
| Threads: đăng bài, reply, insights, tìm theo keyword, mention, profile discovery | 🔴 chỉ có `threads_business_basic` (dùng cho ads), chưa có scope publish/insights |
| Webhook realtime: comment mới, mention, lead mới, tin nhắn, trạng thái duyệt ad | 🟡 |

### 1.3 Nhắn tin / CRM

Messenger Platform (bot + Marketing Messages có phí), Instagram DM API, WhatsApp Business Cloud API (template message, WhatsApp Flows), Facebook Login / Limited Login (đăng nhập vào app).
→ **🔴 chưa có scope nào trong nhóm này.** Đây là mảng retention/CRM lớn nhất còn trống; cần App Review riêng cho từng nhóm.

### 1.4 Còn lại

Meta Pixel + App Events SDK, Social Plugins / Embed, Instant Games, Data Portability, Wit.ai (NLP), Meta Model API (Llama).

### 1.5 Quyền token hiện tại (system user, không hết hạn)

`ads_management` · `ads_read` · `business_management` · `catalog_management` · `pages_manage_ads` · `pages_read_engagement` · `pages_read_user_content` · `pages_manage_posts` · `pages_manage_metadata` · `pages_manage_engagement` · `pages_show_list` · `instagram_basic` · `instagram_manage_comments` · `instagram_manage_insights` · `instagram_content_publish` · `instagram_manage_contents` · `instagram_branded_content_brand` · `instagram_branded_content_ads_brand` · `facebook_branded_content_ads_brand` · `read_audience_network_insights` · `read_insights` · `publish_video` · `leads_retrieval` · `threads_business_basic`

**Mở được ngay, không cần duyệt thêm:** đăng bài FB/IG tự động · đọc insights organic + comment · hashtag search · business discovery đối thủ IG · lấy lead form realtime · Partnership Ads với KOL · catalog · tệp đối tượng + lookalike.

**Cổng chặn (cần App Review / allowlist):** DM & WhatsApp · Threads publish/insights · Creator Marketplace · Ad Library · MCP ads chính chủ.

---

## 2. TikTok — hai cổng developer khác nhau

Điểm dễ nhầm nhất: TikTok có **hai nền tảng app riêng biệt**, app bên này không dùng được sản phẩm bên kia.

### 2.1 TikTok API for Business (`business-api.tiktok.com`) — app hiện tại thuộc loại này

| Nhóm | Làm được gì | Trạng thái |
|---|---|---|
| Campaign | CRUD campaign/adgroup/ad, ngân sách, bid, bật/tắt, Smart+, search ads, mọi objective (app, web, lead, shop) | ✅ (đang khoá chỉ-đọc) |
| Creative | tải video/ảnh, ACO tự tối ưu tổ hợp, Spark Ads authorization, identity, hiệu quả từng asset, add-on tương tác | ✅ một phần (Spark Ads đã verify) |
| Audience | custom audience (file/tương tác/app/web/lead), lookalike, chia sẻ tệp cross-account, ước lượng kích cỡ, gợi ý sở thích/keyword | 🟡 (đang có 3 lệnh tra sở thích/vùng/ngôn ngữ) |
| Reporting | báo cáo đồng bộ + không đồng bộ, breakdown theo nước/tuổi/giới/vị trí/sở thích/giờ, báo cáo attribution | ✅ |
| Business Center | quản lý ad account, thành viên & quyền, chuyển tiền, hoá đơn, asset (pixel, catalog, identity) | ✅ đọc |
| Events API 2.0 | event server-side cho web/app/offline, cấu hình pixel + app event, test event | 🟡 |
| Lead Generation | nhận lead Instant Form realtime qua webhook + kéo về, quản lý form | 🟡 |
| Catalog / TikTok Shop | catalog CRUD, product feed, video shopping ads, GMV Max | 🟡 |
| **Organic (Accounts API, open beta)** | với account đã authorize: đăng video, đọc thông tin account, danh sách video + insights (reach, full-watch rate, thời gian xem TB, **nguồn hiển thị**, **nước của người xem**), quản lý comment (đọc/ẩn/xoá/reply/pin), mention, gợi ý bài organic nên boost thành Spark Ads | 🔴 chưa bật — mảng đáng mở nhất |
| TikTok Creator Marketplace (TTCM) | tạo/theo dõi order KOL, lấy số liệu campaign KOL | 🔴 cần quyền đối tác |
| Webhook | lead mới, trạng thái duyệt ad, order TTCM | 🟡 |

### 2.2 TikTok for Developers (`developers.tiktok.com`) — app riêng, hệ thống **chưa có**

| Sản phẩm | Làm được gì | Ghi chú |
|---|---|---|
| Login Kit | cho user đăng nhập bằng TikTok vào app của mình | cần app riêng |
| Content Posting API | đăng trực tiếp / đẩy draft lên tài khoản user từ app ngoài | trước khi qua audit, bài đăng bị khoá ở chế độ riêng tư |
| Display API | đọc profile + danh sách video của chính user đã cấp quyền | quota thấp |
| **Research API** | truy vấn video/comment/user **công khai** theo keyword/hashtag/vùng | 🔴 chỉ cấp cho tổ chức nghiên cứu phi lợi nhuận ở US/EU — doanh nghiệp thương mại gần như không được |
| Commercial Content API | thư viện quảng cáo TikTok (ads của đối thủ) | 🔴 dữ liệu chỉ phủ EEA/thị trường bị quy định |
| Data Portability API | user EEA/UK tự export dữ liệu | không liên quan marketing |
| Share Kit · Embed · Green Screen Kit · Mini Games · Mini Dramas | chia sẻ từ app ra TikTok, nhúng video, tính năng sáng tạo, game/drama trong TikTok | |

**Hệ quả thực tế:** TikTok **không có** API chính thống cho doanh nghiệp thương mại đọc dữ liệu công khai của đối thủ ở thị trường mình. Đó là lý do phần soi bài đối thủ/KOL vẫn phải đi đường tự động hoá giao diện (skill `tiktok-post-analysis`), không phải vì thiếu quyền.

---

## 3. Khoảng trống đáng mở (xếp theo tỉ lệ giá trị / công)

1. ~~**Meta organic mở rộng**~~ — **ĐÃ NỐI 20/08/2026**: `scripts/meta_organic_voice.py` (comment/reply · mention · hashtag công khai · business discovery đối thủ IG), output `Raw Data/Social Data/Graph Voice/`, khai báo đối thủ + hashtag ở `config/social-competitor-registry.json`.
2. **TikTok Organic/Accounts API** — thay đo bằng scrape bằng số chính chủ cho kênh của mình: insights từng video, nguồn hiển thị, nước người xem, comment; kèm gợi ý bài nên boost. Việc cần làm: authorize account + bật nhóm quyền organic.
3. **Đường event server-side hai nền tảng** (Meta Conversions API + TikTok Events API) cho phễu web → tối ưu ads theo hành vi thật, không chỉ install.
4. **Tệp đối tượng theo dữ liệu của mình** (custom audience + lookalike) — đã có quyền, chưa dùng: retarget người chưa trả tiền, loại trừ người đã mua.
5. **Lead ads webhook** — đã có quyền, bật khi nào chạy lead gen.
6. **DM/Messenger/WhatsApp cho CRM** — giá trị cao nhưng cần App Review, coi là dự án riêng.

Không nên trông đợi: Ad Library (Meta) và Commercial Content/Research (TikTok) để soi đối thủ ở thị trường mình — giới hạn theo vùng và theo loại tổ chức, không phải chuyện xin thêm quyền.

---

## 4. Điều kiện & cổng chặn cần nhớ

- **Meta:** app phải xác minh doanh nghiệp; mỗi nhóm scope ngoài phần cơ bản cần App Review + Advanced Access; Marketing API chia tier theo mức chi; vài API chỉ mở cho đối tác trong danh sách. Token hiện tại là **system user** (không hết hạn) nên phần đã cấp quyền dùng được ngay.
- **TikTok Business:** app phải được Business Center + từng advertiser authorize; nhóm quyền organic và TTCM phải apply riêng; token Marketing API không hết hạn (chỉ bị revoke).
- **TikTok Developers:** mỗi sản phẩm apply riêng, phần lớn cần audit trước khi ra khỏi chế độ sandbox; Research/Commercial Content chặn theo vùng + loại tổ chức.

> **Độ tin cậy:** phần Meta đối chiếu trực tiếp trang permissions + docs index chính thức. Phần TikTok Business lấy từ mục lục tài liệu + SDK chính thức và trang sản phẩm; cổng tài liệu TikTok render bằng JavaScript nên danh sách endpoint chi tiết cần tra lại tại thời điểm triển khai từng nhóm.
