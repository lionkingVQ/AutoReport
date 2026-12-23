#!/usr/bin/env python3
"""Kiểm chứng (agent verify, kênh ig): đọc LẠI like/bình luận/view_count/follower qua Graph business_discovery để so với lần đọc 08:11Z của agent thu thập
(đo độ ổn định của số tại ngày đọc). Mỗi lệnh ghi 1 dòng vào verify/graph_call_log_verify.csv (sổ riêng của agent verify; KHÔNG sửa sổ của agent thu thập).
Token đọc từ config/meta-credentials.json TRONG TIẾN TRÌNH — không in, không ghi. Không children{}, không hashtag search, không retry.
Dùng:  python -X utf8 -I v_graph_reread.py
"""
from __future__ import annotations

import csv
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent


def find_repo(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "CLAUDE.md").exists() and (p / "config").is_dir():
            return p
    raise SystemExit("Không tìm thấy gốc repo.")


REPO = find_repo(HERE)
OUT = HERE.parent
LOG = OUT / "graph_call_log_verify.csv"
MANIFEST = REPO / "products/AA/Raw Data/Social Data/Graph Voice/competitor_manifest_20261103.json"
VER = "v25.0"
TOKEN = json.loads((REPO / "config/meta-credentials.json").read_text(encoding="utf-8")).get("access_token", "").strip()
IG_ID = str(json.loads(MANIFEST.read_text(encoding="utf-8"))["queried_by"]["channel_id"])
STOP = {4, 17, 32, 613}


def call(purpose: str, fields: str):
    q = urllib.parse.urlencode({"fields": fields, "access_token": TOKEN})
    url = f"https://graph.facebook.com/{VER}/{IG_ID}?{q}"
    row = {"utc_time": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "agent": "verify-ig", "purpose": purpose, "fields": fields}
    try:
        with urllib.request.urlopen(url, timeout=90) as r:
            body = json.loads(r.read().decode("utf-8"))
        row.update({"http": 200, "error": ""})
        out = body
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", "replace").replace(TOKEN, "<TOKEN>")
        row.update({"http": exc.code, "error": raw[:300]})
        out = None
    new = not LOG.exists()
    with LOG.open("a", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["utc_time", "agent", "purpose", "fields", "http", "error"])
        if new:
            w.writeheader()
        w.writerow(row)
    return out


def main() -> None:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    res = {"read_utc": stamp}
    a = call("verify: colora_app follower + 10 bài (like/cmt/view_count)", "business_discovery.username(colora_app){followers_count,follows_count,media_count,media.limit(10){id,timestamp,media_product_type,permalink,like_count,comments_count,view_count}}")
    res["colora_app"] = a
    b = call("verify: didiplums follower + 12 bài (like/cmt/view_count)", "business_discovery.username(didiplums){followers_count,follows_count,media_count,media.limit(12){id,timestamp,media_product_type,permalink,like_count,comments_count,view_count}}")
    res["didiplums"] = b
    (OUT / f"graph_reread_{stamp}.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    for k in ("colora_app", "didiplums"):
        bd = (res.get(k) or {}).get("business_discovery") or {}
        print(k, "| followers", bd.get("followers_count"), "| follows", bd.get("follows_count"), "| media_count", bd.get("media_count"))
        for m in (bd.get("media") or {}).get("data", []):
            print("  ", m.get("timestamp"), m.get("media_product_type"), m.get("like_count"), m.get("comments_count"), m.get("view_count"), m.get("permalink"))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
