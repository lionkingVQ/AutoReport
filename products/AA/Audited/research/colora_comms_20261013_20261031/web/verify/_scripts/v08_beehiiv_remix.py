"""v08: doc window.__remixContext cua trang chu + archive beehiiv de lay danh sach bai kem moi truong ngay (created_at, publish_date...),
thu endpoint ?_data= (Remix loader) cua chinh trang cong khai; so voi sitemap."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402


def remix_ctx(markup: str):
    m = re.search(r"window\.__remixContext\s*=\s*(\{.*?\});\s*</script>", markup, re.S)
    if not m:
        m = re.search(r"window\.__remixContext\s*=\s*(\{.*\})\s*;?", markup, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except Exception as e:  # noqa: BLE001
        return {"_parse_error": str(e)[:200]}


def walk(o, path="", out=None, depth=0):
    out = out if out is not None else []
    if depth > 14:
        return out
    if isinstance(o, dict):
        if "created_at" in o and ("slug" in o or "web_title" in o or "title" in o):
            out.append((path, o))
        for k, v in o.items():
            walk(v, f"{path}/{k}", out, depth + 1)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, f"{path}[{i}]", out, depth + 1)
    return out


res = {"read_utc": vlib.now_utc(), "pages": {}}
allposts = {}
for label, url in [("home", "https://didiplums.beehiiv.com/"), ("archive1", "https://didiplums.beehiiv.com/archive?page=1"),
                   ("archive2", "https://didiplums.beehiiv.com/archive?page=2"), ("archive5", "https://didiplums.beehiiv.com/archive?page=5"),
                   ("archive6", "https://didiplums.beehiiv.com/archive?page=6")]:
    r = vlib.fetch(url, label="v08_" + label, ua="chrome126", tag=label)
    ctx = remix_ctx(r["text"])
    info = {"status": r["status"], "bytes": len(r["content"]), "has_ctx": ctx is not None}
    if ctx:
        found = walk(ctx)
        info["n_post_like"] = len(found)
        for pth, o in found:
            slug = o.get("slug") or o.get("web_title") or o.get("title")
            allposts[str(slug)] = {k: o.get(k) for k in ("slug", "web_title", "title", "created_at", "publish_date", "published_at",
                                                         "updated_at", "status", "audience", "content_tags")
                                   if k in o}
        if found:
            info["sample_keys"] = sorted(found[0][1].keys())[:60]
    res["pages"][label] = info
    print(label, info.get("status"), info.get("bytes"), "ctx", info.get("has_ctx"), "posts", info.get("n_post_like"))

# thu endpoint loader Remix
for label, url in [("home_data", "https://didiplums.beehiiv.com/?_data=routes%2F_index"),
                   ("archive_data", "https://didiplums.beehiiv.com/archive?_data=routes%2Farchive"),
                   ("p_data", "https://didiplums.beehiiv.com/p/your-october-s-free-page-is-finally-here?_data=routes%2Fp.%24slug")]:
    r = vlib.fetch(url, label="v08_" + label, ua="chrome126", tag=label)
    res["pages"][label] = {"status": r["status"], "bytes": len(r["content"]), "ctype": r["headers"].get("Content-Type", ""),
                           "head": r["text"][:200]}
    print(label, r["status"], len(r["content"]), r["headers"].get("Content-Type", ""), r["text"][:120].replace("\n", " "))

res["posts_seen"] = allposts
rows = sorted(allposts.values(), key=lambda x: str(x.get("created_at")), reverse=True)
for p in rows[:20]:
    print(p.get("created_at"), "|", p.get("slug") or p.get("web_title"), "|", p.get("publish_date"), "|", p.get("status"))
(vlib.VERIFY / "v08_beehiiv_remix.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved; distinct posts:", len(allposts))
