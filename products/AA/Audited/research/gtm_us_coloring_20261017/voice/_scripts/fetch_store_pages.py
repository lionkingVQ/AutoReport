import json, sys, time, urllib.request, pathlib, urllib.error, re, html
sys.stdout.reconfigure(encoding="utf-8")
BASE = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice/raw")
OUT = BASE / "store_pages"; OUT.mkdir(exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
IDS = {"Lake":"1183717726","Pigment":"1062006344","Infinity":"6752579720","ColorPop":"1517805311","Recolor":"1027352017","Colorfy":"1009442510",
       "CozyHome":"6741319460","ColorGoods":"6745823845","Colora":"6755427681","HappyColor":"1407852246","ZenColor":"1557392270",
       "PixelArt":"1274972321","PaintByNumber":"1420058690","Finch":"1528595748","Calm":"571800810","Headspace":"493145008"}
def get(url, tries=4):
    last=None
    for a in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language":"en-US,en;q=0.9"})
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read().decode("utf-8","replace")
        except urllib.error.HTTPError as e:
            last=f"HTTP {e.code}"; time.sleep(4*(a+1))
        except Exception as e:
            last=repr(e); time.sleep(3*(a+1))
    print("FAILED", url, last); return None
# lookup API in batches (full metadata)
ids = ",".join(IDS.values())
d = get(f"https://itunes.apple.com/lookup?id={ids}&country=us&entity=software")
if d:
    (BASE/"itunes"/"lookup_all16.json").write_text(d, encoding="utf-8")
    j = json.loads(d); print("lookup results:", j.get("resultCount"))
# store web pages
for name, i in IDS.items():
    h = get(f"https://apps.apple.com/us/app/id{i}")
    if h:
        (OUT/f"{name}_{i}.html").write_text(h, encoding="utf-8")
        print(name, i, len(h))
    time.sleep(1.2)
