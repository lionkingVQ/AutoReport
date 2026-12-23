# gcal-personal MCP — Google Calendar cá nhân qua OAuth

MCP `gcal-personal` cho phép Claude Code thao tác **Google Calendar** bằng tài khoản Google **của chính bạn** (không qua connector claude.ai).

Mô hình **zero-setup / dùng chung**:
- **Hạ tầng dùng chung, đã commit trong repo:** code MCP (`tools/gcal-personal-mcp/`), OAuth client (`config/gcal-oauth-client.json`), script đăng nhập (`scripts/gcal_oauth.py`), cấu hình `.mcp.json`.
- **Riêng mỗi người, KHÔNG commit:** token đăng nhập (`config/gcal-personal-credentials.json`, đã gitignore) — chỉ nằm trên máy bạn, chỉ truy cập lịch của chính bạn.

---

## A. Thành viên team (chỉ 1 lệnh)

> Điều kiện: email Google của bạn đã được người quản trị thêm vào **Test users** (xem mục B bước 3). Nếu chưa, báo người giữ project GCP thêm giúp.

```powershell
python scripts/gcal_oauth.py
```

1. Trình duyệt mở ra → **chọn tài khoản Google** bạn muốn dùng lịch.
2. Nếu hiện **"Google hasn't verified this app"** → **Advanced** → **Go to ... (unsafe)**. Bình thường (app nội bộ).
3. Bấm **Continue / Allow** để cấp quyền Calendar.
4. **Restart Claude Code.** Xong — nói với Claude kiểu *"tuần này có lịch gì"*, *"tạo họp thứ 5 lúc 3h"*.

Token của bạn lưu local `config/gcal-personal-credentials.json` (gitignore). Không đụng Google Cloud Console.

---

## B. Người quản trị (làm 1 lần khi dựng, hoặc khi đổi OAuth client)

1. [Google Cloud Console](https://console.cloud.google.com) → tạo/chọn 1 project.
2. **APIs & Services → Library** → enable **Google Calendar API**.
3. **OAuth consent screen** → User Type = **External** → thêm email **mọi thành viên** sẽ dùng vào **Test users** (giữ chế độ Testing là đủ, tối đa 100 user; không cần Google verification).
4. **Credentials → Create credentials → OAuth client ID → Application type = Desktop app** → copy Client ID + Client secret.
5. `python scripts/gcal_oauth.py --init` → dán Client ID + Client secret vào `config/gcal-oauth-client.json`.
6. **Commit** `config/gcal-oauth-client.json` (dùng chung). *(Desktop app: client_secret không phải bí mật thật — an toàn commit trong repo riêng.)*

Thêm thành viên mới về sau = chỉ thêm email họ vào **Test users** (bước 3), họ tự chạy mục A.
