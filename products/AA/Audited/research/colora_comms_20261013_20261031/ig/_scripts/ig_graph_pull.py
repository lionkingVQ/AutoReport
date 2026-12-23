#!/usr/bin/env python3
"""Kéo hồ sơ + danh sách bài IG của @colora_app và @didiplums qua Graph business_discovery.

Một-lần cho đợt kiểm tra truyền thông Colora 13–31/10/2026 (kênh "ig").
  * Không dùng children{}; không dùng IG hashtag search.
  * Đọc access_token từ config/meta-credentials.json TRONG TIẾN TRÌNH — không in, không ghi.
  * Không tự thử lại khi gặp lỗi hạn mức (#4/#17/#32/#613): dừng nhánh, ghi sổ.
  * Mỗi lệnh Graph ghi 1 dòng vào graph_call_log.csv (đếm hạn mức ≤ 60 của kênh).

Chạy:  python ig_graph_pull.py profile_media        # colora_app + didiplums trang 1
       python ig_graph_pull.py didi_pages           # phân trang didiplums để đối chiếu media_count
"""
from __future__ import annotations

import csv
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent


def find_repo(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "CLAUDE.md").exists() and (p / "config").is_dir():
            return p
    raise SystemExit("Không tìm thấy gốc repo (CLAUDE.md + config/).")


REPO = find_repo(HERE)
IG_DIR = HERE.parent                                   # .../ig
MEDIA_DIR = REPO / "products/AA/scratchpad/colora-comms-20261103/media/ig"
RAW_DIR = MEDIA_DIR / "_raw"
LOG_CSV = IG_DIR / "graph_call_log.csv"
MANIFEST = REPO / "products/AA/Raw Data/Social Data/Graph Voice/competitor_manifest_20261103.json"
VER = "v25.0"
STOP_CODES = {4, 17, 32, 613}

RAW_DIR.mkdir(parents=True, exist_ok=True)

TOKEN = json.loads((REPO / "config/meta-credentials.json").read_text(encoding="utf-8")).get("access_token", "").strip()
if not TOKEN:
    raise SystemExit("config/meta-credentials.json không có access_token.")
# Kênh IG dùng để hỏi business_discovery: lấy từ manifest của lần kéo sáng 03/11 (không gõ cứng).
IG_ID = str(json.loads(MANIFEST.read_text(encoding="utf-8"))["queried_by"]["channel_id"])


class StopBranch(Exception):
    pass


def redact(s: str) -> str:
    return s.replace(TOKEN, "<TOKEN>") if TOKEN else s


def next_seq() -> int:
    if not LOG_CSV.exists():
        return 1
    with LOG_CSV.open(encoding="utf-8-sig", newline="") as fh:
        return sum(1 for _ in csv.DictReader(fh)) + 1


def log_call(row: dict) -> None:
    new = not LOG_CSV.exists()
    with LOG_CSV.open("a", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["seq", "utc_time", "agent_script", "purpose", "node", "fields", "http", "error_code", "error_message", "rows_returned"])
        if new:
            w.writeheader()
        w.writerow(row)


def graph(purpose: str, node: str, **params):
    """1 lệnh Graph, KHÔNG retry. Ghi sổ cả khi lỗi."""
    q = {k: v for k, v in params.items() if v is not None}
    q["access_token"] = TOKEN
    url = f"https://graph.facebook.com/{VER}/{node}?" + urllib.parse.urlencode(q)
    seq = next_seq()
    base = {
        "seq": seq,
        "utc_time": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "agent_script": "ig_graph_pull.py",
        "purpose": purpose,
        "node": node,
        "fields": params.get("fields", ""),
    }
    try:
        with urllib.request.urlopen(url, timeout=90) as resp:
            body = json.loads(resp.read().decode("utf-8"))
        log_call({**base, "http": 200, "error_code": "", "error_message": "", "rows_returned": ""})
        return body
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", "replace")
        try:
            err = json.loads(raw)["error"]
            code, msg = err.get("code"), redact(str(err.get("message")))
        except Exception:
            code, msg = "", redact(raw[:300])
        log_call({**base, "http": exc.code, "error_code": code, "error_message": msg, "rows_returned": ""})
        if code in STOP_CODES:
            raise StopBranch(f"({code}) {msg}")
        raise RuntimeError(f"HTTP {exc.code} code={code}: {msg}")
    except Exception as exc:  # mạng
        log_call({**base, "http": "", "error_code": "", "error_message": redact(str(exc))[:300], "rows_returned": ""})
        raise


PROFILE_FIELDS = "username,name,biography,website,followers_count,follows_count,media_count"
MEDIA_FULL = "id,timestamp,media_type,media_product_type,permalink,caption,like_count,comments_count,media_url,thumbnail_url"
MEDIA_LIGHT = "id,timestamp,media_type,media_product_type,permalink,like_count,comments_count"


def bd_first(username: str, limit: int, media_fields: str, purpose: str):
    f = f"business_discovery.username({username}){{{PROFILE_FIELDS},media.limit({limit}){{{media_fields}}}}}"
    return graph(purpose, IG_ID, fields=f)


def bd_after(username: str, after: str, limit: int, media_fields: str, purpose: str):
    f = f"business_discovery.username({username}){{media.limit({limit}).after({after}){{{media_fields}}}}}"
    return graph(purpose, IG_ID, fields=f)


def save_raw(name: str, payload: dict) -> Path:
    p = RAW_DIR / name
    p.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return p


def cmd_profile_media() -> None:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    # 1) @colora_app — toàn bộ bài (media_count đã biết = 5)
    try:
        r1 = bd_first("colora_app", 25, MEDIA_FULL, "colora_app: hồ sơ + bài kèm media_url/thumbnail_url")
        save_raw(f"bd_colora_app_{stamp}.json", r1)
        bd = r1.get("business_discovery", {})
        print("colora_app:", {k: bd.get(k) for k in ("followers_count", "follows_count", "media_count", "website")},
              "bài trả về:", len((bd.get("media") or {}).get("data", [])))
    except StopBranch as exc:
        print("DỪNG nhánh colora_app:", exc)
        return
    # 2) @didiplums — trang 1 (50 bài, đủ phủ cửa sổ + 12 bài nền)
    try:
        r2 = bd_first("didiplums", 50, MEDIA_FULL, "didiplums: hồ sơ + 50 bài kèm media_url/thumbnail_url")
        save_raw(f"bd_didiplums_p1_{stamp}.json", r2)
        bd2 = r2.get("business_discovery", {})
        med = bd2.get("media") or {}
        print("didiplums:", {k: bd2.get(k) for k in ("followers_count", "follows_count", "media_count", "website")},
              "bài trả về:", len(med.get("data", [])),
              "cursor_after:", bool(((med.get("paging") or {}).get("cursors") or {}).get("after")))
    except StopBranch as exc:
        print("DỪNG nhánh didiplums:", exc)


def cmd_didi_pages(max_calls: int = 6) -> None:
    """Phân trang tiếp từ trang 1 đã lưu để đếm đủ bài so với media_count."""
    pages = sorted(RAW_DIR.glob("bd_didiplums_p*.json"))
    if not pages:
        raise SystemExit("Chưa có trang 1 của didiplums.")
    last = json.loads(pages[-1].read_text(encoding="utf-8"))
    med = (last.get("business_discovery") or {}).get("media") or {}
    after = ((med.get("paging") or {}).get("cursors") or {}).get("after")
    n = len(pages)
    done = 0
    while after and done < max_calls:
        try:
            r = bd_after("didiplums", after, 50, MEDIA_LIGHT, f"didiplums: phân trang {n+1} (đối chiếu media_count)")
        except StopBranch as exc:
            print("DỪNG phân trang:", exc)
            return
        n += 1
        done += 1
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        save_raw(f"bd_didiplums_p{n}_{stamp}.json", r)
        med = (r.get("business_discovery") or {}).get("media") or {}
        got = len(med.get("data", []))
        after = ((med.get("paging") or {}).get("cursors") or {}).get("after")
        print(f"trang {n}: {got} bài; còn trang sau: {bool(after)}")
        time.sleep(1.0)


VIEW_FIELDS = "id,timestamp,media_type,media_product_type,permalink,like_count,comments_count,view_count"


def cmd_views() -> None:
    """Đọc lại like/comment + view_count (lượt xem reel) cho bài gần nhất của 2 tài khoản. 2 lệnh Graph."""
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    for user, n in (("colora_app", 10), ("didiplums", 50)):
        try:
            f = f"business_discovery.username({user}){{followers_count,media_count,media.limit({n}){{{VIEW_FIELDS}}}}}"
            r = graph(f"{user}: đọc lại like/comment + view_count ({n} bài gần nhất)", IG_ID, fields=f)
            save_raw(f"bd_views_{user}_{stamp}.json", r)
            bd = r.get("business_discovery", {})
            print(user, "followers", bd.get("followers_count"), "media_count", bd.get("media_count"), "bài:", len((bd.get("media") or {}).get("data", [])))
        except StopBranch as exc:
            print("DỪNG", user, exc)
            return
        except Exception as exc:
            print("LỖI", user, exc)


def cmd_probe_view_count() -> None:
    """1 lệnh thử trường view_count/plays của media đối thủ (kiểm xem Graph business_discovery có trả lượt xem reel không)."""
    f = "business_discovery.username(colora_app){media.limit(1){id,view_count}}"
    try:
        r = graph("colora_app: thử trường view_count của media (kiểm lượt xem reel)", IG_ID, fields=f)
        print("OK:", json.dumps(r, ensure_ascii=False)[:400])
    except StopBranch as exc:
        print("DỪNG:", exc)
    except Exception as exc:
        print("LỖI NGUYÊN VĂN:", exc)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "profile_media":
        cmd_profile_media()
    elif cmd == "didi_pages":
        cmd_didi_pages()
    elif cmd == "probe_view_count":
        cmd_probe_view_count()
    elif cmd == "views":
        cmd_views()
    else:
        print(__doc__)
