#!/usr/bin/env python3
"""Smoke-test MCP servers with a real read-only tool call.

This script intentionally uses only the Python standard library so it can run
on a freshly prepared connector machine without adding dependencies.
"""

from __future__ import annotations

import argparse
import json
import os
import queue
import shutil
import subprocess
import sys
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[1]
MCP_CONFIG = REPO_ROOT / ".mcp.json"
DEFAULT_TIMEOUT_SECONDS = 30.0
MCP_PROTOCOL_VERSION = "2024-11-05"


@dataclass(frozen=True)
class Probe:
    tool: str | None
    arguments: dict[str, Any]
    reason: str
    real_call: bool = True


@dataclass
class SmokeResult:
    server: str
    status: str
    probe: str
    reason: str
    tools_count: int = 0
    elapsed_seconds: float = 0.0

    def as_dict(self) -> dict[str, Any]:
        return {
            "server": self.server,
            "status": self.status,
            "probe": self.probe,
            "reason": self.reason,
            "tools_count": self.tools_count,
            "elapsed_seconds": round(self.elapsed_seconds, 3),
        }


PROBES: dict[str, Probe] = {
    "app-store-connect": Probe(
        "asc_list_apps",
        {},
        "Read-only App Store Connect apps list.",
    ),
    "play-console": Probe(
        "play_get_reviews",
        {"limit": 1},
        "Read-only Google Play reviews list limited to one item.",
    ),
    "google-workspace": Probe(
        "drive_list",
        {"page_size": 1},
        "Read-only Drive list limited to one item.",
    ),
    "meta-ads": Probe(
        "meta_list_accounts",
        {},
        "Read-only Meta ad accounts from config/live API.",
    ),
    "tiktok-ads": Probe(
        "tiktok_list_business_centers",
        {"page_size": 1},
        "Read-only TikTok Business Center list.",
    ),
    "teams": Probe(
        "teams_whoami",
        {},
        "Read-only Microsoft account + granted Graph scopes (needs scripts/teams_oauth.py login).",
    ),
    "tiktok-dm": Probe(
        "tiktok_dm_accounts",
        {},
        "Read-only local list of authorized TikTok accounts (needs scripts/tiktok_dm_oauth.py login; no network).",
    ),
    "codex-imagegen": Probe(
        "imagegen_status",
        {},
        "Read-only image generation readiness/status check.",
    ),
    "gpt-bridge": Probe(
        "call_gpt",
        {
            "prompt": "Smoke test. Reply with exactly: OK",
            "tier": "fast",
        },
        "Minimal read-only GPT bridge call; catches Windows spawn/auth/runtime failures.",
    ),
    "codex": Probe(
        "codex",
        {
            "prompt": "Smoke test. Reply exactly OK. Do not run shell commands or modify files.",
            "sandbox": "read-only",
            "approval-policy": "never",
        },
        "Minimal Codex MCP model call in read-only sandbox with approval disabled.",
    ),
}


CREDENTIAL_SKIP_PATTERNS = [
    "api key null",
    "apikey mode",
    "auth",
    "authorization",
    "authorize",
    "credential",
    "credentials",
    "expired",
    "forbidden",
    "key_file",
    "login",
    "not_authorized",
    "not authorized",
    "permission",
    "refresh",
    "relogin",
    "service account",
    "thieu credentials",
    "thieu token",
    "token",
    "unauthenticated",
    "unauthorized",
]


class McpError(RuntimeError):
    pass


class McpTimeout(McpError):
    pass


class McpProcessError(McpError):
    pass


class McpClient:
    def __init__(self, server_name: str, server_config: dict[str, Any], timeout_seconds: float):
        self.server_name = server_name
        self.server_config = server_config
        self.timeout_seconds = timeout_seconds
        self.proc: subprocess.Popen[str] | None = None
        self.stdout_queue: queue.Queue[tuple[str, Any]] = queue.Queue()
        self.stderr_lines: list[str] = []
        self.stderr_lock = threading.Lock()
        self.next_id = 1

    def __enter__(self) -> "McpClient":
        command = self.server_config.get("command")
        args = self.server_config.get("args", [])
        if not isinstance(command, str) or not command:
            raise McpProcessError("Missing MCP command in .mcp.json.")
        if not isinstance(args, list) or not all(isinstance(item, str) for item in args):
            raise McpProcessError("MCP args must be a list of strings.")

        env = os.environ.copy()
        for key, value in (self.server_config.get("env") or {}).items():
            env[str(key)] = str(value)
        env.setdefault("PYTHONUTF8", "1")

        popen_args = self._build_popen_args(command, args)
        creationflags = 0
        if os.name == "nt" and hasattr(subprocess, "CREATE_NEW_PROCESS_GROUP"):
            creationflags = subprocess.CREATE_NEW_PROCESS_GROUP

        try:
            self.proc = subprocess.Popen(
                popen_args,
                cwd=str(REPO_ROOT),
                env=env,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                encoding="utf-8",
                errors="replace",
                bufsize=1,
                creationflags=creationflags,
            )
        except OSError as exc:
            raise McpProcessError(f"Failed to spawn {command}: {exc}") from exc

        assert self.proc.stdout is not None
        assert self.proc.stderr is not None
        threading.Thread(target=self._drain_stdout, args=(self.proc.stdout,), daemon=True).start()
        threading.Thread(target=self._drain_stderr, args=(self.proc.stderr,), daemon=True).start()
        return self

    def __exit__(self, *_exc_info: object) -> None:
        self.close()

    def _build_popen_args(self, command: str, args: list[str]) -> list[str]:
        resolved = shutil.which(command) or command
        return [resolved, *args]

    def _drain_stdout(self, stream: Any) -> None:
        try:
            for line in stream:
                text = line.strip()
                if not text:
                    continue
                try:
                    self.stdout_queue.put(("json", json.loads(text)))
                except json.JSONDecodeError:
                    self.stdout_queue.put(("stdout", text))
        finally:
            self.stdout_queue.put(("eof", None))

    def _drain_stderr(self, stream: Any) -> None:
        for line in stream:
            text = line.rstrip()
            if text:
                with self.stderr_lock:
                    self.stderr_lines.append(text)

    def close(self) -> None:
        proc = self.proc
        if proc is None:
            return
        if proc.poll() is None:
            try:
                if proc.stdin:
                    proc.stdin.close()
            except OSError:
                pass
            try:
                proc.terminate()
                proc.wait(timeout=2)
            except (OSError, subprocess.TimeoutExpired):
                self._kill_process_tree(proc)
        self.proc = None

    def _kill_process_tree(self, proc: subprocess.Popen[str]) -> None:
        if os.name == "nt":
            subprocess.run(
                ["taskkill", "/PID", str(proc.pid), "/T", "/F"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
            )
        else:
            try:
                proc.kill()
            except OSError:
                pass
        try:
            proc.wait(timeout=2)
        except (OSError, subprocess.TimeoutExpired):
            pass

    def initialize(self, deadline: float) -> dict[str, Any]:
        result = self.request(
            "initialize",
            {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {},
                "clientInfo": {"name": "mazii-mcp-smoke", "version": "1.0.0"},
            },
            deadline,
        )
        self.notify("notifications/initialized")
        return result

    def list_tools(self, deadline: float) -> list[dict[str, Any]]:
        result = self.request("tools/list", {}, deadline)
        tools = result.get("tools")
        if not isinstance(tools, list):
            raise McpError(f"tools/list returned unexpected payload: {truncate(result)}")
        return tools

    def call_tool(self, name: str, arguments: dict[str, Any], deadline: float) -> dict[str, Any]:
        return self.request(
            "tools/call",
            {"name": name, "arguments": arguments},
            deadline,
        )

    def request(self, method: str, params: dict[str, Any], deadline: float) -> dict[str, Any]:
        proc = self.proc
        if proc is None or proc.stdin is None:
            raise McpProcessError("MCP process is not running.")

        request_id = self.next_id
        self.next_id += 1
        message = {"jsonrpc": "2.0", "id": request_id, "method": method, "params": params}
        try:
            proc.stdin.write(json.dumps(message, separators=(",", ":")) + "\n")
            proc.stdin.flush()
        except (BrokenPipeError, OSError) as exc:
            raise McpProcessError(f"Failed to write JSON-RPC request: {exc}; stderr={self.stderr_tail()}") from exc

        while True:
            self._check_process()
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise McpTimeout(f"Timed out waiting for {method}; stderr={self.stderr_tail()}")
            try:
                kind, payload = self.stdout_queue.get(timeout=min(0.25, remaining))
            except queue.Empty:
                continue
            if kind == "eof":
                self._check_process(force=True)
                raise McpProcessError(f"stdout closed while waiting for {method}; stderr={self.stderr_tail()}")
            if kind == "stdout":
                with self.stderr_lock:
                    self.stderr_lines.append(f"[stdout non-json] {payload}")
                continue
            if not isinstance(payload, dict):
                continue
            if payload.get("id") != request_id:
                continue
            if "error" in payload:
                raise McpError(json.dumps(payload["error"], ensure_ascii=False))
            result = payload.get("result")
            if not isinstance(result, dict):
                raise McpError(f"{method} returned non-object result: {truncate(result)}")
            return result

    def notify(self, method: str, params: dict[str, Any] | None = None) -> None:
        proc = self.proc
        if proc is None or proc.stdin is None:
            return
        message: dict[str, Any] = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            message["params"] = params
        try:
            proc.stdin.write(json.dumps(message, separators=(",", ":")) + "\n")
            proc.stdin.flush()
        except (BrokenPipeError, OSError):
            return

    def _check_process(self, force: bool = False) -> None:
        proc = self.proc
        if proc is None:
            raise McpProcessError("MCP process is not running.")
        code = proc.poll()
        if code is not None:
            raise McpProcessError(f"MCP process exited with code {code}; stderr={self.stderr_tail()}")
        if force:
            raise McpProcessError(f"MCP stdout closed; stderr={self.stderr_tail()}")

    def stderr_tail(self, max_lines: int = 8) -> str:
        with self.stderr_lock:
            lines = self.stderr_lines[-max_lines:]
        return " | ".join(lines).strip()


def load_mcp_servers() -> dict[str, dict[str, Any]]:
    if not MCP_CONFIG.exists():
        raise SystemExit(f"Missing {MCP_CONFIG}")
    with MCP_CONFIG.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    servers = data.get("mcpServers")
    if not isinstance(servers, dict):
        raise SystemExit(f"{MCP_CONFIG} does not contain an mcpServers object.")
    return servers


def selected_servers(all_servers: dict[str, dict[str, Any]], names: list[str]) -> list[str]:
    if not names:
        return list(all_servers.keys())
    missing = [name for name in names if name not in all_servers]
    if missing:
        known = ", ".join(all_servers.keys())
        raise SystemExit(f"Unknown MCP server(s): {', '.join(missing)}. Known: {known}")
    return names


def list_servers(servers: dict[str, dict[str, Any]], names: list[str], as_json: bool) -> int:
    rows = []
    for name in selected_servers(servers, names):
        probe = PROBES.get(name, Probe(None, {}, "No probe configured; tools/list only.", real_call=False))
        rows.append(
            {
                "server": name,
                "command": " ".join([servers[name].get("command", ""), *servers[name].get("args", [])]).strip(),
                "probe": probe.tool or "tools/list-only",
                "real_call": probe.real_call,
                "reason": probe.reason,
            }
        )
    if as_json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0
    print(f"{'SERVER':22} {'PROBE':32} {'REAL':5} REASON")
    print(f"{'-' * 22} {'-' * 32} {'-' * 5} {'-' * 40}")
    for row in rows:
        print(f"{row['server']:22} {row['probe']:32} {str(row['real_call']):5} {row['reason']}")
    return 0


def smoke_server(name: str, config: dict[str, Any], timeout_seconds: float) -> SmokeResult:
    start = time.monotonic()
    deadline = start + timeout_seconds
    probe = PROBES.get(name, Probe(None, {}, "No probe configured; tools/list only.", real_call=False))
    probe_name = probe.tool or "tools/list-only"

    try:
        with McpClient(name, config, timeout_seconds) as client:
            client.initialize(deadline)
            tools = client.list_tools(deadline)
            tool_names = {str(tool.get("name")) for tool in tools if isinstance(tool, dict)}

            if not probe.real_call or probe.tool is None:
                return result(
                    name,
                    "SKIP",
                    probe_name,
                    probe.reason,
                    len(tools),
                    start,
                )

            if probe.tool not in tool_names:
                return result(
                    name,
                    "SKIP",
                    probe_name,
                    f"Configured read-only probe is not registered by tools/list. Available: {', '.join(sorted(tool_names))}",
                    len(tools),
                    start,
                )

            call_result = client.call_tool(probe.tool, probe.arguments, deadline)
            if call_result.get("isError") is True:
                message = tool_result_text(call_result) or "Tool returned isError=true."
                status = "SKIP" if is_credential_skip(message) else "FAIL"
                return result(name, status, probe_name, message, len(tools), start)

            return result(name, "PASS", probe_name, "Real read-only tool call returned ok.", len(tools), start)
    except Exception as exc:  # noqa: BLE001 - preserve exact operational error for the gate output.
        message = str(exc)
        status = "SKIP" if is_credential_skip(message) else "FAIL"
        return result(name, status, probe_name, message, 0, start)


def result(
    server: str,
    status: str,
    probe: str,
    reason: str,
    tools_count: int,
    start: float,
) -> SmokeResult:
    return SmokeResult(
        server=server,
        status=status,
        probe=probe,
        reason=reason.strip() or "(no reason)",
        tools_count=tools_count,
        elapsed_seconds=time.monotonic() - start,
    )


def tool_result_text(payload: dict[str, Any]) -> str:
    content = payload.get("content")
    if not isinstance(content, list):
        return truncate(payload)
    parts = []
    for item in content:
        if isinstance(item, dict) and item.get("type") == "text":
            parts.append(str(item.get("text", "")))
    return truncate("\n".join(part for part in parts if part))


def is_credential_skip(message: str) -> bool:
    lowered = message.lower()
    return any(pattern in lowered for pattern in CREDENTIAL_SKIP_PATTERNS)


def truncate(value: Any, limit: int = 900) -> str:
    if isinstance(value, str):
        text = value
    else:
        text = json.dumps(value, ensure_ascii=False, default=str)
    text = text.replace("\r", " ").replace("\n", " ").strip()
    if len(text) <= limit:
        return text
    return text[: limit - 3] + "..."


def print_table(results: list[SmokeResult]) -> None:
    print(f"{'SERVER':22} {'STATUS':7} {'PROBE':32} {'TIME':>7} REASON")
    print(f"{'-' * 22} {'-' * 7} {'-' * 32} {'-' * 7} {'-' * 40}")
    for item in results:
        print(
            f"{item.server:22} {item.status:7} {item.probe:32} "
            f"{item.elapsed_seconds:6.1f}s {item.reason}"
        )


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Launch MCP servers from .mcp.json and make safe read-only smoke calls.",
    )
    parser.add_argument("servers", nargs="*", help="Optional MCP server names. Default: all servers.")
    parser.add_argument("--list", action="store_true", help="Show configured servers and selected probes.")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON output.")
    parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_TIMEOUT_SECONDS,
        help=f"Per-server timeout in seconds. Default: {DEFAULT_TIMEOUT_SECONDS:.0f}.",
    )
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    if args.timeout <= 0:
        raise SystemExit("--timeout must be positive.")

    servers = load_mcp_servers()
    if args.list:
        return list_servers(servers, args.servers, args.json)

    names = selected_servers(servers, args.servers)
    results = [smoke_server(name, servers[name], args.timeout) for name in names]
    if args.json:
        print(json.dumps([item.as_dict() for item in results], ensure_ascii=False, indent=2))
    else:
        print_table(results)
    return 1 if any(item.status == "FAIL" for item in results) else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
