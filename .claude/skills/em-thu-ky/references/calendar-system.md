# Lịch team Mazii — Calendar System

> Reference cho em-thu-ky khi nhân sự yêu cầu lên lịch / quản lý sự kiện team. Mỗi bộ phận 1 lịch riêng + 1 màu cố định; thao tác qua MCP `google-workspace`.

---

## 5 lịch team + màu

| `team` (param) | Bộ phận | Màu | colorId |
|----------------|---------|-----|:-------:|
| `social` | Social | vàng | 5 |
| `ua` | UA | xanh dương đậm | 9 |
| `iam` | IAM (In-App Mkt) | xanh lá | 10 |
| `campaign` | Campaign | hồng | 4 |
| `product` | Product | tím | 3 |

Calendar ID đầy đủ + màu: `config/team-calendars.json` (source of truth — MCP tự đọc, portable mọi máy).

## Công cụ (MCP google-workspace)

| Tool | Việc |
|------|------|
| `mcp__google-workspace__calendar_create_event` | Tạo event. Truyền `team` → tự đúng lịch + màu |
| `mcp__google-workspace__calendar_list_events` | Liệt kê event (theo `team` hoặc `time_min`/`time_max`) |
| `mcp__google-workspace__calendar_update_event` | Sửa event (cần `team`/`calendar_id` + `event_id`). Hỗ trợ `all_day: true` (start/end dạng `YYYY-MM-DD`) để chuyển timed ↔ banner cả ngày |
| `mcp__google-workspace__calendar_delete_event` | Xóa event (cần `team`/`calendar_id` + `event_id`) |

### Tạo event — params
- `team`: `social`/`ua`/`iam`/`campaign`/`product` → tự route lịch + màu.
- `summary`: tên event.
- `start`, `end`: RFC3339 `+07:00`, vd `2026-06-21T10:00:00+07:00`. Cả ngày → `all_day: true` + dạng `YYYY-MM-DD`.
- `recurrence`: RRULE cho event lặp, vd `["RRULE:FREQ=DAILY;COUNT=3"]` = 3 ngày liên tiếp.
- Tùy chọn: `description`, `location`, `attendees`, `color_id` (override màu), `time_zone` (mặc định `Asia/Ho_Chi_Minh`).

**Ví dụ** — "lên lịch sale IAM 21/6 10h–22h":
```
calendar_create_event(team="iam", summary="Flash sale 60%",
  start="2026-06-21T10:00:00+07:00", end="2026-06-21T22:00:00+07:00")
```
**Lặp nhiều ngày** — "Vòng quay Social 25–27/6, 7h–8h":
```
calendar_create_event(team="social", summary="Vòng quay nhả vía 60%",
  start="2026-06-25T07:00:00+07:00", end="2026-06-25T08:00:00+07:00",
  recurrence=["RRULE:FREQ=DAILY;COUNT=3"])
```

## Guardrails — quy tắc kích hoạt + chỉnh sửa (BẮT BUỘC)

Lịch team là **outward-facing** (cả team thấy) → thận trọng:

1. **Xác định bộ phận từ context**: nhân sự nói rõ ("sale UA", "campaign…") hoặc skill domain → route thẳng, KHÔNG hỏi thừa.
2. **Bộ phận không rõ** → **AskUserQuestion** hỏi nhóm (social/ua/iam/campaign/product) trước khi tạo. KHÔNG tự đoán, KHÔNG đưa vào lịch primary.
3. **Tạo event**: xác nhận lại nội dung (tên / ngày / giờ / bộ phận) trước khi gọi tool.
4. **Sửa / xóa event**: **BẮT BUỘC AskUserQuestion xác nhận trước** — ảnh hưởng lịch chung, khó hoàn tác. Dùng `calendar_list_events` lấy `event_id` + cho user thấy event sẽ tác động trước khi thực thi.
5. Sau khi tạo/sửa: báo lại **link + tóm tắt** (tên, lịch, thời gian, màu).

## Hạ tầng (để biết — ít khi cần đụng)

- **Service account** `mazii-team-bot@mazii-marketing.iam.gserviceaccount.com` sở hữu 5 lịch. Mọi File/Sheet/Doc/Calendar phải được share cho SA này thì MCP mới đọc/ghi được.
- **Team xem lịch**: cấp quyền (reader/writer) cho email cá nhân → họ Subscribe → bật/tắt từng lịch ở sidebar để **lọc theo bộ phận**, mỗi lịch 1 màu. Thêm người: cấp ACL qua SA (script share dùng `cal.acl.insert`).
- **Email digest hàng tuần**: Apps Script chạy dưới `mazii.support@eupgroup.net`, gửi tổng hợp 7 ngày tới (5 lịch) cho recipients vào thứ 2. Code: `tools/apps-script/weekly-calendar-digest.gs`. **Thêm người nhận**: thêm email vào mảng `RECIPIENTS` rồi Save.

## Mở rộng (thêm bộ phận mới)

1. Tạo lịch mới qua SA (`cal.calendars.insert`).
2. Thêm dòng vào `config/team-calendars.json` (`team` key + `calendarId` + `colorId`).
3. Thêm key vào `enum` trong tool defs của `tools/google-workspace-mcp/src/index.ts` + rebuild (`npm run build`) + restart.
4. Share lịch mới cho team + recipients digest.
