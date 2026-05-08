#!/usr/bin/env python3
"""
workflow_dispatch.py — Dispatcher for prompt/workflow.md Steps (stub + real-signal).

Invoked via /dispatch-step <N>. Performs:
  1. Verifies step-registry.yaml is fresh (no workflow.md drift).
  2. Verifies Step N exists in registry (1..18).
  3. Appends 'dispatch_started' event to dispatch_log.jsonl.
  4. Performs work per mode:
       mode=stub: noop (events only).
       mode=real: returns a SIGNAL only — does NOT invoke sub-agents itself.
                  Per ADR-055 + real-dispatch-design.md §1 선결 1 (a).
  5. Appends 'dispatch_completed' event with outcome.
  6. Reports outcome (with signal field in real mode).

Real-mode model (PR-3, ADR-055):
  - dispatcher = "signal board", NOT the real actor.
  - The SIGNAL says what kind of work the orchestrator (= the Claude Code
    main session) must do externally: orchestrator-direct / sub-agent /
    sub-agent-team / human-assertion / child-cycle.
  - Sub-agent invocation, user assertion (AskUserQuestion), and direct work
    happen OUTSIDE this dispatcher, by the orchestrator, gated on the signal.
  - This separation ensures a Python script never tries to call Claude Code's
    Task tool directly (which is impossible) and never spawns a recursive
    `claude code` CLI (anchor 5 violation risk).

Real-mode access gates (still required, but no longer hard-error):
  - AGW_DISPATCH_REAL=1 environment variable
  - --allow-real flag

dispatch_log.jsonl Compliance:
  - append-only event log (NOT a SOT — ADR-054 정합)
  - first line is a meta-comment explicitly disclaiming SOT status
  - lives in .claude/context-snapshots/ alongside work_log.jsonl (RLM dir)
  - fcntl.flock guards concurrent appends

SOT/RLM Compliance:
  - workflow.md / step-registry.yaml: read-only
  - .claude/state.yaml: NEVER created/read by THIS script (Step 5 = orchestrator
    direct work outside the dispatcher; child SOT semantics per ADR-054)
  - .claude/context-snapshots/latest.md: NEVER touched (parent SOT)
"""

import argparse
import fcntl
import json
import os
import re
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path


# --- Paths ---

def default_project_root():
    return Path(__file__).resolve().parent.parent.parent.parent


DISPATCH_LOG_NAME = "dispatch_log.jsonl"
DISPATCH_LOG_META_HEADER = (
    "# dispatch event log — append-only, NOT a SOT (ADR-054 정합). "
    "Parent runtime SOT lives in .claude/context-snapshots/latest.md.\n"
)

# PR-2 — 사용자 안내 채널 (a)+(b) per real-dispatch-design.md §2 잔여 1.
# Notices live under <project>/outputs/notices/ as one .md per event.
NOTICES_DIR_NAME = "notices"


# --- Step → Agent mapping (PR-3, ADR-055) ---
#
# Map each Step ID to (agent_label, dispatch_action). The agent_label is a
# string, not a guaranteed-existing sub-agent file — the orchestrator resolves
# it. The dispatch_action drives orchestrator routing on a real-mode signal.
#
# Source of truth for the mapping = workflow.md body (per workflow-coverage-
# audit.md). Update this dict when workflow.md changes (also covered by
# /maintenance drift detection on registry refresh).
#
# dispatch_action vocabulary:
#   "orchestrator-direct" — Claude session does the work itself (e.g. SOT
#                           writes, in-session reading, file generation).
#   "sub-agent"           — Claude invokes one sub-agent via Task tool.
#   "sub-agent-team"      — Claude invokes multiple sub-agents (Step 9
#                           R-Adversarial-5; reviewer + fact-checker).
#   "human-assertion"     — Claude requests user input via AskUserQuestion.
#   "child-cycle"         — Belongs to the child system at BUILD_HOME; the
#                           parent dispatcher records the boundary but does
#                           not act. Step 12+ live in ~/QAConsulting/.

STEP_AGENT_MAP = {
    1:  ("orchestrator",                          "orchestrator-direct"),
    2:  ("orchestrator",                          "human-assertion"),
    3:  ("corpus-loader",                         "sub-agent"),
    4:  ("health-check",                          "sub-agent"),
    5:  ("orchestrator",                          "orchestrator-direct"),
    6:  ("orchestrator",                          "orchestrator-direct"),
    7:  ("orchestrator",                          "orchestrator-direct"),
    8:  ("orchestrator",                          "orchestrator-direct"),
    9:  ("orchestrator+reviewer+fact-checker",    "sub-agent-team"),
    10: ("orchestrator",                          "human-assertion"),
    11: ("orchestrator",                          "orchestrator-direct"),
    12: ("orchestrator",                          "child-cycle"),
    13: ("orchestrator",                          "child-cycle"),
    14: ("orchestrator",                          "child-cycle"),
    15: ("orchestrator",                          "child-cycle"),
    16: ("orchestrator",                          "child-cycle"),
    17: ("orchestrator",                          "child-cycle"),
    18: ("orchestrator",                          "child-cycle"),
}


def real_mode_signal(step_id, step_info):
    """Return the dispatcher's signal for Step N in real mode.

    The signal is structured data the orchestrator reads to decide what kind
    of external work to do (Task tool invocation, AskUserQuestion, etc.).
    The dispatcher itself does NONE of that work.
    """
    agent, action = STEP_AGENT_MAP.get(step_id, (None, None))
    return {
        "dispatch_action": action,
        "agent_name": agent,
        "step_id": step_id,
        "title": step_info.get("title", ""),
        "is_human": step_info.get("is_human", False),
        "phase": step_info.get("phase_name", ""),
    }


# --- Autopilot signal classification (PR-2 — γ logical pinning) ---

def _classify_autopilot_state(step_info):
    """Classify the autopilot signal for a given step_info dict.

    Per workflow.md autopilot matrix (line 1591~1605) — coarse classification:
      - is_human=True   → "user-action-required" (Step 2, 10 etc.)
      - is_human=False  → "auto-proceed" (Step 1, 3, 4, 5, ...)

    Finer-grained sub-step state (e.g. Step 2 estimation cells = enabled,
    ★ red cells = disabled) is deferred to the orchestrator at real-mode
    activation. Stub mode records the coarse signal only.

    Returns None when step_info is unavailable (e.g. drift abort).
    """
    if step_info is None:
        return None
    return "user-action-required" if step_info.get("is_human") else "auto-proceed"


# --- User notice channel (PR-2) ---

def write_notice(project_root, event, body, ts=None):
    """Write a non-technical user notice to outputs/notices/<ts>-<event>.md.

    Per real-dispatch-design.md §2 잔여 1 (a)+(b) — file half of the dual
    notice channel. Screen output is the orchestrator's responsibility
    (printed by the caller); this function only persists to disk.

    Returns the Path of the written notice. Filenames are sanitized
    timestamps + event-slug, ascii-only, ≤48 chars per slug.
    """
    project_root = Path(project_root).resolve()
    notices_dir = project_root / "outputs" / NOTICES_DIR_NAME
    notices_dir.mkdir(parents=True, exist_ok=True)
    if ts is None:
        # Filename-safe timestamp: 20260506T134134Z
        ts = (
            datetime.now(timezone.utc)
            .strftime("%Y%m%dT%H%M%SZ")
        )
    safe_event = re.sub(r"[^A-Za-z0-9_-]+", "-", str(event)).strip("-")[:48] or "event"
    notice_path = notices_dir / f"{ts}-{safe_event}.md"
    notice_path.write_text(body, encoding="utf-8")
    return notice_path


# --- Registry parsing (minimal — does not import workflow_parser to keep
#     dispatcher self-contained and resilient to parser refactoring) ---

STEP_ID_RE = re.compile(r"^\s*-\s*step_id:\s*(\d+)\s*$", re.MULTILINE)
STEP_TITLE_RE = re.compile(r'^\s*title:\s*"(.+?)"\s*$', re.MULTILINE)
STEP_PHASE_NAME_RE = re.compile(r'^\s*phase_name:\s*"(.+?)"\s*$', re.MULTILINE)
STEP_IS_HUMAN_RE = re.compile(r"^\s*is_human:\s*(true|false)\s*$", re.MULTILINE)


def parse_registry_step(registry_path, step_id):
    """Locate Step N in step-registry.yaml. Return dict or None."""
    if not registry_path.exists():
        return None
    text = registry_path.read_text(encoding="utf-8")
    # Find each step block
    matches = list(STEP_ID_RE.finditer(text))
    for i, m in enumerate(matches):
        sid = int(m.group(1))
        if sid != step_id:
            continue
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        block = text[start:end]
        title_m = STEP_TITLE_RE.search(block)
        phase_m = STEP_PHASE_NAME_RE.search(block)
        human_m = STEP_IS_HUMAN_RE.search(block)
        return {
            "step_id": sid,
            "title": title_m.group(1) if title_m else "",
            "phase_name": phase_m.group(1) if phase_m else "",
            "is_human": (human_m.group(1) == "true") if human_m else False,
        }
    return None


# --- Drift check (mirror of setup_maintenance._check_workflow_registry_drift,
#     simplified for dispatcher's blocking decision) ---

def check_drift(workflow_path, registry_path):
    """Return (ok, reason). ok=False blocks dispatch."""
    if not workflow_path.exists():
        return False, f"workflow.md not found at {workflow_path}"
    if not registry_path.exists():
        return False, (
            f"step-registry.yaml not found at {registry_path} — "
            f"run /resume to generate"
        )
    wf_mtime = workflow_path.stat().st_mtime
    rg_mtime = registry_path.stat().st_mtime
    if wf_mtime > rg_mtime:
        drift_seconds = int(wf_mtime - rg_mtime)
        return False, (
            f"step-registry.yaml is stale (workflow.md is {drift_seconds}s newer) — "
            f"run /resume to regenerate"
        )
    return True, "registry is fresh"


# --- Append-only event log ---

def ensure_log_with_header(log_path):
    """Create log file with meta header if missing."""
    log_path.parent.mkdir(parents=True, exist_ok=True)
    if not log_path.exists():
        # Write header in a way that doesn't break JSONL parsers downstream:
        # the first line begins with '#' which JSONL consumers can skip.
        with log_path.open("w", encoding="utf-8") as f:
            f.write(DISPATCH_LOG_META_HEADER)


def append_event(log_path, record):
    """Append a single event record to log_path under fcntl lock.

    record is a dict; serialized as one JSON line.
    """
    ensure_log_with_header(log_path)
    line = json.dumps(record, ensure_ascii=False) + "\n"
    # Open append, take exclusive lock, write, release lock, close.
    with log_path.open("a", encoding="utf-8") as f:
        try:
            fcntl.flock(f.fileno(), fcntl.LOCK_EX)
            f.write(line)
            f.flush()
            os.fsync(f.fileno())
        finally:
            fcntl.flock(f.fileno(), fcntl.LOCK_UN)


def now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# --- Dispatch core ---

def dispatch_step(step_id, mode, project_root, session_id=None,
                  workflow_path=None, registry_path=None,
                  log_path=None, allow_real=False):
    """Dispatch a single Step. Returns report dict.

    mode='stub' → noop work, only events recorded.
    mode='real' → NotImplementedError unless allow_real=True (which is itself
                  gated by AGW_DISPATCH_REAL=1 environment variable).
    """
    project_root = Path(project_root).resolve()
    workflow_path = Path(workflow_path) if workflow_path else (
        project_root / "prompt" / "workflow.md"
    )
    registry_path = Path(registry_path) if registry_path else (
        project_root / "step-registry.yaml"
    )
    log_path = Path(log_path) if log_path else (
        project_root / ".claude" / "context-snapshots" / DISPATCH_LOG_NAME
    )

    session_id = session_id or os.environ.get(
        "AGW_DISPATCH_SESSION_ID", uuid.uuid4().hex[:12]
    )

    # Outputs directory auto-creation (PR-1 selection 1 — workflow.md Step 1~11
    # all write to <project_root>/outputs/step-NN-*.md per workflow-coverage-audit
    # §3. Idempotent mkdir; never fails on existing dir.)
    (project_root / "outputs").mkdir(parents=True, exist_ok=True)

    # Drift gate
    drift_ok, drift_reason = check_drift(workflow_path, registry_path)
    if not drift_ok:
        return {
            "outcome": "abort",
            "reason": drift_reason,
            "step_id": step_id,
            "mode": mode,
            "session_id": session_id,
            "autopilot_state": None,  # PR-2 — step_info unavailable
        }

    # Step existence gate
    step_info = parse_registry_step(registry_path, step_id)
    if step_info is None:
        return {
            "outcome": "abort",
            "reason": f"Step {step_id} not found in registry",
            "step_id": step_id,
            "mode": mode,
            "session_id": session_id,
            "autopilot_state": None,  # PR-2 — step_info unavailable
        }

    # Mode gate (PR-3, ADR-055): real-mode now returns a SIGNAL.
    # The dispatcher does not perform real work — that is the orchestrator's job.
    if mode == "real":
        if not allow_real:
            return {
                "outcome": "abort",
                "reason": (
                    "real-mode dispatch requires AGW_DISPATCH_REAL=1 + --allow-real. "
                    "Without those gates, dispatch is blocked."
                ),
                "step_id": step_id,
                "mode": mode,
                "session_id": session_id,
                "autopilot_state": _classify_autopilot_state(step_info),
            }
        # Real-mode SIGNAL path. Append events; return signal. Sub-agent
        # invocation is the orchestrator's responsibility (out of process).
        signal = real_mode_signal(step_id, step_info)
        started_record = {
            "ts": now_iso(),
            "session_id": session_id,
            "step_id": step_id,
            "phase": step_info["phase_name"],
            "title": step_info["title"],
            "is_human": step_info["is_human"],
            "event": "dispatch_started",
            "mode": "real",
            "agent": signal["agent_name"],
            "dispatch_action": signal["dispatch_action"],
        }
        append_event(log_path, started_record)
        time.sleep(0.001)
        completed_record = {
            "ts": now_iso(),
            "session_id": session_id,
            "step_id": step_id,
            "phase": step_info["phase_name"],
            "event": "dispatch_completed",
            "mode": "real",
            "outcome": "signal-returned",
        }
        append_event(log_path, completed_record)
        return {
            "outcome": "ok",
            "step_id": step_id,
            "phase": step_info["phase_name"],
            "title": step_info["title"],
            "is_human": step_info["is_human"],
            "mode": "real",
            "session_id": session_id,
            "log_path": str(log_path),
            "events_appended": 2,
            "autopilot_state": _classify_autopilot_state(step_info),
            "signal": signal,
        }

    if mode != "stub":
        return {
            "outcome": "abort",
            "reason": f"unknown mode: {mode!r}",
            "step_id": step_id,
            "mode": mode,
            "session_id": session_id,
            "autopilot_state": _classify_autopilot_state(step_info),
        }

    # --- Stub dispatch: events only, no actual work ---

    started_record = {
        "ts": now_iso(),
        "session_id": session_id,
        "step_id": step_id,
        "phase": step_info["phase_name"],
        "title": step_info["title"],
        "is_human": step_info["is_human"],
        "event": "dispatch_started",
        "mode": "stub",
        "agent": None,
    }
    append_event(log_path, started_record)

    # Stub "work" — explicitly a noop with a sub-second sleep to ensure
    # that stub timing is non-zero (helps distinguish back-to-back events
    # in low-resolution timestamps). 1ms is sufficient.
    time.sleep(0.001)

    completed_record = {
        "ts": now_iso(),
        "session_id": session_id,
        "step_id": step_id,
        "phase": step_info["phase_name"],
        "event": "dispatch_completed",
        "mode": "stub",
        "outcome": "stub-noop",
    }
    append_event(log_path, completed_record)

    return {
        "outcome": "ok",
        "step_id": step_id,
        "phase": step_info["phase_name"],
        "title": step_info["title"],
        "is_human": step_info["is_human"],
        "mode": "stub",
        "session_id": session_id,
        "log_path": str(log_path),
        "events_appended": 2,
        "autopilot_state": _classify_autopilot_state(step_info),  # PR-2
    }


# --- Sequential dispatch (D-stub) ---

def dispatch_all_steps(project_root, mode="stub", session_id=None,
                       workflow_path=None, registry_path=None,
                       log_path=None, allow_real=False,
                       start_step=1, end_step=18,
                       retry_on_abort=False, max_aborts=3):
    """Dispatch Steps [start_step..end_step] sequentially. Stops on abort.

    All Steps share a single session_id so the resulting log records can be
    grouped as a single dispatch run.

    Default behavior (retry_on_abort=False): the first abort interrupts the
    loop — subsequent Steps are NOT dispatched. This preserves PR-2/Cycle-(D)
    semantics for stub regressions.

    PR-3 opt-in: retry_on_abort=True activates two policies (real-dispatch-
    design.md §2 잔여 2/3):
      - one automatic retry per Step on abort (transient-recovery hint).
      - cumulative abort budget: when total aborts ≥ max_aborts, the cycle
        terminates with a 'cycle-budget-exhausted' notice.

    Returns aggregate report dict (same shape; with extra fields when
    retry_on_abort=True).
    """
    project_root = Path(project_root).resolve()
    session_id = session_id or os.environ.get(
        "AGW_DISPATCH_SESSION_ID", uuid.uuid4().hex[:12]
    )
    outcomes = []
    first_abort = None
    cumulative_aborts = 0
    budget_exhausted_at = None
    retries_per_step = {}  # PR-3 — track retry count per step (max 1 each)
    step = start_step
    while step <= end_step:
        report = dispatch_step(
            step_id=step,
            mode=mode,
            project_root=project_root,
            session_id=session_id,
            workflow_path=workflow_path,
            registry_path=registry_path,
            log_path=log_path,
            allow_real=allow_real,
        )
        outcomes.append(report)

        if report.get("outcome") == "ok":
            step += 1
            continue

        # --- Abort branch ---
        cumulative_aborts += 1
        if first_abort is None:
            first_abort = step

        # PR-2 — 사용자 안내 채널 (b) file. Always write per abort.
        try:
            body = (
                f"# 사이클 abort — Step {step}\n\n"
                f"**원인**: {report.get('reason', 'unknown')}\n\n"
                f"**autopilot 신호**: {report.get('autopilot_state', 'unknown')}\n\n"
                f"**다음 행동**: 원인을 해결한 뒤 `/dispatch-step {step}` 또는 "
                f"`/dispatch-all --start={step}`로 재진입하세요.\n\n"
                f"**session_id**: {session_id}\n"
            )
            notice_path = write_notice(
                project_root, f"cycle-abort-step-{step}", body
            )
            report["notice_path"] = str(notice_path)
        except Exception as e:  # pragma: no cover — defensive
            report["notice_error"] = repr(e)

        if not retry_on_abort:
            # Legacy semantics (PR-2 / Cycle-D): stop on first abort.
            break

        # --- PR-3 retry/budget mode (real-dispatch-design.md §2 잔여 2/3) ---
        # Cumulative budget check first (so retries don't push us past budget).
        if cumulative_aborts >= max_aborts:
            budget_exhausted_at = step
            try:
                body = (
                    f"# 사이클 budget exhausted — Step {step}\n\n"
                    f"**누적 abort 카운트**: {cumulative_aborts} / "
                    f"임계 {max_aborts}\n\n"
                    f"**다음 행동**: 원인 분석 후 `/dispatch-all "
                    f"--start={step} --retry-on-abort` 등으로 재진입하거나, "
                    f"별 사이클로 분할하세요.\n\n"
                    f"**session_id**: {session_id}\n"
                )
                budget_notice = write_notice(
                    project_root,
                    f"cycle-budget-exhausted-step-{step}",
                    body,
                )
                report["budget_notice_path"] = str(budget_notice)
            except Exception:  # pragma: no cover
                pass
            break

        # Per-step retry (max 1 each). After 1 retry → advance regardless.
        prev = retries_per_step.get(step, 0)
        if prev >= 1:
            retries_per_step[step] = 0  # reset for symmetry
            step += 1
            continue
        retries_per_step[step] = prev + 1
        # do not increment `step` — loop will retry it once.

    dispatched = sum(1 for o in outcomes if o.get("outcome") == "ok")
    aborted = sum(1 for o in outcomes if o.get("outcome") == "abort")
    result = {
        "total_dispatched": dispatched,
        "total_aborted": aborted,
        "first_abort_step": first_abort,
        "session_id": session_id,
        "start_step": start_step,
        "end_step": end_step,
        "outcomes": outcomes,
    }
    if retry_on_abort:
        result["retry_on_abort"] = True
        result["max_aborts"] = max_aborts
        result["budget_exhausted_at"] = budget_exhausted_at
    return result


# --- Restart-safety helper: identify last incomplete Step ---

def last_incomplete_step(log_path):
    """Scan log to find the most recent step_id that started but didn't complete.

    Returns step_id (int) or None.
    """
    if not log_path.exists():
        return None
    started_steps = {}  # step_id -> (session_id, count)
    completed_steps = {}  # step_id -> count
    with log_path.open("r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            sid = rec.get("step_id")
            ev = rec.get("event")
            if not isinstance(sid, int):
                continue
            if ev == "dispatch_started":
                started_steps[sid] = started_steps.get(sid, 0) + 1
            elif ev == "dispatch_completed":
                completed_steps[sid] = completed_steps.get(sid, 0) + 1
    incomplete = [
        sid for sid, count in started_steps.items()
        if completed_steps.get(sid, 0) < count
    ]
    if not incomplete:
        return None
    return max(incomplete)


# --- Main ---

def main():
    p = argparse.ArgumentParser(
        description="Dispatch a workflow.md Step (stub-mode by default)."
    )
    p.add_argument("--step", type=int, required=False,
                   help="Step ID 1..18. Required unless --show-incomplete or --all.")
    p.add_argument("--all", action="store_true",
                   help="Dispatch Steps [--start..--end] sequentially in stub mode (D-stub).")
    p.add_argument("--start", type=int, default=1,
                   help="First Step in --all range (default: 1)")
    p.add_argument("--end", type=int, default=18,
                   help="Last Step in --all range, inclusive (default: 18)")
    p.add_argument("--mode", choices=["stub", "real"], default="stub",
                   help="Dispatch mode (default: stub — events only)")
    p.add_argument(
        "--project-root", default=str(default_project_root()),
        help="Project root (defaults to script-relative)",
    )
    p.add_argument("--workflow-path", default=None,
                   help="Path to workflow.md (default: <project>/prompt/workflow.md)")
    p.add_argument("--registry-path", default=None,
                   help="Path to step-registry.yaml (default: <project>/step-registry.yaml)")
    p.add_argument("--log-path", default=None,
                   help="Path to dispatch_log.jsonl "
                        "(default: <project>/.claude/context-snapshots/dispatch_log.jsonl)")
    p.add_argument("--session-id", default=None,
                   help="Override session_id (default: random 12-char hex)")
    p.add_argument("--allow-real", action="store_true",
                   help="Combined with --mode=real and AGW_DISPATCH_REAL=1, "
                        "enables real-mode SIGNAL dispatch (PR-3 / ADR-055). "
                        "Dispatcher returns dispatch_action+agent signal; the "
                        "orchestrator (Claude session) performs the actual work "
                        "outside this script.")
    p.add_argument("--retry-on-abort", action="store_true",
                   help="(--all only) Activate PR-3 retry/budget policy: "
                        "1 retry per step on abort + cumulative abort budget.")
    p.add_argument("--max-aborts", type=int, default=3,
                   help="(--all + --retry-on-abort) Cumulative abort budget "
                        "(default: 3). When reached, cycle stops with notice.")
    p.add_argument("--show-incomplete", action="store_true",
                   help="Print last incomplete Step ID from log; exit 0 if none.")
    p.add_argument("--json", action="store_true",
                   help="Emit JSON report (default: human-readable)")
    args = p.parse_args()

    project_root = Path(args.project_root).resolve()
    log_path = Path(args.log_path).resolve() if args.log_path else (
        project_root / ".claude" / "context-snapshots" / DISPATCH_LOG_NAME
    )

    if args.show_incomplete:
        sid = last_incomplete_step(log_path)
        report = {"last_incomplete_step": sid, "log_path": str(log_path)}
        if args.json:
            print(json.dumps(report, indent=2, ensure_ascii=False))
        else:
            if sid is None:
                print("No incomplete steps. (or log not found)")
            else:
                print(f"Last incomplete step_id: {sid}")
        return 0

    # Real-mode env gate
    allow_real = args.allow_real and (
        os.environ.get("AGW_DISPATCH_REAL", "0") == "1"
    )

    # --all branch: sequential dispatch of [start..end]
    if args.all:
        if not (1 <= args.start <= args.end <= 18):
            print(
                f"ERROR: invalid range --start={args.start} --end={args.end} "
                f"(must satisfy 1 <= start <= end <= 18)",
                file=sys.stderr,
            )
            return 2
        agg = dispatch_all_steps(
            project_root=project_root,
            mode=args.mode,
            session_id=args.session_id,
            workflow_path=args.workflow_path,
            registry_path=args.registry_path,
            log_path=log_path,
            allow_real=allow_real,
            start_step=args.start,
            end_step=args.end,
            retry_on_abort=args.retry_on_abort,
            max_aborts=args.max_aborts,
        )
        if args.json:
            print(json.dumps(agg, indent=2, ensure_ascii=False))
        else:
            print(
                f"Dispatched: {agg['total_dispatched']} / "
                f"Aborted: {agg['total_aborted']} (range {args.start}..{args.end})"
            )
            print(f"  session_id: {agg['session_id']}")
            if agg["first_abort_step"] is not None:
                last = agg["outcomes"][-1]
                print(f"  ABORT at step {agg['first_abort_step']}: {last.get('reason')}")
            else:
                print(f"  All Steps {args.start}..{args.end} dispatched successfully (stub).")
        return 0 if agg["first_abort_step"] is None else 2

    # Single-step branch
    if args.step is None:
        print(
            "ERROR: --step is required (1..18) unless --show-incomplete or --all",
            file=sys.stderr,
        )
        return 2

    report = dispatch_step(
        step_id=args.step,
        mode=args.mode,
        project_root=project_root,
        session_id=args.session_id,
        workflow_path=args.workflow_path,
        registry_path=args.registry_path,
        log_path=log_path,
        allow_real=allow_real,
    )

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        outcome = report.get("outcome")
        if outcome == "ok":
            print(f"Step {report['step_id']} ({report['phase']}): dispatched (mode=stub)")
            print(f"  title: {report['title']}")
            print(f"  is_human: {report['is_human']}")
            print(f"  session_id: {report['session_id']}")
            print(f"  events_appended: {report['events_appended']}")
            print(f"  log: {report['log_path']}")
        elif outcome == "abort":
            print(f"ABORT: {report['reason']}")
        else:
            print(f"Unknown outcome: {outcome}")

    return 0 if report.get("outcome") == "ok" else 2


if __name__ == "__main__":
    sys.exit(main())
