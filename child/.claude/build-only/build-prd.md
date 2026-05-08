---
description: BM8-α entry mechanism alias — re-trigger child Estimation Receipt rebuild from PRD changes
---

# /build-prd

> Slash alias for the BM8-α entry mechanism per parent Step 7 U-2 + workflow-idea §3.1.2.

## Purpose

Use this slash when the user wants to **re-build the Estimation Receipt** (Step 1 equivalent in the child cycle) after one of:

- PRD edited (e.g., R-1~R-8 enumeration added — closes parent Step 9 carry-forward trigger #3).
- D-2 corpus expanded (e.g., EMA PV / FDA PV added — closes parent Step 9 trigger #2).
- ★ 4-keyword user assertion changed (V-5/6/7/8/10 re-asserted via re-running Step 2 equivalent).

## What it does

1. Reads `child/CLAUDE.md` + parent `prompt/prd.md` + parent `prompt/workflow-idea/workflow-idea.md`.
2. Generates a **fresh Estimation Receipt** equivalent to parent `outputs/step-01-estimation-receipt.md` but in the child's operational frame.
3. Surfaces ★ 4-keyword red cells (V-5/6/7/8/10) — if values are already in `child/.claude/assertions.jsonl` (inherited from parent), pre-fills them; otherwise enters Step 2-equivalent (human assertion round).
4. Pins 49 (or current count) recommendations + Phase 0 17 areas (areas inherited from parent Step 8).

## Natural-language alias (anchor ④ — preferred)

User can simply say "이 PRD로 다시 만들어줘" or "이대로 구현해" or "구현 진행" — same effect, no slash required.

## Anchor compliance

- **anchor ②**: PRD/workflow-idea read locally only; no external send.
- **anchor ③b**: ★ 4-keyword thresholds NEVER auto-estimated; always user-asserted.
- **anchor ④**: slash form is alias-only — natural-language is primary entry.
- **anchor 6**: requires `assertions_snapshot.v10_single_user = true`.

## Output

- Refreshed `child/outputs/step-01-estimation-receipt.md` (or v2 if pre-existing — never overwrite without backup).
- Korean mirror via `@translator`.
- Adversarial review via `@reviewer` + `@fact-checker` (sub-agent-team pattern from parent Step 9).
