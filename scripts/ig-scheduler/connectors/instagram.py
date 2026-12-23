#!/usr/bin/env python3
"""
Connector Instagram — đăng Photo + Reels qua Meta Graph API.

Interface chuẩn (mọi connector tuân theo):
  PLATFORM        : dict mô tả nền tảng (id, name, icon, fields, channels)
  publish(post, channel) -> {"ok": bool, "post_id"?, "post_url"?, "error"?}
  list_channels() -> list (tuỳ chọn; nếu có, registry ưu tiên dùng thay PLATFORM["channels"])
"""
import json
import time
from pathlib import Path
from urllib.request import urlopen, Request
from urllib.error import HTTPError

REPO = Path(__file__).resolve().parents[3]
CONFIG = REPO / "config" / "meta-credentials.json"
BASE = "https://graph.facebook.com/v21.0"

PLATFORM = {
    "id": "instagram",
    "name": "Instagram",
    "icon": "📷",
    "fields": [
        {"key": "media_type", "label": "Loại media", "type": "choice",
         "options": [{"value": "photo", "label": "🖼 Photo"}, {"value": "reel", "label": "🎬 Reels"}],
         "default": "photo"},
        {"key": "media_url", "label": "Media URL (ảnh JPEG/PNG hoặc video MP4)", "type": "url",
         "required": True, "preview": "auto"},
        {"key": "cover_url", "label": "Cover URL (thumbnail Reels — tuỳ chọn)", "type": "url",
         "show_if": {"media_type": "reel"}},
        {"key": "caption", "label": "Caption", "type": "textarea"},
    ],
    # Danh sách kênh KHÔNG nằm trong mã nguồn — xem list_channels() bên dưới.
    # Đây là đường GHI RA NGOÀI: id tài khoản viết cứng ở đây nghĩa là một lần chạy
    # nhầm dự án là bài lên nhầm trang công khai, không thu hồi được.
    "channels": [],
}

CHANNELS_REGISTRY = REPO / "config" / "social-channels.json"


def list_channels():
    """Kênh được phép đăng, đọc từ config/social-channels.json theo dự án đang chạy.

    Thiếu registry / thiếu mục cho dự án này → trả danh sách RỖNG (giao diện sẽ
    không có kênh nào để chọn) thay vì mượn kênh của dự án khác.
    """
    import sys as _sys

    _sys.path.insert(0, str(REPO / "scripts"))
    try:
        from registry import project_code

        code = project_code()
    except Exception:
        return []
    try:
        data = json.loads(CHANNELS_REGISTRY.read_text(encoding="utf-8-sig"))
    except Exception:
        return []
    return list((data.get("instagram") or {}).get(code) or [])


def _token() -> str:
    with open(CONFIG, encoding="utf-8") as f:
        return json.load(f)["access_token"]


def _post(url, payload):
    req = Request(url, data=json.dumps(payload).encode(),
                  headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urlopen(req, timeout=30) as r:
            return json.loads(r.read())
    except HTTPError as e:
        return json.loads(e.read())


def _get(url):
    try:
        with urlopen(url, timeout=15) as r:
            return json.loads(r.read())
    except HTTPError as e:
        return json.loads(e.read())


def _publish_container(ig_id, container_id, token):
    r = _post(f"{BASE}/{ig_id}/media_publish", {"creation_id": container_id, "access_token": token})
    if "error" in r:
        return {"ok": False, "error": r["error"]["message"]}
    pid = r.get("id", "")
    return {"ok": True, "post_id": pid}


def publish(post, channel):
    ig_id = (channel or {}).get("ig_id")
    if not ig_id:
        return {"ok": False, "error": "Kênh Instagram không hợp lệ (thiếu ig_id)"}
    # Chỉ đăng lên tài khoản ĐÃ KHAI trong registry. Trước đây hàm này chỉ kiểm
    # "có ig_id hay không" — truyền nhầm một id bất kỳ là bài lên nhầm trang.
    allowed = {str(c.get("ig_id")) for c in list_channels() if c.get("ig_id")}
    if str(ig_id) not in allowed:
        return {
            "ok": False,
            "error": (
                f"Tài khoản Instagram {ig_id} KHÔNG có trong config/social-channels.json "
                "của dự án đang chạy — từ chối đăng để tránh lên nhầm trang. "
                "Muốn đăng thì khai kênh đó vào registry trước."
            ),
        }
    token = _token()
    media_type = post.get("media_type", "photo")
    caption = post.get("caption", "")

    if media_type == "photo":
        r = _post(f"{BASE}/{ig_id}/media",
                  {"image_url": post["media_url"], "caption": caption, "access_token": token})
        if "error" in r:
            return {"ok": False, "error": r["error"]["message"]}
        return _publish_container(ig_id, r["id"], token)

    # Reel: tạo container → chờ xử lý (tối đa 5 phút) → publish
    payload = {"media_type": "REELS", "video_url": post["media_url"], "caption": caption, "access_token": token}
    if post.get("cover_url"):
        payload["cover_url"] = post["cover_url"]
    r = _post(f"{BASE}/{ig_id}/media", payload)
    if "error" in r:
        return {"ok": False, "error": r["error"]["message"]}
    container_id = r["id"]
    for _ in range(60):
        time.sleep(5)
        status = _get(f"{BASE}/{container_id}?fields=status_code&access_token={token}").get("status_code", "ERROR")
        if status == "FINISHED":
            return _publish_container(ig_id, container_id, token)
        if status in ("ERROR", "EXPIRED"):
            return {"ok": False, "error": f"Video xử lý lỗi: {status}"}
    return {"ok": False, "error": "Quá thời gian xử lý video (>5 phút)"}
