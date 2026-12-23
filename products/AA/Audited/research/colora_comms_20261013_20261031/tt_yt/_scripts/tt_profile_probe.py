#!/usr/bin/env python3
"""Thăm dò hồ sơ TikTok công khai (không đăng nhập): lấy số follower/video/bio từ JSON nhúng của trang.

Dùng: python -I -X utf8 tt_profile_probe.py <handle> [<handle> ...] --out <thư mục>
Ghi mỗi handle một file JSON tóm tắt + bản thô của trang (đuôi .raw, để kiểm lại) vào --out.
Dùng cho: (1) hồ sơ @didiplums (kiểm số video), (2) handle của app + handle giả đối chứng (phát hiện WAF).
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
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}
SCRIPT_RE = re.compile(
    r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', re.S
)


def probe(handle: str, out: Path) -> dict:
    url = f"https://www.tiktok.com/@{handle}"
    r = requests.get(url, headers=UA, timeout=40, allow_redirects=True)
    body = r.text
    out.mkdir(parents=True, exist_ok=True)
    (out / f"tt_profile_{handle}.raw").write_text(body, encoding="utf-8")
    res = {
        "handle": handle,
        "url": url,
        "http_status": r.status_code,
        "final_url": r.url,
        "body_len": len(body),
        "body_sha1": hashlib.sha1(body.encode("utf-8")).hexdigest(),
    }
    m = SCRIPT_RE.search(body)
    if not m:
        res["json_found"] = False
        res["title"] = (re.search(r"<title[^>]*>(.*?)</title>", body, re.S) or [None, ""])[1][:200]
        return res
    res["json_found"] = True
    try:
        data = json.loads(m.group(1))
    except Exception as exc:  # noqa: BLE001
        res["json_error"] = repr(exc)
        return res
    scope = data.get("__DEFAULT_SCOPE__", {})
    res["scope_keys"] = list(scope.keys())
    ud = scope.get("webapp.user-detail", {})
    res["statusCode"] = ud.get("statusCode")
    res["statusMsg"] = ud.get("statusMsg")
    ui = ud.get("userInfo") or {}
    user = ui.get("user") or {}
    stats = ui.get("stats") or {}
    res["user"] = {
        k: user.get(k)
        for k in (
            "id", "uniqueId", "nickname", "signature", "verified", "privateAccount",
            "createTime", "region", "language", "bioLink", "commerceUserInfo", "secUid",
        )
    }
    res["stats"] = stats
    res["statsV2"] = ui.get("statsV2")
    return res


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("handles", nargs="+")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    allres = []
    for h in a.handles:
        try:
            res = probe(h, a.out)
        except Exception as exc:  # noqa: BLE001
            res = {"handle": h, "error": repr(exc)}
        allres.append(res)
        print(json.dumps(res, ensure_ascii=False)[:1500])
    (a.out / "tt_profile_probe_summary.json").write_text(
        json.dumps(allres, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
