"""So sanh trang chu theo User-Agent (chrome / iphone / curl): tai lai co luu rieng tung UA roi diff."""
import difflib, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W
home = {}
for ua in ("chrome", "iphone", "curl"):
    r = W.fetch("https://getcolora.com/", label="ua-variant", ua=ua)
    home[ua] = r["text"]
    print(ua, r["status"], len(r["content"]), r["sha"][:16], r["saved"])
    time.sleep(0.5)
a, b = home["chrome"].splitlines(), home["iphone"].splitlines()
print("--- diff chrome -> iphone")
for ln in difflib.unified_diff(a, b, "chrome", "iphone", lineterm="", n=0):
    print(ln[:300])
print("chrome==curl:", home["chrome"] == home["curl"])
