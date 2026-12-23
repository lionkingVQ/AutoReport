# -*- coding: utf-8 -*-
"""
Tính lại độc lập các số của kênh tt_yt (TikTok + YouTube) cho đợt kiểm tra truyền thông Colora 13-31/10/2026.
Chỉ ĐỌC dữ liệu đã có trên đĩa (CSV/JSON của agent thu thập và agent kiểm chứng); không gọi mạng; không ghi đè file nào ngoài
synthesis/_scripts/recompute_tt_yt_output.json.
Chạy:  PROJECT_CODE=AA python -I -X utf8 products/AA/Audited/research/colora_comms_20261013_20261031/synthesis/_scripts/recompute_tt_yt.py
(từ thư mục gốc repo C:\\QH).
"""
import csv
import datetime as dt
import glob
import gzip
import json
import os
import re
import statistics as st
import collections

ROOT = 'products/AA/Audited/research/colora_comms_20261013_20261031/'
TT = ROOT + 'tt_yt/'
SCR = 'products/AA/scratchpad/colora-comms-20261103/media/tt_yt/'
BASE17 = 'products/AA/Audited/research/gtm_us_coloring_20261017/social/'
OUT = ROOT + 'synthesis/_scripts/recompute_tt_yt_output.json'

UTC = dt.timezone.utc
W0 = dt.datetime(2026, 10, 13, 0, 0, 0, tzinfo=UTC)
W1 = dt.datetime(2026, 10, 31, 23, 59, 59, tzinfo=UTC)
READ = dt.datetime(2026, 11, 3, 9, 35, 0, tzinfo=UTC)  # mốc đọc số công khai của agent kiểm chứng (~09:35Z)
BASELINE_READ = dt.datetime(2026, 10, 17, 12, 0, 0, tzinfo=UTC)  # giờ trong ngày không rõ, dùng 12:00Z làm mốc xấp xỉ

R = {}


def P(s):
    return dt.datetime.strptime(s, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=UTC)


def fmt(t):
    return t.strftime('%Y-%m-%dT%H:%M:%SZ')


def hms(td):
    s = int(td.total_seconds())
    d, rem = divmod(s, 86400)
    h, rem = divmod(rem, 3600)
    m, sec = divmod(rem, 60)
    return f'{d} ngày {h} giờ {m} phút {sec} giây'


def id_to_dt(i):
    return dt.datetime.fromtimestamp(int(i) >> 32, UTC)


def read_csv(p):
    with open(p, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------------ A. TikTok @didiplums
rows = read_csv(TT + 'tiktok_didiplums_videos_20261103.csv')
for r in rows:
    r['t'] = P(r['date_utc'])
rows.sort(key=lambda r: r['t'], reverse=True)
flat = json.load(open(SCR + 'verify/v_tt_didi_flat.json', encoding='utf-8'))['entries']
ids_a = {r['video_id'] for r in rows}
ids_b = {str(e['id']) for e in flat}
ts_b = {str(e['id']): dt.datetime.fromtimestamp(int(e['timestamp']), UTC) for e in flat}
diff_createtime = max(abs((r['t'] - ts_b[r['video_id']]).total_seconds()) for r in rows if r['video_id'] in ts_b)
decoded = {r['video_id']: id_to_dt(r['video_id']) for r in rows}
max_id_vs_ct = max(abs((r['t'] - decoded[r['video_id']]).total_seconds()) for r in rows)
inw_ct = [r for r in rows if W0 <= r['t'] <= W1]
inw_id = [r for r in rows if W0 <= decoded[r['video_id']] <= W1]
before = [r for r in rows if r['t'] < W0][0]
after = [r for r in rows if r['t'] > W1][-1]
gap = after['t'] - before['t']
r26 = sorted([r for r in rows if r['t'].year == 2026], key=lambda r: r['t'])
gaps = []
for a, b in zip(r26[:-1], r26[1:]):
    gaps.append(((b['t'] - a['t']).total_seconds() / 86400, fmt(a['t']), fmt(b['t'])))
gaps_sorted = sorted(gaps, reverse=True)
rank = 1 + sum(1 for g in gaps if g[0] > gap.total_seconds() / 86400 + 1e-9)
col = [r for r in rows if r['mentions_colora_in_caption'].lower() == 'true']

# số đọc lại của agent kiểm chứng (09:30-10:20Z) ưu tiên hơn số danh sách phẳng (07:30Z)
recheck = {r['id']: r for r in read_csv(TT + 'verify/metrics_recheck_20261103.csv')}
view_now = {}
for r in col:
    view_now[r['video_id']] = int(r['view_count'])
for k in ('tt-01', 'tt-02'):
    view_now[recheck[k]['video_id']] = int(recheck[k]['view'])

col_pre = [r for r in col if W0 > r['t'] >= P('2026-08-31T00:00:00Z')]
col_pre_sorted = sorted(col_pre, key=lambda r: r['t'])
last_col = max(col, key=lambda r: r['t'])

base17 = {r['content_url'].rsplit('/', 1)[-1]: r for r in read_csv(BASE17 + 'third_party_creator_sample.csv')
          if r['platform'] == 'TikTok' and r['creator_handle'] == '@didiplums'}
delta = []
for r in col_pre_sorted:
    vid = r['video_id']
    if vid in base17:
        b = base17[vid]
        v0 = int(b['views_or_plays'])
        v1 = view_now[vid]
        delta.append({'date_utc': r['date_utc'], 'video_id': vid, 'view_17_10': v0, 'view_03_11': v1,
                      'delta_view': v1 - v0, 'delta_pct': round((v1 - v0) / v0 * 100, 1),
                      'like_17_10': int(b['likes']), 'like_03_11': int(r['like_count']) if vid not in [recheck['tt-01']['video_id']] else int(recheck['tt-01']['like']),
                      'per_day': round((v1 - v0) / 17.0, 1)})
d_tot0 = sum(d['view_17_10'] for d in delta)
d_tot1 = sum(d['view_03_11'] for d in delta)

R['A_didi_tiktok'] = {
    'n_collector_csv': len(rows), 'n_verifier_flat': len(flat), 'id_sets_equal': ids_a == ids_b,
    'max_abs_diff_createTime_between_two_listings_s': diff_createtime,
    'max_abs_diff_createTime_vs_id_decoded_s': max_id_vs_ct,
    'n_in_window_by_createTime': len(inw_ct), 'n_in_window_by_id_decoded': len(inw_id),
    'newest': rows[0]['date_utc'], 'oldest': rows[-1]['date_utc'],
    'neighbor_before': {'id': before['video_id'], 'date_utc': before['date_utc']},
    'neighbor_after': {'id': after['video_id'], 'date_utc': after['date_utc']},
    'gap_days': round(gap.total_seconds() / 86400, 3), 'gap_text': hms(gap),
    'n_posts_2026': len(r26), 'n_gaps_2026': len(gaps), 'gap_rank_2026': rank,
    'median_gap_2026_days': round(st.median([g[0] for g in gaps]), 2),
    'top5_gaps_2026': [(round(g[0], 2), g[1], g[2]) for g in gaps_sorted[:5]],
    'n_colora_caption_total': len(col),
    'colora_caption_videos': [{'date_utc': r['date_utc'], 'video_id': r['video_id'], 'view_03_11': view_now[r['video_id']],
                               'duration_s': r['duration_s']} for r in sorted(col, key=lambda r: r['t'])],
    'colora_pre_window_videos': [r['date_utc'] for r in col_pre_sorted],
    'colora_pre_window_span_days': round((col_pre_sorted[-1]['t'] - col_pre_sorted[0]['t']).total_seconds() / 86400, 2),
    'colora_pre_window_view_min_max': (min(view_now[r['video_id']] for r in col_pre_sorted), max(view_now[r['video_id']] for r in col_pre_sorted)),
    'last_colora_video': last_col['date_utc'],
    'days_last_colora_to_window_start': round((W0 - last_col['t']).total_seconds() / 86400, 2),
    'days_last_colora_to_window_end': round((W1 - last_col['t']).total_seconds() / 86400, 2),
    'days_last_colora_to_read': round((READ - last_col['t']).total_seconds() / 86400, 2),
    'n_posts_after_last_colora_video': sum(1 for r in rows if r['t'] > last_col['t']),
    'views_17_10_vs_03_11': delta,
    'views_sum_3_videos_17_10': d_tot0, 'views_sum_3_videos_03_11': d_tot1,
    'views_sum_delta': d_tot1 - d_tot0, 'views_sum_delta_pct': round((d_tot1 - d_tot0) / d_tot0 * 100, 1),
    'views_sum_per_day_17d': round((d_tot1 - d_tot0) / 17.0, 1),
}
# video ra mắt 26/03: số trong báo cáo nền 17/10 (đọc 13/10) -> 03/11
v_launch_now = view_now[[r for r in col if r['date_utc'].startswith('2026-03-26')][0]['video_id']]
R['A_didi_tiktok']['launch_video_26_03'] = {
    'view_13_10_baseline_report': 125200, 'view_15_10_baseline_report_15_10': 125800, 'view_03_11': v_launch_now,
    'delta_vs_13_10': v_launch_now - 125200, 'delta_pct_vs_13_10': round((v_launch_now - 125200) / 125200 * 100, 1),
    'per_day_21d': round((v_launch_now - 125200) / 21.0, 1),
    'share_of_6_colora_videos_views_pct': round(v_launch_now / sum(view_now.values()) * 100, 1),
    'sum_views_6_colora_videos_03_11': sum(view_now.values()),
}
R['A_didi_tiktok']['profile'] = {
    'followers_03_11_statsV2': 32354, 'followers_03_11_display': 32400, 'followers_17_10_baseline_rounded': 32200,
    'delta_vs_17_10': 32354 - 32200, 'delta_pct': round((32354 - 32200) / 32200 * 100, 2),
    'per_day_17d': round((32354 - 32200) / 17.0, 1),
    'delta_range_if_baseline_rounding_pm50': (32354 - 32250, 32354 - 32150),
}
# 2026 theo tháng
bym = collections.Counter(r['t'].strftime('%Y-%m') for r in r26)
R['A_didi_tiktok']['posts_2026_by_month'] = dict(sorted(bym.items()))
# nhịp "xung rồi lặng": video trong 31/08-01/10 (gồm hai đầu theo ngày) và sau video Colora cuối
pulse = [r for r in rows if P('2026-08-31T00:00:00Z') <= r['t'] < P('2026-10-02T00:00:00Z')]
after_last = [r for r in rows if r['t'] > last_col['t']]
R['A_didi_tiktok']['pulse_31_08_to_01_10'] = {
    'n_posts': len(pulse), 'n_colora_caption': sum(1 for r in pulse if r['mentions_colora_in_caption'].lower() == 'true'),
    'after_last_colora_n_posts': len(after_last),
    'after_last_colora_n_colora_caption': sum(1 for r in after_last if r['mentions_colora_in_caption'].lower() == 'true'),
    'sum_views_4_pre_window_colora_videos_03_11': sum(view_now[r['video_id']] for r in col_pre_sorted),
    'share_colora_caption_in_2026': f"{len(col)}/{len(r26)}",
}

# ------------------------------------------------------------------ B. YouTube @DidiPlums
yrows = read_csv(TT + 'youtube_didiplums_shorts_20261103.csv')
un = json.load(open(TT + 'verify/yt_unavailable_19_dates.json', encoding='utf-8'))
un_dt = {}
for u in un:
    t = dt.datetime.fromisoformat(u['publishDate']).astimezone(UTC)
    un_dt[u['video_id']] = t
dates = []
n_detail_ok = 0
for r in yrows:
    if r['detail_status'] == 'ok' and r['date_utc']:
        dates.append((P(r['date_utc']), r['video_id']))
        n_detail_ok += 1
    elif r['video_id'] in un_dt:
        dates.append((un_dt[r['video_id']], r['video_id']))
dates.sort(reverse=True)
yr = collections.Counter(d[0].year for d in dates)
yinw = [d for d in dates if W0 <= d[0] <= W1]
R['B_didi_youtube'] = {
    'n_rows': len(yrows), 'n_detail_ok': n_detail_ok, 'n_unavailable_with_date_from_watch_page': len(un_dt),
    'n_with_date_total': len(dates), 'n_in_window': len(yinw),
    'newest': fmt(dates[0][0]), 'second_newest': fmt(dates[1][0]), 'third_newest': fmt(dates[2][0]),
    'gap_newest_to_second_days': round((dates[0][0] - dates[1][0]).total_seconds() / 86400, 1),
    'gap_second_to_third_days': round((dates[1][0] - dates[2][0]).total_seconds() / 86400, 1),
    'days_newest_to_window_start': round((W0 - dates[0][0]).total_seconds() / 86400, 2),
    'unavailable_19_min_max_utc': (fmt(min(un_dt.values())), fmt(max(un_dt.values()))),
    'unavailable_19_any_in_window': any(W0 <= t <= W1 for t in un_dt.values()),
    'shorts_by_year': dict(sorted(yr.items())),
    'yt01_views_03_11': 266, 'tiktok_26_03_views_03_11': v_launch_now,
    'yt01_views_pct_of_tiktok_same_footage': round(266 / v_launch_now * 100, 2),
}

# ------------------------------------------------------------------ C. Bài của người khác trong cửa sổ (TikTok)
mr = read_csv(TT + 'verify/metrics_recheck_20261103.csv')
ugc_ids = ['tt-04', 'tt-05', 'tt-06', 'tt-07', 'new-1', 'new-2', 'new-3']
ind_ids = ['tt-08', 'tt-09']
by = {r['id']: r for r in mr}


def num(r, k):
    return int(r[k]) if r[k] != '' else 0


def tot(ids, k):
    return sum(num(by[i], k) for i in ids)


ugc = []
for i in ugc_ids + ind_ids:
    r = by[i]
    t = P(r['date_utc_createTime'])
    ugc.append({'id': i, 'date_utc': r['date_utc_createTime'], 'in_window': W0 <= t <= W1,
                'age_days_at_read': int((READ - t).total_seconds() // 86400),
                'hours_after_window_start': round((t - W0).total_seconds() / 3600, 1),
                'hours_before_window_end': round((W1 - t).total_seconds() / 3600, 2),
                'view': num(r, 'view'), 'like': num(r, 'like'), 'comment': num(r, 'comment'),
                'share_shareCount': num(r, 'share_shareCount'), 'save_collectCount': num(r, 'save_collectCount')})
direct_views = [num(by[i], 'view') for i in ugc_ids]
claire_ids = ['tt-05', 'tt-06', 'tt-07', 'new-1', 'new-2', 'new-3']
claire_views = [num(by[i], 'view') for i in claire_ids]
R['C_ugc_in_window'] = {
    'n_in_window_total_listed': len(ugc_ids) + len(ind_ids), 'n_direct_colora_name': len(ugc_ids), 'n_indirect_didi_only': len(ind_ids),
    'items': ugc,
    'direct_sum_view': sum(direct_views), 'direct_sum_like': tot(ugc_ids, 'like'), 'direct_sum_comment': tot(ugc_ids, 'comment'),
    'direct_sum_share': tot(ugc_ids, 'share_shareCount'), 'direct_sum_save': tot(ugc_ids, 'save_collectCount'),
    'tt04_view': num(by['tt-04'], 'view'),
    'tt04_share_of_direct_view_pct': round(num(by['tt-04'], 'view') / sum(direct_views) * 100, 1),
    'claire_6_colora_posts_views': sorted(claire_views), 'claire_6_colora_posts_sum_view': sum(claire_views),
    'claire_6_colora_posts_median_view': st.median(claire_views),
    'all_9_listed_sum_view': sum(direct_views) + tot(ind_ids, 'view'),
    'tt04_over_median_of_other_6': round(num(by['tt-04'], 'view') / st.median(claire_views), 1),
}

# creator scan (agent kiểm chứng) – tính lại bằng regex chặt, loại thực thể trùng tên
CR = SCR + 'verify/creators/'
strict = re.compile(r'(?<![a-z])colora(?![a-z])|coloraapp|getcolora|colora app', re.I)
didi_rx = re.compile(r'didi ?plums', re.I)
scan = read_csv(TT + 'verify/creator_scan_20261103.csv')
excl = {'coloraclub', 'hellocolora', 'colora.world', 'colora.us', 'usecolora', 'colora.app', 'colora', 'colora.studio',
        'coloraart', 'coloraus', 'getcolora.app'}
tot_before = tot_in = tot_after = 0
scan_rows = []
claire_in = []
claire_other = []
didi_only_in_window = []
mention_months = collections.Counter()
for r in scan:
    h = r['handle']
    if h in excl or int(r['n_listed'] or 0) == 0:
        continue
    fp = CR + h + '.json'
    if not os.path.exists(fp):
        continue
    ents = json.load(open(fp, encoding='utf-8'))['entries']
    nb = ni = na = 0
    n_in_window_posts = 0
    for e in ents:
        t = dt.datetime.fromtimestamp(int(e['timestamp']), UTC)
        txt = (e.get('description') or e.get('title') or '')
        hit = bool(strict.search(txt))
        if W0 <= t <= W1:
            n_in_window_posts += 1
        if hit:
            mention_months[t.strftime('%Y-%m')] += 1
            if t < W0:
                nb += 1
            elif t <= W1:
                ni += 1
            else:
                na += 1
        if h == 'claire_colors' and W0 <= t <= W1:
            rec = (fmt(t), str(e['id']), int(e.get('view_count') or 0), hit or 'coloraapp' in txt.lower())
            (claire_in if rec[3] else claire_other).append(rec)
        if (not hit) and didi_rx.search(txt) and W0 <= t <= W1:
            didi_only_in_window.append({'handle': h, 'date_utc': fmt(t), 'id': str(e['id']), 'view': int(e.get('view_count') or 0),
                                        'like': int(e.get('like_count') or 0), 'comment': int(e.get('comment_count') or 0),
                                        'share_shareCount': int(e.get('repost_count') or 0), 'save': int(e.get('save_count') or 0),
                                        'hours_before_window_end': round((W1 - t).total_seconds() / 3600, 2),
                                        'caption_first_140': txt[:140].replace('\n', ' ')})
    tot_before += nb
    tot_in += ni
    tot_after += na
    scan_rows.append({'handle': h, 'n_listed': len(ents), 'oldest': fmt(min(dt.datetime.fromtimestamp(int(e['timestamp']), UTC) for e in ents))[:10],
                      'newest': fmt(max(dt.datetime.fromtimestamp(int(e['timestamp']), UTC) for e in ents))[:10],
                      'n_posts_in_window': n_in_window_posts, 'app_mentions_before': nb, 'app_mentions_in_window': ni, 'app_mentions_after': na})
R['C_creator_scan_strict_recount'] = {
    'n_creators_scanned_with_posts': len(scan_rows), 'app_mentions_before_window': tot_before, 'app_mentions_in_window': tot_in,
    'app_mentions_after_window_to_03_11': tot_after, 'by_month_all_scanned': dict(sorted(mention_months.items())),
    'rows': scan_rows,
    'claire_colors_in_window_posts_total': len(claire_in) + len(claire_other),
    'claire_colors_colora_posts_in_window': len(claire_in),
    'claire_colora_views_sorted': sorted(x[2] for x in claire_in),
    'claire_colora_median_view': st.median(x[2] for x in claire_in),
    'claire_other_posts_in_window': len(claire_other),
    'claire_other_median_view': st.median(x[2] for x in claire_other),
    'didi_only_posts_in_window_not_in_main_list': didi_only_in_window,
}

# ------------------------------------------------------------------ D. Dò tài khoản/kênh của app
hp = read_csv(TT + 'handle_probe_20261103.csv')
hx = read_csv(TT + 'verify/handle_probe_extra_20261103.csv')


def final_status(rows_, plat):
    # lấy kết luận cuối cùng cho mỗi handle (ưu tiên dòng có kết luận chắc)
    best = {}
    for r in rows_:
        if r['platform'] != plat:
            continue
        h = r['handle']
        k = r['ket_luan']
        if h not in best or (best[h].startswith('chưa kết luận') and not k.startswith('chưa kết luận')):
            best[h] = k
    return best


tt_final = final_status(hp, 'TikTok')
yt_final = final_status(hp, 'YouTube')
controls_tt = {'zq7xkv_nonexist_93817', 'qpw83jd_fakehandle_5521', 'didiplums'}
controls_yt = {'zq7xkv_nonexist_93817', 'qpw83jd_fakehandle_5521', 'DidiPlums'}
tt_cand = {h: k for h, k in tt_final.items() if h not in controls_tt}
yt_cand = {h: k for h, k in yt_final.items() if h not in controls_yt and h != 'colorapage'}
tt_extra = {r['handle']: r['result'] for r in hx if r['platform'] == 'TikTok'}
yt_extra = {r['handle']: r['result'] for r in hx if r['platform'] == 'YouTube'}
tt_extra_cand = {h: v for h, v in tt_extra.items() if h not in controls_tt}
yt_extra_cand = {h: v for h, v in yt_extra.items() if h not in controls_yt}
def union_status(coll, extra):
    """Gộp kết quả hai agent: tồn tại nếu một trong hai thấy tồn tại; ngược lại không tồn tại."""
    out = {}
    for h, k in coll.items():
        out[h] = 'exists' if k.startswith('tồn tại') else ('not_found' if k.startswith('không tồn tại') else 'unresolved')
    for h, v in extra.items():
        cur = out.get(h)
        if v == 'EXISTS':
            out[h] = 'exists'
        elif cur is None:
            out[h] = 'not_found'
    return out


tt_union = union_status(tt_cand, tt_extra_cand)
yt_union = union_status(yt_cand, yt_extra_cand)
R['D_handle_probe_union'] = {
    'tiktok_union_candidates': len(tt_union), 'tiktok_union_not_found': sum(1 for v in tt_union.values() if v == 'not_found'),
    'tiktok_union_exist_other_entity': sum(1 for v in tt_union.values() if v == 'exists'),
    'tiktok_union_unresolved': sum(1 for v in tt_union.values() if v == 'unresolved'),
    'tiktok_overlap_handles': sorted(set(tt_cand) & set(tt_extra_cand)),
    'youtube_union_candidates': len(yt_union), 'youtube_union_not_found': sum(1 for v in yt_union.values() if v == 'not_found'),
    'youtube_union_exist_other_channel': sum(1 for v in yt_union.values() if v == 'exists'),
    'youtube_overlap_handles': sorted(set(yt_cand) & set(yt_extra_cand)),
}
R['D_handle_probe'] = {
    'tiktok_collector_unique_handles': len(tt_final), 'tiktok_collector_candidates': len(tt_cand),
    'tiktok_collector_not_exist_10221': sum(1 for k in tt_cand.values() if k.startswith('không tồn tại')),
    'tiktok_collector_exist_but_other': sum(1 for k in tt_cand.values() if k == 'tồn tại'),
    'tiktok_collector_unresolved': sum(1 for k in tt_cand.values() if k.startswith('chưa kết luận')),
    'youtube_collector_unique_handles': len(yt_final) + 1, 'youtube_collector_candidates_404': sum(1 for k in yt_cand.values() if k.startswith('không tồn tại')),
    'tiktok_verifier_unique_handles_incl_3_controls': len(tt_extra), 'tiktok_verifier_candidates': len(tt_extra_cand),
    'tiktok_verifier_exist': sum(1 for v in tt_extra_cand.values() if v == 'EXISTS'),
    'tiktok_verifier_not_found': sum(1 for v in tt_extra_cand.values() if v != 'EXISTS'),
    'youtube_verifier_unique_handles_incl_3_controls': len(yt_extra), 'youtube_verifier_candidates': len(yt_extra_cand),
    'youtube_verifier_exist': sum(1 for v in yt_extra_cand.values() if v == 'EXISTS'),
    'youtube_verifier_not_found': sum(1 for v in yt_extra_cand.values() if v != 'EXISTS'),
    'tiktok_union_candidate_handles': len(set(tt_cand) | set(tt_extra_cand)),
    'youtube_union_candidate_handles': len(set(yt_cand) | set(yt_extra_cand)),
}

# ------------------------------------------------------------------ E. Mẫu tìm kiếm
sq = read_csv(TT + 'search_queries_20261103.csv')
tt_ids = {}
for fp in sorted(glob.glob(SCR + 'tt_search/tt_search_general_g*.json')):
    for q in json.load(open(fp, encoding='utf-8')):
        for it in q.get('items') or []:
            tt_ids[str(it['id'])] = it
fp0 = SCR + 'tag/tt_search_q_colora_20coloring_20app.json'
n_first = 0
for it in json.load(open(fp0, encoding='utf-8')).get('items') or []:
    n_first += 1
    tt_ids.setdefault(str(it['id']), it)


def item_dt(it):
    if it.get('date_utc'):
        return P(it['date_utc'])
    if it.get('createTime'):
        return dt.datetime.fromtimestamp(int(it['createTime']), UTC)
    return id_to_dt(it['id'])


kw = re.compile(r'(?<![a-z])colora(?![a-z])|coloraapp|getcolora|didi ?plums', re.I)
hits = []
for it in tt_ids.values():
    txt = ' '.join([str(it.get('desc') or ''), str(it.get('author_uniqueId') or ''), str(it.get('author_nickname') or ''),
                    ' '.join(map(str, it.get('hashtags') or [])), str(it.get('textExtra') or '')])
    if kw.search(txt):
        hits.append(it)
hits_in = [it for it in hits if W0 <= item_dt(it) <= W1]
R['E_search_samples'] = {
    'tiktok_queries_logged_csv': sum(1 for r in sq if r['platform'] == 'TikTok'),
    'tiktok_queries_total_incl_first_attempt': sum(1 for r in sq if r['platform'] == 'TikTok') + 1,
    'tiktok_unique_videos': len(tt_ids),
    'tiktok_unique_in_window': sum(1 for it in tt_ids.values() if W0 <= item_dt(it) <= W1),
    'tiktok_keyword_hits': len(hits), 'tiktok_keyword_hits_in_window': len(hits_in),
    'tiktok_keyword_hits_in_window_list': sorted([(fmt(item_dt(it)), it.get('author_uniqueId'), str(it['id'])) for it in hits_in]),
    'tiktok_queries_zero_results': sum(1 for r in sq if r['platform'] == 'TikTok' and r['n_results'] == '0'),
    'youtube_queries': sum(1 for r in sq if r['platform'] == 'YouTube'),
}
# YouTube
ydate = {}
for fp in glob.glob(SCR + 'search/yt_search_q*.jsonl.gz'):
    with gzip.open(fp, 'rt', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    e = json.loads(line)
                    ydate[e['id']] = e
                except Exception:
                    pass
yrel = set()
for fp in glob.glob(SCR + 'search/yt_rel_*.json'):
    for e in json.load(open(fp, encoding='utf-8')).get('entries') or []:
        yrel.add(e['id'])
ysh = set()
for fp in glob.glob(SCR + 'search/yt_shortsfilter_*.json'):
    for e in json.load(open(fp, encoding='utf-8')).get('entries') or []:
        ysh.add(e['id'])
yin = [e for e in ydate.values() if e.get('timestamp') and W0 <= dt.datetime.fromtimestamp(e['timestamp'], UTC) <= W1]
ycol = re.compile(r'(?<![a-z])colora(?![a-z])|getcolora|ume labs|6755427681', re.I)
ydidi = re.compile(r'didi ?plums', re.I)


def ytxt(e):
    return ' '.join(str(e.get(k) or '') for k in ('title', 'description', 'channel', 'uploader')) + ' ' + ' '.join(e.get('tags') or [])


R['E_search_samples'].update({
    'youtube_unique_date_sorted': len(ydate), 'youtube_unique_relevance': len(yrel), 'youtube_unique_shorts_filter': len(ysh),
    'youtube_unique_union': len(set(ydate) | yrel | ysh),
    'youtube_date_sorted_range': (fmt(min(dt.datetime.fromtimestamp(e['timestamp'], UTC) for e in ydate.values())),
                                  fmt(max(dt.datetime.fromtimestamp(e['timestamp'], UTC) for e in ydate.values()))),
    'youtube_date_sorted_in_window': len(yin),
    'youtube_in_window_colora_app_hits': sum(1 for e in yin if ycol.search(ytxt(e))),
    'youtube_in_window_didi_hits_full_metadata_group': sum(1 for e in yin if ydidi.search(ytxt(e))),
})

# ------------------------------------------------------------------ F. Kiểm tĩnh: Linktree, getcolora.com, hồ sơ TikTok
html = open(SCR + 'identity/body_linktree.raw', encoding='utf-8', errors='replace').read()
m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
nd = json.loads(m.group(1))


def find_links(o):
    if isinstance(o, dict):
        if isinstance(o.get('links'), list) and o['links'] and isinstance(o['links'][0], dict) and 'url' in o['links'][0]:
            return o['links']
        for v in o.values():
            r_ = find_links(v)
            if r_:
                return r_
    elif isinstance(o, list):
        for v in o:
            r_ = find_links(v)
            if r_:
                return r_
    return None


links = find_links(nd)
gc = open(SCR + 'identity/body_getcolora_com_.raw', encoding='utf-8', errors='replace').read()
hrefs = re.findall(r'href=["\']([^"\']+)["\']', gc)
R['F_static'] = {
    'linktree_n_links': len(links),
    'linktree_colora_position': next((i for i, l in enumerate(links, 1) if '6755427681' in (l.get('url') or '')), None),
    'linktree_has_google_play': any('play.google.com' in (l.get('url') or '') for l in links),
    'linktree_first_title': links[0].get('title'),
    'getcolora_com_n_hrefs': len(hrefs), 'getcolora_com_hrefs': hrefs,
    'getcolora_com_has_social_link': any(re.search(r'tiktok|youtube|instagram|facebook|twitter|x\.com|pinterest|threads', h, re.I) for h in hrefs),
}
tag = {}
for t in ['coloraapp', 'colora', 'getcolora']:
    s = open(SCR + f'tag/tt_tag_{t}.json', encoding='utf-8', errors='replace').read()
    mm = re.search(r'"statsV2":\s*\{[^}]*"videoCount":\s*"(\d+)"[^}]*"viewCount":\s*"(\d+)"', s)
    tag[t] = {'videoCount': int(mm.group(1)), 'viewCount': int(mm.group(2))} if mm else None
R['F_static']['tiktok_tag_stats_03_11_collector'] = tag
pf = json.load(open(SCR + 'profiles_didi/tt_profile_playwright_summary.json', encoding='utf-8'))
R['F_static']['tiktok_profile_summary_keys'] = list(pf.keys()) if isinstance(pf, dict) else None

# ------------------------------------------------------------------ G. Mốc biên & tổng hợp mốc thời gian
R['G_boundaries'] = {
    'tt09_hours_before_window_end': round((W1 - P('2026-10-31T15:17:20Z')).total_seconds() / 3600, 2),
    'tt10_hours_after_window_end': round((P('2026-11-01T08:32:36Z') - W1).total_seconds() / 3600, 2),
    'tt04_hours_after_window_start': round((P('2026-10-14T19:53:28Z') - W0).total_seconds() / 3600, 2),
    'window_days_inclusive': 19,
}
R['meta'] = {'window_utc': [fmt(W0), fmt(W1)], 'read_ts_assumed': fmt(READ), 'baseline_read_ts_assumed': fmt(BASELINE_READ)}

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(R, f, ensure_ascii=False, indent=1, default=str)

print(json.dumps(R, ensure_ascii=False, indent=1, default=str))
