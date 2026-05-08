"""T4 — Process-level E2E (β interpretation per D-1).

Slash commands themselves are .md instructions for Claude; their *executable
core* is the python script each command invokes. We exercise the script chain
end-to-end against the L5 fork:

    /install         → setup_init.py            (infra validation)
    /resume          → workflow_parser.py       (8-axis dry-run + registry emit)
    /dispatch-all    → workflow_dispatch.py     (Steps 1..18 stub-mode)
    /verify-prompts  → prompt-runner/run.py --verify  (110 prompt integrity)

Real LLM invocation (/run-prompts proper) is deferred per D-3: we exercise the
*--verify path* which is fully deterministic. Real-mode dispatch is exercised
only through the dual-gate signal-return path; no actual sub-agent is called.

Isolation contract:
  - L1 tmp_path (autouse)
  - L4 mtime gate (autouse session)  — fails the run if parent SOT changes
  - L5 fork                          — hook scripts execute against fork
"""

import json
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.e2e


# ---------------------------------------------------------------------------
# Subprocess helper — pinned to the fork
# ---------------------------------------------------------------------------


def _run(script_relpath, fork: Path, *args, stdin="", timeout=60, env_extra=None):
    """Run a script inside the fork via subprocess. Inherits L1+L2 env."""
    import os
    cmd = [sys.executable, str(fork / script_relpath), *args]
    env = dict(os.environ)
    env["CLAUDE_PROJECT_DIR"] = str(fork)
    env.setdefault("AGW_TEST", "1")
    if env_extra:
        env.update(env_extra)
    return subprocess.run(
        cmd,
        input=stdin,
        text=True,
        capture_output=True,
        timeout=timeout,
        env=env,
    )


# ---------------------------------------------------------------------------
# Step 1 — /install (setup_init.py)
# ---------------------------------------------------------------------------


def test_install_setup_init_writes_log_in_fork(forked_project):
    """setup_init.py reads JSON from stdin, validates infra, writes
    .claude/hooks/setup.init.log inside the fork. Exit 0 on healthy fork
    (or 2 with non-blocking warnings — but log MUST exist either way)."""
    payload = json.dumps({"cwd": str(forked_project), "session_id": "e2e-install"})
    proc = _run(".claude/hooks/scripts/setup_init.py", forked_project, stdin=payload, timeout=30)
    # Log presence is the contract; exit code can be 0 or 2 depending on env warnings.
    log_path = forked_project / ".claude" / "hooks" / "setup.init.log"
    assert log_path.exists(), (
        f"setup.init.log not created. exit={proc.returncode} stderr={proc.stderr[:400]}"
    )
    log_text = log_path.read_text(encoding="utf-8")
    assert "Summary:" in log_text or "passed" in log_text


# ---------------------------------------------------------------------------
# Step 2 — /resume (workflow_parser.py --emit-registry)
# ---------------------------------------------------------------------------


def test_resume_emits_registry_in_fork(forked_project):
    """Removing the seeded registry then running /resume regenerates it
    against fork's workflow.md — proving end-to-end parser → registry flow."""
    registry = forked_project / "step-registry.yaml"
    if registry.exists():
        registry.unlink()
    proc = _run(
        ".claude/hooks/scripts/workflow_parser.py",
        forked_project,
        "--emit-registry",
        timeout=20,
    )
    assert proc.returncode == 0, (
        f"workflow_parser exit {proc.returncode}\nstdout={proc.stdout[:400]}\n"
        f"stderr={proc.stderr[:400]}"
    )
    assert registry.exists(), "step-registry.yaml was not emitted"
    text = registry.read_text(encoding="utf-8")
    assert "READ-ONLY METADATA" in text, "registry missing read-only marker"
    assert "total_steps: 18" in text


def test_resume_idempotent(forked_project):
    """Running /resume twice yields a stable registry (no spurious diff)."""
    registry = forked_project / "step-registry.yaml"
    if registry.exists():
        registry.unlink()
    p1 = _run(".claude/hooks/scripts/workflow_parser.py", forked_project, "--emit-registry")
    assert p1.returncode == 0
    first = registry.read_text(encoding="utf-8")
    p2 = _run(".claude/hooks/scripts/workflow_parser.py", forked_project, "--emit-registry")
    assert p2.returncode == 0
    second = registry.read_text(encoding="utf-8")
    # Generated_at line may vary; strip it before compare.
    def _strip_ts(t):
        return "\n".join(
            ln for ln in t.splitlines() if "generated" not in ln.lower()
        )
    assert _strip_ts(first) == _strip_ts(second), "registry not idempotent"


# ---------------------------------------------------------------------------
# Step 3 — /dispatch-all (workflow_dispatch.py --all --mode stub)
# ---------------------------------------------------------------------------


def test_dispatch_all_stub_18_steps_via_subprocess(forked_project):
    """Subprocess CLI invocation matches the in-process dispatcher tests."""
    proc = _run(
        ".claude/hooks/scripts/workflow_dispatch.py",
        forked_project,
        "--all",
        "--mode", "stub",
        "--json",
        timeout=60,
    )
    assert proc.returncode == 0, (
        f"dispatch-all exit {proc.returncode}\nstderr={proc.stderr[:400]}"
    )
    report = json.loads(proc.stdout)
    assert report["total_dispatched"] == 18
    assert report["total_aborted"] == 0
    assert report["first_abort_step"] is None


def test_dispatch_all_human_readable_output(forked_project):
    """Without --json, output is the human-readable summary (sanity)."""
    proc = _run(
        ".claude/hooks/scripts/workflow_dispatch.py",
        forked_project,
        "--all",
        "--mode", "stub",
        timeout=60,
    )
    assert proc.returncode == 0
    assert "Dispatched" in proc.stdout or "All Steps" in proc.stdout


# ---------------------------------------------------------------------------
# Step 4 — /verify-prompts (prompt-runner/run.py --verify)
# ---------------------------------------------------------------------------


def test_verify_prompts_passes_for_all_110(forked_project):
    """Verifies the 110 prompt files seeded in the fork are intact —
    F9 smoke check at the chain level. Post DF-1 fix, runs on Python 3.9+."""
    proc = _run(
        "prompt-runner/run.py",
        forked_project,
        "--verify",
        timeout=30,
    )
    assert proc.returncode == 0, (
        f"--verify exit {proc.returncode}\nstdout={proc.stdout[:400]}\n"
        f"stderr={proc.stderr[:400]}"
    )
    combined = (proc.stdout + proc.stderr).lower()
    for marker in ("traceback", "exception:"):
        assert marker not in combined, f"--verify produced {marker} in output"


def test_prompt_runner_imports_on_python_3_9_plus(forked_project):
    """Regression guard for DF-1: run.py must import cleanly without PEP 604
    union types. Captures the fix so a future PEP-604 reintroduction trips
    this test instead of crashing /verify-prompts and /run-prompts."""
    proc = _run("prompt-runner/run.py", forked_project, "--help", timeout=10)
    assert proc.returncode == 0, (
        f"run.py --help exit {proc.returncode}\nstderr={proc.stderr[:400]}"
    )
    assert "unsupported operand type(s) for |" not in proc.stderr
    assert "usage:" in proc.stdout.lower() or "usage:" in proc.stderr.lower()


# ---------------------------------------------------------------------------
# Step 5 — full chain in order, single L5 fork
# ---------------------------------------------------------------------------


def test_full_chain_install_resume_dispatch_verify(forked_project):
    """End-to-end ordering check: each link's exit/output unblocks the next.

    Must not write to parent. The L4 session-level gate already enforces this
    invariant; this test additionally asserts all artifacts land inside fork.
    """
    payload = json.dumps({"cwd": str(forked_project), "session_id": "e2e-chain"})
    p_install = _run(".claude/hooks/scripts/setup_init.py", forked_project, stdin=payload)
    assert (forked_project / ".claude" / "hooks" / "setup.init.log").exists()

    (forked_project / "step-registry.yaml").unlink()
    p_resume = _run(
        ".claude/hooks/scripts/workflow_parser.py", forked_project, "--emit-registry",
    )
    assert p_resume.returncode == 0
    assert (forked_project / "step-registry.yaml").exists()

    p_disp = _run(
        ".claude/hooks/scripts/workflow_dispatch.py", forked_project,
        "--all", "--mode", "stub", "--json", timeout=60,
    )
    assert p_disp.returncode == 0
    disp_report = json.loads(p_disp.stdout)
    assert disp_report["total_dispatched"] == 18

    p_verify = _run("prompt-runner/run.py", forked_project, "--verify", timeout=30)
    assert p_verify.returncode == 0

    # All artifacts must live inside the fork
    dispatch_log = forked_project / ".claude" / "context-snapshots" / "dispatch_log.jsonl"
    assert dispatch_log.exists()


# ---------------------------------------------------------------------------
# Step 6 — L4 negative test: confirm fork isolation forbids parent writes
# ---------------------------------------------------------------------------


def test_dispatch_does_not_touch_parent_paths(forked_project, project_root):
    """The dispatcher run on the fork must not produce *any* artifact under
    the real project root that wasn't already there."""
    parent_dispatch_log = (
        project_root / ".claude" / "context-snapshots" / "dispatch_log.jsonl"
    )
    parent_existed = parent_dispatch_log.exists()
    parent_mtime = parent_dispatch_log.stat().st_mtime if parent_existed else None

    proc = _run(
        ".claude/hooks/scripts/workflow_dispatch.py",
        forked_project, "--all", "--mode", "stub", "--json", timeout=60,
    )
    assert proc.returncode == 0

    if parent_existed:
        # mtime must NOT have advanced
        assert parent_dispatch_log.stat().st_mtime == parent_mtime, (
            "parent dispatch_log.jsonl was modified by fork-scoped run"
        )
    else:
        assert not parent_dispatch_log.exists(), (
            "parent dispatch_log.jsonl was created by fork-scoped run"
        )


# ---------------------------------------------------------------------------
# Step 7 — Real-mode signal path (D-3: signal only, no LLM)
# ---------------------------------------------------------------------------


def test_real_mode_dual_gate_via_subprocess(forked_project):
    """End-to-end real-mode subprocess invocation with both gates open.
    Returns a signal — never invokes a sub-agent process."""
    proc = _run(
        ".claude/hooks/scripts/workflow_dispatch.py",
        forked_project,
        "--step", "3",
        "--mode", "real",
        "--allow-real",
        "--json",
        timeout=20,
        env_extra={"AGW_DISPATCH_REAL": "1"},
    )
    assert proc.returncode == 0
    report = json.loads(proc.stdout)
    assert report["outcome"] == "ok"
    assert report["mode"] == "real"
    assert report["signal"]["dispatch_action"] == "sub-agent"
    assert report["signal"]["agent_name"] == "corpus-loader"


def test_real_mode_blocked_without_env_var(forked_project, monkeypatch):
    """Even with --allow-real, missing AGW_DISPATCH_REAL=1 blocks dispatch."""
    monkeypatch.delenv("AGW_DISPATCH_REAL", raising=False)
    proc = _run(
        ".claude/hooks/scripts/workflow_dispatch.py",
        forked_project,
        "--step", "3",
        "--mode", "real",
        "--allow-real",
        "--json",
        timeout=20,
    )
    # exit 2 because abort outcome
    assert proc.returncode == 2
    report = json.loads(proc.stdout)
    assert report["outcome"] == "abort"
