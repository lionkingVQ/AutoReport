# Hướng dẫn Upload Data

## 3 bước

1. Bỏ file gốc (xlsx, docs, csv, pdf) vào `data/raw/`
2. Chạy `/convert-data` (hoặc `/init` nếu lần đầu)
3. Trả lời câu hỏi phân loại → file tự vào đúng folder

## Bảng tham khảo

| Tôi có file... | Ví dụ | Chọn loại | Folder đích |
|----------------|-------|-----------|-------------|
| Bảng số liệu, metrics | Ad spend, DAU, revenue Excel | 📊 Số liệu thô | `data/operational/[role]/` |
| Kế hoạch tuần/tháng/quý | Weekly plan, campaign plan | 📋 Kế hoạch | `operations/[kỳ]/` |
| Báo cáo đã viết sẵn | Monthly review docs, QBR | 📝 Báo cáo | `reports/[kỳ]/` |

## Chi tiết routing

### Số liệu thô (theo role)

| Role | Folder |
|------|--------|
| Product | `data/operational/product/` |
| Marketing | `data/operational/marketing/` |
| Tech | `data/operational/tech/` |
| Sales | `data/operational/sales/` |
| HR | `data/operational/hr/` |
| Design | `data/operational/design/` |

### Kế hoạch & Báo cáo (theo kỳ)

| Kỳ | Kế hoạch vào | Báo cáo vào |
|----|-------------|-------------|
| Tuần | `operations/weekly/` | `reports/weekly/` |
| Tháng | `operations/monthly/` | `reports/monthly/` |
| Quý | `operations/quarterly/` | `reports/quarterly/` |
| Năm | `operations/yearly/` | `reports/yearly/` |

## Lưu ý

- File gốc **LUÔN** giữ trong `data/raw/` — không xóa
- Upload lại file trùng tên → sẽ được hỏi ghi đè
- `reports/` cũng nhận báo cáo AI tự tạo từ `/end-of-period-review`
- Sau convert: commit + push ngay

## Related Documents
- [[CLAUDE.md]] — Quy tắc File Output Rule (Rule 3)
- [[data/README.md]] — Cấu trúc folder data
- [[operations/README.md]] — Cấu trúc folder kế hoạch
- [[reports/README.md]] — Cấu trúc folder báo cáo
