# Duong kham pha doc lap: theo TAC GIA. Liet ke video moi nhat cua cac creator da tung nhac Colora (tu mau tim kiem cua agent thu thap)
# + 3 handle ung vien cua app (colora.app, getcolora.app, colora) ma agent thu thap chua liet ke duoc (bi bo phan loai quyen chan).
# Chi doc cong khai, khong dang nhap. yt-dlp --flat-playlist (API cong khai cua TikTok qua yt-dlp).
import json, subprocess, sys, time, datetime as dt, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TT = HERE.parent.parent
REPO = TT.parents[5]
YTDLP = REPO / 'tools' / 'bin' / 'yt-dlp.exe'
OUT = REPO / 'products' / 'AA' / 'scratchpad' / 'colora-comms-20261103' / 'media' / 'tt_yt' / 'verify' / 'creators'
OUT.mkdir(parents=True, exist_ok=True)

HANDLES = sys.argv[1].split(',') if len(sys.argv) > 1 else []
END = int(sys.argv[2]) if len(sys.argv) > 2 else 60

def run(handle):
    f = OUT / f'{handle}.json'
    err = OUT / f'{handle}.err'
    for attempt in range(1, 4):
        cmd = [str(YTDLP), '--flat-playlist', '-J', '--playlist-end', str(END), f'https://www.tiktok.com/@{handle}']
        p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=240)
        err.write_text(p.stderr, encoding='utf-8')
        if p.returncode == 0 and p.stdout.strip():
            f.write_text(p.stdout, encoding='utf-8')
            return p.returncode, p.stderr[:300]
        if '403' in p.stderr or 'rate' in p.stderr.lower():
            time.sleep(20)
            continue
        break
    return p.returncode, p.stderr[:400]

for h in HANDLES:
    rc, e = run(h)
    print(h, 'rc=', rc, (e.replace('\n', ' | ')[:200] if rc else ''), flush=True)
    time.sleep(3)
