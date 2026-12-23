# So sanh danh sach yt-dlp chay lai (verify) voi danh sach cua agent thu thap; xuat chenh lech chi so.
import json, csv, datetime as dt
from pathlib import Path
HERE = Path(__file__).resolve().parent
TT = HERE.parent.parent
ROOT = TT.parents[4]  # .../AA -> products/AA ; adjust below
# repo root = 5 levels up from tt_yt? tt_yt -> colora_comms.. -> research -> Audited -> AA -> products -> repo
REPO = TT.parents[5]
MEDIA = REPO/'products'/'AA'/'scratchpad'/'colora-comms-20261103'/'media'/'tt_yt'
j = json.load(open(MEDIA/'verify'/'v_tt_didi_flat.json', encoding='utf-8'))
ents = j.get('entries', [])
print('title', j.get('title'), 'n_entries', len(ents), 'uploader', j.get('uploader'), 'channel_id', j.get('channel_id'))
print('keys of first entry:', sorted(ents[0].keys()))
old = {r['video_id']: r for r in csv.DictReader(open(TT/'tiktok_didiplums_videos_20261103.csv', encoding='utf-8-sig'))}
new = {str(e['id']): e for e in ents}
print('only in new:', sorted(set(new)-set(old)))
print('only in old:', sorted(set(old)-set(new)))
diffs = []
for vid in ['7691000038583029005','7691759157589986574','7693100067636481293','7703117924772400397']:
    e = new.get(vid)
    if not e: print('MISSING', vid); continue
    o = old[vid]
    print(vid, 'ts', dt.datetime.fromtimestamp(e['timestamp'], dt.timezone.utc).isoformat(),
          'view', e.get('view_count'), '(old', o['view_count'], ')',
          'like', e.get('like_count'), '(old', o['like_count'], ')',
          'comment', e.get('comment_count'), '(old', o['comment_count'], ')',
          'repost', e.get('repost_count'), '(old', o['repost_count'], ')',
          'save', e.get('save_count') if 'save_count' in e else e.get('save_count'), '(old', o['save_count'], ')')
# all dates check in window
w0 = dt.datetime(2026,10,13,tzinfo=dt.timezone.utc).timestamp()
w1 = dt.datetime(2026,10,31,23,59,59,tzinfo=dt.timezone.utc).timestamp()
inwin = [e for e in ents if w0 <= e['timestamp'] <= w1]
print('entries in window (createTime):', len(inwin))
newest = max(ents, key=lambda e: e['timestamp'])
print('newest', newest['id'], dt.datetime.fromtimestamp(newest['timestamp'], dt.timezone.utc).isoformat())
# recount colora
n=0
for e in ents:
    d = (e.get('description') or e.get('title') or '')
    if 'colora' in d.lower(): n+=1
print('captions containing colora (case-insens):', n)
# list those
for e in sorted(ents, key=lambda e: e['timestamp']):
    d = (e.get('description') or e.get('title') or '')
    if 'colora' in d.lower():
        print(' ', e['id'], dt.datetime.fromtimestamp(e['timestamp'], dt.timezone.utc).isoformat(), d[:70].replace('\n',' '))
