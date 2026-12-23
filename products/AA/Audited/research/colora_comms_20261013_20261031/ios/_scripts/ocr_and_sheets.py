"""OCR (Tesseract của repo) + ghép bảng xem nhanh các ảnh chụp màn hình App Store của Colora.
Ghi: media/ios/screenshots/ocr/<tệp>.txt, media/ios/screenshots/sheets/sheet_<dev>_<a>-<b>.png (2 ảnh/bảng, có nhãn),
và cập nhật cột ocr_text vào ios_screenshots_20261103.csv.
usage: python -I -X utf8 ocr_and_sheets.py
"""
import csv
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
IOS_DIR = HERE.parent
AA = HERE.parents[4]
REPO = HERE.parents[6]                     # gốc repo (parents[4]=AA, [5]=products, [6]=repo)
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "ios"
SS = MEDIA / "screenshots"
OCR = SS / "ocr"
SHEETS = SS / "sheets"
TESS = REPO / "tools" / "bin" / "tesseract" / "tesseract.exe"
TESSDATA = REPO / "tools" / "bin" / "tesseract" / "tessdata"


def ocr(path):
    # đọc gốc + đọc bản phóng nhỏ 50% (chữ tiêu đề lớn đọc tốt hơn); gộp hai kết quả
    outs = []
    for scale in (1.0, 0.5):
        im = Image.open(path).convert("L")
        if scale != 1.0:
            im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
        tmp = OCR / f"_tmp_{path.stem}_{int(scale*100)}.png"
        im.save(tmp)
        r = subprocess.run([str(TESS), str(tmp), "stdout", "--tessdata-dir", str(TESSDATA), "-l", "eng", "--psm", "11"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
        tmp.unlink(missing_ok=True)
        outs.append(" | ".join(x.strip() for x in r.stdout.splitlines() if x.strip()))
    return outs


def main():
    OCR.mkdir(parents=True, exist_ok=True)
    SHEETS.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader((IOS_DIR / "ios_screenshots_20261103.csv").open(encoding="utf-8-sig")))
    for r in rows:
        p = AA / r["local_file"]
        o = ocr(p)
        (OCR / (p.stem + ".txt")).write_text("# scale1.0\n" + o[0] + "\n# scale0.5\n" + o[1] + "\n", encoding="utf-8")
        # chọn bản dài hơn làm ocr_text
        r["ocr_text"] = max(o, key=len)[:900]
        print(p.name, "|", r["ocr_text"][:140], flush=True)
    fields = list(rows[0].keys())
    with (IOS_DIR / "ios_screenshots_20261103.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    # bảng xem: 2 ảnh / bảng
    try:
        font = ImageFont.truetype("arial.ttf", 34)
    except Exception:
        font = ImageFont.load_default()
    for dev in ("iphone", "ipad"):
        items = [r for r in rows if r["device"] == dev]
        for k in range(0, len(items), 2):
            pair = items[k:k + 2]
            tiles = []
            for r in pair:
                im = Image.open(AA / r["local_file"]).convert("RGB")
                tw = 700
                th = int(im.height * tw / im.width)
                im = im.resize((tw, th), Image.LANCZOS)
                tiles.append((r, im))
            H = max(t[1].height for t in tiles) + 50
            sheet = Image.new("RGB", (700 * len(tiles) + 20 * (len(tiles) - 1), H), "white")
            d = ImageDraw.Draw(sheet)
            for j, (r, im) in enumerate(tiles):
                x = j * 720
                d.text((x + 6, 6), f"{dev} #{int(r['index']):02d}  {r['original_name'][:36]}", fill="black", font=font)
                sheet.paste(im, (x, 50))
            fn = SHEETS / f"sheet_{dev}_{int(pair[0]['index']):02d}-{int(pair[-1]['index']):02d}.png"
            sheet.save(fn)
            print("sheet", fn.name, sheet.size, flush=True)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
