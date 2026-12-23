"""Artasy (AA) — khung 4 "Find your stroke" (đa dạng brush), KHÔNG máy. iPad 13" + iPhone 6.9".

Sáu công cụ THẬT (xô, mềm, hạt, bút ngòi, cọ tròn, con lăn texture) tách nền từ Figma @4, mỗi món nằm cuối một NÉT VẼ MẪU dựng bằng SVG:
  mềm = nhoè như phun sơn · hạt = sần lốm đốm · bút ngòi = nét thảo thanh-đậm có vòng · cọ = nét tròn có sợi lông + đuôi khô
  · con lăn = dải thảm hoa · xô = sơn đổ thành vũng có giọt chảy. Đầu công cụ chạm đúng đầu nét; sắc tím của công cụ đổi sang màu nét.
Chạy: python build_s4_4.py [ipad|iphone]  -> set4/<dev>/4_brushes.png
"""
import math
import sys
from pathlib import Path

import numpy as np
from scipy.ndimage import gaussian_filter1d

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit  # noqa: E402
from s4_4_tools import cut_tool, tool_html  # noqa: E402

NAME = "4_brushes"


# ───────────────────────── hình học nét vẽ ─────────────────────────
def centerline(x_tail, x_head, amp, wl, ph=0.0, n=300, slope=0.0):
    xs = np.linspace(x_tail, x_head, n)
    ys = amp * np.sin(2 * np.pi * (xs - x_head) / wl + ph) + slope * (xs - x_head)
    return np.stack([xs, ys], 1)


def _normals(pts):
    d = np.gradient(pts, axis=0)
    nrm = np.stack([-d[:, 1], d[:, 0]], 1)
    nrm /= np.maximum(np.linalg.norm(nrm, axis=1, keepdims=True), 1e-9)
    tan = d / np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
    return nrm, tan


def ribbon_pts(pts, wid, cap_head=True, cap_tail=False, ncap=14):
    nrm, tan = _normals(pts)
    L = pts + nrm * wid[:, None] / 2
    R = pts - nrm * wid[:, None] / 2
    poly = list(L)
    if cap_head:
        c, r, N, T = pts[-1], wid[-1] / 2, nrm[-1], tan[-1]
        for t in np.linspace(0, math.pi, ncap)[1:-1]:
            poly.append(c + r * (N * math.cos(t) + T * math.sin(t)))
    poly += list(R[::-1])
    if cap_tail:
        c, r, N, T = pts[0], wid[0] / 2, nrm[0], tan[0]
        for t in np.linspace(0, math.pi, ncap)[1:-1]:
            poly.append(c + r * (-N * math.cos(t) - T * math.sin(t)))
    return np.array(poly)


class Row:
    """Một hàng: hệ toạ độ cục bộ (x như ảnh, y=0 là đường tâm hàng), có thể xoay cả hàng.
    d=+1: công cụ bên phải đầu nét (nét chạy sang trái); d=-1: phản chiếu (công cụ bên trái, nét chạy sang phải).
    Mọi hàm nét nhận toạ độ trong khung 'công cụ bên phải' rồi tự phản chiếu qua P()/X()."""

    def __init__(self, W, cy, d, rot=0.0):
        self.W, self.cy, self.d, self.rot = W, cy, d, rot
        self.defs, self.shapes, self.tools = [], [], []

    def X(self, x):
        return x if self.d == 1 else self.W - x

    def P(self, pts):
        p = np.array(pts, float).copy()
        if self.d == -1:
            p[:, 0] = self.W - p[:, 0]
        return p

    @staticmethod
    def path(poly):
        return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in poly) + "Z"

    def html(self, z=10, tool_z=30):
        W = self.W
        svg = (f'<svg style="position:absolute;left:0;top:-420px;width:{W}px;height:840px;overflow:visible" viewBox="0 -420 {W} 840">'
               f'<defs>{"".join(self.defs)}</defs>{"".join(self.shapes)}</svg>')
        box = f'position:absolute;left:0;top:{self.cy}px;width:{W}px;height:0;transform:rotate({self.rot}deg);transform-origin:{W / 2}px 0'
        return (f'<div style="{box};z-index:{z}">{svg}</div>'
                f'<div style="{box};z-index:{tool_z}">{"".join(self.tools)}</div>')


def uid(i, name):
    return f"s44r{i}{name}"


def filt_region(W, h=820):
    return f'filterUnits="userSpaceOnUse" x="-300" y="{-h / 2}" width="{W + 600}" height="{h}" color-interpolation-filters="sRGB"'


def fade_mask(row, i, x_a, x_b, floor=0.0):
    """mờ dần theo x (toạ độ khung công cụ-bên-phải): trong suốt ở x_a -> đục ở x_b."""
    a, b = row.X(x_a), row.X(x_b)
    gid, mid = uid(i, "fg"), uid(i, "fm")
    row.defs.append(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{a}" y1="0" x2="{b}" y2="0">'
                    f'<stop offset="0" stop-color="#fff" stop-opacity="{floor}"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>'
                    f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="-400" y="-420" width="{row.W + 800}" height="840"><rect x="-400" y="-420" width="{row.W + 800}" height="840" fill="url(#{gid})"/></mask>')
    return mid


def lin_grad(row, i, name, x_a, x_b, c0, c1):
    gid = uid(i, name)
    row.defs.append(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{row.X(x_a)}" y1="0" x2="{row.X(x_b)}" y2="0">'
                    f'<stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient>')
    return f"url(#{gid})"


def spatter(row, i, x_tail, x_head, color, thick, seed, n=6, spread=1.0, colors=None, side_only=None):
    """vài giọt sơn bắn quanh nét (cùng màu nét) — cho nét có sức sống"""
    rng = np.random.default_rng(seed)
    out = ""
    for k in range(n):
        x = rng.uniform(x_tail + (x_head - x_tail) * 0.12, x_head - 160)
        side = rng.choice([-1, 1]) if side_only is None else side_only
        y = side * (thick / 2 + rng.uniform(10, 38) * spread)
        r = rng.uniform(6, 17)
        col = (colors[k % len(colors)] if colors else color)
        out += f'<circle cx="{row.X(x):.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}" opacity=".95"/>'
    row.shapes.append(out)


# ───────────────────────── 6 loại nét ─────────────────────────
def stroke_soft(row, i, x_tail, x_head, thick=220, color="#FF3F8E", core="#FFB0D2", amp=34, wl=900):
    pts = centerline(x_tail, x_head, amp, wl)
    t = np.linspace(0, 1, len(pts))
    wid = thick * (0.55 + 0.45 * np.clip(t * 3, 0, 1) ** 0.7)
    big = ribbon_pts(row.P(pts), wid, cap_head=True)
    core_p = ribbon_pts(row.P(pts), wid * 0.5, cap_head=True)
    b1, b2 = uid(i, "b1"), uid(i, "b2")
    row.defs.append(f'<filter id="{b1}" {filt_region(row.W)}><feGaussianBlur stdDeviation="19"/></filter>'
                    f'<filter id="{b2}" {filt_region(row.W)}><feGaussianBlur stdDeviation="22"/></filter>')
    m = fade_mask(row, i, x_tail, x_tail + (x_head - x_tail) * 0.55, 0.0)
    row.shapes.append(f'<g mask="url(#{m})"><path d="{row.path(big)}" fill="{color}" filter="url(#{b1})"/>'
                      f'<path d="{row.path(core_p)}" fill="{core}" opacity=".9" filter="url(#{b2})"/></g>')


def stroke_grain(row, i, x_tail, x_head, thick=230, c0="#FF6A00", c1="#FFC336", amp=30, wl=850, seed=5, freq=0.34):
    pts = centerline(x_tail, x_head, amp, wl, ph=0.9)
    pts[:, 1] -= pts[-1, 1]
    t = np.linspace(0, 1, len(pts))
    wid = thick * (0.72 + 0.28 * np.clip(t * 4, 0, 1))
    poly = ribbon_pts(row.P(pts), wid, cap_head=True)
    fl, fl2 = uid(i, "gr"), uid(i, "gr2")

    def grain_filter(fid, blur, f, sd, k4):
        return (f'<filter id="{fid}" {filt_region(row.W)}>'
                f'<feGaussianBlur in="SourceAlpha" stdDeviation="{blur}" result="d"/>'
                f'<feTurbulence type="fractalNoise" baseFrequency="{f}" numOctaves="2" seed="{sd}" result="n"/>'
                f'<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1 0 0 0 0" result="na"/>'
                f'<feComposite in="d" in2="na" operator="arithmetic" k1="0" k2="9" k3="-9" k4="{k4}" result="th"/>'
                f'<feComposite in="SourceGraphic" in2="th" operator="in"/></filter>')
    row.defs.append(grain_filter(fl, 12, freq, seed, -2.75) + grain_filter(fl2, 16, freq * 1.25, seed + 11, -3.05))
    fillA = lin_grad(row, i, "ga", x_tail, x_head, c1, c0)
    fillB = lin_grad(row, i, "gb", x_tail, x_head, "#FFE9A0", "#FF8A1E")
    m = fade_mask(row, i, x_tail, x_tail + (x_head - x_tail) * 0.40, 0.0)
    poly2 = ribbon_pts(row.P(pts + np.array([0, -6])), wid, cap_head=True)
    row.shapes.append(f'<g mask="url(#{m})"><path d="{row.path(poly)}" fill="{fillA}" filter="url(#{fl})"/>'
                      f'<path d="{row.path(poly2)}" fill="{fillB}" filter="url(#{fl2})" opacity=".85"/></g>')


def pen_curve(x_tail, x_head, loops=5, amp=110, a=1.0, b=1.75, lean=0.6, mod=0.22, seed=3):
    """chữ thảo: prolate cycloid nghiêng (x = aθ − b·sinθ, y = amp·cosθ, cộng nghiêng theo y) + biên độ dao động nhẹ"""
    n = 2400
    th = np.linspace(0, 2 * math.pi * loops, n)
    x = a * th - b * np.sin(th)
    y = np.cos(th)
    rng = np.random.default_rng(seed)
    m = gaussian_filter1d(rng.normal(size=n), n / (loops * 2.2))
    m = m / np.abs(m).max()
    y = y * amp * (1 + mod * m)
    x = x + lean * (-y) / amp * b * 0.8
    x = (x - x.min()) / (x.max() - x.min())
    xs = x_tail + x * (x_head - x_tail)
    ys = y - y[-1]
    return np.stack([xs, ys], 1)


def stroke_pen(row, i, x_tail, x_head, color="#FFE14A", loops=5, amp=110, wmin=6, wmax=34):
    pts = row.P(pen_curve(x_tail, x_head, loops, amp))
    d = np.gradient(pts, axis=0)
    phi = np.arctan2(d[:, 1], d[:, 0])
    nib = math.radians(38)
    w = wmin + (wmax - wmin) * np.abs(np.sin(phi - nib)) ** 1.2
    w = gaussian_filter1d(w, 5)
    t = np.linspace(0, 1, len(pts))
    w *= np.clip(t * 14, 0.15, 1)
    poly = ribbon_pts(pts, w, cap_head=True, cap_tail=True, ncap=10)
    gl = uid(i, "pg")
    row.defs.append(f'<filter id="{gl}" {filt_region(row.W)}><feGaussianBlur stdDeviation="9"/></filter>')
    row.shapes.append(f'<path d="{row.path(poly)}" fill="#35106a" opacity=".32" filter="url(#{gl})" transform="translate(0,16)"/>'
                      f'<path d="{row.path(poly)}" fill="{color}"/>')


def stroke_brush(row, i, x_tail, x_head, thick=200, c0="#00C79A", c1="#47E6B8", dark="#04846D", amp=30, wl=900, seed=2):
    pts = centerline(x_tail, x_head, amp, wl, ph=2.2)
    pts[:, 1] -= pts[-1, 1]
    n = len(pts)
    t = np.linspace(0, 1, n)
    prof = np.clip(t / 0.30, 0, 1) ** 0.8 * (1 - 0.05 * np.clip((t - 0.9) / 0.1, 0, 1))
    wid = thick * (0.10 + 0.90 * prof)
    pp = row.P(pts)
    poly = ribbon_pts(pp, wid, cap_head=True)
    nrm, _ = _normals(pp)
    rng = np.random.default_rng(seed)
    lines = []
    for k in range(19):
        off = rng.uniform(-0.46, 0.46)
        end_t = rng.uniform(0.15, 0.6)
        idx = np.where(t > (end_t if k % 2 == 0 else end_t * 0.6))[0]
        if len(idx) < 10:
            continue
        line = pp[idx] + nrm[idx] * (off * wid[idx])[:, None]
        col = "#E8FFF6" if k % 3 else dark
        op = rng.uniform(.25, .45) if k % 3 else rng.uniform(.18, .32)
        sw = rng.uniform(3, 10)
        lines.append(f'<path d="M{" L".join(f"{x:.1f},{y:.1f}" for x, y in line)}" fill="none" stroke="{col}" stroke-opacity="{op:.2f}" stroke-width="{sw:.1f}" stroke-linecap="round"/>')
    clip, dr = uid(i, "bc"), uid(i, "bd")
    row.defs.append(f'<clipPath id="{clip}"><path d="{row.path(poly)}"/></clipPath>'
                    f'<filter id="{dr}" {filt_region(row.W)}><feTurbulence type="fractalNoise" baseFrequency="0.008 0.22" numOctaves="2" seed="{seed + 4}" result="n"/>'
                    f'<feDisplacementMap in="SourceGraphic" in2="n" scale="34" xChannelSelector="R" yChannelSelector="B"/></filter>')
    fillA = lin_grad(row, i, "bg", x_tail, x_head, c1, c0)
    row.shapes.append(f'<g filter="url(#{dr})"><path d="{row.path(poly)}" fill="{fillA}"/><g clip-path="url(#{clip})">{"".join(lines)}</g></g>')


def flower_pattern(row, i, size=190, base="#7FC4FF", line="#1F6FE0", fill="#FFFFFF", center="#FFD84D"):
    pid = uid(i, "fp")
    r = size * 0.075
    petals = "".join(f'<ellipse cx="0" cy="{-r * 1.35:.1f}" rx="{r * 0.95:.1f}" ry="{r * 1.2:.1f}" transform="rotate({a})" fill="{fill}" stroke="{line}" stroke-width="{size * 0.018:.1f}"/>' for a in range(0, 360, 72))
    flower = f'<g>{petals}<circle r="{r * .66:.1f}" fill="{center}" stroke="{line}" stroke-width="{size * 0.012:.1f}"/></g>'
    dots = "".join(f'<circle cx="{x * size:.1f}" cy="{y * size:.1f}" r="{size * 0.016:.1f}" fill="#fff" opacity=".9"/>' for x, y in [(.5, .06), (.06, .5), (.94, .5), (.5, .96), (.26, .27), (.76, .74), (.27, .76), (.74, .24)])
    row.defs.append(f'<pattern id="{pid}" width="{size}" height="{size}" patternUnits="userSpaceOnUse" patternTransform="rotate(-9)">'
                    f'<rect width="{size}" height="{size}" fill="{base}"/>'
                    f'<g transform="translate({size * .25:.1f},{size * .25:.1f})">{flower}</g>'
                    f'<g transform="translate({size * .75:.1f},{size * .75:.1f}) scale(.82) rotate(36)">{flower}</g>{dots}</pattern>')
    return f"url(#{pid})"


def stroke_roller(row, i, x_tail, x_head, thick=250, amp=14, wl=1200, size=190):
    pts = centerline(x_tail, x_head, amp, wl, ph=0.6)
    pts[:, 1] -= pts[-1, 1]
    wid = np.full(len(pts), float(thick))
    k = int(len(pts) * 0.12)
    wid[-k:] = thick * (1 - 0.50 * np.linspace(0, 1, k) ** 1.4)       # đầu dải thu nhẹ để chui gọn dưới đầu con lăn
    poly = ribbon_pts(row.P(pts), wid, cap_head=True, ncap=10)
    pat = flower_pattern(row, i, size)
    sh = uid(i, "rs")
    row.defs.append(f'<filter id="{sh}" {filt_region(row.W)}><feGaussianBlur stdDeviation="8"/></filter>')
    row.shapes.append(f'<path d="{row.path(poly)}" fill="#2a0f60" opacity=".32" filter="url(#{sh})" transform="translate(0,16)"/>'
                      f'<path d="{row.path(poly)}" fill="{pat}" stroke="#DDF0FF" stroke-width="6" stroke-linejoin="round"/>')


def stroke_bucket(row, i, x_tail, x_head, c0="#FF3D5A", c1="#FF8A4C", hi="#FFD0C2", seed=7, thick=170, drips=((0.2, 120), (0.42, 70), (0.66, 140), (0.84, 80))):
    rng = np.random.default_rng(seed)
    pts = centerline(x_tail, x_head, 16, 1000, ph=1.1)
    pts[:, 1] -= pts[-1, 1]
    n = len(pts)
    t = np.linspace(0, 1, n)
    z = gaussian_filter1d(rng.normal(size=n), 18)
    z = z / np.abs(z).max()
    wid = thick * (0.78 + 0.34 * z) * (0.9 + 0.1 * np.clip(t * 5, 0, 1))
    pp = row.P(pts)
    poly = ribbon_pts(pp, wid, cap_head=True)
    gid = uid(i, "bg")
    dr = []
    for ft, ln in drips:
        k = int(ft * (n - 1))
        b = pp[k] + np.array([0, wid[k] / 2 - 12])
        dr.append(f'<path d="M{b[0]:.1f},{b[1]:.1f} L{b[0]:.1f},{b[1] + ln:.1f}" stroke="url(#{gid})" stroke-width="{34 if ln > 100 else 26}" stroke-linecap="round" fill="none"/>')
    gl = uid(i, "bgl")
    row.defs.append(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{row.X(x_tail)}" y1="0" x2="{row.X(x_head)}" y2="0"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c0}"/></linearGradient>'
                    f'<filter id="{gl}" {filt_region(row.W)}><feGaussianBlur stdDeviation="5"/></filter>')
    a0, a1 = int(n * .08), int(n * .9)
    gl_poly = ribbon_pts((pp + np.array([0, -thick * 0.2]))[a0:a1], np.full(a1 - a0, 20.0), cap_head=True)
    row.shapes.append(f'<path d="{row.path(poly)}" fill="url(#{gid})"/>{"".join(dr)}'
                      f'<path d="{row.path(gl_poly)}" fill="{hi}" opacity=".5" filter="url(#{gl})"/>')


# ───────────────────────── bố cục ─────────────────────────
# hue đích cho sắc tím của công cụ + độ bão hoà/sáng; smin thấp cho con lăn (nền hoa lilac nhạt)
TOOL_STYLE = dict(
    soft=dict(hue=336, sat_gain=1.55, v_gain=1.28),
    grain=dict(hue=24, sat_gain=1.5, v_gain=1.28),
    pen=dict(hue=46, sat_gain=1.5, v_gain=1.28),
    brush=dict(hue=162, sat_gain=1.5, v_gain=1.22),
    roller=dict(hue=192, sat_gain=2.4, v_gain=1.04, smin=0.05),
    bucket=dict(hue=352, sat_gain=1.5, v_gain=1.2),
)
RAW = dict(soft="brush_soft_selected", grain="brush_grain_selected", pen="brush_autograph_selected",
           brush="brush_brush_selected", roller="brush_texture_selected", bucket="bucket_selected")
EXTRA = dict(soft=dict(open_r=3, sigma=3.0), grain=dict(open_r=2, sigma=2.4), brush=dict(open_r=0, sigma=1.6),
             pen=dict(fill_rows=True, open_r=3, sigma=2.6), roller=dict(open_r=2, sigma=2.0), bucket=dict(tip="drip", open_r=2, sigma=2.0))

# (khoá, d, độ chúc đầu công cụ so với phương ngang, x đầu nét trong ảnh cuối, cy, xoay hàng)
LAYOUT = dict(
    ipad=dict(
        rows=[("soft", +1, 16, 1250, 1050, -2.6), ("grain", -1, 30, 780, 1350, 2.2), ("pen", +1, 20, 1380, 1742, -2.0),
              ("brush", -1, 24, 720, 1975, 2.6), ("roller", +1, 16, 1390, 2290, -2.2), ("bucket", -1, 0, 520, 2580, 1.2)],
        thick=dict(soft=215, grain=230, pen=0, brush=200, roller=250, bucket=170), pen_loops=5, pen_amp=92, flower=190),
    iphone=dict(
        rows=[("soft", +1, 24, 780, 960, -3.0), ("grain", -1, 30, 560, 1300, 2.6), ("pen", +1, 20, 820, 1740, -2.6),
              ("brush", -1, 24, 540, 1980, 3.0), ("roller", +1, 15, 840, 2310, -2.6), ("bucket", -1, 0, 400, 2630, 1.6)],
        thick=dict(soft=250, grain=262, pen=0, brush=232, roller=262, bucket=190), pen_loops=4, pen_amp=92, flower=170),
)


def build(dev):
    d = kit.DEV[dev]
    W = d["W"]
    c = kit.copy(4)
    cfg = LAYOUT[dev]
    body = ""
    for idx, (key, dr, tilt, hx_final, cy, rot_row) in enumerate(cfg["rows"]):
        row = Row(W, cy, dr, rot_row)
        rot_tool = 0 if key == "bucket" else (-(90 + tilt) if dr == 1 else (90 + tilt))
        # công cụ được xoay sẵn bằng PIL (gồm cả góc xoay hàng) rồi thu về đúng cỡ hiển thị 1:1 -> không răng cưa do trình duyệt xoay ảnh
        t = cut_tool(RAW[key], f"s44_{dev}_{key}", rot=rot_tool + rot_row, out_scale=1.0, **TOOL_STYLE[key], **EXTRA.get(key, {}))
        hx = hx_final if dr == 1 else W - hx_final          # đổi sang khung 'công cụ bên phải'
        th = cfg["thick"][key]
        x_tail = 120 if key in ("soft", "grain", "pen", "brush") else -260
        if key == "soft":
            stroke_soft(row, idx, x_tail, hx, thick=th)
        elif key == "grain":
            stroke_grain(row, idx, x_tail, hx, thick=th)
        elif key == "pen":
            stroke_pen(row, idx, x_tail + (300 if dev == 'ipad' else 160), hx, loops=cfg["pen_loops"], amp=cfg["pen_amp"])
        elif key == "brush":
            stroke_brush(row, idx, x_tail, hx, thick=th)
        elif key == "roller":
            stroke_roller(row, idx, x_tail, hx + 190, thick=th, size=cfg["flower"])
        else:
            stroke_bucket(row, idx, x_tail, hx, thick=th)
        spatter_cols = dict(soft="#FF6FA9", grain="#FF9A2E", pen="#FFE14A", brush="#2EE0B0", roller="#6CB8FF", bucket="#FF5A6B")[key]
        if key in ("soft", "brush", "bucket"):
            spatter(row, idx, x_tail, hx, spatter_cols, th, 20 + idx, n=4, side_only=-1)
        rr = math.radians(rot_row)
        dxr = row.X(hx) - W / 2
        gx, gy = W / 2 + dxr * math.cos(rr), cy + dxr * math.sin(rr)      # đầu nét trong khung ảnh cuối sau khi xoay hàng
        body += row.html(z=10 + idx, tool_z=29 + idx) + tool_html(t, gx, gy, z=30 + idx)

    if dev == "ipad":
        body += kit.sparkle(150, 860, 84, "#fff", 0, .95) + kit.sparkle(1950, 870, 64, "#FFE5E4", 0, .9) + kit.sparkle(1030, 2705, 56, "#fff", 0, .85)
    else:
        body += kit.sparkle(96, 790, 62, "#fff", 0, .95) + kit.sparkle(1210, 800, 50, "#FFE5E4", 0, .9)
    glows = kit.glow(-300, 900, 1400, 1100, "rgba(240,132,164,.55)", .5) + kit.glow(1000, 1900, 1400, 1100, "rgba(120,170,255,.45)", .5)
    return kit.page(NAME, dev, c["bg"], glows, body, c["title"], c["sub"])


if __name__ == "__main__":
    for dv in (sys.argv[1:] or ["ipad", "iphone"]):
        build(dv)
