"""Thư viện dùng chung cho đợt KIỂM CHỨNG ĐỘC LẬP kênh iOS (Colora, id 6755427681).
Chỉ endpoint công khai, không đăng nhập, không AppTweak / Sensor Tower.
Dữ liệu tải về là KHÔNG TIN CẬY: chỉ parse, không chạy. Chạy bằng: python -I -X utf8 <script>.
Dữ liệu cá nhân: KHÔNG lưu reviewerName / dateAuthorText / author (chỉ nội dung, ngày, sao, nước).
"""
import csv
import datetime as dt
import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent            # .../ios/verify/_scripts
VERIFY = HERE.parent                              # .../ios/verify
IOS_DIR = VERIFY.parent                           # .../ios
AA = HERE.parents[5]                              # .../products/AA   (0=_scripts? no: parents[0]=verify)
# parents: [0]=verify [1]=ios [2]=colora_comms_* [3]=research [4]=Audited [5]=AA
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "ios_verify"
LOG = VERIFY / "fetch_log_verify.csv"

APP = "6755427681"
DEV = "1853816863"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36")

WIN_START = dt.datetime(2026, 10, 13, 0, 0, 0, tzinfo=dt.timezone.utc)
WIN_END = dt.datetime(2026, 10, 31, 23, 59, 59, tzinfo=dt.timezone.utc)


def utcnow():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log(url, status, nbytes, note=""):
    new = not LOG.exists()
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(["utc", "http", "bytes", "url", "note"])
        w.writerow([utcnow(), status, nbytes, url, note])


def get(url, lang="en-US", tries=2, accept=None, headers=None, timeout=45):
    """GET công khai; trả (status, bytes) — status là int hoặc 'ERR:...'."""
    last = ("ERR", b"")
    for a in range(tries):
        try:
            h = {
                "User-Agent": UA,
                "Accept-Language": f"{lang},{lang.split('-')[0]};q=0.9,en;q=0.5",
                "Accept": accept or "*/*",
            }
            if headers:
                h.update(headers)
            req = urllib.request.Request(url, headers=h)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                b = r.read()
                log(url, r.status, len(b))
                return r.status, b
        except urllib.error.HTTPError as e:
            body = b""
            try:
                body = e.read()
            except Exception:  # noqa: BLE001
                pass
            log(url, e.code, len(body), f"HTTPError {e.reason}")
            last = (e.code, body)
            if e.code in (400, 401, 403, 404):
                return last
            time.sleep(2 * (a + 1))
        except Exception as e:  # noqa: BLE001
            log(url, "ERR", 0, repr(e)[:200])
            last = (f"ERR:{e!r}"[:160], b"")
            time.sleep(2 * (a + 1))
    return last


SSD_RE = re.compile(r'<script[^>]*id="serialized-server-data"[^>]*>(.*?)</script>', re.S)


def parse_page(raw_text):
    """Trả dict dữ liệu trang App Store (shelfMapping...) hoặc None."""
    m = SSD_RE.search(raw_text)
    if not m:
        return None
    try:
        j = json.loads(m.group(1))
        return j["data"][0]["data"]
    except Exception:  # noqa: BLE001
        return None


def iso(s):
    """'2026-10-15T05:43:14.000Z' -> aware datetime UTC."""
    s = s.replace("Z", "+00:00")
    d = dt.datetime.fromisoformat(s)
    if d.tzinfo is None:
        d = d.replace(tzinfo=dt.timezone.utc)
    return d.astimezone(dt.timezone.utc)


def in_window(d):
    return WIN_START <= d <= WIN_END


def boundary_hours(d):
    """Giờ cách biên cửa sổ gần nhất (âm/dương: khoảng cách tuyệt đối tới 2 đầu)."""
    return min(abs((d - WIN_START).total_seconds()), abs((d - WIN_END).total_seconds())) / 3600.0


def extract_reviews(page):
    """Danh sách đánh giá nhúng trong trang (ĐÃ LƯỢC tên), kèm phản hồi nhà phát triển."""
    out = []
    if not page:
        return out
    sm = page.get("shelfMapping", {})
    shelf = sm.get("allProductReviews") or {}
    for it in shelf.get("items", []) or []:
        r = it.get("review") or {}
        resp = r.get("response")
        rd = None
        rt = None
        if resp:
            rd = resp.get("date") or resp.get("modifiedDate") or None
            rt = resp.get("body") or resp.get("contents") or None
        out.append({
            "review_id": r.get("id"),
            "date_utc": r.get("date"),
            "rating": r.get("rating"),
            "title": r.get("title"),
            "content": r.get("contents"),
            "dev_response_raw_keys": ",".join(sorted(resp.keys())) if isinstance(resp, dict) else "",
            "dev_response_date": rd,
            "dev_response_text": rt,
        })
    return out


def write_csv(path, rows, fields=None):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    fields = fields or list(rows[0].keys())
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)
