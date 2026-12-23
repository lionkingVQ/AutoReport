"""Kéo review công khai của app học tiếng Hàn (HeyKorea + app đối chiếu) cho corpus nghiên cứu audience.

Hai nguồn công khai, không đăng nhập:
  - App Store: iTunes RSS customerreviews (paginate tối đa 10 trang ~500 review/app/storefront).
    Lưu ý: RSS KHÔNG kèm ngày review; dùng cột `version` làm proxy độ mới.
  - Google Play: endpoint batchexecute công khai (rpcid UsvDTd) — có timestamp + version.

Chạy: python scripts/scrape_korean_learner_reviews.py --help
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from urllib.parse import quote

import requests

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
import product  # noqa: E402 — đường dẫn theo sản phẩm: chạy với PROJECT_CODE=<MÃ>
COMMENTS_DIR = product.raw_dir("Social Data", "research_comments")  # products/<MÃ>/Raw Data/Social Data/research_comments
DEFAULT_OUT = COMMENTS_DIR / "korean_reviews_raw.csv"
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"
)

# App Store id + Google Play package cho từng app (VN storefront)
APPSTORE_APPS = {
    "HeyKorea": "6449217947",
    "LingoDeer": "1261193709",
    "Eggbun": "1082966024",
    "Memrise": "635966718",
    "Duolingo": "570060128",
}
GOOGLEPLAY_APPS = {
    "HeyKorea": "com.eup.heykorea",
    "LingoDeer": "com.lingodeer",
    # Eggbun: không phân phối Play VN (404) -> iOS-only
    "Memrise": "com.memrise.android.memrisecompanion",
    "Duolingo": "com.duolingo",
}


@dataclass
class Review:
    source: str          # appstore | googleplay
    app: str
    review_id: str
    rating: str
    title: str
    content: str
    author: str
    version: str
    date: str            # ISO nếu có (googleplay), rỗng nếu appstore
    thumbs_up: str = ""


@dataclass
class Coverage:
    source: str
    app: str
    count: int = 0
    pages: int = 0
    detail: str = ""
    versions: list[str] = field(default_factory=list)
    date_min: str = ""
    date_max: str = ""


def clean(value: str) -> str:
    return re.sub(r"\s+", " ", (value or "").replace(" ", " ")).strip()


def scrape_appstore(app: str, app_id: str, storefront: str, max_pages: int,
                    timeout: int) -> tuple[list[Review], Coverage]:
    session = requests.Session()
    session.headers.update({"User-Agent": UA, "Accept-Language": "vi-VN,vi;q=0.9"})
    reviews: dict[str, Review] = {}
    cov = Coverage("appstore", app)
    versions: set[str] = set()
    for page in range(1, max_pages + 1):
        url = (f"https://itunes.apple.com/{storefront}/rss/customerreviews/"
               f"page={page}/id={app_id}/sortby=mostrecent/json")
        try:
            resp = session.get(url, timeout=timeout)
            if resp.status_code != 200:
                cov.detail += f"p{page}=HTTP{resp.status_code}; "
                break
            data = resp.json()
        except (requests.RequestException, ValueError) as exc:
            cov.detail += f"p{page}={type(exc).__name__}; "
            break
        entries = data.get("feed", {}).get("entry", [])
        if isinstance(entries, dict):
            entries = [entries]
        # Trang đầu có phần tử đầu là metadata app (có im:name nhưng không im:rating)
        page_reviews = [e for e in entries if "im:rating" in e]
        if not page_reviews:
            cov.pages = page
            break
        for e in page_reviews:
            rid = e.get("id", {}).get("label", "")
            version = e.get("im:version", {}).get("label", "")
            versions.add(version)
            rv = Review(
                source="appstore", app=app, review_id=rid,
                rating=e.get("im:rating", {}).get("label", ""),
                title=clean(e.get("title", {}).get("label", "")),
                content=clean(e.get("content", {}).get("label", "")),
                author=clean(e.get("author", {}).get("name", {}).get("label", "")),
                version=version, date="",
            )
            reviews.setdefault(rid, rv)
        cov.pages = page
        time.sleep(0.4)
    result = list(reviews.values())
    cov.count = len(result)
    cov.versions = sorted(v for v in versions if v)
    cov.detail += f"{cov.pages} trang; {cov.count} review"
    return result, cov


def _walk(obj, path):
    for key in path:
        if obj is None:
            return None
        try:
            obj = obj[key]
        except (IndexError, KeyError, TypeError):
            return None
    return obj


def scrape_googleplay(app: str, package: str, count_target: int,
                      timeout: int) -> tuple[list[Review], Coverage]:
    session = requests.Session()
    session.headers.update({
        "User-Agent": UA,
        "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8",
    })
    url = ("https://play.google.com/_/PlayStoreUi/data/batchexecute"
           "?rpcids=UsvDTd&hl=vi&gl=VN")
    reviews: dict[str, Review] = {}
    cov = Coverage("googleplay", app)
    versions: set[str] = set()
    dates: list[str] = []
    token = None
    batch = 100
    pages = 0
    while len(reviews) < count_target and pages < 80:
        pagination = [batch, None, token] if token else [batch, None, None]
        # [null,null,[sortType=2 newest,[count,null,token]],[package,7]]
        inner = json.dumps([None, None, [2, None, pagination], [package, 7]])
        freq = json.dumps([[["UsvDTd", inner, None, "generic"]]])
        try:
            resp = session.post(url, data={"f.req": freq}, timeout=timeout)
        except requests.RequestException as exc:
            cov.detail += f"p{pages+1}={type(exc).__name__}; "
            break
        if resp.status_code != 200:
            cov.detail += f"p{pages+1}=HTTP{resp.status_code}; "
            break
        text = resp.text
        # Bỏ prefix )]}' và lấy dòng JSON chứa payload
        try:
            stripped = text[text.index("["):]
            envelope = json.loads(stripped)
            payload = None
            for row in envelope:
                if row and row[0] == "wrb.fr" and row[2]:
                    payload = json.loads(row[2])
                    break
            if payload is None:
                cov.detail += f"p{pages+1}=no-payload; "
                break
        except (ValueError, IndexError) as exc:
            cov.detail += f"p{pages+1}=parse:{type(exc).__name__}; "
            break
        items = payload[0] if payload and payload[0] else []
        if not items:
            break
        for it in items:
            rid = _walk(it, [0]) or ""
            author = _walk(it, [1, 0]) or ""
            content = _walk(it, [4]) or ""
            rating = _walk(it, [2])
            thumbs = _walk(it, [6])
            ts = _walk(it, [5, 0])
            version = _walk(it, [10]) or ""
            iso = ""
            if isinstance(ts, int):
                iso = dt.datetime.fromtimestamp(ts, dt.timezone.utc).astimezone(
                    dt.timezone(dt.timedelta(hours=7))).isoformat()
                dates.append(iso)
            versions.add(str(version))
            reviews[rid] = Review(
                source="googleplay", app=app, review_id=str(rid),
                rating=str(rating) if rating is not None else "",
                title="", content=clean(content), author=clean(author),
                version=str(version), date=iso,
                thumbs_up=str(thumbs) if thumbs is not None else "",
            )
        # token phân trang: payload[1][1]
        token = _walk(payload, [1, 1])
        pages += 1
        if not token:
            break
        time.sleep(0.6)
    result = list(reviews.values())
    cov.count = len(result)
    cov.pages = pages
    cov.versions = sorted(v for v in versions if v and v != "None")
    if dates:
        cov.date_min, cov.date_max = min(dates), max(dates)
    cov.detail += f"{pages} lượt; {cov.count} review"
    return result, cov


def write_csv(reviews: list[Review], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = list(Review.__dataclass_fields__)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for rv in reviews:
            writer.writerow(asdict(rv))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--storefront", default="vn")
    parser.add_argument("--max-pages", type=int, default=10, help="Số trang RSS App Store")
    parser.add_argument("--gp-count", type=int, default=600, help="Số review Google Play mục tiêu")
    parser.add_argument("--timeout", type=int, default=30)
    parser.add_argument("--skip-googleplay", action="store_true")
    parser.add_argument("--skip-appstore", action="store_true")
    args = parser.parse_args()

    all_reviews: list[Review] = []
    coverage: list[Coverage] = []

    if not args.skip_appstore:
        for app, app_id in APPSTORE_APPS.items():
            rv, cov = scrape_appstore(app, app_id, args.storefront, args.max_pages, args.timeout)
            all_reviews.extend(rv)
            coverage.append(cov)
            print(f"[appstore] {app}: {cov.detail}", flush=True)

    if not args.skip_googleplay:
        for app, package in GOOGLEPLAY_APPS.items():
            rv, cov = scrape_googleplay(app, package, args.gp_count, args.timeout)
            all_reviews.extend(rv)
            coverage.append(cov)
            print(f"[googleplay] {app}: {cov.detail}"
                  + (f" ({cov.date_min[:10]}..{cov.date_max[:10]})" if cov.date_min else ""),
                  flush=True)

    write_csv(all_reviews, args.out)
    print(f"\nTong review: {len(all_reviews)}")
    print(f"CSV: {args.out}")
    # in coverage json cạnh CSV để tra sau
    cov_path = args.out.with_name(args.out.stem + "_coverage.json")
    cov_path.write_text(json.dumps([asdict(c) for c in coverage], ensure_ascii=False, indent=2),
                        encoding="utf-8")
    print(f"Coverage: {cov_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
