# Tim kiem YouTube sau hon (--playlist-end lon) voi cau truy van MOI (khac 24 truy van cua agent thu thap) va 2 bo loc (video / Shorts),
# sap theo ngay tai len, "thang nay" (cuon ~30 ngay) va "tuan nay" -> phu cua so 13-31/10.
import json, re, subprocess, sys, time, urllib.parse, datetime as dt
from pathlib import Path

HERE = Path(__file__).resolve().parent
TT = HERE.parent.parent
REPO = TT.parents[5]
YTDLP = REPO/'tools'/'bin'/'yt-dlp.exe'
OUT = REPO/'products'/'AA'/'scratchpad'/'colora-comms-20261103'/'media'/'tt_yt'/'verify'/'yt_search'
OUT.mkdir(parents=True, exist_ok=True)
PAT = re.compile(r'(?<![a-z])colora(?![a-z])|getcolora|didi\s*plums|didiplums|ume\s*labs|6755427681', re.I)

FILTERS = {
    'month_video': 'CAISBAgEEAE%253D',   # sap theo ngay, thang nay, video
    'month_shorts': 'CAISBAgEEAk%253D',  # sap theo ngay, thang nay, Shorts
}
QUERIES = sys.argv[1].split('|')
END = int(sys.argv[2]) if len(sys.argv) > 2 else 80
which = sys.argv[3].split(',') if len(sys.argv) > 3 else list(FILTERS)

def slug(s): return re.sub(r'[^a-z0-9]+', '_', s.lower()).strip('_')[:40]

allhits = {}
for q in QUERIES:
    for fk in which:
        url = f'https://www.youtube.com/results?search_query={urllib.parse.quote_plus(q)}&sp={FILTERS[fk]}'
        f = OUT / f'{slug(q)}__{fk}.json'
        p = subprocess.run([str(YTDLP), '--flat-playlist', '-J', '--playlist-end', str(END), url],
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=300)
        (OUT / f'{slug(q)}__{fk}.err').write_text(p.stderr, encoding='utf-8')
        if p.returncode != 0 or not p.stdout.strip():
            print(f'[{q}] [{fk}] rc={p.returncode} {p.stderr[:200]!r}', flush=True); continue
        f.write_text(p.stdout, encoding='utf-8')
        j = json.loads(p.stdout)
        ents = j.get('entries') or []
        hits = []
        for e in ents:
            txt = ' '.join(str(e.get(k) or '') for k in ('title', 'description', 'channel', 'uploader'))
            if PAT.search(txt): hits.append(e)
        print(f'[{q}] [{fk}] n={len(ents)} hits={len(hits)}', flush=True)
        for e in hits:
            key = e['id']
            if key not in allhits:
                allhits[key] = e
                print('    HIT', e['id'], '|', (e.get('channel') or e.get('uploader')), '|', e.get('timestamp'), '|', (e.get('title') or '')[:80], '|', (e.get('description') or '')[:100].replace('\n', ' '), flush=True)
        time.sleep(2)
(OUT / '_allhits.json').write_text(json.dumps(list(allhits.values()), ensure_ascii=False), encoding='utf-8')
print('TOTAL unique hits', len(allhits))
