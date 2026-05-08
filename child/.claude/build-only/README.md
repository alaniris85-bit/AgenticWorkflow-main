# `child/.claude/build-only/` — Build-Territory Slash Isolation

> **DO NOT MOVE THESE FILES BACK TO `child/.claude/commands/`.**

## Purpose

This directory exists for one reason: **structural separation** of build-territory slash commands from product-execution-mode discovery, per the user's absolute rule that "Infrastructure Build re-execution" must not appear in any execution-mode menu (filter/condition hiding is forbidden — only physical separation is permitted).

## Why these specific files

Both commands trigger build-cycle work, not product-execution work:

| File | Build-cycle role | Why excluded from `commands/` |
|---|---|---|
| `build-prd.md` | BM8-α — re-builds Estimation Receipt (parent Step 1 equivalent in child cycle) | Estimation Receipt rebuild is *part of the build cycle* (Phase 1 Research). Re-running it = "Infrastructure Build re-execution" by definition. |
| `proceed-planning.md` | Phase 1 → Phase 2 transition trigger (parent Phase 1 Exit Gate equivalent) | Phase transitions are build-cycle progression, not product use. |

## How Claude Code discovers slash commands

Claude Code auto-discovers `.md` files under `.claude/commands/` (the directory) and exposes them as `/<filename>` slash commands. Files outside this directory are **not** auto-listed and cannot be invoked as slashes — this is the structural separation that makes filter/condition hiding unnecessary.

## How to invoke these commands when needed

These commands remain valid for parent-cycle build operations. Invocation paths:

1. **Parent build cycle** — when the parent AgenticWorkflow runs another build cycle (e.g., user re-asserts ★ 4-keyword thresholds), the parent orchestrator may copy/symlink these into a temporary scope or invoke them directly via path: `child/.claude/build-only/build-prd.md`.
2. **Manual build trigger** — if a user explicitly wants to re-run an Estimation Receipt outside the normal cycle, they must do so through a parent-orchestrated session, not through the child product-execution session. This is by design.

## Anchor compliance

- **anchor ④** *user-code-illiterate*: natural-language entry remains preferred; this directory does not break anchor ④ — it just enforces *which Claude session* hears those natural-language requests.
- **Absolute Rule 2** *SOT inviolate*: this isolation is documented in `child/state-schema.yaml.guidance_mode.structural_separation.build_only_isolation` (SOT-asserted at `child/.claude/build-only/`).

## Cross-references

- Parent `prompt/workflow.md` Step 11 (build cycle definition).
- `child/workflow.md` Step C-0 (Smart Router & User Guidance Mode definition).
- `child/state-schema.yaml.guidance_mode.forbidden_options` (SOT-pinned exclusion list).

[Created]: parent AgenticWorkflow Product-Execution Router cycle, 2026-05-08
