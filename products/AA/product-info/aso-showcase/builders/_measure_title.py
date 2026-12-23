"""Đo bề rộng từng dòng của tiêu đề Search Result khi tách 2 dòng, ở cỡ chữ F, cho mọi bộ chữ."""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit  # noqa: E402

F = int(sys.argv[1]) if len(sys.argv) > 1 else 340
d = json.load(open(HERE / "copy_deck_i18n.json", encoding="utf-8"))["decks"]
rows = {k: next(x for x in v if x["n"] == 1)["title"] for k, v in d.items()}
css = kit.css("search", dict(kit.DEV["search"], h1=F))
doc = (f'<!doctype html><html><head><meta charset="utf-8"><style>{css} h1{{position:static;width:auto;display:inline-block;white-space:nowrap;text-align:center}} '
       f'.w{{position:absolute;left:0;top:0}}</style></head><body>')
for i, (k, t) in enumerate(rows.items()):
    doc += f'<div class="w" data-k="{k}"><h1>{t}</h1></div>'
doc += '</body></html>'
f = HERE / "_measure_title.htm"
f.write_text(doc, encoding="utf-8")
JS = '''() => [...document.querySelectorAll('.w')].map(w => { const h = w.querySelector('h1'); const r = h.getBoundingClientRect();
  const rg = document.createRange(); const walker = document.createTreeWalker(h, NodeFilter.SHOW_TEXT); let n; const rects = [];
  while (n = walker.nextNode()) { rg.selectNodeContents(n); for (const q of rg.getClientRects()) rects.push([Math.round(q.left), Math.round(q.top), Math.round(q.width), Math.round(q.height)]); }
  return {k: w.dataset.k, w: Math.round(r.width), h: Math.round(r.height), rects}; })'''
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 3840, "height": 2560})
    pg.goto(f.as_uri())
    pg.wait_for_timeout(900)
    res = pg.evaluate(JS)
    b.close()
f.unlink()
for r in res:
    print(r["k"], "block", r["w"], "x", r["h"], r["rects"])
