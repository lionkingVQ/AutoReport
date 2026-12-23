# MCP Smoke Gate

`scripts/mcp_smoke.py` is a standalone MCP stdio client for catching the connector failure class where a server boots and registers tools but fails on the first real call.

It reads `.mcp.json`, launches the selected server, sends `initialize`, sends `tools/list`, then runs one safe read-only probe when available.

## Usage

```powershell
python scripts/mcp_smoke.py --list
python scripts/mcp_smoke.py
python scripts/mcp_smoke.py play-console
python scripts/mcp_smoke.py --json app-store-connect google-workspace
```

Exit code is `0` when there is no `FAIL`. `PASS` and justified `SKIP` are non-failing. Any `FAIL` returns nonzero.

## Status Meaning

- `PASS`: the server booted, listed tools, and the configured read-only tool call returned ok.
- `SKIP`: credentials are missing/expired, or no stable safe read-only tool exists for that server. The output includes the exact reason.
- `FAIL`: boot/tool registration failed, or the real read-only tool call errored for a non-credential reason.

## Current Probes

| Server | Probe | Side effect |
|---|---|---|
| `app-store-connect` | `asc_list_apps` | Read-only |
| `play-console` | `play_get_reviews` with `limit=1` | Read-only |
| `google-workspace` | `drive_list` with `page_size=1` | Read-only |
| `meta-ads` | `meta_list_accounts` | Read-only |
| `tiktok-ads` | `tiktok_list_business_centers` with `page_size=1` | Read-only |
| `codex-imagegen` | `imagegen_status` | Read-only |
| `gpt-bridge` | `call_gpt` minimal prompt, `tier=fast` | Read-only model call |
| `codex` | `codex` minimal prompt with `sandbox=read-only`, `approval-policy=never` | Read-only model call |

## Gate Convention

Before committing any `feat(mcp)` or connector change, run:

```powershell
python scripts/mcp_smoke.py <server>
```

The target server must report `PASS`, or a justified `SKIP`, never `FAIL`.

This is intentionally not wired into SessionStart or a git hook because live credentials vary by machine and the gate performs real API/tool calls.
