# Retention Message 16:9 — bản tông đèn vàng/cam ấm (cozy), khung đúng bộ nhận diện Artasy
# Nguồn tranh: retention_16x9_3840x2160.png (tranh Header đã duyệt, không chữ). Không AI gen — chỉ chỉnh màu + thêm ánh đèn.
import os, colorsys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, '..', 'retention_16x9_3840x2160.png')
ICON = os.path.join(HERE, 'icon_1024.png')
FONT = os.path.join(HERE, '..', '..', '..', '..', 'product-info', 'brand-assets', 'fonts', 'petrona', 'Petrona[wght].ttf')
PAPER = (0xF2, 0xEF, 0xF3); DOT = (0xE3, 0xDF, 0xE6); INK = (0x3E, 0x3B, 0x47)
WHEEL = ['#F084A4', '#F59F84', '#9EC582', '#C0B2E3', '#AE61E5']
def hexrgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))

def rgb2hsv(a):
    mx, mn = a.max(2), a.min(2); d = mx - mn + 1e-9
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    s = d / (mx + 1e-9)
    return h, s, mx
def hsv2rgb(h, s, v):
    c = v * s; hp = (h % 360) / 60; x = c * (1 - np.abs(hp % 2 - 1)); z = np.zeros_like(c)
    idx = np.floor(hp).astype(int) % 6
    lut = [(c, x, z), (x, c, z), (z, c, x), (z, x, c), (x, z, c), (c, z, x)]
    out = np.zeros(c.shape + (3,))
    for i, (R, G, B) in enumerate(lut):
        sel = idx == i; out[..., 0][sel] = R[sel]; out[..., 1][sel] = G[sel]; out[..., 2][sel] = B[sel]
    return out + (v - c)[..., None]

def radial(H, W, cx, cy, rx, ry=None):
    ry = ry or rx
    y, x = np.ogrid[:H, :W]
    return np.exp(-(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2))

def warm_scene():
    """Tranh 3840x2160 -> tông đèn vàng/cam: tường + rèm + nệm ấm lên, ô cửa giữ tím đêm, bóng đèn toả sáng."""
    a = np.asarray(Image.open(ART).convert('RGB')).astype(float) / 255
    H, W = a.shape[:2]
    h, s, v = rgb2hsv(a)
    purple = (h > 235) & (h < 315) & (s > .12)
    # vùng ô cửa sổ (trời đêm) giữ tím để có đối lập "ngoài lạnh – trong ấm"
    win = np.zeros((H, W), bool)
    win[int(.17 * H):int(.65 * H), int(.085 * W):int(.31 * W)] = True
    # chỉ giữ tím ở phần trời (thẫm), rèm sáng hơn thì cho ấm
    keep = win & (v < .70)
    shift = purple & ~keep
    # tường tím thẫm -> cam đất ấm; vùng sáng (rèm/nệm/vành) -> be/hồng đào
    hn = np.where(shift, 18 + (v - .45) * 22, h)             # ~ 18-28°: cam đất -> cam đào
    sn = np.where(shift, np.clip(.50 + (.80 - v) * .45, .30, .72), s)
    vn = np.where(shift, np.clip(v * 1.20 + .05, 0, 1), v)
    out = hsv2rgb(hn, sn, vn)
    # trời đêm trong cửa sổ: đẩy nhẹ sang chàm sâu cho đỡ "xám tím"
    wm = keep[..., None]
    out = np.where(wm, np.clip(out * np.array([.90, .88, 1.02]), 0, 1), out)
    # ánh trăng/vòng sáng sau gấu (hồng nhạt) -> kem ấm
    moon = (h > 330) | (h < 12); moon &= (s > .04) & (s < .22) & (v > .93)
    out = np.where(moon[..., None], np.array([1.0, .90, .78]), out)
    # tông ấm toàn ảnh (nhẹ) — trắng giấy trong sách vẫn kem, nét viền giữ nguyên
    out = np.clip(out * np.array([1.035, .985, .90]), 0, 1)

    # ---- ánh đèn: tìm bóng đèn vàng dọc dây (vùng trên) ----
    base = (np.asarray(Image.open(ART).convert('RGB')).astype(float))
    bulb = (base[..., 0] > 240) & (base[..., 1] > 205) & (base[..., 2] < 175) & (base[..., 2] > 70)
    bulb[int(.34 * H):] = False
    lab, n = ndi.label(bulb)
    cents = [c for i, c in enumerate(ndi.center_of_mass(bulb, lab, range(1, n + 1)))
             if (lab == i + 1).sum() > 900]
    glow = np.zeros((H, W, 3))
    amber = np.array([1.0, .58, .20]); gold = np.array([1.0, .78, .36])
    for cy, cx in cents:
        glow += radial(H, W, cx, cy, 560, 500)[..., None] * amber * .20
        glow += radial(H, W, cx, cy, 220, 210)[..., None] * gold * .30
        glow += radial(H, W, cx, cy, 80, 80)[..., None] * np.array([1, .93, .70]) * .45
    # vũng sáng ấm trên bàn/gấu (đèn bàn ngầm) + hào quang sau gấu
    glow += radial(H, W, .52 * W, .66 * H, 900, 520)[..., None] * np.array([1, .55, .20]) * .07
    out = 1 - (1 - out) * (1 - np.clip(glow, 0, .9))          # screen: sáng lên, không cháy viền
    # vignette nâu ấm ở góc -> ánh sáng tập trung vào giữa
    yy, xx = np.mgrid[:H, :W]
    d = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H * .55) / (H * .75)) ** 2)
    vig = np.clip(1 - .30 * np.clip(d - .55, 0, 1) ** 1.4, .70, 1)
    out = out * vig[..., None] * (1 - (1 - vig[..., None]) * 0) + (1 - vig[..., None]) * np.array([.16, .07, .03]) * .35
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype('uint8'))

def build(W, art_full):
    k = W / 3840; H = round(2160 * k); S = lambda v: round(v * k)
    art = art_full.resize((W, H), Image.LANCZOS)
    # nền giấy + lưới chấm (Background/Coloring Free Mode) — đúng token brand
    bg = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(bg)
    step = S(56); r_ = S(3.2)
    for y in range(step // 2, H, step):
        for x in range(step // 2, W, step): d.ellipse([x - r_, y - r_, x + r_, y + r_], fill=DOT)
    # thẻ tranh bo góc
    cw, ch = S(2050), S(1800); cx, cy = S(1650), (H - ch) // 2
    crop = art.crop((S(955), S(360), S(955) + cw, S(360) + ch))
    mask = Image.new('L', (cw, ch), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, cw - 1, ch - 1], radius=S(96), fill=255)
    bg = bg.convert('RGBA')
    # ánh đèn ấm toả ra ngoài thẻ (cam/vàng nhạt) — làm "đèn vàng" lan sang nền giấy
    halo = Image.new('RGBA', (W, H), (0, 0, 0, 0)); hd = ImageDraw.Draw(halo)
    hd.rounded_rectangle([cx - S(30), cy - S(30), cx + cw + S(30), cy + ch + S(30)], radius=S(120), fill=(255, 176, 84, 120))
    bg = Image.alpha_composite(bg, halo.filter(ImageFilter.GaussianBlur(S(110))))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([cx, cy + S(24), cx + cw, cy + ch + S(24)], radius=S(96), fill=(92, 52, 28, 78))
    bg = Image.alpha_composite(bg, sh.filter(ImageFilter.GaussianBlur(S(44)))).convert('RGB')
    bg.paste(crop, (cx, cy), mask)
    d = ImageDraw.Draw(bg)
    # icon = logo Artasy (icon store, nguyên bản)
    ic = Image.open(ICON).convert('RGB').resize((S(460), S(460)), Image.LANCZOS)
    im_ = Image.new('L', ic.size, 0); ImageDraw.Draw(im_).rounded_rectangle([0, 0, ic.size[0] - 1, ic.size[1] - 1], radius=S(103), fill=255)
    pcx = cx // 2 + S(20); ix = pcx - S(230); iy = S(560)
    sh2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh2).rounded_rectangle([ix, iy + S(16), ix + S(460), iy + S(476)], radius=S(103), fill=(174, 97, 229, 90))
    bg = Image.alpha_composite(bg.convert('RGBA'), sh2.filter(ImageFilter.GaussianBlur(S(36)))).convert('RGB')
    bg.paste(ic, (ix, iy), im_); d = ImageDraw.Draw(bg)
    # wordmark Petrona Bold
    f = ImageFont.truetype(FONT, S(168)); f.set_variation_by_axes([700])
    tw = d.textlength('Artasy', font=f); d.text((pcx - tw / 2, iy + S(540)), 'Artasy', font=f, fill=INK)
    # hàng chấm bánh xe màu
    n = len(WHEEL); gap = S(64); rr = S(15); x0 = pcx - ((n - 1) * gap) // 2; yy = iy + S(540) + S(260)
    for i, hx in enumerate(WHEEL): d.ellipse([x0 + i * gap - rr, yy - rr, x0 + i * gap + rr, yy + rr], fill=hexrgb(hx))
    return bg

if __name__ == '__main__':
    scene = warm_scene()
    scene.save(os.path.join(HERE, 'scene_warm_3840x2160.png'))
    build(3840, scene).save(os.path.join(HERE, '..', 'retention_warm_16x9_3840x2160.png'))
    build(5244, scene).save(os.path.join(HERE, '..', 'retention_warm_16x9_5244x2950.png'))
    build(1600, scene).save(os.path.join(HERE, 'prev_warm.png'))
    scene.resize((1600, 900), Image.LANCZOS).save(os.path.join(HERE, 'prev_warm_scene.png'))
