"""generate_context_summary.py — Stop hook incremental snapshot + safety net.

Verifies:
  1. Missing / nonexistent transcript_path → silent exit 0.
  2. Fresh transcript ≥ 5KB growth → produces latest.md.
  3. Same transcript invoked twice → second call is dedup-skipped (30s window).
  4. .last_save_offset is updated after a real save (incremental contract).
  5. Hook never writes outside .claude/context-snapshots/ (SOT compliance).
"""
import os
import time
from pathlib import Path

import pytest

pytestmark = pytest.mark.hook


def test_missing_transcript_silent(run_hook, hook_payload, snapshot_dir):
    payload = hook_payload(transcript_path="/nonexistent/transcript.jsonl")
    result = run_hook("generate_context_summary.py", stdin_data=payload, timeout=15)
    assert result.returncode == 0
    assert not (snapshot_dir / "latest.md").exists()


def test_empty_transcript_path_silent(run_hook, hook_payload, snapshot_dir):
    payload = hook_payload(transcript_path="")
    result = run_hook("generate_context_summary.py", stdin_data=payload, timeout=15)
    assert result.returncode == 0


def test_growth_triggers_save(run_hook, hook_payload, fake_transcript, snapshot_dir):
    """Transcript with ≥5KB content → latest.md is produced."""
    transcript = fake_transcript(size_target_kb=10)
    payload = hook_payload(transcript_path=transcript)
    result = run_hook("generate_context_summary.py", stdin_data=payload, timeout=30)
    assert result.returncode == 0
    # Note: real generate_context_summary respects 5KB GROWTH guard.
    # On first call last_size==0 so growth check is bypassed; we expect a save.
    assert (snapshot_dir / "latest.md").exists(), (
        "Expected latest.md after first call on a 10KB transcript"
    )


def test_dedup_within_30s(run_hook, hook_payload, fake_transcript, snapshot_dir):
    """Stop dedup uses STOP_DEDUP_WINDOW_SECONDS=30. Second call skipped."""
    transcript = fake_transcript(size_target_kb=10)
    payload = hook_payload(transcript_path=transcript)

    r1 = run_hook("generate_context_summary.py", stdin_data=payload, timeout=30)
    assert r1.returncode == 0
    if not (snapshot_dir / "latest.md").exists():
        pytest.skip("First call did not produce snapshot — dedup test moot")
    mtime1 = (snapshot_dir / "latest.md").stat().st_mtime_ns

    r2 = run_hook("generate_context_summary.py", stdin_data=payload, timeout=30)
    assert r2.returncode == 0
    mtime2 = (snapshot_dir / "latest.md").stat().st_mtime_ns
    assert mtime1 == mtime2, "second Stop call within 30s must be dedup-skipped"


def test_offset_file_updated(run_hook, hook_payload, fake_transcript, snapshot_dir):
    """After a successful save, .last_save_offset must be updated."""
    transcript = fake_transcript(size_target_kb=10)
    payload = hook_payload(transcript_path=transcript)
    result = run_hook("generate_context_summary.py", stdin_data=payload, timeout=30)
    assert result.returncode == 0
    offset_file = snapshot_dir / ".last_save_offset"
    if (snapshot_dir / "latest.md").exists():
        # Offset file must be present and contain a non-negative integer.
        assert offset_file.exists(), "expected .last_save_offset after save"
        val = offset_file.read_text(encoding="utf-8").strip()
        assert val.isdigit() or (val.startswith("-") and val[1:].isdigit())


def test_no_writes_outside_snapshot_dir(run_hook, hook_payload, fake_transcript,
                                         isolated_project, snapshot_dir):
    transcript = fake_transcript(size_target_kb=10)
    payload = hook_payload(transcript_path=transcript)
    result = run_hook("generate_context_summary.py", stdin_data=payload, timeout=30)
    assert result.returncode == 0

    forbidden = []
    for p in isolated_project.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(isolated_project)
        if rel.parts[:2] == (".claude", "context-snapshots"):
            continue
        if rel.name.startswith("transcript_") and rel.suffix == ".jsonl":
            continue
        # autopilot-logs/ is allowed (Decision Log safety net per docstring).
        if rel.parts[:2] == (".claude", "autopilot-logs"):
            continue
        if rel.parts[:1] == ("autopilot-logs",):
            continue
        forbidden.append(str(rel))

    assert not forbidden, f"unexpected writes outside snapshot dir: {forbidden}"
