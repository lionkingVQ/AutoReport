#!/usr/bin/env node
// codex-run — Codex handoff KHÔNG dính lỗi đổi-account.
//
// VÌ SAO TỒN TẠI:
//   MCP `mcp__codex__codex` spawn `codex mcp-server` THƯỜNG TRÚ (sống suốt phiên).
//   Nó nạp OAuth token (~/.codex/auth.json) lúc khởi động và giữ trong tiến trình.
//   Khi user đổi account (re-login → auth.json bị ghi lại) → server cũ vẫn cầm
//   refresh-token account CŨ → mọi call báo "could not be refreshed ... signed in to
//   another account". Phải restart MCP mới hết.
//
//   `codex exec` (CLI) spawn 1 tiến trình MỚI mỗi lần gọi → đọc auth.json TƯƠI →
//   đổi account bao nhiêu lần cũng chạy, KHÔNG cần restart gì.
//
// → Mọi handoff Codex của Claude nên đi qua helper này (hoặc `npx @openai/codex exec`
//   trực tiếp), KHÔNG phụ thuộc MCP thường trú.
//
// DÙNG:
//   node tools/codex-mcp/codex-run.mjs --sandbox danger-full-access --prompt-file task.txt
//   echo "prompt ngắn" | node tools/codex-mcp/codex-run.mjs --sandbox read-only
//
// FLAGS:
//   --sandbox  read-only | workspace-write | danger-full-access   (mặc định read-only)
//   --prompt-file <path>   đọc prompt từ file; nếu bỏ → đọc từ stdin
//   --cwd <dir>            workdir cho codex (mặc định cwd hiện tại)
//   --model <name>         override model (mặc định theo .codex/config.toml)
//
// stdout/stderr của codex được forward thẳng ra (caller thấy output realtime).
// Exit code = exit code của codex.

import { spawn } from "node:child_process";
import { readFileSync } from "node:fs";
import { resolveCodexBin } from "./resolve-codex.mjs";

function flag(name, fallback = "") {
  const index = process.argv.indexOf(name);
  return index >= 0 && process.argv[index + 1] ? process.argv[index + 1] : fallback;
}

const sandbox = flag("--sandbox", "read-only");
const promptFile = flag("--prompt-file");
const cwd = flag("--cwd", process.cwd());
const model = flag("--model");

const allowedSandbox = new Set(["read-only", "workspace-write", "danger-full-access"]);
if (!allowedSandbox.has(sandbox)) {
  process.stderr.write(`[codex-run] --sandbox không hợp lệ: ${sandbox}\n`);
  process.exit(2);
}

async function readStdin() {
  const chunks = [];
  for await (const chunk of process.stdin) chunks.push(chunk);
  return Buffer.concat(chunks).toString("utf8");
}

const prompt = promptFile ? readFileSync(promptFile, "utf8") : await readStdin();
if (!prompt.trim()) {
  process.stderr.write("[codex-run] prompt rỗng (truyền --prompt-file hoặc pipe qua stdin)\n");
  process.exit(2);
}

// Ưu tiên codex binary đã cài (nhanh); fallback npx @openai/codex (luôn resolve đúng package).
const bin = resolveCodexBin();
const bare = process.platform === "win32" ? "codex.exe" : "codex";
const useNpx = bin === bare; // resolver trả tên trần = không tìm thấy file thật → dùng npx
const command = useNpx ? (process.platform === "win32" ? "npx.cmd" : "npx") : bin;
const execArgs = useNpx ? ["@openai/codex", "exec"] : ["exec"];
execArgs.push("-s", sandbox, "--skip-git-repo-check", "-c", "approval_policy=never");
if (model) execArgs.push("-c", `model=${JSON.stringify(model)}`);
execArgs.push("-"); // prompt qua stdin

// shell:true bắt buộc khi spawn npx.cmd trên Windows (Node ≥18.20 chặn spawn .cmd trực tiếp → EINVAL).
const child = spawn(command, execArgs, { cwd, stdio: ["pipe", "inherit", "inherit"], shell: useNpx });
child.on("error", (error) => {
  process.stderr.write(
    `[codex-run] không spawn được codex (${command}): ${error.message}\n` +
      "Cài Codex CLI (`npm i -g @openai/codex` hoặc VS Code ext 'openai.chatgpt') rồi `codex login`.\n",
  );
  process.exit(1);
});
child.stdin.write(prompt);
child.stdin.end();
child.on("exit", (code, signal) => {
  if (signal) process.kill(process.pid, signal);
  else process.exit(code ?? 0);
});
