# Data Notes — Phạm vi doanh thu & chi phí của Artasy (AA)

> **Cập nhật:** 10/09/2026 | **Nguồn:** đo trực tiếp trên Power BI BusMetrics ngày 10/09/2026 cho hai kỳ 2026-07 và 2026-08; phạm vi so ngang lấy theo hợp đồng danh mục Leader MKT chốt 26/08/2026 | **Yêu cầu bởi:** Leader MKT - LuongTD
> Đây là phía TRI THỨC của hợp đồng so ngang danh mục; phía khai báo là `config/projects.json` → `projects.AA.metrics_contract`. Cổng V9 của `scripts/products_lint.py` đối chiếu hai bên qua dòng máy-đọc bên dưới và CHẶN khi lệch.

---

## Hợp đồng so ngang — dòng máy-đọc

> `revenue_scope=all` · `cost_scope=all` · `order_definition=so-don-tra-phi-trong-ky` · `currency=VND`
>
> Đổi một trong bốn giá trị thì phải đổi CẢ dòng này và khối `metrics_contract` trong `config/projects.json`. Lệch một bên là bảng danh mục và báo cáo riêng của sản phẩm ra hai con số, cái nào cũng đúng theo nguồn của nó, và không ai thấy bằng mắt.

**Vì sao lấy phạm vi đầy đủ:** cả 13 sản phẩm có Business Metrics đã khai `all`/`all` từ 26/08/2026. Khai khác đi thì `config/portfolio_metrics.json` → `fairness.require_same_declarations` tách AA thành cột riêng và không đặt cạnh sản phẩm nào được.

## `revenue_scope=all` — bốn cấu phần, không giấu cấu phần nào

| Cấu phần | Là gì | AA kỳ 2026-07 (VND) | AA kỳ 2026-08 (VND) |
|---|---|---:|---:|
| **IAP** | mua trong ứng dụng, thanh toán qua App Store / Google Play | 136.029.807 | 143.405.986 |
| **Admob** | doanh thu quảng cáo Admob hiển thị trong ứng dụng | 530.596 | 352.191 |
| **Mobile** | chuyển khoản ngân hàng (nguồn gọi đầy đủ là Purchase Mobile) | 0 | 0 |
| **Web** | doanh thu từ website (nguồn gọi đầy đủ là Purchase Web) | 0 | 0 |
| **Tổng bốn cấu phần** | phạm vi `all` cộng đúng bốn cột trên | **136.560.403** | **143.758.177** |
| Cột `Re` của nguồn | dùng để đối chiếu, KHÔNG dùng để cộng | 136.560.403 | 143.758.177 |

Bốn cấu phần cộng lại khớp cột `Re` từng đồng ở cả hai kỳ (lệch 0,00 VND). Đây là phép đối chiếu bắt buộc: bảng danh mục cộng CẤU PHẦN chứ không đọc cột tổng.

**Gần như toàn bộ doanh thu của AA là IAP** — 99,61% kỳ 2026-07 và 99,76% kỳ 2026-08. Không có kênh chuyển khoản, không có kênh web.

## `cost_scope=all` — bảy khoản, ba tầng hạt khác nhau

| Khoản chi | Nguồn khai ở hạt nào | AA kỳ 2026-07 (VND) | AA kỳ 2026-08 (VND) |
|---|---|---:|---:|
| **ME Ads Install** | sản phẩm × nền tảng × thị trường | 84.372.593 | 58.061.823 |
| **ME Ads Non-Install** | sản phẩm × nền tảng × thị trường | 200.390 | 1.905.045 |
| **Thuế** | sản phẩm × nền tảng × thị trường | 7.089.037 | 5.044.816 |
| **ME Booking** | sản phẩm × thị trường | 8.568.836 | 0 |
| **ME Branding** | sản phẩm × thị trường | 499.000 | 0 |
| **ME Tool** | sản phẩm | 0 | 0 |
| **Lương NS** | sản phẩm | 36.573.087 | 14.999.970 |
| **Tổng bảy khoản** | phạm vi `all` | **137.302.943** | **80.011.654** |

Bốn khoản `ME Booking` · `ME Branding` · `ME Tool` · `Lương NS` **không cộng được qua nền tảng** — nguồn phát cùng một giá trị cho mọi nền tảng của một (ngày × thị trường), cộng ba nền tảng là nhân ba. Số trên đây đọc ở hạt sản phẩm, mỗi kỳ một lần (`scripts/lib/overhead.py`).

## `order_definition` và `currency`

- `order_definition=so-don-tra-phi-trong-ky` — đếm cột `Số đơn` của nguồn, là số đơn trả phí phát sinh TRONG kỳ. Đo được: 593 đơn kỳ 2026-07, 577 đơn kỳ 2026-08.
- `currency=VND` — Business Metrics đã ở VND sẵn, không quy đổi, nên không có bước tỷ giá chen vào giữa. Mọi con số trong file này là VND.

## Chưa chốt: ngưỡng đánh giá Me/Re

**AA CHƯA có ngưỡng Me/Re nào được chốt.** Tỉ lệ đo được là 100,54% kỳ 2026-07 và 55,66% kỳ 2026-08 — ghi ở đây như hai số đo, KHÔNG kèm đánh giá cao hay thấp.

- **Không mượn bảng ngưỡng của sản phẩm khác.** Bảng ngưỡng theo giai đoạn thị trường trong `products/MA/knowledge-base/data-notes/revenue-scope.md` là tham số riêng của sản phẩm đó, dựng trên lịch sử thị trường của nó.
- **Chưa chốt thì không phán trên trang.** In Me/Re như một số đo và nói rõ đo được hay không đo được.
- **Khi nào chốt thì chốt cùng hai chiều còn lại:** `Net Profit` (doanh thu trừ chi phí) và `LTV` proxy (`CR` × `ARPPU`). Một mình Me/Re không kết luận được gì.

## Lưu ý khi đọc số của AA

- **Chưa có file Business Metrics nào trên đĩa.** Toàn bộ số trong file này đọc trực tiếp từ Power BI, chưa qua lượt kéo về `products/AA/Raw Data/Business Metrics/`. Muốn phân tích theo ngày thì phải kéo trước: `python scripts/powerbi_api_pull.py --product AA --start ... --end ...`.
- **Doanh thu iOS và Android đều có**, nhưng phần lượt tải / phễu cửa hàng của cả hai nền tảng đang thiếu nguồn — xem `_note_chua_noi` trong `config/projects.json` → `projects.AA`.
