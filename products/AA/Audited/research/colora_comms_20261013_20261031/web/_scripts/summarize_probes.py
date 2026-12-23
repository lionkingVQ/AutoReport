"""Tom tat site_summary.json: phan bo status cua 104 duong dan thu + danh sach khac 404 + trang crawl duoc."""
import collections
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

d = json.loads((W.WEB / "site_summary.json").read_text(encoding="utf-8"))
paths = d["paths"]
cnt = collections.Counter(v["status"] for v in paths.values())
print("probe count:", len(paths), "status distribution:", dict(cnt))
print("NOT 404:")
for p, v in paths.items():
    if v["status"] != 404:
        print("  ", p, v["status"], v["bytes"], v["ct"], "same_as_control:", v["same_as_control"], "final:", v["final_url"], "hist:", v["history"])
print("404 with body size != 9 (non-standard):", [(p, v["bytes"]) for p, v in paths.items() if v["status"] == 404 and v["bytes"] != 9])
print("crawled:", d["crawled"])
print("control:", d["control"])
print("external hosts:", list(d["external"].keys()))
