from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from aso_utils import configure_stdout, print_json, read_json, repo_root, write_json
from build_bg_registry import CONTRAST_LUMINANCE_THRESHOLD, build_registry

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[1]))
from product import product_info_dir  # noqa: E402


DEFAULT_SETS_DIR = product_info_dir("aso-backgrounds", "sets")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Scan ASO background sets and rebuild registry/meta/index JSON."
    )
    parser.add_argument(
        "--sets-dir",
        type=Path,
        default=DEFAULT_SETS_DIR,
        help="Directory containing background set folders.",
    )
    return parser.parse_args()


def resolve_path(path: Path) -> Path:
    return path.resolve() if path.is_absolute() else (repo_root() / path).resolve()


def title_label(name: str) -> str:
    return " ".join(part for part in name.replace("_", " ").replace("-", " ").title().split())


def png_files(set_dir: Path) -> list[Path]:
    return sorted(set_dir.glob("*.png"), key=lambda path: path.name.lower())


def default_meta(name: str, first_theme: str | None = None) -> dict[str, str]:
    return {
        "label": title_label(name),
        "audience": "unspecified",
        "energy": "unspecified",
        "default_text_theme": first_theme or "dark",
        "note": "",
    }


def load_or_create_meta(set_dir: Path, name: str, registry: list[dict[str, Any]]) -> dict[str, str]:
    meta_path = set_dir / "meta.json"
    first_theme = None
    if registry:
        first_theme = str(registry[0].get("text_theme_recommended") or "dark")

    if meta_path.is_file():
        raw = read_json(meta_path)
        meta = default_meta(name, first_theme)
        if isinstance(raw, dict):
            for key in meta:
                if raw.get(key) is not None:
                    meta[key] = str(raw[key])
        write_json(meta_path, meta)
        return meta

    meta = default_meta(name, first_theme)
    write_json(meta_path, meta)
    return meta


def scan_set_dir(set_dir: Path, threshold: int = CONTRAST_LUMINANCE_THRESHOLD) -> dict[str, Any] | None:
    images = png_files(set_dir)
    if not images:
        return None

    registry = build_registry(set_dir, threshold)
    write_json(set_dir / "registry.json", registry)
    meta = load_or_create_meta(set_dir, set_dir.name, registry)
    return {
        "name": set_dir.name,
        "label": meta["label"],
        "audience": meta["audience"],
        "energy": meta["energy"],
        "default_text_theme": meta["default_text_theme"],
        "note": meta["note"],
        "frame_count": len(registry),
    }


def build_all_sets(
    sets_dir: Path | None = None,
    threshold: int = CONTRAST_LUMINANCE_THRESHOLD,
) -> dict[str, Any]:
    root = repo_root()
    resolved_sets_dir = resolve_path(sets_dir or DEFAULT_SETS_DIR)
    resolved_sets_dir.mkdir(parents=True, exist_ok=True)

    sets: list[dict[str, Any]] = []
    for set_dir in sorted(
        (path for path in resolved_sets_dir.iterdir() if path.is_dir()),
        key=lambda path: path.name.lower(),
    ):
        entry = scan_set_dir(set_dir, threshold)
        if entry is not None:
            sets.append(entry)

    index_path = resolved_sets_dir / "index.json"
    write_json(index_path, sets)
    return {
        "sets_dir": resolved_sets_dir.resolve().relative_to(root).as_posix(),
        "index": index_path.resolve().relative_to(root).as_posix(),
        "set_count": len(sets),
        "sets": sets,
    }


def main() -> int:
    configure_stdout()
    args = parse_args()
    result = build_all_sets(args.sets_dir)
    print_json(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
