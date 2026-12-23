"""Ghép ảnh chụp màn hình Play thành bảng xem nhanh (2 hàng x 4 cột, có số thứ tự) + bản thu nhỏ từng ảnh (để đọc chữ).
Ghi -> media/play/shots/contact_sheet.png và media/play/shots/view_screenshot_NN.png (ngoài git).
usage: python -I -X utf8 make_contact_sheet.py
"""
import pathlib

from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
AA_ROOT = HERE.parents[4]
SHOTS = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "shots"

files = sorted(SHOTS.glob("screenshot_*.png"))
files = [f for f in files if not f.name.startswith("view_")]
tw, th = 360, 640
cols = 4
rows = (len(files) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw + (cols + 1) * 10, rows * (th + 30) + 10), (30, 30, 30))
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(f).convert("RGB")
    thumb = im.resize((tw, th), Image.LANCZOS)
    x = 10 + (i % cols) * (tw + 10)
    y = 10 + (i // cols) * (th + 30)
    sheet.paste(thumb, (x, y + 20))
    d.text((x, y + 4), f"#{i + 1} {f.name}", fill=(255, 255, 255))
    # bản đọc chữ: rộng 720
    big = im.resize((720, 1280), Image.LANCZOS)
    big.save(SHOTS / f"view_{f.name}")
sheet.save(SHOTS / "contact_sheet.png")
print("sheet", sheet.size, "n", len(files))
