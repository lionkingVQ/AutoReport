# 19 Short ma yt-dlp bao "This video is not available": doc ngay dang truc tiep tu trang xem (microformat.publishDate) + oEmbed (tieu de).
import csv, json, re, sys, time, datetime as dt
from pathlib import Path
import requests
HERE = Path(__file__).resolve().parent
TT = HERE.parent.parent
OUT = HERE.parent
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'
S = requests.Session(); S.headers.update({'User-Agent': UA, 'Accept-Language': 'en-US,en;q=0.9'})
S.cookies.set('CONSENT', 'YES+1', domain='.youtube.com'); S.cookies.set('SOCS', 'CAI', domain='.youtube.com')
rows = list(csv.DictReader(open(TT/'youtube_didiplums_shorts_20261103.csv', encoding='utf-8-sig')))
res = []
for r in rows:
    if r['detail_status'] == 'ok': continue
    vid = r['video_id']
    d = {'pos': r['pos_in_list_newest_first'], 'video_id': vid}
    try:
        o = S.get('https://www.youtube.com/oembed', params={'url': f'https://www.youtube.com/shorts/{vid}', 'format': 'json'}, timeout=30)
        d['oembed_status'] = o.status_code
        if o.status_code == 200: d['title'] = o.json().get('title')
    except Exception as e:
        d['oembed_err'] = repr(e)
    try:
        p = S.get(f'https://www.youtube.com/watch?v={vid}', timeout=40)
        m = re.search(r'"publishDate":"([^"]+)"', p.text) or re.search(r'"uploadDate":"([^"]+)"', p.text)
        d['publishDate'] = m.group(1) if m else None
        pr = re.search(r'"playabilityStatus":\{"status":"([A-Z_]+)"(?:,"reason":"([^"]*)")?', p.text)
        d['playability'] = (pr.group(1) + ((':' + pr.group(2)) if pr and pr.group(2) else '')) if pr else None
        vc = re.search(r'"viewCount":"(\d+)"', p.text); d['viewCount'] = vc.group(1) if vc else None
    except Exception as e:
        d['watch_err'] = repr(e)
    res.append(d); print(d, flush=True); time.sleep(2)
(OUT / 'yt_unavailable_19_dates.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
w0 = '2026-10-13'; w1 = '2026-10-31'
print('n', len(res), 'with date', sum(1 for d in res if d.get('publishDate')), '| any in window:', [d for d in res if d.get('publishDate') and w0 <= d['publishDate'][:10] <= w1])
print('newest of the 19:', max([d['publishDate'] for d in res if d.get('publishDate')] or [None]))
