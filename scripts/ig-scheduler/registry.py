#!/usr/bin/env python3
"""
registry.py — DANH BẠ nền tảng/kênh. Engine (server.py) chỉ nói chuyện với file này.

➕ Thêm NỀN TẢNG mới:  tạo connectors/<ten>.py (export PLATFORM + publish), rồi thêm vào MODULES.
➕ Thêm KÊNH mới:       thêm 1 dòng vào "channels" trong file connector tương ứng
                        (hoặc để connector tự liệt kê động qua list_channels()).
"""
from connectors import instagram, youtube, tiktok

# Thêm nền tảng mới ở đây (1 dòng):
MODULES = [instagram, youtube, tiktok]

_BY_ID = {m.PLATFORM["id"]: m for m in MODULES}


def _channels(module):
    """Ưu tiên danh sách kênh động (list_channels) nếu connector có; không thì lấy tĩnh."""
    if hasattr(module, "list_channels"):
        try:
            return module.list_channels()
        except Exception:
            pass
    return module.PLATFORM.get("channels", [])


def ui_config() -> list:
    """Cấu trúc cho giao diện tự sinh tab cha (nền tảng) + tab con (kênh) + form."""
    out = []
    for m in MODULES:
        p = m.PLATFORM
        out.append({
            "id": p["id"],
            "name": p["name"],
            "icon": p.get("icon", ""),
            "fields": p.get("fields", []),
            "columns": p.get("columns"),
            "channels": _channels(m),
        })
    return out


def find_channel(platform_id: str, channel_id: str) -> dict:
    m = _BY_ID.get(platform_id)
    if not m:
        return {}
    for ch in _channels(m):
        if ch.get("id") == channel_id:
            return ch
    return {}


def schedule_mode(platform_id: str) -> str:
    """'ahead' = upload ngay khi lên lịch (YouTube publishAt / TikTok draft); 'at_time' = đợi tới giờ mới đăng."""
    m = _BY_ID.get(platform_id)
    return getattr(m, "SCHEDULE_MODE", "at_time") if m else "at_time"


def publish(platform_id: str, post: dict, channel: dict) -> dict:
    m = _BY_ID.get(platform_id)
    if not m:
        return {"ok": False, "error": f"Nền tảng không hỗ trợ: {platform_id}"}
    return m.publish(post, channel)
