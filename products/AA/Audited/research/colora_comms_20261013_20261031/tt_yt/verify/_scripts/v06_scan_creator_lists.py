# Quet cac danh sach video moi nhat cua tung creator: tim bai trong cua so 13-31/10/2026 co nhac Colora / Didi Plums / getcolora.
import json, re, datetime as dt, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TT = HERE.parent.parent
REPO = TT.parents[5]
CRE = REPO/'products'/'AA'/'scratchpad'/'colora-comms-20261103'/'media'/'tt_yt'/'verify'/'creators'
W0 = dt.datetime(2026,10,13,tzinfo=dt.timezone.utc).timestamp()
W1 = dt.datetime(2026,10,31,23,59,59,tzinfo=dt.timezone.utc).timestamp()
PAT = re.compile(r'(?<![a-z])colora(?![a-z])|getcolora|coloraapp|didi\s*plums|didiplums|ume\s*labs', re.I)

summary = []
for f in sorted(CRE.glob('*.json')):
    if f.name.endswith('_secuid.json') or f.name.startswith('_'): continue
    try:
        j = json.load(open(f, encoding='utf-8'))
    except Exception as e:
        print(f.name, 'unreadable', e); continue
    ents = j.get('entries') or []
    if not ents: 
        print(f.stem, 'no entries'); continue
    ts = [e['timestamp'] for e in ents]
    newest = max(ts); oldest = min(ts)
    inwin = [e for e in ents if W0 <= e['timestamp'] <= W1]
    hits = [e for e in ents if PAT.search((e.get('description') or '') + ' ' + (e.get('title') or ''))]
    hits_win = [e for e in hits if W0 <= e['timestamp'] <= W1]
    print(f"{f.stem}: n={len(ents)} newest={dt.datetime.fromtimestamp(newest,dt.timezone.utc):%Y-%m-%d} oldest={dt.datetime.fromtimestamp(oldest,dt.timezone.utc):%Y-%m-%d} in_window={len(inwin)} hits_all={len(hits)} hits_in_window={len(hits_win)}")
    for e in sorted(hits, key=lambda e: e['timestamp']):
        d = dt.datetime.fromtimestamp(e['timestamp'], dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        flag = 'IN-WINDOW' if W0 <= e['timestamp'] <= W1 else ''
        print('   ', flag, e['id'], d, 'v', e.get('view_count'), 'l', e.get('like_count'), 'c', e.get('comment_count'), 'sh', e.get('repost_count'), 'sv', e.get('save_count'), '|', (e.get('description') or e.get('title') or '')[:110].replace('\n', ' '))
