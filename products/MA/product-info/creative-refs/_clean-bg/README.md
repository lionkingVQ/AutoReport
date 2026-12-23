# Clean-bg — Nền sạch (không chữ, không mascot)

> **Loại:** Product Info | **Cập nhật:** 26/06/2026
> Nền nghệ thuật brand đã **xoá chữ + mascot** — dùng làm (a) lớp z0 nền cho creative HTML-only, (b) **reference style/màu** đính kèm khi AI gen nền (model học "thần thái" mà không cố vẽ lại chữ → tránh gibberish, xem `../../ai-image-gen-reference-spec.md` §7).

---

## Có gì

4 nền plate 1080×1080, đủ **Brand DNA** (radial sunburst + halftone dots + sparkle + clouds cho event), chừa trống vùng giữa cho chữ/mascot overlay:

| File | Archetype | Key color | Decor |
|------|-----------|-----------|-------|
| `sale_blue.png` | Sale/Urgency | Xanh `#1371E2` | sét hồng + sparkle |
| `sale_pink.png` | Sale/Urgency | **Hồng `#FF52A5`** | sét xanh + sparkle |
| `event_yellow.png` | Reward/Event | Vàng `#FFB700` | mây trắng + xu + sparkle |
| `event_red_tet.png` | Reward/Event | **Đỏ `#D9362A`** (Tết) | mây kem + xu vàng + sparkle |

> 2 màu/archetype có chủ đích: **chứng minh màu rời khỏi archetype** — cùng archetype Sale có cả xanh lẫn hồng; cùng archetype Event có cả vàng lẫn đỏ. Màu = key visual campaign, không phải hằng số theo loại.

## Cách tạo (deterministic, KHÔNG cần AI)

Mỗi PNG kèm file `.html` nguồn (CSS thuần, tự chứa). Sửa hex trong HTML → render lại:
```
python scripts/render_html.py --html <file>.html --out <file>.png --width 1080 --height 1080
```
Muốn key color khác (vd xanh lục/tím cho campaign mới) → copy 1 HTML, đổi `--bg/--bg2/--edge` sang hex palette, render. (Generator gốc: `scratchpad/gen_cleanbg.py`.)

## Giới hạn (trung thực)

Đây là nền **phẳng** (gradient + sunburst + halftone + decor 2D). **Chưa có hero 3D bóng** (hộp quà/podium/xu 3D glossy) — phần đó cần AI gen ảnh. Tại thời điểm tạo, công cụ gen ảnh key-free (ChatGPT-account) đang không xuất ảnh và máy chưa có `OPENAI_API_KEY` → nền 3D AI tạm hoãn. Khi gen ảnh hồi phục/cấp key: gen thêm bản nền 3D theo prompt template `../../ai-image-gen-reference-spec.md` §3 (đã có biến `{{KEY_COLOR}}`), bỏ vào đây.
