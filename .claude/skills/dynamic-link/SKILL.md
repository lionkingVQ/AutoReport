---
name: dynamic-link
description: >-
  Tạo và kiểm tra dynamic link đo lường (short link tự dựng trên host của sản phẩm → store hoặc web,
  mang UTM + campaign token qua lượt cài). Hai chế độ: (A) TẠO — nhận mục tiêu + kênh/page + thị trường,
  xuất bảng điền từng ô của form Admin (slug, deep link URL, tên hiển thị, hành vi iOS/Android, ct/pt,
  preview st/si/sd, 3 ô UTM) + dòng ghi sổ đăng ký; (B) KIỂM — soi cấu hình đã điền (ảnh chụp form hoặc
  danh sách giá trị) theo quy ước, chỉ ra ô nào sai và sửa thế nào, kiểm cả URL ảnh preview có thật là
  ảnh không. Product-agnostic: đọc quy ước + vocab + định danh app từ knowledge-base và config lúc chạy.
  Kích hoạt khi user nói "tạo dynamic link", "tạo link đo lường", "link cho page/campaign này", "đặt tên
  slug", "điền UTM thế nào", "kiểm tra link vừa tạo", "link tracking cho ads/KOL/QR", hoặc dán ảnh form
  tạo dynamic link. KHÔNG kích hoạt cho: phân tích số install/doanh thu đã có (→ ua-leader / leader-mkt);
  dựng banner in-app (→ per-iam-specialist); viết nội dung post (→ copywriter).
---

> **Phạm vi sản phẩm (BẮT BUỘC trước mọi bước):** chốt sản phẩm đang xét theo [`../_shared/product-scope-protocol.md`](../_shared/product-scope-protocol.md) — nhiều sản phẩm đang hoạt động mà yêu cầu không nói rõ thì HỎI một lần, không đoán; truyền `product` xuống mọi lần fan-out. Mọi đường dẫn `Raw Data/`, `Reports/`, `knowledge-base/`, `Finalized/`, `references/product-info/` trong skill này hiểu là **của sản phẩm đó** (`products/<MÃ>/…`).

# Dynamic Link — tạo & kiểm cấu hình

Người dùng là team Marketing. Đọc `CLAUDE.md §Giao tiếp`: báo kết quả, không kể quá trình.

## Nguồn phải đọc lúc chạy (KHÔNG hardcode)

| Cần gì | Đọc ở đâu |
|---|---|
| Quy ước đặt tên, bảng vocab kênh ↔ `utm_source`/`utm_medium`, danh sách cấm, ba lớp mục tiêu | `knowledge-base/product/dynamic-link-naming.md` |
| Sổ đăng ký link (Google Sheet) — **tra trước khi tạo, ghi ngay sau khi tạo, sửa ngay khi có gì đổi** | `config/dynamic-link-registry.json` + `scripts/dynamic_link_registry.py` (`--check <slug>` · `--add …` · `--edit --slug X --set "Cột=giá trị"` · `--list`) |
| Hành vi thật của công cụ (ô nào có, ô nào chưa chạy, cạm bẫy đo lường) | `references/product-info/dynamic-link-guide-dev.md` |
| Host short link (`deeplink_host`), provider token Apple (`asc_provider_token`) | `config/projects.json` qua `scripts/registry.py` |
| Mã thị trường | `config/markets.json` |
| Handle người tạo | `config/team-roster.md` (hoặc session identity) |
| Hạ tầng redirect đang chạy + lỗi cấu hình đã biết | `knowledge-base/product/attribution-links.md` |

Thiếu khai báo → báo lỗi rõ, KHÔNG đoán giá trị của sản phẩm khác.

## Mode A — Tạo link mới

**Năm thứ cần biết trước khi đặt tên** (§8 file quy ước). Suy từ yêu cầu của user trước; chỉ hỏi phần thật sự không suy được (act-first) — thường một câu đặt hàng của user đã chứa 4/5:

1. **Lớp mục tiêu** — quyết định nhiều nhất: **A** install (người chưa có app) · **B** re-engagement (kéo user cũ mở lại app) · **C** upsell (đẩy tới gói/paywall). B và C bỏ trống `ct`/`pt`, slug không bị hạn 30 ký tự, đích là route một tính năng, và **không đo được bằng cột Đơn/Doanh thu** — xem §4.4 của file quy ước.
2. **Kênh + định danh cụ thể**: paid/organic, nền tảng nào, page/KOL/vị trí poster nào.
3. **Thị trường**.
4. **Đích** (deep link URL) — kiểm URL mở được trước khi đưa vào bảng.
5. **Thuộc chiến dịch nào, có thời hạn hay chạy dài** — quyết định `utm_campaign` (mức xem tổng) và có hậu tố `yymm` hay không.

### Cổng bắt buộc — thiếu thì HỎI, không đoán

**Thiếu bất kỳ thứ nào trong 5 thứ trên → dùng AskUserQuestion để bổ sung cho đủ TRƯỚC khi đặt tên. Không tự suy đoán, không tạo link bằng giá trị lấp chỗ trống.**

Đây là **ngoại lệ đã được Leader MKT chốt (05/08/2026)** của act-first gate trong CLAUDE.md — ngang hàng với các trường hợp ask bắt buộc theo domain (session identity, xác nhận trước khi xuất report). Phiên sau **không được "tối giản" bỏ cổng này**. Lý do: slug là vĩnh viễn, không sửa được sau khi phát hành và không tái sử dụng kể cả sau khi xoá → một trường đoán sai là sai mãi mãi, và mất luôn khả năng tìm lại link theo tên page/KOL/vị trí.

Cách hỏi:

- **Gộp thành một AskUserQuestion** (tool cho tối đa 4 câu/lần). Thiếu hơn 4 thứ → hỏi 3 thứ quyết định naming trước (lớp mục tiêu · kênh + định danh · chiến dịch/đợt), vòng sau hỏi phần còn lại.
- **Chỉ hỏi thứ THIẾU.** Thứ nào suy chắc chắn được từ câu của user thì không hỏi lại — hỏi lại điều user vừa nói là phiền.
- **Options lấy từ vocab thật, không tự chế**: lớp mục tiêu (3 lớp §4.4) · kênh (bảng §2.3) · thị trường (`config/markets.json` qua `scripts/registry.py`) · chiến dịch (một đợt → có `yymm` / chạy dài → không có).
- **Định danh cụ thể** (tên page / KOL / vị trí poster / đợt gửi — dạng chữ tự do): đọc cột "Định danh cụ thể" trong sổ để lấy các giá trị đã có làm options, giá trị mới user nhập qua "Other". Ghi **tên đầy đủ như trên nền tảng**, không viết tắt.
- **Không bao giờ** tự điền `xx` hay "(chưa rõ)" cho thị trường/định danh để cho đủ ô — `xx` chỉ dùng khi link **cố ý** dùng chung nhiều thị trường. Điền cho đủ ô là cách nhanh nhất làm sổ mất giá trị tra cứu (tiền lệ: link `meta-sale` không đọc ra được thị trường nào).
- Đủ 5 thứ thì **dừng hỏi**. Nhóm "nên có" (ảnh preview, nơi đặt link, số biến thể) → dùng mặc định rồi báo lại trong một câu, không hỏi thêm.

**Rồi mở đúng dòng kênh trong bảng "theo từng loại kênh"** của file quy ước (paid ads · paid search/app · page organic · KOL · website · email · trong app · QR offline · PR/đối tác · link in bio). Dòng đó quyết định 3 thứ mà công thức chung không nói: **chia bao nhiêu link**, **biến thể chứa gì**, và **cạm bẫy đo lường riêng của kênh** (phải nêu chủ động cho user, đây là phần họ không tự biết). Kênh chưa có trong bảng → chọn dòng gần nhất, nói rõ đang suy diễn, và đề nghị bổ sung một dòng vào bảng.

**Xuất ra 3 thứ, mỗi lần:**

- **Bảng điền từng ô của form** theo đúng thứ tự user thấy trên giao diện, kèm giá trị cụ thể (không để user tự suy).
- **Short URL hoàn chỉnh**: `https://<deeplink_host>/dynamic-link/<slug>`.
- **Một dòng cho sổ đăng ký** (cột theo §6 của file quy ước).

**Bốn kiểm bắt buộc trước khi trả bảng:**

| Kiểm | Ngưỡng |
|---|---|
| Độ dài slug | ≤ 30 ký tự (vì `ct` = slug, Apple cắt trên 30) — đếm thật, không ước |
| `ct` + `pt` | Điền cho **mọi link mà kênh có thể chạm người không có app** (email, web, QR, PR, organic, KOL — họ có thể đã gỡ app hoặc chưa từng cài): `ct` = slug, `pt` = `asc_provider_token` từ registry. Chỉ bỏ trống với kênh trong app (`inapp`, `push`). Thiếu `ct` = trắng số install iOS |
| Hành vi iOS/Android | Mục tiêu install thì PHẢI đổi sang "mở trong ứng dụng → store"; mặc định của form là "trong trình duyệt" |
| `utm_campaign` | Đúng mức mà user muốn xem tổng, và **giống nhau** ở mọi link cùng mức. Nhắc rõ hệ quả: thứ gì không có trong `utm_campaign` thì Play Console không tách được |

Kết bảng bằng một câu **đọc số ở đâu**: install thật Android ở Play Console (UTM), install thật iOS ở App Store Connect (Campaigns, theo `ct`), click → đơn → doanh thu ở dashboard của công cụ.

## Mode B — Kiểm cấu hình đã điền

User dán ảnh chụp form hoặc danh sách giá trị → soi theo §5 (danh sách cấm) + 4 kiểm ở Mode A, trả:

1. **Ô nào chặn được việc đo** (thiếu `ct`, hành vi để mặc định browser trong khi mục tiêu là install, thiếu ảnh preview, `utm_campaign` đặt riêng từng link) — nêu trước, kèm hệ quả bằng ngôn ngữ công việc.
2. **Bảng đối chiếu từng ô** đạt/không đạt.
3. **Gợi ý tuỳ chọn** (thống nhất cách viết, gọn tên) — tách rõ khỏi nhóm 1, ghi rõ "không bắt buộc".

**Kiểm ảnh preview bằng công cụ, không phán bằng mắt:** tải URL bằng `curl -A "facebookexternalhit/1.1"` → phải trả `content-type: image/*`; đọc kích thước thật (Pillow) → cần 1200×630, tỉ lệ 1.91. Link chia sẻ Google Drive dạng `/file/d/<id>/view` luôn FAIL (trả trang web) → đổi sang `https://lh3.googleusercontent.com/d/<id>`.

## Năm lỗi hay gặp nhất (nêu chủ động, đừng chờ user hỏi)

1. **Slug là vĩnh viễn, không tái sử dụng kể cả sau khi xoá** → bắt buộc hậu tố `-v1`; đổi slug của link đã phát hành là làm chết mọi creative/poster đã in.
2. **Tham số nối thêm vào cuối short link bị bỏ qua** → mỗi kênh / mỗi biến thể là một link riêng, không có kiểu "một link gắn UTM lúc chạy".
3. **iOS không đo được lượt cài của user chưa có app trong dashboard nội bộ** → `ct` + `pt` là đường duy nhất, đọc ở App Store Connect.
4. **Nhãn attribution là first-touch, một user một nhãn suốt đời** → với link re-engagement/upsell, đơn vẫn quy về link cũ. Đừng để user chấm hiệu quả đợt gửi bằng cột Đơn/Doanh thu; chỉ chỗ đo thay thế (funnel in-app/GA4 theo màn hình đích + holdout nhóm không gửi).
5. **Đích deep link không xác minh được từ ngoài** — web trả 200 cho mọi đường dẫn kể cả đường dẫn bịa. Link nào trỏ vào một tính năng thì bắt buộc nhắc user mở thử trên máy có app trước khi phát hành.

## Sau khi tạo/kiểm

1. **Tự ghi vào sổ** bằng `scripts/dynamic_link_registry.py --add …` — KHÔNG bắt user điền tay, KHÔNG chỉ nhắc "anh ghi vào sheet nhé". Chạy xong báo đã ghi dòng nào.
2. Nhắc user **thử link trên máy có app / không có app / máy tính** trước khi phát hành, và **kiểm thẻ xem trước** nếu link sẽ được chia sẻ.

Chạy `--check <slug>` **trước** khi đưa slug cho user — slug đã tồn tại thì không tạo lại được, kể cả link đã xoá.

### Luật đồng bộ sổ (áp cho mọi lượt, không riêng lúc tạo)

1. **Mọi thay đổi của link → cập nhật sổ trong cùng lượt đó, bằng `--edit`.** Áp cho cả 4 tình huống: user báo đã sửa ô trong Admin · user báo slug thật khác slug đề xuất · đổi trạng thái (`live` → `paused` → `retired`) · đổi đích. Để user phải nhắc "cập nhật sổ đi" = đã trượt.
2. **Sổ phải mirror ADMIN, không phải mirror giá trị mong muốn.** Chưa biết user đã áp hay chưa thì ghi giá trị **đang live** và đưa việc cần sửa vào cột `Ghi chú` — tuyệt đối không ghi giá trị chuẩn rồi coi như đã xong, vì sổ là chỗ người khác tin.
3. **Mode B (kiểm) cũng phải đối chiếu sổ:** link chưa có trong sổ → `--add`; sổ lệch với thực tế → `--edit`. Kiểm mà không đụng sổ = kiểm nửa vời.
4. **Ảnh preview:** ô `Ảnh preview (si)` chỉ chứa **URL thật** (để trống nếu chưa có — sheet tự tô cam ô trống). Tình trạng ảnh ghi ở `Ghi chú` mở đầu bằng `⚠ ẢNH:` (thiếu ảnh, hoặc có ảnh nhưng dưới 1200×630) để lọc ra được danh sách việc cần làm.
5. **Slug đã live thì slug trong sổ = slug live**, không phải slug chuẩn mà lẽ ra nên đặt; phần chuẩn hoá còn lại vẫn làm ở các ô khác, và ghi vào `Ghi chú` là slug kế thừa.
