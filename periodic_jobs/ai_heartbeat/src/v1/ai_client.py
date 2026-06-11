#!/usr/bin/env python3
"""
AI Client adapter for ai_heartbeat.
Exposes a single interface: AIClient.run_agent(prompt) -> str

Backends (select via AI_BACKEND env var):
  claude_code   — calls claude CLI subprocess, uses monthly subscription (DEFAULT)
  opencode      — wraps v0/opencode_client.py, requires OpenCode server at localhost:4096
  anthropic_api — Anthropic Python SDK with manual agentic loop, billed per token
"""
import os
import sys
import subprocess
from abc import ABC, abstractmethod
from pathlib import Path


# ── Destructive command blocklist ─────────────────────────────────────────────
_BLOCKED = [
    "rm -rf", "git push --force", "git push -f",
    "DROP TABLE", "DROP DATABASE", "TRUNCATE TABLE",
    "mkfs", "dd if=/dev/zero", "> /dev/sda", "format c:",
]

def _assert_bash_safe(cmd: str) -> None:
    for pattern in _BLOCKED:
        if pattern.lower() in cmd.lower():
            raise PermissionError(f"Blocked destructive command: '{pattern}' in: {cmd!r}")


# ── Base interface ─────────────────────────────────────────────────────────────
class AIClient(ABC):
    @abstractmethod
    def run_agent(self, prompt: str) -> str:
        """Send prompt to AI backend, return final text response."""
        ...


# ── Backend: Claude Code CLI (subscription — DEFAULT) ─────────────────────────
class ClaudeCodeClient(AIClient):
    def __init__(self):
        self.bin = os.environ.get("CLAUDE_BIN", "/Users/xyang/.local/bin/claude")
        if not Path(self.bin).is_file():
            raise FileNotFoundError(
                f"claude CLI not found at '{self.bin}'. "
                "Set CLAUDE_BIN=/full/path/to/claude in .env"
            )

    def run_agent(self, prompt: str) -> str:
        result = subprocess.run(
            [self.bin, "--print", "--allowedTools", "Bash,Read,Write,Edit"],
            input=prompt,
            capture_output=True,
            text=True,
            timeout=600,
        )
        if result.returncode != 0:
            raise RuntimeError(
                f"claude CLI exited {result.returncode}\nstderr: {result.stderr}"
            )
        return result.stdout.strip()


# ── Backend: OpenCode (requires OpenCode server at localhost:4096) ─────────────
class OpenCodeClient(AIClient):
    def __init__(self):
        v0_path = str(Path(__file__).parent.parent / "v0")
        if v0_path not in sys.path:
            sys.path.insert(0, v0_path)
        try:
            from opencode_client import OpenCodeClient as _V0
            self._v0 = _V0()
        except ImportError as e:
            raise ImportError(
                "Cannot import v0/opencode_client.py. "
                "Ensure v0/ is intact and OpenCode server is running."
            ) from e

    def run_agent(self, prompt: str) -> str:
        from datetime import datetime
        session_id = self._v0.create_session(f"AI OS Heartbeat {datetime.now().date()}")
        if not session_id:
            raise RuntimeError("OpenCode: failed to create session")
        self._v0.send_message(session_id, prompt)
        self._v0.wait_for_session_complete(session_id)
        self._v0.delete_session(session_id)
        return "OpenCode agent session complete"


# ── Backend: Anthropic API (pay-per-token — NOT included in subscription) ─────
class AnthropicAPIClient(AIClient):
    _TOOLS = [
        {
            "name": "bash",
            "description": "Run a shell command, return stdout+stderr",
            "input_schema": {
                "type": "object",
                "properties": {"command": {"type": "string"}},
                "required": ["command"],
            },
        },
        {
            "name": "read_file",
            "description": "Read a file's full contents",
            "input_schema": {
                "type": "object",
                "properties": {"path": {"type": "string"}},
                "required": ["path"],
            },
        },
        {
            "name": "write_file",
            "description": "Write content to a file (overwrite)",
            "input_schema": {
                "type": "object",
                "properties": {
                    "path": {"type": "string"},
                    "content": {"type": "string"},
                },
                "required": ["path", "content"],
            },
        },
        {
            "name": "append_file",
            "description": "Append content to a file",
            "input_schema": {
                "type": "object",
                "properties": {
                    "path": {"type": "string"},
                    "content": {"type": "string"},
                },
                "required": ["path", "content"],
            },
        },
    ]

    def __init__(self):
        try:
            import anthropic
            self._anthropic = anthropic
        except ImportError:
            raise ImportError("Run: pip install anthropic  (only needed for AI_BACKEND=anthropic_api)")
        api_key = os.environ.get("ANTHROPIC_API_KEY", "")
        if not api_key or api_key == "your_key_here":
            raise ValueError("ANTHROPIC_API_KEY not set in .env (required for anthropic_api backend)")
        self._client = self._anthropic.Anthropic(api_key=api_key)
        self._model = os.environ.get("AIOS_MODEL", "claude-opus-4-8")
        self._aios_root = os.environ.get("AIOS_ROOT", "/Users/xyang/ai-os")
        self._max_iter = int(os.environ.get("OBSERVER_MAX_ITER", "30"))

    def _exec_tool(self, name: str, inp: dict) -> str:
        if name == "bash":
            _assert_bash_safe(inp["command"])
            r = subprocess.run(inp["command"], shell=True, capture_output=True, text=True, timeout=60)
            return (r.stdout + r.stderr).strip()
        if name == "read_file":
            return Path(inp["path"]).read_text(encoding="utf-8")
        if name in ("write_file", "append_file"):
            p = Path(inp["path"]).resolve()
            if not str(p).startswith(self._aios_root):
                raise PermissionError(f"Write blocked outside AIOS_ROOT: {p}")
            p.parent.mkdir(parents=True, exist_ok=True)
            mode = "w" if name == "write_file" else "a"
            p.open(mode, encoding="utf-8").write(inp["content"])
            return f"OK: {name} → {p}"
        return f"Unknown tool: {name}"

    def run_agent(self, prompt: str) -> str:
        messages = [{"role": "user", "content": prompt}]
        for _ in range(self._max_iter):
            resp = self._client.messages.create(
                model=self._model,
                max_tokens=8096,
                tools=self._TOOLS,
                messages=messages,
            )
            if resp.stop_reason == "end_turn":
                for block in resp.content:
                    if hasattr(block, "text"):
                        return block.text
                return ""
            tool_results = []
            for block in resp.content:
                if block.type == "tool_use":
                    result = self._exec_tool(block.name, block.input)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    })
            messages.append({"role": "assistant", "content": resp.content})
            messages.append({"role": "user", "content": tool_results})
        return "Max iterations reached"


# ── Factory ───────────────────────────────────────────────────────────────────
def create_client() -> AIClient:
    backend = os.environ.get("AI_BACKEND", "claude_code").lower().strip()
    if backend == "claude_code":
        return ClaudeCodeClient()
    if backend == "opencode":
        return OpenCodeClient()
    if backend == "anthropic_api":
        return AnthropicAPIClient()
    raise ValueError(
        f"Unknown AI_BACKEND='{backend}'. Valid values: claude_code | opencode | anthropic_api"
    )
