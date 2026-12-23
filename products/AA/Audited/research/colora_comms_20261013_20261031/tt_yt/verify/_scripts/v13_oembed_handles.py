# Kiem tra ton tai handle TikTok bang oEmbed cong khai (khong WAF, khong dang nhap) — duong khac voi Chromium cua agent thu thap.
# Co handle gia lam doi chung (phai tra loi loi) va handle that (phai tra JSON).
import json, sys, time
from pathlib import Path
import requests
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'
S = requests.Session(); S.headers.update({'User-Agent': UA})
handles = sys.argv[1].split(',')
rows = []
for h in handles:
    try:
        r = S.get('https://www.tiktok.com/oembed', params={'url': f'https://www.tiktok.com/@{h}'}, timeout=30)
        body = r.text[:200].replace('\n', ' ')
        try:
            j = r.json()
        except Exception:
            j = {}
        status = 'EXISTS' if j.get('title', '').endswith('Creator Profile') else ('NOT-FOUND/ERR' if 'code' in j else 'UNKNOWN')
        rows.append((h, r.status_code, status, body[:110]))
        print(f'{h:34s} HTTP {r.status_code} {status:14s} {body[:90]}', flush=True)
    except Exception as e:
        print(h, 'ERR', repr(e), flush=True)
    time.sleep(1.5)
