#!/usr/bin/env python3
"""Reorder ASC APP_IPHONE_67 screenshots for Mazii app version 6.8.39.

Dry-run is the default. Use --apply to PATCH appScreenshotSets relationships.
This script only reorders existing appScreenshots; it does not create, delete, or
upload screenshot assets.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any

from asc_pull import APP_ID, BASE, load_asc_cfg, make_token

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

TARGET_VERSION_ID = "5451707f-6a74-4603-a34e-72a540e749a7"
TARGET_VERSION = "6.8.39"
TARGET_STATE = "PREPARE_FOR_SUBMISSION"
TARGET_PLATFORM = "IOS"
DISPLAY_TYPE = "APP_IPHONE_67"
SCREENSHOT_COUNT = 8


@dataclass(frozen=True)
class LocalePlanSpec:
    market: str
    locale: str
    order: tuple[int, ...]


PLAN_SPECS: tuple[LocalePlanSpec, ...] = (
    LocalePlanSpec("EN", "en-US", (1, 4, 2, 6, 3, 7, 5, 8)),
    LocalePlanSpec("JP", "ja", (1, 3, 2, 6, 4, 5, 7, 8)),
    LocalePlanSpec("TW", "zh-Hant", (1, 2, 3, 5, 4, 6, 7, 8)),
    LocalePlanSpec("VI", "vi", (1, 3, 4, 5, 2, 6, 7, 8)),
    LocalePlanSpec("ID", "id", (1, 2, 4, 5, 3, 6, 7, 8)),
)

EXPECTED_OLD_IDS: dict[str, tuple[str, ...]] = {
    "en-US": (
        "9e809567-fadc-452e-ad10-25cc0e34fa44",
        "9e6159c6-3f14-4bc6-a52a-efbac42b8169",
        "b059850b-2677-4f78-be86-3f6321b8cc4b",
        "e3d08921-5954-49ba-a44e-976b7b8bb8bc",
        "8e5a5e52-df21-4a22-a8ab-631594c0afde",
        "f4f7436a-6de8-4118-b86a-f2169048e910",
        "4c591e95-8ad7-4577-bbc9-b88b28f49f17",
        "05a898df-bad8-4695-927f-5323df6239a6",
    ),
    "ja": (
        "e2315c08-c6c9-4e7d-9766-374790aacb60",
        "8577b975-0fc6-4504-84ce-684a0956818b",
        "a3f88bd6-162e-42be-97e3-e2162d0403cf",
        "63f46670-8b66-4bd0-ae6d-d6213c56117b",
        "14b97a49-6a38-4be7-bb81-c1b6361fd671",
        "c77b1a8e-ad83-43b8-a256-dcf3af0b33b8",
        "fca889a8-56fa-40b7-9e7d-bcf236f2f98e",
        "b52b8647-f3e7-432a-a092-16c726d3560e",
    ),
    "zh-Hant": (
        "2914ebbf-350b-4b98-8572-7b6a997a1710",
        "fd8e9509-1f90-4af5-9749-5a7672b483dd",
        "90d38117-5a15-4516-8c74-07a9ed933ebe",
        "dc7553ca-4dca-42b4-bb87-c016441dcbc8",
        "839b79b2-4831-4199-b922-c88bbde1862f",
        "d39c131c-97c1-49ea-817b-dcc150798333",
        "11348dad-e312-4ee1-9ba5-d7a77586c343",
        "9c951c54-57d1-4a69-91c4-07e516b888c3",
    ),
    "vi": (
        "666bcbe4-bd23-4080-a315-c200f96b4d66",
        "50ce3d22-888e-4f3c-a218-f9ca89f6c6ff",
        "48e12e5d-d03f-478a-bf5f-f7ad3a336bba",
        "e534dd3e-b3f5-4d79-aba0-4108730cbf75",
        "1f059e1c-c6c4-4a0f-95a9-a0ae6806f77b",
        "d7f4b7e1-2d22-439c-b871-257aa39925ea",
        "845f24bc-9aa7-4467-aafa-c0fe664cfdf4",
        "d8ef2f0d-95c5-4948-95b4-42b14d15187d",
    ),
    "id": (
        "25f5bd63-690a-43ec-adfe-91469af31679",
        "25cc3524-7269-4358-90ed-8931382478eb",
        "0d815a6f-0ac5-46ea-9b49-94f5e29da77d",
        "8b785f1b-c8e7-4b91-be26-3a8505792b07",
        "44b2ae16-387d-40dd-8e39-049e02afa7ee",
        "4a5ffb12-0639-4b9c-bd4a-ad9d5cdb703a",
        "8aed233d-3c15-425d-9b63-e01df64e2147",
        "258a06f1-e6d8-4e64-b7a3-fb1e3d18077c",
    ),
}


class AscApiError(RuntimeError):
    def __init__(self, method: str, url: str, status: int, body_text: str):
        super().__init__(f"ASC {method} {url} -> HTTP {status}\n{body_text}")
        self.method = method
        self.url = url
        self.status = status
        self.body_text = body_text


def _attr(resource: dict[str, Any], *names: str) -> str:
    attrs = resource.get("attributes") or {}
    for name in names:
        value = attrs.get(name)
        if value not in (None, ""):
            return str(value)
    return ""


def _request_json(
    token: str,
    url: str,
    *,
    method: str = "GET",
    body: dict[str, Any] | None = None,
    tries: int = 4,
) -> dict[str, Any]:
    payload = None if body is None else json.dumps(body).encode("utf-8")
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
    }
    if payload is not None:
        headers["Content-Type"] = "application/json"

    last_error: Exception | None = None
    for attempt in range(tries):
        req = urllib.request.Request(url, data=payload, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=180) as response:
                text = response.read().decode("utf-8", "replace")
                return json.loads(text) if text else {}
        except urllib.error.HTTPError as exc:
            text = exc.read().decode("utf-8", "replace")
            if exc.code in {429, 500, 502, 503, 504} and attempt < tries - 1:
                last_error = AscApiError(method, url, exc.code, text)
                time.sleep(2 + attempt * 3)
                continue
            raise AscApiError(method, url, exc.code, text) from exc
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_error = exc
            if attempt < tries - 1:
                time.sleep(2 + attempt * 3)
                continue
            raise RuntimeError(f"ASC {method} {url} failed: {exc}") from exc

    raise RuntimeError(f"ASC {method} {url} failed after {tries} attempts: {last_error}")


def _all_pages(token: str, url: str) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    while url:
        payload = _request_json(token, url)
        data = payload.get("data") or []
        if isinstance(data, list):
            items.extend(data)
        elif isinstance(data, dict):
            items.append(data)
        url = str(((payload.get("links") or {}).get("next") or ""))
    return items


def _id_list(resources: list[dict[str, Any]]) -> list[str]:
    return [str(item.get("id") or "") for item in resources]


def _validate_spec_orders() -> None:
    expected = tuple(range(1, SCREENSHOT_COUNT + 1))
    for spec in PLAN_SPECS:
        if len(spec.order) != SCREENSHOT_COUNT or tuple(sorted(spec.order)) != expected:
            raise SystemExit(f"Invalid order for {spec.market}/{spec.locale}: {list(spec.order)}")


def _verify_version(token: str) -> None:
    payload = _request_json(token, f"{BASE}/appStoreVersions/{TARGET_VERSION_ID}")
    data = payload.get("data") or {}
    attrs = data.get("attributes") or {}
    observed = {
        "versionString": attrs.get("versionString"),
        "appStoreState": attrs.get("appStoreState"),
        "platform": attrs.get("platform"),
    }
    if observed != {
        "versionString": TARGET_VERSION,
        "appStoreState": TARGET_STATE,
        "platform": TARGET_PLATFORM,
    }:
        raise SystemExit(
            "Target ASC version mismatch. Expected "
            f"{TARGET_VERSION}/{TARGET_STATE}/{TARGET_PLATFORM} at id={TARGET_VERSION_ID}; "
            f"observed={json.dumps(observed, ensure_ascii=False)}"
        )


def _localizations_by_locale(token: str) -> dict[str, dict[str, Any]]:
    localizations = _all_pages(token, f"{BASE}/appStoreVersions/{TARGET_VERSION_ID}/appStoreVersionLocalizations?limit=200")
    by_locale: dict[str, dict[str, Any]] = {}
    for loc in localizations:
        locale = _attr(loc, "locale")
        if locale:
            by_locale[locale] = loc
    return by_locale


def _find_phone_set(token: str, localization_id: str, locale: str) -> dict[str, Any]:
    sets = _all_pages(token, f"{BASE}/appStoreVersionLocalizations/{localization_id}/appScreenshotSets?limit=200")
    matches = [item for item in sets if _attr(item, "screenshotDisplayType", "displayType") == DISPLAY_TYPE]
    if len(matches) != 1:
        observed = [
            {
                "id": item.get("id", ""),
                "screenshotDisplayType": _attr(item, "screenshotDisplayType", "displayType"),
            }
            for item in sets
        ]
        raise SystemExit(
            f"Expected exactly one {DISPLAY_TYPE} screenshot set for ASC locale {locale}; "
            f"found {len(matches)}. Sets={json.dumps(observed, ensure_ascii=False)}"
        )
    return matches[0]


def _screenshots_for_set(token: str, set_id: str) -> list[dict[str, Any]]:
    return _all_pages(token, f"{BASE}/appScreenshotSets/{set_id}/appScreenshots?limit=200")


def _build_plan(token: str) -> list[dict[str, Any]]:
    _verify_version(token)
    by_locale = _localizations_by_locale(token)
    plans: list[dict[str, Any]] = []

    for spec in PLAN_SPECS:
        loc = by_locale.get(spec.locale)
        if not loc:
            raise SystemExit(f"Missing ASC localization for locale={spec.locale}")

        loc_id = str(loc.get("id") or "")
        ss_set = _find_phone_set(token, loc_id, spec.locale)
        set_id = str(ss_set.get("id") or "")
        screenshots = _screenshots_for_set(token, set_id)
        current_ids = _id_list(screenshots)

        if len(current_ids) != SCREENSHOT_COUNT or any(not value for value in current_ids):
            raise SystemExit(
                f"ASC {spec.market}/{spec.locale}/{DISPLAY_TYPE}: expected {SCREENSHOT_COUNT} screenshots, "
                f"found {len(current_ids)} ids={json.dumps(current_ids, ensure_ascii=False)}"
            )

        expected_old_ids = list(EXPECTED_OLD_IDS[spec.locale])
        new_ids = [expected_old_ids[old_position - 1] for old_position in spec.order]
        if current_ids == expected_old_ids:
            state = "ready_to_apply"
        elif current_ids == new_ids:
            state = "already_applied"
        else:
            raise SystemExit(
                f"ASC {spec.market}/{spec.locale}/{DISPLAY_TYPE}: current order is neither expected old order "
                f"nor expected new order; refusing to apply. current={json.dumps(current_ids, ensure_ascii=False)}"
            )

        rows = [
            {
                "newPosition": index + 1,
                "oldPosition": old_position,
                "screenshotId": expected_old_ids[old_position - 1],
            }
            for index, old_position in enumerate(spec.order)
        ]
        plans.append(
            {
                "market": spec.market,
                "locale": spec.locale,
                "localizationId": loc_id,
                "screenshotSetId": set_id,
                "displayType": DISPLAY_TYPE,
                "state": state,
                "order": list(spec.order),
                "oldIds": expected_old_ids,
                "currentIds": current_ids,
                "newIds": new_ids,
                "rows": rows,
            }
        )

    return plans


def _patch_screenshot_set(token: str, plan: dict[str, Any]) -> None:
    payload = {
        "data": [
            {"type": "appScreenshots", "id": screenshot_id}
            for screenshot_id in plan["newIds"]
        ]
    }
    _request_json(
        token,
        f"{BASE}/appScreenshotSets/{plan['screenshotSetId']}/relationships/appScreenshots",
        method="PATCH",
        body=payload,
    )


def _verify_order(token: str, plan: dict[str, Any], tries: int = 5) -> list[str]:
    expected = list(plan["newIds"])
    observed: list[str] = []
    for attempt in range(tries):
        observed = _id_list(_screenshots_for_set(token, plan["screenshotSetId"]))
        if observed == expected:
            return observed
        if attempt < tries - 1:
            time.sleep(2)
    raise SystemExit(
        f"ASC verify failed for {plan['market']}/{plan['locale']}: "
        f"expected ids={json.dumps(expected, ensure_ascii=False)}, "
        f"observed ids={json.dumps(observed, ensure_ascii=False)}"
    )


def _print_plan(plans: list[dict[str, Any]], *, apply: bool) -> None:
    mode = "APPLY" if apply else "DRY-RUN"
    print(f"ASC {mode} plan: app={APP_ID} versionId={TARGET_VERSION_ID} displayType={DISPLAY_TYPE}")
    for plan in plans:
        print(
            f"\n{plan['market']} | locale={plan['locale']} | "
            f"localization={plan['localizationId']} | set={plan['screenshotSetId']} | "
            f"state={plan['state']} | order={json.dumps(plan['order'])}"
        )
        for row in plan["rows"]:
            print(
                f"  new {row['newPosition']:02d} <- old {row['oldPosition']:02d} "
                f"id={row['screenshotId']}"
            )


def _apply(plans: list[dict[str, Any]], token: str) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for plan in plans:
        if plan["state"] == "already_applied":
            observed = _verify_order(token, plan)
            print(f"\nSKIP ASC {plan['market']}/{plan['locale']}: already applied and verified")
            results.append({**plan, "verifiedIds": observed, "status": "already_applied"})
            continue
        print(f"\nPATCH ASC {plan['market']}/{plan['locale']} set={plan['screenshotSetId']}")
        _patch_screenshot_set(token, plan)
        observed = _verify_order(token, plan)
        print(f"VERIFY OK ASC {plan['market']}/{plan['locale']}: order={json.dumps(plan['order'])}")
        results.append({**plan, "verifiedIds": observed, "status": "verified"})
    return results


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Reorder ASC APP_IPHONE_67 screenshots without uploading assets.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="Patch ASC screenshot relationship order.")
    mode.add_argument("--dry-run", action="store_true", help="Print the plan only. This is the default.")
    parser.add_argument("--json", action="store_true", help="Print RESULT_JSON at the end.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    _validate_spec_orders()
    key_id, p8 = load_asc_cfg()
    token = make_token(key_id, p8)

    plans = _build_plan(token)
    _print_plan(plans, apply=args.apply)

    results = []
    if args.apply:
        results = _apply(plans, token)
    else:
        print("\nDRY-RUN only: no ASC PATCH request was sent.")

    if args.json:
        print("\nRESULT_JSON")
        print(
            json.dumps(
                {
                    "mode": "apply" if args.apply else "dry-run",
                    "appId": APP_ID,
                    "versionId": TARGET_VERSION_ID,
                    "displayType": DISPLAY_TYPE,
                    "plans": plans,
                    "results": results,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
