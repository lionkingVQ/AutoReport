"""Gắn tệp loại trừ (excluded_custom_audiences) vào mọi ad set đang chạy của một tài khoản Meta.
Chạy thử: python scripts/meta_ads_attach_exclusions.py --account act_X --audiences <MÃ>_US_Excl_A_30d,<MÃ>_US_Excl_B_180d
Ghi thật: thêm --apply. Idempotent (ad set đã có tệp thì bỏ qua); không đụng tệp include/exclude sẵn có."""
import argparse, json, sys
from pathlib import Path
import requests

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
G = "https://graph.facebook.com/v23.0"
tok = json.loads((ROOT / "config" / "meta-credentials.json").read_text(encoding="utf-8"))["access_token"]


def get_all(path, **p):
    out, url, params = [], f"{G}/{path}", {"access_token": tok, **p}
    while url:
        r = requests.get(url, params=params).json()
        if "error" in r:
            sys.exit(json.dumps(r["error"], ensure_ascii=False))
        out += r.get("data", [])
        url, params = r.get("paging", {}).get("next"), None
    return out


ap = argparse.ArgumentParser()
ap.add_argument("--account", required=True)
ap.add_argument("--audiences", required=True)
ap.add_argument("--apply", action="store_true")
a = ap.parse_args()
names = a.audiences.split(",")
auds = {x["name"]: x["id"] for x in get_all(f"{a.account}/customaudiences", fields="id,name", limit=200)}
ids = []
for n in names:
    if n not in auds:
        sys.exit(f"Không thấy tệp {n}")
    ids.append(auds[n])
sets = get_all(f"{a.account}/adsets", fields="id,name,effective_status,targeting,campaign{name,effective_status}",
               effective_status=json.dumps(["ACTIVE"]), limit=100)
print(f"{len(sets)} ad set ACTIVE; tệp loại trừ: {dict(zip(names, ids))}")
for s in sets:
    if s["campaign"]["effective_status"] != "ACTIVE":
        continue
    t = s["targeting"]
    cur = {x["id"] for x in t.get("excluded_custom_audiences", [])}
    add = [i for i in ids if i not in cur]
    tag = f'{s["campaign"]["name"]} / {s["name"]}'
    if not add:
        print("  =", tag, "(đã có)"); continue
    t["excluded_custom_audiences"] = t.get("excluded_custom_audiences", []) + [{"id": i} for i in add]
    if not a.apply:
        print("  ~ sẽ gắn", tag); continue
    r = requests.post(f'{G}/{s["id"]}', data={"access_token": tok, "targeting": json.dumps(t)}).json()
    print("  +" if r.get("success") else "  !", tag, "" if r.get("success") else json.dumps(r.get("error"), ensure_ascii=False))
