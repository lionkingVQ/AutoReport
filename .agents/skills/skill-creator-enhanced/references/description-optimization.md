# Description Optimization

## Goal

The description should help Codex decide when the skill is worth loading. A strong description names the user's intent, important task types, and near-boundaries where this skill should or should not win.

## Good Description Traits

- Starts from user intent, not implementation details.
- Includes concrete trigger phrases and contexts.
- Names adjacent tasks only when boundaries are useful.
- Stays compact enough to scan.
- Avoids listing every possible prompt variation.

## Eval Set Shape

Use 12-24 realistic queries:

```json
[
  {
    "query": "Please port this Claude skill into Codex and make sure the old subagent prompts still have a place.",
    "should_trigger": true
  },
  {
    "query": "Explain what a YAML frontmatter block is.",
    "should_trigger": false
  }
]
```

Include both obvious positives and near-miss negatives. The negative cases are where trigger descriptions usually improve fastest.

## Optional Semantic Check

Run:

```bash
python scripts/evaluate_description.py --skill-path <path-to-skill> --eval-set <eval-set.json> --output <results.json>
```

This asks Codex to judge whether the skill description should trigger for each query. Treat it as a semantic smoke test, not a private runtime trace.

## Manual Optimization Loop

1. Read failed should-trigger queries and false-trigger queries.
2. Identify the broader category behind each failure.
3. Rewrite the description to cover the category, not the individual query.
4. Keep the description below 1024 characters unless the platform changes its limit.
5. Re-run the eval set and compare pass rate.
6. Prefer the best held-out or near-miss performance, not the longest description.
