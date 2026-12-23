"""Khung 4 (brushes) — cắt 6 công cụ THẬT (bút/cọ/xô/con lăn) từ ảnh Figma @4 gốc: tách nền theo sắc độ, khử viền, xoay ở 4x rồi thu về.
Phóng tối đa 1.15x kích thước gốc. Có thể đổi sắc tím của công cụ sang màu nét vẽ (xoay hue chỉ ở pixel bão hoà; phần xám giữ nguyên).
Tài sản ra: callout_assets/s44_*.png
"""
import colorsys
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "callout_assets"
ASSETS.mkdir(exist_ok=True)
MAXZOOM = 1.15


def _hue_shift(rgb, hue_to, sat_gain=1.0, v_gain=1.0, from_h=262.0, smin=0.18):
    """Xoay hue của pixel bão hoà (mảng uint8 HxWx3) từ ~tím gốc sang hue_to (độ); pixel xám (s thấp) giữ nguyên."""
    a = rgb.astype(np.float32) / 255.0
    mx, mn = a.max(-1), a.min(-1)
    s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    # HSV vector hoá
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    d = np.maximum(mx - mn, 1e-6)
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60.0
    mask = s > smin
    # trọng số mềm theo độ bão hoà để viền mượt
    w = np.clip((s - smin * 0.6) / (smin * 1.2), 0, 1)
    h2 = (h + (hue_to - from_h)) % 360.0
    h_new = np.where(mask, h2, h)
    s_new = np.clip(np.where(mask, s * sat_gain, s), 0, 1)
    v_new = np.clip(np.where(mask, mx * v_gain, mx), 0, 1)
    c = v_new * s_new
    x = c * (1 - np.abs((h_new / 60.0) % 2 - 1))
    m = v_new - c
    hh = (h_new // 60).astype(int) % 6
    out = np.zeros_like(a)
    for k, (rr, gg, bb) in enumerate([(c, x, 0 * c), (x, c, 0 * c), (0 * c, c, x), (0 * c, x, c), (x, 0 * c, c), (c, 0 * c, x)]):
        sel = hh == k
        out[..., 0] = np.where(sel, rr, out[..., 0])
        out[..., 1] = np.where(sel, gg, out[..., 1])
        out[..., 2] = np.where(sel, bb, out[..., 2])
    out = out + m[..., None]
    blend = w[..., None]
    res = a * (1 - blend) + out * blend
    return (np.clip(res, 0, 1) * 255 + 0.5).astype(np.uint8)


def cut_tool(raw, name, rot=0, hue=None, sat_gain=1.0, v_gain=1.0, fill_rows=False, tip="top", ss=4, out_scale=2.0, bright=1.0, smin=0.18, open_r=2, sigma=2.0):
    """raw = tên file ui_el/<raw>.png (ảnh Figma @4 nền giấy). rot = độ xoay theo chiều kim đồng hồ (CSS), 0 = đầu công cụ hướng lên.
    Trả dict(path, w, h, tipx, tipy): w,h = kích thước hiển thị (px, = 1.15 x gốc); (tipx,tipy) = điểm đầu (đầu ngòi / đầu cọ / giọt sơn) trong ảnh hiển thị."""
    im = Image.open(HERE / "ui_el" / f"{raw}.png").convert("RGB")
    a = np.asarray(im).astype(int)
    R, G, Bc = a[..., 0], a[..., 1], a[..., 2]
    bgtint = (R - G >= 2) & (R - G <= 4) & (Bc - G >= 3) & (Bc - G <= 5)
    cand = ~bgtint
    cand = ndi.binary_closing(cand, iterations=2)
    cand = ndi.binary_fill_holes(cand)
    lab, n = ndi.label(cand)
    sizes = ndi.sum(cand, lab, range(1, n + 1))
    cand = lab == (1 + int(np.argmax(sizes)))
    cand = ndi.binary_opening(cand, structure=np.ones((3, 3), bool), iterations=1)
    lab, n = ndi.label(cand)
    sizes = ndi.sum(cand, lab, range(1, n + 1))
    cand = lab == (1 + int(np.argmax(sizes)))
    if fill_rows:
        for y in range(cand.shape[0]):
            op = np.where(cand[y])[0]
            if len(op):
                cand[y, op[0]:op[-1] + 1] = True

    # làm mượt mép: median bỏ đuôi/mẩu bóng sót, rồi Gaussian bỏ răng cưa 1px dọc cạnh thẳng
    cand = ndi.median_filter(cand.astype(np.uint8), size=5) > 0
    if open_r:
        yy, xx = np.mgrid[-open_r:open_r + 1, -open_r:open_r + 1]
        cand = ndi.binary_opening(cand, structure=(xx ** 2 + yy ** 2) <= open_r ** 2 + 0.5)
    mf_full = ndi.gaussian_filter(cand.astype(float), sigma)          # mặt nạ MỀM (dưới điểm ảnh) -> alpha mép mịn, không bậc thang
    cand = mf_full > 0.5
    lab, n = ndi.label(cand)
    sizes = ndi.sum(cand, lab, range(1, n + 1))
    cand = lab == (1 + int(np.argmax(sizes)))
    mf_full = mf_full * ndi.binary_dilation(cand, iterations=3)

    ys, xs = np.where(cand)
    pad = 3
    y0, y1, x0, x1 = max(0, ys.min() - pad), min(a.shape[0], ys.max() + 1 + pad), max(0, xs.min() - pad), min(a.shape[1], xs.max() + 1 + pad)
    cand = cand[y0:y1, x0:x1]
    mf = mf_full[y0:y1, x0:x1]
    rgb = a[y0:y1, x0:x1].astype(np.uint8)
    h, w = cand.shape

    core = ndi.binary_erosion(cand, iterations=1)
    idx = ndi.distance_transform_edt(~core, return_indices=True)[1]
    rgb = rgb[idx[0], idx[1]]
    if hue is not None:
        rgb = _hue_shift(rgb, hue, sat_gain, v_gain, smin=smin)
    rgb_img = Image.fromarray(rgb, "RGB")
    if bright != 1.0:
        rgb_img = ImageEnhance.Brightness(rgb_img).enhance(bright)

    mpad = np.pad(mf.astype(np.float32), 6)
    m = Image.fromarray(mpad, "F").resize(((w + 12) * ss, (h + 12) * ss), Image.BICUBIC)
    marr = np.asarray(m).astype(float)
    al = (np.clip((marr - 0.5) * 2.4 + 0.5, 0, 1) * 255).astype(np.uint8)
    rgb_big = Image.new("RGB", ((w + 12) * ss, (h + 12) * ss))
    rgb_big.paste(rgb_img.resize((w * ss, h * ss), Image.LANCZOS), (6 * ss, 6 * ss))
    rb = np.asarray(rgb_big).copy()
    mk = np.zeros(rb.shape[:2], bool)
    mk[6 * ss:(6 + h) * ss, 6 * ss:(6 + w) * ss] = True
    ii = ndi.distance_transform_edt(~mk, return_indices=True)[1]
    rb = rb[ii[0], ii[1]]
    big = Image.fromarray(np.dstack([rb, al]), "RGBA")

    if tip == "top":
        top = np.where(cand.any(axis=1))[0][0]
        tx = np.where(cand[top:top + 3].any(axis=0))[0].mean()
        ty = top
    else:  # 'drip' = điểm thấp nhất (giọt sơn của xô)
        bot = np.where(cand.any(axis=1))[0][-1]
        tx = np.where(cand[bot - 2:bot + 1].any(axis=0))[0].mean()
        ty = bot + 1
    tipb = ((tx + 6) * ss + ss / 2, (ty + 6) * ss)
    cx0, cy0 = big.width / 2, big.height / 2
    phi = math.radians(-rot)
    rbig = big.rotate(-rot, resample=Image.BICUBIC, expand=True)
    dx, dy = tipb[0] - cx0, tipb[1] - cy0
    ndx, ndy = dx * math.cos(phi) + dy * math.sin(phi), -dx * math.sin(phi) + dy * math.cos(phi)
    tip_r = (rbig.width / 2 + ndx, rbig.height / 2 + ndy)

    k = MAXZOOM * out_scale / ss
    fin = rbig.resize((max(1, round(rbig.width * k)), max(1, round(rbig.height * k))), Image.LANCZOS)
    fin.save(ASSETS / f"{name}.png")
    return dict(path=f"callout_assets/{name}.png", w=fin.width / out_scale, h=fin.height / out_scale,
                tipx=tip_r[0] * k / out_scale, tipy=tip_r[1] * k / out_scale, native=(w * MAXZOOM, h * MAXZOOM))


def tool_html(t, x, y, z=40, shadow="0 26px 30px rgba(28,4,66,.42)) drop-shadow(0 0 10px rgba(28,4,66,.25)", extra=""):
    """Đặt công cụ sao cho điểm đầu (tipx,tipy) rơi đúng (x,y) của khung ảnh cuối."""
    return (f'<img src="{t["path"]}" style="position:absolute;left:{round(x - t["tipx"])}px;top:{round(y - t["tipy"])}px;width:{round(t["w"])}px;height:{round(t["h"])}px;'
            f'z-index:{z};filter:drop-shadow({shadow});{extra}">')


if __name__ == "__main__":
    # thử cắt cả 6 công cụ, xem trên nền tối
    specs = [("bucket_selected", "bucket", dict(tip="drip")), ("brush_soft_selected", "soft", {}), ("brush_grain_selected", "grain", {}),
             ("brush_brush_selected", "brush", {}), ("brush_autograph_selected", "pen", dict(fill_rows=True)), ("brush_texture_selected", "roller", {})]
    sheet = Image.new("RGBA", (2100, 900), (88, 48, 168, 255))
    x = 20
    for raw, nm, kw in specs:
        t = cut_tool(raw, f"s44_test_{nm}", **kw)
        im = Image.open(HERE / t["path"]).convert("RGBA")
        im = im.resize((round(t["w"]), round(t["h"])), Image.LANCZOS)
        sheet.alpha_composite(im, (x, 20))
        x += im.width + 40
        print(nm, t["w"], t["h"], t["tipx"], t["tipy"])
    sheet.save(HERE / "callout_assets" / "s44_test_sheet.png")
