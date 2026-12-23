#!/usr/bin/env python3
"""Read-only CI entry point for generated skill drift checks."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Sequence

import sync_skills


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Check .agents/skills and .claude/skills against the sidecar manifest."
        )
    )
    parser.add_argument(
        "--only",
        metavar="SKILL",
        help="restrict drift checking to one top-level skill",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    source_root, target_root = sync_skills.repository_roots(Path(__file__))
    try:
        diagnostics = sync_skills.check_drift(
            source_root,
            target_root,
            only_skill=args.only,
        )
    except sync_skills.SkillSyncError as exc:
        print(f"ERROR {exc}", file=sys.stderr)
        return 2

    if diagnostics:
        for diagnostic in diagnostics:
            print(f"ERROR {diagnostic}", file=sys.stderr)
        return 1
    if args.only is not None and sync_skills.is_codex_only_skill(
        source_root, args.only
    ):
        print(
            f"Skill {args.only!r} is codex-only; skipping Claude generation."
        )
    else:
        print("Skill mirror is in sync.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
