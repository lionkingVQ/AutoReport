# Mo trang bai anh TikTok bang Chromium that (khong dang nhap) de lay danh sach anh trong carousel tu JSON nhung (itemStruct.imagePost).
# Neu gap CAPTCHA thi DUNG (khong giai CAPTCHA).
import json, re, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent.parents[5]
OUT = REPO/'products'/'AA'/'scratchpad'/'colora-comms-20261103'/'media'/'tt_yt'/'verify'/'photos'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'
SCRIPT_RE = re.compile(r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', re.S)
url = sys.argv[1]; vid = sys.argv[2]
with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True)
    ctx = b.new_context(user_agent=UA, locale='en-US', viewport={'width': 1280, 'height': 900})
    page = ctx.new_page()
    page.goto(url, wait_until='domcontentloaded', timeout=60000)
    t0 = time.time(); html = ''
    while time.time() - t0 < 40:
        try: html = page.content()
        except Exception: page.wait_for_timeout(1000); continue
        if '__UNIVERSAL_DATA_FOR_REHYDRATION__' in html: break
        page.wait_for_timeout(1000)
    page.wait_for_timeout(4000)
    cap = 'Drag the slider' in page.content() or 'captcha' in page.content().lower()
    m = SCRIPT_RE.search(page.content())
    print('captcha_visible:', cap, '| json:', bool(m))
    page.screenshot(path=str(OUT / f'tt_{vid}' / 'page_chromium.png'))
    if m:
        scope = json.loads(m.group(1)).get('__DEFAULT_SCOPE__', {})
        print('scope keys:', list(scope.keys()))
        for k, v in scope.items():
            if 'detail' in k and isinstance(v, dict):
                it = (v.get('itemInfo') or {}).get('itemStruct') or {}
                print(k, 'statusCode', v.get('statusCode'), 'has itemStruct', bool(it), 'imagePost', bool(it.get('imagePost')))
                ims = ((it.get('imagePost') or {}).get('images')) or []
                print('n images', len(ims))
                (OUT / f'tt_{vid}' / 'item_struct.json').write_text(json.dumps(it, ensure_ascii=False)[:300000], encoding='utf-8')
                import requests
                S = requests.Session(); S.headers.update({'User-Agent': UA, 'Referer': 'https://www.tiktok.com/'})
                for i, im in enumerate(ims, 1):
                    u = ((im.get('imageURL') or {}).get('urlList') or [None])[0]
                    if u:
                        r = S.get(u, timeout=40); (OUT / f'tt_{vid}' / f'page_slide_{i:02d}.jpg').write_bytes(r.content)
                        print(i, r.status_code, len(r.content))
    b.close()
