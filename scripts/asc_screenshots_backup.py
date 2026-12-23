#!/usr/bin/env python3
"""Sao lưu ảnh listing App Store (mọi ô ảnh, mọi ngôn ngữ của MỘT version) ở ĐỘ PHÂN GIẢI GỐC trước khi đẩy ghi đè. CHỈ ĐỌC.

Vì sao có: đẩy screenshot xoá ảnh cũ rồi mới tải ảnh mới, và bản nháp Apple không khôi phục được qua API — muốn quay về chỉ còn
file đã lưu. Quy tắc: backup TRƯỚC khi đẩy (`.claude/rules/aso-store-push.md` §1). Play có script tương ứng: play_screenshots_backup.mjs.

  python scripts/asc_screenshots_backup.py --product AA                       # version đang sửa được (PREPARE_FOR_SUBMISSION…)
  python scripts/asc_screenshots_backup.py --product AA --version 2.2.0 --locales vi,en-US
  python scripts/asc_screenshots_backup.py --product AA --out products/AA/scratchpad/aso-backup/ios-trước-2.2.0

Ra: <out>/<locale>/<displayType>/NN.png + <out>/manifest.json (tên file, kích thước, id). Mặc định <out> =
products/<MÃ>/scratchpad/aso-backup/ios_<version>_<giờ> (scratchpad không vào git — ảnh gốc nặng hàng trăm MB).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from asc_pull import APP_ID, BASE, Client, load_asc_cfg, make_token  # noqa: E402
from product import product_root  # noqa: E402

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass

EDITABLE = {"PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED", "WAITING_FOR_REVIEW", "READY_FOR_REVIEW"}


def pick_version(cl: Client, wanted: str | None) -> tuple[str, str]:
    versions = cl.get_all_data(f"{BASE}/apps/{APP_ID}/appStoreVersions?limit=50")
    for v in versions:
        a = v["attributes"]
        state = a.get("appStoreState") or a.get("appVersionState") or ""
        if (wanted and a.get("versionString") == wanted) or (not wanted and state in EDITABLE):
            return v["id"], a.get("versionString", "?")
    raise SystemExit(f"Không thấy version {wanted or 'đang sửa được'} của app {APP_ID} (có: {[v['attributes'].get('versionString') for v in versions[:6]]})")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (hoặc PROJECT_CODE)")
    ap.add_argument("--version", help="versionString cần sao lưu (mặc định: version đang sửa được)")
    ap.add_argument("--locales", help="chỉ các ngôn ngữ này (csv)")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()

    kid, p8, iss = load_asc_cfg()
    cl = Client(make_token(kid, p8, iss))
    vid, vstr = pick_version(cl, a.version)
    out = a.out or (product_root() / "scratchpad" / "aso-backup" / f"ios_{vstr}_{dt.datetime.now().strftime('%Y%m%d-%H%M%S')}")
    only = set(a.locales.split(",")) if a.locales else None
    locs = cl.get_all_data(f"{BASE}/appStoreVersions/{vid}/appStoreVersionLocalizations?limit=200")
    man: dict = {"version": vstr, "versionId": vid, "at": dt.datetime.now().isoformat(timespec="seconds"), "locales": {}}
    failed = 0
    for l in locs:
        loc = l["attributes"]["locale"]
        if only and loc not in only:
            continue
        for s in cl.get_all_data(f"{BASE}/appStoreVersionLocalizations/{l['id']}/appScreenshotSets?limit=50"):
            dtype = s["attributes"]["screenshotDisplayType"]
            shots = cl.get_all_data(f"{BASE}/appScreenshotSets/{s['id']}/appScreenshots?limit=50")
            for i, sh in enumerate(shots, 1):
                at = sh["attributes"]
                ia = at.get("imageAsset") or {}
                if not ia.get("templateUrl"):
                    print(f"  bỏ qua {loc}/{dtype}/{i}: chưa có imageAsset (ảnh chưa xử lý xong)")
                    failed += 1
                    continue
                url = ia["templateUrl"].replace("{w}", str(ia["width"])).replace("{h}", str(ia["height"])).replace("{f}", "png")
                d = out / loc / dtype
                d.mkdir(parents=True, exist_ok=True)
                f = d / f"{i:02d}.png"
                try:
                    f.write_bytes(urllib.request.urlopen(url, timeout=90).read())
                except Exception as e:  # noqa: BLE001
                    print(f"  LỖI tải {loc}/{dtype}/{i}: {e}")
                    failed += 1
                    continue
                man["locales"].setdefault(loc, {}).setdefault(dtype, []).append(
                    {"file": str(f.relative_to(out)).replace("\\", "/"), "name": at.get("fileName"), "w": ia["width"], "h": ia["height"], "id": sh["id"], "md5": at.get("sourceFileChecksum")})
            print(f"{loc} {dtype}: {len(shots)} ảnh")
    out.mkdir(parents=True, exist_ok=True)
    (out / "manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    n = sum(len(v) for d in man["locales"].values() for v in d.values())
    print(f"\nĐã sao lưu {n} ảnh của version {vstr} → {out}" + (f" (⚠ {failed} ảnh không lấy được)" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
