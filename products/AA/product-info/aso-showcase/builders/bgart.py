"""Nền kiểu HOẠ SĨ cho ảnh store Artasy — thay lưới chấm trắng (công nghiệp) bằng giấy vẽ: màu nước loang có viền ướt + nét cọ có lông cọ + vết bắn sơn + doodle phác tay.

    under, over = bgart.layers(dev, tone, style)   # tone ∈ violet|indigo|orchid|berry ; style ∈ paint (mặc định) | paint_soft | sketch
under : đặt NGAY SAU lớp gradient nền (trước glow/nội dung) — gồm cả thớ giấy; UI/thẻ/callout nằm trên nên KHÔNG bị phủ thớ
over  : rỗng (giữ tương thích)
Mọi hình dựng bằng SVG (không ảnh ngoài, không chữ) → tái lập được, đổi seed là ra biến thể.
"""
import math
import random

DEV_WH = {"ipad": (2064, 2752), "iphone": (1290, 2796)}

PAL = {
    "violet": dict(light=["#C9A8FF", "#F5A0D8", "#B48BFF"], dark=["#4A2AA8", "#2A1470", "#5B38C4"], sweep=["#D9C2FF", "#9A66F0", "#F08AD0"], doodle="#F3E3FF"),
    "indigo": dict(light=["#A9BBFF", "#D3A8FF", "#8FA6FF"], dark=["#3626A8", "#1F1A6E", "#4636B8"], sweep=["#C9D6FF", "#6F7DF0", "#C58BFF"], doodle="#E6EEFF"),
    "orchid": dict(light=["#F08AE0", "#C890FF", "#FFB0D8"], dark=["#6A1F9A", "#3A0F66", "#7A2AA8"], sweep=["#F6C4EA", "#C05AC0", "#B070F0"], doodle="#FFE6F6"),
    "berry": dict(light=["#E39AE0", "#C890FF", "#FFB0D8"], dark=["#5A2096", "#3A0F66", "#6A2AA0"], sweep=["#F0C8EA", "#B060D0", "#C070D8"], doodle="#FFE9EE"),
}
SPLAT = ["#FF9AC8", "#FFB48E", "#FFE9B8", "#CDB4FF", "#9EC582", "#F3A8AD"]


def _hex(c):
    return [int(c[i:i + 2], 16) for i in (1, 3, 5)]


def _jit(c, rnd, amt=.14):
    r, g, b = _hex(c)
    k = 1 + rnd.uniform(-amt, amt)
    return "#%02X%02X%02X" % tuple(max(0, min(255, int(v * k))) for v in (r, g, b))


def _smooth_closed(pts):
    n = len(pts)
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(n):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d + "Z"


def _blob(rnd, cx, cy, r, k=11, jit=.28):
    pts = []
    for i in range(k):
        a = 2 * math.pi * i / k
        rr = r * (1 + rnd.uniform(-jit, jit))
        pts.append((cx + rr * math.cos(a) * rnd.uniform(.85, 1.25), cy + rr * math.sin(a) * rnd.uniform(.85, 1.25)))
    return _smooth_closed(pts)


def bristle(rnd, x0, y0, x1, y1, bend, width, color, n, s, body=.5):
    """Một nét cọ bản rộng có LÔNG CỌ: thân đặc + n sợi lông song song (dày/mảnh, đậm/nhạt, đứt quãng ở hai đầu)."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    c1 = (x0 + dx * .33 + nx * bend, y0 + dy * .33 + ny * bend)
    c2 = (x0 + dx * .66 + nx * bend * rnd.uniform(.4, 1.3), y0 + dy * .66 + ny * bend * rnd.uniform(.4, 1.3))

    def path(k_ends, off):
        pts = [(x0, y0), c1, c2, (x1, y1)]
        ks = [k_ends, 1, 1, k_ends]
        q = [(p[0] + nx * off * k, p[1] + ny * off * k) for p, k in zip(pts, ks)]
        return f"M{q[0][0]:.0f},{q[0][1]:.0f} C{q[1][0]:.0f},{q[1][1]:.0f} {q[2][0]:.0f},{q[2][1]:.0f} {q[3][0]:.0f},{q[3][1]:.0f}"

    out = f'<path d="{path(.9, 0)}" fill="none" stroke="{color}" stroke-opacity="{body}" stroke-width="{width * .9:.0f}" stroke-linecap="round" stroke-linejoin="round"/>'
    for i in range(n):
        f = (i / (n - 1)) * 2 - 1
        off = f * width / 2 * .99 + rnd.uniform(-1.5, 1.5) * s
        sw = rnd.uniform(2.2, 8.5) * s
        op = rnd.uniform(.30, .85)
        t0 = rnd.uniform(0, .10) + (abs(f) ** 2) * .06
        t1 = rnd.uniform(0, .20) + (abs(f) ** 2) * .10
        d1 = (1 - t0 - t1) * 100
        if rnd.random() < .4:   # đứt quãng giữa nét (cọ khô)
            a = d1 * rnd.uniform(.35, .7)
            gap = rnd.uniform(2, 7)
            dash = f"{a:.1f} {gap:.1f} {max(d1 - a - gap, 1):.1f} 300"
        else:
            dash = f"{d1:.1f} 300"
        col = _jit(color, rnd, .16)
        out += (f'<path d="{path(.86, off)}" pathLength="100" fill="none" stroke="{col}" stroke-opacity="{op:.2f}" stroke-width="{sw:.1f}" stroke-linecap="round" '
                f'stroke-dasharray="{dash}" stroke-dashoffset="{-t0 * 100:.1f}"/>')
    return out


def _splatter(rnd, cx, cy, spread, n, s):
    out = ""
    for _ in range(n):
        ang = rnd.uniform(0, 2 * math.pi)
        dist = abs(rnd.gauss(0, spread))
        x, y = cx + dist * math.cos(ang), cy + dist * math.sin(ang)
        r = max(1.8, rnd.expovariate(1 / (7 * s)))
        r = min(r, 22 * s)
        col = rnd.choice(SPLAT)
        op = rnd.uniform(.55, .9)
        if rnd.random() < .22:   # vệt bắn dài
            rot = math.degrees(ang) + rnd.uniform(-12, 12)
            out += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r * rnd.uniform(2.2, 4):.1f}" ry="{r * .55:.1f}" transform="rotate({rot:.0f} {x:.0f} {y:.0f})" fill="{col}" fill-opacity="{op:.2f}"/>'
        else:
            out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{col}" fill-opacity="{op:.2f}"/>'
    return out


# --- doodle phác tay (khung 100x100), nét đơn ---
def _flower(rnd):
    petals = ""
    for i in range(5):
        a = i * 72 + rnd.uniform(-6, 6)
        petals += f'<ellipse cx="50" cy="26" rx="13" ry="21" transform="rotate({a:.1f} 50 50)"/>'
    return petals + '<circle cx="50" cy="50" r="7"/>'


DOODLES = {
    "star": lambda r: '<path d="M50 6 C54 36 64 46 94 50 C64 54 54 64 50 94 C46 64 36 54 6 50 C36 46 46 36 50 6Z"/>',
    "star_s": lambda r: '<path d="M50 20 C52 40 60 48 80 50 C60 52 52 60 50 80 C48 60 40 52 20 50 C40 48 48 40 50 20Z"/>',
    "flower": _flower,
    "leaf": lambda r: '<path d="M12 88 C10 42 48 10 90 12 C90 58 56 90 12 88Z"/><path d="M12 88 C34 66 58 40 78 24"/>',
    "swirl": lambda r: '<path d="M52 50 C52 44 60 44 60 52 C60 64 44 66 38 54 C30 38 48 24 64 28 C84 34 88 62 70 76 C54 88 28 82 20 64"/>',
    "squiggle": lambda r: '<path d="M6 54 C16 30 28 30 36 52 S56 76 66 50 S86 30 94 48"/>',
    "heart": lambda r: '<path d="M50 84 C20 60 8 44 14 28 C20 14 40 14 50 32 C60 14 80 14 86 28 C92 44 80 60 50 84Z"/>',
    "bubbles": lambda r: '<circle cx="32" cy="62" r="14"/><circle cx="66" cy="44" r="9"/><circle cx="58" cy="76" r="5"/><circle cx="76" cy="68" r="3"/>',
    "dashes": lambda r: '<path d="M10 30 L34 22 M18 56 L50 46 M30 82 L66 70"/>',
}


def layers(dev, tone="violet", style="paint", seed=7, wh=None, title=True):
    """title=False: canvas KHÔNG có tiêu đề (ảnh Header/Search Result của App Store) → bỏ vùng chữ: không tối-hoá 31% đầu, mảng/nét/doodle phủ cả khung."""
    W, H = wh or DEV_WH[dev]
    s = W / 2064.0
    ph = 1.25 if dev == "iphone" else 1.0
    pal = PAL.get(tone, PAL["violet"])
    rnd = random.Random(f"{dev}-{tone}-{style}-{seed}")
    soft = style == "paint_soft"
    defs = f'''<defs>
  <filter id="wc" x="-40%" y="-40%" width="180%" height="180%" color-interpolation-filters="sRGB">
    <feTurbulence type="fractalNoise" baseFrequency="{0.0045 / max(s, .5):.4f}" numOctaves="3" seed="{rnd.randint(1, 99)}" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="{130 * s:.0f}" xChannelSelector="R" yChannelSelector="G" result="d"/>
    <feGaussianBlur in="d" stdDeviation="{3.5 * s:.1f}" result="b"/>
    <feTurbulence type="fractalNoise" baseFrequency="0.5" numOctaves="2" seed="{rnd.randint(1, 99)}" result="g"/>
    <feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.2 2.05" result="ga"/>
    <feComposite in="b" in2="ga" operator="in"/>
  </filter>
  <filter id="hand" x="-10%" y="-10%" width="120%" height="120%">
    <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="{rnd.randint(1, 99)}" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="{5 * max(s, .7):.1f}" xChannelSelector="R" yChannelSelector="G"/>
  </filter>
  <filter id="pg" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="2"/><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .8 -.25"/></filter>
  <filter id="pf" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.05 0.07" numOctaves="3" seed="5"/><feColorMatrix type="matrix" values="0 0 0 0 .12  0 0 0 0 .04  0 0 0 0 .30  0 0 0 1.2 -.42"/></filter>
  <radialGradient id="vigg" cx="50%" cy="46%" r="78%"><stop offset="58%" stop-color="#1A0840" stop-opacity="0"/><stop offset="100%" stop-color="#1A0840" stop-opacity=".30"/></radialGradient>
</defs>'''
    body = ""
    # --- 1) màu nước: mảng loang + viền ướt + hạt màu ---
    nb = 6 if soft else 9
    for i in range(nb):
        dark = (i % 3 == 1)
        cx = (0.10 + 0.80 * ((i * 0.618 + rnd.uniform(-.08, .08)) % 1.0)) * W
        cy = (0.06 + 0.88 * ((i * 0.381 + rnd.uniform(-.08, .08)) % 1.0)) * H
        r = rnd.uniform(360, 760) * s * ph
        if title and cy - r * .7 < .30 * H:      # mảng chạm vùng tiêu đề/chữ phụ → luôn là mảng TỐI để giữ độ tương phản chữ trắng
            dark = True
        col = rnd.choice(pal["dark"] if dark else pal["light"])
        path = _blob(rnd, cx, cy, r)
        a = rnd.uniform(.42, .62) if not dark else rnd.uniform(.38, .55)
        blend = "multiply" if dark else "normal"
        rim = pal["dark"][1] if not dark else pal["light"][0]
        body += (f'<g style="mix-blend-mode:{blend}"><path d="{path}" fill="{col}" fill-opacity="{a:.2f}" filter="url(#wc)"/>'
                 f'<path d="{path}" fill="none" stroke="{rim}" stroke-opacity="{.30 if not dark else .22}" stroke-width="{12 * s:.1f}" filter="url(#wc)"/></g>')
    # --- 2) nét cọ bản rộng có lông cọ ---
    nsw = 4 if soft else 7
    for i in range(nsw):
        y0 = rnd.uniform(.34 if title else .06, .98 if title else .94) * H
        x0 = rnd.uniform(-.12, .15) * W
        x1 = rnd.uniform(.82, 1.12) * W
        y1 = min(max(y0 + rnd.uniform(-.18, .18) * H, (.34 if title else .02) * H), .99 * H)
        if i % 2:
            x0, x1 = x1, x0
        wd = rnd.uniform(200, 340) * s * ph
        col = rnd.choice(pal["sweep"])
        br = bristle(rnd, x0, y0, x1, y1, rnd.uniform(-.06, .10) * H, wd, col, 46, s, body=rnd.uniform(.22, .36))
        body += br if title else br.replace('stroke-linecap="round"', 'stroke-linecap="butt"')   # canvas không tiêu đề (Header/Search): đầu nét cắt phẳng, không viên thuốc kiểu vector
    # --- 3) vết bắn sơn quanh mép ---
    for cx, cy, sp, n in [(rnd.uniform(.02, .2) * W, rnd.uniform(.36, .58) * H, 170 * s, 22),
                          (rnd.uniform(.82, .98) * W, rnd.uniform(.58, .9) * H, 190 * s, 26),
                          (rnd.uniform(.05, .3) * W, rnd.uniform(.88, 1.0) * H, 150 * s, 16)]:
        body += _splatter(rnd, cx, cy, sp, int(n * (.6 if soft else 1)), s * ph)
    under = f'<svg class="abs" style="left:0;top:0;width:{W}px;height:{H}px;z-index:1" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{defs}{body}</svg>'
    # --- 4) doodle phác tay ---
    doo = ""
    kinds = list(DOODLES)
    rnd2 = random.Random(f"d-{dev}-{tone}-{seed}")
    placed = tries = 0
    n_target = 10 if soft else (24 if style == "sketch" else 14)
    while placed < n_target and tries < 500:
        tries += 1
        x = rnd2.uniform(.04, .96) * W
        y = rnd2.uniform(.03, .97) * H
        size = rnd2.uniform(70, 150) * s * ph
        if title and (.06 * W < x < .94 * W) and (.035 * H < y < .27 * H):
            continue
        k = rnd2.choice(kinds)
        rot = rnd2.uniform(-25, 25)
        op = rnd2.uniform(.22, .36)
        doo += (f'<g transform="translate({x - size / 2:.0f},{y - size / 2:.0f}) scale({size / 100:.3f}) rotate({rot:.0f} 50 50)" fill="none" stroke="{pal["doodle"]}" '
                f'stroke-opacity="{op:.2f}" stroke-width="{3.2 if size > 100 else 3.8:.1f}" stroke-linecap="round" stroke-linejoin="round" filter="url(#hand)">{DOODLES[k](rnd2)}</g>')
        placed += 1
    under += f'<svg class="abs" style="left:0;top:0;width:{W}px;height:{H}px;z-index:2" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{defs}{doo}</svg>'
    # --- 5) thớ giấy + vignette — CHỈ trên nền (dưới UI/callout) ---
    under += f'''<svg class="abs" style="left:0;top:0;width:{W}px;height:{H}px;z-index:3;pointer-events:none" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{defs}
  <rect width="{W}" height="{H}" filter="url(#pf)" style="mix-blend-mode:multiply" opacity=".5"/>
  <rect width="{W}" height="{H}" filter="url(#pg)" style="mix-blend-mode:soft-light" opacity=".9"/>
  <rect width="{W}" height="{H}" fill="url(#vigg)"/>
  <defs><linearGradient id="vtop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A1470" stop-opacity=".55"/><stop offset=".78" stop-color="#2A1470" stop-opacity=".42"/><stop offset="1" stop-color="#2A1470" stop-opacity="0"/></linearGradient></defs>
  {(f'<rect width="{W}" height="{.31 * H:.0f}" fill="url(#vtop)"/>' if title else "")}
</svg>'''
    return under, ""
