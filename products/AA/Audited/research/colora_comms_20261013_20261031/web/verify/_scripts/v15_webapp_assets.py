"""v15: cac tai nguyen tinh cua web app (getcolora.com/app/login) -> header Last-Modified/ETag/Date de dau moc ngay ra mat/cap nhat.
Chi tai nguyen cong khai tai khong can dang nhap."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

out = {"read_utc": vlib.now_utc(), "pages": {}}
pages = ["https://getcolora.com/app/login", "https://getcolora.com/", "https://getcolora.com/support", "https://getcolora.com/u/colora"]
assets = {}
for p in pages:
    r = vlib.fetch(p, label="v15_page", ua="chrome126", tag="pg")
    links = vlib.links_of(r["text"], p)
    for l in links:
        u = l["url"]
        if re.search(r"getcolora\.com|cdn\.getcolora", u) and l["tag"] in ("script", "img", "source", "link") and not u.endswith("/"):
            assets.setdefault(u, p)
    # meta / inline: tim /assets/ trong chuoi
    for m in re.findall(r'(?:src|href)=["\'](/(?:assets|_next|static|brand)[^"\']+)', r["text"]):
        assets.setdefault("https://getcolora.com" + m, p)
    out["pages"][p] = {"status": r["status"], "bytes": len(r["content"])}
print("n assets", len(assets))
rows = []
for u, src in sorted(assets.items()):
    r = vlib.fetch(u, label="v15_asset", ua="chrome126", save=False, method="GET")
    h = r["headers"]
    row = {"url": u, "from": src, "status": r["status"], "bytes": len(r["content"]), "last_modified": h.get("Last-Modified", ""),
           "etag": h.get("ETag", ""), "cache": h.get("Cache-Control", ""), "ctype": h.get("Content-Type", ""), "age": h.get("Age", ""),
           "sha16": r["sha"][:16]}
    rows.append(row)
    print(row["status"], row["bytes"], row["last_modified"] or "-", "|", u[:110])
out["assets"] = rows
(vlib.VERIFY / "v15_webapp_assets.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
