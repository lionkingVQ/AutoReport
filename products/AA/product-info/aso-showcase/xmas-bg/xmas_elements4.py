#!/usr/bin/env python3
"""Element riêng cho BACKGROUND Giáng sinh: xe trượt tuyết chất đầy quà, đoàn tuần lộc kéo xe bay (bóng đêm), nhà gỗ tuyết có đèn, người tuyết đội mũ ông già Noel, đèn lồng,
ụ tuyết. Cảnh sâu (nhà, bóng bay) dựng KHÔNG viền trắng để hoà vào nền; đồ tiền cảnh giữ viền trắng kiểu nhãn dán."""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from xmas_elements import wrap, outline, RED, DRED, GOLD, DGOLD, PINE, DPINE, LPINE, CREAM, PINK  # noqa: E402

OUT = HERE / "xel"
INK = "#3E3B47"


def gift_box(x, y, w, h, col, rib):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fff" stroke="#fff" stroke-width="12"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{col}"/>'
            f'<rect x="{x + w / 2 - 12}" y="{y}" width="24" height="{h}" fill="{rib}"/><rect x="{x}" y="{y + h / 2 - 12}" width="{w}" height="24" fill="{rib}" opacity=".95"/>'
            f'<path d="M{x + w / 2} {y} C{x + w / 2 - 40} {y - 34} {x + w / 2 - 66} {y - 8} {x + w / 2 - 30} {y + 4}Z M{x + w / 2} {y} C{x + w / 2 + 40} {y - 34} {x + w / 2 + 66} {y - 8} {x + w / 2 + 30} {y + 4}Z" fill="{rib}" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>')


def sleigh_loaded():
    """Xe trượt tuyết của ông già Noel nhìn ngang: thân đỏ cong, viền vàng, lướt ván vàng, chất đầy quà + bao tải + mũ."""
    inner = ""
    # ván trượt vàng + thanh chống
    run = "M30 372 C140 396 470 396 570 372 C620 360 640 322 612 296"
    inner += f'<path d="{run}" fill="none" stroke="#fff" stroke-width="40" stroke-linecap="round"/><path d="{run}" fill="none" stroke="{GOLD}" stroke-width="22" stroke-linecap="round"/><path d="{run}" fill="none" stroke="{DGOLD}" stroke-width="5" stroke-linecap="round" transform="translate(0 6)"/>'
    for x in (170, 440):
        inner += f'<path d="M{x} 300 L{x} 380" stroke="#fff" stroke-width="30" stroke-linecap="round"/><path d="M{x} 300 L{x} 380" stroke="{DGOLD}" stroke-width="14" stroke-linecap="round"/>'
    # quà phía sau
    inner += gift_box(120, 70, 120, 110, "#8FB8FF", "#fff") + gift_box(250, 40, 110, 140, PINE, GOLD) + gift_box(370, 78, 120, 104, PINK, "#fff")
    # bao tải
    sack = "M470 190 C440 120 470 60 540 60 C610 60 650 120 620 190Z"
    inner += f'<path d="{sack}" fill="#fff" stroke="#fff" stroke-width="14" stroke-linejoin="round"/><path d="{sack}" fill="#C98F5E"/><path d="M505 62 C520 40 560 40 575 62" fill="none" stroke="{RED}" stroke-width="12" stroke-linecap="round"/><path d="M490 100 C500 150 495 170 492 188" stroke="#fff" stroke-opacity=".4" stroke-width="10" stroke-linecap="round" fill="none"/>'
    # thân xe
    body = "M50 190 C50 290 130 330 240 330 L430 330 C540 330 600 280 616 190Z"
    inner += f'<path d="{body}" fill="#fff" stroke="#fff" stroke-width="22" stroke-linejoin="round"/><path d="{body}" fill="{RED}"/>'
    inner += f'<path d="M50 190 C50 290 130 330 240 330 L430 330 C540 330 600 280 616 190" fill="none" stroke="{DRED}" stroke-width="10" opacity=".35" transform="translate(0 -14)"/>'
    inner += f'<path d="M30 186 L636 186" stroke="#fff" stroke-width="30" stroke-linecap="round"/><path d="M30 186 L636 186" stroke="{GOLD}" stroke-width="16" stroke-linecap="round"/>'
    inner += f'<path d="M600 200 C650 190 668 130 640 84 C634 130 616 160 590 176Z" fill="#fff" stroke="#fff" stroke-width="14" stroke-linejoin="round"/><path d="M600 200 C650 190 668 130 640 84 C634 130 616 160 590 176Z" fill="{RED}"/>'
    inner += '<path d="M120 230 C150 262 200 280 250 282" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="12" stroke-linecap="round"/>'
    # hoa văn vàng trên thân
    for x in (210, 300, 390):
        inner += f'<circle cx="{x}" cy="256" r="12" fill="{GOLD}" stroke="#fff" stroke-width="4"/>'
    # mũ ông già Noel đặt lên chồng quà
    hat = "M262 40 C276 -6 330 -22 372 -10 C390 24 384 70 392 90Z"
    inner += f'<path d="{hat}" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/><path d="{hat}" fill="{RED}"/><rect x="252" y="80" width="150" height="26" rx="13" fill="#fff"/><rect x="256" y="84" width="142" height="18" rx="9" fill="{CREAM}"/><circle cx="378" cy="-14" r="20" fill="#fff"/><circle cx="378" cy="-14" r="15" fill="{CREAM}"/>'
    # cành ô rô trước xe
    inner += f'<path d="M60 220 C90 190 126 200 140 230 C112 246 80 244 60 220Z" fill="#fff" stroke="#fff" stroke-width="8"/><path d="M60 220 C90 190 126 200 140 230 C112 246 80 244 60 220Z" fill="{PINE}"/><circle cx="100" cy="226" r="11" fill="{RED}" stroke="#fff" stroke-width="4"/><circle cx="118" cy="232" r="9" fill="{RED}" stroke="#fff" stroke-width="4"/>'
    return wrap(inner, vb="0 -50 700 470", w=1400)


def reindeer_sil(x, y, s=1.0, flip=False, col="#150B3A"):
    """Bóng tuần lộc phi nước đại (thân + cổ + đầu + gạc + 4 chân duỗi)."""
    g = f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})" fill="{col}" stroke="{col}" stroke-linecap="round" stroke-linejoin="round">'
    g += '<ellipse cx="0" cy="0" rx="62" ry="26" stroke="none"/>'
    g += '<path d="M42 -10 C58 -34 70 -52 86 -60 L106 -52 C98 -42 88 -30 74 -6Z" stroke="none"/>'
    g += '<ellipse cx="98" cy="-60" rx="22" ry="14" transform="rotate(-18 98 -60)" stroke="none"/><path d="M110 -64 L132 -58" stroke-width="12"/>'
    g += '<path d="M92 -72 C90 -96 80 -110 66 -118 M84 -96 C70 -96 62 -100 54 -108 M96 -76 C104 -100 116 -112 130 -116 M108 -98 C118 -98 126 -102 132 -110" fill="none" stroke-width="5"/>'
    g += '<path d="M-52 4 L-86 -4" stroke-width="12"/>'  # đuôi
    g += '<path d="M40 14 L84 38 L106 30" fill="none" stroke-width="10"/><path d="M28 16 L66 48 L86 48" fill="none" stroke-width="10"/>'          # chân trước duỗi
    g += '<path d="M-34 16 L-76 34 L-100 24" fill="none" stroke-width="10"/><path d="M-20 18 L-60 50 L-82 48" fill="none" stroke-width="10"/>'      # chân sau duỗi
    g += f'<circle cx="132" cy="-58" r="8" fill="{RED}" stroke="none"/></g>'
    return g


def sleigh_flying():
    """Đoàn xe trượt tuyết bay: 3 tuần lộc + xe + ông già Noel, bóng tối viền vàng nhạt (đặt cắt ngang mặt trăng)."""
    col = "#150B3A"
    defs = f'<filter id="gl" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="0" stdDeviation="5" flood-color="{GOLD}" flood-opacity=".85"/></filter>'
    inner = '<g filter="url(#gl)">'
    for i, (x, y) in enumerate(((760, 120), (560, 140), (370, 160))):
        inner += reindeer_sil(x, y, .95 - i * .04, False, col)
    inner += f'<path d="M720 130 C640 150 560 150 480 160 C420 168 340 176 280 186" fill="none" stroke="{col}" stroke-width="5"/>'
    # xe
    inner += (f'<path d="M30 160 C30 230 100 262 190 262 L300 262 C380 262 440 224 452 160Z" fill="{col}"/><path d="M440 168 C480 160 494 120 474 84 C470 120 456 142 436 152Z" fill="{col}"/>'
              f'<path d="M20 292 C100 306 330 306 430 292 C470 284 486 258 464 238" fill="none" stroke="{col}" stroke-width="12" stroke-linecap="round"/><path d="M110 262 L110 292 M330 262 L330 292" stroke="{col}" stroke-width="9"/>'
              f'<circle cx="190" cy="104" r="26" fill="{col}"/><path d="M168 98 C176 56 214 44 236 62 L224 92Z" fill="{col}"/><circle cx="238" cy="58" r="10" fill="{col}"/>'
              f'<path d="M160 160 C158 130 176 118 200 118 C228 118 244 134 246 160Z" fill="{col}"/>'
              f'<path d="M270 150 C250 110 290 70 330 92 C360 112 350 150 340 160Z" fill="{col}"/>')
    inner += '</g>'
    return wrap(inner, vb="0 0 900 340", w=1800, extra_defs=defs)


def cabin():
    """Nhà gỗ phủ tuyết (cảnh sâu, không viền trắng): tường gỗ, mái tuyết, ống khói + khói, cửa sổ sáng, cửa đỏ + vòng nguyệt quế, đèn dây dưới mái."""
    inner = ""
    # khói
    for i, (x, y, r, o) in enumerate(((418, 40, 22, .75), (440, 6, 28, .6), (470, -34, 34, .45), (506, -78, 40, .3))):
        inner += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#EDE4FF" opacity="{o}"/>'
    # ống khói
    inner += '<rect x="396" y="60" width="52" height="110" fill="#8B4A3C"/><rect x="388" y="52" width="68" height="20" rx="8" fill="#fff"/><path d="M396 100 H448 M396 130 H448" stroke="#6E3A30" stroke-width="4"/>'
    # tường gỗ
    inner += '<rect x="70" y="190" width="440" height="250" fill="#8B5A3C"/>'
    for y in range(206, 440, 26):
        inner += f'<path d="M70 {y} H510" stroke="#6F442C" stroke-width="5"/><circle cx="{80 + (y * 7) % 400}" cy="{y - 12}" r="3.5" fill="#6F442C"/>'
    inner += '<rect x="70" y="190" width="14" height="250" fill="#6F442C"/><rect x="496" y="190" width="14" height="250" fill="#6F442C"/>'
    # mái + tuyết
    inner += '<path d="M40 214 L290 70 L540 214Z" fill="#A5493A"/><path d="M40 214 L290 70 L540 214 L520 214 L290 92 L60 214Z" fill="#7C2F26" opacity=".35"/>'
    inner += '<path d="M24 224 C60 188 120 196 170 168 L290 58 L410 168 C460 196 520 188 556 224 C530 240 500 226 470 236 C440 248 420 232 390 240 C360 250 330 236 290 240 C250 236 220 250 190 240 C160 232 140 248 110 236 C80 226 50 240 24 224Z" fill="#fff"/>'
    inner += '<path d="M60 238 C120 252 160 238 200 250 C240 258 280 244 320 252 C360 246 400 256 440 246 C480 240 520 250 540 238" fill="none" stroke="#C9B8F0" stroke-width="8" stroke-linecap="round" opacity=".7"/>'
    # cửa sổ sáng
    for x in (110, 372):
        inner += (f'<rect x="{x}" y="276" width="96" height="86" rx="6" fill="#5A3A28"/><rect x="{x + 8}" y="284" width="80" height="70" fill="#FFD66B"/><rect x="{x + 8}" y="284" width="80" height="70" fill="#fff" opacity=".18"/>'
                  f'<path d="M{x + 48} 284 V354 M{x + 8} 319 H{x + 88}" stroke="#5A3A28" stroke-width="6"/><rect x="{x - 10}" y="362" width="116" height="12" rx="4" fill="#fff"/>')
        inner += f'<circle cx="{x + 48}" cy="319" r="70" fill="#FFD66B" opacity=".14"/>'
    # cửa + vòng nguyệt quế
    inner += '<rect x="244" y="286" width="92" height="154" rx="8" fill="#5A3A28"/><rect x="252" y="294" width="76" height="146" rx="6" fill="#C8102E"/><circle cx="316" cy="372" r="5" fill="#F4C542"/>'
    inner += f'<circle cx="290" cy="330" r="24" fill="none" stroke="{PINE}" stroke-width="12"/><circle cx="278" cy="316" r="5" fill="{RED}"/><circle cx="300" cy="346" r="5" fill="{RED}"/><path d="M290 352 L280 366 M290 352 L300 366" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
    # tuyết đọng chân nhà
    inner += '<path d="M40 440 C90 420 150 432 210 424 C270 418 330 432 390 424 C450 418 500 430 548 440 L548 470 L40 470Z" fill="#fff"/>'
    # đèn dây dưới mái
    cols = ["#C8102E", "#F4C542", "#8FB8FF", "#7FD99A"]
    inner += '<path d="M70 228 C180 262 250 262 290 228 C330 262 400 262 510 228" fill="none" stroke="#3A2A18" stroke-width="3"/>'
    for i, x in enumerate(range(92, 500, 46)):
        yy = 228 + 28 * math.sin((x - 70) / 440 * math.pi * 2) * -1 * 0 + (30 if 70 < x < 290 else 30) * math.sin(((x - 70) % 220) / 220 * math.pi)
        inner += f'<circle cx="{x}" cy="{yy + 8:.0f}" r="11" fill="{cols[i % 4]}"/><circle cx="{x}" cy="{yy + 8:.0f}" r="22" fill="{cols[i % 4]}" opacity=".25"/>'
    return wrap(inner, vb="0 -110 580 600", w=1160)


def snowman_santa():
    """Người tuyết đội mũ ông già Noel, khăn đỏ, mũi cà rốt, tay cành cây (tiền cảnh, viền trắng nhãn dán)."""
    inner = ""
    for cx, cy, r in ((200, 300, 100), (200, 190, 72), (200, 104, 52)):
        inner += f'<circle cx="{cx}" cy="{cy}" r="{r + 9}" fill="#fff"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#F4F0FF" stroke="#CFC3EC" stroke-width="6"/>'
    inner += '<path d="M130 336 C150 378 250 378 270 336" fill="none" stroke="#DCD2F5" stroke-width="10" stroke-linecap="round" opacity=".7"/>'
    hat = "M146 80 C150 30 190 4 250 8 C270 38 262 70 268 86Z"
    inner += f'<path d="{hat}" fill="#fff" stroke="#fff" stroke-width="14" stroke-linejoin="round"/><path d="{hat}" fill="{RED}"/><path d="M168 60 C180 32 210 20 236 22" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="9" stroke-linecap="round"/>'
    inner += f'<rect x="128" y="76" width="152" height="30" rx="15" fill="#fff"/><rect x="132" y="80" width="144" height="22" rx="11" fill="{CREAM}"/><circle cx="256" cy="2" r="24" fill="#fff"/><circle cx="256" cy="2" r="19" fill="{CREAM}"/>'
    inner += ('<path d="M150 150 C185 170 215 170 250 150 L256 180 C215 202 185 202 144 180Z" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/>'
              f'<path d="M150 150 C185 170 215 170 250 150 L256 180 C215 202 185 202 144 180Z" fill="{PINE}"/><path d="M236 172 L262 266 L226 266 L214 180Z" fill="#fff" stroke="#fff" stroke-width="10" stroke-linejoin="round"/>'
              f'<path d="M236 172 L262 266 L226 266 L214 180Z" fill="{PINE}"/><path d="M229 204 L252 209 M234 230 L257 235" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>')
    inner += f'<circle cx="182" cy="108" r="7" fill="{INK}"/><circle cx="218" cy="108" r="7" fill="{INK}"/><path d="M200 118 L254 130 L200 136Z" fill="#F59F4A" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>'
    inner += f'<path d="M176 128 Q200 148 224 128" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 11"/>'
    for y in (258, 304, 350):
        inner += f'<circle cx="200" cy="{y}" r="9" fill="{INK}"/>'
    inner += ('<path d="M122 240 L50 200 M80 218 L58 234 M78 216 L84 190" stroke="#fff" stroke-width="22" stroke-linecap="round"/><path d="M122 240 L50 200 M80 218 L58 234 M78 216 L84 190" stroke="#7A5539" stroke-width="9" stroke-linecap="round"/>'
              '<path d="M278 240 L350 200 M320 218 L342 234 M322 216 L316 190" stroke="#fff" stroke-width="22" stroke-linecap="round"/><path d="M278 240 L350 200 M320 218 L342 234 M322 216 L316 190" stroke="#7A5539" stroke-width="9" stroke-linecap="round"/>')
    return wrap(inner, vb="0 -30 400 450")


def lantern():
    """Đèn lồng vàng có nến (tiền cảnh, đặt cạnh người tuyết/xe)."""
    inner = (f'<path d="M150 50 C150 20 250 20 250 50" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round"/><path d="M150 50 C150 20 250 20 250 50" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
             f'<rect x="120" y="50" width="160" height="30" rx="10" fill="#fff" stroke="#fff" stroke-width="12"/><rect x="120" y="50" width="160" height="30" rx="10" fill="{INK}"/>'
             f'<rect x="130" y="80" width="140" height="210" fill="#fff" stroke="#fff" stroke-width="14"/><rect x="130" y="80" width="140" height="210" fill="#FFE9A8"/><rect x="130" y="80" width="140" height="210" fill="url(#lg)"/>'
             f'<rect x="130" y="80" width="140" height="210" fill="none" stroke="{INK}" stroke-width="10"/><path d="M200 80 V290" stroke="{INK}" stroke-width="7"/>'
             f'<rect x="184" y="196" width="32" height="94" fill="{CREAM}" stroke="#fff" stroke-width="4"/><path d="M200 140 C184 170 188 192 200 196 C212 192 216 170 200 140Z" fill="{GOLD}"/>'
             f'<rect x="116" y="290" width="168" height="34" rx="10" fill="#fff" stroke="#fff" stroke-width="12"/><rect x="116" y="290" width="168" height="34" rx="10" fill="{INK}"/>')
    defs = '<radialGradient id="lg" cx="50%" cy="60%" r="60%"><stop offset="0" stop-color="#FFF6CF" stop-opacity=".9"/><stop offset="1" stop-color="#F2B84B" stop-opacity=".35"/></radialGradient>'
    return wrap(inner, vb="60 0 280 350", w=560, extra_defs=defs)


ELEMENTS4 = {"sleigh_loaded": sleigh_loaded(), "sleigh_flying": sleigh_flying(), "cabin": cabin(), "snowman_santa": snowman_santa(), "lantern": lantern()}


def main():
    import re
    from playwright.sync_api import sync_playwright
    only = set(sys.argv[1:])
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, svg in ELEMENTS4.items():
            if only and name not in only:
                continue
            m = re.search(r'width="(\d+)" height="(\d+)"', svg)
            w, h = int(m.group(1)), int(m.group(2))
            pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            pg.set_content(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
            pg.wait_for_timeout(120)
            pg.screenshot(path=str(OUT / f"{name}.png"), omit_background=True)
            pg.close()
            print("✓", name)
        b.close()
    from PIL import Image
    ims = [(n, Image.open(OUT / f"{n}.png").convert("RGBA")) for n in ELEMENTS4 if (OUT / f"{n}.png").exists()]
    cols, S = 3, 600
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * S, rows * S), (74, 40, 150))
    for i, (n, im) in enumerate(ims):
        t = im.copy()
        t.thumbnail((S - 16, S - 16))
        sheet.paste(t, ((i % cols) * S + 8, (i // cols) * S + 8), t)
    sheet.save(HERE / "contact_xel4.png")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
