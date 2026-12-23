# Intake UI Assets — Nguồn ảnh chụp UI app thật

> Reference cho **designer-aso**: lấy ảnh chụp màn hình UI app thật để composite vào device frame. PHƯƠNG PHÁP + folder quy ước — không chứa data brand.

---

## Vì sao quan trọng

Screenshot ASO = **caption brand + UI app THẬT**. Ảnh UI là phần "show app thật" (anti-pattern: generic stock / over-promise). Đây là **đầu vào quyết định chất lượng** và là **blocker chính** nếu thiếu.

---

## Folder quy ước (trong brand pack — product-agnostic)

```
products/<MÃ>/product-info/app-ui/
├── README.md                 # hướng dẫn đặt tên + tỉ lệ (Codex tạo)
├── shared/                   # ảnh UI dùng chung mọi market (UI English / icon-led)
│   ├── search-voice.png
│   ├── jlpt-test.png
│   └── ...
├── vi/                       # ảnh UI tiếng Việt
├── ja/                       # ảnh UI tiếng Nhật
├── zh-TW/  · id/  · en/      # theo locale
```

- Manifest tham chiếu **tên logic** (vd `search-voice.png`); intake resolve theo thứ tự: `app-ui/<locale>/<name>` → fallback `app-ui/shared/<name>`.
- Yêu cầu ảnh: PNG, **độ phân giải ≥ app-zone px** của slot (tránh upscale mờ); tỉ lệ gần app-zone (sẽ `object-fit: cover`).

## 3 nguồn intake (ưu tiên giảm dần)

1. **User cung cấp (ưu tiên #1 — Phase 1 mặc định):** anh bỏ ảnh vào folder trên. Chất lượng cao nhất, đúng feature muốn quảng bá.
2. **Fetch ảnh đang có trên store (fallback #2):** tái dùng `.claude/skills/ua-aso-specialist/scripts/fetch_itunes.py` / `fetch_playstore.py` kéo screenshot hiện tại của chính app làm ảnh tạm. **Gắn cờ "ảnh cũ, cần thay"** trong log.
   - **iTunes lookup trả `screenshotUrls: []` → scrape trang App Store.** `fetch_itunes.py lookup <id>` thường trả mảng rỗng với app mới và nhiều app của kho — đừng dựa vào nó cho ảnh. Cách chạy được: GET `https://apps.apple.com/<cc>/app/id<APPID>` (User-Agent trình duyệt) rồi regex URL ảnh `mzstatic.com/image/thumb/.../<n>.png/<W>x<H>bb.(webp|png)`. Ảnh screenshot là các file `1.png, 2.png…` tỉ lệ dọc (~300×650); đổi hậu tố kích thước thành `1290x2796bb.png` để tải bản nét. Trường `screenshotUrls` KHÔNG có trong HTML nhưng URL ảnh thì có. `<APPID>` = `asc_app_id` của sản phẩm trong `config/projects.json` (không gõ tay). Windows: đặt `PYTHONUTF8=1` khi in JSON có chữ CJK hoặc có dấu (cp1252 làm script sập). Dùng được cả để soi style ASO của đối thủ / app cùng nhà. *Nguồn: ghi chú phiên 07/2026 (chạy được lúc đó); HTML trang Apple có thể đổi — regex ra rỗng thì soi lại cấu trúc trang trước khi kết luận "không lấy được".*
3. **Placeholder wireframe (fallback #3):** `frame_compose.py` chèn khung xám "APP UI — chờ ảnh thật" → render được layout + caption để **duyệt bố cục + copy trước khi có ảnh thật**.

## QC ảnh UI trước khi đưa vào manifest (bắt buộc, làm TRƯỚC compose)

1. **Quét banner quảng cáo bên thứ 3:** ảnh chụp từ tài khoản free thường dính banner ads (AdMob/network khác) ở đáy màn hình — không liên quan sản phẩm, có thể nhạy cảm (tài chính đòn bẩy, crypto...). Soi bằng mắt (Read ảnh, đặc biệt 15-20% cuối khung) trước khi dùng. Thấy banner → **crop bỏ phần đó** (giữ lại phần UI thật cần thiết) hoặc flag xin ảnh chụp sạch (tài khoản premium/tắt ad). KHÔNG đưa nguyên trạng vào Finalized.
2. **Kiểm tỉ lệ khung hình:** tỉ lệ lý tưởng cho ảnh UI ≈ khớp device-frame nội bộ (≈0.45–0.46, tức chiều cao ≈ 2.15–2.2× chiều rộng — xem `frame-grammar.md` device-frame aspect-ratio). Lệch nhiều (ảnh vuông hơn/dẹt hơn) → `object-fit:cover` sẽ cắt mép 2 bên hoặc trên/dưới, có thể mất nhãn/nội dung quan trọng ở rìa (tab bar, nút CTA). Lệch >10% → flag trong kết quả (`ui_edge_crop`), cân nhắc crop lại ảnh gốc theo đúng tỉ lệ đích TRƯỚC khi coi là bản cuối, thay vì để cover tự cắt ngẫu nhiên.

## Quy tắc cứng
- **KHÔNG xuất Finalized với placeholder** (AC-6). Placeholder chỉ cho bản layout-proof để duyệt.
- Ảnh UI < app-zone px → `validate_store_image.py` cảnh báo (nguy cơ mờ).
- Degraded mode: thiếu ảnh thật → chạy tới USER REVIEW với placeholder → báo tác động: "Em ra bản layout-proof; cần ảnh chụp UI app thật để xuất bản dùng được" + (tùy) đơn xin ảnh kèm danh sách màn hình cần.
