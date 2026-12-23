#!/usr/bin/env python3
"""Cuts the picture of the first screen into the sizes the page loads.

In   products/AA/product-info/aso-showcase/reference/creative-header_21x9.jpg   the raspberry forest of the App Store header (1920 x 823)
Out  img/hero.webp     full size, for computers and tablets
     img/hero-s.webp   smaller, for phones

The picture is the Header of the App Store product page (Leader approved, 23/10/2026): an Artasy page whose two sides were extended with
GPT Image (see products/AA/product-info/aso-showcase/sources/header_panorama_PROMPT.txt). The page's rule is "no AI images", so this is
the one exception to confirm; to change the hero put another 21:9 picture in the same two file names (or run this with another source).

Run:  python3 tools/build_hero.py [source.jpg]
"""
import os
import sys

from PIL import Image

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
DEFAULT = os.path.join(REPO, 'products', 'AA', 'product-info', 'aso-showcase', 'reference', 'creative-header_21x9.jpg')
SIZES = [('hero.webp', 1920, 74), ('hero-s.webp', 1100, 70)]


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else DEFAULT
    im = Image.open(src).convert('RGB')
    for name, width, quality in SIZES:
        out = im if im.width <= width else im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        path = os.path.join(WEB, 'img', name)
        out.save(path, 'WEBP', quality=quality, method=6)
        print('%-14s %dx%d  %6.1f KB' % (name, out.width, out.height, os.path.getsize(path) / 1024))


if __name__ == '__main__':
    main()
