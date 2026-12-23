# Portfolio — tầng danh mục (góc nhìn Manager)

> **Loại:** Product Info
> **Cập nhật:** 21/08/2026
> Nơi duy nhất chứa dữ liệu và báo cáo **SO NGANG NHIỀU SẢN PHẨM**. Mọi thứ ở đây có cột/nhãn mã sản phẩm; không thứ gì ở đây thuộc riêng một sản phẩm.

---

## Vì sao có thư mục này

Dữ liệu của từng sản phẩm sống trong `products/<MÃ>/`. Nhưng có ba loại kết quả **không thuộc sản phẩm nào**:

1. **Số cuộn nhiều sản phẩm** — mỗi dòng có `product_code`, dùng để trả lời "sản phẩm nào đóng góp bao nhiêu".
2. **Dữ liệu vốn đa app từ nguồn** — ví dụ báo cáo Apple Search Ads cấp tài khoản, một file chứa 4 app cùng nhà.
3. **Phép đo chỉ có nghĩa khi nhìn cả nhà** — chồng lấn keyword giữa app anh em, cannibalization nội bộ.

Đặt chúng trong `products/<MÃ>/` là sai ngữ nghĩa, và sản phẩm thứ hai sẽ buộc phải đọc thư mục của sản phẩm thứ nhất — vi phạm luật **KHÔNG MƯỢN**.

## Trong thư mục có gì

| Thư mục | Chứa gì | Ai ghi |
|---|---|---|
| `Raw Data/` | Dữ liệu thô vốn đa sản phẩm (ASA danh mục) | `scripts/asa_portfolio_pull.py` |
| `Audited/` | Kết quả phân tích danh mục đã phân loại | `scripts/asa_portfolio_analyze.py`, `asa_bid_*.py` |
| `data/` | Bảng cuộn số liệu nhiều sản phẩm | `scripts/portfolio_rollup.py` |
| `Reports/` | Báo cáo so ngang | skill phân tích (tên file bắt đầu bằng `portfolio_`) |
| `dashboards/` | Trang nhìn toàn danh mục | skill `visualizer` |

## Luật cứng khi so ngang

Đọc trước khi đặt hai con số của hai sản phẩm cạnh nhau — chi tiết ở `.claude/skills/_shared/product-scope-protocol.md` §5 và hợp đồng máy đọc ở `config/portfolio_metrics.json` (danh mục chỉ số + điều kiện công bằng, dùng chung) cộng `config/projects.json` → `metrics_contract` của TỪNG sản phẩm (định nghĩa doanh thu/chi phí/đơn/tiền tệ — nguồn duy nhất, `products_lint` V9 đối chiếu với tri thức của sản phẩm):

1. **Cùng định nghĩa.** Cùng gọi là "doanh thu" mà một sản phẩm gộp doanh thu quảng cáo trong app, sản phẩm kia không → bảng so vẫn đẹp và **không ai phát hiện bằng mắt**. `portfolio_rollup.py` từ chối gộp hai nhóm định nghĩa khác nhau và nói rõ lý do.
2. **Cùng độ phủ kỳ.** Sản phẩm có data nửa tháng đứng cạnh sản phẩm có data cả tháng là so sai.
3. **Cùng dòng sản phẩm, hoặc ghi chú rõ.** Thước CR/ARPPU của app từ điển và app luyện thi không cùng bản chất.

## Lệnh thường dùng

```bash
python scripts/portfolio_rollup.py --period 2026-05                      # cuộn theo sản phẩm
python scripts/portfolio_rollup.py --period 2026-Q2 --by market          # cắt theo thị trường
python scripts/portfolio_rollup.py --period 2026-05 --group language     # gộp theo ngôn ngữ
python scripts/portfolio_rollup.py --period 2026-05 --products MA,MJ,HA  # chọn sản phẩm
```

Bảng cuộn LUÔN kèm khối "Ghi chú BẮT BUỘC đọc" — sản phẩm nào chưa khai định nghĩa, sản phẩm nào chưa có dữ liệu cho kỳ đó. **Không có dữ liệu ≠ bằng 0**: script để trống và ghi lý do.
