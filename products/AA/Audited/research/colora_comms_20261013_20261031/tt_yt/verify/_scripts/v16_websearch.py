# Tim bang cong cu tim kiem web cong khai (T3): DuckDuckGo HTML + Bing; chi de phat hien trang TikTok/YouTube nhac Colora ma tim kiem noi bo cua nen tang bo sot.
import re, sys, time, html, json
from pathlib import Path
from urllib.parse import quote, unquote, urlparse, parse_qs
import requests
HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent.parents[5]
OUT = REPO/'products'/'AA'/'scratchpad'/'colora-comms-20261103'/'media'/'tt_yt'/'verify'/'web'
OUT.mkdir(parents=True, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'
S = requests.Session(); S.headers.update({'User-Agent': UA, 'Accept-Language': 'en-US,en;q=0.9'})

def ddg(q):
    r = S.post('https://html.duckduckgo.com/html/', data={'q': q}, timeout=40)
    t = r.text
    if 'anomaly' in t.lower() or r.status_code != 200:
        return r.status_code, None, t[:200]
    res = []
    for m in re.finditer(r'<a rel="nofollow" class="result__a" href="([^"]+)">(.*?)</a>.*?<a class="result__snippet"[^>]*>(.*?)</a>', t, re.S):
        href = html.unescape(m.group(1)); 
        if 'uddg=' in href:
            href = unquote(parse_qs(urlparse(href).query).get('uddg', [href])[0])
        res.append((href, re.sub(r'<[^>]+>', '', html.unescape(m.group(2))).strip(), re.sub(r'<[^>]+>', '', html.unescape(m.group(3))).strip()))
    return r.status_code, res, ''

def _bing_real(href):
    # Bing boc link theo doi: .../ck/a?...&u=a1<base64url>
    try:
        q = parse_qs(urlparse(href).query)
        u = q.get('u', [''])[0]
        if u.startswith('a1'):
            import base64
            b = u[2:]; b += '=' * (-len(b) % 4)
            return base64.urlsafe_b64decode(b).decode('utf-8', 'replace')
    except Exception:
        pass
    return href

def bing(q):
    from lxml import html as LH
    r = S.get('https://www.bing.com/search', params={'q': q, 'setlang': 'en-US', 'count': 30}, timeout=40)
    doc = LH.fromstring(r.text)
    res = []
    for li in doc.xpath('//li[contains(@class,"b_algo")]'):
        a = li.xpath('.//h2/a')
        if not a: continue
        href = _bing_real(a[0].get('href') or '')
        title = ' '.join(a[0].itertext()).strip()
        sn = ' '.join(' '.join(li.xpath('.//div[contains(@class,"b_caption")]//p//text() | .//p//text()')).split())
        res.append((href, title, sn[:220]))
    return r.status_code, res, ('' if res else r.text[:100])

queries = sys.argv[1].split('|')
allres = {}
for q in queries:
    for name, fn in (('ddg', ddg), ('bing', bing)):
        try:
            st, res, note = fn(q)
        except Exception as e:
            print(f'[{name}] {q!r} ERR {e!r}'); continue
        if res is None:
            print(f'[{name}] {q!r} HTTP {st} blocked: {note!r}'); continue
        print(f'[{name}] {q!r} HTTP {st} n={len(res)}')
        for href, title, sn in res[:10]:
            print('    ', href[:110], '|', title[:70], '|', sn[:80])
        allres[f'{name}:{q}'] = res
        time.sleep(2)
(OUT / 'websearch_results.json').write_text(json.dumps(allres, ensure_ascii=False, indent=1), encoding='utf-8')
