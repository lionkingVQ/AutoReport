# Codex Skill Principles

## Purpose

A Codex skill is a small operating manual for a recurring task. It should give Codex non-obvious procedural knowledge, reusable assets, and reliable scripts without filling the context window with material that is only occasionally useful.

## Frontmatter

Use only:

```yaml
---
name: example-skill
description: Clear trigger description with what the skill does and when Codex should use it.
---
```

Put trigger conditions in `description`, not in the body. The body is loaded only after the skill triggers.

## Folder Shape

Use this shape unless a skill has a specific reason to differ:

```text
skill-name/
  SKILL.md
  agents/openai.yaml
  scripts/
  references/
  assets/
```

In Codex, `agents/openai.yaml` is UI metadata. Do not store legacy subagent prompt markdown under `agents/`; put those prompts under `references/` with clear loading instructions.

## Progressive Disclosure

Keep the body focused on:

- routing decisions
- core workflow
- required quality gates
- direct links to resources

Move long rubrics, schemas, examples, platform details, and troubleshooting content into `references/`.

## Degree Of Freedom

Use text guidance when judgment matters. Use scripts when the task is repetitive, fragile, or easy to get subtly wrong. Use assets for files that should be copied or modified in final outputs.

## Metadata

Read `references/openai_yaml.md` before writing `agents/openai.yaml`. Keep `interface.default_prompt` short and make it mention `$skill-name` explicitly.

## Validation

Run:

```bash
python scripts/quick_validate.py <path-to-skill-folder>
```

Validation catches structure and frontmatter issues. It does not prove the skill works, so pair it with forward-testing for complex or high-risk skills.
