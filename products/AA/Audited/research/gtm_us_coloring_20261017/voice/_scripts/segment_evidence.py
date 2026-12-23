"""Audience-proxy markers in the US RSS review sample (heuristic, low recall) -> raw/segment_evidence.csv + printed table."""
import csv, sys, pathlib, re, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lexicon as L
sys.stdout.reconfigure(encoding="utf-8")
csv.field_size_limit(10_000_000)
VOICE = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice")
R = lambda p: re.compile(p, re.I)
MK = {
 "adult_life_marker": R(r"\bmy (husband|wife|job|boss|work|coworkers?|grandkids|grandchildren|retirement|doctor|therapist|surgery|mortgage|commute|bp|blood pressure)\b|\bi'?m (a )?(retired|nurse|teacher|mom|mother|grandma|grandmother|grandpa|veteran|caregiver|widow\w*|senior)\b|at my age|senior citizen|\belderly\b|\bmy (20s|30s|40s|50s|60s|70s|80s)\b|\bin my (20s|30s|40s|50s|60s|70s|80s)\b|menopaus\w*|\bretired\b|\bretirement\b|\bcaregiver\b|fibromyalgia|arthritis|\bchemo\b|\bcancer\b|\bsurgery\b|recovering|widow\w*|stressful job|after work|before work|lunch break|on my break"),
 "older_adult_marker": R(r"\bgrand(ma|mother|pa|father)\b|\bi'?m (a )?(grandma|grandmother|grandpa|retired|senior)\b|at my age|senior citizen|\belderly\b|\bmy (60s|70s|80s)\b|in my (60s|70s|80s)\b|\bretired\b|\bretirement\b|nursing home|assisted living|arthritis|great[- ]grand"),
 "youth_explicit_marker": R(r"\bi'?m (a )?(kid|child|little (girl|boy)|teen\w*|(\d|1[0-7]) ?(yrs?|years?)[- ]?old|(\d|1[0-7]) ?yo\b|in (\d+(st|nd|rd|th)|middle|elementary|high) ?(grade|school))|\bi am (a )?(kid|child|little (girl|boy)|teen\w*|(\d|1[0-7]) ?(yrs?|years?)[- ]?old)|\b(\d|1[0-7]) ?(yrs?|years?)[- ]?old\b|\b(my )?(mom|mother|dad|father|parents?) (made|let|put|bought|paid|said|won'?t|wouldn'?t|had to|doesn'?t let|didn'?t let|put in|typed|entered)\b|\bwhen i was (little|younger|a kid|a child)\b|\bsince i was (a )?(kid|little|child|young)\b|\bmy (teacher|class|school|recess)\b|\bi'?m (so )?(broke|poor)\b|\ballowance\b"),
 "youth_slang_marker": R(r"\b(bestie|slay|rizz|skibidi|sigma|fr fr|no cap|bruh|bsfr|ngl|tbh|idk|omg|lmao|pls|plz|bc|ily|periodt|lowkey|highkey|goated|mid af|js)\b"),
 "mental_health_selfcare": R(r"\badhd\b|\banxi\w+|\bptsd\b|depress\w*|\bpanic\b|autis\w+|\bocd\b|\bbipolar\b|mental health|\btherap\w+|\bcop(e|ing)\b|self[- ]care|\bgrounding\b|\btrauma\w*|burn[- ]?out|overwhelm\w*|migraine\w*|chronic (pain|illness)|insomnia"),
 "sleep_bedtime": L.THEMES["usage_bedtime_night"],
 "stress_relief_general": R(r"relax\w*|\bstress\w*|de-?stress|unwind|decompress|calm\w*|peace\w*|sooth\w*"),
 "time_filler_boredom": R(r"\bbored\b|boredom|pass(ing)? the time|kill(ing)? time|waiting (room|for)|on (the )?(plane|flight|bus|train)|road trip|car ride|down ?time|free time|spare time|\bbreak\b|doomscroll\w*|instead of (scrolling|social media|tiktok|my phone)"),
 "ipad_pencil": R(r"apple ?pencil|\bipad\b|ipad ?pro|\bstylus\b|\btablet\b"),
 "craft_physical_bridge": R(r"colou?red pencils?|alcohol markers?|\bohuhu\b|\bcopic\b|prismacolor|\bcrayons?\b|paper (coloring|books?)|coloring books? (i|that i|for adults)|adult coloring books?|physical (coloring )?books?|real paper|pen and paper|\bmarkers?\b|watercolou?r|\bcraft\w*|hobby|hobbies|\bartist\b|i (draw|paint|sketch|color)\b.{0,20}(paper|real|physical)|procreate|ibis ?paint|sketchbook"),
 "cozy_aesthetic_cute": R(r"\bcozy\b|\bcosy\b|\baesthetic\b|\bpastel\b|\bkawaii\b|\bcute\b|\badorable\b|\bhygge\b|\bwholesome\b|\bcottagecore\b|\bcomfy\b"),
 "social_community": L.THEMES["community_sharing_social"],
 "price_sensitive_free_only": R(r"can'?t afford|cannot afford|don'?t have (the )?money|no money|too (poor|broke)|\bbroke\b|\bpoor\b|on a (fixed|budget)|fixed income|(i|we) (don'?t|do not|can'?t) (want to |wanna )?pay|free (only|version only)|only free|without paying|never (paid|pay)|stay free|as long as it'?s free"),
 "ad_tolerant_accepts_ads": R(r"(don'?t|do not|doesn'?t) mind (the )?ads?|(ads?|adds) (are|is) (fine|ok|okay|worth it|not (bad|a problem|too bad))|(understand|get|know) (that )?(ads?|they need)|watch(ing)? (a |an |the )?(ad|video)s? (is |are )?(fine|ok|okay|worth|to (color|unlock|use))|(ads?|adds) (help|pay for)|ads keep (it|the app|the game) free|fair (trade|deal)"),
 "pays_and_happy": R(r"(i|we) (happily|gladly|willingly) (pay|paid|subscribe\w*)|(subscribed|subscription|premium|paid (for )?(the )?(year|annual|yearly|monthly)).{0,40}(worth|love|great|happy|no regrets|best)|worth (every penny|the (price|money|subscription|cost))|(been|am) (a )?(paying|paid|premium|subscri\w+) (member|subscriber|user|customer)|lifetime (member|subscription|purchase)"),
}
rows = []
for f in sorted((VOICE / "raw" / "rss_reviews_us_dated").glob("rss_dated_*_us.csv")):
    with f.open(encoding="utf-8-sig", newline="") as fh:
        rows.extend(csv.DictReader(fh))
GROUPS = {"G1": ["Lake", "Pigment", "Infinity", "ColorPop", "Recolor", "Colorfy", "CozyHome", "ColorGoods", "Colora"], "G2": ["HappyColor", "ZenColor", "PixelArt", "PaintByNumber"], "G3": ["Finch", "Calm", "Headspace"]}
def grp(a): return next(g for g, l in GROUPS.items() if a in l)
tab = collections.defaultdict(lambda: collections.Counter())
n_app = collections.Counter(); n_app_long = collections.Counter()
for r in rows:
    t = L.norm(r["title"] + " . " + r["content"]); app = r["app"]; s = int(r["rating"])
    nw = len(t.split())
    n_app[app] += 1
    if nw >= 25: n_app_long[app] += 1
    for k, p in MK.items():
        if p.search(t):
            tab[app][k] += 1
            if nw >= 25: tab[app][k + "__long"] += 1
    if s >= 4: tab[app]["n_4_5"] += 1
    tab[app]["words_sum"] += nw
out = []
keys = list(MK.keys())
print(f"{'app':13} {'n':>4} {'avgW':>5} " + " ".join(f"{k[:11]:>11}" for k in keys))
for app in [a for g in GROUPS.values() for a in g]:
    n = n_app[app]
    cells = [100 * tab[app][k] / n for k in keys]
    print(f"{app:13} {n:4} {tab[app]['words_sum']/n:5.1f} " + " ".join(f"{c:10.1f}%" for c in cells))
    out.append({"app": app, "group": grp(app), "n_reviews": n, "avg_words": round(tab[app]["words_sum"] / n, 1), **{k + "_n": tab[app][k] for k in keys}, **{k + "_pct": round(100 * tab[app][k] / n, 1) for k in keys}})
# group totals (coloring apps G1+G2)
for gname, apps in (("G1+G2 coloring", GROUPS["G1"] + GROUPS["G2"]), ("G3 wellness", GROUPS["G3"])):
    n = sum(n_app[a] for a in apps)
    cells = [100 * sum(tab[a][k] for a in apps) / n for k in keys]
    print(f"{gname:13} {n:4} {'':5} " + " ".join(f"{c:10.1f}%" for c in cells))
    out.append({"app": gname, "group": gname, "n_reviews": n, **{k + "_n": sum(tab[a][k] for a in apps) for k in keys}, **{k + "_pct": round(100 * sum(tab[a][k] for a in apps) / n, 1) for k in keys}})
with (VOICE / "raw" / "segment_evidence.csv").open("w", encoding="utf-8-sig", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
