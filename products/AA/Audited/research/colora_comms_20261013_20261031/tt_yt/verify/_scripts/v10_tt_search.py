# Tim kiem TikTok cong khai bang Chromium that (khong dang nhap) voi cau truy van MOI (khac 19 truy van cua agent thu thap), cuon sau hon.
# Bat JSON /api/search/general/full cua chinh trang. Chi giu video; danh dau bai trong cua so 13-31/10/2026 + co nhac Colora.
import csv, datetime as dt, json, re, sys, time
from pathlib import Path
from urllib.parse import quote
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
TT = HERE.parent.parent
REPO = TT.parents[5]
OUT = REPO/'products'/'AA'/'scratchpad'/'colora-comms-20261103'/'media'/'tt_yt'/'verify'/'tt_search'
OUT.mkdir(parents=True, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'
W0 = dt.datetime(2026,10,13,tzinfo=dt.timezone.utc).timestamp(); W1 = dt.datetime(2026,10,31,23,59,59,tzinfo=dt.timezone.utc).timestamp()
PAT = re.compile(r'(?<![a-z])colora(?![a-z])|getcolora|coloraapp|didi\s*plums|didiplums|ume\s*labs', re.I)
KNOWN = set()
for r in csv.DictReader(open(TT/'tiktok_search_relevant_20261103.csv', encoding='utf-8-sig')):
    KNOWN.add(r['video_id'])
KNOWN |= {'7696614039245344018','7696712413747498271','7697462953208974622','7699680262938053919','7702497578247523597','7702851335837748500'}

def parse(captured):
    items = {}
    for c in captured:
        j = c.get('json')
        if not isinstance(j, dict): continue
        for d in (j.get('data') or []):
            it = d.get('item') if isinstance(d, dict) else None
            if isinstance(it, dict) and it.get('id'):
                a = it.get('author') if isinstance(it.get('author'), dict) else {}
                st = it.get('stats') or {}
                items[it['id']] = {
                    'id': it['id'], 'ts': int(it.get('createTime') or 0), 'desc': it.get('desc') or '',
                    'author': a.get('uniqueId') if a else it.get('author'),
                    'play': st.get('playCount'), 'digg': st.get('diggCount'), 'comment': st.get('commentCount'),
                    'share': st.get('shareCount'), 'collect': st.get('collectCount'),
                    'isAd': it.get('isAd'), 'adLabelVersion': it.get('adLabelVersion'), 'hasCommerce': bool(it.get('commerceInfo')),
                    'photo': bool(it.get('imagePost')),
                }
    return items

def run(browser, q, scroll):
    ctx = browser.new_context(user_agent=UA, locale='en-US', viewport={'width': 1280, 'height': 900})
    page = ctx.new_page(); cap = []
    def on_resp(resp):
        if '/api/search/' in resp.url and resp.request.resource_type in ('xhr', 'fetch'):
            try: raw = resp.text()
            except Exception: raw = ''
            try: body = json.loads(raw) if raw else None
            except Exception: body = None
            cap.append({'url': resp.url, 'status': resp.status, 'len': len(raw), 'json': body})
    page.on('response', on_resp)
    err = None
    try:
        page.goto(f'https://www.tiktok.com/search?q={quote(q)}', wait_until='domcontentloaded', timeout=60000)
        page.wait_for_timeout(9000)
        for _ in range(scroll):
            page.mouse.wheel(0, 3000); page.wait_for_timeout(2500)
    except Exception as e:
        err = repr(e)
    finally:
        page.close(); ctx.close()
    return err, cap

if __name__ == '__main__':
    queries = sys.argv[1].split('|'); scroll = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    allitems = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        for q in queries:
            err, cap = run(browser, q, scroll)
            items = parse(cap)
            tag = re.sub(r'[^a-z0-9]+', '_', q.lower())[:40]
            (OUT / f'search_{tag}.json').write_text(json.dumps({'query': q, 'err': err, 'xhr': [(c['status'], c['len']) for c in cap], 'items': list(items.values())}, ensure_ascii=False), encoding='utf-8')
            flagged = [v for v in items.values() if PAT.search(v['desc'])]
            newflag = [v for v in flagged if v['id'] not in KNOWN]
            inwin = [v for v in flagged if W0 <= v['ts'] <= W1]
            print(f'[{q}] xhr={[(c["status"], c["len"]) for c in cap][:4]} items={len(items)} flagged={len(flagged)} flagged_inwindow={len(inwin)} NEW_flagged={len(newflag)} err={err}', flush=True)
            for v in newflag:
                d = dt.datetime.fromtimestamp(v['ts'], dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
                print('    NEW', v['id'], d, '@' + str(v['author']), 'v', v['play'], 'l', v['digg'], '|', v['desc'][:120].replace('\n', ' '), flush=True)
            allitems.update(items)
            time.sleep(6)
        browser.close()
    (OUT / f'_all_{int(time.time())}.json').write_text(json.dumps(list(allitems.values()), ensure_ascii=False), encoding='utf-8')
    print('TOTAL unique items', len(allitems))
