# Skill Template — SKILL.md Boilerplate

> Reference cho Skill Creator khi tạo mới hoặc refactor một skill, dùng làm starting point cho SKILL.md.

---

## Frontmatter (required)

```yaml
---
name: your-skill-name
description: >
  One paragraph that covers: (1) what this skill does, (2) when to trigger it.
  Be specific about trigger conditions — this is the primary mechanism Claude uses
  to decide whether to invoke this skill. Include concrete phrases a user might say.
  Make it slightly "pushy" — if in doubt, Claude should trigger this skill rather
  than skip it.
---
```

**Tips for the description:**
- Lead with what the skill does, then explain when to use it
- Include 3–5 concrete trigger phrases ("use when user says X", "activate when user asks about Y")
- Mention what NOT to trigger on if there's a risk of confusion with another skill
- Keep it under 150 words — longer descriptions are harder for Claude to parse at trigger time

---

## Skill body structure

### [Skill Name] — [Short tagline]

Brief 1–2 sentence philosophy or north star for this skill. Why does it exist? What's the core value it delivers? This helps Claude make judgment calls when the instructions don't cover an edge case.

---

### When to use this skill / Trigger conditions

*(Optional — only needed if the description alone isn't clear enough)*

List specific situations that should trigger this skill, and situations that look similar but shouldn't. Helps Claude distinguish this skill from adjacent ones.

---

### Input: What this skill needs

What context does this skill need to do its job well? List what to gather before starting:
- Required: [e.g., target audience, platform, goal]
- Optional but helpful: [e.g., past examples, constraints]
- What to do if key information is missing: ask the user, or state your assumption explicitly

---

### Core workflow

The main process, step by step. Keep steps meaningful — don't decompose so finely that the skill becomes a rigid checklist. Leave room for judgment.

1. **Step name** — what happens here and why
2. **Step name** — what happens here and why
3. ...

---

### Output format

Describe what the output should look like. Be specific enough to be useful, loose enough to allow quality variation.

```
[Example structure or template if helpful]
```

If the output varies significantly by mode or use case, describe each variant.

---

### Coordination

*(Include this section if the skill is part of a multi-skill system)*

**Triggered by:** [User directly / Skill X as part of pipeline Y]

**Calls:** [Skill X for quality review / Skill Y for downstream processing / None]

**Output consumed by:** [Skill X / User / Both]

**Handoff format:** [How the output is structured for downstream consumption — e.g., "structured summary at top of output for machine consumption, followed by full output for human review"]

---

### Quality gate

*(Include if this skill's output has significant downstream consequences)*

Before finalizing output, verify:
- [ ] Core requirement is met (define what "met" looks like)
- [ ] No hardcoded assumptions that may not hold in other contexts
- [ ] Output format matches what downstream consumers expect
- [ ] Edge cases handled or explicitly flagged

---

### Reference files

*(Only if this skill has bundled resources)*

| File | When to read |
|------|-------------|
| `references/X.md` | Read when [condition] |
| `scripts/Y.py` | Run when [condition] |

---

## Pre-finalize checklist

Before shipping a new or updated skill, answer these:

- [ ] **Scope**: Is it clear what this skill does AND doesn't do?
- [ ] **Conflicts**: Does this overlap with an existing skill? If yes, is the distinction clear?
- [ ] **Coordination**: Are the trigger, output, and handoff protocols explicit?
- [ ] **Quality gate**: Is there a review step before output is finalized?
- [ ] **Description**: Does the description correctly predict when to trigger and when not to?
- [ ] **Leanness**: Is every section pulling its weight, or is there dead weight to cut?
- [ ] **Why, not just what**: Does the skill explain the reasoning behind its instructions, not just the rules?
