#!/usr/bin/env python3
"""Create an App Store Connect In-App Event draft and upload an event-card image.

Auth matches scripts/asc_pull.py and scripts/asc_cpp_screenshots.py: individual
ASC key, ES256, sub:"user", no PyJWT. The script reads ASC_KEY_ID and
ASC_P8_PATH from .mcp.json -> mcpServers["app-store-connect"].env.

CLI:
  python scripts/asc_inapp_event.py --card path/to/event_card.png
  python scripts/asc_inapp_event.py --card path/to/event_card.png --event-id 123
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
from datetime import datetime, timedelta, timezone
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

VI_CONTENT = {
    "locale": "vi",
    "name": "Thử thách 7 ngày",
    "shortDescription": "Học từ vựng mỗi ngày, nhận huy hiệu",
    "longDescription": (
        "Tham gia thử thách 7 ngày cùng Mazii: học từ vựng và Kanji mỗi ngày, "
        "giữ streak và nhận huy hiệu khi hoàn thành."
    ),
}
EN_CONTENT = {
    "locale": "en-US",
    "name": "7-Day Japanese Challenge",
    "shortDescription": "Learn vocabulary daily and earn a badge",
    "longDescription": (
        "Join Mazii's 7-day challenge: learn vocabulary and Kanji every day, "
        "keep your streak, and earn a badge."
    ),
}


class AscApiError(Exception):
    def __init__(self, step: str, method: str, url: str, status: int, body: str):
        super().__init__(f"{step}: HTTP {status} {method} {url}")
        self.step = step
        self.method = method
        self.url = url
        self.status = status
        self.body = body

    def to_result(self) -> dict[str, Any]:
        return {
            "step": self.step,
            "status": self.status,
            "body": self.body,
        }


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
    signing_input = (
        b64u(json.dumps(header, separators=(",", ":")).encode())
        + "."
        + b64u(json.dumps(payload, separators=(",", ":")).encode())
    ).encode()
    key = serialization.load_pem_private_key(p8.read_bytes(), password=None)
    r, s = utils.decode_dss_signature(key.sign(signing_input, ec.ECDSA(hashes.SHA256())))
    return signing_input.decode() + "." + b64u(r.to_bytes(32, "big") + s.to_bytes(32, "big"))


def decode_body(raw: bytes) -> str:
    return raw.decode("utf-8", errors="replace")


def print_http_error(step: str, method: str, url: str, status: int, body: str) -> None:
    sys.stderr.write(f"HTTP {status} {method} {url} [{step}]\n")
    if status == 403:
        sys.stderr.write("FORBIDDEN: the key/user may lack permission for this App Store Connect write operation.\n")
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

    def request_json(
        self,
        method: str,
        path: str,
        step: str,
        body: dict[str, Any] | None = None,
        auth: bool = True,
    ) -> dict[str, Any]:
        url = path if path.startswith("http://") or path.startswith("https://") else f"{BASE}{path}"
        data = json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode("utf-8") if body is not None else None
        attempts = 0
        refreshed_for_401 = False

        while True:
            attempts += 1
            headers = {"Accept": "application/json"}
            if auth:
                headers["Authorization"] = f"Bearer {self.token}"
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
                text = decode_body(exc.read())
                if exc.code == 401 and auth and not refreshed_for_401:
                    refreshed_for_401 = True
                    self.refresh_token()
                    continue
                if (exc.code == 429 or 500 <= exc.code <= 599) and attempts < 3:
                    time.sleep(1.5 * attempts)
                    continue
                print_http_error(step, method, url, exc.code, text)
                raise AscApiError(step, method, url, exc.code, text) from exc
            except urllib.error.URLError as exc:
                if attempts < 3:
                    time.sleep(1.5 * attempts)
                    continue
                body_text = str(exc)
                print_http_error(step, method, url, 0, body_text)
                raise AscApiError(step, method, url, 0, body_text) from exc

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
                    raw = resp.read()
                    if 200 <= resp.status < 300:
                        return
                    text = decode_body(raw)
                    print_http_error(step, method, url, resp.status, text)
                    raise AscApiError(step, method, url, resp.status, text)
            except urllib.error.HTTPError as exc:
                text = decode_body(exc.read())
                if (exc.code == 429 or 500 <= exc.code <= 599) and attempts < 3:
                    time.sleep(1.5 * attempts)
                    continue
                print_http_error(step, method, url, exc.code, text)
                raise AscApiError(step, method, url, exc.code, text) from exc
            except urllib.error.URLError as exc:
                if attempts < 3:
                    time.sleep(1.5 * attempts)
                    continue
                body_text = str(exc)
                print_http_error(step, method, url, 0, body_text)
                raise AscApiError(step, method, url, 0, body_text) from exc


def resolve_path(raw: str) -> Path:
    path = Path(os.path.expandvars(os.path.expanduser(raw)))
    if not path.is_absolute():
        path = ROOT / path
    return path


def png_dimensions(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError(f"card is not a PNG file: {path}")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def json_body(type_name: str, attrs: dict[str, Any] | None = None, rels: dict[str, Any] | None = None, item_id: str | None = None) -> dict[str, Any]:
    data: dict[str, Any] = {"type": type_name}
    if item_id is not None:
        data["id"] = item_id
    if attrs is not None:
        data["attributes"] = attrs
    if rels is not None:
        data["relationships"] = rels
    return {"data": data}


def create_event(cl: AscClient, app_id: str, reference_name: str, badge: str, locale: str, errors: list[dict[str, Any]]) -> dict[str, Any] | None:
    attrs = {"referenceName": reference_name, "badge": badge}
    rels = {"app": {"data": {"type": "apps", "id": app_id}}}
    try:
        return cl.request_json("POST", "/appEvents", "create_app_event", json_body("appEvents", attrs, rels))
    except AscApiError as exc:
        errors.append(exc.to_result())
        if exc.status not in {400, 409, 422}:
            return None

    attrs_with_locale = {**attrs, "primaryLocale": locale}
    try:
        return cl.request_json("POST", "/appEvents", "create_app_event_with_primary_locale", json_body("appEvents", attrs_with_locale, rels))
    except AscApiError as exc:
        errors.append(exc.to_result())
        return None


def get_event(cl: AscClient, event_id: str, errors: list[dict[str, Any]], step: str = "get_app_event") -> dict[str, Any] | None:
    try:
        return cl.request_json("GET", f"/appEvents/{event_id}", step)
    except AscApiError as exc:
        errors.append(exc.to_result())
        return None


def localization_content(locale: str) -> dict[str, str]:
    return VI_CONTENT if locale == "vi" else EN_CONTENT


def list_localizations(cl: AscClient, event_id: str, errors: list[dict[str, Any]]) -> list[dict[str, Any]]:
    try:
        return cl.request_json("GET", f"/appEvents/{event_id}/localizations?limit=50", "list_app_event_localizations").get("data", [])
    except AscApiError as exc:
        errors.append(exc.to_result())
        return []


def find_localization(cl: AscClient, event_id: str, locale: str, errors: list[dict[str, Any]]) -> dict[str, Any] | None:
    for loc in list_localizations(cl, event_id, errors):
        if loc.get("attributes", {}).get("locale") == locale:
            return loc
    return None


def patch_localization(cl: AscClient, loc_id: str, content: dict[str, str], errors: list[dict[str, Any]]) -> dict[str, Any] | None:
    attrs = {k: v for k, v in content.items() if k in {"locale", "name", "shortDescription", "longDescription"}}
    try:
        return cl.request_json("PATCH", f"/appEventLocalizations/{loc_id}", "patch_app_event_localization", json_body("appEventLocalizations", attrs, item_id=loc_id))
    except AscApiError as exc:
        errors.append(exc.to_result())
        return None


def create_localization_once(cl: AscClient, event_id: str, content: dict[str, str], errors: list[dict[str, Any]], step: str) -> dict[str, Any] | None:
    rels = {"appEvent": {"data": {"type": "appEvents", "id": event_id}}}
    try:
        return cl.request_json("POST", "/appEventLocalizations", step, json_body("appEventLocalizations", content, rels))
    except AscApiError as exc:
        errors.append(exc.to_result())
        existing = find_localization(cl, event_id, content["locale"], errors)
        if existing:
            loc_id = existing["id"]
            patched = patch_localization(cl, loc_id, content, errors)
            return patched or {"data": existing}
        return None


def get_or_create_localization(cl: AscClient, event_id: str, requested_locale: str, errors: list[dict[str, Any]]) -> tuple[dict[str, Any] | None, str]:
    requested_content = localization_content(requested_locale)
    loc = create_localization_once(cl, event_id, requested_content, errors, f"create_app_event_localization:{requested_content['locale']}")
    if loc:
        data = loc.get("data", {})
        return data, data.get("attributes", {}).get("locale") or requested_content["locale"]

    if requested_content["locale"] == "vi":
        fallback = create_localization_once(cl, event_id, EN_CONTENT, errors, "create_app_event_localization:en-US_fallback")
        if fallback:
            data = fallback.get("data", {})
            return data, data.get("attributes", {}).get("locale") or "en-US"
    return None, requested_content["locale"]


def reserve_event_card(cl: AscClient, loc_id: str, card_path: Path, file_size: int) -> dict[str, Any]:
    attrs = {
        "fileName": card_path.name,
        "fileSize": file_size,
        "appEventAssetType": "EVENT_CARD",
    }
    rels = {"appEventLocalization": {"data": {"type": "appEventLocalizations", "id": loc_id}}}
    return cl.request_json("POST", "/appEventScreenshots", "reserve_event_card", json_body("appEventScreenshots", attrs, rels)).get("data", {})


def commit_event_card(cl: AscClient, screenshot_id: str, md5_hex: str, errors: list[dict[str, Any]]) -> dict[str, Any] | None:
    attrs = {"uploaded": True, "sourceFileChecksum": md5_hex}
    try:
        return cl.request_json(
            "PATCH",
            f"/appEventScreenshots/{screenshot_id}",
            "commit_event_card",
            json_body("appEventScreenshots", attrs, item_id=screenshot_id),
        )
    except AscApiError as exc:
        errors.append(exc.to_result())

    try:
        return cl.request_json(
            "PATCH",
            f"/appEventScreenshots/{screenshot_id}",
            "commit_event_card_without_checksum",
            json_body("appEventScreenshots", {"uploaded": True}, item_id=screenshot_id),
        )
    except AscApiError as exc:
        errors.append(exc.to_result())
        return None


def get_event_card(cl: AscClient, screenshot_id: str, errors: list[dict[str, Any]], step: str = "get_event_card") -> dict[str, Any] | None:
    try:
        return cl.request_json("GET", f"/appEventScreenshots/{screenshot_id}", step)
    except AscApiError as exc:
        errors.append(exc.to_result())
        return None


def upload_event_card(cl: AscClient, loc_id: str, card_path: Path, errors: list[dict[str, Any]]) -> dict[str, Any]:
    card_bytes = card_path.read_bytes()
    md5_hex = hashlib.md5(card_bytes).hexdigest()
    out = {"id": None, "state": None}

    try:
        reserved = reserve_event_card(cl, loc_id, card_path, len(card_bytes))
    except AscApiError as exc:
        errors.append(exc.to_result())
        return out

    screenshot_id = reserved.get("id")
    if not screenshot_id:
        errors.append({"step": "reserve_event_card", "status": 0, "body": "response did not include data.id"})
        return out
    out["id"] = screenshot_id

    upload_operations = reserved.get("attributes", {}).get("uploadOperations") or []
    if not upload_operations:
        errors.append({"step": "reserve_event_card", "status": 0, "body": "response did not include uploadOperations"})
        return out

    for op_index, op in enumerate(upload_operations, start=1):
        try:
            cl.upload_operation(op, card_bytes, f"upload_event_card:{op_index}")
        except AscApiError as exc:
            errors.append(exc.to_result())
            return out

    committed = commit_event_card(cl, screenshot_id, md5_hex, errors)
    if committed:
        state = committed.get("data", {}).get("attributes", {}).get("assetDeliveryState")
        out["state"] = state

    for attempt, delay in enumerate([1, 2, 4, 6], start=1):
        time.sleep(delay)
        fetched = get_event_card(cl, screenshot_id, errors, f"poll_event_card:{attempt}")
        if not fetched:
            continue
        state = fetched.get("data", {}).get("attributes", {}).get("assetDeliveryState")
        out["state"] = state
        if isinstance(state, dict) and state.get("state") in {"UPLOAD_COMPLETE", "COMPLETE", "FAILED"}:
            break
    return out


def iso_utc(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def schedule_attrs() -> dict[str, Any]:
    now = datetime.now(timezone.utc)
    return {
        "territorySchedules": [
            {
                "territories": ["USA", "VNM"],
                "publishStart": iso_utc(now + timedelta(days=1)),
                "eventStart": iso_utc(now + timedelta(days=2)),
                "eventEnd": iso_utc(now + timedelta(days=9)),
            }
        ]
    }


def patch_event_attrs(cl: AscClient, event_id: str, attrs: dict[str, Any], step: str) -> dict[str, Any]:
    return cl.request_json("PATCH", f"/appEvents/{event_id}", step, json_body("appEvents", attrs, item_id=event_id))


def enrich_event(cl: AscClient, event_id: str, errors: list[dict[str, Any]]) -> dict[str, Any]:
    result = {"purpose": None, "priority": None, "purchaseRequirement": None, "schedule": False}
    attempts = [
        ("purpose", {"purpose": "APPROPRIATE_FOR_ALL_USERS"}),
        ("priority", {"priority": "NORMAL"}),
        ("purchaseRequirement", {"purchaseRequirement": "NO_COST_ASSOCIATED"}),
        ("schedule", schedule_attrs()),
    ]
    for key, attrs in attempts:
        try:
            resp = patch_event_attrs(cl, event_id, attrs, f"enrich_app_event:{key}")
            if key == "schedule":
                result[key] = True
            else:
                result[key] = resp.get("data", {}).get("attributes", {}).get(key) or attrs[key]
        except AscApiError as exc:
            errors.append(exc.to_result())
    return result


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="Create/reuse an ASC In-App Event draft and upload its EVENT_CARD PNG.")
    ap.add_argument("--card", required=True, help="1920x1080 event card PNG path.")
    ap.add_argument("--app-id", default=None, help="Bỏ trống = đọc asc_app_id từ config/projects.json")
    ap.add_argument("--reference-name", default="CLAUDE TEST - Thu thach 7 ngay")
    ap.add_argument("--badge", default="CHALLENGE")
    ap.add_argument("--locale", default="vi")
    ap.add_argument("--event-id", help="Reuse an existing appEvent instead of creating one.")
    return ap


def main() -> int:
    args = build_parser().parse_args()
    summary: dict[str, Any] = {
        "event_id": args.event_id,
        "reference_name": args.reference_name,
        "badge": args.badge,
        "event_state": None,
        "localization_id": None,
        "locale": args.locale,
        "event_card": {"id": None, "state": None},
        "enrich": {"purpose": None, "priority": None, "purchaseRequirement": None, "schedule": False},
        "errors": [],
    }

    try:
        card_path = resolve_path(args.card)
        if not card_path.exists() or not card_path.is_file():
            raise FileNotFoundError(f"card file not found: {card_path}")
        width, height = png_dimensions(card_path)
        if (width, height) != (1920, 1080):
            raise ValueError(f"card PNG must be 1920x1080, got {width}x{height}: {card_path}")

        key_id, p8 = load_asc_cfg()
        cl = AscClient(key_id, p8)

        if args.event_id:
            event = get_event(cl, args.event_id, summary["errors"])
        else:
            app_id = args.app_id or project_field("asc_app_id")
            event = create_event(cl, app_id, args.reference_name, args.badge, args.locale, summary["errors"])
        if not event:
            print("RESULT_JSON: " + json.dumps(summary, ensure_ascii=False, separators=(",", ":")))
            return 1

        event_data = event.get("data", {})
        event_attrs = event_data.get("attributes", {})
        event_id = event_data.get("id") or args.event_id
        if not event_id:
            summary["errors"].append({"step": "create_or_get_app_event", "status": 0, "body": "response did not include data.id"})
            print("RESULT_JSON: " + json.dumps(summary, ensure_ascii=False, separators=(",", ":")))
            return 1
        summary["event_id"] = event_id
        summary["reference_name"] = event_attrs.get("referenceName") or args.reference_name
        summary["badge"] = event_attrs.get("badge") or args.badge
        summary["event_state"] = event_attrs.get("eventState")

        loc, locale = get_or_create_localization(cl, event_id, args.locale, summary["errors"])
        summary["locale"] = locale
        if loc:
            summary["localization_id"] = loc.get("id")
            summary["locale"] = loc.get("attributes", {}).get("locale") or locale
        if summary["localization_id"]:
            summary["event_card"] = upload_event_card(cl, summary["localization_id"], card_path, summary["errors"])

        summary["enrich"] = enrich_event(cl, event_id, summary["errors"])

        persisted = get_event(cl, event_id, summary["errors"], "verify_app_event")
        if persisted:
            summary["event_state"] = persisted.get("data", {}).get("attributes", {}).get("eventState") or summary["event_state"]
            summary["reference_name"] = persisted.get("data", {}).get("attributes", {}).get("referenceName") or summary["reference_name"]
            summary["badge"] = persisted.get("data", {}).get("attributes", {}).get("badge") or summary["badge"]

        if summary["event_card"].get("id"):
            persisted_card = get_event_card(cl, summary["event_card"]["id"], summary["errors"], "verify_event_card")
            if persisted_card:
                summary["event_card"]["state"] = persisted_card.get("data", {}).get("attributes", {}).get("assetDeliveryState")

        print("RESULT_JSON: " + json.dumps(summary, ensure_ascii=False, separators=(",", ":")))
        return 0 if summary["event_id"] and summary["localization_id"] and summary["event_card"].get("id") else 1
    except Exception as exc:
        summary["errors"].append({"step": "unexpected", "status": 0, "body": str(exc)})
        print("RESULT_JSON: " + json.dumps(summary, ensure_ascii=False, separators=(",", ":")))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
