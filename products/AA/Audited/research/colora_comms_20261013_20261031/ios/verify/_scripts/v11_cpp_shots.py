"""V11 — Custom Product Page (?ppid=3459465c-...) của Colora: tải khung ảnh store CPP (iPhone + iPad), tính sha256, dựng bảng ghép có nhãn để MỞ XEM (T1).
Nguồn ppid: link trong bản tin beehiiv 2026-10-01 do kênh 'web' tìm thấy; ở đây chỉ kiểm lại bằng cách tải trang công khai.
usage: python -I -X utf8 v11_cpp_shots.py
Ghi: <MEDIA>/cpp/*.png, <verify>/v11_cpp_screens.csv, <verify>/v11_cpp_page.json
"""
import csv
import hashlib
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib as V  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

PPID = "3459465c-c00e-4233-88e8-c56a79ecfc96"
OUT = V.MEDIA / "cpp"
OUT.mkdir(parents=True, exist_ok=True)


def templates(sm, key):
    out = []
    for it in (sm.get(key) or {}).get("items", []):
        sc = it.get("screenshot") or {}
        out.append((sc.get("template"), sc.get("width"), sc.get("height")))
    return out


def dl(url, path):
    st, b = V.get(url, "en-US", tries=2, timeout=90, accept="image/*")
    if st == 200 and b:
        path.write_bytes(b)
    return st, b


def sheet(paths, labels, out, tile_w=700):
    ims = [Image.open(p).convert("RGB") for p in paths]
    ims = [im.resize((tile_w, int(im.height * tile_w / im.width))) for im in ims]
    h = max(im.height for im in ims) + 50
    W = tile_w * len(ims) + 20 * (len(ims) - 1)
    canvas = Image.new("RGB", (W, h), "white")
    d = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype("arial.ttf", 26)
    except Exception:  # noqa: BLE001
        font = ImageFont.load_default()
    x = 0
    for im, lb in zip(ims, labels):
        d.text((x + 4, 8), lb, fill="black", font=font)
        canvas.paste(im, (x, 50))
        x += tile_w + 20
    canvas.save(out)


def main():
    url = f"https://apps.apple.com/us/app/colora-adult-coloring-book/id{V.APP}?ppid={PPID}"
    st, b = V.get(url, "en-US", accept="text/html")
    page = V.parse_page(b.decode("utf-8", "replace"))
    sm = page["shelfMapping"]
    desc = ((sm.get("description") or {}).get("items") or [{}])[0].get("paragraph", {}).get("text", "")
    st2, b2 = V.get(f"https://apps.apple.com/us/app/colora-adult-coloring-book/id{V.APP}", "en-US", accept="text/html")
    page2 = V.parse_page(b2.decode("utf-8", "replace"))
    desc2 = (((page2.get("shelfMapping") or {}).get("description") or {}).get("items") or [{}])[0].get("paragraph", {}).get("text", "")
    parts = desc.split("\n\n", 1)
    parts2 = desc2.split("\n\n", 1)
    info = {
        "utc": V.utcnow(), "url": url, "http": st, "promo_cpp": parts[0], "promo_default": parts2[0],
        "rest_of_description_identical": (parts[1] if len(parts) > 1 else "") == (parts2[1] if len(parts2) > 1 else ""),
        "subtitle_cpp": (page.get("lockup") or {}).get("subtitle"), "subtitle_default": (page2.get("lockup") or {}).get("subtitle"),
        "ratings_cpp": (((sm.get("productRatings") or {}).get("items") or [{}])[0]).get("totalNumberOfRatings"),
    }
    rows = []
    for dev, key in (("iphone", "product_media_phone_"), ("ipad", "product_media_pad_")):
        for i, (tpl, w, h) in enumerate(templates(sm, key), 1):
            m = re.search(r"/v4/[0-9a-f]{2}/[0-9a-f]{2}/[0-9a-f]{2}/([0-9a-f-]{36})/([^/]+)/", tpl or "")
            uuid, name = (m.group(1), m.group(2)) if m else ("?", "?")
            # độ phân giải: iPhone gốc, iPad nửa kích thước để nhẹ
            if dev == "iphone":
                u = tpl.replace("{w}", str(w)).replace("{h}", str(h)).replace("{c}", "bb").replace("{f}", "png")
            else:
                u = tpl.replace("{w}", str(w // 2)).replace("{h}", str(h // 2)).replace("{c}", "bb").replace("{f}", "png")
            p = OUT / f"cpp_{dev}_{i:02d}_{name.rsplit('-', 1)[0]}.png"
            s2, bb = dl(u, p)
            rows.append({"device": dev, "index": i, "original_name": name, "asset_uuid": uuid, "http": s2, "bytes": len(bb),
                         "sha256": hashlib.sha256(bb).hexdigest() if bb else "", "local_file": str(p.relative_to(V.AA)), "url": u})
            print(dev, i, name, s2, len(bb), flush=True)
            time.sleep(1.0)
    V.write_csv(V.VERIFY / "v11_cpp_screens.csv", rows)
    (V.VERIFY / "v11_cpp_page.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    # bảng ghép: 2 ảnh / bảng
    for dev in ("iphone", "ipad"):
        rr = [r for r in rows if r["device"] == dev and r["http"] == 200]
        for k in range(0, len(rr), 2):
            grp = rr[k:k + 2]
            sheet([V.AA / g["local_file"] for g in grp], [f"CPP {dev} #{g['index']:02d} {g['original_name']}" for g in grp],
                  OUT / f"sheet_cpp_{dev}_{grp[0]['index']:02d}-{grp[-1]['index']:02d}.png")
    print(json.dumps(info, ensure_ascii=False)[:800])


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
