"""Ghép items.csv (MỌI mục thu được) và result.json (đúng cấu trúc trả về) cho kênh iOS App Store của Colora.
Đọc các bảng ios_*_20261103.csv đã dựng + CSV version history ở Raw Data; nội dung trích (đánh giá, ghi chú phiên bản) lấy từ tệp, không gõ tay.
usage: python -I -X utf8 compose_outputs.py
"""
import csv
import datetime as dt
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
IOS = HERE.parent
AA = HERE.parents[4]
REPO = HERE.parents[6]
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "ios"
VH = REPO / "Raw Data" / "Market Metrics" / "art" / "2026" / "VersionHistory" / "ios_versionHistory_6755427681_us_2026-11-03.csv"
APP = "6755427681"
WIN_START = dt.datetime(2026, 10, 13, tzinfo=dt.timezone.utc)
WIN_END = dt.datetime(2026, 10, 31, 23, 59, 59, tzinfo=dt.timezone.utc)


def rel(p):
    return str(Path(p).resolve().relative_to(REPO)).replace("\\", "/")


def abs_(p):
    return str(Path(p).resolve()).replace("\\", "/")


# ---------------------------------------------------------------- nguồn
def read_csv(p):
    return list(csv.DictReader(Path(p).open(encoding="utf-8-sig")))


versions = read_csv(VH)
reviews = read_csv(IOS / "ios_reviews_text_20261103.csv")
rev_by_id = {(r["storefront"], r["review_id"]): r for r in reviews}


def canon(cc):
    t = (MEDIA / "web" / f"id{APP}_{cc}.page.txt").read_text(encoding="utf-8", errors="replace")
    m = re.search(r'"canonicalURL"\s*:\s*"([^"]+)"', t)
    return m.group(1) if m else f"https://apps.apple.com/{cc}/app/id{APP}"


P_WEB = lambda cc: rel(MEDIA / "web" / f"id{APP}_{cc}.page.txt")  # noqa: E731
P_REV = rel(IOS / "ios_reviews_text_20261103.csv")
P_VH = rel(VH)
P_LIST = rel(IOS / "ios_listing_by_storefront_20261103.csv")
P_IAP = rel(IOS / "ios_iap_compare_20261017_vs_20261103.csv")
P_SS = rel(IOS / "ios_screenshots_20261103.csv")
P_CH = rel(IOS / "ios_charts_20261103.csv")
P_DEV = rel(IOS / "ios_developer_apps_20261103.csv")
P_COV = rel(IOS / "ios_reviews_coverage_20261103.csv")
P_LOOK = lambda cc: rel(MEDIA / "lookup" / f"lookup_{cc}.json")  # noqa: E731


READ_TIME = dt.datetime(2026, 11, 3, 7, 35, 0, tzinfo=dt.timezone.utc)   # giờ kéo trang US (nhật ký fetch_log.csv)


def days_before_start(d):
    return (WIN_START - d).total_seconds() / 86400


def vn(x):
    """số thập phân kiểu Việt (dấu phẩy)"""
    return f"{x:.1f}".replace(".", ",")


def parse_utc(s):
    return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)


def in_win(s):
    d = parse_utc(s)
    return WIN_START <= d <= WIN_END


def boundary(s):
    d = parse_utc(s)
    return min(abs((d - WIN_START).total_seconds()), abs((d - WIN_END).total_seconds())) <= 12 * 3600


def review_item(iid, cc, rid, summary, note, extra_evidence=()):
    r = rev_by_id[(cc, rid)]
    txt = f"{r['title']} | {r['content']}"
    d = parse_utc(r["date_utc"])
    age = int((READ_TIME - d).total_seconds() // 86400)
    return {
        "id": iid, "date_utc": r["date_utc"], "in_window": in_win(r["date_utc"]), "kind": "other",
        "url": canon(cc), "summary": summary, "text_seen": txt[:330],
        "metrics": f"{r['rating']} sao; bản app {r['app_version'] or 'không rõ (chỉ trang web, không có trường phiên bản)'}; đọc 03/11 (mục {age} ngày tuổi)" + (f"; cách mốc đầu cửa sổ {vn(days_before_start(d))} ngày" if d < WIN_START else "") + f"; id đánh giá {rid}; nguồn {r['sources']}",
        "mentions_colora": "yes", "cta_offer": "", "tier": "T2", "boundary_flag": boundary(r["date_utc"]),
        "date_basis": "ngày đăng/sửa đánh giá (trang App Store, JSON UTC; RSS khớp)",
        "evidence_paths": [P_REV, P_WEB(cc)] + list(extra_evidence),
        "note": note,
    }


def release_item(iid, v, extra_note=""):
    d = v["release_date"]
    parse = parse_utc(d)
    return {
        "id": iid, "date_utc": d, "in_window": in_win(d), "kind": "store_release",
        "url": canon("us"), "summary": f"Bản iOS {v['version']} phát hành lên App Store.",
        "text_seen": (v["release_notes"] or "").replace("\n", " / ")[:700],
        "metrics": f"cách mốc đầu cửa sổ (13/10 00:00Z) {vn(days_before_start(parse))} ngày; bản mới nhất tại ngày đọc 03/11" if v["version"] == "1.0.27" else f"cách mốc đầu cửa sổ {vn(days_before_start(parse))} ngày",
        "mentions_colora": "yes", "cta_offer": "", "tier": "T2", "boundary_flag": boundary(d),
        "date_basis": "ngày phát hành (trang App Store, lịch sử phiên bản)",
        "evidence_paths": [P_VH, P_WEB("us"), P_LOOK("us")],
        "note": extra_note or "Neo trước cửa sổ: không có bản nào từ 10/10 đến 03/11.",
    }


def devresp_item(iid, cc, rid, summary, note):
    r = rev_by_id[(cc, rid)]
    d = r["dev_response_date_utc"]
    parsed = parse_utc(d)
    return {
        "id": iid, "date_utc": d, "in_window": in_win(d), "kind": "other", "url": canon(cc),
        "summary": summary, "text_seen": r["dev_response_text"][:380],
        "metrics": f"phản hồi cho đánh giá {r['rating']} sao (id {rid}); cách mốc đầu cửa sổ {vn(days_before_start(parsed))} ngày; đọc 03/11",
        "mentions_colora": "yes", "cta_offer": "", "tier": "T2", "boundary_flag": boundary(d),
        "date_basis": "ngày đăng phản hồi của nhà phát triển (trang App Store, JSON UTC)",
        "evidence_paths": [P_REV, rel(MEDIA / "web" / (f"id{APP}_us_seeall_reviews.page.txt" if cc == "us" else f"id{APP}_{cc}.page.txt"))],
        "note": note,
    }


items = []   # result.json items (tập thu gọn)
full = []    # items.csv (tất cả)

# --- trong cửa sổ
items.append(review_item(
    "ios-01", "ca", "14668298647",
    "Đánh giá 1 sao của người dùng cửa hàng Canada (bản 1.0.27), nội dung ngắn 'i hate it'; trang không hiện phản hồi của nhà phát triển.",
    "Đánh giá do người dùng viết, không phải truyền thông của Colora; một mẫu, không suy ra xu hướng. RSS và trang web khớp id/ngày/sao."))
items.append(review_item(
    "ios-02", "es", "14674780809",
    "Đánh giá 1 sao ở cửa hàng Tây Ban Nha (bản 1.0.27): chê phải trả tiền ('app de pago'), cho rằng thà mua sách rồi in; trang không hiện phản hồi của nhà phát triển.",
    "Người viết nói app 'en Androide no existe' — khẳng định của người dùng, chưa đối chiếu với kênh Android (không thuộc phạm vi nhóm iOS). Một mẫu."))

# --- neo trước cửa sổ: phiên bản
for i, ver in enumerate(("1.0.27", "1.0.26", "1.0.25")):
    v = next(x for x in versions if x["version"] == ver)
    items.append(release_item(f"ios-{3 + i:02d}", v))

# --- neo trước cửa sổ: phản hồi nhà phát triển
items.append(devresp_item(
    "ios-06", "us", "14643023027",
    "Colora (nhà phát triển) trả lời công khai đánh giá 2 sao ngày 08/10: khẳng định quảng cáo 'never promised a free page every day', 'never advertised on Google', trang hằng ngày thuộc Premium, mỗi trang do Didi Plums vẽ tay, ngoài 20 trang đầu còn trang miễn phí mới ('Fruit Picking' là trang gần nhất).",
    "Neo trước cửa sổ. Cho thấy đội app trả lời đánh giá trên App Store; không thấy phản hồi nào dated trong 13–31/10 trong số đánh giá hiển thị trên web. Lời người dùng 'false advertising on Google & other platforms' là ý kiến của họ (T3), phản hồi của hãng là T2."))
items.append(devresp_item(
    "ios-07", "us", "14595339093",
    "Phản hồi của nhà phát triển cho đánh giá 3 sao: Premium và sách tách biệt, sách là tựa của Didi Plums bán lẻ một lần có trang mẫu miễn phí, Premium = trang mỗi ngày (365/năm) + kho + cọ + bảng màu + không quảng cáo.",
    "Neo trước cửa sổ. Đánh giá gốc được người viết sửa lại ngày 26/09 sau phản hồi."))
items.append(devresp_item(
    "ios-08", "gb", "14581303466",
    "Phản hồi của nhà phát triển (cửa hàng Anh) cho đánh giá 2 sao: gói năm có 7 ngày dùng thử, gói tuần/tháng tính tiền ngay; hướng dẫn huỷ qua Settings → Subscriptions; mời liên hệ Profile → Help.",
    "Neo trước cửa sổ. Lời chào chứa tên người dùng đã bị lược trong tệp lưu."))

# --- neo trước cửa sổ: đánh giá có chữ
items.append(review_item(
    "ios-09", "us", "14643023027",
    "Đánh giá 2 sao (Mỹ, bản 1.0.26) chê 20 trang miễn phí không xoay và trang mới mỗi ngày chỉ có khi trả tiền, so với Lake, nhắc 'false advertising on Google & other platforms that you give away a free page daily'.",
    "Neo trước cửa sổ. Có phản hồi của nhà phát triển ngày 10/10 (ios-06). Nội dung về quảng cáo là nhận xét của người dùng (T3), không chứng minh quảng cáo nói gì."))
items.append(review_item(
    "ios-10", "us", "14637097802",
    "Đánh giá 5 sao ngắn (Mỹ, bản 1.0.26), nhấn 'NO limits'.", "Neo trước cửa sổ."))
items.append(review_item(
    "ios-11", "us", "14632455155",
    "Đánh giá 4 sao (Mỹ, bản 1.0.26) báo bộ chọn màu không hoạt động.", "Neo trước cửa sổ. Bản 1.0.27 (09/10) thêm bảng màu mới có hue ring/eyedropper — thứ tự thời gian khớp nhưng KHÔNG chứng minh nhân quả (T4)."))

# --- ảnh chụp sau cửa sổ (ngày quan sát 03/11)
snap = dict(in_window=False, kind="profile_snapshot", mentions_colora="yes", boundary_flag=False,
            date_basis="ngày quan sát đầu tiên (ảnh chụp 03/11, sau cửa sổ)", date_utc="2026-11-03")
items.append({**snap, "id": "ios-12", "url": canon("us"),
              "summary": "Ảnh chụp listing iOS US ngày 03/11: tên, phụ đề, dòng quảng bá, giá, thang giá thuê bao và số đánh giá — tên, phụ đề và dòng quảng bá giống lần kéo 13–16/10 (không đổi).",
              "text_seen": "Colora: Adult Coloring Book | Cozy Pages, Real Marker Feel | Free · In-App Purchases | 259 Ratings 4.8 | Age Rating 13+ | Lifestyle | Ume Labs | EN + 8 More | 114 MB | dòng đầu mô tả: \"New: color cozy pages right in Colora, on iPhone and iPad. Realistic alcohol markers, a fresh page every day, and a 7-day free trial on the annual plan.\" | tiếp theo: \"Colora is the social app for color lovers.\"",
              "metrics": "259 ratings (trang) / 255 (lookup), điểm 4,8 — đọc 03/11 07:35Z; thể loại phụ Social Networking; 9 ngôn ngữ; iOS 17.0+",
              "cta_offer": "Tải miễn phí; Premium Annual $39,99 có 7 ngày dùng thử; Weekly $4,99; Monthly $9,99; sách $5,99/cuốn",
              "tier": "T1",
              "evidence_paths": [rel(MEDIA / "page_top_us_20261103.png"), P_WEB("us"), P_LOOK("us")],
              "note": "T1 cho phần đã nhìn thấy trên ảnh chụp trang (tên, phụ đề, điểm, thể loại); phần còn lại T2. Mốc 17/10 chỉ có bản trích trong báo cáo, không có bản thô → so sánh theo trích dẫn."})
items.append({**snap, "id": "ios-13", "url": canon("us"),
              "summary": "Danh sách mua trong app hiển thị trên trang US 03/11 (tối đa 10 SKU): giá Premium và sách giữ nguyên so với bảng 17/10; xuất hiện 'Fluffy Tales' và 'Fluffy Times Vol. 2', không còn hiện 'Cozy Shops' và 'Family Moments' (cả hai vẫn thấy ở cửa hàng khác).",
              "text_seen": "Premium Annual=$39.99 ; Premium Weekly=$4.99 ; Premium Monthly=$9.99 ; Spooky Nights=$5.99 ; Spooky Days=$5.99 ; Fall Cuties=$5.99 ; Cozy Hygge=$5.99 ; Fluffy Tales=$5.99 ; Fluffy Hygge=$5.99 ; Fluffy Times Vol. 2=$5.99",
              "metrics": "10 SKU hiển thị; gộp 25 cửa hàng thấy 18 tên khác nhau (3 Premium + 15 sách; 'Fluffy Times Vol. 2' ở US và 'Fluffy Times 3' ở nước khác chưa rõ cùng sản phẩm)",
              "cta_offer": "Premium Annual $39,99 (7 ngày dùng thử), Weekly $4,99, Monthly $9,99; sách $5,99",
              "tier": "T2",
              "evidence_paths": [P_IAP, P_WEB("us"), P_LIST],
              "note": "Danh sách web bị cắt 10 mục, tập con và thứ tự khác nhau theo cửa hàng → KHÔNG kết luận gói được thêm/gỡ. Nền 17/10: Weekly $4,99 (bảng store) nhưng báo cáo nội bộ 17/10 ghi $2,99 ('kéo 15/10') — mâu thuẫn chưa giải được, không có bản thô 15/10."})
items.append({**snap, "id": "ios-14", "url": canon("us"),
              "summary": "20 ảnh store (iPhone 10 + iPad 10) tải ở độ phân giải gốc và đã mở xem từng ảnh: cùng 10 tấm cho hai thiết bị, tiêu đề đen/trắng trên nền gradient, không có chủ đề Halloween/mùa thu; Didi Plums xuất hiện ở 4/10 ảnh iPhone. Sáu ảnh iPad (01, 02, 03, 04, 06, 08) trùng khớp hình với ảnh store trong báo cáo 17/10 (chỉ khác độ nén JPEG).",
              "text_seen": "1 \"Your creative break, anywhere.\" · 2 \"Color like a real artist. It's easy.\" · 3 \"A fresh cozy page every day.\" · 4 \"Share your favorite creations.\" · 5 \"Find color people to follow.\" · 6 \"Have more fun with your buddies.\" · 7 \"Jump into monthly prompts.\" · 8 \"Build a palette in seconds.\" · 9 \"Pick every shade by hand.\" · 10 \"Save palettes worth keeping.\"",
              "metrics": "so pixel 6 ảnh iPad với bản 17/10: sai khác trung bình 2,5–6,3 (thang 255) so với ≥ 26 với ảnh khác; iPhone 1320×2868, iPad 2064×2752",
              "cta_offer": "", "tier": "T1",
              "evidence_paths": [P_SS, rel(MEDIA / "_compare_store_1710_vs_0311.png"), "products/AA/Raw Data/Social Data/Graph Voice/competitor_media_20261103.csv"],
              "note": "Mock-up iPhone nhắc 'Cozy Worlds OUT NOW!' (sách ra 16/01/2026 theo IG Didi); mock-up iPad nhắc 'Fluffy Times Vol. 3 OUT NOW!' (sách ra 14/05/2026) → bộ iPad làm sau 14/05/2026 (T4, suy ra từ nội dung ảnh + ngày IG). Không có ngày tải lên của ảnh. Tên người dùng thường trong ảnh không ghi lại."})
items.append({**snap, "id": "ios-15", "url": canon("de"),
              "summary": "Listing bản địa hoá ở 25/27 cửa hàng (IN và ZA không có app): tên và phụ đề dịch sang DE/FR/ES/IT/NL/SV/PT/JA; dòng quảng bá đầu mô tả khác nhau giữa các bản (nhiều bản nêu '7 ngày dùng thử gói năm', ES/SV nêu âm thanh thật, NL chỉ nêu marker + trang mỗi ngày), KR dùng mô tả tiếng Anh gốc.",
              "text_seen": "DE: \"Colora: Ausmalbilder & Malen\" / \"Digital zeichnen & gemeinsam\" · FR: \"Colora: Coloriage Adulte\" / \"Dessin numérique & Communauté\" · ES: \"Colora: Libro para Colorear\" / \"Dibujos, Rotuladores Realistas\" · MX: \"Colora: Dibujar y Colorear\" / \"Arte Digital y Comunidad\" · IT: \"Colora: Disegni da Colorare\" / \"Antistress, Arte & Community\" · NL: \"Colora: Kleurboek Volwassenen\" / \"Kleurplaten, echt markergevoel\" · SE: \"Colora: Målarbok för vuxna\" / \"Mysiga sidor, äkta tuschkänsla\" · BR/PT: \"Colora: Desenhar e Colorir\" / \"Arte Digital & Comunidade\" · JP: \"Colora: 大人の塗り絵・ぬりえ\" / \"癒しの色塗り・作品をシェア\"",
              "metrics": "25 cửa hàng có app; 9 ngôn ngữ app; phiên bản 1.0.27 (09/10) ở cả 25 cửa hàng",
              "cta_offer": "", "tier": "T2",
              "evidence_paths": [P_LIST, P_WEB("de"), P_WEB("es"), P_WEB("kr")],
              "note": "Chỉ có mốc 17/10 cho US → không biết bản địa hoá thêm khi nào (v1.0.16 07/09 và 1.0.18 08/09 'Colora now speaks your language' thêm 8 ngôn ngữ trong app; ngày listing dịch chưa xác định)."})
items.append({**snap, "id": "ios-16", "url": canon("us"),
              "summary": "Số lượt đánh giá (chấm sao) ngày 03/11: US 255 (lookup) / 259 (trang web) so với 158 ngày 17/10, histogram 5→1 sao 227/19/7/4/2 (17/10: 138/14/3/3/0); 24 cửa hàng còn lại cộng 240; chỉ 18 đánh giá có chữ ở US.",
              "text_seen": "", "metrics": "US +97 (lookup) / +101 (trang) trong 17 ngày 17/10→03/11: 5 sao +89, 4 sao +5, 3 sao +4, 2 sao +1, 1 sao +2; 25 cửa hàng tổng 495 (lookup) / 499 (trang); GB 44, CA 43, MX 31, AU 27, DE 24, FR 19, SE 11, BR 8, NL 7, ES 6",
              "cta_offer": "", "tier": "T2",
              "evidence_paths": [P_LIST, P_COV],
              "note": "Không xác định được phần nào của mức tăng rơi trong 13–31/10 (không có lịch sử đếm công khai). Tăng đánh giá ≠ biết nguyên nhân. Lookup (255) và trang web (259) lệch 4 do độ trễ giữa hai nguồn."})
items.append({**snap, "id": "ios-17", "url": "https://itunes.apple.com/us/rss/topgrossingipadapplications/limit=200/genre=6012/json",
              "summary": "ẢNH CHỤP SAU CỬA SỔ (03/11): Colora đứng #23 Top Grossing iPad Lifestyle và #40 Top Free iPad Lifestyle (16/10: #21 và #37); không có trong top-100 ở các bảng iPhone, Social Networking, Graphics & Design, bảng tổng và bảng paid; riêng trang App Store Hà Lan (NL) hiện huy hiệu 'Hitlijst Nr. 106 Lifestyle' (iPhone Top Free Lifestyle NL).",
              "text_seen": "", "metrics": "feed cập nhật 03/11 ≈07:38Z (nhãn 02/11 23:38 giờ Thái Bình Dương); mỗi bảng chỉ 99–100 dòng; trang NL: huy hiệu hạng #106 (1 trong 25 trang có huy hiệu)",
              "cta_offer": "", "tier": "T2", "evidence_paths": [P_CH, rel(MEDIA / "charts")],
              "note": "Không phải xếp hạng trong cửa sổ. 'Không có trong top-100' ≠ không xếp hạng. Không có lịch sử hạng công khai để biết thứ hạng 13–31/10."})
items.append({**snap, "id": "ios-18", "url": "https://apps.apple.com/us/developer/ume-labs/id1853816863",
              "summary": "Trang nhà phát triển Ume Labs (id1853816863; seller pháp lý AF10 S.r.l.) liệt kê 2 app: Colora và 'Manna: Bible Trivia & Quiz' (Games, ra mắt 23/07/2026, v1.0.1, 1 đánh giá US).",
              "text_seen": "Download apps by Ume Labs, including Manna: Bible Trivia & Quiz and Colora: Adult Coloring Book.",
              "metrics": "Manna: bundle com.af10srl.manna, 0 đánh giá ở GB/DE/JP, 1 ở US, website manna-bible.pages.dev",
              "cta_offer": "", "tier": "T2", "evidence_paths": [P_DEV, rel(MEDIA / "developer")],
              "note": "Bối cảnh pháp nhân: AF10 S.r.l./Ume Labs có ít nhất 2 app; quan hệ pháp nhân với Didi Plums vẫn chưa xác nhận."})
items.append({**snap, "id": "ios-20", "url": "https://getcolora.com/",
              "summary": "Liên kết store do chính Colora và link-in-bio của Didi dùng: cả getcolora.com và linktr.ee/didiplums trỏ tới URL App Store slug cũ, không có tham số ?ppid= (không thấy Custom Product Page); trang chủ bản tin beehiiv không có link store.",
              "text_seen": "https://apps.apple.com/app/colora-coloring-community/id6755427681",
              "metrics": "4 trang kiểm; 0 URL chứa ppid=", "cta_offer": "", "tier": "T2",
              "evidence_paths": [rel(MEDIA / "cpp")],
              "note": "Ad Library/manifest quảng cáo nội bộ không lưu URL đích nên không kiểm được ppid của quảng cáo Meta."})

# ---------------------------------------------------------------- items.csv (tất cả)
full.extend(items)
# đánh giá US sau cửa sổ
full.append(review_item("ios-19", "us", "14737928052",
                        "Đánh giá 3 sao (Mỹ, bản 1.0.27) ngày 01/11: khen ý tưởng quét ảnh riêng để tô, chê ít ảnh/ít đa dạng, nhận xét giá $39/năm 'wasn't bad'.",
                        "Sau cửa sổ (01/11 14:28Z, cách hết cửa sổ 14,5 giờ) — đây là đánh giá có chữ duy nhất mới ở US từ 17/10. Nhãn RSS lệch -60 phút do offset -07:00 sau khi Mỹ đổi giờ."))
n = 21
used_rev = {("ca", "14668298647"), ("es", "14674780809"), ("us", "14643023027"), ("us", "14637097802"), ("us", "14632455155"), ("us", "14737928052")}
for v in versions:
    if v["version"] in ("1.0.27", "1.0.26", "1.0.25"):
        continue
    full.append(release_item(f"ios-{n}", v, "Ngoài cửa sổ (trước 13/10); chỉ lưu trong items.csv."))
    n += 1
for r in reviews:
    key = (r["storefront"], r["review_id"])
    if key in used_rev:
        continue
    full.append(review_item(f"ios-{n}", r["storefront"], r["review_id"],
                            f"Đánh giá {r['rating']} sao ({r['storefront'].upper()}) ngày {r['date_utc'][:10]}: \"{r['title']}\".",
                            "Ngoài cửa sổ; chỉ lưu trong items.csv."))
    n += 1
    if r["dev_response_date_utc"] and key not in {("us", "14643023027"), ("us", "14595339093"), ("gb", "14581303466")}:
        full.append(devresp_item(f"ios-{n}", r["storefront"], r["review_id"],
                                 f"Phản hồi của nhà phát triển ({r['storefront'].upper()}) ngày {r['dev_response_date_utc'][:10]} cho đánh giá {r['rating']} sao.",
                                 "Ngoài cửa sổ; chỉ lưu trong items.csv."))
        n += 1
# phản hồi US 24/09 đã có (ios-07) nhưng đánh giá gốc 14595339093 chưa nằm trong used_rev → đã được thêm như một đánh giá; không trùng phản hồi

COLS = ["id", "date_utc", "in_window", "kind", "url", "summary", "text_seen", "metrics", "mentions_colora", "cta_offer", "tier", "evidence_paths", "note"]
with (IOS / "items.csv").open("w", encoding="utf-8-sig", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=COLS)
    w.writeheader()
    for it in full:
        row = {c: it.get(c, "") for c in COLS}
        row["in_window"] = "true" if it["in_window"] else "false"
        row["evidence_paths"] = " ; ".join(it.get("evidence_paths", []))
        w.writerow(row)
print("items.csv rows:", len(full), "| in_window:", sum(1 for x in full if x["in_window"]))

# kiểm bằng chứng tồn tại
missing = []
for it in full:
    for p in it.get("evidence_paths", []):
        if not (REPO / p).exists():
            missing.append((it["id"], p))
print("evidence paths missing:", missing[:10], len(missing))

json.dump({"items_full_count": len(full), "items_result_count": len(items)}, (IOS / "_compose_counts.json").open("w", encoding="utf-8"))
(IOS / "_items_result.json").write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
