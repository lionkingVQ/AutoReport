#!/usr/bin/env python3
"""Creative asset của App Store (Header trang sản phẩm + ảnh Search Result, iOS/iPadOS 27+) và gỡ app preview — qua App Asset Library API của Apple (đọc 23/10/2026).

  python scripts/asc_creative_assets.py --product AA --status [--json <file>]               # CHỈ ĐỌC: thư viện asset, version/ngôn ngữ, placement + app preview hiện có
  python scripts/asc_creative_assets.py --product AA --backup-previews [--out <thư mục>]    # ghi hồ sơ + tải bản sao video app preview của version đang sửa được (TRƯỚC khi gỡ)
  python scripts/asc_creative_assets.py --product AA --remove-iphone-previews --confirm [--backup-dir <thư mục>]
  python scripts/asc_creative_assets.py --product AA --push-creative --header <png> --search-root <thư mục chứa <locale>/search-result_3840x2560.png> [--locales a,b] [--dry-run] --confirm

Quy tắc: KHÔNG tự submit review (placement đi qua App Review cùng version cha — nộp là quyết định của Leader). Mọi lệnh GHI cần --confirm (bỏ --confirm = chỉ in kế hoạch).
Gỡ app preview = XOÁ PLACEMENT (video vẫn nằm trong thư viện asset của app → đặt lại được bất cứ lúc nào), không xoá asset; bắt buộc đã có hồ sơ backup.
Luồng upload ảnh: POST appAssetLibraryImages (đặt chỗ, category CREATIVE_ASSETS) → PUT từng uploadOperation → PATCH uploaded=true → chờ PREPARE_FOR_SUBMISSION (so specId) →
POST appAssetLibraryPlacements (PRODUCT_PAGE_HEADER_ASSET / APP_STORE_SEARCH_RESULTS_ASSET, group DEFAULT_PROFILE, mỗi ngôn ngữ 1 cái; có sẵn khác ảnh → xoá placement cũ rồi tạo lại).
Idempotent: asset đặt tên `referenceName` theo sha256 file → chạy lại không tạo trùng.
Locale → bộ chữ Search Result theo copy_deck_i18n.json store_map (đã export sẵn ở Finalized/aso/creative-assets/search-result/<locale>/).
Tài liệu: developer.apple.com/documentation/appstoreconnectapi/{understanding-the-app-asset-library, uploading-and-managing-image-assets, placing-assets-on-your-app-store-surfaces, discovering-asset-specifications}.
Khoá: cùng khoá/nhà Apple với asc_push_version_screenshots.mjs (config/asc-accounts.json); cần vai trò Account Holder/Admin/App Manager."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import shutil
import subprocess
import sys
import time
import urllib.error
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

EDITABLE = {"PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED", "INVALID_BINARY"}
HEADER, SEARCH = "PRODUCT_PAGE_HEADER_ASSET", "APP_STORE_SEARCH_RESULTS_ASSET"
GROUP = "DEFAULT_PROFILE"
ROOT = Path(__file__).resolve().parents[1]
PRODUCT = product_root().name     # mã sản phẩm đang xét (đặt tên asset trong thư viện)


class Api:
    def __init__(self, cl: Client):
        self.cl = cl

    def req(self, method: str, path: str, body: dict | None = None, tries: int = 4) -> tuple[int, dict]:
        url = path if path.startswith("http") else f"{BASE}{path}"
        data = json.dumps(body).encode() if body is not None else None
        for i in range(tries):
            r = urllib.request.Request(url, data=data, method=method, headers={"Authorization": f"Bearer {self.cl.token}", "Accept": "application/json",
                                                                              **({"Content-Type": "application/json"} if data else {})})
            try:
                with urllib.request.urlopen(r, timeout=180) as resp:
                    raw = resp.read()
                    return resp.status, (json.loads(raw) if raw else {})
            except urllib.error.HTTPError as e:
                raw = e.read()
                if e.code in (429, 500, 502, 503, 504) and i < tries - 1 and (method in ("GET", "PATCH", "DELETE", "PUT") or e.code == 429):
                    time.sleep([2, 5, 10, 20][i])
                    continue
                try:
                    j = json.loads(raw)
                except Exception:
                    j = {"raw": raw[:400].decode("utf-8", "replace")}
                return e.code, j
        raise SystemExit("hết lượt thử")

    def ok(self, method: str, path: str, body: dict | None = None) -> dict:
        st, j = self.req(method, path, body)
        if st >= 300:
            raise SystemExit(f"{method} {path} -> HTTP {st}\n{json.dumps(j, ensure_ascii=False)[:1200]}")
        return j

    def all(self, path: str) -> list[dict]:
        out, url = [], path
        while url:
            j = self.ok("GET", url)
            out += j.get("data", [])
            url = j.get("links", {}).get("next") or ""
        return out


def pick_version(api: Api, wanted: str | None):
    versions = api.all(f"/apps/{APP_ID}/appStoreVersions?filter[platform]=IOS&limit=50")
    rows = [(v["id"], v["attributes"].get("versionString"), v["attributes"].get("appStoreState") or v["attributes"].get("appVersionState")) for v in versions]
    for vid, vs, st in rows:
        if (wanted and vs == wanted) or (not wanted and st in EDITABLE):
            return vid, vs, st, rows
    raise SystemExit(f"Không thấy version {wanted or 'đang sửa được'}: {rows}")


def localizations(api: Api, vid: str) -> dict[str, str]:
    return {l["attributes"]["locale"]: l["id"] for l in api.all(f"/appStoreVersions/{vid}/appStoreVersionLocalizations?limit=200")}


def placements(api: Api, loc_id: str) -> list[dict]:
    return api.all(f"/appStoreVersionLocalizations/{loc_id}/placements?limit=200&include=image,video")


def status(api: Api, vid: str, vstr: str) -> dict:
    out: dict = {"version": vstr}
    st, lib = api.req("GET", f"/apps/{APP_ID}/assetLibrary")
    out["assetLibrary"] = {"status": st, "id": (lib.get("data") or {}).get("id")}
    st, ref = api.req("GET", "/appAssetLibraryRefData")
    out["ref"] = ref["data"][0]["attributes"] if st == 200 and ref.get("data") else {"error": [st, ref]}
    out["localizations"] = []
    for loc, lid in localizations(api, vid).items():
        row = {"locale": loc, "id": lid}
        s2, pl = api.req("GET", f"/appStoreVersionLocalizations/{lid}/placements?limit=200&include=image,video")
        row["placements"] = ([(p["attributes"].get("placementType"), p["attributes"].get("placementGroup"), p["attributes"].get("state"), p["id"],
                               ((p.get("relationships", {}).get("image") or p.get("relationships", {}).get("video") or {}).get("data") or {}).get("id")) for p in pl.get("data", [])]
                             if s2 == 200 else [s2, pl])
        s3, ps = api.req("GET", f"/appStoreVersionLocalizations/{lid}/appPreviewSets?include=appPreviews&limit=50")
        if s3 == 200:
            incl = {i["id"]: i for i in ps.get("included", []) if i["type"] == "appPreviews"}
            row["appPreviewSets"] = [{"id": s["id"], "previewType": s["attributes"].get("previewType"),
                                      "previews": [{"id": r["id"], "file": (incl.get(r["id"]) or {}).get("attributes", {}).get("fileName")}
                                                   for r in (s.get("relationships", {}).get("appPreviews", {}).get("data") or [])]} for s in ps.get("data", [])]
        out["localizations"].append(row)
    return out


def find_ffmpeg() -> str | None:
    for c in (ROOT / "tools" / "bin" / "ffmpeg.exe", ROOT / "tools" / "bin" / "ffmpeg"):
        if c.exists():
            return str(c)
    return shutil.which("ffmpeg")


def backup_previews(api: Api, vid: str, vstr: str, out: Path) -> Path:
    out.mkdir(parents=True, exist_ok=True)
    ff = find_ffmpeg()
    manifest = {"app": APP_ID, "version": vstr, "date": dt.datetime.now().isoformat(timespec="seconds"), "items": []}
    for loc, lid in localizations(api, vid).items():
        for p in placements(api, lid):
            a = p["attributes"]
            if a.get("placementType") != "APP_PREVIEW":
                continue
            vref = (p.get("relationships", {}).get("video") or {}).get("data") or {}
            vid_ = vref.get("id")
            vj = api.ok("GET", f"/appAssetLibraryVideos/{vid_}")["data"]["attributes"] if vid_ else {}
            item = {"locale": loc, "localizationId": lid, "placementId": p["id"], "placementGroup": a.get("placementGroup"), "libraryVideoId": vid_,
                    "fileName": vj.get("fileName"), "fileSize": vj.get("fileSize"), "referenceName": vj.get("referenceName"), "specId": vj.get("specId"),
                    "state": vj.get("state"), "previewFrameTimeCode": vj.get("previewFrameTimeCode"), "videoAsset": vj.get("videoAsset"), "copy": None}
            url = vj.get("videoAsset")
            if url and ff:
                dest = out / loc / (a.get("placementGroup") or "x") / (Path(vj.get("fileName") or "preview").stem + "_copy.mp4")
                dest.parent.mkdir(parents=True, exist_ok=True)
                r = subprocess.run([ff, "-y", "-loglevel", "error", "-i", url, "-c", "copy", str(dest)], capture_output=True, text=True)
                if r.returncode == 0 and dest.exists() and dest.stat().st_size > 0:
                    item["copy"] = {"path": str(dest.relative_to(out)), "bytes": dest.stat().st_size, "sha256": hashlib.sha256(dest.read_bytes()).hexdigest(), "note": "tải từ luồng HLS của Apple (-c copy), không phải file .mov gốc"}
                else:
                    item["copy_error"] = (r.stderr or "")[-300:]
            manifest["items"].append(item)
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    if any(not it.get("copy") for it in manifest["items"]):      # ffmpeg trực tiếp hỏng (Windows, https apptrailers) → tải HLS bằng urllib
        subprocess.run([sys.executable, str(Path(__file__).with_name("asc_preview_hls_download.py")), str(out / "manifest.json")], check=False)
        manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    print(f"backup: {len(manifest['items'])} app preview → {out}")
    for it in manifest["items"]:
        print("  ", it["locale"], it["placementGroup"], it["fileName"], it["fileSize"], "bản sao:", (it.get("copy") or {}).get("bytes"), it.get("copy_error", ""))
    return out


def remove_iphone_previews(api: Api, vid: str, vstr: str, backup_dir: Path | None, confirm: bool) -> int:
    if backup_dir is None or not (backup_dir / "manifest.json").exists():
        raise SystemExit("Chưa có hồ sơ backup app preview (--backup-dir <thư mục có manifest.json>). Chạy --backup-previews trước.")
    mf = json.loads((backup_dir / "manifest.json").read_text(encoding="utf-8"))
    known = {it["placementId"] for it in mf["items"]}
    todo = []
    for loc, lid in localizations(api, vid).items():
        for p in placements(api, lid):
            a = p["attributes"]
            if a.get("placementType") == "APP_PREVIEW" and str(a.get("placementGroup", "")).startswith("IPHONE"):
                if p["id"] not in known:
                    raise SystemExit(f"Placement {p['id']} ({loc}) không có trong hồ sơ backup — chạy lại --backup-previews")
                todo.append((loc, lid, p["id"], a.get("placementGroup")))
    print(f"version {vstr}: {len(todo)} app preview iPhone sẽ gỡ:", [(t[0], t[3]) for t in todo])
    if not confirm:
        print("(chưa có --confirm → không gỡ gì)")
        return 0
    for loc, lid, pid, grp in todo:
        st, j = api.req("DELETE", f"/appAssetLibraryPlacements/{pid}")
        print(f"  DELETE placement {pid} ({loc} {grp}) -> {st}", "" if st in (200, 204) else json.dumps(j, ensure_ascii=False)[:500])
        if st not in (200, 204):
            return 1
    # kiểm lại: placement + bộ preview kiểu cũ
    left = []
    for loc, lid in localizations(api, vid).items():
        left += [(loc, p["attributes"]["placementGroup"]) for p in placements(api, lid) if p["attributes"].get("placementType") == "APP_PREVIEW" and str(p["attributes"].get("placementGroup", "")).startswith("IPHONE")]
        ps = api.ok("GET", f"/appStoreVersionLocalizations/{lid}/appPreviewSets?include=appPreviews&limit=50")
        for s in ps.get("data", []):
            if str(s["attributes"].get("previewType", "")).startswith("IPHONE"):
                for r in s.get("relationships", {}).get("appPreviews", {}).get("data") or []:
                    left.append((loc, f"legacy {s['attributes']['previewType']} {r['id']}"))
    print("còn lại sau khi gỡ:", left or "không còn app preview iPhone nào")
    return 0 if not left else 2


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def spec_ids(api: Api, ptype: str) -> list[str]:
    ref = api.ok("GET", "/appAssetLibraryRefData")["data"][0]["attributes"]
    for p in ref["placementTypes"]:
        if p["placementTypeId"] == ptype:
            return [s for m in p["specMappings"] if m["placementGroupId"] == GROUP for s in m["specs"]]
    raise SystemExit(f"Ref data không có placement {ptype}")


def ensure_image(api: Api, lib_id: str, path: Path, ref_name: str, expect_specs: list[str], dry: bool) -> str | None:
    existing = api.all(f"/appAssetLibraries/{lib_id}/images?filter[referenceName]={urllib.request.quote(ref_name)}&limit=50")
    for e in existing:
        if e["attributes"].get("state") != "FAILED":
            print(f"  asset có sẵn: {ref_name} ({e['attributes'].get('state')}) {e['id']}")
            return e["id"]
    data = path.read_bytes()
    print(f"  tạo asset {ref_name} · {path.name} · {len(data) / 1e6:.2f} MB")
    if dry:
        return None
    body = {"data": {"type": "appAssetLibraryImages", "attributes": {"fileName": path.name, "fileSize": len(data), "category": "CREATIVE_ASSETS", "referenceName": ref_name},
                     "relationships": {"assetLibrary": {"data": {"type": "appAssetLibraries", "id": lib_id}}}}}
    j = api.ok("POST", "/appAssetLibraryImages", body)["data"]
    iid = j["id"]
    for op in j["attributes"]["uploadOperations"]:
        chunk = data[op["offset"]: op["offset"] + op["length"]]
        hdr = {h["name"]: h["value"] for h in op.get("requestHeaders", [])}
        for att in range(3):
            r = urllib.request.Request(op["url"], data=chunk, method=op.get("method", "PUT"), headers=hdr)
            try:
                with urllib.request.urlopen(r, timeout=300):
                    break
            except urllib.error.HTTPError as e:
                if e.code >= 500 and att < 2:
                    time.sleep(3 * (att + 1))
                    continue
                raise SystemExit(f"upload {path.name} lỗi HTTP {e.code}: {e.read()[:300]!r}")
    api.ok("PATCH", f"/appAssetLibraryImages/{iid}", {"data": {"type": "appAssetLibraryImages", "id": iid, "attributes": {"uploaded": True}}})
    t0 = time.time()
    while time.time() - t0 < 600:
        a = api.ok("GET", f"/appAssetLibraryImages/{iid}")["data"]["attributes"]
        if a["state"] == "PREPARE_FOR_SUBMISSION":
            if expect_specs and a.get("specId") not in expect_specs:
                raise SystemExit(f"{path.name}: Apple xếp vào spec {a.get('specId')} không nằm trong {expect_specs}")
            print(f"  ✓ {path.name} xử lý xong · specId {a.get('specId')} · {a.get('imageAsset', {}).get('width')}x{a.get('imageAsset', {}).get('height')}")
            return iid
        if a["state"] == "FAILED":
            raise SystemExit(f"{path.name} FAILED: {a.get('stateDetails')}")
        time.sleep(3)
    raise SystemExit(f"{path.name}: quá 10 phút chưa xử lý xong")


def place(api: Api, loc: str, lid: str, ptype: str, image_id: str, dry: bool) -> str:
    cur = [p for p in placements(api, lid) if p["attributes"].get("placementType") == ptype and p["attributes"].get("placementGroup") == GROUP]
    for p in cur:
        cur_img = ((p.get("relationships", {}).get("image") or {}).get("data") or {}).get("id")
        if cur_img == image_id:
            return "đã đúng"
        print(f"    {loc} {ptype}: thay placement cũ {p['id']} (ảnh {cur_img})")
        if not dry:
            st, j = api.req("DELETE", f"/appAssetLibraryPlacements/{p['id']}")
            if st not in (200, 204):
                raise SystemExit(f"xoá placement cũ lỗi {st}: {json.dumps(j, ensure_ascii=False)[:400]}")
    if dry:
        return "sẽ tạo"
    body = {"data": {"type": "appAssetLibraryPlacements", "attributes": {"placementType": ptype, "placementGroup": GROUP},
                     "relationships": {"image": {"data": {"type": "appAssetLibraryImages", "id": image_id}},
                                       "appStoreVersionLocalization": {"data": {"type": "appStoreVersionLocalizations", "id": lid}}}}}
    j = api.ok("POST", "/appAssetLibraryPlacements", body)["data"]
    return f"tạo {j['id']} ({j['attributes'].get('state')})"


def push_creative(api: Api, vid: str, vstr: str, header: Path, search_root: Path, only: set[str] | None, dry: bool) -> int:
    lib_id = api.ok("GET", f"/apps/{APP_ID}/assetLibrary")["data"]["id"]
    locs = localizations(api, vid)
    if only:
        locs = {k: v for k, v in locs.items() if k in only}
    miss = [l for l in locs if not (search_root / l / "search-result_3840x2560.png").exists()]
    if miss:
        raise SystemExit(f"thiếu ảnh Search Result của: {miss} trong {search_root}")
    hspecs, sspecs = spec_ids(api, HEADER), spec_ids(api, SEARCH)
    stamp = dt.date.today().isoformat()
    print(f"version {vstr} · {len(locs)} ngôn ngữ · thư viện {lib_id}{' · DRY-RUN' if dry else ''}")
    hid = ensure_image(api, lib_id, header, f"{PRODUCT} header 21x9 {sha(header)[:8]} ({stamp})", hspecs, dry)
    by_hash: dict[str, str | None] = {}
    log = {"version": vstr, "date": dt.datetime.now().isoformat(timespec="seconds"), "header": {"file": str(header), "sha256": sha(header), "image": hid}, "locales": {}}
    for loc, lid in locs.items():
        f = search_root / loc / "search-result_3840x2560.png"
        h = sha(f)
        if h not in by_hash:
            by_hash[h] = ensure_image(api, lib_id, f, f"{PRODUCT} search 3x2 {loc} {h[:8]} ({stamp})", sspecs, dry)
        sid = by_hash[h]
        r1 = place(api, loc, lid, HEADER, hid, dry) if hid else "sẽ tạo (dry)"
        r2 = place(api, loc, lid, SEARCH, sid, dry) if sid else "sẽ tạo (dry)"
        print(f"  {loc:6s} header: {r1} · search: {r2}")
        log["locales"][loc] = {"search_sha256": h, "search_image": sid, "header": r1, "search": r2}
    if not dry:
        d = product_root() / "Finalized" / "aso" / "_logs"
        d.mkdir(parents=True, exist_ok=True)
        p = d / f"ios-creative-assets_{dt.datetime.now().strftime('%Y%m%d-%H%M%S')}.json"
        p.write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        print("log:", p)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product")
    ap.add_argument("--version")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--json", type=Path)
    ap.add_argument("--backup-previews", action="store_true")
    ap.add_argument("--remove-iphone-previews", action="store_true")
    ap.add_argument("--push-creative", action="store_true")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--backup-dir", type=Path)
    ap.add_argument("--header", type=Path)
    ap.add_argument("--search-root", type=Path)
    ap.add_argument("--locales")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--confirm", action="store_true")
    a = ap.parse_args()
    kid, p8, iss = load_asc_cfg()
    api = Api(Client(make_token(kid, p8, iss)))
    vid, vstr, vstate, rows = pick_version(api, a.version)
    print(f"app {APP_ID} · version {vstr} ({vstate}) · các version: {[(r[1], r[2]) for r in rows[:5]]}")
    if a.backup_previews:
        out = a.out or (product_root() / "scratchpad" / "aso-backup" / f"ios_previews_{vstr}_{dt.datetime.now().strftime('%Y%m%d-%H%M%S')}")
        backup_previews(api, vid, vstr, out)
        return 0
    if a.remove_iphone_previews:
        return remove_iphone_previews(api, vid, vstr, a.backup_dir, a.confirm)
    if a.push_creative:
        if not (a.header and a.search_root):
            raise SystemExit("--push-creative cần --header và --search-root")
        dry = a.dry_run or not a.confirm
        if not a.confirm and not a.dry_run:
            print("(chưa có --confirm → chạy ở chế độ dry-run)")
        return push_creative(api, vid, vstr, a.header.resolve(), a.search_root.resolve(), set(a.locales.split(",")) if a.locales else None, dry)
    res = status(api, vid, vstr)
    ref = res.pop("ref", None)
    if a.json:
        a.json.parent.mkdir(parents=True, exist_ok=True)
        a.json.write_text(json.dumps({"status": res, "ref": ref}, ensure_ascii=False, indent=1), encoding="utf-8")
    for l in res["localizations"]:
        print(l["locale"], [(p[0], p[1], p[2]) for p in l["placements"] if isinstance(p, (list, tuple)) and p and p[0] in ("APP_PREVIEW", HEADER, SEARCH)] if isinstance(l["placements"], list) else l["placements"],
              "| preview sets:", [(s["previewType"], len(s["previews"])) for s in l.get("appPreviewSets", [])])
    return 0


if __name__ == "__main__":
    sys.exit(main())
