#!/usr/bin/env python3
"""BACKGROUND v2 — CHỈ dùng element lấy từ Figma (trang ❖ Christmas 2026): cây thông + quà, vòng nguyệt quế, cặp chuông, bóng thông, dây đèn, hộp quà, quả cầu tuyết, cỏ.
Bố cục theo ô, không random: A đèn dây trên đỉnh + đồ treo đối xứng · B trăng · C trống (tiêu đề + hero) · D cột trái cây thông · E cột phải quả cầu tuyết + quà · F hàng quà dưới đáy.
Chạy: PYTHONIOENCODING=utf-8 python xmas_bg2.py → bg/xmas_bg2_<dev>.png (+ _guide.jpg)"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from PIL import Image, ImageDraw  # noqa: E402

import kit  # noqa: E402
from xmas2_lib import SKY, aurora, moon, hills  # noqa: E402
from xmas_bg import star_lattice, lattice_snow, pine_row  # noqa: E402

FIG = "fig_xmas/cut"
OUT = HERE / "bg"
DEV = {"ipad": (2064, 2752), "iphone": (1290, 2796)}
_SZ = {}


def size(n):
    if n not in _SZ:
        _SZ[n] = Image.open(HERE / FIG / f"{n}.png").size
    return _SZ[n]


def F(n, cx, cy, w, rot=0, z=20, flip=False, shadow="0 22px 30px rgba(20,4,70,.38)", op=1, anchor="c"):
    """Đặt element Figma theo TÂM (anchor c) hoặc theo ĐÁY-giữa (anchor b)."""
    iw, ih = size(n)
    h = w * ih / iw
    top = cy - h / 2 if anchor == "c" else cy - h
    tr = f"rotate({rot}deg)" + (" scaleX(-1)" if flip else "")
    return (f'<img src="{FIG}/{n}.png" style="position:absolute;left:{cx - w / 2:.1f}px;top:{top:.1f}px;width:{w:.1f}px;height:{h:.1f}px;transform:{tr};transform-origin:50% {"50%" if anchor == "c" else "100%"};'
            f'z-index:{z};opacity:{op};filter:drop-shadow({shadow})">')


def hang(n, x, drop_y, w, rot=0, z=38, dy=.45):
    """Treo từ mép trên bằng dây mảnh; (x, drop_y) = tâm vật."""
    iw, ih = size(n)
    h = w * ih / iw
    return (f'<div style="position:absolute;left:{x - 2}px;top:0;width:4px;height:{max(0, drop_y - h * dy):.0f}px;background:rgba(255,255,255,.78);z-index:{z - 1}"></div>' + F(n, x, drop_y, w, rot=rot, z=z))


THEMES = {
    "rgy": dict(  # Đỏ - Xanh - Vàng (Christmas cổ điển): trời xanh thông đậm, đồi sau đỏ, thông xa xanh đen, vàng ở trăng/sao/quầng sáng
        sky=("#08291F", "#0E4533", "#1A6B4B"),
        hill_back=("#DE3A45", "#8E1224"), hill_front="xel/snow_hill_front_warm.png",
        pine=("#06231A", "#F6EAD0"),
        aurora=("255,214,130", "140,240,190"), fig="fig_xmas/cut_rgy",
        star_alt="#FFD98A", shadow="4,26,18", spark="30,70,40",
    ),
}

LAYOUT = {
    "ipad": dict(
        sky="night", moon=(1760, 640, 100), y_back=1940, y_front=2440,
        far=dict(base=1960, n=11, hmin=230, hmax=330),
        top_lights=[("lights_swag", 250, 190, 520, 0, 0), ("lights_swag", 1814, 190, 520, 0, 1)],
        side_lights=[],
        hangs=[("bauble_c", 120, 470, 180, 8), ("bells", 285, 400, 170, 0), ("bells", 1779, 400, 170, 0), ("bauble_a", 1944, 470, 180, -8)],
        left=[("tree_gifts", 250, 2640, 760, 0, 30, "b")],
        right=[("snowglobe", 1760, 2330, 560, 0, 31, "c"), ("group7472", 1500, 2640, 440, 0, 32, "b")],
        bottom=[("gifts", 770, 2700, 560, 0, 33, "b")],
        grass=(1032, 2752, 2300),
    ),
    "iphone": dict(
        sky="night", moon=(1070, 790, 70), y_back=2080, y_front=2560,
        far=dict(base=2100, n=7, hmin=260, hmax=360),
        top_lights=[("lights_swag", 170, 170, 340, 0, 0), ("lights_swag", 1120, 170, 340, 0, 1)],
        side_lights=[],
        hangs=[("bauble_c", 65, 430, 110, 8), ("bells", 170, 380, 100, 0), ("bells", 1120, 380, 100, 0), ("bauble_a", 1225, 430, 110, -8)],
        left=[("tree_gifts", 160, 2660, 500, 0, 30, "b")],
        right=[("snowglobe", 1090, 2420, 360, 0, 31, "c"), ("group7472", 930, 2700, 290, 0, 32, "b")],
        bottom=[("gifts", 540, 2730, 400, 0, 33, "b")],
        grass=(645, 2796, 1500),
    ),
}


def tint_pines():
    """pines_sil (đen) → tím đêm đậm có viền sáng nhẹ ở đỉnh."""
    p = HERE / FIG / "pines_sil_violet.png"
    im = Image.open(HERE / FIG / "pines_sil.png").convert("RGBA")
    a = im.split()[3]
    col = Image.new("RGBA", im.size, (43, 26, 110, 255))
    col.putalpha(a)
    col.save(p)
    _SZ["pines_sil_violet"] = im.size


def build(dev, variant=None, theme=None):
    W, H = DEV[dev]
    L = LAYOUT[dev]
    T = THEMES.get(theme)
    global FIG
    FIG = T["fig"] if T else "fig_xmas/cut"
    c0, c1, c2 = T["sky"] if T else SKY[L["sky"]]
    parts = [f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,{c0} 0%,{c1} 44%,{c2} 100%)"></div>', aurora(W, H)]
    if T:
        parts[-1] = parts[-1].replace("255,140,200,.30", T["aurora"][0] + ",.16").replace("120,230,220,.20", T["aurora"][1] + ",.12").replace("255,140,200", T["aurora"][0]).replace("120,230,220", T["aurora"][1])
    stars = dict(dx=206 if dev == "ipad" else 166, dy=168 if dev == "ipad" else 170, y0=250, y1=1300 if dev == "iphone" else 1180, skip=(0.22, 0.78, 250, 900 if dev == "iphone" else 820))
    parts.append(star_lattice(W, stars, L["moon"]).replace("#DDE6FF", T["star_alt"]) if T else star_lattice(W, stars, L["moon"]))
    parts.append(moon(*L["moon"]))
    f = L["far"]
    if variant not in ("nopine", "nopine_nogift"):
        parts.append(pine_row(W, f["base"], f["n"], f["hmin"], f["hmax"], z=3, **(dict(color=T["pine"][0], cap=T["pine"][1]) if T else {})))
    hl = hills(W, H, L["y_back"], L["y_front"])
    if T:
        hl = hl.replace('fill="url(#hb)"/>', 'fill="url(#hb)" stroke="#FFF4E0" stroke-width="18" stroke-linejoin="round"/>').replace("#C9B4F5", T["hill_back"][0]).replace("#8E72D8", T["hill_back"][1]).replace("xel/snow_hill_front.png", T["hill_front"])
    if T:
        import re
        hl = re.sub(r" L(\d+),(\d+) L0,(\d+)Z", lambda m: f" L{W + 40},{L['y_back'] + 20} L{W + 40},{H + 40} L-40,{H + 40} L-40,{L['y_back'] + 60}Z", hl, count=1)
    parts.append(hl)
    # A — dây đèn trên đỉnh (Figma) + dây đèn hai bên + đồ treo đối xứng
    for (n, cx, cy, w, rot, fl) in L["top_lights"] + L["side_lights"]:
        parts.append(F(n, cx, cy, w, rot=rot, z=36, flip=bool(fl), shadow="0 6px 10px rgba(20,4,70,.3)"))
    for (n, x, y, w, rot) in L["hangs"]:
        parts.append(hang(n, x, y, w, rot=rot))
    # D/E/F — tiền cảnh theo ô
    for (n, x, y, w, rot, z, anc) in L["left"] + L["right"] + L["bottom"]:
        if variant in ("clean", "clean6") and n in ("tree_gifts", "snowglobe"):
            continue
        if variant in ("single", "nopine_nogift") and n in ("gifts", "group7472"):
            continue
        if variant == "bare" and n in ("tree_gifts", "snowglobe", "gifts", "group7472"):
            continue
        if variant == "noglobe" and n == "snowglobe":
            continue
        if variant == "clean6" and dev == "iphone":
            if n == "gifts":
                x, y, w = 370, 2745, 660
            elif n == "group7472":
                x, y, w = 960, 2745, 480
        parts.append(F(n, x, y, w, rot=rot, z=z, anchor=anc))
    if variant == "noglobe":
        parts.append(F("gifts", 330 if dev == "ipad" else 215, 2735 if dev == "ipad" else 2750, 340 if dev == "ipad" else 250, z=34, anchor="b"))
    gx, gy, gw = L["grass"]
    parts.append(F("grass", gx, gy + 6, gw, z=45, anchor="b", shadow="0 0 0 rgba(0,0,0,0)"))
    parts.append(lattice_snow(W, H, 170, H - 120, 206 if dev == "ipad" else 170, 150, zone=(W * .16, 150, W * .84, 820 if dev == "ipad" else 740)))
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;position:relative}}'
            f'.grain{{position:absolute;inset:0;mix-blend-mode:soft-light;opacity:.4;pointer-events:none;z-index:60}}.spark{{position:absolute;filter:drop-shadow(0 4px 10px rgba(52,16,104,.3))}}</style></head><body>' + "".join(parts) + kit.NOISE + '</body></html>')
    if T:
        html = html.replace("20,4,70", T["shadow"]).replace("52,16,104", T["spark"])
    f_html = HERE / f"bg2_{dev}{variant or ''}{'_' + theme if T else ''}.htm"
    f_html.write_text(html, encoding="utf-8")
    out = OUT / ("xmas_bg2_" + dev + (f"_{variant}" if variant else "") + (f"_{theme}" if T else "") + ".png")
    r = subprocess.run([sys.executable, str(kit.REPO / "scripts" / "render_html.py"), "--html", str(f_html), "--out", str(out), "--width", str(W), "--height", str(H)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(dev, (r.stdout + r.stderr).strip()[-70:])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for d in ["ipad", "iphone"]:
        for v in (None, "nopine", "clean", "clean6", "single", "bare", "noglobe", "nopine_nogift"):
            build(d, v)
