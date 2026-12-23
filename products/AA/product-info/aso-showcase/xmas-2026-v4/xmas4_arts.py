"""Chép tranh mới (art_build2) sang art/ + art_s/, tô 3 bảng màu (Classic Christmas / Vintage Harvest / Basic) cho tranh phong cảnh 1840480001."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "ac2")); sys.path.insert(0, str(HERE))
import numpy as np
from PIL import Image
import colorize_art2 as ca
from xmas3_assets import copy_arts
pal = json.load(open(HERE / "palettes_xmas4.json", encoding="utf-8"))
def lum(c): return .299 * c[0] + .587 * c[1] + .114 * c[2]
def mk(name):
    cols = sorted([tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in pal[name]], key=lum)
    L = np.array([lum(c) for c in cols]); C = np.array(cols, float)
    def fn(c):
        l = lum(c)
        if l > 238: return np.array([255., 253., 248.])
        return np.array([np.interp(np.clip(l, L[0], L[-1]), L, C[:, k]) for k in range(3)])
    return fn
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ids = sys.argv[1:]
    art = "1840480001"
    if art in ids:
        ca.build(art, {"xp_ClassicChristmas": mk("Classic Christmas"), "xp_VintageHarvest": mk("Vintage Harvest"), "xp_Basic": mk("Basic")})
        ids += [f"{art}__xp_{v}" for v in ("ClassicChristmas", "VintageHarvest", "Basic")]
    copy_arts(ids); print("ok", ids)
