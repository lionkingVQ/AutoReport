#!/usr/bin/env python3
"""
canva_export.py — Lấy ảnh từ Canva: liệt kê design, xuất ảnh (PNG/JPG/PDF),
tải về máy và/hoặc đẩy lên Google Drive.

Cách dùng:
  # Liệt kê các design trong tài khoản
  python scripts/canva_export.py list
  python scripts/canva_export.py list --query "sale" --limit 30

  # Xuất 1 design ra ảnh, tải về thư mục
  python scripts/canva_export.py export --design DAF... --format png --out "Raw Data/_canva"
  python scripts/canva_export.py export --design DAF... --format jpg --quality 90

  # Xuất rồi đẩy thẳng lên 1 folder Google Drive (folder phải share Editor cho SA)
  python scripts/canva_export.py export --design DAF... --drive-folder <FOLDER_ID>

Token tự refresh. Lần đầu phải chạy: python scripts/canva_oauth.py
"""

import sys
import os
import time
import argparse
from pathlib import Path
from urllib.request import urlopen

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from canva_common import ROOT, api, get_access_token

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


def cmd_list(args):
    token = get_access_token()
    shown = 0
    cont = None
    print(f"{'DESIGN ID':<24}  TITLE")
    print("-" * 70)
    while True:
        q = {"continuation": cont}
        if args.query:
            q["query"] = args.query
        data = api("GET", "/designs", token=token, query=q)
        for d in data.get("items", []):
            title = d.get("title") or "(không tên)"
            print(f"{d.get('id',''):<24}  {title}")
            shown += 1
            if args.limit and shown >= args.limit:
                return
        cont = data.get("continuation")
        if not cont:
            break
    print(f"\nTổng: {shown} design.")


def _make_format(fmt: str, quality: int):
    fmt = fmt.lower()
    if fmt in ("jpg", "jpeg"):
        return {"type": "jpg", "quality": quality}
    if fmt == "pdf":
        return {"type": "pdf"}
    return {"type": "png"}


def cmd_export(args):
    token = get_access_token()
    fmt = _make_format(args.format, args.quality)

    job = api("POST", "/exports", token=token,
              body={"design_id": args.design, "format": fmt}).get("job", {})
    job_id = job.get("id")
    if not job_id:
        raise SystemExit(f"Không tạo được export job: {job}")

    print(f"Đang xuất design {args.design} ({fmt['type']})...")
    urls = []
    deadline = time.time() + 180
    while time.time() < deadline:
        cur = api("GET", f"/exports/{job_id}", token=token).get("job", {})
        status = cur.get("status")
        if status == "success":
            urls = cur.get("urls", [])
            break
        if status == "failed":
            raise SystemExit(f"Xuất thất bại: {cur.get('error') or cur}")
        time.sleep(2)
    if not urls:
        raise SystemExit("Hết thời gian chờ xuất ảnh (180s).")

    out_dir = Path(args.out) if os.path.isabs(args.out) else (ROOT / args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    ext = "jpg" if fmt["type"] == "jpg" else fmt["type"]
    saved = []
    for i, url in enumerate(urls):
        suffix = "" if len(urls) == 1 else f"_{i+1}"
        dest = out_dir / f"canva_{args.design}{suffix}.{ext}"
        with urlopen(url, timeout=120) as r:
            dest.write_bytes(r.read())
        saved.append(dest)
        print(f"  ✓ {dest}")

    if args.drive_folder:
        _upload_drive(saved, args.drive_folder)

    print(f"\nXong: {len(saved)} file.")


def _upload_drive(files, folder_id):
    try:
        from google.oauth2 import service_account
        from googleapiclient.discovery import build
        from googleapiclient.http import MediaFileUpload
    except ImportError:
        raise SystemExit("Thiếu thư viện Google. Chạy: python setup.py")
    sa_path = ROOT / "config" / "sa-workspace.json"
    creds = service_account.Credentials.from_service_account_file(
        str(sa_path), scopes=["https://www.googleapis.com/auth/drive"])
    svc = build("drive", "v3", credentials=creds)
    for f in files:
        meta = {"name": f.name, "parents": [folder_id]}
        media = MediaFileUpload(str(f), resumable=False)
        created = svc.files().create(body=meta, media_body=media, fields="id,webViewLink").execute()
        print(f"  ↑ Drive: {created.get('webViewLink') or created.get('id')}")


def main():
    p = argparse.ArgumentParser(description="Lấy ảnh từ Canva → máy/Drive")
    sub = p.add_subparsers(dest="cmd", required=True)

    pl = sub.add_parser("list", help="Liệt kê design")
    pl.add_argument("--query", help="Lọc theo từ khóa tên design")
    pl.add_argument("--limit", type=int, default=0, help="Số lượng tối đa")
    pl.set_defaults(func=cmd_list)

    pe = sub.add_parser("export", help="Xuất 1 design ra ảnh")
    pe.add_argument("--design", required=True, help="Design ID (lấy từ lệnh list)")
    pe.add_argument("--format", default="png", choices=["png", "jpg", "jpeg", "pdf"])
    pe.add_argument("--quality", type=int, default=90, help="Chất lượng JPG (1-100)")
    pe.add_argument("--out", default="Raw Data/_canva", help="Thư mục lưu (mặc định Raw Data/_canva)")
    pe.add_argument("--drive-folder", help="Folder ID trên Drive để đẩy lên (share Editor cho SA)")
    pe.set_defaults(func=cmd_export)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
