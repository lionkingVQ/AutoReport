"""Lay anh chup man hinh (iPhone) cua trang mac dinh va trang CPP, tai ve, ghep bang de XEM; so mo ta (description) giua hai ban.
Chay: python -X utf8 -I cpp_media.py   (doc file da luu cua cpp_compare.py; chi tai anh cong khai tu mzstatic)
"""
import difflib
import json
import re
import sys
from io import BytesIO
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402


def load(tag):
    p = next((W.RAW / "site").glob(f"apps.apple.com_us_app_colora-adult-coloring-book_id6755427681*cpp_{tag}__200.*"))
    t = p.read_text(encoding="utf-8", errors="replace")
    m = re.search(r'<script type="application/json" id="serialized-server-data">(.*?)</script>', t, re.S)
    return json.loads(m.group(1))["data"][0]["data"]["shelfMapping"]


def templates(o, out):
    if isinstance(o, dict):
        if "template" in o and isinstance(o["template"], str) and "mzstatic" in o["template"]:
            out.append((o["template"], o.get("width"), o.get("height")))
        for v in o.values():
            templates(v, out)
    elif isinstance(o, list):
        for v in o:
            templates(v, out)


def text_of(o):
    return json.dumps(o, ensure_ascii=False)


res = {}
for tag in ("default", "cpp_nl_20261001"):
    sm = load(tag)
    tp = []
    templates(sm["product_media_phone_"], tp)
    seen, uniq = set(), []
    for t, w, h in tp:
        if t not in seen:
            seen.add(t)
            uniq.append((t, w, h))
    res[tag] = {"phone_templates": uniq, "description": sm["description"]}
    print(tag, "phone screenshot templates:", len(uniq))
    for t, w, h in uniq:
        print("   ", w, h, t[:150])
    # tai anh
    ims = []
    for i, (t, w, h) in enumerate(uniq[:10]):
        url = t.replace("{w}", "392").replace("{h}", "848").replace("{c}", "bb").replace("{f}", "jpg")
        try:
            r = requests.get(url, headers={"User-Agent": W.UAS["chrome"]}, timeout=45)
            im = Image.open(BytesIO(r.content)).convert("RGB")
            ims.append(im)
            (W.RAW / "cpp").mkdir(parents=True, exist_ok=True)
            im.save(W.RAW / "cpp" / f"{tag}_phone_{i + 1:02d}.jpg")
        except Exception as e:  # noqa: BLE001
            print("   dl fail", i, type(e).__name__, str(e)[:80])
    if ims:
        w0, h0 = ims[0].size
        sheet = Image.new("RGB", (w0 * len(ims), h0 + 18), (255, 255, 255))
        dr = ImageDraw.Draw(sheet)
        for i, im in enumerate(ims):
            sheet.paste(im.resize((w0, h0)), (i * w0, 18))
            dr.text((i * w0 + 4, 3), f"{tag} #{i + 1}", fill=(0, 0, 0))
        out = W.RAW / "cpp" / f"{tag}_phone_sheet.png"
        sheet.save(out)
        print("   sheet:", out, sheet.size)

# so mo ta
def desc_text(d):
    return text_of(d)

da, db = res["default"]["description"], res["cpp_nl_20261001"]["description"]
sa, sb = desc_text(da), desc_text(db)
print("description len:", len(sa), len(sb))
for ln in difflib.unified_diff(sa.replace("\\n", "\n").splitlines(), sb.replace("\\n", "\n").splitlines(), "default", "cpp", lineterm="", n=0):
    print(ln[:300])
