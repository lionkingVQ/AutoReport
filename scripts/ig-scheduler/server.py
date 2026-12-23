#!/usr/bin/env python3
"""
Social Scheduler — engine CHUNG lên lịch đăng bài tự động (đa nền tảng, đa kênh).

Engine này KHÔNG biết gì về Instagram/YouTube cụ thể — nó chỉ:
  1) lưu lịch (schedule.json), 2) chạy đồng hồ mỗi 30s, 3) tới giờ thì gọi
  registry.publish(platform, post, channel). Mọi thứ riêng từng nền tảng nằm ở
  connectors/ + registry.py. Thêm nền tảng/kênh KHÔNG cần sửa file này.
"""
import json
import os
import re
import sys
import threading
import time
import uuid
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import registry

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "schedule.json"
STATIC = ROOT / "static"
PORT = 8788

# Khoá ghi file dùng chung cho MỌI luồng (đồng hồ nền + các request web). Chống lỗi
# "tranh ghi" (một luồng đọc danh sách cũ → ghi đè mất post luồng khác vừa thêm).
# do_publish() (upload — chậm) LUÔN nằm NGOÀI khoá để không chặn giao diện.
IO_LOCK = threading.Lock()

# Khoảng chờ (giây) sau lần sửa gần nhất mới upload — để user kịp nhập/sửa xong 1 dòng
# (dán 5 link liên tục vẫn kịp) trước khi đồng hồ nền đụng vào → không upload nửa chừng.
GRACE_SECONDS = 60


def load_schedule() -> list:
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return []


def save_schedule(posts: list):
    # Ghi ra file tạm rồi thay thế (atomic) → không để lại file hỏng nếu tắt giữa chừng.
    tmp = DATA_FILE.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(posts, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, DATA_FILE)


def convert_gdrive_url(url: str) -> str:
    if not url:
        return url
    m = re.search(r"drive\.google\.com/file/d/([^/?]+)", url)
    if m:
        return f"https://drive.google.com/uc?export=download&id={m.group(1)}&confirm=t"
    m = re.search(r"drive\.google\.com/open\?id=([^&]+)", url)
    if m:
        return f"https://drive.google.com/uc?export=download&id={m.group(1)}&confirm=t"
    return url


IMMUTABLE = {"id", "status", "created_at", "posted_at", "post_id", "post_url", "error", "updated_at"}


def merge_fields(post: dict, body: dict):
    """Copy field từ body vào post; tự convert link Google Drive cho field *_url."""
    for k, v in body.items():
        if k in IMMUTABLE:
            continue
        if isinstance(v, str) and k.endswith("url"):
            v = convert_gdrive_url(v.strip())
        post[k] = v


def finalize(post: dict):
    """Gộp Ngày + Giờ → scheduled_time; tính status (draft khi chưa đủ)."""
    date, tm = (post.get("date") or "").strip(), (post.get("time") or "").strip()
    if date and tm:
        post["scheduled_time"] = f"{date}T{tm}"
    elif not post.get("scheduled_time"):
        post["scheduled_time"] = ""
    # Mốc sửa gần nhất — đồng hồ nền chờ GRACE_SECONDS sau mốc này mới upload.
    post["updated_at"] = datetime.now().isoformat()
    if post.get("status") in ("posted",):
        return
    post["status"] = "scheduled" if (post.get("media_url") and post.get("scheduled_time")) else "draft"


def apply_result(post: dict, result: dict):
    if result.get("ok"):
        # draft   = mới đẩy nháp vào app (TikTok), CHƯA lên sóng
        # scheduled = đã UPLOAD lên YouTube + hẹn giờ (riêng tư tới publishAt), CHƯA công khai
        # còn lại  = đã công khai
        if result.get("draft"):
            post["status"] = "draft_sent"
        elif result.get("scheduled"):
            post["status"] = "scheduled_up"
        else:
            post["status"] = "posted"
        post["post_id"] = result.get("post_id", "")
        post["post_url"] = result.get("post_url", "")
        post["note"] = result.get("note", "")
        post["posted_at"] = datetime.now().isoformat()
    else:
        post["status"] = "failed"
        post["error"] = result.get("error", "Lỗi không xác định")


def do_publish(post: dict) -> dict:
    channel = registry.find_channel(post.get("platform", ""), post.get("channel", ""))
    return registry.publish(post.get("platform", ""), post, channel)


def reconcile_uploading():
    """Khởi động: dọn các post kẹt 'uploading' (do bản chạy trước bị tắt giữa chừng).
    YouTube: đối soát trên kênh — đã có video trùng tiêu đề → scheduled_up (KHÔNG upload lại);
             chưa có → scheduled (để upload lại). Nền tảng khác → scheduled."""
    from connectors import youtube as _yt
    with IO_LOCK:
        posts = load_schedule()
        changed = False
        for p in posts:
            if p.get("status") != "uploading":
                continue
            if p.get("platform") == "youtube":
                ch = registry.find_channel("youtube", p.get("channel", ""))
                vid = _yt.find_recent_by_title((ch or {}).get("cred"), p.get("title"))
                if vid:
                    p["status"] = "scheduled_up"
                    p["post_id"] = vid
                    p["post_url"] = f"https://youtu.be/{vid}"
                    p["note"] = "Đối soát khởi động: video đã có trên kênh (không đăng lại)."
                else:
                    p["status"] = "scheduled"
            else:
                p["status"] = "scheduled"
            changed = True
        if changed:
            save_schedule(posts)


# --- Đồng hồ nền: tới giờ thì đăng ---
def scheduler_loop():
    while True:
        try:
            now = datetime.now().strftime("%Y-%m-%dT%H:%M")
            now_dt = datetime.now()
            # 1) Chốt danh sách id cần xử lý (đọc dưới khoá).
            with IO_LOCK:
                posts = load_schedule()
                todo = []
                for p in posts:
                    if p.get("status") != "scheduled":
                        continue
                    # GRACE: vừa tạo/sửa < GRACE_SECONDS → user có thể còn đang nhập → chưa đụng vào.
                    ua = p.get("updated_at") or p.get("created_at")
                    if ua:
                        try:
                            if (now_dt - datetime.fromisoformat(ua)).total_seconds() < GRACE_SECONDS:
                                continue
                        except Exception:
                            pass
                    mode = registry.schedule_mode(p.get("platform", ""))
                    due = p.get("scheduled_time") and p["scheduled_time"][:16] <= now
                    # 'ahead' (YouTube/TikTok): upload NGAY (không đợi tới giờ) → tắt máy sau vẫn đăng.
                    # 'at_time' (vd Instagram): đợi đến giờ mới đăng (cần máy bật lúc đó).
                    if mode == "ahead" or due:
                        todo.append(p["id"])
            # 2) Xử lý từng bài: upload NGOÀI khoá (chậm), rồi ĐỌC LẠI ngay trước khi ghi
            #    → giữ nguyên mọi post user vừa thêm trong lúc đang upload (không ghi đè mất).
            for pid in todo:
                # CLAIM dưới khoá: đổi 'scheduled'→'uploading' + LƯU NGAY, rồi mới upload (ngoài khoá).
                # Bản khác / vòng sau / lần khởi động lại thấy 'uploading' → BỎ QUA → không upload trùng.
                with IO_LOCK:
                    posts = load_schedule()
                    post = next((p for p in posts if p.get("id") == pid), None)
                    if not post or post.get("status") != "scheduled":
                        continue
                    post["status"] = "uploading"
                    save_schedule(posts)
                    claimed = dict(post)
                result = do_publish(claimed)
                with IO_LOCK:
                    posts = load_schedule()
                    target = next((p for p in posts if p.get("id") == pid), None)
                    if target is None:
                        continue
                    apply_result(target, result)   # uploading → posted / scheduled_up / failed
                    save_schedule(posts)
        except Exception:
            pass
        time.sleep(30)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", len(body))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path
        if path in ("/", "/index.html"):
            body = (STATIC / "index.html").read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", len(body))
            self.end_headers()
            self.wfile.write(body)
        elif path == "/api/config":
            self.send_json(registry.ui_config())
        elif path == "/api/posts":
            self.send_json(load_schedule())
        else:
            self.send_response(404); self.end_headers()

    def do_POST(self):
        path = urlparse(self.path).path
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length)) if length else {}

        if path == "/api/posts":
            if not body.get("platform"):
                self.send_json({"error": "Thiếu platform"}, 400)
                return
            post = {"id": str(uuid.uuid4())[:8], "status": "draft",
                    "created_at": datetime.now().isoformat()}
            merge_fields(post, body)
            finalize(post)
            with IO_LOCK:
                posts = load_schedule()
                posts.append(post)
                save_schedule(posts)
            self.send_json({"ok": True, "post": post})

        elif path == "/api/posts/update":
            with IO_LOCK:
                posts = load_schedule()
                target = next((p for p in posts if p["id"] == body.get("id")), None)
                if not target:
                    self.send_json({"error": "Post không tìm thấy"}, 404)
                    return
                if target.get("status") in ("posted", "scheduled_up"):
                    self.send_json({"ok": True, "post": target})  # đã upload, không sửa
                    return
                merge_fields(target, body)
                finalize(target)
                save_schedule(posts)
            self.send_json({"ok": True, "post": target})

        elif path == "/api/combo":
            targets = body.get("targets") or []
            if not targets:
                self.send_json({"error": "Chưa chọn kênh nào"}, 400)
                return
            common = {k: v for k, v in body.items() if k != "targets"}
            if not common.get("media_url"):
                self.send_json({"error": "media_url là bắt buộc"}, 400)
                return
            batch = str(uuid.uuid4())[:8]
            count = 0
            with IO_LOCK:
                posts = load_schedule()
                for t in targets:
                    post = {"id": str(uuid.uuid4())[:8], "status": "draft",
                            "created_at": datetime.now().isoformat(), "batch_id": batch,
                            "platform": t.get("platform"), "channel": t.get("channel")}
                    merge_fields(post, common)
                    if t.get("playlist"):
                        post["playlist"] = t["playlist"].strip()
                    finalize(post)
                    posts.append(post)
                    count += 1
                save_schedule(posts)
            self.send_json({"ok": True, "count": count, "batch_id": batch})

        elif path == "/api/posts/delete":
            with IO_LOCK:
                save_schedule([p for p in load_schedule() if p["id"] != body.get("id")])
            self.send_json({"ok": True})

        elif path == "/api/posts/publish-now":
            with IO_LOCK:
                posts = load_schedule()
                target = next((p for p in posts if p["id"] == body.get("id")), None)
                if not target:
                    self.send_json({"error": "Post không tìm thấy"}, 404)
                    return
                if target.get("status") in ("uploading", "posted", "scheduled_up"):
                    self.send_json({"ok": True, "note": "Bài đang xử lý hoặc đã đăng — bỏ qua để tránh trùng."})
                    return
                target["status"] = "uploading"   # CLAIM trước khi upload
                save_schedule(posts)
                claimed = dict(target)
            result = do_publish(claimed)  # upload NGOÀI khoá
            with IO_LOCK:
                posts = load_schedule()
                target = next((p for p in posts if p["id"] == body.get("id")), None)
                if target is not None:
                    apply_result(target, result)
                    save_schedule(posts)
            self.send_json(result)
        else:
            self.send_response(404); self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()


class SingleInstanceServer(ThreadingHTTPServer):
    # allow_reuse_address=False → bản thứ 2 KHÔNG bind được cổng đang nghe (kể cả trên Windows,
    # nơi SO_REUSEADDR mặc định cho phép bind trùng) → chặn chạy 2 bản cùng lúc = chống đăng trùng.
    allow_reuse_address = False
    daemon_threads = True


def main():
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    # Chiếm cổng TRƯỚC. Nếu web đã chạy sẵn (cổng bận) → thoát ngay, KHÔNG chạy đồng hồ nền
    # → không bao giờ có 2 bản cùng upload 1 bài (chống đăng trùng).
    try:
        server = SingleInstanceServer(("127.0.0.1", PORT), Handler)
    except OSError:
        print(f"⚠️ Cổng {PORT} đang được dùng — web có thể đã chạy sẵn. "
              f"Không mở thêm bản mới để tránh đăng trùng. Mở http://127.0.0.1:{PORT}")
        return
    # Dọn bài kẹt 'uploading' từ lần chạy trước (đối soát, không đăng lại nếu đã có).
    try:
        reconcile_uploading()
    except Exception:
        pass
    # Chỉ khởi động đồng hồ nền SAU KHI đã chiếm cổng thành công.
    threading.Thread(target=scheduler_loop, daemon=True).start()
    url = f"http://127.0.0.1:{PORT}"
    platforms = ", ".join(p["name"] for p in registry.ui_config())
    print("=" * 52)
    print("  SOCIAL SCHEDULER — đa nền tảng")
    print(f"  Nền tảng: {platforms}")
    print(f"  Mở: {url}")
    print("  Đồng hồ chạy mỗi 30 giây · Ctrl+C để tắt")
    print("=" * 52)
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã tắt.")


if __name__ == "__main__":
    main()
