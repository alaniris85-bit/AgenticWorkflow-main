"""
Test infrastructure for AgenticWorkflow.

Five-layer isolation (Quality First — 절대 기준 1, SOT/RLM 불변 — 절대 기준 2):
  L1 Directory  : every test runs under tmp_path; CLAUDE_PROJECT_DIR forced there.
  L2 Environment: AGW_TEST=1 / AGW_DRYRUN=1 sentinels prevent recursion.
  L3 Network    : socket creation blocked session-wide (test-internal subprocess
                  socketpairs allow-listed by default since pytest does not need them).
  L4 mtime gate : real SOT/RLM/document paths are hashed before+after the session;
                  any drift fails the run (no silent leak).
  L5 Fork       : forked_project fixture seeds tmp_path with a copy of real
                  workflow.md / hook scripts / registry / commands / agents so
                  subprocess-based E2E and dry-run tests run end-to-end without
                  touching the parent tree. shutil.copytree (the project is not a
                  git repo per environment metadata, so git worktree is not used).
"""

import hashlib
import json
import os
import shutil
import socket
import subprocess
import sys
from pathlib import Path

import pytest


PROJECT_ROOT = Path(__file__).parent.parent.resolve()
HOOK_SCRIPTS = PROJECT_ROOT / ".claude" / "hooks" / "scripts"


# ---------------------------------------------------------------------------
# L4 — protected paths: any change during the test session fails fast.
# ---------------------------------------------------------------------------

PROTECTED_PATHS = [
    PROJECT_ROOT / ".claude" / "context-snapshots" / "latest.md",
    PROJECT_ROOT / ".claude" / "context-snapshots" / "knowledge-index.jsonl",
    PROJECT_ROOT / ".claude" / "context-snapshots" / "work_log.jsonl",
    PROJECT_ROOT / ".claude" / "context-snapshots" / "sessions",
    PROJECT_ROOT / ".claude" / "context-snapshots" / ".last_save_offset",
    PROJECT_ROOT / ".claude" / "settings.json",
    PROJECT_ROOT / "AGENTS.md",
    PROJECT_ROOT / "CLAUDE.md",
    PROJECT_ROOT / "soul.md",
    PROJECT_ROOT / "DECISION-LOG.md",
    PROJECT_ROOT / ".claude" / "hooks" / "scripts",
]


def _hash_path(p):
    if not p.exists():
        return ("missing",)
    if p.is_file():
        st = p.stat()
        return ("file", st.st_size, int(st.st_mtime_ns))
    if p.is_dir():
        items = []
        for sub in sorted(p.rglob("*")):
            if sub.is_file():
                st = sub.stat()
                items.append((str(sub.relative_to(p)), st.st_size, int(st.st_mtime_ns)))
        return ("dir", tuple(items))
    return ("other",)


@pytest.fixture(scope="session", autouse=True)
def _l4_mtime_gate():
    before = {str(p): _hash_path(p) for p in PROTECTED_PATHS}
    yield
    after = {str(p): _hash_path(p) for p in PROTECTED_PATHS}
    diffs = []
    for k in before:
        if before[k] != after[k]:
            diffs.append(k)
    if diffs:
        pytest.fail(
            "L4 mtime gate VIOLATION — protected paths changed during test run:\n  "
            + "\n  ".join(diffs)
            + "\n\nReal SOT/RLM/document side effect detected. Investigation required.",
            pytrace=False,
        )


# ---------------------------------------------------------------------------
# L3 — block real network. socket.socket / socket.create_connection raise.
# ---------------------------------------------------------------------------

class _BlockedSocket:
    def __init__(self, *args, **kwargs):
        raise RuntimeError(
            "L3 network gate: socket creation blocked during tests. "
            "Use stub fixtures instead of real network calls."
        )


@pytest.fixture(scope="session", autouse=True)
def _l3_network_gate():
    original_socket = socket.socket
    original_create = socket.create_connection
    socket.socket = _BlockedSocket  # type: ignore[assignment]

    def _blocked_create(*args, **kwargs):
        raise RuntimeError("L3 network gate: create_connection blocked.")

    socket.create_connection = _blocked_create  # type: ignore[assignment]
    yield
    socket.socket = original_socket
    socket.create_connection = original_create


# ---------------------------------------------------------------------------
# L1 + L2 — directory + env isolation per test.
# ---------------------------------------------------------------------------


@pytest.fixture(autouse=True)
def isolated_project(tmp_path, monkeypatch):
    """Each test gets its own CLAUDE_PROJECT_DIR rooted at tmp_path."""
    monkeypatch.setenv("CLAUDE_PROJECT_DIR", str(tmp_path))
    monkeypatch.setenv("AGW_TEST", "1")
    monkeypatch.setenv("AGW_DRYRUN", "1")
    # Pre-create snapshot dir scaffold.
    snap_dir = tmp_path / ".claude" / "context-snapshots"
    snap_dir.mkdir(parents=True, exist_ok=True)
    return tmp_path


# ---------------------------------------------------------------------------
# Helpers — payload synthesis, fake transcripts, hook runner.
# ---------------------------------------------------------------------------


@pytest.fixture
def hook_payload():
    """Build a Claude Code hook stdin payload (JSON string)."""
    def _build(transcript_path="", session_id="test-session-id", **extra):
        payload = {
            "session_id": session_id,
            "transcript_path": transcript_path,
            "cwd": os.environ.get("CLAUDE_PROJECT_DIR", ""),
        }
        payload.update(extra)
        return json.dumps(payload)
    return _build


@pytest.fixture
def fake_transcript(tmp_path):
    """Create a JSONL transcript file. Returns its path string."""
    counter = [0]

    def _build(entries=None, size_target_kb=0):
        counter[0] += 1
        path = tmp_path / f"transcript_{counter[0]}.jsonl"
        if entries is None:
            entries = [
                {
                    "type": "user",
                    "timestamp": "2026-05-04T00:00:00.000Z",
                    "message": {"role": "user", "content": "Test user message"},
                },
                {
                    "type": "assistant",
                    "timestamp": "2026-05-04T00:00:01.000Z",
                    "message": {
                        "role": "assistant",
                        "content": [{"type": "text", "text": "Test assistant reply"}],
                    },
                },
            ]
        with path.open("w", encoding="utf-8") as f:
            for e in entries:
                f.write(json.dumps(e, ensure_ascii=False) + "\n")
            # Pad with whitespace lines if size_target_kb requested
            if size_target_kb > 0:
                pad = "\n" * 1024
                while path.stat().st_size < size_target_kb * 1024:
                    f.write(pad)
        return str(path)

    return _build


@pytest.fixture
def run_hook():
    """Run a hook script as subprocess; return CompletedProcess.

    Inherits env (so CLAUDE_PROJECT_DIR / AGW_TEST set by isolated_project apply).
    Blocks network at the parent level only — subprocess inherits OS sockets;
    relying on hook scripts being filesystem-only (verified by inspection of
    save_context / restore_context / update_work_log / generate_context_summary).
    """
    def _run(script_name, stdin_data="", args=None, timeout=20, extra_env=None):
        script_path = HOOK_SCRIPTS / script_name
        cmd = [sys.executable, str(script_path)]
        if args:
            cmd.extend(args)
        env = dict(os.environ)
        if extra_env:
            env.update(extra_env)
        return subprocess.run(
            cmd,
            input=stdin_data,
            text=True,
            capture_output=True,
            timeout=timeout,
            env=env,
        )
    return _run


@pytest.fixture
def snapshot_dir(isolated_project):
    """Convenience: the .claude/context-snapshots/ inside the isolated project."""
    return isolated_project / ".claude" / "context-snapshots"


@pytest.fixture
def project_root():
    """Real project root — used by tests that need to read source-of-truth files."""
    return PROJECT_ROOT


@pytest.fixture
def hook_scripts_dir():
    """Real hooks/scripts directory."""
    return HOOK_SCRIPTS


# ---------------------------------------------------------------------------
# L5 — fork the real project into the isolated tmp_path so subprocess-based
# tests (T3 dry-run, T4 E2E) can invoke hook scripts that resolve project_root
# via __file__ without touching the parent tree.
#
# Selection rationale: copy only the assets that hook scripts read at runtime.
# - prompt/workflow.md       : workflow source (parser + dispatcher input)
# - step-registry.yaml       : parser output / dispatcher gate
# - .claude/hooks/scripts/   : the executable scripts themselves
# - .claude/commands/        : slash-command bodies (read by setup_init.py)
# - .claude/agents/          : sub-agent specs (read by maintenance / parser)
# - prompt-runner/manifest.json + prompts/ : F9 regression source
#
# Excluded: .claude/context-snapshots/ (per-test scaffolds itself), .claude/
# corpus/ (large, not exercised by these tests), outputs/ (generated).
# ---------------------------------------------------------------------------


def _fork_assets(project_root: Path, fork: Path) -> dict:
    """Copy the asset set required by hook subprocess execution. Returns counts."""
    counts = {"files": 0, "dirs": 0, "skipped": 0}

    def _copy_file(src: Path, dst: Path) -> None:
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.exists():
            shutil.copy2(src, dst)
            counts["files"] += 1
        else:
            counts["skipped"] += 1

    def _copy_dir(src: Path, dst: Path) -> None:
        if src.exists() and src.is_dir():
            shutil.copytree(src, dst, dirs_exist_ok=True)
            counts["dirs"] += 1
        else:
            counts["skipped"] += 1

    # Required minimal set
    _copy_file(project_root / "prompt" / "workflow.md", fork / "prompt" / "workflow.md")
    _copy_file(project_root / "step-registry.yaml", fork / "step-registry.yaml")
    _copy_dir(project_root / ".claude" / "hooks", fork / ".claude" / "hooks")
    _copy_dir(project_root / ".claude" / "commands", fork / ".claude" / "commands")
    _copy_dir(project_root / ".claude" / "agents", fork / ".claude" / "agents")

    # Optional set (used by F9 prompt-runner tests + T4 E2E /verify-prompts link)
    _copy_file(
        project_root / "prompt-runner" / "manifest.json",
        fork / "prompt-runner" / "manifest.json",
    )
    _copy_file(
        project_root / "prompt-runner" / "run.py",
        fork / "prompt-runner" / "run.py",
    )
    _copy_file(
        project_root / "prompt-runner" / "prompt_extractor.py",
        fork / "prompt-runner" / "prompt_extractor.py",
    )
    _copy_dir(
        project_root / "prompt-runner" / "prompts",
        fork / "prompt-runner" / "prompts",
    )
    return counts


@pytest.fixture
def forked_project(isolated_project, project_root):
    """L5 — full project fork seeded into tmp_path.

    The fork is independent of the parent tree. Subprocess-based tests
    (T3 dry-run, T4 E2E) point CLAUDE_PROJECT_DIR at the fork and invoke
    hook scripts from the fork. The L4 mtime gate ensures the parent tree
    is unchanged at session end.

    Yields the fork root (Path). Cleanup is automatic via tmp_path teardown.
    """
    counts = _fork_assets(project_root, isolated_project)
    # Sanity: workflow.md and hook scripts must exist for downstream tests.
    assert (isolated_project / "prompt" / "workflow.md").exists(), \
        f"L5 fork missing prompt/workflow.md (counts={counts})"
    assert (isolated_project / ".claude" / "hooks" / "scripts" / "workflow_dispatch.py").exists(), \
        f"L5 fork missing workflow_dispatch.py (counts={counts})"
    return isolated_project


@pytest.fixture
def run_hook_forked(forked_project):
    """Run a hook script FROM the fork (L5). Distinct from `run_hook` which
    invokes the parent-tree script. CLAUDE_PROJECT_DIR is set to the fork.
    """
    def _run(script_name, stdin_data="", args=None, timeout=30, extra_env=None):
        script_path = forked_project / ".claude" / "hooks" / "scripts" / script_name
        cmd = [sys.executable, str(script_path)]
        if args:
            cmd.extend(args)
        env = dict(os.environ)
        env["CLAUDE_PROJECT_DIR"] = str(forked_project)
        if extra_env:
            env.update(extra_env)
        return subprocess.run(
            cmd,
            input=stdin_data,
            text=True,
            capture_output=True,
            timeout=timeout,
            env=env,
        )
    return _run
