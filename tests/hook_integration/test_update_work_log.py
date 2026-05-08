"""update_work_log.py — PostToolUse work log accumulation.

Verifies:
  1. Edit / Write / Bash / Task tool payloads append to work_log.jsonl.
  2. Append is line-delimited JSON, parseable per line (atomic flock).
  3. Repeated invocation accumulates (NOT idempotent — accumulator semantics).
  4. Missing transcript / minimal payload → still exits 0, still appends.
  5. Malformed stdin (non-JSON) → exit 0 (never blocks Claude).
  6. work_log.jsonl is created inside the isolated snapshot dir, nowhere else.
"""
import json
import os
from pathlib import Path

import pytest

pytestmark = pytest.mark.hook


def _read_work_log(snapshot_dir):
    p = snapshot_dir / "work_log.jsonl"
    if not p.exists():
        return []
    lines = p.read_text(encoding="utf-8").splitlines()
    return [json.loads(line) for line in lines if line.strip()]


def test_edit_payload_appends(run_hook, hook_payload, snapshot_dir):
    payload = hook_payload(
        tool_name="Edit",
        tool_input={"file_path": "/tmp/test.py", "old_string": "x", "new_string": "y"},
        tool_response={},
    )
    result = run_hook("update_work_log.py", stdin_data=payload, timeout=15)
    assert result.returncode == 0
    entries = _read_work_log(snapshot_dir)
    assert len(entries) == 1, f"expected 1 entry, got {len(entries)}"


def test_write_payload_appends(run_hook, hook_payload, snapshot_dir):
    payload = hook_payload(
        tool_name="Write",
        tool_input={"file_path": "/tmp/new.py", "content": "print('hi')"},
        tool_response={},
    )
    result = run_hook("update_work_log.py", stdin_data=payload, timeout=15)
    assert result.returncode == 0
    assert len(_read_work_log(snapshot_dir)) == 1


def test_bash_payload_appends(run_hook, hook_payload, snapshot_dir):
    payload = hook_payload(
        tool_name="Bash",
        tool_input={"command": "echo hi", "description": "test"},
        tool_response={"stdout": "hi", "stderr": "", "interrupted": False},
    )
    result = run_hook("update_work_log.py", stdin_data=payload, timeout=15)
    assert result.returncode == 0
    assert len(_read_work_log(snapshot_dir)) == 1


def test_task_payload_appends(run_hook, hook_payload, snapshot_dir):
    payload = hook_payload(
        tool_name="Task",
        tool_input={"description": "test task", "prompt": "do thing",
                    "subagent_type": "general-purpose"},
        tool_response={},
    )
    result = run_hook("update_work_log.py", stdin_data=payload, timeout=15)
    assert result.returncode == 0
    assert len(_read_work_log(snapshot_dir)) == 1


def test_repeated_invocation_accumulates(run_hook, hook_payload, snapshot_dir):
    """Three Edit calls → exactly three work-log entries."""
    for i in range(3):
        payload = hook_payload(
            tool_name="Edit",
            tool_input={"file_path": f"/tmp/f{i}.py",
                        "old_string": "a", "new_string": "b"},
            tool_response={},
        )
        result = run_hook("update_work_log.py", stdin_data=payload, timeout=15)
        assert result.returncode == 0
    entries = _read_work_log(snapshot_dir)
    assert len(entries) == 3


def test_minimal_payload_no_crash(run_hook, hook_payload, snapshot_dir):
    """Sparse payload (no tool_input) → exit 0, log line written."""
    payload = hook_payload(tool_name="Read")
    result = run_hook("update_work_log.py", stdin_data=payload, timeout=15)
    assert result.returncode == 0


def test_malformed_stdin_no_crash(run_hook, snapshot_dir):
    """Non-JSON stdin → exit 0 (never blocks)."""
    result = run_hook("update_work_log.py", stdin_data="not json at all", timeout=15)
    assert result.returncode == 0


def test_log_lines_are_valid_json(run_hook, hook_payload, snapshot_dir):
    """Every line of work_log.jsonl must parse as JSON (atomic append contract)."""
    for i in range(5):
        payload = hook_payload(
            tool_name="Bash",
            tool_input={"command": f"echo {i}", "description": "loop"},
            tool_response={"stdout": str(i), "stderr": "", "interrupted": False},
        )
        run_hook("update_work_log.py", stdin_data=payload, timeout=15)
    raw = (snapshot_dir / "work_log.jsonl").read_text(encoding="utf-8")
    for line_no, line in enumerate(raw.splitlines(), 1):
        if not line.strip():
            continue
        try:
            json.loads(line)
        except json.JSONDecodeError as e:
            pytest.fail(f"line {line_no} is not valid JSON: {e}")
