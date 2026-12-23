#!/usr/bin/env python3
"""Stdlib-only tests for the deterministic skill synchronization tooling."""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import check_skill_drift
import sync_skills


class SkillSyncTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary_directory.cleanup)
        self.root = Path(self.temporary_directory.name)
        self.source_root = self.root / ".agents" / "skills"
        self.target_root = self.root / ".claude" / "skills"
        self.source_root.mkdir(parents=True)

    def write_source(self, relative_path: str, content: bytes) -> Path:
        path = self.source_root / Path(relative_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        return path

    def read_manifest(self) -> dict[str, dict[str, str]]:
        return json.loads(
            (self.target_root / sync_skills.MANIFEST_NAME).read_text(
                encoding="utf-8"
            )
        )

    def serialized_manifest_entries(self, prefix: str) -> tuple[bytes, ...]:
        raw_manifest = (
            self.target_root / sync_skills.MANIFEST_NAME
        ).read_bytes()
        lines = raw_manifest.splitlines(keepends=True)
        entries: list[bytes] = []
        for relative_path in sorted(self.read_manifest()):
            if not relative_path.startswith(prefix):
                continue
            opening = (
                "  "
                + json.dumps(relative_path, ensure_ascii=False)
                + ": {"
            ).encode("utf-8")
            start = next(
                index
                for index, line in enumerate(lines)
                if line.rstrip(b"\n") == opening
            )
            end = start + 1
            while lines[end] not in (b"  },\n", b"  }\n"):
                end += 1
            entries.append(b"".join(lines[start : end + 1]))
        return tuple(entries)

    def snapshot_files(self) -> dict[str, bytes]:
        return {
            path.relative_to(self.root).as_posix(): path.read_bytes()
            for path in sorted(self.root.rglob("*"))
            if path.is_file() and not path.is_symlink()
        }

    def snapshot_tree(self) -> dict[str, tuple[str, bytes | None]]:
        snapshot: dict[str, tuple[str, bytes | None]] = {}
        for path in sorted(self.root.rglob("*")):
            relative_path = path.relative_to(self.root).as_posix()
            if path.is_symlink():
                snapshot[relative_path] = ("symlink", None)
            elif path.is_dir():
                snapshot[relative_path] = ("directory", None)
            elif path.is_file():
                snapshot[relative_path] = ("file", path.read_bytes())
        return snapshot

    def run_check_cli(self) -> int:
        with mock.patch.object(
            sync_skills,
            "repository_roots",
            return_value=(self.source_root, self.target_root),
        ), contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(
            io.StringIO()
        ):
            return sync_skills.main(["--check"])

    def make_link_or_skip(
        self,
        link_path: Path,
        target_path: Path,
        *,
        directory: bool,
    ) -> None:
        try:
            link_path.symlink_to(target_path, target_is_directory=directory)
        except (NotImplementedError, OSError) as exc:
            if os.name == "nt" and directory:
                self.make_windows_junction_or_skip(link_path, target_path)
                return
            self.skipTest(f"Symlink creation unavailable: {exc}")

    def make_windows_junction_or_skip(
        self,
        link_path: Path,
        target_path: Path,
    ) -> None:
        if os.name != "nt":
            self.skipTest("Windows junction test")
        result = subprocess.run(
            ["cmd.exe", "/d", "/c", "mklink", "/J", str(link_path), str(target_path)],
            check=False,
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            self.skipTest(f"Junction creation unavailable: {result.stderr.strip()}")

        def remove_junction() -> None:
            if os.path.lexists(link_path):
                os.rmdir(link_path)

        self.addCleanup(remove_junction)

    def test_full_mirror_generates_all_nested_files(self) -> None:
        self.write_source("alpha/SKILL.md", b"---\nname: alpha\n---\nBody\n")
        self.write_source("alpha/references/guide.md", b"Guide\n")
        self.write_source("beta/scripts/tool.py", b"print('ok')\n")

        sync_skills.write_sync(self.source_root, self.target_root)

        self.assertEqual(
            {
                "alpha/SKILL.md",
                "alpha/references/guide.md",
                "beta/scripts/tool.py",
            },
            set(self.read_manifest()),
        )
        self.assertEqual(
            b"Guide\n",
            (self.target_root / "alpha/references/guide.md").read_bytes(),
        )

    def test_doc_anchor_replace_obeys_filename_token_boundaries(self) -> None:
        self.write_source(
            "alpha/SKILL.md",
            (
                "standalone AGENTS.md\n"
                "path .claude/AGENTS.md\n"
                "sentence: see AGENTS.md.\n"
                "unchanged MYAGENTS.md AGENTS.md.bak agents.md\n"
            ).encode("utf-8"),
        )

        sync_skills.write_sync(self.source_root, self.target_root)

        self.assertEqual(
            (
                "standalone CLAUDE.md\n"
                "path .claude/CLAUDE.md\n"
                "sentence: see CLAUDE.md.\n"
                "unchanged MYAGENTS.md AGENTS.md.bak agents.md\n"
            ),
            (self.target_root / "alpha/SKILL.md").read_text(encoding="utf-8"),
        )

    def test_platform_overlays_are_unwrapped_or_stripped(self) -> None:
        source = (
            "shared\n"
            "<!-- claude:only -->Claude detail<!-- /claude:only -->\n"
            "<!-- codex:only -->Codex detail<!-- /codex:only -->\n"
            "shared end\n"
        ).encode("utf-8")
        self.write_source("alpha/SKILL.md", source)

        sync_skills.write_sync(self.source_root, self.target_root)

        output = (self.target_root / "alpha/SKILL.md").read_text(encoding="utf-8")
        self.assertEqual("shared\nClaude detail\n\nshared end\n", output)
        self.assertNotIn("claude:only", output)
        self.assertNotIn("Codex detail", output)

    def test_nested_platform_overlays_are_valid(self) -> None:
        source = (
            "A<!-- claude:only -->B<!-- codex:only -->hidden"
            "<!-- /codex:only -->C<!-- /claude:only -->D"
        )
        self.assertEqual("ABCD", sync_skills.apply_claude_overlays(source))

    def test_mismatched_overlay_closing_is_rejected(self) -> None:
        source = "<!-- claude:only -->x<!-- /codex:only -->"
        with self.assertRaisesRegex(sync_skills.SkillSyncError, "Mismatched"):
            sync_skills.apply_claude_overlays(source)

    def test_unexpected_overlay_closing_is_rejected(self) -> None:
        with self.assertRaisesRegex(sync_skills.SkillSyncError, "Mismatched"):
            sync_skills.apply_claude_overlays("<!-- /claude:only -->")

    def test_unclosed_overlay_is_rejected(self) -> None:
        with self.assertRaisesRegex(sync_skills.SkillSyncError, "Unclosed"):
            sync_skills.apply_claude_overlays("<!-- codex:only -->hidden")

    def test_binary_is_copied_byte_for_byte(self) -> None:
        binary = b"\x89PNG\r\n\x1a\n\x00AGENTS.md\r\n<!-- codex:only -->"
        self.write_source("alpha/assets/image.png", binary)

        sync_skills.write_sync(self.source_root, self.target_root)

        self.assertEqual(
            binary, (self.target_root / "alpha/assets/image.png").read_bytes()
        )

    def test_nul_detected_binary_is_copied_without_known_extension(self) -> None:
        binary = b"prefix\x00AGENTS.md\r\nsuffix"
        self.write_source("alpha/assets/blob.data", binary)

        sync_skills.write_sync(self.source_root, self.target_root)

        self.assertEqual(
            binary, (self.target_root / "alpha/assets/blob.data").read_bytes()
        )

    def test_text_line_endings_are_normalized_to_lf(self) -> None:
        self.write_source("alpha/SKILL.md", b"one\r\ntwo\rthree\n")

        sync_skills.write_sync(self.source_root, self.target_root)

        self.assertEqual(
            b"one\ntwo\nthree\n",
            (self.target_root / "alpha/SKILL.md").read_bytes(),
        )

    def test_utf8_unicode_round_trip(self) -> None:
        source = "Tiếng Việt 日本語 — xem AGENTS.md\r\n".encode("utf-8")
        self.write_source("alpha/SKILL.md", source)

        sync_skills.write_sync(self.source_root, self.target_root)

        self.assertEqual(
            "Tiếng Việt 日本語 — xem CLAUDE.md\n",
            (self.target_root / "alpha/SKILL.md").read_text(encoding="utf-8"),
        )

    def test_invalid_utf8_text_is_rejected(self) -> None:
        self.write_source("alpha/SKILL.md", b"invalid: \xff\xfe")

        with self.assertRaisesRegex(sync_skills.SkillSyncError, "valid UTF-8"):
            sync_skills.create_sync_plan(self.source_root, self.target_root)

    def test_manifest_hashes_and_source_paths_are_correct(self) -> None:
        source = b"See AGENTS.md\r\n"
        generated = b"See CLAUDE.md\n"
        self.write_source("alpha/SKILL.md", source)

        sync_skills.write_sync(self.source_root, self.target_root)

        record = self.read_manifest()["alpha/SKILL.md"]
        self.assertEqual("skills/alpha/SKILL.md", record["source"])
        self.assertEqual(hashlib.sha256(source).hexdigest(), record["source_sha256"])
        self.assertEqual(
            hashlib.sha256(generated).hexdigest(), record["generated_sha256"]
        )
        manifest_raw = (self.target_root / sync_skills.MANIFEST_NAME).read_bytes()
        self.assertEqual(b"\n", manifest_raw[-1:])
        self.assertNotIn(b"\r", manifest_raw)

    def test_check_fails_loud_on_manual_generated_edit(self) -> None:
        self.write_source("alpha/SKILL.md", b"Body\n")
        sync_skills.write_sync(self.source_root, self.target_root)
        (self.target_root / "alpha/SKILL.md").write_text(
            "manual edit\n", encoding="utf-8"
        )

        diagnostics = sync_skills.check_drift(self.source_root, self.target_root)

        self.assertTrue(any("manual edit detected" in item for item in diagnostics))
        before_check = self.snapshot_files()
        self.assertNotEqual(0, self.run_check_cli())
        self.assertEqual(before_check, self.snapshot_files())
        with self.assertRaisesRegex(sync_skills.SkillSyncError, "Manual edit"):
            sync_skills.write_sync(self.source_root, self.target_root)

    def test_check_flags_canonical_change(self) -> None:
        source_path = self.write_source("alpha/SKILL.md", b"Before\n")
        sync_skills.write_sync(self.source_root, self.target_root)
        source_path.write_bytes(b"After\n")

        diagnostics = sync_skills.check_drift(self.source_root, self.target_root)

        self.assertIn("canonical changed: alpha/SKILL.md", diagnostics)

    def test_check_cli_missing_target_is_read_only_and_nonzero(self) -> None:
        self.write_source("alpha/SKILL.md", b"Body\n")
        sync_skills.write_sync(self.source_root, self.target_root)
        (self.target_root / "alpha/SKILL.md").unlink()
        before_check = self.snapshot_files()

        exit_code = self.run_check_cli()

        self.assertNotEqual(0, exit_code)
        self.assertEqual(before_check, self.snapshot_files())

    def test_clean_check_cli_is_read_only_and_returns_zero(self) -> None:
        self.write_source("alpha/SKILL.md", b"Body\n")
        sync_skills.write_sync(self.source_root, self.target_root)
        before_check = self.snapshot_tree()

        exit_code = self.run_check_cli()

        self.assertEqual(0, exit_code)
        self.assertEqual(before_check, self.snapshot_tree())

    def test_unknown_manual_target_is_preserved(self) -> None:
        self.write_source("alpha/SKILL.md", b"Body\n")
        unknown = self.target_root / "manual" / "notes.md"
        unknown.parent.mkdir(parents=True)
        unknown.write_bytes(b"manual\r\n")

        sync_skills.write_sync(self.source_root, self.target_root)

        self.assertEqual(b"manual\r\n", unknown.read_bytes())
        self.assertNotIn("manual/notes.md", self.read_manifest())

    def test_unknown_collision_is_never_overwritten(self) -> None:
        self.write_source("alpha/SKILL.md", b"Canonical\n")
        target = self.target_root / "alpha" / "SKILL.md"
        target.parent.mkdir(parents=True)
        target.write_bytes(b"Manual\n")

        with self.assertRaisesRegex(sync_skills.SkillSyncError, "Unknown/manual"):
            sync_skills.write_sync(self.source_root, self.target_root)
        self.assertEqual(b"Manual\n", target.read_bytes())

    def test_unknown_parent_file_blocks_write_without_modification(self) -> None:
        self.write_source("alpha/SKILL.md", b"Canonical\n")
        self.target_root.mkdir(parents=True)
        manual_parent = self.target_root / "alpha"
        manual_parent.write_bytes(b"Manual parent\n")

        with self.assertRaisesRegex(sync_skills.SkillSyncError, "parent component"):
            sync_skills.write_sync(self.source_root, self.target_root)
        self.assertEqual(b"Manual parent\n", manual_parent.read_bytes())

    def test_path_traversal_and_absolute_paths_are_rejected(self) -> None:
        invalid_paths = (
            "../escape.md",
            "skill/../../escape.md",
            "/absolute.md",
            r"..\escape.md",
            r"C:\absolute.md",
        )
        for invalid_path in invalid_paths:
            with self.subTest(path=invalid_path):
                with self.assertRaises(sync_skills.SkillSyncError):
                    sync_skills.validate_relative_path(invalid_path)

    def test_source_root_symlink_or_reparse_is_rejected(self) -> None:
        self.source_root.rmdir()
        actual_source = self.root / "actual-source"
        actual_source.mkdir()
        self.make_link_or_skip(self.source_root, actual_source, directory=True)

        with self.assertRaisesRegex(sync_skills.SkillSyncError, "reparse point"):
            sync_skills.create_sync_plan(self.source_root, self.target_root)

    def test_source_entry_symlink_is_rejected(self) -> None:
        actual_file = self.root / "actual-skill.md"
        actual_file.write_bytes(b"Body\n")
        link_path = self.source_root / "alpha" / "SKILL.md"
        link_path.parent.mkdir(parents=True)
        self.make_link_or_skip(link_path, actual_file, directory=False)

        with self.assertRaisesRegex(sync_skills.SkillSyncError, "reparse point"):
            sync_skills.create_sync_plan(self.source_root, self.target_root)

    def test_target_root_symlink_or_reparse_is_rejected(self) -> None:
        self.write_source("alpha/SKILL.md", b"Body\n")
        actual_target = self.root / "actual-target"
        actual_target.mkdir()
        self.target_root.parent.mkdir(parents=True)
        self.make_link_or_skip(self.target_root, actual_target, directory=True)

        with self.assertRaisesRegex(sync_skills.SkillSyncError, "reparse point"):
            sync_skills.create_sync_plan(self.source_root, self.target_root)

    def test_target_ancestor_symlink_or_reparse_is_rejected(self) -> None:
        self.write_source("alpha/SKILL.md", b"Body\n")
        actual_claude = self.root / "actual-claude"
        actual_claude.mkdir()
        self.make_link_or_skip(
            self.target_root.parent, actual_claude, directory=True
        )

        with self.assertRaisesRegex(sync_skills.SkillSyncError, "reparse point"):
            sync_skills.create_sync_plan(self.source_root, self.target_root)

    def test_target_component_symlink_or_reparse_is_rejected(self) -> None:
        self.write_source("alpha/SKILL.md", b"Body\n")
        actual_component = self.root / "actual-component"
        actual_component.mkdir()
        component = self.target_root / "alpha"
        component.parent.mkdir(parents=True)
        self.make_link_or_skip(component, actual_component, directory=True)

        with self.assertRaisesRegex(sync_skills.SkillSyncError, "reparse point"):
            sync_skills.create_sync_plan(self.source_root, self.target_root)

    def test_manifest_symlink_is_rejected(self) -> None:
        self.write_source("alpha/SKILL.md", b"Body\n")
        actual_manifest = self.root / "actual-manifest.json"
        actual_manifest.write_text("{}\n", encoding="utf-8")
        manifest_link = self.target_root / sync_skills.MANIFEST_NAME
        manifest_link.parent.mkdir(parents=True)
        self.make_link_or_skip(manifest_link, actual_manifest, directory=False)

        with self.assertRaisesRegex(sync_skills.SkillSyncError, "reparse point"):
            sync_skills.create_sync_plan(self.source_root, self.target_root)

    @unittest.skipUnless(os.name == "nt", "Windows junction test")
    def test_windows_junction_source_entry_is_rejected(self) -> None:
        actual_directory = self.root / "actual-junction-target"
        actual_directory.mkdir()
        junction = self.source_root / "alpha" / "references"
        junction.parent.mkdir(parents=True)
        self.make_windows_junction_or_skip(junction, actual_directory)

        with self.assertRaisesRegex(sync_skills.SkillSyncError, "reparse point"):
            sync_skills.create_sync_plan(self.source_root, self.target_root)

    def test_deterministic_and_idempotent_write(self) -> None:
        self.write_source("zeta/SKILL.md", b"Zeta\r\n")
        self.write_source("alpha/SKILL.md", b"Alpha\r\n")

        first_plan = sync_skills.write_sync(self.source_root, self.target_root)
        first_manifest = (self.target_root / sync_skills.MANIFEST_NAME).read_bytes()
        second_plan = sync_skills.write_sync(self.source_root, self.target_root)
        second_manifest = (self.target_root / sync_skills.MANIFEST_NAME).read_bytes()

        self.assertTrue(first_plan.changed)
        self.assertFalse(second_plan.changed)
        self.assertEqual(first_manifest, second_manifest)
        self.assertLess(
            first_manifest.index(b'"alpha/SKILL.md"'),
            first_manifest.index(b'"zeta/SKILL.md"'),
        )

    def test_only_isolates_targets_and_out_of_scope_manifest_entries(self) -> None:
        alpha_source = self.write_source("alpha/SKILL.md", b"Alpha before\n")
        beta_source = self.write_source("beta/SKILL.md", b"Beta before\n")
        sync_skills.write_sync(self.source_root, self.target_root)
        beta_record_before = self.read_manifest()["beta/SKILL.md"].copy()

        alpha_source.write_bytes(b"Alpha after\n")
        beta_source.unlink()
        beta_target = self.target_root / "beta/SKILL.md"
        beta_target.write_bytes(b"Manual beta outside scope\n")

        plan = sync_skills.write_sync(
            self.source_root,
            self.target_root,
            only_skill="alpha",
        )

        self.assertEqual(("alpha/SKILL.md",), plan.writes)
        self.assertEqual((), plan.deletes)
        self.assertEqual(
            b"Alpha after\n",
            (self.target_root / "alpha/SKILL.md").read_bytes(),
        )
        self.assertEqual(b"Manual beta outside scope\n", beta_target.read_bytes())
        self.assertEqual(
            beta_record_before,
            self.read_manifest()["beta/SKILL.md"],
        )

    def test_only_preserves_exact_out_of_scope_manifest_record_data(self) -> None:
        self.write_source("alpha/SKILL.md", b"Alpha before\n")
        self.write_source("beta/SKILL.md", b"Beta\n")
        sync_skills.write_sync(self.source_root, self.target_root)
        beta_before = self.read_manifest()["beta/SKILL.md"]
        (self.source_root / "alpha/SKILL.md").write_bytes(b"Alpha after\n")

        sync_skills.write_sync(
            self.source_root,
            self.target_root,
            only_skill="alpha",
        )

        beta_after = self.read_manifest()["beta/SKILL.md"]
        for field in ("source", "source_sha256", "generated_sha256"):
            self.assertEqual(beta_before[field], beta_after[field])

    def test_only_adopt_preserves_canonical_out_of_scope_entry_bytes(self) -> None:
        self.write_source("beta/SKILL.md", b"Beta\n")
        self.write_source("beta/references/guide.md", b"Guide\n")
        sync_skills.write_sync(self.source_root, self.target_root)
        beta_bytes_before = self.serialized_manifest_entries("beta/")

        self.write_source("alpha/SKILL.md", b"See AGENTS.md\r\n")
        alpha_target = self.target_root / "alpha/SKILL.md"
        alpha_target.parent.mkdir(parents=True)
        alpha_target.write_bytes(b"See CLAUDE.md\n")

        first_plan = sync_skills.write_sync(
            self.source_root,
            self.target_root,
            only_skill="alpha",
            adopt=True,
        )
        manifest_after_first = (
            self.target_root / sync_skills.MANIFEST_NAME
        ).read_bytes()

        self.assertEqual((), first_plan.writes)
        self.assertEqual(
            beta_bytes_before,
            self.serialized_manifest_entries("beta/"),
        )
        self.assertEqual(
            sync_skills.manifest_record_bytes(self.read_manifest()),
            manifest_after_first,
        )

        second_plan = sync_skills.write_sync(
            self.source_root,
            self.target_root,
            only_skill="alpha",
            adopt=True,
        )

        self.assertFalse(second_plan.changed)
        self.assertEqual(
            manifest_after_first,
            (self.target_root / sync_skills.MANIFEST_NAME).read_bytes(),
        )

    def test_only_check_ignores_drift_outside_selected_skill(self) -> None:
        self.write_source("alpha/SKILL.md", b"Alpha\n")
        beta_source = self.write_source("beta/SKILL.md", b"Beta before\n")
        sync_skills.write_sync(self.source_root, self.target_root)
        beta_source.write_bytes(b"Beta after\n")
        (self.target_root / "beta/SKILL.md").write_bytes(b"Manual beta\n")

        diagnostics = sync_skills.check_drift(
            self.source_root,
            self.target_root,
            only_skill="alpha",
        )

        self.assertEqual([], diagnostics)
        self.assertNotEqual(
            [], sync_skills.check_drift(self.source_root, self.target_root)
        )

    def test_only_write_is_deterministic_and_idempotent(self) -> None:
        self.write_source("zeta/SKILL.md", b"Zeta\r\n")
        self.write_source("alpha/z-last.md", b"Last\r\n")
        self.write_source("alpha/a-first.md", b"First\r\n")

        first_plan = sync_skills.write_sync(
            self.source_root,
            self.target_root,
            only_skill="alpha",
        )
        first_snapshot = self.snapshot_tree()
        second_plan = sync_skills.write_sync(
            self.source_root,
            self.target_root,
            only_skill="alpha",
        )

        self.assertTrue(first_plan.changed)
        self.assertFalse(second_plan.changed)
        self.assertEqual(first_snapshot, self.snapshot_tree())
        self.assertEqual(
            ["alpha/a-first.md", "alpha/z-last.md"],
            list(self.read_manifest()),
        )
        self.assertFalse((self.target_root / "zeta").exists())

    def test_only_skill_rejects_path_traversal(self) -> None:
        self.write_source("alpha/SKILL.md", b"Alpha\n")
        for invalid_skill in ("../alpha", "alpha/beta", r"alpha\beta", "C:alpha"):
            with self.subTest(skill=invalid_skill):
                with self.assertRaises(sync_skills.SkillSyncError):
                    sync_skills.create_sync_plan(
                        self.source_root,
                        self.target_root,
                        only_skill=invalid_skill,
                    )

    def test_adopt_records_identical_target_without_rewriting_it(self) -> None:
        self.write_source("alpha/SKILL.md", b"See AGENTS.md\r\n")
        target = self.target_root / "alpha/SKILL.md"
        target.parent.mkdir(parents=True)
        target.write_bytes(b"See CLAUDE.md\n")
        real_replace = sync_skills.os.replace
        replace_destinations: list[Path] = []

        def record_replace(source: object, destination: object) -> None:
            replace_destinations.append(Path(destination))
            real_replace(source, destination)

        with mock.patch.object(
            sync_skills.os,
            "replace",
            side_effect=record_replace,
        ):
            plan = sync_skills.write_sync(
                self.source_root,
                self.target_root,
                only_skill="alpha",
                adopt=True,
            )

        self.assertEqual((), plan.writes)
        self.assertNotIn(target, replace_destinations)
        self.assertIn(
            self.target_root / sync_skills.MANIFEST_NAME,
            replace_destinations,
        )
        self.assertIn("alpha/SKILL.md", self.read_manifest())

    def test_adopt_refuses_differing_unknown_target(self) -> None:
        self.write_source("alpha/SKILL.md", b"Canonical\n")
        target = self.target_root / "alpha/SKILL.md"
        target.parent.mkdir(parents=True)
        target.write_bytes(b"Manual\n")
        before = self.snapshot_tree()

        with self.assertRaisesRegex(
            sync_skills.SkillSyncError, "--replace-unmanaged"
        ):
            sync_skills.write_sync(
                self.source_root,
                self.target_root,
                only_skill="alpha",
                adopt=True,
            )

        self.assertEqual(before, self.snapshot_tree())

    def test_replace_unmanaged_uses_atomic_replace(self) -> None:
        self.write_source("alpha/SKILL.md", b"Canonical\n")
        target = self.target_root / "alpha/SKILL.md"
        target.parent.mkdir(parents=True)
        target.write_bytes(b"Manual\n")
        real_replace = sync_skills.os.replace
        replace_destinations: list[Path] = []

        def record_replace(source: object, destination: object) -> None:
            replace_destinations.append(Path(destination))
            real_replace(source, destination)

        with mock.patch.object(
            sync_skills.os,
            "replace",
            side_effect=record_replace,
        ):
            sync_skills.write_sync(
                self.source_root,
                self.target_root,
                only_skill="alpha",
                adopt=True,
                replace_unmanaged=True,
            )

        self.assertEqual(b"Canonical\n", target.read_bytes())
        self.assertIn(target, replace_destinations)
        self.assertIn("alpha/SKILL.md", self.read_manifest())

    def test_replace_unmanaged_without_adopt_is_rejected_without_mutation(self) -> None:
        self.write_source("alpha/SKILL.md", b"Canonical\n")
        target = self.target_root / "alpha/SKILL.md"
        target.parent.mkdir(parents=True)
        target.write_bytes(b"Manual\n")
        before = self.snapshot_tree()

        with self.assertRaisesRegex(sync_skills.SkillSyncError, "requires --adopt"):
            sync_skills.write_sync(
                self.source_root,
                self.target_root,
                only_skill="alpha",
                replace_unmanaged=True,
            )

        self.assertEqual(before, self.snapshot_tree())

    def test_replace_unmanaged_rolls_back_original_on_manifest_failure(self) -> None:
        self.write_source("alpha/SKILL.md", b"Canonical\n")
        target = self.target_root / "alpha/SKILL.md"
        target.parent.mkdir(parents=True)
        target.write_bytes(b"Manual\n")
        plan = sync_skills.create_sync_plan(
            self.source_root,
            self.target_root,
            only_skill="alpha",
            adopt=True,
            replace_unmanaged=True,
        )
        before = self.snapshot_tree()
        real_replace = sync_skills.os.replace
        replace_count = 0

        def fail_manifest_replace(source: object, destination: object) -> None:
            nonlocal replace_count
            replace_count += 1
            if replace_count == 2:
                raise OSError("injected manifest replace failure")
            real_replace(source, destination)

        with mock.patch.object(
            sync_skills.os,
            "replace",
            side_effect=fail_manifest_replace,
        ):
            with self.assertRaisesRegex(sync_skills.SkillSyncError, "rolled back"):
                sync_skills.execute_sync_plan(plan, self.target_root)

        self.assertEqual(3, replace_count)
        self.assertEqual(before, self.snapshot_tree())

    def test_adopt_replace_still_refuses_managed_manual_edit(self) -> None:
        self.write_source("alpha/SKILL.md", b"Canonical\n")
        sync_skills.write_sync(self.source_root, self.target_root)
        target = self.target_root / "alpha/SKILL.md"
        target.write_bytes(b"Managed manual edit\n")

        with self.assertRaisesRegex(sync_skills.SkillSyncError, "Manual edit"):
            sync_skills.write_sync(
                self.source_root,
                self.target_root,
                only_skill="alpha",
                adopt=True,
                replace_unmanaged=True,
            )

        self.assertEqual(b"Managed manual edit\n", target.read_bytes())

    def test_codex_only_skill_is_excluded_from_full_and_only_generation(self) -> None:
        self.write_source("alpha/SKILL.md", b"Alpha\n")
        self.write_source("alpha/.codex-only", b"")
        self.write_source("beta/SKILL.md", b"Beta\n")

        sync_skills.write_sync(self.source_root, self.target_root)

        self.assertFalse((self.target_root / "alpha").exists())
        self.assertFalse((self.target_root / "alpha/.codex-only").exists())
        self.assertEqual({"beta/SKILL.md"}, set(self.read_manifest()))
        before = self.snapshot_tree()

        output = io.StringIO()
        with mock.patch.object(
            sync_skills,
            "repository_roots",
            return_value=(self.source_root, self.target_root),
        ), contextlib.redirect_stdout(output):
            exit_code = sync_skills.main(["--dry-run", "--only", "alpha"])

        self.assertEqual(0, exit_code)
        self.assertIn("codex-only", output.getvalue())
        self.assertEqual(before, self.snapshot_tree())
        self.assertEqual(
            [],
            sync_skills.check_drift(
                self.source_root,
                self.target_root,
                only_skill="alpha",
            ),
        )

    def test_only_dry_run_cli_uses_temp_fixture_scope(self) -> None:
        self.write_source("alpha/SKILL.md", b"Alpha\n")
        self.write_source("beta/SKILL.md", b"Beta\n")
        output = io.StringIO()

        with mock.patch.object(
            sync_skills,
            "repository_roots",
            return_value=(self.source_root, self.target_root),
        ), contextlib.redirect_stdout(output):
            exit_code = sync_skills.main(["--dry-run", "--only", "alpha"])

        self.assertEqual(0, exit_code)
        self.assertIn("WRITE alpha/SKILL.md", output.getvalue())
        self.assertNotIn("beta/SKILL.md", output.getvalue())
        self.assertFalse(self.target_root.exists())

    def test_check_skill_drift_forwards_only(self) -> None:
        self.write_source("alpha/SKILL.md", b"Alpha\n")
        output = io.StringIO()
        with mock.patch.object(
            check_skill_drift.sync_skills,
            "repository_roots",
            return_value=(self.source_root, self.target_root),
        ), mock.patch.object(
            check_skill_drift.sync_skills,
            "check_drift",
            return_value=[],
        ) as check_mock, contextlib.redirect_stdout(output):
            exit_code = check_skill_drift.main(["--only", "alpha"])

        self.assertEqual(0, exit_code)
        check_mock.assert_called_once_with(
            self.source_root,
            self.target_root,
            only_skill="alpha",
        )

    def test_openai_yaml_is_not_copied_or_manifested(self) -> None:
        self.write_source("alpha/SKILL.md", b"Body\n")
        self.write_source("alpha/agents/openai.yaml", b"interface:\r\n  name: Alpha\r\n")

        sync_skills.write_sync(self.source_root, self.target_root)

        self.assertFalse((self.target_root / "alpha/agents/openai.yaml").exists())
        self.assertNotIn("alpha/agents/openai.yaml", self.read_manifest())

    def test_skill_level_readme_is_not_copied_or_manifested(self) -> None:
        # gen_skill_readme.py owns <skill>/README.md in BOTH trees and writes a
        # different body per tree; mirroring it here would make the two generators
        # overwrite each other. Nested READMEs are ordinary content and stay mirrored.
        self.write_source("alpha/SKILL.md", b"Body\n")
        self.write_source("alpha/README.md", b"Generated by gen_skill_readme\n")
        self.write_source("alpha/projects/README.md", b"Hand-written content\n")

        sync_skills.write_sync(self.source_root, self.target_root)

        manifest = self.read_manifest()
        self.assertFalse((self.target_root / "alpha/README.md").exists())
        self.assertNotIn("alpha/README.md", manifest)
        self.assertTrue((self.target_root / "alpha/projects/README.md").exists())
        self.assertIn("alpha/projects/README.md", manifest)
        self.assertEqual(
            [],
            sync_skills.check_drift(self.source_root, self.target_root),
        )

    def test_binary_extensions_match_gitattributes(self) -> None:
        attributes_path = Path(__file__).resolve().parent.parent / ".gitattributes"
        declared_binary_extensions = {
            f".{match.group(1).lower()}"
            for line in attributes_path.read_text(encoding="utf-8").splitlines()
            if (match := re.fullmatch(r"\*\.([A-Za-z0-9]+)\s+binary", line))
        }
        self.assertEqual(
            sync_skills.KNOWN_BINARY_EXTENSIONS,
            declared_binary_extensions,
        )

    def test_dry_run_cli_prints_plan_and_does_not_write(self) -> None:
        self.write_source("alpha/SKILL.md", b"Body\n")

        output = io.StringIO()
        with mock.patch.object(
            sync_skills,
            "repository_roots",
            return_value=(self.source_root, self.target_root),
        ), contextlib.redirect_stdout(output):
            exit_code = sync_skills.main(["--dry-run"])

        self.assertEqual(0, exit_code)
        self.assertIn("WRITE alpha/SKILL.md", output.getvalue())
        self.assertIn(f"WRITE {sync_skills.MANIFEST_NAME}", output.getvalue())
        self.assertFalse(self.target_root.exists())

    def test_check_cli_exits_nonzero_for_canonical_change(self) -> None:
        source_path = self.write_source("alpha/SKILL.md", b"Before\n")
        sync_skills.write_sync(self.source_root, self.target_root)
        source_path.write_bytes(b"After\n")

        before_check = self.snapshot_files()
        exit_code = self.run_check_cli()

        self.assertNotEqual(0, exit_code)
        self.assertEqual(before_check, self.snapshot_files())

    def test_execute_plan_rechecks_unknown_collision_before_write(self) -> None:
        self.write_source("alpha/SKILL.md", b"Canonical\n")
        plan = sync_skills.create_sync_plan(self.source_root, self.target_root)
        target = self.target_root / "alpha" / "SKILL.md"
        target.parent.mkdir(parents=True)
        target.write_bytes(b"Manual after planning\n")

        with self.assertRaisesRegex(sync_skills.SkillSyncError, "after planning"):
            sync_skills.execute_sync_plan(plan, self.target_root)
        self.assertEqual(b"Manual after planning\n", target.read_bytes())

    def test_execute_plan_rechecks_owned_file_before_unlink(self) -> None:
        source_path = self.write_source("alpha/old.md", b"Managed\n")
        sync_skills.write_sync(self.source_root, self.target_root)
        source_path.unlink()
        plan = sync_skills.create_sync_plan(self.source_root, self.target_root)
        target = self.target_root / "alpha" / "old.md"
        target.write_bytes(b"Manual after planning\n")

        with self.assertRaisesRegex(sync_skills.SkillSyncError, "changed after planning"):
            sync_skills.execute_sync_plan(plan, self.target_root)
        self.assertEqual(b"Manual after planning\n", target.read_bytes())

    def test_execute_plan_rechecks_owned_file_before_overwrite(self) -> None:
        source_path = self.write_source("alpha/SKILL.md", b"Before\n")
        sync_skills.write_sync(self.source_root, self.target_root)
        source_path.write_bytes(b"After\n")
        plan = sync_skills.create_sync_plan(self.source_root, self.target_root)
        target = self.target_root / "alpha" / "SKILL.md"
        target.write_bytes(b"Manual after planning\n")
        before_execute = self.snapshot_tree()

        with self.assertRaisesRegex(sync_skills.SkillSyncError, "changed after planning"):
            sync_skills.execute_sync_plan(plan, self.target_root)

        self.assertEqual(before_execute, self.snapshot_tree())

    def test_hard_link_targets_are_replaced_without_write_through(self) -> None:
        source_path = self.write_source("alpha/SKILL.md", b"Before\n")
        sync_skills.write_sync(self.source_root, self.target_root)
        target_path = self.target_root / "alpha" / "SKILL.md"
        manifest_path = self.target_root / sync_skills.MANIFEST_NAME
        outside_target = self.root / "outside-target.txt"
        outside_manifest = self.root / "outside-manifest.json"
        outside_target.write_bytes(target_path.read_bytes())
        outside_manifest.write_bytes(manifest_path.read_bytes())
        target_path.unlink()
        manifest_path.unlink()
        try:
            os.link(outside_target, target_path)
            os.link(outside_manifest, manifest_path)
        except OSError as exc:
            self.skipTest(f"Hard-link creation unavailable: {exc}")
        original_outside_target = outside_target.read_bytes()
        original_outside_manifest = outside_manifest.read_bytes()
        source_path.write_bytes(b"After\n")

        with mock.patch.object(
            sync_skills,
            "repository_roots",
            return_value=(self.source_root, self.target_root),
        ), contextlib.redirect_stdout(io.StringIO()):
            exit_code = sync_skills.main(["--write"])

        self.assertEqual(0, exit_code)
        self.assertEqual(original_outside_target, outside_target.read_bytes())
        self.assertEqual(original_outside_manifest, outside_manifest.read_bytes())
        self.assertEqual(b"After\n", target_path.read_bytes())
        self.assertNotEqual(original_outside_manifest, manifest_path.read_bytes())

    def test_injected_second_replace_rolls_back_entire_tree(self) -> None:
        alpha_source = self.write_source("alpha/SKILL.md", b"Alpha before\n")
        beta_source = self.write_source("beta/SKILL.md", b"Beta before\n")
        sync_skills.write_sync(self.source_root, self.target_root)
        alpha_source.write_bytes(b"Alpha after\n")
        beta_source.write_bytes(b"Beta after\n")
        plan = sync_skills.create_sync_plan(self.source_root, self.target_root)
        before_execute = self.snapshot_tree()
        real_replace = sync_skills.os.replace
        replace_count = 0

        def fail_second_replace(source: object, destination: object) -> None:
            nonlocal replace_count
            replace_count += 1
            if replace_count == 2:
                raise OSError("injected second os.replace failure")
            real_replace(source, destination)

        with mock.patch.object(
            sync_skills.os, "replace", side_effect=fail_second_replace
        ):
            with self.assertRaisesRegex(sync_skills.SkillSyncError, "rolled back"):
                sync_skills.execute_sync_plan(plan, self.target_root)

        self.assertEqual(3, replace_count)
        self.assertEqual(before_execute, self.snapshot_tree())
        self.assertFalse(
            any(
                ".sync-" in Path(path).name and Path(path).suffix == ".tmp"
                for path in self.snapshot_tree()
            ),
            "transaction temporary files must be removed",
        )

    def test_stale_managed_file_is_deleted_but_unknown_is_retained(self) -> None:
        source_path = self.write_source("alpha/old.md", b"Old\n")
        sync_skills.write_sync(self.source_root, self.target_root)
        unknown = self.target_root / "alpha" / "manual.md"
        unknown.write_bytes(b"Manual\n")
        source_path.unlink()

        sync_skills.write_sync(self.source_root, self.target_root)

        self.assertFalse((self.target_root / "alpha/old.md").exists())
        self.assertEqual(b"Manual\n", unknown.read_bytes())
        self.assertEqual({}, self.read_manifest())

    def test_default_cli_prints_usage_without_reading_production(self) -> None:
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            exit_code = sync_skills.main([])
        self.assertEqual(0, exit_code)
        self.assertIn("usage:", output.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
