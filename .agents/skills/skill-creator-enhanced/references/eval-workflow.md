# Eval Workflow

## Choose The Eval Style

Use qualitative review when outputs require taste, strategy, or expert judgment. Use quantitative grading when outputs have objective properties such as files created, schemas matched, tests passed, or data transformed correctly.

## Subjective Skill Loop

1. Draft or update the skill.
2. Run 2-3 realistic prompts that look like real user requests.
3. Save outputs in a workspace next to the skill, grouped by iteration.
4. Ask the human to review outputs, not just the skill text.
5. Improve the skill based on repeated failure patterns.
6. Repeat until the outputs feel reliable across examples.

## Objective Skill Loop

Create an eval workspace:

```text
<skill-name>-workspace/
  iteration-1/
    eval-meaningful-name/
      with_skill/
      baseline/
      eval_metadata.json
```

For each eval, save:

- prompt
- input files, if any
- expected output
- assertions
- produced artifacts
- timing and token data, if available
- grading results

Use `references/schemas.md` for JSON shapes when using the bundled benchmark viewer.

## Human Review Viewer

Generate a review page after outputs exist:

```bash
python eval-viewer/generate_review.py <iteration-dir> --static <output-html>
```

Use static output when a browser server is not appropriate. The reviewer lets the human compare prompts, outputs, previous iteration output, grades, and feedback.

## Grading

Use `references/eval-agents/grader.md` for assertion grading. The expected grading shape uses:

```json
{
  "expectations": [
    {
      "text": "The output includes a valid CSV with required columns.",
      "passed": true,
      "evidence": "Found columns id,name,total."
    }
  ]
}
```

For assertions that can be checked by code, write or reuse a script rather than grading by inspection.

## Aggregation

When each run has `grading.json` and optional `timing.json`, aggregate:

```bash
python -m scripts.aggregate_benchmark <iteration-dir> --skill-name <skill-name>
```

This produces benchmark summaries for pass rate, time, and token usage when the required inputs are present.

## Blind Comparison

Use `references/eval-agents/comparator.md` and `references/eval-agents/analyzer.md` when the user wants to know whether a new skill version is actually better than the previous one. Hide labels such as "new" and "old" from the comparator.
