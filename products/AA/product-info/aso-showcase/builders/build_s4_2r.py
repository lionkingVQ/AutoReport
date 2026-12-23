"""Artasy (AA) - ảnh store #2 "One page, every mood" (COLOR PALETTE), iPad 13" + iPhone 6.9", KHÔNG bezel.

Kiểu TILES LIFT-OFF: 3 thẻ polaroid tranh làng ven hồ tô bằng 3 bảng màu THẬT của app (Forest Bloom / Phoenix Dawn / Moonlit — 22/10 tối đổi Velvet Dermis sang Forest Bloom cho ba họ màu khác hẳn: hồng-xanh lá / ấm / lạnh),
mỗi tranh ghép với thẻ palette THẬT (ô trắng bo góc, 2 hàng x 5 chấm màu lấy từ palettes.json, nhãn pill "#Tên"), zigzag, nghiêng, đè mép nhau.
Điểm nhận diện UI: tab "Default palette | Custom palette" cắt thẳng từ màn hình thật (ui/palette_V.png, ui_s2/m_palette.png),
nửa bánh xe 9 mảnh (ui_el/cut/wheel_*.png) và 1-2 công cụ thật tách nền (xô sơn, cọ). Vệt cọ đa sắc lấy đúng màu từng palette.
Vòng sửa 1 (giám khảo): dọn chấm, căn trục cọ-vệt, thẻ palette 0.92x, mép trái/phải iPhone cân, xô thấy giọt sơn, cọ lộ thân.
Chạy: python build_s4_2r.py   ->  set4/ipad/2_palette_r.png  +  set4/iphone/2_palette_r.png
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit  # noqa: E402
from callout_lib import ASSETS, crop_asset, float_el  # noqa: E402

PALS = json.load(open(HERE / "palettes.json", encoding="utf-8"))
C = kit.copy(2)
# nền "indigo" của kit đo chữ nhấn 2,8 (<3,0) do chấm lưới trắng đè lên vùng sáng nhất -> dùng cùng họ indigo nhưng đầu trên sâu hơn một nấc
BG = "linear-gradient(176deg,#5D4CCB 0%,#4D3BB6 48%,#2F2585 100%)"
ART_BOX = (84, 166, 1966, 2048)   # vùng tranh đã bỏ phần trong suốt -> vuông


# ───────────────────────── thành phần ─────────────────────────
def paint(W, H, strokes, d, seed=3, z=3, scale=60):
    """Vệt cọ đa sắc: cùng một đường d, mỗi nét một màu/độ dày/độ lệch -> như một vệt sơn nhiều vân. strokes = [(color, width, dx, dy, opacity)]."""
    out = (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;pointer-events:none;z-index:{z}" viewBox="0 0 {W} {H}"><defs>')
    for i in range(len(strokes)):
        out += (f'<filter id="s42p{seed}_{i}" filterUnits="userSpaceOnUse" x="-300" y="-300" width="{W + 600}" height="{H + 600}">'
                f'<feTurbulence type="fractalNoise" baseFrequency="0.006 0.05" numOctaves="3" seed="{seed + i * 3}" result="n"/>'
                f'<feDisplacementMap in="SourceGraphic" in2="n" scale="{scale}" xChannelSelector="R" yChannelSelector="G"/></filter>')
    out += '</defs>'
    for i, (col, wd, dx, dy, op) in enumerate(strokes):
        out += (f'<path d="{d}" transform="translate({dx},{dy})" stroke="{col}" stroke-opacity="{op}" stroke-width="{wd}" fill="none" '
                f'stroke-linecap="round" filter="url(#s42p{seed}_{i})"/>')
    return out + '</svg>'


def art_card(src, x, y, S, rot, z, tape, tape_rot=-3, tape_dx=0, pad=24):
    """Thẻ tranh polaroid (S = cạnh ngoài), băng keo màu palette dán mép trên."""
    tw, th = S * .38, S * .11
    tape_html = (f'<div style="position:absolute;left:{S / 2 - tw / 2 + tape_dx}px;top:{-th / 2 + 6}px;width:{tw}px;height:{th}px;background:{tape};'
                 f'opacity:.92;transform:rotate({tape_rot}deg);z-index:3;'
                 f'clip-path:polygon(0 8%,3% 0,7% 12%,11% 0,15% 10%,100% 0,97% 20%,100% 38%,96% 55%,100% 74%,97% 100%,85% 88%,70% 100%,0 92%,3% 70%,0 50%,4% 30%);'
                 f'box-shadow:0 6px 14px rgba(30,5,70,.2)"></div>')
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{S}px;height:{S}px;transform:rotate({rot}deg);z-index:{z}">'
            f'<div style="position:absolute;inset:0;padding:{pad}px;background:#fff;border-radius:{S * .097:.0f}px;'
            f'box-shadow:0 70px 110px -26px rgba(30,5,70,.62),0 16px 38px rgba(30,5,70,.3)">'
            f'<img src="{src}" style="width:100%;height:100%;display:block;border-radius:{S * .06:.0f}px;object-fit:cover"></div>{tape_html}</div>')


def is_pale(c):
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) > 205


def tile(name, cx, cy, w, rot, z, pill_bg):
    """Thẻ palette THẬT: ô trắng bo góc, 2 hàng x 5 chấm màu + nhãn pill '#Tên' tô màu palette đè mép dưới. (cx,cy) = tâm thẻ trắng."""
    k = w / 780
    d, gx, gy, padx, pady = 100 * k, 39 * k, 44 * k, 62 * k, 56 * k
    h = 2 * pady + 2 * d + gy
    dots = ""
    for c in PALS[name]:
        ring = "inset 0 0 0 3px rgba(62,59,71,.10)" if is_pale(c) else "inset 0 0 0 0 transparent"
        dots += f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:{c};box-shadow:{ring}"></div>'
    pill = (f'<div style="position:absolute;left:50%;bottom:{-48 * k}px;transform:translateX(-50%);height:{92 * k}px;padding:0 {42 * k}px;border-radius:{28 * k}px;'
            f'background:{pill_bg};color:#fff;font-weight:700;font-size:{56 * k}px;letter-spacing:.2px;display:flex;align-items:center;white-space:nowrap;'
            f'border:{5 * k}px solid #fff;box-shadow:0 12px 24px rgba(30,5,70,.32)">#{name}</div>')
    return (f'<div style="position:absolute;left:{cx - w / 2}px;top:{cy - h / 2}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);z-index:{z};'
            f'background:#fff;border-radius:{50 * k}px;'
            f'box-shadow:0 0 0 {3 * k}px rgba(255,255,255,.55),0 60px 100px -22px rgba(30,5,70,.66),0 16px 42px rgba(30,5,70,.42),0 4px 12px rgba(30,5,70,.30);'
            f'display:grid;grid-template-columns:repeat(5,{d}px);column-gap:{gx}px;row-gap:{gy}px;padding:{pady}px {padx}px;align-content:center;justify-content:center">'
            f'{dots}{pill}</div>'), h


def wheel(src, x, y, w, rot=0, z=12, ring_c="#fff", sw=1000, sh=544, cx=500, cy=544, r_in=300):
    """Nửa bánh xe 9 mảnh THẬT + lòng trắng (đúng như trên màn app, nơi bánh xe nằm trên nền trắng). (x,y) = góc trái-trên ảnh bánh xe, w = bề rộng."""
    k = w / sw
    rr = (r_in + 12) * k
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{sh * k}px;transform:rotate({rot}deg);z-index:{z};'
            f'filter:drop-shadow(0 34px 40px rgba(28,4,66,.42))">'
            f'<div style="position:absolute;left:{cx * k - rr}px;top:{cy * k - rr}px;width:{2 * rr}px;height:{rr}px;border-radius:{rr}px {rr}px 0 0;background:{ring_c}"></div>'
            f'<img src="{src}" style="position:absolute;left:0;top:0;width:{w}px"></div>')


def _smooth_alpha(mask, blur=1.2):
    """Mặt nạ nhị phân -> alpha mượt (không răng cưa): blur nhẹ rồi nén đoạn giữa."""
    from PIL import ImageFilter as IF
    m = Image.fromarray((mask * 255).astype("uint8")).filter(IF.GaussianBlur(blur))
    a = np.asarray(m).astype(float) / 255
    a = np.clip((a - .30) / .45, 0, 1)
    return Image.fromarray((a * 255).astype("uint8"))


def tool_assets():
    """Hai công cụ THẬT tách nền từ Figma. Cọ: bản tách sẵn còn quầng bóng xám-trắng viền ragged quanh thân -> dựng lại mặt nạ chỉ giữ thân cọ
    (pixel trung tính/tím bão hoà, bỏ quầng hơi ngả tím), lấp lỗ, bỏ 1px viền, alpha mượt. Xô sơn: bỏ 1px viền ngả màu + alpha mượt."""
    im = Image.open(HERE / "ui_el/cut/bucket_selected.png").convert("RGBA").crop((15, 0, 289, 408))
    a = np.array(im.getchannel("A")) > 128
    a = ndi.binary_erosion(a, iterations=1)
    im.putalpha(_smooth_alpha(a, .8))
    im.save(ASSETS / "s42_bucket.png")
    bucket = "callout_assets/s42_bucket.png"

    im = Image.open(HERE / "ui_el/cut/brush_brush_selected.png").convert("RGBA")
    arr = np.array(im).astype(int)
    R, G, B, A = arr[..., 0], arr[..., 1], arr[..., 2], arr[..., 3]
    body = (((abs(R - G) <= 1) & (abs(G - B) <= 1)) | ((B - G) > 25)) & (A > 0)
    body = ndi.binary_opening(ndi.binary_closing(body, iterations=2), iterations=2)
    lab, n = ndi.label(body)
    body = lab == (1 + int(np.argmax(ndi.sum(body, lab, range(1, n + 1)))))
    body = ndi.binary_erosion(ndi.binary_fill_holes(body), iterations=1)
    ys, xs = np.where(body)
    im.putalpha(_smooth_alpha(body, 1.2))
    im = im.crop((xs.min() - 3, ys.min() - 3, xs.max() + 4, ys.max() + 4))
    im.save(ASSETS / "s42_brush.png")
    return bucket, "callout_assets/s42_brush.png", im.height / im.width


def brush_at_tip(src, ratio, tip_x, tip_y, rot, w, z=46, shadow="0 28px 30px rgba(28,4,66,.4)"):
    """Đặt cọ sao cho ĐẦU CỌ (giữa mép trên) trúng (tip_x, tip_y) sau khi xoay rot độ cùng chiều kim đồng hồ quanh tâm."""
    import math
    h = w * ratio
    t = math.radians(rot)
    cx, cy = tip_x - (h / 2) * math.sin(t), tip_y + (h / 2) * math.cos(t)
    return float_el(src, round(cx - w / 2, 1), round(cy - h / 2, 1), w, rot=rot, z=z, shadow=shadow)


def capsule_asset(src, box, name):
    """Cắt thanh tab THẬT từ màn hình app rồi bo viên thuốc (nền trắng quanh viên xám) để thả nổi, nền ngoài trong suốt."""
    im = Image.open(HERE / src).convert("RGBA").crop(box)
    w, h = im.size
    m = Image.new("L", (w * 4, h * 4), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 4 - 1, h * 4 - 1), radius=h * 2, fill=255)
    im.putalpha(m.resize((w, h), Image.LANCZOS))
    im.save(ASSETS / f"{name}.png")
    return f"callout_assets/{name}.png"


def spill(items):
    return "".join(kit.dot(x, y, r, c, .98, z=38) for x, y, r, c in items)


ARTS = {}


def arts():
    if not ARTS:
        for key, nm in (("forest", "1810340001__pal_ForestBloom"), ("phoenix", "1810340001__pal_PhoenixDawn"), ("moon", "1810340001__pal_Moonlit")):
            ARTS[key] = crop_asset(f"art/{nm}.png", ART_BOX, f"s42_art_{key}")
    return ARTS


# ───────────────────────── iPad 13" ─────────────────────────
def rimmed(shadow):
    """Viền sáng 2px quanh cọ (áp trước, rồi mới đổ bóng) để đầu cọ tím tách khỏi vệt."""
    return "0 0 2px rgba(255,255,255,.95)) drop-shadow(" + shadow


def build_ipad(name="2_palette_r"):
    W, H = 2064, 2752
    A = arts()
    bucket, brush, bratio = tool_assets()
    tab = capsule_asset("ui/palette_V.png", (697, 2360, 1607, 2510), "s42_tab_ipad")
    body = ""
    # vệt cọ đa sắc nền (màu = chính palette của từng cặp), thò ra ở khoảng trống đối diện mỗi thẻ tranh
    body += paint(W, H, [("#C864A4", 170, 0, 0, .95), ("#78A389", 70, 0, -92, .95), ("#D6A1DA", 60, 0, 96, .95)],
                  "M 2100 1250 C 1700 1330, 1300 1420, 900 1390", 5, 3)
    body += paint(W, H, [("#FFA116", 150, 0, 0, .97), ("#ED2B0A", 62, 0, 84, .97), ("#F01D7A", 54, 0, -86, .97)],
                  "M -60 1810 C 300 1760, 700 1720, 1060 1730", 8, 4)
    # vệt Moonlit KẾT THÚC đúng dưới đầu cọ, cuối vệt cùng hướng thân cọ (~38 độ) -> cọ đang vẽ ra vệt
    body += paint(W, H, [("#74A4EA", 170, 0, 0, .96), ("#DCFBFF", 56, 0, -86, .96), ("#8863E2", 64, 0, 92, .96)],
                  "M 380 2735 C 950 2730, 1350 2690, 1540 2540 S 1733 2330, 1780 2293", 11, 5)

    # tab "Default palette | Custom palette" (UI thật) 0.92x, lùi trái 40px, nghiêng ngược chiều thẻ Velvet
    body += float_el(tab, 882, 856, 966, rot=-3, z=56, shadow="0 40px 50px rgba(28,4,66,.45)")
    # cặp A - Velvet Dermis (thẻ palette 0.92x, mép gần tranh lùi ra -> lộ thêm bến thuyền)
    body += art_card(A["forest"], 70, 800, 640, -5, 30, "#78A389", -4)
    t, _ = tile("Forest Bloom", 1030, 1340, 718, 4, 50, "#9C527D"); body += t
    # cặp B - Phoenix Dawn (dịch phải, hết đè góc tranh Moonlit)
    body += art_card(A["phoenix"], 1380, 1470, 640, 4, 31, "#FFD71C", 3, 24)
    t, _ = tile("Phoenix Dawn", 1074, 1990, 736, -4, 51, "#B44D0F"); body += t
    # cặp C - Moonlit
    body += art_card(A["moon"], 60, 2070, 640, -4, 32, "#B1D7F3", -3, -10)
    t, _ = tile("Moonlit", 1048, 2460, 736, 4, 52, "#5067CB"); body += t

    # công cụ THẬT: xô sơn đổ vệt Velvet (phải) + cọ vẽ nét cuối Moonlit (dưới phải)
    body += float_el(bucket, 1700, 1040, 250, rot=8, z=48, shadow="0 34px 36px rgba(28,4,66,.42)")
    body += brush_at_tip(brush, bratio, 1845, 2240, 52, 68, shadow=rimmed("0 28px 30px rgba(28,4,66,.4)"))

    body += spill([(1330, 1160, 34, "#C864A4"), (1430, 1100, 22, "#78A389"), (1250, 1090, 20, "#D6A1DA")])
    # chấm trên vệt Phoenix: kem/vàng tách khỏi nền hồng-đỏ
    body += spill([(780, 1710, 32, "#FFD71C"), (690, 1650, 21, "#FFE9A8"), (870, 1650, 18, "#FFE9A8")])
    body += spill([(1500, 2350, 34, "#8863E2"), (1580, 2300, 21, "#74A4EA"), (1458, 2262, 19, "#B1D7F3")])

    body += (kit.sparkle(1970, 760, 100, "#fff", 8) + kit.sparkle(1560, 1210, 60, "#FFE5E4", -10, .95) + kit.sparkle(300, 1790, 90, "#fff", -8)
             + kit.sparkle(120, 1600, 56, "#FFE5E4", 0, .9) + kit.sparkle(1960, 2150, 90, "#fff", 12) + kit.sparkle(760, 2700, 56, "#fff", 0, .9)
             + kit.dot(1960, 1330, 24, "#F084A4") + kit.dot(150, 1880, 22, "#F59F84") + kit.dot(1995, 2270, 22, "#C0B2E3"))
    glows = kit.glow(-200, 1000, 2500, 1800, "rgba(130,110,255,.75)", .55) + kit.glow(900, 1700, 1500, 1200, "rgba(240,132,164,.5)", .45)
    return kit.page(name, "ipad", BG, glows, body, C["title"], C["sub"])


# ───────────────────────── iPhone 6.9" ─────────────────────────
def build_iphone(name="2_palette_r"):
    W, H = 1290, 2796
    A = arts()
    bucket, brush, bratio = tool_assets()
    tab = capsule_asset("ui_s2/m_palette.png", (230, 2490, 1330, 2685), "s42_tab_iphone")
    body = ""
    S = 560
    # vệt cọ thò ra ở khoảng trống phía trên mỗi thẻ palette (đối diện thẻ tranh)
    body += paint(W, H, [("#C864A4", 130, 0, 0, .95), ("#78A389", 54, 0, -70, .95), ("#D6A1DA", 48, 0, 76, .95)],
                  "M 1400 850 C 1150 880, 850 960, 520 1010", 5, 3, scale=48)
    body += paint(W, H, [("#FFA116", 120, 0, 0, .97), ("#ED2B0A", 50, 0, 68, .97), ("#F01D7A", 44, 0, -68, .97)],
                  "M -80 1355 C 200 1315, 450 1405, 800 1415", 8, 4, scale=48)
    # vệt Moonlit: nằm trong khe giữa tranh Phoenix và thẻ Moonlit, kết thúc dưới đầu cọ
    body += paint(W, H, [("#74A4EA", 130, 0, 0, .96), ("#DCFBFF", 46, 0, -68, .96), ("#8863E2", 50, 0, 72, .96)],
                  "M 430 2050 C 750 2060, 1000 2022, 1146 1972", 11, 5, scale=48)

    # mép trái/phải cân nhau (~30-40px), thẻ palette 0.92x, mép gần tranh lùi ra để lộ tranh
    body += art_card(A["forest"], 48, 665, S, -5, 30, "#78A389", -4)
    t, _ = tile("Forest Bloom", 905, 1040, 672, 4, 50, "#9C527D"); body += t
    body += art_card(A["phoenix"], 680, 1285, S, 4, 31, "#FFD71C", 3, 20)
    t, _ = tile("Phoenix Dawn", 386, 1655, 681, -4, 51, "#B44D0F"); body += t
    body += art_card(A["moon"], 45, 1925, S, -4, 32, "#B1D7F3", -3, -60)
    t, _ = tile("Moonlit", 900, 2290, 681, 4, 52, "#5067CB"); body += t
    body += float_el(tab, 145, 2556, 1000, rot=-2.5, z=56, shadow="0 36px 44px rgba(28,4,66,.45)")

    # xô lên cao, giọt sơn nằm trọn trên mép thẻ Velvet; cọ nằm trong khe, thân lộ hết
    body += float_el(bucket, 1022, 622, 210, rot=8, z=58, shadow="0 30px 32px rgba(28,4,66,.42)")
    body += brush_at_tip(brush, bratio, 1205, 1945, 67, 62, shadow=rimmed("0 26px 28px rgba(28,4,66,.4)"))
    body += kit.sparkle(70, 1440, 64, "#fff", -8)   # 22/10: bỏ sao cạnh phụ đề (chữ dài de/fr chạm sao)
    glows = kit.glow(-200, 900, 1700, 1500, "rgba(130,110,255,.75)", .55) + kit.glow(300, 1500, 1200, 1000, "rgba(240,132,164,.5)", .45)
    return kit.page(name, "iphone", BG, glows, body, C["title"], C["sub"])


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "both"
    if which in ("ipad", "both"):
        build_ipad()
    if which in ("iphone", "both"):
        build_iphone()
