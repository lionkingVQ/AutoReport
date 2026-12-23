#!/usr/bin/env node
// Codex MCP server — stdio, zero-dependency.
//
// VÌ SAO TỰ VIẾT:
//   Codex CLI ≥ 0.15x ĐÃ BỎ subcommand `codex mcp-server` (nay `codex mcp` chỉ để quản lý
//   MCP server BÊN NGOÀI cho Codex). Launcher cũ spawn `codex mcp-server` → CLI coi đó là
//   prompt → mở TUI → "stdin is not a terminal" → tiến trình chết → client báo CONNECTION_CLOSED.
//   Server này nói JSON-RPC/MCP trực tiếp với client và chạy Codex qua `codex exec` (ổn định,
//   còn nguyên trong mọi bản CLI hiện hành).
//
// LỢI THẾ PHỤ: mỗi lần gọi là 1 tiến trình `codex exec` MỚI → đọc ~/.codex/auth.json tươi,
//   nên đổi account không còn phải restart MCP (lỗi "signed in to another account" biến mất).
//
// Tools:
//   codex        { prompt*, sandbox, cwd, model, config[] }   → phiên mới, trả threadId
//   codex-reply  { threadId* (alias conversationId), prompt* } → nối tiếp phiên cũ

import { spawn } from "node:child_process";
import { existsSync } from "node:fs";
import { resolveCodexBin } from "./resolve-codex.mjs";

const SANDBOXES = ["read-only", "workspace-write", "danger-full-access"];
const MAX_TEXT = 60000;

const TOOLS = [
  {
    name: "codex",
    description:
      "Giao một task cho Codex CLI (phiên mới). Trả kết quả cuối + threadId để nối tiếp bằng codex-reply. " +
      "sandbox: read-only (review độc lập) | workspace-write (sửa file, KHÔNG có network) | danger-full-access (build/cài lib/cần network).",
    inputSchema: {
      type: "object",
      properties: {
        prompt: { type: "string", description: "Task giao cho Codex (viết đầy đủ context, Codex không thấy hội thoại của bạn)." },
        sandbox: { type: "string", enum: SANDBOXES, description: "Chính sách sandbox. Mặc định read-only." },
        cwd: { type: "string", description: "Thư mục làm việc của Codex. Mặc định thư mục hiện tại." },
        model: { type: "string", description: "Override model (mặc định theo config.toml)." },
        config: {
          type: "array",
          items: { type: "string" },
          description: 'Override config dạng key=value, ví dụ ["model_reasoning_effort=high"].',
        },
      },
      required: ["prompt"],
    },
  },
  {
    name: "codex-reply",
    description: "Nối tiếp một phiên Codex đã có bằng threadId trả về từ tool `codex`.",
    inputSchema: {
      type: "object",
      properties: {
        threadId: { type: "string", description: "threadId (hoặc conversationId) của phiên trước." },
        conversationId: { type: "string", description: "Alias của threadId." },
        prompt: { type: "string", description: "Tin nhắn tiếp theo gửi Codex." },
        sandbox: { type: "string", enum: SANDBOXES },
        cwd: { type: "string" },
        model: { type: "string" },
        config: { type: "array", items: { type: "string" } },
      },
      required: ["prompt"],
    },
  },
];

function send(message) {
  process.stdout.write(JSON.stringify(message) + "\n");
}

function resultOf(id, result) {
  send({ jsonrpc: "2.0", id, result });
}

function errorOf(id, code, message) {
  send({ jsonrpc: "2.0", id, error: { code, message } });
}

function clip(text) {
  if (text.length <= MAX_TEXT) return text;
  return text.slice(0, MAX_TEXT) + `\n… [cắt bớt ${text.length - MAX_TEXT} ký tự]`;
}

// Chạy `codex exec` và gom JSONL events thành một bản tóm tắt đọc được.
function runCodex(args, cwd, prompt) {
  return new Promise((resolve) => {
    const bin = resolveCodexBin();
    const bare = process.platform === "win32" ? "codex.exe" : "codex";
    const useNpx = bin === bare || !existsSync(bin);
    const command = useNpx ? (process.platform === "win32" ? "npx.cmd" : "npx") : bin;
    const fullArgs = useNpx ? ["@openai/codex", "exec", ...args] : ["exec", ...args];

    let child;
    try {
      child = spawn(command, fullArgs, { cwd, stdio: ["pipe", "pipe", "pipe"], shell: useNpx });
    } catch (error) {
      resolve({ ok: false, text: `Không spawn được Codex CLI (${command}): ${error.message}` });
      return;
    }

    let stdoutBuffer = "";
    let stderr = "";
    let threadId = "";
    const messages = [];
    const commands = [];
    const fileChanges = [];
    const failures = [];

    const consumeLine = (line) => {
      const trimmed = line.trim();
      if (!trimmed) return;
      let event;
      try {
        event = JSON.parse(trimmed);
      } catch {
        return; // dòng không phải JSONL (banner, log) — bỏ qua
      }
      if (event.type === "thread.started" && event.thread_id) threadId = event.thread_id;
      if (event.type === "item.completed" && event.item) {
        const item = event.item;
        if (item.type === "agent_message" && item.text) messages.push(item.text);
        if (item.type === "command_execution" && item.command) {
          commands.push(`$ ${item.command}${item.exit_code ? ` (exit ${item.exit_code})` : ""}`);
        }
        if (item.type === "file_change" && Array.isArray(item.changes)) {
          for (const change of item.changes) {
            fileChanges.push(`${change.kind ?? "change"}: ${change.path ?? ""}`);
          }
        }
        if (item.type === "error" && item.message) failures.push(item.message);
      }
      if (event.type === "turn.failed") {
        failures.push(event.error?.message ?? "turn failed");
      }
      if (event.type === "error" && event.message) failures.push(event.message);
    };

    child.stdout.on("data", (chunk) => {
      stdoutBuffer += chunk.toString("utf8");
      const lines = stdoutBuffer.split("\n");
      stdoutBuffer = lines.pop() ?? "";
      for (const line of lines) consumeLine(line);
    });
    child.stderr.on("data", (chunk) => {
      stderr += chunk.toString("utf8");
    });

    child.on("error", (error) => {
      resolve({
        ok: false,
        text:
          `Không chạy được Codex CLI (${command}): ${error.message}\n` +
          "Cài Codex CLI (`npm i -g @openai/codex` hoặc VS Code ext 'openai.chatgpt') rồi `codex login`.",
      });
    });

    child.on("close", (code) => {
      consumeLine(stdoutBuffer);
      const parts = [];
      if (threadId) parts.push(`threadId: ${threadId}`);
      if (fileChanges.length) parts.push("File đã đổi:\n" + fileChanges.join("\n"));
      if (commands.length) parts.push("Lệnh đã chạy:\n" + commands.slice(-40).join("\n"));
      if (messages.length) parts.push(messages.join("\n\n"));
      if (failures.length) parts.push("LỖI:\n" + failures.join("\n"));
      if (!messages.length && !failures.length && stderr.trim()) {
        parts.push("stderr:\n" + stderr.trim().split("\n").slice(-30).join("\n"));
      }
      if (code !== 0) parts.push(`(codex exec thoát với mã ${code})`);
      const text = parts.join("\n\n").trim() || "(Codex không trả nội dung nào)";
      resolve({ ok: code === 0 && failures.length === 0, text: clip(text) });
    });

    if (prompt !== null) {
      child.stdin.write(prompt);
    }
    child.stdin.end();
  });
}

function baseArgs(input, { resume = false } = {}) {
  const sandbox = SANDBOXES.includes(input.sandbox) ? input.sandbox : "read-only";
  // `codex exec resume` KHÔNG nhận -s/--sandbox → phải đi đường config override.
  const args = resume
    ? ["-c", `sandbox_mode=${JSON.stringify(sandbox)}`]
    : ["-s", sandbox];
  args.push("--skip-git-repo-check", "--json", "-c", "approval_policy=never");
  if (input.model) args.push("-m", String(input.model));
  for (const override of Array.isArray(input.config) ? input.config : []) {
    args.push("-c", String(override));
  }
  return args;
}

async function callTool(name, input) {
  const prompt = typeof input.prompt === "string" ? input.prompt : "";
  if (!prompt.trim()) return { ok: false, text: "prompt rỗng — không có gì để giao cho Codex." };
  const cwd = input.cwd && existsSync(input.cwd) ? input.cwd : process.cwd();

  if (name === "codex") {
    return runCodex([...baseArgs(input), "-"], cwd, prompt);
  }
  if (name === "codex-reply") {
    const threadId = String(input.threadId ?? input.conversationId ?? "").trim();
    if (!threadId) return { ok: false, text: "Thiếu threadId — lấy từ kết quả của tool `codex`." };
    return runCodex(["resume", threadId, ...baseArgs(input, { resume: true }), "-"], cwd, prompt);
  }
  return { ok: false, text: `Tool không tồn tại: ${name}` };
}

async function handle(message) {
  const { id, method, params } = message;
  const isRequest = id !== undefined && id !== null;

  switch (method) {
    case "initialize":
      resultOf(id, {
        protocolVersion: params?.protocolVersion ?? "2024-11-05",
        capabilities: { tools: { listChanged: false } },
        serverInfo: { name: "codex", version: "2.0.0" },
      });
      return;
    case "notifications/initialized":
    case "notifications/cancelled":
      return;
    case "ping":
      if (isRequest) resultOf(id, {});
      return;
    case "tools/list":
      resultOf(id, { tools: TOOLS });
      return;
    case "tools/call": {
      const name = params?.name;
      const input = params?.arguments ?? {};
      const outcome = await callTool(name, input);
      resultOf(id, { content: [{ type: "text", text: outcome.text }], isError: !outcome.ok });
      return;
    }
    case "resources/list":
      resultOf(id, { resources: [] });
      return;
    case "prompts/list":
      resultOf(id, { prompts: [] });
      return;
    default:
      if (isRequest) errorOf(id, -32601, `Method không hỗ trợ: ${method}`);
  }
}

let inputBuffer = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => {
  inputBuffer += chunk;
  const lines = inputBuffer.split("\n");
  inputBuffer = lines.pop() ?? "";
  for (const line of lines) {
    const trimmed = line.trim();
    if (!trimmed) continue;
    let message;
    try {
      message = JSON.parse(trimmed);
    } catch {
      continue;
    }
    handle(message).catch((error) => {
      if (message?.id !== undefined && message.id !== null) {
        errorOf(message.id, -32603, String(error?.message ?? error));
      }
    });
  }
});
process.stdin.on("end", () => process.exit(0));
