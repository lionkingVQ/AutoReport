# Bẫy khi ghi Google Docs, Sheets, Drive bằng API — Tài khoản dịch vụ của repo

> **Cập nhật:** 28/10/2026 | **Nguồn:** các phiên làm việc năm 2026 (Claude với Leader MKT - LuongTD; mốc có ghi ngày: 23/07–21/10/2026, mỗi mục ghi ngày đo nếu có) + đọc mã nguồn `tools/google-workspace-mcp/src/index.ts`, `scripts/data_sync.py`, `scripts/drive_pull.py`, `scripts/dynamic_link_registry.py` ngày 28/10/2026; §7 thêm ngày 29/10/2026 từ ghi chú phiên 24/10/2026 (xoá tab ẩn của một Sheet)
> **Người xác nhận:** riêng đích Shared Drive (§4) do Leader MKT - LuongTD chốt ngày 23/07/2026. Các mục còn lại là quan sát kỹ thuật của Claude, chưa có người thứ hai kiểm lại.
> Vì sao có file này: MCP `google-workspace` chỉ ghi được chữ trơn, còn các lỗi dưới đây (công thức báo `#ERROR!`, tạo file báo 403, doc không gắn được link) không tự lộ nguyên nhân — mỗi lần gặp lại là mất một vòng mò.

---

## 0. Áp dụng khi nào

- **Đọc khi:** ghi vào Google Docs / Sheets / Drive bằng tài khoản dịch vụ `config/sa-workspace.json` mà MCP `google-workspace` không đủ — cần link, heading, bullet, công thức, định dạng có điều kiện, hoặc tải file lên Drive.
- **Không cần khi:** chỉ đọc, hoặc ghi chữ trơn vào ô / cuối doc (MCP làm được, xem `tools/README.md` mục `google-workspace`). Việc chia sẻ file cho tài khoản dịch vụ: `config/credentials-registry.md`.

**Tra nhanh theo triệu chứng**

| Triệu chứng | Nguyên nhân thường gặp | Xem |
|---|---|---|
| Doc ghi xong không có link bấm được, không có bullet | `docs_append` chỉ nối chữ và heading | §2 |
| Công thức ghi vào Sheet báo `#ERROR!`, hoặc đối số cuối biến mất | Sheet locale `vi_VN`: đối số cách nhau `;`, số thập phân là `,` | §3 |
| 400 `You can't merge frozen and non-frozen columns` | Ô gộp vắt qua ranh giới cột đóng băng | §3 |
| `15/11/2026`, `0%`, `12.12` tự thành ngày / số | `USER_ENTERED` tự phân tích chuỗi | §3 |
| 429 khi xuất PDF từng tab | Hạn mức khoảng 6 yêu cầu/phút | §3 |
| 403 `storageQuotaExceeded` khi tạo file | Tài khoản dịch vụ không có dung lượng My Drive | §4 |
| `APIError` 500 khi mở Sheet | Lỗi tạm của Google | §5 |
| Cần xoá / ẩn tab, hoặc liệt kê tab ẩn của một Sheet | MCP `google-workspace` không có công cụ cho việc này | §7 |

---

## 1. Tài khoản dịch vụ và thư viện

- **Chìa:** `config/sa-workspace.json` → `mazii-team-bot@mazii-marketing.iam.gserviceaccount.com` (project GCP `mazii-marketing`). Scope MCP dùng: `spreadsheets`, `documents`, `drive`, `calendar`. File / Sheet / Doc phải được chia sẻ vai trò **Editor** cho email này thì mới ghi được.
- **Đừng lẫn với chìa cũ:** `config/svc-mazii-community.json` là tài khoản dịch vụ công ty cũ (`id-mazii-content-bot@mazii-community-auto-content…`), dùng cho bot ghi Sheet nội dung cộng đồng. Hai tài khoản khác nhau — Sheet chia sẻ cho tài khoản này thì tài khoản kia không thấy.
- **Thư viện Python:** `gspread`, `google-auth`, `google-api-python-client` đã khai trong `requirements.txt` (`python setup.py` tự cài). `gspread.service_account(filename="config/sa-workspace.json")` có sẵn scope `spreadsheets` + `drive`.

---

## 2. Ghi Google Docs có heading, bullet, link bấm được

**Loại:** Observation | **Độ tin:** 🟡 Likely — chạy thật một lần (ghi chú ngày 21/08/2026); giới hạn của MCP đọc từ mã nguồn ngày 28/10/2026

**Giới hạn của MCP `google-workspace`:**

- `docs_append` chỉ nối chữ vào CUỐI doc. Kiểu đoạn chỉ có `NORMAL_TEXT`, `HEADING_1`, `HEADING_2`, `HEADING_3`; không có bullet, đậm, nghiêng, hyperlink.
- `docs_read` trả chữ trơn (ô bảng nối bằng ` | `), mất link và định dạng. Đừng "đọc cả doc rồi ghi lại" bằng MCP — link và định dạng đang có sẽ mất.

**Cách làm khi cần định dạng** — script Python, scope `documents` + `drive`, Docs API `documents.batchUpdate`, hai lượt:

1. **Lượt 1:** `deleteContentRange` từ index 1 đến `endIndex - 1` (chừa ký tự xuống dòng cuối) để xoá nội dung cũ, rồi `insertText` toàn bộ chữ trơn tại index 1 — MỘT lần.
2. **Lượt 2:** `updateParagraphStyle` (`namedStyleType`) cho heading · `createParagraphBullets` cho bullet · `updateTextStyle` với `link.url` / `bold` / `italic` cho từng khoảng ký tự.

**Hai bẫy khi tính khoảng ký tự và dựng chữ:**

- **Offset tính theo đơn vị UTF-16.** Chữ Việt có dấu ở dạng dựng sẵn (NFC) = 1 đơn vị mỗi ký tự; emoji = 2; chữ Việt dạng tách dấu (NFD) nhiều hơn 1 (chữ "ế" đo ngày 28/10/2026: NFC 1, NFD 3). Chuẩn hoá NFC trước khi tính offset; tránh emoji trong doc ghi theo cách này.
- **Markup lồng nhau:** parser markdown tự viết từng không xử lý `**đậm (*nghiêng*)**` và để sót dấu `*` trong doc. Chạy parser rồi tìm `*` còn sót trong chữ trơn TRƯỚC khi ghi.

---

## 3. Google Sheet có locale `vi_VN`

**Loại:** Observation | **Độ tin:** 🟡 Likely — đo ngày 21/10/2026 trên một Sheet; cùng nguyên nhân đã được mã nguồn của repo ghi lại (`scripts/dynamic_link_registry.py`); kiểu hỏng thứ hai là ghi chú không ghi ngày, chưa đo lại

**Nhận biết:** nhiều Sheet của team tạo bằng giao diện tiếng Việt có `locale = vi_VN`. Đọc bằng `gc.open_by_key(key).locale` (thuộc tính `Spreadsheet.locale` của gspread).

**Công thức ghi qua API** (`values_batch_update` + `USER_ENTERED`; MCP `sheets_write` / `sheets_append` cũng ghi `USER_ENTERED` theo mặc định — chưa đo riêng trên MCP): đối số cách nhau bằng `;`, số thập phân viết `,`.

- `=DATE(2026,11,15)` và `=IF(a>0,"x","y")` báo `#ERROR!`. Phải viết `=DATE(2026;11;15)`, `=IF(a>0;"x";"y")` và `0,15` thay cho `0.15`.
- Kiểu hỏng thứ hai, im lặng hơn: đối số sau dấu phẩy rớt mất — `=IFERROR(x,0)` thành `=IFERROR(x)`, trả ô rỗng khi lỗi mà không báo gì (gặp trên Sheet kế hoạch KPI).
- **Ca có sẵn trong repo:** điều kiện màu ở `scripts/dynamic_link_registry.py` dùng phép nhân dạng `=($G2>30)*($H2<>"")` thay cho hàm nhiều tham số, vì Sheet `vi_VN` đổi dấu phân cách đối số sang `;` và API từ chối công thức viết bằng `,` (chú thích trong mã).
- **Cách xử:** viết công thức kiểu US rồi đổi bằng `fx()` dưới đây (đã chạy thử ngày 28/10/2026 trên 7 ca: chuỗi chứa dấu phẩy, tên tab trong nháy đơn, nháy kép lồng, số thập phân). Giới hạn: số thập phân phải viết `0.15` (không `.15`); chưa xử lý hằng mảng `{…}`.

```python
def fx(formula: str) -> str:
    """Công thức viết kiểu US -> kiểu Sheet locale vi_VN: đối số ';', thập phân ','."""
    out, i, n = [], 0, len(formula)
    while i < n:
        ch = formula[i]
        if ch in "\"'":                       # chuỗi "..." hoặc tên tab '...': giữ nguyên
            j = formula.find(ch, i + 1)
            j = n - 1 if j < 0 else j
            out.append(formula[i:j + 1])
            i = j + 1
        elif ch == ",":
            out.append(";")
            i += 1
        elif ch == "." and i and formula[i - 1].isdigit() and formula[i + 1:i + 2].isdigit():
            out.append(",")
            i += 1
        else:
            out.append(ch)
            i += 1
    return "".join(out)
```

**Bẫy khi dựng tab bằng gspread** (đều đã dính):

- Ô gộp KHÔNG được vắt qua ranh giới cột đóng băng: `ws.freeze(cols=…)` cộng tiêu đề gộp cả hàng → 400 `You can't merge frozen and non-frozen columns`. Chỉ đóng băng hàng.
- `autoResizeDimensions` bỏ qua ô gộp → hàng có ô gộp phải đặt chiều cao bằng tay (ước theo độ dài chữ).
- Điều kiện màu: công thức không dùng dấu `,` hay `.` (khỏi lệ thuộc locale) — so sánh đơn như `=Q5*2<=3`, `=E5<8`. Luật thêm sau nằm TRÊN luật thêm trước; muốn giữ thứ tự thì đặt `index` rõ ràng (như `scripts/dynamic_link_registry.py`: 0, 1, 2).
- Chuỗi chỉ gồm số và dấu (`15/11/2026`, `0%`, `12.12`) bị tự đổi thành ngày / số → thêm dấu nháy đơn đầu chuỗi, hoặc ghi `RAW` (`sheets_write` nhận `value_input_option`; `sheets_append` luôn `USER_ENTERED`).

**Xuất PDF từng tab để soi bố cục:** `https://docs.google.com/spreadsheets/d/<id>/export?format=pdf&gid=<gid>` kèm header `Authorization: Bearer <token của tài khoản dịch vụ>`. Hạn mức khoảng 6 yêu cầu/phút (429) → giãn 12–15 giây giữa các tab. Render PDF → PNG bằng PyMuPDF (`import fitz`); thư viện này CHƯA có trong `requirements.txt` — thêm cùng commit nếu biến thành script. Emoji không hiện trong PDF nhưng hiện trong Sheet.

---

## 4. Drive: tài khoản dịch vụ chỉ ghi được Shared Drive

**Loại:** Observation | **Độ tin:** 🟡 Likely — đo ngày 23/07/2026; repo ghi lại ở `docs/data-lake.md` §4 và `config/data_lake.json`

- **Triệu chứng:** tạo file mới trong **My Drive** → 403 `storageQuotaExceeded` (tài khoản dịch vụ không có dung lượng lưu trữ). Mượn quyền người dùng (`with_subject`) cũng hỏng: `invalid_grant` (Drive, 23/07/2026) và `unauthorized_client` (Gmail, đo ngày 08/10/2026, `config/credentials-registry.md`) — domain `eupgroup` chưa bật domain-wide delegation cho tài khoản này.
- **Cách làm:** chỉ tải lên **Shared Drive** (file thuộc drive chứ không thuộc tài khoản dịch vụ). Cơ chế "chia sẻ file cho tài khoản dịch vụ để SỬA file có sẵn" vẫn dùng được; tạo file mới ngoài Shared Drive thì không.
- **Shared Drive ASO** (đích export screenshot ASO, Leader MKT - LuongTD chốt ngày 23/07/2026): id `0AGbUgfiPhHG4Uk9PVA`. Chuẩn cây thư mục và tên file: `.claude/rules/aso-store-push.md` — không lặp lại ở đây.
- **Cờ API** (`googleapiclient`, scope `drive`): `supportsAllDrives=True` ở mọi lệnh; `files.create` truyền `parents=[<thư mục>]`. Phiên 23/07/2026 dùng đủ bộ `corpora="drive"`, `driveId=<id>`, `supportsAllDrives=True`, `includeItemsFromAllDrives=True` cho lệnh liệt kê và tạo thư mục; `scripts/data_sync.py` (lớp `GDriveStore`, kho `gdrive_shared` khai ở `config/data_lake.json`) và `scripts/drive_pull.py` chạy được với `supportsAllDrives` + `includeItemsFromAllDrives` khi lọc theo thư mục cha. Chép cách gọi từ hai script đó, đừng viết lại từ đầu.
- **Di chuyển / xoá:** di chuyển = `files.update(addParents=…, removeParents=…, supportsAllDrives=True)` — bền hơn xoá rồi tải lại (xoá thư mục từng gặp 404 vì trạng thái đã đổi). Xoá an toàn = `update` với `trashed=True`.
- **MCP `google-workspace`:** `drive_list` và `drive_search` không có tham số `supportsAllDrives`, `corpora`, `driveId` (đọc mã nguồn ngày 28/10/2026); chưa đo xem chúng có thấy nội dung Shared Drive hay không → liệt kê / ghi Shared Drive đi bằng script.

---

## 5. Mở Sheet bằng gspread: lỗi 500 chập chờn

**Loại:** Observation | **Độ tin:** 🟡 Likely — ghi chú không ghi ngày, chưa đo lại

`open_by_key` hay trả `APIError` 500 thoáng qua ở 1–2 lần gọi đầu rồi tự hết. Bọc thử lại 5 lần, nghỉ 3 giây, chỉ với lỗi 5xx (4xx như 403 / 404 là lỗi quyền hoặc ID, thử lại vô ích). Đoạn dưới đã chạy thử ngày 28/10/2026 bằng lớp giả: lỗi 500 hai lần rồi thành công; lỗi 403 dừng ngay ở lần đầu.

```python
import time, gspread

def open_sheet(gc, key, tries=5, wait=3):
    for i in range(tries):
        try:
            return gc.open_by_key(key)
        except gspread.exceptions.APIError as e:
            if e.code < 500 or i == tries - 1:
                raise
            time.sleep(wait)
```

Các hàm mở Sheet hiện có trong `scripts/` (ví dụ `open_sheet` trong `scripts/dynamic_link_registry.py`, `read_sheet_values` trong `scripts/campaign_sheet_fill.py`) gọi một lần, không thử lại.

---

## 6. Chưa có sẵn trong `scripts/`

**Loại:** Observation | **Độ tin:** ✅ Verified — tìm mã trong `scripts/` và `tools/` ngày 28/10/2026

Chưa có script chuẩn cho: (a) ghi Google Doc có định dạng qua Docs API `batchUpdate`; (b) tải ảnh / file lên cây thư mục ASO trong Shared Drive; (c) xuất PDF từng tab Sheet; (d) xoá / ẩn tab Sheet (§7; mẫu duy nhất trong repo là `products/AA/Audited/research/gtm_us_coloring_20261017/_build/build_sheet.py`, xoá tab thừa khi dựng lại Sheet). Các lượt đã làm dùng script tạm, không nằm trong repo. Lặp lại việc nào thì dựng script chuẩn trong `scripts/` cho việc đó; mẫu cho (b) là `GDriveStore` ở §4.

---

## 7. Tab của Sheet: đọc bản công khai, xoá, ẩn

**Loại:** Observation | **Độ tin:** 🟡 Likely — xoá tab làm thật một lần ngày 24/10/2026 (ghi chú phiên làm việc); danh sách công cụ MCP đọc từ mã nguồn ngày 29/10/2026; tên hàm gspread đọc từ mã thư viện, chưa chạy lại bằng gspread

- **Đọc Sheet đang mở xem theo link (không cần chìa):** tải `https://docs.google.com/spreadsheets/d/<id>/export?format=csv&gid=<gid>` bằng `curl` vào một thư mục riêng (mỗi lượt một tab); `format=xlsx` lấy cả sổ, thấy công thức và trạng thái ẩn. Đừng đọc bằng WebFetch: công cụ này chỉ trả bản tóm tắt, có thể lệch so với ô thật (ghi chú 24/10/2026). Danh sách tab đầy đủ kể cả tab ẩn: từ XLSX (`xl/workbook.xml`, thuộc tính `state="hidden"`) hoặc từ Sheets API (`properties.hidden`).
- **MCP `google-workspace` không có thao tác trên tab:** với Sheet chỉ có `sheets_read` · `sheets_write` · `sheets_append` · `sheets_list` — không xoá, không ẩn, không đổi tên, không thêm tab. `sheets_list` trả `name` · `sheetId` · `rows` · `cols` · `index`, không có cờ `hidden` (đọc `tools/google-workspace-mcp/src/index.ts`, bản gộp `server.mjs` khớp). Muốn xoá hoặc ẩn tab thì gọi Sheets API trực tiếp bằng tài khoản dịch vụ (dòng dưới).
- **Xoá / ẩn tab bằng tài khoản dịch vụ:** gọi Sheets API v4 với chìa `config/sa-workspace.json` (tài khoản dịch vụ phải là Editor của Sheet, §1; `google-auth` đã có trong `requirements.txt`). Cách đã dùng ngày 24/10/2026: `google-auth` + `AuthorizedSession`, chạy `python -I`, truyền đường dẫn chìa qua tham số, KHÔNG in nội dung chìa. `spreadsheets.get` để đọc `sheetId`, tên tab và `properties.hidden`; rồi MỘT lệnh `spreadsheets.batchUpdate` gồm các request `deleteSheet` (mỗi request một `sheetId`) — cả lô thành công hoặc cả lô không đổi gì.
  - **Mẫu sẵn trong repo:** `products/AA/Audited/research/gtm_us_coloring_20261017/_build/build_sheet.py` — dựng credentials bằng `google.oauth2.service_account`, lấy tab bằng `spreadsheets().get`, xoá tab thừa bằng request `deleteSheet` trong `batchUpdate`.
  - **Bằng gspread** (`requirements.txt` không ghim bản; máy kiểm cài 6.2.1): `Spreadsheet.worksheets()` liệt kê cả tab ẩn (tham số `exclude_hidden`), `Worksheet.isSheetHidden` đọc trạng thái ẩn, `Worksheet.hide()` / `show()` ẩn / hiện, `Spreadsheet.del_worksheet(ws)` và `del_worksheet_by_id(id)` xoá MỘT tab mỗi lệnh. Muốn xoá cả lô trong một lệnh nguyên tử: `Spreadsheet.batch_update(body)` với nhiều request `deleteSheet`.
  - **Quy trình đã dùng khi xoá:** (1) chụp XLSX công khai của cả sổ; (2) so tập tab ẩn mà API trả với tập tab ẩn trong XLSX, khớp mới xoá; (3) một `batchUpdate` các request `deleteSheet`; (4) tải lại XLSX / CSV công khai: 5 tab còn lại giữ nguyên (SHA256 không đổi), gid đã xoá trả HTTP 400.
  - Xoá tab khó đảo ngược: chỉ làm khi chủ Sheet yêu cầu đích danh. Xem lại nội dung đã xoá: File → Version history của Sheet.
- **Kiểm quyền Editor của tài khoản dịch vụ trên một file:** Drive API `files.get` với `fields=capabilities`, đọc `capabilities.canEdit` (file ở Shared Drive thêm `supportsAllDrives=True`). Đo ngày 24/10/2026 trên một Sheet của team: `true`. Chưa có script chuẩn trong `scripts/` cho việc này.
- Sheet cụ thể đã dùng các thao tác trên: `docs/plan-marketing-agents-rollout.md`.
