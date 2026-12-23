"""v21: /app/challenges, /app/t/<tag>, /app/feed: tra ve vo (shell) hay noi dung that? so voi control; doc title/meta/loading text. Khong dang nhap."""
import difflib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

out = {"read_utc": vlib.now_utc(), "pages": {}}
texts = {}
for p in ["/app/challenges", "/app/t/halloween", "/app/t/zzz-control-9d2f81", "/app/feed", "/app/u/colora", "/app/login", "/app"]:
    r = vlib.fetch("https://getcolora.com" + p, label="v21_shell", ua="chrome126", tag="sh", allow_redirects=False, timeout=40)
    t = r["text"]
    title = re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I)
    texts[p] = t
    info = {"status": r["status"], "bytes": len(r["content"]), "loc": r["headers"].get("Location", ""), "title": (title.group(1).strip() if title else None),
            "sha16": r["sha"][:16], "text_head": re.sub(r"\s+", " ", vlib.html_text(t))[:240]}
    out["pages"][p] = info
    print(p, r["status"], len(r["content"]), info["loc"][:70], "|", info["title"], "|", info["text_head"][:110])
base = texts["/app/t/zzz-control-9d2f81"].splitlines()
for p in ("/app/t/halloween", "/app/challenges"):
    d = [l for l in difflib.unified_diff(base, texts[p].splitlines(), "control", p, lineterm="", n=0) if not l.startswith(("---", "+++", "@@"))]
    out["pages"][p]["diff_vs_control_lines"] = len(d)
    out["pages"][p]["diff_sample"] = [x[:200] for x in d[:12]]
    print(p, "diff vs control lines:", len(d))
    for x in d[:8]:
        print("    ", x[:180])
(vlib.VERIFY / "v21_app_shell.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
