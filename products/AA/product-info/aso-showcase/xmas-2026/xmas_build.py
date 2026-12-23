#!/usr/bin/env python3
"""Bộ screenshot Artasy MÙA GIÁNG SINH (6 khung × iPad 2064×2752 + iPhone 1290×2796).
Chạy: PYTHONIOENCODING=utf-8 python xmas_build.py [khung ...] [--dev ipad|iphone]     (khung = 1..6; mặc định tất cả)
Chữ: copy_deck_xmas.json. Ra: set4/<dev>/<n>_<slug>.png.  Mỗi tranh chỉ xuất hiện MỘT lần trong bộ (trừ khung 2: một tranh × 3 bảng màu thật)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from xmas_lib import X, C, card, snowfall, flakes, sparkles, pill_label, stroke_path, page, kit  # noqa: E402

DECK = json.load(open(HERE / "copy_deck_xmas.json", encoding="utf-8"))
SIZE = {"ipad": (2064, 2752), "iphone": (1290, 2796)}


def txt(n):
    return next(s for s in DECK["slots"] if s["n"] == n)


def art(code, line=False):
    return f"art_s/{code}{'_line' if line else ''}.png"


# ───────────────────────── khung 1 — HOOK (P1) ─────────────────────────
def f1(dev):
    W, H = SIZE[dev]
    t = txt(1)
    if dev == "ipad":
        dv = kit.device("ipad", "ui/brush_V.png", 70, 800, 1300, rot=-2.5, art=("art/1840280001_line.png", "art/1840280001.png"), reveal=True, z=20)
        body = (dv
                + C("wheel_tablet", 1250, H - 381, 1400, z=30, shadow="0 -10px 40px rgba(30,6,70,.35)")
                + C("brush_soft", 1730, 1980, 190, rot=22, z=24) + C("grain", 1870, 1900, 150, rot=36, z=23) + C("brush", 1640, 1940, 120, rot=14, z=25)
                + C("bucket", 1760, 1180, 360, rot=8, z=26) + X("santa_hat", 1905, 1000, 250, rot=20, z=44)
                + X("star_gold", 1610, 800, 160, rot=-12, z=44) + X("bauble_red", 1400, 905, 200, rot=-8, z=43) + X("bauble_gold", 1960, 820, 150, rot=10, z=43)
                + X("candy_cane", 150, 2150, 360, rot=-18, z=44) + X("holly", 340, 2560, 290, rot=-6, z=45)
                + X("gift_red", 760, 2630, 320, rot=-5, z=21) + X("gift_green", 1010, 2690, 230, rot=8, z=20)
                + X("pine_branch", 40, 1120, 420, rot=-70, z=18)
                + flakes([("snowflake6", 1900, 1500, 260, 14, .35), ("snowflake8", 1500, 1530, 190, -10, .3)])
                + snowfall(W, H, seed=11, y0=720, n=80, zone=(60, 800, 1360, 2400))
                + sparkles([(1750, 700, 70, "#fff", 0, .95), (110, 880, 54, "#fff", 12, .9), (1200, 2200, 60, "#FFE9B8", 0, .9), (1960, 1700, 58, "#fff", 0, .9)]))
        glows = kit.glow(900, 1100, 1300, 1200, "rgba(255,150,190,.45)", .9) + kit.glow(-200, 1900, 900, 900, "rgba(255,210,130,.28)", .9)
    else:
        dv = kit.device("iphone", "ui/m_color_default.png", 25, 760, 940, rot=-2.5, art=("art/1840280001_line.png", "art/1840280001.png"), reveal=True, z=20)
        body = (dv
                + C("wheel_tablet", 540, H - 310, 1040, z=30, shadow="0 -10px 40px rgba(30,6,70,.35)")
                + C("brush_soft", 1125, 1780, 160, rot=22, z=24) + C("grain", 1230, 1700, 124, rot=34, z=23)
                + C("bucket", 1105, 1010, 270, rot=8, z=26) + X("santa_hat", 1150, 850, 190, rot=18, z=44)
                + X("star_gold", 830, 700, 120, rot=-12, z=44) + X("bauble_red", 1000, 800, 150, rot=-8, z=43) + X("bauble_gold", 1215, 700, 100, rot=10, z=43)
                + X("candy_cane", 80, 1830, 250, rot=-18, z=44) + X("holly", 160, 2400, 210, rot=-6, z=45)
                + X("gift_red", 1010, 2560, 230, rot=-5, z=21) + X("pine_branch", 20, 960, 310, rot=-70, z=18)
                + flakes([("snowflake6", 1150, 1350, 200, 14, .35)])
                + snowfall(W, H, seed=11, y0=640, n=58, zone=(40, 760, 960, 2300))
                + sparkles([(1120, 1250, 50, "#fff", 0, .95), (70, 790, 40, "#fff", 12, .9), (1180, 2200, 46, "#FFE9B8", 0, .9)]))
        glows = kit.glow(500, 900, 900, 900, "rgba(255,150,190,.45)", .9)
    return page("1_hook", dev, "violet", glows, body, t["title"], t["sub"])


from xmas_frames_b import f2, f3, f4, f5, f6  # noqa: E402

FRAMES = {1: f1, 2: f2, 3: f3, 4: f4, 5: f5, 6: f6}


def main():
    args = sys.argv[1:]
    devs = ["ipad", "iphone"]
    if "--dev" in args:
        i = args.index("--dev")
        devs = [args[i + 1]]
        args = args[:i] + args[i + 2:]
    ns = [int(a) for a in args] or sorted(FRAMES)
    for n in ns:
        for d in devs:
            FRAMES[n](d)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
