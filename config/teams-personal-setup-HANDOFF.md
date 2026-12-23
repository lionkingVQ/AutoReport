# teams MCP — Microsoft Teams cá nhân qua Microsoft Graph

MCP `teams` cho phép Claude Code **đọc và gửi tin Microsoft Teams** (chat 1:1/nhóm, channel) bằng tài khoản Microsoft **công ty của chính bạn**, qua Microsoft Graph.

Mô hình **zero-setup / dùng chung** (giống `gcal-personal`):
- **Hạ tầng dùng chung, đã commit:** code MCP (`tools/teams-mcp/`), client đăng nhập công khai (`config/teams-oauth-client.json`), script đăng nhập (`scripts/teams_oauth.py`), khai báo `.mcp.json`.
- **Riêng mỗi người, KHÔNG commit:** token (`config/teams-personal-credentials.json`, đã gitignore) — chỉ nằm trên máy bạn, chỉ thấy chat/channel của chính bạn.

---

## A. Thành viên team (1 lệnh)

```powershell
python scripts/teams_oauth.py
```

1. Terminal in một **mã** (đã tự chép vào clipboard) và mở trang `https://login.microsoft.com/device`.
2. Dán mã → đăng nhập **tài khoản Microsoft công ty** → bấm **Accept**.
3. **Restart Claude Code.** Xong — nói với Claude kiểu *"tóm tắt chat Teams hôm nay"*, *"gửi bản báo cáo này vào channel Marketing"*.

Kiểm tra: `python scripts/teams_oauth.py --status` (in tài khoản + quyền đã cấp, không in token) hoặc nhờ Claude gọi `teams_whoami`.

## B. Quyền

Mặc định xin 5 quyền mức người dùng: `User.Read`, `Team.ReadBasic.All`, `Channel.ReadBasic.All`, `Chat.ReadWrite`, `ChannelMessage.Send`. Quyền nào thực sự được cấp là do tenant của công ty quyết định — **`teams_whoami` liệt kê đúng những quyền đã cấp**, đó là nguồn sự thật.

- **Đọc tin trong channel** (`teams_list_channel_messages`, `teams_list_message_replies`) cần quyền thêm `ChannelMessage.Read.All`. Xin bằng: `python scripts/teams_oauth.py --scopes-extra ChannelMessage.Read.All`. Nếu tenant đòi quản trị viên Microsoft 365 duyệt, script báo rõ; khi đó chat 1:1/nhóm vẫn dùng bình thường, channel chỉ đọc được qua chat/họp liên quan.
- **Gửi tin** luôn đòi `confirm:true` (người khác sẽ thấy). `TEAMS_READONLY=true` trong `.mcp.json` khoá hẳn các lệnh gửi/tạo chat.

## C. Nếu tenant chặn client dùng chung

Triệu chứng: bước đăng nhập báo cần quản trị viên duyệt ứng dụng. Nhờ admin Microsoft 365 đăng ký một app (Public client, bật *Allow public client flows*), cấp các quyền delegated ở mục B, rồi ghi `client_id` mới vào `config/teams-oauth-client.json` và commit — từ đó mọi người chạy lại mục A, không phải sửa gì khác. Hoặc chạy riêng: `python scripts/teams_oauth.py --client-id <ID>`.

## D. Hỏng thì xem đâu

| Triệu chứng | Nguyên nhân |
|---|---|
| `teams chưa đăng nhập` | Chưa chạy mục A trên máy này |
| `Microsoft từ chối làm mới phiên` | Token hết hạn/bị thu hồi (đổi mật khẩu, 90 ngày không dùng) → chạy lại mục A |
| 403 ở một lệnh | Thiếu quyền — xem `teams_whoami`, rồi mục B |
| Bước đăng nhập đòi MFA/thiết bị tuân thủ | Chính sách Conditional Access của công ty — làm theo màn hình Microsoft |
