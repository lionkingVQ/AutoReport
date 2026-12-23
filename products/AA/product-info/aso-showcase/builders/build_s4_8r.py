"""Artasy (AA) - khung 8 "color-your-calm" VÒNG SỬA r1 (CLOSER / CTA, KHÔNG máy): bàn tranh đầy màu + cổng bánh xe ôm icon app.
Giữ bản gốc build_s4_8.py; file này ghi name = "8_color-your-calm_r".

Sửa so với bản gốc (theo giám khảo vòng 1):
 iPad : quạt 5 thẻ thu nhỏ + dịch vào trong (lề >= 28px, hết tiếp tuyến mép); capy thu ~92%; lộ mặt sư tử + que marshmallow/lửa của thỏ;
        washi sư tử đổi đào-vàng; thẻ khinh khí cầu giảm bão hoà, sư tử/thỏ tăng nhẹ; cổng bánh xe x1.12 nâng lên lấp khoảng trống;
        bút thu ~88% cho cùng cỡ cọ, cả hai kéo vào trong.
 iPhone: washi thỏ/sư tử chuyển ra góc ngoài (không bị capy che); cọ/bút đối xứng, lề >= 28px, hạ xuống cho thoáng;
        thẻ xoay mạnh hơn (tung polaroid), hoán đổi sư tử lên hàng trên - khinh khí cầu xuống gần CTA; cụm thẻ x0.95 nới khoảng chữ phụ;
        hai dải sơn bên hông kéo dài, luồn sau capy.
Icon app giữ <= 1.15x gốc (file gốc 256px -> 294px); CTA nổi hơn nhờ cổng to hơn, không phóng icon quá giới hạn.
Sửa 22/10 (art director): BỎ icon/logo Artasy (người xem đang đứng trên trang sản phẩm của chính app, không cần logo) và bỏ cổng bánh xe rỗng;
thay bằng bánh xe 9 màu dạng "mặt trời mọc" (cả hình quạt, không còn lòng trắng) toả từ đáy ảnh, chồng thẻ tranh đứng trên nó -> hết khoảng trống.
iPad: 5 thẻ xếp quạt theo vòng cung quanh tâm bánh xe. iPhone: giữ 2-1-2, hạ xuống để thẻ dưới đè lên mép bánh xe. Bản cổng+icon: build_s4_8r_pre_ad.py.
Vòng 22/10 tối (Leader): (1) bánh xe quạt dùng bảng màu Velvet Dermis (không còn Macaroon trùng với bánh xe ở khung 1; khung 2 đã đổi sang Forest Bloom / Phoenix Dawn / Moonlit
nên Velvet Dermis chưa xuất hiện ở đâu khác); (2) 5 thẻ = 5 tranh NHIỀU CHI TIẾT và CHƯA dùng ở khung nào khác (lâu đài, kasbah kính màu, capybara, khinh khí cầu hoa, sư tử).
Bản trước: build_s4_8r_pre_v3.py.
Chạy:  PYTHONIOENCODING=utf-8 python build_s4_8r.py [ipad|iphone]   ->  set4/<dev>/8_color-your-calm_r.png
"""
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit  # noqa: E402
from callout_lib import ASSETS  # noqa: E402

NAME = "8_color-your-calm_r"
C = kit.copy(8)
HOLE = (255, 251, 252)          # trắng ấm lót lòng bánh xe (như nền trắng của màn app)
GOLD = "#F6C99A"                # washi đào-vàng (thay lilac của thẻ sư tử)


# ───────────────────────── tài sản ─────────────────────────
def _vivid(im, sat):
    import matplotlib.colors as mc
    a = np.array(im).astype(float)
    hsv = mc.rgb_to_hsv(a[..., :3] / 255)
    hsv[..., 1] = np.clip(hsv[..., 1] * sat, 0, 1)
    out = mc.hsv_to_rgb(hsv) * 255
    return Image.fromarray(np.dstack([out, a[..., 3]]).astype(np.uint8), "RGBA")


def art_sq(src, name, sat=1.0, margin=0.015, out=1000, bg=None):
    """Tranh tô (art/*.png) -> vuông cắt theo khung tranh, tuỳ chọn tăng bão hoà (tô vivid)."""
    im = Image.open(HERE / src).convert("RGBA")
    if sat != 1.0:
        im = _vivid(im, sat)
    x0, y0, x1, y1 = im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
    w, h = x1 - x0, y1 - y0
    s = int(max(w, h) * (1 + 2 * margin))
    cv = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    cv.paste(im.crop((x0, y0, x1, y1)), ((s - w) // 2, (s - h) // 2))
    cv = cv.resize((out, out), Image.LANCZOS)
    if bg:      # tranh không có khung tô nền (lâu đài, kasbah): đặt nền pastel nhạt để thẻ đồng đều với các thẻ có nền tô
        base = Image.new("RGBA", cv.size, bg + (255,))
        base.alpha_composite(cv)
        cv = base
    cv.save(ASSETS / f"{name}.png")
    return f"callout_assets/{name}.png"


def arch_asset(name="s48_r_arch"):
    """Nửa bánh xe 9 mảnh THẬT (bản có tên, đã bỏ nhãn) + lòng trắng lót. 1000x501: bán kính ngoài 500, lõi 300, đáy phẳng y=500."""
    ring = Image.open(HERE / "ui_el/cut/palette_wheel_named.png").convert("RGBA").crop((0, 152, 1000, 653))
    W, H = ring.size
    k = 4
    m = Image.new("L", (W * k, H * k), 0)
    ImageDraw.Draw(m).pieslice((500 * k - 308 * k, H * k - 308 * k, 500 * k + 308 * k, H * k + 308 * k), 180, 360, fill=255)
    m = m.resize((W, H), Image.LANCZOS)
    base = Image.new("RGBA", (W, H), HOLE + (0,))
    base.putalpha(m)
    base.alpha_composite(ring)
    base.save(ASSETS / f"{name}.png")
    return f"callout_assets/{name}.png", W, H


PIE_PALETTE = "Velvet Dermis"
PIE_ORDER = ["#489894", "#50B1B6", "#75425F", "#934B69", "#F06380", "#FB565A", "#F97D6C", "#FF9472", "#F17F7F", "#F6A596"]   # lạnh -> ấm, 10 màu của palette


def pie_asset(name="s48_pie_velvet"):
    """Bánh xe dạng hình quạt đặc (không lòng rỗng) từ bảng màu THẬT Velvet Dermis (palettes.json), 10 mảnh x 18 độ; 1000x500, bán kính 500, đáy phẳng y=500."""
    import json
    pal = json.load(open(HERE / "palettes.json", encoding="utf-8"))[PIE_PALETTE]
    assert sorted(c.upper() for c in pal) == sorted(c.upper() for c in PIE_ORDER)
    cols = [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in PIE_ORDER]
    n = len(cols)
    step = 180 / n
    k = 4
    big = Image.new("RGBA", (1000 * k, 501 * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    for i, c in enumerate(cols):
        d.pieslice((0, 0, 1000 * k, 1000 * k), 180 + step * i, 180 + step * (i + 1) + (0.6 if i < n - 1 else 0), fill=c + (255,))
    big = big.resize((1000, 501), Image.LANCZOS)
    big.save(ASSETS / f"{name}.png")
    return f"callout_assets/{name}.png", 1000, 501, cols


def pie_html(pie, cx, base_y, R, z=9):
    path, W, H, _ = pie
    return (f'<img src="{path}" style="position:absolute;left:{cx - R:.1f}px;top:{base_y - R:.1f}px;width:{2 * R}px;height:{2 * R * H / W:.1f}px;z-index:{z};'
            f'filter:drop-shadow(0 -10px 36px rgba(255,200,230,.28)) drop-shadow(0 -4px 14px rgba(28,4,66,.3))">')


def icon_asset(name="s48_r_icon"):
    """Icon app THẬT bo góc 22,37% (chuẩn iOS), nền ngoài trong suốt."""
    im = Image.open(HERE / "ui_el/covers/app_icon_store.jpg").convert("RGBA")
    s = im.width
    k = 8
    m = Image.new("L", (s * k, s * k), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, s * k - 1, s * k - 1), radius=int(s * k * 0.2237), fill=255)
    im.putalpha(m.resize((s, s), Image.LANCZOS))
    im.save(ASSETS / f"{name}.png")
    return f"callout_assets/{name}.png"


def rim_asset(src, name, rim_w=11):
    """Nhãn dán cho công cụ: thêm viền trắng mịn quanh silhouette (đồng nhất với bút ngòi đã die-cut của khung 1)."""
    from scipy import ndimage as ndi
    im = Image.open(HERE / src).convert("RGBA")
    pad = rim_w + 6
    arr = np.pad(np.array(im).astype(float), ((pad, pad), (pad, pad), (0, 0)))
    mask = ndi.gaussian_filter(arr[..., 3] / 255, 1.2) > 0.5
    d = ndi.distance_transform_edt(~mask)
    rim_a = np.clip(rim_w + 0.5 - d, 0, 1)
    sa = arr[..., 3:4] / 255
    rgb = 255 * (1 - sa) + arr[..., :3] * sa
    a = np.maximum(rim_a, sa[..., 0])
    Image.fromarray(np.dstack([rgb, a * 255]).clip(0, 255).astype(np.uint8), "RGBA").save(ASSETS / f"{name}.png")
    w, h = Image.open(ASSETS / f"{name}.png").size
    return f"callout_assets/{name}.png", w, h


# ───────────────────────── thành phần ─────────────────────────
def stroke(W, H, d, color, width, seed, z=6, op=.97, scale=46, fx=0.008, fy=0.05):
    """Nét cọ sơn: stroke tròn đầu, mép loang như lông cọ khô."""
    fid = f"s48r{seed}{abs(hash(d + color)) % 99999}"
    return (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;pointer-events:none;z-index:{z}" viewBox="0 0 {W} {H}">'
            f'<defs><filter id="{fid}" filterUnits="userSpaceOnUse" x="-300" y="-300" width="{W + 600}" height="{H + 600}">'
            f'<feTurbulence type="fractalNoise" baseFrequency="{fx} {fy}" numOctaves="3" seed="{seed}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="{scale}" xChannelSelector="R" yChannelSelector="G"/></filter></defs>'
            f'<path d="{d}" stroke="{color}" stroke-opacity="{op}" stroke-width="{width}" fill="none" stroke-linecap="round" filter="url(#{fid})"/></svg>')


def tape(w, h, rot, color, left, top, z=3, op=.93):
    return (f'<div style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);background:{color};z-index:{z};opacity:{op};'
            f'clip-path:polygon(0 8%,3% 0,6% 10%,9% 0,12% 8%,15% 0,100% 0,100% 100%,94% 92%,91% 100%,88% 90%,85% 100%,0 100%);'
            f'box-shadow:0 6px 14px rgba(30,5,70,.2)"></div>')


def polaroid(src, cx, cy, S, rot, z, tp=None, pad=None):
    """Thẻ polaroid tranh đã tô: viền trắng, bo góc, đổ bóng sâu, băng washi dán mép. (cx,cy) = tâm thẻ.
    tp = (màu, góc, dx[, dy[, độ đục]]): dx/dy dịch tâm băng so với giữa cạnh trên."""
    pad = pad or round(S * .032)
    t = ""
    if tp:
        col, trot, dx = tp[:3]
        dy = tp[3] if len(tp) > 3 else 0
        op = tp[4] if len(tp) > 4 else .93
        tw, th = S * .30, S * .085
        t = tape(tw, th, trot, col, S / 2 - tw / 2 + dx, -th / 2 + 4 + dy, op=op)
    return (f'<div style="position:absolute;left:{cx - S / 2:.1f}px;top:{cy - S / 2:.1f}px;width:{S}px;height:{S}px;transform:rotate({rot}deg);z-index:{z}">'
            f'<div style="position:absolute;inset:0;padding:{pad}px;background:#fff;border-radius:{S * .085:.0f}px;'
            f'box-shadow:0 60px 100px -26px rgba(30,5,70,.48),0 16px 36px rgba(30,5,70,.28),0 4px 12px rgba(30,5,70,.22)">'
            f'<img src="{src}" style="width:100%;height:100%;display:block;border-radius:{S * .05:.0f}px;object-fit:cover;background:#fff"></div>{t}</div>')


def tool(path, w, h, tip_x, tip_y, theta, z, scale=1.12, shadow="0 26px 30px rgba(28,4,66,.42)"):
    """Cọ/bút: (tip_x, tip_y) = giữa cạnh trên (đầu cọ); theta = độ nghiêng (dương = ngả phải) quanh tâm ảnh."""
    dw, dh = w * scale, h * scale
    th = math.radians(theta)
    dx, dy = math.sin(th), -math.cos(th)
    cx, cy = tip_x - dx * dh / 2, tip_y - dy * dh / 2
    return (f'<img src="{path}" style="position:absolute;left:{cx - dw / 2:.1f}px;top:{cy - dh / 2:.1f}px;width:{dw:.1f}px;height:{dh:.1f}px;'
            f'transform:rotate({theta}deg);z-index:{z};filter:drop-shadow({shadow})">')


def arch_icon(arch, icon, cx, base_y, aw, iw, z=34, drop=40):
    """Cổng bánh xe (aw = bề rộng hiển thị) đặt đáy phẳng tại base_y, icon app (iw) đứng giữa lòng cổng, nhô xuống `drop` px dưới đáy."""
    path, W, H = arch
    ah = aw * H / W
    r = iw * .2237
    out = (f'<img src="{path}" style="position:absolute;left:{cx - aw / 2:.1f}px;top:{base_y - ah:.1f}px;width:{aw}px;z-index:{z};'
           f'filter:drop-shadow(0 34px 44px rgba(28,4,66,.5)) drop-shadow(0 8px 14px rgba(28,4,66,.25))">')
    out += (f'<img src="{icon}" style="position:absolute;left:{cx - iw / 2:.1f}px;top:{base_y + drop - iw:.1f}px;width:{iw}px;height:{iw}px;border-radius:{r:.0f}px;z-index:{z + 2};'
            f'box-shadow:0 36px 50px -6px rgba(24,2,60,.58),0 10px 22px rgba(24,2,60,.34),0 0 0 3px rgba(255,255,255,.55)">')
    return out


def drops(items, z=44):
    return "".join(kit.dot(x, y, r, c, .98, z=z) for x, y, r, c in items)


# ───────────────────────── cấu hình ─────────────────────────
def arts():
    return {
        "castle": art_sq("art/1810310001.png", "s48_v3_castle", sat=1.7, bg=(236, 227, 250)),
        "kasbah": art_sq("art/2880040001.png", "s48_v3_kasbah", sat=1.7, bg=(236, 227, 250)),
        "capy": art_sq("art/1940440001__vivid.png", "s48_v3_capy"),
        "balloon": art_sq("art/2820160001__pal_PhoenixDawn.png", "s48_v3_balloon", sat=0.92),
        "lion": art_sq("art/3210010001.png", "s48_v3_lion", sat=1.8),
    }


# bố cục iPad: (tên, tâm x, tâm y, cạnh S, góc, z, washi)
IPAD_CARDS = [
    ("rabbit", 418, 1630, 586, -27, 21, ("#F59F84", -4, -170, 8)),
    ("balloon", 1646, 1623, 586, 27, 22, ("#F3A8AD", 4, 170, 8)),
    ("bear", 623, 1255, 606, -12, 23, ("#9EC582", -4, -40)),
    ("lion", 1441, 1240, 606, 12, 24, (GOLD, 4, 50, 0, .85)),
    ("capy", 1032, 1290, 720, 0, 26, ("#F084A4", -3, 0)),
]


def fan(pivot, R, spec):
    """Xếp thẻ theo vòng cung bán kính R quanh pivot: spec = [(tên, góc lệch so với phương thẳng đứng (độ), cạnh S, z, washi)]; thẻ xoay đúng bằng góc đó."""
    out = []
    for key, ang, S, z, tp in spec:
        t = math.radians(ang)
        out.append((key, pivot[0] + R * math.sin(t), pivot[1] - R * math.cos(t), S, ang, z, tp))
    return out


def build_ipad():
    W, H = 2064, 2752
    A = arts()
    pie = pie_asset()
    body = ""
    # bánh xe 9 màu toả từ đáy ảnh (cả hình quạt, không lòng trắng): tâm (1032, 2800), bán kính 1000 -> đỉnh y=1800
    body += pie_html(pie, 1032, 2800, 940)
    # dải sơn hai bên luồn sau thẻ
    body += stroke(W, H, "M -100 1020 C 120 960, 330 990, 600 880", "#C0B2E3", 170, 21, z=6, scale=44)
    body += stroke(W, H, "M 2160 1030 C 1930 960, 1720 990, 1460 880", "#F59F84", 170, 25, z=6, scale=44)
    # 5 thẻ đứng trên bánh xe: capy cao nhất ở giữa, hai bên thấp dần và nghiêng ra ngoài; thẻ nào cũng đè lên mép bánh xe, lề >= 30px
    cards = [
        ("balloon", 398, 1940, 560, -22, 25, ("#F59F84", -4, -170, 8)),
        ("lion", 1650, 1935, 560, 22, 25, ("#F3A8AD", 4, 170, 8)),
        ("kasbah", 520, 1560, 660, -11, 23, ("#9EC582", -4, -40)),
        ("capy", 1544, 1560, 660, 11, 24, (GOLD, 4, 50, 0, .85)),
        ("castle", 1032, 1500, 880, 0, 26, ("#F084A4", -3, 0)),
    ]
    for key, cx, cy, S, rot, z, tp in cards:
        body += polaroid(A[key], cx, cy, S, rot, z, tp)
    # cọ/bút thật cắm đầu xuống bánh xe hai bên
    brush = rim_asset("callout_assets/s42_brush.png", "s48_r_t_brush")
    body += tool(brush[0], brush[1], brush[2], 280, 2716, 163, 40, scale=0.86)
    body += tool("callout_assets/s41_t_pen.png", 140, 532, 1796, 2720, 197, 40, scale=0.84)
    body += drops([(95, 2490, 20, "#F084A4"), (66, 2430, 13, "#C0B2E3"), (1986, 2500, 20, "#F59F84"), (2000, 2440, 13, "#9EC582")], z=39)
    body += (kit.sparkle(760, 960, 84, "#fff", 8) + kit.sparkle(120, 880, 90, "#FFE5E4", 0, .95) + kit.sparkle(1960, 850, 100, "#fff", 8)
             + kit.sparkle(220, 1700, 64, "#fff", 0, .9) + kit.sparkle(1850, 1730, 64, "#FFE5E4", 0, .9)
             + kit.dot(90, 1500, 22, "#F59F84") + kit.dot(1990, 1480, 24, "#F3A8AD"))
    glows = kit.glow(-100, 900, 2300, 1500, "rgba(240,132,164,.75)", .6) + kit.glow(400, 1950, 1300, 800, "rgba(255,229,228,.8)", .45)
    return kit.page(NAME, "ipad", C["bg"], glows, body, C["title"], C["sub"])


def build_iphone():
    W, H = 1290, 2796
    A = arts()
    pie = pie_asset()
    body = ""
    # bánh xe 9 màu toả từ đáy ảnh: tâm (645, 2850), bán kính 700 -> đỉnh y=2150
    body += pie_html(pie, 645, 2850, 700)
    # hai dải sơn bên hông luồn sau capy
    body += stroke(W, H, "M -140 1478 C 60 1420, 250 1470, 580 1405", "#C0B2E3", 150, 21, z=6, scale=40)
    body += stroke(W, H, "M 1430 1520 C 1240 1565, 1080 1500, 720 1565", "#F59F84", 150, 25, z=6, scale=40)
    # 2-1-2 xoay mạnh như polaroid tung; hàng dưới hạ xuống để đè lên mép bánh xe
    body += polaroid(A["kasbah"], 350, 1010, 513, -9, 21, ("#9EC582", -6, -40))
    body += polaroid(A["capy"], 944, 1060, 513, 6, 22, (GOLD, 5, 46, 0, .85))
    body += polaroid(A["castle"], 645, 1457, 638, 1, 26, ("#F084A4", -3, 0))
    body += polaroid(A["balloon"], 330, 1990, 513, 8, 23, ("#F59F84", -38, -214, 18))
    body += polaroid(A["lion"], 960, 2010, 513, -7, 24, ("#F3A8AD", 36, 214, 18))
    brush = rim_asset("callout_assets/s42_brush.png", "s48_r_t_brush")
    body += tool(brush[0], brush[1], brush[2], 149, 2752, 170, 40, scale=0.94)
    body += tool("callout_assets/s41_t_pen.png", 140, 532, 1109, 2762, 190, 40, scale=0.94)
    body += drops([(270, 2760, 16, "#F59F84"), (322, 2716, 11, "#C0B2E3"), (1010, 2766, 16, "#F084A4"), (965, 2722, 11, "#9EC582")], z=39)
    body += (kit.sparkle(645, 2260, 70, "#fff", 8) + kit.sparkle(70, 700, 70, "#FFE5E4", 0, .95) + kit.sparkle(1230, 690, 76, "#fff", 8)
             + kit.dot(40, 1478, 18, "#F59F84") + kit.dot(1250, 1530, 20, "#F3A8AD"))
    glows = kit.glow(-100, 800, 1500, 1300, "rgba(240,132,164,.75)", .6) + kit.glow(100, 2250, 1100, 700, "rgba(255,229,228,.8)", .45)
    return kit.page(NAME, "iphone", C["bg"], glows, body, C["title"], C["sub"])


if __name__ == "__main__":
    which = sys.argv[1:] or ["ipad", "iphone"]
    if "ipad" in which:
        build_ipad()
    if "iphone" in which:
        build_iphone()
