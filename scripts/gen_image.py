"""Generate a PNG with OpenAI GPT Image models.

This script intentionally accepts only an API key from OPENAI_API_KEY. A Codex
or ChatGPT login token is not an OpenAI Platform API credential and must not be
copied into this workflow.
"""

from __future__ import annotations

import argparse
import base64
from contextlib import ExitStack
import os
from pathlib import Path
import re
import sys
from typing import BinaryIO
from urllib.request import urlopen


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
LEGACY_SIZES = {"1024x1024", "1024x1536", "1536x1024", "auto"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a PNG through the OpenAI Images API."
    )
    parser.add_argument("--prompt", required=True, help="Image prompt")
    parser.add_argument(
        "--size",
        required=True,
        help="Output size as WIDTHxHEIGHT (for example 1024x1024)",
    )
    parser.add_argument("--out", required=True, type=Path, help="Output PNG path")
    parser.add_argument(
        "--ref",
        action="append",
        default=[],
        type=Path,
        help="Reference image; repeat for multiple images (uses images.edit)",
    )
    parser.add_argument(
        "--model",
        default=os.environ.get("OPENAI_IMAGE_MODEL", "gpt-image-1"),
        help="GPT Image model (default: OPENAI_IMAGE_MODEL or gpt-image-1)",
    )
    parser.add_argument(
        "--quality",
        choices=("low", "medium", "high", "auto"),
        default="auto",
    )
    return parser.parse_args()


def fail(message: str, exit_code: int = 2) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(exit_code)


def validate_args(args: argparse.Namespace) -> None:
    if not args.prompt.strip():
        fail("--prompt must not be empty.")

    if args.size != "auto" and not re.fullmatch(r"[1-9]\d*x[1-9]\d*", args.size):
        fail("--size must use WIDTHxHEIGHT, for example 1024x1024.")

    if args.model != "gpt-image-2" and args.size not in LEGACY_SIZES:
        fail(
            f"{args.model} supports only 1024x1024, 1024x1536, "
            "1536x1024, or auto."
        )

    if args.out.suffix.lower() != ".png":
        fail("--out must end in .png.")

    if len(args.ref) > 16:
        fail("The Images API accepts at most 16 reference images.")
    for image_path in args.ref:
        if not image_path.is_file():
            fail(f"Reference image does not exist: {image_path}")
        if image_path.stat().st_size > 50 * 1024 * 1024:
            fail(f"Reference image exceeds the 50 MB API limit: {image_path}")


def create_client():
    api_key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        fail(
            "OPENAI_API_KEY is not set. Create an OpenAI Platform API key at "
            "https://platform.openai.com/api-keys, set it in the environment, "
            "then rerun this command. ChatGPT/Codex login tokens are not valid "
            "substitutes."
        )
    try:
        from openai import OpenAI
    except ImportError:
        fail("The 'openai' package is missing. Run: pip install -r requirements.txt")

    base_url = os.environ.get("OPENAI_BASE_URL", "").strip()
    kwargs = {"api_key": api_key}
    if base_url:
        kwargs["base_url"] = base_url
    return OpenAI(**kwargs)


def call_api(args: argparse.Namespace):
    client = create_client()
    request = {
        "model": args.model,
        "prompt": args.prompt.strip(),
        "size": args.size,
        "quality": args.quality,
        "output_format": "png",
    }

    if not args.ref:
        return client.images.generate(**request)

    with ExitStack() as stack:
        images: list[BinaryIO] = [
            stack.enter_context(path.open("rb")) for path in args.ref
        ]
        request["image"] = images if len(images) > 1 else images[0]
        return client.images.edit(**request)


def extract_png(response) -> bytes:
    if not response.data:
        fail("The Images API returned no image data.", exit_code=1)
    item = response.data[0]
    if item.b64_json:
        raw = base64.b64decode(item.b64_json, validate=True)
    elif item.url:
        with urlopen(item.url, timeout=120) as source:  # nosec: API-provided URL
            raw = source.read()
    else:
        fail("The Images API response contained neither b64_json nor a URL.", 1)
    if not raw.startswith(PNG_SIGNATURE):
        fail("The Images API response was not a valid PNG.", exit_code=1)
    return raw


def main() -> int:
    args = parse_args()
    validate_args(args)
    try:
        response = call_api(args)
        png = extract_png(response)
    except SystemExit:
        raise
    except Exception as exc:
        status = getattr(exc, "status_code", None)
        suffix = f" (HTTP {status})" if status else ""
        fail(f"OpenAI Images API request failed{suffix}: {exc}", exit_code=1)

    output = args.out.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_name(f".{output.name}.tmp")
    temporary.write_bytes(png)
    temporary.replace(output)
    print(f"Created PNG: {output} ({output.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
