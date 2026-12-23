---
name: skill-creator-enhanced
description: >
  Create, port, audit, test, and improve Codex skills when a user wants more than a basic scaffold:
  translating Claude skills to Codex, designing multi-skill systems, choosing scripts/references/assets,
  creating eval sets, running qualitative or quantitative reviews, benchmarking outputs, optimizing trigger
  descriptions, or validating production-ready skill folders. Use this instead of the basic skill-creator
  when quality gates, regression checks, legacy migration, or trigger accuracy matter.
---

# Skill Creator Enhanced

Use this skill to build Codex skills that are useful in real work, not just structurally valid. It combines Codex-native scaffolding and metadata rules with the heavier eval, review, benchmark, and migration workflows from the legacy skill creator.

## Route The Work

Choose the lightest path that protects quality:

| Situation | Path |
|---|---|
| New simple skill, low risk | Scaffold, write, validate, and do one focused forward-test |
| Subjective domain skill such as strategy, writing, analysis, coaching | Draft, run 2-3 realistic examples, ask for human review, iterate |
| Technical or deterministic skill such as file transforms, data extraction, codegen | Create eval cases, run with-skill and baseline outputs, grade assertions, aggregate benchmark |
| Existing skill update | Snapshot the old version first, update the live copy, compare against snapshot |
| Claude or other legacy skill migration | Use `references/porting-legacy-skills.md` before editing |
| Trigger accuracy problem | Use `references/description-optimization.md` and optionally `scripts/evaluate_description.py` |

## Build Workflow

1. Understand the intended user requests, expected outputs, required tools, and success criteria.
2. Scan existing skills for overlap before creating a new one. If overlap is high, recommend extending or splitting rather than adding a confusing duplicate.
3. Decide what belongs in `SKILL.md` versus bundled resources. Keep core procedure in `SKILL.md`; move long rubrics, schemas, examples, and platform specifics into `references/`.
4. Scaffold with the bundled Codex script:

```bash
python scripts/init_skill.py <skill-name> --path <skills-root> --resources scripts,references,assets
```

5. Write frontmatter with only `name` and `description`. Put all trigger conditions in `description`, because Codex sees it before loading the body.
6. Create or update `agents/openai.yaml` using `references/openai_yaml.md` and `scripts/generate_openai_yaml.py`.
7. Add scripts only for repeated or fragile operations. Prefer executable scripts over asking future agents to rewrite the same code.
8. Validate the skill folder:

```bash
python scripts/quick_validate.py <path-to-skill-folder>
```

9. Forward-test or benchmark according to risk. For complex skills, do not call the work complete after syntax validation alone.

## Writing Rules

- Make the skill specific enough to be useful and broad enough to generalize beyond one prompt.
- Keep `SKILL.md` lean. If it approaches 500 lines, move detail into directly linked reference files.
- Explain why key steps matter, especially where judgment is required.
- Avoid surprise behavior: no hidden network calls, destructive operations, credential handling, or production changes unless the user explicitly asked for that capability and the skill says so clearly.
- Do not put subagent prompt files in `agents/`; in Codex, `agents/openai.yaml` is UI metadata. Put reviewer or grader prompts under `references/`.
- Do not add auxiliary docs such as README, changelog, or install guides unless they are directly used by the skill at runtime.

Read `references/codex-skill-principles.md` when designing or reviewing the structure of a skill.

## Evaluation Workflow

For subjective skills, prefer human-facing examples over fake precision. Run realistic prompts, review the outputs, and improve the skill based on patterns in the failures.

For objective or high-risk skills, use the benchmark workflow in `references/eval-workflow.md`. The bundled legacy-compatible tooling supports:

- `eval-viewer/generate_review.py` for static or browser-based human review.
- `scripts/aggregate_benchmark.py` for pass rate, time, and token summaries when run data exists.
- `references/eval-agents/grader.md`, `comparator.md`, and `analyzer.md` as reviewer prompts when independent grading or blind comparison is useful.
- `references/schemas.md` for expected JSON shapes.

## Description Optimization

Trigger descriptions should describe user intent, not implementation details. They should be distinctive, compact, and explicit about near-boundaries.

Use `references/description-optimization.md` when a skill over-triggers, under-triggers, or competes with adjacent skills. The optional script below asks Codex to semantically judge a trigger eval set:

```bash
python scripts/evaluate_description.py --skill-path <path-to-skill> --eval-set <eval-set.json> --output <results.json>
```

Treat that script as a directional check. It evaluates whether the description reads like it should trigger for a query; it does not expose Codex's private runtime trigger decision.

## Porting Legacy Skills

When converting a Claude skill to Codex:

1. Copy the skill into a new Codex folder with a non-conflicting name.
2. Remove unsupported or stale frontmatter fields unless the current Codex schema supports them.
3. Replace `.claude/skills` paths with `.codex/skills` paths only when the target files actually exist.
4. Translate platform-specific instructions such as `claude -p`, Claude.ai, Cowork, command files, or Claude-specific tool names into Codex equivalents.
5. Move old `agents/*.md` subagent prompts into `references/` unless they are product metadata.
6. Run `rg` for stale platform terms and validate the result.

Read `references/porting-legacy-skills.md` before doing a migration.

## Final Quality Gate

Before saying a skill is done, check:

- The folder name, frontmatter `name`, and intended invocation name agree.
- The description includes the important trigger phrases and near-boundaries.
- `SKILL.md` links every required reference, script, or asset directly.
- `agents/openai.yaml` is current and uses a default prompt that mentions `$skill-name`.
- `quick_validate.py` passes.
- At least one realistic forward-test or eval path has been considered, and any skipped testing is explicitly explained.
