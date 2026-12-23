"""Thu lai Common Crawl index cho getcolora.com (domain match) o cac dot thu thap 2026 moi nhat; moi dot toi da 2 lan thu."""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

out = {"collected_utc": W.now_utc(), "tries": []}
for cid in ("CC-MAIN-2026-43", "CC-MAIN-2026-39", "CC-MAIN-2026-34", "CC-MAIN-2026-30", "CC-MAIN-2026-25", "CC-MAIN-2026-21"):
    for attempt in (1, 2):
        url = f"https://index.commoncrawl.org/{cid}-index?url=getcolora.com&matchType=domain&output=json&limit=20"
        r = W.fetch(url, label="cc-retry", ua="chrome", timeout=120, save=False)
        rec = {"cid": cid, "attempt": attempt, "status": r["status"], "bytes": len(r["content"]), "error": r["error"], "head": r["text"][:600]}
        out["tries"].append(rec)
        print(cid, attempt, r["status"], len(r["content"]), r["error"][:100], "|", r["text"][:300].replace("\n", " "))
        if r["status"] in (200, 404):
            break
        time.sleep(8)
    time.sleep(3)
(W.WEB / "commoncrawl_retry.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
