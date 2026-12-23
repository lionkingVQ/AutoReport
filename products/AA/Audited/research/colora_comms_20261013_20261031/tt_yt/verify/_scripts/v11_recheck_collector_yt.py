# Kiem lai bo loc cua agent thu thap tren CHINH du lieu YouTube cua ho (khong goi mang): dung mau LONG hon ("colora" bat ky dau)
# de xem co muc nao bi bo loc chat (tu rieng) bo sot khong.
import gzip, json, re, datetime as dt
from pathlib import Path
HERE = Path(__file__).resolve().parent
TT = HERE.parent.parent
REPO = TT.parents[5]
S = REPO/'products'/'AA'/'scratchpad'/'colora-comms-20261103'/'media'/'tt_yt'/'search'
W0 = dt.datetime(2026,10,13,tzinfo=dt.timezone.utc).timestamp(); W1 = dt.datetime(2026,10,31,23,59,59,tzinfo=dt.timezone.utc).timestamp()
LOOSE = re.compile(r'colora', re.I)
STRICT = re.compile(r'(?<![a-z])colora(?![a-z])|getcolora|didi\s*plums|ume\s*labs|6755427681', re.I)
seen = {}
nfiles = 0
for f in sorted(S.glob('yt_search_q*.jsonl.gz')):
    nfiles += 1
    for line in gzip.open(f, 'rt', encoding='utf-8'):
        line = line.strip()
        if not line: continue
        try: j = json.loads(line)
        except Exception: continue
        vid = j.get('id')
        if not vid or vid in seen: continue
        seen[vid] = j
print('files', nfiles, 'unique videos (full metadata):', len(seen))
inwin = {k: v for k, v in seen.items() if v.get('timestamp') and W0 <= v['timestamp'] <= W1}
print('in window by timestamp:', len(inwin))
def blob(v):
    return ' '.join([str(v.get('title') or ''), str(v.get('description') or ''), ' '.join(v.get('tags') or []), str(v.get('channel') or ''), ' '.join(v.get('categories') or [])])
loose = [(k, v) for k, v in seen.items() if LOOSE.search(blob(v))]
print('loose "colora" substring hits (any date):', len(loose))
for k, v in sorted(loose, key=lambda kv: kv[1].get('timestamp') or 0):
    ts = v.get('timestamp'); d = dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime('%Y-%m-%d') if ts else '-'
    strict = bool(STRICT.search(blob(v)))
    flag = 'IN-WIN' if ts and W0 <= ts <= W1 else '      '
    print(f'  {flag} {k} {d} strict={strict} | {(v.get("channel") or "")[:24]} | {(v.get("title") or "")[:70]}')
# didi plums mentions in window
print('--- strict hits in window (full):')
for k, v in sorted(inwin.items(), key=lambda kv: kv[1]['timestamp']):
    if STRICT.search(blob(v)):
        d = dt.datetime.fromtimestamp(v['timestamp'], dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        b = blob(v)
        m = STRICT.search(b)
        ctx = b[max(0, m.start()-60): m.end()+60].replace('\n', ' ')
        print(f'  {k} {d} | {(v.get("channel") or "")[:24]} | views {v.get("view_count")} | {(v.get("title") or "")[:60]} | ...{ctx}...')
