"""Search Result — BẢN "A LOVELY MESS" (Leader 23/10: tiêu đề ở CHÍNH GIỮA tách 2 dòng, tranh đã tô phủ quanh, có cảm giác bừa nhưng đẹp,
mỗi tranh vẫn nhìn rõ, điểm nhìn rõ ràng; viền trắng mỏng, thẻ chồng lên nhau một chút, mật độ dày, tranh gần chữ dãn ra, nền violet đậm như bộ screenshot,
tranh góc trên-trái tô FULL). KHÔNG bánh xe, KHÔNG cọ/công cụ.

  PYTHONIOENCODING=utf-8 python build_search_collage.py [H4 ...] [--decks all|en-US,fr-FR] [--audit]     ->  set4/search/<tên>.png
Bố cục là DỮ LIỆU (danh sách thẻ: tranh, tâm, cạnh, góc nghiêng, z, băng dính) → thêm bố cục = thêm một danh sách.
`--audit` KHÔNG dựng ảnh: đo bằng hình học shapely (đa giác thẻ bo góc + đa giác washi) và in lỗi cần sửa TRƯỚC khi render:
  · khe tím mảnh / nêm giữa hai thẻ hoặc giữa thẻ và mép ảnh (mảnh nền hở mỏng < 24 px) · chồng "sợi tóc" (lớp chồng mỏng < 20 px)
  · thẻ bị che > 30% · thẻ/washi gần chữ < 140 px · washi bị che/cắt (chỉ vẽ washi còn thấy >= 50%).
Chữ dài tự co để vừa vùng chữ (W340 = bề rộng khối chữ đo ở 340 px bằng _measure_title.py).
Tranh nghệ sĩ tô sẵn: render_arts.py (art/<mã>_artist.png) · tranh vẽ-tô tự động: art/*__vivid.png (bộ screenshot)."""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from shapely import affinity
from shapely.geometry import box
from shapely.ops import nearest_points, unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_assets as ba  # noqa: E402
import build_search_gallery as bg  # noqa: E402  (plain_card, ARTS, TINT, SAT)
import kit  # noqa: E402

W, H = kit.DEV["search"]["W"], kit.DEV["search"]["H"]
CX, CY = W // 2, H // 2
HERO_FULL = True            # Leader 23/10: tranh góc trên-trái tô FULL (False = nửa nét–nửa màu như khung 1)
DEEPEN = "linear-gradient(104deg,#A66FEA 0%,#9460E4 50%,#A56CEC 100%)"   # nhân màu lên nền → violet đậm bão hoà như bộ screenshot (giữ vân cọ)
TEXT_RECTS = [(1300, 950, 2540, 1270), (975, 1260, 2865, 1650)]   # dòng 1 / dòng 2 (dòng 2 lấy bề rộng ngôn ngữ dài nhất sau khi co chữ)
TITLE_W = 1900
BASE_F = 340
W340 = {"en-US": 1678, "en-GB": 1678, "de-DE": 2154, "fr-FR": 1905, "fr-CA": 1905, "es-ES": 2423}   # đo bằng _measure_title.py ở 340 px

bg.ARTS.update({
    "waffle": "art/2830260001__vivid.png", "bunny": "art/3190030001__vivid.png", "girl": "art/3200360001__vivid.png",
    "lion": "art/3210010001.png", "ghost": "art/3250130001.png", "kasbah": "art/2880040001.png",
    # nghệ sĩ tô sẵn
    "fairydragon": "art/9870010001_artist.png", "floatcastle": "art/8180080001_artist.png", "foxfairy": "art/1260830001_artist.png",
    "lantern": "art/1315010001_artist.png", "ferret": "art/1231220001_artist.png", "animals": "art/3031220001_artist.png",
    "mushbed": "art/1315030001_artist.png", "treehouse": "art/130033_artist.png", "mushforest": "art/130034_artist.png",
    "nook": "art/1305030001_artist.png",
})
# nền nhuộm cho tranh nền trắng (khác tông nhau để hai thẻ pastel liền kề không hoà vào nhau) · hạ bão hoà tranh quá chói
bg.TINT.update({"waffle": "#FFE3C8", "castle": "#C9E8DA", "kasbah": "#BDD0F5", "lake": "#FFD3DE"})
bg.SAT.update({"mushforest": 1.0, "ferret": 1.0, "bear": 0.95})
STARS = {"fr-FR": ((1070, 1010), (2800, 975)), "fr-CA": ((1070, 1010), (2800, 975))}   # dòng 1 tiếng Pháp rộng hơn → sao lùi ra để không sát chữ

# (tranh, cx, cy, S, rot, z, màu washi hoặc None)  — 'hero' = tranh Header (tô full). z: thẻ nhỏ nằm trên thẻ lớn; hero trên cùng.
LAYOUTS = {
    # H3: bản đã duyệt hướng (tranh gần chữ dãn ra) — giữ để so sánh
    "H3": [
        ("hero", 450, 400, 930, -4, 90, "#F6A596"),
        ("fairydragon", 1260, 300, 700, 5, 44, None),
        ("floatcastle", 1950, 280, 690, -4, 45, "#C9B8F0"),
        ("foxfairy", 2640, 330, 760, 3, 43, None),
        ("lantern", 3340, 390, 860, -3, 42, "#F7D58B"),
        ("mug", 1700, 515, 470, -6, 62, None),
        ("bunny", 2300, 535, 440, 7, 63, "#A9DDC4"),
        ("mushbed", 1040, 585, 420, -8, 64, None),
        ("capy", 3140, 590, 420, 6, 61, "#F6A596"),
        ("girl", 260, 1150, 640, -5, 52, "#A9DDC4"),
        ("mushforest", 470, 1530, 600, 5, 54, None),
        ("lion", 3590, 1150, 640, 4, 52, None),
        ("treehouse", 3390, 1530, 600, -5, 54, "#F6A596"),
        ("waffle", 330, 2160, 780, 3, 46, None),
        ("ferret", 1130, 2260, 740, -4, 47, "#C9B8F0"),
        ("castle", 1900, 2290, 700, 5, 48, None),
        ("animals", 2650, 2230, 760, -3, 46, "#F7D58B"),
        ("bear", 3440, 2160, 880, 4, 49, None),
        ("kasbah", 720, 2070, 440, -7, 66, "#F6A596"),
        ("fairy", 1470, 2060, 440, 6, 67, None),
        ("balloon", 2340, 2060, 440, -5, 68, "#C9B8F0"),
        ("lake", 150, 1810, 400, -6, 66, None),
    ],
    # H4 = H3 + sửa theo bộ kiểm duyệt (khe/nêm, chồng sợi tóc, che > 30%, washi ẩn, mép) + thẻ lấp lỗ + nghiêng mạnh hơn cho "mess"
    "H4": [
        ("hero", 450, 400, 930, -4, 90, "#F6A596"),
        ("fairydragon", 1235, 300, 700, 5, 44, "#F6A596"),
        ("floatcastle", 1950, 330, 690, -4, 45, "#C9B8F0"),
        ("foxfairy", 2680, 330, 760, 3, 43, None),
        ("lantern", 3380, 390, 860, -3, 42, "#F7D58B"),
        ("mug", 1700, 520, 470, -7, 62, None),
        ("bunny", 2300, 535, 440, 11, 63, "#A9DDC4"),
        ("mushbed", 1030, 590, 420, -12, 64, None),
        ("capy", 3130, 590, 420, -9, 61, "#F6A596"),
        ("girl", 270, 1190, 600, -5, 52, "#A9DDC4"),
        ("mushforest", 480, 1540, 600, 5, 54, "#F7D58B"),
        ("lion", 3590, 1110, 640, 4, 52, None),
        ("treehouse", 3400, 1530, 600, -5, 54, "#F6A596"),
        ("waffle", 330, 2185, 830, 3, 46, None),
        ("ferret", 1130, 2260, 740, -4, 47, None),
        ("castle", 1840, 2290, 700, 5, 48, None),
        ("animals", 2650, 2230, 760, -3, 46, None),
        ("bear", 3440, 2160, 880, 4, 49, None),
        ("kasbah", 720, 2070, 440, -11, 66, "#F6A596"),
        ("fairy", 1470, 2060, 440, 10, 67, None),
        ("balloon", 2340, 2060, 440, -9, 68, "#C9B8F0"),
        ("lake", 150, 1810, 400, -6, 66, None),
        ("nook", 3700, 1700, 340, 8, 69, "#A9DDC4"),
    ],
}
LAYOUTS["H5"] = [   # H5 = H4 sửa theo audit hình học (khe mỏng, sợi tóc, che lõi) — tranh gần chữ vẫn cách >= 150 px
    ("hero", 450, 400, 930, -4, 90, "#F6A596"),
    ("fairydragon", 1205, 300, 700, 5, 44, "#F6A596"),
    ("floatcastle", 1925, 360, 800, -4, 45, "#C9B8F0"),
    ("foxfairy", 2650, 330, 760, 3, 43, None),
    ("lantern", 3410, 360, 920, -3, 42, "#F7D58B"),
    ("mug", 1668, 535, 420, -7, 62, None),
    ("bunny", 2412, 548, 410, 11, 63, "#A9DDC4"),
    ("mushbed", 1010, 595, 420, -12, 64, None),
    ("capy", 3085, 560, 420, -9, 61, "#F6A596"),
    ("girl", 255, 1235, 580, -5, 52, "#A9DDC4"),
    ("mushforest", 490, 1625, 600, 5, 54, "#F7D58B"),
    ("lion", 3590, 1110, 640, 4, 52, None),
    ("treehouse", 3400, 1590, 600, -5, 54, "#F6A596"),
    ("waffle", 385, 2190, 900, 3, 46, None),
    ("ferret", 1130, 2260, 740, -4, 47, None),
    ("castle", 1840, 2290, 700, 5, 48, None),
    ("animals", 2650, 2230, 760, -3, 46, None),
    ("bear", 3440, 2160, 880, 4, 55, None),
    ("kasbah", 720, 2040, 440, -11, 66, "#F6A596"),
    ("fairy", 1470, 2060, 440, 10, 67, None),
    ("balloon", 2340, 2060, 440, -9, 68, "#C9B8F0"),
    ("lake", 150, 1830, 400, -6, 66, None),
    ("nook", 3700, 1800, 340, 8, 69, "#A9DDC4"),
]


# ───────────────────────── hình học & kiểm bằng shapely ─────────────────────────
def card_poly(cx, cy, S, rot):
    r = S * .055
    g = box(-S / 2 + r, -S / 2 + r, S / 2 - r, S / 2 - r).buffer(r, resolution=10)
    return affinity.translate(affinity.rotate(g, rot, origin=(0, 0)), cx, cy)


def tape_polys(cx, cy, S, rot):
    """Hai mảnh washi đúng như ba.corner_tapes (chữ nhật xoay quanh tâm riêng, rồi xoay theo thẻ)."""
    out = []
    for left, w, h, trot in ((-S * .07, S * .27, S * .075, -34), (S * 1.07 - S * .235, S * .235, S * .066, 41)):
        top = -h / 2 + S * .035
        r0 = box(left, top, left + w, top + h)
        rect = affinity.rotate(r0, trot, origin=r0.centroid)
        rect = affinity.rotate(affinity.translate(rect, -S / 2, -S / 2), rot, origin=(0, 0))
        out.append(affinity.translate(rect, cx, cy))
    return out


CANVAS = box(0, 0, W, H)


def audit(cards, verbose=True):
    polys = [card_poly(cx, cy, S, rot) for _, cx, cy, S, rot, z, tp in cards]
    names = [c[0] for c in cards]
    zs = [c[5] for c in cards]
    issues = []
    # 1) nền hở mỏng (khe/nêm giữa thẻ, thẻ–mép ảnh) — phần nền KHÔNG phủ, ngoài khối chữ, dạng mảnh mỏng
    text = unary_union([box(*r).buffer(220) for r in TEXT_RECTS])
    free = CANVAS.difference(unary_union(polys)).difference(text)
    for piece in (free.geoms if hasattr(free, "geoms") else [free]):
        if piece.area < 1500:
            continue
        inner = piece.buffer(-24)
        thin = inner.is_empty or inner.area < piece.area * .08
        if piece.area < 90000 and thin and piece.length > 160 and piece.distance(text.boundary) > 2:   # mảnh dính ranh giới vùng chữ là khoảng thở có chủ ý
            c = piece.centroid
            issues.append(f"KHE-MỎNG nền hở dài ~{piece.length / 2:.0f}px dày <48px tại ({c.x:.0f},{c.y:.0f}) diện tích {piece.area:.0f}")
    # 2) cặp thẻ: chồng sợi tóc / khe hẹp (chỉ tính phần còn nhìn thấy)
    for i in range(len(cards)):
        for j in range(i + 1, len(cards)):
            a, b = polys[i], polys[j]
            up = i if zs[i] > zs[j] else j
            above = [polys[k] for k in range(len(cards)) if zs[k] > zs[up]]
            cover = unary_union(above) if above else None
            inter = a.intersection(b)
            if inter.area > 0:
                vis = inter.difference(cover) if cover is not None else inter
                if vis.area > 0 and (vis.buffer(-6).is_empty or vis.area < 0.012 * min(a.area, b.area)) and vis.area > 3:
                    c = vis.centroid
                    issues.append(f"CHỒNG-SỢI-TÓC {names[i]}×{names[j]} tại ({c.x:.0f},{c.y:.0f}) diện tích {vis.area:.0f}")
            else:
                d = a.distance(b)
                if d < 40:
                    p1, p2 = nearest_points(a, b)
                    mid = box(p1.x - 1, p1.y - 1, p2.x + 1, p2.y + 1)
                    if not any(polys[k].intersects(mid) for k in range(len(cards)) if k not in (i, j)) and CANVAS.contains(p1):
                        issues.append(f"KHE-HẸP {names[i]}×{names[j]} {d:.1f}px tại ({p1.x:.0f},{p1.y:.0f})")
    # 3) che quá 30%, gần chữ, washi
    rows, tp_info = [], {}
    for i, (k, cx, cy, S, rot, z, tp) in enumerate(cards):
        higher = [polys[j] for j in range(len(cards)) if zs[j] > z]
        core = polys[i].buffer(-S * .22)          # vùng lõi (chủ thể thường nằm giữa tranh)
        cov = polys[i].intersection(unary_union(higher)).area / polys[i].area if higher else 0
        cov_core = core.intersection(unary_union(higher)).area / core.area if higher and not core.is_empty else 0
        gap = min(polys[i].distance(box(*r)) for r in TEXT_RECTS)
        rows.append((k, f"{cov * 100:.0f}/{cov_core * 100:.0f}", round(gap)))
        if cov_core > .22 or cov > .45:
            issues.append(f"CHE-LÕI {k}: cả thẻ {cov * 100:.0f}% · lõi {cov_core * 100:.0f}% (ngưỡng lõi 22%)")
        if gap < 140:
            issues.append(f"GẦN-CHỮ {k}: {gap:.0f}px")
        if tp:
            vis_frac = []
            for t in tape_polys(cx, cy, S, rot):
                v = t.intersection(CANVAS)
                if higher:
                    v = v.difference(unary_union(higher))
                vis_frac.append(round(v.area / t.area, 2))
                if min(t.distance(box(*r)) for r in TEXT_RECTS) < 110:
                    issues.append(f"WASHI-GẦN-CHỮ {k}")
            tp_info[k] = vis_frac
    if verbose:
        print("thẻ: tên | % bị che (cả thẻ/lõi) | khoảng cách tới chữ")
        print("  " + " ; ".join(f"{k} {c}% {g}px" for k, c, g in rows))
        print("washi còn thấy (2 mảnh/thẻ):", " ".join(f"{k}{f}" for k, f in tp_info.items()))
        print(f"== {len(issues)} vấn đề")
        for s in issues:
            print("  -", s)
    return issues, tp_info


def deck_title(deck):
    d = json.load(open(HERE / "copy_deck_i18n.json", encoding="utf-8"))["decks"][deck]
    title = next(x for x in d if x["n"] == 1)["title"]
    f = min(BASE_F, int(BASE_F * TITLE_W / W340[deck]))
    return title, f


_VIEW = {}


def art_view(key):
    """Cắt sát vùng tranh (bỏ lề trắng trong file gốc) → (x, y, cạnh) trong hệ 2048; tranh tràn khung giữ nguyên."""
    if key in _VIEW:
        return _VIEW[key]
    im = Image.open(HERE / bg.ARTS[key])
    if im.mode == "RGBA":       # lề trong suốt: dán lên nền trắng (convert("RGB") thẳng làm lề thành đen → bbox = cả ảnh → không cắt được)
        flat = Image.new("RGB", im.size, (255, 255, 255))
        flat.paste(im, mask=im.getchannel("A"))
        im = flat
    a = np.asarray(im.convert("RGB").resize((512, 512)))
    ys, xs = np.where(a.min(axis=2) < 244)
    x0, x1, y0, y1 = xs.min() * 4, (xs.max() + 1) * 4, ys.min() * 4, (ys.max() + 1) * 4
    side = min(2048, max(x1 - x0, y1 - y0) * 1.06)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    v = (min(max(cx - side / 2, 0), 2048 - side), min(max(cy - side / 2, 0), 2048 - side), side)
    _VIEW[key] = v
    return v


def build(name, deck="en-US", sparkles=True):
    cards = LAYOUTS[name]
    _, tapes = audit(cards, verbose=False)
    body = ""
    for i, (k, cx, cy, S, rot, z, tp) in enumerate(cards):
        x, y = round(cx - S / 2), round(cy - S / 2)
        which = tuple(v >= .6 for v in tapes.get(k, [0, 0]))      # chỉ vẽ mảnh washi còn thấy >= 60%
        show_tape = bool(tp) and any(which)
        if k == "hero":
            body += ba.art_card("done" if HERO_FULL else "half", x, y, S, rot, z, tp or "#F6A596", -4, uid=f"c{i}", reveal_x=170, thin=True, soft=True, tape_which=which if show_tape else (False, False))
        else:
            body += bg.plain_card(k, x, y, S, rot, z, tp or "#F6A596", 3 if i % 2 else -3, tape_on=show_tape, thin=True, soft=True, view=art_view(k), tape_which=which)
    if sparkles:
        s1, s2 = STARS.get(deck, ((1130, 1040), (2730, 1000)))
        body += kit.sparkle(s1[0], s1[1], 84, "#fff", 8) + kit.sparkle(s2[0], s2[1], 80, "#FFE5E4", -8, .95)
    title, f = deck_title(deck)
    top = CY - f + 8
    body += f"<style>h1{{top:{top}px;font-size:{f}px}}</style>"
    deepen = f'<div style="position:absolute;inset:0;z-index:2;mix-blend-mode:multiply;background:{DEEPEN}"></div>'
    pool = (f'<div style="position:absolute;inset:0;z-index:3;background:radial-gradient(ellipse 1750px 700px at {CX}px {CY}px,rgba(52,16,136,.58) 0%,rgba(52,16,136,.54) 70%,rgba(52,16,136,0) 100%)"></div>')
    print("collage", name, deck, "font", f)
    return kit.page(name if deck == "en-US" else f"{name}__{deck}", "search", ba.BG_SEARCH, deepen + pool, body, title, "", title_zone=False)


if __name__ == "__main__":
    args = sys.argv[1:]
    keys = [a for a in args if a in LAYOUTS] or [list(LAYOUTS)[-1]]
    if "--audit" in args:
        for k in keys:
            print("###", k)
            audit(LAYOUTS[k])
        sys.exit(0)
    decks = ["en-US"]
    if "--decks" in args:
        v = args[args.index("--decks") + 1]
        decks = list(W340) if v == "all" else v.split(",")
    for k in keys:
        for d in decks:
            ba.finish(build(k, d))
