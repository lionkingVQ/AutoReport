"""Minimal Google Play (US, en) check: title, installs, IAP price range per item, trial sentence. Secondary source."""
import html, json, os, re, subprocess, sys, time

BASE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT = os.path.join(BASE, "raw", "play")
os.makedirs(OUT, exist_ok=True)
PK = {
    "Color Pop": "com.mwm.procolor", "Zen Color": "happy.paint.color.coloring.number",
    "Pixel Art (Easybrain)": "com.europosit.pixelcoloring", "Paint by Number (Oakever)": "com.paint.bynumber",
    "Recolor": "com.sumoing.recolor", "Colorfy": "com.fungames.colorfy", "Happy Color": "com.coloring.color.number",
    "Finch": "com.finch.finch", "Calm": "com.calm.android", "Headspace": "com.getsomeheadspace.android",
    "Cozy Home": "com.abovegames.coloringcozyhome", "Color Goods": "com.coloringgames.colorbook",
}
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
rows = []
for app, pkg in PK.items():
    dest = os.path.join(OUT, f"{pkg}.page.txt")
    r = subprocess.run(["curl", "-s", "--compressed", "-m", "40", "-L", "-A", UA, "-o", dest, "-w", "%{http_code}",
                        f"https://play.google.com/store/apps/details?id={pkg}&hl=en&gl=US"], capture_output=True, text=True)
    code = r.stdout.strip()
    rec = {"app": app, "package": pkg, "http": code}
    if code == "200":
        h = open(dest, encoding="utf-8", errors="replace").read()
        t = re.search(r"<title[^>]*>(.*?)</title>", h, re.S)
        rec["title"] = html.unescape(t.group(1)).strip()[:90] if t else None
        rec["installs"] = (re.findall(r"(\d[\d,.]*[KMB]\+)", h) or [None])[0]
        rec["iap_range"] = sorted(set(re.findall(r"\$[\d.,]+\s*-\s*\$[\d.,]+\s*per item", h)))[:3]
        txt = re.sub(r"<script.*?</script>|<style.*?</style>", " ", h, flags=re.S | re.I)
        txt = html.unescape(re.sub(r"<[^>]+>", "\n", txt))
        lines = [re.sub(r"\s+", " ", l).strip() for l in txt.split("\n")]
        rec["trial_lines"] = [l[:200] for l in lines if re.search(r"free trial|% off|days? free|auto-?renew", l, re.I)][:3]
    rows.append(rec)
    print(json.dumps(rec, ensure_ascii=False))
    time.sleep(2)
json.dump(rows, open(os.path.join(OUT, "play_summary.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
