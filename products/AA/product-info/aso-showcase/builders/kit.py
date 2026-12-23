"""Artasy (AA) — bộ dựng ảnh store v4: 1 khung chung cho iPad 13" (2064x2752) và iPhone 6.9" (1290x2796).

    import sys; sys.path.insert(0, W); import kit
    html = kit.device('ipad', 'ui/brush_V.png', x, y, width, rot=0, art=('art/1940440001_line.png', 'art/1940440001__vivid.png'))
    kit.page('1_hello_ipad', 'ipad', 'violet', glows, body, title, sub)       # ghi s4_<name>.html cạnh W, render ra W/set4/<device>/<name>.png

Toạ độ trong body là px của khung ảnh cuối (gốc trái-trên). Chữ/brand: Petrona (tiêu đề) + Manrope (thân), chữ nhấn gradient hồng→đào→kem + gạch uốn kem.
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
import os

OUT_ROOT = HERE / "set4"
for d in ("ipad", "iphone"):
    (OUT_ROOT / d).mkdir(parents=True, exist_ok=True)

# Chế độ dựng LỚP NỀN cho localize/Android (22/10): SHOWCASE_BASE=1 -> render KHÔNG chữ vào base/<SHOWCASE_TAG>/<dev>/<name>.png; chữ được dán sau theo từng ngôn ngữ (i18n_compose.py).
# SHOWCASE_WIDEN=N -> trang rộng thêm N px mỗi bên (nội dung giữ nguyên toạ độ, dịch +N) để cắt/thu về tỉ lệ 9:16 của Google Play.
SHOWCASE_BASE = os.environ.get("SHOWCASE_BASE") == "1"
SHOWCASE_TAG = os.environ.get("SHOWCASE_TAG", "std")
SHOWCASE_WIDEN = int(os.environ.get("SHOWCASE_WIDEN", "0"))

DEV = {
    "ipad": dict(W=2064, H=2752, h1=214, h1_top=128, sub=74, sub_top=640, u=1.0, dot=76, sq=30, sq_gap=14, store="ipad13"),
    "iphone": dict(W=1290, H=2796, h1=158, h1_top=150, sub=60, sub_top=540, u=0.625, dot=52, sq=22, sq_gap=10, store="iphone69"),
    # Creative assets mới của App Store (Apple 05/10/2026, iOS/iPadOS 27+): KHÔNG chữ — h1/sub chỉ để css() có đủ khoá.
    "header": dict(W=3840, H=1646, h1=214, h1_top=128, sub=74, sub_top=640, u=1.0, dot=76, sq=30, sq_gap=14, store="creative_header_21x9"),
    "search": dict(W=3840, H=2560, h1=280, h1_top=192, sub=74, sub_top=700, u=1.0, dot=76, sq=39, sq_gap=18, store="creative_search_3x2"),
}

# nền violet-họ: đủ tối để chữ trắng ≥4,5:1 và chữ nhấn hồng-đào ≥3:1; xoay vòng cho nhịp màu cả bộ
BG = {
    "violet": ("linear-gradient(176deg,#7A3FCF 0%,#6B33BD 48%,#46218F 100%)", "rgba(240,132,164,.55)"),
    "indigo": ("linear-gradient(176deg,#6A55DC 0%,#5340C4 48%,#31268A 100%)", "rgba(120,170,255,.50)"),
    "orchid": ("linear-gradient(176deg,#9A3DC4 0%,#7F2FAE 48%,#4F1A82 100%)", "rgba(255,150,210,.55)"),
    "berry": ("linear-gradient(176deg,#9644D0 0%,#7A35B5 48%,#4C1C82 100%)", "rgba(255,170,190,.55)"),
}

SQUIGGLE = ("data:image/svg+xml;utf8,"
            "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 240 34' preserveAspectRatio='none'>"
            "<path d='M6 20 C 36 2, 70 34, 120 16 S 204 4, 234 20' fill='none' stroke='%23FFE9B8' stroke-width='9' stroke-linecap='round'/></svg>")

WHEEL = ["#B88D6D", "#9EC582", "#F3A8AD", "#FFE5E4", "#F084A4", "#667057", "#F59F84", "#914D4E", "#C0B2E3"]

# bezel chính thức Apple (gitignored, tự tải bằng scripts/aso-screenshot/fetch_apple_bezels.py --product AA --add ipad-air-m4 | iphone-17)
BEZEL = {
    "ipad": dict(frame=REPO / "products/AA/product-info/device-frames/apple_ipad_air_m4_13_portrait_gray-b1a7b6/frame.png", fw=2300, fh=2980, sx=126, sy=124, sw=2048, sh=2732, mask=REPO / "products/AA/product-info/device-frames/apple_ipad_air_m4_13_portrait_gray-b1a7b6/screen_mask.png"),
    "iphone": dict(frame=REPO / "products/AA/product-info/device-frames/apple_iphone_17_portrait_gray-92889e/frame.png", fw=1350, fh=2760, sx=72, sy=69, sw=1206, sh=2622, mask=REPO / "products/AA/product-info/device-frames/apple_iphone_17_portrait_gray-92889e/screen_mask.png"),
}

# hình chữ nhật canvas trắng (px của file UI nguồn): để phủ tranh riêng lên màn tô
CANVAS = {
    "ui/brush_V.png": (348, 558, 1955, 2165), "ui/color_default_V.png": (348, 558, 1955, 2165), "ui/palette_V.png": (348, 558, 1955, 2165),
    "ui_s2/ipad_peek_default_V.png": (348, 558, 1955, 2165), "ui_s2/ipad_peek_select_V.png": (348, 558, 1955, 2165),
    "ui_s2/m_color_default.png": (144, 900, 1415, 2171), "ui_s2/m_peek_default.png": (144, 900, 1415, 2171), "ui_s2/m_peek_select.png": (144, 900, 1415, 2171),
    "ui_s2/m_palette.png": (144, 900, 1415, 2171), "ui_s2/m_brush.png": (144, 900, 1415, 2171),
}


_MASKS = {}


def _mask_uri(p):
    """Mặt nạ màn hình dạng data URI (mask-image không nạp được file:// vì CORS)."""
    import base64
    if p not in _MASKS:
        _MASKS[p] = "data:image/png;base64," + base64.b64encode(Path(p).read_bytes()).decode()
    return _MASKS[p]


def css(dev, d=None):
    d = d or DEV[dev]
    W, H = d["W"], d["H"]
    return f'''
@font-face{{font-family:"Petrona";src:url("fonts/Petrona.ttf");font-weight:100 900}}
@font-face{{font-family:"PetronaI";src:url("fonts/Petrona-Italic.ttf");font-weight:100 900}}
@font-face{{font-family:"Manrope";src:url("fonts/Manrope.ttf");font-weight:200 800}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{position:relative;font-family:"Manrope",sans-serif;color:#fff}}
.bg{{position:absolute;inset:0}}
.dots{{position:absolute;inset:0;background-image:radial-gradient(circle,rgba(255,255,255,.17) {d["dot"] * .06:.1f}px,transparent {d["dot"] * .073:.1f}px);background-size:{d["dot"]}px {d["dot"]}px;
  -webkit-mask-image:linear-gradient(180deg,#000 0%,rgba(0,0,0,.6) 60%,rgba(0,0,0,.15) 100%)}}
.glow{{position:absolute;border-radius:50%;z-index:2}}
.grain{{position:absolute;inset:0;mix-blend-mode:soft-light;opacity:.4;pointer-events:none;z-index:60}}
h1{{position:absolute;left:0;width:100%;top:{d["h1_top"]}px;text-align:center;font-family:"Petrona",serif;font-weight:700;font-size:{d["h1"]}px;line-height:1.0;letter-spacing:-2px;
  color:#fff;text-shadow:0 6px 30px rgba(52,16,104,.35);z-index:30}}
h1 em{{font-family:"PetronaI",serif;font-style:normal;font-weight:700;position:relative;display:inline-block;padding:0 .1em .24em 0;margin:0 -.1em -.24em 0;color:#FFB4D2;
  background:linear-gradient(96deg,#FFB0D6 0%,#FFBE98 55%,#FFDC74 100%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;text-shadow:none}}
h1 em::after{{content:"";position:absolute;left:2%;right:calc(2% + .1em);bottom:calc(.24em - {d["sq_gap"]}px);height:{d["sq"]}px;background:url("{SQUIGGLE}") center/100% 100% no-repeat}}
.sub{{position:absolute;left:0;width:100%;top:{d["sub_top"]}px;text-align:center;font-weight:500;font-size:{d["sub"]}px;letter-spacing:.4px;color:rgba(255,255,255,.96);z-index:30}}
.abs{{position:absolute}}
.spark{{position:absolute;z-index:40;filter:drop-shadow(0 4px 10px rgba(52,16,104,.3))}}
.shadow{{box-shadow:0 70px 110px -20px rgba(30,5,70,.55),0 18px 40px rgba(30,5,70,.25)}}
'''


NOISE = ('<svg class="grain" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg"><filter id="g"><feTurbulence type="fractalNoise" '
         'baseFrequency=".8" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .4  0 0 0 0 .7  0 0 0 .9 0"/></filter>'
         '<rect width="100%" height="100%" filter="url(#g)"/></svg>')


def sparkle(x, y, s, color="#fff", rot=0, op=1, z=40):
    return (f'<svg class="spark" style="left:{x - s / 2}px;top:{y - s / 2}px;width:{s}px;height:{s}px;transform:rotate({rot}deg);opacity:{op};z-index:{z}" viewBox="-1 -1 2 2">'
            f'<path d="M0,-1 C0.08,-0.32 0.32,-0.08 1,0 C0.32,0.08 0.08,0.32 0,1 C-0.08,0.32 -0.32,0.08 -1,0 C-0.32,-0.08 -0.08,-0.32 0,-1Z" fill="{color}"/></svg>')


def dot(x, y, r, color, op=.95, z=40):
    return (f'<div class="abs" style="left:{x - r}px;top:{y - r}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%;background:{color};opacity:{op};'
            f'box-shadow:0 8px 18px rgba(40,8,90,.28);z-index:{z}"></div>')


def glow(x, y, w, h, color, op=1):
    return (f'<div class="glow" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;'
            f'background:radial-gradient(closest-side,{color},rgba(255,255,255,0));opacity:{op}"></div>')


def device(kind, ui, x, y, width, rot=0, art=None, reveal=True, z=20, shadow=True, art_scale=1.08, mask_d=None):
    """Máy có bezel thật + màn hình UI Figma. kind: 'ipad'|'iphone'. ui: đường dẫn tương đối W (vd 'ui/brush_V.png').
    width = bề rộng cả khung máy hiển thị (px). art=(line_png, color_png) phủ tranh lên canvas trắng; reveal=True hé lộ màu bằng mặt nạ nét cọ (tô dở).
    Trả về HTML tuyệt đối (gốc trái-trên của khung máy = (x,y), xoay rot độ quanh tâm)."""
    b = BEZEL[kind]
    sc = width / b["fw"]
    ph = b["fh"]
    sh = ("filter:drop-shadow(0 70px 90px rgba(28,4,66,.55)) drop-shadow(0 16px 30px rgba(28,4,66,.3));" if shadow else "")
    inner = f'<img src="{ui}" class="abs" style="left:0;top:0;width:{b["sw"]}px;height:{b["sh"]}px">'
    if art and ui in CANVAS:
        # đổi toạ độ canvas từ px nguồn → px màn hình bezel
        from PIL import Image
        iw, ih = Image.open(HERE / ui).size
        x0, y0, x1, y1 = CANVAS[ui]
        fx, fy = b["sw"] / iw, b["sh"] / ih
        cx, cy, cw, ch = x0 * fx, y0 * fy, (x1 - x0) * fx, (y1 - y0) * fy
        line, col = art
        k = art_scale
        off = -(k - 1) / 2 * 2048
        uid = f"{kind}{abs(hash(ui + col)) % 99999}"
        mask = ""
        if reveal:
            mask = (f'<defs><filter id="e{uid}" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.011" numOctaves="2" seed="4" result="n1"/>'
                    f'<feDisplacementMap in="SourceGraphic" in2="n1" scale="95" xChannelSelector="R" yChannelSelector="G" result="d1"/>'
                    f'<feTurbulence type="fractalNoise" baseFrequency="0.09 0.012" numOctaves="2" seed="9" result="n2"/>'
                    f'<feDisplacementMap in="d1" in2="n2" scale="30" xChannelSelector="R" yChannelSelector="G"/></filter>'
                    f'<mask id="m{uid}" maskUnits="userSpaceOnUse" x="-200" y="-200" width="2500" height="2500"><g filter="url(#e{uid})" fill="#fff">'
                    f'<path d="M470,-120 C470,300 540,560 600,880 S800,1320 960,1620 S1030,2000 1070,2200 L2400,2200 L2400,-120 Z"/></g></mask></defs>')
        inner += (f'<svg class="abs" style="left:{cx:.1f}px;top:{cy:.1f}px;width:{cw:.1f}px;height:{ch:.1f}px" viewBox="0 0 2048 2048" preserveAspectRatio="none">{mask}'
                  f'<rect width="2048" height="2048" fill="#fff"/><image href="{line}" x="{off:.0f}" y="{off:.0f}" width="{2048 * k:.0f}" height="{2048 * k:.0f}"/>'
                  f'<image href="{col}" x="{off:.0f}" y="{off:.0f}" width="{2048 * k:.0f}" height="{2048 * k:.0f}"' + (f' mask="url(#m{uid})"' if reveal else '') + '/></svg>')
    inner = (f'<div class="abs" style="left:{b["sx"]}px;top:{b["sy"]}px;width:{b["sw"]}px;height:{b["sh"]}px;-webkit-mask-image:url({_mask_uri(b["mask"])});-webkit-mask-size:100% 100%;mask-image:url({_mask_uri(b["mask"])});mask-size:100% 100%;overflow:hidden">{inner}</div>'
             f'<img src="{b["frame"].as_uri()}" class="abs" style="left:0;top:0;width:{b["fw"]}px;height:{ph}px">')
    return (f'<div class="abs" style="left:{x}px;top:{y}px;width:{b["fw"]}px;height:{ph}px;transform:scale({sc:.5f}) rotate({rot}deg);transform-origin:0 0;z-index:{z};{sh}">{inner}</div>'
            if rot == 0 else
            f'<div class="abs" style="left:{x}px;top:{y}px;width:{b["fw"] * sc:.1f}px;height:{ph * sc:.1f}px;transform:rotate({rot}deg);z-index:{z}">'
            f'<div class="abs" style="left:0;top:0;width:{b["fw"]}px;height:{ph}px;transform:scale({sc:.5f});transform-origin:0 0;{sh}">{inner}</div></div>')


DEFAULT_TEXTURE = "paint"   # paint | paint_soft | sketch | dots (lưới chấm cũ)


def page(name, dev, bg, glows, body, title, sub, texture=None, title_zone=True):
    """Ghi s4_<name>.html cạnh W và render PNG ra W/set4/<dev>/<name>.png. bg: tên trong BG hoặc CSS background.
    SHOWCASE_BASE=1: render nền KHÔNG chữ ra W/base/<SHOWCASE_TAG>/<dev>/<name>.png (ghi s4_<dev>_<name>__<tag>.html); SHOWCASE_WIDEN=N: trang rộng thêm N px mỗi bên."""
    d = dict(DEV[dev])
    d0W = d["W"]
    d["W"] = d0W + 2 * SHOWCASE_WIDEN
    bgcss = BG[bg][0] if bg in BG else bg
    tex = texture or DEFAULT_TEXTURE
    wrap = lambda inner: (f'<div style="position:absolute;left:{SHOWCASE_WIDEN}px;top:0;width:{d0W}px;height:{d["H"]}px">{inner}</div>' if SHOWCASE_WIDEN else inner)
    if tex == "dots":
        under, tail = '<div class="dots"></div>', NOISE
        html_mid = f'{wrap(glows)}{under}'
    else:
        import bgart
        under, tail = bgart.layers(dev, bg if bg in BG else "violet", tex, wh=(d["W"], d["H"]), title=title_zone)
        html_mid = f'{under}{wrap(glows)}'
    body = wrap(body)
    hide = "<style>h1,.sub{visibility:hidden}</style>" if SHOWCASE_BASE else ""
    html = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>AA {name}</title><style>{css(dev, d)}</style>{hide}</head><body>'
            f'<div class="bg" style="background:{bgcss}"></div>{html_mid}<h1>{title}</h1><p class="sub">{sub}</p>{body}{tail}</body></html>')
    if SHOWCASE_BASE:
        f = HERE / f"s4_{dev}_{name}__{SHOWCASE_TAG}.html"
        out = HERE / "base" / SHOWCASE_TAG / dev / f"{name}.png"
        out.parent.mkdir(parents=True, exist_ok=True)
    else:
        f = HERE / f"s4_{dev}_{name}.html"
        out = OUT_ROOT / dev / f"{name}.png"
        out.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html, encoding="utf-8")
    r = subprocess.run([sys.executable, str(REPO / "scripts" / "render_html.py"), "--html", str(f), "--out", str(out), "--width", str(d["W"]), "--height", str(d["H"])],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(dev, name, (r.stdout + r.stderr).strip()[-140:])
    return out


def copy(n):
    deck = json.load(open(HERE / "copy_deck.json", encoding="utf-8"))
    return next(s for s in deck["slots"] if s["n"] == n)
