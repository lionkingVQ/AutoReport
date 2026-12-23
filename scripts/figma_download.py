#!/usr/bin/env python3
"""Download leaf Figma components as reusable image assets.

This CLI uses the Figma REST API with a personal access token from
``--token-file`` (default: ``config/figma-token.local``) or the
``FIGMA_TOKEN`` environment variable. The token is never printed.

Example:
    python scripts/figma_download.py --file-key abc123 --node-id 1:2 \
        --out references/device-frames --format png --scale 3
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import urlencode

import requests


API_BASE = "https://api.figma.com/v1"
MAX_IDS_PER_BATCH = 25
MAX_URL_LENGTH = 1900
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
SCREEN_NAME_TERMS = (
    "screen",
    "screenshot",
    "display",
    "wallpaper",
    "content",
    "safe area",
    "image",
)


if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


class FigmaDownloadError(RuntimeError):
    """Raised for hard failures that should exit non-zero."""


@dataclass
class Component:
    node_id: str
    name: str
    bbox: dict[str, Any] | None
    screen: dict[str, Any] | None
    filename: str = ""


def eprint(message: str) -> None:
    print(message, file=sys.stderr, flush=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Download leaf COMPONENT nodes from a Figma file."
    )
    parser.add_argument("--file-key", required=True, help="Figma file key.")
    parser.add_argument(
        "--node-id",
        help="Optional node/page id to scope discovery, for example 507:24672.",
    )
    parser.add_argument("--out", required=True, help="Output directory.")
    parser.add_argument(
        "--format",
        choices=("png", "svg"),
        default="png",
        help="Export format. Default: png.",
    )
    parser.add_argument(
        "--scale",
        type=float,
        default=3,
        help="PNG export scale. Ignored for SVG. Default: 3.",
    )
    parser.add_argument(
        "--token-file",
        default="config/figma-token.local",
        help="Path to a single-line Figma token file. Default: config/figma-token.local.",
    )
    return parser.parse_args()


def resolve_token_file(path_text: str) -> Path:
    path = Path(path_text)
    if path.is_absolute():
        return path

    cwd_candidate = Path.cwd() / path
    if cwd_candidate.exists():
        return cwd_candidate

    repo_candidate = Path(__file__).resolve().parents[1] / path
    return repo_candidate


def read_token(token_file: Path) -> str:
    token = ""
    if token_file.exists():
        lines = token_file.read_text(encoding="utf-8").splitlines()
        token = lines[0].strip() if lines else ""
    if not token:
        token = os.environ.get("FIGMA_TOKEN", "").strip()
    if not token:
        raise FigmaDownloadError(
            "Missing Figma token. Provide --token-file or set FIGMA_TOKEN."
        )
    return token


def api_error(response: requests.Response) -> str:
    body = response.text.strip()
    try:
        parsed = response.json()
    except ValueError:
        parsed = None
    if isinstance(parsed, dict):
        err = parsed.get("err") or parsed.get("message") or parsed
        body = json.dumps(err, ensure_ascii=False)
    return f"Figma API HTTP {response.status_code}: {body}"


def figma_get(
    session: requests.Session,
    path: str,
    params: dict[str, Any] | None = None,
) -> dict[str, Any]:
    url = f"{API_BASE}{path}"
    try:
        response = session.get(url, params=params, timeout=(10, 120))
    except requests.RequestException as exc:
        raise FigmaDownloadError(f"Figma API request failed: {exc}") from exc

    if response.status_code >= 400:
        raise FigmaDownloadError(api_error(response))

    try:
        payload = response.json()
    except ValueError as exc:
        raise FigmaDownloadError("Figma API returned non-JSON response.") from exc

    if isinstance(payload, dict) and payload.get("err"):
        raise FigmaDownloadError(
            f"Figma API error: {json.dumps(payload['err'], ensure_ascii=False)}"
        )
    return payload


def clean_rect(box: dict[str, Any] | None) -> dict[str, Any] | None:
    if not isinstance(box, dict):
        return None
    result: dict[str, Any] = {}
    for key in ("x", "y", "width", "height"):
        value = box.get(key)
        if not isinstance(value, (int, float)):
            return None
        rounded = round(float(value), 4)
        result[key] = int(rounded) if rounded.is_integer() else rounded
    return result


def name_matches_screen(name: str) -> bool:
    normalized = re.sub(r"[\s_\-]+", " ", name.casefold())
    return any(term in normalized for term in SCREEN_NAME_TERMS)


def find_screen_box(node: dict[str, Any]) -> dict[str, Any] | None:
    for child in node.get("children", []) or []:
        if name_matches_screen(str(child.get("name", ""))):
            box = clean_rect(child.get("absoluteBoundingBox"))
            if box:
                return box
        nested = find_screen_box(child)
        if nested:
            return nested
    return None


def relative_screen_box(
    component_box: dict[str, Any] | None,
    screen_box: dict[str, Any] | None,
) -> dict[str, Any] | None:
    if not component_box or not screen_box:
        return None
    values = {
        "x": float(screen_box["x"]) - float(component_box["x"]),
        "y": float(screen_box["y"]) - float(component_box["y"]),
        "width": float(screen_box["width"]),
        "height": float(screen_box["height"]),
    }
    cleaned: dict[str, Any] = {}
    for key, value in values.items():
        rounded = round(value, 4)
        cleaned[key] = int(rounded) if rounded.is_integer() else rounded
    return cleaned


def walk_components(
    node: dict[str, Any],
    components: list[Component],
    component_set_name: str | None = None,
) -> None:
    node_type = node.get("type")
    node_name = str(node.get("name", "")).strip() or "Component"
    current_set = component_set_name

    if node_type == "COMPONENT_SET":
        current_set = node_name

    if node_type == "INSTANCE":
        return

    if node_type == "COMPONENT":
        component_box = clean_rect(node.get("absoluteBoundingBox"))
        screen_box = find_screen_box(node)
        label = f"{current_set} / {node_name}" if current_set else node_name
        components.append(
            Component(
                node_id=str(node.get("id", "")),
                name=label,
                bbox=component_box,
                screen=relative_screen_box(component_box, screen_box),
            )
        )

    for child in node.get("children", []) or []:
        walk_components(child, components, current_set)


def discover_components(
    session: requests.Session,
    file_key: str,
    node_id: str | None,
) -> list[Component]:
    if node_id:
        eprint(f"Discovering components under node {node_id} ...")
        payload = figma_get(
            session,
            f"/files/{file_key}/nodes",
            {"ids": node_id, "depth": 4},
        )
        nodes = payload.get("nodes")
        if not isinstance(nodes, dict) or node_id not in nodes:
            raise FigmaDownloadError(f"Node not found in Figma response: {node_id}")
        root = nodes[node_id].get("document")
        if not isinstance(root, dict):
            raise FigmaDownloadError(f"Node response has no document: {node_id}")
        roots = [root]
    else:
        eprint("Discovering components in full file ...")
        payload = figma_get(session, f"/files/{file_key}")
        root = payload.get("document")
        if not isinstance(root, dict):
            raise FigmaDownloadError("File response has no document root.")
        roots = [root]

    components: list[Component] = []
    for root in roots:
        walk_components(root, components)

    components = [component for component in components if component.node_id]
    if not components:
        raise FigmaDownloadError("No leaf COMPONENT nodes found.")
    return components


def slug_part(text: str) -> str:
    ascii_text = (
        unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    )
    ascii_text = ascii_text.casefold()
    ascii_text = re.sub(r"[^a-z0-9]+", "-", ascii_text)
    ascii_text = re.sub(r"-+", "-", ascii_text).strip("-")
    return ascii_text or "component"


def slugify_label(label: str) -> str:
    parts = [slug_part(part) for part in re.split(r"\s*/\s*", label) if part.strip()]
    return "__".join(parts) if parts else "component"


def assign_filenames(components: list[Component], fmt: str) -> None:
    used: dict[str, int] = {}
    for component in components:
        base = slugify_label(component.name)
        count = used.get(base, 0) + 1
        used[base] = count
        suffix = "" if count == 1 else f"--{count}"
        component.filename = f"{base}{suffix}.{fmt}"


def prepared_url_length(file_key: str, ids: list[str], fmt: str, scale: float) -> int:
    params: dict[str, Any] = {"ids": ",".join(ids), "format": fmt}
    if fmt == "png":
        params["scale"] = scale
    return len(f"{API_BASE}/images/{file_key}?{urlencode(params)}")


def chunk_ids(
    file_key: str,
    ids: list[str],
    fmt: str,
    scale: float,
) -> list[list[str]]:
    chunks: list[list[str]] = []
    current: list[str] = []
    for node_id in ids:
        candidate = current + [node_id]
        if current and (
            len(candidate) > MAX_IDS_PER_BATCH
            or prepared_url_length(file_key, candidate, fmt, scale) > MAX_URL_LENGTH
        ):
            chunks.append(current)
            current = [node_id]
        else:
            current = candidate
    if current:
        chunks.append(current)
    return chunks


def request_image_urls(
    session: requests.Session,
    file_key: str,
    ids: list[str],
    fmt: str,
    scale: float,
) -> dict[str, str | None]:
    params: dict[str, Any] = {"ids": ",".join(ids), "format": fmt}
    if fmt == "png":
        params["scale"] = scale

    payload = figma_get(session, f"/images/{file_key}", params)
    images = payload.get("images")
    if not isinstance(images, dict):
        raise FigmaDownloadError("Figma images response has no images object.")
    return {node_id: images.get(node_id) for node_id in ids}


def get_image_urls_with_retries(
    session: requests.Session,
    file_key: str,
    ids: list[str],
    fmt: str,
    scale: float,
) -> tuple[dict[str, str], dict[str, str]]:
    urls: dict[str, str] = {}
    failures: dict[str, str] = {}

    chunks = chunk_ids(file_key, ids, fmt, scale)
    for batch_index, batch in enumerate(chunks, 1):
        pending = list(batch)
        eprint(f"Rendering batch {batch_index}/{len(chunks)} ({len(batch)} ids) ...")
        for attempt in range(1, 4):
            try:
                returned = request_image_urls(session, file_key, pending, fmt, scale)
            except FigmaDownloadError as exc:
                if "Render timeout" in str(exc) and len(pending) > 1:
                    midpoint = max(1, len(pending) // 2)
                    eprint(
                        f"  Batch render timed out; splitting {len(pending)} ids "
                        f"into {midpoint} and {len(pending) - midpoint}."
                    )
                    left_urls, left_failures = get_image_urls_with_retries(
                        session, file_key, pending[:midpoint], fmt, scale
                    )
                    right_urls, right_failures = get_image_urls_with_retries(
                        session, file_key, pending[midpoint:], fmt, scale
                    )
                    urls.update(left_urls)
                    urls.update(right_urls)
                    failures.update(left_failures)
                    failures.update(right_failures)
                    pending = []
                    break
                raise
            for node_id, url in returned.items():
                if url:
                    urls[node_id] = url
            pending = [node_id for node_id in pending if node_id not in urls]
            if not pending:
                break
            if attempt < 3:
                eprint(
                    f"  {len(pending)} urls still pending; retry {attempt + 1}/3 ..."
                )
                time.sleep(attempt)

        for node_id in pending:
            failures[node_id] = "Figma images API returned null after 3 attempts."

    return urls, failures


def download_url(url: str, destination: Path, fmt: str) -> None:
    tmp_path = destination.with_name(f"{destination.name}.tmp")
    tmp_path.unlink(missing_ok=True)
    try:
        with requests.get(url, stream=True, timeout=(10, 180)) as response:
            if response.status_code >= 400:
                raise FigmaDownloadError(f"image download HTTP {response.status_code}")
            with tmp_path.open("wb") as handle:
                for chunk in response.iter_content(chunk_size=1024 * 128):
                    if chunk:
                        handle.write(chunk)
        if fmt == "png" and tmp_path.read_bytes()[:8] != PNG_MAGIC:
            raise FigmaDownloadError("downloaded file is not a PNG")
        if tmp_path.stat().st_size == 0:
            raise FigmaDownloadError("downloaded file is empty")
        tmp_path.replace(destination)
    finally:
        tmp_path.unlink(missing_ok=True)


def download_with_retries(url: str, destination: Path, fmt: str) -> str | None:
    for attempt in range(1, 4):
        try:
            download_url(url, destination, fmt)
            return None
        except (FigmaDownloadError, requests.RequestException, OSError) as exc:
            error = str(exc)
            if attempt < 3:
                time.sleep(attempt)
            else:
                return error
    return "unknown download failure"


def figma_node_url(file_key: str, node_id: str) -> str:
    return f"https://www.figma.com/design/{file_key}/?node-id={node_id.replace(':', '-')}"


def source_url(file_key: str, node_id: str | None) -> str:
    if node_id:
        return figma_node_url(file_key, node_id)
    return f"https://www.figma.com/design/{file_key}/"


def manifest_entry(
    component: Component,
    out_dir: Path,
    file_key: str,
    fmt: str,
    scale: float | None,
) -> dict[str, Any]:
    path = out_dir / component.filename
    width = component.bbox["width"] if component.bbox else None
    height = component.bbox["height"] if component.bbox else None
    return {
        "node_id": component.node_id,
        "name": component.name,
        "file": component.filename,
        "format": fmt,
        "scale": scale,
        "width": width,
        "height": height,
        "screen": component.screen,
        "figma_url": figma_node_url(file_key, component.node_id),
        "bytes": path.stat().st_size if path.exists() else None,
    }


def write_manifest(
    out_dir: Path,
    file_key: str,
    node_id: str | None,
    entries: list[dict[str, Any]],
) -> None:
    manifest = {
        "meta": {
            "file_key": file_key,
            "node_id": node_id,
            "source_url": source_url(file_key, node_id),
            "exported_count": len(entries),
        },
        "entries": entries,
    }
    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def run() -> int:
    args = parse_args()
    if args.scale <= 0:
        raise FigmaDownloadError("--scale must be greater than 0.")
    if args.format == "svg" and args.scale != 3:
        eprint("Scale is ignored for SVG exports.")

    token = read_token(resolve_token_file(args.token_file))
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    session = requests.Session()
    session.headers.update({"X-Figma-Token": token})

    components = discover_components(session, args.file_key, args.node_id)
    assign_filenames(components, args.format)
    eprint(f"Found {len(components)} leaf components.")

    urls, render_failures = get_image_urls_with_retries(
        session,
        args.file_key,
        [component.node_id for component in components],
        args.format,
        args.scale,
    )

    download_failures: dict[str, str] = {}
    completed: list[Component] = []
    by_id = {component.node_id: component for component in components}
    for index, component in enumerate(components, 1):
        if component.node_id in render_failures:
            download_failures[component.node_id] = render_failures[component.node_id]
            continue
        url = urls.get(component.node_id)
        if not url:
            download_failures[component.node_id] = "No image URL returned."
            continue
        destination = out_dir / component.filename
        eprint(f"Downloading {index}/{len(components)} {component.filename} ...")
        error = download_with_retries(url, destination, args.format)
        if error:
            download_failures[component.node_id] = error
        else:
            completed.append(component)

    entries = [
        manifest_entry(
            component,
            out_dir,
            args.file_key,
            args.format,
            args.scale if args.format == "png" else None,
        )
        for component in completed
    ]
    write_manifest(out_dir, args.file_key, args.node_id, entries)

    if download_failures:
        details = "; ".join(
            f"{node_id} ({by_id.get(node_id, Component(node_id, node_id, None, None)).name}): {error}"
            for node_id, error in download_failures.items()
        )
        raise FigmaDownloadError(
            f"Failed to export {len(download_failures)} components: {details}"
        )

    print(f"Downloaded {len(completed)} images to {out_dir}")
    return 0


def main() -> None:
    try:
        raise SystemExit(run())
    except FigmaDownloadError as exc:
        eprint(f"ERROR: {exc}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
