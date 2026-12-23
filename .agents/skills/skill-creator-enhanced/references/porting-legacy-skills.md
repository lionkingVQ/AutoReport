# Porting Legacy Skills To Codex

## Migration Checklist

1. Copy the legacy skill into a new Codex skill folder with a non-conflicting name.
2. Preserve useful domain knowledge and workflows.
3. Convert the frontmatter to Codex-safe `name` and `description`.
4. Move long material into `references/` and keep `SKILL.md` focused.
5. Convert platform paths, commands, and product terms.
6. Validate the folder and run a realistic smoke test.

## Common Rewrites

| Legacy pattern | Codex pattern |
|---|---|
| `.claude/skills/...` | `.codex/skills/...` only if the target exists |
| `claude -p` | `codex exec` or a manual Codex workflow |
| Claude command files | Codex skill metadata and `SKILL.md` frontmatter |
| Claude.ai or Cowork sections | Codex-specific fallback instructions |
| `agents/*.md` as subagent prompts | `references/eval-agents/*.md` or another reference folder |
| extra YAML fields | remove unless current Codex skill schema supports them |

## Stale Term Scan

After migration, run:

```bash
rg -n "Claude|claude|Anthropic|\\.claude|Claude Code|Claude\\.ai" <new-skill-folder>
```

Review each hit. Some historical examples may be acceptable, but runtime instructions should speak in Codex terms.

## Quality Rules

- Do not blindly replace paths if the new target does not exist.
- Do not keep legacy scripts that depend on unavailable CLIs unless the skill clearly marks them as archived or replaces the call path.
- Do not overwrite a system skill with the same name. Use a new name or explicitly ask the user before replacing.
- Keep migrated behavior testable with `quick_validate.py` and at least one real prompt.
