#!/usr/bin/env python3
"""Create an App Store Connect Custom Product Page and upload screenshots.

Auth matches scripts/asc_pull.py: individual ASC key, ES256, no PyJWT. The script
reads ASC_KEY_ID and ASC_P8_PATH from .mcp.json -> mcpServers["app-store-connect"].env.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec, utils

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
from registry import project_field  # noqa: E402

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://api.appstoreconnect.apple.com/v1"
CREATE_CPP_LOCALE = "en-US"


class AscApiError(Exception):
    def __init__(self, step: str, method: str, url: str, status: int, body: str):
        super().__init__(f"{step}: HTTP {status} {method} {url}")
        self.step = step
        self.method = method
        self.url = url
        self.status = status
        self.body = body


def load_asc_cfg() -> tuple[str, Path]:
    cfg = json.loads((ROOT / ".mcp.json").read_text(encoding="utf-8"))
    servers = cfg.get("mcpServers", cfg)
    env = servers["app-store-connect"]["env"]
    key_id = env["ASC_KEY_ID"]
    p8_raw = os.path.expandvars(os.path.expanduser(env["ASC_P8_PATH"]))
    p8 = Path(p8_raw)
    if not p8.is_absolute():
        p8 = ROOT / p8
    return key_id, p8


def b64u(b: bytes) -> str:
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode()


def make_token(key_id: str, p8: Path) -> str:
    now = int(time.time())
    header = {"alg": "ES256", "kid": key_id, "typ": "JWT"}
    payload = {"sub": "user", "aud": "appstoreconnect-v1", "iat": now - 60, "exp": now + 1080}
    signing_input = (b64u(json.dumps(header).encode()) + "." + b64u(json.dumps(payload).encode())).encode()
    key = serialization.load_pem_private_key(p8.read_bytes(), password=None)
    r, s = utils.decode_dss_signature(key.sign(signing_input, ec.ECDSA(hashes.SHA256())))
    return signing_input.decode() + "." + b64u(r.to_bytes(32, "big") + s.to_bytes(32, "big"))


def decode_body(raw: bytes) -> str:
    return raw.decode("utf-8", errors="replace")


def print_http_error(step: str, method: str, url: str, status: int, body: str) -> None:
    sys.stderr.write(f"HTTP {status} {method} {url} [{step}]\n")
    sys.stderr.write(body)
    if not body.endswith("\n"):
        sys.stderr.write("\n")


class AscClient:
    def __init__(self, key_id: str, p8: Path):
        self.key_id = key_id
        self.p8 = p8
        self.token = make_token(key_id, p8)

    def refresh_token(self) -> None:
        self.token = make_token(self.key_id, self.p8)

    def request_json(self, method: str, path: str, step: str, body: dict[str, Any] | None = None) -> dict[str, Any]:
        url = path if path.startswith("http://") or path.startswith("https://") else f"{BASE}{path}"
        data = json.dumps(body).encode("utf-8") if body is not None else None
        attempts = 0
        refreshed_for_401 = False

        while True:
            attempts += 1
            headers = {
                "Authorization": f"Bearer {self.token}",
                "Accept": "application/json",
            }
            if data is not None:
                headers["Content-Type"] = "application/json"
            req = urllib.request.Request(url, data=data, headers=headers, method=method)

            try:
                with urllib.request.urlopen(req, timeout=180) as resp:
                    raw = resp.read()
                    if not raw:
                        return {}
                    return json.loads(raw)
            except urllib.error.HTTPError as exc:
                raw = exc.read()
                text = decode_body(raw)
                if exc.code == 401 and not refreshed_for_401:
                    refreshed_for_401 = True
                    self.refresh_token()
                    continue
                if exc.code == 429 or 500 <= exc.code <= 599:
                    if attempts < 3:
                        time.sleep(1.5 * attempts)
                        continue
                print_http_error(step, method, url, exc.code, text)
                raise AscApiError(step, method, url, exc.code, text) from exc
            except urllib.error.URLError as exc:
                if attempts < 3:
                    time.sleep(1.5 * attempts)
                    continue
                raise RuntimeError(f"{step}: URL error for {method} {url}: {exc}") from exc

    def upload_operation(self, op: dict[str, Any], file_bytes: bytes, step: str) -> None:
        method = op.get("method", "PUT")
        url = op["url"]
        offset = int(op.get("offset", 0))
        length = int(op["length"])
        chunk = file_bytes[offset : offset + length]
        headers = {h["name"]: h["value"] for h in op.get("requestHeaders", [])}
        headers.pop("Authorization", None)

        attempts = 0
        while True:
            attempts += 1
            req = urllib.request.Request(url, data=chunk, headers=headers, method=method)
            try:
                with urllib.request.urlopen(req, timeout=180) as resp:
                    resp.read()
                    if 200 <= resp.status < 300:
                        return
                    text = decode_body(resp.read())
                    print_http_error(step, method, url, resp.status, text)
                    raise AscApiError(step, method, url, resp.status, text)
            except urllib.error.HTTPError as exc:
                text = decode_body(exc.read())
                if exc.code == 429 or 500 <= exc.code <= 599:
                    if attempts < 3:
                        time.sleep(1.5 * attempts)
                        continue
                print_http_error(step, method, url, exc.code, text)
                raise AscApiError(step, method, url, exc.code, text) from exc
            except urllib.error.URLError as exc:
                if attempts < 3:
                    time.sleep(1.5 * attempts)
                    continue
                raise RuntimeError(f"{step}: URL error for {method} {url}: {exc}") from exc


def iter_app_cpps(cl: AscClient, app_id: str) -> list[dict[str, Any]]:
    path: str | None = f"/apps/{app_id}/appCustomProductPages?limit=200"
    out: list[dict[str, Any]] = []
    while path:
        page = cl.request_json("GET", path, "list_app_cpps")
        out.extend(page.get("data", []))
        path = page.get("links", {}).get("next")
    return out


def find_cpp_by_name(cl: AscClient, app_id: str, name: str) -> dict[str, Any] | None:
    for cpp in iter_app_cpps(cl, app_id):
        if cpp.get("attributes", {}).get("name") == name:
            return {"data": cpp}
    return None


def create_cpp(cl: AscClient, app_id: str, name: str, locale: str) -> dict[str, Any]:
    # ASC currently only accepts the app's default localization in the CPP create
    # compound request; additional locales are created against the real version id.
    create_locale = locale if locale == CREATE_CPP_LOCALE else CREATE_CPP_LOCALE
    version_ref = {"type": "appCustomProductPageVersions", "id": "${version-1}"}
    localization_ref = {"type": "appCustomProductPageLocalizations", "id": "${loc-1}"}
    body = {
        "data": {
            "type": "appCustomProductPages",
            "attributes": {"name": name},
            "relationships": {
                "app": {"data": {"type": "apps", "id": app_id}},
                "appCustomProductPageVersions": {"data": [version_ref]},
            },
        },
        "included": [
            {
                **version_ref,
                "relationships": {"appCustomProductPageLocalizations": {"data": [localization_ref]}},
            },
            {
                **localization_ref,
                "attributes": {"locale": create_locale},
            },
        ],
    }
    return cl.request_json("POST", "/appCustomProductPages", "create_cpp", body)


def get_cpp(cl: AscClient, cpp_id: str) -> dict[str, Any]:
    return cl.request_json("GET", f"/appCustomProductPages/{cpp_id}", "get_cpp")


def create_cpp_localization(cl: AscClient, version_id: str, locale: str) -> dict[str, Any]:
    body = {
        "data": {
            "type": "appCustomProductPageLocalizations",
            "attributes": {"locale": locale},
            "relationships": {
                "appCustomProductPageVersion": {
                    "data": {"type": "appCustomProductPageVersions", "id": version_id}
                }
            },
        }
    }
    return cl.request_json("POST", "/appCustomProductPageLocalizations", "create_cpp_localization", body).get("data", {})


def attach_version_id(loc: dict[str, Any], version_id: str) -> dict[str, Any]:
    out = dict(loc)
    out["_version_id"] = version_id
    return out


def resolve_localization(cl: AscClient, cpp_id: str, locale: str) -> dict[str, Any]:
    versions = cl.request_json(
        "GET",
        f"/appCustomProductPages/{cpp_id}/appCustomProductPageVersions?limit=20",
        "list_cpp_versions",
    ).get("data", [])
    if not versions:
        raise RuntimeError(f"list_cpp_versions: no versions found for CPP {cpp_id}")

    version_id = versions[0]["id"]
    localizations = cl.request_json(
        "GET",
        f"/appCustomProductPageVersions/{version_id}/appCustomProductPageLocalizations?limit=50",
        "list_cpp_localizations",
    ).get("data", [])

    match = next((loc for loc in localizations if loc.get("attributes", {}).get("locale") == locale), None)
    if match:
        return attach_version_id(match, version_id)

    try:
        return attach_version_id(create_cpp_localization(cl, version_id, locale), version_id)
    except AscApiError as exc:
        if exc.status == 409:
            localizations = cl.request_json(
                "GET",
                f"/appCustomProductPageVersions/{version_id}/appCustomProductPageLocalizations?limit=50",
                "list_cpp_localizations_after_conflict",
            ).get("data", [])
            match = next((loc for loc in localizations if loc.get("attributes", {}).get("locale") == locale), None)
            if match:
                return attach_version_id(match, version_id)
        raise


def get_or_create_screenshot_set(cl: AscClient, loc_id: str, display_type: str) -> dict[str, Any]:
    sets = cl.request_json(
        "GET",
        f"/appCustomProductPageLocalizations/{loc_id}/appScreenshotSets?limit=50",
        "list_screenshot_sets",
    ).get("data", [])
    match = next((item for item in sets if item.get("attributes", {}).get("screenshotDisplayType") == display_type), None)
    if match:
        return match

    body = {
        "data": {
            "type": "appScreenshotSets",
            "attributes": {"screenshotDisplayType": display_type},
            "relationships": {
                "appCustomProductPageLocalization": {
                    "data": {"type": "appCustomProductPageLocalizations", "id": loc_id}
                }
            },
        }
    }
    return cl.request_json("POST", "/appScreenshotSets", "create_screenshot_set", body).get("data", {})


def reserve_screenshot(cl: AscClient, set_id: str, file_name: str, file_size: int) -> dict[str, Any]:
    body = {
        "data": {
            "type": "appScreenshots",
            "attributes": {"fileName": file_name, "fileSize": file_size},
            "relationships": {
                "appScreenshotSet": {"data": {"type": "appScreenshotSets", "id": set_id}}
            },
        }
    }
    return cl.request_json("POST", "/appScreenshots", f"reserve_screenshot:{file_name}", body).get("data", {})


def commit_screenshot(cl: AscClient, screenshot_id: str, file_name: str, md5_hex: str) -> dict[str, Any]:
    body = {
        "data": {
            "type": "appScreenshots",
            "id": screenshot_id,
            "attributes": {"uploaded": True, "sourceFileChecksum": md5_hex},
        }
    }
    return cl.request_json("PATCH", f"/appScreenshots/{screenshot_id}", f"commit_screenshot:{file_name}", body)


def order_screenshots(cl: AscClient, set_id: str, screenshot_ids: list[str]) -> dict[str, Any]:
    body = {"data": [{"type": "appScreenshots", "id": screenshot_id} for screenshot_id in screenshot_ids]}
    return cl.request_json(
        "PATCH",
        f"/appScreenshotSets/{set_id}/relationships/appScreenshots",
        "order_screenshots",
        body,
    )


def verify_screenshots(cl: AscClient, set_id: str) -> list[dict[str, Any]]:
    data = cl.request_json(
        "GET",
        f"/appScreenshotSets/{set_id}/appScreenshots?limit=50",
        "verify_screenshots",
    ).get("data", [])
    out = []
    for item in data:
        attrs = item.get("attributes", {})
        row = {
            "id": item.get("id"),
            "fileName": attrs.get("fileName"),
            "state": attrs.get("assetDeliveryState"),
        }
        out.append(row)
        print(f"{row['id']} {row['fileName']} {json.dumps(row['state'], ensure_ascii=False)}")
    return out


def png_files(shots_dir: Path) -> list[Path]:
    if not shots_dir.exists() or not shots_dir.is_dir():
        raise FileNotFoundError(f"shots-dir is not a directory: {shots_dir}")
    files = sorted(p for p in shots_dir.iterdir() if p.is_file() and p.suffix.lower() == ".png")
    if not files:
        raise FileNotFoundError(f"no PNG files found in: {shots_dir}")
    return files


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="Create/reuse an ASC CPP and upload PNG screenshots to it.")
    ap.add_argument("--shots-dir", required=True, help="Directory of PNGs, uploaded sorted by filename.")
    ap.add_argument("--cpp-name", default="CLAUDE TEST CHO MN")
    ap.add_argument("--app-id", default=None, help="Bỏ trống = đọc asc_app_id từ config/projects.json")
    ap.add_argument("--locale", default="en-US")
    ap.add_argument("--display-type", default="APP_IPHONE_67")
    ap.add_argument("--cpp-id", help="Reuse an existing CPP instead of creating one.")
    return ap


def main() -> int:
    args = build_parser().parse_args()
    summary: dict[str, Any] = {
        "cpp_id": args.cpp_id,
        "cpp_name": args.cpp_name,
        "cpp_url": None,
        "cpp_state": None,
        "version_id": None,
        "localization_id": None,
        "locale": args.locale,
        "screenshot_set_id": None,
        "display_type": args.display_type,
        "screenshots": [],
        "errors": [],
    }

    try:
        files = png_files(Path(args.shots_dir))
        key_id, p8 = load_asc_cfg()
        cl = AscClient(key_id, p8)

        if args.cpp_id:
            cpp = get_cpp(cl, args.cpp_id)
        else:
            app_id = args.app_id or project_field("asc_app_id")
            cpp = find_cpp_by_name(cl, app_id, args.cpp_name) or create_cpp(cl, app_id, args.cpp_name, args.locale)

        cpp_data = cpp.get("data", {})
        cpp_attrs = cpp_data.get("attributes", {})
        cpp_id = cpp_data.get("id") or args.cpp_id
        if not cpp_id:
            raise RuntimeError("create/get CPP response did not include data.id")
        summary["cpp_id"] = cpp_id
        summary["cpp_name"] = cpp_attrs.get("name") or args.cpp_name
        summary["cpp_url"] = cpp_attrs.get("url")
        summary["cpp_state"] = cpp_attrs.get("state")

        loc = resolve_localization(cl, cpp_id, args.locale)
        loc_attrs = loc.get("attributes", {})
        summary["version_id"] = loc.get("_version_id")
        summary["localization_id"] = loc.get("id")
        summary["locale"] = loc_attrs.get("locale") or args.locale

        screenshot_set = get_or_create_screenshot_set(cl, summary["localization_id"], args.display_type)
        set_id = screenshot_set.get("id")
        if not set_id:
            raise RuntimeError("screenshot set response did not include data.id")
        summary["screenshot_set_id"] = set_id

        uploaded_ids: list[str] = []
        for path in files:
            data = path.read_bytes()
            md5_hex = hashlib.md5(data).hexdigest()
            reserved = reserve_screenshot(cl, set_id, path.name, len(data))
            screenshot_id = reserved.get("id")
            if not screenshot_id:
                raise RuntimeError(f"reserve_screenshot:{path.name}: response did not include data.id")
            upload_operations = reserved.get("attributes", {}).get("uploadOperations") or []
            if not upload_operations:
                raise RuntimeError(f"reserve_screenshot:{path.name}: no uploadOperations returned")

            for op_index, op in enumerate(upload_operations, start=1):
                cl.upload_operation(op, data, f"upload_screenshot:{path.name}:{op_index}")
            commit_screenshot(cl, screenshot_id, path.name, md5_hex)
            uploaded_ids.append(screenshot_id)

        order_screenshots(cl, set_id, uploaded_ids)
        verified = verify_screenshots(cl, set_id)
        by_id = {item["id"]: item for item in verified}
        summary["screenshots"] = [by_id.get(sid, {"id": sid, "fileName": None, "state": None}) for sid in uploaded_ids]
        print("RESULT_JSON: " + json.dumps(summary, ensure_ascii=False, separators=(",", ":")))
        return 0
    except AscApiError as exc:
        summary["errors"].append(
            {
                "step": exc.step,
                "method": exc.method,
                "url": exc.url,
                "status": exc.status,
                "body": exc.body,
            }
        )
        print("RESULT_JSON: " + json.dumps(summary, ensure_ascii=False, separators=(",", ":")))
        return 1
    except Exception as exc:
        summary["errors"].append({"step": "unexpected", "error": str(exc)})
        print("RESULT_JSON: " + json.dumps(summary, ensure_ascii=False, separators=(",", ":")))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
