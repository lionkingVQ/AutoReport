# ASO Screenshot Backgrounds — bank nền (theo BỘ, data-driven)

> Asset cho skill `designer-aso`. Bank nền screenshot ASO tổ chức theo **BỘ** (`sets/`), auto-discovery: loader tự quét — thêm bộ mới KHÔNG phải sửa code.

---

## Cấu trúc

```
aso-backgrounds/
├── 01/                     # LEGACY — bộ nền đơn cũ (1 style xanh), kéo từ Drive 26/06/2026. Giữ backward-compat.
│   ├── 1_1.png … 8_1.png
│   └── registry.json       # {file, top25_luminance, text_theme_recommended} → brand.json.background_bank
└── sets/                   # BANK theo BỘ (mặc định cho bộ 8 screenshot)
    ├── <setname>/
    │   ├── 01.png … 08.png # 8 frame, mỗi bộ có NHỊP MÀU riêng (không phải 1 nền lặp)
    │   ├── registry.json    # per-frame luminance/text_theme (auto-build)
    │   └── meta.json        # {label, audience, energy, default_text_theme, note}
    └── index.json           # danh sách bộ (auto-build từ scan)
```

`resolve_brand_pack.py` quét `sets/*/` → `brand.json.background_sets` (auto-discovery, KHÔNG hardcode tên bộ). `01/` vẫn nạp thành `background_bank`.

## Các bộ hiện có (2026)

| Bộ | Audience | Màu | Ghi chú |
|----|----------|-----|---------|
| `mono_blue` | mature (25–40 đi làm/định cư JP) | 1 màu xanh brand chủ đạo + watermark chữ Nhật | nâng cấp "trưởng thành" của nền mặc định |
| `mono_navy` | mature | navy trầm | chuyên nghiệp nhất |
| `paper_pro` | mature | neutral sáng + accent xanh | editorial/premium |
| `pastel` | young (18–24) | rainbow pastel + sparkle | giống bộ Kanji, thân thiện |

Dựng bằng code (SVG/CSS → Playwright), nền phẳng màu brand — KHÔNG 3D / gradient nặng / ảnh minh hoạ. Còn 3 bộ playful `grid`/`comic`/`confetti` định nghĩa sẵn trong generator nhưng chưa đưa vào bank (regen qua `--set` nếu cần).

## Cách dùng khi build listing
Chọn 1 bộ theo nhóm audience của listing → mỗi screenshot thứ `order` dùng `frames[order-1]`: gán `bg_ai = frames[order-1].file` + `text_theme = frames[order-1].text_theme_recommended` trong manifest (`frame_compose.py` phủ nền `cover`, tự chọn màu chữ). Chi tiết: `.claude/skills/designer-aso/SKILL.md` §Đọc từ project.

## THÊM BỘ MỚI về sau — ZERO-CODE (không sửa loader/skill)

**Cách A — bộ dựng bằng code:** thêm 1 entry vào `OFFICIAL_SETS` trong `scripts/aso-screenshot/make_backgrounds.py`, rồi:
```
python scripts/aso-screenshot/make_backgrounds.py --install
```

**Cách B — bộ designer export tay (Figma/Drive):** thả 8 PNG đặt tên `01.png..08.png` vào 1 folder mới trong `sets/`, rồi:
```
python scripts/aso-screenshot/build_bg_sets.py
```
Lệnh này tự đo luminance → text_theme, tạo `registry.json` + `meta.json` (default) + cập nhật `index.json`. Loader tự nhận bộ mới ở lần resolve kế tiếp. (Sửa `meta.json` để đặt `label/audience/energy/note` cho đúng.)

## Tái lập toàn bộ bank (zero-setup)
```
python scripts/aso-screenshot/make_backgrounds.py --install   # render 4 bộ official + build registry/meta/index
```
Deps: Playwright + Pillow (đã khai trong requirements.txt / setup.py).
