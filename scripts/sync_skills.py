#!/usr/bin/env python3
"""Generate the Claude skill mirror from the canonical .agents skill tree.

The generator is intentionally conservative: writes require ``--write`` and
ownership is derived exclusively from the target-side manifest.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import stat
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Callable, Mapping, Sequence


SOURCE_ROOT = Path(".agents") / "skills"
TARGET_ROOT = Path(".claude") / "skills"
MANIFEST_NAME = ".sync-manifest.json"
CODEX_ONLY_MARKER = ".codex-only"

KNOWN_BINARY_EXTENSIONS = frozenset(
    {
        ".7z",
        ".avi",
        ".bmp",
        ".docx",
        ".eot",
        ".gif",
        ".gz",
        ".ico",
        ".jpeg",
        ".jpg",
        ".mov",
        ".mp3",
        ".mp4",
        ".otf",
        ".p8",
        ".pdf",
        ".png",
        ".pptx",
        ".tar",
        ".ttf",
        ".webm",
        ".webp",
        ".woff",
        ".woff2",
        ".xlsx",
        ".zip",
    }
)

_OVERLAY_MARKERS = {
    "<!-- claude:only -->": ("claude", True),
    "<!-- /claude:only -->": ("claude", False),
    "<!-- codex:only -->": ("codex", True),
    "<!-- /codex:only -->": ("codex", False),
}
_OVERLAY_PATTERN = re.compile(
    "|".join(re.escape(marker) for marker in _OVERLAY_MARKERS)
)
_DOC_ANCHOR_PATTERN = re.compile(
    r"(?<![A-Za-z0-9_])AGENTS\.md(?![A-Za-z0-9_]|\.[A-Za-z0-9])"
)
_SHA256_PATTERN = re.compile(r"[0-9a-f]{64}\Z")


class SkillSyncError(RuntimeError):
    """Raised when synchronization cannot proceed safely."""


@dataclass(frozen=True)
class GeneratedFile:
    """A canonical file and its deterministic generated representation."""

    relative_path: str
    source: str
    source_sha256: str
    generated_sha256: str
    content: bytes

    def manifest_record(self) -> dict[str, str]:
        return {
            "source": self.source,
            "source_sha256": self.source_sha256,
            "generated_sha256": self.generated_sha256,
        }


@dataclass(frozen=True)
class SyncPlan:
    """Filesystem operations needed to make the managed mirror current."""

    writes: tuple[str, ...]
    deletes: tuple[str, ...]
    manifest_content: bytes
    manifest_changed: bool
    generated: Mapping[str, GeneratedFile]
    repository_root: Path
    target_root: Path
    previous_manifest: Mapping[str, Mapping[str, str]]
    target_snapshot: Mapping[str, str | None]
    manifest_existed: bool
    previous_manifest_content: bytes
    only_skill: str | None = None
    skipped_codex_only: bool = False

    @property
    def changed(self) -> bool:
        return bool(self.writes or self.deletes or self.manifest_changed)


def sha256_bytes(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def validate_relative_path(value: str, *, label: str = "path") -> str:
    """Validate and normalize a manifest-style relative POSIX path.

    Both POSIX and Windows path semantics are checked so a manifest produced on
    one platform cannot traverse outside the target when consumed on another.
    """

    if not isinstance(value, str) or not value or "\x00" in value:
        raise SkillSyncError(f"Invalid {label}: {value!r}")

    slash_value = value.replace("\\", "/")
    raw_parts = slash_value.split("/")
    posix_path = PurePosixPath(slash_value)
    windows_path = PureWindowsPath(value)

    if (
        posix_path.is_absolute()
        or windows_path.is_absolute()
        or bool(windows_path.drive)
        or any(part in {"", ".", ".."} for part in raw_parts)
        or any(":" in part for part in raw_parts)
    ):
        raise SkillSyncError(f"Path traversal or absolute {label} rejected: {value!r}")

    normalized = posix_path.as_posix()
    if normalized in {"", "."}:
        raise SkillSyncError(f"Invalid {label}: {value!r}")
    return normalized


def validate_skill_name(value: str) -> str:
    """Validate a single canonical skill directory name."""

    normalized = validate_relative_path(value, label="skill name")
    if len(PurePosixPath(normalized).parts) != 1:
        raise SkillSyncError(
            f"Skill name must be one directory without traversal: {value!r}"
        )
    return normalized


def is_binary_file(path: Path, content: bytes) -> bool:
    return path.suffix.lower() in KNOWN_BINARY_EXTENSIONS or b"\x00" in content


def apply_claude_overlays(text: str, *, source_label: str = "text") -> str:
    """Unwrap claude-only blocks and remove codex-only blocks."""

    output: list[str] = []
    stack: list[str] = []
    cursor = 0

    for match in _OVERLAY_PATTERN.finditer(text):
        if "codex" not in stack:
            output.append(text[cursor : match.start()])

        marker = match.group(0)
        platform, is_opening = _OVERLAY_MARKERS[marker]
        if is_opening:
            stack.append(platform)
        else:
            if not stack or stack[-1] != platform:
                raise SkillSyncError(
                    f"Mismatched overlay marker {marker!r} in {source_label}"
                )
            stack.pop()
        cursor = match.end()

    if stack:
        raise SkillSyncError(
            f"Unclosed overlay marker for {stack[-1]!r} in {source_label}"
        )
    output.append(text[cursor:])
    return "".join(output)


def transform_text(content: bytes, *, source_label: str) -> bytes:
    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SkillSyncError(
            f"Text file is not valid UTF-8: {source_label} ({exc})"
        ) from exc

    text = apply_claude_overlays(text, source_label=source_label)
    text = _DOC_ANCHOR_PATTERN.sub("CLAUDE.md", text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    return text.encode("utf-8")


def _is_openai_agent_metadata(relative_path: str) -> bool:
    parts = PurePosixPath(relative_path).parts
    return len(parts) >= 2 and parts[-2:] == ("agents", "openai.yaml")


def _is_generated_skill_readme(relative_path: str) -> bool:
    """Return whether the path is a skill-level README owned by another generator.

    ``scripts/gen_skill_readme.py`` writes ``<skill>/README.md`` into BOTH trees and
    deliberately emits different bodies per tree (only the ``.agents`` body carries the
    "Đồng bộ 2 cây" line). Mirroring it here would make the two generators overwrite each
    other: sync would stamp the ``.agents`` body onto ``.claude`` and turn
    ``gen_skill_readme.py --check`` — a gate wired into ``repo_consistency_guard.py`` and
    currently green — red on every run. Only the skill-level file is excluded (exactly two
    path parts); READMEs nested deeper, e.g. ``<skill>/projects/README.md``, are ordinary
    content and stay mirrored.
    """

    parts = PurePosixPath(relative_path).parts
    return len(parts) == 2 and parts[1] == "README.md"


def _absolute_path(path: Path) -> Path:
    return Path(os.path.abspath(os.fspath(path)))


def _normalized_path(path: Path) -> str:
    return os.path.normcase(os.path.normpath(os.fspath(path)))


def _real_path(path: Path) -> Path:
    return Path(os.path.realpath(os.fspath(path)))


def _path_is_reparse_point(path: Path) -> bool:
    """Detect POSIX symlinks and Windows junction/reparse-point entries."""

    try:
        path_stat = os.lstat(path)
    except FileNotFoundError:
        return False
    except OSError as exc:
        raise SkillSyncError(f"Cannot inspect path safely: {path} ({exc})") from exc

    if stat.S_ISLNK(path_stat.st_mode):
        return True

    reparse_attribute = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x0400)
    file_attributes = getattr(path_stat, "st_file_attributes", 0)
    if file_attributes & reparse_attribute:
        return True
    if getattr(path_stat, "st_reparse_tag", 0):
        return True

    is_junction = getattr(path, "is_junction", None)
    if is_junction is not None:
        try:
            if is_junction():
                return True
        except OSError as exc:
            raise SkillSyncError(
                f"Cannot inspect possible junction safely: {path} ({exc})"
            ) from exc

    lexical = _normalized_path(_absolute_path(path))
    resolved = _normalized_path(_real_path(path))
    return lexical != resolved


def _reject_reparse_point(path: Path, *, label: str) -> None:
    if _path_is_reparse_point(path):
        raise SkillSyncError(
            f"Symlink, junction, or reparse point {label} is not allowed: {path}"
        )


def _infer_repository_root(source_root: Path, target_root: Path) -> Path:
    source_absolute = _absolute_path(source_root)
    target_absolute = _absolute_path(target_root)
    try:
        common = os.path.commonpath(
            (os.fspath(source_absolute), os.fspath(target_absolute))
        )
    except ValueError as exc:
        raise SkillSyncError(
            "Canonical and generated roots must share one repository root"
        ) from exc
    return Path(common)


def _default_repository_root(tree_root: Path) -> Path:
    tree_root = _absolute_path(tree_root)
    if len(tree_root.parents) < 2:
        raise SkillSyncError(f"Cannot infer repository root from: {tree_root}")
    return tree_root.parent.parent


def _assert_realpath_contained(
    candidate: Path,
    containment_root: Path,
    *,
    label: str,
) -> None:
    candidate_real = _real_path(candidate)
    root_real = _real_path(containment_root)
    try:
        common = Path(
            os.path.commonpath((os.fspath(candidate_real), os.fspath(root_real)))
        )
    except ValueError as exc:
        raise SkillSyncError(
            f"Resolved {label} escapes containment root: {candidate}"
        ) from exc
    if _normalized_path(common) != _normalized_path(root_real):
        raise SkillSyncError(
            f"Resolved {label} escapes containment root: {candidate} -> "
            f"{candidate_real}"
        )


def _validate_root_chain(
    tree_root: Path,
    repository_root: Path,
    *,
    label: str,
) -> tuple[Path, Path]:
    """Reject reparse points from a tree root through the repository root."""

    tree_absolute = _absolute_path(tree_root)
    repository_absolute = _absolute_path(repository_root)
    try:
        relative_parts = tree_absolute.relative_to(repository_absolute).parts
    except ValueError as exc:
        raise SkillSyncError(
            f"{label.capitalize()} is outside repository root: {tree_absolute}"
        ) from exc

    current = repository_absolute
    chain = [current]
    for part in relative_parts:
        current = current / part
        chain.append(current)

    for index, component in enumerate(chain):
        _reject_reparse_point(component, label=f"in {label} ancestor chain")
        if (
            index < len(chain) - 1
            and os.path.lexists(component)
            and not component.is_dir()
        ):
            raise SkillSyncError(
                f"Non-directory component in {label} ancestor chain: {component}"
            )

    _assert_realpath_contained(tree_absolute, repository_absolute, label=label)
    return tree_absolute, repository_absolute


def _discover_codex_only_skills(
    source_root: Path,
    repository_root: Path,
    *,
    only_skill: str | None = None,
) -> frozenset[str]:
    """Return safely inspected top-level skills carrying ``.codex-only``."""

    source_root, repository_root = _validate_root_chain(
        source_root, repository_root, label="canonical skill root"
    )
    if not source_root.is_dir():
        raise SkillSyncError(f"Canonical skill root does not exist: {source_root}")

    if only_skill is not None:
        skill_name = validate_skill_name(only_skill)
        skill_path = source_root / skill_name
        _reject_reparse_point(skill_path, label="in canonical tree")
        _assert_realpath_contained(
            skill_path, source_root, label="canonical skill directory"
        )
        if not skill_path.exists():
            raise SkillSyncError(f"Canonical skill does not exist: {skill_name}")
        if not skill_path.is_dir():
            raise SkillSyncError(
                f"Canonical skill is not a directory: {skill_name}"
            )
        candidates = ((skill_name, skill_path),)
    else:
        candidates_list: list[tuple[str, Path]] = []
        for entry in sorted(source_root.iterdir(), key=lambda path: path.name):
            _reject_reparse_point(entry, label="in canonical tree")
            _assert_realpath_contained(entry, source_root, label="canonical entry")
            if entry.is_dir():
                candidates_list.append((entry.name, entry))
        candidates = tuple(candidates_list)

    excluded: set[str] = set()
    for skill_name, skill_path in candidates:
        marker_path = skill_path / CODEX_ONLY_MARKER
        _reject_reparse_point(marker_path, label="at codex-only marker")
        _assert_realpath_contained(
            marker_path, source_root, label="codex-only marker"
        )
        if marker_path.exists():
            if not marker_path.is_file():
                raise SkillSyncError(
                    f"Codex-only marker is not a regular file: {marker_path}"
                )
            excluded.add(skill_name)
    return frozenset(excluded)


def _path_is_in_scope(
    relative_path: str,
    *,
    only_skill: str | None,
    codex_only_skills: frozenset[str],
) -> bool:
    skill_name = PurePosixPath(relative_path).parts[0]
    if only_skill is not None:
        return skill_name == only_skill and skill_name not in codex_only_skills
    return skill_name not in codex_only_skills


def is_codex_only_skill(
    source_root: Path,
    skill_name: str,
    repository_root: Path | None = None,
) -> bool:
    """Return whether one validated canonical skill is excluded from Claude."""

    repository_root = Path(
        repository_root or _default_repository_root(Path(source_root))
    )
    normalized_skill = validate_skill_name(skill_name)
    return normalized_skill in _discover_codex_only_skills(
        Path(source_root),
        repository_root,
        only_skill=normalized_skill,
    )


def build_generated_files(
    source_root: Path,
    repository_root: Path | None = None,
    only_skill: str | None = None,
    *,
    codex_only_skills: frozenset[str] | None = None,
) -> dict[str, GeneratedFile]:
    repository_root = Path(
        repository_root or _default_repository_root(Path(source_root))
    )
    source_root, repository_root = _validate_root_chain(
        Path(source_root), repository_root, label="canonical skill root"
    )
    if not source_root.is_dir():
        raise SkillSyncError(f"Canonical skill root does not exist: {source_root}")

    normalized_only = (
        validate_skill_name(only_skill) if only_skill is not None else None
    )
    if codex_only_skills is None:
        codex_only_skills = _discover_codex_only_skills(
            source_root,
            repository_root,
            only_skill=normalized_only,
        )
    if normalized_only in codex_only_skills:
        return {}

    traversal_root = (
        source_root / normalized_only if normalized_only is not None else source_root
    )

    generated: dict[str, GeneratedFile] = {}

    for current_directory, directory_names, file_names in os.walk(
        traversal_root, topdown=True, followlinks=False
    ):
        current_path = Path(current_directory)
        _reject_reparse_point(current_path, label="in canonical tree")
        _assert_realpath_contained(
            current_path, source_root, label="canonical directory"
        )
        directory_names.sort()
        file_names.sort()
        if current_path == source_root:
            directory_names[:] = [
                name for name in directory_names if name not in codex_only_skills
            ]

        for directory_name in directory_names:
            directory_path = current_path / directory_name
            _reject_reparse_point(directory_path, label="in canonical tree")
            _assert_realpath_contained(
                directory_path, source_root, label="canonical directory"
            )
            if not directory_path.is_dir():
                raise SkillSyncError(
                    f"Unsupported canonical directory entry: {directory_path}"
                )

        for file_name in file_names:
            source_path = current_path / file_name
            _reject_reparse_point(source_path, label="in canonical tree")
            _assert_realpath_contained(
                source_path, source_root, label="canonical file"
            )
            if not source_path.is_file():
                raise SkillSyncError(f"Unsupported canonical entry: {source_path}")

            relative_path = validate_relative_path(
                source_path.relative_to(source_root).as_posix(),
                label="canonical relative path",
            )
            if (
                len(PurePosixPath(relative_path).parts) == 2
                and PurePosixPath(relative_path).name == CODEX_ONLY_MARKER
            ):
                continue
            if _is_openai_agent_metadata(relative_path):
                continue
            if _is_generated_skill_readme(relative_path):
                continue
            if relative_path == MANIFEST_NAME:
                raise SkillSyncError(
                    f"Canonical path conflicts with reserved manifest: {relative_path}"
                )

            source_content = source_path.read_bytes()
            if is_binary_file(source_path, source_content):
                generated_content = source_content
            else:
                generated_content = transform_text(
                    source_content,
                    source_label=relative_path,
                )

            source_manifest_path = validate_relative_path(
                f"skills/{relative_path}", label="manifest source path"
            )
            generated[relative_path] = GeneratedFile(
                relative_path=relative_path,
                source=source_manifest_path,
                source_sha256=sha256_bytes(source_content),
                generated_sha256=sha256_bytes(generated_content),
                content=generated_content,
            )

    return dict(sorted(generated.items()))


def manifest_bytes(generated: Mapping[str, GeneratedFile]) -> bytes:
    records = {
        relative_path: generated[relative_path].manifest_record()
        for relative_path in sorted(generated)
    }
    return manifest_record_bytes(records)


def manifest_record_bytes(records: Mapping[str, Mapping[str, str]]) -> bytes:
    payload = {
        relative_path: dict(records[relative_path])
        for relative_path in sorted(records)
    }
    return (
        json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    ).encode("utf-8")


def merge_manifest_records(
    previous_manifest: Mapping[str, Mapping[str, str]],
    generated: Mapping[str, GeneratedFile],
    *,
    in_scope: Callable[[str], bool],
) -> dict[str, dict[str, str]]:
    """Replace only in-scope records while preserving all other record data."""

    out_of_scope = {
        relative_path: dict(record)
        for relative_path, record in previous_manifest.items()
        if not in_scope(relative_path)
    }
    merged = dict(out_of_scope)
    for relative_path, generated_file in generated.items():
        if not in_scope(relative_path):
            raise SkillSyncError(
                "Generated output escaped requested manifest scope: "
                f"{relative_path}"
            )
        merged[relative_path] = generated_file.manifest_record()

    for relative_path, record in out_of_scope.items():
        if merged.get(relative_path) != record:
            raise SkillSyncError(
                "Out-of-scope manifest record changed during subset merge: "
                f"{relative_path}"
            )
    return dict(sorted(merged.items()))


def load_manifest(
    target_root: Path,
    repository_root: Path | None = None,
) -> tuple[bool, dict[str, dict[str, str]], bytes]:
    repository_root = Path(
        repository_root or _default_repository_root(Path(target_root))
    )
    target_root, repository_root = _validate_root_chain(
        Path(target_root), repository_root, label="generated skill root"
    )
    if target_root.exists() and not target_root.is_dir():
        raise SkillSyncError(f"Generated skill root is not a directory: {target_root}")
    manifest_path = _target_path(
        target_root, MANIFEST_NAME, repository_root=repository_root
    )
    if not manifest_path.exists():
        return False, {}, b""
    if not manifest_path.is_file():
        raise SkillSyncError(f"Manifest is not a regular file: {manifest_path}")

    raw_content = manifest_path.read_bytes()
    try:
        payload = json.loads(raw_content.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SkillSyncError(f"Invalid sync manifest {manifest_path}: {exc}") from exc
    if not isinstance(payload, dict):
        raise SkillSyncError(f"Sync manifest must contain a JSON object: {manifest_path}")

    records: dict[str, dict[str, str]] = {}
    required_fields = {"source", "source_sha256", "generated_sha256"}
    for raw_relative_path, raw_record in payload.items():
        relative_path = validate_relative_path(
            raw_relative_path, label="manifest target path"
        )
        if relative_path == MANIFEST_NAME:
            raise SkillSyncError("Manifest cannot claim ownership of itself")
        if not isinstance(raw_record, dict) or set(raw_record) != required_fields:
            raise SkillSyncError(
                f"Invalid manifest record for {relative_path!r}; expected fields "
                f"{sorted(required_fields)}"
            )

        source = validate_relative_path(
            raw_record["source"], label="manifest source path"
        )
        if not source.startswith("skills/"):
            raise SkillSyncError(
                f"Manifest source must be relative within .agents: {source!r}"
            )
        source_sha256 = raw_record["source_sha256"]
        generated_sha256 = raw_record["generated_sha256"]
        if not isinstance(source_sha256, str) or not _SHA256_PATTERN.fullmatch(
            source_sha256
        ):
            raise SkillSyncError(f"Invalid source SHA-256 for {relative_path!r}")
        if not isinstance(generated_sha256, str) or not _SHA256_PATTERN.fullmatch(
            generated_sha256
        ):
            raise SkillSyncError(f"Invalid generated SHA-256 for {relative_path!r}")

        records[relative_path] = {
            "source": source,
            "source_sha256": source_sha256,
            "generated_sha256": generated_sha256,
        }

    return True, dict(sorted(records.items())), raw_content


def _target_path(
    target_root: Path,
    relative_path: str,
    *,
    repository_root: Path | None = None,
) -> Path:
    normalized = validate_relative_path(relative_path, label="target path")
    repository_root = Path(
        repository_root or _default_repository_root(Path(target_root))
    )
    target_root, repository_root = _validate_root_chain(
        Path(target_root), repository_root, label="generated skill root"
    )
    current = target_root
    parts = PurePosixPath(normalized).parts
    for index, part in enumerate(parts):
        current = current / part
        _reject_reparse_point(current, label="in generated target path")
        _assert_realpath_contained(
            current, target_root, label="generated target path"
        )
        if index < len(parts) - 1 and current.exists() and not current.is_dir():
            raise SkillSyncError(
                f"Target parent component is not a directory: {current}"
            )
    return current


def _owned_file_hash(
    target_root: Path,
    relative_path: str,
    record: Mapping[str, str],
    *,
    repository_root: Path,
) -> str | None:
    target_path = _target_path(
        target_root, relative_path, repository_root=repository_root
    )
    if not target_path.exists():
        return None
    if not target_path.is_file():
        raise SkillSyncError(
            f"Managed target is not a regular file: {relative_path}"
        )
    actual_hash = sha256_bytes(target_path.read_bytes())
    if actual_hash != record["generated_sha256"]:
        raise SkillSyncError(
            "Manual edit detected in generated target; refusing to overwrite: "
            f"{relative_path}"
        )
    return actual_hash


def create_sync_plan(
    source_root: Path,
    target_root: Path,
    *,
    only_skill: str | None = None,
    adopt: bool = False,
    replace_unmanaged: bool = False,
) -> SyncPlan:
    """Create a safe write plan without changing the filesystem."""

    if replace_unmanaged and not adopt:
        raise SkillSyncError("--replace-unmanaged requires --adopt")

    repository_root = _infer_repository_root(Path(source_root), Path(target_root))
    source_root, repository_root = _validate_root_chain(
        Path(source_root), repository_root, label="canonical skill root"
    )
    target_root, repository_root = _validate_root_chain(
        Path(target_root), repository_root, label="generated skill root"
    )
    normalized_only = (
        validate_skill_name(only_skill) if only_skill is not None else None
    )
    codex_only_skills = _discover_codex_only_skills(
        source_root,
        repository_root,
        only_skill=normalized_only,
    )
    if normalized_only in codex_only_skills:
        return SyncPlan(
            writes=(),
            deletes=(),
            manifest_content=b"",
            manifest_changed=False,
            generated={},
            repository_root=repository_root,
            target_root=target_root,
            previous_manifest={},
            target_snapshot={},
            manifest_existed=False,
            previous_manifest_content=b"",
            only_skill=normalized_only,
            skipped_codex_only=True,
        )

    generated = build_generated_files(
        source_root,
        repository_root,
        normalized_only,
        codex_only_skills=codex_only_skills,
    )
    manifest_exists, old_manifest, old_manifest_content = load_manifest(
        target_root, repository_root
    )

    in_scope = lambda path: _path_is_in_scope(
        path,
        only_skill=normalized_only,
        codex_only_skills=codex_only_skills,
    )
    scoped_manifest = {
        relative_path: record
        for relative_path, record in old_manifest.items()
        if in_scope(relative_path)
    }

    # Validate only managed files in scope before deciding to update or delete them.
    owned_hashes = {
        relative_path: _owned_file_hash(
            target_root,
            relative_path,
            record,
            repository_root=repository_root,
        )
        for relative_path, record in scoped_manifest.items()
    }
    target_snapshot: dict[str, str | None] = dict(owned_hashes)

    writes: list[str] = []
    for relative_path, generated_file in generated.items():
        target_path = _target_path(
            target_root, relative_path, repository_root=repository_root
        )
        if target_path.exists() and not target_path.is_file():
            raise SkillSyncError(f"Generated target is not a file: {relative_path}")

        if relative_path in scoped_manifest:
            actual_hash = owned_hashes[relative_path]
            target_snapshot.setdefault(relative_path, actual_hash)
            if actual_hash != generated_file.generated_sha256:
                writes.append(relative_path)
            continue

        if target_path.exists():
            target_content = target_path.read_bytes()
            actual_hash = sha256_bytes(target_content)
            target_snapshot[relative_path] = actual_hash
            if not adopt:
                raise SkillSyncError(
                    "Unknown/manual target conflicts with generated output; refusing "
                    f"to overwrite: {relative_path}"
                )
            if target_content == generated_file.content:
                continue
            if not replace_unmanaged:
                raise SkillSyncError(
                    "Unknown/manual target differs from generated output; refusing "
                    f"to overwrite without --replace-unmanaged: {relative_path}"
                )
            writes.append(relative_path)
            continue

        target_snapshot[relative_path] = None
        writes.append(relative_path)

    deletes = sorted(set(scoped_manifest) - set(generated))
    expected_manifest = merge_manifest_records(
        old_manifest,
        generated,
        in_scope=in_scope,
    )
    expected_manifest_content = manifest_record_bytes(expected_manifest)
    manifest_changed = (
        not manifest_exists or old_manifest_content != expected_manifest_content
    )
    return SyncPlan(
        writes=tuple(sorted(writes)),
        deletes=tuple(deletes),
        manifest_content=expected_manifest_content,
        manifest_changed=manifest_changed,
        generated=generated,
        repository_root=repository_root,
        target_root=target_root,
        previous_manifest=old_manifest,
        target_snapshot=target_snapshot,
        manifest_existed=manifest_exists,
        previous_manifest_content=old_manifest_content,
        only_skill=normalized_only,
    )


def _current_target_state(
    target_root: Path,
    relative_path: str,
    *,
    repository_root: Path,
) -> tuple[Path, bytes | None]:
    target_path = _target_path(
        target_root, relative_path, repository_root=repository_root
    )
    if not target_path.exists():
        return target_path, None
    if not target_path.is_file():
        raise SkillSyncError(f"Generated target is not a file: {relative_path}")
    return target_path, target_path.read_bytes()


def _verify_target_precondition(
    plan: SyncPlan,
    target_root: Path,
    relative_path: str,
) -> tuple[Path, bytes | None]:
    target_path, current_content = _current_target_state(
        target_root,
        relative_path,
        repository_root=plan.repository_root,
    )
    actual_hash = (
        sha256_bytes(current_content) if current_content is not None else None
    )
    expected_hash = plan.target_snapshot[relative_path]
    if actual_hash != expected_hash:
        if expected_hash is None and relative_path not in plan.previous_manifest:
            raise SkillSyncError(
                "Unknown/manual target appeared after planning; refusing to "
                f"overwrite: {relative_path}"
            )
        raise SkillSyncError(
            "Generated target changed after planning; refusing mutation: "
            f"{relative_path}"
        )
    return target_path, current_content


def _verify_manifest_precondition(
    plan: SyncPlan,
    target_root: Path,
) -> tuple[Path, bytes | None]:
    manifest_path = _target_path(
        target_root,
        MANIFEST_NAME,
        repository_root=plan.repository_root,
    )
    current_exists = manifest_path.exists()
    if current_exists and not manifest_path.is_file():
        raise SkillSyncError(f"Manifest is not a regular file: {manifest_path}")
    current_content = manifest_path.read_bytes() if current_exists else b""
    if (
        current_exists != plan.manifest_existed
        or current_content != plan.previous_manifest_content
    ):
        raise SkillSyncError(
            "Sync manifest changed after planning; refusing to overwrite"
        )
    return manifest_path, current_content if current_exists else None


def _validate_apply_preconditions(
    plan: SyncPlan,
    target_root: Path,
) -> dict[str, bytes | None]:
    """Validate the whole transaction and capture affected bytes before mutation."""

    current_content: dict[str, bytes | None] = {}
    for relative_path in sorted(plan.target_snapshot):
        _, content = _verify_target_precondition(plan, target_root, relative_path)
        if relative_path in plan.previous_manifest:
            if content is None:
                raise SkillSyncError(
                    "Managed target is missing before apply and no longer matches "
                    f"its manifest: {relative_path}"
                )
            manifest_hash = plan.previous_manifest[relative_path]["generated_sha256"]
            if sha256_bytes(content) != manifest_hash:
                raise SkillSyncError(
                    "Managed target no longer matches manifest before apply: "
                    f"{relative_path}"
                )
        current_content[relative_path] = content

    _, manifest_content = _verify_manifest_precondition(plan, target_root)
    affected_paths = set(plan.writes) | set(plan.deletes)
    originals = {
        relative_path: current_content[relative_path]
        for relative_path in sorted(affected_paths)
    }
    originals[MANIFEST_NAME] = manifest_content
    return originals


def _ensure_directory(
    directory: Path,
    *,
    repository_root: Path,
    created_directories: list[Path],
) -> None:
    """Create a directory chain while recording entries for possible rollback."""

    directory = _absolute_path(directory)
    repository_root = _absolute_path(repository_root)
    _assert_realpath_contained(
        directory, repository_root, label="directory creation"
    )

    missing: list[Path] = []
    current = directory
    while not current.exists():
        _reject_reparse_point(current, label="before directory creation")
        missing.append(current)
        if current == repository_root or current.parent == current:
            break
        current = current.parent
    if current.exists() and not current.is_dir():
        raise SkillSyncError(f"Directory parent is not a directory: {current}")

    for path in reversed(missing):
        path.mkdir()
        created_directories.append(path)
        _reject_reparse_point(path, label="after directory creation")
        _assert_realpath_contained(
            path, repository_root, label="created directory"
        )


def _atomic_replace_bytes(
    target_path: Path,
    content: bytes,
    *,
    target_root: Path,
    before_replace: Callable[[], object] | None = None,
) -> None:
    """Replace a directory entry from a fresh same-directory temporary inode."""

    _assert_realpath_contained(
        target_path, target_root, label="atomic replacement target"
    )
    descriptor, temporary_name = tempfile.mkstemp(
        prefix=f".{target_path.name}.sync-",
        suffix=".tmp",
        dir=target_path.parent,
    )
    temporary_path = Path(temporary_name)
    descriptor_open = True
    try:
        with os.fdopen(descriptor, "wb") as output:
            descriptor_open = False
            output.write(content)
            output.flush()
        _reject_reparse_point(temporary_path, label="temporary output")
        _assert_realpath_contained(
            temporary_path, target_root, label="temporary output"
        )
        if before_replace is not None:
            before_replace()
        os.replace(temporary_path, target_path)
    finally:
        if descriptor_open:
            os.close(descriptor)
        if os.path.lexists(temporary_path):
            temporary_path.unlink()


def _rollback_apply(
    plan: SyncPlan,
    target_root: Path,
    originals: Mapping[str, bytes | None],
    mutation_order: Sequence[str],
    created_directories: Sequence[Path],
) -> None:
    for relative_path in reversed(mutation_order):
        target_path = _target_path(
            target_root,
            relative_path,
            repository_root=plan.repository_root,
        )
        original_content = originals[relative_path]
        if original_content is None:
            if target_path.exists():
                target_path.unlink()
        else:
            _ensure_directory(
                target_path.parent,
                repository_root=plan.repository_root,
                created_directories=[],
            )
            _atomic_replace_bytes(
                target_path,
                original_content,
                target_root=target_root,
            )

    for directory in reversed(created_directories):
        try:
            directory.rmdir()
        except OSError:
            pass


def execute_sync_plan(plan: SyncPlan, target_root: Path) -> None:
    target_root = _absolute_path(Path(target_root))
    if _normalized_path(target_root) != _normalized_path(plan.target_root):
        raise SkillSyncError(
            "Sync plan cannot be executed against a different generated root"
        )
    _validate_root_chain(
        target_root, plan.repository_root, label="generated skill root"
    )
    if plan.skipped_codex_only:
        return
    originals = _validate_apply_preconditions(plan, target_root)
    created_directories: list[Path] = []
    mutation_order: list[str] = []

    try:
        _ensure_directory(
            target_root,
            repository_root=plan.repository_root,
            created_directories=created_directories,
        )
        _validate_root_chain(
            target_root, plan.repository_root, label="generated skill root"
        )

        for relative_path in plan.writes:
            target_path, _ = _verify_target_precondition(
                plan, target_root, relative_path
            )
            _ensure_directory(
                target_path.parent,
                repository_root=plan.repository_root,
                created_directories=created_directories,
            )
            _atomic_replace_bytes(
                target_path,
                plan.generated[relative_path].content,
                target_root=target_root,
                before_replace=lambda relative_path=relative_path: (
                    _verify_target_precondition(plan, target_root, relative_path)
                ),
            )
            mutation_order.append(relative_path)

        for relative_path in plan.deletes:
            target_path, current_content = _verify_target_precondition(
                plan, target_root, relative_path
            )
            if current_content is not None:
                target_path.unlink()
                mutation_order.append(relative_path)

        if plan.manifest_changed:
            manifest_path, _ = _verify_manifest_precondition(plan, target_root)
            _atomic_replace_bytes(
                manifest_path,
                plan.manifest_content,
                target_root=target_root,
                before_replace=lambda: _verify_manifest_precondition(
                    plan, target_root
                ),
            )
            mutation_order.append(MANIFEST_NAME)
    except Exception as apply_error:
        try:
            _rollback_apply(
                plan,
                target_root,
                originals,
                mutation_order,
                created_directories,
            )
        except Exception as rollback_error:
            raise SkillSyncError(
                "Atomic skill sync failed and rollback also failed: "
                f"{rollback_error}"
            ) from rollback_error
        if isinstance(apply_error, SkillSyncError):
            raise
        raise SkillSyncError(
            f"Atomic skill sync failed; target tree was rolled back: {apply_error}"
        ) from apply_error


def write_sync(
    source_root: Path,
    target_root: Path,
    *,
    only_skill: str | None = None,
    adopt: bool = False,
    replace_unmanaged: bool = False,
) -> SyncPlan:
    plan = create_sync_plan(
        source_root,
        target_root,
        only_skill=only_skill,
        adopt=adopt,
        replace_unmanaged=replace_unmanaged,
    )
    execute_sync_plan(plan, target_root)
    return plan


def check_drift(
    source_root: Path,
    target_root: Path,
    *,
    only_skill: str | None = None,
) -> list[str]:
    """Return deterministic drift diagnostics; an empty list means clean."""

    repository_root = _infer_repository_root(Path(source_root), Path(target_root))
    normalized_only = (
        validate_skill_name(only_skill) if only_skill is not None else None
    )
    codex_only_skills = _discover_codex_only_skills(
        Path(source_root),
        repository_root,
        only_skill=normalized_only,
    )
    if normalized_only in codex_only_skills:
        return []

    generated = build_generated_files(
        source_root,
        repository_root,
        normalized_only,
        codex_only_skills=codex_only_skills,
    )
    manifest_exists, current_manifest, _ = load_manifest(
        target_root, repository_root
    )
    if not manifest_exists:
        return [f"missing manifest: {Path(target_root) / MANIFEST_NAME}"]

    diagnostics: list[str] = []
    expected_paths = set(generated)
    manifest_paths = {
        relative_path
        for relative_path in current_manifest
        if _path_is_in_scope(
            relative_path,
            only_skill=normalized_only,
            codex_only_skills=codex_only_skills,
        )
    }

    for relative_path in sorted(expected_paths - manifest_paths):
        diagnostics.append(f"canonical file not tracked by manifest: {relative_path}")
    for relative_path in sorted(manifest_paths - expected_paths):
        diagnostics.append(f"manifest source missing from canonical: {relative_path}")

    for relative_path in sorted(expected_paths & manifest_paths):
        expected = generated[relative_path]
        record = current_manifest[relative_path]
        if record["source"] != expected.source:
            diagnostics.append(
                f"manifest source mapping differs for {relative_path}: "
                f"{record['source']} != {expected.source}"
            )
        if record["source_sha256"] != expected.source_sha256:
            diagnostics.append(f"canonical changed: {relative_path}")
        if record["generated_sha256"] != expected.generated_sha256:
            diagnostics.append(f"generated output is stale: {relative_path}")

    for relative_path in sorted(manifest_paths):
        target_path = _target_path(
            target_root, relative_path, repository_root=repository_root
        )
        if not target_path.exists():
            diagnostics.append(f"generated target missing: {relative_path}")
            continue
        if not target_path.is_file():
            diagnostics.append(f"generated target is not a file: {relative_path}")
            continue
        actual_hash = sha256_bytes(target_path.read_bytes())
        if actual_hash != current_manifest[relative_path]["generated_sha256"]:
            diagnostics.append(f"manual edit detected in generated target: {relative_path}")

    return sorted(set(diagnostics))


def _print_plan(plan: SyncPlan) -> None:
    if plan.skipped_codex_only:
        print(
            f"Skill {plan.only_skill!r} is codex-only; skipping Claude generation."
        )
        return
    for relative_path in plan.writes:
        print(f"WRITE {relative_path}")
    for relative_path in plan.deletes:
        print(f"DELETE {relative_path}")
    if plan.manifest_changed:
        print(f"WRITE {MANIFEST_NAME}")
    if not plan.changed:
        print("No changes.")


def repository_roots(script_path: Path | None = None) -> tuple[Path, Path]:
    anchor = Path(script_path or __file__).resolve()
    repository_root = anchor.parent.parent
    return repository_root / SOURCE_ROOT, repository_root / TARGET_ROOT


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate and verify the .agents/skills -> .claude/skills mirror."
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--write",
        action="store_true",
        help="write the deterministic generated mirror and manifest",
    )
    mode.add_argument(
        "--dry-run",
        action="store_true",
        help="print planned changes without writing files",
    )
    mode.add_argument(
        "--check",
        action="store_true",
        help="check manifest, canonical, and generated hashes without writing",
    )
    parser.add_argument(
        "--only",
        metavar="SKILL",
        help="restrict generation or checking to one top-level skill",
    )
    parser.add_argument(
        "--adopt",
        action="store_true",
        help="with --write, adopt byte-identical unmanaged targets",
    )
    parser.add_argument(
        "--replace-unmanaged",
        action="store_true",
        help="with --write --adopt, atomically replace differing unmanaged targets",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.adopt and not args.write:
        parser.error("--adopt requires --write")
    if args.replace_unmanaged and not (args.write and args.adopt):
        parser.error("--replace-unmanaged requires --write --adopt")
    if not (args.write or args.dry_run or args.check):
        parser.print_usage()
        return 0

    source_root, target_root = repository_roots()
    try:
        if args.check:
            diagnostics = check_drift(
                source_root,
                target_root,
                only_skill=args.only,
            )
            if diagnostics:
                for diagnostic in diagnostics:
                    print(f"ERROR {diagnostic}", file=sys.stderr)
                return 1
            selected_is_codex_only = args.only is not None and is_codex_only_skill(
                source_root,
                args.only,
                _infer_repository_root(source_root, target_root),
            )
            if selected_is_codex_only:
                print(
                    f"Skill {args.only!r} is codex-only; skipping Claude generation."
                )
            else:
                print("Skill mirror is in sync.")
            return 0

        plan = create_sync_plan(
            source_root,
            target_root,
            only_skill=args.only,
            adopt=args.adopt,
            replace_unmanaged=args.replace_unmanaged,
        )
        _print_plan(plan)
        if args.write:
            execute_sync_plan(plan, target_root)
        return 0
    except SkillSyncError as exc:
        print(f"ERROR {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
