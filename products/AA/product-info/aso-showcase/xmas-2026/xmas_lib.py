"""Thư viện dựng bộ screenshot Artasy mùa Giáng sinh: đặt element (xel/ vector Noel, ui_el/cut/ thành phần Figma), thẻ tranh, tuyết, chữ.
Mọi toạ độ = px khung ảnh cuối; (cx,cy) là TÂM phần tử trước khi xoay."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from PIL import Image  # noqa: E402

import kit  # noqa: E402

# canvas trắng của các màn Figma mới xuất (px nguồn)
kit.CANVAS.update({
    "ui/brush_V.png": (348, 558, 1955, 2165),
    "ui/m_color_default.png": (144, 892, 1415, 2163),
})

_SZ = {}


def _size(path):
    if path not in _SZ:
        _SZ[path] = Image.open(HERE / path).size
    return _SZ[path]


def el(src, cx, cy, w, rot=0, z=42, shadow="0 26px 34px rgba(30,6,70,.38)", flip=False, op=1, extra="", hue=None):
    """Thả nổi ảnh PNG trong suốt (đường dẫn tương đối thư mục làm việc), tâm (cx,cy), rộng w."""
    iw, ih = _size(src)
    h = w * ih / iw
    tr = f"rotate({rot}deg)" + (" scaleX(-1)" if flip else "")
    return (f'<img src="{src}" style="position:absolute;left:{cx - w / 2:.1f}px;top:{cy - h / 2:.1f}px;width:{w:.1f}px;height:{h:.1f}px;transform:{tr};z-index:{z};'
            f'opacity:{op};filter:{("hue-rotate(" + str(hue[0]) + "deg) saturate(" + str(hue[1]) + ") ") if hue else ""}drop-shadow({shadow});{extra}">')


def X(name, cx, cy, w, **kw):
    return el(f"xel/{name}.png", cx, cy, w, **kw)


def C(name, cx, cy, w, **kw):
    return el(f"ui_el/cut/{name}.png", cx, cy, w, **kw)


def card(src, cx, cy, w, rot=0, bg="#F6EEFF", pad=None, radius=None, z=40, tape=None, tape_rot=-6, tape_w=None, label=None, label_pos="bl"):
    """Thẻ tranh kiểu nhãn dán: viền trắng, bóng, băng washi; src = ảnh vuông (tranh nền ngoài trong suốt → hiện nền pastel bg)."""
    pad = pad if pad is not None else w * 0.035
    radius = radius if radius is not None else w * 0.075
    tw = tape_w or w * 0.34
    t = ""
    if tape:
        t = X(tape, cx + w * 0.02, cy - w / 2 - w * 0.01, tw, rot=tape_rot, z=z + 2, shadow="0 6px 10px rgba(30,6,70,.25)")
    lb = ""
    if label:
        lb = (f'<div style="position:absolute;left:{cx - w / 2 + w * .06:.1f}px;top:{cy + w / 2 - w * .17:.1f}px;z-index:{z + 3};transform:rotate({rot}deg);'
              f'background:#fff;color:#3E3B47;font:700 {w * .062:.0f}px Manrope;padding:{w * .02:.0f}px {w * .05:.0f}px;border-radius:99px;box-shadow:0 8px 18px rgba(30,6,70,.3)">{label}</div>')
    return (f'<div style="position:absolute;left:{cx - w / 2:.1f}px;top:{cy - w / 2:.1f}px;width:{w:.1f}px;height:{w:.1f}px;transform:rotate({rot}deg);z-index:{z};'
            f'background:#fff;border-radius:{radius:.0f}px;padding:{pad:.0f}px;box-shadow:0 56px 90px -22px rgba(30,5,70,.55),0 14px 30px rgba(30,5,70,.28)">'
            f'<div style="width:100%;height:100%;border-radius:{max(0, radius - pad):.0f}px;background:{bg};overflow:hidden">'
            f'<img src="{src}" style="width:100%;height:100%;object-fit:cover;display:block"></div></div>' + t + lb)


def snowfall(W, H, seed=1, y0=0, y1=None, n=46, zone=None, z=4, size=1.0):
    """Hạt tuyết vẽ tay: chấm trắng đủ cỡ + vài sao 4 cánh. zone=(x0,y0,x1,y1) vùng KHÔNG rơi (vd vùng chữ)."""
    import random
    r = random.Random(seed)
    y1 = y1 or H
    out = []
    for i in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        if zone and zone[0] <= x <= zone[2] and zone[1] <= y <= zone[3]:
            continue
        s = r.choice([5, 7, 9, 12, 16]) * size
        op = r.uniform(.35, .85)
        out.append(f'<div style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{s:.0f}px;height:{s:.0f}px;border-radius:50%;background:#fff;opacity:{op:.2f};z-index:{z};filter:blur({0 if s < 10 else .4}px)"></div>')
    return "".join(out)


def flakes(items, z=6):
    """items: [(name, cx, cy, w, rot, op)] — bông tuyết lớn mờ trang trí."""
    return "".join(X(n, cx, cy, w, rot=rot, op=op, z=z, shadow="0 6px 14px rgba(30,6,70,.18)") for n, cx, cy, w, rot, op in items)


def sparkles(items, z=44):
    return "".join(kit.sparkle(x, y, s, color=c, rot=r, op=o, z=z) for x, y, s, c, r, o in items)


def pill_label(text, cx, cy, rot=0, size=56, z=50, icon=None, bg="#fff", color="#3E3B47"):
    ic = ""
    return (f'<div style="position:absolute;left:{cx}px;top:{cy}px;transform:translate(-50%,-50%) rotate({rot}deg);z-index:{z};background:{bg};color:{color};'
            f'font:700 {size}px Manrope;padding:{size * .32:.0f}px {size * .8:.0f}px;border-radius:99px;box-shadow:0 14px 28px rgba(30,6,70,.35);white-space:nowrap">{ic}{text}</div>')


def stroke_path(d, color, w, W, H, z=3, op=.9, seed=3, blur=0, dash=None):
    """Nét cọ sơn vệt (viền khô) — path SVG theo toạ độ ảnh cuối."""
    fid = f"s{seed}{abs(hash(d)) % 9999}"
    ds = f'stroke-dasharray="{dash}"' if dash else ""
    return (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;pointer-events:none;z-index:{z}" viewBox="0 0 {W} {H}"><defs>'
            f'<filter id="{fid}" x="-10%" y="-20%" width="120%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="0.006 0.05" numOctaves="3" seed="{seed}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="46" xChannelSelector="R" yChannelSelector="G"/>' + (f'<feGaussianBlur stdDeviation="{blur}"/>' if blur else '') + '</filter></defs>'
            f'<path d="{d}" stroke="{color}" stroke-opacity="{op}" stroke-width="{w}" fill="none" stroke-linecap="round" {ds} filter="url(#{fid})"/></svg>')


def page(name, dev, bg, glows, body, title, sub, texture=None):
    """Thêm tấm lót tối mềm sau vùng chữ (đảm bảo tương phản tiêu đề/phụ đề ≥ 4,5:1 dù nét cọ nền sáng chạy qua)."""
    W, H = kit.DEV[dev]["W"], kit.DEV[dev]["H"]
    sy = kit.DEV[dev]["sub_top"]
    scrim = kit.glow(-W * .12, -H * .02, W * 1.24, sy + 330, "rgba(36,12,92,.78)", 1)
    return kit.page(name, dev, bg, scrim + glows, body, title, sub, texture=texture)
