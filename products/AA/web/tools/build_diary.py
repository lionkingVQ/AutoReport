#!/usr/bin/env python3
"""Colors a few real Artasy pages with real Artasy palettes, like the Bucket tool does: one tap fills one space.

These are the pages of the "Your diary" section: every day of the week has its own page (see WEEK in app.js). The pages of the days before today
are shown finished, today's page is shown blank and colors itself when the visitor taps it.
Nothing is redrawn: the black lines of the page stay exactly as drawn, only the white spaces between them are filled.

In   img/col/p/<id>.webp   the line art of a collection page (512 px, black lines on white)
Out  img/diary/<id>.webp        the same page, every space filled with a color of the palette
     img/diary/<id>-line.webp   the lines alone on a see-through background (the blank page the color blooms out of; no blend mode needed)

How a page is colored
  1. Every space (a group of connected white pixels) is found; specks smaller than 30 pixels are treated as part of the line.
  2. A space that touches the edge of the page and is large is the paper around the drawing: it stays cream.
  3. The others, biggest first, each take a color of the palette: big spaces get a light tint of it (walls, floors, blankets), small ones
     the full color (buttons, flowers); two touching spaces are never given alike colors; a dark swatch is kept for small parts.
  4. The lines are laid back on top, so the page keeps its hand-drawn look.
The pick has a little chance in it, so every page has a fixed seed: the same command always gives the same pages. To change how a page
looks change its palette or seed in PAGES and run again (add a new page: add a line, then add it to WEEK in app.js).

Needs only Pillow and numpy.   Run:  python3 tools/build_diary.py
"""
import os
import random
from collections import deque

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SRC = os.path.join(WEB, 'img', 'col', 'p')
OUT = os.path.join(WEB, 'img', 'diary')

# swatches of the palettes as they are in the app (see PALETTES in app.js); near-black swatches are left out
PALETTES = {
    'Rustic Autumn': ['#982e25', '#ad481e', '#bc6c27', '#e29f37', '#e6d9ac', '#a1d0be', '#429195', '#265d71'],
    'Velvet Dermis': ['#588f8a', '#68abb1', '#e95e5b', '#ec8a72', '#6a425a', '#884e67', '#de6578', '#e28482', '#eaa797'],
    'Moonlit': ['#74a4ea', '#6280c5', '#5067cb', '#4047b2', '#d2cbf3', '#b8b2e3', '#a4a8ee', '#8863e2', '#dcfbff', '#b1d7f3'],
    'Macaroon': ['#fdd4c9', '#fd94b2', '#d9b0d5', '#8b9fd2', '#83c7ef', '#49deda', '#75c5b1', '#8de6f5', '#bce3d9', '#f3e1e7'],
    'Forest Bloom': ['#d0b9d2', '#d6a1da', '#c67bb6', '#c864a4', '#9c527d', '#78a389', '#578146', '#476322', '#2f4b2d'],
    'Skin': ['#5f4439', '#815e4f', '#a27264', '#c2947e', '#deb374', '#dba487', '#fcb79c', '#ffceb3', '#f4e9b4'],
    'Basic': ['#977cb3', '#69bcc4', '#d0956d', '#a35e57', '#d76b69', '#e19259', '#eac56a', '#8fb270', '#569b7e', '#356b54'],
}

# page id (title in the admin), palette, seed; in the order of the week, Monday first (app.js has the same pages in WEEK)
PAGES = [
    ('1940140001', 'Moonlit', 2),           # Mon: Cozy Creative Space with Animal Friends
    ('2910360001', 'Skin', 5),              # Tue: Cozy Marshmallow Mug Sketch
    ('1980130001', 'Macaroon', 11),         # Wed: Bubble Bath Bliss
    ('1830060001', 'Velvet Dermis', 7),     # Thu: Holiday Story Time by the Fireplace
    ('1980040001', 'Rustic Autumn', 3),     # Fri: Cozy Tent Playtime
    ('1940130001', 'Basic', 2),             # Sat: Baking Bears
    ('1940180001', 'Forest Bloom', 4),      # Sun: Cozy Bear's Naptime
]
LINE_ONLY = []                               # pages that only need their line art (every page of the week is also shown colored, so none now)
INK = (30, 28, 34)                           # the ink of the line art layer
INK_GRAY = 24                                # how dark the lines of the pages are at their darkest
PAPER = np.array([255, 251, 244], float)     # the cream of the paper around the drawing
MIN_AREA = 30                                # smaller white specks count as line
EDGE_PAPER = 0.04                            # a space this big (share of the page) that touches the edge is paper


def rgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)


def label(free):
    """Number the groups of connected free pixels (4 neighbors): 0 = line, 1... = spaces."""
    h, w = free.shape
    lab = np.zeros((h, w), np.int32)
    fr, lb, n = free.ravel(), lab.ravel(), 0
    for s in range(h * w):
        if not fr[s] or lb[s]:
            continue
        n += 1
        lb[s] = n
        q = deque([s])
        while q:
            p = q.popleft()
            y, x = divmod(p, w)
            for ok, k in ((x > 0, p - 1), (x < w - 1, p + 1), (y > 0, p - w), (y < h - 1, p + w)):
                if ok and fr[k] and not lb[k]:
                    lb[k] = n
                    q.append(k)
    return lab, n


def spread(lab, steps=10):
    """Give every line pixel the number of the nearest space, so the color also lies under the line and its soft edge."""
    lab = lab.copy()
    for _ in range(steps):
        gap = lab == 0
        if not gap.any():
            break
        new = lab.copy()
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            shifted = np.roll(lab, (dy, dx), (0, 1))
            m = gap & (new == 0) & (shifted > 0)
            new[m] = shifted[m]
        lab = new
    return lab


def tint(fraction):
    """How much white goes into a color: the bigger the space, the lighter."""
    if fraction > .10:
        return .62
    if fraction > .03:
        return .42
    if fraction > .008:
        return .22
    return .04


def color_page(pid, palette, seed):
    gray = np.asarray(Image.open(os.path.join(SRC, pid + '.webp')).convert('L'), float)
    h, w = gray.shape
    lab, n = label(gray >= 205)
    area = np.bincount(lab.ravel(), minlength=n + 1)
    area[0] = 0
    keep = [i for i in range(1, n + 1) if area[i] >= MIN_AREA]
    remap = np.zeros(n + 1, np.int32)
    for k, i in enumerate(keep, 1):
        remap[i] = k
    lab, n = remap[lab], len(keep)
    area = np.bincount(lab.ravel(), minlength=n + 1)
    area[0] = 0
    filled = spread(lab)

    touch = {}                                           # how long the border between two spaces is
    for a, b in ((filled[:, :-1], filled[:, 1:]), (filled[:-1, :], filled[1:, :])):
        m = (a != b) & (a > 0) & (b > 0)
        for x, y in zip(a[m].tolist(), b[m].tolist()):
            k = (min(x, y), max(x, y))
            touch[k] = touch.get(k, 0) + 1
    near = {i: set() for i in range(1, n + 1)}
    for (x, y), c in touch.items():
        if c >= 12:
            near[x].add(y)
            near[y].add(x)

    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])).tolist()) - {0}
    paper = {i for i in edge if area[i] > EDGE_PAPER * h * w}
    swatches = [rgb(c) for c in PALETTES[palette]]
    light = [(.2126 * c[0] + .7152 * c[1] + .0722 * c[2]) / 255 for c in swatches]
    dice = random.Random(seed)
    color, used = {}, [0] * len(swatches)
    for i in sorted((i for i in range(1, n + 1) if i not in paper), key=lambda i: -area[i]):
        share = area[i] / (h * w)
        t = tint(share)
        best = None
        for k, c in enumerate(swatches):
            tinted = c + (255 - c) * t
            cost = dice.random() * .45 + .12 * used[k]
            if share > .02 and light[k] < .28:
                cost += 1.2                              # dark swatches are for small parts
            for j in near[i]:
                if j in color:
                    d = np.abs(color[j] - tinted).sum() / 765
                    if d < .16:
                        cost += (.16 - d) * 14           # touching spaces must look different
            if best is None or cost < best[0]:
                best = (cost, k, tinted)
        color[i] = best[2]
        used[best[1]] += 1
    table = np.zeros((n + 1, 3))
    table[0] = PAPER
    for i in range(1, n + 1):
        table[i] = PAPER if i in paper else color[i]
    out = table[filled] * (gray / 255.0)[..., None]      # lines (dark) stay dark, white spaces take the color
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)), n


def line_art(pid):
    """The black lines of the page alone, on a see-through background: the page lays the colored picture over it and the color blooms in."""
    gray = np.asarray(Image.open(os.path.join(SRC, pid + '.webp')).convert('L'), float)
    rgba = np.zeros(gray.shape + (4,), np.uint8)
    rgba[..., :3] = INK
    rgba[..., 3] = np.clip((255 - gray) * 255.0 / (255 - INK_GRAY), 0, 255)     # the darkest line pixel is fully inked, the soft edge stays soft
    return Image.fromarray(rgba, 'RGBA')


def main():
    os.makedirs(OUT, exist_ok=True)
    for pid, palette, seed in PAGES:
        img, n = color_page(pid, palette, seed)
        path = os.path.join(OUT, pid + '.webp')
        img.save(path, 'WEBP', quality=88, method=6)
        print('%s  %-14s seed %-3d %3d spaces  %5.1f KB' % (pid, palette, seed, n, os.path.getsize(path) / 1024))
    for pid in [p[0] for p in PAGES] + LINE_ONLY:
        path = os.path.join(OUT, pid + '-line.webp')
        line_art(pid).save(path, 'WEBP', lossless=True, quality=90, method=6)
        print('%s  line art           %5.1f KB' % (pid, os.path.getsize(path) / 1024))


if __name__ == '__main__':
    main()
