"""T3 — Dry-run simulation of workflow.md Steps 1..18 in stub mode.

Scope (D-7 — separated from tests/hook_integration/test_workflow_dispatch.py
which exercises the dispatcher *unit*; this module exercises the *cycle* level):

  - Sequential dispatch of all 18 Steps via dispatch_all_steps()
  - dispatch_log.jsonl meta-header invariant (NOT a SOT)
  - autopilot signal classification per step
  - abort propagation + outputs/notices/ side-channel
  - retry/budget policy (PR-3 — --retry-on-abort + --max-aborts)
  - L4 mtime gate (no parent SOT touched)

The fork fixture (L5) supplies a self-contained tree under tmp_path. We import
the dispatcher module directly to avoid subprocess launch cost on the inner
loop while still preserving isolation (CLAUDE_PROJECT_DIR points to fork).
"""

import importlib.util
import json
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.dry_run


def _load_dispatcher(forked_project: Path):
    """Import the dispatcher module from the fork (so default_project_root()
    inside the module resolves to the fork, not the real tree)."""
    script = forked_project / ".claude" / "hooks" / "scripts" / "workflow_dispatch.py"
    spec = importlib.util.spec_from_file_location(
        f"workflow_dispatch_fork_{id(forked_project)}", script
    )
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------------------
# Group 1 — happy path: 18/18 stub dispatch
# ---------------------------------------------------------------------------


def test_18_steps_all_dispatch_successfully(forked_project):
    """Stub-mode end-to-end: every Step 1..18 returns outcome='ok'."""
    dispatcher = _load_dispatcher(forked_project)
    agg = dispatcher.dispatch_all_steps(
        project_root=forked_project,
        mode="stub",
        session_id="dry-run-18steps",
    )
    assert agg["total_dispatched"] == 18, (
        f"Expected 18 successful dispatches, got {agg['total_dispatched']} "
        f"(first abort at: {agg.get('first_abort_step')})"
    )
    assert agg["total_aborted"] == 0
    assert agg["first_abort_step"] is None


def test_dispatch_log_meta_header_present(forked_project):
    """dispatch_log.jsonl first line MUST start with '#' and explicitly
    disclaim SOT status (ADR-054 박제 체크)."""
    dispatcher = _load_dispatcher(forked_project)
    dispatcher.dispatch_all_steps(
        project_root=forked_project, mode="stub", session_id="meta-header-test",
    )
    log = forked_project / ".claude" / "context-snapshots" / "dispatch_log.jsonl"
    assert log.exists(), "dispatch_log.jsonl was not created"
    first_line = log.read_text(encoding="utf-8").splitlines()[0]
    assert first_line.startswith("#"), f"first line must be a comment: {first_line!r}"
    assert "NOT a SOT" in first_line, f"meta header missing NOT-a-SOT marker: {first_line!r}"


def test_dispatch_log_records_36_events(forked_project):
    """Each Step produces 2 events (started + completed) — 18 × 2 = 36 lines
    after the meta header for a clean cycle."""
    dispatcher = _load_dispatcher(forked_project)
    dispatcher.dispatch_all_steps(
        project_root=forked_project, mode="stub", session_id="event-count-test",
    )
    log = forked_project / ".claude" / "context-snapshots" / "dispatch_log.jsonl"
    lines = [ln for ln in log.read_text(encoding="utf-8").splitlines() if ln.strip()]
    payload_lines = [ln for ln in lines if not ln.startswith("#")]
    assert len(payload_lines) == 36, (
        f"Expected 36 event lines (18 steps × 2 events), got {len(payload_lines)}"
    )
    # Sanity: every line parses as JSON
    for ln in payload_lines:
        json.loads(ln)


# ---------------------------------------------------------------------------
# Group 2 — autopilot signal classification per step
# ---------------------------------------------------------------------------


def test_autopilot_state_human_steps_flagged(forked_project):
    """Step 2 and Step 10 are (human) per workflow.md → autopilot signal
    'user-action-required'. All other steps must be 'auto-proceed'."""
    dispatcher = _load_dispatcher(forked_project)
    agg = dispatcher.dispatch_all_steps(
        project_root=forked_project, mode="stub", session_id="autopilot-test",
    )
    by_step = {o["step_id"]: o for o in agg["outcomes"]}
    assert by_step[2]["autopilot_state"] == "user-action-required"
    assert by_step[10]["autopilot_state"] == "user-action-required"
    for sid in [1, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18]:
        assert by_step[sid]["autopilot_state"] == "auto-proceed", (
            f"Step {sid} expected auto-proceed, got {by_step[sid]['autopilot_state']!r}"
        )


# ---------------------------------------------------------------------------
# Group 3 — abort path + outputs/notices side-channel
# ---------------------------------------------------------------------------


def test_abort_when_registry_missing(forked_project):
    """Removing step-registry.yaml causes drift abort; notice file is written."""
    dispatcher = _load_dispatcher(forked_project)
    (forked_project / "step-registry.yaml").unlink()
    report = dispatcher.dispatch_step(
        step_id=1, mode="stub", project_root=forked_project,
        session_id="abort-registry-missing",
    )
    assert report["outcome"] == "abort"
    assert "registry" in report["reason"].lower()


def test_abort_writes_notice_file_in_dispatch_all(forked_project):
    """When dispatch_all encounters an abort, outputs/notices/<ts>-cycle-abort-step-N.md
    is created (PR-2 사용자 안내 채널 (b))."""
    dispatcher = _load_dispatcher(forked_project)
    # Force an abort by deleting registry mid-stream (simulate drift)
    (forked_project / "step-registry.yaml").unlink()
    agg = dispatcher.dispatch_all_steps(
        project_root=forked_project, mode="stub", session_id="abort-notice-test",
    )
    assert agg["first_abort_step"] == 1
    notices = list((forked_project / "outputs" / "notices").glob("*-cycle-abort-step-1.md"))
    assert notices, "expected at least one cycle-abort notice file"
    body = notices[0].read_text(encoding="utf-8")
    assert "abort" in body.lower()
    assert "Step 1" in body or "step-1" in body or "step 1" in body.lower()


# ---------------------------------------------------------------------------
# Group 4 — retry / budget policy (PR-3)
# ---------------------------------------------------------------------------


def test_retry_on_abort_grants_one_retry_per_step(forked_project):
    """With --retry-on-abort, a Step that aborts gets retried once before
    the loop advances. We simulate by patching dispatch_step to abort the
    first Nth invocation per step."""
    dispatcher = _load_dispatcher(forked_project)

    # Force Step 1 to abort first call only — by removing the registry,
    # then restoring it after first call. We simulate via call counter.
    real_dispatch_step = dispatcher.dispatch_step
    counter = {"count": 0}

    def flaky_dispatch_step(**kw):
        counter["count"] += 1
        if kw["step_id"] == 1 and counter["count"] == 1:
            return {
                "outcome": "abort", "reason": "simulated transient",
                "step_id": 1, "mode": kw["mode"], "session_id": kw["session_id"],
                "autopilot_state": "auto-proceed",
            }
        return real_dispatch_step(**kw)

    dispatcher.dispatch_step = flaky_dispatch_step
    try:
        agg = dispatcher.dispatch_all_steps(
            project_root=forked_project, mode="stub",
            session_id="retry-test", retry_on_abort=True, max_aborts=5,
        )
    finally:
        dispatcher.dispatch_step = real_dispatch_step

    # Expect: 1 abort (first call), then retry succeeds → 18 ok total
    assert agg["retry_on_abort"] is True
    assert agg["total_aborted"] == 1
    assert agg["total_dispatched"] == 18
    assert agg["budget_exhausted_at"] is None


def test_budget_exhausted_emits_dedicated_notice(forked_project):
    """When cumulative aborts hit max_aborts, a budget-exhausted notice fires."""
    dispatcher = _load_dispatcher(forked_project)
    real_dispatch_step = dispatcher.dispatch_step

    def always_abort(**kw):
        return {
            "outcome": "abort", "reason": "forced for budget test",
            "step_id": kw["step_id"], "mode": kw["mode"],
            "session_id": kw["session_id"], "autopilot_state": "auto-proceed",
        }

    dispatcher.dispatch_step = always_abort
    try:
        agg = dispatcher.dispatch_all_steps(
            project_root=forked_project, mode="stub",
            session_id="budget-test", retry_on_abort=True, max_aborts=2,
        )
    finally:
        dispatcher.dispatch_step = real_dispatch_step

    assert agg["budget_exhausted_at"] is not None
    budget_notices = list(
        (forked_project / "outputs" / "notices").glob("*cycle-budget-exhausted*.md")
    )
    assert budget_notices, "expected a cycle-budget-exhausted notice"


# ---------------------------------------------------------------------------
# Group 5 — real-mode hard gate
# ---------------------------------------------------------------------------


def test_real_mode_blocked_without_dual_gate(forked_project, monkeypatch):
    """Real mode without AGW_DISPATCH_REAL=1 + --allow-real returns abort,
    NOT a successful signal. (allow_real flag false alone is sufficient.)"""
    dispatcher = _load_dispatcher(forked_project)
    monkeypatch.delenv("AGW_DISPATCH_REAL", raising=False)
    report = dispatcher.dispatch_step(
        step_id=1, mode="real", project_root=forked_project,
        session_id="real-blocked-test", allow_real=False,
    )
    assert report["outcome"] == "abort"
    assert "real-mode" in report["reason"].lower() or "allow-real" in report["reason"].lower()


def test_real_mode_signal_returned_when_dual_gate_open(forked_project, monkeypatch):
    """With both gates open, real mode returns a signal dict — but does NOT
    invoke any sub-agent (ADR-055: dispatcher = signal board)."""
    dispatcher = _load_dispatcher(forked_project)
    monkeypatch.setenv("AGW_DISPATCH_REAL", "1")
    report = dispatcher.dispatch_step(
        step_id=3, mode="real", project_root=forked_project,
        session_id="real-signal-test", allow_real=True,
    )
    assert report["outcome"] == "ok"
    assert report["mode"] == "real"
    assert "signal" in report
    assert report["signal"]["dispatch_action"] == "sub-agent"  # Step 3 = corpus-loader
    assert report["signal"]["agent_name"] == "corpus-loader"


# ---------------------------------------------------------------------------
# Group 6 — last_incomplete_step recovery helper
# ---------------------------------------------------------------------------


def test_last_incomplete_step_returns_none_for_clean_log(forked_project):
    dispatcher = _load_dispatcher(forked_project)
    dispatcher.dispatch_all_steps(
        project_root=forked_project, mode="stub", session_id="clean-log",
    )
    log = forked_project / ".claude" / "context-snapshots" / "dispatch_log.jsonl"
    assert dispatcher.last_incomplete_step(log) is None


def test_last_incomplete_step_detects_orphan_started(forked_project):
    """If a started event has no completed peer, the helper flags the step."""
    dispatcher = _load_dispatcher(forked_project)
    log = forked_project / ".claude" / "context-snapshots" / "dispatch_log.jsonl"
    log.parent.mkdir(parents=True, exist_ok=True)
    dispatcher.ensure_log_with_header(log)
    dispatcher.append_event(log, {
        "ts": "2026-05-08T00:00:00Z", "session_id": "orphan",
        "step_id": 7, "phase": "Planning", "title": "Order decisions",
        "is_human": False, "event": "dispatch_started", "mode": "stub",
    })
    assert dispatcher.last_incomplete_step(log) == 7
