# `Raw Data/` — Dữ liệu thô

> **Trạng thái:** ⬜ CHƯA ĐIỀN — khung mẫu
> **Loại:** Data layer
> Thư mục này **rỗng có chủ ý**. Đây là nơi đổ dữ liệu thô của sản phẩm bạn.

---

## Nguyên tắc

- **Không sửa file trong đây.** Cần biến đổi thì ghi bản mới sang `Audited/` hoặc `Reports/`.
- Nhận dữ liệu mới → làm theo `.claude/rules/commands-cookbook.md` §"Khi nhận data mới".
- Cần metric nào → tra [`knowledge-base/data-notes/data-registry.md`](../knowledge-base/data-notes/data-registry.md) trước khi kết luận "không có dữ liệu". Bảng đó **sinh tự động từ đĩa**: `python scripts/data_registry_scan.py`.

## Khung thư mục đã dựng sẵn

| Thư mục | Đổ gì vào |
|---|---|
| `Business Metrics/` | Bảng chỉ số kinh doanh theo tháng (doanh thu, chi phí, người dùng, chuyển đổi) |
| `UA/ASO/App Store Connect/` | Export phân tích iOS |
| `UA/ASO/Play Console/` | Export lượt cài, lưu lượng cửa hàng, từ khoá Android |
| `UA/Paid Ads/` | Export chi tiêu quảng cáo từng kênh |
| `Social Data/` | Export bài đăng mạng xã hội |
| `Market Metrics/` | Dữ liệu thị trường, đối thủ |
| `GA4/` | Dữ liệu hành vi kéo từ BigQuery |
| `FX/` | Tỉ giá (script tự sinh) |

Thư mục nào chưa dùng thì để nguyên — không xoá, vì script tìm theo đường dẫn này.

## Chưa có dữ liệu thật để thử?

Xem [`docs/mau-du-lieu/`](../docs/mau-du-lieu/) — vài file mẫu tí hon đúng định dạng, số liệu hoàn toàn bịa, để chạy thử pipeline.
