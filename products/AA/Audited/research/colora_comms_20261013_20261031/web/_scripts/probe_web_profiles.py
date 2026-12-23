"""Tham do trang cong khai cua web app getcolora.com: /u/<username>, /t/<tag>, /p/<id>, /og/u/... (AASA khai /p/* /u/* /t/*).
Chi lay cau truc + tai khoan chinh thuc/nguoi sang lap; KHONG luu ten/anh nguoi dung thuong.
Chay: python -X utf8 -I probe_web_profiles.py
"""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

B = "https://getcolora.com"
cands = ["/u/didiplums", "/u/colora", "/u/colora_app", "/u/getcolora", "/u/coloraapp", "/u/didi", "/u/colora.app",
         "/u/zzzcoloractrl8f3a2", "/t/colora", "/t/halloween", "/t/spooky", "/t/zzzcoloractrl8f3a2", "/p/zzzcoloractrl8f3a2",
         "/og/u/didiplums.png", "/explore", "/feed", "/app/feed", "/app/explore", "/app/challenges", "/challenges", "/sitemap-0.xml", "/sitemap-index.xml"]
out = {}
for p in cands:
    r = W.fetch(B + p, label="web-profile-probe", ua="chrome", timeout=45, tag="wp", save=True)
    t = r["text"]
    title = re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I)
    og = {m[0]: m[1][:200] for m in re.findall(r'<meta (?:property|name)="(og:title|og:description|description|og:image|robots)" content="([^"]*)"', t)}
    jl = re.findall(r'"@type"\s*:\s*"([A-Za-z]+)"', t)[:6]
    dates = re.findall(r'(?:datePublished|dateCreated|uploadDate)"\s*:\s*"([^"]+)"', t)[:5]
    out[p] = {"status": r["status"], "bytes": len(r["content"]), "final": r["final_url"], "title": title.group(1).strip()[:120] if title else None,
              "og": og, "jsonld_types": jl, "dates": dates, "ct": r["headers"].get("Content-Type", "")}
    print(f"{p:28} {r['status']} {len(r['content']):7} | {out[p]['title']} | og={json.dumps(og, ensure_ascii=False)[:260]} | ld={jl} | dates={dates}")
    time.sleep(0.5)
(W.WEB / "web_profiles_probe.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
