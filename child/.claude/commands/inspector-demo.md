---
description: FR-12 inspector demo mode — DISABLED in Phase 0 (Phase 1+ activation per H-1 guardrail)
---

# /inspector-demo — DISABLED IN PHASE 0

> ⚠ This slash is **DISABLED** in Phase 0 per parent Step 8 area #10 + workflow-idea §3.8.1 H-1 guardrail.

## Why disabled

- FR-12 (inspector demo mode + evidence export) is a Phase 1+ feature per workflow-idea §3.0.5.2 area-of-Phase-1+.
- T2-F Inspector-Demo Agent Team would push sub-agent count > 4, violating G-4 ≤ 5 leaf-only.
- Phase 0 simplicity (G-1 hypothesis) prioritizes core ★-element coverage over external-validation surface.

## Phase 1+ activation trigger

When Phase 1+ is entered (per parent Step 8 area #15 R-Phase1-A activation), this slash will be re-enabled with:
- T2-F Inspector-Demo agent team (5 sub-agents in isolated worktree)
- ALCOA+ evidence package export (per FR-12 AC-12.2)
- Inspector access log (FR-12 AC-12.4 ALCOA+ self-applied)

## What happens if user invokes this in Phase 0

The orchestrator returns a non-technical message (anchor ④):

> "인스펙터 시연 기능은 Phase 1 단계에서 활성화됩니다. Phase 0에서는 기본 답변 산출만 지원합니다. 인스펙터 시연이 즉시 필요하시면 Phase 1 진입을 요청하세요 (자연어 1회: \"Phase 1로 진입\" 또는 `/proceed-phase1`)."

## Cross-reference

- Parent Step 8 area #10: status `inactive (Phase 1+)`
- Parent workflow-idea §3.8.1: H-1 guardrail "Phase 0 진입 *금지*"
- Parent PRD FR-12 + SC-7
