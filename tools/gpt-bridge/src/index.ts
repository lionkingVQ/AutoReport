import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
} from "@modelcontextprotocol/sdk/types.js";
import { spawn } from "node:child_process";
import { readFileSync } from "node:fs";
import { join, resolve } from "node:path";

// gpt-bridge — Claude gọi GPT (Codex model). Hai mode:
//   • cli (mặc định): spawn `codex exec` qua Codex CLI + OAuth ChatGPT (hoặc 1 API key
//     đã nạp bằng `codex login --with-api-key`). Miễn phí với subscription, KHÔNG cần key.
//   • apikey-pool: nếu có GPT_BRIDGE_API_KEYS (nhiều key) hoặc OPENAI_API_KEY → gọi thẳng
//     OpenAI API, xoay vòng key + failover khi gặp 429/quota/401/5xx.
// Chọn mode: GPT_BRIDGE_MODE=cli|apikey ép thủ công; mặc định auto (có key → apikey).
// Caller chọn model/effort linh hoạt per-call: arg `model`, `effort`, hoặc shortcut `tier`.
// __dirname do esbuild banner cung cấp lúc bundle (server.mjs nằm ở tools/gpt-bridge/).

const PROJECT_ROOT = resolve(__dirname, "../..");
const MAX_LOG_BYTES = 5 * 1024 * 1024;

// Shortcut tier → model + effort. fast = rẻ/nhanh, deep = mạnh nhất cho task khó.
// Mỗi mode dùng model id riêng (cli = Codex slug, api = OpenAI API id).
const TIERS: Record<string, { cliModel: string; apiModel: string; effort: string }> = {
  fast: { cliModel: "gpt-5.4-mini", apiModel: "gpt-4o-mini", effort: "low" },
  deep: { cliModel: "gpt-5.5", apiModel: "gpt-4o", effort: "xhigh" },
};

type CallOpts = { model?: string; effort?: string; tier?: string };

function resolveTier(tier?: string) {
  if (!tier) return undefined;
  return TIERS[tier.trim().toLowerCase()];
}

// ───────────────────────── Auth / mode resolution ─────────────────────────

function getApiKeys(): string[] {
  const multi = process.env.GPT_BRIDGE_API_KEYS?.trim();
  if (multi) return multi.split(/[,\s]+/).map((s) => s.trim()).filter(Boolean);
  const single = process.env.OPENAI_API_KEY?.trim();
  return single ? [single] : [];
}

function useApiMode(): boolean {
  const forced = process.env.GPT_BRIDGE_MODE?.trim().toLowerCase();
  if (forced === "apikey") return true;
  if (forced === "cli") return false;
  return getApiKeys().length > 0; // auto: có key → dùng API
}

// ───────────────────────── CLI mode (Codex CLI) ─────────────────────────

// Lệnh gọi Codex. CODEX_BIN (binary trực tiếp) ưu tiên nếu set; nếu không → `npx
// @openai/codex` (path binary hardcode dễ stale khi Codex update; npx luôn resolve đúng).
function codexInvocation(): { cmd: string; base: string[]; shell: boolean } {
  const bin = process.env.CODEX_BIN?.trim();
  if (bin) return { cmd: bin, base: [], shell: false };
  // Windows: spawn `npx.cmd` BẮT BUỘC shell:true (Node ≥18.20.2 chặn spawn .cmd trực tiếp → EINVAL).
  const win = process.platform === "win32";
  return { cmd: win ? "npx.cmd" : "npx", base: ["--yes", "@openai/codex"], shell: win };
}

// Chống injection khi shell:true: model/effort chỉ cho ký tự an toàn (đi vào argv).
const SAFE_ARG = /^[\w.\-:]+$/;
function safeArg(v: string | undefined, label: string): string | undefined {
  const t = v?.trim();
  if (!t) return undefined;
  if (!SAFE_ARG.test(t)) throw new Error(`Giá trị ${label} không hợp lệ: ${t}`);
  return t;
}

// Xoá biến môi trường OpenAI API khi chạy CLI để ép Codex dùng auth.json (OAuth/apikey login).
function cleanEnvironment(): NodeJS.ProcessEnv {
  const env = { ...process.env };
  delete env.OPENAI_API_KEY;
  delete env.OPENAI_BASE_URL;
  return env;
}

// Model CLI mặc định đọc từ .codex/config.toml (id nội bộ Codex, vd gpt-5.5).
function getCliModel(): string {
  try {
    const cfg = readFileSync(join(PROJECT_ROOT, ".codex/config.toml"), "utf-8");
    const match = cfg.match(/^model\s*=\s*"([^"]+)"/m);
    if (match) return match[1];
  } catch {
    // dùng default Codex nếu không đọc được
  }
  return "";
}

const cliDefaultModel = getCliModel();

type CommandResult = { code: number; stdout: string; stderr: string };

function runCodex(
  args: string[],
  options: { stdin: string; timeoutMs?: number },
): Promise<CommandResult> {
  const { cmd, base, shell } = codexInvocation();
  return new Promise((resolvePromise, reject) => {
    const child = spawn(cmd, [...base, ...args], {
      cwd: PROJECT_ROOT,
      env: cleanEnvironment(),
      windowsHide: true,
      shell,
      stdio: ["pipe", "pipe", "pipe"],
    });
    let stdout = "";
    let stderr = "";
    let logBytes = 0;
    let timedOut = false;
    const timeout = setTimeout(() => {
      timedOut = true;
      child.kill();
    }, options.timeoutMs ?? 5 * 60 * 1000);

    const append = (target: "stdout" | "stderr", chunk: Buffer) => {
      logBytes += chunk.length;
      if (logBytes > MAX_LOG_BYTES) {
        child.kill();
        reject(new Error("Codex output exceeded the 5 MB safety limit."));
        return;
      }
      if (target === "stdout") stdout += chunk.toString("utf8");
      else stderr += chunk.toString("utf8");
    };
    child.stdout.on("data", (c: Buffer) => append("stdout", c));
    child.stderr.on("data", (c: Buffer) => append("stderr", c));
    child.on("error", (error) => {
      clearTimeout(timeout);
      reject(error);
    });
    child.on("close", (code) => {
      clearTimeout(timeout);
      if (timedOut) {
        reject(new Error("Codex call timed out after 5 minutes."));
        return;
      }
      resolvePromise({ code: code ?? 1, stdout, stderr });
    });
    child.stdin.end(options.stdin);
  });
}

// Codex exec --json phát JSONL; lấy text của agent_message cuối cùng.
function extractFinalMessage(jsonl: string): string {
  let lastMessage = "";
  for (const line of jsonl.split(/\r?\n/)) {
    if (!line.trim().startsWith("{")) continue;
    try {
      const event = JSON.parse(line) as {
        type?: string;
        item?: { type?: string; text?: string };
      };
      if (event.type === "item.completed" && event.item?.type === "agent_message") {
        lastMessage = event.item.text || lastMessage;
      }
    } catch {
      // bỏ qua dòng không phải JSON
    }
  }
  return lastMessage;
}

async function callCodexCli(
  system: string | undefined,
  user: string,
  opts: CallOpts,
): Promise<{ text: string; via: string }> {
  const t = resolveTier(opts.tier);
  const model = safeArg(opts.model, "model") || t?.cliModel || cliDefaultModel;
  const effort = safeArg(opts.effort, "effort") || t?.effort; // undefined → Codex dùng config default
  const prompt = system ? `${system}\n\n${user}` : user;
  const args = ["exec", "--json", "--ephemeral", "--skip-git-repo-check", "-s", "read-only"];
  if (model) args.push("-m", model);
  if (effort) args.push("-c", `model_reasoning_effort=${effort}`);
  args.push("-"); // prompt qua stdin
  const result = await runCodex(args, { stdin: prompt });
  if (result.code !== 0) {
    throw new Error(
      `Codex exited with code ${result.code}: ${result.stderr.slice(-2000) || result.stdout.slice(-2000)}`,
    );
  }
  const text = extractFinalMessage(result.stdout) || result.stdout.slice(-2000) || "(no response)";
  return { text, via: `codex cli · ${model || "default"}${effort ? ` · ${effort}` : ""}` };
}

// ───────────────────────── API-pool mode (OpenAI API) ─────────────────────────

let keyIndex = 0; // round-robin con trỏ, giữ giữa các call để trải tải

// Status được failover (thử key kế tiếp): 429 quota/rate-limit, 401 key sai, 5xx server.
function shouldFailover(status: number): boolean {
  return status === 429 || status === 401 || status >= 500;
}

async function callApiPool(
  system: string | undefined,
  user: string,
  opts: CallOpts,
): Promise<{ text: string; via: string }> {
  const keys = getApiKeys();
  if (!keys.length) throw new Error("apikey mode nhưng không có key (GPT_BRIDGE_API_KEYS / OPENAI_API_KEY).");
  const t = resolveTier(opts.tier);
  const model =
    opts.model?.trim() ||
    t?.apiModel ||
    process.env.GPT_BRIDGE_API_MODEL?.trim() ||
    "gpt-4o-mini";
  const effort = opts.effort?.trim() || t?.effort;
  const baseUrl = (process.env.OPENAI_BASE_URL?.trim() || "https://api.openai.com/v1").replace(/\/+$/, "");
  const messages: Array<{ role: string; content: string }> = [];
  if (system) messages.push({ role: "system", content: system });
  messages.push({ role: "user", content: user });
  const payload: Record<string, unknown> = { model, messages };
  // reasoning_effort chỉ hợp lệ với reasoning model (o-series / gpt-5) → tránh 400 cho gpt-4o.
  const effortApplied = Boolean(effort) && /^(o\d|gpt-5)/.test(model);
  if (effortApplied) payload.reasoning_effort = effort;

  const n = keys.length;
  const errors: string[] = [];
  for (let attempt = 0; attempt < n; attempt++) {
    const idx = (keyIndex + attempt) % n;
    try {
      const resp = await fetch(`${baseUrl}/chat/completions`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${keys[idx]}`,
        },
        body: JSON.stringify(payload),
      });
      if (!resp.ok) {
        const body = await resp.text();
        const note = `key#${idx + 1} HTTP ${resp.status}: ${body.slice(0, 200)}`;
        if (shouldFailover(resp.status)) {
          errors.push(note);
          continue; // thử key kế tiếp
        }
        throw new Error(note); // 4xx khác (vd model sai) → mọi key đều fail, dừng luôn
      }
      const data = (await resp.json()) as {
        model?: string;
        choices?: Array<{ message?: { content?: string } }>;
      };
      keyIndex = (idx + 1) % n; // call sau bắt đầu từ key kế → trải tải
      const text = data.choices?.[0]?.message?.content ?? "(no response)";
      return {
        text,
        via: `api key#${idx + 1} · ${data.model ?? model}${effortApplied ? ` · ${effort}` : ""}`,
      };
    } catch (e) {
      errors.push(`key#${idx + 1} ${e instanceof Error ? e.message : String(e)}`);
    }
  }
  throw new Error(`Tất cả ${n} API key đều fail:\n${errors.join("\n")}`);
}

// ───────────────────────── Router ─────────────────────────

async function callGpt(
  system: string | undefined,
  user: string,
  opts: CallOpts,
): Promise<{ text: string; via: string }> {
  return useApiMode() ? callApiPool(system, user, opts) : callCodexCli(system, user, opts);
}

// ───────────────────────── MCP server ─────────────────────────

const EFFORT_ENUM = ["minimal", "low", "medium", "high", "xhigh"];
const TIER_ENUM = Object.keys(TIERS);

const server = new Server(
  { name: "gpt-bridge", version: "2.1.0" },
  { capabilities: { tools: {} } },
);

server.setRequestHandler(ListToolsRequestSchema, async () => ({
  tools: [
    {
      name: "call_gpt",
      description:
        "Gọi GPT (Codex model qua CLI/OAuth, hoặc OpenAI API nếu có key) để phân tích kỹ thuật, generate code, hoặc lấy second opinion. Caller chọn độ mạnh qua tier (fast/deep) hoặc model/effort.",
      inputSchema: {
        type: "object",
        properties: {
          prompt: { type: "string", description: "Task hoặc câu hỏi cần GPT xử lý" },
          system: {
            type: "string",
            description: "System prompt (optional). Mặc định GPT là coding expert.",
          },
          tier: {
            type: "string",
            enum: TIER_ENUM,
            description: "Shortcut chọn độ mạnh: fast (rẻ/nhanh) | deep (mạnh nhất, task khó). Bị override bởi model/effort.",
          },
          model: { type: "string", description: "Model override (optional). Thắng tier." },
          effort: {
            type: "string",
            enum: EFFORT_ENUM,
            description: "Reasoning effort override (optional). Thắng tier. Chỉ áp cho reasoning model.",
          },
        },
        required: ["prompt"],
      },
    },
    {
      name: "call_gpt_code",
      description:
        "Gọi GPT để viết hoặc review code cụ thể. Shortcut với system prompt tối ưu cho coding task. Mặc định tier=deep (model mạnh).",
      inputSchema: {
        type: "object",
        properties: {
          task: { type: "string", description: "Yêu cầu code: viết script, review, refactor, debug..." },
          language: { type: "string", description: "Ngôn ngữ lập trình (python, typescript, bash...)" },
          context: { type: "string", description: "Code hiện tại hoặc context bổ sung (optional)" },
          tier: { type: "string", enum: TIER_ENUM, description: "Mặc định deep. Đặt fast để dùng model nhẹ." },
          model: { type: "string", description: "Model override (optional)." },
          effort: { type: "string", enum: EFFORT_ENUM, description: "Reasoning effort override (optional)." },
        },
        required: ["task"],
      },
    },
  ],
}));

server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;
  try {
    if (name === "call_gpt") {
      const { prompt, system, tier, model, effort } = args as {
        prompt: string;
        system?: string;
        tier?: string;
        model?: string;
        effort?: string;
      };
      const sys =
        system ||
        "You are an expert software engineer. Be concise and precise. Return code in markdown code blocks.";
      const { text, via } = await callGpt(sys, prompt, { tier, model, effort });
      return { content: [{ type: "text", text: `${text}\n\n— via ${via}` }] };
    }

    if (name === "call_gpt_code") {
      const { task, language, context, tier, model, effort } = args as {
        task: string;
        language?: string;
        context?: string;
        tier?: string;
        model?: string;
        effort?: string;
      };
      const sys =
        "You are an expert software engineer. Write clean, production-ready code. Include brief comments only when logic is non-obvious. No introductory text, just the code and a short explanation of key decisions.";
      const user = [
        language ? `Language: ${language}` : null,
        context ? `Context:\n\`\`\`\n${context}\n\`\`\`` : null,
        `Task: ${task}`,
      ]
        .filter((l) => l !== null)
        .join("\n\n");
      // code task → mặc định deep nếu caller không chỉ định gì.
      const resolvedTier = tier || (model || effort ? undefined : "deep");
      const { text, via } = await callGpt(sys, user, { tier: resolvedTier, model, effort });
      return { content: [{ type: "text", text: `${text}\n\n— via ${via}` }] };
    }

    throw new Error(`Unknown tool: ${name}`);
  } catch (error) {
    return {
      isError: true,
      content: [{ type: "text", text: error instanceof Error ? error.message : String(error) }],
    };
  }
});

const transport = new StdioServerTransport();
await server.connect(transport);
