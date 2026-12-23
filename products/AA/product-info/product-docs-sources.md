# Product Docs — Đường vào tài liệu gốc của sản phẩm

> **Loại:** Product Info
> **Cập nhật:** —
> Chỉ chứa **đường vào** hệ tài liệu sản phẩm, KHÔNG chép nội dung vào repo. Tài liệu do đội sản phẩm cập nhật liên tục; chép về là có ngay hai phiên bản mâu thuẫn.

---

## Điền gì vào đây

| Mục | Giá trị |
|---|---|
| Hệ tài liệu đang dùng | `<Confluence / Notion / hệ nội bộ / ...>` |
| Cách truy cập từ Claude | `<MCP nào, hoặc "chưa nối — đọc tay">` |
| Không gian / thư mục gốc | `<tên + mã>` |
| Quyền cần có | `<chỉ đọc / đọc-ghi>` |

## Bản đồ nhánh tài liệu

| Nhánh | Chứa gì | Khi nào cần tra |
|---|---|---|
| `<vd: đặc tả yêu cầu>` | | `<vd: cần biết màn hình trả phí hiện ra lúc nào>` |
| Event tracking — Google Sheet "[Artasy] Event Tracking_DebugView" (`1mQSE-w34zu5AM7o7yIEWBwRbBMT_FeuvL8x1xG3DLDY`, đọc qua MCP `google-workspace`, quyền đọc) | 17 tab: bảng tổng event theo nền tảng, đặc tả event từng tính năng, đề xuất sửa event. Bản chụp 02/10/2026 + đối chiếu GA4 ở `product-info/event-tracking/`, tóm tắt ở `knowledge-base/product/event-tracking.md` | Cần biết event/tham số nghĩa là gì, hoặc dựng phễu GA4 |
| Thiết kế + kho tranh — Figma `gkeJ9XIqtVCRo6io2FxehV` / `GRJX0y0I6vfrtdB5uGjv4X` và Drive kho tranh `1a_OLUOnrVVUQfJWg9EVmB-kRBI1E3VJO` (chi tiết, mã node, cách đọc: `product-info/design-sources.md`) | UI thật của app, thành phần lẻ, bìa artist; 13 tranh đã kéo về `playable-ads/applovin/_src/` + catalog tranh | Cần dựng ảnh store/playable/creative từ UI hoặc tranh thật của app |

## Quy tắc trích dẫn

Khi dùng một trang tài liệu làm căn cứ trong report, ghi kèm **mã trang + ngày cập nhật của trang đó**. Tài liệu sống thì kết luận dựa trên nó cũng có hạn dùng — không ghi ngày thì sáu tháng sau không ai biết kết luận còn đúng không.
