"""Dot 2 thu duong dan getcolora.com: /legal/*, an toan tre em, huong dan cong dong, thanh toan, bao cao, sitemap dang khac."""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

B = "https://getcolora.com"
paths = ["legal/community", "legal/guidelines", "legal/acceptable-use", "legal/child-safety", "legal/csae", "legal/subscription",
         "legal/subscriptions", "legal/refund", "legal/refunds", "legal/eula", "legal/ads", "legal/advertising", "legal/ccpa", "legal/gdpr",
         "legal/cookie-policy", "legal/accessibility", "legal/copyright", "legal/report", "legal/dmca/report", "legal/dmca/counter-notice",
         "child-safety", "csae", "safety", "security", "trust", "sitemap", "sitemap.txt", "robots", "support/", "support/ios", "support/android",
         "support/buddy", "support/challenges", "support/palette", "support/premium", "privacy-policy", "terms-of-service", "tos", "eula",
         "delete", "delete-account", "account/delete", "unsubscribe", "newsletter/unsubscribe", "api/newsletter/subscribe", "api/v1", "api",
         "manifest.webmanifest", "service-worker.js", "sw.js", "brand/app-icon.png", "assets/colora-splash.png", "assets/colora-intro.mp4",
         "assets/colora-header-logo.png", "assets/", "brand/", "download/ios", "download/android", "get", "go/ios", "invite/test", "i/test", "s/test",
         "dl/test", "link/test", "r/test", "promo/test", "challenge/test", "challenges/halloween", "events/halloween", "p/test", "u/colora/posts"]
out = {}
for p in paths:
    r = W.fetch(f"{B}/{p}", label="probe2", ua="chrome", timeout=45, save=False)
    out[p] = {"status": r["status"], "bytes": len(r["content"]), "ct": r["headers"].get("Content-Type", ""), "final": r["final_url"], "hist": r["history"]}
    if r["status"] != 404 or len(r["content"]) != 9:
        print(f"  {p:34} {r['status']} {len(r['content']):7} {r['headers'].get('Content-Type', '')[:30]} hist={r['history']} final={r['final_url']}")
    time.sleep(0.25)
import collections
print("distribution:", dict(collections.Counter((v["status"], v["bytes"] == 9) for v in out.values())))
(W.WEB / "probe_paths2.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
