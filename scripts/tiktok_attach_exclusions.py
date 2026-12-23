"""TikTok: gắn tệp loại trừ (excluded_audience_ids) vào mọi ad group đang bật của một sản phẩm.
  python scripts/tiktok_attach_exclusions.py --product <MÃ> --audiences "<tệp 1>,<tệp 2>" [--apply]
Idempotent; giữ nguyên tệp loại trừ sẵn có."""
import argparse, json, sys, urllib.parse, urllib.request
from pathlib import Path
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import registry  # noqa: E402
B = "https://business-api.tiktok.com/open_api/v1.3/"
ap = argparse.ArgumentParser()
ap.add_argument("--product", required=True)
ap.add_argument("--audiences", required=True)
ap.add_argument("--apply", action="store_true")
a = ap.parse_args()
tok = json.loads((ROOT / "config" / "tiktok-credentials.json").read_text(encoding="utf-8"))["access_token"]
adv = registry.project_field_or_none("tiktok_advertiser_id", a.product)
H = {"Access-Token": tok, "Content-Type": "application/json"}


def get(p, q):
    return json.loads(urllib.request.urlopen(urllib.request.Request(B + p + "?" + urllib.parse.urlencode(q), headers=H), timeout=60).read())


def post(p, body):
    return json.loads(urllib.request.urlopen(urllib.request.Request(B + p, headers=H, data=json.dumps(body).encode()), timeout=60).read())


auds = {x["name"]: x["audience_id"] for x in get("dmp/custom_audience/list/", {"advertiser_id": adv, "page_size": 100})["data"]["list"]}
ids = []
for n in a.audiences.split(","):
    if n not in auds:
        sys.exit(f"Không thấy tệp {n}")
    ids.append(auds[n])
camps = {c["campaign_id"]: c["campaign_name"] for c in get("campaign/get/", {"advertiser_id": adv, "page_size": 1000,
         "filtering": json.dumps({"primary_status": "STATUS_DELIVERY_OK"})})["data"]["list"]}
ags, page = [], 1
while True:
    d = get("adgroup/get/", {"advertiser_id": adv, "page_size": 1000, "page": page,
            "filtering": json.dumps({"primary_status": "STATUS_DELIVERY_OK"})})["data"]
    ags += d["list"]
    if page >= d["page_info"]["total_page"]:
        break
    page += 1
print(f"{len(ags)} ad group đang chạy; tệp loại trừ: {dict(zip(a.audiences.split(','), ids))}")
for g in ags:
    cur = g.get("excluded_audience_ids") or []
    add = [i for i in ids if i not in cur]
    tag = f'{g.get("campaign_name", camps.get(g["campaign_id"], g["campaign_id"]))} / {g["adgroup_name"]}'
    if not add:
        print("  =", tag); continue
    if not a.apply:
        print("  ~ sẽ gắn", tag); continue
    r = post("adgroup/update/", {"advertiser_id": adv, "adgroup_id": g["adgroup_id"], "excluded_audience_ids": cur + add})
    print("  +" if r.get("code") == 0 else "  !", tag, "" if r.get("code") == 0 else r.get("message"))

# --- Ad group Upgraded Smart+ : endpoint riêng (adgroup/update từ chối), tệp loại trừ nằm trong targeting_spec ---
sp = get("smart_plus/adgroup/get/", {"advertiser_id": adv, "page_size": 100,
         "filtering": json.dumps({"primary_status": "STATUS_DELIVERY_OK"})})["data"]["list"]
print(f"{len(sp)} ad group Smart+ đang chạy")
for g in sp:
    ts = g["targeting_spec"]
    cur = ts.get("excluded_audience_ids") or []
    add = [i for i in ids if i not in cur]
    tag = f'Smart+ / {g["adgroup_name"]} ({g["adgroup_id"]})'
    if not add:
        print("  =", tag); continue
    if not a.apply:
        print("  ~ sẽ gắn", tag); continue
    ts["excluded_audience_ids"] = cur + add
    r = post("smart_plus/adgroup/update/", {"advertiser_id": adv, "adgroup_id": g["adgroup_id"], "targeting_spec": ts})
    print("  +" if r.get("code") == 0 else "  !", tag, "" if r.get("code") == 0 else r.get("message"))
