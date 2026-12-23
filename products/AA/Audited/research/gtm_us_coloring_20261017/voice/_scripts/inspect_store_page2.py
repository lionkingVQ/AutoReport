import re, json, sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
D = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice/raw/store_pages")
f = sorted(D.glob("Lake_*"))[0]
h = f.read_text(encoding="utf-8")
m = re.search(r'<script type="application/json" id="serialized-server-data">(.*?)</script>', h, re.S)
j = json.loads(m.group(1))
data = j["data"]
print(type(data), (list(data[0].keys()) if isinstance(data, list) else list(data.keys())))
d0 = data[0] if isinstance(data, list) else data
print(list(d0.keys()))
dd = d0.get("data", d0)
print(list(dd.keys())[:20])
sm = dd.get("shelfMapping", {})
print("shelfMapping keys:", list(sm.keys()))
for k in ["topLockup", "description", "information", "mostRecentVersion", "productRatings"]:
    v = sm.get(k)
    s = json.dumps(v, ensure_ascii=False)
    print("\n==", k, len(s))
    print(s[:2500])
