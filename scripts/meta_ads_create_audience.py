"""Tạo tệp loại trừ + lookalike trên Meta từ bản khai (products/<MÃ>/product-info/ua-campaign-specs/audiences/*.json).

MCP `meta-ads` chỉ-đọc nên ghi qua script này (cùng cách `meta_ads_create_campaign.py`).
  python scripts/meta_ads_create_audience.py --spec <file.json>            # dry-run: chỉ in việc sẽ làm
  python scripts/meta_ads_create_audience.py --spec <file.json> --apply    # tạo thật
Idempotent: tệp trùng tên đã có trong tài khoản thì dùng lại, không tạo lần hai.
"""
import argparse
import json
import sys
from pathlib import Path

import requests

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent.parent
G = "https://graph.facebook.com/v23.0"


def token():
    return json.loads((ROOT / "config" / "meta-credentials.json").read_text(encoding="utf-8"))["access_token"]


def call(method, tok, path, **kw):
    r = requests.request(method, f"{G}/{path}", **({"params": {"access_token": tok, **kw}} if method == "GET"
                                                   else {"data": {"access_token": tok, **kw}}))
    if r.status_code != 200:
        sys.exit(f"Meta từ chối {method} {path}: HTTP {r.status_code} {r.text[:700]}")
    return r.json()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    tok, acct = token(), spec["account"]
    have = {x["name"]: x["id"] for x in call("GET", tok, f"{acct}/customaudiences", fields="id,name", limit=500)["data"]}
    out = {}
    for s in spec["sources"]:
        names = [(s["name"], "SRC", s), (f"{s['name'].replace('_Excl_', '_LAL_')}_{int(spec['lookalike_ratio']*100)}pct", "LAL", s)]
        for name, kind, src in names:
            if name in have:
                print(f"= đã có: {name} ({have[name]})")
                out[name] = have[name]
                continue
            if kind == "SRC":
                es = src["event_source"]
                rule = {"inclusions": {"operator": "or", "rules": [{
                    "event_sources": [{"type": es["type"], "id": es["id"]}],
                    "retention_seconds": src["retention_days"] * 86400,
                    "filter": {"operator": "and", "filters": [{"field": "event", "operator": "eq", "value": src["event"]}]}}]}}
                # API v23: tệp theo rule (APP/ENGAGEMENT) KHÔNG nhận `subtype` — loại tệp suy ra từ event_sources.
                body = {"name": name, "description": src["description"], "rule": json.dumps(rule), "prefill": "1"}
            else:
                origin = out.get(src["name"])
                body = {"name": name, "subtype": "LOOKALIKE", "origin_audience_id": origin or "<chưa có>",
                        "lookalike_spec": json.dumps({"type": "similarity", "country": spec["country"], "ratio": spec["lookalike_ratio"]})}
            print(("TẠO " if a.apply else "SẼ TẠO ") + name)
            if a.apply:
                out[name] = call("POST", tok, f"{acct}/customaudiences", **body)["id"]
                print(f"  → {out[name]}")
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
