"""Second-level 'app-talk' narrowing of reddit_filtered_posts.csv (output of repo reddit_voice_filter.py) + auto pre-labels, for MANUAL coding.
Writes raw/reddit_app_talk_candidates.csv and prints compact lines for reading.
usage: reddit_prefilter.py [--top N] [--print-from I --print-to J]
"""
import csv, sys, pathlib, re, argparse, datetime as dt, collections
sys.stdout.reconfigure(encoding="utf-8")
csv.field_size_limit(20_000_000)
VOICE = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice")
DS = pathlib.Path(r"D:/eUp Workspace/arch/Raw Data/Social Data/research_voice/art/gtm_us_coloring_20261017")
ap = argparse.ArgumentParser(); ap.add_argument("--print-from", type=int, default=-1); ap.add_argument("--print-to", type=int, default=-1); ap.add_argument("--chars", type=int, default=230)
a = ap.parse_args()
R = lambda p: re.compile(p, re.I)
NAMED = {"Lake": R(r"\blake\b(?= (app|coloring|is|was|has|for|on|vs|and|or|ipad|subscription)|\.|,)"), "Pigment": R(r"\bpigment\b(?= (app|coloring|is|was|has|for|on|vs|and|or|ipad|subscription)|\.|,)"),
         "Recolor": R(r"\brecolor\b"), "Colorfy": R(r"\bcolorfy\b"), "Color Pop": R(r"color ?pop\b"), "Happy Color": R(r"happy ?colou?r"), "Zen Color": R(r"zen ?colou?r"),
         "Colora": R(r"\bcolora\b"), "Cozy Home": R(r"cozy home"), "Color Goods": R(r"color ?goods"), "Paint by Number": R(r"paint(ing)? by number"), "Pixel Art": R(r"pixel ?art"),
         "Procreate": R(r"procreate"), "Tayasui": R(r"tayasui"), "Bobbie Goods": R(r"bobbie goods"), "Ibis Paint": R(r"ibis ?paint"), "Fable/other": R(r"\bcolorscape\b|\bcolor ?by ?number\b app|\bcolour ?by ?number\b")}
APPTALK = R(r"\bapps?\b|app store|play store|\bios\b|\bandroid\b|subscription|paywall|premium|free trial|\bipad\b|apple pencil|download\w*")
COLOR = R(r"colou?ring|color by number|colour by number|paint by number|coloring book|coloring page|coloring app|adult coloring")
EVAL = R(r"recommend\w*|best (coloring|app)|looking for|any (good )?(coloring )?apps?|suggest\w*|alternative|worth (it|the)|review|which app|what app|favorite app|\bvs\b|better than|compared|switch\w*|tired of|sick of|cancel\w*|scam|ads\b|too (expensive|many)|free (version|trial)|subscri\w+")
MOTIV = {"stress_anxiety": R(r"stress\w*|anxi\w+|panic|overwhelm\w*|burn[- ]?out|depress\w*|trauma|mental health|\bptsd\b"), "sleep_bedtime": R(r"\bsleep\w*|bed ?time|before bed|insomnia|night"),
         "relax_calm": R(r"relax\w*|calm\w*|sooth\w*|peace\w*|unwind|decompress|therap\w+|mindful\w*|meditat\w+|zen"), "hobby_time": R(r"\bhobby|hobbies|free time|spare time|bored\w*|pass the time|retired|retirement|after work|on my break"),
         "adhd_focus": R(r"\badhd\b|\bautis\w+|\bfocus\w*|fidget|stim\b"), "kids_family": R(r"\bkids?\b|\bchild(ren)?\b|grand(kids|children|ma|mother)|my (daughter|son|mom|mother)"), "gift": R(r"\bgift\w*|birthday|christmas")}
SUBS = R(r"subscription|subscribe\w*|paywall|free trial|premium|pay(ing)? (for|to|every)|per (week|month|year)|weekly|expensive|pricey|too much (money)?|cancel\w*|refund|charged|locked|one[- ]time (purchase|fee|payment)|lifetime")
PRAISE = R(r"love (it|this|the app|using)|best (coloring )?app|favorite|amazing|great app|highly recommend|obsessed|addicted|worth (it|every)|game changer|perfect")
CRIT = R(r"hate|terrible|awful|worst|garbage|trash|scam|rip[- ]?off|disappointed|annoying|ruined|sucks|waste of (money|time)|don'?t (download|buy|get)|avoid|uninstall\w*|deleted|ads\b")
DISC = R(r"(saw|found|discovered|heard|came across|stumbled|learned) (about |of |it |this )?(on|from|through|via|in|at|while)\b|tik ?tok|instagram|youtube|facebook ad|ad for|someone (on|in|from) (reddit|here)|friend (told|recommended|showed)|recommended (by|to me)|app of the day|featured")
rows = list(csv.DictReader((DS / "reddit_filtered_posts.csv").open(encoding="utf-8-sig", newline="")))
out = []
for r in rows:
    t = (r["title"] + " . " + r["text"])
    if r.get("removed_by_category"): pass
    if not (COLOR.search(t) and APPTALK.search(t)): continue
    named = [n for n, p in NAMED.items() if p.search(t)]
    apps_word = bool(re.search(r"\bapps?\b|app store|play store", t, re.I))
    evalw = bool(EVAL.search(t))
    # strict: mentions an app word or a named coloring app (not only Procreate/Ibis) AND (evaluation/sub/motivation language OR named coloring app)
    named_color_apps = [n for n in named if n not in ("Procreate", "Ibis Paint", "Bobbie Goods", "Pixel Art", "Paint by Number", "Fable/other")]
    keep = bool(named_color_apps) or (apps_word and (evalw or bool(SUBS.search(t))))
    if not keep: continue
    d = r["created_date_utc"][:10]
    out.append({"thread_id": r["thread_id"], "subreddit": r["subreddit"], "date": d, "score": int(float(r["score"] or 0)), "num_comments": int(float(r["num_comments"] or 0)),
                "title": r["title"], "text_excerpt": re.sub(r"\s+", " ", r["text"])[:700], "permalink": r["permalink"], "url": r["url"], "named_apps": "|".join(named),
                "queries": r["queries_all"][:160], "relevance_score": r["relevance_score"],
                "pre_motivation": "|".join(k for k, p in MOTIV.items() if p.search(t)), "pre_subscription": int(bool(SUBS.search(t))), "pre_praise": int(bool(PRAISE.search(t))),
                "pre_criticism": int(bool(CRIT.search(t))), "pre_discovery": int(bool(DISC.search(t)))})
out.sort(key=lambda x: (-(len(x["named_apps"].split("|")) if x["named_apps"] else 0), -x["num_comments"], -x["score"]))
cols = list(out[0].keys())
with (VOICE / "raw" / "reddit_app_talk_candidates.csv").open("w", encoding="utf-8-sig", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(out)
print("filtered rows:", len(rows), "| app-talk candidates:", len(out))
print("by subreddit:", dict(collections.Counter(o["subreddit"] for o in out).most_common()))
print("by year:", dict(sorted(collections.Counter(o["date"][:4] for o in out).items())))
print("named apps:", dict(collections.Counter(n for o in out for n in o["named_apps"].split("|") if n).most_common()))
if a.print_from >= 0:
    for i, o in enumerate(out[a.print_from:a.print_to], start=a.print_from):
        print(f"[{i}] {o['thread_id']} r/{o['subreddit']} {o['date']} s{o['score']}/c{o['num_comments']} {o['named_apps']} | {o['title'][:120]} || {o['text_excerpt'][:a.chars]}")
