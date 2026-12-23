"""In manifest cua meta_ads_creative_extract (OCR theo khung + loi thoai) va ghep bang khung hinh co moc giay de xem."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

d = Path(sys.argv[1]) if len(sys.argv) > 1 else W.RAW / "fb" / "extract_20261021"
m = json.loads((d / "manifest.json").read_text(encoding="utf-8"))
print("keys:", list(m.keys()))
for k, v in m.items():
    if k in ("frames", "ocr", "ocr_by_frame", "frame_ocr"):
        continue
    s = json.dumps(v, ensure_ascii=False)
    print(k, "=", s[:1500])
frames = sorted((d / "frames").glob("*.*"))
print("frames:", len(frames), [f.name for f in frames][:5])
ocr = m.get("ocr") or m.get("ocr_by_frame") or m.get("frame_ocr") or m.get("frames")
if ocr:
    print("OCR sample:", json.dumps(ocr, ensure_ascii=False)[:3500])
# bang khung hinh co moc giay
if frames:
    thumbs = []
    for i, f in enumerate(frames):
        im = Image.open(f).convert("RGB")
        im.thumbnail((200, 356))
        canvas = Image.new("RGB", (200, 376), (255, 255, 255))
        canvas.paste(im, (0, 20))
        ImageDraw.Draw(canvas).text((4, 3), f"t={i}s ({f.name})", fill=(0, 0, 0))
        thumbs.append(canvas)
    cols = 7
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 200, rows * 376), (255, 255, 255))
    for i, t in enumerate(thumbs):
        sheet.paste(t, ((i % cols) * 200, (i // cols) * 376))
    out = d / "contact_sheet.png"
    sheet.save(out)
    print("contact sheet:", out, sheet.size)
