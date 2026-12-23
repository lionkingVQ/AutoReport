#!/usr/bin/env python3
"""Đọc REALTIME danh sách đơn mua (purchase) từ web admin của MỘT sản phẩm — chỉ đọc.

Nguồn: trang "Quản lý đơn mua" của web admin sản phẩm (Laravel) — `GET <base_url>/purchases`.
Trang KHÔNG có API JSON (gửi `Accept: application/json` vẫn nhận HTML) nên script đăng nhập bằng form
(CSRF + cookie phiên), đọc từng trang HTML, bóc các cột và giải mã email bị Cloudflare che.
Chỉ GET (trừ đúng một POST đăng nhập): không tạo/sửa/xoá gì trên admin.

Chìa: `config/admin-web-<MÃ>-credentials.json` (gitignore — tài khoản admin ĐẦY QUYỀN, chỉ máy được cấp
mới có), đường dẫn khai ở trường `admin_web_credentials` của sản phẩm trong `config/projects.json`.
Script không bao giờ in mật khẩu và mặc định CHE email người dùng (xem `--with-email`).

Điều quyết định cách đọc số (đo ngày 28/10/2026 trên admin của sản phẩm đầu tiên được nối — nghi thì kiểm lại):
  1. Thứ tự mặc định là `id` GIẢM DẦN, tức thứ tự TẠO bản ghi — KHÔNG phải thứ tự ngày mua: bản ghi mới
     tạo vẫn có thể mang `Ngày mua` cũ hàng tháng. Muốn "đơn phát sinh trong khoảng giờ" dùng
     `--since/--until/--hours` (script tự sắp theo ngày mua); muốn "bản ghi mới xuất hiện sau lần kiểm
     trước" dùng `--after-id` (xem mục 7 về gia hạn Android).
  2. Giờ trên trang là GIỜ VN (UTC+7) theo nhãn của chính trang; `--since/--until/--hours` cũng hiểu theo giờ VN.
  3. Bảng KHÔNG có cột giá/tiền tệ: muốn ra doanh thu phải ghép giá theo (gói × nước) từ store.
  4. Phân trang cứng 15 dòng/trang (đã thử per_page/perPage/limit/size/length — đều bị bỏ qua) nên kéo hết
     ~3.800 dòng mất ~6–8 phút (đo 28/10/2026: 337–470 giây). Việc nhỏ (đơn mới nhất, một khung giờ) chỉ cần 1–3 trang. `--all` đi theo id TĂNG
     dần (`sort_by=id&sort_order=asc`) để đơn mới phát sinh giữa chừng chỉ nối vào cuối, không xô lệch trang.
  5. Cột `Thao tác` và mọi route ghi của admin KHÔNG bao giờ được gọi (admin có `POST /purchases` để cấp tay và
     `PATCH /purchases/{id}/deactivate` để thu hồi — script chỉ đọc).
  6. `platform=system` là đơn do admin CẤP TAY qua form "Thêm mới" (email + gói + ghi chú; chỉ các dòng này có nút
     Deactive và nhãn gói kiểu "Gói 3 tháng" ở `product_note`) — không đi qua store nên KHÔNG có doanh thu: loại
     khỏi mọi phép tính doanh thu (`--platform ios`/`android` để chỉ lấy đơn qua store).
  7. Gia hạn CÓ sinh dòng mới (mã giao dịch mới). iOS: dòng gia hạn mang ngày mua của chính kỳ đó. Android: mã đơn
     gốc + hậu tố `..N` và dòng gia hạn GIỮ NGÀY MUA GỐC của đăng ký → lọc theo ngày mua không thấy gia hạn Android,
     dùng `--after-id`. Nhiều dòng Android trùng đúng giây nên sắp theo ngày mua có thể lệch ở biên trang (script
     cảnh báo); sắp theo id (mặc định, `--after-id`, `--all`) thì không.
  8. Admin KHÔNG phải sổ thu tiền đầy đủ: gia hạn chỉ được ghi một phần và không có cờ đơn mới/gia hạn → số dòng × giá
     store chỉ là ước lượng realtime. Loại khỏi doanh thu/KPI: `system`, dòng ngày mua 1970, dòng Android thử nghiệm
     (license tester: hạn chỉ vài phút–vài giờ sau ngày mua) và dòng email nội bộ công ty.

Lệnh:
  python scripts/admin_purchases_pull.py --product <MÃ>                      # 30 bản ghi mới nhất + tóm tắt
  python scripts/admin_purchases_pull.py --product <MÃ> --check              # chỉ thử đăng nhập + đọc trang 1
  python scripts/admin_purchases_pull.py --product <MÃ> --hours 6 --platform ios
  python scripts/admin_purchases_pull.py --product <MÃ> --since today        # đơn có ngày mua từ 00:00 hôm nay (giờ VN)
  python scripts/admin_purchases_pull.py --product <MÃ> --since 2026-10-01 --until 2026-10-27 --format csv --out <file>
  python scripts/admin_purchases_pull.py --product <MÃ> --after-id 4336      # bản ghi MỚI hơn id đã thấy (thăm dò realtime)
  python scripts/admin_purchases_pull.py --product <MÃ> --search <mã giao dịch hoặc email>
  python scripts/admin_purchases_pull.py --product <MÃ> --sku <mã gói> --country us --latest 50
  python scripts/admin_purchases_pull.py --product <MÃ> --all --format csv --out "products/<MÃ>/Raw Data/AdminDB/admin_purchases_<ngày>.csv"
  python scripts/admin_purchases_pull.py --selftest                        # không gọi mạng
"""
from __future__ import annotations

import argparse
import csv
import html as htmllib
import http.cookiejar
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from product import focus  # noqa: E402
from registry import RegistryError, project_field  # noqa: E402

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        if hasattr(_s, "reconfigure"):
            _s.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
CRED_FIELD = "admin_web_credentials"
PER_PAGE = 15
VN_TZ = timezone(timedelta(hours=7))
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/130.0.0.0 Safari/537.36")

# (khoá trong dòng kết quả, đầu cột trên trang viết thường). Khớp theo TÊN cột chứ không theo vị trí:
# admin đổi thứ tự cột hoặc thêm cột thì script vẫn đúng; cột thiếu thì dừng và nói rõ.
COLUMNS = [
    ("email", "email"),
    ("product_id", "gói"),
    ("type", "loại"),
    ("platform", "nền tảng"),
    ("country", "quốc gia"),
    ("purchase_date_vn", "ngày mua"),
    ("expires_vn", "hết hạn"),
    ("status", "trạng thái"),
    ("transaction_id", "mã giao dịch"),
]
OUT_FIELDS = ["id", "purchase_date_vn", "expires_vn", "product_id", "product_note", "type", "platform", "country",
              "status", "transaction_id", "email_masked", "has_email"]


class AdminError(RuntimeError):
    """Lỗi đã biết (thiếu chìa, sai mật khẩu, bị chặn, admin đổi giao diện…) — in gọn, không stack trace."""


def log(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


# --------------------------------------------------------------------------- chìa

def load_credentials(code: str) -> dict:
    try:
        rel = project_field(CRED_FIELD, code)
    except RegistryError as exc:
        raise AdminError(str(exc)) from None
    path = ROOT / rel
    if not path.is_file():
        raise AdminError(
            f"THIẾU chìa `{rel}` trên máy này — file chứa email + mật khẩu đăng nhập web admin của {code} "
            "(gitignore, chỉ máy được cấp mới có). Xin file từ người giữ chìa rồi đặt đúng đường dẫn; "
            "xem config/credentials-registry.md.")
    try:
        conf = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        raise AdminError(f"Không đọc được `{rel}` ({exc.__class__.__name__}).") from None
    missing = [k for k in ("base_url", "email", "password") if not str(conf.get(k) or "").strip()]
    if missing:
        raise AdminError(f"`{rel}` thiếu trường: {', '.join(missing)}.")
    base = str(conf["base_url"]).strip().rstrip("/")
    if not base.startswith("https://"):
        raise AdminError(f"`base_url` trong `{rel}` phải bắt đầu bằng https://")
    return {"base_url": base, "email": str(conf["email"]).strip(), "password": str(conf["password"]),
            "rel": rel}


# --------------------------------------------------------------------------- HTTP

class AdminSession:
    """Một phiên đăng nhập web admin. Chỉ đi tới đúng host của `base_url`."""

    def __init__(self, conf: dict, pause: float = 0.3, timeout: float = 30.0):
        self.base = conf["base_url"]
        self.host = urllib.parse.urlsplit(self.base).netloc
        self._email = conf["email"]
        self._password = conf["password"]
        self.pause = max(0.0, pause)
        self.timeout = timeout
        self.requests = 0
        self._last = 0.0
        self.jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))

    def _request(self, url: str, data: bytes | None = None, referer: str | None = None) -> tuple[str, int, str]:
        if urllib.parse.urlsplit(url).netloc != self.host:
            raise AdminError("Từ chối gọi tới host lạ (script chỉ nói chuyện với web admin đã khai).")
        headers = {"User-Agent": UA, "Accept": "text/html,application/xhtml+xml;q=0.9,*/*;q=0.8",
                   "Accept-Language": "vi,en;q=0.8"}
        if referer:
            headers["Referer"] = referer
        if data is not None:
            headers["Content-Type"] = "application/x-www-form-urlencoded"
        last_err: Exception | None = None
        for attempt in range(3):
            wait = self.pause - (time.monotonic() - self._last)
            if wait > 0:
                time.sleep(wait)
            req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data is not None else "GET")
            self._last = time.monotonic()
            self.requests += 1
            try:
                with self.opener.open(req, timeout=self.timeout) as resp:
                    return resp.geturl(), resp.status, resp.read().decode("utf-8", errors="replace")
            except urllib.error.HTTPError as exc:
                body = exc.read().decode("utf-8", errors="replace")
                if exc.code == 419:                     # CSRF/phiên hết hạn — để tầng trên lấy token mới
                    return url, 419, body
                if exc.code in (403, 429) or (exc.code == 503 and "Just a moment" in body):
                    raise AdminError(
                        f"Bị chặn (HTTP {exc.code}) — Cloudflare/giới hạn tốc độ. Chờ vài phút rồi chạy lại, "
                        "đừng tăng tốc (--pause lớn hơn nếu cần).") from None
                if exc.code in (500, 502, 503, 504) and attempt < 2:
                    last_err = exc
                    time.sleep(2 * (attempt + 1))
                    continue
                raise AdminError(f"Web admin trả HTTP {exc.code} cho {urllib.parse.urlsplit(url).path}.") from None
            except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as exc:
                last_err = exc
                if attempt < 2:
                    time.sleep(2 * (attempt + 1))
                    continue
        raise AdminError(f"Không kết nối được tới {self.host}: {last_err}")

    def login(self) -> None:
        for attempt in range(2):
            _, _, page = self._request(self.base + "/login")
            m = re.search(r'name="_token"\s+value="([^"]+)"', page)
            if not m:
                raise AdminError("Không thấy form đăng nhập — admin đổi giao diện hoặc Cloudflare đang chặn.")
            body = urllib.parse.urlencode(
                {"_token": m.group(1), "email": self._email, "password": self._password}).encode()
            final, status, text = self._request(self.base + "/login", data=body, referer=self.base + "/login")
            if status == 419 and attempt == 0:
                continue
            if urllib.parse.urlsplit(final).path.rstrip("/") == "/login" or re.search(r'name="password"', text):
                raise AdminError("Đăng nhập thất bại — sai email/mật khẩu trong chìa, hoặc tài khoản bị khoá/đổi mật khẩu.")
            return
        raise AdminError("Đăng nhập thất bại (phiên liên tục hết hạn).")

    def get(self, path: str, params: dict | None = None) -> str:
        url = self.base + path + (("?" + urllib.parse.urlencode(params)) if params else "")
        for attempt in range(2):
            final, _, text = self._request(url)
            if urllib.parse.urlsplit(final).path.rstrip("/") == "/login":
                if attempt == 1:
                    raise AdminError("Phiên đăng nhập bị đá ra liên tục.")
                self.login()                            # phiên hết hạn giữa chừng → đăng nhập lại một lần
                continue
            return text
        raise AdminError("Không đọc được trang.")


# --------------------------------------------------------------------------- bóc HTML

def _norm(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def _text(fragment: str) -> str:
    return re.sub(r"\s+", " ", _norm(htmllib.unescape(re.sub(r"<[^>]+>", " ", fragment)))).strip()


def cf_decode(hexstr: str) -> str:
    """Giải mã `data-cfemail` của Cloudflare Email Protection: byte đầu là khoá XOR của các byte sau."""
    key = int(hexstr[:2], 16)
    return "".join(chr(int(hexstr[i:i + 2], 16) ^ key) for i in range(2, len(hexstr), 2))


def mask_email(email: str) -> str:
    if not email:
        return ""
    local, sep, domain = email.partition("@")
    if not sep:
        return "***"
    return f"{local[:2]}***@{domain}"


def _split_note(cell: str) -> tuple[str, str]:
    """Ô 'Gói': mã gói là phần chữ chính; dòng nhỏ `<small>` bên dưới (vd 'Gói 3 tháng' ở đơn cấp tay) là ghi chú."""
    notes = re.findall(r"<small[^>]*>(.*?)</small>", cell, re.S)
    main = re.sub(r"<small[^>]*>.*?</small>", " ", cell, flags=re.S)
    return _text(main), _text(" ".join(notes))


def parse_purchases(page: str) -> tuple[list[dict], dict]:
    """HTML trang /purchases → (các dòng, {total, first, last}). Dừng rõ ràng nếu bảng đổi cấu trúc."""
    heads = None
    for m in re.finditer(r"<thead[^>]*>(.*?)</thead>", page, re.S | re.I):
        ths = [_text(t) for t in re.findall(r"<th[^>]*>(.*?)</th>", m.group(1), re.S | re.I)]
        if any(t.lower().startswith("mã giao dịch") for t in ths):
            heads = ths
            break
    if heads is None:
        raise AdminError("Không thấy bảng đơn mua trong trang — admin đổi giao diện, hoặc phiên đã hết hạn.")
    idx: dict[str, int] = {}
    for key, label in COLUMNS:
        pos = next((i for i, t in enumerate(heads) if t.lower().startswith(label)), None)
        if pos is None:
            raise AdminError(f"Bảng đơn mua thiếu cột '{label}' (đang có: {heads}) — script cần cập nhật.")
        idx[key] = pos
    rows: list[dict] = []
    for m in re.finditer(r'<tr[^>]*\sdata-id="(\d+)"[^>]*>(.*?)</tr>', page, re.S):
        cells = re.findall(r"<td[^>]*>(.*?)</td>", m.group(2), re.S)
        if len(cells) <= max(idx.values()):
            raise AdminError(f"Dòng id={m.group(1)} có {len(cells)} ô, ít hơn số cột cần đọc — admin đổi giao diện.")
        cf = re.search(r'data-cfemail="([0-9a-fA-F]+)"', cells[idx["email"]])
        email = cf_decode(cf.group(1)) if cf else _text(cells[idx["email"]])
        tx = re.search(r'title="([^"]*)"', cells[idx["transaction_id"]])
        sku, sku_note = _split_note(cells[idx["product_id"]])
        rows.append({
            "id": int(m.group(1)),
            "purchase_date_vn": _text(cells[idx["purchase_date_vn"]]),
            "expires_vn": _text(cells[idx["expires_vn"]]),
            "product_id": sku,
            "product_note": sku_note,
            "type": _text(cells[idx["type"]]),
            "platform": _text(cells[idx["platform"]]),
            "country": _text(cells[idx["country"]]),
            "status": _text(cells[idx["status"]]),
            "transaction_id": htmllib.unescape(tx.group(1)).strip() if tx else _text(cells[idx["transaction_id"]]),
            "email": email,
        })
    meta = {"total": None, "first": None, "last": None}
    mt = re.search(r"Showing\s*<span[^>]*>\s*(\d+)\s*</span>\s*to\s*<span[^>]*>\s*(\d+)\s*</span>\s*of\s*"
                   r"<span[^>]*>\s*(\d+)\s*</span>\s*results", page, re.S)
    if mt:
        meta = {"first": int(mt.group(1)), "last": int(mt.group(2)), "total": int(mt.group(3))}
    return rows, meta


# --------------------------------------------------------------------------- thời gian

def now_vn() -> datetime:
    return datetime.now(timezone.utc).astimezone(VN_TZ).replace(tzinfo=None)


def parse_dt(text: str) -> datetime | None:
    try:
        return datetime.strptime(text.strip(), "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None


def parse_vn_dt(text: str, end_of_day: bool = False) -> datetime:
    t = re.sub(r"^(\d{4}-\d{2}-\d{2})t", r"\1 ", text.strip().lower())
    if t in ("today", "hôm nay", "homnay"):
        return now_vn().replace(hour=23 if end_of_day else 0, minute=59 if end_of_day else 0,
                                second=59 if end_of_day else 0, microsecond=0)
    if t in ("yesterday", "hôm qua", "homqua"):
        d = now_vn() - timedelta(days=1)
        return d.replace(hour=23 if end_of_day else 0, minute=59 if end_of_day else 0,
                         second=59 if end_of_day else 0, microsecond=0)
    for fmt, date_only in (("%Y-%m-%d %H:%M:%S", False), ("%Y-%m-%d %H:%M", False), ("%Y-%m-%d", True)):
        try:
            d = datetime.strptime(t, fmt)
        except ValueError:
            continue
        return d.replace(hour=23, minute=59, second=59) if (date_only and end_of_day) else d
    raise AdminError(f"Không hiểu thời điểm '{text}' — dùng YYYY-MM-DD, 'YYYY-MM-DD HH:MM', today hoặc yesterday (giờ VN).")


def human_age(delta: timedelta) -> str:
    mins = int(delta.total_seconds() // 60)
    if mins < 0:
        return "ở tương lai (lệch đồng hồ?)"
    if mins < 60:
        return f"{mins} phút"
    if mins < 48 * 60:
        return f"{mins // 60} giờ {mins % 60} phút"
    return f"{mins // 1440} ngày"


# --------------------------------------------------------------------------- lấy dữ liệu

def iter_pages(sess: AdminSession, params: dict, first: int = 1, last: int | None = None, max_pages: int = 400):
    """Đi từng trang → (số trang, các dòng, meta). Dừng khi hết dữ liệu, quá `last`, hoặc quá trần `max_pages`."""
    page, fetched = first, 0
    while True:
        if fetched >= max_pages:
            raise AdminError(f"Quá trần {max_pages} trang — dừng để khỏi kéo vô hạn (nâng bằng --max-pages nếu đúng ý).")
        rows, meta = parse_purchases(sess.get("/purchases", {**params, "page": page}))
        fetched += 1
        yield page, rows, meta
        if not rows or len(rows) < PER_PAGE or (last is not None and page >= last):
            return
        if meta["total"] is not None and meta["last"] is not None and meta["last"] >= meta["total"]:
            return
        page += 1


def collect(sess: AdminSession, params: dict, a: argparse.Namespace) -> tuple[list[dict], int | None, int]:
    """Chọn kiểu đi theo cờ. Trả (các dòng đã lọc & khử trùng id, tổng bản ghi theo admin, số trang đã đọc)."""
    rows: list[dict] = []
    total: int | None = None
    pages = 0

    if a.since or a.until or a.hours:
        since = parse_vn_dt(a.since) if a.since else None
        if a.hours:
            since = now_vn() - timedelta(hours=a.hours)
        until = parse_vn_dt(a.until, end_of_day=True) if a.until else None
        win = {**params, "sort_by": "purchase_date", "sort_order": "desc"}
        prev_tail, tie_edge = None, False
        for page, prow, meta in iter_pages(sess, win, max_pages=a.max_pages):
            pages += 1
            total = meta["total"] if meta["total"] is not None else total
            if prev_tail and prow and prow[0]["purchase_date_vn"] == prev_tail:
                tie_edge = True                          # biên trang cắt giữa nhóm dòng trùng đúng giây
            if prow:
                prev_tail = prow[-1]["purchase_date_vn"]
            past = False
            for r in prow:
                dt = parse_dt(r["purchase_date_vn"])
                if dt is None or (since and dt < since):
                    past = True                          # đã sắp giảm dần theo ngày mua: phần sau chỉ còn cũ hơn
                    continue
                if until and dt > until:
                    continue
                rows.append(r)
            if past:
                break
        if tie_edge:
            log("⚠️  Biên trang rơi vào nhóm dòng trùng đúng giây (sắp theo ngày mua không ổn định ở đó) — có thể sót/lặp "
                "1–2 dòng. Cần đủ thì dùng --after-id hoặc --all (sắp theo id).")
        if a.platform != "ios":
            log("ℹ️  Dòng GIA HẠN của Android giữ NGÀY MUA GỐC của đăng ký nên lọc theo ngày mua không thấy chúng; "
                "muốn bắt mọi dòng mới (kể cả gia hạn) dùng --after-id.")
    elif a.after_id is not None:
        for page, prow, meta in iter_pages(sess, params, max_pages=a.max_pages):
            pages += 1
            total = meta["total"] if meta["total"] is not None else total
            fresh = [r for r in prow if r["id"] > a.after_id]
            rows += fresh
            if not fresh:
                break
    elif a.pages:
        m = re.fullmatch(r"(\d+)(?::(\d+))?", a.pages)
        if not m:
            raise AdminError("--pages dạng A hoặc A:B (số trang, bắt đầu từ 1).")
        first = int(m.group(1))
        last = int(m.group(2) or m.group(1))
        for page, prow, meta in iter_pages(sess, params, first, last, a.max_pages):
            pages += 1
            total = meta["total"] if meta["total"] is not None else total
            rows += prow
    elif a.all:
        # id TĂNG dần: bản ghi mới chỉ nối thêm vào cuối nên trang đã đọc không bị xô lệch trong lúc kéo
        # (thứ tự mặc định id GIẢM dần thì mỗi bản ghi mới xô lệch mọi trang → trùng dòng ở biên trang).
        asc = {**params, "sort_by": "id", "sort_order": "asc"}
        for page, prow, meta in iter_pages(sess, asc, max_pages=a.max_pages):
            pages += 1
            total = meta["total"] if meta["total"] is not None else total
            rows += prow
            if pages % 20 == 0:
                log(f"… {pages} trang, {len(rows)} dòng")
    else:
        want = a.latest if a.latest is not None else 30
        for page, prow, meta in iter_pages(sess, params, max_pages=a.max_pages):
            pages += 1
            total = meta["total"] if meta["total"] is not None else total
            rows += prow
            if len(rows) >= want:
                break
        rows = rows[:want]

    seen: set[int] = set()
    uniq = []
    for r in rows:
        if r["id"] not in seen:
            seen.add(r["id"])
            uniq.append(r)
    if total is None and pages == 1 and not (a.since or a.until or a.hours or a.after_id is not None or a.latest is not None):
        total = len(uniq)                  # kết quả vừa một trang thì trang KHÔNG in dòng 'Showing … of N results'
    return uniq, total, pages


# --------------------------------------------------------------------------- xuất

def n(i: int) -> str:
    return f"{i:,}".replace(",", ".")


def top(counter: Counter, k: int = 8) -> str:
    return " · ".join(f"{key or '(trống)'} {n(v)}" for key, v in counter.most_common(k)) or "—"


def summary(rows: list[dict], total: int | None, pages: int, host: str, filtered: bool = False) -> list[str]:
    scope = "khớp bộ lọc của admin" if filtered else "trong hệ thống"
    out = [f"{host} — {n(total) if total is not None else '?'} bản ghi đơn mua {scope} · "
           f"đã lấy {n(len(rows))} dòng ({n(pages)} trang)."]
    if not rows:
        out.append("Không có dòng nào khớp.")
        return out
    dts = [d for d in (parse_dt(r["purchase_date_vn"]) for r in rows) if d]
    if dts:
        newest, oldest = max(dts), min(dts)
        out.append(f"Ngày mua mới nhất trong số đã lấy: {newest:%Y-%m-%d %H:%M:%S} (giờ VN) · cách hiện tại "
                   f"{human_age(now_vn() - newest)} · cũ nhất: {oldest:%Y-%m-%d %H:%M:%S}.")
    ids = [r["id"] for r in rows]
    out.append(f"id từ {min(ids)} đến {max(ids)} (dùng `--after-id {max(ids)}` ở lượt sau để chỉ lấy bản ghi mới hơn).")
    out.append("Nền tảng: " + top(Counter(r["platform"] for r in rows)))
    out.append("Gói: " + top(Counter(r["product_id"] for r in rows)))
    out.append("Nước: " + top(Counter(r["country"] for r in rows)))
    out.append("Trạng thái: " + top(Counter(r["status"] for r in rows)) + " · Loại: " + top(Counter(r["type"] for r in rows)))
    return out


def public_row(r: dict, with_email: bool) -> dict:
    out = {k: r[k] for k in OUT_FIELDS if k in r}
    out["email_masked"] = mask_email(r["email"])
    out["has_email"] = bool(r["email"])
    if with_email:
        out["email"] = r["email"]
    return out


def write_table(rows: list[dict], show: int, with_email: bool) -> None:
    cols = ["id", "purchase_date_vn", "expires_vn", "product_id", "type", "platform", "country", "status", "transaction_id"]
    heads = ["id", "mua (VN)", "hết hạn (VN)", "gói", "loại", "nền tảng", "nước", "trạng thái", "mã giao dịch", "email"]
    table = []
    for r in rows[:show]:
        cells = [str(r[c]) for c in cols]
        if r.get("product_note"):
            cells[3] = f"{r['product_id']} [{r['product_note']}]"
        table.append(cells + [r["email"] if with_email else mask_email(r["email"])])
    widths = [max(len(h), *(len(t[i]) for t in table)) if table else len(h) for i, h in enumerate(heads)]
    print("  ".join(h.ljust(w) for h, w in zip(heads, widths)).rstrip())
    for t in table:
        print("  ".join(c.ljust(w) for c, w in zip(t, widths)).rstrip())
    if len(rows) > show:
        print(f"… còn {n(len(rows) - show)} dòng chưa in — dùng --show lớn hơn, hoặc --format csv --out <file> để lấy đủ.")


def write_file(path: Path, rows: list[dict], fmt: str, with_email: bool) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = [public_row(r, with_email) for r in rows]
    fields = OUT_FIELDS + (["email"] if with_email else [])
    if path.suffix.lower() == ".json" or fmt == "json":
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    else:
        with open(path, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            w.writerows(data)


# --------------------------------------------------------------------------- tự kiểm

def _cf_encode(email: str, key: int = 0x3A) -> str:
    return f"{key:02x}" + "".join(f"{ord(c) ^ key:02x}" for c in email)


def selftest() -> int:
    sample = f"""
    <form><input type="hidden" name="_token" value="abc"></form>
    <table class="table"><thead><tr>
      <th class="text-nowrap">Email</th><th class="text-nowrap">Gói</th><th class="text-nowrap">Loại</th>
      <th class="text-nowrap">Nền tảng</th><th class="text-nowrap">Quốc gia</th>
      <th class="text-nowrap"><a href="x">Ngày mua <small>(giờ VN)</small></a></th>
      <th class="text-nowrap">Hết hạn <small>(giờ VN)</small></th><th class="text-nowrap">Trạng thái</th>
      <th class="text-nowrap">Mã giao dịch</th><th class="text-nowrap">Thao tác</th></tr></thead><tbody>
      <tr data-id="4336"><td ></td><td > demo_sub_yearly_offer </td><td ><span class="badge bg-warning"> Premium </span></td>
        <td >ios</td><td >nl</td><td >2026-10-28 12:07:43</td><td >2027-10-28 12:07:43</td>
        <td ><span class="badge bg-success"> Active </span></td>
        <td style="width: 120px;"><span title="530003179513176">53000...</span><button onclick="x"></button></td><td class="text-nowrap"></td></tr>
      <tr data-id="4334"><td ><a href="/cdn-cgi/l/email-protection" class="__cf_email__" data-cfemail="{_cf_encode('buyer@example.com')}">[email&#160;protected]</a></td>
        <td >demo_sub_monthly</td><td ><span>Premium</span></td><td >android</td><td ></td>
        <td >2026-08-05 15:18:09</td><td >2026-11-02 15:18:36</td><td ><span>Active</span></td>
        <td ><span title="GPA.3379-4173-6701-01049..0">GPA.3...</span></td><td ></td></tr>
      <tr data-id="4314"><td >kh&amp;ch@example.com</td><td >demo_sub_yearly<br><small class="text-muted">Gói 3 tháng</small></td>
        <td ><span>Premium</span></td><td >system</td><td ></td><td >2026-10-20 09:00:00</td><td >2027-01-20 09:00:00</td>
        <td ><span>Active</span></td><td ></td>
        <td class="text-nowrap"><form action="https://admin.example.com/purchases/4314/deactivate" method="POST"><button>Deactive</button></form></td></tr>
    </tbody></table>
    <table><thead><tr><th>Mã ID tranh</th><th>Tên tranh</th></tr></thead></table>
    <p class="small text-muted">Showing <span class="fw-semibold">1</span> to <span class="fw-semibold">3</span>
       of <span class="fw-semibold">3761</span> results</p>"""
    rows, meta = parse_purchases(sample)
    checks = [
        (len(rows) == 3, "số dòng"),
        (meta == {"first": 1, "last": 3, "total": 3761}, "footer tổng"),
        (rows[2]["product_id"] == "demo_sub_yearly" and rows[2]["product_note"] == "Gói 3 tháng", "tách mã gói và ghi chú"),
        (rows[2]["platform"] == "system" and rows[2]["transaction_id"] == "" and rows[2]["email"] == "kh&ch@example.com",
         "đơn cấp tay (system): không mã giao dịch, giải mã &amp;"),
        (rows[0]["product_note"] == "", "đơn store không có ghi chú gói"),
        (rows[0]["id"] == 4336 and rows[0]["product_id"] == "demo_sub_yearly_offer", "gói"),
        (rows[0]["type"] == "Premium" and rows[0]["status"] == "Active", "loại/trạng thái"),
        (rows[0]["transaction_id"] == "530003179513176", "mã giao dịch lấy từ title"),
        (rows[0]["email"] == "", "email trống"),
        (rows[1]["email"] == "buyer@example.com", "giải mã email Cloudflare"),
        (rows[1]["transaction_id"] == "GPA.3379-4173-6701-01049..0", "mã Google Play"),
        (rows[1]["country"] == "", "nước trống (Android)"),
        (mask_email("buyer@example.com") == "bu***@example.com" and mask_email("") == "", "che email"),
        (parse_vn_dt("2026-10-28") == datetime(2026, 10, 28, 0, 0, 0), "ngày không giờ → 00:00:00"),
        (parse_vn_dt("2026-10-28", end_of_day=True) == datetime(2026, 10, 28, 23, 59, 59), "until → cuối ngày"),
        (parse_vn_dt("2026-10-28 09:30") == datetime(2026, 10, 28, 9, 30), "ngày giờ"),
        (human_age(timedelta(minutes=167)) == "2 giờ 47 phút", "tuổi đơn"),
        (public_row(rows[1], False).get("email") is None and public_row(rows[1], True)["email"], "email chỉ ra khi --with-email"),
    ]
    try:
        parse_purchases("<table><thead><tr><th>Email</th></tr></thead></table>")
        checks.append((False, "bảng thiếu cột phải báo lỗi"))
    except AdminError:
        checks.append((True, "bảng thiếu cột phải báo lỗi"))
    bad = [name for ok, name in checks if not ok]
    if bad:
        print("SELFTEST FAIL: " + ", ".join(bad))
        return 1
    print(f"selftest OK ({len(checks)} phép, không gọi mạng)")
    return 0


# --------------------------------------------------------------------------- CLI

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Đọc realtime danh sách đơn mua từ web admin của một sản phẩm (chỉ đọc).")
    p.add_argument("--product", "-P", help="Mã sản phẩm (xem config/projects.json). Tương đương PROJECT_CODE.")
    g = p.add_argument_group("lấy cái gì (chọn MỘT; mặc định --latest 30)")
    g.add_argument("--latest", type=int, help="N bản ghi mới nhất theo id (thứ tự tạo bản ghi).")
    g.add_argument("--after-id", type=int, help="Chỉ bản ghi có id LỚN hơn số này (thăm dò realtime).")
    g.add_argument("--since", help="Ngày mua từ thời điểm này (giờ VN): YYYY-MM-DD | 'YYYY-MM-DD HH:MM' | today | yesterday.")
    g.add_argument("--until", help="Ngày mua đến thời điểm này (giờ VN); chỉ ngày thì tính hết ngày đó.")
    g.add_argument("--hours", type=float, help="Ngày mua trong N giờ gần nhất.")
    g.add_argument("--pages", help="Dải trang A hoặc A:B (thứ tự mặc định, 15 dòng/trang).")
    g.add_argument("--all", action="store_true", help="Mọi trang, sắp theo id tăng (~6–8 phút cho ~3.800 dòng); nên đi kèm --out.")
    f = p.add_argument_group("lọc (phía admin)")
    f.add_argument("--search", help="Tìm theo mã giao dịch / email (ô tìm kiếm của trang).")
    f.add_argument("--platform", choices=["ios", "android", "system"], help="Nền tảng.")
    f.add_argument("--sku", help="Gói (product_id) đúng như admin hiển thị.")
    f.add_argument("--country", help="Mã nước 2 chữ (viết thường, vd us).")
    o = p.add_argument_group("đầu ra")
    o.add_argument("--format", choices=["table", "csv", "json"], default="table")
    o.add_argument("--out", help="Ghi ra file (.csv hoặc .json) thay vì in bảng; email vẫn che.")
    o.add_argument("--with-email", action="store_true", help="Kèm email THẬT (dữ liệu cá nhân — chỉ khi cần tra một người).")
    o.add_argument("--show", type=int, default=40, help="Số dòng tối đa in ra bảng (mặc định 40).")
    p.add_argument("--check", action="store_true", help="Chỉ thử đăng nhập + đọc trang 1, in tổng bản ghi; không ghi gì.")
    p.add_argument("--pause", type=float, default=0.3, help="Giây nghỉ giữa hai request (mặc định 0,3).")
    p.add_argument("--max-pages", type=int, default=400, help="Trần số trang một lượt (mặc định 400).")
    p.add_argument("--selftest", action="store_true", help="Tự kiểm bộ bóc HTML, không gọi mạng.")
    return p


def main(argv: list[str] | None = None) -> int:
    a = build_parser().parse_args(argv)
    if a.selftest:
        return selftest()
    try:
        modes = [bool(a.latest is not None), a.after_id is not None, bool(a.since or a.until or a.hours),
                 bool(a.pages), bool(a.all)]
        if sum(modes) > 1:
            raise AdminError("Chỉ chọn MỘT kiểu lấy: --latest | --after-id | --since/--until/--hours | --pages | --all.")
        code = focus()
        conf = load_credentials(code)
        sess = AdminSession(conf, pause=a.pause)
        sess.login()
        params = {k: v for k, v in (("search", a.search), ("platforms", a.platform), ("product_id", a.sku),
                                    ("country", a.country.lower() if a.country else None)) if v}
        if a.check:
            rows, meta = parse_purchases(sess.get("/purchases", params))
            log(f"{code}: đăng nhập OK ({conf['rel']}) · {sess.host} · tổng {n(meta['total'] or 0)} bản ghi · "
                f"trang 1 đọc được {len(rows)} dòng · {sess.requests} request.")
            return 0
        rows, total, pages = collect(sess, params, a)
        if total is not None and a.all and not params and len(rows) != total:
            log(f"⚠️  Thu được {n(len(rows))} dòng nhưng admin báo tổng {n(total)} — dữ liệu đổi trong lúc kéo "
                "(đơn mới/xoá) hoặc phân trang lệch. Chạy lại để chắc.")
        host = f"{code} · {sess.host}"
        if a.out:
            write_file(Path(a.out), rows, a.format, a.with_email)
            masked = "" if a.with_email else " (email đã che)"
            print(f"OK -> {a.out} ({n(len(rows))} dòng{masked})")
        elif a.format == "csv":
            w = csv.DictWriter(sys.stdout, fieldnames=OUT_FIELDS + (["email"] if a.with_email else []), lineterminator="\n")
            w.writeheader()
            w.writerows(public_row(r, a.with_email) for r in rows)
        elif a.format == "json":
            print(json.dumps([public_row(r, a.with_email) for r in rows], ensure_ascii=False, indent=1))
        else:
            write_table(rows, a.show, a.with_email)
        to_stderr = a.format != "table" and not a.out        # csv/json ra stdout phải sạch để đi tiếp vào công cụ khác
        for line in summary(rows, total, pages, host, filtered=bool(params)):
            log(line) if to_stderr else print(line)
        return 0
    except (AdminError, RegistryError) as exc:
        log(f"LỖI: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
