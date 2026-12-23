import re, json, sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
D = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice/raw/store_pages")
f = sorted(D.glob("Lake_*"))[0]
h = f.read_text(encoding="utf-8")
m = re.search(r'<script type="application/json" id="serialized-server-data">(.*?)</script>', h, re.S)
print("found serialized:", bool(m))
if m:
    j = json.loads(m.group(1))
    print(type(j), list(j.keys())[:10] if isinstance(j, dict) else len(j))
    s = json.dumps(j, ensure_ascii=False)
    print(len(s))
    for kw in ["subtitle", "In-App Purchases", "inAppPurchases", "promotionalText", "ratingCount", "descriptionHtml", "tagline", "inAppPurchase"]:
        idxs = [m_.start() for m_ in re.finditer(kw, s)]
        print(kw, len(idxs), s[max(0, idxs[0]-100): idxs[0]+500].replace("\n", " ") if idxs else "")
        print("---")
for mm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
    print("LD:", mm.group(1)[:1800])
# meta description
for mm in re.finditer(r'<meta[^>]+name="description"[^>]*>', h):
    print("META:", mm.group(0)[:600])
for mm in re.finditer(r'<h2[^>]*subtitle[^>]*>(.*?)</h2>', h, re.S):
    print("H2 subtitle:", mm.group(1)[:300])
