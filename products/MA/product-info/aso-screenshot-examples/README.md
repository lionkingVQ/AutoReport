# ASO Screenshot Examples — bộ đã áp dụng (reference tỉ lệ, OPT-IN)

> Asset cho skill `designer-aso`. Bộ screenshot ASO **hoàn chỉnh đã áp dụng** trên store (nền + ảnh app + caption + popup), kéo từ Drive (folder `1sgpzUY-xjFUCw8PCE6QDsnFiyLyp6HbT`) ngày 26/06/2026 bằng `python scripts/drive_pull.py`.

---

## MỤC ĐÍCH & LUẬT DÙNG
- Dùng để **tham khảo TỈ LỆ**: ảnh app so với nền, kích thước text, các popup/breakout element, vị trí mascot.
- **KHÔNG fix cứng** — chỉ là **1 trong các bản tham khảo**. `designer-aso` vẫn lấy `frame-grammar.md` làm chuẩn; bộ này là ví dụ thực tế để đối chiếu, không phải spec bắt buộc.

## Cấu trúc
`<locale>/<platform>/<n>.png` — 5 locale (VI/EN/JP/TW/ID) × 2 platform (IOS: `1–8.png`, AND: `1_1–8_1.png`) = 80 ảnh.

## Tỉ lệ quan sát được (ước lượng bằng mắt từ frame iOS VI — KHÔNG phải số đo px cứng)
| Yếu tố | Quan sát |
|--------|----------|
| Caption band | TOP, ~20–25% chiều cao — **nhỏ hơn** mặc định 40% trong frame-grammar. Headline 1 dòng lớn + subcaption 1 dòng. |
| App-zone | ~65–75% (dưới). Ảnh UI trên card trắng bo góc, bezel tối giản/không bezel; frame hơi nghiêng hoặc thẳng. |
| Ảnh app vs nền | Device chiếm ~55–65% bề ngang, canh giữa, chừa nền ~12–18% mỗi bên. Nền full-bleed, app là focal point. |
| Kích thước text | Headline ~7–9% chiều cao frame; subcaption ~3–4%. |
| Popup element | Chip pill bo tròn ("Tra Cứu", "Mẹo ghi nhớ", "Học Qua Báo Đọc"…) + **card tính năng breakout** tràn khỏi mép phone để nhấn 1 feature. |
| Mascot | Xuất hiện ở một số frame (không phải tất cả), góc dưới, ~15–18% chiều cao. |
| Nền | Luân phiên **xanh đậm** (`#1371E2`, có sparkle/sao) và **pastel sáng** (blob mềm) tạo nhịp giữa các frame. |
| CJK (JP/TW) | Dùng làm reference cho cỡ chữ + giãn dòng locale tiếng Nhật/Đài. |
