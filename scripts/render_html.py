"""Render a local HTML document to a PNG with Playwright Chromium."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys


DEFAULT_WIDTH = 1080
DEFAULT_HEIGHT = 1350


def positive_int(value: str) -> int:
    parsed = int(value)
    if parsed <= 0:
        raise argparse.ArgumentTypeError("must be greater than zero")
    return parsed


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Render a local HTML file to a viewport-sized PNG."
    )
    parser.add_argument("--html", required=True, type=Path, help="Input HTML path")
    parser.add_argument("--out", required=True, type=Path, help="Output PNG path")
    parser.add_argument("--width", type=positive_int, default=DEFAULT_WIDTH)
    parser.add_argument("--height", type=positive_int, default=DEFAULT_HEIGHT)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    html_path = args.html.resolve()
    output_path = args.out.resolve()
    if not html_path.is_file():
        print(f"ERROR: HTML file does not exist: {html_path}", file=sys.stderr)
        return 2
    if output_path.suffix.lower() != ".png":
        print("ERROR: --out must end in .png.", file=sys.stderr)
        return 2

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print(
            "ERROR: Playwright is missing. Run: pip install -r requirements.txt",
            file=sys.stderr,
        )
        return 2

    output_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            try:
                page = browser.new_page(
                    viewport={"width": args.width, "height": args.height},
                    device_scale_factor=1,
                )
                # Path.as_uri() correctly produces file:///D:/... and URL-encodes spaces.
                page.goto(html_path.as_uri(), wait_until="load")
                page.wait_for_function(
                    "!document.fonts || document.fonts.status === 'loaded'",
                    timeout=10_000,
                )
                page.screenshot(
                    path=str(output_path),
                    type="png",
                    full_page=False,
                    animations="disabled",
                    caret="hide",
                )
            finally:
                browser.close()
    except Exception as exc:
        print(f"ERROR: HTML rendering failed: {exc}", file=sys.stderr)
        print(
            "If Chromium is missing, run: python -m playwright install chromium",
            file=sys.stderr,
        )
        return 1

    print(f"Created PNG: {output_path} ({output_path.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
