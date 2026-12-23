#!/usr/bin/env python3
"""Extra Play Console UI-export passes: per-market Store daily + UTM source.

The core exporter (`play_console_export.py`) pulls the unique 2D data
(country x traffic-source crosstab + keyword per market). This companion adds
the two datasets the legacy manual-export set also had but the core run does
not produce:

  - Per-market Store DAILY series (dimension=country, filter Country=market) —
    uses the SAME proven Country filter the keyword pass uses.
  - UTM source breakdown (dimension=UTM_SOURCE, no filter) + best-effort
    per-source daily (filter UTM source value).

It reuses the verified `export_report` from play_console_export, so it never
touches the working crosstab/keyword path. Output goes to a fresh staging dir;
`play_console_promote.py` converts it into Raw Data VN CSVs.

CLI:
  python scripts/play_console_export_extra.py --markets JP,VN,TW,ID,US \
      --date-range 2026_04_01-2026_05_31 [--include store,utm] [--out <dir>] [--headed]
"""

from __future__ import annotations

import argparse
import json
import random
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

from play_console_brave_session import get_authenticated_context
from play_console_export import (
    DEFAULT_OUT,
    MARKET_LABELS,
    NETWORK_HARD_STOP_429,
    ExportAbort,
    attach_network_guard,
    export_report,
    jitter_sleep,
    parse_markets,
    resolve_effective_date_range,
    resolve_out,
)
from playwright.sync_api import sync_playwright

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

UTM_DIM = "UTM_SOURCE"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Extra Play Console passes: per-market Store daily + UTM.")
    p.add_argument("--markets", default="JP,VN,TW,ID,US", help="Comma-separated markets.")
    p.add_argument("--date-range", required=True, help="e.g. 2026_04_01-2026_05_31.")
    p.add_argument("--include", default="store,utm", help="Comma list: store,utm.")
    p.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Staging output dir.")
    p.add_argument("--headed", action="store_true")
    return p.parse_args()


def run() -> int:
    args = parse_args()
    markets = parse_markets(args.markets)
    include = {x.strip().lower() for x in args.include.split(",") if x.strip()}
    out_dir = resolve_out(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    tmp_dir = out_dir / f".tmp_extra_{run_id}_{random.randint(1000, 9999)}"
    final_dir = out_dir / f"play_console_extra_{args.date_range}_{run_id}"
    tmp_dir.mkdir(parents=True, exist_ok=False)
    evidence_dir = tmp_dir / "evidence"
    evidence_dir.mkdir()

    manifest: dict = {"status": "running", "date_range": args.date_range, "markets": markets,
                      "include": sorted(include), "done": [], "skipped": []}

    try:
        with sync_playwright() as pw:
            effective_date_range = resolve_effective_date_range(pw, args.date_range, headed=args.headed)
            manifest["requested_date_range"] = args.date_range
            manifest["date_range"] = effective_date_range
            counters = {"429": 0, "5xx": 0}

            def export_on_fresh_context(*a, **kw):
                br = get_authenticated_context(pw, headless=not args.headed, timeout_seconds=45)
                if not br.authenticated:
                    raise ExportAbort("Brave automation profile chua authenticated: " + "; ".join(br.errors))
                assert br.context is not None and br.page is not None
                page = br.page
                local = attach_network_guard(page)
                try:
                    return export_report(page, *a, **kw)
                finally:
                    counters["429"] += local["429"]
                    counters["5xx"] += local["5xx"]
                    br.context.close()

            def export_with_retry(label, *a, attempts=3, **kw):
                # The report page intermittently takes >3 min to render, so the
                # "Add filter" combobox isn't found and export_report aborts. That
                # is transient — retry on a fresh context before giving up.
                last = None
                for i in range(1, attempts + 1):
                    try:
                        return export_on_fresh_context(*a, **kw)
                    except ExportAbort as exc:
                        last = exc
                        print(f"  [retry {i}/{attempts}] {label}: {type(exc).__name__}")
                        jitter_sleep(6.0, 16.0)
                raise last

            def hard_stop_check():
                if counters["429"] >= NETWORK_HARD_STOP_429:
                    raise ExportAbort(f"HTTP 429 lap lai {counters['429']} lan; hard-stop.")

            print(f"Output temp: {tmp_dir}")

            # ---- per-market Store daily ----
            # NOTE: filter field MUST differ from the breakdown dimension, else Play
            # Console ignores the filter (verified: dimension=PLAY_COUNTRY + filter
            # Country=JP returns all 192 countries). So break down by TRAFFIC_SOURCE
            # and filter Country=market — the daily_performance then resolves to that
            # market's all-source total (= per-market Store daily).
            if "store" in include:
                for market in markets:
                    report, rows = export_with_retry(
                        f"store_{market.lower()}",
                        tmp_dir, f"store_{market.lower()}", "TRAFFIC_SOURCE", effective_date_range,
                        filters={"Country / region": MARKET_LABELS[market]}, evidence_dir=evidence_dir,
                    )
                    manifest["done"].append(f"store_{market.lower()} (breakdown_rows={report.row_count})")
                    print(f"  store_{market.lower()}: breakdown_rows={report.row_count} (expect ~4 sources, NOT 192 countries)")
                    hard_stop_check()
                    jitter_sleep()

            # ---- UTM breakdown (per-source period totals) ----
            # Only the no-filter breakdown is valid. Per-source DAILY can't be obtained
            # (filtering UTM source while breaking down by UTM source is ignored, and
            # other breakdown dims don't accept a UTM-source filter reliably) — skip it,
            # don't fake it. The breakdown total carries the per-source totals (the value).
            if "utm" in include:
                utm_report, _ = export_with_retry(
                    "utm_total",
                    tmp_dir, "utm_total", UTM_DIM, effective_date_range, filters={}, evidence_dir=evidence_dir,
                )
                manifest["done"].append(f"utm_total breakdown (rows={utm_report.row_count})")
                print(f"  utm_total: rows={utm_report.row_count}")
                manifest["skipped"].append("UTM per-source daily (không cô lập được 1 nguồn qua filter)")
                hard_stop_check()
                jitter_sleep()

            manifest["status"] = "completed"
            manifest["network_counters"] = counters
            (tmp_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

        if final_dir.exists():
            raise ExportAbort(f"Final dir da ton tai: {final_dir}")
        shutil.move(str(tmp_dir), str(final_dir))
        print(f"\nPROMOTED: {final_dir}")
        print(f"DONE: {manifest['done']}")
        if manifest["skipped"]:
            print(f"SKIPPED: {manifest['skipped']}")
        return 0
    except Exception:
        if tmp_dir.exists():
            failed_dir = out_dir / f"failed_extra_{run_id}_{random.randint(1000, 9999)}"
            shutil.move(str(tmp_dir), str(failed_dir))
            print(f"FAILED_ARTIFACTS: {failed_dir}")
        raise


def main() -> int:
    try:
        return run()
    except ExportAbort as exc:
        print(f"ERROR: ExportAbort: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
