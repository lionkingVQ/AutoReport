#!/usr/bin/env python3
"""Targeted JP screenshot 2/3 swap fix for ASC APP_IPHONE_67.

This is intentionally scoped to:
  app 933081417, appStoreVersion 6.8.39 PREPARE_FOR_SUBMISSION,
  locale ja, displayType APP_IPHONE_67.

Default mode is inspect-only. --apply patches the appScreenshot relationship
only when the current live order is the known partial JP state:
  [old1, old2, old3, old6, old4, old5, old7, old8]
and changes it to:
  [old1, old3, old2, old6, old4, old5, old7, old8]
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
    EXPECTED_OLD_IDS,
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
PARTIAL_ORDER = (1, 2, 3, 6, 4, 5, 7, 8)
INTENDED_ORDER = (1, 3, 2, 6, 4, 5, 7, 8)


def _ordered_old_ids(order: tuple[int, ...]) -> list[str]:
    old_ids = list(EXPECTED_OLD_IDS[LOCALE])
    return [old_ids[old_position - 1] for old_position in order]


def _old_position_for_id(screenshot_id: str) -> int | None:
    old_ids = list(EXPECTED_OLD_IDS[LOCALE])
    try:
        return old_ids.index(screenshot_id) + 1
    except ValueError:
        return None


def _fresh_token() -> str:
    key_id, p8 = load_asc_cfg()
    return make_token(key_id, p8)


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

    old_positions = [_old_position_for_id(value) for value in ids]
    partial_ids = _ordered_old_ids(PARTIAL_ORDER)
    intended_ids = _ordered_old_ids(INTENDED_ORDER)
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
        "oldPositions": old_positions,
        "matchesPartialUnswapped23": ids == partial_ids,
        "matchesIntended": ids == intended_ids,
        "partialOrder": list(PARTIAL_ORDER),
        "intendedOrder": list(INTENDED_ORDER),
    }


def corrected_ids_from_current(state: dict[str, Any]) -> list[str]:
    current = list(state["ids"])
    corrected = current[:]
    corrected[1], corrected[2] = corrected[2], corrected[1]
    intended = _ordered_old_ids(INTENDED_ORDER)
    if corrected != intended:
        raise SystemExit(
            "Refusing ASC patch: swapping current positions 2/3 does not produce intended JP order. "
            f"currentOldPositions={json.dumps(state['oldPositions'])} "
            f"corrected={json.dumps(corrected, ensure_ascii=False)} "
            f"intended={json.dumps(intended, ensure_ascii=False)}"
        )
    return corrected


def patch_order(token: str, set_id: str, ids: list[str]) -> None:
    payload = {"data": [{"type": "appScreenshots", "id": screenshot_id} for screenshot_id in ids]}
    _request_json(
        token,
        f"{BASE}/appScreenshotSets/{set_id}/relationships/appScreenshots",
        method="PATCH",
        body=payload,
    )


def positions_2_3(state: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    for index in (1, 2):
        rows.append(
            {
                "position": index + 1,
                "oldPosition": state["oldPositions"][index],
                "id": state["ids"][index],
            }
        )
    return rows


def print_state(state: dict[str, Any], *, label: str) -> None:
    print(
        f"\nASC {label}: app={APP_ID} versionId={TARGET_VERSION_ID} "
        f"locale={LOCALE} displayType={DISPLAY_TYPE} set={state['screenshotSetId']}"
    )
    print(f"  current old-position order: {json.dumps(state['oldPositions'])}")
    print(f"  partial unswapped 2/3 expected: {json.dumps(state['partialOrder'])}")
    print(f"  fully intended order: {json.dumps(state['intendedOrder'])}")
    print(f"  matches partial unswapped 2/3: {state['matchesPartialUnswapped23']}")
    print(f"  matches fully intended: {state['matchesIntended']}")
    print("  current live IDs:")
    for position, (old_position, screenshot_id) in enumerate(zip(state["oldPositions"], state["ids"]), start=1):
        old_label = f"old{old_position}" if old_position else "old?"
        print(f"    pos{position:02d}: {old_label} id={screenshot_id}")


def apply_fix(wait_seconds: int) -> dict[str, Any]:
    before = fetch_state(_fresh_token())
    print_state(before, label="BEFORE WRITE")

    if before["matchesIntended"]:
        print("\nASC already has the fully intended JP order; no PATCH sent.")
        immediate = fetch_state(_fresh_token())
        print_state(immediate, label="VERIFY IMMEDIATE")
        if wait_seconds > 0:
            print(f"\nASC wait {wait_seconds}s before delayed verify...")
            time.sleep(wait_seconds)
        delayed = fetch_state(_fresh_token())
        print_state(delayed, label="VERIFY DELAYED")
        return {
            "status": "already_intended_no_write",
            "before": before,
            "immediateVerify": immediate,
            "delayedVerify": delayed,
        }

    if not before["matchesPartialUnswapped23"]:
        raise SystemExit(
            "Refusing ASC PATCH: live order is not the known partial JP state. "
            f"observedOldPositions={json.dumps(before['oldPositions'])}"
        )

    corrected = corrected_ids_from_current(before)
    print("\nASC API write to execute:")
    print(f"  PATCH {BASE}/appScreenshotSets/{before['screenshotSetId']}/relationships/appScreenshots")
    print("  payload IDs by new position:")
    for position, screenshot_id in enumerate(corrected, start=1):
        print(f"    pos{position:02d}: id={screenshot_id}")

    patch_order(_fresh_token(), before["screenshotSetId"], corrected)

    immediate = fetch_state(_fresh_token())
    print_state(immediate, label="VERIFY IMMEDIATE")
    if immediate["ids"] != corrected:
        raise SystemExit(
            "ASC immediate verify failed: "
            f"expected={json.dumps(corrected, ensure_ascii=False)} "
            f"observed={json.dumps(immediate['ids'], ensure_ascii=False)}"
        )

    if wait_seconds > 0:
        print(f"\nASC wait {wait_seconds}s before delayed verify...")
        time.sleep(wait_seconds)
    delayed = fetch_state(_fresh_token())
    print_state(delayed, label="VERIFY DELAYED")
    if delayed["ids"] != corrected:
        raise SystemExit(
            "ASC delayed verify failed: "
            f"expected={json.dumps(corrected, ensure_ascii=False)} "
            f"observed={json.dumps(delayed['ids'], ensure_ascii=False)}"
        )

    return {
        "status": "patched_and_verified",
        "before": before,
        "correctedIds": corrected,
        "immediateVerify": immediate,
        "delayedVerify": delayed,
    }


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Inspect or fix the JP ASC screenshot position 2/3 swap only.")
    parser.add_argument("--apply", action="store_true", help="Patch JP APP_IPHONE_67 order if current state is the known partial order.")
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
        result = {"status": "inspect_only_no_write", "before": state, "positions2And3": positions_2_3(state)}

    if args.json:
        print("\nRESULT_JSON")
        print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
