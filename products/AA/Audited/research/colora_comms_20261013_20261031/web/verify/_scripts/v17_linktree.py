"""v17: Linktree didiplums — tai lai (__NEXT_DATA__), liet ke link + updatedAt, so voi ban cua agent thu thap;
Wayback CDX cho linktr.ee/didiplums de tim ban chup TRONG cua so (duong doc lap)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

out = {"read_utc": vlib.now_utc()}
r = vlib.fetch("https://linktr.ee/didiplums", label="v17_linktree", ua="chrome126", tag="lt")
t = r["text"]
m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', t, re.S)
out["status"] = r["status"]
if m:
    j = json.loads(m.group(1))
    props = j["props"]["pageProps"]
    acct = props.get("account", {})
    out["updatedAt"] = acct.get("updatedAt")
    out["account_keys"] = sorted(acct.keys())[:40]
    links = props.get("links", []) or acct.get("links", []) or []
    out["n_links"] = len(links)
    out["links"] = [{"i": l.get("position", i), "title": l.get("title"), "url": (l.get("url") or "")[:200], "type": l.get("type"),
                     "locked": l.get("locked"), "id": l.get("id")} for i, l in enumerate(links)]
    out["socialLinks"] = [{"type": s.get("type"), "url": s.get("url")} for s in props.get("socialLinks", [])]
    for k in ("pageTitle", "description"):
        out[k] = acct.get(k) or props.get(k)
    print("updatedAt", out["updatedAt"], "n_links", out["n_links"])
    for l in out["links"]:
        print("  ", l["i"], l["type"], "|", l["title"], "|", l["url"][:110])
    print("social:", out["socialLinks"])
prev_path = vlib.WEB / "pages" / "linktree_didiplums__next_data.json"
try:
    pj = json.loads(prev_path.read_text(encoding="utf-8"))
    pprops = pj["props"]["pageProps"]
    prev_links = [(l.get("title"), l.get("url")) for l in pprops.get("links", [])]
    now_links = [(l["title"], l["url"]) for l in out.get("links", [])]
    out["same_links_as_collector"] = [a[0] for a in prev_links] == [a[0] for a in now_links]
    out["collector_updatedAt"] = pprops.get("account", {}).get("updatedAt")
    print("same titles as collector:", out["same_links_as_collector"], "collector updatedAt:", out["collector_updatedAt"])
except Exception as e:  # noqa: BLE001
    out["compare_error"] = str(e)[:200]
    print("compare error", e)

# Wayback CDX cho Linktree + cac URL web khac cua nhom
cdx = {}
for target in ("linktr.ee/didiplums", "didiplums.beehiiv.com/*", "www.didiplums.com/*", "newsletter.didiplums.com/*", "getcolora.com/*",
               "www.facebook.com/didiplums", "linktr.ee/didiplums/*"):
    url = (f"https://web.archive.org/cdx/search/cdx?url={target}&output=json&from=20261012&to=20261103&limit=300"
           f"&fl=timestamp,original,statuscode,digest&collapse=timestamp:8")
    rr = vlib.fetch(url, label="v17_cdx", ua="chrome126", tag="cdx", save=False)
    body = rr["text"]
    try:
        rowsj = json.loads(body) if body.strip().startswith("[") else []
    except Exception:
        rowsj = []
    cdx[target] = {"status": rr["status"], "n_rows": max(0, len(rowsj) - 1), "rows": rowsj[1:80], "body_head": body[:200]}
    print("CDX", target, rr["status"], "rows:", max(0, len(rowsj) - 1), "first/last:", (rowsj[1][:2] if len(rowsj) > 1 else None),
          (rowsj[-1][:2] if len(rowsj) > 1 else None))
out["wayback_cdx_2026_10_to_11"] = cdx
(vlib.VERIFY / "v17_linktree.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
