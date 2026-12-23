import json, sys, time, urllib.request, urllib.parse, pathlib, urllib.error
sys.stdout.reconfigure(encoding="utf-8")
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice/raw/itunes")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
def get(url, tries=5):
    last = None
    for a in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}"
            time.sleep(4*(a+1))
        except Exception as e:
            last = repr(e)
            time.sleep(3*(a+1))
    print("FAILED", url, last)
    return None

terms = ["Colora coloring", "Happy Color color by number", "Zen Color", "Paint by Number Coloring Games Oakever",
         "Finch self care pet", "Calm sleep meditation", "Headspace meditation"]
for t in terms:
    q = urllib.parse.quote(t)
    d = get(f"https://itunes.apple.com/search?term={q}&country=us&entity=software&limit=8")
    if d is None: continue
    (OUT / ("search_" + t.replace(" ", "_") + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\nSEARCH:", t)
    for r in d.get("results", [])[:8]:
        print("   ", r.get("trackId"), "|", r.get("trackName"), "|", r.get("sellerName"), "|", r.get("bundleId"), "|", r.get("userRatingCount"), r.get("averageUserRating"))
    time.sleep(2.5)
