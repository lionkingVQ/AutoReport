"""Tô tranh chính (cùng style khung đầu) bằng 3 BẢNG MÀU NOEL mô phỏng + thu nhỏ cho dựng nhanh."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import numpy as np
from PIL import Image
import colorize_art as ca

pal = json.load(open(HERE / "palettes_xmas.json", encoding="utf-8"))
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
    art = "1830030001"
    ca.build(art, {"xp_CandyCane": mk("Candy Cane"), "xp_Evergreen": mk("Evergreen"), "xp_FrostedNight": mk("Frosted Night")})
    for f in (HERE / "art_build").glob(f"{art}__xp_*.png"):
        if not f.stem.endswith("_prev"):
            (HERE / "art" / f.name).write_bytes(f.read_bytes())
    (HERE / "art_s").mkdir(exist_ok=True)
    for f in (HERE / "art").glob("*.png"):
        if f.stem.endswith("_prev"): continue
        Image.open(f).convert("RGBA").resize((1100, 1100), Image.LANCZOS).save(HERE / "art_s" / f.name, optimize=True)
    sh = Image.new("RGB", (4 * 300, 300), (255, 255, 255))
    for i, n in enumerate([art, art + "__xp_CandyCane", art + "__xp_Evergreen", art + "__xp_FrostedNight"]):
        t = Image.open(HERE / "art_s" / f"{n}.png").convert("RGBA").resize((300, 300)); bg = Image.new("RGBA", (300, 300), (244, 235, 250, 255)); bg.alpha_composite(t); sh.paste(bg.convert("RGB"), (i * 300, 0))
    sh.save(HERE / "contact_pal2.jpg"); print("ok")
