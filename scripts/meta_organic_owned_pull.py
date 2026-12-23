#!/usr/bin/env python3
"""Pull organic post-level data (with daily reach) for a product's owned social channels.

Covers Facebook Pages (organic unique reach) and Instagram business accounts (reach),
plus public-only fallback (business_discovery) for IG accounts NOT owned by our business.
Owned channels khai trong config/social-read-registry.json (field `product`), KHÔNG hardcode ở đây.

Stdlib-only. Reads credentials from config/meta-credentials.json. Never prints tokens.

Example:
  python scripts/meta_organic_owned_pull.py --product MA --since 2026-07-21 --until 2026-08-21
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from product import add_product_args, focus, raw_dir  # noqa: E402

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# Đường dẫn đi qua bộ giải phạm vi sản phẩm (scripts/product.py): "Raw Data/Social Data"
# gõ cứng ở gốc repo nghĩa là sản phẩm khác không có kênh owned sẽ đọc nhầm nhà của Mazii,
# và dữ liệu Mazii nằm ngoài products/MA/ (vi phạm luật KHÔNG MƯỢN của repo đa sản phẩm).
PROJECT = focus()

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config" / "meta-credentials.json"
REGISTRY = ROOT / "config" / "social-read-registry.json"
OUT_DIR = raw_dir("Social Data", code=PROJECT)
BASE = "https://graph.facebook.com"
VERSION = "v21.0"
INSIGHT_FALLBACK = ("v20.0", "v19.0", "v18.0")
TZ = dt.timezone(dt.timedelta(hours=7))  # Asia/Ho_Chi_Minh
TRANSIENT = {429, 500, 502, 503, 504}


def load_channels(project: str) -> tuple[list, list, list]:
    """Đọc kênh owned của sản phẩm từ config/social-read-registry.json.

    Script này (khác meta_organic_harvest.py / meta_organic_voice.py) không có bước
    discover-từ-token, nên cần biết TRƯỚC danh sách kênh — registry là nguồn khai
    duy nhất, không hardcode theo sản phẩm trong script (luật KHÔNG MƯỢN đa sản phẩm).
    """
    data = json.loads(REGISTRY.read_text(encoding="utf-8-sig"))
    rows = [c for c in data.get("channels", []) if c.get("product") == project]
    fb = [(c["key"], c["label"], c["id"]) for c in rows if c.get("platform") == "facebook" and c.get("owned", True)]
    ig_owned = [(c["key"], c["label"], c["id"]) for c in rows if c.get("platform") == "instagram" and c.get("owned", True)]
    ig_public = [(c["key"], c["label"], c["id"], c["querier_id"], c["username"])
                 for c in rows if c.get("platform") == "instagram" and not c.get("owned", True)]
    if not fb and not ig_owned:
        raise SystemExit(f"config/social-read-registry.json không có kênh owned nào khai cho product={project!r}.")
    return fb, ig_owned, ig_public


FB_CHANNELS, IG_OWNED, IG_PUBLIC = load_channels(PROJECT)


class ApiError(RuntimeError):
    pass


def load_token() -> str:
    data = json.loads(CONFIG.read_text(encoding="utf-8-sig"))
    tok = data.get("access_token")
    if not tok:
        raise SystemExit("Missing access_token in config/meta-credentials.json")
    return tok


def api_get(path: str, params: dict[str, Any], version: str = VERSION, tries: int = 5) -> dict:
    p = dict(params)
    url = f"{BASE}/{version}/{path}?" + urllib.parse.urlencode(p)
    last = None
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=90) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")
            last = f"HTTP {e.code}: {body[:400]}"
            if e.code in TRANSIENT:
                time.sleep(min(30, 2 ** attempt))
                continue
            raise ApiError(last)
        except (urllib.error.URLError, TimeoutError) as e:
            last = str(e)
            time.sleep(min(30, 2 ** attempt))
    raise ApiError(last or "unknown error")


def paginate(path: str, params: dict[str, Any], token: str, cap: int = 5000) -> list[dict]:
    out: list[dict] = []
    p = dict(params)
    p["access_token"] = token
    p.setdefault("limit", 100)
    url = f"{BASE}/{VERSION}/{path}?" + urllib.parse.urlencode(p)
    while url and len(out) < cap:
        for attempt in range(5):
            try:
                with urllib.request.urlopen(url, timeout=90) as r:
                    data = json.loads(r.read().decode("utf-8"))
                break
            except urllib.error.HTTPError as e:
                body = e.read().decode("utf-8", "replace")
                if e.code in TRANSIENT and attempt < 4:
                    time.sleep(min(30, 2 ** attempt))
                    continue
                raise ApiError(f"HTTP {e.code}: {body[:400]}")
            except (urllib.error.URLError, TimeoutError):
                if attempt < 4:
                    time.sleep(min(30, 2 ** attempt))
                    continue
                raise
        out.extend(data.get("data", []))
        url = (data.get("paging") or {}).get("next")
    return out


def page_token_map(user_token: str) -> dict[str, str]:
    data = api_get("me/accounts", {"fields": "id,access_token,instagram_business_account", "limit": 200, "access_token": user_token})
    m: dict[str, str] = {}
    ig_to_page: dict[str, str] = {}
    for pg in data.get("data", []):
        m[pg["id"]] = pg.get("access_token", user_token)
        iba = pg.get("instagram_business_account") or {}
        if iba.get("id"):
            ig_to_page[iba["id"]] = pg["id"]
    m["_ig_to_page"] = ig_to_page  # type: ignore
    return m


def to_local_date(ts: str) -> dt.date | None:
    # ts like 2026-08-01T09:30:00+0000
    try:
        s = ts.replace("+0000", "+00:00")
        d = dt.datetime.fromisoformat(s)
        if d.tzinfo is None:
            d = d.replace(tzinfo=dt.timezone.utc)
        return d.astimezone(TZ).date()
    except Exception:
        return None


def trim(s: str | None) -> str:
    if not s:
        return ""
    return " ".join(s.split())[:200]


def fb_post_reach(post_id: str, token: str, cov: dict) -> tuple[str, str]:
    """Return (organic_unique_reach, total_unique_reach) as strings ('' on failure)."""
    metrics = "post_impressions_organic_unique,post_impressions_unique"
    for ver in (VERSION,) + INSIGHT_FALLBACK:
        try:
            d = api_get(f"{post_id}/insights", {"metric": metrics, "access_token": token}, version=ver)
            vals = {}
            for item in d.get("data", []):
                v = item.get("values") or [{}]
                vals[item.get("name")] = v[0].get("value")
            org = vals.get("post_impressions_organic_unique")
            tot = vals.get("post_impressions_unique")
            cov["reach_pulled_ok"] += 1
            return ("" if org is None else str(org), "" if tot is None else str(tot))
        except ApiError as e:
            last = str(e)
            continue
    cov["reach_errors"] += 1
    cov.setdefault("reach_error_samples", [])
    if len(cov["reach_error_samples"]) < 3:
        cov["reach_error_samples"].append(f"{post_id}: {last}")
    return ("", "")


def ig_media_reach(media_id: str, token: str, cov: dict) -> str:
    for ver in (VERSION,) + INSIGHT_FALLBACK:
        try:
            d = api_get(f"{media_id}/insights", {"metric": "reach", "access_token": token}, version=ver)
            for item in d.get("data", []):
                if item.get("name") == "reach":
                    v = item.get("values") or [{}]
                    cov["reach_pulled_ok"] += 1
                    return str(v[0].get("value", ""))
            cov["reach_pulled_ok"] += 1
            return ""
        except ApiError as e:
            last = str(e)
            continue
    cov["reach_errors"] += 1
    cov.setdefault("reach_error_samples", [])
    if len(cov["reach_error_samples"]) < 3:
        cov["reach_error_samples"].append(f"{media_id}: {last}")
    return ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", default="2026-07-21")
    ap.add_argument("--until", default="2026-08-21")
    add_product_args(ap)
    args = ap.parse_args()

    d_since = dt.date.fromisoformat(args.since)
    d_until = dt.date.fromisoformat(args.until)
    # API window padded by 2 days each side to catch tz edges; filter precisely by local date.
    since_unix = int(dt.datetime.combine(d_since - dt.timedelta(days=2), dt.time(), TZ).timestamp())
    until_unix = int(dt.datetime.combine(d_until + dt.timedelta(days=2), dt.time(), TZ).timestamp())

    token = load_token()
    pmap = page_token_map(token)
    ig_to_page = pmap.pop("_ig_to_page")  # type: ignore

    all_dates = [d_since + dt.timedelta(days=i) for i in range((d_until - d_since).days + 1)]
    post_rows: list[dict] = []
    daily: dict[tuple[str, str], dict] = {}
    coverage: dict[str, Any] = {"run": {"since": args.since, "until": args.until, "version": VERSION}, "channels": {}}

    def init_daily(key, name):
        for d in all_dates:
            daily[(d.isoformat(), key)] = {"date": d.isoformat(), "channel_key": key, "channel_name": name, "post_count": 0, "reach_sum": 0, "reach_available": True}

    # ---- FB pages ----
    for key, name, page_id in FB_CHANNELS:
        init_daily(key, name)
        cov = {"posts_found": 0, "posts_in_range": 0, "reach_pulled_ok": 0, "reach_errors": 0, "reach_available": True, "total_reach_sum": 0}
        tok = pmap.get(page_id, token)
        posts = []
        for edge in ("published_posts", "posts", "feed"):
            try:
                posts = paginate(f"{page_id}/{edge}", {
                    "fields": "id,created_time,permalink_url,message,status_type,shares,comments.summary(true).limit(0),reactions.summary(true).limit(0)",
                    "since": since_unix, "until": until_unix}, tok)
                break
            except ApiError as e:
                cov.setdefault("list_error", str(e))
                continue
        cov["posts_found"] = len(posts)
        for po in posts:
            d = to_local_date(po.get("created_time", ""))
            if d is None or d < d_since or d > d_until:
                continue
            cov["posts_in_range"] += 1
            org, tot = fb_post_reach(po["id"], tok, cov)
            reactions = ((po.get("reactions") or {}).get("summary") or {}).get("total_count", "")
            comments = ((po.get("comments") or {}).get("summary") or {}).get("total_count", "")
            shares = (po.get("shares") or {}).get("count", "")
            post_rows.append({
                "channel_key": key, "channel_name": name, "platform": "FB", "date": d.isoformat(),
                "post_id": po["id"], "permalink": po.get("permalink_url", ""),
                "media_type_or_status": po.get("status_type", ""),
                "reach": org, "reach_total_unique": tot,
                "likes_or_reactions": reactions, "comments": comments, "shares": shares,
                "caption_or_message": trim(po.get("message")), "reach_available": True})
            cell = daily[(d.isoformat(), key)]
            cell["post_count"] += 1
            if org != "":
                cell["reach_sum"] += int(org)
                cov["total_reach_sum"] += int(org)
        coverage["channels"][key] = cov
        print(f"[FB] {name}: found={cov['posts_found']} in_range={cov['posts_in_range']} reach_ok={cov['reach_pulled_ok']} reach_err={cov['reach_errors']} total_reach={cov['total_reach_sum']:,}")

    # ---- IG owned ----
    for key, name, ig_id in IG_OWNED:
        init_daily(key, name)
        cov = {"posts_found": 0, "posts_in_range": 0, "reach_pulled_ok": 0, "reach_errors": 0, "reach_available": True, "total_reach_sum": 0}
        page_id = ig_to_page.get(ig_id)
        tok = pmap.get(page_id, token) if page_id else token
        try:
            media = paginate(f"{ig_id}/media", {"fields": "id,timestamp,permalink,media_type,caption,like_count,comments_count"}, tok)
        except ApiError as e:
            cov["list_error"] = str(e)
            media = []
        cov["posts_found"] = len(media)
        for me in media:
            d = to_local_date(me.get("timestamp", ""))
            if d is None or d < d_since or d > d_until:
                continue
            cov["posts_in_range"] += 1
            reach = ig_media_reach(me["id"], tok, cov)
            post_rows.append({
                "channel_key": key, "channel_name": name, "platform": "IG", "date": d.isoformat(),
                "post_id": me["id"], "permalink": me.get("permalink", ""),
                "media_type_or_status": me.get("media_type", ""),
                "reach": reach, "reach_total_unique": "",
                "likes_or_reactions": me.get("like_count", ""), "comments": me.get("comments_count", ""), "shares": "",
                "caption_or_message": trim(me.get("caption")), "reach_available": True})
            cell = daily[(d.isoformat(), key)]
            cell["post_count"] += 1
            if reach not in ("", None):
                cell["reach_sum"] += int(reach)
                cov["total_reach_sum"] += int(reach)
        coverage["channels"][key] = cov
        print(f"[IG] {name}: found={cov['posts_found']} in_range={cov['posts_in_range']} reach_ok={cov['reach_pulled_ok']} reach_err={cov['reach_errors']} total_reach={cov['total_reach_sum']:,}")

    # ---- IG public (business_discovery, no reach) ----
    for key, name, ig_id, querier, username in IG_PUBLIC:
        init_daily(key, name)
        for d in all_dates:
            daily[(d.isoformat(), key)]["reach_available"] = False
            daily[(d.isoformat(), key)]["reach_sum"] = ""
        cov = {"posts_found": 0, "posts_in_range": 0, "reach_pulled_ok": 0, "reach_errors": 0, "reach_available": False, "total_reach_sum": ""}
        media: list[dict] = []
        after = None
        try:
            while True:
                bd_media = "media.limit(100)"
                if after:
                    bd_media = f"media.after({after}).limit(100)"
                field = f"business_discovery.username({username}){{{bd_media}{{id,timestamp,permalink,media_type,caption,like_count,comments_count}}}}"
                d = api_get(querier, {"fields": field, "access_token": token})
                bd = d.get("business_discovery", {})
                mm = bd.get("media", {})
                media.extend(mm.get("data", []))
                after = (((mm.get("paging") or {}).get("cursors") or {}).get("after"))
                if not after or len(media) > 2000:
                    break
        except ApiError as e:
            cov["list_error"] = str(e)
        cov["posts_found"] = len(media)
        for me in media:
            dd = to_local_date(me.get("timestamp", ""))
            if dd is None or dd < d_since or dd > d_until:
                continue
            cov["posts_in_range"] += 1
            post_rows.append({
                "channel_key": key, "channel_name": name, "platform": "IG", "date": dd.isoformat(),
                "post_id": me.get("id", ""), "permalink": me.get("permalink", ""),
                "media_type_or_status": me.get("media_type", ""),
                "reach": "", "reach_total_unique": "",
                "likes_or_reactions": me.get("like_count", ""), "comments": me.get("comments_count", ""), "shares": "",
                "caption_or_message": trim(me.get("caption")), "reach_available": False})
            daily[(dd.isoformat(), key)]["post_count"] += 1
        coverage["channels"][key] = cov
        print(f"[IG-public] {name}: found={cov['posts_found']} in_range={cov['posts_in_range']} reach=N/A (not owned)")

    # ---- write ----
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    posts_fp = OUT_DIR / f"mazii_owned_posts_reach_{args.since}_{args.until}.csv"
    daily_fp = OUT_DIR / f"mazii_owned_daily_reach_{args.since}_{args.until}.csv"
    cov_fp = OUT_DIR / "mazii_owned_reach_coverage.json"

    pcols = ["channel_key", "channel_name", "platform", "date", "post_id", "permalink",
             "media_type_or_status", "reach", "reach_total_unique", "likes_or_reactions",
             "comments", "shares", "caption_or_message", "reach_available"]
    with posts_fp.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=pcols)
        w.writeheader()
        post_rows.sort(key=lambda r: (r["channel_key"], r["date"]))
        w.writerows(post_rows)

    dcols = ["date", "channel_key", "channel_name", "post_count", "reach_sum", "reach_available"]
    with daily_fp.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=dcols)
        w.writeheader()
        for kk in sorted(daily.keys(), key=lambda x: (x[1], x[0])):
            w.writerow(daily[kk])

    cov_fp.write_text(json.dumps(coverage, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"\nWROTE:\n  {posts_fp.relative_to(ROOT)}  ({len(post_rows)} rows)")
    print(f"  {daily_fp.relative_to(ROOT)}  ({len(daily)} rows)")
    print(f"  {cov_fp.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
