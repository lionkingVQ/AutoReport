# Doc thong tin cong khai (mo ta, lien ket, so nguoi dang ky, video moi nhat qua RSS) cua cac kenh YouTube ung vien de doi chieu danh tinh voi Colora (Ume Labs / AF10 / getcolora.com).
import json, re, sys, time
import xml.etree.ElementTree as ET
from pathlib import Path
import requests
HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent.parents[5]
OUT = REPO/'products'/'AA'/'scratchpad'/'colora-comms-20261103'/'media'/'tt_yt'/'verify'/'yt_channels'
OUT.mkdir(parents=True, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'
S = requests.Session(); S.headers.update({'User-Agent': UA, 'Accept-Language': 'en-US,en;q=0.9'})
S.cookies.set('CONSENT', 'YES+1', domain='.youtube.com'); S.cookies.set('SOCS', 'CAI', domain='.youtube.com')
NS = {'a': 'http://www.w3.org/2005/Atom', 'yt': 'http://www.youtube.com/xml/schemas/2015', 'm': 'http://search.yahoo.com/mrss/'}
PAT = re.compile(r'colora|getcolora|ume\s*labs|af10|didi\s*plums|6755427681', re.I)

def find_all(o, key, acc=None):
    if acc is None: acc = []
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key: acc.append(v)
            find_all(v, key, acc)
    elif isinstance(o, list):
        for v in o: find_all(v, key, acc)
    return acc

for h in sys.argv[1].split(','):
    r = S.get(f'https://www.youtube.com/@{h}', timeout=40)
    m = re.search(r'var ytInitialData\s*=\s*(\{.*?\});</script>', r.text, re.S)
    if not m:
        print(h, 'no ytInitialData', r.status_code); continue
    d = json.loads(m.group(1))
    (OUT / f'{h}_home.json').write_text(json.dumps(d, ensure_ascii=False), encoding='utf-8')
    cid = (re.search(r'"channelId":"(UC[\w-]{22})"', r.text) or [None, None])[1]
    desc = ''
    meta = find_all(d, 'channelMetadataRenderer')
    if meta: desc = meta[0].get('description') or ''
    title = meta[0].get('title') if meta else ''
    subs = (re.search(r'"subscriberCountText":"([^"]+)"', r.text) or [None, ''])[1]
    tabs = [t.get('title') for t in find_all(d, 'tabRenderer') if t.get('title')]
    # about links
    links = []
    for x in find_all(d, 'channelExternalLinkViewModel'):
        try: links.append((x['title']['content'], x['link']['content']))
        except Exception: pass
    print(f'== @{h} | title={title!r} | channelId={cid} | subs={subs} | tabs={tabs}')
    print('   desc:', desc[:200].replace('\n', ' '))
    print('   links:', links[:6], '| identity-pattern in desc:', bool(PAT.search(desc)))
    if cid:
        fr = S.get(f'https://www.youtube.com/feeds/videos.xml?channel_id={cid}', timeout=40)
        if fr.status_code == 200:
            root = ET.fromstring(fr.content)
            ents = root.findall('a:entry', NS)
            print(f'   RSS: {len(ents)} entries; newest first:')
            for e in ents[:6]:
                print('     ', e.find('a:published', NS).text, '|', e.find('a:title', NS).text[:80], '| views', e.find('m:group/m:community/m:statistics', NS).attrib.get('views'))
        else:
            print('   RSS HTTP', fr.status_code)
    time.sleep(2)
