"""Hook integration — validate_workflow.py (W1-W8 DNA inheritance).

Standalone CLI invoked after workflow generation. Validates that a generated
workflow.md inherits the parent constitutional genome (Inherited DNA, Patterns
table, Constitutional Principles, CAP, plus Verification-Validator consistency
W7/W8). Failure means a child organism is born without the parent genome —
soul.md §0 violation.

Contract (validate_workflow.py docstring lines 14-26):
  exit 0 — validation completed (check JSON "valid" field)
  exit 1 — argument error or fatal failure
  stdout — single JSON object with "valid", "warnings", optional "remediations"
"""
import json

import pytest

pytestmark = pytest.mark.hook


# ---------------------------------------------------------------------------
# Workflow.md fixture builder
# ---------------------------------------------------------------------------

_BASE_BODY = (
    "# Workflow\n\n"
    "Some descriptive prose to push the file past the 500-byte W2 floor. "
    "Children inherit the parent's constitution, validators, and patterns. "
    "This text is intentionally verbose to reach the size threshold without "
    "duplicating the structural sections that W3-W8 inspect. " * 3
    + "\n\n"
)

_DNA_HEADER = "## Inherited DNA\n\n"

_PATTERNS_TABLE = (
    "Inherited Patterns from parent:\n\n"
    "| Pattern | Source | Status |\n"
    "|---------|--------|--------|\n"
    "| SOT     | AGENTS.md §2 | inherited |\n"
    "| RLM     | soul.md §1.4 | inherited |\n"
    "| pACS    | AGENTS.md §5 | inherited |\n"
    "\n"
)

_CONSTITUTIONAL = "## Constitutional Principles\n\nQuality first; SOT invariant.\n\n"

_CAP_REF = "Coding Anchor Points: CAP-1 thinking, CAP-2 simplicity, CAP-3 goal, CAP-4 surgical.\n\n"


def _build_workflow(
    *, dna=True, table_rows=3, constitutional=True, cap=True,
    ct_verify=False, ct_validate=False,
    dks_verify=False, dks_validate=False,
    extra_padding=0,
):
    parts = [_BASE_BODY]
    if dna:
        parts.append(_DNA_HEADER)
    if table_rows is not None:
        rows = [
            "| SOT     | AGENTS.md §2 | inherited |",
            "| RLM     | soul.md §1.4 | inherited |",
            "| pACS    | AGENTS.md §5 | inherited |",
            "| ULW     | docs/protocols/ulw-mode.md | inherited |",
        ]
        body = (
            "Inherited Patterns from parent:\n\n"
            "| Pattern | Source | Status |\n"
            "|---------|--------|--------|\n"
        )
        body += "\n".join(rows[:table_rows]) + "\n\n"
        parts.append(body)
    if constitutional:
        parts.append(_CONSTITUTIONAL)
    if cap:
        parts.append(_CAP_REF)
    if ct_verify:
        parts.append("Verification: cross-step traceability required for all outputs.\n\n")
    if ct_validate:
        parts.append("Post-processing: validate_traceability.py --step N\n\n")
    if dks_verify:
        parts.append("Verification: domain knowledge structure (domain-knowledge.yaml).\n\n")
    if dks_validate:
        parts.append("Post-processing: validate_domain_knowledge.py --step N\n\n")
    if extra_padding:
        parts.append("Padding. " * extra_padding + "\n")
    return "".join(parts)


def _run(run_hook, workflow_path):
    return run_hook(
        "validate_workflow.py",
        args=["--workflow-path", str(workflow_path)],
        timeout=15,
    )


def _parse(stdout):
    return json.loads(stdout)


# ---------------------------------------------------------------------------
# Happy path
# ---------------------------------------------------------------------------


def test_happy_all_w1_to_w6(run_hook, isolated_project):
    """Valid workflow with W1-W6 satisfied + no W7/W8 trigger → valid=true."""
    wf = isolated_project / "workflow.md"
    wf.write_text(_build_workflow(), encoding="utf-8")
    r = _run(run_hook, wf)
    assert r.returncode == 0, f"stderr={r.stderr}"
    out = _parse(r.stdout)
    assert out["valid"] is True, f"warnings={out['warnings']}"
    assert out["warnings"] == []
    assert "remediations" not in out


# ---------------------------------------------------------------------------
# W1-W8 individual failure modes
# ---------------------------------------------------------------------------


def test_w1_missing_file(run_hook, isolated_project):
    """W1: nonexistent path → valid=false, exit 0 (not fatal)."""
    missing = isolated_project / "no_such_workflow.md"
    r = _run(run_hook, missing)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("W1 FAIL" in w for w in out["warnings"])
    assert "remediations" in out and "W1" in out["remediations"]


def test_w2_too_small(run_hook, isolated_project):
    """W2: file under 500 bytes → W2 FAIL warning + valid=false."""
    wf = isolated_project / "tiny.md"
    wf.write_text("## Inherited DNA\nshort\n", encoding="utf-8")
    r = _run(run_hook, wf)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("W2 FAIL" in w for w in out["warnings"])


def test_w3_missing_dna_header(run_hook, isolated_project):
    """W3: no '## Inherited DNA' → W3 FAIL."""
    wf = isolated_project / "no_dna.md"
    wf.write_text(_build_workflow(dna=False), encoding="utf-8")
    r = _run(run_hook, wf)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("W3 FAIL" in w for w in out["warnings"])
    assert "W3" in out.get("remediations", {})


def test_w4_too_few_table_rows(run_hook, isolated_project):
    """W4: Inherited Patterns table with 2 data rows → W4 FAIL."""
    wf = isolated_project / "thin_table.md"
    wf.write_text(_build_workflow(table_rows=2), encoding="utf-8")
    r = _run(run_hook, wf)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("W4 FAIL" in w for w in out["warnings"])


def test_w5_missing_constitutional(run_hook, isolated_project):
    """W5: no Constitutional Principles → W5 FAIL."""
    wf = isolated_project / "no_const.md"
    wf.write_text(_build_workflow(constitutional=False), encoding="utf-8")
    r = _run(run_hook, wf)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("W5 FAIL" in w for w in out["warnings"])


def test_w6_missing_cap(run_hook, isolated_project):
    """W6: no CAP-1..4 reference → W6 FAIL."""
    wf = isolated_project / "no_cap.md"
    wf.write_text(_build_workflow(cap=False), encoding="utf-8")
    r = _run(run_hook, wf)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("W6 FAIL" in w for w in out["warnings"])


def test_w7_traceability_without_validator(run_hook, isolated_project):
    """W7: cross-step traceability mentioned in Verification but no
    validate_traceability post-processing → W7 FAIL."""
    wf = isolated_project / "ct_no_val.md"
    wf.write_text(
        _build_workflow(ct_verify=True, ct_validate=False), encoding="utf-8",
    )
    r = _run(run_hook, wf)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("W7 FAIL" in w for w in out["warnings"])


def test_w7_traceability_with_validator_passes(run_hook, isolated_project):
    """W7: when both Verification mention AND validator post-processing exist,
    no W7 FAIL is raised."""
    wf = isolated_project / "ct_full.md"
    wf.write_text(
        _build_workflow(ct_verify=True, ct_validate=True), encoding="utf-8",
    )
    r = _run(run_hook, wf)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is True, f"warnings={out['warnings']}"


def test_w8_dks_without_validator(run_hook, isolated_project):
    """W8: domain-knowledge.yaml referenced but no validate_domain_knowledge → W8 FAIL."""
    wf = isolated_project / "dks_no_val.md"
    wf.write_text(
        _build_workflow(dks_verify=True, dks_validate=False), encoding="utf-8",
    )
    r = _run(run_hook, wf)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("W8 FAIL" in w for w in out["warnings"])


def test_argparse_missing_required_flag(run_hook):
    """argparse: --workflow-path required → exit 2 (argparse) or 1 (caught)."""
    r = run_hook("validate_workflow.py", args=[], timeout=10)
    # argparse default is exit 2 on missing required arg.
    assert r.returncode in (1, 2), f"unexpected exit={r.returncode}"


def test_stdout_is_single_json_object(run_hook, isolated_project):
    """Contract: stdout must parse as single JSON object regardless of valid."""
    wf = isolated_project / "any.md"
    wf.write_text("nope", encoding="utf-8")
    r = _run(run_hook, wf)
    assert r.returncode == 0
    parsed = _parse(r.stdout)
    assert isinstance(parsed, dict)
    assert {"valid", "workflow_path", "warnings"}.issubset(parsed.keys())
