#!/usr/bin/env python3
"""
Connector TikTok — đăng video qua TikTok Content Posting API.

CHẾ ĐỘ: "Đẩy bản nháp" (inbox / FILE_UPLOAD) — dùng được NGAY, không cần app qua audit.
Video được đẩy vào mục thông báo/nháp trong app TikTok của kênh → mở app viết caption + bấm đăng.
(Đăng công khai TỰ ĐỘNG qua API cần TikTok audit app 2–4 tuần → khi có thể bật DIRECT_POST.)

Mỗi kênh 1 file token riêng: config/<cred>-credentials.json.
Cấp quyền: python scripts/tiktok_oauth.py --cred tiktok-en-content
"""
import json
import os
import tempfile
from pathlib import Path
from urllib.request import urlopen, Request
from urllib.parse import urlencode
from urllib.error import HTTPError

REPO = Path(__file__).resolve().parents[3]

# "ahead" = đẩy bản nháp vào app NGAY khi lên lịch (lúc máy bật). Nháp nằm sẵn trong app,
# tới giờ mở app bấm đăng (làm trên điện thoại) → tắt máy vẫn OK.
SCHEDULE_MODE = "ahead"

CHANNELS = [
    {"id": "en", "name": "TikTok EN", "cred": "tiktok-en-content"},
]

PLATFORM = {
    "id": "tiktok",
    "name": "TikTok",
    "icon": "🎵",
    "fields": [
        {"key": "media_url", "label": "Link video (Drive/MP4)", "type": "url", "preview": "video"},
        {"key": "caption", "label": "Caption (điền trong app khi hoàn tất đăng)", "type": "textarea"},
    ],
    "columns": [
        {"key": "stt", "label": "STT"},
        {"key": "media_url", "label": "Link video"},
        {"key": "time", "label": "Giờ đăng"},
        {"key": "date", "label": "Ngày đăng"},
        {"key": "caption", "label": "Caption"},
        {"key": "published", "label": "Trạng thái"},
    ],
    "channels": CHANNELS,
}

TOKEN_URL = "https://open.tiktokapis.com/v2/oauth/token/"
INBOX_INIT_URL = "https://open.tiktokapis.com/v2/post/publish/inbox/video/init/"
MAX_SINGLE_CHUNK = 64 * 1024 * 1024  # 64MB


def _cred_path(cred: str) -> Path:
    return REPO / "config" / f"{cred}-credentials.json"


def _access_token(cred: str) -> str:
    path = _cred_path(cred)
    if not path.exists():
        raise RuntimeError(f"Chưa cấp quyền kênh này (chạy: python scripts/tiktok_oauth.py --cred {cred})")
    c = json.load(open(path, encoding="utf-8"))
    if not c.get("refresh_token"):
        raise RuntimeError(f"Chưa cấp quyền kênh này (chạy: python scripts/tiktok_oauth.py --cred {cred})")
    data = urlencode({
        "client_key": c["client_key"],
        "client_secret": c["client_secret"],
        "grant_type": "refresh_token",
        "refresh_token": c["refresh_token"],
    }).encode()
    req = Request(TOKEN_URL, data=data, method="POST")
    req.add_header("Content-Type", "application/x-www-form-urlencoded")
    try:
        with urlopen(req, timeout=60) as r:
            tok = json.loads(r.read())
    except HTTPError as e:
        raise RuntimeError(f"Lỗi refresh token TikTok ({e.code}): {e.read().decode('utf-8','replace')[:160]}")
    if not tok.get("access_token"):
        raise RuntimeError(f"TikTok không trả access_token: {tok}")
    # TikTok xoay vòng refresh_token → lưu lại
    if tok.get("refresh_token"):
        c["refresh_token"] = tok["refresh_token"]
        path.write_text(json.dumps(c, indent=2, ensure_ascii=False), encoding="utf-8")
    return tok["access_token"]


def list_channels():
    out = []
    for ch in CHANNELS:
        ready = False
        try:
            p = _cred_path(ch["cred"])
            ready = p.exists() and bool(json.load(open(p, encoding="utf-8")).get("refresh_token"))
        except Exception:
            ready = False
        out.append({**ch, "ready": ready})
    return out


def publish(post, channel):
    cred = (channel or {}).get("cred")
    if not cred:
        return {"ok": False, "error": "Kênh TikTok không hợp lệ (thiếu cred)"}
    try:
        token = _access_token(cred)
    except Exception as e:
        return {"ok": False, "error": str(e)}

    tmp = tempfile.NamedTemporaryFile(suffix=".mp4", delete=False)
    tmp.close()
    try:
        try:
            with urlopen(post["media_url"], timeout=180) as r, open(tmp.name, "wb") as out:
                out.write(r.read())
        except Exception as e:
            return {"ok": False, "error": f"Tải video lỗi: {str(e)[:120]}"}
        size = os.path.getsize(tmp.name)
        if size <= 0:
            return {"ok": False, "error": "Video rỗng / tải không được"}
        if size > MAX_SINGLE_CHUNK:
            return {"ok": False, "error": "Video > 64MB (bản này hỗ trợ tải 1 lần ≤ 64MB)"}

        # 1) Init inbox upload (draft)
        init_body = json.dumps({
            "source_info": {
                "source": "FILE_UPLOAD",
                "video_size": size,
                "chunk_size": size,
                "total_chunk_count": 1,
            }
        }).encode()
        req = Request(INBOX_INIT_URL, data=init_body, method="POST")
        req.add_header("Authorization", f"Bearer {token}")
        req.add_header("Content-Type", "application/json; charset=UTF-8")
        try:
            with urlopen(req, timeout=60) as r:
                res = json.loads(r.read())
        except HTTPError as e:
            return {"ok": False, "error": f"Init TikTok lỗi ({e.code}): {e.read().decode('utf-8','replace')[:160]}"}
        if (res.get("error", {}).get("code") not in (None, "ok")):
            return {"ok": False, "error": f"TikTok: {res['error'].get('message', res['error'])}"}
        data = res.get("data", {})
        upload_url = data.get("upload_url")
        publish_id = data.get("publish_id")
        if not upload_url:
            return {"ok": False, "error": f"TikTok không trả upload_url: {res}"}

        # 2) PUT video bytes lên upload_url
        with open(tmp.name, "rb") as f:
            body = f.read()
        put = Request(upload_url, data=body, method="PUT")
        put.add_header("Content-Type", "video/mp4")
        put.add_header("Content-Range", f"bytes 0-{size-1}/{size}")
        try:
            with urlopen(put, timeout=300) as r:
                r.read()
        except HTTPError as e:
            return {"ok": False, "error": f"Upload TikTok lỗi ({e.code}): {e.read().decode('utf-8','replace')[:160]}"}

        return {"ok": True, "draft": True, "post_id": publish_id or "", "post_url": "",
                "note": "Đã đẩy bản nháp vào app TikTok — MỞ APP viết caption + bấm Đăng (chưa lên sóng)."}
    finally:
        try:
            os.unlink(tmp.name)
        except Exception:
            pass
