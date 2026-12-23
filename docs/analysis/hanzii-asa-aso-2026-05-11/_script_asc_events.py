"""Read-only: Hanzii In-App Events with schedules + Custom Product Pages (App Store Connect)."""
import os, sys, json
ROOT = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main"
sys.path.insert(0, os.path.join(ROOT, "scripts")); os.environ["PROJECT_CODE"] = "HA"
sys.argv = ["asc_pull.py", "--product", "HA", "--start", "2026-11-01"]
import asc_pull as A
kid, p8, iss = A.load_asc_cfg(); cl = A.Client(A.make_token(kid, p8, iss))
B = "https://api.appstoreconnect.apple.com/v1"
ev = cl.get_json(f"{B}/apps/1468400944/appEvents?limit=200")
rows = []
for e in ev["data"]:
    a = e["attributes"]
    for t in (a.get("territorySchedules") or []):
        rows.append({"ref": a.get("referenceName"), "badge": a.get("badge"), "state": a.get("eventState"), "priority": a.get("priority"), "purpose": a.get("purpose"),
                     "territories": ",".join(t.get("territories", [])[:12]) + ("…" if len(t.get("territories", [])) > 12 else ""), "n_terr": len(t.get("territories", [])),
                     "publish": t.get("publishStart"), "start": t.get("eventStart"), "end": t.get("eventEnd")})
cpp = cl.get_json(f"{B}/apps/1468400944/appCustomProductPages?limit=200")
cp = [{"name": c["attributes"].get("name"), "visible": c["attributes"].get("visible"), "url": c["attributes"].get("url")} for c in cpp["data"]]
dst = os.path.join(ROOT, "products/HA/Raw Data/UA/ASO/App Store Connect/Metadata/HA_ios_events_cpp_2026-11-30.json")
json.dump({"events": rows, "cpp": cp}, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(rows), len(cp))
