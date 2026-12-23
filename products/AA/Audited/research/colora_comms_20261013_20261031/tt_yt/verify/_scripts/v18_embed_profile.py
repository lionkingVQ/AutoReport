# Doc danh sach video moi nhat qua trang nhung cong khai /embed/@handle (khong dang nhap, khong WAF Chromium): lay ID -> ngay (id>>32) + mo ta + luot xem.
import datetime as dt, json, re, sys, time
from pathlib import Path
import requests
HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent.parents[5]
OUT = REPO/'products'/'AA'/'scratchpad'/'colora-comms-20261103'/'media'/'tt_yt'/'verify'/'embed'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'
S = requests.Session(); S.headers.update({'User-Agent': UA})
W0 = dt.datetime(2026,10,13,tzinfo=dt.timezone.utc).timestamp(); W1 = dt.datetime(2026,10,31,23,59,59,tzinfo=dt.timezone.utc).timestamp()
for h in sys.argv[1].split(','):
    for attempt in range(3):
        r = S.get(f'https://www.tiktok.com/embed/@{h}', timeout=40)
        if len(r.text) > 1000: break
        time.sleep(15)
    (OUT / f'embed_profile_{h}.raw').write_text(r.text, encoding='utf-8')
    m = re.search(r'<script id="__FRONTITY_CONNECT_STATE__"[^>]*>(.*?)</script>', r.text, re.S)
    if not m:
        print(h, 'no state', r.status_code, len(r.text), r.text[:60]); continue
    j = json.loads(m.group(1))
    data = (j.get('source') or {}).get('data') or {}
    for k, v in data.items():
        if isinstance(v, dict) and 'videoList' in v:
            ui = v.get('userInfo') or {}
            vl = v.get('videoList') or []
            print(f'== {h}: followers={ui.get("followerCount")} n_videoList={len(vl)}')
            for it in vl:
                vid = it.get('id'); ts = int(vid) >> 32
                d = dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
                flag = 'IN-WIN' if W0 <= ts <= W1 else '      '
                print('  ', flag, vid, d, 'play', it.get('playCount'), '|', (it.get('desc') or '')[:90].replace('\n', ' '))
    time.sleep(3)
