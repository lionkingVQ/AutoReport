# eUp Operations — Workflow Guide

## Cấu trúc thư mục

```
strategy/                    - File chiến lược (nguồn sự thật duy nhất)
operations/                  - Kế hoạch vận hành (tuần/tháng/quý/năm) — xem operations/README.md
reports/                     - Báo cáo thực thi + chuyên đề — xem reports/README.md
data/                        - Data input
  ├── 01~07-*.md             - Data intake templates (auto-fill bởi /init)
  ├── raw/[role|nguồn]/      - File gốc (Excel, CSV, PDF, DOCX, JSON) - DROP FILE VÀO ĐÂY
  ├── converted/             - File đã convert sang .md (bởi /init hoặc /convert-data)
  ├── operational/           - Data vận hành liên tục + nghiên cứu thứ cấp
  │   ├── product/           - Product metrics, feedback
  │   ├── marketing/         - Channel metrics, campaign data
  │   ├── tech/              - Sprint metrics, uptime, velocity
  │   ├── design/            - Design output, QA data
  │   ├── sales/             - Pipeline, deals, forecast data
  │   ├── hr/                - Headcount, hiring, satisfaction
  │   └── research/[ngôn-ngữ]/ - Nghiên cứu thứ cấp (dùng chung mọi team); ngôn-ngữ ∈ japanese|chinese|korean|english|overall
  │       ├── competitors/   - Phân tích đối thủ cạnh tranh
  │       ├── market-research/ - Nghiên cứu thị trường, ngành
  │       └── user-research/ - Nghiên cứu người dùng, phỏng vấn
  └── feedback-analysis/     - Phân tích feedback, CSAT
decisions/                   - Log quyết định quan trọng
docs/                        - Tài liệu tham khảo (workflow, skill catalog, guide, template, tài liệu tool)
scripts/                     - Script dùng chung (.py/.js) — KHÔNG đặt script trong data/
data/product-wiki/           - Product wiki (overview từng sản phẩm)
```

## Ba loại data

1. **Data chiến lược** (`data/01~07-*.md`): Điền 1 lần khi bắt đầu, dùng cho `/analyze-strategy`
2. **Data vận hành** (`data/operational/[role]/`): Gửi liên tục hàng tuần/tháng bằng `/submit-data`, dùng cho `/end-of-period-review`
3. **Data nghiên cứu thứ cấp** (`data/operational/research/`): File nghiên cứu ngoài (market research, competitor, user research) — convert 1 lần, dùng làm context dài hạn cho strategy và product decisions

## SOP: Xử lý file nghiên cứu thứ cấp (`data/operational/research/`)

**Khi nào dùng folder này:**
- File đến từ nguồn ngoài (Sensor Tower, Japan Foundation, báo cáo thị trường...)
- File do team tự nghiên cứu nhưng không gắn với role cụ thể (competitor audit, user interview...)
- Không phải data vận hành theo chu kỳ tuần/tháng — là reference data tĩnh

**Quy trình chuẩn:**
1. Drop file gốc (xlsx/pdf/csv) vào `data/raw/` trước
2. Convert sang `.md` bằng `/convert-data` hoặc `workspace/convert_xlsx_generic.py`
   - Xuất **toàn bộ sheet**, không bỏ sót
   - Giữ nguyên số liệu, không làm tròn
3. Đặt file `.md` vào đúng `research/[ngôn-ngữ]/[subfolder]`:
   - `competitors/` — phân tích đối thủ, positioning, so sánh sản phẩm
   - `market-research/` — quy mô thị trường, xu hướng ngành, báo cáo ngoài
   - `user-research/` — phỏng vấn người dùng, khảo sát, usability test
4. Tên file: `YYYY-MM-[mô-tả-ngắn]-converted.md`
5. Thêm `## Related Documents` wikilinks vào cuối file (link tới LIONS reports, strategy, và các research liên quan)
6. Xóa file gốc sau khi convert xong (file raw đã backup ở `data/raw/`)

**Không thuộc folder này:**
- `Secondary_report/` ở root — KHÔNG phải folder repo, chỉ dùng làm nơi dump file tạm trên máy local, không commit
- File operational metrics (doanh thu, user metrics) → vào `data/operational/[role]/`
- File đã convert hàng loạt bởi `/init` → `data/converted/` (skill đọc làm context, không xoá)

## Quy trình vận hành

### Khởi động lần đầu (chưa có chiến lược)

**Cách nhanh (recommended):**
1. Bỏ tất cả file data thô (Excel, CSV, PDF, Word...) vào `data/raw/`
2. Chạy `/init`
3. AI tự động: scan → convert → điền 7 templates → phân tích → tạo strategy DRAFT
4. Leaders review draft, chốt → chạy `/import-strategy` để chính thức hóa

**Cách thủ công:**
1. Các leaders tự điền data vào `data/01~07-*.md`
2. Chạy `/analyze-strategy` -> AI phân tích, đề xuất 2-3 options chiến lược
3. Leaders thảo luận và chốt
4. Chạy `/import-strategy` -> lưu chiến lược chính thức vào `strategy/`

### Chu kỳ tuần
1. **Đầu tuần**: `/weekly-plan` -> tạo kế hoạch tuần (tự động đọc strategy)
2. **Hàng ngày**: `/daily-standup` -> cập nhật tiến độ
3. **Cuối tuần**:
   - `/submit-data` -> gửi số liệu thực thi vào `data/operational/[role]/`
   - `/end-of-period-review` -> AI đọc data + plan, phân tích, đề xuất next actions
   - Leaders review, chấp nhận hoặc điều chỉnh

### Chu kỳ tháng
1. **Đầu tháng**: `/monthly-plan` (dựa trên strategy + data tháng trước)
2. **Trong tháng**: `/submit-data` mỗi khi có data mới
3. **Giữa tháng**: `/sync-check` kiểm tra alignment
4. **Cuối tháng**:
   - `/submit-data` -> gửi data tháng
   - `/end-of-period-review` -> review từng team
   - `/cross-team-review` -> review tổng hợp liên team
   - Leaders cùng review, đưa ra next actions cho tháng sau

### Khi cần quyết định chiến lược mới
1. Thu thập data mới vào `data/`
2. Chạy `/analyze-strategy` để AI phân tích và đề xuất
3. Leaders thảo luận và chốt
4. Chạy `/import-strategy` để cập nhật file chiến lược chính thức

### Data Flow tổng quan
```
Leaders gửi data (/submit-data) ──> data/operational/[role]/
                                          │
                                          ▼
                            /end-of-period-review đọc data
                                          │
                                          ▼
                            AI phân tích + so sánh với strategy/
                                          │
                                          ▼
                            Tạo report ──> reports/[weekly|monthly]/
                                          │
                                          ▼
                            Đề xuất next actions
                                          │
                                          ▼
                            Leaders review & chấp nhận
                                          │
                                          ▼
                            /weekly-plan hoặc /monthly-plan cho kỳ tiếp theo
```
