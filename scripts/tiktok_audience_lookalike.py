"""TikTok: tạo lookalike (US, iOS, NARROW) từ một tệp nguồn khi tệp đã đủ ≥1000 người; chưa đủ thì thoát mã 2 để chạy lại sau.
  python scripts/tiktok_audience_lookalike.py --product <MÃ> --source-name <tên tệp nguồn> --name <tên lookalike>
Idempotent: lookalike trùng tên đã có thì không tạo lại. Chìa: config/tiktok-credentials.json; advertiser đọc từ config/projects.json (tiktok_advertiser_id).
"""
import argparse, json, sys, urllib.parse, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import registry  # noqa: E402
B = "https://business-api.tiktok.com/open_api/v1.3/"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--product", required=True)
    ap.add_argument("--source-name", required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--location-id", default="6252001", help="6252001 = United States")
    ap.add_argument("--size", default="NARROW")
    a = ap.parse_args()
    tok = json.loads((ROOT / "config" / "tiktok-credentials.json").read_text(encoding="utf-8"))["access_token"]
    adv = registry.project_field_or_none("tiktok_advertiser_id", a.product)
    H = {"Access-Token": tok, "Content-Type": "application/json"}

    def get(p, q):
        return json.loads(urllib.request.urlopen(urllib.request.Request(B + p + "?" + urllib.parse.urlencode(q), headers=H), timeout=30).read())

    lst = get("dmp/custom_audience/list/", {"advertiser_id": adv, "page_size": 100})["data"]["list"]
    by = {x["name"]: x for x in lst}
    if a.name in by:
        print("đã có", a.name, by[a.name]["audience_id"]); return
    src = by.get(a.source_name)
    if not src:
        sys.exit(f"Không thấy tệp nguồn {a.source_name}")
    if not src.get("is_valid") or (src.get("cover_num") or 0) < 1000:
        print(f"Tệp nguồn chưa đủ (cover_num={src.get('cover_num')}, valid={src.get('is_valid')}) — chạy lại sau."); sys.exit(2)
    spec = {"source_audience_id": src["audience_id"], "include_source": False, "mobile_os": "IOS",
            "location_ids": [a.location_id], "placements": ["TikTok"], "audience_size": a.size}
    req = urllib.request.Request(B + "dmp/custom_audience/lookalike/create/", headers=H, data=json.dumps(
        {"advertiser_id": adv, "custom_audience_name": a.name, "lookalike_spec": spec}).encode())
    r = json.loads(urllib.request.urlopen(req, timeout=30).read())
    print(r)
    sys.exit(0 if r.get("code") == 0 else 1)


if __name__ == "__main__":
    main()
