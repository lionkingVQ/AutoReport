# Đường lấy dữ liệu chính thức — Apple & Google Play

> **Cập nhật:** 26/08/2026 | **Nguồn:** tài liệu chính thức Apple/Google (mỗi phát hiện kèm URL gốc, đã đọc lại nguồn để phản biện) + đo trực tiếp trên tài khoản thật của danh mục
> 62 phát hiện qua vòng phản biện, 36 phát hiện bị bác vì không xác minh được nguồn.
> Vì sao có file này: repo từng ghi "tạo yêu cầu báo cáo KHÔNG truy hồi quá khứ" và "lịch sử iOS chỉ có ~7 tháng" — cả hai đều SAI, và vì sai nên nhiều tháng dữ liệu bị coi là "không tồn tại" trong khi lấy được.

---

## 1. App Store Connect — Analytics Reports API

### Hai kiểu yêu cầu, phải dùng CẢ HAI

| accessType | Apple mô tả nguyên văn | Dùng để |
|---|---|---|
| `ONE_TIME_SNAPSHOT` | *"provides up-to-the-moment data and goes back as far as is available"* · *"a comprehensive collection of all available historical data"* | **Đổ bù lịch sử.** Không sinh thêm dữ liệu sau ngày tạo |
| `ONGOING` | *"generates daily reports"* | Dòng chảy hằng ngày. Báo cáo đầu tiên về sau **24–48 giờ** |

Mô hình chuẩn: **mỗi app tạo CẢ HAI** — một ONGOING chạy nền, một ONE_TIME_SNAPSHOT để vá lỗ hổng lịch sử.

### Lịch sử lùi được tới đâu

- Hầu hết báo cáo lõi (App Store Downloads, Installations and Deletions, Discovery and Engagement, Purchases, Sessions, Crashes, Pre-orders, Opt-in): **từ 01/01/2024**.
- Riêng Subscription Event / Subscription State: **từ 01/01/2025**.
- Không có dữ liệu trước 2024.

### Ba giới hạn cứng — thiết kế lịch kéo phải tính vào

| Giới hạn | Con số | Hệ quả |
|---|---|---|
| Bản dữ liệu tồn tại | **35 ngày** rồi Apple tự xoá | Không kéo trong 35 ngày là mất vĩnh viễn phần rơi ra ngoài cửa sổ |
| Xin ảnh-chụp lại | **1 lần/tháng mỗi app** (sớm hơn trả 409 STATE_ERROR) | Ảnh-chụp là phao cứu sinh, không phải cơ chế kéo thường xuyên |
| Link tải mảnh dữ liệu | Hết hạn sau **5 phút** | Gọi `/segments` rồi tải NGAY trong cùng tiến trình, không xếp hàng đợi |

Thêm: yêu cầu ONGOING **tự tắt** nếu lâu không kéo (`stoppedDueToInactivity=true`) → phải tạo lại. Tài liệu không nói "lâu" là bao lâu.

### Quyền — nguyên nhân của lỗi 403 khi tạo yêu cầu

Bảng vai trò của Apple cho Analytics Reports API có **đúng ba** giá trị:

| Vai trò | Liệt kê + tải | **Tạo/xoá yêu cầu** |
|---|---|---|
| `ADMIN` | có | **có** |
| `SALES_AND_REPORTS` | có | **không** (ô trống trong bảng của Apple) |
| `FINANCE` | có | **không** |

*"An Admin role is required to request a new Analytics Report type for the first time."*

**Đọc được mà tạo thì 403 = khoá đang ở tầng Sales and Reports hoặc Finance.** KHÔNG phải vì Individual Key: giới hạn chính thức của Individual Key chỉ gồm Provisioning, Sales and Finance, notaryTool — Analytics không nằm trong đó. Individual Key mang đúng vai trò của user tạo ra nó; user không phải Admin thì POST luôn 403.

Cách sửa, rẻ đến đắt:

1. Kiểm JWT có claim `scope` không — có thì bỏ hẳn. (Đã kiểm bộ sinh token của repo: **không có**, nên loại trừ.)
2. Mở Users and Access, xem vai trò của user sở hữu khoá.
3. Tạo **Team Key vai trò Admin** (Users and Access → Integrations → App Store Connect API → **Team Keys** → Access = Admin). Team Key phủ mọi app, không bị khoá theo app như Individual Key.

### Đọc dữ liệu cho đúng

- **Một bản DAILY chứa NHIỀU ngày**, không phải một ngày. `processingDate` là ngày Apple tạo bản; **cột `Date` trong file mới là ngày sự kiện** → ETL phải cắt theo `Date`.
- **Chống trùng:** bản có `processingDate` mới **GHI ĐÈ** bản cũ cho cùng một `Date`. Apple **cấm** gộp bản ghi cùng `Date` từ hai bản khác nhau — sẽ đếm trùng. Tuyệt đối không `UNION ALL`.
- **Đổ bù có thật** nhưng Apple mô tả là *hiếm* và **không công bố chu kỳ** → không lên lịch chờ được. Cách chống: mỗi lần tải bản mới, ghi đè lại mọi `Date` xuất hiện trong file, kể cả ngày đã chốt sổ từ lâu.
- **Mốc chốt số khác nhau theo từng báo cáo**, không đồng loạt 2 ngày: Downloads/Purchases **D-2** · Discovery and Engagement / Subscription **D-3** · Installations and Deletions / Sessions / Crashes **D-5**.
- Số bị **ngưỡng hoá** (bỏ dòng dưới 5 người dùng hoặc 5 thiết bị) và **cộng nhiễu thống kê** — không phải số thô tuyệt đối.
- Định dạng trả về: tab-delimited nén (`.txt.gz`), không phải JSON.

### Phễu cửa hàng iOS lấy ở đâu

- **Impression → Product Page View → Tap**: report **App Store Discovery and Engagement**, tách được theo nguồn truy cập **và** vùng lãnh thổ **ngay ở bản Standard**.
- **Install thật** (cài lên máy, khác "bấm Get"): report **App Store Installations and Deletions**. **KHÔNG cộng thẳng** Install của báo cáo này với First-time Download của App Downloads — hai mẫu số khác nhau.
- **`App Store Search` — tài liệu Apple nói có gồm quảng cáo, nhưng số của bản pull API hành xử như organic thuần.** Trang trợ giúp App Analytics của Apple mô tả nguồn này là gồm lượt xem/tải từ quảng cáo hiện trong kết quả tìm kiếm; giao diện App Analytics và bản xuất tay kiểu cũ gộp Search Ads vào đây. Đo trên bản pull API (`scripts/asc_pull.py`) thì **không**: tuần 03–09/08/2026, Nhật — install nguồn StoreSearch **600** < lượt cài ASA tự khai **995** (một nguồn con không thể nhỏ hơn phần ASA nằm trong nó; kiểm lại trên đĩa 28/10/2026; Việt Nam cùng tuần 1.028 vs 1.014 — một mình số này chưa kết luận). ⇒ **KHÔNG trừ ASA khỏi bản API** (trừ là trừ đôi — thị trường chi ASA nhiều ra số âm); chỉ trừ ở file xuất tay kiểu cũ. Đây là kết luận từ bằng chứng số, không từ câu khẳng định của Apple: chạy lại phép phản chứng (so StoreSearch với install ASA ở thị trường chi nhiều) mỗi khi đổi cách pull hoặc Apple đổi cách chia nguồn. Chi tiết + hai chuẩn file: `asc-data-methodology.md` §1.1.
- **KHÔNG có báo cáo từ khoá tìm kiếm.** Đã verify phủ định 3 đường (mục lục 148 tham chiếu của Analytics Reports · trang filters-and-dimensions · danh mục report). Từ khoá App Store chỉ có ở Apple Ads (paid), không có cho organic.

---

## 2. Google Play Console — tải báo cáo bằng chương trình

### Đường chính thức (đúng thứ repo đang dùng)

Service account + quyền `devstorage.read_only` trên thùng `pubsite_prod_rev_<ID>`. Google cung cấp mẫu Python ngay trong trang trợ giúp. Không cần tài khoản người, không cần đăng nhập.

- **`gsutil` đã bị khai tử**, biến khỏi gói `gcloud` CLI sau **tháng 3/2027**. Lệnh thay thế: `gcloud storage cp`.
- **File CSV trong thùng là UTF-16** — phải chuyển sang UTF-8 trước khi nạp.
- Dữ liệu đổ hằng ngày nhưng **đăng trễ 3–7 ngày**, gộp theo file tháng. Google khuyến cáo **không** xây hệ thống phụ thuộc giờ cập nhật cố định → lịch kéo nên chạy hằng ngày và **luôn tải lại file tháng hiện tại + tháng trước**.

### Đường chính thức thứ hai

**BigQuery Data Transfer Service** có sẵn connector cho Google Play — tự nạp báo cáo từ thùng vào BigQuery theo lịch ngày. Cần vai trò BigQuery Admin trên project **và** quyền reporting trên Play Console.

### Hai cạm bẫy khi đọc số

- **Play không báo cáo impression/conversion của Google Ads** — mọi lượt từ Google Ads gộp vào **một** nguồn truy cập duy nhất. Muốn tách paid với organic ở tầng gian hàng: dùng cột UTM source / UTM campaign, hoặc lấy số từ chính Google Ads API.
- **Store listing acquisitions khác Installs.** Google nói rõ acquisitions luôn thấp hơn installs vì đếm **theo người dùng**, không theo thiết bị. Không đặt hai cột này cạnh nhau mà không ghi rõ hai đơn vị đo.

### Thứ vẫn chỉ có trên giao diện

Đo trực tiếp trên thùng thật (kỳ 07/2026): `store_performance` chỉ có **hai file rời** — `_country.csv` và `_traffic_source.csv`. Hai bảng biên **không dựng lại được bảng chéo**. File nguồn truy cập **có** cột `Search term` thật (27 từ khoá riêng biệt, theo ngày, kèm visitors + acquisitions + CR) nhưng **không có cột quốc gia** → chỉ ở mức toàn cầu, phần đuôi gộp vào `Other`.

Ba thứ không có đường chương trình nào: **bảng chéo quốc gia × nguồn truy cập** · **từ khoá theo từng thị trường** · **benchmark tỉ lệ chuyển đổi ngành**.

> Đường endpoint nội bộ của giao diện (`batchexecute`/jspb) **đã bị loại bỏ có chủ đích** vì vi phạm điều khoản "reverse engineer/circumvent" — xem `scripts/play_console_uiexport_HANDOFF.md`.

---

## 3. Firebase — gửi push, Remote Config, A/B Testing

> Khác §1–§2: mục này dựa trên **đọc cấu hình/mã của repo (28/10/2026) + ghi chú phiên 23/07/2026**, chưa có URL tài liệu gốc kèm từng dòng. Mỗi dòng ghi rõ mức đã kiểm.

### Hiện trạng trong repo (đọc 28/10/2026)

- **Không có MCP Firebase.** `.mcp.json` không khai server `firebase-tools` và `tools/` không có thư mục nào cho Firebase. Gửi push đi qua **`scripts/fcm_send.py --product <MÃ>`** (FCM v1 HTTP API, `messages:send`), dùng **chính khoá dịch vụ GA4/BigQuery của sản phẩm** (`ga4_sa_key` trong `config/projects.json`; chưa khai thì lùi về `config/sa-bigquery.json`). Gửi theo `--topic` (chỉ máy đã subscribe nhận) hoặc `--token` (một máy); luôn chạy `--validate-only` trước.
- **Đã xác nhận cho AA ngày 05/10/2026** (`validate_only` → HTTP 200, ghi ở `config/credentials-registry.md`); sản phẩm khác chưa thử. Gửi thật là hành động ra ngoài, **không thu hồi được** — cần user đồng ý trước.
- **Project FCM của script = `ga4_billing_project` của sản phẩm.** Đúng khi project tính tiền BigQuery cũng là project Firebase (AA: cùng `artasy-68fd4`). Sản phẩm có project tính tiền KHÁC project chứa dữ liệu GA4 thì project script dùng sẽ không phải project Firebase của app — MA là ca này: `ga4_billing_project` = `mazii-mkt`, dữ liệu GA4 ở `handy-platform-656`, và ghi chú 23/07/2026 nói project Firebase của MA là `handy-platform-656`. **Chưa chạy thử, suy từ đọc `scripts/fcm_send.py` + `config/projects.json`.**

### Quyền cần có (theo ghi chú 23/07/2026; chưa kiểm lại với tài liệu Firebase)

| Việc | Role IAM trên project Firebase | Làm được từ Claude? |
|---|---|---|
| Gửi FCM | `roles/firebasecloudmessaging.admin` (script xin scope OAuth `firebase.messaging`) | Có — qua `fcm_send.py` |
| Đọc + ghi Remote Config | `roles/cloudconfig.admin` | Về nguyên tắc có (sửa template, rollback qua ETag); **repo chưa nối** |
| Tạo / chạy experiment A/B Testing | — | **Không** — xem dưới |

Role do **Product** (admin GCP của project) cấp; không tự cấp được từ repo.

### Điều KHÔNG làm được end-to-end

- **A/B Testing: không có API công khai để TẠO hay CHẠY experiment** (chỉ giao diện Firebase Console, tính tới 2026 theo ghi chú). Claude chỉ chuẩn bị được biến Remote Config + audience và đọc/phân tích kết quả; nút "Create experiment" do người bấm trong Console.
- **Nếu sau này nối MCP `firebase-tools` (`npx -y firebase-tools mcp`):** MCP đó **không có cờ read-only** (khác MCP Play/TikTok/ASC của repo), nên an toàn phải dựa vào khoá dịch vụ **quyền tối thiểu** (chỉ hai role ở bảng trên, không Owner/Editor) + bước xác nhận trước khi gửi tự dựng. Dùng khoá riêng, tách khỏi tài khoản người: nếu có người đang `firebase login` trong phiên, MCP có thể dùng nhầm thông tin đăng nhập của người đó. Chưa nối nên chưa kiểm.

### Adsinhouse không phải Firebase

Adsinhouse là hệ quản lý banner in-app riêng; repo chỉ sinh CSV để upload (`scripts/banner/generate.py`), chưa có kết nối API (nối thẳng cần API + token do Product cấp). Không liên quan Firebase.

---

## 4. Apple Ads — lịch sử thay đổi cấu hình (Change History)

- **CÓ API, chìa read-only đọc được** (kiểm 09/11/2026 trên org 173550 bằng `config/asa-api-credentials.json`): `POST https://api.ads.apple.com/v1/change-history/query` (host **api.ads.apple.com**, thuộc Apple Ads Platform API — KHÁC host `api.searchads.apple.com/api/v5` của Campaign Management API; gọi nhầm host cũ với đường `/api/v1/…` trả 503). Cùng token OAuth và header `X-AP-Context: orgId=…` như các lệnh ASA khác.
- Body bắt buộc có filter `eventTime` (`BETWEEN`/`GREATER_THAN`/`LESS_THAN`, tối đa **6 tháng** lùi lại); lọc thêm theo `campaignId`, `adGroupId`, `entityType` (Campaign, AdGroup, Keyword, NegativeKeyword, Ad…), `eventType` (CREATE/UPDATE/DELETE), `userType` (CUSTOMER = làm tay trên giao diện, CUSTOMER_API = qua API).
- Đặt `options.metadata` = `latest` hoặc `snapshot` thì mỗi dòng có `metas[].detailId`; gọi `GET https://api.ads.apple.com/v1/change-history/{detailId}` để lấy giá trị **trước → sau** từng trường (bid, CPA cap, budget, status…).
- Ghi lại cả thay đổi làm tay trên giao diện, nên dùng được để đối chiếu đổi cấu hình với biến động CPI/volume — không cần tự chụp cấu hình hằng ngày. Tài liệu: developer.apple.com/documentation/apple-ads-platform-api/change-history-endpoints.
- Nguồn bên thứ ba cho biết Campaign Management API cũ ngừng vào 26/01/2027 — **chưa đối chiếu với trang của Apple**, kiểm lại trước khi lên kế hoạch chuyển script.

## 5. Meta Ads — nhật ký thay đổi (Activity Log)

- `GET https://graph.facebook.com/v23.0/act_<id>/activities?since=YYYY-MM-DD&until=YYYY-MM-DD&fields=event_type,event_time,object_id,object_name,extra_data` (hoặc MCP `meta_activity_log` với `account`). Có đổi budget (`update_ad_set_budget`, `update_campaign_budget` — `extra_data` chứa số cũ/mới), creative (`update_ad_creative`, `create_ad`), bid strategy, optimization goal, target, trạng thái (kiểm 09/11/2026).
- **BẪY:** phải gọi đúng ad account chứa camp. Token thấy nhiều ad account (`/me/adaccounts`); camp của nhiều sản phẩm KHÔNG nằm ở `primary_ad_account`. Gọi nhầm tài khoản chỉ ra vài sự kiện trạng thái → dễ kết luận sai "Meta không có lịch sử budget/creative" (đã xảy ra 09/11/2026). Dò tài khoản bằng `/act_<id>/campaigns?filtering=[{"field":"name","operator":"CONTAIN","value":"<tên camp>"}]` trên từng tài khoản của `/me/adaccounts`.

## 6. TikTok Ads — Change Log

- Bất đồng bộ, 3 bước (kiểm 09/11/2026 với `config/tiktok-credentials.json`):
  1. `POST https://business-api.tiktok.com/open_api/v1.3/changelog/task/create/` body `{"advertiser_id": "...", "start_time": "YYYY-MM-DD HH:MM:SS", "end_time": "..."}` → `task_id`.
  2. `GET …/changelog/task/check/?advertiser_id=…&task_id=…` → chờ `status = SUCCESS`.
  3. `GET …/changelog/task/download/?advertiser_id=…&task_id=…` → `data.changelog` là CSV: dòng tóm tắt (Budget changes / Bid changes / Status changes) rồi bảng `Time, log_object_type, Object ID, Object, Operator, Source, App ID, Activity details` (trước → sau).
- Header `Access-Token`. Có cả thay đổi do hệ thống tự làm (Source = Platform-generated Change, vd duyệt ad) — lọc theo Source khi đánh giá thay đổi do người.
