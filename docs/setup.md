# Chuẩn bị hệ thống — danh mục đầy đủ

> **Cập nhật:** 23/08/2026 | **Loại:** Vận hành
> Mọi thứ phải có để hệ thống chạy hết công suất: máy móc, tài khoản tổ chức, chìa khoá, khai báo, các bước bật tay — cộng cách dữ liệu đi vào và các cổng tự kiểm.
>
> Đọc file này khi: dựng hệ thống cho **một sản phẩm mới** · đi xin quyền cho một nền tảng · một mảng năng lực đột nhiên "không có dữ liệu" và cần biết thiếu mắt xích nào. Chỉ muốn bắt đầu dùng → [`README.md`](../README.md).

---

## 1. Trước khi bắt đầu — ba điều cần biết

> [`README.md`](../README.md) là đường ngắn cho người **gia nhập một hệ thống đã chạy**. File này là **danh mục đầy đủ** — mọi thứ phải có để hệ thống hoạt động hết công suất: máy móc, tài khoản tổ chức, chìa khoá, khai báo, các bước bật tay.
>
> Đọc mục này khi: dựng hệ thống cho **một sản phẩm mới** · đi xin quyền cho một nền tảng · một mảng năng lực đột nhiên "không có dữ liệu" và cần biết thiếu mắt xích nào.

**Ba điều cần biết trước:**

1. **Chỉ có hai thứ mà thiếu là cả hệ thống đứng:** `config/projects.json` và `config/markets.json`. Cả hai báo lỗi rõ bằng tiếng Việt, không âm thầm dùng giá trị cũ.
2. **Không chìa khoá nào là bắt buộc tuyệt đối.** Repo chạy được với 0 chìa khoá ở chế độ đọc CSV có sẵn. Mỗi chìa khoá mở thêm **một mảng năng lực sống**.
3. **Thiếu chìa khoá không phải lúc nào cũng báo lỗi.** Có cái làm kết nối chết ngay lúc bật, có cái làm kết nối vẫn lên nhưng từng lệnh lỗi, và có cái **hỏng lặng lẽ** — trả về rỗng như thể "không có dữ liệu". Bảng dưới ghi rõ từng trường hợp.

---

### 2.1 Trên máy — phần mềm & tài nguyên

| Thứ | Mức | Cách có | Thiếu thì mất gì |
|---|:--:|---|---|
| **Python 3.10+** (kèm pip; máy chạy UAC / ASA Autopilot cần **3.11+**) | 🔴 Bắt buộc | python.org (Windows nhớ tick *Add Python to PATH*) hoặc `brew install python` | Không làm được gì cả — `setup.py` chạy bằng Python. Bản 3.9 lỗi cú pháp ngay khi khởi động. Autopilot trên Python 3.10: `install` từ chối (cách cài Windows / Mac: `docs/uac-autopilot.md` §2.17) |
| **Git** bản đầy đủ | 🔴 Bắt buộc | git-scm.com. **Không dùng bản rút gọn** — xem dòng dưới | Không kéo được repo về |
| **Git Bash** (Windows) | 🔴 Bắt buộc | Đi kèm Git for Windows bản đầy đủ | **Rủi ro im lặng nặng nhất:** mọi cổng bảo vệ tự động đều chạy bằng bash. Không có bash → tắt hết mà không báo gì, hệ thống trông vẫn chạy |
| **Cách đăng nhập Git** (token GitHub hoặc Credential Manager) | 🔴 Bắt buộc | GitHub → Settings → Developer settings → Personal access tokens (classic), chỉ tick quyền `repo`; hoặc cài Git Credential Manager rồi đăng nhập một lần. Từng bước: [`docs/huong-dan-chuyen-remote-github.md`](../docs/huong-dan-chuyen-remote-github.md) | Clone hỏi mật khẩu; mọi lần lưu tiến độ công việc dài đều hỏng ở bước cuối |
| **Node.js LTS (≥ 20)** | 🔴 Bắt buộc | `python setup.py` tự cài. Không có trình quản lý gói thì tải ở nodejs.org | Mất **toàn bộ đường ống dữ liệu sống** — chỉ còn đọc CSV cũ |
| **~8 GB đĩa trống** | 🔴 Bắt buộc | Dọn ổ trước khi clone | Clone đứt giữa chừng (lịch sử + dữ liệu thô + công cụ) |
| **20 thư viện Python** | 🔴 Bắt buộc | `python setup.py` đọc `requirements.txt` và tự cài | Phần lớn script phân tích không chạy |
| Trình quản lý gói OS (winget / brew / apt) + quyền cài phần mềm | 🟡 | Windows thường có sẵn winget; Mac cài Homebrew | Node, ffmpeg, bộ đọc chữ phải cài tay |
| Mạng không chặn GitHub / PyPI / npm (chỉ lần cài đầu) | 🟡 | Xin IT mở, hoặc chép sẵn `tools/bin`, `tools/whisper-models`, `tools/tesseract-langs` từ máy đã chạy | Mất nhóm bóc video quảng cáo, đọc chữ trong ảnh, bóc lời thoại. **Không** ảnh hưởng mảng số liệu |
| Chromium (Playwright) | 🟡 | `setup.py` tải | Mất đường lấy dữ liệu qua giao diện web + đường render ảnh |
| Trình duyệt **Brave** | 🟡 | Tải ở brave.com | Mất đường từ khoá Play Console và dữ liệu đối thủ |
| ffmpeg · yt-dlp · Tesseract + 5 gói ngôn ngữ · model Whisper | 🟡 | `setup.py` tải về `tools/bin/` | Mất mảng phân tích video quảng cáo |
| Codex CLI (`codex login`) | 🟡 | Cài rồi đăng nhập | Mất trợ lý kỹ thuật thứ hai và đường sinh ảnh |
| Đường mạng tới hệ tài liệu nội bộ | 🟡 | Có thể cần mạng công ty / VPN | Không tra được spec gốc sản phẩm |

> **Bản chạy của 10 kết nối nền tảng đã commit sẵn** trong `tools/` — không phải cài, không phải `npm install`. Chỉ cần Node.js.

> **Windows — đường dẫn dài:** đo 29/10/2026 bằng `git -c core.quotepath=false ls-files -z`: đường dẫn tracked dài nhất 149 ký tự (cộng thư mục gốc điển hình khoảng 30 ký tự vẫn dưới giới hạn 260 của Windows), nên clone trên Windows KHÔNG cần `core.longpaths`; chỉ cần khi thư mục gốc dài hơn khoảng 110 ký tự (vd worktree lồng sâu). Con số 260 ký tự trong một ghi chú cũ là sai: đó là độ dài chuỗi mà `git ls-files` mặc định trích dẫn ký tự non-ASCII dạng octal.

---

### 2.2 Tài khoản & quyền tổ chức

Đây là phần **không mua được bằng kỹ thuật** — phải đi xin người giữ quyền. Mỗi dòng là một mảng năng lực.

| Nền tảng | Quyền tối thiểu | Ai cấp | Thiếu thì mất gì |
|---|---|---|---|
| **Claude Code** (claude.ai) | Một chỗ ngồi / người | Quản trị tài khoản Claude của công ty | Không mở được gì — repo chỉ là đống file |
| **GitHub** — kho private của team | Được mời làm collaborator, quyền **Write** | Chủ kho GitHub | Chưa được mời và chưa bấm *Accept invitation* thì **không mở được kho**; chỉ quyền Read thì đọc được nhưng **không lưu tiến độ lên được** → nhiều người không làm chung được |
| **Play Console** | Mời **tài khoản dịch vụ** vào, quyền xem app + xem báo cáo — **cho từng app trong danh mục** | Admin tài khoản nhà phát triển | Mất toàn bộ số Android lấy thẳng từ nguồn của app đó |
| **Google Cloud** (dự án chứa tài khoản dịch vụ) | Bật **Android Publisher API** + **Play Developer Reporting API**, cấp quyền đọc kho báo cáo Play | Owner/Editor dự án Cloud | Mời vào Play Console thôi là **chưa đủ** — số theo ngày và sức khoẻ app trả rỗng |
| **Play Console** (giao diện web) | Một tài khoản **người thật** đăng nhập được | Admin Play Console | Mất mảng từ khoá Android (Google không mở API cho phần này) |
| **App Store Connect** | Khoá API loại **Individual**, vai Admin / All Apps — mỗi **nhà phát hành** một khoá | Account Holder / Admin | Khoá loại **Team trả 403 ở phần phân tích** — đây là cái bẫy hay gặp nhất. App thuộc nhà khác mà chưa khai khoá của nhà đó thì không lấy được số |
| **Hai chợ ứng dụng** (khi cần đẩy ASO) | Play: thêm quyền *Store presence*. Apple: khoá vai Admin/App Manager + **bản version đang soạn** + locale đã tồn tại | Admin hai chợ | Làm được ảnh nhưng **không đưa lên chợ được** |
| **Google Workspace** | Chia sẻ **từng** Sheet/Doc/thư mục/Lịch cho email tài khoản dịch vụ, quyền Editor | Chủ sở hữu từng file | **Bước hay quên nhất.** Chưa chia sẻ → trả về **rỗng**, không báo lỗi quyền → dễ tưởng "không có dữ liệu" |
| **BigQuery** | Quyền chạy truy vấn ở dự án tính tiền **+** quyền đọc bộ dữ liệu GA4 export (hai quyền tách rời) — **mỗi app một property GA4 riêng** | Quản trị Google Cloud + Product bật GA4 → BigQuery | Mất toàn bộ phân tích hành vi trong app |
| **Meta Business** | System User quyền *View performance*, **gán cả Trang Facebook và tài khoản Instagram**, app ở chế độ Live | Quản trị Business Manager | Chưa gán Trang/IG → đăng bài lỗi, số bài đăng tự nhiên trả rỗng |
| **TikTok Business Center** | App nhà phát triển (chỉ quyền ĐỌC) + uỷ quyền tài khoản quảng cáo | Quản trị TikTok Ads Manager | Mất số TikTok Ads và kho video creative |
| **Apple Search Ads** | API account mức **Read Only** | Quản trị Apple Ads | Mất số quảng cáo tìm kiếm App Store. Ở mức này hệ thống **phân tích được nhưng không tự đổi bid** |
| **Power BI** | Viewer trên workspace + report Business Metrics | Chủ workspace (BI/Finance) | Mất bộ chỉ số kinh doanh xương sống → mọi báo cáo Leader MKT phải chờ file tay |
| **Hệ tài liệu nội bộ** | Tài khoản + thành viên không gian tài liệu sản phẩm | Product / PMO | Không tra được spec gốc (paywall, onboarding, cơ chế gói) |
| **Google Ads** | **Read only** ở cấp MCC + developer token là đủ để KÉO số. Muốn đổi tCPA / ngân sách ngày / trạng thái campaign ĐANG CÓ bằng `scripts/google_ads_update.py` (đường ghi duy nhất, Leader MKT mở 20/10/2026; mặc định chạy thử, `--apply` mới ghi thật) thì tài khoản Google đăng nhập OAuth phải có vai trò **cao hơn Read only** (Standard trở lên) — Google từ chối lệnh ghi của vai trò Read only | Quản trị MCC | Mất số kênh chi tiêu lớn nhất + dashboard Google Ads; thiếu vai trò ghi thì chỉ đọc được, không đổi được tCPA / ngân sách |
| **Sensor Tower** | Tài khoản trả phí | Research / Growth | Phân tích cạnh tranh quay về suy đoán |
| **Firebase Console** | Quyền vào project của app | Product / dev | Không biết thí nghiệm paywall nào đang chạy |
| **Hệ link đo lường** | Quyền yêu cầu sửa / tạo đường dẫn | Product / dev | Lượt cài từ TikTok/Meta không gán được nguồn |
| **Hệ quảng cáo in-app nội bộ** | Tài khoản nạp file banner | Product / dev | Sinh được file banner nhưng không đổi được banner thật trong app |
| **Tìm kiếm web trong Claude** | Bật trong cài đặt | Quản trị Claude | Skill nghiên cứu chỉ xào lại tri thức cũ — và dễ tưởng là "đã nghiên cứu" |

> **Đa sản phẩm ảnh hưởng phần này thế nào:** quyền phải xin **cho từng app**, không phải một lần cho cả danh mục. App thuộc nhà phát hành khác cần khoá riêng của nhà đó (App Store Connect) và kho báo cáo riêng (Play). Kiểm nhanh sản phẩm nào đã nối được gì: `python scripts/product_readiness.py --product XX`.

---

### 2.3 Chìa khoá — file nào, đặt ở đâu

Mọi chìa khoá nằm trong [`config/`](../config/) theo **tên file theo vai trò**. Đổi tài khoản = tải khoá mới, **ghi đè đúng tên file**, khởi động lại Claude Code. Không phải sửa `.mcp.json` hay script.

Bảng routing đầy đủ (khoá nào cho tác vụ nào, trạng thái từng kết nối): [`config/credentials-registry.md`](../config/credentials-registry.md) — đây là **nguồn duy nhất**, README không chép lại tên khoá để tránh trôi.

| Nhóm chìa khoá | Mở mảng gì | Trong repo? | Thiếu thì biểu hiện thế nào |
|---|---|:--:|---|
| Khoá API Apple (`.p8`) | Toàn bộ iOS: doanh thu, thuê bao, review, phân tích, đẩy listing | 🟢 | **Kết nối iOS không khởi động** |
| Service account Play | Android: lượt cài, cửa hàng, đánh giá, gói bán, đẩy listing | 🟢 | **Hỏng lặng lẽ** — kết nối vẫn lên, số trả về sai/rỗng |
| Service account Workspace | Google Sheets / Docs / Drive / Lịch team | 🟢 | Thiếu **biến** → chết lúc bật; thiếu **file** → server lên, lỗi từng lệnh |
| Service account BigQuery | Dữ liệu hành vi trong app (GA4) | 🟢 | Mất phần trả lời "vì sao chuyển đổi giảm" |
| Token Meta | Meta Ads + bài đăng tự nhiên + đăng Instagram | 🟢 ⚠️ **ghi được** | **Kết nối Meta không khởi động** |
| Token TikTok | TikTok Ads + kho creative | 🟢 ⚠️ **ghi được** | Kết nối lên nhưng mọi lệnh báo thiếu token |
| Khoá Apple Search Ads + `.pem` | Quảng cáo tìm kiếm App Store (chỉ đọc) | 🟢 | Mất số bid từ khoá iOS |
| Thông tin đăng nhập Power BI | Tự đăng nhập lấy Business Metrics | 🟢 file creds chỉ là **khung mẫu** (`DAN_*`, không chứa mật khẩu thật); chìa thật = **phiên đăng nhập của người dùng máy này** (`.secrets/pbi_session_state.json`, đăng nhập lại bằng `powerbi_pull.py --login`) | Phải xin file export tay mỗi tháng |
| Khoá Google Ads | Google Ads live + dashboard | 🔴 **khoá không có trong repo** (2 script `google_ads_{oauth,pull}.py` đã có từ 15/09/2026) | Người pull về **không có khoá này** (khoá tạo được quảng cáo = tiêu tiền thật) |
| Khoá Sensor Tower | Dữ liệu đối thủ | 🔴 **không có** | Chỉ đọc được CSV đã kéo sẵn |
| Token hệ nội bộ (biến môi trường) | Tài liệu gốc sản phẩm + task/KPI nội bộ | 🔴 **mỗi máy tự đặt** | Bảng credential ghi "không cần key" nhưng **vẫn bắt buộc biến này** |
| Mã nhà cung cấp Apple | Riêng báo cáo doanh thu iOS | 🔴 truyền theo lệnh | Chỉ mất báo cáo bán hàng iOS, phần khác chạy bình thường |

> ⚠️ **Giả định bảo mật nền.** Gần như toàn bộ chìa khoá được **cố ý commit** để "pull về là chạy", dựa trên giả định **repo private tuyệt đối**. Nặng nhất là token TikTok và Meta, đều **ghi được**. Repo lộ một lần = **xoay toàn bộ khoá**, không chỉ một file. Tổ chức nào không chấp nhận giả định này phải **đổi cơ chế lưu khoá trước khi dùng**.

---

### 2.4 Khai báo phải điền

Chỉ cần làm khi **thêm sản phẩm mới vào danh mục**. Từng bước: [`docs/add-new-product.md`](../docs/add-new-product.md).

| Khai báo | Mức | Nội dung |
|---|:--:|---|
| `config/projects.json` | 🔴 | Mã sản phẩm + **phân loại** (ngành, dòng sản phẩm) + `tier` + định danh app trên App Store / Play / Apple Search Ads / Google Ads / GA4 + **`metrics_contract`** (định nghĩa doanh thu, chi phí, đơn, tiền tệ) |
| `config/markets.json` | 🔴 | Thị trường: mã, ngôn ngữ, tiền tệ, tên cột trong export từng nền tảng. **Thêm thì thêm vào cuối** — đổi thứ tự là lệch cột mọi báo cáo so kỳ |
| `config/taxonomy.json` | 🔴 | Từ điển giá trị cho các chiều phân loại. Sản phẩm khai giá trị ngoài từ điển → báo lỗi |
| `config/data_scopes.json` | 🔴 | Phạm vi từng họ dữ liệu: `product` / `vertical` / `global` / `portfolio`. Đây là thứ quyết định file rơi vào đâu |
| `.mcp.json` — nhóm định danh app | 🔴 | Khoá và định danh mặc định cho từng kết nối. Sai/thiếu → kết nối **không khởi động**, dễ tưởng nhầm là mất quyền |
| `config/paid_ads_engines.json` | 🟡 | Đơn vị tiền, ngưỡng chi phí, bảng phân loại chiến dịch từng kênh — **theo từng sản phẩm** |
| `config/keyword_taxonomy.json` | 🟡 | Bảng phân loại nhu cầu tìm kiếm. Chưa khai thì script **dừng và giải thích**, không dồn hết vào "Khác" |
| `config/ga4_funnels.json` · `growth_config.json` · `user_quality_scorecard.json` | 🟡 | Phễu hành vi, khoảnh khắc aha, cơ cấu paywall, thang chấm chất lượng user. Đã nối GA4 mà thiếu ba khối này thì **cổng chặn** — nối nguồn nhưng không khai tham số là trạng thái ra-số-0-im-lặng |
| `config/bq_query_registry.json` | 🟡 | Sổ đăng ký truy vấn BigQuery — mọi nhu cầu định kỳ phải khai ở đây (**tính tiền theo byte quét**) |
| `config/portfolio_metrics.json` | 🟡 | Danh mục chỉ số được so ngang + ba điều kiện công bằng. **Dùng chung cả danh mục**, không khai theo sản phẩm |
| `config/social-channels.json` | 🟡 | Kênh được phép đăng bài. Không khai = **từ chối đăng** (cố ý: thà không đăng còn hơn đăng nhầm trang) |
| `config/campaign_kpi_map.json` · `dynamic-link-registry.json` · `campaign-workbook-registry.json` | 🟡 | KPI, sổ link đo lường, workbook vận hành — khi sản phẩm bắt đầu chạy campaign |
| `config/team-roster.md` | 🟡 | Nhân sự — dùng cho mục "Yêu cầu bởi" trên báo cáo |
| `products/<MÃ>/product-info/` | 🟡 | Brand guideline + brand token + font/mascot thật + KPI năm + spec ảnh store |
| `products/<MÃ>/knowledge-base/` | 🟡 | Nền tri thức tối thiểu: `data-notes/` (phạm vi doanh thu, định nghĩa cột, checklist trước phân tích) + `product/global.md` + `strategy/positioning-*` + mùa vụ + an toàn thương hiệu |
| `config/agnostic_tokens.json` | 🟡 | Danh sách token cần canh; sau khi sửa chạy `python scripts/agnostic_census.py --update-baseline` |

> **Bốn khoá chống ghi lên nền tảng:** khoá chỉ-đọc của App Store Connect và Meta đang **bật**. Khoá của TikTok (từ 30/09/2026) và của Play đang **để mở** — lệnh ghi của hai nền tảng này đang dùng được (TikTok: mỗi lệnh ghi vẫn phải truyền `confirm:true`; Play: có thêm một lớp bảo vệ thứ hai, phải gõ lại tên gói mới đổi được giá). Google Workspace có lệnh ghi và **không có khoá nào**. Biết để không bất ngờ.

---

### 2.5 Các bước phải bấm tay

Không tự động hoá được — đây là toàn bộ danh sách.

| # | Bước | Khi nào |
|---|---|---|
| 1 | `python setup.py` bản **đầy đủ** một lần | Mỗi máy mới. Bản chạy tự động đầu phiên chỉ *kiểm tra*, không cài |
| 2 | **Duyệt các kết nối** khi Claude Code hỏi → **khởi động lại** | Lần đầu mở dự án; sau khi sửa `.mcp.json`; sau khi đổi hook; sau khi vừa cài Node |
| 3 | Luôn mở Claude Code **từ thư mục gốc repo** | Mọi lúc — các kết nối tìm chìa khoá theo đường dẫn tương đối |
| 4 | Đăng nhập Play Console trong Brave một lần | Nếu cần dữ liệu từ khoá Android |
| 5 | Đăng nhập Power BI một lần | Nếu tự kéo Business Metrics |
| 6 | Lấy phiên Sensor Tower một lần | Nếu cần dữ liệu đối thủ (đóng hẳn Brave trước khi mượn phiên) |
| 7 | Kéo dữ liệu nặng để ngoài git về | `python scripts/data_sync.py --pull --apply`. Quan trọng nhất: **kho GA4 đã lưu** — nguồn gốc chỉ giữ ~60 ngày, kỳ cũ hơn **không kéo lại được** |
| 8 | Ngồi trước máy khi chạy việc cần BigQuery | Cổng chi phí dừng hỏi trước mỗi lần chạy thật |
| 9 | Sau khi điền khai báo / sửa skill / sửa script: chạy lại bộ sinh tự động | Xem §11.3 |

---

### 2.6 Kiểm tra một lượt

```
python scripts/registry.py && node scripts/lib/registry.mjs && python scripts/products_lint.py && python scripts/product.py && python setup.py --check && python scripts/mcp_smoke.py
```

Lần lượt: khai báo sản phẩm đọc được · bản Node khớp bản Python · khai báo danh mục hợp lệ · bộ giải đường dẫn khớp hai ngôn ngữ · môi trường + credential · từng kết nối trả lời bằng một lệnh chỉ-đọc.

<details>
<summary><b>Ba rủi ro hỏng lặng lẽ — đọc trước khi chẩn đoán "hệ thống lỗi"</b></summary>

1. **Thiếu bash** → toàn bộ cổng bảo vệ tắt hết, không báo gì. Hệ thống trông vẫn chạy bình thường.
2. **Thiếu cấu hình Codex trên máy** (file này bị loại khỏi git) → trợ lý kỹ thuật mất sạch công cụ và báo lỗi **giống hệt** "nền tảng không hỗ trợ".
3. **Mất kho dữ liệu để ngoài git** → máy mới kết luận "không có data" cho kỳ cũ, trong khi máy cũ vẫn phân tích được. Chống bằng sổ tay `manifests/data-lake.jsonl` — xem §10.4.

Thêm: nhóm cổng tự kiểm thiết kế theo kiểu **hỏng thì cho qua** — im lặng **không** có nghĩa là đạt.

</details>

<details>
<summary><b>Tuỳ chọn — bật thêm khi cần</b></summary>

| Thứ | Dùng cho |
|---|---|
| Khoá Lịch Google cá nhân | Lịch cá nhân (lịch team vẫn chạy bằng tài khoản dịch vụ) |
| Token Figma | Lấy **mới** khung máy / số đo giao diện từ Figma (kết quả cũ đã commit sẵn) |
| Canva OAuth | Xuất thiết kế từ Canva bằng lệnh — hiện chưa máy nào có |
| YouTube OAuth + bật YouTube Data API v3 | Đăng video từ bộ lên lịch — hiện chưa kênh nào cấp quyền |
| `OPENAI_API_KEY` | Chỉ cho đường sinh ảnh phụ; đường đang dùng chạy qua Codex nên **không cần mua khoá** |
| Xác minh nhà quảng cáo (Meta) theo thị trường | Chạy quảng cáo ở thị trường yêu cầu xác minh |
| Google Apps Script (`tools/apps-script/`) | Email tổng hợp lịch tuần |
| Bật GitHub Actions (chưa có `.github/workflows/`) | Chạy kiểm tra tự động khi mở pull request |
| `PYTHONIOENCODING=utf-8` (Windows) | Terminal in được tiếng Việt có dấu |
| Phông CJK (Meiryo / Yu Gothic) | Chữ Nhật/Trung trong ảnh store hiển thị đúng |
| `.claude/settings.local.json` | Quyền riêng từng máy — **không sao chép từ máy khác**, cứ dùng rồi nó tự đầy |
| Máy mở tới giờ đăng | Bộ lên lịch đăng bài chạy trong máy, tắt máy là bài không đăng |

</details>
---

## 3. Dữ liệu vào hệ thống bằng đường nào

### 3.1 Hai đường lấy dữ liệu

1. **File export thủ công** → lưu vào `products/<MÃ>/Raw Data/` theo đúng thư mục + tên file.
2. **Kết nối thẳng tới nền tảng** qua 10 bộ kết nối (MCP) đã đóng gói sẵn trong `tools/` — Claude hỏi số real-time ngay trong chat, không cần tải file.

> **Quy tắc CSV-first:** luôn đọc CSV đã có trước; chỉ khi thiếu period/scope mới kéo phần thiếu rồi đổ lại vào `Raw Data/`. Việc này Extractor lo — bạn chỉ cần nói *"kéo data [nguồn] [tháng]"*.

**Trước khi kết luận "không có dữ liệu", hệ thống bắt buộc kiểm ba chỗ:**

| Chỗ | Là gì |
|---|---|
| `products/<MÃ>/knowledge-base/data-notes/data-registry.md` | Bảng dữ liệu thô **sinh tự động từ đĩa** — liệt kê cả nhánh dùng chung, để không ai kết luận thiếu data cho thứ đang nằm ở gốc repo |
| `manifests/data-lake.jsonl` | Sổ tay dữ liệu nặng để **ngoài git**. Có trong sổ mà không có trên đĩa = **đã có dữ liệu, chỉ chưa kéo về** |
| `python scripts/product_readiness.py --product XX` | Sản phẩm này nối được nguồn nào, có dữ liệu **đến ngày nào** |

Bỏ qua ba chỗ này là cách nhanh nhất tạo ra **"Data Gap giả"** — kết luận không-có-data cho thứ đang nằm sẵn, rồi đi kéo lại.

### 3.2 Bộ kết nối live (MCP)

Mỗi bộ kết nối đọc credential từ [`config/`](../config/) theo **tên file theo vai trò** (không gắn tên tài khoản cụ thể). Cần đổi/xoay key → tải key mới, **ghi đè đúng file**, restart Claude Code. Không phải sửa `.mcp.json` hay script nào.

| Nguồn | Bộ kết nối | Đa sản phẩm thế nào | Trạng thái |
|-------|-----------|---|-----------|
| **App Store Connect** (iOS) | `app-store-connect` | Nhận mã app theo từng lệnh; nhiều **nhà phát hành** khai trong `config/asc-accounts.json` | 🟢 Đã commit |
| **Play Console** (Android) | `play-console` | Lệnh **đọc** nhận mã sản phẩm theo từng lệnh; lệnh **ghi** khoá vào app khai trong `.mcp.json` | 🟢 Đã commit |
| **Google Sheets/Docs/Drive/Lịch** | `google-workspace` | Theo từng file được chia sẻ | 🟢 Đã commit |
| **Lịch Google cá nhân** | `gcal-personal` | — | 🟡 OAuth mỗi máy |
| **Microsoft Teams** (chat + channel) | `teams` | — | 🟡 Đăng nhập mỗi máy (`python scripts/teams_oauth.py`) |
| **Hộp thư TikTok** (trả lời DM) | `tiktok-dm` | — | 🟡 Chủ tài khoản cấp quyền (`python scripts/tiktok_dm_oauth.py`) — chờ TikTok duyệt quyền Business Messaging |
| **Meta Ads** (FB/IG) | `meta-ads` | Nhận tài khoản quảng cáo theo từng lệnh | 🟢 Đã commit |
| **TikTok Ads** | `tiktok-ads` | Nhận advertiser theo từng lệnh | 🟢 Đã commit |
| **Codex / GPT bridge / sinh ảnh** | `codex`, `gpt-bridge`, `codex-imagegen` | — | 🟡 Mỗi máy tự cài |
| **Báo cáo nội bộ + tài liệu sản phẩm** | `report-dailies` | Theo không gian tài liệu | 🟡 Token môi trường |
| **Apple Search Ads** · **BigQuery/GA4** · **Power BI** · **Google Ads** · **Sensor Tower** | (script, không phải MCP) | Đọc định danh từ `config/projects.json` theo mã sản phẩm | Xem §9.3 |

Chi tiết từng server (số lệnh, lệnh nào ghi được, cách bật lại khi hỏng): [`tools/README.md`](../tools/README.md). Bảng routing khoá ↔ tác vụ: [`config/credentials-registry.md`](../config/credentials-registry.md).

**Cần cấp quyền / thay key?** Hỏi thẳng Claude ngay trên máy bạn:

```
"Key App Store sắp hết hạn, hướng dẫn tôi tạo key mới và thay vào hệ thống"
"Tôi muốn thêm một app Android mới, cần cấp quyền gì?"
"Token Meta bị revoke rồi, tạo lại như thế nào?"
```

> **Bảo mật:** credential được commit dựa trên giả định **repo private tuyệt đối.** Nếu repo từng lộ ra ngoài → **revoke và tạo lại toàn bộ key.** File khoá **không bao giờ chia sẻ qua chat hay kênh công khai.**

### 3.3 BigQuery — cổng chi phí

BigQuery **tính tiền theo số byte quét**. Vì vậy:

- Mọi nhu cầu định kỳ phải khai trong `config/bq_query_registry.json`, rồi kéo bằng `python scripts/bq_extract.py --product XX --period YYYY-MM`.
- Có cổng tự động bắt mọi lệnh chạy thẳng vào BigQuery và **hỏi bạn trước khi chạy** — không chặn cứng, nhưng không để chạy lén.
- `--dry-run` (miễn phí, đo trước kích thước truy vấn) tự động cho qua.
- **Mỗi app là một property GA4 riêng.** Dự án tính tiền + bộ dữ liệu khai theo từng sản phẩm — dùng chung thì sản phẩm mới đọc số của sản phẩm cũ, và hoá đơn ghi vào dự án của sản phẩm cũ.

### 3.4 Dữ liệu nặng để ngoài git

Git không bao giờ quên: người mới clone tải cả lịch sử, kể cả file đã xoá từ lâu. Nhưng gỡ dữ liệu ra mà không để lại gì thì sinh lỗi ngược, còn tệ hơn dung lượng.

Cách làm: **git giữ SỔ TAY, kho ngoài giữ BYTE.**

```
python scripts/data_manifest.py --build     # quét nhánh đã khai → ghi sổ
python scripts/data_manifest.py --verify    # so sổ với đĩa
python scripts/data_sync.py --status
python scripts/data_sync.py --pull --apply  # kéo phần máy này còn thiếu
```

Nhờ sổ tay, repo **vẫn biết** dữ liệu tồn tại (không sinh "thiếu data" giả), biết chính xác phải kéo gì, và kéo về kiểm được đúng byte. Chi tiết: [`docs/data-lake.md`](../docs/data-lake.md).

<details>
<summary><b>Hướng dẫn export dữ liệu thủ công (theo nguồn)</b></summary>

<br>

> Mọi đường dẫn dưới đây **tương đối với sản phẩm đang xét** — `products/<MÃ>/Raw Data/…`. Tiền tố tên file là **mã sản phẩm**.

**Business Metrics** (hàng tháng/quý) — `<MÃ>_busMetrics_{market}_{platform}_{period}.xlsx` → `Raw Data/Business Metrics/{year}/`. Mỗi file = 1 thị trường × 1 nền tảng.

**Paid Ads** (hàng tháng) → `Raw Data/UA/Paid Ads/`. Bốn kênh (Google, Meta, Apple Search Ads, TikTok), mỗi kênh một file thô, sau khi làm sạch gộp thành một bảng chung.

Cột bắt buộc: `date, channel, campaign_name, adgroup_name, ad_name, country_code, platform, type (install/non_install), spend, impression, click, conversion`.

**iOS — App Store Connect** (hàng quý) → `Raw Data/UA/ASO/App Store Connect/{Impression|ProductPageView|Install}/`. Mỗi file: `{Metric}_iOS_{Source}_{period}.csv`. Nguồn: StoreSearch, Browse, AppReferrer, WebReferrer. Export tất cả quốc gia (mỗi quốc gia là một cột, **tên cột tiếng Pháp**).

**Android — Play Console** (hàng quý) → `Raw Data/UA/ASO/Play Console/{Store|Keyword|TrafficType|UTM}/`.
> ⚠️ Play Console dùng **locale VN** — dấu `.` là dấu phân cách hàng nghìn (`2.760` = 2 760). Hệ thống có bộ đọc riêng xử lý tự động.

**Social Media** (hàng tuần/tháng) → `Raw Data/Social Data/Raw Data/`, đặt tên `<MÃ>_{market}_{platform}Page_{period}`.

**Thị phần & đối thủ** (hàng quý, Sensor Tower / AppTweak) → **`Raw Data/Market Metrics/<ngành>/`** ở **gốc repo** — đây là dữ liệu **dọc ngành**, dùng chung mọi sản phẩm cùng ngành, không nằm trong thư mục sản phẩm.

Cú pháp đầy đủ từng lệnh + 6 bước xử lý khi nhận data mới: [`.claude/rules/commands-cookbook.md`](../.claude/rules/commands-cookbook.md).

</details>

---

## 4. Cổng tự kiểm — thứ giữ cho hệ thống không tự nói dối

Đây là phần khác biệt lớn nhất giữa repo này và một thư mục file thường. Bài học từ đợt kiểm thử tháng 8/2026 nói rất rõ:

> **Bố cục đúng không cứu được gì nếu tầng cưỡng chế yếu.** Dữ liệu nằm đúng cây 100%, bộ giải đường dẫn khớp trên cả 14 mã — mà báo cáo vẫn in số sai sản phẩm, vì **một engine không đi qua bộ giải**.

Vì vậy hệ thống có ba lớp cổng.

### 4.1 Cổng chạy tự động khi làm việc (hook)

Chạy không phụ thuộc việc AI có nhớ luật hay không.

| Thời điểm | Chặn gì |
|---|---|
| Trước khi ghi file | Đưa **thêm** tên sản phẩm / thị trường / màu brand vào tầng dùng chung · tên agent sai quy ước · ghi vào `Finalized/` khi chưa qua phản biện · cấu trúc báo cáo sai chuẩn · luật khai trong `config/policy_rules.json` |
| Trước lệnh terminal | Truy vấn BigQuery ngoài sổ đăng ký (**tiêu tiền**) · mọi lệnh ghi lên Google Ads (chặn cứng) · đẩy nội dung ASO chưa qua lint · kéo data mới mà không qua Extractor · message commit rỗng nghĩa / thiếu thân / dùng `--no-verify` · chưa `git pull` trước khi push |
| Trước khi ghi hiện vật trực quan | Dashboard/HTML không đi qua skill `visualizer` · báo cáo tuần UA không dựng bằng bộ dựng khoá cứng |
| Lúc `git commit` | Tài liệu lệch thực tế · số token riêng-sản-phẩm **tăng** · con trỏ tài liệu gãy mới · script gõ cứng đường dẫn dữ liệu · khoá/token thật trong dòng thêm hoặc file khoá riêng chưa khai sổ khoá (`secret_scan`, chạy ở tầng git nên phủ cả commit gõ tay/IDE; mật khẩu gán giá trị chỉ NHẮC) |
| Đầu phiên | Kiểm môi trường, thiếu gì cài nấy |
| Mỗi lượt chat | Nhắc luật hành vi |

**Cổng ở tầng git (ngoài Claude Code):** `.githooks/commit-msg` và `.githooks/pre-push` — nên commit gõ tay trong terminal/IDE cũng phải đạt cùng chuẩn message; `.githooks/pre-commit` chạy nhánh cá nhân → memory local → nhắc phiên thiếu hook → quét bí mật → quét nhất quán (một lần, ở đây). `setup.py` tự trỏ `core.hooksPath`, không ai phải cài gì.

**Vì sao bước 3 ở §2.5 ("luôn mở Claude Code từ thư mục gốc repo") không phải chuyện nhỏ.** Hook và `CLAUDE.md` của repo chắc chắn chỉ nạp khi thư mục mở của phiên là gốc repo (phiên mở trong thư mục con của repo chưa được đo). Cửa sổ mở ở thư mục bọc ngoài repo (vd VS Code mở thư mục chứa repo) cho phiên KHÔNG có hook nào — đo 28/10/2026: 0 hook trong 8/8 phiên kiểu này, trong khi khoảng 2/3 lệnh commit của máy đó chạy ở các phiên ấy — và memory ghi vào một thư mục riêng của thư mục cha. Tầng git nhắc ở commit của phiên như vậy (`commit_hook_stamp`); cổng memory vẫn thấy memory ở đó.

**Đổi hook = phải khởi động lại Claude Code.** Nhiều cổng cấu hình bằng JSON (`policy_rules.json`, `repo_consistency_checks.json`, `report_lint.json`) — thêm luật là thêm một object, không phải viết mã.

### 4.2 Cổng chống lẫn sản phẩm

| Cổng | Bắt gì |
|---|---|
| `products_lint.py` | Khai báo danh mục: copy-paste định danh app giữa hai sản phẩm · chuỗi nhận diện campaign chồng nhau · thiếu chiều phân loại · mã sản phẩm trùng mã thị trường · nối nguồn mà thiếu tham số · phạm vi doanh thu khai mà không phân giải được ra cột số |
| `product_paths_lint.py` | Script gõ cứng `Raw Data/…` thay vì đi qua bộ giải — kiểm tĩnh, không cần chạy script |
| `product.py --selftest` | Bộ giải đường dẫn Python và Node phải trả **cùng** một kết quả |
| `product_readiness.py --cells` | Chỉ fan-out những ô sản phẩm × thị trường × nền tảng **thật sự có** |
| `agnostic_census.py` | Bánh cóc: số token riêng-sản-phẩm trong bộ máy **chỉ được giảm** |

### 4.3 Bộ sinh tự động — chạy lại trước khi commit

Bốn tài liệu này **sinh từ đĩa**, sửa tay sẽ bị ghi đè. Ba trong bốn từng là bảng viết tay và **đã trôi khỏi thực tế** — đó là lý do chúng được chuyển sang tự sinh.

```
python scripts/gen_skill_readme.py       # README từng skill
python scripts/data_registry_scan.py     # bảng dữ liệu thô của sản phẩm
python scripts/agnostic_census.py        # đếm token riêng-sản-phẩm còn sót
python scripts/pointer_lint.py           # con trỏ gãy trong tài liệu
```

Chạy cho cả danh mục: `python scripts/for_each_product.py --products active -- python scripts/data_registry_scan.py`

Thêm hai lệnh chạy tay khi sửa script hoặc thêm sản phẩm:

```
python scripts/products_lint.py
python scripts/product_paths_lint.py
```

> **Đổi định nghĩa token (thước đo) thì số census sẽ đổi — đó KHÔNG phải nợ mới.** Mở hạn mức đúng một loại kèm lý do: `python scripts/agnostic_census.py --rebaseline-scope <loại> --reason "<lý do>"`. Mọi lần mở đều để lại dấu vết. Không có đường mở lặng lẽ.

---
