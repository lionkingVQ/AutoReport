# Dung cac bang bang chung (CSV) cua agent kiem chung tu du lieu tho trong scratchpad. Khong ghi username nguoi dung thuong.
import csv
import datetime as dt
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
VER = HERE.parent
REPO = VER.parents[6]
M = REPO / 'products' / 'AA' / 'scratchpad' / 'colora-comms-20261103' / 'media' / 'tt_yt' / 'verify'
CRE = M / 'creators'
W0 = dt.datetime(2026, 10, 13, tzinfo=dt.timezone.utc).timestamp()
W1 = dt.datetime(2026, 10, 31, 23, 59, 59, tzinfo=dt.timezone.utc).timestamp()
PAT = re.compile(r'(?<![a-z])colora(?![a-z])|getcolora|coloraapp|didi\s*plums|didiplums|ume\s*labs', re.I)
DIRECT = re.compile(r'(?<![a-z])colora(?![a-z])|getcolora|coloraapp', re.I)


def iso(ts):
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


# 1) metrics_recheck_20261103.csv  (doc lai khoang 09:30-10:20Z ngay 03/11/2026)
old_items = {r['id']: r for r in csv.DictReader(open(VER.parent / 'items.csv', encoding='utf-8-sig'))}
flat = {str(e['id']): e for e in json.load(open(M / 'v_tt_didi_flat.json', encoding='utf-8'))['entries']}
creator_ent = {}
for f in CRE.glob('*.json'):
    if f.name.startswith('_') or f.name.endswith('_secuid.json'):
        continue
    try:
        j = json.load(open(f, encoding='utf-8'))
    except Exception:
        continue
    if not isinstance(j, dict):
        continue
    for e in j.get('entries') or []:
        creator_ent[str(e['id'])] = e
ids = {'tt-01': '7691000038583029005', 'tt-02': '7691759157589986574', 'tt-03': '7693100067636481293',
       'tt-04': '7696614039245344018', 'tt-05': '7696712413747498271', 'tt-06': '7697462953208974622',
       'tt-07': '7699680262938053919', 'tt-08': '7702497578247523597', 'tt-09': '7702851335837748500',
       'tt-10': '7703117924772400397', 'new-1': '7697687053055692063', 'new-2': '7700612904839662879',
       'new-3': '7701526335188946206'}
rows = []
for k, vid in ids.items():
    e = creator_ent.get(vid) or flat.get(vid)
    if k in ('tt-01', 'tt-02', 'tt-03', 'tt-10'):
        e = flat.get(vid)
    if not e:
        continue
    ts = e['timestamp']
    rows.append({'id': k, 'platform': 'TikTok', 'video_id': vid, 'date_utc_createTime': iso(ts),
                 'date_utc_from_id_snowflake': iso(int(vid) >> 32), 'in_window': W0 <= ts <= W1,
                 'read_utc': '2026-11-03 09:30-10:20Z', 'view': e.get('view_count'), 'like': e.get('like_count'),
                 'comment': e.get('comment_count'), 'share_shareCount': e.get('repost_count'),
                 'save_collectCount': e.get('save_count'),
                 'collector_metrics_text': (old_items.get(k) or {}).get('metrics', '')})
yt = [('yt-01', '18M86LoTjTA', '2026-08-31T21:45:52Z', 266, 14, 1), ('yt-02', 'tXCnHIlFx_A', '2025-10-01T22:51:47Z', 2603, 64, 6),
      ('yt-03', '3n78eOEiXhI', '2025-07-16T23:27:30Z', 7355, 264, 5), ('yt-04', 'AycW_bLgBfY', '2026-04-15T09:34:41Z', 335, 39, 10),
      ('yt-05', 'BcTrj3xeLHU', '2026-03-27T20:38:05Z', 187, 19, 8)]
for k, vid, d, v, l, c in yt:
    rows.append({'id': k, 'platform': 'YouTube', 'video_id': vid, 'date_utc_createTime': d, 'date_utc_from_id_snowflake': '',
                 'in_window': False, 'read_utc': '2026-11-03 09:50Z', 'view': v, 'like': l, 'comment': c,
                 'share_shareCount': '', 'save_collectCount': '',
                 'collector_metrics_text': (old_items.get(k) or {}).get('metrics', '')})
with open(VER / 'metrics_recheck_20261103.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print('metrics rows', len(rows))

# 2) creator_scan_20261103.csv
out = []
for f in sorted(CRE.glob('*.json')):
    if f.name.startswith('_') or f.name.endswith('_secuid.json'):
        continue
    try:
        j = json.load(open(f, encoding='utf-8'))
    except Exception:
        continue
    if not isinstance(j, dict):
        continue
    ents = j.get('entries') or []
    if not ents:
        out.append({'handle': f.stem, 'n_listed': 0})
        continue
    ts = [e['timestamp'] for e in ents]
    inwin = [e for e in ents if W0 <= e['timestamp'] <= W1]
    d_in = [e for e in inwin if DIRECT.search(e.get('description') or '')]
    dp_in = [e for e in inwin if PAT.search(e.get('description') or '') and not DIRECT.search(e.get('description') or '')]
    out.append({'handle': f.stem, 'n_listed': len(ents), 'newest_utc': iso(max(ts)), 'oldest_utc': iso(min(ts)),
                'n_in_window': len(inwin),
                'colora_mentions_all_listed': len([e for e in ents if DIRECT.search(e.get('description') or '')]),
                'colora_mentions_in_window': len(d_in), 'ids_colora_in_window': ' '.join(str(e['id']) for e in d_in),
                'didi_only_in_window': len(dp_in), 'ids_didi_only_in_window': ' '.join(str(e['id']) for e in dp_in)})
keys = ['handle', 'n_listed', 'newest_utc', 'oldest_utc', 'n_in_window', 'colora_mentions_all_listed',
        'colora_mentions_in_window', 'ids_colora_in_window', 'didi_only_in_window', 'ids_didi_only_in_window']
with open(VER / 'creator_scan_20261103.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=keys)
    w.writeheader()
    w.writerows(out)
print('creator rows', len(out))

# 3) handle_probe_extra_20261103.csv  (TikTok oEmbed + YouTube GET)
tt_rows = []
for line in open(M / 'oembed_handles_batch1.log', encoding='utf-8'):
    m = re.match(r'(\S+)\s+HTTP (\d+) (EXISTS|NOT-FOUND/ERR|UNKNOWN)\s+(.*)', line.strip())
    if not m:
        continue
    title = ''
    mt = re.search(r'"title":"([^"]*)"', m.group(4))
    if mt:
        title = mt.group(1).replace("'s Creator Profile", '')
    tt_rows.append({'platform': 'TikTok', 'route': 'oEmbed profile', 'handle': m.group(1), 'http': m.group(2),
                    'result': m.group(3), 'display_name': title})
yt_probe = [
    ('zq7xkv_nonexist_93817', 404, ''), ('DidiPlums', 200, 'Didi Plums Coloring'), ('colorahq', 404, ''), ('coloraapp_', 404, ''),
    ('coloraios', 404, ''), ('getcoloraapp', 404, ''), ('joincolora', 404, ''), ('trycolora', 404, ''), ('usecolora', 404, ''),
    ('coloracozy', 404, ''), ('colorastudio', 200, 'Colora Studio'), ('coloraart', 200, 'Colora Art'), ('coloraworld', 404, ''),
    ('coloraco', 404, ''), ('hellocolora', 404, ''), ('coloralife', 404, ''), ('coloraclub', 200, 'Coloraclub'),
    ('colorapp', 200, 'ColorApp'), ('coloraapps', 404, ''), ('coloraus', 200, 'Coloraus'), ('umelabs', 200, 'UmeLabs'),
    ('umelabsapp', 404, ''), ('af10srl', 404, ''), ('colora_hq', 404, ''), ('colorathecoloringapp', 404, ''),
    ('colora.cozy', 404, ''), ('colora_official', 404, ''), ('coloraofficial', 200, 'Colora Music'), ('colorabyumelabs', 404, ''),
    ('ColoraCommunity', 404, ''), ('ColoraColoring', 404, ''), ('coloracoloringcommunity', 404, ''),
    ('ColoraAppOfficial', 404, ''), ('qpw83jd_fakehandle_5521', 404, '')]
yt_rows = [{'platform': 'YouTube', 'route': 'GET /@handle', 'handle': h, 'http': str(c),
            'result': 'EXISTS' if c == 200 else 'NOT-FOUND/ERR', 'display_name': n} for h, c, n in yt_probe]
rel_tt = {'hellocolora': 'khac: sach to mau in (thuong hieu Colora khac)', 'colora.us': 'khac: sach to mau in, tao 03/10/2026, 3 video 03/10',
          'usecolora': 'khac: do dung tre em (Brazil)', 'colora.world': 'khac: video satisfying/printables 2025',
          'coloraclub': 'khac: ban nhac su kien', 'colora.studio': 'khac: ca nhan, 0 video', 'coloraart': 'khac: ca nhan, 0 video',
          'colorapp': 'khac: Color App (Bi)', 'coloraus': 'khac: ca nhan, 0 video', 'af10': 'khac: ca nhan, 0 video (tao 2015)'}
rel_yt = {'colorastudio': 'khac: thi nghiem bong bay nuoc/mau', 'coloraart': 'khac: tranh acrylic (Colora Art)',
          'coloraclub': 'khac: kenh trong/khong lien quan', 'colorapp': 'khac: ColorApp (17 sub)', 'coloraus': 'khac: kenh trong',
          'umelabs': 'khac: kenh hoc lap trinh (UmeLabs), khong co bang chung lien quan Ume Labs cua app', 'coloraofficial': 'khac: Colora Music'}
for r in tt_rows + yt_rows:
    r['identity_note'] = (rel_tt if r['platform'] == 'TikTok' else rel_yt).get(r['handle'], '')
    if r['identity_note'].startswith('khac: ca nhan'):
        r['display_name'] = ''  # tai khoan ca nhan cua nguoi dung thuong: khong luu ten hien thi
with open(VER / 'handle_probe_extra_20261103.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=['platform', 'route', 'handle', 'http', 'result', 'display_name', 'identity_note'])
    w.writeheader()
    w.writerows(tt_rows + yt_rows)
print('handle rows', len(tt_rows), len(yt_rows), 'tt exists', sum(1 for r in tt_rows if r['result'] == 'EXISTS'),
      'yt exists', sum(1 for r in yt_rows if r['result'] == 'EXISTS'))
