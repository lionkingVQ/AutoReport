"""Doc cac truong ngay trong __NEXT_DATA__ cua Linktree didiplums (createdAt/updatedAt cua tai khoan va tung link)."""
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

d = json.loads((W.PAGES / "linktree_didiplums__next_data.json").read_text(encoding="utf-8"))
pp = d["props"]["pageProps"]
acc = pp["account"]


def fmt(v):
    if isinstance(v, (int, float)) and v > 1e9:
        return dt.datetime.fromtimestamp(v / (1000 if v > 1e12 else 1), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return v


print("account:", {k: fmt(acc.get(k)) for k in ("createdAt", "updatedAt", "pageTitle", "description", "isActive", "status", "contentWarning")})
print("pageProps keys:", list(pp.keys()))
for L in pp.get("links", []):
    keys = sorted(L.keys())
    print(L.get("position"), L.get("type"), "|", L.get("title"), "| created:", fmt(L.get("createdAt")), "| modified:", fmt(L.get("modifiedAt") or L.get("updatedAt")),
          "| scheduled:", L.get("scheduled"), "| locked:", L.get("locked"), "| badge:", L.get("badge"), "| url:", L.get("url"))
print("sample link keys:", sorted(pp["links"][0].keys()))
for k in ("socialLinks", "pageMeta", "hasConsentBanner", "isProfileVerified"):
    if k in pp:
        print(k, "=", json.dumps(pp[k], ensure_ascii=False)[:500])
