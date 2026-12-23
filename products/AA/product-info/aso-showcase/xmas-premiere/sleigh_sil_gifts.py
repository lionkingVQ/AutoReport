"""Bóng xe trượt tuyết: Santa + 3 tuần lộc kéo, quà chất trong xe và quà rơi/bay theo SAU xe. -> xel/sleigh_sil_gifts.png"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from xmas_elements import wrap, GOLD  # noqa: E402
from xmas_elements4 import reindeer_sil  # noqa: E402

COL, RIB = "#150B3A", "#3B2790"


def gift(x, y, s, rot):
    w = s
    return (f'<g transform="translate({x} {y}) rotate({rot})" fill="{COL}"><rect x="{-w / 2}" y="{-w / 2}" width="{w}" height="{w}" rx="5"/>'
            f'<rect x="{-w * .09}" y="{-w / 2}" width="{w * .18}" height="{w}" fill="{RIB}"/><rect x="{-w / 2}" y="{-w * .09}" width="{w}" height="{w * .18}" fill="{RIB}"/>'
            f'<path d="M0 {-w / 2} C{-w * .42} {-w * .98} {-w * .62} {-w * .5} {-w * .14} {-w * .46}Z M0 {-w / 2} C{w * .42} {-w * .98} {w * .62} {-w * .5} {w * .14} {-w * .46}Z"/></g>')


def spark4(x, y, r, col="#FFE9B8"):
    return f'<path d="M{x} {y - r} L{x + r * .22} {y - r * .22} L{x + r} {y} L{x + r * .22} {y + r * .22} L{x} {y + r} L{x - r * .22} {y + r * .22} L{x - r} {y} L{x - r * .22} {y - r * .22}Z" fill="{col}" opacity=".9"/>'


def build():
    defs = f'<filter id="gl" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="0" stdDeviation="5" flood-color="{GOLD}" flood-opacity=".85"/></filter>'
    g = '<g filter="url(#gl)">'
    for i, (x, y) in enumerate(((760, 120), (560, 140), (370, 160))):
        g += reindeer_sil(x, y, .95 - i * .04, False, COL)
    g += f'<path d="M720 130 C640 150 560 150 480 160 C420 168 340 176 280 186" fill="none" stroke="{COL}" stroke-width="5"/>'
    g += (f'<path d="M30 160 C30 230 100 262 190 262 L300 262 C380 262 440 224 452 160Z" fill="{COL}"/><path d="M440 168 C480 160 494 120 474 84 C470 120 456 142 436 152Z" fill="{COL}"/>'
          f'<path d="M20 292 C100 306 330 306 430 292 C470 284 486 258 464 238" fill="none" stroke="{COL}" stroke-width="12" stroke-linecap="round"/><path d="M110 262 L110 292 M330 262 L330 292" stroke="{COL}" stroke-width="9"/>'
          f'<circle cx="260" cy="104" r="26" fill="{COL}"/><path d="M238 98 C246 56 284 44 306 62 L294 92Z" fill="{COL}"/><circle cx="308" cy="58" r="10" fill="{COL}"/>'
          f'<path d="M230 160 C228 130 246 118 270 118 C298 118 314 134 316 160Z" fill="{COL}"/>')
    # bao tải + quà chất ở đuôi xe
    g += f'<path d="M60 170 C40 110 70 60 120 62 C170 64 190 120 176 170Z" fill="{COL}"/><path d="M96 66 C104 48 138 48 146 66" fill="none" stroke="{RIB}" stroke-width="7" stroke-linecap="round"/>'
    g += gift(184, 130, 64, 8) + gift(120, 38, 54, -10)
    # quà bay/rơi theo SAU xe (bên trái)
    g += gift(-40, 190, 70, -14) + gift(-150, 236, 58, 18) + gift(-250, 190, 50, -20) + gift(-340, 250, 42, 12)
    g += '</g>'
    sp = "".join(spark4(x, y, r) for x, y, r in ((-95, 110, 16), (-205, 150, 12), (-300, 120, 14), (-390, 190, 10), (-190, 300, 12)))
    return wrap(g + sp, vb="-440 -10 1360 350", w=2040, extra_defs=defs)


if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    svg = build()
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 2040, "height": 525}, device_scale_factor=1)
        pg.set_content(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
        pg.wait_for_timeout(200)
        pg.screenshot(path=str(HERE / "xel" / "sleigh_sil_gifts.png"), omit_background=True)
        b.close()
    print("ok")
