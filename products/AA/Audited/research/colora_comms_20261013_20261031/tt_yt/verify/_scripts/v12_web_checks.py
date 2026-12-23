# Kiem lai bang requests: getcolora.com (lien ket mang xa hoi), linktr.ee/didiplums (13 lien ket, vi tri Colora), iTunes lookup (danh tinh).
import json, re, sys, hashlib
from pathlib import Path
import requests
from urllib.parse import urljoin

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent.parents[5]
OUT = REPO/'products'/'AA'/'scratchpad'/'colora-comms-20261103'/'media'/'tt_yt'/'verify'/'web'
OUT.mkdir(parents=True, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'
S = requests.Session(); S.headers.update({'User-Agent': UA})

def fetch(url, name):
    r = S.get(url, timeout=40, allow_redirects=True)
    (OUT / f'{name}.raw').write_bytes(r.content)
    return r

# 1) getcolora.com
for path, name in [('/', 'getcolora_root'), ('/support', 'getcolora_support'), ('/legal/privacy', 'getcolora_privacy'), ('/legal/terms', 'getcolora_terms'), ('/robots.txt', 'getcolora_robots'), ('/sitemap.xml', 'getcolora_sitemap')]:
    try:
        r = fetch('https://getcolora.com' + path, name)
    except Exception as e:
        print(path, 'ERR', repr(e)); continue
    html = r.text
    hrefs = sorted(set(re.findall(r'href=["\']([^"\']+)["\']', html)))
    soc = [h for h in hrefs if re.search(r'tiktok|youtube|youtu\.be|instagram|facebook|twitter|x\.com|pinterest|threads|discord|linkedin|reddit', h, re.I)]
    print(f'{path}: HTTP {r.status_code} len={len(html)} sha1={hashlib.sha1(r.content).hexdigest()[:10]} n_href={len(hrefs)} social_links={soc}')
    if path == '/':
        print('   hrefs:', hrefs[:30])
        txt = re.sub(r'<script.*?</script>|<style.*?</style>', '', html, flags=re.S)
        txt = re.sub(r'<[^>]+>', ' ', txt); txt = re.sub(r'\s+', ' ', txt).strip()
        print('   text:', txt[:400])
    if path == '/support':
        txt = re.sub(r'<script.*?</script>|<style.*?</style>', '', html, flags=re.S)
        txt = re.sub(r'<[^>]+>', ' ', txt); txt = re.sub(r'\s+', ' ', txt).strip()
        print('   text:', txt[:600])

# 2) public user page pattern seen in a creator caption
for path, name in [('/u/didiplums', 'getcolora_u_didiplums'), ('/u/colora', 'getcolora_u_colora'), ('/u/colourmehappypages', 'getcolora_u_colourmehappypages')]:
    try:
        r = fetch('https://getcolora.com' + path, name)
        print(path, 'HTTP', r.status_code, 'len', len(r.text), 'final', r.url)
    except Exception as e:
        print(path, 'ERR', repr(e))

# 3) linktr.ee/didiplums
r = fetch('https://linktr.ee/didiplums', 'linktree_didiplums')
m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', r.text, re.S)
print('linktree HTTP', r.status_code, 'len', len(r.text), 'next_data', bool(m))
if m:
    nd = json.loads(m.group(1))
    props = nd.get('props', {}).get('pageProps', {})
    links = props.get('links') or props.get('account', {}).get('links') or []
    print('n links:', len(links))
    for i, l in enumerate(links, 1):
        print(f"  #{i}", l.get('title') or l.get('type'), '|', (l.get('url') or '')[:120], '| locked' if l.get('locked') else '')
    acc = props.get('account', {})
    print('account:', {k: acc.get(k) for k in ('pageTitle', 'username', 'description', 'isVerified')})
    socials = props.get('socialLinks') or []
    print('socialLinks:', [(s.get('type'), s.get('url')) for s in socials])

# 4) iTunes lookup
r = S.get('https://itunes.apple.com/lookup?id=6755427681&country=us', timeout=40)
j = r.json(); (OUT / 'itunes_lookup_us.json').write_text(json.dumps(j, ensure_ascii=False, indent=1), encoding='utf-8')
if j.get('results'):
    x = j['results'][0]
    print('iTunes:', {k: x.get(k) for k in ('trackName', 'bundleId', 'sellerName', 'artistName', 'artistViewUrl', 'sellerUrl', 'version', 'currentVersionReleaseDate', 'releaseDate', 'primaryGenreName', 'userRatingCount', 'averageUserRating', 'trackViewUrl')})
