# Method — Compositing & render HTML→PNG (product-agnostic)

> Reference cho skill **designer** ở bước Composite. PHƯƠNG PHÁP chung, không chứa data brand. Toạ độ layout / màu / font cụ thể → đọc brand design spec + brand-assets của project.

---

## Triết lý 3 lớp
| Lớp | Ai làm | Lo gì |
|-----|--------|-------|
| NỀN / nghệ thuật | AI gen ảnh (`mcp__codex-imagegen__generate_image`, key-free; fallback `scripts/gen_image.py`) | Vật thể 3D, ánh sáng, texture |
| CHỮ + CTA + bố cục | HTML/CSS → `scripts/render_html.py` | Chữ sắc nét đúng dấu, đúng mã màu, pixel-perfect |
| Mascot | Dán **asset PNG cố định** từ brand-assets của project | Nhất quán 100% — KHÔNG AI sinh, KHÔNG dựng bằng CSS |

## Z-order (dưới → trên), gói trong 1 file HTML
```
z0 NỀN AI       ← PNG gen, là background-image của .canvas (đã chừa vùng trống)
z1 Lớp phủ màu  ← (tùy chọn) overlay mỏng kéo tông nền về đúng hex nếu AI lệch
z2 MASCOT       ← <img> PNG nền trong suốt, định vị tuyệt đối
z3 Đồ hoạ phẳng ← CTA pill, ribbon, khung, tag (CSS/SVG)
z4 CHỮ          ← headline + body, viền 2 lớp (text-shadow + -webkit-text-stroke)
```
HTML-only: bỏ z0 (nền dựng bằng CSS gradient + sunburst SVG + halftone).

## Render HTML → PNG
- `python scripts/render_html.py --html <file> --out <file.png> --width W --height H` (Playwright/Chromium, đã có; `setup.py` tự cài Chromium).
- Chờ `document.fonts` loaded rồi mới screenshot (script đã làm).

## Font (đọc từ brand-assets của project — KHÔNG bundle trong skill)
- Nhúng `@font-face` bằng đường dẫn **local tuyệt đối** `file:///D:/.../brand-assets/fonts/...` — KHÔNG `<link>` Google Fonts (offline/CSP sẽ hỏng).
- Variable font có ký tự đặc biệt trong tên (vd `[wght]`) → encode trong `url()` (`%5Bwght%5D`).
- **Quy tắc font (QUAN TRỌNG):** **Tiêu đề chính LUÔN dùng font chủ đạo của brand** (đọc tên từ brand spec) — kể cả chữ tiếng Việt/đa ngôn ngữ. CHỈ đổi sang font khác khi font chủ đạo **thực sự thiếu glyph** cho ngôn ngữ đó (verify bằng cách render thử). KHÔNG mặc định "tiếng Việt thì đổi font".

## Windows path
Đường dẫn file trong HTML phải là URI hợp lệ `file:///D:/...` (forward slash), KHÔNG `D:\...` thô.

## Khổ đầu ra (đổi width/height + toạ độ %)
| Kênh | px | Tỷ lệ |
|------|----|-------|
| Social vuông | 1080×1080 | 1:1 |
| Social dọc | 1080×1350 | 4:5 |
| Story/Reels | 1080×1920 | 9:16 |
| Banner ngang | tuỳ (vd 4000×1000) | 4:1 |

Nền AI gen đúng tỷ lệ khổ; banner ngang gen nền riêng, KHÔNG kéo dãn nền vuông.

## Localize (gen 1 lần, đổi chữ)
COMPOSITE đa thị trường: gen NỀN **1 lần** cho 1 style + 1 khổ → đổi lớp chữ HTML cho từng locale. Không gen lại nền mỗi ngôn ngữ.
