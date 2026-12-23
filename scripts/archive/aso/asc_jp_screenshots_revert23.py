#!/usr/bin/env python3
"""Revert JP ASC screenshot positions 2/3 to the true corrected order.

Scope:
  app 933081417, appStoreVersion 6.8.39 PREPARE_FOR_SUBMISSION,
  locale ja, displayType APP_IPHONE_67.

Default mode is inspect-only. --apply sends one PATCH only when the live order is
the known wrong-swapped state:
  [pos1, flashcard, dictionary, pos4, pos5, pos6, pos7, pos8]
and changes it to:
  [pos1, dictionary, flashcard, pos4, pos5, pos6, pos7, pos8]
leaving positions 1 and 4-8 unchanged.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from typing import Any

from asc_screenshots_reorder import (
    APP_ID,
    BASE,
    DISPLAY_TYPE,
    SCREENSHOT_COUNT,
    TARGET_PLATFORM,
    TARGET_STATE,
    TARGET_VERSION,
    TARGET_VERSION_ID,
    _find_phone_set,
    _id_list,
    _localizations_by_locale,
    _request_json,
    _screenshots_for_set,
    _verify_version,
    load_asc_cfg,
    make_token,
)

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

MARKET = "JP"
LOCALE = "ja"

WRONG_SWAPPED_IDS = [
    "e2315c08-c6c9-4e7d-9766-374790aacb60",
    "a3f88bd6-162e-42be-97e3-e2162d0403cf",
    "8577b975-0fc6-4504-84ce-684a0956818b",
    "c77b1a8e-ad83-43b8-a256-dcf3af0b33b8",
    "63f46670-8b66-4bd0-ae6d-d6213c56117b",
    "14b97a49-6a38-4be7-bb81-c1b6361fd671",
    "fca889a8-56fa-40b7-9e7d-bcf236f2f98e",
    "b52b8647-f3e7-432a-a092-16c726d3560e",
]

TARGET_IDS = [
    "e2315c08-c6c9-4e7d-9766-374790aacb60",
    "8577b975-0fc6-4504-84ce-684a0956818b",
    "a3f88bd6-162e-42be-97e3-e2162d0403cf",
    "c77b1a8e-ad83-43b8-a256-dcf3af0b33b8",
    "63f46670-8b66-4bd0-ae6d-d6213c56117b",
    "14b97a49-6a38-4be7-bb81-c1b6361fd671",
    "fca889a8-56fa-40b7-9e7d-bcf236f2f98e",
    "b52b8647-f3e7-432a-a092-16c726d3560e",
]

CONTENT_LABEL_BY_ID = {
    "8577b975-0fc6-4504-84ce-684a0956818b": "dictionary-fast-search",
    "a3f88bd6-162e-42be-97e3-e2162d0403cf": "flashcard-short-sentences",
}


def _fresh_token() -> str:
    key_id, p8 = load_asc_cfg()
    return make_token(key_id, p8)


def _content_label(screenshot_id: str) -> str:
    return CONTENT_LABEL_BY_ID.get(screenshot_id, "")


def fetch_state(token: str) -> dict[str, Any]:
    _verify_version(token)
    by_locale = _localizations_by_locale(token)
    loc = by_locale.get(LOCALE)
    if not loc:
        raise SystemExit(f"Missing ASC localization for locale={LOCALE}")

    loc_id = str(loc.get("id") or "")
    ss_set = _find_phone_set(token, loc_id, LOCALE)
    set_id = str(ss_set.get("id") or "")
    screenshots = _screenshots_for_set(token, set_id)
    ids = _id_list(screenshots)

    if len(ids) != SCREENSHOT_COUNT or any(not value for value in ids):
        raise SystemExit(
            f"ASC {MARKET}/{LOCALE}/{DISPLAY_TYPE}: expected {SCREENSHOT_COUNT} screenshots, "
            f"observed {len(ids)} ids={json.dumps(ids, ensure_ascii=False)}"
        )

    return {
        "platform": "ASC",
        "market": MARKET,
        "locale": LOCALE,
        "displayType": DISPLAY_TYPE,
        "appId": APP_ID,
        "versionId": TARGET_VERSION_ID,
        "versionString": TARGET_VERSION,
        "appStoreState": TARGET_STATE,
        "targetPlatform": TARGET_PLATFORM,
        "localizationId": loc_id,
        "screenshotSetId": set_id,
        "ids": ids,
        "matchesWrongSwapped": ids == WRONG_SWAPPED_IDS,
        "matchesTarget": ids == TARGET_IDS,
    }


def patch_order(token: str, set_id: str, ids: list[str]) -> None:
    payload = {"data": [{"type": "appScreenshots", "id": screenshot_id} for screenshot_id in ids]}
    _request_json(
        token,
        f"{BASE}/appScreenshotSets/{set_id}/relationships/appScreenshots",
        method="PATCH",
        body=payload,
    )


def print_state(state: dict[str, Any], *, label: str) -> None:
    print(
        f"\nASC {label}: app={APP_ID} versionId={TARGET_VERSION_ID} "
        f"locale={LOCALE} displayType={DISPLAY_TYPE} set={state['screenshotSetId']}"
    )
    print(f"  matches wrong-swapped guard: {state['matchesWrongSwapped']}")
    print(f"  matches target: {state['matchesTarget']}")
    print("  current live IDs:")
    for position, screenshot_id in enumerate(state["ids"], start=1):
        suffix = f" content={_content_label(screenshot_id)}" if _content_label(screenshot_id) else ""
        print(f"    pos{position:02d}: id={screenshot_id}{suffix}")


def verify_expected(label: str, expected_ids: list[str]) -> dict[str, Any]:
    state = fetch_state(_fresh_token())
    print_state(state, label=label)
    if state["ids"] != expected_ids:
        raise SystemExit(
            f"ASC {label} verify failed: "
            f"expected={json.dumps(expected_ids, ensure_ascii=False)} "
            f"observed={json.dumps(state['ids'], ensure_ascii=False)}"
        )
    return state


def apply_fix(wait_seconds: int) -> dict[str, Any]:
    before = fetch_state(_fresh_token())
    print_state(before, label="BEFORE WRITE")

    if before["matchesTarget"]:
        print("\nASC already matches target order; no PATCH sent.")
        immediate = verify_expected("VERIFY IMMEDIATE", TARGET_IDS)
        if wait_seconds > 0:
            print(f"\nASC wait {wait_seconds}s before delayed verify...")
            time.sleep(wait_seconds)
        delayed = verify_expected("VERIFY DELAYED", TARGET_IDS)
        return {
            "status": "already_target_no_write",
            "before": before,
            "immediateVerify": immediate,
            "delayedVerify": delayed,
        }

    if not before["matchesWrongSwapped"]:
        raise SystemExit(
            "Refusing ASC PATCH: live order is not the exact known wrong-swapped JP state. "
            f"observed={json.dumps(before['ids'], ensure_ascii=False)} "
            f"expectedWrong={json.dumps(WRONG_SWAPPED_IDS, ensure_ascii=False)}"
        )

    print("\nASC API write to execute:")
    print(f"  PATCH {BASE}/appScreenshotSets/{before['screenshotSetId']}/relationships/appScreenshots")
    print("  payload IDs by new position:")
    for position, screenshot_id in enumerate(TARGET_IDS, start=1):
        suffix = f" content={_content_label(screenshot_id)}" if _content_label(screenshot_id) else ""
        print(f"    pos{position:02d}: id={screenshot_id}{suffix}")

    patch_order(_fresh_token(), before["screenshotSetId"], TARGET_IDS)

    immediate = verify_expected("VERIFY IMMEDIATE", TARGET_IDS)
    if wait_seconds > 0:
        print(f"\nASC wait {wait_seconds}s before delayed verify...")
        time.sleep(wait_seconds)
    delayed = verify_expected("VERIFY DELAYED", TARGET_IDS)

    return {
        "status": "patched_and_verified",
        "before": before,
        "targetIds": TARGET_IDS,
        "immediateVerify": immediate,
        "delayedVerify": delayed,
    }


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Inspect or revert JP ASC screenshot positions 2/3 only.")
    parser.add_argument("--apply", action="store_true", help="Patch JP APP_IPHONE_67 order if current state is the known wrong-swapped order.")
    parser.add_argument("--json", action="store_true", help="Print RESULT_JSON at the end.")
    parser.add_argument(
        "--wait-seconds",
        type=int,
        default=65,
        help="Delayed verification wait after apply. Default: 65.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    if args.wait_seconds < 0:
        raise SystemExit("--wait-seconds must be >= 0")

    print("ASC read API calls:")
    print(f"  GET {BASE}/appStoreVersions/{TARGET_VERSION_ID}")
    print(f"  GET {BASE}/appStoreVersions/{TARGET_VERSION_ID}/appStoreVersionLocalizations?limit=200")
    print(f"  GET {BASE}/appStoreVersionLocalizations/{{localizationId}}/appScreenshotSets?limit=200")
    print(f"  GET {BASE}/appScreenshotSets/{{screenshotSetId}}/appScreenshots?limit=200")

    if args.apply:
        result = apply_fix(args.wait_seconds)
    else:
        state = fetch_state(_fresh_token())
        print_state(state, label="INSPECT ONLY")
        result = {"status": "inspect_only_no_write", "before": state}

    if args.json:
        print("\nRESULT_JSON")
        print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
