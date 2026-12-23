# `Reports/UA/weekly/` — Báo cáo tuần UA (ASO + Paid Ads)

> **Loại:** Output báo cáo định kỳ · **Cập nhật:** 22/08/2026
> Cấu trúc báo cáo **đã khoá**. Hợp đồng cấu trúc: [`.claude/skills/_shared/ua-weekly-report-structure.md`](../../../.claude/skills/_shared/ua-weekly-report-structure.md). Bộ dựng: [`scripts/ua_weekly/`](../../../scripts/ua_weekly/README.md).

---

## Mỗi tuần làm gì

```bash
python scripts/ua_weekly/notes.py --new 2026-W29    # 1. mở sổ ghi chú, điền nội dung tuần
python scripts/ua_weekly/run.py   --week 2026-W29   # 2. dựng + tự kiểm cấu trúc
```

Rồi đăng `Reports/UA/weekly/<tuần>/weekly-ua-report.html` thành Artifact.

## Trong mỗi thư mục tuần có gì

| File | Là gì | Ai điền |
|---|---|---|
| `week-notes.json` | **nội dung riêng của tuần** — thao tác đã làm, sự kiện mùa vụ, mốc dữ liệu, tỷ giá, chiến dịch branding bị loại | **người phân tích điền tay** |
| `aso_slices.json` | số của tab ASO | máy |
| `paid_slices.json` | số của tab Paid Ads | máy |
| `aso_ops.json` · `paid_ops.json` | thao tác (có bản ghi) vs quan sát (suy từ chỉ số) | máy + sổ ghi chú |
| `paid_short.json` | câu vì-sao / hụt-được-ở-đâu từng lát | máy |
| `weekly-ua-report.html` | bản đăng Artifact | máy |

Năm file `*.json` do máy sinh **không sửa tay** — sửa thì lần chạy sau ghi đè, và cổng kiểm không bắt được sai lệch giữa bản HTML và số gốc.

## Ba điều dễ sai nhất

1. **Nội dung tuần KHÔNG đi vào code.** Cần nói thêm gì về tuần này → `week-notes.json`.
2. **"Thao tác đã triển khai" chỉ nhận thứ có bản ghi cài đặt** (giá trị cũ → mới, hoặc dấu vết người thao tác để lại), và bảng phải có cột **Nguồn bản ghi**. Chi tiêu giảm là **quan sát**, không phải hành động.
3. **Ngày mùa vụ phải lấy từ nguồn có ngày và kiểm thứ trong tuần** (kỳ thi tổ chức Chủ nhật, lễ theo thứ). KB ở mức tháng không phải nguồn ngày.
