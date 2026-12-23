"""Máy khách HTTP của bot chat nội bộ — chỉ dùng thư viện chuẩn.

Giao diện của dịch vụ (đo thật 10/11/2026, ghi ở tài liệu hướng dẫn tạo bot trong docs/):
  GET  /bot/v1/chats                          các chat bot đang là thành viên
  GET  /bot/v1/updates?offset=N&timeout=30    chờ sự kiện (mỗi sự kiện giao MỘT lần; offset = update_id cuối + 1)
  POST /bot/v1/chats/<id>/messages            gửi tin; client_msg_id BẮT BUỘC là UUID
Giới hạn: 60 tin/phút vào một chat (429), chỉ MỘT tiến trình poll cùng lúc (409 poll_in_progress).
Cổng của dịch vụ chặn User-Agent mặc định của Python (403, error code 1010) nên luôn gửi User-Agent riêng.
Địa chỉ dịch vụ + token nằm ở config/chat-bot-credentials.json (gitignore), không ghi trong mã.
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CRED_PATH = ROOT / "config" / "chat-bot-credentials.json"
CFG_PATH = ROOT / "config" / "chat_bot.json"


class BotApiError(RuntimeError):
    def __init__(self, status: int, body: str, path: str = ""):
        super().__init__(f"HTTP {status} {path}: {body[:300]}")
        self.status, self.body = status, body


def load_config() -> dict:
    return json.loads(CFG_PATH.read_text(encoding="utf-8"))


class BotClient:
    def __init__(self, cfg: dict | None = None, cred_path: Path = CRED_PATH):
        self.cfg = cfg or load_config()
        if not cred_path.exists():
            raise SystemExit(f"Thiếu {cred_path.relative_to(ROOT)} (token bot, gitignore) — tạo bot theo tài liệu hướng dẫn trong docs/.")
        cred = json.loads(cred_path.read_text(encoding="utf-8"))
        self.token = cred["token"]
        self.base = cred["base_url"].rstrip("/")
        self.ua = self.cfg.get("user_agent") or "report-bot/1.0"

    def _call(self, method: str, path: str, body: dict | None = None, timeout: float = 30) -> object:
        data = json.dumps(body, ensure_ascii=False).encode("utf-8") if body is not None else None
        headers = {"Authorization": "Bot " + self.token, "User-Agent": self.ua}
        if data is not None:
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(self.base + path, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                raw = r.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            raise BotApiError(e.code, e.read().decode("utf-8", "replace"), path) from None
        return json.loads(raw) if raw.strip() else None

    # ── đọc ──
    def chats(self) -> list[dict]:
        res = self._call("GET", "/bot/v1/chats")
        return res if isinstance(res, list) else (res or {}).get("chats", [])

    def updates(self, offset: int, timeout: int = 30) -> list[dict]:
        res = self._call("GET", f"/bot/v1/updates?offset={offset}&timeout={timeout}", timeout=timeout + 15)
        return res if isinstance(res, list) else (res or {}).get("updates", [])

    # ── gửi ──
    def send(self, chat_id, text: str, *, reply_to_seq=None, thread_seq=None, key: str | None = None) -> object:
        """key ổn định → UUID v5 → chạy lại không gửi trùng; không có key → UUID ngẫu nhiên."""
        body: dict = {"text": text, "client_msg_id": str(uuid.uuid5(uuid.NAMESPACE_URL, key) if key else uuid.uuid4())}
        if reply_to_seq is not None:
            body["reply_to_seq"] = reply_to_seq
        if thread_seq is not None:
            body["thread_seq"] = thread_seq
        for attempt in range(4):
            try:
                return self._call("POST", f"/bot/v1/chats/{chat_id}/messages", body)
            except BotApiError as e:
                if e.status == 429 and attempt < 3:  # 60 tin/phút/chat
                    time.sleep(15 * (attempt + 1))
                    continue
                raise


def chat_id_of(c: dict):
    return c.get("chat_id") or c.get("id")


def chat_kind_of(c: dict) -> str:
    return str(c.get("kind") or c.get("chat_kind") or c.get("type") or "").lower()
