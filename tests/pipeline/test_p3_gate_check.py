"""Pipeline P3 — gate_check.py composition regression.

Formalises the 5-case smoke from the previous tranche (C-3 + C-4 + C-5 reflection)
into a permanent regression suite. Locked exit-code contract (gate_check.py
docstring lines 22-26):

  exit 0  — gate PASS, or BOOTSTRAP for verify at step ≤ 0
  exit 2  — gate FAIL, log missing/malformed, or argparse error
  exit 1  — fatal exception outside argparse

Stdout contract: a SINGLE JSON object emitted with `json.dumps(..., indent=2)`,
i.e. multi-line. Parsed via json.loads(stdout) on the whole buffer.
"""
import json
import os

import pytest

pytestmark = [pytest.mark.pipeline, pytest.mark.p3]


def _parse_verdict(stdout):
    """Parse the multi-line JSON object printed to stdout by gate_check."""
    return json.loads(stdout)


def test_bootstrap_step_zero_verify(run_hook):
    """--step 0 --gate verify → BOOTSTRAP verdict, exit 0."""
    r = run_hook(
        "gate_check.py",
        args=["--step", "0", "--gate", "verify",
              "--project-dir", os.environ["CLAUDE_PROJECT_DIR"]],
        timeout=10,
    )
    assert r.returncode == 0, f"stderr={r.stderr}"
    verdict = _parse_verdict(r.stdout)
    assert verdict["verdict"] == "BOOTSTRAP"
    assert verdict["gate"] == "verify"
    assert verdict["step"] == 0
    assert verdict["valid"] is True


def test_bootstrap_negative_step(run_hook):
    """Negative step under verify gate → BOOTSTRAP, exit 0."""
    r = run_hook(
        "gate_check.py",
        args=["--step", "-1", "--gate", "verify",
              "--project-dir", os.environ["CLAUDE_PROJECT_DIR"]],
        timeout=10,
    )
    assert r.returncode == 0
    verdict = _parse_verdict(r.stdout)
    assert verdict["verdict"] == "BOOTSTRAP"


def test_review_no_bootstrap(run_hook):
    """Review gate has NO bootstrap (docstring lines 31-32).

    --step 0 --gate review without a review log → verdict is non-BOOTSTRAP
    (None or "FAIL") and exit code is 2 (block downstream Task).
    """
    r = run_hook(
        "gate_check.py",
        args=["--step", "0", "--gate", "review",
              "--project-dir", os.environ["CLAUDE_PROJECT_DIR"]],
        timeout=10,
    )
    assert r.returncode == 2, (
        f"review at step 0 with no log must block (exit 2); got {r.returncode}"
    )
    verdict = _parse_verdict(r.stdout)
    assert verdict["gate"] == "review"
    assert verdict["verdict"] != "BOOTSTRAP"
    assert verdict["valid"] is False


def test_non_bootstrap_no_logs(run_hook):
    """--step 999 --gate verify with no logs → verdict=FAIL, exit 2."""
    r = run_hook(
        "gate_check.py",
        args=["--step", "999", "--gate", "verify",
              "--project-dir", os.environ["CLAUDE_PROJECT_DIR"]],
        timeout=10,
    )
    assert r.returncode == 2, (
        f"missing verify log must block (exit 2); got {r.returncode}"
    )
    verdict = _parse_verdict(r.stdout)
    assert verdict["verdict"] == "FAIL"
    assert verdict["valid"] is False
    assert verdict["step"] == 999


def test_env_var_fallback(run_hook):
    """No --project-dir flag; CLAUDE_PROJECT_DIR env supplies the value.

    isolated_project fixture sets CLAUDE_PROJECT_DIR to tmp_path. Step 0
    verify under that path → BOOTSTRAP.
    """
    r = run_hook(
        "gate_check.py",
        args=["--step", "0", "--gate", "verify"],
        timeout=10,
    )
    assert r.returncode == 0, f"stderr={r.stderr}"
    verdict = _parse_verdict(r.stdout)
    assert verdict["verdict"] == "BOOTSTRAP", (
        f"env-var fallback failed; got {verdict}"
    )


def test_stdout_is_parseable_json(run_hook):
    """Contract: stdout buffer must parse as a single JSON object."""
    r = run_hook(
        "gate_check.py",
        args=["--step", "0", "--gate", "verify",
              "--project-dir", os.environ["CLAUDE_PROJECT_DIR"]],
        timeout=10,
    )
    assert r.returncode == 0
    parsed = _parse_verdict(r.stdout)
    expected_keys = {"gate", "step", "verdict", "valid", "warnings"}
    assert expected_keys.issubset(parsed.keys()), (
        f"missing required keys; got {set(parsed.keys())}"
    )
