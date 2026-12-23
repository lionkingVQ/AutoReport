# Ghep nhieu anh thanh mot bang de xem (Read). Dung: v09_mosaic.py out.jpg cell_w img1 img2 ...  (nhan = ten file ngan)
import sys
from pathlib import Path
from PIL import Image, ImageDraw
out = Path(sys.argv[1]); cw = int(sys.argv[2]); files = [Path(p) for p in sys.argv[3:]]
ims = []
for f in files:
    im = Image.open(f).convert('RGB')
    r = cw / im.size[0]
    ims.append((f.name, im.resize((cw, int(im.size[1] * r)))))
cols = min(len(ims), 4)
rows = (len(ims) + cols - 1) // cols
rh = [max(i.size[1] for _, i in ims[r*cols:(r+1)*cols]) for r in range(rows)]
canvas = Image.new('RGB', (cols * cw, sum(rh)), 'white')
d = ImageDraw.Draw(canvas)
y = 0
for r in range(rows):
    for c in range(cols):
        k = r * cols + c
        if k >= len(ims): break
        name, im = ims[k]
        canvas.paste(im, (c * cw, y))
        d.rectangle([c * cw, y, c * cw + 150, y + 14], fill='black'); d.text((c * cw + 3, y + 1), name[:24], fill='yellow')
    y += rh[r]
canvas.save(out, quality=88)
print(out, canvas.size)
