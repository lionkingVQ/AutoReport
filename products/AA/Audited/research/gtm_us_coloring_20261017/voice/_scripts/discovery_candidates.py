import csv, sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lexicon as L
sys.stdout.reconfigure(encoding="utf-8")
csv.field_size_limit(10_000_000)
BASE = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice/raw")
rows = []
for f in sorted((BASE / "rss_reviews_us_dated").glob("rss_dated_*_us.csv")):
    with f.open(encoding="utf-8-sig", newline="") as fh:
        rows.extend(csv.DictReader(fh))
SRC = re.compile(r"tik ?tok|instagram|\binsta\b|facebook|youtube|pinterest|reddit|snapchat|\breels?\b|influencer|youtuber|"
                 r"(recommended|recommend(ed)? by|told me about|heard about|heard of|found (it|this|the app|the game) (on|through|from|in|via|when|while|after)|saw (it|this|the app|the game) (on|in|while)|came across|stumbled|featured|app of the day|"
                 r"(a |my )?(friend|sister|brother|mom|mother|dad|daughter|son|cousin|aunt|coworker|therapist|doctor|teacher|counselor)\w* (told|recommended|showed|suggested|introduced|got me|gave me|has it|uses it|downloaded)|"
                 r"saw (an? )?(ad|add|advert|advertisement|commercial)|from (an? )?(ad|add|advert)|(ad|add|advert) (for|of) (this|the|your) (app|game))", re.I)
n = 0
for r in rows:
    t = L.norm(r["title"] + " . " + r["content"])
    m = SRC.search(t)
    if not m: continue
    n += 1
    s0 = max(0, m.start() - 90); s1 = min(len(t), m.end() + 110)
    print(f"{r['review_id'][-8:]} | {r['app']:9} {r['rating']}★ {r['updated'][:10]} | ...{t[s0:m.start()]}[[{t[m.start():m.end()]}]]{t[m.end():s1]}")
print("total candidates:", n)
