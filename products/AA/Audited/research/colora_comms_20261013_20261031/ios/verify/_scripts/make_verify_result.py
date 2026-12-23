"""Dựng verify_result.json + verify_verdicts.csv + verify_index.json từ kết quả kiểm chứng (cùng nội dung với bản trả về cho điều phối).
usage: python -I -X utf8 make_verify_result.py
"""
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib as V  # noqa: E402

VP = "products/AA/Audited/research/colora_comms_20261013_20261031/ios/verify/"
MP = "products/AA/scratchpad/colora-comms-20261103/media/ios_verify/"
COLLECT = "products/AA/Audited/research/colora_comms_20261013_20261031/ios/"


def badges_text():
    p = V.VERIFY / "v06c_chart_badges_20261103.csv"
    if not p.exists():
        return [], ""
    rows = list(csv.DictReader(p.open(encoding="utf-8-sig")))
    txt = "; ".join(f"{r['cc'].upper()} #{r['position']} ({r['chart'] or 'chart?'} {r['caption']})" for r in rows)
    return rows, txt


def build():
    brows, btxt = badges_text()
    verdicts = [
        {"id": "ios-01", "verdict": "confirmed",
         "evidence": "Tải lại trang CA 03/11 09:22Z: id 14668298647, 2026-10-15T05:43:14.000Z, 1 sao, 'its trash' / 'i hate it', không có phản hồi nhà phát triển. RSS XML CA: 2026-10-14T22:43:14-07:00 (= 15/10 05:43:14Z), version 1.0.27. Endpoint iTunes cũ (CA totalNumberOfReviews=2): isEdited=false nên ngày là ngày đăng gốc. Cách đầu cửa sổ 2,2 ngày, không sát biên. Nhãn T2 đúng."},
        {"id": "ios-02", "verdict": "confirmed",
         "evidence": "Trang ES: id 14674780809, 2026-10-16T20:17:01.000Z, 1 sao, 'Decepción', không có phản hồi; RSS: 2026-10-16T13:17:01-07:00 (= 20:17:01Z), version 1.0.27; isEdited=false. Nội dung nguyên văn khớp. Lời người dùng 'en Androide no existe' vẫn chưa đối chiếu (thuộc kênh Android)."},
        {"id": "ios-03", "verdict": "confirmed",
         "evidence": "Lookup 115/115 cửa hàng có app đều trả version 1.0.27 và currentVersionReleaseDate 2026-10-09T15:21:12Z; trang US 'Fri Oct 09 2026 15:21:12 GMT'; endpoint iTunes cũ pageData.versionHistory[0] = 1.0.27 2026-10-09T15:21:12Z; AppGoblin (T3) store_last_updated 2026-10-09 (crawl 2026-10-30). Cách đầu cửa sổ 3,35 ngày, ngoài cửa sổ."},
        {"id": "ios-04", "verdict": "confirmed",
         "evidence": "versionHistory trong trang US và endpoint cũ: 1.0.26 = 2026-10-03T19:12:08Z, ghi chú 'New: Thin start!...'. Cách đầu cửa sổ 9,2 ngày."},
        {"id": "ios-05", "verdict": "confirmed",
         "evidence": "versionHistory: 1.0.25 = 2026-10-02T23:50:28Z, 'New: draw over the lines!...'. Cách đầu cửa sổ 10,0 ngày."},
        {"id": "ios-06", "verdict": "confirmed",
         "evidence": "Phản hồi id 67131051, modified 2026-10-10T22:47:39Z, cho đánh giá 14643023027 (2 sao, 08/10 18:35:20Z): khớp cả trang web và endpoint iTunes cũ; trích 'our ads never promised a free page every day, and we never advertised on Google' đúng nguyên văn. Cách đầu cửa sổ 2,05 ngày."},
        {"id": "ios-07", "verdict": "confirmed",
         "evidence": "Phản hồi id 66623520, modified 2026-09-24T21:50:53Z cho đánh giá 14595339093 (3 sao; isEdited=true, ngày hiển thị 26/09 12:04:04Z là lần sửa sau phản hồi). Khớp trang web và endpoint cũ."},
        {"id": "ios-08", "verdict": "confirmed",
         "evidence": "GB đánh giá 14581303466 (2 sao, 2026-09-22T19:51:52Z) và phản hồi 2026-09-24T21:51:16Z: khớp trang GB và endpoint cũ."},
        {"id": "ios-09", "verdict": "confirmed",
         "evidence": "US 14643023027: 2 sao, 2026-10-08T18:35:20Z, RSS version 1.0.26, voteCount=1; phản hồi 10/10 22:47:39Z (ios-06)."},
        {"id": "ios-10", "verdict": "confirmed",
         "evidence": "US 14637097802: 5 sao, RSS 2026-10-06T23:22:20-07:00 (= 2026-10-07T06:22:20Z), version 1.0.26; endpoint cũ không có phản hồi."},
        {"id": "ios-11", "verdict": "corrected",
         "correction": "Đánh giá có phản hồi công khai của nhà phát triển: id 67129209, 2026-10-10T22:23:20Z, nguyên văn 'Bug fixed in the latest version :)' (đọc qua endpoint iTunes cũ userReviewsRow; trang web không nhúng). Ghi chú 'thứ tự thời gian khớp nhưng KHÔNG chứng minh nhân quả (T4)' cần bổ sung: chính nhà phát triển nói lỗi đã sửa ở bản mới nhất (1.0.27 ra 09/10) — lời tự khai của hãng (T2), không phải kiểm chứng kỹ thuật độc lập. Ngày/sao/phiên bản đánh giá đúng (2026-10-06T00:08:18Z, 4 sao, 1.0.26).",
         "evidence": "V13 legacy reviews: userReviewId 14632455155 có developerResponse modified 2026-10-10T22:23:20Z; RSS version 1.0.26."},
        {"id": "ios-12", "verdict": "confirmed",
         "evidence": "Mở lại ảnh page_top_us_20261103.png: 'Colora: Adult Coloring Book' / 'Cozy Pages, Real Marker Feel' / 'Free · In-App Purchases' / '259 RATINGS 4.8' / 'AGE RATING 13+' / 'CATEGORY Lifestyle' / 'DEVELOPER Ume Labs' / 'LANGUAGE EN + 8 More' / 'SIZE 114 MB'. Tải lại 09:22Z: giữ nguyên (lookup 255, trang và endpoint cũ 259)."},
        {"id": "ios-13", "verdict": "confirmed",
         "evidence": "Danh sách 10 SKU US tải lại 09:22Z giống từng dòng và thứ tự ($39.99/$4.99/$9.99 + 7 sách $5.99). Mở rộng: hợp 115 cửa hàng = 19 tên (3 Premium + 16 sách; 'Cozy Worlds' xuất hiện thêm ở MX, MY); endpoint cũ product-dv (bộ nhớ đệm 27/10 ~17:55Z) liệt kê 12 SKU gồm Cat Life, Lovely Places. Xác nhận web chỉ hiện tập con; không kết luận thêm/gỡ."},
        {"id": "ios-14", "verdict": "confirmed",
         "evidence": "Đã mở xem lại cả 20 ảnh (10 bảng ghép + bảng so với ảnh báo cáo 17/10): tiêu đề, giao diện, Didi Plums ở 4/10 ảnh iPhone, mock-up 'Cozy Worlds OUT NOW!' (iPhone #5) và 'Fluffy Times Vol. 3 OUT NOW!' (iPad #5), không có Halloween/mùa thu: khớp. sha256 của 4 ảnh tải lại (iPhone #5, #10; iPad #5, #9) trùng sha256 agent ghi. 6 ảnh iPad 01,02,03,04,06,08 giống ảnh trong báo cáo 17/10. Bổ sung: ngoài bộ mặc định còn một bộ ảnh Custom Product Page khác (ios-v01)."},
        {"id": "ios-15", "verdict": "confirmed",
         "evidence": "Tải lại trang 25/27 cửa hàng của agent: 0 sai khác về tên, phụ đề, dòng quảng bá, tổng sao, histogram. Mở rộng 115 cửa hàng: cùng bộ 10+10 ảnh (cùng tên tệp), không có bộ ảnh bản địa hoá riêng; 58 cửa hàng không có app (gồm IN, ZA)."},
        {"id": "ios-16", "verdict": "confirmed",
         "evidence": "US: lookup 255, trang 259, endpoint cũ customer-reviews ratingCount 259 và ratingCountList [2,4,7,19,227] (1→5 sao); baseline 17/10 = 158 (138/14/3/3/0) từ CSV store 17/10 → +97/+101 khớp. Toàn cầu 115 cửa hàng: 509 (so 495 của 25 cửa hàng): thêm 14 lượt từ 10 cửa hàng chưa kiểm. AppGoblin (T3) có chuỗi tuần nhưng đếm khác phạm vi (186) nên không dùng để chia mức tăng theo ngày."},
        {"id": "ios-17", "verdict": "corrected",
         "correction": "Số liệu ảnh chụp đúng (kéo lại 03/11 08:54Z: iPad Lifestyle Free #40, Grossing #23; iPhone/Social/Graphics/tổng không có trong top-100; trang NL có huy hiệu chartPosition 106). Nhưng ghi chú 'Không có lịch sử hạng công khai' chưa đúng: AppGoblin (tracker công khai, không đăng nhập, T3) có hạng theo ngày cho 50 cửa hàng, đã đối chiếu khớp Apple RSS 03/11 (ví dụ SE grossing iPad #3 ở cả hai; FI #2 so #3). Ngoài ra bảng Mỹ chỉ là một phần: ở 03/11 Colora đứng #3 Top Grossing iPad Lifestyle tại FI và SE (Apple RSS).",
         "evidence": "V08 charts (08:54Z), V09/V09b/V14 (AppGoblin và Apple RSS 50 cửa hàng), trang NL ribbon chartPosition position=106."},
        {"id": "ios-18", "verdict": "confirmed",
         "evidence": "Lookup nhà phát triển 1853816863 (US): Colora (259 đánh giá) và 'Manna: Bible Trivia & Quiz' (1 đánh giá); seller AF10 S.r.l."},
        {"id": "ios-20", "verdict": "corrected",
         "correction": "Dữ kiện đúng (getcolora.com, trang hỗ trợ, Linktree: link slug cũ apps.apple.com/app/colora-coloring-community/id6755427681, 0 ppid). Nhưng suy luận 'không thấy Custom Product Page' sai: bản tin Didi Plums 01/10 (didiplums.beehiiv.com/p/your-october-s-free-page-is-finally-here) dùng link ...id6755427681?ppid=3459465c-c00e-4233-88e8-c56a79ecfc96 (kèm utm); trang ppid trả dòng quảng bá và 8 ảnh khác bản mặc định; bản tin 10/09 dùng link không ppid. Xem ios-v01.",
         "evidence": "V10/V11/V17: tải lại bài bản tin và trang ppid; ppid giả trả về trang mặc định (đối chứng)."},
    ]

    absences = [
        {"claim": "Không thấy bản iOS nào phát hành 13–31/10/2026", "holds": True,
         "evidence": "Lookup 173 mã cửa hàng: 115 có app, cả 115 đều 1.0.27 / 2026-10-09T15:21:12Z; versionHistory trong trang (24 bản) và endpoint cũ (24 bản) mới nhất 1.0.27; AppGoblin store_last_updated 2026-10-09 (crawl 30/10). Mạnh hơn bản gốc (25 cửa hàng)."},
        {"claim": "Không thấy In-App Event nào trong cửa sổ", "holds": True,
         "evidence": "115 trang listing (03/11): không có shelf appEvents. Giới hạn giữ nguyên: sự kiện đã kết thúc không còn hiện; tài liệu endpoint cũ không có khoá sự kiện nên không thêm được mốc trong cửa sổ."},
        {"claim": "Không thấy Editors' Choice / thẻ Today (featuredIn)", "holds": True,
         "evidence": "115 trang: isEditorsChoice=false, không có shelf editorsChoice/featuredIn. Tài liệu product-dv cũ (mốc 27/10 ~17:55Z, trong cửa sổ) không có editorialBadgeInfo, trong khi app đối chứng Lake có 'Editors’ Choice' → không có huy hiệu ở 27/10."},
        {"claim": "Mỹ không có đánh giá có chữ nào ngày 13–31/10", "holds": True,
         "evidence": "Endpoint iTunes cũ: US totalNumberOfReviews=18; danh sách 18 mục khớp id/ngày/sao với 18 mục của agent; mới nhất 01/11 14:28:04Z rồi 08/10 18:35:20Z. RSS XML (18 mục) và trang cho cùng kết quả."},
        {"claim": "Không thấy phản hồi nhà phát triển dated 13–31/10", "holds": True,
         "evidence": "Đọc được phản hồi của CẢ 30 đánh giá có chữ qua endpoint cũ (agent chỉ đọc được 5): 8 phản hồi, mới nhất 2026-10-10T22:47:39Z; 3 phản hồi chưa từng đọc được (US 10/10 22:23Z, 24/09 21:56Z, 04/09 08:26Z) đều ngoài cửa sổ. 2 đánh giá trong cửa sổ (CA, ES) chưa có phản hồi."},
        {"claim": "Không thấy thay đổi giá IAP US giữa 17/10 và 03/11 (10 SKU hiển thị)", "holds": True,
         "evidence": "Giá Premium và sách giữ nguyên ở 17/10 (CSV store), 27/10 (endpoint cũ) và 03/11 ($4,99/$9,99/$39,99; sách $5,99). Lưu ý: có thể đã đổi giá tuần giữa 15/10 ($2,99 trong báo cáo nội bộ; bình luận Reddit 05/10 cũng nói 2,99) và 17/10 ($4,99) — xem ios-v08."},
        {"claim": "Không thấy đổi tên, phụ đề, dòng quảng bá hay mô tả (US) so với 13–17/10", "holds": True,
         "evidence": "Tải lại 09:22Z: tên, phụ đề, dòng quảng bá giống hệt; endpoint cũ (mốc 27/10) trả promotionalText và subtitle y hệt. Chưa có bản thô 17/10 cho phần thân mô tả."},
        {"claim": "Không thấy thay đổi bộ ảnh store US", "holds": True,
         "evidence": "Bộ mặc định: sha256 4 ảnh trùng, 6 ảnh iPad giống ảnh báo cáo 17/10; AppGoblin (T3, crawl ≤ 30/10) lưu cùng UUID tài sản cho iPhone 1–3 và iPad 1–3. Nhưng còn bộ ảnh CPP riêng (ios-v01) — không phải thay đổi bộ mặc định."},
        {"claim": "Không thấy Custom Product Page (URL ?ppid=)", "holds": False,
         "evidence": "Bản tin Didi Plums 01/10 (tải lại 09:5xZ) có link store ?ppid=3459465c-c00e-4233-88e8-c56a79ecfc96; trang này trả dòng quảng bá và 8+8 ảnh khác bộ mặc định (ppid giả rơi về trang mặc định). Agent thu thập đã tự ghi 'chưa quét từng bản tin'."},
        {"claim": "Colora không có trong top-100 (US) ở bảng iPhone, Social Networking, Graphics & Design, bảng tổng, paid ngày 03/11", "holds": True,
         "evidence": "Kéo lại 08:54Z: chỉ iPad Lifestyle Free #40 và Grossing #23; các bảng còn lại không có. Huy hiệu hạng iPhone Top Free Lifestyle (vượt 100) chỉ hiện ở NL (#106) trong 25 trang của agent; quét 115 trang: " + (btxt or "xem v06c_chart_badges_20261103.csv")},
    ]

    absences.append({"claim": "(bổ sung của kiểm chứng) Không có đánh giá có chữ ở 10 cửa hàng agent chưa kiểm (AR, CL, CO, CR, CZ, GR, LV, RO, SK, TH)", "holds": True,
                     "evidence": "Endpoint iTunes cũ: totalNumberOfReviews = 0 ở cả 10 cửa hàng (tổng 14 lượt chấm sao); trang listing không nhúng đánh giá nào."})
    absences.append({"claim": "(bổ sung của kiểm chứng) Không có bộ ảnh store bản địa hoá riêng ở 115 cửa hàng có app", "holds": True,
                     "evidence": "Tên tệp ảnh iPhone và iPad ('01-creative-break' … '10-popular-palettes') giống nhau ở cả 115 trang (bộ mặc định); chỉ Custom Product Page có bộ riêng."})

    missed = [
        {"id": "ios-v01", "date_utc": "2026-10-01T20:33:07Z", "in_window": False, "kind": "store_listing_change",
         "url": "https://apps.apple.com/us/app/colora-adult-coloring-book/id6755427681?ppid=3459465c-c00e-4233-88e8-c56a79ecfc96",
         "summary": "Colora có một Custom Product Page đang hiển thị (ppid=3459465c-...): bản tin Didi Plums số 01/10 dùng link này (số 10/09 dùng link mặc định không ppid). Trang CPP có dòng quảng bá riêng và bộ 8 ảnh iPhone + 8 ảnh iPad khác bộ mặc định (3 ảnh đầu trùng pixel, ảnh 4–8 mới), nhấn 'Drawn by real artists, not AI.'",
         "text_seen": "CPP: \"Your creative time, anywhere you need it. Pick a cozy page and the day goes quiet. A new page to color every day, drawn by a real artist.\" | Ảnh: 1 \"Your creative break, anywhere.\" · 2 \"Color like a real artist. It's easy.\" · 3 \"A fresh cozy page every day.\" · 4 \"Drawn by real artists, not AI.\" · 5 \"Blend like real alcohol markers.\" · 6 \"Color the books and pages you already own.\" · 7 \"On iPad too, with Apple Pencil.\" (iPad: \"On the couch, on the train, anywhere.\") · 8 \"Share it with people who get it.\"",
         "metrics": "CPP 8+8 ảnh so với 10+10 mặc định; trang CPP HTTP 200 đọc 03/11 09:40Z; CPP có bản địa hoá, mỗi nơi 8+8 ảnh (GB: \"Pick a cosy page… colour\", CA, DE: \"Deine kreative Auszeit, wo immer du sie brauchst…\", FR: \"Votre parenthèse créative, où que vous soyez…\", ES: \"Tu momento creativo, donde lo necesites…\"); ppid giả (đối chứng) rơi về trang mặc định",
         "mentions_colora": "yes", "cta_offer": "Link tải trong bản tin 'Your October's free page is finally here' (utm_source=didiplums.beehiiv.com, utm_medium=referral, utm_campaign=your-october-s-free-page-is-finally-here); dòng quảng bá CPP không nêu dùng thử 7 ngày",
         "tier": "T1", "date_basis": "ngày quan sát đầu tiên (liên kết ppid trong bản tin 2026-10-01T20:33:07Z)", "boundary_flag": False,
         "evidence_paths": [VP + "v10_cpp_compare.json", VP + "v11_cpp_page.json", VP + "v11_cpp_screens.csv", VP + "v11_cpp_ocr_headlines.json", VP + "v17_newsletter_ppid_check.json", VP + "v11b_cpp_localized_check.json",
                            MP + "cpp/sheet_cpp_iphone_03-04.png", MP + "cpp/sheet_cpp_iphone_05-06.png", MP + "cpp/sheet_cpp_iphone_07-08.png", MP + "cpp/sheet_cpp_ipad_03-04.png",
                            "products/AA/Audited/research/colora_comms_20261013_20261031/web/beehiiv_mentions.csv"],
         "note": "Đã mở xem iPhone #3–#8 và iPad #3–#4; tiêu đề các ảnh còn lại đọc bằng OCR; iPhone #1–#3 trùng pixel (sai khác trung bình 0,0) với ảnh mặc định đã xem. Ngày tạo/cập nhật CPP không xác định (Apple không công khai CPP); đang hiển thị ở 03/11 nên chạy trong cửa sổ nhưng không loại trừ thay ảnh trong cửa sổ. Có thể còn CPP khác chưa lộ link."},
        {"id": "ios-v02", "date_utc": "2026-10-19", "in_window": True, "kind": "profile_snapshot",
         "url": "https://appgoblin.info/apps/6755427681/ranks",
         "summary": "Chuỗi hạng theo ngày của Colora ở bảng Lifestyle iPad Mỹ (AppGoblin, tracker công khai): 12 mốc trong cửa sổ từ 19/10 đến 31/10, Top Free iPad #36–#50 và Top Grossing iPad #15–#25; iPhone Mỹ không có điểm (ngoài top-100). Mốc 12/10: #52/#17; 02/11: #40/#21.",
         "text_seen": "history: 2026-10-19 46/18 · 10-20 40/17 · 10-21 47/25 · 10-22 48/20 · 10-23 50/18 · 10-24 48/20 · 10-26 43/19 · 10-27 38/15 · 10-28 40/18 · 10-29 48/20 · 10-30 42/20 · 10-31 36/18 (Free iPad/Grossing iPad Lifestyle)",
         "metrics": "đọc 03/11; Apple RSS Mỹ 03/11 08:54Z: #40/#23 (khớp mốc 02/11 #40/#21); Apple RSS 16/10: #37/#21",
         "mentions_colora": "yes", "tier": "T3", "date_basis": "ngày quan sát đầu tiên (mốc crawl AppGoblin)", "boundary_flag": False,
         "evidence_paths": [VP + "v09_us_series_appgoblin.csv", VP + "v09_appgoblin_ranks_by_country.csv", VP + "v09b_appgoblin_vs_apple_rss_crosscheck.csv", MP + "appgoblin/ranks_US.page.txt"],
         "note": "Dữ liệu của bên thứ ba, không có mốc ngày 13–18/10 và 25/10. Đã đối chiếu 10 quốc gia với Apple RSS 03/11: cùng cỡ hạng."},
        {"id": "ios-v03", "date_utc": "2026-10-29", "in_window": True, "kind": "profile_snapshot",
         "url": "https://appgoblin.info/apps/6755427681/ranks?country=PT",
         "summary": "Ngoài Mỹ, Colora lên rất cao ở bảng Lifestyle iPad nhiều cửa hàng trong cửa sổ (AppGoblin, T3): Top Grossing iPad Lifestyle #1 tại PT (29/10), #2 FI (27/10), #3 NZ (21/10), NL (28/10), AT (29/10), SE (30/10), #4 FR (31/10), #5 CA (19/10) và BE (31/10); Top Free iPad #3 PA (26/10), #4 FI (22/10), #7 CH (19/10) và CA (30/10). 45 cửa hàng có ít nhất một mốc hạng trong cửa sổ.",
         "text_seen": "best_in_window Grossing iPad Lifestyle: PT 1 (10-29), FI 2 (10-27), NZ 3 (10-21), NL 3 (10-28), AT 3 (10-29), SE 3 (10-30), FR 4 (10-31), CA 5 (10-19), BE 5 (10-31), AU 7 (10-27), NO 8 (10-20), DE 9 (10-24), ES 10 (10-29); Free iPad Lifestyle: PA 3 (10-26), FI 4 (10-22), VE 6 (10-23), CH 7 (10-19), CA 7 (10-30), SE 8 (10-22), FR 10 (10-19), UY 10 (10-19)",
         "metrics": "AppGoblin: 662 điểm hạng (50 cửa hàng, 07/09–02/11), 500 điểm trong cửa sổ; chuỗi rất biến động ở cửa hàng nhỏ (PT grossing: #30 26/10, #1 29/10, #4 30/10, #11 31/10, #39 02/11). Apple RSS 03/11 09:0xZ: FI grossing iPad #3, SE #3, FR #8, CA #9, DE #11, NL #14, AU #18",
         "mentions_colora": "yes", "tier": "T3", "date_basis": "ngày quan sát đầu tiên (mốc crawl AppGoblin; đỉnh PT 29/10)", "boundary_flag": False,
         "evidence_paths": [VP + "v09_best_in_window_by_country.csv", VP + "v09_appgoblin_ranks_by_country.csv", VP + "v09_appgoblin_best_ranks.csv", VP + "v14_charts_intl_20261103.csv", VP + "v09b_appgoblin_vs_apple_rss_crosscheck.csv"],
         "note": "Đỉnh BE (#5) và FR (#4) rơi ngày 31/10, sát biên cuối cửa sổ (mốc theo ngày, giờ không rõ). T3 + đối chiếu T2 (Apple RSS 03/11, sau cửa sổ). Chỉ là sự kiện hạng, không suy ra nguyên nhân (T4)."},
        {"id": "ios-v04", "date_utc": "2026-10-10T22:23:20Z", "in_window": False, "kind": "other",
         "url": "https://itunes.apple.com/WebObjects/MZStore.woa/wa/userReviewsRow?id=6755427681&displayable-kind=11&startIndex=0&endIndex=50&sort=4&appVersion=all",
         "summary": "Phản hồi công khai của nhà phát triển cho đánh giá US 4 sao 06/10 ('Color picker doesn't work'): 'Bug fixed in the latest version :)' (10/10 22:23Z). Thêm 2 phản hồi US trước đó chưa từng đọc được (24/09 21:56Z cho 5 sao 'The best!'; 04/09 08:26Z cho 4 sao 'Well…'). Đã đọc phản hồi của cả 18 đánh giá US và 12 đánh giá còn lại: không có phản hồi nào dated 13–31/10.",
         "text_seen": "\"Bug fixed in the latest version :)\" | \"Thank you so much, you really made my day with this review. We're putting our heart and soul day after day to make this app the best it can be, and I'm really happy you are liking it!\" | \"We are back with regular monthly challenges amd so much more 😊\"",
         "metrics": "30 đánh giá có chữ, 8 phản hồi (agent thu thập đọc được 5); mới nhất 2026-10-10T22:47:39Z; đọc 03/11",
         "mentions_colora": "yes", "tier": "T2", "date_basis": "ngày cập nhật (modified của phản hồi)", "boundary_flag": False,
         "evidence_paths": [VP + "v13_legacy_reviews_all.csv", VP + "v12_us_reviews_legacy_userReviewsRow.csv", MP + "core/userReviewsRow_us_sort4_scrubbed.json", VP + "v13_legacy_meta_by_store.csv"],
         "note": "Ngoài cửa sổ (cách đầu cửa sổ 2,0 ngày). Nội dung này dùng để bịt chỗ trống của mục blocked amp-api và củng cố nhận định không có phản hồi trong cửa sổ."},
        {"id": "ios-v05", "date_utc": "2026-11-03", "in_window": False, "kind": "profile_snapshot",
         "url": "https://itunes.apple.com/lookup?id=6755427681&country=ar",
         "summary": "Colora có mặt ở 115/173 cửa hàng App Store đã kiểm (58 cửa hàng không có app, gồm IN, ZA); agent thu thập chỉ kiểm 27. 10 cửa hàng ngoài danh sách có tổng 14 lượt chấm sao (AR 1, CL 2, CO 2, CR 2, CZ 1, GR 1, LV 1, RO 1, SK 1, TH 2) và 0 đánh giá có chữ. Toàn cầu 509 lượt chấm sao (lookup) so với 495 ở 25 cửa hàng.",
         "metrics": "lookup 173 mã cửa hàng 03/11; mọi cửa hàng có app: v1.0.27, 2026-10-09T15:21:12Z, giá 0; tổng userRatingCount 509",
         "mentions_colora": "yes", "tier": "T2", "date_basis": "ngày quan sát đầu tiên", "boundary_flag": False,
         "evidence_paths": [VP + "v03_allstores_lookup.csv", VP + "v04_store_ratings.csv", VP + "v13_legacy_meta_by_store.csv"],
         "note": "58 cửa hàng không có app: am az ge tm in pk ae ao bf bh bj bw cd cg ci cm cv dz eg ga gh gm gw il iq jo ke kw lb lr ly ma mg ml mr mu mw mz na ne ng om qa rw sa sc sl sn st sz td tn tz ug ye za zm zw."},
        {"id": "ios-v06", "date_utc": "2026-10-19", "in_window": True, "kind": "profile_snapshot",
         "url": "https://appgoblin.info/apps/6755427681/trends",
         "summary": "Chuỗi tuần của AppGoblin (T3, ước lượng mô hình) cho thấy lượt cài ước lượng tăng từ 250/tuần (tuần 21/09) lên 750, 1.233, 1.867 và 2.000 (tuần 19/10); số sao theo tuần 32, 33, 47, 40; cộng dồn sao 66, 99, 146, 186.",
         "text_seen": "week_start 2026-10-05: installs 1233, ratings 33, cum 99 · 10-12: 1867, 47, 146 · 10-19: 2000, 40, 186 · (09-21: 250, 9, 34; 09-28: 750, 32, 66)",
         "metrics": "crawl cuối 2026-10-30; 'Tracking Period 4/6 to 10/19, 29 data points'; installs_z_score_2w 7,76",
         "mentions_colora": "yes", "tier": "T3", "date_basis": "ngày quan sát đầu tiên (đầu tuần)", "boundary_flag": False,
         "evidence_paths": [VP + "v09_appgoblin_weekly_metrics.csv", MP + "appgoblin/trends_global.page.txt"],
         "note": "Đếm sao 186 khác Apple (US 259; toàn cầu 509) nên phạm vi không rõ; installs là ước lượng của AppGoblin, không phải số của Colora. Chuỗi dừng ở tuần 19/10 dù crawl 30/10."},
        {"id": "ios-v07", "date_utc": "2026-10-27T17:54:51Z", "in_window": True, "kind": "profile_snapshot",
         "url": "https://itunes.apple.com/WebObjects/MZStore.woa/wa/viewContentsUserReviews?id=6755427681&pageNumber=0&sortOrdering=4&type=Purple+Software",
         "summary": "Tài liệu sản phẩm App Store (endpoint iTunes cũ, đang trả bản nhớ đệm mốc 27/10 ~17:55Z) cho thấy tại mốc đó: promotionalText và phụ đề y hệt hiện nay, Premium Weekly $4,99 / Monthly $9,99 / Annual $39,99, 12 SKU (thêm Cat Life, Lovely Places so với 10 SKU trên web), versionHistory mới nhất 1.0.27, không có huy hiệu Editors' Choice.",
         "text_seen": "promotionalText: \"New: color cozy pages right in Colora, on iPhone and iPad. Realistic alcohol markers, a fresh page every day, and a 7-day free trial on the annual plan.\"",
         "metrics": "properties.timestamp 2026-10-27T17:54:51Z (các lần gọi khác cho 17:54:16Z và 17:57:27Z); app đối chứng Lake/Pigment/Infinity/Diamond Painting cùng mốc 27/10 17:51–17:57Z",
         "mentions_colora": "yes", "tier": "T2", "date_basis": "ngày cập nhật (mốc bộ nhớ đệm nền tảng)", "boundary_flag": False,
         "evidence_paths": [MP + "core/viewContentsUserReviews_us.json", VP + "v12_legacy_endpoint_cache_test.json", VP + "v12_legacy_doc_timestamps.csv", VP + "v12_customer_reviews_meta_us.json"],
         "note": "Mốc 27/10 là mốc làm mới bộ nhớ đệm chung của nền tảng (mọi app đối chứng cùng giờ), không phải mốc Colora đổi gì; giá trị là có một bản chụp CÓ NGÀY trong cửa sổ. Danh sách giới hạn 12 SKU (Lake, Pigment, Diamond Painting cũng đúng 12)."},
        {"id": "ios-v08", "date_utc": "2026-10-17", "in_window": True, "kind": "iap_change",
         "url": "https://apps.apple.com/us/app/colora-adult-coloring-book/id6755427681",
         "summary": "Dấu hiệu đổi giá Premium Weekly (US) từ $2,99 lên $4,99 trong khoảng 15–17/10: báo cáo nội bộ 16–17/10 ghi $2,99 ('kéo 15/10'), bình luận Reddit 05/10 nói 'I just pay the 2.99 weekly', còn trang store ghi $4,99 ở 17/10 (CSV store), 27/10 (endpoint cũ) và 03/11 (trang). Monthly $9,99 và Annual $39,99 không đổi.",
         "text_seen": "Reddit r/Coloring 2026-10-05: \"I just pay the 2.99 weekly.\" | CSV store 17/10: Premium Weekly=$4.99 | endpoint cũ 27/10: Premium Weekly $4.99 | trang 03/11: Premium Weekly $4.99",
         "metrics": "+$2,00 (+67%) nếu cả hai số đều đúng; Annual $39.99 và Monthly $9.99 giữ nguyên",
         "mentions_colora": "yes", "cta_offer": "7 ngày dùng thử gói năm (dòng quảng bá)", "tier": "T3", "date_basis": "ngày quan sát đầu tiên (bảng store 17/10)", "boundary_flag": False,
         "evidence_paths": [VP + "v12_legacy_endpoint_cache_test.json", "products/AA/Audited/research/gtm_us_coloring_20261017/store/app_page_signals_us_20261017.csv",
                            "products/AA/Reports/Competitors/all/2026/10/all_competitors_all_20261016_competitor-messaging-map_2026-10.md",
                            "products/AA/Audited/research/colora_comms_20261013_20261031/earned/items.csv"],
         "note": "Phía '2,99' là T3 (Reddit) cộng báo cáo nội bộ không có bản thô 15/10; phía '4,99' là T2 (3 mốc store). 'Đã đổi giá' là suy luận (T4) cho tới khi có bản thô 15/10; không loại trừ lỗi đọc ở lần kéo 15/10. Bộ giá 2,99/9,99/39,99 ghi cho Colora ở 15/10 trùng đúng thang giá của Lake (T4: không loại trừ lẫn app)."},
        {"id": "ios-v09", "date_utc": "2026-11-03", "in_window": False, "kind": "profile_snapshot",
         "url": "https://itunes.apple.com/us/rss/topgrossingipadapplications/limit=200/genre=6012/json",
         "summary": "Ảnh chụp SAU cửa sổ (Apple RSS 03/11 ~09:0xZ, T2) của 50 cửa hàng có hạng trên AppGoblin: Colora nằm trong top-100 Free iPad Lifestyle ở 24 cửa hàng (CA #13, CH #14, FR #15, NL #16, DE #17, AU #20, FI #23, SI #24, US #40...) và Top Grossing iPad Lifestyle ở 15 cửa hàng (FI #3, SE #3, FR #8, CA #9, DE #11, NL #14, AU #18, US #23...); iPhone Top Grossing Lifestyle FI #25. Huy hiệu hạng trên trang listing (115 trang): " + (btxt or "xem CSV"),
         "metrics": "200 truy vấn bảng (50 cửa hàng x 4 bảng iPad/iPhone Free/Grossing); chỉ top-100 mỗi bảng; huy hiệu chartPosition cho phép thấy vị trí >100 (NL #106)",
         "mentions_colora": "yes", "tier": "T2", "date_basis": "ngày quan sát đầu tiên", "boundary_flag": False,
         "evidence_paths": [VP + "v14_charts_intl_20261103.csv", VP + "v06c_chart_badges_20261103.csv", VP + "v08_misc.json"],
         "note": "Không phải xếp hạng trong cửa sổ; dùng để đối chiếu chuỗi T3 (ios-v02, ios-v03)."},
        {"id": "ios-v10", "date_utc": "2026-11-03", "in_window": False, "kind": "profile_snapshot",
         "url": "https://apps.apple.com/mx/app/id6755427681",
         "summary": "Hợp danh sách IAP hiển thị của 115 cửa hàng = 19 tên (3 Premium + 16 sách): Spooky Nights, Spooky Days, Comfy Quotes, Fluffy Tales, Lovely Places, Summer Cuties, Family Moments, Fluffy Hygge, Fluffy Times 3, Dog Life, Cozy Hygge, Cat Life, Fall Cuties, Cozy Shops, Fluffy Times Vol. 2, Cozy Worlds. 'Cozy Worlds' (SKU từng hiện ở danh sách US 15/10) còn xuất hiện ở MX và MY; nên chênh lệch giữa các danh sách 10 SKU phù hợp với giải thích 'tập con hiển thị', chưa kết luận thêm/gỡ SKU.",
         "metrics": "19 tên so 18 của agent thu thập (25 cửa hàng); Weekly hiện ở 20 cửa hàng, Annual 35, Monthly 12 (các trang còn lại không liệt kê gói đó trong 10 SKU hiển thị)",
         "mentions_colora": "yes", "tier": "T2", "date_basis": "ngày quan sát đầu tiên", "boundary_flag": False,
         "evidence_paths": [VP + "v06b_iap_union.csv", VP + "v06b_listing_all.csv"],
         "note": "Giá khác nhau theo cửa hàng (ví dụ Premium Weekly: US $4.99, GB £3.99, CH CHF 3.00, DE €3.99, NZ $4.99, BR R$ 9,90)."},
    ]

    blocked = [
        {"what": "Đánh giá có chữ qua RSS page=N (feed rỗng thất thường)",
         "tried": "6 biến thể URL RSS (xml/json, page=1, không page, sortBy viết hoa, ?cc=) cho US/CA/ES; endpoint iTunes cũ customer-reviews?dataOnly=true (totalNumberOfReviews) và MZStore userReviewsRow (sort=4) cho 35 cửa hàng",
         "error_verbatim": "RSS: HTTP 200 body 825–874 byte không có khoá entry ở 14/18 lượt; xml page=1 US trả 18 mục (49.328 byte); CA ?cc= trả 2 mục; ES nopage/page1 trả 1 mục",
         "result": "Giải được: endpoint cũ trả đủ 30/30 đánh giá có chữ (US 18, GB 3, CA 2, AU/NZ/DE/FR/BE/ES/NL 1) kèm 8 phản hồi, khớp 100% danh sách agent thu thập; 10 cửa hàng chưa kiểm có totalNumberOfReviews = 0."},
        {"what": "amp-api.apps.apple.com (HTTP 401): danh sách đầy đủ + phản hồi nhà phát triển",
         "tried": "(a) itunes.apple.com/WebObjects/MZStore.woa/wa/userReviewsRow + customer-reviews?dataOnly=true (không token, không đăng nhập); (b) Chromium ẩn danh mở ?see-all=reviews, cuộn 14 lần bằng chuột/phím End; (c) KHÔNG dùng token ẩn danh nhúng trang (giữ đúng luật nguồn công khai)",
         "error_verbatim": "(b) scrollables: []; text_len 7625 không đổi sau 14 lần cuộn; 0 cuộc gọi mạng do trang tự gọi",
         "result": "Giải được bằng (a): đọc phản hồi của cả 18 đánh giá US (5 phản hồi, 3 chưa từng đọc được). (b) xác nhận route see-all chỉ 10 thẻ."},
        {"what": "Máy chủ cũ ax.itunes.apple.com (SSL hostname mismatch)",
         "tried": "Gọi itunes.apple.com/WebObjects/MZStore.woa/wa/viewContentsUserReviews với header X-Apple-Store-Front và User-Agent iTunes; thử mã ngôn ngữ 1–30 cho từng cửa hàng",
         "error_verbatim": "Sai mã ngôn ngữ: HTTP 400 body rỗng (vd. X-Apple-Store-Front: 143455-1,29 cho CA); đúng là 143455-6,29",
         "result": "Chạy được (HTTP 200 JSON 28.240 byte cho US); dùng cho tài liệu sản phẩm (promotionalText, 12 SKU, versionHistory) và danh sách đánh giá."},
        {"what": "Lịch sử trang store (bản lưu) để thấy listing/IAP/ảnh/giá trong 13–31/10",
         "tried": "Wayback CDX 11 URL chính xác (apps.apple.com us/gb/ca/au, slug cũ, không storefront, itunes.apple.com, ?see-all) + tiền tố apps.apple.com/us/app/colora (lọc id) + developer ume-labs + getcolora.com từ 10/2026; availability 3 mốc; Common Crawl index 8 đợt 2026 x 3 URL",
         "error_verbatim": "CDX: HTTP 200 body '[]' (11/11 chính xác, lọc id, developer, getcolora.com); availability: {\"archived_snapshots\": {}} rồi HTTP 429 (5/6); Common Crawl: HTTP 404 {\"message\": \"No Captures found for: apps.apple.com/us/app/colora-adult-coloring-book/id6755427681\"} (11 lần) và HTTP 504 Gateway Time-out (13 lần)",
         "result": "Không có bản lưu trang store Colora từ 03/2026. Đường thay thế có mốc ngày: endpoint cũ (bộ nhớ đệm 27/10), AppGoblin (T3), liên kết CPP trong bản tin."},
        {"what": "Mốc thô 15–17/10 (giá tuần 2,99 hay 4,99; Cozy Worlds / Family Moments)",
         "tried": "Endpoint cũ (27/10), trang 115 cửa hàng, bình luận Reddit 05/10 (kênh earned), báo cáo nội bộ 16–17/10, CSV store 17/10",
         "error_verbatim": "(không lỗi hệ thống — thiếu bản thô 15/10)",
         "result": "Một phần: Weekly $4,99 ở 17/10, 27/10, 03/11; $2,99 chỉ ở báo cáo nội bộ (kéo 15/10) và Reddit 05/10 (T3) → dấu hiệu đổi giá 15–17/10 (ios-v08), thiếu bản thô để chốt. 'Cozy Worlds' vẫn là SKU hợp lệ (MX, MY)."},
        {"what": "Danh mục IAP đầy đủ",
         "tried": "Trang 115 cửa hàng (mỗi trang 10 SKU) + endpoint cũ addOns",
         "error_verbatim": "(không lỗi) endpoint cũ giới hạn 12 SKU; Lake, Pigment, Diamond Painting cũng đúng 12",
         "result": "Một phần: hợp 19 tên (ios-v10); vẫn không có danh mục đầy đủ vì cả hai đường đều cắt (10 và 12)."},
        {"what": "Lịch sử theo ngày của hạng / số đánh giá / giá",
         "tried": "AppGoblin (appgoblin.info, công khai, không đăng nhập): /ranks?country=XX cho 50 cửa hàng, /trends; đối chiếu Apple RSS 10 và 50 cửa hàng",
         "error_verbatim": "AppGoblin /keywords: HTTP 401 (cần đăng nhập, không dùng)",
         "result": "Giải được một phần (T3): hạng iPad/iPhone Lifestyle theo ngày (ios-v02, ios-v03) và chuỗi tuần installs/sao ước lượng (ios-v06). Chưa có: lịch sử giá, lịch sử đếm sao chuẩn Apple theo ngày."},
        {"what": "Tracker bên thứ ba có mốc ngày",
         "tried": "AppGoblin, AppMagic, AppFollow, AppFigures, AppAdvice, Similarweb, appbot, apppricinglab (AppTweak/Sensor Tower bỏ qua theo luật)",
         "error_verbatim": "AppAdvice: URLError(gaierror(11001, 'getaddrinfo failed')); AppFigures: SSLCertVerificationError CERTIFICATE_VERIFY_FAILED unable to get local issuer certificate; AppFollow: TimeoutError('The read operation timed out'); Similarweb: HTTP 202 (2.008 byte, trang thử thách); AppMagic: HTTP 200 vỏ JS không có số liệu; apppricinglab: HTTP 404; appbot: HTTP 404",
         "result": "AppGoblin chạy được và có số liệu theo ngày; mwm.ai (đã đọc lại): 411 ratings, 4,7, 'Updated daily' không mốc."},
        {"what": "In-App Event / thẻ Today đã kết thúc trong cửa sổ",
         "tried": "115 trang listing + tài liệu endpoint cũ (so khoá với app đối chứng)",
         "error_verbatim": "(không lỗi) trang chỉ liệt kê mục đang chạy; tài liệu cũ không có khoá sự kiện",
         "result": "Chưa giải được: nền tảng không công khai sự kiện đã kết thúc. Chỉ thêm được: không có huy hiệu Editors' Choice ở mốc 27/10."},
        {"what": "Custom Product Page và URL đích quảng cáo",
         "tried": "Tải lại bản tin beehiiv 10/09 và 01/10, trang ppid, ppid giả; quét liên kết getcolora.com / Linktree",
         "error_verbatim": "(không lỗi)",
         "result": "Giải được một phần: CPP ppid=3459465c-... tồn tại (ios-v01). URL đích của quảng cáo Meta vẫn không lưu (Ad Library không công bố)."},
    ]

    return {"verdicts": verdicts, "absences": absences, "missed": missed, "blocked": blocked}


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    d = build()
    V.write_csv(V.VERIFY / "verify_verdicts.csv", [{"id": v["id"], "verdict": v["verdict"], "correction": v.get("correction", ""), "evidence": v.get("evidence", "")} for v in d["verdicts"]])
    (V.VERIFY / "verify_result.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("verdicts", len(d["verdicts"]), "absences", len(d["absences"]), "missed", len(d["missed"]), "blocked", len(d["blocked"]))
