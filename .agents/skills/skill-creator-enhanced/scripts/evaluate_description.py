#!/usr/bin/env python3
"""Semantic trigger evaluation for a Codex skill description.

This is a smoke test for the wording of a skill description. It asks Codex to
judge whether the skill should be loaded for each query. It does not expose the
runtime's private trigger decision.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
if str(SKILL_ROOT) not in sys.path:
    sys.path.insert(0, str(SKILL_ROOT))

from scripts.utils import parse_skill_md


def extract_json(text: str) -> dict:
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if not match:
            raise
        return json.loads(match.group(0))


def judge_query(
    query: str,
    skill_name: str,
    description: str,
    model: str | None,
    timeout: int,
    cwd: Path,
) -> dict:
    prompt = f"""You are evaluating whether a Codex skill should be invoked.

Skill name: {skill_name}
Skill description:
{description}

User query:
{query}

Return only JSON with this exact shape:
{{"trigger": true, "reason": "short reason"}}

Use trigger=true only when a Codex agent should read this skill before acting.
Do not solve the user's query."""

    with tempfile.NamedTemporaryFile("w+", suffix=".txt", delete=False) as output:
        output_path = Path(output.name)

    cmd = [
        "codex",
        "exec",
        "--skip-git-repo-check",
        "--ephemeral",
        "--sandbox",
        "read-only",
        "--ask-for-approval",
        "never",
        "-C",
        str(cwd),
        "--output-last-message",
        str(output_path),
    ]
    if model:
        cmd.extend(["--model", model])
    cmd.append(prompt)

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        if result.returncode != 0:
            return {
                "trigger": False,
                "reason": f"codex exec failed: {result.stderr.strip()[:300]}",
                "error": True,
            }

        text = output_path.read_text(encoding="utf-8", errors="replace").strip()
        parsed = extract_json(text)
        return {
            "trigger": bool(parsed.get("trigger")),
            "reason": str(parsed.get("reason", "")),
        }
    finally:
        try:
            output_path.unlink()
        except FileNotFoundError:
            pass


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate skill description trigger wording with Codex.")
    parser.add_argument("--skill-path", required=True, help="Path to the skill folder.")
    parser.add_argument("--eval-set", required=True, help="JSON list of {query, should_trigger}.")
    parser.add_argument("--output", default=None, help="Optional path to write JSON results.")
    parser.add_argument("--model", default=None, help="Optional Codex model override.")
    parser.add_argument("--timeout", type=int, default=180, help="Timeout per query in seconds.")
    args = parser.parse_args()

    skill_path = Path(args.skill_path)
    eval_set = json.loads(Path(args.eval_set).read_text(encoding="utf-8"))
    name, description, _ = parse_skill_md(skill_path)

    results = []
    for item in eval_set:
        query = item["query"]
        expected = bool(item["should_trigger"])
        judged = judge_query(query, name, description, args.model, args.timeout, Path.cwd())
        actual = bool(judged.get("trigger"))
        results.append(
            {
                "query": query,
                "should_trigger": expected,
                "trigger": actual,
                "pass": actual == expected,
                "reason": judged.get("reason", ""),
                "error": bool(judged.get("error", False)),
            }
        )

    passed = sum(1 for r in results if r["pass"])
    output = {
        "skill_name": name,
        "description": description,
        "summary": {
            "total": len(results),
            "passed": passed,
            "failed": len(results) - passed,
        },
        "results": results,
    }

    text = json.dumps(output, indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(text, encoding="utf-8")
    print(text)
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
