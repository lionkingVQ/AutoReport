# Hướng dẫn lấy token Meta Ads (READ-ONLY) — cho người không rành kỹ thuật

> **Loại:** Credential setup guide | **Cập nhật:** 13/11/2026 | **Nguồn:** đối chiếu docs Meta Marketing API
> Mục đích: lấy **token chỉ-đọc (`ads_read`)** + **Ad Account ID** để Claude kéo dữ liệu hiệu suất quảng cáo Meta (per-creative, hook/hold/6-sec, retention curve). Toàn bộ là **thao tác bấm/chọn trên web**, không gõ lệnh.

---

## Đọc 30 giây trước khi làm

- Token này **chỉ ĐỌC số liệu** — quyền `ads_read`. Nó **không thể tạo ad, không thể tiêu tiền, không thể sửa campaign** kể cả nếu lỡ lộ. Đây là phần an toàn nhất, tách hẳn khỏi việc tạo ad sau này.
- Anh chỉ cần làm phần **bấm chọn** dưới đây rồi đưa em các thứ ở mục cuối (**Đường 1: 2 thứ**, **Đường 2: 4 thứ**). Phần đổi token dài hạn (Đường 2) + lưu trữ + build, em (Claude/Codex) tự lo.
- Có **2 đường** lấy token. **Đường 1 (System User)** khuyến nghị: token gần như **không hết hạn**, set 1 lần xong, và **KHÔNG cần App Secret** (chỉ cần token + Ad Account ID). **Đường 2 (Graph API Explorer)** nhanh hơn nhưng token sống ~60 ngày, phải làm lại, và **cần App ID + App Secret** để đổi sang token dài hạn.

---

## Phần A — Meta App (làm 1 lần, ~3 phút)

> Đã có app Meta rồi (vd **"Mazii Social Audit"** theo guide trước, hoặc app đã dùng để phát token cũ) → **dùng lại**, bỏ qua Phần A, **không tạo app mới**. Chỉ cần lấy lại App ID/Secret ở bước A4 **nếu đi Đường 2**; Đường 1 không cần App Secret.

1. Vào **developers.facebook.com** → đăng nhập bằng tài khoản Facebook **đang quản lý quảng cáo Mazii**.
2. Góc trên phải **My Apps** → **Create App** → đặt tên (vd `Mazii Ads Analytics`) + email → **Next**.
3. Màn **Use cases**: tick **đúng 1 ô** → **"Measure ad performance data with Marketing API"** (đây là quyền `ads_read` — đọc hiệu suất creative). **KHÔNG** tick các ô khác:
   - ❌ *"Create & manage ads with Marketing API"* = quyền tạo ad (`ads_management`), để dành giai đoạn sau.
   - ❌ *"Create & manage app ads with Meta Ads Manager"* — ghi rõ *"Does not include access to Marketing API"* → không kéo được data.
   - ❌ Threads / Catalog / Messenger / Audience Network / Login... — không liên quan.
   > Nguyên tắc: chọn **ít quyền nhất đủ dùng** (least privilege). Cần thêm về sau Meta cho bật thêm use case bất kỳ lúc nào — không phải "chọn sẵn cho chắc".

   Tiếp → **Business: "I don't want to connect a business portfolio yet"** → **Create app**. App để mặc định **Development mode** — giữ nguyên.
4. *(Chỉ cần cho **Đường 2** — Đường 1 bỏ qua bước này.)* Lấy **App ID** + **App Secret**: menu trái **App settings → Basic**. App ID hiện sẵn; bấm **Show** ở **App secret** (nhập lại mật khẩu FB), copy. → **App Secret là mã tối mật**, chỉ gửi qua kênh nội bộ.

---

## ĐƯỜNG 1 (khuyến nghị) — System User token, gần như không hết hạn

> Điều kiện: Ad Account của Mazii phải nằm trong **Business Manager** (gần như mọi công ty đều có). Nếu là tài khoản quảng cáo cá nhân không thuộc Business → nhảy xuống **Đường 2**.

1. Vào **business.facebook.com** → góc trên chọn đúng **Business (danh mục doanh nghiệp)** của Mazii.
2. **Business Settings** (bánh răng) → cột trái **Users → System users** → **Add** → đặt tên (vd `mazii-claude-bot`), vai trò **Employee** → **Create**.
3. Vẫn ở System user vừa tạo → **Assign assets** → chọn tab **Ad accounts** → tích **tài khoản quảng cáo Mazii** → bật quyền **View performance** (chỉ cần xem, KHÔNG cần Manage) → **Save**.
4. Bấm **Generate new token** → chọn **app** (app có sẵn hoặc vừa tạo ở Phần A — Meta bắt buộc chọn 1 app khi phát token, nhưng **không cần App Secret**) → ở danh sách quyền **chỉ tích `ads_read`** (KHÔNG tích `ads_management`) → **Generate token**.
5. Chuỗi token hiện ra → **copy ngay** (chỉ hiện 1 lần). Đây là token cần đưa em.
6. Token chỉ làm được đúng những quyền đã tích ở bước 4 → muốn thêm quyền về sau thì **phát lại token** (token cũ không tự có quyền mới).

---

## ĐƯỜNG 2 (nhanh, token ~60 ngày) — Graph API Explorer

1. Vào **developers.facebook.com/tools/explorer**.
2. Cột phải ô **Meta App**: chọn đúng app (Phần A).
3. Khung **Permissions** (Add a Permission): tích **`ads_read`** (chỉ vậy, KHÔNG tích `ads_management`).
4. Bấm **Generate Access Token** → cửa sổ FB xin quyền → **đồng ý**.
5. Ô token phía trên hiện chuỗi dài → **copy**. (Token ngắn hạn ~1-2 tiếng — không sao, em tự đổi sang loại dài hạn ~60 ngày.)

---

## Lấy Ad Account ID (cả 2 đường đều cần)

- Vào **Ads Manager** (adsmanager.facebook.com) hoặc **Business Settings → Accounts → Ad accounts**.
- Mỗi tài khoản quảng cáo có mã dạng **`act_XXXXXXXXXX`** (hoặc dãy số). Copy mã này.
- Nếu Mazii chạy **nhiều tài khoản quảng cáo** (theo thị trường/agency) → copy **tất cả** mã, ghi rõ cái nào của thị trường nào.

---

## Cần đưa cho em — chỉ vậy là đủ

**Đường 1 (System User) — 2 thứ:**

1. **Token** (Đường 1 bước 5).
2. **Ad Account ID** — `act_...` (một hoặc nhiều, kèm tên thị trường nếu nhiều).

**Đường 2 (Graph API Explorer) — 4 thứ:**

1. **App ID** (A4)
2. **App Secret** (A4) — gửi qua kênh nội bộ, em lưu `config/` (gitignored, không commit).
3. **Token** (Đường 2 bước 5).
4. **Ad Account ID** — `act_...` (một hoặc nhiều, kèm tên thị trường nếu nhiều).

→ Từ các thứ này em tự: kiểm tra token, đổi sang dài hạn (chỉ Đường 2, cần App ID + Secret), lưu `config/meta-credentials.json`, rồi Codex build MCP read-only đọc per-creative + hook/hold/6-sec. **Anh không phải gõ lệnh nào.**

---

## Lưu ý

- **Token này không tiêu được tiền** (chỉ `ads_read`) → rủi ro thấp. Khi nào sang giai đoạn *tạo ad*, em sẽ hướng dẫn lấy token `ads_management` riêng (có cổng duyệt thủ công).
- Token (và App Secret nếu đi Đường 2) = tối mật → không commit git, không đăng công khai.
- Token có thể mất hiệu lực nếu đổi mật khẩu FB, gỡ app, hoặc bị gỡ quyền trên Ad Account → khi đó làm lại (nhanh).
- Đường 1 (System User) bền hơn hẳn cho tự động hoá lâu dài → nếu chọn được thì ưu tiên.
