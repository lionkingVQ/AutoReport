#!/usr/bin/env python3
"""Sổ đăng ký dynamic link trên Google Sheet — khởi tạo cột + thêm dòng + tra trùng.

Vì sao có script này: công cụ Admin tạo dynamic link không có trường ghi chú, và slug
không tái sử dụng được kể cả sau khi xoá → phải có một sổ ngoài để tra trước khi tạo.
Sheet + tab khai trong config/dynamic-link-registry.json; quy ước đặt tên ở
knowledge-base/product/dynamic-link-naming.md.

Dùng:
    python scripts/dynamic_link_registry.py --init            # dựng cột + dropdown + cảnh báo độ dài
    python scripts/dynamic_link_registry.py --list            # xem sổ hiện tại
    python scripts/dynamic_link_registry.py --check <slug>    # slug đã dùng chưa
    python scripts/dynamic_link_registry.py --add --slug ... --lop A --kenh fbads ...

Thêm kênh / thị trường / trạng thái mới: thêm một dòng vào tab "Từ vựng" của sheet
(dropdown đọc theo dải ô, không phải danh sách cứng) — KHÔNG cần sửa script.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import registry  # noqa: E402  (scripts/registry.py)

CONFIG_REL = "config/dynamic-link-registry.json"
SA_REL = "config/sa-workspace.json"

# --- Cột của sổ -------------------------------------------------------------
# (tiêu đề, độ rộng px). Thứ tự: thứ để TRA CỨU trước, thứ để CẤU HÌNH sau.
COLUMNS: list[tuple[str, int]] = [
    ("Trạng thái", 90),
    ("Lớp", 130),
    ("Slug", 250),
    ("Link đầy đủ", 320),
    ("Ký tự", 60),
    ("Tên hiển thị", 300),
    ("Chiến dịch", 120),
    ("Thị trường", 90),
    ("Kênh", 90),
    ("Định danh cụ thể", 170),
    ("Biến thể", 100),
    ("Deep link URL", 240),
    ("Hành vi iOS", 150),
    ("Hành vi Android", 150),
    ("ct", 200),
    ("pt", 100),
    ("utm_source", 110),
    ("utm_medium", 120),
    ("utm_campaign", 180),
    ("Ảnh preview (si)", 200),
    ("Ngày publish", 100),
    ("Nơi đặt link", 180),
    ("Người tạo", 100),
    ("Đo ở đâu", 220),
    ("Ghi chú", 300),
    ("Preview title (st)", 260),
    ("Preview description (sd)", 320),
]
COL = {name: i for i, (name, _) in enumerate(COLUMNS)}  # 0-based

# --- Từ vựng (nguồn cho dropdown) ------------------------------------------
BEHAVIORS = ["Trình duyệt", "Ứng dụng → Store", "Ứng dụng → Custom URL", "(không dùng)"]
STATUSES = ["live", "paused", "retired"]
TIERS = ["A - Install", "B - Re-engagement", "C - Upsell"]

# mã kênh -> (utm_source, utm_medium, mô tả)
CHANNELS: dict[str, tuple[str, str, str]] = {
    "ttads": ("tiktok", "cpc", "TikTok Ads"),
    "tt": ("tiktok", "organic-post", "TikTok organic"),
    "metaads": ("meta", "cpc", "Meta Ads (gộp Facebook + Instagram)"),
    "fb": ("facebook", "organic-post", "Fanpage Facebook (organic)"),
    "ig": ("instagram", "organic-post", "Instagram (organic)"),
    "gads": ("google", "cpc", "Google Ads / UAC"),
    "asa": ("apple", "cpc", "Apple Search Ads"),
    "yt": ("youtube", "organic-post", "YouTube"),
    "kol": ("kol", "influencer", "KOL / KOC"),
    "zalo": ("zalo", "organic-post", "Zalo OA"),
    "mail": ("email", "email", "Email"),
    "inapp": ("inapp", "banner", "Banner / popup trong app"),
    "push": ("inapp", "push", "Notification đẩy"),
    "bio": ("bio", "bio", "Link in bio"),
    "qr": ("offline", "qr-offline", "QR offline"),
    "web": ("web", "referral", "Website / blog"),
    "pr": ("pr", "referral", "Báo chí / đối tác"),
}

MEASURE = {
    "A": "Play Console UTM (Android) · App Store Connect Campaigns theo ct (iOS) · dashboard theo Slug",
    "B": "Click + Đã cài (dashboard) · funnel in-app/GA4 theo màn hình đích · holdout",
    "C": "Click + Đã cài (dashboard) · funnel in-app/GA4 tới paywall · holdout",
}

SLUG_OK = set("abcdefghijklmnopqrstuvwxyz0123456789-")

# --- Bảng giải thích (tab riêng, cho người mới đọc dashboard) ---------------
GLOSSARY_HEADER = ["Nhóm", "Thuật ngữ", "Nghĩa là gì", "Dùng / đọc thế nào", "Cạm bẫy"]
GLOSSARY: list[tuple[str, str, str, str, str]] = [
    # --- ô trong form tạo link ---
    ("Ô trong form", "Short URL link (slug)",
     "Phần đuôi của link, ví dụ .../dynamic-link/<slug>. Là đơn vị nhỏ nhất mà mọi báo cáo đếm được.",
     "Đặt theo công thức <chiến dịch>-<thị trường>-<kênh>-<biến thể>-v1.",
     "Vĩnh viễn: không sửa được sau khi phát hành, không tái dùng kể cả sau khi xoá link."),
    ("Ô trong form", "Deep link URL",
     "Đích thật sự — nơi người dùng cần đến. Ai đã có app thì app đọc URL này để mở đúng màn hình; máy tính thì mở URL này trên web.",
     "Ghi URL đầy đủ có https://. Sửa được sau, nên đổi đích thì sửa ô này chứ đừng đổi slug.",
     "Không xác minh được từ ngoài: web trả 200 cho mọi đường dẫn → phải mở thử trên máy có app."),
    ("Ô trong form", "Dynamic link name",
     "Tên nội bộ, không hiện ra cho người dùng. Đây là trường được tìm kiếm trong danh sách link.",
     "Bắt đầu bằng slug + mô tả tiếng Việt + người tạo. Với page social ghi tên page đầy đủ.",
     "Đặt tên mơ hồ (kiểu 'test 1') là 3 tháng sau không ai biết link của ai."),
    ("Ô trong form", "Hành vi iOS / Android",
     "Quyết định số phận của người CHƯA có app: mở đích trên trình duyệt, hay đẩy sang App Store / Google Play.",
     "Mục tiêu tải app → chọn 'mở trong ứng dụng → store'. Mục tiêu bán qua web → 'mở trong trình duyệt'.",
     "Mặc định của form là 'trình duyệt' → quên đổi là campaign tải app đẩy người ta vào web."),
    ("Ô trong form", "Campaign text (ct)",
     "Mã chiến dịch của Apple. Là cách DUY NHẤT để lượt cài iOS hiện ra trong App Store Connect.",
     "Điền = slug, y nguyên. Bắt buộc với link mục tiêu tải app.",
     "Apple giới hạn 30 ký tự. Bỏ trống = mất toàn bộ số install iOS của link đó."),
    ("Ô trong form", "Apple provider ID (pt)",
     "Mã nhà phát hành trên Apple, đi kèm ct để Apple nhóm chiến dịch.",
     "Điền cố định theo app (xem sổ Tổng hợp cột pt).",
     "Có ct mà thiếu pt thì Apple không nhóm được."),
    ("Ô trong form", "Preview title / image / description (st / si / sd)",
     "Tiêu đề, ảnh, mô tả hiện trên thẻ xem trước khi link được chia sẻ lên Facebook / Zalo / Telegram.",
     "si phải là URL ảnh trực tiếp, kích thước 1200x630.",
     "Bỏ trống si = thẻ chia sẻ vỡ ảnh. Link Google Drive dạng /view KHÔNG dùng được."),
    ("Ô trong form", "utm_source",
     "NGUỒN traffic — người bấm link đến từ nền tảng nào (tiktok, meta, facebook, google...).",
     "Chỉ ghi tên nền tảng. Là chỗ để cộng tổng theo nền tảng.",
     "Nhồi ngày tháng hay tên chiến dịch vào đây làm nguồn bị tách vụn, cộng lại không ra tổng."),
    ("Ô trong form", "utm_medium",
     "HÌNH THỨC — traffic đến bằng cách nào: mua quảng cáo, bài đăng tự nhiên, email, QR, banner trong app...",
     "Mỗi hình thức một mã duy nhất, xem nhóm 'Giá trị utm_medium' bên dưới.",
     "Hai mã cho cùng một hình thức (cps và cpc) làm báo cáo tách thành hai dòng."),
    ("Ô trong form", "utm_campaign",
     "CHIẾN DỊCH — nhóm các link lại với nhau để xem tổng.",
     "Mọi link trong cùng một chiến dịch phải ghi GIỐNG NHAU. Muốn tách tới từng page thì đưa tên page vào đây.",
     "Đặt riêng cho từng link = mất khả năng xem tổng chiến dịch. Thứ gì không có trong đây thì Play Console không tách được."),
    ("Ô trong form", "Bỏ qua trang xem trước ứng dụng",
     "Ô đánh dấu trong form.", "Không tick.", "Hiện chưa có tác dụng gì (giá trị được lưu nhưng hệ thống không đọc tới)."),
    # --- cột dashboard ---
    ("Cột dashboard", "Click", "Tổng lượt bấm link đã ghi nhận (đã loại bot mạng xã hội).",
     "Đọc như số lượt tap, không phải số người.", "Một người bấm 3 lần = 3 click."),
    ("Cột dashboard", "Mở store", "Trong số click đó, bao nhiêu lượt được chuyển sang App Store / Google Play.",
     "Chỉ số 'ý định cài'.", "Không phải lượt cài."),
    ("Cột dashboard", "Chưa cài", "Lượt bấm mà hệ điều hành KHÔNG mở app (chưa cài app, hoặc máy tính).",
     "Đây mới là traffic acquisition thật.", "—"),
    ("Cột dashboard", "Đã cài", "Lượt bấm mà hệ điều hành mở app luôn — người dùng cũ quay lại.",
     "Đây là chỉ số re-engagement. Với link kéo user cũ / đẩy gói thì đọc cột này.", "—"),
    ("Cột dashboard", "Cài", "Số người được GẮN NHÃN lần đầu cho link/UTM này.",
     "Đọc là 'người mới được nhận diện'.",
     "KHÔNG đồng nghĩa 'lượt cài app mới': người đã cài app từ lâu bấm link cũng được tính. Muốn số cài thật thì xem Play Console / App Store Connect."),
    ("Cột dashboard", "Đơn", "Số đơn Premium của những người đã được gắn nhãn cho link này.",
     "Gồm cả thanh toán trong store và chuyển khoản/ví.",
     "Nhãn là first-touch → đơn của người đã gắn nhãn link cũ KHÔNG chuyển sang link mới."),
    ("Cột dashboard", "Doanh thu (VND)", "Tổng tiền các đơn ở trên, ngoại tệ đã quy về VND.",
     "Là doanh thu trọn đời của người đã gắn nhãn.",
     "Không có cửa sổ attribution → đừng cộng với doanh thu báo cáo bởi Meta/Google, sẽ đếm trùng."),
    ("Cột dashboard", "Tỉ lệ cài", "Cài chia cho Click.", "Nên tự tính lại Cài / Chưa cài.",
     "Mẫu số gồm cả cột 'Đã cài' (người dùng cũ) nên tỉ lệ trông tệ hơn thực tế."),
    ("Cột dashboard", "Tỉ lệ mua", "Đơn chia cho Cài.", "Chất lượng người dùng mà link mang về.", "Chịu ảnh hưởng của nhãn first-touch như cột Đơn."),
    ("Cột dashboard", "Gộp theo (Slug / UTM Campaign / UTM Source)",
     "Chọn mức để cộng số: từng link, từng chiến dịch, hay từng nền tảng.",
     "Xem tổng chiến dịch → UTM Campaign. Soi từng biến thể/page → Slug. So nền tảng → UTM Source.",
     "Bộ lọc theo slug là so khớp CHÍNH XÁC, không tìm gần đúng."),
    # --- giá trị utm_source ---
    ("Giá trị utm_source", "tiktok", "TikTok (cả quảng cáo và bài đăng tự nhiên).", "Tách paid/organic bằng utm_medium.", "—"),
    ("Giá trị utm_source", "meta", "Quảng cáo Meta — gộp Facebook và Instagram.", "Dùng cho mã kênh metaads.", "Placement Facebook vs Instagram xem trong Ads Manager, không tách ở đây."),
    ("Giá trị utm_source", "facebook", "Fanpage Facebook — traffic tự nhiên.", "Dùng cho mã kênh fb.", "—"),
    ("Giá trị utm_source", "instagram", "Instagram — traffic tự nhiên.", "Dùng cho mã kênh ig.", "—"),
    ("Giá trị utm_source", "google", "Google Ads / UAC.", "Dùng cho mã kênh gads.", "UAC thường không cần dynamic link (đã có attribution riêng)."),
    ("Giá trị utm_source", "apple", "Apple Search Ads — quảng cáo tìm kiếm trong App Store.", "Dùng cho mã kênh asa.", "ASA cũng đã có attribution riêng."),
    ("Giá trị utm_source", "youtube", "YouTube (kênh sở hữu).", "Dùng cho mã kênh yt.", "—"),
    ("Giá trị utm_source", "kol", "KOL / KOC có booking.", "Tên KOL nằm ở biến thể của slug, không nhét vào đây.", "Nhét tên KOL vào đây = mất tổng booking."),
    ("Giá trị utm_source", "zalo", "Zalo OA.", "Dùng cho mã kênh zalo.", "—"),
    ("Giá trị utm_source", "email", "Email marketing.", "Dùng cho mã kênh mail.", "Số click của công cụ email khác cột Click ở đây, đừng cộng."),
    ("Giá trị utm_source", "inapp", "Banner / popup / notification trong app.", "Dùng cho mã kênh inapp, push.", "Người bấm đã có app nên gần như không có lượt cài mới."),
    ("Giá trị utm_source", "web", "Website, blog, landing page.", "Dùng cho mã kênh web.", "—"),
    ("Giá trị utm_source", "bio", "Link đặt ở phần giới thiệu (link in bio).", "Dùng cho mã kênh bio.", "—"),
    ("Giá trị utm_source", "offline", "Ngoại tuyến: poster, standee, tờ rơi, sự kiện.", "Dùng cho mã kênh qr.", "Poster in rồi không sửa được → không bao giờ xoá link."),
    ("Giá trị utm_source", "pr", "Báo chí, đối tác.", "Dùng cho mã kênh pr.", "Đối tác đòi landing riêng (Custom URL) là mất tracking."),
    # --- giá trị utm_medium ---
    ("Giá trị utm_medium", "cpc", "Quảng cáo trả tiền theo lượt bấm — dùng cho MỌI quảng cáo social/search.",
     "Chốt dùng cpc, không dùng cps.", "—"),
    ("Giá trị utm_medium", "cpi", "Chỉ khi mua theo lượt cài đặt.", "Ít dùng.", "Đừng dùng lẫn với cpc."),
    ("Giá trị utm_medium", "organic-post", "Bài đăng tự nhiên trên kênh mình sở hữu.",
     "Facebook, Instagram, TikTok, YouTube, Zalo tự nhiên.", "Định dạng (story, reels) đặt ở biến thể, không đặt ở đây."),
    ("Giá trị utm_medium", "influencer", "Nội dung do KOL/KOC đăng (có booking).", "Đi cùng utm_source = kol.", "—"),
    ("Giá trị utm_medium", "email", "Trong thư điện tử.", "Đi cùng utm_source = email.", "—"),
    ("Giá trị utm_medium", "push", "Notification đẩy về máy.", "Đi cùng utm_source = inapp.", "—"),
    ("Giá trị utm_medium", "banner", "Banner / popup hiển thị trong app.", "Đi cùng utm_source = inapp.", "—"),
    ("Giá trị utm_medium", "bio", "Ở phần giới thiệu của trang/kênh.", "Đi cùng utm_source = bio.", "—"),
    ("Giá trị utm_medium", "qr-offline", "Quét mã QR ngoài đời thật.", "Đi cùng utm_source = offline.", "Mỗi vị trí đặt một link mới so được hiệu quả."),
    ("Giá trị utm_medium", "referral", "Được dẫn từ một trang khác (web mình, báo, đối tác).", "Đi cùng utm_source = web hoặc pr.", "—"),
    # --- khái niệm nền ---
    ("Khái niệm nền", "click_id",
     "Mã ngẫu nhiên gắn cho mỗi lượt bấm, dùng để nối lượt bấm với người dùng sau khi họ cài app hoặc đăng nhập.",
     "Không phải điền tay, hệ thống tự gắn.",
     "Chọn Custom URL là hệ thống KHÔNG gắn click_id → lượt đó không bao giờ thành đơn trong dashboard."),
    ("Khái niệm nền", "Nhãn first-touch",
     "Mỗi người dùng chỉ được gắn cho ĐÚNG MỘT link, và giữ nhãn đó suốt đời.",
     "Nghĩa là các link không ăn tranh số của nhau.",
     "Link chạy sau bị bất lợi: người đã gắn nhãn link cũ thì mọi đơn về sau vẫn tính cho link cũ → không dùng dashboard này để chấm hiệu quả retarget/upsell."),
    ("Khái niệm nền", "Install Referrer (Google Play)",
     "Cơ chế của Play cho phép mang UTM + click_id xuyên qua lượt cài đặt.",
     "Nhờ nó Android đo được trọn chuỗi bấm → cài → mua.",
     "Chỉ có trên Android."),
    ("Khái niệm nền", "Campaign token (Apple)",
     "Cặp ct + pt gắn vào link store để Apple nhóm lượt cài theo chiến dịch.",
     "Đọc số ở App Store Connect → App Analytics → Campaigns.",
     "iOS không có cơ chế như Install Referrer → lượt cài iOS của người chưa có app KHÔNG vào dashboard này."),
    ("Khái niệm nền", "Attribution lifetime (không có cửa sổ)",
     "Người được gắn nhãn tháng 1, mua tháng 8 thì đơn tháng 8 vẫn tính cho link tháng 1.",
     "Khác hẳn cửa sổ 7 ngày / 30 ngày của Meta và Google.",
     "Không cộng doanh thu ở đây với doanh thu của nền tảng quảng cáo."),
    ("Khái niệm nền", "Khoảng ngày theo giờ UTC",
     "Ngày trên dashboard tính theo giờ UTC, lệch 7 tiếng so với giờ Việt Nam.",
     "So sánh nên lấy khoảng từ 7 ngày trở lên để sai số biên không ảnh hưởng.",
     "Đừng đối chiếu 1:1 theo từng ngày với báo cáo Meta/Google."),
    # --- muốn xem gì thì làm thế nào ---
    ("Muốn xem gì", "Tổng một chiến dịch (mọi kênh)", "—",
     "Dashboard → Gộp theo = UTM Campaign → tìm tên chiến dịch.", "Chỉ đúng nếu mọi link trong chiến dịch ghi utm_campaign giống nhau."),
    ("Muốn xem gì", "Kênh nào kéo tốt nhất trong một chiến dịch", "—",
     "Gộp theo = Slug, đọc phần mã kênh trong slug.", "—"),
    ("Muốn xem gì", "So nền tảng với nhau (TikTok vs Meta vs Google)", "—",
     "Gộp theo = UTM Source.", "Paid và organic của cùng nền tảng có thể trộn vào một dòng → xem thêm utm_medium ở sổ."),
    ("Muốn xem gì", "Lượt cài THẬT của một link", "—",
     "Android: Play Console → Acquisition → UTM. iOS: App Store Connect → Campaigns, tra theo ct.",
     "Cột 'Cài' của dashboard không phải lượt cài thật."),
    ("Muốn xem gì", "Hiệu quả một page social", "—",
     "Gộp theo = UTM Campaign (vì tên page nằm trong utm_campaign), hoặc lọc theo slug của page đó.", "—"),
    ("Muốn xem gì", "Số liệu funnel đáng tin nhất", "—",
     "Lọc Nền tảng = Android — đây là nền tảng duy nhất đo được trọn chuỗi bấm → cài → mua.",
     "iOS phải đọc song song App Store Connect."),
    ("Muốn xem gì", "Hiệu quả một đợt gửi email / push (retarget, upsell)", "—",
     "Đọc Click + Đã cài ở dashboard, rồi đo chuyển đổi bằng funnel trong app / GA4 theo màn hình đích, so với nhóm không gửi.",
     "KHÔNG dùng cột Đơn / Doanh thu của link đó — nhãn first-touch làm đơn quy về link cũ."),
]


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def load_cfg() -> dict:
    p = repo_root() / CONFIG_REL
    if not p.exists():
        sys.exit(f"[loi] Thieu {CONFIG_REL} — chua khai spreadsheet_id.")
    return json.loads(p.read_text(encoding="utf-8"))


def open_sheet(cfg: dict):
    try:
        import gspread
    except ImportError:
        sys.exit("[loi] Thieu gspread. Chay: python setup.py")
    sa = repo_root() / SA_REL
    if not sa.exists():
        sys.exit(f"[loi] Thieu {SA_REL}.")
    gc = gspread.service_account(filename=str(sa))
    try:
        return gc.open_by_key(cfg["spreadsheet_id"])
    except Exception as exc:  # noqa: BLE001
        email = json.loads(sa.read_text(encoding="utf-8")).get("client_email", "?")
        sys.exit(
            f"[loi] Khong mo duoc sheet: {exc}\n"
            f"       Chia se sheet cho service account voi vai tro Editor: {email}"
        )


def market_options() -> list[str]:
    codes = [c.lower() for c in registry.market_codes()]
    extra = [c.lower() for c in ("EN", "XX")]
    cand = [m["code"].lower() for m in registry.markets(include_inactive=True)
            if m.get("tier") == "candidate"]
    out: list[str] = []
    for c in codes + extra + cand:
        if c not in out:
            out.append(c)
    return out


# --- init ------------------------------------------------------------------
def vocab_columns() -> list[list[str]]:
    """Mỗi phần tử = một cột của tab Từ vựng (ô đầu là tiêu đề)."""
    return [
        ["Trạng thái", *STATUSES],
        ["Lớp", *TIERS],
        ["Thị trường", *market_options()],
        ["Kênh", *CHANNELS.keys()],
        ["utm_source", *sorted({v[0] for v in CHANNELS.values()})],
        ["utm_medium", *sorted({v[1] for v in CHANNELS.values()})],
        ["Hành vi", *BEHAVIORS],
    ]


def a1_col(idx0: int) -> str:
    s, n = "", idx0 + 1
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def cmd_init(sh, cfg: dict, force: bool) -> int:
    reg_name, voc_name = cfg["tab_registry"], cfg["tab_vocab"]
    ws = sh.worksheet(reg_name)

    if ws.col_count < len(COLUMNS):
        ws.add_cols(len(COLUMNS) - ws.col_count + 2)

    first = ws.get_values("A1:A1")
    if first and first[0] and first[0][0].strip() and first[0][0].strip() != COLUMNS[0][0] and not force:
        sys.exit(f"[loi] '{reg_name}'!A1 dang co '{first[0][0]}'. Dung --force neu chac chan ghi de.")

    try:
        voc = sh.worksheet(voc_name)
    except Exception:  # noqa: BLE001
        voc = sh.add_worksheet(title=voc_name, rows=60, cols=10)

    # 1) Từ vựng
    cols = vocab_columns()
    height = max(len(c) for c in cols)
    grid = [[c[r] if r < len(c) else "" for c in cols] for r in range(height)]
    voc.clear()
    voc.update(values=grid, range_name=f"A1:{a1_col(len(cols) - 1)}{height}")

    # 2) Tiêu đề sổ
    ws.update(values=[[n for n, _ in COLUMNS]],
              range_name=f"A1:{a1_col(len(COLUMNS) - 1)}1")

    reg_id, voc_id = ws.id, voc.id
    ncol = len(COLUMNS)
    req: list[dict] = []

    def rng(c0: int, c1: int, r0: int = 1, r1: int | None = None) -> dict:
        d = {"sheetId": reg_id, "startRowIndex": r0, "startColumnIndex": c0, "endColumnIndex": c1}
        if r1 is not None:
            d["endRowIndex"] = r1
        return d

    # đóng băng tiêu đề + 3 cột đầu, in đậm tiêu đề
    req.append({"updateSheetProperties": {
        "properties": {"sheetId": reg_id,
                       "gridProperties": {"frozenRowCount": 1, "frozenColumnCount": 3}},
        "fields": "gridProperties.frozenRowCount,gridProperties.frozenColumnCount"}})
    req.append({"repeatCell": {
        "range": {"sheetId": reg_id, "startRowIndex": 0, "endRowIndex": 1,
                  "startColumnIndex": 0, "endColumnIndex": ncol},
        "cell": {"userEnteredFormat": {
            "textFormat": {"bold": True},
            "backgroundColor": {"red": 0.91, "green": 0.94, "blue": 0.99},
            "verticalAlignment": "MIDDLE", "wrapStrategy": "WRAP"}},
        "fields": "userEnteredFormat(textFormat,backgroundColor,verticalAlignment,wrapStrategy)"}})

    # độ rộng cột
    for i, (_, width) in enumerate(COLUMNS):
        req.append({"updateDimensionProperties": {
            "range": {"sheetId": reg_id, "dimension": "COLUMNS",
                      "startIndex": i, "endIndex": i + 1},
            "properties": {"pixelSize": width}, "fields": "pixelSize"}})

    # dropdown đọc theo dải ô của tab Từ vựng → thêm giá trị mới không cần sửa script
    voc_map = {
        "Trạng thái": 0, "Lớp": 1, "Thị trường": 2, "Kênh": 3,
        "utm_source": 4, "utm_medium": 5,
    }
    for col_name, voc_idx in voc_map.items():
        req.append({"setDataValidation": {
            "range": rng(COL[col_name], COL[col_name] + 1),
            "rule": {"condition": {"type": "ONE_OF_RANGE", "values": [
                {"userEnteredValue": f"='{voc_name}'!${a1_col(voc_idx)}$2:${a1_col(voc_idx)}$60"}]},
                "showCustomUi": True, "strict": False}}})
    for col_name in ("Hành vi iOS", "Hành vi Android"):
        req.append({"setDataValidation": {
            "range": rng(COL[col_name], COL[col_name] + 1),
            "rule": {"condition": {"type": "ONE_OF_RANGE", "values": [
                {"userEnteredValue": f"='{voc_name}'!$G$2:$G$60"}]},
                "showCustomUi": True, "strict": False}}})

    # cảnh báo: slug quá 30 ký tự Ở LINK CÓ ĐIỀN ct (Apple cắt campaign token)
    slug_len = a1_col(COL["Ký tự"])
    ct_col = a1_col(COL["ct"])
    req.append({"addConditionalFormatRule": {"index": 0, "rule": {
        "ranges": [rng(0, ncol)],
        "booleanRule": {
            # KHÔNG dùng hàm nhiều tham số: sheet locale vi_VN đổi dấu phân cách
            # đối số sang ';' và API từ chối công thức viết bằng ',' → dùng phép nhân.
            "condition": {"type": "CUSTOM_FORMULA", "values": [{"userEnteredValue":
                f'=(${slug_len}2>30)*(${ct_col}2<>"")'}]},
            "format": {"backgroundColor": {"red": 1.0, "green": 0.90, "blue": 0.90}}}}}})
    # link đã nghỉ → chữ xám
    st_col = a1_col(COL["Trạng thái"])
    req.append({"addConditionalFormatRule": {"index": 1, "rule": {
        "ranges": [rng(0, ncol)],
        "booleanRule": {
            "condition": {"type": "CUSTOM_FORMULA",
                          "values": [{"userEnteredValue": f'=${st_col}2="retired"'}]},
            "format": {"textFormat": {"foregroundColor": {"red": 0.6, "green": 0.6, "blue": 0.6},
                                      "italic": True}}}}}})
    # ô ảnh preview còn trống → tô cam, để nhìn ra ngay link nào thiếu ảnh
    req.append({"addConditionalFormatRule": {"index": 2, "rule": {
        "ranges": [rng(COL["Ảnh preview (si)"], COL["Ảnh preview (si)"] + 1)],
        "booleanRule": {"condition": {"type": "BLANK"},
                        "format": {"backgroundColor": {"red": 1.0, "green": 0.90, "blue": 0.75}}}}}})
    # bộ lọc để tìm theo cột
    req.append({"setBasicFilter": {"filter": {"range": {
        "sheetId": reg_id, "startRowIndex": 0, "startColumnIndex": 0, "endColumnIndex": ncol}}}})
    # tab Từ vựng: đóng băng + in đậm tiêu đề
    req.append({"updateSheetProperties": {
        "properties": {"sheetId": voc_id, "gridProperties": {"frozenRowCount": 1}},
        "fields": "gridProperties.frozenRowCount"}})
    req.append({"repeatCell": {
        "range": {"sheetId": voc_id, "startRowIndex": 0, "endRowIndex": 1,
                  "startColumnIndex": 0, "endColumnIndex": len(cols)},
        "cell": {"userEnteredFormat": {"textFormat": {"bold": True}}},
        "fields": "userEnteredFormat.textFormat"}})

    sh.batch_update({"requests": req})

    # 3) tab Giải thích — cho người mới đọc dashboard
    glo_name = cfg.get("tab_glossary", "Giải thích")
    try:
        glo = sh.worksheet(glo_name)
    except Exception:  # noqa: BLE001
        glo = sh.add_worksheet(title=glo_name, rows=len(GLOSSARY) + 20, cols=len(GLOSSARY_HEADER))
    glo.clear()
    glo.update(values=[GLOSSARY_HEADER] + [list(r) for r in GLOSSARY],
               range_name=f"A1:{a1_col(len(GLOSSARY_HEADER) - 1)}{len(GLOSSARY) + 1}")
    gid = glo.id
    greq: list[dict] = [
        {"updateSheetProperties": {
            "properties": {"sheetId": gid, "gridProperties": {"frozenRowCount": 1, "frozenColumnCount": 2}},
            "fields": "gridProperties.frozenRowCount,gridProperties.frozenColumnCount"}},
        {"repeatCell": {
            "range": {"sheetId": gid, "startRowIndex": 0, "endRowIndex": 1,
                      "startColumnIndex": 0, "endColumnIndex": len(GLOSSARY_HEADER)},
            "cell": {"userEnteredFormat": {
                "textFormat": {"bold": True},
                "backgroundColor": {"red": 0.91, "green": 0.94, "blue": 0.99}}},
            "fields": "userEnteredFormat(textFormat,backgroundColor)"}},
        {"repeatCell": {
            "range": {"sheetId": gid, "startRowIndex": 1, "startColumnIndex": 0,
                      "endColumnIndex": len(GLOSSARY_HEADER)},
            "cell": {"userEnteredFormat": {"wrapStrategy": "WRAP", "verticalAlignment": "TOP"}},
            "fields": "userEnteredFormat(wrapStrategy,verticalAlignment)"}},
        {"repeatCell": {
            "range": {"sheetId": gid, "startRowIndex": 1, "startColumnIndex": 1, "endColumnIndex": 2},
            "cell": {"userEnteredFormat": {"textFormat": {"bold": True}}},
            "fields": "userEnteredFormat.textFormat"}},
        {"setBasicFilter": {"filter": {"range": {
            "sheetId": gid, "startRowIndex": 0, "startColumnIndex": 0,
            "endColumnIndex": len(GLOSSARY_HEADER)}}}},
    ]
    for i, w in enumerate((150, 230, 430, 430, 430)):
        greq.append({"updateDimensionProperties": {
            "range": {"sheetId": gid, "dimension": "COLUMNS", "startIndex": i, "endIndex": i + 1},
            "properties": {"pixelSize": w}, "fields": "pixelSize"}})
    sh.batch_update({"requests": greq})

    print(f"[ok] Da dung {ncol} cot o '{reg_name}' + tab '{voc_name}' (dropdown, canh bao do dai, bo loc)"
          f" + tab '{glo_name}' ({len(GLOSSARY)} dong giai thich).")
    return 0


# --- add -------------------------------------------------------------------
def cmd_add(sh, cfg: dict, a: argparse.Namespace) -> int:
    ws = sh.worksheet(cfg["tab_registry"])
    rows = ws.get_all_values()
    if not rows or rows[0][:1] != [COLUMNS[0][0]]:
        sys.exit("[loi] So chua khoi tao. Chay --init truoc.")

    slug = a.slug.strip()
    bad = sorted(set(slug) - SLUG_OK)
    if bad:
        sys.exit(f"[loi] Slug chua ky tu khong hop le: {''.join(bad)} (chi a-z, 0-9, '-').")
    for r in rows[1:]:
        if len(r) > COL["Slug"] and r[COL["Slug"]].strip().lower() == slug.lower():
            sys.exit(f"[loi] Slug '{slug}' da co trong so (dong {rows.index(r) + 1}). "
                     "Slug khong tai su dung duoc — doi ten hoac tang -v<N>.")

    tier = a.lop.strip().upper()[:1]
    if tier not in ("A", "B", "C"):
        sys.exit("[loi] --lop phai la A, B hoac C.")
    src, med, _ = CHANNELS.get(a.kenh, ("", "", ""))
    if not src:
        sys.exit(f"[loi] Kenh '{a.kenh}' khong co trong bang. Ma hop le: {', '.join(CHANNELS)}")

    # "none" = cố ý để TRỐNG (dùng khi ghi lại hiện trạng link cũ chưa khai đủ)
    blank = lambda v: "" if (v or "").strip().lower() == "none" else (v or "").strip()  # noqa: E731
    explicit_blank = lambda v: (v or "").strip().lower() == "none"  # noqa: E731

    # ct/pt: dien cho MOI link ma kenh co the cham nguoi CHUA/KHONG con app
    # (email, web, QR, PR, organic, KOL...). Chi bo trong voi kenh trong-app.
    in_app_only = a.kenh in ("inapp", "push")
    ct = blank(a.ct)
    if not ct and not explicit_blank(a.ct) and not in_app_only:
        ct = slug  # quy uoc: ct = slug
    pt = blank(a.pt)
    if ct and not pt and not explicit_blank(a.pt):
        pt = registry.project_field("asc_provider_token")
    if in_app_only:
        ct, pt = "", ""
    if ct and len(ct) > 30:
        sys.exit(f"[loi] ct dai {len(ct)} ky tu — Apple gioi han 30. Rut ngan slug.")

    host = registry.project_field("deeplink_host")
    n = len(rows) + 1  # dòng sẽ ghi
    row = [""] * len(COLUMNS)
    row[COL["Trạng thái"]] = a.trang_thai
    row[COL["Lớp"]] = next(t for t in TIERS if t.startswith(tier))
    row[COL["Slug"]] = slug
    row[COL["Link đầy đủ"]] = f'="https://{host}/dynamic-link/"&C{n}'
    row[COL["Ký tự"]] = f"=LEN(C{n})"
    row[COL["Tên hiển thị"]] = a.ten or f"{slug} · {a.dinh_danh or ''} · {a.nguoi_tao or ''}"
    row[COL["Chiến dịch"]] = a.chien_dich or slug.split("-")[0]
    row[COL["Thị trường"]] = a.thi_truong
    row[COL["Kênh"]] = a.kenh
    row[COL["Định danh cụ thể"]] = a.dinh_danh or ""
    row[COL["Biến thể"]] = a.bien_the or ""
    row[COL["Deep link URL"]] = a.deeplink
    row[COL["Hành vi iOS"]] = a.ios
    row[COL["Hành vi Android"]] = a.android
    row[COL["ct"]] = ct
    row[COL["pt"]] = pt
    row[COL["utm_source"]] = "" if explicit_blank(a.utm_source) else (a.utm_source or src)
    row[COL["utm_medium"]] = "" if explicit_blank(a.utm_medium) else (a.utm_medium or med)
    row[COL["utm_campaign"]] = blank(a.utm_campaign)
    row[COL["Ảnh preview (si)"]] = a.si or ""
    row[COL["Ngày publish"]] = a.ngay or date.today().isoformat()
    row[COL["Nơi đặt link"]] = a.noi_dat or ""
    row[COL["Người tạo"]] = a.nguoi_tao or ""
    row[COL["Đo ở đâu"]] = MEASURE[tier]
    row[COL["Ghi chú"]] = a.ghi_chu or ""
    row[COL["Preview title (st)"]] = a.st or ""
    row[COL["Preview description (sd)"]] = a.sd or ""

    ws.update(values=[row], range_name=f"A{n}:{a1_col(len(COLUMNS) - 1)}{n}",
              value_input_option="USER_ENTERED")
    print(f"[ok] Da ghi dong {n}: {slug}  →  https://{host}/dynamic-link/{slug}")
    return 0


# --- list / check ----------------------------------------------------------
def cmd_list(sh, cfg: dict) -> int:
    rows = sh.worksheet(cfg["tab_registry"]).get_all_values()
    if len(rows) < 2:
        print("[i] So dang trong.")
        return 0
    print(f"{'trang thai':<10} {'lop':<18} {'slug':<32} {'utm_campaign':<26} nguoi tao")
    for r in rows[1:]:
        if not any(r):
            continue
        g = lambda k: r[COL[k]] if len(r) > COL[k] else ""  # noqa: E731
        print(f"{g('Trạng thái'):<10} {g('Lớp'):<18} {g('Slug'):<32} {g('utm_campaign'):<26} {g('Người tạo')}")
    return 0


def cmd_edit(sh, cfg: dict, slug: str, sets: list[str]) -> int:
    """Sửa ô của một dòng đã có: --edit --slug X --set "Tên cột=giá trị" (lặp được)."""
    ws = sh.worksheet(cfg["tab_registry"])
    rows = ws.get_all_values()
    target = None
    for i, r in enumerate(rows[1:], start=2):
        if len(r) > COL["Slug"] and r[COL["Slug"]].strip().lower() == slug.strip().lower():
            target = i
            break
    if target is None:
        sys.exit(f"[loi] Khong thay slug '{slug}' trong so.")
    for item in sets:
        if "=" not in item:
            sys.exit(f'[loi] --set phai dang "Ten cot=gia tri": {item}')
        col_name, value = item.split("=", 1)
        col_name = col_name.strip()
        if col_name not in COL:
            sys.exit(f"[loi] Khong co cot '{col_name}'. Cot hop le: {', '.join(COL)}")
        cell = f"{a1_col(COL[col_name])}{target}"
        ws.update(values=[[value]], range_name=cell, value_input_option="USER_ENTERED")
        print(f"[ok] Dong {target} · {col_name} = {value[:70]}")
    return 0


def cmd_check(sh, cfg: dict, slug: str) -> int:
    rows = sh.worksheet(cfg["tab_registry"]).get_all_values()
    for i, r in enumerate(rows[1:], start=2):
        if len(r) > COL["Slug"] and r[COL["Slug"]].strip().lower() == slug.strip().lower():
            print(f"[trung] '{slug}' da dung o dong {i} (trang thai: {r[COL['Trạng thái']]}).")
            return 1
    print(f"[ok] '{slug}' chua co trong so.")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--init", action="store_true", help="dung cot + dropdown + canh bao")
    ap.add_argument("--force", action="store_true", help="ghi de tieu de dang co")
    ap.add_argument("--list", action="store_true", help="in so hien tai")
    ap.add_argument("--check", metavar="SLUG", help="slug da dung chua")
    ap.add_argument("--add", action="store_true", help="them mot dong")
    ap.add_argument("--edit", action="store_true", help="sua o cua dong da co (can --slug + --set)")
    ap.add_argument("--set", dest="sets", action="append", default=[],
                    metavar='"Ten cot=gia tri"', help="lap duoc nhieu lan")
    ap.add_argument("--slug")
    ap.add_argument("--lop", default="A", help="A (install) | B (re-engagement) | C (upsell)")
    ap.add_argument("--ten", help="Dynamic link name")
    ap.add_argument("--chien-dich", dest="chien_dich")
    ap.add_argument("--thi-truong", dest="thi_truong", default="")
    ap.add_argument("--kenh", default="")
    ap.add_argument("--dinh-danh", dest="dinh_danh", help="ten page/KOL/vi tri — ghi day du")
    ap.add_argument("--bien-the", dest="bien_the")
    ap.add_argument("--deeplink", default="")
    ap.add_argument("--ios", default="Ứng dụng → Store")
    ap.add_argument("--android", default="Ứng dụng → Store")
    ap.add_argument("--ct")
    ap.add_argument("--pt")
    ap.add_argument("--utm-source", dest="utm_source")
    ap.add_argument("--utm-medium", dest="utm_medium")
    ap.add_argument("--utm-campaign", dest="utm_campaign", default="")
    ap.add_argument("--si", help="URL anh preview (phai la URL anh truc tiep)")
    ap.add_argument("--st", help="Preview title")
    ap.add_argument("--sd", help="Preview description")
    ap.add_argument("--ngay", help="ngay publish YYYY-MM-DD (mac dinh hom nay)")
    ap.add_argument("--noi-dat", dest="noi_dat")
    ap.add_argument("--nguoi-tao", dest="nguoi_tao")
    ap.add_argument("--trang-thai", dest="trang_thai", default="live")
    ap.add_argument("--ghi-chu", dest="ghi_chu")
    a = ap.parse_args()

    cfg = load_cfg()
    sh = open_sheet(cfg)
    if cfg.get("spreadsheet_url"):
        print(f"[so] {cfg['spreadsheet_url']}")
    if a.init:
        return cmd_init(sh, cfg, a.force)
    if a.list:
        return cmd_list(sh, cfg)
    if a.check:
        return cmd_check(sh, cfg, a.check)
    if a.add:
        if not a.slug:
            sys.exit("[loi] --add can --slug.")
        return cmd_add(sh, cfg, a)
    if a.edit:
        if not a.slug or not a.sets:
            sys.exit('[loi] --edit can --slug va it nhat mot --set "Ten cot=gia tri".')
        return cmd_edit(sh, cfg, a.slug, a.sets)
    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
