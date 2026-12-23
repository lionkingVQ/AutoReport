"""Bộ trợ giúp dựng callout (phần UI được nhấc ra khỏi thiết bị, phóng to, nghiêng, đè mép máy) cho ảnh store iPad của Artasy.

Dùng cùng build_v2.py:   from build_v2 import page, sparkle, dot, glow, wheel_svg, PW, PH ...
                          from callout_lib import crop_asset, lift_card, swipe, ring, connector
Mọi toạ độ là px của khung ảnh cuối 2064×2752 (gốc trái-trên).
"""
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "callout_assets"
ASSETS.mkdir(exist_ok=True)


def crop_asset(src, box, name, scale=1.0):
    """Cắt một vùng UI thật. src tương đối so với thư mục làm việc (vd 'ui/brush_V.png'); box=(x0,y0,x1,y1) px của ảnh nguồn.
    Lưu callout_assets/<name>.png (PNG RGBA) và trả đường dẫn tương đối để nhúng vào HTML."""
    im = Image.open(HERE / src).convert("RGBA").crop(box)
    if scale != 1:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    p = ASSETS / f"{name}.png"
    im.save(p)
    return f"callout_assets/{name}.png"


def lift_card(src, x, y, w, rot=0, radius=56, pad=0, bg="#fff", z=40, shadow=True, border=None, extra=""):
    """Thẻ nhấc ra: ảnh `src` rộng w px, góc trái-trên (x,y) trước khi xoay, xoay rot độ quanh tâm, bo góc, đổ bóng."""
    sh = ("box-shadow:0 60px 100px -24px rgba(30,5,70,.55),0 14px 34px rgba(30,5,70,.28);" if shadow else "")
    bd = f"border:{border};" if border else ""
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z};background:{bg};'
            f'border-radius:{radius}px;padding:{pad}px;{sh}{bd}{extra}">'
            f'<img src="{src}" style="width:100%;display:block;border-radius:{max(0, radius - pad)}px"></div>')


def swipe(d, width=300, color="#F084A4", opacity=.55, seed=3, z=5, blur=0):
    """Nét cọ sơn vệt (viền khô như bút lông) phủ toàn khung — d là path SVG theo toạ độ ảnh cuối. Đặt z thấp để nằm sau UI."""
    fid = f"sw{seed}{abs(hash(d)) % 9999}"
    b = f'<feGaussianBlur stdDeviation="{blur}"/>' if blur else ""
    return (f'<svg style="position:absolute;left:0;top:0;width:2064px;height:2752px;pointer-events:none;z-index:{z}" viewBox="0 0 2064 2752">'
            f'<defs><filter id="{fid}" x="-10%" y="-20%" width="120%" height="140%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.006 0.05" numOctaves="3" seed="{seed}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="46" xChannelSelector="R" yChannelSelector="G"/>{b}</filter></defs>'
            f'<path d="{d}" stroke="{color}" stroke-opacity="{opacity}" stroke-width="{width}" fill="none" stroke-linecap="round" filter="url(#{fid})"/></svg>')


def ring(cx, cy, r, color="#F084A4", w=10, z=45, dash=None):
    """Vòng khoanh quanh chi tiết nguồn trên màn hình thiết bị."""
    ds = f"stroke-dasharray:{dash};" if dash else ""
    return (f'<svg style="position:absolute;left:{cx - r - w}px;top:{cy - r - w}px;width:{2 * (r + w)}px;height:{2 * (r + w)}px;z-index:{z};overflow:visible">'
            f'<circle cx="{r + w}" cy="{r + w}" r="{r}" fill="none" stroke="{color}" stroke-width="{w}" style="{ds}"/></svg>')


def connector(x0, y0, x1, y1, color="#F084A4", w=8, z=44, curve=0.0, dash=None):
    """Đường nối từ chi tiết nguồn tới thẻ callout; curve (−1..1) uốn cong nhẹ."""
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    cx, cy = mx - (y1 - y0) * curve, my + (x1 - x0) * curve
    ds = f'stroke-dasharray="{dash}"' if dash else ""
    return (f'<svg style="position:absolute;left:0;top:0;width:2064px;height:2752px;pointer-events:none;z-index:{z}" viewBox="0 0 2064 2752">'
            f'<path d="M{x0},{y0} Q{cx},{cy} {x1},{y1}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" {ds}/></svg>')


def float_el(src, x, y, w, rot=0, z=42, shadow="0 30px 40px rgba(28,4,66,.38)", extra=""):
    """Thả nổi một thành phần ĐÃ TÁCH NỀN (PNG trong suốt, vd 'ui_el/cut/wheel_tablet.png' hoặc 'ui_el/covers/nan_signature.png') — không thẻ nền,
    chỉ đổ bóng theo hình (drop-shadow). x,y = góc trái-trên trước khi xoay; w = bề rộng hiển thị (px). Không phóng quá ~1.15x kích thước gốc của ảnh."""
    return (f'<img src="{src}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z};'
            f'filter:drop-shadow({shadow});{extra}">')


def bubble(src, cx, cy, d, ring_w=14, ring="#fff", z=44, zoom=1.0, ox=0, oy=0, bg="#F2EFF3"):
    """Bong bóng tròn phóng to một chi tiết: ảnh src (bất kỳ) hiển thị trong hình tròn đường kính d, viền trắng ring_w, bóng mềm.
    zoom>1 phóng thêm bên trong khung tròn; ox,oy (px, theo ảnh hiển thị) dịch ảnh để đưa chi tiết cần nhấn vào giữa."""
    return (f'<div style="position:absolute;left:{cx - d / 2}px;top:{cy - d / 2}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;z-index:{z};'
            f'background:{bg};border:{ring_w}px solid {ring};box-shadow:0 40px 70px -10px rgba(28,4,66,.5),0 10px 24px rgba(28,4,66,.3)">'
            f'<img src="{src}" style="position:absolute;left:{-(d * (zoom - 1) / 2) + ox}px;top:{-(d * (zoom - 1) / 2) + oy}px;width:{d * zoom}px;'
            f'height:{d * zoom}px;object-fit:cover"></div>')
