#!/usr/bin/env python3
"""Background Giáng sinh 2D nét cao + chiều sâu bằng lớp/đổ bóng/sương/mờ xa-gần (KHÔNG 3D). Giữa khung để trống.
Tone: night (indigo, theo ảnh inspo #3) · classic (xanh thông–đỏ–vàng).  Ra: out2d/xmas_bg2d_<tone>_<port|land>.png
Chạy: PYTHONIOENCODING=utf-8 python bg2d_build.py [night|classic] [port|land]"""
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from PIL import Image  # noqa: E402

from bg_build import PAL, foliage, lights, sparkle  # noqa: E402

OUT = HERE / "out2d"
OUT.mkdir(exist_ok=True)
_S = {}


def sz(p):
    if p not in _S:
        _S[p] = Image.open(HERE / p).size
    return _S[p]


def img(src, cx, by, w, rot=0, z=10, flt="", op=1, flip=False, anchor="b"):
    iw, ih = sz(src)
    h = w * ih / iw
    top = by - h if anchor == "b" else by - h / 2
    tr = f"rotate({rot}deg)" + (" scaleX(-1)" if flip else "")
    return (f'<img src="{src}" style="position:absolute;left:{cx - w / 2:.0f}px;top:{top:.0f}px;width:{w:.0f}px;height:{h:.0f}px;transform:{tr};transform-origin:50% 100%;z-index:{z};opacity:{op};'
            f'filter:{flt}">')


def ell(cx, cy, rx, ry, col, op, blur, z, rot=0):
    return (f'<div style="position:absolute;left:{cx - rx:.0f}px;top:{cy - ry:.0f}px;width:{2 * rx:.0f}px;height:{2 * ry:.0f}px;border-radius:50%;background:{col};opacity:{op};'
            f'filter:blur({blur}px);transform:rotate({rot}deg);z-index:{z}"></div>')


def glow(cx, cy, r, col, op, z):
    return f'<div style="position:absolute;left:{cx - r:.0f}px;top:{cy - r:.0f}px;width:{2 * r:.0f}px;height:{2 * r:.0f}px;border-radius:50%;background:radial-gradient(closest-side,{col},rgba(0,0,0,0));opacity:{op};z-index:{z}"></div>'


def svg_layer(W, H, inner, z, defs=""):
    return (f'<svg style="position:absolute;left:0;top:0;z-index:{z};pointer-events:none" width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><filter id="bl" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="9"/></filter><filter id="b4"><feGaussianBlur stdDeviation="4"/></filter>'
            f'<filter id="b14"><feGaussianBlur stdDeviation="14"/></filter><filter id="b30" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter>{defs}</defs>{inner}</svg>')


TONE = {
    "night": dict(hue="hue-rotate(22deg) saturate(.92)", haze="rgba(70,56,170,", glowc="rgba(255,160,210,.5)", glow2="rgba(120,230,255,.35)", mid="brightness(.62) saturate(.8)", sh="#0d0830"),
    "classic": dict(hue="saturate(1.05)", haze="rgba(18,96,64,", glowc="rgba(255,196,110,.45)", glow2="rgba(255,120,90,.3)", mid="brightness(.6) saturate(.8)", sh="#021a10"),
}


def build(tone, mode, lights_on=True, extra="", tag=""):
    P = PAL[tone]
    T = TONE[tone]
    PORT = mode == "port"
    W, H = (1080, 1920) if PORT else (1920, 1080)
    r = random.Random(21)
    c0, c1, c2 = P["sky"]
    L = []
    # ── L0 trời + quầng sáng + sao
    L.append(f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,{c0} 0%,{c1} 52%,{c2} 100%);z-index:0"></div>')
    L.append(glow(W * .5, H * .46, max(W, H) * .62, P["glow"], .45, 1))
    mx, my, mr = (W * .76, H * .22, 70) if PORT else (W * .13, H * .2, 62)
    L.append(glow(mx, my, mr * 4.2, "rgba(220,226,255,.55)" if tone == "night" else "rgba(255,240,200,.5)", .8, 2))
    L.append(f'<div style="position:absolute;left:{mx - mr}px;top:{my - mr}px;width:{2 * mr}px;height:{2 * mr}px;border-radius:50%;background:radial-gradient(circle at 36% 34%,#fffbe8,#f4e7b8 70%,#e2cf98);box-shadow:0 0 60px 20px rgba(255,244,200,.45);z-index:3"></div>')
    stars = ""
    for i in range(int(W * H / 15000)):
        x, y = r.uniform(0, W), r.uniform(0, H * .62)
        if r.random() < .22:
            stars += sparkle(round(x), round(y), r.choice([8, 12, 17]), P["star"], r.uniform(.5, .95))
        else:
            stars += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice([1.5, 2, 3, 4])}" fill="{P["dot"]}" opacity="{r.uniform(.35, .85):.2f}"/>'
    L.append(svg_layer(W, H, stars, 3))
    # ── tia sáng nhẹ từ trăng
    L.append(f'<div style="position:absolute;left:{mx - W}px;top:{my - W}px;width:{2 * W}px;height:{2 * W}px;z-index:4;opacity:.07;background:repeating-conic-gradient(from 100deg at 50% 50%,rgba(255,255,255,.9) 0deg 2.5deg,rgba(255,255,255,0) 2.5deg 13deg);'
             f'-webkit-mask-image:radial-gradient(closest-side,#000 0%,transparent 70%);mask-image:radial-gradient(closest-side,#000 0%,transparent 70%)"></div>')
    gy = H * (.76 if PORT else .74)     # đường chân trời tuyết
    # ── L1 rừng xa (nhạt, mờ, sương)
    far_by = gy + 26
    nfar = 2 if PORT else 3
    for i in range(nfar):
        wfar = (W * 1.15) if PORT else (W * .7)
        L.append(img(f"assets/pines_{tone}.png", (W * .5 if PORT else W * (.18 + i * .33)), far_by, wfar, z=5, flt="blur(2.5px)", op=.55))
    L.append(f'<div style="position:absolute;left:0;top:{gy - H * .22:.0f}px;width:{W}px;height:{H * .3:.0f}px;z-index:6;background:linear-gradient(180deg,{T["haze"]}0),{T["haze"]}.45) 70%,{T["haze"]}.0))"></div>')
    # ── L2 cây giữa (nhạt hơn, mờ nhẹ, trong sương)
    mids = ([(.20, 700, 1480), (.82, 660, 1500)] if PORT else [(.24, 620, 800), (.34, 520, 790), (.66, 540, 790), (.77, 640, 805)])
    for fx, h, by in mids:
        w = h * 1129 / 1781
        L.append(img("assets/tree_gifts.png", W * fx, by, w, z=8, flt=f"{T['mid']} {T['hue']} blur(2.2px)", op=.95))
    L.append(f'<div style="position:absolute;left:0;top:{gy - H * .18:.0f}px;width:{W}px;height:{H * .26:.0f}px;z-index:9;background:linear-gradient(180deg,{T["haze"]}0),{T["haze"]}.38) 75%,{T["haze"]}.0))"></div>')
    # ── L3 đồi tuyết + bóng đổ + vũng sáng
    hills = (f'<path d="M0 {gy - 40:.0f} Q{W * .28:.0f} {gy - 96:.0f} {W * .52:.0f} {gy - 36:.0f} T{W} {gy - 60:.0f} L{W} {H} L0 {H}Z" fill="{P["ground_shadow"]}"/>'
             f'<defs><linearGradient id="sn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{P["ground"][0]}"/><stop offset=".55" stop-color="{P["ground"][1]}"/><stop offset="1" stop-color="{P["ground_shadow"]}"/></linearGradient></defs>'
             f'<path d="M0 {gy + 20:.0f} Q{W * .3:.0f} {gy - 36:.0f} {W * .56:.0f} {gy + 6:.0f} T{W} {gy - 8:.0f} L{W} {H} L0 {H}Z" fill="url(#sn)"/>'
             f'<path d="M0 {gy + 20:.0f} Q{W * .3:.0f} {gy - 36:.0f} {W * .56:.0f} {gy + 6:.0f} T{W} {gy - 8:.0f}" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="3"/>')
    L.append(svg_layer(W, H, hills, 10))
    ftl = (PORT and (90, 640)) or (270, 700)     # (cx, w)
    ftr = (PORT and (1000, 700)) or (1690, 760)
    base = gy + (210 if PORT else 205)
    # bóng đổ dài lên tuyết (từ trăng) + bóng tiếp xúc
    sh = ""
    for cx, w in (ftl, ftr):
        sh += f'<ellipse cx="{cx + (60 if cx < W / 2 else -60)}" cy="{base - 8}" rx="{w * .5}" ry="{w * .06}" fill="{T["sh"]}" opacity=".55" filter="url(#b14)"/>'
        sh += f'<path d="M{cx} {base - 14} L{cx + (w * .95 if cx < W / 2 else -w * .95):.0f} {base + 40} L{cx + (w * .75 if cx < W / 2 else -w * .75):.0f} {base + 90} Z" fill="{T["sh"]}" opacity=".35" filter="url(#b14)"/>'
    L.append(svg_layer(W, H, sh, 11))
    L.append(glow(ftl[0] + 120, base - 30, 360 if PORT else 420, T["glowc"], .55, 12))
    L.append(glow(ftr[0] - 120, base - 30, 380 if PORT else 440, T["glow2"], .5, 12))
    # ── L4 cây tiền cảnh (nét nhất) + rim light
    for (cx, w), flip in ((ftl, False), (ftr, True)):
        L.append(img("assets/tree_gifts.png", cx, base, w, z=20, flt=f"{T['hue']} drop-shadow(0 30px 40px rgba(5,2,30,.55))", flip=flip))
    # ── L5 quà (nét) + quà tiền cảnh mờ nhẹ (DOF)
    if PORT:
        g = [("assets/gifts.png", 250, H - 96, 600, -3, 22, ""), ("assets/group7472.png", 840, H - 70, 520, 2, 22, ""), ("assets/group7472.png", 110, H + 30, 640, -4, 30, "blur(3.5px)"), ("assets/gifts.png", 1000, H + 60, 600, 3, 30, "blur(4px)")]
    else:
        g = [("assets/gifts.png", 330, H - 40, 520, -3, 22, ""), ("assets/group7472.png", 1560, H - 24, 470, 2, 22, ""), ("assets/group7472.png", 40, H + 40, 560, -4, 30, "blur(3.5px)"), ("assets/gifts.png", 1900, H + 50, 520, 3, 30, "blur(4px)")]
    gsh = ""
    for src, cx, by, w, rot, z, f in g:
        if not f:
            gsh += f'<ellipse cx="{cx}" cy="{by - 4}" rx="{w * .5}" ry="{w * .05}" fill="{T["sh"]}" opacity=".6" filter="url(#b14)"/>'
    L.append(svg_layer(W, H, gsh, 21))
    for src, cx, by, w, rot, z, f in g:
        L.append(img(src, cx, by, w, rot=rot, z=z, flt=(f + " " if f else "") + "drop-shadow(0 14px 18px rgba(5,2,30,.5))"))
    # ── L6 lá khung trên (mờ nhẹ) + dây đèn + bokeh
    L.append(svg_layer(W, H, f'<g filter="url(#b4)">{foliage(W, H, P, 11)}</g>', 40))
    rows = [(64, 36, 4, 22), (200, 44, 5, -20)] if PORT else [(58, 34, 6, 14), (178, 40, 7, -12)]
    if lights_on:
        L.append(svg_layer(W, H, lights(W, H, P, 5, rows), 41))
    bk = ""
    for i in range(26 if PORT else 34):
        x, y = r.uniform(0, W), r.choice([r.uniform(H * .02, H * .3), r.uniform(H * .6, H * .98)])
        rr_ = r.choice([16, 26, 40, 58, 80])
        col = r.choice(P["bulbs"])
        bk += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr_}" fill="{col}" opacity="{r.uniform(.10, .26):.2f}" filter="url(#b4)"/>'
    L.append(svg_layer(W, H, bk, 42))
    # ── L7 tuyết rơi: 3 lớp (xa nhỏ nét / giữa / gần to mờ)
    sn = ""
    for i in range(int(W * H / 5200)):
        x, y = r.uniform(0, W), r.uniform(0, H)
        k = r.random()
        if k < .62:
            sn += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice([1.5, 2, 2.6])}" fill="#fff" opacity="{r.uniform(.4, .85):.2f}"/>'
        elif k < .92:
            sn += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice([4, 5, 6.5])}" fill="#fff" opacity="{r.uniform(.45, .9):.2f}"/>'
        else:
            sn += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice([12, 16, 22])}" fill="#fff" opacity="{r.uniform(.25, .5):.2f}" filter="url(#b4)"/>'
    L.append(svg_layer(W, H, sn, 43))
    L.append(extra)
    L.append(f'<div style="position:absolute;inset:0;z-index:50;background:radial-gradient(ellipse at 50% 46%,rgba(0,0,0,0) 55%,rgba(8,4,34,.55) 100%)"></div>')
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;background:#000}}</style></head><body>'
            + "".join(L) + "</body></html>")
    f = HERE / f"bg2d{tag}_{tone}_{mode}.htm"
    f.write_text(html, encoding="utf-8")
    return f, W, H


def main():
    from playwright.sync_api import sync_playwright
    tones = [a for a in sys.argv[1:] if a in TONE] or list(TONE)
    modes = [a for a in sys.argv[1:] if a in ("port", "land")] or ["port", "land"]
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for t in tones:
            for m in modes:
                f, W, H = build(t, m)
                pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
                pg.goto("file:///" + f.as_posix())
                pg.wait_for_timeout(1500)
                o = OUT / f"xmas_bg2d_{t}_{m}.png"
                pg.screenshot(path=str(o))
                pg.close()
                print(o.name, W, H)
        b.close()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
