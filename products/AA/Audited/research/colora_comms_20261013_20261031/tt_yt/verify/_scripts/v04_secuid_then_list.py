# Voi cac handle ma yt-dlp bao "Unable to extract secondary user ID": mo ho so bang Chromium that (khong dang nhap),
# doc secUid + so lieu ho so tu JSON nhung (webapp.user-detail), roi goi yt-dlp voi URL tiktokuser:<secUid>.
# Co handle DOI CHUNG gia de phan biet "ton tai that" voi "WAF tra cung mot trang". Khong luu thong tin nguoi dung thuong ngoai tac gia bai co nhac Colora/Didi.
import json, re, subprocess, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
TT = HERE.parent.parent
REPO = TT.parents[5]
YTDLP = REPO/'tools'/'bin'/'yt-dlp.exe'
OUT = REPO/'products'/'AA'/'scratchpad'/'colora-comms-20261103'/'media'/'tt_yt'/'verify'/'creators'
OUT.mkdir(parents=True, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'
SCRIPT_RE = re.compile(r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', re.S)
END = 60

def probe(browser, handle, wait_s=40):
    ctx = browser.new_context(user_agent=UA, locale='en-US', viewport={'width': 1280, 'height': 900})
    page = ctx.new_page()
    res = {'handle': handle}
    try:
        page.goto(f'https://www.tiktok.com/@{handle}', wait_until='domcontentloaded', timeout=60000)
        t0 = time.time(); html = ''
        while time.time() - t0 < wait_s:
            try:
                html = page.content()
            except Exception:
                page.wait_for_timeout(1000); continue
            if '__UNIVERSAL_DATA_FOR_REHYDRATION__' in html: break
            page.wait_for_timeout(1000)
        m = SCRIPT_RE.search(html)
        if not m:
            res['json_found'] = False
        else:
            res['json_found'] = True
            scope = json.loads(m.group(1)).get('__DEFAULT_SCOPE__', {})
            ud = scope.get('webapp.user-detail', {})
            res['statusCode'] = ud.get('statusCode')
            ui = ud.get('userInfo') or {}
            u = ui.get('user') or {}
            res['user'] = {k: u.get(k) for k in ('uniqueId', 'nickname', 'verified', 'privateAccount', 'createTime', 'region', 'secUid', 'bioLink')}
            res['signature'] = (u.get('signature') or '')[:160]
            res['statsV2'] = ui.get('statsV2')
    except Exception as e:
        res['error'] = repr(e)
    finally:
        page.close(); ctx.close()
    return res

def list_by_secuid(handle, secuid):
    f = OUT / f'{handle}.json'; err = OUT / f'{handle}.err'
    for attempt in range(1, 4):
        p = subprocess.run([str(YTDLP), '--flat-playlist', '-J', '--playlist-end', str(END), f'tiktokuser:{secuid}'],
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=240)
        err.write_text(p.stderr, encoding='utf-8')
        if p.returncode == 0 and p.stdout.strip():
            f.write_text(p.stdout, encoding='utf-8'); return 0, ''
        if '403' in p.stderr:
            time.sleep(20); continue
        break
    return p.returncode, p.stderr[:300]

if __name__ == '__main__':
    handles = sys.argv[1].split(',')
    do_list = (len(sys.argv) < 3) or (sys.argv[2] != 'nolist')
    summ = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        for h in handles:
            r = probe(browser, h)
            line = {k: r.get(k) for k in ('handle', 'json_found', 'statusCode', 'error')}
            u = r.get('user') or {}
            line.update({'nick': u.get('nickname'), 'region': u.get('region'), 'created': u.get('createTime'), 'private': u.get('privateAccount'), 'bio': r.get('signature')})
            st = r.get('statsV2') or {}
            line.update({'followers': st.get('followerCount'), 'videos': st.get('videoCount')})
            (OUT / f'{h}_secuid.json').write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding='utf-8')
            if do_list and u.get('secUid'):
                rc, e = list_by_secuid(h, u['secUid'])
                line['list_rc'] = rc; line['list_err'] = e.replace('\n', ' | ')[:200]
            print(json.dumps(line, ensure_ascii=False), flush=True)
            summ.append(line)
            time.sleep(4)
        browser.close()
    (OUT / f'_secuid_summary_{int(time.time())}.json').write_text(json.dumps(summ, ensure_ascii=False, indent=1), encoding='utf-8')
