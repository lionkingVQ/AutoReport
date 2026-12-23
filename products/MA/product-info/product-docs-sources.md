# Nguồn tài liệu sản phẩm — Registry đường vào spec gốc

> **Loại:** Product Info
> **Cập nhật:** 30/07/2026 | **Nguồn:** khai báo nội bộ, xác minh trực tiếp từng nguồn

---

Nơi khai **spec gốc** của sản phẩm sống ở đâu và vào bằng đường nào: đặc tả tính năng (SRS), yêu cầu kinh doanh (BRS), tài liệu API, bàn giao. Spec gốc do Product/BA viết, cập nhật theo tiến trình phát triển app — đứng trên mọi mô tả tính năng chép tay trong repo.

File này **product-agnostic**: mỗi dự án lưu tài liệu ở nền tảng khác nhau (wiki nội bộ, Confluence, Notion, Google Docs, GitBook, repo git…). Cấu trúc ở đây là khung chung + danh sách nguồn đang khai. Thêm nguồn mới = thêm một mục theo đúng khung, không sửa gì khác.

## Nguyên tắc dùng — áp cho MỌI nguồn

1. **Chỉ lưu đường đi, không chép nội dung.** Tài liệu sống, người viết cập nhật liên tục — chép về repo là tự tạo bản lệch. Lưu định danh trang (mã/ID/URL) + bản đồ; cần nội dung thì đọc lại tại thời điểm dùng.
2. **Luôn kèm ngày cập nhật của trang** khi trích vào report. Spec đổi thì kết luận cũ có thể hết hạn.
3. **Tài liệu = quy định, không phải hiện trạng.** Trang mô tả tính năng chưa duyệt/chưa ship vẫn nằm trong kho (dấu hiệu: `[TBD]`, "chờ duyệt", "phase sau", "draft"). Muốn biết app thật đang chạy gì → đối chiếu version live, GA4/BigQuery, hoặc hỏi Product.
4. **Số tài chính trong tài liệu là số nội bộ nêu để định hướng** — dùng làm ngữ cảnh, không thay số từ nguồn báo cáo chính thức khi làm report.
5. **Quyền ghi mặc định là không.** Cần sửa tài liệu → qua Product/BA, trừ khi mục nguồn ghi rõ ghi được.
6. **Thiếu credential không phải lỗi repo.** Nguồn nào cần token/tài khoản riêng thì ghi rõ ở mục đó; máy chưa có thì đường đó im lặng, mọi thứ khác vẫn chạy.

## Nguồn đang khai

| # | Nguồn | Sản phẩm phủ | Đường vào | Quyền |
|---|---|---|---|---|
| 1 | Hệ thống tài liệu nội bộ eUp (`baocao.eup.ai`) | Mazii + 8 dự án cùng nhà | MCP `report-dailies`, bộ công cụ `docs_*` | Đọc (Mazii chỉ đọc) |

## Khung khai một nguồn

Mỗi mục nguồn cần đủ 5 phần, không cần dài: **(a)** đường vào + công cụ gọi; **(b)** phạm vi phủ + quyền; **(c)** bản đồ nhánh chính kèm định danh trang ổn định; **(d)** cách trích dẫn vào report; **(e)** giới hạn/credential.

---

## Nguồn 1 — Hệ thống tài liệu nội bộ eUp

### (a) Đường vào

MCP server `report-dailies` (khai trong `.mcp.json`, xác thực bằng biến môi trường `REPORT_DAILIES_TOKEN`). Bốn công cụ:

| Công cụ | Dùng để |
|---|---|
| `docs_list_spaces` | Liệt kê không gian tài liệu + quyền ghi |
| `docs_list_pages` (`space`) | Cây trang của 1 không gian, kèm quan hệ cha–con |
| `docs_search` (`q`) | Tìm toàn văn tiêu đề + nội dung (tiếng Việt có dấu OK) |
| `docs_get_page` (`code`) | Đọc đầy đủ 1 trang theo mã `DOC-xxxx` |

Quy trình: `docs_search` trước → đọc trang khớp nhất bằng `docs_get_page` → trích mã + ngày cập nhật.

### (b) Phạm vi + quyền (trạng thái 30/07/2026)

| Key | Không gian | Số trang | Quyền |
|---|---|---|---|
| `M` | **Mazii** | 165 | Chỉ đọc (giới hạn thành viên) |
| `TJ` | Todaii Japanese | 41 | Ghi được |
| `TSL` | Todaii Supeer Lang | 41 | Ghi được |
| `TG` | Todaii German | 16 | Ghi được |
| `4` | 4English Tech doc | 2 | Ghi được |
| `A` / `H` / `H2` / `M2` | ARTASY / HeyJapan / HeyKorea / MeUp | 0 | Ghi được (đang trống) |

### (c) Bản đồ nhánh chính — không gian Mazii (`M`)

| Nhánh | Mã gốc | Bên trong có gì |
|---|---|---|
| **SRS — đặc tả tính năng** | `DOC-0059` | Paywall `DOC-0086` · Onboarding/First Open `DOC-0081` · Home `DOC-0084` · Tra cứu `DOC-0088` · Dịch `DOC-0082` · Camera `DOC-0096` · Learning `DOC-0094` · In-app Survey `DOC-0085` · Giọng đọc `DOC-0083` · Quảng cáo video `DOC-0089` · Luyện nói AI `DOC-0097` · Token/ngày toàn app AI `DOC-0676` · Tra cứu nhanh `DOC-0688` · Báo lỗi/Góp ý `DOC-0675` · camp 2026 (Wrap Year `DOC-0090`, Điểm danh `DOC-0091`, Linh vật `DOC-0092`, Ramadan `DOC-0093`) |
| **BRS — yêu cầu kinh doanh** | `DOC-0063` | In-app Survey 1-Pager `DOC-0103` · camp MKT Indo `DOC-0104` |
| **Bàn giao công việc** | `DOC-0058` | Module thanh toán & kích hoạt premium `DOC-0153` · luồng thanh toán chuyển khoản `DOC-0154` · Affiliate + các API tích hợp `DOC-0106` |
| **Tài liệu API** | `DOC-0060` | 4 hệ: mazii.net · api.mazii.net · api2.mazii.net · api-conversation.mazii.net (thanh toán, gói premium, điểm danh, Ramadan, sổ tay, cộng đồng) |
| Khác | `DOC-0051` `DOC-0056` `DOC-0057` `DOC-0062` | Database · source code · Mazii AI · quy tắc đặt version |

**Khi nào đọc:** CR/paywall/gói/giá → SRS Paywall + nhánh thanh toán · onboarding/activation → SRS First Open · IAM/push/banner → SRS màn liên quan + camp · tính năng AI, hạn mức, chi phí AI theo thị trường → `DOC-0676` + `DOC-0097` · camp in-app → nhánh camp.

**Event tracking:** tính tới 30/07/2026, bảng đầy đủ chỉ có ở `DOC-0097` mục 8 (Luyện nói AI, "Chưa final") — ~20 event theo tầng phễu, ⭐ cho điểm bắt buộc đo, mỗi event ghi thời điểm bắn + param + nguồn (client GA4 / server) + đối chiếu event cũ. Sự kiện `AI_LLM_Request` log server-side có `tokens_in/out`, `model`, `latency`, `plan_tier`, `market`. Các SRS khác đã kiểm (Paywall, Tra cứu nhanh, Báo lỗi, Onboarding) không có mục tracking; governance event-tracking nằm ở tài liệu nội bộ PO, không có trong không gian này. Cần danh sách event thật đang chạy → đối chiếu GA4/BigQuery.

### (d) Trích dẫn

Mã `DOC-xxxx` ổn định, không đổi khi trang đổi tiêu đề → dùng làm citation, kèm ngày cập nhật trang.

### (e) Giới hạn

Token cá nhân, không commit. Máy chưa đặt `REPORT_DAILIES_TOKEN` thì bộ `docs_*` không hoạt động. Quyền đọc phụ thuộc quyền thành viên của tài khoản gắn token.

---

## Phụ lục — Đường vào theo loại nền tảng

Khi dự án khác (hoặc chính dự án này về sau) lưu tài liệu ở nơi khác, khai thêm một mục nguồn và dùng đường tương ứng:

| Nền tảng lưu doc | Đường vào | Cần gì trước |
|---|---|---|
| Wiki nội bộ có MCP riêng | MCP server của hệ thống đó | Token/tài khoản, khai trong `.mcp.json` |
| Google Docs / Drive | MCP `google-workspace` (`docs_read`, `drive_search`, `drive_list`) | Service account đã có trong `config/` |
| Confluence / Jira | Connector Atlassian | Phải ủy quyền trong phần kết nối của tài khoản trước khi dùng |
| Notion | Connector Notion | Phải ủy quyền trước khi dùng |
| Wiki/handbook công khai, GitBook, trang docs tĩnh | `WebFetch` theo URL | Không cần gì nếu trang công khai |
| Tài liệu nằm trong repo git | Đọc file trực tiếp | Không cần gì |

Nguồn nào chưa ủy quyền thì công cụ không xuất hiện — đó là trạng thái chờ cấp quyền, không phải "không hỗ trợ".
