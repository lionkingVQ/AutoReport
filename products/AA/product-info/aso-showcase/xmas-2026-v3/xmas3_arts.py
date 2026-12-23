"""Chép các tranh Noel MỚI (đã tô tay) sang art/ + art_s/, và tô biến thể 3 bảng màu Noel cho tranh phong cảnh 1840210001."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "ac2"))
sys.path.insert(0, str(HERE))
import numpy as np
from PIL import Image

import colorize_art2 as ca
from xmas3_assets import copy_arts

pal = json.load(open(HERE / "palettes_xmas.json", encoding="utf-8"))


def lum(c):
    return .299 * c[0] + .587 * c[1] + .114 * c[2]


def mk(name):
    cols = sorted([tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in pal[name]], key=lum)
    L = np.array([lum(c) for c in cols])
    C = np.array(cols, float)

    def fn(c):
        l = lum(c)
        if l > 238:
            return np.array([255., 253., 248.])
        return np.array([np.interp(np.clip(l, L[0], L[-1]), L, C[:, k]) for k in range(3)])
    return fn


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ids = sys.argv[1:] or ["1840210001", "1840220001", "1840080001", "1840090001", "1840070001", "1840260001", "1840150001", "3020020001", "1840240001", "1840250001", "1840030001"]
    art = "1840210001"
    if art in ids and (HERE / "ac2/colorways" / f"{art}.map.json").exists():
        ca.build(art, {"xp_CandyCane": mk("Candy Cane"), "xp_Evergreen": mk("Evergreen"), "xp_FrostedNight": mk("Frosted Night")})
        for v in ("xp_CandyCane", "xp_Evergreen", "xp_FrostedNight"):
            ids.append(f"{art}__{v}")
    copy_arts(ids)
    print("ok", ids)
