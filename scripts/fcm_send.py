#!/usr/bin/env python3
"""Gui push notification qua Firebase Cloud Messaging (FCM v1 HTTP API).

Product-agnostic: doc khoa dich vu theo --product tu `ga4_sa_key` trong
config/projects.json (cung khoa voi BigQuery/GA4 - cung mot project GCP),
project id FCM = `ga4_billing_project`. KHONG hardcode san pham/khoa trong script.

Gui theo TOPIC (khong can device token - an toan de test, chi ai da subscribe
topic do moi nhan) hoac theo TOKEN (1 thiet bi cu the).

Vi du:
  python scripts/fcm_send.py --product AA --validate-only --topic test_probe \
      --title "test" --body "test"
  python scripts/fcm_send.py --product AA --topic weekly_digest \
      --title "Tranh moi tuan nay" --body "Vao xem ngay!"
  python scripts/fcm_send.py --product AA --token <device_token> \
      --title "..." --body "..." --data key1=val1 --data key2=val2
"""
import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

from registry import RegistryError, bq_defaults, project_field_or_none  # noqa: E402

SCOPE = "https://www.googleapis.com/auth/firebase.messaging"
DEFAULT_SA = "config/sa-bigquery.json"


def load_product(product: str) -> dict:
    """FCM dùng CHUNG project GCP + khoá dịch vụ với GA4/BigQuery của sản phẩm đó
    (cùng một project Firebase đứng sau cả hai). Chưa khai `ga4_sa_key` riêng thì
    lùi về khoá dùng chung `sa-bigquery.json`, giữ đúng quy ước của ga4_bq_query.py."""
    try:
        project_id, _dataset = bq_defaults(product)
    except RegistryError as exc:
        sys.exit(str(exc))
    key_path = project_field_or_none("ga4_sa_key", product) or DEFAULT_SA
    full_key_path = REPO / key_path
    if not full_key_path.exists():
        sys.exit(f"THIEU file khoa: {full_key_path} (xem config/credentials-registry.md)")
    return {"key_path": full_key_path, "project_id": project_id}


def get_token(key_path: Path):
    import google.auth
    import google.auth.transport.requests

    creds, _ = google.auth.load_credentials_from_file(str(key_path), scopes=[SCOPE])
    creds.refresh(google.auth.transport.requests.Request())
    return creds.token


def send(project_id: str, access_token: str, message: dict, validate_only: bool):
    import requests

    url = f"https://fcm.googleapis.com/v1/projects/{project_id}/messages:send"
    body = {"validate_only": validate_only, "message": message}
    headers = {"Authorization": f"Bearer {access_token}", "Content-Type": "application/json"}
    resp = requests.post(url, headers=headers, json=body, timeout=30)
    return resp


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", required=True, help="Ma san pham (vd AA) - strict_product_scope")
    target = ap.add_mutually_exclusive_group(required=True)
    target.add_argument("--topic", help="Gui toi topic (ai da subscribe moi nhan)")
    target.add_argument("--token", help="Gui toi 1 device registration token")
    ap.add_argument("--title", required=True)
    ap.add_argument("--body", required=True)
    ap.add_argument("--data", action="append", default=[], help="key=value, lap lai de them nhieu truong (payload data, khong hien thi tren thanh thong bao)")
    ap.add_argument("--validate-only", action="store_true", help="Chi kiem dinh dang/quyen, KHONG gui that")
    args = ap.parse_args()

    conf = load_product(args.product)
    token = get_token(conf["key_path"])

    message = {"notification": {"title": args.title, "body": args.body}}
    if args.topic:
        message["topic"] = args.topic
    else:
        message["token"] = args.token
    if args.data:
        data = {}
        for kv in args.data:
            if "=" not in kv:
                sys.exit(f"--data phai dang key=value, nhan duoc: {kv}")
            k, v = kv.split("=", 1)
            data[k] = v
        message["data"] = data

    resp = send(conf["project_id"], token, message, args.validate_only)
    print(f"HTTP {resp.status_code}")
    try:
        print(json.dumps(resp.json(), ensure_ascii=False, indent=2))
    except ValueError:
        print(resp.text)
    if resp.status_code != 200:
        sys.exit(1)


if __name__ == "__main__":
    main()
