#!/usr/bin/env python3
"""Pull App Store Connect Custom Product Page metadata and screenshots.

The script reuses auth helpers from scripts/asc_pull.py and writes a local
manifest plus screenshot files under:

  Raw Data/UA/ASO/App Store Connect/CPP/<cpp_id>/<locale>/<fileName>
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

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
ASC_DIR = raw_dir("UA", "ASO", "App Store Connect", code=PROJECT)
OUT_DIR = ASC_DIR / "CPP"
SNAPSHOT_DIR = OUT_DIR / "_snapshots"
CHANGE_LOG_PATH = OUT_DIR / "change_log.json"
PP_EXPERIMENTS_PATH = ASC_DIR / "pp_experiments.json"
V2_BASE = BASE.rsplit("/", 1)[0] + "/v2"
DEFAULT_SIZE = "1242x2688"


def _relative(path: Path) -> str:
    return str(path.relative_to(ROOT)).replace("\\", "/")


def _safe_part(value: str, fallback: str) -> str:
    text = str(value or "").strip() or fallback
    text = re.sub(r"[<>:\"/\\|?*\x00-\x1f]+", "_", text)
    text = re.sub(r"\s+", " ", text).strip(" .")
    return text[:160] or fallback


def _attr(resource: dict, *names: str) -> str:
    attrs = resource.get("attributes") or {}
    for name in names:
        value = attrs.get(name)
        if value not in (None, ""):
            return str(value)
    return ""


def _rel_ids(resource: dict, rel_name: str) -> list[str]:
    rel = ((resource.get("relationships") or {}).get(rel_name) or {}).get("data") or []
    if isinstance(rel, dict):
        rel = [rel]
    return [str(item.get("id")) for item in rel if item.get("id")]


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


def _get_json_retry(cl: Client, url: str, tries: int = 4) -> dict:
    last_error = ""
    for attempt in range(tries):
        try:
            return cl.get_json(url)
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_error = str(exc)
            print(f"[retry json {attempt + 1}/{tries}] {url} | {last_error}", file=sys.stderr, flush=True)
            time.sleep(4 + attempt * 4)
    raise SystemExit(f"ASC JSON request failed after {tries}: {url} | {last_error}")


def _json_with_included(cl: Client, url: str) -> tuple[list[dict], dict[str, dict]]:
    payload = _get_json_retry(cl, url)
    data = payload.get("data") or []
    if isinstance(data, dict):
        data = [data]
    included = {}
    for item in payload.get("included") or []:
        if item.get("id"):
            included[str(item["id"])] = item
    return data, included


def _image_url(template_url: str, size: str) -> str:
    width, height = size.lower().split("x", 1)
    url = template_url.replace("{w}", width).replace("{h}", height)
    url = url.replace("{f}", "jpg").replace("{c}", "bb")
    return url


def _ext_from_url(url: str, default: str = ".jpg") -> str:
    path = urllib.parse.urlparse(url).path
    suffix = Path(path).suffix
    if suffix and len(suffix) <= 6:
        return suffix
    return default


def _write_json_atomic(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def _write_manifest(manifest: dict) -> None:
    _write_json_atomic(OUT_DIR / "manifest.json", manifest)


def _snapshot_path(run_date: str) -> Path:
    return SNAPSHOT_DIR / f"manifest_{run_date}.json"


def _snapshot_date(path: Path) -> str:
    match = re.fullmatch(r"manifest_(\d{4}-\d{2}-\d{2})\.json", path.name)
    return match.group(1) if match else ""


def _previous_snapshot(run_date: str) -> Path | None:
    candidates = []
    for path in SNAPSHOT_DIR.glob("manifest_*.json"):
        snap_date = _snapshot_date(path)
        if snap_date and snap_date < run_date:
            candidates.append((snap_date, path))
    if not candidates:
        return None
    return sorted(candidates, key=lambda item: item[0])[-1][1]


def _read_change_log() -> list[dict]:
    if not CHANGE_LOG_PATH.exists():
        return []
    data = json.loads(CHANGE_LOG_PATH.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        data = data.get("entries") or []
    if not isinstance(data, list):
        raise SystemExit(f"CPP change log must be a JSON list: {_relative(CHANGE_LOG_PATH)}")
    return [entry for entry in data if isinstance(entry, dict)]


def _page_map(manifest: dict) -> dict[str, dict]:
    return {str(page.get("id") or ""): page for page in manifest.get("pages") or [] if page.get("id")}


def _version_label(version: dict | None) -> str:
    raw = str((version or {}).get("versionString") or "").strip()
    if not raw:
        return "v?"
    return raw if raw.lower().startswith("v") else f"v{raw}"


def _version_state(version: dict | None) -> str:
    return str((version or {}).get("state") or "unknown")


def _current_version(page: dict) -> dict | None:
    versions = page.get("versions") or []
    for version in versions:
        if version.get("state") == "APPROVED":
            return version
    return versions[-1] if versions else None


def _current_shot_count(page: dict) -> int:
    current = _current_version(page)
    current_id = str((current or {}).get("id") or "")
    return sum(1 for shot in page.get("screenshots") or [] if str(shot.get("versionId") or "") == current_id)


def _has_replaced_version(page: dict) -> bool:
    return any(version.get("state") == "REPLACED_WITH_NEW_VERSION" for version in page.get("versions") or [])


def _baseline_detail(page: dict) -> str:
    current = _current_version(page)
    detail = (
        f"version hiện hành {_version_label(current)} ({_version_state(current)}), "
        f"{_current_shot_count(page)} screenshot"
    )
    if _has_replaced_version(page):
        detail += "; đã từng đổi version (ngày trước đó Apple không lưu)"
    return detail


def _entry(run_date: str, page: dict, entry_type: str, detail: str) -> dict:
    return {
        "date": run_date,
        "cppId": str(page.get("id") or ""),
        "cppName": str(page.get("name") or ""),
        "type": entry_type,
        "detail": detail,
    }


def _version_changes(old_page: dict, new_page: dict) -> list[str]:
    details: list[str] = []
    old_current = _current_version(old_page)
    new_current = _current_version(new_page)
    if old_current and new_current and str(old_current.get("id") or "") != str(new_current.get("id") or ""):
        details.append(f"{_version_label(old_current)}→{_version_label(new_current)}")
    elif not old_current and new_current:
        details.append(f"thêm {_version_label(new_current)} ({_version_state(new_current)})")

    old_versions = {str(v.get("id") or ""): v for v in old_page.get("versions") or [] if v.get("id")}
    new_versions = {str(v.get("id") or ""): v for v in new_page.get("versions") or [] if v.get("id")}
    for version_id in sorted(set(new_versions) - set(old_versions)):
        version = new_versions[version_id]
        details.append(f"thêm {_version_label(version)} ({_version_state(version)})")
    for version_id in sorted(set(old_versions) & set(new_versions)):
        old_state = _version_state(old_versions[version_id])
        new_state = _version_state(new_versions[version_id])
        if old_state != new_state:
            details.append(f"{_version_label(new_versions[version_id])}: {old_state}→{new_state}")

    unique: list[str] = []
    seen = set()
    for detail in details:
        if detail not in seen:
            unique.append(detail)
            seen.add(detail)
    return unique


def _approved_shot_map(page: dict) -> dict[tuple[str, str, str], str]:
    approved_ids = {
        str(version.get("id") or "")
        for version in page.get("versions") or []
        if version.get("state") == "APPROVED"
    }
    shots = {}
    for shot in page.get("screenshots") or []:
        if str(shot.get("versionId") or "") not in approved_ids:
            continue
        key = (
            str(shot.get("locale") or ""),
            str(shot.get("displayType") or ""),
            str(shot.get("fileName") or ""),
        )
        fingerprint = str(shot.get("sourceFileChecksum") or shot.get("id") or "")
        shots[key] = fingerprint
    return shots


def _screenshot_change_detail(old_page: dict, new_page: dict) -> str:
    old_shots = _approved_shot_map(old_page)
    new_shots = _approved_shot_map(new_page)
    old_keys = set(old_shots)
    new_keys = set(new_shots)
    added = len(new_keys - old_keys)
    removed = len(old_keys - new_keys)
    changed = sum(1 for key in old_keys & new_keys if old_shots.get(key) != new_shots.get(key))
    if added or removed or changed:
        return f"+{added} / -{removed} / thay {changed}"
    return ""


def _diff_change_entries(new_manifest: dict, old_manifest: dict | None, run_date: str) -> list[dict]:
    new_pages = _page_map(new_manifest)
    if old_manifest is None:
        return [_entry(run_date, page, "baseline", _baseline_detail(page)) for page in new_pages.values()]

    entries: list[dict] = []
    old_pages = _page_map(old_manifest)
    for cpp_id in sorted(set(new_pages) - set(old_pages)):
        page = new_pages[cpp_id]
        entries.append(_entry(run_date, page, "created", _baseline_detail(page)))
    for cpp_id in sorted(set(old_pages) - set(new_pages)):
        entries.append(_entry(run_date, old_pages[cpp_id], "removed", "CPP không còn trong manifest"))
    for cpp_id in sorted(set(old_pages) & set(new_pages)):
        old_page = old_pages[cpp_id]
        new_page = new_pages[cpp_id]
        version_details = _version_changes(old_page, new_page)
        if version_details:
            entries.append(_entry(run_date, new_page, "version", "; ".join(version_details)))
        screenshot_detail = _screenshot_change_detail(old_page, new_page)
        if screenshot_detail:
            entries.append(_entry(run_date, new_page, "screenshots", screenshot_detail))
    return entries


def _entry_key(entry: dict) -> str:
    stable = {
        "date": entry.get("date", ""),
        "cppId": entry.get("cppId", ""),
        "type": entry.get("type", ""),
        "detail": entry.get("detail", ""),
    }
    return json.dumps(stable, ensure_ascii=False, sort_keys=True)


def _update_change_log(manifest: dict, run_date: str) -> int:
    old_snapshot = _previous_snapshot(run_date)
    old_manifest = json.loads(old_snapshot.read_text(encoding="utf-8")) if old_snapshot else None
    entries = _diff_change_entries(manifest, old_manifest, run_date)
    existing = _read_change_log()
    existing_keys = {_entry_key(entry) for entry in existing}
    new_entries = [entry for entry in entries if _entry_key(entry) not in existing_keys]
    if new_entries or not CHANGE_LOG_PATH.exists():
        _write_json_atomic(CHANGE_LOG_PATH, existing + new_entries)
    _write_json_atomic(_snapshot_path(run_date), manifest)
    return len(new_entries)


def _download(url: str, out_path: Path, tries: int = 2, force: bool = False) -> str:
    if out_path.exists() and out_path.stat().st_size > 0 and not force:
        return "exists"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    last_error = ""
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "mazii-aso-cpp-puller/1.0"})
            with urllib.request.urlopen(req, timeout=60) as response:
                out_path.write_bytes(response.read())
            return "downloaded"
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_error = str(exc)
            time.sleep(2 + attempt * 2)
    print(f"[warn] download failed: {url} -> {out_path} | {last_error}", file=sys.stderr)
    return "failed"


def _versions_for_page(cl: Client, cpp: dict, included: dict[str, dict]) -> list[dict]:
    ids = _rel_ids(cpp, "appCustomProductPageVersions")
    versions = [included[i] for i in ids if i in included]
    if versions:
        return versions
    url = f"{BASE}/appCustomProductPages/{cpp['id']}/appCustomProductPageVersions?limit=200"
    try:
        return _all_pages(cl, url)
    except SystemExit:
        return []


def _version_summary(version: dict) -> dict:
    attrs = version.get("attributes") or {}
    return {
        "id": version.get("id", ""),
        "state": attrs.get("appStoreState") or attrs.get("state") or attrs.get("versionState") or "",
        "versionString": attrs.get("versionString") or attrs.get("version") or "",
    }


def _date10(value) -> str:
    text = str(value or "").strip()
    return text[:10] if len(text) >= 10 else text


def _treatment_summary(treatment: dict) -> dict:
    attrs = treatment.get("attributes") or {}
    return {
        "id": treatment.get("id", ""),
        "name": attrs.get("name") or "",
        "appIcon": attrs.get("appIcon") or "",
        "appIconName": attrs.get("appIconName") or "",
        "promotedDate": _date10(attrs.get("promotedDate")),
        "metrics": attrs.get("metrics"),
    }


def _treatments_for_experiment(cl: Client, experiment_id: str) -> list[dict]:
    url = f"{V2_BASE}/appStoreVersionExperiments/{experiment_id}/appStoreVersionExperimentTreatments?limit=50"
    try:
        return _all_pages(cl, url)
    except SystemExit as exc:
        print(f"[warn] PPO treatments unavailable for {experiment_id}: {exc}", file=sys.stderr, flush=True)
        return []


def _experiment_summary(experiment: dict, treatments: list[dict]) -> dict:
    attrs = experiment.get("attributes") or {}
    promoted_dates = sorted(
        date for date in (_date10(item.get("promotedDate")) for item in treatments) if date
    )
    return {
        "id": experiment.get("id", ""),
        "name": attrs.get("name") or "",
        "platform": attrs.get("platform") or "",
        "state": attrs.get("state") or "",
        "trafficProportion": attrs.get("trafficProportion"),
        "reviewRequired": attrs.get("reviewRequired"),
        "startDate": _date10(attrs.get("startDate")),
        "endDate": _date10(attrs.get("endDate")),
        "promotedDate": _date10(attrs.get("promotedDate")) or (promoted_dates[0] if promoted_dates else ""),
        "winner": attrs.get("winner"),
        "metrics": attrs.get("metrics"),
        "treatments": treatments,
    }


def pull_pp_experiments(cl: Client, dry_run: bool = False) -> dict:
    experiments = _all_pages(cl, f"{BASE}/apps/{APP_ID}/appStoreVersionExperimentsV2?limit=100")
    items = []
    for experiment in experiments:
        experiment_id = str(experiment.get("id") or "")
        treatments = [_treatment_summary(item) for item in _treatments_for_experiment(cl, experiment_id)]
        items.append(_experiment_summary(experiment, treatments))
    payload = {
        "generatedAt": dt.datetime.now(dt.timezone.utc).isoformat(),
        "appId": APP_ID,
        "experimentCount": len(items),
        "experiments": items,
    }
    if not dry_run:
        _write_json_atomic(PP_EXPERIMENTS_PATH, payload)
    return payload


def _localizations_for_version(cl: Client, version_id: str) -> list[dict]:
    url = f"{BASE}/appCustomProductPageVersions/{version_id}/appCustomProductPageLocalizations?limit=200"
    return _all_pages(cl, url)


def _screenshot_sets_for_localization(cl: Client, localization_id: str) -> list[dict]:
    url = f"{BASE}/appCustomProductPageLocalizations/{localization_id}/appScreenshotSets?limit=200"
    return _all_pages(cl, url)


def _screenshots_for_set(cl: Client, set_id: str) -> list[dict]:
    url = f"{BASE}/appScreenshotSets/{set_id}/appScreenshots?limit=200"
    return _all_pages(cl, url)


def pull_cpp(
    size: str = DEFAULT_SIZE,
    dry_run: bool = False,
    force: bool = False,
    no_log: bool = False,
) -> tuple[dict, int, int, int, int, int]:
    key_id, p8, issuer_id = load_asc_cfg()
    cl = Client(make_token(key_id, p8, issuer_id))
    experiments = pull_pp_experiments(cl, dry_run=dry_run)
    print(
        f"ASC PPO experiments: experiments={experiments.get('experimentCount', 0)} | "
        f"file={_relative(PP_EXPERIMENTS_PATH)}",
        flush=True,
    )
    pages, included = _json_with_included(
        cl,
        f"{BASE}/apps/{APP_ID}/appCustomProductPages?include=appCustomProductPageVersions&limit=200",
    )

    manifest = {
        "generatedAt": dt.datetime.now(dt.timezone.utc).isoformat(),
        "appId": APP_ID,
        "size": size,
        "cppCount": len(pages),
        "screenshotCount": 0,
        "pages": [],
    }
    downloaded = 0
    available = 0

    for page_index, cpp in enumerate(pages, start=1):
        cpp_id = str(cpp.get("id") or "")
        page = {
            "id": cpp_id,
            "name": _attr(cpp, "name"),
            "state": _attr(cpp, "appStoreState", "state"),
            "versions": [],
            "locales": [],
            "screenshots": [],
        }
        versions = _versions_for_page(cl, cpp, included)
        page["versions"] = [_version_summary(v) for v in versions]
        seen_locales = set()

        for version in versions:
            version_id = str(version.get("id") or "")
            for loc in _localizations_for_version(cl, version_id):
                loc_id = str(loc.get("id") or "")
                locale = _attr(loc, "locale") or "unknown"
                if locale not in seen_locales:
                    page["locales"].append(locale)
                    seen_locales.add(locale)
                locale_dir = OUT_DIR / _safe_part(cpp_id, "cpp") / _safe_part(locale, "locale")
                for ss_set in _screenshot_sets_for_localization(cl, loc_id):
                    display_type = _attr(ss_set, "screenshotDisplayType", "displayType")
                    for shot in _screenshots_for_set(cl, str(ss_set.get("id") or "")):
                        attrs = shot.get("attributes") or {}
                        image = attrs.get("imageAsset") or {}
                        template = image.get("templateUrl") or ""
                        if not template:
                            continue
                        image_url = _image_url(template, size)
                        file_name = attrs.get("fileName") or f"{shot.get('id')}{_ext_from_url(image_url)}"
                        safe_name = _safe_part(file_name, f"{shot.get('id')}{_ext_from_url(image_url)}")
                        if "." not in Path(safe_name).name:
                            safe_name += _ext_from_url(image_url)
                        out_path = locale_dir / safe_name
                        status = "dry-run" if dry_run else _download(image_url, out_path, force=force)
                        ok = status in {"downloaded", "exists", "dry-run"}
                        if status == "downloaded":
                            downloaded += 1
                        if ok:
                            available += 1
                        record = {
                            "id": shot.get("id", ""),
                            "versionId": version_id,
                            "localizationId": loc_id,
                            "locale": locale,
                            "displayType": display_type,
                            "fileName": safe_name,
                            "sourceFileChecksum": attrs.get("sourceFileChecksum") or image.get("sourceFileChecksum") or "",
                            "path": _relative(out_path),
                            "url": image_url,
                            "downloaded": ok,
                            "status": status,
                        }
                        page["screenshots"].append(record)

        page["locales"].sort()
        manifest["pages"].append(page)
        manifest["screenshotCount"] = sum(len(item["screenshots"]) for item in manifest["pages"])
        print(
            f"[{page_index}/{len(pages)}] cpp={cpp_id} "
            f"locales={len(page['locales'])} screenshots={len(page['screenshots'])} "
            f"available={available} downloaded={downloaded}",
            flush=True,
        )
        if not dry_run:
            _write_manifest(manifest)

    manifest["screenshotCount"] = sum(len(page["screenshots"]) for page in manifest["pages"])
    change_entries_added = 0
    if not dry_run:
        _write_manifest(manifest)
        if not no_log:
            run_date = dt.datetime.now().date().isoformat()
            change_entries_added = _update_change_log(manifest, run_date)
    return manifest, len(pages), downloaded, available, change_entries_added, int(experiments.get("experimentCount", 0))


def main() -> int:
    parser = argparse.ArgumentParser(description="Pull App Store Connect CPP screenshots and manifest.")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--size", default=DEFAULT_SIZE, help="Image size for templateUrl, default 1242x2688.")
    parser.add_argument("--dry-run", action="store_true", help="Call ASC but do not write files.")
    parser.add_argument("--force", action="store_true", help="Re-download even when local files already exist.")
    parser.add_argument("--no-log", action="store_true", help="Skip CPP snapshot and change-log tracking.")
    args = parser.parse_args()
    manifest, cpp_count, downloaded, available, change_entries_added, experiment_count = pull_cpp(
        size=args.size,
        dry_run=args.dry_run,
        force=args.force,
        no_log=args.no_log,
    )
    print(
        "ASC CPP pull: "
        f"cpp={cpp_count} | screenshots={manifest['screenshotCount']} | "
        f"available={available} | downloaded={downloaded} | "
        f"changeLogAdded={change_entries_added} | experiments={experiment_count} | "
        f"manifest={_relative(OUT_DIR / 'manifest.json')} | experimentsFile={_relative(PP_EXPERIMENTS_PATH)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
