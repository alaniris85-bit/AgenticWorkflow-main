"""
Hook integration tests for workflow_dispatch.py — stub-mode dispatcher.

Coverage:
  - Stub dispatch happy path (events appended, log header present)
  - Abort when registry absent
  - Abort when registry stale (drift)
  - Abort when step_id out of range
  - Real-mode hard-block without AGW_DISPATCH_REAL
  - Real-mode raises NotImplementedError when fully gated
  - last_incomplete_step detects unmatched start
  - dispatch_log.jsonl meta-header present on first write
  - Concurrent appends serialized via fcntl.flock
  - registry.yaml READ-ONLY METADATA header preserved across dispatches
"""

import json
import os
import sys
import threading
import time
from pathlib import Path

import pytest


sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[2] / ".claude" / "hooks" / "scripts"),
)
from workflow_dispatch import (  # noqa: E402
    dispatch_step,
    dispatch_all_steps,
    append_event,
    last_incomplete_step,
    write_notice,
    real_mode_signal,
    _classify_autopilot_state,
    DISPATCH_LOG_META_HEADER,
    NOTICES_DIR_NAME,
    STEP_AGENT_MAP,
)


# =============================================================================
# Fixture helpers
# =============================================================================

REGISTRY_HEADER = (
    "# step-registry.yaml — READ-ONLY METADATA\n"
    "#   - Parent runtime state lives in .claude/context-snapshots/latest.md.\n"
    "#   - Child workflow runtime state will live in .claude/state.yaml.\n"
)


def _build_minimal_registry():
    """Synthetic step-registry.yaml content with 18 steps."""
    lines = [REGISTRY_HEADER, "workflow_source: prompt/workflow.md", "total_steps: 18",
             "phases:",
             "  - phase_id: 1", '    name: "Research"', "    line: 100",
             "  - phase_id: 2", '    name: "Planning"', "    line: 200",
             "  - phase_id: 3", '    name: "Implementation"', "    line: 300",
             "steps:"]
    for i in range(1, 19):
        if i <= 5:
            phase_name = "Research"
        elif i <= 10:
            phase_name = "Planning"
        else:
            phase_name = "Implementation"
        is_human = "true" if i in (2, 10) else "false"
        lines += [
            f"  - step_id: {i}",
            f'    title: "Step {i} title"',
            f"    line: {100 + i * 10}",
            f"    phase_id: {1 if i <= 5 else 2 if i <= 10 else 3}",
            f'    phase_name: "{phase_name}"',
            f"    is_human: {is_human}",
            f"    sub_section_count: 0",
        ]
    return "\n".join(lines) + "\n"


@pytest.fixture
def project_setup(tmp_path):
    """Create synthetic project with workflow.md and registry.yaml. Registry is
    written AFTER workflow.md, so registry mtime > workflow mtime → fresh."""
    (tmp_path / "prompt").mkdir()
    wf = tmp_path / "prompt" / "workflow.md"
    wf.write_text("# dummy workflow\n", encoding="utf-8")
    # Force workflow.md older than registry by 1s
    past = time.time() - 1
    os.utime(wf, (past, past))
    reg = tmp_path / "step-registry.yaml"
    reg.write_text(_build_minimal_registry(), encoding="utf-8")
    return tmp_path


@pytest.fixture
def log_path(project_setup):
    return project_setup / ".claude" / "context-snapshots" / "dispatch_log.jsonl"


# =============================================================================
# Happy path
# =============================================================================

def test_stub_dispatch_step1_succeeds(project_setup, log_path):
    report = dispatch_step(step_id=1, mode="stub", project_root=project_setup)
    assert report["outcome"] == "ok"
    assert report["step_id"] == 1
    assert report["phase"] == "Research"
    assert report["mode"] == "stub"
    assert report["events_appended"] == 2
    assert log_path.exists()


def test_stub_dispatch_appends_two_events(project_setup, log_path):
    dispatch_step(step_id=3, mode="stub", project_root=project_setup)
    lines = [
        json.loads(line)
        for line in log_path.read_text(encoding="utf-8").splitlines()
        if line and not line.startswith("#")
    ]
    assert len(lines) == 2
    assert lines[0]["event"] == "dispatch_started"
    assert lines[1]["event"] == "dispatch_completed"
    assert lines[0]["step_id"] == 3
    assert lines[1]["step_id"] == 3
    assert lines[0]["mode"] == "stub"
    assert lines[1]["mode"] == "stub"
    assert lines[0]["session_id"] == lines[1]["session_id"]


def test_stub_dispatch_human_step_carries_marker(project_setup, log_path):
    """Step 2 is (human) — registry says is_human=true."""
    report = dispatch_step(step_id=2, mode="stub", project_root=project_setup)
    assert report["outcome"] == "ok"
    assert report["is_human"] is True


def test_log_meta_header_present_on_first_write(project_setup, log_path):
    dispatch_step(step_id=1, mode="stub", project_root=project_setup)
    head = log_path.read_text(encoding="utf-8").split("\n", 1)[0]
    assert head.startswith("#")
    assert "NOT a SOT" in head


def test_log_header_not_duplicated_on_subsequent_writes(project_setup, log_path):
    dispatch_step(step_id=1, mode="stub", project_root=project_setup)
    dispatch_step(step_id=2, mode="stub", project_root=project_setup)
    content = log_path.read_text(encoding="utf-8")
    # Header should appear exactly once.
    assert content.count(DISPATCH_LOG_META_HEADER) == 1


# =============================================================================
# Abort cases
# =============================================================================

def test_abort_when_registry_absent(tmp_path):
    """No step-registry.yaml → abort with /resume hint."""
    (tmp_path / "prompt").mkdir()
    (tmp_path / "prompt" / "workflow.md").write_text("dummy", encoding="utf-8")
    report = dispatch_step(step_id=1, mode="stub", project_root=tmp_path)
    assert report["outcome"] == "abort"
    assert "step-registry.yaml" in report["reason"]
    assert "/resume" in report["reason"]


def test_abort_when_workflow_absent(tmp_path):
    """No prompt/workflow.md → abort."""
    report = dispatch_step(step_id=1, mode="stub", project_root=tmp_path)
    assert report["outcome"] == "abort"
    assert "workflow.md not found" in report["reason"]


def test_abort_when_registry_stale(tmp_path):
    """workflow.md newer than registry → abort with /resume hint."""
    (tmp_path / "prompt").mkdir()
    reg = tmp_path / "step-registry.yaml"
    reg.write_text(_build_minimal_registry(), encoding="utf-8")
    past = time.time() - 60
    os.utime(reg, (past, past))
    wf = tmp_path / "prompt" / "workflow.md"
    wf.write_text("dummy", encoding="utf-8")
    # workflow.md mtime is now → newer than registry
    report = dispatch_step(step_id=1, mode="stub", project_root=tmp_path)
    assert report["outcome"] == "abort"
    assert "stale" in report["reason"]
    assert "/resume" in report["reason"]


def test_abort_when_step_out_of_range(project_setup):
    """Step 99 doesn't exist in registry → abort."""
    report = dispatch_step(step_id=99, mode="stub", project_root=project_setup)
    assert report["outcome"] == "abort"
    assert "Step 99 not found" in report["reason"]


def test_abort_on_unknown_mode(project_setup):
    report = dispatch_step(step_id=1, mode="invalid", project_root=project_setup)
    assert report["outcome"] == "abort"
    assert "unknown mode" in report["reason"]


# =============================================================================
# Real-mode hard-block
# =============================================================================

def test_real_mode_blocked_without_allow_real(project_setup):
    """--mode=real but no allow_real flag → abort."""
    report = dispatch_step(
        step_id=1, mode="real", project_root=project_setup, allow_real=False
    )
    assert report["outcome"] == "abort"
    assert "real-mode" in report["reason"]
    assert "AGW_DISPATCH_REAL" in report["reason"]


def test_real_mode_returns_signal_when_fully_gated(project_setup):
    """PR-3 / ADR-055 — real-mode dispatch returns a SIGNAL, not raises.

    Replaces the legacy NotImplementedError test. Per the signal architecture,
    the dispatcher is no longer the actor — it returns dispatch_action +
    agent_name and the orchestrator (Claude session) executes externally.
    """
    report = dispatch_step(
        step_id=1, mode="real", project_root=project_setup, allow_real=True
    )
    assert report["outcome"] == "ok"
    assert report["mode"] == "real"
    assert report["events_appended"] == 2
    assert "signal" in report
    assert report["signal"]["dispatch_action"] == "orchestrator-direct"
    assert report["signal"]["agent_name"] == "orchestrator"
    assert report["signal"]["step_id"] == 1


# =============================================================================
# Restart safety
# =============================================================================

def test_last_incomplete_step_returns_none_on_clean_log(project_setup, log_path):
    dispatch_step(step_id=1, mode="stub", project_root=project_setup)
    dispatch_step(step_id=2, mode="stub", project_root=project_setup)
    assert last_incomplete_step(log_path) is None


def test_last_incomplete_step_finds_unmatched_start(project_setup, log_path):
    """If we manually append a 'started' without completing, detect it."""
    dispatch_step(step_id=1, mode="stub", project_root=project_setup)
    dispatch_step(step_id=2, mode="stub", project_root=project_setup)
    # Inject an unmatched start for step 5
    append_event(log_path, {
        "ts": "2026-05-06T22:00:00Z",
        "step_id": 5,
        "event": "dispatch_started",
        "mode": "stub",
        "session_id": "test",
    })
    assert last_incomplete_step(log_path) == 5


def test_last_incomplete_step_handles_missing_log(tmp_path):
    """Non-existent log → None."""
    assert last_incomplete_step(tmp_path / "nonexistent.jsonl") is None


def test_last_incomplete_step_skips_meta_header(project_setup, log_path):
    dispatch_step(step_id=1, mode="stub", project_root=project_setup)
    # Header is line 1; no false positive
    assert last_incomplete_step(log_path) is None


# =============================================================================
# Concurrency
# =============================================================================

def test_concurrent_appends_serialize(project_setup, log_path):
    """N concurrent dispatches → all events recorded, no corruption."""
    N = 8
    threads = []
    errors = []

    def _dispatch(i):
        try:
            r = dispatch_step(
                step_id=(i % 18) + 1,
                mode="stub",
                project_root=project_setup,
                session_id=f"thread-{i}",
            )
            if r["outcome"] != "ok":
                errors.append(r)
        except Exception as e:
            errors.append(e)

    for i in range(N):
        t = threading.Thread(target=_dispatch, args=(i,))
        threads.append(t)
        t.start()
    for t in threads:
        t.join(timeout=10)

    assert not errors, f"errors: {errors}"
    # Each dispatch appends 2 events. N dispatches → 2N events.
    raw_lines = log_path.read_text(encoding="utf-8").splitlines()
    event_lines = [
        line for line in raw_lines
        if line and not line.startswith("#")
    ]
    assert len(event_lines) == 2 * N
    # Every line is valid JSON (no torn writes).
    for line in event_lines:
        json.loads(line)


# =============================================================================
# ADR-054 invariant: registry header preserved
# =============================================================================

def test_registry_readonly_header_unchanged_across_dispatches(project_setup):
    """Dispatch must NEVER modify step-registry.yaml."""
    reg_path = project_setup / "step-registry.yaml"
    before = reg_path.read_text(encoding="utf-8")
    before_mtime = reg_path.stat().st_mtime
    for sid in (1, 5, 10, 18):
        dispatch_step(step_id=sid, mode="stub", project_root=project_setup)
    after = reg_path.read_text(encoding="utf-8")
    after_mtime = reg_path.stat().st_mtime
    assert before == after, "registry content changed"
    assert before_mtime == after_mtime, "registry mtime changed"


def test_dispatch_does_not_touch_workflow_md(project_setup):
    """Dispatch must NEVER modify prompt/workflow.md."""
    wf = project_setup / "prompt" / "workflow.md"
    before_mtime = wf.stat().st_mtime
    dispatch_step(step_id=1, mode="stub", project_root=project_setup)
    after_mtime = wf.stat().st_mtime
    assert before_mtime == after_mtime


# =============================================================================
# Sequential dispatch (D-stub: --all)
# =============================================================================

def test_dispatch_all_18_steps_succeeds(project_setup, log_path):
    agg = dispatch_all_steps(project_root=project_setup, mode="stub")
    assert agg["total_dispatched"] == 18
    assert agg["total_aborted"] == 0
    assert agg["first_abort_step"] is None
    assert agg["start_step"] == 1
    assert agg["end_step"] == 18
    assert len(agg["outcomes"]) == 18


def test_dispatch_all_shares_single_session_id(project_setup, log_path):
    """All 18 dispatched Steps must share the same session_id."""
    agg = dispatch_all_steps(project_root=project_setup, mode="stub")
    session_ids = {o["session_id"] for o in agg["outcomes"] if o.get("outcome") == "ok"}
    assert len(session_ids) == 1
    assert agg["session_id"] in session_ids


def test_dispatch_all_log_has_36_events(project_setup, log_path):
    """18 Steps × 2 events (started+completed) = 36 events in log."""
    dispatch_all_steps(project_root=project_setup, mode="stub")
    events = [
        json.loads(line)
        for line in log_path.read_text(encoding="utf-8").splitlines()
        if line and not line.startswith("#")
    ]
    assert len(events) == 36
    assert sum(1 for e in events if e["event"] == "dispatch_started") == 18
    assert sum(1 for e in events if e["event"] == "dispatch_completed") == 18


def test_dispatch_all_aborts_on_stale_registry(tmp_path):
    """If registry is stale, --all aborts at first Step (no progress)."""
    (tmp_path / "prompt").mkdir()
    reg = tmp_path / "step-registry.yaml"
    reg.write_text(_build_minimal_registry(), encoding="utf-8")
    past = time.time() - 60
    os.utime(reg, (past, past))
    wf = tmp_path / "prompt" / "workflow.md"
    wf.write_text("dummy", encoding="utf-8")
    agg = dispatch_all_steps(project_root=tmp_path, mode="stub")
    assert agg["total_dispatched"] == 0
    assert agg["total_aborted"] == 1
    assert agg["first_abort_step"] == 1


def test_dispatch_all_partial_range(project_setup, log_path):
    """--start=5 --end=10 dispatches only Steps 5..10 (6 steps)."""
    agg = dispatch_all_steps(
        project_root=project_setup, mode="stub", start_step=5, end_step=10
    )
    assert agg["total_dispatched"] == 6
    assert agg["start_step"] == 5
    assert agg["end_step"] == 10
    step_ids = {o["step_id"] for o in agg["outcomes"]}
    assert step_ids == {5, 6, 7, 8, 9, 10}


def test_dispatch_all_real_mode_blocked(project_setup):
    """--all + mode=real (without allow_real) aborts at first Step."""
    agg = dispatch_all_steps(
        project_root=project_setup, mode="real", allow_real=False
    )
    assert agg["total_dispatched"] == 0
    assert agg["first_abort_step"] == 1
    assert "real-mode" in agg["outcomes"][0]["reason"]


def test_dispatch_all_does_not_corrupt_registry(project_setup):
    """Registry byte-for-byte unchanged after --all dispatch (ADR-054 정합)."""
    reg = project_setup / "step-registry.yaml"
    before = reg.read_bytes()
    before_mtime = reg.stat().st_mtime
    dispatch_all_steps(project_root=project_setup, mode="stub")
    after = reg.read_bytes()
    after_mtime = reg.stat().st_mtime
    assert before == after
    assert before_mtime == after_mtime


# =============================================================================
# PR-1: outputs/ auto-creation (workflow-coverage-audit §3)
# =============================================================================

def test_dispatch_creates_outputs_directory(project_setup):
    """First dispatch must create <project_root>/outputs/ (idempotent)."""
    outputs = project_setup / "outputs"
    assert not outputs.exists()  # precondition
    dispatch_step(step_id=1, mode="stub", project_root=project_setup)
    assert outputs.exists()
    assert outputs.is_dir()


def test_outputs_creation_idempotent_on_repeat_dispatch(project_setup):
    """outputs/ already present must not error on subsequent dispatches."""
    outputs = project_setup / "outputs"
    outputs.mkdir()
    sentinel = outputs / "sentinel.md"
    sentinel.write_text("preserved", encoding="utf-8")
    dispatch_step(step_id=1, mode="stub", project_root=project_setup)
    dispatch_step(step_id=2, mode="stub", project_root=project_setup)
    assert sentinel.exists()
    assert sentinel.read_text(encoding="utf-8") == "preserved"


def test_outputs_created_even_when_dispatch_aborts(tmp_path):
    """Even on abort (registry absent), outputs/ is created early.

    Rationale: outputs/ creation is a project-shape invariant, not gated
    on dispatch outcome. This makes the directory available for subsequent
    successful dispatches without requiring a separate setup step.
    """
    (tmp_path / "prompt").mkdir()
    (tmp_path / "prompt" / "workflow.md").write_text("dummy", encoding="utf-8")
    # No registry → dispatch will abort
    report = dispatch_step(step_id=1, mode="stub", project_root=tmp_path)
    assert report["outcome"] == "abort"
    assert (tmp_path / "outputs").exists()


# =============================================================================
# PR-2: autopilot signal classification (γ logical pinning)
# =============================================================================

def test_classify_autopilot_state_system_step():
    """is_human=False → auto-proceed."""
    assert _classify_autopilot_state({"is_human": False}) == "auto-proceed"


def test_classify_autopilot_state_human_step():
    """is_human=True → user-action-required."""
    assert _classify_autopilot_state({"is_human": True}) == "user-action-required"


def test_classify_autopilot_state_none_when_step_info_missing():
    """No step_info → None signal."""
    assert _classify_autopilot_state(None) is None


def test_dispatch_step_carries_autopilot_state_for_system_step(project_setup):
    """Step 1 is system (is_human=false) → autopilot_state=auto-proceed."""
    report = dispatch_step(step_id=1, mode="stub", project_root=project_setup)
    assert report["outcome"] == "ok"
    assert report["autopilot_state"] == "auto-proceed"


def test_dispatch_step_carries_autopilot_state_for_human_step(project_setup):
    """Step 2 is human (is_human=true) → autopilot_state=user-action-required."""
    report = dispatch_step(step_id=2, mode="stub", project_root=project_setup)
    assert report["outcome"] == "ok"
    assert report["autopilot_state"] == "user-action-required"


def test_dispatch_step_autopilot_state_none_on_drift_abort(tmp_path):
    """Drift abort happens before step_info lookup → autopilot_state is None."""
    (tmp_path / "prompt").mkdir()
    (tmp_path / "prompt" / "workflow.md").write_text("dummy", encoding="utf-8")
    # No registry → abort with autopilot_state=None
    report = dispatch_step(step_id=1, mode="stub", project_root=tmp_path)
    assert report["outcome"] == "abort"
    assert report["autopilot_state"] is None


def test_dispatch_step_autopilot_state_present_on_real_mode_block(project_setup):
    """Real-mode block happens AFTER step_info lookup → autopilot_state classified."""
    report = dispatch_step(
        step_id=2, mode="real", project_root=project_setup, allow_real=False
    )
    assert report["outcome"] == "abort"
    assert report["autopilot_state"] == "user-action-required"


# =============================================================================
# PR-2: user notice channel (file half of (a)+(b))
# =============================================================================

def test_write_notice_creates_directory_and_file(tmp_path):
    """write_notice() creates outputs/notices/ + a single .md file."""
    notice_path = write_notice(tmp_path, "test-event", "body content")
    assert notice_path.exists()
    assert notice_path.is_file()
    assert notice_path.parent.name == NOTICES_DIR_NAME
    assert notice_path.parent.parent.name == "outputs"
    assert notice_path.read_text(encoding="utf-8") == "body content"


def test_write_notice_filename_is_safe(tmp_path):
    """Event slug with special chars → sanitized filename."""
    notice_path = write_notice(
        tmp_path, "weird/event:name with spaces!@#$", "body"
    )
    assert notice_path.exists()
    # No special chars allowed in stem (besides timestamp + dashes + alnum + _)
    stem = notice_path.stem
    assert "/" not in stem and ":" not in stem and " " not in stem


def test_write_notice_multiple_events_distinct_files(tmp_path):
    """Two notices with distinct timestamps → two distinct files."""
    n1 = write_notice(tmp_path, "abort-step-3", "body 1", ts="20260506T130000Z")
    n2 = write_notice(tmp_path, "abort-step-7", "body 2", ts="20260506T130100Z")
    assert n1 != n2
    assert n1.exists() and n2.exists()


def test_dispatch_all_writes_notice_on_abort(tmp_path):
    """dispatch_all_steps with stale registry → abort + notice file written."""
    (tmp_path / "prompt").mkdir()
    reg = tmp_path / "step-registry.yaml"
    reg.write_text(_build_minimal_registry(), encoding="utf-8")
    past = time.time() - 60
    os.utime(reg, (past, past))
    wf = tmp_path / "prompt" / "workflow.md"
    wf.write_text("dummy", encoding="utf-8")
    # workflow.md mtime > registry → drift abort
    agg = dispatch_all_steps(project_root=tmp_path, mode="stub")
    assert agg["total_aborted"] == 1
    last = agg["outcomes"][-1]
    assert "notice_path" in last
    notice_path = Path(last["notice_path"])
    assert notice_path.exists()
    body = notice_path.read_text(encoding="utf-8")
    assert "사이클 abort" in body
    assert "Step 1" in body


def test_dispatch_all_no_notice_on_clean_run(project_setup):
    """All-OK dispatch_all_steps must NOT create any notice file."""
    notices_dir = project_setup / "outputs" / NOTICES_DIR_NAME
    assert not notices_dir.exists()
    agg = dispatch_all_steps(project_root=project_setup, mode="stub")
    assert agg["total_aborted"] == 0
    # outputs/ is auto-created (PR-1) but notices/ is not unless an abort fires.
    assert not notices_dir.exists()


# =============================================================================
# PR-3: Real-mode signal architecture (ADR-055)
# =============================================================================

def test_step_agent_map_covers_all_18_steps():
    """STEP_AGENT_MAP must define every Step 1..18."""
    for sid in range(1, 19):
        assert sid in STEP_AGENT_MAP, f"Step {sid} missing from STEP_AGENT_MAP"
        agent, action = STEP_AGENT_MAP[sid]
        assert agent, f"Step {sid} agent_name empty"
        assert action in {
            "orchestrator-direct",
            "sub-agent",
            "sub-agent-team",
            "human-assertion",
            "child-cycle",
        }, f"Step {sid} unknown action: {action}"


def test_real_mode_signal_for_sub_agent_step():
    """Step 3 → sub-agent, corpus-loader."""
    sig = real_mode_signal(3, {
        "title": "x", "is_human": False, "phase_name": "Research",
    })
    assert sig["dispatch_action"] == "sub-agent"
    assert sig["agent_name"] == "corpus-loader"
    assert sig["step_id"] == 3


def test_real_mode_signal_for_orchestrator_direct():
    """Step 1 → orchestrator-direct."""
    sig = real_mode_signal(1, {
        "title": "x", "is_human": False, "phase_name": "Research",
    })
    assert sig["dispatch_action"] == "orchestrator-direct"
    assert sig["agent_name"] == "orchestrator"


def test_real_mode_signal_for_human_step():
    """Step 2 → human-assertion."""
    sig = real_mode_signal(2, {
        "title": "x", "is_human": True, "phase_name": "Research",
    })
    assert sig["dispatch_action"] == "human-assertion"


def test_real_mode_signal_for_sub_agent_team():
    """Step 9 R-Adversarial-5 → sub-agent-team."""
    sig = real_mode_signal(9, {
        "title": "x", "is_human": False, "phase_name": "Planning",
    })
    assert sig["dispatch_action"] == "sub-agent-team"
    assert "reviewer" in sig["agent_name"]
    assert "fact-checker" in sig["agent_name"]


def test_real_mode_signal_for_child_cycle():
    """Step 12+ → child-cycle (BUILD_HOME territory)."""
    for sid in (12, 13, 14, 15, 16, 17, 18):
        sig = real_mode_signal(sid, {
            "title": "x", "is_human": False, "phase_name": "Implementation",
        })
        assert sig["dispatch_action"] == "child-cycle", (
            f"Step {sid} should be child-cycle but got {sig['dispatch_action']}"
        )


def test_real_mode_dispatch_records_signal_events_in_log(project_setup, log_path):
    """Real-mode dispatch must log dispatch_started + dispatch_completed
    with mode=real and dispatch_action recorded on the started event."""
    report = dispatch_step(
        step_id=3, mode="real", project_root=project_setup, allow_real=True
    )
    assert report["outcome"] == "ok"
    events = [
        json.loads(line)
        for line in log_path.read_text(encoding="utf-8").splitlines()
        if line and not line.startswith("#")
    ]
    assert len(events) == 2
    assert events[0]["mode"] == "real"
    assert events[0]["dispatch_action"] == "sub-agent"
    assert events[0]["agent"] == "corpus-loader"
    assert events[1]["mode"] == "real"
    assert events[1]["outcome"] == "signal-returned"


def test_real_mode_blocked_without_allow_real_unchanged(project_setup):
    """Backward compat: real-mode without --allow-real still aborts."""
    report = dispatch_step(
        step_id=1, mode="real", project_root=project_setup, allow_real=False
    )
    assert report["outcome"] == "abort"
    assert "AGW_DISPATCH_REAL" in report["reason"]


# =============================================================================
# PR-3: retry_on_abort + max_aborts (real-dispatch-design.md §2 잔여 2/3)
# =============================================================================

def _build_stale_registry_setup(tmp_path):
    """Helper: project where workflow.md is newer than registry → all dispatch
    calls abort with drift."""
    (tmp_path / "prompt").mkdir()
    reg = tmp_path / "step-registry.yaml"
    reg.write_text(_build_minimal_registry(), encoding="utf-8")
    past = time.time() - 60
    os.utime(reg, (past, past))
    wf = tmp_path / "prompt" / "workflow.md"
    wf.write_text("dummy", encoding="utf-8")
    return tmp_path


def test_dispatch_all_retry_on_abort_off_by_default_preserves_legacy(tmp_path):
    """retry_on_abort=False (default) → first abort breaks (Cycle-D semantics)."""
    setup = _build_stale_registry_setup(tmp_path)
    agg = dispatch_all_steps(project_root=setup, mode="stub")
    # Default: legacy break-on-first-abort
    assert agg["total_aborted"] == 1
    assert "retry_on_abort" not in agg
    assert "budget_exhausted_at" not in agg


def test_dispatch_all_retry_on_abort_reaches_budget(tmp_path):
    """retry_on_abort=True + non-recoverable abort source (stale registry) →
    cumulative abort budget reached → budget notice written."""
    setup = _build_stale_registry_setup(tmp_path)
    agg = dispatch_all_steps(
        project_root=setup, mode="stub",
        retry_on_abort=True, max_aborts=3,
    )
    assert agg.get("retry_on_abort") is True
    assert agg["max_aborts"] == 3
    assert agg["total_aborted"] == 3
    assert agg["budget_exhausted_at"] is not None
    last = agg["outcomes"][-1]
    assert "budget_notice_path" in last
    notice_path = Path(last["budget_notice_path"])
    assert notice_path.exists()
    body = notice_path.read_text(encoding="utf-8")
    assert "budget exhausted" in body


def test_dispatch_all_retry_on_abort_max_aborts_2(tmp_path):
    """max_aborts=2 → exactly 2 aborts before stop."""
    setup = _build_stale_registry_setup(tmp_path)
    agg = dispatch_all_steps(
        project_root=setup, mode="stub",
        retry_on_abort=True, max_aborts=2,
    )
    assert agg["total_aborted"] == 2
    assert agg["budget_exhausted_at"] is not None


def test_dispatch_all_retry_on_abort_clean_run_no_budget_notice(project_setup):
    """retry_on_abort=True + all-OK run → no budget notice, full dispatch."""
    notices_dir = project_setup / "outputs" / NOTICES_DIR_NAME
    agg = dispatch_all_steps(
        project_root=project_setup, mode="stub",
        retry_on_abort=True, max_aborts=3,
    )
    assert agg["total_dispatched"] == 18
    assert agg["total_aborted"] == 0
    assert agg["budget_exhausted_at"] is None
    assert not notices_dir.exists()
