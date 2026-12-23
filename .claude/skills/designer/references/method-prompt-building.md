# Method — Xây prompt gen NỀN (product-agnostic)

> Reference cho skill **designer** ở bước Prompt Build. Đây là PHƯƠNG PHÁP chung, KHÔNG chứa data brand cụ thể. Màu/hex/style system + prompt template cụ thể của sản phẩm → đọc từ **brand design spec của project** (vd `references/product-info/ai-image-gen-reference-spec.md`).

---

## Nguyên tắc
- Prompt viết tiếng Anh (model gen ảnh chạy tốt nhất).
- Prompt **chỉ gen NỀN + vật thể trang trí** — KHÔNG gen chữ, KHÔNG gen mascot/nhân vật.
- Luôn **khai báo VÙNG CHỪA TRỐNG** (top/center/bottom) để lớp HTML đặt chữ/CTA + chỗ dán mascot.
- Luôn kèm **negative prompt**.
- Mã màu / style đặc trưng (vd "nền vàng", "nền xanh") **lấy từ brand spec của project**, chèn vào prompt — không tự bịa.

## Khung prompt
```
A vibrant, playful flat-meets-3D promotional background for <product category>.
<BACKGROUND: màu nền theo style system của brand + texture: radial sunburst / halftone / ...>.
<DECOR: các phần tử trang trí theo brand: sparkle, lightning, confetti, voucher tag...>.
[Nếu cần hero art 3D] Center hero: <vật thể 3D theo brand: gift box / big % number / podium...>.
<MOOD: tông cảm xúc của brand>. Bright saturated colors, high energy.
Leave the [TOP / CENTER / BOTTOM] area completely empty and clean for text and a mascot to be added later.
Aspect ratio: <khổ>.
```

## Negative prompt (LUÔN kèm)
```
text, letters, words, numbers, captions, watermark, human faces, mascot, character,
realistic photo, dull/muted colors, dark background, cluttered, low contrast,
generic stock-photo look, off-brand colors, corporate/B2B flat template
```

## Khi nào KHÔNG cần prompt này
Router chọn **HTML-only** (creative text-heavy/phẳng: popup, dialog, banner thông báo) → bỏ qua gen nền AI, dựng nền bằng CSS/SVG.
