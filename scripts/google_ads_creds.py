#!/usr/bin/env python3
"""Chìa Google Ads = HAI lớp, ghép lại lúc chạy.

  config/google_ads_oauth_client.json   (COMMIT)   danh tính app OAuth (client_id/secret) dùng chung.
                                                   Tự nó KHÔNG đọc/ghi được tài khoản quảng cáo nào.
  config/google-ads-credentials.json    (gitignore) phần RIÊNG TỪNG MÁY: developer_token + refresh_token + MCC/customer_id
                                                   (refresh_token sinh ra khi máy đó tự đăng nhập browser,
                                                   quyền đọc/ghi của máy nào là của máy đó).

Lớp local thắng khi cùng khóa có giá trị. Developer token còn đọc được từ biến môi trường
GOOGLE_ADS_DEVELOPER_TOKEN. `google_ads_oauth.py`, `google_ads_pull.py` và writer `google_ads_update.py`
(`load_creds`, từ lượt gộp v3 ↔ luongtd 14/11/2026) đọc chìa qua `load()` ở đây — file này nằm trong engine_sha của
UAC Autopilot (mã kiểm toán — sửa = ENGINE_UPDATE + tự kiểm ở lượt kế, không về SHADOW; D5).
"""
from __future__ import annotations

import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARED = ROOT / "config" / "google_ads_oauth_client.json"
LOCAL = ROOT / "config" / "google-ads-credentials.json"
ENV_DEV_TOKEN = "GOOGLE_ADS_DEVELOPER_TOKEN"

# Khóa chỉ được nằm ở file local (gitignore) — save_local() không bao giờ ghi khóa nào ngoài tập này
# trừ khi file local của máy đó vốn đã có khóa ấy. `bot_identity` = email tài khoản đã đăng nhập OAuth trên máy này
# (google_ads_oauth.py tự ghi — D7 nhiều máy): writer/engine dùng để nhận change_event do CHÍNH bot của máy này tạo;
# thiếu → UAC Autopilot trên máy này chỉ báo cáo (không ghi), không chết lượt.
LOCAL_ONLY_KEYS = ("developer_token", "refresh_token", "customer_id", "login_customer_id", "bot_identity")


def _read(path: Path) -> dict:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8-sig"))


def read_local(local: Path = LOCAL) -> dict:
    return _read(local)


def load(local: Path = LOCAL, shared: Path = SHARED) -> dict:
    """Gộp lớp commit + lớp local (local thắng). Không báo lỗi khi thiếu — người gọi tự kiểm khóa cần dùng."""
    merged = {k: v for k, v in _read(shared).items() if not k.startswith("_")}
    for k, v in _read(local).items():
        if v not in ("", None) or k not in merged:
            merged[k] = v
    if not str(merged.get("developer_token", "")).strip():
        env = os.environ.get(ENV_DEV_TOKEN, "").strip()
        if env:
            merged["developer_token"] = env
    return merged


def save_local(config: dict, local: Path = LOCAL) -> None:
    """Ghi lại chỉ phần của máy này (developer_token/refresh_token/customer_id + khóa file local vốn đã có)."""
    existing = _read(local)
    out = dict(existing)
    for k, v in config.items():
        if k in LOCAL_ONLY_KEYS or k in existing:
            out[k] = v
    local.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def missing(config: dict, fields: tuple[str, ...]) -> list[str]:
    return [f for f in fields if not str(config.get(f, "")).strip()]
