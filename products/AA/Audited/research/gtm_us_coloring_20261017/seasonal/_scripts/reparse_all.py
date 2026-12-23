"""Re-parse every saved Wayback page (.page.txt) with the current parser (no network)."""
import glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fetch_apps import parse_page  # noqa

BASE = os.path.abspath(os.path.join(HERE, ".."))
n = ok = 0
for f in sorted(glob.glob(os.path.join(BASE, "raw", "wayback", "*.page.txt"))):
    n += 1
    try:
        pg = parse_page(f)
    except Exception as e:  # noqa
        pg = {"error": repr(e)}
    if "error" not in pg:
        ok += 1
    json.dump(pg, open(f.replace(".page.txt", ".parsed.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("reparsed", n, "ok", ok)
