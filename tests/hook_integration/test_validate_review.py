"""Hook integration — validate_review.py (R1-R5 + pACS delta reconciliation).

Adversarial review is the cross-verify net. ADR-053 (R-2 meta-hallucination
containment) makes review's deterministic shape — Pre-mortem, Issues table,
independent pACS, explicit Verdict — the only mechanism that catches the
reviewer hallucinating its own report. Without R1-R5, a "rubber-stamp" PASS
slips into autopilot and ULW I-3 retry budget cannot bound it.

Contract (validate_review.py docstring lines 12-15):
  exit 0 — validation completed (check JSON "valid")
  exit 1 — argument error or fatal failure
"""
import json

import pytest

pytestmark = pytest.mark.hook


# ---------------------------------------------------------------------------
# Review log fixture builder
# ---------------------------------------------------------------------------


_VALID_REVIEW_TEMPLATE = """# Review Report — step {step}

## Pre-mortem

Hypothetical failure modes considered. Adversarial framing applied.

## Issues Found

| # | Severity | Location | Problem | Fix |
|---|----------|----------|---------|-----|
| 1 | Critical | foo.py:10 | Off-by-one | Use range(N) |
| 2 | Warning  | bar.py:5  | Unused import | Remove |
| 3 | Suggestion | baz.py:30 | Naming | Rename to total_count |

## Independent pACS

| Dim | Score |
|-----|-------|
| F | 80 |
| C | 75 |
| L | 78 |

Reviewer pACS = min(F,C,L) = 75

## Verdict: {verdict}

End of report.
"""


def _make_review_log(
    project_dir, step, *,
    verdict="PASS",
    custom_content=None,
):
    rdir = project_dir / "review-logs"
    rdir.mkdir(parents=True, exist_ok=True)
    path = rdir / f"step-{step}-review.md"
    if custom_content is not None:
        path.write_text(custom_content, encoding="utf-8")
        return path
    path.write_text(
        _VALID_REVIEW_TEMPLATE.format(step=step, verdict=verdict),
        encoding="utf-8",
    )
    return path


def _make_generator_pacs(project_dir, step, score):
    """Build a generator pacs-logs/step-N-pacs.md with the requested score
    so calculate_pacs_delta has a comparand."""
    pdir = project_dir / "pacs-logs"
    pdir.mkdir(parents=True, exist_ok=True)
    path = pdir / f"step-{step}-pacs.md"
    path.write_text(
        f"# pACS Log — step {step}\n\n"
        "## Pre-mortem\n\nGenerator self-assessment.\n\n"
        "| Dim | Score |\n|-----|-------|\n"
        f"| F | {score} |\n| C | {score} |\n| L | {score} |\n\n"
        f"Generator pACS = {score}\n"
        f"pACS = min(F,C,L) = {score}\n",
        encoding="utf-8",
    )
    return path


def _run(run_hook, project_dir, step):
    return run_hook(
        "validate_review.py",
        args=["--step", str(step), "--project-dir", str(project_dir)],
        timeout=15,
    )


def _parse(stdout):
    return json.loads(stdout)


# ---------------------------------------------------------------------------
# Happy path
# ---------------------------------------------------------------------------


def test_happy_pass_verdict(run_hook, isolated_project):
    """All R1-R5 satisfied + verdict PASS + 3 issues → valid=true."""
    _make_review_log(isolated_project, 1, verdict="PASS")
    r = _run(run_hook, isolated_project, 1)
    assert r.returncode == 0, f"stderr={r.stderr}"
    out = _parse(r.stdout)
    assert out["valid"] is True, f"warnings={out['warnings']}"
    assert out["verdict"] == "PASS"
    assert out["issues_count"] >= 1
    assert out["critical_count"] >= 1
    assert out["warning_count"] >= 1


def test_happy_fail_verdict(run_hook, isolated_project):
    """All R1-R5 satisfied + explicit verdict FAIL → R1-R5 still pass; verdict=FAIL."""
    _make_review_log(isolated_project, 2, verdict="FAIL")
    r = _run(run_hook, isolated_project, 2)
    assert r.returncode == 0
    out = _parse(r.stdout)
    # R1-R5 are about structure; an explicit FAIL verdict satisfies R4.
    assert out["valid"] is True
    assert out["verdict"] == "FAIL"


# ---------------------------------------------------------------------------
# R1-R5 failure modes
# ---------------------------------------------------------------------------


def test_r1_missing_file(run_hook, isolated_project):
    """R1: review log missing → valid=false, R1 warning."""
    r = _run(run_hook, isolated_project, 99)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("R1 FAIL" in w for w in out["warnings"])


def test_r2_too_small(run_hook, isolated_project):
    """R2: review under MIN_OUTPUT_SIZE (100 bytes) → R2 FAIL."""
    _make_review_log(isolated_project, 3, custom_content="tiny review\n")
    r = _run(run_hook, isolated_project, 3)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("R2 FAIL" in w for w in out["warnings"])


def test_r3_missing_required_section(run_hook, isolated_project):
    """R3: a required section header missing → R3 FAIL.
    Drop '## Verdict' header line entirely (will also fail R4)."""
    full = _VALID_REVIEW_TEMPLATE.format(step=4, verdict="PASS")
    # Remove the "## Verdict: PASS" line plus surrounding blank
    # Replace verdict header with non-matching prose to fail R3.
    bad = full.replace("## Verdict: PASS", "Conclusion: looks fine")
    _make_review_log(isolated_project, 4, custom_content=bad)
    r = _run(run_hook, isolated_project, 4)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    # Either R3 or R4 must be reported; both are acceptable, since the
    # contract says "missing section" and "no verdict" are both true.
    assert any("R3 FAIL" in w or "R4 FAIL" in w for w in out["warnings"])


def test_r4_no_verdict_token(run_hook, isolated_project):
    """R4: '## Verdict' header exists but no PASS/FAIL token → R4 FAIL."""
    full = _VALID_REVIEW_TEMPLATE.format(step=5, verdict="PASS")
    # Replace verdict line so the header survives but the token disappears
    bad = full.replace("## Verdict: PASS", "## Verdict\n\nUndecided.")
    _make_review_log(isolated_project, 5, custom_content=bad)
    r = _run(run_hook, isolated_project, 5)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("R4 FAIL" in w for w in out["warnings"])
    assert out["verdict"] is None


def test_r5_zero_issues_blocks_rubber_stamp(run_hook, isolated_project):
    """R5: issues table with 0 data rows → R5 FAIL (rubber-stamp prevention)."""
    full = _VALID_REVIEW_TEMPLATE.format(step=6, verdict="PASS")
    # Remove the three "| 1 | ..." style rows
    bad_lines = []
    for line in full.splitlines():
        if line.startswith("| 1 ") or line.startswith("| 2 ") or line.startswith("| 3 "):
            continue
        bad_lines.append(line)
    bad = "\n".join(bad_lines) + "\n"
    _make_review_log(isolated_project, 6, custom_content=bad)
    r = _run(run_hook, isolated_project, 6)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("R5 FAIL" in w for w in out["warnings"])
    assert out["issues_count"] == 0


# ---------------------------------------------------------------------------
# pACS delta reconciliation
# ---------------------------------------------------------------------------


def test_delta_triggers_reconciliation(run_hook, isolated_project):
    """Generator pACS=92 vs reviewer pACS=75 → delta=17 ≥ 15 →
    needs_reconciliation=true and warning emitted."""
    _make_review_log(isolated_project, 7, verdict="PASS")
    _make_generator_pacs(isolated_project, 7, score=92)
    r = _run(run_hook, isolated_project, 7)
    assert r.returncode == 0
    out = _parse(r.stdout)
    # R1-R5 still pass; reconciliation is a separate concern
    assert out["needs_reconciliation"] is True
    assert out["pacs_delta"] is not None and out["pacs_delta"] >= 15
    assert any("pACS Delta" in w for w in out["warnings"])


def test_stdout_is_single_json_object(run_hook, isolated_project):
    r = _run(run_hook, isolated_project, 999)
    assert r.returncode == 0
    parsed = _parse(r.stdout)
    assert isinstance(parsed, dict)
    assert {"valid", "step", "verdict", "warnings"}.issubset(parsed.keys())
