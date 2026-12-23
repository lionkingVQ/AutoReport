"""Doc trang Amazon cua sach Spooky Nights (qua mybook.to) va tim 'Winter Cuties' / ngay xuat ban / sach khac cua Didi Plums."""
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

r = W.fetch("https://mybook.to/spookynights", label="amazon-spooky", ua="chrome", timeout=60, tag="amz_spooky")
t = r["text"]
print(r["status"], r["final_url"][:100], len(t))
plain = re.sub(r"\s+", " ", re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", t, flags=re.S))
for kw in ("Publication date", "Print length", "Winter Cuties", "Best Sellers Rank", "Date First Available", "Publisher", "Language"):
    for m in list(re.finditer(re.escape(kw), plain))[:2]:
        print("  [%s] ...%s" % (kw, plain[max(0, m.start() - 60):m.end() + 140]))
time.sleep(2)
# tim kiem sach cua Didi Plums tren Amazon (1 lan, neu bi chan thi ghi lai)
r2 = W.fetch("https://www.amazon.com/s?k=Didi+Plums+coloring+book", label="amazon-search", ua="chrome", timeout=60, tag="amz_search")
t2 = r2["text"]
print("search:", r2["status"], len(t2), re.findall(r"<title[^>]*>(.*?)</title>", t2, re.S | re.I)[:1])
titles = re.findall(r'<span class="a-size-medium a-color-base a-text-normal">([^<]+)</span>', t2)
print("results:", titles[:15])
print("Winter Cuties in search:", "Winter Cuties" in t2)
