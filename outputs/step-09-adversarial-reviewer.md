# Step 9 Adversarial Reviewer Report

> **Persisted by**: orchestrator (Team Lead per workflow.md Step 9 SOT-write protocol — `@reviewer` returned findings inline, orchestrator wrote to disk).
> **Reviewer agent**: `@reviewer` (parent-borrowed, model: opus)
> **Date**: 2026-05-07
> **Verdict**: **FAIL** (5 Critical issues)
> **Independent pACS**: F=62 / C=58 / L=65 → **min=58**

## Pre-mortem (MANDATORY)

1. **Most likely critical flaw**: PRD §10 R-1~R-8 are unenumerated in the PRD itself ("이전 박제 유지" placeholder line 847). Step 8 silently assumes coverage but cannot demonstrate it; if the parent PRD ever materialises R-1~R-8 with content that contradicts Phase 0 design, every downstream gate G8-1·2·3 collapses.
2. **Most likely factual error**: G-1 ★ 5-element coverage scoring V-1 as "deferred" yet still counting 4/5 = 80% PASS. V-1 (longitudinal "QA 업무 중") is a *★ keyword* — claiming 80% coverage by deferring the most operationally fragile element games the threshold (Agent B surface-coverage attack).
3. **Most likely logical weakness**: §3 reconciliation invents a "budget=4 / active=3 / reserved=1" split for U-3 that is not authorised by Step 7 §1 (which says "leaf only 4 sub-agents" — all four enumerated as Phase 0). @fact-checker is silently demoted to Phase 1+, contradicting Step 7's explicit U-3 wording. This is a unilateral re-write of an Order-4 user-confirmed decision.

## Per-Agent Attack Matrix

### Agent A (Operational Failure) — 8 attacks

| # | Target area | Failure mode | Severity | Defense status (Phase 0) | Gap |
|---|---|---|---|---|---|
| **A1** | #16 Failover Matrix | R-9 (f) Anthropic API outage: Claude-only Phase 0 has no second model — failover "5 scenarios" is matrix only, no implemented fallback executable | **Critical** | listed but unimplemented | Phase 3 local LLM not in Phase 0; (f) maps to NO area; NFR-3 5min violated silently |
| **A2** | #17 Hash chain | Genesis block dependency single attack vector — corrupt/delete `assertions.jsonl` line 1 invalidates all 9 records; no genesis re-anchoring policy | **Critical** | parent-inherited but no recovery path | ALCOA+ Original violated on first disk corruption |
| A3 | #5 block_destructive_commands | R-10 storage cleanup *requires* `rm` on PNG/PDF — does the destructive blocker whitelist cleanup paths? Race between cleanup and active hash-chained PNG references | Warning | parent hook untested for self-cleanup | NFR-9 가-7 + R-10 cleanup may be hook-blocked → disk fills → system halt |
| **A4** | #2 Citation-Gate | R-9 (g) subscription lapse — Phase 0 has no 3-way, so `single-model unverified` marking has no place to be marked (J-1 formula doesn't emit such marks) | **Critical** | J-1 deterministic does not implement R-9(g) marking | NFR-2 fallback annotation absent in Phase 0 stack |
| **A5** | #14 L1.5 pACS | min(F,C,L) ≥ 0.7 — generator self-rates; no anti-collusion when Generator and Reviewer are both Claude (anchor ⑤ Claude-only Phase 0). Single-model collusion exactly the risk J-2/J-3/J-4 were supposed to mitigate, all deferred | **Critical** | J-1 alone insufficient on subjective F/C/L | NFR-2 gap — single-model self-grade |
| A6 | #11 MCP=0 + #1 T2-A | corpus-loader/health-check/domain-architect sub-agents *unregistered* — Steps 3·4·6 already used `general-purpose` fallback. Step 11 child build will inherit same registration gap → T2-A may not register either | Warning | state.yaml `fallback_executions` records 2 silent fallbacks | child build has no remediation step |
| A7 | #7 q1_dispatcher | Single new hook consolidates Q-1-β + P1-Patch-α — single point of failure for child SOT writes; G-5 ≤3 budget became "1 monolith" not "1 of N" | Warning | architectural concentration | crash of q1_dispatcher = SOT freeze |
| A8 | #5 area concurrency | atomic rename in `state.yaml` documented, but `assertions.jsonl` append + hash chain not POSIX-atomic | Warning | append + hash compute is 2 ops | partial-write window can desync hash |

### Agent B (Simplicity Purist) — 6 attacks

| # | Target area | Failure mode | Severity | Defense status | Gap |
|---|---|---|---|---|---|
| **B1** | §4 G-1 row | 4/5 = 80% includes V-1 *deferred* — surface-coverage gaming. 4th-reflection B-2 explicitly forbids this. Honest score = 3/5 measured (60%) — fails ★ 5-element hypothesis | **Critical** | G-1 PASS is arithmetic illusion | recommendation #44 Z-1-α premise wrong |
| **B2** | §3 reconciliation | "budget=4 / active=3 / reserved=1" invented terminology not in Step 7. U-3 said 4 active — splitting into budget/active is meta-structure overhead introducing 4th-reflection B-5 forbidden bloat | **Critical** | unilateral redefinition of Order-4 decision | Step 7 contradiction silent |
| B3 | §2 row #4 | T2-B "Phase 0 = 2 recipients" but FR-13 enumerates ≥3 (상사·유관부서·본인 + 규제기관 Phase 2+). "2 recipients" is undocumented narrowing | Warning | hidden scope reduction | FR-13 scope drift unrecorded |
| B4 | A-1-rec-α | Adopted target = 1 utterance; actual = 3; §7 row #3 Watch. Adopting an unmet aspirational target is 4th-reflection B-3 threshold-over | Warning | semantic adoption without measurement | A-1-rec-α gap unresolved |
| B5 | §5 NFR-7 arithmetic | Step 9 reviewer-loop counted as 0 because "autopilot enabled" — but R-Adversarial-5 *is happening now* | Suggestion | NFR-7 column underestimates | re-count if reviewer surfaces critical |
| **B6** | §3 note | T4-A/T4-B/T2-B re-classed "functional component" — workflow.md §8.0 explicitly names them "Sub-agent". Renaming to fit U-3 ≤4 is wording-engineering, not simplicity | **Critical** | spec/implementation contradiction | Step 11 builder must reconcile |

### Agent C (6-Month-Later Maintainer) — 6 attacks

| # | Target area | Failure mode | Severity | Defense status | Gap |
|---|---|---|---|---|---|
| **C1** | EMA PV / FDA PV corpus gap | Step 6 §6 #1 unresolved 3 steps in a row (Steps 6→7→8 all "Watch"). Maintainer in 6mo cannot answer RA-2/3/4 without these | **Critical** | not addressed in Phase 0 | RA-area scenario coverage 1/4 partial |
| C2 | #13 Levenshtein 0.97 floor | Threshold drift — assertions_snapshot frozen 2026-05-07; no re-assertion ritual at 6mo | Warning | static threshold | no drift detection |
| C3 | step-registry.yaml | ADR-054 says READ-ONLY METADATA — but child workflow.md self-mutates at Step 11. Drift detection runs only on `/maintenance` manual call | Warning | manual trigger only | autopilot has no drift gate |
| C4 | validate_workflow.py W4 | Step 5 §9 documented W4 mismatch — papered over with prose. 6mo maintainer hits same FAIL, no automated waiver flag in state.yaml | Warning | known-issue not pinned in code | recurring confusion |
| **C5** | #15 @reviewer single | Phase 0 = single L2 (this current review); @fact-checker reserved. If THIS review gives FAIL, no second adversarial signal exists — single-reviewer veto power | **Critical** | adversarial mono-culture | Phase 0 anti-rubber-stamp at one head |
| C6 | Recursion termination | Step 9 may trigger Step 6·7·8 re-entry (workflow.md line 764). No bounded retry budget for adversarial round itself — infinite Step 9 ↔ Step 6 loop possible | Warning | RB1-RB3 budget not cited in Step 8 | termination guarantee absent |

## PRD §10 R-1~R-8 Coverage Matrix — STRUCTURAL HOLE

> **Critical structural finding**: PRD §10 line 847 reads *"R-1 ~ R-8 (이전 박제 유지)"* — a placeholder. R-1~R-8 are NOT enumerated in the current PRD. Step 8 §2 claims defenses but does not cite any R-N text. This is a **W7 traceability hole**.

| Risk | Step 8 area handling (claimed) | Defense status | Gap |
|---|---|---|---|
| R-1 (placeholder) | unclear — not cited | UNKNOWN | text missing in PRD; Step 8 silently assumes |
| R-2 (placeholder) | unclear | UNKNOWN | same |
| R-3 (placeholder) | unclear | UNKNOWN | same |
| R-4 (NFR-9 가-1~7 self-check, inferable) | #16 Failover + parent NFR-9 | Partial | gates 가-2 pip FAIL + 가-8/9/10 unevaluated |
| R-5 (placeholder) | unclear | UNKNOWN | same |
| R-6 (placeholder) | unclear | UNKNOWN | same |
| R-7 (network unstable, inferable from NFR-9 가-4) | #5 block_destructive (egress) + offline corpus | Partial | egress block ≠ inbound outage handling |
| R-8 (inspector demo, inferable from FR-12) | #10 /inspector-demo INACTIVE Phase 0 | FAIL | SC-7 inspector verifiability unmet in Phase 0 |
| R-9 (f) outage | #16 Failover Matrix | Listed only | unimplemented (Attack A1) |
| R-9 (g) lapse | NFR-2 fallback | Marking absent | Attack A4 |
| R-10 storage | NFR-9 가-7 + #5 hook | Conflict | Attack A3 cleanup vs blocker race |

**Verdict**: 8 of 10 R-rows have non-PASS status. Step 8 V-4 "Step 11 child-build pipeline ready" cannot honestly PASS while R-1~R-8 are PRD-blank.

## Recommendations for Step 8 Patch

1. **Critical**: Reword §4 G-1 row — actual measured coverage is 3/5 (60%). Either (a) declare V-1 *measured-by-proxy* with named proxy, or (b) downgrade G-1 to *deferred until operational* status. Surface-coverage 80% gaming must end.
2. **Critical**: Reconcile §3 with Step 7 U-3 — either (a) revert to 4 active sub-agents Phase 0, or (b) re-open Order-4 with user input (anchor ④, NFR-7 utterance budget) to authorise budget/active/reserved split.
3. **Critical**: Block Step 10 G8-3(a) until PRD §10 R-1~R-8 are *enumerated* (not "이전 박제 유지" placeholder). Step 8 cannot demonstrate R-coverage against blank text.
4. **Critical**: Add Phase 0 implementation path for R-9(f), R-9(g), R-10 — currently only listed in matrix #16 but NO executable hook/sub-agent realises them. Either implement minimal stubs or honestly downgrade Phase 0 scope.
5. **Warning**: Add corpus expansion decision (EMA PV / FDA PV) to Step 8 §7 trigger candidates with explicit user-input slot — 3-step Watch streak unacceptable.
6. **Warning**: Document hash-chain genesis recovery procedure (#17) — single-block-corruption → ALCOA+ Original loss is currently unmitigated.
7. **Warning**: Add bounded retry budget (RB1-RB3) reference to Step 9 re-entry path to prevent infinite Step 6·7·8·9 loop.
8. **Suggestion**: Restore §2 row #2-#4 wording to "Sub-agent (subsumed)" rather than "Functional component" — preserves workflow.md §8.0 verbatim while documenting the U-3 implementation form.

## Verdict: **FAIL**

Five Critical issues block PASS:
- **B1** G-1 80% arithmetic illusion (V-1 deferred but counted)
- **B2** §3 unilateral U-3 re-write (Step 7 contradiction)
- **B6** Sub-agent → Functional component reclassification (workflow.md §8.0 wording violation)
- **A1·A4** R-9 (f)/(g) listed but unimplemented in Phase 0 stack
- **A5·C5** Single-reviewer mono-culture in Phase 0 (this very review is the only adversarial signal)
- **PRD R-1~R-8 blank** (structural — propagates to Step 10 G8-3(a) FAIL)

Step 8 cannot proceed to Step 10 until at minimum Critical 1, 2, 3 are patched. **Recommend Phase 2 re-entry of Step 8 with the 4 patches above, then re-run Step 9.**
