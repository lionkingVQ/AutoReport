# Hướng dẫn tạo bot trên eUp Chat

Ghi lại ngày 10/11/2026 sau khi dựng thử một bot nhận lệnh `/baocao` và hỏi nhanh CPI/chi phí paid ads. Bot thử đã xoá cùng toàn bộ mã nguồn của nó; tài liệu này chỉ giữ lại **cách tạo bot** và những điều đo được khi chạy thật.

Hướng dẫn gốc của eUp Chat (bản 29/10/2026): "Hướng dẫn dùng Bot trên eUp Chat" — trang artifact của DevOps, cần đăng nhập mới xem được.

---

## 1. Chọn đúng loại

| Cần làm | Dùng | Cần lập trình |
|---|---|---|
| Hệ thống (cron, CI) đăng thông báo vào một nhóm | **URL đăng tin** (Thông tin nhóm → URL đăng tin vào nhóm) | Không, một lệnh `curl` |
| Bot đăng tin vào nhiều nhóm, không đọc gì | Bot **Chỉ đăng tin** | Ít |
| Bot trả lời lệnh `/…`, @nhắc tên, nút bấm | Bot **Nhận tin và trả lời** | Có: một script chạy liên tục |
| Claude/ChatGPT đọc, tóm tắt, soạn tin thay mình | Trợ lý AI (MCP `https://chat.eup.ai/mcp`) | Không |

Trợ lý AI và bot là hai hướng ngược nhau: trợ lý AI làm việc bằng tài khoản của bạn, đồng nghiệp không có gì để @. Muốn người khác gõ `@bot …` và nhận số thì phải là bot **Nhận tin và trả lời**.

---

## 2. Tạo bot (làm trên giao diện, không tự động hoá được)

1. Cài đặt → **Trợ lý AI và bot** → tab **Bot** → **Tạo bot**.
2. Đặt **Tên bot** (hiện trong chat kèm nhãn "bot"). Tên có thể nhiều chữ, ví dụ "thư ký".
3. Chọn **Bot làm gì**:
   - *Chỉ đăng tin*: gửi tin bằng token, không nhận sự kiện.
   - *Nhận tin và trả lời*: rồi chọn **Cách nhận sự kiện**.
4. Cách nhận sự kiện:
   - **Tự lấy qua API** — script hỏi eUp Chat mỗi 30 giây. **Không cần server public**, chạy được trên máy cá nhân. Chọn cái này nếu không có server https.
   - **Gửi tới URL** — cần server có https public, cổng 443 hoặc 8443, không được là IP nội bộ (lỗi `webhook_not_allowed`), phải kiểm chữ ký `X-EUP-Signature`.
5. Bấm **Tạo bot** (có thể hỏi lại mật khẩu hoặc 2FA).
6. **Sao chép token ngay** (dạng `eupbot_…`), chỉ hiện một lần. Mất thì vào trang bot bấm **Đổi token**, token cũ hỏng ngay.
7. Trang sửa bot còn có: **Handle** (`@…bot`, 5–32 ký tự a-z 0-9 _, kết thúc bằng `bot`), danh sách **Lệnh** `/…` (tối đa 50), **Hành động trên tin** (tối đa 10), **Nhật ký gửi** 7 ngày.
8. Bot cá nhân: mỗi người tối đa 10. Bot công ty chỉ admin hệ thống tạo (nhắn DevOps).

## 3. Đưa bot vào nhóm

Bot chỉ đọc và gửi được ở chat mà nó là thành viên, và **không đọc được tin cũ** (chỉ thấy tin từ lúc được thêm).

- Trong nhóm: Danh sách thành viên → **Thêm bot**; hoặc trang bot → **Thêm vào nhóm**.
- Bot cá nhân: chỉ chủ bot thêm được, và chủ bot phải là **admin nhóm** đó. Kênh: admin kênh phải bật "Cho phép bot cá nhân" (mặc định tắt). Nhóm đặt "AI và bot: Tắt" thì không dùng được; "Chỉ đọc" thì bot đọc được nhưng không gửi được (`chat_mcp_read_only`).
- Chủ bot rời nhóm thì bot rời theo; tài khoản chủ bị khoá thì token hỏng.

Kiểm token và xem bot đang ở chat nào (trước khi thêm vào nhóm sẽ trả `[]`):

```bash
curl -s https://chat.eup.ai/bot/v1/chats -H "Authorization: Bot $TOKEN"
```

## 4. Nhận và trả lời tin (kiểu "Tự lấy qua API")

Mặc định bot ở chế độ **riêng tư**: trong nhóm chỉ thấy lệnh `/…`, @nhắc tên, trả lời tin của bot, bấm nút; chat 1-1 thấy mọi tin.

```bash
# chờ tối đa 30 giây; offset = update_id cuối + 1 để xác nhận đã xử lý
curl -s "https://chat.eup.ai/bot/v1/updates?offset=0&timeout=30" -H "Authorization: Bot $TOKEN"
```

Đo được khi chạy thật (10/11/2026):

- Sự kiện đến dạng `{update_id, event_id, type:"message", reason:"mention", chat_id, chat_kind:"group", command, thread, message:{seq, text, sender:{id,name,is_bot}, thread_seq, reply_to_seq, mentioned, …}}`. **`text`, `seq`, `sender` nằm trong `message`**, không phải ở ngoài cùng. `reason` có `mention`, `command`, `private`, `reply`, `thread`, `action`, `webhook`, `reads_all`.
- Tin @nhắc tên đến **nguyên văn** kèm tên bot, ví dụ `@thư ký check budget…`. Tên bot nhiều chữ thì phải cắt cả cụm, không chỉ chữ đầu.
- Mỗi sự kiện chỉ giao **một lần** (đã tính `offset`). Gửi trả lời lỗi thì sự kiện đó mất, người dùng phải gõ lại — nên bắt lỗi gửi và ghi nhật ký.
- Chỉ **một** tiến trình poll cùng lúc, chạy hai bản sẽ lỗi `poll_in_progress` (409). Máy tắt hoặc script dừng là bot ngừng trả lời.

Gửi tin:

```bash
curl -s -X POST https://chat.eup.ai/bot/v1/chats/<chat_id>/messages \
  -H "Authorization: Bot $TOKEN" -H "Content-Type: application/json" \
  -d '{"text": "Xin chào", "reply_to_seq": 70, "client_msg_id": "<UUID>"}'
```

- **`client_msg_id` bắt buộc là UUID.** Chuỗi tuỳ ý (ví dụ `r-123-0`) bị từ chối `400 invalid_input … UUID parsing failed`. Muốn chạy lại không gửi trùng thì sinh UUID v5 từ khoá ổn định của sự kiện.
- `thread_seq` trả lời vào luồng; `reply_to_seq` trả lời một tin; `buttons` tối đa 5 hàng × 4 nút.
- Hạn mức: 20 tin/giây mỗi bot, tối đa **60 tin/phút vào một chat** (`rate_limited` 429).
- Reaction `PUT /bot/v1/chats/<id>/messages/<seq>/reactions/<emoji mã hoá URL>` và "đang xử lý…" `POST /bot/v1/chats/<id>/typing` có trong hướng dẫn; khi thử mình bỏ qua lỗi của hai lệnh này nên **chưa kiểm** chúng có chạy được không.
- Giới hạn độ dài một tin chưa đo; bản thử cắt ở 3.500 ký tự.

## 5. Bảo mật

- Token bot (`eupbot_…`), khoá API (`eupat_…`) và URL đăng tin đều là **mật khẩu**. Không dán vào chat, ticket, commit. Cất trong file gitignore hoặc secret của CI.
- Lộ token: **Đổi token** ngay (hoặc **Xoá bot**, token ngừng ngay), rồi báo DevOps.
- Bot cá nhân đọc được những gì chủ bot và nhóm cho phép; người trong nhóm có bot đều đọc được câu trả lời của bot, nên không để bot trả số nhạy cảm (doanh thu) ở nhóm không đáng tin.
- Xoá bot là vĩnh viễn: bot rời mọi nhóm, token ngừng, tin cũ còn nhưng hiện "Bot đã xoá".

## 6. Gọi bot kiểu hội thoại với Claude

Bot chỉ hiểu từ khoá nếu tự viết luật. Muốn chat tự do như với Claude phải nối sự kiện với một agent AI (hướng dẫn nhắc mẫu `examples/bot-agent-bridge/` trong repo `eup-chat`). Điều cần chốt trước khi làm: Claude chạy bằng quyền của máy nào, chỉ đọc hay được ghi, ai được hỏi (theo `sender.id`), giới hạn thời gian mỗi câu. Chưa làm ở lần này.

## 7. Bài học khi nối bot với số liệu của repo (đo 10/11/2026)

Mã bot đã xoá; nếu dựng lại thì tránh các bẫy này:

- Bộ tính báo cáo tuần (`scripts/biz_weekly/facts.py`) **từ chối dựng** khi tháng chưa kéo phủ hết kỳ và vỡ với sản phẩm chưa có dữ liệu cùng kỳ năm trước. Chặng kéo đúng là `scripts/biz_weekly/run.py` (phủ tuần này, tuần trước, cùng kỳ năm trước, 8 tuần xu hướng); `refresh_data.py` trả mã thoát khác 0 chỉ vì nguồn khác (ASO, review…) trễ, không có nghĩa kéo Power BI lỗi.
- Số paid ads "hôm nay" trong file kéo về **hụt so với Meta thật**: lúc 14:29 file ghi 1,38tr và 14 install, Meta trực tiếp ghi 1,80tr và 36 install; số hôm qua thì khớp. Dùng số trực tiếp cho kỳ có hôm nay, và ghi rõ số chưa chốt.
- Dữ liệu paid ads của nhiều app dừng từ tháng 6–10: tổng "tất cả app" chỉ đúng khi nói rõ cộng được bao nhiêu app.
- Tin gửi ra nhóm bằng bot hiện dưới tên bot, ai trong nhóm cũng đọc được.
