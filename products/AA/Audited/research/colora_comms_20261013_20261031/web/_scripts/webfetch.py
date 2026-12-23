"""Helper dung chung cho nhom kenh "web" (Colora, cua so 2026-10-13..2026-10-31, thu thap 2026-11-03).

Chi nguon cong khai, khong dang nhap. Moi request duoc ghi vao web/fetch_log.csv
(thoi diem UTC, URL, UA nhan, status, URL cuoi, hash, kich thuoc, header dang chu y).
Raw HTML/JSON luu o products/AA/scratchpad/colora-comms-20261103/media/web/ (ngoai git);
ban text trich ra luu o web/pages/ (nho, de kiem lai).
"""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import re
import threading
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
WEB = HERE.parent                      # .../colora_comms_20261013_20261031/web
REPO = WEB.parents[5]                  # goc repo
RAW = REPO / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "web"
PAGES = WEB / "pages"
LOG = WEB / "fetch_log.csv"
RAW.mkdir(parents=True, exist_ok=True)
PAGES.mkdir(parents=True, exist_ok=True)

UAS = {
    "chrome": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "iphone": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1",
    "curl": "curl/8.7.1",
}
KEEP_HEADERS = [
    "Date", "Last-Modified", "ETag", "Cache-Control", "Content-Type", "Content-Length", "Server",
    "CF-Cache-Status", "Age", "Vary", "Content-Encoding", "Location", "Link", "X-Robots-Tag",
    "X-Frame-Options", "Content-Security-Policy", "Strict-Transport-Security", "Server-Timing",
]
_lock = threading.Lock()
_FIELDS = ["ts_utc", "label", "url", "ua", "status", "final_url", "bytes", "sha256_16", "content_type",
           "last_modified", "etag", "cache_control", "date_hdr", "server", "saved_raw", "error"]


def now_utc() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def slug(url: str) -> str:
    s = re.sub(r"^https?://", "", url)
    s = re.sub(r"[^A-Za-z0-9._-]+", "_", s).strip("_")
    return s[:120] or "root"


def _log(row: dict) -> None:
    with _lock:
        new = not LOG.exists()
        with open(LOG, "a", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=_FIELDS)
            if new:
                w.writeheader()
            w.writerow({k: row.get(k, "") for k in _FIELDS})


def fetch(url: str, label: str = "", ua: str = "chrome", timeout: int = 45, save: bool = True,
          headers: dict | None = None, allow_redirects: bool = True, session: requests.Session | None = None,
          tag: str = "") -> dict:
    """GET mot URL. Tra dict: ok, status, final_url, content(bytes), text, headers, sha, saved."""
    h = {"User-Agent": UAS.get(ua, ua), "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
         "Accept-Language": "en-US,en;q=0.9"}
    if headers:
        h.update(headers)
    row = {"ts_utc": now_utc(), "label": label, "url": url, "ua": ua}
    out = {"ok": False, "status": None, "final_url": None, "content": b"", "text": "", "headers": {},
           "sha": "", "saved": "", "error": "", "history": []}
    try:
        s = session or requests
        r = s.get(url, headers=h, timeout=timeout, allow_redirects=allow_redirects)
        c = r.content
        out.update(ok=True, status=r.status_code, final_url=r.url, content=c,
                   headers={k: r.headers.get(k, "") for k in KEEP_HEADERS if r.headers.get(k)},
                   history=[(x.status_code, x.headers.get("Location", "")) for x in r.history])
        try:
            out["text"] = c.decode(r.encoding or "utf-8", errors="replace")
        except Exception:
            out["text"] = c.decode("utf-8", errors="replace")
        out["sha"] = hashlib.sha256(c).hexdigest()
        row.update(status=r.status_code, final_url=r.url, bytes=len(c), sha256_16=out["sha"][:16],
                   content_type=r.headers.get("Content-Type", ""), last_modified=r.headers.get("Last-Modified", ""),
                   etag=r.headers.get("ETag", ""), cache_control=r.headers.get("Cache-Control", ""),
                   date_hdr=r.headers.get("Date", ""), server=r.headers.get("Server", ""))
        if save:
            ext = ".html" if "html" in r.headers.get("Content-Type", "") else (
                ".json" if "json" in r.headers.get("Content-Type", "") else (
                    ".xml" if "xml" in r.headers.get("Content-Type", "") else ".txt"))
            p = RAW / "site" / f"{slug(url)}__{ua if ua in UAS else 'ua'}{('__' + tag) if tag else ''}__{r.status_code}{ext}"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(c)
            out["saved"] = str(p.relative_to(REPO)).replace("\\", "/")
            row["saved_raw"] = out["saved"]
    except Exception as e:  # noqa: BLE001
        out["error"] = f"{type(e).__name__}: {e}"
        row["error"] = out["error"][:300]
    _log(row)
    return out


def html_text(html: str) -> str:
    """Trich text hien thi (khong script/style), moi block mot dong."""
    from lxml import html as LH
    try:
        doc = LH.fromstring(html)
    except Exception:
        return re.sub(r"<[^>]+>", " ", html)
    for bad in doc.xpath("//script|//style|//noscript|//template"):
        bad.drop_tree()
    for br in doc.xpath("//br"):
        br.tail = "\n" + (br.tail or "")
    blocks = []
    for el in doc.iter():
        if not isinstance(el.tag, str):
            continue
        if el.tag in ("p", "div", "li", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "section", "footer", "header", "nav",
                      "article", "blockquote", "td", "th", "button", "label", "a", "span"):
            pass
    txt = doc.text_content()
    lines = [re.sub(r"[ \t\r\f\v]+", " ", ln).strip() for ln in txt.split("\n")]
    return "\n".join(ln for ln in lines if ln)


def links_of(html: str, base: str) -> list[dict]:
    from urllib.parse import urljoin
    from lxml import html as LH
    try:
        doc = LH.fromstring(html)
    except Exception:
        return []
    res, seen = [], set()
    for el in doc.xpath("//a[@href]|//link[@href]|//iframe[@src]|//form[@action]|//source[@src]|//img[@src]|//script[@src]"):
        attr = "href" if el.get("href") else ("src" if el.get("src") else "action")
        u = urljoin(base, el.get(attr))
        key = (el.tag, u)
        if key in seen:
            continue
        seen.add(key)
        res.append({"tag": el.tag, "url": u, "text": re.sub(r"\s+", " ", el.text_content() or "").strip()[:120],
                    "rel": el.get("rel") or ""})
    return res
