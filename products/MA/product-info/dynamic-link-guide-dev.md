# Hướng dẫn dùng Dynamic Link (dành cho Marketing)

> Cập nhật: 2026-08-04 · Đối tượng: team Marketing Mazii · Người viết: Dev team
> Phạm vi: tính năng **Dynamic Link** trong Admin Mazii + dashboard **Thống kê Dynamic Link**

---

## 1. Dynamic Link là gì, dùng để làm gì

Dynamic Link là **một link duy nhất** (dạng `https://hub.mazii.net/dynamic-link/<slug>`) mà bạn
đem đi chạy quảng cáo / post social / in QR. Khi user bấm vào, hệ thống tự xử lý theo tình huống:

| Tình huống của user | Hệ thống làm gì |
|---|---|
| **Đã cài app Mazii** (iOS/Android) | Hệ điều hành mở app luôn, app tự vào đúng màn hình bạn khai trong *Deep link URL* |
| **Chưa cài app**, đang dùng điện thoại | Đưa tới App Store / Google Play (hoặc URL bạn tự chỉ định) |
| **Đang dùng máy tính** | Mở *Deep link URL* trên web mazii.net |
| **Bot mạng xã hội** (FB, Zalo, Telegram…) đang quét để hiện preview | Trả về ảnh + tiêu đề + mô tả bạn khai ở mục *Preview* |

Đồng thời mỗi lượt bấm được ghi lại, và nếu user đó sau này **đăng ký + mua Premium** thì đơn hàng
được gắn về đúng link đã mang họ vào → xem được ở dashboard thống kê.

**Vị trí trong Admin:** menu `Dynamic Link` → `Dynamic Link` (danh sách/tạo mới) và
`Thống kê Dynamic Link` (dashboard funnel). Đường dẫn: `/admin/dynamic-link`.

**Quyền cần có:** `read-dynamic-link` (xem danh sách + thống kê), `update-dynamic-link` (tạo/sửa/xoá).
Nếu không thấy menu → nhờ Admin cấp quyền.

---

## 2. Giải thích từng trường trong form tạo link

Form ở `/admin/dynamic-link/create`. Dấu `*` = bắt buộc.

### 2.1. Khối định danh link

| Trường | Bắt buộc | Điền gì | Ràng buộc / lưu ý |
|---|---|---|---|
| **Short URL link** (slug) | ✅ | Phần đuôi của link. VD điền `tet-2026` → link thật là `https://hub.mazii.net/dynamic-link/tet-2026` | Chỉ được dùng **chữ không dấu, số và dấu gạch ngang** (`a-z A-Z 0-9 -`). Không dấu cách, không `_`, không `/`, không tiếng Việt có dấu. Tối đa 255 ký tự. **Không được trùng với slug đã từng tồn tại — kể cả link đã bị xoá** (xem §5.1) |
| **Deep link URL** | ✅ | URL đích thực sự — nơi user cần đến. VD `https://mazii.net/vi/premium` hoặc `https://mazii.net/vi/search/word/javi/こんにちは` | Phải là URL đầy đủ, có `https://`. App đọc URL này để route vào đúng màn hình; máy tính thì mở thẳng URL này |
| **Dynamic link name** | ✅ | Tên gợi nhớ cho nội bộ, VD `Tết 2026 - FB Ads - Video A`. Không hiện ra ngoài cho user | Tối đa 255 ký tự. Đây là tên bạn tìm kiếm trong danh sách |

### 2.2. Hành vi link cho Apple (iOS) *

Chọn 1 trong 2. **Đây là lựa chọn quan trọng nhất của cả form.**

| Lựa chọn | Nghĩa là gì (khi user **chưa** cài app) | Dùng khi nào |
|---|---|---|
| **Mở URL deep link trong trình duyệt** *(mặc định)* | Mở *Deep link URL* trên Safari, có kèm `utm_*` + `click_id` | Campaign muốn đẩy user vào **web** (bán Premium qua web, landing page, blog) |
| **Mở deep link trong ứng dụng Apple của bạn** | Bung ra thêm mục *Nếu ứng dụng chưa được cài đặt, điều hướng đến* | Campaign muốn **tăng lượt cài app** |

Khi chọn "Mở trong ứng dụng", chọn tiếp:

| Lựa chọn con | Nghĩa | Lưu ý |
|---|---|---|
| **App Store page cho ứng dụng của bạn** | Đưa user tới App Store Mazii | Đây là lựa chọn tiêu chuẩn cho campaign cài app |
| **Custom URL** *(cần điền URL)* | Đưa user tới URL bạn tự chỉ định | ⚠️ URL này **không** được gắn `utm_*` và `click_id` → mất tracking. Xem §5.4 |

> ℹ️ Nếu user **đã cài app**, cả 2 lựa chọn trên đều không áp dụng — hệ điều hành mở app luôn,
> không hỏi server. Hai lựa chọn trên chỉ quyết định số phận của **user chưa cài app**.

**Cài đặt nâng cao (tuỳ chọn) — "Thêm thông số chiến dịch App Store":**

| Trường | Điền gì | Vì sao cần |
|---|---|---|
| **Campaign text (ct)** | Mã campaign, VD `tet2026_fb` (tối đa 255 ký tự) | Đây là **cách duy nhất** để đo lượt cài app iOS trong **App Store Connect → App Analytics → Campaigns**. Bắt buộc điền nếu campaign iOS chạy để tăng install — xem §5.5 |
| **Apple provider ID (pt)** | ID provider Apple của Mazii (hỏi dev/Apple account owner) | Đi kèm `ct`, Apple yêu cầu để nhóm campaign |

Chỉ có tác dụng khi lựa chọn là **App Store page** (không áp cho Custom URL, không áp cho web).

### 2.3. Hành vi link cho Android *

Cấu trúc y hệt iOS:

| Lựa chọn | Nghĩa (khi user chưa cài app) |
|---|---|
| **Mở URL deep link trong trình duyệt** *(mặc định)* | Mở *Deep link URL* trên Chrome, kèm `utm_*` + `click_id` |
| **Mở deep link trong ứng dụng Android của bạn** → **Google Play page** | Đưa tới Google Play, **có kèm Install Referrer** mang `utm_*` + `click_id` xuyên qua lượt cài đặt → đo được install và doanh thu về đúng link |
| **Mở deep link trong ứng dụng Android** → **Custom URL hoặc Google Play Instant** | Đưa tới URL tự chỉ định, ⚠️ **không** kèm tracking |

> ✅ Android là nền tảng duy nhất đo được trọn vẹn chuỗi *click → cài → mua* trong dashboard của
> mình, nhờ Google Play Install Referrer. iOS thì không — xem §5.5.

### 2.4. Theo dõi chiến dịch, thẻ xã hội (tuỳ chọn nhưng **nên điền hết**)

**Thẻ meta xã hội** — quyết định link trông như thế nào khi được share lên FB/Zalo/Telegram:

| Trường | Điền gì | Nếu để trống |
|---|---|---|
| **Preview title (st)** | Tiêu đề hiện trên card share, VD `Mazii Premium — Giảm 40% dịp Tết` | Fallback về `"Mazii Dictionary"` |
| **Preview image URL (si)** | URL ảnh thumbnail, tỉ lệ 1.91:1 (khuyến nghị 1200×630px). VD `https://cdn.mazii.net/campaign/tet2026.png` | ⚠️ **Ảnh sẽ bị vỡ** — hệ thống fallback về một URL placeholder không tồn tại. **Luôn phải điền.** Xem §5.6 |
| **Preview description (sd)** | Mô tả 1–2 câu dưới tiêu đề | Fallback về `"Tra từ điển, học tiếng Nhật dễ dàng"` |

**Tham số UTM** — quyết định link được nhóm như thế nào trong dashboard:

| Trường | Điền gì | Ví dụ |
|---|---|---|
| **Campaign source (utm_source)** | Kênh phát link | `facebook`, `zalo`, `tiktok`, `email`, `kol-abc` |
| **Campaign medium (utm_medium)** | Loại hình | `cpc`, `organic-post`, `story`, `qr-offline` |
| **Campaign name (utm_campaign)** | Tên campaign | `tet-2026`, `back-to-school-2026` |

3 giá trị này được gắn vào URL đích **và** lưu vào bản ghi click → dashboard cho phép gộp số liệu
theo `utm_campaign` hoặc `utm_source`. ⚠️ Chúng **cố định theo link**, không thể thêm/đổi bằng cách
nối `?utm_source=...` vào short link — xem §5.3.

**Bỏ qua trang xem trước ứng dụng:** ❌ **Không cần tick — hiện chưa có tác dụng gì** (xem §5.7).

---

## 3. Ba công thức cấu hình mẫu

### Công thức A — Campaign tăng lượt cài app (mục tiêu: install)

```
Slug              : tet2026-install-fb
Deep link URL     : https://mazii.net/vi/premium
Dynamic link name : Tết 2026 - Install - Facebook Ads
iOS behavior      : Mở deep link trong ứng dụng Apple → App Store page
  ⤷ Campaign text (ct)      : tet2026_fb
  ⤷ Apple provider ID (pt)  : <hỏi dev>
Android behavior  : Mở deep link trong ứng dụng Android → Google Play page
Preview           : điền đủ title + image + description
UTM               : source=facebook · medium=cpc · campaign=tet-2026
```

### Công thức B — Campaign đẩy vào web (mục tiêu: bán Premium qua web)

```
Slug              : tet2026-web-zalo
Deep link URL     : https://mazii.net/vi/premium
iOS behavior      : Mở URL deep link trong trình duyệt
Android behavior  : Mở URL deep link trong trình duyệt
UTM               : source=zalo · medium=organic-post · campaign=tet-2026
```
→ User đã cài app vẫn được app mở (OS quyết định), user chưa cài đi vào web và vẫn được gắn
`click_id` → mua trên web vẫn quy về link này.

### Công thức C — QR code offline (poster, standee, tờ rơi)

```
Slug              : hn-event-0815     ← ngắn, dễ đọc, dễ gõ tay
Deep link URL     : https://mazii.net/vi/premium
iOS/Android       : Mở trong ứng dụng → App Store / Google Play page
UTM               : source=offline · medium=qr-poster · campaign=hn-event-0815
```
→ Mỗi vị trí đặt poster nên **một slug riêng** để so sánh hiệu quả từng điểm.

---

## 4. Đọc dashboard Thống kê Dynamic Link

Menu `Dynamic Link` → `Thống kê Dynamic Link`.

**Bộ lọc:** Khoảng ngày (mặc định từ đầu tháng tới hôm nay) · Nguồn (Tất cả / IAP Apple-Google /
Chuyển khoản-Ví) · Nền tảng (Tất cả / iOS / Android / Web) · **Gộp theo** (Slug / UTM Campaign /
UTM Source) · Slug (lọc 1 link cụ thể — phải gõ **chính xác** slug, không tìm gần đúng).

**Ý nghĩa từng cột:**

| Cột | Định nghĩa chính xác | Đọc như thế nào |
|---|---|---|
| **Click** | Tổng lượt bấm link đã ghi nhận (đã loại bot social) | Số lượt tap, không phải số người |
| **Mở store** | Trong số click trên, bao nhiêu lượt được chuyển sang App Store / Google Play | Chỉ số "ý định cài" |
| **Chưa cài** | Lượt click mà hệ điều hành **không** mở app → hub xử lý (chưa cài app / desktop / cấu hình mở browser) | Đây mới là **traffic acquisition thật** |
| **Đã cài** | Lượt click mà OS mở app luôn (app tự báo về) | Đây là **re-engagement** — user cũ quay lại |
| **Cài** | Số user **lần đầu được gắn nhãn** cho link/UTM này | ⚠️ **Không** đồng nghĩa "lượt cài app mới" — xem §5.9 |
| **Đơn** | Số đơn Premium Mazii của những user đã được gắn nhãn cho link này | Tính cả IAP và chuyển khoản/ví |
| **Doanh thu (VND)** | Tổng tiền các đơn trên, ngoại tệ đã quy đổi về VND theo tỉ giá Report | Là doanh thu **lifetime** của user đã gắn nhãn, không có cửa sổ attribution — xem §5.12 |
| **Tỉ lệ cài** | `Cài ÷ Click` | ⚠️ Bị pha loãng vì mẫu số gồm cả cột "Đã cài". Nên tự tính `Cài ÷ Chưa cài` — xem §5.10 |
| **Tỉ lệ mua** | `Đơn ÷ Cài` | Chất lượng user mà link mang về |

**Biểu đồ funnel** hiển thị **top 15** nguồn theo số click. Bảng bên dưới hiển thị đầy đủ.

Cột `Lượt click` ở trang danh sách link là **tổng luỹ kế từ lúc tạo link**, không theo khoảng ngày —
để so sánh theo thời gian thì dùng dashboard.

---

## 5. Rà soát: những điểm cần biết trước khi dùng thật

Đây là kết quả rà soát code thực tế. Đọc kỹ phần này trước khi phát hành link ra ngoài.

### 5.1. Slug là vĩnh viễn — không tái sử dụng được, kể cả sau khi xoá
Hệ thống chặn slug trùng **kể cả với link đã bị xoá**. Đã dùng `tet-2026` rồi thì mãi mãi không tạo
lại được slug đó. → Đặt tên có version ngay từ đầu: `tet-2026-v1`, `tet-2026-v2`.

### 5.2. Sửa slug của link đã phát hành = phá link đang chạy
Link cũ (đã in poster, đã set trong Ads) sẽ trả **404**. Ngoài ra thống kê gộp theo slug nên số liệu
bị chia làm hai mảnh. → **Slug là bất biến sau khi publish.** Cần đổi đích thì sửa *Deep link URL*,
đừng sửa slug.

### 5.3. Không thể thêm UTM động vào short link
Nối `?utm_source=facebook` vào `hub.mazii.net/dynamic-link/tet-2026` **không có tác dụng** — hệ thống
bỏ qua toàn bộ query string của short link và chỉ dùng UTM đã lưu trong DB.
→ **Mỗi kênh / mỗi biến thể quảng cáo cần một Dynamic Link riêng.** Đây là điểm khác biệt lớn nhất so
với thói quen dùng link UTM thông thường.

### 5.4. Chọn "Custom URL" là mất tracking
Khi user chưa cài app và bạn chọn Custom URL, hệ thống chuyển thẳng tới URL đó, **không** gắn `utm_*`
cũng **không** gắn `click_id`. Hệ quả: lượt đó có Click nhưng không bao giờ thành Cài/Đơn trong
dashboard. → Chỉ dùng Custom URL khi thực sự cần (VD landing page riêng của đối tác), và **tự tay
nhúng sẵn `?utm_source=...&utm_medium=...` vào URL đó**.

### 5.5. iOS: lượt cài từ user chưa cài app KHÔNG vào dashboard
Google Play có Install Referrer mang `click_id` xuyên qua lượt cài; **Apple không có cơ chế tương
đương** trong hệ thống hiện tại. Nghĩa là: user iOS chưa cài app → bấm link → vào App Store → cài →
mở app lần đầu **sẽ không được gắn nhãn**. Họ chỉ được gắn nhãn nếu **bấm lại link đó lần nữa** sau
khi đã cài.
→ Hệ quả cho MKT:
- Cột **Cài** và **Đơn** khi lọc `Nền tảng = iOS` sẽ **thấp hơn thực tế đáng kể**. Đừng so trực tiếp
  hiệu quả iOS vs Android bằng con số này.
- Với campaign iOS, **bắt buộc điền Campaign text (ct) + Provider ID (pt)** rồi đọc lượt cài ở
  **App Store Connect → App Analytics → Campaigns**. Đây là nguồn số liệu install iOS duy nhất.

### 5.6. Để trống Preview image URL → card share bị vỡ ảnh
Khi thiếu ảnh, hệ thống fallback về một URL placeholder không tồn tại → FB/Zalo hiện ô ảnh trống.
→ **Luôn điền Preview image URL** cho mọi link dự định đem đi share. (Đã báo dev để sửa giá trị
fallback thành ảnh Mazii mặc định.)

### 5.7. Checkbox "Bỏ qua trang xem trước ứng dụng" hiện chưa có tác dụng
Giá trị được lưu nhưng hệ thống xử lý link không đọc tới. Tick hay không tick, hành vi giống nhau.
→ Bỏ qua checkbox này.

### 5.8. Một số trường của Firebase Dynamic Links đã bị ẩn — không phải thiếu sót
Affiliate token (at), Media type (mt), Custom URL scheme, "Mở custom URL cho phiên bản thấp hơn" đã
được **chủ động ẩn** vì Apple đã đóng chương trình Affiliate và/hoặc hệ thống không dùng tới. Nếu bạn
đọc tài liệu Firebase và không thấy các trường này trong form Mazii → đúng như thiết kế.

### 5.9. Cột "Cài" thực chất là "user được gắn nhãn lần đầu"
Bản ghi gắn nhãn là **first-touch, một user chỉ có đúng một nhãn suốt đời**:
- User **cũ** (đã cài app từ lâu, chưa từng qua Dynamic Link nào) bấm link của bạn → vẫn được tính
  vào cột **Cài**. Nên con số này = "user mới được nhận diện", không phải "lượt cài app mới".
- User đã được gắn cho link A thì sau này bấm link B **không bao giờ** chuyển sang B. Các link không
  "ăn tranh" số liệu của nhau, nhưng cũng nghĩa là link chạy sau bị bất lợi với tập user đã gắn nhãn.
→ Để đo lượt cài app **mới** đúng nghĩa, đối chiếu thêm Google Play Console / App Store Connect.

### 5.10. "Tỉ lệ cài" trên dashboard thấp hơn thực tế
Công thức là `Cài ÷ Click`, mà `Click` bao gồm cả cột **Đã cài** (user cũ mở app). Với link chạy
re-engagement, mẫu số phồng lên và tỉ lệ trông rất tệ dù campaign vẫn tốt.
→ Khi báo cáo, tự tính lại: **`Cài ÷ Chưa cài`**. Hai số này có sẵn trong bảng chi tiết.

### 5.11. Khoảng ngày trên dashboard theo giờ UTC, không phải giờ Việt Nam
"Ngày 04/08" trên dashboard = **07:00 ngày 04/08 đến 07:00 ngày 05/08 giờ VN**.
→ Đừng đối chiếu 1:1 với báo cáo FB Ads / Google Ads theo ngày; lệch 7 tiếng ở hai đầu. Khi so sánh,
dùng khoảng ≥ 7 ngày để sai số biên không ảnh hưởng kết luận.

### 5.12. Doanh thu không có cửa sổ attribution
User được gắn nhãn cho link tháng 1, mua Premium tháng 8 → đơn tháng 8 **vẫn** quy về link tháng 1
(và hiện trong khoảng ngày tháng 8). Đây là attribution **lifetime**, không phải 7-day/30-day như
FB/Google.
→ Không cộng doanh thu dashboard này với doanh thu báo cáo bởi Ads platform — sẽ đếm trùng.

### 5.13. Doanh thu chỉ tính Premium Mazii
Sản phẩm của các app khác trong hệ sinh thái (Todai, Migii, HeyJapan…) không nằm trong dashboard này.

### 5.14. Xoá link là ngắt link ngay lập tức
Xoá xong, link trả **404** cho mọi user. Số liệu lịch sử vẫn còn trong dashboard.
→ **Không xoá link đang chạy quảng cáo.** Campaign kết thúc thì hãy đổi *Deep link URL* trỏ về trang
chủ thay vì xoá — user quét lại QR trên poster cũ vẫn vào được app.

### 5.15. Danh sách link chỉ hiện slug, chưa có nút copy link đầy đủ
Cột "URL" hiện `tet-2026`, không phải link đầy đủ. Bạn phải tự ghép:
`https://hub.mazii.net/dynamic-link/` + slug. (Đã đề xuất dev thêm nút copy.)

### 5.16. Bot mạng xã hội không được đếm click
Lượt quét preview của FB/Zalo bot không vào cột Click (đúng — tránh làm phồng số). Nên đừng mong
dashboard cho biết "bao nhiêu người đã thấy card share".

### 5.17. Web: `click_id` sống 90 ngày trong cookie, và chỉ ghi nhận khi user đăng nhập
User vào web qua link nhưng không login → chưa có nhãn nào được ghi. Họ login trong vòng 90 ngày sau
đó (cùng trình duyệt, không xoá cookie) thì vẫn được quy về đúng link. Xoá cookie / đổi máy → mất.

---

## 6. Next step cho Marketing

### 6.1. Chốt quy ước đặt tên (làm một lần, dùng mãi)

Vì mỗi kênh cần một link riêng (§5.3) và slug không sửa được (§5.1, §5.2), quy ước đặt tên là việc
**phải làm trước** khi tạo link thật. Đề xuất:

```
Slug            : <campaign>-<kênh>-<biến thể>       vd: tet2026-fb-videoA
utm_campaign    : <campaign>                          vd: tet-2026        ← giống nhau cho cả campaign
utm_source      : <kênh>                              vd: facebook
utm_medium      : <loại hình>                         vd: cpc
Link name       : <Campaign> - <Kênh> - <Biến thể>    vd: Tết 2026 - Facebook - Video A
```

Nguyên tắc: **`utm_campaign` giống nhau cho mọi link trong cùng campaign** → dashboard chọn
`Gộp theo = UTM Campaign` sẽ cho tổng toàn campaign; chọn `Gộp theo = Slug` sẽ cho chi tiết từng
biến thể. Đặt sai chỗ này là mất khả năng xem tổng.

Việc cần làm: lập một **Google Sheet quản lý link** với các cột `Slug | Link đầy đủ | Link name |
utm_campaign | utm_source | utm_medium | Deep link URL | Ngày publish | Nơi đặt link | Người tạo`.
Admin không có chỗ ghi chú nên sheet này là nguồn tra cứu duy nhất.

### 6.2. Checklist trước khi publish một link

- [ ] Slug đúng quy ước, chỉ chữ-số-gạch ngang, **đã kiểm tra chưa từng dùng**
- [ ] Deep link URL mở thử trên browser thấy đúng trang
- [ ] iOS behavior + Android behavior đã chọn **đúng mục tiêu** campaign (install → store / web → browser). Nhớ mặc định là "mở trong trình duyệt"
- [ ] Nếu là campaign install iOS: đã điền **Campaign text (ct)** + **Provider ID (pt)**
- [ ] **Preview image URL đã điền** (nếu không, ảnh share sẽ vỡ) + title + description
- [ ] UTM đã điền đủ 3 trường, `utm_campaign` trùng với các link cùng campaign
- [ ] Đã test thật link trên: 1 máy iOS có app, 1 máy iOS không app, 1 máy Android có app, 1 máy Android không app, 1 máy tính
- [ ] Đã paste link vào một chat Zalo/Messenger **riêng tư** để kiểm tra card preview
- [ ] Đã ghi vào Google Sheet quản lý link

### 6.3. Quy trình đọc số hàng tuần

1. Dashboard → chọn khoảng ngày → `Gộp theo = UTM Campaign` để xem tổng từng campaign.
2. Campaign nào tốt thì `Gộp theo = Slug` để biết biến thể/kênh nào đang kéo.
3. Với mỗi dòng, tính lại **`Cài ÷ Chưa cài`** thay vì đọc cột "Tỉ lệ cài" (§5.10).
4. Lọc `Nền tảng = Android` để có số liệu funnel đáng tin nhất; iOS thì đọc song song App Store
   Connect → Campaigns (§5.5).
5. Nhớ số dashboard là attribution lifetime, đừng cộng với số của Ads platform (§5.12).

### 6.4. Việc cần yêu cầu Dev (nếu muốn dùng hiệu quả hơn)

Xếp theo mức độ ảnh hưởng tới công việc MKT:

| # | Đề xuất | Vì sao cần | Ưu tiên |
|---|---|---|---|
| 1 | Sửa ảnh fallback OG về ảnh Mazii thật | Hiện là URL placeholder → mọi link quên điền ảnh đều vỡ card share (§5.6) | Cao |
| 2 | Thêm nút **Copy link đầy đủ** + hiển thị link full trong danh sách | Đang phải tự ghép tay, dễ sai (§5.15) | Cao |
| 3 | Đổi khoảng ngày dashboard sang **giờ Việt Nam** | Số hiện lệch 7 tiếng so với FB/Google Ads (§5.11) | Cao |
| 4 | Thêm cột tỉ lệ **`Cài ÷ Chưa cài`** vào bảng thống kê | Chỉ số đúng đang phải tính tay mỗi lần báo cáo (§5.10) | Trung bình |
| 5 | Nút **nhân bản link** (clone) | Mỗi kênh một link → tạo 10 link cho một campaign đang phải điền lại toàn bộ form 10 lần (§5.3) | Trung bình |
| 6 | Xuất CSV bảng thống kê | Để ghép vào báo cáo tổng | Trung bình |
| 7 | Thêm trường **ghi chú** + trạng thái bật/tắt link | Thay cho việc xoá (§5.14) và cho Google Sheet ngoài | Trung bình |
| 8 | Ẩn checkbox "Bỏ qua trang xem trước ứng dụng" | Đang gây hiểu nhầm vì không có tác dụng (§5.7) | Thấp |
| 9 | Xem xét giải pháp đo install iOS (deferred deep link / Apple Ads Attribution) | Đang là điểm mù lớn nhất của cả hệ thống (§5.5) | Cần bàn riêng |

### 6.5. Cần bàn với Dev + BA trước khi scale

- **Đo install iOS**: hiện chỉ đo được qua App Store Connect, không nối được vào funnel doanh thu.
  Nếu MKT sắp đổ ngân sách lớn vào iOS, cần bàn giải pháp trước.
- **Cửa sổ attribution**: có nên giới hạn (VD 30 ngày) để số liệu so được với FB/Google, hay giữ
  lifetime? Đây là quyết định business, không phải kỹ thuật.
- **Định nghĩa "Install"**: có cần tách riêng "user mới hoàn toàn" vs "user cũ được gắn nhãn"? Nếu
  MKT tính KPI theo lượt cài mới thì cần dev bổ sung.

---

## 7. Liên hệ

Vướng ở bước nào (không thấy menu, slug bị chặn, số liệu trông lạ) → ping Dev team kèm: slug của
link, khoảng ngày đang xem, và ảnh chụp màn hình.
