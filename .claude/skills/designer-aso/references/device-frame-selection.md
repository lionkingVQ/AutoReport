# Device Frame Selection — Brand-Anchored Auto Bezel Color

> Reference cho designer-aso khi chọn màu khung máy realistic trong screenshot ASO.

---

## Nguyên tắc

Khung máy realistic phải hài hòa với brand guideline của project, không chạy theo khẩu vị campaign lẻ và không hardcode cho một sản phẩm. Engine đọc palette từ brand pack đã resolve (`resolve_brand_pack.py -> brand.json`) khi có; nếu không có brand.json hợp lệ thì mới fallback sang `products/<MÃ>/product-info/brand-guideline.md`.

Default là neutral-first. Frame màu chỉ được auto-chọn khi hue có quan hệ rõ với brand palette, đặc biệt là primary. Với brand có primary cool blue như Mazii, nhóm on-brand color là Deep Blue / Mist Blue / Sky Blue; nhóm warm như Cosmic Orange / Light Gold bị tránh mặc định.

## Bốn tier

| Tier | Ý nghĩa | Auto mặc định |
|---|---|---|
| T1 | Neutral/house: black, white, silver, space gray, cloud white, space black, titanium gray | Có |
| T2 | On-brand accent: frame màu gần primary hoặc accent quan trọng, cùng temperature với primary | Có |
| T3 | Situational: có thể dùng theo concept nhưng không phải khẩu vị mặc định, ví dụ sage/green hoặc tint lưng chừng | Không, trừ khi mở policy |
| T4 | Avoid-by-default: warm/off-brand hoặc hue đối nghịch primary | Không, trừ explicit override / `allow_warm` |

## Hàm chọn hai lớp

1. **Brand-fit static:** mỗi bezel có `frame_color` đo sẵn trong `meta.json` và `frame-color-registry.json`. Neutral có base score cao. Frame màu được chấm theo khoảng cách hue tới palette brand; primary có trọng số cao nhất. Cùng temperature với primary được cộng điểm, ngược temperature bị trừ điểm. Tier hiện tại: T1 >=85 với neutral, T2 >=70, T3 >=50, còn lại T4.
2. **Background-contrast guard:** selector đo lightness của nền hiệu lực (`bg_ai` nếu có, nếu không dùng `bg` hoặc `key_color`) rồi so với `representative_lightness` của frame body. Nếu silhouette không đủ tách khỏi nền, candidate bị drop. Không có candidate nào đạt thì chọn neutral tốt nhất, flag cần rim/shadow, và render không crash.

## House defaults

| Nền | Hướng chọn |
|---|---|
| Light bg | Space Black / Black hoặc neutral tối |
| Dark bg | Silver / White hoặc neutral sáng |
| Brand blue / cool brand bg | Neutral trước; khi cần accent thì Deep Blue / Mist Blue / Sky Blue |
| Warm/orange bg | Vẫn chọn neutral tương phản; không auto-pick Cosmic Orange / Light Gold |

## Set-level rule

Một screenshot set chỉ dùng một màu frame chính. Nếu buộc đổi frame giữa các ảnh, chỉ đổi trong cùng family/tier để cả set vẫn đọc như một hệ thống, không thành bộ mix nhiều màu máy.

> **Theo MODE (designer-aso):** rule "1 màu/kiểu khung cả set" = **BASIC enforced** (thuộc AC-8 — per-frame `device_style`/`device_frame` khác nhau bị bỏ qua + cờ). **CREATIVE** cho per-frame device_style/device_frame divergence (advisory, không FAIL). Selector màu "auto" + ràng buộc khung Apple thẳng (as-is) áp CẢ 2 mode.

## Cách gọi và override

Trong manifest frame:

```json
{
  "device_style": "realistic",
  "device_frame": "auto",
  "device_model": "iphone69"
}
```

`device_frame` thiếu, rỗng hoặc bằng `"auto"` sẽ gọi selector. Explicit `device_frame:"apple_..."` override hoàn toàn và giữ backward compatibility. Các field tùy chọn:

| Field | Tác dụng |
|---|---|
| `device_model` / `device_frame_model` | Ưu tiên model vật lý khi rank, ví dụ `iphone69`, `iphone17promax`, `ipadpro13m4` |
| `device_frame_prefer` | Ưu tiên family/color/key cụ thể nếu vẫn pass contrast, ví dụ `neutral`, `deepblue`, `apple_iphone17pro_deepblue` |
| `allow_warm` / `device_frame_allow_warm` | Cho phép T3/T4, gồm warm frame, khi designer chủ động mở policy |
| `device_frame_allow_tier` | Mở policy theo tier tối đa (`T1`..`T4`) |

## CLI

Regenerate registry sau khi thêm/sửa bezel:

```powershell
python scripts/aso-screenshot/build_frame_color_registry.py --print-table
```

Chọn frame cho một nền cụ thể:

```powershell
python scripts/aso-screenshot/device_frame_select.py --bg "#F2F6FF" --model iphone69 --json
python scripts/aso-screenshot/device_frame_select.py --bg products/<MÃ>/product-info/aso-backgrounds/sets/mono_blue/01.png --model iphone69 --prefer deepblue --json
python scripts/aso-screenshot/device_frame_select.py --bg "#F08A2C" --allow-warm --json
```

Output chính: `chosen_key`, `reason`, `scores`, `contrast`, `background_profile`, và top 3 `alternatives`.

## Pipeline auto-select

`scripts/aso-screenshot/frame_compose.py` chỉ gọi selector khi `device_style:"realistic"` và `device_frame` thiếu, rỗng hoặc bằng `"auto"`. Nền hiệu lực để đo contrast là `bg_ai` nếu có; nếu không dùng `bg` hoặc `key_color` đã resolve. Sau khi chọn, compose ghi flag `auto_device_frame:<key>` và `device_frame_contrast:<PASS|WARN|FAIL>` để trace.

Nếu selection lỗi, compose fallback về bezel neutral thật (`apple_iphone69` cho phone, iPad silver cho tablet) và ghi `auto_device_frame_failed:*` + `auto_device_frame_fallback:<key>`. Explicit `device_frame:"apple_..."` không đi qua selector.
