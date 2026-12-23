#!/usr/bin/env python3
"""One-off: re-consent OAuth to add Google Tasks scope alongside Calendar, then create 2 tasks."""
import json, sys, threading, time, webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse
from urllib.request import Request, urlopen

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
CLIENT = json.loads((ROOT / "config/gcal-oauth-client.json").read_text(encoding="utf-8"))
CREDS_PATH = ROOT / "config/gcal-personal-credentials.json"

SCOPES = ["https://www.googleapis.com/auth/calendar", "https://www.googleapis.com/auth/tasks"]
REDIRECT = CLIENT["redirect_uri"]

class H(BaseHTTPRequestHandler):
    result = {}
    def do_GET(self):
        p = urlparse(self.path)
        if p.path == "/callback":
            H.result = {k: v[0] for k, v in parse_qs(p.query).items()}
            self.send_response(200); self.end_headers()
            self.wfile.write(b"<h2>OK, quay lai terminal.</h2>")
    def log_message(self, *a): pass

params = {"client_id": CLIENT["client_id"], "redirect_uri": REDIRECT, "response_type": "code",
          "scope": " ".join(SCOPES), "access_type": "offline", "prompt": "consent"}
auth = "https://accounts.google.com/o/oauth2/v2/auth?" + urlencode(params)
port = urlparse(REDIRECT).port
srv = HTTPServer(("127.0.0.1", port), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
print("Mo browser -> chon buingocanh26092001 -> Allow")
webbrowser.open(auth)
deadline = time.time() + 300
while not H.result and time.time() < deadline:
    time.sleep(0.4)
srv.shutdown()
if "code" not in H.result:
    raise SystemExit(f"Fail: {H.result}")

body = urlencode({"code": H.result["code"], "client_id": CLIENT["client_id"],
                  "client_secret": CLIENT["client_secret"], "redirect_uri": REDIRECT,
                  "grant_type": "authorization_code"}).encode()
tok = json.loads(urlopen(Request(CLIENT["token_uri"], data=body)).read())
if "refresh_token" not in tok:
    raise SystemExit("No refresh_token")

CREDS_PATH.write_text(json.dumps({
    "client_id": CLIENT["client_id"], "client_secret": CLIENT["client_secret"],
    "redirect_uri": REDIRECT, "scopes": SCOPES, "token_uri": CLIENT["token_uri"],
    "refresh_token": tok["refresh_token"],
}, indent=2) + "\n", encoding="utf-8")
print("Saved credentials with tasks scope.")

# Create 2 tasks
access = tok["access_token"]
def api(method, url, data=None):
    req = Request(url, method=method,
                  data=json.dumps(data).encode() if data else None,
                  headers={"Authorization": "Bearer " + access, "Content-Type": "application/json"})
    return json.loads(urlopen(req).read())

tasks = [
    {"title": "Content sale", "due": "2026-07-13T00:00:00.000Z"},
    {"title": "Báo cáo ĐTCT", "due": "2026-07-14T00:00:00.000Z"},
]
for t in tasks:
    r = api("POST", "https://tasks.googleapis.com/tasks/v1/lists/@default/tasks", t)
    print("created task:", r.get("title"), "| due:", r.get("due"))
