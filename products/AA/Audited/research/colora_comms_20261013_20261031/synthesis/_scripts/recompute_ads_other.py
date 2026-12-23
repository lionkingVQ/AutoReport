# -*- coding: utf-8 -*-
"""
Tính lại độc lập các số của kênh ads_other (quảng cáo ngoài Meta) cho đợt kiểm tra truyền thông Colora 13-31/10/2026.
Chỉ ĐỌC dữ liệu đã có trên đĩa (JSON/CSV/văn bản của agent thu thập và agent kiểm chứng); không gọi mạng; không ghi đè file nào
ngoài synthesis/_scripts/recompute_ads_other_output.json.
Chạy:  PROJECT_CODE=AA python -I -X utf8 products/AA/Audited/research/colora_comms_20261013_20261031/synthesis/_scripts/recompute_ads_other.py
(từ thư mục gốc repo C:\\QH).
"""
import csv
import datetime as dt
import hashlib
import json
import os
import re
import collections

ROOT = 'products/AA/Audited/research/colora_comms_20261013_20261031/'
AO = ROOT + 'ads_other/'
VR = AO + 'verify/_raw/'
MEDIA = 'products/AA/scratchpad/colora-comms-20261103/media/ads_other/'
OUT = ROOT + 'synthesis/_scripts/recompute_ads_other_output.json'

W0 = dt.date(2026, 10, 13)
W1 = dt.date(2026, 10, 31)
UTC = dt.timezone.utc

R = {}
CHECKS = []


def jl(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def rd(p):
    with open(p, encoding='utf-8-sig') as f:
        return f.read()


def d(s):
    return dt.date.fromisoformat(s[:10])


def chk(name, got, expected):
    ok = (got == expected)
    CHECKS.append({'check': name, 'got': got, 'expected': expected, 'ok': ok})
    return ok


def find_key(o, key):
    """Tìm giá trị đầu tiên của khoá `key` trong cấu trúc lồng nhau."""
    if isinstance(o, dict):
        if key in o:
            return o[key]
        for v in o.values():
            r = find_key(v, key)
            if r is not None:
                return r
    elif isinstance(o, list):
        for v in o:
            r = find_key(v, key)
            if r is not None:
                return r
    return None


R['window'] = {'start': str(W0), 'end': str(W1), 'days_inclusive': (W1 - W0).days + 1}
chk('window_days', R['window']['days_inclusive'], 19)

# ------------------------------------------------------------------ A. Apple Ad Repository
A = {}
col = jl(AO + '_raw/apple_repo/colora_app_LAST_YEAR.json')          # collector, GraphQL, đọc 03/11
rest_app = jl(VR + 'apple_rest/ads_APP_6755427681_LAST_YEAR.json')   # kiểm chứng, REST chính thức, lượt trước
rest_dev = jl(VR + 'apple_rest/ads_DEVELOPER_1853816863_LAST_YEAR.json')
rec = jl(VR + 'v2/apple_recheck_20261104.json')                      # kiểm chứng, REST, đọc 04/11 02:20Z

ads = []
for a in rest_app['ads']:
    f, l = d(a['firstImpressionDate']), d(a['lastImpressionDate'])
    assets = [x['pictureUrl'].split('/')[-2] for x in sorted(a['adAssets'], key=lambda z: z['order'])]
    ads.append({
        'adId': a['adId'], 'short': a['adId'][:8], 'country': a['countryOrRegion'], 'placement': a['placement'],
        'format': a['format'], 'legalName': a['legalName'], 'developerName': a['developerName'], 'appName': a['appName'],
        'first': str(f), 'last': str(l), 'days_inclusive': (l - f).days + 1,
        'gap_first_to_window_start_days': (W0 - f).days, 'gap_last_to_window_start_days': (W0 - l).days,
        'audienceRefinement': a['audienceRefinement'], 'defaultLanguageTag': a.get('defaultLanguageTag'),
        'n_adLocaleVariations': len(a.get('adLocaleVariations') or []), 'n_appIconVariations': len(a.get('appIconVariations') or []),
        'subtitle': a['adBanner']['subtitle'], 'inAppPurchases': a['adBanner']['inAppPurchases'],
        'asset_file_names': assets,
    })
ads.sort(key=lambda z: (z['first'], z['adId']))
A['ads'] = ads
A['n_ads_rest_app_last_year'] = len(rest_app['ads'])
A['n_ads_rest_dev_last_year'] = len(rest_dev['ads'])
A['n_ads_graphql_0311'] = len(col['ads'])
A['same_ids_app_dev_graphql'] = (
    sorted(x['adId'] for x in rest_app['ads']) == sorted(x['adId'] for x in rest_dev['ads']) ==
    sorted(x['adId'] for x in col['ads']))
A['all_audienceRefinement_false'] = all(not any(x['audienceRefinement'].values()) for x in ads)
A['all_country_NL'] = all(x['country'] == 'NL' for x in ads)
A['all_same_placement_format'] = len({(x['placement'], x['format']) for x in ads}) == 1
days = set()
for x in ads:
    f, l = d(x['first']), d(x['last'])
    for i in range((l - f).days + 1):
        days.add(f + dt.timedelta(days=i))
A['impression_days_union'] = sorted(str(z) for z in days)
A['impression_days_union_n'] = len(days)
A['ad_days_sum'] = sum(x['days_inclusive'] for x in ads)
A['earliest_first'] = min(x['first'] for x in ads)
A['latest_last'] = max(x['last'] for x in ads)
A['gap_latest_last_to_window_start_days'] = (W0 - d(A['latest_last'])).days
A['gap_earliest_first_to_window_start_days'] = (W0 - d(A['earliest_first'])).days
A['data_end_collector_0311'] = col['meta']['dataEndDate']
A['data_end_recheck_0411'] = rec['APP_LAST_YEAR']['meta']['dataEndDate']
dend = d(A['data_end_recheck_0411'])
A['window_days_covered_by_repo_0411'] = (min(W1, dend) - W0).days + 1
A['window_days_covered_share'] = round(A['window_days_covered_by_repo_0411'] / R['window']['days_inclusive'], 4)
A['window_days_not_covered'] = R['window']['days_inclusive'] - A['window_days_covered_by_repo_0411']
A['repo_lag_days_0411_read'] = (dt.date(2026, 11, 4) - dend).days
A['repo_lag_days_0311_read'] = (dt.date(2026, 11, 3) - d(A['data_end_collector_0311'])).days
A['recheck_0411_ids_equal_rest'] = (
    sorted(r[0] for r in rec['APP_LAST_YEAR']['rows']) == sorted(x['short'] for x in ads))
A['control_totals_0411'] = {k: v['total'] for k, v in rec['control'].items()}
A['control_max_last_page1_0411'] = {k: v['max_last_page1'] for k, v in rec['control'].items()}

pc = jl(VR + 'apple_rest/percountry.json')['per_country']
A['sweep_pairs'] = len(pc)
A['sweep_countries'] = sorted({k.split('|')[1] for k in pc})
A['sweep_countries_n'] = len(A['sweep_countries'])
A['sweep_types'] = sorted({k.split('|')[0] for k in pc})
A['sweep_positive'] = {k: v['n'] for k, v in pc.items() if v['n'] > 0}
chk('apple_sweep_countries', A['sweep_countries_n'], 25)
chk('apple_sweep_positive_only_NL', sorted(A['sweep_positive'].keys()), ['APP|NL', 'DEVELOPER|NL'])

# băm tệp ảnh tài sản của 3 quảng cáo (tải lại độc lập ở lượt kiểm chứng 04/11)
ASSET_DIR = MEDIA + 'verify/apple_assets/'
hashes = {}
for kind in ('icon', 'shot1', 'shot2', 'shot3'):
    hs = []
    for x in ads:
        p = f"{ASSET_DIR}{x['short']}_{kind}.png"
        if os.path.exists(p):
            with open(p, 'rb') as fh:
                hs.append(hashlib.sha256(fh.read()).hexdigest()[:10])
        else:
            hs.append(None)
    hashes[kind] = {'per_ad_in_order': hs, 'all_identical': (len(set(hs)) == 1 and None not in hs)}
A['asset_sha256_prefix'] = hashes
A['asset_file_names_identical_across_ads'] = len({tuple(x['asset_file_names']) for x in ads}) == 1
# so điểm ảnh (băm byte có thể khác nhau chỉ vì siêu dữ liệu nhúng trong tệp PNG)
try:
    from PIL import Image, ImageChops
    pix = {}
    for kind in ('icon', 'shot1', 'shot2', 'shot3'):
        ims = []
        for x in ads:
            ims.append(Image.open(f"{ASSET_DIR}{x['short']}_{kind}.png").convert('RGBA'))
        same = all(ims[0].size == im.size and ImageChops.difference(ims[0], im).getbbox() is None for im in ims[1:])
        pix[kind] = {'size': list(ims[0].size), 'pixel_identical_across_3_ads': same}
    A['asset_pixel_compare'] = pix
except Exception as e:  # PIL không có hoặc thiếu tệp
    A['asset_pixel_compare'] = {'error': repr(e)}
R['apple'] = A

# ------------------------------------------------------------------ B. Google Ads Transparency Center
B = {}
qa = jl(AO + '_raw/gat_suggestions.json')
qb = jl(AO + '_raw/gat_suggestions_batch2.json')
qs = {}
qs.update(qa)
qs.update(qb)
B['n_queries_unique'] = len(qs)
B['n_queries_batch1'] = len(qa)
B['n_queries_batch2'] = len(qb)
B['overlap'] = len(set(qa) & set(qb))


def cat(q):
    ql = q.lower()
    if q == 'Calm.com, Inc.':
        return 'control'
    if 'cozy pages' in ql:
        return 'cozy_pages'
    if ql.startswith('ume'):
        return 'ume'
    if ql.startswith('af'):
        return 'af10'
    if any(k in ql for k in ('didi', 'diana', 'plums', 'ohuhu', 'bright')):
        return 'didi_etc'
    if 'colora' in ql:
        return 'colora'
    return 'other'


B['categories'] = dict(collections.Counter(cat(q) for q in qs))
chk('gat_categories', B['categories'],
    {'control': 1, 'cozy_pages': 1, 'ume': 10, 'af10': 9, 'didi_etc': 9, 'colora': 26})
adv_seen = {}
for q, v in qs.items():
    try:
        t = json.loads(v['text']) if v.get('text') else {}
    except Exception:
        t = {}
    for e in (t.get('1') or []):
        z = e.get('1') or {}
        adv_seen[(z.get('1'), z.get('2'), z.get('3'))] = True
names = sorted({k[0] for k in adv_seen if k[0]})
B['unique_advertiser_records_across_queries'] = len(adv_seen)
ident = re.compile(r'(?i)(getcolora|^colora\b|ume\s?labs|af\s?-?10|didi\s?plums|didiplums)')
B['identity_pattern_hits'] = sorted({n for n in names if ident.search(n)})
v2 = jl(VR + 'v2/gat_recheck_20261104.json')
B['recheck_0411_queries'] = len(v2['suggest'])
B['recheck_0411_queries_with_zero_advertisers'] = sorted(q for q, z in v2['suggest'].items() if z['n_adv'] == 0)
B['recheck_0411_Colora_n_adv'] = v2['suggest']['Colora']['n_adv']
B['recheck_0411_Colora_n_dom'] = v2['suggest']['Colora']['n_dom']
B['recheck_0411_domains_zero'] = {k: z['n_first_page'] for k, z in v2['domains'].items() if z['n_first_page'] == 0}
B['recheck_0411_domains_zero_US'] = {k: z['n_first_page'] for k, z in v2['domains_US'].items() if z['n_first_page'] == 0}
B['recheck_0411_controls'] = {k: {'first_page': z['n_first_page'], 'total_reported': z['total_reported'], 'last_max': z['last_max']}
                              for k, z in v2['domains'].items() if z['n_first_page'] > 0}
cands = {}
for nm in ('Colora Limited', 'Colorasa corp', 'COLORACK LLC'):
    for e in v2['suggest']['Colora']['match_adv']:
        if e[0] == nm:
            cands[nm] = {'id': e[1], 'country': e[2], 'ads_range': e[3]}
B['near_name_advertisers_opened'] = cands
for f in ('getcolora_domain', 'www_getcolora_domain', 'ctrl_calm_domain', 'ctrl_calm_adv_US'):
    p = AO + f'_raw/gat_creatives_{f}.json'
    if os.path.exists(p):
        z = jl(p)
        B.setdefault('creatives_0311', {})[f] = {'creatives': len(z['creatives']), 'pages': z['pages'], 'total_reported': z['total_reported']}
R['google_atc'] = B

# ------------------------------------------------------------------ C. TikTok CCL + Creative Center Top Ads
C = {}
rows = list(csv.DictReader(open(AO + 'ttccl_query_summary.csv', encoding='utf-8-sig')))
full = [r for r in rows if r['source'] == 'ttccl_full']
C['full_rows'] = len(full)
C['full_queries'] = sorted({r['query'] for r in full})
C['full_queries_n'] = len(C['full_queries'])
C['full_windows'] = sorted({r['window'] for r in full})
C['full_rows_total_reported_zero'] = sum(1 for r in full if r['total_reported'] == '0')
C['full_rows_total_reported_capped_5000'] = sum(1 for r in full if r['total_reported'] == '5000')
cA = [r for r in full if r['query'] == 'Colora' and r['window'] == 'A_13oct_3nov'][0]
cB = [r for r in full if r['query'] == 'Colora' and r['window'] == 'B_1jan_12oct'][0]
C['colora_A_0311'] = {'total_reported': int(cA['total_reported']), 'retrieved': int(cA['records_retrieved']), 'containing': int(cA['records_containing_query_string'])}
C['colora_B_0311'] = {'total_reported': int(cB['total_reported']), 'retrieved': int(cB['records_retrieved']), 'containing': int(cB['records_containing_query_string'])}
other = [r for r in rows if r['source'] == 'ttccl_other']
C['other_content_rows'] = len(other)
C['other_content_all_zero'] = all(r['total_reported'] == '0' for r in other)
tv = jl(VR + 'v2/ttccl_recheck_20261104.json')
C['recheck_0411_runs'] = len(tv['res'])
C['recheck_0411_ident_hits_total'] = sum(len(z['ident_hits']) for z in tv['res'].values())
C['recheck_0411_Colora_strict_13_31oct'] = {'total_reported': tv['res']['strict_13_31oct|Colora|qt1']['total_reported'],
                                            'n_advertisers': tv['res']['strict_13_31oct|Colora|qt1']['n_adv']}
C['recheck_0411_Colora_A_13oct_4nov'] = {'total_reported': tv['res']['A_13oct_4nov|Colora|qt1']['total_reported'],
                                         'n_advertisers': tv['res']['A_13oct_4nov|Colora|qt1']['n_adv']}
C['recheck_0411_control_Duolingo_23_31oct'] = tv['control']['Duolingo_23_31oct']['total_reported']
op = jl(VR + 'v2/ttccl_other_probe_20261104.json')
C['other_probe_empty_query_total_0411'] = op['empty']['total']
C['other_probe_brand_names_empty_in_first_98'] = (op['empty']['n'], op['empty']['brand_sample'])
C['other_probe_keyword_queries_zero'] = {k: v['total'] for k, v in op.items() if k.startswith('q:')}
regions = 'AT BE BG CH CY CZ DE DK EE ES FI FR GB GR HR HU IE IS IT LI LT LU LV MT NL NO PL PT RO SE SI SK TR'.split()
C['ccl_regions_n'] = len(regions)
chk('ccl_regions', C['ccl_regions_n'], 33)
ts = jl(AO + '_raw/tt_topads/sorts_colora_US_180.json')
C['topads_US180_unique_seen'] = ts['n_unique']
C['topads_US180_hits_colora'] = len(ts['hits'])
tc = find_key(jl(AO + '_raw/tt_topads/US_180d_colora.json'), 'total_count')
C['topads_US180_total_count'] = tc
if isinstance(tc, int):
    C['topads_US180_behind_login'] = tc - ts['n_unique']
R['tiktok'] = C

# ------------------------------------------------------------------ D. Pinterest
D = {}
pins = jl(AO + '_raw/pinterest_repo/pins_colora_BE.json')
D['pins_n'] = len(pins)
D['pins'] = [{'pin_id': p['pin_id'], 'start': p['ad_details']['start_date'], 'end_collector_0311': p['ad_details']['end_date'],
              'domain': p['domain'], 'advertiser': p['advertiser'], 'age': p['ad_details']['age_buckets'],
              'countries': p['ad_details']['countries']} for p in pins]
D['domains'] = sorted({p['domain'] for p in pins})
ed = jl(VR + 'pinterest_v/v_pinterest_enddate.json')
ends_mid = sorted({e for k, z in ed.items() if k.startswith('colora|BE') for e in z.get('ends', [])})
D['end_dates_verify_pass1_0311_1741Z'] = ends_mid
pr = jl(VR + 'v2/pinterest_recheck_20261104.json')
ends_0411 = sorted({p[2] for p in pr['enddate']['colora|BE|2026-10-13..2026-10-31']['pins']})
D['end_dates_verify_0411'] = ends_0411
D['end_dates_collector_0311'] = sorted({p['end_collector_0311'] for p in D['pins']})
D['lag_days_collector_0311'] = (dt.date(2026, 11, 3) - d(D['end_dates_collector_0311'][-1])).days
D['lag_days_verify_0411'] = (dt.date(2026, 11, 4) - d(ends_0411[-1])).days
D['window_13_31oct_n_pins_0411'] = pr['enddate']['colora|BE|2026-10-13..2026-10-31']['n']
D['window_03_04nov_n_pins_0411'] = pr['enddate']['colora|BE|2026-11-03..2026-11-04']['n']
D['start_to_last_displayed_days'] = sorted({(d(ends_0411[-1]) - d(p['start'])).days for p in D['pins']})
D['scan_colora_countries_n'] = len([k for k in pr['scan'] if k.startswith('colora|')])
D['scan_colora_positive'] = {k: z['n'] for k, z in pr['scan'].items() if k.startswith('colora|') and z['n'] > 0}
D['scan_ColoraApp_positive'] = {k: z['n'] for k, z in pr['scan'].items() if k.startswith('Colora App|') and z['n'] > 0}
D['control_Temu_France_0411'] = pr['control']['Temu.France|FR|2026-10-29..2026-11-04']['n']
win = jl(VR + 'pinterest_v/v_pinterest_window.json')
D['window_threshold_Temu'] = {str(z['days']): z['n'] for k, z in win.items() if k.startswith('Temu.France')}
D['window_threshold_colora'] = {str(z['days']): z['n'] for k, z in win.items() if k.startswith('colora|')}
D['suggest_Colora_n_collector'] = None
sg = AO + '_raw/pinterest_repo/suggestions.json'
if os.path.exists(sg):
    zz = jl(sg)
    cand = find_key(zz, 'Colora')
    D['suggest_Colora_n_collector'] = (len(cand) if isinstance(cand, list) else None)
D['suggest_Colora_n_recheck_0411'] = pr['suggest']['Colora']['n']
chk('pinterest_scan_30', D['scan_colora_countries_n'], 30)
chk('pinterest_positive_only_BE', sorted(D['scan_colora_positive']), ['colora|BE'])
R['pinterest'] = D

# ------------------------------------------------------------------ E. X Ads Repository
E = {}


def snow(i):
    i = int(i)
    if i < 2 ** 32:
        return None  # id cũ, không phải mã kiểu snowflake
    ms = (i >> 22) + 1288834974657
    return dt.datetime.fromtimestamp(ms / 1000, UTC).strftime('%Y-%m-%dT%H:%M:%SZ')


ids = {'getcolora': 1953451227267649536, 'Coloraapp': 1813585227085697024, 'colora_official': 1398639266419200003,
       'colora_app': 2270608608, 'UmeLabs': 1239269551361015809}
E['handles'] = {k: {'id': v, 'created_from_id_T4': snow(v)} for k, v in ids.items()}
xr = jl(VR + 'v2/x_recheck_20261104.json')
E['recheck_0411_user_ids_match'] = all(xr['user'][k]['id_str'] == str(v) for k, v in ids.items())
E['recheck_0411_ads_window_handles_zero'] = {k: z['n'] for k, z in xr['ads_window'].items()}
E['recheck_0411_didiplums_exists'] = (xr['user']['didiplums']['id_str'] is not None)
xs = jl(AO + '_raw/x_ads_search/results.json')
E['collector_countries_n'] = len(xs['countries'])
E['collector_ads_search_nonzero'] = {k: z['n_ads'] for k, z in xs['res'].items() if z.get('n_ads')}
series = collections.OrderedDict()
pat = re.compile(r'^\[(.+?) (\d{4}-\d{2}-\d{2})\.\.(\d{4}-\d{2}-\d{2})\] HTTP (\d+) n=(\d+)')
for line in rd(VR + 'x_cutoff_run1.log').splitlines():
    m = pat.match(line.strip())
    if m:
        series.setdefault(m.group(1), []).append((m.group(2)[:7], int(m.group(5))))
E['cutoff_series'] = {}
for s, lst in series.items():
    nz = [mm for mm, n in lst if n > 0]
    E['cutoff_series'][s] = {'months_scanned': len(lst), 'months_nonzero': nz, 'last_nonzero_month': (nz[-1] if nz else None),
                             'sum_ads': sum(n for _, n in lst)}
lastn = [v['last_nonzero_month'] for v in E['cutoff_series'].values() if v['last_nonzero_month']]
E['cutoff_latest_nonzero_month_any_series'] = max(lastn) if lastn else None
E['cutoff_months_zero_after_latest_for_amazon_DE'] = len([mm for mm, n in series['amazon DE'] if mm > E['cutoff_series']['amazon DE']['last_nonzero_month'] and n == 0])
E['cutoff_series_n'] = len(series)
R['x'] = E

# ------------------------------------------------------------------ F. LinkedIn / Snap / Microsoft
F = {}
li = jl(VR + 'linkedin_v/v_linkedin_results.json')
F['linkedin'] = {}
for z in li:
    j = z['job']
    key = '|'.join(f'{k}={v}' for k, v in j.items() if k not in ('dateOption',))
    F['linkedin'][key] = z['match_line']
F['linkedin_name_hits'] = [x for z in li for x in z.get('name_hits', [])]
sm = jl(VR + 'libs/v_snap_msft_results.json')
snap = sm['snap']
F['snap_queries_n'] = len(snap)
ctrl_names = ('Supercell', 'Spotify', 'King', 'Calm', 'Duolingo')
F['snap_controls'] = {k: snap[k]['n'] for k in ctrl_names}
F['snap_colora_family_n'] = len([k for k in snap if k not in ctrl_names])
F['snap_colora_family_zero_n'] = len([k for k in snap if k not in ctrl_names and snap[k]['n'] == 0])
F['snap_Colora_ads'] = snap['Colora']['n']
F['snap_Colora_accounts_n'] = len(snap['Colora']['accounts'])
F['snap_Colora_accounts_all_Colorado'] = all('Colorado' in a for a in snap['Colora']['accounts'])
ms = sm['msft']
F['msft_Advertisers_Colora_returned_0411'] = ms['Advertisers|Colora']['n']
F['msft_Advertisers_zero_n'] = len([k for k, z in ms.items() if k.startswith('Advertisers|') and k != 'Advertisers|Colora' and z['n'] == 0])
F['msft_Ads_Colora_1331oct'] = (ms['Ads|Colora']['n'], ms['Ads|Colora']['n_adv'], ms['Ads|Colora']['app_hits'])
F['msft_Ads_generic'] = {k.split('|')[1]: (z['n'], z['n_adv'], z['app_hits']) for k, z in ms.items()
                         if k.startswith('Ads|') and k in ('Ads|coloring app', 'Ads|colouring app', 'Ads|adult coloring book')}
adv_c = jl(AO + '_raw/msft_adlib/advertisers_search.json')
F['msft_Advertisers_Colora_collector'] = adv_c['Colora']['count']
R['other_libraries'] = F

# ------------------------------------------------------------------ G. Trang tổng hợp (T3) và đối chiếu số cửa hàng (T2)
G = {}
ag = rd(VR + 'v2/agg_20261104/appgoblin_overview.txt')
ag3 = rd(VR + 'agg/appgoblin_text.txt')


def num(rx, s):
    m = re.search(rx, s)
    return m.group(1) if m else None


G['appgoblin_0411'] = {
    'installs': num(r'(\S+) installs', ag), 'ratings': int(num(r'(\d+) ratings\n', ag)), 'mau': num(r'(\S+) monthly active users', ag),
    'revenue': num(r'(\S+) monthly revenue est', ag), 'iap_share': num(r'IAP (\d+)%', ag), 'ad_share': num(r'Ad (\d+)%', ag),
    'weekly': num(r'Weekly\n(\S+)\n', ag), 'monthly': num(r'Monthly\n(\S+)\n', ag),
    'sdk_scan_date': num(r'last scanned for SDKs on (\d{4}-\d{2}-\d{2})', ag), 'store_last_updated': num(r'Store last updated (.+)', ag)}
G['appgoblin_0311_same_core'] = all(s in ag3 for s in ('9.3K installs', '186 ratings', '2.8K monthly active users'))
G['appgoblin_ad_creatives_text'] = 'No ad creatives found' in rd(VR + 'v2/agg_20261104/appgoblin_ad_creatives.txt')
aa = rd(VR + 'appgoblin/apps_6755427681_ads_txt.txt')
G['appgoblin_app_ads_crawl'] = re.findall(r'(google\.com|facebook\.com)\t(\S+)\t(\d{4}-\d{2}-\d{2})', aa)
mw4 = rd(VR + 'v2/agg_20261104/mwm.txt')
mw3 = rd(VR + 'agg/mwm_text.txt')
G['mwm_total_ratings_0411'] = int(re.search(r'(\d+)\n\nTOTAL RATINGS', mw4).group(1))
G['mwm_total_ratings_0311'] = int(re.search(r'TOTAL RATINGS\D*?(\d+)', mw3.replace('\n', ' ')).group(1)) if re.search(r'TOTAL RATINGS\D*?(\d+)', mw3.replace('\n', ' ')) else None
G['mwm_other_fields_0411'] = {'rank': ('Outside top 30' in mw4 and 'US Free' in mw4 and 'Lifestyle' in mw4), 'downloads_10k_plus': '10k+' in mw4, 'user_rating_4_7': '4.7' in mw4}
it = jl(VR + 'agg/itunes_lookup_by_country.json')['rows']
cnt = {k: v['userRatingCount'] for k, v in it.items() if isinstance(v, dict) and isinstance(v.get('userRatingCount'), int)}
tot = sum(cnt.values())
EU25 = 'at be bg hr cy cz dk ee fi fr de gr hu ie it lv lu nl pl pt ro sk si es se'.split()
eu_sum = sum(cnt.get(c, 0) for c in EU25)
eu_present = [c for c in EU25 if c in cnt]
G['itunes_0311'] = {'storefront_rows': len(it), 'storefronts_with_count': len(cnt), 'sum_userRatingCount': tot,
                    'us': cnt['us'], 'us_share': round(cnt['us'] / tot, 4), 'gb': cnt['gb'], 'gb_share': round(cnt['gb'] / tot, 4),
                    'nl': cnt['nl'], 'nl_share': round(cnt['nl'] / tot, 4),
                    'eu25_present_n': len(eu_present), 'eu25_sum_lower_bound': eu_sum, 'eu25_share_lower_bound': round(eu_sum / tot, 4),
                    'read_utc': jl(VR + 'agg/itunes_lookup_by_country.json')['read_utc']}
G['appgoblin_ratings_vs_us_store_pct'] = round(G['appgoblin_0411']['ratings'] / cnt['us'] - 1, 4)
if G['mwm_total_ratings_0311']:
    G['mwm_0311_vs_store_sum_pct'] = round(G['mwm_total_ratings_0311'] / tot - 1, 4)
G['mwm_ratings_delta_0311_0411'] = (G['mwm_total_ratings_0411'] - G['mwm_total_ratings_0311']) if G['mwm_total_ratings_0311'] else None
G['mwm_ratings_delta_pct'] = round(G['mwm_ratings_delta_0311_0411'] / G['mwm_total_ratings_0311'], 4) if G['mwm_total_ratings_0311'] else None
ios = list(csv.DictReader(open(ROOT + 'ios/ios_listing_by_storefront_20261103.csv', encoding='utf-8-sig')))
nlrow = [r for r in ios if r['storefront'] == 'nl'][0]
G['ios_channel_nl_listing_0311'] = {'name': nlrow['name_page'], 'subtitle': nlrow['subtitle_page'], 'ratings': nlrow['ratings_count_lookup']}
G['ios_channel_sum_27_storefronts'] = sum(int(r['ratings_count_lookup']) for r in ios if r['ratings_count_lookup'].isdigit())
shots = list(csv.DictReader(open(ROOT + 'ios/ios_screenshots_20261103.csv', encoding='utf-8-sig')))
G['ios_channel_shots_0311_first3'] = [{'file': r['original_name'], 'eyebrow': r['eyebrow_text'], 'headline': r['headline_text']} for r in shots[:3]]
R['aggregators_and_store'] = G

# ------------------------------------------------------------------ H. Tín hiệu chính chủ (getcolora.com)
H = {}
LD = VR + 'v2/site_recheck_20261104/'
for nm in ('privacy', 'terms', 'cookies', 'dmca'):
    t = rd(LD + f'legal_{nm}.txt')
    lu = num(r'Last updated:</strong>\s*([A-Za-z]+ \d{1,2}, \d{4})', t)
    ef = num(r'Effective date:</strong>\s*([A-Za-z]+ \d{1,2}, \d{4})', t)
    H[nm] = {'last_updated': lu, 'effective': ef,
             'last_updated_iso': str(dt.datetime.strptime(lu, '%B %d, %Y').date()) if lu else None}
H['privacy_updated_days_before_window'] = (W0 - d(H['privacy']['last_updated_iso'])).days
H['cookies_updated_days_before_window'] = (W0 - d(H['cookies']['last_updated_iso'])).days
H['privacy_updated_days_after_last_apple_ad'] = (d(H['privacy']['last_updated_iso']) - d(A['latest_last'])).days
pv = rd(LD + 'legal_privacy.txt')
H['privacy_mentions'] = {k: (k.lower() in pv.lower()) for k in ('AppsFlyer', 'Google AdMob', 'Meta Audience Network', 'Meta Ads', 'Firebase Analytics', 'RevenueCat', 'house ad')}
H['privacy_mentions_not_named'] = {k: (re.search(r'' + re.escape(k) + r'', pv, re.I) is None) for k in ('Apple Search Ads', 'Apple Ads', 'TikTok', 'Snapchat', 'Pinterest', 'Google Ads', 'AppLovin', 'Unity', 'Adjust')}
H['privacy_ios_attribution_sentence'] = 'iOS installation attribution, campaign measurement and conversion reporting, including selected event postbacks to Meta Ads' in pv
H['app_ads_txt_lines'] = [l for l in rd(LD + 'app-ads.txt.txt').splitlines() if l and not l.startswith('#')]
H['ads_txt_lines'] = [l for l in rd(LD + 'ads.txt.txt').splitlines() if l.strip() and not l.startswith('#')]
root = rd(LD + 'root.txt')
H['home_html_has_adsense_meta'] = 'ca-pub-9680925885058728' in root
H['home_html_script_srcs'] = re.findall(r'<script[^>]*src="([^"]+)"', root)
H['home_html_pixel_pattern_hits'] = {k: bool(re.search(k, root, re.I)) for k in
                                     (r'gtag\(', r'googletagmanager', r'fbq\(', r'connect\.facebook\.net', r'analytics\.tiktok', r'ttq\.', r'snap\.licdn|sc-static\.net', r'pintrk', r'twq\(', r'appsflyer', r'adjust\.com', r'branch\.io')}
H['third_party_hosts_playwright_0411'] = jl(LD + 'third_party_hosts.json')
R['first_party'] = H

# ------------------------------------------------------------------ I. Nền 15-17/10 và đối chiếu chéo kênh
I = {}
b15 = rd('products/AA/Reports/Competitors/all/2026/10/all_competitors_all_20261015_comms-lake-pigment-colora-colorpop_2026-04_2026-10.md')
b17 = rd('products/AA/Reports/Competitors/all/2026/10/all_competitors_all_20261017_imc-blue-ocean-lake-pigment-colora-colorpop_2026-04_2026-10.md')
I['baseline_1015_Meta_from_18_09'] = ('Meta từ ≥18/09' in b15)
I['baseline_1015_FB_page_14_09'] = ('14/09 FB Page' in b15)
I['baseline_1017_earliest_18_09'] = ('ngày bắt đầu sớm nhất thấy được là 18/09/2026' in b17)
I['baseline_1017_checked_tiktok_google_1310'] = ('TikTok Creative Center, TikTok Ad Library (EU) và Google Ads Transparency đã tra ở nhánh quảng cáo ngày 13/10/2026: không thấy nhà quảng cáo Colora' in b17)
I['baseline_mentions_21_09_count_1015_1017'] = (b15.count('21/09'), b17.count('21/09'))
I['baseline_mentions_apple_search_ads_for_colora'] = bool(re.search(r'(?i)colora.{0,120}apple (search )?ads|apple (search )?ads.{0,120}colora', b15 + b17))
I['baseline_mentions_appsflyer_admob_appads'] = bool(re.search(r'(?i)appsflyer|admob|app-ads|ads\.txt|adsense', b15 + b17))
mf = list(csv.DictReader(open('products/AA/Raw Data/UA/Competitor Ads/colora-20261007/manifest.csv', encoding='utf-8-sig')))
I['manifest_1016_colora_US_started'] = sorted({r['started'] for r in mf if r['advertiser'].strip().lower() == 'colora'})
mf2 = list(csv.DictReader(open('products/AA/Raw Data/UA/Competitor Ads/gtm-us-20261017/manifest_meta.csv', encoding='utf-8-sig')))
I['manifest_1017_colora_US_started'] = sorted({r['started'] for r in mf2 if r['advertiser'].strip().lower() == 'colora'})
am = jl(ROOT + 'synthesis/digest_ads_meta.json')
fb = [e for e in am['timeline'] if e['same_event_key'] == 'colora-2026-09-14-fbpage-created'][0]
I['ads_meta_fb_page_created'] = fb['date_utc']
I['ads_meta_fb_page_event_has_text'] = ('Page created on 14 Sep 2026' in fb['event'])
I['ads_meta_earliest_ad_18_09'] = any('18/09' in a['proof'] for a in am['verified_absences'] if 'trước 18/09' in a['claim'])
I['apple_first_to_meta_earliest_days'] = (dt.date(2026, 9, 18) - d(A['earliest_first'])).days
I['apple_first_to_fb_page_days'] = (d(A['earliest_first']) - dt.date(2026, 9, 14)).days
I['apple_last_to_meta_earliest_days'] = (dt.date(2026, 9, 18) - d(A['latest_last'])).days
R['baseline_and_cross_channel'] = I

# ------------------------------------------------------------------ J. Kết quả tự kiểm
R['checks'] = CHECKS
R['checks_all_ok'] = all(c['ok'] for c in CHECKS)
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(R, f, ensure_ascii=False, indent=1)
print('OK ->', OUT)
print('checks_all_ok =', R['checks_all_ok'])
for c in CHECKS:
    if not c['ok']:
        print('MISMATCH', c)
