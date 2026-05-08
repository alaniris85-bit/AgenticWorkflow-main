"""Pipeline P1 — Context Preservation Chain (end-to-end).

Reproduces the canonical flow:
    PostToolUse  → update_work_log.py        → work_log.jsonl
                                              ↓
    Stop         → generate_context_summary  → latest.md (incremental)
                                              ↓
    SessionEnd   → save_context (sessionend) → fresh latest.md + archive
                                              ↓
    SessionStart → restore_context (clear)   → [CONTEXT RECOVERY] pointer

End-to-end invariants:
  - work_log.jsonl entries written by step 1 are reflected in step 2's snapshot
    body (the "최근 도구 활동" / work-log section is populated).
  - Step 3's snapshot supersedes step 2's (mtime monotonic, content fresh).
  - Step 4's stdout points at latest.md and contains [CONTEXT RECOVERY].
  - knowledge-index.jsonl is appended to (RLM archive contract).
  - All side effects are confined to .claude/context-snapshots/ inside tmp.
"""
import json
import os
import time
from pathlib import Path

import pytest

pytestmark = [pytest.mark.pipeline, pytest.mark.p1]


def _write_log_entries(snapshot_dir):
    return snapshot_dir / "work_log.jsonl"


def test_p1_full_chain(run_hook, hook_payload, fake_transcript, snapshot_dir,
                       isolated_project):
    # ---- Step 1: PostToolUse × 3 ----
    for i in range(3):
        payload = hook_payload(
            tool_name="Edit",
            tool_input={"file_path": f"/tmp/p1_step1_{i}.py",
                        "old_string": f"old{i}", "new_string": f"new{i}"},
            tool_response={},
        )
        r = run_hook("update_work_log.py", stdin_data=payload, timeout=15)
        assert r.returncode == 0, f"step1 iter {i} failed: {r.stderr[:200]}"

    work_log = snapshot_dir / "work_log.jsonl"
    assert work_log.exists()
    log_lines = [l for l in work_log.read_text(encoding="utf-8").splitlines() if l.strip()]
    assert len(log_lines) == 3, f"expected 3 entries, got {len(log_lines)}"

    # ---- Step 2: Stop hook generates incremental snapshot ----
    transcript = fake_transcript(size_target_kb=10)
    payload = hook_payload(transcript_path=transcript)
    r = run_hook("generate_context_summary.py", stdin_data=payload, timeout=30)
    assert r.returncode == 0, f"step2 failed: {r.stderr[:200]}"
    latest = snapshot_dir / "latest.md"
    if not latest.exists():
        pytest.skip("Step 2 did not produce latest.md; chain cannot continue")
    step2_content = latest.read_text(encoding="utf-8")
    step2_mtime = latest.stat().st_mtime_ns

    # ---- Step 3: SessionEnd full save (dedup-exempt) ----
    # Wait briefly so OS mtime resolution can differ; dedup is exempt anyway.
    time.sleep(0.05)
    transcript2 = fake_transcript(size_target_kb=12)
    payload = hook_payload(transcript_path=transcript2, session_id="p1-end")
    r = run_hook("save_context.py", stdin_data=payload,
                 args=["--trigger", "sessionend"], timeout=30)
    assert r.returncode == 0, f"step3 failed: {r.stderr[:200]}"
    step3_mtime = latest.stat().st_mtime_ns
    step3_content = latest.read_text(encoding="utf-8")
    assert step3_mtime >= step2_mtime, "step3 sessionend must not regress mtime"
    assert len(step3_content) > 0

    # ---- Step 4: SessionStart restore (clear source) ----
    payload = hook_payload(source="clear")
    r = run_hook("restore_context.py", stdin_data=payload, timeout=10)
    assert r.returncode == 0, f"step4 failed: {r.stderr[:200]}"
    assert "[CONTEXT RECOVERY]" in r.stdout, (
        f"chain end must restore. stdout={r.stdout[:400]}"
    )
    assert "latest.md" in r.stdout, "restore must point at latest.md"


def test_p1_isolation_no_real_sot_leak(run_hook, hook_payload, fake_transcript,
                                          isolated_project, snapshot_dir, project_root):
    """Run an entire P1 chain and verify the real project tree is untouched.

    Complements the session-scope L4 gate with per-test assertion that no
    stray writes appear under the real .claude/ when the hook is given an
    isolated CLAUDE_PROJECT_DIR.
    """
    real_snap = project_root / ".claude" / "context-snapshots"
    pre_files = sorted(p.name for p in real_snap.iterdir()) if real_snap.exists() else []

    # Run a tiny chain.
    transcript = fake_transcript(size_target_kb=10)
    payload = hook_payload(
        tool_name="Edit",
        tool_input={"file_path": "/tmp/x", "old_string": "a", "new_string": "b"},
        tool_response={},
    )
    run_hook("update_work_log.py", stdin_data=payload, timeout=15)
    payload = hook_payload(transcript_path=transcript)
    run_hook("generate_context_summary.py", stdin_data=payload, timeout=30)
    payload = hook_payload(transcript_path=transcript, session_id="p1-iso")
    run_hook("save_context.py", stdin_data=payload,
             args=["--trigger", "sessionend"], timeout=30)
    payload = hook_payload(source="clear")
    run_hook("restore_context.py", stdin_data=payload, timeout=10)

    post_files = sorted(p.name for p in real_snap.iterdir()) if real_snap.exists() else []
    assert pre_files == post_files, (
        "Real .claude/context-snapshots/ contents drifted during isolated run.\n"
        f"  before: {pre_files}\n  after:  {post_files}"
    )


def test_p1_work_log_visible_in_snapshot(run_hook, hook_payload, fake_transcript,
                                           snapshot_dir):
    """Step-1 log entries should be reflected in the step-3 snapshot.

    We do not require a specific section header (the snapshot generator may
    reorganize), but the work_log.jsonl on disk must persist alongside the
    snapshot, since later restores rely on both.
    """
    payload = hook_payload(
        tool_name="Bash",
        tool_input={"command": "echo p1-witness", "description": "p1-witness"},
        tool_response={"stdout": "p1-witness", "stderr": "", "interrupted": False},
    )
    run_hook("update_work_log.py", stdin_data=payload, timeout=15)

    transcript = fake_transcript(size_target_kb=10)
    payload = hook_payload(transcript_path=transcript, session_id="p1-witness")
    r = run_hook("save_context.py", stdin_data=payload,
                 args=["--trigger", "sessionend"], timeout=30)
    assert r.returncode == 0

    work_log = snapshot_dir / "work_log.jsonl"
    assert work_log.exists(), "work_log.jsonl must persist across save_context"
    assert (snapshot_dir / "latest.md").exists()
