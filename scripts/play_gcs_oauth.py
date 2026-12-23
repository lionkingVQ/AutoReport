#!/usr/bin/env python3
"""Play Console — kho bao cao (GCS): lay quyen doc bang TAI KHOAN NGUOI (1 lan).

Vi sao can: Google chi cap quyen doc kho `pubsite_prod_*` theo quyen Play Console.
Service account phai duoc moi + cho dong bo; con tai khoan nguoi dang quan tri
nha phat hanh thi CO QUYEN NGAY. Tai lieu chinh thuc cua Google cung huong dan
"xac thuc bang mot tai khoan co quyen truy cap Play Console" roi dung dong lenh.

Script nay lam dung viec do nhung KHONG can cai Google Cloud SDK: chay OAuth
loopback ngay trong Python, xin dung mot pham vi `devstorage.read_only`, roi
luu refresh_token vao config/play-gcs-oauth.json (gitignored).

Chay:  python scripts/play_gcs_oauth.py
       python scripts/play_gcs_oauth.py --check     # chi kiem tra token hien co

Sau do `play_gcs_pull.py` tu dong dung token nay khi service account bi tu choi.
"""
from __future__ import annotations

import argparse
import json
import socket
import sys
import threading
import time
import urllib.parse
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import requests

ROOT = Path(__file__).resolve().parent.parent
CLIENT_SRC = ROOT / "config" / "google-ads-credentials.json"  # tai dung OAuth client san co
OUT = ROOT / "config" / "play-gcs-oauth.json"
SCOPE = "https://www.googleapis.com/auth/devstorage.read_only"
TOKEN_URI = "https://oauth2.googleapis.com/token"

_holder: dict = {}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):  # noqa: N802
        params = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        _holder["code"] = params.get("code", [None])[0]
        _holder["error"] = params.get("error", [None])[0]
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        msg = ("Da cap quyen doc kho bao cao Play. Dong tab nay va quay lai Claude."
               if _holder.get("code") else f"Loi: {_holder.get('error')}")
        self.wfile.write(
            f"<html><body style='font-family:sans-serif;padding:40px'><h2>{msg}</h2></body></html>"
            .encode("utf-8")
        )

    def log_message(self, *a):  # im lang
        pass


def _free_port() -> int:
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


def load_client() -> tuple[str, str]:
    if not CLIENT_SRC.exists():
        raise SystemExit(
            f"Khong tim thay OAuth client tai {CLIENT_SRC}. "
            "Can mot client_id/client_secret dang 'Desktop app' de chay luong nay."
        )
    cred = json.loads(CLIENT_SRC.read_text(encoding="utf-8"))
    return cred["client_id"], cred["client_secret"]


def access_token() -> str | None:
    """Doi refresh_token da luu -> access_token. None neu chua co token."""
    if not OUT.exists():
        return None
    saved = json.loads(OUT.read_text(encoding="utf-8"))
    resp = requests.post(TOKEN_URI, data={
        "client_id": saved["client_id"],
        "client_secret": saved["client_secret"],
        "refresh_token": saved["refresh_token"],
        "grant_type": "refresh_token",
    }, timeout=60).json()
    return resp.get("access_token")


def main() -> int:
    ap = argparse.ArgumentParser(description="Lay quyen doc kho bao cao Play bang tai khoan nguoi.")
    ap.add_argument("--check", action="store_true", help="Chi kiem tra token hien co con dung khong.")
    args = ap.parse_args()

    if args.check:
        tok = access_token()
        if not tok:
            print("Chua co token — chay `python scripts/play_gcs_oauth.py` de cap quyen.")
            return 1
        print("Token con hieu luc.")
        return 0

    client_id, client_secret = load_client()
    port = _free_port()
    redirect_uri = f"http://localhost:{port}/"
    server = HTTPServer(("127.0.0.1", port), Handler)
    threading.Thread(target=server.handle_request, daemon=True).start()

    auth_url = "https://accounts.google.com/o/oauth2/auth?" + urllib.parse.urlencode({
        "client_id": client_id,
        "redirect_uri": redirect_uri,
        "response_type": "code",
        "scope": SCOPE,
        "access_type": "offline",
        "prompt": "consent",
    })
    print("\n" + "=" * 72)
    print("DANG NHAP BANG TAI KHOAN CO QUYEN PLAY CONSOLE (4 nha phat hanh):")
    print(auth_url)
    print("=" * 72 + "\n", flush=True)
    try:
        webbrowser.open(auth_url)
    except Exception:
        pass

    for _ in range(600):
        if "code" in _holder:
            break
        time.sleep(1)
    server.server_close()

    if not _holder.get("code"):
        print("Khong nhan duoc xac thuc. error =", _holder.get("error"))
        return 1

    tok = requests.post(TOKEN_URI, data={
        "code": _holder["code"],
        "client_id": client_id,
        "client_secret": client_secret,
        "redirect_uri": redirect_uri,
        "grant_type": "authorization_code",
    }, timeout=60).json()

    if "refresh_token" not in tok:
        print("Phan hoi khong co refresh_token:", json.dumps(tok)[:400])
        return 1

    OUT.write_text(json.dumps({
        "_note": "Quyen doc kho bao cao Play (GCS) bang tai khoan nguoi. KHONG commit.",
        "client_id": client_id,
        "client_secret": client_secret,
        "refresh_token": tok["refresh_token"],
        "scope": SCOPE,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK — da luu quyen vao {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
