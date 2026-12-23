#!/usr/bin/env python3
"""Don dep du lieu ca nhan truoc khi ban giao (luat: khong luu ten/anh/username cua nguoi dung thuong).

Lam gi:
  1. Reddit RSS XML: bo the <author>, thay /u/<ten> bang /u/[user].
  2. JSON tho cua Arctic Shift: bo moi khoa author*.
  3. Van ban ket qua tim kiem Reddit (pw/reddit/*.txt) + CSV reddit_pw_hits.csv: thay dong ten nguoi dung bang [user].
  4. Xoa anh chup co ten nguoi dung / noi dung nguoi dung thuong (pw/reddit/*.png, pw/reddit_threads/*.png, pw/social/*.png,
     reddit_images/, anh Reddit search trong loginwalls/) va ban sao trang App Store co review (giu lai ban trich khong co review).
  5. Xoa 2 file trung gian gay nhieu (hn_hits.csv, site_search_probe.csv).
Chay: python sanitize_media.py   (chay lai nhieu lan van an toan)
"""
from __future__ import annotations

import csv
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EARNED = HERE.parent
AA = EARNED.parents[3]
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned"
sys.stdout.reconfigure(encoding="utf-8")

USER_RE = re.compile(r"/(?:u|user)/[A-Za-z0-9_\-]{3,32}")


def redact_lines(text: str) -> str:
    lines = text.split("\n")
    out = []
    for k, ln in enumerate(lines):
        if re.fullmatch(r"[A-Za-z0-9_\-]{3,24}", ln.strip() or "-") and k + 1 < len(lines) and lines[k + 1].strip() == "·" and k > 2:
            out.append("[user]")
        else:
            out.append(ln)
    return "\n".join(out)


def strip_author(o):
    if isinstance(o, dict):
        return {k: strip_author(v) for k, v in o.items() if not k.startswith("author")}
    if isinstance(o, list):
        return [strip_author(v) for v in o]
    return o


def main() -> None:
    n = {"rss": 0, "json": 0, "txt": 0, "del": 0}
    for fn in (MEDIA / "reddit_rss").glob("*.xml"):
        t = fn.read_text(encoding="utf-8", errors="replace")
        t2 = re.sub(r"<author>.*?</author>", "", t, flags=re.S)
        t2 = USER_RE.sub("/u/[user]", t2)
        t2 = re.sub(r"https://www\.reddit\.com/user/\[user\]|https://www\.reddit\.com/user/[A-Za-z0-9_\-]+", "https://www.reddit.com/user/[user]", t2)
        if t2 != t:
            fn.write_text(t2, encoding="utf-8")
            n["rss"] += 1
    for fn in MEDIA.glob("reddit_arctic*_raw.json"):
        j = json.loads(fn.read_text(encoding="utf-8"))
        fn.write_text(json.dumps(strip_author(j), ensure_ascii=False), encoding="utf-8")
        n["json"] += 1
    for fn in (MEDIA / "pw" / "reddit").glob("*.txt"):
        t = fn.read_text(encoding="utf-8")
        t2 = redact_lines(t)
        if t2 != t:
            fn.write_text(t2, encoding="utf-8")
            n["txt"] += 1
    for fn in (MEDIA / "pw" / "loginwalls").glob("*reddit*.txt"):
        t = fn.read_text(encoding="utf-8")
        t2 = redact_lines(t)
        if t2 != t:
            fn.write_text(t2, encoding="utf-8")
            n["txt"] += 1
    p = EARNED / "reddit_pw_hits.csv"
    if p.exists():
        rows = list(csv.DictReader(p.open(encoding="utf-8-sig")))
        for r in rows:
            r["text"] = redact_lines(r["text"])
        with p.open("w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    # xoa anh / thu muc co du lieu nguoi dung thuong
    kill = []
    kill += list((MEDIA / "pw" / "reddit").glob("*.png"))
    kill += list((MEDIA / "pw" / "reddit_threads").glob("*.png"))
    kill += list((MEDIA / "pw" / "social").glob("*.png"))
    kill += list((MEDIA / "pw" / "social").glob("*tumblr*.txt"))
    kill += list((MEDIA / "pw" / "loginwalls").glob("*reddit*.png"))
    kill += [MEDIA / "reddit_images", MEDIA / "pinterest_search_colora_app.html"]
    # trang App Store co review kem ten nguoi dung -> giu ban trich khong co review
    app_txt = MEDIA / "pages" / "appstore_us_6755427681.txt"
    if app_txt.exists():
        t = app_txt.read_text(encoding="utf-8")
        keep = []
        for ln in t.split("\n"):
            if re.search(r"not affiliated|Ratings|out of 5|Version History|^\s*1\.0\.\d+\s|Ohuhu alcohol|In-App Purchases|Premium", ln):
                keep.append(ln.strip())
        (MEDIA / "pages" / "appstore_us_6755427681_extract_no_reviews.txt").write_text(
            "Trich tu trang apps.apple.com/us/app/colora-adult-coloring-book/id6755427681, doc 2026-11-03 (bo phan review cua nguoi dung)\n" + "\n".join(keep[:80]),
            encoding="utf-8",
        )
        kill += [app_txt, MEDIA / "pages" / "appstore_us_6755427681.html"]
    kill += [EARNED / "hn_hits.csv", EARNED / "site_search_probe.csv"]
    for k in kill:
        if k.is_dir():
            shutil.rmtree(k, ignore_errors=True)
            n["del"] += 1
        elif k.exists():
            k.unlink()
            n["del"] += 1
    print("sanitize done:", n)


if __name__ == "__main__":
    main()
