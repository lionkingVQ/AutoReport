from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

from aso_utils import configure_stdout, get_device_spec, print_json, read_json, repo_root
from flatten_play import flatten_image
from frame_compose import compose_html, normalize_mode
from validate_store_image import validate_image

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[1]))
from product import product_info_dir  # noqa: E402


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Render ASO screenshot batch from manifest.")
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--brand-json", required=True, type=Path)
    parser.add_argument("--template-dir", required=True, type=Path)
    parser.add_argument("--ui-dir", type=Path, default=product_info_dir("app-ui"))
    parser.add_argument("--out-dir", required=True, type=Path)
    parser.add_argument("--scratch", type=Path)
    parser.add_argument("--validate", action="store_true")
    parser.add_argument("--no-flatten", action="store_true")
    return parser.parse_args()


def slug_part(value: str) -> str:
    value = str(value).strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "frame"


def render_html(html_path: Path, image_path: Path, width: int, height: int) -> subprocess.CompletedProcess[str]:
    root = repo_root()
    cmd = [
        sys.executable,
        str(root / "scripts" / "render_html.py"),
        "--html",
        str(html_path),
        "--out",
        str(image_path),
        "--width",
        str(width),
        "--height",
        str(height),
    ]
    return subprocess.run(cmd, cwd=root, text=True, capture_output=True)


def render_batch(
    *,
    manifest_path: Path,
    brand_json: Path,
    template_dir: Path,
    ui_dir: Path,
    out_dir: Path,
    scratch: Path,
    validate: bool,
    no_flatten: bool,
) -> dict[str, Any]:
    root = repo_root()
    manifest = read_json(manifest_path)
    brand = read_json(brand_json)
    store = manifest["store"]
    device = manifest["device"]
    locale = manifest["locale"]
    style = manifest.get("style", "B")
    variant = manifest.get("variant", "A")
    mode, mode_flags = normalize_mode(manifest.get("mode", "basic"))
    set_device_style = manifest.get("device_style")
    set_layout = manifest.get("layout")
    set_band_pos = manifest.get("band_pos")
    headline_size_px = manifest.get("headline_size_px")
    sub_size_px = manifest.get("sub_size_px")
    device_spec = get_device_spec(store, device, template_dir)
    width = int(device_spec["width"])
    height = int(device_spec["height"])
    app_slug = brand["app"]["slug"]

    out_dir.mkdir(parents=True, exist_ok=True)
    scratch.mkdir(parents=True, exist_ok=True)
    frames: list[dict[str, Any]] = []

    for frame in manifest["frames"]:
        order = int(frame["order"])
        role = frame["role"]
        stem = f"{app_slug}_{store}_{device}_{order:02d}-{slug_part(role)}_{locale}_{variant}"
        html_path = scratch / f"{stem}.html"
        raw_png = scratch / f"{stem}.raw.png" if store == "play" and not no_flatten else out_dir / f"{stem}.png"
        final_png = out_dir / f"{stem}.png"
        flags: list[str] = [*mode_flags]
        status = "completed"
        errors: list[str] = []

        try:
            compose_result = compose_html(
                brand_json=brand_json,
                template_dir=template_dir,
                store=store,
                device=device,
                locale=locale,
                style_key=style,
                frame=frame,
                ui_dir=ui_dir,
                out_html=html_path,
                placeholder_ok=True,
                mode=mode,
                set_device_style=set_device_style,
                set_layout=set_layout,
                set_band_pos=set_band_pos,
                headline_size_px=headline_size_px,
                sub_size_px=sub_size_px,
            )
            flags.extend(compose_result.get("flags", []))
            rendered = render_html(html_path, raw_png, width, height)
            if rendered.returncode != 0:
                status = "failed"
                errors.append(rendered.stderr.strip() or rendered.stdout.strip())
            elif store == "play" and not no_flatten:
                flatten_result = flatten_image(raw_png, final_png, "#FFFFFF", False)
                if flatten_result.get("had_alpha"):
                    flags.append("flattened_alpha")
            else:
                final_png = raw_png

            validation = None
            if status == "completed" and validate:
                validation = validate_image(final_png, store, device)
                if not validation["ok"]:
                    status = "failed"
                    flags.extend(validation["flags"])
                    errors.append("validate_store_image failed")
            frames.append(
                {
                    "order": order,
                    "role": role,
                    "mode": compose_result.get("mode", mode),
                    "status": status,
                    "image_path": str(final_png.resolve()) if final_png.exists() else None,
                    "html_path": str(html_path.resolve()),
                    "px": [width, height],
                    "band_h": compose_result.get("band_h"),
                    "headline_size_px": compose_result.get("headline_size_px", compose_result.get("headline_size")),
                    "sub_size_px": compose_result.get("sub_size_px", compose_result.get("sub_size")),
                    "layout_profile": compose_result.get("layout_profile"),
                    "flags": sorted(set(flags)),
                    "validation": validation,
                    "errors": errors,
                }
            )
        except Exception as exc:
            frames.append(
                {
                    "order": order,
                    "role": role,
                    "mode": mode,
                    "status": "failed",
                    "image_path": None,
                    "html_path": str(html_path.resolve()),
                    "px": [width, height],
                    "flags": sorted(set(flags)),
                    "errors": [str(exc)],
                }
            )

    counts = {
        "total": len(frames),
        "completed": sum(1 for frame in frames if frame["status"] == "completed"),
        "failed": sum(1 for frame in frames if frame["status"] == "failed"),
    }
    return {
        "manifest": str(manifest_path.resolve()),
        "out_dir": str(out_dir.resolve()),
        "frames": frames,
        "counts": counts,
    }


def main() -> int:
    configure_stdout()
    args = parse_args()
    root = repo_root()
    manifest_path = (root / args.manifest).resolve() if not args.manifest.is_absolute() else args.manifest.resolve()
    brand_json = (root / args.brand_json).resolve() if not args.brand_json.is_absolute() else args.brand_json.resolve()
    template_dir = (root / args.template_dir).resolve() if not args.template_dir.is_absolute() else args.template_dir.resolve()
    ui_dir = (root / args.ui_dir).resolve() if not args.ui_dir.is_absolute() else args.ui_dir.resolve()
    out_dir = (root / args.out_dir).resolve() if not args.out_dir.is_absolute() else args.out_dir.resolve()
    scratch = args.scratch or out_dir / "_scratch"
    scratch = (root / scratch).resolve() if not scratch.is_absolute() else scratch.resolve()
    summary = render_batch(
        manifest_path=manifest_path,
        brand_json=brand_json,
        template_dir=template_dir,
        ui_dir=ui_dir,
        out_dir=out_dir,
        scratch=scratch,
        validate=args.validate,
        no_flatten=args.no_flatten,
    )
    print_json(summary)
    return 1 if summary["counts"]["failed"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
