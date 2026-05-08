"""Hook integration — validate_pacs.py (PA1-PA7 + L0 Anti-Skip Guard).

PA1-PA7 enforce the structural integrity of pACS (Pre-mortem Adversarial Color
Score) logs that gate every step transition. L0 Anti-Skip Guard prevents
pretending a step succeeded with no actual output. Both together ARE the
quality floor of the autopilot — without them the system cannot reject silent
empty progress (절대 기준 1).

Contract (validate_pacs.py docstring lines 14-17):
  exit 0 — validation completed (check JSON "valid")
  exit 1 — argument error or fatal failure
"""
import json

import pytest

pytestmark = pytest.mark.hook


# ---------------------------------------------------------------------------
# pACS log fixture builder
# ---------------------------------------------------------------------------


def _make_pacs_log(
    project_dir, step, *,
    pacs_type="general",
    dims=(("F", 80), ("C", 85), ("L", 75)),
    pre_mortem=True,
    declared_pacs=None,  # None → "pACS = min(F,C,L) = min(dims)"
    extra_text="Some additional analysis prose to satisfy minimum size. " * 3,
    custom_content=None,
):
    pacs_dir = project_dir / "pacs-logs"
    pacs_dir.mkdir(parents=True, exist_ok=True)
    if pacs_type == "translation":
        path = pacs_dir / f"step-{step}-translation-pacs.md"
    elif pacs_type == "review":
        path = pacs_dir / f"step-{step}-review-pacs.md"
    else:
        path = pacs_dir / f"step-{step}-pacs.md"

    if custom_content is not None:
        path.write_text(custom_content, encoding="utf-8")
        return path

    parts = [f"# pACS Log — step {step}\n\n"]
    if pre_mortem:
        parts.append(
            "## Pre-mortem\n"
            "1. Q1: what could go wrong?\n"
            "2. Q2: weakness to anticipate?\n"
            "3. Q3: risk vs reward?\n\n"
        )
    if dims:
        parts.append("## Dimensions\n\n")
        parts.append("| Dim | Score |\n|-----|-------|\n")
        for name, score in dims:
            parts.append(f"| {name} | {score} |\n")
        parts.append("\n")
        if declared_pacs is None:
            min_score = min(s for _, s in dims)
            parts.append(
                f"Final score: pACS = min({','.join(n for n, _ in dims)}) = {min_score}\n"
            )
        else:
            parts.append(f"Final score: pACS = {declared_pacs}\n")
    parts.append(extra_text)
    path.write_text("".join(parts), encoding="utf-8")
    return path


def _run(run_hook, project_dir, step, *, pacs_type="general", check_l0=False):
    args = [
        "--step", str(step),
        "--project-dir", str(project_dir),
        "--type", pacs_type,
    ]
    if check_l0:
        args.append("--check-l0")
    return run_hook("validate_pacs.py", args=args, timeout=15)


def _parse(stdout):
    return json.loads(stdout)


# ---------------------------------------------------------------------------
# Happy path
# ---------------------------------------------------------------------------


def test_happy_general(run_hook, isolated_project):
    """All PA1-PA5 satisfied + pACS GREEN → valid=true."""
    _make_pacs_log(isolated_project, 1)
    r = _run(run_hook, isolated_project, 1)
    assert r.returncode == 0, f"stderr={r.stderr}"
    out = _parse(r.stdout)
    assert out["valid"] is True, f"warnings={out['warnings']}"
    assert out["step"] == 1
    assert out["pacs_type"] == "general"


# ---------------------------------------------------------------------------
# Each PA failure mode
# ---------------------------------------------------------------------------


def test_pa1_missing_log(run_hook, isolated_project):
    """PA1: log file does not exist → valid=false."""
    r = _run(run_hook, isolated_project, 99)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("PA1 FAIL" in w for w in out["warnings"])


def test_pa2_too_small(run_hook, isolated_project):
    """PA2: log < 50 bytes → PA2 FAIL."""
    _make_pacs_log(
        isolated_project, 2,
        custom_content="tiny\n",
    )
    r = _run(run_hook, isolated_project, 2)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("PA2 FAIL" in w for w in out["warnings"])


def test_pa3_too_few_dimensions(run_hook, isolated_project):
    """PA3: only 2 dimension scores → PA3 FAIL."""
    _make_pacs_log(
        isolated_project, 3,
        dims=(("F", 80), ("C", 75)),
    )
    r = _run(run_hook, isolated_project, 3)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("PA3 FAIL" in w for w in out["warnings"])


def test_pa4_no_pre_mortem(run_hook, isolated_project):
    """PA4: no Pre-mortem keyword anywhere → PA4 FAIL."""
    # extra_text uses "analysis prose" — does not match any pre-mortem pattern
    _make_pacs_log(
        isolated_project, 4,
        pre_mortem=False,
        extra_text="Just plain commentary lacking the magic words. " * 5,
    )
    r = _run(run_hook, isolated_project, 4)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("PA4 FAIL" in w for w in out["warnings"])


def test_pa7_red_zone_blocks(run_hook, isolated_project):
    """PA7: pACS < 50 → RED zone, PA7 FAIL."""
    _make_pacs_log(
        isolated_project, 5,
        dims=(("F", 40), ("C", 45), ("L", 48)),
    )
    r = _run(run_hook, isolated_project, 5)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is False
    assert any("PA7 FAIL" in w for w in out["warnings"])


def test_arithmetic_t9_mismatch(run_hook, isolated_project):
    """T9: declared pACS != min(dims) → arithmetic FAIL."""
    _make_pacs_log(
        isolated_project, 6,
        dims=(("F", 80), ("C", 90), ("L", 85)),
        declared_pacs=72,  # min should be 80; 72 is wrong
    )
    r = _run(run_hook, isolated_project, 6)
    assert r.returncode == 0
    out = _parse(r.stdout)
    # T9 warning emitted; valid=false because PA5 surfaces FAIL
    assert any("T9" in w for w in out["warnings"]), f"warnings={out['warnings']}"


# ---------------------------------------------------------------------------
# Type variants
# ---------------------------------------------------------------------------


def test_type_translation_uses_separate_filename(run_hook, isolated_project):
    """type=translation reads step-N-translation-pacs.md (not step-N-pacs.md)."""
    _make_pacs_log(isolated_project, 7, pacs_type="translation")
    # Generic file does NOT exist; translation file does.
    r = _run(run_hook, isolated_project, 7, pacs_type="translation")
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is True, f"warnings={out['warnings']}"
    assert out["pacs_type"] == "translation"


def test_type_review_uses_separate_filename(run_hook, isolated_project):
    """type=review reads step-N-review-pacs.md."""
    _make_pacs_log(isolated_project, 8, pacs_type="review")
    r = _run(run_hook, isolated_project, 8, pacs_type="review")
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out["valid"] is True, f"warnings={out['warnings']}"


# ---------------------------------------------------------------------------
# L0 Anti-Skip Guard
# ---------------------------------------------------------------------------


def test_check_l0_no_sot_fails(run_hook, isolated_project):
    """--check-l0 with no SOT file → L0 FAIL."""
    _make_pacs_log(isolated_project, 9)  # PA passes
    r = _run(run_hook, isolated_project, 9, check_l0=True)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out.get("l0_valid") is False
    assert out["valid"] is False  # L0 failure invalidates overall


def test_check_l0_with_valid_sot_passes(run_hook, isolated_project):
    """--check-l0 with SOT pointing to a real, sufficient file → l0_valid=true."""
    # Build SOT: state.yaml at project root with outputs.step-10 → real file
    out_dir = isolated_project / "outputs"
    out_dir.mkdir(exist_ok=True)
    out_file = out_dir / "step10.md"
    out_file.write_text("# Step 10 output\n\n" + "Body content. " * 30, encoding="utf-8")
    # SOT canonical location: <project_dir>/.claude/state.yaml (sot_paths convention).
    sot_dir = isolated_project / ".claude"
    sot_dir.mkdir(exist_ok=True)
    sot = sot_dir / "state.yaml"
    sot.write_text(
        "outputs:\n"
        f"  step-10: outputs/step10.md\n",
        encoding="utf-8",
    )
    _make_pacs_log(isolated_project, 10)
    r = _run(run_hook, isolated_project, 10, check_l0=True)
    assert r.returncode == 0
    out = _parse(r.stdout)
    assert out.get("l0_valid") is True, f"l0_warnings={out.get('l0_warnings')}"
    assert out["valid"] is True


def test_stdout_is_single_json_object(run_hook, isolated_project):
    """Contract: stdout must parse as single JSON dict."""
    r = _run(run_hook, isolated_project, 999)
    assert r.returncode == 0
    parsed = _parse(r.stdout)
    assert isinstance(parsed, dict)
    assert {"valid", "step", "pacs_type", "warnings"}.issubset(parsed.keys())
