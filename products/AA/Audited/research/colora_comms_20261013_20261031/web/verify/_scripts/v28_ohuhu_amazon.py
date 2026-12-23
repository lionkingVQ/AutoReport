"""v28: (1) didiplums.com/ohuhu — chu thich han nop/ngay; (2) trang tac gia Amazon (so ASIN, co 'Winter Cuties' khong) bang 1-2 duong khac nhau;
(3) colors.didiplums.com chip/text; (4) newsletter.didiplums.com text."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

res = {"read_utc": vlib.now_utc()}
r = vlib.fetch("https://www.didiplums.com/ohuhu", label="v28_ohuhu", ua="chrome126", tag="ohuhu")
flat = re.sub(r"\s+", " ", vlib.html_text(r["text"]))
res["ohuhu"] = {"status": r["status"], "hits": {k: [m.group(0) for m in re.finditer(k, flat)][:4] for k in
                                               (r"Enter by [A-Z][a-z]+ \d+", r"Key dates[^.]{0,80}", r"September \d+\s*[-–]\s*[A-Za-z]* ?\d+", r"Winners? [^.]{0,80}", r"No AI[^.]{0,60}", r"\bColora\b")}}
print("ohuhu", r["status"], res["ohuhu"]["hits"])

# Amazon author page: 2 duong (trang tac gia + tim kiem)
for tag, url in [("author", "https://www.amazon.com/stores/Didi-Plums/author/B0DCT753WV"),
                 ("author_alt", "https://www.amazon.com/Didi-Plums/e/B0DCT753WV"),
                 ("search_wc", "https://www.amazon.com/s?k=didi+plums+winter+cuties"),
                 ("mybook_spooky", "https://mybook.to/spookynights")]:
    rr = vlib.fetch(url, label="v28_" + tag, ua="chrome126", tag=tag, timeout=60)
    t = rr["text"]
    asins = sorted(set(re.findall(r"/dp/([A-Z0-9]{10})", t)))
    res[tag] = {"status": rr["status"], "bytes": len(rr["content"]), "n_asin": len(asins), "winter_cuties": len(re.findall(r"Winter Cuties", t, re.I)),
                "title": (re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I).group(1).strip()[:120] if re.search(r"<title", t, re.I) else None),
                "error": rr["error"][:100]}
    print(tag, rr["status"], len(rr["content"]), "ASIN:", len(asins), "WinterCuties:", res[tag]["winter_cuties"], res[tag]["title"])
(vlib.VERIFY / "v28_ohuhu_amazon.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
