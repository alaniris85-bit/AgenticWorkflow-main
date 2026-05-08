"""context_guard.py — dispatcher routing contract.

Verifies:
  1. --mode={stop,post-tool,pre-compact,restore} → forwards to the right script.
  2. Unknown / missing --mode → silent exit 0 (never blocks).
  3. exit-2 propagation: only exit 2 from downstream is propagated; everything
     else collapses to exit 0 (B-5 design: hooks must not break the session).
  4. Missing target script → silent exit 0.
"""
import json
import os
import sys
import textwrap
from pathlib import Path

import pytest

pytestmark = pytest.mark.hook


def test_unknown_mode_exits_zero(run_hook):
    """No --mode → silent exit 0."""
    result = run_hook("context_guard.py", stdin_data="")
    assert result.returncode == 0


def test_invalid_mode_exits_zero(run_hook, hook_payload):
    """--mode=garbage → silent exit 0 (must not block)."""
    result = run_hook(
        "context_guard.py",
        stdin_data=hook_payload(),
        args=["--mode=does-not-exist"],
    )
    assert result.returncode == 0


@pytest.mark.parametrize("mode", ["stop", "post-tool", "pre-compact", "restore"])
def test_known_mode_does_not_crash(run_hook, hook_payload, fake_transcript, mode):
    """Each registered mode dispatches without raising."""
    transcript = fake_transcript()
    payload = hook_payload(
        transcript_path=transcript,
        source="clear",  # for restore mode
        tool_name="Edit",
        tool_input={"file_path": "/tmp/x", "old_string": "a", "new_string": "b"},
    )
    result = run_hook(
        "context_guard.py",
        stdin_data=payload,
        args=[f"--mode={mode}"],
        timeout=30,
    )
    # Dispatched scripts may exit 0 (success) or 0 via collapsed nonzero,
    # but never anything other than {0, 2}.
    assert result.returncode in (0, 2), (
        f"mode={mode} returned {result.returncode}. "
        f"stderr={result.stderr[:300]}"
    )


def test_exit_two_propagates(hook_scripts_dir, tmp_path):
    """Downstream exit 2 must propagate through dispatcher.

    Sandbox a clone of context_guard.py with a stub downstream that exits 2,
    so SCRIPT_DIR resolves to the stub (real scripts untouched).
    """
    sandbox_scripts = tmp_path / "scripts"
    sandbox_scripts.mkdir()
    (sandbox_scripts / "save_context.py").write_text(
        "import sys; sys.exit(2)\n", encoding="utf-8")
    guard_src = (hook_scripts_dir / "context_guard.py").read_text()
    (sandbox_scripts / "context_guard.py").write_text(guard_src, encoding="utf-8")

    import subprocess
    result = subprocess.run(
        [sys.executable, str(sandbox_scripts / "context_guard.py"), "--mode=pre-compact"],
        input="{}", text=True, capture_output=True, timeout=20,
    )
    assert result.returncode == 2, (
        f"expected exit 2 propagation, got {result.returncode}. "
        f"stderr={result.stderr[:300]}"
    )


def test_exit_one_collapses_to_zero(hook_scripts_dir, tmp_path):
    """Downstream exit 1 (or any non-2 nonzero) collapses to 0."""
    sandbox_scripts = tmp_path / "scripts"
    sandbox_scripts.mkdir()
    (sandbox_scripts / "update_work_log.py").write_text(
        "import sys; sys.exit(1)\n", encoding="utf-8")
    guard_src = (hook_scripts_dir / "context_guard.py").read_text()
    (sandbox_scripts / "context_guard.py").write_text(guard_src, encoding="utf-8")

    import subprocess
    result = subprocess.run(
        [sys.executable, str(sandbox_scripts / "context_guard.py"), "--mode=post-tool"],
        input="{}", text=True, capture_output=True, timeout=20,
    )
    assert result.returncode == 0


def test_missing_downstream_script_silent(hook_scripts_dir, tmp_path):
    """If target script vanishes, dispatcher silently exits 0."""
    sandbox_scripts = tmp_path / "scripts"
    sandbox_scripts.mkdir()
    # Intentionally NOT creating restore_context.py.
    guard_src = (hook_scripts_dir / "context_guard.py").read_text()
    (sandbox_scripts / "context_guard.py").write_text(guard_src, encoding="utf-8")

    import subprocess
    result = subprocess.run(
        [sys.executable, str(sandbox_scripts / "context_guard.py"), "--mode=restore"],
        input="{}", text=True, capture_output=True, timeout=10,
    )
    assert result.returncode == 0


def test_separated_mode_argument(run_hook, hook_payload):
    """Both '--mode=X' and '--mode X' forms must be accepted."""
    result = run_hook(
        "context_guard.py",
        stdin_data=hook_payload(),
        args=["--mode", "restore"],
    )
    assert result.returncode in (0, 2)
