#!/usr/bin/env python3
"""
Connector YouTube — upload video qua YouTube Data API v3. Hỗ trợ NHIỀU kênh,
mỗi kênh 1 bộ token riêng: config/<cred>-credentials.json.

Interface chuẩn: PLATFORM (gồm fields + columns cho giao diện bảng), publish(post, channel), list_channels().

➕ Thêm kênh YouTube mới: thêm 1 dòng vào CHANNELS (đặt "cred" riêng), rồi cấp quyền:
   python scripts/youtube_oauth.py --cred <cred>
"""
import json
import os
import tempfile
from datetime import datetime, timedelta
from pathlib import Path
from urllib.request import urlopen

REPO = Path(__file__).resolve().parents[3]

# "ahead" = upload NGAY khi lên lịch (lúc máy bật); YouTube tự công khai đúng giờ qua publishAt
# → tắt máy sau đó vẫn đăng đúng giờ.
SCHEDULE_MODE = "ahead"
LOCAL_TZ_OFFSET_H = 7  # giờ VN (Asia/Ho_Chi_Minh) = UTC+7

# Danh sách kênh YouTube — mỗi kênh 1 file credentials riêng (config/<cred>-credentials.json)
CHANNELS = [
    {"id": "en", "name": "YouTube — kênh EN", "cred": "youtube-en"},
]

PLATFORM = {
    "id": "youtube",
    "name": "YouTube",
    "icon": "▶️",
    # Ô nhập của mỗi cột (key + kiểu)
    "fields": [
        {"key": "media_url", "label": "Link video", "type": "url"},
        {"key": "title", "label": "Tiêu đề", "type": "text", "maxlength": 100},
        {"key": "caption", "label": "Mô tả", "type": "textarea"},
        {"key": "hashtag", "label": "Hashtag", "type": "text"},
        {"key": "playlist", "label": "Danh sách phát", "type": "text"},
    ],
    # Thứ tự CỘT trên giao diện bảng (Google-Sheet style)
    "columns": [
        {"key": "stt", "label": "STT"},
        {"key": "media_url", "label": "Link video"},
        {"key": "time", "label": "Giờ đăng"},
        {"key": "date", "label": "Ngày đăng"},
        {"key": "title", "label": "Tiêu đề"},
        {"key": "caption", "label": "Mô tả"},
        {"key": "hashtag", "label": "Hashtag"},
        {"key": "playlist", "label": "Danh sách phát"},
        {"key": "published", "label": "Link bài đã đăng"},
    ],
    "channels": CHANNELS,
}


def _cred_path(cred: str) -> Path:
    return REPO / "config" / f"{cred}-credentials.json"


def _service(cred: str):
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    path = _cred_path(cred)
    if not path.exists():
        raise RuntimeError(f"Chưa cấp quyền kênh này (chạy: python scripts/youtube_oauth.py --cred {cred})")
    with open(path, encoding="utf-8") as f:
        c = json.load(f)
    if not c.get("refresh_token"):
        raise RuntimeError(f"Chưa cấp quyền kênh này (chạy: python scripts/youtube_oauth.py --cred {cred})")
    # KHÔNG truyền scopes khi refresh: nếu file lưu nhiều scope hơn số token thực được cấp
    # (vd kênh chỉ cấp youtube + youtube.upload, không cấp analytics) → Google trả invalid_scope.
    # Bỏ scopes → refresh theo đúng quyền đã cấp, luôn chạy.
    creds = Credentials(
        None, refresh_token=c["refresh_token"],
        token_uri=c.get("token_uri", "https://oauth2.googleapis.com/token"),
        client_id=c["client_id"], client_secret=c["client_secret"],
    )
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def list_channels():
    """Danh sách kênh khai báo + cờ 'ready' (đã cấp quyền chưa)."""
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


def find_recent_by_title(cred, title, max_results=25):
    """Tìm video đã upload gần đây trùng ĐÚNG tiêu đề (để đối soát bài kẹt 'uploading',
    tránh upload trùng). Trả video_id nếu thấy, None nếu không / lỗi."""
    want = (title or "").strip()
    if not (cred and want):
        return None
    try:
        yt = _service(cred)
        ch = yt.channels().list(part="contentDetails", mine=True).execute()
        up = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
        items = yt.playlistItems().list(part="snippet,contentDetails",
                                        playlistId=up, maxResults=max_results).execute()
        for it in items.get("items", []):
            if it["snippet"]["title"].strip() == want:
                return it["contentDetails"]["videoId"]
    except Exception:
        pass
    return None


def _add_to_playlist(yt, video_id, playlist_name):
    """Thêm video vào playlist trùng tên; nếu chưa có thì TỰ TẠO. Best-effort, không làm hỏng upload."""
    try:
        want = (playlist_name or "").strip()
        if not want:
            return
        res = yt.playlists().list(part="snippet", mine=True, maxResults=50).execute()
        pid = next((it["id"] for it in res.get("items", [])
                    if it["snippet"]["title"].strip().lower() == want.lower()), None)
        if not pid:
            created = yt.playlists().insert(part="snippet,status", body={
                "snippet": {"title": want},
                "status": {"privacyStatus": "public"},
            }).execute()
            pid = created["id"]
        yt.playlistItems().insert(part="snippet", body={
            "snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": video_id}}
        }).execute()
    except Exception:
        pass


def _publish_at(scheduled_time):
    """Đổi 'YYYY-MM-DDTHH:MM' (giờ VN) → RFC3339 UTC cho YouTube publishAt. Quá khứ/rỗng → None (đăng ngay)."""
    if not scheduled_time:
        return None
    try:
        dt_local = datetime.strptime(scheduled_time[:16], "%Y-%m-%dT%H:%M")
        dt_utc = dt_local - timedelta(hours=LOCAL_TZ_OFFSET_H)
        if dt_utc <= datetime.utcnow() + timedelta(minutes=1):
            return None
        return dt_utc.strftime("%Y-%m-%dT%H:%M:%SZ")
    except Exception:
        return None


def publish(post, channel):
    from googleapiclient.http import MediaFileUpload
    cred = (channel or {}).get("cred")
    if not cred:
        return {"ok": False, "error": "Kênh YouTube không hợp lệ (thiếu cred)"}
    try:
        yt = _service(cred)
    except Exception as e:
        return {"ok": False, "error": str(e)}

    # Ghim kênh: nếu cred khai 'expected_channel_id' → bắt buộc token đang trỏ ĐÚNG kênh đó,
    # nếu lệch (lỡ cấp quyền nhầm kênh) → TỪ CHỐI đăng để không đăng nhầm chỗ.
    try:
        pin = json.load(open(_cred_path(cred), encoding="utf-8")).get("expected_channel_id")
        if pin:
            got = yt.channels().list(part="id", mine=True).execute()["items"][0]["id"]
            if got != pin:
                return {"ok": False, "error": f"Token đang trỏ kênh {got}, KHÔNG phải kênh đã ghim ({pin}). "
                                             f"Cấp quyền lại và chọn đúng kênh đã ghim."}
    except Exception:
        pass  # lỗi tra cứu tạm thời → không chặn (best-effort)

    hashtag = (post.get("hashtag") or "").strip()
    description = post.get("caption", "")
    if hashtag:
        description = (description + "\n\n" + hashtag).strip()
    tags = [t.lstrip("#").strip() for t in hashtag.replace(",", " ").split() if t.strip()]

    tmp = tempfile.NamedTemporaryFile(suffix=".mp4", delete=False)
    tmp.close()
    try:
        try:
            with urlopen(post["media_url"], timeout=180) as r, open(tmp.name, "wb") as out:
                out.write(r.read())
        except Exception as e:
            return {"ok": False, "error": f"Tải video lỗi: {str(e)[:120]}"}
        pub_at = _publish_at(post.get("scheduled_time"))
        status = {"selfDeclaredMadeForKids": False}
        if pub_at:
            status["privacyStatus"] = "private"   # bắt buộc private khi có publishAt
            status["publishAt"] = pub_at          # YouTube tự chuyển public đúng giờ
        else:
            status["privacyStatus"] = "public"
        body = {
            "snippet": {"title": (post.get("title") or "Video")[:100],
                        "description": description, "tags": tags[:15], "categoryId": "27"},
            "status": status,
        }
        media = MediaFileUpload(tmp.name, chunksize=-1, resumable=True, mimetype="video/*")
        resp = yt.videos().insert(part="snippet,status", body=body, media_body=media).execute()
        vid = resp["id"]
        _add_to_playlist(yt, vid, post.get("playlist"))
        note = f"Đã lên lịch — YouTube tự công khai lúc {post.get('scheduled_time','')}" if pub_at else "Đã đăng công khai"
        # scheduled=True → mới UPLOAD + hẹn giờ (riêng tư tới publishAt), CHƯA công khai → nhãn riêng, không phải "Đã đăng"
        return {"ok": True, "scheduled": bool(pub_at), "post_id": vid, "post_url": f"https://youtu.be/{vid}", "note": note}
    except Exception as e:
        return {"ok": False, "error": str(e)[:200]}
    finally:
        try:
            os.unlink(tmp.name)
        except Exception:
            pass
