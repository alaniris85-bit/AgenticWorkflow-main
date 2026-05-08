"""
Hook integration tests for workflow_parser.py.

Coverage:
  - Step extraction (count + IDs)
  - Phase boundary detection
  - Step→Phase mapping
  - (human) marker detection
  - axis_1 FAIL on missing step
  - axis_5 FAIL on missing parent-borrowed agent file
  - axis_6 FAIL on missing parent core validator
  - axis_7 FAIL on missing star keyword
  - axis_8 FAIL on corrupted SOT declaration
  - Registry emission writes READ-ONLY METADATA header
  - Registry emission OFF by default (no write without --emit-registry)
  - JSON output includes dispatch_blocked=true unconditionally
  - Real prompt/workflow.md PASSES all 8 axes (integration)

L4 protected paths (real .claude/hooks/scripts, real workflow.md is in prompt/
which is NOT protected) — tests run against synthetic copies in tmp_path.
"""

import json
import subprocess
import sys
from pathlib import Path

import pytest


PARENT_BORROWED_AGENTS = ["reviewer", "fact-checker", "translator"]
PARENT_CORE_VALIDATORS = [
    "validate_workflow.py",
    "validate_pacs.py",
    "validate_review.py",
    "validate_translation.py",
    "validate_traceability.py",
    "validate_domain_knowledge.py",
    "validate_verification.py",
    "validate_diagnosis.py",
    "validate_retry_budget.py",
]


def _build_workflow_text(
    *, drop_step=None, drop_keyword=None, corrupt_sot=False,
    drop_human_marker=False,
):
    """Build a synthetic minimal valid workflow.md text. Optionally inject defects."""
    parts = []
    parts.append('SOT: "Single Source of Truth — `.claude/state.yaml` 단일"')
    if corrupt_sot:
        parts[-1] = 'SOT: "elsewhere"'
    parts.append("")
    keywords = ["V-5", "V-6", "V-7", "V-8"]
    if drop_keyword:
        keywords = [k for k in keywords if k != drop_keyword]
    parts.append("Keywords: " + " ".join(keywords))
    parts.append("")

    parts.append("# Phase 1 — Research")
    parts.append("")
    for i in range(1, 6):
        if i == drop_step:
            continue
        marker = "(human) " if (i == 2 and not drop_human_marker) else ""
        parts.append(f"### Step {i}. {marker}Title {i}")
        parts.append("- **★ 제1 목적 연결**: dummy")
        parts.append("")

    parts.append("# Phase 2 — Planning")
    parts.append("")
    for i in range(6, 11):
        if i == drop_step:
            continue
        marker = "(human) " if (i == 10 and not drop_human_marker) else ""
        parts.append(f"### Step {i}. {marker}Title {i}")
        parts.append("- **★ 제1 목적 연결**: dummy")
        parts.append("")

    parts.append("# Phase 3 — Implementation")
    parts.append("")
    for i in range(11, 19):
        if i == drop_step:
            continue
        parts.append(f"### Step {i}. Title {i}")
        parts.append("- **★ 제1 목적 연결**: dummy")
        parts.append("")

    parts.append("## Claude Code Configuration")
    parts.append("")
    parts.append("### Sub-agents")
    parts.append("")
    parts.append("```yaml")
    parts.append("# .claude/agents/test-agent.md")
    parts.append("---")
    parts.append("name: test-agent")
    parts.append("---")
    parts.append("```")
    parts.append("")
    parts.append("> **부모 차용 sub-agent (직접 유전, 수정 0건)**:")
    for a in PARENT_BORROWED_AGENTS:
        parts.append(f"> - `@{a}` (`.claude/agents/{a}.md`)")
    parts.append("")
    parts.append("### Verification — referenced validators")
    for v in PARENT_CORE_VALIDATORS:
        parts.append(f"- `{v}`")

    return "\n".join(parts) + "\n"


@pytest.fixture
def synthetic_project(isolated_project):
    """Create a synthetic project layout under tmp_path with all dependencies."""
    root = isolated_project
    (root / "prompt").mkdir(parents=True, exist_ok=True)
    (root / ".claude" / "agents").mkdir(parents=True, exist_ok=True)
    (root / ".claude" / "hooks" / "scripts").mkdir(parents=True, exist_ok=True)
    for a in PARENT_BORROWED_AGENTS:
        (root / ".claude" / "agents" / f"{a}.md").write_text("stub", encoding="utf-8")
    for v in PARENT_CORE_VALIDATORS:
        (root / ".claude" / "hooks" / "scripts" / v).write_text("# stub", encoding="utf-8")
    return root


def _run_parser(project_root, workflow_path=None, emit_registry=False, json_out=True,
                hook_scripts_dir=None):
    """Invoke workflow_parser.py as subprocess; return (returncode, parsed_json_or_stdout)."""
    real_script = (
        Path(hook_scripts_dir) / "workflow_parser.py"
        if hook_scripts_dir
        else Path(__file__).resolve().parents[2]
        / ".claude" / "hooks" / "scripts" / "workflow_parser.py"
    )
    cmd = [
        sys.executable, str(real_script),
        "--project-root", str(project_root),
    ]
    if workflow_path:
        cmd += ["--workflow-path", str(workflow_path)]
    if emit_registry:
        cmd.append("--emit-registry")
    if json_out:
        cmd.append("--json")
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
    if json_out and result.returncode in (0, 2):
        try:
            return result.returncode, json.loads(result.stdout)
        except json.JSONDecodeError:
            return result.returncode, result.stdout
    return result.returncode, result.stdout


# =============================================================================
# Synthetic — happy path
# =============================================================================

def test_synthetic_minimal_workflow_all_axes_pass(synthetic_project, hook_scripts_dir):
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(), encoding="utf-8")
    rc, report = _run_parser(synthetic_project, hook_scripts_dir=hook_scripts_dir)
    assert rc == 0, f"expected PASS but got FAIL: {report}"
    assert report["all_pass"] is True
    assert report["total_steps"] == 18
    assert report["total_phases"] == 3
    for axis_name, axis_data in report["axes"].items():
        assert axis_data["pass"] is True, f"{axis_name} unexpectedly FAIL: {axis_data}"


def test_dispatch_blocked_unconditional(synthetic_project, hook_scripts_dir):
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(), encoding="utf-8")
    rc, report = _run_parser(synthetic_project, hook_scripts_dir=hook_scripts_dir)
    assert report["dispatch_blocked"] is True


def test_phase_mapping_step_to_phase(synthetic_project, hook_scripts_dir):
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(), encoding="utf-8")
    rc, report = _run_parser(synthetic_project, hook_scripts_dir=hook_scripts_dir)
    assert rc == 0
    detail = report["axes"]["axis_3_phase_mapping_correct"]["detail"]
    assert "Research(1-5)" in detail


def test_human_steps_canonical(synthetic_project, hook_scripts_dir):
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(), encoding="utf-8")
    rc, report = _run_parser(synthetic_project, hook_scripts_dir=hook_scripts_dir)
    detail = report["axes"]["axis_4_human_steps_canonical"]["detail"]
    assert "[2, 10]" in detail


# =============================================================================
# Synthetic — defect injection (axis FAIL)
# =============================================================================

def test_axis_1_fail_on_missing_step(synthetic_project, hook_scripts_dir):
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(drop_step=7), encoding="utf-8")
    rc, report = _run_parser(synthetic_project, hook_scripts_dir=hook_scripts_dir)
    assert rc == 2
    assert report["all_pass"] is False
    assert report["axes"]["axis_1_step_ids_complete"]["pass"] is False
    assert "missing=[7]" in report["axes"]["axis_1_step_ids_complete"]["detail"]


def test_axis_5_fail_on_missing_borrowed_agent(synthetic_project, hook_scripts_dir):
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(), encoding="utf-8")
    (synthetic_project / ".claude" / "agents" / "translator.md").unlink()
    rc, report = _run_parser(synthetic_project, hook_scripts_dir=hook_scripts_dir)
    assert rc == 2
    assert report["axes"]["axis_5_subagent_refs_valid"]["pass"] is False
    assert "translator" in report["axes"]["axis_5_subagent_refs_valid"]["detail"]


def test_axis_6_fail_on_missing_core_validator(synthetic_project, hook_scripts_dir):
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(), encoding="utf-8")
    (synthetic_project / ".claude" / "hooks" / "scripts" / "validate_workflow.py").unlink()
    rc, report = _run_parser(synthetic_project, hook_scripts_dir=hook_scripts_dir)
    assert rc == 2
    assert report["axes"]["axis_6_hook_validators_exist"]["pass"] is False
    assert "validate_workflow.py" in report["axes"]["axis_6_hook_validators_exist"]["detail"]


def test_axis_7_fail_on_missing_star_keyword(synthetic_project, hook_scripts_dir):
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(drop_keyword="V-7"), encoding="utf-8")
    rc, report = _run_parser(synthetic_project, hook_scripts_dir=hook_scripts_dir)
    assert rc == 2
    assert report["axes"]["axis_7_star_keywords_intact"]["pass"] is False
    assert "V-7" in report["axes"]["axis_7_star_keywords_intact"]["detail"]


def test_axis_8_fail_on_corrupted_sot(synthetic_project, hook_scripts_dir):
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(corrupt_sot=True), encoding="utf-8")
    rc, report = _run_parser(synthetic_project, hook_scripts_dir=hook_scripts_dir)
    assert rc == 2
    assert report["axes"]["axis_8_sot_declaration_intact"]["pass"] is False


# =============================================================================
# Registry emission
# =============================================================================

def test_registry_not_emitted_by_default(synthetic_project, hook_scripts_dir):
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(), encoding="utf-8")
    registry_path = synthetic_project / "step-registry.yaml"
    rc, report = _run_parser(synthetic_project, hook_scripts_dir=hook_scripts_dir,
                              emit_registry=False)
    assert rc == 0
    assert not registry_path.exists()
    assert "registry_emitted" not in report


def test_registry_emit_writes_readonly_metadata_header(synthetic_project, hook_scripts_dir):
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(), encoding="utf-8")
    registry_path = synthetic_project / "step-registry.yaml"
    rc, report = _run_parser(synthetic_project, hook_scripts_dir=hook_scripts_dir,
                              emit_registry=True)
    assert rc == 0
    assert registry_path.exists()
    content = registry_path.read_text(encoding="utf-8")
    assert content.startswith("# step-registry.yaml — READ-ONLY METADATA")
    assert "THIS IS NOT runtime state" in content
    assert "THIS IS NOT the SOT" in content


def test_registry_contains_18_steps_and_3_phases(synthetic_project, hook_scripts_dir):
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(), encoding="utf-8")
    registry_path = synthetic_project / "step-registry.yaml"
    _run_parser(synthetic_project, hook_scripts_dir=hook_scripts_dir, emit_registry=True)
    content = registry_path.read_text(encoding="utf-8")
    assert "total_steps: 18" in content
    for i in range(1, 19):
        assert f"step_id: {i}" in content
    for phase in ("Research", "Planning", "Implementation"):
        assert f'name: "{phase}"' in content


# =============================================================================
# Integration — real workflow.md
# =============================================================================

def test_real_workflow_passes_all_axes(project_root, hook_scripts_dir):
    """Integration: actual prompt/workflow.md (1950 lines) passes all 8 axes."""
    real_workflow = project_root / "prompt" / "workflow.md"
    if not real_workflow.exists():
        pytest.skip(f"no real workflow.md at {real_workflow}")
    rc, report = _run_parser(project_root, workflow_path=real_workflow,
                              hook_scripts_dir=hook_scripts_dir)
    assert rc == 0, f"real workflow.md failed: {report}"
    assert report["total_steps"] == 18
    assert report["total_phases"] == 3
    assert report["all_pass"] is True


# =============================================================================
# Table format (2-i)
# =============================================================================

def _run_parser_format(project_root, fmt, hook_scripts_dir, workflow_path=None):
    """Invoke parser with --format=<fmt>; return (rc, stdout)."""
    real_script = (
        Path(hook_scripts_dir) / "workflow_parser.py"
        if hook_scripts_dir
        else Path(__file__).resolve().parents[2]
        / ".claude" / "hooks" / "scripts" / "workflow_parser.py"
    )
    cmd = [
        sys.executable, str(real_script),
        "--project-root", str(project_root),
        "--format", fmt,
    ]
    if workflow_path:
        cmd += ["--workflow-path", str(workflow_path)]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
    return result.returncode, result.stdout


def test_format_table_emits_korean_headers(synthetic_project, hook_scripts_dir):
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(), encoding="utf-8")
    rc, stdout = _run_parser_format(synthetic_project, "table", hook_scripts_dir)
    assert rc == 0
    assert "검증 축" in stdout
    assert "결과" in stdout
    assert "세부 내용" in stdout


def test_format_table_includes_korean_axis_names(synthetic_project, hook_scripts_dir):
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(), encoding="utf-8")
    rc, stdout = _run_parser_format(synthetic_project, "table", hook_scripts_dir)
    assert rc == 0
    assert "Step ID 완전성" in stdout
    assert "Phase 매핑" in stdout
    assert "★ 키워드 무결성" in stdout
    assert "SOT 선언 무결성" in stdout


def test_format_table_includes_pass_marker(synthetic_project, hook_scripts_dir):
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(), encoding="utf-8")
    rc, stdout = _run_parser_format(synthetic_project, "table", hook_scripts_dir)
    assert rc == 0
    assert "✅ PASS" in stdout
    assert "전체 PASS" in stdout


def test_format_table_shows_fail_when_axis_fails(synthetic_project, hook_scripts_dir):
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(drop_step=7), encoding="utf-8")
    rc, stdout = _run_parser_format(synthetic_project, "table", hook_scripts_dir)
    assert rc == 2
    assert "❌ FAIL" in stdout
    assert "전체 FAIL" in stdout


def test_format_text_default_unchanged(synthetic_project, hook_scripts_dir):
    """Backward compat: text format (default) is unchanged."""
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(), encoding="utf-8")
    rc, stdout = _run_parser_format(synthetic_project, "text", hook_scripts_dir)
    assert rc == 0
    assert "Validation axes:" in stdout
    assert "[PASS]" in stdout


def test_json_flag_backward_compat_with_format(synthetic_project, hook_scripts_dir):
    """--json flag still works as alias for --format=json."""
    wf = synthetic_project / "prompt" / "workflow.md"
    wf.write_text(_build_workflow_text(), encoding="utf-8")
    real_script = (
        Path(hook_scripts_dir) / "workflow_parser.py"
        if hook_scripts_dir
        else Path(__file__).resolve().parents[2]
        / ".claude" / "hooks" / "scripts" / "workflow_parser.py"
    )
    cmd = [
        sys.executable, str(real_script),
        "--project-root", str(synthetic_project),
        "--json",
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
    assert result.returncode == 0
    parsed = json.loads(result.stdout)
    assert parsed["all_pass"] is True


# =============================================================================
# Original integration test
# =============================================================================

def test_real_workflow_does_not_emit_registry_to_real_project(
    project_root, hook_scripts_dir
):
    """Read-only invariant: parser without --emit-registry leaves no side effects."""
    real_workflow = project_root / "prompt" / "workflow.md"
    if not real_workflow.exists():
        pytest.skip("no real workflow.md")
    # Run against real project root WITHOUT --emit-registry
    # (real step-registry.yaml may or may not exist from prior --emit-registry runs;
    #  this test only asserts no NEW write happens in the absence of the flag)
    before_mtime = (
        (project_root / "step-registry.yaml").stat().st_mtime
        if (project_root / "step-registry.yaml").exists()
        else None
    )
    rc, _ = _run_parser(project_root, workflow_path=real_workflow,
                        hook_scripts_dir=hook_scripts_dir, emit_registry=False)
    assert rc == 0
    after_mtime = (
        (project_root / "step-registry.yaml").stat().st_mtime
        if (project_root / "step-registry.yaml").exists()
        else None
    )
    assert before_mtime == after_mtime, "registry mtime changed despite --emit-registry off"
