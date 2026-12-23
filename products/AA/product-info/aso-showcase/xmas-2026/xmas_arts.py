"""Tô thêm biến thể bảng màu thật của app (Phoenix Dawn / Forest Bloom / Moonlit) cho nhà bánh gừng 1840200001 + thu nhỏ tranh cho dựng nhanh."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import numpy as np
from PIL import Image
import colorize_art as ca
pal = json.load(open(HERE / "palettes.json", encoding="utf-8"))

def lum(c):
    return .299 * c[0] + .587 * c[1] + .114 * c[2]

def mk(name):
    cols = [tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in pal[name]]
    cols.sort(key=lum)
    L = np.array([lum(c) for c in cols]); C = np.array(cols, float)
    def fn(c):
        l = lum(c)
        if l > 238:
            return np.array([255., 253., 248.])   # tuyết/kem giữ trắng
        lc = np.clip(l, L[0], L[-1])
        return np.array([np.interp(lc, L, C[:, k]) for k in range(3)])
    return fn

if __name__ == "__main__":
    art = "1840200001"
    ca.build(art, {"pal_PhoenixDawn": mk("Phoenix Dawn"), "pal_ForestBloom": mk("Forest Bloom"), "pal_Moonlit": mk("Moonlit")})
    for f in (HERE / "art_build").glob("1840200001__pal_*.png"):
        if not f.stem.endswith("_prev"):
            (HERE / "art" / f.name).write_bytes(f.read_bytes())
    # bản thu nhỏ 1100 px (tải HTML nhanh)
    (HERE / "art_s").mkdir(exist_ok=True)
    for f in (HERE / "art").glob("*.png"):
        if f.stem.endswith("_prev"):
            continue
        im = Image.open(f).convert("RGBA")
        im.resize((1100, 1100), Image.LANCZOS).save(HERE / "art_s" / f.name, optimize=True)
    print("ok")
