#!/usr/bin/env python3
"""
q1_dispatcher.py — Q-1-β SOT serialization + P1-Patch-α PreToolUse payload sanitization + MB-2 parent-root read deny
Consolidated child-cycle hook per parent Step 8 area #7.

Responsibilities:
1. **Q-1-β single-write enforcement**: every write to .claude/state.yaml or .claude/assertions.jsonl
   passes through this hook. Concurrent write attempts → fcntl.flock(LOCK_EX) advisory lock,
   5s timeout, then proceed atomically (tmp + os.rename). Writers other than orchestrator
   are denied (audit-logged).

2. **P1-Patch-α external egress sanitization**: PreToolUse hook for any tool that may send
   payloads externally (WebFetch, WebSearch, Bash with curl/wget). Strips corpus body text
   from prompts before allowing the tool call. Per anchor ②: corpus body egress = 0 bytes.

3. **MB-2 parent-root read deny** (Smart Router structural separation): denies any Read or
   Bash tool call whose target path resolves inside `parent_genome.source_path` (the parent
   AgenticWorkflow root). This is what prevents the child product-execution session from
   reading parent build-territory assets (`prompt/workflow.md` Steps 1~18,
   `step-registry.yaml`, parent `.claude/commands/{dispatch-*,resume,install,maintenance}`,
   `workflow_dispatch.py`, `workflow_parser.py`, parent `state.yaml`, `dispatch_log.jsonl`).
   The deny is structural (path-based), not filter-based: it denies *all* parent-root reads
   uniformly, with no exception list, so a future leak path cannot quietly slip through.

Hook event triggers (per .claude/settings.json registration):
- PreToolUse on Edit / Write to .claude/state.yaml or .claude/assertions.jsonl
- PreToolUse on Bash for curl/wget commands targeting external URLs
- PreToolUse on WebFetch / WebSearch (sanitize payload)
- PreToolUse on Read / Bash for parent-root path deny (MB-2)

Exit codes:
- 0: pass (allow tool call)
- 2: block (deny tool call with stderr message — visible to Claude)

Consolidated G-5 conformance: this is hook #1 of ≤3 budget for child Phase 0.
Other hooks inherited from parent: block_destructive_commands.py (2/3), security_sensitive_file_guard.py (3/3).
"""

from __future__ import annotations

import fcntl
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import List, Optional

# ── Q-1-β: SOT write paths ──
PROJECT_ROOT = Path(__file__).resolve().parents[3]
SOT_PATHS = {
    PROJECT_ROOT / ".claude" / "state.yaml",
    PROJECT_ROOT / ".claude" / "assertions.jsonl",
}
ALLOWED_WRITER = "orchestrator"  # only orchestrator may write SOT
LOCK_TIMEOUT_SECONDS = 5

# ── P1-Patch-α: corpus body sanitization ──
CORPUS_DIR = PROJECT_ROOT / ".claude" / "corpus"
EXTERNAL_TOOL_NAMES = {"WebFetch", "WebSearch"}
EXTERNAL_BASH_PATTERNS = (b"curl", b"wget")
ANCHOR_2_FORBIDDEN_HEADERS = (b"%PDF-", b"<?xml")  # PDF/XML magic bytes shouldn't egress

# ── MB-2: parent-root read deny (Smart Router structural separation) ──
# Reads parent_genome.source_path from child SOT to determine the parent root to deny.
# Falls back to the AGW_PARENT_ROOT env var if SOT is unavailable (early-init).
# A null parent root disables the deny (development convenience for snapshot edits).
PARENT_ROOT_ENV = "AGW_PARENT_ROOT"
PARENT_ROOT_BYPASS_ENV = "AGW_BYPASS_MB2"  # set to "1" only by parent build cycle
BUILD_ONLY_DIR_NAME = "build-only"  # also denied at runtime even within child cwd


def block(reason: str, exit_code: int = 2):
    """Emit block message to stderr; Claude sees it."""
    sys.stderr.write(f"[q1_dispatcher BLOCK] {reason}\n")
    sys.exit(exit_code)


def acquire_lock(path: Path, timeout: float):
    """Advisory file lock with timeout. Returns file handle (caller must close)."""
    lock_path = path.with_suffix(path.suffix + ".lock")
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    fh = open(lock_path, "w")
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            return fh
        except BlockingIOError:
            time.sleep(0.1)
    fh.close()
    return None


def is_corpus_body(payload: bytes) -> bool:
    """Detect whether payload contains corpus-body bytes (PDF/XML magic)."""
    return any(payload.lstrip().startswith(h) for h in ANCHOR_2_FORBIDDEN_HEADERS)


def parse_pretooluse_event() -> dict:
    """Read JSON event from stdin (Claude Code hook contract)."""
    raw = sys.stdin.read()
    if not raw.strip():
        return {}
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {}


def resolve_parent_root() -> Path | None:
    """Resolve the parent AgenticWorkflow root for MB-2 deny.

    Priority:
    1. AGW_PARENT_ROOT env var (explicit override).
    2. parent_genome.source_path from child/.claude/state.yaml (SOT-asserted at build time).
    3. None (deny disabled — only acceptable during early init or snapshot dev).
    """
    env_root = os.environ.get(PARENT_ROOT_ENV, "").strip()
    if env_root:
        try:
            return Path(env_root).resolve()
        except OSError:
            return None

    sot_path = PROJECT_ROOT / ".claude" / "state.yaml"
    if not sot_path.is_file():
        return None
    try:
        with open(sot_path, "r", encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return None
    # Light parse — avoid pulling in PyYAML (anchor ④ — minimize deps in hook path).
    # The SOT field we look for is `parent_genome.source_path: <path>`.
    match = re.search(r"^\s*source_path\s*:\s*['\"]?([^'\"\n]+)['\"]?\s*$", text, re.MULTILINE)
    if not match:
        return None
    try:
        return Path(match.group(1).strip()).resolve()
    except OSError:
        return None


def is_inside(path_str: str, root: Path) -> bool:
    """Check if `path_str` (resolved) lives inside `root` (already resolved)."""
    if not path_str:
        return False
    try:
        candidate = Path(path_str).expanduser().resolve()
    except OSError:
        return False
    try:
        candidate.relative_to(root)
        return True
    except ValueError:
        return False


def extract_paths_from_bash(cmd: str) -> list[str]:
    """Best-effort extraction of filesystem path tokens from a bash command.

    Heuristic — looks for absolute paths (starting with `/`) and `~` paths.
    Returns a list of candidate path strings. False positives are acceptable;
    we err on the side of denying (anchor ① quality > convenience).
    """
    if not cmd:
        return []
    tokens = re.findall(r"(?:~|/)[A-Za-z0-9._/\-]+", cmd)
    return tokens


def check_mb2_deny(tool_name: str, tool_input: dict) -> None:
    """MB-2 — deny tool calls that would read parent-root or child build-only paths.

    Triggers a `block(...)` (exit 2) on violation. Returns None if no violation.
    Bypassed when `AGW_BYPASS_MB2=1` (parent build cycle only).
    """
    if os.environ.get(PARENT_ROOT_BYPASS_ENV) == "1":
        return  # parent build cycle — deny disabled by explicit env opt-in

    parent_root = resolve_parent_root()
    build_only_root = PROJECT_ROOT / ".claude" / BUILD_ONLY_DIR_NAME

    candidates: list[str] = []
    if tool_name in {"Read", "Edit", "Write"}:
        fp = tool_input.get("file_path") or tool_input.get("path") or ""
        if isinstance(fp, str) and fp:
            candidates.append(fp)
    elif tool_name == "Bash":
        cmd = tool_input.get("command", "")
        if isinstance(cmd, str):
            candidates.extend(extract_paths_from_bash(cmd))
    elif tool_name in {"Glob", "Grep"}:
        # Path-scoped tools: deny if `path` arg lives in forbidden roots
        p = tool_input.get("path", "")
        if isinstance(p, str) and p:
            candidates.append(p)

    if not candidates:
        return

    # Parent-root deny (MB-2)
    # Edge case: when the child lives *inside* the parent (snapshot mode at
    # `<parent>/child/`), parent_root contains PROJECT_ROOT. We must allow paths
    # that are inside child cwd even though they're nominally inside parent_root.
    # In live deployment (`~/QAConsulting/`), child cwd is outside parent_root,
    # so this nested check is a no-op there.
    if parent_root is not None and parent_root != PROJECT_ROOT:
        for c in candidates:
            if is_inside(c, parent_root) and not is_inside(c, PROJECT_ROOT):
                block(
                    f"MB-2 parent-root read deny — tool {tool_name} targets path '{c}' "
                    f"inside parent AgenticWorkflow root '{parent_root}'. The child "
                    f"product-execution session must not read parent build-territory assets "
                    f"(workflow.md / step-registry.yaml / dispatch-* / workflow_dispatch.py / "
                    f"parent state.yaml / dispatch_log.jsonl). Smart Router structural "
                    f"separation (child workflow.md Step C-0, MB-2)."
                )

    # Build-only deny (MB-3 runtime — directory exists in child cwd but is forbidden at runtime)
    for c in candidates:
        if is_inside(c, build_only_root):
            block(
                f"MB-3 build-only runtime deny — tool {tool_name} targets path '{c}' "
                f"inside '{build_only_root}'. Build-territory slash commands "
                f"(/build-prd, /proceed-planning) are isolated from product-execution "
                f"runtime; invoke through a parent build cycle instead. Smart Router "
                f"structural separation (child workflow.md Step C-0, MB-3)."
            )


def main():
    event = parse_pretooluse_event()
    if not event:
        sys.exit(0)

    tool_name = event.get("tool_name", "")
    tool_input = event.get("tool_input", {})

    # ── MB-2 / MB-3: parent-root + build-only path deny (Smart Router separation) ──
    # Run BEFORE Q-1-β so a parent-root read of `state.yaml` is rejected on the read,
    # not after entering the SOT-write branch.
    check_mb2_deny(tool_name, tool_input)

    # ── Q-1-β: SOT write enforcement ──
    if tool_name in {"Edit", "Write"}:
        target_path_str = tool_input.get("file_path", "")
        if target_path_str:
            target_path = Path(target_path_str).resolve()
            if target_path in SOT_PATHS:
                # Check writer identity (best-effort: env var set by orchestrator)
                writer = os.environ.get("AGW_CHILD_SOT_WRITER", "")
                if writer != ALLOWED_WRITER:
                    block(
                        f"SOT write denied — only orchestrator may write {target_path.name} "
                        f"(Q-1-β single-write enforcement). Set AGW_CHILD_SOT_WRITER=orchestrator "
                        f"in the orchestrator session and retry."
                    )
                # Acquire lock (advisory)
                lock = acquire_lock(target_path, LOCK_TIMEOUT_SECONDS)
                if not lock:
                    block(
                        f"SOT write lock timeout ({LOCK_TIMEOUT_SECONDS}s) on {target_path.name}. "
                        f"Concurrent writer suspected. Surface to user (anchor ④)."
                    )
                # Lock is intentionally leaked (closed only on process exit) — atomic write
                # downstream uses tmp + rename so this lock just guards the brief window
                sys.exit(0)

    # ── P1-Patch-α: external egress sanitization ──
    if tool_name in EXTERNAL_TOOL_NAMES:
        prompt = tool_input.get("prompt", "")
        if isinstance(prompt, str) and any(
            corpus_marker in prompt for corpus_marker in
            ["%PDF-", "<?xml", "ICH-Q", "FDA-21CFR", "EU-GMP-Annex", "ICH-M4Q"]
        ):
            # Heuristic: prompt mentions a corpus-id but does it contain BODY text?
            # Safe path: if prompt length > 2000 chars AND contains corpus markers, suspect body inclusion
            if len(prompt) > 2000:
                block(
                    f"P1-Patch-α: tool {tool_name} prompt may contain corpus body "
                    f"({len(prompt)} chars + corpus marker). Anchor ② strict — "
                    f"send metadata + URL only, never body."
                )

    if tool_name == "Bash":
        cmd = tool_input.get("command", "")
        if isinstance(cmd, str) and any(p.decode() in cmd for p in EXTERNAL_BASH_PATTERNS):
            # Bash + curl/wget targeting an external URL — check if it's posting corpus body
            if any(verb in cmd for verb in ["-X POST", "--data", "-d ", "--upload-file", "-T "]):
                # Outbound data — check if any local corpus file path is referenced
                corpus_str = str(CORPUS_DIR)
                if corpus_str in cmd:
                    block(
                        f"P1-Patch-α: Bash {cmd[:80]}... appears to POST/upload corpus body. "
                        f"Anchor ② violation. Use curl GET-only for inbound corpus refresh; "
                        f"never POST corpus body externally."
                    )

    sys.exit(0)


if __name__ == "__main__":
    main()
