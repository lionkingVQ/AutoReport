# Kiem tra ton tai handle YouTube (GET /@handle: 200 = co, 404 = khong) voi nhieu bien the MOI; co handle gia + handle that lam doi chung.
import re, sys, time
import requests
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'
S = requests.Session(); S.headers.update({'User-Agent': UA, 'Accept-Language': 'en-US,en;q=0.9'})
S.cookies.set('CONSENT', 'YES+1', domain='.youtube.com'); S.cookies.set('SOCS', 'CAI', domain='.youtube.com')
for h in sys.argv[1].split(','):
    try:
        r = S.get(f'https://www.youtube.com/@{h}', timeout=40, allow_redirects=True)
        title = ''
        m = re.search(r'<title>(.*?)</title>', r.text, re.S)
        if m: title = m.group(1).strip()[:60]
        subs = ''
        m2 = re.search(r'"subscriberCountText":"([^"]+)"', r.text) or re.search(r'([0-9.,KM]+) subscribers', r.text)
        if m2: subs = m2.group(1)
        print(f'{h:30s} HTTP {r.status_code} len={len(r.text):8d} title={title!r} subs={subs}', flush=True)
    except Exception as e:
        print(h, 'ERR', repr(e), flush=True)
    time.sleep(1.5)
