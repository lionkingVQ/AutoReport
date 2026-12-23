"""Tải + đọc trang Data safety CÔNG KHAI của app.getcolora.android (hl=en gl=us) và rút danh mục dữ liệu "được chia sẻ" / "được thu thập" cùng mục đích.
Do nhà phát triển TỰ KHAI trên Google Play (không phải kiểm toán độc lập).
Ghi: media/play/raw/app.getcolora.android_datasafety_en_us.page.txt ; <play>/play_data_safety_en_us_20261103.json
usage: python -I -X utf8 parse_data_safety.py
"""
import json
import pathlib
import re
from datetime import datetime, timezone

import requests

HERE = pathlib.Path(__file__).resolve().parent
PLAY_DIR = HERE.parent
AA_ROOT = HERE.parents[4]
RAW = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "raw"
PKG = "app.getcolora.android"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")

url = f"https://play.google.com/store/apps/datasafety?id={PKG}&hl=en&gl=us"
r = requests.get(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}, timeout=45)
(RAW / f"{PKG}_datasafety_en_us.page.txt").write_bytes(r.content)
fetched = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

blocks = {}
for m in re.finditer(r"AF_initDataCallback\(\{key: '(ds:\d+)', hash: '(\d+)', data:(.*?), sideChannel: \{\}\}\);</script>", r.text, re.S):
    try:
        blocks[m.group(1)] = json.loads(m.group(3))
    except Exception:  # noqa: BLE001
        pass


def g(o, *path, default=None):
    for p in path:
        try:
            o = o[p]
        except (IndexError, KeyError, TypeError):
            return default
        if o is None:
            return default
    return o


app = None
for b in blocks.values():
    if g(b, 1, 3, "12", 0, 0) == PKG or g(b, 1, 3, 12, 0, 0) == PKG:
        app = b
        break
sec = g(app, 1, 2, 1, "138") or {}
out = {"url": url, "http": r.status_code, "fetched_at_utc": fetched, "self_declared_by_developer": True,
       "shared": [], "collected": [], "security": []}
for idx, label in ((0, "shared"), (1, "collected")):
    for cat in (g(sec, 4, idx, 0) or []):
        out[label].append({
            "category": g(cat, 0, 1, default=""),
            "types": [{"type": g(t, 0, default=""), "purposes": g(t, 2, default="")} for t in (g(cat, 4) or [])],
        })
for s in (g(sec, 9, 2) or []):
    out["security"].append({"statement": g(s, 1, default=""), "detail": g(s, 2, 1, default="")})
(PLAY_DIR / "play_data_safety_en_us_20261103.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("http", r.status_code, "| shared categories:", [c["category"] for c in out["shared"]])
print("collected categories:", [c["category"] for c in out["collected"]])
print("security:", [s["statement"] for s in out["security"]])
