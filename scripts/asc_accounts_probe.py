#!/usr/bin/env python3
"""App Store Connect — soi SỐNG từng nhà Apple khai ở config/asc-accounts.json (chỉ đọc).

Vì sao có: thẻ truy cập (`data_access.py`) chỉ kiểm chìa CÓ TRÊN ĐĨA, không kiểm Apple còn chấp nhận
chìa đó không. Chìa bị thu hồi vẫn hiện "NỐI · có trên máy" cho tới khi có người gọi thử và gặp 401.
Chạy lệnh này TRƯỚC khi kết luận "ASC của sản phẩm X dùng được/không dùng được".

Mỗi nhà: ký JWT đúng kiểu (individual ký `sub:"user"`, team ký `iss`), gọi GET /v1/apps, in OK + số app
hoặc mã lỗi. Thoát mã 1 nếu có nhà không đọc được.

  python scripts/asc_accounts_probe.py                 # mọi nhà
  python scripts/asc_accounts_probe.py --account apple-2
  python scripts/asc_accounts_probe.py --apps          # liệt kê cả mã app của từng nhà
"""
import argparse
import json
import sys
import time
from pathlib import Path

import jwt
import requests

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.appstoreconnect.apple.com/v1/apps"


def probe(acc):
    key = ROOT / acc["p8Path"]
    if not key.exists():
        return None, f"thiếu file chìa {acc['p8Path']}", []
    claims = {"iat": int(time.time()), "exp": int(time.time()) + 900, "aud": "appstoreconnect-v1"}
    if acc.get("keyType") == "team":
        claims["iss"] = acc["issuerId"]
    else:
        claims["sub"] = "user"
    tok = jwt.encode(claims, key.read_text(), algorithm="ES256", headers={"kid": acc["keyId"], "typ": "JWT"})
    apps, url = [], API + "?limit=200&fields[apps]=name,bundleId"
    while url:
        r = requests.get(url, headers={"Authorization": "Bearer " + tok}, timeout=60)
        if r.status_code != 200:
            code = (r.json().get("errors") or [{}])[0].get("code", "") if r.headers.get("content-type", "").startswith("application/json") else ""
            return r.status_code, code, []
        body = r.json()
        apps += [(a["id"], a["attributes"]["name"], a["attributes"]["bundleId"]) for a in body["data"]]
        url = body.get("links", {}).get("next")
    return 200, "", apps


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--account", help="chỉ nhà này (vd apple-2)")
    ap.add_argument("--apps", action="store_true", help="liệt kê app của từng nhà")
    a = ap.parse_args()
    accounts = json.loads((ROOT / "config" / "asc-accounts.json").read_text(encoding="utf-8"))
    bad = 0
    for acc in accounts:
        if a.account and acc["name"] != a.account:
            continue
        status, err, apps = probe(acc)
        head = f"{acc['name']:8} keyId={acc['keyId']:14} {acc.get('keyType', '?'):10}"
        if status == 200:
            print(f"{head} OK   {len(apps)} app")
            if a.apps:
                for i, n, b in apps:
                    print(f"           {i:12} {n[:40]:40} {b}")
        else:
            bad += 1
            print(f"{head} LỖI  {status or '-'} {err}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
