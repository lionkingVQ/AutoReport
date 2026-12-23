#!/usr/bin/env python3
"""Tao items.csv + result.json (cung cau truc voi ket qua tra ve) tu danh sach da kiem tay.
Moi muc o day da duoc MO XEM / DOC truc tiep trong phien 2026-11-03 (xem cot tier + note + evidence_paths).

Chay: python build_outputs.py [--listicle-fetched N --listicle-ok N --listicle-rel N --listicle-window N --listicle-winrel N]
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EARNED = HERE.parent
AA = EARNED.parents[3]
sys.stdout.reconfigure(encoding="utf-8")

BA = "products/AA/Audited/research/colora_comms_20261013_20261031/earned"
BM = "products/AA/scratchpad/colora-comms-20261103/media/earned"


def slug(u: str) -> str:
    return hashlib.md5(u.encode()).hexdigest()[:8]


def th(u: str) -> str:
    return f"{BM}/pw/reddit_threads/{slug(u)}.json"


U_DIDI1 = "https://www.reddit.com/r/ColoringCozy/comments/1x6ninb/someof_the_pages_i_have_coloured_in_didi_plums/"
U_DIDI2 = "https://www.reddit.com/r/Coloring/comments/1x9z2s9/autumn_coloring/"
U_DIDI3 = "https://www.reddit.com/r/Coloring/comments/1xbc22v/galaxy_sky_in_didi_plums_summer_cuties/"
U_DIDI4 = "https://www.reddit.com/r/Coloring/comments/1xkcddc/first_two_pages_ever_i_already_love_this_so_much/"
U_C1018 = "https://www.reddit.com/r/Coloring/comments/1x99oz0/choosing_markers_for_palettes/"
U_C1005 = "https://www.reddit.com/r/Coloring/comments/1wyjb5o/digital_coloring/"
U_C0907 = "https://www.reddit.com/r/Ohuhu/comments/1w9g4fu/blending_alcohol_markers/"
U_C0822 = "https://www.reddit.com/r/Coloring/comments/1vvimda/36_done_lava_gummy_chocolate_cake/p5b4fq6/"
REDDIT_CSV = f"{BA}/reddit_colora_app_mentions.csv"
DIDI_CSV = f"{BA}/reddit_didi_posts.csv"
PAGES = f"{BM}/pages"

IN = []   # trong cua so
ANC = []  # neo truoc cua so


def add(lst, **kw):
    kw.setdefault("boundary_flag", False)
    kw.setdefault("cta_offer", "")
    kw.setdefault("metrics", "")
    kw.setdefault("text_seen", "")
    kw.setdefault("note", "")
    kw.setdefault("date_basis", "ngày đăng")
    lst.append(kw)


# ---------------------------------------------------------------- TRONG CUA SO
add(IN, date_utc="2026-10-15T14:43:25Z", in_window=True, kind="forum_post", url=U_DIDI1, mentions_colora="indirect", tier="T2",
    summary="Người dùng thường đăng gallery các trang đã tô trong sách giấy 'Summer Cuties' của Didi Plums (r/ColoringCozy). Bài không nhắc Colora.",
    text_seen="Someof the pages I have coloured in Didi Plums' Summer Cuties | ... Using Ohuhu Honolulus obviously.",
    metrics="điểm 9, 6 bình luận (đọc trang thread 03/11)",
    date_basis="ngày đăng (created-timestamp trên trang thread Reddit)",
    note="'indirect' = nhắc người sáng lập/sách của Didi Plums, không nhắc Colora. Chỉ đọc chữ; ảnh gallery chưa xem. Bình luận tải được trên trang không có chữ 'Colora'.",
    evidence_paths=[DIDI_CSV, th(U_DIDI1)])
add(IN, date_utc="2026-10-16T19:24:31Z", in_window=True, kind="other", url="https://mwm.ai/apps/colora-coloring-community/6755427681",
    mentions_colora="yes", tier="T1",
    summary="Trang thư mục app tự động của MWM (nhà phát hành Color Pop theo báo cáo nền) về Colora: tóm tắt tính năng từ listing, Downloads 10k+ (App Store), 4,7/5 từ 411 ratings, hạng ngoài top 30 US Free Lifestyle; FAQ nêu Colora không liên kết với Ohuhu. Không phải bài biên tập.",
    text_seen="The app shatters the lonely hobby stereotype. It provides a vibrant hub, letting users color, share, and connect with a dedicated art community. | Colora is not affiliated with, endorsed, or sponsored by Ohuhu.",
    metrics="Downloads 10k+; User Rating 4.7/5; Total Ratings 411; 'Outside top 30 · US Free · Lifestyle' (đọc 03/11; số ước lượng của MWM = T3)",
    date_basis="article:modified_time của trang (lần cập nhật tự động, không phải ngày đăng bài)",
    note="Câu 'Colora is not affiliated with, endorsed, or sponsored by Ohuhu' cũng nằm trong mô tả App Store US (đọc 03/11). Trang MWM là bản tóm tắt do máy sinh; 411 ratings là số của MWM, khác 259 trên trang App Store US cùng ngày (khác phạm vi nước).",
    evidence_paths=[f"{PAGES}/partners/mwm_ai_apps_colora_coloring_community_6755427681_282a43c5.txt", f"{PAGES}/appstore_us_6755427681_extract_no_reviews.txt"])
U_P1017 = "https://www.reddit.com/r/AdultColoring/comments/1x86m8u/picking_color_palettes/"
add(IN, date_utc="2026-10-17T18:50:58Z", in_window=True, kind="forum_post", url=U_P1017 + "phcsia2/", mentions_colora="indirect", tier="T1",
    summary="Bình luận trong thread 'Picking color palettes' (r/AdultColoring) gợi ý công cụ web của người sáng lập: 'didiplums has a palette generator for Ohuhu markers...' — cùng tính năng Ohuhu Palette Generator có trong Colora, nhưng bình luận không nhắc app.",
    text_seen="didiplums has a palette generator for Ohuhu markers if you have those. You can even specify which set you have.",
    metrics="bình luận 2 điểm; thread 4 điểm/3 bình luận (đọc 03/11)",
    date_basis="thuộc tính ts của bình luận trên trang thread Reddit",
    note="'indirect' = nhắc người sáng lập/công cụ của Didi Plums, không nhắc Colora. Hai bình luận còn lại của thread gợi ý nguồn khác (tìm 'ohuhu color palettes' trên Pinterest/Google; bộ palette của một nghệ sĩ khác). Nằm trong mẫu 89 mục Reddit nhắc Didi Plums (reddit_didi_mentions.csv).",
    evidence_paths=[f"{BA}/reddit_didi_mentions.csv", th(U_P1017)])
add(IN, date_utc="2026-10-18T18:11:18Z", in_window=True, kind="forum_post", url=U_C1018 + "phjik2h/", mentions_colora="yes", tier="T1",
    summary="Bình luận của người dùng thường trong thread hỏi cách chọn marker cho palette (r/Coloring) giới thiệu 'Colora and Marker Muse' để tạo palette màu. Đây là mục DUY NHẤT nêu tên app Colora trong cửa sổ trên Reddit (3 đường tìm độc lập đều ra đúng mục này).",
    text_seen="If I’m understanding you correctly there are a couple great apps for that. I enjoy Colora and Marker Muse. You can put in the vibe you want and pick how many colors and it’ll generate a palette for you and show you the colors together.",
    metrics="bình luận 1 điểm; thread 2 điểm/2 bình luận (đọc 03/11)",
    date_basis="thuộc tính ts của bình luận trên trang thread Reddit (khớp kho Arctic Shift)",
    note="Thread đăng 2026-10-18T17:57:09Z (người hỏi không nhắc app); bình luận sau 14 phút. Tài khoản thường, không lưu tên; không có bằng chứng liên hệ với Colora (T4: không xác định).",
    evidence_paths=[REDDIT_CSV, th(U_C1018)])
add(IN, date_utc="2026-10-19T14:55:22Z", in_window=True, kind="forum_post", url=U_DIDI2, mentions_colora="indirect", tier="T2",
    summary="Người dùng thường đăng gallery tô màu (r/Coloring), lời mô tả nhắc sách Didi Plums; không nhắc Colora.",
    text_seen="I've really been enjoying Didi Plums coloring books.",
    metrics="điểm 48, 1 bình luận (đọc 03/11)", date_basis="ngày đăng (created-timestamp trên trang thread Reddit)",
    note="Chỉ đọc chữ; ảnh gallery chưa xem.", evidence_paths=[DIDI_CSV, th(U_DIDI2)])
add(IN, date_utc="2026-10-21T03:06:36Z", in_window=True, kind="forum_post", url=U_DIDI3, mentions_colora="indirect", tier="T1",
    summary="Ảnh một trang trong sách giấy tô bằng marker (đã xem ảnh: trang sách kẹp bằng kẹp giấy, ống bút và bảng mã màu bên cạnh, không có giao diện app); tiêu đề nhắc 'Didi Plums Summer Cuties'.",
    text_seen="Galaxy Sky in Didi Plums Summer Cuties 🩷",
    metrics="điểm 39, 0 bình luận (đọc 03/11)", date_basis="ngày đăng (created-timestamp trên trang thread Reddit)",
    note="Không nhắc Colora; ảnh cho thấy tô giấy, không phải tô số trong app.",
    evidence_paths=[DIDI_CSV, th(U_DIDI3)])
add(IN, date_utc="2026-10-21T16:25:00Z", in_window=True, kind="other", url="https://www.facebook.com/profile.php?id=1292076903990306",
    mentions_colora="yes", tier="T2",
    summary="Bài mới nhất hiển thị công khai trên Facebook Page 'Colora' (App Page): video 0:25 cùng nội dung reel IG 21/10. Trang ghi AF10 S.R.L. chịu trách nhiệm quản lý trang và dẫn tới getcolora.com.",
    text_seen="POV: you finally found a coloring app that doesn’t stress you out | Intro: Cozy coloring on iPhone and iPad. Color, share your art and find inspiration every day. | AF10 S.R.L. is responsible for this Page",
    metrics="9 follower; bài có 1 phản ứng; 'Not yet rated (0 reviews)' (đọc 03/11)",
    date_basis="giờ hiển thị trên trang '21 October at 23:25' (múi giờ trình duyệt Asia/Saigon = UTC+7) đổi sang UTC",
    note="Ngoài nhóm earned (kênh của chính Colora), ghi để tránh sót; có thể trùng agent ig/ads_meta. Khi không đăng nhập chỉ thấy 1 bài, không liệt kê được bài khác. Video chưa xem. Đối chiếu giờ: reel IG cùng nội dung 2026-10-21T16:24Z (số nền) khớp.",
    evidence_paths=[f"{BM}/pw/fb/www_facebook_com_profile_php_id_1292076903990306_1ddc830b.txt", f"{BM}/pw/fb/www_facebook_com_profile_php_id_1292076903990306_1ddc830b.png"])
add(IN, date_utc="2026-10-29T08:48:43Z", in_window=True, kind="partner_post", url="https://www.instagram.com/p/DfEnWX4z8Kz/", mentions_colora="no", tier="T1",
    summary="Bài IG của @ohuhuart (546K follower) công bố Ohuhu Art Advent Calendar 2026 có hàng tại EU/UK (Ohuhu.com và Amazon US·CA·UK·EU), 'Stock is limited, and there won’t be a restock'. Ảnh bìa 'Ohuhu Christmas Art Advent Calendar – NOW IN EU & UK' (đã xem). Không nhắc Didi Plums hay Colora.",
    text_seen="A little Christmas creativity has arrived in Europe & UK! 🎄✨ | The Ohuhu Art Advent Calendar 2026 is now in stock on Ohuhu.com and Amazon in US · CA · UK · EU (Germany, France, Italy, Spain & Netherlands) 🎁 Open a new door each day to discover art supplies and festive projects that bring you closer to Christmas. | Stock is limited, and there won’t be a restock. Find the shopping link in our bio. 💚 | #ohuhu #ohuhuartadventcalendar #adventcalendar2026",
    metrics="852 lượt thích, 119 bình luận (đọc 03/11 qua trang embed công khai)", cta_offer="Shopping link in bio; hàng giới hạn, không nhập thêm",
    date_basis="suy từ mã bài IG (media id → 2026-10-29T08:48:43Z), khớp nhãn 'Edited · 4d' và bài Verge cùng ngày",
    note="Quan hệ giữa Advent Calendar của Ohuhu và reel 14/10 của Didi (số nền) chưa kiểm: bài này không nêu tên Didi (T4). Caption gốc dùng chữ in đậm Unicode ở đoạn 'Ohuhu.com and Amazon in US · CA · UK · EU (...)'; đã chuẩn hóa về chữ thường để trích.",
    evidence_paths=[f"{BM}/pw/ig_embed/www_instagram_com_p_DfEnWX4z8Kz_embed_captioned__d3ad09ee.png", f"{BM}/pw/ig_embed/www_instagram_com_p_DfEnWX4z8Kz_embed_captioned__d3ad09ee.txt"])
add(IN, date_utc="2026-10-29T15:03:33Z", in_window=True, kind="press",
    url="https://vergemagazine.co.uk/ohuhu-launches-2026-christmas-advent-calendar-with-72-art-markers-and-festive-diy-projects/", mentions_colora="no", tier="T1",
    summary="Bài PR/lifestyle trên Verge Magazine (Anh) về Ohuhu 2026 Christmas Advent Calendar: 24 hộp, hơn 72 marker (cồn + acrylic), marker pad, túi tote, giá £99.99 trên Amazon UK. Toàn văn (đã đọc) không nhắc Didi Plums hay Colora.",
    text_seen="Art supplies brand Ohuhu has unveiled its 2026 Christmas Advent Calendar, bringing together alcohol markers, acrylic markers and festive DIY activities in a 24-day creative countdown... Priced at £99.99",
    metrics="0 bình luận trên trang (đọc 03/11)", cta_offer="Where To Buy: Shop The Ohuhu 2026 Christmas Advent Calendar On Amazon UK (£99.99)",
    date_basis="article:published_time của trang (2026-10-29T15:03:33+00:00)",
    note="Tìm ra qua Google News RSS (link rss/articles giải mã ra URL gốc bằng gnews_resolve.py). Bài nhúng đúng bài IG @ohuhuart ở mục ngay trên.",
    evidence_paths=[f"{PAGES}/didi_ohuhu/vergemagazine_co_uk_ohuhu_launches_2026_christmas_advent_cal_5caa7f36.txt"])
add(IN, date_utc="2026-10-31T14:58:32Z", in_window=True, kind="forum_post", url=U_DIDI4, mentions_colora="indirect", tier="T2", boundary_flag=True,
    summary="Người dùng mới đăng gallery 2 trang đầu tiên tô trong '90's Cuties' của Didi Plums (r/Coloring); không nhắc Colora.",
    text_seen="Not perfect but I feel ok with it no being 🥰 | 90’s cuties by Didi Plums!",
    metrics="điểm 89, 11 bình luận (đọc 03/11)", date_basis="ngày đăng (created-timestamp trên trang thread Reddit)",
    note="Cách biên cuối cửa sổ khoảng 9 giờ. Chỉ đọc chữ; ảnh gallery chưa xem; 10/11 bình luận tải được không có chữ 'Colora'.",
    evidence_paths=[DIDI_CSV, th(U_DIDI4)])
add(IN, date_utc="2026-10-31T18:42:00Z", in_window=True, kind="other", url="https://www.facebook.com/didiplums/", mentions_colora="unknown", tier="T2", boundary_flag=True,
    summary="Bài mới nhất hiển thị công khai trên Facebook Page của Didi Plums: video 0:41 'One last spooky night…' (cùng chủ đề reel IG 31/10 theo số nền). Phần chữ hiển thị bị cắt ('See more') nên chưa biết có nhắc Colora hay không.",
    text_seen="One last spooky night… can we make it last a little longer? | Just one more scary story and a few extra treats before Halloween is over.",
    metrics="3,6K follower; bài có 1 phản ứng (đọc 03/11)",
    date_basis="giờ hiển thị trên trang '1 November 2026 at 01:42' (UTC+7) đổi sang UTC",
    note="Ngoài nhóm earned (kênh của người sáng lập). Cách biên cuối khoảng 5 giờ 17 phút; nếu múi giờ hiển thị khác UTC+7 thì mục có thể lệch ra khỏi cửa sổ (đã đo múi giờ Chromium = Asia/Saigon). Video chưa xem.",
    evidence_paths=[f"{BM}/pw/fb/www_facebook_com_didiplums__268bb8c2.txt", f"{BM}/pw/fb/www_facebook_com_didiplums__268bb8c2.png"])

# ---------------------------------------------------------------- NEO TRUOC CUA SO (toi da 3 / nguon)
add(ANC, date_utc="2026-10-12T10:27:46Z", in_window=False, kind="partner_post",
    url="https://ohuhu.com/blogs/news/meet-ohuhu-honolulu-2s-the-chisel-tip-with-a-softer-touch", mentions_colora="no", tier="T1",
    summary="Bài blog Ohuhu về bút Honolulu 2S đầu đục — bài mới nhất của ohuhu.com/blogs/news tại 03/11. Không nhắc Colora/Didi Plums. Blog không có bài nào trong 13–31/10.",
    text_seen="Meet Ohuhu Honolulu 2S: The Chisel Tip, with a Softer Touch", date_basis="thẻ time của trang (JSON-LD ghi 03:27:46Z, lệch 7 giờ; cả hai trước 13/10)",
    note="Neo ngay trước cửa sổ cho nguồn 'Ohuhu blog'.", evidence_paths=[f"{PAGES}/ohuhu_anchors/ohuhu_com_blogs_news_meet_ohuhu_honolulu_2s_the_chisel_tip_w_bcad0623.txt", f"{PAGES}/didi_ohuhu/ohuhu_com_blogs_news_461db364.txt"])
add(ANC, date_utc="2026-10-05T20:49:32Z", in_window=False, kind="forum_post", url=U_C1005 + "pe3b2uf/", mentions_colora="yes", tier="T1",
    summary="Bình luận của người đăng thread 'Digital coloring' (r/Coloring, bài ảnh chụp màn hình app) trả lời 'What app is this?': dán link App Store của Colora, nói có trang free/premium của Didi Plums, 'I just pay the 2.99 weekly', và app cho tải ảnh lên để tô.",
    text_seen="https://apps.apple.com/us/app/colora-adult-coloring-book/id6755427681 | This one has free or premium pages from Didi plum. The one colored in was one of the daily pages. I just pay the 2.99 weekly. And they also let you upload pictures like if you took a picture of a page in a coloring book and they let you add coloring pages downloads.",
    metrics="bình luận 3 điểm; thread 26 điểm/6 bình luận (đọc 03/11)", date_basis="thuộc tính ts của bình luận trên trang thread Reddit",
    note="Giá '2.99 weekly' do người dùng tự nêu (T3); IAP Weekly ghi nhận 17/10 là $4.99 → lệch chưa giải thích (khuyến mãi/giá thử/khác vùng — không kiểm được). Hai bình luận ngày 07/10 trong thread nhắc 'the app' (không nêu tên) và hướng dẫn dùng blender/shadow colors. Neo ngay trước cửa sổ cho nguồn Reddit.",
    evidence_paths=[REDDIT_CSV, th(U_C1005)])
add(ANC, date_utc="2026-10-01T21:02:04Z", in_window=False, kind="newsletter", url="https://didiplums.beehiiv.com/p/your-october-s-free-page-is-finally-here", mentions_colora="yes", tier="T1",
    summary="Bản tin của Didi Plums: trang tô miễn phí tháng 10 (trích sách Spooky Nights), bình chọn bìa cho sách Winter Cuties, và khối quảng bá Colora cuối thư. Đây là bài bản tin mới nhất tới 03/11.",
    text_seen="🎨 Color my pages on your iPhone or iPad! | Meet Colora, my digital coloring app. It's a place where you can: Color Didi Plums pages with markers, pencils and brushes that feel like the real thing. Find a new page every day, with nothing to print. Color anywhere: on the couch, on the train, in bed, and pick up right where you left off.",
    cta_offer="👉 Get Colora now on the App Store and start your first page today! | trang miễn phí tháng 10 | bình chọn bìa Winter Cuties",
    date_basis="JSON-LD datePublished của trang bản tin",
    note="Kênh của người sáng lập; có thể trùng agent web. Neo ngay trước cửa sổ cho nguồn bản tin.",
    evidence_paths=[f"{PAGES}/didi_ohuhu/didiplums_beehiiv_com_p_your_october_s_free_page_is_finally__5272da0c.txt", f"{PAGES}/didi_ohuhu/didiplums_beehiiv_com_sitemap_xml_740365e0.html"])
add(ANC, date_utc="2026-10-01T04:05:52Z", in_window=False, kind="tiktok_video", url="https://www.tiktok.com/@claire_colors/photo/7691545769190624542", mentions_colora="yes", tier="T2",
    summary="Bài ảnh của một creator TikTok nhỏ: tô hai trang cozy bằng app Colora (trang của Didi Plums), gắn #ColoraApp #DigitalColoring #DidiPlums #FallColoring #ColoringTok.",
    text_seen="Two cozy pages colored digitally in the Colora app by Didi Plums. #ColoraApp #DigitalColoring #DidiPlums #FallColoring #ColoringTok",
    metrics="153 lượt xem, 9 tim, 3 bình luận, 0 chia sẻ (đọc 03/11 bằng scripts/social_extract.py)",
    date_basis="suy từ id bài TikTok (id >> 32 = 2026-10-01T04:05:52Z)",
    note="Không mở được trang bài: captcha 'Drag the slider to fit the puzzle' (không vượt); caption lấy từ kết quả tìm kiếm DuckDuckGo. Thuộc phạm vi agent tt_yt — ghi lại vì là nhắc đến bởi bên thứ ba. Neo cho nguồn creator.",
    evidence_paths=[f"{BM}/tiktok_claire/social_extract_output.json", f"{BA}/web_search_hits.csv"])
add(ANC, date_utc="2026-09-30T09:14:00Z", in_window=False, kind="partner_post", url="https://ohuhu.com/blogs/news/ohuhu-spooky-doors-2026-create-unlock-win", mentions_colora="no", tier="T1",
    summary="Bài blog Ohuhu 'Spooky Doors 2026' (thử thách mạng xã hội + Golden Door Run, mở 01/10/2026 12:01 PDT). Không nhắc Colora/Didi Plums.",
    text_seen="Ohuhu Spooky Doors 2026: Create, Unlock & Win", date_basis="thẻ time của trang (JSON-LD ghi 02:14:00Z, lệch 7 giờ)",
    note="Neo thứ hai cho nguồn Ohuhu blog.", evidence_paths=[f"{PAGES}/ohuhu_anchors/ohuhu_com_blogs_news_ohuhu_spooky_doors_2026_create_unlock_w_6b5cb557.txt"])
add(ANC, date_utc="2026-09-26T16:31:52Z", in_window=False, kind="newsletter", url="https://didiplums.beehiiv.com/p/it-s-blending-o-clock", mentions_colora="no", tier="T1",
    summary="Bản tin Didi Plums: hợp tác Ohuhu cho thử thách #OhuhuColorAndBlend — trang tô miễn phí, đăng IG trước 30/09 kèm 3 hashtag, giải Honolulu 2S 120 màu (Ohuhu bốc thêm 3 người nhận bộ 48 màu), công bố 10/10; bài không nhắc Colora.",
    text_seen="I teamed up with Ohuhu for their #OhuhuColorAndBlend Challenge, and I drew a brand new page just for the occasion. | every entry must be your own work, colored by hand, with no AI-generated or AI-edited images.",
    cta_offer="Get the page now (didiplums.com/ohuhu) — thắng Honolulu 2S 120-color set", date_basis="JSON-LD datePublished của trang bản tin",
    note="Neo thứ hai cho nguồn bản tin.", evidence_paths=[f"{PAGES}/didi_ohuhu/didiplums_beehiiv_com_p_it_s_blending_o_clock_103354d1.txt", f"{PAGES}/partners/didiplums_com_ohuhu_6e0d6273.txt"])
add(ANC, date_utc="2026-09-15T16:52:56Z", in_window=False, kind="newsletter", url="https://didiplums.beehiiv.com/p/new-release-spooky-nights-by-didi-plums-bf07", mentions_colora="no", tier="T1",
    summary="Bản tin Didi Plums: ra mắt sách giấy 'Spooky Nights' (40 trang, Amazon + bản in tại nhà); bài không nhắc Colora.",
    text_seen="I'm thrilled to announce that my newest coloring book, Spooky Nights, is finally here!", cta_offer="Buy Paperback on Amazon | Get the printable version",
    date_basis="JSON-LD datePublished của trang bản tin", note="Neo thứ ba cho nguồn bản tin.",
    evidence_paths=[f"{PAGES}/didi_ohuhu/didiplums_beehiiv_com_p_new_release_spooky_nights_by_didi_pl_aa2cf4a7.txt"])
add(ANC, date_utc="2026-09-07T13:49:24Z", in_window=False, kind="other", url="https://apps.apple.com/us/story/id1681919189", mentions_colora="no", tier="T1",
    summary="Story biên tập của Apple (US) 'The Best Coloring Apps' liệt kê 11 app: Lake, Disney Coloring World, Pigment, My Little Pony Color By Magic, Barbie Color Creations, Crayola Create and Play, Marvel: Color Your Own, Colorfy, Miyako Coloring Book, Colorgram, Colorest. Không có Colora.",
    text_seen="FROM THE EDITORS | The Best Coloring Apps",
    date_basis="JSON-LD datePublished = dateModified = 2026-09-07T13:49:24Z (chưa sửa tới 03/11)",
    note="Bằng chứng cho 'không thấy Apple biên tập nhắc Colora'; trang không đổi trong cửa sổ.", evidence_paths=[f"{PAGES}/apple_story_1681919189.txt"])
add(ANC, date_utc="2026-09-07T06:45:22Z", in_window=False, kind="forum_post", url=U_C0907 + "p8b2716/", mentions_colora="yes", tier="T1",
    summary="Bình luận trong thread 'Blending alcohol markers' (r/Ohuhu, người hỏi tìm app chọn màu/blend cho marker): người dùng đáp ngắn là dùng app Colora.",
    text_seen="I use the Colora app", metrics="bình luận 1 điểm; thread 9 điểm/9 bình luận (đọc 03/11)", date_basis="thuộc tính ts của bình luận trên trang thread Reddit",
    note="Neo thứ hai cho nguồn Reddit.", evidence_paths=[REDDIT_CSV, th(U_C0907)])
add(ANC, date_utc="2026-08-22T23:04:55Z", in_window=False, kind="forum_post", url=U_C0822, mentions_colora="yes", tier="T1",
    summary="Bình luận trên thread tô màu rất nổi (1.747 điểm/48 bình luận lúc đọc, r/Coloring) mời người đăng 'posting on colora app too for completed pages'.",
    text_seen="I love seeing your coloring posts aahhh 😍 inspoooo. Ples consider posting on colora app too for completed pages",
    metrics="bình luận 1 điểm; thread 1.747 điểm/48 bình luận (đọc 03/11)", date_basis="thuộc tính ts của bình luận trên trang thread Reddit",
    note="Lời mời đăng bài hoàn thành lên app (giới thiệu chéo kiểu cộng đồng); không xác định được người viết có liên hệ Colora hay không (T4). Neo thứ ba cho nguồn Reddit.",
    evidence_paths=[REDDIT_CSV, th(U_C0822)])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--listicle-fetched", type=int, default=216)
    ap.add_argument("--listicle-ok", type=int, default=163)
    ap.add_argument("--listicle-rel", type=int, default=62)
    ap.add_argument("--listicle-window", type=int, default=22)
    ap.add_argument("--listicle-winrel", type=int, default=12)
    a = ap.parse_args()

    IN.sort(key=lambda r: r["date_utc"])
    ANC.sort(key=lambda r: r["date_utc"], reverse=True)
    items = IN + ANC
    for i, r in enumerate(items, 1):
        r["id"] = f"earned-{i:02d}"

    # ------------------------------------------------------------ items.csv
    cols = ["id", "date_utc", "in_window", "kind", "url", "summary", "text_seen", "metrics", "mentions_colora", "cta_offer", "tier", "evidence_paths", "note"]
    with (EARNED / "items.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in items:
            note = r["note"]
            extra = f" [date_basis: {r['date_basis']}]" + (" [boundary_flag=true]" if r["boundary_flag"] else "")
            w.writerow([r["id"], r["date_utc"], str(r["in_window"]).lower(), r["kind"], r["url"], r["summary"], r["text_seen"], r["metrics"],
                        r["mentions_colora"], r["cta_offer"], r["tier"], " | ".join(r["evidence_paths"]), (note + extra).strip()])

    # ------------------------------------------------------------ result.json
    out_items = []
    for r in items:
        out_items.append({
            "id": r["id"], "date_utc": r["date_utc"], "in_window": r["in_window"], "kind": r["kind"], "url": r["url"], "summary": r["summary"],
            "tier": r["tier"], "text_seen": r["text_seen"], "metrics": r["metrics"], "mentions_colora": r["mentions_colora"],
            "cta_offer": r["cta_offer"], "date_basis": r["date_basis"], "boundary_flag": r["boundary_flag"], "note": r["note"],
            "evidence_paths": r["evidence_paths"],
        })
    sys.path.insert(0, str(HERE))
    from result_parts import PARTS  # noqa: E402

    result = json.loads(json.dumps(PARTS, ensure_ascii=False))
    result["items"] = out_items
    result["coverage"]["items_total_seen"] = len(items)
    result["coverage"]["items_in_window"] = len(IN)
    result_txt = json.dumps(result, ensure_ascii=False, indent=1)
    result_txt = (result_txt.replace("{{LIST_FETCHED}}", str(a.listicle_fetched)).replace("{{LIST_OK}}", str(a.listicle_ok))
                  .replace("{{LIST_REL}}", str(a.listicle_rel)).replace("{{LIST_WINDOW}}", str(a.listicle_window))
                  .replace("{{LIST_WINREL}}", str(a.listicle_winrel)))
    (EARNED / "result.json").write_text(result_txt, encoding="utf-8")
    print("items:", len(items), "in window:", len(IN), "anchors:", len(ANC))


if __name__ == "__main__":
    main()
