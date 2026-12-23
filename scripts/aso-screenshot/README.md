# ASO Screenshot Scripts

Bộ script render Screenshot ASO theo skill `designer-aso`. Engine HTML -> PNG dùng lại `scripts/render_html.py`.

## CLI

1. Resolve brand pack:

```powershell
python scripts/aso-screenshot/resolve_brand_pack.py --out scratchpad/designer-aso/brand.json
```

2. Compose một frame HTML:

```powershell
python scripts/aso-screenshot/frame_compose.py `
  --brand-json scratchpad/designer-aso/brand.json `
  --template-dir .claude/skills/designer-aso/templates `
  --store apple --device iphone69 --locale vi --style B `
  --frame scratchpad/designer-aso/frame.json `
  --out-html scratchpad/designer-aso/frame.html `
  --placeholder-ok
```

3. Render nguyên manifest:

```powershell
python scripts/aso-screenshot/render_batch.py `
  --manifest scratchpad/designer-aso/manifest.json `
  --brand-json scratchpad/designer-aso/brand.json `
  --template-dir .claude/skills/designer-aso/templates `
  --out-dir scratchpad/designer-aso/out `
  --validate
```

4. Validate ảnh store:

```powershell
python scripts/aso-screenshot/validate_store_image.py --in scratchpad/designer-aso/out/app_apple_iphone69_01-hook_vi_A.png --store apple --device iphone69
```

5. Flatten Google Play no-alpha:

```powershell
python scripts/aso-screenshot/flatten_play.py --in scratchpad/designer-aso/raw.png --out scratchpad/designer-aso/play.png
```

## Creative Showcase lint (bộ ảnh đồ hoạ)

Cổng máy cho chế độ CREATIVE SHOWCASE của `designer-aso` (quy trình: `.claude/skills/designer-aso/references/creative-showcase-playbook.md`). Đọc `products/<MÃ>/product-info/aso-showcase/showcase-manifest.json` rồi kiểm: mỗi tranh đúng 1 khung, hero đủ chi tiết, bảng màu hero không lặp, tô dở chỉ ở khung khai, cặp trước/sau cùng tranh, không logo, đủ tính năng bắt buộc, claim chưa xác nhận (WARN), tranh khai khớp mã dựng, spec px/dung lượng store mọi ngôn ngữ, chữ vừa khung + tương phản (từ `compose_report.json`). Exit 1 nếu có FAIL.

```powershell
python scripts/aso-screenshot/showcase_lint.py --product AA
python scripts/aso-screenshot/showcase_lint.py --product AA --selftest   # đục lỗ: mỗi phép phải đỏ đúng chỗ
```

## Callout breakout

Workflow agent hiện tại gọi theo chuỗi:

```powershell
python scripts/aso-screenshot/callout_detect.py `
  --app-image references/product-info/app-ui/vi/tra-tu-vung.jpg `
  --anchor-text '{"vi":"Kết hợp từ"}' `
  --region-hint "0.05,0.30,0.42,0.08" `
  --locale vi `
  --brand-json scratchpad/designer-aso/brand.json `
  --out-region scratchpad/designer-aso/out/frame.callout.region.json `
  --debug-png scratchpad/designer-aso/out/frame.callout_detect.png

python scripts/render_html.py --html scratchpad/designer-aso/frame.html --out scratchpad/designer-aso/out/frame.png --width 1320 --height 2868

python scripts/aso-screenshot/probe_frame_geometry.py `
  --html scratchpad/designer-aso/frame.html `
  --width 1320 --height 2868 `
  --out scratchpad/designer-aso/out/frame.png.geometry.json

python scripts/aso-screenshot/callout_compose.py `
  --frame-png scratchpad/designer-aso/out/frame.png `
  --app-image references/product-info/app-ui/vi/tra-tu-vung.jpg `
  --callout @scratchpad/designer-aso/out/frame.callout.region.json `
  --geometry-json scratchpad/designer-aso/out/frame.png.geometry.json `
  --brand-json scratchpad/designer-aso/brand.json `
  --mode basic `
  --out scratchpad/designer-aso/out/frame.callout.png `
  --report scratchpad/designer-aso/out/frame.callout.json
```

Sidecar/debug naming khi ghép vào review gallery: geometry là `<out>.geometry.json` cạnh HTML→PNG (`foo.png.geometry.json`), detect debug là `<stem>.callout_detect.png`, compose report là `<stem>.callout.json`. Google Play vẫn chạy `flatten_play.py` sau compose nếu cần no-alpha.

### Figma UI metrics

`scripts/aso-screenshot/figma_ui_metrics.py` trích bảng số đo UI từ Figma và ghi `references/product-info/figma-ui-metrics.json`. `callout_detect.py` tự dùng JSON này làm chuẩn-mềm để validate/normalize subject, chọn padding theo spacing scale và xuất `ring_radius_px` khi match component; nếu file thiếu/lỗi hoặc chạy `--ui-metrics none`, detector giữ hành vi legacy. Token Figma chỉ cần khi sinh lại JSON; detect dùng được từ JSON đã commit.

Known gap: `render_batch.py` chưa tự gọi callout; workflow agent là đường chính.

## Manifest tối thiểu

```json
{
  "store": "apple",
  "device": "iphone69",
  "locale": "vi",
  "style": "B",
  "variant": "A",
  "frames": [
    {
      "order": 1,
      "role": "hook",
      "headline": "Học Nhật ngữ\nnhanh hơn",
      "subcaption": "Từ điển, JLPT, flashcard trong một app",
      "app_image": null
    }
  ]
}
```

Ảnh UI thật đặt trong `references/product-info/app-ui/<locale>/` hoặc `references/product-info/app-ui/shared/`. Nếu thiếu, batch vẫn render placeholder để duyệt layout, nhưng không dùng placeholder cho bản Finalized.

## Khung máy Apple chính thức — tự tải khi cần

Ảnh khung (`frame.png`, `screen_mask.png`) KHÔNG nằm trong git; chỉ `meta.json` (công thức) được commit. Máy chưa có ảnh thì `frame_compose.py` và `python setup.py` tự tải lại từ developer.apple.com (mục Product Bezels, 17 bộ, ~2,3 GB nếu tải hết — chỉ bộ nào được dùng mới tải, cache ở `tmp/device-frame-fetch/apple-bezels/`).

```powershell
# Khai khung của thiết bị cho một sản phẩm (một lần): tải .dmg, tách PNG, ghi meta.json cho mọi biến thể hướng × cỡ × màu
python scripts/aso-screenshot/fetch_apple_bezels.py --product <MÃ> --family ipad
python scripts/aso-screenshot/fetch_apple_bezels.py --product <MÃ> --add ipad-pro-m5
# Tải lại ảnh còn thiếu theo meta.json đã có (máy mới pull về)
python scripts/aso-screenshot/fetch_apple_bezels.py --product <MÃ> --restore
# Xem danh mục / kiểm link Apple còn sống
python scripts/aso-screenshot/fetch_apple_bezels.py --product <MÃ> --list
python scripts/aso-screenshot/fetch_apple_bezels.py --discover
```

Khoá dạng `apple_<thiết_bị>_[<cỡ>_]<hướng>_<họ-màu>-<hex6>`; họ màu chỉ là nhãn mô tả suy từ màu viền đo được, không phải tên marketing của Apple. Dùng khoá qua `device_style: realistic` + `device_frame: "<khoá>"`. Khung nguồn Figma (`extraction.method = figma_import`) không thuộc script này.
