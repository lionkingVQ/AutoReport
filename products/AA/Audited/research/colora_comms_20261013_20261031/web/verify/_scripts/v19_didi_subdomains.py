"""v19: cac subdomain cua didiplums.com tim thay qua Certificate Transparency (v18) ma agent thu thap chua kiem:
community / dl / checkout / 20pages / brgt / fluffytimes / fluffytales / familymoments / fluffytimes2 (+ www.20pages...).
Lay status, title, Last-Modified, co nhac Colora khong, link ngoai."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

out = {"read_utc": vlib.now_utc(), "sites": {}}
subs = ["community", "dl", "checkout", "20pages", "brgt", "fluffytimes", "fluffytales", "familymoments", "fluffytimes2", "newsletter", "colors"]
for s in subs:
    url = f"https://{s}.didiplums.com/"
    r = vlib.fetch(url, label="v19_sub", ua="chrome126", tag="sub", timeout=40)
    info = {"status": r["status"], "bytes": len(r["content"]), "final_url": r["final_url"], "error": r["error"],
            "last_modified": r["headers"].get("Last-Modified", ""), "etag": r["headers"].get("ETag", ""), "server": r["headers"].get("Server", ""),
            "date": r["headers"].get("Date", "")}
    if r["status"] == 200:
        t = r["text"]
        title = re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I)
        info["title"] = re.sub(r"\s+", " ", title.group(1)).strip()[:120] if title else None
        txt = vlib.html_text(t)
        info["colora_mentions_text"] = len(re.findall(r"\bcolora\b", txt, re.I))
        info["colora_mentions_html"] = len(re.findall(r"\bcolora\b", t, re.I))
        hosts = sorted({re.sub(r"^https?://([^/]+).*", r"\1", l["url"]) for l in vlib.links_of(t, url) if l["url"].startswith("http")})
        info["hosts"] = hosts[:30]
        info["text_head"] = re.sub(r"\s+", " ", txt)[:300]
        lm = re.findall(r'(?:dateModified|datePublished|article:modified_time|og:updated_time)["\s:=]+["\']?([0-9T:\-\.Z+]{10,30})', t)
        info["doc_dates"] = lm[:6]
    out["sites"][s] = info
    print(s, info["status"], info.get("title"), "| LM:", info["last_modified"] or "-", "| colora:", info.get("colora_mentions_text"), info.get("colora_mentions_html"), "|", info["error"][:80])
(vlib.VERIFY / "v19_didi_subdomains.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
