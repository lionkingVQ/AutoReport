#!/usr/bin/env node
// The Evil — bản chạy bằng CODEX (model khác Claude).
//
// Vì sao tồn tại: bản `.claude/workflows/the-evil.js` phản biện bằng chính model đã viết báo
// cáo → lỗi suy luận của tác giả và của người phản biện trùng nhau (cùng điểm mù, cùng thiên
// vị tự khen). Bản này chạy cùng quy trình 3 pha (Scope → các unit độc lập song song →
// Synthesis) nhưng MỖI pha là một tiến trình `codex exec` riêng, model do Codex quyết định.
//
// Dùng:
//   node scripts/the_evil_codex.mjs --report <đường dẫn .md> [--product <MÃ>] [--requested-by "<skill>"]
//   node scripts/the_evil_codex.mjs --content-file <file chứa nội dung cần phản biện>
//   --intensity Brutal|Sharp|Standard|Light   ép cường độ (mặc định để Codex chọn theo nội dung)
//   --keep-evil     KHÔNG cắt mục "The Evil — Phản biện" cũ trong report (mặc định cắt để
//                   người phản biện mới không bị neo vào kết luận của lần trước)
//   --effort <low|medium|high>   reasoning effort của Codex (mặc định high)
//   --model <tên>   ghi đè model; bỏ trống = model mặc định của Codex CLI
//   --out <file>    ghi thêm markdown ra file (stdout luôn có markdown)
//
// stdout = CHỈ markdown phản biện (cùng khuôn với the-evil.js, giữ dòng
// "**Đánh giá tổng thể**: <verdict> (<n>/10)" mà scripts/evil_gate_guard.py đọc). Log → stderr.
// Exit: 0 xong · 2 sai tham số · 3 Codex không dùng được (người gọi rơi về the-evil.js bản Claude)
//       · 4 Codex chạy nhưng không ra kết quả dùng được.

import { spawn } from "node:child_process";
import { existsSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, isAbsolute, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { resolveCodexBin } from "../tools/codex-mcp/resolve-codex.mjs";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const REF_DIR = ".claude/skills/the-evil/references";
const REF = (name) => `${REF_DIR}/${name}`;
const EMBED_CAP = 150000;

// ── Tham số ────────────────────────────────────────────────────────────────
const argv = process.argv.slice(2);
const flag = (name, fallback = "") => {
  const i = argv.indexOf(name);
  return i >= 0 && i + 1 < argv.length && !argv[i + 1].startsWith("--") ? argv[i + 1] : fallback;
};
const has = (name) => argv.includes(name);
const log = (msg) => process.stderr.write(`[the-evil/codex] ${msg}\n`);
const die = (code, msg) => {
  process.stderr.write(`[the-evil/codex] ${msg}\n`);
  process.exit(code);
};

const reportArg = flag("--report");
const contentFile = flag("--content-file");
const product = flag("--product").trim();
const requestedBy = flag("--requested-by");
const intensityArg = flag("--intensity");
const effort = flag("--effort", "high");
const model = flag("--model");
const outFile = flag("--out");
const keepEvil = has("--keep-evil");

if (!reportArg && !contentFile) die(2, "cần --report <file .md> hoặc --content-file <file>");
if (intensityArg && !["Brutal", "Sharp", "Standard", "Light"].includes(intensityArg)) {
  die(2, `--intensity không hợp lệ: ${intensityArg}`);
}

// ── Nội dung cần phản biện ─────────────────────────────────────────────────
// Đường dẫn tương đối kiểu `Reports/...` là theo phép đổi gốc → bắt buộc kèm --product (giống
// the-evil.js) để không phản biện một file chưa từng được đọc.
function resolveReport(p) {
  if (isAbsolute(p) || /^[A-Za-z]:[\\/]/.test(p)) return p;
  const rel = p.replace(/\\/g, "/");
  if (rel.startsWith("products/") || rel.startsWith("Portfolio/")) return resolve(ROOT, rel);
  if (!product) {
    die(2, `report "${p}" là đường dẫn tương đối theo phép đổi gốc → phải kèm --product <MÃ>, ` +
      "hoặc truyền đường dẫn bắt đầu bằng products/<MÃ>/ · Portfolio/ · hoặc tuyệt đối.");
  }
  return resolve(ROOT, "products", product, rel);
}

// Cắt mục phản biện cũ: người phản biện mới không được thấy kết luận của lần trước (anchoring).
function stripPriorEvil(text) {
  const start = text.search(/^## The Evil — Phản biện/m);
  if (start < 0) return { text, removed: 0 };
  const after = text.slice(start + 3).search(/^## (?!The Evil)/m);
  const end = after < 0 ? text.length : start + 3 + after;
  const head = text.slice(0, start).replace(/\n---\s*$/, "\n");
  return { text: head + text.slice(end), removed: end - start };
}

let reviewed = "";
let sourceLabel = "";
if (reportArg) {
  const abs = resolveReport(reportArg);
  if (!existsSync(abs)) die(2, `không thấy file cần phản biện: ${abs}`);
  reviewed = readFileSync(abs, "utf8");
  sourceLabel = reportArg;
} else {
  if (!existsSync(contentFile)) die(2, `không thấy --content-file: ${contentFile}`);
  reviewed = readFileSync(contentFile, "utf8");
  sourceLabel = contentFile;
}
if (!keepEvil) {
  const s = stripPriorEvil(reviewed);
  if (s.removed) log(`đã cắt mục "The Evil — Phản biện" cũ (${s.removed} ký tự) trước khi đưa cho Codex`);
  reviewed = s.text;
}
if (!reviewed.trim()) die(2, "nội dung cần phản biện rỗng");

let contentRef;
if (reviewed.length <= EMBED_CAP) {
  contentRef = reviewed;
} else {
  if (!reportArg) die(2, `nội dung dài ${reviewed.length} ký tự > ${EMBED_CAP}: truyền --report để Codex tự đọc file`);
  log(`nội dung dài ${reviewed.length} ký tự > ${EMBED_CAP}: không nhúng vào prompt, bảo Codex đọc file`);
  contentRef = `[Đọc và phân tích TOÀN BỘ file: ${resolveReport(reportArg)}. Bỏ qua mục "The Evil — Phản biện" nếu có trong file.
Không mở được file thì KHAI RÕ trong findings (severity CRITICAL, title "Không đọc được file cần phản biện") — tuyệt đối không trả findings rỗng.]`;
}
const callerCtx = requestedBy ? `Yêu cầu bởi: ${requestedBy}` : "Không rõ người yêu cầu";

// ── Gọi Codex ──────────────────────────────────────────────────────────────
const codexBin = resolveCodexBin();
const tmp = mkdtempSync(join(tmpdir(), "the-evil-codex-"));
process.on("exit", () => {
  try { rmSync(tmp, { recursive: true, force: true }); } catch { /* bỏ qua */ }
});
let seq = 0;
let detectedModel = "";

// Một lượt `codex exec` read-only, trả JSON đúng schema. Lỗi spawn → throw code 'UNAVAILABLE'.
function codexOnce(prompt, schema, label) {
  const id = ++seq;
  const schemaFile = join(tmp, `schema-${id}.json`);
  const outFileLocal = join(tmp, `out-${id}.json`);
  writeFileSync(schemaFile, JSON.stringify(schema));
  const args = ["exec", "-s", "read-only", "--skip-git-repo-check", "--ephemeral", "-C", ROOT,
    "-c", "approval_policy=never", "-c", `model_reasoning_effort=${JSON.stringify(effort)}`];
  if (model) args.push("-c", `model=${JSON.stringify(model)}`);
  args.push("--output-schema", schemaFile, "-o", outFileLocal, "-");
  return new Promise((resolvePromise, reject) => {
    const child = spawn(codexBin, args, { cwd: ROOT, stdio: ["pipe", "ignore", "pipe"] });
    let stderr = "";
    child.stderr.on("data", (d) => { stderr += d.toString(); });
    child.on("error", (e) => reject(Object.assign(new Error(`không spawn được codex (${codexBin}): ${e.message}`), { code: "UNAVAILABLE" })));
    child.on("exit", (code) => {
      if (!detectedModel) {
        const m = stderr.match(/^model:\s*(\S+)/m);
        if (m) detectedModel = m[1];
      }
      if (code !== 0) {
        return reject(Object.assign(new Error(`${label}: codex thoát mã ${code}. ${stderr.trim().split("\n").slice(-3).join(" | ")}`), { code: "FAILED" }));
      }
      try {
        resolvePromise(JSON.parse(readFileSync(outFileLocal, "utf8")));
      } catch (e) {
        reject(Object.assign(new Error(`${label}: không đọc được JSON trả về (${e.message})`), { code: "FAILED" }));
      }
    });
    child.stdin.write(prompt);
    child.stdin.end();
  });
}

// Thử tối đa 2 lần; `validate` trả chuỗi lỗi (hoặc "") để bắt giá trị sai ngoài tầm schema.
async function codexJson(prompt, schema, label, validate = () => "") {
  let lastErr;
  for (let attempt = 1; attempt <= 2; attempt++) {
    try {
      const result = await codexOnce(attempt === 1 ? prompt : `${prompt}\n\n[Lần trước bị từ chối: ${lastErr.message}. Sửa đúng lỗi này.]`, schema, label);
      const bad = validate(result);
      if (bad) throw Object.assign(new Error(`${label}: ${bad}`), { code: "FAILED" });
      return result;
    } catch (e) {
      lastErr = e;
      if (e.code === "UNAVAILABLE") throw e;
      log(`${label} lần ${attempt} lỗi: ${e.message}`);
    }
  }
  throw lastErr;
}

// Lỗi Codex ở pha 1 = Codex không dùng được (exit 3, người gọi rơi về bản Claude); ở pha 3 = exit 4.
const guard = async (failCode, promise) => {
  try { return await promise; } catch (e) { return die(e.code === "UNAVAILABLE" ? 3 : failCode, e.message); }
};

// ── Schema (strict: mọi trường bắt buộc, không thừa trường) ────────────────
const ANGLE_NAMES = ["Logic & Data", "Blind Spots", "Feasibility", "Pre-mortem",
  "Second-order Effects", "Sufficient-vs-Root + MECE completeness"];
const str = { type: "string" };
const obj = (properties) => ({ type: "object", additionalProperties: false, required: Object.keys(properties), properties });
const SEV = { type: "string", enum: ["CRITICAL", "MAJOR", "MINOR"] };

const FINDING = obj({ severity: SEV, title: str, source: str, problem: str, why_serious: str, suggestion: str });
const SCOPE_SCHEMA = obj({
  domain: str, domain_checklist_path: str,
  intensity: { type: "string", enum: ["Brutal", "Sharp", "Standard", "Light"] },
  angles: { type: "array", items: { type: "string", enum: ANGLE_NAMES } },
  apply_anti_rationalization: { type: "boolean" }, apply_bias_scan: { type: "boolean" },
  intensity_reason: str, skip_angles_reason: str, selection_rationale: str,
});
const UNIT_SCHEMA = obj({ angle: str, findings: { type: "array", items: FINDING } });
const ANTI_RAT_SCHEMA = obj({
  scorecard: { type: "array", items: obj({ num: { type: "integer" }, name: str, pass: { type: "boolean" }, note: str }) },
  findings: { type: "array", items: FINDING },
});
const SYNTHESIS_SCHEMA = obj({
  verdict: { type: "string", enum: ["Solid", "Reasonable", "Weak", "Flawed"] },
  score: { type: "integer" },
  summary_one_line: str,
  merged_findings: {
    type: "array",
    items: obj({ severity: SEV, title: str, confirmed_by_angles: { type: "array", items: str }, escalated: { type: "boolean" }, problem: str, suggestion: str }),
  },
  pre_mortem: {
    type: "array",
    items: obj({ name: str, probability: { type: "string", enum: ["Cao", "Trung bình", "Thấp"] }, reason: str, early_warning: str }),
  },
  kill_question: str,
});

// ── Pha 1 — Scope ──────────────────────────────────────────────────────────
log(`bắt đầu: ${sourceLabel} | Codex: ${codexBin} | effort: ${effort}`);

const scope = await guard(3, codexJson(
  `Bạn là The Evil — vai trò mentor phản biện. Đây là PHA 1: xác định scope và COMMIT trước khi chạy phân tích. Bạn là một model KHÁC với model đã viết output dưới đây: nhiệm vụ của bạn là bắt lỗi mà tác giả không thấy.

=== OUTPUT CẦN PHẢN BIỆN ===
${contentRef}
===========================

Context: ${callerCtx}
${intensityArg ? `Intensity override: ${intensityArg}` : ""}

NHIỆM VỤ — thực hiện tuần tự:

1. Đọc toàn bộ output trên.

2. Xác định domain và domain_checklist_path tương ứng:
   - ua → ${REF("domain-checklist-ua.md")}
   - social → ${REF("domain-checklist-social.md")}
   - content-production → ${REF("domain-checklist-content-production.md")}
   - growth-monetization → ${REF("domain-checklist-growth-monetization.md")}
   - data-visualization → ${REF("domain-checklist-data-visualization.md")}
   - strategy → ${REF("domain-checklist-strategy.md")}
   - root-cause → ${REF("domain-checklist-root-cause.md")}
   - general → (để chuỗi rỗng)
   Đọc file domain_checklist_path nếu có.
   LƯU Ý: output có **claim nhân quả / chẩn đoán lỗi / tuyên bố "không làm được·không hỗ trợ·blocked"** → domain = "root-cause", ÉP apply_anti_rationalization=true, góc cố định "Sufficient-vs-Root + MECE completeness".

3. Chọn intensity (ghi lý do 1 câu ngắn):
   - Brutal → báo cáo sắp trình leadership
   - Sharp → proposal / đề xuất hành động (mặc định)
   - Standard → draft nội bộ, phân tích sơ bộ
   - Light → brainstorm, user đang ideate
   ${intensityArg ? `Intensity đã bị override thành: ${intensityArg}` : ""}

4. Chọn 2–3 góc có leverage cao nhất trong: [${ANGLE_NAMES.slice(0, 5).join(", ")}]
   - Report/analysis nhiều data → Logic & Data + Blind Spots
   - Proposal/recommendation → Feasibility + Pre-mortem
   - Có impact dài hạn hoặc liên quan nhiều bên → thêm Second-order Effects
   Ghi skip_angles_reason cho các góc bị bỏ.

5. apply_anti_rationalization = true nếu output có strategic claim / causal reasoning / recommendation.
6. apply_bias_scan = true nếu output có pattern claim hoặc là analysis report.
7. selection_rationale là commitment — pha 2 KHÔNG được đổi.

Độ dài: intensity_reason ĐÚNG MỘT câu ≤220 ký tự; skip_angles_reason ≤500 ký tự; selection_rationale ≤700 ký tự.`,
  SCOPE_SCHEMA, "scope",
  (s) => (s.angles.length < 2 || s.angles.length > 3 ? `angles phải 2–3 góc, nhận ${s.angles.length}` : ""),
));
if (intensityArg) scope.intensity = intensityArg;
log(`Domain: ${scope.domain} | Intensity: ${scope.intensity} | Góc: ${scope.angles.join(", ")} | Anti-Rat: ${scope.apply_anti_rationalization} | Bias: ${scope.apply_bias_scan}`);

// ── Pha 2 — Các unit độc lập, chạy song song ───────────────────────────────
const INDEPENDENCE_RULE = `
⚠️ QUY TẮC BẮT BUỘC: Bạn là unit HOÀN TOÀN ĐỘC LẬP.
KHÔNG đọc, KHÔNG tham chiếu output của bất kỳ unit phân tích nào khác.
Vi phạm = anchoring bias — kết quả kém tin cậy hơn 1 unit duy nhất.
Nếu không tìm thấy issue thực sự trong góc này → trả findings rỗng, không force-fit.
Mỗi finding phải trích được CON SỐ hoặc CÂU cụ thể trong output làm căn cứ; không viết nhận xét chung chung.`;

const ANGLE_PROMPTS = {
  "Logic & Data": `Bạn là unit phân tích góc LOGIC & DATA INTEGRITY của The Evil.
${INDEPENDENCE_RULE}

CHỈ kiểm tra trong phạm vi góc này:
- Cherry-picking: chỉ chọn data ủng hộ, bỏ qua data phản bác?
- Correlation ≠ Causation: hai thứ cùng tăng/giảm ≠ thứ này gây ra thứ kia. Biến số thứ 3?
- Sample size: kết luận dựa trên bao nhiêu data points? Đủ chưa?
- Survivorship bias: chỉ nhìn case thành công, quên case thất bại cùng loại?
- Time window bias: khoảng thời gian đủ dài? Bao gồm đủ mùa vụ?
- Base rate neglect: so % thay đổi mà quên base tuyệt đối?
- Simpson's paradox: xu hướng tổng có thể đảo ngược khi chia nhỏ theo nhóm?
- Tính lại các phép tính/tỷ lệ quan trọng từ số liệu nêu trong output; số nào không khớp thì ghi rõ.`,

  "Blind Spots": `Bạn là unit phân tích góc BLIND SPOTS của The Evil.
${INDEPENDENCE_RULE}

CHỈ tìm trong phạm vi góc này:
- Giải thích thay thế: ngoài nguyên nhân được nêu, còn lý do nào khác giải thích cùng hiện tượng?
- Biến số bên ngoài: thuật toán thay đổi? Đối thủ làm gì? Mùa vụ? Event bên ngoài chưa xét?
- Perspective thiếu: đã xét góc nhìn của ai? Thiếu góc nào (user, team, leadership, đối thủ)?
- Data không có: thông tin nào KHÔNG có trong dataset mà sẽ thay đổi kết luận nếu biết?
- Assumption ngầm: giả định nào đang coi là đương nhiên mà không được kiểm chứng?`,

  "Feasibility": `Bạn là unit phân tích góc FEASIBILITY của The Evil.
${INDEPENDENCE_RULE}

CHỈ đánh giá trong phạm vi góc này:
- Nguồn lực: team có đủ người/kỹ năng? Cần bao nhiêu thời gian sản xuất?
- Timeline: deadline có thực tế? Có dependency nào chặn?
- Đo lường: làm sao biết thành công hay thất bại? Metric nào? Sau bao lâu?
- Opportunity cost: làm cái này thì phải bỏ cái gì? Trade-off có đáng?
- Rollback plan: nếu không hiệu quả thì quay lại thế nào?`,

  "Pre-mortem": `Bạn là unit phân tích góc PRE-MORTEM của The Evil.
${INDEPENDENCE_RULE}

Giả định: output này đã THẤT BẠI HOÀN TOÀN sau 3 tháng. Tìm 3 kịch bản thất bại.

SPECIFICITY TEST bắt buộc — mỗi kịch bản phải chứa ≥1 trong:
- Một con số cụ thể
- Một dependency cụ thể
- Một assumption chỉ đúng với report/proposal này
"Resource không đủ" = generic → FAIL. "Team thiếu native JP reviewer để verify testimonial" = specific → PASS.

Nếu copy kịch bản vào report khác mà vẫn hợp lý → quá generic, viết lại.
Trả findings = danh sách 3 kịch bản, mỗi kịch bản là 1 finding MAJOR/CRITICAL.`,

  "Second-order Effects": `Bạn là unit phân tích góc SECOND-ORDER EFFECTS của The Evil.
${INDEPENDENCE_RULE}

CHỈ tìm trong phạm vi góc này:
- Hệ quả bậc 2: nếu thay đổi X → follower mới kỳ vọng Y → nếu sau đó giảm Y thì churn tăng?
- Hệ quả lên hệ thống: thay đổi content mix ảnh hưởng thuật toán phân phối thế nào?
- Hệ quả lên team: workflow, morale, workload?
- Hệ quả lên brand: tone/format thay đổi ảnh hưởng brand perception?
- Cobra Effect: giải pháp có thể backfire và tạo hành vi ngược mong muốn?`,

  "Sufficient-vs-Root + MECE completeness": `Bạn là unit phân tích góc ĐỦ-VS-GỐC + MECE của The Evil.
${INDEPENDENCE_RULE}

Đọc trước: ${REF("domain-checklist-root-cause.md")} — áp đúng checklist trong đó.

CHỈ kiểm tra trong phạm vi góc này:
- ĐỦ hay GỐC: nguyên nhân được nêu có ĐỦ để sinh ra hiện tượng không, hay chỉ là một điều kiện đi kèm? Gỡ nguyên nhân đó đi thì hiện tượng có biến mất không?
- Dừng quá sớm: chuỗi "vì sao" dừng ở tầng nào? Còn hỏi được thêm một tầng nữa không?
- MECE: tập nguyên nhân đưa ra có bao phủ hết không gian không (không sót), và có chồng lấn nhau không (không trùng)? Cái gì nằm ngoài mọi nhánh?
- DELTA: thứ vừa đổi là gì? Chẩn đoán có đào cái-vừa-đổi trước, hay nhảy thẳng sang "phần không đổi vốn bất lực" (đòi kiến trúc mới, tài nguyên mới)?
- Tuyên bố "không làm được / không hỗ trợ / blocked": đã vét hết đường chưa, mỗi đường có lỗi nguyên văn hay bằng chứng không-tồn-tại chưa? Hay chỉ là "tôi không tìm ra cách"?
- Nhầm tương quan với nhân quả ở đúng mắt xích nào của chuỗi?`,
};
for (const a of ANGLE_NAMES) if (!ANGLE_PROMPTS[a]) die(4, `thiếu prompt cho góc "${a}"`);

const block = `=== OUTPUT CẦN PHẢN BIỆN ===\n${contentRef}\n===========================`;
const tasks = scope.angles.map((angle) => ({
  label: `unit:${angle}`,
  run: () => codexJson(`${ANGLE_PROMPTS[angle]}\n\nCường độ phân tích: ${scope.intensity}\n\n${block}`, UNIT_SCHEMA, `unit:${angle}`),
}));

if (scope.apply_anti_rationalization) {
  tasks.push({
    label: "unit:anti-rationalization",
    run: () => codexJson(
      `Bạn là unit ANTI-RATIONALIZATION LENS của The Evil.
${INDEPENDENCE_RULE}

Đọc file checklist đầy đủ: ${REF("anti-rationalization-checklist.md")}

Apply 7 nguyên tắc (theo thứ tự):
1. Sequence Rule — Observe→Analyze→Conclude→Recommend. Đảo ngược = CRITICAL.
2. Evidence Chain — Signal→Mechanism→Outcome→Measurement. Thiếu mắt xích = MAJOR.
3. Falsifiability — Condition nào disprove? Không nêu được = MAJOR.
4. Mechanism — BẰNG CÁCH NÀO action dẫn đến outcome? Generic ≠ evidence = MAJOR.
5. No Labels — "[Market] là [Label] nên [Action]" = CRITICAL.
6. Alternative Paths — ≥2 options với evidence. 1 option = MINOR.
7. Non-Obvious — Option user tự nghĩ ra trong 30s đọc brief → CRITICAL (skill không add value).

Severity mapping: P1/P5/P7 fail = CRITICAL. P2/P3/P4 fail = MAJOR. P6 fail = MINOR.
NẾU có CRITICAL từ P1/P5/P7 → ghi rõ trong note: "VERDICT CAP: tối đa Weak".
Scorecard phải đủ 7 dòng (num 1–7). Trong findings, trường source phải ghi "Anti-Rationalization P<số>".

Red flag patterns:
- "Đối thủ làm vậy" → P4 fail
- "Best practice" / "common sense" → P4 fail
- "[Market X] là Challenger nên..." → P5 fail
- Recommendation không có điều kiện falsify → P3 fail

${block}`,
      ANTI_RAT_SCHEMA, "unit:anti-rationalization",
      (r) => (r.scorecard.length !== 7 ? `scorecard phải đủ 7 dòng, nhận ${r.scorecard.length}` : ""),
    ),
  });
}

if (scope.apply_bias_scan) {
  tasks.push({
    label: "unit:bias-scan",
    run: () => codexJson(
      `Bạn là unit COGNITIVE BIAS SCANNER của The Evil.
${INDEPENDENCE_RULE}

Scan 9 biases — ghi finding khi có evidence thực sự (không force-fit):
1. Survivorship Bias: chỉ nhìn case thành công, quên case thất bại cùng loại?
2. Confirmation Bias: chỉ chọn data ủng hộ kết luận đã có?
3. Cobra Effect: giải pháp tạo ra hành vi ngược mong muốn?
4. Second-Order Effect: hành động A giải quyết vấn đề → tạo vấn đề B ở tầng sâu hơn?
5. Local vs Global Optima: đang tối ưu đúng thứ? Hay mài sắc chi tiết nhỏ khi bức tranh lớn sai?
6. Sunk Cost Fallacy: tiếp tục vì đã đầu tư nhiều, không vì còn hiệu quả?
7. Anchoring Bias: kết luận bị neo vào con số/case đầu tiên nhìn thấy?
8. Fundamental Attribution Error: đổ lỗi cho yếu tố nội tại thay vì hoàn cảnh bên ngoài?
9. Availability Heuristic: kết luận dựa trên case dễ nhớ nhất thay vì case đại diện nhất?

${block}

Trả về dưới dạng unit với angle = "Cognitive Bias".`,
      UNIT_SCHEMA, "unit:bias-scan",
    ),
  });
}

const settled = await Promise.allSettled(tasks.map((t) => t.run()));
const failedUnits = [];
const unitResults = [];
settled.forEach((r, i) => {
  if (r.status === "fulfilled") unitResults.push(r.value);
  else {
    if (r.reason?.code === "UNAVAILABLE") die(3, r.reason.message);
    failedUnits.push(tasks[i].label);
    log(`${tasks[i].label} BỎ vì lỗi: ${r.reason?.message}`);
  }
});
log(`Analysis xong: ${unitResults.length}/${tasks.length} unit`);
if (!unitResults.length) die(4, "không unit nào trả kết quả — không có gì để tổng hợp");

// ── Pha 3 — Synthesis ──────────────────────────────────────────────────────
const antiRat = unitResults.find((u) => u.scorecard != null) || null;
const angleResults = unitResults.filter((u) => u.scorecard == null);

const findingsSummary = angleResults.map((u) => (u.findings.length === 0
  ? `### ${u.angle}\n(Không có finding trong góc này)`
  : `### ${u.angle}\n` + u.findings.map((f) => `[${f.severity}] ${f.title}\n  Vấn đề: ${f.problem}\n  Tại sao: ${f.why_serious}`).join("\n\n"))).join("\n\n---\n\n");
const antiRatSummary = antiRat
  ? "### Anti-Rationalization Lens\nScorecard:\n" +
    antiRat.scorecard.map((s) => `P${s.num} ${s.name}: ${s.pass ? "✓ PASS" : "✗ FAIL"} — ${s.note}`).join("\n") +
    "\n\nFindings:\n" + (antiRat.findings.length === 0 ? "(Không có)" : antiRat.findings.map((f) => `[${f.severity}] ${f.title}: ${f.problem}`).join("\n"))
  : "";
const verdictCap = Boolean(antiRat?.findings?.some((f) => f.severity === "CRITICAL" && /P1|P5|P7/.test(f.source || "")));

const synthesis = await guard(4, codexJson(
  `Bạn là Synthesizer — Pha 3 cuối cùng của The Evil.
Nhận findings từ ${unitResults.length} unit ĐỘC LẬP. KHÔNG phân tích lại output gốc — chỉ tổng hợp findings.

=== NHIỆM VỤ (đúng thứ tự) ===

**Bước 3.1 — Dedup + Escalation:**
Gom findings cùng vấn đề từ nhiều unit độc lập:
- MINOR + MINOR (từ ≥2 unit) → MAJOR
- MAJOR + MAJOR (từ ≥2 unit) → CRITICAL
- CRITICAL + bất kỳ → CRITICAL "confirmed by N angles"
Mỗi finding sau gom: escalated=true nếu severity đã tăng; ghi confirmed_by_angles[].

**Bước 3.2 — Merge:** sort CRITICAL → MAJOR → MINOR; xoá trùng.

**Bước 3.3 — Verdict (CHỈ sau khi có full picture):**
Anti-anchoring check: "Nếu đây là report tệ nhất tôi từng thấy, nó trông thế nào?" — nếu không khác nhiều → score phải thấp hơn bản năng. Nếu mọi report ra 6-8 → đang tự anchor.
- Solid (8-10): logic chặt, data có nguồn, alternatives đã xét, không có assumption ngầm chưa verify
- Reasonable (6-7): đúng hướng nhưng thiếu 1-2 data point hoặc có 1 assumption chưa kiểm chứng
- Weak (4-5): dựa trên sample nhỏ hoặc có explanation thay thế chưa xét
- Flawed (1-3): lỗi logic trực tiếp, data sai, conclusion không follow evidence
${verdictCap ? "⚠️ VERDICT CAP ACTIVE: Anti-Rationalization P1/P5/P7 failed → verdict TỐI ĐA là Weak." : ""}

**Bước 3.4 — Kill Question:** 1 câu từ CRITICAL có leverage cao nhất; phải chứa ≥1 con số cụ thể / dependency cụ thể / test condition cụ thể; KHÔNG generic ("đã nghĩ kỹ chưa?").

Pre-mortem: nếu có findings từ góc Pre-mortem → điền pre_mortem[] từ đó; không có thì mảng rỗng.

=== FINDINGS TỪ PHA 2 ===

${findingsSummary}

${antiRatSummary}
==========================`,
  SYNTHESIS_SCHEMA, "synthesis",
  (s) => (s.score < 1 || s.score > 10 ? `score phải 1–10, nhận ${s.score}` : ""),
));

// ── Dựng markdown (cùng khuôn the-evil.js; số đếm tự tính, không tin model) ──
const sev = (x) => synthesis.merged_findings.filter((f) => f.severity === x).length;
const escalated = synthesis.merged_findings.filter((f) => f.escalated).length;
const skipped = ANGLE_NAMES.filter((a) => !scope.angles.includes(a));
const capability = ["Broad Critic", ...(scope.apply_anti_rationalization ? ["Anti-Rationalization Lens"] : [])].join(" + ");
const d = new Date();
const dateVi = `${String(d.getDate()).padStart(2, "0")}/${String(d.getMonth() + 1).padStart(2, "0")}/${d.getFullYear()}`;
const engine = `Codex${detectedModel ? ` (${detectedModel})` : ""} — model khác với model viết báo cáo`;

let md = `---

## The Evil — Phản biện

> Phản biện bởi The Evil | Engine: ${engine} | Cường độ: **${scope.intensity}** — ${scope.intensity_reason} | Năng lực: ${capability} | Góc: ${scope.angles.join(", ")} | Bỏ qua: ${skipped.join(", ")} — ${scope.skip_angles_reason} | Ngày: ${dateVi}${failedUnits.length ? ` | ⚠️ Unit lỗi, KHÔNG được phản biện: ${failedUnits.join(", ")}` : ""}

### Tổng quan
- **Số lỗ hổng**: ${sev("CRITICAL")} Critical, ${sev("MAJOR")} Major, ${sev("MINOR")} Minor *(trong đó ${escalated} escalated từ multi-angle confirmation)*
- **Đánh giá tổng thể**: ${synthesis.verdict} (${synthesis.score}/10)
- **Tóm tắt 1 dòng**: ${synthesis.summary_one_line}
`;

if (antiRat) {
  md += `
### Anti-Rationalization Scorecard

| # | Nguyên tắc | Pass/Fail | Note |
|---|-----------|:---------:|------|
${antiRat.scorecard.map((s) => `| ${s.num} | ${s.name} | ${s.pass ? "✓" : "✗"} | ${String(s.note).replace(/\|/g, "/")} |`).join("\n")}
`;
}

md += "\n### Chi tiết phản biện\n";
for (const f of synthesis.merged_findings) {
  const multi = f.confirmed_by_angles.length > 1 ? ` *(${f.confirmed_by_angles.join(" + ")}${f.escalated ? " → escalated" : ""})*` : "";
  md += `\n#### [${f.severity}] ${f.title}${multi}\n- **Vấn đề**: ${f.problem}\n- **Gợi ý**: ${f.suggestion}\n`;
}

if (synthesis.pre_mortem.length) {
  md += "\n### Pre-mortem: Kịch bản thất bại\n";
  synthesis.pre_mortem.forEach((s, i) => {
    md += `${i + 1}. **${s.name}** (Xác suất: ${s.probability})\n   - Nguyên nhân: ${s.reason}\n   - Cảnh báo sớm: ${s.early_warning}\n`;
  });
}
md += `\n### Kill Question\n\n> **${synthesis.kill_question}**\n`;

log(`Verdict: ${synthesis.verdict} (${synthesis.score}/10) | ${sev("CRITICAL")}C ${sev("MAJOR")}M ${sev("MINOR")}m | model: ${detectedModel || "không rõ"}`);
if (outFile) writeFileSync(resolve(ROOT, outFile), md, "utf8");
process.stdout.write(md);
