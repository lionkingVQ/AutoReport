#!/usr/bin/env python3
"""Lõi dùng chung cho bộ công cụ ĐO XU HƯỚNG THỊ TRƯỜNG (market trends).

Vì sao có file này:
Mỗi nguồn xu hướng (tin báo, Wikipedia, YouTube, Reddit, GDELT, bảng trend nền tảng) trả về
một hình dạng dữ liệu khác nhau. Nếu mỗi script tự chế cách ghi CSV, tự chế cách gọi mạng,
tự chế cách gán chủ đề thì không bao giờ gộp lại thành một bảng đọc được. File này giữ:

  * `fetch`          — gọi mạng có User-Agent thật, tự giải nén gzip, chờ tăng dần khi bị dồn.
  * `rss_items`      — bóc RSS/Atom bằng thư viện chuẩn, không cần cài thêm gì.
  * `SIGNAL_COLS`    — MỘT lược đồ duy nhất cho mọi tín hiệu xu hướng, bất kể nguồn nào.
  * `write_signals`  — ghi/gộp CSV theo lược đồ đó, khử trùng lặp, có BOM để Excel mở đúng.
  * `classify`       — gán NHÃN CHỦ ĐỀ PHỔ QUÁT (thể thao / chính trị / chiến tranh / ...).
  * `market_conf`    — suy tham số nguồn từ mã thị trường, có ghi đè trong config/market_sources.json.
  * `write_manifest` — sổ tay đi kèm mỗi lần kéo: lấy được gì, ở đâu, cái gì hỏng, lệnh chạy lại.

NGUYÊN TẮC BẤT BIẾN — đọc trước khi sửa:
  1. **Không gắn với sản phẩm nào.** Bộ này đo *thị trường đang quan tâm gì*, không đo
     *cái gì liên quan tới app của tôi*. Thị trường đang sốt bóng đá thì báo bóng đá; đang
     nóng chuyện chiến sự thì báo chiến sự. Việc nối tín hiệu về một sản phẩm là việc của
     tầng phân tích phía sau, KHÔNG phải việc của tầng thu thập.
  2. **"0 dòng" là LỖI, không phải "không có tin".** Parser trả rỗng phải báo đỏ để lịch
     chạy biết mà sửa, nếu không nguồn chết âm thầm rồi ba tháng sau mới phát hiện.
  3. **Mọi CSV ghi bằng utf-8-sig.** Repo đã có tiền lệ: đọc thiếu BOM thì cột đầu thành
     `﻿market` và mọi lệnh lọc theo thị trường trả rỗng mà không hề báo lỗi.
  4. **Chỉ dùng thư viện chuẩn của Python.** Người khác `git pull` về là chạy được ngay.

Đầu ra chung: `Raw Data/Market Trends/<nguồn>/...`
"""
from __future__ import annotations

import csv
import gzip
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from html import unescape
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parent))
import registry  # noqa: E402

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from product import raw_dir  # noqa: E402  (bộ giải đường dẫn theo phạm vi sản phẩm)

#: Xu hướng thị trường đo XÃ HỘI của một thị trường — không thuộc sản phẩm nào.
#: Phạm vi khai ở config/data_scopes.json (họ "Market Trends" = global) nên bộ giải trả về
#: gốc repo; đi qua bộ giải thay vì gõ cứng để đổi phạm vi là đổi khai báo, không sửa script.
OUT_ROOT = raw_dir("Market Trends")
SOURCES_CONF = REPO / "config" / "market_sources.json"
TAXONOMY_CONF = REPO / "config" / "topic_taxonomy_universal.json"

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
HEADERS = {
    "User-Agent": UA,
    "Accept": "application/rss+xml,application/atom+xml,application/xml,text/xml,text/html;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip",
}

# ---------------------------------------------------------------- lược đồ chung

#: Một dòng = MỘT tín hiệu xu hướng quan sát được, từ bất kỳ nguồn nào.
SIGNAL_COLS = [
    "market",          # mã thị trường (hoặc WORLD)
    "source",          # google_news | news_outlet | wikipedia | youtube | reddit | gdelt | google_trends | x_trends | tiktok
    "source_detail",   # tên feed/subreddit/ngôn ngữ wiki... để truy ngược
    "observed_at",     # thời điểm MÌNH quan sát (UTC, ISO)
    "date_utc",        # ngày của tín hiệu (UTC)
    "rank",            # thứ hạng trong bảng, rỗng nếu nguồn không xếp hạng
    "item_raw",        # tên/tiêu đề gốc, giữ nguyên chữ bản địa
    "item_norm",       # bản chuẩn hoá để gom cụm liên nguồn
    "context_text",    # câu dài đi kèm (tiêu đề tin, mô tả) — nơi phân loại chủ đề thực sự chạy
    "volume_value",    # số đo, rỗng nếu nguồn không cho
    "volume_type",     # pageviews | views | score | comments | articles | bucket | none
    "lang",            # ngôn ngữ của tín hiệu nếu biết
    "url",
    "extra_json",      # phần riêng của từng nguồn, không làm phình lược đồ chung
]

CLASSIFIED_COLS = SIGNAL_COLS + [
    "topic_primary", "topic_secondary", "is_noise",
    "pause_signal", "polarising", "taxonomy_version",
]

# thứ tự khoá khử trùng lặp — hai lần kéo cùng một thứ chỉ còn một dòng
SIGNAL_KEY = ["market", "source", "source_detail", "date_utc", "item_norm"]

#: Tiền tố của `source_detail` cho dòng sinh ra từ MỘT TRUY VẤN TỪ KHOÁ do người chạy tự gõ.
PROBE_DETAIL_PREFIXES = ("search:", "query:")


def is_probe(row) -> bool:
    """Dòng này có phải do một TRUY VẤN TỪ KHOÁ tự gõ sinh ra (thay vì bảng mặc định của nguồn)?

    VÌ SAO PHẢI TÁCH: hai loại dòng trả lời hai câu hỏi khác nhau. Bảng mặc định (tin đầu trang,
    bảng thịnh hành) trả lời "thị trường đang bận chuyện gì". Truy vấn từ khoá trả lời "có ai nói
    về CÁI TÔI HỎI không" — mẫu do người chọn, nên gộp chung vào cùng ô nguồn sẽ thổi tỷ trọng của
    đúng chủ đề mình vừa hỏi. Đo thật trên dữ liệu 21/08/2026: nhóm thiên tai của một thị trường
    hiện 66% (140/212) khi tính cả dòng truy vấn, chỉ 5,7% (2/35) khi bỏ ra. Nặng hơn, truy vấn
    từ khoá thường mang tên sản phẩm/ngành của người chạy — đúng chỗ nguyên tắc "bộ công cụ không
    biết sản phẩm nào tồn tại" bị phá.

    Dòng probe VẪN giữ trong `Raw Data/` (là dữ liệu thật, có ích cho nghiên cứu ngành); chỉ tầng
    gộp loại nó khỏi bảng tỷ trọng, và chỉ hiện lại khi có cờ --include-probe.
    """
    d = (row.get("source_detail") if isinstance(row, dict) else row) or ""
    return str(d).startswith(PROBE_DETAIL_PREFIXES)


class _WriteLock:
    """Khoá ghi liên tiến trình cho một file CSV — thư viện chuẩn, chạy cả Windows và macOS.

    VÌ SAO CẦN: `write_signals` đọc cả file → gộp trong bộ nhớ → ghi lại toàn bộ. Hai lượt chạy
    song song (cách duy nhất để kéo hàng chục thị trường xong trong ngày) đè lên nhau. Đo thật:
    3 tiến trình ghi 1.200 dòng khác nhau vào cùng file → file cuối còn 800 dòng, MẤT 33%, không
    một dòng lỗi nào. Khoá bằng cách tạo file `.lock` kiểu O_EXCL (nguyên tử trên mọi hệ điều
    hành). Khoá của tiến trình đã chết bị phá sau `stale` giây, để một lần treo không khoá chết
    cả lịch chạy về sau.
    """

    def __init__(self, target: Path, timeout: float = 180.0, stale: float = 900.0):
        self.path = Path(f"{target}.lock")
        self.timeout = timeout
        self.stale = stale

    def __enter__(self):
        start = time.time()
        while True:
            try:
                fd = os.open(str(self.path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                os.write(fd, f"{os.getpid()} {now_utc()}".encode("utf-8"))
                os.close(fd)
                return self
            except FileExistsError:
                try:
                    age = time.time() - self.path.stat().st_mtime
                except OSError:
                    continue
                if age > self.stale:
                    try:
                        self.path.unlink()
                    except OSError:
                        pass
                    continue
                if time.time() - start > self.timeout:
                    raise RuntimeError(
                        f"Không lấy được khoá ghi cho {self.path.name} sau {self.timeout:.0f}s — "
                        f"còn một lượt chạy khác đang ghi cùng file. Chạy lại sau; nếu chắc chắn "
                        f"không còn ai ghi thì xoá {self.path}.")
                time.sleep(0.2)

    def __exit__(self, *exc):
        try:
            self.path.unlink()
        except OSError:
            pass
        return False


# ---------------------------------------------------------------- hạ tầng mạng


class FetchError(RuntimeError):
    """Không lấy được nội dung — kèm lý do nguyên văn để ghi vào bản đồ năng lực."""


def fetch(url: str, *, retries: int = 3, timeout: int = 30,
          headers: dict | None = None, pause: float = 0.0) -> bytes:
    """Tải một URL, trả bytes thô.

    Gặp 429/5xx thì chờ tăng dần rồi thử lại. Hết lượt thì ném FetchError kèm lỗi nguyên văn —
    người gọi bắt lỗi này để ghi vào manifest thay vì để script chết giữa chừng.
    """
    hdrs = dict(HEADERS)
    if headers:
        hdrs.update(headers)
    last = ""
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=hdrs)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read()
                if resp.headers.get("Content-Encoding") == "gzip":
                    raw = gzip.decompress(raw)
                if pause:
                    time.sleep(pause)
                return raw
        except urllib.error.HTTPError as exc:
            last = f"HTTP {exc.code} {exc.reason}"
            if exc.code in (429, 500, 502, 503, 504):
                time.sleep(3 * (attempt + 1))
                continue
            break
        except Exception as exc:  # noqa: BLE001
            last = f"{type(exc).__name__}: {exc}"
            time.sleep(2 * (attempt + 1))
    raise FetchError(f"{url} -> {last}")


def fetch_json(url: str, **kw) -> dict:
    raw = fetch(url, **kw)
    return json.loads(raw.decode("utf-8", "replace"))


# ---------------------------------------------------------------- bóc RSS/Atom


def _txt(node) -> str:
    return "".join(node.itertext()).strip() if node is not None else ""


def _decode_xml(raw: bytes, content_type: str = "") -> str:
    """Giải mã bytes của một feed về chuỗi, ĐỌC ĐÚNG bảng mã mà toà soạn khai.

    Vì sao cần: rất nhiều toà soạn ngoài vùng nói tiếng Anh vẫn phát RSS bằng ISO-8859-1 hoặc
    Windows-1252. Giải mã cứng bằng utf-8 thì chữ có dấu vỡ hàng loạt mà KHÔNG báo lỗi — đo thật
    khi mở một thị trường tiếng Bồ: 99/100 dòng của một tờ và 15/15 dòng của tờ khác đầy ký tự
    thay thế (`investiga��o`). Dữ liệu vẫn "chạy được", chỉ là sai — đúng kiểu hỏng khó phát hiện
    nhất. Thứ tự ưu tiên: khai báo trong chính XML → charset của header → utf-8 → các bảng mã Latin
    thường gặp.
    """
    order: list[str] = []
    head = raw[:400]
    m = re.search(b'encoding=[\'"]([A-Za-z0-9_.-]+)[\'"]', head, re.I)
    if m:
        order.append(m.group(1).decode("ascii", "ignore"))
    m = re.search(r"charset=([\w.-]+)", content_type or "", re.I)
    if m:
        order.append(m.group(1))
    declared = [e for e in order if (e or "").strip()]
    # Bảng mã Latin chỉ được thử KHI toà soạn không khai gì — xem ghi chú "CẠM BẪY" bên dưới.
    order = declared + ["utf-8"] + ([] if declared else ["iso-8859-1", "windows-1252"])

    seen: set[str] = set()
    for enc in order:
        enc = (enc or "").strip().lower()
        if not enc or enc in seen:
            continue
        seen.add(enc)
        try:
            text = raw.decode(enc)
        except (UnicodeDecodeError, LookupError):
            continue
        if "�" not in text:          # không có ký tự thay thế = giải mã đúng
            return text

    # CẠM BẪY: iso-8859-1 map được CẢ 256 byte nên nó KHÔNG BAO GIỜ ném lỗi và không bao giờ
    # sinh ký tự thay thế — tức "giải mã sạch" bằng Latin KHÔNG phải bằng chứng gì cả. Feed
    # khai utf-8 mà lẫn vài byte hỏng sẽ rơi xuống Latin và ra chữ vỡ TOÀN BỘ mà vòng trên
    # coi là thành công. Đo 08/09/2026 trên feed 36氪 (613 KB, khai utf-8, vài byte lỗi giữa
    # file): rơi xuống Latin cho ra "36æ°ª" thay vì "36氪" — sai sạch mà không một dòng lỗi.
    # Nên khi toà soạn ĐÃ KHAI bảng mã, giữ đúng bảng mã đó và chỉ thay mấy byte hỏng.
    for enc in declared:
        try:
            return raw.decode((enc or "").strip().lower(), "replace")
        except LookupError:
            continue
    return raw.decode("utf-8", "replace")  # không ai khai gì thì bó tay, nhưng đã thử hết


_XML_BAD_CTRL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def _repair_xml(text: str) -> str | None:
    """Vá hai kiểu hỏng vỏ XML đã ĐO ĐƯỢC trên feed thật. Không vá được thì trả None.

    (1) Thuộc tính lặp trên thẻ gốc — `xmlns:media` khai hai lần (đo trên feed của
        มติชนสุดสัปดาห์ và ศิลปวัฒนธรรม: khai đúng hai lần y hệt nhau).
    (2) Ký tự điều khiển lọt vào giữa văn bản — bộ đọc chuẩn từ chối cả file vì một byte.
    """
    fixed = _XML_BAD_CTRL.sub("", text)
    m = re.match(r"\s*<\?xml[^>]*\?>\s*|", fixed)
    head_end = m.end() if m else 0
    tag = re.match(r"<([A-Za-z_][\w.:-]*)((?:\s[^>]*)?)>", fixed[head_end:], re.S)
    if tag:
        attrs, seen, out = tag.group(2), set(), []
        for am in re.finditer(r'\s+([\w.:-]+)\s*=\s*(".*?"|\'.*?\')', attrs, re.S):
            if am.group(1) in seen:
                continue
            seen.add(am.group(1))
            out.append(f' {am.group(1)}={am.group(2)}')
        rebuilt = f"<{tag.group(1)}{''.join(out)}>"
        fixed = fixed[:head_end] + rebuilt + fixed[head_end + tag.end():]
    return fixed if fixed != text else None


_LEN_BLOCK = re.compile(r"<(item|entry)(?:\s[^>]*)?>(.*?)</\1\s*>", re.S | re.I)


def _field(block: str, *names: str) -> str:
    for n in names:
        m = re.search(r"<%s(?:\s[^>]*)?>(.*?)</%s\s*>" % (n, n), block, re.S | re.I)
        if not m:
            m = re.search(r'<%s[^>]*\shref\s*=\s*"([^"]+)"' % n, block, re.I)
            if m:
                return m.group(1).strip()
            continue
        v = m.group(1)
        v = re.sub(r"^\s*<!\[CDATA\[(.*?)\]\]>\s*$", r"\1", v, flags=re.S)
        v = re.sub(r"<[^>]+>", " ", v)
        v = unescape(v)
        v = re.sub(r"\s+", " ", v).strip()
        if v:
            return v
    return ""


def _rss_items_lenient(text: str) -> list[dict]:
    """Bóc item bằng biểu thức chính quy khi vỏ XML không cứu được.

    Đánh dấu `_lenient` vào từng dòng để tầng sau biết dòng này đi đường phụ.
    """
    out: list[dict] = []
    for m in _LEN_BLOCK.finditer(text):
        blk = m.group(2)
        title = _field(blk, "title")
        if not title:
            continue
        out.append({
            "title": title,
            "link": _field(blk, "link"),
            "published": _field(blk, "pubDate", "published", "updated"),
            "source": _field(blk, "source"),
            "description": _field(blk, "description", "summary", "content"),
            "_lenient": True,
        })
    return out


def rss_items(raw: bytes, content_type: str = "") -> list[dict]:
    """Bóc RSS 2.0 hoặc Atom bằng thư viện chuẩn.

    Trả danh sách dict: title, link, published, source, description.
    Không phụ thuộc feedparser để giữ zero-setup.

    `content_type` là header của lượt tải (nếu người gọi có) — dùng để đoán bảng mã.
    """
    text = _decode_xml(raw, content_type)
    # vài toà soạn trả XML kèm khoảng trắng/BOM đầu file → cắt tới dấu '<' đầu tiên
    i = text.find("<")
    if i > 0:
        text = text[i:]
    try:
        root = ET.fromstring(text)
    except ET.ParseError as exc:
        # ĐỪNG BỎ FEED VÌ MỘT KÝ TỰ HỎNG. Đo 08/09/2026 trên 752 feed: 16 feed bị bộ đọc
        # chuẩn từ chối, trong đó có ESPN · PBS NewsHour · 36氪 · 中国军网 · 日テレNEWS · UOL —
        # toàn nguồn lớn. Lỗi không nằm ở nội dung mà ở vỏ XML: thuộc tính xmlns lặp, ký tự
        # điều khiển lọt vào, thẻ HTML thô chưa escape trong mô tả. Vá vỏ rồi đọc lại; vẫn
        # không được thì bóc bằng biểu thức chính quy. Đường này CHỈ chạy khi bộ đọc chuẩn
        # đã thất bại, nên feed đang chạy tốt không bị ảnh hưởng.
        repaired = _repair_xml(text)
        root = None
        if repaired is not None:
            try:
                root = ET.fromstring(repaired)
            except ET.ParseError:
                root = None
        if root is None:
            items = _rss_items_lenient(text)
            if items:
                return items
            raise FetchError(f"XML hỏng: {exc}") from exc

    ns = {"atom": "http://www.w3.org/2005/Atom"}
    out: list[dict] = []

    for it in root.iter():
        tag = it.tag.split("}")[-1]
        if tag not in ("item", "entry"):
            continue
        d: dict = {}
        for child in it:
            ctag = child.tag.split("}")[-1]
            if ctag == "title":
                d["title"] = _txt(child)
            elif ctag == "link":
                d["link"] = (child.get("href") or _txt(child) or "").strip()
            elif ctag in ("pubDate", "published", "updated"):
                d.setdefault("published", _txt(child))
            elif ctag == "source":
                d["source"] = _txt(child) or (child.get("url") or "")
            elif ctag in ("description", "summary", "content"):
                d.setdefault("description", _txt(child))
        if d.get("title"):
            out.append(d)
    return out


_RFC822 = [
    "%a, %d %b %Y %H:%M:%S %z", "%a, %d %b %Y %H:%M:%S %Z",
    "%a, %d %b %Y %H:%M %z", "%d %b %Y %H:%M:%S %z",
]


def parse_date(value: str) -> str:
    """Chuẩn hoá mọi kiểu ngày của RSS về YYYY-MM-DD (UTC). Không đoán được thì trả rỗng."""
    v = (value or "").strip()
    if not v:
        return ""
    try:  # ISO 8601
        return datetime.fromisoformat(v.replace("Z", "+00:00")).astimezone(timezone.utc).strftime("%Y-%m-%d")
    except Exception:  # noqa: BLE001
        pass
    for fmt in _RFC822:
        try:
            return datetime.strptime(v, fmt).astimezone(timezone.utc).strftime("%Y-%m-%d")
        except Exception:  # noqa: BLE001
            continue
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", v)
    return f"{m.group(1)}-{m.group(2)}-{m.group(3)}" if m else ""


# ---------------------------------------------------------------- chuẩn hoá text


#: Hạng Unicode được GIỮ trong khoá gom cụm: chữ (L), số (N), dấu phụ của chữ (M).
#: Mọi thứ còn lại — khoảng trắng, dấu câu của MỌI hệ chữ, ký hiệu, emoji — bị bỏ.
KEEP_CATEGORIES = ("L", "N", "M")


def norm_item(text: str) -> str:
    """Khoá gom cụm liên nguồn.

    Hạ chữ thường, chuẩn hoá Unicode NFKC (để 全角 và 半角 khớp nhau), bỏ dấu câu và khoảng trắng.
    GIỮ NGUYÊN ký tự phi-Latin — bỏ dấu hay phiên âm sang Latin sẽ làm mất chính tín hiệu cần đo.

    VÌ SAO LỌC THEO HẠNG UNICODE, KHÔNG LIỆT KÊ DẤU CÂU: bản trước liệt kê tay dấu câu ASCII +
    CJK, nên mọi hệ chữ khác vẫn còn dấu câu trong khoá và KHÔNG gom cụm được — kể cả tiếng Anh
    khi báo dùng nháy cong: `Trump’s deal` ra `trump’sdeal` còn `Trump's deal` ra `trumpsdeal`,
    hai khoá khác nhau cho cùng một tin. Tương tự dấu chấm câu Devanagari `।`, ngoặc kép Nga
    `« »`, emoji trong tên hashtag/video. Lọc theo hạng thì mọi hệ chữ được đối xử như nhau,
    và thêm thị trường mới không phải đi bổ sung bảng dấu câu.
    """
    s = unicodedata.normalize("NFKC", (text or "")).strip().lower()
    return "".join(ch for ch in s if unicodedata.category(ch)[0] in KEEP_CATEGORIES)


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def today_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


# ---------------------------------------------------------------- khai báo thị trường


_SOURCES: dict | None = None


def sources_conf() -> dict:
    global _SOURCES
    if _SOURCES is None:
        if not SOURCES_CONF.exists():
            raise RegistryMissing(f"Thiếu khai báo nguồn: {SOURCES_CONF}")
        _SOURCES = json.loads(SOURCES_CONF.read_text(encoding="utf-8"))
    return _SOURCES


class RegistryMissing(RuntimeError):
    """Thiếu file khai báo. Báo rõ, KHÔNG mượn giá trị của thị trường/sản phẩm khác."""


def _locale_of(code: str) -> tuple[str, bool]:
    """Trả (locale, đã_biết_thật).

    Thị trường chưa khai trong config/markets.json thì KHÔNG có locale. Trước đây chỗ này lặng lẽ
    trả "en" — hậu quả thật đã đo: chạy cho Brazil ra toàn tin tiếng Anh mà không ai biết là do
    thiếu khai báo, tưởng là thị trường đó thật sự đọc tin tiếng Anh. Nay vẫn trả "en" để công cụ
    còn dùng được cho việc dò thị trường mới, nhưng đánh dấu rõ là ĐOÁN, và `resolve_markets` in
    cảnh báo để người chạy biết mà đi khai locale.
    """
    try:
        loc = (registry.market(code).get("locale") or "").strip()
        if loc:
            return loc, True
    except Exception:  # noqa: BLE001
        pass
    return "en", False


def market_conf(code: str) -> dict:
    """Tham số nguồn của một thị trường: suy ra từ registry, rồi phủ bằng ghi đè nếu có.

    Thị trường chưa khai trong market_sources.json vẫn chạy được — trả giá trị suy ra và
    đánh dấu `derived: True` để manifest ghi lại là đang chạy bằng mặc định.
    """
    code = code.strip().upper()
    conf = sources_conf()
    override = (conf.get("markets") or {}).get(code, {})
    locale, locale_known = _locale_of(code)
    lang = locale.split("-")[0]

    gn = {"hl": locale, "gl": code, "ceid": f"{code}:{lang}"}
    gn.update(override.get("google_news") or {})

    out = {
        "code": code,
        "locale": locale,
        "lang": lang,
        "locale_known": locale_known,   # False = đang ĐOÁN tiếng Anh vì thị trường chưa khai
        "derived": not bool(override),
        "google_news": gn,
        "wikipedia_langs": override.get("wikipedia_langs") or [lang],
        "youtube_region": (override.get("youtube_region") or code),
        "reddit_subs": override.get("reddit_subs") or [],
        "news_outlets": override.get("news_outlets") or [],
        "gdelt_sourcecountry": override.get("gdelt_sourcecountry") or code,
        "notes": override.get("wikipedia_note") or "",
    }
    return out


def default_markets() -> list[str]:
    """Danh sách thị trường mặc định = view 'listening' nếu có, nếu không thì view lõi.

    Chỉ tụt về view lõi khi view 'listening' CHƯA ĐƯỢC KHAI — và có nói ra. Mọi lỗi khác
    (view trỏ mã chưa khai, file khai báo hỏng) phải nổ lên: bắt hết `Exception` ở đây thì một
    view khai sai sẽ lặng lẽ đổi luôn tập thị trường của cả lượt chạy.
    """
    try:
        return registry.market_codes("listening")
    except registry.RegistryError as exc:
        if "chưa khai trong config/markets.json" not in str(exc):
            raise
        print("  ⚠ config/markets.json chưa có view 'listening' → tạm dùng view lõi. "
              "Khai `views.listening.codes` để chọn thị trường cho nhánh xu hướng.")
        return registry.market_codes()


def defaults() -> dict:
    return sources_conf().get("defaults") or {}


def declaration_warnings(markets: list[str] | None) -> list[str]:
    """Những chỗ đang chạy bằng giá trị ĐOÁN vì thiếu khai báo — dạng câu để ghi vào manifest.

    Hai loại thiếu khai báo, hậu quả khác nhau nên tách hẳn:
      * thiếu trong `config/markets.json` → không biết locale ⇒ kéo về tin TIẾNG ANH mà tưởng
        là tin bản địa (số vẫn ra, nên không ai phát hiện);
      * ngôn ngữ của thị trường KHÔNG có trong bộ luật chủ đề → gần như mọi dòng rơi vào
        `OTHER`, bảng tỷ trọng chủ đề thành bảng trống mà không có một dòng lỗi nào.
    Danh sách rỗng = không có gì phải cảnh báo.
    """
    out: list[str] = []
    codes = [str(m).strip().upper() for m in (markets or [])]
    codes = [c for c in codes if re.fullmatch(r"[A-Z]{2}", c)]
    if not codes:
        return out

    tiers = taxonomy_lang_tiers()
    full, partial = tiers.get("full") or set(), tiers.get("partial") or set()
    unknown, uncovered, thin = [], [], []
    for code in codes:
        try:
            conf = market_conf(code)
        except Exception:  # noqa: BLE001
            continue
        if not conf.get("locale_known"):
            unknown.append(code)
        elif conf["lang"] in partial and conf["lang"] not in full:
            thin.append(f"{code} ({conf['lang']})")
        elif conf["lang"] not in full:
            uncovered.append(f"{code} ({conf['lang']})")

    if unknown:
        out.append(
            f"CHƯA KHAI THỊ TRƯỜNG: {', '.join(unknown)} không có trong config/markets.json ⇒ "
            f"locale bị ĐOÁN là 'en', nên dữ liệu của các ô này là tin TIẾNG ANH, không phải tin "
            f"bản địa. Khai `locale` (và nguồn bản địa trong config/market_sources.json) rồi kéo "
            f"lại trước khi dùng số.")
    if thin:
        out.append(
            f"BỘ LUẬT CHỦ ĐỀ PHỦ MỎNG: {', '.join(thin)} đang ở mức `partial` trong "
            f"config/topic_taxonomy_universal.json — mức `partial` do cổng đo `taxonomy_script_"
            f"coverage()` chấm (số nhánh từ khoá trên mỗi nhóm quá thưa). Bảng tỷ trọng chủ đề của "
            f"các ô này nói về ĐỘ MỎNG CỦA TỪ ĐIỂN nhiều hơn nói về thị trường; tỷ lệ `OTHER` THẬT "
            f"do bước gộp tự tính và in ngay trong báo cáo — đọc số đó, đừng đoán. Bổ sung nhánh "
            f"ngôn ngữ vào `topics[].pattern` rồi mới dùng số.")
    if uncovered:
        out.append(
            f"BỘ LUẬT CHỦ ĐỀ CHƯA PHỦ NGÔN NGỮ: {', '.join(uncovered)} — "
            f"config/topic_taxonomy_universal.json chỉ khai từ khoá cho "
            f"{', '.join(sorted(taxonomy_langs()))}. Các ô này sẽ có tỷ lệ `OTHER` rất cao; đó là "
            f"THIẾU TỪ KHOÁ, KHÔNG phải 'thị trường không quan tâm gì'. Bổ sung nhánh ngôn ngữ vào "
            f"`topics[].pattern` (và thêm mã vào `languages`) trước khi đọc bảng tỷ trọng chủ đề.")
    return out


# ---------------------------------------------------------------- phân loại chủ đề


_TAX: dict | None = None
_COMPILED: list[tuple[str, re.Pattern]] = []
_NOISE: re.Pattern | None = None
_PAUSE: re.Pattern | None = None


class TaxonomyInvalid(RuntimeError):
    """Bộ luật chủ đề sai định dạng. Báo NGAY lúc nạp, không để chạy tiếp rồi ra số sai."""


def _check_pattern(where: str, pat: str) -> re.Pattern:
    """Cổng kiểm một mẫu trước khi dùng — bắt đúng những lỗi hay mắc khi thêm nhóm chủ đề mới.

    Bẫy số một, đã mắc thật khi thêm nhóm mới: trong JSON, MỘT gạch chéo + b là **KÝ TỰ
    BACKSPACE**, không phải word-boundary của regex. Muốn word-boundary thì trong JSON phải
    viết HAI gạch chéo + b. Mẫu viết sai kiểu này KHÔNG
    báo lỗi, chỉ âm thầm không bao giờ khớp — nhóm chủ đề mới sẽ rỗng mà không ai hiểu vì sao.
    """
    # Chuẩn hoá NFKC CHÍNH CÁI MẪU, vì `classify` chuẩn hoá NFKC văn bản đem so khớp. Không làm
    # cả hai bên là hỏng lặng lẽ ở những hệ chữ mà NFKC có thay đổi thật: tiếng Thái `ำ` bị NFKC
    # tách thành hai ký tự, nên token `น้ำท่วม` viết trong bộ luật KHÔNG còn khớp câu tin đã chuẩn
    # hoá — đo thật: câu ví dụ lụt lội tiếng Thái rơi vào OTHER dù token có sẵn. NFKC không đụng tới
    # ký tự ASCII nên cú pháp regex an toàn.
    pat = unicodedata.normalize("NFKC", pat)
    ctrl = sorted({ord(c) for c in pat if ord(c) < 32})
    if ctrl:
        raise TaxonomyInvalid(
            f"{where}: mẫu chứa ký tự điều khiển {ctrl} — gần như chắc chắn là do trong JSON "
            f"viết MỘT gạch chéo + b thay vì HAI (JSON đọc một gạch thành ký tự backspace). "
            f"Trong file JSON phải viết hai gạch chéo + b mới ra word-boundary của regex.")
    try:
        return re.compile(pat, re.I | re.U)
    except re.error as exc:
        raise TaxonomyInvalid(f"{where}: mẫu không biên dịch được ({exc})") from exc


def _load_taxonomy() -> dict:
    global _TAX, _COMPILED, _NOISE, _PAUSE
    if _TAX is not None:
        return _TAX
    if not TAXONOMY_CONF.exists():
        raise RegistryMissing(f"Thiếu bộ luật chủ đề: {TAXONOMY_CONF}")
    _TAX = json.loads(TAXONOMY_CONF.read_text(encoding="utf-8"))

    topics = _TAX.get("topics")
    if not isinstance(topics, list) or not topics:
        raise TaxonomyInvalid("Bộ luật chủ đề không có mục `topics` nào")

    seen: set[str] = set()
    _COMPILED = []
    for i, t in enumerate(topics):
        for field in ("code", "label_vi", "pattern"):
            if not str(t.get(field, "")).strip():
                raise TaxonomyInvalid(f"topics[{i}] thiếu trường bắt buộc `{field}`")
        code = t["code"]
        if code in seen:
            raise TaxonomyInvalid(f"Mã nhóm chủ đề bị trùng: {code}")
        if code == "OTHER":
            raise TaxonomyInvalid("`OTHER` là nhãn mặc định của hệ, không khai thành nhóm")
        seen.add(code)
        _COMPILED.append((code, _check_pattern(f"topics[{i}] {code}", t["pattern"])))

    _NOISE = _check_pattern("noise", _TAX["noise"]["pattern"])
    _PAUSE = _check_pattern("sensitive.pause_signal",
                            _TAX["sensitive"]["pause_signal"]["extra_pattern"])

    # Nhóm khai trong `sensitive` phải là nhóm có thật, nếu không cờ sẽ im lặng không bao giờ bật
    for key in ("pause_signal", "polarising"):
        for code in (_TAX["sensitive"].get(key, {}).get("topics") or []):
            if code not in seen:
                raise TaxonomyInvalid(
                    f"sensitive.{key} trỏ tới nhóm không tồn tại: {code}")
    return _TAX


def taxonomy_version() -> str:
    return _load_taxonomy().get("version", "u?")


def taxonomy_langs() -> set[str]:
    """Những ngôn ngữ mà bộ luật chủ đề KHAI là có từ khoá.

    Bộ luật là một biểu thức đa ngôn ngữ gộp, không tự nói được nó phủ ngôn ngữ nào — nên danh
    sách phải KHAI TAY trong `languages` của file bộ luật. Chưa khai thì trả tập rỗng và mọi cảnh
    báo phủ-ngôn-ngữ tự tắt (không đoán bừa là đã phủ).
    """
    return {l for tier in taxonomy_lang_tiers().values() for l in tier}


def taxonomy_lang_tiers() -> dict[str, set[str]]:
    """Ngôn ngữ theo MỨC PHỦ: {"full": {...}, "partial": {...}}.

    Vì sao cần tách mức: đo thật 21/08/2026 trên 510 tiêu đề Google News Brazil (ngôn ngữ `pt`,
    đang khai ở mức `partial`) — 65% dòng rơi vào `OTHER`, so với 49% ở VN và 32% ở TW. Nghĩa là
    "chạy được" và "đo được" là hai chuyện: phủ mỏng thì bảng tỷ trọng chủ đề vẫn in ra số, chỉ là
    số đó nói về ĐỘ MỎNG CỦA TỪ ĐIỂN chứ không nói về thị trường.
    """
    langs = _load_taxonomy().get("languages") or []
    if not isinstance(langs, dict):
        langs = {"full": langs}
    return {tier: {str(x).split("-")[0].strip().lower() for x in (vals or []) if str(x).strip()}
            for tier, vals in langs.items() if isinstance(vals, list)}


#: Hệ chữ nhận diện được NGÔN NGỮ của một nhánh từ khoá trong bộ luật.
#: Chữ Hán dùng chung cho nhiều ngôn ngữ nên nhánh Hán tính cho cả `ja` và `zh`; hiragana/
#: katakana chỉ có ở `ja`, Hangul chỉ ở `ko`, dấu thanh chỉ ở `vi`. Ngôn ngữ viết bằng Latin trần
#: (en, id, es…) KHÔNG đếm được theo hệ chữ — với chúng, cổng kiểm dựa vào `examples`.
_SCRIPT_RE = {
    "hiragana_katakana": re.compile(r"[\u3040-\u30ff]"),
    "han": re.compile(r"[\u3400-\u9fff]"),
    "hangul": re.compile(r"[\uac00-\ud7af]"),
    "thai": re.compile(r"[\u0e00-\u0e7f]"),
    "viet": re.compile(r"[ăâđêôơưàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ]",
                       re.I),
}

#: Ngôn ngữ đếm được bằng hệ chữ — cổng `full` chỉ chấm được những ngôn ngữ này.
MEASURABLE_LANGS = ("ja", "zh", "ko", "th", "vi")


def script_lang(text: str) -> str:
    """Đoán ngôn ngữ của một câu/nhánh theo HỆ CHỮ. Latin trần trả 'latin' (không đoán tiếp)."""
    t = text or ""
    if _SCRIPT_RE["hiragana_katakana"].search(t):
        return "ja"
    if _SCRIPT_RE["hangul"].search(t):
        return "ko"
    if _SCRIPT_RE["thai"].search(t):
        return "th"
    if _SCRIPT_RE["han"].search(t):
        return "zh"
    if _SCRIPT_RE["viet"].search(t):
        return "vi"
    return "latin"


def taxonomy_script_coverage() -> dict[str, dict]:
    """Đếm ĐỘ DÀY từ điển của từng ngôn ngữ đếm được: mỗi nhóm chủ đề có bao nhiêu nhánh.

    VÌ SAO CẦN: mức `full`/`partial` trong `languages` trước đây KHAI TAY, và khai sai — một ngôn
    ngữ chỉ có 1 nhánh ở nhóm công nghệ và 3 nhánh trung vị vẫn được khai `full`, đo chức năng thì
    một nửa câu mẫu rơi vào `OTHER`. Nay tự-kiểm ĐO rồi so với khai báo: `full` đòi mỗi nhóm ≥2
    nhánh và trung vị ≥4 nhánh. Khai quá tay là tự-kiểm báo đỏ, không chờ ai phát hiện qua bảng.

    Trả {lang: {"min": .., "median": .., "total": ..}} cho các ngôn ngữ trong MEASURABLE_LANGS.
    """
    tax = _load_taxonomy()
    per: dict[str, list[int]] = {l: [] for l in MEASURABLE_LANGS}
    for t in tax["topics"]:
        branches = [b for b in str(t["pattern"]).split("|") if b.strip()]
        hira_kata = [b for b in branches if _SCRIPT_RE["hiragana_katakana"].search(b)]
        han = [b for b in branches if _SCRIPT_RE["han"].search(b)]
        per["ja"].append(len(set(hira_kata) | set(han)))   # `ja` dùng cả hiragana/katakana và Hán
        per["zh"].append(len([b for b in han if b not in set(hira_kata)]))
        per["ko"].append(len([b for b in branches if _SCRIPT_RE["hangul"].search(b)]))
        per["th"].append(len([b for b in branches if _SCRIPT_RE["thai"].search(b)]))
        per["vi"].append(len([b for b in branches if _SCRIPT_RE["viet"].search(b)]))
    out = {}
    for lang, vals in per.items():
        vs = sorted(vals)
        mid = len(vs) // 2
        median = vs[mid] if len(vs) % 2 else (vs[mid - 1] + vs[mid]) / 2
        out[lang] = {"min": min(vs) if vs else 0, "median": median, "total": sum(vs)}
    return out


def classify(item: str, context: str = "") -> dict:
    """Gán nhãn chủ đề phổ quát cho một tín hiệu.

    Phân loại chạy trên CHUỖI GHÉP (tên + ngữ cảnh) vì tên xu hướng thường là danh từ riêng
    rất ngắn mà không từ điển nào phủ nổi; câu ngữ cảnh (tiêu đề tin) mới là chỗ có tín hiệu.

    Trả: topic_primary, topic_secondary, is_noise, pause_signal, polarising.
    Không khớp gì → OTHER. Đây là kết quả HỢP LỆ, không phải lỗi.
    """
    tax = _load_taxonomy()
    # Chuẩn hoá NFKC BẢN ĐEM SO KHỚP (chữ gốc trong `item_raw`/`context_text` không bị chạm):
    # báo Nhật/Trung dùng chữ Latin TOÀN RỘNG rất nhiều (`ＮＡＴＯ`, `ＥＶ`, `ＡＩ`) trong khi token
    # Latin của bộ luật viết bằng chữ nửa rộng, nên không chuẩn hoá thì `ＮＡＴＯ首脳会議` rơi vào
    # OTHER còn `NATO首脳会議` vào đúng nhóm xung đột — cùng một tin, hai kết quả.
    item = unicodedata.normalize("NFKC", item or "")
    context = unicodedata.normalize("NFKC", context or "")
    blob = f"{item} {context}".strip()
    if not blob:
        return {"topic_primary": "OTHER", "topic_secondary": "", "is_noise": 0,
                "pause_signal": 0, "polarising": 0, "taxonomy_version": tax.get("version", "u?")}

    noise = 1 if _NOISE.search(item or "") else 0

    hits: list[str] = []
    for code, pat in _COMPILED:
        if pat.search(blob):
            hits.append(code)
        if len(hits) >= 2:
            break

    primary = hits[0] if hits else "OTHER"
    secondary = hits[1] if len(hits) > 1 else ""

    pause_topics = set(tax["sensitive"]["pause_signal"]["topics"])
    pause = 1 if (primary in pause_topics or secondary in pause_topics
                  or bool(_PAUSE.search(blob))) else 0
    pol_topics = set(tax["sensitive"]["polarising"]["topics"])
    pol = 1 if (primary in pol_topics or secondary in pol_topics) else 0

    return {"topic_primary": primary, "topic_secondary": secondary, "is_noise": noise,
            "pause_signal": pause, "polarising": pol, "taxonomy_version": tax.get("version", "u?")}


# ---------------------------------------------------------------- ghi dữ liệu


def signal(market: str, source: str, *, source_detail: str = "", date_utc: str = "",
           rank="", item_raw: str = "", context_text: str = "", volume_value="",
           volume_type: str = "none", lang: str = "", url: str = "",
           extra: dict | None = None, observed_at: str = "") -> dict:
    """Dựng một dòng đúng lược đồ chung. Dùng hàm này thay vì tự tạo dict để khỏi lệch cột."""
    raw = (item_raw or "").strip()
    return {
        "market": market,
        "source": source,
        "source_detail": source_detail,
        "observed_at": observed_at or now_utc(),
        "date_utc": date_utc or today_utc(),
        "rank": rank,
        "item_raw": raw,
        "item_norm": norm_item(raw),
        "context_text": (context_text or "").strip().replace("\n", " ")[:600],
        "volume_value": volume_value,
        "volume_type": volume_type,
        "lang": lang,
        "url": url,
        "extra_json": json.dumps(extra, ensure_ascii=False) if extra else "",
    }


def write_signals(path: Path, rows: list[dict], *, cols: list[str] | None = None,
                  key_cols: list[str] | None = None) -> tuple[int, int]:
    """Gộp `rows` vào CSV tại `path`, khử trùng lặp theo khoá. Trả (số dòng mới, tổng dòng).

    Dòng mới ghi đè dòng cũ cùng khoá — lần kéo sau coi là bản cập nhật của cùng quan sát.

    `item_norm` của dòng CŨ được TÍNH LẠI khi nạp: nó là cột dẫn xuất do chính bộ công cụ này
    sinh ra, và nó nằm trong khoá khử trùng lặp. Luật chuẩn hoá mà đổi (đã đổi thật: bản trước
    chỉ bỏ dấu câu ASCII + CJK nên 9,13% dòng đã lưu mang khoá sai) thì dòng cũ và dòng mới của
    CÙNG một mục sẽ không gặp nhau nữa và file sinh ra hai bản. Tính lại lúc nạp thì file tự lành
    ở lần ghi kế tiếp; `item_raw` — dữ liệu thô thật — không bị chạm.
    """
    cols = cols or SIGNAL_COLS
    key_cols = key_cols or SIGNAL_KEY
    path.parent.mkdir(parents=True, exist_ok=True)

    # KHOÁ + GHI NGUYÊN TỬ: cả cụm đọc-gộp-ghi phải nằm trong MỘT khoá, nếu không hai lượt chạy
    # song song đọc cùng bản cũ rồi lần lượt đè nhau (đo thật: mất 33% dòng, im lặng). Ghi ra file
    # tạm rồi `os.replace` để lượt chạy bị ngắt giữa đường không để lại file cụt.
    with _WriteLock(path):
        existing: dict[tuple, dict] = {}
        if path.exists():
            with path.open("r", encoding="utf-8-sig", newline="") as fh:
                for r in csv.DictReader(fh):
                    if r.get("item_raw"):
                        r["item_norm"] = norm_item(r["item_raw"])
                    existing[tuple(r.get(c, "") for c in key_cols)] = r

        before = len(existing)
        for r in rows:
            existing[tuple(str(r.get(c, "")) for c in key_cols)] = r

        tmp = Path(f"{path}.tmp{os.getpid()}")
        with tmp.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
            w.writeheader()
            for r in existing.values():
                w.writerow({c: r.get(c, "") for c in cols})
        os.replace(tmp, path)

    return len(existing) - before, len(existing)


def read_signals(path: Path) -> list[dict]:
    """Đọc CSV tín hiệu. LUÔN dùng utf-8-sig — xem nguyên tắc 3 ở đầu file."""
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def write_manifest(path: Path, *, tool: str, command: str, markets: list[str],
                   results: list[dict], caveats: list[str] | None = None) -> None:
    """Sổ tay đi kèm mỗi lần kéo — theo khuôn 'bản đồ năng lực' của repo.

    Ghi rõ nguồn nào chạy được, nguồn nào hỏng và hỏng vì lý do NGUYÊN VĂN. Không có sổ này
    thì lần sau người khác lại đi dò lại đúng những thứ đã biết là chặn.

    Sổ này TỰ THÊM cảnh báo về thị trường/ngôn ngữ chưa khai (xem `declaration_warnings`):
    cảnh báo in ra màn hình thì trôi mất cùng cửa sổ terminal, còn dữ liệu thì sống mãi trong
    `Raw Data/`. Ai đọc lại bảng ba tháng sau phải thấy được ô nào lấy bằng giá trị ĐOÁN.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    caveats = list(caveats or []) + declaration_warnings(markets)
    lines = [
        f"# Manifest — {tool}",
        "",
        f"- Chạy lúc: `{now_utc()}`",
        f"- Lệnh tái lập: `{command}`",
        f"- Thị trường: {', '.join(markets) if markets else '(không)'}",
        "",
        "## Bản đồ năng lực lần chạy này",
        "",
        "| Thị trường | Nguồn | Trạng thái | Số dòng | Ghi chú / lỗi nguyên văn |",
        "|---|---|---|---|---|",
    ]
    for r in results:
        note = str(r.get("note", "")).replace("|", "/").replace("\n", " ")[:300]
        lines.append(
            f"| {r.get('market','')} | {r.get('source','')} | {r.get('status','')} "
            f"| {r.get('rows', 0)} | {note} |"
        )
    if caveats:
        lines += ["", "## Cảnh báo phương pháp", ""]
        lines += [f"- {c}" for c in caveats]
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def out_dir(source: str) -> Path:
    d = OUT_ROOT / source
    d.mkdir(parents=True, exist_ok=True)
    return d


# ---------------------------------------------------------------- tiện ích CLI


def add_common_args(ap) -> None:
    """Bộ tham số chung cho mọi puller — giữ giao diện dòng lệnh nhất quán."""
    ap.add_argument("--markets", help="Danh sách mã thị trường, ngăn bằng dấu phẩy. Bỏ trống = mặc định trong registry.")
    ap.add_argument("--out", help="Thư mục ghi đè (mặc định: Raw Data/Market Trends/<nguồn>/)")
    ap.add_argument("--dry-run", action="store_true", help="Chỉ in kế hoạch gọi, không tải gì.")
    ap.add_argument("--check-sources", action="store_true", help="Chỉ kiểm nguồn còn sống hay không, không ghi dữ liệu.")
    ap.add_argument("--pause", type=float, default=None, help="Giãn cách giữa các lượt gọi (giây).")
    ap.add_argument("--allow-guessed-locale", action="store_true",
                    help="Cho chạy cả thị trường CHƯA khai trong config/markets.json (locale bị "
                         "ĐOÁN là 'en'). Mặc định: DỪNG, vì dữ liệu lấy bằng locale đoán là tin "
                         "tiếng Anh mang nhãn thị trường khác.")


def resolve_markets(arg: str | None, *, allow_guessed: bool = False) -> list[str]:
    """Chốt danh sách thị trường. DỪNG LẠI nếu có thị trường chưa khai locale.

    Luật của repo: thiếu khai báo thì BÁO LỖI, không lặng lẽ mượn giá trị khác. Bản trước chỉ in
    cảnh báo rồi ghi tiếp — hậu quả đã đo: bảng bách khoa mở của một thị trường mới trùng khít
    200/200 dòng với bảng tiếng Anh của Mỹ, tức "xu hướng thị trường mới" thật ra là bản sao xu
    hướng Mỹ dán nhãn khác, mà trạng thái vẫn 0 nguồn hỏng. Cảnh báo trên màn hình trôi mất cùng
    cửa sổ terminal, còn dữ liệu thì sống mãi trong `Raw Data/`.

    Vẫn giữ đường DÒ thị trường mới, nhưng phải nói ra bằng cờ `--allow-guessed-locale` (chế độ
    `--dry-run` / `--check-sources` tự cho qua vì không ghi dòng nào).
    """
    codes = ([m.strip().upper() for m in arg.split(",") if m.strip()]
             if arg else default_markets())
    for warn in declaration_warnings(codes):
        print(f"  ⚠ {warn}")
    guessed = []
    for c in codes:
        if not re.fullmatch(r"[A-Z]{2}", c):
            continue
        try:
            if not market_conf(c).get("locale_known"):
                guessed.append(c)
        except Exception:  # noqa: BLE001
            guessed.append(c)
    if guessed and not allow_guessed:
        raise SystemExit(
            f"DỪNG — chưa khai thị trường: {', '.join(guessed)} không có trong config/markets.json "
            f"nên locale bị ĐOÁN là 'en'. Ghi dữ liệu bằng locale đoán = kéo về tin TIẾNG ANH rồi "
            f"dán nhãn thị trường này (đã đo: bảng bách khoa mở trùng 200/200 dòng với bảng của Mỹ). "
            f"Chọn một trong hai: (1) khai `locale` + nguồn bản địa rồi chạy lại — cách đúng; "
            f"(2) đang CỐ Ý dò thị trường mới thì thêm cờ --allow-guessed-locale (manifest sẽ ghi rõ "
            f"ô nào lấy bằng giá trị đoán).")
    return codes


def _as_int(v) -> int:
    try:
        return int(str(v).strip() or 0)
    except ValueError:
        return 0


def report(results: list[dict]) -> int:
    """In tóm tắt cuối mỗi lần chạy. Mã thoát ≠ 0 khi CÓ thị trường nào không ra dòng nào.

    Bản trước chỉ trả 1 khi TỔNG = 0 dòng — nên chạy 20 thị trường mà 19 thị trường trắng vẫn
    thoát 0, lịch chạy tự động không thấy gì bất thường. Đo thật: chạm trần lượt gọi
    (`--max-requests`) làm rơi hẳn một thị trường, mã thoát vẫn 0.
    """
    ok = [r for r in results if r.get("status") == "OK"]
    fail = [r for r in results if r.get("status") != "OK"]
    total = sum(_as_int(r.get("rows", 0)) for r in results)
    print(f"\n== Tổng: {total} dòng · {len(ok)} nguồn chạy được · {len(fail)} nguồn hỏng/trống")
    for r in fail:
        print(f"   [{r.get('status')}] {r.get('market','')} {r.get('source','')}: {str(r.get('note',''))[:160]}")
    if total == 0:
        print("   ⚠ KHÔNG lấy được dòng nào — coi đây là LỖI, không phải 'thị trường không có tin'.")
        return 1
    per_market: dict[str, int] = {}
    for r in results:
        k = str(r.get("market") or "?")
        per_market[k] = per_market.get(k, 0) + _as_int(r.get("rows", 0))
    empty = sorted(m for m, n in per_market.items() if n == 0)
    if empty:
        print(f"   ⚠ {len(empty)}/{len(per_market)} thị trường KHÔNG ra dòng nào: {', '.join(empty)}"
              f" — coi là LỖI của lượt chạy (thường do chạm trần --max-requests, nguồn chết, hoặc "
              f"chưa khai nguồn bản địa). Kéo lại riêng các thị trường này rồi mới dựng báo cáo.")
        return 1
    return 0


def _selftest() -> int:
    """Tự kiểm nhanh, không chạm mạng: `python scripts/trendkit.py`."""
    print("== trendkit self-test ==")
    assert norm_item(" Hello, World! ") == "helloworld"
    assert norm_item("全角　テスト") == "全角テスト"   # NFKC: khoảng trắng toàn rộng bị chuẩn hoá
    assert norm_item("Bóng Đá") == "bóngđá"
    # dấu câu của MỌI hệ chữ phải rụng, không chỉ ASCII + CJK — nếu không thì hai nguồn viết cùng
    # một tin bằng nháy thẳng và nháy cong sẽ thành hai dòng khác nhau
    assert norm_item("Trump’s deal") == norm_item("Trump's deal") == "trumpsdeal"
    assert norm_item("चुनाव।") == "चुनाव"          # dấu chấm câu Devanagari
    assert norm_item("«Выборы»") == "выборы"        # ngoặc kép kiểu Nga
    assert norm_item("ラーメン🍜") == "ラーメン"        # emoji trong tên hashtag/video
    assert norm_item("台風18号") == "台風18号"         # chữ + số phải giữ nguyên

    cases = [
        ("World Cup final tonight", "", "SPORT"),
        ("Israel Iran ceasefire talks", "missile strike reported", "WAR_CONFLICT"),
        ("決勝トーナメント", "サッカー代表チームの決勝戦", "SPORT"),
        ("giá xăng hôm nay", "giá xăng dầu tăng theo giá thế giới", "ECONOMY_FINANCE"),
        ("gempa magnitudo 6", "gempa mengguncang wilayah", "DISASTER_WEATHER"),
        ("bầu cử quốc hội", "kết quả bầu cử được công bố", "POLITICS_GOV"),
        ("ChatGPT", "OpenAI ra mắt mô hình mới", "TECH_AI"),
        ("AI chip demand surges", "chipmaker says AI demand up", "TECH_AI"),
        # BẪY ĐA NGÔN NGỮ: "ai" là một TỪ THẬT trong tiếng Việt ("ai" = người nào). Mẫu cũ dùng
        # `\bai\b` không phân biệt hoa thường nên mọi câu tiếng Việt có chữ "ai" bị gán TECH_AI.
        # Nay chỉ nhận "AI" viết hoa, hoặc "ai" đi kèm từ chỉ công nghệ.
        ("Ai cũng bất ngờ", "ai cũng bất ngờ trước quyết định này", "OTHER"),
    ]
    bad = 0
    for item, ctx, want in cases:
        got = classify(item, ctx)["topic_primary"]
        flag = "OK " if got == want else "SAI"
        if got != want:
            bad += 1
        print(f"  {flag} {item[:32]:<34} -> {got} (mong đợi {want})")

    n = classify("Main Page", "")
    print(f"  {'OK ' if n['is_noise'] else 'SAI'} nhận diện trang hệ thống là nhiễu")

    # cổng kiểm bộ luật: mẫu bị JSON dịch thành ký tự backspace phải bị bắt ngay.
    # Viết bằng "\x08" chứ KHÔNG dán ký tự điều khiển thật vào mã nguồn — dán thẳng thì
    # công cụ dọn file lẫn người đọc đều không thấy nó nằm ở đây.
    try:
        _check_pattern("thử", "\x08cars?\x08")
        print("  SAI cổng kiểm KHÔNG bắt được mẫu viết sai escape trong JSON")
        bad += 1
    except TaxonomyInvalid:
        print("  OK  cổng kiểm bắt được mẫu viết sai escape (JSON 1 gạch vs 2 gạch)")
    try:
        _check_pattern("thử", "(chưa đóng ngoặc")
        print("  SAI cổng kiểm KHÔNG bắt được mẫu hỏng cú pháp")
        bad += 1
    except TaxonomyInvalid:
        print("  OK  cổng kiểm bắt được mẫu hỏng cú pháp")
    p = classify("earthquake death toll rises", "")
    print(f"  {'OK ' if p['pause_signal'] else 'SAI'} nhận diện tín hiệu nên hoãn lịch")

    for code in default_markets()[:6]:
        c = market_conf(code)
        print(f"  {code}: hl={c['google_news']['hl']} gl={c['google_news']['gl']} "
              f"wiki={','.join(c['wikipedia_langs'])} yt={c['youtube_region']} "
              f"{'(suy ra)' if c['derived'] else '(có khai báo)'}"
              f"{'' if c['locale_known'] else ' ⚠ locale đoán'}")

    # ---- cổng phủ nhóm: MỌI nhóm chủ đề phải có ví dụ kiểm trong chính bộ luật ----
    # Vì sao: hai nhóm thêm sau (xe cộ, nhà đất) từng lọt lưới vì bộ ca kiểm viết tay ở trên
    # không có ca nào của chúng — mẫu hỏng mà tự-kiểm vẫn PASS. Nay ví dụ nằm TRONG config, nên
    # thêm nhóm mới là tự có ca kiểm; thêm nhóm mà quên ví dụ thì cổng này báo đỏ.
    _tax = _load_taxonomy()
    no_ex = [x["code"] for x in _tax["topics"] if not x.get("examples")]
    if no_ex:
        bad += len(no_ex)
        print(f"  SAI {len(no_ex)} nhóm CHƯA có 'examples' trong bộ luật: {', '.join(no_ex)}")
    n_ex = 0
    for topic in _tax["topics"]:
        for ex in topic.get("examples") or []:
            n_ex += 1
            got = classify(ex, "")["topic_primary"]
            if got != topic["code"]:
                bad += 1
                print(f"  SAI ví dụ của {topic['code']} rơi vào {got}: {ex[:60]}")
    print(f"  {'OK ' if not no_ex else 'SAI'} phủ nhóm: "
          f"{len(_tax['topics'])} nhóm · {n_ex} ví dụ chạy từ chính bộ luật")

    # ---- cổng ĐỘ DÀY TỪ ĐIỂN: mức `full` phải ĐO ĐƯỢC, không khai tay ----
    cov = taxonomy_script_coverage()
    tiers = taxonomy_lang_tiers()
    full = tiers.get("full") or set()
    for lang in MEASURABLE_LANGS:
        c = cov[lang]
        ok_full = c["min"] >= 2 and c["median"] >= 4
        if lang in full and not ok_full:
            bad += 1
            print(f"  SAI `{lang}` khai `full` nhưng từ điển quá thưa "
                  f"(nhóm mỏng nhất {c['min']} nhánh, trung vị {c['median']}) — "
                  f"chuyển sang `partial` trong config/topic_taxonomy_universal.json, hoặc viết "
                  f"thêm nhánh cho tới khi mỗi nhóm ≥2 và trung vị ≥4.")
        elif lang not in full and ok_full:
            print(f"  ⓘ `{lang}` đã đủ dày (nhóm mỏng nhất {c['min']}, trung vị {c['median']}) "
                  f"→ có thể nâng lên `full`.")
    print("  OK  độ dày từ điển: "
          + " · ".join(f"{l}={cov[l]['total']}(min {cov[l]['min']})" for l in MEASURABLE_LANGS))

    # ---- cổng VÍ DỤ THEO NGÔN NGỮ: mọi ngôn ngữ `full` phải có ca kiểm bằng chính tiếng đó ----
    # Vì sao: 40 ví dụ đầu tiên chỉ có hai hệ chữ ngoài Latin (`ja`, `vi`) — nghĩa là hơn một phần ba
    # từ điển (nhánh Hán/Hàn/Thái) KHÔNG có một ca kiểm nào. Viết sai chữ ở những nhánh đó thì
    # chúng rỗng vĩnh viễn mà tự-kiểm vẫn PASS — đúng dạng lỗi đã gây ra vụ ký tự backspace.
    ex_lang: dict[str, int] = {}
    for topic in _tax["topics"]:
        for ex in topic.get("examples") or []:
            ex_lang[script_lang(ex)] = ex_lang.get(script_lang(ex), 0) + 1
    for lang in sorted(full):
        need = 2 if lang in MEASURABLE_LANGS else 0
        have = ex_lang.get(lang, 0)
        if lang not in MEASURABLE_LANGS:      # en/id/… viết bằng Latin trần → đếm chung
            continue
        if have < need:
            bad += 1
            print(f"  SAI ngôn ngữ `{lang}` khai `full` nhưng chỉ có {have} câu ví dụ "
                  f"(cần ≥{need}) — thêm `examples` bằng chính tiếng đó vào topics[].")
    if ex_lang.get("latin", 0) < 4:
        bad += 1
        print(f"  SAI chỉ có {ex_lang.get('latin', 0)} câu ví dụ viết bằng Latin trần (cần ≥4) — "
              f"đó là ca kiểm duy nhất cho các ngôn ngữ không đếm được bằng hệ chữ (en/id/es/pt).")
    print(f"  OK  ví dụ theo ngôn ngữ: "
          + " · ".join(f"{k}={v}" for k, v in sorted(ex_lang.items())))

    # ---- cổng TÀI LIỆU: số nhóm ghi trong docs phải khớp bộ luật ----
    # Hai lượt sửa song song từng để docs nói "17 nhóm" ở một chỗ và "18 nhóm" ở chỗ khác, không
    # cổng nào bắt. Cổng này soi đúng hai cách diễn đạt dưới đây, nên docs cứ dùng chúng.
    doc = REPO / "docs" / "market-trends-toolkit.md"
    if doc.exists():
        txt = doc.read_text(encoding="utf-8")
        nums = [int(m.group(1)) for m in
                re.finditer(r"(\d{1,3}) nhóm(?: phổ quát| chủ đề phổ quát|, đa ngôn ngữ)", txt)]
        wrong = sorted({n for n in nums if n != len(_COMPILED)})
        if wrong:
            bad += 1
            print(f"  SAI docs/market-trends-toolkit.md ghi {wrong} nhóm, bộ luật có "
                  f"{len(_COMPILED)} — sửa tài liệu cho khớp.")
        else:
            print(f"  OK  tài liệu khớp số nhóm ({len(nums)} chỗ ghi {len(_COMPILED)} nhóm)")

    # ---- ca kiểm chữ Latin TOÀN RỘNG (NFKC) và cờ dòng truy vấn ----
    nfkc_cases = [("ＮＡＴＯ首脳会議", "WAR_CONFLICT"), ("ＥＶ販売が過去最高", "AUTO_MOBILITY")]
    for item, want in nfkc_cases:
        got = classify(item, "")["topic_primary"]
        if got != want:
            bad += 1
        print(f"  {'OK ' if got == want else 'SAI'} chữ Latin toàn rộng: {item} -> {got} "
              f"(mong đợi {want})")
    probe_cases = [({"source_detail": "search:xyz"}, True), ({"source_detail": "top"}, False),
                   ({"source_detail": "query:abc"}, True), ({"source_detail": ""}, False)]
    pb = all(is_probe(r) is want for r, want in probe_cases)
    if not pb:
        bad += 1
    print(f"  {'OK ' if pb else 'SAI'} nhận diện dòng truy vấn từ khoá (probe) để loại khỏi bảng")

    # ---- ca kiểm KHOÁ GHI: nhiều luồng ghi cùng file thì KHÔNG được mất dòng ----
    import tempfile
    import threading
    with tempfile.TemporaryDirectory() as td:
        target = Path(td) / "race.csv"

        def _worker(tag: str):
            write_signals(target, [signal("XX", "test", source_detail=tag, date_utc="2026-01-01",
                                          item_raw=f"{tag}-{i}") for i in range(40)])

        ths = [threading.Thread(target=_worker, args=(f"t{i}",)) for i in range(3)]
        for t in ths:
            t.start()
        for t in ths:
            t.join()
        n_rows = len(read_signals(target))
    if n_rows != 120:
        bad += 1
    print(f"  {'OK ' if n_rows == 120 else 'SAI'} khoá ghi: 3 luồng × 40 dòng -> {n_rows}/120 dòng "
          f"còn lại trong file")

    print(f"\nphiên bản bộ luật chủ đề: {taxonomy_version()} · {len(_COMPILED)} nhóm chủ đề")
    print("KẾT QUẢ:", "PASS" if bad == 0 else f"FAIL ({bad} case sai)")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    raise SystemExit(_selftest())
