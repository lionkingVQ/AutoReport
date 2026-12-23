"""QA bộ Giáng sinh: (1) validate_store_image cho 12 ảnh, (2) analyze_image_palette (engine đo màu của art-director) → qa_report.json"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
BRAND = ["#AE61E5", "#A273E5", "#F2EFF3", "#3E3B47", "#F084A4", "#914D4E", "#9EC582", "#B88D6D", "#F3A8AD", "#FFE5E4", "#667057", "#F59F84", "#C0B2E3"]
DEV = {"ipad": ("ipad13", 2064, 2752), "iphone": ("iphone69", 1290, 2796)}
NAMES = ["1_hook", "2_palette", "3_color-peek", "4_brushes", "5_cozy-pages", "6_closer"]
rep = {}
for dev, (store_dev, w, h) in DEV.items():
    for n in NAMES:
        f = HERE / "set4" / dev / f"{n}.png"
        r = subprocess.run([sys.executable, str(REPO / "scripts/aso-screenshot/validate_store_image.py"), "--in", str(f), "--store", "apple", "--device", store_dev],
                           capture_output=True, text=True, encoding="utf-8")
        try:
            v = json.loads(r.stdout)
        except Exception:
            v = {"ok": False, "raw": r.stdout[-200:] + r.stderr[-200:]}
        out = HERE / f"qa_{dev}_{n}.json"
        subprocess.run([sys.executable, str(REPO / "scripts/analyze_image_palette.py"), "--image", str(f), "--brand-hex", *BRAND, "--context", "creative", "--out", str(out)],
                       capture_output=True, text=True, encoding="utf-8")
        a = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
        rep[f"{dev}/{n}"] = {"store_ok": v.get("ok"), "px": v.get("px"), "mode": v.get("mode"), "flags": v.get("flags"), "palette_keys": list(a.keys())[:12]}
        if a:
            rep[f"{dev}/{n}"]["analysis"] = {k: a[k] for k in a if k in ("verdict", "rules", "scores", "summary", "harmony", "garish", "delta_e_palette", "lightness")}
        print(dev, n, "store_ok=", v.get("ok"), v.get("px"), v.get("mode"), v.get("flags"))
(HERE / "qa_report.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
