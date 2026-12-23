import json, re, datetime as dt
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent.parents[5]
O = REPO/'products'/'AA'/'scratchpad'/'colora-comms-20261103'/'media'/'tt_yt'/'verify'/'yt_hashtag'
for f in sorted(O.glob('*.json')):
    try:
        j = json.load(open(f, encoding='utf-8'))
    except Exception as e:
        print(f.stem, 'ERR', e); continue
    ents = j.get('entries') or []
    print('==', f.stem, 'title=', j.get('title'), 'n=', len(ents), 'keys0=', sorted(ents[0].keys())[:30] if ents else None)
    for e in ents[:60]:
        ts = e.get('timestamp') or e.get('release_timestamp')
        d = dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime('%Y-%m-%d') if ts else '-'
        print('  ', e.get('id'), d, '|', (e.get('channel') or e.get('uploader') or '')[:26], '|', (e.get('title') or '')[:75], '| v', e.get('view_count'))
