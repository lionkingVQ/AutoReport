#!/usr/bin/env python3
"""Các lệnh một-lần của agent verify (kênh ig) đã chạy ngày 2026-11-03, gom lại dạng tái lập được (đường dẫn tương đối theo vị trí file).
Chỉ nguồn công khai, không đăng nhập, không đổi User-Agent, không vượt Cloudflare/CAPTCHA (gặp thì ghi nhận và dừng).

Lệnh con:
  wayback    Wayback availability + CDX cho hồ sơ IG và Linktree
  linktree   đọc lại linktr.ee/didiplums (thứ tự link, id, updatedAt)
  threads    Threads: hồ sơ @didiplums, @colora_app và 2 bài đăng chéo trong cửa sổ
  trackers   thử MỘT lần mỗi trang theo dõi bên thứ ba (bị Cloudflare chặn thì dừng)
  bing       Bing RSS: các truy vấn tìm bài IG của bên thứ ba
  comments   bình luận công khai bằng yt-dlp — CHỈ lưu nội dung/ngày/like, bỏ tác giả
Dùng:  python -X utf8 -I v_oneoff_probes.py <lệnh>
"""
from __future__ import annotations

import html
import json
import re
import subprocess
import sys
import time
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent


def find_repo(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "CLAUDE.md").exists() and (p / "config").is_dir():
            return p
    raise SystemExit("Không tìm thấy gốc repo.")


REPO = find_repo(HERE)
V = HERE.parent
SHOTS = REPO / "products/AA/scratchpad/colora-comms-20261103/media/ig/verify"
SHOTS.mkdir(parents=True, exist_ok=True)
YTDLP = REPO / "tools" / "bin" / "yt-dlp.exe"


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def cmd_wayback() -> None:
    import requests
    urls = [
        ("cdx exact colora_app", "https://web.archive.org/cdx/search/cdx?url=instagram.com/colora_app&output=json&limit=30"),
        ("avail colora_app", "https://archive.org/wayback/available?url=instagram.com/colora_app"),
        ("cdx linktree", "https://web.archive.org/cdx/search/cdx?url=linktr.ee/didiplums&output=json&limit=30&from=20260101"),
        ("avail linktree", "https://archive.org/wayback/available?url=linktr.ee/didiplums"),
    ]
    out = []
    for label, u in urls:
        try:
            r = requests.get(u, timeout=40)
            out.append({"label": label, "url": u, "http": r.status_code, "body_head": r.text[:300]})
        except Exception as exc:  # noqa: BLE001
            out.append({"label": label, "url": u, "error": repr(exc)[:300]})
        time.sleep(2)
    (V / "wayback_probe_20261103.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False)[:1500])


def cmd_linktree() -> None:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True)
        page = b.new_context(viewport={"width": 1280, "height": 1600}, locale="en-US", timezone_id="UTC").new_page()
        page.goto("https://linktr.ee/didiplums", wait_until="domcontentloaded", timeout=45000)
        try:
            page.wait_for_load_state("networkidle", timeout=15000)
        except Exception:
            pass
        time.sleep(2)
        nd = page.evaluate("() => { const s=document.getElementById('__NEXT_DATA__'); return s? s.textContent : '' }")
        j = json.loads(nd)
        acc = j["props"]["pageProps"].get("account", {})
        links = j["props"]["pageProps"].get("links") or []
        out = {"read_utc": now(), "updatedAt": acc.get("updatedAt"), "createdAt": acc.get("createdAt"),
               "links": [{"id": l.get("id"), "title": (l.get("title") or "")[:80], "type": l.get("type"), "position": l.get("position"), "url": (l.get("url") or "")[:120]} for l in links]}
        page.screenshot(path=str(SHOTS / "v_linktree_reread.png"), full_page=False)
        b.close()
    (V / "linktree_reread_20261103.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(out["updatedAt"], len(out["links"]))


def cmd_threads() -> None:
    from playwright.sync_api import sync_playwright
    targets = {"threads_didiplums": "https://www.threads.com/@didiplums", "threads_colora_app": "https://www.threads.com/@colora_app",
               "threads_fake": "https://www.threads.com/@qx_colora_v3m8t2",
               "thr_31oct": "https://www.threads.com/@didiplums/post/DfK06yjDmw1", "thr_21oct": "https://www.threads.com/@didiplums/post/DexSX1wER2-"}
    out = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True)
        page = b.new_context(viewport={"width": 1200, "height": 1500}, locale="en-US", timezone_id="UTC").new_page()
        for k, u in targets.items():
            rec = {"label": k, "url": u, "read_utc": now()}
            try:
                resp = page.goto(u, wait_until="domcontentloaded", timeout=45000)
                rec["status"] = resp.status if resp else None
                try:
                    page.wait_for_load_state("networkidle", timeout=12000)
                except Exception:
                    pass
                time.sleep(2)
                rec["final_url"] = page.url
                rec["title"] = page.title()
                rec["times"] = page.evaluate("() => Array.from(document.querySelectorAll('time')).map(t => ({dt:t.getAttribute('datetime'), text:(t.innerText||'')}))")[:6]
                rec["text"] = re.sub(r"[ \t]+", " ", page.evaluate("() => document.body ? document.body.innerText : ''"))[:1500]
            except Exception as exc:  # noqa: BLE001
                rec["error"] = repr(exc)[:300]
            out.append(rec)
            time.sleep(4)
        b.close()
    (V / "threads_oneoff_20261103.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print([(r["label"], r.get("status"), r.get("final_url")) for r in out])


def cmd_trackers() -> None:
    from playwright.sync_api import sync_playwright
    targets = {
        "socialblade_colora_app": "https://socialblade.com/instagram/user/colora_app",
        "socialblade_didiplums": "https://socialblade.com/instagram/user/didiplums",
        "picuki_colora_app": "https://www.picuki.com/profile/colora_app",
        "imginn_colora_app": "https://imginn.com/colora_app/",
        "trackalytics_colora_app": "https://www.trackalytics.com/instagram/profile/colora_app/",
        "hypeauditor_colora_app": "https://hypeauditor.com/instagram/colora_app/",
    }
    out = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True)
        page = b.new_context(viewport={"width": 1200, "height": 1200}, locale="en-US", timezone_id="UTC").new_page()
        for k, u in targets.items():
            rec = {"label": k, "url": u, "read_utc": now()}
            try:
                resp = page.goto(u, wait_until="domcontentloaded", timeout=40000)
                rec["status"] = resp.status if resp else None
                time.sleep(2)
                rec["final_url"] = page.url
                rec["title"] = page.title()
                rec["text"] = re.sub(r"\s+", " ", page.evaluate("() => document.body ? document.body.innerText : ''"))[:400]
            except Exception as exc:  # noqa: BLE001
                rec["error"] = repr(exc)[:300]
            out.append(rec)
            time.sleep(3)
        b.close()
    (V / "tracker_probe_20261103.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print([(r["label"], r.get("status"), (r.get("title") or "")[:40]) for r in out])


def cmd_bing() -> None:
    import requests
    qs = ["Colora (@colora_app) • Instagram photos and videos", "\"Colora\" \"@colora_app\" Followers Following Posts", "colora_app instagram followers",
          "Didi Plums (@didiplums) Instagram Followers Following Posts colora", "\"colora_app\" reel \"colora\" coloring app instagram",
          "didiplums instagram live october 2026", "colora app review creator tiktok instagram reel \"colora\" coloring app October 2026",
          "\"colora\" app \"didi plums\" review", "\"Colora\" \"coloring\" app influencer instagram \"ad\" \"#colora\""]
    out = []
    for q in qs:
        url = "https://www.bing.com/search?" + urllib.parse.urlencode({"q": q, "format": "rss", "count": 30})
        try:
            r = requests.get(url, timeout=40)
            for it in re.findall(r"<item>(.*?)</item>", r.text, re.S):
                t = re.sub(r"<.*?>", "", html.unescape((re.search(r"<title>(.*?)</title>", it, re.S) or [None, ""])[1])).strip()
                l = html.unescape((re.search(r"<link>(.*?)</link>", it, re.S) or [None, ""])[1]).strip()
                d = re.sub(r"<.*?>", "", html.unescape((re.search(r"<description>(.*?)</description>", it, re.S) or [None, ""])[1])).strip()
                out.append({"q": q, "title": t, "url": l, "snippet": d[:300]})
        except Exception as exc:  # noqa: BLE001
            out.append({"q": q, "error": repr(exc)[:300]})
        time.sleep(3)
    (V / "bing_rss_oneoff_20261103.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    hits = [x for x in out if re.search(r"colora\b|didi\s*plums|didiplums", (x.get("title", "") + " " + x.get("snippet", "") + " " + x.get("url", "")), re.I)]
    print(len(out), "kết quả;", len(hits), "có nhắc Colora/Didi")


def cmd_comments() -> None:
    urls = {"ig-02": "https://www.instagram.com/reel/Dew0NRcK7Ug/", "ig-03": "https://www.instagram.com/reel/DexSQiLOIVH/",
            "ig-04": "https://www.instagram.com/reel/DfK0wrtuCTv/", "ig-01": "https://www.instagram.com/reel/DefUMnNCkR3/",
            "ig-05": "https://www.instagram.com/reel/Dd4R6nMKhhi/", "ig-07": "https://www.instagram.com/reel/DdWdiLCqkQJ/",
            "ig-06": "https://www.instagram.com/reel/DdsHUK-K9Ba/"}
    out = {}
    for label, url in urls.items():
        p = subprocess.run([str(YTDLP), "--skip-download", "--dump-single-json", "--no-warnings", "--write-comments", url],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=240)
        if p.returncode != 0:
            out[label] = {"error": (p.stderr or "")[-300:]}
            continue
        d = json.loads(p.stdout)
        rows = []
        for c in d.get("comments") or []:
            ts = c.get("timestamp")
            rows.append({"date": datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%d") if ts else None,
                         "likes": c.get("like_count"), "text": (c.get("text") or "")[:200]})
        out[label] = {"comment_count_field": d.get("comment_count"), "fetched": len(rows), "comments": rows}
    (V / "comments_text_only_oneoff_20261103.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print({k: (v.get("fetched") if isinstance(v, dict) else None) for k, v in out.items()})


COMMANDS = {"wayback": cmd_wayback, "linktree": cmd_linktree, "threads": cmd_threads, "trackers": cmd_trackers, "bing": cmd_bing, "comments": cmd_comments}

if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print(__doc__)
        raise SystemExit(0)
    COMMANDS[sys.argv[1]]()
