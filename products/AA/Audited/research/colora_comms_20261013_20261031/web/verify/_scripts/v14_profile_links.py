"""v14: liet ke link + anh + script trong trang /u/colora va /u/didiplums da tai (v13) de tim bai/anh/api cong khai."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

for name in ("colora", "didiplums"):
    f = next((vlib.RAW / "site").glob(f"getcolora.com_u_{name}__chrome126__u_{name}__200.*"))
    t = f.read_text(encoding="utf-8", errors="replace")
    links = vlib.links_of(t, f"https://getcolora.com/u/{name}")
    print("==", name, f.name, len(t))
    for l in links:
        print("  ", l["tag"], l["url"][:140], "|", l["text"][:50])
    print("  --- inline JSON-ish markers:", [k for k in ("__next_f", "application/json", "dehydratedState", "posts", "createdAt", "created_at", "postCount", "followersCount") if k in t])
    for m in re.finditer(r"(createdAt|created_at|joinedAt|joined)[\"':\s]+([^,}\]]{5,40})", t):
        print("   date-like:", m.group(0)[:100])
        break
