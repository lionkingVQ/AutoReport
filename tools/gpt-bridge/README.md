# gpt-bridge

MCP server cho Claude gọi GPT (model Codex) real-time. 2 tool: `call_gpt`, `call_gpt_code`.

Đăng ký trong `.mcp.json` (`tools/gpt-bridge/server.mjs`). Pull về là chạy — chỉ cần Node.js LTS, bundle `server.mjs` đã commit (không cần `npm install`).

## Hai mode auth (tự chọn)

| Mode | Khi nào | Cơ chế | Multi-key | Chi phí |
|------|---------|--------|-----------|---------|
| `cli` | mặc định, không set key | spawn `codex exec` (Codex CLI) | ❌ 1 auth | Miễn phí (OAuth/ChatGPT subscription) |
| `apikey-pool` | có `GPT_BRIDGE_API_KEYS` / `OPENAI_API_KEY` | gọi thẳng OpenAI API (`fetch`) | ✅ round-robin + failover 429/401/5xx | Tính tiền API |

Ép mode thủ công: `GPT_BRIDGE_MODE=cli|apikey`.

## Env config (đều optional)

| Env | Tác dụng | Mặc định |
|-----|----------|----------|
| `GPT_BRIDGE_API_KEYS` | Nhiều key, phân tách bằng dấu phẩy/space → bật apikey-pool | — |
| `OPENAI_API_KEY` | 1 key (fallback nếu không có `GPT_BRIDGE_API_KEYS`) | — |
| `GPT_BRIDGE_MODE` | `cli` \| `apikey` — ép mode | auto (có key → apikey) |
| `GPT_BRIDGE_API_MODEL` | Model cho apikey mode | `gpt-4o-mini` |
| `OPENAI_BASE_URL` | Override endpoint (proxy/mock) | `https://api.openai.com/v1` |
| `CODEX_BIN` | Binary Codex cho cli mode | `npx @openai/codex` |

CLI mode đọc model từ `.codex/config.toml` (hiện `gpt-5.5` + effort `xhigh`); auth từ `.codex/auth.json` (OAuth, hoặc apikey nếu đã `codex login --with-api-key`). Đổi OAuth ↔ 1 key KHÔNG cần rebuild.

## Chọn model/effort linh hoạt (caller-driven, per-call)

`call_gpt` / `call_gpt_code` nhận arg để caller (Claude) tự chọn độ mạnh theo task:

| Arg | Tác dụng |
|-----|----------|
| `tier` | `fast` (cli gpt-5.4-mini / api gpt-4o-mini, effort low) \| `deep` (cli gpt-5.5 / api gpt-4o, effort xhigh) |
| `model` | Override model trực tiếp — thắng `tier` |
| `effort` | `minimal\|low\|medium\|high\|xhigh` — thắng `tier`; chỉ áp cho reasoning model (Codex / o-series / gpt-5) |

`call_gpt_code` mặc định `tier=deep` (task code → model mạnh) nếu caller không chỉ định. Output có footer `— via codex cli · <model> · <effort>` / `— via api key#N · <model>` để biết call đi đường nào + model thật.

> Windows: cli mode spawn `npx.cmd` với `shell:true` (Node ≥18.20.2 chặn spawn `.cmd` trực tiếp → EINVAL). model/effort được validate charset trước khi vào argv (chống injection khi shell:true).

## Dev — sửa code

```
# sửa src/index.ts rồi:
npm install        # 1 lần, lấy esbuild
npm run bundle     # ghi đè server.mjs (commit file này)
# hoặc: python build.py gpt-bridge
```

Output tool có footer `— via codex cli` / `— via api key#N · model` để biết call đi đường nào (debug quota).
