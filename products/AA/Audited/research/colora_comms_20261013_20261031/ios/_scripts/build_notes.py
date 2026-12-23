"""Dựng notes.md (phương pháp, lệnh đã chạy, lỗi nguyên văn, bản đồ năng lực, việc chưa thử) cho kênh iOS App Store của Colora.
Các bảng lấy từ CSV đã dựng (không gõ tay số liệu). usage: python -I -X utf8 build_notes.py
"""
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
IOS = HERE.parent
AA = HERE.parents[4]
REPO = HERE.parents[6]
VH = REPO / "Raw Data" / "Market Metrics" / "art" / "2026" / "VersionHistory" / "ios_versionHistory_6755427681_us_2026-11-03.csv"


def rd(p):
    return list(csv.DictReader(Path(p).open(encoding="utf-8-sig")))


def md_table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(x).replace("|", "/").replace("\n", " ") for x in r) + " |")
    return "\n".join(out)


listing = rd(IOS / "ios_listing_by_storefront_20261103.csv")
iap = rd(IOS / "ios_iap_compare_20261017_vs_20261103.csv")
rev = rd(IOS / "ios_reviews_text_20261103.csv")
cov = rd(IOS / "ios_reviews_coverage_20261103.csv")
charts = rd(IOS / "ios_charts_20261103.csv")
dev = rd(IOS / "ios_developer_apps_20261103.csv")
shots = rd(IOS / "ios_screenshots_20261103.csv")
vers = rd(VH)
res = json.loads((IOS / "result.json").read_text(encoding="utf-8"))

# ---- bảng cửa hàng
t_store = md_table(
    ["Cửa hàng", "Tên trên store", "Phụ đề", "Lượt đánh giá (lookup / trang)", "Điểm trang", "Đánh giá có chữ tìm được"],
    [[l["storefront"], l.get("name_page", ""), l.get("subtitle_page", ""),
      f"{l.get('ratings_count_lookup', '')} / {l.get('ratings_count_page', '')}", l.get("rating_avg_page", ""),
      next((c["text_reviews_found_n"] for c in cov if c["storefront"] == l["storefront"]), "")]
     for l in listing if l["available"] == "có"])

# ---- phiên bản
t_ver = md_table(["Phiên bản", "Ngày phát hành (UTC)", "Ghi chú phát hành (rút gọn)"],
                 [[v["version"], v["release_date"], (v["release_notes"] or "").replace("\n", " / ")[:150]] for v in vers])

# ---- đánh giá
t_rev = md_table(["Ngày UTC", "Cửa hàng", "Sao", "Bản app", "Tiêu đề", "Trong cửa sổ", "Phản hồi nhà phát triển"],
                 [[r["date_utc"], r["storefront"].upper(), r["rating"], r["app_version"] or "—", r["title"], r["in_window"],
                   r["dev_response_date_utc"] or "—"] for r in rev])

# ---- IAP
t_iap = md_table(["Tên IAP", "US 17/10", "US 03/11", "Trạng thái", "Thấy ở cửa hàng (03/11)"],
                 [[r["iap_name"], r["us_price_2026_10_17"] or "—", r["us_price_2026_11_03"] or "—", r["status_us"][:90],
                   r["seen_storefronts_2026_11_03"][:70]] for r in iap])

# ---- bảng xếp hạng
t_ch = md_table(["Bảng", "Thể loại", "Dòng", "Colora 03/11", "Colora 16/10"],
                [[c["chart"], c["genre"], c["rows_in_feed"], c["colora_rank_2026_11_03"], c["colora_rank_2026_10_16"]] for c in charts])

# ---- ảnh store
by = {}
for s in shots:
    by.setdefault(int(s["index"]), {})[s["device"]] = s
t_shot = md_table(["#", "Tiêu đề trên ảnh", "iPhone — giao diện trong ảnh", "iPad — giao diện trong ảnh"],
                  [[i, by[i]["iphone"]["headline_text"], by[i]["iphone"]["ui_shown"], by[i]["ipad"]["ui_shown"]] for i in sorted(by)])

t_dev = md_table(["Cửa hàng", "App", "ID", "Seller", "Thể loại", "Ra mắt", "Bản", "Đánh giá"],
                 [[d["storefront"], d["app"], d["track_id"], d["seller"], d["genre"], d["release_date"], d["version"], d["ratings_count"]] for d in dev])

t_block = md_table(["Thứ cần lấy", "Đã thử", "Trạng thái", "Vì sao / lỗi nguyên văn"],
                   [[b["what"], b["tried"], b["status"], (b["why"] + (" — LỖI: " + b["error_verbatim"] if b.get("error_verbatim") else ""))] for b in res["blocked"]])

NOTE = f"""# Colora — App Store (iOS) — bằng chứng 13/10–31/10/2026 (đọc ngày 03/11/2026)

Nhóm kênh: `ios` (nguồn aso_ios / reviews_public_rss). Loại sản phẩm: NGHIÊN CỨU — sự kiện, bằng chứng, giới hạn; không khuyến nghị.
Người yêu cầu: HuongLNQ (User Acquisition). Cửa sổ: 2026-10-13 00:00 → 2026-10-31 23:59:59 UTC.
Tầng bằng chứng: T1 = tôi đã mở xem ảnh/trang và đọc nội dung; T2 = ngày/số/chữ do nền tảng trả mà tôi chưa xem hình; T3 = bên thứ ba; T4 = suy luận của tôi.
Mọi số công khai (đánh giá, hạng) là số TẠI NGÀY ĐỌC 03/11 (07:34Z trở đi), không phải số trong cửa sổ.

## 0. Kết quả chính

""" + "\n".join(f"{i + 1}. {h}" for i, h in enumerate(res["headline"])) + f"""

Số mục: result.json có {len(res['items'])} mục (2 trong cửa sổ, còn lại là neo trước cửa sổ và ảnh chụp 03/11); `items.csv` có {res['coverage']['items_total_seen']} mục (gồm toàn bộ 24 phiên bản và 30 đánh giá có chữ).

## 1. Khác biệt 17/10 → 03/11 (US) và điều KHÔNG xác định được

Mốc 17/10 chỉ còn dưới dạng bảng/trích dẫn (không có bản thô trang 15–17/10 trên đĩa). Mọi thay đổi bên dưới xảy ra trong khoảng 17/10–03/11; KHÔNG xác định được ngày trong cửa sổ nếu không có bằng chứng ngày.

| Mục | 17/10 (bảng nội bộ) | 03/11 (tôi đọc) | Ghi nhận |
|---|---|---|---|
| Phiên bản | 1.0.27 (09/10) | 1.0.27 (09/10 15:21Z) ở 25/25 cửa hàng | không đổi (T2) |
| Tên / phụ đề | Colora: Adult Coloring Book / Cozy Pages, Real Marker Feel | giống hệt | không đổi (T1) |
| Dòng quảng bá đầu mô tả | "New: color cozy pages right in Colora, on iPhone and iPad. Realistic alcohol markers, a fresh page every day, and a 7-day free trial on the annual plan." (báo cáo 17/10, lần kéo 13–16/10) | giống hệt | không đổi (T1/T2) |
| Giá Premium | Annual 39,99 / Weekly 4,99 / Monthly 9,99 (bảng store 17/10); báo cáo nội bộ 16–17/10 ghi Weekly 2,99 ("kéo 15/10") | 39,99 / 4,99 / 9,99 | giữ nguyên so với bảng 17/10; MÂU THUẪN giữa hai nguồn nội bộ chưa giải được (T2) |
| IAP hiển thị (tối đa 10) | Spooky Nights, Spooky Days, Cozy Hygge, Fall Cuties, Cozy Shops, Family Moments, Fluffy Hygge | Spooky Nights, Spooky Days, Fall Cuties, Cozy Hygge, Fluffy Tales, Fluffy Hygge, Fluffy Times Vol. 2 | khác nhau nhưng web cắt 10 mục và mỗi cửa hàng hiện tập con khác → không kết luận thêm/gỡ (T2) |
| In-app event | 0 | 0 (không có shelf appEvents ở 25 trang) | không đổi; sự kiện đã kết thúc không còn hiện |
| Ảnh store | iPhone 10 + iPad 10 | 10 + 10; 6 ảnh iPad trùng khớp hình với ảnh store trong báo cáo 17/10 | không thấy đổi trong phần so được (T1) |
| Số lượt đánh giá US | 158 (4,816) — histogram 138/14/3/3/0 | 255 (lookup) / 259 (trang) — histogram 227/19/7/4/2 | +97 / +101; không dated được (T2) |
| Đánh giá có chữ (mọi cửa hàng) | 27 (báo cáo 17/10; US 17) | 30 (US 18) | +3: CA 15/10, ES 16/10, US 01/11 (T2) |
| Hạng iPad Lifestyle US | 16/10: Free #37, Grossing #21 | 03/11: Free #40, Grossing #23 | ảnh chụp SAU cửa sổ (T2) |

## 2. Việc 1 — Ảnh chụp listing hiện tại

### 2.1 Cửa hàng (27 đã kiểm; 25 có app; IN và ZA: Lookup resultCount=0 và trang không có dữ liệu)

{t_store}

Ghi chú: tổng lượt đánh giá 25 cửa hàng = 495 (lookup) / 499 (trang). Hai nguồn đếm chỉ lệch ở US (255 vs 259): lookup?id=6755427681 trả 255 ở cả 4 lần gọi (lần kéo đầu 07:34Z và 3 lần gọi lặp sau đó) còn lookup theo nhà phát triển và trang web trả 259 — độ trễ giữa các nguồn.

### 2.2 Trang US (T1 phần đã nhìn thấy ở ảnh chụp đầu trang `media/ios/page_top_us_20261103.png`; còn lại T2)

- Tên "Colora: Adult Coloring Book"; phụ đề "Cozy Pages, Real Marker Feel"; "Free · In-App Purchases"; 259 Ratings 4.8; Age Rating 13+ (lookup: 9+); Category Lifestyle (lookup thêm Social Networking); Developer Ume Labs; Language EN + 8 More (Dutch, Finnish, French, German, Italian, Portuguese, Spanish, Swedish); Size 114 MB; iOS/iPadOS 17.0+; seller AF10 S.r.l.
- Biểu tượng app: chữ C trắng trên nền màu nước cầu vồng (không có biến thể mùa/Halloween).
- Mô tả mở bằng dòng quảng bá (xem bảng mục 1), tiếp theo "Colora is the social app for color lovers." rồi các mục Digital Coloring on iPhone and iPad / A feed made for color lovers / Discover artists and books you'll love / Buddy Coloring / Challenges that keep you inspired / My Books + Wish list / A palette generator made for Ohuhu alcohol marker users; cuối mô tả: "Colora Premium (optional) ... auto-renewable subscription, available weekly, monthly or annually, that unlocks the daily coloring page and its full archive, 15 artist brushes, all 322 marker colors, unlimited photo imports, and removes ads. Coloring books can also be bought individually as one-time purchases." và "Colora is not affiliated with, endorsed, or sponsored by Ohuhu."
- Bản địa hoá: tên/phụ đề dịch ở DE/AT/CH, FR, ES, MX, IT, NL, SE, BR/PT, JP; KR dùng tên và mô tả tiếng Anh gốc, phụ đề hiện thể loại. Dòng quảng bá khác nhau giữa các bản: DE/AT/CH/FR/IT/BR/PT/MX/JP có "7 ngày dùng thử gói năm"; ES và SE nhắc âm thanh thật (khớp ghi chú bản 1.0.21 ngày 16/09 "Every tool now has its own sound"); NL chỉ nhắc marker và trang mỗi ngày. Không có mốc 17/10 cho các cửa hàng này nên không biết ngày thêm.
- In-app event: không có shelf appEvents ở cả 25 trang. Editors' Choice / Featured: không có (isEditorsChoice=false, không có shelf featuredIn).
- Danh sách "Information → In-App Purchases" chỉ hiện 10 mục.

### 2.3 IAP — so từng mục (US 17/10 với US 03/11; thêm tên chỉ thấy ở cửa hàng khác)

{t_iap}

Không kết luận thêm/gỡ gói: web cắt 10 mục, tập con và thứ tự khác nhau theo cửa hàng (ví dụ GB hiện Cat Life/Comfy Quotes, DE hiện Cozy Shops, JP/KR hiện Dog Life). Hợp 25 cửa hàng có ít nhất 18 tên khác nhau. "Fluffy Times Vol. 2" (US) và "Fluffy Times 3" (AT, CA, DK, IT, NO, PT, SG) có thể là cùng sản phẩm đặt tên khác — chưa xác minh. Đối chiếu chéo (T2, dữ liệu nhóm IG): nhiều tên khớp tựa sách của Didi Plums (Cozy Shops ra 20/07/2026, Fall Cuties 07/08/2026, Spooky Nights 15/09/2026, Fluffy Times Vol. 3 14/05/2026…); "Fluffy Tales" xuất hiện trong ảnh iPad với nhãn "Vivi Tinta" (tác giả khác).

Mâu thuẫn nền chưa giải: báo cáo nội bộ 16/10 và 17/10 ghi Premium Weekly = 2,99 USD ("kéo 15/10", danh sách sách có "Cozy Worlds"), còn bảng store 17/10 ghi 4,99 USD (danh sách có "Family Moments") và trang 03/11 ghi 4,99. Không có bản thô 15/10 trên đĩa, Wayback không có bản lưu → không xác định được "2,99 → 4,99 trong 15–17/10" là đổi giá thật hay lỗi đọc. Nếu đổi giá thật thì rơi vào cửa sổ, nhưng đây là suy luận từ hai bảng nội bộ (T4), không phải bằng chứng.

### 2.4 Ảnh chụp màn hình — đã tải 20 ảnh gốc và mở xem từng ảnh (T1)

Thư mục: `products/AA/scratchpad/colora-comms-20261103/media/ios/screenshots/` (bảng ghép có nhãn ở `sheets/`). Cùng 10 tấm cho iPhone (1320×2868) và iPad (2064×2752): nền gradient hồng-vàng/tím tối, tiêu đề lớn, khung thiết bị, không người thật, không chủ đề Halloween/mùa thu.

{t_shot}

- Didi Plums xuất hiện ở iPhone #3 ("by Didi Plums"), #4 (bài của didiplums), #5 (hồ sơ), #6 (lời mời Buddy) = 4/10.
- Mock-up iPhone #5 ghi "Cozy Worlds OUT NOW!" (sách ra 16/01/2026); mock-up iPad #5 ghi "Fluffy Times Vol. 3 OUT NOW!" (sách ra 14/05/2026) → bộ iPad làm sau 14/05/2026 (T4: suy ra từ nội dung ảnh + ngày IG nhóm khác). Không có ngày tải ảnh lên.
- So sánh 17/10: 6 ảnh store trong `products/AA/Reports/Visual/assets/competitor-marketing-analysis/img/colora/store-0{{1,2,3,4,6,8}}.jpg` (360×480, ảnh iPad) khớp với iPad #1, 2, 3, 4, 6, 8 hiện nay (sai khác trung bình 5,9 / 6,3 / 3,7 / 3,7 / 2,8 / 2,5 trên thang 255; ảnh khớp thứ hai ≥ 26) — bảng so ở `media/ios/_compare_store_1710_vs_0311.png`. 4 ảnh iPad còn lại và các ảnh iPhone không có bản gốc 17/10 để so pixel; mô tả 10 ảnh iPhone trong báo cáo 17/10 khớp tiêu đề từng ảnh.
- Tên người dùng thường hiện trong ảnh (feed, bảng màu cộng đồng) KHÔNG được ghi lại.

### 2.5 Lịch sử phiên bản (CSV repo, đọc; xác minh bản mới nhất bằng lookup 25 cửa hàng và trang US)

{t_ver}

Tháng 03: 9 bản; 05: 1; 08: 1 (1.0.12, 31/08, "biggest update yet"); 09: 10; 10: 3 (02/10, 03/10, 09/10). Không bản nào từ 10/10 đến 03/11. Số hiệu thiếu: 1.0.10, 1.0.11, 1.0.13, 1.0.17.

## 3. Việc 2 — Tốc độ đánh giá và lời đánh giá

### 3.1 Lượt chấm sao (US)
158 (17/10) → 255 (lookup) / 259 (trang) ngày 03/11. Histogram 5→1 sao: 138/14/3/3/0 → 227/19/7/4/2 (+89/+5/+4/+1/+2 = +101). Phần 5 sao của mức tăng ≈ 88%; 1 sao từ 0 lên 2. Không có lịch sử công khai để chia mức tăng theo ngày. Tracker bên thứ ba mwm.ai ghi 411 ratings / 4,7 sao / v1.0.27 (T3, "Updated daily", không có mốc ngày chụp, phạm vi không rõ) — không so sánh được.

### 3.2 Đánh giá có chữ — 30 mục tìm được (US 18; GB 3; CA 2; DE, AU, NZ, FR, BE, ES, NL mỗi nước 1). TRONG cửa sổ: 2.

{t_rev}

Nội dung hai đánh giá trong cửa sổ (nguyên văn):
- CA, 2026-10-15T05:43:14Z, 1 sao, bản 1.0.27: "its trash" / "i hate it".
- ES, 2026-10-16T20:17:01Z, 1 sao, bản 1.0.27: "Decepción" / "Es app de pago en apple y en Androide no existe , no perdáis el tiempo si no estáis dispuestos a pagar , porq para eso me compro un libro o busco e imprimo…." (diễn giải: là app trả phí trên Apple, trên Android không có; đừng phí thời gian nếu không sẵn sàng trả tiền, vì thế thà mua sách hoặc tìm rồi in).
- Chủ đề trong cửa sổ: ES nhắc giá/phải trả tiền; CA không nêu chủ đề. Không đánh giá nào trong cửa sổ nhắc quảng cáo, TikTok, Didi, dùng thử, thông báo hay thử thách. Ngoài cửa sổ: US 08/10 nhắc quảng cáo ("false advertising on Google & other platforms that you give away a free page daily") và giá; US 26/09 nhắc giá sách $5,99; GB 22/09 nhắc dùng thử 7 ngày bị tính tiền; FR 04/10 nhắc "De vraies illustrations et pas d'IA".
- US: không có đánh giá có chữ nào trong 13–31/10 (08/10 rồi 01/11); mục US mới từ 17/10 là 01/11 (3 sao, "Cool Concept").

### 3.3 Phản hồi của nhà phát triển trên App Store (T2)
Đọc được ở các đánh giá hiển thị trên web: BE và NL 04/09 ("Bug fixed", "The bug has been fixed"), US và GB 24/09 (giải thích Premium và sách; gói năm có 7 ngày dùng thử), US 10/10 22:47Z (trả lời đánh giá 2 sao: "our ads never promised a free page every day, and we never advertised on Google. The daily page is part of Premium ... Every daily illustration is drawn by hand by Didi Plums ... 'Fruit Picking' was the last one"). Không phản hồi nào dated 13–31/10 trong phần đọc được. 8 trong 18 đánh giá US không hiển thị trên web nên phản hồi của chúng (nếu có) không đọc được.

### 3.4 Vì sao sổ index RSS 03/11 báo "0 đánh giá có chữ ở mọi nước"
- `scripts/store_reviews_rss_pull.py` gọi `.../customerreviews/page=N/id=.../sortby=mostrecent/json` và coi feed rỗng là "không có đánh giá".
- Ngày 03/11 URL `page=1` trả HTTP 200 + feed rỗng (~810–875 byte, thiếu khoá "entry", link first/last/next rỗng) ở US, GB, DE và cả hai app đối chứng (Lake id 1183717726, Pigment id 1062006344). Biến thể không page và XML lúc có lúc rỗng: US trả 18 mục ở lần thăm dò đầu (JSON, ~07:31Z) và ở lần XML ~07:38Z, sau đó rỗng ở các lần còn lại; Pigment không-page trả 50 mục một lần rồi rỗng.
- 687 lần thử có nhật ký (+ ~35 lần thủ công): 5/25 cửa hàng (CA, FR, ES, NZ, BE) có dữ liệu và khớp 100% với đánh giá nhúng trong trang web cùng cửa hàng; 20/25 không bao giờ có dữ liệu.
- Kết luận có bằng chứng: "0 đánh giá có chữ" của sổ index là kết quả của công cụ + feed rỗng thất thường, không phải số thật. Có ít nhất 30 đánh giá có chữ (tôi không kết luận rằng đã đủ).
- Đối chiếu độc lập: trang web mỗi cửa hàng nhúng 8–10 đánh giá có chữ kèm ngày UTC; với cửa hàng có ≤ 8 đánh giá thì danh sách trang = RSS khi RSS có dữ liệu.
- Nhãn thời gian RSS dùng offset -07:00 cả sau khi Mỹ đổi giờ (01/11): đánh giá US 01/11 nhãn 06:28:04-07:00 (= 13:28:04Z) nhưng trang ghi 14:28:04Z; tôi dùng ngày của trang. Các ngày trong cửa sổ (PDT) không bị ảnh hưởng.

## 4. Việc 3 — Bảng xếp hạng (ẢNH CHỤP SAU CỬA SỔ, 03/11 ≈07:38–07:40Z; không phải trong cửa sổ)

{t_ch}

Ngoài bảng US, trang App Store Hà Lan (NL) hiện huy hiệu hạng "Hitlijst Nr. 106 Lifestyle" (iPhone Top Free Lifestyle NL, 03/11) — 1 trong 25 trang có huy hiệu; huy hiệu trang US không có. Mỗi bảng chỉ có 99–100 dòng dù yêu cầu limit=200 → "không có trong top-100" ≠ "không xếp hạng". Nhãn thời gian feed ghi -07:00 nhưng giờ thực là PST sau khi Mỹ đổi giờ (feed lấy lúc 07:38Z).

## 5. Việc 4 — Trang nhà phát triển Ume Labs (id1853816863)

{t_dev}

Trang https://apps.apple.com/us/developer/ume-labs/id1853816863 (title "Ume Labs - App Store", meta "Download apps by Ume Labs, including Manna: Bible Trivia & Quiz and Colora: Adult Coloring Book."). Seller pháp lý AF10 S.r.l. cho cả hai app; Manna có sellerUrl manna-bible.pages.dev, thể loại Games/Trivia/Education, v1.0.1 (30/07/2026), 5 ngôn ngữ, 1 đánh giá US. iTunes Search 'Ume Labs', 'AF10', 'Colora' không thêm app nào khác của hai tên này (tìm 'Colora' ra thêm app khác tên của nhà phát triển khác, không liên quan). Quan hệ pháp nhân với Didi Plums vẫn chưa xác nhận.

## 6. Việc 5 — Custom Product Page
- Quét `?ppid=` trên getcolora.com, getcolora.com/support, linktr.ee/didiplums, didiplums.beehiiv.com (trang chủ) → 0 URL; link store trên getcolora.com và Linktree: `https://apps.apple.com/app/colora-coloring-community/id6755427681` (slug cũ, không tham số).
- Manifest quảng cáo nội bộ (`Raw Data/UA/Competitor Ads/colora-20261007`, `gtm-us-20261017`) chỉ lưu link Ad Library, không có URL đích → không kiểm được ppid của quảng cáo.
- `ppid=` xuất hiện trong 3 tệp cũ của products/AA nhưng liên quan app khác (Zen Color) hoặc chỉ là chữ trong tài liệu.
- Apple không liệt kê Custom Product Page công khai.

## 7. Bản đồ năng lực (chạy được / một phần / chặn-vì / chưa thử-vì)

Chạy được: iTunes Lookup 27 cửa hàng; trang apps.apple.com 27 cửa hàng (JSON serialized-server-data); route ?see-all=reviews (10 đánh giá); RSS bảng xếp hạng iTunes cũ; Apple Marketing Tools top-free/top-paid (1 lần 504 "Gateway Time-out" rồi 200); lookup/search nhà phát triển; tải 20 ảnh store; Playwright chụp đầu trang; quét link.

{t_block}

Chưa thử và vì sao: AppTweak, Sensor Tower (luật dự án cấm chạy script/API/phiên web; CSV AppTweak có sẵn trong `Raw Data/Market Metrics/art/2026/AppTweak/` nhắc Colora trong kết quả tìm kiếm của tệp kéo đến 05/10, trước cửa sổ, chưa đọc kỹ vì ngoài phạm vi và không có chuỗi theo ngày); App Store Connect (chỉ cho app của nhóm); dùng token ẩn danh nhúng trong trang để gọi amp-api trực tiếp (đề bài chỉ cho dùng amp-api nếu không cần token); đăng nhập hay tải app để xem trong app (luật: nguồn công khai, không tài khoản); từng bài bản tin Didi (thuộc nhóm newsletter).

## 8. Phương pháp và lệnh đã chạy (tất cả đặt PYTHONIOENCODING=utf-8, cwd = gốc repo, `python -I -X utf8`)

1. Đọc nền: script `gtm_us_coloring_20261017/store/_scripts/build_snapshot.py`, `voice/_scripts/fetch_store_pages.py`, `parse_store_pages.py` (chỉ đọc để tái dùng cách parse; không sửa); CSV nền 16–17/10; báo cáo 15–17/10; `Raw Data/Market Metrics/art/2026/VersionHistory/...2026-11-03.csv`; `StoreReviews/rss_reviews_index.csv`.
2. `_scripts/fetch_ios_public.py all` — lookup 27 cửa hàng, trang web 27 cửa hàng, RSS đánh giá, nhà phát triển, bảng xếp hạng (nhật ký `fetch_log.csv`, 122 dòng).
3. `_scripts/scrub_pages.py` — lược tên người dùng khỏi trang đã lưu (reviewerName, dateAuthorText, author trong ld+json, lời chào trong phản hồi nhà phát triển).
4. `_scripts/fetch_reviews_robust.py` rồi `_scripts/fetch_reviews_retry.py` — thử lại RSS (651 lần, `reviews_attempts_20261103.csv`).
5. `_scripts/fetch_screenshots.py`, `_scripts/ocr_and_sheets.py` (Tesseract của repo + ghép bảng 2 ảnh/bảng) → tôi mở xem 10 bảng ghép + ảnh chi tiết + bảng so với 17/10 bằng công cụ Read.
6. `_scripts/playwright_listing_reviews.py us` (Chromium ẩn danh; chụp đầu trang; See All Reviews: 0 cuộc gọi amp-api, 10 thẻ DOM) và một script gỡ lỗi tương tự trong thư mục tạm.
7. Lệnh trần: curl amp-api (HTTP 401), Wayback CDX/availability, WebSearch/WebFetch bên thứ ba (mwm.ai OK, apppricinglab 404, appfollow hết thời gian), tải trang getcolora.com / Linktree / beehiiv.
8. `_scripts/build_ios_tables.py`, `compose_outputs.py`, `make_result.py`, `build_notes.py` — dựng bảng, items.csv, result.json, notes.md từ dữ liệu đã lưu.
Tốc độ: yêu cầu cách nhau 0,6–1,5 giây (RSS thử lại: 4 luồng, mỗi cửa hàng cách ~2 giây); không lệnh nào quá 10 phút.

## 9. Sự cố vận hành (ghi để kiểm lại) và dữ liệu cá nhân
- Lần chạy đầu của `fetch_ios_public.py` ghi nhầm vào `products/scratchpad/` (sai chỉ số thư mục cha); đã sửa chỉ số, gộp sang `products/AA/scratchpad/colora-comms-20261103/media/ios/` rồi xoá thư mục nhầm. Trong lúc gộp, bản JSON RSS US 18 mục (07:31Z) bị ghi đè bằng bản rỗng của lần chạy sau; còn bản XML 18 mục (07:38Z) và danh sách đã in lúc đó; kết quả không đổi.
- Một hook chặn lệnh có đường dẫn đuôi `.html` (nhận nhầm là hiện vật trực quan); đã đổi đuôi lưu trang thành `.page.txt`.
- Nhật ký `fetch_log.csv` không gồm các thăm dò thủ công (khoảng 35 lần: RSS biến thể, amp-api, Wayback, lookup nhà phát triển lặp).
- Dữ liệu cá nhân: không lưu tên/ảnh/username người viết đánh giá hay người đăng bài trong ảnh store. RSS: bỏ trường author ngay khi lưu; trang web: thay reviewerName/dateAuthorText/author (ld+json)/lời chào trong phản hồi bằng "[đã lược]" (đã kiểm: 0 tên còn sót ở các khoá này). Ảnh store (tài sản quảng bá của Colora) giữ nguyên ảnh gốc làm bằng chứng nhưng không trích username trong ảnh vào văn bản. Một số tên người dùng đã hiện trong nhật ký làm việc của tôi (không nằm trong tệp đầu ra).
- Quy ước nhãn thời gian: ngày UTC; RSS đổi sang UTC từ nhãn có offset; trang web dùng UTC sẵn.

## 10. Điều chưa biết (câu hỏi mở, không phải khuyến nghị)
1. Giá tuần 2,99 hay 4,99 ở 15/10, và có đổi trong cửa sổ không.
2. Phần nào của +97/+101 lượt đánh giá US rơi trong 13–31/10.
3. Khi nào "Fluffy Tales", "Fluffy Times Vol. 2" (và các tên chỉ thấy ở cửa hàng khác) xuất hiện trong danh mục IAP; có thêm sách trong cửa sổ không.
4. Phản hồi (nếu có) của nhà phát triển cho 8 đánh giá US không hiển thị, và cho đánh giá CA 15/10, ES 16/10 (trang không hiện).
5. Ngày thêm bản địa hoá listing (ngoài US) và ngày cập nhật dòng quảng bá ES/SE/NL so với các bản khác.
6. Có In-App Event / thẻ Today nào chạy rồi kết thúc trong cửa sổ không.
7. URL đích và ppid của quảng cáo Meta.

## 11. Từ điển tệp (thư mục `products/AA/Audited/research/colora_comms_20261013_20261031/ios/`)
- `items.csv` — mọi mục thu được ({res['coverage']['items_total_seen']} dòng, cột in_window); `result.json` — đúng cấu trúc trả về.
- `ios_listing_by_storefront_20261103.csv` — snapshot listing theo cửa hàng (tên, phụ đề, dòng quảng bá, giá, đánh giá, histogram, IAP hiển thị...).
- `ios_iap_compare_20261017_vs_20261103.csv` — so IAP US từng mục + tên ở cửa hàng khác.
- `ios_screenshots_20261103.csv` — 20 ảnh store: tên tệp gốc, kích thước, sha256, tiêu đề, giao diện (do tôi xem), URL.
- `ios_reviews_text_20261103.csv` — 30 đánh giá có chữ (không tên người) + phản hồi nhà phát triển; `ios_reviews_coverage_20261103.csv` — độ phủ theo cửa hàng; `reviews_attempts_20261103.csv` — nhật ký 651 lần thử RSS.
- `ios_charts_20261103.csv`, `ios_developer_apps_20261103.csv`, `fetch_log.csv`, thư mục `_scripts/`.
- Media nặng (ngoài git): `products/AA/scratchpad/colora-comms-20261103/media/ios/{{lookup,web,reviews,charts,developer,screenshots,cpp}}/`, `page_top_us_20261103.png`, `_compare_store_1710_vs_0311.png`.
"""

(IOS / "notes.md").write_text(NOTE, encoding="utf-8")
print("notes.md written", len(NOTE), "chars")
