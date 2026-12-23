"""Lint an HTML dashboard/report against the Visualizer visual contract.

Product-agnostic: kiểm tra craft (typography, màu, layout, motion, a11y, chart,
print, hiệu năng) trên chính file HTML. KHÔNG kiểm tra brand compliance —
visualizer là output nội bộ, không cần tuân brand guideline.

Usage:
    python scripts/visual_lint.py --html <file.html>
    python scripts/visual_lint.py --html <file.html> --shots <out_dir>
    python scripts/visual_lint.py --html <file.html> --json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

BANNED_FONTS = ("Poppins", "Roboto", "Open+Sans", "Open Sans", "Lato", "Oswald")
BANNED_BG = ("#f4f6fa", "#fafafa", "#f5f6fa", "#f8f9fa", "#eef1f6", "#f7f8fa", "#f9fafb")
SHOT_WIDTHS = (1440, 1024, 390)
SLICE_H = 1400
MAX_SLICES = 8

# Trang ship CẢ HAI theme cần hai dải neutral → 18. Trần thật sự chặn màu tràn là
# MAX_HUES (số nhóm hue CÓ MÀU), không phải số hex neutral.
MAX_HEX = 18
MAX_HUES = 3
MAX_FONT_FAMILIES = 2
MAX_FILE_KB = 900


def hexes(css: str) -> list[str]:
    return [h.lower() for h in re.findall(r"#[0-9a-fA-F]{6}\b", css)]


def is_chromatic(hex_value: str) -> bool:
    r = int(hex_value[1:3], 16)
    g = int(hex_value[3:5], 16)
    b = int(hex_value[5:7], 16)
    return (max(r, g, b) - min(r, g, b)) > 24


def hue_bucket(hex_value: str) -> int:
    r, g, b = (int(hex_value[i : i + 2], 16) / 255 for i in (1, 3, 5))
    mx, mn = max(r, g, b), min(r, g, b)
    if mx == mn:
        return -1
    d = mx - mn
    if mx == r:
        h = ((g - b) / d) % 6
    elif mx == g:
        h = (b - r) / d + 2
    else:
        h = (r - g) / d + 4
    return int((h * 60) // 30)  # 12 buckets of 30 degrees


class Report:
    def __init__(self) -> None:
        self.items: list[dict] = []

    def add(self, gid: str, severity: str, name: str, detail: str) -> None:
        self.items.append(
            {"id": gid, "severity": severity, "check": name, "detail": detail}
        )

    def ok(self, gid: str, name: str, detail: str = "") -> None:
        self.add(gid, "PASS", name, detail)

    def fail(self, gid: str, name: str, detail: str) -> None:
        self.add(gid, "FAIL", name, detail)

    def warn(self, gid: str, name: str, detail: str) -> None:
        self.add(gid, "WARN", name, detail)

    @property
    def failures(self) -> list[dict]:
        return [i for i in self.items if i["severity"] == "FAIL"]

    @property
    def warnings(self) -> list[dict]:
        return [i for i in self.items if i["severity"] == "WARN"]


def check_fonts(html: str, rep: Report) -> None:
    families: set[str] = set()
    for link in re.findall(r"fonts\.googleapis\.com/css2?\?([^\"'\s>]+)", html):
        families.update(re.findall(r"family=([A-Za-z0-9+%20_-]+)", link))
    local = set(
        re.findall(r"font-family:\s*['\"]?([A-Za-z][A-Za-z0-9 ]+)['\"]?", html)
    )
    generic = {"sans-serif", "serif", "monospace", "system-ui", "ui-monospace", "inherit"}
    local = {f.strip() for f in local if f.strip().lower() not in generic}

    if len(families) > MAX_FONT_FAMILIES:
        rep.fail("G1", "Font imports", f"{len(families)} họ font import: {sorted(families)} — tối đa {MAX_FONT_FAMILIES}")
    else:
        rep.ok("G1", "Font imports", f"{sorted(families) or 'không import remote'}")

    hits = [f for f in BANNED_FONTS if f.lower() in html.lower()]
    if hits:
        rep.fail("G1b", "Font bị cấm", f"tìm thấy {hits}")
    else:
        rep.ok("G1b", "Font bị cấm", "không có")

    mono = any("mono" in f.lower() for f in families | local)
    if not mono:
        rep.fail("G1c", "Mono font cho số", "không thấy họ font mono nào — số liệu phải dùng mono")
    else:
        rep.ok("G1c", "Mono font cho số")


def check_color(html: str, rep: Report) -> None:
    found = hexes(html)
    distinct = sorted(set(found))
    if len(distinct) > MAX_HEX:
        rep.fail("G2", "Số mã màu", f"{len(distinct)} hex distinct — tối đa {MAX_HEX}")
    else:
        rep.ok("G2", "Số mã màu", f"{len(distinct)} hex")

    buckets = {hue_bucket(h) for h in distinct if is_chromatic(h)}
    buckets.discard(-1)
    if len(buckets) > MAX_HUES:
        rep.fail("G2b", "Số hue", f"{len(buckets)} nhóm hue có màu — tối đa {MAX_HUES} (primary + positive + negative)")
    else:
        rep.ok("G2b", "Số hue", f"{len(buckets)} nhóm")

    low = html.lower()
    bad_bg = [c for c in BANNED_BG if re.search(r"background[^;{}]*" + re.escape(c), low)]
    if bad_bg:
        rep.fail("G3", "Background cool-gray", f"{bad_bg} — trông B2B dashboard")
    else:
        rep.ok("G3", "Background cool-gray", "không có")

    if "color-scheme" not in low:
        rep.fail("G3b", "color-scheme", "thiếu `color-scheme` trên :root/html — form control và scrollbar sẽ sai tông")
    else:
        rep.ok("G3b", "color-scheme")

    if 'name="theme-color"' not in low:
        rep.warn("G3c", "theme-color", "thiếu <meta name=\"theme-color\"> — thanh browser lệch tông trang")
    else:
        rep.ok("G3c", "theme-color")


def check_structure(html: str, rep: Report) -> None:
    low = html.lower()

    if re.search(r"\bsection\s+\d\b", low) or ">section<" in low.replace(" ", ""):
        rep.fail("G5", "Nhãn 'Section N'", "còn nhãn Section N — dùng `01 — [title]`")
    else:
        rep.ok("G5", "Nhãn 'Section N'")

    if re.search(r"repeat\(\s*4\s*,\s*1fr\s*\)", low):
        rep.fail("G6", "KPI 4-card grid", "còn `repeat(4, 1fr)` — dùng KPI row hairline")
    else:
        rep.ok("G6", "KPI 4-card grid")

    toc_fixed = re.search(
        r"\.(toc|sidebar|nav-sidebar)[^{}]*\{[^{}]*position:\s*fixed", low, re.S
    )
    if toc_fixed:
        rep.fail("G7", "TOC position:fixed", "TOC/sidebar dùng position:fixed — sẽ đè content. Dùng sticky trong grid column")
    elif ".toc" in low or ".sidebar" in low:
        if "grid-template-columns" not in low:
            rep.warn("G7", "TOC trong grid", "có TOC nhưng không thấy grid-template-columns — kiểm tra lại page grid")
        else:
            rep.ok("G7", "TOC trong grid")
    else:
        rep.ok("G7", "TOC", "không có TOC")

    h1 = len(re.findall(r"<h1[\s>]", low))
    if h1 != 1:
        rep.fail("G15", "Cấp heading", f"{h1} thẻ <h1> — phải đúng 1")
    else:
        rep.ok("G15", "Cấp heading")

    first_h3 = low.find("<h3")
    first_h2 = low.find("<h2")
    if first_h3 != -1 and (first_h2 == -1 or first_h3 < first_h2):
        rep.warn("G15b", "Nhảy cấp heading", "<h3> xuất hiện trước <h2>")
    else:
        rep.ok("G15b", "Nhảy cấp heading")

    if re.search(r'href="#', low) and "scroll-margin-top" not in low:
        rep.fail("G10d", "scroll-margin-top", "có anchor #… nhưng thiếu scroll-margin-top — heading bị header che khi nhảy mục")
    else:
        rep.ok("G10d", "scroll-margin-top")


def check_motion(html: str, rep: Report) -> None:
    low = html.lower()

    # Trang KHÔNG CÓ MỘT THẺ `<script>` NÀO là một thể loại riêng, không phải một trang thiếu JS:
    # bản đọc-khi-tắt-JS, bản để in, bản bảng số. Đòi nó có `IntersectionObserver` là đòi nó nhút
    # JS vào — tức phá đúng cái hợp đồng làm nên nó. Ngoại lệ hẹp: chỉ nổ khi trang trống sạch
    # `<script`, nên mọi dashboard đang có JS vẫn bị đòi đủ như cũ.
    if "<script" not in low:
        rep.ok("G8", "Reveal on scroll", "trang tĩnh không JS — không áp")
    elif "intersectionobserver" not in low:
        rep.fail("G8", "Reveal on scroll", "không thấy IntersectionObserver")
    else:
        rep.ok("G8", "Reveal on scroll")

    n_trans = len(re.findall(r"transition\s*:", low))
    if n_trans < 3:
        rep.fail("G8b", "Số transition", f"{n_trans} khai báo transition — tối thiểu 3")
    else:
        rep.ok("G8b", "Số transition", f"{n_trans}")

    if "prefers-reduced-motion" not in low:
        rep.fail("G8c", "prefers-reduced-motion", "motion bắt buộc mà không có nhánh giảm chuyển động — người bị chóng mặt không xem được")
    else:
        rep.ok("G8c", "prefers-reduced-motion")

    bad = re.findall(r"transition\s*:\s*all\b", low)
    if bad:
        rep.fail("G8d", "transition: all", f"{len(bad)} chỗ dùng `transition: all` — liệt kê rõ property")
    else:
        rep.ok("G8d", "transition: all")

    heavy = re.findall(r"transition\s*:\s*[^;{}]*(?<![-\w])(?:width|height|top|left|margin)(?![-\w])", low)
    if heavy:
        rep.warn("G8e", "Animate property nặng", f"{len(heavy)} chỗ animate width/height/top/left/margin — ưu tiên transform/opacity")
    else:
        rep.ok("G8e", "Animate property nặng")


def check_charts(html: str, rep: Report) -> None:
    low = html.lower()
    if "chart" not in low:
        rep.ok("G9", "Chart contract", "không có chart")
        return

    if "<canvas" in low or "new chart(" in low:
        gridless = len(re.findall(r"grid\s*:\s*\{[^{}]*display\s*:\s*false", low))
        if gridless < 2:
            rep.fail("G9", "Gridline chart", f"chỉ {gridless} trục tắt gridline — phải tắt cả x và y")
        else:
            rep.ok("G9", "Gridline chart")

        if not re.search(r"legend\s*:\s*\{[^{}]*display\s*:\s*false", low):
            rep.fail("G9b", "Legend box", "chưa tắt legend — dùng inline label cuối line")
        else:
            rep.ok("G9b", "Legend box")

        if re.search(r"beginatzero\s*:\s*false", low):
            rep.fail("G9c", "Trục bị bóp", "`beginAtZero: false` — bar/area không được cắt trục, sai tỉ lệ thị giác")
        else:
            rep.ok("G9c", "Trục bị bóp")

        if re.search(r"['\"]?y1['\"]?\s*:", low):
            rep.warn("G9d", "Dual axis", "có trục y thứ 2 — dual-axis dễ tạo tương quan giả, cân nhắc 2 chart rời")
        else:
            rep.ok("G9d", "Dual axis")

        for kind in ("pie", "doughnut"):
            if re.search(r"type\s*:\s*['\"]" + kind + r"['\"]", low):
                rep.warn("G9e", "Pie/doughnut", f"có chart {kind} — chỉ dùng khi ≤5 phần và tổng = 100%")

    if "font-variant-numeric" not in low:
        rep.fail("G9f", "tabular-nums", "thiếu font-variant-numeric: tabular-nums — số nhảy cột khi so sánh")
    else:
        rep.ok("G9f", "tabular-nums")


GENERIC_TITLE_TAIL = re.compile(
    r"(theo\s+(tháng|ngày|tuần|quý|năm|thị\s*trường|kênh|nền\s*tảng|pillar)"
    r"|by\s+(month|day|week|quarter|market|channel|platform)"
    r"|over\s+time|trend|overview|breakdown|phân\s*bổ|tổng\s*quan)\s*$",
    re.I,
)


def strip_tags(s: str) -> str:
    return re.sub(r"<[^>]+>", " ", s).replace("&nbsp;", " ").strip()


def chart_titles(html: str) -> list[str]:
    found = re.findall(
        r"<[^>]*class=\"[^\"]*(?:chart-title|chart__title|figure-title|chart-heading)[^\"]*\"[^>]*>(.*?)</",
        html,
        re.S | re.I,
    )
    found += re.findall(
        r"title\s*:\s*\{[^{}]*text\s*:\s*['\"]([^'\"]+)['\"]", html, re.S
    )
    return [t for t in (strip_tags(f) for f in found) if t]


def check_storytelling(html: str, rep: Report) -> None:
    low = html.lower()
    n_canvas = len(re.findall(r"<canvas\b", low)) + len(
        re.findall(r"class=\"[^\"]*\bchart\b[^\"]*\"", low)
    )
    titles = chart_titles(html)

    if n_canvas == 0 and not titles:
        rep.ok("S1", "Power title", "không có chart")
        return

    if titles and len(titles) < len(re.findall(r"<canvas\b", low)):
        rep.fail(
            "S1",
            "Chart thiếu tiêu đề",
            f"{len(re.findall(r'<canvas', low))} chart nhưng chỉ {len(titles)} tiêu đề",
        )
    elif not titles:
        rep.fail("S1", "Chart thiếu tiêu đề", "không tìm thấy tiêu đề chart nào (class chart-title)")
    else:
        rep.ok("S1", "Chart có tiêu đề", f"{len(titles)}")

    weak = [t for t in titles if len(t.split()) < 5]
    if weak:
        rep.fail(
            "S2",
            "Tiêu đề không phải power title",
            f"{len(weak)} tiêu đề dưới 5 từ (chỉ nêu tên chỉ số): {weak[:3]}",
        )
    else:
        rep.ok("S2", "Power title đủ dài")

    generic = [t for t in titles if GENERIC_TITLE_TAIL.search(t)]
    if generic:
        rep.warn(
            "S2b",
            "Tiêu đề mô tả thay vì kết luận",
            f"{generic[:3]} — nói kết luận, không nói cách cắt data",
        )
    else:
        rep.ok("S2b", "Tiêu đề nói kết luận")

    subs = len(
        re.findall(
            r"class=\"[^\"]*(?:chart-sub|chart-caption|figure-caption|chart-note)[^\"]*\"",
            low,
        )
    )
    if titles and subs < len(titles):
        rep.warn(
            "S3",
            "Phụ đề chart",
            f"{subs}/{len(titles)} chart có phụ đề — phụ đề phải nói đo gì / so với gì / đơn vị / kỳ",
        )
    else:
        rep.ok("S3", "Phụ đề chart")

    if not re.search(r"nguồn|source", low):
        rep.fail("S4", "Trích nguồn", "không thấy trích nguồn data ở đâu trong trang")
    else:
        rep.ok("S4", "Trích nguồn")

    if not re.search(r"đến ngày|tới ngày|as of|cập nhật đến", low):
        rep.warn(
            "S5",
            "Mốc cập nhật data",
            "thiếu 'số đến ngày X' — nguồn store thường trễ, người xem cần biết chuỗi dừng ở đâu",
        )
    else:
        rep.ok("S5", "Mốc cập nhật data")

    if "%" in html and not re.search(r"\bn\s*=", html):
        rep.warn("S6", "Cỡ mẫu", "có tỉ lệ % nhưng không thấy `n=` ở đâu — ghi n khi vẽ tỉ lệ")
    else:
        rep.ok("S6", "Cỡ mẫu")

    line_colors = {
        c.lower()
        for c in re.findall(r"borderColor\s*:\s*['\"](#[0-9a-fA-F]{3,8})['\"]", html)
    }
    if len(line_colors) > 4:
        rep.warn(
            "S7",
            "Dẫn mắt",
            f"{len(line_colors)} màu đường khác nhau — xám hoá phần còn lại, tô accent đúng series đang nói",
        )
    else:
        rep.ok("S7", "Dẫn mắt", f"{len(line_colors)} màu đường")

    if len(re.findall(r"<canvas\b", low)) >= 4:
        rep.warn(
            "S8",
            "Small multiples chung thang",
            f"{len(re.findall(r'<canvas', low))} chart — nếu là small multiples thì phải dùng CHUNG thang y (mỗi ô một thang là bẫy)",
        )
    else:
        rep.ok("S8", "Small multiples chung thang")

    check_prose(html, rep)
    check_kpi(html, rep)


# ---------------------------------------------------------------------------
# S9 - THANH GHI NGON NGU (SKILL.md §2.0)
#
# Báo cáo Artasy T9/2026 sạch mọi phép lint, đúng power title, số không sai - và
# phản hồi đầu tiên của Leader MKT là "ngôn từ quá văn vẻ, không phải văn phong
# báo cáo". Luật cũ chỉ đo tiêu đề CÓ NÓI KẾT LUẬN KHÔNG, không đo NÓI BẰNG GIỌNG
# NÀO, nên gu editorial tràn sang cả báo cáo chỉ số. Nhóm phép dưới đo giọng.
#
# Mặc định mọi trang là thanh ghi "nghiep-vu". Trang khai
# <meta name="report-register" content="dien-giai"> (chủ thể là NGƯỜI DÙNG:
# research hành vi, persona, insight, voice-of-customer) được nới các phép thuộc
# về cảm xúc - nhưng KHÔNG được nới ngôi nhân xưng và số viết bằng chữ.
# ---------------------------------------------------------------------------

REGISTER_INSIGHT = {"dien-giai", "diengiai", "dien_giai", "insight"}

_META_REGISTER = (
    re.compile(r"<meta[^>]*\bname=[\"']report-register[\"'][^>]*\bcontent=[\"']([^\"']+)[\"']", re.I),
    re.compile(r"<meta[^>]*\bcontent=[\"']([^\"']+)[\"'][^>]*\bname=[\"']report-register[\"']", re.I),
)

HEADLINE_CLASSES = (
    ("hero", r"hero-statement|hero-headline|hero__statement"),
    ("chương", r"chapter-title|section-title|chapter__title"),
    ("chart", r"chart-title|chart__title|figure-title|chart-heading"),
)

# Ngôi nhân xưng: báo cáo không có người kể, cũng không gọi người đọc.
RE_PERSON = re.compile(
    r"(?<![\wÀ-ỹ])(chúng\s+ta|chúng\s+tôi|chúng\s+mình|chúng\s+em|bạn|mình)(?![\wÀ-ỹ])", re.I
)

# Nhân cách hoá: máy móc / chỉ số không chọn, không muốn, không quyết định.
RE_ANIMATE = re.compile(
    r"(?<![\wÀ-ỹ])(máy|hệ\s*thống|thuật\s*toán|nền\s*tảng|chỉ\s*số|dữ\s*liệu|con\s*số|thị\s*trường)"
    r"\s+(?:đã\s+|đang\s+|sẽ\s+|vẫn\s+)?"
    r"(chọn|quyết\s*định|nghĩ|muốn|hiểu|tin|thích|từ\s*chối|đồng\s*ý|nói\s+với|trả\s+lời)"
    r"(?![\wÀ-ỹ])",
    re.I,
)

# Từ vựng cảm xúc / báo động / thắng-thua + lượng từ cường điệu.
DRAMA_WORDS = (
    "thắng", "thua", "chiến thắng", "thất bại", "đốt tiền", "chảy máu", "rơi tự do",
    "lao dốc", "thảm hoạ", "thảm họa", "báo động", "khủng hoảng", "bốc hơi", "sụp đổ",
    "gục", "hụt hơi", "mất đà", "mất trắng", "kịch tính", "gây sốc", "cú sốc", "choáng",
    "ngoạn mục", "đau đớn", "cay đắng", "âm thầm", "lặng lẽ", "trớ trêu", "nghịch lý",
    "đáng kinh ngạc", "tuyệt vọng", "hồi sinh", "cứu cánh", "sống còn", "tử huyệt",
    "ác mộng", "điên rồ", "khủng khiếp", "thần kỳ", "kỳ diệu",
    "gần như không ai", "hầu như không ai", "chẳng ai", "không một ai", "chẳng còn ai",
    "gần như không có ai",
)
RE_DRAMA = re.compile(
    r"(?<![\wÀ-ỹ])(" + "|".join(w.replace(" ", r"\s+") for w in DRAMA_WORDS) + r")(?![\wÀ-ỹ])",
    re.I,
)

# Số viết bằng chữ để lấy nhịp văn. Chỉ bắt các dạng KHÔNG THỂ nhầm với mạo từ
# "một" - số ghép, phân số, "gấp X", và số đếm đi kèm danh từ đếm được.
_D1 = r"(?:một|hai|ba|bốn|tư|năm|sáu|bảy|tám|chín)"
# "một" bị loại khỏi nhánh "số + danh từ đếm được" và nhánh thời gian: trong tiếng Việt
# nó thường là mạo từ ("vào một thị trường", "sau một tuần"), không phải số đếm.
_DN = r"(?:hai|ba|bốn|tư|năm|sáu|bảy|tám|chín|mười)"
_COUNT_NOUN = (
    r"(?:người|thị\s*trường|từ\s*khoá|từ\s*khóa|vị\s*trí|ô|kênh|nhãn|chiến\s*dịch|"
    r"sản\s*phẩm|quốc\s*gia|nước|cửa\s*hàng|gói|lần|điểm|bài|dòng|cột|nhóm|app|tài\s*khoản)"
)
RE_NUMWORD = re.compile(
    r"(?<![\wÀ-ỹ])(?:"
    r"(?:mười|(?:hai|ba|bốn|năm|sáu|bảy|tám|chín)\s+mươi)\s+(?:một|hai|ba|bốn|tư|lăm|năm|sáu|bảy|tám|chín)"
    r"|" + _D1 + r"\s+(?:mươi|trăm|nghìn|ngàn|triệu|tỉ|tỷ)"
    r"|" + _D1 + r"\s+phần\s+(?:hai|ba|bốn|tư|năm|sáu|bảy|tám|chín|mười|trăm)"
    r"|gấp\s+(?:đôi|ba|bốn|năm|sáu|bảy|tám|chín|mười|rưỡi)"
    r"|" + _DN + r"\s+" + _COUNT_NOUN +
    r")(?![\wÀ-ỹ])",
    re.I,
)

# Câu cụt / vế treo: tiêu đề mở đầu bằng liên từ.
RE_FRAGMENT = re.compile(
    r"^\s*(và|nhưng|rồi|còn|thế\s+nhưng|trong\s+khi\s+đó|vậy\s+mà|thế\s+mà|hoá\s+ra|hóa\s+ra)(?![\wÀ-ỹ])",
    re.I,
)

# Tỉ lệ kể theo lối truyện thay vì phần trăm + cỡ mẫu.
# "2 trên 39 video" là mẫu số THẬT, đọc được, không phải lối kể — chỉ bắt mẫu số tròn
# kiểu tu từ ("6 trên 10 người", "cứ 100 người thì 4") vốn dùng để gây ấn tượng.
RE_STORY_RATIO = re.compile(
    r"(?<![\wÀ-ỹ])(?:cứ\s+\d+\s+\S+"
    r"|\d+\s+(?:trên|/)\s*(?:10|100|1000|1\.000)(?![\d.,])"
    r"|\d+\s+trong\s+(?:10|100|1000|1\.000)\s+" + _COUNT_NOUN + r")",
    re.I,
)
# Đơn vị thời gian viết bằng chữ - nhẹ hơn, chỉ nhắc.
RE_NUMWORD_TIME = re.compile(
    r"(?<![\wÀ-ỹ])" + _DN + r"\s+(?:ngày|tuần|tháng|quý|năm|giờ|phút)(?![\wÀ-ỹ])", re.I
)


def report_register(html: str) -> str | None:
    for pat in _META_REGISTER:
        m = pat.search(html)
        if m:
            value = m.group(1).strip().lower()
            return "dien-giai" if value in REGISTER_INSIGHT else "nghiep-vu"
    return None


def headlines(html: str) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    for kind, cls in HEADLINE_CLASSES:
        pattern = re.compile(
            r"<(h[1-6]|p|div|span|figcaption)\b[^>]*class=[\"'][^\"']*(?:"
            + cls
            + r")[^\"']*[\"'][^>]*>(.*?)</\1>",
            re.S | re.I,
        )
        for m in pattern.finditer(html):
            text = re.sub(r"\s+", " ", strip_tags(m.group(2))).strip()
            text = re.sub(r"\s+([,.;:!?])", r"\1", text)
            if text:
                out.append((kind, text))
    return out


def _hits(titles: list[tuple[str, str]], pattern: re.Pattern) -> list[str]:
    out = []
    for kind, text in titles:
        m = pattern.search(text)
        if m:
            out.append('{}: "{}" <- "{}"'.format(kind, text, m.group(0).strip()))
    return out


def check_register(html: str, rep: Report) -> None:
    declared = report_register(html)
    register = declared or "nghiep-vu"
    if declared is None:
        rep.warn(
            "S9",
            "Thanh ghi ngôn ngữ chưa khai",
            'thiếu <meta name="report-register" content="nghiep-vu|dien-giai"> '
            "— đang soi theo mặc định nghiep-vu (SKILL.md §2.0)",
        )
    else:
        rep.ok("S9", "Thanh ghi ngôn ngữ", register)

    titles = headlines(html)
    if not titles:
        rep.ok("S9x", "Thanh ghi ngôn ngữ", "không tìm thấy tiêu đề để soi")
        return

    insight = register == "dien-giai"

    def verdict(gid: str, name: str, hits: list[str], fix: str, soften: bool) -> None:
        if not hits:
            rep.ok(gid, name, "{} tiêu đề".format(len(titles)))
            return
        detail = "{} tiêu đề — {} · ".format(len(hits), fix) + " | ".join(hits[:3])
        (rep.warn if (soften and insight) else rep.fail)(gid, name, detail)

    verdict(
        "S9a", "Ngôi nhân xưng trong tiêu đề",
        _hits(titles, RE_PERSON),
        "báo cáo không có người kể và không gọi người đọc; bỏ ngôi",
        soften=False,
    )
    verdict(
        "S9b", "Số viết bằng chữ",
        _hits(titles, RE_NUMWORD),
        "số là chữ số + đơn vị (bốn mươi chín → 49; gấp ba → 3 lần)",
        soften=False,
    )
    verdict(
        "S9c", "Từ vựng cảm xúc / nhân cách hoá",
        _hits(titles, RE_DRAMA) + _hits(titles, RE_ANIMATE),
        "dùng từ đo được (tăng/giảm, cao/thấp hơn, đạt/không đạt); chỉ số không tự hành động",
        soften=True,
    )

    if insight:
        rep.ok("S9d", "Câu cụt mở đầu bằng liên từ", "bỏ qua ở thanh ghi dien-giai")
        rep.ok("S9e", "Tỉ lệ kể theo lối truyện", "bỏ qua ở thanh ghi dien-giai")
        rep.ok("S9f", "Tiêu đề chart có con số", "bỏ qua ở thanh ghi dien-giai")
        return

    frag = _hits(titles, RE_FRAGMENT)
    if frag:
        rep.warn(
            "S9d", "Câu cụt mở đầu bằng liên từ",
            "{} tiêu đề — tiêu đề là mệnh đề độc lập, không phải vế nối của tiêu đề trước · ".format(len(frag))
            + " | ".join(frag[:3]),
        )
    else:
        rep.ok("S9d", "Câu cụt mở đầu bằng liên từ")

    ratio = _hits(titles, RE_STORY_RATIO) + _hits(titles, RE_NUMWORD_TIME)
    if ratio:
        rep.warn(
            "S9e", "Tỉ lệ kể theo lối truyện",
            "{} tiêu đề — dùng phần trăm + cỡ mẫu (6 trên 10 → 60%, n=…) · ".format(len(ratio))
            + " | ".join(ratio[:3]),
        )
    else:
        rep.ok("S9e", "Tỉ lệ kể theo lối truyện")

    chart_t = [t for kind, t in titles if kind == "chart"]
    numberless = [t for t in chart_t if not re.search(r"\d", t)]
    # Một tiêu đề lẻ không mang số là bình thường (và chế độ Discovery vốn dùng tiêu đề
    # mô tả). Chỉ nhắc khi PHẦN LỚN tiêu đề chart không mang mức — lúc đó trang đang kể
    # bằng chữ chứ không bằng số.
    if chart_t and len(numberless) * 2 > len(chart_t):
        rep.warn(
            "S9f", "Tiêu đề chart mang mức",
            "{}/{} tiêu đề chart không có con số nào — kết luận nghiệp vụ phải mang mức · ".format(
                len(numberless), len(chart_t))
            + " | ".join('"{}"'.format(t) for t in numberless[:3]),
        )
    else:
        rep.ok("S9f", "Tiêu đề chart mang mức",
               "{}/{} không mang số".format(len(numberless), len(chart_t)))


COMPARATOR_HINTS = (
    "kpi-delta", "kpi-target", "kpi-goal", "kpi-compare", "kpi-vs",
    "so với", "vs last", "vs cùng kỳ", "cùng kỳ", "của mục tiêu", "mục tiêu",
    "of goal", "target", "yoy", "pop",
)


PROSE_WALL = 520      # ký tự: quá mức này thì người đọc phải dò từng câu, không quét được
PROSE_HARD = 900      # quá mức này thì không còn là "hơi dài"


def check_prose(html: str, rep: Report) -> None:
    """Đoạn văn dài là lỗi TRÌNH BÀY, và trước 24/08/2026 không cổng nào đo nó.

    Bối cảnh: báo cáo danh mục UA giao ngày 23/08 có đủ số, đủ chú giải, 0 FAIL ở lint — nhưng chữ
    của kỳ viết thành đoạn 6 câu với 8 con số, và phản hồi đầu tiên của người đọc là "viết thành
    đoạn văn nên rất khó đọc". Skill visualizer VỐN đã có luật (hero lead 1–2 dòng, cột chữ ≤42em),
    chỉ là không có gì ĐO nó — nên luật thua thói quen viết. Phép này đo.

    Cách đo: lấy chữ trần của từng <p> và <li>, bỏ khối mã và ghi chú phương pháp (chỗ dài là chuyện
    bình thường), rồi đếm ký tự.

    Từ 24/08 đến 25/08/2026 phép này IM LẶNG chứ không phải xanh: ba biểu thức dưới đây từng được ghi
    xuống đĩa với `\\b` và `\\1` biến thành ký tự điều khiển thật (0x08 và 0x01) thay vì hai ký tự
    escape, nên `re.findall` khớp 0 khối trên trang danh mục UA — đúng trang có 904 khối chữ. Cả ba
    hệ quả đều lặng: không có đoạn nào bị đo, danh sách miễn trừ theo class cũng chết, và P1 luôn
    báo PASS. Bài học vận hành: biểu thức chính quy viết qua heredoc của shell phải ĐỌC LẠI TỪ ĐĨA
    (soi ký tự < 32) rồi mới tin, vì `\\b` bị shell tháo escape trước khi Python nhìn thấy.
    """
    body = re.sub(r"(?is)<(script|style|noscript)\b.*?</\1\s*>", " ", html)
    blocks = re.findall(r"(?is)<(p|li)\b([^>]*)>(.*?)</\1\s*>", body)
    walls, hard = [], []
    for _tag, attrs, inner in blocks:
        if re.search(r"class=\"[^\"]*\b(mono|note|method|footnote|provenance)\b", attrs):
            continue
        txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", inner)).strip()
        if len(txt) > PROSE_HARD:
            hard.append(txt[:60])
        elif len(txt) > PROSE_WALL:
            walls.append(txt[:60])
    if hard:
        rep.fail("P1", "Đoạn văn quá dài",
                 f"{len(hard)} đoạn trên {PROSE_HARD} ký tự — tách thành nhãn + số + câu ngắn, "
                 f"hoặc chuyển sang bảng: {hard[:2]}")
    elif walls:
        rep.warn("P1", "Đoạn văn dài",
                 f"{len(walls)} đoạn trên {PROSE_WALL} ký tự: {walls[:2]}")
    else:
        rep.ok("P1", "Không có đoạn văn quá dài", f"{len(blocks)} khối chữ")


def check_kpi(html: str, rep: Report) -> None:
    """KPI phải mang so sánh, và ≥6 tile phải gom thành vùng có tên."""
    low = html.lower()
    values = re.findall(r"class=\"[^\"]*kpi-value[^\"]*\"", low)
    tiles = re.findall(r"class=\"[^\"]*(?:kpi-item|kpi-card|stat-card|metric-card)[^\"]*\"", low)
    n_kpi = max(len(values), len(tiles))

    if n_kpi == 0:
        rep.ok("S9", "So sánh cho KPI", "không có KPI tile")
        rep.ok("S10", "Gom KPI theo vùng", "không có KPI tile")
        return

    comparators = sum(low.count(h) for h in COMPARATOR_HINTS)
    if comparators < n_kpi:
        rep.fail(
            "S9",
            "So sánh cho KPI",
            f"{n_kpi} KPI nhưng chỉ ~{comparators} dấu hiệu so sánh — con số trơ không nói được tốt/xấu. "
            "Thêm % của mục tiêu, delta so kỳ trước, hoặc vạch target",
        )
    else:
        rep.ok("S9", "So sánh cho KPI", f"{n_kpi} KPI / ~{comparators} so sánh")

    if n_kpi >= 6:
        zones = len(
            re.findall(r"class=\"[^\"]*(?:kpi-zone|kpi-group|metric-group|zone-title|group-title)[^\"]*\"", low)
        )
        if zones < 2:
            rep.warn(
                "S10",
                "Gom KPI theo vùng",
                f"{n_kpi} KPI mà không thấy vùng có tên — dàn lưới đều nói rằng mọi chỉ số quan trọng như nhau. "
                "Gom thành 2-3 vùng, mỗi vùng 1 tile dẫn đầu",
            )
        else:
            rep.ok("S10", "Gom KPI theo vùng", f"{zones} vùng")
    else:
        rep.ok("S10", "Gom KPI theo vùng", f"{n_kpi} KPI — chưa cần gom vùng")


def check_a11y_craft(html: str, rep: Report) -> None:
    low = html.lower()

    if not re.search(r"<html[^>]*\slang=", low):
        rep.fail("G10", "lang", "thiếu thuộc tính lang trên <html>")
    else:
        rep.ok("G10", "lang")

    if "focus-visible" not in low:
        rep.fail("G10b", "Focus ring", "thiếu :focus-visible — không dùng được bàn phím")
    else:
        rep.ok("G10b", "Focus ring")

    interactive = len(re.findall(r"<(button|a|select|input)\b", low))
    if interactive and "aria-" not in low:
        rep.warn("G10c", "Tên cho control", "có control tương tác nhưng không thấy aria-label/aria-* nào")
    else:
        rep.ok("G10c", "Tên cho control")

    # Chỉ soi dấu ba chấm trong VĂN BẢN HIỂN THỊ — trong JS `...` là toán tử spread,
    # trong CSS nó không tồn tại; soi cả file sẽ báo động giả.
    visible = re.sub("<script[^>]*>.*?</script>", " ", html, flags=re.S | re.I)
    visible = re.sub("<style[^>]*>.*?</style>", " ", visible, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", visible)
    if re.search(r"[^.]\.\.\.[^.]", visible):
        rep.warn("G11", "Ký tự ellipsis", "còn `...` — dùng `…`")
    else:
        rep.ok("G11", "Ký tự ellipsis")

    if "@media print" not in low:
        rep.warn("G12", "Print stylesheet", "thiếu @media print — bản in/PDF sẽ vỡ (dark bg tốn mực, chart bị cắt)")
    else:
        rep.ok("G12", "Print stylesheet")

    if "fonts.googleapis.com" in low and "preconnect" not in low:
        rep.warn("G14", "Preconnect font", "dùng Google Fonts mà không preconnect — chữ nhảy khi load")
    else:
        rep.ok("G14", "Preconnect font")

    imgs = re.findall(r"<img\b[^>]*>", low)
    no_dim = [i for i in imgs if not ("width=" in i and "height=" in i)]
    if no_dim:
        rep.warn("G14b", "Kích thước ảnh", f"{len(no_dim)} thẻ <img> thiếu width/height — layout nhảy khi load")
    else:
        rep.ok("G14b", "Kích thước ảnh")


def check_forbidden_recipes(html: str, rep: Report) -> None:
    low = html.lower()
    hits = []
    if re.search(r"border-radius\s*:\s*(1[2-9]|[2-9]\d)px", low) and "box-shadow" in low:
        hits.append("radius ≥12px + box-shadow (card B2B)")
    if re.search(r"background\s*:\s*linear-gradient", low):
        hits.append("linear-gradient làm background")
    if re.search(r"\.kpi[^{}]*\{[^{}]*text-align\s*:\s*center", low, re.S):
        hits.append("KPI text-align: center")
    if re.search(r"border-left\s*:\s*[2-9]px\s+solid", low):
        hits.append("border-left stripe callout")
    if hits:
        rep.warn("G13", "CSS recipe bị cấm", "; ".join(hits))
    else:
        rep.ok("G13", "CSS recipe bị cấm")


def check_weight(path: Path, rep: Report) -> None:
    kb = path.stat().st_size / 1024
    if kb > MAX_FILE_KB:
        rep.warn("G14c", "Dung lượng file", f"{kb:.0f}KB — trên {MAX_FILE_KB}KB, mở chậm trên máy yếu")
    else:
        rep.ok("G14c", "Dung lượng file", f"{kb:.0f}KB")


# Chỉ tính phần tử THẬT SỰ chứa nội dung: có text node con trực tiếp, hoặc là media.
# Bỏ wrapper — một container cao bằng cả trang luôn "chạm đáy" dù bên trong rỗng, đó là
# lý do phép đo chỉ-dựa-vào-đáy-phần-tử-sâu-nhất không bắt được vùng trống nào.
MEASURE_JS = """
() => {
  const page = document.documentElement.scrollHeight;
  const MEDIA = ['IMG','CANVAS','SVG','VIDEO','TABLE','HR','INPUT','BUTTON','SELECT','TEXTAREA'];
  const iv = [];
  document.querySelectorAll('body *').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') return;
    if (parseFloat(cs.opacity || '1') === 0) return;
    // checkVisibility tính CẢ opacity của tổ tiên — cần thiết vì section reveal đặt
    // opacity:0 trên phần tử cha, con vẫn báo opacity 1 nên lọt lưới nếu chỉ soi chính nó.
    if (el.checkVisibility && !el.checkVisibility({ opacityProperty: true, visibilityProperty: true })) return;
    let ownText = false;
    for (const n of el.childNodes) {
      if (n.nodeType === 3 && n.textContent.trim()) { ownText = true; break; }
    }
    if (!ownText && !MEDIA.includes(el.tagName)) return;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 1) return;
    const top = r.top + window.scrollY, bot = r.bottom + window.scrollY;
    if (bot <= 0) return;
    iv.push([Math.max(0, top), bot]);
  });
  iv.sort((a, b) => a[0] - b[0]);
  const merged = [];
  for (const s of iv) {
    const last = merged[merged.length - 1];
    if (!last || s[0] > last[1]) merged.push([s[0], s[1]]);
    else last[1] = Math.max(last[1], s[1]);
  }
  let maxGap = 0, gapAt = 0;
  for (let i = 1; i < merged.length; i++) {
    const g = merged[i][0] - merged[i - 1][1];
    if (g > maxGap) { maxGap = g; gapAt = merged[i - 1][1]; }
  }
  const trailing = merged.length ? page - merged[merged.length - 1][1] : page;
  return { page: Math.round(page), maxGap: Math.round(maxGap), gapAt: Math.round(gapAt),
           trailing: Math.round(trailing), blocks: merged.length };
}
"""

BLANK_RATIO = 0.12
BLANK_MIN_PX = 800


def check_blank_bands(measures: dict[int, dict], rep: Report) -> None:
    """Vùng trống LỚN trong trang (giữa hoặc cuối) — chỉ đo được khi trang đã render.

    Lớp lỗi thật đã gặp: trang nền tối dài 8.000px có một băng trống hơn 1.400px ở giữa.
    Ảnh full-page bị thu nhỏ 4-8 lần nên băng đó trông y như phần nền bình thường; và
    phép đo dựa vào "đáy của phần tử sâu nhất" cũng mù, vì container bọc cao bằng cả trang.
    """
    bad = []
    for width, m in sorted(measures.items()):
        page = m.get("page") or 0
        if page <= 0:
            continue
        for label, gap, at in (
            ("giữa trang", m.get("maxGap") or 0, m.get("gapAt") or 0),
            ("cuối trang", m.get("trailing") or 0, page - (m.get("trailing") or 0)),
        ):
            if gap >= BLANK_MIN_PX and gap / page >= BLANK_RATIO:
                bad.append(f"{width}px: trống {gap}px {label} (từ y≈{at}, {gap / page:.0%} chiều cao trang)")
    if bad:
        rep.fail(
            "G16",
            "Vùng trống lớn trong trang",
            "; ".join(bad) + " — soi lát ảnh quanh mốc y đó để xem là chủ ý hay lỗi layout",
        )
    elif measures:
        rep.ok("G16", "Vùng trống lớn trong trang", f"đo {len(measures)} khổ, không có băng trống bất thường")


def take_shots(html_path: Path, out_dir: Path, rep: Report | None = None) -> list[str]:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("ERROR: thiếu Playwright. Chạy: pip install -r requirements.txt", file=sys.stderr)
        return []

    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[str] = []
    measures: dict[int, dict] = {}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            for width in SHOT_WIDTHS:
                page = browser.new_page(
                    viewport={"width": width, "height": 900}, device_scale_factor=1
                )
                page.goto(html_path.resolve().as_uri(), wait_until="load")
                page.wait_for_function(
                    "!document.fonts || document.fonts.status === 'loaded'", timeout=15_000
                )
                # Trang dùng reveal-on-scroll: mọi section dưới màn hình đầu vẫn ở
                # opacity 0, nên ảnh chụp ra BĂNG TRỐNG — trông y như lỗi layout.
                # Cuộn từng bước để IntersectionObserver kịp bắn, rồi ép hiện phần còn sót.
                page.evaluate(
                    """async () => {
                      const step = Math.max(400, window.innerHeight * 0.8);
                      for (let y = 0; y < document.body.scrollHeight; y += step) {
                        window.scrollTo(0, y);
                        await new Promise(r => setTimeout(r, 90));
                      }
                      window.scrollTo(0, 0);
                    }"""
                )
                page.wait_for_timeout(600)
                page.add_style_tag(content=(
                    "*,*::before,*::after{opacity:1 !important;"
                    "animation:none !important;transition:none !important}"
                    # transform chỉ ép ngoài SVG: <g transform> là TOẠ ĐỘ của sơ đồ,
                    # xoá đi thì mọi node dồn về gốc và ảnh trông như trang trống.
                    ":not(svg):not(svg *){transform:none !important;filter:none !important}"
                ))
                page.wait_for_timeout(300)
                try:
                    measures[width] = page.evaluate(MEASURE_JS) or {}
                except Exception:
                    pass
                target = out_dir / f"{html_path.stem}_{width}.png"
                page.screenshot(
                    path=str(target), full_page=True, animations="disabled", caret="hide"
                )
                written.append(str(target))

                # Ảnh full-page của trang dài bị THU NHỎ 4-8 lần khi xem → phần dưới của
                # trang nền tối trông như vùng trống. Nên khổ rộng nhất còn cắt thành lát
                # cao SLICE_H ở tỉ lệ gốc; lát mới là thứ dùng để soi bằng mắt.
                # Cắt lát ở khổ RỘNG NHẤT và khổ HẸP NHẤT. Khổ hẹp là nơi ảnh full-page
                # bị nén mạnh nhất (trang dài gấp 2-3 lần) nên cũng là nơi cần lát nhất.
                if width in (SHOT_WIDTHS[0], SHOT_WIDTHS[-1]):
                    total = int((measures.get(width) or {}).get("page") or 0)
                    for idx in range(MAX_SLICES):
                        y = idx * SLICE_H
                        if y >= total:
                            break
                        h = min(SLICE_H, total - y)
                        if h <= 40:
                            break
                        slice_path = out_dir / f"{html_path.stem}_{width}_lat{idx + 1:02d}.png"
                        page.screenshot(
                            path=str(slice_path), full_page=True, animations="disabled",
                            caret="hide", clip={"x": 0, "y": y, "width": width, "height": h},
                        )
                        written.append(str(slice_path))
                page.close()
        finally:
            browser.close()
    if rep is not None:
        check_blank_bands(measures, rep)
    return written


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--html", required=True, type=Path)
    ap.add_argument("--shots", type=Path, help="Thư mục xuất screenshot full-page 3 khổ")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if not args.html.is_file():
        print(f"ERROR: không thấy file {args.html}", file=sys.stderr)
        return 2

    raw_html = args.html.read_text(encoding="utf-8", errors="replace")
    # Khối <script type="application/json"> là DỮ LIỆU, không phải nội dung trang —
    # soi nó như prose sẽ báo động giả (dấu ba chấm, chữ "chart", mã màu trong payload).
    html = re.sub(
        r"<script[^>]*type=[\"']application/json[\"'][^>]*>.*?</script>",
        "", raw_html, flags=re.S | re.I)
    rep = Report()
    check_fonts(html, rep)
    check_color(html, rep)
    check_structure(html, rep)
    check_motion(html, rep)
    check_charts(html, rep)
    check_storytelling(html, rep)
    check_register(html, rep)
    check_a11y_craft(html, rep)
    check_forbidden_recipes(html, rep)
    check_weight(args.html, rep)

    shots: list[str] = []
    if args.shots:
        shots = take_shots(args.html, args.shots, rep)

    if args.json:
        print(json.dumps({"file": str(args.html), "items": rep.items, "shots": shots},
                         ensure_ascii=False, indent=2))
    else:
        for i in rep.items:
            if i["severity"] == "PASS":
                continue
            mark = "FAIL" if i["severity"] == "FAIL" else "WARN"
            print(f"[{mark}] {i['id']} {i['check']}: {i['detail']}")
        n_pass = len([i for i in rep.items if i["severity"] == "PASS"])
        print(f"\n{n_pass} pass · {len(rep.warnings)} warn · {len(rep.failures)} fail")
        for s in shots:
            print(f"screenshot: {s}")

    return 1 if rep.failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
