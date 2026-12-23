---
name: ua-weekly-auto
description: >
  Báo cáo UA TỰ ĐỘNG hàng tuần (Paid Ads) + hàng tháng (ASO) dạng Artifact 2 tầng — tầng TỔNG
  gộp theo nhóm ngôn ngữ cho quản lý, tầng DỰ ÁN chi tiết + action cho từng app. Chạy bán tự
  động trên máy: một lệnh sáng thứ Hai → tự dò khung (CN→ngày-đủ-số, so cùng-thứ-tuần-trước +
  YoY) → kéo data → build lát bằng engine ua_weekly (khung aligned) → AI viết nhận định + đề
  xuất action → render Artifact → publish claude.ai lấy link chia sẻ. Kích hoạt khi user nói
  "chạy report UA tuần", "báo cáo UA tự động", "ua weekly", "report paid tuần này", "chạy ua
  auto", hoặc tới lịch thứ Hai. Bản tháng ASO: "report ASO tháng", chạy tuần cuối tháng. KHÔNG
  kích hoạt cho: phân tích UA sâu một sản phẩm (→ ua-leader); báo cáo danh mục Manager/CMO (→
  scripts/ua_portfolio); kéo data đơn thuần (→ extractor).
---

# UA Weekly Auto — báo cáo UA tự động (Artifact 2 tầng)

Điều phối trọn vòng báo cáo UA. Số + phân tích **tái dùng** engine `scripts/ua_weekly` (KHÔNG
tính lại cách đo); skill này lo KHUNG THỜI GIAN riêng, AI viết nhận định, và publish Artifact.

## Đọc trước khi viết nhận định

- [`_shared/analysis-integrity.md`](../_shared/analysis-integrity.md) — **tám cổng liêm chính**.
  Bắt buộc với skill này vì nó VIẾT NHẬN ĐỊNH TỪ SỐ: Cổng 1 (suy-ra-được trước khi khai
  thiếu), Cổng 3 (preflight trước khi cộng), Cổng 8 (quét dị thường năm nền trước mỗi phép so
  cùng kỳ — chạy `anomaly_scan.py`, đọc dòng "Cửa sổ thực đã đọc" và cảnh báo `⚠️ THỦNG GIỮA`).
- [`_shared/product-scope-protocol.md`](../_shared/product-scope-protocol.md) — phép đổi gốc và
  luật KHÔNG MƯỢN khi đọc lát của từng sản phẩm.

## Nguyên tắc bất di
- **Không bịa số, không so thiếu số.** Khung tự cắt tại NGÀY ĐỦ SỐ; liền kỳ = ĐÚNG các thứ
  tương ứng tuần trước; YoY = cùng ngày năm ngoái. Ô thiếu số ghi "—", không lấy 0.
- **Nhận định bám số.** Mỗi câu AI viết phải truy được về con số trong lát (Δ install/CPI/chi
  tiêu, funnel). Không có bằng chứng → không kết luận nhân quả (chỉ nêu cờ + cách kiểm).
- **Đơn vị tiền:** tầng tổng quy VND (từ ov_slices); tầng dự án giữ đơn vị gốc từng kênh.

## Quy trình (chạy đúng thứ tự)

1. **Xác định mode + focus.** weekly (mặc định) hoặc monthly-aso (tuần cuối tháng, cho ASO đủ số).
   focus = sản phẩm trọng tâm (mặc định app active đầu tiên; đổi bằng `--focus <MÃ>` nếu user nêu).

2. **Chạy pipeline build (có kéo data).** Một lệnh — tự dò khung + pull + build lát + render nháp:
   ```bash
   python scripts/ua_auto/run.py --mode weekly --focus <MÃ> --pull
   ```
   - `--pull` kéo paid+ASO+FX cho MỌI app active để độ tươi hội tụ (bỏ `--pull` nếu vừa kéo xong).
   - Bỏ qua bước dò khi cần ép: `--window 2026-09-06:2026-09-10` (CN:ngày-đủ-số).
   - Monthly ASO: `python scripts/ua_auto/run.py --mode monthly-aso --focus <MÃ> --pull`.
   - Lệnh in **KHUNG** (cur/pop/yoy) + đường dẫn HTML nháp + thư mục lát `<label>`.

3. **Đọc lát + VIẾT PHÂN TÍCH.** Mở `Portfolio/Reports/UA/weekly/<label>/{ov,paid,aso}_slices.json`.
   - Tầng TỔNG (`exec`): 1–3 câu mỗi nhóm ngôn ngữ + 1 câu toàn danh mục — nhóm nào kéo
     install/chi tiêu, CPI đổi ra sao, cờ bất thường (Δ>20% liền kỳ). Bám mẫu số.
   - Tầng DỰ ÁN (`projects`): mỗi app trọng tâm — kênh nào hiệu quả/kém (CPI, install), thị trường
     nào drop, **đề xuất action cụ thể** (tăng/giảm ngân sách kênh X thị trường Y, thử creative,
     kiểm tracking…). App gần như không chi → một câu ngắn, không ép phân tích.
   - Ghi ra JSON: `{"exec":"<html ngắn>","projects":{"<MÃ>":"<html>", ...}}`
     (cho phép thẻ `<b>`, `<ul><li>`; giữ tên chỉ số nguyên văn). Lưu vào
     `Portfolio/Reports/UA/weekly/<label>/analysis.json`.

4. **Render lại kèm phân tích:**
   ```bash
   python scripts/ua_auto/run.py --reuse <label> --analysis Portfolio/Reports/UA/weekly/<label>/analysis.json
   ```

5. **Nghiệm thu nhanh** (không bắt buộc mỗi tuần, nên làm lần đầu): mở HTML bằng browser pane,
   kiểm 2 tab hiển thị, Δ đúng dấu, không ô bịa; hoặc `python scripts/visual_lint.py --html <file>`.

6. **Publish Artifact.** Dùng công cụ Artifact, `file_path` = `Portfolio/Reports/UA/weekly/<label>/ua-auto-report.html`,
   favicon 📊, description một câu. Trả **link** cho user để gửi người khác đọc.

7. **Nhắc lịch thứ Hai (lần đầu, một lần).** Hỏi user có muốn tạo nhắc định kỳ không; nếu có,
   tạo event Google Calendar lặp hàng tuần sáng thứ Hai ("Chạy report UA tuần — gõ /ua-weekly-auto")
   qua MCP `gcal-personal`/`google-workspace`.

## Báo lại user (ngắn)
Link Artifact + 2–3 gạch đầu dòng nổi bật (nhóm/app đáng chú ý, cờ lớn) + mốc "số đến ngày X".
KHÔNG kể quá trình kỹ thuật.

## Ghi chú vận hành
- Snapshot chưa pull thì khung tự lùi về tuần đủ số gần nhất (min độ phủ toàn danh mục) — đúng
  thiết kế; `--pull` làm độ tươi hội tụ (~D-5 do Play install).
- Chi tiết kỹ thuật + cạm bẫy: `scripts/ua_auto/README.md`.
- KHÔNG sửa `scripts/ua_weekly/*` (cấu trúc engine đã khoá); chỉ `scripts/ua_auto/*` + period.py
  (đã thêm chế độ `aln:` bổ sung, không phá cũ).
