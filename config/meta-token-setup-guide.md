# Hướng dẫn lấy Meta token (FB + Instagram) — cho người không rành kỹ thuật

> **Loại:** Credential setup guide | **Cập nhật:** 21/06/2026 | **Nguồn:** research đối chiếu docs chính thức Meta (workflow wf_3af19474)
> Mục đích: lấy **Page Access Token dài hạn** để Claude đọc **caption + ảnh** post của các Trang/IG **Mazii sở hữu** → tự gắn nhãn Pillar/Topic/Angle. Toàn bộ là **thao tác bấm/chọn trên web**, không gõ lệnh.

---

## Điều cần biết trước (đọc 30 giây)

- Cách này chỉ lấy data **Trang/IG của Mazii** (own). **KHÔNG cần App Review, KHÔNG cần xác minh doanh nghiệp** vì bạn là admin + app để chế độ thử nghiệm.
- **Đối thủ:** Meta không cho đọc caption/ảnh post đối thủ qua API (trừ khi qua App Review + xác minh doanh nghiệp — rất nặng). → phần đối thủ làm thủ công: copy caption + chụp ảnh → đưa Claude đọc.
- Bạn chỉ cần làm phần **bấm chọn** dưới đây rồi đưa em **3 thứ** ở mục cuối. Phần đổi token + lưu trữ em (Claude) tự làm.

---

## Phần A — Tạo Meta App (làm 1 lần, ~5 phút)

1. Vào **developers.facebook.com**, đăng nhập bằng **tài khoản Facebook đang là admin các Trang Mazii**.
2. (Lần đầu) Nếu hỏi xác nhận số điện thoại/email + đồng ý điều khoản → bấm theo cho đến khi vào được khu vực nhà phát triển.
3. Góc trên phải bấm **My Apps** → nút xanh **Create App**.
4. Màn **App details**: nhập **App name** (vd `Mazii Social Audit`) + **App contact email** → **Next**.
5. Màn **Use cases** (đây là bước MỚI của Meta, thay cho việc chọn "App Type" kiểu cũ): chọn ô liên quan **quản lý Trang** — ví dụ **"Manage everything on your Page"** → **Next**. (Ô nào bị làm mờ thì bỏ qua.)
6. Màn **Business**: chọn **"I don't want to connect a business portfolio yet"** (chưa cần kết nối danh mục doanh nghiệp) → **Next**.
7. Bấm **Go to dashboard**. App đã tạo, mặc định ở chế độ **Development** — **giữ nguyên, đừng bật Live**.
8. Lấy **App ID** + **App Secret**: menu trái **App settings → Basic**. App ID hiện sẵn. Bấm **Show** ở ô **App secret** (Meta bắt nhập lại mật khẩu Facebook — bình thường), copy lại. → **App Secret là mã tối mật, không gửi ai ngoài kênh nội bộ, không đăng công khai.**

## Phần B — Thêm người được phép lấy token (nếu cần)

9. Menu trái **App roles → Roles** → **Add People** → thêm tài khoản Facebook của ai cần lấy token (Admin/Developer/Tester đều được). *Chỉ người có vai trò trên app này mới lấy được token khi app ở Development — đây chính là lý do không cần App Review.*

## Phần C — Lấy token qua Graph API Explorer

10. Vào **developers.facebook.com/tools/explorer** (hoặc trong app: **Tools → Graph API Explorer**).
11. Cột phải, ô **Meta App**: chọn đúng app vừa tạo.
12. Ở khung **Permissions** (Add a Permission), tích các quyền:
    - `pages_show_list` (liệt kê các Trang bạn quản lý)
    - `pages_read_engagement` (đọc caption + ảnh + nội dung post của Trang) ← **quyền cốt lõi**
    - *(Nếu làm Instagram)* `instagram_basic`
    - **KHÔNG tích** `read_insights` (mình chỉ cần caption + ảnh để gắn nhãn, không cần số liệu reach/impressions).
13. Bấm **Generate Access Token**. Cửa sổ Facebook bật lên xin quyền → **đồng ý**, và ở màn chọn Trang nhớ **chọn đúng các Trang Mazii** (đừng bỏ chọn).
14. Ô token phía trên hiện ra một chuỗi ký tự dài → **đây là token cần copy** (token ngắn hạn, sống vài giờ — không sao, em sẽ tự đổi sang loại dài hạn).

## Phần D — Cho Instagram (own, nếu làm)

15. IG của Mazii phải là **tài khoản Chuyên nghiệp (Business/Creator)** và **đã liên kết với 1 Trang Facebook**.
    - Liên kết nhanh: Meta Business Suite (**business.facebook.com**) → **Settings → Business assets → Instagram accounts → Add** → đăng nhập IG → chọn Trang FB để gắn.
16. Sau khi liên kết, làm y hệt Phần C nhưng tích thêm `instagram_basic` ở bước 12. Em sẽ tự lấy IG account ID từ Trang → đọc caption + ảnh post IG.

---

## 3 thứ cần đưa cho em (Claude) — chỉ vậy là đủ

1. **App ID** (mục A8)
2. **App Secret** (mục A8) — gửi qua kênh nội bộ, em lưu vào `config/` (gitignored, không commit).
3. **Token ngắn hạn** copy ở mục C14.

→ Từ 3 thứ này em tự: đổi token ngắn hạn → **token dài hạn** → lấy **Page Access Token** (gần như không hết hạn) → lưu `config/` → build/chạy `scripts/meta_extract.py` đọc caption + ảnh. **Bạn không phải gõ bất kỳ lệnh nào.**

---

## Lưu ý

- **Giữ app ở Development mode.** Đừng bật Live (không cần, và bật ẩu có thể làm mất quyền của người chưa có role).
- **App Secret = tối mật** (như private key) → không commit git, không chia sẻ công khai. Token cũng vậy.
- Token có thể mất hiệu lực nếu: đổi mật khẩu Facebook, gỡ app, hoặc bị gỡ quyền admin Trang → khi đó làm lại Phần C (nhanh).
- **Đối thủ:** không lấy qua API. Khi cần phân tích post đối thủ → chụp ảnh + copy caption → đưa Claude đọc/gắn nhãn.
