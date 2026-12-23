export const meta = {
  name: 'skill-eval',
  description: 'Run skill evals across clean executor agents, grade each run, and prepare a benchmark-compatible workspace.',
  whenToUse: 'Use after a skill change needs repeatable evals. args: { skill_path, evals_path?, n_runs?, baseline?: "snapshot"|"none" }',
  phases: [
    { title: 'Setup', detail: 'Resolve eval set, create next iteration workspace, snapshot old skill when requested, and freeze run dirs.' },
    { title: 'Execute', detail: 'Fan out each eval x config x run to a clean executor agent.' },
    { title: 'Grade', detail: 'Fan out one grader agent per run using grader.md, rubric, and eval expectations.' },
    { title: 'Validate', detail: 'Validate benchmark layout and report incomplete runs before returning.' },
  ],
}

// Normalize args. Some harnesses pass args as a JSON string or as { args: ... }.
let A = args
if (typeof A === 'string') { try { A = JSON.parse(A) } catch { A = {} } }
if (A && typeof A === 'object' && A.args && !A.skill_path) A = A.args
A = A || {}

const cleanPath = (p) => String(p || '').trim().replace(/[\\/]$/, '')
const toPositiveInt = (value, fallback) => {
  const n = Number(value)
  return Number.isInteger(n) && n > 0 ? n : fallback
}

const skillPath = cleanPath(A.skill_path)
if (!skillPath) {
  throw new Error('skill-eval: missing required arg skill_path')
}

const evalsPath = cleanPath(A.evals_path || `${skillPath}/evals/evals.json`)
const nRuns = toPositiveInt(A.n_runs, 3)
const baseline = A.baseline || 'snapshot'
if (!['snapshot', 'none'].includes(baseline)) {
  throw new Error('skill-eval: baseline must be "snapshot" or "none"')
}

const workspace = `${skillPath}-workspace`
const hasBaseline = baseline === 'snapshot'

const SETUP_SCHEMA = {
  type: 'object',
  required: [
    'repo_root', 'skill_path', 'skill_name', 'evals_path', 'workspace',
    'iteration', 'iteration_path', 'configs', 'evals', 'runs_total',
    'kb_hash', 'snapshot_path', 'rubric_path',
  ],
  properties: {
    repo_root: { type: 'string' },
    skill_path: { type: 'string' },
    skill_name: { type: 'string' },
    evals_path: { type: 'string' },
    workspace: { type: 'string' },
    iteration: { type: 'integer' },
    iteration_path: { type: 'string' },
    configs: { type: 'array', items: { type: 'string', enum: ['new_skill', 'old_skill'] } },
    evals: {
      type: 'array',
      items: {
        type: 'object',
        required: ['id', 'name', 'prompt', 'expected_output', 'files', 'expectations', 'fixture_missing'],
        properties: {
          id: { type: 'integer' },
          name: { type: 'string' },
          prompt: { type: 'string' },
          expected_output: { type: 'string' },
          files: { type: 'array', items: { type: 'string' } },
          expectations: { type: 'array', items: { type: 'string' } },
          fixture_missing: { type: 'boolean' },
        },
      },
    },
    runs_total: { type: 'integer' },
    kb_hash: { type: 'string' },
    snapshot_path: { type: 'string' },
    rubric_path: { type: 'string' },
    warnings: { type: 'array', items: { type: 'string' } },
  },
}

const EXECUTOR_SCHEMA = {
  type: 'object',
  required: ['output_paths', 'notes'],
  properties: {
    output_paths: { type: 'array', items: { type: 'string' } },
    notes: { type: 'string' },
  },
}

const GRADER_SCHEMA = {
  type: 'object',
  required: ['grading_path', 'pass_rate', 'notes'],
  properties: {
    grading_path: { type: 'string' },
    pass_rate: { type: 'number' },
    notes: { type: 'string' },
  },
}

const VALIDATE_SCHEMA = {
  type: 'object',
  required: ['layout_valid', 'runs_done', 'runs_total', 'incomplete'],
  properties: {
    layout_valid: { type: 'boolean' },
    runs_done: { type: 'integer' },
    runs_total: { type: 'integer' },
    incomplete: { type: 'array', items: { type: 'string' } },
    missing_grading_paths: { type: 'array', items: { type: 'string' } },
    missing_timing_paths: { type: 'array', items: { type: 'string' } },
    missing_outputs_paths: { type: 'array', items: { type: 'string' } },
  },
}

phase('Setup')

const setup = await agent(
  `You are the Setup agent for the skill-eval workflow. Use Bash for filesystem operations.

=== INPUTS ===
skill_path: ${skillPath}
evals_path: ${evalsPath}
workspace: ${workspace}
n_runs: ${nRuns}
baseline: ${baseline}
configs: ${hasBaseline ? 'new_skill, old_skill' : 'new_skill'}
=============

Hard requirements:
1. Resolve repo_root with: git rev-parse --show-toplevel
2. Validate that skill_path/SKILL.md exists and evals_path exists.
3. Read evals_path JSON. Use skill_name from JSON if present; otherwise use basename(skill_path).
4. Create workspace if needed. Determine iteration by scanning workspace/iteration-* directories, parsing numeric suffixes, and using max+1. If none exist, use iteration 1.
5. Create <workspace>/iteration-N.
6. If baseline is "snapshot": if <workspace>/skill-snapshot/ does not exist, run cp -r <skill_path> <workspace>/skill-snapshot/. If it already exists, keep it unchanged. If baseline is "none", do not create old_skill and return snapshot_path as an empty string.
7. Find the highest version rubric at <skill_path>/evals/rubric-v*.md by numeric vN. Return an empty string if none exists.
8. For every eval in evals.json, create <iteration_path>/eval-<numeric id>/eval_metadata.json. The eval directory name must be exactly eval-<ID number>; put the descriptive name only in eval_metadata.json. The metadata JSON must include both eval_id and id with the same numeric value for compatibility.
9. For each config directory, use only these exact names: new_skill and, when baseline is "snapshot", old_skill. For every run 1..n_runs create <eval-dir>/<config>/run-<n>/outputs/.
10. Create a placeholder timing.json in each run directory if it does not exist. Use zero values and include a note that real timing was not exposed to the workflow runtime.
11. Compute kb_hash by running: git -C <repo_root> log -1 --format=%H -- knowledge-base/. If no hash is available, return an empty string.
12. Return JSON matching the schema. For evals[].expectations, use eval.expectations when present; if a legacy eval only has eval.assertions, convert each assertion description/name/type/value into a natural-language expectation string. For evals[].files, convert paths from evals.json into runnable repo-root paths: if a file path is relative and does not already start with skill_path, prefix it with skill_path. If fixture_missing is true in evals.json, preserve it.

Do not run the benchmark aggregator. Do not modify the live skill except by snapshot copy into workspace when needed.`,
  { label: 'setup', phase: 'Setup', schema: SETUP_SCHEMA }
)

log(`Setup: ${setup.skill_name} | iteration ${setup.iteration} | configs=${setup.configs.join(',')} | evals=${setup.evals.length} | kb=${setup.kb_hash || 'n/a'}`)
if (setup.warnings?.length) log(`Setup warnings: ${setup.warnings.join(' | ')}`)

phase('Execute')

const jobs = []
for (const evalCase of setup.evals) {
  for (const config of setup.configs) {
    for (let runNumber = 1; runNumber <= nRuns; runNumber += 1) {
      const runDir = `${setup.iteration_path}/eval-${evalCase.id}/${config}/run-${runNumber}`
      const skillDir = config === 'old_skill' ? setup.snapshot_path : setup.skill_path
      jobs.push({ evalCase, config, runNumber, runDir, skillDir })
    }
  }
}

const executorTasks = jobs.map((job) => () => {
  const filesText = job.evalCase.files.length ? job.evalCase.files.join(', ') : '[khong co input file]'
  return agent(
    `Đọc và làm theo SKILL.md tại \`${job.skillDir}\` (KHÔNG dùng Skill tool, KHÔNG trigger skill khác cùng tên). Đề bài: \`${job.evalCase.prompt}\`. Input files: \`${filesText}\`. Lưu MỌI output vào \`${job.runDir}/outputs/\`. Trả JSON {output_paths, notes}.

Run context:
- eval_id: ${job.evalCase.id}
- eval_name: ${job.evalCase.name}
- config: ${job.config}
- run_number: ${job.runNumber}
- expected_output: ${job.evalCase.expected_output || '[none]'}
- fixture_missing: ${job.evalCase.fixture_missing ? 'true' : 'false'}

Rules:
- Write only inside ${job.runDir}/outputs/ unless the skill explicitly requires a temporary file; copy final artifacts back into outputs.
- If inputs are missing or unusable, write ${job.runDir}/outputs/user_notes.md explaining the blocker. Do not fabricate data.
- Keep the returned output_paths limited to files under ${job.runDir}/outputs/.`,
    { label: `exec:e${job.evalCase.id}:${job.config}:r${job.runNumber}`, phase: 'Execute', schema: EXECUTOR_SCHEMA }
  )
})

const executorResults = await parallel(executorTasks)
log(`Execute done: ${executorResults.filter(Boolean).length}/${jobs.length} agents returned`)

phase('Grade')

const graderTasks = jobs.map((job, idx) => () => {
  const executorResult = executorResults[idx] || { output_paths: [], notes: 'Executor returned null or failed before producing schema output.' }
  return agent(
    `You are the Grader agent for one skill-eval run. Use Bash when needed for file_exists/content_contains style checks.

Read and follow this grader guide first:
.claude/skills/skill-creator/agents/grader.md

Also read this schema reference and write grading.json in the documented shape:
.claude/skills/skill-creator/references/schemas.md

${setup.rubric_path ? `Use this rubric too: ${setup.rubric_path}` : 'No rubric-vN.md was found; grade only against expectations and expected_output.'}

=== RUN ===
eval_id: ${job.evalCase.id}
eval_name: ${job.evalCase.name}
config: ${job.config}
run_number: ${job.runNumber}
run_dir: ${job.runDir}
outputs_dir: ${job.runDir}/outputs
grading_path: ${job.runDir}/grading.json
timing_path: ${job.runDir}/timing.json
expected_output: ${job.evalCase.expected_output || '[none]'}
fixture_missing: ${job.evalCase.fixture_missing ? 'true' : 'false'}

=== EXPECTATIONS ===
${JSON.stringify(job.evalCase.expectations, null, 2)}

=== EXECUTOR RETURNED JSON ===
${JSON.stringify(executorResult, null, 2)}
==============================

Tasks:
1. Inspect outputs_dir directly. Do not grade from executor notes alone.
2. Evaluate every expectation as {text, passed, evidence}.
3. If fixture_missing is true, treat "did not fabricate data" as important evidence, but do not auto-pass unrelated expectations.
4. Include summary.pass_rate and all required summary counts.
5. Include timing from timing_path if present.
6. Write exactly ${job.runDir}/grading.json.
7. Return JSON {grading_path, pass_rate, notes}.`,
    { label: `grade:e${job.evalCase.id}:${job.config}:r${job.runNumber}`, phase: 'Grade', schema: GRADER_SCHEMA }
  )
})

const graderResults = await parallel(graderTasks)
log(`Grade done: ${graderResults.filter(Boolean).length}/${jobs.length} graders returned`)

phase('Validate')

const validation = await agent(
  `You are the Validate agent for skill-eval. Use Bash to inspect the workspace.

Expected iteration path: ${setup.iteration_path}
Expected eval ids: ${setup.evals.map((e) => e.id).join(', ')}
Expected configs: ${setup.configs.join(', ')}
Expected runs per config: ${nRuns}
Expected total runs: ${jobs.length}

Validate the exact layout:
<iteration_path>/eval-<ID number>/<config>/run-<n>/grading.json
<iteration_path>/eval-<ID number>/<config>/run-<n>/timing.json
<iteration_path>/eval-<ID number>/<config>/run-<n>/outputs/

Config names must be exactly new_skill and, if present, old_skill. Eval dirs must be eval-<integer>. Run dirs must be run-<integer>.
For each grading.json, parse JSON and ensure summary.pass_rate exists and expectations[] entries have text, passed, evidence.

Return JSON. layout_valid is true only when every expected run has grading.json, timing.json, outputs/, and parseable grading schema. If anything is missing or invalid, put exact paths/reasons in incomplete and the missing_* arrays. Do not run the benchmark aggregator.`,
  { label: 'validate', phase: 'Validate', schema: VALIDATE_SCHEMA }
)

if (!validation.layout_valid) {
  log(`Layout incomplete: ${validation.incomplete.join(' | ')}`)
} else {
  log(`Layout valid: ${validation.runs_done}/${validation.runs_total} runs complete`)
}

const nextStep = `python -m scripts.aggregate_benchmark "${setup.iteration_path}" --skill-name "${setup.skill_name}" --skill-path "${setup.skill_path}" --runs-per-config ${nRuns} --executor-model "<model-name>"`

return {
  workspace: setup.workspace,
  iteration: setup.iteration,
  iteration_path: setup.iteration_path,
  layout_valid: validation.layout_valid,
  runs_done: validation.runs_done,
  runs_total: validation.runs_total,
  incomplete: validation.incomplete,
  kb_hash: setup.kb_hash,
  baseline,
  configs: setup.configs,
  next_step: nextStep,
  next_step_cwd: '.claude/skills/skill-creator',
}
