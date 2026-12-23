# Reports (gốc repo) — báo cáo KHÔNG thuộc sản phẩm nào

> **Loại:** Product Info
> **Cập nhật:** 22/08/2026
> Chỉ chứa báo cáo của dữ liệu **scope=global**. Báo cáo của một sản phẩm nằm ở `products/<MÃ>/Reports/`; báo cáo so ngang nhiều sản phẩm nằm ở `Portfolio/Reports/`.

---

## Vì sao có thư mục này

Repo quản lý một **danh mục sản phẩm**, nên mặc định mọi báo cáo đều thuộc về một sản phẩm và sống trong cây của sản phẩm đó. Nhưng có một loại kết quả không thuộc về sản phẩm nào **và cũng không phải so ngang sản phẩm**: đo **xã hội của một thị trường** — thị trường đó đang quan tâm gì, tin gì đang chạy, chủ đề nào đang nóng.

Bảng xu hướng thị trường không có cột sản phẩm nào để đặt. Ép nó vào `products/<MÃ>/` là sai ngữ nghĩa và buộc sản phẩm thứ hai phải đọc thư mục của sản phẩm thứ nhất — vi phạm luật **KHÔNG MƯỢN**. Đặt vào `Portfolio/` cũng sai: nơi đó dành cho thứ **có** cột mã sản phẩm (số cuộn nhiều app, chồng lấn keyword giữa app anh em).

## Nhánh nào được phép nằm ở đây

Khai trong `config/data_scopes.json` → `global_output_dirs`. Chưa khai thì bộ giải đường dẫn **báo lỗi**, không đoán — để vùng gốc không lặng lẽ thành bãi chứa báo cáo vô chủ.

| Nhánh | Chứa gì | Ai ghi |
|---|---|---|
| `Research/<market>/<YYYY>/<MM>/` | Báo cáo xu hướng thị trường theo từng thị trường + bản gộp `global` | `scripts/market_trends_build.py` |

Dữ liệu thô tương ứng: `Raw Data/Market Trends/` (họ dữ liệu khai `scope: global`). Bảng đã phân loại: `Audited/market-trends/`.

## Luật cứng

1. **Vẫn phải khai trường `Sản phẩm` trong header** — ghi rõ *"Không thuộc sản phẩm nào — đo xã hội của thị trường"*. Vị trí thư mục nói lên điều đó, nhưng file bị copy ra ngoài (dán vào chat, gửi qua Drive) là mất thông tin vị trí; báo cáo không nói nó thuộc về đâu là báo cáo vô chủ.
2. **Không đặt báo cáo của một sản phẩm vào đây.** Thấy tên sản phẩm trong kết luận nghĩa là báo cáo đó thuộc `products/<MÃ>/Reports/`.
3. **Không so số giữa hai sản phẩm ở đây.** Việc đó có nhà riêng: `Portfolio/` (đọc `Portfolio/README.md` trước).

## Cách ghi từ script

```python
from product import shared_reports_dir, shared_audited_dir
shared_reports_dir("Research", "jp", "2026", "08", ensure=True)   # Reports/Research/jp/2026/08
shared_audited_dir("market-trends", ensure=True)                  # Audited/market-trends
```

Bản Node song chiếu: `sharedReportsDir()` / `sharedAuditedDir()` trong `scripts/lib/product.mjs`.
