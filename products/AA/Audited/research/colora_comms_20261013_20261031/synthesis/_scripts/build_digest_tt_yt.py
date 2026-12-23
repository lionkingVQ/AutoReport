# -*- coding: utf-8 -*-
"""
Dựng digest_tt_yt.json (kênh TikTok + YouTube) từ: kết quả thu thập + kết quả kiểm chứng độc lập + số tính lại
(recompute_tt_yt_output.json). Nội dung chữ do người chốt viết tay; MỌI số phái sinh được đối chiếu bằng assert với
bản tính lại để lệch số thì dừng.
Chạy:  PROJECT_CODE=AA python -I -X utf8 <đường dẫn script này>   (từ thư mục gốc repo C:\\QH)
"""
import json

ROOT = 'products/AA/Audited/research/colora_comms_20261013_20261031/'
SYN = ROOT + 'synthesis/'
R = json.load(open(SYN + '_scripts/recompute_tt_yt_output.json', encoding='utf-8'))
A, B, C, S, D, U, E, F, G = (R['A_didi_tiktok'], R['B_didi_youtube'], R['C_ugc_in_window'], R['C_creator_scan_strict_recount'],
                             R['D_handle_probe'], R['D_handle_probe_union'], R['E_search_samples'], R['F_static'], R['G_boundaries'])

# ---------------------------------------------------------------- kiểm số (dừng nếu lệch bản tính lại)
assert A['n_collector_csv'] == 198 and A['n_verifier_flat'] == 198 and A['id_sets_equal']
assert A['n_in_window_by_createTime'] == 0 and A['n_in_window_by_id_decoded'] == 0
assert A['gap_text'] == '26 ngày 23 giờ 53 phút 42 giây' and A['gap_rank_2026'] == 3 and A['n_gaps_2026'] == 23
assert A['n_posts_2026'] == 24 and A['n_colora_caption_total'] == 6 and A['median_gap_2026_days'] == 10.12
assert A['pulse_31_08_to_01_10']['n_posts'] == 5 and A['pulse_31_08_to_01_10']['n_colora_caption'] == 4
assert A['pulse_31_08_to_01_10']['after_last_colora_n_posts'] == 2 and A['pulse_31_08_to_01_10']['after_last_colora_n_colora_caption'] == 0
assert A['days_last_colora_to_window_start'] == 11.25 and A['days_last_colora_to_window_end'] == 30.25 and A['days_last_colora_to_read'] == 32.65
assert A['views_sum_3_videos_17_10'] == 30228 and A['views_sum_3_videos_03_11'] == 42302 and A['views_sum_delta'] == 12074
assert A['views_sum_delta_pct'] == 39.9 and A['views_sum_per_day_17d'] == 710.2
assert A['launch_video_26_03']['delta_vs_13_10'] == 7300 and A['launch_video_26_03']['delta_pct_vs_13_10'] == 5.8
assert A['launch_video_26_03']['per_day_21d'] == 347.6 and A['launch_video_26_03']['sum_views_6_colora_videos_03_11'] == 180784
assert A['launch_video_26_03']['share_of_6_colora_videos_views_pct'] == 73.3
assert A['profile']['delta_vs_17_10'] == 154 and A['profile']['delta_pct'] == 0.48
assert A['pulse_31_08_to_01_10']['sum_views_4_pre_window_colora_videos_03_11'] == 45392
assert B['n_rows'] == 68 and B['n_in_window'] == 0 and B['n_detail_ok'] == 49 and B['n_unavailable_with_date_from_watch_page'] == 19
assert B['shorts_by_year'] == {'2024': 53, '2025': 14, '2026': 1} and B['gap_newest_to_second_days'] == 334.0
assert B['days_newest_to_window_start'] == 42.09 and B['yt01_views_pct_of_tiktok_same_footage'] == 0.2
assert C['n_direct_colora_name'] == 7 and C['direct_sum_view'] == 10131 and C['tt04_share_of_direct_view_pct'] == 83.8
assert C['claire_6_colora_posts_median_view'] == 191.5 and C['claire_6_colora_posts_sum_view'] == 1638 and C['all_9_listed_sum_view'] == 10569
assert C['direct_sum_like'] == 605 and C['direct_sum_comment'] == 71 and C['direct_sum_share'] == 114 and C['direct_sum_save'] == 338
assert S['n_creators_scanned_with_posts'] == 17 and S['app_mentions_before_window'] == 30 and S['app_mentions_in_window'] == 7
assert S['app_mentions_after_window_to_03_11'] == 0 and S['claire_colora_median_view'] == 191.5 and S['claire_other_median_view'] == 331.5
assert S['claire_colors_in_window_posts_total'] == 20 and S['claire_other_posts_in_window'] == 14
assert U['tiktok_union_candidates'] == 100 and U['tiktok_union_not_found'] == 83 and U['tiktok_union_exist_other_entity'] == 17
assert U['youtube_union_candidates'] == 41 and U['youtube_union_not_found'] == 34 and U['youtube_union_exist_other_channel'] == 7
assert E['tiktok_unique_videos'] == 230 and E['tiktok_keyword_hits'] == 33 and E['tiktok_keyword_hits_in_window'] == 6
assert E['youtube_unique_union'] == 549 and E['youtube_date_sorted_in_window'] == 167 and E['youtube_in_window_colora_app_hits'] == 0
assert F['linktree_n_links'] == 13 and F['linktree_colora_position'] == 2 and not F['linktree_has_google_play']
assert F['getcolora_com_n_hrefs'] == 5 and not F['getcolora_com_has_social_link']
assert abs(G['tt09_hours_before_window_end'] - 8.71) < 0.01 and abs(G['tt10_hours_after_window_end'] - 8.54) < 0.01

TT_DIDI = 'https://www.tiktok.com/@didiplums/video/'

# ---------------------------------------------------------------- 1. Mốc thời gian
timeline = [
    {'date_utc': '2025-07-16T23:27:30Z', 'in_window': False, 'actor': 'founder',
     'event': 'Short YouTube 58 giây “NEW TOOL for all Ohuhu lovers!” giới thiệu bộ tạo bảng màu miễn phí cho marker Ohuhu (chỉ đọc tiêu đề và số, chưa xem hình); không nhắc Colora; khớp mô tả “The Palette Generator you already love, built right in” của Short 31/08/2026 nên có thể là tiền thân của tính năng trong app (suy luận T4); 7.355 view lúc đọc 03/11.',
     'tier': 'T2', 'refs': ['yt-03'], 'url': 'https://www.youtube.com/shorts/3n78eOEiXhI', 'verification': 'confirmed',
     'colora_related': 'indirect', 'same_event_key': 'founder-2025-07-16-2327-yt-short', 'boundary_flag': False,
     'role': 'mốc neo (YouTube @DidiPlums, Short thứ 3 mới nhất)'},
    {'date_utc': '2025-10-01T22:51:47Z', 'in_window': False, 'actor': 'founder',
     'event': 'Short YouTube 39 giây, tiêu đề “If you remember this, you definitely grew up in the ‘90s 👀 #coloringbook #alcoholmarkers” (mô tả trống; chỉ đọc tiêu đề và số, chưa xem hình); không nhắc Colora; Short mới thứ 2 của kênh, cách Short mới nhất 334 ngày; 2.603 view lúc đọc 03/11.',
     'tier': 'T2', 'refs': ['yt-02'], 'url': 'https://www.youtube.com/shorts/tXCnHIlFx_A', 'verification': 'confirmed',
     'colora_related': 'no', 'same_event_key': 'founder-2025-10-01-2251-yt-short', 'boundary_flag': False,
     'role': 'mốc neo (YouTube @DidiPlums, Short thứ 2 mới nhất)'},
    {'date_utc': '2026-03-27T20:38:05Z', 'in_window': False, 'actor': 'third_party',
     'event': 'Video YouTube 13 phút “March Completed Coloring Pages Part 2” của kênh steph108 (@steph10892) có dòng “Colora App” kèm liên kết App Store trong mô tả; 187 view lúc đọc 03/11.',
     'tier': 'T2', 'refs': ['yt-05'], 'url': 'https://www.youtube.com/watch?v=BcTrj3xeLHU', 'verification': 'confirmed',
     'colora_related': 'yes', 'same_event_key': 'third_party-2026-03-27-2038-yt-video', 'boundary_flag': False,
     'role': 'mốc neo (video YouTube của người khác có liên kết Colora)'},
    {'date_utc': '2026-04-15T09:34:41Z', 'in_window': False, 'actor': 'third_party',
     'event': 'Video YouTube 23 phút “April Completed Coloring Pages Mid Month Update” của kênh steph108 có dòng “Colora App” kèm liên kết App Store trong mô tả; 335 view lúc đọc 03/11; là video có liên kết Colora gần cửa sổ nhất tìm thấy trên YouTube.',
     'tier': 'T2', 'refs': ['yt-04'], 'url': 'https://www.youtube.com/watch?v=AycW_bLgBfY', 'verification': 'confirmed',
     'colora_related': 'yes', 'same_event_key': 'third_party-2026-04-15-0934-yt-video', 'boundary_flag': False,
     'role': 'mốc neo (video YouTube của người khác có liên kết Colora)'},
    {'date_utc': '2026-08-31T21:45:52Z', 'in_window': False, 'actor': 'founder',
     'event': 'Short YouTube 65 giây “BIG NEWS for the coloring community!” giới thiệu Colora (“What if coloring had its own app? Well, I built it.”): là bản đăng lại cùng đoạn phim với video TikTok 26/03/2026 (17/17 khung cùng mốc giây trùng cảnh, phụ đề và khung cuối chỉ có nút App Store; chỉ khác mô tả); Short mới nhất của kênh, trước cửa sổ 42,1 ngày; 266 view lúc đọc 03/11.',
     'tier': 'T1', 'refs': ['yt-01'], 'url': 'https://www.youtube.com/shorts/18M86LoTjTA', 'verification': 'confirmed',
     'colora_related': 'yes', 'same_event_key': 'founder-2026-08-31-2145-yt-short', 'boundary_flag': False,
     'role': 'mốc neo (YouTube @DidiPlums, Short mới nhất)'},
    {'date_utc': '2026-10-01T17:54:50Z', 'in_window': False, 'actor': 'founder',
     'event': 'Video TikTok 33 giây của @didiplums, chữ mở đầu “I replaced doomscrolling with this”, quay iPad tô trang “CUTE COLA” trong app (2 giây đầu thấy biểu tượng app Colora trên màn hình chính và màn khởi động chữ “colora”); không lời thoại, không link; là video TikTok nhắc Colora cuối cùng của Didi tới hết 03/11 (3.090 view lúc đọc 03/11).',
     'tier': 'T1', 'refs': ['tt-02'], 'url': TT_DIDI + '7691759157589986574', 'verification': 'corrected',
     'colora_related': 'yes', 'same_event_key': 'founder-2026-10-01-1754-tiktok-video', 'boundary_flag': False,
     'role': 'mốc neo (TikTok @didiplums, video Colora cuối)'},
    {'date_utc': '2026-10-05T08:38:54Z', 'in_window': False, 'actor': 'founder',
     'event': 'Video TikTok 46 giây Didi Plums × Ohuhu #OhuhuColorAndBlend Challenge (chữ “COLOR THIS PAGE FOR A CHANCE TO WIN AN OHUHU MARKER SET!”, “Download this free page”, “Link in bio”); không nhắc và không hiện Colora; là bài cuối của @didiplums trước cửa sổ (1.669 view lúc đọc 03/11).',
     'tier': 'T1', 'refs': ['tt-03'], 'url': TT_DIDI + '7693100067636481293', 'verification': 'corrected',
     'colora_related': 'no', 'same_event_key': 'founder-2026-10-05-0838-tiktok-video', 'boundary_flag': False,
     'role': 'mốc neo (TikTok @didiplums, bài kề trước cửa sổ)'},
    {'date_utc': '2026-10-14T03:37:57Z', 'in_window': True, 'actor': 'third_party',
     'event': '@abotellod_crafts đăng bài tô marker ghi công “Ilustradora: @didiplums” và “Marcadores: @Ohuhuart” (591 view lúc đọc 03/11); không nhắc Colora; chỉ đọc chú thích và số do nền tảng trả (chưa xem hình), do kiểm chứng ghi nhận qua đường theo tác giả nhưng không đưa vào danh sách chính.',
     'tier': 'T2', 'refs': ['ttx-01'], 'url': 'https://www.tiktok.com/@abotellod_crafts/video/7696362652431355142',
     'verification': 'missed-by-collector', 'colora_related': 'indirect', 'same_event_key': 'third_party-2026-10-14-0337-tiktok-post',
     'boundary_flag': False},
    {'date_utc': '2026-10-14T19:53:28Z', 'in_window': True, 'actor': 'third_party',
     'event': '@abotellod_crafts (Colombia) đăng video 41 giây tiếng Tây Ban Nha giới thiệu Colora “es como una red social hecha para quienes amamos coloriar”, quay màn hình iPhone (luồng bài, Buddy Coloring, trang hôm nay của Didi, Ohuhu Palette Generator, thử thách), ghi công “Autora: @didiplums”, cờ nền tảng isAd=false và không #ad; 8.493 view lúc đọc 03/11, là bài của người khác có nhiều view nhất trong cửa sổ.',
     'tier': 'T1', 'refs': ['tt-04'], 'url': 'https://www.tiktok.com/@abotellod_crafts/video/7696614039245344018',
     'verification': 'confirmed', 'colora_related': 'yes', 'same_event_key': 'third_party-2026-10-14-1953-tiktok-video',
     'boundary_flag': False},
    {'date_utc': '2026-10-15T02:15:20Z', 'in_window': True, 'actor': 'third_party',
     'event': '@claire_colors đăng bài ảnh tác phẩm “WITCH DIPLOMA” tô kỹ thuật số, chú thích nói hoàn thành trong một buddy color challenge trên “the Colora coloring app by @didiplums” (ảnh không hiện giao diện Colora; Colora chỉ ở chú thích, T2); 172 view lúc đọc 03/11.',
     'tier': 'T1', 'refs': ['tt-05'], 'url': 'https://www.tiktok.com/@claire_colors/photo/7696712413747498271',
     'verification': 'confirmed', 'colora_related': 'yes', 'same_event_key': 'third_party-2026-10-15-0215-tiktok-photo',
     'boundary_flag': False},
    {'date_utc': '2026-10-15T22:02:40Z', 'in_window': True, 'actor': 'third_party',
     'event': '@anablendscolour đăng “Cemetery Welcome! From Spooky Nights by @didiplums” (349 view lúc đọc 03/11); chỉ nhắc Didi Plums, không nhắc Colora; chỉ đọc chú thích và số (chưa xem hình), do kiểm chứng ghi nhận qua đường theo tác giả.',
     'tier': 'T2', 'refs': ['ttx-02'], 'url': 'https://www.tiktok.com/@anablendscolour/video/7697018418104372502',
     'verification': 'missed-by-collector', 'colora_related': 'indirect', 'same_event_key': 'third_party-2026-10-15-2202-tiktok-post',
     'boundary_flag': False},
    {'date_utc': '2026-10-17T02:47:46Z', 'in_window': True, 'actor': 'third_party',
     'event': '@claire_colors đăng ảnh trang “Spooky Nights” của Didi (ma tắm bọt, sách “JOB”) tô xám viền cầu vồng pastel, chú thích “digitally colored using the Colora app on iOS” (ảnh không hiện giao diện Colora); 170 view lúc đọc 03/11.',
     'tier': 'T1', 'refs': ['tt-06'], 'url': 'https://www.tiktok.com/@claire_colors/photo/7697462953208974622',
     'verification': 'confirmed', 'colora_related': 'yes', 'same_event_key': 'third_party-2026-10-17-0247-tiktok-photo',
     'boundary_flag': False},
    {'date_utc': '2026-10-17T17:17:29Z', 'in_window': True, 'actor': 'third_party',
     'event': '@claire_colors đăng bài ảnh (5 ảnh) đánh giá bộ marker ChroMuse 80 màu và app tạo bảng màu của ChroMuse, nhắc Colora làm mốc so sánh “I was hoping it would be similar to Colora where I could color my pages myself with their colors” (5 ảnh không hiện giao diện Colora; chủ đề chính là sản phẩm khác); 395 view lúc đọc 03/11.',
     'tier': 'T1', 'refs': ['ttv-01'], 'url': 'https://www.tiktok.com/@claire_colors/photo/7697687053055692063',
     'verification': 'missed-by-collector', 'colora_related': 'yes', 'same_event_key': 'third_party-2026-10-17-1717-tiktok-photo',
     'boundary_flag': False},
    {'date_utc': '2026-10-23T02:12:06Z', 'in_window': True, 'actor': 'third_party',
     'event': '@claire_colors đăng trình chiếu 16 giây gồm 6 trang tô kỹ thuật số, Colora chỉ xuất hiện qua hashtag #ColoraApp (chú thích không gọi tên app; không hiện giao diện); 172 view lúc đọc 03/11.',
     'tier': 'T1', 'refs': ['tt-07'], 'url': 'https://www.tiktok.com/@claire_colors/video/7699680262938053919',
     'verification': 'corrected', 'colora_related': 'yes', 'same_event_key': 'third_party-2026-10-23-0212-tiktok-video',
     'boundary_flag': False},
    {'date_utc': '2026-10-25T14:32:05Z', 'in_window': True, 'actor': 'third_party',
     'event': '@claire_colors đăng bài so vạch thử màu 8 marker ChroMuse với Ohuhu, chú thích “Used an uploaded photo to both Colora and ChroMuse to pick the marker colors respectively” (chỉ lấy được ảnh bìa, không hiện Colora); 518 view lúc đọc 03/11.',
     'tier': 'T2', 'refs': ['ttv-02'], 'url': 'https://www.tiktok.com/@claire_colors/photo/7700612904839662879',
     'verification': 'missed-by-collector', 'colora_related': 'yes', 'same_event_key': 'third_party-2026-10-25-1432-tiktok-photo',
     'boundary_flag': False},
    {'date_utc': '2026-10-26T21:53:57Z', 'in_window': True, 'actor': 'third_party',
     'event': '@anablendscolour đăng “Autumn Moodboard combinado con pumpkin patch challenge. Book: Fluffy Hygge by @didiplums” (304 view lúc đọc 03/11); chỉ nhắc Didi Plums, không nhắc Colora; chỉ đọc chú thích và số (chưa xem hình).',
     'tier': 'T2', 'refs': ['ttx-03'], 'url': 'https://www.tiktok.com/@anablendscolour/video/7701098126060293409',
     'verification': 'missed-by-collector', 'colora_related': 'indirect', 'same_event_key': 'third_party-2026-10-26-2153-tiktok-post',
     'boundary_flag': False},
    {'date_utc': '2026-10-28T01:35:39Z', 'in_window': True, 'actor': 'third_party',
     'event': '@claire_colors đăng trình chiếu 33,7 giây gồm 3 trang Bobbie Goods (quán cà phê bí ngô, nhà bí ngô, ruộng bí ngô) tô kỹ thuật số, chú thích “Colored digitally in Colora app (iOS)” (không hiện giao diện Colora; trang không phải của Didi); 211 view lúc đọc 03/11.',
     'tier': 'T1', 'refs': ['ttv-03'], 'url': 'https://www.tiktok.com/@claire_colors/video/7701526335188946206',
     'verification': 'missed-by-collector', 'colora_related': 'yes', 'same_event_key': 'third_party-2026-10-28-0135-tiktok-video',
     'boundary_flag': False},
    {'date_utc': '2026-10-30T16:25:04Z', 'in_window': True, 'actor': 'third_party',
     'event': '@holly_hobby74 đăng video 42 giây tô marker sách “Halloween Countdown” (Steph Mortimer) bằng bảng màu từ “DidiPlums Ohuhu Generator Palette” (trang web mang tên “Didi Plums”, mã Ohuhu YG215, Y28, YR03, YR43, BV38, GG03); không nhắc và không hiện app Colora; 264 view lúc đọc 03/11.',
     'tier': 'T1', 'refs': ['tt-08'], 'url': 'https://www.tiktok.com/@holly_hobby74/video/7702497578247523597',
     'verification': 'corrected', 'colora_related': 'indirect', 'same_event_key': 'third_party-2026-10-30-1625-tiktok-video',
     'boundary_flag': False},
    {'date_utc': '2026-10-31T15:17:20Z', 'in_window': True, 'actor': 'third_party',
     'event': '@everydaywithmaii đăng video 14 giây tô trang giấy “Spooky Times” của Didi (chân trang in sẵn “Full book on Amazon →” và mã QR), cảm ơn @didiplums; không nhắc Colora; 174 view lúc đọc 03/11; cách biên cuối cửa sổ 8 giờ 43 phút.',
     'tier': 'T1', 'refs': ['tt-09'], 'url': 'https://www.tiktok.com/@everydaywithmaii/video/7702851335837748500',
     'verification': 'corrected', 'colora_related': 'indirect', 'same_event_key': 'third_party-2026-10-31-1517-tiktok-video',
     'boundary_flag': True},
    {'date_utc': '2026-10-31T23:03:59Z', 'in_window': True, 'actor': 'third_party',
     'event': '@anablendscolour đăng “Spooky Checkmate! From Spooky Nights book by @didiplums” (293 view lúc đọc 03/11); chỉ nhắc Didi Plums, không nhắc Colora; chỉ đọc chú thích và số (chưa xem hình); cách biên cuối cửa sổ 56 phút.',
     'tier': 'T2', 'refs': ['ttx-04'], 'url': 'https://www.tiktok.com/@anablendscolour/video/7702971588039232801',
     'verification': 'missed-by-collector', 'colora_related': 'indirect', 'same_event_key': 'third_party-2026-10-31-2303-tiktok-post',
     'boundary_flag': True},
    {'date_utc': '2026-11-01T08:32:36Z', 'in_window': False, 'actor': 'founder',
     'event': 'Video TikTok 41 giây của @didiplums tô trang sách “Spooky Nights” (chữ mở đầu “One last spooky night…”), lời kêu gọi mua sách trên Amazon trong chú thích; không nhắc và không hiện Colora; là bài mới nhất của @didiplums tới 03/11, đăng sau biên cuối cửa sổ 8 giờ 33 phút (chữ mở đầu trùng reel Instagram 31/10 nêu trong brief, chưa đối chiếu hình; có thể là đăng chéo nền tảng, suy luận T4); 988 view lúc đọc 03/11.',
     'tier': 'T1', 'refs': ['tt-10'], 'url': TT_DIDI + '7703117924772400397', 'verification': 'corrected',
     'colora_related': 'no', 'same_event_key': 'founder-2026-11-01-0832-tiktok-video', 'boundary_flag': True,
     'role': 'mốc neo (TikTok @didiplums, bài kề sau cửa sổ)'},
]

# ---------------------------------------------------------------- 2. Phát hiện
findings = [
    {'claim': '@didiplums không đăng video TikTok nào trong 13–31/10/2026; video nhắc Colora gần nhất là 01/10/2026 (cách hết cửa sổ 30,3 ngày) và sau đó chỉ có 2 video, cả hai không nhắc Colora.',
     'evidence': 'Liệt kê 198/198 video (khớp videoCount 198 của hồ sơ; liệt kê độc lập lần hai ra đúng cùng tập ID; ngày theo createTime và theo mã ID đều không có mục nào trong cửa sổ; trang nhúng công khai là đường thứ ba). Bài kề trước 05/10/2026 08:38:54Z (Didi × Ohuhu, không Colora) và bài kề sau 01/11/2026 08:32:36Z (sách Spooky Nights, không Colora), cả hai đã xem hình; khoảng trống 26 ngày 23 giờ 53 phút 42 giây, dài thứ 3 trong 23 khoảng của năm 2026 (trung vị 10,12 ngày; dài nhất 40,07 và 38,03 ngày; hạng 3 mong manh vì hơn khoảng 26/03→22/04 dài 26,94 ngày chỉ ≈1,5 giờ). Từ 31/08 đến 01/10, 4 trong 5 video của Didi nhắc Colora; sau 01/10, 0 trong 2. Hồ sơ vẫn ghi “Colora App OUT NOW!” và Linktree vẫn để Colora ở vị trí #2 (sau trang Ohuhu), không có liên kết Google Play.',
     'tier': 'T2 (danh sách, ngày) + T1 (nội dung hai bài biên và ảnh hồ sơ)', 'confidence': 'cao cho “không có video trong cửa sổ”; thấp cho lý do',
     'alternative_explanations': 'Vì sao dừng chưa phân biệt được: (a) Didi quay về nội dung sách và đối tác Ohuhu (05/10 thi Ohuhu; 01/11 sách Spooky Nights có lời kêu gọi Amazon); (b) quảng bá app chuyển sang kênh khác (quảng cáo Meta từ ≥18/09, bản tin, Instagram theo báo cáo nền); (c) nhịp đăng thưa tự nhiên (năm 2026 đã có hai khoảng trống 38–40 ngày không liên quan app). Giờ đăng có thể lệch múi giờ tác giả nhưng mọi ngày đã quy UTC.',
     'data_needed': 'Bản tin beehiiv các số ngày 13–31/10 và reel Instagram 14/10, 21/10, 31/10 để biết quảng bá app có chuyển kênh không (kênh earned/ig của đợt này); TikTok LIVE/Stories (cần đăng nhập, ngoài phạm vi); không có nguồn công khai cho lý do.',
     'refs': ['tt-02', 'tt-03', 'tt-10']},
    {'claim': 'Lượt xem của các video Colora cũ trên TikTok của Didi vẫn tăng trong cửa sổ dù không có video Colora mới: 3 video 31/08, 08/09, 29/09 từ 30.228 view (17/10) lên 42.302 (03/11) = +12.074 (+39,9%; ≈710 view/ngày trong 17 ngày); video ra mắt 26/03 từ 125.200 (13/10) lên 132.500 (03/11) = +7.300 (+5,8%; ≈348 view/ngày trong 21 ngày).',
     'evidence': 'Số do nền tảng trả ở hai thời điểm: 17/10 (bảng third_party_creator_sample.csv của báo cáo nền: 31/08 = 4.028; 08/09 = 13.900; 29/09 = 12.300), 13/10 (thẻ CL-01 và CL-02 của báo cáo 17/10: video 26/03 = 125.200; video 29/09 = 11.400) và 03/11 (31/08 = 6.602; 08/09 = 16.600; 29/09 = 19.100; 26/03 = 132.500). Video 29/09 đi 11.400 (13/10) → 12.300 (17/10) → 19.100 (03/11), tức ≈225 rồi ≈400 view/ngày: không giảm dần. Like của video 29/09: 531 → 849 (+59,9%).',
     'tier': 'T2', 'confidence': 'trung bình cho số (hai lần đọc, giờ trong ngày của lần 17/10 không rõ nên tốc độ/ngày lệch ±1 ngày); thấp cho nguyên nhân',
     'alternative_explanations': '(a) phân phối dài hạn tự nhiên của TikTok; (b) tiếp sức trả phí bằng quảng cáo dùng lại bài đăng (không có bằng chứng; thư viện công khai không phủ Mỹ); (c) lượt xem dẫn từ nơi khác (bản tin, Instagram, Linktree); (d) khác biệt cách đọc số giữa hai lần đọc. Không có video không nhắc Colora của Didi với số đọc 17/10 để làm đối chứng.',
     'data_needed': 'Chuỗi lượt xem theo ngày của 6 video Colora và 5–10 video đối chứng (chỉ đo được từ nay bằng đọc lặp có chủ đích); dấu hiệu “Sponsored” khi duyệt Dành cho bạn (cần đăng nhập/vị trí Mỹ); dữ liệu quảng cáo TikTok tại Mỹ (không có thư viện công khai).',
     'refs': ['tt-01', 'tt-02']},
    {'claim': 'Có ít nhất 7 bài TikTok của người khác nhắc Colora bằng tên trong cửa sổ (cận dưới): 6 bài của @claire_colors (15/10, 17/10, 17/10, 23/10, 25/10, 28/10) và 1 video demo tiếng Tây Ban Nha của @abotellod_crafts (14/10); tổng 10.131 view tại 03/11, trong đó video 14/10 chiếm 8.493 (83,8%); 6 bài còn lại 170–518 view (trung vị 191,5).',
     'evidence': 'Trong cửa sổ có 9 bài liên quan Colora hoặc Didi trong danh sách chính (7 nhắc Colora, 2 chỉ Didi) + 4 bài chỉ nhắc Didi do kiểm chứng ghi nhận. Hình/khung đã xem (T1); riêng video 14/10 đã nghe lời thoại và xem giao diện app. Cờ nền tảng isAd=false và adLabel=null đọc được cho 6/9 bài (tt-04…tt-09; tt-04 thêm commerceInfo=null); 3 bài mới (ttv-01…03) chưa đọc được cờ. Tổng 7 bài: like 605, bình luận 71, chia sẻ (shareCount) 114, lưu 338. Bối cảnh: trong 17 tác giả đã quét (60 bài mới nhất mỗi người), 30 bài nhắc Colora trước 13/10, 7 bài trong cửa sổ, 0 bài từ 01/11 đến 03/11; riêng @claire_colors đăng 20 bài trong cửa sổ, 6 bài nhắc Colora (trung vị 191,5 view) và 14 bài không nhắc (trung vị 331,5 view).',
     'tier': 'T1 (hình, khung hình) + T2 (chú thích, số)', 'confidence': 'cao cho “ít nhất 7”; trung bình cho “không trả phí”',
     'alternative_explanations': 'Bài tự phát (chú thích tự nhiên, không nhãn, không mã giảm giá) so với hợp tác/tặng quà không công khai (không loại trừ vì chỉ biết nhãn nền tảng và chú thích); video 14/10 có thể được xem nhiều nhờ chủ đề marker/bảng màu hoặc thẻ chương trình #creatorsearchinsights của TikTok chứ không nhờ hãng; 30 bài trước cửa sổ cho thấy hiện tượng có từ trước, mẫu 17 tác giả chọn vì đã nhắc Colora nên lệch.',
     'data_needed': 'Cờ nhãn quảng cáo/hợp tác của ttv-01…03 (trang bài bị CAPTCHA); danh sách đầy đủ bài dùng #ColoraApp/#colora trong cửa sổ (danh sách thẻ bị chặn); lượt xem theo ngày của từng bài (chỉ có số tại 03/11).',
     'refs': ['tt-04', 'tt-05', 'tt-06', 'tt-07', 'ttv-01', 'ttv-02', 'ttv-03']},
    {'claim': 'Chưa tìm thấy tài khoản TikTok hay kênh YouTube riêng của Colora tới 03/11/2026.',
     'evidence': 'TikTok: 100 handle ứng viên khác nhau qua hai đường (Chromium đọc statusCode; oEmbed hồ sơ), có đối chứng handle giả (10221 hoặc 400) và handle thật didiplums (0 hoặc 200): 83 không tồn tại; 17 tồn tại nhưng là thực thể khác hoặc chưa xác nhận (thương hiệu sách tô in “Colora”, trò chơi chữ, studio Indonesia, ban nhạc, trang cá nhân 0 video…; @colora.app có 2 video 05–06/2025 về tô màu ảnh cũ bằng AI, khớp “Colora – Photo Colorizer” trên Instagram, trước ngày phát hành app 18/03/2026; @getcolora.app 0 video, 0 người theo dõi, bio “www.getcolora.app” là tên miền không phân giải, chưa xác nhận). YouTube: 41 handle ứng viên: 34 không tồn tại (404 như handle giả), 7 là kênh khác; @colorapage (52 người đăng ký) là hoạt hình tô màu đồ ăn đăng 14–21/10, mô tả không nhắc app, getcolora.com, Ume Labs hay Didi. getcolora.com có 5 liên kết (App Store, Google Play, /legal/privacy, /legal/terms, /support), không liên kết mạng xã hội.',
     'tier': 'T1 (trang hồ sơ đã mở xem) + T2', 'confidence': 'cao cho các handle đã thử; trung bình tổng thể vì không gian handle mở',
     'alternative_explanations': 'Hãng chưa mở kênh riêng (khớp với việc kênh Instagram của app chỉ mở từ 14–15/09); hoặc dùng handle ngoài danh sách; hoặc kênh tồn tại nhưng không ghi “Colora” ở nơi tìm được. Kết luận 17/10 từng không phân biệt được “không tồn tại” với “bị chặn”; nay đã phân biệt nhờ đối chứng.',
     'data_needed': 'Liên kết mạng xã hội trong trang store và Google Play (kênh ios/play); email/website nhà phát triển Ume Labs; chủ sở hữu tên miền getcolora.app (chưa thử RDAP/Wayback).',
     'refs': []},
    {'claim': 'YouTube @DidiPlums không đăng gì trong cửa sổ và gần như không hoạt động: 68 Short (53 năm 2024, 14 năm 2025, 1 năm 2026); Short mới nhất 31/08/2026 là bản đăng lại video TikTok 26/03/2026 giới thiệu Colora, chỉ 266 view (0,2% của 132.500 view bản TikTok).',
     'evidence': 'Ba đường liệt kê khớp cùng 68 id (tab Shorts, gốc kênh, playlist UU… và UUSH…) + RSS (HTTP 200, 15 mục, mới nhất 31/08/2026) + trang About “68 videos”, 1,32K người đăng ký; 19 Short yt-dlp báo “not available” đọc được ngày từ trang xem: 17/07/2024–05/11/2024 (UTC), không mục nào trong cửa sổ; tab công khai chỉ Home + Shorts, /community trả “This Community isn’t available”. Hai bảng khung của Short 31/08 và video TikTok 26/03: 17/17 khung cùng mốc giây trùng cảnh, phụ đề và khung cuối (chỉ nút App Store, chưa có Google Play), chỉ khác mô tả. Khoảng cách Short mới nhất và Short thứ 2 (01/10/2025): 334 ngày.',
     'tier': 'T1 (so khung) + T2 (danh sách)', 'confidence': 'cao',
     'alternative_explanations': 'YouTube chỉ là nơi lưu/đăng lại nội dung TikTok của Didi, không phải kênh quảng bá chủ động (suy luận T4).',
     'data_needed': 'Không cần thêm cho cửa sổ; muốn biết vai trò YouTube cần nguồn truy cập từ YouTube (không công khai).',
     'refs': ['yt-01', 'yt-02', 'yt-03']},
    {'claim': 'Hai video Colora cuối của Didi trên TikTok dùng lại câu chữ của quảng cáo Meta của Colora: video 29/09 (19.100 view) có “Ever been scared to ruin a page you love? So we made a place where you can color it, again and again.” và “A new page every day by a real artist. Never AI.”; video 01/10 dùng chữ mở đầu “I replaced doomscrolling with this”.',
     'evidence': 'Lời thoại (whisper, en 0,999) ở video 29/09 gồm “Ever been scared to ruin a page you love?…”, “More than 15,000 palettes made by other colorists.”, “A new page every day by a real artist. Never AI.”, “No layers, no complicated menus, nothing to set up.” cùng chữ trên màn hình đã xem (T1); chữ “I replaced doomscrolling with this” đã xem ở video 01/10; câu chữ quảng cáo Meta lấy từ báo cáo nền 15/10 và 17/10 (thẻ CL-02 hook A, CL-08 series POV; T1 ở báo cáo đó) và từ brief, chưa đối chiếu lại ở kênh này. Cảnh mở video 29/09 là trang giấy “HONEY” (gấu mật ong), giống thân quảng cáo nền ghi.',
     'tier': 'T1 (TikTok) + đối chiếu chữ với báo cáo nền', 'confidence': 'cao cho việc trùng câu chữ; thấp cho việc trùng tệp video hay ngân sách',
     'alternative_explanations': 'Cùng người viết kịch bản dùng cho cả hai nơi; quảng cáo Meta cắt từ video TikTok hoặc ngược lại; hoặc Meta chạy bản dựng khác có chung lời thoại. Trùng chữ không chứng minh cùng một tệp.',
     'data_needed': 'So khung hình video quảng cáo Meta (kênh ads_meta) với video TikTok 29/09 và 01/10; Ad Library không có ngày tải lên.',
     'refs': ['tt-01', 'tt-02']},
    {'claim': 'Video demo 14/10 cho thấy giao diện app (tiếng Tây Ban Nha) tại lúc quay: mục “PÁGINA DE HOY” với trang “Shine Anyway por Didi Plums” và nút “Desbloquear hoy”; “Páginas premium” kèm “Ver las 38” và “Páginas gratis” kèm “Ver las 20”; “Generador de paletas Ohuhu” (các tab Generar, Manual, Imagen, Populares, Guardados); “Buddy Coloring”; và một thẻ quảng cáo bên thứ ba “Pokemon Go” (“Catch Cool Pokémon!”, nút “PLAY NOW”) xen giữa các bài người dùng trong luồng bài.',
     'evidence': 'Khung 3, 12–15 và 21–41 giây đã xem (T1); khung 15 giây đọc rõ “Ver las 38”, “Ver las 20”, “Desbloquear hoy”, “en 5h” (trang hôm nay còn 5 giờ); ngày quay không rõ (không muộn hơn 14/10 19:53Z); số trang và thẻ quảng cáo là ảnh chụp tại lúc quay trên một máy, một ngôn ngữ giao diện. Nhãn nhỏ dưới tên thương hiệu quảng cáo bị mờ, không đọc chắc là nhãn quảng cáo.',
     'tier': 'T1', 'confidence': 'cao cho điều đã thấy; thấp cho ngày quay và tính tổng quát',
     'alternative_explanations': 'Số trang và thẻ quảng cáo đổi theo máy, vùng, thời điểm; thẻ “Pokemon Go” có thể là quảng cáo gốc trong luồng bài của app (phù hợp với dữ liệu Google Play ghi “có quảng cáo” trong báo cáo nền) nhưng chưa xác nhận bằng nguồn khác.',
     'data_needed': 'Số trang theo ngày trong thư viện app và hình thức quảng cáo trong app: ảnh chụp/nội dung app từ kênh ios/play (kênh tt_yt không mở được app).',
     'refs': ['tt-04']},
    {'claim': 'Mọi kết luận “không thấy bài của người khác nhắc Colora” chỉ đúng trong mẫu: tìm kiếm TikTok bỏ sót ít nhất 3 trong 7 bài trực tiếp (chỉ thấy qua đường theo tác giả); YouTube 549 video không có video nào nhắc Colora trong tiêu đề, mô tả, thẻ hay tên kênh.',
     'evidence': 'TikTok: 19 truy vấn → 230 video duy nhất (50 có ngày trong cửa sổ; 33 khớp từ khóa, 6 trong cửa sổ); 3 truy vấn trả 0 mục; kiểm chứng: 20 truy vấn mới → 129 video duy nhất, 13/20 bị giới hạn tốc độ (0 mục), không thêm bài trong cửa sổ; đường theo tác giả (60 video mới nhất của 18 người) thêm 3 bài (ttv-01…03; 2/3 không có #ColoraApp). YouTube: 24 truy vấn → 549 video duy nhất (263 sắp theo ngày, 167 trong cửa sổ), 0 video trong cửa sổ nhắc Colora/getcolora/Ume Labs, 5 video nhắc Didi Plums không Colora (7–89 view); kiểm chứng: 18 lượt tìm sâu ≤100 kết quả và 5 trang thẻ: 0 video Colora.',
     'tier': 'T2', 'confidence': 'cao rằng mẫu thiếu; trung bình về mức thiếu',
     'alternative_explanations': 'Số bài thật nhiều hơn 7 vì tìm kiếm xếp theo độ liên quan, cắt 12–27 mục/truy vấn (TikTok) và 20–50 mục/truy vấn (YouTube), không lọc được ngày, danh sách thẻ và tìm người dùng bị chặn, video chỉ nói “Colora” bằng lời không được lọc.',
     'data_needed': 'Danh sách thẻ TikTok (cần ký/đăng nhập); tìm kiếm có lọc ngày (cần đăng nhập); lời thoại của video YouTube/TikTok (chưa nghe hàng loạt).',
     'refs': ['ttv-01', 'ttv-02', 'ttv-03']},
]

# ---------------------------------------------------------------- 3. So với 15–17/10
vs_baseline = [
    {'what': 'Didi nhắc Colora trên TikTok (video có chữ Colora trong chú thích)',
     'before': '6 video tính tới 01/10/2026 (26/03, 22/04, 31/08, 08/09, 29/09, 01/10); báo cáo 17/10 ghi series POV “đã kết thúc”, không có bài mới (thẻ CL-08)',
     'now': 'vẫn 6; 0 video mới trong cửa sổ và tới hết 03/11 (2 video sau 01/10: 05/10 Ohuhu, 01/11 Spooky Nights, đều không nhắc Colora)',
     'tier': 'T2 (danh sách 198/198) + T1 (hai video biên)', 'note': 'DỪNG (tiếp tục không đăng): im lặng kéo dài thêm 30,3 ngày tính tới hết cửa sổ (32,7 ngày tính tới 03/11).'},
    {'what': 'Người theo dõi TikTok @didiplums', 'before': '≈32,2K (17/10, làm tròn tới trăm)', 'now': '32.354 (statsV2; hiển thị 32,4K; 03/11)',
     'tier': 'T2', 'note': 'LẶP LẠI (ổn định): +154 (+0,48%) trong 17 ngày, khoảng +104…+204 vì mốc 17/10 làm tròn; ≈+9 người/ngày.'},
    {'what': 'Lượt xem 3 video Colora gần nhất của Didi trước cửa sổ (31/08, 08/09, 29/09)', 'before': '30.228 (4.028 + 13.900 + 12.300; đọc 17/10)',
     'now': '42.302 (6.602 + 16.600 + 19.100; đọc 03/11)', 'tier': 'T2',
     'note': 'MỚI (chuỗi số chưa từng đo): +12.074 (+39,9%), ≈710 view/ngày trong 17 ngày; nguyên nhân chưa biết (phát hiện 2).'},
    {'what': 'Lượt xem video ra mắt 26/03/2026', 'before': '125.200 (đọc 13/10; báo cáo 15/10 ghi 125.800)', 'now': '132.500 (03/11)', 'tier': 'T2',
     'note': 'MỚI: +7.300 (+5,8%) so với 13/10, ≈348 view/ngày; video này chiếm 73,3% tổng 180.784 view của 6 video Colora của Didi.'},
    {'what': 'Bài của người khác nhắc Colora trên TikTok',
     'before': 'mẫu 17/10 chỉ ghi 3 video của chính Didi; 0 bài của bên thứ ba cho Colora; không thấy chương trình creator công khai',
     'now': '≥7 bài trong cửa sổ (6 của 1 tác giả + 1 video demo 8.493 view); thêm 30 bài trước 13/10 trong 17 tác giả đã quét; 0 bài từ 01/11 đến 03/11',
     'tier': 'T1 (hình) + T2 (chú thích, số)',
     'note': 'MỚI GHI NHẬN (chưa chắc mới xảy ra): bài trước cửa sổ cho thấy hiện tượng có từ trước; mẫu 17/10 không dùng đường theo tác giả.'},
    {'what': 'Tài khoản TikTok riêng của app', 'before': 'chưa tìm thấy; không phân biệt được “không tồn tại” với “bị chặn” (báo cáo 15/10)',
     'now': 'chưa tìm thấy sau 100 handle (83 không tồn tại; 17 là thực thể khác hoặc chưa xác nhận), có đối chứng giả/thật', 'tier': 'T1 + T2',
     'note': 'LẶP LẠI về kết luận; MỚI về độ chắc: đã phân biệt “không tồn tại” với “bị chặn” nhờ đối chứng.'},
    {'what': 'Kênh YouTube riêng của app', 'before': 'chưa thấy; kênh @DidiPlums không có tab video khi đọc bằng yt-dlp (17/10)',
     'now': 'chưa thấy sau 41 handle (34 không tồn tại; 7 kênh khác) + @colorapage không liên quan; @DidiPlums chỉ có tab Home + Shorts', 'tier': 'T2',
     'note': 'LẶP LẠI; làm rõ: “không có tab video” vì kênh chỉ có Shorts.'},
    {'what': 'YouTube @DidiPlums', 'before': '17/10: không thấy tab video; chưa có số Short',
     'now': '68 Short, 0 trong cửa sổ, mới nhất 31/08/2026 (bản đăng lại video TikTok 26/03), 1.320 người đăng ký; 334 ngày giữa hai Short mới nhất',
     'tier': 'T1 (so khung) + T2', 'note': 'LẶP LẠI (im lặng); MỚI: xác định Short 31/08 là bản đăng lại.'},
    {'what': 'Link-in-bio Linktree của Didi', 'before': 'chỉ có URL, chưa ghi nội dung (17/10)',
     'now': '13 liên kết; #1 Ohuhu #OhuhuColorAndBlend; #2 Colora (App Store id6755427681); không có Google Play', 'tier': 'T2', 'note': 'MỚI (lần đầu ghi nội dung).'},
    {'what': 'Tiểu sử (bio) TikTok @didiplums', 'before': '“🌈 Satisfying coloring vids 🎨 Colora App OUT NOW! ⬇️ 💕 20+ Free Pages👇” (17/10)',
     'now': 'giữ nguyên (03/11; ảnh trang hồ sơ đã xem)', 'tier': 'T1', 'note': 'LẶP LẠI.'},
    {'what': 'Câu chữ video TikTok 29/09 và 01/10 so với quảng cáo Meta', 'before': 'báo cáo 17/10 đã ghi: TikTok 29/09 đăng lại kịch bản hook A; 01/10 là series POV “I replaced doomscrolling with this”',
     'now': 'đã xem lại hình/lời thoại: 29/09 có đủ “Ever been scared to ruin a page you love?” và “Never AI”; 01/10: 2 giây đầu có biểu tượng app và chữ “colora” (thu thập đầu ghi sai là không thấy tên app)',
     'tier': 'T1', 'note': 'LẶP LẠI (đã biết) + hiệu chỉnh chi tiết.'},
    {'what': 'Thẻ #coloraapp trên TikTok', 'before': 'chưa đo', 'now': '15 video / 24.187 lượt xem (03/11; kiểm chứng đọc 24.219); #getcolora không tồn tại; #colora (từ chung) 7.564 video / 74.739.397 lượt',
     'tier': 'T2', 'note': 'MỚI (số nền; chưa có chuỗi thời gian).'},
    {'what': 'getcolora.com: liên kết mạng xã hội', 'before': 'không có (17/10)', 'now': 'không có: 5 liên kết (App Store, Google Play, /legal/privacy, /legal/terms, /support) đọc 03/11',
     'tier': 'T2', 'note': 'LẶP LẠI.'},
    {'what': 'Didi × Ohuhu #OhuhuColorAndBlend', 'before': '26/09–10/10 (báo cáo nền; không gắn Colora)',
     'now': 'video TikTok 05/10 đã xem: chữ “COLOR THIS PAGE FOR A CHANCE TO WIN AN OHUHU MARKER SET!”, không hiện/nhắc Colora; Linktree vẫn đặt trang Ohuhu ở #1 sau hạn 10/10',
     'tier': 'T1 + T2', 'note': 'LẶP LẠI + hiệu chỉnh: thu thập đầu bỏ sót chữ hook.'},
]

# ---------------------------------------------------------------- 4. Vắng mặt đã kiểm chứng (chỉ holds=true)
verified_absences = [
    {'claim': 'Không có video TikTok nào của @didiplums đăng trong 13–31/10/2026',
     'proof': 'Liệt kê 198 mục bằng yt-dlp danh sách phẳng = videoCount 198 của hồ sơ (Chromium 03/11); chạy lại độc lập cho cùng 198 ID; ngày tính theo createTime và theo mã ID giải mã (lệch tối đa 94 giây): 0/198 mục trong cửa sổ; đường thứ ba là trang nhúng công khai /embed/@didiplums (mới→cũ: 01/11, 05/10, 01/10, 29/09, 08/09). Mục mới nhất 2026-11-01T08:32:36Z; cũ nhất 2024-07-02T12:51:32Z; bài kề trước 2026-10-05T08:38:54Z. Có thể bỏ sót: video đã xóa/ẩn/riêng tư, TikTok LIVE, Stories; lưới video của trang hồ sơ không đọc được nên không đối chiếu bằng mắt.'},
    {'claim': 'Không có Short hay video YouTube nào của @DidiPlums đăng trong cửa sổ',
     'proof': '68 id qua 3 đường (tab Shorts, playlist UU…, UUSH…), RSS (15 mục, mới nhất 2026-08-31T21:45:52Z) và trang About “68 videos”; 49/68 đọc chi tiết, 19/68 lấy ngày từ trang xem (17/07/2024–05/11/2024, không mục nào trong cửa sổ); tab công khai chỉ Home + Shorts. Có thể bỏ sót: video không công khai.'},
    {'claim': 'Kênh YouTube @DidiPlums không có bài cộng đồng',
     'proof': 'ytInitialData: danh sách tab chỉ Home + Shorts; /posts trả lại Home; /community trả “This Community isn’t available”. Có thể bỏ sót: không (tab không tồn tại).'},
    {'claim': 'Không tìm thấy tài khoản TikTok riêng của Colora',
     'proof': '100 handle ứng viên khác nhau qua hai đường (Chromium statusCode: 21 handle; oEmbed hồ sơ: 80 handle; 1 handle trùng), đối chứng giả → 10221/400 và thật → 0/200: 83 không tồn tại, 17 tồn tại nhưng là thực thể khác hoặc chưa xác nhận (@getcolora.app 0 video). getcolora.com không có liên kết mạng xã hội. Có thể bỏ sót: handle ngoài danh sách; tìm người dùng của TikTok bị chặn (thân rỗng).'},
    {'claim': 'Không tìm thấy kênh YouTube riêng của Colora',
     'proof': '41 handle ứng viên (GET /@handle; đối chứng giả 404, thật 200): 34 không tồn tại, 7 là kênh khác (Colora Studio, Colora Art, Coloraclub, ColorApp, Coloraus, UmeLabs là kênh lập trình, Colora Music) + @colorapage (52 người đăng ký, không liên quan). Có thể bỏ sót: kênh dùng handle khác và không ghi “Colora” trong tiêu đề/mô tả.'},
    {'claim': 'Không có video YouTube của người khác nhắc Colora trong cửa sổ (trong mẫu)',
     'proof': '24 truy vấn → 549 video duy nhất; nhóm sắp theo ngày 263 video (03/10–03/11/2026), 167 nằm trong cửa sổ: 0 nhắc Colora/getcolora/Ume Labs/id6755427681 trong tiêu đề, mô tả, thẻ, tên kênh (tính lại 03/11); 5 video nhắc “Didi Plums” (7–89 view) không Colora; kiểm chứng thêm 18 lượt tìm sâu ≤100 kết quả (9 truy vấn × bộ lọc video và Shorts) và 5 trang thẻ: 0 video Colora. Có thể bỏ sót: video chỉ nói Colora bằng lời; truy vấn cắt 20–50 mục; Shorts chỉ qua bộ lọc Shorts (58 mục).'},
    {'claim': 'Không thấy nhãn quảng cáo/hợp tác ở 6 trong 9 bài TikTok của người khác trong cửa sổ',
     'proof': 'JSON tìm kiếm của nền tảng có isAd=false và adLabel=null cho cả 6 bài tt-04…tt-09 (tính lại 03/11; tt-04 thêm commerceInfo=null), chú thích không có #ad/#sponsored. 3 bài mới (ttv-01…03) chưa đọc được cờ (trang bài dính CAPTCHA, embed 503). Không loại trừ hợp tác không công khai.'},
    {'claim': 'Kênh YouTube steph108 (@steph10892; từng gắn liên kết Colora ở 03–04/2026) không nhắc Colora trong mô tả video gần đây',
     'proof': 'Đọc mô tả 14 video gần nhất (18/05–25/10/2026) bằng yt-dlp: không video nào có Colora/getcolora/6755427681 trong tiêu đề hoặc mô tả; video duy nhất trong cửa sổ là 2026-10-25T14:36:15Z “October 2026 Completed Coloring Pages” (256 view); hai video cũ (27/03, 15/04) vẫn có liên kết. Có thể bỏ sót: nội dung hình và lời nói (chưa xem).'},
    {'claim': 'Không có video TikTok nhắc Colora của @didiplums sau 01/10/2026 tới hết 03/11/2026',
     'proof': 'Chỉ 2 video sau 01/10 (05/10 Ohuhu, 01/11 Spooky Nights): chú thích không có Colora và khung hình đã xem không hiện app (đã tự mở xem lại bảng khung cả hai); Linktree vẫn để Colora ở #2. Có thể bỏ sót: video xóa/ẩn, LIVE.'},
    {'claim': 'getcolora.com không có liên kết mạng xã hội',
     'proof': 'Đọc lại trang gốc (12.657 byte): 5 liên kết gồm /legal/privacy, /legal/terms, /support, App Store, Google Play; /support và /legal/* cũng không có; robots.txt có, sitemap.xml 404 (đọc 03/11).'},
]

# ---------------------------------------------------------------- 5. Bản đồ năng lực
capability_map = [
    {'what': 'TikTok: liệt kê video, ngày, chỉ số của @didiplums', 'status': 'chạy được',
     'note': 'yt-dlp danh sách phẳng 198/198 = videoCount 198; liệt kê độc lập lần hai cùng tập ID; đường thứ ba: trang nhúng công khai /embed/@didiplums.'},
    {'what': 'TikTok: số hồ sơ (người theo dõi, bio, liên kết)', 'status': 'chạy được',
     'note': 'Chromium đọc webapp.user-detail (statsV2 followerCount 32354); ảnh trang hồ sơ đã xem.'},
    {'what': 'TikTok: hồ sơ bằng HTTP thuần', 'status': 'chặn-vì',
     'note': 'trang WAF “Please wait…” (slardarClient SlardarWAF, 1.462 byte, không có JSON); thay bằng Chromium.'},
    {'what': 'TikTok: lưới video trên trang hồ sơ', 'status': 'chặn-vì',
     'note': '“Something went wrong — Sorry about that! Please try again later.” (ẩn danh; ảnh chụp chỉ thấy khung xương tải); thay bằng yt-dlp và trang nhúng /embed.'},
    {'what': 'TikTok: tải video để xem', 'status': 'một phần',
     'note': 'ERROR: [TikTok] 7697462953208974622: Unable to download webpage: HTTP Error 403: Forbidden (caused by <HTTPError 403: Forbidden>) ở 5/10 lần đầu; thử lại cách nhau 20 giây (≤3 lần) thì tải được tất cả.'},
    {'what': 'TikTok: bài ảnh và trình chiếu (photo mode)', 'status': 'một phần',
     'note': 'yt-dlp chỉ tải âm thanh; scripts/social_extract.py lần 1: “TikTok embed không khả dụng: HTTPError: 503 Server Error: Service Unavailable for url: https://www.tiktok.com/embed/v2/…”, lần 2 lấy được ảnh; trang /photo/ hiện CAPTCHA “Drag the slider to fit the puzzle” (không giải); ttv-02 chỉ lấy được ảnh bìa.'},
    {'what': 'TikTok: danh sách video của thẻ (#coloraapp, #colora, #getcolora)', 'status': 'chặn-vì',
     'note': 'yt-dlp: “WARNING: The program functionality for this site has been marked as broken, and will probably not work.” + “ERROR: No working app info is available”; Chromium: api/challenge/item_list HTTP 200 thân 0 byte; chỉ đọc được thống kê tổng qua api/challenge/detail (#coloraapp 15 video / 24.187 lượt xem).'},
    {'what': 'TikTok: tìm tài khoản người dùng', 'status': 'chặn-vì',
     'note': 'api/search/user/full HTTP 200 thân 0 byte (3/4 truy vấn; truy vấn đầu không phát sinh XHR); thay bằng dò handle trực tiếp.'},
    {'what': 'TikTok: dò handle tồn tại hay không (Chromium statusCode; oEmbed hồ sơ)', 'status': 'chạy được',
     'note': '100 handle ứng viên + đối chứng; giả → 10221 hoặc 400, thật → 0 hoặc 200.'},
    {'what': 'TikTok: tìm video theo từ khóa (/search?q=)', 'status': 'một phần',
     'note': '19 truy vấn → 230 video duy nhất (12–27 mục/truy vấn, xếp theo độ liên quan, không lọc ngày khi ẩn danh); “colora adult coloring book” luôn 0 mục; kiểm chứng: 13/20 truy vấn mới bị giới hạn tốc độ (0 mục).'},
    {'what': 'TikTok: thêm truy vấn và liệt kê 3 hồ sơ bằng yt-dlp (lượt thu thập)', 'status': 'chạy được',
     'note': 'Lượt thu thập bị chặn: “Permission for this action was denied by the Claude Code auto mode classifier. Reason: The server-side auto mode classifier judged this action dangerous (it gave no explanation).” Lượt kiểm chứng chạy lại được: @colora.app 2 video (2025), @getcolora.app 0, @colora 0; 20 truy vấn mới (7 trả mục, không thêm bài trong cửa sổ).'},
    {'what': 'TikTok: liệt kê video theo tác giả (yt-dlp tiktokuser:<secUid>)', 'status': 'chạy được',
     'note': 'Theo tên: “ERROR: [tiktok:user] claire_colors: Unable to extract secondary user ID.”; đọc secUid bằng Chromium rồi liệt kê: gỡ được 16/17 handle lỗi, 1 handle qua /embed, 1 lần HTTP 429 rồi ổn sau khi giãn; đường này tìm ra ttv-01…03.'},
    {'what': 'TikTok: nhãn quảng cáo/hợp tác của bài', 'status': 'một phần',
     'note': 'isAd/adLabel đọc được trong JSON tìm kiếm cho 6/9 bài (đều false/null); ttv-01…03 chưa có cờ; trang bài dính CAPTCHA hoặc embed 503; hợp tác không công khai không thấy được.'},
    {'what': 'TikTok: bình luận, người xem', 'status': 'chưa-thử-vì', 'note': 'quy tắc dữ liệu cá nhân (không thu thập).'},
    {'what': 'TikTok: LIVE, Stories', 'status': 'chưa-thử-vì', 'note': 'không công khai nếu không đăng nhập.'},
    {'what': 'TikTok/YouTube chính thức của đối tác Ohuhu (có nhắc Colora không?)', 'status': 'chặn-vì',
     'note': 'không xác định được handle chính thức: các handle đoán (ohuhu, ohuhu.art, OhuhuArt, ohuhu_art…) là tài khoản nhỏ 11–62 người theo dõi.'},
    {'what': 'YouTube: liệt kê Short của @DidiPlums', 'status': 'chạy được',
     'note': 'tab Shorts, gốc kênh, playlist UU… và UUSH… cùng 68 id; trang About “68 videos”; RSS 15 mục.'},
    {'what': 'YouTube: tab Videos / Streams / Playlists', 'status': 'chặn-vì',
     'note': 'không tồn tại: “ERROR: [youtube:tab] @DidiPlums: This channel does not have a videos tab” (tương tự streams, playlists); kênh chỉ có Home + Shorts.'},
    {'what': 'YouTube: playlist video dài/live (UULF…, UULV…)', 'status': 'chặn-vì',
     'note': 'không tồn tại: “ERROR: [youtube:tab] UULFJnwXQKD0vfAr25eSliJNtg: YouTube said: The playlist does not exist.”'},
    {'what': 'YouTube: chi tiết 19/68 Short', 'status': 'chạy được',
     'note': 'yt-dlp: “ERROR: [youtube] 8WAmy2FPYC8: This video is not available” (19 id); kiểm chứng đọc ngày từ trang xem + oEmbed 200: 17/07/2024–05/11/2024.'},
    {'what': 'YouTube: RSS của kênh', 'status': 'chạy được',
     'note': 'Lượt thu thập: HTTP 404 “Error 404 (Not Found)!!1”; kiểm chứng: feeds theo channel_id và playlist UU… trả HTTP 200, 15 mục, mới nhất 2026-08-31T21:45:52Z (“?user=DidiPlums” vẫn 404).'},
    {'what': 'YouTube: bài cộng đồng', 'status': 'chạy được',
     'note': 'yt-dlp /community trả 0 mục không lỗi (không kết luận được); kiểm chứng đọc ytInitialData: kênh không có tab bài đăng (“This Community isn’t available”).'},
    {'what': 'YouTube: tìm theo ngày bằng ytsearchdateN', 'status': 'chặn-vì',
     'note': 'ERROR: Unable to handle request: Unsupported url scheme: "ytsearchdate30" (yt-dlp 2026.08.19); dùng URL results?search_query=…&sp=… sắp theo ngày thì chạy được.'},
    {'what': 'YouTube: tìm video của người khác', 'status': 'một phần',
     'note': '24 truy vấn → 549 video duy nhất (263 sắp theo ngày, 167 trong cửa sổ); kiểm chứng thêm 18 lượt tìm sâu và 5 trang thẻ; chỉ lọc tiêu đề/mô tả/thẻ/tên kênh, không nghe lời thoại; truy vấn cắt 20–50 mục; “Colora” bị nhiễu bởi bài hát, ColorOS, Colora Lab…'},
    {'what': 'Công cụ tìm web cho nguồn bên thứ ba (T3) về bài TikTok/YouTube nhắc Colora', 'status': 'chặn-vì',
     'note': 'DuckDuckGo HTTP 202 (thử thách); Brave HTTP 429; Yahoo HTTP 500; Ecosia HTTP 403; Bing HTTP 200 nhưng kết quả không liên quan (khóa theo vùng, bỏ qua cụm trong ngoặc kép); Mojeek không có kết quả.'},
    {'what': 'Quảng cáo/Spark Ads của Colora trên TikTok', 'status': 'chưa-thử-vì',
     'note': 'ngoài kênh tt_yt; kênh ads_other báo thư viện thương mại TikTok (EU/EEA/Anh/Thụy Sĩ/Thổ Nhĩ Kỳ) 0 kết quả Colora và Top Ads 0 kết quả Colora (18/54 kết quả cần đăng nhập); Mỹ không có thư viện công khai (theo kênh đó, chưa kiểm lại ở đây).'},
    {'what': 'Quét công cụ sẵn có trước khi kết luận “không lấy được”', 'status': 'chạy được',
     'note': 'đã quét scripts/ (tiktok_extract.py, social_extract.py, social_media_ocr.py, social_contact_sheet.py, tiktok_trends_pull.py, youtube_trends_pull.py), tools/ (yt-dlp, ffmpeg, ffprobe, tesseract; MCP tiktok-ads và tiktok-dm chỉ đọc tài khoản của chính mình nên không dùng cho đối thủ), .mcp.json (không có máy chủ đọc nội dung công khai của TikTok/YouTube đối thủ); youtube_oauth.py cần đăng nhập nên không dùng.'},
    {'what': 'Link-in-bio Linktree của Didi và trang getcolora.com', 'status': 'chạy được',
     'note': 'đọc HTML công khai (JSON nhúng): Linktree 13 liên kết; getcolora.com 5 liên kết, không có mạng xã hội.'},
]

# ---------------------------------------------------------------- 6. Câu hỏi mở
open_questions = [
    {'question': 'Colora hoặc Didi có tiếp sức trả phí cho video TikTok cũ, hoặc chạy quảng cáo TikTok tại Mỹ, trong 13–31/10 không?',
     'missing_field': 'bản ghi hiển thị quảng cáo TikTok tại Mỹ (nhà quảng cáo, mã mẫu quảng cáo, ngày hiển thị đầu/cuối) và nhãn “Sponsored” trên bài; chuỗi lượt xem theo ngày của 6 video Colora',
     'source_to_get_it': 'Không có thư viện công khai phủ Mỹ (kênh ads_other: thư viện thương mại TikTok chỉ phủ EU/EEA/Anh/Thụy Sĩ/Thổ Nhĩ Kỳ, 0 kết quả Colora; Top Ads 18/54 kết quả cần đăng nhập). Đường còn lại: đọc lặp lượt xem theo ngày của 6 video Colora và vài video đối chứng bằng yt-dlp/Chromium từ nay (chưa làm vì cần chuỗi thời gian về sau).'},
    {'question': 'Vì sao Didi ngừng đăng video TikTok nhắc Colora sau 01/10?',
     'missing_field': 'lịch nội dung của Didi và việc nhắc Colora của Didi ở bản tin và Instagram trong 13/10–03/11 (để biết quảng bá có chuyển kênh không)',
     'source_to_get_it': 'Bản tin beehiiv các số ngày 13–31/10 và reel Instagram 14/10, 21/10, 31/10 (kênh earned và ig của đợt này); không có nguồn công khai cho “vì sao”.'},
    {'question': '7 bài của người khác nhắc Colora là tự phát hay có hợp tác/được tặng?',
     'missing_field': 'nhãn hợp tác/quảng cáo của ttv-01…03 (cờ isAd/adLabel chưa đọc) và việc hợp tác không công khai',
     'source_to_get_it': 'Trang bài TikTok không dính CAPTCHA (chưa có cách đọc hợp lệ); chương trình nhà sáng tạo công khai của Colora (báo cáo 17/10: không thấy) và chú thích “gifted” nếu có trong các bài kế tiếp của hai tác giả.'},
    {'question': 'Tổng số bài TikTok nhắc Colora trong cửa sổ là bao nhiêu (cận dưới hiện tại 7)?',
     'missing_field': 'danh sách video theo thẻ #ColoraApp/#colora (bị chặn: cần ký hoặc đăng nhập) và tìm kiếm có lọc ngày',
     'source_to_get_it': 'Mở rộng đường theo tác giả: ngoài 17 người đã quét, lấy thêm tác giả từ các tài khoản gắn thẻ @didiplums trong chú thích; chạy lại hằng tuần.'},
    {'question': 'Lượt xem thật của 7 bài của người khác ngay trong cửa sổ là bao nhiêu?',
     'missing_field': 'chuỗi lượt xem theo ngày (nền tảng chỉ trả số tại 03/11; tuổi bài 6–19 ngày)',
     'source_to_get_it': 'Không lấy lại được cho quá khứ; chỉ đo từ nay bằng đọc lặp theo ngày.'},
    {'question': '@getcolora.app trên TikTok (bio “www.getcolora.app”, tạo 17/02/2026, 0 video, 0 người theo dõi) có thuộc Ume Labs/Colora không?',
     'missing_field': 'chủ sở hữu tên miền getcolora.app (không phân giải) và quan hệ với sản phẩm “Colora – Photo Colorizer” (Instagram @colora.app, 2025)',
     'source_to_get_it': 'RDAP/WHOIS và bản lưu Wayback của getcolora.app (chưa thử vì cần xác nhận phạm vi công khai); trang web của sản phẩm tô màu ảnh cũ.'},
    {'question': 'Đối tác Ohuhu có đăng nhắc Colora trong cửa sổ không?',
     'missing_field': 'handle TikTok/YouTube chính thức của Ohuhu (handle dò được chỉ là tài khoản nhỏ 11–62 người theo dõi)',
     'source_to_get_it': 'Liên kết mạng xã hội trên website Ohuhu chính thức, rồi liệt kê video theo tác giả (đường đã chạy được ở kênh này).'},
]

# ---------------------------------------------------------------- 7. Số đã dùng
numbers_used = [
    'Số video TikTok @didiplums = 198 (yt-dlp danh sách phẳng khớp videoCount 198 của hồ sơ; đọc 03/11/2026; tính lại: 198 ID trùng 100% với lần liệt kê độc lập của kiểm chứng)',
    'Video @didiplums trong 13–31/10/2026 = 0 (theo createTime và theo mã ID giải mã, lệch tối đa 94 giây; tính lại 04/11/2026 từ tiktok_didiplums_videos_20261103.csv và v_tt_didi_flat.json)',
    'Bài kề trước cửa sổ = 2026-10-05T08:38:54Z; bài kề sau = 2026-11-01T08:32:36Z (CSV 03/11)',
    'Khoảng trống giữa hai bài kề = 26 ngày 23 giờ 53 phút 42 giây = 26,996 ngày (tính lại)',
    'Hạng khoảng trống = 3/23 khoảng của 24 bài năm 2026; trung vị khoảng đăng 2026 = 10,12 ngày; dài nhất 40,07 ngày (28/05→07/07) và 38,03 ngày (18/01→25/02); khoảng hạng 4 = 26,94 ngày (26/03→22/04), kém khoảng đang xét ≈1,5 giờ (tính lại)',
    'Số bài TikTok của Didi năm 2026 = 24 (tính lại); số bài có chữ Colora trong chú thích = 6 (26/03, 22/04, 31/08, 08/09, 29/09, 01/10)',
    'Từ 31/08 đến 01/10 Didi đăng 5 video, 4 nhắc Colora; sau 01/10 đăng 2 video, 0 nhắc Colora (tính lại)',
    'Video Colora cuối của Didi = 2026-10-01T17:54:50Z; cách đầu cửa sổ 11,25 ngày, cách hết cửa sổ 30,25 ngày (≈30,3), cách ngày đọc 32,65 ngày (≈32,7) (tính lại; mốc đọc 03/11 09:35Z)',
    'Khoảng giữa video Colora đầu (31/08 19:32Z) và cuối (01/10 17:54Z) trong đợt trước cửa sổ = 30,93 ngày (4 video) (tính lại)',
    'View tại 03/11 của 6 video Colora của Didi = 132.500 (26/03), 2.892 (22/04), 6.602 (31/08), 16.600 (08/09), 19.100 (29/09), 3.090 (01/10); tổng 180.784; video 26/03 chiếm 73,3%; tổng 4 video trước cửa sổ = 45.392 (CSV danh sách 03/11 + số đọc lại của kiểm chứng; tính lại)',
    'Video 29/09: view 19.100, like 849, bình luận 11, chia sẻ (shareCount) 54, lưu 399 (kiểm chứng đọc lại 03/11 ~09:35Z); 17/10: view 12.300, like 531, chia sẻ 43; 13/10: view 11.400 (báo cáo 17/10)',
    'Tổng view 3 video Colora (31/08, 08/09, 29/09): 30.228 (17/10: 4.028 + 13.900 + 12.300) → 42.302 (03/11: 6.602 + 16.600 + 19.100) = +12.074 = +39,9% = ≈710 view/ngày trong 17 ngày (tính lại)',
    'Video 31/08: 4.028 → 6.602 (+2.574; +63,9%; ≈151/ngày); video 08/09: 13.900 → 16.600 (+2.700; +19,4%; ≈159/ngày); video 29/09: 12.300 → 19.100 (+6.800; +55,3%; ≈400/ngày) (tính lại)',
    'Video 26/03: 125.200 (13/10, thẻ CL-01 báo cáo 17/10) → 132.500 (03/11) = +7.300 = +5,8% = ≈348 view/ngày trong 21 ngày; 125.800 ở báo cáo 15/10 (tính lại)',
    'Người theo dõi TikTok @didiplums = 32.354 (statsV2) / hiển thị 32.400 (03/11); 32.200 ở 17/10 (làm tròn) → +154 = +0,48% = ≈+9/ngày; khoảng +104…+204 nếu mốc 17/10 làm tròn ±50 (tính lại); đang theo dõi 283; tim 271.303',
    'Thẻ TikTok 03/11: #coloraapp = 15 video / 24.187 lượt xem (thu thập; kiểm chứng 24.219); #colora = 7.564 video / 74.739.397 lượt; #getcolora không tồn tại',
    'Link-in-bio linktr.ee/didiplums = 13 liên kết, Colora ở vị trí #2, Google Play = 0 (đọc 03/11; tính lại từ JSON nhúng)',
    'getcolora.com = 5 liên kết (App Store, Google Play, /legal/privacy, /legal/terms, /support), liên kết mạng xã hội = 0 (đọc 03/11; tính lại)',
    'YouTube @DidiPlums: 68 Short; 0 trong cửa sổ; mới nhất 2026-08-31T21:45:52Z (trước đầu cửa sổ 42,09 ngày); 1.320 người đăng ký (thu thập + kiểm chứng 03/11)',
    'Short theo năm = 53 (2024), 14 (2025), 1 (2026); khoảng giữa Short mới nhất và thứ 2 (2025-10-01T22:51:47Z) = 334 ngày; giữa thứ 2 và thứ 3 (2025-07-16T23:27:30Z) = 77 ngày (tính lại)',
    '19 Short yt-dlp báo “not available”: ngày từ trang xem 2024-07-17T01:26Z đến 2024-11-05T01:06Z (UTC), 0 mục trong cửa sổ (tính lại từ yt_unavailable_19_dates.json)',
    'Short 31/08/2026: view 266, like 14, bình luận 1 = 0,2% của 132.500 view video TikTok 26/03 (cùng đoạn phim; 17/17 khung trùng) (tính lại)',
    'Bài của người khác nhắc Colora bằng tên trong cửa sổ = 7 (tt-04, tt-05, tt-06, tt-07, ttv-01, ttv-02, ttv-03); tổng view 10.131, like 605, bình luận 71, chia sẻ (shareCount) 114, lưu 338 (03/11 ~09:35Z; tính lại từ metrics_recheck_20261103.csv)',
    'Video 14/10 (tt-04): view 8.493 = 83,8% của 10.131; gấp ≈44,3 lần trung vị 191,5 của 6 bài còn lại; 6 bài còn lại view 170, 172, 172, 211, 395, 518 (tổng 1.638) (tính lại)',
    'Bài liên quan Colora hoặc Didi trong cửa sổ = 9 trong danh sách chính (7 nhắc Colora + 2 chỉ Didi: 264 và 174 view) + 4 bài chỉ Didi do kiểm chứng ghi nhận (591, 349, 304, 293 view; tổng 1.537) = 13; tổng view 9 bài = 10.569 (tính lại)',
    'Tuổi bài tại ngày đọc (03/11 09:35Z): tt-04 19 ngày; tt-05 19; tt-06 17; ttv-01 16; tt-07 11; ttv-02 8; ttv-03 6; tt-08 3; tt-09 2 (tính lại)',
    'Quét 17 tác giả (60 bài mới nhất mỗi người, regex từ riêng “colora” + #coloraapp, loại 11 handle thực thể trùng tên): 37 bài nhắc app = 30 trước 13/10, 7 trong cửa sổ, 0 từ 01/11 đến 03/11; theo tháng 03:2, 04:4, 05:4, 06:2, 07:1, 08:2, 09:9, 10:13 (tính lại; mẫu lệch vì chọn tác giả đã nhắc Colora)',
    '@claire_colors trong cửa sổ: 20 bài; 6 bài nhắc Colora (trung vị 191,5 view) và 14 bài không (trung vị 331,5 view) (tính lại từ danh sách yt-dlp 03/11; tuổi bài khác nhau)',
    'Dò handle TikTok: 100 handle ứng viên khác nhau (21 của thu thập + 80 của kiểm chứng, 1 trùng): 83 không tồn tại, 17 tồn tại là thực thể khác hoặc chưa xác nhận; đối chứng giả → 10221/400, thật → 0/200 (tính lại)',
    'Dò handle YouTube: 41 handle ứng viên: 34 không tồn tại (404), 7 là kênh khác; thêm @colorapage (52 người đăng ký) qua tìm cụm chính xác (tính lại)',
    'Mẫu tìm kiếm TikTok: 19 truy vấn (3 trả 0 mục) → 230 video duy nhất, 50 có ngày trong cửa sổ, 33 khớp từ khóa, 6 khớp trong cửa sổ (tính lại); kiểm chứng: 20 truy vấn mới → 129 video duy nhất, 13/20 bị giới hạn tốc độ',
    'Mẫu tìm kiếm YouTube: 24 truy vấn → 549 video duy nhất (263 sắp theo ngày + 283 theo độ liên quan + 58 lọc Shorts − 55 trùng); nhóm sắp theo ngày có ngày 03/10–03/11/2026, 167 trong cửa sổ, 0 nhắc Colora, 5 nhắc Didi Plums (tính lại)',
    'Mốc biên: tt-09 cách biên cuối 8,71 giờ; tt-10 sau biên cuối 8,54 giờ; ttx-04 cách biên cuối 0,93 giờ; tt-04 cách biên đầu 43,89 giờ (tính lại)',
]

# ---------------------------------------------------------------- 8. Hiệu chỉnh đã áp
corrections_applied = [
    'tt-01: nhãn “repost 54” → “chia sẻ (shareCount) 54”; số đọc lại 03/11 ~09:35Z: like 849 (không phải 847), view 19.100, bình luận 11, lưu 399 (theo kiểm chứng; tt-01 chỉ là mốc ngoài mốc thời gian, dùng trong phát hiện).',
    'tt-02: bỏ câu “không thấy logo/tên app trên màn hình”: 2 giây đầu có biểu tượng app Colora trên màn hình chính iPad (Apple Pencil chạm ~0,8–1,2 giây) và màn khởi động chữ “colora” (~1,6 giây) — tôi đã tự mở xem bảng khung verify/v_tt02_first2s.jpg; nhãn “repost 11” → “chia sẻ (shareCount) 11”; view đọc lại 3.090.',
    'tt-03: bổ sung chữ hook bị sót ở khung 0,3–2,0 giây “COLOR THIS PAGE FOR A CHANCE TO WIN AN OHUHU MARKER SET!” kèm “#ohuhublendingweek” (tôi đã tự xem lại verify/v_tt03_first2s.jpg); nhãn “repost 2” → “chia sẻ (shareCount) 2”.',
    'tt-07: nhãn “repost 1” → “chia sẻ (shareCount) 1”.',
    'tt-08: nhãn “repost 1” → “chia sẻ (shareCount) 1”; cách biên cuối 31,6 giờ nên không phải mục biên.',
    'tt-09: nhãn “repost 0” → “chia sẻ (shareCount) 0”; view đọc lại 174 (+2); giữ boundary_flag (cách biên cuối 8 giờ 43 phút).',
    'tt-10: nhãn “repost 0” → “chia sẻ (shareCount) 0”; view đọc lại 988 (+3 so với 985); giữ boundary_flag (sau biên cuối 8 giờ 33 phút).',
    'tt-04: xác nhận; view đọc lại 8.493 (+10 so với 8.483); bổ sung T1 từ kiểm chứng và tôi đã tự xem lại: thẻ quảng cáo bên thứ ba “Pokemon Go” xen giữa các bài trong luồng bài ở 12–14 giây; tôi đọc thêm khung 15 giây: “Páginas premium” kèm “Ver las 38”, “Páginas gratis” kèm “Ver las 20”, “PÁGINA DE HOY” với nút “Desbloquear hoy”.',
    'yt-01: bỏ câu “chưa đối chiếu hình hai bản nên không khẳng định là cùng một video”: Short 31/08 là bản đăng lại cùng đoạn phim với video TikTok 26/03/2026 (kiểm chứng 17 khung; tôi tự mở xem hai bảng khung, 17/17 khung cùng mốc giây trùng cảnh, phụ đề, khung cuối), chỉ khác mô tả.',
    'Số bài của người khác nhắc Colora trực tiếp trong cửa sổ: 4 (thu thập) → ≥7: thêm ttv-01 (17/10), ttv-02 (25/10), ttv-03 (28/10) của @claire_colors (nguồn: kiểm chứng, đường theo tác giả); số video liên quan trong danh sách chính 6 → 9.',
    'Thêm 4 bài chỉ nhắc Didi Plums (không Colora) do kiểm chứng ghi nhận ở phần phương pháp nhưng không đưa vào danh sách: @abotellod_crafts 14/10 03:37Z; @anablendscolour 15/10, 26/10, 31/10 (ttx-01…04; tôi tính lại từ danh sách yt-dlp theo tác giả; T2; colora_related=indirect).',
    'Khẳng định vắng mặt “Không có video TikTok nào khác của người khác nhắc Colora trong mẫu tìm kiếm ngoài tt-04…tt-09” (kiểm chứng: holds=false): loại khỏi mục vắng mặt đã kiểm chứng, chuyển thành phát hiện 3 và 8 (tìm kiếm bỏ sót ít nhất 3 bài; ≥7 là cận dưới).',
    'Nhãn quảng cáo/hợp tác: thu thập ghi isAd/commerceInfo chỉ đọc được cho 1 bài; kiểm chứng và tôi tính lại: isAd=false, adLabel=null cho cả 6 bài tt-04…tt-09; ttv-01…03 chưa có cờ → khẳng định rút xuống “6/9 bài”.',
    '“#creatorsearchinsights” ở tt-04 là thẻ chương trình của TikTok mà tác giả gắn ở gần như mọi bài, không phải nhãn quảng cáo hay hợp tác (theo kiểm chứng).',
    'Tên kênh YouTube steph108: handle thật là @steph10892 (tên hiển thị “steph108”); “@steph108/videos” không tồn tại; đọc 14 video gần nhất thay vì 12.',
    'Các mục “blocked” của thu thập đã gỡ được nhờ kiểm chứng: RSS YouTube (HTTP 200, 15 mục), chi tiết 19/68 Short (ngày 17/07/2024–05/11/2024), bài cộng đồng YouTube (kênh không có tab), nhãn quảng cáo 5/6 bài, liệt kê 3 hồ sơ bằng yt-dlp theo secUid (@colora.app 2 video 2025, @getcolora.app 0, @colora 0); xem bản đồ năng lực.',
    'Số thẻ #coloraapp: 15 video / 24.187 lượt (thu thập) → 24.219 lượt (kiểm chứng đọc lại); dùng cả hai kèm nguồn.',
    'Người theo dõi TikTok @didiplums: 32.400 (hiển thị làm tròn) → dùng 32.354 (statsV2) cho mọi phép tính.',
    'TikTok @colora.app: collector ghi “chưa xác nhận”; nay xác định (T2) là sản phẩm khác: 2 video 05–06/2025 về tô màu ảnh cũ bằng AI, khớp “Colora – Photo Colorizer” (Instagram @colora.app, web getcolora.app; ig/web_snapshots_20261103.json), trước ngày phát hành app 18/03/2026; @getcolora.app vẫn chưa xác nhận.',
    'Bảng quét tác giả của kiểm chứng (creator_scan) có cả handle trùng tên (hellocolora, coloraclub, colora.world…) và chuỗi con “colora” có thể dương tính giả (ví dụ #OhuhuColorAndBlend); tôi loại 11 handle thực thể khác và đếm lại bằng từ riêng “colora” + #coloraapp: 37 bài (30 trước, 7 trong, 0 sau).',
]

digest = {
    'channel': 'tt_yt',
    'window_utc': ['2026-10-13T00:00:00Z', '2026-10-31T23:59:59Z'],
    'read_date': '2026-11-03 (thu thập 07:30–09:30Z; kiểm chứng 09:30–10:30Z); chốt 2026-11-04',
    'tier_scale_note': 'Thang T1–T4 của báo cáo truyền thông đối thủ (T1 = đã tự mở xem; T2 = ngày/số/chú thích do nền tảng trả; T3 = bên thứ ba; T4 = suy luận), KHÁC thang “Cổng 2 — Tầng bằng chứng” của analysis-integrity.',
    'label_rules': {
        'actor': 'colora = tài khoản/Page/quảng cáo/store/web của app; founder = Didi Plums; partner = Ohuhu, The Bright Agency…; third_party = người khác đăng; platform = nền tảng',
        'colora_related': 'yes = nhắc/hiện Colora (app, web, store) trong chữ, lời hoặc hình; indirect = không nhắc Colora nhưng nhắc người sáng lập/công cụ/sách của Didi (bài của người khác); no = bài Didi tự đăng không nhắc/không hiện app',
        'verification': 'confirmed | corrected | missed-by-collector | unverified',
        'same_event_key': '<actor>-<YYYY-MM-DD>-<HHMM UTC>-<loại>; loại: tiktok-video, tiktok-photo, tiktok-post (chưa biết dạng bài), yt-short, yt-video',
        'anchors': 'mốc neo (in_window=false) tối đa 3 mỗi nguồn: TikTok @didiplums (tt-02, tt-03, tt-10), YouTube @DidiPlums (yt-01, yt-02, yt-03), YouTube người khác (yt-04, yt-05)',
    },
    'timeline': timeline,
    'findings': findings,
    'vs_baseline': vs_baseline,
    'verified_absences': verified_absences,
    'capability_map': capability_map,
    'open_questions': open_questions,
    'numbers_used': numbers_used,
    'corrections_applied': corrections_applied,
    'extra_items_from_verification_scan': [
        {'id': 'ttx-01', 'handle': 'abotellod_crafts', 'video_id': '7696362652431355142', 'date_utc': '2026-10-14T03:37:57Z', 'view': 591, 'like': 47, 'comment': 5, 'share_shareCount': 2, 'save': 6},
        {'id': 'ttx-02', 'handle': 'anablendscolour', 'video_id': '7697018418104372502', 'date_utc': '2026-10-15T22:02:40Z', 'view': 349, 'like': 33, 'comment': 6, 'share_shareCount': 0, 'save': 2},
        {'id': 'ttx-03', 'handle': 'anablendscolour', 'video_id': '7701098126060293409', 'date_utc': '2026-10-26T21:53:57Z', 'view': 304, 'like': 22, 'comment': 4, 'share_shareCount': 0, 'save': 1},
        {'id': 'ttx-04', 'handle': 'anablendscolour', 'video_id': '7702971588039232801', 'date_utc': '2026-10-31T23:03:59Z', 'view': 293, 'like': 16, 'comment': 4, 'share_shareCount': 0, 'save': 0},
    ],
    'source_files': {
        'collect': ROOT + 'synthesis/_inputs/collect_tt_yt.json', 'verify': ROOT + 'synthesis/_inputs/verify_tt_yt.json',
        'recompute_script': SYN + '_scripts/recompute_tt_yt.py', 'recompute_output': SYN + '_scripts/recompute_tt_yt_output.json',
        'builder_script': SYN + '_scripts/build_digest_tt_yt.py',
    },
}

# ---------------------------------------------------------------- kiểm hình thức
n_in = sum(1 for t in timeline if t['in_window'])
assert n_in == 13 and len(timeline) == 21 and len(findings) == 8 and len(verified_absences) == 10 and len(open_questions) == 7
req = {'date_utc', 'in_window', 'actor', 'event', 'tier', 'refs', 'url', 'verification', 'colora_related', 'same_event_key'}
for t in timeline:
    assert req <= set(t), t['date_utc']
    assert t['actor'] in {'colora', 'founder', 'partner', 'third_party', 'platform'}
    assert t['verification'] in {'confirmed', 'corrected', 'missed-by-collector', 'unverified'}
    assert t['colora_related'] in {'yes', 'no', 'indirect'}
    # in_window khớp ngày
    assert t['in_window'] == ('2026-10-13T00:00:00Z' <= t['date_utc'] <= '2026-10-31T23:59:59Z'), t['date_utc']
assert len({t['same_event_key'] for t in timeline}) == len(timeline)
assert sum(1 for t in timeline if not t['in_window']) == 8
for c in capability_map:
    assert c['status'] in {'chạy được', 'một phần', 'chặn-vì', 'chưa-thử-vì'}, c['what']

out = SYN + 'digest_tt_yt.json'
json.dump(digest, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ghi', out, 'timeline', len(timeline), 'in_window', n_in, 'findings', len(findings), 'absences', len(verified_absences),
      'capability', len(capability_map), 'open_q', len(open_questions), 'numbers', len(numbers_used), 'corrections', len(corrections_applied))
