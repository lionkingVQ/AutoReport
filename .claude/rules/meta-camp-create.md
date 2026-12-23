---
paths:
  - "scripts/meta_ads_create_campaign.py"
  - "scripts/meta_claude_*.py"
  - "products/*/product-info/ua-campaign-specs/**"
---

# Lên camp Meta (người tạo = `claude`) — luật của người yêu cầu, KHÔNG hỏi lại

> Ghi 02/11/2026 theo yêu cầu của người dùng sau lần lên camp Meta đầu tiên của Claude (02/11/2026) ("từ lần sau … lưu lại và làm theo").

**Khi user nhờ "lên camp Meta":** tạo bằng `python scripts/meta_ads_create_campaign.py --spec <bản khai> --apply` (khuôn: file `us_ios_*.json` mới nhất trong `products/<MÃ>/product-info/ua-campaign-specs/`). MCP `meta-ads` chỉ-đọc, không dùng để tạo.

1. **BẬT cả ba tầng — campaign, adgroup, ad — và cho chạy luôn, KHÔNG đặt giờ bắt đầu.** Script tạo PAUSED rồi tự bật ACTIVE ở bước cuối (ad → ad set → campaign). Chỉ thêm `--no-activate` khi user nói rõ "để nháp/chưa bật".
2. **Ngân sách theo lời user:** "mỗi adgroup X" → bản khai `"budget_level": "adset"` + `daily_budget_vnd` ở từng ad set (campaign không đặt ngân sách); "camp budget X" → `daily_budget_vnd` ở gốc bản khai. Meta đòi bid strategy ở tầng ad set khi ngân sách ở ad set — script đã xử lý.
3. **Tên camp:** `{Thị trường}_{MÃ}_{nền tảng}_claude_{ngày/tháng}` (chứa `_claude_` để vào report riêng).
4. **Creative:** mỗi thư mục Drive user chỉ định = 1 ad set, mỗi video = 1 ad; tên ad set theo lời user (vd `Night ver`, `Day ver`). Chỉ lấy đúng thư mục user nêu. Ad tạo ra **bật cùng các tính năng cải thiện creative (Advantage+ creative) như ad mẫu** `text_from_ad` — user chốt 02/11/2026; script sao các tính năng OPT_IN riêng lẻ (13 tính năng ở ad mẫu hiện tại), bỏ mục gộp `standard_enhancements` vì Meta ngừng nhận.
   **"Chọn creative tốt nhất":** xếp theo Install + CPI của chính thị trường đang lên (ad ≥ 30 Install mới tin), rồi khai ad set `"existing_ads": [<ad_id>…]` — script lấy lại video của ad đã chạy (không cần thư mục Drive), `text_from_ad` = ad thắng nhất để chữ + tính năng giống bản đã thắng (02/11/2026 → camp 5/11).
5. **Report:** camp có `_claude_` tự vào mục "## 4. Camp do Claude lên" của report hằng ngày (`scripts/meta_claude_daily_report.py`) với Action tiếp theo cụ thể (bật/tắt camp/ad set/ad do chỉ số nào vượt ngưỡng, tăng ngân sách lên bao nhiêu và vì sao). Ngưỡng cố định ở `scripts/meta_claude_camp_report.py` (CPI > 130% mốc · ≤ 90% mốc · Tần suất > 2.5 · chi < 50% / > 125% ngân sách · ≥ 2× ngân sách mà 0 Install).
