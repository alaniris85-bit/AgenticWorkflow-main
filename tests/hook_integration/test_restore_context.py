"""restore_context.py — SessionStart pointer-based RLM restoration.

Verifies:
  1. No snapshot present → silent exit 0, empty stdout.
  2. Fresh snapshot + source=clear → stdout contains [CONTEXT RECOVERY].
  3. source=resume with stale snapshot (>1h) → silent exit 0.
  4. source=startup with stale snapshot (>30min) → silent exit 0.
  5. RLM pattern: stdout outputs a POINTER (file path) — not the full content
     re-injected into the model. We verify the pointer string is present and
     the snapshot body is NOT inlined verbatim beyond the brief summary cap.
"""
import os
import time
from pathlib import Path

import pytest

pytestmark = pytest.mark.hook


def test_no_snapshot_silent(run_hook, hook_payload, snapshot_dir):
    """Empty snapshot dir → exit 0, no [CONTEXT RECOVERY] noise."""
    payload = hook_payload(source="clear")
    result = run_hook("restore_context.py", stdin_data=payload, timeout=10)
    assert result.returncode == 0
    assert "[CONTEXT RECOVERY]" not in result.stdout


def test_fresh_snapshot_clear_source(run_hook, hook_payload, snapshot_dir):
    """source=clear always restores even if snapshot is old (∞ threshold)."""
    latest = snapshot_dir / "latest.md"
    latest.write_text(
        "# Context Recovery — Test\n\n"
        "## 현재 작업 (Current Task)\nTest task body line one.\n"
        "Test task body line two with sufficient content to pass guards.\n",
        encoding="utf-8",
    )
    # Even if mtime is artificially old, clear source bypasses age guard.
    old_time = time.time() - 86400 * 30  # 30 days ago
    os.utime(latest, (old_time, old_time))

    payload = hook_payload(source="clear")
    result = run_hook("restore_context.py", stdin_data=payload, timeout=10)
    assert result.returncode == 0
    assert "[CONTEXT RECOVERY]" in result.stdout, (
        f"clear source must always restore. stdout={result.stdout[:300]}"
    )


def test_resume_stale_snapshot_skipped(run_hook, hook_payload, snapshot_dir):
    """source=resume + snapshot older than 1h → no restore."""
    latest = snapshot_dir / "latest.md"
    latest.write_text("# Old\nstale content\n", encoding="utf-8")
    # 2 hours ago — past the 3600s threshold for resume.
    old_time = time.time() - 7200
    os.utime(latest, (old_time, old_time))

    payload = hook_payload(source="resume")
    result = run_hook("restore_context.py", stdin_data=payload, timeout=10)
    assert result.returncode == 0
    assert "[CONTEXT RECOVERY]" not in result.stdout


def test_startup_stale_snapshot_skipped(run_hook, hook_payload, snapshot_dir):
    """source=startup + snapshot older than 30min → no restore."""
    latest = snapshot_dir / "latest.md"
    latest.write_text("# Old\nstale content for startup\n", encoding="utf-8")
    old_time = time.time() - 3600  # 1 hour ago, past 1800s startup threshold
    os.utime(latest, (old_time, old_time))

    payload = hook_payload(source="startup")
    result = run_hook("restore_context.py", stdin_data=payload, timeout=10)
    assert result.returncode == 0
    assert "[CONTEXT RECOVERY]" not in result.stdout


def test_rlm_pointer_pattern(run_hook, hook_payload, snapshot_dir):
    """RLM contract: output a POINTER, not a full re-injection."""
    latest = snapshot_dir / "latest.md"
    bulk = "BULK_BODY_CONTENT_LINE\n" * 5000  # ~115 KB
    latest.write_text(
        "# Context Recovery — Pointer Test\n\n"
        "## 현재 작업 (Current Task)\nThe specific work in progress.\n\n"
        + bulk,
        encoding="utf-8",
    )

    payload = hook_payload(source="clear")
    result = run_hook("restore_context.py", stdin_data=payload, timeout=10)
    assert result.returncode == 0
    out = result.stdout
    # Pointer must mention the snapshot path.
    assert "latest.md" in out, "stdout must reference latest.md as a pointer"
    # Bulk body must NOT be re-injected.
    bulk_count = out.count("BULK_BODY_CONTENT_LINE")
    assert bulk_count < 50, (
        f"RLM violation: full snapshot body re-injected ({bulk_count} bulk lines in stdout)"
    )
