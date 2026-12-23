# Nối Panji vào Meta và TikTok — hướng dẫn dựng app để chạy ads install

> **Loại:** Product Info — hướng dẫn vận hành
> **Sản phẩm:** Panji (mã `PA`)
> **Cập nhật:** 05/09/2026 | **Nguồn:** đọc trực tiếp tài khoản quảng cáo Meta + TikTok của eUp và hai gian hàng ứng dụng
> **Yêu cầu bởi:** Leader MKT — LuongTD

Những gì phải dựng trước khi bật được chiến dịch install đầu tiên, và ai làm phần nào.

---

## Điểm xuất phát — đo lúc bắt đầu (04/09/2026)

| Sàn | Kết quả đo |
|---|---|
| Meta | 36 ứng dụng đang quảng cáo được trên `act_275799364` — **không có Panji/Bamii** |
| TikTok | 58 ứng dụng đã đăng ký trên advertiser eUp0818 — **không có Panji/Bamii** |

Tài khoản quảng cáo hai bên đều sẵn sàng. Thiếu duy nhất là bản thân ứng dụng.

> Đây là ảnh chụp lúc bắt đầu, giữ lại để đối chiếu. Tiến độ hiện tại xem bảng ngay dưới.

---

## Panji đang có gì

| Hạng mục | Giá trị | Ghi chú |
|---|---|---|
| iOS — App Store ID | `6793432787` | "Panji - Japanese & Chinese", bản 2.10.7, nhà Apple thứ hai của eUp (listing hiển thị tên "Linh Nguyen"), chưa có đánh giá nào |
| Android — Google Play | `com.eup.bamii` | "Bamii — Dịch & Học", đang sống trên Play, nhà phát hành "Language Skills Studio" |
| Bundle / Package | `com.eup.bamii` | Cả hai nền tảng dùng chung một định danh |
| Thị trường đã khai | VN · US · JP · TW | Bốn gian hàng iOS đã kiểm là có mặt |

---

## Trạng thái hiện tại

*Kiểm lại 05/09/2026.*

| Sàn | Tài khoản | App đã đăng ký | SDK trong app | Đo lường iOS |
|---|---|---|---|---|
| Meta | ✅ Sẵn sàng — `act_275799364` · VND · đang hoạt động | ✅ Xong — app `Panji`, ID `1511189981037817`, đủ cả hai đường dẫn store | ✅ **Đang bắn sự kiện thật** — Meta ghi nhận 4 loại sự kiện, có cả sự kiện riêng của app | ⏳ Chưa đọc được bằng công cụ — nhìn Events Manager |
| TikTok | ✅ Sẵn sàng — eUp0818 · `6997597981692133377` | ✅ Xong — Android `7681519623157645320`, iOS `7681527939049062420`, cả hai dùng TikTok Business SDK | ✅ Bản 2.10.7 đã lên cả hai store | ❌ **iOS vẫn NOT_ALLOWED** — xem bẫy số 2 |

**Bản app đang bán:** iOS `2.10.7` (phát hành 05/09/2026) · Android `2.10.7` (cập nhật 04/09/2026). Gian hàng iOS Việt Nam còn hiện `2.10.5` do bộ nhớ đệm của Apple, tự cập nhật sau vài giờ.

**Còn hai việc chặn:** SKAN iOS bên TikTok (bẫy 2) và trang chính sách bảo mật (bẫy 4).

---

## Meta — bảy bước

Bước sau phụ thuộc bước trước, không đảo thứ tự được.

### 1. Tạo ứng dụng trên Meta for Developers — *Marketing*

developers.facebook.com → My Apps → Create App → chọn loại **Business**. Đặt tên **Panji**.

Bước này chỉ sinh ra một vỏ app rỗng, chưa ai thấy gì.

### 2. Khai hai nền tảng — *Dev*

Trong app vừa tạo: Settings → Basic → Add Platform, thêm cả iOS và Android.

**Khối iOS**

| Trường | Giá trị |
|---|---|
| Bundle ID | `com.eup.bamii` |
| iPhone Store ID | `6793432787` |
| iPad Store ID | `6793432787` — cùng một mã, vì Panji là app universal (đã kiểm: 5 ảnh chụp iPad, hỗ trợ 80 dòng máy iPad) |
| URL Scheme Suffix | Để trống — chỉ dùng khi nhiều app Meta chung một Bundle ID |
| Shared secret | Mã bí mật dùng chung của app, lấy trên App Store Connect — xem ghi chú bên dưới |
| Log in-app events automatically | Bật — Meta tự ghi nhận mua hàng, gói thuê bao, dùng thử |

**Shared secret lấy ở đâu:** bấm thẳng vào https://appstoreconnect.apple.com/apps/6793432787/distribution/info → kéo tới khối **App-Specific Shared Secret** → **Manage** → tạo hoặc xem. Nếu link mở ra báo không tìm thấy app, đổi tài khoản ở góc trên bên phải sang **nhà Apple thứ hai** (nhà đang bán Panji) rồi mở lại.

Đường đi bằng tay nếu cần: App Store Connect → **Apps** → chọn Panji → cột trái mục **General** → **App Information** → khối **App-Specific Shared Secret** → **Manage**.

Đây là ô duy nhất trong khối iOS không lấy được bằng công cụ — Apple chỉ cho xem trên giao diện, và cần quyền **Account Holder hoặc Admin** của tài khoản đó. Mã trả về là chuỗi 32 ký tự hex; tạo lại được nhưng không xoá được, và khi đổi mã thì Apple để tối đa 24 giờ chuyển tiếp.

> Đừng nhầm với **Primary Shared Secret** (Users and Access → Integrations → Keys → Shared Secret) — đó là mã dùng chung cho mọi app của cả nhà. Meta hỏi mã riêng của Panji.

**Mã này cho phép làm gì:** đúng một việc — đưa kèm một biên nhận mua hàng lấy từ máy người dùng để hỏi Apple xem biên nhận đó thật hay giả, và gói thuê bao trong đó còn hạn hay đã huỷ. Apple ghi rõ ngay trên hộp thoại: mã chỉ áp cho **gói thuê bao tự động gia hạn của riêng app này**.

Nó **không** đăng nhập được App Store Connect, **không** xem được doanh thu hay báo cáo bán hàng, **không** đổi được giá, **không** tạo hay sửa gói, **không** hoàn tiền được, và **không** đụng được app nào khác. Không có biên nhận từ máy người dùng thì cầm mã cũng không làm được gì. Đây là mã riêng của Panji nên kể cả lộ cũng không ảnh hưởng 20 app còn lại của nhà đó; tạo lại lúc nào cũng được.

**Không điền thì mất gì:** lượt cài, lượt mở app và các sự kiện khác vẫn ghi bình thường, chiến dịch tối ưu theo lượt cài chạy không ảnh hưởng. Chỉ mất phần Meta tự ghi nhận mua gói, gia hạn và dùng thử — tức là sau này không chạy được chiến dịch tối ưu theo doanh thu. Vì bấm **Generate** chỉ mất một cú nhấp và phạm vi hẹp như trên, nên lấy luôn cho xong thay vì để nợ.

**Khối Android**

| Trường | Giá trị |
|---|---|
| Package Names | `com.eup.bamii` |
| Class name | `com.eup.bamii.MainActivity` — dev xác nhận 04/09/2026 |
| Key Hash | base64 của SHA-1 chứng chỉ ký app — cách lấy ở [phụ lục bên dưới](#phụ-lục--lấy-key-hash-cho-meta) |
| Install Referrer Decryption Key | Để trống — ô tuỳ chọn, chỉ dùng khi có đơn vị đo lường bên thứ ba |

**Class name lấy ở đâu:** trong `AndroidManifest.xml`, tìm activity có `<intent-filter>` chứa `android.intent.action.MAIN` và `android.intent.category.LAUNCHER`; lấy trọn giá trị `android:name` của activity đó (nếu bắt đầu bằng dấu chấm thì ghép package vào trước). Dev cũng lấy được trong vài giây bằng một trong hai lệnh:

```bash
# máy đang cắm điện thoại đã cài app
adb shell cmd package resolve-activity --brief com.eup.bamii

# hoặc đọc thẳng từ file APK bản release
aapt dump badging app-release.apk | grep launchable-activity
```

Điền sai thì Meta vẫn lưu và quảng cáo vẫn chạy, nhưng người đã cài app bấm vào quảng cáo sẽ không mở được app — hỏng phần deep link, không có thông báo lỗi nào.

### 3. Đưa app về Business và gán vào tài khoản quảng cáo — *Marketing*

Settings → Basic → Business Account → chọn **Công ty Cổ phần Công nghệ eUp**. Sau đó vào Business Settings → Accounts → Apps → Add → gán quyền cho tài khoản quảng cáo.

| Trường | Giá trị |
|---|---|
| Business Manager | `145165456092904` |
| Ad account | `act_275799364` |

### 4. Nhúng Meta SDK và bật App Events — *Dev*

Thiếu bước này thì chiến dịch vẫn chạy được, nhưng Meta không nhận được tín hiệu cài đặt nào để tối ưu — tiền tiêu ra mà máy học không có gì để học.

Tối thiểu là event cài đặt; thêm event mua hàng nếu sau này muốn chuyển sang tối ưu doanh thu.

### 5. Bật SKAdNetwork cho iOS — *Dev + Marketing*

Events Manager → app Panji → iOS → cấu hình SKAdNetwork và khai lược đồ chuyển đổi. Dev thêm mã Meta vào `SKAdNetworkItems` trong `Info.plist`.

Bỏ qua bước này thì gần như toàn bộ lượt cài từ iOS không quy được về quảng cáo.

### 6. Chuyển app sang chế độ Live — *Marketing*

**Bắt buộc, không phải tuỳ chọn.** Meta quy định từ 23/10/2019 rằng mọi app dùng thật đều phải ở Live Mode. Ở chế độ Development, tính năng và dữ liệu của app **chỉ hoạt động với người có vai trò trong app** (quản trị viên, lập trình viên, người thử nghiệm) — nghĩa là sự kiện cài đặt từ người dùng thật không về tới Meta. Quảng cáo vẫn tiêu tiền, mà máy học không nhận được tín hiệu nào.

Công tắc nằm ở thanh trên cùng của trang app trên Meta for Developers. Trạng thái này **không đọc được bằng công cụ** — Meta không mở ra API, phải nhìn bằng mắt.

Để bật Live cần: **URL chính sách bảo mật đang hoạt động** và chọn danh mục app. **Không cần App Review** — App Review chỉ bắt buộc với app xin quyền đọc dữ liệu người dùng (đăng nhập Facebook, lấy thông tin trang cá nhân). Panji chỉ dùng App Events để đo quảng cáo nên không thuộc diện đó.

### 7. Nghiệm thu rồi mới mở chiến dịch — *Marketing*

Panji phải xuất hiện trong danh sách ứng dụng quảng cáo được của `act_275799364`. Báo Claude một tiếng là kiểm hộ bằng một lệnh, không phải mò trong giao diện.

Đạt rồi mới tạo chiến dịch mục tiêu App Promotion.

---

## TikTok — năm bước

### 1. Đăng ký app, làm hai bản — *Marketing*

TikTok Ads Manager (advertiser **eUp0818**) → tab **Tools** → **Events Manager** → **Connect data source** ở góc trên bên trái → chọn **App** → chọn **TikTok SDK** → điền thông tin app → Create.

TikTok không gộp hai nền tảng vào một mục: phải tạo **một bản ANDROID và một bản IOS** riêng, đúng như 58 app hiện có của team.

> **Cẩn thận vào nhầm chỗ.** Có một màn hình khác cũng tên "Create New App", nằm ở **TikTok for Business Developer Portal** (business-api.tiktok.com/portal) — hỏi mô tả app, "Advertiser redirect URL" và "Scope of permission" với danh sách API. Đó là nơi tạo ứng dụng lập trình để đọc số liệu qua API, **không liên quan gì tới quảng cáo cài đặt**. Team đã có sẵn một cái rồi, tạo thêm chỉ sinh ra khoá thừa. Thấy ô "Advertiser redirect URL" là biết đang sai chỗ — thoát ra.

| Trường | Giá trị |
|---|---|
| Advertiser | `6997597981692133377` |
| URL Android | `https://play.google.com/store/apps/details?id=com.eup.bamii` |
| URL iOS | trang App Store của app `6793432787` |

### 2. Chọn cách đo: TikTok Business SDK — *Marketing*

Team không dùng đơn vị đo lường bên thứ ba nào. App gần nhất — HeyWrite, đăng ký 07/08/2026 — dùng **TikTok Business SDK** (partner ID 44), tự quy kết bật, tiếp thị lại bật.

Panji đi theo đúng cấu hình đó cho khỏi lệch.

**Đừng nhầm với "App Events API"** — TikTok bày hai lựa chọn cạnh nhau nhưng chúng làm hai việc khác nhau, không thay thế nhau được:

| | App Events SDK | App Events API |
|---|---|---|
| Mã chạy ở đâu | Trong app, trên máy người dùng | Trên máy chủ của mình |
| Đo được lượt cài? | **Có** — đây là thứ duy nhất đo được | Không |
| Đo được gì | Cài đặt, mở app, hành vi trong app | Sự kiện phía máy chủ: đơn đã xác nhận, hoàn tiền, gia hạn gói |
| Cần gì thêm | Không — dev đã nhúng xong | Backend + một đợt tích hợp riêng |

Chạy quảng cáo cài đặt thì **bắt buộc phải có SDK**. API là lớp bổ sung cho về sau, khi muốn đo doanh thu chắc chắn hơn — TikTok khuyến nghị dùng cả hai, nhưng theo thứ tự SDK trước.

### 3. Nhúng TikTok Business SDK — *Dev*

Vào cả hai bản. Bắn event cài đặt và các event chính của app.

### 4. Bật SKAdNetwork cho iOS ngay lúc đăng ký — *Dev + Marketing*

Đây là chỗ dễ lỡ nhất — xem bẫy số 2.

### 5. Nghiệm thu — *Marketing*

Hai bản app phải hiện trong danh sách app của advertiser, đúng nền tảng, đúng URL store. Kiểm xong mới mở chiến dịch App Promotion.

**Về nhãn "Pending Verification":** TikTok không duyệt tay và không có thời gian chờ cố định. Nhãn tự lật sang **Verified** ngay khi TikTok nhận được sự kiện SDK **thật** đầu tiên từ app — sự kiện ở chế độ thử nghiệm (debug) không tính. Chừng nào chưa lật, tab Event Activity vẫn trống và chỉ Test Events chạy.

Cách lật nhanh nhất: tự tải bản mới từ store về máy mình, mở app dùng vài phút, đừng ngồi chờ người dùng. Nếu quá một hai ngày mà vẫn Pending trong khi app đã có người tải, khả năng cao dev còn để cờ debug bật trong bản phát hành — nhờ kiểm lại chỗ đó trước khi nghĩ tới lỗi phía TikTok.

---

## Gộp lại — việc của Dev

Một lần bàn giao, đừng chia hai lượt: cả Meta và TikTok đều cần bản build mới, nên gộp vào cùng một lần phát hành.

- [ ] Nhúng Meta SDK vào bản iOS và bản Android — cần **hai chuỗi**: App ID `1511189981037817` và **Client Token** (xem bên dưới)
- [ ] Nhúng TikTok Business SDK vào bản iOS và bản Android
- [ ] Thêm cả mã Meta và mã TikTok vào `SKAdNetworkItems` trong `Info.plist` của bản iOS
- [ ] Cung cấp Key Hash để khai nền tảng Android bên Meta — lấy theo [phụ lục](#phụ-lục--lấy-key-hash-cho-meta), **phải là key hash của App signing key trên Play Console**, không phải upload key
- [ ] Bắn event cài đặt; thêm event mua hàng nếu muốn tối ưu theo doanh thu về sau
- [ ] Phát hành bản mới lên cả hai store — **quảng cáo chỉ đo được từ bản có SDK trở đi**, người đã cài trước đó không quy về được

---

## Năm cái bẫy

### 1. Hai store lệch tên và lệch nhà

iOS bán dưới tên **"Panji - Japanese & Chinese"** ở nhà Apple thứ hai; Android bán dưới tên **"Bamii — Dịch & Học"** ở nhà phát hành "Language Skills Studio".

Khi khai app bên Meta và TikTok phải dán đúng đường dẫn của từng store — lấy một URL dùng cho cả hai là hỏng đo lường ngay từ đầu.

### 2. SKAdNetwork trên iOS — ĐANG THIẾU

**Kiểm 05/09/2026: bản iOS của Panji trên TikTok vẫn đang `NOT_ALLOWED`.** Bản Android thì đã `ALLOWED`. Nghĩa là chiến dịch iOS dạng SKAN chưa mở được, và phần lớn lượt cài iOS từ TikTok sẽ không quy được về quảng cáo.

Đây không phải mặc định của nền tảng mà là bước bị sót. Bằng chứng: trong 28 app iOS của advertiser eUp0818, **23 cái đang `ALLOWED`**, chỉ 5 cái `NOT_ALLOWED` — và Panji nằm trong nhóm 5 đó:

| App iOS chưa bật SKAN | Đăng ký lúc |
|---|---|
| Panji - Japanese & Chinese | 04/09/2026 |
| HeyWrite: Master Handwriting | 07/08/2026 |
| ISTQB PSM IIBA Prep - Ezami | 17/03/2026 |
| JAEMY Learn Korean & Translate | 23/08/2022 |
| Study Kanji N5 - N1: Janki | 14/01/2022 |

Hai app mới nhất trong bảng — HeyWrite và Panji — cùng sót một bước, nên nhiều khả năng đây là lỗ hổng trong quy trình đăng ký chứ không phải sự cố riêng lẻ. Vào lại phần cài đặt app iOS bên TikTok Events Manager bật SKAN; giao diện không cho bật thì hỏi thẳng đại diện TikTok.

### 3. Tên chiến dịch phải chứa "panji" hoặc "bamii"

Bộ máy phân tích của team gom chi phí về từng sản phẩm bằng chuỗi ký tự nằm trong **tên chiến dịch** (`campaign_name_substrings` trong `config/projects.json`).

Panji hiện chưa khai chuỗi nào, nên một chiến dịch đặt tên kiểu "PJ_VN_Install" sẽ rơi vào nhóm "không rõ" và biến mất khỏi CPI.

Chốt quy ước đặt tên trước khi bật chiến dịch đầu tiên, rồi khai vào `config/projects.json` và `config/paid_ads_engines.json` — mất một lệnh.

### 4. Trang chính sách bảo mật của Panji vẫn hỏng

`https://bamii.app/privacy` — đường dẫn khai trong chính hồ sơ phát hành của Panji (`Raw Data/docs/release/STORE_LISTING.md`) — **vẫn chưa mở được**, và kiểu hỏng đã đổi giữa hai lần đo:

| Đo lúc | Triệu chứng |
|---|---|
| 04/09/2026 | Lỗi 503 ở mọi lối vào — máy chủ không trả nội dung |
| 05/09/2026 | Máy chủ có trả lời, nhưng **chứng chỉ bảo mật không khớp tên miền** `bamii.app` — trình duyệt chặn kèm cảnh báo đỏ |

Có người đang sửa dở. Dù kiểu nào thì kết quả vẫn như nhau: **không bật được chế độ Live cho app Meta**, vì Meta đòi URL này mở được sạch sẽ. Xa hơn, Apple và Google cũng đòi trang chính sách bảo mật hoạt động — để lâu là rủi ro cho cả hai gian hàng.

**Đừng mượn tạm** `https://heywrite.euplabs.net/privacy` — trang đó đang sống nhưng là chính sách của app khác, khai vào là sai về mặt pháp lý. (Cùng gốc rễ: hồ sơ App Store của Panji hiện vẫn để website nhà phát triển trỏ về `heywrite.euplabs.net`, dấu vết còn lại từ lúc dựng Panji trên mã nguồn HeyWrite.)

### 5. Chưa có nền doanh thu để đối chiếu

Panji là sản phẩm duy nhất trong danh mục chưa nối nguồn doanh thu nào — `products/PA/Raw Data/Business Metrics/` hiện không tồn tại.

Chạy ads xong sẽ có chi phí và lượt cài, nhưng chưa có doanh thu để tính ROAS. Nếu mục tiêu chỉ là đo lượt cài thì không sao; nếu muốn đo hiệu quả đồng tiền thì phải nối Play Console và nguồn doanh thu song song, đừng để sau.

---

## Việc khai vào repo

| Khi nào | Khai gì | Ở đâu |
|---|---|---|
| Trước khi bật chiến dịch đầu tiên | `campaign_name_substrings` cho `PA` | `config/projects.json` |
| Trước khi bật chiến dịch đầu tiên | Khối `PA` — đơn vị tiền + ngưỡng chi phí | `config/paid_ads_engines.json` |
| **Chưa làm bây giờ** | `play_package: com.eup.bamii` | `config/projects.json` |

Mã gói Android chưa khai là có chủ đích: kho báo cáo Play của nhà phát hành "Language Skills Studio" chưa nối, khai sớm sẽ khiến bản đồ năng lực báo "đã khai, chưa có dữ liệu" như thể chỉ còn thiếu một lượt kéo.

---

## Phụ lục — lấy Facebook Client Token cho dev

Từ phiên bản 9.0 trở đi, SDK Facebook đòi **hai** chuỗi mới khởi động được: App ID và Client Token. Thiếu Client Token thì SDK nằm im, không gửi được lượt cài nào — đây là lý do dev hỏi xin.

**Lấy ở đâu:** https://developers.facebook.com/apps/1511189981037817/settings/advanced/ → kéo tới khối **Security** → dòng **Client token** → bấm hiện rồi sao chép.

Đường đi bằng tay: Meta for Developers → app **Panji** → **App settings** ở cột trái → **Advanced** → khối **Security** → **Client token**.

**Gửi cho dev cả hai chuỗi:**

| Tên | Giá trị |
|---|---|
| App ID | `1511189981037817` |
| Client Token | lấy theo đường trên |

Dev cắm vào: bản Android khai `facebook_client_token` trong `strings.xml`, bản iOS khai `FacebookClientToken` trong `Info.plist`.

**Mức nhạy cảm:** thấp. Chuỗi này được nhúng thẳng vào file cài đặt của app nên ai giải nén app cũng đọc được; nó không đăng nhập được tài khoản, không đọc được dữ liệu người dùng, không quản trị được app. Gửi qua chat nội bộ bình thường.

> **Tuyệt đối không đưa App Secret.** Nếu dev hỏi thêm "App Secret" cho bản mobile thì đó là hỏi nhầm — chuỗi đó chỉ dùng ở máy chủ, nhúng vào app là lộ toàn quyền quản trị app.

---

## Phụ lục — lấy Key Hash cho Meta

Meta không nhận dấu vân tay SHA-1 dạng hex mà Google Play hiển thị. Nó đòi **chuỗi base64 dài 28 ký tự kết thúc bằng dấu `=`**, ví dụ `Xo8WBi6jzSxKDVR4drqm84yr9iU=`. Phải tự đổi.

### Lấy key nào mới đúng

Đây là chỗ sai phổ biến nhất. Nếu app bật Play App Signing — hầu hết app phát hành mấy năm gần đây đều bật — thì **Google ký lại** bản mà người dùng tải về, bằng một khoá khác với khoá dev dùng để tải bản lên.

| Khoá | Ai giữ | Dùng cho Meta? |
|---|---|---|
| Upload key | Dev giữ file keystore | ❌ Không — đây là khoá sai, khai vào là hỏng |
| **App signing key** | Google giữ, xem vân tay trên Play Console | ✅ Đúng — dùng cái này |
| Debug key | Máy dev, tự sinh | Chỉ để test lúc dev, khai thêm cũng được |

Meta cho khai **nhiều Key Hash cùng lúc**, mỗi dòng một cái. Khai cả app signing key lẫn debug key là an toàn nhất: bản chính thức chạy đúng, mà dev test máy mình cũng không bị chặn.

### Cách 1 — từ Play Console (khuyên dùng, không cần file keystore)

1. Play Console → chọn app **Bamii** (`com.eup.bamii`)
2. Menu trái: **Test and release** → **Setup** → **App integrity**
3. Tab **App signing** → khối **App signing key certificate**
4. Copy dòng **SHA-1 certificate fingerprint** — dạng hex có dấu hai chấm, ví dụ `5E:8F:16:06:...:F6:25`
5. Đổi sang base64 bằng một lệnh trong Git Bash (Windows) hoặc Terminal (macOS):

```bash
echo "5E:8F:16:06:2E:A3:CD:2C:4A:0D:54:78:76:BA:A6:F3:8C:AB:F6:25" | tr -d ':' | xxd -r -p | openssl base64
```

Thay chuỗi hex trong dấu nháy bằng chuỗi vừa copy. Kết quả in ra chính là Key Hash dán vào Meta.

> Windows không cần cài gì thêm — Git Bash đã có sẵn `openssl` và `xxd`.

### Cách 2 — từ file keystore (khi dev có sẵn file ký)

Cần JDK, tức máy đã cài Android Studio. Chạy trong Git Bash hoặc Terminal:

```bash
keytool -exportcert -alias TEN_ALIAS -keystore duong/dan/toi/release.jks | openssl sha1 -binary | openssl base64
```

Nhập mật khẩu keystore khi được hỏi. Kết quả in ra là Key Hash.

Lấy key hash của **debug key** (để dev test trên máy mình):

```bash
keytool -exportcert -alias androiddebugkey -keystore ~/.android/debug.keystore -storepass android -keypass android | openssl sha1 -binary | openssl base64
```

Debug key của mọi máy đều cho ra `Xo8WBi6jzSxKDVR4drqm84yr9iU=` — nếu kết quả ra đúng chuỗi này thì đang lấy nhầm debug key chứ không phải khoá phát hành.

### Dán vào đâu

Meta for Developers → app **Panji** → Settings → Basic → khối nền tảng **Android** → ô **Key Hashes** → dán, mỗi khoá một dòng → **Save Changes**.

### Kiểm lại

Key Hash đúng luôn dài **28 ký tự** và kết thúc bằng `=`. Ngắn hơn, dài hơn, hoặc còn dấu hai chấm là chưa đổi đúng — quay lại bước đổi base64.

---

## Nguồn số liệu

Toàn bộ số trong tài liệu này đọc trực tiếp ngày 04/09/2026:

- Meta Graph API — `owned_apps` của Business Manager `145165456092904` và `advertisable_applications` của `act_275799364`
- TikTok Marketing API — `app/list/` và `app/info/` của advertiser `6997597981692133377`
- iTunes Lookup API — app `6793432787`
- Google Play — trang niêm yết `com.eup.bamii`
