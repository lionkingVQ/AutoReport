#!/usr/bin/env python3
"""Turns the brush previews of the real Artasy app into the strokes the page paints in the visitor's palette.

In   data/brush-samples/NN-name.webp       the white preview box of every brush, tool and texture of the app (659 x 257 px, cut from screenshots)
     data/brush-samples/icon-NN-name.webp  the thumbnail of every texture (64 x 64 px)
Out  img/brush/<key>.webp                  the stroke as a grey picture: white = full paint, black = no paint (1200 x 440, twice the app's canvas)
     img/brush/swatches.webp               the 13 texture thumbnails side by side, for the chips

Nothing is redrawn or traced. Every preview is one color painted on white, so how far a pixel is from white says how much paint is there;
the strongest pixels count as full paint. The page then paints that very stroke in any palette (the Bucket is a plain rounded rectangle
and has no picture).

Prints the lines of the BRUSHES table in app.js: where each stroke starts and ends, so the palette is spread across the stroke itself
and the reveal runs from its first to its last pixel.

Run:  python3 tools/build_brushes.py
"""
import os
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SRC = os.path.join(WEB, 'data', 'brush-samples')
OUT = os.path.join(WEB, 'img', 'brush')
CANVAS = (29, 18, 629, 238)      # the drawing area of the app inside its 659 x 257 preview box (600 x 220, rounded corners); everything is painted inside it
SCALE = 2
KEEP_LOSSLESS = 70 * 1024        # a mask that stays under this is kept exact, a bigger (grainy) one is stored at quality 90

# key, preview, share of the strongest pixels that counts as full paint (%), sharpen the edges after enlarging
ITEMS = [
    ('ball',       '01-ball-pen',           99.0, True),
    ('brush',      '02-brush',              99.7, False),
    ('pencil',     '03-pencil',             99.0, False),
    ('water',      '04-watercolor',         99.5, False),
    ('spray',      '05-spray',              99.0, False),
    ('soft',       '06-soft-brush',         99.5, False),
    ('air',        '07-airbrush',           99.0, False),
    ('light',      '08-light-pen',          99.5, True),
    ('star',       '09-starlight',          99.0, True),
    ('splat',      '10-splatter',           99.0, True),
    ('pastel',     '11-pastel',             99.0, False),
    ('grain',      '12-grain',              99.0, False),
    ('sign',       '13-autograph',          99.0, True),
    ('p-halloween', '15-halloween',         99.0, True),
    ('p-dot',      '16-polka-dot',          99.0, True),
    ('p-heart',    '17-polka-heart',        99.5, True),
    ('p-wave',     '18-cloudy-waves',       99.5, True),
    ('p-flower',   '19-flowers',            99.5, True),
    ('p-wood',     '20-straight-woodgrain', 99.0, True),
    ('p-cross',    '21-cross-woodgrain',    99.0, True),
    ('p-stripe',   '22-inky-stripes',       99.0, True),
    ('p-grid',     '23-linen-grid',         99.0, True),
    ('p-floral',   '24-floral-dots',        99.0, True),
    ('p-bow',      '25-ribbon-bows',        99.5, True),
    ('p-ink',      '26-midnight-ink',       99.0, True),
    ('p-snow',     '27-snowflake',          99.5, True),
]


def stroke_mask(preview, full_paint, sharpen):
    """-> (grey picture, alpha 0..1 at the app's own size)"""
    im = Image.open(os.path.join(SRC, preview + '.webp')).convert('RGB').crop(CANVAS)
    p = np.asarray(im).astype(np.float32)
    d = np.sqrt(((255 - p) ** 2).sum(2))             # distance from the white paper
    d[d < 5] = 0
    a = np.clip(d / np.percentile(d[d > 12], full_paint), 0, 1)
    big = Image.fromarray((a * 255 + .5).astype(np.uint8), 'L').resize((a.shape[1] * SCALE, a.shape[0] * SCALE), Image.LANCZOS)
    if sharpen:
        big = big.filter(ImageFilter.UnsharpMask(radius=1.4, percent=110, threshold=1))
    return big, a


def span(weight, lo=.01, hi=.99):
    c = np.cumsum(weight) / weight.sum()
    return int(np.searchsorted(c, lo)), int(np.searchsorted(c, hi))


def save(img, path):
    img.save(path, 'WEBP', lossless=True, quality=100, method=6)
    if os.path.getsize(path) > KEEP_LOSSLESS:
        img.save(path, 'WEBP', quality=90, method=6)
    return os.path.getsize(path)


def main():
    os.makedirs(OUT, exist_ok=True)
    total = 0
    rows = []
    for key, preview, full_paint, sharpen in ITEMS:
        big, a = stroke_mask(preview, full_paint, sharpen)
        size = save(big, os.path.join(OUT, key + '.webp'))
        total += size
        x0, x1 = span(a.sum(0)); y0, y1 = span(a.sum(1))
        rows.append("['%s', %d, %d, %d, %d]" % (key, x0, x1, y0, y1))
        print('%-12s %5.1f KB   x %3d-%3d  y %3d-%3d' % (key, size / 1024, x0, x1, y0, y1))
    icons = sorted(f for f in os.listdir(SRC) if f.startswith('icon-'))
    sheet = Image.new('RGB', (64 * len(icons), 64))
    for i, f in enumerate(icons):
        sheet.paste(Image.open(os.path.join(SRC, f)).convert('RGB'), (64 * i, 0))
    total += save(sheet, os.path.join(OUT, 'swatches.webp'))
    print('swatches.webp: %d thumbnails' % len(icons))
    print('total %.0f KB' % (total / 1024))
    print('\n// key, x from, x to, y from, y to (in the 600 x 220 canvas)\n' + ',\n'.join(rows))


if __name__ == '__main__':
    main()
