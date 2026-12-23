#!/usr/bin/env python3
"""Social Scheduler — Multi-platform, multi-account (IG, FB, TikTok stub, YT stub)."""
import json
import re
import sqlite3
import sys
import threading
import time
import uuid
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent.parent

# Tìm config file: thử repo/config trước, fallback sang HOME
_cfg_candidates = [
    REPO / "config" / "meta-credentials.json",
    Path.home() / ".eup" / "meta-credentials.json",
]
CONFIG_FILE = next((p for p in _cfg_candidates if p.exists()), _cfg_candidates[0])
DB_FILE = ROOT / "scheduler.db"
STATIC = ROOT / "static"
PORT = 8789
BASE_META = "https://graph.facebook.com/v21.0"

PLATFORM_LABELS = {
    "instagram": "Instagram",
    "facebook":  "Facebook",
    "tiktok":    "TikTok",
    "youtube":   "YouTube",
}

# ── Database ───────────────────────────────────────────────────────────────────

def get_db() -> sqlite3.Connection:
    conn = sqlite3.connect(str(DB_FILE))
    conn.row_factory = sqlite3.Row
    return conn

def setup_db():
    with get_db() as db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS accounts (
            id          TEXT PRIMARY KEY,
            platform    TEXT NOT NULL,
            name        TEXT NOT NULL,
            username    TEXT,
            page_id     TEXT NOT NULL,
            token       TEXT NOT NULL,
            avatar_url  TEXT,
            extra       TEXT DEFAULT '{}',
            created_at  TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS posts (
            id              TEXT PRIMARY KEY,
            account_ids     TEXT NOT NULL,
            media_type      TEXT NOT NULL,
            media_url       TEXT,
            cover_url       TEXT,
            caption         TEXT,
            scheduled_time  TEXT NOT NULL,
            status          TEXT NOT NULL DEFAULT 'scheduled',
            results         TEXT DEFAULT '{}',
            created_at      TEXT NOT NULL,
            posted_at       TEXT
        );
        """)

# ── Helpers ────────────────────────────────────────────────────────────────────

def load_meta_token() -> str:
    with open(CONFIG_FILE) as f:
        return json.load(f)["access_token"]

def convert_gdrive_url(url: str) -> str:
    m = re.search(r"drive\.google\.com/file/d/([^/?]+)", url)
    if m:
        return f"https://drive.google.com/uc?export=download&id={m.group(1)}&confirm=t"
    return url

def upload_to_host(file_data: bytes, filename: str, mime_type: str) -> str:
    """Upload to anonymous hosts using requests library. Try multiple hosts."""
    import requests as _req
    safe_name = re.sub(r"[^\w.\-]", "_", filename) or "upload"

    hosts = [
        # litterbox — temp 1h, different server from catbox, no auth quirks
        ("litterbox", "https://litterbox.catbox.moe/resources/internals/api.php",
         {"reqtype": "fileupload", "time": "1h"}, "fileToUpload"),
        # catbox — permanent
        ("catbox", "https://catbox.moe/user/api.php",
         {"reqtype": "fileupload"}, "fileToUpload"),
        # 0x0.st — fallback
        ("0x0.st", "https://0x0.st", {}, "file"),
    ]

    errors = []
    for name, endpoint, data_fields, file_field in hosts:
        try:
            timeout = 15 if name == "0x0.st" else 40
            files = {file_field: (safe_name, file_data, mime_type)}
            r = _req.post(endpoint, files=files, data=data_fields,
                          headers={"User-Agent": "Mozilla/5.0 SocialScheduler/1.0"},
                          timeout=timeout)
            text = r.text.strip()
            if text.startswith("https://"):
                return text
            errors.append(f"{name}: HTTP {r.status_code} — {text[:100]}")
        except Exception as exc:
            errors.append(f"{name}: {exc}")

    raise RuntimeError(" | ".join(errors))


def api_post(url: str, payload: dict) -> dict:
    req = Request(url, data=json.dumps(payload).encode(),
                  headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urlopen(req, timeout=30) as r:
            return json.loads(r.read())
    except HTTPError as e:
        return json.loads(e.read())

def api_get(url: str) -> dict:
    try:
        with urlopen(url, timeout=15) as r:
            return json.loads(r.read())
    except HTTPError as e:
        return json.loads(e.read())

def rows_to_list(rows) -> list:
    return [dict(r) for r in rows]

# ── Account management ─────────────────────────────────────────────────────────

def get_accounts(platform=None) -> list:
    with get_db() as db:
        if platform:
            rows = db.execute("SELECT * FROM accounts WHERE platform=? ORDER BY platform,name", (platform,)).fetchall()
        else:
            rows = db.execute("SELECT * FROM accounts ORDER BY platform,name").fetchall()
    return rows_to_list(rows)

def save_account(platform: str, name: str, username: str, page_id: str, token: str, avatar_url: str = "", extra: dict = None) -> dict:
    acc_id = str(uuid.uuid4())[:12]
    with get_db() as db:
        db.execute(
            "INSERT OR REPLACE INTO accounts (id,platform,name,username,page_id,token,avatar_url,extra,created_at) VALUES (?,?,?,?,?,?,?,?,?)",
            (acc_id, platform, name, username, page_id, token, avatar_url, json.dumps(extra or {}), datetime.now().isoformat())
        )
    return {"id": acc_id, "platform": platform, "name": name, "username": username, "page_id": page_id}

def delete_account(acc_id: str):
    with get_db() as db:
        db.execute("DELETE FROM accounts WHERE id=?", (acc_id,))

def import_meta_accounts() -> list:
    """Auto-discover all FB Pages + IG Business accounts from System User token."""
    token = load_meta_token()
    result = api_get(f"{BASE_META}/me/accounts?fields=name,username,picture,instagram_business_account,access_token&limit=50&access_token={token}")
    if "error" in result:
        return []

    added = []
    with get_db() as db:
        existing_page_ids = {r[0] for r in db.execute("SELECT page_id FROM accounts").fetchall()}

    for page in result.get("data", []):
        page_id = page["id"]
        page_name = page.get("name", "")
        page_token = page.get("access_token", token)  # prefer page token
        avatar = page.get("picture", {}).get("data", {}).get("url", "")

        # Facebook Page
        if page_id not in existing_page_ids:
            acc = save_account("facebook", page_name, page.get("username", ""), page_id, page_token, avatar)
            added.append(acc)
            existing_page_ids.add(page_id)

        # Instagram Business Account linked to this page
        ig = page.get("instagram_business_account")
        if ig:
            ig_id = ig["id"]
            if ig_id not in existing_page_ids:
                ig_info = api_get(f"{BASE_META}/{ig_id}?fields=name,username,profile_picture_url&access_token={token}")
                ig_name = ig_info.get("name", page_name)
                ig_username = ig_info.get("username", "")
                ig_avatar = ig_info.get("profile_picture_url", "")
                acc = save_account("instagram", ig_name, ig_username, ig_id, token, ig_avatar)
                added.append(acc)
                existing_page_ids.add(ig_id)

    return added

# ── Publishers ─────────────────────────────────────────────────────────────────

def ig_create_photo_container(ig_id, image_url, caption, token):
    r = api_post(f"{BASE_META}/{ig_id}/media", {"image_url": image_url, "caption": caption, "access_token": token})
    if "error" in r:
        return {"ok": False, "error": r["error"]["message"]}
    return {"ok": True, "container_id": r["id"]}

def ig_create_reel_container(ig_id, video_url, caption, cover_url, token):
    payload = {"media_type": "REELS", "video_url": video_url, "caption": caption, "access_token": token}
    if cover_url:
        payload["cover_url"] = cover_url
    r = api_post(f"{BASE_META}/{ig_id}/media", payload)
    if "error" in r:
        return {"ok": False, "error": r["error"]["message"]}
    return {"ok": True, "container_id": r["id"]}

def ig_poll_status(container_id, token):
    r = api_get(f"{BASE_META}/{container_id}?fields=status_code&access_token={token}")
    return r.get("status_code", "ERROR")

def ig_publish_container(ig_id, container_id, token):
    r = api_post(f"{BASE_META}/{ig_id}/media_publish", {"creation_id": container_id, "access_token": token})
    if "error" in r:
        return {"ok": False, "error": r["error"]["message"]}
    return {"ok": True, "post_id": r.get("id", "")}

def fb_publish_photo(page_id, image_url, caption, token):
    r = api_post(f"{BASE_META}/{page_id}/photos", {"url": image_url, "caption": caption, "access_token": token})
    if "error" in r:
        return {"ok": False, "error": r["error"]["message"]}
    return {"ok": True, "post_id": r.get("id", r.get("post_id", ""))}

def fb_publish_text(page_id, message, token):
    r = api_post(f"{BASE_META}/{page_id}/feed", {"message": message, "access_token": token})
    if "error" in r:
        return {"ok": False, "error": r["error"]["message"]}
    return {"ok": True, "post_id": r.get("id", "")}

def publish_to_account(acc: dict, post: dict, token_override: str = None) -> dict:
    platform = acc["platform"]
    token = token_override or acc["token"]
    page_id = acc["page_id"]
    media_type = post.get("media_type", "photo")
    media_url = post.get("media_url", "")
    caption = post.get("caption", "")
    cover_url = post.get("cover_url", "")

    if platform == "instagram":
        if media_type == "reel":
            r = ig_create_reel_container(page_id, media_url, caption, cover_url, token)
            if not r["ok"]:
                return r
            for _ in range(60):
                time.sleep(5)
                status = ig_poll_status(r["container_id"], token)
                if status == "FINISHED":
                    return ig_publish_container(page_id, r["container_id"], token)
                if status in ("ERROR", "EXPIRED"):
                    return {"ok": False, "error": f"Video processing: {status}"}
            return {"ok": False, "error": "Timeout: video processing >5 min"}
        else:
            r = ig_create_photo_container(page_id, media_url, caption, token)
            if not r["ok"]:
                return r
            return ig_publish_container(page_id, r["container_id"], token)

    elif platform == "facebook":
        if media_url:
            return fb_publish_photo(page_id, media_url, caption, token)
        else:
            return fb_publish_text(page_id, caption, token)

    elif platform == "tiktok":
        return {"ok": False, "error": "TikTok: cần setup TikTok Content API token (chưa hỗ trợ auto-import)"}

    elif platform == "youtube":
        return {"ok": False, "error": "YouTube: cần setup Google OAuth (chưa hỗ trợ)"}

    return {"ok": False, "error": f"Unknown platform: {platform}"}

# ── Posts ──────────────────────────────────────────────────────────────────────

def get_posts() -> list:
    with get_db() as db:
        rows = db.execute("SELECT * FROM posts ORDER BY scheduled_time DESC").fetchall()
    return rows_to_list(rows)

def add_post(data: dict) -> dict:
    post_id = str(uuid.uuid4())[:8]
    media_url = convert_gdrive_url(data.get("media_url", "").strip())
    post = {
        "id": post_id,
        "account_ids": json.dumps(data.get("account_ids", [])),
        "media_type": data.get("media_type", "photo"),
        "media_url": media_url,
        "cover_url": convert_gdrive_url(data.get("cover_url", "").strip()),
        "caption": data.get("caption", "").strip(),
        "scheduled_time": data.get("scheduled_time", ""),
        "status": "scheduled",
        "results": "{}",
        "created_at": datetime.now().isoformat(),
        "posted_at": None,
    }
    with get_db() as db:
        db.execute(
            "INSERT INTO posts (id,account_ids,media_type,media_url,cover_url,caption,scheduled_time,status,results,created_at) VALUES (?,?,?,?,?,?,?,?,?,?)",
            (post["id"], post["account_ids"], post["media_type"], post["media_url"], post["cover_url"],
             post["caption"], post["scheduled_time"], post["status"], post["results"], post["created_at"])
        )
    return post

def update_post_status(post_id: str, status: str, results: dict, posted_at: str = None):
    with get_db() as db:
        db.execute("UPDATE posts SET status=?, results=?, posted_at=? WHERE id=?",
                   (status, json.dumps(results), posted_at, post_id))

def delete_post(post_id: str):
    with get_db() as db:
        db.execute("DELETE FROM posts WHERE id=?", (post_id,))

def serialize_post(post: dict) -> dict:
    post = dict(post)
    if isinstance(post.get("account_ids"), str):
        post["account_ids"] = json.loads(post["account_ids"])
    if isinstance(post.get("results"), str):
        post["results"] = json.loads(post["results"])
    return post

# ── Scheduler ─────────────────────────────────────────────────────────────────

def scheduler_loop():
    while True:
        try:
            posts = get_posts()
            now = datetime.now().strftime("%Y-%m-%dT%H:%M")
            with get_db() as db:
                accs = {r["id"]: dict(r) for r in db.execute("SELECT * FROM accounts").fetchall()}

            for raw_post in posts:
                post = serialize_post(raw_post)
                if post["status"] != "scheduled":
                    continue
                if post["scheduled_time"][:16] > now:
                    continue

                account_ids = post["account_ids"]
                results = {}
                all_ok = True

                for acc_id in account_ids:
                    acc = accs.get(acc_id)
                    if not acc:
                        results[acc_id] = {"ok": False, "error": "Account not found"}
                        all_ok = False
                        continue
                    result = publish_to_account(acc, post)
                    results[acc_id] = result
                    if not result["ok"]:
                        all_ok = False

                final_status = "posted" if all_ok else ("partial" if any(r.get("ok") for r in results.values()) else "failed")
                update_post_status(post["id"], final_status, results, datetime.now().isoformat() if all_ok else None)

        except Exception:
            pass
        time.sleep(30)

# ── HTTP Handler ───────────────────────────────────────────────────────────────

class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args): pass

    def send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", len(body))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def send_html(self, path: Path):
        body = path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", len(body))
        self.end_headers()
        self.wfile.write(body)

    def read_body(self) -> dict:
        length = int(self.headers.get("Content-Length", 0))
        return json.loads(self.rfile.read(length)) if length else {}

    def do_GET(self):
        path = urlparse(self.path).path

        if path in ("/", "/index.html"):
            self.send_html(STATIC / "index.html")
        elif path == "/api/accounts":
            self.send_json(get_accounts())
        elif path == "/api/posts":
            self.send_json([serialize_post(p) for p in get_posts()])
        else:
            self.send_response(404); self.end_headers()

    def handle_upload(self):
        content_length = int(self.headers.get("Content-Length", 0))
        if not content_length:
            self.send_json({"error": "Không có file"}, 400); return
        if content_length > 500 * 1024 * 1024:
            self.send_json({"error": "File quá lớn (max 500MB)"}, 413); return
        from urllib.parse import unquote
        filename = unquote(self.headers.get("X-Filename", "upload"))
        mime_type = self.headers.get("Content-Type", "application/octet-stream").split(";")[0].strip()
        try:
            file_data = self.rfile.read(content_length)
            public_url = upload_to_host(file_data, filename, mime_type)
            self.send_json({"ok": True, "url": public_url})
        except Exception as exc:
            self.send_json({"error": f"Upload thất bại: {exc}"}, 500)

    def do_POST(self):
        path = urlparse(self.path).path
        if path == "/api/upload":
            self.handle_upload(); return
        body = self.read_body()

        if path == "/api/accounts/import-meta":
            added = import_meta_accounts()
            self.send_json({"ok": True, "added": added, "count": len(added)})

        elif path == "/api/accounts/add":
            platform = body.get("platform", "").strip()
            name = body.get("name", "").strip()
            page_id = body.get("page_id", "").strip()
            token = body.get("token", "").strip()
            if not all([platform, name, page_id, token]):
                self.send_json({"error": "Thiếu thông tin"}, 400); return
            acc = save_account(platform, name, body.get("username", ""), page_id, token, body.get("avatar_url", ""))
            self.send_json({"ok": True, "account": acc})

        elif path == "/api/accounts/delete":
            delete_account(body.get("id", ""))
            self.send_json({"ok": True})

        elif path == "/api/posts":
            if not body.get("account_ids") or not body.get("scheduled_time"):
                self.send_json({"error": "account_ids và scheduled_time là bắt buộc"}, 400); return
            post = add_post(body)
            self.send_json({"ok": True, "post": post})

        elif path == "/api/posts/delete":
            delete_post(body.get("id", ""))
            self.send_json({"ok": True})

        elif path == "/api/posts/publish-now":
            posts = get_posts()
            target = next((serialize_post(p) for p in posts if p["id"] == body.get("id")), None)
            if not target:
                self.send_json({"error": "Post không tìm thấy"}, 404); return
            with get_db() as db:
                accs = {r["id"]: dict(r) for r in db.execute("SELECT * FROM accounts").fetchall()}
            results = {}
            all_ok = True
            for acc_id in target["account_ids"]:
                acc = accs.get(acc_id)
                if not acc:
                    results[acc_id] = {"ok": False, "error": "Account not found"}; all_ok = False; continue
                result = publish_to_account(acc, target)
                results[acc_id] = result
                if not result["ok"]:
                    all_ok = False
            final_status = "posted" if all_ok else ("partial" if any(r.get("ok") for r in results.values()) else "failed")
            update_post_status(target["id"], final_status, results, datetime.now().isoformat() if all_ok else None)
            self.send_json({"ok": all_ok, "results": results})

        else:
            self.send_response(404); self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-Filename")
        self.end_headers()


def main():
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    setup_db()
    threading.Thread(target=scheduler_loop, daemon=True).start()
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    url = f"http://127.0.0.1:{PORT}"
    print("=" * 52)
    print("  SOCIAL SCHEDULER (IG · FB · TikTok · YouTube)")
    print(f"  Mở: {url}")
    print("  Scheduler chạy mỗi 30 giây · Ctrl+C để tắt")
    print("=" * 52)
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã tắt.")


if __name__ == "__main__":
    main()
