#!/usr/bin/env python3
"""Kiểm handle YouTube công khai (không đăng nhập) kèm handle giả ĐỐI CHỨNG.

Với mỗi handle: GET https://www.youtube.com/@<handle>, ghi mã HTTP, <title>, og:title, channelId, số
người đăng ký (nếu có trong trang). TỒN TẠI chỉ khi HTTP 200 VÀ nội dung khác handle giả.
Dùng: python -I -X utf8 yt_handle_probe.py --out <thư mục> handle1 handle2 ...
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

import requests

UA = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
    "Cookie": "CONSENT=YES+1; SOCS=CAI",
}


def probe(handle: str) -> dict:
    url = f"https://www.youtube.com/@{handle}"
    r = requests.get(url, headers=UA, timeout=40, allow_redirects=True)
    t = r.text
    res = {
        "handle": handle,
        "url": url,
        "http_status": r.status_code,
        "final_url": r.url,
        "body_len": len(t),
        "body_sha1": hashlib.sha1(t.encode("utf-8")).hexdigest(),
    }
    m = re.search(r"<title>(.*?)</title>", t, re.S)
    res["title"] = m.group(1).strip() if m else None
    m = re.search(r'<meta property="og:title" content="([^"]*)"', t)
    res["og_title"] = m.group(1) if m else None
    m = re.search(r'"channelId":"(UC[\w-]{22})"', t) or re.search(r'"externalId":"(UC[\w-]{22})"', t)
    res["channelId"] = m.group(1) if m else None
    m = re.search(r'"subscriberCountText":\{"simpleText":"([^"]+)"', t)
    res["subscriberCountText"] = m.group(1) if m else None
    m = re.search(r'<meta name="description" content="([^"]*)"', t)
    res["meta_description"] = (m.group(1)[:300] if m else None)
    return res


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("handles", nargs="+")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    allres = []
    for h in a.handles:
        try:
            res = probe(h)
        except Exception as exc:  # noqa: BLE001
            res = {"handle": h, "error": repr(exc)}
        allres.append(res)
        print(json.dumps(res, ensure_ascii=False), flush=True)
    (a.out / "yt_handle_probe_summary.json").write_text(
        json.dumps(allres, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
