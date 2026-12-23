#!/usr/bin/env python3
"""Meta Ads — TẠO campaign App Promotion ở trạng thái TẠM DỪNG (draft) theo một bản khai JSON.

Bổ sung cho `meta_ads_update.py` (chỉ đổi placement). MCP `meta-ads` vẫn `META_READONLY=true` nên việc
TẠO đi qua script này, dùng System User trong `config/meta-credentials.json` (scope ads_management).

Làm gì (theo bản khai `--spec`):
  1. Đọc campaign/ad set/ad MẪU đang chạy → sao nguyên targeting, vị trí, tối ưu, attribution,
     app + page + tài khoản Instagram, bộ chữ (10 body + 10 tiêu đề) và các tính năng cải thiện
     creative đang bật (Advantage+ creative) của ad mẫu.
  2. Tải video từ thư mục Drive của từng ad set (service account `config/sa-workspace.json`),
     đưa lên tài khoản quảng cáo.
  3. Tạo campaign (ngân sách ở TẦNG CAMPAIGN), mỗi thư mục Drive = 1 ad set, mỗi video = 1 ad.
     Ad set có thể khai `"existing_ads": [<ad_id>, …]` thay/ngoài `drive_folder`: lấy lại video của ad đã chạy
     (mỗi ad = 1 ad mới cùng video, tên ad giữ nguyên) — dùng khi "chọn creative tốt nhất" từ số liệu.
  Tạo xong thì BẬT CHẠY LUÔN cả ba tầng (ad → ad set → campaign), không đặt giờ bắt đầu — người dùng
  yêu cầu 02/11/2026, áp cho mọi lần lên camp Meta. Chỉ khi người dùng nói rõ "để nháp/chưa bật" mới thêm `--no-activate`.
  Ngân sách: spec có `"budget_level": "adset"` + `daily_budget_vnd` ở từng ad set → ngân sách tầng ad set
  (campaign không đặt ngân sách, bid strategy chuyển xuống ad set); không có thì ngân sách tầng campaign.

An toàn:
- Mặc định CHẠY THỬ: chỉ in kế hoạch (không tải, không ghi). Thêm `--apply` mới tạo thật.
- Có sổ tiến độ `state.json` trong `--workdir`: chạy lại sau lỗi sẽ không upload/tạo trùng.
- Đối tượng được tạo PAUSED rồi bật ACTIVE ở bước cuối (sau khi tạo đủ ad), trừ khi có `--no-activate`.

Ví dụ:
  python scripts/meta_ads_create_campaign.py --spec products/<MÃ>/product-info/ua-campaign-specs/us_ios_2026-10-27.json
  python scripts/meta_ads_create_campaign.py --spec <file> --apply
"""
import argparse
import json
import re
import sys
import tempfile
import time
from pathlib import Path

import requests

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent.parent
CRED = ROOT / "config" / "meta-credentials.json"
SA_KEY = ROOT / "config" / "sa-workspace.json"
G = "https://graph.facebook.com/v23.0"
DRIVE_SCOPE = ["https://www.googleapis.com/auth/drive.readonly"]
VIDEO_EXT = (".mov", ".mp4", ".m4v")


def token():
    if not CRED.exists():
        sys.exit("Thiếu config/meta-credentials.json.")
    t = json.loads(CRED.read_text(encoding="utf-8")).get("access_token")
    if not t:
        sys.exit("config/meta-credentials.json thiếu access_token.")
    return t


def get(tok, path, **params):
    r = requests.get(f"{G}/{path}", params={"access_token": tok, **params})
    if r.status_code != 200:
        sys.exit(f"Meta từ chối đọc {path}: HTTP {r.status_code} {r.text[:600]}")
    return r.json()


def post(tok, path, body, files=None):
    """POST có chờ khi Meta giới hạn tốc độ ghi (lỗi 613 / 80004)."""
    for i in range(4):
        r = requests.post(f"{G}/{path}", data={"access_token": tok, **body}, files=files)
        if r.status_code == 200:
            return r.json()
        if '"code":613' in r.text or '"code":80004' in r.text:
            print(f"  (Meta giới hạn tốc độ ghi, chờ 35 giây, lần {i + 1})")
            time.sleep(35)
            continue
        break
    sys.exit(f"Meta từ chối ghi {path}: HTTP {r.status_code} {r.text[:900]}")


def j(x):
    return json.dumps(x, ensure_ascii=False)


def opted_in_features(dof):
    """Chỉ giữ tính năng cải thiện creative (Advantage+ creative) đang OPT_IN ở ad mẫu.
    Không gửi gì thì Meta đặt OPT_OUT cho toàn bộ — khác ad mẫu tạo trên giao diện.
    Bỏ `standard_enhancements`: mục gộp này Meta đã ngừng nhận khi tạo (lỗi 3858504), ad mẫu đọc lại vẫn hiện
    nhưng các tính năng riêng lẻ của nó đã nằm sẵn trong danh sách."""
    on = {k: v for k, v in ((dof or {}).get("creative_features_spec") or {}).items()
          if (v or {}).get("enroll_status") == "OPT_IN" and k != "standard_enhancements"}
    return {"creative_features_spec": on} if on else {}


# ── Drive ─────────────────────────────────────────────────────────────────────
def drive_session():
    from google.auth.transport.requests import AuthorizedSession
    from google.oauth2 import service_account
    creds = service_account.Credentials.from_service_account_file(str(SA_KEY), scopes=DRIVE_SCOPE)
    return AuthorizedSession(creds)


def drive_videos(sess, folder_id):
    r = sess.get("https://www.googleapis.com/drive/v3/files", params={
        "q": f"'{folder_id}' in parents and trashed=false",
        "fields": "files(id,name,mimeType,size)", "pageSize": 100, "orderBy": "name"})
    r.raise_for_status()
    return [f for f in r.json()["files"] if f["name"].lower().endswith(VIDEO_EXT)]


def drive_download(sess, file_id, dest):
    if dest.exists():
        return
    with sess.get(f"https://www.googleapis.com/drive/v3/files/{file_id}", params={"alt": "media"}, stream=True) as r:
        r.raise_for_status()
        with open(dest, "wb") as fh:
            for chunk in r.iter_content(1 << 20):
                fh.write(chunk)


# ── Meta: upload + chờ video ──────────────────────────────────────────────────
def upload_video(tok, account, path, title):
    with open(path, "rb") as fh:
        res = post(tok, f"{account}/advideos", {"title": title, "name": title}, files={"source": (path.name, fh)})
    return res["id"]


def wait_video_ready(tok, vid, timeout=600):
    t0 = time.time()
    while time.time() - t0 < timeout:
        st = get(tok, vid, fields="status").get("status", {}).get("video_status")
        if st == "ready":
            return
        if st == "error":
            sys.exit(f"Video {vid} xử lý lỗi bên Meta.")
        time.sleep(8)
    sys.exit(f"Video {vid} chưa sẵn sàng sau {timeout}s.")


def video_thumb(tok, vid):
    th = get(tok, f"{vid}/thumbnails", fields="uri,is_preferred").get("data", [])
    pref = [t for t in th if t.get("is_preferred")] or th
    return pref[0]["uri"] if pref else None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--spec", required=True, help="Bản khai JSON của campaign")
    ap.add_argument("--apply", action="store_true", help="Tạo thật (mặc định chỉ in kế hoạch)")
    ap.add_argument("--no-activate", action="store_true", help="Để nguyên PAUSED (chỉ dùng khi người dùng yêu cầu để nháp)")
    ap.add_argument("--workdir", help="Thư mục tạm cho video + state.json (mặc định: thư mục tạm của hệ điều hành)")
    a = ap.parse_args()

    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    tok = token()
    acct = spec["account"]
    work = Path(a.workdir) if a.workdir else Path(tempfile.gettempdir()) / ("meta_create_" + Path(a.spec).stem)
    work.mkdir(parents=True, exist_ok=True)
    state_f = work / "state.json"
    state = json.loads(state_f.read_text(encoding="utf-8")) if state_f.exists() else {"videos": {}, "ads": {}}

    def save():
        state_f.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")

    # 1. Mẫu
    tmpl_c = get(tok, spec["template_campaign_id"], fields="objective,bid_strategy,promoted_object,special_ad_categories,buying_type")
    tmpl_s = get(tok, spec["template_adset_id"], fields="optimization_goal,billing_event,promoted_object,targeting,attribution_spec,destination_type")
    targeting = tmpl_s["targeting"]
    # Meta đòi `explore` đi cùng `explore_home` (lỗi 2490392) nhưng đọc lại ad set mẫu không hiện `explore`
    pos = targeting.get("instagram_positions")
    if pos and "explore_home" in pos and "explore" not in pos:
        targeting["instagram_positions"] = pos + ["explore"]
    sess = drive_session() if any(s.get("drive_folder") or s.get("drive_files") for s in spec["adsets"]) else None

    plan = []
    for s in spec["adsets"]:
        vids = drive_videos(sess, s["drive_folder"]) if s.get("drive_folder") else []
        # Video lẻ: `drive_files` = file Drive đứng riêng (không nằm trong thư mục) · `meta_videos` = video ĐÃ có trên Meta
        for fid in s.get("drive_files", []):
            f = sess.get(f"https://www.googleapis.com/drive/v3/files/{fid}", params={"fields": "id,name,mimeType,size"})
            f.raise_for_status()
            vids.append(f.json())
        vids += [{"id": "meta:" + m["video_id"], "name": m["name"], "meta_video_id": m["video_id"]} for m in s.get("meta_videos", [])]
        # `existing_ads`: dùng lại video của ad ĐÃ CHẠY (không tải Drive, không upload lại) — để lên camp bằng creative đã thắng
        for old_ad in s.get("existing_ads", []):
            o = get(tok, old_ad, fields="name,creative{object_story_spec}")
            vids.append({"id": f"ad:{old_ad}", "name": o["name"], "ad_name": o["name"],
                         "meta_video_id": o["creative"]["object_story_spec"]["video_data"]["video_id"]})
        text_ad = get(tok, s["text_from_ad"], fields="creative{asset_feed_spec,object_story_spec,call_to_action_type,degrees_of_freedom_spec}")["creative"]
        s["_videos"], s["_text"], s["_oss"] = vids, text_ad["asset_feed_spec"], text_ad["object_story_spec"]
        s["_dof"] = opted_in_features(text_ad.get("degrees_of_freedom_spec"))
        plan.append((s["name"], [v["name"] for v in vids], len(s["_dof"].get("creative_features_spec", {}))))

    print(f"Tài khoản: {acct}")
    adset_budget = spec.get("budget_level") == "adset"
    if adset_budget:
        print(f"Campaign : {spec['name']}  | ngân sách tầng AD SET (không đặt ở campaign) | PAUSED")
    else:
        print(f"Campaign : {spec['name']}  | ngân sách tầng campaign {spec['daily_budget_vnd']:,} VNĐ/ngày | PAUSED")
    print(f"Mục tiêu : {tmpl_c['objective']} | bid {tmpl_c['bid_strategy']} | tối ưu {tmpl_s['optimization_goal']}")
    print(f"Target   : {j({k: targeting[k] for k in ('genders', 'age_min', 'age_max', 'geo_locations', 'user_os') if k in targeting})}")
    print(f"Vị trí   : {targeting.get('publisher_platforms')} {targeting.get('instagram_positions')}")
    for n, vs, n_feat in plan:
        print(f"Ad set   : {n}  ({len(vs)} ad) | tính năng cải thiện creative bật theo ad mẫu: {n_feat}")
        for v in vs:
            print(f"   - {v}")
    if not a.apply:
        print("\nCHẠY THỬ — chưa ghi gì. Thêm --apply để tạo thật.")
        return

    # 2. Campaign
    if "campaign_id" not in state:
        body = {
            "name": spec["name"], "objective": tmpl_c["objective"], "status": "PAUSED",
            "special_ad_categories": j(tmpl_c.get("special_ad_categories", [])),
            "buying_type": tmpl_c.get("buying_type", "AUCTION"),
            "promoted_object": j(tmpl_c["promoted_object"]),
        }
        if adset_budget:
            body["is_adset_budget_sharing_enabled"] = "false"  # bid strategy chuyển xuống ad set
        else:
            body["bid_strategy"] = tmpl_c["bid_strategy"]
            body["daily_budget"] = str(spec["daily_budget_vnd"])
        state["campaign_id"] = post(tok, f"{acct}/campaigns", body)["id"]
        save()
        print(f"✔ Campaign {state['campaign_id']}")

    # 3. Ad set + video + creative + ad
    for s in spec["adsets"]:
        if s["name"] not in state.setdefault("adsets", {}):
            body = {
                "name": s["name"], "campaign_id": state["campaign_id"], "status": "PAUSED",
                "optimization_goal": tmpl_s["optimization_goal"], "billing_event": tmpl_s["billing_event"],
                "promoted_object": j(tmpl_s["promoted_object"]),
                "targeting": j(targeting),
                "attribution_spec": j(tmpl_s["attribution_spec"]),
                "destination_type": tmpl_s["destination_type"],
            }
            if adset_budget:
                body["daily_budget"] = str(s["daily_budget_vnd"])
                body["bid_strategy"] = tmpl_c["bid_strategy"]
            state["adsets"][s["name"]] = post(tok, f"{acct}/adsets", body)["id"]
            save()
            print(f"✔ Ad set {s['name']} {state['adsets'][s['name']]}")
        adset_id = state["adsets"][s["name"]]

        store_url = tmpl_s["promoted_object"]["object_store_url"]
        for v in s["_videos"]:
            if v["id"] in state["ads"]:
                continue
            if v.get("meta_video_id"):
                state["videos"][v["id"]] = v["meta_video_id"]
            if v["id"] not in state["videos"]:
                dest = work / v["name"]
                print(f"  tải + upload {v['name']} …")
                drive_download(sess, v["id"], dest)
                state["videos"][v["id"]] = upload_video(tok, acct, dest, Path(v["name"]).stem)
                save()
            vid = state["videos"][v["id"]]
            wait_video_ready(tok, vid)
            # Đúng dạng ad mẫu: video + nút cài app trong object_story_spec, bộ chữ nhiều phương án ở asset_feed_spec
            vd = {"video_id": vid,
                  "call_to_action": {"type": "INSTALL_MOBILE_APP", "value": {"link": store_url}}}
            thumb = video_thumb(tok, vid)
            if thumb:
                vd["image_url"] = thumb
            oss = {"page_id": s["_oss"]["page_id"], "video_data": vd}
            if s["_oss"].get("instagram_user_id"):
                oss["instagram_user_id"] = s["_oss"]["instagram_user_id"]
            afs = {"bodies": s["_text"]["bodies"], "titles": s["_text"]["titles"],
                   "optimization_type": "DEGREES_OF_FREEDOM"}
            ad_name = v.get("ad_name") or re.sub(r"^[A-Za-z0-9]+_Video_", "", Path(v["name"]).stem)
            cre_body = {"name": ad_name, "object_story_spec": j(oss), "asset_feed_spec": j(afs)}
            if s["_dof"]:
                cre_body["degrees_of_freedom_spec"] = j(s["_dof"])
            cre = post(tok, f"{acct}/adcreatives", cre_body)["id"]
            ad = post(tok, f"{acct}/ads", {
                "name": ad_name, "adset_id": adset_id, "status": "PAUSED", "creative": j({"creative_id": cre})})["id"]
            state["ads"][v["id"]] = ad
            save()
            print(f"  ✔ Ad {ad_name} {ad}")

    # 4. Đọc lại và đối chiếu
    c = get(tok, state["campaign_id"], fields="name,status,effective_status,daily_budget,bid_strategy")
    print("\nĐọc lại:", j(c))
    for n, sid in state["adsets"].items():
        sd = get(tok, sid, fields="name,status,effective_status,daily_budget")
        ads = get(tok, f"{sid}/ads", fields="name,status,effective_status")["data"]
        print(f"  {sd['name']} [{sd['effective_status']}] daily_budget={sd.get('daily_budget')} | {len(ads)} ad: "
              + ", ".join(f"{x['name']}[{x['effective_status']}]" for x in ads))
    if a.no_activate:
        print("\nXong — mọi thứ đang PAUSED (--no-activate), chờ người duyệt bật.")
        return

    # 5. Bật cả ba tầng: ad → ad set → campaign (không đặt giờ bắt đầu → chạy ngay)
    for ad in state["ads"].values():
        post(tok, ad, {"status": "ACTIVE"})
    for sid in state["adsets"].values():
        post(tok, sid, {"status": "ACTIVE"})
    post(tok, state["campaign_id"], {"status": "ACTIVE"})
    time.sleep(5)
    c = get(tok, state["campaign_id"], fields="name,effective_status")
    print(f"\n✔ Đã bật: campaign {c['name']} [{c['effective_status']}], {len(state['adsets'])} ad set, {len(state['ads'])} ad "
          "(ad mới có thể ở IN_PROCESS/PENDING_REVIEW vài phút trước khi ACTIVE).")


if __name__ == "__main__":
    main()
