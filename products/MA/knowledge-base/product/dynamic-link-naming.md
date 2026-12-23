# Product — Quy ước đặt tên dynamic link (hub.mazii.net)

> **Cập nhật:** 05/08/2026 | **Nguồn:** hướng dẫn của Dev team [`references/product-info/dynamic-link-guide-dev.md`](../../references/product-info/dynamic-link-guide-dev.md) (04/08/2026) + chuỗi redirect đã trace 29/07/2026 ([`attribution-links.md`](./attribution-links.md)) + giới hạn công bố của Apple
> Quy ước đặt tên cho **slug · tên hiển thị · 3 ô UTM · campaign text (ct)** trong form tạo dynamic link. Mục đích: một link vừa đọc ra được chiến dịch/thị trường/kênh, vừa cộng được tổng theo chiến dịch trên dashboard, vừa ghép được với số install iOS ở App Store Connect.
> **Yêu cầu bởi:** Leader MKT - LuongTD

---

## 1. Năm ràng buộc quyết định hình dạng tên

| # | Ràng buộc (nguồn) | Hệ quả cho cách đặt tên |
|---|---|---|
| 1 | **Slug là vĩnh viễn — không tái sử dụng được, kể cả link đã xoá** (hướng dẫn Dev §5.1) | Mọi slug **bắt buộc có hậu tố phiên bản `-v1`**. Tạo sai/cần làm lại → `-v2`, không phải mất tên |
| 2 | **Tham số gắn thêm vào cuối short URL bị bỏ qua** — hệ thống chỉ dùng UTM đã lưu trong DB (Dev §5.3; khớp với trace 29/07: macro campaign của TikTok không được chuyển tiếp) | **Mỗi kênh / mỗi biến thể quảng cáo = một link riêng.** Không có cách "một link dùng chung rồi gắn UTM lúc chạy" |
| 3 | **Dashboard gộp số theo `utm_campaign`, `utm_source`, hoặc `slug`** (Dev §4, §6.1) | `utm_campaign` phải **giống nhau cho mọi link trong cùng chiến dịch** — đây là thứ duy nhất cho ra tổng toàn chiến dịch. Đặt `utm_campaign` riêng cho từng link là **mất khả năng xem tổng** |
| 4 | **iOS: lượt cài của user chưa có app KHÔNG vào dashboard.** Nguồn duy nhất là App Store Connect → Campaigns, cần điền `ct` + `pt` (Dev §5.5) | `ct` là trường **bắt buộc** với mọi campaign iOS mục tiêu install. Apple giới hạn `ct` **30 ký tự** ([tài liệu Apple](https://developer.apple.com/help/app-store-connect-analytics/acquisition/campaign-links/)) → chốt **`ct` = slug** và **giữ slug ≤ 30 ký tự** để không phải quản hai cái tên. Ràng buộc này áp cho **mọi link có điền `ct`** — tức gần như mọi link, trừ link chỉ chạm người đã có app (banner/popup/notification trong app) — xem §4.4 |
| 5 | **App Store Connect chỉ hiện một campaign sau ≥ 24 giờ và ≥ 5 lượt tải đầu tiên** ([tài liệu Apple](https://developer.apple.com/help/app-store-connect-analytics/acquisition/campaign-links/)) | Không chia link nhỏ hơn mức ~5 install iOS/ngày, nếu không phía iOS sẽ trắng số ở mọi nhánh |

Ô `pt` (Apple provider ID) = **`111487846`** — không phải hỏi Dev, giá trị này đã khai trong [`config/projects.json`](../../config/projects.json) và khớp với chuỗi redirect đã trace của 2 link đang chạy.

Giới hạn của form (Dev §2.1): slug tối đa 255 ký tự, chỉ `a-z A-Z 0-9 -`; `ct` tối đa 255. **Hạn mức 30 ký tự dưới đây là tự đặt** để `ct` không vượt giới hạn của Apple, không phải form chặn.

---

## 2. Slug — công thức chuẩn

```
<campaign>-<thị-trường>-<kênh>[-<biến-thể>]-v<N>
```

**Luật hình thức:**

1. Chỉ **chữ thường a–z, số 0–9, gạch ngang `-`**. Form cho phép chữ hoa, nhưng bộ lọc slug trên dashboard là **so khớp chính xác, không tìm gần đúng** (Dev §4) → chữ thường hết để không gõ sai.
2. **Gạch ngang chỉ ngăn trường.** Bên trong một trường viết liền (`songtot2608`, `videoa`, `posterhn`) — nhờ vậy tách trường bằng máy luôn đúng.
3. Tổng **≤ 30 ký tự** với link có điền `ct` (ràng buộc #4) — tức gần như mọi link; chỉ link chạm riêng người đã có app (`inapp`, `push`) mới bỏ `ct` và được dài hơn (§4.4). Ngân sách: campaign ≤ 11 · thị trường 2 · kênh ≤ 7 · biến thể ≤ 8 · `-v1` 3.
4. Đủ trường `campaign`, `thị-trường`, `kênh`, `v<N>`. Biến thể chỉ thêm khi thật sự có ≥ 2 biến thể.

### 2.1 Trường `campaign` — cũng chính là giá trị `utm_campaign`

```
<tên><yymm>        ví dụ: tet2602 · jlpt2612 · songtot2608 · ramadan2603
<tên>              (chiến dịch chạy dài, không có đợt) ví dụ: brand · kanji
```

- Tên viết liền, không dấu, ≤ 7 ký tự khi có `yymm`.
- **Chiến dịch có thời hạn bắt buộc mang `yymm`.** Dashboard cộng doanh thu theo attribution lifetime và không có cửa sổ (Dev §5.12) → thiếu `yymm` thì Tết 2026 và Tết 2027 gộp vào một dòng, không tách được đợt.
- **Chiến dịch chạy dài không mang `yymm`** để giữ một dòng số liên tục theo tháng/năm.

**`utm_campaign` = mức mà anh muốn xem TỔNG ở Play Console** — không cố định bằng trường `campaign` của slug. Lý do: chuỗi `referrer` gửi sang Google Play chỉ mang 3 ô UTM + `click_id`, **không mang slug** (trace 29/07) → thứ gì không có trong `utm_campaign` thì Play Console không tách ra được.

| Muốn xem tổng ở mức | `utm_campaign` | Ví dụ |
|---|---|---|
| Cả chiến dịch (mọi kênh, mọi thị trường) | `<campaign>` | `tet2602` |
| Từng page / từng nguồn organic social | `<campaign>-<kênh>-<tên-page-đầy-đủ>` | `organic-fb-dailyjapanese` |

Mọi link cùng một mức phải dùng **đúng một chuỗi giống nhau** — dashboard và Play Console đều gộp bằng so khớp chính xác. Tổng lớn hơn vẫn xem được bằng cách cộng các dòng cùng tiền tố (`organic-…`) hoặc gộp theo `utm_source`.

**Nhóm organic social — tên page ghi ĐẦY ĐỦ, không viết tắt** (để tìm ra link theo tên page):

| Chỗ | Yêu cầu |
|---|---|
| **Dynamic link name** | Tên page **nguyên văn như trên nền tảng** (`Daily Japanese`) — đây là trường được tìm kiếm trong danh sách Admin, luôn đầy đủ kể cả khi dài |
| **`utm_campaign`** | Tên page đầy đủ dạng kebab: `organic-fb-dailyjapanese` |
| **Slug** | Dùng tên page đầy đủ nếu tổng ≤ 30 ký tự: `organic-en-fb-dailyjapanese-v1` (đúng 30). Vượt 30 → rút gọn **chỉ ở slug**, ghi cặp rút gọn ↔ đầy đủ vào sổ §6; hai chỗ trên vẫn phải đầy đủ |

### 2.2 Trường `thị trường`

Mã viết thường theo [`config/markets.json`](../../config/markets.json): `vn` · `jp` · `tw` · `id` · `us`. Sắp mở: `th` · `kr` · `mm` · `np`. Dùng chung nhiều thị trường, không cần tách số → `xx`.

Thêm `en` = **kênh tiếng Anh toàn cầu** (page/kênh social tiếng Anh — trùng cách đánh dấu của data social: `MA_EN_FBPage...`, `Reports/Social/EN/`). Lưu ý khi đối chiếu: install của nhóm `en` rơi vào **US + Other** trong BusMetrics, không có dòng riêng.

### 2.3 Trường `kênh` — và `utm_source` / `utm_medium` đi kèm

Một mã kênh khoá cứng một cặp `utm_source` + `utm_medium`. Điền lệch bảng này là dashboard tách nguồn rời rạc, cộng lại không ra tổng (lỗi đang có: `utm_source` lúc `tiktok`, lúc `meta-sale1407`; `utm_medium` lúc `cps` lúc `cpc` — [`attribution-links.md`](./attribution-links.md) lỗi #3).

| Mã kênh (trong slug) | `utm_source` | `utm_medium` | Dùng cho |
|---|---|---|---|
| `ttads` | `tiktok` | `cpc` | TikTok Ads |
| `tt` | `tiktok` | `organic-post` | Bài đăng TikTok |
| `metaads` | `meta` | `cpc` | Meta Ads — **gộp Facebook + Instagram** |
| `fb` | `facebook` | `organic-post` | Fanpage Facebook (organic) |
| `ig` | `instagram` | `organic-post` | Instagram (organic) |
| `gads` | `google` | `cpc` | Google Ads / UAC |
| `asa` | `apple` | `cpc` | Apple Search Ads |
| `yt` | `youtube` | `organic-post` | YouTube |
| `kol` | `kol` | `influencer` | KOL/KOC (tên KOL nằm ở trường **biến thể**, không nhét vào `utm_source`) |
| `zalo` | `zalo` | `organic-post` | Zalo OA |
| `mail` | `email` | `email` | Email |
| `inapp` | `inapp` | `banner` | Banner / popup / notification trong app |
| `push` | `inapp` | `push` | Notification đẩy |
| `bio` | `bio` | `bio` | Link in bio |
| `qr` | `offline` | `qr-offline` | QR trên poster, standee, tờ rơi |
| `web` | `web` | `referral` | mazii.net, blog, landing page |
| `pr` | `pr` | `referral` | Báo chí / đối tác |

Cần kênh mới → **thêm một dòng vào bảng này rồi mới dùng**, không tự đặt mã ngoài bảng.

**Meta: paid gộp, organic tách.** Quảng cáo Facebook và Instagram dùng chung một mã `metaads` + `utm_source` = `meta` → dashboard cho ra **tổng Meta Ads** thay vì hai dòng rời (Ads Manager đã tách được placement nên không cần tách ở đây). Ngược lại **kênh organic giữ hai mã riêng** `fb` và `ig` với `utm_source` = `facebook` / `instagram` — traffic tự nhiên từ hai kênh này cần đo tách nhau. Định dạng bài (story, reels) không đi vào `utm_medium` mà đặt ở **trường biến thể** + cột **Định danh cụ thể** của sổ §6.

### 2.4 Trường `biến thể` (tuỳ chọn)

Viết liền, ≤ 8 ký tự. Dùng cho: creative (`videoa`, `videob`), vị trí đặt poster (`posterhn`, `posterdn`), tên KOL (`linhpham` → `linhp`), hoặc **mục tiêu** khi cùng một chiến dịch × thị trường × kênh chạy cả hai hướng: `inst` (đẩy vào store) và `web` (đẩy vào web).

Chỉ tách biến thể khi mỗi nhánh dự kiến ≥ 5 install iOS/ngày (ràng buộc #5), nếu không thì gộp lại.

### 2.5 Trường `v<N>` — bắt buộc

`-v1` cho link đầu tiên. Cần một link mới cùng tên (điền sai, đổi cấu hình hành vi, tạo lại) → `-v2`. Không có trường này thì một lần tạo sai là mất tên đó mãi mãi (ràng buộc #1).

### 2.6 Ví dụ

| Slug | Ký tự | `utm_campaign` | Đọc ra là |
|---|---:|---|---|
| `brand-vn-ttads-v1` | 17 | `brand` | TikTok Ads VN, acquisition chạy dài |
| `tet2602-vn-metaads-videoa-v1` | 28 | `tet2602` | Tết (02/2026) VN, Meta Ads, creative A |
| `tet2602-vn-metaads-videob-v1` | 28 | `tet2602` | Cùng chiến dịch, creative B — gộp theo `utm_campaign` ra tổng Tết |
| `jlpt2612-jp-metaads-v1` | 22 | `jlpt2612` | JLPT kỳ 12/2026, JP, Meta Ads |
| `songtot2608-tw-kol-linhp-v1` | 27 | `songtot2608` | Campaign Sống tốt ở Nhật 08/2026, TW, KOL Linh P |
| `hnevent2608-vn-qr-posterb-v1` | 28 | `hnevent2608` | Sự kiện HN 08/2026, QR poster vị trí B |
| `kanji-xx-inapp-v1` | 17 | `kanji` | Banner in-app dẫn sang Mazii Kanji, chạy dài |

---

## 3. Ô "Dynamic link name" (tối đa 255)

```
<slug> · <mô tả tiếng Việt ngắn> · <handle người tạo>
```

Ví dụ: `tet2602-vn-metaads-videoa-v1 · Tết 2026 VN Meta Ads video A · LuongTD`

Mở đầu bằng slug vì đây là trường được tìm kiếm trong danh sách link (Dev §2.1) — gõ slug ra đúng một dòng. Mô tả tiếng Việt để người không tạo link vẫn hiểu; handle để biết hỏi ai, lấy từ [`config/team-roster.md`](../../config/team-roster.md).

---

## 4. Bảng điền nhanh cả form

| Ô trong form | Điền gì |
|---|---|
| **Short URL link** (slug) | Theo §2 |
| **Deep link URL** | URL đích đầy đủ có `https://`. **Không tự gắn `utm_*` vào đây** — form đã có 3 ô UTM riêng, gắn thêm sẽ có hai bộ tham số chồng nhau. *Ngoại lệ duy nhất:* khi hành vi chọn **Custom URL** thì bắt buộc tự nhúng `utm_*` vào chính URL đó, vì hệ thống không gắn gì cả (Dev §5.4) |
| **Dynamic link name** | Theo §3 |
| **Hành vi Apple / Android** | Mục tiêu install → *Mở trong ứng dụng* → **App Store page / Google Play page**. Mục tiêu web → *Mở URL deep link trong trình duyệt*. **Tránh Custom URL** (mất tracking). Mặc định của form là "trong trình duyệt" — phải đổi tay cho campaign install |
| **Campaign text (ct)** | **= slug, y nguyên từng ký tự.** Bắt buộc với mọi campaign iOS mục tiêu install (ràng buộc #4) |
| **Apple provider ID (pt)** | `111487846` |
| **Preview title (st)** | Tiếng bản địa của thị trường, ≤ 60 ký tự. Không nhét slug/mã nội bộ |
| **Preview image URL (si)** | **Bắt buộc điền** — để trống là card share vỡ ảnh (Dev §5.6). Ảnh 1200×630. Đặt tên file `og-<slug>.png`; đổi ảnh mà giữ link → `og-<slug>-v2.png`, không ghi đè |
| **Preview description (sd)** | ≤ 110 ký tự |
| **utm_source** | Theo bảng §2.3 (khoá theo mã kênh) |
| **utm_medium** | Theo bảng §2.3 |
| **utm_campaign** | = trường `campaign` của slug (§2.1), **giống nhau cho mọi link cùng chiến dịch** |
| **Bỏ qua trang xem trước ứng dụng** | Không tick — hiện chưa có tác dụng (Dev §5.7) |

### 4.1 Ví dụ hoàn chỉnh — đo organic từ một page Facebook về lượt tải app

Page `Daily Japanese` (page tiếng Anh), mục tiêu: đo lưu lượng install riêng của page này.

| Ô | Giá trị |
|---|---|
| Short URL link | `organic-en-fb-dailyjapanese-v1` |
| Deep link URL | `https://mazii.net/en` |
| Dynamic link name | `organic-en-fb-dailyjapanese-v1 · FB Daily Japanese Organic Install · LuongTD` |
| Hành vi Apple | Mở deep link trong ứng dụng → **App Store page** |
| → Campaign text (ct) | `organic-en-fb-dailyjapanese-v1` |
| → Apple provider ID (pt) | `111487846` |
| Hành vi Android | Mở deep link trong ứng dụng → **Google Play page** |
| Preview title (st) | `Mazii - Japanese Dictionary` |
| Preview image URL (si) | URL ảnh trực tiếp 1200×630 (xem §4.2) |
| Preview description (sd) | `Look up kanji, learn vocabulary, and prep for JLPT - free.` |
| utm_source | `facebook` |
| utm_medium | `organic-post` |
| utm_campaign | `organic-fb-dailyjapanese` |
| Bỏ qua trang xem trước | không tick |

Đọc số: install Android thật ở **Play Console → Acquisition → UTM** (dòng `organic-fb-dailyjapanese`) · install iOS thật ở **App Store Connect → Campaigns** (theo `ct`) · click → đơn → doanh thu ở **dashboard Thống kê Dynamic Link** (Gộp theo Slug). Cột "Cài" của dashboard **không phải** install thật (Dev §5.9) — chỉ dùng để nối sang đơn/doanh thu.

### 4.2 Ảnh preview (si) — phải là URL ảnh trực tiếp

- **Bắt buộc điền** cho mọi link có thể bị chuyển tiếp — không chỉ link đăng lên social. Link trong email/QR rất hay được người nhận gửi lại qua Zalo/Messenger, lúc đó thẻ xem trước mới là thứ quyết định người ta có bấm không. Để trống là vỡ ảnh (Dev §5.6).
- **1200×630 (tỉ lệ 1.91:1).** Ảnh nhỏ hơn (vd feature graphic 1024×500) sẽ ra card nhỏ, chữ mờ, và bị cắt hai bên vì lệch tỉ lệ.
- Đặt tên file `og-<slug>.png`; đổi ảnh mà giữ link → `og-<slug>-v2.png`, không ghi đè (để còn đối chiếu khi số đổi).
- **Link Google Drive dạng `/file/d/<id>/view` KHÔNG dùng được** — nó trả về một trang web, bot Facebook không lấy được ảnh. Đổi sang dạng ảnh trực tiếp: `https://lh3.googleusercontent.com/d/<id>` (đã kiểm bằng user-agent `facebookexternalhit`, trả về đúng file ảnh).
- Drive chỉ nên dùng tạm: đường dẫn phụ thuộc quyền "bất kỳ ai có link" và Google có thể chặn hotlink. Ổn định thì host ở CDN của sản phẩm (`cdn.mazii.net/...` như ví dụ của Dev).
- Sau khi lưu link, dán short URL vào một cuộc trò chuyện riêng để kiểm tra thẻ xem trước. Facebook lưu đệm thẻ này → đổi ảnh sau khi đã chia sẻ thì phải chờ, hoặc làm mới bằng Sharing Debugger.

### 4.3 Theo từng loại kênh — tạo bao nhiêu link, biến thể chứa gì, cạm bẫy riêng

Công thức §2 áp cho mọi kênh; phần khác nhau là **chia link tới mức nào** và **cạm bẫy đo lường của kênh đó**.

**Luật chung để quyết số link:** số link = số đơn vị mà anh muốn **so sánh với nhau**. Đơn vị nhỏ nhất phải dự kiến ≥ 5 install iOS/ngày, dưới mức đó thì gộp lại (ràng buộc #5).

| Kênh | Tạo bao nhiêu link | Biến thể chứa gì | Cạm bẫy riêng |
|---|---|---|---|
| **TikTok Ads · Meta Ads** (`ttads` `metaads`) | 1 link cho mỗi **chiến dịch × thị trường**. KHÔNG tạo theo từng creative — Ads Manager đã có số creative, chia nhỏ chỉ làm vướng ngưỡng 5 install iOS | `inst` / `web` khi cùng chiến dịch chạy hai mục tiêu; hoặc mã ad set nếu các ad set có đích khác nhau | ① Ads Manager **không báo install** cho objective traffic — đừng tìm số ở đó. ② Tiền tố thị trường trong tên chiến dịch trên Meta/TikTok **không phản ánh nơi phân phối thật** (đã verify: `JP_MA_...` phân phối 82% VN) → mã thị trường trong slug là thị trường *nhắm*; đối chiếu phải dùng country breakdown của nền tảng. ③ Macro `__CAMPAIGN_ID__` nhồi vào short link bị bỏ qua, vô ích |
| **Google Ads (UAC) · Apple Search Ads** (`gads` `asa`) | Mặc định **không dùng** dynamic link — hai nền tảng này đẩy thẳng store và có attribution riêng. Chỉ dùng khi chạy traffic về web/landing | Như trên | Dùng dynamic link cho UAC/ASA install là tự tạo thêm một lớp đo lường không cần thiết, số sẽ lệch với báo cáo nền tảng |
| **Page social organic** (`fb` `ig` `tt` `yt` `zalo`) | 1 link cho mỗi **page**, dùng lại cho nhiều bài. Chỉ tạo link riêng cho một bài khi cần đo đúng bài đó | Tên page đầy đủ (§2.1); bài riêng → thêm `postyymmdd` | Mỗi bài một link = số vụn, phần lớn link không đủ 5 install iOS nên iOS trắng số |
| **KOL / KOC** (`kol`) | 1 link cho mỗi KOL | Handle KOL; một KOL đăng nhiều nền tảng thì tách `<handle>tt`, `<handle>ig` | `utm_source` luôn là `kol` (không nhét tên KOL vào) — nhờ vậy gộp theo `utm_source` ra tổng booking |
| **Website / blog** (`web`) | 1 link cho mỗi **vị trí đặt** (`home`, `blog`, `footer`, `popup`) | Vị trí đặt | Người bấm đang **ở trên web** → đừng để Deep link URL trỏ về đúng trang họ đang đứng (bấm xong không thấy gì thay đổi). Trỏ tới bước tiếp theo có giá trị |
| **Email** (`mail`) | 1 link cho mỗi **lần gửi** (campaign token mang `yymm`) | Phân khúc nhận thư (`new`, `trial`, `churn`) | Công cụ email tự bọc lại link để đếm click → vẫn về hub nên vẫn đo được, nhưng **số click của công cụ email ≠ cột Click của dashboard**, đừng cộng hai số |
| **Trong app** (`inapp` `push`) | 1 link cho mỗi **vị trí banner × chiến dịch** | Tên banner / tên notification | Người bấm **đã có app** → gần như toàn bộ rơi vào cột "Đã cài" (re-engagement), install ≈ 0 → **không cần điền `ct`/`pt`**. Dùng để đo đơn/doanh thu từ banner, không dùng để đo lượt cài |
| **QR offline** (`qr`) | 1 link cho mỗi **vị trí đặt vật lý** — đó là cách duy nhất so được điểm nào hiệu quả | Vị trí (`posterhn`, `boothdn`) | Poster in rồi không sửa được → **tuyệt đối không xoá link**; hết đợt thì trỏ Deep link URL về trang chủ. Slug nên ngắn vì có người gõ tay |
| **PR / đối tác** (`pr`) | 1 link cho mỗi đối tác | Tên đối tác | Đối tác đòi landing riêng → phải chọn **Custom URL** = mất `utm_*` và `click_id` → tự nhúng `?utm_source=...&utm_medium=...` vào chính URL đó |
| **Link in bio** (`bio`) | 1 link cho mỗi nền tảng | Nền tảng (`tt`, `ig`) | Chạy dài → **không** mang `yymm`, để số liệu liền mạch theo tháng |

### 4.4 Ba lớp mục tiêu — install · re-engagement · upsell

Tất cả phần trên viết cho **lớp A (install)**. Hai lớp còn lại nhắm **người đã có app** nên đổi cả cách điền form lẫn cách đọc số.

| | **A — Acquisition** | **B — Re-engagement** | **C — Upsell / monetization** |
|---|---|---|---|
| Nhắm ai | Chưa có app | Đã có app, lâu không mở | Đã có app, chưa mua hoặc sắp hết hạn |
| Đích (Deep link URL) | Trang giới thiệu / trang chủ theo locale | **Route một tính năng cụ thể** | Trang gói / paywall / tính năng khoá |
| Hành vi iOS + Android | Mở trong ứng dụng → store | Mở trong ứng dụng → store (số ít đã xoá app thì cài lại) | Bán qua web → "trong trình duyệt"; bán trong app → "trong ứng dụng → store" |
| `ct` + `pt` | **Bắt buộc** | **Điền** nếu kênh chạm được người KHÔNG có app (email, web, QR, PR, organic social, KOL) — họ có thể đã gỡ app hoặc chưa từng cài. Chỉ bỏ trống với kênh trong app (`inapp`, `push`) | Như lớp B |
| Hạn 30 ký tự cho slug | **Có** (vì `ct` = slug) | **Có**, trừ khi bỏ trống `ct` (kênh trong app) | Như lớp B |
| Tiền tố campaign token | `<tên><yymm>` | `retarget<yymm>` | `upsell<yymm>` |
| Ví dụ slug | `tet2602-vn-metaads-videoa-v1` | `retarget2608-vn-mail-aichat-v1` (30) | `upsell2608-vn-mail-premium-v1` (29) |
| Số cần đọc | Cài (Play Console + App Store Connect) | Click · **Đã cài** | Click · **Đã cài** · chuyển đổi trong app |

**Lớp B/C vẫn nên điền `ct` + `pt` khi kênh chạm được người không có app.** Danh sách email/web luôn có người **đã gỡ app** hoặc **chưa từng cài** (ví dụ user đăng ký trên web) — với họ link vẫn dẫn ra store, nên có `ct` là có số ở App Store Connect, không có thì mất trắng. Điền `ct` không mất gì cả.

⚠️ Cần biết khi đọc: App Store Connect → Campaigns đếm theo **First-Time Downloads**. Người **từng cài rồi gỡ** thường được Apple xếp vào **Redownloads** — nhóm này có thể KHÔNG hiện trong Campaigns, nên số ở đó chủ yếu là người chưa từng cài. Chưa verify bằng số thật của mình; khi có số đầu tiên thì đối chiếu lại.

**Cảnh báo quyết định — cột Đơn/Doanh thu KHÔNG đo được hiệu quả của link lớp B/C.** Nhãn attribution là **first-touch, một user chỉ có đúng một nhãn suốt đời** (Dev §5.9): user đã được gắn cho một link cũ thì đơn phát sinh sau khi bấm link retarget/upsell **vẫn quy về link cũ**. Nghĩa là dashboard này là công cụ đo **first-touch acquisition**, không phải công cụ đo re-engagement hay upsell — dùng cột Đơn của link lớp B/C để chấm hiệu quả chiến dịch upsell là kết luận sai.

Đo lớp B/C ở đâu thay thế:

| Cần biết | Đọc ở đâu |
|---|---|
| Bao nhiêu người bấm, bao nhiêu người vào được app | Cột **Click** và **Đã cài** của dashboard — hai cột này không bị first-touch ảnh hưởng |
| Vào app rồi có làm hành động mục tiêu không (mở tính năng, tới paywall, mua) | Funnel in-app / GA4 theo màn hình đích, cùng cửa sổ thời gian với đợt gửi (per-growth · per-monet) |
| Đóng góp thật của đợt gửi | So nhóm nhận với **nhóm giữ lại không gửi (holdout)** — với email/push đây là cách duy nhất tách được đóng góp |

**Đích của lớp B/C phải là đường dẫn mà APP hiểu.** Không xác minh được từ bên ngoài: web trả `200` cho mọi đường dẫn, kể cả đường dẫn bịa (`/vi/zzzznotarealpage` → 200) → **bắt buộc mở thử link trên máy có app** trước khi phát hành. Tài liệu Dev chỉ nêu 2 ví dụ chắc chắn: `/<locale>/premium` và `/<locale>/search/word/javi/<từ>`. Cần thêm route thì xin Dev **bản đồ URL ↔ màn hình** (hệ banner in-app đang điều hướng bằng mã màn hình riêng — `premium`, `test`, `camera`, `conversation`, `handwrite` — không dùng URL, nên không suy ngược ra được).

---

## 5. Danh sách cấm

1. Chữ hoa, dấu tiếng Việt, khoảng trắng, gạch dưới `_` trong slug.
2. Slug > 30 ký tự **ở link có điền `ct`** → `ct` vượt giới hạn Apple, mất số install iOS.
3. Slug không có hậu tố `-v<N>`.
4. **`utm_campaign` đặt riêng cho từng link** → mất tổng toàn chiến dịch trên dashboard.
5. `utm_campaign` thiếu `yymm` với chiến dịch có thời hạn → các đợt gộp vào nhau, không so được.
6. Ngày tháng hoặc tên chiến dịch nhồi vào `utm_source` (`meta-sale1407`), hoặc tên KOL nhồi vào `utm_source` (`kol-abc`) → nguồn bị tách vụn.
7. Hai mã `utm_medium` cho cùng một kiểu mua (`cps` và `cpc`) — chốt `cpc`.
8. Đổi slug của link đã phát hành (link cũ trả 404 + số bị chia hai mảnh — Dev §5.2).
9. Xoá link đang chạy quảng cáo (trả 404 ngay) — hết đợt thì trỏ *Deep link URL* về trang chủ (Dev §5.14).
10. Chọn **Custom URL** mà không tự nhúng `utm_*`.
11. Để trống **Preview image URL** với link đem đi share.
12. Bỏ trống `ct` với campaign iOS mục tiêu install.
13. Tách link/biến thể nhỏ hơn mức ~5 install iOS/ngày.
14. Dùng cột **Đơn / Doanh thu** của link re-engagement/upsell để chấm hiệu quả đợt gửi — nhãn first-touch làm đơn quy về link cũ (§4.4).
15. Phát hành link lớp B/C mà chưa mở thử trên máy có app — không có cách nào biết app có nhận route đó hay không (§4.4).

---

## 6. Sổ đăng ký link

Admin không có trường ghi chú (Dev §6.1) và slug không tái sử dụng được kể cả sau khi xoá → **phải tra sổ trước khi tạo link**.

**Sổ ở đâu:** Google Sheet **[Mazii | Dynamic Link](https://docs.google.com/spreadsheets/d/1sOtg0k96KS3IW_uTEcS9g2wTGkuecs9y6pZspz1UYkY/edit)** — id + URL khai trong [`config/dynamic-link-registry.json`](../../config/dynamic-link-registry.json) nên máy nào pull repo về cũng mở được đúng sổ, không phải đi hỏi link. Vận hành bằng [`scripts/dynamic_link_registry.py`](../../scripts/dynamic_link_registry.py):

| Việc | Lệnh |
|---|---|
| Dựng cột + dropdown + cảnh báo độ dài (chạy 1 lần) | `python scripts/dynamic_link_registry.py --init` |
| Tra slug đã dùng chưa (**làm trước khi tạo link**) | `python scripts/dynamic_link_registry.py --check <slug>` |
| Ghi một link vừa tạo | `python scripts/dynamic_link_registry.py --add --slug … --lop A --kenh metaads …` |
| Xem sổ | `python scripts/dynamic_link_registry.py --list` |

25 cột, thứ tra-cứu trước / cấu hình sau: `Trạng thái` · `Lớp` · `Slug` · `Link đầy đủ` (công thức) · `Ký tự` (công thức, tự tô đỏ khi > 30 mà có `ct`) · `Tên hiển thị` · `Chiến dịch` · `Thị trường` · `Kênh` · `Định danh cụ thể` · `Biến thể` · `Deep link URL` · `Hành vi iOS` · `Hành vi Android` · `ct` · `pt` · `utm_source` · `utm_medium` · `utm_campaign` · `Ảnh preview (si)` · `Ngày publish` · `Nơi đặt link` · `Người tạo` · `Đo ở đâu` · `Ghi chú`.

Trạng thái: `live` · `paused` (đã trỏ deep link về trang chủ) · `retired`. Lớp: `A - Install` · `B - Re-engagement` · `C - Upsell` (§4.4).

Sheet có 3 tab: **`Tổng hợp`** (sổ) · **`Từ vựng`** (nguồn của dropdown) · **`Giải thích`** (59 dòng định nghĩa: từng ô trong form, từng cột dashboard, từng giá trị `utm_source`/`utm_medium`, khái niệm nền như nhãn first-touch / Install Referrer / campaign token Apple, và bảng "muốn xem gì thì lọc thế nào"). Người mới nhận việc đọc tab `Giải thích` là hiểu được cách hệ thống hoạt động và biết lọc dashboard — không cần đọc file này.

Script tự làm 4 việc để đỡ sai tay: chặn slug trùng, chặn ký tự lạ, tự điền `ct` = slug + `pt` từ registry cho lớp A (và bỏ trống cho lớp B/C), tự điền `utm_source`/`utm_medium` theo mã kênh. Thêm kênh/thị trường/trạng thái mới → thêm một dòng vào tab **Từ vựng** của sheet, dropdown đọc theo dải ô nên **không phải sửa script**.

### Bốn link đã tồn tại (hiện trạng — **không đổi tên**)

| Slug đang chạy | Đích | utm_source | utm_medium | utm_campaign | Ghi chú |
|---|---|---|---|---|---|
| `tiktok-ads-vn` | Store (Play + App Store) | `tiktok` | `cps` | `tiktok-ads-vn` | `ct` có ✔ · `utm_medium` lệch chuẩn · `utm_campaign` đặt riêng theo link nên không gộp được với link khác cùng chiến dịch |
| `meta-ads-jp` | Store (Play + App Store) | `meta` | `cpc` | `meta-ads-jp` | `ct` có ✔ · `utm_source` = `meta` **khớp chuẩn hiện tại** |
| `meta-sale` | Store (Play + App Store) | `meta` | `cpc` | `sale` | **Đã đưa về chuẩn 05/08/2026**: thêm `ct` = `meta-sale` + `pt`; `utm_source` `meta-sale1407` → `meta`; `utm_campaign` `meta_sale1407` → `sale`. Đọc số chuỗi dài phải cộng cả nguồn cũ `meta-sale1407` (data trước 05/08). Link dùng chung VN + JP, nhiều đợt → token dạng chạy dài, thị trường `xx` |
| `mazii-kanji-app-download` | Mazii Kanji (iOS `id6748006251` / Android `com.mazii.kanji`) | — | — | — | Dùng trong banner in-app ([`scripts/banner/data/banners.json`](../../scripts/banner/data/banners.json)) · chưa khai UTM nên không hiện trong bất kỳ nhóm nào của dashboard |

### Tên theo chuẩn mới khi tạo link thay thế

| Link cũ | Tên mới | `utm_campaign` |
|---|---|---|
| `tiktok-ads-vn` | `brand-vn-ttads-v1` | `brand` |
| `meta-ads-jp` | `brand-jp-metaads-v1` | `brand` |
| `meta-sale` | `sale<yymm>-<mkt>-metaads-v1` | `sale<yymm>` |
| `mazii-kanji-app-download` | `kanji-xx-inapp-v1` | `kanji` |

Slug cũ **giữ nguyên và vẫn chạy** — đổi tên là làm chết mọi creative/banner/poster đã phát hành và cắt số thành hai mảnh không cộng được (Dev §5.2).

---

## 7. Việc làm được ngay (không cần Dev)

1. ~~Điền `ct` + `pt` cho `meta-sale`~~ · ~~sửa `utm_source`/`utm_campaign`~~ — **đã làm 05/08/2026** (`ct` = `meta-sale`, `pt` = `111487846`, `utm_source` = `meta`, `utm_campaign` = `sale`). Số iOS chỉ có từ lúc điền trở đi; các đợt sale đã chạy không lấy lại được.
2. **Khai UTM cho `mazii-kanji-app-download`**: `utm_source=inapp` · `utm_medium=banner` · `utm_campaign=kanji`.
3. **Đợt sale Meta tới: tạo link mới theo chuẩn** (`sale<yymm>-<mkt>-metaads-v1`) thay vì dùng lại `meta-sale`. Slug cũ không mang thị trường/đợt nên mọi đợt dồn vào một dòng số — vá UTM không chữa được, chỉ link mới mới chữa được.
4. Bảy đề xuất Dev còn lại (ảnh fallback OG, giờ VN trên dashboard, cột `Cài ÷ Chưa cài`, nút clone…) đã nằm trong §6.4 của hướng dẫn Dev — không nhắc lại ở đây.

## 8. Sáu bước tạo một link mới

**Năm thông tin phải có trước khi bắt đầu** (những thứ không suy ra được từ chỗ khác):

| # | Cần biết | Vì sao không suy được | Nếu thiếu |
|---|---|---|---|
| 1 | **Lớp mục tiêu**: install · re-engagement · upsell | Quyết định `ct`/`pt` có điền hay không, hành vi iOS/Android, và cách đọc số sau này (§4.4) | Không đặt được tên, không biết đọc số ở đâu |
| 2 | **Kênh + định danh cụ thể**: mã kênh (§2.3) và tên page / tên KOL / vị trí poster / tên đợt gửi | Định danh là thứ để tìm lại link sau 3 tháng; không có ai suy hộ được | Sổ tra không ra, không tách được nguồn |
| 3 | **Thị trường** | Không đọc được từ tên chiến dịch trên Meta/TikTok (đã verify) | Không tách được số theo thị trường |
| 4 | **Đích — user cần đến đâu** | Lớp B/C phải là route một tính năng cụ thể | Không điền được Deep link URL |
| 5 | **Thuộc chiến dịch nào + có thời hạn hay chạy dài** | Quyết định `utm_campaign` (mức xem tổng) và có `yymm` hay không | Các đợt gộp vào nhau, không so được đợt này với đợt trước |

Nên có thêm (thiếu thì dùng mặc định): **ảnh preview** nếu link sẽ được chia sẻ · **nơi đặt link chính xác** để ghi sổ · **số biến thể** (creative A/B, nhiều vị trí poster).

Không cần cung cấp — sinh ra từ 5 thông tin trên: slug · tên hiển thị · `ct` · `pt` · 3 ô UTM · hai nhóm hành vi · dòng ghi sổ · cột "Đo ở đâu".



1. Xác định campaign token (§2.1) — chiến dịch mới thì chốt token này **một lần**, mọi link sau dùng chung.
2. Ghép slug: `<campaign>-<thị-trường>-<kênh>[-<biến-thể>]-v1`, **đếm ký tự ≤ 30**, tra sổ §6 xem đã dùng chưa.
3. Điền tên hiển thị (§3).
4. Điền hành vi iOS/Android theo mục tiêu, kèm `ct` = slug và `pt` = `111487846` nếu là campaign install iOS.
5. Điền preview `st`/`si`/`sd` — `si` bắt buộc.
6. Điền 3 ô UTM theo bảng §2.3 + §4, rồi ghi một dòng vào sổ §6.

Checklist test trước khi phát hành (5 loại máy + thử card preview trong chat riêng) dùng nguyên §6.2 của hướng dẫn Dev.

---

## 9. Ba chỗ quy ước này khác đề xuất của Dev (§6.1) — và vì sao

| Dev đề xuất | Quy ước này | Lý do |
|---|---|---|
| `<campaign>-<kênh>-<biến thể>` | Thêm **thị trường** | Sản phẩm chạy 5 thị trường; không có mã thị trường thì `Gộp theo Slug` không tách được VN với JP, và không đọc ra được link thuộc thị trường nào (đúng vấn đề của `meta-sale` hiện tại) |
| `utm_campaign = <campaign>` (vd `tet-2026`) | `utm_campaign = <tên><yymm>` (vd `tet2602`) | Dashboard cộng doanh thu lifetime, không có cửa sổ attribution → chiến dịch lặp lại theo năm sẽ gộp vào cùng một dòng nếu tên không mang đợt |
| Version chỉ khi cần (`tet-2026-v1`, `-v2`) | `-v<N>` **bắt buộc từ link đầu** | Slug không tái sử dụng được kể cả sau khi xoá → không có `-v1` thì một lần tạo sai là mất tên đó vĩnh viễn |

Ngoài ra bổ sung hai thứ Dev để mở: **bảng khoá mã kênh ↔ `utm_source`/`utm_medium`** (§2.3, để dashboard không tách vụn nguồn) và **`ct` = slug, ≤ 30 ký tự** (để một khoá dùng chung cho cả dashboard lẫn App Store Connect).
