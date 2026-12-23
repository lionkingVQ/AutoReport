// Shared resolver: tìm codex CLI binary trên máy bất kỳ — KHÔNG hardcode path/version.
//
// Codex CLI có thể đến từ nhiều nguồn:
//   - standalone installer  (~/AppData/Local/OpenAI/Codex/bin/<hash>/codex.exe | ~/.codex/bin)
//   - npm global            (trên PATH)
//   - VS Code / Cursor / VSCodium extension "openai.chatgpt-*" (bin/<platform>/codex[.exe])
//
// Vì version hash đổi mỗi lần update, resolver glob theo prefix + chọn bản mới nhất,
// thay vì ghim path tĩnh trong .mcp.json (đó là nguyên nhân lỗi "codex không khả dụng" trước đây).

import { existsSync, readdirSync, statSync } from "node:fs";
import { delimiter, join } from "node:path";
import { homedir } from "node:os";

const EXE = process.platform === "win32" ? "codex.exe" : "codex";

function safeReaddir(dir) {
  try {
    return readdirSync(dir);
  } catch {
    return [];
  }
}

// Trong 1 thư mục ext, tìm bin/<platform>/codex[.exe] (platform subdir tên gì cũng nhận).
function findCodexInExtension(extDir) {
  const binRoot = join(extDir, "bin");
  for (const platformDir of safeReaddir(binRoot)) {
    const candidate = join(binRoot, platformDir, EXE);
    if (existsSync(candidate)) return candidate;
  }
  // một số bản đặt thẳng codex trong gốc ext
  const flat = join(extDir, EXE);
  return existsSync(flat) ? flat : null;
}

// Glob các ext "openai.chatgpt-*" trong 1 extensions root, ưu tiên thư mục mới nhất (mtime).
function findInExtensionsRoot(extensionsRoot) {
  const matches = safeReaddir(extensionsRoot)
    .filter((name) => name.toLowerCase().startsWith("openai.chatgpt-"))
    .map((name) => join(extensionsRoot, name))
    .filter((dir) => {
      try {
        return statSync(dir).isDirectory();
      } catch {
        return false;
      }
    })
    .sort((a, b) => {
      try {
        return statSync(b).mtimeMs - statSync(a).mtimeMs;
      } catch {
        return 0;
      }
    });
  for (const extDir of matches) {
    const found = findCodexInExtension(extDir);
    if (found) return found;
  }
  return null;
}

export function resolveCodexBin() {
  // 1. CODEX_BIN env (chỉ dùng nếu thật sự tồn tại — tránh path stale)
  const envBin = process.env.CODEX_BIN?.trim();
  if (envBin && existsSync(envBin)) return envBin;

  // 2. PATH
  for (const dir of (process.env.PATH ?? "").split(delimiter)) {
    if (dir && existsSync(join(dir, EXE))) return join(dir, EXE);
  }

  const home = homedir();

  // 3. standalone installer
  const standaloneRoots =
    process.platform === "win32"
      ? [join(process.env.LOCALAPPDATA ?? join(home, "AppData", "Local"), "OpenAI", "Codex", "bin")]
      : [join(home, ".codex", "bin"), "/usr/local/bin", "/opt/homebrew/bin", join(home, ".local", "bin")];
  for (const root of standaloneRoots) {
    if (existsSync(join(root, EXE))) return join(root, EXE);
    for (const sub of safeReaddir(root)) {
      const candidate = join(root, sub, EXE);
      if (existsSync(candidate)) return candidate; // win: bin/<hash>/codex.exe
    }
  }

  // 4. VS Code / Cursor / VSCodium / Windsurf extensions
  const extensionRoots = [
    join(home, ".vscode", "extensions"),
    join(home, ".vscode-insiders", "extensions"),
    join(home, ".vscode-oss", "extensions"),
    join(home, ".cursor", "extensions"),
    join(home, ".windsurf", "extensions"),
  ];
  for (const extRoot of extensionRoots) {
    const found = findInExtensionsRoot(extRoot);
    if (found) return found;
  }

  // 5. fallback — để spawn thử trên PATH; lỗi sẽ rõ lúc gọi nếu chưa cài Codex CLI
  return EXE;
}
