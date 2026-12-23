"""Doc sitemap.xml cua didiplums.beehiiv.com: liet ke moi URL + lastmod."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W
files = sorted((W.RAW / "site").glob("didiplums.beehiiv.com_sitemap.xml*"))
print(files)
t = files[-1].read_text(encoding="utf-8")
items = re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", t)
print(len(items))
for u, m in sorted(items, key=lambda x: x[1], reverse=True):
    print(m, u)
