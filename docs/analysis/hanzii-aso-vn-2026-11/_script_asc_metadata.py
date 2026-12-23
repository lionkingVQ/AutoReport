"""Read-only: Hanzii iOS metadata (all locales) from App Store Connect."""
import os, sys, json
ROOT = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main"
sys.path.insert(0, os.path.join(ROOT, "scripts"))
os.environ["PROJECT_CODE"] = "HA"
sys.argv = ["asc_pull.py", "--product", "HA", "--start", "2026-11-01"]
import asc_pull as A
kid, p8, iss = A.load_asc_cfg()
cl = A.Client(A.make_token(kid, p8, iss))
BASE = "https://api.appstoreconnect.apple.com/v1"
app = "1468400944"
out = {}
infos = cl.get_json(f"{BASE}/apps/{app}/appInfos")
for inf in infos["data"]:
    locs = cl.get_json(f"{BASE}/appInfos/{inf['id']}/appInfoLocalizations?limit=50")
    out.setdefault("appInfo", []).append({"state": inf["attributes"].get("appStoreState") or inf["attributes"].get("state"),
        "locs": {l["attributes"]["locale"]: {k: l["attributes"].get(k) for k in ["name", "subtitle"]} for l in locs["data"]}})
vers = cl.get_json(f"{BASE}/apps/{app}/appStoreVersions?filter[platform]=IOS&limit=5")
for v in vers["data"][:3]:
    a = v["attributes"]
    locs = cl.get_json(f"{BASE}/appStoreVersions/{v['id']}/appStoreVersionLocalizations?limit=50")
    out.setdefault("versions", []).append({"version": a.get("versionString"), "state": a.get("appStoreState"), "created": a.get("createdDate"),
        "locs": {l["attributes"]["locale"]: {k: l["attributes"].get(k) for k in ["keywords", "promotionalText", "description"]} | {"_id": l["id"]} for l in locs["data"]}})
# screenshots & previews count for live version vi locale
live = next((v for v in vers["data"] if v["attributes"].get("appStoreState") == "READY_FOR_SALE"), vers["data"][0])
locs = cl.get_json(f"{BASE}/appStoreVersions/{live['id']}/appStoreVersionLocalizations?limit=50")
for l in locs["data"]:
    if l["attributes"]["locale"] in ("vi", "en-US"):
        sets = cl.get_json(f"{BASE}/appStoreVersionLocalizations/{l['id']}/appScreenshotSets?limit=50")
        cnt = {}
        for s in sets["data"]:
            ss = cl.get_json(f"{BASE}/appScreenshotSets/{s['id']}/appScreenshots?limit=50")
            cnt[s["attributes"]["screenshotDisplayType"]] = len(ss["data"])
        pv = cl.get_json(f"{BASE}/appStoreVersionLocalizations/{l['id']}/appPreviewSets?limit=50")
        out.setdefault("media", {})[l["attributes"]["locale"]] = {"screenshots": cnt, "previewSets": len(pv["data"])}
# in-app events & custom product pages
try:
    ev = cl.get_json(f"{BASE}/apps/{app}/appEvents?limit=50")
    out["appEvents"] = [{"ref": e["attributes"].get("referenceName"), "state": e["attributes"].get("eventState"), "badge": e["attributes"].get("badge"),
                         "start": (e["attributes"].get("territorySchedules") or [{}])[0].get("eventStart")} for e in ev["data"]]
except SystemExit as e:
    out["appEvents"] = f"err {e}"
try:
    cpp = cl.get_json(f"{BASE}/apps/{app}/appCustomProductPages?limit=50")
    out["cpp"] = [{"name": c["attributes"].get("name"), "visible": c["attributes"].get("visible")} for c in cpp["data"]]
except SystemExit as e:
    out["cpp"] = f"err {e}"
dst = os.path.join(ROOT, "products", "HA", "Raw Data", "UA", "ASO", "App Store Connect", "Metadata")
os.makedirs(dst, exist_ok=True)
json.dump(out, open(os.path.join(dst, "HA_ios_metadata_2026-11-23.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", list(out.keys()))
