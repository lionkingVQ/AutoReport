"""Kiểm spec store + alpha cho toàn bộ i18n_out (apple_iphone, apple_ipad, play_phone, play_tablet)."""
import subprocess, sys, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
V = HERE.parents[3] / "scripts" / "aso-screenshot" / "validate_store_image.py"
MAP = {"apple_iphone": ("apple", "iphone69"), "apple_ipad": ("apple", "ipad13"), "play_phone": ("play", "phone")}
bad = n = 0
for var, (store, dev) in MAP.items():
    for f in sorted((HERE / "i18n_out" / var).glob("*/*.png")):
        n += 1
        r = subprocess.run([sys.executable, str(V), "--store", store, "--device", dev, "--in", str(f)], capture_output=True, text=True, encoding="utf-8", errors="replace")
        try:
            j = json.loads(r.stdout)
            ok, flags = j.get("ok"), j.get("flags")
        except Exception:
            ok, flags = False, r.stdout[-200:] + r.stderr[-200:]
        if not ok or flags:
            bad += 1; print("BAD", var, f.parent.name, f.name, ok, flags)
print(f"{n} ảnh, lỗi/cờ: {bad}")
