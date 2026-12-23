"""Artasy (AA) — khung 3 "Pick any color" (Color Peek + ống hút), iPad 13" và iPhone 6.9" — BẢN SỬA _r.

Sửa so với build_s4_3.py: (1) iPad dùng CÙNG trang tô "vịt ở tiệm bánh" như iPhone (cắt thẳng canvas từ UI iPhone, vẽ vào màn iPad
bằng đúng một lần lấy mẫu lại ở độ phân giải gốc — không phóng to); (2) vệt sơn lime phía trên-phải của iPad dời xuống, chui hẳn ra sau
mép máy và tránh dòng phụ đề. iPhone giữ nguyên.

Ý tưởng: thẻ tham chiếu Color Peek THẬT (cắt từ chính màn Figma) được NHẤC RA khỏi màn hình, phóng to, nghiêng, đè mép máy;
ống hút màu THẬT (icon bút chọn màu cắt từ thanh công cụ, làm mượt nét) chấm vào một mảng màu của tranh tham chiếu;
các chấm màu "đã chọn" (lấy đúng màu từ chính tranh tham chiếu) bay theo đường nối mảnh về phía bánh xe 9 mảnh trên máy.
Chạy:  python build_s4_3.py   ->  set4/ipad/3_color-pick_r.png  +  set4/iphone/3_color-pick_r.png

Vòng 22/10 tối (Leader): thẻ mẫu hiện NGUYÊN tranh (không crop), bộ màu tô lại cho hợp lý (chân là da, tường cùng họ tím nhạt, bờ ghế cát-đào),
thêm nhãn "Color Peek" kèm chính nút Color Peek của app để người xem biết đây là tính năng có tranh mẫu. Bản trước: build_s4_3r_pre_v3.py.

Sửa 22/10 (art director): tranh trên canvas và tranh trong thẻ Color Peek là CÙNG MỘT trang ("giờ nghỉ chiều êm", 3200360001):
canvas = bản nét trống, thẻ nhấc ra = bản đã tô; ống hút + các chấm màu lấy đúng từ thẻ mẫu. Bản trước (vịt trên canvas, toà nhà
Figma trên thẻ) ở build_s4_3r_pre_ad.py.
"""
import math
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit  # noqa: E402

ASSETS = HERE / "callout_assets"
ASSETS.mkdir(exist_ok=True)
NAME = "3_color-pick_r"
INK = (62, 59, 71)

ART_LINE = "art/3200360001_line.png"
ART_COLOR = "art/3200360001__fix.png"                      # bộ màu đã sửa cho hợp lý (xem colorize_batch.py)
ART_BOX = (146 - 70, 96 - 70, 1902 + 70, 1962 + 70)       # NGUYÊN tranh (gồm khung nét) + lề trắng 70px, không crop


# ───────────────────────── tài sản UI thật ─────────────────────────
SPEC = {
    "ipad": dict(
        peek="ui_s2/ipad_peek_default_V.png", clean="ui/brush_V.png",
        card=(135, 246, 899, 1299), radius=72,           # thẻ tham chiếu nổi trong màn Color Peek (px nguồn)
        patch=(96, 190, 960, 1400),                      # vùng vá (thẻ + bóng) để lấy nền sạch từ màn không có thẻ
    ),
    "iphone": dict(
        peek="ui_s2/m_peek_default.png", clean="ui_s2/m_color_default.png",
        card=(116, 368, 843, 1367), radius=80,
        patch=(80, 300, 900, 1440),
    ),
}


def build_ui(dev):
    """Màn Color Peek nhưng thẻ tham chiếu đã được nhấc ra (vá vùng thẻ bằng cùng vùng của màn tô sạch — cùng bố cục từng điểm ảnh)."""
    s = SPEC[dev]
    base = Image.open(HERE / s["peek"]).convert("RGBA")
    clean = Image.open(HERE / s["clean"]).convert("RGBA")
    x0, y0, x1, y1 = s["patch"]
    m = Image.new("L", base.size, 0)
    ImageDraw.Draw(m).rectangle((x0 + 24, y0 + 24, x1 - 24, y1 - 24), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(14))
    out = Image.composite(clean, base, m)
    p = ASSETS / f"s43_ui_{dev}.png"
    out.save(p)
    return f"callout_assets/{p.name}"


def build_card(dev):
    """Thẻ Color Peek = bản ĐÃ TÔ của chính trang trên canvas, hiện NGUYÊN tranh (gồm khung nét) trên nền trắng, bo góc kiểu thẻ Figma;
    trả (đường dẫn, rộng, cao px nguồn, ảnh)."""
    art = Image.open(HERE / ART_COLOR).convert("RGBA")
    x0, y0, x1, y1 = ART_BOX
    im = Image.new("RGBA", (x1 - x0, y1 - y0), (255, 255, 255, 255))
    im.alpha_composite(art.crop((x0, y0, x1, y1)))
    w, h = im.size
    k = 3
    m = Image.new("L", (w * k, h * k), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * k - 1, h * k - 1), radius=int(w * .085) * k, fill=255)
    im.putalpha(m.resize((w, h), Image.LANCZOS))
    p = ASSETS / f"s43_card_{dev}.png"
    im.save(p)
    return f"callout_assets/{p.name}", w, h, im


def build_peek_btn():
    """Nút Color Peek THẬT (biểu tượng cọ-lấp-lánh, trạng thái đang bật = nền tối) cắt từ màn Color Peek của Figma, bo tròn, nền ngoài trong suốt."""
    im = Image.open(HERE / "ui_s2/ipad_peek_default_V.png").convert("RGBA").crop((1619, 69, 1771, 221))
    w, h = im.size
    k = 4
    m = Image.new("L", (w * k, h * k), 0)
    ImageDraw.Draw(m).ellipse((8 * k, 8 * k, (w - 8) * k, (h - 8) * k), fill=255)
    im.putalpha(m.resize((w, h), Image.LANCZOS))
    p = ASSETS / "s43_peek_btn.png"
    im.save(p)
    return f"callout_assets/{p.name}"


def peek_pill(btn, cx, cy, rot, k=1.0, z=48):
    """Nhãn "Color Peek": nút thật của app + chữ (tên tính năng có thật trong app) trên viên thuốc trắng, ghim ở mép thẻ mẫu."""
    h = 120 * k
    return (f'<div style="position:absolute;left:{cx:.1f}px;top:{cy:.1f}px;height:{h:.0f}px;transform:translate(-50%,-50%) rotate({rot}deg);z-index:{z};'
            f'display:flex;align-items:center;gap:{14 * k:.0f}px;padding:0 {38 * k:.0f}px 0 {10 * k:.0f}px;border-radius:999px;background:#fff;'
            f'box-shadow:0 0 0 {6 * k:.0f}px #F084A4,0 {30 * k:.0f}px {44 * k:.0f}px rgba(28,4,66,.5)">'
            f'<img src="{btn}" style="height:{h - 16 * k:.0f}px;width:{h - 16 * k:.0f}px;display:block">'
            f'<span style="font-family:Manrope,sans-serif;font-weight:700;font-size:{54 * k:.0f}px;color:#3E3B47;letter-spacing:-.2px;white-space:nowrap">Color Peek</span></div>')


# canvas trắng (mat) THẬT trong UI nguồn — đo từng điểm ảnh: iPhone x144-1415,y892-2163; iPad x348-1955,y558-2165
DUCK_MAT = (144, 892, 1416, 2164)
IPAD_MAT = (348, 558, 1956, 2166)


def build_blank():
    q = ASSETS / "s43r_blank.png"
    Image.new("RGBA", (1, 1), (255, 255, 255, 0)).save(q)
    return f"callout_assets/{q.name}"


def build_duck_canvas():
    """Trang tô vịt ở tiệm bánh (cả mat trắng) cắt từ UI iPhone sạch, và một ảnh trong suốt 1x1 làm lớp màu rỗng."""
    im = Image.open(HERE / "ui_s2/m_color_default.png").convert("RGB").crop(DUCK_MAT)
    p = ASSETS / "s43r_duck_canvas.png"
    im.save(p)
    q = ASSETS / "s43r_blank.png"
    Image.new("RGBA", (1, 1), (255, 255, 255, 0)).save(q)
    return f"callout_assets/{p.name}", f"callout_assets/{q.name}", im.size


def sample(im, rx, ry, r=6):
    """Màu trung bình của mảng nhỏ quanh (rx, ry) (toạ độ tương đối 0..1 trên thẻ) + độ lệch chuẩn để chắc là mảng phẳng."""
    a = np.array(im.convert("RGB")).astype(float)
    h, w, _ = a.shape
    cx, cy = int(rx * w), int(ry * h)
    blk = a[cy - r:cy + r + 1, cx - r:cx + r + 1].reshape(-1, 3)
    c = blk.mean(0)
    return "#%02X%02X%02X" % tuple(int(round(v)) for v in c), float(blk.std(0).max())


def build_pipette(fill_hex, name, out_px, sticker=14):
    """Ống hút THẬT: icon bút chọn màu trên thanh công cụ (iPhone @4) → mặt nạ nét làm mượt ở 8x → tô ruột màu đã chọn + viền trắng dán.
    Trả đường dẫn, (rộng, cao) và toạ độ tương đối của đầu ống (mũi nhọn) trong ảnh."""
    src = Image.open(HERE / "ui_s2/m_color_default.png").convert("RGB").crop((86, 2560, 180, 2654))
    a = np.array(src).astype(float).mean(2)
    bg, ink = np.percentile(a, 90), np.percentile(a, 1)
    al = np.clip((bg - a) / (bg - ink), 0, 1)
    k = 8
    big = cv2.resize(al, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
    big = cv2.GaussianBlur(big, (0, 0), 2.6)
    ink_m = np.clip((big - 0.5) * 6 + 0.5, 0, 1)                 # nét mực, mép mượt
    hard = ink_m > 0.5
    filled = ndi.binary_fill_holes(hard)
    inside = filled & ~ndi.binary_dilation(hard, iterations=2)    # ruột thân ống hút
    # chỉ giữ ruột thân (thành phần lớn nhất) để không tô nhầm chỗ khác
    lab, n = ndi.label(inside)
    if n:
        sizes = ndi.sum(inside, lab, range(1, n + 1))
        inside = lab == (1 + int(np.argmax(sizes)))
    pad = 60
    H, W = hard.shape
    canvas = np.zeros((H + 2 * pad, W + 2 * pad), bool)
    canvas[pad:-pad, pad:-pad] = filled | hard
    gy, gx = np.where(filled | hard)
    gw = gx.max() - gx.min() + 1
    ring_r = int(sticker * gw / (out_px - 2 * sticker))
    dist = ndi.distance_transform_edt(~canvas)
    stick = (dist <= ring_r)
    fh = fill_hex.lstrip("#")
    fc = tuple(int(fh[i:i + 2], 16) for i in (0, 2, 4))
    sz = (H + 2 * pad, W + 2 * pad)
    rgba = np.zeros((*sz, 4), np.float32)
    # lớp 1: viền trắng
    sm = cv2.GaussianBlur(stick.astype(np.float32), (0, 0), 2.0)
    rgba[..., :3] = 255
    rgba[..., 3] = sm * 255
    # lớp 2: ruột màu đã chọn
    ins = np.zeros(sz, np.float32)
    ins[pad:-pad, pad:-pad] = cv2.GaussianBlur(inside.astype(np.float32), (0, 0), 1.6)
    for i in range(3):
        rgba[..., i] = rgba[..., i] * (1 - ins) + fc[i] * ins
    rgba[..., 3] = np.maximum(rgba[..., 3], ins * 255)
    # lớp 3: nét mực
    inkc = np.zeros(sz, np.float32)
    inkc[pad:-pad, pad:-pad] = ink_m
    for i in range(3):
        rgba[..., i] = rgba[..., i] * (1 - inkc) + INK[i] * inkc
    rgba[..., 3] = np.maximum(rgba[..., 3], inkc * 255)
    img = Image.fromarray(np.clip(rgba, 0, 255).astype(np.uint8), "RGBA")
    bb = img.getchannel("A").point(lambda v: 255 if v > 4 else 0).getbbox()
    img = img.crop(bb)
    scale = out_px / img.width
    img = img.resize((out_px, int(round(img.height * scale))), Image.LANCZOS)
    # mũi nhọn = điểm mực thấp-trái nhất
    ys, xs = np.where(hard)
    sc = (out_px / (bb[2] - bb[0]))
    # mũi ống hút: điểm ở góc dưới-trái (x nhỏ, y lớn)
    score = (xs.astype(float) - ys.astype(float))
    j = int(np.argmin(score))
    tx, ty = xs[j] + pad - bb[0], ys[j] + pad - bb[1]
    p = ASSETS / f"s43_{name}.png"
    img.save(p)
    return f"callout_assets/{p.name}", img.size, (tx * sc, ty * sc)


# ───────────────────────── hình học ─────────────────────────
def dev_point(dev, x, y, width, rot, ux, uy):
    """Toạ độ (px ảnh cuối) của điểm (ux,uy) trong ảnh UI nguồn khi máy đặt tại x,y rộng width, xoay rot độ (quanh tâm khung máy)."""
    b = kit.BEZEL[dev]
    uiw, uih = Image.open(HERE / SPEC[dev]["peek"]).size
    sc = width / b["fw"]
    u = b["sx"] + ux * b["sw"] / uiw
    v = b["sy"] + uy * b["sh"] / uih
    dx, dy = (u - b["fw"] / 2) * sc, (v - b["fh"] / 2) * sc
    t = math.radians(rot)
    return (x + b["fw"] * sc / 2 + dx * math.cos(t) - dy * math.sin(t),
            y + b["fh"] * sc / 2 + dx * math.sin(t) + dy * math.cos(t))


def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
            u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1])


def paint(dev, d, width, color, opacity, seed, z=3, scale=60):
    """Vệt cọ sơn khô viền, vùng lọc phủ rộng để đầu nét không bị cắt phẳng."""
    W, H = kit.DEV[dev]["W"], kit.DEV[dev]["H"]
    fid = f"p43{dev}{seed}"
    return (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;pointer-events:none;z-index:{z}" viewBox="0 0 {W} {H}">'
            f'<defs><filter id="{fid}" filterUnits="userSpaceOnUse" x="-300" y="-300" width="{W + 600}" height="{H + 600}">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.006 0.05" numOctaves="3" seed="{seed}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="{scale}" xChannelSelector="R" yChannelSelector="G"/></filter></defs>'
            f'<path d="{d}" stroke="{color}" stroke-opacity="{opacity}" stroke-width="{width}" fill="none" stroke-linecap="round" filter="url(#{fid})"/></svg>')


def trail(dev, pts, color="#fff", w=6, dash="1 18", z=43, op=.9):
    """Đường nối mảnh chấm tròn (bezier 3 bậc qua 4 điểm)."""
    W, H = kit.DEV[dev]["W"], kit.DEV[dev]["H"]
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts
    return (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;pointer-events:none;z-index:{z};overflow:visible" viewBox="0 0 {W} {H}">'
            f'<path d="M{x0:.1f},{y0:.1f} C{x1:.1f},{y1:.1f} {x2:.1f},{y2:.1f} {x3:.1f},{y3:.1f}" fill="none" stroke="{color}" stroke-opacity="{op}" '
            f'stroke-width="{w}" stroke-linecap="round" stroke-dasharray="{dash}"/></svg>')


def bubble_dot(x, y, d, color, rim=10, z=46):
    """Chấm màu "đã chọn": hạt màu phẳng, viền trắng, bóng mềm, một vệt sáng nhỏ."""
    return (f'<div style="position:absolute;left:{x - d / 2:.1f}px;top:{y - d / 2:.1f}px;width:{d}px;height:{d}px;border-radius:50%;background:{color};'
            f'border:{rim}px solid #fff;box-shadow:0 22px 36px -6px rgba(28,4,66,.5),0 6px 14px rgba(28,4,66,.28);z-index:{z}">'
            f'<div style="position:absolute;left:{d * .17:.1f}px;top:{d * .14:.1f}px;width:{d * .2:.1f}px;height:{d * .12:.1f}px;border-radius:50%;'
            f'background:rgba(255,255,255,.55);transform:rotate(-30deg)"></div></div>')


def ring_marker(x, y, r, color, z=47):
    """Vòng ngắm tại điểm lấy màu trên thẻ: viền trắng, ruột = màu vừa lấy."""
    return (f'<div style="position:absolute;left:{x - r:.1f}px;top:{y - r:.1f}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%;background:{color};'
            f'border:{r * .3:.1f}px solid #fff;box-shadow:0 14px 26px rgba(28,4,66,.45);z-index:{z}"></div>')


def card_html(src, cx, cy, w, h, rot, z=40, rim=12):
    return (f'<div style="position:absolute;left:{cx - w / 2:.1f}px;top:{cy - h / 2:.1f}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);z-index:{z};'
            f'filter:drop-shadow(0 70px 60px rgba(28,4,66,.5)) drop-shadow(0 18px 20px rgba(28,4,66,.32))">'
            f'<div style="position:absolute;inset:{-rim}px;border-radius:{(rim + 60)}px;background:#fff"></div>'
            f'<img src="{src}" style="position:absolute;inset:0;width:100%;height:100%;display:block"></div>')


def to_card(cx, cy, w, h, rot, rx, ry):
    """Điểm tương đối (rx,ry) trên thẻ đã đặt (tâm cx,cy; rộng w, cao h; xoay rot) -> px ảnh cuối."""
    t = math.radians(rot)
    dx, dy = (rx - .5) * w, (ry - .5) * h
    return cx + dx * math.cos(t) - dy * math.sin(t), cy + dx * math.sin(t) + dy * math.cos(t)


# ───────────────────────── cảnh ─────────────────────────
CFG = {
    "ipad": dict(
        dev=(488, 840, 1500, 3.5),               # x, y, width, rot của máy
        card=(540, 1275, 800, -6),
        pill=(0.27, -0.025),               # tâm x, tâm y, rộng, xoay của thẻ nhấc ra (thẻ gần vuông như trang tô)
        pip=240,                                 # độ rộng ống hút
        dots=(112, 96, 83, 70),
        band=(300, 2480), band2=(1000, 2490), wheel=(1839, 2707),
    ),
    "iphone": dict(
        dev=(322, 790, 1000, 3),
        card=(388, 1050, 615, -6),
        pill=(0.24, -0.04),
        pill_k=0.76,
        pip=200,
        dots=(98, 85, 72, 61),
        wheel=(1111, 2976),                      # tâm nêm salmon (cùng họ cam với màu vừa lấy) trên bánh xe, px nguồn UI
        ctrl=((-255, 560), (-285, 930)),         # hai điểm uốn của đường nối, lệch so với mũi ống hút
    ),
}

# điểm lấy màu: toạ độ trong ảnh tranh 2048 — mảng PHẲNG, mỗi chỗ một họ màu khác nhau (quần short đào · áo hoodie tím · tóc nâu đỏ · giày hồng — cả 4 đều có ô gần màu trên bánh xe); đổi sang toạ độ tương đối trên thẻ
PICK_PX = {"c1": (1160, 1248), "c2": (1468, 1162), "c3": (1309, 198), "c4": (633, 1819)}


def _rel(px):
    x0, y0, x1, y1 = ART_BOX
    return ((px[0] - x0) / (x1 - x0), (px[1] - y0) / (y1 - y0))


PICKS = {dev: {k: _rel(v) for k, v in PICK_PX.items()} for dev in ("ipad", "iphone")}


def deco(dev):
    """Nét cọ sơn vivid sau máy + sparkle + chấm màu bánh xe (tô điểm vùng trống, không chạm tiêu đề)."""
    d = ""
    if dev == "ipad":
        d += paint(dev, "M -100 2390 C 120 2300, 300 2160, 620 2060", 150, "#FFB347", .96, 5, z=4)
        d += paint(dev, "M -100 2640 C 170 2580, 420 2600, 720 2500", 120, "#FF5FA2", .96, 8, z=4)
        d += paint(dev, "M 1650 792 C 1810 764, 1960 808, 2180 762", 66, "#B1D732", .96, 11, z=4, scale=40)
        d += (kit.sparkle(90, 1780, 110, "#fff", 8) + kit.sparkle(250, 1930, 62, "#FFE5E4", -10, .95)
              + kit.sparkle(1800, 784, 62, "#fff", 0, .95)
              + kit.dot(70, 2070, 24, "#9EC582") + kit.dot(190, 2690, 22, "#F59F84") + kit.dot(1990, 690, 20, "#F084A4")
              + kit.dot(300, 760, 20, "#F3A8AD"))
    else:
        d += paint(dev, "M 860 712 C 1020 680, 1160 730, 1360 676", 62, "#B1D732", .96, 11, z=4, scale=30)
        d += (kit.sparkle(80, 700, 76, "#fff", 8) + kit.sparkle(1130, 690, 58, "#fff", 0, .95) + kit.sparkle(60, 2290, 56, "#FFE5E4", -8, .95)
              + kit.dot(40, 1980, 18, "#9EC582") + kit.dot(70, 2700, 20, "#F59F84") + kit.dot(300, 2740, 16, "#C0B2E3"))
    return d


def build(dev):
    c = kit.copy(3)
    cfg = CFG[dev]
    ui = build_ui(dev)
    card_src, cw0, ch0, card_im = build_card(dev)
    cols = {}
    PICK = PICKS[dev]
    for k, (rx, ry) in PICK.items():
        hexc, sd = sample(card_im, rx, ry)
        cols[k] = hexc
        print(f"  {dev} màu {k}: {hexc} (độ lệch {sd:.1f})")

    dx, dy, dw, drot = cfg["dev"]
    ccx, ccy, cw, crot = cfg["card"]
    ch = cw * ch0 / cw0
    body = ""
    # ── máy (có bezel): canvas = bản nét TRỐNG của cùng trang với thẻ mẫu ──
    blank = build_blank()
    kit.CANVAS[ui] = IPAD_MAT if dev == "ipad" else DUCK_MAT      # chỉ đăng ký trong bộ nhớ, không sửa kit.py
    body += kit.device(dev, ui, dx, dy, dw, rot=drot, art=(ART_LINE, blank), reveal=False, art_scale=cfg.get("art_scale", 1.06), z=20)

    # ── thẻ tham chiếu nhấc ra ──
    body += card_html(card_src, ccx, ccy, cw, ch, crot, z=40)
    pbx, pby = to_card(ccx, ccy, cw, ch, crot, cfg.get('pill', (0.30, 0.0))[0], cfg.get('pill', (0.30, 0.0))[1])
    body += peek_pill(build_peek_btn(), pbx, pby, crot, k=cfg.get('pill_k', 1.0))
    sx, sy = to_card(ccx, ccy, cw, ch, crot, *PICK["c1"])

    # ── ống hút đặt mũi tại điểm lấy màu ──
    pip_src, (pw, ph), (tipx, tipy) = build_pipette(cols["c1"], f"pipette_{dev}", cfg["pip"])
    body += (f'<img src="{pip_src}" style="position:absolute;left:{sx - tipx:.1f}px;top:{sy - tipy:.1f}px;width:{pw}px;height:{ph}px;z-index:50;'
             f'filter:drop-shadow(0 14px 14px rgba(28,4,66,.26))">')

    # ── đích: bánh xe 9 mảnh trên máy ──
    if "ctrl" in cfg:
        w3 = dev_point(dev, dx, dy, dw, drot, *cfg["wheel"])
        p0 = (sx + 6, sy + 40)
        p1 = (sx + cfg["ctrl"][0][0], sy + cfg["ctrl"][0][1])
        p2 = (sx + cfg["ctrl"][1][0], w3[1] - 30)
        p3 = w3
    else:
        b1 = dev_point(dev, dx, dy, dw, drot, *cfg["band"])
        b2 = dev_point(dev, dx, dy, dw, drot, *cfg["band2"])
        w3 = dev_point(dev, dx, dy, dw, drot, *cfg["wheel"])
        p0 = (sx + 6, sy + 40)
        p1 = (b1[0], b1[1])
        p2 = (b2[0], b2[1])
        p3 = (w3[0], w3[1])
    print("  điểm đến", [round(v) for v in w3], "tip", round(sx), round(sy))
    if dev == "iphone":      # dải sơn cam chạy dưới đường nối, nằm sau máy → chỉ lộ ở lề trái
        body += paint(dev, f"M{p0[0]:.0f},{p0[1]:.0f} C{p1[0]:.0f},{p1[1]:.0f} {p2[0]:.0f},{p2[1]:.0f} {p3[0]:.0f},{p3[1]:.0f}", 118, "#FFB347", .95, 7, z=4, scale=34)
    # đường nối mảnh: chấm hồng viền trắng
    body += trail(dev, [p0, p1, p2, p3], color="#fff", w=23, dash="0.1 31", z=43, op=.95)
    body += trail(dev, [p0, p1, p2, p3], color="#F0509A", w=13, dash="0.1 31", z=44, op=1)
    ts = (0.07, 0.33, 0.57, 0.82) if dev == "ipad" else (0.07, 0.27, 0.45, 0.54)
    for t, d, k in zip(ts, cfg["dots"], ("c1", "c2", "c3", "c4")):
        x, y = bez(p0, p1, p2, p3, t)
        body += bubble_dot(x, y, d, cols[k], rim=max(7, d // 9))
    if dev == "ipad":
        body += kit.sparkle(w3[0] - 8, w3[1] - 70, 84, "#F0509A", 8, 1, z=47)

    body += deco(dev)
    W = kit.DEV[dev]["W"]
    glows = kit.glow(-W * .3, -500, W * 1.6, 1500 if dev == "ipad" else 1250, "rgba(50,8,100,.62)", 1)       # tối nhẹ vùng tiêu đề để chữ nhấn đạt tương phản
    glows += (kit.glow(-200, 900, 2300, 1900, "rgba(255,150,210,.55)", .5) if dev == "ipad" else kit.glow(-200, 900, 1700, 1900, "rgba(255,150,210,.55)", .5))
    return kit.page(NAME, dev, c["bg"], glows, body, c["title"], c["sub"])


if __name__ == "__main__":
    which = sys.argv[1:] or ["ipad", "iphone"]
    for d in which:
        build(d)
