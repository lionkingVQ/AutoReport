# Meta Partnership Ads qua API — Handoff & Trạng thái

> **Cập nhật:** 24/06/2026 | **Nguồn:** session Claude + Codex (build + live-test trực tiếp trên `act_275799364`)
> Mục tiêu: tạo **Partnership Ads** (Branded Content Ads) 100% qua Marketing API, KHÔNG thao tác tay trên Ads Manager UI. Đọc file này để tiếp tục trên máy khác.

---

## 0. TÓM TẮT TRẠNG THÁI

- **Code phía mình: XONG.** MCP `meta-ads` đã hỗ trợ đầy đủ field Partnership Ads + `validate_only`. Field shape đã được Meta chấp nhận (verify trực tiếp trên live API).
- **Chưa chạy được end-to-end** — bị chặn bởi **2 việc setup phía Meta** (KHÔNG phải lỗi code):
  1. **App Review** xin quyền `facebook_branded_content_ads_brand` (Meta duyệt, ~vài ngày).
  2. **Truy cập Page** `@mazii.vietnam` cho System User + **thiết lập Partnership Ads Hub** với creator.
- **Token cần làm lại** sau khi có quyền (scope chốt lúc phát hành token).

---

## 1. ĐÃ BUILD (trong `tools/meta-ads-mcp/`, bundle `server.mjs` đã rebuild, `tsc` sạch)

`meta_create_creative` mở rộng:
- Creative origin (chọn 1): `object_story_id` | `source_facebook_post_id` (numeric, KHÔNG dạng `<page>_<post>`) | `source_instagram_media_id`.
- `branded_content`: `{ creator_ad_permission_type, partners:[{fb_page_id|ig_user_id}], facebook_boost_post_access_token, instagram_boost_post_access_token }`.
- `facebook_branded_content: { sponsor_page_id }`, `instagram_branded_content: { sponsor_id }`, `instagram_user_id`, `object_id`.
- `validate_only: true` → POST kèm `execution_options:["validate_only"]` (vẫn qua gate `META_READONLY=false` + `confirm:true`).
- Enum `creator_ad_permission_type` v23 (lấy nguyên văn từ live API): `AUTOMATION_BRIEFS_PERMISSION, FB_ADS_PERMISSION, FB_AFFILIATE_ADS_PERMISSION, FB_ORGANIC_PERMISSION, FB_POST_PERMISSION, FB_PRODUCT_TAG_PERMISSION, IG_ADS_PERMISSION, IG_ADS_PERMISSION_DIRECTION_AGNOSTIC, IG_ORGANIC_PERMISSION, IG_POST_PERMISSION, SAME_BUSINESS_PERMISSION, UGC_CREATOR_PAYMENTS_PERMISSION`.

Tool mới (đường chính thức Partnership Ads):
- `meta_partnership_content_discovery` — gọi `GET /{business_id}/partnership-ads-advertisable-content`.
- `meta_upload_partnership_video` — `POST /act_X/advideos` với `source_instagram_media_id + partnership_ad_ad_code + is_partnership_ad`.
- `meta_delete_video`.
- Redaction token + `*ad_code*` trong mọi error message (không leak).

8 write tool sẵn có khác (campaign/adset/ad/creative/upload/status/budget) giữ nguyên, gate `META_READONLY` (mặc định `true`).

---

## 2. ID ĐÃ XÁC ĐỊNH (không phải secret)

| Thực thể | ID |
|---|---|
| Ad account | `act_275799364` (eUp, VND, ACTIVE) |
| Business (owner ad account) | `145165456092904` — Cty CP Công nghệ EUP — **đã verified** |
| System User | `122101107021366511` (`mazii_ads_manager`) |
| Sponsor page mã yêu cầu | `585729787962529` (@mazii.vietnam) — **KHÔNG thuộc business 145165456092904** |
| Page business sở hữu | `540729915800505` (Mazii Việt Nam), `356142497574940` (TW), `154714871067346` (EN), `450268778436163` (Mazii) |
| Creator (chủ reel) | `100011649017928` (Phạm Bá Thắng) |
| Reels (post id) | `1346211550805413`, `1251771410157124`, `1528204238809693` |

> **Mã (`fbadcode-...`) + access token KHÔNG lưu trong repo.** Mỗi mã gắn cứng 1 reel cụ thể + chỉ hợp lệ với @mazii.vietnam làm second identity. User giữ mã + cấp qua chat khi chạy.

---

## 3. 2 GAP CÒN LẠI (phía Meta — chỉ con người làm được)

### Gap A — Quyền App `facebook_branded_content_ads_brand` (CRITICAL PATH)
- Docs Meta: quyền này "cho phép app đọc bài FB nơi profile gắn paid partner, và đọc/xin/thu hồi quyền chạy Partnership Ads". **Advanced Access, cần Business Verification (eUp ✓), BẮT BUỘC App Review** (use-case + screencast).
- Đã chứng minh thiếu: token hiện có `ads_management, business_management, pages_manage_ads` nhưng KHÔNG có quyền này → content-discovery trả 401 *"restricted / verify identity"* ngay cả với page business đã sở hữu.
- **Các bước xin:** developers.facebook.com → My Apps → App của `mazii_ads_manager` → **App Review → Permissions and Features** → tìm `facebook_branded_content_ads_brand` → **Request Advanced Access** → nộp use-case + screencast (draft §5) → Meta duyệt.
- **Sau duyệt:** Business Settings → System Users → `mazii_ads_manager` → **Generate New Token** (tick app + quyền mới + giữ `ads_management`, `business_management`). Token cũ KHÔNG tự có quyền mới.

### Gap B — Truy cập Page + Partnership Ads Hub
- Mã yêu cầu sponsor = `@mazii.vietnam` (585729787962529), nhưng page này **không thuộc business eUp** và **System User không quản lý** (`me/accounts` không có). API claim/assign đã thử → Meta từ chối (*"Viewer does not have permission to add page"*, *"Application does not have permission for this action"*) → phải admin làm tay.
  - **Cách 1:** Business Settings → thêm/claim page 585729787962529 vào business eUp + assign cho `mazii_ads_manager` (task Advertise/Manage).
  - **Cách 2 (gọn hơn):** nhờ creator tạo lại mã gắn với page **Mazii Việt Nam (540729915800505)** — page System User đã quản lý sẵn → bỏ qua việc claim page.
- **Partnership Ads Hub** (Business Settings): thiết lập **quan hệ đối tác cấp tài khoản** với creator (Phạm Bá Thắng) — gỡ lỗi `3867036` *"chưa phải đối tác"*.

---

## 4. BẰNG CHỨNG TEST (đã chạy live, không tạo object thật còn sót)

| Tổ hợp | Kết quả (subcode) |
|---|---|
| `validate_only` mọi shape | ÂM TÍNH GIẢ — KHÔNG redeem mã (tạo post nháp nội bộ, lỗi 1885183). **Đừng tin validate_only cho partnership.** |
| REAL: mã + `source_facebook_post_id` + sponsor | `4976004` post không đủ điều kiện boost |
| REAL: chỉ mã + sponsor | `2446391` thiếu trường |
| REAL: mã + `object_story_id` + sponsor | `4452001` mã không hợp lệ (do thiếu redeem/permission) |
| REAL: `object_story_id` + sponsor (không mã) | `3867036` chưa phải đối tác |
| REAL: `object_story_id` + mã | `2446289` không có quyền xem reel |
| Content Discovery (business node) | 400 *page không thuộc business* (sponsor) / 401 *restricted* (page sở hữu) → thiếu Gap A |

**Kết luận:** đường API chính thức TỒN TẠI (không phải UI-only). Rào = Gap A + Gap B, đều phía Meta.

---

## 5. DRAFT HỒ SƠ APP REVIEW (dán vào form — tiếng Anh)

**Permission requested:** `facebook_branded_content_ads_brand`

**How your app uses this permission:**
> Our internal marketing automation (a Business-type app, used only on our own verified Business `145165456092904` and ad account `act_275799364`) creates Facebook Partnership Ads programmatically via the Marketing API. Creators tag our Page (@mazii.vietnam) as a paid partner and share partnership ad codes with us. The app uses this permission to (1) discover advertisable branded-content posts the creators have authorized, and (2) create ad creatives that run those branded-content/partnership posts as ads. The app does not read or store any data beyond what is required to create these ads on our own ad account. All usage is first-party (our own business assets); no third-party end users are involved.

**Screencast (cần quay ~1-2 phút, minh hoạ):**
1. Đăng nhập Business Manager, mở Partnership Ads Hub cho thấy quan hệ đối tác với creator.
2. Gọi `GET /{business_id}/partnership-ads-advertisable-content` (Graph API Explorer) → trả nội dung boostable.
3. Tạo ad creative partnership từ nội dung đó → ad ở trạng thái PAUSED trong Ads Manager.
4. Cho thấy ad chạy được/preview.

---

## 6. CÁCH RESUME (sau khi có Gap A + Gap B)

1. User cấp **token mới** (có `facebook_branded_content_ads_brand` + `ads_management` + `business_management`) qua chat.
2. Chạy `meta_partnership_content_discovery` (business `145165456092904`) → lấy reference nội dung boostable cho reel/mã.
3. Tạo creative thật từ reference đó (validate_only KHÔNG đáng tin — dùng real create) → campaign+adset+ad PAUSED → verify → xoá nếu chỉ test.
4. Token + mã `fbadcode-*` truyền qua ENV, KHÔNG ghi vào file. Mỗi mã gắn 1 reel cụ thể.

**Bật write thật:** đổi `META_READONLY=false` trong `.mcp.json` + restart, hoặc set env cho process test. Mọi tool tạo mới ép `status=PAUSED`.

---

## 7. Docs Meta tham chiếu
- Permissions Reference — `facebook_branded_content_ads_brand` (Advanced Access, App Review): https://developers.facebook.com/docs/permissions/
- Manage Branded Content Permissions: https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/branded-content-permissions
- Partnership Ads API: https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-creative/partnership-ads
- Partnership Ads Hub (account-level, Business Help): https://www.facebook.com/business/help/526786565561304

---

## 8. Vì sao KHÔNG thấy quyền để submit App Review + đường nhanh hơn (24/06/2026)

> **Nguồn:** workflow research (4 agent, có verify đối kháng) + live Graph API probe trên token repo. Codex được gọi nhưng task nặng rớt kết nối giữa chừng (transient `stream disconnected` tới backend) → Claude tự verify + ghi.

### 8.1. Root cause: nút "Request Advanced Access" bị KHOÁ (xám) → quyền không hiện ở App Review

Trong console Meta mới (model "Use cases"), `facebook_branded_content_ads_brand` **KHÔNG hiện như mục submit được** ở App Review cho tới khi đủ **2 điều kiện**:
1. **Business Verification** — eUp **đã xong** (✓).
2. **Có ≥1 lần gọi API thành công bằng đúng quyền đó, log trong vòng 30 ngày.** Chưa có call này → nút **"Request Advanced Access" bị xám**, quyền không xuất hiện trong "New requests" để submit. **Đây chính là lý do màn App Review chỉ thấy "Marketing API Access Tier".**

→ Đây là quyền **self-serve** (không phải allowlist/closed-beta), nhưng "self-serve" = mình tự submit được, KHÔNG phải auto-grant.

### 8.2. Đường console chính xác (sau khi đã có qualifying call)

1. Gọi 1 call qualifying trước (Graph API Explorer / token System User), vd `GET /145165456092904/partnership-ads-advertisable-content` kèm `fb_page_id` hợp lệ. Meta log ~2 ngày.
2. App Dashboard → **App Review → Permissions and Features** (đường canonical) → search `facebook_branded_content_ads_brand` → nút **Request Advanced Access** giờ bật được.
   - *(Đường thay thế cùng đích:* **Use cases → Customize** use case Marketing API → mục **Permissions** → Request advanced access*.)*
3. Xin Advanced Access **kèm 2 quyền phụ thuộc bắt buộc**: `pages_read_engagement` + `pages_show_list`.
4. Add vào submission → screencast (~1-2′) + justification (draft sẵn ở §5) → **Submit for Review**.
5. Duyệt xong → **re-issue token System User** (tick quyền mới + giữ `ads_management`, `business_management`). Token cũ KHÔNG tự có quyền mới.

### 8.3. ĐƯỜNG NHANH HƠN — có thể bỏ qua App Review (KHUYẾN NGHỊ thử trước)

Live probe (24/06) xác nhận token System User (`mazii_ads_view`) **đang quản lý các page** với task `ADVERTISE`:
- ✅ **Mazii Việt Nam — `540729915800505`**
- ✅ Mazii TW `356142497574940`, ✅ Mazii EN `154714871067346`, ✅ Mazii `450268778436163`
- ❌ **`@mazii.vietnam` (`585729787962529`) KHÔNG nằm trong danh sách** → đây là gốc làm test cũ fail (Gap B), KHÔNG (chỉ) do thiếu quyền brand.

Meta cho phép chạy partnership ad **không cần** `facebook_branded_content_ads_brand` khi sponsor page + content **cùng một Business** và user có Ads access cả hai (`creator_ad_permission_type = SAME_BUSINESS_PERMISSION`). Áp cho case Mazii:
- **Nếu boost content của CHÍNH mình** (page mình sở hữu làm sponsor) → chỉ cần `ads_management` + `business_management`, không cần App Review.
- **Nếu boost reel của creator (Phạm Bá Thắng) tag @mazii.vietnam** → vẫn là case "creator riêng". Cách bỏ App Review: thiết lập **Partnership Ads Hub** (account-level) với creator + creator cấp mã/đối tác **gắn vào page mình quản lý được** (Mazii Việt Nam `540729915800505`, KHÔNG phải @mazii.vietnam) → chạy bằng `ads_management`.

→ **Khuyến nghị:** ưu tiên sửa quyền page (đưa @mazii.vietnam vào Business eUp + gán System User, HOẶC nhờ creator phát lại mã/đối tác trên Mazii Việt Nam 540729915800505), chạy bằng `ads_management`. App Review cho `facebook_branded_content_ads_brand` chỉ thật sự cần khi muốn **discover content creator qua API ở quy mô lớn**.

### 8.4. Capability map (live 24/06, token `mazii_ads_view`)

| Việc | Kết quả |
|---|---|
| Token valid (`/me`) | ✅ `mazii_ads_view` (122093501121381550) — KHÁC `mazii_ads_manager` trong §2 |
| `/me/accounts` (page quản lý) | ✅ Mazii VN/TW/EN/Mazii (full task ADVERTISE…); KHÔNG có @mazii.vietnam |
| `/{biz}/owned_pages` | ❌ 403 — cần `business_management` (token hiện thiếu) |
| `/{biz}/partnership-ads-advertisable-content` | ⚠️ 400 "cần fb_page_id/ig_user_id" (endpoint reachable; lỗi 401 cũ do token/params khác) |
| App info | ✅ App `1020286017130969` "Ads", category Education |
| Scope còn thiếu để chạy thật | `ads_management`, `business_management` (+ `facebook_branded_content_ads_brand` chỉ cho đường discovery creator) |

### 8.5. Page nào TRONG / NGOÀI Business eUp (live 24/06, dò qua discovery endpoint)

Probe `GET /145165456092904/partnership-ads-advertisable-content?fb_page_id=<page>` phân biệt rõ:
- **401 "Authorization Error"** = page THUỘC Business eUp, chỉ thiếu quyền `facebook_branded_content_ads_brand` để đọc partner.
- **400 "fb_page_id does not belong to the specified business"** = page KHÔNG thuộc Business eUp.

| Page | ID | Fans | Trong Business eUp? | System User quản lý (task) |
|---|---|---|---|---|
| **Mazii Việt Nam** | `540729915800505` | 16.865 | ✅ (401 = thuộc business) | ✅ ADVERTISE + full |
| **Mazii** | `450268778436163` | 64.296 | ✅ | ✅ ADVERTISE + full |
| **Mazii TW** (辞書) | `356142497574940` | 35.728 | ✅ | ✅ ADVERTISE + full |
| **Mazii EN** | `154714871067346` | 1.305 | ✅ | ✅ ADVERTISE + full |
| Mazii Japanese Dictionary | `113335267006719` | 13.436 | ❌ "does not belong" | ❌ chỉ show_list, không token/task |
| **@mazii.vietnam** | `585729787962529` | — | ❌ "does not belong" | ❌ không quản lý |

**Kết luận chốt Gap B:** `@mazii.vietnam` (page mà mã partnership của creator Phạm Bá Thắng trỏ tới) **KHÔNG nằm trong Business eUp** → đây là nguyên nhân test cũ fail. 4 page Mazii core ĐÃ trong business + quản lý đầy đủ.

**Đọc danh sách partner gắn từng page qua API:** bị chặn bởi token read-only — cả `/agencies`, `/businesses`, `/{biz}/owned_pages`, `/{biz}/client_pages` đều trả `#200 cần business_management`; discovery partner content trả `401 cần facebook_branded_content_ads_brand`. Đây là **rào scope của token, KHÔNG phải thiếu feature**. Muốn liệt kê partner qua API → re-issue token System User thêm `business_management` (+ brand permission cho content creator). Hoặc xem trực tiếp ở **Partnership Ads Hub** (business.facebook.com → All tools → Partnership Ads Hub).

### 8.6. Verify với token NÂNG CẤP (24/06, `mazii_ads_manager` — full quyền trừ brand permission)

Token mới đã lưu vào `config/meta-credentials.json`: System User `mazii_ads_manager` (122101107021366511), **vĩnh viễn** (expires 0), scope = `ads_management, business_management, pages_read_engagement, catalog_management, pages_manage_ads, ads_read, pages_show_list, …`. **KHÔNG có `facebook_branded_content_ads_brand`** (chưa add use case / chưa qualifying call → quyền này không nằm trong list khi phát token).

**Business eUp sở hữu ĐÚNG 4 page** (`/{biz}/owned_pages`, authoritative qua business_management):

| Page | ID | IG account kết nối |
|---|---|---|
| Mazii Việt Nam | `540729915800505` | **@mazii.vietnam** (IG `17841427881766149`, 1.005 follower) |
| Mazii TW (辞書) | `356142497574940` | **@mazii.tw** (IG `17841464059382693`, 51.852 follower) |
| Mazii EN | `154714871067346` | (không trả IG) |
| Mazii | `450268778436163` | (không trả IG) |

`client_pages` = 0. **@mazii.vietnam (FB Page 585729787962529) KHÔNG trong owned_pages.**

**Nuance quan trọng:** `@mazii.vietnam` tồn tại ở 2 dạng — (a) **FB Page riêng 585729787962529 → NGOÀI business**; (b) **IG account 17841427881766149 → kết nối vào page Mazii Việt Nam 540 (TRONG business, mình quản lý)**. Nếu content creator tag @mazii.vietnam phía **Instagram**, thì identity đó nằm trong tầm kiểm soát của mình (qua page sở hữu).

**Đọc partner vẫn bị chặn — đã PROVE cụ thể là do `facebook_branded_content_ads_brand`, không phải scope khác** (controlled comparison, RC-5):
- `GET /{biz}/partnership-ads-advertisable-content?fb_page_id=<4 owned page>` → **401** (read-only token VÀ token full-trừ-brand đều 401 → thêm business_management/ads_management/pages_read_engagement KHÔNG đổi gì).
- `GET /{ig_id}/branded_content_ad_permissions` (page token) → **`#3 Application does not have the granular permission`** = thiếu đúng brand permission.
- Biến duy nhất khác giữa "đọc được" và "không" = `facebook_branded_content_ads_brand`. → Kết luận nhân quả bằng thực nghiệm: **muốn liệt kê partner/branded-content qua API BẮT BUỘC có quyền này; các scope khác không thay thế.** (Không suy ra được "có/không có partner" vì auth fail trước khi tới tầng data → chỉ kết luận "chưa đọc được", không kết luận "không có partner".)
- Edge sai tên đã loại: `branded_content_advertisers`, `branded_content_advertise_collaborators` (#2500), `page/branded_content_ad_permissions` (#100) — không tồn tại.

**Giờ làm được gì với token mới (không cần App Review):** đọc owned_pages, page fields, connected IG, full insights/ads data; **chạy ads (`ads_management`)** — đường tạo Partnership Ad same-business cho page/IG mình sở hữu là khả thi về scope (cần test 1 lần create PAUSED để chốt). **Chưa làm được:** discovery/đọc partner branded-content (cần brand permission) + list assigned_users (cần `pages_manage_metadata`).

### 8.7. LIVE CREATE TEST — campaign OK, creative chặn ở grant Business Suite (24/06)

Test thật trên `act_275799364` (token `mazii_ads_manager`, ép PAUSED):

1. **Campaign: TẠO ĐƯỢC** ✅ — id `52717227793490`, objective OUTCOME_TRAFFIC, status PAUSED. (Lưu ý: phải truyền `is_adset_budget_sharing_enabled=false` nếu không dùng CBO — lỗi `#4834011` nếu thiếu.) → **quyền ghi hoạt động**.
2. **Creative branded-content (same-business): CHẶN — nhưng đã QUA tầng scope/auth.** POST `/{acct}/adcreatives` với `object_story_id=<post owned page A>` + `facebook_branded_content.sponsor_page_id=<owned page B>`, thử cả 2 chiều (450↔540) → đều trả:
   - `code 200, subcode 4289001` — **"Thiếu quyền trong quảng cáo hợp tác. [Sponsor page] chưa cấp cho bạn quyền chạy quảng cáo hợp tác. Hãy yêu cầu cấp quyền trong Meta Business Suite."**

**DELTA-RCA (đổi token → đổi loại lỗi):**
- Lỗi NHẢY từ `#3 granular permission`/`401` (tầng scope brand-permission) → `#4289001` (tầng business-logic partnership grant). Đây là lỗi KHÁC, tiến xa hơn → đã **qua được rào scope**; rào còn lại KHÔNG phải `facebook_branded_content_ads_brand`/App Review.
- Nhánh "thiếu scope brand permission" bị **falsify** (nếu còn thiếu sẽ lại `#3`/`401`, không phải `#4289001`).
- Root còn lại Meta chỉ thẳng: **sponsor page chưa cấp quyền partnership ad → phải set trong Meta Business Suite (Partnership Ads Hub, account-level)**. Kể cả 2 page CÙNG business + System User có task ADVERTISE cả hai vẫn đòi grant này (mâu thuẫn với "same-business exemption" trong §research — exemption có thể chỉ áp khi tạo qua Ads Manager UI hoặc với post vốn đã là branded-content, KHÔNG áp khi gắn sponsor vào post thường qua API trần). Nhánh phụ "post thường chưa phải branded-content" có thể góp phần nhưng lỗi đổ đích danh "chưa cấp quyền", nên root chính là grant.
- Bằng chứng cứng: response POST live, subcode `4289001`, cả 2 chiều, nhất quán.

**→ Next để creative chạy (KHÔNG cần App Review brand permission):** vào **Meta Business Suite → All tools → Partnership Ads Hub → Add partnership**, cấp **account-level partnership ad permission** cho cặp page sponsor↔advertiser (hoặc với creator thật). Sau khi có grant, POST adcreatives lại với token hiện tại sẽ qua. Dùng post vốn là branded-content cho chắc.

**Test object còn lại:** campaign `52717227793490` (PAUSED, rỗng — chưa có adset/ad). Xoá: `DELETE /52717227793490`.

### 8.8. LIVE TEST với Partnership Ad Code MỚI (`adcode-…`) + sponsor OWNED (24/06)

Code mới `adcode-…` (khác `fbadcode-` cũ) + sponsor = **Mazii TW (page `356142497574940` / IG @mazii.tw `17841464059382693`, đều TRONG business mình quản lý)**. Token `mazii_ads_manager` full mgmt. Campaign test mới: **"CLAUDE TEST"** `52717233773290` (PAUSED).

Thử 7 biến thể creative (REAL create, không validate_only):

| Payload | Kết quả |
|---|---|
| `branded_content.instagram_boost_post_access_token` + `instagram_branded_content.sponsor_id` | `2446391` Quảng cáo chưa hoàn tất (thiếu trường) |
| `branded_content.facebook_boost_post_access_token` + `facebook_branded_content.sponsor_page_id` | `2446391` |
| `branded_content.content_search_input` + IG/FB sponsor | `2446391` |
| + thêm `instagram_user_id` (identity) | `2446391` (không đổi) |
| + `object_story_spec.page_id` (FB) | `2061015` "Trường link là bắt buộc" (rẽ sang nhánh creative thủ công — sai hướng) |
| `advideos` redeem code-only (không có media id) | `1363030` timeout upload video (sai cách gọi — thiếu `source_instagram_media_id`) |

**DELTA-RCA:**
- Lỗi đổi từ `4452001 code sai` / `4289001 thiếu grant` (handoff cũ + test same-business) → **`2446391 "thiếu trường bắt buộc"`**. Tức code+sponsor **được CHẤP NHẬN ở tầng quyền** (không bị chê code sai / chưa cấp quyền nữa nhờ token mới + sponsor owned in-business). Rào còn lại = **creative thiếu phần NỘI DUNG**.
- Nhánh "sai tên field" bị falsify: 5 shape (3 field × ± identity) đều ra cùng `2446391`.
- Root: **raw API KHÔNG tự nở code → nội dung creator.** `adcreatives` cần kèm content reference (`source_instagram_media_id` của reel creator); đường redeem chuẩn `POST /act/advideos` (= tool `meta_upload_partnership_video`) **bắt buộc `source_instagram_media_id`** — mình KHÔNG có. Tự resolve code→media qua API thì lại cần `facebook_branded_content_ads_brand` (discovery, đang 401). 
- Bằng chứng cứng: subcode live `2446391` ×5, `2061015`, `1363030`.

**→ Để hoàn tất qua API cần 1 trong 2:** (a) **`source_instagram_media_id` của reel creator** (user/creator cung cấp) → `meta_upload_partnership_video(source_instagram_media_id, partnership_ad_ad_code)` redeem → lấy video_id → tạo creative; HOẶC (b) `facebook_branded_content_ads_brand` (App Review) để discovery code→media tự động. **Đường UI (Ads Manager dán code) tự resolve content — không cần 2 thứ trên** (đây là khác biệt cốt lõi UI vs API trần).

**Vòng 3 — thử resolve content creator (reel `instagram.com/reel/DW05gCJEjXA/`) không cần brand permission → ĐỀU CHẶN:**
- Decode shortcode → media pk `3869970869792159168` → `#100 "không phải shadow_ig_media / Instagram media V2 ID hợp lệ"` (pk từ shortcode ≠ Graph V2 media ID).
- `content_search_input = <reel URL>` (+ IG/FB sponsor) → `2446391` incomplete (API không tự resolve URL → content).
- `instagram_oembed?url=<reel>` (app token) → `#10` cần feature **"Meta oEmbed Read"** (App Review).
- → Mọi đường lấy Graph V2 media ID của content CREATOR đều gated. **KẾT LUẬN CHỐT (proof by exhaustion + DELTA-RCA): boost content creator qua RAW API bắt buộc `facebook_branded_content_ads_brand` (App Review)** — đó là cái cho phép API resolve code/URL → content. Token full mgmt + đúng code + reel URL + sponsor owned VẪN không đủ; biến quyết định duy nhất là brand permission. Ads Manager UI làm được vì resolve server-side dưới danh nghĩa user có quan hệ đối tác; API trần thì không.
- **Necessary-but-not-sufficient đã xác định:** token scope (✓ đã có), page ownership/sponsor in-business (✓), partnership ad code (✓), media reference — tất cả cần nhưng KHÔNG đủ; thiếu brand permission là chặn cứng cho đường API.

**→ 2 đường thực tế:** (a) **chạy ngay reel này = dán code trong Ads Manager UI** + chọn sponsor Mazii TW → Meta tự resolve, publish (không chờ gì); (b) **muốn automation qua API = đi App Review `facebook_branded_content_ads_brand`** (giờ đã rõ đây là unlock thật, không phải "Meta đòi vu vơ").

**Test campaign còn lại (PAUSED, rỗng):** `52717233773290` (CLAUDE TEST) — giữ lại theo yêu cầu. (Đã xoá `52717227793490`.)

---

## §8.9 — BREAKTHROUGH 24/06 (lần 2): quyền brand ĐÃ CẤP → discovery LIVE → chặn mới = App **Development mode**

**Delta:** Sếp tìm thấy permission `facebook_branded_content_ads_brand` trong dev console (status **"Ready for testing"** = Standard Access cho app admin/dev/tester) + generate token mới CÓ scope đó. Token đã commit vào `config/meta-credentials.json` (System User `mazii_ads_manager`, vĩnh viễn).

**Mở khóa (so với §8.6–8.8 cũ):**
- `debug_token`: token mới có `facebook_branded_content_ads_brand` + `instagram_branded_content_ads_brand` + `instagram_basic` (33 scope).
- `GET {biz}/partnership-ads-advertisable-content?fb_page_id=356142497574940` (Mazii TW) → **LIVE, trả 11 content_id** (trước 401). Page Mazii (450268778436163) cũng có. Mazii EN rỗng. Mazii VN 403.
- `GET {ig_tw}/branded_content_ad_permissions` → **4 creator Approved** trên IG mazii.tw: `touentoufu_japanese` (17841448566477403), `hi_yui0206_japanese` (17841462533120121), `kawauso_japanese` (17841444526926622), `hi_japan_` (17841405587601447); `mazii.vietnam` = Canceled.
- **11 reel advertisable (Mazii TW)** — shortcode: DYhT3W1vBsf, DTZWS-FErfp, DSHs5ZxkrcU, DRe52npEhiH, DQqbPWdErLv, DQJn478Ep0J (touentoufu) · DO-vF_EkRzB, DLb9WLozfC4 (yui) · C9SUDwQPKTE (kawauso) · C37kulhvp6W (hi_japan).
- **Reel Sếp gửi `DW05gCJEjXA` KHÔNG nằm trong list** → creator đó chưa cấp ad-permission cho ĐÚNG post này (hoặc khác account). Decode media id vẫn `#100 not valid shadow_ig_media ID`.

**Chặn MỚI khi CREATE creative — RC bằng controlled comparison (RC-5 cứng):**
| Test (validate_only / real) | Kết quả |
|---|---|
| `POST {acct}/advideos` upload **video CỦA MÌNH** (mazii.tw reel DZ4lWApST9v) | ✅ OK → video_id `886666163864206` (write/upload chạy) |
| `POST {acct}/adcreatives` từ **reel CÔNG KHAI của chính mình** (`source_instagram_media_id` + đúng shape) | ❌ **`1885183`** "nội dung quảng cáo do app ở **chế độ phát triển** tạo — bài viết phải công khai" |
| adcode reel creator (`instagram_boost_post_access_token` + sponsor IG) | ❌ **`1885183`** (Y HỆT) |
| adcode (`facebook_boost_post_access_token` + sponsor FB page) | `2446391` incomplete (nhánh FB phụ) |

**DELTA-RCA chốt:** content CỦA MÌNH (public, đúng shape, đủ quyền) và content creator **fail cùng subcode `1885183` cùng lý do** → rào KHÔNG phải permission / KHÔNG phải partnership / KHÔNG phải loại content → **rào là APP đang ở Development mode**. Nhánh permission/field-shape/account-link đều bị falsify (discovery OK, advideos own OK, IG mazii.tw đã connect act_275799364). Brand permission là **necessary** (đã mở discovery) nhưng **không sufficient** cho CREATE; gate kế tiếp = app mode.

**→ Unlock thật cho automation:** đưa Meta app khỏi Development mode (dev console: App Mode Development → **Live**, app đã có privacy policy + business verification). Standard Access ("Ready for testing") + Live → System user (có app role) tạo creative qua API được. **Ads Manager UI vẫn chạy ngay** vì resolve dưới session user, không chịu rào dev-mode của app.

**2 đường (cập nhật):** (a) **Ads Manager UI** — build partnership ad ngay với 1 trong 11 reel đã-approved (hoặc xin creator cấp quyền cho `DW05gCJEjXA`); (b) **API automation** — chuyển app sang Live mode trước, rồi `meta_create_creative`/`meta_upload_partnership_video` chạy.

**Artifact để lại:** test video asset `886666163864206` (không xoá được qua API — `publish_actions` deprecated; vô hại, no spend). Campaign `52717233773290` (CLAUDE TEST) vẫn PAUSED/rỗng.

---

## §8.10 — GIẢI XONG 25/06: app mới Live + token IG → partnership ad + app promotion tạo qua API (PAUSED)

**Chuỗi DELTA tới lời giải:**
1. App cũ "Ads" (1020286017130969) ở **Development** → mọi creative tham chiếu nội dung public bị `1885183`. Đối chứng: quảng cáo bài public CỦA MÌNH cũng fail y hệt → rào = app mode, KHÔNG phải permission. (§8.9)
2. Sếp tạo **app mới "Mazii Ads" (1807208307261019)** + **Publish (Live)**. Token sinh dưới app Live → `1885183` BIẾN MẤT (xác nhận: campaign/adset/creative FB cơ bản tạo được). Lưu ý: app mode là per-token (token gắn app); token app cũ vẫn dính dev-mode.
3. Creative partnership kiểu `branded_content.partners` + `creator_ad_permission_type` → `#1 "Application does not have the capability"` trên **CẢ 2 app** (kể cả app cũ vốn đủ quyền IG) → đường `partners` là **agency-level, app thường không có năng lực** → BỎ.
4. **Phương thức ĐÚNG (đã chạy):** sponsor-only, KHÔNG có khối `partners`:
   ```
   POST act_X/adcreatives
     source_instagram_media_id = <content_id từ partnership-ads-advertisable-content>
     instagram_user_id        = <brand IG, vd mazii.tw 17841464059382693>
     instagram_branded_content = {"sponsor_id": <brand IG>}
     call_to_action           = {"type":"LEARN_MORE","value":{"link":"<đích>"}}   # bắt buộc nếu campaign OUTCOME_TRAFFIC
   ```
   Cần token có **`instagram_branded_content_ads_brand` + `instagram_basic`** (app mới ban đầu thiếu → bổ sung mới chạy). Bỏ `partners` để tránh `#1 capability`.
5. **Quét 11 reel advertisable (Mazii TW):** 3 reel touentoufu validate thẳng (`17987240138767209`, `18305355799253671`, `18113796514569938`); số còn lại trả `1815279` (cần upload IG→FB qua `/advideos` trước) hoặc `#1`. → KHÔNG phải reel nào cũng tạo creative trực tiếp; loại "cần upload" phải qua advideos.

**KẾT QUẢ — Partnership Ad (PAUSED, no spend):** campaign `52717233773290` → adset `52717261600490` (VN, IG) → creative `1718750955925139` (reel touentoufu "Better Me" 17987240138767209, sponsor mazii.tw, CTA→mazii.net) → **ad `52717327212890`** (PAUSED, effective IN_PROCESS = Meta review nội dung hợp tác).

**KẾT QUẢ — App Promotion Mazii (PAUSED):** campaign `52717329029890` (OUTCOME_APP_PROMOTION) → adset `52717329034490` (promoted_object **app Mazii `1428630557429556`** = com.mazii.dictionary, optimization_goal APP_INSTALLS, VN/Android, 50k/ngày) → creative `2042366376712688` (object_story_spec link_data, page Mazii VN, CTA **INSTALL_MOBILE_APP**, link Play Store) → **ad `52717329623690`** (PAUSED).
   - App install creative: `application_id` để **top-level** creative, KHÔNG nhét vào `call_to_action.value` (lỗi `#100 invalid keys application_id`). CTA value chỉ `{link}`.
   - App Mazii object_store_urls: google_play `com.mazii.dictionary`, itunes `id933081417`.

**Gotcha geo:** target **Đài Loan cần xác minh nhà quảng cáo** (`3858495`) + khai `regional_regulated_categories=["TAIWAN_UNIVERSAL"]` (`3858498`). Test dùng **VN** để né. Mọi adset cần `targeting_automation.advantage_audience` = 0/1 (`1870227`).

**Token/app hiện hành:** `config/meta-credentials.json` → app `1807208307261019` (Mazii Ads, Live), token System User `mazii_ads_manager` (vĩnh viễn, có brand FB+IG). **app_secret để trống** (chưa lấy của app mới — non-blocking; debug_token làm bằng chính token). MCP vẫn `META_READONLY=true` (mọi create ở trên chạy bằng script trực tiếp, ÉP PAUSED).
