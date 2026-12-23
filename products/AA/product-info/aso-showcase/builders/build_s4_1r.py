"""Artasy (AA) — ảnh 1 · VÒNG SỬA r1 · HOOK "Say hello to the artist in you" · callout WHEEL BURST cho CẢ iPad 13" và iPhone 6.9".

Vòng sửa r1 (giám khảo): (1) viền mực tím mảnh quanh nhãn dán công cụ để bút ngòi không chìm vào UI trắng; (2) con lăn hoa thụt xuống dưới vành
bánh xe để phần lông xám không lòi ra; (3) iPad bớt chấm/sparkle lẻ + bánh xe nghiêng -10 độ; (4) iPhone dịch máy sang trái 40px,
bó công cụ 4 -> 3 xoè rộng, xô sơn 1,0x nâng 40px, giọt màu to 1,4x chuyển ra vùng trống, chữ phụ +13%, bỏ sparkle lẻ trái.
Ghi ra set4/<dev>/1_hello-artist_r.png (giữ nguyên bản cũ).
Chỉnh thêm sau khi đo engine: iPad giảm độ đậm quầng hồng nền (.62 -> .46) để nền violet lại là mảng trội (>= 45%); iPhone máy 1008 -> 982 (x -56, y 745)
để hành lang phải rộng hơn và violet trội (47%).


Một ý tưởng, hai bố cục dựng riêng:
  - iPad  : máy bezel to bên trái, bánh xe bung khỏi góc phải-dưới, bó công cụ xoè quạt phía trên-phải, xô sơn tím nghiêng rót.
  - iPhone: máy to sát mép trái, bánh xe tràn đáy ảnh, bó công cụ dựng thẳng sát mép phải (hành lang hẹp), xô sơn nghiêng ở trên.
Thành phần lẻ xuất từ Figma (ui_el/cut/*): bánh xe 9 mảnh (wheel_mobile, 1,0-1,016x), bút ngòi, cọ hạt, cọ mềm, con lăn hoa, xô sơn tím (<= 1,12x).
Các PNG tách nền bị khoá mất phần màu giấy #F2EFF3 nên mỗi món được đặt lên nền giấy đúng silhouette + viền trắng kiểu nhãn dán.

Chạy:  PYTHONIOENCODING=utf-8 python build_s4_1r.py [ipad|iphone]   ->  set4/<dev>/1_hello-artist_r.png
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
NAME = "1_hello-artist_r"
PAPER = (242, 239, 243)       # #F2EFF3 — nền giấy gốc của thanh công cụ
RIM = (255, 255, 255)
INK = (74, 36, 150)           # viền mực tím mảnh ngoài viền trắng nhãn dán (tách khỏi UI trắng)


# ───────────────────────── asset: silhouette + viền nhãn dán ─────────────────────────
def _compose(rgba, mask, rim_w, paper=True, smooth=3.5, outline=0, ol_op=0.72):
    m = ndi.gaussian_filter(mask.astype(float), smooth) > 0.5
    d = ndi.distance_transform_edt(~m)
    rim_a = np.clip(rim_w + 0.5 - d, 0, 1)
    body_a = ndi.gaussian_filter(m.astype(float), 0.8)
    base = np.zeros(rgba.shape[:2] + (4,), float)
    base[:, :, :3] = RIM
    base[:, :, 3] = rim_a * 255
    if paper:
        a0 = body_a[:, :, None]
        base[:, :, :3] = base[:, :, :3] * (1 - a0) + np.array(PAPER, float) * a0
        base[:, :, 3] = np.maximum(base[:, :, 3], body_a * 255)
    sa = rgba[:, :, 3:4] / 255.0 * body_a[:, :, None]
    out_rgb = base[:, :, :3] * (1 - sa) + rgba[:, :, :3] * sa
    out_a = np.clip(base[:, :, 3:4] / 255 + sa * (1 - base[:, :, 3:4] / 255), 0, 1) * 255
    if outline:
        ol_a = np.clip(rim_w + outline + 0.5 - d, 0, 1)[:, :, None] * ol_op
        ao = out_a / 255
        a = ao + ol_a * (1 - ao)
        out_rgb = (out_rgb * ao + np.array(INK, float) * ol_a * (1 - ao)) / np.maximum(a, 1e-6)
        out_a = a * 255
    return np.dstack([out_rgb, out_a]).clip(0, 255).astype(np.uint8)


def die_cut(src, name, rim_w=12, outline=0):
    im = Image.open(HERE / src).convert("RGBA")
    arr = np.array(im).astype(float)
    mask = arr[:, :, 3] > 128
    ys, xs = np.where(mask)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    pad = rim_w + 8 + outline
    arr = np.pad(arr[y0:y1, x0:x1], ((pad, pad), (pad, pad), (0, 0)))
    mask = np.pad(mask[y0:y1, x0:x1], pad)
    for y in range(mask.shape[0]):
        xx = np.where(mask[y])[0]
        if len(xx):
            mask[y, xx.min():xx.max() + 1] = True
    out = _compose(arr, mask, rim_w, outline=outline)
    Image.fromarray(out, "RGBA").save(ASSETS / f"{name}.png")
    return f"callout_assets/{name}.png", out.shape[1], out.shape[0]


def wheel_asset(name="s41_wheel", rim_w=14, ext=130):
    """bánh xe thật + lót trắng phần lõi + kéo dài xuống dưới để mép đáy không lộ khi nghiêng"""
    src = np.array(Image.open(HERE / "ui_el/cut/wheel_mobile.png").convert("RGBA")).astype(float)
    h, w = src.shape[:2]
    H = h + ext
    pad = rim_w + 8
    big = np.zeros((H, w, 4), float)
    big[:h] = src
    big[h:] = src[h - 1:h]
    cx, cy = w / 2, h - 1
    yy, xx = np.mgrid[0:H, 0:w]
    core = ((xx - cx) ** 2 + (yy - cy) ** 2 <= 392 ** 2) | ((yy >= cy) & (np.abs(xx - cx) <= 392))
    white = np.zeros_like(big)
    white[core] = (251, 250, 253, 255)
    sa = big[:, :, 3:4] / 255
    comp = white[:, :, :3] * (1 - sa) + big[:, :, :3] * sa
    comp_a = np.clip(white[:, :, 3:4] / 255 + sa * (1 - white[:, :, 3:4] / 255), 0, 1) * 255
    full = np.pad(np.dstack([comp, comp_a]), ((pad, pad), (pad, pad), (0, 0)))
    mask = full[:, :, 3] > 128
    out = _compose(full, mask, rim_w, paper=False, smooth=1.2)
    Image.fromarray(out, "RGBA").save(ASSETS / f"{name}.png")
    return f"callout_assets/{name}.png", out.shape[1], out.shape[0], (cx + pad, cy + pad)


# ───────────────────────── vệt cọ sơn khô hồng -> violet ─────────────────────────
def build_swipe(name, PW, PH, P, w0, w1, seed=11, tone_split=0.42):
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
    pink, vio = np.array([240, 132, 164], float), np.array([186, 104, 238], float)

    acc = np.zeros((PH, PW, 4), float)
    wmap = np.zeros((PH, PW), float)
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
        col = pink[None, :] * (1 - u) + vio[None, :] * u
        col = np.clip(col * (1 + tone[j]) + tone[j] * 40, 0, 255)
        xi = np.clip(np.round(pos[:, 0]).astype(int), 0, PW - 2)
        yi = np.clip(np.round(pos[:, 1]).astype(int), 0, PH - 2)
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


SHADOW = "0 24px 32px rgba(28,4,66,.42)) drop-shadow(0 0 9px rgba(28,4,66,.34)"


def tool(info, tip_x, tip_y, theta, z, scale=1.12):
    """(tip_x, tip_y) = điểm giữa-cạnh-trên của ảnh; theta = độ nghiêng (dương = ngả phải) quanh tâm ảnh."""
    path, w, h = info
    dw, dh = w * scale, h * scale
    th = math.radians(theta)
    dx, dy = math.sin(th), -math.cos(th)
    cx, cy = tip_x - dx * dh / 2, tip_y - dy * dh / 2
    return (f'<img src="{path}" style="position:absolute;left:{cx - dw / 2:.1f}px;top:{cy - dh / 2:.1f}px;width:{dw:.1f}px;height:{dh:.1f}px;'
            f'transform:rotate({theta}deg);z-index:{z};filter:drop-shadow({SHADOW})">')


# ───────────────────────── cấu hình từng khổ ─────────────────────────
ART = ("art/1260100001_line.png", "art/1260100001__vivid.png")   # 22/10: tiên rừng + xe đẩy + sóc (chi tiết hơn capybara)

CFG = {
    "ipad": dict(
        W=2064, H=2752,
        phone=("ipad", "ui/brush_V.png", 120, 800, 1340, 0),
        wheel_w=1300, wrot=-10, pivot=(1215, 2810),
        # polar: (tên, góc quạt quanh PIVOT, R tới đỉnh, z) — nghiêng = góc quạt. Bó dịch ~+60px sang phải; con lăn hoa thụt vào dưới vành bánh xe.
        tools=[("pen", 6, 1040, 1.12, 46), ("grain", 18, 1170, 1.12, 47), ("soft", 30, 1110, 1.12, 48), ("roller", 42, 975, 1.12, 49)],
        tool_polar=True,
        bucket=(1745, 1070, 16, 1.10),
        swipe=([[760, 2800], [1500, 2780], [1300, 1950], [2160, 1180]], 360, 140),
        fly=-49,
        drops=[(1990, 1560, 32, "#F59F84", 0), (1500, 1330, 26, "#9EC582", -8), (1985, 960, 30, "#F3A8AD", 8), (1930, 1230, 22, "#FFE5E4", 4)],
        sparks=[(1620, 860, 112, "#fff", 8, 1), (1930, 760, 60, "#fff", 0, .9), (70, 2000, 62, "#fff", 0, .9)],
        dots=[(60, 1400, 26, "#F084A4")],
        glows=[(500, 1650, 2000, 1500, "rgba(240,132,164,.78)", .46), (1150, 2150, 1100, 900, "rgba(255,160,200,.55)", .5)],
        sub_css="",
    ),
    "iphone": dict(
        W=1290, H=2796,
        phone=("iphone", "ui_s2/m_color_default.png", -56, 745, 982, 0),
        # 25/10/2026 (Leader): máy iPhone sát lề trái → bản Apple thu 982→940 và dịch vào, thân máy cách lề trái 44px (mép phải ~956, tool giữ nguyên).
        # Không thu nhỏ hơn 940: máy nhỏ hơn làm lộ bánh xe UI của màn hình ở mép trái bánh xe callout.
        phone_apple=("iphone", "ui_s2/m_color_default.png", 30.8, 745.8, 940, 0),
        wheel_w=1472, wrot=-8, pivot=(752, 2905),
        # (tên, đỉnh x, nghiêng, Rb = bán kính từ tâm bánh xe tới đáy công cụ, z) — đỉnh y tự giải để đáy chui dưới vành bánh xe
        tools=[("pen", 884, -2, 735, 1.12, 46), ("soft", 1100, 8, 620, 1.12, 47), ("roller", 1175, 22, 480, 1.0, 48)],
        tool_polar=False,
        bucket=(1125, 860, 14, 1.0),
        swipe=([[560, 2900], [1260, 2900], [980, 1900], [1340, 620]], 270, 120),
        fly=-60,
        drops=[(1040, 1470, 26, "#9EC582", -8), (1236, 1400, 29, "#F59F84", 0), (1120, 1565, 24, "#FFE5E4", 8)],
        sparks=[(1190, 760, 74, "#fff", 0, .95), (1242, 1625, 56, "#FFE5E4", 0, .9)],
        dots=[(1250, 1560, 15, "#F084A4")],
        glows=[(-100, 1500, 1500, 1400, "rgba(240,132,164,.72)", .6), (500, 2100, 1000, 800, "rgba(255,160,200,.55)", .5)],
        sub_css=".sub{font-size:68px}",
    ),
}


def solve_tip_y(info, tip_x, theta, Rb, pivot, scale=1.12):
    """đỉnh y sao cho tâm đáy công cụ nằm trên đường tròn bán kính Rb quanh tâm bánh xe (đáy chui dưới vành)"""
    _, _, h = info
    L = h * scale
    th = math.radians(theta)
    px, py = pivot
    bx = tip_x - math.sin(th) * L
    by = py - math.sqrt(Rb ** 2 - (bx - px) ** 2)
    return by - math.cos(th) * L


def build(dev):
    c = CFG[dev]
    PW, PH = c["W"], c["H"]
    cp = kit.copy(1)

    assets = {
        "pen": die_cut("ui_el/cut/brush_autograph_selected.png", "s41_r_t_pen", outline=3),
        "grain": die_cut("ui_el/cut/brush_grain_selected.png", "s41_r_t_grain", outline=3),
        "soft": die_cut("ui_el/cut/brush_soft_selected.png", "s41_r_t_soft", outline=3),
        "roller": die_cut("ui_el/cut/brush_texture_selected.png", "s41_r_t_roller", outline=3),
        "bucket": die_cut("ui_el/cut/bucket_selected.png", "s41_t_bucket"),
    }
    wheel_path, aw, ah, (pcx, pcy) = wheel_asset("s41_r_wheel")
    sp, w0, w1 = c["swipe"]
    swipe_path = build_swipe(f"s41_r_swipe_{dev}", PW, PH, sp, w0, w1)

    px, py = c["pivot"]
    SW = c["wheel_w"] / 1280
    wl, wt = px - pcx * SW, py - pcy * SW
    wheel = (f'<img src="{wheel_path}" style="position:absolute;left:{wl:.1f}px;top:{wt:.1f}px;width:{aw * SW:.1f}px;height:{ah * SW:.1f}px;'
             f'transform-origin:{pcx * SW:.1f}px {pcy * SW:.1f}px;transform:rotate({c["wrot"]}deg);z-index:52;'
             f'filter:drop-shadow(0 46px 56px rgba(30,5,70,.55)) drop-shadow(0 12px 22px rgba(30,5,70,.35)) drop-shadow(0 -2px 12px rgba(30,5,70,.42))">')

    tools = ""
    if c["tool_polar"]:
        for (nm, a, R, sc, z) in c["tools"]:
            t = math.radians(a)
            tools += tool(assets[nm], px + R * math.sin(t), py - R * math.cos(t), a, z, scale=sc)
    else:
        for (nm, tx, rot, Rb, sc, z) in c["tools"]:
            ty = solve_tip_y(assets[nm], tx, rot, Rb, (px, py), scale=sc)
            tools += tool(assets[nm], tx, ty, rot, z, scale=sc)
    bx, by, brot, bsc = c["bucket"]
    tools += tool(assets["bucket"], bx, by, brot, 50, scale=bsc)

    kind, ui, x, y, w, rot = c["phone"]
    if dev == "iphone" and not kit.SHOWCASE_WIDEN and "phone_apple" in c:   # bản App Store (không nới trang); bản Android nới trang giữ nguyên vị trí cũ
        kind, ui, x, y, w, rot = c["phone_apple"]
    phone = kit.device(kind, ui, x, y, w, rot=rot, art=ART, reveal=True)

    swipe = f'<img src="{swipe_path}" style="position:absolute;left:0;top:0;width:{PW}px;height:{PH}px;z-index:6;opacity:.93">'
    drops = "".join(droplet(a, b, r, col, c["fly"] + da) for (a, b, r, col, da) in c["drops"])
    sparks = "".join(kit.sparkle(a, b, s_, col, r, o) for (a, b, s_, col, r, o) in c["sparks"])
    dots = "".join(kit.dot(a, b, r, col) for (a, b, r, col) in c["dots"])
    glows = "".join(kit.glow(*g) for g in c["glows"])
    extra = f"<style>{c['sub_css']}</style>" if c["sub_css"] else ""

    body = phone + swipe + tools + wheel + drops + sparks + dots + extra
    out = kit.page(NAME, dev, cp["bg"], glows, body, cp["title"], cp["sub"])
    im = Image.open(out)
    if im.mode != "RGB":
        im.convert("RGB").save(out)
    print("size", Image.open(out).size, Image.open(out).mode)
    return out


if __name__ == "__main__":
    devs = sys.argv[1:] or ["ipad", "iphone"]
    for d in devs:
        build(d)
