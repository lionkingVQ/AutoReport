"""v13: tai lai /u/colora, /u/didiplums (so bai, follower), tim trong payload SSR co ID bai (/p/<id>), og tags, JSON; thu /p/<id> neu co.
Chi trang cong khai (khong dang nhap)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

out = {"read_utc": vlib.now_utc(), "profiles": {}}
for name in ("colora", "didiplums"):
    url = f"https://getcolora.com/u/{name}"
    r = vlib.fetch(url, label="v13_profile", ua="chrome126", tag=f"u_{name}")
    t = r["text"]
    info = {"status": r["status"], "bytes": len(t), "sha16": r["sha"][:16], "cache": r["headers"].get("Cache-Control", "")}
    txt = vlib.html_text(t)
    info["text_head"] = re.sub(r"\s+", " ", txt)[:600]
    info["posts_followers"] = re.findall(r"(\d[\d,\.]*[KkMm]?)\s*(posts|followers|following)", re.sub(r"\s+", " ", txt), re.I)
    for k in ("og:title", "og:description", "og:image", "og:url"):
        m = re.search(rf'property="{k}" content="([^"]*)"', t)
        info[k] = m.group(1) if m else None
    ids = sorted(set(re.findall(r"/p/([A-Za-z0-9_\-]{6,})", t)))
    info["p_ids_in_payload"] = ids[:40]
    info["next_flight_chunks"] = len(re.findall(r"self\.__next_f\.push", t))
    info["json_ld"] = [b[:300] for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)]
    # tim chuoi giong post id: 20+ ky tu hex/base62 trong payload
    cand = sorted(set(re.findall(r'"(?:postId|post_id|id)"\s*:\s*"([A-Za-z0-9_\-]{12,40})"', t)))
    info["id_like_strings"] = cand[:40]
    out["profiles"][name] = info
    print(name, r["status"], "posts/followers:", info["posts_followers"][:4], "p_ids:", len(ids), "id_like:", len(cand), "ldjson:", len(info["json_ld"]))
    print("   og:", info["og:title"], "|", info["og:description"])

# neu tim duoc ID bai thi thu mo /p/<id> (trang chia se cong khai)
tried = {}
for name, info in out["profiles"].items():
    for pid in (info["p_ids_in_payload"] + info["id_like_strings"])[:6]:
        if pid in tried:
            continue
        r = vlib.fetch(f"https://getcolora.com/p/{pid}", label="v13_post", ua="chrome126", tag="p")
        tried[pid] = {"status": r["status"], "bytes": len(r["content"]), "head": vlib.html_text(r["text"])[:300].replace("\n", " ")}
        print("p/", pid, r["status"], len(r["content"]))
out["p_tried"] = tried
(vlib.VERIFY / "v13_profiles.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
