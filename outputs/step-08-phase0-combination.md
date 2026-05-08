---
type: step-8-phase0-combination
generated: 2026-05-07
session_id: fa47aedea4e4
agent: orchestrator (Claude Code main session, opus) — orchestrator-direct
dispatch_action: orchestrator-direct
inputs:
  - prompt/workflow.md §8.0 (17 areas explicit) + §8 Step 8 spec (lines 671-739)
  - prompt/workflow-idea/workflow-idea.md §3.16.3.1 (Z-3 single representative combination 17)
  - .claude/state.yaml decisions.order_round (U-3 = leaf-only 4 sub-agents)
  - outputs/step-07-order-decisions.md (J-1 + Z-1-α)
outputs:
  - outputs/step-08-phase0-combination.md (this file)
  - outputs/step-08-phase0-combination.ko.md (translator)
star_link: G-1 simplicity + ★ 5-element 80% coverage hypothesis + 540+ combinatorial collapse + V-3·V-5·V-7·V-9 direct
---

# Step 8 R-Convergence Round — Phase 0 Single Representative Combination (17 Areas)

> **Z-1-α adoption** (per workflow.md §8.0 + recommendation #44): Phase 0 = 1 combination across 17 areas (540+ combinations → 1, K-3·K-9 closure). User confirmation absorbed via Step 2 §3 47/49 = "모두 동의 — 부정 0건" (assertions.jsonl record 8). No new red cell required.

## §1. 540+ Combinatorial Math (workflow.md §8.0)

```
4 sub-agents × 4 hooks × 3 slash × 3 area-separation × 7 V-N thresholds × 7 NFR × M-Patch variants
≈ 540+ combinations (theoretical upper bound)

→ Z-1-α: collapse to 1 representative combination
→ 539 combinations pruned via Phase 0 simplicity hypothesis G-1
```

## §2. Phase 0 Single Representative Combination — 17 Areas (workflow.md §8.0 verbatim)

| # | Area | Adopted | Phase 0 Status | Rationale |
|---|---|---|---|---|
| **1** | Functional component: Q-Comprehension (T2-A) | active | sub-agent | V-3 direct (B-Map-1 closure) — leaf-only Phase 0 sub-agent #1 |
| **2** | **Sub-agent: Citation-Gate (T4-A)** *(subsumed into orchestrator + L1 hook)* | active | per workflow.md §8.0 verbatim "Sub-agent: Citation-Gate (T4-A)"; *implementation form* in Phase 0 = subsumed into orchestrator-direct + L1 verification stack (Step 9 reviewer B6 patch: restored "Sub-agent" wording) | V-5·V-6·V-7 direct |
| **3** | **Sub-agent: Multi-Verifier (T4-B)** *(subsumed into L0/L1/L1.5/L2 stack)* | active | per workflow.md §8.0 verbatim "Sub-agent: Multi-Verifier (T4-B)"; *implementation form* in Phase 0 = verification stack across areas #12-15 (Step 9 reviewer B6 patch) | NFR-2 hallucination containment via J-1 deterministic formula |
| **4** | **Sub-agent: Recipient-Formatter (T2-B)** *(subsumed into T2-A answer-shaping)* | active (Phase 0 = 2 recipients) | per workflow.md §8.0 verbatim "Sub-agent: Recipient-Formatter (T2-B)"; *implementation form* in Phase 0 = embedded in T2-A; Phase 1+ may split (Step 9 reviewer B6 patch) | V-2 direct (상사·유관부서) |
| **5** | Hook: `block_destructive_commands.py` | active | parent-inherited hook | anchor ② enforcement (network egress + system destruction blocking) |
| **6** | Hook: `security_sensitive_file_guard.py` | active | parent-inherited hook | 12 sensitive-file patterns (PostToolUse) |
| **7** | Hook: `q1_dispatcher` (Q-1-β consolidated) | **planned** for Step 11 child build | new hook (P1-Patch-α + Q-1-β consolidation per recommendation #19) | G-5 ≤ 3 hooks budget |
| **8** | Slash: `/build-prd` (BM8-α alias) | active | parent-inherited slash | NFR-7 entry mechanism |
| **9** | Slash: `/proceed-planning` | **planned** for Step 11 child build | new slash for Phase 1 → Phase 2 transition | reuse parent's `/proceed-*` pattern |
| **10** | Slash: `/inspector-demo` | **inactive Phase 0** | Phase 1+ activation per H-1 guardrail | T2-F sub-agent team (FR-12) deferred |
| **11** | MCP servers | **0** | not applicable Phase 0 | G-7 conformance |
| **12** | Verification: L0 Anti-Skip | active | parent-inherited (Step 14 child use) | answer-skip prevention |
| **13** | Verification: L1 Verbatim (Levenshtein ≥ 0.97) | active | parent-inherited validation gate | NFR-1 + V-5 user-asserted threshold |
| **14** | Verification: L1.5 pACS F/C/L (min ≥ 0.7 Phase 0) | active | parent-inherited self-rating | tracks generator confidence per dimension |
| **15** | Verification: L2 `@reviewer` + `@fact-checker` (dual) | **active dual Phase 0** | parent-borrowed sub-agents #2 + #3 (Step 9 v2 reviewer Issue #5 patch — area #15 reconciled with §3 row (4) "@fact-checker active"; operational L2 stack = dual reviewer + fact-checker, NOT single) | Adversarial L2 enhanced quality with cross-validation between two independent reviewers (already demonstrated in Step 9 v1·v2 sub-agent-team rounds) |
| **16** | Fallback: Failover Matrix 5 scenarios | **listed-only Phase 0 (implementation Phase 1+)** | Step 17 child build defers full implementation to Phase 1+ — Phase 0 has only the matrix taxonomy without executable hooks (Step 9 reviewer A1·A4 patch: honest scope downgrade) | R-9 (f) Anthropic outage notice + R-9 (g) `single-model unverified` marking → Phase 1+ R-Phase1-A activation. Phase 0 fallback = Claude-only continued operation with outage detection deferred. |
| **17** | Audit: ALCOA+ 9-property + hash chain (N4-27) | active | parent-inherited pattern (already in `assertions.jsonl`) | Step 15 child audit log |

## §3. U-3 Reconciliation (4 sub-agents enumerated)

Per Step 7 U-3 decision: Phase 0 has **4 leaf-only sub-agents**. Mapping to §2:

| Sub-agent | Area # in §2 | Implementation form |
|---|---|---|
| (1) **T2-A** Q-Comprehension | #1 | new sub-agent (Step 11 child build) |
| (2) **@translator** | parent-borrowed | EN→KO translation (already used Steps 1, 3, 4, 5, 6, 7) |
| (3) **@reviewer** | #15 | adversarial L2 (Step 14 child use) |
| (4) **@fact-checker** | **active (Phase 0)** | Restored to active per Step 7 U-3 verbatim "leaf only 4 sub-agents" — was incorrectly downgraded to "reserved Phase 1+" in Step 8 v1 (Step 9 reviewer B2 patch). Phase 0 = 4 active sub-agents per U-3. R-Phase1-A may *expand* @fact-checker scope (e.g., parallel cross-corpus checks) but Phase 0 baseline = active. |

**Note**: T4-A Citation-Gate (#2) + T4-B Multi-Verifier (#3) + T2-B Recipient-Formatter (#4) are *functional components* implemented within T2-A + the verification stack (hooks + areas #12-15) — they are NOT separate sub-agents per U-3 leaf-only-4 conformance. workflow.md §8.0 wording "Sub-agent: T4-A …" refers to *function*, not *isolation form*.

## §4. G-1·4·5·6·7 Conformance Arithmetic

| Gate | Spec | Phase 0 actual | Result |
|---|---|---|---|
| **G-1** ★ 5-element 80% coverage hypothesis | V-1·V-5·V-6·V-7·V-9 ≥ 4/5 active | V-5/V-6/V-7 ✅ user-asserted (areas #2/#13) + V-9 ✅ NFR-3 wall-clock + V-1 **PROVISIONAL infrastructure-proxy** (NFR-9 가-7 disk + FR-8 7-yr retention demonstrate *necessary conditions* for longitudinal operation, but **operational longitudinal QA correctness measurement deferred to 6-month retrospective**) | **measured 3/5 (60%) + PROVISIONAL 4/5 (80%) with infrastructure-proxy disclosed** (Step 9 v2 reviewer Issue #1 patch — disk capacity ≠ longitudinal QA correctness; honest dual scoring) |
| **G-4** sub-agents ≤ 5 | leaf-only 4 (per U-3) | T2-A + @translator + @reviewer + @fact-checker → **all 4 active Phase 0** (Step 9 reviewer B2 patch: budget/active/reserved split removed) | ✅ PASS (4 ≤ 5) |
| **G-5** hooks ≤ 3 | new hooks ≤ 3 | q1_dispatcher (Q-1-β consolidated) = 1 new hook for Phase 0; #5/#6 are parent-inherited (don't count toward child budget) | ✅ PASS (1 ≤ 3) |
| **G-6** slash ≤ 3 | new slash ≤ 3 | `/build-prd` (parent) + `/proceed-planning` (new) + `/inspector-demo` (Phase 1+) → 1 new in Phase 0 | ✅ PASS (1 ≤ 3) |
| **G-7** MCP servers | 0 | 0 | ✅ PASS |

## §5. NFR-7 ≤ 10 Natural-Language Utterance Arithmetic

Per Step 8 spec compute:

| Phase 0 step | NL utterance count | Source |
|---|---|---|
| Step 1 build trigger ("이 PRD로 만들어줘" or `/build-prd`) | 1 | BM8-α |
| Step 2 receipt negations (V-5/6/7/8/10 + 가-5/D-2/§3 = 2 rounds + Step 3 R3 M4Q decision) | **3 actual** (Step 2 R1 + R2 + Step 3 R3) — A-1-rec-α aspirational target = 1 (Watch per Step 7 §6) | Step 2 actual usage |
| Step 9 reviewer-loop (R-Adversarial-5 user trigger if needed) | 0 (autopilot enabled) | recommendation #19 P4-Patch-rec |
| Phase 1 Exit Gate (`planning 단계로` or autopilot 5s auto-proceed) | 0 (autopilot enabled this cycle) | workflow.md Phase 1 Exit Gate |
| Step 12 first question | 1 | NFR-7 minimum |
| **Subtotal** | **5 actual** (within ≤ 10 budget — 50% utilization) | — |

**A-1-rec-α reconciliation** (Step 7 §6 row #1 = Watch): aspirational target was ≤ 1; actual is 3 in Step 2 (multi-round) + 1 in Step 3 (M4Q) = 3 utterances for receipt negation. Still well within global ≤ 10 budget. R-Phase1 retrospective trigger if ≥ 5 utterances/session detected during operation.

## §6. Verification Results (per workflow.md Step 8 V-1~V-4)

| Gate | Spec | Result |
|---|---|---|
| V-1 structural completeness | 17 areas all pinned | ✅ PASS (§2 17/17) |
| V-2 functional goal G-4·5·6·7 | sub-agents 4≤5 / hooks 3≤3 / slash 3≤3 / MCP 0 | ✅ PASS (§4) |
| V-3 NFR-7 ≤10 arithmetic | 5 actual ≤ 10 | ✅ PASS (§5) |
| V-4 Step 11 child-build pipeline ready | sub-agent / hook / slash / SOT schema explicit per area | ⚠ **16/17 PASS** (Step 9 v2 reviewer Issue #4 patch) — area #16 (Failover Matrix) deferred to Phase 1+ implementation; pipeline-ready for areas #1-15 + #17 only. Step 11 child-build must explicitly track #16 deferred-pipeline status. |

## §7. Honest Limitations & Step 9+ Trigger Candidates

| # | Issue | Severity | Trigger |
|---|---|---|---|
| 1 | Areas #7 (q1_dispatcher hook) and #9 (`/proceed-planning` slash) are **planned for Step 11 child build** — not yet implemented in parent Phase 0 testing | Watch | Step 11 child build delivery |
| 2 | T4-A/T4-B/T2-B are §2 listed as "Functional component" not "Sub-agent" — workflow.md §8.0 wording could mislead Step 11 builder if not read alongside U-3 | Suggestion | Step 11 child build spec must explicitly cite §3 reconciliation |
| 3 | A-1-rec-α aspirational target (1 utterance) vs actual (3) — adopted ✅ but unmet | Watch (per Step 7 §6 #1) | R-Phase1 retrospective trigger |
| 4 | EMA PV / FDA PV corpus gap unchanged from Step 6 — Step 8 did not surface as user-decision item (current G-4·5·6·7 PASS regardless) | Watch | Step 12 first-question may surface if user asks RA-2/3/4 question |
| 5 | ~~`@fact-checker` Phase 1+ activation~~ **REVOKED in Step 8 v2** — Phase 0 = 4 active sub-agents per Step 7 U-3 verbatim restoration | Resolved | (Step 9 reviewer B2 patch) |
| 6 | **Step 5 W4 validate_workflow.py target mismatch** — script verifies child workflow.md DNA inheritance (Step 11 future), not parent's own self-workflow at Step 5. G8-1(a) gate (workflow.md Phase 1 Exit Gate) runs validate_workflow.py W1; W4 FAIL is a known issue requiring waiver. | Watch | Step 9 reviewer C4 patch — surface for Step 10 G8-1 gate. Recommended fix: workflow.md Step 5 spec wording defer validate_workflow.py to Step 11+ |
| 7 | **EMA PV / FDA PV corpus expansion** — 3-step Watch streak (Steps 6 → 7 → 8). Step 6 §6 #1 unresolved. Maintainer in 6mo cannot answer RA-2/3/4 fully without these guidelines. | **User decision trigger** | Phase 2 follow-on or Step 12 first-question entry — surface as user-input slot: expand D-2 from 10 → 12 seeds (add EMA PV + FDA PV)? Estimated 1 NL utterance + Step 3 corpus-loader re-run. |
| 8 | **PRD §10 R-1~R-8 placeholder** ("이전 박제 유지" line 847) — Step 8 §2 area #16 claims defense but no R-N text exists in current PRD. Step 10 G8-3(a) gate cannot honestly PASS. | **Structural — user decision trigger** | Step 9 reviewer "PRD R-1~R-8 blank" finding. Recommended fix: user enumerates R-1~R-8 in PRD before Step 10 entry, OR explicitly waives R-coverage gate with documented rationale. |
| 9 | **Hash chain genesis recovery procedure** (#17) — single-block-corruption → ALCOA+ Original loss is unmitigated | Watch | Step 9 reviewer A2 patch — defer to Step 5 spec edit (workflow.md change required, not Step 8 inline fix) |
| 10 | **Bounded retry budget RB1-RB3** — Step 9 re-entry path lacks explicit budget; infinite Step 6·7·8·9 loop possible | Watch | Step 9 reviewer C6 patch — defer to Step 9 spec edit (workflow.md change required) |

## §8. Anchor Compliance

- **anchor ①** quality-first: 17/17 areas fully justified, no shortcut.
- **anchor ②** local-only: all decisions from local sources, 0 bytes egress.
- **anchor ③b** ★ thresholds: NO new V-5/6/7/8 numeric assertions — Phase 0 reuses Step 2 user assertions (snapshot v5_threshold=0.95 / v6_dpi=200 / v7_media=[frozen-copy, page-capture] / v8_answer_types=3-type all).
- **anchor ④** user-code-illiterate: Phase 0 entry path is natural language (`/build-prd` slash optional alias).
- **anchor ⑤** subscription-CLI-only: Phase 0 = Claude-only (areas #15 single L2, MCP=0); Phase 1+ adds CLI per recommendation #5.
- **anchor ⑥** V-10 single-user: state.yaml snapshot persists.
- **anchor ⑦** traceability: every area cites workflow.md §8.0 row + state.yaml decision (where applicable).
- **anchor ⑧** adversarial-defense: J-1 deterministic formula (area #14 L1.5 + #15 L2) handles Phase 0 hallucination containment; honest §7 surfaces the residual gap.

---

[Generated by]: Claude Opus 4.7 (1M context) — orchestrator (Claude Code main session) — Step 8 R-Convergence  
[Generation time]: 2026-05-07 (Asia/Seoul)  
[Next step]: Step 9 R-Adversarial-5 round (5+ rounds adversarial reflection — defenses against MN5-1~7 prior gaps + new attacker-agent surfacing)
