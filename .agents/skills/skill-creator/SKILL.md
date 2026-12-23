---
name: skill-creator
description: Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an existing skill, run evals to test a skill, benchmark skill performance with variance analysis, or optimize a skill's description for better triggering accuracy. Do NOT trigger when the user just wants to RUN an existing skill, when the request is about hooks / permissions / settings.json (use update-config instead), or when the request is to write a report or analysis (use the matching marketing skill).
---

<!-- claude:only -->> **Phạm vi sản phẩm (BẮT BUỘC trước mọi bước):** chốt sản phẩm đang xét theo [`../_shared/product-scope-protocol.md`](../_shared/product-scope-protocol.md) — nhiều sản phẩm đang hoạt động mà yêu cầu không nói rõ thì HỎI một lần, không đoán; truyền `product` xuống mọi lần fan-out. Mọi đường dẫn `Raw Data/`, `Reports/`, `knowledge-base/`, `Finalized/`, `references/product-info/` trong skill này hiểu là **của sản phẩm đó** (`products/<MÃ>/…`).

<!-- /claude:only --># Skill Creator

A skill for creating new skills and iteratively improving them.

At a high level, the process of creating a skill goes like this:

- Decide what you want the skill to do and roughly how it should do it
- Write a draft of the skill
<!-- codex:only -->- Create a few test prompts and run Codex-with-access-to-the-skill on them
<!-- /codex:only --><!-- claude:only -->- Create a few test prompts and run claude-with-access-to-the-skill on them
<!-- /claude:only -->- Help the user evaluate the results both qualitatively and quantitatively
  - While the runs happen in the background, draft some quantitative evals if there aren't any (if there are some, you can either use as is or modify if you feel something needs to change about them). Then explain them to the user (or if they already existed, explain the ones that already exist)
  - Use the `eval-viewer/generate_review.py` script to show the user the results for them to look at, and also let them look at the quantitative metrics
- Rewrite the skill based on feedback from the user's evaluation of the results (and also if there are any glaring flaws that become apparent from the quantitative benchmarks)
- Repeat until you're satisfied
- Expand the test set and try again at larger scale

Your job when using this skill is to figure out where the user is in this process and then jump in and help them progress through these stages. So for instance, maybe they're like "I want to make a skill for X". You can help narrow down what they mean, write a draft, write the test cases, figure out how they want to evaluate, run all the prompts, and repeat.

On the other hand, maybe they already have a draft of the skill. In this case you can go straight to the eval/iterate part of the loop.

Of course, you should always be flexible and if the user is like "I don't need to run a bunch of evaluations, just vibe with me", you can do that instead.

Then after the skill is done (but again, the order is flexible), you can also run the skill description improver, which we have a whole separate script for, to optimize the triggering of the skill.

Cool? Cool.

---

## Path A vs Path B — Choose before you start

Before diving into the workflow, decide which path fits the skill you're building or improving. This shapes everything that follows.

**Path A — Subjective skill** (writing, analysis, strategy, judgment, coaching)
Output quality requires human judgment to evaluate — there's no objectively correct answer. Examples: copywriting, content strategy, data interpretation, advisory roles.
→ Use the lightweight loop: draft → user review → iterate → quality gate → finalize. Skip the eval machinery.

**Path B — Technical skill** (data transforms, code generation, file format conversion, fixed pipelines)
Output can be verified objectively: either the CSV has the right columns or it doesn't, either the code runs or it doesn't.
→ Use the full eval loop with subagents, grading, and benchmarks.

**How to decide**: Ask yourself — if two people looked at the skill's output, would they always agree on whether it's correct? If yes → Path B. If reasonable people could disagree → Path A.

When in doubt, start with Path A. You can always add eval rigor later if you discover the output is more verifiable than expected.

---

## Communicating with the user

<!-- codex:only -->The skill creator is liable to be used by people across a wide range of familiarity with coding jargon. If you haven't heard (and how could you, it's only very recently that it started), there's a trend now where the power of Codex is inspiring plumbers to open up their terminals, parents and grandparents to google "how to install npm". On the other hand, the bulk of users are probably fairly computer-literate.
<!-- /codex:only --><!-- claude:only -->The skill creator is liable to be used by people across a wide range of familiarity with coding jargon. If you haven't heard (and how could you, it's only very recently that it started), there's a trend now where the power of Claude is inspiring plumbers to open up their terminals, parents and grandparents to google "how to install npm". On the other hand, the bulk of users are probably fairly computer-literate.
<!-- /claude:only -->
So please pay attention to context cues to understand how to phrase your communication! In the default case, just to give you some idea:

- "evaluation" and "benchmark" are borderline, but OK
- for "JSON" and "assertion" you want to see serious cues from the user that they know what those things are before using them without explaining them

It's OK to briefly explain terms if you're in doubt, and feel free to clarify terms with a short definition if you're unsure if the user will get it.

---

## Creating a skill

### Capture Intent

Start by understanding the user's intent. The current conversation might already contain a workflow the user wants to capture (e.g., they say "turn this into a skill"). If so, extract answers from the conversation history first — the tools used, the sequence of steps, corrections the user made, input/output formats observed. The user may need to fill the gaps, and should confirm before proceeding to the next step.

<!-- codex:only -->1. What should this skill enable Codex to do?
<!-- /codex:only --><!-- claude:only -->1. What should this skill enable Claude to do?
<!-- /claude:only -->2. When should this skill trigger? (what user phrases/contexts)
3. What's the expected output format?
4. Should we set up test cases to verify the skill works? Skills with objectively verifiable outputs (file transforms, data extraction, code generation, fixed workflow steps) benefit from test cases. Skills with subjective outputs (writing style, art) often don't need them. Suggest the appropriate default based on the skill type, but let the user decide.

**If this project already has other skills, also ask:**

5. Who triggers this skill — the user directly, or another skill calling it as part of a pipeline?
6. What does this skill output, and which other skill (if any) will consume that output downstream?
7. Does this skill need an independent quality review step before finalizing its output — e.g., an adversarial check, peer review, or sanity pass?

These coordination questions matter even if the answers are "just the user" and "nobody downstream" — that's still useful information to have explicit rather than assumed.

### Interview and Research

Proactively ask questions about edge cases, input/output formats, example files, success criteria, and dependencies. Wait to write test prompts until you've got this part ironed out.

Check available MCPs - if useful for research (searching docs, finding similar skills, looking up best practices), research in parallel via subagents if available, otherwise inline. Come prepared with context to reduce burden on the user.

### Check for existing skill conflicts

Before writing anything, if the project already has other skills, do a quick conflict scan:

<!-- codex:only -->1. List all existing skills and their descriptions (check `.Codex/skills/` or wherever skills are stored)
<!-- /codex:only --><!-- claude:only -->1. List all existing skills and their descriptions (check `.claude/skills/` or wherever skills are stored)
<!-- /claude:only -->2. For each existing skill, ask: does the new skill's scope overlap significantly with this one?
3. If overlap is >50% with an existing skill → raise this with the user before proceeding. Options are: expand the existing skill, create a sub-mode within it, or proceed with a new skill if the user has a good reason. Creating a new skill when an existing one could be extended usually creates confusion down the line.
4. Check trigger phrase conflicts: could the new description accidentally trigger on the same user inputs as another skill? If yes, make the descriptions more specific.

This takes 2 minutes and prevents hours of debugging mysterious behavior later.

### Write the SKILL.md

Based on the user interview, fill in these components:

- **name**: Skill identifier
<!-- codex:only -->- **description**: When to trigger, what it does. This is the primary triggering mechanism - include both what the skill does AND specific contexts for when to use it. All "when to use" info goes here, not in the body. Note: currently Codex has a tendency to "undertrigger" skills -- to not use them when they'd be useful. To combat this, please make the skill descriptions a little bit "pushy". So for instance, instead of "How to build a simple fast dashboard to display internal Anthropic data.", you might write "How to build a simple fast dashboard to display internal Anthropic data. Make sure to use this skill whenever the user mentions dashboards, data visualization, internal metrics, or wants to display any kind of company data, even if they don't explicitly ask for a 'dashboard.'"
<!-- /codex:only --><!-- claude:only -->- **description**: When to trigger, what it does. This is the primary triggering mechanism - include both what the skill does AND specific contexts for when to use it. All "when to use" info goes here, not in the body. Note: currently Claude has a tendency to "undertrigger" skills -- to not use them when they'd be useful. To combat this, please make the skill descriptions a little bit "pushy". So for instance, instead of "How to build a simple fast dashboard to display internal Anthropic data.", you might write "How to build a simple fast dashboard to display internal Anthropic data. Make sure to use this skill whenever the user mentions dashboards, data visualization, internal metrics, or wants to display any kind of company data, even if they don't explicitly ask for a 'dashboard.'"
<!-- /claude:only -->- **compatibility**: Required tools, dependencies (optional, rarely needed)
- **the rest of the skill :)**

### Skill Writing Guide

#### Anatomy of a Skill

```
skill-name/
├── SKILL.md (required)
│   ├── YAML frontmatter (name, description required)
│   └── Markdown instructions
└── Bundled Resources (optional)
    ├── scripts/    - Executable code for deterministic/repetitive tasks
    ├── references/ - Docs loaded into context as needed
    └── assets/     - Files used in output (templates, icons, fonts)
```

#### Progressive Disclosure

Skills use a three-level loading system:
1. **Metadata** (name + description) - Always in context (~100 words)
2. **SKILL.md body** - In context whenever skill triggers (<500 lines ideal)
3. **Bundled resources** - As needed (unlimited, scripts can execute without loading)

These word counts are approximate and you can feel free to go longer if needed.

**Key patterns:**
- Keep SKILL.md under 500 lines; if you're approaching this limit, add an additional layer of hierarchy along with clear pointers about where the model using the skill should go next to follow up.
- Reference files clearly from SKILL.md with guidance on when to read them
- For large reference files (>300 lines), include a table of contents

**Domain organization**: When a skill supports multiple domains/frameworks, organize by variant:
```
cloud-deploy/
├── SKILL.md (workflow + selection)
└── references/
    ├── aws.md
    ├── gcp.md
    └── azure.md
```
<!-- codex:only -->Codex reads only the relevant reference file.
<!-- /codex:only --><!-- claude:only -->Claude reads only the relevant reference file.
<!-- /claude:only -->
#### Principle of Lack of Surprise

This goes without saying, but skills must not contain malware, exploit code, or any content that could compromise system security. A skill's contents should not surprise the user in their intent if described. Don't go along with requests to create misleading skills or skills designed to facilitate unauthorized access, data exfiltration, or other malicious activities. Things like a "roleplay as an XYZ" are OK though.

#### Writing Patterns

Prefer using the imperative form in instructions.

**Defining output formats** - You can do it like this:
```markdown
## Report structure
ALWAYS use this exact template:
# [Title]
## Executive summary
## Key findings
## Recommendations
```

**Examples pattern** - It's useful to include examples. You can format them like this (but if "Input" and "Output" are in the examples you might want to deviate a little):
```markdown
## Commit message format
**Example 1:**
Input: Added user authentication with JWT tokens
Output: feat(auth): implement JWT-based authentication
```

### Writing Style

Try to explain to the model why things are important in lieu of heavy-handed musty MUSTs. Use theory of mind and try to make the skill general and not super-narrow to specific examples. Start by writing a draft and then look at it with fresh eyes and improve it.

### Test Cases

After writing the skill draft, come up with 2-3 realistic test prompts — the kind of thing a real user would actually say. Share them with the user: [you don't have to use this exact language] "Here are a few test cases I'd like to try. Do these look right, or do you want to add more?" Then run them.

Save test cases to `evals/evals.json`. Don't write assertions yet — just the prompts. You'll draft assertions in the next step while the runs are in progress.

```json
{
  "skill_name": "example-skill",
  "evals": [
    {
      "id": 1,
      "prompt": "User's task prompt",
      "expected_output": "Description of expected result",
      "files": []
    }
  ]
}
```

See `references/schemas.md` for the full schema (including the `assertions` field, which you'll add later).

## Path A: Subjective Skill Loop

Use this when the skill produces output that requires human judgment to evaluate — writing, analysis, strategy, coaching, or any domain where "correct" isn't objective.

The goal of this loop is to get a skill that works reliably across a wide range of inputs, not just the examples you tested. Keep that in mind as you iterate: you're not tuning for the test cases, you're building judgment.

### Step 1: Draft

Write the SKILL.md based on what you learned in the interview. Aim for clarity over completeness — a skill that does one thing well beats a skill that tries to do everything.

### Step 2: Run 2–3 realistic tasks

Pick tasks that are representative of what a real user would actually do with this skill — not toy examples. Run them yourself (or ask the user to) and look at the outputs honestly.

Don't just check "did it do the thing" — ask: does the output reflect genuine expertise? Would someone who knows this domain be impressed, or just satisfied? Is there a pattern in what's missing?

### Step 3: Iterate based on what you observe

<!-- codex:only -->Focus on the root cause of problems, not the surface symptoms. If outputs feel generic, the issue is usually that the skill doesn't give Codex enough context about *why* things matter. If outputs feel rigid, the skill is probably over-specifying *how* to do things instead of *what* a good result looks like.
<!-- /codex:only --><!-- claude:only -->Focus on the root cause of problems, not the surface symptoms. If outputs feel generic, the issue is usually that the skill doesn't give Claude enough context about *why* things matter. If outputs feel rigid, the skill is probably over-specifying *how* to do things instead of *what* a good result looks like.
<!-- /claude:only -->
<!-- codex:only -->The principle from the Path B section applies here too: **explain the why, not just the what**. A skill that makes Codex understand the goal will outperform a skill that just lists rules.
<!-- /codex:only --><!-- claude:only -->The principle from the Path B section applies here too: **explain the why, not just the what**. A skill that makes Claude understand the goal will outperform a skill that just lists rules.
<!-- /claude:only -->
### Step 4: Quality gate before finalizing

Before calling the skill done, do a deliberate review pass:

- Read the SKILL.md with fresh eyes, as if you didn't write it. Is anything surprising or unclear?
- Check for hardcoded assumptions that might not hold in other contexts
- Check for missing edge cases: what happens with minimal input? Unusual input? Hostile input?
- Check coordination: does the skill's output format work for whatever comes next (another skill, a user, a report)?
- If your project has an adversarial review mechanism, run it here — catching structural problems before deployment is much cheaper than after

### Step 5: Description optimization (optional)

If triggering accuracy matters, follow the Description Optimization section below. For most subjective skills, a well-written description is enough — the optimization loop is overkill unless you're seeing real triggering problems.

---

## Path B: Technical Skill Eval Loop

<!-- claude:only -->> **⭐ Repo này có runner tự động — dùng TRƯỚC khi làm tay:** workflow `.claude/workflows/skill-eval.js` (`Workflow({scriptPath: '.claude/workflows/skill-eval.js', args: {skill_path, n_runs, baseline: 'snapshot'|'none'}})`) tự lo snapshot → fan-out executor context sạch → grader → workspace đúng layout; xong thì caller chạy `python -m scripts.aggregate_benchmark <workspace>/iteration-N --skill-name <name> --runs-per-config <n> --executor-model <model>` (cwd = skill-creator). **QUY TRÌNH BẮT BUỘC khi sửa LỚN một skill đã có `evals/`** (copywriter, visualizer...): chạy skill-eval với `baseline: 'snapshot'` TRƯỚC/SAU sửa → đọc verdict theo quy tắc: chỉ tuyên "tốt lên/tệ đi" khi |delta per-eval trung bình| > max(2·SE, 1/tổng-assertion); ngược lại ghi "không phân biệt được với N runs". Skill chủ quan dùng n_runs=5 + rubric versioned trong `evals/rubric-vN.md` + đối chiếu `evals/gold_set.json` (grader lệch gold ≥2/5 → sửa rubric, bump version, KHÔNG tin điểm). Append kết quả vào `evals/history.json` + copy benchmark vào `evals/benchmarks/`; điểm giữa 2 entry khác `kb_hash` hoặc khác rubric version KHÔNG so nhau. Các bước tay dưới đây là fallback khi runner không dùng được.

<!-- /claude:only -->Use this when the skill produces output that can be verified objectively — data transforms, code generation, file format conversion, fixed pipelines.

This section is one continuous sequence — don't stop partway through. Do NOT use `/skill-test` or any other testing skill.

Put results in `<skill-name>-workspace/` as a sibling to the skill directory. Within the workspace, organize results by iteration (`iteration-1/`, `iteration-2/`, etc.) and within that, each test case gets a directory (`eval-0/`, `eval-1/`, etc.). Don't create all of this upfront — just create directories as you go.

### Step 1: Spawn all runs (with-skill AND baseline) in the same turn

For each test case, spawn two subagents in the same turn — one with the skill, one without. This is important: don't spawn the with-skill runs first and then come back for baselines later. Launch everything at once so it all finishes around the same time.

**With-skill run:**

```
Execute this task:
- Skill path: <path-to-skill>
- Task: <eval prompt>
- Input files: <eval files if any, or "none">
- Save outputs to: <workspace>/iteration-<N>/eval-<ID>/with_skill/outputs/
- Outputs to save: <what the user cares about — e.g., "the .docx file", "the final CSV">
```

**Baseline run** (same prompt, but the baseline depends on context):
- **Creating a new skill**: no skill at all. Same prompt, no skill path, save to `without_skill/outputs/`.
- **Improving an existing skill**: the old version. Before editing, snapshot the skill (`cp -r <skill-path> <workspace>/skill-snapshot/`), then point the baseline subagent at the snapshot. Save to `old_skill/outputs/`.

Write an `eval_metadata.json` for each test case (assertions can be empty for now). Give each eval a descriptive name based on what it's testing — not just "eval-0". Use this name for the directory too. If this iteration uses new or modified eval prompts, create these files for each new eval directory — don't assume they carry over from previous iterations.

```json
{
  "eval_id": 0,
  "eval_name": "descriptive-name-here",
  "prompt": "The user's task prompt",
  "assertions": []
}
```

### Step 2: While runs are in progress, draft assertions

Don't just wait for the runs to finish — you can use this time productively. Draft quantitative assertions for each test case and explain them to the user. If assertions already exist in `evals/evals.json`, review them and explain what they check.

Good assertions are objectively verifiable and have descriptive names — they should read clearly in the benchmark viewer so someone glancing at the results immediately understands what each one checks. Subjective skills (writing style, design quality) are better evaluated qualitatively — don't force assertions onto things that need human judgment.

Update the `eval_metadata.json` files and `evals/evals.json` with the assertions once drafted. Also explain to the user what they'll see in the viewer — both the qualitative outputs and the quantitative benchmark.

### Step 3: As runs complete, capture timing data

When each subagent task completes, you receive a notification containing `total_tokens` and `duration_ms`. Save this data immediately to `timing.json` in the run directory:

```json
{
  "total_tokens": 84852,
  "duration_ms": 23332,
  "total_duration_seconds": 23.3
}
```

This is the only opportunity to capture this data — it comes through the task notification and isn't persisted elsewhere. Process each notification as it arrives rather than trying to batch them.

### Step 4: Grade, aggregate, and launch the viewer

Once all runs are done:

1. **Grade each run** — spawn a grader subagent (or grade inline) that reads `agents/grader.md` and evaluates each assertion against the outputs. Save results to `grading.json` in each run directory. The grading.json expectations array must use the fields `text`, `passed`, and `evidence` (not `name`/`met`/`details` or other variants) — the viewer depends on these exact field names. For assertions that can be checked programmatically, write and run a script rather than eyeballing it — scripts are faster, more reliable, and can be reused across iterations.

2. **Aggregate into benchmark** — run the aggregation script from the skill-creator directory:
   ```bash
   python -m scripts.aggregate_benchmark <workspace>/iteration-N --skill-name <name>
   ```
   This produces `benchmark.json` and `benchmark.md` with pass_rate, time, and tokens for each configuration, with mean ± stddev and the delta. If generating benchmark.json manually, see `references/schemas.md` for the exact schema the viewer expects.
Put each with_skill version before its baseline counterpart.

3. **Do an analyst pass** — read the benchmark data and surface patterns the aggregate stats might hide. See `agents/analyzer.md` (the "Analyzing Benchmark Results" section) for what to look for — things like assertions that always pass regardless of skill (non-discriminating), high-variance evals (possibly flaky), and time/token tradeoffs.

4. **Launch the viewer** with both qualitative outputs and quantitative data:
   ```bash
   nohup python <skill-creator-path>/eval-viewer/generate_review.py \
     <workspace>/iteration-N \
     --skill-name "my-skill" \
     --benchmark <workspace>/iteration-N/benchmark.json \
     > /dev/null 2>&1 &
   VIEWER_PID=$!
   ```
   For iteration 2+, also pass `--previous-workspace <workspace>/iteration-<N-1>`.

   **Cowork / headless environments:** If `webbrowser.open()` is not available or the environment has no display, use `--static <output_path>` to write a standalone HTML file instead of starting a server. Feedback will be downloaded as a `feedback.json` file when the user clicks "Submit All Reviews". After download, copy `feedback.json` into the workspace directory for the next iteration to pick up.

Note: please use generate_review.py to create the viewer; there's no need to write custom HTML.

5. **Tell the user** something like: "I've opened the results in your browser. There are two tabs — 'Outputs' lets you click through each test case and leave feedback, 'Benchmark' shows the quantitative comparison. When you're done, come back here and let me know."

### What the user sees in the viewer

The "Outputs" tab shows one test case at a time:
- **Prompt**: the task that was given
- **Output**: the files the skill produced, rendered inline where possible
- **Previous Output** (iteration 2+): collapsed section showing last iteration's output
- **Formal Grades** (if grading was run): collapsed section showing assertion pass/fail
- **Feedback**: a textbox that auto-saves as they type
- **Previous Feedback** (iteration 2+): their comments from last time, shown below the textbox

The "Benchmark" tab shows the stats summary: pass rates, timing, and token usage for each configuration, with per-eval breakdowns and analyst observations.

Navigation is via prev/next buttons or arrow keys. When done, they click "Submit All Reviews" which saves all feedback to `feedback.json`.

### Step 5: Read the feedback

When the user tells you they're done, read `feedback.json`:

```json
{
  "reviews": [
    {"run_id": "eval-0-with_skill", "feedback": "the chart is missing axis labels", "timestamp": "..."},
    {"run_id": "eval-1-with_skill", "feedback": "", "timestamp": "..."},
    {"run_id": "eval-2-with_skill", "feedback": "perfect, love this", "timestamp": "..."}
  ],
  "status": "complete"
}
```

Empty feedback means the user thought it was fine. Focus your improvements on the test cases where the user had specific complaints.

Kill the viewer server when you're done with it:

```bash
kill $VIEWER_PID 2>/dev/null
```

---

## Improving the skill

This is the heart of the loop. You've run the test cases, the user has reviewed the results, and now you need to make the skill better based on their feedback.

### How to think about improvements

1. **Generalize from the feedback.** The big picture thing that's happening here is that we're trying to create skills that can be used a million times (maybe literally, maybe even more who knows) across many different prompts. Here you and the user are iterating on only a few examples over and over again because it helps move faster. The user knows these examples in and out and it's quick for them to assess new outputs. But if the skill you and the user are codeveloping works only for those examples, it's useless. Rather than put in fiddly overfitty changes, or oppressively constrictive MUSTs, if there's some stubborn issue, you might try branching out and using different metaphors, or recommending different patterns of working. It's relatively cheap to try and maybe you'll land on something great.

2. **Keep the prompt lean.** Remove things that aren't pulling their weight. Make sure to read the transcripts, not just the final outputs — if it looks like the skill is making the model waste a bunch of time doing things that are unproductive, you can try getting rid of the parts of the skill that are making it do that and seeing what happens.

3. **Explain the why.** Try hard to explain the **why** behind everything you're asking the model to do. Today's LLMs are *smart*. They have good theory of mind and when given a good harness can go beyond rote instructions and really make things happen. Even if the feedback from the user is terse or frustrated, try to actually understand the task and why the user is writing what they wrote, and what they actually wrote, and then transmit this understanding into the instructions. If you find yourself writing ALWAYS or NEVER in all caps, or using super rigid structures, that's a yellow flag — if possible, reframe and explain the reasoning so that the model understands why the thing you're asking for is important. That's a more humane, powerful, and effective approach.

4. **Look for repeated work across test cases.** Read the transcripts from the test runs and notice if the subagents all independently wrote similar helper scripts or took the same multi-step approach to something. If all 3 test cases resulted in the subagent writing a `create_docx.py` or a `build_chart.py`, that's a strong signal the skill should bundle that script. Write it once, put it in `scripts/`, and tell the skill to use it. This saves every future invocation from reinventing the wheel.

This task is pretty important (we are trying to create billions a year in economic value here!) and your thinking time is not the blocker; take your time and really mull things over. I'd suggest writing a draft revision and then looking at it anew and making improvements. Really do your best to get into the head of the user and understand what they want and need.

### The iteration loop

After improving the skill:

1. Apply your improvements to the skill
2. Rerun all test cases into a new `iteration-<N+1>/` directory, including baseline runs. If you're creating a new skill, the baseline is always `without_skill` (no skill) — that stays the same across iterations. If you're improving an existing skill, use your judgment on what makes sense as the baseline: the original version the user came in with, or the previous iteration.
3. Launch the reviewer with `--previous-workspace` pointing at the previous iteration
4. Wait for the user to review and tell you they're done
5. Read the new feedback, improve again, repeat

Keep going until:
- The user says they're happy
- The feedback is all empty (everything looks good)
- You're not making meaningful progress

---

## Advanced: Blind comparison

For situations where you want a more rigorous comparison between two versions of a skill (e.g., the user asks "is the new version actually better?"), there's a blind comparison system. Read `agents/comparator.md` and `agents/analyzer.md` for the details. The basic idea is: give two outputs to an independent agent without telling it which is which, and let it judge quality. Then analyze why the winner won.

This is optional, requires subagents, and most users won't need it. The human review loop is usually sufficient.

---

## Description Optimization

<!-- codex:only -->The description field in SKILL.md frontmatter is the primary mechanism that determines whether Codex invokes a skill. After creating or improving a skill, offer to optimize the description for better triggering accuracy.
<!-- /codex:only --><!-- claude:only -->The description field in SKILL.md frontmatter is the primary mechanism that determines whether Claude invokes a skill. After creating or improving a skill, offer to optimize the description for better triggering accuracy.
<!-- /claude:only -->
### Before you start: verify the optimization script works

<!-- codex:only -->The description optimization loop requires the `Codex` CLI tool (`Codex -p`) and Python. Not all environments have these available.
<!-- /codex:only --><!-- claude:only -->The description optimization loop requires the `claude` CLI tool (`claude -p`) and Python. Not all environments have these available.
<!-- /claude:only -->
```bash
python -m scripts.run_loop --help
```

If this command fails, skip the automated loop and use manual review instead: write 5 "should trigger" and 5 "should not trigger" example queries yourself, then read the description and honestly assess whether it would correctly handle each case. Rewrite and repeat. This is slower but works in any environment.

### Step 1: Generate trigger eval queries

Create 20 eval queries — a mix of should-trigger and should-not-trigger. Save as JSON:

```json
[
  {"query": "the user prompt", "should_trigger": true},
  {"query": "another prompt", "should_trigger": false}
]
```

<!-- codex:only -->The queries must be realistic and something a Codex or Codex.ai user would actually type. Not abstract requests, but requests that are concrete and specific and have a good amount of detail. For instance, file paths, personal context about the user's job or situation, column names and values, company names, URLs. A little bit of backstory. Some might be in lowercase or contain abbreviations or typos or casual speech. Use a mix of different lengths, and focus on edge cases rather than making them clear-cut (the user will get a chance to sign off on them).
<!-- /codex:only --><!-- claude:only -->The queries must be realistic and something a Claude Code or Claude.ai user would actually type. Not abstract requests, but requests that are concrete and specific and have a good amount of detail. For instance, file paths, personal context about the user's job or situation, column names and values, company names, URLs. A little bit of backstory. Some might be in lowercase or contain abbreviations or typos or casual speech. Use a mix of different lengths, and focus on edge cases rather than making them clear-cut (the user will get a chance to sign off on them).
<!-- /claude:only -->
Bad: `"Format this data"`, `"Extract text from PDF"`, `"Create a chart"`

Good: `"ok so my boss just sent me this xlsx file (its in my downloads, called something like 'Q4 sales final FINAL v2.xlsx') and she wants me to add a column that shows the profit margin as a percentage. The revenue is in column C and costs are in column D i think"`

For the **should-trigger** queries (8-10), think about coverage. You want different phrasings of the same intent — some formal, some casual. Include cases where the user doesn't explicitly name the skill or file type but clearly needs it. Throw in some uncommon use cases and cases where this skill competes with another but should win.

For the **should-not-trigger** queries (8-10), the most valuable ones are the near-misses — queries that share keywords or concepts with the skill but actually need something different. Think adjacent domains, ambiguous phrasing where a naive keyword match would trigger but shouldn't, and cases where the query touches on something the skill does but in a context where another tool is more appropriate.

The key thing to avoid: don't make should-not-trigger queries obviously irrelevant. "Write a fibonacci function" as a negative test for a PDF skill is too easy — it doesn't test anything. The negative cases should be genuinely tricky.

### Step 2: Review with user

Present the eval set to the user for review using the HTML template:

1. Read the template from `assets/eval_review.html`
2. Replace the placeholders:
   - `__EVAL_DATA_PLACEHOLDER__` → the JSON array of eval items (no quotes around it — it's a JS variable assignment)
   - `__SKILL_NAME_PLACEHOLDER__` → the skill's name
   - `__SKILL_DESCRIPTION_PLACEHOLDER__` → the skill's current description
3. Write to a temp file (e.g., `/tmp/eval_review_<skill-name>.html`) and open it: `open /tmp/eval_review_<skill-name>.html`
4. The user can edit queries, toggle should-trigger, add/remove entries, then click "Export Eval Set"
5. The file downloads to `~/Downloads/eval_set.json` — check the Downloads folder for the most recent version in case there are multiple (e.g., `eval_set (1).json`)

This step matters — bad eval queries lead to bad descriptions.

### Step 3: Run the optimization loop

Tell the user: "This will take some time — I'll run the optimization loop in the background and check on it periodically."

Save the eval set to the workspace, then run in the background:

```bash
python -m scripts.run_loop \
  --eval-set <path-to-trigger-eval.json> \
  --skill-path <path-to-skill> \
  --model <model-id-powering-this-session> \
  --max-iterations 5 \
  --verbose
```

Use the model ID from your system prompt (the one powering the current session) so the triggering test matches what the user actually experiences.

While it runs, periodically tail the output to give the user updates on which iteration it's on and what the scores look like.

<!-- codex:only -->This handles the full optimization loop automatically. It splits the eval set into 60% train and 40% held-out test, evaluates the current description (running each query 3 times to get a reliable trigger rate), then calls Codex to propose improvements based on what failed. It re-evaluates each new description on both train and test, iterating up to 5 times. When it's done, it opens an HTML report in the browser showing the results per iteration and returns JSON with `best_description` — selected by test score rather than train score to avoid overfitting.
<!-- /codex:only --><!-- claude:only -->This handles the full optimization loop automatically. It splits the eval set into 60% train and 40% held-out test, evaluates the current description (running each query 3 times to get a reliable trigger rate), then calls Claude to propose improvements based on what failed. It re-evaluates each new description on both train and test, iterating up to 5 times. When it's done, it opens an HTML report in the browser showing the results per iteration and returns JSON with `best_description` — selected by test score rather than train score to avoid overfitting.
<!-- /claude:only -->
### How skill triggering works

<!-- codex:only -->Understanding the triggering mechanism helps design better eval queries. Skills appear in Codex's `available_skills` list with their name + description, and Codex decides whether to consult a skill based on that description. The important thing to know is that Codex only consults skills for tasks it can't easily handle on its own — simple, one-step queries like "read this PDF" may not trigger a skill even if the description matches perfectly, because Codex can handle them directly with basic tools. Complex, multi-step, or specialized queries reliably trigger skills when the description matches.
<!-- /codex:only --><!-- claude:only -->Understanding the triggering mechanism helps design better eval queries. Skills appear in Claude's `available_skills` list with their name + description, and Claude decides whether to consult a skill based on that description. The important thing to know is that Claude only consults skills for tasks it can't easily handle on its own — simple, one-step queries like "read this PDF" may not trigger a skill even if the description matches perfectly, because Claude can handle them directly with basic tools. Complex, multi-step, or specialized queries reliably trigger skills when the description matches.
<!-- /claude:only -->
<!-- codex:only -->This means your eval queries should be substantive enough that Codex would actually benefit from consulting a skill. Simple queries like "read file X" are poor test cases — they won't trigger skills regardless of description quality.
<!-- /codex:only --><!-- claude:only -->This means your eval queries should be substantive enough that Claude would actually benefit from consulting a skill. Simple queries like "read file X" are poor test cases — they won't trigger skills regardless of description quality.
<!-- /claude:only -->
### Step 4: Apply the result

Take `best_description` from the JSON output and update the skill's SKILL.md frontmatter. Show the user before/after and report the scores.

---

<!-- codex:only -->## Codex.ai-specific instructions
<!-- /codex:only --><!-- claude:only -->## Claude.ai-specific instructions
<!-- /claude:only -->
<!-- codex:only -->In Codex.ai, the core workflow is the same (draft → test → review → improve → repeat), but because Codex.ai doesn't have subagents, some mechanics change. Here's what to adapt:
<!-- /codex:only --><!-- claude:only -->In Claude.ai, the core workflow is the same (draft → test → review → improve → repeat), but because Claude.ai doesn't have subagents, some mechanics change. Here's what to adapt:
<!-- /claude:only -->
**Running test cases**: No subagents means no parallel execution. For each test case, read the skill's SKILL.md, then follow its instructions to accomplish the test prompt yourself. Do them one at a time. This is less rigorous than independent subagents (you wrote the skill and you're also running it, so you have full context), but it's a useful sanity check — and the human review step compensates. Skip the baseline runs — just use the skill to complete the task as requested.

<!-- codex:only -->**Reviewing results**: If you can't open a browser (e.g., Codex.ai's VM has no display, or you're on a remote server), skip the browser reviewer entirely. Instead, present results directly in the conversation. For each test case, show the prompt and the output. If the output is a file the user needs to see (like a .docx or .xlsx), save it to the filesystem and tell them where it is so they can download and inspect it. Ask for feedback inline: "How does this look? Anything you'd change?"
<!-- /codex:only --><!-- claude:only -->**Reviewing results**: If you can't open a browser (e.g., Claude.ai's VM has no display, or you're on a remote server), skip the browser reviewer entirely. Instead, present results directly in the conversation. For each test case, show the prompt and the output. If the output is a file the user needs to see (like a .docx or .xlsx), save it to the filesystem and tell them where it is so they can download and inspect it. Ask for feedback inline: "How does this look? Anything you'd change?"
<!-- /claude:only -->
**Benchmarking**: Skip the quantitative benchmarking — it relies on baseline comparisons which aren't meaningful without subagents. Focus on qualitative feedback from the user.

**The iteration loop**: Same as before — improve the skill, rerun the test cases, ask for feedback — just without the browser reviewer in the middle. You can still organize results into iteration directories on the filesystem if you have one.

<!-- codex:only -->**Description optimization**: This section requires the `Codex` CLI tool (specifically `Codex -p`) which is only available in Codex. Skip it if you're on Codex.ai.
<!-- /codex:only --><!-- claude:only -->**Description optimization**: This section requires the `claude` CLI tool (specifically `claude -p`) which is only available in Claude Code. Skip it if you're on Claude.ai.
<!-- /claude:only -->
**Blind comparison**: Requires subagents. Skip it.

<!-- codex:only -->**Packaging**: The `package_skill.py` script works anywhere with Python and a filesystem. On Codex.ai, you can run it and the user can download the resulting `.skill` file.
<!-- /codex:only --><!-- claude:only -->**Packaging**: The `package_skill.py` script works anywhere with Python and a filesystem. On Claude.ai, you can run it and the user can download the resulting `.skill` file.
<!-- /claude:only -->
**Updating an existing skill**: The user might be asking you to update an existing skill, not create a new one. In this case:
- **Preserve the original name.** Note the skill's directory name and `name` frontmatter field -- use them unchanged. E.g., if the installed skill is `research-helper`, output `research-helper.skill` (not `research-helper-v2`).
- **Copy to a writeable location before editing.** The installed skill path may be read-only. Copy to `/tmp/skill-name/`, edit there, and package from the copy.
- **If packaging manually, stage in `/tmp/` first**, then copy to the output directory -- direct writes may fail due to permissions.

---

## Cowork-Specific Instructions

If you're in Cowork, the main things to know are:

- You have subagents, so the main workflow (spawn test cases in parallel, run baselines, grade, etc.) all works. (However, if you run into severe problems with timeouts, it's OK to run the test prompts in series rather than parallel.)
- You don't have a browser or display, so when generating the eval viewer, use `--static <output_path>` to write a standalone HTML file instead of starting a server. Then proffer a link that the user can click to open the HTML in their browser.
<!-- codex:only -->- For whatever reason, the Cowork setup seems to disincline Codex from generating the eval viewer after running the tests, so just to reiterate: whether you're in Cowork or in Codex, after running tests, you should always generate the eval viewer for the human to look at examples before revising the skill yourself and trying to make corrections, using `generate_review.py` (not writing your own boutique html code). Sorry in advance but I'm gonna go all caps here: GENERATE THE EVAL VIEWER *BEFORE* evaluating inputs yourself. You want to get them in front of the human ASAP!
<!-- /codex:only --><!-- claude:only -->- For whatever reason, the Cowork setup seems to disincline Claude from generating the eval viewer after running the tests, so just to reiterate: whether you're in Cowork or in Claude Code, after running tests, you should always generate the eval viewer for the human to look at examples before revising the skill yourself and trying to make corrections, using `generate_review.py` (not writing your own boutique html code). Sorry in advance but I'm gonna go all caps here: GENERATE THE EVAL VIEWER *BEFORE* evaluating inputs yourself. You want to get them in front of the human ASAP!
<!-- /claude:only -->- Feedback works differently: since there's no running server, the viewer's "Submit All Reviews" button will download `feedback.json` as a file. You can then read it from there (you may have to request access first).
- Packaging works — `package_skill.py` just needs Python and a filesystem.
<!-- codex:only -->- Description optimization (`run_loop.py` / `run_eval.py`) should work in Cowork just fine since it uses `Codex -p` via subprocess, not a browser, but please save it until you've fully finished making the skill and the user agrees it's in good shape.
- **Updating an existing skill**: The user might be asking you to update an existing skill, not create a new one. Follow the update guidance in the Codex.ai section above.
<!-- /codex:only --><!-- claude:only -->- Description optimization (`run_loop.py` / `run_eval.py`) should work in Cowork just fine since it uses `claude -p` via subprocess, not a browser, but please save it until you've fully finished making the skill and the user agrees it's in good shape.
- **Updating an existing skill**: The user might be asking you to update an existing skill, not create a new one. Follow the update guidance in the claude.ai section above.
<!-- /claude:only -->
---

## Skill Lifecycle

Skills aren't permanent. A skill that made sense six months ago might now be redundant, superseded, or too broad. Part of maintaining a healthy skill ecosystem is knowing when to retire or merge, not just when to create.

### When to retire a skill

- It hasn't been triggered in 60+ days and the use case hasn't changed
- A newer, more capable skill now covers the same ground better
- The original problem it solved no longer exists

Retiring doesn't mean deleting. Archive the skill directory (e.g., rename to `_archived-skill-name/`) and leave a note explaining why it was retired. Future you will appreciate the context.

### When to merge skills

- Two skills are almost always invoked back-to-back in the same session
- Their scopes overlap more than 70% and the difference isn't meaningful to users
- Users are confused about which one to call

Merge by expanding the more complete skill to absorb the other's capabilities, then retire the absorbed one.

### When to split a skill

- A skill is trying to do two genuinely different things and users only ever need one of them at a time
- The SKILL.md is over 600 lines and the complexity comes from unrelated use cases, not depth in one area
- Different users invoke it for completely different purposes

### A note on scope creep

The most common lifecycle failure is gradual scope creep — each iteration adds one more thing, and eventually the skill is a grab-bag. Watch for this when improving. If you find yourself adding a new major capability to an existing skill, ask first: should this be a separate skill, or a mode within this one?

---

## Reference files

The agents/ directory contains instructions for specialized subagents. Read them when you need to spawn the relevant subagent.

- `agents/grader.md` — How to evaluate assertions against outputs
- `agents/comparator.md` — How to do blind A/B comparison between two outputs
- `agents/analyzer.md` — How to analyze why one version beat another

The references/ directory has additional documentation:
- `references/schemas.md` — JSON structures for evals.json, grading.json, etc.
- `references/skill-template.md` — Skeleton SKILL.md with all standard sections and a pre-finalize checklist. Use as a starting point for new skills.

---

Repeating one more time the core loop here for emphasis:

- Figure out what the skill is about
- Draft or edit the skill
<!-- codex:only -->- Run Codex-with-access-to-the-skill on test prompts
<!-- /codex:only --><!-- claude:only -->- Run claude-with-access-to-the-skill on test prompts
<!-- /claude:only -->- With the user, evaluate the outputs:
  - Create benchmark.json and run `eval-viewer/generate_review.py` to help the user review them
  - Run quantitative evals
- Repeat until you and the user are satisfied
- Package the final skill and return it to the user.

Please add steps to your TodoList, if you have such a thing, to make sure you don't forget. If you're in Cowork, please specifically put "Create evals JSON and run `eval-viewer/generate_review.py` so human can review test cases" in your TodoList to make sure it happens.

Good luck!
