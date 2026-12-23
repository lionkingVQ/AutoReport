# Kiem chung ngay dang TikTok bang cach giai ma ID (snowflake: id >> 32 = Unix giay) — doc lap voi createTime cua yt-dlp.
import csv, datetime as dt, sys, statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
TT = HERE.parent.parent  # .../tt_yt
WIN0 = dt.datetime(2026,10,13,0,0,0,tzinfo=dt.timezone.utc)
WIN1 = dt.datetime(2026,10,31,23,59,59,tzinfo=dt.timezone.utc)

def idts(i):
    return dt.datetime.fromtimestamp(int(i) >> 32, tz=dt.timezone.utc)

rows = list(csv.DictReader(open(TT/'tiktok_didiplums_videos_20261103.csv', encoding='utf-8-sig')))
print('rows', len(rows))
bad = 0
out = []
for r in rows:
    t_id = idts(r['video_id'])
    t_csv = dt.datetime.strptime(r['date_utc'], '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=dt.timezone.utc)
    d = (t_id - t_csv).total_seconds()
    if abs(d) > 2:
        bad += 1
    out.append((r['video_id'], t_id, t_csv, d, r['in_window'], r['mentions_colora_in_caption']))
print('mismatch >2s between id-decoded and csv date:', bad)
inwin = [o for o in out if WIN0 <= o[1] <= WIN1]
print('videos with id-decoded ts in window:', len(inwin))
out.sort(key=lambda o: o[1])
print('oldest', out[0][1].isoformat(), 'newest', out[-1][1].isoformat())
# neighbours around window
before = [o for o in out if o[1] < WIN0][-3:]
after = [o for o in out if o[1] > WIN1][:3]
for o in before: print('BEFORE', o[0], o[1].isoformat())
for o in after: print('AFTER ', o[0], o[1].isoformat())
# gaps in 2026
y26 = [o for o in out if o[1].year == 2026]
print('posts in 2026:', len(y26))
gaps = []
for a, b in zip(y26, y26[1:]):
    gaps.append(((b[1]-a[1]).total_seconds()/86400, a[1].date().isoformat(), b[1].date().isoformat()))
gaps_sorted = sorted(gaps, reverse=True)
print('median gap days (2026 consecutive):', round(statistics.median([g[0] for g in gaps]),2))
print('top5 gaps:', [(round(g[0],2), g[1], g[2]) for g in gaps_sorted[:5]])
# colora in caption
col = [o for o in out if o[5].lower()=='true']
print('colora in caption count:', len(col))
for o in col: print('  ', o[0], o[1].isoformat())
# 2026 incl. up to 2026-11-01: the collector says '24 bai nam 2026'
