from __future__ import annotations

import copy
import json
import os
import sys
from pathlib import Path
from typing import Any


def configure_stdout() -> None:
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
            sys.stderr.reconfigure(encoding="utf-8")
        except AttributeError:
            os.environ.setdefault("PYTHONIOENCODING", "utf-8")


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def read_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8-sig") as handle:
        return json.load(handle)


def screenshot_layout(brand: dict[str, Any]) -> dict[str, Any]:
    layout = brand.get("screenshot_layout")
    return layout if isinstance(layout, dict) else {}


def recursive_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    merged = copy.deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = recursive_merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def apply_store_screenshot_layout(brand: dict[str, Any], store: str) -> dict[str, Any]:
    layout = screenshot_layout(brand)
    by_store = layout.get("by_store")
    if not isinstance(by_store, dict):
        return brand
    store_override = by_store.get(store)
    if not isinstance(store_override, dict):
        return brand

    effective_brand = dict(brand)
    effective_brand["screenshot_layout"] = recursive_merge(layout, store_override)
    return effective_brand


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


def print_json(data: Any) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2))


def resolve_repo_path(value: str | Path, base: Path | None = None) -> Path:
    path = Path(value)
    if path.is_absolute():
        return path
    return (base or repo_root() / path).resolve()


def store_spec_path(template_dir: Path | None = None) -> Path:
    root = repo_root()
    if template_dir is not None:
        candidate = template_dir / "store-spec.json"
        if candidate.is_file():
            return candidate
    return root / ".claude" / "skills" / "designer-aso" / "templates" / "store-spec.json"


def load_store_spec(template_dir: Path | None = None) -> dict[str, Any]:
    return read_json(store_spec_path(template_dir))


def get_device_spec(store: str, device: str, template_dir: Path | None = None) -> dict[str, Any]:
    spec = load_store_spec(template_dir)
    try:
        return spec[store]["devices"][device]
    except KeyError as exc:
        raise ValueError(f"Unknown store/device: {store}/{device}") from exc


def image_has_alpha(mode: str) -> bool:
    return mode in {"LA", "RGBA", "PA"} or (mode == "P")  # agnostic-ok: "PA" ở đây là chế độ ảnh của Pillow (palette + alpha), không phải mã sản phẩm
