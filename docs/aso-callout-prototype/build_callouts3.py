"""Callout v3 — In-place pop snapped to REAL detected UI blocks.

Fix for "callout bừa": blocks are auto-detected (content-density segmentation),
so the highlight bbox equals an actual UI element. Then In-place pop (dim screen +
enlarge that exact block in situ + glow lift). No new text. Scratchpad only.
"""
from __future__ import annotations
import html, subprocess, sys
from pathlib import Path
from PIL import Image
import numpy as np

W, H = 1320, 2868
ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = HERE / "out-callouts3"
ASSETS = OUT / "crops"
BG = ROOT / "references/product-info/aso-backgrounds/01"
SHOTS = HERE / "app-shots"
FONTS = ROOT / "references/product-info/brand-assets/fonts"
NEULIS = FONTS / "neulis-cursive/NeulisCursive-ExtraBold.otf"
MONT = FONTS / "montserrat/Montserrat[wght].ttf"

DEV_W, DEV_TOP, PAD, RAD = 852, 770, 20, 86
SCR_W = DEV_W - 2 * PAD
SCALE = SCR_W / 384


def uri(p): return Path(p).resolve().as_uri()


def segment(name):
    a = np.asarray(Image.open(SHOTS / name).convert("RGB")).astype(float)
    g = a.mean(2)
    gy = np.abs(np.diff(g, axis=0, prepend=g[:1])); gx = np.abs(np.diff(g, axis=1, prepend=g[:, :1]))
    edge = gx + gy + 0.3 * (a.max(2) - a.min(2))
    Hh, Ww = g.shape
    rp = edge.sum(1); rp = rp / rp.max(); rows = rp > 0.10
    bands = []; y = 0
    while y < Hh:
        if rows[y]:
            y0 = y
            while y < Hh and (rows[y] or (y + 12 < Hh and rows[y:y + 12].any())): y += 1
            bands.append((y0, min(y, Hh)))
        else: y += 1
    boxes = []
    for (y0, y1) in bands:
        if y1 - y0 < 22: continue
        cp = edge[y0:y1].sum(0); cp = cp / (cp.max() + 1e-6); cols = np.where(cp > 0.08)[0]
        if len(cols) == 0: continue
        boxes.append((max(0, int(cols.min()) - 4), max(0, y0 - 2), min(Ww, int(cols.max()) + 4), min(Hh, y1 + 2)))
    return boxes


def face(fam, path, fmt, wt):
    return (f'@font-face{{font-family:"{fam}";src:url("{uri(path)}") format("{fmt}");'
            f"font-weight:{wt};font-style:normal;font-display:block;}}")


def cap_html(head, sub, tone):
    color = "#ffffff" if tone == "blue" else "#1371e2"
    sh = "0 6px 22px rgba(10,45,110,.28)" if tone == "blue" else "none"
    return (f'<div class="cap" style="color:{color};text-shadow:{sh}">'
            f'<div class="headline">{html.escape(head)}</div>'
            f'<div class="sub">{html.escape(sub)}</div></div>')


def build(cfg):
    boxes = segment(cfg["shot"])
    bx0, by0, bx1, by1 = boxes[cfg["block"]]
    sx, sy, sw, sh = bx0, by0, bx1 - bx0, by1 - by0
    # crop the exact block, hi-res
    crop = Image.open(SHOTS / cfg["shot"]).convert("RGB").crop((bx0, by0, bx1, by1))
    crop = crop.resize((crop.width * 3, crop.height * 3), Image.Resampling.LANCZOS)
    ASSETS.mkdir(parents=True, exist_ok=True)
    cp = ASSETS / f'{cfg["name"]}.png'
    crop.save(cp)
    # screen-relative geometry
    sbx, sby, sbw, sbh = round(sx * SCALE), round(sy * SCALE), round(sw * SCALE), round(sh * SCALE)
    mag = cfg.get("mag", 1.35)
    nw, nh = round(sbw * mag), round(sbh * mag)
    nx = round(sbx - (nw - sbw) / 2)
    ny = round(sby - (nh - sbh) / 2)
    nx = max(-30, min(nx, SCR_W - nw + 30))   # clamp within screen (small bleed ok)
    faces = "\n".join([face("Neulis", NEULIS, "opentype", "800"), face("Mont", MONT, "truetype", "100 900")])
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
{faces}
*{{margin:0;padding:0;box-sizing:border-box}}
.frame{{position:relative;width:{W}px;height:{H}px;overflow:hidden;font-family:"Mont"}}
.bg{{position:absolute;inset:0;width:{W}px;height:{H}px;object-fit:cover}}
.cap{{position:absolute;left:60px;top:150px;width:1200px;text-align:center;z-index:10}}
.headline{{font-family:"Neulis";font-weight:800;font-size:100px;line-height:1.02;white-space:nowrap}}
.sub{{font-family:"Mont";font-weight:800;font-size:56px;margin-top:16px}}
.device{{position:absolute;top:{DEV_TOP}px;left:50%;transform:translateX(-50%);width:{DEV_W}px;height:1808px;background:#f4f6fb;border-radius:106px;box-shadow:0 46px 98px rgba(9,42,104,.30);padding:{PAD}px;z-index:3}}
.screen{{position:relative;width:100%;height:100%;border-radius:{RAD}px;overflow:hidden;background:#dfe7f5}}
.app{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top center;z-index:1}}
.island{{position:absolute;top:22px;left:50%;transform:translateX(-50%);width:118px;height:34px;background:#0b1020;border-radius:20px;z-index:2}}
.dim{{position:absolute;inset:0;background:rgba(8,20,55,.66);z-index:4}}
.pop{{position:absolute;z-index:6;border-radius:18px;box-shadow:0 0 0 4px #fff,0 0 46px 10px rgba(19,113,226,.7),0 26px 54px rgba(9,42,104,.55)}}
</style></head><body>
<div class="frame">
  <img class="bg" src="{uri(BG / cfg['bg'])}" alt="">
  {cap_html(cfg['head'], cfg['sub'], cfg['tone'])}
  <div class="device"><div class="screen">
    <img class="app" src="{uri(SHOTS / cfg['shot'])}" alt=""><div class="island"></div>
    <div class="dim"></div>
    <img class="pop" src="{uri(cp)}" style="left:{nx}px;top:{ny}px;width:{nw}px;height:{nh}px">
  </div></div>
</div></body></html>"""


FRAMES = [
    dict(name="p1", shot="shot_04.png", block=4, bg="4_1.png", tone="pastel",
         head="Ưu đãi Premium", sub="Tiết kiệm tới 30%", mag=1.3),
    dict(name="p2", shot="shot_02.png", block=4, bg="2_1.png", tone="pastel",
         head="Cam kết đậu JLPT", sub="Trượt là hoàn tiền", mag=1.4),
    dict(name="p3", shot="shot_01.png", block=6, bg="1_1.png", tone="blue",
         head="Giữ streak mỗi ngày", sub="Học đều, nhớ lâu", mag=1.28),
    dict(name="p4", shot="shot_05.png", block=1, bg="5_1.png", tone="blue",
         head="Thanh toán dễ dàng", sub="Nhiều phương thức", mag=1.5),
]


def render(name, doc):
    (OUT / "html").mkdir(parents=True, exist_ok=True)
    hp = OUT / "html" / f"{name}.html"; hp.write_text(doc, encoding="utf-8")
    png = OUT / f"{name}.png"
    subprocess.run([sys.executable, str(ROOT / "scripts/render_html.py"),
                    "--html", str(hp), "--out", str(png), "--width", str(W), "--height", str(H)],
                   check=True, cwd=ROOT)
    return png


def contact(pngs):
    from PIL import ImageDraw, ImageFont
    tw, th, lab, gap, mg, cols = 380, 826, 40, 26, 34, 4
    sw = mg * 2 + cols * tw + (cols - 1) * gap; sh = mg * 2 + th + lab + 30
    c = Image.new("RGB", (sw, sh), "#eef1f5"); d = ImageDraw.Draw(c)
    try:
        f1 = ImageFont.truetype(str(MONT), 24); f2 = ImageFont.truetype(str(MONT), 18)
    except OSError:
        f1 = f2 = ImageFont.load_default()
    d.text((mg, 8), "In-place pop SNAP đúng block UI thật (auto-detect)", fill="#1b2430", font=f1)
    labels = ["gói đ699.000", "card Hoàn tiền 50%", "streak 5 ngày", "Thanh toán QR"]
    for i, p in enumerate(pngs):
        x = mg + i * (tw + gap); y = mg + 30
        d.text((x, y), labels[i], fill="#24364b", font=f2)
        with Image.open(p) as im:
            c.paste(im.convert("RGB").resize((tw, th), Image.Resampling.LANCZOS), (x, y + lab))
    out = OUT / "contact_sheet_callouts3.png"; c.save(out); return out


def main():
    pngs = [render(f["name"], build(f)) for f in FRAMES]
    print("OK", contact(pngs)); return 0


if __name__ == "__main__":
    raise SystemExit(main())
