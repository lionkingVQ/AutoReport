"""Đưa video từ Drive lên thư viện video TikTok (tên trong thư viện = tên file Drive bỏ đuôi); bỏ qua video đã có (trùng md5).

Chạy: python scripts/tiktok_upload_drive_videos.py --product AA --spec products/AA/product-info/ua-campaign-specs/tiktok_us_ios_2026-11-10.json
In ra JSON {drive_file_id: video_id} ở file --out (mặc định cạnh spec, đuôi .videos.json).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import tempfile
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tiktok_smartplus_clone import BASE, ROOT, advertiser_of  # noqa: E402


def main() -> None:
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--product", required=True)
    ap.add_argument("--spec", required=True)
    ap.add_argument("--cache", help="thư mục chứa file đã tải (<id>.bin) nếu có")
    ap.add_argument("--out")
    a = ap.parse_args()
    from google.oauth2 import service_account
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaIoBaseDownload

    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    ids = [i for c in spec["camps"] for i in c["drive_files"]]
    token = json.loads((ROOT / "config" / "tiktok-credentials.json").read_text(encoding="utf-8"))["access_token"]
    adv = advertiser_of(a.product)
    cred = service_account.Credentials.from_service_account_file(
        ROOT / "config" / "sa-workspace.json", scopes=["https://www.googleapis.com/auth/drive.readonly"])
    drive = build("drive", "v3", credentials=cred, cache_discovery=False)
    tmp = Path(tempfile.mkdtemp(prefix="tt_up_"))
    out: dict[str, str] = {}
    for fid in ids:
        meta = drive.files().get(fileId=fid, fields="name", supportsAllDrives=True).execute()
        stem = meta["name"].rsplit(".", 1)[0]
        p = Path(a.cache) / f"{fid}.bin" if a.cache and (Path(a.cache) / f"{fid}.bin").exists() else tmp / f"{fid}.bin"
        if not p.exists():
            with open(p, "wb") as fh:
                dl = MediaIoBaseDownload(fh, drive.files().get_media(fileId=fid, supportsAllDrives=True), chunksize=20 << 20)
                while not dl.next_chunk()[1]:
                    pass
        md5 = hashlib.md5(p.read_bytes()).hexdigest()
        r = {}
        for _ in range(3):
            r = requests.post(f"{BASE}/file/video/ad/upload/", headers={"Access-Token": token},
                              data={"advertiser_id": adv, "upload_type": "UPLOAD_BY_FILE", "video_signature": md5,
                                    "file_name": stem, "flaw_detect": "false", "auto_fix_enabled": "false"},
                              files={"video_file": (stem + ".mov", p.open("rb"))}, timeout=900).json()
            if r.get("code") == 0:
                break
            time.sleep(3)
        if r.get("code") != 0:
            raise SystemExit(f"Upload {stem} lỗi: {r}")
        d = r["data"]
        vid = (d[0] if isinstance(d, list) else d)["video_id"]
        out[fid] = vid
        print("✔", stem, vid, flush=True)
    Path(a.out or Path(a.spec).with_suffix(".videos.json")).write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
