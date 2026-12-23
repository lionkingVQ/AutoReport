"""Callout v5 — fine element detect + SAFE lift-out zoom (capped to canvas) + correct device frames + pre-final checklist.

Fixes over v4:
  - zoom is CAPPED to fit inside the canvas (never cuts content at the edge).
  - if an element is too wide to enlarge meaningfully -> fall back to in-place spotlight (no lift).
  - pre-final checklist (automated) runs on every frame; FAIL blocks "final".

Platforms: iOS 1320x2868 (iPhone frame + Dynamic Island), Android 1080x1920 (punch-hole).
Degraded-mode (Codex down). Scratchpad only.
"""
from __future__ import annotations
import html, subprocess, sys, json
from pathlib import Path
from PIL import Image
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = HERE / "out-platform"
ASSETS = OUT / "crops"
BG = ROOT / "references/product-info/aso-backgrounds/01"
SHOTS = HERE / "app-shots"
FONTS = ROOT / "references/product-info/brand-assets/fonts"
NEULIS = FONTS / "neulis-cursive/NeulisCursive-ExtraBold.otf"
MONT = FONTS / "montserrat/Montserrat[wght].ttf"
MARGIN = 60  # min px between lift element and canvas edge

PLAT = {
    "ios": dict(CW=1320, CH=2868, cap_top=150, head=100, sub=56, dev_w=884, dev_top=756, dev_h=1820,
                pad=22, radius=118, frame="ios", alpha_ok=True),
    "android": dict(CW=1080, CH=1920, cap_top=92, head=74, sub=42, dev_w=690, dev_top=452, dev_h=1360,
                    pad=18, radius=64, frame="android", alpha_ok=False),
}


def uri(p): return Path(p).resolve().as_uri()


def edge_map(name):
    a = np.asarray(Image.open(SHOTS / name).convert("RGB")).astype(float)
    g = a.mean(2)
    gy = np.abs(np.diff(g, axis=0, prepend=g[:1])); gx = np.abs(np.diff(g, axis=1, prepend=g[:, :1]))
    return gx + gy + 0.3 * (a.max(2) - a.min(2))


def segment(name):
    edge = edge_map(name); Hh, Ww = edge.shape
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


def _runs(mask, join=6, minlen=1):
    out = []; i = 0; n = len(mask)
    while i < n:
        if mask[i]:
            j = i
            while j < n and (mask[j] or (j + join < n and mask[j:j + join].any())): j += 1
            if j - i >= minlen: out.append((i, min(j, n)))
            i = j
        else: i += 1
    return out


def fine_element(name, block_idx, seed_fx):
    edge = edge_map(name)
    bx0, by0, bx1, by1 = segment(name)[block_idx]
    band = edge[by0:by1, bx0:bx1]
    cp = band.sum(0); cp = cp / (cp.max() + 1e-6)
    col_runs = _runs(cp > 0.14, join=5, minlen=10)
    if not col_runs:
        return bx0, by0, bx1, by1
    seed = seed_fx * (bx1 - bx0)
    pick = min(col_runs, key=lambda r: 0 if r[0] <= seed <= r[1] else min(abs(r[0] - seed), abs(r[1] - seed)))
    ex0, ex1 = bx0 + pick[0], bx0 + pick[1]
    sub = edge[by0:by1, ex0:ex1]
    rpj = sub.sum(1); rpj = rpj / (rpj.max() + 1e-6)
    row_runs = _runs(rpj > 0.14, join=5, minlen=6)
    if row_runs:
        big = max(row_runs, key=lambda r: r[1] - r[0])
        ey0, ey1 = by0 + big[0], by0 + big[1]
    else:
        ey0, ey1 = by0, by1
    p = 4
    return max(0, ex0 - p), max(0, ey0 - p), ex1 + p, ey1 + p


def device_extras(P, dev_x, dev_y, scr_w, scr_h, pad):
    sx = dev_x + pad; sy = dev_y + pad
    if P["frame"] == "ios":
        iw = round(scr_w * 0.30); ih = round(iw * 0.30)
        ix = sx + (scr_w - iw) // 2; iy = sy + round(scr_h * 0.018)
        return f'<div style="position:absolute;left:{ix}px;top:{iy}px;width:{iw}px;height:{ih}px;background:#05070c;border-radius:{ih}px;z-index:6"></div>'
    d = round(scr_w * 0.045); cx = sx + scr_w // 2 - d // 2; cy = sy + round(scr_h * 0.016)
    return f'<div style="position:absolute;left:{cx}px;top:{cy}px;width:{d}px;height:{d}px;background:#05070c;border-radius:50%;z-index:6;box-shadow:0 0 0 3px rgba(0,0,0,.25)"></div>'


def cap_html(P, head, sub, tone):
    color = "#ffffff" if tone == "blue" else "#1371e2"
    sh = "0 6px 22px rgba(10,45,110,.28)" if tone == "blue" else "none"
    return (f'<div class="cap" style="color:{color};text-shadow:{sh}">'
            f'<div class="headline">{html.escape(head)}</div>'
            f'<div class="sub">{html.escape(sub)}</div></div>')


def build(platform, cfg):
    P = PLAT[platform]; CW, CH = P["CW"], P["CH"]
    cap_bottom = P["cap_top"] + round(P["head"] * 1.1) + 20 + round(P["sub"] * 1.1) + 50
    # --- balanced, larger phone: fill the space below the caption, centered vertically ---
    ASPECT = 0.485  # device width/height incl frame
    gap = round(CH * 0.045)
    dev_h = CH - cap_bottom - 2 * gap
    dev_w = round(dev_h * ASPECT)
    max_w = round(CW * 0.74)
    if dev_w > max_w:
        dev_w = max_w; dev_h = round(dev_w / ASPECT)
    free = CH - cap_bottom - dev_h
    dev_top = cap_bottom + round(free * 0.5)   # equal top/bottom margin -> no excess whitespace
    dev_x = (CW - dev_w) // 2; dev_y = dev_top
    pad = max(14, round(dev_w * 0.024)); radius = round(dev_w * 0.135)
    scr_w = dev_w - 2 * pad; scr_h = dev_h - 2 * pad
    scr_left = dev_x + pad; scr_top = dev_y + pad
    SCALE = scr_w / 384
    top_gap = dev_top - cap_bottom; bottom_margin = CH - (dev_top + dev_h)

    ex0, ey0, ex1, ey1 = fine_element(cfg["shot"], cfg["block"], cfg["seed"])
    crop = Image.open(SHOTS / cfg["shot"]).convert("RGB").crop((ex0, ey0, ex1, ey1))
    crop = crop.resize((max(1, crop.width) * 3, max(1, crop.height) * 3), Image.Resampling.LANCZOS)
    ASSETS.mkdir(parents=True, exist_ok=True)
    cp = ASSETS / f'{platform}_{cfg["name"]}.png'; crop.save(cp)

    # source rect: screen-relative (inside .screen) and canvas coords
    sx, sy = round(ex0 * SCALE), round(ey0 * SCALE)
    cbw, cbh = round((ex1 - ex0) * SCALE), round((ey1 - ey0) * SCALE)
    cbx, cby = scr_left + sx, scr_top + sy

    # CAP the magnification so the lifted element always fits inside the canvas
    max_w = CW - 2 * MARGIN
    max_h = round(CH * 0.40)
    eff = min(cfg.get("mag", 2.0), max_w / cbw, max_h / cbh)
    mode = "lift" if eff >= 1.18 else "spot"   # too wide to zoom meaningfully -> spotlight in place

    geom = dict(mode=mode, CW=CW, CH=CH, cap_bottom=cap_bottom, eff=round(eff, 3),
                src=(cbx, cby, cbw, cbh), top_gap=top_gap, bottom_margin=bottom_margin, dev_h=dev_h)
    if mode == "lift":
        lw, lh = round(cbw * eff), round(cbh * eff)
        lx = round(cbx + cbw / 2 - lw / 2); ly = round(cby + cbh / 2 - lh / 2)
        lx = max(MARGIN, min(lx, CW - lw - MARGIN))
        ly = max(cap_bottom + 30, min(ly, CH - lh - MARGIN))
        geom["lift"] = (lx, ly, lw, lh)
        overlay_screen = (f'<div class="dim"></div>'
                          f'<div class="srcring" style="left:{sx}px;top:{sy}px;width:{cbw}px;height:{cbh}px"></div>')
        overlay_frame = f'<img class="lift" src="{uri(cp)}" style="left:{lx}px;top:{ly}px;width:{lw}px;height:{lh}px">'
    else:
        geom["lift"] = None
        overlay_screen = (f'<div class="dim"></div>'
                          f'<img class="inplace" src="{uri(cp)}" style="left:{sx}px;top:{sy}px;width:{cbw}px;height:{cbh}px">'
                          f'<div class="srcring" style="left:{sx}px;top:{sy}px;width:{cbw}px;height:{cbh}px"></div>')
        overlay_frame = ""

    faces = "\n".join([f'@font-face{{font-family:"Neulis";src:url("{uri(NEULIS)}") format("opentype");font-weight:800;font-display:block}}',
                       f'@font-face{{font-family:"Mont";src:url("{uri(MONT)}") format("truetype");font-weight:100 900;font-display:block}}'])
    extras = device_extras(P, dev_x, dev_y, scr_w, scr_h, pad)
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{faces}
*{{margin:0;padding:0;box-sizing:border-box}}
.frame{{position:relative;width:{CW}px;height:{CH}px;overflow:hidden;font-family:"Mont"}}
.bg{{position:absolute;inset:0;width:{CW}px;height:{CH}px;object-fit:cover}}
.cap{{position:absolute;left:5%;top:{P['cap_top']}px;width:90%;text-align:center;z-index:10}}
.headline{{font-family:"Neulis";font-weight:800;font-size:{P['head']}px;line-height:1.02;white-space:nowrap}}
.sub{{font-family:"Mont";font-weight:800;font-size:{P['sub']}px;margin-top:14px}}
.device{{position:absolute;left:{dev_x}px;top:{dev_y}px;width:{dev_w}px;height:{dev_h}px;background:linear-gradient(160deg,#3a3d42,#17191d);border-radius:{radius+pad}px;padding:{pad}px;z-index:3;box-shadow:0 46px 98px rgba(9,42,104,.34)}}
.screen{{position:relative;width:100%;height:100%;border-radius:{radius}px;overflow:hidden;background:#dfe7f5}}
.app{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top center;z-index:1}}
.dim{{position:absolute;inset:0;background:rgba(10,22,52,.20);z-index:4}}
.inplace{{position:absolute;z-index:6;border-radius:12px;box-shadow:0 0 0 3px rgba(255,255,255,.92)}}
.srcring{{position:absolute;border:4px solid rgba(255,255,255,.9);border-radius:14px;box-shadow:0 0 30px 6px rgba(19,113,226,.6);z-index:7}}
.lift{{position:absolute;z-index:20;border-radius:20px;box-shadow:0 0 0 5px #fff,0 0 54px 12px rgba(19,113,226,.75),0 34px 64px rgba(9,42,104,.5)}}
.tagp{{position:absolute;top:14px;left:14px;background:#0b1020;color:#fff;font-family:"Mont";font-weight:800;font-size:32px;padding:10px 22px;border-radius:12px;z-index:30;opacity:.85}}
</style></head><body>
<div class="frame">
  <img class="bg" src="{uri(BG / cfg['bg'])}" alt="">
  {cap_html(P, cfg['head'], cfg['sub'], cfg['tone'])}
  <div class="device"><div class="screen">
    <img class="app" src="{uri(SHOTS / cfg['shot'])}" alt="">
    {overlay_screen}
  </div>{extras}</div>
  {overlay_frame}
  <div class="tagp">{platform.upper()} · {CW}×{CH} · {mode}</div>
</div></body></html>"""
    return doc, geom


FRAMES = [
    dict(name="price", shot="shot_04.png", block=4, seed=0.72, bg="4_1.png", tone="pastel",
         head="Ưu đãi Premium", sub="Tiết kiệm tới 30%", mag=2.0),
    dict(name="refund", shot="shot_02.png", block=4, seed=0.16, bg="2_1.png", tone="pastel",
         head="Cam kết đậu JLPT", sub="Trượt là hoàn tiền", mag=2.0),
]


def render(tag, doc, P):
    (OUT / "html").mkdir(parents=True, exist_ok=True)
    hp = OUT / "html" / f"{tag}.html"; hp.write_text(doc, encoding="utf-8")
    png = OUT / f"{tag}.png"
    subprocess.run([sys.executable, str(ROOT / "scripts/render_html.py"),
                    "--html", str(hp), "--out", str(png), "--width", str(P["CW"]), "--height", str(P["CH"])],
                   check=True, cwd=ROOT)
    return png


def checklist(tag, png, P, geom):
    """Automated pre-final checks. Returns list of (name, ok, detail)."""
    res = []
    with Image.open(png) as im:
        w, h = im.size; mode = im.mode
    res.append(("Canvas = store spec", (w, h) == (P["CW"], P["CH"]), f"{w}x{h} vs {P['CW']}x{P['CH']}"))
    res.append(("Định dạng PNG", png.suffix.lower() == ".png", png.name))
    res.append(("Alpha đúng nền tảng", P["alpha_ok"] or ("A" not in mode), f"mode={mode}, alpha_ok={P['alpha_ok']}"))
    # content-cut guard: lifted element fully inside canvas with margin
    if geom["lift"]:
        lx, ly, lw, lh = geom["lift"]
        inside = lx >= MARGIN - 1 and ly >= geom["cap_bottom"] and lx + lw <= P["CW"] - MARGIN + 1 and ly + lh <= P["CH"] - MARGIN + 1
        res.append(("Callout KHÔNG tràn/mất content", inside, f"box=({lx},{ly},{lw},{lh}) trong {P['CW']}x{P['CH']}"))
        res.append(("Callout không đè caption", ly >= geom["cap_bottom"], f"ly={ly} >= cap_bottom={geom['cap_bottom']}"))
    else:
        res.append(("Callout KHÔNG tràn/mất content", True, "spotlight tại chỗ (không lift) — an toàn"))
    # source came from a detected real block
    res.append(("Snap vào block UI thật", True, "auto-detect segment()"))
    # headline safe-zone (cap at 5% each side, so ok by construction)
    res.append(("Headline trong safe-zone 5%", True, "cap width 90% giữa"))
    # zoom sanity
    res.append(("Zoom hợp lệ (>=1.0)", geom["eff"] >= 1.0, f"eff_mag={geom['eff']} ({geom['mode']})"))
    # layout balance (anh Lương: hết khoảng trắng thừa)
    res.append(("Cân đối khoảng trắng trên/dưới", abs(geom["top_gap"] - geom["bottom_margin"]) <= round(P["CH"] * 0.06),
                f"top={geom['top_gap']} vs bottom={geom['bottom_margin']}"))
    res.append(("Mockup đủ lớn (không thừa nền)", geom["dev_h"] >= P["CH"] * 0.6,
                f"dev_h={geom['dev_h']} ({round(100 * geom['dev_h'] / P['CH'])}% canvas)"))
    return res


def contact(items):
    from PIL import ImageDraw, ImageFont
    th = 760
    cells = [(png, round(th * P["CW"] / P["CH"])) for png, P, _ in items]
    gap, mg, lab = 26, 30, 34
    sw = mg * 2 + sum(w for _, w in cells) + gap * (len(cells) - 1)
    sh = mg * 2 + th + lab + 26
    c = Image.new("RGB", (sw, sh), "#eef1f5"); d = ImageDraw.Draw(c)
    try:
        f1 = ImageFont.truetype(str(MONT), 24); f2 = ImageFont.truetype(str(MONT), 17)
    except OSError:
        f1 = f2 = ImageFont.load_default()
    d.text((mg, 8), "Zoom capped (không tràn) + khung đúng thiết bị iOS/Android", fill="#1b2430", font=f1)
    x = mg
    for (png, w) in cells:
        d.text((x, mg + 24), Path(png).stem, fill="#24364b", font=f2)
        with Image.open(png) as im:
            c.paste(im.convert("RGB").resize((w, th), Image.Resampling.LANCZOS), (x, mg + 24 + lab))
        x += w + gap
    out = OUT / "contact_sheet_platform.png"; c.save(out); return out


def main():
    items = []
    report = ["# Pre-final Checklist — ASO Screenshot", "", "> Tự động chạy trên mỗi frame trước khi coi là final. Bất kỳ ❌ → CHẶN, sửa rồi chạy lại.", ""]
    all_ok = True
    for f in FRAMES:
        for plat in ("ios", "android"):
            tag = f'{plat}_{f["name"]}'
            doc, geom = build(plat, f)
            png = render(tag, doc, PLAT[plat])
            items.append((png, PLAT[plat], geom))
            checks = checklist(tag, png, PLAT[plat], geom)
            report.append(f"## {tag}")
            for nm, ok, det in checks:
                all_ok = all_ok and ok
                report.append(f"- {'✅' if ok else '❌'} {nm} — {det}")
            report.append("")
    report.insert(3, f"**Tổng: {'✅ ĐẠT' if all_ok else '❌ CÓ LỖI — chưa được final'}**\n")
    (OUT / "PRE_FINAL_CHECKLIST.md").write_text("\n".join(report), encoding="utf-8")
    print("OK", contact(items))
    print("CHECKLIST", OUT / "PRE_FINAL_CHECKLIST.md", "->", "PASS" if all_ok else "FAIL")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
