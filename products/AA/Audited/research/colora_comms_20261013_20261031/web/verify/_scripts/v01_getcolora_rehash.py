"""v01: tai lai cac trang getcolora.com bang UA cua agent thu thap (chrome126 + Accept-Language) va bang UA khac,
so hash voi page_hashes.json; diff cac bien the cua trang chu."""
import difflib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

prev = json.load(open(vlib.WEB / "page_hashes.json", encoding="utf-8"))["pages"]
res = {"read_utc": vlib.now_utc(), "pages": {}, "variants": {}}

paths = ["/", "/support", "/legal/privacy", "/legal/terms", "/legal/cookies", "/legal/dmca", "/app/login",
         "/robots.txt", "/ads.txt", "/app-ads.txt", "/.well-known/apple-app-site-association",
         "/.well-known/assetlinks.json"]
for p in paths:
    r = vlib.fetch("https://getcolora.com" + p, label="v01_rehash", ua="chrome126", tag="rh")
    old = prev.get(p, {})
    res["pages"][p] = {
        "status": r["status"], "bytes": len(r["content"]), "sha16_now": r["sha"][:16],
        "sha16_collector": old.get("sha2"), "bytes_collector": old.get("bytes"),
        "same_hash": r["sha"][:16] == old.get("sha2"), "last_modified": r["headers"].get("Last-Modified", ""),
        "etag": r["headers"].get("ETag", ""),
    }
    print(p, r["status"], len(r["content"]), r["sha"][:16], "same" if r["sha"][:16] == old.get("sha2") else "DIFF")

# bien the trang chu
variants = {
    "chrome126_lang": dict(ua="chrome126", accept_lang=True),
    "chrome126_nolang": dict(ua="chrome126", accept_lang=False),
    "chrome130_lang": dict(ua="chrome130", accept_lang=True),
    "chrome130_nolang": dict(ua="chrome130", accept_lang=False),
    "curl": dict(ua="curl", accept_lang=False),
    "iphone": dict(ua="iphone", accept_lang=True),
    "android": dict(ua="android", accept_lang=True),
}
texts = {}
for k, kw in variants.items():
    r = vlib.fetch("https://getcolora.com/", label="v01_variant_" + k, tag="var_" + k, **kw)
    texts[k] = r["text"]
    res["variants"][k] = {"status": r["status"], "bytes": len(r["content"]), "sha16": r["sha"][:16]}
    print("variant", k, r["status"], len(r["content"]), r["sha"][:16])

base = texts["chrome126_lang"].splitlines()
for k in texts:
    if k == "chrome126_lang":
        continue
    d = [l for l in difflib.unified_diff(base, texts[k].splitlines(), "chrome126_lang", k, lineterm="", n=0)
         if not l.startswith(("---", "+++", "@@"))]
    res["variants"][k]["diff_vs_chrome126_lang_lines"] = len(d)
    res["variants"][k]["diff_sample"] = [x[:220] for x in d[:14]]

(vlib.VERIFY / "v01_getcolora_rehash.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
