from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

from aso_utils import configure_stdout, print_json, repo_root, write_json


def positive_int(value: str) -> int:
    parsed = int(value)
    if parsed <= 0:
        raise argparse.ArgumentTypeError("must be greater than zero")
    return parsed


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Probe rendered ASO frame geometry from the source HTML.")
    parser.add_argument("--html", required=True, type=Path, help="HTML file rendered by frame_compose.py")
    parser.add_argument("--width", required=True, type=positive_int)
    parser.add_argument("--height", required=True, type=positive_int)
    parser.add_argument("--out", required=True, type=Path)
    return parser.parse_args()


def resolve_path(path: Path) -> Path:
    return path.resolve() if path.is_absolute() else (repo_root() / path).resolve()


def fail(message: str, code: int = 1) -> int:
    print(f"ERROR: {message}", file=sys.stderr)
    return code


GEOMETRY_JS = """
() => {
  const frame = document.querySelector('.frame');
  const device = document.querySelector('.device-frame');
  const band = document.querySelector('.caption-band');
  if (!frame || !device || !band) {
    throw new Error('Missing required DOM nodes: .frame, .device-frame, .caption-band');
  }
  const rectObj = (rect) => ({
    x: rect.x,
    y: rect.y,
    w: rect.width,
    h: rect.height,
  });
  const roundRect = (rect) => [
    Math.round(rect.x),
    Math.round(rect.y),
    Math.round(rect.w),
    Math.round(rect.h),
  ];
  const css = getComputedStyle(device);
  const frameClasses = Array.from(frame.classList);
  const deviceClasses = Array.from(device.classList);
  const bandPos = frameClasses.includes('band-bottom') ? 'bottom' : 'top';
  const layout = frameClasses.includes('layout-overlay') ? 'overlay' : 'standard';
  let deviceStyle = 'phone';
  for (const value of ['realistic', 'tablet', 'none']) {
    if (deviceClasses.includes(value)) deviceStyle = value;
  }
  const deviceRectRaw = rectObj(device.getBoundingClientRect());
  const bandRectRaw = rectObj(band.getBoundingClientRect());

  function cssLengthToPx(value, base) {
    const raw = String(value || '').trim();
    if (!raw) return 0;
    if (raw.endsWith('%')) return parseFloat(raw) * base / 100;
    if (raw.endsWith('px')) return parseFloat(raw);
    const num = parseFloat(raw);
    return Number.isFinite(num) ? num : 0;
  }

  let screenRectRaw;
  let radiusPx = 0;
  const appImage = device.querySelector('.app-image');
  if (deviceStyle === 'realistic') {
    const sx = cssLengthToPx(css.getPropertyValue('--screen-x'), deviceRectRaw.w);
    const sy = cssLengthToPx(css.getPropertyValue('--screen-y'), deviceRectRaw.h);
    const sw = cssLengthToPx(css.getPropertyValue('--screen-w'), deviceRectRaw.w);
    const sh = cssLengthToPx(css.getPropertyValue('--screen-h'), deviceRectRaw.h);
    screenRectRaw = {x: deviceRectRaw.x + sx, y: deviceRectRaw.y + sy, w: sw, h: sh};
    if (appImage) {
      radiusPx = parseFloat(getComputedStyle(appImage).borderTopLeftRadius) || 0;
    } else {
      const radius = css.getPropertyValue('--screen-radius');
      radiusPx = cssLengthToPx(radius, Math.min(screenRectRaw.w, screenRectRaw.h));
    }
  } else {
    if (!appImage) throw new Error('Missing .device-frame .app-image for CSS device geometry');
    screenRectRaw = rectObj(appImage.getBoundingClientRect());
    radiusPx = parseFloat(getComputedStyle(appImage).borderTopLeftRadius) || 0;
  }
  return {
    frame_size: [Math.round(frame.getBoundingClientRect().width), Math.round(frame.getBoundingClientRect().height)],
    device_rect: roundRect(deviceRectRaw),
    screen_rect: roundRect(screenRectRaw),
    band_rect: roundRect(bandRectRaw),
    band_pos: bandPos,
    layout,
    device_style: deviceStyle,
    screen_radius_px: Math.round(radiusPx),
  };
}
"""


def main() -> int:
    configure_stdout()
    args = parse_args()
    html_path = resolve_path(args.html)
    out_path = resolve_path(args.out)
    if not html_path.is_file():
        return fail(f"HTML file does not exist: {html_path}", 2)
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return fail("Playwright is missing. Run: pip install -r requirements.txt", 2)

    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            try:
                page = browser.new_page(
                    viewport={"width": args.width, "height": args.height},
                    device_scale_factor=1,
                )
                page.goto(html_path.as_uri(), wait_until="load")
                page.wait_for_function(
                    "!document.fonts || document.fonts.status === 'loaded'",
                    timeout=10_000,
                )
                result: dict[str, Any] = page.evaluate(GEOMETRY_JS)
            finally:
                browser.close()
    except Exception as exc:
        return fail(f"Geometry probe failed: {exc}", 1)

    write_json(out_path, result)
    print_json(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
