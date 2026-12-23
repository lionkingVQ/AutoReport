#!/usr/bin/env python3
"""Builds the two brand fonts of Artasy as the small WOFF2 files the page loads (nothing is drawn or traced).

In   products/AA/product-info/brand-assets/fonts/petrona/Petrona[wght].ttf   headings (Figma: Font/family/Headline)
     products/AA/product-info/brand-assets/fonts/manrope/Manrope[wght].ttf   text, buttons, labels (Figma: Font/family/Body)
Out  fonts/petrona.woff2, fonts/manrope.woff2 (+ OFL.txt of each)

Both are variable fonts (weight axis). The page only uses weights 400 to 800, so the axis is trimmed to that range, then the fonts are
cut down to the letters the site can show: English, the accents of Western European languages and Vietnamese, the usual punctuation and
the arrow; Manrope also keeps Cyrillic (one artist name on the shelf is written in it). Petrona has no italic in the brand folder, so the
page never uses italic.

Needs (only to rebuild; the built files are committed):  python3 -m pip install fonttools brotli
Run:  python3 tools/build_fonts.py
"""
import io
import os
import shutil

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)


def _repo_root(start):
    """Gốc repo = thư mục cha gần nhất có cả scripts/ và config/ (trang nằm ở products/<MÃ>/web/)."""
    p = os.path.abspath(start)
    while True:
        if os.path.isdir(os.path.join(p, 'scripts')) and os.path.isdir(os.path.join(p, 'config')):
            return p
        parent = os.path.dirname(p)
        if parent == p:
            raise SystemExit('Không tìm thấy gốc repo (thư mục có scripts/ và config/) phía trên ' + start)
        p = parent


REPO = _repo_root(WEB)
SRC = os.path.join(REPO, 'products', 'AA', 'product-info', 'brand-assets', 'fonts')
OUT = os.path.join(WEB, 'fonts')

LATIN = '0020-007E,00A0-00FF,0100-017F,0192,01A0-01A1,01AF-01B0,0218-021B,02C6,02DC,0300-0304,0306-0309,030F,0323,0329,' \
        '1E00-1EFF,2000-206F,20AB,20AC,2122,2190-2193,2212,2215'
CYRILLIC = '0400-04FF'
FONTS = [  # file, folder, unicodes
    ('petrona', 'petrona/Petrona[wght].ttf', LATIN),
    ('manrope', 'manrope/Manrope[wght].ttf', LATIN + ',' + CYRILLIC),
]


def unicodes(spec):
    out = []
    for part in spec.split(','):
        a, _, b = part.partition('-')
        out.extend(range(int(a, 16), int(b or a, 16) + 1))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, rel, spec in FONTS:
        font = TTFont(os.path.join(SRC, rel))
        font = instancer.instantiateVariableFont(font, {'wght': (400, 800)})
        buf = io.BytesIO()                           # save and reload: the subsetter trips over the lazily loaded variations of a freshly trimmed font
        font.save(buf)
        buf.seek(0)
        font = TTFont(buf)
        opts = subset.Options()
        opts.flavor = 'woff2'
        opts.layout_features = ['kern', 'liga', 'calt', 'ccmp', 'locl', 'mark', 'mkmk', 'case', 'tnum', 'lnum']
        opts.name_IDs = [1, 2, 3, 4, 6]
        opts.notdef_outline = True
        sub = subset.Subsetter(opts)
        sub.populate(unicodes=unicodes(spec))
        sub.subset(font)
        path = os.path.join(OUT, name + '.woff2')
        font.flavor = 'woff2'
        font.save(path)
        shutil.copyfile(os.path.join(SRC, os.path.dirname(rel), 'OFL.txt'), os.path.join(OUT, 'OFL-' + name + '.txt'))
        print('%-8s %6.1f KB  %s' % (name, os.path.getsize(path) / 1024, path))


if __name__ == '__main__':
    main()
