# Hướng dẫn lấy token TikTok Ads (READ-ONLY) — cho người không rành kỹ thuật

> **Loại:** Credential setup guide | **Cập nhật:** 24/06/2026 | **Nguồn:** đối chiếu docs TikTok Marketing API (business-api.tiktok.com)
> Mục đích: lấy **token chỉ-đọc** + **Advertiser ID** để Claude kéo dữ liệu hiệu suất quảng cáo TikTok (per-campaign / per-ad: spend, impression, click, CPI, CTR, conversion, video view). Toàn bộ là **thao tác bấm/chọn trên web**, không gõ lệnh.

---

## Đọc 30 giây trước khi làm

- Token này **chỉ ĐỌC số liệu** — không thể tạo ad, không thể tiêu tiền, không thể sửa campaign kể cả nếu lỡ lộ. Đây là phần an toàn nhất.
- Anh chỉ cần làm phần **bấm chọn** dưới đây rồi đưa em **4 thứ** ở mục cuối. Phần lưu trữ token + build đầu nối, em (Claude/Codex) tự lo.
- Điều kiện: anh đang quản lý quảng cáo Mazii qua **TikTok Ads Manager / Business Center** (tài khoản chạy ads hiện tại là đủ).

---

## Phần A — Tạo TikTok Developer App (làm 1 lần, ~5 phút)

1. Vào **business-api.tiktok.com** → góc trên phải **Login** bằng tài khoản TikTok **đang quản lý quảng cáo Mazii** (cùng tài khoản vào Ads Manager).
2. Vào **My Apps** → **Create an App**.
3. Điền:
   - **App name:** vd `Mazii Ads Analytics`
   - **App description:** vd "Read ad performance data for internal marketing analysis"
   - **Advertiser redirect URL:** điền tạm `https://localhost/callback` (chỉ để khởi tạo — em xử lý phần còn lại). Nếu bắt buộc domain thật, dùng `https://mazii.net/callback`.
   - **Category:** chọn *Analytics* / *Reporting*.
4. Mục **Scope of permission** — tick **đúng các ô CHỈ-ĐỌC**, KHÔNG tick ô tạo/sửa ad:
   - ✅ **Ad Account Management** (đọc thông tin tài khoản)
   - ✅ **Reporting** (đọc báo cáo hiệu suất — đây là phần quan trọng nhất)
   - ✅ **Campaign / Ad Group / Ad** ở mức *Read* nếu có tách riêng
   - ❌ **KHÔNG** tick các quyền có chữ *Create / Edit / Manage* (tạo/sửa/chi tiền) — để dành giai đoạn sau.
   > Nguyên tắc: chọn ít quyền nhất đủ dùng (least privilege).
5. **Submit** → app vào trạng thái review. Đa số scope read được duyệt nhanh (đôi khi tự động). Sau khi duyệt, vào lại app lấy **App ID** + **App Secret** ở phần **Basic Information**.

---

## Phần B — Cấp quyền (Authorization) để lấy token

1. Trong trang app vừa tạo → tìm nút **Authorize / Add to Business Center** (TikTok hiển thị link ủy quyền dạng `https://business-api.tiktok.com/portal/auth?...`).
2. Bấm vào link → TikTok hỏi chọn **Advertiser account** nào cho phép app đọc → tick **tài khoản quảng cáo Mazii** (chọn tất cả nếu chạy nhiều thị trường) → **Confirm / Authorize**.
3. Sau khi đồng ý, trình duyệt chuyển sang URL redirect và đính kèm **`auth_code=...`** trên thanh địa chỉ. **Copy nguyên cả đường link đó** (hoặc riêng đoạn `auth_code`) đưa em — em sẽ tự đổi `auth_code` thành **access token dài hạn**.
   > Lưu ý: `auth_code` chỉ sống ~10 phút và dùng được 1 lần. Lấy xong gửi em ngay trong phiên.

---

## Lấy Advertiser ID (bắt buộc)

- Vào **TikTok Ads Manager** → góc trên phải, gần tên tài khoản có dãy số **Advertiser ID** (dạng ~19 chữ số), hoặc vào **Business Center → Advertiser accounts**.
- Nếu Mazii chạy **nhiều tài khoản** (theo thị trường) → copy **tất cả**, ghi rõ ID nào của thị trường nào.

---

## 4 thứ cần đưa cho em — chỉ vậy là đủ

1. **App ID** (Phần A bước 5)
2. **App Secret** (Phần A bước 5) — gửi qua kênh nội bộ, em lưu `config/` (gitignored, không commit).
3. **Đường link redirect chứa `auth_code`** (Phần B bước 3) — gửi em ngay trong vòng 10 phút sau khi bấm Authorize.
4. **Advertiser ID** (một hoặc nhiều, kèm tên thị trường nếu nhiều).

→ Từ 4 thứ này em tự: đổi `auth_code` → access token, kiểm tra token, lưu `config/tiktok-credentials.json`, rồi Codex build đầu nối read-only đọc per-campaign / per-ad (spend, CPI, CTR, CR, video view). **Anh không phải gõ lệnh nào.**

---

## Lưu ý

- Access token TikTok Marketing API **không hết hạn** sau khi đổi từ `auth_code` (chỉ mất hiệu lực nếu gỡ app hoặc gỡ quyền) → set 1 lần dùng lâu dài.
- App Secret + token = tối mật → không commit git, không đăng công khai.
- Token này không tiêu được tiền (chỉ read) → rủi ro thấp. Khi nào sang giai đoạn *tạo ad*, em hướng dẫn lấy quyền `management` riêng (có cổng duyệt thủ công).
- Nếu app bị TikTok để pending review lâu → báo em, có đường lấy token tạm qua Sandbox để test trước.
