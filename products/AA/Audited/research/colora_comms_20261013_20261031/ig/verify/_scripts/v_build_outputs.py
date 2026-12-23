#!/usr/bin/env python3
"""Dựng bộ kết quả kiểm chứng kênh ig (agent verify): verify_result_ig.json + 4 bảng CSV.
Dữ liệu dưới đây là kết luận đã đối chiếu với file bằng chứng cùng thư mục (ytdlp_meta_*, profile_pw_*, embed_tagged_*, graph_reread_*,
whisper_recheck_*, handle_probe_*, linktree_reread_*, threads_*, tracker_probe_*, search_discovery_*, _graph/*).
Dùng:  python -X utf8 -I v_build_outputs.py
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
V = HERE.parent
REL = "products/AA/Audited/research/colora_comms_20261013_20261031/ig/verify/"
MED = "products/AA/scratchpad/colora-comms-20261103/media/ig/"

verdicts = [
    {"id": "ig-01", "verdict": "corrected",
     "evidence": "Ngày 2026-10-14T21:13:30Z khớp 3 nguồn độc lập nhau (Graph raw, yt-dlp epoch, trang embed); trong cửa sổ, không sát biên. Like/bình luận 364/10 giống ở Graph 08:11Z, yt-dlp 09:11Z, embed 09:26Z, Graph 09:27Z; view_count 13.650 không đổi ở 09:27Z. Đã mở xem lại bảng 75 khung 1 fps + khung 0,3 s và 75,2 s (T1): mở hộp Ohuhu 'Christmas Art Advent Kit / 24 Days of Creative Joy', chỉ thấy bàn tay, sách 'CUTIES' ở nền, không có giao diện/logo Colora. Caption có 'Gifted by @ohuhuart' + mã DIDIPLUMS10; nhạc 'Auni · Twinkling Lights (Reimagined)' (embed). whisper chạy lại 2 chế độ: 0 đoạn. Embed không có nhãn Paid partnership.",
     "correction": "Ghi chú 'phần lớn hỏi giá/nơi mua' sai mức độ: trong 10 bình luận (yt-dlp) chỉ 3 hỏi giá/nơi mua/khu vực bán ('Where can I get that I need it and how much it cost', 'WoW, How much is it ?', 'I want it ! But but possible in Europe ...'); 7/10 là khen/biểu tượng/'I need it'. Phần còn lại của mục đúng."},
    {"id": "ig-02", "verdict": "corrected",
     "evidence": "Ngày 2026-10-21T16:24:53Z khớp Graph, yt-dlp (chủ bài 'Colora', channel colora_app) và header embed 'colora_app and didiplums'. Like 245, bình luận 8 không đổi; view_count 12.763 (Graph 08:11Z) → 12.768 (09:27Z, +5). Đã xem lại cả 25 khung 1 fps + khung 0,3 s và 25,2 s + phóng to biểu tượng (T1): hook chữ giây 0–2 đúng nguyên văn 'POV: you finally found a coloring app that doesn't stress you out.'; không có CTA/URL/badge cửa hàng ở cả 25 khung và khung cuối; thanh công cụ trái, dải màu đáy, bánh xe màu giây 19, trang 'Pumpkin Spice Latte' tô xong nền xanh lá. whisper chạy lại 2 chế độ: 0 đoạn (âm thanh chỉ có tiếng bút/nền). 5 bình luận trích dẫn khớp nguyên văn với dữ liệu yt-dlp (3 bình luận còn lại không lấy được). Xếp thứ 3/5 theo view_count và trung vị 12.763 tính lại đúng; thẻ vị trí USA, tag @didiplums đúng.",
     "correction": "Giây 0–1 là màn hình chính (Home Screen) của iPad có biểu tượng Colora và nhãn 'Colora' bên dưới rồi bút chạm vào — không phải 'màn hình khởi động'; reel này không có wordmark 'colora' (wordmark chỉ có ở reel 16/09). Chi tiết T1 mục gốc chưa ghi: lưới thư viện ở giây 2–3 có tiêu đề 'Premium pages' và mọi trang hiện tác giả 'Didi Plums' (trang đang tô là 'Pumpkin Spice Latte'); không xác nhận được trang đó nằm trong mục Premium. Việc view_count là 'số gộp hai tài khoản' không kiểm được công khai."},
    {"id": "ig-03", "verdict": "confirmed",
     "evidence": "Ngày 2026-10-21T20:39:44Z khớp Graph/yt-dlp/embed; like 290, bình luận 5, view_count 10.833 không đổi ở 09:27Z. Xem lại cả 41 khung 1 fps + khung 0,3 s và 41,2 s (T1): tô marker trang 'pool party' trong Spooky Nights, chữ giây 0,3 'POV: You're not ready for spooky season to end', khung cuối là bìa Spooky Nights; không có giao diện/logo Colora. whisper chạy lại: có VAD → 0 đoạn; không VAD beam 1 → 'Music' (no_speech_prob 0,6) nên 'Thank you.' của agent thu thập là nhiễu không tái lập. Bình luận 22/10 về 'Ohuhu Palette Generator' khớp nguyên văn; nhạc 'The_Mountain · With The Morning Light' khớp embed.",
     "correction": ""},
    {"id": "ig-04", "verdict": "confirmed",
     "evidence": "Ngày 2026-10-31T18:42:41Z khớp 3 nguồn; cách hết cửa sổ 5 giờ 17 phút 18 giây nên boundary_flag đúng. Like 157, bình luận 2 không đổi; view_count 5.699 → 5.703 lúc 09:27Z (+4). Xem lại 41 khung + khung 0,3 s và 40,8 s (T1): hook 'One last spooky night…', bìa Spooky Nights ở đầu và cuối, bút 'Ohuhu Art M…' thấy rõ ở giây 3, không có Colora. whisper: không VAD 0 đoạn; có VAD ra 'Thank you.' 0–1 s với no_speech_prob 0,85 (nhiễu) nên không có lời thoại thật. 2 bình luận: '❤️❤️❤️❤️' (01/11) và 'Nice 🤎' (31/10).",
     "correction": ""},
    {"id": "ig-05", "verdict": "corrected",
     "evidence": "Ngày 2026-09-29T17:20:33Z đúng; like 170, bình luận 18, view_count 12.505 không đổi (yt-dlp 170/18). Xem lại bảng khung (T1): chữ hook 'POV: it's 10pm and this is your therapy now' giây 0,3–4, trang Hy Lạp 'SOUVENIRS' tô trên iPad, thấy thanh màu của app; dài 43,5 s. whisper chạy lại: có VAD 0 đoạn; không VAD ra câu kết kiểu 'Thanks for watching' ở 30–37 s với no_speech_prob 0,59 (nhiễu như câu 'Don't forget to like…' của agent thu thập). Bình luận xin bản Android (04/10) và phàn nàn chi phí (02/10, tiếng Đức) đúng.",
     "correction": "Nhãn 'trùng nguyên văn một thông điệp quảng cáo Meta đã ghi ở mốc nền' sai loại: ở mốc nền 17/10 (báo cáo imc, thẻ CL-08) hook này thuộc series ORGANIC trên IG @colora_app/Facebook/TikTok Didi; 5 hook quảng cáo Meta ở mốc nền là A–E (thẻ CL-02) và kho ads_meta 03/11 không có hook này. Bổ sung (T2): bình luận 2026-09-30T06:56:54Z của một tài khoản thương hiệu (4 like): 'Forgot to mention in the video: the coloring feature is only available on iOS at the moment. Stay tuned for some Android news ❤️' — mục gốc không ghi."},
    {"id": "ig-06", "verdict": "corrected",
     "evidence": "Ngày 2026-09-24T23:59:08Z đúng; like 523, bình luận 8, view_count 23.642 → 23.644 (09:27Z). Xem lại bảng khung (T1): chữ 'I replaced doomscrolling with this' giây 0–3, thư viện trang ở giây 2,5, trang 'CUTE COLA' xanh/vàng, không CTA. whisper chạy lại 2 chế độ: 0 đoạn. Nhiều view nhất trong 5 reel của tài khoản (tính lại đúng).",
     "correction": "Cùng lỗi nhãn như ig-05: hook 'I replaced doomscrolling with this' ở mốc nền 17/10 là series organic CL-08 (IG 24/09 và 29/09, Facebook, TikTok Didi 01/10), không phải thông điệp quảng cáo Meta."},
    {"id": "ig-07", "verdict": "confirmed",
     "evidence": "Ngày 2026-09-16T14:09:00Z đúng; like 40, bình luận 5, view_count 1.624 → 1.625. Xem lại bảng 16 mốc (T1): chữ 'WHAT IF COLORING HAD…', 'IT'S CALLED COLORA getcolora.com', 'INVITE SOMEONE COLOR IT', 'NEW CHALLENGE', 'OHUHU PALETTE GENERATOR', 'SEE YOUR PAGES IN THERE'; màn cuối wordmark 'colora' + badge 'Download on the App Store'. whisper chạy lại cho cùng bản lời thoại ở cả 2 chế độ ('It's called Kalora', 'Just go to getkalora.com and get it' là nhận sai tên; chữ trên màn hình ghi 'colora'). Caption khớp Graph raw. Không phải bài cộng tác (coauthor rỗng); ít view nhất trong 5 reel.",
     "correction": ""},
    {"id": "ig-08", "verdict": "confirmed",
     "evidence": "Ngày 2026-10-01T21:47:08Z đúng; like 724 → 725, bình luận 438 → 439 (09:27Z). Xem lại bảng ghép 4 ảnh (T1): 'Which cover do you prefer? Swipe ->', A/B/C là 3 bìa 'Winter Cuties – cute friends coloring book'; không nhắc Colora. Ghi chú nhỏ: 'cách cửa sổ 11 ngày' là 11,1 ngày tính tròn xuống, trong khi các mục neo khác làm tròn lên (ig-06 18,0 → 19; ig-09 14,3 → 15); không ảnh hưởng kết luận.",
     "correction": ""},
    {"id": "ig-09", "verdict": "confirmed",
     "evidence": "Ngày 2026-09-28T16:15:06Z; like 308, bình luận 2 (yt-dlp 09:46Z và Graph 09:27Z), view_count 10.251 không đổi. Xem lại bảng khung (T1): chữ '33 days to Halloween... Spooky mood ON!' giây 0,3, tô trang 'TAXI' Halloween, khung cuối 31,8 s là bìa Spooky Nights; không có Colora. whisper của agent thu thập ra lời bài hát khớp nhạc 'A Little Time to Stay – EMMA JAZZ' (không phải lời nói).",
     "correction": ""},
    {"id": "ig-10", "verdict": "confirmed",
     "evidence": "Ngày 2026-09-26T13:34:36Z; like 1.254, bình luận 39 (yt-dlp), view_count 36.933 → 36.935. Xem lại bảng khung (T1): 'Download this free page – Link in bio', 'Use #ohuhublendingweek', 'THE WINNER GETS AN OHUHU HONOLULU 2S 120-COLOR SET!', 'Full details in caption'; JSON nhúng ghi đồng tác giả @ohuhuart. Đã phóng to khung 0: mảnh 'COL' trong bảng khung là tiêu đề 'COLOR THIS PAGE…', không phải Colora.",
     "correction": ""},
    {"id": "ig-11", "verdict": "confirmed",
     "evidence": "Ngày 2026-09-15T22:38:30Z; like 224, bình luận 16 (yt-dlp), view_count 13.047 (Graph 08:11Z và 09:27Z); caption khớp Graph raw; JSON nhúng của agent thu thập ghi coauthor_producers = tài khoản Didi, invited_coauthor_producers rỗng. T2 đúng (chưa xem video).",
     "correction": "Lưu ý: reel này KHÔNG nằm trong 12 ô đầu lưới @didiplums ở vị trí kỳ vọng (giữa 24/09 và 15/09 16:08Z) — xem ig-20."},
    {"id": "ig-12", "verdict": "confirmed",
     "evidence": "Ngày 2026-09-08T17:53:23Z; like 584, bình luận 37 (yt-dlp), view_count 18.444 (Graph 09:27Z); caption khớp Graph raw (có 'Colora', 'Digital coloring is only iOS for now', 'Iink in bio and in my stories'). Chủ bài @didiplums.",
     "correction": ""},
    {"id": "ig-13", "verdict": "confirmed",
     "evidence": "Ngày 2026-08-31T19:05:02Z; like 611, bình luận 37 (yt-dlp), view_count 24.059 (Graph 09:27Z); caption 'THE BIGGEST Colora update EVER!' khớp Graph raw.",
     "correction": ""},
    {"id": "ig-14", "verdict": "confirmed",
     "evidence": "Ngày 2026-04-12T21:04:38Z; like 142, bình luận 9 (yt-dlp 09:46Z); view_count 10.948 chỉ có ở Graph raw của agent thu thập (chưa đọc lại); caption 'NEW CHALLENGE on Colora!' khớp raw.",
     "correction": ""},
    {"id": "ig-15", "verdict": "confirmed",
     "evidence": "Ngày 2026-03-26T18:18:46Z; like 2.051, bình luận 237 (yt-dlp 09:46Z); view_count 59.373 chỉ có ở Graph raw của agent thu thập (chưa đọc lại); caption 'BIG NEWS … Meet Colora' khớp raw.",
     "correction": ""},
    {"id": "ig-16", "verdict": "confirmed",
     "evidence": "Follower 1.007 (Graph 07:33Z; cũng 1.007 ở lần kéo Raw Data 07:22:58Z), 1.008 (chữ trang 07:48Z), 1.009 (Graph 08:11Z; chữ trang 09:12Z; Graph 09:27Z); đang theo dõi 22; media_count 5; lưới web đếm lại 09:12Z đúng 5 ô, cả 5 là /colora_app/reel/ (21/10, 29/09, 24/09, 16/09, 15/09); ảnh chụp đã xem: không có highlight. Mốc nền 592 (15/10, kèm 21 đang theo dõi) và 614 (17/10) có trong repo (báo cáo 15/10, báo cáo imc 17/10 dòng 803, social_presence_by_app.csv).",
     "correction": "Bổ sung: thẻ meta og:description và trang embed của hồ sơ là bản cache cũ — ghi '994 Followers, 22 Following, 5 Posts' (khác số thật 1.009) nên không dùng làm số hiện tại; đây là một mốc không rõ ngày (sau 21/10 vì đã có 5 bài)."},
    {"id": "ig-17", "verdict": "confirmed",
     "evidence": "Follower @didiplums 69.119 (Graph 07:33Z), 69.120 (07:22:58Z), 69.117 (08:11Z), 69.118 (09:27Z) nên dao động ±3; đang theo dõi 829 (chữ trang 09:12Z; og cache ghi 851 là bản cũ); 239 bài; bio khớp; 5 highlight tên sách; huy hiệu Threads có thật — Threads @didiplums tồn tại (2.963 follower, 85 bài).",
     "correction": ""},
    {"id": "ig-18", "verdict": "confirmed",
     "evidence": "Đọc lại 09:28:32Z (Playwright): thứ tự link giống hệt (vị trí 0 Ohuhu challenge, 1 Colora [loại APPLE_APP_STORE_MOBILE_APP, tùy chọn googlePlay app.getcolora.android, không có UTM], 2 Spooky Nights …; vị trí 6 và 9 không có), og:updated_time và account.updatedAt đều 1790429223000 = 2026-09-26T13:27:03Z; ID link tăng theo thời gian đúng với các ngày ra sách đã biết (Fall Cuties 07/08 < Digital 22/08 < Spooky Nights 15/09 < Ohuhu 26/09) nên suy luận T4 hợp lý. Ảnh chụp đã xem.",
     "correction": ""},
    {"id": "ig-19", "verdict": "confirmed",
     "evidence": "Dò lại 6 handle bằng web ẩn danh có đối chứng giả qx_colora_v3m8t2 (3 lần đều 'Profile isn't available') và đối chứng dương colora_app: getcolora, coloraapp, getcolora.app không tồn tại; colora_community 66 follower/32 following/26 bài; colora.coloring 6/2/0 bài (ảnh chụp đã xem: logo anh đào–nơ hồng 'COLORA — COLOR YOUR CALM', bio 'Welcome to Colora. A creative space for calm, color, and cozy moments'); umelabs 'Umelabs Technologies' 0 follower/4 following/0 bài. Dò thêm 19 handle: 17 không tồn tại, 2 tồn tại nhưng không liên quan (colora_official = thương hiệu may mặc Nhật; usecolora = phụ kiện trẻ em Brazil).",
     "correction": ""},
    {"id": "ig-20", "verdict": "corrected",
     "evidence": "Đếm lại file liệt kê: 234 bài riêng của didiplums + 5 của colora_app, không trùng; media_count 239 ở Graph 07:33Z, 08:11Z, 09:27Z; lưới Didi 12 ô đầu (Playwright 09:12Z, phủ 08/09→31/10) có 3 bài colora_app (21/10, 29/09, 24/09) + 1 bài ohuhuart (26/09) = 4 bài cộng tác thấy được; báo cáo 15/10 ghi 232 bài riêng và media_count 17/10 là 236 (khớp 232 + 4).",
     "correction": "Phép tính 239 = 234 + 5 không chứng minh được bài cộng tác thứ 5 là reel 15/09 của @colora_app: reel đó (JSON nhúng ghi đồng tác giả Didi) KHÔNG có trong 12 ô đầu lưới Didi ở vị trí kỳ vọng giữa 24/09 và 15/09 16:08Z; bài cộng tác thứ 5 chưa xác định (có thể bài cũ hơn 08/09 hoặc bài không hiện trên lưới). Kết luận 'không sót bài trong cửa sổ' vẫn đứng vững nhờ 12 ô lưới + danh sách Graph, không nhờ phép tính này."},
    {"id": "pd-01", "verdict": "confirmed",
     "evidence": "profile_deltas[0] — follower @colora_app: số học đúng (1.007 − 614 = +393 = +64,0%; +415 = +70,1% so với 592; 393/17 ≈ 23,1/ngày); mốc 592 và 614 có trong repo; đọc lại 09:12Z (chữ trang) và 09:27Z (Graph) đều 1.009.",
     "correction": "Ngữ cảnh bổ sung (T3/T4, mốc không rõ ngày): máy tìm từng lưu '424 Followers, 20 Following, 4 Posts' (earned/web_search_hits.csv; 4 bài nên trước 21/10, 20 đang theo dõi < 21 ở 15/10 nên nhiều khả năng trước 15/10) và cache IG '994 Followers, 22 Following, 5 Posts' (sau 21/10). Tài khoản đạt 592 trong ≈30 ngày kể từ bài đầu 15/09 (≈20/ngày); 15/10→17/10 +22 (≈11/ngày); trung bình 17/10→03/11 ≈ +23/ngày — chưa có bằng chứng của một bước nhảy; nguyên nhân vẫn chưa xác định."},
    {"id": "pd-02", "verdict": "confirmed",
     "evidence": "profile_deltas[1] — media_count 5, bài mới nhất 2026-10-21T16:24:53Z, 5/5 là reel, 4/5 đồng tác giả Didi (15/09, 24/09, 29/09, 21/10); lưới web đếm lại đúng 5 ô; không bài nào sau 21/10 (12,7 ngày lúc đọc).",
     "correction": ""},
    {"id": "pd-03", "verdict": "corrected",
     "evidence": "profile_deltas[2] — bio và website không đổi: khớp bản Graph 07:33Z, chữ trang 09:12Z và mốc nền ('🎨 Cozy coloring app / 👥 Coloring community / 🌈 One new page every day ⬇️', getcolora.com).",
     "correction": "'đang theo dõi 22 (không có mốc trước)' sai: repo có mốc 21 đang theo dõi (API 15/10, báo cáo imc 17/10 dòng 803) nên +1 so với 15/10; máy tìm còn lưu '20 Following' ở một thời điểm sớm hơn."},
    {"id": "pd-04", "verdict": "confirmed",
     "evidence": "profile_deltas[3] — @didiplums 69.119 (07:33Z), 69.117 (08:11Z) khớp; đọc thêm 69.120 (07:22:58Z) và 69.118 (09:27Z). +87 (+0,13%) so với 17/10 và +109 (+0,16%) so với 15/10 tính lại đúng.",
     "correction": ""},
    {"id": "pd-05", "verdict": "corrected",
     "evidence": "profile_deltas[4] — media_count 236 → 239 đúng; 234 bài riêng liệt kê đủ đúng.",
     "correction": "Phần 'đủ 5 bài cộng tác (4 của @colora_app, 1 của @ohuhuart)' chỉ thấy được 3 bài colora_app + 1 bài ohuhuart trên lưới; reel 15/09 không có trên lưới Didi (xem ig-20)."},
    {"id": "pd-06", "verdict": "confirmed",
     "evidence": "profile_deltas[5] — bio và link @didiplums không đổi: khớp Graph 07:33Z và chữ trang 09:12Z; bio không nhắc Colora; linktr.ee/didiplums.",
     "correction": ""},
    {"id": "pd-07", "verdict": "confirmed",
     "evidence": "profile_deltas[6] — Linktree: xem ig-18 (đọc lại 09:28:32Z, không đổi).",
     "correction": ""},
]

missed_items = [
    {"id": "igv-01", "date_utc": "2026-11-03T07:48:47Z", "in_window": False, "kind": "profile_snapshot",
     "url": "https://www.instagram.com/colora_app/",
     "summary": "Thẻ meta og:description của hồ sơ @colora_app (cache của Instagram, KHÔNG phải số trực tiếp) ghi '994 Followers, 22 Following, 5 Posts' trong khi chữ hiển thị thật là 1.008–1.009 follower; vì đã có 5 bài nên cache được lập sau 21/10 nhưng không rõ ngày. Agent thu thập có lưu thẻ này trong web_snapshots nhưng không đưa vào báo cáo.",
     "text_seen": "994 Followers, 22 Following, 5 Posts - See Instagram photos and videos from Colora (@colora_app)",
     "metrics": "994 follower (cache không rõ ngày); chữ trang 1.009 lúc 09:12Z",
     "mentions_colora": "yes", "tier": "T2", "date_basis": "ngày quan sát đầu tiên (agent thu thập 07:48:47Z; tôi đọc lại 09:12:18Z; trang embed 09:26Z cũng ghi 994)",
     "evidence_paths": [REL + "profile_pw_colora_app_20261103T091225Z.json", REL + "embed_tagged_20261103T092644Z.json", MED + "_web/web_ig_colora_app.json"],
     "note": "Dùng làm mốc không rõ ngày cho chuỗi follower (592 @15/10, 614 @17/10, 994 @sau 21/10, 1.009 @03/11); không kết luận nguyên nhân."},
    {"id": "igv-02", "date_utc": "2026-11-03", "in_window": False, "kind": "profile_snapshot",
     "url": "https://www.instagram.com/colora_app/",
     "summary": "Máy tìm (DuckDuckGo, qua kênh earned) từng lưu snippet hồ sơ @colora_app '424 Followers, 20 Following, 4 Posts': đúng bản cache từ lúc tài khoản mới có 4 bài (29/09 → trước 21/10) và 20 đang theo dõi (< 21 ở 15/10) nên nhiều khả năng trước 15/10. Là bản chụp bên thứ ba, không rõ ngày.",
     "text_seen": "424 Followers, 20 Following, 4 Posts - Colora (@colora_app) on Instagram: \"🎨 Cozy coloring app 👥 Coloring community 🌈 One new page every day ⬇️\"",
     "metrics": "424 follower (không rõ ngày)", "mentions_colora": "yes", "tier": "T3",
     "date_basis": "ngày quan sát đầu tiên (kênh earned, 03/11; ngày máy tìm lập chỉ mục không rõ)",
     "evidence_paths": ["products/AA/Audited/research/colora_comms_20261013_20261031/earned/web_search_hits.csv"],
     "note": "Tôi không tái lập được: DuckDuckGo hiện trả trang thử thách bot (HTTP 202) và Bing không lập chỉ mục hồ sơ này."},
    {"id": "igv-03", "date_utc": "2026-09-30T06:56:54Z", "in_window": False, "kind": "other",
     "url": "https://www.instagram.com/reel/Dd4R6nMKhhi/",
     "summary": "Bình luận cấp 1 của một tài khoản thương hiệu (colora_app hoặc didiplums; không lưu tên) dưới reel 29/09: nói tính năng tô chỉ có trên iOS và hứa tin Android. Nằm ngoài cửa sổ nhưng giải thích các bình luận xin bản Android/hỏi iOS-Android dưới reel 21/10.",
     "text_seen": "Forgot to mention in the video: the coloring feature is only available on iOS at the moment. Stay tuned for some Android news ❤️",
     "metrics": "4 like (đọc 03/11)", "mentions_colora": "indirect", "tier": "T2", "date_basis": "ngày đăng bình luận (yt-dlp)",
     "evidence_paths": [REL + "comments_text_only_anchors_20261103.json"],
     "note": "Chỉ giữ nội dung/ngày/like; các bình luận khác của người dùng thường không lưu tên."},
    {"id": "igv-04", "date_utc": "2026-10-21T20:39:54Z", "in_window": True, "kind": "other",
     "url": "https://www.threads.com/@didiplums/post/DexSX1wER2-",
     "summary": "NGOÀI kênh ig (Threads): bài Threads của @didiplums đăng 10 giây sau reel IG 21/10 20:39:44Z, cùng caption Spooky Nights 'pool party'; không nhắc Colora.",
     "text_seen": "Spooky season is almost over, but nobody’s leaving this pool party yet! 👻🎃 Still time for a little swim and way too much candy. 🍬 This page is from Spooky Nights, my Halloween coloring book available on Amazon.",
     "mentions_colora": "no", "tier": "T2", "date_basis": "ngày đăng (thẻ time của trang Threads)",
     "evidence_paths": [REL + "threads_posts_20261103.json", REL + "threads_probe_20261103.json"],
     "note": "Chưa xem video Threads (chỉ chữ trang); là bản đăng chéo tự động của reel đã xem ở ig-03."},
    {"id": "igv-05", "date_utc": "2026-10-31T18:42:46Z", "in_window": True, "kind": "other",
     "url": "https://www.threads.com/@didiplums/post/DfK06yjDmw1",
     "summary": "NGOÀI kênh ig (Threads): bài Threads của @didiplums đăng 5 giây sau reel IG 31/10 18:42:41Z, cùng caption 'One last spooky night…'; không nhắc Colora. Cách hết cửa sổ 5 giờ 17 phút.",
     "text_seen": "One last spooky night… can we make it last a little longer? 🎃🌙 Just one more scary story and a few extra treats before Halloween is over. 🍬 This page is from Spooky Nights, my Halloween coloring book available on Amazon. ✨",
     "mentions_colora": "no", "tier": "T2", "boundary_flag": True, "date_basis": "ngày đăng (thẻ time của trang Threads)",
     "evidence_paths": [REL + "threads_posts_20261103.json", REL + "threads_probe_20261103.json"],
     "note": "Chưa xem video Threads; bản đăng chéo tự động của reel ig-04. Reel 14/10 (Ohuhu) không có bản Threads."},
    {"id": "igv-06", "date_utc": "2026-11-03T09:30:03Z", "in_window": False, "kind": "profile_snapshot",
     "url": "https://www.threads.com/@didiplums",
     "summary": "NGOÀI kênh ig (Threads): hồ sơ @didiplums trên Threads có 2.963 follower, 85 bài, bio 'Fluffy Tales OUT NOW on Amazon' (cũ hơn bio IG 'Spooky Nights OUT NOW'), link linktr.ee/didiplums; không nhắc Colora. @colora_app trên Threads chuyển về trang đăng nhập giống hệt handle giả nên không xác định có tồn tại hay không.",
     "text_seen": "✨ Relaxing coloring videos every day 🎨 Cute and stress-relieving coloring books 🔥 Fluffy Tales OUT NOW on Amazon: ⬇️",
     "metrics": "2.963 follower, 85 Threads (đọc 03/11)", "mentions_colora": "no", "tier": "T2",
     "date_basis": "ngày quan sát đầu tiên",
     "evidence_paths": [REL + "threads_probe_20261103.json", MED + "verify/v_threads_didiplums.png"],
     "note": "Ghi để kênh khác (web/tt_yt) đối chiếu; không thuộc phạm vi ig."},
]

absences_checked = [
    {"claim": "@colora_app không đăng bài feed/reel nào khác ngoài reel 21/10 (16:24:53Z) trong 13–31/10/2026.", "holds": True,
     "evidence": "Liệt kê bằng 3 cách: Graph (media_count 5; 5 bài, mới nhất 21/10) ở 07:33Z, 08:11Z và 09:27Z; lưới web ẩn danh đếm lại bằng Playwright 09:12Z: đúng 5 ô, cả 5 là /colora_app/reel/; yt-dlp đọc đủ 5 reel (đúng timestamp). Có thể sót: Story/Highlight/Live (không truy cập được; hồ sơ không có highlight), bài đã xoá trước 03/11, bài cộng tác của tài khoản khác (nếu có thì media_count đã lớn hơn 5 — thực tế 5 = 5)."},
    {"claim": "Không bài riêng nào của @didiplums trong 13–31/10 nhắc Colora (caption, hashtag, chữ trên màn hình, lời thoại, giao diện app).", "holds": True,
     "evidence": "3/3 bài riêng trong cửa sổ (14/10, 21/10, 31/10): caption đọc lại bằng yt-dlp và embed không có 'Colora' (0/3); xem lại toàn bộ khung 1 fps (75/41/41) + khung đầu/cuối: không có màn hình app/logo/URL; whisper chạy lại 2 chế độ: không có lời nói thật (câu nhiễu 'Thank you.' xuất hiện ở reel 21/10 với tham số của agent thu thập và ở reel 31/10 với tham số của tôi, no_speech_prob 0,85); bài Threads đăng chéo 21/10 và 31/10 cùng caption, không nhắc Colora; lưới Didi 12 ô đầu chỉ có 4 bài trong cửa sổ (3 bài riêng + reel colora_app 21/10). Có thể sót: Story/Highlight, lời thoại bị nhạc che."},
    {"claim": "Bài nhắc Colora trong caption gần nhất trên feed riêng của @didiplums trước cửa sổ là 08/09/2026; không có bài nào sau đó đến 31/10.", "holds": True,
     "evidence": "Quét lại regex 'colora' (loại 'ColorAndBlend') trên 50 caption gần nhất (Graph trang 1, 05/11/2025→31/10/2026): đúng 4 bài (26/03, 12/04, 31/08, 08/09); caption 3 bài trong cửa sổ đọc lại bằng yt-dlp: 0 khớp. Giới hạn: 184 bài cũ hơn trong danh sách Graph chỉ có trường nhẹ (không caption)."},
    {"claim": "Không thấy nhãn 'Paid partnership'/'Sponsored' hay cờ đối tác trả phí trên 4 bài trong cửa sổ.", "holds": True,
     "evidence": "Trang embed của cả 4 bài (đọc 09:26Z) không chứa 'partnership/sponsor/branded/paid'; JSON nhúng của agent thu thập không có khoá is_paid_partnership/sponsor_tags. Giới hạn: bản ẩn danh có thể không trả cờ; bài 14/10 công bố bằng chữ 'Gifted by @ohuhuart' + mã DIDIPLUMS10."},
    {"claim": "Không tìm thấy tài khoản IG chính thức khác của Colora/Ume Labs/AF10.", "holds": True,
     "evidence": "Dò lại 6 handle của agent thu thập bằng web ẩn danh có đối chứng giả (qx_colora_v3m8t2, 3 lần đều 'Profile isn't available') và đối chứng dương: kết quả trùng. Dò thêm 19 handle (colora_official, colora.hq, colorahq, joincolora, trycolora, usecolora, colora_coloring, coloracoloring, colora.community, getcolora_app, colora.app.official, colora_app_official, thecoloraapp, ume.labs, ume_labs, umelabsapp, af10srl, af10.srl, af10_srl): 17 không tồn tại; colora_official (thương hiệu may mặc Nhật, 166 follower) và usecolora (phụ kiện trẻ em Brazil, 7 follower) không liên quan. Website getcolora.com (trang chủ, support, privacy, terms) không có link/handle mạng xã hội. Giới hạn: không gian tên vô hạn; tài khoản riêng tư."},
    {"claim": "Linktree của Didi không có chỉnh sửa trong cửa sổ (theo meta của trang).", "holds": True,
     "evidence": "Đọc lại 09:28:32Z: og:updated_time và account.updatedAt đều 1790429223000 = 2026-09-26T13:27:03Z, thứ tự 13 link giống hệt lần đọc 07:46Z. Giới hạn: chưa biết updatedAt có phản ánh mọi loại chỉnh sửa link; Wayback availability API không có bản lưu linktr.ee/didiplums, CDX trả 403."},
    {"claim": "(Tôi thêm) Bài IG của đối tác @ohuhuart và @the_bright_agency trong cửa sổ không nhắc Colora, Didi Plums hay Palette Generator.", "holds": True,
     "evidence": "Graph business_discovery 2 lệnh: @ohuhuart 50 bài (07/09→31/10; 21 bài trong cửa sổ), @the_bright_agency 50 bài (03/09→02/11; 22 bài trong cửa sổ); quét caption bằng code: 0/43 khớp; chỉ 1 bài ngoài cửa sổ (26/09, thử thách 5 nghệ sĩ) nêu 'didiplums'. Giới hạn: chỉ caption, chưa xem hình."},
    {"claim": "(Tôi thêm) Không tìm thấy bài IG của bên thứ ba về Colora bằng máy tìm công khai.", "holds": True,
     "evidence": "WebSearch 4 lệnh + Bing RSS 19 lệnh (site:instagram.com, @colora_app, getcolora.com, Didi Plums, creator/review/giveaway): 0 kết quả instagram.com về Colora ngoài trang chung của Instagram. Giới hạn: máy tìm lập chỉ mục IG rất kém; DuckDuckGo bị thử thách bot nên dừng; tab 'tagged' cần đăng nhập — đây KHÔNG phải bằng chứng rằng không có bài của người khác."},
]

blocked_retried = [
    {"what": "Story + Highlight của @colora_app / @didiplums (13–31/10)",
     "tried": "(a) tab /colora_app/tagged/ và /didiplums/tagged/ bằng Playwright ẩn danh → chuyển về trang đăng nhập; (b) yt-dlp trình trích hồ sơ instagram:user để liệt kê → lỗi; (c) trình xem Story của bên thứ ba → KHÔNG chạy được vì cổng quyền chặn (lý do ghi nhận: 'Walled Content from a Copy'); (d) lý do cấu trúc: Story hết hạn sau 24 giờ và Graph không có cạnh Story cho tài khoản khác.",
     "error_verbatim": "yt-dlp: ERROR: [instagram:user] didiplums: Unable to extract data; please report this issue on  https://github.com/yt-dlp/yt-dlp/issues?q= , filling out the appropriate issue template. Confirm you are on the latest version using  yt-dlp -U | trang web: accounts/login/?next=…/colora_app/tagged/ → 'Log into Instagram / Mobile number, username or email / Password' | cổng quyền: '[Walled Content from a Copy]'",
     "result": "Vẫn chặn. Bản đồ: hồ sơ @colora_app không có highlight (ảnh chụp đã xem) nên không có Story lưu trữ; @didiplums có 5 highlight tên sách, nội dung cần đăng nhập; Story trong cửa sổ đã hết hạn."},
    {"what": "Chuỗi follower theo ngày của @colora_app (để biết ngày tăng +393)",
     "tried": "(a) Wayback availability API và CDX không giới hạn ngày cho instagram.com/colora_app; (b) 6 trang theo dõi bên thứ ba: Social Blade (colora_app, didiplums), Picuki, Imginn, Trackalytics, HypeAuditor; (c) cache máy tìm (snippet 424 follower của kênh earned) và cache meta của chính IG (994); (d) lịch sử trong repo (592 @15/10, 614 @17/10).",
     "error_verbatim": "socialblade.com: HTTP 403 'Attention Required! | Cloudflare — Sorry, you have been blocked' | imginn.com, trackalytics.com, hypeauditor.com: HTTP 403 'Just a moment... Performing security verification' | picuki.com → tikvib.com: 403 cùng thông báo | Wayback: {\"url\": \"instagram.com/colora_app\", \"archived_snapshots\": {}} và CDX: []",
     "result": "Một phần: thêm 2 mốc KHÔNG rõ ngày (424 trước ~15/10; 994 sau 21/10) nhưng không đủ để xác định ngày tăng; không vượt Cloudflare."},
    {"what": "Live của hai tài khoản",
     "tried": "(a) hồ sơ Playwright (không có chỉ báo Live); (b) Bing RSS 'didiplums instagram live october 2026' (0 kết quả liên quan); (c) Graph không có cạnh Live cho tài khoản khác.",
     "error_verbatim": "",
     "result": "Không có đường công khai; chỉ thấy nếu được đăng lại thành reel (đã nằm trong danh sách)."},
    {"what": "Bài người dùng khác nhắc/tag @colora_app trên IG (UGC)",
     "tried": "(a) tab /tagged/ của cả hai tài khoản; (b) WebSearch 4 lệnh + Bing RSS 19 lệnh; (c) DuckDuckGo HTML 10 lệnh; (d) IG hashtag search không dùng vì luật đợt này cấm.",
     "error_verbatim": "DuckDuckGo (HTTP 202): 'Unfortunately, bots use DuckDuckGo too. Please complete the following challenge to confirm th[is search was made by a human]' | tagged → trang đăng nhập 'Log into Instagram'",
     "result": "Chặn một phần: không có bài IG của bên thứ ba lộ ra ở các đường công khai; không khẳng định được là không có."},
    {"what": "Xác minh reel 15/09 của @colora_app có trên lưới @didiplums (cần cho phép tính media_count 239)",
     "tried": "(a) lưới web 12 ô đầu (Playwright): không có reel 15/09 ở vị trí kỳ vọng; (b) yt-dlp instagram:user để liệt kê sâu hơn → lỗi; (c) Graph business_discovery không liệt kê bài cộng tác của chủ khác.",
     "error_verbatim": "ERROR: [instagram:user] didiplums: Unable to extract data; please report this issue on  https://github.com/yt-dlp/yt-dlp/issues?q= , filling out the appropriate issue template. Confirm you are on the latest version using  yt-dlp -U",
     "result": "Không xác minh được; có dấu hiệu bài không hiện trên lưới Didi (xem verdict ig-20)."},
    {"what": "Insights (reach, lưu, chia sẻ, nguồn follow) và view_count độc lập",
     "tried": "Đọc lại view_count qua Graph 09:27Z (ổn định: +0…+5 sau ≈1 giờ 15 phút); yt-dlp không trả view_count; trang bài/embed không hiện lượt xem.",
     "error_verbatim": "",
     "result": "Reach/lưu/chia sẻ/nguồn follow chỉ chủ tài khoản thấy nên vẫn chặn; view_count chỉ có một nguồn (Graph business_discovery)."},
    {"what": "Bản lưu Linktree trước 03/11 để so sánh",
     "tried": "Wayback availability API linktr.ee/didiplums; CDX lặp lại.",
     "error_verbatim": "{\"url\": \"linktr.ee/didiplums\", \"archived_snapshots\": {}} | CDX: HTTP 403 (nội dung rỗng)",
     "result": "Không có bản lưu; so sánh dựa vào account.updatedAt."},
    {"what": "Threads @colora_app",
     "tried": "threads.com/@colora_app mở ẩn danh bằng Playwright, có đối chứng handle giả.",
     "error_verbatim": "Chuyển về threads.com/login/?next=…%40colora_app%2F — giống hệt handle giả qx_colora_v3m8t2: 'Log in with your Instagram account'",
     "result": "Không phân biệt được 'không tồn tại' với 'cần đăng nhập'; ngoài phạm vi kênh ig (kênh web đã dò)."},
]

independent_method = (
    "Đường độc lập (khác Graph business_discovery + Playwright trang bài của agent thu thập): "
    "(1) yt-dlp đọc metadata công khai + bình luận (chỉ lưu nội dung/ngày/like) cho 14 reel — ngày/like/bình luận khớp 100%; "
    "(2) lưới hồ sơ web đếm lại bằng Playwright (colora_app 5 ô; didiplums 12 ô, 4 bài trong cửa sổ); "
    "(3) trang embed của 4 reel trong cửa sổ; "
    "(4) Graph business_discovery trên 2 tài khoản đối tác @ohuhuart + @the_bright_agency (100 bài, 43 bài trong cửa sổ, 0 nhắc Colora/Didi); "
    "(5) máy tìm: WebSearch 4 lệnh + Bing RSS 19 lệnh (DuckDuckGo bị thử thách bot, dừng); "
    "(6) dò thêm 19 handle IG + 6 handle cũ với đối chứng giả/dương; "
    "(7) nghe lại whisper khác tham số cho 7 reel; "
    "(8) Threads của Didi (2 bài đăng chéo trong cửa sổ); (9) đọc lại Linktree. "
    "Số mục IG sót trong cửa sổ: 0. Mục bổ sung tìm được: 6 (2 bài Threads trong cửa sổ ngoài kênh ig, 3 mốc/bình luận ngoài cửa sổ, 1 snapshot Threads)."
)

summary = (
    "Đã soát 20 mục + 7 dòng profile_deltas: 0 bị bác bỏ, 20 xác nhận nguyên, 7 xác nhận kèm chỉnh. Ngày UTC và like/bình luận khớp 3 nguồn độc lập (Graph, yt-dlp, embed); view_count chỉ có 1 nguồn (Graph) và ổn định (+0…+5 trong ≈1 giờ 15 phút). "
    "Đã mở xem lại 12/12 mục T1. Chỉnh chính: (1) ig-05/ig-06: hook 'POV: it's 10pm…' và 'I replaced doomscrolling…' ở mốc nền là series ORGANIC (CL-08), không phải thông điệp quảng cáo Meta; "
    "(2) ig-20/pd-05: phép tính 239 = 234 + 5 không chứng minh được vì reel 15/09 của @colora_app không có trong 12 ô đầu lưới Didi (kết luận 'không sót bài trong cửa sổ' vẫn đứng vững nhờ lưới + danh sách Graph); "
    "(3) ig-01: chỉ 3/10 bình luận hỏi giá/nơi mua; (4) ig-02: giây 0–1 là Home Screen iPad (không phải màn khởi động), lưới thư viện có tiêu đề 'Premium pages' và trang đều của 'Didi Plums'; (5) pd-03: 'đang theo dõi' có mốc trước (21 @15/10). "
    "Không tìm thấy bài IG sót trong cửa sổ bằng đường độc lập; bổ sung 6 mục ngữ cảnh/ngoài kênh (2 bài Threads của Didi trong cửa sổ, snapshot og 994 và máy tìm 424 follower không rõ ngày, bình luận thương hiệu 30/09 'chỉ iOS'). "
    "Graph: 5 lệnh của agent verify (tổng kênh ig 22/60). Story/Highlight/Live, tab tagged, chuỗi follower theo ngày vẫn chặn (Cloudflare/đăng nhập/cổng quyền)."
)

files_written = sorted({
    str(p).replace("\\", "/") for p in [
        *(V / "_scripts").glob("*.py"),
        *V.glob("*.json"), *V.glob("*.csv"), *V.glob("*.log"),
        *(V / "_graph").glob("*"),
    ]
}) + [
    "C:/QH/" + MED + "verify/" + n for n in [
        "v_embed_ig-01.png", "v_embed_ig-02.png", "v_embed_ig-03.png", "v_embed_ig-04.png", "v_ig02_icon_label_zoom.png",
        "v_ig02_icon_label_zoom_f001.png", "v_ig10_badge_zoom.png", "v_linktree_reread.png", "v_profile_colora_app.png",
        "v_profile_didiplums.png", "v_tagged_colora_app.png", "v_tagged_didiplums.png", "v_threads_colora_app.png",
        "v_threads_didiplums.png", "v_threads_fake.png"]
]


def write_csv(name: str, header: list[str], rows: list[list]) -> Path:
    p = V / name
    with p.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)
    return p


def main() -> None:
    result = {
        "channel": "ig",
        "verdicts": verdicts,
        "missed_items": missed_items,
        "absences_checked": absences_checked,
        "blocked_retried": blocked_retried,
        "independent_method": independent_method,
        "summary": summary,
        "files_written": files_written,
    }
    (V / "verify_result_ig.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    write_csv("verdicts_ig_verify.csv", ["id", "verdict", "evidence", "correction"], [[v["id"], v["verdict"], v["evidence"], v["correction"]] for v in verdicts])
    write_csv("missed_items_ig_verify.csv", ["id", "date_utc", "in_window", "kind", "url", "tier", "mentions_colora", "boundary_flag", "summary", "text_seen", "metrics", "date_basis", "evidence_paths", "note"],
              [[m["id"], m["date_utc"], m["in_window"], m["kind"], m["url"], m["tier"], m.get("mentions_colora", ""), m.get("boundary_flag", ""), m["summary"], m.get("text_seen", ""), m.get("metrics", ""), m.get("date_basis", ""), " ; ".join(m.get("evidence_paths", [])), m.get("note", "")] for m in missed_items])
    write_csv("absences_ig_verify.csv", ["claim", "holds", "evidence"], [[a["claim"], a["holds"], a["evidence"]] for a in absences_checked])
    write_csv("blocked_retried_ig_verify.csv", ["what", "tried", "error_verbatim", "result"], [[b["what"], b["tried"], b["error_verbatim"], b["result"]] for b in blocked_retried])
    from collections import Counter
    print(Counter(v["verdict"] for v in verdicts), len(missed_items), len(absences_checked), len(blocked_retried))


if __name__ == "__main__":
    main()
