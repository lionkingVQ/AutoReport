"""Tạo camp TikTok Smart+ MỚI (1 camp, 1 nhóm quảng cáo) theo camp mẫu, với video do người dùng chỉ định.

Chạy: python scripts/tiktok_smartplus_create.py --product AA --template-campaign <ID camp mẫu> \
        --name <tên camp> --adgroup-name <tên nhóm> --budget <₫/ngày>  # agnostic-ok: ví dụ minh hoạ
        --reuse-ad <smart_plus_ad_id> --video-id <video_id TikTok>:<tên ad>
Thêm --dry-run để chỉ xem kế hoạch (không ghi gì lên TikTok), --no-enable để tạo xong giữ tắt.

- Nhóm quảng cáo: sao nguyên đối tượng/vị trí/dayparting... từ nhóm đầu tiên của camp mẫu (như tiktok_smartplus_clone.py).
- `--reuse-ad`: dùng lại creative của một ad có sẵn (vd bài Spark Ads) — giữ cấu hình + chữ của chính ad đó.
- `--video-id`: video đã có trong thư viện TikTok (upload trước); ad dùng cấu hình + chữ của một ad video ở camp mẫu.
- Bẫy: tạo camp Smart+ qua MCP `tiktok_create_campaign` ra camp thường — phải gọi /smart_plus/*.
  Ngân sách tối thiểu lúc tạo là 500.000₫ nên tạo ở mức đó rồi hạ về --budget.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tiktok_smartplus_clone import ADGROUP_KEEP, MIN_CREATE_BUDGET, ROOT, Api, advertiser_of  # noqa: E402


def video_cover(api: Api, adv: str, vid: str) -> str:
    """TikTok đòi mỗi ad video có 1 ảnh bìa: lấy bìa của chính video rồi đưa lên thư viện ảnh, trả image_id."""
    info = api.rows("/file/video/ad/info/", {"advertiser_id": adv, "video_ids": [vid]})[0]
    return api.post("/file/image/ad/upload/", {
        "advertiser_id": adv, "upload_type": "UPLOAD_BY_URL", "image_url": info["video_cover_url"],
        "file_name": f"cover_{vid[-8:]}_{dt.datetime.now():%m%d%H%M%S}"})["image_id"]


def main() -> None:
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", required=True)
    ap.add_argument("--template-campaign", required=True)
    ap.add_argument("--name", required=True, help="tên camp mới")
    ap.add_argument("--adgroup-name", required=True)
    ap.add_argument("--budget", type=int, required=True, help="ngân sách ngày (₫)")
    ap.add_argument("--reuse-ad", action="append", default=[], help="smart_plus_ad_id của ad có sẵn")
    ap.add_argument("--video-id", action="append", default=[], help="<video_id>:<tên ad>")
    ap.add_argument("--into", help="<campaign_id>:<adgroup_id> — nối thêm ad vào camp/nhóm ĐÃ tạo (chạy lại sau lỗi), không tạo mới camp/nhóm")
    ap.add_argument("--no-enable", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    creds = json.loads((ROOT / "config" / "tiktok-credentials.json").read_text(encoding="utf-8"))
    api, adv = Api(creds["access_token"]), advertiser_of(a.product)
    flt = {"advertiser_id": adv, "filtering": {"campaign_ids": [a.template_campaign]}}
    camp = api.rows("/smart_plus/campaign/get/", flt)[0]
    ag = api.rows("/smart_plus/adgroup/get/", flt)[0]
    tmpl_ads = api.rows("/smart_plus/ad/get/", flt)
    tmpl_video_ad = next(x for x in tmpl_ads if (x["creative_list"][0]["creative_info"].get("video_info")))
    tmpl_cover = tmpl_video_ad["creative_list"][0]["creative_info"].get("image_info")

    ads: list[dict] = []
    for ad_id in a.reuse_ad:
        found = api.rows("/smart_plus/ad/get/", {"advertiser_id": adv, "filtering": {"smart_plus_ad_ids": [ad_id]}})
        if not found:
            raise SystemExit(f"Không thấy ad {ad_id}")
        src = found[0]
        ads.append({"ad_name": src["ad_name"], "ad_configuration": src["ad_configuration"],
                    "ad_text_list": src.get("ad_text_list", []),
                    "creative_info": src["creative_list"][0]["creative_info"]})
    for item in a.video_id:
        vid, _, nm = item.partition(":")
        info = dict(tmpl_video_ad["creative_list"][0]["creative_info"])
        info["video_info"] = {"file_name": "", "video_id": vid}
        info["material_name"] = nm or vid
        info["image_info"] = [{"web_uri": video_cover(api, adv, vid)}]
        ads.append({"ad_name": nm or vid, "ad_configuration": tmpl_video_ad["ad_configuration"],
                    "ad_text_list": tmpl_video_ad.get("ad_text_list", []), "creative_info": info})

    print(f"Mẫu: {camp['campaign_name']} · nhóm '{ag['adgroup_name']}'")
    print(f"Mới: camp '{a.name}' · nhóm '{a.adgroup_name}' · {a.budget:,}₫/ngày · {len(ads)} ad")
    for x in ads:
        print(f"  - {x['ad_name']}")
    if a.dry_run or not ads:
        return

    if a.into:
        new_id, gid = a.into.split(":")
    else:
        new_id = api.post("/smart_plus/campaign/create/", {
            "advertiser_id": adv, "campaign_name": a.name, "objective_type": "APP_PROMOTION",
            "app_promotion_type": camp["app_promotion_type"], "campaign_type": camp["campaign_type"],
            "app_id": camp["app_id"], "bid_align_type": camp["bid_align_type"],
            "budget_mode": "BUDGET_MODE_DYNAMIC_DAILY_BUDGET", "budget": max(a.budget, MIN_CREATE_BUDGET),
            "budget_optimize_on": True, "operation_status": "DISABLE",
        })["campaign_id"]
        print("✔ camp", new_id)
        if a.budget < MIN_CREATE_BUDGET:
            api.post("/smart_plus/campaign/update/", {"advertiser_id": adv, "campaign_id": new_id, "budget": a.budget})

        now = dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7, minutes=1)  # múi giờ Asia/Bangkok của tài khoản
        start, end = now.strftime("%Y-%m-%d %H:%M:%S"), now.replace(year=now.year + 10).strftime("%Y-%m-%d %H:%M:%S")
        body = {k: ag[k] for k in ADGROUP_KEEP if k in ag}
        body.update(advertiser_id=adv, campaign_id=new_id, operation_status="DISABLE", adgroup_name=a.adgroup_name,
                    schedule_start_time=start, schedule_end_time=end)
        if ag.get("tiktok_subplacements"):
            body["tiktok_subplacements"] = [x for x in ag["tiktok_subplacements"] if x]
        gid = api.post("/smart_plus/adgroup/create/", body)["adgroup_id"]
        api.post("/smart_plus/adgroup/update/", {"advertiser_id": adv, "adgroup_id": gid, "placements": ag["placements"]})
        print("✔ nhóm", gid)

    ad_ids = []
    for x in ads:
        r = api.post("/smart_plus/ad/create/", {
            "advertiser_id": adv, "adgroup_id": gid, "ad_name": x["ad_name"],
            "ad_configuration": x["ad_configuration"], "ad_text_list": x["ad_text_list"],
            "creative_list": [{"creative_info": x["creative_info"]}], "operation_status": "DISABLE",
        })
        ad_ids.append(r["smart_plus_ad_id"])
        print("✔ ad", x["ad_name"], r["smart_plus_ad_id"])

    if not a.no_enable:
        ad_ids = [x["smart_plus_ad_id"] for x in api.rows("/smart_plus/ad/get/", {"advertiser_id": adv, "filtering": {"adgroup_ids": [gid]}})]
        api.post("/smart_plus/ad/status/update/", {"advertiser_id": adv, "smart_plus_ad_ids": ad_ids, "operation_status": "ENABLE"})
        api.post("/smart_plus/adgroup/status/update/", {"advertiser_id": adv, "adgroup_ids": [gid], "operation_status": "ENABLE"})
        api.post("/smart_plus/campaign/status/update/", {"advertiser_id": adv, "campaign_ids": [new_id], "operation_status": "ENABLE"})
    print(f"Xong: camp {new_id} · nhóm {gid} · {len(ad_ids)} ad · {a.budget:,}₫/ngày · {'đã bật' if not a.no_enable else 'đang tắt'}")


if __name__ == "__main__":
    sys.exit(main())
