#!/usr/bin/env python3
"""Kéo TIẾNG NÓI người dùng + THAM CHIẾU ĐỐI THỦ từ Meta Graph API (read-only).

Bổ sung cho 2 script organic đã có:
  * `meta_organic_pull.py`     -> chỉ số hiệu suất từng bài
  * `meta_organic_harvest.py`  -> nội dung bài + file ảnh/video
  * script này                 -> comment/reply, mention, hashtag công khai,
                                  và số công khai của account đối thủ (business discovery)

Bốn lệnh con:
  comments   comment + reply của bài FB Page và IG Business trong cửa sổ ngày
  mentions   media mà kênh IG bị @mention/tag (tiếng nói ngoài kênh)
  hashtag    bài công khai theo hashtag (top_media + recent_media)
  compet     số công khai của account đối thủ qua business_discovery

Đặc tính bắt buộc:
  * Không hardcode kênh: kênh phát hiện từ chính quyền của token
    (`config/social-read-registry.json` chỉ override nhãn/thị trường).
  * Không hardcode đối thủ/hashtag: đọc `config/social-competitor-registry.json`.
  * Đọc bài + comment Facebook BẮT BUỘC dùng page access token.
  * Hashtag Search bị Meta giới hạn 30 hashtag duy nhất / 7 ngày / mỗi account IG
    -> script giữ sổ dùng (`_hashtag_ledger.json`) và chặn trước khi vượt hạn.

Ví dụ:
    python scripts/meta_organic_voice.py comments --since 2026-07-01
    python scripts/meta_organic_voice.py mentions
    python scripts/meta_organic_voice.py hashtag --tags hashtag1,hashtag2 --market VN
    python scripts/meta_organic_voice.py compet --probe
    python scripts/meta_organic_voice.py compet --media 12
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO = Path(__file__).resolve().parent.parent
CRED_PATH = REPO / "config" / "meta-credentials.json"
CHANNEL_REGISTRY = REPO / "config" / "social-read-registry.json"
COMPET_REGISTRY = REPO / "config" / "social-competitor-registry.json"
DEFAULT_VERSION = "v25.0"
DEFAULT_OUT = raw_dir("Social Data", "Graph Voice", code=PROJECT)
LEDGER = "_hashtag_ledger.json"
HASHTAG_WINDOW_DAYS = 7
HASHTAG_CAP = 30


def log(msg: str) -> None:
    sys.stderr.write(msg + "\n")
    sys.stderr.flush()


def repo_rel(path) -> str:
    p = Path(path)
    try:
        return str(p.resolve().relative_to(REPO)).replace("\\", "/")
    except ValueError:
        return str(p).replace("\\", "/")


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


def clean(text) -> str:
    if text is None:
        return ""
    return re.sub(r"\s+", " ", str(text)).strip()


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
                if any(f'"code": {c}' in body or f'"code":{c}' in body for c in (4, 17, 32, 613)):
                    time.sleep(5 * (attempt + 1))
                    continue
                raise last_err
            except Exception as exc:
                last_err = RuntimeError(self._redact(str(exc)))
                time.sleep(2 * (attempt + 1))
        raise last_err

    def next_page(self, payload: dict):
        nxt = (payload.get("paging") or {}).get("next")
        if not nxt:
            return None
        return re.sub(r"/v\d+\.\d+/", f"/{self.version}/", nxt, count=1)

    def pages(self, path: str, token: str | None = None, max_pages: int = 50, **params):
        payload = self.get(path, token=token, **params)
        seen = 0
        while True:
            for row in payload.get("data", []):
                yield row
            seen += 1
            nxt = self.next_page(payload) if seen < max_pages else None
            if not nxt:
                return
            payload = self.raw(nxt)


# ---------------------------------------------------------------- setup


def load_token() -> str:
    if not CRED_PATH.exists():
        raise SystemExit(f"Thiếu {repo_rel(CRED_PATH)} — không có token Meta để đọc.")
    token = json.loads(CRED_PATH.read_text(encoding="utf-8")).get("access_token", "").strip()
    if not token:
        raise SystemExit(f"{repo_rel(CRED_PATH)} không có access_token.")
    return token


def load_json(path: Path, default):
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def discover_channels(g: Graph) -> list[dict]:
    """Kênh đọc được = suy từ quyền của token; registry chỉ override nhãn/thị trường."""
    registry = load_json(CHANNEL_REGISTRY, {"defaults": {}, "channels": []})
    overrides = {str(c.get("id")): c for c in registry.get("channels", [])}
    defaults = registry.get("defaults", {})
    channels: list[dict] = []
    for page in g.pages(
        "me/accounts",
        fields="id,name,access_token,instagram_business_account{id,username,name}",
        limit=100,
    ):
        pid = str(page["id"])
        ov = overrides.get(pid, {})
        channels.append({
            "platform": "facebook",
            "id": pid,
            "name": page.get("name", ""),
            "label": ov.get("label") or page.get("name", ""),
            "market": ov.get("market", defaults.get("market", "")),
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
                "page_token": "",
                "linked_page": pid,
            })
    return channels


def filter_channels(channels: list[dict], platform: str | None, wanted: str, market: str) -> list[dict]:
    out = channels
    if platform:
        out = [c for c in out if c["platform"] == platform]
    if market:
        keep = {m.strip().upper() for m in market.split(",") if m.strip()}
        out = [c for c in out if (c.get("market") or "").upper() in keep]
    if wanted:
        keys = {w.strip().lower() for w in wanted.split(",") if w.strip()}
        out = [c for c in out
               if c["id"] in keys or (c["name"] or "").lower() in keys or (c["label"] or "").lower() in keys]
    return out


def write_csv(path: Path, rows: list[dict], columns: list[str]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    return path


def save_manifest(out_dir: Path, name: str, payload: dict) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / name).write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


# ---------------------------------------------------------------- comments

COMMENT_COLUMNS = [
    "platform", "channel", "channel_id", "market", "post_id", "post_created_time",
    "post_permalink", "comment_id", "parent_comment_id", "is_reply", "created_time",
    "author", "author_id", "message", "like_count", "reply_count", "is_hidden",
]

FB_COMMENT_FIELDS = "id,created_time,message,like_count,comment_count,is_hidden,from{id,name},parent{id}"
IG_COMMENT_FIELDS = (
    "id,timestamp,text,username,like_count,hidden,"
    "replies{id,timestamp,text,username,like_count,hidden}"
)


def fb_post_list(g: Graph, channel: dict, since: str, until: str, limit: int = 50):
    yield from g.pages(
        f"{channel['id']}/published_posts",
        token=channel["page_token"],
        fields="id,created_time,permalink_url,comments.limit(0).summary(total_count)",
        since=since,
        until=until,
        limit=limit,
    )


def ig_post_list(g: Graph, channel: dict, since_dt, until_dt, limit: int = 100):
    """/{ig}/media không lọc ngày đáng tin -> phân trang rồi lọc phía client."""
    out = []
    for row in g.pages(
        f"{channel['id']}/media",
        fields="id,timestamp,permalink,comments_count",
        limit=limit,
    ):
        ts = parse_ts(row.get("timestamp", ""))
        if ts is None:
            continue
        if ts < since_dt:
            break
        if ts >= until_dt:
            continue
        out.append(row)
    return out


def pull_comments(g: Graph, args) -> int:
    until = args.until or (datetime.now(timezone.utc) + timedelta(days=1)).strftime("%Y-%m-%d")
    since_dt = parse_ts(f"{args.since}T00:00:00+0000")
    until_dt = parse_ts(f"{until}T00:00:00+0000")
    channels = filter_channels(discover_channels(g), args.platform, args.channels, args.market)
    rows: list[dict] = []
    summaries: list[dict] = []

    for ch in channels:
        n_posts = 0
        n_comments = 0
        issues: list[str] = []
        try:
            if ch["platform"] == "facebook":
                posts = list(fb_post_list(g, ch, args.since, until))
                for post in posts:
                    n_posts += 1
                    total = ((post.get("comments") or {}).get("summary") or {}).get("total_count", 0)
                    if not total:
                        continue
                    try:
                        for cm in g.pages(
                            f"{post['id']}/comments",
                            token=ch["page_token"],
                            fields=FB_COMMENT_FIELDS,
                            filter="stream",
                            order="chronological",
                            limit=100,
                            max_pages=args.max_pages,
                        ):
                            author = cm.get("from") or {}
                            parent = (cm.get("parent") or {}).get("id", "")
                            rows.append({
                                "platform": "facebook",
                                "channel": ch["label"], "channel_id": ch["id"], "market": ch["market"],
                                "post_id": post["id"], "post_created_time": post.get("created_time", ""),
                                "post_permalink": post.get("permalink_url", ""),
                                "comment_id": cm.get("id", ""), "parent_comment_id": parent,
                                "is_reply": "1" if parent else "0",
                                "created_time": cm.get("created_time", ""),
                                "author": clean(author.get("name")), "author_id": author.get("id", ""),
                                "message": clean(cm.get("message")),
                                "like_count": cm.get("like_count", ""),
                                "reply_count": cm.get("comment_count", ""),
                                "is_hidden": "1" if cm.get("is_hidden") else "0",
                            })
                            n_comments += 1
                    except Exception as exc:
                        issues.append(f"{post['id']}: {exc}")
            else:
                posts = ig_post_list(g, ch, since_dt, until_dt)
                for post in posts:
                    n_posts += 1
                    if not post.get("comments_count"):
                        continue
                    try:
                        for cm in g.pages(
                            f"{post['id']}/comments",
                            fields=IG_COMMENT_FIELDS,
                            limit=50,
                            max_pages=args.max_pages,
                        ):
                            base = {
                                "platform": "instagram",
                                "channel": ch["label"], "channel_id": ch["id"], "market": ch["market"],
                                "post_id": post["id"], "post_created_time": post.get("timestamp", ""),
                                "post_permalink": post.get("permalink", ""),
                            }
                            replies = ((cm.get("replies") or {}).get("data") or [])
                            rows.append({
                                **base,
                                "comment_id": cm.get("id", ""), "parent_comment_id": "", "is_reply": "0",
                                "created_time": cm.get("timestamp", ""),
                                "author": clean(cm.get("username")), "author_id": "",
                                "message": clean(cm.get("text")),
                                "like_count": cm.get("like_count", ""),
                                "reply_count": len(replies),
                                "is_hidden": "1" if cm.get("hidden") else "0",
                            })
                            n_comments += 1
                            for rp in replies:
                                rows.append({
                                    **base,
                                    "comment_id": rp.get("id", ""),
                                    "parent_comment_id": cm.get("id", ""), "is_reply": "1",
                                    "created_time": rp.get("timestamp", ""),
                                    "author": clean(rp.get("username")), "author_id": "",
                                    "message": clean(rp.get("text")),
                                    "like_count": rp.get("like_count", ""),
                                    "reply_count": "",
                                    "is_hidden": "1" if rp.get("hidden") else "0",
                                })
                                n_comments += 1
                    except Exception as exc:
                        issues.append(f"{post['id']}: {exc}")
        except Exception as exc:
            issues.append(str(exc))

        summaries.append({
            "channel": ch["label"], "platform": ch["platform"], "channel_id": ch["id"],
            "market": ch["market"], "posts_scanned": n_posts, "comments": n_comments,
            "issues": issues[:5], "issues_total": len(issues),
        })
        log(f"[{ch['label']}] {n_posts} bài | {n_comments} comment"
            + (f" | {len(issues)} lỗi" if issues else ""))

    rows.sort(key=lambda r: (r["created_time"] or "", r["comment_id"]))
    out_dir = Path(args.out)
    tag = f"{args.since.replace('-', '')}_{until.replace('-', '')}"
    csv_path = write_csv(out_dir / f"comments_{tag}.csv", rows, COMMENT_COLUMNS)
    save_manifest(out_dir, f"comments_manifest_{tag}.json", {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "window": {"since": args.since, "until": until},
        "api_version": g.version, "graph_calls": g.calls,
        "csv": repo_rel(csv_path), "rows": len(rows), "channels": summaries,
    })
    log(f"CSV: {repo_rel(csv_path)} ({len(rows)} dòng)")
    return 0


# ---------------------------------------------------------------- mentions

MENTION_COLUMNS = [
    "channel", "channel_id", "market", "media_id", "created_time", "author_username",
    "media_type", "permalink", "caption", "like_count", "comments_count",
]


def pull_mentions(g: Graph, args) -> int:
    channels = [c for c in filter_channels(discover_channels(g), "instagram", args.channels, args.market)]
    rows: list[dict] = []
    summaries: list[dict] = []
    for ch in channels:
        n = 0
        issues: list[str] = []
        try:
            for m in g.pages(
                f"{ch['id']}/tags",
                fields="id,timestamp,media_type,permalink,caption,username,like_count,comments_count",
                limit=50,
                max_pages=args.max_pages,
            ):
                rows.append({
                    "channel": ch["label"], "channel_id": ch["id"], "market": ch["market"],
                    "media_id": m.get("id", ""), "created_time": m.get("timestamp", ""),
                    "author_username": clean(m.get("username")),
                    "media_type": m.get("media_type", ""), "permalink": m.get("permalink", ""),
                    "caption": clean(m.get("caption")),
                    "like_count": m.get("like_count", ""), "comments_count": m.get("comments_count", ""),
                })
                n += 1
        except Exception as exc:
            issues.append(str(exc))
        summaries.append({"channel": ch["label"], "channel_id": ch["id"], "market": ch["market"],
                          "mentions": n, "issues": issues})
        log(f"[{ch['label']}] {n} mention" + (f" | lỗi: {issues[0]}" if issues else ""))

    rows.sort(key=lambda r: r["created_time"] or "")
    out_dir = Path(args.out)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d")
    csv_path = write_csv(out_dir / f"mentions_{stamp}.csv", rows, MENTION_COLUMNS)
    save_manifest(out_dir, f"mentions_manifest_{stamp}.json", {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "api_version": g.version, "graph_calls": g.calls,
        "csv": repo_rel(csv_path), "rows": len(rows), "channels": summaries,
    })
    log(f"CSV: {repo_rel(csv_path)} ({len(rows)} dòng)")
    return 0


# ---------------------------------------------------------------- hashtag

HASHTAG_COLUMNS = [
    "hashtag", "edge", "queried_by_channel", "market", "media_id", "created_time",
    "media_type", "permalink", "caption", "like_count", "comments_count",
]


def ledger_load(out_dir: Path) -> dict:
    return load_json(out_dir / LEDGER, {})


def ledger_recent(ledger: dict, ig_id: str) -> dict:
    """{hashtag: iso_ts} các hashtag đã hỏi trong 7 ngày gần nhất."""
    cutoff = datetime.now(timezone.utc) - timedelta(days=HASHTAG_WINDOW_DAYS)
    out = {}
    for tag, ts in (ledger.get(ig_id) or {}).items():
        dt = parse_ts(ts)
        if dt and dt >= cutoff:
            out[tag] = ts
    return out


def pull_hashtag(g: Graph, args) -> int:
    registry = load_json(COMPET_REGISTRY, {})
    channels = filter_channels(discover_channels(g), "instagram", args.channels, args.market)
    if not channels:
        log("Không có kênh IG nào khớp bộ lọc — hashtag search phải hỏi thay cho một account IG.")
        return 2
    ch = channels[0]

    tags = [t.strip().lstrip("#") for t in (args.tags or "").split(",") if t.strip()]
    if not tags:
        conf = registry.get("hashtags") or {}
        market_key = (ch.get("market") or "").upper()
        tags = [t.lstrip("#") for t in (conf.get(market_key) or conf.get("global") or [])]
    if not tags:
        log("Chưa có hashtag nào: truyền --tags hoặc khai trong "
            f"{repo_rel(COMPET_REGISTRY)} mục 'hashtags'.")
        return 2

    out_dir = Path(args.out)
    ledger = ledger_load(out_dir)
    recent = ledger_recent(ledger, ch["id"])
    fresh = [t for t in tags if t not in recent]
    budget = HASHTAG_CAP - len(recent)
    if len(fresh) > max(budget, 0):
        log(f"Hạn hashtag: account {ch['label']} đã dùng {len(recent)}/{HASHTAG_CAP} hashtag trong "
            f"{HASHTAG_WINDOW_DAYS} ngày → chỉ hỏi {max(budget, 0)} hashtag mới trong lần này.")
        allowed = set(fresh[:max(budget, 0)]) | set(recent)
        tags = [t for t in tags if t in allowed]

    rows: list[dict] = []
    summaries: list[dict] = []
    edges = ["top_media"] if args.top_only else ["top_media", "recent_media"]
    for tag in tags:
        try:
            found = g.get("ig_hashtag_search", user_id=ch["id"], q=tag)
            hid = ((found.get("data") or [{}])[0]).get("id")
        except Exception as exc:
            summaries.append({"hashtag": tag, "error": str(exc)})
            log(f"#{tag}: lỗi tra id — {exc}")
            continue
        if not hid:
            summaries.append({"hashtag": tag, "error": "không tìm thấy hashtag"})
            continue
        ledger.setdefault(ch["id"], {})[tag] = datetime.now(timezone.utc).isoformat()
        counts = {}
        for edge in edges:
            n = 0
            try:
                for m in g.pages(
                    f"{hid}/{edge}",
                    user_id=ch["id"],
                    fields="id,timestamp,media_type,permalink,caption,like_count,comments_count",
                    limit=50,
                    max_pages=args.max_pages,
                ):
                    rows.append({
                        "hashtag": tag, "edge": edge,
                        "queried_by_channel": ch["label"], "market": ch["market"],
                        "media_id": m.get("id", ""), "created_time": m.get("timestamp", ""),
                        "media_type": m.get("media_type", ""), "permalink": m.get("permalink", ""),
                        "caption": clean(m.get("caption")),
                        "like_count": m.get("like_count", ""), "comments_count": m.get("comments_count", ""),
                    })
                    n += 1
                    if args.limit and n >= args.limit:
                        break
            except Exception as exc:
                summaries.append({"hashtag": tag, "edge": edge, "error": str(exc)})
            counts[edge] = n
        summaries.append({"hashtag": tag, "hashtag_id": hid, **counts})
        log(f"#{tag}: " + " | ".join(f"{k}={v}" for k, v in counts.items()))

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / LEDGER).write_text(json.dumps(ledger, ensure_ascii=False, indent=2), encoding="utf-8")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d")
    csv_path = write_csv(out_dir / f"hashtag_media_{stamp}.csv", rows, HASHTAG_COLUMNS)
    save_manifest(out_dir, f"hashtag_manifest_{stamp}.json", {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "queried_by": {"channel": ch["label"], "channel_id": ch["id"], "market": ch["market"]},
        "api_version": g.version, "graph_calls": g.calls,
        "hashtag_quota": {"cap_per_7d": HASHTAG_CAP, "used_before_run": len(recent)},
        "csv": repo_rel(csv_path), "rows": len(rows), "hashtags": summaries,
        "note": "recent_media chỉ trả bài trong 24h gần nhất (giới hạn của Meta).",
    })
    log(f"CSV: {repo_rel(csv_path)} ({len(rows)} dòng)")
    return 0


# ---------------------------------------------------------------- competitors

COMPET_PROFILE_COLUMNS = [
    "competitor", "ig_username", "resolved", "name", "followers_count", "follows_count",
    "media_count", "biography", "website", "market", "queried_by_channel", "queried_at", "error",
]
COMPET_MEDIA_COLUMNS = [
    "competitor", "ig_username", "media_id", "created_time", "media_type", "media_product_type",
    "permalink", "caption", "like_count", "comments_count", "engagement", "queried_by_channel",
]

BD_PROFILE_FIELDS = "username,name,followers_count,follows_count,media_count,biography,website"
BD_MEDIA_FIELDS = (
    "id,timestamp,media_type,media_product_type,permalink,caption,like_count,comments_count"
)


def business_discovery(g: Graph, ig_id: str, username: str, media_limit: int) -> dict:
    media_part = f",media.limit({media_limit}){{{BD_MEDIA_FIELDS}}}" if media_limit else ""
    fields = f"business_discovery.username({username}){{{BD_PROFILE_FIELDS}{media_part}}}"
    payload = g.get(ig_id, fields=fields)
    return payload.get("business_discovery") or {}


def pull_competitors(g: Graph, args) -> int:
    registry = load_json(COMPET_REGISTRY, {})
    entries = registry.get("competitors") or []
    if args.usernames:
        wanted = [u.strip().lstrip("@") for u in args.usernames.split(",") if u.strip()]
        entries = [{"name": u, "ig_username": u} for u in wanted]
    if not entries:
        log(f"Chưa có đối thủ nào: truyền --usernames hoặc khai trong {repo_rel(COMPET_REGISTRY)}.")
        return 2

    channels = filter_channels(discover_channels(g), "instagram", args.channels, args.market)
    if not channels:
        log("Không có kênh IG nào khớp bộ lọc — business_discovery phải hỏi thay cho một account IG.")
        return 2
    ch = channels[0]

    media_limit = 0 if args.probe else args.media
    profiles: list[dict] = []
    media_rows: list[dict] = []
    now_iso = datetime.now(timezone.utc).isoformat()

    for ent in entries:
        uname = (ent.get("ig_username") or "").strip().lstrip("@")
        if not uname:
            continue
        row = {
            "competitor": ent.get("name") or uname, "ig_username": uname, "resolved": "0",
            "market": ent.get("market", ""), "queried_by_channel": ch["label"],
            "queried_at": now_iso, "error": "",
        }
        try:
            bd = business_discovery(g, ch["id"], uname, media_limit)
        except Exception as exc:
            row["error"] = str(exc)
            profiles.append(row)
            log(f"@{uname}: KHÔNG đọc được — {exc}")
            continue
        if not bd:
            row["error"] = "business_discovery trả rỗng"
            profiles.append(row)
            log(f"@{uname}: rỗng")
            continue
        row.update({
            "resolved": "1",
            "name": clean(bd.get("name")),
            "followers_count": bd.get("followers_count", ""),
            "follows_count": bd.get("follows_count", ""),
            "media_count": bd.get("media_count", ""),
            "biography": clean(bd.get("biography")),
            "website": bd.get("website", ""),
        })
        profiles.append(row)
        for m in ((bd.get("media") or {}).get("data") or []):
            likes = m.get("like_count") or 0
            cmts = m.get("comments_count") or 0
            media_rows.append({
                "competitor": row["competitor"], "ig_username": uname,
                "media_id": m.get("id", ""), "created_time": m.get("timestamp", ""),
                "media_type": m.get("media_type", ""),
                "media_product_type": m.get("media_product_type", ""),
                "permalink": m.get("permalink", ""), "caption": clean(m.get("caption")),
                "like_count": likes, "comments_count": cmts, "engagement": likes + cmts,
                "queried_by_channel": ch["label"],
            })
        log(f"@{uname}: {row['followers_count']} follower | {row['media_count']} bài"
            f" | lấy {len([1 for r in media_rows if r['ig_username'] == uname])} bài gần nhất")

    out_dir = Path(args.out)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d")
    prof_path = write_csv(out_dir / f"competitor_profiles_{stamp}.csv", profiles, COMPET_PROFILE_COLUMNS)
    paths = {"profiles": repo_rel(prof_path)}
    if media_rows:
        media_rows.sort(key=lambda r: (r["ig_username"], r["created_time"] or ""))
        media_path = write_csv(out_dir / f"competitor_media_{stamp}.csv", media_rows, COMPET_MEDIA_COLUMNS)
        paths["media"] = repo_rel(media_path)
    save_manifest(out_dir, f"competitor_manifest_{stamp}.json", {
        "generated_at": now_iso,
        "queried_by": {"channel": ch["label"], "channel_id": ch["id"]},
        "api_version": g.version, "graph_calls": g.calls,
        "mode": "probe" if args.probe else "full",
        "csv": paths,
        "resolved": sum(1 for p in profiles if p["resolved"] == "1"),
        "failed": [{"ig_username": p["ig_username"], "error": p["error"]}
                   for p in profiles if p["resolved"] != "1"],
        "note": "business_discovery chỉ đọc được account IG Business/Creator công khai; "
                "số liệu là số công khai, không có nhân khẩu người theo dõi.",
    })
    log(f"CSV: {paths} | đọc được {sum(1 for p in profiles if p['resolved'] == '1')}/{len(profiles)}")
    return 0


# ---------------------------------------------------------------- CLI


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--api-version", default=DEFAULT_VERSION)
    ap.add_argument("--out", default=str(DEFAULT_OUT), help="thư mục ghi CSV")
    ap.add_argument("--channels", default="", help="lọc kênh theo id/tên, cách nhau dấu phẩy")
    ap.add_argument("--market", default="", help="lọc kênh theo thị trường, vd VN hoặc VN,TW")
    ap.add_argument("--max-pages", type=int, default=20, help="trần phân trang mỗi edge")
    ap.add_argument("--list-channels", action="store_true", help="liệt kê kênh đọc được rồi thoát")
    sub = ap.add_subparsers(dest="cmd")

    c = sub.add_parser("comments", help="comment + reply của bài FB Page và IG Business")
    c.add_argument("--since", default=(datetime.now(timezone.utc) - timedelta(days=30)).strftime("%Y-%m-%d"))
    c.add_argument("--until", default=None, help="YYYY-MM-DD (loại trừ). Mặc định hôm nay+1")
    c.add_argument("--platform", choices=["facebook", "instagram"], default=None)

    sub.add_parser("mentions", help="media mà kênh IG bị @mention/tag")

    h = sub.add_parser("hashtag", help="bài công khai theo hashtag (IG Hashtag Search)")
    h.add_argument("--tags", default="", help="hashtag cách nhau dấu phẩy (không cần dấu #)")
    h.add_argument("--limit", type=int, default=50, help="số bài tối đa mỗi edge mỗi hashtag")
    h.add_argument("--top-only", action="store_true", help="chỉ top_media, bỏ recent_media")

    k = sub.add_parser("compet", help="số công khai của account đối thủ (business_discovery)")
    k.add_argument("--usernames", default="", help="username IG cách nhau dấu phẩy (ghi đè registry)")
    k.add_argument("--media", type=int, default=12, help="số bài gần nhất lấy theo mỗi đối thủ")
    k.add_argument("--probe", action="store_true", help="chỉ kiểm username nào đọc được, không lấy bài")
    return ap


def main() -> int:
    args = build_parser().parse_args()
    g = Graph(load_token(), args.api_version)

    if args.list_channels:
        for c in filter_channels(discover_channels(g), None, args.channels, args.market):
            print(f"{c['platform']:<10} {c['id']:<20} {c.get('market', ''):<4} {c['label']}")
        return 0

    if args.cmd == "comments":
        return pull_comments(g, args)
    if args.cmd == "mentions":
        args.platform = "instagram"
        return pull_mentions(g, args)
    if args.cmd == "hashtag":
        return pull_hashtag(g, args)
    if args.cmd == "compet":
        return pull_competitors(g, args)

    build_parser().print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
