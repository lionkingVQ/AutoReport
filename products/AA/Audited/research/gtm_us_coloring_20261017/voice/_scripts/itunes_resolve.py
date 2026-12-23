import json, sys, time, urllib.request, urllib.parse, pathlib
sys.stdout.reconfigure(encoding="utf-8")
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice/raw/itunes")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8", "replace"))

# 1) lookup by known ids
known = {"Lake":"1183717726","Pigment":"1062006344","Infinity Coloring Book":"6752579720","Color Pop":"1517805311"}
for name, i in known.items():
    d = get(f"https://itunes.apple.com/lookup?id={i}&country=us&entity=software")
    (OUT / f"lookup_{i}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    for r in d.get("results", []):
        print("LOOKUP", name, "|", r.get("trackId"), "|", r.get("trackName"), "|", r.get("sellerName"), "|", r.get("bundleId"), "|", r.get("userRatingCount"), r.get("averageUserRating"), "|", r.get("primaryGenreName"))
    time.sleep(0.5)

# 2) search for the rest
terms = ["Recolor coloring book", "Colorfy coloring", "Cozy Home coloring", "Color Goods", "Colora coloring",
         "Happy Color color by number", "Zen Color", "Pixel Art Colour by Numbers Easybrain", "Paint by Number Coloring Games",
         "Finch self care pet", "Calm sleep meditation", "Headspace meditation"]
for t in terms:
    q = urllib.parse.quote(t)
    d = get(f"https://itunes.apple.com/search?term={q}&country=us&entity=software&limit=8")
    (OUT / ("search_" + t.replace(" ", "_") + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\nSEARCH:", t)
    for r in d.get("results", [])[:8]:
        print("   ", r.get("trackId"), "|", r.get("trackName"), "|", r.get("sellerName"), "|", r.get("bundleId"), "|", r.get("userRatingCount"), r.get("averageUserRating"))
    time.sleep(0.6)
