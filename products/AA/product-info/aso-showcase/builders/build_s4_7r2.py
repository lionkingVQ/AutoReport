"""Artasy (AA) — khung 7 "Color at your pace" (iPad 13" + iPhone 6.9") — CÓ máy bezel.

Ý tưởng: màn tô THẬT (gấu ôm bí đã tô gần xong, còn chừa mảng hàng rào + chiếc lá vàng chưa tô) trong bezel; ba nhóm callout nhấc ra khỏi màn:
  A. cặp nút Undo / Redo thật (nhấc thành viên thuốc trắng, nghiêng, đè mép máy)
  B. nút phóng to (expand) thật + bong bóng "lại gần" phóng tranh gấu thật, nối bằng vòng khoanh trên màn tô
  C. (iPad) cột chấm lịch sử màu thật (6 chấm, chấm đang chọn có lỗ trắng)
Các glyph nhỏ (mũi tên undo/redo, 4 mũi tên expand) được dựng lại sắc nét từ chính icon trong Figma: tách alpha -> phóng -> làm sắc cạnh,
thay vì kéo giãn bitmap; khung nút/viên thuốc dựng bằng CSS đúng tỉ lệ + màu mẫu từ UI gốc.

VÒNG SỬA 1 (giám khảo): nút expand tối hơn (glyph >= 3:1) + phá tiếp tuyến với bong bóng; iPhone: nút expand che trọn nút check gốc,
bong bóng nhỏ hơn, cột màu xuống dưới, vệt cọ phải dời, tiêu đề lớn hơn; iPad: bỏ chấm xanh dễ nhầm thành chấm lịch sử thứ 7, giọt đào trái xuống gần viên thuốc.

VÒNG SỬA 2 (cấp bộ): nút expand hết xám xỉn (gradient hồng->tím thương hiệu), dời khỏi nút Done (iPad) / nút dấu tích + nút chỉnh (iPhone) để lộ trọn UI app,
bong bóng/cột màu dời theo cho khe sạch; iPhone: cột màu phủ trọn nhãn "HISTORY" của UI; giảm độ dày màu (vệt cọ mảnh hơn) để màu tím nền thắng thế.
Bản vòng 1 giữ ở build_s4_7r.py; bản này ghi đè ảnh set4/<dev>/7_your-pace_r.png.

Chạy: PYTHONIOENCODING=utf-8 python build_s4_7r2.py [ipad|iphone]  ->  set4/<dev>/7_your-pace_r.png
"""
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit  # noqa: E402

ASSETS = HERE / "callout_assets"
ASSETS.mkdir(exist_ok=True)
NAME = "7_your-pace_r"
# nền orchid đậm hơn kit.BG["orchid"] một nấc (cùng họ màu, cùng quy ước khung 6) để chữ nhấn hồng-đào đạt tương phản >= 3,0
BG_ORCHID = "linear-gradient(176deg,#8A32B8 0%,#7228A1 48%,#451774 100%)"
LINE = "art/3190010001_line.png"
VIVID = "art/3190010001__vivid.png"
PROG = "callout_assets/s47r2_art_progress.png"
FULL = "callout_assets/s47r2_art_full.png"


# ───────────────────────── tranh: tô gần xong ─────────────────────────


def _smooth_noise(shape, sigma, seed):
    rng = np.random.default_rng(seed)
    z = ndi.gaussian_filter(rng.normal(size=shape), sigma)
    return (z - z.mean()) / (z.std() + 1e-9)


def make_art():
    """s47r2_art_progress.png = vivid * mặt nạ (chừa mảng hàng rào + khoảng trời quanh chiếc lá vàng, mép cọ lượn); s47r2_art_full.png = vivid trên nền trắng (cho bong bóng)."""
    viv = Image.open(HERE / VIVID).convert("RGBA")
    arr = np.array(viv).astype(float)
    H, W = arr.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(float)

    def ell(cx, cy, rx, ry, rot=0):
        a = math.radians(rot)
        dx, dy = xx - cx, yy - cy
        u = dx * math.cos(a) + dy * math.sin(a)
        v = -dx * math.sin(a) + dy * math.cos(a)
        return 1 - np.sqrt((u / rx) ** 2 + (v / ry) ** 2)          # >0 bên trong

    f = np.maximum(ell(1540, 1650, 610, 380, -8), ell(800, 170, 430, 235, 4))
    f = f + 0.07 * _smooth_noise(f.shape, 60, 5)
    uncolored = ndi.gaussian_filter((f > 0).astype(float), 1.3)    # mép cọ sắc, khử răng cưa
    colored = np.ones_like(uncolored)          # 22/10 tối (Leader): tô HẾT — tô dở chỉ dùng ở khung 1
    out = arr.copy()
    out[:, :, 3] = arr[:, :, 3] * colored
    Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA").save(ASSETS / "s47r2_art_progress.png")
    base = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    base.alpha_composite(viv)
    base.convert("RGB").save(ASSETS / "s47r2_art_full.png")


# ───────────────────────── glyph sắc nét từ icon Figma ─────────────────────────


def glyph(src, box, name, scale, fg, mode, mirror=False):
    """Tách alpha của icon 1 màu khỏi nền phẳng, phóng `scale`, làm sắc cạnh, tô màu `fg`. mode 'dark' = icon tối trên nền sáng, 'light' = icon sáng trên nền tối."""
    im = np.array(Image.open(HERE / src).convert("RGB")).astype(float)
    x0, y0, x1, y1 = box
    sub = im[y0:y1, x0:x1].mean(2)
    border = np.concatenate([sub[0], sub[-1], sub[:, 0], sub[:, -1]])
    bg = np.median(border)
    if mode == "dark":
        a = (bg - sub) / (bg - sub.min())
    else:
        a = (sub - bg) / (sub.max() - bg)
    a = np.clip(a, 0, 1)
    if mirror:
        a = a[:, ::-1]
    w, h = a.shape[1], a.shape[0]
    big = Image.fromarray((a * 255).astype(np.uint8)).resize((round(w * scale), round(h * scale)), Image.LANCZOS)
    a2 = np.array(big).astype(float) / 255
    k = max(1.0, scale * 0.85)
    a2 = np.clip((a2 - 0.5) * k + 0.5, 0, 1)
    a2 = ndi.gaussian_filter(a2, 0.6)
    rgba = np.zeros(a2.shape + (4,), np.uint8)
    rgba[:, :, 0], rgba[:, :, 1], rgba[:, :, 2] = fg
    rgba[:, :, 3] = (a2 * 255).clip(0, 255).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(ASSETS / f"{name}.png")
    return f"callout_assets/{name}.png", rgba.shape[1], rgba.shape[0]


MSRC = "ui_s2/m_color_default.png"
INK = (62, 59, 71)
# hình học (px nguồn iPhone @4): viên thuốc undo/redo 128x287, glyph tâm cách tâm viên ±64; nút expand 160x160 màu #B3B0B5
REDO_BOX = (94, 2919, 170, 2982)
EXP_BOX = (1396, 479, 1470, 553)


def capsule(name, cx, cy, s, rot, z=56):
    """Viên thuốc undo/redo (dựng lại, tỉ lệ thật): cx,cy = tâm; s = hệ số phóng so với UI nguồn iPhone."""
    redo, rw, rh = glyph(MSRC, REDO_BOX, f"{name}_redo", s, INK, "dark")
    undo, uw, uh = glyph(MSRC, REDO_BOX, f"{name}_undo", s, INK, "dark", mirror=True)
    w, h = 128 * s, 287 * s
    # tâm glyph so với tâm viên: redo (-4.5, +64), undo (-0.5, -64) (đo trên UI gốc)
    rx, ry = w / 2 + (-4.5) * s - rw / 2, h / 2 + 64 * s - rh / 2
    ux, uy = w / 2 + (-0.5) * s - uw / 2, h / 2 - 64 * s - uh / 2
    return (f'<div style="position:absolute;left:{cx - w / 2:.1f}px;top:{cy - h / 2:.1f}px;width:{w:.1f}px;height:{h:.1f}px;border-radius:{w / 2:.1f}px;'
            f'transform:rotate({rot}deg);z-index:{z};background:linear-gradient(150deg,#FFFFFF 0%,#FBFAFD 55%,#F1EEF6 100%);'
            f'border:{max(3, 2 * s):.1f}px solid #fff;box-sizing:border-box;'
            f'box-shadow:0 60px 90px -20px rgba(30,5,70,.6),0 16px 36px rgba(30,5,70,.32),inset 0 -{6 * s:.0f}px {14 * s:.0f}px rgba(160,140,200,.14)">'
            f'<img src="{undo}" style="position:absolute;left:{ux:.1f}px;top:{uy:.1f}px;width:{uw}px;height:{uh}px">'
            f'<img src="{redo}" style="position:absolute;left:{rx:.1f}px;top:{ry:.1f}px;width:{rw}px;height:{rh}px"></div>')


# vòng sửa 2: nút expand hết xám xỉn -> gradient hồng thương hiệu #F084A4 -> tím #AE61E5 -> tím đậm #7A40C9 (glyph trắng tâm nút >= 4,0:1)
SW = 0.78      # vòng sửa 2: vệt cọ mảnh hơn ~22% -> nhiều nền tím hơn, đỡ dày
EXP_BG = "linear-gradient(150deg,#EE7BA6 0%,#B65FDD 50%,#7A40C9 100%)"


def expand_btn(name, cx, cy, s, rot, z=57):
    arrows, aw, ah = glyph(MSRC, EXP_BOX, f"{name}_arrows", s, (255, 255, 255), "light")
    w = 160 * s
    return (f'<div style="position:absolute;left:{cx - w / 2:.1f}px;top:{cy - w / 2:.1f}px;width:{w:.1f}px;height:{w:.1f}px;border-radius:{w * .34:.1f}px;'
            f'transform:rotate({rot}deg);z-index:{z};background:{EXP_BG};'
            f'box-shadow:0 0 0 {max(5, 3.2 * s):.1f}px #fff,0 50px 80px -14px rgba(30,5,70,.6),0 14px 30px rgba(40,10,70,.35),'
            f'inset 0 {5 * s:.0f}px {10 * s:.0f}px rgba(255,255,255,.28)">'
            f'<img src="{arrows}" style="position:absolute;left:{(w - aw) / 2 + 0.5 * s:.1f}px;top:{(w - ah) / 2:.1f}px;width:{aw}px;height:{ah}px"></div>')


HIST = ["#68384F", "#F3A8AD", "#667057", "#F59F84", "#9EC582", "#444444"]   # mẫu trực tiếp từ cột lịch sử màu trên UI iPad


def history(cx, cy, s, rot, z=55):
    """Cột chấm lịch sử màu (dựng lại): chấm Ø60, bước 84 (px nguồn iPad @3); chấm đầu = đang chọn (lỗ trắng Ø24)."""
    d, step = 60 * s, 84 * s
    pad = 34 * s
    w = d + 2 * pad
    h = d + 5 * step + 2 * pad
    dots = ""
    for i, col in enumerate(HIST):
        y = pad + i * step
        hole = (f'<div style="position:absolute;left:{(d - 24 * s) / 2:.1f}px;top:{(d - 24 * s) / 2:.1f}px;width:{24 * s:.1f}px;height:{24 * s:.1f}px;border-radius:50%;background:#fff"></div>' if i == 0 else "")
        dots += (f'<div style="position:absolute;left:{pad:.1f}px;top:{y:.1f}px;width:{d:.1f}px;height:{d:.1f}px;border-radius:50%;background:{col};'
                 f'box-shadow:0 {4 * s:.0f}px {10 * s:.0f}px rgba(40,10,70,.18)">{hole}</div>')
    return (f'<div style="position:absolute;left:{cx - w / 2:.1f}px;top:{cy - h / 2:.1f}px;width:{w:.1f}px;height:{h:.1f}px;border-radius:{w / 2:.1f}px;'
            f'transform:rotate({rot}deg);z-index:{z};background:linear-gradient(160deg,#FFFFFF 0%,#FBFAFD 60%,#F3F0F7 100%);border:{max(3, 2 * s):.1f}px solid #fff;box-sizing:border-box;'
            f'box-shadow:0 60px 90px -20px rgba(30,5,70,.6),0 16px 36px rgba(30,5,70,.32)">{dots}</div>')


# ───────────────────────── bong bóng "lại gần" ─────────────────────────


def zoom_bubble(cx, cy, d, fx, fy, zoom, z=52, ring="#F084A4"):
    """Bong bóng tròn phóng tranh thật: (fx,fy) = điểm giữa vùng zoom (phân số 0-1 của tranh 2048), zoom = tỉ lệ so với d (ảnh hiển thị d*zoom px)."""
    D = d * zoom
    left, top = d / 2 - fx * D, d / 2 - fy * D
    return (f'<div style="position:absolute;left:{cx - d / 2:.1f}px;top:{cy - d / 2:.1f}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;z-index:{z};background:#fff;'
            f'box-shadow:0 0 0 {d * .02:.1f}px #fff,0 0 0 {d * .042:.1f}px {ring},0 0 0 {d * .056:.1f}px rgba(255,255,255,.95),0 60px 90px -10px rgba(30,5,70,.62),0 16px 34px rgba(30,5,70,.34)">'
            f'<img src="{FULL}" style="position:absolute;left:{left:.1f}px;top:{top:.1f}px;width:{D:.1f}px;height:{D:.1f}px"></div>')


def ring_el(cx, cy, r, w, color="#F084A4", z=46, dash="2 22"):
    """Vòng khoanh nét chấm tròn quanh vùng được phóng (nét bo tròn kiểu cọ)."""
    return (f'<svg style="position:absolute;left:{cx - r - w}px;top:{cy - r - w}px;width:{2 * (r + w)}px;height:{2 * (r + w)}px;z-index:{z};overflow:visible;'
            f'filter:drop-shadow(0 4px 10px rgba(30,5,70,.35))"><circle cx="{r + w}" cy="{r + w}" r="{r}" fill="none" stroke="#fff" stroke-width="{w + 7}" '
            f'stroke-opacity=".0"/><circle cx="{r + w}" cy="{r + w}" r="{r}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" '
            f'stroke-dasharray="{dash.replace(" ", f"," if False else " ")}" style="stroke-dasharray:{w * .1:.1f}px {w * 2.1:.1f}px"/></svg>')


def link(x0, y0, x1, y1, bend, color="#fff", w=8, z=47, dash=True):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    cx, cy = mx - (y1 - y0) * bend, my + (x1 - x0) * bend
    ds = f'stroke-dasharray="1 {w * 2.2:.1f}"' if dash else ""
    return (f'<svg style="position:absolute;left:0;top:0;width:{PW}px;height:{PH}px;pointer-events:none;z-index:{z};filter:drop-shadow(0 4px 8px rgba(30,5,70,.3))" viewBox="0 0 {PW} {PH}">'
            f'<path d="M{x0:.1f},{y0:.1f} Q{cx:.1f},{cy:.1f} {x1:.1f},{y1:.1f}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" {ds}/></svg>')


# ───────────────────────── vệt cọ sơn khô (màu tham số) ─────────────────────────


def soft_swipe(name, PW_, PH_, P, w0, w1, c0, c1, seed=11, tone_split=0.4):
    rng = np.random.default_rng(seed)
    P = np.array(P, float)
    N, M = 3200, 520
    t = np.linspace(0, 1, N)
    Bz = (((1 - t) ** 3)[:, None] * P[0] + (3 * (1 - t) ** 2 * t)[:, None] * P[1]
          + (3 * (1 - t) * t ** 2)[:, None] * P[2] + (t ** 3)[:, None] * P[3])
    dB = (3 * ((1 - t) ** 2)[:, None] * (P[1] - P[0]) + 6 * ((1 - t) * t)[:, None] * (P[2] - P[1]) + 3 * (t ** 2)[:, None] * (P[3] - P[2]))
    nrm = np.stack([-dB[:, 1], dB[:, 0]], 1)
    nrm /= np.linalg.norm(nrm, axis=1, keepdims=True)

    def sstep(a, b, x):
        u = np.clip((x - a) / (b - a), 0, 1)
        return u * u * (3 - 2 * u)

    width = w0 - (w0 - w1) * sstep(0.3, 1.0, t)

    def smooth_noise(n, sigma, amp):
        z = rng.normal(size=n + 12 * sigma)
        k = np.exp(-0.5 * (np.arange(-3 * sigma, 3 * sigma + 1) / sigma) ** 2)
        k /= k.sum()
        z = np.convolve(z, k, mode="same")[6 * sigma:6 * sigma + n]
        z = (z - z.min()) / (z.max() - z.min() + 1e-9)
        return (z - 0.5) * 2 * amp

    edge_l = smooth_noise(N, 90, 0.07)
    edge_r = smooth_noise(N, 90, 0.07)
    v = np.linspace(-1, 1, M)
    L = smooth_noise(M, 5, 1.0) * 0.5 + 0.5
    L = 0.60 + 0.40 * L
    L = np.minimum(1.0, L + np.where(np.abs(v) < 0.55, 0.22, 0.0))
    tone = smooth_noise(M, 4, 1.0) * 0.22
    ca, cb = np.array(c0, float), np.array(c1, float)

    acc = np.zeros((PH_, PW_, 4), float)
    wmap = np.zeros((PH_, PW_), float)
    for j in range(M):
        vj = v[j]
        side = edge_r if vj > 0 else edge_l
        off = (vj * (1 + side)) * width / 2
        pos = Bz + nrm * off[:, None]
        a = np.clip((L[j] - t) / 0.05, 0, 1)
        if rng.random() < 0.10:
            g0 = rng.uniform(0.35, 0.8)
            a = a * (1 - np.clip(1 - np.abs(t - g0) / 0.06, 0, 1))
        u = sstep(tone_split, 1.0, t)[:, None]
        col = ca[None, :] * (1 - u) + cb[None, :] * u
        col = np.clip(col * (1 + tone[j]) + tone[j] * 40, 0, 255)
        xi = np.clip(np.round(pos[:, 0]).astype(int), 0, PW_ - 2)
        yi = np.clip(np.round(pos[:, 1]).astype(int), 0, PH_ - 2)
        ok = a > 0.01
        for dx in (0, 1):
            for dy in (0, 1):
                xs, ys = xi[ok] + dx, yi[ok] + dy
                aa = a[ok]
                better = aa > wmap[ys, xs]
                xs, ys, aa, cc = xs[better], ys[better], aa[better], col[ok][better]
                wmap[ys, xs] = aa
                acc[ys, xs, :3] = cc
                acc[ys, xs, 3] = aa * 255
    im = Image.fromarray(acc.astype(np.uint8), "RGBA")
    a_ch = im.getchannel("A").filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.3))
    rgb = im.convert("RGB").filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    rgb.putalpha(a_ch)
    rgb.save(ASSETS / f"{name}.png")
    return f"callout_assets/{name}.png"


def droplet(x, y, r, color, angle_deg, op=1.0, z=42):
    size = r * 5
    return (f'<svg style="position:absolute;left:{x - size / 2}px;top:{y - size / 2}px;width:{size}px;height:{size}px;z-index:{z};'
            f'transform:rotate({angle_deg}deg);opacity:{op};overflow:visible;filter:drop-shadow(0 10px 16px rgba(40,8,90,.32))" viewBox="-2.5 -2.5 5 5">'
            f'<path d="M -2.05 0 C -1.25 -0.12 -0.78 -0.5 -0.7 -0.714 A 1 1 0 1 1 -0.7 0.714 C -0.78 0.5 -1.25 0.12 -2.05 0 Z" fill="{color}"/>'
            f'<ellipse cx="0.28" cy="-0.34" rx="0.3" ry="0.17" fill="#fff" opacity=".5" transform="rotate(-28 0.28 -0.34)"/></svg>')


# ───────────────────────── hình học máy ─────────────────────────


def ui_pt(dev, ui, ux, uy, x, y, w, rot):
    """Điểm (ux,uy) của file UI nguồn -> px khung ảnh cuối (có xoay)."""
    b = kit.BEZEL[dev]
    iw, ih = Image.open(HERE / ui).size
    sc = w / b["fw"]
    bx = b["sx"] + ux * b["sw"] / iw
    by = b["sy"] + uy * b["sh"] / ih
    px, py = x + bx * sc, y + by * sc
    return rot_about(px, py, x + b["fw"] * sc / 2, y + b["fh"] * sc / 2, rot)


def art_pt(dev, ui, ax, ay, x, y, w, rot, k=1.08):
    """Điểm (ax,ay) trên tranh 2048 -> px khung ảnh cuối (qua canvas trắng của màn tô)."""
    b = kit.BEZEL[dev]
    iw, ih = Image.open(HERE / ui).size
    x0, y0, x1, y1 = kit.CANVAS[ui]
    fx, fy = b["sw"] / iw, b["sh"] / ih
    cw, ch = (x1 - x0) * fx, (y1 - y0) * fy
    off = -(k - 1) / 2 * 2048
    bx = b["sx"] + x0 * fx + (off + ax * k) / 2048 * cw
    by = b["sy"] + y0 * fy + (off + ay * k) / 2048 * ch
    sc = w / b["fw"]
    px, py = x + bx * sc, y + by * sc
    return rot_about(px, py, x + b["fw"] * sc / 2, y + b["fh"] * sc / 2, rot), (cw / 2048 * k * sc)


def rot_about(px, py, cx, cy, deg):
    a = math.radians(deg)
    dx, dy = px - cx, py - cy
    return cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)


# ───────────────────────── cấu hình từng khổ ─────────────────────────
CFG = {
    "ipad": dict(
        W=2064, H=2752,
        dev=("ipad", "ui/brush_V.png", 250, 810, 1500, -3),
        # A viên thuốc undo/redo
        A=dict(cx=250, cy=2250, s=2.25, rot=-9),
        # B nút expand + bong bóng
        B=dict(bub=(1676, 1640, 600), zoom=3.0, face=(770, 800), btn_c=(1801, 1085), btn_s=1.7, btn_rot=9),
        # C cột chấm lịch sử
        C=dict(cx=1840, cy=2350, s=1.15, rot=5),
        swipes=[
            dict(P=[[2300, 1000], [1900, 830], [1500, 1150], [1050, 1250]], w=(330, 170), c0=(255, 176, 150), c1=(255, 226, 170), seed=7, op=.96),
            dict(P=[[-220, 1900], [260, 2200], [520, 2950], [1000, 2800]], w=(420, 200), c0=(255, 140, 172), c1=(255, 196, 150), seed=21, op=.94),
        ],
        drops=[(125, 1690, 30, "#F59F84", 20), (60, 1800, 22, "#F3A8AD", 10)],
        sparks=[(150, 905, 100, "#fff", 8, 1), (1930, 860, 64, "#FFE5E4", 0, .95), (1040, 2700, 60, "#fff", 0, .9), (70, 2640, 56, "#FFE5E4", 0, .9)],
        dots=[(90, 1500, 22, "#F084A4"), (2008, 1840, 18, "#F59F84")],
        text_css="",
        glows=[(300, 1500, 1800, 1500, "rgba(255,150,170,.7)", .55), (1000, 2000, 1100, 900, "rgba(255,190,150,.55)", .45)],
    ),
    "iphone": dict(
        W=1290, H=2796,
        dev=("iphone", "ui_s2/m_color_default.png", 110, 720, 1100, -3),
        A=dict(ui_c=(136, 2700), off=(8, 0), s=1.75, rot=-9),
        B=dict(bub=(994, 1500, 432), zoom=3.4, face=(770, 800), btn_c=(1060, 1110), btn_s=1.3, btn_rot=9),
        C=dict(cx=1152, cy=1995, s=0.97, rot=4),
        swipes=[
            dict(P=[[1480, 1450], [1290, 1280], [1000, 1700], [650, 1850]], w=(320, 150), c0=(255, 176, 150), c1=(255, 226, 170), seed=7, op=.96),
            dict(P=[[-260, 2150], [260, 2250], [420, 2900], [900, 2850]], w=(380, 190), c0=(255, 140, 172), c1=(255, 196, 150), seed=21, op=.94),
        ],
        drops=[(95, 1220, 24, "#F59F84", 20), (1240, 1700, 22, "#9EC582", -30)],
        sparks=[(90, 700, 70, "#fff", 8, 1), (1210, 760, 56, "#FFE5E4", 0, .95), (1210, 2550, 52, "#fff", 0, .9)],
        dots=[(60, 1700, 16, "#F084A4"), (1235, 2250, 16, "#F3A8AD")],
        # tiêu đề +15%, chữ phụ +~6%: chừa lề hai bên >= 250px; gạch uốn tăng theo
        text_css="h1{font-size:182px}h1 em::after{height:25px;bottom:-12px}.sub{font-size:63px;top:580px}",
        glows=[(-100, 1400, 1400, 1300, "rgba(255,150,170,.7)", .55), (400, 2100, 1000, 800, "rgba(255,190,150,.55)", .45)],
    ),
}


def build(dev):
    global PW, PH
    c = CFG[dev]
    PW, PH = c["W"], c["H"]
    cp = kit.copy(7)
    make_art()

    kind, ui, x, y, w, rot = c["dev"]
    phone = kit.device(kind, ui, x, y, w, rot=rot, art=(LINE, PROG), reveal=False)

    swipes = ""
    for i, s in enumerate(c["swipes"]):
        p = soft_swipe(f"s47r2_swipe_{dev}_{i}", PW, PH, s["P"], s["w"][0] * SW, s["w"][1] * SW, s["c0"], s["c1"], seed=s["seed"])
        swipes += f'<img src="{p}" style="position:absolute;left:0;top:0;width:{PW}px;height:{PH}px;z-index:{6 + i};opacity:{s["op"]}">'

    A = c["A"]
    if "ui_c" in A:
        acx, acy = ui_pt(kind, ui, A["ui_c"][0], A["ui_c"][1], x, y, w, rot)
        acx, acy = acx + A["off"][0], acy + A["off"][1]
    else:
        acx, acy = A["cx"], A["cy"]
    body = phone + swipes
    body += capsule(f"s47r2_cap_{dev}", acx, acy, A["s"], A["rot"])

    B = c["B"]
    bx, by, bd = B["bub"]
    body += zoom_bubble(bx, by, bd, B["face"][0] / 2048, B["face"][1] / 2048, B["zoom"])
    # vòng khoanh trên tranh thật tại vùng được phóng + đường nối tới bong bóng
    (fx_, fy_), pxs = art_pt(kind, ui, B["face"][0], B["face"][1], x, y, w, rot)
    reg = bd / (bd * B["zoom"]) * 2048            # cạnh vùng zoom (px tranh)
    rr = reg / 2 * pxs
    body += ring_el(fx_, fy_, rr, 12, color="#FFFFFF")      # 22/10 tối: trắng (hồng chìm trên bí cam, 1,5:1)
    ang = math.atan2(by - fy_, bx - fx_)
    body += link(fx_ + math.cos(ang) * (rr + 22), fy_ + math.sin(ang) * (rr + 22), bx - math.cos(ang) * (bd / 2 + 40), by - math.sin(ang) * (bd / 2 + 40), 0.10)
    ex, ey = B["btn_c"]            # vòng sửa 2: toạ độ tuyệt đối, tránh nút Done / nút dấu tích của app
    body += expand_btn(f"s47r2_exp_{dev}", ex, ey, B["btn_s"], B["btn_rot"])
    # đo khe giữa nút expand và bong bóng (nút = hình vuông bo góc xoay; bong bóng = tròn + viền ngoài .056d)
    wb = 160 * B["btn_s"]
    th = math.radians(B["btn_rot"])
    rb = wb * .34
    ring = max(5, 3.2 * B["btn_s"])
    reach = (wb / 2 - rb) * (abs(math.sin(th)) + abs(math.cos(th))) + rb + ring
    dist = math.hypot(bx - ex, by - ey)
    print(f"[{dev}] khe nut-bong bong ~ {dist - reach - bd * .556:.0f}px (tam nut {ex:.0f},{ey:.0f})")

    if c["C"]:
        C = c["C"]
        body += history(C["cx"], C["cy"], C["s"], C["rot"])
        hh = (60 + 5 * 84 + 68) * C["s"]
        print(f"[{dev}] khe bong bong-cot mau ~ {(C['cy'] - hh / 2) - (by + bd * .556):.0f}px (tinh theo tam doc)")

    body += "".join(droplet(a, b, r, col, ang_) for (a, b, r, col, ang_) in c["drops"])
    body += "".join(kit.sparkle(a, b, s, col, r, o) for (a, b, s, col, r, o) in c["sparks"])
    body += "".join(kit.dot(a, b, r, col) for (a, b, r, col) in c["dots"])
    if c.get("text_css"):
        body += f"<style>{c['text_css']}</style>"
    glows = "".join(kit.glow(*g) for g in c["glows"])

    out = kit.page(NAME, dev, BG_ORCHID, glows, body, cp["title"], cp["sub"])
    im = Image.open(out)
    if im.mode != "RGB":
        im.convert("RGB").save(out)
    print("size", Image.open(out).size, Image.open(out).mode)
    return out


if __name__ == "__main__":
    for d in (sys.argv[1:] or ["ipad", "iphone"]):
        build(d)
