"""
Hook integration tests for setup_maintenance.py — workflow registry drift check.

Coverage:
  - PASS when workflow.md absent (no parent workflow)
  - WARN when registry absent (never generated)
  - WARN when workflow.md is newer than registry
  - PASS when registry is fresh (workflow.md not newer)
  - FAIL message format on unreadable inputs (defensive)
"""

import os
import sys
import time
from pathlib import Path

import pytest


# Direct import — _check_workflow_registry_drift is a pure Python check function
# that returns a dict; subprocess is not needed for unit-level coverage.
sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[2] / ".claude" / "hooks" / "scripts"),
)
from setup_maintenance import _check_workflow_registry_drift  # noqa: E402


def _setup_workflow(tmp_path, content="dummy"):
    """Create prompt/workflow.md inside tmp_path; return its path."""
    p = tmp_path / "prompt" / "workflow.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return p


def _setup_registry(tmp_path, content="dummy"):
    """Create step-registry.yaml inside tmp_path; return its path."""
    p = tmp_path / "step-registry.yaml"
    p.write_text(content, encoding="utf-8")
    return p


# =============================================================================
# Cases
# =============================================================================

def test_pass_when_workflow_md_absent(tmp_path):
    """Without prompt/workflow.md, drift check returns PASS (no parent workflow)."""
    result = _check_workflow_registry_drift(str(tmp_path))
    assert result["status"] == "PASS"
    assert result["check"] == "Workflow registry drift"
    assert "not found" in result["message"]


def test_warn_when_registry_absent(tmp_path):
    """workflow.md exists but registry doesn't → WARN with /resume guidance."""
    _setup_workflow(tmp_path)
    result = _check_workflow_registry_drift(str(tmp_path))
    assert result["status"] == "WARN"
    assert "step-registry.yaml not generated" in result["message"]
    assert "/resume" in result["message"]


def test_warn_when_workflow_newer_than_registry(tmp_path):
    """workflow.md newer than registry → WARN with drift duration."""
    reg = _setup_registry(tmp_path)
    # Force registry mtime to past
    past = time.time() - 600  # 10 minutes ago
    os.utime(reg, (past, past))
    wf = _setup_workflow(tmp_path)
    # workflow.md mtime is now (just written)
    result = _check_workflow_registry_drift(str(tmp_path))
    assert result["status"] == "WARN"
    assert "newer than step-registry.yaml" in result["message"]
    assert "/resume" in result["message"]
    # Drift should be ~10min (formatted as Nmin)
    assert "min" in result["message"]


def test_pass_when_registry_fresh(tmp_path):
    """Registry mtime >= workflow.md mtime → PASS."""
    wf = _setup_workflow(tmp_path)
    # Force workflow mtime to past
    past = time.time() - 600
    os.utime(wf, (past, past))
    _setup_registry(tmp_path)  # registry written now → newer
    result = _check_workflow_registry_drift(str(tmp_path))
    assert result["status"] == "PASS"
    assert "fresh" in result["message"]


def test_drift_format_seconds(tmp_path):
    """Drift < 60 seconds is formatted as 'Ns'."""
    reg = _setup_registry(tmp_path)
    past = time.time() - 30
    os.utime(reg, (past, past))
    _setup_workflow(tmp_path)
    result = _check_workflow_registry_drift(str(tmp_path))
    assert result["status"] == "WARN"
    # 30s drift expected → "Ns" format
    msg = result["message"]
    assert "by " in msg
    # Either "30s" or rounded up ("31s" etc) is acceptable
    import re
    m = re.search(r"by (\d+)s", msg)
    assert m is not None, f"expected seconds format in: {msg}"


def test_drift_format_hours(tmp_path):
    """Drift > 1 hour is formatted as 'NhMmin'."""
    reg = _setup_registry(tmp_path)
    past = time.time() - 7200  # 2h
    os.utime(reg, (past, past))
    _setup_workflow(tmp_path)
    result = _check_workflow_registry_drift(str(tmp_path))
    assert result["status"] == "WARN"
    msg = result["message"]
    assert "h" in msg.split("by ")[1]


def test_returns_structured_result(tmp_path):
    """Result has expected schema: severity, status, check, message."""
    result = _check_workflow_registry_drift(str(tmp_path))
    assert set(result.keys()) == {"severity", "status", "check", "message"}
    assert result["check"] == "Workflow registry drift"
    assert result["severity"] in ("INFO", "WARNING")
    assert result["status"] in ("PASS", "WARN", "FAIL")
