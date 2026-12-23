# Store Spec — Kích thước & ràng buộc Screenshot ASO

> Reference cho **designer-aso** khi render: kích thước px chính xác, format, số lượng, auto-scale per store + device. PHƯƠNG PHÁP/SPEC chung — KHÔNG chứa data brand. `validate_store_image.py` kiểm ảnh theo bảng này.

---

## Nguyên tắc

- **Render đúng px tuyệt đối.** `render_html.py` dùng `device_scale_factor=1` → CSS px = px ảnh. Đặt `--width/--height` = px slot dưới đây, template dựng ở đúng kích thước đó.
- **Apple auto-scale:** chỉ cần nộp slot cao nhất; Apple tự scale xuống device nhỏ hơn → **chỉ render iPhone 6.9"** (+ iPad 13" nếu app hỗ trợ iPad). KHÔNG render thủ công các size nhỏ.
- **Google Play KHÔNG auto-scale** giữa device type — mỗi device type (phone/tablet) là 1 bộ riêng.

---

## Apple App Store

| Slot | px chấp nhận (portrait) | Bắt buộc? | Ghi chú |
|------|-------------------------|-----------|---------|
| iPhone 6.9" | **1290 × 2796** (mặc định) hoặc **1320 × 2868** | ✅ (app iPhone) | Cả 2 size đều được App Store Connect chấp nhận cho slot 6.9". Mặc định dùng 1290 × 2796. |
| iPad 13" | **2064 × 2752** | ✅ (nếu app hỗ trợ iPad) | Apple auto-scale xuống iPad nhỏ hơn |

- **Format:** PNG hoặc JPEG. RGB. (Alpha không bắt buộc bỏ như Play, nhưng nên flatten cho nhẹ.)
- **Số lượng:** tối đa **10/locale/device** (thực tế hiển thị ~8). Tối thiểu 1.
- **First 3 = CTR** (hiện trong search results) → bắt buộc thumbnail-readable.
- **Custom Product Page (CPP):** tối đa **70/app**, mỗi CPP có screenshot riêng → batch nhiều bộ (Phase 2).
- **Landscape** (nếu chọn): hoán đổi W×H. KHÔNG trộn portrait + landscape trong 1 bộ.

`device` value trong manifest: `iphone69` | `ipad13`.

---

## Google Play

| Slot | px khuyến nghị | Ràng buộc cứng | Ghi chú |
|------|----------------|----------------|---------|
| Phone | **1080 × 1920** (9:16) | min cạnh ≥ 320; max cạnh ≤ 3840; **cạnh dài ≤ 2 × cạnh ngắn** | Portrait mặc định |
| Tablet 7"/10" | 1080 × 1920 trở lên (bộ đồ hoạ khổ iPad: **1548 × 2064**) | như trên | Bộ riêng nếu app có UI tablet |

- **Dung lượng: TỐI ĐA 8.000.000 byte (≈ 8 MB) MỖI ẢNH** — vượt là Play từ chối cả lượt (23/10/2026: ảnh tablet 2064×2752 nặng tới ~10 MB làm hỏng hai lượt đẩy). Ảnh đồ hoạ nhiều chi tiết dễ vượt → thu 0,75 (1548×2064, nặng nhất ≈ 5,2 MB) rồi thu thêm nếu còn nặng; `showcase_lint.py` + preflight của `play_push_screenshots.mjs` kiểm trước khi ghi.
- **Format:** 24-bit **PNG (KHÔNG alpha)** hoặc JPEG → bắt buộc chạy `flatten_play.py` (Chromium screenshot ra PNG có alpha → Play từ chối).
- **Số lượng:** tối thiểu **2**, tối đa **8/device type**. (≥4 để được "recommended".)
- **Screenshots KHÔNG hiện trong search results** (chỉ trong product page) → ưu tiên thuyết phục SÂU; nhưng frame 1-3 vẫn nên mạnh.
- **Feature Graphic:** 1024 × 500 (asset riêng, không phải screenshot — ngoài scope Phase 1).
- **Custom Store Listing:** tối đa **50** → batch (Phase 2).

`device` value trong manifest: `phone` | `tablet7` | `tablet10`.

---

## Bảng tra nhanh (mặc định Phase 1)

| store | device | width | height | format out | count cap | auto-scale |
|-------|--------|-------|--------|-----------|-----------|------------|
| apple | iphone69 | 1290 | 2796 | png (rgb) | 10 | có (xuống device nhỏ) |
| apple | ipad13 | 2064 | 2752 | png (rgb) | 10 | có |
| play  | phone | 1080 | 1920 | png no-alpha | 8 (min 2) | không |

> `validate_store_image.py` đọc bảng này: kiểm (1) px ∈ set chấp nhận của slot, (2) format đúng, (3) Play → no-alpha, (4) ratio Play ≤ 2:1, (5) tổng số ảnh/bộ ≤ cap. FAIL bất kỳ → chặn, không vào Finalized.

## Khác biệt cần nhớ
- Apple = first-3-CTR + auto-scale; Play = no-alpha + không auto-scale + min 2 ảnh.
- Đa biến thể: Apple CPP ≤70, Play Custom Store Listing ≤50 (Phase 2 batch).
