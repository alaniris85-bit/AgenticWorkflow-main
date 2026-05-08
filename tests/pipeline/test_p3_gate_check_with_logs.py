"""Pipeline P3 (extension) — gate_check.py with real on-disk logs.

The existing test_p3_gate_check.py exercises bootstrap, missing logs, and the
JSON contract. This module covers the *log-fed* paths that complete the
deterministic-gate guarantee on which ADR-053 (R-2 cross-verify) depends:

  verify gate + valid V1a-V1c log    → exit 0, verdict=PASS
  verify gate + V1c logical FAIL log → exit 2, verdict=FAIL
  review gate + R1-R5 + verdict PASS → exit 0, verdict=PASS
  review gate + R1-R5 + verdict FAIL → exit 2, verdict=FAIL
"""
import json
import os

import pytest

pytestmark = [pytest.mark.pipeline, pytest.mark.p3]


# ---------------------------------------------------------------------------
# Verification log builder (V1a-V1c shape)
# ---------------------------------------------------------------------------


def _make_verification_log(project_dir, step, *, criteria, overall):
    vdir = project_dir / "verification-logs"
    vdir.mkdir(parents=True, exist_ok=True)
    path = vdir / f"step-{step}-verify.md"
    rows = "\n".join(f"| {name} | {result} | evidence-{i} |"
                     for i, (name, result) in enumerate(criteria))
    body = (
        f"# Verification — step {step}\n\n"
        "## Criteria\n\n"
        "| Criterion | Result | Evidence |\n"
        "|-----------|--------|----------|\n"
        f"{rows}\n\n"
        f"## Overall: {overall}\n\n"
        "Detailed analysis prose to push past the MIN_OUTPUT_SIZE floor "
        "of 100 bytes. " * 4
    )
    path.write_text(body, encoding="utf-8")
    return path


# ---------------------------------------------------------------------------
# Review log builder (R1-R5 shape) — duplicated minimally from the
# hook_integration test so this pipeline file is self-contained.
# ---------------------------------------------------------------------------

_REVIEW_TEMPLATE = """# Review — step {step}

## Pre-mortem

Adversarial framing.

## Issues Found

| # | Severity | Location | Problem | Fix |
|---|----------|----------|---------|-----|
| 1 | Critical | x.py:1 | issue | fix |

## Independent pACS

| Dim | Score |
|-----|-------|
| F | 80 |
| C | 80 |
| L | 80 |

Reviewer pACS = min(F,C,L) = 80

## Verdict: {verdict}
"""


def _make_review_log(project_dir, step, *, verdict):
    rdir = project_dir / "review-logs"
    rdir.mkdir(parents=True, exist_ok=True)
    path = rdir / f"step-{step}-review.md"
    path.write_text(_REVIEW_TEMPLATE.format(step=step, verdict=verdict),
                    encoding="utf-8")
    return path


def _gate(run_hook, project_dir, *, step, gate):
    return run_hook(
        "gate_check.py",
        args=["--step", str(step), "--gate", gate,
              "--project-dir", str(project_dir)],
        timeout=10,
    )


def _parse(stdout):
    return json.loads(stdout)


# ---------------------------------------------------------------------------
# verify gate
# ---------------------------------------------------------------------------


def test_verify_gate_pass_with_valid_log(run_hook, isolated_project):
    """All criteria PASS + Overall: PASS → gate exits 0, verdict=PASS."""
    _make_verification_log(
        isolated_project, 1,
        criteria=[("Output exists", "PASS"),
                  ("Schema valid",  "PASS"),
                  ("Size threshold", "PASS")],
        overall="PASS",
    )
    r = _gate(run_hook, isolated_project, step=1, gate="verify")
    assert r.returncode == 0, f"stderr={r.stderr}\nstdout={r.stdout}"
    out = _parse(r.stdout)
    assert out["verdict"] == "PASS"
    assert out["valid"] is True


def test_verify_gate_fail_on_v1c_inconsistency(run_hook, isolated_project):
    """One criterion FAIL but Overall declared PASS → V1c logical FAIL,
    gate exits 2 with verdict=FAIL."""
    _make_verification_log(
        isolated_project, 2,
        criteria=[("Output exists", "PASS"),
                  ("Schema valid",  "FAIL"),
                  ("Size threshold", "PASS")],
        overall="PASS",
    )
    r = _gate(run_hook, isolated_project, step=2, gate="verify")
    assert r.returncode == 2, (
        f"V1c logical inconsistency must block (exit 2); "
        f"got {r.returncode}\nstderr={r.stderr}\nstdout={r.stdout}"
    )
    out = _parse(r.stdout)
    assert out["verdict"] == "FAIL"
    assert out["valid"] is False


# ---------------------------------------------------------------------------
# review gate
# ---------------------------------------------------------------------------


def test_review_gate_pass_with_valid_log(run_hook, isolated_project):
    """R1-R5 satisfied + verdict PASS → gate exits 0."""
    _make_review_log(isolated_project, 1, verdict="PASS")
    r = _gate(run_hook, isolated_project, step=1, gate="review")
    assert r.returncode == 0, f"stderr={r.stderr}\nstdout={r.stdout}"
    out = _parse(r.stdout)
    assert out["verdict"] == "PASS"
    assert out["valid"] is True


def test_review_gate_fail_with_explicit_fail_verdict(run_hook, isolated_project):
    """R1-R5 satisfied but verdict FAIL → gate must exit 2 (FAIL is FAIL).

    gate_check.py composes (is_valid AND verdict=='PASS'). An explicit FAIL
    must NOT be treated as PASS even though R1-R5 structurally hold."""
    _make_review_log(isolated_project, 2, verdict="FAIL")
    r = _gate(run_hook, isolated_project, step=2, gate="review")
    assert r.returncode == 2, (
        f"explicit FAIL verdict must block downstream Task; "
        f"got {r.returncode}\nstdout={r.stdout}"
    )
    out = _parse(r.stdout)
    assert out["verdict"] == "FAIL"
    assert out["valid"] is False
