#!/usr/bin/env python3
"""Kéo nội dung organic (chữ + HÌNH ẢNH + video) của Facebook Page và Instagram Business.

Khác `meta_organic_pull.py` (chỉ lấy chỉ số hiệu suất, không lấy nội dung):
script này lấy phần NỘI DUNG để đọc được bài đăng thực sự nói gì —
caption/message, chữ trong ảnh (qua file ảnh tải về), album/carousel đầy đủ,
thumbnail + file video để trích khung hình.

Đặc tính bắt buộc:
  * URL ảnh/video của Meta có CHỮ KÝ HẾT HẠN (~4 ngày) → metadata và file phải
    tải trong CÙNG một lần chạy. Script không bao giờ ghi URL ra để tải sau.
  * Không hardcode kênh: danh sách kênh phát hiện từ chính quyền của token.
    `config/social-read-registry.json` chỉ override nhãn/thị trường/ngôn ngữ OCR.
  * Đọc bài Facebook BẮT BUỘC dùng page access token (system user token bị từ chối).

Ví dụ:
    python scripts/meta_organic_harvest.py --since 2024-07-01 --until 2026-08-11
    python scripts/meta_organic_harvest.py --since 2024-07-01 --until 2026-08-11 --no-videos
    python scripts/meta_organic_harvest.py --list-channels
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

REPO = Path(__file__).resolve().parent.parent
CRED_PATH = REPO / "config" / "meta-credentials.json"
REGISTRY_PATH = REPO / "config" / "social-read-registry.json"
DEFAULT_VERSION = "v25.0"
DEFAULT_OUT = raw_dir("Social Data", "Graph Harvest", code=PROJECT)
DEFAULT_MEDIA = raw_dir("Social Data", "_media_cache", code=PROJECT)

FB_FIELDS = (
    "id,created_time,status_type,message,story,permalink_url,full_picture,"
    "attachments{media_type,type,title,description,url,target,"
    "media{image{src,width,height},source},"
    "subattachments{media{image{src,width,height},source},type,target,description}},"
    "shares,comments.limit(0).summary(total_count),reactions.limit(0).summary(total_count)"
)
IG_LIST_FIELDS = "id,timestamp,media_type,media_product_type"
IG_DETAIL_FIELDS = (
    "id,shortcode,permalink,timestamp,media_type,media_product_type,caption,"
    "media_url,thumbnail_url,like_count,comments_count,"
    "children{id,media_type,media_url,thumbnail_url}"
)

FB_COLUMNS = [
    "platform", "channel", "channel_id", "market", "post_id", "created_time",
    "quarter", "permalink", "post_type", "message", "attachment_title",
    "attachment_description", "n_assets", "asset_files", "video_files",
    "reactions_total", "comments_total", "shares_total",
]
IG_COLUMNS = [
    "platform", "channel", "channel_id", "market", "post_id", "created_time",
    "quarter", "permalink", "post_type", "media_product_type", "caption",
    "n_assets", "asset_files", "video_files", "like_count", "comments_count",
]

_print_lock = threading.Lock()


def log(msg: str) -> None:
    with _print_lock:
        sys.stderr.write(msg + "\n")
        sys.stderr.flush()


# ---------------------------------------------------------------- Graph client


class Graph:
    def __init__(self, token: str, version: str, timeout: int = 90):
        self.token = token
        self.version = version
        self.timeout = timeout
        self.calls = 0

    def _redact(self, text: str) -> str:
        return text.replace(self.token, "<TOKEN>") if self.token else text

    def get(self, path: str, token: str | None = None, **params):
        params = {k: v for k, v in params.items() if v is not None}
        params["access_token"] = token or self.token
        url = f"https://graph.facebook.com/{self.version}/{path}?" + urllib.parse.urlencode(params)
        return self.raw(url)

    def raw(self, url: str):
        last_err = None
        for attempt in range(4):
            try:
                self.calls += 1
                with urllib.request.urlopen(url, timeout=self.timeout) as resp:
                    return json.loads(resp.read().decode("utf-8"))
            except urllib.error.HTTPError as exc:
                body = exc.read().decode("utf-8", "replace")
                try:
                    err = json.loads(body)["error"]
                    msg = f"{err.get('code')}/{err.get('error_subcode')}: {err.get('message')}"
                except Exception:
                    msg = body[:300]
                last_err = RuntimeError(self._redact(msg))
                # 4/17/32/613 = throttling -> back off; else fail fast
                if any(f'"code": {c}' in body or f'"code":{c}' in body for c in (4, 17, 32, 613)):
                    time.sleep(5 * (attempt + 1))
                    continue
                raise last_err
            except Exception as exc:  # network hiccup
                last_err = RuntimeError(self._redact(str(exc)))
                time.sleep(2 * (attempt + 1))
        raise last_err

    def next_page(self, payload: dict):
        nxt = (payload.get("paging") or {}).get("next")
        if not nxt:
            return None
        # Meta trả next URL ghim version khác -> ép về version đang dùng
        return re.sub(r"/v\d+\.\d+/", f"/{self.version}/", nxt, count=1)


# ---------------------------------------------------------------- helpers


def quarter_of(iso_ts: str) -> str:
    dt = parse_ts(iso_ts)
    return f"{dt.year}Q{(dt.month - 1) // 3 + 1}" if dt else ""


def parse_ts(iso_ts: str):
    if not iso_ts:
        return None
    for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%S.%f%z"):
        try:
            return datetime.strptime(iso_ts, fmt)
        except ValueError:
            continue
    try:
        return datetime.fromisoformat(iso_ts.replace("Z", "+00:00"))
    except ValueError:
        return None


def repo_rel(path) -> str:
    """Đường dẫn tương đối repo nếu nằm trong repo, ngược lại giữ nguyên."""
    p = Path(path)
    try:
        return str(p.resolve().relative_to(REPO)).replace("\\", "/")
    except ValueError:
        return str(p).replace("\\", "/")


def slugify(text: str) -> str:
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE).strip().lower()
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-{2,}", "-", text)
    return text[:60] or "channel"


def load_registry() -> dict:
    if not REGISTRY_PATH.exists():
        return {"defaults": {}, "channels": []}
    return json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))


def load_token() -> str:
    if not CRED_PATH.exists():
        raise SystemExit(f"Thiếu {CRED_PATH} — không có token Meta để đọc kênh.")
    token = json.loads(CRED_PATH.read_text(encoding="utf-8")).get("access_token", "").strip()
    if not token:
        raise SystemExit("config/meta-credentials.json không có access_token.")
    return token


def discover_channels(g: Graph, registry: dict) -> list[dict]:
    """Kênh đọc được = suy từ chính quyền của token (không hardcode)."""
    overrides = {str(c.get("id")): c for c in registry.get("channels", [])}
    defaults = registry.get("defaults", {})
    channels: list[dict] = []
    payload = g.get("me/accounts", fields="id,name,access_token,instagram_business_account{id,username,name}", limit=100)
    while True:
        for page in payload.get("data", []):
            pid = str(page["id"])
            ov = overrides.get(pid, {})
            channels.append({
                "platform": "facebook",
                "id": pid,
                "name": page.get("name", ""),
                "label": ov.get("label") or page.get("name", ""),
                "market": ov.get("market", defaults.get("market", "")),
                "ocr_lang": ov.get("ocr_lang", defaults.get("ocr_lang", "eng")),
                "page_token": page.get("access_token", ""),
            })
            ig = page.get("instagram_business_account") or {}
            if ig.get("id"):
                iid = str(ig["id"])
                ov_ig = overrides.get(iid, {})
                channels.append({
                    "platform": "instagram",
                    "id": iid,
                    "name": ig.get("username", ""),
                    "label": ov_ig.get("label") or f"IG {ig.get('username', iid)}",
                    "market": ov_ig.get("market", defaults.get("market", "")),
                    "ocr_lang": ov_ig.get("ocr_lang", defaults.get("ocr_lang", "eng")),
                    "page_token": "",
                    "linked_page": pid,
                })
        nxt = g.next_page(payload)
        if not nxt:
            break
        payload = g.raw(nxt)
    return channels


# ---------------------------------------------------------------- listing


def fb_posts(g: Graph, channel: dict, since: str, until: str, limit: int = 50):
    payload = g.get(
        f"{channel['id']}/published_posts",
        token=channel["page_token"],
        fields=FB_FIELDS,
        since=since,
        until=until,
        limit=limit,
    )
    while True:
        for row in payload.get("data", []):
            yield row
        nxt = g.next_page(payload)
        if not nxt:
            return
        payload = g.raw(nxt)


def ig_media_ids(g: Graph, channel: dict, since_dt, until_dt, limit: int = 100):
    """/{ig}/media không lọc theo ngày đáng tin -> phân trang rồi lọc phía client."""
    ids: list[str] = []
    payload = g.get(f"{channel['id']}/media", fields=IG_LIST_FIELDS, limit=limit)
    stop = False
    while not stop:
        for row in payload.get("data", []):
            ts = parse_ts(row.get("timestamp", ""))
            if ts is None:
                continue
            if ts < since_dt:
                stop = True
                break
            if ts >= until_dt:
                continue
            ids.append(row["id"])
        if stop:
            break
        nxt = g.next_page(payload)
        if not nxt:
            break
        payload = g.raw(nxt)
    return ids


def ig_media_details(g: Graph, ids: list[str], batch: int = 50):
    out = []
    for i in range(0, len(ids), batch):
        chunk = ids[i:i + batch]
        payload = g.get("", ids=",".join(chunk), fields=IG_DETAIL_FIELDS)
        for mid in chunk:
            row = payload.get(mid)
            if row:
                out.append(row)
    return out


# ---------------------------------------------------------------- assets


def fb_assets(row: dict) -> list[tuple[str, str]]:
    """-> [(kind, url)] với kind ∈ {image, video}. Ảnh cover đứng đầu."""
    assets: list[tuple[str, str]] = []
    seen: set[str] = set()

    def add(kind: str, url: str | None):
        if url and url not in seen:
            seen.add(url)
            assets.append((kind, url))

    atts = ((row.get("attachments") or {}).get("data") or [])
    for att in atts:
        subs = ((att.get("subattachments") or {}).get("data") or [])
        if subs:
            for sub in subs:
                media = sub.get("media") or {}
                add("image", ((media.get("image") or {}).get("src")))
                add("video", media.get("source"))
        else:
            media = att.get("media") or {}
            add("image", ((media.get("image") or {}).get("src")))
            add("video", media.get("source"))
    if not any(k == "image" for k, _ in assets):
        add("image", row.get("full_picture"))
    return assets


def ig_assets(row: dict) -> list[tuple[str, str]]:
    assets: list[tuple[str, str]] = []
    seen: set[str] = set()

    def add(kind: str, url: str | None):
        if url and url not in seen:
            seen.add(url)
            assets.append((kind, url))

    mtype = row.get("media_type")
    if mtype == "CAROUSEL_ALBUM":
        for child in ((row.get("children") or {}).get("data") or []):
            if child.get("media_type") == "VIDEO":
                add("image", child.get("thumbnail_url"))
                add("video", child.get("media_url"))
            else:
                add("image", child.get("media_url"))
        if not assets:
            add("image", row.get("media_url"))
    elif mtype == "VIDEO":
        add("image", row.get("thumbnail_url"))
        add("video", row.get("media_url"))
    else:
        add("image", row.get("media_url"))
        add("image", row.get("thumbnail_url"))
    return assets


EXT_BY_TYPE = {
    "image/jpeg": ".jpg", "image/jpg": ".jpg", "image/png": ".png",
    "image/webp": ".webp", "image/gif": ".gif",
    "video/mp4": ".mp4", "video/quicktime": ".mov",
}


def download(url: str, dest_noext: Path, want_video: bool, max_mb: int) -> str | None:
    """Tải 1 asset. Trả về đường dẫn tương đối (str) hoặc None."""
    for existing in dest_noext.parent.glob(dest_noext.name + ".*"):
        if existing.stat().st_size > 0:
            return str(existing)
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (compatible; marketing-intel harvest)",
        "Accept": "*/*",
    })
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            ctype = (resp.headers.get("Content-Type") or "").split(";")[0].strip().lower()
            if ctype.startswith("video/") and not want_video:
                return None
            clen = resp.headers.get("Content-Length")
            if clen and int(clen) > max_mb * 1024 * 1024:
                return None
            ext = EXT_BY_TYPE.get(ctype, ".bin")
            dest = dest_noext.with_suffix(ext)
            dest.parent.mkdir(parents=True, exist_ok=True)
            data = resp.read(max_mb * 1024 * 1024 + 1)
            if len(data) > max_mb * 1024 * 1024:
                return None
            dest.write_bytes(data)
            return str(dest)
    except Exception:
        return None


# ---------------------------------------------------------------- harvest


def harvest_channel(g: Graph, channel: dict, args, media_root: Path, out_dir: Path) -> dict:
    since_dt = datetime.strptime(args.since, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    until_dt = datetime.strptime(args.until, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    slug = slugify(f"{channel['platform']}-{channel['name'] or channel['id']}")
    ch_media = media_root / slug
    rows_out: list[dict] = []
    manifest_rows: list[dict] = []
    fail_assets = 0

    if channel["platform"] == "facebook":
        raw_rows = list(fb_posts(g, channel, args.since, args.until))
        asset_fn, columns = fb_assets, FB_COLUMNS
    else:
        ids = ig_media_ids(g, channel, since_dt, until_dt)
        raw_rows = ig_media_details(g, ids)
        asset_fn, columns = ig_assets, IG_COLUMNS

    jobs: list[tuple[dict, list[tuple[str, str]]]] = []
    for row in raw_rows:
        jobs.append((row, asset_fn(row)))

    # tải media song song (CDN không tính vào quota Graph)
    results: dict[str, list[tuple[str, str]]] = {}
    lock = threading.Lock()

    def work(item):
        nonlocal fail_assets
        row, assets = item
        pid = row["id"]
        local: list[tuple[str, str]] = []
        for idx, (kind, url) in enumerate(assets):
            if kind == "video" and args.no_videos:
                continue
            dest = ch_media / f"{pid.replace('_', '-')}_{idx:02d}"
            path = download(url, dest, want_video=not args.no_videos, max_mb=args.max_mb)
            if path:
                local.append((kind, path))
            else:
                with lock:
                    fail_assets += 1
        with lock:
            results[pid] = local

    if not args.no_media and jobs:
        with ThreadPoolExecutor(max_workers=args.threads) as pool:
            list(pool.map(work, jobs))

    for row, _assets in jobs:
        pid = row["id"]
        local = results.get(pid, [])
        imgs = [p for k, p in local if k == "image"]
        vids = [p for k, p in local if k == "video"]
        rel = lambda paths: "|".join(repo_rel(p) for p in paths)
        if channel["platform"] == "facebook":
            atts = ((row.get("attachments") or {}).get("data") or [{}])
            att0 = atts[0] if atts else {}
            rec = {
                "platform": "facebook",
                "channel": channel["label"],
                "channel_id": channel["id"],
                "market": channel["market"],
                "post_id": pid,
                "created_time": row.get("created_time", ""),
                "quarter": quarter_of(row.get("created_time", "")),
                "permalink": row.get("permalink_url", ""),
                "post_type": row.get("status_type", "") or att0.get("media_type", ""),
                "message": (row.get("message") or row.get("story") or "").replace("\r", " "),
                "attachment_title": att0.get("title", ""),
                "attachment_description": att0.get("description", ""),
                "n_assets": len(imgs) + len(vids),
                "asset_files": rel(imgs),
                "video_files": rel(vids),
                "reactions_total": ((row.get("reactions") or {}).get("summary") or {}).get("total_count", ""),
                "comments_total": ((row.get("comments") or {}).get("summary") or {}).get("total_count", ""),
                "shares_total": (row.get("shares") or {}).get("count", ""),
            }
        else:
            rec = {
                "platform": "instagram",
                "channel": channel["label"],
                "channel_id": channel["id"],
                "market": channel["market"],
                "post_id": pid,
                "created_time": row.get("timestamp", ""),
                "quarter": quarter_of(row.get("timestamp", "")),
                "permalink": row.get("permalink", ""),
                "post_type": row.get("media_type", ""),
                "media_product_type": row.get("media_product_type", ""),
                "caption": (row.get("caption") or "").replace("\r", " "),
                "n_assets": len(imgs) + len(vids),
                "asset_files": rel(imgs),
                "video_files": rel(vids),
                "like_count": row.get("like_count", ""),
                "comments_count": row.get("comments_count", ""),
            }
        rows_out.append(rec)
        for kind, path in local:
            manifest_rows.append({
                "channel": channel["label"],
                "channel_id": channel["id"],
                "market": channel["market"],
                "ocr_lang": channel["ocr_lang"],
                "post_id": pid,
                "created_time": rec["created_time"],
                "quarter": rec["quarter"],
                "kind": kind,
                "path": repo_rel(path),
            })

    rows_out.sort(key=lambda r: r["created_time"])
    out_dir.mkdir(parents=True, exist_ok=True)
    csv_path = out_dir / f"posts_{slug}.csv"
    with csv_path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows_out)

    by_quarter: dict[str, int] = {}
    for r in rows_out:
        by_quarter[r["quarter"]] = by_quarter.get(r["quarter"], 0) + 1

    return {
        "channel": channel["label"],
        "platform": channel["platform"],
        "channel_id": channel["id"],
        "market": channel["market"],
        "ocr_lang": channel["ocr_lang"],
        "posts": len(rows_out),
        "by_quarter": dict(sorted(by_quarter.items())),
        "images": sum(1 for m in manifest_rows if m["kind"] == "image"),
        "videos": sum(1 for m in manifest_rows if m["kind"] == "video"),
        "assets_failed": fail_assets,
        "csv": repo_rel(csv_path),
        "oldest": rows_out[0]["created_time"] if rows_out else "",
        "newest": rows_out[-1]["created_time"] if rows_out else "",
        "_manifest_rows": manifest_rows,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--since", default="2024-07-01", help="ngày bắt đầu YYYY-MM-DD (bao gồm)")
    ap.add_argument("--until", default=None, help="ngày kết thúc YYYY-MM-DD (loại trừ). Mặc định: hôm nay+1")
    ap.add_argument("--out", default=str(DEFAULT_OUT), help="thư mục ghi CSV")
    ap.add_argument("--media-dir", default=str(DEFAULT_MEDIA), help="thư mục cache ảnh/video (gitignored)")
    ap.add_argument("--channels", default="", help="lọc theo id hoặc tên, cách nhau dấu phẩy")
    ap.add_argument("--platform", choices=["facebook", "instagram"], default=None)
    ap.add_argument("--api-version", default=DEFAULT_VERSION)
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--max-mb", type=int, default=80, help="bỏ qua asset lớn hơn (MB)")
    ap.add_argument("--no-media", action="store_true", help="chỉ lấy metadata, không tải file")
    ap.add_argument("--no-videos", action="store_true", help="không tải file video (vẫn giữ thumbnail)")
    ap.add_argument("--list-channels", action="store_true", help="chỉ liệt kê kênh đọc được rồi thoát")
    args = ap.parse_args()

    if not args.until:
        args.until = (datetime.now(timezone.utc) + timedelta(days=1)).strftime("%Y-%m-%d")

    token = load_token()
    registry = load_registry()
    g = Graph(token, args.api_version)
    channels = discover_channels(g, registry)

    if args.platform:
        channels = [c for c in channels if c["platform"] == args.platform]
    if args.channels:
        wanted = {w.strip().lower() for w in args.channels.split(",") if w.strip()}
        channels = [c for c in channels
                    if c["id"] in wanted or c["name"].lower() in wanted or c["label"].lower() in wanted]

    if args.list_channels:
        for c in channels:
            print(f"{c['platform']:<10} {c['id']:<20} {c['market']:<4} {c['ocr_lang']:<16} {c['label']}")
        return 0

    out_dir = Path(args.out)
    media_root = Path(args.media_dir)
    started = datetime.now(timezone.utc)
    summaries = []
    manifest_rows: list[dict] = []

    for ch in channels:
        t0 = time.time()
        log(f"[{ch['label']}] bắt đầu…")
        try:
            summary = harvest_channel(g, ch, args, media_root, out_dir)
        except Exception as exc:
            log(f"[{ch['label']}] LỖI: {exc}")
            summaries.append({"channel": ch["label"], "channel_id": ch["id"], "error": str(exc)})
            continue
        manifest_rows.extend(summary.pop("_manifest_rows"))
        summary["seconds"] = round(time.time() - t0, 1)
        summaries.append(summary)
        log(f"[{ch['label']}] {summary['posts']} bài | {summary['images']} ảnh | "
            f"{summary['videos']} video | lỗi asset {summary['assets_failed']} | {summary['seconds']}s")

    out_dir.mkdir(parents=True, exist_ok=True)
    manifest_csv = out_dir / "media_manifest.csv"
    with manifest_csv.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=[
            "channel", "channel_id", "market", "ocr_lang", "post_id",
            "created_time", "quarter", "kind", "path"])
        writer.writeheader()
        writer.writerows(manifest_rows)

    manifest = {
        "generated_at": started.isoformat(),
        "window": {"since": args.since, "until": args.until},
        "api_version": args.api_version,
        "graph_calls": g.calls,
        "media_dir": repo_rel(media_root),
        "channels": summaries,
        "totals": {
            "posts": sum(s.get("posts", 0) for s in summaries),
            "images": sum(s.get("images", 0) for s in summaries),
            "videos": sum(s.get("videos", 0) for s in summaries),
            "assets_failed": sum(s.get("assets_failed", 0) for s in summaries),
        },
    }
    (out_dir / "harvest_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    log(json.dumps(manifest["totals"], ensure_ascii=False))
    log(f"CSV: {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
