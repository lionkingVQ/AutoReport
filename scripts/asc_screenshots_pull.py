#!/usr/bin/env python3
"""Pull App Store Connect default listing screenshots for one app version (iPhone + iPad + mọi loại máy).

Mặc định lấy đúng MỘT bản đang ở PREPARE_FOR_SUBMISSION (bản chưa submit) của app khai trong
config/projects.json; `--version` để chỉ rõ số bản, `--state` để đọc bản ở trạng thái khác
(vd READY_FOR_SALE). Không đoán: có 0 hoặc >1 bản khớp thì dừng và in danh sách ứng viên.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from asc_pull import APP_ID, BASE, Client, load_asc_cfg, make_token

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[0]))
from product import product_info_dir  # noqa: E402

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = product_info_dir("aso-screenshots-live-asc")
TARGET_VERSION = ""  # rỗng = bất kỳ bản nào ở TARGET_STATE (đặt bằng --version)
TARGET_STATE = "PREPARE_FOR_SUBMISSION"
TARGET_PLATFORM = "IOS"


def _relative(path: Path) -> str:
    return str(path.relative_to(ROOT)).replace("\\", "/")


def _safe_part(value: str, fallback: str) -> str:
    text = str(value or "").strip() or fallback
    text = re.sub(r"[<>:\"/\\|?*\x00-\x1f]+", "_", text)
    text = re.sub(r"\s+", " ", text).strip(" .")
    return text[:160] or fallback


def _attr(resource: dict, *names: str):
    attrs = resource.get("attributes") or {}
    for name in names:
        value = attrs.get(name)
        if value not in (None, ""):
            return value
    return ""


def _get_json_retry(cl: Client, url: str, tries: int = 4) -> dict:
    last_error = ""
    for attempt in range(tries):
        try:
            return cl.get_json(url)
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_error = str(exc)
            print(f"[retry json {attempt + 1}/{tries}] {url} | {last_error}", file=sys.stderr, flush=True)
            time.sleep(3 + attempt * 3)
    raise SystemExit(f"ASC JSON request failed after {tries}: {url} | {last_error}")


def _all_pages(cl: Client, url: str) -> list[dict]:
    items: list[dict] = []
    while url:
        payload = _get_json_retry(cl, url)
        data = payload.get("data") or []
        if isinstance(data, list):
            items.extend(data)
        elif isinstance(data, dict):
            items.append(data)
        url = ((payload.get("links") or {}).get("next") or "")
    return items


def _write_json_atomic(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def _image_format(attrs: dict, image: dict) -> str:
    candidates = [
        image.get("fileType"),
        image.get("format"),
        attrs.get("fileType"),
        attrs.get("format"),
    ]
    file_name = str(attrs.get("fileName") or image.get("fileName") or "")
    if "." in file_name:
        candidates.append(Path(file_name).suffix.lstrip("."))
    for value in candidates:
        text = str(value or "").strip().lower().lstrip(".")
        if text in {"png", "jpg", "jpeg"}:
            return "jpg" if text == "jpeg" else text
    return "png"


def _image_url(attrs: dict) -> tuple[str, str, int | None, int | None]:
    image = attrs.get("imageAsset") or {}
    template_url = str(image.get("templateUrl") or "")
    width = image.get("width") or attrs.get("width")
    height = image.get("height") or attrs.get("height")
    fmt = _image_format(attrs, image)

    try:
        width_int = int(width) if width not in (None, "") else None
        height_int = int(height) if height not in (None, "") else None
    except (TypeError, ValueError):
        width_int, height_int = None, None

    if not template_url:
        return "", fmt, width_int, height_int

    url = template_url
    if width_int and height_int:
        url = url.replace("{w}", str(width_int)).replace("{h}", str(height_int))
    url = url.replace("{f}", fmt).replace("{c}", "bb")
    return url, fmt, width_int, height_int


def _download(url: str, out_path: Path, tries: int = 3, force: bool = False) -> str:
    if out_path.exists() and out_path.stat().st_size > 0 and not force:
        return "exists"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    last_error = ""
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "mazii-asc-screenshot-puller/1.0"})
            with urllib.request.urlopen(req, timeout=90) as response:
                out_path.write_bytes(response.read())
            return "downloaded"
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, OSError) as exc:
            last_error = str(exc)
            if isinstance(exc, urllib.error.HTTPError):
                last_error = f"HTTP {exc.code}: {exc.read()[:300]!r}"
            time.sleep(2 + attempt * 2)
    return f"failed: {last_error}"


def _find_target_version(cl: Client) -> dict:
    query = {"filter[platform]": TARGET_PLATFORM, "limit": "200"}
    if TARGET_VERSION:
        query["filter[versionString]"] = TARGET_VERSION
    params = urllib.parse.urlencode(query)
    versions = _all_pages(cl, f"{BASE}/apps/{APP_ID}/appStoreVersions?{params}")
    matches = []
    for version in versions:
        attrs = version.get("attributes") or {}
        if (
            (not TARGET_VERSION or str(attrs.get("versionString") or "") == TARGET_VERSION)
            and str(attrs.get("appStoreState") or "") == TARGET_STATE
            and str(attrs.get("platform") or TARGET_PLATFORM) == TARGET_PLATFORM
        ):
            matches.append(version)

    if len(matches) == 1:
        return matches[0]

    diagnostic = [
        {
            "id": item.get("id", ""),
            "versionString": _attr(item, "versionString"),
            "appStoreState": _attr(item, "appStoreState"),
            "platform": _attr(item, "platform"),
        }
        for item in versions
    ]
    raise SystemExit(
        "Expected exactly one ASC version "
        f"{TARGET_VERSION or '<bất kỳ>'}/{TARGET_STATE}/{TARGET_PLATFORM}; found {len(matches)}. "
        f"Candidates returned by versionString query: {json.dumps(diagnostic, ensure_ascii=False)}"
    )


def _localizations_for_version(cl: Client, version_id: str) -> list[dict]:
    return _all_pages(cl, f"{BASE}/appStoreVersions/{version_id}/appStoreVersionLocalizations?limit=200")


def _screenshot_sets_for_localization(cl: Client, localization_id: str) -> list[dict]:
    return _all_pages(cl, f"{BASE}/appStoreVersionLocalizations/{localization_id}/appScreenshotSets?limit=200")


def _screenshots_for_set(cl: Client, set_id: str) -> list[dict]:
    return _all_pages(cl, f"{BASE}/appScreenshotSets/{set_id}/appScreenshots?limit=200")


def pull(force: bool = False, dry_run: bool = False) -> dict:
    key_id, p8, issuer_id = load_asc_cfg()
    cl = Client(make_token(key_id, p8, issuer_id))
    version = _find_target_version(cl)
    version_id = str(version.get("id") or "")
    version_attrs = version.get("attributes") or {}

    manifest = {
        "generatedAt": dt.datetime.now(dt.timezone.utc).isoformat(),
        "appId": APP_ID,
        "version": {
            "id": version_id,
            "versionString": version_attrs.get("versionString") or "",
            "appStoreState": version_attrs.get("appStoreState") or "",
            "platform": version_attrs.get("platform") or "",
        },
        "outputRoot": _relative(OUT_DIR),
        "locales": [],
        "groups": {},
        "groupCount": 0,
        "screenshotCount": 0,
        "availableCount": 0,
        "failedCount": 0,
        "filePattern": "products/<MÃ>/product-info/aso-screenshots-live-asc/{locale}/{displayType}/{position:02d}.png",
        "errors": [],
    }

    localizations = _localizations_for_version(cl, version_id)
    for loc in localizations:
        loc_id = str(loc.get("id") or "")
        locale = str(_attr(loc, "locale") or "unknown")
        manifest["locales"].append(locale)
        manifest["groups"].setdefault(locale, {})
        print(f"ASC locale {locale}: localization={loc_id}", flush=True)

        for ss_set in _screenshot_sets_for_localization(cl, loc_id):
            set_id = str(ss_set.get("id") or "")
            display_type = str(_attr(ss_set, "screenshotDisplayType", "displayType") or "unknown")
            screenshots = _screenshots_for_set(cl, set_id)
            manifest["groups"][locale][display_type] = len(screenshots)

            for position, shot in enumerate(screenshots, start=1):
                attrs = shot.get("attributes") or {}
                url, fmt, width, height = _image_url(attrs)
                out_path = OUT_DIR / _safe_part(locale, "locale") / _safe_part(display_type, "displayType") / f"{position:02d}.png"
                status = "dry-run"
                if not url:
                    status = "failed: missing imageAsset.templateUrl"
                    manifest["failedCount"] += 1
                    manifest["errors"].append(
                        {
                            "locale": locale,
                            "displayType": display_type,
                            "position": position,
                            "screenshotId": shot.get("id", ""),
                            "error": status,
                        }
                    )
                elif not dry_run:
                    status = _download(url, out_path, force=force)
                    if not (status in {"downloaded", "exists"}):
                        manifest["failedCount"] += 1
                        manifest["errors"].append(
                            {
                                "locale": locale,
                                "displayType": display_type,
                                "position": position,
                                "screenshotId": shot.get("id", ""),
                                "error": status,
                            }
                        )
                    else:
                        manifest["availableCount"] += 1
                else:
                    manifest["availableCount"] += 1
            manifest["screenshotCount"] += len(screenshots)
            print(f"  {display_type}: {len(screenshots)} screenshots", flush=True)

    manifest["locales"] = list(dict.fromkeys(manifest["locales"]))
    manifest["groupCount"] = sum(len(value) for value in manifest["groups"].values())
    if not dry_run:
        _write_json_atomic(OUT_DIR / "manifest.json", manifest)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="Pull ASC default listing screenshots for one app version.")
    parser.add_argument("--version", default="", help="Số bản (vd 2.2.0). Bỏ trống = bản duy nhất đang ở --state.")
    parser.add_argument("--state", default="PREPARE_FOR_SUBMISSION", help="appStoreState cần đọc (mặc định PREPARE_FOR_SUBMISSION).")
    parser.add_argument("--force", action="store_true", help="Re-download files that already exist.")
    parser.add_argument("--dry-run", action="store_true", help="Call ASC but do not write files.")
    args = parser.parse_args()
    global TARGET_VERSION, TARGET_STATE
    TARGET_VERSION, TARGET_STATE = args.version.strip(), args.state.strip()

    manifest = pull(force=args.force, dry_run=args.dry_run)
    print(
        "ASC screenshots pull: "
        f"version={manifest['version']['versionString']} "
        f"state={manifest['version']['appStoreState']} "
        f"locales={len(manifest['locales'])} "
        f"groups={manifest['groupCount']} "
        f"screenshots={manifest['screenshotCount']} "
        f"errors={len(manifest['errors'])} "
        f"manifest={_relative(OUT_DIR / 'manifest.json')}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
