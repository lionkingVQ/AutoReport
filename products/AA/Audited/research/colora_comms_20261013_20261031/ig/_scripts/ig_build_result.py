#!/usr/bin/env python3
"""Ghép result.json (đúng cấu trúc trả về cho StructuredOutput) từ _items_preview.json + phần mô tả viết tay."""
from __future__ import annotations

import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent
IG = HERE.parent
AU = "products/AA/Audited/research/colora_comms_20261013_20261031/ig"
SP = "products/AA/scratchpad/colora-comms-20261103/media/ig"

items = json.loads((IG / "_items_preview.json").read_text(encoding="utf-8"))["items"]
keep_keys = ["id", "date_utc", "in_window", "kind", "url", "summary", "tier", "boundary_flag", "cta_offer", "date_basis", "evidence_paths",
             "mentions_colora", "metrics", "note", "text_seen"]
items = [{k: it[k] for k in keep_keys if k in it} for it in items]


def key_evidence(paths):
    """result.json giữ các file bằng chứng chính; items.csv giữ danh sách đầy đủ."""
    keys = ("_web/web_ig", ".mp4", "manifest.json", "dense_1fps", "first_last", "post_facts", "carousel_montage", "graph_media_listing")
    out = [p for p in paths if any(k in p for k in keys) and "_web/web_ig" not in p]
    if not any("dense_1fps" in p for p in out):
        out += [p for p in paths if p.endswith("sheet_1.jpg")]
    return out


for it in items:
    it["evidence_paths"] = key_evidence(it.get("evidence_paths", []))

result = {
    "channel": "ig",
    "scopes_checked": [
        "Instagram @colora_app (tài khoản của app): Graph business_discovery (hồ sơ, 5/5 bài, like/bình luận/view_count) + trang hồ sơ công khai + 5 trang bài + khung hình/OCR/lời thoại của 4 reel",
        "Instagram @didiplums (tài khoản người sáng lập): Graph business_discovery (hồ sơ; 234/234 bài riêng liệt kê qua 5 trang; 50 bài gần nhất kèm caption/like/bình luận/view_count) + trang hồ sơ + 12 ô lưới đầu + 6 trang bài + khung hình/OCR/lời thoại của 5 reel + 4 ảnh carousel",
        "Bài cộng tác: header + JSON nhúng của 5 bài @colora_app (đồng tác giả @didiplums) và 1 bài @ohuhuart 26/09 (chỉ để đối chiếu media_count)",
        "linktr.ee/didiplums (Playwright, đọc 03/11 07:46Z; danh sách link + ID + og:updated_time)",
        "Dò handle IG khác qua Graph (meta_organic_voice.py compet --probe) và trang web ẩn danh: getcolora, coloraapp, colora_community, colora.coloring, umelabs, getcolora.app (+ đối chiếu lại colora.app, colora.art, colora.official) kèm đối chứng giả zq_colora_x7k4w9 và đối chứng dương colora_app",
        "Story/Highlight của hai tài khoản: thử trang /stories/<tên>/ ẩn danh và yt-dlp (cần đăng nhập)",
        "Wayback CDX cho instagram.com/colora_app và linktr.ee/didiplums (01/08–03/11/2026)",
    ],
    "coverage": {
        "method": ("Graph business_discovery v25.0 (17/60 lệnh): hồ sơ + like/bình luận/view_count của @colora_app (5/5 bài) và phân trang đủ 234 bài riêng của @didiplums, đối chiếu media_count; "
                   "tải 8 reel bằng yt-dlp công khai → khung hình 1 fps + OCR + whisper (meta_ads_creative_extract.py) → bảng khung hình có mốc giây và bảng 1 fps đã mở xem; carousel qua social_extract.py; "
                   "trang hồ sơ/trang bài/Linktree/dò handle bằng Playwright Chromium mặc định (không đăng nhập, không đổi User-Agent); cờ cộng tác/nhạc/thẻ vị trí đọc từ JSON nhúng trang bài; Wayback CDX."),
        "listing_complete": True,
        "latest_item_date_seen": "2026-10-31T18:42:41Z",
        "items_total_seen": 239,
        "items_in_window": 4,
        "limits": ("Đầy đủ cho feed/reel/carousel (234 + 5 bài riêng; 5 bài cộng tác chủ khác nhận diện qua header, không nằm trong danh sách Graph). KHÔNG gồm Story/Highlight/Live (cần đăng nhập). "
                   "Số like/bình luận/lượt xem là số tại 03/11 ~08:12Z, không phải số trong cửa sổ; tuổi bài 2,6–19,5 ngày nên so với trung vị của bài lâu năm bị lệch thấp; view_count của bài cộng tác là số gộp hai tài khoản. "
                   "whisper 'small' có thể nhận sai tên riêng/nhạc nền; OCR kém với chữ cách điệu — nhận định 'không thấy' dựa chủ yếu vào việc mở xem khung hình."),
    },
    "items": items,
    "absences": [
        {"claim": "@colora_app không đăng bài feed/reel nào khác ngoài reel 21/10 (16:24:53Z) trong 13–31/10/2026.",
         "proof": ("Graph business_discovery liệt kê 5/5 bài (media_count = 5), bài mới nhất 2026-10-21T16:24:53Z, bài kế trước 2026-09-29T17:20:33Z; lưới công khai ẩn danh hiện đúng 5 ô (ảnh chụp 03/11 07:48Z, đã xem). "
                   "Có thể bỏ sót: Story/Highlight/Live (không truy cập được), bài đã xoá trước 03/11, bài chủ khác mà @colora_app là đồng tác giả (nếu có sẽ làm media_count lớn hơn số bài liệt kê — thực tế 5 = 5).")},
        {"claim": "Không bài riêng nào của @didiplums trong 13–31/10 nhắc Colora (caption, hashtag, chữ trên màn hình, lời thoại, giao diện app).",
         "proof": ("3/3 bài riêng trong cửa sổ (14/10, 21/10, 31/10): caption không có từ 'Colora' (0/3); đã xem toàn bộ khung 1 fps (75/41/41 khung, bảng thu nhỏ) + bảng mốc 3–4 giây: không thấy màn hình ứng dụng hay logo Colora; "
                   "OCR 1 fps không khớp 'colora/getcolora/app store/download/.com'; whisper 0 đoạn (14/10, 31/10) và 'Thank you.' (21/10, nghi nhiễu). Danh sách bài riêng lấy từ Graph (234 bài, mới nhất 31/10). "
                   "Có thể bỏ sót: Story (caption 08/09 của Didi ghi 'Iink in bio and in my stories'), Highlight, lời thoại bị whisper nhận sai, chữ cách điệu OCR không đọc được.")},
        {"claim": "Bài nhắc Colora trong caption gần nhất trên feed riêng của @didiplums trước cửa sổ là 08/09/2026; không có bài nào sau đó đến 31/10.",
         "proof": ("Quét caption 50 bài gần nhất (2025-11-05 → 2026-10-31; Graph trang 1; regex từ 'Colora' có loại nhầm 'ColorAndBlend'): 4 bài khớp — 26/03, 12/04, 31/08, 08/09. "
                   "Giới hạn: chỉ 50 bài gần nhất có caption trong dữ liệu; caption không phản ánh nội dung video; bài chủ khác đồng tác giả (colora_app) không nằm trong số này.")},
        {"claim": "Không thấy nhãn 'Paid partnership'/'Sponsored' hay cờ đối tác trả phí trên 4 bài trong cửa sổ.",
         "proof": ("JSON nhúng trang bài (bản ẩn danh 03/11) không có khoá is_paid_partnership / sponsor_tags / paid_partnership_info ở cả 4 bài; header bài chỉ ghi chủ bài, đồng tác giả, nhạc. "
                   "Giới hạn: bản xem ẩn danh có thể không trả cờ này. Caption 14/10 có 'Gifted by @ohuhuart' + mã DIDIPLUMS10 (công bố bằng chữ, không phải nhãn nền tảng).")},
        {"claim": "Không tìm thấy tài khoản IG chính thức khác của Colora/Ume Labs/AF10 (getcolora, coloraapp, getcolora.app không tồn tại; colora_community, colora.coloring, umelabs tồn tại nhưng không có bằng chứng liên hệ).",
         "proof": ("Web ẩn danh (Playwright): getcolora, coloraapp, getcolora.app trả 'Profile isn't available • Instagram' giống đối chứng giả zq_colora_x7k4w9; đối chứng dương colora_app trả hồ sơ đủ. "
                   "Graph trả '110/2207013: Invalid user id' cho cả 7 handle gồm handle giả (không phân biệt được). colora_community = cộng đồng khác (66 follower/26 bài; nội dung sự kiện/cộng đồng địa phương, chữ trên ảnh lưới có vẻ là tiếng Indonesia); colora.coloring = 6 follower/0 bài, logo/bio khác nhận diện đã biết; "
                   "umelabs = 'Umelabs Technologies' 0 follower, website không phân giải. Giới hạn: không dò hết không gian tên; tài khoản riêng tư không lộ liên hệ; bio @colora_app/Linktree không dẫn tới IG nào khác.")},
        {"claim": "Không thấy thay đổi bio/website của @colora_app và @didiplums so với mốc 17/10.",
         "proof": ("Bio/website đọc 03/11 (Graph + trang web) khớp văn bản đã lưu ở 17/10 (social_presence_by_app.csv). Giới hạn: không có bản lưu trung gian (Wayback CDX instagram.com/colora_app 01/08–03/11: 0 bản ghi) nên đổi rồi hoàn tác trong cửa sổ không loại trừ được; "
                   "mốc 17/10 của bio @didiplums bị cắt ngắn trong CSV ('Spooky Nights OUT NOW', '20+ Free Color...').")},
        {"claim": "Linktree của Didi không có chỉnh sửa trong cửa sổ (theo meta của trang).",
         "proof": ("og:updated_time của trang = 2026-09-26T13:27:03Z (đọc 03/11 07:46Z), trước 13/10; link mới nhất theo ID là 'Didi Plums x Ohuhu Coloring Page – #OhuhuColorAndBlend Challenge' (ID 600524613). "
                   "Giới hạn: og:updated_time chưa chắc phản ánh mọi loại chỉnh sửa (đổi thứ tự/xoá link); không có bản lưu trước để so (Wayback CDX linktr.ee: HTTP 403).")},
    ],
    "blocked": [
        {"what": "Story của @colora_app và @didiplums trong 13–31/10",
         "tried": "(1) trang /stories/<tên>/ ẩn danh bằng Playwright; (2) yt-dlp trên /stories/colora_app/; (3) Graph business_discovery: 0/239 bài có media_product_type STORY (187 REELS, 52 FEED)",
         "status": "blocked",
         "error_verbatim": "yt-dlp: ERROR: [instagram:story] You need to log in to access this content. Use --cookies-from-browser or --cookies for the authentication. | trang web: \"See this story before it disappears / Check out the latest photos and videos from colora_app. / Sign Up / Log in\"",
         "why": "Story cần đăng nhập; luật đợt này cấm đăng nhập/cookie; Graph business_discovery không có edge story. Caption 08/09 của Didi có 'link in bio and in my stories' (T2) nên Story có thể chứa nội dung Colora — không kiểm được."},
        {"what": "Nội dung Highlight (@didiplums có 5 highlight tên sách; @colora_app không hiện highlight)",
         "tried": "(1) trang hồ sơ ẩn danh — chỉ thấy tên và ảnh bìa highlight; (2) Graph business_discovery — không có trường highlight",
         "status": "partial",
         "error_verbatim": "(không có thông báo lỗi; mở nội dung highlight dẫn tới màn đăng nhập)",
         "why": "Chỉ đọc được tên highlight (Family Moments, FluffyChristmas, Cozy Hygge, Spooky Times, Fluffy Times); nội dung cần đăng nhập."},
        {"what": "Live của hai tài khoản",
         "tried": "Chưa thử đường nào riêng: Graph business_discovery không có loại Live; trang hồ sơ không có tab Live",
         "status": "not_tried",
         "error_verbatim": "",
         "why": "Không có endpoint công khai; Live đã kết thúc chỉ còn nếu được đăng lại thành reel/bài (nằm trong danh sách đã liệt kê)."},
        {"what": "Chuỗi follower theo ngày của @colora_app giữa 17/10 và 03/11 (để biết ngày tăng +393)",
         "tried": "(1) Wayback CDX instagram.com/colora_app 20260801–20261103; (2) Wayback CDX linktr.ee/didiplums; (3) Graph business_discovery chỉ trả số hiện tại; (4) tìm trong repo: chỉ có mốc 592 (15/10) và 614 (17/10)",
         "status": "blocked",
         "error_verbatim": "CDX instagram.com/colora_app: HTTP 200, nội dung [] (0 bản ghi) | CDX linktr.ee/didiplums: HTTP 403 (nội dung rỗng)",
         "why": "Không có chuỗi công khai theo ngày. Tracker bên thứ ba chưa thử vì thường chặn bot (Cloudflare) và luật không cho vượt chặn."},
        {"what": "Reach/impressions/lưu/chia sẻ/nguồn follow của từng bài (Insights)",
         "tried": "(1) Graph business_discovery: chỉ có like_count, comments_count, view_count (đã thử trường view_count — có); (2) trang bài ẩn danh/JSON nhúng — không có số này",
         "status": "blocked",
         "error_verbatim": "",
         "why": "Insights chỉ chủ tài khoản thấy; không có đường công khai. Hệ quả: không tách được phần tiếp cận của bài cộng tác theo từng tài khoản."},
        {"what": "Xác minh bài 15/09 của @colora_app có nằm trên lưới @didiplums (cần cho đối chiếu media_count 239)",
         "tried": "(1) lưới ẩn danh — chỉ 12 ô đầu; (2) Graph liệt kê 234 bài chủ sở hữu; (3) JSON nhúng trang bài 15/09: coauthor_producers = didiplums",
         "status": "partial",
         "error_verbatim": "\"Show more posts from didiplums\" → hộp thoại \"See photos, videos and more from didiplums. Sign up and never miss a post from didiplums.\" (login wall)",
         "why": "Phép tính 236 = 232 + 4 (17/10) và 239 = 234 + 5 (03/11) chỉ khớp khi tính bài 15/09; chưa nhìn thấy trực tiếp vì cuộn lưới cần đăng nhập."},
        {"what": "Bình luận ẩn/trả lời của reel 21/10 (8 bình luận theo số đếm, hiển thị 5)",
         "tried": "(1) yt-dlp lấy bình luận (5); (2) trang bài ẩn danh (5)",
         "status": "partial",
         "error_verbatim": "",
         "why": "Bình luận trả lời hoặc bị ẩn không hiện ở bản ẩn danh."},
        {"what": "Bài của người khác nhắc/tag @colora_app trên IG (nội dung người dùng tạo)",
         "tried": "Chưa thử: IG hashtag search bị luật đợt này cấm; tab 'được gắn thẻ' cần đăng nhập",
         "status": "not_tried",
         "error_verbatim": "",
         "why": "Luật hạn mức Meta (không dùng hashtag search) và luật không đăng nhập."},
        {"what": "Xác minh handle IG khác bằng Graph business_discovery",
         "tried": "business_discovery cho 6 handle ứng viên + 1 handle giả; sau đó chuyển sang trang web ẩn danh (hoạt động)",
         "status": "partial",
         "error_verbatim": "110/2207013: Invalid user id (cả 7 handle, gồm handle giả zq_colora_x7k4w9)",
         "why": "Graph chỉ đọc được tài khoản Business/Creator; lỗi giống nhau cho tài khoản cá nhân, riêng tư hoặc không tồn tại → không phân biệt được; đã bù bằng trang web ẩn danh có đối chứng giả/dương."},
    ],
    "headline": [
        "Trong 13–31/10/2026 (UTC) chỉ liệt kê được 4 bài feed/reel IG thuộc hệ Colora (Story/Highlight/Live không truy cập được): 1 reel của @colora_app (21/10 16:24Z, đồng tác giả @didiplums) và 3 reel riêng của @didiplums (14/10, 21/10, 31/10); cả 3 reel riêng của Didi không nhắc Colora ở caption, chữ trên màn hình hay giao diện (T1: đã xem toàn bộ 75/41/41 khung 1 fps; T2: caption).",
        "Reel Colora 21/10 (25 giây, hook \"POV: you finally found a coloring app that doesn’t stress you out\"): tô trang mùa thu trên máy tính bảng với giao diện app (biểu tượng/chữ 'colora', thư viện trang, bảng màu, bánh xe màu), không lời thoại, không CTA/link/badge cửa hàng (T1); 245 like, 8 bình luận, 12.763 lượt xem ở 03/11 (tuổi 12,7 ngày), xếp thứ 3/5 trong 5 reel của tài khoản (trung vị 12.763 chính là reel này; n=5) (T2); 3/5 bình luận hiển thị hỏi tên app hoặc iOS/Android (T2).",
        "Nhịp @colora_app: 4 reel trong 15 ngày 15–29/09 rồi 1 reel trong 19 ngày của cửa sổ (cách 22 ngày giữa 29/09 và 21/10); 4/5 reel của tài khoản là bài cộng tác với @didiplums và đạt 12.505–23.642 lượt xem, còn reel không cộng tác duy nhất (16/09) chỉ 1.624 (T2; n nhỏ, tương quan chứ chưa phải nhân quả).",
        "Follower @colora_app: 614 (17/10) → 1.007 (03/11 07:33Z), +393 (+64,0%), trong khi @didiplums chỉ +87 (+0,13%; 69.032 → 69.119) cùng kỳ (T2); không có mốc trung gian (Wayback 0 bản lưu) nên chưa xác định ngày tăng hay nguyên nhân — giả thuyết cạnh tranh và dữ liệu cần để phân biệt ghi ở profile_deltas và notes.md.",
        "Didi Plums: 14/10 reel mở hộp Ohuhu Advent Calendar 2026 (75 giây, 'Gifted by @ohuhuart', mã DIDIPLUMS10; 364 like, 13.650 lượt xem) và 21/10, 31/10 hai reel tô sách Spooky Nights kèm CTA 'available on Amazon' (290 và 157 like; 10.833 và 5.699 lượt xem); bài nhắc Colora trong caption gần nhất trên feed riêng của Didi là 08/09/2026 (T1/T2).",
        "media_count @didiplums 236 (17/10) → 239 (03/11) khớp phép tính: 234 bài riêng liệt kê đủ + 5 bài cộng tác của tài khoản khác (4 của @colora_app, 1 của @ohuhuart); Linktree của Didi vẫn để link Colora (App Store + Google Play) ở vị trí #2 ngày 03/11, og:updated_time 26/09 (T2/T1).",
    ],
    "profile_deltas": [
        {"what": "IG @colora_app — followers_count",
         "baseline": "592 (15/10) · 614 (17/10) — Graph business_discovery, ghi ở báo cáo nền / social_presence_by_app.csv",
         "now": ("1.007 (03/11 07:33Z, Graph) · 1.008 (07:48Z, trang web) · 1.009 (08:11Z, Graph): +393 (+64,0%) so với 17/10, +415 (+70,1%) so với 15/10, bình quân ≈ +23/ngày trong 17 ngày. Nguyên nhân CHƯA xác định. "
                 "Giả thuyết cạnh tranh (T4) và dữ liệu cần: (a) tiếp cận chéo từ reel cộng tác 21/10 và các reel cộng tác trước — cần chuỗi follower theo ngày quanh 21/10 + Insights 'follow theo nguồn' của chủ tài khoản; "
                 "(b) phân phối trả phí qua Meta Ads (≥18/09, ≥19 ID) — cần Ad Library: nền tảng Instagram, ngày chạy từng thẻ, có dùng bài IG làm creative không (kênh ads_meta); "
                 "(c) link từ app/newsletter/Linktree/TikTok của Didi — cần ảnh màn hình trong app và các số newsletter 13–31/10 (kênh khác); (d) tăng ảo/bot — không kiểm được công khai."),
         "source": "Graph business_discovery (IG getreadyfor_jlpt đứng tên truy vấn) + trang hồ sơ công khai Playwright",
         "tier": "T2"},
        {"what": "IG @colora_app — media_count và bài mới nhất",
         "baseline": "4 bài (17/10); bài mới nhất 29/09",
         "now": "5 bài (03/11), bài mới nhất 2026-10-21T16:24:53Z; 5/5 là reel; 4/5 có đồng tác giả @didiplums; không có bài nào sau 21/10 đến 03/11 (13 ngày)",
         "source": "Graph business_discovery + lưới công khai (5 ô)", "tier": "T2"},
        {"what": "IG @colora_app — bio + website",
         "baseline": "'🎨 Cozy coloring app / 👥 Coloring community / 🌈 One new page every day ⬇️'; getcolora.com (17/10)",
         "now": "không đổi (03/11); đang theo dõi 22 tài khoản (không có mốc trước)",
         "source": "Graph business_discovery + trang hồ sơ", "tier": "T2"},
        {"what": "IG @didiplums — followers_count",
         "baseline": "69.010 (15/10) · 69.032 (17/10)",
         "now": "69.119 (07:33Z) · 69.117 (08:11Z): +87 (+0,13%) so với 17/10, +109 (+0,16%) so với 15/10",
         "source": "Graph business_discovery", "tier": "T2"},
        {"what": "IG @didiplums — media_count",
         "baseline": "236 (17/10)",
         "now": "239 (03/11): +3 = 2 bài riêng (21/10, 31/10) + 1 bài cộng tác (@colora_app 21/10); 239 = 234 bài riêng liệt kê đủ + 5 bài cộng tác thuộc tài khoản khác (4 của @colora_app, 1 của @ohuhuart); cũng khớp 236 = 232 + 4 ở 17/10",
         "source": "Graph business_discovery (5 trang) + header/JSON nhúng trang bài", "tier": "T2"},
        {"what": "IG @didiplums — bio + link",
         "baseline": "bio có 'Spooky Nights OUT NOW', '20+ Free Color...'; đại diện The Bright Agency; linktr.ee/didiplums (17/10, bản cắt ngắn)",
         "now": "không đổi: 'Represented by @the_bright_agency / Stress-relieving coloring books / Spooky Nights OUT NOW! ⬇️ / 20+ Free Coloring Pages 👇 Download below'; không nhắc Colora; có huy hiệu Threads",
         "source": "Graph business_discovery + trang hồ sơ", "tier": "T2"},
        {"what": "Linktree @didiplums — link Colora",
         "baseline": "không có bản chụp trước 03/11 (Wayback CDX linktr.ee: HTTP 403)",
         "now": ("Link #2 'Colora: Cozy Coloring + Community App' (App Store id6755427681 + Google Play app.getcolora.android) sau link #1 'Didi Plums x Ohuhu Coloring Page – #OhuhuColorAndBlend Challenge' (utm_campaign=ohuhu, kỳ nhận bài kết thúc 10/10 nhưng link vẫn còn); "
                 "og:updated_time 2026-09-26T13:27:03Z; ID link tăng dần: Ohuhu 600524613, Spooky Nights 597486127, Colora 552461316"),
         "source": "linktr.ee/didiplums (Playwright, đọc 03/11 07:46Z; ảnh chụp đã xem)", "tier": "T1"},
    ],
    "files_written": [
        f"{AU}/items.csv", f"{AU}/result.json", f"{AU}/notes.md", f"{AU}/graph_call_log.csv", f"{AU}/graph_media_listing_20261103.csv",
        f"{AU}/metrics_20261103.csv", f"{AU}/post_facts_20261103.json", f"{AU}/web_snapshots_20261103.json", f"{AU}/linktree_didiplums_20261103.txt",
        f"{AU}/_probe/competitor_profiles_20261103.csv", f"{AU}/_probe/competitor_manifest_20261103.json",
        f"{AU}/_scripts/ig_graph_pull.py", f"{AU}/_scripts/ig_fetch_posts.py", f"{AU}/_scripts/ig_run_extract.py", f"{AU}/_scripts/ig_contact_sheet.py",
        f"{AU}/_scripts/ig_web_snapshot.py", f"{AU}/_scripts/ig_linktree_data.py", f"{AU}/_scripts/ig_post_html.py", f"{AU}/_scripts/ig_parse_post_json.py",
        f"{AU}/_scripts/ig_scrub.py", f"{AU}/_scripts/ig_build_outputs.py", f"{AU}/_scripts/ig_build_result.py",
        f"{SP}/ (9 mp4, manifest.json khung hình 1 fps + OCR + lời thoại, bảng khung hình, bảng 1 fps, JSON Graph thô, bản chụp web đã làm sạch — ngoài git)",
    ],
}

(IG / "result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
(IG / "_items_preview.json").unlink(missing_ok=True)
print("result.json:", len(items), "items;", len(result["absences"]), "absences;", len(result["blocked"]), "blocked;", len(result["headline"]), "headline")
