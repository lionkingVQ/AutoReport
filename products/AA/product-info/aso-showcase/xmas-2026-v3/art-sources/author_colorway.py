#!/usr/bin/env python3
"""Soạn BỘ MÀU TÔ CHUẨN cho một tranh Artasy (để auto-tô ra tranh đẹp, màu hợp lý — không ngẫu nhiên).

Quy trình (xem ../playable-guideline.md §3):
    1) python _src/author_colorway.py analyze <mã tranh>      # vd 3250130001 — raster 1024, gắn nhãn vùng, ghi ảnh ĐÁNH SỐ
    2) tự chấm màu: tạo/sửa _src/colorways/<mã tranh>.map.json  {"name": "...", "regions": {"<số>": "#RRGGBB", ...}}
       (số = thứ tự vùng theo diện tích giảm dần, đọc từ ảnh đánh số; vùng ≥350 px phải có màu, vùng nhỏ hơn tự thừa hưởng)
       Nền ngoài khung mặc định để TRẮNG (đừng khai số của nó trong "regions"); tranh không khung muốn tô nền → thêm khoá "outside": "#RRGGBB"
    3) python _src/author_colorway.py export <mã tranh>       # ghi _src/colorways/<mã tranh>.json (seeds) + ảnh xem trước
    4) python _src/build.py --svg <mã tranh>.svg --template ... --out ...   # build.py nhúng seeds vào playable

Chỉ cần numpy + Pillow + playwright (đã có trong requirements.txt). Ảnh trung gian ghi ở thư mục tạm, không vào repo.
"""
from __future__ import annotations

import json
import re
import sys
import tempfile
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

HERE = Path(__file__).resolve().parent
CW_DIR = HERE / "colorways"
WORK = Path(tempfile.gettempdir()) / "artasy_colorways"
N, MIN_REGION, OPEN_LUM, TINY_AMOUNT = 1024, 60, 150, 0.18


def rasterize(art: str) -> np.ndarray:
    from playwright.sync_api import sync_playwright

    svg = (HERE / f"{art}.svg").read_text(encoding="utf-8")
    m = re.search(r'<g\s+transform="([^"]*)"\s+fill="([^"]*)"\s+stroke="none"\s*>(.*?)</g>', svg, re.S)
    if not m:
        raise SystemExit("SVG không đúng dạng potrace")
    g = f'<g transform="{m.group(1)}" fill="{m.group(2)}" stroke="none">{m.group(3)}</g>'
    WORK.mkdir(exist_ok=True)
    html = WORK / f"ras_{art}.html"
    html.write_text(f'<html><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 2048" '
                    f'width="{N}" height="{N}"><rect width="2048" height="2048" fill="#fff"/>{g}</svg></body></html>', encoding="utf-8")
    png = WORK / f"ras_{art}.png"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": N, "height": N}, device_scale_factor=1)
        pg.goto("file:///" + html.as_posix())
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(png))
        b.close()
    return np.asarray(Image.open(png).convert("L"))


def label(img: np.ndarray):
    """Gắn nhãn 4-liên thông (id theo thứ tự quét hàng, giống trình phát). Trả (lab, sizes)."""
    open_ = img >= OPEN_LUM
    lab = np.zeros(img.shape, np.int32)
    sizes = [0]
    h, w = img.shape
    for y in range(h):
        for x in range(w):
            if open_[y, x] and not lab[y, x]:
                rid = len(sizes)
                lab[y, x] = rid
                q = deque([(y, x)])
                n = 0
                while q:
                    cy, cx = q.popleft()
                    n += 1
                    for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                        if 0 <= ny < h and 0 <= nx < w and open_[ny, nx] and not lab[ny, nx]:
                            lab[ny, nx] = rid
                            q.append((ny, nx))
                sizes.append(n)
    return lab, sizes


def deepest(mask: np.ndarray):
    """Điểm sâu nhất trong lòng vùng (xói mòn dần trên bbox) → seed luôn nằm trong vùng."""
    ys, xs = np.nonzero(mask)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    m = np.pad(mask[y0:y1, x0:x1], 1)
    last = m
    while m.any():
        last = m
        e = m.copy()
        e[1:] &= m[:-1]
        e[:-1] &= m[1:]
        e[:, 1:] &= m[:, :-1]
        e[:, :-1] &= m[:, 1:]
        m = e
    py, px = np.nonzero(last)
    k = len(py) // 2
    return int(px[k] - 1 + x0), int(py[k] - 1 + y0)


def regions(art: str):
    img = rasterize(art)
    lab, sizes = label(img)
    outside = int(lab[1, 1])
    regs = []
    for rid in range(1, len(sizes)):
        if sizes[rid] < MIN_REGION:
            continue
        mask = lab == rid
        ys, xs = np.nonzero(mask)
        sx, sy = deepest(mask)
        regs.append({"id": rid, "area": sizes[rid], "cx": float(xs.mean()), "cy": float(ys.mean()),
                     "sx": sx, "sy": sy, "outside": rid == outside})
    regs.sort(key=lambda r: -r["area"])
    for i, r in enumerate(regs):
        r["n"] = i + 1
    return img, lab, regs


def hex2rgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)


def cmd_analyze(art: str):
    img, lab, regs = regions(art)
    (WORK / f"regions_{art}.json").write_text(json.dumps(regs), encoding="utf-8")
    S = 1600
    base = Image.open(WORK / f"ras_{art}.png").convert("RGB").resize((S, S), Image.LANCZOS)
    rng = np.random.default_rng(7)
    lut = np.zeros((lab.max() + 1, 3), np.uint8) + 255
    for r in regs:
        lut[r["id"]] = rng.integers(150, 250, 3)
    colr = Image.fromarray(lut[lab]).resize((S, S), Image.NEAREST)
    mul = Image.fromarray((np.asarray(colr).astype(float) * np.asarray(base).astype(float) / 255).astype(np.uint8))
    d = ImageDraw.Draw(mul)
    try:
        font = ImageFont.truetype("arial.ttf", 17)
    except Exception:
        font = ImageFont.load_default()
    k = S / N
    for r in regs:
        if r["area"] < 350 or r["outside"]:
            continue
        x, y = r["sx"] * k, r["sy"] * k
        t = str(r["n"])
        w = d.textlength(t, font=font)
        d.rectangle([x - w / 2 - 2, y - 11, x + w / 2 + 2, y + 11], fill=(255, 255, 255))
        d.text((x - w / 2, y - 10), t, fill=(200, 0, 0), font=font)
    out = WORK / f"numbered_{art}.png"
    mul.save(out)
    print(f"{art}: {len(regs)} vùng ≥{MIN_REGION}px, {sum(r['area'] >= 350 for r in regs)} vùng ≥350px cần khai màu")
    print("ảnh đánh số:", out)


def cmd_export(art: str, variant: str = ""):
    stem = f"{art}.{variant}" if variant else art      # biến thể chủ đề: colorways/<mã>.<chủ đề>.map.json → <mã>.<chủ đề>.json
    mp = CW_DIR / f"{stem}.map.json"
    if not mp.is_file():
        raise SystemExit(f"thiếu {mp} — chấm màu theo ảnh đánh số trước (analyze)")
    data = json.loads(mp.read_text(encoding="utf-8"))
    _, lab, regs = regions(art)
    by_n = {r["n"]: r for r in regs}
    colors = {}
    seeds = []
    for n, h in data["regions"].items():
        r = by_n.get(int(n))
        if r is None:
            raise SystemExit(f"không có vùng số {n}")
        colors[r["id"]] = hex2rgb(h)
        seeds.append([r["sx"], r["sy"], h.upper()])
    missing = [r["n"] for r in regs if r["id"] not in colors and not r["outside"] and r["area"] >= 350]
    if missing:
        print("⚠️ vùng ≥350px CHƯA có màu:", missing)
    out = {"art": art, "name": data["name"], "seeds": seeds, "tiny": {"rule": "inherit-darker", "amount": TINY_AMOUNT}}
    if data.get("outside"):                  # tranh KHÔNG khung: nền ngoài là một phần bức tranh (vd trời) → khai màu riêng
        r_out = next((r for r in regs if r["outside"]), None)
        if r_out is not None:
            out["outside"] = data["outside"].upper()
            out["outsideAt"] = [r_out["sx"], r_out["sy"]]
            colors[r_out["id"]] = hex2rgb(data["outside"])
    CW_DIR.mkdir(exist_ok=True)
    (CW_DIR / f"{stem}.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    # xem trước (vùng nhỏ chưa khai thừa hưởng màu quanh nó, đậm hơn)
    ink = np.array([62, 59, 71], float)
    for r in regs:
        if r["id"] in colors or r["outside"]:
            continue
        votes = {}
        for a in range(8):
            dx, dy = np.cos(a * np.pi / 4), np.sin(a * np.pi / 4)
            for dist in range(4, 60, 2):
                x, y = int(round(r["sx"] + dx * dist)), int(round(r["sy"] + dy * dist))
                if not (0 <= x < N and 0 <= y < N):
                    break
                l = int(lab[y, x])
                if l and l != r["id"] and l in colors:
                    votes[l] = votes.get(l, 0) + 1
                    break
        if votes:
            c = colors[max(votes, key=votes.get)]
            lum = .299 * c[0] + .587 * c[1] + .114 * c[2]
            colors[r["id"]] = c + ((np.array([255, 255, 255.]) if lum < 70 else ink) - c) * TINY_AMOUNT
    lut = np.zeros((lab.max() + 1, 3), np.uint8) + 255
    for rid, c in colors.items():
        lut[rid] = np.clip(c, 0, 255).astype(np.uint8)
    # ảnh mẫu cho format "peek": CHÍNH TRANH ĐÃ TÔ XONG (bộ màu chuẩn + nét), 520×520 — người chơi chạm vào vật nào thì lấy đúng màu vật đó
    lab_b = lab.copy()
    for _ in range(3):                                   # tràn màu xuống dưới nét (giống bản chạy) → không còn viền trắng cạnh nét
        z = lab_b == 0
        nb = np.zeros_like(lab_b)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            sh = np.roll(lab_b, (dy, dx), (0, 1))
            nb = np.where((nb == 0) & (sh > 0), sh, nb)
        lab_b = np.where(z, nb, lab_b)
    out_id = next((r["id"] for r in regs if r["outside"]), None)
    lut_ref = lut.copy()
    if out_id is not None and out_id not in colors:
        lut_ref[out_id] = (255, 255, 255)                # nền ngoài khung: giấy trắng (trừ tranh khai "outside")
    ref_lines = np.asarray(Image.open(WORK / f"ras_{art}.png").convert("RGB")).astype(float) / 255
    ref_rgb = (lut_ref[lab_b].astype(float) * ref_lines).astype(np.uint8)
    Image.fromarray(ref_rgb).resize((520, 520), Image.LANCZOS).save(CW_DIR / f"{stem}.ref.png", optimize=True)   # PNG: màu phẳng giữ đúng từng mã hex
    lines = np.asarray(Image.open(WORK / f"ras_{art}.png").convert("RGB")).astype(float) / 255
    prev = WORK / f"preview_{stem}.png"
    Image.fromarray((lut[lab].astype(float) * lines).astype(np.uint8)).resize((900, 900), Image.LANCZOS).save(prev)
    print(f"đã ghi {CW_DIR / (stem + '.json')} ({len(seeds)} seed) · xem trước (chưa bù viền): {prev}")


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4) or sys.argv[1] not in ("analyze", "export"):
        raise SystemExit(__doc__)
    if sys.argv[1] == "analyze":
        cmd_analyze(sys.argv[2])
    else:
        cmd_export(sys.argv[2], sys.argv[3] if len(sys.argv) == 4 else "")   # export <mã> [chủ đề]
