#!/usr/bin/env python3
"""
Gate Check — gate_check.py

Mechanical PASS/FAIL gate enforcement for sub-agent dispatch.

Composes existing validators (validate_verification_log, validate_review_output)
into a single CLI that exits non-zero when a downstream Task must NOT proceed.

Replaces LLM trust ("Orchestrator says PASS, so I proceed") with deterministic
filesystem + regex check ("the gate log on disk says PASS, otherwise abort").

Usage:
    python3 .claude/hooks/scripts/gate_check.py --step 3 --gate verify
    python3 .claude/hooks/scripts/gate_check.py --step 3 --gate review

Output: JSON to stdout
    {"gate": "verify"|"review", "step": N,
     "verdict": "PASS"|"FAIL"|"BOOTSTRAP"|null,
     "valid": bool, "warnings": [...]}

Exit codes:
    0 — gate PASS (or BOOTSTRAP for verify at step <= 0); downstream Task may proceed
    2 — gate FAIL or log missing/malformed; downstream Task MUST abort
        (also used by argparse for missing/invalid CLI arguments)
    1 — fatal exception during execution (outside argparse)

Bootstrap: `--gate verify --step 0` (or any step <= 0) auto-PASSes. Rationale:
    AGENTS.md §2.3.2 §0 prescribes `--step {N-1} --gate verify` before sub-agent
    dispatch at workflow step N. At N=1, N-1=0 has no antecedent verify log;
    blocking would permanently prevent workflow start. Review gate has no
    bootstrap (review of step 0 is malformed; existing R1 FAIL is correct).

P1 Compliance: Pure composition of deterministic validators. No semantic inference.
SOT Compliance: Read-only — no file writes.
"""

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _context_lib import (
    validate_review_output,
    validate_verification_log,
)


def check_verify(project_dir, step):
    """Verification Gate: V1a-V1c structural + logical consistency.

    is_valid=True from validate_verification_log already encodes:
      - log file exists and non-trivial (V1a)
      - per-criterion PASS/FAIL present (V1b)
      - any FAIL criterion → overall FAIL (V1c)
    Therefore is_valid=True == gate PASS.
    """
    is_valid, warnings = validate_verification_log(project_dir, step)
    return {
        "gate": "verify",
        "step": step,
        "verdict": "PASS" if is_valid else "FAIL",
        "valid": is_valid,
        "warnings": list(warnings),
    }


def check_review(project_dir, step):
    """Adversarial Review Gate: R1-R5 + explicit verdict line.

    Both must hold for gate PASS:
      - is_valid (R1-R5 structural)
      - verdict == "PASS" (explicit "## Verdict: PASS" line)
    """
    is_valid, verdict, issues_count, warnings = validate_review_output(
        project_dir, step
    )
    gate_pass = bool(is_valid and verdict == "PASS")
    return {
        "gate": "review",
        "step": step,
        "verdict": verdict,
        "valid": gate_pass,
        "issues_count": issues_count,
        "warnings": list(warnings),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Mechanical gate check for sub-agent dispatch"
    )
    parser.add_argument(
        "--step", type=int, required=True,
        help="Workflow step number whose gate to check"
    )
    parser.add_argument(
        "--gate", choices=("verify", "review"), required=True,
        help="Which gate to check: verify (Verification) or review (Adversarial Review)"
    )
    parser.add_argument(
        "--project-dir", type=str,
        default=os.environ.get("CLAUDE_PROJECT_DIR", "."),
        help="Project root directory (default: $CLAUDE_PROJECT_DIR or current dir)"
    )
    args = parser.parse_args()

    project_dir = os.path.abspath(args.project_dir)

    # Bootstrap: at workflow start (N=1), prior verify gate (step 0) has no
    # antecedent log — auto-PASS to avoid permanent workflow start blockage.
    # Review gate intentionally excluded: review of step 0 is malformed and
    # the existing R1 (file-existence) FAIL is the correct strict response.
    if args.gate == "verify" and args.step <= 0:
        result = {
            "gate": "verify",
            "step": args.step,
            "verdict": "BOOTSTRAP",
            "valid": True,
            "warnings": [
                "Bootstrap: no prior step exists (workflow start, N=1 → N-1=0)"
            ],
        }
        print(json.dumps(result, indent=2, ensure_ascii=False))
        sys.exit(0)

    if args.gate == "verify":
        result = check_verify(project_dir, args.step)
    else:
        result = check_review(project_dir, args.step)

    print(json.dumps(result, indent=2, ensure_ascii=False))
    sys.exit(0 if result["valid"] else 2)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:
        print(json.dumps({
            "valid": False,
            "error": str(e),
        }, indent=2, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)
