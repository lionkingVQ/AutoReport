"""Read-only Google Play listing for com.eup.hanzii: open a temporary edit, list listings, delete the edit (nothing committed)."""
import json, os
from google.oauth2 import service_account
from google.auth.transport.requests import AuthorizedSession
ROOT = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main"
cred = service_account.Credentials.from_service_account_file(os.path.join(ROOT, "config", "svc-handy-platform.json"), scopes=["https://www.googleapis.com/auth/androidpublisher"])
s = AuthorizedSession(cred)
B = "https://androidpublisher.googleapis.com/androidpublisher/v3/applications/com.eup.hanzii"
e = s.post(f"{B}/edits"); e.raise_for_status(); eid = e.json()["id"]
try:
    det = s.get(f"{B}/edits/{eid}/details").json()
    lst = s.get(f"{B}/edits/{eid}/listings").json()
    imgs = {}
    for loc in ["vi-VN", "vi", "en-US"]:
        for t in ["phoneScreenshots", "featureGraphic", "sevenInchScreenshots", "tenInchScreenshots"]:
            r = s.get(f"{B}/edits/{eid}/listings/{loc}/{t}")
            if r.status_code == 200: imgs.setdefault(loc, {})[t] = len(r.json().get("images", []))
finally:
    s.delete(f"{B}/edits/{eid}")
out = {"details": det, "listings": lst.get("listings", []), "images": imgs}
dst = os.path.join(ROOT, "products", "HA", "Raw Data", "UA", "ASO", "Play Console", "Public", "play_listing_api_2026-11-23.json")
json.dump(out, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", det.get("defaultLanguage"), [l["language"] for l in out["listings"]], imgs)
