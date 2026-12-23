# Doc cac tab cong khai cua kenh YouTube @DidiPlums bang requests (ytInitialData), khac duong yt-dlp cua agent thu thap.
# Muc dich: (1) liet ke tab co that; (2) doc tab Posts/Community (yt-dlp tra 0 muc, khong ket luan duoc); (3) tab Shorts.
import json, re, sys, time
from pathlib import Path
import requests

HERE = Path(__file__).resolve().parent
TT = HERE.parent.parent
REPO = TT.parents[5]
OUT = REPO/'products'/'AA'/'scratchpad'/'colora-comms-20261103'/'media'/'tt_yt'/'verify'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'
S = requests.Session(); S.headers.update({'User-Agent': UA, 'Accept-Language': 'en-US,en;q=0.9'})
S.cookies.set('CONSENT', 'YES+1', domain='.youtube.com')
S.cookies.set('SOCS', 'CAI', domain='.youtube.com')

def get_initial(url):
    r = S.get(url, timeout=40, allow_redirects=True)
    m = re.search(r'var ytInitialData\s*=\s*(\{.*?\});</script>', r.text, re.S)
    data = json.loads(m.group(1)) if m else None
    return r.status_code, r.url, len(r.text), data

def find_all(o, key, acc=None):
    if acc is None: acc = []
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key: acc.append(v)
            find_all(v, key, acc)
    elif isinstance(o, list):
        for v in o: find_all(v, key, acc)
    return acc

base = 'https://www.youtube.com/@' + (sys.argv[1] if len(sys.argv) > 1 else 'DidiPlums')
res = {}
for tab in ['', '/featured', '/videos', '/shorts', '/streams', '/playlists', '/posts', '/community', '/about']:
    try:
        st, final, ln, data = get_initial(base + tab)
    except Exception as e:
        print(tab or '/', 'ERR', repr(e)); continue
    info = {'status': st, 'final_url': final, 'len': ln, 'has_data': data is not None}
    if data:
        tabs = find_all(data, 'tabRenderer')
        info['tabs'] = [(t.get('title'), bool(t.get('selected'))) for t in tabs]
        info['n_backstagePost'] = len(find_all(data, 'backstagePostRenderer')) + len(find_all(data, 'postRenderer'))
        info['n_shortsLockup'] = len(find_all(data, 'shortsLockupViewModel'))
        info['n_videoRenderer'] = len(find_all(data, 'videoRenderer')) + len(find_all(data, 'gridVideoRenderer')) + len(find_all(data, 'richItemRenderer'))
        info['has_contents_error'] = bool(find_all(data, 'messageRenderer'))
        msgs = []
        for m in find_all(data, 'messageRenderer')[:3]:
            try: msgs.append(m['text']['runs'][0]['text'])
            except Exception: pass
        info['messages'] = msgs
        (OUT/f'v_yt_didi_tab{tab.replace("/","_") or "_root"}.json').write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
    res[tab or '/'] = info
    print(tab or '/', json.dumps(info, ensure_ascii=False)[:600], flush=True)
    time.sleep(2)
