# Vận hành giá gói và offer — Đọc và ghi từ Claude trên App Store và Google Play

> **Cập nhật:** 28/10/2026 | **Nguồn:** mã nguồn và bản bundle `tools/asc-mcp/`, `tools/play-mcp/`, khai báo `.mcp.json` (đọc ngày 28/10/2026); nhật ký ghi giá trong `products/AA/Finalized/pricing/_logs/` (23/09–28/10/2026); các phiên làm việc 15/07–28/10/2026 với Leader MKT - LuongTD
> **Người xác nhận:** hai lượt ghi giá thật ngày 21/10 và 28/10/2026 do Leader MKT - LuongTD ra lệnh và chọn phương án (trường `requested_by` trong nhật ký). Các quan sát kỹ thuật còn lại là của Claude, chưa có người thứ hai kiểm lại.
> Vì sao có file này: MCP của hai store đọc được giá nhưng KHÔNG đọc được offer, và các lượt đổi giá thật đi bằng script gọi thẳng API — nên cách làm chưa nằm ở chỗ nào trong repo. Đã có báo cáo ghi "không có introductory offer" trong khi offer có thật (§3).

---

## 0. Áp dụng khi nào

- **Đọc khi:** cần đọc giá hoặc offer thật của một gói trên store (nhất là so giá nhiều nước, kiểm intro offer), hoặc chuẩn bị đổi giá / offer từ Claude.
- **File này không chứa** giá trị riêng của từng sản phẩm (gói nào, mức giá nào, nước nào) — chúng nằm ở `products/<MÃ>/knowledge-base/product/packages-pricing.md` và `products/<MÃ>/knowledge-base/actions/`. Chìa và ID theo sản phẩm: `python scripts/data_access.py --product <MÃ> --source asc`.

---

## 1. Công cụ ghi có sẵn và cổng khoá

**Loại:** Observation | **Độ tin:** ✅ Verified — đọc mã nguồn và bản bundle `server.mjs` của cả hai MCP cùng `.mcp.json` ngày 28/10/2026 (khớp nhau)

| Store | MCP | Công cụ ghi | Cổng |
|---|---|---|---|
| iOS | `app-store-connect` (`tools/asc-mcp/`) | **9 trên 19:** `asc_create_custom_product_page`, `asc_start_pp_experiment`, `asc_stop_pp_experiment`, `asc_create_iap`, `asc_update_iap`, `asc_create_subscription`, `asc_update_subscription`, `asc_set_subscription_price`, `asc_set_iap_price` | Biến `ASC_READONLY` (mặc định `true`) **và** `confirm:true`. Tham số `account` chọn nhà Apple khai ở `config/asc-accounts.json` |
| Android | `play-console` (`tools/play-mcp/`) | **7 trên 18** (dựng ngày 15/07/2026, trước đó chỉ có công cụ đọc): `play_set_subscription_price`, `play_create_subscription`, `play_update_subscription`, `play_activate_subscription_baseplan`, `play_deactivate_subscription_baseplan`, `play_create_onetime_product`, `play_set_onetime_price` | Biến `PLAY_READONLY` (mặc định `true`) **và** `confirm:true`, cộng hai lớp khoá `project` + `expect_package` (`tools/README.md` mục `play-console`) |

- **Cờ lúc viết** (`.mcp.json`, 28/10/2026): `ASC_READONLY=true`, `PLAY_READONLY=false`. Đổi cờ chỉ có hiệu lực khi khởi động lại Claude Code (MCP đọc biến môi trường lúc nạp). Đọc `.mcp.json` để biết trạng thái hiện tại, đừng tin dòng này.
- **MCP không có công cụ nào cho offer** — không đọc, không ghi. iOS: không có lời gọi `introductoryOffers`. Android: không có lời gọi `.../basePlans/{id}/offers` (đếm 0 lần trong mã nguồn và bundle). iOS cũng không có công cụ đẩy screenshot (xem `.claude/rules/aso-store-push.md`).
- **Đường thứ hai không qua cổng MCP:** các lượt đổi giá / offer ngày 21/10 và 28/10/2026 chạy bằng script gọi thẳng API (App Store Connect REST; `androidpublisher` bằng tài khoản dịch vụ `config/svc-handy-platform.json`), nên không có `confirm:true` nào chặn. Tự đặt cổng: Leader đồng ý bằng lời trong phiên trước khi ghi (`CLAUDE.md` mục Tự thực thi), chụp trạng thái TRƯỚC, ghi nhật ký (§5).

---

## 2. Quyền ghi — ẩn số đã giải đến đâu

**Loại:** Observation | **Độ tin:** 🟡 Likely — mỗi ý ghi ngày đo; chưa kiểm lại sau 15/07/2026 với các nhà / khoá không nêu tên

- **iOS, khoá cá nhân của MCP** (`config/AuthKey_R0PE1MN5CTT6.p8`): ngày 15/07/2026 tạo Custom Product Page rồi đẩy 8 screenshot, cả 8 `COMPLETE`, không 403 → role của khoá đủ để tạo CPP và tải ảnh (script `scripts/asc_cpp_screenshots.py`). Quyền ghi **giá** của một khoá chỉ biết chắc khi bắn một lệnh thật — App Store Connect không có chế độ chạy thử.
- **iOS, ghi giá bằng lệnh thật:** đã chạy thành công trên nhà Apple `apple-4` (khoá Team) ngày 21/10 và 28/10/2026 (nhật ký ở §5). Nhà / khoá khác: chưa có bằng chứng trong repo → coi là ẩn số tới lệnh thật đầu tiên.
- **Android, tài khoản dịch vụ `config/svc-handy-platform.json`** (cùng email với `config/sa-play-console.json`: `tool-update-gia-taogoi@handy-platform-656…`): ngày 15/07/2026 kiểm bằng lệnh an toàn — PATCH lên một subscription **không tồn tại** trả `404 NOT_FOUND` (không phải `403`), nghĩa là quyền ghi đã qua; không cần cấp thêm role Play Console. Đã ghi thật ngày 21/10 và 28/10/2026.
- **Android, tài khoản dịch vụ `config/svc-mazii-mkt.json`** (cùng email với `config/sa-bigquery.json`: `mazii-claude-playstore@mazii-mkt…`): **không** ghi được — 403 cả khi đọc `androidpublisher` của app Mazii (ghi chú trong đợt kiểm quyền 15/07/2026, chưa kiểm lại). Chỉ dùng cho BigQuery / GA4 / GCS.

---

## 3. Đọc giá và offer cho đúng

**Loại:** Observation | **Độ tin:** ✅ Verified cho giới hạn của MCP (đọc mã nguồn ngày 28/10/2026) · 🟡 Likely cho các cách gọi API trực tiếp (đã chạy ngày 21/10, 23/10 và 28/10/2026 trên một sản phẩm)

**MCP đọc được gì:**

| Cần | Công cụ MCP | Giới hạn |
|---|---|---|
| Giá iOS đang hiệu lực | `asc_list_subscriptions` | Mặc định chỉ trả MỘT nước tham chiếu (`territory`, mặc định `USA`) và chọn bản ghi có `startDate` lớn nhất ≤ hôm nay. `verbose:true` bỏ lọc nước nhưng cắt ở `priceLimit` (mặc định 20, tối đa 50) bản ghi, không chọn được nước → không dùng để so giá nhiều nước |
| Intro offer iOS | — | MCP không có; gọi API trực tiếp |
| Giá Android | `play_get_iap_catalog` | Tên, giá, trạng thái gói / base plan; không có offer |
| Offer Android | — | MCP không có; gọi API trực tiếp |

**Hệ quả đã xảy ra:** báo cáo nghiên cứu của sản phẩm AA ngày 22/09/2026 ghi "Catalog Play + ASC: 0 introductory offer cả hai chợ" (`products/AA/Reports/Research/all/2026/all_research_inapp_20260922_yearly-intro-offer-effect_2026-09.md`), trong khi đọc thẳng API ngày 21/10/2026 thấy intro offer ở 175 nước iOS, 170 nước trong đó bắt đầu từ 02/07/2026 (`products/AA/knowledge-base/actions/all/pricing.md`). Đừng kết luận "không có offer" từ hai công cụ MCP ở bảng trên.

**Đọc trực tiếp iOS** (App Store Connect REST; đặt `PROJECT_CODE=<MÃ>` hoặc `--product <MÃ>` để `load_asc_cfg()` chọn đúng nhà Apple theo `asc_account` của sản phẩm):

- **Giá từng nước:** `GET /v1/subscriptions/{id}/prices?include=subscriptionPricePoint,territory&limit=200`, phân trang. Đừng đặt `fields[...]` — sparse fieldset làm mất `relationships`. Giá ĐANG HIỆU LỰC = bản ghi có `startDate` lớn nhất ≤ hôm nay; `startDate` rỗng = giá gốc từ lúc tạo gói; không dùng cờ `preserved` để chọn. Đặt giá mới với `startDate` = ngày mai rồi đọc lại ngay vẫn thấy giá cũ là hiện hành.
- **Intro offer:** `GET /v1/subscriptions/{id}/introductoryOffers`.
- **Mẫu có sẵn:** `scripts/asc_price_history.py` (toàn bộ lịch sử giá kèm `startDate`, chỉ các nước khai trong registry, không đọc intro offer) và cách chọn nhà Apple + ký token của `scripts/asc_pull.py` (`load_asc_cfg`, `make_token`; khoá Team ký `iss`, khoá cá nhân ký `sub:"user"` — lẫn kiểu là 401). Play không có lịch sử giá (chỉ ảnh chụp hiện tại), nên `asc_price_history.py` lấy iOS làm nguồn cho NGÀY đổi giá theo nguyên tắc ghi trong script (14/08/2026: hai store đổi cùng đợt); lượt 28/10/2026 hai store đổi hai tập nước khác nhau — đối chiếu từng store.

**Đọc trực tiếp Android** (`androidpublisher`, tài khoản dịch vụ `config/svc-handy-platform.json`):

- **Offer:** `GET …/subscriptions/{productId}/basePlans/{basePlanId}/offers` (đã gặp: HTTP 204 thân rỗng khi base plan chưa có offer). Offer Play là **% giảm** (`relativeDiscount` theo từng vùng cùng nhóm "vùng còn lại"), nên không thể vượt giá base.
- **Người đang đăng ký** (để biết họ đang ở giá nào): `orders.get` (mã đơn lấy từ sổ bán hàng Play) → `purchaseToken` → `purchases.subscriptionsv2.get`; `lineItems[].autoRenewingPlan.recurringPrice` = giá gốc theo phiên bản giá của chính họ. Khi lệnh giảm giá đã có hiệu lực với họ, người đăng ký hiện `priceChangeDetails` (`PRICE_DECREASE`, `CONFIRMED`, `expectedNewPriceChargeTime` = kỳ gia hạn tới).

**Khác biệt cấu trúc phải nhớ:** intro offer **iOS là giá tuyệt đối theo nước** (một bậc giá), còn offer **Play là % giảm**. Đổi giá niêm yết của gói có intro trên iOS thì intro iOS KHÔNG tự đổi theo (Play thì tự theo). Quy tắc: mỗi lần đổi giá niêm yết gói offer phải đổi luôn intro iOS cùng nước, rồi so từng nước intro ≤ niêm yết. Đã xảy ra ngày 23–24/09/2026: hạ giá niêm yết ở một nước làm intro iOS cao hơn giá niêm yết của chính gói; Android không bị (số liệu: `products/AA/knowledge-base/actions/all/pricing.md`).

**So giá nhiều nước và hai store:** quy mọi tiền tệ về VND bằng JSON `currency-api` của jsDelivr (`https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@<ngày>/v1/currencies/usd.json`, cùng nguồn với `scripts/fx_rate.py`), đối chiếu `https://open.er-api.com/v6/latest/USD`; bản thân `scripts/fx_rate.py` chỉ hỗ trợ cặp USD/VND nên không dùng cho nhiều tiền tệ. Ghép iOS (mã nước ISO-3, ví dụ `VNM`) với Play (ISO-2, ví dụ `VN`) bằng `pycountry` (đã khai trong `requirements.txt`); Kosovo iOS `XKS` ↔ Play `XK` không có trong `pycountry` → map tay (đã kiểm ngày 28/10/2026).

---

## 4. Ghi giá và offer — cách đã làm ngày 21/10 và 28/10/2026

**Loại:** Observation | **Độ tin:** 🟡 Likely — hai lượt thật trên một sản phẩm, nguồn là nhật ký ở §5; riêng mục migrate người đang đăng ký trên Android chưa xác nhận được hiệu lực (ghi rõ ở dưới)

**Trước khi ghi (cả hai store):**

1. Leader đồng ý bằng lời trong phiên. Đổi giá là hành động ra ngoài; hạ giá áp cho người đang đăng ký khó đảo ngược.
2. Chụp trạng thái hiện hành của đúng phần sẽ đổi vào `<job>_BEFORE.json` — đủ để đặt lại giá cũ.
3. Ghi luật chọn phạm vi bằng một câu (ví dụ "chỉ nước mà gói này đang CAO hơn giá niêm yết của gói kia; nước ngược chiều không đụng") và liệt kê riêng phần cố ý KHÔNG đụng (nhật ký 28/10/2026: `left_untouched_reverse_direction`, `unchanged_by_design`).

**iOS** (REST, đúng nhà Apple của sản phẩm):

- **Giá niêm yết:** `POST /v1/subscriptionPrices` với một bậc giá (price point) có sẵn của nước đó + `startDate` + `preserveCurrentPrice`. iOS chỉ nhận giá theo bậc Apple định sẵn từng nước: muốn "đúng 50%" thì chọn bậc gần nhất (lượt 21/10/2026: 173 trên 175 nước nằm trong 0,49–0,505; lượt 28/10/2026: 0,4993 và 0,4995 ở hai nước được sửa). Apple chỉ nhận `startDate` từ NGÀY HÔM SAU. Quy ước của team qua nhật ký: **hạ giá** → `preserveCurrentPrice=false` (người đang đăng ký theo giá mới); **tăng giá** → `true` (giữ giá cũ cho người đang đăng ký).
- **Intro offer:** các lượt đã làm đều **xoá rồi tạo lại**: `DELETE` intro cũ → `POST /v1/subscriptionIntroductoryOffers` (`ONE_YEAR` × 1 kỳ, `PAY_AS_YOU_GO`, không ngày kết thúc); người đã hưởng offer cũ giữ nguyên điều khoản.
- **Không đảo ngược được:** hạ giá áp cho người đang đăng ký thì không tự đặt lại cao hơn được — phải qua cơ chế đồng ý tăng giá của Apple (ghi trong `rollback` của nhật ký 28/10/2026). Chọn `preserveCurrentPrice` có cân nhắc.

**Android** (`androidpublisher`):

- **Giá niêm yết:** GET subscription → thay `regionalConfigs[].price` của các vùng cần đổi → lấy `regionsVersion` bằng `pricing:convertRegionPrices` → `monetization.subscriptions.patch` với `updateMask=basePlans` (đúng chuỗi mà `play_set_subscription_price` làm). Giá mới có hiệu lực NGAY trên store. Người đang đăng ký giữ giá cũ cho tới khi gọi `basePlans:migratePrices`.
- **Offer:** `PATCH` offer với `updateMask=phases`, đổi `relativeDiscount` của pha, đủ cả các vùng khai riêng và nhóm "vùng còn lại". **Mã offer không đổi được** nên tên mã (ví dụ có đuôi `-30`) có thể không còn khớp mức giảm thật — đọc mức giảm từ cấu hình, không đọc từ tên.
- **Migrate người đang đăng ký:** `basePlans:migratePrices` với `regionalPriceMigrations[{regionCode, oldestAllowedPriceVersionTime}]` và `regionsVersion`; không đặt `priceIncreaseType` khi chỉ GIẢM giá. Google trả **HTTP 204 thân rỗng** khi nhận lệnh — script phải coi 204 là thành công, nhưng 204 chưa phải bằng chứng đã áp.
  - Play chỉ migrate theo MỐC THỜI GIAN và theo vùng, không chọn từng người. Trước khi migrate một vùng, đọc người đăng ký ở vùng đó; nếu có ai đang ở giá THẤP hơn giá mới thì migrate sẽ TĂNG giá của họ → giữ nguyên vùng đó (lượt 28/10/2026 giữ một vùng vì lý do này).
  - Hiệu lực không hiện ngay: lượt 28/10/2026 gửi hai lần, cả hai HTTP 204; ở thời điểm ghi chú (04:48 UTC) chưa thấy `priceChangeDetails` ở người đăng ký, sau 40 phút (lần 1) và sau 5 phút (lần 2); theo dõi tiếp 3 giờ (60 lần đọc, 04:19Z–07:21Z) vẫn không thấy đổi giá ở 4 người đăng ký ID nên KHÔNG xác nhận được hiệu lực (nhật ký `play_migrate_yearly_20261028.json`). API Play v3 không có lệnh huỷ hay hoàn tác `migratePrices` (chỉ có `migratePrices` và `batchMigratePrices`): lệnh đã nhận thì không rút lại được, nên chỉ gửi khi đã chắc phạm vi. Chưa biết `oldestAllowedPriceVersionTime` nên đặt trước hay sau lúc đổi giá: ghi chú phiên khuyến nghị đặt TRƯỚC thời điểm PATCH giá, nhưng đợt 23/09/2026 ghi mốc 12:00Z trong nhật ký đã nằm trong commit lúc 11:45Z (có dấu ngược: mốc muộn hơn lúc commit) — chưa kiểm chứng, đừng coi là quy tắc.

**Đọc lại ngay sau lệnh ghi** (không báo "xong" khi chưa đọc lại): iOS — bản ghi giá mới có đúng `startDate`; intro đúng cấu hình và đúng giá; các nước không đụng vẫn nguyên (nhật ký 28/10/2026: 175 nước vẫn đủ intro). Android — đọc lại `basePlans` và offer; với migrate thì đọc `subscriptionsv2` của một người đăng ký.

---

## 5. Nhật ký ghi giá và hoàn tác

- **Vị trí và tên:** `products/<MÃ>/Finalized/pricing/_logs/<job>_<YYYYMMDD>.json` cùng `<job>_<YYYYMMDD>_BEFORE.json` (trạng thái hiện hành của đúng phần sẽ đổi, lấy trước lệnh ghi).
- **Mẫu:** `vn_price_change_20260923.json`, `ios_intro_offer_fix_20261021.json`, `android_intro_offer_fix_20261021.json`; đợt 28/10/2026: `yearly_to_offer_price_20261028.json`, `offer_nga_tza_fix_20261028.json`, `play_migrate_yearly_20261028.json`, kèm các file `_BEFORE`.
- **Trường các nhật ký mẫu dùng:** `job`, `date`, `requested_by`, `store`, định danh gói (`productId`, `subscriptionId` hoặc `basePlanId`), `rule` (luật chọn phạm vi), `method` (lệnh API đã dùng), `changes[]` (từng nước / vùng: trước → sau, kèm id bậc giá), `verified` (đọc lại thấy gì), `caveat`, `rollback {before_snapshot, how}`.
- **Người đăng ký:** nhật ký chỉ ghi mã băm rút gọn (`tag`) cùng vùng, trạng thái, giá — không ghi mã đơn hay email (mẫu `play_migrate_yearly_20261028.json`).
- **Hoàn tác:** iOS — tạo `subscriptionPrices` mới với bậc giá trước đó và `startDate` muộn hơn (người đã được hạ giá không tự đảo lại, xem §4); intro — xoá intro mới rồi tạo lại intro cũ. Android — `PATCH basePlans` với `regionalConfigs` trong file `_BEFORE` (`updateMask=basePlans`, cùng `regionsVersion`). Lệnh `migratePrices` đã gửi thì không rút lại được: API không có lệnh huỷ.

---

## 6. Chưa có sẵn trong repo

**Loại:** Observation | **Độ tin:** ✅ Verified — tìm mã trong `scripts/` và `tools/` ngày 28/10/2026

Chưa có script chuẩn cho: (a) đọc intro offer iOS và offer Android; (b) ghi giá / offer trực tiếp qua API; (c) đọc người đăng ký Play. Các lượt ngày 21/10 và 28/10/2026 dùng script tạm, không nằm trong repo. Cái có sẵn: `scripts/asc_price_history.py` (đọc lịch sử giá iOS), `scripts/offer_economics_sim.py` (mô phỏng economics của offer trên số liệu tổng hợp, không chạm store), `scripts/fx_rate.py` (USD/VND). Lặp lại việc nào thì dựng script chuẩn trong `scripts/` cho việc đó — mẫu ký token: `scripts/asc_pull.py`.

---

## 7. Quy tắc đặt tên mã gói và Retention Offer

**Loại:** Rule + Observation | **Độ tin:** 🟡 Likely — quy tắc đặt tên do bên dev app ghi lại (ảnh chụp tài liệu gửi ngày 12/11/2026, mô tả cách app đọc `base_` / `_offer`); phần Retention Offer qua API đã chạy thật 12/11/2026 trên Artasy (nhật ký `retention_offers_*` ở §5), chưa có người thứ hai kiểm lại

### 7.1 Quy tắc đặt tên mã gói (app tính "−X%" từ chính tên mã)

1. **Tiền tố sản phẩm + nhóm:** `<tiền tố>_` (Artasy: `artasy_`), rồi `sub_` cho gói định kỳ, `iap_` cho mua một lần, `micro_` cho gói lẻ.
2. **Mã phải chứa đúng một chữ chu kỳ:** `weekly`, `monthly`, `yearly` hoặc `lifetime`. App dùng chữ này để (a) hiển thị gói tuần/tháng/năm, (b) **tìm gói `base_` cùng chu kỳ để tính % giảm**. Thiếu chữ này thì gói không có giá gạch ngang và không có phần trăm.
3. **Gói giảm giá bán riêng thêm đuôi `_offer`**, ví dụ `artasy_sub_yearly_offer`. App tự nhận đây là bản giảm của `artasy_sub_yearly`.
4. **Gói `base_` là mốc giá, không bán:** `base_artasy_sub_weekly` · `base_artasy_sub_monthly` · `base_artasy_sub_yearly` · `base_artasy_iap_lifetime`. Giá `base_` luôn giữ ở **mức gốc** trên cả hai store, mọi quốc gia. Hạ giá gói `base_` thì mọi % giảm trong app tự nhỏ đi hoặc về 0; đổi giá gốc thì đổi ở gói `base_`.
5. **Cách app tính %:** lấy giá 4 gói `base_` từ store một lần → lấy danh sách gói đang bán từ server (mỗi gói có cờ `can_show_sale`) → ghép mỗi gói với `base_` **cùng chu kỳ theo chữ weekly/monthly/yearly/lifetime trong mã** → **chỉ khi `can_show_sale = true`** mới tính. `% giảm = 100 − (giá gói đang bán ÷ giá gói base_ × 100)`, làm tròn rồi làm tròn tiếp về bội số gần nhất của 5 (ví dụ 57 → −55%, 58 → −60%). Cùng một mã gói trả nhiều dòng (thường ở Android, mỗi offer một dòng) thì app giữ **dòng rẻ nhất**.
6. **Muốn bán gói tháng giảm giá ngay trên màn Premium** (không phải lúc huỷ): tạo sản phẩm `<mã chính>_offer` trên store → thêm mã vào danh sách gói trên server → bật `can_show_sale`. App tự so với `base_`, không sửa code.

### 7.2 Retention Offer — khác gói giảm giá ở §7.1

- Là offer **nằm bên trong** gói chính (vd `artasy_sub_monthly`), Apple tự hiện khi người dùng huỷ gói; **không đi qua màn Premium** nên không có % hay giá gạch ngang, và **không dính gói `base_`**, **không cần đuôi `_offer`**.
- **Mã offer** (không đổi được sau khi tạo): theo gợi ý của dev `<mã gói chính>_retention_<thời lượng>_<loại>`, vd `artasy_sub_monthly_retention_1m_free`; dùng **một mã chung cho mọi gói cùng chu kỳ** (Artasy gói năm: `artasy_sub_yearly_retention_1y_30off_base` cho cả 7 gói — giảm 30% so với giá gốc; hai lần làm trước đó bị user bắt làm lại, xem §7.3). Offer tháng đã tạo trước quy tắc này dùng mã `artasy_sub_retention_1m_30off` — giữ nguyên, đừng đổi.
- **Apple chỉ có ba kiểu offer:** `FREE_TRIAL`, `PAY_UP_FRONT`, `PAY_AS_YOU_GO` (trên web ghi Free / Pay up front / Pay as you go). Hết offer, người dùng tự bị tính giá gói đầy đủ trừ khi huỷ.

### 7.3 Cách làm qua API (script chuẩn)

```bash
python scripts/asc_retention_offers.py --product <MÃ> list --period yearly          # xem gói nào đã có offer
python scripts/asc_retention_offers.py --product <MÃ> create --period yearly        # chạy thử, không ghi
python scripts/asc_retention_offers.py --product <MÃ> create --period yearly --requested-by "<Vị trí - Tên>" --apply
# offer trả tiền: thêm --mode pay_up_front --offer-id <mã> --price-from <productId gói mẫu đã có offer cùng mã>
```

```bash
# Retention message + gắn gói (chữ + ảnh copy từ message mẫu; mặc định chạy thử, --apply mới ghi)
python scripts/asc_retention_offers.py --product <MÃ> message --period yearly --name "1Y retention offer" --copy-from "1M retention offer" --apply
```

**Trình tự chuẩn khi user nhờ "retention offer + message cho các gói <chu kỳ>"** (đã làm cho gói tháng và gói năm Artasy, 12/11/2026): (1) `create` offer cho mọi gói chu kỳ đó → (2) `message` tạo message mới tên `1M|1Y retention offer`, lấy chữ + ảnh từ message mẫu rồi gắn mọi gói → (3) báo user bấm tay *Add Retention Offer* ở từng gói trong message (§7.4) → (4) nộp duyệt khi user bảo. Message mới ở trạng thái `PREPARE_FOR_SUBMISSION`, không tự nộp. Gắn gói vào message mới thì gói bị gỡ khỏi message cũ.

```bash
# Offer giảm X% so với GIÁ GỐC (gói base_ cùng chu kỳ) — đã dùng cho gói năm Artasy: 30%
python scripts/asc_retention_offers.py --product <MÃ> create --period yearly --mode pay_up_front --duration ONE_YEAR --periods 1     --offer-id <mã gói chính>_retention_1y_30off_base --reference-name "1Y retention offer 30% off base" --discount-pct 30 --apply
# Làm lại offer: tạo bản đúng TRƯỚC, rồi xoá bản sai theo mã ở mọi gói cùng chu kỳ (lưu bản chụp)
python scripts/asc_retention_offers.py --product <MÃ> delete --period yearly --offer-id <mã cũ> --apply
```

- **QUY ƯỚC "GIẢM" (Leader/Marketing yêu cầu 12/11/2026): mọi lần user nói "giảm X%" đều là giảm so với GIÁ GỐC = giá gói `base_` cùng chu kỳ ở đúng nước đó, KHÔNG phải giá hiện hành của gói đang bán.** Lỗi đã xảy ra 12/11/2026: lần đầu tính theo giá hiện hành từng gói (vd `artasy_sub_yearly_sale30` giá gốc cao hơn nên offer cũng cao hơn), user bắt làm lại. Nay `--discount-pct` luôn lấy giá `base_` làm gốc và mọi gói cùng chu kỳ nhận cùng một bảng giá; không có `base_` thì script dừng, hỏi user.
- **`--discount-pct`**: mỗi nước lấy bậc giá Apple gần nhất với `giá gốc × (1 − %)` (đo 12/11/2026: tỉ lệ 0,694–0,708 ở 173/175 nước). Nước đang ở bậc giá thấp nhất thì không giảm được (Artasy: NGA 100 và TZA 500 giữ nguyên giá gốc). Bảng chọn từng nước nằm ở `price_choice` trong nhật ký. Lần đầu đọc bảng bậc giá mất vài phút (Apple giới hạn tốc độ, script tự lùi và thử lại); bảng được lưu tạm trong thư mục tạm của máy trong ngày.
- **Mã offer VÀ tên tham chiếu không dùng lại được, kể cả sau khi xoá** (Apple báo 409 "cannot be reused, even after deletion"). Làm lại thì đặt mã + tên mới, vì vậy chọn đúng ngay lần đầu và để chạy thử (không `--apply`) trước. Đã "đốt" ở các gói năm Artasy: mã `artasy_sub_yearly_retention_1m_free`, `artasy_sub_yearly_retention_1y_30off`; tên "1M retention offer" (offer Free), "1Y retention offer".
- Mặc định: `FREE_TRIAL` 1 tháng, đã trả ≥1 tháng, chờ ≥3 tháng giữa hai lần nhận, **mọi nước Apple có** (offer tháng cũ chỉ phủ 10 nước: AT, CA, DE, FR, GB, IE, IT, PT, SE, US). Script bỏ qua gói đã có offer cùng mã, đọc lại sau khi ghi và ghi nhật ký + `_BEFORE` vào `products/<MÃ>/Finalized/pricing/_logs/` (§5). Hoàn tác: `DELETE /v1/retentionOffers/{id}`.
- **Làm cho TẤT CẢ gói cùng chu kỳ, kể cả `base_`, `trial_`, `_sale30/50`, `_offer`** — đây là cách đã chọn ở Artasy (12/11/2026); đổi phạm vi thì ghi lại ở đây.
- Offer trả tiền dùng chung một bảng giá cho mọi gói cùng chu kỳ (từ giá gốc `base_` hoặc copy từ gói mẫu): gói đang bán rẻ hơn mức đó thì offer không rẻ hơn giá gói — xem lại trước khi ghi.

### 7.4 Retention Message — làm được gì qua API

- **Làm được:** tạo message (`POST /v1/retentionMessages`, cần `referenceName` + `app`), tạo version (`POST /v1/retentionMessageVersions`), chữ theo ngôn ngữ (`/v1/retentionMessageLocalizations`: `locale`, `header`, `body`), gắn ảnh bằng cách tạo `appAssetLibraryPlacements` (`placementType=RETENTION_MESSAGE_ASSET` + `image` + `retentionMessageVersion`; dùng lại ảnh đã có qua `include=image` của placement cũ), gắn message vào gói (`PATCH /v1/subscriptions/{id}/relationships/retentionMessage`; mỗi gói chỉ một message, gắn message mới thì gỡ khỏi message cũ).
- **Không làm được:** gắn offer vào message — offer chỉ liên kết gói + bảng giá, message không nhận offer, API không có đường nào khác (đã dò). Bước này **phải bấm trên web**: message → *Subscriptions & Offers* → *Add Retention Offer* → chọn offer có sẵn của từng gói. Message không sửa được sau khi tạo (chỉ tạo/xoá/đọc).
- Chữ message **không được nhắc giá hay giảm giá** (Apple từ chối). Ảnh 3840×2160 hoặc 5244×2950.
- Apple đôi lúc trả 401 chập chờn dù token đúng → ký lại và thử lại (script đã làm sẵn).
