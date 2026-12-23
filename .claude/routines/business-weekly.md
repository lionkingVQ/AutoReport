# Routine — Báo cáo kinh doanh tuần (lịch chạy tự động)

> Prompt cho scheduled task cục bộ (máy có khoá Power BI trong `config/`). Hai task cho mỗi nhóm:
> **bản sớm** theo `groups.<nhóm>.schedule` và **bổ sung** theo `groups.<nhóm>.schedule_bo_sung` trong
> `config/routines/biz_weekly.json`. Đăng ký lại trên máy khác bằng `mcp__scheduled-tasks__create_scheduled_task`
> với đúng nội dung hai khối dưới (thay `<nhóm>` và `<thư mục repo>`).
>
> **Chạy không cần duyệt** (Leader MKT yêu cầu 28/09/2026): phần máy gói trong ba lệnh cố định của
> `scripts/biz_weekly/routine.py`, được cho phép sẵn trong `.claude/settings.json` cùng quyền ghi
> `Portfolio/Reports/Business/`, tool Artifact, skill visualizer / business-weekly. Prompt cấm mọi lệnh shell khác —
> thêm một lệnh ngoài danh sách là lượt chạy lại dừng chờ người bấm.
>
> Vì sao hai task (Leader MKT chốt 28/09/2026): chạy sáng Thứ 2 ngay sau tuần Chủ nhật → Thứ 7, nhưng
> `User tổng` của nguồn trễ ~1 tuần (đo 28/09/2026: 6/7 ngày mới về ~25%). Thứ 2 ra bản sớm với user /
> %CR / CPI để trống; task bổ sung hằng sáng dựng lại bản đủ khi nguồn về đủ user.

## Prompt — bản sớm (Thứ 2)

```
Làm việc trong repo tại <thư mục repo> (thư mục làm việc của phiên). Chạy skill business-weekly cho
nhóm <nhóm> (config/routines/biz_weekly.json), tuần vừa xong theo week_start của nhóm.
Lượt chạy tự động: không hỏi session identity — "Yêu cầu bởi" = requested_by của nhóm; chế độ
"Chỉ Claude"; không AskUserQuestion. Tiếng Việt có dấu, gọi "bạn", xưng "tôi"; chỉ báo kết quả.
QUY TẮC CHẠY KHÔNG CẦN DUYỆT (bắt buộc): lệnh shell DUY NHẤT được dùng là
`python scripts/biz_weekly/routine.py …` đúng như các bước dưới (không cd, không nối lệnh bằng && hay ;,
không grep/ps/python -c, không Monitor). Đọc số bằng tool Read trên các file routine.py in ra (khung,
facts, rà số). Ghi báo cáo bằng tool Write vào Portfolio/Reports/Business/. Không cần gì khác.
1. python scripts/biz_weekly/routine.py start --group <nhóm> --mode ban-som
2. python scripts/biz_weekly/routine.py wait --group <nhóm> — lặp lại đúng lệnh này tới khi in "XONG"
   (bước kéo quảng cáo có thể mất vài giờ). Mã ≠ 0 → dừng, KHÔNG dựng báo cáo, thông báo 1 dòng lý do.
3. Mã 0: Read khung <nhóm>_draft.md (+ facts/rà số khi cần), viết báo cáo theo SKILL.md (không chạy
   The Evil; mọi số lấy từ facts). Facts có `_ban_som` → giữ khối "BẢN SỚM", KHÔNG nhận định dựa trên
   User tổng / %CR / CPI tuần này, phân rã đọc theo Số đơn × ARPPU. Write vào
   Portfolio/Reports/Business/all_business_all_<YYYYMMDD>_weekly-<slug>_<tuần>.md.
4. python scripts/biz_weekly/routine.py finish --group <nhóm> --report <file vừa ghi> — báo lint lỗi thì
   sửa file bằng Write rồi chạy lại finish.
5. Gọi skill visualizer. Artifact action read trên link "đăng lên" mà finish in ra, rồi Artifact publish
   file trang finish in ra với url đó.
6. KHÔNG commit, KHÔNG gửi cho ai. Thông báo: có phải bản sớm không + 3–5 ý chính + đường dẫn file + link
   trang + "Câu hỏi chờ Leader MKT" (nếu có).
```

## Prompt — bổ sung (hằng sáng, trừ Thứ 2)

```
Làm việc trong repo tại <thư mục repo> (thư mục làm việc của phiên). Lượt tự động bổ sung báo cáo
kinh doanh tuần nhóm <nhóm> (skill business-weekly). Không hỏi session identity, chế độ "Chỉ Claude",
không AskUserQuestion. Tiếng Việt có dấu, gọi "bạn", xưng "tôi"; chỉ báo kết quả.
QUY TẮC CHẠY KHÔNG CẦN DUYỆT (bắt buộc): lệnh shell DUY NHẤT được dùng là
`python scripts/biz_weekly/routine.py …` đúng như các bước dưới (không cd, không nối lệnh bằng && hay ;,
không grep/ps/python -c, không Monitor). Đọc số bằng tool Read trên các file routine.py in ra (khung,
facts, rà số). Ghi báo cáo bằng tool Write vào Portfolio/Reports/Business/. Không cần gì khác.
1. python scripts/biz_weekly/routine.py start --group <nhóm> --mode bo-sung
2. python scripts/biz_weekly/routine.py wait --group <nhóm> — lặp lại tới khi in "XONG".
   Mã 10 (không có bản sớm chờ) hoặc 3 (user vẫn chưa về đủ) → dừng, KHÔNG sửa file nào, thông báo đúng
   1 dòng. Mã khác 0 → dừng, thông báo 1 dòng lý do.
3. Mã 0 = đã có số đủ. Read khung + facts mới, viết lại báo cáo tuần đó theo SKILL.md (bỏ khối "BẢN SỚM";
   giờ được đọc User tổng / %CR / CPI và phân rã User × CR × ARPPU), Write ĐÈ đúng file báo cáo tuần đó
   trong Portfolio/Reports/Business/.
4. python scripts/biz_weekly/routine.py finish --group <nhóm> --report <file>.
5. Gọi skill visualizer; Artifact read rồi publish đè lên link finish in ra.
6. KHÔNG commit, KHÔNG gửi cho ai. Thông báo: "đã bổ sung bản đủ tuần <tuần>" + điều gì đổi so với bản
   sớm (nhất là nhận định dựa trên User / %CR / CPI) + link.
```
