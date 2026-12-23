#!/usr/bin/env node
// Launcher cho Codex MCP server — portable, zero-setup.
//
// .mcp.json gọi:  node tools/codex-mcp/launch.mjs
//   -> chạy server MCP stdio tự viết (./server.mjs), server này gọi Codex qua `codex exec`.
//
//   TRƯỚC ĐÂY launcher spawn `codex mcp-server`. Codex CLI ≥ 0.15x đã BỎ subcommand đó
//   (`codex mcp` giờ chỉ để quản lý MCP server bên ngoài CHO Codex), nên CLI coi "mcp-server"
//   là prompt → mở giao diện tương tác → "stdin is not a terminal" → chết ngay →
//   client báo CONNECTION_CLOSED. Đó là lý do bridge Codex đứt.
//
// Chế độ kiểm tra (setup.py dùng):  node tools/codex-mcp/launch.mjs --which
//   -> in path codex đã resolve, exit 0 nếu tìm thấy file thật, exit 1 nếu chỉ còn fallback.

import { existsSync } from "node:fs";
import { resolveCodexBin } from "./resolve-codex.mjs";

if (process.argv.includes("--which")) {
  const codexBin = resolveCodexBin();
  const real = existsSync(codexBin);
  process.stdout.write(real ? codexBin : "");
  process.exit(real ? 0 : 1);
}

await import("./server.mjs");
