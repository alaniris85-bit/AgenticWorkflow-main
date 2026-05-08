#!/usr/bin/env python3
"""
workflow_parser.py — Read-only parser + dry-run validator for prompt/workflow.md.

Invoked via /resume command. Performs:
  1. Step metadata extraction (1-18) from `### Step N.` headers.
  2. Phase mapping (Research/Planning/Implementation) from `# Phase N` headers.
  3. Sub-agent / Hook / Slash references from Claude Code Configuration.
  4. Validates 8 structural axes; reports PASS/FAIL.
  5. Optionally emits step-registry.yaml (READ-ONLY METADATA).

Dispatch is OUT OF SCOPE — this cycle is parser + dry-run only.

SOT/RLM Compliance:
  - workflow.md / sub-agents / hook scripts: read-only.
  - step-registry.yaml: written ONCE per --emit-registry invocation, declared
    READ-ONLY METADATA (NOT runtime state, NOT a SOT).
  - .claude/context-snapshots/*: NEVER touched (parent SOT — left to existing hooks).
  - .claude/state.yaml: NEVER created/read (child SOT — owned by workflow Step 5,
    which has not yet been executed).
"""

import argparse
import json
import re
import sys
from pathlib import Path


# --- Path resolution ---

def default_project_root():
    """Project root from this script's location (.claude/hooks/scripts/)."""
    return Path(__file__).resolve().parent.parent.parent.parent


# --- Regex ---

STEP_HEADER_RE = re.compile(r"^### Step (\d+)\.\s*(.*?)$", re.MULTILINE)
PHASE_HEADER_RE = re.compile(r"^# Phase (\d+) — (\w+)", re.MULTILINE)
HUMAN_MARKER_RE = re.compile(r"\(human\)")
STAR_LINK_RE = re.compile(
    r"^\s*-\s*\*\*★ 제1 목적 연결\*\*\s*[:：]\s*(.*?)$", re.MULTILINE
)
AGENT_YAML_BLOCK_RE = re.compile(
    r"```yaml\s*#\s*\.claude/agents/([\w\-]+)\.md.*?```", re.DOTALL
)
PARENT_BORROWED_RE = re.compile(
    r"부모 차용 sub-agent.*?\n(.*?)(?:\n###|\n##|\Z)", re.DOTALL
)
PARENT_BORROWED_NAME_RE = re.compile(r"`@([\w\-]+)`")
VALIDATE_REF_RE = re.compile(r"validate_(\w+?)(?:\.py)?\b")
SOT_DECL_RE = re.compile(
    r'SOT\s*[:：]\s*"Single Source of Truth\s*—\s*`?\.claude/state\.yaml`?\s*단일"'
)

STAR_KEYWORDS = ["V-5", "V-6", "V-7", "V-8"]

EXPECTED_PHASE_RANGES = {
    1: ("Research", (1, 5)),
    2: ("Planning", (6, 10)),
    3: ("Implementation", (11, 18)),
}

# Parent-owned core validators referenced by workflow.md;
# absence = workflow.md drifted from parent reality.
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

# Parent-borrowed agents referenced by workflow.md as "부모 차용".
PARENT_BORROWED_AGENTS_EXPECTED = ["reviewer", "fact-checker", "translator"]


# --- Parsing ---

def parse_steps(text):
    """Extract Step metadata from `### Step N. Title` headers."""
    matches = list(STEP_HEADER_RE.finditer(text))
    steps = []
    for i, m in enumerate(matches):
        start = m.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        body = text[start:end]
        line_no = text[:start].count("\n") + 1
        step_id = int(m.group(1))
        title = m.group(2).strip()
        is_human = bool(HUMAN_MARKER_RE.search(title))
        star_match = STAR_LINK_RE.search(body)
        star_link = star_match.group(1).strip() if star_match else None
        sub_sections = re.findall(
            rf"^####\s+{step_id}\.(\S+)\s+", body, re.MULTILINE
        )
        steps.append({
            "step_id": step_id,
            "title": title,
            "line": line_no,
            "is_human": is_human,
            "star_link": star_link,
            "sub_section_count": len(sub_sections),
        })
    return steps


def parse_phases(text):
    """Extract `# Phase N — Name` boundaries."""
    phases = []
    for m in PHASE_HEADER_RE.finditer(text):
        line_no = text[:m.start()].count("\n") + 1
        phases.append({
            "phase_id": int(m.group(1)),
            "name": m.group(2),
            "line": line_no,
        })
    return phases


def assign_phases_to_steps(steps, phases):
    """Annotate each step with the phase whose line precedes it."""
    sorted_phases = sorted(phases, key=lambda p: p["line"])
    for step in steps:
        current = None
        for p in sorted_phases:
            if p["line"] <= step["line"]:
                current = p
            else:
                break
        step["phase_id"] = current["phase_id"] if current else None
        step["phase_name"] = current["name"] if current else None
    return steps


def parse_declared_agents(text):
    """Agents declared via yaml block in Claude Code Configuration section."""
    return AGENT_YAML_BLOCK_RE.findall(text)


def parse_borrowed_agents(text):
    """Agents listed under '부모 차용 sub-agent' (parent-borrowed)."""
    m = PARENT_BORROWED_RE.search(text)
    if not m:
        return []
    return PARENT_BORROWED_NAME_RE.findall(m.group(1))


def parse_validator_refs(text):
    """All validate_*.py references in workflow.md."""
    return sorted({f"validate_{stem}.py" for stem in VALIDATE_REF_RE.findall(text)})


# --- Validators (8 axes) ---

def check_step_ids_complete(steps):
    expected = set(range(1, 19))
    actual = {s["step_id"] for s in steps}
    missing = expected - actual
    extra = actual - expected
    if missing or extra or len(steps) != 18:
        msg = []
        if missing:
            msg.append(f"missing={sorted(missing)}")
        if extra:
            msg.append(f"unexpected={sorted(extra)}")
        if len(steps) != 18:
            msg.append(f"count={len(steps)} expected=18")
        return False, "; ".join(msg)
    return True, "Steps 1-18 all present"


def check_step_header_consistency(text, steps):
    raw = STEP_HEADER_RE.findall(text)
    if len(raw) != 18:
        return False, f"raw matches={len(raw)} expected=18"
    if any(not s["title"] for s in steps):
        bad = [s["step_id"] for s in steps if not s["title"]]
        return False, f"empty titles: {bad}"
    return True, "All 18 headers match `### Step N. Title`"


def check_phase_mapping(steps):
    failures = []
    for s in steps:
        expected_phase = None
        for pid, (_, (lo, hi)) in EXPECTED_PHASE_RANGES.items():
            if lo <= s["step_id"] <= hi:
                expected_phase = pid
                break
        if s["phase_id"] != expected_phase:
            failures.append(
                f"Step {s['step_id']}: actual phase {s['phase_id']} != expected {expected_phase}"
            )
    if failures:
        return False, "; ".join(failures[:3])
    return True, "Step→Phase mapping matches Research(1-5)/Planning(6-10)/Impl(11-18)"


def check_human_steps(steps):
    """Canonical (human) steps are 2 and 10. Drift is reported but does not FAIL."""
    human_ids = sorted([s["step_id"] for s in steps if s["is_human"]])
    canonical = [2, 10]
    if human_ids == canonical:
        return True, f"canonical (human) Steps: {human_ids}"
    extras = sorted(set(human_ids) - set(canonical))
    missing = sorted(set(canonical) - set(human_ids))
    detail = []
    if extras:
        detail.append(f"new (human) Steps: {extras}")
    if missing:
        detail.append(f"missing canonical (human) Steps: {missing}")
    return True, "; ".join(detail) if detail else f"(human) Steps: {human_ids}"


def check_subagent_refs(text, agents_dir):
    declared = parse_declared_agents(text)
    borrowed = parse_borrowed_agents(text)
    missing_borrowed = [
        name for name in borrowed if not (agents_dir / f"{name}.md").exists()
    ]
    missing_expected = [
        name for name in PARENT_BORROWED_AGENTS_EXPECTED
        if not (agents_dir / f"{name}.md").exists()
    ]
    info = (
        f"declared_in_workflow={len(declared)}; "
        f"parent_borrowed_in_workflow={borrowed}; "
        f"parent_borrowed_files_present="
        f"{[a for a in PARENT_BORROWED_AGENTS_EXPECTED if (agents_dir / f'{a}.md').exists()]}"
    )
    if missing_borrowed or missing_expected:
        return False, f"{info}; MISSING: {sorted(set(missing_borrowed + missing_expected))}"
    return True, info


def check_hook_refs(text, hooks_dir):
    refs = parse_validator_refs(text)
    parent_present = sorted([r for r in refs if (hooks_dir / r).exists()])
    child_pending = sorted([r for r in refs if not (hooks_dir / r).exists()])
    missing_core = [
        v for v in PARENT_CORE_VALIDATORS if not (hooks_dir / v).exists()
    ]
    info = (
        f"validator_refs_in_workflow={len(refs)}; "
        f"parent_present={len(parent_present)}; "
        f"child_pending_or_unmatched={len(child_pending)}"
    )
    if missing_core:
        return False, f"{info}; MISSING parent core: {missing_core}"
    return True, info


def check_star_keywords(text):
    missing = [kw for kw in STAR_KEYWORDS if kw not in text]
    if missing:
        return False, f"missing star keywords: {missing}"
    return True, "★ keywords V-5/V-6/V-7/V-8 all present"


def check_sot_declaration(text):
    if SOT_DECL_RE.search(text):
        return True, "SOT declaration `.claude/state.yaml` 단일 intact"
    return False, "SOT declaration NOT found"


# --- Registry emission ---

REGISTRY_HEADER = (
    "# step-registry.yaml — READ-ONLY METADATA\n"
    "#\n"
    "# This file is generated by .claude/hooks/scripts/workflow_parser.py.\n"
    "# It is a STATIC METADATA snapshot of prompt/workflow.md Step structure.\n"
    "#\n"
    "# THIS IS NOT runtime state. THIS IS NOT the SOT.\n"
    "#   - Parent runtime state lives in .claude/context-snapshots/latest.md.\n"
    "#   - Child workflow runtime state will live in .claude/state.yaml — created\n"
    "#     by workflow.md Step 5 when the engine actually executes (NOT yet built).\n"
    "#\n"
    "# Regenerate by running: /resume  (which invokes workflow_parser.py).\n"
    "# Do not edit by hand — edits will be overwritten.\n"
)


def _yaml_quote(s):
    """Minimal YAML-safe double-quote (escape backslash and quote)."""
    return s.replace("\\", "\\\\").replace('"', '\\"')


def emit_registry(steps, phases, out_path):
    lines = [REGISTRY_HEADER]
    lines.append("workflow_source: prompt/workflow.md")
    lines.append(f"total_steps: {len(steps)}")
    lines.append("phases:")
    for p in phases:
        lines.append(f"  - phase_id: {p['phase_id']}")
        lines.append(f'    name: "{_yaml_quote(p["name"])}"')
        lines.append(f"    line: {p['line']}")
    lines.append("steps:")
    for s in steps:
        lines.append(f"  - step_id: {s['step_id']}")
        lines.append(f'    title: "{_yaml_quote(s["title"])}"')
        lines.append(f"    line: {s['line']}")
        lines.append(f"    phase_id: {s['phase_id']}")
        lines.append(f'    phase_name: "{_yaml_quote(s["phase_name"] or "")}"')
        lines.append(f"    is_human: {str(s['is_human']).lower()}")
        lines.append(f"    sub_section_count: {s['sub_section_count']}")
        if s.get("star_link"):
            sl = s["star_link"]
            if len(sl) > 200:
                sl = sl[:197] + "..."
            lines.append(f'    star_link: "{_yaml_quote(sl)}"')
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


# --- Korean table formatter ---

_KOREAN_AXIS_NAMES = {
    "axis_1_step_ids_complete": "Step ID 완전성",
    "axis_2_step_headers_consistent": "Step 헤더 일관성",
    "axis_3_phase_mapping_correct": "Phase 매핑",
    "axis_4_human_steps_canonical": "(human) Step 정규성",
    "axis_5_subagent_refs_valid": "Sub-agent 참조 유효성",
    "axis_6_hook_validators_exist": "Validator 참조 실재",
    "axis_7_star_keywords_intact": "★ 키워드 무결성",
    "axis_8_sot_declaration_intact": "SOT 선언 무결성",
}


def _display_width(s):
    """Approximate cell width: East Asian Wide/Fullwidth = 2, others = 1."""
    import unicodedata
    return sum(
        2 if unicodedata.east_asian_width(c) in ("W", "F") else 1
        for c in str(s)
    )


def _pad(s, width):
    s = str(s)
    return s + " " * max(0, width - _display_width(s))


def _format_korean_table(report, emit_registry):
    """Render report as a Korean-labeled aligned table."""
    lines = []
    lines.append(f"워크플로우: {report['workflow_path']}")
    lines.append(
        f"파싱된 Step: {report['total_steps']} | Phase: {report['total_phases']} | "
        f"Dispatch: 차단됨 (dry-run)"
    )
    lines.append("")

    # Build rows
    headers = ["검증 축", "결과", "세부 내용"]
    rows = []
    for axis_id, axis_data in report["axes"].items():
        ko_name = _KOREAN_AXIS_NAMES.get(axis_id, axis_id)
        mark = "✅ PASS" if axis_data["pass"] else "❌ FAIL"
        detail = axis_data["detail"]
        # Truncate very long details
        if _display_width(detail) > 80:
            # Truncate by display width
            truncated = ""
            for c in detail:
                if _display_width(truncated + c + "...") > 80:
                    truncated += "..."
                    break
                truncated += c
            detail = truncated
        rows.append([ko_name, mark, detail])

    # Compute column widths
    widths = [_display_width(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], _display_width(cell))

    # Render
    border = "+" + "+".join("-" * (w + 2) for w in widths) + "+"
    header_line = "| " + " | ".join(_pad(h, w) for h, w in zip(headers, widths)) + " |"
    lines.append(border)
    lines.append(header_line)
    lines.append(border)
    for row in rows:
        lines.append(
            "| " + " | ".join(_pad(c, w) for c, w in zip(row, widths)) + " |"
        )
    lines.append(border)
    lines.append("")

    overall = "✅ 전체 PASS" if report["all_pass"] else "❌ 전체 FAIL"
    lines.append(f"종합: {overall}")
    if emit_registry and report.get("registry_emitted"):
        lines.append(f"Registry 기록됨: {report['registry_emitted']}")
    return "\n".join(lines)


# --- Main ---

def run_dry_run(workflow_path, agents_dir, hooks_dir):
    text = workflow_path.read_text(encoding="utf-8")
    steps = parse_steps(text)
    phases = parse_phases(text)
    steps = assign_phases_to_steps(steps, phases)
    axes = [
        ("axis_1_step_ids_complete", check_step_ids_complete(steps)),
        ("axis_2_step_headers_consistent", check_step_header_consistency(text, steps)),
        ("axis_3_phase_mapping_correct", check_phase_mapping(steps)),
        ("axis_4_human_steps_canonical", check_human_steps(steps)),
        ("axis_5_subagent_refs_valid", check_subagent_refs(text, agents_dir)),
        ("axis_6_hook_validators_exist", check_hook_refs(text, hooks_dir)),
        ("axis_7_star_keywords_intact", check_star_keywords(text)),
        ("axis_8_sot_declaration_intact", check_sot_declaration(text)),
    ]
    return text, steps, phases, axes


def main():
    p = argparse.ArgumentParser(
        description="Parse and dry-run validate prompt/workflow.md (READ-ONLY)."
    )
    p.add_argument(
        "--project-root", default=str(default_project_root()),
        help="Project root (defaults to script-relative)",
    )
    p.add_argument(
        "--workflow-path", default=None,
        help="Path to workflow.md (default: <project>/prompt/workflow.md)",
    )
    p.add_argument(
        "--registry-out", default=None,
        help="Path to write step-registry.yaml (default: <project>/step-registry.yaml)",
    )
    p.add_argument(
        "--emit-registry", action="store_true",
        help="Write step-registry.yaml (default: dry-run only, no write)",
    )
    p.add_argument(
        "--json", action="store_true",
        help="Emit JSON report (alias for --format=json; backward compat)",
    )
    p.add_argument(
        "--format", choices=["text", "table", "json"], default="text",
        help="Output format: text (default, line-by-line), table (Korean aligned table), json (machine-readable)",
    )
    args = p.parse_args()
    # Backward compat: --json takes precedence over --format
    if args.json:
        args.format = "json"

    project_root = Path(args.project_root).resolve()
    workflow_path = (
        Path(args.workflow_path).resolve()
        if args.workflow_path
        else project_root / "prompt" / "workflow.md"
    )
    registry_out = (
        Path(args.registry_out).resolve()
        if args.registry_out
        else project_root / "step-registry.yaml"
    )
    agents_dir = project_root / ".claude" / "agents"
    hooks_dir = project_root / ".claude" / "hooks" / "scripts"

    if not workflow_path.exists():
        print(f"ERROR: workflow not found at {workflow_path}", file=sys.stderr)
        return 1

    text, steps, phases, axes = run_dry_run(workflow_path, agents_dir, hooks_dir)
    all_pass = all(ok for _, (ok, _) in axes)

    report = {
        "workflow_path": str(workflow_path),
        "total_steps": len(steps),
        "total_phases": len(phases),
        "axes": {name: {"pass": ok, "detail": detail} for name, (ok, detail) in axes},
        "all_pass": all_pass,
        "dispatch_blocked": True,
    }

    if args.emit_registry:
        emit_registry(steps, phases, registry_out)
        report["registry_emitted"] = str(registry_out)

    if args.format == "json":
        print(json.dumps(report, indent=2, ensure_ascii=False))
    elif args.format == "table":
        print(_format_korean_table(report, args.emit_registry))
    else:
        print(f"Workflow: {workflow_path}")
        print(f"Steps parsed: {len(steps)} | Phases: {len(phases)}")
        print("Dispatch: BLOCKED (dry-run only)")
        print()
        print("Validation axes:")
        for name, (ok, detail) in axes:
            mark = "PASS" if ok else "FAIL"
            print(f"  [{mark}] {name}: {detail}")
        print()
        print(f"Overall: {'PASS' if all_pass else 'FAIL'}")
        if args.emit_registry:
            print(f"Registry written: {report['registry_emitted']}")

    return 0 if all_pass else 2


if __name__ == "__main__":
    sys.exit(main())
