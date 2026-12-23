"""Bảng soi chữ localize: mỗi ô = dải tiêu đề+phụ đề (trên cùng) của một (locale, khung). Hàng = locale, cột = khung.
  python qa_sheets.py <variant> [locales]   -> i18n_out/_qa/text_<variant>.png ;  python qa_sheets.py full <variant> <locale>  -> toàn bộ 8 khung của locale đó
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
OUT = HERE / "i18n_out"
(OUT / "_qa").mkdir(exist_ok=True)
NAMES = ["01_hello-artist", "02_palette", "03_color-pick", "04_brushes", "05_artists", "06_five-minutes", "07_your-pace", "08_color-your-calm"]
LOCALES = ["en-US", "en-GB", "de-DE", "fr-FR", "fr-CA", "es-ES", "vi"]


def text_sheet(variant, locales):
    probe = Image.open(OUT / variant / locales[0] / f"{NAMES[0]}.png")
    W, H = probe.size
    band = int(H * (0.27 if variant != "play_phone" else 0.25))
    cw = 300
    ch = int(band * cw / W)
    sheet = Image.new("RGB", (len(NAMES) * (cw + 6) + 90, len(locales) * (ch + 6) + 6), (20, 14, 36))
    d = ImageDraw.Draw(sheet)
    for r, loc in enumerate(locales):
        d.text((6, 6 + r * (ch + 6) + ch // 2), loc, fill=(255, 235, 120))
        for c, n in enumerate(NAMES):
            im = Image.open(OUT / variant / loc / f"{n}.png").convert("RGB").crop((0, 0, W, band)).resize((cw, ch), Image.LANCZOS)
            sheet.paste(im, (90 + c * (cw + 6), 6 + r * (ch + 6)))
    p = OUT / "_qa" / f"text_{variant}.png"
    sheet.save(p)
    print(p, sheet.size)


def full_sheet(variant, loc, tw=300):
    ims = [Image.open(OUT / variant / loc / f"{n}.png").convert("RGB") for n in NAMES]
    th = int(ims[0].height * tw / ims[0].width)
    sheet = Image.new("RGB", (4 * (tw + 10) + 10, 2 * (th + 10) + 10), (20, 14, 36))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((tw, th), Image.LANCZOS), (10 + (i % 4) * (tw + 10), 10 + (i // 4) * (th + 10)))
    p = OUT / "_qa" / f"full_{variant}_{loc}.png"
    sheet.save(p)
    print(p, sheet.size)


if __name__ == "__main__":
    if sys.argv[1] == "full":
        full_sheet(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 300)
    else:
        text_sheet(sys.argv[1], sys.argv[2].split(",") if len(sys.argv) > 2 else LOCALES)
