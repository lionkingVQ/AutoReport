"""v30: quet cac chunk JS cong khai cua web app (/app/login) tim chuoi ngay (2026-..), build id, version, release, de dau moc trien khai web app.
Chi doc tai nguyen tinh cong khai (khong goi API, khong dang nhap)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

r = vlib.fetch("https://getcolora.com/app/login", label="v30_login", ua="chrome126", tag="login", timeout=60)
t = r["text"]
chunks = sorted(set(re.findall(r'(/_next/static/[^"\'\s>]+\.(?:js|css))', t)))
print("chunks:", len(chunks))
res = {"read_utc": vlib.now_utc(), "chunks": {}, "date_strings": {}, "markers": {}}
seen_dates = {}
for c in chunks:
    rr = vlib.fetch("https://getcolora.com" + c, label="v30_chunk", ua="chrome126", save=False, timeout=60)
    body = rr["text"]
    res["chunks"][c] = {"status": rr["status"], "bytes": len(rr["content"]), "sha16": rr["sha"][:16], "lm": rr["headers"].get("Last-Modified", "")}
    for m in re.finditer(r"20(?:25|26)-\d{2}-\d{2}(?:T[0-9:.]+Z)?", body):
        seen_dates.setdefault(m.group(0), set()).add(c.split("/")[-1])
    for kw in ("buildId", "BUILD_ID", "NEXT_PUBLIC_", "sentry", "release", "appVersion", "APP_VERSION", "supabase", "firebase", "projectId", "adsbygoogle", "ca-pub-"):
        n = len(re.findall(kw, body, re.I))
        if n:
            res["markers"].setdefault(kw, 0)
            res["markers"][kw] += n
res["date_strings"] = {k: sorted(v) for k, v in sorted(seen_dates.items())}
print("date strings:", list(res["date_strings"].keys())[:30])
print("markers:", res["markers"])
# kiem 'turbopack' build manifest hint o html
bm = re.findall(r'"b":"([^"]+)"', t)[:3]
res["html_build_hint"] = bm
print("html build hint:", bm)
(vlib.VERIFY / "v30_webapp_bundle_dates.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
