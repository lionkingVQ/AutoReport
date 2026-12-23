# Phông chữ của Artasy (theo Figma Design System)

> **Cập nhật:** 17/10/2026 | **Nguồn:** biến `Font/family/Headline` = Petrona, `Font/family/Body` = Manrope trong Figma `[App Design] 04. Liquid Glass 3.0` / `01. Design System`.

| Vai trò | Phông | File | Giấy phép |
|---|---|---|---|
| Tiêu đề | Petrona (Bold 700 khi dùng làm heading) | `petrona/Petrona[wght].ttf` | SIL OFL 1.1 (`petrona/OFL.txt`) |
| Thân / nút / nhãn | Manrope (Medium 500 · SemiBold 600 · Bold 700) | `manrope/Manrope[wght].ttf` | SIL OFL 1.1 (`manrope/OFL.txt`) |
| Chữ số đồng hồ đếm ngược, số giá và "70% OFF" trong khung sale (phông phụ của campaign Black Friday 2026, không thuộc Figma Design System) | Anton (Regular 400, chữ đặc, hẹp) | `anton/Anton-Regular.ttf` | SIL OFL 1.1 (`anton/OFL.txt`) |

Lấy từ kho `github.com/google/fonts` (thư mục `ofl/petrona`, `ofl/manrope`), bản phông biến (trục `wght`). Engine ảnh store tìm phông theo `font_lookup` trong `../../brand-tokens.json`.
Bản subset nhúng playable AppLovin: `../../playable-ads/applovin/_src/fonts/` (tạo bằng `_src/make_fonts.py`).
